# -*- coding: utf-8 -*-
"""Integrated Math 1 · Linear functions and modelling.

Skill: read a slope as a rate with its unit, move between y = mx + b,
y - y1 = m(x - x1) and ax + by = c, and use a linear model: say what its
numbers mean, predict, work backwards and see where the model stops.
What goes wrong: a rate read upside down, slopes averaged without their
lengths, b looked for on the x-axis, a line checked only with the point it was
made from, only one term multiplied when fractions are cleared, two plans
found equal and the cheaper side guessed, a rounded slope used far away.
Can do it: find the line inside a drawing, a table, a clock or a price list,
write it in the form that suits, and answer a question about its numbers
without being told that a line is there.
"""
import itertools
import math
import re

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, ang, big, dec, geo_fig, lin, note, par, plane, polygon, pt, rat, seg, sg, table

UNIT, PREFIX = "linear-functions", "im1-lf"
TITLE = ("Шугаман функц ба загварчлал", "Linear Functions & Modelling")
BLURB = ("Нэгжтэй өөрчлөлтийн хурд болох налалт, $y = kx + b$ хэлбэр, цэг ба налалтаар бичсэн тэгшитгэл, стандарт хэлбэр, шугаман загварыг тайлбарлаж, таамаглах.",
         "Slope as a rate with a unit, $y = mx + b$, point-slope and standard forms, and reading, using and testing a linear model.")
MASTERY = {
    "skill": ("Налалтыг нэгжтэй өөрчлөлтийн хурд гэж уншиж, шулууны тэгшитгэлийг тохирох хэлбэрээр бичиж, шугаман загвараар таамаглаж, буцааж бодно.",
              "Read a slope as a rate with a unit, write a line in a suitable form, and use a linear model to predict and to work backwards."),
    "mistakes": [
        ("Өөрчлөлтийн хурдыг урвуугаар нь унших.", "Reading a rate upside down."),
        ("Хэсгүүдийн уртыг харгалзалгүй налалтуудын дунджийг авах.", "Averaging slopes without looking at how long each part is."),
        ("$b$-г $x$ тэнхлэг дээр тэмдэглэх.", "Marking $b$ on the $x$-axis."),
        ("Тэгшитгэлээ зохиоход ашигласан цэгээрээ л шалгах.", "Checking a line only with the point it was made from."),
        ("Бутархайг арилгахдаа зөвхөн нэг гишүүнийг үржүүлэх.", "Multiplying only one term when clearing fractions."),
        ("Хоёр загвар тэнцэх утгыг олоод, аль талд нь аль нь бага болохыг шалгахгүй орхих.", "Finding where two models agree and not testing which one is smaller on each side."),
    ],
    "canDo": ("Зураг, хүснэгт, цаг, үнийн жагсаалтад нуугдсан шугаман хамаарлыг олж, тэгшитгэлийг нь бичээд, шинэ асуултад хариулж, загвар хаана хүчинтэйг хэлнэ.",
              "Find the linear relation hidden in a drawing, a table, a clock or a price list, write its equation, answer a new question with it, and say where the model holds."),
}
WHY.update({
    "run-over-rise": ("Налалтыг урвуугаар нь авчээ. $y$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваана.", "The slope was taken upside down. Divide the change in $y$ by the change in $x$."),
    "slope-sign": ("Налалтын тэмдгийг алджээ. $x$ ихсэхэд $y$ ихсэх үү, багасах уу?", "The sign of the slope is lost. Does $y$ grow or fall as $x$ grows?"),
    "b-wrong": ("Налалт зөв, харин $b$ буруу байна. Шулууны нэг цэгийг орлуулж шалгаарай.", "The slope is right but $b$ is not. Test with a point of the line."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "start-ignored": ("Эхний утгыг тооцоогүй байна.", "The starting value is left out."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "plain-mean": ("Хоёр налалтын энгийн дундаж байна. Хэсгүүдийн урт өөр тул уртыг нь тооцно.", "That is the plain mean of the two slopes. The parts have different lengths, so the lengths count too."),
    "other-row": ("Энэ мөр зөв байна.", "This row is right."),
    "count-off": ("Нэг нэгээр нь дахин тоолоорой.", "Count again, one by one."),
    "example": ("$m$, $b$-д хэд хэдэн тоо тавьж үзээрэй.", "Try several numbers for $m$ and $b$."),
    "swapped-coefficients": ("Коэффициентүүдийн байрыг сольжээ.", "The coefficients are swapped."),
    "one-side": ("Зөвхөн нэг гишүүн өөрчлөгдсөн байна. Хоёр талын бүх гишүүнийг үржүүлнэ.", "Only one term was changed. Every term on both sides must be multiplied."),
    "axes-swapped": ("Хоёр координатын байрыг сольжээ.", "The two coordinates are swapped."),
    "swap-m-b": ("$m$, $b$ хоёрыг сольжээ.", "$m$ and $b$ are swapped."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def Y(m, b, y="y", x="x"):
    return f"${y} = {lin(m, b, x)}$"


def u(v, mn, en):
    return (f"${v}$ {mn}", f"${v}$ {en}")


def w(x, y):
    return f"${pt(x, y)}$"


def E_(s):
    return f"${s}$"


def raw(a, b, c):
    """ax + by = c with the numbers as they are."""
    co = lambda k, t: t if k == 1 else "-" + t if k == -1 else f"{rat(k)}{t}"
    return f"{co(a, 'x')} {'-' if b < 0 else '+'} {co(abs(b), 'y')} = {c if isinstance(c, str) else big(c)}"


def std(a, b, c):
    """ax + by = c in lowest whole numbers with a > 0."""
    a, b, c = Q(a), Q(b), Q(c)
    k = sp.ilcm(a.q, b.q, c.q)
    a, b, c = int(a * k), int(b * k), int(c * k)
    g = math.gcd(math.gcd(a, b), c) * (-1 if a < 0 else 1)
    return raw(a // g, b // g, c // g)


def ps(m, x, y):
    """y - y1 = m(x - x1) as printed."""
    m = Q(m)
    c = "" if m == 1 else "-" if m == -1 else rat(m)
    return f"y {sg(-y)} = {c}(x {sg(-x)})"


def py(e):
    """'4x - \\frac{1}{2}y' -> something sympy reads."""
    e = re.sub(r"\\frac\{(\d+)\}\{(\d+)\}", r"(\1/\2)", e).replace("\\,", "")
    return re.sub(r"(\d|\))\s*([xy(])", r"\1*\2", e)


def on(eq, x, y):
    """A check: the point lies on the line written as eq."""
    a, b = eq.split(" = ")
    return f"Eq((({py(a)}) - ({py(b)})).subs({{x: {S(x)}, y: {S(y)}}}), 0)"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Налалт: чиглэл ба эгц байдал", "Slope: direction and steepness"),
         ("Налалт нь $y$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваасан тоо. Хэрчмийн урт түүнд нөлөөлөхгүй.", "Slope is the change in $y$ divided by the change in $x$. The length of a segment does not matter."),
         ("Налалтыг зураг, хүснэгт, дүрсээс уншиж, ямар үед өөрчлөгдөхийг тодорхойлох.", "Read slopes from drawings, tables and shapes, and say what changes them."),
         ("$k = \\frac{y_2 - y_1}{x_2 - x_1}$. Баруун тийш өгсвөл $k > 0$, уруудвал $k < 0$.", "$m = \\frac{y_2 - y_1}{x_2 - x_1}$. If the line rises to the right, $m > 0$; if it falls, $m < 0$."))

SEG = [
    (Q(2, 3), [((1, 1), (7, 5)), ((0, 4), (9, 10)), ((7, 1), (10, 3)), ((8, 6), (11, 4)), ((8, 8), (14, 4)), ((10, 0), (12, 3)), ((2, 4), (6, 6))], 3),
    (Q(-1, 2), [((1, 5), (9, 1)), ((6, 6), (12, 3)), ((10, 9), (14, 7)), ((1, 1), (3, 0)), ((2, 8), (6, 10)), ((1, 6), (3, 7)), ((12, 6), (13, 4)), ((8, 8), (11, 6))], 4),
    (Q(3, 4), [((0, 1), (8, 7)), ((0, 6), (4, 9)), ((9, 9), (13, 6)), ((6, 10), (14, 4)), ((7, 1), (10, 5)), ((6, 4), (9, 6)), ((1, 4), (6, 7))], 2)]


@A.kind("figure", 1, [0, 1, 2])
def _(i):
    m, L, k = SEG[i]
    sl = [Q(b[1] - a[1], b[0] - a[0]) for a, b in L]
    one = sum((b[0] - a[0], b[1] - a[1]) == (m.q, m.p) for a, b in L)
    assert sl.count(m) == k and sl.count(-m) == 2 and sum(s in (1 / m, -1 / m) for s in sl) == 1 and one == 1
    ls = ", ".join(n(s) for s in sl)
    return P(f"Зурагт ${len(L)}$ хэрчим байна. $x$ тэнхлэг баруун тийш, $y$ тэнхлэг дээш чиглэнэ. Эдгээр хэрчмээс хэд нь ${rat(m)}$ налалттай вэ?", f"The figure shows ${len(L)}$ segments. The $x$-axis points to the right and the $y$-axis up. How many of these segments have slope ${rat(m)}$?",
             f"${k}$", [(f"${k+2}$", "slope-sign", ("Эсрэг тийш налсан хэрчмүүдийг бас тоолжээ. Тэдгээрийн налалтын тэмдэг өөр.", "The segments that lean the other way were counted too. Their slope has the other sign.")),
                        (f"${k+1}$", "run-over-rise", ("Нэгийг илүү тоолжээ. Хэвтээ ба босоо алхмын байр нь солигдсон хэрчим байж магадгүй.", "One too many. It may be the segment whose steps across and up are swapped.")),
                        (f"${one}$", "count-off", ("Зөвхөн нэгийг нь тоолжээ. Урт нь өөр хэрчим ч ижил налалттай байж болно.", "Only one was counted. A segment of another length can have the same slope."))],
             (f"Хэрчмүүдийн налалт: {ls}. Үүнээс ${k}$ нь ${rat(m)}$ байна.", f"The slopes of the segments are {ls}. Of these, ${k}$ are equal to ${rat(m)}$."),
             ("Хэрчим бүрийн хоёр үзүүрийн хооронд хэвтээ ба босоо хэдэн нүд байгааг тоолоод бутархайг хураагаарай.", "For each segment count the squares across and up between its ends, then simplify the fraction."),
             [f"Eq({'+'.join(str(int(s == m)) for s in sl)}, {k})"] + [f"Eq({S(s)}, {S(m)})" for s in sl if s == m],
             fig=plane(x=(0, 14), y=(0, 10), bare=True, paths=[list(s) for s in L]))


@A.kind("reverse", 2, [("h", (1, 1), (3, 4), 10, 5), ("h", (2, 6), (6, 5), 20, Q(-5, 2)), ("v", (2, 2), (5, 4), 4, Q(5, 2))])
def _(ask, s, t, g, m):
    m, h = Q(m), ask == "h"
    q, p = t[0] - s[0], t[1] - s[1]
    a = abs(p)
    r = Q(a * g) / (q * abs(m)) if h else abs(m) * q * g / a
    assert r.q == 1 and (p > 0) == (m > 0)
    inv = Q(q * g) / (a * abs(m)) if h else abs(m) * a * g / q
    one = Q(a * g, q) if h else Q(g * q, a)
    M = Q(p, q)
    mn = (f"Торны нэг нүд босоо чиглэлд ${g}$ нэгж бол хэвтээ чиглэлд хэдэн нэгж вэ?", f"One square of the grid is ${g}$ units up the page. How many units is it across the page?") if h else (f"Торны нэг нүд хэвтээ чиглэлд ${g}$ нэгж бол босоо чиглэлд хэдэн нэгж вэ?", f"One square of the grid is ${g}$ units across the page. How many units is it up the page?")
    if h:
        why = (f"Босоо өөрчлөлт ${a}$ нүд, ${a} \\cdot {g} = {a*g}$ нэгж. Хэвтээ өөрчлөлт ${a*g} : {dec(abs(m))} = {q*r}$ нэгж, энэ нь ${q}$ нүд. Нэг нүд ${q*r} : {q} = {r}$ нэгж.", f"The vertical change is ${a}$ squares, or ${a} \\cdot {g} = {a*g}$ units. The horizontal change is ${a*g} : {dec(abs(m))} = {q*r}$ units, which is ${q}$ squares. One square is ${q*r} : {q} = {r}$ units.")
    else:
        why = (f"Хэвтээ өөрчлөлт ${q}$ нүд, ${q} \\cdot {g} = {q*g}$ нэгж. Босоо өөрчлөлт ${dec(abs(m))} \\cdot {q*g} = {a*r}$ нэгж, энэ нь ${a}$ нүд. Нэг нүд ${a*r} : {a} = {r}$ нэгж.", f"The horizontal change is ${q}$ squares, or ${q} \\cdot {g} = {q*g}$ units. The vertical change is ${dec(abs(m))} \\cdot {q*g} = {a*r}$ units, which is ${a}$ squares. One square is ${a*r} : {a} = {r}$ units.")
    if a == 1:
        why = (why[0], why[1].replace("$1$ squares", "$1$ square"))
    return P(f"Зурагт налалт нь ${rat(m)}$ байх шулуун ба түүний хоёр цэг байна. {mn[0]}", f"The figure shows a line with slope ${rat(m)}$ and two of its points. {mn[1]}",
             n(r), [(n(inv), "run-over-rise", ("Хэвтээ ба босоо нүдний тоог сольжээ.", "The numbers of squares across and up are swapped.")), (n(one), "arith", ("Энэ хариу налалт $1$ эсвэл $-1$ байх үед л тохирно. Өгсөн налалтыг ашиглаарай.", "That would fit only a slope of $1$ or $-1$. Use the slope that is given.")), (n(g), "arith", ("Хоёр чиглэлийн нүд ижил утгатай бол налалт нь нүдний тооны харьцаатай тэнцэх байсан.", "If the squares were worth the same both ways, the slope would equal the ratio of the numbers of squares."))],
             why, ("Хоёр цэгийн хооронд хэвтээ, босоо хэдэн нүд байгааг тоолоорой. Нэг чиглэлийн өөрчлөлтийг нэгжээр шууд олж болно.", "Count the squares across and up between the two points. One of the two changes can be found in units at once."),
             [f"Eq(Rational({p * (g if h else r)}, {q * (r if h else g)}), {S(m)})"],
             fig=plane(x=(0, 8), y=(0, 7), bare=True, lines=[(M, s[1] - M * s[0])], points=[s, t]))


@A.kind("figure", 2, [(2, 4, 3, 9), (4, 6, 1, -4), (1, 2, 4, 7)])
def _(a, g, c, h):
    r, sw = Q(a * g + c * h, a + c), Q(a * h + c * g, a + c)
    assert r.q == sw.q == 1
    y1, y2 = a * g, a * g + c * h
    kx, ky = 9 / (a + c), 4.2 / max(y1, y2)
    x1, x2, y1, y2 = a * kx, 9, y1 * ky, y2 * ky
    pts = {"A": (0, 0), "B": (x1, y1), "C": (x2, y2), "D": (x1, 0), "E": (x2, 0),
           "p": (x1 / 2 - .75, y1 / 2 + .75), "q": ((x1 + x2) / 2 + (-.75 if h > 0 else .75), (y1 + y2) / 2 + .75), "r": (x1 / 2, -.6), "t": ((x1 + x2) / 2, -.6)}
    pct = lambda v: f"{v}%".replace("-", "−")
    fg = tuple(geo_fig(pts, [seg("A", "B", color="accent"), seg("B", "C", color="accent"), seg("A", "E"), seg("B", "D", dashed=True), seg("C", "E", dashed=True),
                             note("p", pct(g)), note("q", pct(h)), note("r", f"{a} {km}"), note("t", f"{c} {km}")], height=165) for km in ("км", "km"))
    neg = (" Сөрөг хувь уруу замыг заана.", " A negative percent means downhill.") if h < 0 else ("", "")
    up = (f"${10*a} \\cdot {g} = {10*a*g}$ м", f"${10*a} \\cdot {g} = {10*a*g}$ m")
    tot = 10 * (a * g + c * h)
    return P(f"Замын налалт $1\\%$ гэдэг нь хэвтээ чиглэлд $100$ м явахад $1$ м өгсөнө гэсэн үг. Зурагт замын хоёр хэсгийн налалт ба хэвтээ уртыг өгчээ (өндрийг сунгаж зурсан).{neg[0]} Замын эхнээс төгсгөл хүртэлх дундаж налалт хэдэн хувь вэ?", f"A road slope of $1\\%$ means a rise of $1$ m for every $100$ m across. The figure gives the slope and the horizontal length of two parts of a road (heights are stretched).{neg[1]} What is the average slope from the start to the end of the road, in percent?",
             f"${r}\\%$", [(f"${dec(Q(g+h, 2))}\\%$", "plain-mean"), (f"${sw}\\%$", "swapped-coefficients", ("Хувь бүрийг нөгөө хэсгийн уртаар үржүүлжээ.", "Each percent was multiplied by the length of the other part.")), (f"${g+h}\\%$", "arith", ("Хоёр хувийг нэмжээ. Нийт өөрчлөлтийг нийт хэвтээ уртад хуваана.", "The two percents were added. Divide the total change in height by the total horizontal length.")), (f"${max(g, h)}\\%$", "halfway", ("Энэ нь зөвхөн нэг хэсгийн налалт.", "That is the slope of one part only."))],
             (f"$1$ км-т $1\\%$ нь $10$ м. Эхний хэсэгт {up[0]}, хоёр дахь хэсэгт ${10*c} \\cdot {par(h)} = {10*c*h}$ м. Нийт ${tot}$ м өгсөж, хэвтээ чиглэлд ${a+c}$ км явна. ${tot} : {(a+c)*1000} = {dec(Q(r, 100))}$, өөрөөр хэлбэл ${r}\\%$.", f"Over $1$ km, $1\\%$ is $10$ m. The first part gives {up[1]} and the second ${10*c} \\cdot {par(h)} = {10*c*h}$ m. In all the road rises ${tot}$ m over a horizontal length of ${a+c}$ km. ${tot} : {(a+c)*1000} = {dec(Q(r, 100))}$, that is ${r}\\%$."),
             ("Хэсэг бүр дээр өндөр хэдэн метрээр өөрчлөгдсөнийг олоорой.", "Find by how many metres the height changes on each part."),
             [f"Eq(Rational({tot}, {(a+c)*1000})*100, {r})", f"Eq({a}*1000*Rational({g}, 100) + {c}*1000*Rational({h}, 100), {tot})"], fig=fg)


OPS = {
    "y+": (lambda k: (f"Хоёр $y$ координатад {W(k, 'acc')} нэмэв", f"${k}$ is added to both $y$-coordinates"), lambda x, y, k: (x, y + k), lambda k: ("Хоёр цэг хамт дээшилсэн тул $y$-ийн өөрчлөлт хэвээр. Энэ мөр зөв.", "Both points move up together, so the change in $y$ is the same. This row is right.")),
    "x+": (lambda k: (f"Хоёр $x$ координатад {W(k, 'acc')} нэмэв", f"${k}$ is added to both $x$-coordinates"), lambda x, y, k: (x + k, y), lambda k: ("Хоёр цэг хамт зөөгдсөн тул $x$-ийн өөрчлөлт хэвээр.", "Both points move together, so the change in $x$ is the same.")),
    "x*": (lambda k: (f"Хоёр $x$ координатыг {W(k, 'ins')} үржүүлэв", f"Both $x$-coordinates are multiplied by ${k}$"), lambda x, y, k: (x * k, y), lambda k: (f"$x$-ийн өөрчлөлт ${k}$ дахин ихэссэн тул налалт {W(k, 'dat')} хуваагдана. Энэ мөр зөв.", f"The change in $x$ is ${k}$ times as large, so the slope is divided by ${k}$. This row is right.")),
    "y*": (lambda k: (f"Хоёр $y$ координатыг {W(k, 'ins')} үржүүлэв", f"Both $y$-coordinates are multiplied by ${k}$"), lambda x, y, k: (x, y * k), lambda k: (f"$y$-ийн өөрчлөлт ${k}$ дахин ихэссэн тул налалт ч {W(k, 'ins')} үржигдэнэ. Энэ мөр зөв.", f"The change in $y$ is ${k}$ times as large, so the slope is multiplied by ${k}$ too. This row is right.")),
    "xy*": (lambda k: (f"Дөрвөн координатыг бүгдийг нь {W(k, 'ins')} үржүүлэв", f"All four coordinates are multiplied by ${k}$"), lambda x, y, k: (x * k, y * k), lambda k: (f"Хоёр өөрчлөлт хоёулаа ${k}$ дахин ихэссэн тул харьцаа нь хэвээр. Энэ мөр зөв.", f"Both changes are ${k}$ times as large, so their ratio is the same. This row is right.")),
    "-y": (lambda k: ("Хоёр $y$ координатын тэмдгийг сольсон", "The signs of both $y$-coordinates are changed"), lambda x, y, k: (x, -y), lambda k: ("$y$-ийн өөрчлөлтийн тэмдэг солигдсон тул налалтын тэмдэг солигдоно. Энэ мөр зөв.", "The change in $y$ has the other sign, so the slope does too. This row is right.")),
    "swap": (lambda k: ("Цэг бүрийн $x$, $y$ координатын байрыг сольсон", "In each point $x$ and $y$ are swapped"), lambda x, y, k: (y, x), lambda k: ("Хоёр өөрчлөлтийн байр солигдсон тул налалт урвуу тоо болно. Энэ мөр зөв.", "The two changes are swapped, so the slope becomes its reciprocal. This row is right.")),
}


@A.kind("find-the-mistake", 3, [(6, [("y+", 5), ("x*", 2), ("swap", 0), ("-y", 0)], 2, 12), (4, [("xy*", 3), ("swap", 0), ("x+", 3), ("y*", 2)], 3, 7), (-2, [("xy*", 3), ("-y", 0), ("x*", 4), ("swap", 0)], 1, -6)])
def _(m, ops, bad, shown):
    pa, pb = (1, 3), (5, 3 + 4 * m)
    true = []
    for kd, k in ops:
        a, b = OPS[kd][1](*pa, k), OPS[kd][1](*pb, k)
        true.append(Q(b[1] - a[1], b[0] - a[0]))
    val = [Q(shown) if i + 1 == bad else t for i, t in enumerate(true)]
    good = true[bad - 1]
    assert good != shown
    T = [table(h, [[f"${i+1}$", OPS[kd][0](k)[j], n(v)] for i, ((kd, k), v) in enumerate(zip(ops, val))]) for j, h in enumerate((["Мөр", "Хоёр цэгт хийсэн өөрчлөлт", "Шинэ налалт"], ["Row", "What is done to both points", "New slope"]))]
    return P(f"$A$, $B$ цэгийг дайрсан шулууны налалт ${m}$. Мөр бүрд өөрчлөлтийг анхны хоёр цэгт хийнэ.{T[0]}Нэг мөрний шинэ налалт буруу. Тэр мөрийн дугаарыг бичээрэй.", f"The line through $A$ and $B$ has slope ${m}$. In every row the change is made to the two original points.{T[1]}The new slope is wrong in one row. Write the number of that row.",
             f"${bad}$", [(f"${i+1}$", "other-row", OPS[kd][2](k)) for i, (kd, k) in enumerate(ops) if i + 1 != bad],
             (f"${bad}$ дугаартай мөрөнд налалт ${rat(good)}$ болох ёстой, харин ${shown}$ гэж бичжээ. Бусад мөр зөв.", f"In row ${bad}$ the slope should be ${rat(good)}$, but ${shown}$ is written. The other rows are right."),
             ("Мөр бүрд хоёр зүйлийг асуугаарай: $y$-ийн өөрчлөлт яасан, $x$-ийн өөрчлөлт яасан бэ?", "In each row ask two things: what happens to the change in $y$, and to the change in $x$?"),
             [f"Ne({S(shown)}, {S(good)})"] + [f"Eq({S(v)}, {S(t)})" for i, (v, t) in enumerate(zip(val, true)) if i + 1 != bad])


@A.kind("multi-step", 3, [(24, 2, 3), (48, 3, 1), (40, 5, 2)])
def _(s, p, q):
    k = sp.sqrt(Q(s, p * q))
    assert k.is_Integer and k > 1
    a, b = q * k, p * k
    m = Q(p, q)
    kk = lambda v: "t" if v == 1 else f"{v}t"
    return P(f"Тэгш өнцөгтийн талууд координатын тэнхлэгүүдтэй параллель. Зүүн доод оройг баруун дээд оройтой холбосон диагоналийн налалт ${rat(m)}$, тэгш өнцөгтийн талбай ${s}$ см². Нэг нэгж нь $1$ см. Периметрийг олоорой.", f"The sides of a rectangle are parallel to the axes. The diagonal from its lower left corner to its upper right corner has slope ${rat(m)}$, and the area of the rectangle is ${s}$ cm². One unit is $1$ cm. Find the perimeter.",
             u(2 * (a + b), "см", "cm"), [(u(a + b, "см", "cm"), "halfway", ("Энэ нь зөвхөн хоёр талын нийлбэр.", "That is the sum of only two sides.")), (u(2 * (p + q), "см", "cm"), "arith", (f"Талуудыг ${q}$ ба ${p}$ гэж авбал талбай нь ${p*q}$ см² болно.", f"Sides ${q}$ and ${p}$ would give an area of ${p*q}$ cm².")), (u(2 * (p + q) * k * k, "см", "cm"), "arith", (f"Талбай ${k*k}$ дахин их бол тал бүр ${k}$ дахин л урт.", f"When the area is ${k*k}$ times as large, each side is only ${k}$ times as long.")), (u(2 * a + b, "см", "cm"), "arith", ("Нэг өндрийг орхигдуулжээ. Тэгш өнцөгт дөрвөн талтай.", "One height is left out. A rectangle has four sides."))],
             (f"Өндөр ба өргөний харьцаа ${p} : {q}$ тул талуудыг ${kk(p)}$ ба ${kk(q)}$ гэе. ${p*q}t^2 = {s}$, $t^2 = {k*k}$, $t = {k}$. Талууд ${b}$ см ба ${a}$ см, периметр $2 \\cdot ({b} + {a}) = {2*(a+b)}$ см.", f"The height and the width are in the ratio ${p} : {q}$, so let the sides be ${kk(p)}$ and ${kk(q)}$. Then ${p*q}t^2 = {s}$, $t^2 = {k*k}$ and $t = {k}$. The sides are ${b}$ cm and ${a}$ cm, and the perimeter is $2 \\cdot ({b} + {a}) = {2*(a+b)}$ cm."),
             ("Диагоналийн налалт нь тэгш өнцөгтийн өндрийг өргөнд нь хуваасан тоо.", "The slope of the diagonal is the height of the rectangle divided by its width."),
             [f"Eq({a}*{b}, {s})", f"Eq(Rational({b}, {a}), {S(m)})", f"Eq(2*({a}+{b}), {2*(a+b)})"])


@A.kind("reverse", 3, [(1, 3, 7, Q(1, 2), Q(3, 2)), (-2, 4, 3, -2, Q(-3, 5)), (2, -1, 11, Q(-1, 3), Q(2, 3))])
def _(x1, y1, x2, lo, hi):
    lo, hi, dx = Q(lo), Q(hi), x2 - x1
    a, b = lo * dx + y1, hi * dx + y1
    ys = [y for y in range(-50, 50) if lo < Q(y - y1, dx) < hi]
    k = len(ys)
    assert a.q == b.q == 1 and k == b - a - 1
    assert sum(1 for t in range(-9, 9) if lo < t < hi) == 1
    fr = F(f"y {sg(-y1)}", dx)
    return P(f"$A{pt(x1, y1)}$ ба $B({x2},\\ y)$ цэг өгчээ. $y$ нь бүхэл тоо, $AB$ шулууны налалт $m$ нь ${rat(lo)} < m < {rat(hi)}$ нөхцөлийг хангана. Ийм хэдэн $y$ байх вэ?", f"The points are $A{pt(x1, y1)}$ and $B({x2},\\ y)$. Here $y$ is an integer, and the slope $m$ of line $AB$ satisfies ${rat(lo)} < m < {rat(hi)}$. How many such $y$ are there?",
             n(k), [(n(k + 2), "count-off", ("Хоёр захын утгыг бас тоолжээ. Тэнд налалт яг захын тоотой тэнцэнэ.", "Both end values were counted. There the slope equals an end number exactly.")), (n(k + 1), "count-off", ("Захын нэг утгыг оруулж тоолжээ. Хоёр захыг хоёуланг нь оруулахгүй.", "One end value was counted. Both ends must be left out.")), ("$1$", "arith", ("Бүхэл тоо байх ёстой нь $y$, налалт биш.", "It is $y$ that must be an integer, not the slope."))],
             (f"$m = {fr}$. ${rat(lo)} < {fr} < {rat(hi)}$ тул ${lo*dx} < y {sg(-y1)} < {hi*dx}$, эндээс ${a} < y < {b}$. Ийм бүхэл тоо ${k}$ бий.", f"$m = {fr}$. From ${rat(lo)} < {fr} < {rat(hi)}$ we get ${lo*dx} < y {sg(-y1)} < {hi*dx}$, so ${a} < y < {b}$. There are ${k}$ such integers."),
             ("Налалтыг $y$-ээр илэрхийлээд давхар тэнцэтгэл бишийг $y$-ийн хувьд бодоорой.", "Write the slope in terms of $y$ and solve the double inequality for $y$."),
             [f"Eq({' + '.join('1' for _ in ys)}, {k})", f"{S(lo)} < {S(Q(ys[0] - y1, dx))}", f"{S(Q(ys[-1] - y1, dx))} < {S(hi)}", f"Eq({S(lo)}, {S(Q(ys[0] - 1 - y1, dx))})", f"Eq({S(hi)}, {S(Q(ys[-1] + 1 - y1, dx))})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Налалт бол нэгжтэй хурд", "Slope as a rate with a unit"),
         ("Налалт бол өөрчлөлтийн хурд. Хурд бүр хоёр хэмжигдэхүүний нэгжээс бүтсэн өөрийн нэгжтэй.", "A slope is a rate of change. Every rate has a unit built from the units of the two quantities."),
         ("Өөрчлөлтийн хурдыг график, хүснэгтээс нэгжтэй нь уншиж, хувиргаж, харьцуулах.", "Read rates of change with their units from graphs and tables, convert them and compare them."),
         ("Дундаж хурд нь гаралтын өөрчлөлтийг оролтын өөрчлөлтөд хуваасан тоо. Энэ тоо тогтмол бол хамаарал шугаман.", "An average rate is the change in the output divided by the change in the input. If it is constant, the relation is linear."))

UN = [([("₮", "кг", "₮/кг", "₮", "kg", "₮/kg"), ("км", "цаг", "км/цаг", "km", "hour", "km/hour"), ("минут", "км", "км/минут", "minute", "km", "km/minute"), ("литр", "минут", "литр/минут", "litre", "minute", "litre/minute")], 3),
      ([("см", "хоног", "см/хоног", "cm", "day", "cm/day"), ("литр", "км", "км/литр", "litre", "km", "km/litre"), ("г", "см³", "г/см³", "g", "cm³", "g/cm³"), ("₮", "цаг", "₮/цаг", "₮", "hour", "₮/hour")], 2),
      ([("м", "секунд", "м/секунд", "m", "second", "m/second"), ("°C", "цаг", "°C/цаг", "°C", "hour", "°C/hour"), ("кг", "хайрцаг", "кг/хайрцаг", "kg", "box", "kg/box"), ("цаг", "хуудас", "хуудас/цаг", "hour", "page", "page/hour")], 4)]


@B.kind("find-the-mistake", 1, [0, 1, 2])
def _(i):
    R, bad = UN[i]
    for j, r in enumerate(R):
        assert (r[2] == f"{r[0]}/{r[1]}") == (r[5] == f"{r[3]}/{r[4]}") == (j + 1 != bad)
    b = R[bad - 1]
    T = [table(h, [[f"${j+1}$", *r[3 * k:3 * k + 3]] for j, r in enumerate(R)]) for k, h in enumerate((["График", "Босоо", "Хэвтээ", "Налалт"], ["Graph", "Vertical", "Horizontal", "Slope"]))]
    return P(f"Хүснэгтэд дөрвөн графикийн босоо, хэвтээ тэнхлэгийн нэгж ба налалтын нэгжийг бичжээ.{T[0]}Нэг графикийн налалтын нэгж буруу. Тэр графикийн дугаарыг бичээрэй.", f"The table gives the units on the vertical and horizontal axes of four graphs and the unit of the slope.{T[1]}The unit of the slope is wrong for one graph. Write the number of that graph.",
             f"${bad}$", [(f"${j+1}$", "other-row", ("Энд босоо нэгжийг хэвтээ нэгжид хуваасан нь зөв.", "Here the vertical unit is divided by the horizontal one, which is right.")) for j in range(4) if j + 1 != bad],
             (f"${bad}$ дугаартай графикийн босоо тэнхлэг {b[0]}, хэвтээ тэнхлэг {b[1]} тул налалтын нэгж {b[0]}/{b[1]} байна.", f"In graph ${bad}$ the vertical unit is {b[3]} and the horizontal unit is {b[4]}, so the unit of the slope is {b[3]}/{b[4]}."),
             ("Налалтын хүртвэрт ямар тэнхлэгийн өөрчлөлт байдгийг санаарай.", "Remember the axis whose change stands on top in a slope."),
             None)


@B.kind("figure", 2, [("Гүйгч", "A runner", 6, 10), ("Явган хүн", "A walker", 12, 5), ("Дугуйчин", "A cyclist", 4, 15)])
def _(wm, we, p, X):
    v = Q(60, p)
    assert v == X
    xs = 1 if X <= 10 else 3
    return P(f"{wm} жигд хурдтай явна. Графикийн хэвтээ тэнхлэгт явсан зам (км), босоо тэнхлэгт хугацаа (минут) байна. Хурдыг км/ц нэгжээр олоорой.", f"{we} moves at a steady speed. The horizontal axis of the graph is the distance (km) and the vertical axis is the time (minutes). Find the speed in km/h.",
             u(v, "км/ц", "km/h"), [(u(p, "км/ц", "km/h"), "run-over-rise", (f"${p}$ бол графикийн налалт, нэгж нь минут/км. Хурдны нэгж км/ц байх ёстой.", f"${p}$ is the slope of the graph and its unit is minutes per km. A speed here must be in km/h.")), (u(rat(Q(1, p)), "км/ц", "km/h"), "halfway", ("Энэ нь нэг минутад явах километр. Нэг цагийнхыг олоорой.", "That is the distance in one minute. Find the distance in one hour.")), (u(60 * p, "км/ц", "km/h"), "arith", ("$60$-ыг налалтаар үржүүлжээ. Нэг километрт олон минут зарцуулах тусам хурд бага.", "$60$ was multiplied by the slope. The more minutes one kilometre takes, the lower the speed."))],
             (f"График $({X},\\ 60)$ цэгийг дайрна: $60$ минутад, өөрөөр хэлбэл $1$ цагт ${X}$ км явжээ. Хурд ${v}$ км/ц.", f"The graph passes through $({X},\\ 60)$: in $60$ minutes, which is $1$ hour, the distance is ${X}$ km. The speed is ${v}$ km/h."),
             ("$1$ цаг нь $60$ минут. Энэ хугацаанд явсан замыг графикаас олоорой.", "$1$ hour is $60$ minutes. Find the distance for that time on the graph."),
             [f"Eq(60/Rational({p}), {v})", f"Eq({p}*{X}, 60)"],
             fig=tuple(plane(x=(0, X), y=(0, 60), xStep=xs, yStep=10, data=True, xLabel=a, yLabel=b, lines=[(p, 0)]) for a, b in (("км", "минут"), ("km", "minutes"))))


@B.kind("figure", 2, [(4, 40, 10, 220, 20), (5, 100, 9, 300, 50), (6, 90, 12, 300, 30)])
def _(t1, v1, t2, v2, ys):
    a, ab = Q(v1, t1), Q(v2 - v1, t2 - t1)
    b = ab - a
    r = v2 / b
    assert r.q == 1 and b > 0
    path = [(0, 0), (t1, v1), (t2, v2)]
    return P(f"Хоосон савыг эхлээд зөвхөн $A$ крантаар, дараа нь $A$, $B$ хоёр крантаар зэрэг дүүргэв. График савны усны хэмжээг харуулна. Крант бүрийн хурд тогтмол. Зөвхөн $B$ крантаар хоосон саванд ${v2}$ литр ус хийхэд хэдэн минут орох вэ?", f"An empty tank was filled first by tap $A$ alone and then by taps $A$ and $B$ together. The graph shows the water in the tank. Each tap runs at a constant rate. How many minutes would tap $B$ alone need to put ${v2}$ litres into the empty tank?",
             u(r, "минут", "minutes"), [(u(rat(v2 / ab), "минут", "minutes"), "halfway", ("Хоёр дахь хэсгийн налалт бол хоёр крантын нийлсэн хурд.", "The slope of the second part is the rate of both taps together.")), (u(rat(v2 / a), "минут", "minutes"), "arith", ("Энэ нь $A$ крантын хурдаар бодсон хугацаа.", "That is the time at the rate of tap $A$.")), (u(rat((v2 - v1) / b), "минут", "minutes"), "arith", (f"Зөвхөн сүүлийн ${v2 - v1}$ литрийг тооцжээ. Савыг хоосноос нь дүүргэнэ.", f"That counts only the last ${v2 - v1}$ litres. The tank is to be filled from empty."))],
             (f"$A$: ${v1} : {t1} = {a}$ л/мин. Хамтдаа: $({v2} - {v1}) : ({t2} - {t1}) = {ab}$ л/мин. $B$: ${ab} - {a} = {b}$ л/мин. Хугацаа ${v2} : {b} = {r}$ минут.", f"$A$: ${v1} : {t1} = {a}$ l/min. Together: $({v2} - {v1}) : ({t2} - {t1}) = {ab}$ l/min. $B$: ${ab} - {a} = {b}$ l/min. The time is ${v2} : {b} = {r}$ minutes."),
             ("Графикийн хоёр хэсгийн налалтыг тус тусад нь олоорой. Хоёр дахь нь юуны хурд вэ?", "Find the slopes of the two parts of the graph. What rate is the second one?"),
             [f"Eq((Rational({v2 - v1}, {t2 - t1}) - Rational({v1}, {t1}))*{r}, {v2})"],
             fig=tuple(plane(x=(0, t2), y=(0, v2), xStep=1, yStep=ys, data=True, xLabel=p, yLabel=q, paths=[path], points=path[1:]) for p, q in (("минут", "литр"), ("minutes", "litres"))))


@B.kind("multi-step", 2, [([1, 4, 9, 11], 6, 1, 14, 120), ([2, 5, 7, 13], 8, 0, 21, 340), ([3, 7, 12, 15], 5, 2, 18, 205)])
def _(d, r, j, ex, s):
    v = [s]
    for i in range(3):
        v.append(v[-1] + r * (d[i + 1] - d[i]) + (ex if i == j else 0))
    use, dd = [v[i + 1] - v[i] for i in range(3)], [d[i + 1] - d[i] for i in range(3)]
    k = use[j]
    T = [table([h[0], *[f"${x}$" for x in d]], [[h[1], *[f"${x}$" for x in v]]]) for h in (("Өдөр", "кВт·ц"), ("Day", "kWh"))]
    av = ", ".join(f"${use[i]} : {dd[i]} = {rat(Q(use[i], dd[i]))}$" for i in range(3))
    return P(f"Айлын цахилгааны тоолуурын заалтыг сарын дөрвөн өдөр ижил цагт тэмдэглэжээ.{T[0]}Айл өдөр бүр ижил хэмжээний цахилгаан хэрэглэдэг. Харин дараалсан хоёр тэмдэглэлийн хоорондох нэг хугацаанд нэмэлт халаагуур залгажээ. Халаагуур нийт хэдэн кВт·ц хэрэглэсэн бэ?", f"The reading of a home's electricity meter was written down at the same hour on four days of a month.{T[1]}The home uses the same amount every day. But in one of the periods between two readings in a row an extra heater was also on. How many kWh did the heater use in all?",
             u(ex, "кВт·ц", "kWh"), [(u(k, "кВт·ц", "kWh"), "halfway", ("Энэ нь тэр хугацааны нийт хэрэглээ. Ердийн хэрэглээг хасаарай.", "That is all the electricity used in that period. Take away the usual use.")), (u(k - r, "кВт·ц", "kWh"), "arith", ("Ердийн хэрэглээг зөвхөн нэг өдрийнхөөр хасжээ.", "The usual use was taken away for one day only.")), (u(max(use) - min(use), "кВт·ц", "kWh"), "arith", ("Хугацаа бүрийн өдрийн тоо өөр тул хэрэглээг шууд хасаж болохгүй.", "The periods have different numbers of days, so their totals cannot simply be subtracted."))],
             (f"Нэг өдөрт ногдох нь: {av}. Ердийн хэрэглээ өдөрт ${r}$ кВт·ц. Халаагуур ${k} - {r} \\cdot {dd[j]} = {ex}$ кВт·ц хэрэглэжээ.", f"The averages for one day are {av}. The usual use is ${r}$ kWh a day. The heater used ${k} - {r} \\cdot {dd[j]} = {ex}$ kWh."),
             ("Хугацаа бүрд нэг өдөрт дунджаар хэдэн кВт·ц ногдохыг харьцуулаарай.", "For each period find the average number of kWh a day and compare."),
             [f"Eq({v[j+1]} - {v[j]} - {r}*({d[j+1]} - {d[j]}), {ex})"] + [f"Eq(Rational({use[i]}, {dd[i]}), {r})" for i in range(3) if i != j])


def smooth(K, parts=10):
    """A rising graph through the knots without overshoot (monotone cubic)."""
    s = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(K, K[1:])]
    t = [s[0] * .7] + [2 * a * b / (a + b) for a, b in zip(s, s[1:])] + [s[-1] * .7]
    out = [K[0]]
    for i, (a, b) in enumerate(zip(K, K[1:])):
        h = b[0] - a[0]
        for j in range(1, parts + 1):
            z = j / parts
            y = a[1] * (1 + 2 * z) * (1 - z) ** 2 + h * t[i] * z * (1 - z) ** 2 + b[1] * z * z * (3 - 2 * z) + h * t[i + 1] * z * z * (z - 1)
            out.append((round(a[0] + h * z, 4), round(y, 4)))
    return out


@B.kind("figure", 3, [([1, 2, 5, 11, 13], 14), ([2, 5, 13, 16, 17], 18), ([1, 8, 11, 13, 14], 14)])
def _(h, top):
    df = [b - a for a, b in zip(h, h[1:])]
    k = max(df)
    j = df.index(k)
    assert df.count(k) == 1
    K = [(2 * i, v) for i, v in enumerate(h)]
    r = Q(k, 2)
    un = ("см/хоног", "cm/day")
    ls = ", ".join(f"${x}$" for x in df)
    return P("График ургамлын өндрийг $8$ хоногийн турш харуулна. Энэ хугацааг $2$ хоногоор дөрвөн тэнцүү хэсэгт хуваав. Өсөлтийн дундаж хурд хамгийн их байсан хэсэгт энэ хурд хэд байсан бэ?", "The graph shows the height of a plant over $8$ days. This time is cut into four equal parts of $2$ days. In one part the average rate of growth was greatest. What was that rate?",
             u(dec(r), *un), [(u(k, *un), "halfway", ("Энэ нь хоёр хоногийн өсөлт. Нэг хоногт ногдохыг олоорой.", "That is the growth in two days. Find it for one day.")), (u(rat(Q(h[-1] - h[0], 8)), *un), "arith", ("Энэ нь бүх $8$ хоногийн дундаж хурд.", "That is the average rate over all $8$ days.")), (u(rat(Q(h[j + 1], 2 * j + 2)), *un), "arith", ("Тэр үеийн өндрийг өнгөрсөн хоногт хуваажээ. Өндрийн өөрчлөлтийг хугацааны өөрчлөлтөд хуваана.", "The height at that time was divided by the days gone. Divide the change in height by the change in time.")), (u(rat(Q(sorted(df)[-2], 2)), *un), "arith", ("Энэ нь хурдаараа хоёрдугаарт орох хэсэг.", "That is the part with the second greatest rate."))],
             (f"Хоёр хоног тутмын өсөлт: {ls} см. Хамгийн их нь ${k}$ см, нэг хоногт ${k} : 2 = {dec(r)}$ см.", f"The growth in each two days is {ls} cm. The greatest is ${k}$ cm, and for one day that is ${k} : 2 = {dec(r)}$ cm."),
             ("Тэмдэглэсэн цэгүүдийн өндрийг уншиж, зэргэлдээ цэгүүдийн зөрүүг олоорой.", "Read the heights at the marked points and find the differences between neighbours."),
             [f"Eq(Max({', '.join(str(x) for x in df)})/2, {S(r)})", f"Eq({h[j+1]} - {h[j]}, {k})"],
             fig=tuple(plane(x=(0, 8), y=(0, top), xStep=1, yStep=1, data=True, xLabel=a, yLabel=b, paths=[smooth(K)], points=K) for a, b in (("хоног", "см"), ("days", "cm"))))


@B.kind("compare", 2, [([1, 3, 4, 8], 2, 3, 5, 3, (2, 6, 8, 12), 0), ([2, 3, 7, 9], -3, 30, 26, -4, (24, 20, 14, 8), 2), ([1, 5, 7, 13], Q(1, 2), Q(7, 2), 4, 3, (5, 9, 10, 12), 1)])
def _(xs, m, b, s, g, third, place):
    m, b = Q(m), Q(b)
    good, trap = [m * x + b for x in xs], [s + g * i for i in range(4)]
    islin = lambda v: len({(Q(v[i + 1]) - v[i]) / (xs[i + 1] - xs[i]) for i in range(3)}) == 1
    assert islin(good) and not islin(trap) and not islin(third)
    cols = [trap, list(third)]
    cols.insert(place, good)
    T = table(["$x$", "$f(x)$", "$g(x)$", "$h(x)$"], [[f"${x}$", *[n(c[i]) for c in cols]] for i, x in enumerate(xs)])
    L = "fgh"[place]
    rates = ", ".join(f"${F(f'{rat(good[i+1])} - {rat(good[i])}', f'{xs[i+1]} - {xs[i]}')} = {rat(m)}$" for i in range(3))
    end = f"$b = {rat(good[0])} - {par(m)} \\cdot {xs[0]} = {rat(b)}$"
    return P(f"$f$, $g$, $h$ гурван функцийн зөвхөн нэг нь шугаман.{T}Тэр функцийг олоод томьёог нь $y = mx + b$ хэлбэрээр бичээрэй.", f"Only one of the three functions $f$, $g$, $h$ is linear.{T}Find it and write its formula in the form $y = mx + b$.",
             Y(m, b), [(Y(g, s - g * xs[0]), "arith", ("Энэ баганад $y$ ижил тоогоор өөрчлөгдөнө, гэвч $x$-ийн алхмууд тэнцүү биш.", "In that column $y$ changes by the same number, but the steps of $x$ are not equal.")), (Y(m, good[0]), "b-wrong", (f"Хүснэгтийн эхний утгыг $b$ гэж авчээ. Тэнд $x = {xs[0]}$, $0$ биш.", f"The first value in the table was taken for $b$. But there $x = {xs[0]}$, not $0$.")), (Y(-m, good[0] + m * xs[0]), "slope-sign")],
             (f"${L}$ баганад {rates}. Хурд тогтмол тул налалт ${rat(m)}$. {end}.", f"In column ${L}$, {rates}. The rate is constant, so the slope is ${rat(m)}$. {end}."),
             ("Мөр хооронд $x$ хэдээр ихсэж байгааг эхлээд хараарай.", "First look at how much $x$ grows from row to row."),
             [f"Eq({S(m)}*{x} + {S(b)}, {S(y)})" for x, y in zip(xs, good)])


@B.kind("figure", 2, [(8, 5, 40), (10, 6, 30), (10, 8, 40)])
def _(p, q, L):
    a, b = Q(100 * L, p), Q(100 * L, q)
    r = b - a
    assert a.q == b.q == 1
    return P(f"Графикийн хэвтээ тэнхлэгт $a$, $b$ хоёр машины явсан зам (км), босоо тэнхлэгт зарцуулсан шатахуун (литр) байна. Машин бүр шатахууныг жигд зарцуулна. ${L}$ литр шатахуунаар $b$ машин $a$ машинаас хэдэн километр илүү явах вэ?", f"The horizontal axis of the graph is the distance (km) and the vertical axis is the fuel used (litres) for two cars, $a$ and $b$. Each uses fuel at a steady rate. On ${L}$ litres, how many kilometres farther does car $b$ go than car $a$?",
             u(r, "км", "km"), [(u(b, "км", "km"), "halfway", ("Энэ нь $b$ машины явах зам.", "That is how far car $b$ goes.")), (u(a, "км", "km"), "halfway", ("Энэ нь $a$ машины явах зам.", "That is how far car $a$ goes.")), (u(rat(Q(100 * L, p - q)), "км", "km"), "arith", ("Хоёр зарцуулалтын зөрүүд хуваажээ. Машин бүрийн замыг тусад нь олоорой.", "That divides by the difference of the two rates. Find the distance of each car separately.")), (u(L * (p - q), "км", "km"), "arith", ("Литрийг зарцуулалтын зөрүүгээр үржүүлжээ.", "The litres were multiplied by the difference of the rates."))],
             (f"$100$ км-т $a$ машин ${p}$ л, $b$ машин ${q}$ л зарцуулна. $a$: ${L} : {p} \\cdot 100 = {a}$ км. $b$: ${L} : {q} \\cdot 100 = {b}$ км. Зөрүү ${r}$ км.", f"For $100$ km car $a$ uses ${p}$ l and car $b$ uses ${q}$ l. $a$: ${L} : {p} \\cdot 100 = {a}$ km. $b$: ${L} : {q} \\cdot 100 = {b}$ km. The difference is ${r}$ km."),
             ("Машин бүр $100$ км-т хэдэн литр зарцуулахыг графикаас уншаарай.", "Read from the graph how many litres each car uses for $100$ km."),
             [f"Eq({r}, {L}/Rational({q}, 100) - {L}/Rational({p}, 100))"],
             fig=tuple(plane(x=(0, 100), y=(0, 10), xStep=20, yStep=1, data=True, xLabel=s, yLabel=t, lines=[(Q(p, 100), 0, "a"), (Q(q, 100), 0, "b")]) for s, t in (("км", "литр"), ("km", "litres"))))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("y = kx + b ба түүний k, b", "The form y = mx + b and its m and b"),
         ("$k$ нь налалт, $b$ нь $x = 0$ үеийн $y$-ийн утга.", "$m$ is the slope, and $b$ is the value of $y$ at $x = 0$."),
         ("Шулууны тэгшитгэлийг дүрс, графикаас гаргаж, $k$, $b$-г тоо болгож ашиглах.", "Get the equation of a line from a shape or a graph, and work with $m$ and $b$ as numbers."),
         ("$y = kx + b$: $b$-ээс эхэлж, $x$ нэгээр ихсэх бүрд $k$-аар өөрчлөгдөнө.", "$y = mx + b$: start at $b$ and change by $m$ every time $x$ grows by one."))


def chain(k):
    """Three regular k-gons in a row, neighbours sharing one side; the ends of the labelled side."""
    s3 = 3 ** .5
    if k == 3:
        h = s3 / 2
        polys = [[(i / 2, h * (i % 2)), (i / 2 + 1, h * (i % 2)), (i / 2 + .5, h * (1 - i % 2))] for i in range(3)]
        side = ("p0_0", "p0_1")
    elif k == 4:
        polys = [[(i, 0), (i + 1, 0), (i + 1, 1), (i, 1)] for i in range(3)]
        side = ("p0_0", "p0_1")
    else:
        polys = [[(i * s3 + math.cos(math.radians(30 + 60 * j)), math.sin(math.radians(30 + 60 * j))) for j in range(6)] for i in range(3)]
        side = ("p0_2", "p0_3")
    pts = {f"p{i}_{j}": p for i, q in enumerate(polys) for j, p in enumerate(q)}
    return pts, [polygon(*[f"p{i}_{j}" for j in range(k)]) for i in range(3)], side


@C.kind("figure", 2, [(6, 2, "зөв зургаан өнцөгт", "regular hexagons"), (3, 4, "зөв гурвалжин", "equilateral triangles"), (4, 5, "квадрат", "squares")])
def _(k, s, mn, en):
    m, b = (k - 2) * s, 2 * s
    pts, objs, side = chain(k)
    fg = tuple(geo_fig(pts, [*objs, seg(*side, f"{s} {t}")], height=130) for t in ("см", "cm"))
    assert all(x * k * s - 2 * s * (x - 1) == m * x + b for x in range(1, 9))
    return P(f"Тал нь ${s}$ см {mn} эгнэж, хөрш хоёр нь нэг талаараа нийлнэ. Зурагт $3$ дүрсээс бүтсэн эгнээ байна. $x$ дүрсээс бүтсэн эгнээний периметр $y$ см. $y$-г $x$-ээр илэрхийлж $y = mx + b$ хэлбэрээр бичээрэй.", f"Equal {en} with side ${s}$ cm stand in a row, and neighbours share one side. The figure shows a row of $3$ shapes. A row of $x$ shapes has perimeter $y$ cm. Express $y$ in terms of $x$ in the form $y = mx + b$.",
             Y(m, b), [(Y(k * s, 0), "arith", ("Хоорондын нийлсэн талууд периметрт орохгүй.", "The shared sides inside are not part of the perimeter.")), (Y((k - 1) * s, s), "arith", ("Нийлсэн тал бүрийг нэг удаа хасжээ. Тэр тал хоёр дүрсэд хоёуланд нь тоологдсон.", "Each shared side was taken away once. It was counted in both shapes.")), (Y(m, 0), "start-ignored", ("Эгнээний хоёр захын талыг тооцоогүй байна.", "The sides at the two ends of the row are left out."))],
             (f"$x$ дүрсийн бүх талын нийлбэр ${k*s}x$ см. Тэд $x - 1$ газар нийлэх ба нийлсэн газар бүрд $2 \\cdot {s} = {2*s}$ см хасагдана. $y = {k*s}x - {2*s}(x - 1) = {lin(m, b)}$.", f"All sides of $x$ shapes add up to ${k*s}x$ cm. The shapes join in $x - 1$ places, and each join takes away $2 \\cdot {s} = {2*s}$ cm. $y = {k*s}x - {2*s}(x - 1) = {lin(m, b)}$."),
             ("Эгнээний захад нэг дүрс нэмэхэд периметр хэдээр ихсэх вэ?", "By how much does the perimeter grow when one more shape is put at the end?"),
             [f"Eq({k*s}*{x} - {2*s}*({x} - 1), {m}*{x} + {b})" for x in (1, 3, 10)], fig=fg)


@C.kind("figure", 2, [(Q(2, 3), (3, 1), 6, (2, 12), (0, 8)), (Q(-3, 2), (3, 7), 5, (1, 8), (0, 10)), (Q(-1, 2), (-7, 4), -3, (-10, -1), (0, 7))])
def _(m, p, k, x, y):
    b = p[1] - m * p[0]
    v = m * k + b
    assert v.q == 1 and y[0] < v < y[1]
    km = f"{k}m + b"
    return P(f"Зурагт $y = mx + b$ шулууны нэг хэсэг байна. Зурагт $x = 0$ үеийн цэг ороогүй. ${km}$ илэрхийллийн утгыг олоорой.", f"The figure shows a part of the line $y = mx + b$. The value $x = 0$ is not in the figure. Find the value of the expression ${km}$.",
             n(v), [(n(m * k), "start-ignored", (f"Энэ нь ${k}m$. $b$-г нэмээрэй.", f"That is ${k}m$. Add $b$.")), (n(m * x[0] + b), "axes-swapped", ("Энэ нь зургийн зүүн захын утга. Тэнд $x$ нь $0$ биш.", "That is the value at the left edge of the figure. There $x$ is not $0$.")), (n(b), "halfway", ("Энэ нь зөвхөн $b$.", "That is $b$ alone.")), (n(-m * k + b), "slope-sign")],
             (f"$x = {k}$ үед $y = m \\cdot {par(k)} + b = {km}$. Графикаас $x = {k}$ үед $y = {v}$. Иймд ${km} = {v}$.", f"At $x = {k}$, $y = m \\cdot {par(k)} + b = {km}$. On the graph $y = {v}$ at $x = {k}$. So ${km} = {v}$."),
             ("$m$ ба $b$-г тус тусад нь олох шаардлагагүй. Илэрхийллийг $mx + b$-тэй зэрэгцүүлээрэй: $x$ хэд вэ?", "There is no need to find $m$ and $b$ separately. Put the expression next to $mx + b$: what is $x$?"),
             [f"Eq({k}*{S(m)} + ({S(b)}), {v})", f"Eq({p[1]}, {S(m)}*({p[0]}) + ({S(b)}))"],
             fig=plane(x=x, y=y, data=True, xLabel="x", yLabel="y", lines=[(m, b)]))


DUAL = [((2, 3), {"A": (-1, 5), "B": (3, 0), "C": (1, 1), "D": (2, 3), "E": (2, -1), "F": (-1, 2)}, ["BDF", "ACD", "AC"]),
        ((-1, 2), {"A": (3, 1), "B": (-1, 1), "C": (1, 3), "D": (-1, 2), "E": (-2, 0), "F": (1, -1)}, ["ADF", "BCF", "CE"]),
        ((3, -2), {"A": (1, -1), "B": (0, -2), "C": (3, -2), "D": (-1, 1), "E": (-2, 0), "F": (1, -5)}, ["ACE", "BDE", "BF"])]


@C.kind("figure", 3, [0, 1, 2])
def _(i):
    (x0, y0), L, wr = DUAL[i]
    good = [k for k, (m, b) in L.items() if m * x0 + b == y0]
    f = lambda s: "$" + "$, $".join(s) + "$"
    assert "".join(good) not in wr and len(good) == 3, good

    def why(s):
        k = next((k for k in s if k not in good), None)
        if k is None:
            return ("Зарим үсэг дутуу байна. Цэг бүрийг шалгаарай.", "Some letters are missing. Test every point.")
        v = L[k][0] * x0 + L[k][1]
        return (f"${k}$ цэг {Y(*L[k])} шулууныг заана. $x = {x0}$ үед $y = {v}$ тул $P$-г дайрахгүй.", f"Point ${k}$ stands for the line {Y(*L[k])}. At $x = {x0}$ it gives $y = {v}$, so it misses $P$.")
    calc = " ".join(f"${k}$: ${L[k][0]} \\cdot {par(x0)} {sg(L[k][1])} = {L[k][0]*x0 + L[k][1]}$." for k in L)
    return P(f"Зургийн хэвтээ тэнхлэгт $m$, босоо тэнхлэгт $b$ байна. Зургийн цэг бүр нэг $y = mx + b$ шулууныг заана. Жишээлбэл $(2,\\ 5)$ цэг $y = 2x + 5$ шулууныг заана. $P{pt(x0, y0)}$ цэгийг дайрах шулууныг заасан бүх цэгийн үсгийг бичээрэй.", f"In the figure the horizontal axis is $m$ and the vertical axis is $b$. Each point in the figure stands for one line $y = mx + b$. For example, the point $(2,\\ 5)$ would stand for the line $y = 2x + 5$. Write the letters of all the points whose lines pass through $P{pt(x0, y0)}$.",
             f(good), [(f(s), "arith", why(s)) for s in wr],
             (f"$x = {x0}$ үед $mx + b$ нь ${y0}$ байх ёстой. {calc}", f"At $x = {x0}$ the value $mx + b$ must be ${y0}$. {calc}"),
             (f"Цэг бүрийн $m$ ба $b$-г уншаад, $x = {x0}$ үед $y$ хэд болохыг тооцоорой.", f"Read $m$ and $b$ for each point and work out $y$ at $x = {x0}$."),
             [f"Eq({L[k][0]}*({x0}) + ({L[k][1]}), {y0})" for k in good] + [f"Ne({L[k][0]}*({x0}) + ({L[k][1]}), {y0})" for k in L if k not in good],
             fig=tuple(plane(x=(-4, 4), y=(-6, 6), xLabel=t, yLabel="b", points=[(*p, k) for k, p in L.items()]) for t in ("k ", "m ")))


@C.kind("figure", 2, [((2, -1), (-1, 3)), ((Q(1, 2), 1), (Q(3, 2), -4)), ((-2, 3), (-1, -4))])
def _(f, g):
    (a, b), (c, d) = f, g
    m, k = Q(a) + c, Q(b) + d
    return P("Зурагт $f$ ба $g$ шугаман функцийн график байна. $h(x) = f(x) + g(x)$ бас шугаман функц. $h$-ийн томьёог $y = mx + b$ хэлбэрээр бичээрэй.", "The figure shows the graphs of the linear functions $f$ and $g$. The function $h(x) = f(x) + g(x)$ is linear too. Write the formula of $h$ in the form $y = mx + b$.",
             Y(m, k), [(Y(m, b), "b-wrong", ("Налалтуудыг нэмсэн ч $b$-г зөвхөн $f$-ээс авчээ.", "The slopes were added, but $b$ was taken from $f$ only.")), (Y(Q(a) - c, Q(b) - d), "arith", ("Энэ нь $f(x) - g(x)$.", "That is $f(x) - g(x)$.")), (Y(m / 2, k / 2), "arith", ("Энэ нь хоёр графикийн яг дундуур явах шулуун. Утгуудыг нэмэх хэрэгтэй.", "That is the line halfway between the two graphs. The values must be added."))],
             (f"$f(x) = {lin(*f)}$, $g(x) = {lin(*g)}$. Налалт ${rat(a)} + {par(c)} = {rat(m)}$, $b = {rat(b)} + {par(d)} = {rat(k)}$. $h(x) = {lin(m, k)}$.", f"$f(x) = {lin(*f)}$ and $g(x) = {lin(*g)}$. The slope is ${rat(a)} + {par(c)} = {rat(m)}$, and $b = {rat(b)} + {par(d)} = {rat(k)}$. $h(x) = {lin(m, k)}$."),
             ("$x$ нэгээр ихсэхэд $f$ ба $g$ тус бүр хэдээр өөрчлөгдөх вэ? Нийлбэр нь хэдээр өөрчлөгдөх вэ?", "When $x$ grows by one, how do $f$ and $g$ change? How does their sum change?"),
             [f"Eq({S(a)}*{t} + {S(b)} + {S(c)}*{t} + ({S(d)}), {S(m)}*{t} + ({S(k)}))" for t in (0, 2, 5)],
             fig=plane(lines=[(*f, "f"), (*g, "g")]))


@C.kind("figure", 2, [(2, 20, 30), (1, -30, 75), (3, 0, 35)])
def _(k, c, x0):
    m, b = -(k + 1), 180 - c
    y0, z = m * x0 + b, k * x0 + c
    assert x0 + y0 + z == 180 and min(y0, z) > 0
    sn = lambda t: math.sin(math.radians(t))
    ac = 8 * sn(y0) / sn(z)
    pts = {"A": (0, 0), "B": (8, 0), "C": (ac * math.cos(math.radians(x0)), ac * sn(x0))}
    pts["n"] = (pts["C"][0], pts["C"][1] + .55)
    t3 = lin(k, c)
    fg = geo_fig(pts, [polygon("A", "B", "C"), ang("A", "B", "C", "x°"), ang("B", "C", "A", "y°"), ang("C", "A", "B"), note("n", f"({t3})°".replace("-", "−") if c else f"{t3}°", color="accent")], height=190)
    return P("Гурвалжны гурван өнцгийг градусаар зурагт өгчээ. $y$-г $x$-ээр илэрхийлж $y = mx + b$ хэлбэрээр бичээрэй.", "The figure gives the three angles of a triangle in degrees. Express $y$ in terms of $x$ in the form $y = mx + b$.",
             Y(m, b), [(Y(-k, b), "arith", ("$x$ өнцгийг өөрийг нь хасаагүй байна.", "The angle $x$ itself was not taken away.")), (Y(-m, b), "slope-sign"), *([(Y(m, 180 + c), "b-wrong", ("Тогтмол гишүүнийг шилжүүлэхдээ тэмдгийг нь солиогүй байна.", "The constant term was moved without changing its sign."))] if c else []), (Y(m, 360 - c), "b-wrong", ("Гурвалжны өнцгүүдийн нийлбэр $180^\\circ$, $360^\\circ$ биш.", "The angles of a triangle add up to $180^\\circ$, not $360^\\circ$."))],
             (f"$x + y + ({t3}) = 180$ тул ${lin(k + 1, c)} + y = 180$, $y = {lin(m, b)}$.", f"$x + y + ({t3}) = 180$, so ${lin(k + 1, c)} + y = 180$ and $y = {lin(m, b)}$."),
             ("Гурвалжны өнцгүүдийн нийлбэрийг тэгшитгэл болгон бичээрэй.", "Write the sum of the angles of the triangle as an equation."),
             [f"Eq({t} + ({m}*{t} + {b}) + ({k}*{t} + {c}), 180)" for t in (x0, 40)], fig=fg)


ASN = [("$m + b = 0$ бол $y = mx + b$ шулуун $(1,\\ 0)$ цэгийг дайрна.", "If $m + b = 0$, the line $y = mx + b$ passes through $(1,\\ 0)$.", 0,
        ("$x = 1$ үед $y = m \\cdot 1 + b = m + b = 0$. $m$, $b$ ямар ч байсан ийм тул үргэлж үнэн.", "At $x = 1$, $y = m \\cdot 1 + b = m + b = 0$. This holds whatever $m$ and $b$ are, so it is always true."),
        ("$x = 1$ үед $y$ хэд болохыг $m$, $b$-ээр бичээрэй.", "Write the value of $y$ at $x = 1$ in terms of $m$ and $b$."), lambda m, b: None if m + b else m * 1 + b == 0),
       ("$m > 0$, $b < 0$ бол $y = mx + b$ шулуун $x$ тэнхлэгийг $x$-ийн сөрөг утганд огтолно.", "If $m > 0$ and $b < 0$, the line $y = mx + b$ crosses the $x$-axis at a negative value of $x$.", 2,
        ("$mx + b = 0$ бол $x = -\\frac{b}{m}$. $b < 0$, $m > 0$ тул $-\\frac{b}{m} > 0$. Иймд хэзээ ч үнэн биш.", "If $mx + b = 0$, then $x = -\\frac{b}{m}$. Since $b < 0$ and $m > 0$, $-\\frac{b}{m} > 0$. So it is never true."),
        ("$x$ тэнхлэг дээр $y = 0$. Тэндээс $x$-ийг олоорой.", "On the $x$-axis $y = 0$. Find $x$ from that."), lambda m, b: None if not (m > 0 > b) else -Q(b, m) < 0),
       ("$y = mx + b$ шулуун $(2,\\ 0)$ цэгийг дайрдаг бол $b > 0$.", "If the line $y = mx + b$ passes through $(2,\\ 0)$, then $b > 0$.", 1,
        ("$2m + b = 0$ тул $b = -2m$. $m = -1$ бол $b = 2$, харин $m = 1$ бол $b = -2$. Иймд заримдаа үнэн.", "$2m + b = 0$, so $b = -2m$. If $m = -1$, then $b = 2$, but if $m = 1$, then $b = -2$. So it is sometimes true."),
        ("$(2,\\ 0)$ цэгийг дайрсан өсөх ба буурах шулуун зурж үзээрэй.", "Draw a rising and a falling line through $(2,\\ 0)$."), lambda m, b: None if 2 * m + b else b > 0)]


@C.kind("explain", 2, [0, 1, 2])
def _(i):
    mn, en, ans, why, hint, f = ASN[i]
    v = [f(m, b) for m in range(-6, 7) for b in range(-12, 13)]
    v = [bool(x) for x in v if x is not None]
    yes, tot = sum(v), len(v)
    assert ans == (0 if yes == tot else 2 if yes == 0 else 1)
    wd = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    return P(f"«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", f"“{en}” How often is this true? Answer with one of these: “always”, “sometimes”, “never”.",
             wd[ans], [(wd[j], "example") for j in range(3) if j != ans] + [(("тодорхойлох боломжгүй", "impossible to tell"), "example", ("Өгсөн нөхцөл хангалттай. $m$, $b$-д тоо тавьж шалгаарай.", "There is enough information. Try numbers for $m$ and $b$."))],
             why, hint, [f"Eq({yes}, {tot})" if ans == 0 else f"Eq({yes}, 0)" if ans == 2 else f"(0 < {yes}) & ({yes} < {tot})"])


@C.kind("reverse", 3, [(2, 1, 4, 1), (Q(-3, 2), 5, 6, 1), (Q(3, 4), -2, 16, -1)])
def _(m, b, h, d):
    m = Q(m)
    v = -m * h * d
    r = abs(v)
    right, up = d > 0, v > 0
    nb = b + v
    assert r not in (h, h / abs(m), abs(nb))
    dm, de = ("дээш", "up") if up else ("доош", "down")
    return P(f"{Y(m, b)} шулууныг ${h}$ нэгжээр {'баруун' if right else 'зүүн'} тийш зөөв. Анхны шулууныг {dm} зөөж яг ийм шулуун гаргаж болно. Хэдэн нэгжээр {dm} зөөх вэ?", f"The line {Y(m, b)} is moved ${h}$ units to the {'right' if right else 'left'}. The same new line can be made by moving the first line {de}. By how many units?",
             n(r), [(n(h), "arith", ("Хэвтээ ба босоо зөөлт зөвхөн налалт $1$ эсвэл $-1$ үед тэнцүү байна.", "The horizontal and vertical shifts are equal only if the slope is $1$ or $-1$.")), (n(h / abs(m)), "run-over-rise", ("Зөөлтийг налалтад хуваажээ. $x$ нэгээр өөрчлөгдөхөд $y$ налалтын хэмжээгээр өөрчлөгдөнө.", "The shift was divided by the slope. When $x$ changes by one, $y$ changes by the slope.")), (n(abs(nb)), "halfway", ("Энэ нь шинэ $b$-ийн хэмжээ. Хуучин $b$-ээс хэдээр зөрж байна вэ?", "That is the size of the new $b$. How far is it from the old $b$?"))],
             (f"$(0,\\ {b})$ цэг ${pt(h*d, b)}$ болно. Налалт хэвээр тул $x = 0$ үед $y = {b} - {par(m)} \\cdot {par(h*d)} = {rat(nb)}$. $b$ нь ${b}$ байснаа ${rat(nb)}$ болсон: {dm} ${rat(r)}$ нэгж.", f"The point $(0,\\ {b})$ goes to ${pt(h*d, b)}$. The slope is the same, so at $x = 0$, $y = {b} - {par(m)} \\cdot {par(h*d)} = {rat(nb)}$. $b$ went from ${b}$ to ${rat(nb)}$: ${rat(r)}$ units {de}."),
             ("Шулууны нэг цэгийг зөөгөөд, шинэ шулууны $b$-г олоорой.", "Move one point of the line and find $b$ for the new line."),
             [f"Eq({S(m)}*({t} - ({h*d})) + ({b}), {S(m)}*{t} + ({b}) + ({S(v)}))" for t in (0, 7)] + [f"Eq(Abs({S(v)}), {S(r)})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Цэг ба налалт", "From a point and a slope"),
         ("Нэг цэг ба налалт мэдвэл $y - y_1 = k(x - x_1)$. Энд $(x_1,\\ y_1)$ нь мэдэгдэж буй цэг.", "With one point and the slope, $y - y_1 = m(x - x_1)$, where $(x_1,\\ y_1)$ is the known point."),
         ("Мэдэгдэж буй нэг утга ба хурдаас өмнөх, дараах утгыг олж, тэгшитгэл бичих.", "From one known value and a rate, find earlier and later values and write the equation."),
         ("Мэдэгдэж буй цэгээс хэр хол байгааг олоод налалтаар үржүүлнэ.", "Find how far you are from the known point, then multiply by the slope."))


@D.kind("modelling", 1, [(46, 3, 12, 20, 0), (90, -4, 6, 15, 1), (25, 2, 7, 53, 2)])
def _(y1, m, x1, q, i):
    e = ps(m, x1, y1)
    st = [("Номин хуримтлал эхэлснээс хойш $x$ долоо хоногийн дараа $y$ мянган төгрөгтэй болно. Тэгшитгэл нь", "Nomin has $y$ thousand tugriks $x$ weeks after she started to save. The equation is"),
          ("Савнаас ус жигд гоожино. $x$ минутын дараа $y$ литр ус үлдэнэ. Тэгшитгэл нь", "Water leaks steadily from a tank. After $x$ minutes $y$ litres are left. The equation is"),
          ("Ажиглалтын $x$ дахь өдөр ургамал $y$ см өндөр байна. Тэгшитгэл нь", "On day $x$ of the observation a plant is $y$ cm tall. The equation is")][i]
    if i < 2:
        r = y1 + m * (q - x1)
        un = [("мянган төгрөг", "thousand tugriks"), ("литр", "litres")][i]
        ask = [(f"${q}$ долоо хоногийн дараа хэдэн мянган төгрөгтэй болох вэ?", f"How many thousand tugriks will she have after ${q}$ weeks?"), (f"${q}$ минутын дараа хэдэн литр үлдэх вэ?", f"How many litres are left after ${q}$ minutes?")][i]
        wr = [(u(y1 + m * q, *un), "arith", (f"Өөрчлөлтийг эхнээс нь тоолжээ. $x = {x1}$ үеийн утга мэдэгдэж байгаа тул зөвхөн $x - {x1}$ тооцогдоно.", f"The change was counted from the start. The value at $x = {x1}$ is known, so only $x - {x1}$ counts.")), (u(m * (q - x1), *un), "start-ignored", (f"Энэ нь зөвхөн $x = {x1}$-ээс хойших өөрчлөлт.".replace("$-ээс хойших", "$ үеэс хойших"), f"That is only the change since $x = {x1}$.")), (u(y1 - m * (q - x1), *un), "slope-sign")]
        why = (f"$x = {x1}$ үед $y = {y1}$. $x = {q}$ үед $x - {x1} = {q-x1}$ тул $y = {y1} + {par(m)} \\cdot {q-x1} = {r}$.", f"At $x = {x1}$, $y = {y1}$. At $x = {q}$, $x - {x1} = {q-x1}$, so $y = {y1} + {par(m)} \\cdot {q-x1} = {r}$.")
        ans, ck = u(r, *un), [f"Eq({r} - {y1}, {m}*({q} - {x1}))"]
    else:
        r = Q(q - y1, m) + x1
        ask = (f"Хэд дэх өдөр ${q}$ см өндөр болох вэ? Өдрийн дугаарыг бичээрэй.", f"On what day is it ${q}$ cm tall? Write the number of the day.")
        wr = [(n(r - x1), "halfway", (f"Энэ нь $x - {x1}$. $x$-ийг олоорой.", f"That is $x - {x1}$. Find $x$.")), (n(Q(q, m)), "arith", ("Мэдэгдэж буй өндрийг тооцоогүй байна.", "The known height is left out.")), (n(Q(q - y1, m) - x1), "arith", (f"${x1}$ гэсэн тоог нэмэхийн оронд хасжээ.", f"The number ${x1}$ was subtracted instead of added."))]
        why = (f"${q} - {y1} = {m}(x - {x1})$, ${q-y1} = {m}(x - {x1})$, $x - {x1} = {r-x1}$, $x = {r}$.",) * 2
        ans, ck = n(r), [f"Eq({q} - {y1}, {m}*({r} - {x1}))"]
    return P(f"{st[0]} ${e}$. {ask[0]}", f"{st[1]} ${e}$. {ask[1]}", ans, wr, why,
             ("Хаалтыг нээх шаардлагагүй. Энэ тэгшитгэлээс шулууны нэг цэг, налалт хоёр шууд харагдана.", "There is no need to remove the brackets. One point of the line and its slope can be seen in the equation at once."), ck)


@D.kind("modelling", 2, [("t", 1350, 20, 2850), ("h", 2200, 14, 2), ("t", 2500, -2, 1000)])
def _(ask, h1, t1, z):
    r = 6
    base = (f"Ууланд өгсөхөд агаарын температур километр тутамд ойролцоогоор ${r}$ °C-аар буурна. Далайн түвшнээс дээш ${h1}$ м өндөрт ${t1}$ °C байв.", f"Going up a mountain, the air gets about ${r}$ °C colder for every kilometre. At ${h1}$ m above sea level it was ${t1}$ °C.")
    if ask == "t":
        km = Q(abs(z - h1), 1000)
        ch = -r * Q(z - h1, 1000)
        v = t1 + ch
        assert v.q == 1
        ans = u(v, "°C", "°C")
        wr = [(u(t1 - ch, "°C", "°C"), "slope-sign", ("Чиглэлийг эсрэгээр авчээ. Өндөр өөрчлөгдөхөд дулаарах уу, хүйтрэх үү?", "The direction is the wrong way. Does it get warmer or colder here?")), (u(ch, "°C", "°C"), "start-ignored", ("Энэ нь зөвхөн температурын өөрчлөлт.", "That is only the change in temperature.")), (u(dec(t1 - Q(r * z, 1000)), "°C", "°C"), "arith", ("Бүтэн өндрийг ашиглажээ. Хоёр газрын өндрийн зөрүүг авна.", "The full height was used. Take the difference of the two heights."))]
        why = (f"Өндрийн зөрүү ${abs(z-h1)}$ м, өөрөөр хэлбэл ${dec(km)}$ км. Температур ${dec(km)} \\cdot {r} = {abs(ch)}$ °C-аар {'буурна' if ch < 0 else 'нэмэгдэнэ'}: ${t1} {sg(ch)} = {v}$ °C.", f"The heights differ by ${abs(z-h1)}$ m, which is ${dec(km)}$ km. The temperature {'falls' if ch < 0 else 'rises'} by ${dec(km)} \\cdot {r} = {abs(ch)}$ °C: ${t1} {sg(ch)} = {v}$ °C.")
        q = (f"Энэ үед ${z}$ м өндөрт хэдэн градус байх вэ?", f"What is the temperature at ${z}$ m at that time?")
        ck = [f"Eq({t1} - {r}*Rational({z} - {h1}, 1000), {v})"]
    else:
        up = Q(t1 - z, r)
        v = h1 + up * 1000
        ans = u(v, "м", "m")
        wr = [(u(up * 1000, "м", "m"), "halfway", ("Энэ нь хоёр газрын өндрийн зөрүү.", "That is the difference of the two heights.")), (u(h1 + up, "м", "m"), "arith", ("Километрийг метрт шилжүүлээгүй байна.", "The kilometres were not changed to metres.")), (u(h1 - up * 1000, "м", "m"), "slope-sign", ("Хүйтэн газар доор биш, дээр байна.", "The colder place is higher, not lower."))]
        why = (f"Температур ${t1} - {z} = {t1-z}$ °C-аар буурна. Үүнд ${t1-z} : {r} = {up}$ км буюу ${up*1000}$ м өгсөнө. ${h1} + {up*1000} = {v}$ м.", f"The temperature falls by ${t1} - {z} = {t1-z}$ °C. That takes ${t1-z} : {r} = {up}$ km, or ${up*1000}$ m, of climbing. ${h1} + {up*1000} = {v}$ m.")
        q = (f"Энэ үед ямар өндөрт ${z}$ °C байх вэ? Далайн түвшнээс дээшх өндрийг метрээр бичээрэй.", f"At what height is it ${z}$ °C at that time? Write the height above sea level in metres.")
        ck = [f"Eq({t1} - {r}*Rational({v} - {h1}, 1000), {z})"]
    return P(f"{base[0]} {q[0]}", f"{base[1]} {q[1]}", ans, wr, why,
             ("Хурд нь километр тутамд, өндөр нь метрээр өгөгдсөн. Нэгжийг тааруулаарай.", "The rate is for each kilometre and the heights are in metres. Make the units match."), ck)


@D.kind("reverse", 2, [(19 * 60 + 20, 14, 40, 12, 20), (18 * 60 + 10, 21, 30, 18, 30), (21 * 60, 11, 45, 8, 21)])
def _(t, h1, dt, h2, full):
    clk = lambda v: f"{int(v) // 60}:{int(v) % 60:02d}"
    back = Q((full - h1) * dt, h1 - h2)
    assert back.q == 1
    r = t - back
    return P(f"Лаа жигд хурдтай шатна. {clk(t)} цагт ${h1}$ см, {clk(t+dt)} цагт ${h2}$ см өндөр байв. Асаахын өмнө ${full}$ см байсан. Лааг хэдэн цаг хэдэн минутад асаасан бэ? Хариуг цаг:минут хэлбэрээр бичээрэй.", f"A candle burns at a steady rate. At {clk(t)} it was ${h1}$ cm tall and at {clk(t+dt)} it was ${h2}$ cm. Before it was lit, it was ${full}$ cm. At what time was it lit? Write the answer as hours:minutes.",
             clk(r), [(clk(t + dt - back), "arith", (f"Хоёр дахь хэмжилтээс буцааж тоолжээ. Тэр үед лаа ${h2}$ см болсон байсан.", f"The time was counted back from the second measurement. The candle was already ${h2}$ cm then.")), (clk(t - dt), "arith", (f"Энэ хугацаанд лаа зөвхөн ${h1-h2}$ см шатна.", f"In that time the candle burns only ${h1-h2}$ cm.")), (clk(t + back), "slope-sign", ("Цагийг урагш тоолжээ. Лаа асаах мөч эхний хэмжилтээс өмнө байсан.", "The time was counted forward. The candle was lit before the first measurement."))],
             (f"${dt}$ минутад ${h1} - {h2} = {h1-h2}$ см шатна. Эхний хэмжилт хүртэл ${full} - {h1} = {full-h1}$ см шатсан бөгөөд үүнд ${full-h1} \\cdot {dt} : {h1-h2} = {back}$ минут орно. Эхний хэмжилтээс ${back}$ минутын өмнө {clk(r)} цаг байв.", f"In ${dt}$ minutes ${h1} - {h2} = {h1-h2}$ cm burn. Before the first measurement ${full} - {h1} = {full-h1}$ cm had burnt, which took ${full-h1} \\cdot {dt} : {h1-h2} = {back}$ minutes. ${back}$ minutes before the first measurement it was {clk(r)}."),
             ("Эхний хэмжилт хүртэл хэдэн сантиметр шатсан бэ? Үүнд хэдэн минут орох вэ?", "How many centimetres had burnt before the first measurement? How many minutes does that take?"),
             [f"Eq({h1} + Rational({h1-h2}, {dt})*({t} - {r}), {full})"])


@D.kind("multi-step", 3, [((2, 1), (0, 3), 5, (-1, 8), 9), ((-1, 4), (-2, 1), 4, (Q(1, 2), 7), 8), ((Q(1, 2), 2), (0, 4), 7, (2, -19), 10)])
def _(p, iv, x2, q, x3):
    a, b = (iv[1], Q(p[0]) * iv[1] + p[1]), (x2, Q(q[0]) * x2 + q[1])
    m = (b[1] - a[1]) / (b[0] - a[0])
    k = a[1] - m * a[0]
    inv = 1 / m
    fr = F(f"{rat(b[1])} - {par(a[1])}", f"{b[0]} - {a[0]}")
    T = table(["$x$", "$y$"], [[f"${iv[0]} \\le x \\le {iv[1]}$", f"${lin(*p)}$"], [f"${iv[1]} \\le x \\le {x2}$", "?"], [f"${x2} \\le x \\le {x3}$", f"${lin(*q)}$"]])
    return P(f"Функцийн график гурван хэрчмээс бүтсэн, тасралтгүй нэг шугам. Хоёр хэсгийн томьёо мэдэгдэж байна.{T}Дундах хэсгийн томьёог $y = mx + b$ хэлбэрээр бичээрэй.", f"The graph of a function is one unbroken line made of three segments. The formulas of two parts are known.{T}Write the formula of the middle part in the form $y = mx + b$.",
             Y(m, k), [(Y(-m, a[1] + m * a[0]), "slope-sign"), (Y(m, a[1]), "b-wrong", (f"$x = {a[0]}$ үеийн утгыг $b$ гэж авчээ.", f"The value at $x = {a[0]}$ was taken for $b$.")), (Y(inv, a[1] - inv * a[0]), "run-over-rise"), (Y((Q(p[0]) + q[0]) / 2, (Q(p[1]) + q[1]) / 2), "plain-mean", ("Хоёр захын томьёоны дунджийг авчээ. Дундах хэсэг хоёр захын үзүүрийг холбоно.", "That averages the two outer formulas. The middle part joins the ends of the outer parts."))],
             (f"Эхний хэсэг ${pt(*a)}$ цэгт төгсөж, гурав дахь нь ${pt(*b)}$ цэгээс эхэлнэ. $m = {fr} = {rat(m)}$, $b = {rat(a[1])} - {par(m)} \\cdot {a[0]} = {rat(k)}$.", f"The first part ends at the point ${pt(*a)}$ and the third starts at ${pt(*b)}$. $m = {fr} = {rat(m)}$ and $b = {rat(a[1])} - {par(m)} \\cdot {a[0]} = {rat(k)}$."),
             ("Шугам тасрахгүй тул дундах хэсгийн хоёр үзүүрийг хөрш хэсгүүдээс нь олж болно.", "The line has no breaks, so the two ends of the middle part can be found from its neighbours."),
             [f"Eq({S(m)}*{a[0]} + ({S(k)}), {S(p[0])}*{a[0]} + ({S(p[1])}))", f"Eq({S(m)}*{b[0]} + ({S(k)}), {S(q[0])}*{b[0]} + ({S(q[1])}))"])


@D.kind("multi-step", 3, [(2, -3, 1, 5), (Q(-1, 2), 4, -2, 6), (3, 1, -2, 1)])
def _(m, b, x1, x2):
    m = Q(m)
    k = b + m * (x1 + x2)
    a, c = (x1, m * x1 + b), (x2, m * x2 + b)
    pm, cx = -1 / m, Q(x1 + x2, 2)
    cy = m * cx + b
    assert a[1].q == c[1].q == 1
    fr = F(f"{rat(a[1])} - {par(c[1])}", f"{x2} - {par(x1)}")
    return P(f"Тэгш өнцөгтийн талууд координатын тэнхлэгүүдтэй параллель. Нэг диагональ нь {Y(m, b)} шулуун дээр $x = {x1}$ цэгээс $x = {x2}$ цэг хүртэл үргэлжилнэ. Нөгөө диагоналийг агуулах шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"The sides of a rectangle are parallel to the axes. One diagonal lies on the line {Y(m, b)} and goes from $x = {x1}$ to $x = {x2}$. Write the equation of the line that contains the other diagonal, in the form $y = mx + b$.",
             Y(-m, k), [(Y(pm, cy - pm * cx), "arith", ("Тэгш өнцөгтийн диагоналиуд заавал перпендикуляр байдаггүй.", "The diagonals of a rectangle do not have to be perpendicular.")), (Y(-m, b), "b-wrong", ("Налалтын тэмдгийг сольсон нь зөв, харин $b$ хэвээрээ үлдэхгүй. Нэг оройг орлуулж шалгаарай.", "The sign of the slope is right to change, but $b$ does not stay the same. Test with a corner.")), (Y(m, k), "slope-sign", ("Налалт нь хэвээрээ байна. Нөгөө диагональ эсрэг тийш налсан.", "The slope is unchanged. The other diagonal leans the other way."))],
             (f"Диагоналийн үзүүрүүд ${pt(*a)}$ ба ${pt(*c)}$. Нөгөө хоёр орой ${pt(x1, c[1])}$ ба ${pt(x2, a[1])}$. Налалт ${fr} = {rat(-m)}$, тэгшитгэл {Y(-m, k)}.", f"The ends of the diagonal are ${pt(*a)}$ and ${pt(*c)}$. The other two corners are ${pt(x1, c[1])}$ and ${pt(x2, a[1])}$. The slope is ${fr} = {rat(-m)}$ and the equation is {Y(-m, k)}."),
             ("Мэдэгдэж буй диагоналийн хоёр үзүүрийг олоод, үлдсэн хоёр оройн координатыг бичээрэй.", "Find the two ends of the known diagonal, then write the coordinates of the other two corners."),
             [f"Eq({S(-m)}*({x1}) + ({S(k)}), {S(c[1])})", f"Eq({S(-m)}*({x2}) + ({S(k)}), {S(a[1])})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Стандарт хэлбэр", "Standard form"),
         ("$ax + by = c$ нь хоёр хэмжигдэхүүний нийлбэр тогтмол гэсэн үг. $x = 0$, $y = 0$ үеийн утгыг шууд олно.", "$ax + by = c$ says that two amounts have a fixed total. The values at $x = 0$ and at $y = 0$ are found at once."),
         ("Нийт дүнгийн нөхцөлийг стандарт хэлбэрээр бичиж, коэффициент, огтлолцлыг тайлбарлах.", "Write a condition on a total in standard form and explain its coefficients and intercepts."),
         ("$a$, $b$, $c$ тэгээс ялгаатай бол $ax + by = c$ шулууны налалт $-\\frac{a}{b}$, тэнхлэгүүдийг $x = \\frac{c}{a}$ ба $y = \\frac{c}{b}$ үед огтолно.", "If $a$, $b$ and $c$ are not zero, the line $ax + by = c$ has slope $-\\frac{a}{b}$ and crosses the axes at $x = \\frac{c}{a}$ and $y = \\frac{c}{b}$."))

# bars of a frame as (where, from, to) in fractions of the full lengths
BARS = [([(0, 0, 1), (.5, 0, 1), (1, 0, 1)], [(0, 0, 1), (.5, .5, 1), (1, 0, 1)], ("Дундах босоо саваа $y$-ийн тал хэсэгтэй тэнцүү.", "The middle vertical bar is half as long as $y$.")),
        ([(0, 0, 1), (.5, .5, 1), (1, 0, 1)], [(0, 0, 1), (.5, 0, 1), (1, 0, 1)], ("Дундах хэвтээ саваа $x$-ийн тал хэсэгтэй тэнцүү.", "The middle horizontal bar is half as long as $x$.")),
        ([(0, 0, 1), (.5, 0, 1), (1, 0, 1)], [(0, 0, 1), (.25, .5, 1), (.5, .5, 1), (.75, .5, 1), (1, 0, 1)], ("Дундах гурван босоо саваа тус бүр $y$-ийн тал хэсэгтэй тэнцүү.", "Each of the three middle vertical bars is half as long as $y$."))]


@E.kind("figure", 2, [(0, 120), (1, 110), (2, 105)])
def _(i, L):
    H_, V_, half = BARS[i]
    pts, objs = {}, []
    for j, (y, p, q) in enumerate(H_):
        pts[f"h{j}"], pts[f"g{j}"] = (8 * p, 6 * y), (8 * q, 6 * y)
        objs.append(seg(f"h{j}", f"g{j}", "x" if j == 0 else None))
    for j, (x, p, q) in enumerate(V_):
        pts[f"v{j}"], pts[f"w{j}"] = (8 * x, 6 * p), (8 * x, 6 * q)
        objs.append(seg(f"v{j}", f"w{j}", "y" if j == 0 else None))
    a, b = (sum((Q(q) - Q(p) for _, p, q in t), Q(0)) for t in (H_, V_))
    ans = std(a, b, L)
    y4 = (L - 4 * a) / b
    return P(f"Зурагт саваагаар хийсэн цонхны хүрээ байна. Өргөн нь $x$ см, өндөр нь $y$ см. {half[0]} Нийт ${L}$ см саваа орсон. Энэ нөхцөлийг $ax + by = c$ хэлбэрээр бичээрэй. $a$, $b$, $c$ нь $1$-ээс өөр ерөнхий хуваагчгүй натурал тоо.", f"The figure shows a window frame made of bars. It is $x$ cm wide and $y$ cm high. {half[1]} In all ${L}$ cm of bar was used. Write this condition in the form $ax + by = c$, where $a$, $b$ and $c$ are natural numbers with no common factor other than $1$.",
             E_(ans), [(E_(std(len(H_), len(V_), L)), "arith", ("Тал урттай савааг бүтэн гэж тоолжээ.", "A half bar was counted as a full one.")), (E_(raw(int(2 * a), int(2 * b), L)), "one-side", ("Зүүн талыг $2$-оор үржүүлсэн ч баруун талыг үржүүлээгүй байна.", "The left side was multiplied by $2$, but the right side was not.")), (E_(std(b, a, L)), "swapped-coefficients", ("Хэвтээ ба босоо савааны тоог сольжээ.", "The horizontal and vertical bars are swapped."))],
             (f"Хэвтээ саваа нийлээд ${dec(a)}x$, босоо нь ${dec(b)}y$. ${dec(a)}x + {dec(b)}y = {L}$. $2$-оор үржүүлбэл ${ans}$.", f"The horizontal bars make ${dec(a)}x$ in all and the vertical ones ${dec(b)}y$. ${dec(a)}x + {dec(b)}y = {L}$. Multiplying by $2$ gives ${ans}$."),
             ("Хэвтээ саваануудын уртыг $x$-ээр, босоо саваануудынхыг $y$-ээр тус тусад нь нэмээрэй.", "Add the lengths of the horizontal bars in terms of $x$ and of the vertical bars in terms of $y$."),
             [on(ans, 4, y4), f"Eq({S(a)}*4 + {S(b)}*{S(y4)}, {L})", on(ans, 0, L / b)], fig=geo_fig(pts, objs, height=160))


@E.kind("modelling", 2, [((1500, "үзэг", "Үзгийг", "үзгийг", "pens"), (2500, "дэвтэр", "Дэвтрийг", "дэвтрийг", "notebooks"), 30000, "y", 6), ((3500, "хуушуур", "Хуушуурыг", "хуушуурыг", "meat pies"), (2000, "цай", "Цайг", "цайг", "teas"), 42000, "y", 7), ((1200, "алим", "Алимыг", "алимыг", "apples"), (1800, "жүрж", "Жүржийг", "жүржийг", "oranges"), 21600, "x", 6)])
def _(a, b, c, less, k):
    lx = less == "x"
    d, g = (a, b) if lx else (b, a)
    r = Q(k * d[0], g[0])
    assert r.q == 1
    sols = [(x, (c - a[0] * x) // b[0]) for x in range(60) if c - a[0] * x >= 0 and (c - a[0] * x) % b[0] == 0]
    assert any((x if lx else y) >= k for x, y in sols)
    pc = lambda t: "аяга" if t[1] == "цай" else "ширхэг"
    return P(f"$x$ {pc(a)} {a[1]}, $y$ {pc(b)} {b[1]} авахад ${a[0]}x + {b[0]}y = {big(c)}$ төгрөг болно. {d[2]} төлөвлөснөөсөө {W(k, 'ins')} цөөн авбал яг ижил мөнгөөр {g[3]} төлөвлөснөөсөө хэдээр олон авах вэ?", f"$x$ {a[4]} and $y$ {b[4]} cost ${a[0]}x + {b[0]}y = {big(c)}$ tugriks. If you buy ${k}$ fewer {d[4]} than planned, how many more {g[4]} than planned can you buy for exactly the same money?",
             n(r), [(n(k), "arith", ("Нэгийг нь нөгөөгөөр нэг нэгээр солих нь үнэ нь тэнцүү үед л болно.", "One for one works only if the prices are equal.")), (n(Q(k * g[0], d[0])), "run-over-rise", ("Үнийн харьцааг урвуугаар нь авчээ.", "The ratio of the prices is upside down.")), (n(Q(k * d[0], abs(a[0] - b[0]))), "arith", ("Хэмнэсэн мөнгийг хоёр үнийн зөрүүд хуваажээ.", "The money saved was divided by the difference of the two prices."))],
             (f"${k}$ {pc(d)} цөөн авахад ${k} \\cdot {d[0]} = {big(k*d[0])}$ төгрөг хэмнэнэ. ${big(k*d[0])} : {g[0]} = {r}$. Нийт дүн хариуд нөлөөлөхгүй.", f"Buying ${k}$ fewer saves ${k} \\cdot {d[0]} = {big(k*d[0])}$ tugriks. ${big(k*d[0])} : {g[0]} = {r}$. The total does not affect the answer."),
             ("Нийт дүн өөрчлөгдөхгүй. Нэг талд хэмнэсэн мөнгийг нөгөө талд зарцуулна.", "The total stays the same. The money saved on one side is spent on the other."),
             [f"Eq({d[0]}*{k}, {g[0]}*{r})"])


@E.kind("reverse", 3, [("b", 4, 3), ("b", 6, Q(1, 2)), ("a", 10, Q(5, 2))])
def _(ask, k, t):
    t = Q(t)
    r = k * t
    assert r.q == 1
    isb = ask == "b"
    eq = f"{k}x + by = c" if isb else f"ax + {k}y = c"
    rel = f"{'p' if isb else 'q'} = {rat(t)}{'q' if isb else 'p'}"
    one = f"{k}p = c" if isb else "ap = c"
    two = "bq = c" if isb else f"{k}q = c"
    chain_ = f"bq = {k}p = {k} \\cdot {rat(t)}q = {r}q" if isb else f"ap = {k}q = {k} \\cdot {rat(t)}p = {r}p"
    z = "q" if isb else "p"
    return P(f"${eq}$ шулуун $x$ тэнхлэгийг $x = p$, $y$ тэнхлэгийг $y = q$ үед огтолно. $c \\ne 0$ ба ${rel}$. ${ask}$-г олоорой.", f"The line ${eq}$ crosses the $x$-axis at $x = p$ and the $y$-axis at $y = q$. Here $c \\ne 0$ and ${rel}$. Find ${ask}$.",
             n(r), [(n(k / t), "run-over-rise", ("Харьцааг урвуугаар нь ашиглажээ. Коэффициент их байх тусам огтлох утга бага.", "The ratio was used upside down. The larger the coefficient, the smaller the intercept.")), (n(k), "arith", ("Коэффициентүүд тэнцүү бол огтлох утгууд ч тэнцүү байх байсан.", "Equal coefficients would give equal intercepts.")), (n(-r), "slope-sign", ("Тэмдэг буруу. $p$ ба $q$ ижил тэмдэгтэй тул $a$ ба $b$ ч ижил тэмдэгтэй.", "The sign is wrong. $p$ and $q$ have the same sign, so $a$ and $b$ do too."))],
             (f"$y = 0$ үед ${one}$, $x = 0$ үед ${two}$. Иймд ${chain_}$. $c \\ne 0$ тул ${z} \\ne 0$, ${ask} = {r}$.", f"At $y = 0$, ${one}$, and at $x = 0$, ${two}$. So ${chain_}$. Since $c \\ne 0$, ${z} \\ne 0$ and ${ask} = {r}$."),
             ("$c$-г хоёр янзаар бичээрэй: $p$-ээр ба $q$-ээр.", "Write $c$ in two ways: with $p$ and with $q$."),
             [f"Eq(Rational(60, {k if isb else r}), {S(t)}*Rational(60, {r}))" if isb else f"Eq(Rational(60, {k}), {S(t)}*Rational(60, {r}))"])


@E.kind("figure", 3, [(3, 4, 12, 24, (6, 5), 10, 7), (2, 5, 10, 20, (7, 3), 10, 5), (6, 4, 12, 24, (5, 3), 6, 7)])
def _(a, b, c1, c2, p, X, Y_):
    r = a * p[0] + b * p[1]
    un = ("мянган төгрөг", "thousand tugriks")
    x1, y1 = Q(c1, a), Q(c1, b)
    assert x1.q == y1.q == Q(c2, a).q == Q(c2, b).q == 1 and r != c2
    calc = f"${a} \\cdot {p[0]} + {b} \\cdot {p[1]} = {r}$"
    return P(f"$x$ нь $A$ барааны, $y$ нь $B$ барааны масс (кг). Бараа бүрийн $1$ кг-ийн үнэ тогтмол. Зургийн улбар шар шулуун дээрх цэг бүрд худалдан авалт ${c1}$ мянган төгрөг, цэнхэр шулуун дээрх цэг бүрд ${c2}$ мянган төгрөг болно. $P$ цэгт худалдан авалт хэдэн мянган төгрөг болох вэ?", f"$x$ is the mass of goods $A$ and $y$ the mass of goods $B$ (kg). Each has a fixed price for $1$ kg. At every point of the orange line in the figure the purchase costs ${c1}$ thousand tugriks, and at every point of the blue line it costs ${c2}$ thousand tugriks. How many thousand tugriks does the purchase at point $P$ cost?",
             u(r, *un), [(u(b * p[0] + a * p[1], *un), "swapped-coefficients", ("Хоёр барааны үнийг сольжээ.", "The two prices are swapped.")), (u(c2 + c2 - c1, *un), "arith", ("Дараагийн ижил зайтай шулуун гэж таамаглажээ. Үнийг $P$-ийн координатаар бодоорой.", "That guesses the next evenly spaced line. Work out the cost from the coordinates of $P$.")), (u(p[0] + p[1], *un), "arith", ("Энэ нь нийт килограмм.", "That is the number of kilograms."))],
             (f"Улбар шар шулуун $x$ тэнхлэгийг ${x1}$, $y$ тэнхлэгийг ${y1}$ үед огтолно. $1$ кг $A$: ${c1} : {x1} = {a}$, $1$ кг $B$: ${c1} : {y1} = {b}$ мянган төгрөг. $P{pt(*p)}$ цэгт {calc}.", f"The orange line crosses the $x$-axis at ${x1}$ and the $y$-axis at ${y1}$. $1$ kg of $A$ costs ${c1} : {x1} = {a}$ and $1$ kg of $B$ costs ${c1} : {y1} = {b}$ thousand tugriks. At $P{pt(*p)}$: {calc}."),
             ("Шулуун тэнхлэгийг огтлох цэгт зөвхөн нэг бараа авсан байна. Тэндээс $1$ кг-ийн үнэ гарна.", "Where a line meets an axis, only one kind of goods is bought. That gives the price of $1$ kg."),
             [f"Eq({a}*Rational({c2}, {a}), {c2})", f"Eq({a}*{p[0]} + {b}*{p[1]}, {r})", f"Eq({b}*{y1}, {c1})"],
             fig=plane(x=(0, X), y=(0, Y_), paths=[[(0, int(y1)), (int(x1), 0)], [(0, c2 // b), (c2 // a, 0)]], blue=[1], points=[(*p, "P")]))


SAME = [((2, -3, 6), ["y = \\frac{2}{3}x - 2", "-4x + 6y = -12", "3x - 2y = 6", "y - 2 = \\frac{2}{3}(x - 6)", "4x - 6y = 6"], [(Q(2, 3), -2), (Q(2, 3), -2), (Q(3, 2), -3), (Q(2, 3), -2), (Q(2, 3), -1)]),
        ((1, 2, 8), ["y = -\\frac{1}{2}x + 8", "3x + 6y = 24", "x = 8 - 2y", "y - 1 = -\\frac{1}{2}(x - 6)", "y + 4 = -\\frac{1}{2}(x - 16)"], [(Q(-1, 2), 8), (Q(-1, 2), 4), (Q(-1, 2), 4), (Q(-1, 2), 4), (Q(-1, 2), 4)]),
        ((3, -1, 5), ["y = 5 - 3x", "6x - 2y = 10", "y - 1 = 3(x - 2)", "y = 3x + 5", "-3x + y = 5"], [(-3, 5), (3, -5), (3, -5), (3, 5), (3, 5)])]


@E.kind("compare", 2, [0, 1, 2])
def _(i):
    (a, b, c), eqs, form = SAME[i]
    m, d = -Q(a, b), Q(c, b)
    ok = [(Q(p), Q(q)) == (m, d) for p, q in form]
    k = sum(ok)
    X, Z = sp.symbols("x y")
    for e, (p, q) in zip(eqs, form):  # the listed slope and b really belong to the printed equation
        l, r_ = (sp.sympify(py(t), rational=True) for t in e.split(" = "))
        assert all(sp.simplify((l - r_).subs({X: t, Z: Q(p) * t + Q(q)})) == 0 for t in (0, 5)), (e, p, q)
    T = [table(h, [[f"${j+1}$", f"${e}$"] for j, e in enumerate(eqs)]) for h in (["Дугаар", "Тэгшитгэл"], ["Number", "Equation"])]
    yes = ", ".join(f"${j+1}$" for j in range(5) if ok[j])
    main = raw(a, b, c)
    tip = (f"Бүгдийг $y = mx + b$ хэлбэрт оруулж, {Y(m, d)} шулуунтай тулгаарай.", f"Bring them all to the form $y = mx + b$ and compare with {Y(m, d)}.")
    return P(f"Хүснэгтийн таван тэгшитгэлээс хэд нь ${main}$ шулууныг заах вэ?{T[0]}", f"How many of the five equations in the table describe the line ${main}$?{T[1]}",
             n(k), [(n(k + 1), "count-off", ("Нэгийг илүү тоолжээ. " + tip[0], "One too many. " + tip[1])), (n(k - 1), "count-off", ("Нэгийг дутуу тоолжээ. " + tip[0], "One too few. " + tip[1])), (n(5 if k != 4 else 2), "count-off", tip)],
             (f"${main}$ тэгшитгэлээс {Y(m, d)}. {yes} дугаартай тэгшитгэл ижил шулууныг заана. Бусад нь: " + ", ".join(f"${j+1}$ дугаарт {Y(*form[j])}" for j in range(5) if not ok[j]) + ".", f"From ${main}$ we get {Y(m, d)}. {'Equations' if k > 1 else 'Equation'} {yes} give the same line. The others are: " + ", ".join(f"in number ${j+1}$, {Y(*form[j])}" for j in range(5) if not ok[j]) + "."),
             ("Тэгшитгэл бүрийг $y$-ээр илэрхийлээрэй.", "Solve each equation for $y$."),
             [f"Eq({'+'.join(str(int(o)) for o in ok)}, {k})"] + [on(e, 0, d) if o else f"Ne({S(p)}*1 + ({S(q)}), {S(m + d)})" for e, (p, q), o in zip(eqs, form, ok)])


@E.kind("reverse", 3, [(3, 4, 24, "x", 4), (5, -2, 20, "x", 1), (2, 3, 18, "y", -3)])
def _(a, b, c, ax, d):
    p, q = Q(c, a), Q(c, b)
    assert p.q == q.q == 1
    isx = ax == "x"
    p2, q2 = (p + d, q) if isx else (p, q + d)
    new = std(1 / p2, 1 / q2, 1)
    dn = ("баруун тийш", "to the right") if isx else ("доош", "down")
    un = "unit" if abs(d) == 1 else "units"
    keep = raw(a, b, int(a * p2)) if isx else raw(a, b, int(b * q2))
    other = std(1 / p, 1 / (q + d), 1) if isx else std(1 / (p + d), 1 / q, 1)
    sl = -q2 / p2
    return P(f"${raw(a, b, c)}$ шулуун ${ax}$ тэнхлэгтэй огтлолцох цэгийг ${abs(d)}$ нэгжээр {dn[0]} зөөв. Нөгөө тэнхлэгтэй огтлолцох цэг байрандаа үлдэв. Энэ хоёр цэгийг дайрсан шинэ шулууны тэгшитгэлийг $ax + by = c$ хэлбэрээр бичээрэй. $a$, $b$, $c$ нь $1$-ээс өөр ерөнхий хуваагчгүй бүхэл тоо, $a > 0$.", f"The point where the line ${raw(a, b, c)}$ meets the ${ax}$-axis is moved ${abs(d)}$ {un} {dn[1]}. The point on the other axis stays where it is. Write the equation of the new line through these two points in the form $ax + by = c$, where $a$, $b$ and $c$ are integers with no common factor other than $1$ and $a > 0$.",
             E_(new), [(E_(keep), "arith", ("Зөвхөн $c$-г өөрчилжээ. Тэгвэл хоёр тэнхлэг дээрх цэг хоёулаа зөөгдөнө.", "Only $c$ was changed. That moves the points on both axes.")), (E_(other), "axes-swapped", ("Нөгөө тэнхлэг дээрх цэгийг зөөжээ.", "The point on the other axis was moved.")), (E_(raw(a, b, c + d)), "arith", ("Зөөлтийг $c$-д шууд нэмж болохгүй. Тэнхлэг дээрх цэгүүдийг олоорой.", "The shift cannot be added to $c$. Find the points on the axes."))],
             (f"Анхны шулуун тэнхлэгүүдийг ${pt(p, 0)}$, ${pt(0, q)}$ цэгт огтолно. Шинэ шулуун ${pt(p2, 0)}$, ${pt(0, q2)}$ цэгийг дайрна. Налалт ${rat(sl)}$ тул {Y(sl, q2)}, өөрөөр хэлбэл ${new}$.", f"The first line meets the axes at ${pt(p, 0)}$ and ${pt(0, q)}$. The new line passes through ${pt(p2, 0)}$ and ${pt(0, q2)}$. The slope is ${rat(sl)}$, so {Y(sl, q2)}, that is ${new}$."),
             ("Эхлээд анхны шулуун тэнхлэгүүдтэй огтлолцох хоёр цэгийг олоорой.", "First find the two points where the first line meets the axes."),
             [on(new, p2, 0), on(new, 0, q2), on(raw(a, b, c), p, 0), on(raw(a, b, c), 0, q)])


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Шугаман загвар", "Linear models"),
          ("Эхний утга, нэгж тутмын өөрчлөлт хоёрыг нөхцөлөөс олно. Загвар хаанаас хаа хүртэл хүчинтэйг анхаараарай.", "Find the starting value and the change per unit in the story. Watch where the model starts and stops."),
          ("Бодит нөхцөлийг шугаман загвараар бичиж, харьцуулж, буцааж бодох.", "Describe a real situation with a linear model, compare models and work backwards."),
          ("Мэдэгдэж буй утга дээр хурд ба өнгөрсөн хэмжээний үржвэрийг нэмбэл шинэ утга гарна.", "Add the product of the rate and the amount passed to a known value to get the new value."))


@FF.kind("figure", 2, [((3, 0), (1, 8), (0, 20), (0, 16), (0, 24), 2, 2), ((4, 0), (2, 6), (1, 14), (0, 12), (0, 26), 1, 2), ((2, 2), (1, 6), (Q(1, 2), 11), (0, 14), (0, 18), 1, 2)])
def _(a, b, c, x, y, xs, ys):
    X = lambda f, g: Q(g[1] - f[1]) / (Q(f[0]) - g[0])
    f = lambda l, t: Q(l[0]) * t + l[1]
    p, q = X(a, b), X(b, c)
    assert p.q == q.q == 1 and p < q and all((f(b, t) < f(a, t) and f(b, t) < f(c, t)) == (p < t < q) for t in range(0, 40))
    g = lambda s, t: f"${s} < x < {t}$"
    return P("Унадаг дугуй түрээслэх $A$, $B$, $C$ гурван тариф бий. Зурагт $x$ нь түрээсэлсэн цаг, $y$ нь төлбөр (мянган төгрөг). $B$ тариф $A$-гаас ч, $C$-гээс ч хямд байх бүх $x$-ийг давхар тэнцэтгэл бишээр бичээрэй.", "A shop has three plans, $A$, $B$ and $C$, for hiring a bicycle. In the figure $x$ is the number of hours and $y$ is the cost (thousand tugriks). Write as a double inequality all $x$ for which plan $B$ is cheaper than $A$ and also cheaper than $C$.",
             g(p, q), [(g(0, p), "arith", ("Энэ хэсэгт $A$ тариф хамгийн хямд.", "Here plan $A$ is the cheapest.")), (g(rat(f(b, p)), rat(f(b, q))), "axes-swapped", ("Энэ нь $y$ тэнхлэгээс уншсан төлбөр. Цагийг $x$ тэнхлэгээс уншина.", "Those are costs read on the $y$-axis. The hours are on the $x$-axis.")), (g(0, q), "arith", ("$x = 1$ үед шалгаарай: $A$ тариф $B$-ээс хямд.", "Test $x = 1$: plan $A$ is cheaper than $B$."))],
             (f"$A$ ба $B$ шулуун $x = {p}$ үед, $B$ ба $C$ шулуун $x = {q}$ үед огтлолцоно. Энэ хоёрын хооронд $B$ хамгийн доор байна: {g(p, q)}.", f"Lines $A$ and $B$ meet at $x = {p}$, and lines $B$ and $C$ at $x = {q}$. Between these two $B$ is the lowest: {g(p, q)}."),
             ("Өгсөн $x$-ийн хувьд хамгийн доор байгаа шулуун хамгийн хямд тарифыг заана.", "For a given $x$, the lowest line shows the cheapest plan."),
             [f"Eq({S(a[0])}*{p} + {a[1]}, {S(b[0])}*{p} + {b[1]})", f"Eq({S(b[0])}*{q} + {b[1]}, {S(c[0])}*{q} + {c[1]})"],
             fig=plane(x=x, y=y, xStep=xs, yStep=ys, data=True, xLabel="x", yLabel="y", lines=[(*a, "A"), (*b, "B"), (*c, "C")]))


@FF.kind("compare", 3, [(0, 1200, -150), (1, -30000, 7500), (2, 1800, -60)])
def _(k, fix, per):
    v = Q(-fix, per)
    a, r = abs(fix), abs(per)
    assert v.q == 1 and v > 0
    st = [(f"Таксины суух хөлс ${a}$ төгрөгөөр нэмэгдэж, километр тутмын үнэ ${r}$ төгрөгөөр буурчээ. Хэдэн километр явахад шинэ ба хуучин төлбөр тэнцүү байх вэ?", f"The starting fee of a taxi went up by ${a}$ tugriks, and the price of a kilometre went down by ${r}$ tugriks. For how many kilometres are the new and the old fare equal?", ("км", "km")),
          (f"Заал түрээслэх суурь хураамж ${big(a)}$ төгрөгөөр буурч, цаг тутмын үнэ ${r}$ төгрөгөөр нэмэгджээ. Хэдэн цаг түрээслэхэд шинэ ба хуучин төлбөр тэнцүү байх вэ?", f"The basic fee for hiring a hall went down by ${big(a)}$ tugriks, and the price of an hour went up by ${r}$ tugriks. For how many hours are the new and the old cost equal?", ("цаг", "hours")),
          (f"Номын хавтаслах үнэ ${a}$ төгрөгөөр нэмэгдэж, нэг хуудас хэвлэх үнэ ${r}$ төгрөгөөр буурчээ. Хэдэн хуудастай номын шинэ ба хуучин үнэ тэнцүү байх вэ?", f"The price of binding a book went up by ${a}$ tugriks, and the price of printing one page went down by ${r}$ tugriks. For a book of how many pages are the new and the old price equal?", ("хуудас", "pages"))][k]
    un = st[2]
    no = ("Энэ үед нэмэгдсэн ба хасагдсан мөнгө тэнцүү биш. Орлуулж шалгаарай.", "Here the money added and the money taken away are not equal. Test it.")
    return P(st[0], st[1], u(v, *un), [(u(2 * v, *un), "arith", no), (u(big(a - r), *un), "arith", ("Нэг удаагийн өөрчлөлтөөс нэгж тутмын өөрчлөлтийг шууд хасжээ.", "The change per unit was subtracted from the one-time change.")), (u(rat(v / 2), *un), "arith", no)],
             (f"Нэг удаагийн өөрчлөлт ${big(a)}$ төгрөг, $x$ нэгжид гарах өөрчлөлт ${r}x$ төгрөг, хоёр нь эсрэг чиглэлтэй. ${r}x = {big(a)}$, $x = {v}$.", f"The one-time change is ${big(a)}$ tugriks and the change for $x$ units is ${r}x$ tugriks, in opposite directions. ${r}x = {big(a)}$, so $x = {v}$."),
             ("Хуучин үнийг мэдэх шаардлагагүй. Нэмэгдсэн ба хасагдсан мөнгийг тэнцүүлээрэй.", "There is no need to know the old prices. Make the money added equal to the money taken away."),
             [f"Eq({fix} + ({per})*{v}, 0)"])


@FF.kind("modelling", 2, [(25, Q(3, 10), 6, 10), (25, Q(3, 10), 9, 5), (50, Q(3, 5), 24, -10)])
def _(L, r, g, t):
    up = g / r
    v = t + up
    # steel grows about 0.012 mm for each metre and degree
    assert up.q == 1 and r == L * Q(12, 1000) and v <= 40
    if L == 25:
        st = (f"Төмөр замын ${L}$ м урт хоёр төмрийн хооронд зай үлдээдэг. Температур $1$ °C-аар нэмэгдэх бүрд төмөр уртсаж, зай ${dec(r)}$ мм-ээр багасна.", f"A gap is left between two railway rails, each ${L}$ m long. For every $1$ °C of warming the rails grow and the gap shrinks by ${dec(r)}$ mm.")
    else:
        st = (f"${L}$ м урт ган гүүрийн үзүүрт зай үлдээжээ. Температур $1$ °C-аар нэмэгдэх бүрд гүүр уртсаж, зай ${dec(r)}$ мм-ээр багасна.", f"A gap is left at the end of a steel bridge ${L}$ m long. For every $1$ °C of warming the bridge grows and the gap shrinks by ${dec(r)}$ mm.")
    c = ("°C", "°C")
    return P(f"{st[0]} ${t}$ °C-д зай ${g}$ мм байв. Ямар температурт зай бүрмөсөн хаагдах вэ?", f"{st[1]} At ${t}$ °C the gap was ${g}$ mm. At what temperature is the gap completely closed?",
             u(v, *c), [(u(up, *c), "halfway", ("Энэ нь температурын өөрчлөлт. Анхны температурыг тооцоорой.", "That is the change in temperature. Take the first temperature into account.")), (u(up - t, *c), "arith", ("Анхны температурыг нэмэхийн оронд хасжээ.", "The first temperature was subtracted instead of added.")), (u(dec(t + g * r), *c), "arith", (f"Зайг хурдаар үржүүлжээ. ${g}$ мм-д ${dec(r)}$ мм хэдэн удаа багтахыг олоорой.", f"The gap was multiplied by the rate. Find how many times ${dec(r)}$ mm fits into ${g}$ mm."))],
             (f"${g} : {dec(r)} = {up}$ тул температур ${up}$ °C-аар нэмэгдэнэ. ${t} + {up} = {v}$ °C.", f"${g} : {dec(r)} = {up}$, so the temperature must rise by ${up}$ °C. ${t} + {up} = {v}$ °C."),
             ("Зай тэг болоход температур хэдэн градусаар нэмэгдэх вэ?", "By how many degrees must the temperature rise for the gap to become zero?"),
             [f"Eq({g} - {S(r)}*({v} - ({t})), 0)"])


@FF.kind("reverse", 2, [("T", 3, 2, 6, 9, "Агаарын температур $T$ °C.", "The air temperature is $T$ °C."), ("V", -15, 400, 8, 12, "Саванд $V$ литр ус байна.", "A tank holds $V$ litres of water."), ("h", 2, 14, 7, 12, "Голын усны түвшин $h$ см.", "The water level of a river is $h$ cm.")])
def _(y, m, b, h0, h1, mn, en):
    d = h1 - h0
    k = b + m * d
    ln = lambda p, q: f"${y} = {lin(p, q)}$"
    return P(f"{mn} ${y} = {lin(m, b, 't')}$ загварт $t$ нь {h0}:00 цагаас хойш өнгөрсөн цаг. $x$ нь {h1}:00 цагаас хойш өнгөрсөн цаг болог. ${y}$-г $x$-ээр илэрхийлж ${y} = mx + b$ хэлбэрээр бичээрэй.", f"{en} In the model ${y} = {lin(m, b, 't')}$, $t$ is the number of hours since {h0}:00. Let $x$ be the number of hours since {h1}:00. Express ${y}$ in terms of $x$ in the form ${y} = mx + b$.",
             ln(m, k), [(ln(m, b - m * d), "slope-sign", ("Цагийг буруу тийш шилжүүлжээ. $x = 0$ үед $t$ хэд вэ?", "The time was moved the wrong way. What is $t$ when $x = 0$?")), (ln(m, b + d), "arith", ("Цагийн зөрүүг $b$-д шууд нэмжээ. Энэ хугацаанд хэмжигдэхүүн хэдээр өөрчлөгдөхийг тооцно.", "The difference in hours was added to $b$. Work out how much the quantity changes in that time.")), (ln(m, b), "start-ignored", ("$b$ өөрчлөгдөнө, учир нь эхлэх мөч өөр болсон.", "$b$ changes, because the starting moment is different."))],
             (f"$x = 0$ үед $t = {h1} - {h0} = {d}$ тул $t = x + {d}$. ${y} = {m}(x + {d}) {sg(b)} = {lin(m, k)}$.", f"When $x = 0$, $t = {h1} - {h0} = {d}$, so $t = x + {d}$. ${y} = {m}(x + {d}) {sg(b)} = {lin(m, k)}$."),
             (f"$x = 0$ үед ${y}$ ямар утгатай вэ? Өөрчлөлтийн хурд солигдох уу?", f"What is the value of ${y}$ when $x = 0$? Does the rate of change become different?"),
             [f"Eq({m}*({t} + {d}) + {b}, {m}*{t} + {k})" for t in (0, 3)])


@FF.kind("figure", 3, [(200, 40, 4, 15, 20), (180, 30, 5, 33, 30), (140, 20, 3, 20, 20)])
def _(S0, lo, p, day, ys):
    r = Q(S0 - lo, p)
    rem = day % p
    X = 2 * p + 2
    v = S0 - r * rem
    assert r.q == 1 and rem and X < day
    path = [(0, S0), (p, lo), (p, S0), (2 * p, lo), (2 * p, S0), (X, int(S0 - 2 * r))]
    un = ("кг", "kg")
    dd = "day has" if rem == 1 else "days have"
    return P(f"Гуанзны гурилын нөөц хоног бүр ижил хэмжээгээр багасна. ${lo}$ кг үлдмэгц тэр даруй ${S0}$ кг болтол нөхдөг. График эхний ${X}$ хоногийг харуулна. Энэ байдал үргэлжилбэл ажиглалтын эхнээс ${day}$ хоногийн дараа хэдэн кг гурил байх вэ?", f"The flour stock of a canteen goes down by the same amount every day. As soon as ${lo}$ kg is left, it is filled up again to ${S0}$ kg. The graph shows the first ${X}$ days. If this goes on, how many kg of flour will there be ${day}$ days after the start?",
             u(v, *un), [(u(r * rem, *un), "halfway", ("Энэ нь сүүлийн нөхөлтөөс хойш хэрэглэсэн гурил.", "That is the flour used since the last filling.")), (u(lo + r * rem, *un), "slope-sign", ("Нөөц нөхөлтийн дараа хамгийн их байж, дараа нь багасна. Энд өсгөж тооцжээ.", "The stock is greatest after a filling and then goes down. Here it was counted as growing.")), (u(S0, *un), "arith", ("Энэ нь зөвхөн нөхөлт хийсэн үеийн хэмжээ.", "That is the amount only at the moment of a filling.")), (u(lo, *un), "arith", ("Энэ нь зөвхөн нөхөлтийн өмнөх үеийн хэмжээ.", "That is the amount only just before a filling."))],
             (f"${p}$ хоног тутамд давтагдана, нэг хоногт $({S0} - {lo}) : {p} = {r}$ кг багасна. ${day} = {p} \\cdot {day//p} + {rem}$ тул сүүлийн нөхөлтөөс хойш ${rem}$ хоног өнгөрчээ. ${S0} - {r} \\cdot {rem} = {v}$ кг.", f"The graph repeats every ${p}$ days, and in one day the stock falls by $({S0} - {lo}) : {p} = {r}$ kg. Since ${day} = {p} \\cdot {day//p} + {rem}$, ${rem}$ {dd} passed since the last filling. ${S0} - {r} \\cdot {rem} = {v}$ kg."),
             ("График хэдэн хоног тутамд давтагдаж байна вэ? Сүүлийн нөхөлт хэд дэх хоногт болсон бэ?", "After how many days does the graph repeat? When was the last filling?"),
             [f"Eq({S0} - Rational({S0 - lo}, {p})*Mod({day}, {p}), {v})"],
             fig=tuple(plane(x=(0, X), y=(0, S0), xStep=1, yStep=ys, data=True, xLabel=a, yLabel=b, paths=[path]) for a, b in (("хоног", "кг"), ("days", "kg"))))


@FF.kind("multi-step", 3, [(4, -9, -1, 7, 3), (5, 6, -4, -10, 15), (6, -7, 2, 8, Q(36, 5))])
def _(d, e0, e1, e2, slip):
    r = Q(e1 - e0, d)
    v = (e2 - e1) / r
    assert v.q == 1 and v > 0
    un1 = "minute" if abs(e1) == 1 else "minutes"
    wd = lambda e: (f"${abs(e)}$ минут " + ("хоцорч", "түрүүлж")[e > 0], f"${abs(e)}$ {'minute' if abs(e) == 1 else 'minutes'} " + ("slow", "fast")[e > 0])
    a, b, c = map(wd, (e0, e1, e2))
    fr = F(f"{e1} - {par(e0)}", d)
    rd = f"({r})" if r < 0 else dec(r)
    return P(f"Ханын цагийн зөрөө өдөр бүр ижил хэмжээгээр өөрчлөгдөнө. ${d}$ өдрийн өмнө {a[0]} байсан, өнөөдөр {b[0]} байна. Өнөөдрөөс хойш хэдэн өдрийн дараа {c[0]} байх вэ?", f"The error of a wall clock changes by the same amount every day. ${d}$ days ago it was {a[1]}, and today it is {b[1]}. How many days from today will it be {c[1]}?",
             u(v, "өдөр", "days"), [(u(rat(slip), "өдөр", "days"), "slope-sign", ("Хоцрох, түрүүлэх хоёрыг ялгаагүй байна. Нэгийг нь сөрөг, нөгөөг нь эерэг тоогоор бичээрэй.", "Slow and fast were not told apart. Write one as a negative and the other as a positive number.")), (u(v + d, "өдөр", "days"), "arith", ("Эхний ажиглалтаас хойш тоолжээ. Өнөөдрөөс хойш тоолно.", "The days were counted from the first observation. Count from today.")), (u(rat(abs(e2 / r)), "өдөр", "days"), "arith", ("Өнөөдрийн зөрөөг тэг гэж үзжээ.", "Today's error was taken as zero."))],
             (f"Хоцорсныг хасах, түрүүлснийг нэмэх тэмдэгтэй бичвэл өдөрт ${fr} = {rat(r)}$ минутаар өөрчлөгдөнө. ${e2} - {par(e1)} = {e2-e1}$ минутын өөрчлөлт хэрэгтэй: ${e2-e1} : {rd} = {v}$ өдөр.", f"With minus for slow and plus for fast, the change is ${fr} = {rat(r)}$ minutes a day. A change of ${e2} - {par(e1)} = {e2-e1}$ minutes is needed: ${e2-e1} : {rd} = {v}$ days."),
             ("Цагийн зөрөөг тэмдэгтэй тоогоор бичиж, нэг өдрийн өөрчлөлтийг олоорой.", "Write the error as a signed number and find the change in one day."),
             [f"Eq({e1} + Rational({e1 - e0}, {d})*{v}, {e2})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолт бүрд нэг алдаа бий. Алдааг олоод зөв хариуг бичээрэй.", "Each solution has one mistake. Find it and write the correct answer."),
         ("Шулуун, загварын тухай бодолтын алдааг олж засах.", "Find and correct a mistake in work about lines and models."),
         ("Хариугаа өмнө нь ашиглаагүй цэг эсвэл утгаар шалгаарай.", "Test an answer with a point or a value that has not been used yet."))


@G.kind("find-the-mistake", 1, [((2, 5), (6, 13), (3, -1)), ((-1, 4), (3, -4), (-3, 1)), ((3, 1), (9, 5), (Q(3, 2), Q(-7, 2)))])
def _(p, q, bad):
    m = Q(q[1] - p[1], q[0] - p[0])
    b = p[1] - m * p[0]
    bm, bb = Q(bad[0]), Q(bad[1])
    k = bm * q[0] + bb
    assert bm * p[0] + bb == p[1] and k != q[1]
    fr = F(f"{q[1]} - {par(p[1])}", f"{q[0]} - {par(p[0])}")
    return P(f"$A{pt(*p)}$ ба $B{pt(*q)}$ цэгийг дайрсан шулууны тэгшитгэлийг Бат {Y(bm, bb)} гэж бичжээ. Тэр зөвхөн $A$ цэгийг орлуулж шалгаад зөв гэж дүгнэсэн нь буруу. Зөв тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"For the line through $A{pt(*p)}$ and $B{pt(*q)}$ Bat wrote {Y(bm, bb)}. He tested only the point $A$ and decided that he was right, but he was not. Write the correct equation in the form $y = mx + b$.",
             Y(m, b), [(Y(bm, q[1] - bm * q[0]), "arith", ("Энэ шулуун $B$-г дайрна, харин $A$-г дайрахгүй. Батын налалт буруу.", "This line passes through $B$ but not through $A$. Bat's slope is wrong.")), (Y(m, p[1]), "b-wrong", ("$A$ цэгийн $y$ координатыг $b$ гэж авчээ.", "The $y$-coordinate of $A$ was taken for $b$.")), (Y(-m, p[1] + m * p[0]), "slope-sign")],
             (f"$x = {q[0]}$ үед Батын тэгшитгэлээс $y = {rat(k)}$ гарна, харин $B$ цэгт $y = {q[1]}$. Налалт ${fr} = {rat(m)}$, $b = {p[1]} - {par(m)} \\cdot {par(p[0])} = {rat(b)}$.", f"At $x = {q[0]}$ Bat's equation gives $y = {rat(k)}$, but at $B$ we have $y = {q[1]}$. The slope is ${fr} = {rat(m)}$ and $b = {p[1]} - {par(m)} \\cdot {par(p[0])} = {rat(b)}$."),
             ("Батын тэгшитгэлд $B$ цэгийг орлуулаад үзээрэй.", "Put the point $B$ into Bat's equation."),
             [f"Eq({S(m)}*({t[0]}) + ({S(b)}), {t[1]})" for t in (p, q)])


@G.kind("find-the-mistake", 2, [(Q(2, 3), Q(-5, 6), 6), (Q(3, 4), Q(1, 6), 12), (Q(-1, 2), Q(3, 5), 10)])
def _(m, b, k):
    a, c = m * k, b * k
    assert a.q == c.q == 1
    good = std(-a, k, c)
    return P(f"{Y(m, b)} шулууныг бүхэл коэффициенттэй стандарт хэлбэрт оруулахдаа Номин {W(k, 'ins')} үржүүлж ${k}y = {lin(a, b)}$ гэж бичсэн нь буруу. Анхны шулууны тэгшитгэлийг $ax + by = c$ хэлбэрээр бичээрэй. $a$, $b$, $c$ нь $1$-ээс өөр ерөнхий хуваагчгүй бүхэл тоо, $a > 0$.", f"To bring {Y(m, b)} to standard form with integer coefficients, Nomin multiplied by ${k}$ and wrote ${k}y = {lin(a, b)}$, which is wrong. Write the equation of the original line in the form $ax + by = c$, where $a$, $b$ and $c$ are integers with no common factor other than $1$ and $a > 0$.",
             E_(good), [(E_(std(-a, k, b)), "one-side", ("Энэ нь Номины буруу мөрнөөс гарсан шулуун. Сул гишүүнийг бас үржүүлнэ.", "This is the line from Nomin's wrong step. The constant term must be multiplied too.")), (E_(std(-a, 1, c)), "one-side", ("$y$-г үржүүлээгүй байна.", "The $y$ was not multiplied.")), (E_(std(-a, k, -c)), "b-wrong", ("Баруун талын тоонд тэмдгийн алдаа гарчээ.", "There is a sign mistake in the number on the right."))],
             (f"Гурван гишүүнийг бүгдийг нь {W(k, 'ins')} үржүүлнэ: ${k}y = {lin(a, c)}$. $x$, $y$-тэй гишүүдийг нэг талд гаргаж, хураавал ${good}$.", f"All three terms are multiplied by ${k}$: ${k}y = {lin(a, c)}$. With the terms in $x$ and $y$ on one side and in lowest terms, this is ${good}$."),
             ("Номины бичсэн мөрд гурван гишүүн бүгд үржигдсэн үү?", "Were all three terms multiplied in the line Nomin wrote?"),
             [on(good, t, m * t + b) for t in (0, 6)])


@G.kind("find-the-mistake", 2, [(-2, 6), (3, -2), (Q(1, 2), 4)])
def _(m, b):
    m = Q(m)
    k = -m * b
    return P(f"Туул {Y(m, b)} шулууныг зурах гэж ${b}$ гэсэн тоог $y$ тэнхлэг дээр биш, $x$ тэнхлэг дээр тэмдэглэжээ. Тэр цэгээс налалтаар зөв алхаж шулуун зурав. Туулын зурсан шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"To draw the line {Y(m, b)}, Tuul marked the number ${b}$ on the $x$-axis and not on the $y$-axis. From that point she stepped correctly with the slope and drew a line. Write the equation of the line Tuul drew in the form $y = mx + b$.",
             Y(m, k), [(Y(m, -k), "b-wrong", ("$b$-ийн тэмдэг буруу байна. Туулын тэмдэглэсэн цэгийг орлуулж шалгаарай.", "The sign of $b$ is wrong. Test with the point Tuul marked.")), (Y(m, -b), "b-wrong", ("Зөвхөн $b$-ийн тэмдгийг сольжээ. Туулын цэгт $y = 0$ байх ёстой.", "Only the sign of $b$ was changed. At Tuul's point $y$ must be $0$.")), (Y(1 / m, -b / m), "run-over-rise", ("Налалтыг урвуулжээ. Туул налалтаа зөв ашигласан.", "The slope was turned upside down. Tuul used the slope correctly."))],
             (f"Туулын шулуун ${pt(b, 0)}$ цэгийг дайрч, налалт нь ${rat(m)}$: $0 = {rat(m)} \\cdot {par(b)} + b$, эндээс $b = {rat(k)}$. Тэгшитгэл {Y(m, k)}.", f"Tuul's line passes through ${pt(b, 0)}$ with slope ${rat(m)}$: $0 = {rat(m)} \\cdot {par(b)} + b$, so $b = {rat(k)}$. The equation is {Y(m, k)}."),
             ("Туулын эхний цэгийн хоёр координатыг бичээрэй.", "Write both coordinates of the first point Tuul marked."),
             [f"Eq({S(m)}*({b}) + ({S(k)}), 0)"])


@G.kind("find-the-mistake", 2, [((20000, 700), (50000, 200)), ((9000, 400), (15000, 250)), ((12000, 1300), (36000, 500))])
def _(a, b):
    k = Q(b[0] - a[0], a[1] - b[1])
    f = lambda t, v: t[0] + t[1] * v
    t = k + 10
    assert k.q == 1 and a[0] < b[0] and a[1] > b[1] and f(b, t) < f(a, t)
    return P(f"$x$ зургийг $A$ газар ${big(a[0])} + {a[1]}x$ төгрөгөөр, $B$ газар ${big(b[0])} + {b[1]}x$ төгрөгөөр хэвлэнэ. Марал хоёр үнэ $x = {k}$ үед тэнцэхийг зөв олоод, «$x < {k}$ үед $B$ хямд» гэж бичсэн нь буруу. $B$ газар $A$-гаас хямд байх бүх $x$-ийг тэнцэтгэл бишээр бичээрэй.", f"Shop $A$ prints $x$ pictures for ${big(a[0])} + {a[1]}x$ tugriks and shop $B$ for ${big(b[0])} + {b[1]}x$ tugriks. Maral found correctly that the prices are equal at $x = {k}$, but she wrote “$B$ is cheaper when $x < {k}$”, which is wrong. Write as an inequality all $x$ for which $B$ is cheaper than $A$.",
             f"$x > {k}$", [(f"$x \\ge {k}$", "arith", (f"$x = {k}$ үед хоёр үнэ тэнцүү, $B$ хямд биш.", f"At $x = {k}$ the prices are equal, so $B$ is not cheaper.")), (f"$x < {k}$", "arith", ("Энэ нь Маралын буруу хариу. $x = 0$ үед шалгаарай.", "That is Maral's wrong answer. Test it at $x = 0$.")), (f"$x > {k + b[1]}$", "arith", ("Тэнцэх утгаас арай их тоогоор шалгаарай. Тэнд ч $B$ хямд байна.", "Test a number a little above the equal point. $B$ is already cheaper there."))],
             (f"$x = {t}$ үед $A$: ${big(a[0])} + {a[1]} \\cdot {t} = {big(f(a, t))}$, $B$: ${big(b[0])} + {b[1]} \\cdot {t} = {big(f(b, t))}$. $B$ хямд тул $x > {k}$.", f"At $x = {t}$, $A$: ${big(a[0])} + {a[1]} \\cdot {t} = {big(f(a, t))}$ and $B$: ${big(b[0])} + {b[1]} \\cdot {t} = {big(f(b, t))}$. $B$ is cheaper, so $x > {k}$."),
             ("Тэнцэх утгын нэг талаас тоо аваад хоёр үнийг тооцоорой.", "Take a number on one side of the equal point and work out both prices."),
             [f"Eq({a[0]} + {a[1]}*{k}, {b[0]} + {b[1]}*{k})", f"{b[0]} + {b[1]}*{k + 1} < {a[0]} + {a[1]}*{k + 1}", f"{b[0]} + {b[1]}*{k - 1} > {a[0]} + {a[1]}*{k - 1}"])


@G.kind("find-the-mistake", 2, [((3, 9, 21), Q(1, 3), 1), ((2, 6, 14), Q(-1, 2), 6), ((4, 8, 12), Q(3, 2), -5)])
def _(xs, m, b):
    ys = [m * x + b for x in xs]
    assert all(v.q == 1 for v in ys)
    T = table(["$y$", *[n(v) for v in ys]], [["$x$", *[f"${v}$" for v in xs]]])
    im, ib = 1 / m, -b / m
    fr = F(f"{ys[1]} - {par(ys[0])}", f"{xs[1]} - {xs[0]}")
    return P(f"Сүхээ энэ хүснэгтээс шугаман функцийг {Y(im, ib)} гэж бичжээ.{T}Энэ буруу. Хүснэгтэд тохирох функцийг $y = mx + b$ хэлбэрээр бичээрэй.", f"From this table Sukhee wrote the linear function {Y(im, ib)}.{T}This is wrong. Write the function that fits the table in the form $y = mx + b$.",
             Y(m, b), [(Y(im, ys[0] - im * xs[0]), "run-over-rise"), (Y(-m, ys[0] + m * xs[0]), "slope-sign"), (Y(m, ys[0]), "b-wrong", (f"Хүснэгтийн эхний $y$-г $b$ гэж авчээ. Тэнд $x = {xs[0]}$.", f"The first $y$ in the table was taken for $b$. But there $x = {xs[0]}$."))],
             (f"Дээд мөр нь $y$, доод мөр нь $x$ бөгөөд Сүхээ сольж уншжээ. $m = {fr} = {rat(m)}$, $b = {ys[0]} - {par(m)} \\cdot {xs[0]} = {rat(b)}$.", f"The top row is $y$ and the bottom row is $x$, and Sukhee read them the other way round. $m = {fr} = {rat(m)}$ and $b = {ys[0]} - {par(m)} \\cdot {xs[0]} = {rat(b)}$."),
             ("Хүснэгтийн мөр бүрийн эхний нүдийг уншаарай.", "Read the first cell of each row of the table."),
             [f"Eq({S(m)}*{x} + ({S(b)}), {y})" for x, y in zip(xs, ys)])


@G.kind("find-the-mistake", 3, [(Q(1, 3), 2, "0.33", 600), (Q(2, 3), 5, "0.67", 900), (Q(1, 6), 4, "0.17", 1200)])
def _(m, b, rd, x):
    r = Q(rd)
    e = abs(r - m)
    v = e * x
    assert v.q == 1 and v
    hi, lo = max(m, r), min(m, r)
    return P(f"Анужин {Y(m, b)} загварын налалтыг зуутын орон хүртэл тоймлоод $y = {rd}x + {b}$ гэж бичжээ. Тэр «$y$-ийн утга хэзээ ч нэгээс илүү зөрөхгүй» гэж дүгнэсэн нь буруу. $x = {x}$ үед хоёр томьёоны $y$ утга яг хэдээр зөрөх вэ? Эерэг тоогоор бичээрэй.", f"Anujin rounded the slope of the model {Y(m, b)} to two decimal places and wrote $y = {rd}x + {b}$. She said, “The $y$ values never differ by more than one”, which is wrong. By exactly how much do the $y$ values of the two formulas differ at $x = {x}$? Write a positive number.",
             n(v), [(n(Q(x, 100)), "arith", ("Тоймлолтын алдааг бүтэн $0.01$ гэж авчээ. Яг зөрөө нь түүнээс бага.", "The rounding error was taken as a full $0.01$. The exact error is smaller.")), (n(e), "halfway", ("Энэ нь налалтуудын зөрөө. $x$-ээр үржүүлээрэй.", "That is the difference of the slopes. Multiply it by $x$.")), (n(v + b), "arith", ("$b$ хоёр томьёонд адилхан тул зөрөөнд орохгүй.", "$b$ is the same in both formulas, so it does not count in the difference."))],
             (f"Налалтуудын зөрөө ${rat(hi)} - {rat(lo)} = {rat(e)}$. $x = {x}$ үед ${rat(e)} \\cdot {x} = {v}$.", f"The slopes differ by ${rat(hi)} - {rat(lo)} = {rat(e)}$. At $x = {x}$ this makes ${rat(e)} \\cdot {x} = {v}$."),
             (f"${rd}$ гэсэн тоог бутархайгаар бичээд хоёр налалтын яг зөрөөг олоорой.", f"Write ${rd}$ as a fraction and find the exact difference of the two slopes."),
             [f"Eq(Abs({S(m)}*{x} + {b} - ({S(r)}*{x} + {b})), {v})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамтай бодлого", "Multi-step problems"),
         ("Шулуун дүрс, график, бодит нөхцөлд нуугдсан байна. Эхлээд налалтыг нь олоорой.", "The line is hidden in a shape, a graph or a real situation. Find its slope first."),
         ("Шугаман хамаарлыг талбай, периметртэй холбож олон алхмаар бодох.", "Join a linear relation with area or perimeter and solve in several steps."),
         ("Мэдэгдэж буй хоёр утгаас $k$-г, дараа нь $b$-г олно. Утгыг буцааж орлуулж шалгана.", "From two known values find $m$, then $b$. Put a value back to check."))


@H.kind("figure", 2, [(3, Q(1, 2), 2, 10), (Q(1, 2), 2, 1, 12), (4, -1, 1, 10)])
def _(p, q, r, X):
    p, q, r = Q(p), Q(q), Q(r)
    a = X * (r - q) / (p - q)
    ya, yb = p * a, r * X
    assert a.q == ya.q == yb.q == 1 and 0 < a < X and (yb - ya) / (X - a) == q
    top = max(ya, yb)
    kx, ky = 9 / X, 5.5 / float(top)
    pts = {"O": (0, 0), "A": (float(a) * kx, float(ya) * ky), "B": (9, float(yb) * ky), "X": (10.6, 0), "Y": (0, 6.6), "nx": (11, -.5), "ny": (-.55, 6.5)}
    fg = geo_fig(pts, [seg("O", "X"), seg("O", "Y"), seg("O", "A", color="accent"), seg("A", "B", color="accent"), seg("O", "B", dashed=True), note("nx", "x"), note("ny", "y")], show=["O", "A", "B"], height=180)
    eq = f"{rat(p)}x + {par(q)} \\cdot ({X} - x) = {yb}"
    return P(f"Зурагт координатын эх $O$ ба $A$, $B$ цэг байна. $OA$, $AB$, $OB$ шулууны налалт харгалзан ${rat(p)}$, ${rat(q)}$, ${rat(r)}$. $B$ цэгийн $x$ координат ${X}$. $A$ цэгийн координатыг олоорой. Зураг масштабгүй.", f"The figure shows the origin $O$ and the points $A$ and $B$. The lines $OA$, $AB$ and $OB$ have slopes ${rat(p)}$, ${rat(q)}$ and ${rat(r)}$ in this order. The $x$-coordinate of $B$ is ${X}$. Find the coordinates of $A$. The figure is not to scale.",
             w(a, ya), [(w(X - a, p * (X - a)), "arith", ("$A$-гаас $B$ хүртэлх хэвтээ зайг $A$-гийн $x$ координат гэж авчээ.", "The horizontal distance from $A$ to $B$ was taken for the $x$-coordinate of $A$.")), (w(ya, a), "axes-swapped"), (w(Q(X, 2), p * Q(X, 2)), "arith", (f"$A$ цэгийг $x = {rat(Q(X, 2))}$ дээр, яг дунд нь гэж үзжээ. $AB$-ийн налалтыг шалгаарай.", f"$A$ was taken exactly halfway, at $x = {rat(Q(X, 2))}$. Check the slope of $AB$."))],
             (f"$B$ цэгийн $y$ координат ${rat(r)} \\cdot {X} = {yb}$. $A$-гийн $x$ координатыг $x$ гэвэл $y$ нь ${lin(p, 0)}$. $A$-гаас $B$ хүртэл өөрчлөлтийг нэмбэл ${eq}$. Эндээс $x = {a}$, $y = {rat(p)} \\cdot {a} = {ya}$.", f"The $y$-coordinate of $B$ is ${rat(r)} \\cdot {X} = {yb}$. Let $x$ be the $x$-coordinate of $A$; then its $y$-coordinate is ${lin(p, 0)}$. Adding the change from $A$ to $B$ gives ${eq}$. So $x = {a}$ and $y = {rat(p)} \\cdot {a} = {ya}$."),
             ("Эхлээд $B$ цэгийн $y$ координатыг олоорой. Дараа нь $O$-оос $A$, $A$-гаас $B$ хүртэлх босоо өөрчлөлтүүдийг нэмээрэй.", "First find the $y$-coordinate of $B$. Then add the vertical changes from $O$ to $A$ and from $A$ to $B$."),
             [f"Eq({S(p)}*{a}, {ya})", f"Eq({S(r)}*{X}, {yb})", f"Eq(Rational({yb} - {ya}, {X} - {a}), {S(q)})"], fig=fg)


@H.kind("figure", 3, [(6, 4, 7, 14, 2), (8, 5, 9, 24, 4), (12, 3, 8, 21, 3)])
def _(ab, bc, X, top, ys):
    m, area = Q(ab, 2), ab * bc // 2
    assert m.q == 1 and bc < X < bc + ab and area < top and area % ys == 0
    per = 2 * (ab + bc)
    return P("$ABCD$ тэгш өнцөгтийн $B$ оройгоос $P$ цэг хөдөлж, эхлээд $BC$, дараа нь $CD$ талаар явна. $P$-ийн явсан зам $x$ см, $ABP$ гурвалжны талбай $y$ см². График хөдөлгөөний зөвхөн эхний хэсгийг харуулна. Тэгш өнцөгтийн периметрийг олоорой.", "A point $P$ starts at the corner $B$ of a rectangle $ABCD$ and moves along the side $BC$ and then along $CD$. $P$ has gone $x$ cm, and the area of triangle $ABP$ is $y$ cm². The graph shows only the first part of the motion. Find the perimeter of the rectangle.",
             u(per, "см", "cm"), [(u(2 * (m + bc), "см", "cm"), "halfway", (f"Налалт {W(m, 'acc')} $AB$ талын урт гэж авчээ. Гурвалжны талбайд $\\frac{{1}}{{2}}$ үржигдэхүүн бий.", f"The slope ${m}$ was taken for the length $AB$. The area of a triangle has a factor $\\frac{{1}}{{2}}$.")), (u(ab + bc, "см", "cm"), "halfway", ("Энэ нь зөвхөн хоёр талын нийлбэр.", "That is the sum of only two sides.")), (u(2 * (area + bc), "см", "cm"), "axes-swapped", (f"${area}$ бол $AB$ талын урт биш, талбай.", f"${area}$ is an area, not the length of $AB$."))],
             (f"$x = {bc}$ үед график эргэж хэвтээ болно. Энэ үед $P$ цэг $C$ оройд байгаа тул $BC = {bc}$ см. Эхний хэсэгт $y = \\frac{{1}}{{2}} \\cdot AB \\cdot x$ тул налалт нь $AB$-ийн тал: ${area} : {bc} = {m}$, $AB = {ab}$ см. Периметр $2 \\cdot ({ab} + {bc}) = {per}$ см.", f"At $x = {bc}$ the graph turns and becomes horizontal. Then $P$ is at the corner $C$, so $BC = {bc}$ cm. On the first part $y = \\frac{{1}}{{2}} \\cdot AB \\cdot x$, so the slope is half of $AB$: ${area} : {bc} = {m}$ and $AB = {ab}$ cm. The perimeter is $2 \\cdot ({ab} + {bc}) = {per}$ cm."),
             ("$P$ цэг $BC$ дээр байхад $AB$ суурь, $BP = x$ өндөр болно. $P$ цэг $CD$ дээр байхад өндөр өөрчлөгдөх үү?", "While $P$ is on $BC$, $AB$ is the base and $BP = x$ is the height. Does the height change while $P$ is on $CD$?"),
             [f"Eq(Rational({ab}*{bc}, 2), {area})", f"Eq(2*({ab} + {bc}), {per})"],
             fig=plane(x=(0, X), y=(0, top), xStep=1, yStep=ys, data=True, xLabel="x", yLabel="y", paths=[[(0, 0), (bc, area), (X, area)]]))


@H.kind("figure", 3, [("c", 20, 5, 9, 15), ("c", 24, 6, 10, 9), ("x", 30, 12, 7, 10)])
def _(ask, L, a, b, z):
    m, isc = Q(b - a, L), ask == "c"
    dist = Q(z) if isc else (z - a) / m
    clear = m * dist + a
    ground = Q(3, L) * dist  # the ground rises 3 m
    assert 0 < dist < L and dist.q == 1
    fs = []
    for t in ("м", "m"):
        low = -4.2 if isc else -1.6
        q = {"A": (0, 0), "B": (L, 3), "C": (0, a), "D": (L, 3 + b), "e": (0, low), "f": (L, low), "tt": (L / 2, low - 1.3), "ta": (-2, a / 2), "tb": (L + 2, 3 + b / 2)}
        o = [seg("A", "B"), seg("A", "C"), seg("B", "D"), seg("C", "D", color="accent"), note("ta", f"{a} {t}"), note("tb", f"{b} {t}"), seg("e", "f"), seg("A", "e", dashed=True), seg("B", "f", dashed=True), note("tt", f"{L} {t}")]
        if isc:
            q |= {"M": (dist, ground), "N": (dist, ground + clear), "h": (dist, -1.2), "i": (0, -1.2), "tm": (dist / 2, -2.5)}
            o += [seg("M", "N", dashed=True), seg("M", "h", dashed=True), seg("i", "h"), note("tm", f"{dist} {t}")]
        fs.append(geo_fig(q, o, show=["A", "B"] + (["M"] if isc else []), height=190))
    st = (f"Зурагт налуу газар дээр ${a}$ м өндөр $A$ шон, ${b}$ м өндөр $B$ шон босоогоор зогсоно. Хоорондох хэвтээ зай ${L}$ м. Газар жигд налуу, шонгуудын оройг холбосон кабель шулуун татагдсан.", f"In the figure two vertical posts, $A$ of height ${a}$ m and $B$ of height ${b}$ m, stand on ground that slopes evenly. The horizontal distance between them is ${L}$ m. The cable that joins their tops is pulled straight.")
    both = ("Кабель, газар хоёул шулуун тул хоорондох өндөр шугаман өөрчлөгдөнө", "The cable and the ground are both straight, so the height between them changes linearly")
    if isc:
        q = (f"$A$ шонгоос хэвтээ чиглэлд ${z}$ м зайд орших $M$ цэгт кабель газраас хэдэн метр өндөрт байх вэ?", f"How many metres above the ground is the cable at the point $M$, which is ${z}$ m from post $A$ measured horizontally?")
        ans = u(dec(clear), "м", "m")
        wr = [(u(dec(Q(a + b, 2)), "м", "m"), "plain-mean", ("Энэ нь яг дунд нь байх өндөр. $M$ дунд нь биш.", "That is the height exactly halfway. $M$ is not halfway.")), (u(dec(clear - a), "м", "m"), "start-ignored", ("$A$ шонгийн өндрийг тооцоогүй байна.", "The height of post $A$ is left out.")), (u(dec(b + a - clear), "м", "m"), "slope-sign", ("Өндрийн өөрчлөлтийг нөгөө шонгоос тоолжээ.", "The change in height was counted from the other post."))]
        why = (f"{both[0]}. Метр тутамд ${F(f'{b} - {a}', L)} = {rat(m)}$ м нэмэгдэнэ. ${a} + {rat(m)} \\cdot {z} = {dec(clear)}$ м.", f"{both[1]}. It grows by ${F(f'{b} - {a}', L)} = {rat(m)}$ m for each metre. ${a} + {rat(m)} \\cdot {z} = {dec(clear)}$ m.")
        ck = [f"Eq({a} + Rational({b - a}, {L})*{z}, {S(clear)})", f"Eq({a} + Rational({3 + b - a}, {L})*{z} - Rational(3, {L})*{z}, {S(clear)})"]
    else:
        q = (f"$A$ шонгоос хэвтээ чиглэлд хэдэн метр зайд кабель газраас яг ${z}$ м өндөрт байх вэ?", f"At what horizontal distance from post $A$, in metres, is the cable exactly ${z}$ m above the ground?")
        ans = u(dist, "м", "m")
        wr = [(u(L - dist, "м", "m"), "arith", ("Энэ нь нөгөө шонгоос хэмжсэн зай.", "That is the distance from the other post.")), (u(rat(Q(L, 2)), "м", "m"), "plain-mean", (f"Дунд нь өндөр ${dec(Q(a + b, 2))}$ м байна.", f"Halfway the height is ${dec(Q(a + b, 2))}$ m.")), (u(abs(z - a), "м", "m"), "halfway", ("Энэ нь өндрийн өөрчлөлт.", "That is the change in height."))]
        why = (f"{both[0]}: $A$-гаас $x$ метрт ${a} - {rat(-m)}x$ м. ${a} - {rat(-m)}x = {z}$, $x = {dist}$ м.", f"{both[1]}: $x$ metres from $A$ it is ${a} - {rat(-m)}x$ m. ${a} - {rat(-m)}x = {z}$, so $x = {dist}$ m.")
        ck = [f"Eq({a} + Rational({b - a}, {L})*{dist}, {z})"]
    return P(f"{st[0]} {q[0]}", f"{st[1]} {q[1]}", ans, wr, why,
             ("Кабель ба газрын хоорондох өндөр хэвтээ зайнаас хэрхэн хамаарах вэ? Хоёр шон дээр түүний утга мэдэгдэж байна.", "How does the height between the cable and the ground depend on the horizontal distance? Its values at the two posts are known."), ck, fig=tuple(fs))


@H.kind("multi-step", 3, [(7, 70, 9, 25, 20), (5, 35, 8, -3, 12), (9, 81, 11, 12, 25)])
def _(k, s, p, fp, q):
    mid = (k + 1) // 2
    v = Q(s, k)
    m = (fp - v) / (p - mid)
    b = v - m * mid
    r = m * q + b
    assert v.q == r.q == 1 and sum(m * i + b for i in range(1, k + 1)) == s
    fr = F(f"{fp} - {par(v)}", f"{p} - {mid}")
    return P(f"$f$ нь шугаман функц. $f(1) + f(2) + \\ldots + f({k}) = {s}$ ба $f({p}) = {fp}$. $f({q})$ утгыг олоорой.", f"$f$ is a linear function. $f(1) + f(2) + \\ldots + f({k}) = {s}$ and $f({p}) = {fp}$. Find the value of $f({q})$.",
             n(r), [(n(v), "halfway", (f"Энэ нь $f({mid})$.", f"That is $f({mid})$.")), (n(v + m * q), "arith", (f"Өөрчлөлтийг $x = 0$ үеэс тоолжээ. Мэдэгдэж буй утга $x = {mid}$ үеийнх.", f"The change was counted from $x = 0$. The known value is at $x = {mid}$.")), (n(Q(fp * q, p)), "arith", ("$f(x)$-ийг $x$-тэй шууд пропорционал гэж үзжээ.", "That treats $f(x)$ as directly proportional to $x$."))],
             (f"Утгууд тэнцүү алхмаар өөрчлөгдөх тул дундах $f({mid})$ нь дундажтай тэнцүү: ${s} : {k} = {v}$. Шулууны налалт $m = {fr} = {rat(m)}$. $f({q}) = {fp} + {par(m)} \\cdot ({q} - {p}) = {r}$.", f"The values change in equal steps, so the middle one, $f({mid})$, equals their mean: ${s} : {k} = {v}$. The slope is $m = {fr} = {rat(m)}$. $f({q}) = {fp} + {par(m)} \\cdot ({q} - {p}) = {r}$."),
             (f"$f(1)$ ба $f({k})$ хоёрын дундаж нь $x$-ийн ямар утганд харгалзах вэ?", f"For what $x$ is $f(x)$ the mean of $f(1)$ and $f({k})$?"),
             [f"Eq(Sum({S(m)}*x + ({S(b)}), (x, 1, {k})).doit(), {s})", f"Eq({S(m)}*{p} + ({S(b)}), {fp})", f"Eq({S(m)}*{q} + ({S(b)}), {r})"])


@H.kind("multi-step", 3, [(2, 9, 24), (-3, 14, 2), (Q(1, 2), 4, 16)])
def _(m, s1, s2):
    m, d = Q(m), s2 - s1
    dx = d / (1 + m)
    dy = m * dx
    r = abs(dx * dy) / 2
    big_ = abs(d * m * d) / 2
    assert dx.q == dy.q == r.q == 1 and dx > 0
    for x in (0, 3):  # any line with this slope gives the same triangle
        y = s1 - x
        assert (x + dx) + (y + dy) == s2
    return P(f"$A$, $B$ цэг налалт нь ${rat(m)}$ байх шулуун дээр оршино. $A$ цэгийн хоёр координатын нийлбэр ${s1}$, $B$ цэгийнх ${s2}$. $AB$ нь тэгш өнцөгт гурвалжны гипотенуз, катетууд нь координатын тэнхлэгүүдтэй параллель. Энэ гурвалжны талбай хэдэн квадрат нэгж вэ?", f"$A$ and $B$ lie on a line with slope ${rat(m)}$. The two coordinates of $A$ add up to ${s1}$ and those of $B$ to ${s2}$. $AB$ is the hypotenuse of a right triangle whose legs are parallel to the axes. What is the area of this triangle in square units?",
             n(r), [(n(2 * r), "halfway", ("Катетуудыг үржүүлсэн ч хагаслаагүй байна.", "The legs were multiplied, but the product was not halved.")), (n(big_), "arith", ("Нийлбэрийн өөрчлөлтийг $x$-ийн өөрчлөлт гэж авчээ. $y$ бас өөрчлөгдөнө.", "The change in the sum was taken for the change in $x$. But $y$ changes too.")), (n(dx), "halfway", ("Энэ нь зөвхөн хэвтээ катет.", "That is the horizontal leg only."))],
             (f"$x$ нэгээр ихсэхэд $y$-ийн өөрчлөлт ${rat(m)}$, нийлбэрийн өөрчлөлт $1 + {par(m)} = {rat(1 + m)}$. $A$-гаас $B$ хүртэл нийлбэр ${s2} - {s1} = {d}$ хэмжээгээр өөрчлөгдөх тул $x$-ийн өөрчлөлт ${d} : {par(1 + m)} = {dx}$, $y$-ийн өөрчлөлт ${rat(m)} \\cdot {dx} = {dy}$. Талбай ${F(f'{dx} \\cdot {abs(dy)}', 2)} = {r}$.", f"When $x$ grows by one, $y$ changes by ${rat(m)}$ and the sum by $1 + {par(m)} = {rat(1 + m)}$. From $A$ to $B$ the sum changes by ${s2} - {s1} = {d}$, so $x$ changes by ${d} : {par(1 + m)} = {dx}$ and $y$ by ${rat(m)} \\cdot {dx} = {dy}$. The area is ${F(f'{dx} \\cdot {abs(dy)}', 2)} = {r}$."),
             ("$x$ нэгээр ихсэхэд хоёр координатын нийлбэр хэдээр өөрчлөгдөх вэ?", "By how much does the sum of the two coordinates change when $x$ grows by one?"),
             [f"Eq({dx} + ({dy}), {d})", f"Eq({S(m)}*{dx}, {dy})", f"Eq(Rational(Abs({dx}*({dy})), 2), {r})"])


@H.kind("figure", 3, [(2, 1, 1, 7, 21), (Q(-1, 2), 8, -3, 5, 20), (3, -5, -4, 0, 14)])
def _(m, b, x1, x2, s):
    m = Q(m)
    h = Q(2 * s, x2 - x1)
    x = (h - b) / m
    assert h.q == x.q == 1
    h2 = Q(s, x2 - x1)
    return P(f"$ABC$ гурвалжны $C$ орой зурагт байгаа шулуун дээр, $x$ тэнхлэгээс дээш оршино. Гурвалжны талбай ${s}$ квадрат нэгж. $C$ оройн координатыг олоорой.", f"The vertex $C$ of triangle $ABC$ lies on the line in the figure, above the $x$-axis. The area of the triangle is ${s}$ square units. Find the coordinates of $C$.",
             w(x, h), [(w(h, x), "axes-swapped"), (w((h2 - b) / m, h2), "arith", ("Гурвалжны талбайн томьёоны хагасыг мартжээ.", "The half in the formula for the area of a triangle was forgotten.")), (w((-h - b) / m, -h), "arith", ("Энэ цэг $x$ тэнхлэгээс доош байна.", "This point is below the $x$-axis."))],
             (f"$AB = {x2-x1}$. ${F(f'{x2-x1} \\cdot h', 2)} = {s}$ тул өндөр $h = {h}$, өөрөөр хэлбэл $y = {h}$. Шулууны тэгшитгэл {Y(m, b)}. ${lin(m, b)} = {h}$, $x = {x}$.", f"$AB = {x2-x1}$. From ${F(f'{x2-x1} \\cdot h', 2)} = {s}$ the height is $h = {h}$, so $y = {h}$. The equation of the line is {Y(m, b)}. ${lin(m, b)} = {h}$, so $x = {x}$."),
             ("$AB$ суурь ба талбайгаас өндрийг олоорой. $C$-гийн нэг координат түүнтэй тэнцүү.", "Find the height from the base $AB$ and the area. One coordinate of $C$ is equal to it."),
             [f"Eq(Rational({x2 - x1}*{h}, 2), {s})", f"Eq({S(m)}*({x}) + ({b}), {h})"],
             fig=plane(x=(-6, 8), y=(-3, 9), lines=[(m, b)], points=[(x1, 0, "A"), (x2, 0, "B")]))


@H.kind("figure", 3, [(Q(1, 2), 6, 33), (Q(-3, 4), 4, 22), (Q(1, 4), 8, 32)])
def _(m, L, s):
    b = (s - m * Q(L * L, 2)) / L
    e = b + m * L
    assert b.q == 1 and b > 0 and e > 0
    h0, h1 = (3, 5.6) if m > 0 else (6, 2.6)
    pts = {"O": (0, 0), "X": (10.6, 0), "Y": (0, 7.6), "a": (0, h0), "e": (8, h1), "l": (8, 0), "z": (9.6, h1 + (h1 - h0) / 5), "nx": (11, -.5), "ny": (-.55, 7.5), "nl": (8, -.75)}
    fg = geo_fig(pts, [polygon("O", "l", "e", "a", fill=True), seg("O", "X"), seg("O", "Y"), seg("a", "z", color="accent"), seg("l", "e"), note("nx", "x"), note("ny", "y"), note("nl", L)], show=["O"], height=180)
    eq, dy = f"y = {rat(m)}x + b", m * L
    frac = F(f"b + (b {sg(dy)})", 2)
    return P(f"Зурагт ${eq}$ шулуун байна. Энэ шулуун, хоёр тэнхлэг ба $x = {L}$ шулуунаар хүрээлэгдсэн будсан хэсгийн талбай ${s}$ квадрат нэгж. $b$-г олоорой. Зураг масштабгүй.", f"The figure shows the line ${eq}$. The shaded part between this line, the two axes and the line $x = {L}$ has area ${s}$ square units. Find $b$. The figure is not to scale.",
             n(b), [(n(Q(s, L)), "halfway", ("Энэ нь трапецын дундаж өндөр, $x = 0$ үеийн өндөр биш.", "That is the average height of the trapezoid, not the height at $x = 0$.")), (n(e), "arith", (f"Энэ нь $x = {L}$ үеийн өндөр.", f"That is the height at $x = {L}$.")), (n(Q(s, L) - dy), "arith", (f"Дундаж өндрөөс бүтэн өөрчлөлтийг хасжээ. Дундаж өндөр $x = {rat(Q(L, 2))}$ үед байна, $x = {L}$ үед биш.", f"The full change was taken away from the average height. The average height is at $x = {rat(Q(L, 2))}$, not at $x = {L}$.")), (n(2 * b), "halfway", ("Энэ нь $2b$.", "That is $2b$."))],
             (f"Босоо талууд нь $b$ ба $b {sg(dy)}$, хоорондох зай ${L}$. ${frac} \\cdot {L} = {s}$, $2b {sg(dy)} = {rat(Q(2*s, L))}$, $b = {b}$.", f"The vertical sides are $b$ and $b {sg(dy)}$, and they are ${L}$ apart. ${frac} \\cdot {L} = {s}$, $2b {sg(dy)} = {rat(Q(2*s, L))}$, so $b = {b}$."),
             ("Будсан хэсэг нь трапец. Хоёр босоо талыг $b$-ээр илэрхийлээрэй.", "The shaded part is a trapezoid. Express its two vertical sides in terms of $b$."),
             [f"Eq(Rational({L}, 2)*({b} + {b} + {S(m)}*{L}), {s})", f"Eq(integrate({S(m)}*x + {b}, (x, 0, {L})), {s})"], fig=fg)


# ---------------------------------------------------------------- Challenge
Z_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Санаагаа өөрөө олох бодлого.", "Problems where you find the idea yourself."),
          ("Шулууны тухай мэдлэгээ шинэ нөхцөлд хэрэглэх.", "Use what you know about lines in a new setting."),
          ("Зураг зурж, хэд хэдэн тодорхой тоогоор туршаад дүгнэлт гаргана.", "Draw a picture, try a few numbers, then draw a conclusion."))


@Z_.kind("multi-step", 4, [(6, 9, 50), (4, 10, 35), (15, 10, 64)])
def _(a, b, N):
    g = math.gcd(a, b)
    ok = [c for c in range(1, N + 1) if any((c - a * x) % b == 0 for x in range(b))]
    k = len(ok)
    assert ok == [c for c in range(1, N + 1) if c % g == 0] and k == N // g
    pos = sum(1 for c in range(1, N + 1) if any(c - a * x > 0 and (c - a * x) % b == 0 for x in range(1, N)))
    left = f"{a}x + {b}y"
    red = raw(a // g, b // g, 1)
    x0 = next(x for x in range(b // g) if (1 - a // g * x) % (b // g) == 0)
    sol = (x0, (1 - a // g * x0) // (b // g))
    return P(f"$c$ нь $1$-ээс ${N}$ хүртэлх натурал тоо бөгөөд ${left} = c$ шулуун дээр хоёр координат нь бүхэл тоо байх цэг бий. Ийм хэдэн $c$ байх вэ?", f"$c$ is a natural number from $1$ to ${N}$, and the line ${left} = c$ has a point whose coordinates are both integers. How many such $c$ are there?",
             n(k), [(n(N), "arith", (f"Бүх $c$ болохгүй. Жишээ нь $c = 1$ үед шалгаарай: $x$, $y$ бүхэл бол зүүн тал {W(g, 'dat')} хуваагдана.", f"Not every $c$ works. Test $c = 1$: if $x$ and $y$ are integers, the left side is divisible by ${g}$.")), (n(pos), "arith", ("Зөвхөн эерэг координаттай цэгийг тоолжээ. Сөрөг бүхэл тоо, тэг бас болно.", "That counts only points with positive coordinates. Negative integers and zero are allowed too.")), (n(k - 1), "count-off")],
             (f"$x$, $y$ бүхэл бол ${left}$ нь {W(g, 'dat')} хуваагдана. ${red}$ шулуун бүхэл координаттай ${pt(*sol)}$ цэгийг дайрна. Координатуудыг үржүүлбэл {W(g, 'dat')} хуваагдах $c$ бүр тохирно. $1$-ээс ${N}$ хүртэл {W(g, 'dat')} хуваагддаг ${k}$ тоо бий.", f"If $x$ and $y$ are integers, ${left}$ is divisible by ${g}$. The line ${red}$ passes through ${pt(*sol)}$, which has integer coordinates. Multiplying these coordinates shows that every $c$ divisible by ${g}$ works. From $1$ to ${N}$ there are ${k}$ numbers divisible by ${g}$."),
             ("$x$, $y$ бүхэл үед зүүн тал ямар тоонд заавал хуваагдах вэ?", "When $x$ and $y$ are integers, what number must divide the left side?"),
             [f"Eq(floor(Rational({N}, {g})), {k})", f"Eq(gcd({a}, {b}), {g})", f"Eq({a}*({sol[0]}) + {b}*({sol[1]}), {g})"])


@Z_.kind("reverse", 4, [(2, 3, 5, 9), (1, 8, 10, 11), (2, 3, 8, 13)])
def _(a, b, c, d):
    N = (a, b, c, d)
    al = {Q(q[3] - q[1], q[2] - q[0]) for q in itertools.permutations(N)}  # every way to fill (x1, y1), (x2, y2)
    r = max(al)
    pr = [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
    val = [max(Q(q[1] - q[0], p[1] - p[0]), Q(p[1] - p[0], q[1] - q[0])) for p, q in pr]
    assert max(val) == r and len(set(val)) == 3 and all(v > 0 for v in val)
    order = [sorted(t, key=lambda z: z[1] - z[0]) for t in pr]  # (run, rise)
    run, rise = order[val.index(r)]
    A_, B_ = (run[0], rise[0]), (run[1], rise[1])
    wide, twice = val[2], Q(d - a, min(b - a, c - b, d - c))
    third = val[1]
    assert twice not in val and r != wide
    ls = f"${a}$, ${b}$, ${c}$, ${d}$"
    cases = ", ".join(f"${F(f'{t[1][1]} - {t[1][0]}', f'{t[0][1]} - {t[0][0]}')} = {rat(v)}$" for t, v in zip(order, val))
    return P(f"$A$, $B$ хоёр цэгийн нийт дөрвөн координат нь {ls} гэсэн тоонууд. Тоо бүрийг яг нэг удаа ашиглана, байрлалыг нь дураараа тогтооно. $AB$ шулууны налалтын хамгийн их утгыг олоорой.", f"The four coordinates of two points $A$ and $B$ are the numbers {ls}. Each number is used exactly once, in any place you like. Find the greatest possible slope of the line $AB$.",
             n(r), [(n(wide), "arith", ("Босоо өөрчлөлтийг хамгийн их болгожээ. Хэвтээ өөрчлөлт бага байх нь энд илүү ашигтай.", "The vertical change was made as large as possible. Here a small horizontal change helps more.")), (n(third), "arith", ("Үүнээс их налалт гарна. Тоонуудыг өөрөөр хосолж үзээрэй.", "A greater slope is possible. Pair the numbers in another way.")), (n(twice), "arith", ("Нэг тоог хоёр удаа ашигласан байна. Тоо бүрийг нэг л удаа ашиглана.", "One number was used twice. Each number is used only once."))],
             (f"Дөрвөн тоог хоёр хос болгоно: нэг хосын зөрүү хэвтээ, нөгөөгийнх нь босоо өөрчлөлт болно. Хослох гурван арга бий. Их зөрүүг багад нь хуваавал {cases}. Хамгийн их нь ${rat(r)}$. Жишээлбэл $A{pt(*A_)}$, $B{pt(*B_)}$.", f"Split the four numbers into two pairs: the difference of one pair is the horizontal change and that of the other is the vertical change. There are three ways to pair them. Dividing the larger difference by the smaller gives {cases}. The greatest is ${rat(r)}$. For example, $A{pt(*A_)}$ and $B{pt(*B_)}$."),
             ("Нэг хос тоо $x$ координат, нөгөө хос нь $y$ координат болно. Хэдэн янзаар хосолж болох вэ?", "One pair of numbers gives the $x$-coordinates and the other the $y$-coordinates. In how many ways can they be paired?"),
             [f"Eq(Max({', '.join(S(v) for v in sorted(al))}), {S(r)})", f"Eq(Rational({B_[1]} - {A_[1]}, {B_[0]} - {A_[0]}), {S(r)})"])


GATES = [[(1, 2, 5), (3, 1, 4), (7, 5, 9)], [(1, 1, 3), (4, 3, 6), (8, 4, 6)], [(2, 1, 5), (5, 4, 8), (9, 5, 7)]]


@Z_.kind("figure", 4, [0, 1, 2])
def _(k):
    gt = GATES[k]
    mx = {(i, j): Q(gt[j][2] - gt[i][1], gt[j][0] - gt[i][0]) for i, j in itertools.combinations(range(3), 2)}
    (i, j), m = min(mx.items(), key=lambda t: t[1])
    b = gt[i][1] - m * gt[i][0]
    assert all(lo <= m * x + b <= hi for x, lo, hi in gt)
    for t in range(1, 80):  # no steeper line meets all three
        s = m + Q(t, 40)
        assert max(lo - s * x for x, lo, hi in gt) > min(hi - s * x for x, lo, hi in gt)
    others = sorted({v for v in mx.values() if v != m})
    assert len(others) == 2
    p, q = (gt[i][0], gt[i][1]), (gt[j][0], gt[j][2])
    low = Q(gt[2][1] - gt[0][1], gt[2][0] - gt[0][0])
    ls = ", ".join(n(mx[t]) for t in sorted(mx))
    miss = ("Ийм налалттай туяа хоёр хаалгаар гарч болох ч гурвуулангаар нь гарахгүй.", "A beam with this slope can pass two of the gates, but not all three.")
    return P("Зургийн гурван босоо хэрчим гурван хаалга болно. Лазерын шулуун туяа гурван хаалгаар бүгдээр нь гарна. Туяа хаалганы үзүүрийг дайрч болно. Туяаны налалтын хамгийн их утгыг олоорой.", "The three vertical segments in the figure are gates. A straight laser beam passes through all three gates. It may pass through the end of a gate. Find the greatest possible slope of the beam.",
             n(m), [(n(v), "arith", miss) for v in others] + [(n(low), "arith", ("Захын хоёр хаалганы доод үзүүрийг холбожээ. Илүү эгц туяа бий.", "That joins the lower ends of the outer gates. A steeper beam is possible."))],
             (f"Хоёр хаалгаар гарах хамгийн эгц туяа зүүн хаалганы доод үзүүрээс баруун хаалганы дээд үзүүр рүү явна. Гурван хос хаалганд энэ налалт {ls}. Гурвуулангаар нь гарах туяаны налалт эдгээрийн хамгийн багаас их байж чадахгүй. ${pt(*p)}$ ба ${pt(*q)}$ цэгийг дайрсан туяа үлдсэн хаалгаар ч гарна, иймд хариу ${rat(m)}$.", f"The steepest beam through two gates goes from the lower end of the left gate to the upper end of the right one. For the three pairs of gates this slope is {ls}. A beam through all three cannot be steeper than the smallest of these. The beam through ${pt(*p)}$ and ${pt(*q)}$ also passes the remaining gate, so the answer is ${rat(m)}$."),
             ("Эхлээд хоёр хаалгыг авч, хамгийн эгц туяа ямар хоёр үзүүрээр явахыг олоорой.", "First take two gates and find the two ends through which the steepest beam goes."),
             [f"Eq(Min({', '.join(S(v) for v in mx.values())}), {S(m)})"] + [f"({lo} <= {S(m * x + b)}) & ({S(m * x + b)} <= {hi})" for x, lo, hi in gt],
             fig=plane(x=(0, 10), y=(0, 10), paths=[[(x, lo), (x, hi)] for x, lo, hi in gt], points=[(x, y) for x, lo, hi in gt for y in (lo, hi)]))


@Z_.kind("figure", 4, [(Q(1, 2), 2, 8, 18, 5, 45), (Q(1, 5), 3, 6, 12, 15, 90), (Q(2, 5), 6, 4, 14, 5, 60)])
def _(v, L, d1, d2, ys, top):
    t1, t2 = Q(d1 + L) / v, Q(d2 + L) / v
    assert t1.q == t2.q == 1 and t1 % ys == 0 and t2 % ys == 0 and t2 <= top
    t1, t2 = int(t1), int(t2)
    return P("Крантанд хоосон хоолой холбожээ. Крантыг нээхэд ус тогтмол хурдтай урсаж, эхлээд хоолойг дүүргээд, дараа нь хувинд орно. $x$ литрийн хувин крант нээснээс хойш $y$ секундийн дараа дүүрнэ. График үүнийг өөр өөр хэмжээтэй хувингийн хувьд харуулна. Крант нээх бүрд хоолой хоосон байна. Хоолойд хэдэн литр ус багтах вэ?", "An empty hose is joined to a tap. When the tap is opened, water flows at a constant rate, first fills the hose and then runs into a bucket. A bucket of $x$ litres is full $y$ seconds after the tap is opened. The graph shows this for buckets of different sizes. The hose is empty each time the tap is opened. How many litres of water does the hose hold?",
             u(L, "литр", "litres"), [(u(dec(v), "литр", "litres"), "halfway", ("Энэ нь нэг секундэд урсах ус.", "That is the water that flows in one second.")), (u(Q(L) / v, "литр", "litres"), "halfway", ("Энэ нь секунд: хоолой дүүрэх хугацаа.", "That is a number of seconds: the time in which the hose fills.")), (u(v * t1, "литр", "litres"), "arith", ("Энэ нь эхний цэгт урссан нийт ус. Хувингийн багтаамжийг хасаарай.", "That is all the water that has flowed at the first point. Take away the size of the bucket."))],
             (f"Хувин ${d2} - {d1} = {d2-d1}$ литрээр том бол ${t2} - {t1} = {t2-t1}$ секунд илүү орно. Нэг секундэд ${d2-d1} : {t2-t1} = {dec(v)}$ литр урсана. ${d1}$ литрийн хувин дүүрэх ${t1}$ секундэд ${dec(v)} \\cdot {t1} = {v*t1}$ литр урсана. Энэ нь хувин ба хоолойд байгаа ус: ${v*t1} - {d1} = {L}$ литр.", f"A bucket that is ${d2} - {d1} = {d2-d1}$ litres larger takes ${t2} - {t1} = {t2-t1}$ seconds more. In one second ${d2-d1} : {t2-t1} = {dec(v)}$ litres flow. In the ${t1}$ seconds for a bucket of ${d1}$ litres, ${dec(v)} \\cdot {t1} = {v*t1}$ litres flow. That is the water in the bucket and the hose together: ${v*t1} - {d1} = {L}$ litres."),
             ("Графикийн хоёр цэгийг харьцуулаад, нэг секундэд хэдэн литр урсахыг олоорой.", "Compare the two points of the graph and find how many litres flow in one second."),
             [f"Eq(Rational({d1} + {L}, {t1}), Rational({d2} + {L}, {t2}))", f"Eq(Rational({d1} + {L}, {t1}), {S(v)})"],
             fig=plane(x=(0, 20), y=(0, top), xStep=2, yStep=ys, data=True, xLabel="x", yLabel="y", paths=[[(d1, t1), (d2, t2)]], points=[(d1, t1), (d2, t2)]))


@Z_.kind("figure", 4, [(2, 3), (-1, -4), (Q(1, 2), 1)])
def _(x0, y0):
    x0 = Q(x0)
    e = [(m, y0 - x0 * m) for m in (0, 2 if x0.q == 2 else 1)]
    assert all(v.q == 1 for _, v in e)
    bm = lin(-x0, y0, "m")
    fin = f"y = m(x {sg(-x0)}) {sg(y0)}"
    return P("Зургийн хэвтээ тэнхлэгт $m$, босоо тэнхлэгт $b$ байна. Зургийн шулууны $(m,\\ b)$ цэг бүр нэг $y = mx + b$ шулууныг заана. Ингэж гарсан бүх шулуун нэг цэгийг дайрна. Тэр цэгийн $(x,\\ y)$ координатыг олоорой.", "In the figure the horizontal axis is $m$ and the vertical axis is $b$. Every point $(m,\\ b)$ of the line in the figure stands for one line $y = mx + b$. All the lines made in this way pass through one common point. Find its coordinates $(x,\\ y)$.",
             w(x0, y0), [(w(-x0, y0), "slope-sign", ("$x$-ийн тэмдэг буруу байна. Зургийн шулууны хоёр цэгээр шалгаарай.", "The sign of $x$ is wrong. Test with two points of the line in the figure.")), (w(0, y0), "arith", (f"Энэ цэгийг зөвхөн $b = {y0}$ байх шулуун дайрна.", f"Only the line with $b = {y0}$ passes through this point.")), (w(y0, x0), "axes-swapped"), (w(y0 / x0, 0), "arith", ("Энэ нь зургийн шулуун $m$ тэнхлэгийг огтлох цэг.", "That is where the line in the figure meets the $m$-axis."))],
             (f"Зургийн шулуунаас ${pt(*e[0])}$ ба ${pt(*e[1])}$ цэгийг авбал {Y(*e[0])} ба {Y(*e[1])} шулуун гарна. Эдгээр нь ${pt(x0, y0)}$ цэгт огтлолцоно. Зургийн шулуун дээр $b = {bm}$ тул $y = mx + b$ нь ${fin}$ болно. $x = {rat(x0)}$ үед $m$ ямар ч байсан $y = {y0}$.", f"The points ${pt(*e[0])}$ and ${pt(*e[1])}$ of the line in the figure give the lines {Y(*e[0])} and {Y(*e[1])}. These meet at ${pt(x0, y0)}$. On the line in the figure $b = {bm}$, so $y = mx + b$ becomes ${fin}$. At $x = {rat(x0)}$ this gives $y = {y0}$ whatever $m$ is."),
             ("Зургийн шулуунаас хоёр цэг аваад, тэдгээрийн заасан хоёр шулууны тэгшитгэлийг бичээрэй.", "Take two points of the line in the figure and write the equations of the two lines they stand for."),
             [f"Eq({m}*{S(x0)} + ({S(y0 - x0 * m)}), {y0})" for m in (-2, 0, 3, 7)],
             fig=tuple(plane(x=(-6, 6), y=(-6, 6), xLabel=t, yLabel="b", lines=[(-x0, y0)]) for t in ("k ", "m ")))


PARTS = [A, B, C, D, E, FF, G, H, Z_]
