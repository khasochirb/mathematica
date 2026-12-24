# -*- coding: utf-8 -*-
"""Algebra 2 · Sequences and series.

Skill: recognise a constant step or a constant ratio, reach any term and any sum
from it, decide when an infinite geometric series has a sum, and pass between
sigma notation, a recursive formula and a formula for the nth term.
What goes wrong: n steps instead of n - 1, a block of terms counted one short,
one family's formula used for the other, the sign of a negative ratio lost, the
infinite sum used when |r| >= 1, a recursive rule read without its start.
Can do it: use the structure of a sum (pairs, blocks, S - rS, cancelling), build
a recursion from a story, a figure or a table, and join sequences to equations,
logarithms and geometry.
"""
import math

from bank_kit import WHY, F, P, Part, Q, S, W, ang, big, circle, dec, geo_fig, lin, par, plane, polygon, pt, rat, seg, sg, table

UNIT, PREFIX = "sequences-and-series", "alg2-sq"
TITLE = ("Дараалал, цуваа", "Sequences & Series")
BLURB = ("Арифметик ба геометр прогресс, тэдгээрийн нийлбэр, төгсгөлгүй геометр цуваа, Σ тэмдэглэгээ ба рекуррент томьёо.",
         "Arithmetic and geometric sequences and their sums, infinite geometric series, sigma notation and recursive formulas.")
MASTERY = {
    "skill": ("Тогтмол ялгавар, тогтмол харьцааг таньж, дурын гишүүн ба нийлбэрийг олж, Σ тэмдэглэгээ, рекуррент томьёо, $n$ дүгээр гишүүний томьёог хооронд нь хөрвүүлнэ.",
              "Recognise a constant difference or ratio, find any term or sum, and pass between sigma notation, a recursive formula and a formula for the $n$th term."),
    "mistakes": [
        ("$n - 1$ алхмын оронд $n$ алхам хийх.", "Taking $n$ steps instead of $n - 1$."),
        ("Дундаас эхэлсэн нийлбэрийн гишүүдийг нэгээр дутуу тоолох.", "Counting one term too few in a sum that starts in the middle."),
        ("Сөрөг харьцааны тэмдгийг нийлбэрийн томьёонд гээх.", "Losing the sign of a negative ratio in the sum formula."),
        ("$|r| \\ge 1$ үед $\\frac{a_1}{1 - r}$ томьёог хэрэглэх.", "Using $\\frac{a_1}{1 - r}$ when $|r| \\ge 1$."),
        ("Рекуррент томьёоны үржүүлэхийг нэмэх гэж унших.", "Reading a multiplying step of a recursive formula as adding."),
    ],
    "canDo": ("Нийлбэрийн бүтцийг ашиглан бодолтыг товчилж, өгүүлбэр, зураг, хүснэгтээс рекуррент томьёо зохиож, прогрессийг тэгшитгэл, логарифм, геометртэй холбоно.",
              "Use the structure of a sum to shorten the work, build a recursion from a story, a figure or a table, and join sequences to equations, logarithms and geometry."),
}
WHY.update({
    "steps": ("Алхмын тоог нэгээр алджээ. Эхний гишүүнд нэг ч алхам хийдэггүй.", "The number of steps is out by one. The first term takes no step."),
    "sign": ("Тооцоонд нэг тэмдгийг алджээ.", "A sign was lost in the working."),
    "count": ("Гишүүдийг нэгээр буруу тоолжээ. Эхний ба сүүлийн гишүүн хоёулаа орно.", "The count is out by one. The first and the last term are both included."),
    "last-term": ("Энэ нь сүүлийн гишүүн. Бүх гишүүнийг нэмэх хэрэгтэй.", "That is the last term. All the terms have to be added."),
    "short-sum": ("Сүүлийн гишүүнийг нэмээгүй байна.", "The last term was not added."),
    "family": ("Хоёр төрлийн прогрессийг сольжээ. Ялгавар тогтмол уу, харьцаа тогтмол уу гэдгийг шалгаарай.", "The two kinds of sequence are mixed up. Check whether the difference or the ratio is constant."),
    "claim": ("Энэ бол бодлогод байгаа алдаатай хариу.", "That is the wrong answer from the problem itself."),
    "asn": ("Хэд хэдэн прогресс дээр шалгаарай.", "Test it on several sequences."),
    "asn-info": ("Мэдээлэл хангалттай. Ерөнхий гишүүнээр бичээд шалгаж болно.", "There is enough information. Write it with general terms and check."),
})
AL, SO, NE = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")


# --- helpers ----------------------------------------------------------------
def m(v):
    return f"${v if isinstance(v, str) else rat(v)}$"


def mb(v):
    return f"${big(v)}$"


def u(v, unit, f=rat):
    return f"${f(v)}$ {unit[0]}", f"${f(v)}$ {unit[1]}"


def j(vals):
    return ",\\ ".join(rat(v) for v in vals)


def plus(vals, end=None, dots=True):
    """5 - 10 + 20 - ...: a series as printed; end adds the last term."""
    s = rat(vals[0])
    for v in vals[1:]:
        s += f" {'-' if v < 0 else '+'} {rat(abs(v))}"
    if not dots:
        return s
    alt = vals[0] * vals[1] < 0
    nxt = -vals[-1] if alt else vals[-1]
    s += " - \\ldots" if nxt < 0 else " + \\ldots"
    if end is not None:
        s += f" {'-' if end < 0 else '+'} {rat(abs(end))}"
    return s


def ap(a, d, k):
    return Q(a) + (k - 1) * Q(d)


def gp(a, r, k):
    return Q(a) * Q(r) ** (k - 1)


def sa(a, d, n):
    return (2 * Q(a) + (n - 1) * Q(d)) * n / 2


def sgm(a, r, n):
    return Q(a) * (Q(r) ** n - 1) / (Q(r) - 1)


def inf(a, r):
    assert abs(Q(r)) < 1
    return Q(a) / (1 - Q(r))


def fac(v):
    """A number after a multiplication sign or under a power."""
    v = Q(v)
    return rat(v) if v > 0 and v.q == 1 else f"\\left({rat(v)}\\right)" if v.q > 1 else f"({rat(v)})"


def fr(v):
    """The same after a minus or a dot, where a positive fraction needs no brackets."""
    return rat(v) if v > 0 else fac(v)


def an(k):
    return f"a_{{{k}}}"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Арифметик прогресс", "Arithmetic sequences"),
         ("Дараалсан хоёр гишүүний ялгавар $d$ тогтмол.", "The difference $d$ between neighbouring terms is constant."),
         ("Арифметик прогрессийн гишүүн, ялгавар, алхмын тоог бие биеэр нь олох.", "Find terms, the difference and the number of steps of an arithmetic sequence from each other."),
         ("$a_n = a_1 + (n - 1)d$. Дурын хоёр гишүүний хооронд: $a_q = a_p + (q - p)d$.", "$a_n = a_1 + (n - 1)d$. Between any two terms: $a_q = a_p + (q - p)d$."))


@A.kind("stripped-drill", 1, [(7, 20), (4, 31), (12, 40)])
def _(p, q):
    return P(f"Арифметик прогрессийн ялгавар нь $d$. ${an(q)} = {an(p)} + kd$ бол $k$ тоог олоорой.", f"An arithmetic sequence has common difference $d$. Find the number $k$ for which ${an(q)} = {an(p)} + kd$.",
             m(q - p), [(m(q), "steps", (f"${q}$ нь гишүүний дугаар. {W(p, 'abl')} эхэлж алхмыг тоолно.", f"${q}$ is the position of the term. Count the steps starting from ${p}$.")),
                        (m(q - 1), "steps", (f"Ингэж $a_1$-ээс эхэлж тоолно. Энд эхлэл нь ${an(p)}$.", f"That counts from $a_1$. Here the start is ${an(p)}$.")), (m(q - p + 1), "steps", ("Гишүүдийг тоолжээ. Алхмын тоо үүнээс нэгээр бага.", "That counts the terms. The number of steps is one less."))],
             (f"${an(p)}$ гишүүнээс ${an(q)}$ гишүүн хүртэл ${q} - {p} = {q-p}$ алхам бий.", f"From ${an(p)}$ to ${an(q)}$ there are ${q} - {p} = {q-p}$ steps."),
             (f"${an(p)}$ гишүүнээс дараагийнх нь руу очиход нэг $d$ нэмэгдэнэ. ${an(q)}$ хүртэл хэдэн удаа нэмэх вэ?", f"Going from ${an(p)}$ to the next term adds one $d$. How many times is it added to reach ${an(q)}$?"),
             [f"Eq((x + {q-1}*y) - (x + {p-1}*y), {q-p}*y)"])


@A.kind("figure", 2, [((3, 5), (6, -1)), ((4, -1), (6, 5)), ((3, 4), (5, 3))])
def _(A1, A2):
    (p, y), (q, z) = A1, A2
    d = Q(z - y, q - p)
    a = y - (p - 1) * d
    assert a.q == 1
    return P("Зурагт арифметик прогрессийн хоёр гишүүнийг $(n,\\ a_n)$ цэгээр тэмдэглэв. $a_1$ гишүүнийг олоорой.", "The figure shows two terms of an arithmetic sequence as points $(n,\\ a_n)$. Find $a_1$.",
             m(a), [(m(a - d), "steps", (f"${an(p)}$ гишүүнээс $a_1$ хүртэл ${p}$ биш, ${p-1}$ алхам ухарна.", f"From ${an(p)}$ back to $a_1$ there are ${p-1}$ steps, not ${p}$.")),
                    (m(y + (p - 1) * d), "sign", ("Ухрахдаа ялгаврыг нэмэхгүй, хасна.", "Going back, subtract the difference instead of adding it.")),
                    (m(Q(y - (p - 1) * (z - y))), "steps", (f"Хоёр цэгийн хооронд нэг биш, ${q-p}$ алхам бий.", f"There are ${q-p}$ steps between the two points, not one."))],
             (f"${an(p)} = {y}$, ${an(q)} = {z}$. $d = \\frac{{{z} - {par(y)}}}{{{q} - {p}}} = {rat(d)}$, $a_1 = {y} - {p-1} \\cdot {fac(d)} = {rat(a)}$.",) * 2,
             ("Хоёр цэгийн өндрийн ялгаврыг алхмын тоонд хувааж $d$-г олоорой.", "Divide the difference in height by the number of steps to find $d$."),
             [f"Eq({S(a)}+{p-1}*{S(d)}, {y})", f"Eq({S(a)}+{q-1}*{S(d)}, {z})"], fig=plane(x=(-1, 8), y=(-2, 6), points=[(p, y), (q, z)]))


@A.kind("reverse", 2, [(7, 32, 4), (50, 14, 5), (-9, 19, 3)])
def _(a, b, k):
    d = Q(b - a, k + 1)
    hi, lo = max(a, b), min(a, b)
    e = abs(d)
    return P(f"${a}$ ба ${b}$ хоёрын хооронд ${k}$ тоо тавихад бүх ${k+2}$ тоо арифметик прогресс үүсгэв. Тавьсан тоонуудын хамгийн ихийг олоорой.", f"${k}$ numbers are put between ${a}$ and ${b}$ so that all ${k+2}$ numbers form an arithmetic sequence. Find the greatest of the numbers put in.",
             m(hi - e), [(m(hi - Q(hi - lo, k)), "steps", (f"${k}$ тоо тавихад ${k}$ биш, ${k+1}$ алхам гарна.", f"Putting in ${k}$ numbers makes ${k+1}$ steps, not ${k}$.")),
                         (m(lo + e), "order", ("Энэ нь тавьсан тоонуудын хамгийн бага нь.", "That is the least of the numbers put in.")), (m(e), "ratio", ("Энэ нь хөрш хоёр тооны зай. Тоог нь олоорой.", "That is the distance between neighbours. Find the number itself."))],
             (f"${k+1}$ алхам: $d = \\frac{{{b} - {par(a)}}}{{{k+1}}} = {rat(d)}$. Тавьсан тоонууд: ${j([a + i * d for i in range(1, k + 1)])}$. Хамгийн их нь ${rat(hi-e)}$.", f"There are ${k+1}$ steps: $d = \\frac{{{b} - {par(a)}}}{{{k+1}}} = {rat(d)}$. The numbers put in are ${j([a + i * d for i in range(1, k + 1)])}$. The greatest is ${rat(hi-e)}$."),
             (f"Нийт ${k+2}$ тооны хооронд хэдэн зай байгаа вэ?", f"How many gaps are there among ${k+2}$ numbers?"), [f"Eq({a}+{k+1}*{S(d)}, {b})", f"Eq({hi}-Abs({b}-({a}))/{k+1}, {S(hi-e)})"])


@A.kind("find-the-mistake", 2, [(2, 5, 14, 10, ("Номин", "Nomin")), (6, 5, 22, 10, ("Батбаяр", "Batbayar")), (-3, 7, 21, 14, ("Сувдаа", "Suvdaa"))])
def _(a, p, y, q, nm):
    d = Q(y - a, p - 1)
    v = ap(a, d, q)
    assert q == 2 * p and v != 2 * y
    return P(f"Арифметик прогрессийн $a_1 = {a}$, ${an(p)} = {y}$. {nm[0]} «${q} = 2 \\cdot {p}$ тул ${an(q)} = 2 \\cdot {y} = {2*y}$» гэжээ. Алдааг засаж, ${an(q)}$ гишүүнийг олоорой.", f"An arithmetic sequence has $a_1 = {a}$ and ${an(p)} = {y}$. {nm[1]} says, “${q} = 2 \\cdot {p}$, so ${an(q)} = 2 \\cdot {y} = {2*y}$.” Correct the mistake and find ${an(q)}$.",
             m(v), [(m(2 * y), "claim", ("Дугаар хоёр дахин ихсэхэд гишүүн хоёр дахин ихсэх албагүй. Нэмэгдэх нь алхмууд.", "Doubling the position does not have to double the term. It is steps that are added.")), (m(v + d), "steps"),
                    (m(v - d), "steps", (f"${an(p)}$ гишүүнээс ${an(q)}$ хүртэл ${q-p}$ алхам бий. Нэг алхам дутуу байна.", f"From ${an(p)}$ to ${an(q)}$ there are ${q-p}$ steps. One is missing."))],
             (f"$d = \\frac{{{y} - {par(a)}}}{{{p-1}}} = {rat(d)}$. ${an(q)} = {y} + {q-p} \\cdot {rat(d)} = {rat(v)}$.",) * 2,
             ("Эхлээд $d$-г олоод, шаардлагатай тооны алхам нэмээрэй.", "Find $d$ first, then add the right number of steps."), [f"Eq({a}+{p-1}*{S(d)}, {y})", f"Eq({a}+{q-1}*{S(d)}, {S(v)})"])


@A.kind("modelling", 3, [(3, 92, 7, 120, 200), (4, 98, 9, 128, 210), (2, 85, 6, 105, 190)])
def _(p, y, q, z, mx):
    d = Q(z - y, q - p)
    a = y - (p - 1) * d
    n = int((mx - a) // d) + 1
    H = lambda k: rat(ap(a, d, k))
    t = lambda h, w: table([h, f"${p}$", f"${q}$"], [[w, f"${y}$", f"${z}$"]])
    return P(f"Ижил сандлуудыг дээр дээрээс нь давхарлав. Хүснэгтэд овоолгын өндрийг өгчээ.{t('Сандлын тоо', 'Өндөр (см)')}Өндөр нь ${mx}$ см-ээс хэтрэхгүй байхаар хамгийн олондоо хэдэн сандал давхарлах вэ?", f"Equal chairs are stacked on top of each other. The table gives the height of the stack.{t('Number of chairs', 'Height (cm)')}At most how many chairs can be stacked if the height may not go over ${mx}$ cm?",
             m(n), [(m(n - 1), "steps", ("Энэ нь эхний сандал дээр нэмж тавьсан сандлын тоо. Эхний сандлыг бас тоолно.", "That is the number of chairs added on top of the first. Count the first chair too.")),
                    (m(n + 1), "count", (f"${n+1}$ сандлын өндөр ${H(n+1)}$ см болж хэтэрнэ.", f"${n+1}$ chairs are ${H(n+1)}$ cm high, which is too much.")), (m(int(mx // d)), "steps", (f"Эхний сандлын өндөр ${rat(d)}$ см биш. Зөвхөн нэмсэн сандал бүр ${rat(d)}$ см нэмнэ.", f"The first chair is not ${rat(d)}$ cm high. Only every added chair adds ${rat(d)}$ cm."))],
             (f"$d = \\frac{{{z} - {y}}}{{{q} - {p}}} = {rat(d)}$, $a_1 = {rat(a)}$. ${an(n)} = {H(n)}$, ${an(n+1)} = {H(n+1)}$. Иймд ${n}$ сандал.", f"$d = \\frac{{{z} - {y}}}{{{q} - {p}}} = {rat(d)}$ and $a_1 = {rat(a)}$. ${an(n)} = {H(n)}$, ${an(n+1)} = {H(n+1)}$. So ${n}$ chairs."),
             ("Нэг сандал нэмэхэд өндөр хэдэн сантиметрээр нэмэгдэх вэ?", "By how many centimetres does one more chair raise the stack?"), [f"{S(ap(a, d, n))} <= {mx}", f"{S(ap(a, d, n+1))} > {mx}", f"Eq({S(a)}+{q-1}*{S(d)}, {z})"])


@A.kind("multi-step", 3, [(50, 8, -7), (100, 9, -12), (28, 6, -5)])
def _(a, k, d):
    assert [t for t in range(-60, 0) if a + (k - 1) * t > 0 > a + k * t] == [d]
    return P(f"Арифметик прогрессийн $a_1 = {a}$, ялгавар $d$ нь бүхэл тоо. ${an(k)} > 0$, харин ${an(k+1)} < 0$. $d$-г олоорой.", f"An arithmetic sequence has $a_1 = {a}$, and its difference $d$ is an integer. ${an(k)} > 0$ but ${an(k+1)} < 0$. Find $d$.",
             m(d), [(m(d + 1), "count", (f"Энэ үед ${an(k+1)} = {a + k*(d+1)}$ болж, сөрөг гарахгүй.", f"Then ${an(k+1)} = {a + k*(d+1)}$, which is not negative.")), (m(d - 1), "count", (f"Энэ үед ${an(k)} = {a + (k-1)*(d-1)}$ болж, эерэг гарахгүй.", f"Then ${an(k)} = {a + (k-1)*(d-1)}$, which is not positive.")),
                    (m(-d), "sign", ("Гишүүд эерэгээс сөрөг болж байгаа тул прогресс буурна.", "The terms go from positive to negative, so the sequence decreases."))],
             (f"${a} + {k-1}d > 0$ тул $d > -{rat(Q(a, k-1))}$. ${a} + {k}d < 0$ тул $d < -{rat(Q(a, k))}$. Энэ завсарт ганц бүхэл тоо бий: $d = {d}$.", f"${a} + {k-1}d > 0$ gives $d > -{rat(Q(a, k-1))}$. ${a} + {k}d < 0$ gives $d < -{rat(Q(a, k))}$. Only one integer lies between: $d = {d}$."),
             ("Хоёр нөхцөлийг $d$-ийн хоёр тэнцэтгэл биш болгоорой.", "Turn the two conditions into two inequalities for $d$."), [f"{a}+{k-1}*({d}) > 0", f"{a}+{k}*({d}) < 0"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Арифметик цуваа", "Arithmetic series"),
         ("$S_n$ бол эхний $n$ гишүүний нийлбэр.", "$S_n$ is the sum of the first $n$ terms."),
         ("Арифметик цувааны гишүүдийг тоолж, нийлбэрийг хосолж олох.", "Count the terms of an arithmetic series and find its sum by pairing."),
         ("$S_n = \\frac{n}{2}(a_1 + a_n)$: $n$ нь нэмж байгаа гишүүдийн тоо.", "$S_n = \\frac{n}{2}(a_1 + a_n)$, where $n$ is the number of terms added."))


@B.kind("stripped-drill", 1, [(12, 5, 97), (-20, 4, 60), (75, -3, 6)])
def _(a, d, l):
    n = (l - a) // d + 1
    assert ap(a, d, n) == l
    return P(f"${plus([a, a + d, a + 2 * d], l)}$ арифметик цуваа хэдэн гишүүнтэй вэ? Нийлбэрийг бодох шаардлагагүй.", f"How many terms does the arithmetic series ${plus([a, a + d, a + 2 * d], l)}$ have? You do not need the sum.",
             m(n), [(m(n - 1), "count", ("Энэ нь алхмын тоо. Гишүүд үүнээс нэгээр олон.", "That is the number of steps. There is one more term than steps.")), (m(n + 1), "count"), (m(abs(l - a)), "steps", (f"Захын тоонуудын ялгаврыг ${abs(d)}$ гэсэн алхамд хуваагаагүй байна.", f"The difference of the end numbers was not divided by the step of ${abs(d)}$."))],
             (f"$d = {d}$, алхмын тоо $\\frac{{{l} - {par(a)}}}{{{d}}} = {n-1}$, гишүүний тоо ${n-1} + 1 = {n}$.", f"$d = {d}$, the number of steps is $\\frac{{{l} - {par(a)}}}{{{d}}} = {n-1}$ and the number of terms is ${n-1} + 1 = {n}$."),
             ("Эхний гишүүнээс сүүлийнх хүртэл хэдэн алхам хийх вэ?", "How many steps lead from the first term to the last?"), [f"Eq({a}+({d})*({n}-1), {l})"])


@B.kind("figure", 2, [(2, 3, 20), (3, 2, 30), (1, 4, 15)])
def _(a, d, n):
    L = 2 * a + 3 * d
    r = [a + i * d for i in range(4)]
    stair = [(0, 4)]
    for i, w in enumerate(r):
        stair += [(w, 4 - i), (w, 3 - i)]
    stair.append((0, 0))
    v = ap(a, d, n)
    return P(f"Зурагт будсан дүрс ба түүнийг эргүүлсэн ижил дүрс хоёр нийлж тэгш өнцөгт болжээ. Будсан дүрсийн мөрүүд дээрээсээ доош ${j(r)}$ нэгж квадраттай. Будсан дүрсийг энэ журмаар ${n}$ мөр болтол үргэлжлүүлж, мөн ижил дүрстэй нь нийлүүлэв. Гарсан тэгш өнцөгтийн хэвтээ тал хэдэн нэгж урт вэ?", f"In the figure a shaded shape and an equal shape, turned round, make a rectangle. From top to bottom the shaded rows have ${j(r)}$ unit squares. The shaded shape is continued in the same way to ${n}$ rows and joined with its equal. How many units long is the horizontal side of the rectangle?",
             m(a + v), [(m(v), "last-term", (f"Энэ нь будсан дүрсийн хамгийн доод мөр. Түүний хажууд ${a}$ квадрат бий.", f"That is the bottom row of the shaded shape. Beside it there {'is' if a == 1 else 'are'} ${a}$ more.")), (m(a + v + d), "steps"),
                        (m(sa(a, d, n)), "sum", ("Энэ нь будсан дүрсийн бүх квадратын тоо. Зөвхөн талын уртыг асуусан.", "That is the number of squares in the whole shaded shape. Only the length of the side is asked."))],
             (f"Доод мөрөнд ${an(n)} = {a} + {n-1} \\cdot {d} = {rat(v)}$ будсан квадрат байна. Түүнтэй нэг мөрөнд эргүүлсэн дүрсийн хамгийн богино мөр буюу ${a}$ квадрат орно: ${rat(v)} + {a} = {rat(a+v)}$.", f"The bottom row has ${an(n)} = {a} + {n-1} \\cdot {d} = {rat(v)}$ shaded squares. Beside it lies the shortest row of the turned shape, ${a}$: ${rat(v)} + {a} = {rat(a+v)}$."),
             ("Нэг мөрөнд будсан ба будаагүй хэдэн квадрат байгааг хараарай. Бүх мөрөнд энэ нийлбэр ижил.", "Look at the shaded and the unshaded squares in one row. Their total is the same in every row."), [f"Eq({a}+({a}+{n-1}*{d}), {S(a+v)})"],
             fig=plane(x=(0, L), y=(0, 4), bare=True, regions=[stair], paths=[stair + [(0, 4)], [(0, 4), (L, 4), (L, 0), (0, 0)]]))


@B.kind("multi-step", 2, [(4, 3, 10, 30), (50, -2, 6, 25), (-7, 5, 8, 20)])
def _(a, d, p, q):
    x, y, n = ap(a, d, p), ap(a, d, q), q - p + 1
    v = n * (x + y) / 2
    return P(f"$a_1 = {a}$, $d = {d}$ байх арифметик прогрессийн ${an(p)} + {an(p+1)} + \\ldots + {an(q)}$ нийлбэрийг олоорой.", f"An arithmetic sequence has $a_1 = {a}$ and $d = {d}$. Find the sum ${an(p)} + {an(p+1)} + \\ldots + {an(q)}$.",
             m(v), [(m((n - 1) * (x + y) / 2), "count", (f"${q} - {p} = {q-p}$ нь алхмын тоо. Гишүүн нэгээр олон.", f"${q} - {p} = {q-p}$ is the number of steps. There is one more term.")),
                    (m(q * (x + y) / 2), "count", (f"${q}$ нь сүүлийн гишүүний дугаар. Нэмж байгаа гишүүдийн тоо биш.", f"${q}$ is the position of the last term, not the number of terms added.")),
                    (m(sa(a, d, q)), "sum", (f"Энэ нь $S_{{{q}}}$. ${an(p)}$ гишүүнээс өмнөх гишүүд бас орсон байна.", f"That is $S_{{{q}}}$. It also contains the terms before ${an(p)}$."))],
             (f"${an(p)} = {rat(x)}$, ${an(q)} = {rat(y)}$, гишүүний тоо ${q} - {p} + 1 = {n}$. Нийлбэр: $\\frac{{{n}}}{{2}}({rat(x)} + {rat(y)}) = {rat(v)}$.", f"${an(p)} = {rat(x)}$, ${an(q)} = {rat(y)}$ and there are ${q} - {p} + 1 = {n}$ terms. The sum is $\\frac{{{n}}}{{2}}({rat(x)} + {rat(y)}) = {rat(v)}$."),
             ("Эхний ба сүүлийн нэмэгдэхүүнийг олж, хэдэн гишүүн байгааг тоолоорой.", "Find the first and the last number added and count the terms."), [f"Eq(Sum({a}+({d})*(k-1), (k, {p}, {q})).doit(), {S(v)})"])


@B.kind("modelling", 3, [(30, 5, 20), (20, 4, 25), (50, 10, 16)])
def _(a, d, n):
    s = sa(a, d, n)
    b, c = Q(2 * a, d) - 1, 2 * s / d
    o = n + b
    k = lambda v: big(int(v) * 1000)
    U = ("м", "m")
    return P(f"Худаг өрөмдөхөд эхний метр ${k(a)}$ төгрөг, дараагийн метр бүр өмнөхөөсөө ${k(d)}$ төгрөгөөр илүү үнэтэй. Нийт ${k(s)}$ төгрөг төлсөн бол худаг хэдэн метр гүн вэ?", f"Drilling a well costs ${k(a)}$ tugriks for the first metre, and every next metre costs ${k(d)}$ tugriks more than the one before. The bill was ${k(s)}$ tugriks. How many metres deep is the well?",
             u(n, U), [(u(o, U), "sign", (f"Тэгшитгэлийн нөгөө шийд $-{rat(o)}$. Тэмдгийг нь зүгээр хаяж болохгүй. Гүн сөрөг тоо байх боломжгүй.", f"The other root is $-{rat(o)}$. Its sign cannot simply be dropped, and a depth is not negative.")),
                       (u(n - 1, U), "count", (f"${n-1}$ метрт ${k(sa(a, d, n-1))}$ төгрөг төлнө.", f"${n-1}$ metres cost ${k(sa(a, d, n-1))}$ tugriks.")), (u(n + 1, U), "count", (f"${n+1}$ метрт ${k(sa(a, d, n+1))}$ төгрөг төлнө.", f"${n+1}$ metres cost ${k(sa(a, d, n+1))}$ tugriks."))],
             (f"Гүнийг $n$ гэж, мөнгийг мянган төгрөгөөр бичье: $\\frac{{n}}{{2}}(2 \\cdot {a} + (n - 1) \\cdot {d}) = {rat(s)}$, $n^2 + {rat(b)}n - {rat(c)} = 0$, $(n - {n})(n + {rat(o)}) = 0$. $n > 0$ тул $n = {n}$.", f"Let the depth be $n$ and count in thousands of tugriks: $\\frac{{n}}{{2}}(2 \\cdot {a} + (n - 1) \\cdot {d}) = {rat(s)}$, $n^2 + {rat(b)}n - {rat(c)} = 0$, $(n - {n})(n + {rat(o)}) = 0$. Since $n > 0$, $n = {n}$."),
             ("Гүнийг $n$ гэвэл $S_n$ нь $n$-ийн квадрат илэрхийлэл болно.", "Let the depth be $n$. Then $S_n$ is a quadratic in $n$."), [f"Eq(Sum({a}+{d}*(k-1), (k, 1, {n})).doit(), {S(s)})", f"Eq({n}**2+{S(b)}*{n}-{S(c)}, 0)"])


@B.kind("explain", 3, [(("$d > 0$ бол $S_5 > S_4$", "If $d > 0$, then $S_5 > S_4$."), SO, ("$S_5 - S_4 = a_5$. $1,\\ 2,\\ 3,\\ \\ldots$ прогрессийн $a_5$ эерэг, харин $-10,\\ -9,\\ -8,\\ \\ldots$ прогрессийн $a_5$ сөрөг.", "$S_5 - S_4 = a_5$. For $1,\\ 2,\\ 3,\\ \\ldots$ the term $a_5$ is positive, but for $-10,\\ -9,\\ -8,\\ \\ldots$ it is negative."), ("$S_5 - S_4$ ялгавар аль гишүүнтэй тэнцүү вэ?", "What term is the difference $S_5 - S_4$ equal to?"), ["Eq(Sum(k, (k,1,5)).doit()-Sum(k, (k,1,4)).doit(), 5)", "Sum(k-11, (k,1,5)).doit() < Sum(k-11, (k,1,4)).doit()"]),
                       (("$a_1 > 0$, $d > 0$ бол $S_{10} = 2S_5$", "If $a_1 > 0$ and $d > 0$, then $S_{10} = 2S_5$."), NE, ("$a_6,\\ \\ldots,\\ a_{10}$ гишүүн бүрийг $a_1,\\ \\ldots,\\ a_5$ доторх харгалзах гишүүнтэй нь жишвэл $5d$-ээр их. Иймд $S_{10} = 2S_5 + 25d > 2S_5$.", "Each of $a_6,\\ \\ldots,\\ a_{10}$ is $5d$ more than the matching one of $a_1,\\ \\ldots,\\ a_5$. So $S_{10} = 2S_5 + 25d > 2S_5$."), ("Эхний таван гишүүнийг дараагийн таван гишүүнтэй нэг нэгээр нь жишээрэй.", "Compare the first five terms with the next five, one by one."), ["Eq(expand(Sum(x+y*(k-1), (k,1,10)).doit() - 2*Sum(x+y*(k-1), (k,1,5)).doit()), 25*y)"]),
                       (("$S_9 = 9a_5$", "$S_9 = 9a_5$."), AL, ("$a_1 + a_9 = a_2 + a_8 = a_3 + a_7 = a_4 + a_6 = 2a_5$. Дөрвөн хос ба дундах гишүүн нийлээд $9a_5$.", "$a_1 + a_9 = a_2 + a_8 = a_3 + a_7 = a_4 + a_6 = 2a_5$. The four pairs and the middle term make $9a_5$."), ("Захын гишүүдийг хосолж, дундах гишүүнтэй жишээрэй.", "Pair the terms from the two ends and compare them with the middle term."), ["Eq(expand(Sum(x+y*(k-1), (k,1,9)).doit()), 9*x+36*y)"])])
def _(cl, ans, why, hint, chk):
    others = [(w, "asn") for w in (AL, SO, NE) if w != ans]
    return P(f"Арифметик прогрессийн тухай «{cl[0]}» гэж хэлжээ. Энэ хэзээ үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариуны нэгийг бичээрэй.", f"Someone says about arithmetic sequences: “{cl[1]}” How often is this true? Answer with one of the words always, sometimes, never.",
             ans, others + [(("мэдээлэл дутуу", "not enough information"), "asn-info")], why, hint, chk)


@B.kind("multi-step", 4, [(36, 5, 8, -6), (24, 6, 11, -3), (-35, 4, 11, 5)])
def _(a, p, q, d):
    c = (p + q + 1) // 2
    assert sa(a, d, p) == sa(a, d, q)
    return P(f"Арифметик прогрессийн $a_1 = {a}$, $S_{{{p}}} = S_{{{q}}}$. Ялгавар $d$-г олоорой.", f"An arithmetic sequence has $a_1 = {a}$ and $S_{{{p}}} = S_{{{q}}}$. Find the difference $d$.",
             m(d), [(m(-d), "sign", (f"Энэ үед $a_1$-ээс хойших гишүүд тэгээс холдох тул ${an(c)} = 0$ болохгүй.", f"Then the terms move away from zero after $a_1$, so ${an(c)}$ is not $0$.")),
                    (m(Q(-a, c)), "steps", (f"${an(c)} = a_1 + {c-1}d$. $d$-г ${c}$ удаа биш, ${c-1}$ удаа нэмнэ.", f"${an(c)} = a_1 + {c-1}d$. The difference is added ${c-1}$ times, not ${c}$.")),
                    (m(Q(-a, p - 1)), "order", (f"Тэг болох гишүүн нь ${an(p)}$ биш. ${an(p+1)} + \\ldots + {an(q)}$ нийлбэр тэг.", f"It is not ${an(p)}$ that is zero. It is the sum ${an(p+1)} + \\ldots + {an(q)}$."))],
             (f"$S_{{{q}}} - S_{{{p}}} = {an(p+1)} + \\ldots + {an(q)} = 0$. Эдгээр ${q-p}$ гишүүний дундах нь ${an(c)} = 0$. ${a} + {c-1}d = 0$, $d = {d}$.", f"$S_{{{q}}} - S_{{{p}}} = {an(p+1)} + \\ldots + {an(q)} = 0$. The middle one of these ${q-p}$ terms is ${an(c)} = 0$. ${a} + {c-1}d = 0$, so $d = {d}$."),
             (f"$S_{{{q}}}$ нийлбэрт $S_{{{p}}}$ дээр аль гишүүд нэмэгдсэн бэ?", f"What terms does $S_{{{q}}}$ have besides those in $S_{{{p}}}$?"), [f"Eq(Sum({a}+({d})*(k-1), (k,1,{p})).doit(), Sum({a}+({d})*(k-1), (k,1,{q})).doit())"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Геометр прогресс", "Geometric sequences"),
         ("Дараалсан хоёр гишүүний харьцаа $r$ тогтмол.", "The ratio $r$ of neighbouring terms is constant."),
         ("Геометр прогрессийн гишүүн, харьцааг бүхэл, бутархай, язгууртай тоогоор олох.", "Find terms and ratios of geometric sequences with whole numbers, fractions and roots."),
         ("$a_n = a_1 \\cdot r^{n-1}$. Дурын хоёр гишүүний хооронд: $a_q = a_p \\cdot r^{q-p}$.", "$a_n = a_1 \\cdot r^{n-1}$. Between any two terms: $a_q = a_p \\cdot r^{q-p}$."))


@C.kind("recall", 2, [("\\sqrt{2},\\ 2,\\ 2\\sqrt{2}", 9, "\\sqrt{2}", "16\\sqrt{2}", "16", "32", "9\\sqrt{2}", "(\\sqrt{2})^8 = 16", "sqrt(2)", "sqrt(2)", "16*sqrt(2)"),
                      ("2,\\ 2i,\\ -2", 15, "i", "-2", "2i", "-2i", "2", "i^{14} = i^2 = -1", "2", "I", "-2"),
                      ("3,\\ 3\\sqrt{3},\\ 9", 8, "\\sqrt{3}", "81\\sqrt{3}", "81", "243", "24\\sqrt{3}", "(\\sqrt{3})^7 = 27\\sqrt{3}", "3", "sqrt(3)", "81*sqrt(3)")])
def _(t, k, r, v, less, more, oth, pw, sa_, sr, sv):
    im = r == "i"
    return P(f"${t},\\ \\ldots$ геометр прогрессийн ${an(k)}$ гишүүнийг хураангуй хэлбэрээр бичээрэй." + (" $i$ нь хуурмаг нэгж." if im else ""), f"For the geometric sequence ${t},\\ \\ldots$ write ${an(k)}$ in its simplest form." + (" Here $i$ is the imaginary unit." if im else ""),
             m(v), [(m(less), "steps", (f"Энэ нь ${an(k-1)}$. Харьцаагаар ${k-1}$ удаа үржүүлнэ.", f"That is ${an(k-1)}$. Multiply by the ratio ${k-1}$ times.")), (m(more), "steps", (f"Энэ нь ${an(k+1)}$. Эхний гишүүнд харьцаа ороогүй.", f"That is ${an(k+1)}$. The first term contains no factor of the ratio.")),
                    (m(oth), "sign" if im else "family", (f"$i^2 = -1$. Зэргийн тэмдгийг шалгаарай." if im else "Харьцааг зэрэг дэвшүүлэхийн оронд дугаараар үржүүлжээ.", f"$i^2 = -1$. Check the sign of the power." if im else "The ratio was multiplied by a position number instead of raised to a power."))],
             (f"$r = {r}$. ${an(k)} = a_1 \\cdot r^{{{k-1}}}$, ${pw}$. Иймд ${an(k)} = {v}$.", f"$r = {r}$. ${an(k)} = a_1 \\cdot r^{{{k-1}}}$ and ${pw}$. So ${an(k)} = {v}$."),
             ("Хоёр дахь гишүүнийг эхнийхэд хувааж харьцааг олоорой.", "Divide the second term by the first to find the ratio."), [f"Eq(expand({sa_}*({sr})**{k-1}), {sv})"])


@C.kind("reverse", 2, [(3, 48, 2), (2, 162, 3), (64, 4, Q(1, 2))])
def _(a, b, r):
    r = Q(r)
    v = [a * r ** i for i in (1, 2, 3)]
    d = Q(b - a, 4)
    return P(f"${a}$ ба ${b}$ хоёрын хооронд эерэг гурван тоо тавихад таван тоо энэ дарааллаараа геометр прогресс үүсгэв. Тавьсан гурван тоог дарааллаар нь бичээрэй.", f"Three positive numbers are put between ${a}$ and ${b}$ so that the five numbers, in this order, form a geometric sequence. Write the three numbers in their order.",
             m(j(v)), [(m(j([a + i * d for i in (1, 2, 3)])), "family", ("Энд тогтмол тоо нэмсэн байна. Геометр прогресст тогтмол тоогоор үржүүлнэ.", "A fixed number was added here. In a geometric sequence we multiply by a fixed number.")),
                       (m(j([a * r ** (2 * i) for i in (1, 2, 3)])), "steps", (f"Энэ нь $r^4$-ийн оронд $r^2 = {rat(r**4)}$ гэж авсан үеийн хариу. ${a}$ ба ${b}$ хоёрын хооронд дөрвөн алхам бий.", f"That comes from $r^2 = {rat(r**4)}$ instead of $r^4$. From ${a}$ to ${b}$ there are four steps.")),
                       (m(j([a, a * r, a * r * r])), "order", (f"${a}$ нь өгсөн тоо. Зөвхөн хооронд нь тавьсан гурван тоог бичнэ.", f"${a}$ is given. Write only the three numbers put in between."))],
             (f"${a} \\cdot r^4 = {b}$, $r^4 = {rat(r**4)}$. Тоонууд эерэг тул $r = {rat(r)}$. Тавьсан тоонууд: ${j(v)}$.", f"${a} \\cdot r^4 = {b}$, $r^4 = {rat(r**4)}$. The numbers are positive, so $r = {rat(r)}$. The numbers put in are ${j(v)}$."),
             (f"{W(a, 'abl')} эхлээд ${b}$ хүртэл харьцаагаар хэдэн удаа үржүүлэх вэ?", f"How many times do we multiply by the ratio to get from ${a}$ to ${b}$?"), [f"Eq({a}*{S(r)}**4, {b})"])


def _nest(lab):
    p = {"a": (0, 0), "b": (8, 0), "c": (8, 8), "d": (0, 8), "e": (4, 0), "f": (8, 4), "g": (4, 8), "h": (0, 4), "p": (2, 2), "q": (6, 2), "r": (6, 6), "s": (2, 6)}
    o = [seg("a", "b", lab)] + [seg(x, y) for x, y in ("bc", "cd", "da", "ef", "fg", "gh", "he", "pq", "qr", "rs", "sp")]
    return geo_fig(p, o, height=170)


@C.kind("figure", 3, [(8, 6, "\\sqrt{2}", 2), (12, 5, "3", 9), (16, 6, "2\\sqrt{2}", 8)])
def _(s, k, v, sq):
    prev = {(8, 6): "2", (12, 5): "3\\sqrt{2}", (16, 6): "4"}[(s, k)]
    nxt = {(8, 6): "1", (12, 5): "\\frac{3\\sqrt{2}}{2}", (16, 6): "2"}[(s, k)]
    return P(f"Квадратын талуудын дундаж цэгийг холбож дараагийн квадратыг байгуулна. Зурагт эхний гурван квадратыг үзүүлэв. Гадна талын квадратын тал ${s}$ нэгж. Энэ үйлдлийг үргэлжлүүлбэл ${k}$ дахь квадратын талын урт хэд вэ? Гадна талын квадратыг нэг дэх гэж тоолно. Шаардлагатай бол хураангуй язгуур хэлбэрээр бичээрэй.",
             f"The midpoints of the sides of a square are joined to make the next square. The figure shows the first three squares. The side of the outer square is ${s}$ units. Going on in this way, how long is the side of square number ${k}$? The outer square is number one. If needed, write a simplified root.",
             m(v), [(m(prev), "steps", ("Нэг алхам дутуу хийжээ.", "That is one step short.")), (m(nxt), "steps", ("Нэг алхам илүү хийжээ. Гадна талын квадратад нэг ч алхам хийдэггүй.", "That is one step too many. The outer square takes no step.")),
                    (m(Q(s, 2 ** (k - 1))), "ratio", ("Талын урт алхам бүрд хоёр дахин багасахгүй. Хоёр дахин багасдаг нь талбай.", "The side is not halved in each step. It is the area that is halved."))],
             (f"Талбай алхам бүрд хоёр дахин багасах тул талын харьцаа $r = \\frac{{1}}{{\\sqrt{{2}}}}$. ${an(k)} = {s} \\cdot \\left(\\frac{{1}}{{\\sqrt{{2}}}}\\right)^{{{k-1}}} = {v}$.", f"The area is halved in each step, so the ratio of the sides is $r = \\frac{{1}}{{\\sqrt{{2}}}}$. ${an(k)} = {s} \\cdot \\left(\\frac{{1}}{{\\sqrt{{2}}}}\\right)^{{{k-1}}} = {v}$."),
             ("Дотор талын квадратын талыг тэгш өнцөгт гурвалжнаас Пифагорын теоремоор олоорой.", "Find the side of the inner square from a right triangle with the Pythagorean theorem."), [f"Eq({s}**2*Rational(1,2)**{k-1}, {sq})"], fig=_nest(str(s)))


@C.kind("find-the-mistake", 3, [(40, 20, ("Батболд", "Batbold")), (50, 10, ("Уянга", "Uyanga")), (64, 25, ("Тэмүүжин", "Temuujin"))])
def _(v, p, nm):
    q, w = Q(100 - p, 100), Q(p, 100)
    D = lambda x: f"${dec(x)}$"
    a = v * q ** 3
    return P(f"Машины үнэ жил бүр өмнөх жилийнхээсээ ${p}\\%$-иар буурдаг. Эхний жилийн эхэнд үнэ нь ${v}$ сая төгрөг байв. {nm[0]} $n$ дүгээр жилийн эхэн дэх үнийг $a_n = {v} \\cdot {dec(w)}^{{n-1}}$ сая төгрөг гэж бичжээ. Алдааг засаж, $a_4$-ийг сая төгрөгөөр олоорой.", f"The price of a car falls every year by ${p}\\%$ of its price a year earlier. At the start of the first year it was ${v}$ million tugriks. {nm[1]} wrote the price at the start of year $n$ as $a_n = {v} \\cdot {dec(w)}^{{n-1}}$ million tugriks. Correct the mistake and find $a_4$ in millions of tugriks.",
             D(a), [(D(v * w ** 3), "claim", (f"${dec(w)}$ нь буурсан хэсэг. Үнэ үлдсэн хэсгээр үржигдэнэ.", f"${dec(w)}$ is the part that is lost. The price is multiplied by the part that is left.")),
                    (D(v * q ** 4), "steps", ("Дөрөв дүгээр жилийн эхэнд үнэ гурван удаа л буурсан.", "By the start of year four the price has fallen only three times.")),
                    (D(v - 3 * v * w), "family", ("Жил бүр ижил дүнгээр биш, ижил хувиар буурна.", "It falls by the same percent every year, not by the same amount."))],
             (f"$r = 1 - {dec(w)} = {dec(q)}$. $a_4 = {v} \\cdot {dec(q)}^3 = {dec(a)}$.",) * 2,
             ("Жилийн эцэст үнийн хэдэн хувь нь үлдэх вэ?", "What percent of the price is left at the end of a year?"), [f"Eq({v}*(1-Rational({p},100))**3, {S(a)})"])


@C.kind("multi-step", 3, [(8, 216, 3), (15, 120, 2), (-8, 64, -2)])
def _(p, s, r):
    a = Q(p, 1 + r)
    return P(f"Геометр прогрессийн $a_1 + a_2 = {p}$, $a_4 + a_5 = {s}$. $a_1$ гишүүнийг олоорой.", f"A geometric sequence has $a_1 + a_2 = {p}$ and $a_4 + a_5 = {s}$. Find $a_1$.",
             m(a), [(m(r), "ratio", ("Энэ нь харьцаа. Түүнийг эхний нөхцөлд орлуулаарай.", "That is the ratio. Put it into the first condition.")), (m(a * r), "order", ("Энэ нь $a_2$.", "That is $a_2$.")),
                    (m(Q(p, 1 + r ** 3)), "steps", (f"${r**3}$ нь $r$ биш, $r^3$.", f"${r**3}$ is $r^3$, not $r$."))],
             (f"$a_4 + a_5 = r^3(a_1 + a_2)$. $r^3 = \\frac{{{s}}}{{{p}}} = {r**3}$, $r = {r}$. $a_1(1 + r) = {p}$, $a_1 = {rat(a)}$.",) * 2,
             ("$a_4 + a_5$ нийлбэрээс $r^3$ үржигдэхүүнийг хаалтын өмнө гаргаарай.", "Take the factor $r^3$ out of the sum $a_4 + a_5$."), [f"Eq({S(a)}*(1+({r})), {p})", f"Eq({S(a)}*({r})**3+{S(a)}*({r})**4, {s})"])


@C.kind("modelling", 4, [(440, 6, "440\\sqrt{2}", [("440\\sqrt[3]{2}", "3")], "\\frac{6}{12} = \\frac{1}{2}", 1, 2), (440, 18, "880\\sqrt{2}", [("440\\sqrt{2}", "6")], "\\frac{18}{12} = \\frac{3}{2}", 3, 2), (220, 4, "220\\sqrt[3]{2}", [("220\\sqrt{2}", "6")], "\\frac{4}{12} = \\frac{1}{3}", 1, 3)])
def _(f, k, v, ot, ex, num, den):
    t = lambda h, w: table([h, "$0$", "$12$", "$24$"], [[w, f"${f}$", f"${2*f}$", f"${4*f}$"]])
    o = ot[0][0]
    fb = {6: (4, 6), 18: (6, 18), 4: (6, 4)}[k][0]
    return P(f"Төгөлдөр хуурын товчнуудыг зүүнээс баруун тийш хар, цагаангүй дараалуулан тоолоход дууных нь давтамж геометр прогресс үүсгэнэ. Нэг товчноос хэдэн товч баруун тийш явсан, тэр товчны давтамж хэд болохыг хүснэгтэд өгөв.{t('Товч', 'Гц')}${k}$ товч баруун тийш явахад давтамж хэдэн Гц болох вэ? Хураангуй язгуур хэлбэрээр бичээрэй.", f"Counted one after another from left to right, black and white alike, the keys of a piano have frequencies that form a geometric sequence. The table shows how many keys we have moved to the right from one key and the frequency there.{t('Keys', 'Hz')}What is the frequency in Hz after moving ${k}$ keys to the right? Write it as a simplified root.",
             m(v), [(m(Q(f) + Q(f * k, 12)), "family", ("Давтамж товч бүрд ижил тоогоор нэмэгдэхгүй. Ижил тоогоор үржигдэнэ.", "The frequency does not grow by the same number at each key. It is multiplied by the same number.")),
                    (m(o), "steps", (f"Энэ нь ${fb}$ товч явсан үеийн давтамж.", f"That is the frequency after ${fb}$ keys.")), (m(2 * f if k != 18 else 4 * f), "steps", (f"Энэ нь ${12 if k != 18 else 24}$ товч явсан үеийн давтамж.", f"That is the frequency after ${12 if k != 18 else 24}$ keys."))],
             (f"$r^{{12}} = 2$, $r = 2^{{\\frac{{1}}{{12}}}}$. ${k}$ алхам хийхэд илтгэгч ${ex}$ болно: ${f} \\cdot 2^{{{F(num, den)}}} = {v}$.", f"$r^{{12}} = 2$, $r = 2^{{\\frac{{1}}{{12}}}}$. After ${k}$ steps the exponent is ${ex}$: ${f} \\cdot 2^{{{F(num, den)}}} = {v}$."),
             ("Хүснэгтээс $r^{12}$ хэд болохыг олоорой.", "Read $r^{12}$ from the table."), [f"Eq(Rational({k},12), Rational({num},{den}))", f"Eq((2**Rational(1,12))**{k}, 2**Rational({num},{den}))"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Геометр цувааны нийлбэр", "Sums of geometric series"),
         ("$r \\ne 1$ үед $S_n = a_1 \\cdot \\frac{1 - r^n}{1 - r}$.", "For $r \\ne 1$, $S_n = a_1 \\cdot \\frac{1 - r^n}{1 - r}$."),
         ("Төгсгөлөг геометр цувааны нийлбэрийг томьёо ба бүтцийг нь ашиглан олох.", "Find finite geometric sums with the formula and by using their structure."),
         ("$S_n - rS_n = a_1 - a_1r^n$: дундах гишүүд хураагдана.", "$S_n - rS_n = a_1 - a_1r^n$: the middle terms cancel."))


@D.kind("direct", 1, [(5, 2, 1280), (2, 3, 1458), (256, Q(-1, 2), 1)])
def _(a, r, l):
    r = Q(r)
    n = next(i for i in range(1, 30) if gp(a, r, i) == l)
    s = sgm(a, r, n)
    return P(f"${plus([a, a*r, a*r*r], l)}$ геометр цувааны нийлбэрийг олоорой.", f"Find the sum of the geometric series ${plus([a, a*r, a*r*r], l)}$.",
             m(s), [(m(s - l), "short-sum"), (m(s + l * r), "count", (f"Сүүлийн гишүүн ${l}$. Түүнээс хойших гишүүнийг нэмэхгүй.", f"The last term is ${l}$. Do not add the one after it.")),
                    (m(Q(a + l) * n / 2), "family", ("Эхний ба сүүлийн гишүүнийг хослох арга зөвхөн арифметик цуваанд тохирно.", "Pairing the first and the last term works only for an arithmetic series."))],
             (f"$r = {rat(r)}$, ${an(n)} = {l}$ тул $n = {n}$. $S_{{{n}}} = {a} \\cdot \\frac{{1 - {fac(r)}^{{{n}}}}}{{1 - {fr(r)}}} = {rat(s)}$.", f"$r = {rat(r)}$ and ${an(n)} = {l}$, so $n = {n}$. $S_{{{n}}} = {a} \\cdot \\frac{{1 - {fac(r)}^{{{n}}}}}{{1 - {fr(r)}}} = {rat(s)}$."),
             (f"${l}$ хэд дэх гишүүн вэ?", f"What is the position of the term ${l}$?"), [f"Eq(Sum({a}*({S(r)})**(k-1), (k,1,{n})).doit(), {S(s)})", f"Eq({a}*({S(r)})**{n-1}, {l})"])


def _halves():
    p = {"a": (0, 0), "b": (8, 0), "c": (8, 8), "d": (0, 8), "e": (4, 0), "f": (4, 8), "g": (4, 4), "h": (8, 4), "i": (6, 4), "k": (6, 8)}
    return geo_fig(p, [polygon("a", "e", "f", "d", fill=True), polygon("e", "b", "h", "g", fill=True), polygon("g", "i", "k", "f", fill=True), polygon("a", "b", "c", "d")], height=170)


@D.kind("figure", 2, [(64, 5), (256, 7), (400, 4)])
def _(A_, n):
    v = A_ - Q(A_, 2 ** n)
    un = lambda x: (f"${rat(x)}$ см²", f"${rat(x)}$ cm²")
    return P(f"Квадрат цаасны талбай ${A_}$ см². Эхний алхамд хагасыг нь, дараагийн алхам бүрд будаагүй үлдсэн хэсгийн хагасыг будна. Зурагт эхний гурван алхмыг үзүүлэв. ${n}$ алхмын дараа будсан хэсгийн талбай нийт хэдэн см² болох вэ?", f"A square sheet has area ${A_}$ cm². In the first step half of it is shaded, and in every later step half of the part still unshaded. The figure shows the first three steps. What is the total shaded area in cm² after ${n}$ steps?",
             un(v), [(un(Q(A_, 2 ** n)), "last-term", ("Энэ нь будаагүй үлдсэн хэсгийн талбай.", "That is the area still left unshaded.")), (un(A_ - Q(A_, 2 ** (n - 1))), "short-sum", ("Нэг алхам дутуу хийжээ.", "One step is missing.")),
                     (un(A_), "sum", ("Алхам бүрийн дараа будаагүй хэсэг үлддэг. Бүтэн цаас будагдахгүй.", "After every step some part is still unshaded. The whole sheet is never covered."))],
             (f"${n}$ алхмын дараа ${A_} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{{{n}}} = {rat(Q(A_, 2**n))}$ см² будаагүй үлдэнэ. Будсан нь ${A_} - {rat(Q(A_, 2**n))} = {rat(v)}$ см².", f"After ${n}$ steps ${A_} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{{{n}}} = {rat(Q(A_, 2**n))}$ cm² is unshaded. The shaded part is ${A_} - {rat(Q(A_, 2**n))} = {rat(v)}$ cm²."),
             ("Будсан хэсгүүдийг нэмэх үү, будаагүй үлдсэнийг хасах уу? Аль нь амархан вэ?", "Is it easier to add the shaded parts or to subtract what is left?"), [f"Eq(Sum({A_}*Rational(1,2)**k, (k,1,{n})).doit(), {S(v)})"], fig=_halves())


@D.kind("modelling", 2, [(512, 6), (1024, 5), (256, 7)])
def _(N, k):
    v = N - N // 2 ** k
    t = lambda h, w: table([h, "$1$", "$2$", "$3$"], [[w, f"${N//2}$", f"${N//4}$", f"${N//8}$"]])
    return P(f"Наадамд ${N}$ бөх барилдав. Даваа бүрд хоёр хоёроороо барилдаж, ялагдсан нь хасагдана.{t('Даваа', 'Барилдааны тоо')}Эхний ${k}$ даваанд нийт хэдэн барилдаан болох вэ?", f"${N}$ wrestlers take part in a Naadam festival. In every round they wrestle in pairs, and the loser is out.{t('Round', 'Number of bouts')}How many bouts are there in the first ${k}$ rounds altogether?",
             m(v), [(m(N // 2 ** k), "last-term", (f"Энэ нь ${k}$ дугаартай давааны барилдааны тоо. Бүх давааг нэмнэ.", f"That is the number of bouts in round ${k}$ alone. Add all the rounds.")), (m(N - N // 2 ** (k - 1)), "short-sum", ("Нэг даваа дутуу нэмжээ.", "One round is missing from the sum.")),
                    (m(2 * v), "ratio", ("Барилдаж байгаа бөхчүүдийг тоолжээ. Нэг барилдаанд хоёр бөх оролцоно.", "That counts the wrestlers. There are two of them in one bout."))],
             (f"$S_{{{k}}} = {N//2} \\cdot \\frac{{1 - \\left(\\frac{{1}}{{2}}\\right)^{{{k}}}}}{{1 - \\frac{{1}}{{2}}}} = {v}$. Шалгалт: барилдаан бүрд нэг бөх хасагдана, үлдсэн нь ${N} - {v} = {N-v}$.", f"$S_{{{k}}} = {N//2} \\cdot \\frac{{1 - \\left(\\frac{{1}}{{2}}\\right)^{{{k}}}}}{{1 - \\frac{{1}}{{2}}}} = {v}$. Check: one wrestler goes out in every bout, and ${N} - {v} = {N-v}$ are left."),
             ("Барилдаан бүрийн дараа хэдэн бөх хасагдах вэ?", "How many wrestlers go out after each bout?"), [f"Eq(Sum({N//2}*Rational(1,2)**(k-1), (k,1,{k})).doit(), {v})"])


@D.kind("find-the-mistake", 2, [(2, -3, 4, ("Оюун", "Oyun")), (5, -2, 6, ("Ганзориг", "Ganzorig")), (4, -3, 5, ("Мишээл", "Misheel"))])
def _(a, r, n, nm):
    R_ = -r
    w, v, l = sgm(a, R_, n), sgm(a, r, n), gp(a, r, n)
    pw = Q(a) * (1 + Q(r) ** n) / (1 - r)
    return P(f"{nm[0]} ${plus([gp(a, r, i) for i in range(1, n+1)], dots=False)}$ нийлбэрийг ${a} \\cdot \\frac{{1 - {R_}^{n}}}{{1 - {R_}}} = {rat(w)}$ гэж олжээ. Алдааг засаж, зөв нийлбэрийг олоорой.", f"{nm[1]} found the sum ${plus([gp(a, r, i) for i in range(1, n+1)], dots=False)}$ as ${a} \\cdot \\frac{{1 - {R_}^{n}}}{{1 - {R_}}} = {rat(w)}$. Correct the mistake and find the right sum.",
             m(v), [(m(w), "claim", (f"Гишүүдийн тэмдэг ээлжилж байгаа тул харьцаа ${R_}$ биш.", f"The signs alternate, so the ratio is not ${R_}$.")), (m(pw), "sign", (f"$1 - r^{n}$ ялгаврын тэмдгийг шалгаарай.", f"Check the sign in $1 - r^{n}$.")), (m(l), "last-term")],
             (f"$r = {r}$. ${a} \\cdot \\frac{{1 - ({r})^{n}}}{{1 - ({r})}} = {a} \\cdot \\frac{{{rat(1 - Q(r)**n)}}}{{{1-r}}} = {rat(v)}$.",) * 2,
             ("Хоёр дахь гишүүнийг эхнийхэд хуваахад ямар тоо гарах вэ?", "What do you get when you divide the second term by the first?"), [f"Eq({'+'.join(f'({rat(gp(a, r, i))})' for i in range(1, n+1))}, {S(v)})"])


@D.kind("compare", 3, [(10000, 100), (20000, 50), (5000, 200)])
def _(A_, b):
    n = next(i for i in range(1, 40) if b * (2 ** i - 1) > A_ * i)
    e = next(i for i in range(1, 40) if b * 2 ** (i - 1) > A_)
    assert all(b * (2 ** i - 1) <= A_ * i for i in range(1, n))
    return P(f"Ажлын хөлсийг хоёр янзаар тооцож болно. Нэгдүгээр нөхцөл: өдөр бүр ${big(A_)}$ төгрөг. Хоёрдугаар нөхцөл: эхний өдөр ${b}$ төгрөг, дараа нь өдөр бүр өмнөх өдрийнхөөс $2$ дахин их. Хамгийн багадаа хэдэн өдөр ажиллавал хоёрдугаар нөхцөлийн нийт хөлс илүү болох вэ?", f"Pay can be worked out in two ways. The first plan gives ${big(A_)}$ tugriks every day. The second gives ${b}$ tugriks on the first day and then every day $2$ times as much as the day before. What is the smallest number of days for which the second plan pays more in total?",
             m(n), [(m(n - 1), "count", (f"${n-1}$ өдөрт хоёрдугаар нөхцөл ${big(b*(2**(n-1)-1))}$, нэгдүгээр нь ${big(A_*(n-1))}$ төгрөг өгнө.", f"In ${n-1}$ days the second plan pays ${big(b*(2**(n-1)-1))}$ and the first ${big(A_*(n-1))}$ tugriks.")), (m(n + 1), "count", ("Үүнээс нэг өдрийн өмнө аль хэдийн илүү гарсан байна.", "It is already ahead one day earlier.")),
                    (m(e), "last-term", ("Энэ өдрөөс эхлэн хоёрдугаар нөхцөлийн өдрийн хөлс илүү болно. Бодлого нийт хөлсийг асуусан.", "From this day the daily pay of the second plan is higher. The question asks about the total."))],
             (f"$n$ өдрийн нийт хөлс: ${big(A_)}n$ ба ${b}(2^n - 1)$. $n = {n-1}$ үед ${big(A_*(n-1))}$ ба ${big(b*(2**(n-1)-1))}$, $n = {n}$ үед ${big(A_*n)}$ ба ${big(b*(2**n-1))}$. Иймд ${n}$ өдөр.", f"The totals for $n$ days are ${big(A_)}n$ and ${b}(2^n - 1)$. For $n = {n-1}$ they are ${big(A_*(n-1))}$ and ${big(b*(2**(n-1)-1))}$, for $n = {n}$ they are ${big(A_*n)}$ and ${big(b*(2**n-1))}$. So ${n}$ days."),
             ("$n$ өдрийн нийт хөлсийг хоёр томьёогоор бичээд хэдэн утга шалгаарай.", "Write the total for $n$ days as two formulas and test a few values."), [f"{b}*(2**{n}-1) > {A_}*{n}", f"{b}*(2**{n-1}-1) <= {A_}*{n-1}"])


@D.kind("multi-step", 4, [(4, 5, 80), (3, 14, -112), (5, 96, 3)])
def _(k, s, t):
    q = Q(t, s)
    v = t * q
    return P(f"Геометр прогрессийн эхний ${k}$ гишүүний нийлбэр ${s}$, дараагийн ${k}$ гишүүний нийлбэр ${t}$. Түүнээс хойших ${k}$ гишүүний нийлбэрийг олоорой.", f"In a geometric sequence the first ${k}$ terms add up to ${s}$, and the next ${k}$ terms add up to ${t}$. Find the sum of the ${k}$ terms after those.",
             m(v), [(m(2 * t - s), "family", ("Бүлгүүдийн нийлбэрийн ялгавар биш, харьцаа нь тогтмол.", "It is the ratio of the group sums that is constant, not their difference.")), (m(s + t + v), "sum", (f"Энэ нь эхний ${3*k}$ гишүүний нийлбэр $S_{{{3*k}}}$.", f"That is $S_{{{3*k}}}$, the sum of the first ${3*k}$ terms.")), (m(q), "ratio", ("Энэ нь хоёр бүлгийн нийлбэрийн харьцаа.", "That is the ratio of the two group sums."))],
             (f"Дараагийн бүлгийн гишүүн бүр өмнөх бүлгийн харгалзах гишүүнийг $r^{k}$-ээр үржүүлсэнтэй тэнцүү. $r^{k} = {rat(q)}$. Нийлбэр: ${t} \\cdot {fr(q)} = {rat(v)}$.", f"Every term of the next group is the matching term of the group before times $r^{k}$. $r^{k} = {rat(q)}$. The sum is ${t} \\cdot {fr(q)} = {rat(v)}$."),
             (f"$a_1$ ба ${an(k+1)}$, $a_2$ ба ${an(k+2)}$ гишүүдийн харьцааг жишээрэй.", f"Compare the ratio of $a_1$ and ${an(k+1)}$ with that of $a_2$ and ${an(k+2)}$."), [f"Eq({s}*({S(q)}), {t})", f"Eq({t}*({S(q)}), {S(v)})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Төгсгөлгүй геометр цуваа", "Infinite geometric series"),
         ("Цуваа зөвхөн $|r| < 1$ үед нийлнэ.", "The series converges only when $|r| < 1$."),
         ("Цуваа нийлэх эсэхийг шалгаж, нийлбэрийг олох ба нийлбэрээс буцаж бодох.", "Check that a series converges, find its sum, and work backwards from the sum."),
         ("$|r| < 1$ үед $S = \\frac{a_1}{1 - r}$.", "For $|r| < 1$, $S = \\frac{a_1}{1 - r}$."))


@E.kind("recall", 2, [([(8, Q(3, 2)), (5, -1), (9, Q(-2, 3))], 2), ([(Q(1, 8), 2), (10, Q(4, 5)), (3, 1)], 1), ([(-12, Q(1, 3)), (-4, Q(-3, 2)), (7, -1)], 0)])
def _(ser, g):
    pr = lambda a, r: plus([Q(a), Q(a) * r, Q(a) * r * r])
    a, r = Q(ser[g][0]), ser[g][1]
    s = inf(a, r)
    bad = next((x, y) for x, y in ser if abs(y) > 1)
    t = lambda h: table(["", h], [[f"${i+1}$", f"${pr(*x)}$"] for i, x in enumerate(ser)])
    return P(f"Хүснэгтийн гурван геометр цувааны яг нэг нь нийлнэ. Тэр цувааны нийлбэрийг олоорой.{t('Цуваа')}", f"Exactly one of the three geometric series in the table converges. Find the sum of that series.{t('Series')}",
             m(s), [(m(Q(bad[0]) / (1 - bad[1])), "diverges", ("Энэ нь нийлэхгүй цуваанд томьёог хэрэглэсэн хариу. Эхлээд $|r| < 1$ эсэхийг шалгаарай.", "That uses the formula on a series that does not converge. First check $|r| < 1$.")), (m(a / (1 + r)), "sign", ("Харьцааны тэмдгийг алджээ. Хуваарьт $1 - r$ байна.", "The sign of the ratio was lost. The denominator is $1 - r$.")),
                    (m(a + a * r + a * r * r), "short-sum", ("Энэ нь зөвхөн эхний гурван гишүүний нийлбэр.", "That is the sum of the first three terms only."))],
             (f"Харьцаанууд нь ${j([y for _, y in ser])}$. Зөвхөн ${rat(r)}$ нь $|r| < 1$ нөхцөлийг хангана. $S = \\frac{{{rat(a)}}}{{1 - {fr(r)}}} = {rat(s)}$.", f"The ratios are ${j([y for _, y in ser])}$. Only ${rat(r)}$ satisfies $|r| < 1$. $S = \\frac{{{rat(a)}}}{{1 - {fr(r)}}} = {rat(s)}$."),
             ("Цуваа бүрийн харьцааг олоорой.", "Find the ratio of each series."), [f"Eq(Sum({S(a)}*({S(r)})**k, (k, 0, oo)).doit(), {S(s)})", f"Eq({[abs(y) < 1 for _, y in ser].count(True)}, 1)"])


@E.kind("multi-step", 2, [("0.2363636\\ldots", Q(2, 10), 36, Q(36, 1000), Q(1, 100), Q(236, 999), Q(236, 990)), ("1.2454545\\ldots", Q(12, 10), 45, Q(45, 1000), Q(1, 100), Q(1245, 999), Q(1245, 990)), ("0.58333\\ldots", Q(58, 100), 3, Q(3, 1000), Q(1, 10), Q(583, 999), Q(583, 900))])
def _(x, h, rep, a, r, w1, w2):
    v = h + inf(a, r)
    nine = Q(rep, 99 if r == Q(1, 100) else 9)
    fr = lambda q, den: F(int(q * den), den)
    hd, ad = (10, 1000) if h.q <= 10 else (100, 1000)
    return P(f"${x}$ төгсгөлгүй үет бутархайг геометр цуваа ашиглан хураагдашгүй энгийн бутархай болгоорой.", f"Use a geometric series to write the repeating decimal ${x}$ as a fraction in lowest terms.",
             m(v), [(m(h + nine), "steps", ("Үелэх хэсэг цэгийн дараа шууд эхлэхгүй байна. Эхний гишүүний хуваарийг шалгаарай.", "The repeating part does not start right after the point. Check the denominator of the first term.")),
                    (m(w1), "steps", ("Үелэхгүй цифр бас үед орсон байна.", "A digit that does not repeat was put into the repeating part.")), (m(w2), "sum", ("Үелэхгүй хэсгийг тусад нь авч үзээгүй байна.", "The part that does not repeat was not treated separately."))],
             (f"${x} = {fr(h, hd)} + {fr(a, ad)} + \\ldots$. Хоёр дахь нэмэгдэхүүнээс эхлэн $r = {rat(r)}$ харьцаатай цуваа: $\\frac{{{fr(a, ad)}}}{{1 - {rat(r)}}} = {rat(inf(a, r))}$. Нийлбэр: ${rat(h)} + {rat(inf(a, r))} = {rat(v)}$.", f"${x} = {fr(h, hd)} + {fr(a, ad)} + \\ldots$. From the second number on it is a series with $r = {rat(r)}$: $\\frac{{{fr(a, ad)}}}{{1 - {rat(r)}}} = {rat(inf(a, r))}$. Altogether ${rat(h)} + {rat(inf(a, r))} = {rat(v)}$."),
             ("Үелэхгүй хэсгийг салгаж, үлдсэнийг геометр цуваа болгон бичээрэй.", "Split off the part that does not repeat and write the rest as a geometric series."), [f"Eq({S(h)} + Sum({S(a)}*({S(r)})**k, (k,0,oo)).doit(), {S(v)})", f"Abs({S(v)} - {x.replace(chr(92)+'ldots', '')}) < 0.00001"])


@E.kind("find-the-mistake", 2, [(4, Q(4, 10), "0.4999\\ldots", "0.5", 499, ("Дөлгөөн", "Dulguun")), (26, Q(26, 10), "2.6999\\ldots", "2.7", 2699, ("Энэрэл", "Enerel")), (2, Q(2, 10), "0.2999\\ldots", "0.3", 299, ("Маралмаа", "Maralmaa"))])
def _(h, hq, x, rd, cut, nm):
    v = hq + Q(1, 10)
    return P(f"{nm[0]} «${x}$ тоо ${rd}$ тооноос бага» гэжээ. Энэ буруу. ${x}$ тоог геометр цуваа ашиглан хураагдашгүй энгийн бутархай болгоорой.", f"{nm[1]} says, “The number ${x}$ is less than ${rd}$.” This is wrong. Use a geometric series to write ${x}$ as a fraction in lowest terms.",
             m(v), [(m(Q(cut, 1000)), "short-sum", ("Энэ нь гурван цифр дээр зогсоосон бутархай. $9$ цифр төгсгөлгүй давтагдана.", "That stops after three decimals. The digit $9$ repeats without end.")), (m(hq), "no-tail", ("Үелэх хэсгийн нийлбэрийг нэмээгүй байна.", "The sum of the repeating part was not added.")),
                    (m(hq + Q(9, 10)), "steps", ("Эхний $9$ нь аравтын биш, зуутын оронд байна.", "The first $9$ is in the hundredths place, not in the tenths."))],
             (f"${x} = {F(h, 10)} + {F(9, 100)} + {F(9, 1000)} + \\ldots$. ${F(F(9, 100), '1 - ' + F(1, 10))} = {F(1, 10)}$. Иймд ${F(h, 10)} + {F(1, 10)} = {rat(v)}$, яг ${rd}$ тоотой тэнцүү.", f"${x} = {F(h, 10)} + {F(9, 100)} + {F(9, 1000)} + \\ldots$. ${F(F(9, 100), '1 - ' + F(1, 10))} = {F(1, 10)}$. So ${F(h, 10)} + {F(1, 10)} = {rat(v)}$, exactly ${rd}$."),
             (f"${F(9, 100)}$ эхний гишүүнтэй цувааны харьцаа хэд вэ?", f"What is the ratio of the series that starts with ${F(9, 100)}$?"), [f"Eq({S(hq)} + Sum(9*Rational(1,10)**k, (k,2,oo)).doit(), {S(v)})"])


@E.kind("figure", 3, [(10, Q(1, 2), True), (9, Q(1, 2), False), (8, Q(1, 3), False)])
def _(s, r, sp_):
    w = -r * r if sp_ else r * r
    x, y = inf(s, w), inf(s * r, w)
    p = lambda a, b: f"${pt(a, b)}$"
    path, cx, cy, l = [(0, 0)], Q(0), Q(0), Q(s)
    dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)] if sp_ else [(1, 0), (0, 1)] * 2
    for dx, dy in dirs:
        cx, cy = cx + dx * l, cy + dy * l
        path.append((round(float(cx), 4), round(float(cy), 4)))
        l *= r
    move = (("Дараа нь дээш, зүүн, доош, баруун тийш гэх мэтээр ээлжлэн эргэнэ.", "It then turns up, left, down, right and so on in turn.") if sp_ else ("Дараа нь дээш, баруун, дээш, баруун тийш гэх мэтээр ээлжлэн явна.", "It then goes up, right, up, right and so on in turn."))
    X = lambda q: plus([q, q * w, q * w * w])
    return P(f"Цэг координатын эхээс хөдөлж, баруун тийш ${s}$ нэгж явав. {move[0]} Хэрчим бүрийн урт өмнөхийнхөө ${rat(r)}$ хэсэгтэй тэнцүү. Зурагт эхний дөрвөн хэрчмийг үзүүлэв. Төгсгөлгүй явбал цэг аль цэг рүү дөхөх вэ? Координатыг нь $(x,\\ y)$ хэлбэрээр бичээрэй.", f"A point starts at the origin and moves ${s}$ units to the right. {move[1]} Every segment is ${rat(r)}$ as long as the one before. The figure shows the first four segments. What point does it approach if it goes on without end? Write its coordinates as $(x,\\ y)$.",
             p(x, y), [(p(inf(s, -w), inf(s * r, -w)), "sign", ("Хэвтээ ба босоо хөдөлгөөний чиглэл тус бүр солигдож байгаа эсэхийг шалгаарай.", "Check whether the horizontal and the vertical moves change direction.")),
                       (p(inf(s, -r if sp_ else r), inf(s * r, -r if sp_ else r)), "steps", (f"Хэвтээ хэрчмүүд нэг алгасаж давтагдана. Тэдгээрийн харьцааны хэмжээ ${rat(r)}$ биш, ${rat(r*r)}$.", f"The horizontal segments are every other one. The size of their ratio is ${rat(r*r)}$, not ${rat(r)}$.")),
                       (p(s, s * r), "short-sum", ("Зөвхөн эхний хоёр хэрчмийг тооцжээ.", "Only the first two segments were used."))],
             (f"$x = {X(Q(s))} = \\frac{{{s}}}{{1 - {fr(w)}}} = {rat(x)}$, $y = {X(Q(s)*r)} = {rat(y)}$.",) * 2,
             ("Хэвтээ хэрчмүүд ба босоо хэрчмүүдийг тусад нь хоёр цуваа болгоорой.", "Make two separate series, one of the horizontal and one of the vertical segments."), [f"Eq(Sum({s}*({S(w)})**k, (k,0,oo)).doit(), {S(x)})", f"Eq(Sum({S(s*r)}*({S(w)})**k, (k,0,oo)).doit(), {S(y)})"],
             fig=plane(x=(-1, 13 if not sp_ else 11), y=(-1, 7), paths=[path]))


@E.kind("reverse", 3, [(1, Q(3, 2), Q(1, 2)), (Q(3, 2), 2, Q(2, 3)), (2, Q(5, 2), Q(3, 4))])
def _(k, c, x):
    R_ = lin(k, c)
    assert inf(1, x) == Q(k) * x + Q(c) and Q(1, 2) == -Q(k) + Q(c)
    return P(f"$1 + x + x^2 + x^3 + \\ldots = {R_}$ тэгшитгэлийг бодоорой. Зүүн талд нийлдэг төгсгөлгүй геометр цуваа байгаа.", f"Solve the equation $1 + x + x^2 + x^3 + \\ldots = {R_}$. On the left is an infinite geometric series that converges.",
             f"$x = {rat(x)}$", [(f"$x = {rat(x)},\\ x = -1$", "diverges", ("$x = -1$ үед $1 - 1 + 1 - 1 + \\ldots$ цуваа нийлэхгүй. $|x| < 1$ байх ёстой.", "At $x = -1$ the series $1 - 1 + 1 - 1 + \\ldots$ does not converge. We need $|x| < 1$.")), ("$x = -1$", "diverges", ("$x = -1$ үед цуваа нийлэхгүй. Нөгөө шийдийг шалгаарай.", "At $x = -1$ the series does not converge. Check the other root.")),
                                 (("шийдгүй", "no solution"), "arith", (f"$x = {rat(x)}$ үед цуваа нийлэх бөгөөд хоёр тал тэнцүү.", f"At $x = {rat(x)}$ the series converges and both sides are equal."))],
             (f"$\\frac{{1}}{{1 - x}} = {R_}$, $({R_})(1 - x) = 1$. Шийдүүд нь $x = {rat(x)}$, $x = -1$. $|x| < 1$ тул зөвхөн $x = {rat(x)}$.", f"$\\frac{{1}}{{1 - x}} = {R_}$, $({R_})(1 - x) = 1$. The roots are $x = {rat(x)}$ and $x = -1$. Since $|x| < 1$, only $x = {rat(x)}$ stays."),
             ("Зүүн талыг нийлбэрийн томьёогоор солиод, төгсгөлд нь $|x| < 1$ нөхцөлийг шалгаарай.", "Replace the left side by the sum formula, and at the end check $|x| < 1$."), [f"Eq(1/(1-{S(x)}), {S(k)}*{S(x)}+{S(c)})", f"Eq({S(k)}*(-1)+{S(c)}, Rational(1,2))"])


@E.kind("multi-step", 3, [(20, 15), (24, 16), (6, 8)])
def _(s, o):
    r = Q(s - o, o)
    return P(f"Нийлдэг төгсгөлгүй геометр цувааны нийлбэр ${s}$, сондгой дугаартай гишүүдийн нийлбэр $a_1 + a_3 + a_5 + \\ldots = {o}$. Харьцаа $r$-ийг олоорой.", f"A convergent infinite geometric series has the sum ${s}$, and its terms in odd positions have the sum $a_1 + a_3 + a_5 + \\ldots = {o}$. Find the ratio $r$.",
             m(r), [(m(Q(o, s)), "ratio", ("Энэ нь сондгой дугаартай гишүүдийн нийлбэрийг бүх нийлбэрт хуваасан тоо.", "That is the sum of the odd positions divided by the whole sum.")), (m(Q(s - o, s)), "ratio", ("Тэгш дугаартай гишүүдийн нийлбэрийг бүх нийлбэрт биш, сондгой дугаартайнх нь нийлбэрт хуваана.", "Divide the sum of the even positions by the sum of the odd ones, not by the whole sum.")),
                    (m(r * r), "steps", ("Энэ нь $r^2$, сондгой дугаартай гишүүдийн хоорондын харьцаа.", "That is $r^2$, the ratio between terms in odd positions."))],
             (f"Тэгш дугаартай гишүүдийн нийлбэр ${s} - {o} = {s-o}$. Тэгш дугаартай гишүүн бүр өмнөх сондгой дугаартай гишүүнийг $r$-ээр үржүүлсэнтэй тэнцүү: ${o}r = {s-o}$, $r = {rat(r)}$.", f"The terms in even positions add up to ${s} - {o} = {s-o}$. Each is the odd-position term before it times $r$: ${o}r = {s-o}$, so $r = {rat(r)}$."),
             ("$a_2 + a_4 + a_6 + \\ldots$ нийлбэр сондгой дугаартай гишүүдийн нийлбэрээс ямар үржигдэхүүнээр ялгаатай вэ?", "By what factor does $a_2 + a_4 + a_6 + \\ldots$ differ from the sum of the odd positions?"), [f"Eq({s}*(1-({S(r)}))/(1-({S(r)})**2), {o})", f"Abs({S(r)}) < 1"])


@E.kind("explain", 4, [10, 6, -4])
def _(s):
    I = lambda a, b: f"${a} < a_1 < {b}$"
    lo, hi = sorted((0, 2 * s))
    return P(f"Төгсгөлгүй геометр цуваа нийлэх бөгөөд нийлбэр нь ${s}$. Эхний гишүүн $a_1$ ямар утгууд авч болох вэ? Давхар тэнцэтгэл бишээр бичээрэй. $r = 0$ байж болно.", f"An infinite geometric series converges and its sum is ${s}$. What values can the first term $a_1$ have? Write a double inequality. The ratio $r = 0$ is allowed.",
             I(lo, hi), [(I(*sorted((0, s))), "sign", ("Харьцаа бас сөрөг байж болно. Жишээ нь $r = -\\frac{1}{2}$ гэж шалгаарай.", "The ratio can be negative too. Test $r = -\\frac{1}{2}$, for example.")),
                         (I(-abs(s), abs(s)), "arith", ("$a_1 = 0$ бол бүх гишүүн тэг болж, нийлбэр нь тэг гарна. Нийлбэрийн томьёогоор шалгаарай.", "If $a_1 = 0$, every term is zero and so is the sum. Check with the sum formula.")), ("$-1 < a_1 < 1$", "order", ("Энэ нөхцөл $r$-д хамаарна, $a_1$-д биш.", "That condition is about $r$, not about $a_1$."))],
             (f"$a_1 = {s}(1 - r)$. $-1 < r < 1$ тул $0 < 1 - r < 2$. Иймд ${lo} < a_1 < {hi}$.", f"$a_1 = {s}(1 - r)$. From $-1 < r < 1$ we get $0 < 1 - r < 2$. So ${lo} < a_1 < {hi}$."),
             ("$a_1$-ийг $r$-ээр илэрхийлээд, $r$-ийн боломжит утгуудыг орлуулаарай.", "Write $a_1$ in terms of $r$ and use the possible values of $r$."), [f"Eq(Min({s}*(1-1), {s}*(1+1)), {lo})", f"Eq(Max({s}*(1-1), {s}*(1+1)), {hi})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Σ тэмдэглэгээ", "Sigma notation"),
          ("Индексийн утга бүрийг орлуулж, гарсан тоонуудыг нэмнэ.", "Put in every value of the index and add the results."),
          ("Σ тэмдэглэгээг унших, бичих, индексийг шилжүүлэх, нийлбэрийг олох.", "Read and write sigma notation, shift the index and find sums."),
          ("Гишүүний тоог олохдоо дээд хязгаараас доод хязгаарыг хасаад, нэгийг нэмнэ.", "Number of terms: upper limit minus lower limit, plus one."))


def sig(lo, hi, body, k="k"):
    return f"\\sum_{{{k}={lo}}}^{{{hi}}} {body}"


@G_.kind("stripped-drill", 1, [(7, 30, 4), (0, 19, 5), (-3, 12, 7)])
def _(lo, hi, c):
    n = hi - lo + 1
    return P(f"${sig(lo, hi, c)}$ нийлбэрийг олоорой.", f"Find the sum ${sig(lo, hi, c)}$.",
             m(n * c), [(m((n - 1) * c), "count"), (m(c), "sum", (f"Нэмэгдэхүүн бүр ${c}$. Хэдэн удаа нэмэхийг тоолоорой.", f"Every number added is ${c}$. Count how many times it is added.")), (m((n + 1) * c), "count")],
             (f"Гишүүний тоо ${hi} - {par(lo)} + 1 = {n}$. Бүгд {W(c, 'com')} тэнцүү: ${n} \\cdot {c} = {n*c}$.", f"There are ${hi} - {par(lo)} + 1 = {n}$ terms, all equal to ${c}$: ${n} \\cdot {c} = {n*c}$."),
             (f"$k$ нь ${lo}$, ${lo+1}$, ${lo+2}$ гэх мэтээр ${hi}$ хүртэл хэдэн утга авах вэ?", f"How many values does $k$ take from ${lo}$, ${lo+1}$, ${lo+2}$ and so on up to ${hi}$?"), [f"Eq(Sum({c}, (k,{lo},{hi})).doit(), {n*c})"])


@G_.kind("reverse", 2, [("7 + 11 + 15 + \\ldots + 83", 20, "4k + 3", "4*k+3", [7, 11, 15], 83, [("4k + 7", "$11$"), ("7k", "$7$"), ("4k - 1", "$3$")]),
                        ("50 + 47 + 44 + \\ldots + 8", 15, "53 - 3k", "53-3*k", [50, 47, 44], 8, [("50 - 3k", "$47$"), ("47 - 3k", "$44$"), ("3k + 47", "$50$")]),
                        ("\\frac{1}{2} + \\frac{2}{3} + \\frac{3}{4} + \\ldots + \\frac{9}{10}", 9, "\\frac{k}{k + 1}", "k/(k+1)", [Q(1, 2), Q(2, 3), Q(3, 4)], Q(9, 10), [("\\frac{k + 1}{k + 2}", "$\\frac{2}{3}$"), ("\\frac{1}{k + 1}", "$\\frac{1}{2}$"), ("\\frac{k - 1}{k}", "$0$")])])
def _(ser, n, f, sf, fst, last, w):
    ok = lambda g: g in ("$7$", "$50$", "$\\frac{1}{2}$")
    def fb(t, g):
        if ok(g):
            second = {"7k": "$14$", "3k + 47": "$53$", "\\frac{1}{k + 1}": "$\\frac{1}{3}$"}[t]
            return (f"$k = 1$ үед таарах боловч $k = 2$ үед {second} гарна.", f"It fits for $k = 1$, but $k = 2$ gives {second}.")
        return (f"$k = 1$ үед {g} гарна. Нийлбэрийн эхний гишүүн ${rat(fst[0])}$.", f"For $k = 1$ this gives {g}. The first number of the sum is ${rat(fst[0])}$.")
    return P(f"${ser}$ нийлбэрийг ${sig(1, n, 'f(k)')}$ гэж бичжээ. $f(k)$ илэрхийллийг $k$-ээр бичээрэй.", f"The sum ${ser}$ is written as ${sig(1, n, 'f(k)')}$. Write the expression $f(k)$ in terms of $k$.",
             m(f), [(m(t), "steps", fb(t, g)) for t, g in w],
             (f"$k = 1$ үед ${rat(fst[0])}$, $k = 2$ үед ${rat(fst[1])}$, $k = {n}$ үед ${rat(last)}$ гарах ёстой. $f(k) = {f}$ бүгдийг хангана.", f"We need ${rat(fst[0])}$ for $k = 1$, ${rat(fst[1])}$ for $k = 2$ and ${rat(last)}$ for $k = {n}$. $f(k) = {f}$ gives all of them."),
             ("Гаргасан илэрхийлэлдээ $k = 1$ ба $k = 2$ орлуулж шалгаарай.", "Test your expression with $k = 1$ and $k = 2$."), [f"Eq(({sf}).subs(k,{i+1}), {S(v)})" for i, v in enumerate(fst)] + [f"Eq(({sf}).subs(k,{n}), {S(last)})"])


@G_.kind("direct", 2, [("3 \\cdot 2^k", 2, 7, 12, 2, 6, [(189, "Эхний гишүүн $3$ биш. $k = 2$-оос эхэлнэ.", "The first term is not $3$. The sum starts at $k = 2$."), (372, "Гишүүний тоо $7 - 2 + 1 = 6$. Нэг гишүүн дутуу байна.", "There are $7 - 2 + 1 = 6$ terms. One is missing."), (384, "Энэ нь сүүлийн гишүүн. Бүгдийг нэмнэ.", "That is the last term. Add them all.")]),
                       ("6 \\cdot \\left(\\frac{1}{3}\\right)^k", 1, None, 2, Q(1, 3), None, [(9, "$k = 1$ үеийн гишүүн $6$ биш, $2$.", "The term for $k = 1$ is $2$, not $6$."), (2, "Энэ нь зөвхөн эхний гишүүн.", "That is only the first term."), (Q(3, 2), "Хуваарьт $1 - r$ байна, $1 + r$ биш.", "The denominator is $1 - r$, not $1 + r$.")]),
                       ("\\left(-\\frac{1}{2}\\right)^k", 2, None, Q(1, 4), Q(-1, 2), None, [(Q(2, 3), "Нийлбэр $k = 0$-ээс биш, $k = 2$-оос эхэлнэ.", "The sum starts at $k = 2$, not at $k = 0$."), (Q(1, 2), "Харьцаа сөрөг тул хуваарь $1 + \\frac{1}{2}$ болно.", "The ratio is negative, so the denominator is $1 + \\frac{1}{2}$."), (Q(-1, 3), "Нийлбэр $k = 1$-ээс биш, $k = 2$-оос эхэлнэ.", "The sum starts at $k = 2$, not at $k = 1$.")])])
def _(f, lo, hi, a, r, n, w):
    s = sgm(a, r, n) if n else inf(a, r)
    work = f"S_{{{n}}} = {a} \\cdot \\frac{{1 - {rat(r)}^{{{n}}}}}{{1 - {rat(r)}}} = {rat(s)}" if n else f"S = \\frac{{{rat(a)}}}{{1 - {fr(r)}}} = {rat(s)}"
    base = f"({S(r)})**k*{S(Q(a) / Q(r) ** lo)}"
    return P(f"${sig(lo, hi or chr(92) + 'infty', f)}$ нийлбэрийг олоорой.", f"Find the sum ${sig(lo, hi or chr(92) + 'infty', f)}$.",
             m(s), [(m(x), "steps", (mn, en)) for x, mn, en in w],
             (f"Эхний гишүүн ($k = {lo}$) нь ${rat(a)}$, харьцаа $r = {rat(r)}$. ${work}$.", f"The first term ($k = {lo}$) is ${rat(a)}$ and the ratio is $r = {rat(r)}$. ${work}$."),
             (f"$k = {lo}$ орлуулж эхний гишүүнийг олоорой.", f"Put in $k = {lo}$ to find the first term."), [f"Eq(Sum({base}, (k,{lo},{hi or 'oo'})).doit(), {S(s)})"])


GR = [{-4: 2, -3: 4, -2: 1, -1: -2, 0: 0, 1: 3, 2: 2, 3: -1, 4: -3}, {-4: -1, -3: -3, -2: 0, -1: 2, 0: 4, 1: 1, 2: -2, 3: -4, 4: -2}, {-4: 0, -3: 1, -2: 5, -1: 3, 0: -1, 1: -3, 2: 0, 3: 4, 4: 1}]


@G_.kind("figure", 3, [(0, "f(2k - 5)", lambda k: 2 * k - 5, 1, 4), (1, "f(3 - k)", lambda k: 3 - k, 1, 4), (2, "f(k^2 - 3)", lambda k: k * k - 3, 0, 2)])
def _(i, t, g, lo, hi):
    f = GR[i]
    ks = list(range(lo, hi + 1))
    args = [g(k) for k in ks]
    v = sum(f[x] for x in args)
    return P(f"Зурагт $y = f(x)$ функцийн графикийг өгчээ. ${sig(lo, hi, t)}$ нийлбэрийг олоорой.", f"The figure shows the graph of $y = f(x)$. Find the sum ${sig(lo, hi, t)}$.",
             m(v), [(m(sum(f[k] for k in ks)), "inside", (f"Энэ нь ${sig(lo, hi, 'f(k)')}$ нийлбэр. Эхлээд хаалт доторх илэрхийллийг бодно.", f"That is the sum ${sig(lo, hi, 'f(k)')}$. Work out what is in the brackets first.")),
                    (m(f[sum(args)]), "order", ("$x$-ийн утгуудыг түрүүлж нэмсэн байна. $f$-ийн утгуудыг тус тусад нь уншиж нэмнэ.", "The values of $x$ were added first. Read each value of $f$ and then add.")), (m(v - f[args[-1]]), "short-sum", (f"$k = {hi}$ үеийн гишүүнийг нэмээгүй байна.", f"The term for $k = {hi}$ was not added."))],
             ("$" + " + ".join(f"f({x})" for x in args) + " = " + " + ".join(par(f[x]) for x in args) + f" = {v}$.",) * 2,
             (f"$k = {lo}$ үед $f$-д ямар тоо орлуулах вэ?", f"What number goes into $f$ when $k = {lo}$?"), [f"Eq({'+'.join(f'({f[x]})' for x in args)}, {v})"],
             fig=plane(x=(-5, 5), y=(-5, 6), paths=[[(x, f[x]) for x in range(-4, 5)]], points=[(x, f[x]) for x in range(-4, 5)]))


@G_.kind("find-the-mistake", 3, [("n^2 + 3n", "n**2+3*n", lambda n: n * n + 3 * n, 8, 20, ("Анар", "Anar")), ("2n^2 - n", "2*n**2-n", lambda n: 2 * n * n - n, 5, 12, ("Халиун", "Khaliun")), ("2^{n+1} - 2", "2**(n+1)-2", lambda n: 2 ** (n + 1) - 2, 4, 9, ("Билэг", "Bileg"))])
def _(f, e, g, p, q, nm):
    v = g(q) - g(p - 1)
    sm = sig(p, q, "a_k")
    return P(f"Дарааллын эхний $n$ гишүүний нийлбэр $S_n = {f}$. {nm[0]} ${sm} = S_{{{q}}} - S_{{{p}}}$ гэж бичжээ. Алдааг засаж, ${sm}$ нийлбэрийг олоорой.", f"The sum of the first $n$ terms of a sequence is $S_n = {f}$. {nm[1]} wrote ${sm} = S_{{{q}}} - S_{{{p}}}$. Correct the mistake and find the sum ${sm}$.",
             m(v), [(m(g(q) - g(p)), "claim", (f"Ингэвэл ${an(p)}$ гишүүн бас хасагдана. Тэр гишүүн нийлбэрт орох ёстой.", f"This takes ${an(p)}$ away as well, but that term belongs to the sum.")), (m(g(q)), "sum", (f"Энэ нь $S_{{{q}}}$. ${an(p)}$ гишүүнээс өмнөх гишүүдийг хасна.", f"That is $S_{{{q}}}$. Take away the terms before ${an(p)}$.")),
                    (m(g(q - p + 1)), "order", (f"Энэ нь эхний ${q-p+1}$ гишүүний нийлбэр. ${an(p)}$ гишүүнээс эхэлсэн ${q-p+1}$ гишүүн хэрэгтэй.", f"That is the sum of the first ${q-p+1}$ terms. We need the ${q-p+1}$ terms starting at ${an(p)}$."))],
             (f"$S_{{{p-1}}}$ нийлбэрийг хасна: $S_{{{q}}} - S_{{{p-1}}} = {g(q)} - {g(p-1)} = {v}$.", f"Subtract $S_{{{p-1}}}$: $S_{{{q}}} - S_{{{p-1}}} = {g(q)} - {g(p-1)} = {v}$."),
             (f"$S_{{{p}}}$ дотор аль гишүүн хамгийн сүүлд нэмэгдсэн бэ?", f"What is the last term added in $S_{{{p}}}$?"), [f"Eq({g(q)}-{g(p-1)}, {v})", f"Eq(({e}).subs(n,{q}) - ({e}).subs(n,{p-1}), {v})"])


@G_.kind("multi-step", 3, [(4, 13, 3, -5), (6, 20, 2, 1), (-2, 5, 4, 3)])
def _(lo, hi, a, b):
    s, n = lo - 1, hi - lo + 1
    c = a * s + b
    sh = f"j {sg(s)}"
    return P(f"${sig(lo, hi, f'({lin(a, b, chr(107))})')} = {sig(1, n, f'({a}j + c)', 'j')}$. $c$ тоог олоорой.", f"${sig(lo, hi, f'({lin(a, b, chr(107))})')} = {sig(1, n, f'({a}j + c)', 'j')}$. Find the number $c$.",
             m(c), [(m(b), "steps", ("Индексийн утгууд өөрчлөгдсөн тул тогтмол тоо бас өөрчлөгдөнө.", "The values of the index have changed, so the constant changes too.")), (m(a * lo + b), "steps", (f"Энэ нь эхний нэмэгдэхүүн. Баруун талд $j = 1$ үед ${a} + c$ гарна.", f"That is the first number of the sum. On the right, $j = 1$ gives ${a} + c$.")),
                    (m(b - a * s), "sign", (f"$j = 1$ үед $k = {lo}$ байх ёстой. Шилжилтийн тэмдгийг шалгаарай.", f"$j = 1$ must match $k = {lo}$. Check the sign of the shift."))],
             (f"$j = 1$ үед $k = {lo}$ тул $k = {sh}$. ${a}({sh}) {sg(b)} = {lin(a, c, 'j')}$, $c = {c}$.", f"$j = 1$ matches $k = {lo}$, so $k = {sh}$. ${a}({sh}) {sg(b)} = {lin(a, c, 'j')}$ and $c = {c}$."),
             ("Хоёр нийлбэрийн эхний нэмэгдэхүүнийг тэнцүүлээрэй.", "Set the first numbers of the two sums equal."), [f"Eq(Sum({a}*k+({b}), (k,{lo},{hi})).doit(), Sum({a}*k+({c}), (k,1,{n})).doit())"])


@G_.kind("recall", 4, [(1, 99), (4, 48), (9, 120)])
def _(p, n):
    x, y = math.isqrt(p), math.isqrt(n + 1)
    assert x * x == p and y * y == n + 1
    t = lambda k: f"\\frac{{1}}{{\\sqrt{{{k}}} + \\sqrt{{{k + 1}}}}}"
    return P(f"${sig(p, n, chr(92) + 'frac{1}{' + chr(92) + 'sqrt{k} + ' + chr(92) + 'sqrt{k + 1}}')}$ нийлбэрийг олоорой.", f"Find the sum ${sig(p, n, chr(92) + 'frac{1}{' + chr(92) + 'sqrt{k} + ' + chr(92) + 'sqrt{k + 1}}')}$.",
             m(y - x), [(m(y + x), "sign", ("Хураагдсаны дараа эхний язгуур хасах тэмдэгтэй үлдэнэ.", "After the cancelling, the first root stays with a minus sign.")), (m(y), "short-sum", (f"Эхний гишүүнээс үлдсэн $\\sqrt{{{p}}}$ тоог хасаагүй байна.", f"The $\\sqrt{{{p}}}$ left from the first term was not subtracted.")),
                        (m(Q(1, x + y)), "sum", ("Бутархайнуудын хуваарийг ингэж нэмж болохгүй. Эхлээд хуваарийг язгуураас чөлөөлнө.", "The denominators cannot be joined like this. First clear the roots from the denominator."))],
             (f"Хүртвэр, хуваарийг $\\sqrt{{k + 1}} - \\sqrt{{k}}$ илэрхийллээр үржүүлэхэд гишүүн бүр $\\sqrt{{k + 1}} - \\sqrt{{k}}$ болно. Дундах язгуурууд хураагдаж, $\\sqrt{{{n+1}}} - \\sqrt{{{p}}} = {y} - {x} = {y-x}$ үлдэнэ.", f"Multiplying top and bottom by $\\sqrt{{k + 1}} - \\sqrt{{k}}$ turns each term into $\\sqrt{{k + 1}} - \\sqrt{{k}}$. The roots in the middle cancel and $\\sqrt{{{n+1}}} - \\sqrt{{{p}}} = {y} - {x} = {y-x}$ is left."),
             ("Нэг гишүүний хуваарийг язгуураас чөлөөлөөд, хөрш гишүүдийг нэмж үзээрэй.", "Clear the roots from the denominator of one term, then add neighbouring terms."), [f"Eq(expand((sqrt(k+1)-sqrt(k))*(sqrt(k+1)+sqrt(k))), 1)", f"Eq(sqrt({n+1})-sqrt({p}), {y-x})"])


# ---------------------------------------------------------------- G
H_ = Part("G", 2, ("Рекуррент томьёо", "Recursive formulas"),
          ("Рекуррент томьёо эхний гишүүн ба дараагийн гишүүнд очих дүрмээс бүрдэнэ.", "A recursive formula has a first term and a rule for the next term."),
          ("Рекуррент томьёогоор гишүүн олох, түүнийг зохиох, $n$ дүгээр гишүүний томьёо руу хөрвүүлэх.", "Use a recursive formula, build one, and turn it into a formula for the $n$th term."),
          ("$a_{n+1} = a_n + d$ нь арифметик, $a_{n+1} = ra_n$ нь геометр прогресс.", "$a_{n+1} = a_n + d$ is arithmetic and $a_{n+1} = ra_n$ is geometric."))


@H_.kind("direct", 1, [(2, "a_n + 2n", lambda a, n: a + 2 * n, 12, "Нэмэх тоо алхам бүрд өөрчлөгдөнө: $2,\\ 4,\\ 6,\\ \\ldots$.", "The number added changes at every step: $2,\\ 4,\\ 6,\\ \\ldots$."),
                       (1, "n \\cdot a_n", lambda a, n: n * a, 6, "Үржүүлэгч алхам бүрд өөрчлөгдөнө. Бүх алхмыг хийгээрэй.", "The factor changes at every step. Carry out all the steps."),
                       (0, "a_n + n^2", lambda a, n: a + n * n, 25, "Энэ нь зөвхөн сүүлийн алхамд нэмсэн тоо.", "That is only the number added in the last step.")])
def _(a, t, g, w, mn, en):
    v = [a]
    for n in range(1, 7):
        v.append(g(v[-1], n))
    return P(f"Дараалал $a_1 = {a}$, $a_{{n+1}} = {t}$ рекуррент томьёогоор өгөгдөв. $a_6$ гишүүнийг олоорой.", f"A sequence is given by the recursive formula $a_1 = {a}$, $a_{{n+1}} = {t}$. Find $a_6$.",
             m(v[5]), [(m(v[4]), "steps", ("Энэ нь $a_5$. Нэг алхам дутуу байна.", "That is $a_5$. One step is missing.")), (m(v[6]), "steps", ("Энэ нь $a_7$. Нэг алхам илүү байна.", "That is $a_7$. That is one step too many.")), (m(w), "rule", (mn, en))],
             (f"$n = 1,\\ 2,\\ 3,\\ 4,\\ 5$ гэж дараалан орлуулна: ${j(v[:6])}$.", f"Put in $n = 1,\\ 2,\\ 3,\\ 4,\\ 5$ in turn: ${j(v[:6])}$."),
             ("$a_2$-ыг олохдоо $n = 1$ гэж орлуулна.", "To find $a_2$, put in $n = 1$."), [f"Eq({'2+2+4+6+8+10' if a == 2 else 'factorial(5)' if a == 1 else '1+4+9+16+25'}, {v[5]})"])


@H_.kind("find-the-mistake", 1, [(2, 3, ("Анужин", "Anujin")), (1, 4, ("Мөнх-Эрдэнэ", "Munkh-Erdene")), (5, -2, ("Содном", "Sodnom"))])
def _(a, r, nm):
    w = [a + i * r for i in range(5)]
    v = [a * r ** i for i in range(5)]
    return P(f"{nm[0]} $a_1 = {a}$, $a_{{n+1}} = {r}a_n$ дарааллын эхний таван гишүүнийг ${j(w)}$ гэж бичээд нийлбэрийг нь ${sum(w)}$ гэж олжээ. Алдааг засаж, эхний таван гишүүний зөв нийлбэрийг олоорой.", f"{nm[1]} wrote the first five terms of the sequence $a_1 = {a}$, $a_{{n+1}} = {r}a_n$ as ${j(w)}$ and found their sum, ${sum(w)}$. Correct the mistake and find the right sum of the first five terms.",
             m(sum(v)), [(m(sum(w)), "claim", (f"$a_{{n+1}} = {r}a_n$ дүрэм {W(r, 'acc')} нэмэхгүй, {W(r, 'ins')} үржүүлнэ.", f"The rule $a_{{n+1}} = {r}a_n$ multiplies by ${r}$. It does not add ${r}$.")),
                         (m(sum(v[:4])), "short-sum", ("Энэ нь эхний дөрвөн гишүүний нийлбэр.", "That is the sum of the first four terms.")), (m(v[4]), "last-term", ("Энэ нь $a_5$. Таван гишүүнийг бүгдийг нь нэмнэ.", "That is $a_5$. Add all five terms."))],
             (f"Дүрэм {W(r, 'ins')} үржүүлнэ: ${j(v)}$. Нийлбэр нь ${sum(v)}$.", f"The rule multiplies by ${r}$: ${j(v)}$. The sum is ${sum(v)}$."),
             ("Дүрэм $a_n$ гишүүн дээр тоо нэмж байна уу, эсвэл түүнийг тоогоор үржүүлж байна уу?", "Does the rule add a number to $a_n$ or multiply it?"), [f"Eq(Sum({a}*({r})**(k-1), (k,1,5)).doit(), {sum(v)})"])


@H_.kind("reverse", 2, [("4 \\cdot 3^n", "3a_n", ["4a_n", "a_n + 3", "12a_n"], "4 \\cdot 3^{n+1} = 3 \\cdot 4 \\cdot 3^n", "4*3**x", "3*(4*3**x)", "$12,\\ 36,\\ 108$", ["$48$", "$15$", "$144$"]),
                        ("10 - 6n", "a_n - 6", ["-6a_n", "10 - 6a_n", "a_n + 6"], "10 - 6(n + 1) = (10 - 6n) - 6", "10-6*x", "(10-6*x)-6", "$4,\\ -2,\\ -8$", ["$-24$", "$-14$", "$10$"]),
                        ("2^n - 1", "2a_n + 1", ["2a_n", "2a_n - 1", "a_n + 2"], "2^{n+1} - 1 = 2(2^n - 1) + 1", "2**x-1", "2*(2**x-1)+1", "$1,\\ 3,\\ 7$", ["$2$", "$1$", "$3$"])])
def _(f, ans, w, why, sf, sg_, fst, a2):
    A_ = lambda t: "$" + t.replace("a_n", "x") + "$"
    third = ("Эхний хоёр гишүүнд таарах боловч $a_3 = 5$ гарна.", "It fits the first two terms, but gives $a_3 = 5$.")
    fb = lambda i: third if (f, i) == ("2^n - 1", 2) else (f"Энэ дүрмээр $a_2$ нь {a2[i]} болно. Томьёогоор шалгаарай.", f"This rule makes $a_2$ equal to {a2[i]}. Check it with the formula.")
    return P(f"Дараалал $a_n = {f}$ томьёогоор өгөгдөв. $a_n = x$ гэж тэмдэглэв. Дараагийн $a_{{n+1}}$ гишүүнийг зөвхөн $x$ ба тоогоор илэрхийлээрэй.", f"A sequence is given by $a_n = {f}$. Let $a_n = x$. Express the next term $a_{{n+1}}$ using only $x$ and numbers.",
             A_(ans), [(A_(t), "rule", fb(i)) for i, t in enumerate(w)],
             (f"$a_{{n+1}} = {why}$. Иймд $a_{{n+1}} = {ans}$, өөрөөр хэлбэл {A_(ans)}. Эхний гишүүд: {fst}.", f"$a_{{n+1}} = {why}$. So $a_{{n+1}} = {ans}$, which is {A_(ans)}. The first terms are {fst}."),
             ("Эхний гурван гишүүнийг бичээд, нэгээс нөгөөд хэрхэн очихыг ажиглаарай.", "Write the first three terms and see how to get from one to the next."), [f"Eq(simplify(({sf}).subs(x, x+1) - ({sg_})), 0)"])


def _cuts():
    A_ = [(15, 160), (135, 285), (255, 45)]
    p, o = {"o": (0, 0)}, [circle("o", 3)]
    for i, (a, b) in enumerate(A_):
        for n, t in (("p", a), ("q", b)):
            p[f"{n}{i}"] = (3 * math.cos(math.radians(t)), 3 * math.sin(math.radians(t)))
        o.append(seg(f"p{i}", f"q{i}"))
    return geo_fig(p, o, height=160)


@H_.kind("figure", 3, [10, 12, 20])
def _(n):
    v = 1 + n * (n + 1) // 2
    return P(f"Дугуй бялууг шулуунаар зүснэ. Шинэ зүсэлт бүр өмнөх бүх зүсэлтийг бялуун дотор огтлох бөгөөд нэг цэгт гурван зүсэлт огтлолцохгүй. Зурагт $3$ зүсэлтээр $7$ хэсэг гарсныг үзүүлэв. ${n}$ зүсэлтээр хэдэн хэсэг гарах вэ?", f"A round cake is cut along straight lines. Every new cut crosses all the earlier cuts inside the cake, and no three cuts meet at one point. The figure shows $3$ cuts making $7$ pieces. How many pieces do ${n}$ cuts make?",
             m(v), [(m(v - 1), "no-first", ("Нэг ч зүсэлтгүй үед $1$ хэсэг байсныг нэмээгүй байна.", "The $1$ piece there was before any cut was left out.")), (m(v - n), "steps", (f"Энэ нь ${n-1}$ зүсэлтийн хариу.", f"That is the answer for ${n-1}$ cuts.")), (m(2 * n), "family", ("Зүсэлт бүр ижил тооны хэсэг нэмэхгүй. $1,\\ 2,\\ 3$ зүсэлтийн дараах хэсгүүдийг тоолоорой.", "The cuts do not all add the same number of pieces. Count the pieces after $1,\\ 2,\\ 3$ cuts."))],
             (f"$n$ дэх зүсэлт өмнөх $n - 1$ зүсэлтийг огтолж, $n$ хэсэг нэмнэ: $a_n = a_{{n-1}} + n$, $a_0 = 1$. $a_{{{n}}} = 1 + (1 + 2 + \\ldots + {n}) = {v}$.", f"Cut number $n$ crosses the $n - 1$ earlier cuts and adds $n$ pieces: $a_n = a_{{n-1}} + n$, $a_0 = 1$. $a_{{{n}}} = 1 + (1 + 2 + \\ldots + {n}) = {v}$."),
             ("Гурав дахь зүсэлт хэдэн хэсэг нэмсэн бэ? Дөрөв дэх нь хэдийг нэмэх вэ?", "How many pieces did the third cut add? How many will the fourth add?"), [f"Eq(1+Sum(k, (k,1,{n})).doit(), {v})", "Eq(1+1+2+3, 7)"], fig=_cuts())


@H_.kind("explain", 3, [(3, -8), (-2, 9), (Q(1, 2), 6)])
def _(p, q):
    p = Q(p)
    v = q / (1 - p)
    t = lin(p, q, "a_n")
    return P(f"$a_{{n+1}} = {t}$ рекуррент томьёотой дарааллын бүх гишүүн хоорондоо тэнцүү байх $a_1$-ийг олоорой.", f"A sequence has the rule $a_{{n+1}} = {t}$. Find $a_1$ for which all the terms are equal.",
             m(v), [(m(-v), "sign", (f"$a_2$-ыг шалгаарай: ${rat(p)} \\cdot ({rat(-v)}) {sg(q)} = {rat(-p*v+q)}$.", f"Check $a_2$: ${rat(p)} \\cdot ({rat(-v)}) {sg(q)} = {rat(-p*v+q)}$.")),
                    (m(q / (1 + p)), "sign", ("$a_1$-ийг агуулсан гишүүдийг нэг талд гаргахдаа тэмдгийг нь солиогүй байна.", "The sign was not changed when the terms with $a_1$ were brought to one side.")),
                    (m(-q / p), "order", ("Энэ үед $a_2 = 0$ болно. $a_2 = a_1$ байх ёстой.", "Then $a_2 = 0$. We need $a_2 = a_1$.")), (m(q), "order", (f"$a_2$-ыг шалгаарай: ${rat(p)} \\cdot {par(q)} {sg(q)} = {rat(p*q+q)}$.", f"Check $a_2$: ${rat(p)} \\cdot {par(q)} {sg(q)} = {rat(p*q+q)}$."))],
             (f"$a_2 = a_1$ байх ёстой. $a_1 = x$ гэвэл $x = {lin(p, q)}$, $x = {rat(v)}$. Дараагийн бүх гишүүн мөн ${rat(v)}$.", f"We need $a_2 = a_1$. With $a_1 = x$ this is $x = {lin(p, q)}$, so $x = {rat(v)}$. All later terms are ${rat(v)}$ too."),
             ("$a_1 = x$ гэж тэмдэглээд $a_2 = x$ тэгшитгэлийг бичээрэй.", "Write $a_1 = x$ and set $a_2 = x$."), [f"Eq({S(p)}*{S(v)}+({q}), {S(v)})"])


@H_.kind("modelling", 4, [(1000, 2, 100), (2000, 1, 120), (500, 2, 60)])
def _(b, p, c):
    k = 1 + Q(p, 100)
    x = [Q(b)]
    for _i in range(2):
        x.append(x[-1] * k - c)
    d1, d2 = x[0] - x[1], x[1] - x[2]
    T = lambda v: (f"${dec(v)}$ мянган төгрөг", f"${dec(v)}$ thousand tugriks")
    t = lambda h, w: table([h, "$0$", "$1$", "$2$"], [[w] + [f"${dec(v)}$" for v in x]])
    return P(f"Зээлийн үлдэгдэлд сар бүр эхлээд тогтмол хувийн хүү нэмэгдэж, дараа нь тогтмол дүн төлнө. Төлбөрийн дараах үлдэгдлийг мянган төгрөгөөр өгөв.{t('Сар', 'Үлдэгдэл')}Сар бүр хэдэн мянган төгрөг төлдөг вэ?", f"Every month interest at a fixed percent is first added to the balance of a loan, and then a fixed amount is paid. The table gives the balance after each payment, in thousands of tugriks.{t('Month', 'Balance')}How many thousand tugriks are paid every month?",
             T(c), [(T(d1), "ratio", ("Энэ нь үлдэгдлийн бууралт. Төлбөрийн нэг хэсэг хүүд явдаг.", "That is how much the balance fell. A part of the payment covers the interest.")), (T(d2), "ratio", ("Энэ нь хоёр дахь сарын бууралт, төлбөр биш.", "That is the fall in the second month, not the payment.")), (T(b * Q(p, 100)), "ratio", ("Энэ нь эхний сарын хүү.", "That is the interest of the first month."))],
             (f"$a_{{n+1}} = ka_n - c$, энд $c$ нь төлбөр. ${dec(x[1])} = {b}k - c$, ${dec(x[2])} = {dec(x[1])}k - c$. Хасвал ${dec(d2)} = {dec(d1)}k$, $k = {dec(k)}$. $c = {b} \\cdot {dec(k)} - {dec(x[1])} = {c}$.", f"$a_{{n+1}} = ka_n - c$, where $c$ is the payment. ${dec(x[1])} = {b}k - c$ and ${dec(x[2])} = {dec(x[1])}k - c$. Subtracting, ${dec(d2)} = {dec(d1)}k$, $k = {dec(k)}$. $c = {b} \\cdot {dec(k)} - {dec(x[1])} = {c}$."),
             ("$a_{n+1} = ka_n - c$ гэж бичээд хүснэгтээс хоёр тэгшитгэл гаргаарай.", "Write $a_{n+1} = ka_n - c$ and get two equations from the table."), [f"Eq({b}*{S(k)}-{c}, {S(x[1])})", f"Eq({S(x[1])}*{S(k)}-{c}, {S(x[2])})"])


@H_.kind("multi-step", 4, [(3, 3, -4), (7, 2, 3), (10, Q(1, 2), 2)])
def _(a, r, q):
    r = Q(r)
    c = q / (1 - r)
    b = a - c
    pw = lambda e: f"{rat(r) if r.q == 1 else fac(r)}^{{{e}}}"
    f = lambda e, c_: f"$a_n = {'' if b == 1 else rat(b) + ' ' + chr(92) + 'cdot '}{pw(e)}{' ' + sg(c_) if c_ else ''}$"
    a2 = lambda e, c_: rat(b * r ** e + c_)
    return P(f"Дараалал $a_1 = {a}$, $a_{{n+1}} = {lin(r, q, 'a_n')}$ рекуррент томьёогоор өгөгдөв. $b_n = a_n {sg(-c)}$ дараалал геометр прогресс болно. $a_n$ гишүүний томьёог $n$-ээр бичээрэй.", f"A sequence is given by $a_1 = {a}$, $a_{{n+1}} = {lin(r, q, 'a_n')}$. The sequence $b_n = a_n {sg(-c)}$ is geometric. Write the formula for $a_n$ in terms of $n$.",
             f("n-1", c), [(f("n-1", 0), "order", ("Энэ нь $b_n$-ийн томьёо. Эндээс $a_n$ руу буцаарай.", "That is the formula for $b_n$. Go back from it to $a_n$.")), (f("n-1", -c), "sign", (f"$a_n = b_n {sg(c)}$. $n = 1$ үед ${a}$ гарах эсэхийг шалгаарай.", f"$a_n = b_n {sg(c)}$. Check whether $n = 1$ gives ${a}$.")), (f("n", c), "steps", (f"$n = 1$ үед ${a}$ биш, ${a2(1, c)}$ гарна.", f"For $n = 1$ this gives ${a2(1, c)}$, not ${a}$."))],
             (f"$b_1 = {a} {sg(-c)} = {rat(b)}$, $b_{{n+1}} = {rat(r)}b_n$. $b_n = {rat(b)} \\cdot {pw('n-1')}$, $a_n = b_n {sg(c)}$. Шалгалт: $a_2 = {rat(r*a+q)}$.", f"$b_1 = {a} {sg(-c)} = {rat(b)}$, $b_{{n+1}} = {rat(r)}b_n$. $b_n = {rat(b)} \\cdot {pw('n-1')}$, $a_n = b_n {sg(c)}$. Check: $a_2 = {rat(r*a+q)}$."),
             ("Эхлээд $b_1$-ийг олж, $b_n$-ийн томьёог бичээрэй.", "Find $b_1$ first and write the formula for $b_n$."), [f"Eq({S(b)}*{S(r)}**0+({S(c)}), {a})", f"Eq(simplify({S(b)}*{S(r)}**x+({S(c)}) - ({S(r)}*({S(b)}*{S(r)}**(x-1)+({S(c)}))+({q}))), 0)"])


# ---------------------------------------------------------------- H
I_ = Part("H", 3, ("Холимог бодлогууд", "Mixed problems"),
          ("Прогрессийг тэгшитгэл, логарифм, олон гишүүнт, геометртэй хамтад нь хэрэглэнэ.", "Use sequences together with equations, logarithms, polynomials and geometry."),
          ("Прогрессийн чанарыг өөр сэдвийн санаатай нэгтгэж олон алхамтай бодлого бодох.", "Join a property of a sequence with an idea from another topic in a multi-step problem."),
          ("$a,\\ b,\\ c$ арифметик бол $2b = a + c$, геометр бол $b^2 = ac$.", "If $a,\\ b,\\ c$ are arithmetic, $2b = a + c$. If geometric, $b^2 = ac$."))


@I_.kind("recall", 3, [(3, 9, 3, 2), (2, 8, 1, 3), (4, 12, 4, 2)])
def _(p, q, x, b):
    L = lambda t: f"\\log_{{{b}}} {t}"
    return P(f"${L('x')}$, ${L(f'(x + {p})')}$, ${L(f'(x + {q})')}$ нь арифметик прогрессийн дараалсан гурван гишүүн. $x$-ийг олоорой.", f"${L('x')}$, ${L(f'(x + {p})')}$ and ${L(f'(x + {q})')}$ are three consecutive terms of an arithmetic sequence. Find $x$.",
             m(x), [(m(Q(p * p, q)), "arith", (f"$(x + {p})^2$ илэрхийллийг задлахад дундах гишүүн ${2*p}x$ гарна.", f"Expanding $(x + {p})^2$ gives a middle term ${2*p}x$.")), (m(-x), "sign", ("Логарифмын доорх тоо эерэг байх ёстой.", "The number under a logarithm must be positive.")), (m(x + p), "order", (f"Энэ нь $x + {p}$ илэрхийллийн утга.", f"That is the value of $x + {p}$."))],
             (f"$2{L(f'(x + {p})')} = {L('x')} + {L(f'(x + {q})')}$, $(x + {p})^2 = x(x + {q})$, ${2*p}x + {p*p} = {q}x$, $x = {x}$. Тоонууд нь ${j([x, x+p, x+q])}$ бүгд эерэг.", f"$2{L(f'(x + {p})')} = {L('x')} + {L(f'(x + {q})')}$, $(x + {p})^2 = x(x + {q})$, ${2*p}x + {p*p} = {q}x$, $x = {x}$. The numbers ${j([x, x+p, x+q])}$ are all positive."),
             ("Дундах гишүүнийг хоёр дахин авбал захын хоёр гишүүний нийлбэртэй тэнцүү. Логарифмын чанарыг ашиглаарай.", "Twice the middle term equals the sum of the outer two. Use the laws of logarithms."), [f"Eq(({x}+{p})**2, {x}*({x}+{q}))", f"{x} > 0"])


def _tri():
    p = {"A": (0, 0), "B": (4, 0), "C": (0, 3)}
    return geo_fig(p, [seg("A", "B", "x"), seg("C", "A", "x − d"), seg("B", "C", "x + d"), ang("A", "B", "C", right=True)], height=160)


@I_.kind("figure", 3, [3, 5, 4])
def _(k):
    U = lambda v: (f"${v}$ см²", f"${v}$ cm²")
    a, b, c = 3 * k, 4 * k, 5 * k
    return P(f"Зурагт тэгш өнцөгт гурвалжны талуудыг тэмдэглэжээ. Талуудын урт арифметик прогресс үүсгэнэ, $d > 0$. Периметр нь ${12*k}$ см бол талбай нь хэдэн см² вэ?", f"The figure shows a right triangle with its sides marked. Their lengths form an arithmetic sequence with $d > 0$. The perimeter is ${12*k}$ cm. What is the area in cm²?",
             U(6 * k * k), [(U(12 * k * k), "not-half", ("Хоёр катетын үржвэрийг хоёрт хуваана.", "Divide the product of the two legs by two.")), (U(10 * k * k), "order", ("Гипотенузыг өндөр болгож авчээ. Талбайд хоёр катетыг хэрэглэнэ.", "The hypotenuse was used as a height. The area needs the two legs.")), (U(b), "order", ("Энэ нь дундах талын урт.", "That is the length of the middle side."))],
             (f"$3x = {12*k}$, $x = {b}$. $({b} - d)^2 + {b}^2 = ({b} + d)^2$, ${4*b}d = {b*b}$, $d = {k}$. Катетууд ${a}$ ба ${b}$ см, талбай $\\frac{{{a} \\cdot {b}}}{{2}} = {6*k*k}$ см².", f"$3x = {12*k}$, $x = {b}$. $({b} - d)^2 + {b}^2 = ({b} + d)^2$, ${4*b}d = {b*b}$, $d = {k}$. The legs are ${a}$ and ${b}$ cm, and the area is $\\frac{{{a} \\cdot {b}}}{{2}} = {6*k*k}$ cm²."),
             ("Гурван талын нийлбэрт $d$ хураагдана.", "The $d$ cancels in the sum of the three sides."), [f"Eq({a}**2+{b}**2, {c}**2)", f"Eq({a}+{b}+{c}, {12*k})", f"Eq({b}-{a}, {c}-{b})", f"Eq(Rational({a}*{b},2), {6*k*k})"], fig=_tri())


@I_.kind("multi-step", 3, [(6, 3, (1, 2, 7)), (8, 6, (1, 1, 13)), (9, 5, (1, 1, 6))])
def _(c, d, ad):
    t = [c - d, c, c + d]
    g = [x + y for x, y in zip(t, ad)]
    assert g[1] ** 2 == g[0] * g[2]
    al = next(e for e in range(-60, 0) if (c - e + ad[0]) * (c + e + ad[2]) == g[1] ** 2)
    s0, s1 = c + ad[0], c + ad[2]
    return P(f"Өсөх арифметик прогрессийн дараалсан гурван гишүүний нийлбэр ${3*c}$. Тэдгээрт дарааллаар нь ${ad[0]}$, ${ad[1]}$, {W(ad[2], 'acc')} нэмбэл геометр прогрессийн дараалсан гурван гишүүн гарна. Анхны гурван тоог өсөх дарааллаар бичээрэй.", f"Three consecutive terms of an increasing arithmetic sequence add up to ${3*c}$. Adding ${ad[0]}$, ${ad[1]}$, ${ad[2]}$ to them in order gives three consecutive terms of a geometric sequence. Write the three original numbers in increasing order.",
             m(j(t)), [(m(j(g)), "order", ("Энэ нь нэмсний дараах геометр прогресс.", "That is the geometric sequence after the adding.")), (m(j([c - al, c, c + al])), "sign", ("Энэ прогресс буурч байна.", "This sequence decreases.")),
                       (m(j([c - d - 1, c, c + d + 1])), "arith", ("Нэмсний дараа $b^2 = ac$ биелэхгүй. Шалгаарай.", "After the adding, $b^2 = ac$ does not hold. Check it."))],
             (f"Дундах нь $\\frac{{{3*c}}}{{3}} = {c}$. $({c} - d + {ad[0]})({c} + d + {ad[2]}) = ({c} + {ad[1]})^2$, $({s0} - d)({s1} + d) = {g[1]**2}$. $d > 0$ тул $d = {d}$. Тоонууд: ${j(t)}$.", f"The middle one is $\\frac{{{3*c}}}{{3}} = {c}$. $({c} - d + {ad[0]})({c} + d + {ad[2]}) = ({c} + {ad[1]})^2$, $({s0} - d)({s1} + d) = {g[1]**2}$. Since $d > 0$, $d = {d}$. The numbers are ${j(t)}$."),
             (f"Гурван тоог $x - d$, $x$, $x + d$ гэж тэмдэглээрэй.", f"Call the three numbers $x - d$, $x$, $x + d$."), [f"Eq({sum(t)}, {3*c})", f"Eq({g[1]}**2, {g[0]}*{g[2]})"])


@I_.kind("multi-step", 3, [(4, 3), (2, 3), (-1, 4)])
def _(c, d):
    A2, A1, A0 = -3 * c, 3 * c * c - d * d, -c * (c * c - d * d)
    tm = lambda v, x: f" {'-' if v < 0 else '+'} {abs(v) if abs(v) != 1 or not x else ''}{x}"
    poly = "x^3" + tm(A2, "x^2") + tm(A1, "x") + tm(A0, "")
    sq = "x^2" + tm(-2 * c, "x") + tm(c * c - d * d, "")
    return P(f"${poly} = 0$ тэгшитгэлийн гурван шийд арифметик прогресс үүсгэнэ. Хамгийн их шийдийг олоорой.", f"The three roots of the equation ${poly} = 0$ form an arithmetic sequence. Find the greatest root.",
             m(c + d), [(m(c), "order", ("Энэ нь дундах шийд.", "That is the middle root.")), (m(c - d), "order", ("Энэ нь хамгийн бага шийд.", "That is the least root.")), (m(-(c + d)), "sign", ("Хаалт тэг болох $x$-ийн тэмдгийг шалгаарай.", "Check the sign of the $x$ that makes the bracket zero."))],
             (f"Шийдүүд $m - d$, $m$, $m + d$ бол $(x - m + d)(x - m)(x - m - d)$ үржвэрт $x^2$-ийн коэффициент $-3m = {A2}$, $m = {c}$. ${poly} = (x {sg(-c)})({sq})$. Үлдсэн шийдүүд ${c-d}$ ба ${c+d}$.", f"With roots $m - d$, $m$, $m + d$ the coefficient of $x^2$ in $(x - m + d)(x - m)(x - m - d)$ is $-3m = {A2}$, so $m = {c}$. ${poly} = (x {sg(-c)})({sq})$. The other roots are ${c-d}$ and ${c+d}$."),
             ("Шийдүүдийг $m - d$, $m$, $m + d$ гэж аваад $x^2$-ийн коэффициентийг олоорой.", "Take the roots as $m - d$, $m$, $m + d$ and look at the coefficient of $x^2$."), [f"Eq(expand((x-({c-d}))*(x-({c}))*(x-({c+d}))), x**3+({A2})*x**2+({A1})*x+({A0}))"])


@I_.kind("reverse", 3, [(248, 594, 258, 139), (421, -297, 431, 931), (139, 792, 159, 248)])
def _(n, df, near, other):
    rv = lambda x: int(str(x)[::-1])
    ok = [x for x in range(100, 1000) if x % 10 and int(str(x)[1]) ** 2 == int(str(x)[0]) * (x % 10) and rv(x) - x == df]
    assert ok == [n] and rv(near) - near == df
    a, b, c = map(int, str(n))
    up = df > 0
    D_ = abs(df)
    dif = "c - a" if up else "a - c"
    return P(f"Гурван оронтой тооны цифрүүд тэгээс ялгаатай бөгөөд дарааллаараа геометр прогресс үүсгэнэ. Цифрүүдийг эсрэг дарааллаар бичихэд тоо {W(D_, 'ins')} {'ихэсдэг' if up else 'багасдаг'}. Анхны тоог олоорой.", f"The digits of a three-digit number are not zero and, in order, form a geometric sequence. Writing the digits in reverse order makes the number ${D_}$ {'greater' if up else 'smaller'}. Find the original number.",
             m(n), [(m(rv(n)), "order", ("Энэ нь цифрүүдийг эсрэг дарааллаар бичсэн тоо.", "That is the number with its digits reversed.")), (m(near), "family", (f"Ялгавар нь таарч байгаа боловч ${', '.join(str(near))}$ геометр прогресс биш.", f"The difference fits, but ${', '.join(str(near))}$ is not a geometric sequence.")),
                    (m(other), "arith", (f"Цифрүүд нь геометр прогресс боловч ялгавар нь ${abs(rv(other)-other)}$.", f"Its digits form a geometric sequence, but the difference is ${abs(rv(other)-other)}$."))],
             (f"Цифрүүд $a,\\ b,\\ c$ гэвэл $99({dif}) = {D_}$, ${dif} = {D_//99}$. Цифрүүд тэгээс ялгаатай, $ac = b^2$ бүтэн квадрат байх нь зөвхөн $a = {a}$, $c = {c}$ үед. Эндээс $b = {b}$. Тоо нь ${n}$.", f"With digits $a,\\ b,\\ c$ we get $99({dif}) = {D_}$, so ${dif} = {D_//99}$. The digits are not zero, and $ac = b^2$ is a perfect square only for $a = {a}$, $c = {c}$. This gives $b = {b}$. The number is ${n}$."),
             ("Тоог $100a + 10b + c$ гэж бичээд, цифрүүдийг нь эсрэгээр бичсэн тоотой ялгаврыг нь олоорой.", "Write the number as $100a + 10b + c$ and find its difference from the reversed number."), [f"Eq({rv(n)}-{n}, {df})", f"Eq({b}**2, {a}*{c})"])


@I_.kind("compare", 4, [(12000, 1200, 300, 5), (18000, 1600, 500, 4), (12000, 2000, 400, 5)])
def _(y, ya, hb, n):
    A_ = sa(y, ya, n)
    B_ = sa(Q(y, 2), hb, 2 * n)
    v = abs(A_ - B_)
    k = lambda t: big(int(t) * 1000)
    T = lambda t: (f"${k(t)}$ төгрөг", f"${k(t)}$ tugriks")
    w = B_ > A_
    return P(f"Цалингийн хоёр нөхцөлийг жишнэ. Нэгдүгээрт, эхний жил ${k(y)}$ төгрөг авч, жил бүр ${k(ya)}$ төгрөгөөр нэмүүлнэ. Хоёрдугаарт, эхний хагас жилд ${k(y//2)}$ төгрөг авч, хагас жил бүр ${k(hb)}$ төгрөгөөр нэмүүлнэ. ${n}$ жилийн нийт цалин хэдэн төгрөгөөр ялгаатай вэ?", f"Compare two pay offers. In the first you get ${k(y)}$ tugriks in the first year and ${k(ya)}$ tugriks more every year. In the second you get ${k(y//2)}$ tugriks in the first half-year and ${k(hb)}$ tugriks more every half-year. By how many tugriks do the totals for ${n}$ years differ?",
             T(v), [(T(abs(A_ - sa(Q(y, 2), hb, n) * 1)), "count", (f"${n}$ жилд ${n}$ биш, ${2*n}$ хагас жил бий.", f"In ${n}$ years there are ${2*n}$ half-years, not ${n}$.")), (T(abs(ya - 2 * hb) * n), "family", ("Зөвхөн нэмэгдлийг үржүүлж болохгүй. Нэмэгдэл дараагийн бүх хугацаанд хуримтлагдана.", "The raises alone cannot simply be multiplied. Each raise is paid in all later periods too.")), (T(ya * n * (n - 1) // 2), "sum", ("Энэ нь нэгдүгээр нөхцөлд бүх жилийн нэмэгдлийн нийлбэр.", "That is what all the raises of the first offer add up to."))],
             (f"Мянган төгрөгөөр: $\\frac{{{n}}}{{2}}(2 \\cdot {y} + {n-1} \\cdot {ya}) = {rat(A_)}$ ба $\\frac{{{2*n}}}{{2}}(2 \\cdot {y//2} + {2*n-1} \\cdot {hb}) = {rat(B_)}$. {'Хоёрдугаар' if w else 'Нэгдүгээр'} нөхцөл ${k(v)}$ төгрөгөөр илүү.", f"In thousands of tugriks: $\\frac{{{n}}}{{2}}(2 \\cdot {y} + {n-1} \\cdot {ya}) = {rat(A_)}$ and $\\frac{{{2*n}}}{{2}}(2 \\cdot {y//2} + {2*n-1} \\cdot {hb}) = {rat(B_)}$. The {'second' if w else 'first'} offer is ${k(v)}$ tugriks better."),
             (f"Хоёрдугаар нөхцөлд ${n}$ жилд хэдэн хагас жил байгаа вэ?", f"How many half-years are there in ${n}$ years in the second offer?"), [f"Eq(Abs(Sum({y}+{ya}*(k-1), (k,1,{n})).doit() - Sum({y//2}+{hb}*(k-1), (k,1,{2*n})).doit()), {S(v)})"])


@I_.kind("figure", 4, [(1, 8), (1, 6), (2, 9)])
def _(k, b):
    s, r = Q(b, 1 + k), Q(1, 1 + k)
    v = s * s / (1 - r * r)
    x, paths, t = Q(0), [], s
    for _i in range(3):
        paths.append([(float(x), 0), (float(x), float(t)), (float(x + t), float(t)), (float(x + t), 0), (float(x), 0)])
        x, t = x + t, t * r
    line = lin(-k, b)
    X = max(6, b // k + 2)
    return P(f"Зурагт $y = {line}$ шулуун ба $x$ тэнхлэгийн хооронд квадратуудыг зүүнээс баруун тийш залгуулан зурсны эхний гурвыг үзүүлэв. Квадрат бүрийн баруун дээд орой шулуун дээр оршино. Үүнийг төгсгөлгүй үргэлжлүүлбэл бүх квадратын талбайн нийлбэр хэд болох вэ?", f"Squares are drawn side by side from left to right between the line $y = {line}$ and the $x$-axis. The figure shows the first three. The upper right corner of each square lies on the line. If this goes on without end, what is the sum of the areas of all the squares?",
             m(v), [(m(s * s / (1 - r)), "ratio", (f"Талын харьцаа ${rat(r)}$. Талбайн харьцаа нь түүний квадрат.", f"The ratio of the sides is ${rat(r)}$. The ratio of the areas is its square.")), (m(s * s * (1 + r * r + r ** 4)), "short-sum", ("Энэ нь зөвхөн эхний гурван квадратын талбай.", "That is the area of the first three squares only.")), (m(s / (1 - r)), "sum", ("Энэ нь талуудын нийлбэр. Талбайг асуусан.", "That is the sum of the sides. The question asks for the areas."))],
             (f"Эхний квадратын тал $s$ бол $s = {line.replace('x', 's')}$, $s = {rat(s)}$. Дараагийн квадратуудын тал ${rat(s*r)}$, ${rat(s*r*r)}$, талын харьцаа ${rat(r)}$, талбайн харьцаа ${rat(r*r)}$. $S = \\frac{{{rat(s*s)}}}{{1 - {rat(r*r)}}} = {rat(v)}$.", f"If the first square has side $s$, then $s = {line.replace('x', 's')}$ and $s = {rat(s)}$. The next sides are ${rat(s*r)}$ and ${rat(s*r*r)}$, so the ratio of the sides is ${rat(r)}$ and the ratio of the areas ${rat(r*r)}$. $S = \\frac{{{rat(s*s)}}}{{1 - {rat(r*r)}}} = {rat(v)}$."),
             ("Эхний квадратын тал $s$ бол түүний баруун дээд орой $(s,\\ s)$ цэг.", "If the first square has side $s$, its upper right corner is $(s,\\ s)$."), [f"Eq({S(s)}, {b}-{k}*{S(s)})", f"Eq({S(s*r)}, {b}-{k}*({S(s)}+{S(s*r)}))", f"Eq(Sum(({S(s)}*{S(r)}**k)**2, (k,0,oo)).doit(), {S(v)})"],
             fig=plane(x=(-1, X), y=(-1, b + 1), lines=[(-k, b)], paths=paths))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санаа нэгтгэсэн бодлогууд.", "Problems that combine several ideas."),
         ("Прогрессийн чанарыг танил бус нөхцөлд хэрэглэх.", "Use the properties of sequences in an unfamiliar setting."),
         ("Жижиг жишээ туршаад зүй тогтлыг нь олж, дараа нь ерөнхийд нь бичнэ.", "Try a small case, find the pattern and then write it in general."))


@Z.kind("multi-step", 4, [(1, 2, 3, 20), (1, 1, 2, 50), (1, 5, 4, 25)])
def _(one, q, c, n):
    v = Q(1, q + (n - 1) * c)
    rl = f"\\frac{{a_n}}{{1 + {c}a_n}}"
    a1 = rat(Q(1, q))
    return P(f"Дараалал $a_1 = {a1}$, $a_{{n+1}} = {rl}$ рекуррент томьёогоор өгөгдөв. ${an(n)}$ гишүүнийг олоорой.", f"A sequence is given by $a_1 = {a1}$, $a_{{n+1}} = {rl}$. Find ${an(n)}$.",
             m(v), [(m(1 / v), "order", (f"Энэ нь $\\frac{{1}}{{{an(n)}}}$. Урвуу тоог нь авна.", f"That is $\\frac{{1}}{{{an(n)}}}$. Take its reciprocal.")), (m(Q(1, q + n * c)), "steps"), (m(Q(1, q + (n - 2) * c)), "steps", (f"Энэ нь ${an(n-1)}$. Нэг алхам дутуу байна.", f"That is ${an(n-1)}$. One step is missing."))],
             (f"$\\frac{{1}}{{a_{{n+1}}}} = \\frac{{1 + {c}a_n}}{{a_n}} = \\frac{{1}}{{a_n}} + {c}$. Урвуу тоонууд нь арифметик прогресс: $\\frac{{1}}{{{an(n)}}} = {q} + {n-1} \\cdot {c} = {1/v}$, ${an(n)} = {rat(v)}$.", f"$\\frac{{1}}{{a_{{n+1}}}} = \\frac{{1 + {c}a_n}}{{a_n}} = \\frac{{1}}{{a_n}} + {c}$. The reciprocals form an arithmetic sequence: $\\frac{{1}}{{{an(n)}}} = {q} + {n-1} \\cdot {c} = {1/v}$, ${an(n)} = {rat(v)}$."),
             ("$\\frac{1}{a_n}$ дарааллын эхний гурван гишүүнийг бичээрэй.", "Write the first three terms of the sequence $\\frac{1}{a_n}$."), [f"Eq(simplify((1+{c}*x)/x - (1/x+{c})), 0)", f"Eq(1/(Rational({q})+{n-1}*{c}), {S(v)})"])


@Z.kind("reverse", 4, [200, 500, 1000])
def _(T):
    tri = lambda n: n * (n + 1) // 2
    ok = [(n, tri(n) - T) for n in range(2, 200) if 1 <= tri(n) - T <= n]
    assert len(ok) == 1
    n, v = ok[0]
    big_ = tri(n + 1) - T
    fb = lambda w: (f"$1$-ээс ${n}$ хүртэлх тоонуудаас {W(w, 'acc')} орхивол нийлбэр ${tri(n) - w}$ болно.", f"Leaving ${w}$ out of the numbers from $1$ to ${n}$ gives the sum ${tri(n) - w}$.")
    return P(f"Хулан $1$-ээс $n$ хүртэлх бүх натурал тоог нэмэхдээ нэг тоог орхисон тул ${T}$ гэсэн нийлбэр гарав. Орхисон тоог олоорой.", f"Khulan added all the natural numbers from $1$ to $n$ but left one number out, and got the sum ${T}$. Find the number she left out.",
             m(v), [(m(n), "order", fb(n)), (m(big_), "count", (f"$n = {n+1}$ гэвэл орхисон тоо ${big_}$ болж, {W(n+1, 'abl')} их гарна.", f"With $n = {n+1}$ the number left out would be ${big_}$, which is greater than ${n+1}$.")), (m(v + 1), "arith", fb(v + 1))],
             (f"$\\frac{{n(n + 1)}}{{2}}$ нь {W(T, 'abl')} их, гэхдээ ялгавар нь $n$-ээс ихгүй. $n = {n}$ үед $\\frac{{{n} \\cdot {n+1}}}{{2}} = {tri(n)}$. Орхисон тоо ${tri(n)} - {T} = {v}$.", f"$\\frac{{n(n + 1)}}{{2}}$ is greater than ${T}$, but by no more than $n$. For $n = {n}$, $\\frac{{{n} \\cdot {n+1}}}{{2}} = {tri(n)}$. The number left out is ${tri(n)} - {T} = {v}$."),
             (f"$\\frac{{n(n + 1)}}{{2}}$ нийлбэр {W(T, 'abl')} анх давах $n$-ийг олоорой.", f"Find the first $n$ for which $\\frac{{n(n + 1)}}{{2}}$ is greater than ${T}$."), [f"Eq({n}*{n+1}/2 - {T}, {v})", f"{(n-1)*n//2} <= {T}", f"{v} <= {n}"])


@Z.kind("reverse", 5, [(19, (4, 6, 9), (3, 6, 12), (3, 6, 10), (5, 6, 8)), (37, (9, 12, 16), (5, 10, 20), (8, 12, 17), (10, 12, 15)), (61, (16, 20, 25), (9, 18, 36), (15, 20, 26), (17, 20, 24))])
def _(s, t, w1, w2, w3):
    ok = [(a, b, s - a - b) for a in range(1, s) for b in range(a + 1, s) if s - a - b > b and b * b == a * (s - a - b)]
    assert ok == [t] and sum(w2) == sum(w3) == s
    a, b, c = t
    p, q = math.isqrt(a), math.isqrt(c)
    ng = ("Нийлбэр нь таарах боловч $b^2 = ac$ биелэхгүй.", "The sum fits, but $b^2 = ac$ does not hold.")
    return P(f"Гурван натурал тоо өсөх геометр прогресс үүсгэнэ. Нийлбэр нь ${s}$. Гурван тоог өсөх дарааллаар бичээрэй.", f"Three natural numbers form an increasing geometric sequence. Their sum is ${s}$. Write the three numbers in increasing order.",
             m(j(t)), [(m(j(w1)), "arith", (f"Энэ нь геометр прогресс боловч нийлбэр нь ${sum(w1)}$. Харьцаа бүхэл тоо байх албагүй.", f"This is a geometric sequence, but its sum is ${sum(w1)}$. The ratio does not have to be a whole number.")), (m(j(w2)), "family", ng), (m(j(w3)), "family", ng)],
             (f"Харьцаа нь хураагдашгүй $\\frac{{q}}{{p}}$ бутархай бол тоонууд нь $kp^2,\\ kpq,\\ kq^2$. $k(p^2 + pq + q^2) = {s}$. ${s}$ анхны тоо, $p^2 + pq + q^2 > 1$ тул $k = 1$. $p = 1,\\ 2,\\ \\ldots$ гэж шалгахад $p = {p}$, $q = {q}$ гарна: ${p*p} + {p*q} + {q*q} = {s}$.", f"With the ratio in lowest terms $\\frac{{q}}{{p}}$ the numbers are $kp^2,\\ kpq,\\ kq^2$. $k(p^2 + pq + q^2) = {s}$. As ${s}$ is prime and $p^2 + pq + q^2 > 1$, $k = 1$. Trying $p = 1,\\ 2,\\ \\ldots$ gives $p = {p}$, $q = {q}$: ${p*p} + {p*q} + {q*q} = {s}$."),
             ("Харьцааг хураагдашгүй $\\frac{q}{p}$ бутархайгаар бичвэл эхний тоо $p^2$ тоонд хуваагдана.", "Write the ratio as $\\frac{q}{p}$ in lowest terms. Then the first number is divisible by $p^2$."), [f"Eq({b}**2, {a}*{c})", f"Eq({a}+{b}+{c}, {s})", f"isprime({s})"])


@Z.kind("open", 5, [45, 100, 81])
def _(N):
    ws = [(k, a) for k in range(2, N) for a in range(1, N) if k * (2 * a + k - 1) == 2 * N]
    v = len(ws)
    odd = sum(1 for k, _a in ws if k % 2)
    lst = ",\\ ".join(str(k) for k, _a in ws)
    ex = ";\\ ".join(f"{a} + \\ldots + {a + k - 1}" if k > 2 else f"{a} + {a+1}" for k, a in ws)
    return P(f"{W(N, 'acc')} хоёр ба түүнээс олон дараалсан натурал тооны нийлбэр болгож хэдэн янзаар бичиж болох вэ? Нэмэгдэхүүнүүдийн байрыг сольсныг шинэ гэж тооцохгүй.", f"In how many ways can ${N}$ be written as a sum of two or more consecutive natural numbers? Changing the order of the numbers does not count as a new way.",
             m(v), [(m(v + 1), "count", (f"${N}$ гэсэн ганц тоог бас тоолжээ. Хамгийн багадаа хоёр нэмэгдэхүүн байна.", f"The single number ${N}$ was counted too. There must be at least two numbers.")), (m(odd), "short-sum", ("Зөвхөн сондгой тооны нэмэгдэхүүнтэйг нь тоолжээ. Тэгш тооны нэмэгдэхүүн бас байж болно.", "Only sums with an odd number of terms were counted. An even number of terms is possible too.")),
                    (m(2 * v + 1), "sign", ("Тэг ба сөрөг тоо орсон нийлбэрийг бас тоолжээ. Натурал тоо эерэг байна.", "Sums with zero and negative numbers were counted too. Natural numbers are positive."))],
             (f"$k$ нэмэгдэхүүн $a$-аас эхэлбэл $k(2a + k - 1) = {2*N}$. $k$ нь {W(2*N, 'gen')} хуваагч, $a \\ge 1$. Тохирох нь $k = {lst}$: ${ex}$. Нийт ${v}$.", f"If $k$ numbers start at $a$, then $k(2a + k - 1) = {2*N}$. So $k$ divides ${2*N}$, and $a \\ge 1$. This works for $k = {lst}$: ${ex}$. That is ${v}$ ways."),
             ("Нэмэгдэхүүний тоог $k$, эхнийхийг $a$ гэж тэмдэглээд нийлбэрийн томьёог бичээрэй.", "Let there be $k$ numbers starting at $a$ and write the formula for the sum."), [f"Eq({'+'.join('1' for _ in ws)}, {v})"] + [f"Eq({k}*(2*{a}+{k}-1), {2*N})" for k, a in ws])


PARTS = [A, B, C, D, E, G_, H_, I_, Z]
