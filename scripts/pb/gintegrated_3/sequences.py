# -*- coding: utf-8 -*-
"""Integrated Math 3 · Sequences, series and the binomial theorem.

Skill: turn a repeated change into one arithmetic or geometric sum, decide
whether an endless sum exists, and read one coefficient of (a + b)^n as a
number of ways, also inside a figure, a graph or a real situation.
What goes wrong: n is used for n - 1, the pair sum is taken n times instead of
n/2, a term is given for a sum, the power is put on the top of a fraction only,
an endless sum is written down without testing |r| < 1, and in a binomial term
the number in front, its power or its sign is lost.
Can do it: see which quantity changes by a constant step or a constant factor,
use symmetry, similarity or counting to shorten the sum, set up an equation for
the unknown and test the answer against the situation.
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import atan2, comb, cos, degrees, log2, pi, radians, sin, sqrt

import sympy as sp

from bank_kit import (WHY, F, P, Part, Q, R, W, ang, arc, big, circle, curve, flat, geo_fig, note, plane, polygon, pt, rat, region, seg, sg, table)
from chart_kit import pascal, slots, streets
from graph_kit import bars

UNIT, PREFIX = "sequences-series-and-the-binomial-theorem", "im3-se"
TITLE = ("Дараалал, цуваа ба биномын теорем", "Sequences, Series & the Binomial Theorem")
BLURB = ("Арифметик ба геометр цувааны нийлбэр, төгсгөлгүй геометр цуваа, Паскалийн гурвалжин, биномын теорем: дүрс, график, бодит нөхцөлтэй холбон.",
         "Arithmetic and geometric series, infinite geometric series, Pascal's triangle and the binomial theorem, tied to figures, graphs and real situations.")
MASTERY = {
    "skill": ("Тогтмол ялгавар эсвэл тогтмол харьцаатай хэмжигдэхүүнийг таньж нийлбэрийг нь олох, биномын задаргааны гишүүнийг тооллогоор уншина.",
              "Recognise a constant difference or a constant ratio, find the sum, and read a term of a binomial expansion as a count."),
    "mistakes": [
        ("$n$ дүгээр гишүүний томьёонд $n - 1$-ийн оронд $n$ хэрэглэх.", "Using $n$ instead of $n - 1$ in the formula for a term."),
        ("Хосын нийлбэрийг хагасын оронд бүтэн $n$-ээр үржүүлэх.", "Multiplying the pair sum by $n$ instead of by half of $n$."),
        ("Нийлбэр асуухад сүүлчийн гишүүнийг хариулах.", "Answering with the last term when the sum is asked for."),
        ("Бутархай харьцааны зөвхөн хүртвэрийг зэрэгт дэвшүүлэх.", "Raising only the numerator of a fractional ratio to the power."),
        ("$|r| < 1$ нөхцөлийг шалгалгүй төгсгөлгүй нийлбэрийн томьёо хэрэглэх.", "Using the formula for an infinite sum without testing $|r| < 1$."),
        ("Биномын гишүүнд хэсэглэлийн тоо, зэрэг эсвэл тэмдгийг орхих.", "Leaving out the combination, the power or the sign in a term of a binomial expansion."),
    ],
    "canDo": ("Дүрс, график, хүснэгт, өгүүлбэрээс дарааллыг олж, нийлбэрийг тэгш хэм, төсөө, тооллогоор хялбарчлан бодоод, хариугаа нөхцөлтэй нь тулгана.",
              "Find the sequence in a figure, a graph, a table or a story, shorten the sum with symmetry, similarity or counting, and test the answer against the situation."),
}
WHY.update({"x": ("Дахин шалгаарай.", "Check again.")})

x, h_ = sp.symbols("x h")


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${v if isinstance(v, str) else big(v) if Q(v).q == 1 else rat(v)}$"


def w(v, tag, mn, en):
    return (v if isinstance(v, tuple) or (isinstance(v, str) and "$" in v) else n(v), tag, (mn, en))


def pl(e, v=x, up=False):
    """A polynomial as printed; up=True: lowest power first."""
    p = sp.Poly(sp.expand(e), v)
    out = ""
    for (k,), c in (reversed(p.terms()) if up else p.terms()):
        a = abs(c)
        body = ("" if a == 1 and k else rat(a)) + ("" if k == 0 else str(v) if k == 1 else f"{v}^{k}")
        out += (("-" if c < 0 else "") if not out else (" - " if c < 0 else " + ")) + body
    return out


def bn(a, b):
    return f"\\binom{{{a}}}{{{b}}}"


def pc(v):
    """A decimal as printed."""
    return format(float(v), "g") if abs(float(v)) < 1e5 else str(v)


def ap(a, d, N):
    return [a + i * d for i in range(N)]


def rt(p, a=1):
    return (a * cos(radians(p)), a * sin(radians(p)))


SAN = ("Хариуг «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурвын нэгээр бичээрэй.", "Answer with one of the three: “always”, “sometimes”, “never”.")
AL, SO, NE = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Арифметик цуваа: хос ба дундаж", "Arithmetic series: pairs and means"),
         ("Арифметик цувааны хоёр үзүүрээс ижил зайтай хоёр гишүүний нийлбэр үргэлж ижил.", "In an arithmetic series two terms at the same distance from the two ends always have the same sum."),
         ("Арифметик цувааны нийлбэрийг хос, дундаж, тэгш хэмээр олох.", "Find arithmetic sums with pairs, the mean and symmetry."),
         ("Нийлбэр нь гишүүний тоог эхний ба сүүлчийн гишүүний дунджаар үржүүлсэнтэй тэнцүү: $S_n = \\frac{n}{2}(a_1 + a_n)$.", "The sum is the number of terms times the mean of the first and last term: $S_n = \\frac{n}{2}(a_1 + a_n)$."))


@A.kind("figure", 1, [(12, 3, 9, 2), (13, 3, 37, -3), (10, 4, 12, 3)])
def _(N, p, v, d):
    q = N + 1 - p
    u = v + (q - p) * d
    S_ = sum(v + (i - p) * d for i in range(1, N + 1))
    lab = [""] * N
    lab[p - 1], lab[q - 1] = v, u
    s = v + u
    return P("Зурагт нэг эгнээнд тавьсан бүх картыг харуулав. Картууд дээрх тоонууд зүүнээс баруун тийш арифметик прогресс үүсгэнэ. Хоёр картын тоо л харагдаж байна. Бүх карт дээрх тоонуудын нийлбэрийг олоорой.",
             "The figure shows all the cards laid in one row. From left to right the numbers on them form an arithmetic sequence. Only two of the numbers can be seen. Find the sum of the numbers on all the cards.",
             n(S_), [w(N * s, "pairs-not-halved", f"Картын тоог хосын нийлбэрээр үржүүлжээ. Хос бүрд хоёр карт ордог.", "The number of cards was multiplied by the pair sum. There are two cards in every pair."),
                     w(s, "stopped-early", "Энэ бол зөвхөн харагдаж буй хоёр картын нийлбэр.", "This is only the sum of the two cards that can be seen."),
                     w(N * v, "all-equal", f"Бүх карт дээр ${v}$ байгаа мэт бодожээ.", f"This treats every card as ${v}$."), w(N * u, "all-equal", f"Бүх карт дээр ${u}$ байгаа мэт бодожээ.", f"This treats every card as ${u}$.")],
             (f"Харагдаж буй хоёр карт эгнээний хоёр үзүүрээс ижил зайтай, иймд тэдний нийлбэр ${v} + {u} = {s}$ нь эхний ба сүүлчийн картын нийлбэртэй тэнцүү. Нийт ${N}$ карт бий: $S = {F(N, 2)} \\cdot {s} = {S_}$.",
              f"The two cards that can be seen are equally far from the two ends, so their sum ${v} + {u} = {s}$ is also the sum of the first and the last card. There are ${N}$ cards: $S = {F(N, 2)} \\cdot {s} = {S_}$."),
             ("Харагдаж буй хоёр карт хоёр үзүүрээс хэдэд байгааг тоолоорой.", "Count how far the two cards are from the two ends."),
             [f"Eq(Rational({N},2)*({v}+{u}), {S_})"], fig=slots(lab, height=70))


DAYS = {"fri": ("баасан гарагийн", "Fridays"), "mon": ("даваа гарагийн", "Mondays"), "sun": ("ням гарагийн", "Sundays")}


@A.kind("reverse", 1, [(80, "fri"), (62, "mon"), (85, "sun")])
def _(S_, day):
    sol = [(a, k) for a in range(1, 8) for k in (4, 5) if a + 7 * (k - 1) <= 31 and k * a + 7 * k * (k - 1) // 2 == S_]
    assert len(sol) == 1 and (sol[0][1] == 5 or sol[0][0] > 3)
    a, k = sol[0]
    o = 9 - k
    oth = Q(S_ - 7 * o * (o - 1) // 2, o)
    return P(f"Нэг сарын бүх {DAYS[day][0]} өдрийн тоог (жишээ нь $9$-ний өдөр бол $9$) нэмэхэд ${S_}$ гарчээ. Тэр сарын хамгийн эхний {DAYS[day][0]} өдрийн тоог олоорой.",
             f"The dates of all the {DAYS[day][1]} in one month (for example $9$ for the $9$th) add up to ${S_}$. Find the date of the first of them.",
             n(a), [w(a + 7 * (k - 1), "last-for-first", "Энэ бол сүүлчийнх нь.", "That is the last of them."), w(a + 7, "off-by-one", "Энэ бол хоёр дахь нь.", "That is the second of them."),
                    w(k, "count-for-term", "Энэ бол тийм өдрийн тоо ширхэг.", "That is how many such days there are.")],
             (f"Өдрүүд $a,\\ a + 7,\\ a + 14,\\ \\ldots$ гэж явна, сард $4$ эсвэл $5$ удаа тохионо. $4$ бол $4a + 42 = {S_}$, $5$ бол $5a + 70 = {S_}$. Эхнийхээс $a = {rat(Q(S_-42,4))}$, хоёр дахиас $a = {rat(Q(S_-70,5))}$. $1$-ээс $7$ хүртэлх натурал тоо байх ёстой тул $a = {a}$.",
              f"The dates are $a,\\ a + 7,\\ a + 14,\\ \\ldots$ and there are $4$ or $5$ of them in a month. With $4$ of them $4a + 42 = {S_}$, with $5$ of them $5a + 70 = {S_}$. The first gives $a = {rat(Q(S_-42,4))}$, the second $a = {rat(Q(S_-70,5))}$. It must be a whole number from $1$ to $7$, so $a = {a}$."),
             ("Нэг гараг сард хэдэн удаа тохиож болох вэ? Боломж бүрийг шалгаарай.", "How many times can one weekday come in a month? Test each case."),
             [f"Eq(Sum({a} + 7*i, (i, 0, {k-1})).doit(), {S_})"])


@A.kind("reverse", 2, [(-8, 1, 30), (-9, 2, 24), (-12, 3, 54)])
def _(a, d, S_):
    N = next(i for i in range(1, 99) if sum(ap(a, d, i)) == S_)
    c = -2 * a // d + 1
    assert sum(ap(a, d, c)) == 0 and all(sum(ap(a, d, i)) != S_ for i in range(N + 1, 200))
    t = ap(a, d, N)
    rest = " + ".join(map(str, t[c:]))
    return P(f"${a} + ({a+d}) + ({a+2*d}) + \\ldots$ арифметик цувааг эхнээс нь дараалан нэмэхэд нийлбэр яг ${S_}$ болжээ. Хэдэн гишүүн нэмсэн бэ?",
             f"The terms of the arithmetic series ${a} + ({a+d}) + ({a+2*d}) + \\ldots$ were added in order from the start until the sum was exactly ${S_}$. How many terms were added?",
             n(N), [w(N - c, "part-of-count", "Энэ бол харилцан устсаны дараа үлдсэн гишүүдийн тоо. Устсан гишүүдийг ч бас нэмсэн.", "This counts only the terms left after the others cancelled. The cancelled terms were added too."),
                    w(c, "part-of-count", "Ийм олон гишүүний нийлбэр $0$ байна.", "The sum of this many terms is $0$."), w(t[-1], "term-for-count", "Энэ бол сүүлчийн гишүүний утга, гишүүний тоо биш.", "This is the value of the last term, not the number of terms.")],
             (f"${a}$-аас ${-a}$ хүртэлх гишүүд эсрэг тэмдэгтэй хосоороо устаж, нийлбэр нь $0$ болно. Тэд ${c}$ ширхэг. Цааш нь ${rest} = {S_}$, энэ нь ${N-c}$ гишүүн. Нийт ${c} + {N-c} = {N}$.".replace(f"${a}$-аас", W(a, "abl")),
              f"The terms from ${a}$ to ${-a}$ cancel in opposite pairs and add to $0$. There are ${c}$ of them. After them ${rest} = {S_}$, which is ${N-c}$ terms. In all ${c} + {N-c} = {N}$."),
             ("Сөрөг ба эерэг гишүүд хэзээ бие биеэ бүрэн устгах вэ?", "When have the negative and positive terms cancelled completely?"),
             [f"Eq(Sum({a} + {d}*i, (i, 0, {N-1})).doit(), {S_})"])


@A.kind("reverse", 2, [(20, 12), (15, 9), (24, 17)])
def _(N, m):
    T = N * (N + 1) // 2
    S_ = T - 2 * m
    assert [i for i in range(2, N + 1) if T - 2 * i == S_] == [m]
    return P(f"$1 + 2 + 3 + \\ldots + {N}$ нийлбэрийг бичихдээ нэг нэмэх тэмдгийн оронд хасах тэмдэг тавьжээ. Хариу нь ${S_}$ гарав. Ямар тооны өмнө хасах тэмдэг тавьсан бэ?",
             f"When the sum $1 + 2 + 3 + \\ldots + {N}$ was written down, one plus sign was replaced by a minus sign. The result was ${S_}$. In front of what number does the minus sign stand?",
             n(m), [w(2 * m, "not-halved", "Энэ бол нийлбэр хэдээр багассан нь. Тоог нэмэхээ больсноос гадна бас хассан.", "This is how much the sum fell. The number was not only left out but also subtracted."),
                    w(m - 1, "off-by-one", "Энэ тоо хасах тэмдгийн өмнө байна.", "This number stands before the minus sign, not after it."), w(T, "stopped-early", "Энэ бол зөв бичсэн нийлбэр.", "This is the sum written correctly.")],
             (f"Зөв нийлбэр ${F(N, 2)} \\cdot {N+1} = {T}$. Хасах тэмдэг $m$ тооны өмнө байвал нийлбэр $2m$-ээр багасна: ${T} - 2m = {S_}$, $m = {m}$.",
              f"The correct sum is ${F(N, 2)} \\cdot {N+1} = {T}$. A minus sign in front of the number $m$ makes the sum smaller by $2m$: ${T} - 2m = {S_}$, so $m = {m}$."),
             ("$+5$-ыг $-5$ болгоход нийлбэр хэдээр өөрчлөгдөх вэ?", "By how much does the sum change when $+5$ becomes $-5$?"),
             [f"Eq({N}*({N}+1)/2 - 2*{m}, {S_})"])


@A.kind("modelling", 2, [(18, 4, 5, 60), (22, 4, 6, 80), (27, 6, 5, 90)])
def _(a, d, k, ob):
    s = ap(a, -d, k)
    T = sum(s)
    v = a + Q(d, 2)
    assert s[-1] == d // 2 and v * v / (2 * d) == T and v <= 30 and T < ob  # stops exactly after k seconds
    return P(f"Машины жолооч ${ob}$ м-ийн цаана саад байхыг хараад тоормослов. Машин эхний секундэд ${a}$ м явж, дараагийн секунд бүрд өмнөх секундээс ${d}$ м-ээр бага зам туулан, яг ${k}$ секундын дараа зогсжээ. Саад хүртэл хэдэн метр үлдсэн бэ?",
             f"A driver saw an obstacle ${ob}$ m ahead and braked. The car went ${a}$ m in the first second and in every next second ${d}$ m less than in the second before. After exactly ${k}$ seconds it stood still. How many metres were left to the obstacle?",
             (f"${ob-T}$ м", f"${ob-T}$ m"),
             [w((f"${T}$ м", f"${T}$ m"), "stopped-early", "Энэ бол тоормосны зам.", "This is the braking distance."),
              w((f"${ob-T+s[-1]}$ м", f"${ob-T+s[-1]}$ m"), "off-by-one", "Сүүлчийн секундэд явсан замыг тооцоогүй байна.", "The distance of the last second was left out."),
              w((f"${ob-s[-1]}$ м", f"${ob-s[-1]}$ m"), "term-for-sum", "Зөвхөн сүүлчийн секундийн замыг хасчээ. Бүх секундийн нийлбэр хэрэгтэй.", "Only the distance of the last second was subtracted. The sum over all seconds is needed.")],
             (f"${k}$ дахь секундэд ${a} - {k-1} \\cdot {d} = {s[-1]}$ м явна. Нийт зам ${F(k, 2)}({a} + {s[-1]}) = {T}$ м. Үлдсэн зай ${ob} - {T} = {ob-T}$ м.",
              f"In second number ${k}$ it goes ${a} - {k-1} \\cdot {d} = {s[-1]}$ m. The whole distance is ${F(k, 2)}({a} + {s[-1]}) = {T}$ m. What is left is ${ob} - {T} = {ob-T}$ m."),
             ("Секунд бүрийн зам арифметик прогресс үүсгэнэ. Эхлээд сүүлчийн секундийн замыг олоорой.", "The distances of the seconds form an arithmetic sequence. First find the distance of the last second."),
             [f"Eq({ob} - Sum({a} - {d}*i, (i, 0, {k-1})).doit(), {ob-T})"])


@A.kind("multi-step", 3, [(1, 3, 5), (2, -1, 3), (3, 2, -4)])
def _(A_, B_, C_):
    S = lambda k: A_ * k * k + B_ * k + C_
    a1, g, d = S(1), A_ + B_, 2 * A_
    a2, a3 = S(2) - S(1), S(3) - S(2)
    assert a3 - a2 == d and a2 - g == d and all(S(i + 1) - S(i) - (S(i) - S(i - 1)) == d for i in range(2, 9))
    e = pl(A_ * x**2 + B_ * x + C_).replace("x", "n")
    return P(f"Дарааллын эхний $n$ гишүүний нийлбэр $S_n = {e}$. Энэ дарааллын зөвхөн эхний гишүүнийг өөр тоогоор солиход бүх гишүүн нь арифметик прогресс болно. Эхний гишүүнийг ямар тоогоор солих вэ?",
             f"The sum of the first $n$ terms of a sequence is $S_n = {e}$. If only its first term is replaced by another number, all the terms form an arithmetic sequence. What number should replace the first term?",
             n(g), [w(a1, "stopped-early", "Энэ бол одоогийн эхний гишүүн. Энэ бусадтайгаа таарахгүй байна.", "This is the first term as it is now. It does not fit the others."),
                    w(a2, "other-term", "Энэ бол хоёр дахь гишүүн.", "This is the second term."), w(C_, "other-term", "Энэ бол $S_n$-ийн сул гишүүн.", "This is the constant term of $S_n$."), w(d, "other-term", "Энэ бол ялгавар.", "This is the common difference.")],
             (f"$a_1 = S_1 = {a1}$, $a_2 = S_2 - S_1 = {a2}$, $a_3 = S_3 - S_2 = {a3}$. Хоёр дахиас хойш ялгавар ${d}$. Иймд эхний гишүүн ${a2} - {d} = {g}$ байх ёстой.",
              f"$a_1 = S_1 = {a1}$, $a_2 = S_2 - S_1 = {a2}$, $a_3 = S_3 - S_2 = {a3}$. From the second term on the difference is ${d}$. So the first term should be ${a2} - {d} = {g}$."),
             ("$S_1$, $S_2$, $S_3$-ыг олоод тэдний ялгавраар гишүүдийг бичээрэй.", "Work out $S_1$, $S_2$, $S_3$ and get the terms from their differences."),
             [f"Eq(({4*A_+2*B_+C_}) - ({a1}) - {d}, {g})"])


@A.kind("multi-step", 3, [(4, 6, 3, 7, 10), (30, -4, 5, 9, 12), (1, 6, 3, 11, 20)])
def _(a, d, p, q, N):
    M = lambda k: Q(sum(ap(a, d, k)), k)
    mp, mq = M(p), M(q)
    i, j = (p + 1) // 2, (q + 1) // 2
    an = a + (N - 1) * d
    t = table(("$n$", f"${p}$", f"${q}$"), [("$M_n$", f"${rat(mp)}$", f"${rat(mq)}$")])
    assert mp == a + (i - 1) * d and mq == a + (j - 1) * d
    return P(f"Арифметик прогрессийн эхний $n$ гишүүний дундаж (арифметик дундаж) $M_n$-ийн хоёр утгыг хүснэгтэд өгчээ.{t}$a_{{{N}}}$ гишүүнийг олоорой.",
             f"The table gives two values of $M_n$, the mean of the first $n$ terms of an arithmetic sequence.{t}Find the term $a_{{{N}}}$.",
             n(an), [w(mq + (N - q) * Q(mq - mp, q - p), "mean-for-term", f"Дунджуудыг $a_{{{p}}}$, $a_{{{q}}}$ гишүүд гэж үзжээ.", f"The means were taken for the terms $a_{{{p}}}$ and $a_{{{q}}}$."),
                     w(an + d, "off-by-one", "Нэг алхам илүү нэмжээ.", "One step too many was added."), w(mq + (N - q) * d, "mean-for-term", f"Ялгавар зөв, гэхдээ ${rat(mq)}$ нь $a_{{{q}}}$ биш, дунд талын гишүүн.", f"The difference is right, but ${rat(mq)}$ is not $a_{{{q}}}$. It is the middle term.")],
             (f"Сондгой тооны гишүүний дундаж нь дундах гишүүнтэй тэнцүү: $a_{i} = {rat(mp)}$, $a_{j} = {rat(mq)}$. $d = ({rat(mq)} - {rat(mp)}) : {j-i} = {d}$. $a_{{{N}}} = {rat(mq)} + {N-j} \\cdot {f'({d})' if d < 0 else d} = {an}$.",
              f"The mean of an odd number of terms is the middle term: $a_{i} = {rat(mp)}$ and $a_{j} = {rat(mq)}$. $d = ({rat(mq)} - {rat(mp)}) : {j-i} = {d}$. $a_{{{N}}} = {rat(mq)} + {N-j} \\cdot {f'({d})' if d < 0 else d} = {an}$."),
             (f"Арифметик прогрессийн эхний ${p}$ гишүүний дундаж аль гишүүнтэй нь тэнцүү вэ?", f"Which term is equal to the mean of the first ${p}$ terms of an arithmetic sequence?"),
             [f"Eq({a} + {N-1}*({d}), {an})", f"Eq({a} + Rational({p}-1,2)*({d}), {rat(mp)})", f"Eq({a} + Rational({q}-1,2)*({d}), {rat(mq)})"])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Арифметик цуваа дүрс ба графикт", "Arithmetic series in figures and graphs"),
         ("Дүрсийг хэсгүүдэд хуваахад хэсгүүдийн хэмжээ тогтмол ялгавраар өөрчлөгдөж болно.", "When a figure is cut into pieces, their sizes may change by a constant difference."),
         ("Талбай, цэгийн тоо, нийт дүнг арифметик цуваагаар олох.", "Find areas, numbers of points and totals with an arithmetic series."),
         ("Эхний хоёр, гурван хэсгийг тооцож ялгаврыг нь олоод, дараа нь хэдэн хэсэг байгааг тоолно.", "Work out the first two or three pieces, find the difference, then count the pieces."))


@B.kind("figure", 1, [(2, 1, 20), (1, 2, 30), (3, 0, 12)])
def _(m, b, N):
    f = lambda t: m * t + b
    ans = Q(m * N, 2)
    assert sum(Q(f(i)) for i in range(1, N + 1)) - (Q(m * N * N, 2) + b * N) == ans
    Y = f(4) + 2
    return P(f"Зурагт шулуун ба түүний доорх талбайг бүрхсэн баганууд байна. Багана бүр $1$ нэгж өргөн бөгөөд баруун дээд орой нь шулуун дээр оршино. Зурагт эхний $4$ баганыг харуулав. $x = 0$-ээс эхлэн ийм ${N}$ багана зурвал баганууд шулуунаас дээш нийт хэдэн квадрат нэгж талбай эзлэх вэ?",
             f"The figure shows a line and columns that cover the area under it. Every column is $1$ unit wide, and its upper right corner lies on the line. The figure shows the first $4$ columns. If ${N}$ such columns are drawn, starting from $x = 0$, how many square units of the columns lie above the line in all?",
             n(ans), [w(m * N, "triangle-not-halved", "Шулуунаас дээш гарсан хэсэг бүр тэгш өнцөгт биш, гурвалжин.", "Each piece above the line is a triangle, not a rectangle."),
                      w(Q(m, 2), "one-piece", "Энэ бол нэг баганын илүү гарсан хэсэг.", "That is the piece of one column only."), w(2 * m, "drawn-only", "Энэ бол зурагт байгаа дөрвөн баганын илүү гарсан хэсэг.", "That is for the four columns in the figure only.")],
             (f"Шулуун $1$ нэгж баруун тийш явахад ${m}$ нэгж дээшилнэ. Багана бүрийн шулуунаас дээш гарсан хэсэг нь катетууд нь $1$ ба ${m}$ тэгш өнцөгт гурвалжин, талбай нь ${rat(Q(m,2))}$. ${N}$ ижил гурвалжин нийлээд ${N} \\cdot {rat(Q(m,2))} = {rat(ans)}$.",
              f"The line rises ${m}$ for every unit to the right. The piece of each column above the line is a right triangle with legs $1$ and ${m}$ and area ${rat(Q(m,2))}$. ${N}$ equal triangles make ${N} \\cdot {rat(Q(m,2))} = {rat(ans)}$."),
             ("Нэг баганын шулуунаас дээш гарсан хэсэг ямар дүрс вэ? Дараагийнх нь үүнтэй тэнцүү юү?", "What shape is the part of one column above the line? Is the next one equal to it?"),
             [f"Eq(Sum({m}*i + {b}, (i, 1, {N})).doit() - Rational({m}*{N}**2, 2) - {b}*{N}, {rat(ans)})".replace(rat(ans), str(ans))],
             fig=plane(data=True, xLabel="x", yLabel="y", x=(0, 6), y=(0, Y), **({"yStep": 2} if Y > 11 else {}), **bars(f, 0, 4, 4, (0, 6), (0, Y), at=1)))


@B.kind("figure", 2, [(10, 0), (9, 1), (12, 0)])
def _(N, odd):
    rs = [r for r in range(1, N + 1) if r % 2 == odd]
    T = sum(2 * r - 1 for r in rs)
    k = 5 if odd else 4
    first = [2 * r - 1 for r in rs[:3]]
    last = 2 * rs[-1] - 1
    objs = [circle("O", r, fill=True if r % 2 == odd else "paper") for r in range(k, 0, -1)]
    pi_ = lambda v: f"${v}\\pi$"
    return P(f"Нэг төвтэй тойргуудын хамгийн бага нь $1$ см радиустай, дараагийн тойрог бүрийн радиус $1$ см-ээр их. Дүрсийг зурагт үзүүлснээр нэг алгасан буджээ. Зурагт эхний ${k}$ тойргийг харуулав. Ийм ${N}$ тойрогтой дүрсийн будсан хэсгийн талбай хэдэн см² вэ? Хариуг $\\pi$-ээр илэрхийлээрэй.",
             f"The smallest of some circles with one centre has radius $1$ cm, and the radius of every next circle is $1$ cm greater. Every second part is shaded, as in the figure, which shows the first ${k}$ circles. How many cm² is the shaded area of such a figure with ${N}$ circles? Leave $\\pi$ in the answer.",
             pi_(T), [w(pi_(N * N - T), "other-part", "Энэ бол будаагүй хэсгийн талбай.", "This is the area of the part that is not shaded."), w(pi_(N * N), "whole-for-part", "Энэ бол бүх дүрсийн талбай.", "This is the area of the whole figure."),
                      w(pi_(last), "term-for-sum", "Энэ бол зөвхөн хамгийн гадна талын будсан хэсэг.", "This is only the outermost shaded part.")],
             (f"$r - 1$ ба $r$ радиустай тойргийн хоорондох хэсгийн талбай $\\pi r^2 - \\pi (r - 1)^2 = (2r - 1)\\pi$. Будсан хэсгүүд: ${first[0] if first[0] > 1 else ''}\\pi,\\ {first[1]}\\pi,\\ {first[2]}\\pi,\\ \\ldots,\\ {last}\\pi$. Ялгавар нь $4\\pi$, тоо нь ${len(rs)}$. Нийлбэр ${F(len(rs), 2)}({first[0]} + {last})\\pi = {T}\\pi$.",
              f"The part between the circles with radii $r - 1$ and $r$ has area $\\pi r^2 - \\pi (r - 1)^2 = (2r - 1)\\pi$. The shaded parts are ${first[0] if first[0] > 1 else ''}\\pi,\\ {first[1]}\\pi,\\ {first[2]}\\pi,\\ \\ldots,\\ {last}\\pi$. The difference is $4\\pi$ and there are ${len(rs)}$ of them. The sum is ${F(len(rs), 2)}({first[0]} + {last})\\pi = {T}\\pi$."),
             ("Эхний хоёр, гурван будсан хэсгийн талбайг тус тусад нь олоорой.", "Find the areas of the first two or three shaded parts one by one."),
             [f"Eq(Sum({first[0]} + 4*i, (i, 0, {len(rs)-1})).doit(), {T})"], fig=geo_fig({"O": (0, 0)}, objs, height=190))


@B.kind("figure", 2, [(12, 3, 10), (12, 2, 8), (12, 4, 12)])
def _(_h, sh, k):
    T = lambda i: i * (i + 1) // 2
    assert T(k)**2 - T(k - 1)**2 == k**3
    s = [T(i) for i in range(5)]
    pts, objs = {}, []
    a, b = s[sh - 1], s[sh]
    for i, (u, v) in enumerate([(a, 0), (b, 0), (b, b), (0, b), (0, a), (a, a)]):
        pts[f"h{i}"] = (u, v)
    objs.append(polygon(*[f"h{i}" for i in range(6)], fill=True))
    for i, c in enumerate(s):
        pts |= {f"a{i}": (c, 0), f"b{i}": (c, 10), f"c{i}": (0, c), f"d{i}": (10, c)}
        objs += [seg(f"a{i}", f"b{i}"), seg(f"c{i}", f"d{i}")]
    for i in range(4):
        m = (s[i] + s[i + 1]) / 2
        pts |= {f"p{i}": (m, -.75), f"q{i}": (-.75, m)}
        objs += [note(f"p{i}", i + 1), note(f"q{i}", i + 1)]
    return P(f"Зурагт том квадратын хоёр талыг зүүн доод оройгоос нь эхлэн $1$, $2$, $3$, $4$ см хэсгүүдэд хуваажээ. Тал нь $1 + 2 + \\ldots + n$ ба $1 + 2 + \\ldots + (n - 1)$ см хоёр квадратын хоорондох хэсгийг $n$ дугаартай зурвас гэе. Зурагт L хэлбэртэй ${sh}$ дугаартай зурвасыг буджээ. Ийм маягаар үргэлжлүүлбэл ${k}$ дугаартай зурвасын талбай хэдэн см² вэ?",
             f"In the figure two sides of a big square are divided, from its lower left corner, into parts of $1$, $2$, $3$ and $4$ cm. The part between the squares with sides $1 + 2 + \\ldots + n$ and $1 + 2 + \\ldots + (n - 1)$ cm is called strip number $n$. The L-shaped strip number ${sh}$ is shaded. If this goes on, how many cm² is the area of strip number ${k}$?",
             n(k**3), [w(T(k)**2, "whole-for-part", "Энэ бол гадна талын бүтэн квадратын талбай.", "This is the area of the whole outer square."), w(k * k, "one-cell", f"Энэ бол зөвхөн зурвасын баруун дээд буланд байгаа, ${k}$ см талтай нэг квадрат.", f"This is only the one square with side ${k}$ cm in the upper right corner of the strip."),
                       w(T(k), "length-for-area", "Энэ бол гадна талын квадратын талын урт.", "This is the side of the outer square.")],
             (f"Гадна талын квадратын тал $1 + 2 + \\ldots + {k} = {T(k)}$, дотор талынх ${T(k-1)}$. Талбайн ялгавар ${T(k)}^2 - {T(k-1)}^2 = ({T(k)} - {T(k-1)})({T(k)} + {T(k-1)}) = {k} \\cdot {k*k} = {k**3}$.",
              f"The side of the outer square is $1 + 2 + \\ldots + {k} = {T(k)}$ and that of the inner one ${T(k-1)}$. The difference of the areas is ${T(k)}^2 - {T(k-1)}^2 = ({T(k)} - {T(k-1)})({T(k)} + {T(k-1)}) = {k} \\cdot {k*k} = {k**3}$."),
             ("Зурвасын талбай бол хоёр квадратын талбайн ялгавар. Тал тус бүрийг арифметик цуваагаар олоорой.", "The area of the strip is the difference of the areas of two squares. Find each side with an arithmetic series."),
             [f"Eq(({k}*({k}+1)/2)**2 - ({k}*({k}-1)/2)**2, {k**3})"], fig=geo_fig(pts, objs, height=210))


@B.kind("figure", 2, [(3, 10, 5), (2, 12, 4), (4, 8, 4)])
def _(m, c, st):
    b = m * c
    T = sum(1 for u in range(c + 1) for v in range(b + 1) if v <= b - m * u)
    assert T == sum(m * i + 1 for i in range(c + 1))
    X, Y = (0, c + 2), (0, b + st)
    return P("Зурагт $x$ тэнхлэг, $y$ тэнхлэг ба нэг шулуунаар хүрээлэгдсэн гурвалжныг будаж үзүүлэв. Хоёр координат нь хоёулаа бүхэл тоо байх хэдэн цэг энэ гурвалжинд байх вэ? Талууд дээр орших цэгүүдийг мөн тоолно.",
             "The figure shows a shaded triangle bounded by the $x$-axis, the $y$-axis and a line. How many points of this triangle have two whole-number coordinates? The points on the sides are counted too.",
             n(T), [w(Q(b * c, 2), "area-for-count", "Энэ бол гурвалжны талбай, цэгийн тоо биш.", "This is the area of the triangle, not the number of points."),
                    w(T - c - 1, "axis-left-out", "$x$ тэнхлэг дээрх цэгүүдийг тоолоогүй байна.", "The points on the $x$-axis were not counted."),
                    w((b + 1) * (c + 1), "rectangle-for-triangle", "Энэ бол бүтэн тэгш өнцөгт дэх цэгүүд.", "These are the points of the whole rectangle.")],
             (f"Шулуун $y = {b} - {m}x$. $x = 0$ үед ${b+1}$ цэг, $x = 1$ үед ${b-m+1}$ цэг, ингэж ${m}$-аар цөөрсөөр $x = {c}$ үед $1$ цэг. Энэ бол ${c+1}$ гишүүнтэй арифметик цуваа: ${F(c+1, 2)}({b+1} + 1) = {T}$.".replace(f"${m}$-аар", W(m, "ins")),
              f"The line is $y = {b} - {m}x$. There are ${b+1}$ points for $x = 0$ and ${b-m+1}$ for $x = 1$. The number falls by ${m}$ each time, down to $1$ point for $x = {c}$. This is an arithmetic series with ${c+1}$ terms: ${F(c+1, 2)}({b+1} + 1) = {T}$."),
             ("$x$ бүрийн хувьд босоо баганад хэдэн цэг байгааг тоолоорой. $0$-ийг мартаж болохгүй.", "For each $x$ count the points in the vertical column. Do not forget $0$."),
             [f"Eq(Sum({m}*i + 1, (i, 0, {c})).doit(), {T})"],
             fig=plane(x=X, y=Y, yStep=st, data=True, xLabel="x", yLabel="y", lines=[(-m, b)], regions=[[(0, 0), (c, 0), (0, b)]], points=[(0, b), (c, 0)]))


@B.kind("figure", 3, [((2, 2), (1, 7), 5), ((-1, 13), (2, 1), 4), ((2, 0), (1, 6), 6)])
def _(f, g, k):
    a = lambda i: f[0] * i + f[1]
    b = lambda i: g[0] * i + g[1]
    N = 2 * k - 1
    assert a(k) == b(k) and sum(map(a, range(1, N + 1))) == sum(map(b, range(1, N + 1))) and min(a(N), b(N)) > 0
    assert all(sum(map(a, range(1, i + 1))) != sum(map(b, range(1, i + 1))) for i in range(1, 60) if i != N)
    A3, B3 = [a(i) for i in (1, 2, 3)], [b(i) for i in (1, 2, 3)]
    Y = max(A3 + B3) + 2
    S_ = sum(map(a, range(1, N + 1)))
    lin_ = lambda t: f"{t[1]} - n" if t[0] == -1 else pl(t[0]*x + t[1]).replace("x", "n")
    lab = (("өдөр", "хуудас"), ("day", "pages"))
    return P("Ану, Бат хоёр ном унших болов. Өдөрт уншсан хуудасны тоог зурагт цэгээр тэмдэглэв: будсан цэг нь Ануг, хөндий цэг нь Батыг заана. Хоёулангийнх нь тоо цаашид мөн ийм тогтмол алхмаар өөрчлөгдөнө. Хэдэн өдрийн дараа тэдний эхнээс нь уншсан нийт хуудас тэнцүү болох вэ?",
             "Anu and Bat are reading books. The figure shows the number of pages read on each day: a filled point for Anu, a hollow one for Bat. Both numbers go on changing by the same constant steps. After how many days will the totals they have read from the start be equal?",
             (f"${N}$ өдөр", f"${N}$ days"), [w((f"${k}$ өдөр", f"${k}$ days"), "term-for-sum", f"${k}$ дахь өдөр хоёулаа ижил тооны хуудас уншина. Нийт дүн нь тэр үед тэнцэхгүй.", f"On day ${k}$ both read the same number of pages. The totals are not equal then."),
                                              w((f"${2*k}$ өдөр", f"${2*k}$ days"), "off-by-one", "Тэнцүү уншсан өдөр зөвхөн нэг удаа тоологдоно.", "The day with equal numbers counts only once."),
                                              w((f"${k-1}$ өдөр", f"${k-1}$ days"), "part-of-count", f"Ийм олон өдөр нэг нь нөгөөгөөсөө олон хуудас уншина.", f"For this many days one of them reads more than the other.")],
             (f"$n$ дэх өдөр Ану ${lin_(f)}$, Бат ${lin_(g)}$ хуудас уншина. ${k}$ дахь өдөр тэнцүү. Түүнээс $1$ өдрийн өмнөх ба дараах зөрүү бие биеэ устгана, $2$, $3$, $\\ldots$ өдрийнх ч мөн адил. Иймд өмнөх ${k-1}$, дараах ${k-1}$ өдрийг нийлүүлбэл ${N}$ өдөр. Тэр үед тус бүр ${S_}$ хуудас уншсан байна.",
              f"On day $n$ Anu reads ${lin_(f)}$ and Bat ${lin_(g)}$ pages. On day ${k}$ they are equal. The gaps $1$ day before and $1$ day after cancel each other, and so do those at $2$, $3$, $\\ldots$ days. So ${k-1}$ days before and ${k-1}$ days after make ${N}$ days in all. Each has then read ${S_}$ pages."),
             ("Эхлээд нэг өдөрт ижил тооны хуудас унших өдрийг олоорой. Түүний өмнөх, дараах зөрүүг харьцуулаарай.", "First find the day on which both read the same number. Compare the gaps before it and after it."),
             [f"Eq(Sum(({f[0]})*i + {f[1]}, (i, 1, {N})).doit(), Sum({g[0]}*i + {g[1]}, (i, 1, {N})).doit())"],
             fig=tuple(plane(x=(0, 6), y=(0, Y + Y % 2), yStep=2 if Y > 11 else 1, data=True, points=list(zip((1, 2, 3), A3)), open=list(zip((1, 2, 3), B3)), xLabel=l[0], yLabel=l[1]) for l in lab))


@B.kind("figure", 3, [(14, 18, 5), (9, 14, 6), (20, 23, 8)])
def _(a, b, k):
    d = b - a
    T = sum(ap(a, d, k))
    top = a - Q(d, 2)  # widths when every strip is 1 high
    wd = [float(top + i * d) for i in range(k + 1)]
    H = 0.55 * wd[-1]
    pts, objs = {}, []
    for i, v in enumerate(wd):
        yy, sh = H * (1 - i / k), 0.12 * (wd[-1] - v)
        pts |= {f"l{i}": ((wd[-1] - v) / 2 + sh, yy), f"r{i}": ((wd[-1] + v) / 2 + sh, yy)}
        objs.append(seg(f"l{i}", f"r{i}"))
    objs += [seg("l0", f"l{k}"), seg("r0", f"r{k}")]
    for i, v in enumerate((a, b)):
        pts[f"t{i}"] = (wd[-1] / 2 + 0.12 * (wd[-1] - wd[i]), H * (1 - (i + .5) / k))
        objs.append(note(f"t{i}", v))
    return P(f"Зурагт трапецыг сууриудтай нь параллель хэрчмүүдээр ижил өндөртэй хэд хэдэн зурвас болгон хуваажээ. Дээд талын хоёр зурвасын талбай (см²) бичээстэй байна. Бүх трапецын талбай хэдэн см² вэ?",
             f"In the figure a trapezoid is cut into strips of equal height by segments parallel to its bases. The areas of the top two strips are given in cm². How many cm² is the area of the whole trapezoid?",
             n(T), [w(k * a, "all-equal", "Бүх зурвасыг хамгийн дээдхтэй нь тэнцүү гэж үзжээ. Доошлох тусам зурвас уртсана.", "All strips were taken to be equal to the top one. They get longer towards the bottom."),
                    w(a + (k - 1) * d, "term-for-sum", "Энэ бол зөвхөн хамгийн доод зурвас.", "This is only the lowest strip."), w(Q(k * (a + b), 2), "wrong-last-term", "Хоёр дахь зурвасыг сүүлчийн зурвас гэж үзжээ.", "The second strip was taken for the last one.")],
             (f"Нэг зурвас доошлох бүрд зурвасын дундаж урт ижил хэмжээгээр нэмэгдэнэ, өндөр нь адил. Иймд талбайнууд арифметик прогресс: $d = {b} - {a} = {d}$. ${k}$ зурвасын сүүлчийнх нь ${a} + {k-1} \\cdot {d} = {a+(k-1)*d}$, нийлбэр ${F(k, 2)}({a} + {a+(k-1)*d}) = {T}$.",
              f"With every step down the mean length of the strip grows by the same amount and the height stays the same. So the areas form an arithmetic sequence with $d = {b} - {a} = {d}$. The last of the ${k}$ strips is ${a} + {k-1} \\cdot {d} = {a+(k-1)*d}$, and the sum is ${F(k, 2)}({a} + {a+(k-1)*d}) = {T}$."),
             ("Зурвасуудын урт жигд нэмэгдэнэ. Талбай нь яаж өөрчлөгдөх вэ? Зурвасыг тоолоорой.", "The lengths of the strips grow evenly. How do the areas change? Count the strips."),
             [f"Eq(Sum({a} + {d}*i, (i, 0, {k-1})).doit(), {T})"], fig=geo_fig(pts, objs, height=200))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Геометр цуваа", "Geometric series"),
         ("Нийлбэрийг харьцаагаар нь үржүүлж хасахад дундах гишүүд устаж, $S_n = a_1 \\cdot \\frac{1 - r^n}{1 - r}$ гарна ($r \\ne 1$).", "Multiply the sum by the ratio and subtract: the middle terms cancel and $S_n = a_1 \\cdot \\frac{1 - r^n}{1 - r}$ is left ($r \\ne 1$)."),
         ("Төгсгөлөг геометр цувааны нийлбэрийг бүтцээр нь олж, нөхцөлтэй тулгах.", "Find finite geometric sums from their structure and compare them with a condition."),
         ("$a_1$, $r$, $n$-ийг эхлээд тодорхойлно. $r$ сөрөг эсвэл бутархай бол хаалтад бичнэ.", "First find $a_1$, $r$ and $n$. Write $r$ in brackets when it is negative or a fraction."))


@C.kind("stripped-drill", 1, [(2, 3, 1458), (3, 4, 3072), (2, 5, 6250)])
def _(a, r, l):
    k, t = 1, a
    while t < l:
        t, k = t * r, k + 1
    assert t == l
    S_ = sum(a * r**i for i in range(k))
    ans = r * l - a
    assert r * S_ - S_ == ans
    return P(f"$S = {a} + {a*r} + {a*r*r} + \\ldots + {l}$ геометр цуваа өгчээ. ${r}S - S$ хэдтэй тэнцүү вэ? $S$-ийг олох шаардлагагүй.",
             f"The geometric series $S = {a} + {a*r} + {a*r*r} + \\ldots + {l}$ is given. What is ${r}S - S$? There is no need to find $S$.",
             n(ans), [w(l - a, "not-multiplied", f"Сүүлчийн гишүүнийг ${r}$-аар үржүүлээгүй байна.".replace(f"${r}$-аар", W(r, "ins")), f"The last term was not multiplied by ${r}$."),
                      w(r * l, "lost-term", f"$S$-ийн эхний гишүүн ${a}$ хасагдах ёстой.", f"The first term ${a}$ of $S$ still has to be subtracted."), w(S_, "went-too-far", "Энэ бол $S$ өөрөө.", "This is $S$ itself.")],
             (f"${r}S = {a*r} + {a*r*r} + \\ldots + {l} + {r*l}$. Үүнээс $S$-ийг хасахад дундах гишүүд устаж, ${r*l} - {a} = {ans}$ үлдэнэ.", f"${r}S = {a*r} + {a*r*r} + \\ldots + {l} + {r*l}$. When $S$ is subtracted, the middle terms cancel and ${r*l} - {a} = {ans}$ is left."),
             (f"${r}S$-ийг $S$-ийн доор нэг байраар шилжүүлж бичээрэй.", f"Write ${r}S$ under $S$, moved by one place."), [f"Eq({r-1}*{S_}, {ans})", f"Eq(Sum({a}*{r}**i, (i, 0, {k-1})).doit(), {S_})"])


@C.kind("open", 2, [(5, 1), (8, 2), (7, 1)])
def _(N, g):
    full = sum(x**i for i in range(N + 1))
    D = sum(x**i for i in range(g + 1))
    Qt = sp.cancel(full / D)
    good = pl(Qt, up=True)
    assert sp.expand(D * Qt - full) == 0
    cand = {5: [1 + x + x**2, 1 + x**3, x**2 + x**4], 8: [1 + x + x**2, 1 + x**2 + x**4, 1 + x**3], 7: [1 + x + x**2 + x**3, 1 + x**2 + x**4, 1 + x**3 + x**6]}[N]
    wr = [w(f"${pl(c, up=True)}$", "wrong-group", f"Буцааж үржүүлбэл ${pl(D*c, up=True)}$ гарна.", f"Multiplying back gives ${pl(D*c, up=True)}$.") for c in cand]
    show = f"1 + x + x^2 + \\ldots + x^{N}"
    ds = pl(D, up=True)
    gs = [f"x^{{{(g+1)*i}}}".replace("{", "").replace("}", "") for i in range((N + 1) // (g + 1))]
    grp = f"({ds}) + x^{g+1}({ds}) + \\ldots"
    return P(f"${show} = ({ds}) \\cdot Q$ байх $Q$ олон гишүүнтийг олоорой. Хариуг нийлбэр хэлбэрээр бичээрэй.", f"Find the polynomial $Q$ for which ${show} = ({ds}) \\cdot Q$. Write the answer as a sum.",
             f"${good}$", wr,
             (f"${N+1}$ гишүүнийг ${g+1}$ ширхгээр бүлэглэнэ: ${grp}$. Бүлэг бүрээс ижил хаалтыг ялгавал $Q = {good}$. Энэ нь $x^{g+1}$ харьцаатай геометр цуваа.",
              f"Put the ${N+1}$ terms into groups of ${g+1}$: ${grp}$. Taking the same bracket out of every group gives $Q = {good}$. It is a geometric series with ratio $x^{g+1}$."),
             (f"Гишүүдийг ${g+1}$ ширхгээр бүлэглээрэй. Бүлэг бүрээс юуг ялгаж болох вэ?", f"Put the terms into groups of ${g+1}$. What can be taken out of each group?"),
             [f"Eq(expand(({sp.sstr(D)})*({sp.sstr(Qt)}) - ({sp.sstr(full)})), 0)"])


@C.kind("figure", 2, [(1, 100), (1, 1000), (3, 150)])
def _(a, lim):
    pos = lambda k: sum(a * (-2)**i for i in range(k))
    N = next(k for k in range(1, 50) if abs(pos(k)) > lim)
    tot = next(k for k in range(1, 50) if a * (2**k - 1) > lim)
    mv = next(k for k in range(1, 50) if a * 2**(k - 1) > lim)
    p = [pos(k) for k in range(5)]
    pts, objs = {}, []
    lo, hi = min(p) - a, max(p) + a
    u = 1 / a
    pts |= {"L": (lo * u, 0), "R": (hi * u, 0)}
    objs.append(seg("L", "R"))
    for i in range(lo // a, hi // a + 1):
        pts |= {f"a{i}": (i, -.13), f"b{i}": (i, .13), f"c{i}": (i, -.55)}
        objs += [seg(f"a{i}", f"b{i}"), note(f"c{i}", str(i * a).replace("-", "−"))]
    for i in range(4):
        s, e, yy = p[i] * u, p[i + 1] * u, .6 + .5 * i
        q = 1 if e > s else -1
        pts |= {f"s{i}": (s, yy), f"e{i}": (e, yy), f"g{i}": (e - .25 * q, yy + .14), f"h{i}": (e - .25 * q, yy - .14)}
        objs += [seg(f"s{i}", f"e{i}", color="accent"), seg(f"e{i}", f"g{i}", color="accent"), seg(f"e{i}", f"h{i}", color="accent")]
    more = (f" Эхний алхам ${a}$ нэгж урттай.", f" The first move is ${a}$ units long.") if a > 1 else ("", "")
    return P(f"Чулууг тоон шулууны $0$ цэгээс эхлэн ээлжлэн баруун, зүүн тийш зөөнө. Алхам бүр өмнөхөөсөө $2$ дахин урт.{more[0]} Зурагт эхний $4$ алхмыг доороос нь дээш дарааллаар үзүүлэв. Хамгийн багадаа хэдэн алхмын дараа чулуу $0$ цэгээс ${big(lim)}$ нэгжээс илүү хол байх вэ?",
             f"A stone starts at the point $0$ of a number line and is moved to the right and to the left in turn. Every move is $2$ times as long as the one before.{more[1]} The figure shows the first $4$ moves, in order from the bottom up. After how many moves is the stone for the first time more than ${big(lim)}$ units away from $0$?",
             n(N), [w(tot, "path-for-distance", "Энэ үед туулсан нийт зам давна, харин $0$ хүртэлх зай хараахан давахгүй.", "By then the whole path is longer than this, but the distance from $0$ is not yet."),
                    w(mv, "term-for-sum", "Энэ үед сүүлчийн алхмын урт давна, харин $0$ хүртэлх зай хараахан давахгүй.", "By then the last move is longer than this, but the distance from $0$ is not yet."), w(N + 1, "off-by-one", f"Үүнээс нэг алхмын өмнө зай нь аль хэдийн ${abs(pos(N))}$ болсон.", f"One move earlier the distance was already ${abs(pos(N))}$.")],
             (f"Байрлал нь $r = -2$ геометр цувааны нийлбэр: $S_n = {a if a > 1 else ''}{' \\cdot ' if a > 1 else ''}{F('1 - (-2)^n', 3)}$. $|S_{{{N-1}}}| = {abs(pos(N-1))}$, $|S_{{{N}}}| = {abs(pos(N))}$. Анх удаа ${N}$ алхмын дараа давна.",
              f"The position is the sum of a geometric series with $r = -2$: $S_n = {a if a > 1 else ''}{' \\cdot ' if a > 1 else ''}{F('1 - (-2)^n', 3)}$. $|S_{{{N-1}}}| = {abs(pos(N-1))}$ and $|S_{{{N}}}| = {abs(pos(N))}$. It is passed for the first time after ${N}$ moves."),
             ("Баруун тийш алхмыг эерэг, зүүн тийш алхмыг сөрөг тоогоор бичээрэй. Харьцаа нь хэд вэ?", "Write moves to the right as positive and moves to the left as negative numbers. What is the ratio?"),
             [f"Abs(Sum({a}*(-2)**i, (i, 0, {N-1})).doit()) > {lim}", f"Abs(Sum({a}*(-2)**i, (i, 0, {N-2})).doit()) <= {lim}"], fig=geo_fig(pts, objs, height=170))


def sierp(k, ox):
    """The triangles that are left after k steps, side 4, lower left corner at (ox, 0)."""
    ts = [((ox, 0.0), 4.0)]
    for _ in range(k):
        ts = [t for (px, py), s in ts for t in (((px, py), s / 2), ((px + s / 2, py), s / 2), ((px + s / 4, py + s * sqrt(3) / 4), s / 2))]
    return ts


@C.kind("figure", 2, [((1, 2),), ((2, 3),), ((3, 4),)])
def _(p):
    p = Q(*p)
    out = lambda k: 1 - Q(3, 4)**k
    N = next(k for k in range(1, 30) if out(k) > p)
    pts, objs = {}, []
    for k in range(3):
        for j, ((px, py), s) in enumerate(sierp(k, 5.0 * k)):
            ids = [f"v{k}_{j}_{i}" for i in range(3)]
            pts |= dict(zip(ids, ((px, py), (px + s, py), (px + s / 2, py + s * sqrt(3) / 2))))
            objs.append(polygon(*ids, fill=True))
        pts |= {f"o{k}{i}": q for i, q in enumerate(((5 * k, 0), (5 * k + 4, 0), (5 * k + 2, 2 * sqrt(3))))}
        objs.append(polygon(*[f"o{k}{i}" for i in range(3)]))
    fb = lambda k: (f"${k}$ алхмын дараа хасагдсан хэсэг нь {n(out(k))[:-1]} \\approx {float(out(k)):.2f}$.", f"After ${k}$ steps the part taken away is {n(out(k))[:-1]} \\approx {float(out(k)):.2f}$.")
    return P(f"Адил талт гурвалжны талуудын дундаж цэгүүдийг холбож, дундах гурвалжныг нь хасна. Дараа нь үлдсэн гурвалжин бүрээс мөн адил хасна гэх мэтээр үргэлжилнэ. Зурагт эхлэл ба эхний $2$ алхмыг үзүүлэв. Хамгийн багадаа хэдэн алхмын дараа хасагдсан нийт талбай эхний гурвалжны талбайн ${rat(p)}$ хэсгээс их болох вэ?",
             f"The midpoints of the sides of an equilateral triangle are joined and the middle triangle is taken away. Then the same is done with every triangle that is left, and so on. The figure shows the start and the first $2$ steps. After how many steps is the total area taken away for the first time more than ${rat(p)}$ of the area of the first triangle?",
             n(N), [w(N - 1, "one-too-few", *fb(N - 1)), w(N + 1, "one-too-many", *fb(N)), w(N + 2, "one-too-many", *fb(N)), w(N - 2 or 7, "one-too-few", *fb(max(N - 2, 1)))][:4 if N > 3 else 3],
             (f"Алхам бүрд үлдсэн талбайн ${F(1, 4)}$ хасагдаж, ${F(3, 4)}$ нь үлдэнэ. Хасагдсан хэсэг ${F(1, 4)} + {F(3, 16)} + {F(9, 64)} + \\ldots$, $n$ алхмын дараа $1 - \\left({F(3, 4)}\\right)^n$. $n = {N-1}$ үед ${rat(out(N-1))} \\approx {float(out(N-1)):.2f}$, $n = {N}$ үед ${rat(out(N))} \\approx {float(out(N)):.2f}$. Иймд ${N}$ алхам.",
              f"In every step ${F(1, 4)}$ of the area that is left is taken away and ${F(3, 4)}$ of it stays. The part taken away is ${F(1, 4)} + {F(3, 16)} + {F(9, 64)} + \\ldots$, which is $1 - \\left({F(3, 4)}\\right)^n$ after $n$ steps. For $n = {N-1}$ it is ${rat(out(N-1))} \\approx {float(out(N-1)):.2f}$, for $n = {N}$ it is ${rat(out(N))} \\approx {float(out(N)):.2f}$. So ${N}$ steps."),
             ("Хасагдсанаас илүү үлдсэнийг нь дагах нь хялбар.", "It is easier to follow what is left than what is taken away."),
             [f"1 - Rational(3,4)**{N} > Rational({p.p},{p.q})", f"1 - Rational(3,4)**{N-1} <= Rational({p.p},{p.q})"], fig=geo_fig(pts, objs, height=130))


@C.kind("modelling", 3, [(1, 10, 10, "1.1", "0.0414", 2, "0.3010", "1.0000"), (1, 10, 20, "1.1", "0.0414", 3, "0.4771", "1.3010"), (2, 5, 40, "1.05", "0.0212", 2, "0.3010", "1.3010")])
def _(dep, pct, goal, q, lq, k, lk, lg):
    r = 1 + Q(pct, 100)
    tot = lambda m: sum(dep * r**i for i in range(m))
    N = next(m for m in range(1, 200) if tot(m) > goal)
    u = Q(dep * 100, pct)
    assert goal / u + 1 == k and abs(float(lk) - log2(k) / log2(10)) < 1e-4 and abs(float(lq) - log2(float(r)) / log2(10)) < 1e-4
    ratio = float(lk) / float(lq)
    assert int(ratio) + 1 == N
    bad = int(float(lg) / float(lq)) + 1
    one = f"{dep} \\cdot {q}^n" if dep > 1 else f"{q}^n"
    assert bad == next(m for m in range(1, 200) if dep * r**m > goal)
    d_, g_ = big(dep * 10**6), big(goal * 10**6)
    return P(f"Жилийн эцэс бүрд дансанд ${d_}$ төгрөг хийнэ. Мөн өдөр банк өмнөх жилийн үлдэгдэлд ${pct}\\%$-ийн хүү нэмнэ. Хамгийн багадаа хэдэн удаа мөнгө хийсний дараа дансны үлдэгдэл ${g_}$ төгрөгөөс их болох вэ? $\\lg {k} \\approx {lk}$, $\\lg {q} \\approx {lq}$ гэж аваарай.",
             f"At the end of every year ${d_}$ tugriks are paid into an account. On the same day the bank adds ${pct}\\%$ interest on the balance of the year before. After how many payments is the balance for the first time more than ${g_}$ tugriks? Take $\\lg {k} \\approx {lk}$ and $\\lg {q} \\approx {lq}$.",
             n(N), [w(goal // dep, "interest-ignored", "Хүүг тооцоогүй байна.", "The interest was left out."), w(N - 1, "rounded-down", f"${N-1}$ удаагийн дараа үлдэгдэл хараахан хүрээгүй байна. Дээш нь тоймлоно.", f"After ${N-1}$ payments the balance is not there yet. Round up."),
                    w(bad, "power-for-sum", f"Нийлбэрийг биш, зөвхөн ${one}$ гишүүнийг сая төгрөгөөр илэрхийлсэн зорилготой харьцуулжээ.", f"Only the term ${one}$, not the sum, was compared with the goal in millions.")],
             (f"$n$ удаагийн дараа (сая төгрөгөөр) $S_n = {dep if dep > 1 else ''}{' \\cdot ' if dep > 1 else ''}{F(f'{q}^n - 1', f'{q} - 1')} = {rat(u)}({q}^n - 1)$. ${rat(u)}({q}^n - 1) > {goal}$ бол ${q}^n > {k}$, $n > {F(f'\\lg {k}', f'\\lg {q}')} \\approx {F(lk, lq)} \\approx {ratio:.1f}$. Иймд $n = {N}$.",
              f"After $n$ payments the balance in millions is $S_n = {dep if dep > 1 else ''}{' \\cdot ' if dep > 1 else ''}{F(f'{q}^n - 1', f'{q} - 1')} = {rat(u)}({q}^n - 1)$. From ${rat(u)}({q}^n - 1) > {goal}$ we get ${q}^n > {k}$ and $n > {F(f'\\lg {k}', f'\\lg {q}')} \\approx {F(lk, lq)} \\approx {ratio:.1f}$. So $n = {N}$."),
             ("Сүүлчийн мөнгөнд хүү нэмэгдээгүй, түүний өмнөхөд нэг удаа нэмэгдсэн. Энэ бол геометр цуваа.", "The last payment has no interest yet, the one before it has interest once. This is a geometric series."),
             [f"Rational({u.p},{u.q})*(Rational({r.p},{r.q})**{N} - 1) > {goal}", f"Rational({u.p},{u.q})*(Rational({r.p},{r.q})**{N-1} - 1) <= {goal}"])


@C.kind("find-the-mistake", 3, [(27, 2, 3), (125, 3, 5), (64, 3, 4)])
def _(a, p, q):
    r = Q(p, q)
    T = [a * r**i for i in range(3)]
    S_ = sum(T)
    bad = a * (1 - Q(p**3, q)) / (1 - r)
    f = F(p, q)
    rows = [("$1$", f"$S_3 = {a} \\cdot \\frac{{1 - \\left({f}\\right)^3}}{{1 - {f}}}$"), ("$2$", f"$\\left({f}\\right)^3 = {F(p**3, q)}$"), ("$3$", f"$S_3 = {a} \\cdot \\left(1 - {F(p**3, q)}\\right) : {F(q-p, q)}$"), ("$4$", f"$S_3 = {rat(bad)}$")]
    t = lambda k: table(k, rows)
    return P(f"Сурагч ${a} + {rat(T[1])} + \\ldots$ геометр цувааны эхний $3$ гишүүний нийлбэрийг ингэж олжээ.{t(('Мөр', 'Бодолт'))}Бүх гишүүн эерэг мөртөө нийлбэр нь сөрөг гарчээ. Зөв нийлбэрийг олоорой.",
             f"A pupil found the sum of the first $3$ terms of the geometric series ${a} + {rat(T[1])} + \\ldots$ like this.{t(('Line', 'Working'))}All the terms are positive, but the sum came out negative. Find the correct sum.",
             n(S_), [w(a / (1 - r), "infinite-for-finite", "Энэ бол төгсгөлгүй цувааны нийлбэр.", "This is the sum of the infinite series."), w(T[0] + T[1], "one-term-short", "Энэ бол зөвхөн эхний хоёр гишүүний нийлбэр.", "This is the sum of the first two terms only."),
                     w(-bad, "sign-only", "Зөвхөн тэмдгийг нь сольсон байна. Алдаа зэрэгт дэвшүүлэлтэд бий.", "Only the sign was changed. The mistake is in the power.")],
             (f"$2$ дугаар мөрөнд зөвхөн хүртвэрийг зэрэгт дэвшүүлжээ. Зөв нь $\\left({f}\\right)^3 = {F(p**3, q**3)}$. $S_3 = {a} \\cdot \\left(1 - {F(p**3, q**3)}\\right) : {F(q-p, q)} = {rat(S_)}$. Шалгавал ${a} + {rat(T[1])} + {rat(T[2])} = {rat(S_)}$.",
              f"In line $2$ only the numerator was raised to the power. Correct is $\\left({f}\\right)^3 = {F(p**3, q**3)}$. $S_3 = {a} \\cdot \\left(1 - {F(p**3, q**3)}\\right) : {F(q-p, q)} = {rat(S_)}$. Check: ${a} + {rat(T[1])} + {rat(T[2])} = {rat(S_)}$."),
             ("Бутархайг зэрэгт дэвшүүлэхэд хуваарь нь яах вэ?", "What happens to the denominator when a fraction is raised to a power?"), [f"Eq({a}*(1 - Rational({p},{q})**3)/(1 - Rational({p},{q})), {S_})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Дараалал геометр ба графикт", "Sequences in geometry and graphs"),
         ("Төсөөтэй дүрсүүдийн уртууд геометр прогресс үүсгэнэ. Геометр прогрессийн логарифмууд арифметик прогресс үүсгэнэ.", "Lengths in similar figures form a geometric sequence. The logarithms of a geometric sequence form an arithmetic one."),
         ("Хоёр төрлийн прогрессийг дүрс, график, тэгшитгэлтэй холбох.", "Connect both kinds of sequence with figures, graphs and equations."),
         ("Дараалсан гурван тоонд $a$, $ar$, $ar^2$ гэсэн тэмдэглэгээ хэрэглэвэл хангалттай тэгшитгэл гарна.", "Writing three consecutive terms as $a$, $ar$, $ar^2$ gives enough equations."))


@D.kind("figure", 1, [(20, (3, 1)), (15, (2, 1)), (26, (3, 2))])
def _(c, r):
    r = Q(*r)
    p = c / (1 + r * r)
    h, q = p * r, p * r * r
    assert h * h == p * q and p.q == q.q == 1
    k = 8 / c
    pts = {"A": (0, 0), "B": (8, 0), "D": (float(p) * k, 0), "C": (float(p) * k, float(h) * k)}
    return P(f"Зурагт $ABC$ гурвалжны $C$ өнцөг тэгш, $CD$ нь өндөр. $AD$, $CD$, $DB$ хэрчмүүдийн урт энэ дарааллаараа ${rat(r)}$ харьцаатай геометр прогресс үүсгэнэ. $AB = {c}$ см бол $ABC$ гурвалжны талбай хэдэн см² вэ?",
             f"In the figure angle $C$ of triangle $ABC$ is right and $CD$ is an altitude. The lengths $AD$, $CD$, $DB$, in this order, form a geometric sequence with ratio ${rat(r)}$. $AB = {c}$ cm. How many cm² is the area of triangle $ABC$?",
             n(c * h / 2), [w(c * h, "not-halved", "Гурвалжны талбайд $2$-т хуваана.", "The area of a triangle needs a division by $2$."), w(h, "stopped-early", "Энэ бол $CD$ өндөр.", "This is the altitude $CD$."), w(c * q / 2, "other-length", "$CD$-ийн оронд $DB$-г авчээ.", "$DB$ was used instead of $CD$."), w(c * p / 2, "other-length", "$CD$-ийн оронд $AD$-г авчээ.", "$AD$ was used instead of $CD$.")],
             (f"$AD = a$ гэвэл $CD = {rat(r)}a$, $DB = {rat(r*r)}a$. $a + {rat(r*r)}a = {c}$ тул $a = {rat(p)}$, $CD = {rat(h)}$. Талбай ${F(1, 2)} \\cdot {c} \\cdot {rat(h)} = {rat(c*h/2)}$.",
              f"Let $AD = a$. Then $CD = {rat(r)}a$ and $DB = {rat(r*r)}a$. From $a + {rat(r*r)}a = {c}$ we get $a = {rat(p)}$ and $CD = {rat(h)}$. The area is ${F(1, 2)} \\cdot {c} \\cdot {rat(h)} = {rat(c*h/2)}$."),
             ("$AD$-г $a$ гээд $AB$-г $a$-аар илэрхийлээрэй.", "Call $AD$ $a$ and write $AB$ in terms of $a$."), [f"Eq({rat(p)}*(1 + Rational({r.p},{r.q})**2), {c})", f"Eq({c}*{rat(p)}*Rational({r.p},{r.q})/2, {c*h/2})"],
             fig=geo_fig(pts, [seg("A", "B"), seg("B", "C"), seg("C", "A"), seg("C", "D"), ang("D", "C", "B", right=True), ang("C", "A", "B", right=True)], show="ABCD", height=190))


@D.kind("multi-step", 2, [(10,), (4,), (7,)])
def _(a):
    ok = [m for m in range(a + 1, 10 * a) if a + m > Fr(m * m, a)]
    M = max(ok)
    root = (a + sqrt(5) * a) / 2
    assert M < root < M + 1
    return P(f"Гурвалжны талуудын урт (см) өсөх геометр прогресс үүсгэнэ. Хамгийн бага тал ${a}$ см, дунд тал нь бүхэл тоон урттай. Дунд тал хамгийн ихдээ хэдэн см байж болох вэ?",
             f"The lengths of the sides of a triangle in cm form an increasing geometric sequence. The shortest side is ${a}$ cm and the middle side is a whole number of cm. What is the greatest possible length of the middle side in cm?",
             n(M), [w(M + 1, "inequality-broken", f"Тэгвэл том тал ${rat(Q((M+1)**2, a))}$ см болж, бусад хоёр талын нийлбэр {W(a+M+1, 'abl')} хэтэрнэ.", f"Then the longest side is ${rat(Q((M+1)**2, a))}$ cm, more than the sum ${a+M+1}$ of the other two."),
                    w(Q(M * M, a), "other-length", "Энэ бол хамгийн том тал.", "This is the longest side."), w(2 * a - 1, "wrong-condition", "Дунд талыг хамгийн бага талыг $2$ дахин авснаас бага байх ёстой гэж үзжээ. Харин хамгийн том талыг бусад хоёрын нийлбэртэй харьцуулна.", "The middle side was kept below twice the shortest one. It is the longest side that must be compared."), w(a, "all-equal", "Тэгвэл гурван тал тэнцүү болж, прогресс өсөхгүй.", "Then the three sides are equal and the sequence does not increase.")],
             (f"Дунд тал $x$ бол том тал ${F('x^2', a)}$. Гурвалжин оршихын тулд ${F('x^2', a)} < {a} + x$, өөрөөр хэлбэл $x^2 - {a}x - {a*a} < 0$ байна. $x = {M}$ үед ${M*M} - {a*M} - {a*a} = {M*M-a*M-a*a} < 0$, $x = {M+1}$ үед ${(M+1)**2} - {a*(M+1)} - {a*a} = {(M+1)**2-a*(M+1)-a*a} > 0$. Иймд ${M}$ см.",
              f"If the middle side is $x$, the longest side is ${F('x^2', a)}$. The triangle exists when ${F('x^2', a)} < {a} + x$, that is $x^2 - {a}x - {a*a} < 0$. For $x = {M}$ we get ${M*M} - {a*M} - {a*a} = {M*M-a*M-a*a} < 0$, for $x = {M+1}$ we get ${(M+1)**2} - {a*(M+1)} - {a*a} = {(M+1)**2-a*(M+1)-a*a} > 0$. So ${M}$ cm."),
             ("Том талыг дунд талаар илэрхийлээд гурвалжны тэнцэтгэл биш бичээрэй.", "Write the longest side in terms of the middle one and use the triangle inequality."),
             [f"{M}**2 - {a}*{M} - {a}**2 < 0", f"({M}+1)**2 - {a}*({M}+1) - {a}**2 > 0"])


@D.kind("figure", 2, [(2, 2, -1, 10), (3, 1, 1, 12), (2, -1, 10, 8)])
def _(b, m, c, N):
    e = [m * i + c for i in range(1, N + 1)]
    T = sum(e)
    assert sp.prod([sp.Integer(b)**i for i in e]) == sp.Integer(b)**T
    pw = lambda k: f"${b}^{{{k}}}$"
    ex = f"{c} - n" if m == -1 else pl(m*x + c).replace("x", "n")
    Y = max(e[:4]) + 2
    lab = "log₂ aₙ" if b == 2 else "log₃ aₙ"
    return P(f"Геометр прогрессийн $a_n$ гишүүдийн $\\log_{b} a_n$ утгыг зурагт $(n,\\ \\log_{b} a_n)$ цэгүүдээр үзүүлэв. Энэ прогрессийн эхний ${N}$ гишүүний үржвэрийг ${b}$ суурьтай зэрэг болгож бичээрэй.",
             f"The figure shows the values $\\log_{b} a_n$ for the terms $a_n$ of a geometric sequence as points $(n,\\ \\log_{b} a_n)$. Write the product of the first ${N}$ terms of the sequence as a power of ${b}$.",
             pw(T), [w(pw(e[-1]), "term-for-sum", f"Энэ бол зөвхөн $a_{{{N}}}$.", f"This is only $a_{{{N}}}$."), w(pw(sum(e[:4])), "drawn-only", "Энэ бол зурагт байгаа дөрвөн гишүүний үржвэр.", "This is the product of the four terms in the figure."),
                     w(pw(2 * T), "pairs-not-halved", "Илтгэгчүүдийн нийлбэрийг олохдоо $2$-т хуваагаагүй байна.", "The sum of the exponents was not divided by $2$.")],
             (f"Цэгүүдээс $\\log_{b} a_n = {ex}$, өөрөөр хэлбэл $a_n = {b}^{{{ex.replace(' ', '')}}}$. Үржүүлэхэд илтгэгчүүд нэмэгдэнэ: ${e[0]}$, ${e[1]}$, $\\ldots$, ${e[-1]}$. ${F(N, 2)}({e[0]} + {e[-1]}) = {T}$, үржвэр нь ${b}^{{{T}}}$.",
              f"The points give $\\log_{b} a_n = {ex}$, that is $a_n = {b}^{{{ex.replace(' ', '')}}}$. In a product the exponents are added: ${e[0]}$, ${e[1]}$, $\\ldots$, ${e[-1]}$. ${F(N, 2)}({e[0]} + {e[-1]}) = {T}$, so the product is ${b}^{{{T}}}$."),
             ("Гишүүдийг үржүүлэхэд логарифмууд нь яах вэ?", "What happens to the logarithms when the terms are multiplied?"), [f"Eq(Sum(({m})*i + ({c}), (i, 1, {N})).doit(), {T})"],
             fig=plane(x=(0, 8), y=(0, Y), points=[(i, m * i + c) for i in range(1, 5)], xLabel="n", yLabel=lab))


@D.kind("figure", 3, [(45, 2, 360), (60, 1, 360), (45, 3, 180)])
def _(t, a, full):
    k = full // t
    r = 2 if t == 45 else 4
    assert abs(1 / cos(radians(t))**2 - r) < 1e-9
    T = sum(a * r**i for i in range(k))
    dr = 3
    pts, objs = {"O": (0, 0)}, []
    for i in range(dr + 1):
        pts[f"p{i}"] = rt(i * t, (1 / cos(radians(t)))**i)
    for i in range(dr):
        objs += [seg("O", f"p{i}"), seg(f"p{i}", f"p{i+1}"), ang(f"p{i}", "O", f"p{i+1}", right=True)]
    objs.append(seg("O", f"p{dr}"))
    turn = ("бүтэн эргэлт", "a full turn") if full == 360 else ("хагас эргэлт", "a half turn")
    return P(f"Зурагт тэгш өнцөгт гурвалжнуудыг $O$ оройгоор нь нийлүүлэн залгажээ. Гурвалжин бүрийн $O$ өнцөг ${t}^\\circ$, гипотенуз нь дараагийнхаа катет болно. Хамгийн жижгийнх нь талбай ${a}$ см². $O$ өнцгүүд нийлээд {turn[0]} (${full}^\\circ$) болтол залгавал бүх гурвалжны нийт талбай хэдэн см² вэ?",
             f"In the figure right triangles are joined at their common vertex $O$. The angle at $O$ of every triangle is ${t}^\\circ$, and its hypotenuse is a leg of the next one. The area of the smallest is ${a}$ cm². Triangles are added until the angles at $O$ make {turn[1]} (${full}^\\circ$). How many cm² is the total area of all the triangles?",
             n(T), [w(a * r**(k - 1), "term-for-sum", "Энэ бол зөвхөн хамгийн том гурвалжны талбай.", "This is the area of the largest triangle only."), w(a * k, "all-equal", "Бүх гурвалжны талбайг тэнцүү гэж үзжээ.", "All the triangles were taken to have the same area."),
                    w(T - a * r**(k - 1), "one-term-short", "Нэг гурвалжин дутуу байна.", "One triangle is missing.")],
             (f"Гурвалжнууд төсөөтэй. Гипотенуз нь $O$ дахь катетаасаа ${R(2) if t == 45 else 2}$ дахин урт тул талбай нь ${r}$ дахин ихэснэ. Гурвалжны тоо ${full} : {t} = {k}$. Нийлбэр ${'' if a == 1 else f'{a} \\cdot '}{F(f'{r}^{k} - 1', f'{r} - 1')} = {T}$.",
              f"The triangles are similar. The hypotenuse is ${R(2) if t == 45 else 2}$ times the leg at $O$, so the area becomes ${r}$ times as large each time. There are ${full} : {t} = {k}$ triangles. The sum is ${'' if a == 1 else f'{a} \\cdot '}{F(f'{r}^{k} - 1', f'{r} - 1')} = {T}$."),
             ("Дараагийн гурвалжин өмнөхтэйгөө төсөөтэй. Урт нь хэд дахин, талбай нь хэд дахин ихсэх вэ?", "The next triangle is similar to the one before. How many times as great are its lengths and its area?"),
             [f"Eq(Sum({a}*{r}**i, (i, 0, {k-1})).doit(), {T})", f"Eq({k}*{t}, {full})"], fig=geo_fig(pts, objs, show="O", height=200))


@D.kind("reverse", 3, [(20, 12, (8, 32), (2, 72)), (13, 12, (6, 20), (9, 16)), (25, 15, (10, 40), (9, 25))])
def _(m, g, bad1, bad2):
    s = sp.integer_nthroot(m * m - g * g, 2)
    assert s[1]
    p, q = m - s[0], m + s[0]
    assert p + q == 2 * m and p * q == g * g and sum(bad1) == 2 * m and bad2[0] * bad2[1] == g * g
    t = lambda k: table(((" ", "$a_1$", "$a_2$", "$a_3$")), [((("Арифметик", "Arithmetic")[k]), "$p$", f"${m}$", "$q$"), ((("Геометр", "Geometric")[k]), "$p$", f"${g}$", "$q$")])
    chk = lambda pr: f"${pt(*pr)}$"
    return P(f"Арифметик ба геометр хоёр прогрессийн эхний гишүүд нь тэнцүү, гурав дахь гишүүд нь мөн тэнцүү. Бүх гишүүн эерэг, $p < q$.{t(0)}$(p,\\ q)$ хосыг олоорой.",
             f"An arithmetic and a geometric sequence have equal first terms and also equal third terms. All terms are positive and $p < q$.{t(1)}Find the pair $(p,\\ q)$.",
             chk((p, q)), [w(chk(bad1), "one-condition", f"Нийлбэр нь ${2*m}$, гэхдээ үржвэр нь {W(g*g, 'dat')} тэнцүү биш.", f"The sum is ${2*m}$, but the product is not ${g*g}$."),
                           w(chk(bad2), "one-condition", f"Үржвэр нь ${g*g}$, гэхдээ нийлбэр нь {W(2*m, 'dat')} тэнцүү биш.", f"The product is ${g*g}$, but the sum is not ${2*m}$."),
                           w(chk((g, m)), "given-numbers", "Эдгээр нь өгөгдсөн хоёр дахь гишүүд.", "These are the given second terms.")],
             (f"Арифметик прогрессоос $p + q = 2 \\cdot {m} = {2*m}$, геометр прогрессоос $pq = {g}^2 = {g*g}$. Иймд $p$, $q$ нь $t^2 - {2*m}t + {g*g} = 0$ тэгшитгэлийн шийдүүд: $t = {m} \\pm {s[0]}$. $p = {p}$, $q = {q}$.",
              f"The arithmetic sequence gives $p + q = 2 \\cdot {m} = {2*m}$, the geometric one $pq = {g}^2 = {g*g}$. So $p$ and $q$ are the solutions of $t^2 - {2*m}t + {g*g} = 0$: $t = {m} \\pm {s[0]}$. $p = {p}$ and $q = {q}$."),
             ("$p + q$ ба $pq$-г тус тусад нь олоорой.", "Find $p + q$ and $pq$ separately."), [f"Eq(({p}+{q})/2, {m})", f"Eq(sqrt({p}*{q}), {g})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Төгсгөлгүй геометр цуваа", "Infinite geometric series"),
         ("$|r| < 1$ үед цуваа нийлж, нийлбэр нь $S = \\frac{a_1}{1 - r}$ байна.", "When $|r| < 1$ the series converges and its sum is $S = \\frac{a_1}{1 - r}$."),
         ("Төгсгөлгүй үргэлжлэх процессын нийт дүнг төгсгөлгүй геометр цуваагаар олох.", "Find the total of an endless process with an infinite geometric series."),
         ("Эхний гишүүн ба харьцааг олоод $|r| < 1$ эсэхийг шалгана. Дараа нь томьёог хэрэглэнэ.", "Find the first term and the ratio and test $|r| < 1$. Then use the formula."))


@E.kind("reverse", 1, [(3, (7, 8)), (2, (5, 9)), (3, (26, 27))])
def _(k, p):
    p = Q(*p)
    r = sp.root(1 - p, k)
    assert r.is_Rational
    names = {2: ("хоёр", "two"), 3: ("гурван", "three")}[k]
    fr = lambda v: n(v)
    return P(f"Бүх гишүүн нь эерэг төгсгөлгүй геометр цуваа нийлнэ. Эхний {names[0]} гишүүний нийлбэр нь бүх гишүүний нийлбэрийн ${rat(p)}$ хэсэг болно. Харьцааг олоорой.",
             f"An infinite geometric series with positive terms converges. The sum of its first {names[1]} terms is ${rat(p)}$ of the sum of all its terms. Find the ratio.",
             n(r), [w(1 - p, "root-left-out", f"Энэ бол $r^{k}$. Үүнээс язгуур гаргана.", f"This is $r^{k}$. A root has still to be taken."), w(p / k, "divided", "Гишүүд хоорондоо тэнцүү биш тул хэсгийг гишүүний тоонд хувааж болохгүй.", "The terms are not equal, so the part cannot be divided by their number."),
                    w(p, "part-for-ratio", "Энэ бол эхний гишүүдийн эзлэх хэсэг, харьцаа биш.", "This is the share of the first terms, not the ratio.")],
             (f"$S_{k} = \\frac{{a_1(1 - r^{k})}}{{1 - r}}$, $S = \\frac{{a_1}}{{1 - r}}$ тул $S_{k} : S = 1 - r^{k} = {rat(p)}$. $r^{k} = {rat(1-p)}$, $r > 0$ тул $r = {rat(r)}$.",
              f"$S_{k} = \\frac{{a_1(1 - r^{k})}}{{1 - r}}$ and $S = \\frac{{a_1}}{{1 - r}}$, so $S_{k} : S = 1 - r^{k} = {rat(p)}$. $r^{k} = {rat(1-p)}$, and $r > 0$ gives $r = {rat(r)}$."),
             ("Хоёр нийлбэрийн харьцаанд $a_1$ ба $1 - r$ хураагдана.", "In the quotient of the two sums $a_1$ and $1 - r$ cancel."), [f"Eq(1 - Rational({r.p},{r.q})**{k}, Rational({p.p},{p.q}))"])


CLAIM = [
    (0, "Цувааны нийлбэр эерэг байна.", "The sum of the series is positive.", "$|r| < 1$ тул $1 - r > 0$. $a_1 > 0$ тул $S = \\frac{a_1}{1 - r}$ эерэг.", "$|r| < 1$ gives $1 - r > 0$. With $a_1 > 0$ the sum $S = \\frac{a_1}{1 - r}$ is positive.",
     {1: ("Сөрөг харьцаатай цуваа ч эерэг нийлбэртэй: $8 - 4 + 2 - \\ldots = \\frac{16}{3}$.", "Even a series with a negative ratio has a positive sum: $8 - 4 + 2 - \\ldots = \\frac{16}{3}$."), 2: ("$8 + 4 + 2 + \\ldots = 16$ эерэг.", "$8 + 4 + 2 + \\ldots = 16$ is positive.")}),
    (2, "Цувааны нийлбэр эхний гишүүний хагасаас бага байна.", "The sum of the series is less than half of the first term.", "$-1 < r < 1$ тул $0 < 1 - r < 2$. Иймд $S = \\frac{a_1}{1 - r} > \\frac{a_1}{2}$.", "$-1 < r < 1$ gives $0 < 1 - r < 2$. So $S = \\frac{a_1}{1 - r} > \\frac{a_1}{2}$.",
     {0: ("$8 + 4 + 2 + \\ldots = 16$ нь $4$-өөс их.", "$8 + 4 + 2 + \\ldots = 16$ is greater than $4$."), 1: ("Ийм болохын тулд $1 - r > 2$, өөрөөр хэлбэл $r < -1$ байх ёстой. Тэгвэл цуваа нийлэхгүй.", "That would need $1 - r > 2$, that is $r < -1$. Then the series does not converge.")}),
    (1, "Цувааны нийлбэр эхний гишүүнээсээ их байна.", "The sum of the series is greater than its first term.", "$r > 0$ бол их: $8 + 4 + 2 + \\ldots = 16$. $r < 0$ бол бага: $8 - 4 + 2 - \\ldots = \\frac{16}{3}$.", "For $r > 0$ it is greater: $8 + 4 + 2 + \\ldots = 16$. For $r < 0$ it is less: $8 - 4 + 2 - \\ldots = \\frac{16}{3}$.",
     {0: ("Харьцаа сөрөг байвал яах вэ? $8 - 4 + 2 - \\ldots = \\frac{16}{3}$.", "What if the ratio is negative? $8 - 4 + 2 - \\ldots = \\frac{16}{3}$."), 2: ("$8 + 4 + 2 + \\ldots = 16$ нь $8$-аас их.", "$8 + 4 + 2 + \\ldots = 16$ is greater than $8$.")}),
]
ASN = [AL, SO, NE]


@E.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    r, mn, en, ym, ye, fb = CLAIM[i]
    tests = [sp.Rational(k, 10) for k in range(-9, 10) if k]
    truth = [{0: 1 / (1 - q) > 0, 1: 1 / (1 - q) < Q(1, 2), 2: 1 / (1 - q) > 1}[i] for q in tests]
    assert r == (0 if all(truth) else 2 if not any(truth) else 1)
    return P(f"Төгсгөлгүй геометр цуваа нийлдэг, эхний гишүүн нь эерэг, $r \\ne 0$. «{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? {SAN[0]}",
             f"An infinite geometric series converges, its first term is positive and $r \\ne 0$. “{en}” How often is this true? {SAN[1]}",
             ASN[r], [(ASN[k], "claim", fb[k]) for k in range(3) if k != r] + [(("мэдэх боломжгүй", "cannot be decided"), "claim", ("Нийлбэрийн томьёогоор шийдэж болно.", "The formula for the sum decides it."))], (ym, ye),
             ("$-1 < r < 1$ үед $1 - r$ ямар тоонуудын хооронд байх вэ?", "Between what numbers does $1 - r$ lie when $-1 < r < 1$?"), None)


@E.kind("reverse", 2, [(5, 37, 1000), (4, 11, 100), (7, 27, 1000)])
def _(p, q, B_):
    N = Q(p * (B_ - 1), q)
    assert N.q == 1 and Q(N, B_ - 1) == Q(p, q)
    return P(f"$N$ натурал тооны хувьд ${F(p, q)} = {F('N', B_)} + {F('N', f'{B_}^2')} + {F('N', f'{B_}^3')} + \\ldots$ тэнцэтгэл биелнэ. $N$-ийг олоорой.",
             f"For a natural number $N$ we have ${F(p, q)} = {F('N', B_)} + {F('N', f'{B_}^2')} + {F('N', f'{B_}^3')} + \\ldots$. Find $N$.",
             n(N), [w(p * q, "only-multiplied", f"${p}$ ба {W(q, 'acc')} үржүүлжээ. Цувааны нийлбэрийг ашиглаагүй байна.", f"${p}$ and ${q}$ were multiplied. The sum of the series was not used."),
                    w(p * (B_ - 1), "division-left-out", f"{W(q, 'dat')} хуваагаагүй байна.", f"The division by ${q}$ is missing."), w(Q(B_ - 1, q), "numerator-left-out", f"Энэ нь ${F(1, q)}$ бутархайд тохирно. Хүртвэр {W(p, 'acc')} мартжээ.", f"This fits the fraction ${F(1, q)}$. The numerator ${p}$ was forgotten.")],
             (f"Баруун тал нь $r = {F(1, B_)}$ төгсгөлгүй геометр цуваа. Нийлбэр нь ${F('N', B_)} : {F(B_-1, B_)} = {F('N', B_-1)}$. ${F('N', B_-1)} = {F(p, q)}$ тул $N = {F(f'{p} \\cdot {B_-1}', q)} = {N}$.",
              f"The right side is an infinite geometric series with $r = {F(1, B_)}$. Its sum is ${F('N', B_)} : {F(B_-1, B_)} = {F('N', B_-1)}$. From ${F('N', B_-1)} = {F(p, q)}$ we get $N = {F(f'{p} \\cdot {B_-1}', q)} = {N}$."),
             ("Баруун талын нийлбэрийг $N$-ээр илэрхийлээрэй.", "Write the sum on the right in terms of $N$."), [f"Eq(Rational({N},{B_})/(1 - Rational(1,{B_})), Rational({p},{q}))"])


@E.kind("figure", 2, [("AAB",), ("AAABB",), ("AAAB",)])
def _(s):
    a, b, k = s.count("A"), s.count("B"), len(s) + 1
    ans = Q(a, a + b)
    assert Q(a, k) / (1 - Q(1, k)) == ans
    pts, objs = {}, []
    X, W_, H = 0.0, 12.0, 2.4
    for lev in range(2):
        for i in range(k):
            for j, (u, v) in enumerate(((i, 0), (i + 1, 0), (i + 1, 1), (i, 1))):
                pts[f"r{lev}{i}{j}"] = (X + u * W_ / k, v * H)
            objs.append(polygon(*[f"r{lev}{i}{j}" for j in range(4)]))
            if i < k - 1 and lev == 0:
                pts[f"t{lev}{i}"] = (X + (i + .5) * W_ / k, H / 2)
                objs.append(note(f"t{lev}{i}", s[i]))
        X, W_ = X + W_ * (k - 1) / k, W_ / k
    return P(f"Цаасыг зурагт үзүүлснээр ${k}$ тэнцүү зурвас болгоно. Анужин $A$ гэсэн, Батаа $B$ гэсэн зурвасуудыг авна. Үлдсэн нэг зурвасыг дахин ${k}$ тэнцүү хуваагаад мөн адил хуваарилна гэх мэтээр төгсгөлгүй үргэлжилнэ. Эцэстээ цаасны ямар хэсэг Анужинд очих вэ?",
             f"A sheet of paper is cut into ${k}$ equal strips as in the figure. Anujin takes the strips marked $A$ and Bataa those marked $B$. The one strip that is left is again cut into ${k}$ equal strips and shared in the same way, and so on without end. What fraction of the sheet does Anujin get in the end?",
             n(ans), [w(Q(a, k), "first-step-only", "Энэ бол зөвхөн эхний алхамд авсан хэсэг.", "This is only what she takes in the first step."), w(Q(a, k) + Q(a, k * k), "two-steps-only", "Энэ бол эхний хоёр алхамд авсан хэсэг. Процесс төгсгөлгүй үргэлжилнэ.", "This is what she takes in the first two steps. The process goes on without end."),
                      w(1 - ans, "other-part", "Энэ бол Батаагийн авах хэсэг.", "This is the part that Bataa gets.")],
             (f"Анужин ${F(a, k)} + {F(a, k**2)} + {F(a, k**3)} + \\ldots$ хэсгийг авна. $a_1 = {F(a, k)}$, $r = {F(1, k)}$, $S = {F(a, k)} : {F(k-1, k)} = {rat(ans)}$. Өөрөөр: алхам бүрд Анужин, Батаагийн авах хэсгийн харьцаа ${a} : {b}$, эцэст нь юу ч үлдэхгүй.",
              f"Anujin gets ${F(a, k)} + {F(a, k**2)} + {F(a, k**3)} + \\ldots$ of the sheet. $a_1 = {F(a, k)}$, $r = {F(1, k)}$ and $S = {F(a, k)} : {F(k-1, k)} = {rat(ans)}$. Another way: in every step the parts of Anujin and Bataa are in the ratio ${a} : {b}$, and in the end nothing is left."),
             ("Дараагийн алхамд хуваах хэсэг өмнөхийнхөө ямар хэсэг вэ?", "What part of the piece before is the piece shared in the next step?"),
             [f"Eq(Rational({a},{k})/(1 - Rational(1,{k})), Rational({ans.p},{ans.q}))"], fig=geo_fig(pts, objs, height=90))


@E.kind("figure", 3, [(8, (1, 2)), (9, (1, 3)), (6, (2, 3))])
def _(a, r):
    r = Q(*r)
    f = lambda t: a * float(r)**t
    up = a / (1 - r)
    lo = up * r
    X, Y = (0, 7), (0, a + 1)
    four = sum(a * r**i for i in range(4))
    c = curve(f, X, Y)
    box = lambda i, v: [(i, 0), (i, v), (i + 1, v), (i + 1, 0)]
    ups, los = [box(i, f(i)) for i in range(4)], [box(i, f(i + 1)) for i in range(4)]
    for q in (up, lo, four, four * r):
        assert q > 0
    pr = lambda u, v: f"${pt(u, v)}$"
    return P("Зурагт $y = a \\cdot r^x$ функцийн график, мөн $1$ нэгж өргөн баганууд байна. Өндөр баганууд (зөвхөн хүрээ нь) графикаас дээш гарч, намхан баганууд (будсан) графикаас доош оршино. Баганууд баруун тийш төгсгөлгүй үргэлжилнэ. Бүх өндөр баганын нийт талбай $P$, бүх намхан баганын нийт талбай $Q$ бол $(P,\\ Q)$ хосыг олоорой.",
             "The figure shows the graph of $y = a \\cdot r^x$ and columns $1$ unit wide. The tall columns (outlines only) reach above the graph, the low columns (shaded) stay below it. The columns go on to the right without end. All the tall columns have the total area $P$ and all the low columns the total area $Q$. Find the pair $(P,\\ Q)$.",
             pr(up, lo), [w(pr(four, four * r), "drawn-only", "Энэ бол зурагт байгаа дөрөв дөрвөн баганын талбай.", "This is the area of the four columns of each kind in the figure."),
                          w(pr(up, up), "same-first-term", "Намхан багануудын эхнийх нь өндөр багануудын хоёр дахьтай тэнцүү.", "The first low column is as high as the second tall one."), w(pr(a, a * r), "first-only", "Энэ бол төрөл тус бүрийн зөвхөн эхний баганын талбай.", "This is only the first column of each kind.")],
             (f"Графикаас $y(0) = {a}$, $y(1) = {rat(a*r)}$, иймд $r = {rat(r)}$. Өндөр баганууд ${a} + {rat(a*r)} + {rat(a*r*r)} + \\ldots = {a} : {rat(1-r)} = {rat(up)}$. Намхан баганууд мөн ижил цуваа, зөвхөн эхний ${a}$ байхгүй: ${rat(up)} - {a} = {rat(lo)}$. Графикийн доорх талбай энэ хоёр тооны хооронд байна.",
              f"The graph gives $y(0) = {a}$ and $y(1) = {rat(a*r)}$, so $r = {rat(r)}$. The tall columns make ${a} + {rat(a*r)} + {rat(a*r*r)} + \\ldots = {a} : {rat(1-r)} = {rat(up)}$. The low columns make the same series without the first ${a}$: ${rat(up)} - {a} = {rat(lo)}$. The area under the graph lies between these two numbers."),
             ("$x = 0$, $1$ үеийн өндрийг уншаарай. Багана бүрийн талбай өндөртэйгээ тэнцүү.", "Read the heights at $x = 0$ and $1$. The area of every column is equal to its height."),
             [f"Eq({a}/(1 - Rational({r.p},{r.q})), {up})", f"Eq({a}*Rational({r.p},{r.q})/(1 - Rational({r.p},{r.q})), {lo})"],
             fig=plane(x=X, y=Y, paths=c + ups + los, blue=list(range(len(c), len(c) + 8)), regions=los))


@E.kind("figure", 3, [(4, False), (6, False), (8, True)])
def _(v, sq):
    # v: radius of the outer circle, or the side of the outer square
    if sq:
        c0, c1, p0, p1 = v * v, 0, 0, -Q(v * v, 4)
    else:
        c0, c1, p0, p1 = 0, -2 * v * v, v * v, 0
    num, pip = 2 * (c0 + c1), 2 * (p0 + p1)
    pr = lambda q, s: f"${rat(q)} - {rat(-s)}\\pi$" if s < 0 else f"${rat(s)}\\pi - {rat(-q)}$"
    pts, objs = {"O": (0, 0)}, []
    s = float(v) * (1 / sqrt(2) if sq else 1)  # half diagonal of the current square, or radius
    seq = []
    rad = float(v) / 2 if sq else float(v)
    j = 0
    if sq:
        for i in range(4):
            pts[f"q{i}"] = rt(45 + 90 * i, rad * sqrt(2))
        objs.append(polygon(*[f"q{i}" for i in range(4)], fill=True))
        objs.append(circle("O", rad, fill="paper"))
        turn = 0
        for lev in range(1, 4):
            hd = rad  # the next square is inscribed in this circle
            for i in range(4):
                pts[f"s{lev}{i}"] = rt(turn + 90 * i + (45 if lev % 2 == 0 else 0), hd)
            objs.append(polygon(*[f"s{lev}{i}" for i in range(4)], fill=True))
            rad = hd / sqrt(2)
            objs.append(circle("O", rad, fill="paper"))
    else:
        for lev in range(4):
            objs.append(circle("O", rad, fill=True))
            for i in range(4):
                pts[f"s{lev}{i}"] = rt(90 * i + (45 if lev % 2 else 0), rad)
            objs.append(polygon(*[f"s{lev}{i}" for i in range(4)], fill="paper"))
            rad /= sqrt(2)
    tot = lambda k: sum((c0 + c1 + (p0 + p1) * pi) * 0.5**i for i in range(k))
    assert abs(tot(60) - float(num) - float(pip) * pi) < 1e-9 and tot(1) > 0
    one = (Q(num, 2), Q(pip, 2))
    first = (f"Талбайн хувьд: гадна дугуй ${v*v}\\pi$, түүнд багтсан квадрат ${2*v*v}$.", f"The areas: outer circle ${v*v}\\pi$, square inscribed in it ${2*v*v}$.") if not sq else (f"Талбайн хувьд: гадна квадрат ${v*v}$, түүнд багтсан дугуй ${rat(Q(v*v, 4))}\\pi$.", f"The areas: outer square ${v*v}$, circle inscribed in it ${rat(Q(v*v, 4))}\\pi$.")
    st = (f"${v}$ см радиустай тойрогт квадрат, түүнд тойрог, түүнд дахин квадрат багтаана гэх мэтээр төгсгөлгүй үргэлжилнэ. Будах зарчим нь цаашид мөн адил. Зурагт эхний хэдийг үзүүлэв.", f"A square is inscribed in a circle with radius ${v}$ cm, a circle in this square, a square again in that circle and so on without end. The shading goes on in the same way. The figure shows the first few of them.") if not sq else \
         (f"Тал нь ${v}$ см квадратад тойрог, түүнд квадрат, түүнд дахин тойрог багтаана гэх мэтээр төгсгөлгүй үргэлжилнэ. Будах зарчим нь цаашид мөн адил. Зурагт эхний хэдийг үзүүлэв.", f"A circle is inscribed in a square with side ${v}$ cm, a square in this circle, a circle again in that square and so on without end. The shading goes on in the same way. The figure shows the first few of them.")
    return P(f"{st[0]} Будсан бүх хэсгийн нийт талбай хэдэн см² вэ? Хариуг $\\pi$-ээр илэрхийлээрэй.", f"{st[1]} How many cm² is the total area of all the shaded parts? Leave $\\pi$ in the answer.",
             pr(num, pip), [w(pr(*one), "first-step-only", "Энэ бол зөвхөн хамгийн гадна талын будсан хэсэг.", "This is only the outermost shaded part."),
                            w(pr(one[0] * Q(4, 3), one[1] * Q(4, 3)), "wrong-ratio", "Талбайн харьцааг $\\frac{1}{4}$ гэж авчээ. Хоёр дахь тойргийн радиус эхнийхийн хагас биш.", "The ratio of the areas was taken as $\\frac{1}{4}$. The radius of the second circle is not half of the first one."),
                            w(pr(one[0] * Q(3, 2), one[1] * Q(3, 2)), "two-steps-only", "Энэ бол зөвхөн эхний хоёр будсан хэсэг.", "This is only the first two shaded parts.")],
             (f"{first[0]} Гадна талын будсан хэсэг {pr(*one)}. Дараагийн ижил төрлийн дүрсийн талбай $2$ дахин бага тул $r = {F(1, 2)}$. Нийлбэр нь эхний хэсгээс $1 : {F(1, 2)} = 2$ дахин их: {pr(num, pip)}.",
              f"{first[1]} The outermost shaded part is {pr(*one)}. The next figure of the same kind has half the area, so $r = {F(1, 2)}$. The sum is $1 : {F(1, 2)} = 2$ times the first part: {pr(num, pip)}."),
             ("Гаднаас нь тоолоход хоёр дахь дугуйн талбай эхнийхийн ямар хэсэг вэ?", "What part of the first circle is the area of the second one, counting from outside?"),
             [f"Eq(simplify(2*({one[0]} + ({one[1]})*pi) - ({num} + ({pip})*pi)), 0)"], fig=geo_fig(pts, objs, height=200))


@E.kind("figure", 3, [(6, 8, 10), (5, 12, 13), (8, 15, 17)])
def _(bc, ac, ab):
    r, f1 = Q(bc, ab), Q(bc * ac, ab)
    T = f1 / (1 - r)
    # simulate: C at the right angle, B on the right
    C_, B_, A_ = (0.0, 0.0), (float(bc), 0.0), (0.0, float(ac))
    def foot(p, u, v):
        dx, dy = v[0] - u[0], v[1] - u[1]
        t = ((p[0] - u[0]) * dx + (p[1] - u[1]) * dy) / (dx * dx + dy * dy)
        return (u[0] + t * dx, u[1] + t * dy)
    L, p, ps = 0.0, C_, [C_]
    for i in range(400):
        q = foot(p, A_, B_) if i % 2 == 0 else foot(p, C_, B_)
        L += sqrt((p[0] - q[0])**2 + (p[1] - q[1])**2)
        p = q
        ps.append(q)
    assert abs(L - float(T)) < 1e-9
    k = 5
    pts = {"A": A_, "B": B_, "C": C_, **{f"d{i}": ps[i] for i in range(1, k)}}
    S_ = max(ac, bc)
    pts |= {"la": (-.07 * S_, ac / 2), "lb": (bc / 2, -.08 * S_), "lc": (bc / 2 + .085 * S_ * ac / ab, ac / 2 + .085 * S_ * bc / ab)}
    objs = [seg("A", "B"), seg("B", "C"), seg("C", "A"), note("la", ac), note("lb", bc), note("lc", ab), ang("C", "A", "B", right=True)]
    objs += [seg("C" if i == 0 else f"d{i}", f"d{i+1}", color="accent") for i in range(k - 1)]
    return P(f"Зурагт тэгш өнцөгт $ABC$ гурвалжны $C$ тэгш өнцгийн оройгоос гипотенузад перпендикуляр буулгана. Түүний сууриас $BC$ талд, тэндээс дахин гипотенузад перпендикуляр буулгана гэх мэтээр төгсгөлгүй үргэлжилнэ. $AC = {ac}$, $BC = {bc}$, $AB = {ab}$ бол бүх перпендикулярын уртын нийлбэрийг олоорой.",
             f"In the figure a perpendicular is drawn from the right angle $C$ of the right triangle $ABC$ to the hypotenuse. From its foot a perpendicular is drawn to $BC$, from there again to the hypotenuse, and so on without end. $AC = {ac}$, $BC = {bc}$, $AB = {ab}$. Find the sum of the lengths of all the perpendiculars.",
             n(T), [w(f1, "first-step-only", "Энэ бол зөвхөн эхний перпендикуляр.", "This is only the first perpendicular."), w(f1 / (1 - Q(ac, ab)), "wrong-ratio", f"Харьцааг ${F(ac, ab)}$ гэж авчээ. $B$ өнцгийг агуулсан төсөөтэй гурвалжнуудыг харьцуулаарай.", f"The ratio was taken as ${F(ac, ab)}$. Compare the similar triangles that contain the angle $B$."),
                    w(f1 * (1 + r), "two-steps-only", "Энэ бол эхний хоёр перпендикулярын нийлбэр.", "This is the sum of the first two perpendiculars."), w(T + bc, "extra-term", "$BC$ тал перпендикуляруудад орохгүй.", "The side $BC$ is not one of the perpendiculars.")],
             (f"Эхний перпендикуляр нь гипотенузад буусан өндөр: ${F(f'{ac} \\cdot {bc}', ab)} = {rat(f1)}$. Дараалсан хоёр перпендикуляр төсөөтэй гурвалжнуудын харгалзах талууд тул харьцаа нь $\\cos B = {F(bc, ab)}$. Нийлбэр ${rat(f1)} : \\left(1 - {F(bc, ab)}\\right) = {rat(T)}$.",
              f"The first perpendicular is the altitude to the hypotenuse: ${F(f'{ac} \\cdot {bc}', ab)} = {rat(f1)}$. Two consecutive perpendiculars are matching sides of similar triangles, and their ratio is $\\cos B = {F(bc, ab)}$. The sum is ${rat(f1)} : \\left(1 - {F(bc, ab)}\\right) = {rat(T)}$."),
             ("Эхний өндрийг талбайгаар олоорой. Дараагийн перпендикуляр нь өмнөхөөсөө хэд дахин бага вэ?", "Find the first altitude from the area. By what factor is the next perpendicular shorter?"),
             [f"Eq(Rational({ac*bc},{ab})/(1 - Rational({bc},{ab})), {T})", f"Eq({ac}**2 + {bc}**2, {ab}**2)"], fig=geo_fig(pts, objs, show="ABC", height=200))


@E.kind("reverse", 3, [("sin", 4, 60), ("sin", 2, 45), ("cos", 4, 30)])
def _(f, S_, t):
    # 1 + f^2 + f^4 + ... = 1/(1 - f^2) = 1/g^2 with g the other function
    g = {"sin": "cos", "cos": "sin"}[f]
    val = {"sin": sin, "cos": cos}[f](radians(t))
    assert abs(sum(val**(2 * i) for i in range(400)) - S_) < 1e-9
    sq = Q(1, S_)
    root = {2: F(R(2), 2), 4: F(1, 2)}[S_]
    bad = {"sin": 30, "cos": 60}[f]  # both have f^2 = 1/4, so the sum 4/3
    assert abs({"sin": sin, "cos": cos}[f](radians(bad))**2 - .25) < 1e-9 and bad != t
    return P(f"$0^\\circ < x < 90^\\circ$ бөгөөд $1 + \\{f}^2 x + \\{f}^4 x + \\{f}^6 x + \\ldots = {S_}$. $x$ өнцгийг градусаар олоорой.",
             f"It is known that $0^\\circ < x < 90^\\circ$ and $1 + \\{f}^2 x + \\{f}^4 x + \\{f}^6 x + \\ldots = {S_}$. Find $x$ in degrees.",
             f"${t}^\\circ$", [w(f"${bad}^\\circ$", "wrong-angle", f"${bad}^\\circ$ үед $\\{f}^2 x = {F(1, 4)}$, нийлбэр нь ${F(4, 3)}$ болно.", f"For ${bad}^\\circ$ we get $\\{f}^2 x = {F(1, 4)}$, and the sum is ${F(4, 3)}$."),
                               w(sq, "stopped-early", f"Энэ бол $\\{g}^2 x$, өнцөг биш.", f"This is $\\{g}^2 x$, not the angle."), w(f"${root}$", "stopped-early", f"Энэ бол $\\{g} x$, өнцөг биш.", f"This is $\\{g} x$, not the angle.")],
             (f"Энэ бол $a_1 = 1$, $r = \\{f}^2 x$ геометр цуваа. $0 < r < 1$ тул нийлбэр нь ${F(1, f'1 - \\{f}^2 x')} = {F(1, f'\\{g}^2 x')}$. ${F(1, f'\\{g}^2 x')} = {S_}$ бол $\\{g}^2 x = {rat(sq)}$. $x$ хурц өнцөг тул $\\{g} x = {root}$, $x = {t}^\\circ$.",
              f"This is a geometric series with $a_1 = 1$ and $r = \\{f}^2 x$. Since $0 < r < 1$, its sum is ${F(1, f'1 - \\{f}^2 x')} = {F(1, f'\\{g}^2 x')}$. From ${F(1, f'\\{g}^2 x')} = {S_}$ we get $\\{g}^2 x = {rat(sq)}$. The angle is acute, so $\\{g} x = {root}$ and $x = {t}^\\circ$."),
             ("Цувааны харьцаа юу вэ? Нийлбэрийн хуваарийг $\\sin^2 x + \\cos^2 x = 1$ адилтгалаар хялбарчлаарай.", "What is the ratio of the series? Simplify the denominator of the sum with $\\sin^2 x + \\cos^2 x = 1$."),
             [f"Eq(1/(1 - {f}({t}*pi/180)**2), {S_})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Паскалийн гурвалжин ба тооллого", "Pascal's triangle and counting"),
          ("$\\binom{n}{k}$ нь $n$ зүйлээс $k$-г авах аргын тоо. Сурах бичигт үүнийг $C_n^k$ гэж бас бичдэг.", "$\\binom{n}{k}$ is the number of ways to take $k$ things out of $n$. Some books write it as $C_n^k$."),
          ("Паскалийн гурвалжны тоог зам, бүлэг, урсгалын тооллогоор унших.", "Read the numbers of Pascal's triangle as counts of paths, groups and flows."),
          ("Аль алхмууд эсвэл аль хүмүүс авагдахыг тогтоогоод $\\binom{n}{k} = \\binom{n-1}{k-1} + \\binom{n-1}{k}$ эсвэл тэгш хэмийг ашиглана.", "See which steps or which people are taken, then use $\\binom{n}{k} = \\binom{n-1}{k-1} + \\binom{n-1}{k}$ or symmetry."))


@F_.kind("figure", 1, [(6, 4), (5, 3), (3, 6)])
def _(a, b):
    ans = Q(a, a + b)
    assert Q(comb(a + b - 1, b), comb(a + b, b)) == ans
    return P("Зурагт гудамжны тор байна. $A$-аас $B$ хүртэл зөвхөн баруун эсвэл дээш явж хүрдэг бүх замыг авч үзье. Эдгээр замын ямар хэсэг нь баруун тийш алхмаар эхлэх вэ? Хариуг үл хураагдах бутархайгаар бичээрэй.",
             "The figure shows a grid of streets. Take all the routes from $A$ to $B$ that go only to the right or up. What fraction of these routes begin with a step to the right? Write the answer as a fraction in lowest terms.",
             n(ans), [w(Q(1, 2), "equal-halves", "Баруун ба дээш алхмын тоо ижил биш тул хоёр хэсэг тэнцүү биш.", "There are not as many steps up as to the right, so the two parts are not equal."), w(1 - ans, "other-part", "Энэ бол дээш алхмаар эхэлдэг замын хэсэг.", "This is the part that begins with a step up."),
                      w(Q(a, b), "ratio-for-part", "Энэ бол баруун ба дээш алхмын тооны харьцаа, бүхлийн хэсэг биш.", "This is the ratio of steps to the right to steps up, not a part of the whole."), w(Q(1, a + b), "one-step", "Баруун тийш алхам нэг биш.", "There is more than one step to the right.")],
             (f"Зам бүр ${a}$ баруун, ${b}$ дээш, нийт ${a+b}$ алхамтай. Баруун тийш эхэлсэн зам ${bn(a+b-1, a-1)} = {comb(a+b-1, a-1)}$, бүх зам ${bn(a+b, a)} = {comb(a+b, a)}$. Харьцаа нь ${rat(ans)}$. Бодолгүйгээр ч болно: ${a+b}$ байрын аль нь ч адил тул эхний алхам баруун байх нь замуудын ${F(a, a+b)}$ хэсэгт тохиолдоно.",
              f"Every route has ${a}$ steps to the right and ${b}$ up, ${a+b}$ in all. ${bn(a+b-1, a-1)} = {comb(a+b-1, a-1)}$ routes begin to the right, out of ${bn(a+b, a)} = {comb(a+b, a)}$. The quotient is ${rat(ans)}$. It can be seen without counting: all ${a+b}$ places are alike, so the first step is to the right in ${F(a, a+b)}$ of the routes."),
             ("Нэг зам хэдэн баруун, хэдэн дээш алхамтай вэ? Эхний алхам бусад алхмаас ялгагдах уу?", "How many steps to the right and how many up does a route have? Does the first place differ from the others?"),
             [f"Eq(binomial({a+b-1},{a-1})/binomial({a+b},{a}), Rational({ans.p},{ans.q}))"], fig=streets(a, b, height=165))


@F_.kind("figure", 2, [(64, 4, [(3, 1)]), (96, 5, [(4, 2)]), (80, 4, [(2, 0), (3, 2)])])
def _(V, rows, bad):
    lev, lost = {(0, 0): Q(V)}, Q(0)
    for i in range(rows):
        nx = {}
        for (a, b), v in lev.items():
            if (a, b) in bad:
                lost += v
                continue
            nx[(a + 1, b)] = nx.get((a + 1, b), 0) + v / 2
            nx[(a + 1, b + 1)] = nx.get((a + 1, b + 1), 0) + v / 2
        lev = nx
    left = sum(lev.values())
    assert left + lost == V and left.q == 1
    parts = [Q(V * comb(a, b), 2**a) for a, b in bad]
    assert sum(parts) == lost
    pts, objs = {}, []
    P_ = lambda a, b: (2 * (b - a / 2), -1.25 * a)
    for a in range(rows + 1):
        for b in range(a + 1):
            pts[f"n{a}_{b}"] = P_(a, b)
    for a in range(rows):
        for b in range(a + 1):
            if (a, b) not in bad:
                objs += [seg(f"n{a}_{b}", f"n{a+1}_{b}"), seg(f"n{a}_{b}", f"n{a+1}_{b+1}")]
    for a in range(rows + 1):
        for b in range(a + 1):
            objs.append(circle(f"n{a}_{b}", .34, fill="paper"))
            if (a, b) in bad:
                objs.append(note(f"n{a}_{b}", "×"))
    eq = V * (1 - sum(Q(1, a + 1) for a, b in bad))
    one = V * (1 - sum(Q(1, 2**a) for a, b in bad))
    lm = " + ".join(f"{F(comb(a, b), 2**a)} \\cdot {V}" for a, b in bad)
    return P(f"Зурагт аяганууд харуулав. Хамгийн дээд аяганд ${V}$ мл ус хийнэ. Аяга бүр ирсэн усаа доорх хоёр аяганд яг тэнцүү хувааж юүлнэ. Харин × тэмдэгтэй аягаар ус гоожиж алга болно. Хамгийн доод эгнээнд нийт хэдэн миллилитр ус ирэх вэ?",
             f"The figure shows a set of bowls. ${V}$ mL of water is poured into the top one. Every bowl passes its water on to the two bowls below it in exactly equal halves. But the water that comes to a bowl marked × leaks away. How many millilitres of water reach the bottom row in all?",
             (f"${left}$ мл", f"${left}$ mL"),
             [w((f"${rat(lost)}$ мл", f"${rat(lost)}$ mL"), "other-part", "Энэ бол алдагдсан ус.", "This is the water that is lost."),
              w((f"${rat(eq)}$ мл", f"${rat(eq)}$ mL"), "equal-in-row", "Нэг эгнээний бүх аяганд ижил хэмжээний ус ирнэ гэж үзжээ. Дунд талын аяганд олон зам хүрдэг.", "This takes all the bowls of a row to get the same amount. More paths lead to the bowls in the middle."),
              w((f"${rat(one)}$ мл", f"${rat(one)}$ mL"), "one-path", "Аяга бүрд ус зөвхөн нэг замаар ирдэг гэж үзжээ. Замын тоог Паскалийн гурвалжнаас уншаарай.", "This takes only one path to lead to each bowl. Read the number of paths from Pascal's triangle."),
              w((f"${rat(Q(V, 2))}$ мл", f"${rat(Q(V, 2))}$ mL"), "half", "Яг хагас нь алдагдахгүй. × тэмдэгтэй аяга бүрд ирэх хэсгийг олоорой.", "It is not exactly half that is lost. Find what comes to each bowl marked ×.")],
             (f"Хүрэх зам нь × тэмдэгтэй аягаар дайрахгүй бол $n$ дүгээр эгнээний (дээд эгнээ $0$) $k$ дугаар аяганд усны ${F('\\binom{n}{k}', '2^n')}$ хэсэг ирнэ. Алдагдах ус ${lm} = {rat(lost)}$ мл. Үлдсэн ${V} - {rat(lost)} = {left}$ мл нь доод эгнээнд хүрнэ.",
              f"If no path to it passes a bowl marked ×, bowl number $k$ of row $n$ (the top row is $0$) gets ${F('\\binom{n}{k}', '2^n')}$ of the water. The water lost is ${lm} = {rat(lost)}$ mL. The remaining ${V} - {rat(lost)} = {left}$ mL reach the bottom row."),
             ("× тэмдэгтэй аяга бүрд хүрэх замуудыг тоолоорой. Доод эгнээг бүхэлд нь нэмэх шаардлагагүй.", "Count the paths that lead to each bowl marked ×. There is no need to add up the bottom row."),
             [f"Eq({V} - {' - '.join(f'binomial({a},{b})*Rational({V},{2**a})' for a, b in bad)}, {left})"], fig=geo_fig(pts, objs, height=190))


@F_.kind("figure", 2, [(6, "xy", 8), (7, "xy", 12), (8, "gap", 4)])
def _(N, kind, c):
    ok = (lambda u: u * (N - u) >= c) if kind == "xy" else (lambda u: N - u >= u + c)
    ks = [u for u in range(N + 1) if ok(u)]
    T = sum(comb(N, u) for u in ks)
    cnt = 0
    for m in range(2**N):
        u = bin(m).count("1")
        cnt += ok(u)
    assert cnt == T
    cond = f"xy \\ge {c}" if kind == "xy" else f"y \\ge x + {c}"
    ep = "$, $".join(f"({u},\\ {N-u})" for u in ks)
    M = N + 1
    return P(f"Цэг координатын эхээс гарч, алхам бүрд $1$ нэгж баруун эсвэл $1$ нэгж дээш шилжинэ. ${N}$ алхмын дараа зурагт үзүүлсэн шулуун дээр хүрнэ. Төгсгөлийн цэг нь ${cond}$ нөхцөлийг хангах хэдэн өөр зам байх вэ?",
             f"A point starts at the origin and in every step moves $1$ unit to the right or $1$ unit up. After ${N}$ steps it is on the line shown in the figure. For how many different paths does the end point satisfy ${cond}$?",
             n(T), [w(len(ks), "points-for-paths", "Энэ бол тохирох төгсгөлийн цэгийн тоо. Нэг цэгт олон зам хүрнэ.", "This is the number of suitable end points. Many paths lead to one point."), w(2**N - T, "other-part", "Энэ бол нөхцөлийг хангахгүй замын тоо.", "This is the number of paths that do not satisfy the condition."), w(2**N, "all-paths", "Энэ бол бүх замын тоо.", "This is the number of all paths.")],
             (f"Төгсгөлийн цэгүүд $x + y = {N}$ шулуун дээр байна. Нөхцөлийг хангах цэгүүд: ${ep}$. $(x,\\ y)$ цэгт ${bn(N, 'x')}$ зам хүрнэ. Нийт ${' + '.join(str(comb(N, u)) for u in ks)} = {T}$.",
              f"The end points lie on the line $x + y = {N}$. These points satisfy the condition: ${ep}$. ${bn(N, 'x')}$ paths lead to the point $(x,\\ y)$. In all ${' + '.join(str(comb(N, u)) for u in ks)} = {T}$."),
             ("Эхлээд нөхцөлийг хангах төгсгөлийн цэгүүдийг олоорой. Дараа нь цэг бүрд хүрэх замыг тоолоорой.", "First find the end points that satisfy the condition. Then count the paths to each of them."),
             [f"Eq({' + '.join(f'binomial({N},{u})' for u in ks)}, {T})"], fig=plane(x=(0, M), y=(0, M), paths=[[(0, N), (N, 0)]], points=[(0, 0)]))


@F_.kind("compare", 2, [(9, 0), (8, 0), (7, 1)])
def _(N, odd):
    T = sum(comb(N, k) for k in range(1, N + 1) if k % 2 == odd)
    assert T == 2**(N - 1) - (0 if odd else 1)
    if odd:
        st = (f"Ангийн ${N}$ сурагчаас сондгой тооны гишүүнтэй бүлэг гаргана. Бүлэг $1$ хүнтэй байж бас болно. Хэдэн янзаар гаргаж болох вэ?", f"A group with an odd number of members is formed from ${N}$ pupils. The group may also have $1$ member. In how many ways can this be done?")
        wr = [w(2**N - 1, "all-groups", "Энэ бол дурын тооны гишүүнтэй, хоосон биш бүх бүлгийн тоо.", "This is the number of all groups that are not empty, of any size."), w(T - 1, "minus-one", "Хоосон бүлэг $0$ гишүүнтэй, $0$ нь тэгш. Үүнийг хасах шаардлагагүй.", "The empty group has $0$ members, and $0$ is even. There is no need to subtract it."), w(N, "one-size", "Энэ бол зөвхөн $1$ гишүүнтэй бүлгүүд.", "These are only the groups with $1$ member.")]
    else:
        st = (f"Ангийн ${N}$ сурагчаас тэгш тооны гишүүнтэй бүлэг гаргана. Бүлэг дор хаяж $2$ хүнтэй. Хэдэн янзаар гаргаж болох вэ?", f"A group with an even number of members is formed from ${N}$ pupils. The group has at least $2$ members. In how many ways can this be done?")
        wr = [w(2**N - 1, "all-groups", "Энэ бол дурын тооны гишүүнтэй, хоосон биш бүх бүлгийн тоо.", "This is the number of all groups that are not empty, of any size."), w(T + 1, "empty-counted", "Нэг ч хүнгүй бүлгийг бас тоолжээ.", "The group with nobody in it was counted too."), w(comb(N, 2), "one-size", "Энэ бол зөвхөн $2$ гишүүнтэй бүлгүүд.", "These are only the groups with $2$ members.")]
    tail = ("", "") if odd else (f" Үүнээс хоосон бүлгийг хасвал ${T}$.", f" Without the empty group ${T}$ are left.")
    return P(*st, n(T), wr,
             (f"$(1 - 1)^{N} = {bn(N, 0)} - {bn(N, 1)} + {bn(N, 2)} - \\ldots = 0$ тул тэгш ба сондгой гишүүнтэй бүлгийн тоо тэнцүү. Хоёр нийлээд $2^{N}$, тус бүр $2^{{{N-1}}} = {2**(N-1)}$.{tail[0]}",
              f"$(1 - 1)^{N} = {bn(N, 0)} - {bn(N, 1)} + {bn(N, 2)} - \\ldots = 0$, so there are as many groups with an even as with an odd number of members. Together there are $2^{N}$, so $2^{{{N-1}}} = {2**(N-1)}$ of each.{tail[1]}"),
             ("$(1 - 1)^n$-ийг биномын теоремоор задлаарай. Энэ нь юуг хэлж байна вэ?", "Expand $(1 - 1)^n$ with the binomial theorem. What does it tell you?"), [f"Eq(Sum(binomial({N}, 2*i + {odd}), (i, 0, {N//2})).doit() - {0 if odd else 1}, {T})"])


@F_.kind("multi-step", 2, [(8, 2), (9, 5), (10, -4)])
def _(N, v):
    p = Q(N + v, 2)
    assert p.q == 1
    p, m = int(p), int(N - p)
    ans = comb(N, p)
    assert ans == sum(1 for k in range(2**N) if 2 * bin(k).count("1") - N == v)
    c = abs(v)
    return P(f"${N}$ ширхэг $1$-ийг нэг мөрөнд бичээд, тоо бүрийн өмнө $+$ эсвэл $-$ тэмдэг тавина. Гарсан илэрхийллийн утга ${v}$ байхаар тэмдгүүдийг хэдэн янзаар тавьж болох вэ?",
             f"The number $1$ is written ${N}$ times in a row, and a $+$ or a $-$ sign is put in front of every one. In how many ways can the signs be put so that the value of the expression is ${v}$?",
             n(ans), [w(p, "stopped-early", "Энэ бол $+$ тэмдгийн тоо. Тэдгээрийг аль тоонуудын өмнө тавихыг тоолоогүй байна.", "This is the number of $+$ signs. The places where they stand were not counted."),
                      w(comb(N, c), "value-for-count", f"${c}$ ширхэг ижил тэмдэг авчээ. ${c}$ бол тэмдгийн тоо биш, утгаас гарсан тоо.", f"This takes ${c}$ equal signs. The ${c}$ comes from the value and is not a number of signs."),
                      w(2**N, "condition-ignored", f"Энэ бол тэмдэг тавих бүх аргын тоо. Утга нь ${v}$ байх нөхцөлийг тооцоогүй байна.", f"This is the number of all ways to put the signs. The condition that the value is ${v}$ was not used.")],
             (f"$+$ тэмдэг $p$, $-$ тэмдэг $m$ ширхэг гэвэл $p + m = {N}$, $p - m = {v}$. Эндээс $p = {p}$, $m = {m}$. ${N}$ байрнаас $+$ тэмдгийн ${p}$ байрыг ${bn(N, p)} = {ans}$ янзаар авна.",
              f"Let there be $p$ plus signs and $m$ minus signs. Then $p + m = {N}$ and $p - m = {v}$, so $p = {p}$ and $m = {m}$. The ${p}$ places of the plus signs can be taken out of ${N}$ places in ${bn(N, p)} = {ans}$ ways."),
             ("Эхлээд хэдэн $+$, хэдэн $-$ тэмдэг хэрэгтэйг олоорой.", "First find how many $+$ and how many $-$ signs are needed."), [f"Eq(binomial({N},{p}), {ans})", f"Eq({p} - {m}, {v})", f"Eq({p} + {m}, {N})"])


@F_.kind("figure", 3, [(144, 12), (100, 10), (225, 15)])
def _(S_, N):
    assert [k for k in range(2, 60) if comb(k, 2) + comb(k + 1, 2) == S_] == [N]
    return P(f"Паскалийн гурвалжны мөр ба байрыг $0$-ээс эхлэн тоолно. $n$ ба $n + 1$ дүгээр мөрийн $2$ дугаар байрт байгаа хоёр тооны нийлбэр ${S_}$. $n$-ийг олоорой. Зурагт гурвалжны дээд хэсгийг харуулав.",
             f"The rows and the places of Pascal's triangle are counted from $0$. The two numbers at place $2$ of the rows $n$ and $n + 1$ add up to ${S_}$. Find $n$. The figure shows the top of the triangle.",
             n(N), [w(N + 1, "other-row", "Энэ бол хоёр мөрийн доод нь.", "This is the lower of the two rows."), w(comb(N + 1, 2), "number-for-row", "Энэ бол хоёр тооны их нь, мөрийн дугаар биш.", "This is the greater of the two numbers, not the number of a row."), w(comb(N, 2), "number-for-row", "Энэ бол хоёр тооны бага нь, мөрийн дугаар биш.", "This is the smaller of the two numbers, not the number of a row.")],
             (f"${bn('n', 2)} + {bn('n + 1', 2)} = {F('n(n - 1)', 2)} + {F('n(n + 1)', 2)} = {F('2n^2', 2)} = n^2$. $n^2 = {S_}$, $n > 0$ тул $n = {N}$.", f"${bn('n', 2)} + {bn('n + 1', 2)} = {F('n(n - 1)', 2)} + {F('n(n + 1)', 2)} = {F('2n^2', 2)} = n^2$. $n^2 = {S_}$ and $n > 0$ give $n = {N}$."),
             ("Зургаас $1 + 3$, $3 + 6$, $6 + 10$ нийлбэрүүдийг олоорой. Юу ажиглагдаж байна вэ?", "Find the sums $1 + 3$, $3 + 6$, $6 + 10$ in the figure. What do you notice?"), [f"Eq(binomial({N},2) + binomial({N+1},2), {S_})"], fig=pascal(5))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Биномын задаргаа", "Binomial expansions"),
         ("$(a + b)^n$ задаргааны гишүүн бүр $\\binom{n}{k} a^{n-k} b^k$ хэлбэртэй.", "Every term in the expansion of $(a + b)^n$ has the form $\\binom{n}{k} a^{n-k} b^k$."),
         ("Биномын теоремыг график, тоо, эзлэхүүн, тооллогод хэрэглэх.", "Use the binomial theorem with graphs, numbers, volumes and counting."),
         ("$a$ ба $b$ хэсгийг тэмдэг, коэффициенттэй нь хаалтад бичээд $k$-г зэргээр нь олно.", "Write the parts $a$ and $b$ in brackets with their signs and coefficients, and find $k$ from the power."))


@G.kind("figure", 1, [(4, -2, 2), (4, 3, 3), (5, 1, 2)])
def _(N, z, k):
    c = sp.Poly((x - z)**N, x).coeff_monomial(x**k)
    j = N - k
    X = (z - 4, z + 4) if abs(z) > 2 else (-5, 5)
    f = lambda t: (t - z)**N
    Y = (-2, 6) if N % 2 == 0 else (-4, 4)
    return P(f"Зурагт $y = (x + a)^{N}$ функцийн графикийг харуулав. Хаалтыг нээж стандарт хэлбэрт бичихэд $x^{k}$ агуулсан гишүүний коэффициент хэд байх вэ?",
             f"The figure shows the graph of $y = (x + a)^{N}$. What is the coefficient of $x^{k}$ when the bracket is expanded into standard form?",
             n(c), [w((-z)**j, "binomial-left-out", f"${bn(N, j)} = {comb(N, j)}$ үржигчийг орхижээ.", f"The factor ${bn(N, j)} = {comb(N, j)}$ was left out."), w(comb(N, k), "power-left-out", f"$a$-ийн зэргийг орхижээ.", "The power of $a$ was left out."),
                    w(-c, "sign", "Графикаас $a$-ийн тэмдгийг, дараа нь зэргийг нь шалгаарай.", "Check the sign of $a$ from the graph and then its power."), w(comb(N, k) * (-z) * j, "power-as-product", f"$a^{j}$ зэргийг $a \\cdot {j}$ гэж бодожээ.", f"$a^{j}$ was worked out as $a \\cdot {j}$."), w(1, "leading", "Энэ бол тэргүүлэх коэффициент.", "This is the leading coefficient.")],
             (f"График $x$ тэнхлэгтэй $x = {z}$ цэгт уулзана, иймд $a = {-z}$. $x^{k}$ агуулсан гишүүн ${bn(N, j)} x^{k} \\cdot {f'({-z})' if z > 0 else -z}^{j}$, коэффициент нь ${comb(N, j)} \\cdot {f'({(-z)**j})' if (-z)**j < 0 else (-z)**j} = {c}$.",
              f"The graph meets the $x$-axis at $x = {z}$, so $a = {-z}$. The term with $x^{k}$ is ${bn(N, j)} x^{k} \\cdot {f'({-z})' if z > 0 else -z}^{j}$, and its coefficient is ${comb(N, j)} \\cdot {f'({(-z)**j})' if (-z)**j < 0 else (-z)**j} = {c}$."),
             ("График $x$ тэнхлэгт хаана хүрч байна вэ? Тэнд $x + a = 0$.", "Where does the graph reach the $x$-axis? There $x + a = 0$."), [f"Eq(Poly((x - ({z}))**{N}, x).coeff_monomial(x**{k}), {c})"],
             fig=plane(x=X, y=Y, paths=curve(f, X, Y, 200)))


NUM = [
    (101, 4, 100, 1, [(100**4 + 1, "middle-left-out", "Дунд гишүүдийг орхижээ: $(a + b)^4$ нь $a^4 + b^4$ биш.", "The middle terms were left out: $(a + b)^4$ is not $a^4 + b^4$."), (14641, "place-value", "Энэ бол $11^4$. Энд гишүүд $100$-ын зэргүүдээр ялгаатай.", "This is $11^4$. Here the terms differ by powers of $100$."), (104 * 10**6, "two-terms", "Зөвхөн эхний хоёр гишүүнийг нэмжээ.", "Only the first two terms were added.")]),
    (1002, 3, 1000, 2, [(10**9 + 8, "middle-left-out", "Дунд гишүүдийг орхижээ: $(a + b)^3$ нь $a^3 + b^3$ биш.", "The middle terms were left out: $(a + b)^3$ is not $a^3 + b^3$."), (1006 * 10**6, "two-terms", "Зөвхөн эхний хоёр гишүүнийг нэмжээ.", "Only the first two terms were added."), (1003003001, "power-left-out", "$2$-ын зэргүүдийг орхижээ. Энэ бол $1001^3$.", "The powers of $2$ were left out. This is $1001^3$.")]),
    (99, 4, 100, -1, [(100**4 - 1, "middle-left-out", "Дунд гишүүдийг орхижээ.", "The middle terms were left out."), (96 * 10**6, "two-terms", "Зөвхөн эхний хоёр гишүүнийг авчээ.", "Only the first two terms were taken."), (100**4 - 4 * 100**3 + 6 * 100**2 - 400 - 1, "sign", "$(-1)^4$ нь $-1$ биш.", "$(-1)^4$ is not $-1$.")]),
]


@G.kind("direct", 1, [(0,), (1,), (2,)])
def _(i):
    v, N, a, b, wr = NUM[i]
    T = v**N
    cs = [comb(N, k) * a**(N - k) * b**k for k in range(N + 1)]
    assert sum(cs) == T
    s = f"{big(cs[0])}"
    s2 = "$ $".join(f"{'-' if c < 0 else '+'} {big(abs(c))}" for c in cs[1:])
    base = f"({a} {'-' if b < 0 else '+'} {abs(b)})^{N}"
    return P(f"${v}^{N}$ зэргийн яг утгыг тооны машингүйгээр, биномын теорем ашиглан олоорой.", f"Find the exact value of ${v}^{N}$ without a calculator, using the binomial theorem.",
             n(T), [w(*q) for q in wr], (f"${v}^{N} = {base}$. Гишүүд нь ${s}$ ${s2}$. Нийлбэр ${big(T)}$.", f"${v}^{N} = {base}$. The terms are ${s}$ ${s2}$. The sum is ${big(T)}$."),
             (f"{W(v, 'acc')} дугуй тоо ба жижиг тооны нийлбэр эсвэл ялгавар болгож бичээрэй.", f"Write ${v}$ as a sum or difference of a round number and a small one."), [f"Eq({v}**{N}, {T})"])


@G.kind("multi-step", 2, [(3, 1, 8), (2, 1, 9), (2, 3, 6)])
def _(p, q, N):
    e = [p * (N - k) - q * k for k in range(N + 1)]
    T = sum(e)
    b = f"\\left(x^{p} + {F(1, 'x' if q == 1 else f'x^{q}')}\\right)^{N}"
    return P(f"${b}$ задаргааны бүх ${N+1}$ гишүүнийг хооронд нь үржүүлжээ. Үржвэрт $x$ хэд дүгээр зэрэгтэй орох вэ?", f"All ${N+1}$ terms of the expansion of ${b}$ are multiplied together. To what power does $x$ appear in the product?",
             n(T), [w(Q(N * (e[0] + e[-1]), 2), "count-of-terms", f"Гишүүний тоо ${N}$ биш, ${N+1}$.", f"There are ${N+1}$ terms, not ${N}$."), w(e[0], "first-only", "Энэ бол зөвхөн эхний гишүүний зэрэг.", "This is the power in the first term only."), w((N + 1) * (e[0] + e[-1]), "pairs-not-halved", "Нийлбэрийг $2$-т хуваагаагүй байна.", "The sum was not divided by $2$."), w(e[0] + e[-1], "one-pair", "Энэ бол эхний ба сүүлчийн гишүүний зэргийн нийлбэр.", "This is the sum of the powers in the first and last terms only.")],
             (f"$x$-ийн зэргүүд ${e[0]},\\ {e[1]},\\ {e[2]},\\ \\ldots,\\ {e[-1]}$ нь ялгавар ${e[1]-e[0]}$ арифметик прогресс. Үржүүлэхэд зэргүүд нэмэгдэнэ: ${F(N+1, 2)}({e[0]} + ({e[-1]})) = {T}$.",
              f"The powers of $x$ are ${e[0]},\\ {e[1]},\\ {e[2]},\\ \\ldots,\\ {e[-1]}$, an arithmetic sequence with difference ${e[1]-e[0]}$. In a product the powers are added: ${F(N+1, 2)}({e[0]} + ({e[-1]})) = {T}$."),
             ("Эхний хоёр гишүүн дэх $x$-ийн зэргийг бичээрэй. Дараагийнх нь хэдээр өөрчлөгдөх вэ?", "Write the power of $x$ in the first two terms. By how much does it change each time?"), [f"Eq(Sum({p}*({N}-i) - {q}*i, (i, 0, {N})).doit(), {T})"])


@G.kind("reverse", 3, [(5, 3, -1), (3, 6, -2), (5, -3, 2)])
def _(N, a, b):
    S1, S0 = (a + b)**N, b**N
    k = N - 1
    c = N * a**k * b
    sols = [(u, v) for u in range(-20, 21) for v in range(-20, 21) if u and (u + v)**N == S1 and v**N == S0]
    assert sols == [(a, b)]
    s = a + b
    return P(f"$(ax + b)^{N}$ илэрхийллийг задлахад бүх коэффициент ба сул гишүүний нийлбэр ${S1}$, сул гишүүн нь ${S0}$ гарчээ. $a$, $b$ нь бодит тоо. Энэ задаргаанд $x$-ийн ${k}$ дүгээр зэрэгтэй гишүүний коэффициентийг олоорой.",
             f"When $(ax + b)^{N}$ is expanded, all the coefficients and the constant term add up to ${S1}$, and the constant term is ${S0}$. The numbers $a$ and $b$ are real. Find the coefficient of the term with $x$ to the power ${k}$.",
             n(c), [w(a**k * b, "binomial-left-out", f"${bn(N, 1)} = {N}$ үржигчийг орхижээ.", f"The factor ${bn(N, 1)} = {N}$ was left out."), w(-c, "sign", "$b$-ийн тэмдгийг шалгаарай.", "Check the sign of $b$."), w(N * s**k * b, "sum-for-a", f"$a$-ийн оронд $a + b = {s}$ утгыг хэрэглэжээ.", f"The value $a + b = {s}$ was used in place of $a$."), w(N * a * b, "power-left-out", f"$a$-г ${k}$ зэрэгт дэвшүүлээгүй байна.", f"$a$ was not raised to the power ${k}$.")],
             (f"$x = 0$ үед $b^{N} = {S0}$, $b = {b}$. $x = 1$ үед $(a + b)^{N} = {S1}$, $a + b = {s}$, $a = {a}$. Олох гишүүн ${bn(N, 1)}({a}x)^{k} \\cdot {f'({b})' if b < 0 else b}$, коэффициент нь ${N} \\cdot {a**k} \\cdot {f'({b})' if b < 0 else b} = {c}$.",
              f"For $x = 0$ we get $b^{N} = {S0}$ and $b = {b}$. For $x = 1$ we get $(a + b)^{N} = {S1}$, so $a + b = {s}$ and $a = {a}$. The term is ${bn(N, 1)}({a}x)^{k} \\cdot {f'({b})' if b < 0 else b}$, and its coefficient is ${N} \\cdot {a**k} \\cdot {f'({b})' if b < 0 else b} = {c}$."),
             ("Задаргаанд $x = 0$ ба $x = 1$ гэж орлуулбал юу гарах вэ?", "What do you get from the expansion for $x = 0$ and for $x = 1$?"), [f"Eq(Poly((({a})*x + ({b}))**{N}, x).coeff_monomial(x**{k}), {c})", f"Eq((({a}) + ({b}))**{N}, {S1})"])


@G.kind("modelling", 2, [(2,), (1,), (3,)])
def _(p):
    q = Q(100 + p, 100)
    ans = (q**3 - 1) * 100
    f = lambda v: f"${pc(v)}\\%$"
    assert abs(float(ans) - (3 * p + 3 * p * p / 100 + p**3 / 10000)) < 1e-9
    d = "0.0" + str(p)
    return P(f"Машин куб хэлбэртэй эд анги хийхдээ ирмэг бүрийг нь төлөвлөснөөс яг ${p}\\%$ урт болгожээ. Кубын эзлэхүүн төлөвлөснөөс хэдэн хувиар их болсон бэ? Бутархайг тоймлохгүйгээр яг бичээрэй.",
             f"A machine made a part in the shape of a cube with every edge exactly ${p}\\%$ longer than planned. By how many percent is the volume of the cube greater than planned? Give the exact decimal without rounding.",
             f(ans), [w(f(3 * p), "linear-only", "Зөвхөн эхний зэргийн гишүүнийг авчээ. Үлдсэн хоёр гишүүн бага ч гэсэн тэг биш.", "Only the term of first degree was taken. The other two terms are small but not zero."), w(f((q**2 - 1) * 100), "square-for-cube", "Энэ бол нүүрний талбайн өсөлт.", "This is the increase of the area of a face."),
                      w(f(3 * p + 3 * Q(p * p, 100)), "last-left-out", f"${d}^3$ гишүүнийг орхижээ.", f"The term ${d}^3$ was left out."), w(f(p), "length-for-volume", "Энэ бол ирмэгийн өсөлт.", "This is the increase of the edge.")],
             (f"Эзлэхүүн $(1 + {d})^3$ дахин болно. $(1 + {d})^3 = 1 + 3 \\cdot {d} + 3 \\cdot {d}^2 + {d}^3$. Нэмэлт нь ${pc(Q(3*p,100))} + {pc(Q(3*p*p,10**4))} + {pc(Q(p**3,10**6)) if p > 0 else ''} = {pc(ans/100)}$, өөрөөр хэлбэл {f(ans)}.".replace("1e-06", "0.000001").replace("8e-06", "0.000008").replace("2.7e-05", "0.000027"),
              f"The volume becomes $(1 + {d})^3$ times as large. $(1 + {d})^3 = 1 + 3 \\cdot {d} + 3 \\cdot {d}^2 + {d}^3$. The extra part is ${pc(Q(3*p,100))} + {pc(Q(3*p*p,10**4))} + {pc(Q(p**3,10**6))} = {pc(ans/100)}$, that is {f(ans)}.".replace("1e-06", "0.000001").replace("8e-06", "0.000008").replace("2.7e-05", "0.000027")),
             (f"Ирмэг нь ${pc(q)}$ дахин болсон. Кубын эзлэхүүн яаж өөрчлөгдөх вэ?", f"The edge became ${pc(q)}$ times as long. How does the volume change?"), [f"Eq((Rational({100+p},100)**3 - 1)*100, Rational({ans.p},{ans.q}))"])


@G.kind("compare", 3, [(6, 5, 3), (5, 4, 3), (6, 4, 4)])
def _(a, b, k):
    T = comb(a + b, k)
    ks = [i for i in range(k + 1) if i <= a and k - i <= b]
    assert T == sum(comb(a, i) * comb(b, k - i) for i in ks) == sum(1 for c in combinations(range(a + b), k))
    parts = [f"{bn(a, i)} {bn(b, k-i)}" for i in ks]
    s = f"${parts[0]}$" + "".join(f" $+ {q}$" for q in parts[1:])
    ends = comb(a, 0) * comb(b, k) + comb(a, k)
    return P(f"${a}$ хүү, ${b}$ охин байна. {s} нийлбэр эдний дундаас ${k}$ хүнтэй баг гаргах аргыг хүүгийн тоогоор нь бүлэглэн тоолж байна. Энэ нийлбэрийн утгыг нэг хэсэглэлээр олоорой. Хариуг тоогоор бичээрэй.",
             f"There are ${a}$ boys and ${b}$ girls. The sum {s} counts the ways to form a team of ${k}$ of them, grouped by the number of boys. Use a single combination to find the value of this sum. Write the answer as a number.",
             n(T), [w(comb(a, k) * comb(b, k), "product", f"${bn(a, k)}$ ба ${bn(b, k)}$ хоёрыг үржүүлжээ. Энэ нь ${k}$ хүү, ${k}$ охинтой баг болно.", f"${bn(a, k)}$ and ${bn(b, k)}$ were multiplied. That is a team of ${k}$ boys and ${k}$ girls."), w(comb(a, k) + comb(b, k), "ends-only", "Энэ бол зөвхөн бүгд хүү эсвэл бүгд охин багууд.", "These are only the teams with all boys or all girls."),
                    w(T - ends, "ends-left-out", "Бүгд хүү ба бүгд охин багуудыг орхижээ.", "The teams with all boys and those with all girls were left out.")],
             (f"Багт $0$, $1$, $\\ldots$, ${k}$ хүү орж болох бөгөөд нийлбэр эдгээр бүх тохиолдлыг агуулна. Иймд энэ нь ${a+b}$ хүнээс ${k}$ хүн авах бүх арга: ${bn(a+b, k)} = {T}$. Мөн $(1 + x)^{a} \\cdot (1 + x)^{b} = (1 + x)^{{{a+b}}}$ тэнцэтгэлийн $x^{k}$-ийн коэффициент.".replace(f"$x^{k}$-ийн коэффициент", f"$x^{k}$ зэргийн коэффициентоос ч гарна"),
              f"The team can have $0$, $1$, $\\ldots$, ${k}$ boys, and the sum contains all these cases. So it is the number of all ways to take ${k}$ out of ${a+b}$ people: ${bn(a+b, k)} = {T}$. It also follows from the coefficient of $x^{k}$ in $(1 + x)^{a} \\cdot (1 + x)^{b} = (1 + x)^{{{a+b}}}$."),
             ("Хүү, охиныг ялгахгүйгээр баг гаргавал хэдэн арга байх вэ?", "How many ways are there if boys and girls are not told apart?"), [f"Eq(Sum(binomial({a},i)*binomial({b},{k}-i), (i, 0, {k})).doit(), {T})"])


@G.kind("figure", 3, [(3, 1), (4, 1), (3, 2)])
def _(N, a):
    s = sp.expand(sp.cancel(((a + h_)**N - a**N) / h_))
    ans = pl(s, h_, up=True)
    full = sp.expand((a + h_)**N - a**N)
    q = a + 1
    f = lambda t: t**N
    M = f(q) - f(a)
    st = {8: 1, 16: 2, 27: 5}[f(q)]
    X, Y = (0, a + 2), (0, {8: 10, 16: 20, 27: 35}[f(q)])
    c = curve(f, X, Y, 120)
    assert sp.simplify(s.subs(h_, 1) - M) == 0
    drop = pl(s - s.subs(h_, 0), h_, up=True)
    return P(f"Зурагт $y = x^{N}$ функцийн график ба түүнийг $P$, $Q$ цэгт огтолсон шулуун байна. $P$ цэгийн $x$ координат ${a}$, $Q$ цэгийнх ${a} + h$, энд $h > 0$. Шулууны налалтыг $h$-ээр илэрхийлж, хаалтгүй, хялбар хэлбэрт бичээрэй.",
             f"The figure shows the graph of $y = x^{N}$ and a line that meets it at $P$ and $Q$. The $x$-coordinate of $P$ is ${a}$ and that of $Q$ is ${a} + h$, where $h > 0$. Write the slope of the line in terms of $h$, without brackets and in simplest form.",
             f"${ans}$", [w(f"${pl(full, h_, up=True)}$", "not-divided", f"Энэ бол ординатуудын ялгавар. Үүнийг $h$-д хуваах үлдсэн.", "This is the difference of the $y$-coordinates. It still has to be divided by $h$."), w(f"$h^{N-1}$", "power-of-sum", f"$({a} + h)^{N}$ зэргийг ${a**N} + h^{N}$ гэж задалжээ.".replace(f"зэргийг ${a**N}", f"илэрхийллийг ${a**N}"), f"$({a} + h)^{N}$ was expanded as ${a**N} + h^{N}$."),
                          w(f"${drop}$", "lost-term", "$h$-ийн нэгдүгээр зэрэгтэй гишүүн хуваасны дараа тоо болж үлдэнэ.", "After the division the term with the first power of $h$ leaves a number.")],
             (f"Налалт ${F(f'({a} + h)^{N} - {a**N}', 'h')}$. $({a} + h)^{N} = {pl(sp.expand((a+h_)**N), h_, up=True)}$ тул хүртвэр нь ${pl(full, h_, up=True)}$. $h$-д хуваавал ${ans}$.",
              f"The slope is ${F(f'({a} + h)^{N} - {a**N}', 'h')}$. $({a} + h)^{N} = {pl(sp.expand((a+h_)**N), h_, up=True)}$, so the numerator is ${pl(full, h_, up=True)}$. Dividing by $h$ gives ${ans}$."),
             (f"$Q$-ийн ординат $({a} + h)^{N}$. Үүнийг биномын теоремоор задлаарай.", f"The $y$-coordinate of $Q$ is $({a} + h)^{N}$. Expand it with the binomial theorem."), [f"Eq(expand(h*({sp.sstr(s)}) - ((h + {a})**{N} - {a**N})), 0)"],
             fig=plane(x=X, y=Y, **({"yStep": st} if st > 1 else {}), data=True, xLabel="x", yLabel="y", paths=c, blue=list(range(len(c))), lines=[(M, f(a) - M * a)], points=[(a, f(a), "P"), (q, f(q), "Q")]))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Санаа холбосон бодлого", "Linking several ideas"),
         ("Нэг бодлогод дараалал, геометр, тооллого, тэгшитгэл уулзана.", "Sequences, geometry, counting and equations meet in one problem."),
         ("Нийлбэрийн томьёог нэмэлт нөхцөлтэй хослуулж, олон алхамтай бодлого бодох.", "Combine a sum formula with an extra condition in a problem of several steps."),
         ("Үл мэдэгдэхийг тэмдэглээд, нөхцөл бүрээс нэг тэгшитгэл эсвэл тэнцэтгэл биш бичнэ.", "Name the unknown and write one equation or inequality from every condition."))


@H.kind("multi-step", 2, [(12,), (16,), (30,)])
def _(a):
    good = [m for m in range(2, 500) if (Q(a) / (1 - Q(1, m))).q == 1]
    dv = [d for d in range(1, a + 1) if a % d == 0]
    T = len(good)
    assert good == [d + 1 for d in dv]
    t = sum(1 for d in dv if d > 1)
    return P(f"Төгсгөлгүй геометр цувааны эхний гишүүн ${a}$, харьцаа нь ${F(1, 'n')}$. Энд $n$ нь $1$-ээс их натурал тоо. $n$-ийн хэдэн утганд цувааны нийлбэр бүхэл тоо байх вэ?",
             f"An infinite geometric series has first term ${a}$ and ratio ${F(1, 'n')}$, where $n$ is a natural number greater than $1$. For how many values of $n$ is the sum of the series a whole number?",
             n(T), [w(t, "wrong-divisor", f"$n$ өөрөө {W(a, 'gen')} хуваагч байх ёстой гэж үзжээ. Хуваарь нь $n - 1$.", f"This takes $n$ itself to be a divisor of ${a}$. The denominator is $n - 1$."), w(a - 1, "all-numbers", f"$2$-оос ${a}$ хүртэлх бүх $n$-ийг тоолжээ.", f"All $n$ from $2$ to ${a}$ were counted."), w(T + 1, "one-too-many", "$n = 1$ үед цуваа нийлэхгүй.", "For $n = 1$ the series does not converge.")],
             (f"$S = {a} : \\left(1 - {F(1, 'n')}\\right) = {F(f'{a}n', 'n - 1')} = {a} + {F(a, 'n - 1')}$. Бүхэл байхын тулд $n - 1$ нь {W(a, 'gen')} хуваагч байна: ${',\\ '.join(map(str, dv))}$. Эдгээр нь ${T}$ тоо.",
              f"$S = {a} : \\left(1 - {F(1, 'n')}\\right) = {F(f'{a}n', 'n - 1')} = {a} + {F(a, 'n - 1')}$. It is whole when $n - 1$ is a divisor of ${a}$: ${',\\ '.join(map(str, dv))}$. There are ${T}$ of these."),
             ("Нийлбэрийг $n$-ээр бичээд бүхэл хэсгийг нь ялгаарай.", "Write the sum in terms of $n$ and split off the whole part."), [f"Eq(divisor_count({a}), {T})"])


@H.kind("multi-step", 3, [(2, 3, (2, 5, 8)), (5, 6, (5, 8, 10)), (9, 10, (10, 13, 18))])
def _(k, lo, bads):
    ok = [m for m in range(lo, 400) if 2 * comb(m, k) == comb(m, k - 1) + comb(m, k + 1)]
    pw = lambda i: "x" if i == 1 else f"x^{i}" if i < 10 else f"x^{{{i}}}"
    b0 = "$, $".join(map(pw, (k - 1, k, k + 1)))
    s = ",\\ ".join(map(str, ok))
    tri = lambda m: ",\\ ".join(big(comb(m, i)) for i in (k - 1, k, k + 1))
    fb = lambda m: w(m, "not-tested", f"$n = {m}$ үед коэффициентууд ${tri(m)}$. Ялгаврууд нь тэнцүү биш." if comb(m, k + 1) else f"$n = {m}$ үед $x^{k+1}$ агуулсан гишүүн байхгүй.", f"For $n = {m}$ the coefficients are ${tri(m)}$. Their differences are not equal." if comb(m, k + 1) else f"For $n = {m}$ there is no term with $x^{k+1}$.")
    c1, c2 = k * k * 4 - 2, 4 * k + 1
    assert [m for m in range(1, 400) if m * m - c2 * m + c1 == 0 and m >= lo] == ok
    many = len(ok) > 1
    return P(f"$(1 + x)^n$ задаргаанд ${b0}$ агуулсан гишүүдийн коэффициентууд энэ дарааллаараа арифметик прогресс үүсгэнэ. $n \\ge {k+1}$ натурал тоо. $n$-ийн боломжит бүх утгыг олоорой.",
             f"In the expansion of $(1 + x)^n$ the coefficients of ${b0}$, in this order, form an arithmetic sequence. Here $n \\ge {k+1}$ is a natural number. Find all possible values of $n$.",
             f"${s}$", [fb(m) for m in bads],
             (f"$2{bn('n', k)} = {bn('n', k-1)} + {bn('n', k+1)}$. {bn_('n', k)}-д хуваавал $2 = {F(k, f'n - {k-1}' if k > 1 else 'n')} + {F(f'n - {k}', k+1)}$. Хуваарийг арилгавал $n^2 - {c2}n + {c1} = 0$. {'Шийдүүд' if many else 'Шийдүүд нь $2$ ба $7$, гэхдээ $n \\ge 3$. Иймд'} ${s}$. Шалгавал: ${tri(ok[0])}${' ба $' + tri(ok[1]) + '$' if many else ''}.",
              f"$2{bn('n', k)} = {bn('n', k-1)} + {bn('n', k+1)}$. Dividing by {bn_('n', k)} gives $2 = {F(k, f'n - {k-1}' if k > 1 else 'n')} + {F(f'n - {k}', k+1)}$. Without denominators $n^2 - {c2}n + {c1} = 0$. {'The solutions are' if many else 'The solutions are $2$ and $7$, but $n \\ge 3$, so'} ${s}$. Check: ${tri(ok[0])}${' and $' + tri(ok[1]) + '$' if many else ''}."),
             ("Дундах тоо хоёр хөршийнхөө дундаж байна. Зэргэлдээ хэсэглэлүүдийн харьцааг ашиглаарай.", "The middle number is the mean of its two neighbours. Use the quotient of neighbouring combinations."),
             [f"Eq(2*binomial({m},{k}), binomial({m},{k-1}) + binomial({m},{k+1}))" for m in ok])


def bn_(a, b):
    return f"${bn(a, b)}$"


@H.kind("figure", 3, [("sin",), ("ratio",), ("hyp",)])
def _(what):
    g = (1 + sp.sqrt(5)) / 2
    r = float(sp.sqrt(g))
    assert abs(1 + r**2 - r**4) < 1e-9
    k = 4.6
    pts = {"C": (0, 0), "A": (0, k), "B": (r * k, 0)}  # AC short, CB long, AB hypotenuse
    near = abs(sqrt(k**2 + (r * k)**2) - r * r * k)
    assert near < 1e-9
    fig = geo_fig(pts, [seg("A", "C"), seg("C", "B"), seg("A", "B"), ang("C", "A", "B", right=True)], show="ABC", height=170)
    P5, M5 = "\\frac{1 + \\sqrt{5}}{2}", "\\frac{\\sqrt{5} - 1}{2}"
    base = ("Зурагт тэгш өнцөгт $ABC$ гурвалжны $C$ өнцөг тэгш. $AC$, $CB$, $AB$ талуудын урт энэ дарааллаараа өсөх геометр прогресс үүсгэнэ.", "In the figure angle $C$ of triangle $ABC$ is right. The lengths of the sides $AC$, $CB$, $AB$, in this order, form an increasing geometric sequence.")
    ask, ans, end, chk = {
        "sin": (("$\\sin B$-ийн яг утгыг олоорой.", "Find the exact value of $\\sin B$."), M5, (f"$\\sin B = \\frac{{AC}}{{AB}} = \\frac{{1}}{{r^2}} = {M5}$.",) * 2, "Eq(simplify(2/(1 + sqrt(5)) - (sqrt(5) - 1)/2), 0)"),
        "ratio": (("$\\frac{AB}{AC}$ харьцааны яг утгыг олоорой.", "Find the exact value of $\\frac{AB}{AC}$."), P5, (f"$\\frac{{AB}}{{AC}} = r^2 = {P5}$.",) * 2, "Eq(simplify(((1 + sqrt(5))/2)**2 - (1 + sqrt(5))/2 - 1), 0)"),
        "hyp": (("$AC = 2$ бол $AB$-ийн яг уртыг олоорой.", "Find the exact length of $AB$ when $AC = 2$."), "1 + \\sqrt{5}", ("$AB = 2r^2 = 1 + \\sqrt{5}$.",) * 2, "Eq(simplify(((1 + sqrt(5))/2)**2 - (1 + sqrt(5))/2 - 1), 0)")}[what]
    wr = {"sin": [w(f"${P5}$", "upside-down", "Синус $1$-ээс их байж болохгүй. Энэ бол урвуу харьцаа.", "A sine cannot be greater than $1$. This is the ratio upside down."), w("$\\frac{1}{2}$", "special-triangle", "$30^\\circ$ гэж таамаглажээ. Тэгвэл $CB : AC = \\sqrt{3}$, $AB : CB$ нь үүнтэй тэнцэхгүй.", "This guesses $30^\\circ$. Then $CB : AC = \\sqrt{3}$, and $AB : CB$ is not equal to it."), w("$\\frac{3 - \\sqrt{5}}{2}$", "squared-twice", "Энэ бол $\\sin^2 B$.", "This is $\\sin^2 B$.")],
          "ratio": [w(f"${M5}$", "upside-down", "Гипотенуз катетаас урт тул харьцаа $1$-ээс их байна.", "The hypotenuse is longer than a leg, so the ratio is greater than $1$."), w("$2$", "special-triangle", "$30^\\circ$ гэж таамаглажээ. Тэгвэл гурван тал геометр прогресс үүсгэхгүй.", "This guesses $30^\\circ$. Then the three sides do not form a geometric sequence."), w("$\\frac{3 + \\sqrt{5}}{2}$", "squared-twice", "Энэ бол олох харьцааны квадрат.", "This is the square of the ratio asked for.")],
          "hyp": [w(f"${P5}$", "side-forgotten", "Энэ бол $AB : AC$ харьцаа. $AC = 2$ гэдгийг тооцоогүй байна.", "This is the ratio $AB : AC$. The length $AC = 2$ was not used."), w("$4$", "special-triangle", "$30^\\circ$ гэж таамаглажээ. Тэгвэл гурван тал геометр прогресс үүсгэхгүй.", "This guesses $30^\\circ$. Then the three sides do not form a geometric sequence."), w("$\\sqrt{5} - 1$", "wrong-root", "Гипотенуз катетаас урт байх ёстой, гэтэл энэ тоо $2$-оос бага.", "The hypotenuse must be longer than the leg, but this number is less than $2$.")]}[what]
    return P(f"{base[0]} {ask[0]}", f"{base[1]} {ask[1]}", f"${ans}$", wr,
             (f"Талуудыг $a$, $ar$, $ar^2$ гэвэл Пифагорын теоремоор $a^2 + a^2r^2 = a^2r^4$, $r^4 - r^2 - 1 = 0$. $r^2 > 0$ тул $r^2 = {P5}$. {end[0]}", f"Let the sides be $a$, $ar$, $ar^2$. The Pythagorean theorem gives $a^2 + a^2r^2 = a^2r^4$, so $r^4 - r^2 - 1 = 0$. Since $r^2 > 0$, $r^2 = {P5}$. {end[1]}"),
             ("Талуудыг $a$, $ar$, $ar^2$ гэж бичээд Пифагорын теорем хэрэглээрэй.", "Write the sides as $a$, $ar$, $ar^2$ and use the Pythagorean theorem."), [chk], fig=fig)


@H.kind("compare", 3, [(3, 3), (2, 4), (3, 2)])
def _(a, r):
    S_ = a * (1 + r + r * r)
    d = Q(S_, 3) - a
    assert d.q == 1
    g4, a4 = a * r**3, a + 3 * d
    k = Q(S_, a) - 1
    assert r * r + r == k
    ans = g4 - a4
    return P(f"Арифметик ба геометр хоёр прогрессийн эхний гишүүд хоёулаа ${a}$, эхний гурван гишүүнийх нь нийлбэрүүд хоёулаа ${S_}$. Геометр прогрессийн бүх гишүүн эерэг. Геометр прогрессийн дөрөв дэх гишүүн арифметикийнхээс хэдээр их вэ?",
             f"An arithmetic and a geometric sequence both have first term ${a}$, and the sums of their first three terms are both ${S_}$. All terms of the geometric sequence are positive. By how much is the fourth term of the geometric sequence greater than that of the arithmetic one?",
             n(ans), [w(g4, "one-sequence", "Энэ бол геометр прогрессийн дөрөв дэх гишүүн. Хоёр гишүүний зөрүүг олоорой.", "This is the fourth term of the geometric sequence. The difference is asked for."), w(a * r * r - (a + 2 * d), "other-term", "Энэ бол гурав дахь гишүүдийн зөрүү.", "This is the gap between the third terms."), w(g4 - (a + 4 * d), "off-by-one", "Арифметик прогрессийн тав дахь гишүүнийг авчээ.", "The fifth term of the arithmetic sequence was used.")],
             (f"Арифметик: $3 \\cdot {a} + 3d = {S_}$, $d = {d}$, $a_4 = {a4}$. Геометр: ${a}(1 + r + r^2) = {S_}$, $r^2 + r - {k} = 0$, $r > 0$ тул $r = {r}$, $b_4 = {a} \\cdot {r}^3 = {g4}$. Зөрүү ${g4} - {a4} = {ans}$.",
              f"Arithmetic: $3 \\cdot {a} + 3d = {S_}$, $d = {d}$, $a_4 = {a4}$. Geometric: ${a}(1 + r + r^2) = {S_}$, $r^2 + r - {k} = 0$, and $r > 0$ gives $r = {r}$, $b_4 = {a} \\cdot {r}^3 = {g4}$. The gap is ${g4} - {a4} = {ans}$."),
             ("Ижил нийлбэрээс $d$ ба $r$-ийг тус тусад нь олоорой.", "Find $d$ and $r$ separately from the common sum."), [f"Eq({a}*(1 + {r} + {r}**2), {S_})", f"Eq(3*{a} + 3*{d}, {S_})", f"Eq({a}*{r}**3 - ({a} + 3*{d}), {ans})"])


@H.kind("figure", 3, [(2,), (3,), (4,)])
def _(q):
    r = Q(1, q)
    T = r / (1 - r)**2
    assert abs(sum(k / q**k for k in range(1, 200)) - float(T)) < 1e-12
    row = r / (1 - r)
    pts, objs = {}, []
    X0, sc = 0.0, 7.0 if q == 2 else 11.0 if q == 3 else 16.0
    K = 5 if q == 2 else 4 if q == 3 else 3
    names = []
    for k in range(1, K + 1):
        wd = sc / q**k
        for i, (u, v) in enumerate(((X0, 0), (X0 + wd, 0), (X0 + wd, k), (X0, k))):
            pts[f"b{k}{i}"] = (u, v)
        objs.append(polygon(*[f"b{k}{i}" for i in range(4)], fill=True))
        if k <= 2:
            pts[f"w{k}"] = (X0 + wd / 2, -.38)
            objs.append(note(f"w{k}", f"1/{q**k}"))
            pts[f"h{k}"] = (X0 + wd / 2, k / 2)
            objs.append(note(f"h{k}", k))
        X0 += wd
    s2 = row + row * r
    return P(f"Зурагт тэгш өнцөгтүүдийг зэрэгцүүлэн тавьжээ. Өргөн нь ${F(1, q)},\\ {F(1, q**2)},\\ {F(1, q**3)},\\ \\ldots$, өндөр нь $1,\\ 2,\\ 3,\\ \\ldots$ гэж төгсгөлгүй үргэлжилнэ. Бүх тэгш өнцөгтийн нийт талбай ${F(1, q)} + {F(2, q**2)} + {F(3, q**3)} + \\ldots$ нийлбэрийг олоорой. Зургийн босоо ба хэвтээ масштаб өөр.",
             f"In the figure rectangles stand side by side. Their widths are ${F(1, q)},\\ {F(1, q**2)},\\ {F(1, q**3)},\\ \\ldots$ and their heights are $1,\\ 2,\\ 3,\\ \\ldots$, going on without end. Find the total area of all the rectangles, ${F(1, q)} + {F(2, q**2)} + {F(3, q**3)} + \\ldots$. The vertical and horizontal scales of the figure differ.",
             n(T), [w(row, "first-row-only", "Энэ бол зөвхөн доод эгнээ, өндөр нь бүгд $1$ байсан мэт.", "This is only the bottom row, as if every height were $1$."), w(s2, "two-rows-only", "Энэ бол зөвхөн доод хоёр эгнээ.", "This is only the two lowest rows."), w(Q(1, q) + Q(2, q**2) + Q(3, q**3), "three-terms", "Энэ бол эхний гурван тэгш өнцөгтийн талбай.", "This is the area of the first three rectangles."), w(r, "first-only", "Энэ бол зөвхөн эхний тэгш өнцөгтийн талбай.", "This is the area of the first rectangle only.")],
             (f"Дүрсийг $1$ өндөртэй хэвтээ эгнээ болгож хуваана. Доод эгнээ ${F(1, q)} + {F(1, q**2)} + \\ldots = {rat(row)}$. Дараагийн эгнээ нэг тэгш өнцөгтөөр дутуу: ${F(1, q**2)} + {F(1, q**3)} + \\ldots = {rat(row*r)}$, өөрөөр хэлбэл доорх эгнээнийхээ ${F(1, q)}$ хэсэг. Эгнээнүүд мөн геометр цуваа: ${rat(row)} : \\left(1 - {F(1, q)}\\right) = {rat(T)}$.",
              f"Cut the figure into horizontal rows of height $1$. The bottom row is ${F(1, q)} + {F(1, q**2)} + \\ldots = {rat(row)}$. The next row lacks one rectangle: ${F(1, q**2)} + {F(1, q**3)} + \\ldots = {rat(row*r)}$, which is ${F(1, q)}$ of the row below. The rows form a geometric series too: ${rat(row)} : \\left(1 - {F(1, q)}\\right) = {rat(T)}$."),
             ("Босоо биш, хэвтээ эгнээгээр нэмж үзээрэй.", "Add by horizontal rows, not by columns."), [f"Eq(Rational(1,{q-1})/(1 - Rational(1,{q})), Rational({T.p},{T.q}))"], fig=geo_fig(pts, objs, height=190))


@H.kind("figure", 3, [(6, 2), (4, 3), (3, 2)])
def _(a, q):
    r = Q(1, q)
    side = 4 * a * a / (1 - r * r)
    T = side + a * a
    assert T.q == 1
    pts, objs, z = {}, [], 0.0
    K = 4 if q == 2 else 3
    for k in range(K):
        e = a / q**k
        o = (a - e) / 2
        c = [flat((o + u * e, o + v * e, z + t * e)) for u, v, t in ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1), (1, 1, 0), (1, 1, 1), (0, 1, 1))]
        ids = [f"c{k}{i}" for i in range(7)]
        pts |= dict(zip(ids, c))
        for f in ((0, 1, 2, 3), (1, 4, 5, 2), (3, 2, 5, 6)):
            objs.append(polygon(*[ids[i] for i in f], fill="paper"))
        z += e
    top = a * a / (1 - r * r)
    return P(f"Зурагт кубуудыг дээр дээрээс нь, голыг нь тааруулан өрсөн цамхаг байна. Хамгийн доод кубын ирмэг ${a}$ см, дараагийн куб бүрийн ирмэг өмнөх кубын ирмэгийн ${F(1, q)}$ хэсэгтэй тэнцүү бөгөөд цамхаг төгсгөлгүй үргэлжилнэ. Цамхгийн гадаргуугийн талбай хэдэн см² вэ? Газарт тулсан доод суурийг тооцохгүй.",
             f"The figure shows a tower of cubes, each standing on the middle of the one below. The edge of the lowest cube is ${a}$ cm, the edge of every next cube is ${F(1, q)}$ of the edge below it, and the tower goes on without end. How many cm² is the surface area of the tower? The bottom face, which stands on the ground, is not counted.",
             n(T), [w(side, "tops-left-out", "Энэ бол зөвхөн хажуу нүүрнүүд. Дээрээс харагдах хэсгүүд дутуу байна.", "These are the side faces only. The parts seen from above are missing."), w(5 * top, "hidden-counted", "Кубуудын дээд нүүрний дараагийн кубд халхлагдсан хэсгийг бас тоолжээ.", "The parts of the top faces covered by the next cube were counted too."), w(6 * top, "all-faces", "Бүх кубын зургаан нүүрийг бүгдийг нь тоолжээ. Наалдсан хэсгүүд харагдахгүй.", "All six faces of every cube were counted. The parts that touch cannot be seen.")],
             (f"Хажуу нүүрнүүд: $4 \\cdot {a}^2 = {4*a*a}$, харьцаа нь ${F(1, q*q)}$, нийлбэр ${4*a*a} : \\left(1 - {F(1, q*q)}\\right) = {rat(side)}$. Дээрээс харахад задгай хэсгүүд нийлээд яг доод кубын нэг нүүр болно: ${a}^2 = {a*a}$. Нийт ${rat(side)} + {a*a} = {rat(T)}$.",
              f"The side faces: $4 \\cdot {a}^2 = {4*a*a}$ with ratio ${F(1, q*q)}$, so their sum is ${4*a*a} : \\left(1 - {F(1, q*q)}\\right) = {rat(side)}$. Seen from above, the open parts together make exactly one face of the lowest cube: ${a}^2 = {a*a}$. In all ${rat(side)} + {a*a} = {rat(T)}$."),
             ("Хажуу нүүрнүүдийг тусад нь нэмээрэй. Цамхгийг яг дээрээс нь харвал юу харагдах вэ?", "Add the side faces separately. What do you see when you look at the tower from straight above?"),
             [f"Eq(4*{a}**2/(1 - Rational(1,{q*q})) + {a}**2, {T})"], fig=geo_fig(pts, objs, height=210))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Тэгш хэм эсвэл өөр талаас нь тоолох санаа хэрэгтэй бодлогууд.", "Problems that need symmetry or counting from another side."),
         ("Цуваа ба хэсэглэлийг шинэ нөхцөлд, товч санаагаар ашиглах.", "Use series and combinations in a new setting with one short idea."),
         ("Жижиг тохиолдлыг эхэлж туршаад, өөрчлөгдөхгүй байгаа зүйлийг хайгаарай.", "Try a small case first and look for what does not change."))


@Z.kind("multi-step", 4, [(5, 124, 16, 4, 2), (3, 26, 6, 2, 3), (5, 242, 18, 2, 3)])
def _(N, S_, m, a, r):
    t = [a * r**i for i in range(N)]
    assert sum(t) == S_ and t[N // 2] == m
    T = sum(Q(1, v) for v in t)
    assert T == Q(S_, m * m)
    num = {3: ("гурван", "three", "хоёр дахь", "second"), 5: ("таван", "five", "гурав дахь", "third")}[N]
    return P(f"Эерэг {num[0]} тоо геометр прогресс үүсгэнэ. Нийлбэр нь ${S_}$, {num[2]} нь ${m}$. Эдгээр тооны урвуу тоонуудын нийлбэрийг олоорой.",
             f"{num[1].capitalize()} positive numbers form a geometric sequence. Their sum is ${S_}$ and the {num[3]} of them is ${m}$. Find the sum of the reciprocals of these numbers.",
             n(T), [w(Q(1, S_), "reciprocal-of-sum", "Нийлбэрийн урвуу нь урвуу тоонуудын нийлбэр биш.", "The reciprocal of the sum is not the sum of the reciprocals."), w(Q(N, m), "all-equal", f"Бүх тоог ${m}$ гэж үзжээ.", f"All the numbers were taken as ${m}$."), w(Q(S_, m), "square-left-out", f"Хосын үржвэр ${m}$ биш, ${m}^2$.", f"The product of a pair is ${m}^2$, not ${m}$.")],
             (f"Дундаас ижил зайтай хоёр гишүүний үржвэр ${m}^2 = {m*m}$. Иймд $a$ гишүүний урвуу нь ${F(1, 'a')} = {F('b', m*m)}$, энд $b$ нь түүний хос. Урвуу тоонуудын нийлбэр нь ижил тоонуудын нийлбэрийг ${m*m}$-д хуваасантай тэнцүү: ${F(S_, m*m)} = {rat(T)}$.".replace(f"${m*m}$-д", W(m * m, "dat")),
              f"Two terms at the same distance from the middle have the product ${m}^2 = {m*m}$. So the reciprocal of a term $a$ is ${F(1, 'a')} = {F('b', m*m)}$, where $b$ is its partner. The sum of the reciprocals is the sum of the same numbers divided by ${m*m}$: ${F(S_, m*m)} = {rat(T)}$."),
             ("Эхний ба сүүлчийн тооны үржвэр хэдтэй тэнцүү вэ?", "What is the product of the first and the last number?"), [f"Eq(Sum({a}*{r}**i, (i, 0, {N-1})).doit(), {S_})", f"Eq(Sum(1/(Integer({a})*{r}**i), (i, 0, {N-1})).doit(), Rational({T.p},{T.q}))"])


@Z.kind("multi-step", 4, [(10, 3), (12, 2), (9, 4)])
def _(N, k):
    T = sum(sum(c) for c in combinations(range(1, N + 1), k))
    s = N * (N + 1) // 2
    assert T == comb(N - 1, k - 1) * s
    kw = {2: ("хоёр", "two"), 3: ("гурван", "three"), 4: ("дөрвөн", "four")}[k]
    return P(f"$1$, $2$, $3$, $\\ldots$, ${N}$ тоонуудаас өөр хоорондоо {kw[0]} тоог авч нийлбэрийг нь бичнэ. Авах бүх боломжид ингэж бичээд, гарсан бүх нийлбэрийг хооронд нь нэмнэ. Хэд гарах вэ? Тоонуудын дарааллыг тооцохгүй.",
             f"Take {kw[1]} different numbers out of $1$, $2$, $3$, $\\ldots$, ${N}$ and write down their sum. Do this for every possible set of {kw[1]} numbers and add up all the sums. What is the result? The order of the numbers does not count.",
             n(T), [w(comb(N, k) * s, "every-number-in-every-set", "Тоо бүр бүх бүлэгт орно гэж үзжээ. Тоо бүр зөвхөн зарим бүлэгт орно.", "This takes every number to be in every set. Each number is in some of the sets only."), w(s, "stopped-early", "Тоо бүрийг нэг л удаа тоолжээ.", "Every number was counted only once."), w(comb(N - 1, k) * s, "sets-without", "Тухайн тоог агуулаагүй бүлгүүдийг тоолжээ.", "This counts the sets that do not contain the number.")],
             (f"Нэг тоог авсан бол үлдсэн ${k-1}$ тоог бусад ${N-1}$ тооноос авна. Иймд тоо бүр ${bn(N-1, k-1)} = {comb(N-1, k-1)}$ нийлбэрт орно. Бүх тооны нийлбэр $1 + 2 + \\ldots + {N} = {s}$. Хариу ${comb(N-1, k-1)} \\cdot {s} = {T}$.",
              f"When one number is taken, the remaining ${N-1}$ numbers supply the other ${k-1}$. So every number is in ${bn(N-1, k-1)} = {comb(N-1, k-1)}$ of the sums. The numbers themselves add to $1 + 2 + \\ldots + {N} = {s}$. The result is ${comb(N-1, k-1)} \\cdot {s} = {T}$."),
             (f"${N}$ гэсэн тоо хэдэн нийлбэрт орох вэ? $1$ гэсэн тоо хэдэн нийлбэрт орох вэ?", f"In how many of the sums is the number ${N}$? And the number $1$?"), [f"Eq(binomial({N-1},{k-1})*{s}, {T})"])


@Z.kind("reverse", 4, [(3, 2), (5, 2), (4, 3)])
def _(a, m):
    S = lambda k, d: Q(k * (2 * a + (k - 1) * d), 2)
    ok = [d for d in range(-60, 61) if d and all(S(k, d) for k in range(1, 9)) and len({S(m * k, d) / S(k, d) for k in range(1, 9)}) == 1]
    assert ok == [2 * a]
    q = f"{F(f'S_{{{m}n}}', 'S_n')}"
    return P(f"Арифметик прогрессийн $a_1 = {a}$, ялгавар $d \\ne 0$. Эхний $n$ гишүүний нийлбэр $S_n$. ${q}$ харьцаа бүх натурал $n$-д ижил утгатай. $d$-г олоорой.",
             f"An arithmetic sequence has $a_1 = {a}$ and difference $d \\ne 0$. The sum of its first $n$ terms is $S_n$. The quotient ${q}$ has the same value for all natural numbers $n$. Find $d$.",
             n(2 * a), [w(a, "half", f"$d = {a}$ үед $n = 1$, $2$-т харьцаа ${rat(S(m, a)/S(1, a))}$ ба ${rat(S(2*m, a)/S(2, a))}$ гарна.", f"For $d = {a}$ the quotient is ${rat(S(m, a)/S(1, a))}$ for $n = 1$ and ${rat(S(2*m, a)/S(2, a))}$ for $n = 2$."), w(m * m, "value-for-difference", "Энэ бол харьцааны тогтмол утга, ялгавар биш.", "This is the constant value of the quotient, not the difference."), w(3 * a, "second-term", "Энэ бол хоёр дахь гишүүн.", "This is the second term.")],
             (f"$S_n = {F('d', 2)}n^2 + \\left({a} - {F('d', 2)}\\right)n$. $n$-д хураавал ${q} = {m} \\cdot {F(f'{m}dn + {2*a} - d', f'dn + {2*a} - d')}$. Энэ нь $n$-ээс хамаарахгүй байхын тулд ${2*a} - d = 0$, $d = {2*a}$. Тэр үед $S_n = {a if a > 1 else ''}n^2$, харьцаа ${m*m}$.",
              f"$S_n = {F('d', 2)}n^2 + \\left({a} - {F('d', 2)}\\right)n$. After cancelling $n$, ${q} = {m} \\cdot {F(f'{m}dn + {2*a} - d', f'dn + {2*a} - d')}$. It does not depend on $n$ only when ${2*a} - d = 0$, so $d = {2*a}$. Then $S_n = {a}n^2$ and the quotient is ${m*m}$."),
             ("$S_n$-ийг $An^2 + Bn$ хэлбэрт бичээрэй. $B$ хэд байвал харьцаа $n$-ээс хамаарахгүй вэ?", "Write $S_n$ as $An^2 + Bn$. For what $B$ does the quotient not depend on $n$?"), [f"Eq(({m}*(2*{a} + ({m}-1)*{2*a}))/(2*{a}), {m*m})", f"Eq(({2*m}*(2*{a} + ({2*m}-1)*{2*a}))/(2*(2*{a} + {2*a})), {m*m})"])


@Z.kind("figure", 4, [((3, 1), (12, 7)), ((-6, 3), (6, -3)), ((6, 0), (0, 6))])
def _(A_, B_):
    p, q = tuple(map(Q, A_)), tuple(map(Q, B_))
    lim = tuple((u + 2 * v) / 3 for u, v in zip(p, q))
    s = [p, q]
    for _ in range(6):
        s.append(tuple((u + v) / 2 for u, v in zip(s[-2], s[-1])))
    u, v = tuple(map(float, p)), tuple(map(float, q))
    for _ in range(80):
        u, v = v, ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
    assert abs(v[0] - lim[0]) < 1e-9 and abs(v[1] - lim[1]) < 1e-9 and all(c.q == 1 for c in lim)
    X, Y = ((-1, 13), (-1, 8)) if B_ == (12, 7) else ((-7, 7), (-4, 4)) if A_[0] < 0 else ((-1, 7), (-1, 7))
    g = lambda t: f"${pt(*t)}$"
    mid = s[2]
    return P(f"Зурагт $A{pt(*A_)}$, $B{pt(*B_)}$ цэгүүд ба $AB$ хэрчмийг харуулав. $P_1$ нь $AB$-ийн дундаж цэг, $P_2$ нь $BP_1$-ийн, $P_3$ нь $P_1P_2$-ийн дундаж цэг гэх мэтээр цааш цэг бүр өмнөх хоёр цэгийнхээ дундаж цэг байна. Эдгээр цэг төгсгөлгүй үргэлжлэхэд ямар цэг рүү ойртох вэ? Координатыг нь бичээрэй.",
             f"The figure shows the points $A{pt(*A_)}$ and $B{pt(*B_)}$ and the segment $AB$. $P_1$ is the midpoint of $AB$, $P_2$ of $BP_1$, $P_3$ of $P_1P_2$, and so on: every next point is the midpoint of the two before it. What point do these points approach when this goes on without end? Write its coordinates.",
             g(lim), [w(g(mid), "first-step-only", "Энэ бол $P_1$. Дараагийн цэгүүд цааш хөдөлнө.", "This is $P_1$. The next points move on."), w(g(s[3]), "first-step-only", "Энэ бол $P_2$. Дараагийн цэг буцаж хөдөлнө.", "This is $P_2$. The next point moves back."), w(g(tuple((2 * a + b) / 3 for a, b in zip(p, q))), "wrong-end", "Энэ цэг $A$-д ойр. $P_1$-ээс хойших бүх цэг $AB$-ийн $B$ талын хагаст байна.", "This point is nearer to $A$. All points from $P_1$ on lie in the half of $AB$ near $B$.")],
             (f"Алхам бүр өмнөхийн хагас бөгөөд эсрэг чиглэлтэй. $AB$-ийн уртыг $1$ гэвэл $A$-аас хэмжсэн байрлал $1 - {F(1, 2)} + {F(1, 4)} - {F(1, 8)} + \\ldots$. Энэ нь $r = -{F(1, 2)}$ цуваа: $1 : {F(3, 2)} = {F(2, 3)}$. $A$-аас $B$ рүү замын ${F(2, 3)}$ хэсэгт байгаа цэг бол {g(lim)}.",
              f"Every move is half of the one before and goes the opposite way. With $AB$ as the unit, the position measured from $A$ is $1 - {F(1, 2)} + {F(1, 4)} - {F(1, 8)} + \\ldots$. This is a series with $r = -{F(1, 2)}$: $1 : {F(3, 2)} = {F(2, 3)}$. The point ${F(2, 3)}$ of the way from $A$ to $B$ is {g(lim)}."),
             ("$B$-ээс $P_1$, $P_1$-ээс $P_2$, $P_2$-оос $P_3$ хүртэл зайг харьцуулаарай. Чиглэл нь яаж өөрчлөгдөх вэ?", "Compare the moves from $B$ to $P_1$, from $P_1$ to $P_2$ and from $P_2$ to $P_3$. How does the direction change?"),
             [f"Eq({A_[0]} + ({B_[0] - A_[0]})/(1 + Rational(1,2)), {lim[0]})", f"Eq({A_[1]} + ({B_[1] - A_[1]})/(1 + Rational(1,2)), {lim[1]})"],
             fig=plane(x=X, y=Y, paths=[[A_, B_]], points=[(*A_, "A"), (*B_, "B")]))


PARTS = [A, B, C, D, E, F_, G, H, Z]
