# -*- coding: utf-8 -*-
"""Integrated Math 1 · Exponential functions and growth.

Skill: see that a quantity is multiplied by the same number at every step, turn a
percent, a drawing, a table or a story into y = a * b^x, read and extend its graph,
and set it against a line.
What goes wrong: the lost part taken for the factor, percents added, the total factor
of several steps taken for b, a number that is not at x = 0 taken for a, the time not
divided by the period, a negative exponent read as a negative number, a table judged
by its first few rows.
Can do it: find a model in a figure, change its units or its starting point, find by
powers and tables when a condition first holds, and say why a claim fails.
No logarithms: an exponent is found by powers, a table or a graph.
"""
import math
import re

from bank_kit import (WHY, F, P, Part, Q, S, W, arc, big, circle, dec, geo_fig, note, par, plane, polygon, rat, seg, table)  # noqa: F401
from graph_kit import GREY, gf

UNIT, PREFIX = "exponential-functions", "im1-ex"
TITLE = ("Илтгэгч функц ба өсөлт", "Exponential Functions & Growth")
BLURB = ("Өсөлт ба бууралтын үржүүлэгч, илтгэгч функцийн график, шугаман ба илтгэгч өөрчлөлтийг жиших, зураг, хүснэгт, өгүүлбэрээс загвар байгуулах.",
         "Growth and decay factors, graphs, linear against exponential change, and models built from figures, tables and stories.")
MASTERY = {
    "skill": ("Алхам бүрд ижил тоогоор үржигдэх өөрчлөлтийг таньж, $y = a \\cdot b^x$ загвараар бичиж, графиктай нь холбон хэрэглэнэ.",
              "Recognise change that multiplies by the same number at every step, write it as $y = a \\cdot b^x$ and use it together with its graph."),
    "mistakes": [
        ("Алдсан хэсгийг үржүүлэгч гэж авах: $15\\%$ буурахад $0.85$ биш, $0.15$ гэх.", "Taking the lost part for the factor: $0.15$ instead of $0.85$ for a fall of $15\\%$."),
        ("Дараалсан хувиудыг нэмэх.", "Adding percents that act one after another."),
        ("Хэд хэдэн алхмын нийт үржүүлэгчийг $b$ гэж авах.", "Taking the total factor of several steps for $b$."),
        ("$x = 0$ биш үеийн утгыг $a$ гэж авах.", "Taking a value that does not belong to $x = 0$ for $a$."),
        ("Хугацааг үед хуваахгүй шууд илтгэгчид бичих.", "Writing the time in the exponent without dividing by the period."),
        ("Эхний хэдэн алхмаар нь дүгнэж, илтгэгч өсөлт шугаманыг гүйцэхийг анзаарахгүй байх.", "Judging by the first few steps and missing that exponential growth overtakes a line."),
    ],
    "canDo": ("Зураг, хүснэгт, өгүүлбэрээс илтгэгч загвар байгуулж, нэгж эсвэл эхлэх мөчийг нь сольж, нөхцөл анх биелэх мөчийг зэрэг, хүснэгтээр олно.",
              "Build an exponential model from a figure, a table or a story, change its units or its starting point, and find by powers or a table when a condition first holds."),
}
WHY.update({
    "lost-part": ("Энэ нь алдсан хэсэг. Үржүүлэгч бол үлдэх хэсэг.", "That is the part lost. The factor is the part that stays."),
    "adds-steps": ("Алхам бүрд ижил тоо нэмжээ. Энд алхам бүрд ижил тоогоор үржүүлнэ.", "The same number was added at every step. Here every step multiplies by the same number."),
    "one-off": ("Алхмын тоо нэгээр зөрсөн байна.", "The number of steps is off by one."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "reversed": ("Дараалал эсрэгээрээ байна.", "The order is the wrong way round."),
    "wrong-way": ("Чиглэлийг эсрэгээр авчээ.", "The direction is the wrong way round."),
    "example": ("Хэд хэдэн жишээ авч шалгаарай.", "Take several examples and check."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    v = Q(v)
    return f"${big(v)}$" if v.q == 1 else f"${rat(v)}$"


def d(v):
    return f"${dec(v)}$"


def pc(v):
    return f"${dec(v)}\\%$"


def u(v, mn, en):
    v = big(v) if Q(v).q == 1 else dec(v)
    return (f"${v}$ {mn}", f"${v}$ {en}")


def pw(b, x):
    """A power with brackets round a fraction."""
    b = Q(b)
    return (f"{b}" if b.q == 1 else f"\\left({rat(b)}\\right)") + f"^{x if len(str(x)) == 1 else '{' + str(x) + '}'}"


def ex(a, b, x="x"):
    """a \\cdot b^x."""
    return (f"{big(a) if Q(a).q == 1 else rat(a)} \\cdot " if a != 1 else "") + pw(b, x)


def eq(a, b, x="x", y="y"):
    return f"${y} = {ex(a, b, x)}$"


def flt(a, b):
    return lambda x: float(a) * float(b) ** x


def chain(order):
    return "$" + " < ".join(order) + "$"


def ls(v):
    return ",\\ ".join(rat(x) for x in v)


def cells(v):
    return [f"${rat(x)}$" for x in v]


def dotted(fig):
    """Points of gf whose names start with d are shown as dots without a letter."""
    for p in fig["geo"]["points"]:
        if re.fullmatch(r"d\d", p["id"]):
            p["label"] = " "
    return fig


ASN = (("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"))
ASK = ("Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", "How often is this true? Answer with one of the three words “always”, “sometimes”, “never”.")


def asn(mn, en, k, why, hint, wr, check):
    """wr: feedback for the two other words, in the order of ASN."""
    rest = [w for i, w in enumerate(ASN) if i != k]
    return P(f"«{mn}» {ASK[0]}", f"“{en}” {ASK[1]}", ASN[k], [*[(w, "example", t) for w, t in zip(rest, wr)], (("мэдэх боломжгүй", "cannot be known"), "example")], why, hint, check)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Өсөлт ба бууралтын үржүүлэгч", "Growth and decay factors"),
         ("$y = a \\cdot b^x$ загварт $b$ нь нэг алхамд үржүүлэх тоо, өөрөөр хэлбэл нэг алхмын дараа үлдэх хэсэг.", "In $y = a \\cdot b^x$ the factor $b$ is what one step multiplies by: the part that is there after the step."),
         ("Хувь, зураг, нөхцөлөөс нэг алхмын үржүүлэгчийг олж хэрэглэх.", "Find the factor of one step from a percent, a figure or a condition and use it."),
         ("$p\\%$ өсвөл $b = 1 + \\frac{p}{100}$, $p\\%$ буурвал $b = 1 - \\frac{p}{100}$.", "A rise of $p\\%$ gives $b = 1 + \\frac{p}{100}$, a fall of $p\\%$ gives $b = 1 - \\frac{p}{100}$."))


@A.kind("compare", 1, [((900, "1.08"), (50, "0.7"), (2000, "0.85"), (7, "1.2")), ((60, "0.95"), (4, "1.5"), (300, "0.6"), (25, "1.1")), ((12, "2"), (800, "0.1"), (45, "1.25"), (5, "0.65"))])
def _(*m):
    a, b = [Q(x[0]) for x in m], [Q(x[1]) for x in m]
    by = lambda key, r=False: chain(["ABCD"[i] for i in sorted(range(4), key=key, reverse=r)])
    p = [abs(x - 1) * 100 for x in b]
    assert len(set(p)) == 4
    t = table(["", "$y$"], [[f"${'ABCD'[i]}$", f"${m[i][0]} \\cdot {m[i][1]}^x$"] for i in range(4)])
    o = sorted(range(4), key=lambda i: p[i])
    return P(f"$x$ нэгээр ихсэхэд дөрвөн хэмжигдэхүүн тус бүр тогтмол хувиар өөрчлөгдөнө.{t}Өссөн, буурсныг ялгахгүйгээр зөвхөн өөрчлөлтийн хувийг жишиж, үсгүүдийг багаас их рүү $<$ тэмдгээр холбож бичээрэй.",
             f"Each time $x$ goes up by one, each of four quantities changes by a fixed percent.{t}Compare only the sizes of these percents, whether up or down, and write the letters from the smallest to the largest with $<$ signs.",
             by(lambda i: p[i]), [(by(lambda i: b[i]), "by-factor", ("$b$ тоонуудыг жишжээ. Хувь нь $b$ ба $1$ хоёрын зөрүүгээс гарна.", "That compares the numbers $b$. The percent comes from the difference between $b$ and $1$.")), (by(lambda i: a[i]), "by-start", ("Эхний утгуудыг жишжээ. Хувийн өөрчлөлт эхний утгаас хамаарахгүй.", "That compares the starting values. The percent change does not depend on them.")), (by(lambda i: p[i], True), "reversed")],
             ("Хувь: " + ", ".join(f"${'ABCD'[i]}$: {pc(p[i])}" for i in range(4)) + f". Иймд {by(lambda i: p[i])}.", "The percents: " + ", ".join(f"${'ABCD'[i]}$: {pc(p[i])}" for i in range(4)) + f". So {by(lambda i: p[i])}."),
             ("$b$ нь $1$-ээс хэдээр зөрж байгааг хараарай.", "See how far $b$ is from $1$."),
             [f"{S(p[i])} < {S(p[j])}" for i, j in zip(o, o[1:])])


@A.kind("figure", 1, [(12, 15), (10, 8), (10, 16)])
def _(h, k):
    p = Q(abs(k - h), h) * 100
    up = k > h
    return P(f"Хоёр баганын зүүн нь өнгөрсөн жилийн, баруун нь энэ жилийн ургацыг үзүүлнэ. Багана хоёулаа доод шугамаас эхэлнэ. Торны нэг нүд хэдэн тонн болохыг бичээгүй. Ургац хэдэн хувиар {'өссөн' if up else 'буурсан'} бэ?",
             f"The left bar shows last year's harvest and the right bar this year's. Both bars start at the bottom line. It is not written how many tonnes one square of the grid stands for. By what percent did the harvest {'grow' if up else 'fall'}?",
             pc(p), [(pc(Q(abs(k - h), k) * 100), "wrong-base", ("Шинэ баганад хуваажээ. Өөрчлөлтийн хувийг өмнөх утгаас бодно.", "That divides by the new bar. A percent change is taken from the old value.")), (pc(abs(k - h)), "squares", ("Энэ нь өөрчлөлтийн нүдний тоо. Түүнийг хуучин баганын өндөртэй жишээрэй.", "That is the change in squares. Compare it with the height of the old bar.")), (pc(Q(k, h) * 100), "whole-factor", ("Энэ нь шинэ ургац өнгөрсөн жилийнхийн хэдэн хувь болохыг хэлнэ. Өөрчлөлтийг олоорой.", "That says what percent of last year's harvest the new one is. Find the change."))],
             (f"Өндөр нь ${h}$ ба ${k}$ нүд. Үржүүлэгч ${k} : {h} = {dec(Q(k, h))}$ тул өөрчлөлт {pc(p)}.", f"The heights are ${h}$ and ${k}$ squares. The factor is ${k} : {h} = {dec(Q(k, h))}$, so the change is {pc(p)}."),
             ("Нэг нүдний утга хэрэггүй: хоёр өндрийн харьцааг олоорой.", "The value of a square is not needed: find the ratio of the two heights."),
             [f"Eq({h}*(1{'+' if up else '-'}{S(p)}/100), {k})"],
             fig=plane(x=(0, 24), y=(0, 17), bare=True, regions=[[(3, 0), (9, 0), (9, h), (3, h)], [(14, 0), (20, 0), (20, k), (14, k)]]))


@A.kind("figure", 2, [(72,), (90,), (144,)])
def _(g):
    b = 1 - Q(g, 360)
    t = math.radians
    pts = {"O": (0, 0), "A": (2 * math.cos(t(90)), 2 * math.sin(t(90))), "B": (2 * math.cos(t(90 - g)), 2 * math.sin(t(90 - g))), "t": (0.95 * math.cos(t(90 - g / 2)), 0.95 * math.sin(t(90 - g / 2)))}
    return P(f"Саванд ус нэмэхгүйгээр өдөр бүр байгаа усныхаа ижил хэсгийг хэрэглэнэ. Зурагт бүтэн дугуй нь өдрийн эхэнд байсан усыг, будсан сектор нь тэр өдөр хэрэглэснийг үзүүлнэ. $n$ өдрийн дараах усны хэмжээ $y = a \\cdot b^n$ бол $b$-г аравтын бутархайгаар бичээрэй.",
             f"No water is added to a tank, and every day the same part of the water in it is used. In the figure the whole circle is the water at the start of a day and the shaded sector is what is used that day. After $n$ days the amount of water is $y = a \\cdot b^n$. Write $b$ as a decimal.",
             d(b), [(d(1 - b), "lost-part", ("Энэ нь хэрэглэсэн хэсэг. Үржүүлэгч бол үлдэх хэсэг.", "That is the part used. The factor is the part that stays.")), (d(2 - b), "grows", ("Энэ үржүүлэгчээр ус нэмэгдэнэ.", "With that factor the water would increase.")), (d(Q(g, 100)), "degrees", ("Градусыг хувь мэт уншжээ. Бүтэн тойрог $360^\\circ$.", "The degrees were read as a percent. A full circle is $360^\\circ$."))],
             (f"Хэрэглэсэн хэсэг $\\frac{{{g}}}{{360}} = {dec(1 - b)}$, үлдэх хэсэг $b = 1 - {dec(1 - b)} = {dec(b)}$.", f"The part used is $\\frac{{{g}}}{{360}} = {dec(1 - b)}$ and the part left is $b = 1 - {dec(1 - b)} = {dec(b)}$."),
             ("Дугуйн будаагүй хэсэг юуг үзүүлж байна вэ?", "What does the white part of the circle show?"),
             [f"Eq(Rational({360 - g}, 360), {S(b)})"],
             fig=geo_fig(pts, [arc("O", 2, 90 - g, 90, sector=True, fill=True), circle("O", 2), seg("O", "A"), seg("O", "B"), note("t", f"{g}°")], height=150))


@A.kind("multi-step", 2, [(60, 75), (40, 50), (70, 60)])
def _(p, q):
    left = Q(100 - p, 100) * Q(100 - q, 100)
    r = (1 - left) * 100
    return P(f"Агаар хоёр шүүлтүүрийг дараалан дайрна. Эхнийх нь орж ирсэн тоосны {pc(p)}-ийг, дараагийнх нь өөрт нь хүрсэн тоосны {pc(q)}-ийг барина. Хоёр шүүлтүүр нийлээд анхны тоосны хэдэн хувийг барих вэ?",
             f"Air passes through two filters one after the other. The first catches {pc(p)} of the dust that enters it, and the second catches {pc(q)} of the dust that reaches it. What percent of the original dust do the two filters catch together?",
             pc(r), [(pc(p + q), "percents-added", ("Хувиудыг нэмжээ. Хоёр дахь хувь нь анхны тоосноос биш, эхний шүүлтүүрийг давсан тоосноос бодогдоно.", "The percents were added. The second one is taken from the dust that passed the first filter, not from all of it.")), (pc(left * 100), "left", ("Энэ нь хоёр шүүлтүүрийг давсан тоосны хувь.", "That is the percent of dust that passes both filters.")), (pc(Q(p * q, 100)), "caught-multiplied", ("Барьсан хэсгүүдийг үржүүлжээ. Давж үлдсэн хэсгүүдийг үржүүлнэ.", "The caught parts were multiplied. Multiply the parts that pass."))],
             (f"Давах хэсэг ${dec(Q(100 - p, 100))} \\cdot {dec(Q(100 - q, 100))} = {dec(left)}$. Барих хэсэг $1 - {dec(left)} = {dec(1 - left)}$, өөрөөр хэлбэл {pc(r)}.", f"The part that passes is ${dec(Q(100 - p, 100))} \\cdot {dec(Q(100 - q, 100))} = {dec(left)}$. The part caught is $1 - {dec(left)} = {dec(1 - left)}$, that is {pc(r)}."),
             ("Шүүлтүүр бүрийг давж гарах хэсгийг тооцоолоорой.", "Work with the part that gets through each filter."),
             [f"Eq(100 - (100-{p})*(100-{q})/Integer(100), {S(r)})"])


@A.kind("multi-step", 2, [(500, 20), (400, 30), (300, 10)])
def _(a, p):
    k = Q(p, 100)
    s, g = a * (1 + k) ** 2, a * (1 - k) ** 2
    diff = s + g - 2 * a
    assert s.q == g.q == 1
    return P(f"Нэг сумын хоёр айл тус бүр ${a}$ хоньтой. Эхний айлын хонь жил бүр {pc(p)}-иар өсөж, нөгөө айлынх жил бүр {pc(p)}-иар цөөрнө. $2$ жилийн дараа хоёр айлын нийт хонь анхныхаасаа хэдээр их болох вэ?",
             f"Two families each have ${a}$ sheep. The first family's flock grows by {pc(p)} every year and the other family's falls by {pc(p)} every year. By how many is the total number of sheep greater than at the start after $2$ years?",
             n(diff), [(n(0), "cancel", ("Өсөлт, бууралт бие биеэ нөхнө гэж үзжээ. Хоёр дахь жилд хувь хоёр өөр тооноос бодогдоно.", "This takes the rise and the fall to cancel. In the second year the percents are taken from two different numbers.")), (n(s + g), "halfway", ("Энэ нь $2$ жилийн дараах нийт хонь.", "That is the total number of sheep after $2$ years.")), (n(s - g), "two-flocks", ("Энэ нь $2$ жилийн дараах хоёр сүргийн зөрүү.", "That is the difference between the two flocks after $2$ years.")), (n(s - a), "one-flock", ("Зөвхөн эхний айлын өсөлтийг тооцжээ.", "That counts only the growth of the first flock."))],
             (f"${a} \\cdot {dec(1 + k)}^2 = {s}$ ба ${a} \\cdot {dec(1 - k)}^2 = {g}$. Нийт ${s} + {g} = {s + g}$, анхны {W(2 * a, 'abl')} ${diff}$ хониор их.", f"${a} \\cdot {dec(1 + k)}^2 = {s}$ and ${a} \\cdot {dec(1 - k)}^2 = {g}$. The total is ${s} + {g} = {s + g}$, which is ${diff}$ more than ${2 * a}$."),
             ("Сүрэг бүрийг тусад нь бодоорой.", "Work out each flock on its own."),
             [f"Eq({a}*(1+{S(k)})**2 + {a}*(1-{S(k)})**2 - 2*{a}, {diff})"])


@A.kind("reverse", 3, [(Q(3, 2), 10), (Q(2), 100), (Q(3), 50)])
def _(k, N):
    f = lambda c, lim: next(i for i in range(1, 99) if c ** i > lim)
    r, len_, lin = f(k * k, N), f(k, N), next(i for i in range(1, 99) if i * k * k > N)
    v = [(k * k) ** i for i in range(1, r + 1)]
    return P(f"Дэлгэц дээрх зургийг нэг удаа томруулахад түүний урт бүр ${rat(k)}$ дахин урт болно. Зургийн талбай анхныхаасаа ${N}$ дахинаас илүү их болохын тулд хамгийн багадаа хэдэн удаа томруулах вэ?",
             f"One zoom makes every length of a picture on a screen ${rat(k)}$ times as long. What is the least number of zooms after which the area of the picture is more than ${N}$ times the original area?",
             n(r), [(n(len_), "length-not-area", (f"Энэ нь урт ${N}$ дахинаас илүү их болох томруулалтын тоо. Талбай илүү хурдан өснө.", f"That many zooms are needed for a length to be more than ${N}$ times as long. Area grows faster.")), (n(r - 1), "too-early", (f"Тэр үед талбай ${rat((k * k) ** (r - 1))}$ дахин л ихэссэн байна.", f"By then the area is only ${rat((k * k) ** (r - 1))}$ times as large.")), (n(lin), "adds-steps", ("Нэг томруулалтын үржүүлэгчийг удааны тоогоор үржүүлжээ. Удаа бүрд дахин үржигдэнэ.", "The factor of one zoom was multiplied by the number of zooms. Every zoom multiplies again."))],
             (f"Нэг удаад талбай ${rat(k * k)}$ дахин ихсэнэ. " + ", ".join(f"${i + 1}$ удаа: ${rat(x)}$" for i, x in enumerate(v)) + f". {W(N, 'abl')} анх ${r}$ удаагийн дараа давна.", f"One zoom multiplies the area by ${rat(k * k)}$. " + ", ".join(f"${i + 1}$: ${rat(x)}$" for i, x in enumerate(v)) + f". It passes ${N}$ for the first time after ${r}$ zooms."),
             ("Урт, өргөн хоёулаа ихсэхэд талбай хэд дахин ихсэх вэ?", "The length and the width both grow. What happens to the area?"),
             [f"({S(k)})**(2*{r}) > {N}", f"({S(k)})**(2*{r - 1}) <= {N}"])


@A.kind("explain", 2, [0, 1, 2])
def _(i):
    if i == 0:
        return asn("Хоёр хэмжигдэхүүний анхны утга эерэг бөгөөд өөр. Хоёулаа жил бүр ижил $p\\%$-иар өснө, $p > 0$. Тэдгээрийн ялгавар жил бүр ижил байна.", "Two quantities start at different positive values. Both grow by the same $p\\%$ every year, $p > 0$. The difference between them is the same every year.", 2,
                   ("Ялгавар нь ч жил бүр ижил $b = 1 + \\frac{p}{100}$ тоогоор үржигдэнэ. $b > 1$ тул ялгавар заавал өснө.", "The difference is multiplied by the same $b = 1 + \\frac{p}{100}$ every year too. Since $b > 1$, it must grow."), ("$100$ ба $200$ гэсэн утгыг $10\\%$-иар өсгөөд үзээрэй.", "Let $100$ and $200$ grow by $10\\%$ and look."),
                   [("$100$ ба $200$-г $10\\%$-иар өсгөвөл ялгавар $110$ болно.", "Let $100$ and $200$ grow by $10\\%$: the difference becomes $110$."), ("Ялгавар $1$-ээс их тоогоор үржигдэнэ. Ижил үлдэх тохиолдол байх уу?", "The difference is multiplied by a number above $1$. Can it ever stay the same?")],
                   ["Eq(200*Rational(11,10) - 100*Rational(11,10), 110)", "Ne(110, 100)"])
    if i == 1:
        return asn("Хоёр хэмжигдэхүүний анхны утга эерэг бөгөөд өөр. Хоёулаа жил бүр ижил $p\\%$-иар өснө, $p > 0$. Тэдгээрийн харьцаа жил бүр ижил байна.", "Two quantities start at different positive values. Both grow by the same $p\\%$ every year, $p > 0$. The ratio of the first to the second is the same every year.", 0,
                   ("Хоёр утга хоёулаа ижил $b$ тоогоор үржигдэнэ. Харьцаанд энэ $b$ хураагдаж, харьцаа өөрчлөгдөхгүй.", "Both values are multiplied by the same $b$. In the ratio this $b$ cancels, so the ratio does not change."), ("Нэг жилийн дараах харьцааг $b$-тэй бичээд хураагаарай.", "Write the ratio after one year with $b$ and simplify."),
                   [("Харьцаа өөрчлөгдөх жишээ олдох уу? $b$ хүртвэр, хуваарьт хоёуланд нь бий.", "Is there an example in which the ratio changes? $b$ stands both on top and below."), ("Ялгавар өөрчлөгдөнө, харин харьцааг тусад нь бодоорой.", "The difference changes, but work out the ratio on its own.")],
                   ["Eq(simplify((x*(1+y/100))/(z*(1+y/100)) - x/z), 0)"])
    return asn("$A$, $B$ хоёр эерэг бөгөөд эхэндээ $A$ нь $B$-ээс их. Харин $B$-ийн жилийн өсөлтийн хувь илүү их. Нэг жилийн дараа $B$ нь $A$-гаас их болно.", "$A$ and $B$ are positive, and at the start $A$ is greater than $B$. But $B$ grows by a larger percent a year. After one year $B$ is greater than $A$.", 1,
               ("$A = 100$, $B = 99$, өсөлт $1\\%$ ба $50\\%$ бол $B$ түрүүлнэ. $A = 100$, $B = 10$ бол мөн хувиар $B$ нэг жилд гүйцэхгүй.", "With $A = 100$, $B = 99$ and growth of $1\\%$ and $50\\%$, $B$ goes ahead. With $A = 100$, $B = 10$ and the same percents it does not in one year."), ("Эхний зөрүү маш бага, маш их байх хоёр тохиолдлыг үзээрэй.", "Try a very small and a very large difference at the start."),
               [("$A = 100$, $B = 10$ ба өсөлт $1\\%$, $50\\%$ үед шалгаарай.", "Check $A = 100$, $B = 10$ with growth of $1\\%$ and $50\\%$."), ("$A = 100$, $B = 99$ ба өсөлт $1\\%$, $50\\%$ үед шалгаарай.", "Check $A = 100$, $B = 99$ with growth of $1\\%$ and $50\\%$.")],
               ["99*Rational(3,2) > 100*Rational(101,100)", "10*Rational(3,2) < 100*Rational(101,100)"])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Илтгэгч функцийн график", "Graphs of exponential functions"),
         ("$y = a \\cdot b^x$ график $y$ тэнхлэгийг $a$ дээр огтолж, $x$ тэнхлэгт хүрэхгүй ойртоно.", "The graph of $y = a \\cdot b^x$ crosses the $y$-axis at $a$ and comes close to the $x$-axis without touching it."),
         ("Илтгэгч функцийн графикийг уншиж, үргэлжлүүлж, талбай, цэгтэй холбох.", "Read and extend the graph of an exponential function and link it with areas and points."),
         ("$x$ нэгээр ихсэхэд өндөр $b$ дахин болно. Зүүн тийш явахад $b$-д хуваагдана.", "When $x$ goes up by one, the height is multiplied by $b$. Going left, it is divided by $b$."))


@B.kind("figure", 1, [(2, Q(3), 1), (4, Q(3, 2), 2), (6, Q(1, 2), 3)])
def _(h, b, xm):
    h1 = h * b
    assert h1.q == 1
    return P("Зурагт $y = b^x$ функцийн графикийг үзүүлэв. $y$ тэнхлэгийн хуваарь дээр тоо бичээгүй. $b$-г олоорой.", "The figure shows the graph of $y = b^x$. The scale of the $y$-axis has no numbers on it. Find $b$.",
             n(b), [(n(h1), "squares", ("Энэ нь $x = 1$ үеийн өндөр нүдээр. Нэг нүд нэг нэгж биш.", "That is the height at $x = 1$ in squares. One square is not one unit.")), (n(1 / b), "wrong-way", ("Харьцааг эсрэгээр авчээ.", "The ratio is the wrong way round.")), (n(abs(h1 - h)), "difference", ("Хоёр өндрийн ялгаврыг авчээ. Харьцаа нь хэрэгтэй.", "That is the difference of the two heights in squares. The ratio is needed.")), (n(h), "at-zero", ("Энэ нь $x = 0$ үеийн өндөр нүдээр.", "That is the height at $x = 0$ in squares."))],
             (f"$b^0 = 1$ тул $y$ тэнхлэг дээрх ${h}$ нүд нь $1$ нэгж. $x = 1$ үед өндөр ${h1}$ нүд, иймд $b = {h1} : {h} = {rat(b)}$.", f"Since $b^0 = 1$, the ${h}$ squares on the $y$-axis are $1$ unit. At $x = 1$ the height is ${h1}$ squares, so $b = {h1} : {h} = {rat(b)}$."),
             ("График $y$ тэнхлэгийг ямар утган дээр огтлох ёстой вэ?", "At what value must this graph cross the $y$-axis?"),
             [f"Eq({h}*({S(b)}), {h1})"], fig=gf([flt(h, b)], -2, 3, 1, (0, 10), pi=False, noy=True, h=6, height=210))


@B.kind("figure", 2, [(Q(2), 4, 8), (Q(3), 3, 9), (Q(1, 2), 5, 8)])
def _(b, k, st):
    c = int(max(b, 1 / b))
    A_, up = c ** k, b > 1
    cols = range(-2, 2) if up else range(-1, 3)
    ht = lambda t: A_ * float(b) ** t
    top = int(ht(cols[-1] if up else cols[0]))
    X, Y = lambda t: (t - cols[0]) * 2.0, lambda v: v / top * 5.6
    pts, o = {}, []
    for t in cols:
        pts |= {f"v{t}s": (X(t), 0), f"v{t}e": (X(t), 5.6)}
        o.append(seg(f"v{t}s", f"v{t}e", color=GREY))
    for v in range(0, top + 1, st):
        pts |= {f"h{v}s": (0, Y(v)), f"h{v}e": (6, Y(v)), f"l{v}": (-.45, Y(v))}
        o += [seg(f"h{v}s", f"h{v}e", **({"color": GREY} if v else {})), note(f"l{v}", v)]
    ids = [f"c{i}" for i in range(61)]
    pts |= {q: (X(cols[0] + 3 * i / 60), Y(ht(cols[0] + 3 * i / 60))) for i, q in enumerate(ids)}
    pts |= {"A": (X(0), Y(A_)), "nx": (6.35, 0)}
    o += [polygon(*ids, *ids[-2:0:-1], color="accent"), note("nx", "x")]
    nxt = A_ // c
    way = ("зүүн", "left") if up else ("баруун", "right")
    assert nxt % st == 0 and b ** (k if up else -k) == A_
    return P("Зурагт $y = b^x$ функцийн графикийн нэг хэсгийг үзүүлэв. Торны нэг нүд хэвтээ чиглэлд $1$ нэгж. $y$ тэнхлэг зурагт багтаагүй, өндрийн тоог л зүүн захад бичжээ. $A$ цэгээс $y$ тэнхлэг хүртэл хэдэн нэгж вэ?",
             "The figure shows a part of the graph of $y = b^x$. One square of the grid is $1$ unit wide. The $y$-axis is outside the picture, and only the heights are written at the left edge. How many units is it from the point $A$ to the $y$-axis?",
             n(k), [(n(k - 1), "too-early", (f"Тэнд графикийн өндөр ${c}$ байна. $y$ тэнхлэг дээр өндөр хэд байх ёстой вэ?", f"There the graph has height ${c}$. What must its height be on the $y$-axis?")), (n(k + 1), "too-late", (f"Тэнд графикийн өндөр $\\frac{{1}}{{{c}}}$ байна. $y$ тэнхлэг дээр өндөр хэд байх ёстой вэ?", f"There the graph has height $\\frac{{1}}{{{c}}}$. What must its height be on the $y$-axis?")), (n(A_), "height", ("Энэ нь $A$ цэгийн өндөр, $x$ тэнхлэг хүртэлх зай.", "That is the height of $A$, its distance from the $x$-axis."))],
             (f"$A$-гийн өндөр ${A_}$, {way[0]} талын дараагийн босоо шугам дээр өндөр ${nxt}$. Тэр зүгт алхам бүрд өндөр ${c}$ дахин багасна. $b^0 = 1$ тул $y$ тэнхлэг дээр өндөр $1$. ${A_} = {c}^{k}$, иймд ${k}$ нэгж.", f"The height of $A$ is ${A_}$, and on the next vertical line to the {way[1]} it is ${nxt}$. Every step that way divides the height by ${c}$. Since $b^0 = 1$, the height on the $y$-axis is $1$. ${A_} = {c}^{k}$, so it is ${k}$ units."),
             ("$y = b^x$ график $y$ тэнхлэгийг ямар өндөрт огтлох вэ?", "At what height does the graph of $y = b^x$ cross the $y$-axis?"),
             [f"Eq({c}**{k}, {A_})", f"Eq({S(b)}**0, 1)", f"Eq({A_}*({S(b)})**({-k if up else k}), 1)", f"Eq({nxt}*{c}, {A_})"],
             fig=geo_fig(pts, o, show=("A",), height=210))


@B.kind("figure", 2, [(1, Q(2), 1, 4, 18), (8, Q(1, 2), 0, 3, 10), (1, Q(3), 0, 2, 10)])
def _(a, b, lo, hi, ym):
    ys = [int(a * b ** x) for x in range(lo, hi + 1)]
    r = sum(y - 1 for y in ys)
    cnt = sum(1 for x in range(lo, hi + 1) for y in range(1, 100) if y < a * b ** x)
    assert cnt == r and all((a * b ** x).q == 1 for x in range(lo, hi + 1))
    gx = (-1, hi + 1)
    return P(f"Зурагт $y = {ex(a, b)}$ функцийн графикийг өгчээ. Хоёр координат нь бүхэл тоо, ${lo} \\le x \\le {hi}$ бөгөөд $x$ тэнхлэгээс дээш, графикаас доош орших хэдэн цэг байх вэ? График болон тэнхлэг дээрх цэгийг тоолохгүй.",
             f"The figure shows the graph of $y = {ex(a, b)}$. How many points with two whole-number coordinates and ${lo} \\le x \\le {hi}$ lie above the $x$-axis and below the graph? Points on the graph and on the axis are not counted.",
             n(r), [(n(sum(ys)), "on-graph", ("График дээрх цэгүүдийг бас тоолжээ.", "The points on the graph were counted too.")), (n(sum(ys) + len(ys)), "both-edges", ("График дээрх, тэнхлэг дээрх цэгүүдийг бас тоолжээ.", "The points on the graph and on the axis were counted too.")), (n(r - (ys[0] if b < 1 else ys[-1]) + 1), "column-missing", ("Хамгийн өндөр босоо шулуун дээрх цэгүүдийг орхижээ.", "The points on the tallest vertical line are missing."))],
             ("$x$ бүрд графикийн өндрөөс нэгээр цөөн цэг бий: " + ", ".join(f"$x = {x}$: ${y - 1}$" for x, y in zip(range(lo, hi + 1), ys)) + f". Нийт ${r}$.", "For every $x$ there is one point fewer than the height of the graph: " + ", ".join(f"$x = {x}$: ${y - 1}$" for x, y in zip(range(lo, hi + 1), ys)) + f". In all ${r}$."),
             ("$x$-ийн бүхэл утга бүрд босоо шулуун дээр хэдэн цэг байгааг тоолоорой.", "For each whole $x$, count the points on the vertical line."),
             [f"Eq({' + '.join(f'({y}-1)' for y in ys)}, {r})"], fig=gf([flt(a, b)], *gx, 1, (0, ym), pi=False, ys=2 if ym > 12 else 1, h=6.5, height=230))


@B.kind("compare", 2, [(2, Q(3), Q(5)), (4, Q(1, 2), Q(1, 5)), (3, Q(1, 2), Q(2))])
def _(a, p, q):
    left = q > p
    s, o = ("<", ">") if left else (">", "<")
    t = -1 if left else 1
    fv, gv = a * p ** t, a * q ** t
    assert gv < fv and a * q ** -t > a * p ** -t
    return P(f"$f(x) = {ex(a, p)}$ ба $g(x) = {ex(a, q)}$. $x$-ийн ямар утгуудад $g$-ийн график $f$-ийн графикаас доогуур байх вэ? Хариуг тэнцэтгэл бишээр бичээрэй.",
             f"Let $f(x) = {ex(a, p)}$ and $g(x) = {ex(a, q)}$. For what values of $x$ is the graph of $g$ below the graph of $f$? Write the answer as an inequality.",
             f"$x {s} 0$", [(f"$x {o} 0$", "wrong-way", (f"$x = {-t}$ үед $g(x) = {rat(a * q ** -t)}$, $f(x) = {rat(a * p ** -t)}$ болохыг хараарай.", f"See that at $x = {-t}$ we have $g(x) = {rat(a * q ** -t)}$ and $f(x) = {rat(a * p ** -t)}$.")), (f"$x {s} {a}$", "start-as-x", (f"${a}$ нь хоёр график огтлолцох цэгийн $y$ координат.", f"${a}$ is the $y$-coordinate of the point where the graphs meet.")), (f"$x {s} 1$", "arith", ("Хоёр график $x$-ийн ямар утганд огтлолцохыг олоорой.", "Find the $x$ at which the two graphs meet."))],
             (f"$x = 0$ үед хоёулаа ${a}$. $x = {t}$ үед $g(x) = {rat(gv)}$, $f(x) = {rat(fv)}$ тул $g$ доогуур. $x = {-t}$ үед эсрэгээрээ. Иймд $x {s} 0$.", f"At $x = 0$ both are ${a}$. At $x = {t}$, $g(x) = {rat(gv)}$ and $f(x) = {rat(fv)}$, so $g$ is lower. At $x = {-t}$ it is the other way round. So $x {s} 0$."),
             ("$x = 1$ ба $x = -1$ үеийн утгуудыг жишээрэй.", "Compare the values at $x = 1$ and at $x = -1$."),
             [f"{S(gv)} < {S(fv)}", f"{S(a * q ** -t)} > {S(a * p ** -t)}"] + [f"{a}*({S(q)})**({k * t}) < {a}*({S(p)})**({k * t})" for k in (2, 5)])


@B.kind("figure", 2, [(8, Q(2), 3, (0, 32), 4), (6, Q(1, 2), 2, (0, 8), 1), (12, Q(3, 2), 2, (0, 30), 3)])
def _(a, b, k, y, st):
    y1 = a * b
    v = a / b ** k
    gx = (-4, 4)
    pos = lambda x: float(a) * float(b) ** x if x >= 0 else None
    return P(f"Зурагт $y = a \\cdot b^x$ функцийн графикийн зөвхөн $x \\ge 0$ байх хэсгийг зуржээ. $x = -{k}$ үеийн $y$-ийн утгыг олоорой.", f"The figure shows only the part of the graph of $y = a \\cdot b^x$ with $x \\ge 0$. Find the value of $y$ at $x = -{k}$.",
             n(v), [(n(a - k * (y1 - a)), "adds-steps", ("Графикийг шулуун мэт үргэлжлүүлжээ.", "The graph was continued as if it were a line.")), (n(a * b ** k), "wrong-way", (f"Энэ нь $x = {k}$ үеийн утга.", f"That is the value at $x = {k}$.")), (n(a / b ** (k - 1)), "one-off", (f"Энэ нь $x = {-(k - 1)}$ үеийн утга.", f"That is the value at $x = {-(k - 1)}$.")), (n(-a * b ** k), "negative", ("Сөрөг илтгэгч үр дүнг сөрөг болгодоггүй.", "A negative exponent does not make the result negative."))],
             (f"$x = 0$ үед ${a}$, $x = 1$ үед ${rat(y1)}$ тул $b = {rat(b)}$. Зүүн тийш алхам бүрд ${rat(b)}$-д хуваана: ".replace(f"${rat(b)}$-д", W(b, "dat") if b.q == 1 else f"${rat(b)}$-д") + f"${ls([a / b ** i for i in range(k + 1)])}$.", f"At $x = 0$ it is ${a}$ and at $x = 1$ it is ${rat(y1)}$, so $b = {rat(b)}$. Each step to the left divides by ${rat(b)}$: ${ls([a / b ** i for i in range(k + 1)])}$."),
             ("Баруун тийш нэг алхахад юугаар үржиж байгааг олоод, буцаж яваарай.", "Find what one step to the right multiplies by, then go back."),
             [f"Eq({S(v)}*({S(b)})**{k}, {a})", f"Eq({a}*{S(b)}, {S(y1)})"], fig=gf([pos], *gx, 1, y, pi=False, ys=st, h=6.5, height=230))


@B.kind("figure", 3, [(8, Q(1, 2), (0, 9)), (9, Q(1, 3), (0, 10)), (5, Q(1, 2), (0, 6))])
def _(a, b, y):
    k = next(x for x in range(99) if a * b ** x < Q(1, 10))
    one = next(x for x in range(99) if a * b ** x < 1)
    c = int(1 / b)
    zero = next(x for x in range(99) if a - x * (a - a * b) <= 0)
    return P(f"$y = {ex(a, b)}$ функцийн графикийг зурагт үзүүлэв. Дэвтэрт $1$ нэгжийг $1$ см-ээр авч зурахад $x$ тэнхлэгээс $1$ мм-ээс бага зайтай цэгийг тэнхлэгээс нүдээр ялгах боломжгүй. Ингэж ялгагдахгүй болох хамгийн бага натурал $x$-ийг олоорой.",
             f"The figure shows the graph of $y = {ex(a, b)}$. In a notebook it is drawn with $1$ cm for $1$ unit. A point less than $1$ mm from the $x$-axis cannot be told from the axis by eye. Find the least natural number $x$ at which this happens.",
             n(k), [(n(one), "unit", ("Энэ нь өндөр $1$ см-ээс бага болох мөч. $1$ мм нь $0.1$ нэгж.", "That is where the height falls below $1$ cm. $1$ mm is $0.1$ of a unit.")), (n(k - 1), "too-early", (f"Тэнд өндөр ${rat(a * b ** (k - 1))}$ см, $0.1$ см-ээс их.", f"The height there is ${rat(a * b ** (k - 1))}$ cm, more than $0.1$ cm.")), (n(k + 1), "too-late", ("Үүнээс өмнөх бүхэл утганд ч өндөр аль хэдийн $1$ мм-ээс бага.", "At the whole number before it the height is already under $1$ mm."))],
             (f"$1$ мм $= 0.1$ нэгж. ${ex(a, b)} < 0.1$ нь ${c}^x > {10 * a}$ гэсэн үг. ${c}^{k - 1} = {c ** (k - 1)}$, ${c}^{k} = {c ** k}$ тул $x = {k}$.", f"$1$ mm $= 0.1$ unit. ${ex(a, b)} < 0.1$ means ${c}^x > {10 * a}$. Since ${c}^{k - 1} = {c ** (k - 1)}$ and ${c}^{k} = {c ** k}$, $x = {k}$."),
             ("$1$ мм хэдэн нэгж болохыг эхлээд олоорой.", "First find how many units $1$ mm is."),
             [f"{a}*({S(b)})**{k} < Rational(1,10)", f"{a}*({S(b)})**{k - 1} >= Rational(1,10)"], fig=gf([flt(a, b)], -1, 7, 1, y, pi=False, h=6, height=215))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Дасгал: үржүүлэгч ба илтгэгч", "Drill: the factor and the exponent"),
         ("Зөвхөн асуусан зүйлийг бичнэ. Цааш бодох шаардлагагүй.", "Write only what is asked. No further working is needed."),
         ("Нэг үеийн үржүүлэгч ба үеийн тоог тусад нь зөв тогтоох.", "Settle the factor of one period and the number of periods separately."),
         ("Илтгэгч нь өнгөрсөн үеийн тоо: нийт хугацааг нэг үеийн хугацаанд хуваана.", "The exponent is the number of periods: the time divided by the length of one period."))

PER = [((2, 1), ("сар бүр", "every month"), 12, 1), ((10, -1), ("хагас жил бүр", "every half-year"), 2, 4), ((5, 1), ("улирал бүр", "every quarter of a year"), 4, 5)]


@C.kind("stripped-drill", 1, [0, 1, 2])
def _(i):
    (p, s), w, per, yr = PER[i]
    b, N = 1 + s * Q(p, 100), per * yr
    return P(f"Хэмжигдэхүүн {w[0]} {pc(p)}-иар {'өснө' if s > 0 else 'буурна'}. ${yr}$ жилд ямар тоогоор үржигдэхийг нэг зэргээр бичээрэй. Зэргийн утгыг бодохгүй.", f"A quantity {'grows' if s > 0 else 'falls'} by {pc(p)} {w[1]}. Write as a single power the number by which it is multiplied in ${yr}$ {'year' if yr == 1 else 'years'}. Do not work out the power.",
             f"${dec(b)}^{{{N}}}$", [(d(1 + s * Q(p * N, 100)), "percents-added", ("Хувийг үеийн тоогоор үржүүлжээ. Үе бүр шинэ утган дээр үйлчилнэ.", "The percent was multiplied by the number of periods. Each period acts on the new value.")), (f"${dec(Q(p, 100))}^{{{N}}}$", "lost-part", ("Зөвхөн өөрчлөгдсөн хэсгийг авчээ. Үржүүлэгч нь үеийн дараах бүх хэмжээг үзүүлнэ.", "That takes only the part that changes. The factor shows the whole amount after a period.")), (f"${dec(b)}^{{{yr if yr > 1 else 6}}}$", "period-count", ("Үеийн тоо буруу байна. Нэг жилд хэдэн ийм үе байх вэ?", "The number of periods is wrong. How many such periods are there in a year?"))],
             (f"Нэг үеийн үржүүлэгч ${dec(b)}$. ${yr}$ жилд ${per} \\cdot {yr} = {N}$ үе бий: ${dec(b)}^{{{N}}}$.", f"The factor of one period is ${dec(b)}$. In ${yr}$ {'year' if yr == 1 else 'years'} there are ${per} \\cdot {yr} = {N}$ periods: ${dec(b)}^{{{N}}}$."),
             ("Нэг үеийн үржүүлэгч, дараа нь үеийн тоог олоорой.", "Find the factor of one period, then the number of periods."),
             [f"Eq({per}*{yr}, {N})", f"Eq(1{'+' if s > 0 else '-'}Rational({p},100), {S(b)})"])


SPD = [(((2, Q(1, 3), "\\frac{t}{3}"), (2, Q(2), "2t"), (4, Q(1, 4), "\\frac{t}{4}"))), (((2, Q(1, 5), "\\frac{t}{5}"), (8, Q(1, 12), "\\frac{t}{12}"), (2, Q(1, 2), "\\frac{t}{2}"))), (((16, Q(1, 8), "\\frac{t}{8}"), (2, Q(1, 3), "\\frac{t}{3}"), (4, Q(1), "t")))]


@C.kind("compare", 2, [0, 1, 2])
def _(i):
    m = SPD[i]
    lg = {2: 1, 4: 2, 8: 3, 16: 4}
    T = [1 / (k * lg[b]) for b, k, _ in m]
    by = lambda v: chain(["ABC"[j] for j in sorted(range(3), key=lambda j: v[j])])
    t = table(["", "$y$"], [[f"${'ABC'[j]}$", f"$5 \\cdot {b}^{{{e}}}$"] for j, (b, k, e) in enumerate(m)])
    return P(f"$t$ нь цагаар илэрхийлсэн хугацаа.{t}Хэмжигдэхүүн бүр $2$ дахин өсөх хугацааг жишиж, үсгүүдийг хамгийн богино хугацаанаас эхлэн $<$ тэмдгээр холбож бичээрэй.", f"The time $t$ is in hours.{t}For each quantity find the time in which it becomes $2$ times as large. Write the letters with $<$ signs, starting from the shortest time.",
             by(T), [(by([-x for x in T]), "reversed"), (by([1 / k for _, k, _ in m]), "base-ignored", ("Суурь нь $2$-оос их үед илтгэгч нэгээр өсөхөд хэмжигдэхүүн $2$ дахинаас олон дахин өснө.", "When the base is greater than $2$, one more in the exponent does more than double the quantity.")), (by([k for _, k, _ in m]), "by-coefficient", ("$t$-ийн өмнөх коэффициентийг жишжээ. Коэффициент их байх тусам илтгэгч хурдан өснө.", "That compares the coefficients of $t$. The larger the coefficient, the faster the exponent grows."))],
             ("$2$ дахин өсөх хугацаа: " + ", ".join(f"${'ABC'[j]}$: ${rat(x)}$ цаг" for j, x in enumerate(T)) + f". Иймд {by(T)}.", "The doubling times: " + ", ".join(f"${'ABC'[j]}$: ${rat(x)}$ h" for j, x in enumerate(T)) + f". So {by(T)}."),
             ("Бүгдийг $2$ суурьтай болгож бичээрэй.", "Write all of them with base $2$."),
             [f"Eq({b}**({S(k)}*{S(x)}), 2)" for (b, k, _), x in zip(m, T)])


BOX = [(("$20$ минут тутамд $3$ дахин өснө", "is multiplied by $3$ every $20$ minutes"), ("цагаар", "in hours"), "3", "3t", "\\frac{t}{3}", "20t", "\\frac{t}{20}", Q(3), ("нэг цагт $3$ үе", "one hour holds $3$ periods")),
       (("$40$ минут тутамд $2$ дахин өснө", "is multiplied by $2$ every $40$ minutes"), ("цагаар", "in hours"), "2", "\\frac{3t}{2}", "\\frac{2t}{3}", "40t", "\\frac{t}{40}", Q(3, 2), ("нэг цагт $\\frac{60}{40} = \\frac{3}{2}$ үе", "one hour holds $\\frac{60}{40} = \\frac{3}{2}$ periods")),
       (("$36$ цаг тутамд хагасална", "is halved every $36$ hours"), ("хоногоор", "in days"), "\\left(\\frac{1}{2}\\right)", "\\frac{2t}{3}", "\\frac{3t}{2}", "36t", "\\frac{t}{36}", Q(2, 3), ("нэг хоногт $\\frac{24}{36} = \\frac{2}{3}$ үе", "one day holds $\\frac{24}{36} = \\frac{2}{3}$ of a period"))]


@C.kind("stripped-drill", 2, [0, 1, 2])
def _(i):
    s, un, b, a_, inv, mul, dv, k, why = BOX[i]
    return P(f"Хэмжигдэхүүн {s[0]}. $t$ хугацаа {un[0]} өгөгдсөн. $y = a \\cdot {b}^{{\\square}}$ томьёоны $\\square$-д бичих $t$-тэй илэрхийллийг олоорой.", f"A quantity {s[1]}. The time $t$ is {un[1]}. Find the expression with $t$ that goes in the $\\square$ of $y = a \\cdot {b}^{{\\square}}$.",
             f"${a_}$", [(f"${inv}$", "inverted", ("Нэг үеийн хугацаагаар үржүүлжээ. Үеийн тоог олохдоо хуваана.", "The time was multiplied by the length of a period. Divide to get the number of periods.")), (f"${dv}$", "units-mixed", ("Хоёр хугацааны нэгж өөр байна. Эхлээд ижил нэгжид шилжүүлээрэй.", "The two times have different units. Change them to one unit first.")), (f"${mul}$", "units-mixed", ("Хоёр хугацааны нэгж өөр байна, бас хуваахын оронд үржүүлжээ.", "The two times have different units, and they were multiplied instead of divided."))],
             (f"Илтгэгч нь үеийн тоо: {why[0]}, иймд $t$ хугацаанд ${a_}$ үе.", f"The exponent is the number of periods: {why[1]}, so the time $t$ holds ${a_}$ periods."),
             ("$t = 1$ үед хэдэн үе өнгөрөх вэ?", "How many periods pass when $t = 1$?"),
             [f"Eq({[Q(60, 20), Q(60, 40), Q(24, 36)][i].p}/Integer({[Q(60, 20), Q(60, 40), Q(24, 36)][i].q}), {S(k)})"])


@C.kind("stripped-drill", 2, [(50, Q(9, 16), 2), (54, Q(8, 27), 3), (4, Q(25, 4), 2)])
def _(a, r, p):
    k = Q(round(r.p ** (1 / p)), round(r.q ** (1 / p)))
    assert k ** p == r
    sq = p == 2
    return P(f"Дугаарласан {'квадратуудын' if sq else 'кубуудын'} $n$ дүгээрийнх нь {'талбай' if sq else 'эзлэхүүн'} ${ex(a, r, 'n')}$ {'см²' if sq else 'см³'}. $n$ нэгээр ихсэхэд {'квадратын тал' if sq else 'кубын ирмэг'} ямар тоогоор үржигдэх вэ?",
             f"{'Squares' if sq else 'Cubes'} are numbered, and number $n$ has {'area' if sq else 'volume'} ${ex(a, r, 'n')}$ {'cm²' if sq else 'cm³'}. By what number is the {'side of the square' if sq else 'edge of the cube'} multiplied when $n$ goes up by one?",
             n(k), [(n(r), "same-factor", (f"Энэ нь {'талбайн' if sq else 'эзлэхүүний'} үржүүлэгч.", f"That is the factor of the {'area' if sq else 'volume'}.")), (n(r / p), "divided", (f"${p}$-т хуваажээ. {'Квадрат' if sq else 'Куб'} язгуур хэрэгтэй.".replace(f"${p}$-т", W(p, "dat")), f"That divides by ${p}$. A {'square' if sq else 'cube'} root is needed.")), (n(r ** p), "powered", (f"{'Квадрат' if sq else 'Куб'} зэрэгт дэвшүүлжээ. Урвуу үйлдэл хэрэгтэй.", f"That {'squares' if sq else 'cubes'} the factor. The opposite operation is needed."))],
             (f"{'Тал' if sq else 'Ирмэг'} $k$ дахин болбол ${'k^2' if sq else 'k^3'} = {rat(r)}$, иймд $k = {rat(k)}$.", f"If the {'side' if sq else 'edge'} is multiplied by $k$, then ${'k^2' if sq else 'k^3'} = {rat(r)}$, so $k = {rat(k)}$."),
             (f"{'Тал' if sq else 'Ирмэг'} $k$ дахин болоход {'талбай' if sq else 'эзлэхүүн'} хэд дахин болох вэ?", f"If the {'side' if sq else 'edge'} is multiplied by $k$, what happens to the {'area' if sq else 'volume'}?"),
             [f"Eq(({S(k)})**{p}, {S(r)})", f"{S(k)} > 0"])


IT = {"candle": (("цаг бүр $3$ см-ээр богиносох лааны урт", "the length of a candle that burns down $3$ cm every hour"), 0),
      "leak": (("цаг бүр үлдсэн усныхаа $\\frac{1}{5}$-ийг алдах савны ус", "the water in a tank that loses $\\frac{1}{5}$ of what is left every hour"), 1),
      "sq": (("тал нь минут бүр $1$ см-ээр уртсах квадратын талбай", "the area of a square whose side grows by $1$ cm every minute"), 0),
      "fold": (("дахин дахин хагаслан нугалсан цаасны давхаргын тоо", "the number of layers of a sheet folded in half again and again"), 1),
      "cup": (("тойрог бүрд тэн хагас нь хасагдах тэмцээний тамирчдын тоо", "the players of a contest in which half go out in every round"), 1),
      "car": (("жил бүр анхны үнийнхээ $10\\%$-иар хямдрах машины үнэ", "the price of a car that falls every year by $10\\%$ of its first price"), 0),
      "comp": (("жил бүр тухайн үеийн үлдэгдлийнхээ $8\\%$-иар өсөх хадгаламж", "savings that grow every year by $8\\%$ of the balance at that time"), 1),
      "taxi": (("километр бүрд $1500$ төгрөг нэмэгдэх таксины төлбөр", "a taxi fare that rises by $1500$ tugriks for every kilometre"), 0),
      "per": (("тал нь минут бүр $2$ дахин уртсах квадратын периметр", "the perimeter of a square whose side becomes $2$ times as long every minute"), 1),
      "price": (("сар бүр тухайн үеийн үнийнхээ $5\\%$-иар хямдрах утасны үнэ", "the price of a phone that falls every month by $5\\%$ of its price at that time"), 1),
      "simple": (("жил бүр анх хийсэн мөнгөнийхөө $8\\%$-иар өсөх хадгаламж", "savings that grow every year by $8\\%$ of the money first put in"), 0)}


@C.kind("compare", 2, [("candle", "leak", "sq", "fold"), ("cup", "car", "comp", "taxi"), ("simple", "per", "price", "sq")])
def _(*k):
    good = [i for i in range(4) if IT[k[i]][1]]
    assert len(good) == 2
    nm = lambda idx: "$" + "$, $".join("ABCD"[i] for i in idx) + "$"
    t = [table(["", ("Хэмжигдэхүүн", "Quantity")[z]], [[f"${'ABCD'[i]}$", IT[x][0][z]] for i, x in enumerate(k)]) for z in (0, 1)]
    bad = [i for i in range(4) if i not in good]
    allw = ("Нэмэгдэж, хасагдаж байгаа хэмжээ тогтмол байгаа хэмжигдэхүүн, эсвэл өөр зүй тогтол ч орсон байна.", "This also takes in a quantity that does not multiply by one fixed number.")
    return P(f"Хүснэгтийн дөрвөн хэмжигдэхүүний хоёр нь илтгэгч байдлаар өөрчлөгдөнө.{t[0]}Энэ хоёрын үсгийг бичээрэй.", f"Two of the four quantities in the table change exponentially.{t[1]}Write their letters.",
             nm(good), [(nm(bad), "adds-steps", ("Илтгэгч биш хоёрыг нь бичжээ.", "These are the two that are not exponential.")), (nm([good[0], bad[1]]), "one-wrong", (f"${'ABCD'[good[0]]}$ зөв, нөгөө нь алхам бүрд ижил тоогоор үржигдэхгүй.", f"${'ABCD'[good[0]]}$ is right, but the other one is not multiplied by the same number at every step.")), (nm([bad[0], good[1]]), "one-wrong", (f"${'ABCD'[good[1]]}$ зөв, нөгөө нь алхам бүрд ижил тоогоор үржигдэхгүй.", f"${'ABCD'[good[1]]}$ is right, but the other one is not multiplied by the same number at every step."))],
             (f"Алхам бүрд ижил тоогоор үржигдэх нь {nm(good)}. Нөгөө хоёрт алхам бүрийн үржүүлэгч өөр өөр.", f"{nm(good)} are multiplied by the same number at every step. In the other two the factor changes from step to step."),
             ("Өөрчлөлтийг юунаас бодож байгааг анхаараарай: анхны утгаас уу, тухайн үеийн утгаас уу?", "Look at what the change is taken from: the first value or the value at that time?"),
             {("candle", "leak", "sq", "fold"): ["Ne(Rational(17,20), Rational(14,17))", "Eq(Rational(80,100), Rational(64,80))", "Ne(Rational(4,1), Rational(9,4))", "Eq(Rational(4,2), Rational(8,4))"],
              ("cup", "car", "comp", "taxi"): ["Eq(Rational(32,64), Rational(16,32))", "Ne(Rational(90,100), Rational(80,90))", "Eq(Rational(108,100), Rational(11664,10800))", "Ne(Rational(3000,1500), Rational(4500,3000))"],
              ("simple", "per", "price", "sq"): ["Ne(Rational(108,100), Rational(116,108))", "Eq(Rational(8,4), Rational(16,8))", "Eq(Rational(95,100), Rational(9025,9500))", "Ne(Rational(4,1), Rational(9,4))"]}[k])


@C.kind("figure", 3, [(2, Q(3), 2, 4, 4, 1), (80, Q(1, 2), 2, 4, 4, 1), (3, Q(2), 3, 5, 2, 5)])
def _(a, b, j, N, given, ask):
    v = [a * b ** i for i in range(N)]
    J = b ** j
    g, r = v[given - 1], v[ask - 1]
    st = ask - given
    pts, o = {}, []
    for i in range(N):
        x = 2 * i
        pts |= {f"a{i}": (x - .55, 0), f"b{i}": (x + .55, 0), f"c{i}": (x + .55, .9), f"d{i}": (x - .55, .9), f"m{i}": (x, .45)}
        o.append(polygon(f"a{i}", f"b{i}", f"c{i}", f"d{i}"))
        if i + 1 == given:
            o.append(note(f"m{i}", rat(g)))
        if i + 1 == ask:
            o.append(note(f"m{i}", "?"))
        if i < N - 1:
            pts |= {f"s{i}": (x + .62, .45), f"e{i}": (x + 1.38, .45), f"p{i}": (x + 1.18, .6), f"q{i}": (x + 1.18, .3), f"l{i}": (x + 1, .95)}
            o += [seg(f"s{i}", f"e{i}"), seg(f"p{i}", f"e{i}"), seg(f"q{i}", f"e{i}"), note(f"l{i}", "·b")]
    pts |= {"u0": (0, -.1), "u1": (0, -.8), "u2": (2 * j, -.8), "u3": (2 * j, -.1), "u4": (2 * j - .14, -.32), "u5": (2 * j + .14, -.32), "u6": (j, -1.15)}
    o += [seg("u0", "u1"), seg("u1", "u2"), seg("u2", "u3"), seg("u4", "u3"), seg("u5", "u3"), note("u6", "·" + (str(J) if J.q == 1 else f"{J.p}/{J.q}"))]
    wb = lambda c: g * c ** st
    return P("Зурагт богино сум бүр ижил эерэг $b$ тоогоор үржүүлнэ. Доод урт сум түүний доорх бүх алхмыг нэг дор хийнэ. «?» нүдэнд байх тоог олоорой.", "In the figure every short arrow multiplies by the same positive number $b$. The long arrow below does all the steps above it at once. Find the number in the box “?”.",
             n(r), [(n(wb(J)), "total-factor", ("Урт сумны үржүүлэгчийг нэг алхмынх гэж авчээ.", "The factor of the long arrow was taken for one step.")), (n(wb(J / j)), "divided", ("Урт сумны үржүүлэгчийг алхмын тоонд хуваажээ. Язгуур хэрэгтэй.", "The factor of the long arrow was divided by the number of steps. A root is needed.")), (n(wb(1 / b)), "wrong-way", ("Сумны эсрэг чиглэлд хуваах, дагуу чиглэлд үржүүлэх ёстой.", "Multiply along the arrows and divide against them."))],
             (f"$b^{j} = {rat(J)}$ тул $b = {rat(b)}$. ${rat(g)}$ гэсэн тооноос «?» хүртэл ${abs(st)}$ алхам " + ("буцаж хуваана" if st < 0 else "урагш үржүүлнэ") + f": ${rat(g)} {':' if st < 0 else chr(92) + 'cdot'} {pw(b, abs(st))} = {rat(r)}$.",
              f"$b^{j} = {rat(J)}$, so $b = {rat(b)}$. From ${rat(g)}$ to “?” there are ${abs(st)}$ steps " + ("back, so divide" if st < 0 else "forward, so multiply") + f": ${rat(g)} {':' if st < 0 else chr(92) + 'cdot'} {pw(b, abs(st))} = {rat(r)}$."),
             ("Урт сум хэдэн богино сумыг орлож байна вэ?", "How many short arrows does the long one replace?"),
             [f"Eq(({S(b)})**{j}, {S(J)})", f"Eq({S(g)}*({S(b)})**({st}), {S(r)})"], fig=geo_fig(pts, o, height=130))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Нэмэх үү, үржүүлэх үү", "Adding or multiplying"),
         ("Шугаман хэмжигдэхүүнд алхам бүр ижил тоо нэмнэ, илтгэгчид ижил тоогоор үржүүлнэ. Аль нь хэзээ түрүүлэхийг хүснэгтээр шалгаарай.", "A linear quantity adds the same number at every step, an exponential one multiplies by it. Use a table to see which is ahead and when."),
         ("Шугаман ба илтгэгч өөрчлөлтийг жишиж, байр солигдох мөчийг олох.", "Compare linear and exponential change and find when the order changes."),
         ("Алхам тутмын өөрчлөлтийг нь жишээрэй: шугаманых тогтмол, илтгэгчийнх өсөх эсвэл буурах.", "Compare the changes per step: constant for a line, growing or shrinking for an exponential."))


@D.kind("figure", 2, [(6, 1, 2, 4), (8, 1, 3, 3), (8, 1, 2, 4)])
def _(k, a, b, sh):
    inc = [a * b ** i for i in range(12)]
    r = next(i for i in range(1, 12) if sum(inc[:i]) > k * i)
    first = next(i for i in range(1, 12) if inc[i - 1] > k)
    assert r > sh
    top = max(k, inc[sh - 1])
    ym = top + 1 + (top + 1) % 2
    reg = [[(i - .4, 0), (i, 0), (i, k), (i - .4, k)] for i in range(1, sh + 1)]
    out = [[(i, 0), (i + .4, 0), (i + .4, inc[i - 1]), (i, inc[i - 1]), (i, 0)] for i in range(1, sh + 1)]
    fig = plane(x=(0, sh + 1), y=(0, ym), data=True, regions=reg, paths=out + [[*q, q[0]] for q in reg], blue=list(range(len(out), len(out) + len(reg))))
    T = lambda i: (k * i, sum(inc[:i]))
    return P(f"$A$, $B$ хоёр эхэндээ тэнцүү. Зурагт эхний ${sh}$ алхам бүрд тэдгээр хэдээр нэмэгдсэнийг үзүүлэв: зүүн талын будсан багана $A$, баруун талын хоосон багана $B$. $A$-гийн нэмэгдэл цаашид ч тогтмол, $B$-гийнх алхам бүрд ${b}$ дахин болно. $B$ хэд дэх алхмын дараа анх удаа $A$-гаас их болох вэ?",
             f"At first $A$ and $B$ are equal. The figure shows by how much each of them grew in each of the first ${sh}$ steps: the shaded bar on the left is $A$, the empty bar on the right is $B$. The increase of $A$ stays constant and that of $B$ keeps being multiplied by ${b}$. After how many steps is $B$ greater than $A$ for the first time?",
             n(r), [(n(first), "step-not-total", ("Энэ нь $B$-гийн нэг алхмын нэмэгдэл анх илүү гарах алхам. Нийт нэмэгдлийг жишээрэй.", "That is where one step of $B$ is larger for the first time. Compare the totals.")), (n(r - 1), "too-early", (f"Тэр үед $A$ нийт ${T(r - 1)[0]}$, $B$ нийт ${T(r - 1)[1]}$ нэмэгдсэн байна.", f"By then $A$ has grown by ${T(r - 1)[0]}$ in all and $B$ by ${T(r - 1)[1]}$.")), (n(r + 1), "too-late", ("Үүнээс өмнөх алхамд $B$ аль хэдийн түрүүлсэн.", "$B$ is already ahead one step before that.")), (n(r + 2), "too-late", ("$B$ үүнээс эрт түрүүлнэ.", "$B$ goes ahead earlier than that."))],
             (f"${r - 1}$ алхмын нийт нэмэгдэл: $A$ нь ${T(r - 1)[0]}$, $B$ нь ${T(r - 1)[1]}$. ${r}$ алхмынх: $A$ нь ${T(r)[0]}$, $B$ нь ${T(r)[1]}$. Иймд ${r}$.", f"Total growth in ${r - 1}$ steps: $A$ ${T(r - 1)[0]}$, $B$ ${T(r - 1)[1]}$. In ${r}$ steps: $A$ ${T(r)[0]}$, $B$ ${T(r)[1]}$. So ${r}$."),
             ("Баганууд нь нэмэгдлийг үзүүлнэ. Нэмэгдлүүдийг алхам алхмаар нэмж яваарай.", "The bars show increases. Keep adding them up step by step."),
             [f"{'+'.join(map(str, inc[:r]))} > {k}*{r}", f"{'+'.join(map(str, inc[:r - 1]))} <= {k}*{r - 1}"], fig=fig)


@D.kind("reverse", 3, [(10, 105000), (20, 176000), (5, 82000)])
def _(p, k):
    f = (1 + Q(p, 100)) ** 2 - 1
    s, one = Q(2 * k) / f, Q(k * 100, p)
    assert s.q == 1 and one.q == 1
    return P(f"Ажилтны цалинг ирэх $2$ жил бүрийн эцэст нэмэх хоёр санал байна. Нэгдүгээр санал: жил бүр ${big(k)}$ төгрөг нэмнэ. Хоёрдугаар санал: жил бүр тухайн үеийн цалинг {pc(p)}-иар нэмнэ. Одоогийн цалин $S$ төгрөг. $S$ ямар байвал $2$ жилийн дараах цалин хоёрдугаар саналаар илүү байх вэ? Хариуг тэнцэтгэл бишээр бичээрэй.",
             f"There are two offers for raising a worker's salary at the end of each of the next $2$ years. First offer: ${big(k)}$ tugriks more every year. Second offer: {pc(p)} more than the salary at that time, every year. The salary now is $S$ tugriks. For what $S$ is the salary after $2$ years higher with the second offer? Write the answer as an inequality.",
             f"$S > {big(s)}$", [(f"$S > {big(one)}$", "one-year", ("Зөвхөн эхний жилийг жишжээ. Хоёр дахь жилийн хувь өссөн цалингаас бодогдоно.", "That compares only the first year. In the second year the percent is taken from the raised salary.")), (f"$S < {big(s)}$", "wrong-way", ("Тэмдэг эсрэгээрээ. Цалин их байх тусам хувиар нэмэх нь ашигтай.", "The sign is the wrong way round. The higher the salary, the more a percent brings.")), (f"$S > {big(2 * one)}$", "arith", (f"Хоёр жилийн ${big(2 * k)}$ төгрөгийг зөвхөн нэг жилийн хувьтай жишжээ.", f"The ${big(2 * k)}$ tugriks of two years were set against the percent of one year only."))],
             (f"${dec(1 + Q(p, 100))}^2 S > S + {big(2 * k)}$, өөрөөр хэлбэл ${dec(f)}S > {big(2 * k)}$, иймд $S > {big(s)}$.", f"${dec(1 + Q(p, 100))}^2 S > S + {big(2 * k)}$, that is ${dec(f)}S > {big(2 * k)}$, so $S > {big(s)}$."),
             ("$2$ жилийн дараах цалинг хоёр саналаар $S$-ээр бичээрэй.", "Write the salary after $2$ years under both offers in terms of $S$."),
             [f"Eq({S(1 + Q(p, 100))}**2*{s}, {s}+2*{k})", f"{S(1 + Q(p, 100))}**2*{s + 1000} > {s + 1000}+2*{k}"])


@D.kind("modelling", 3, [(100, 50, 10, 2), (200, 60, 5, 3), (500, 200, 10, 2)])
def _(c, k, a, b):
    free = lambda i: c + k * i - a * b ** i
    r = max(range(12), key=free)
    full = next(i for i in range(30) if free(i) < 0)
    assert free(r) > free(r - 1) and free(r) > free(r + 1) and full not in (r, r + 1)
    return P(f"Серверийн багтаамж $n$ жилийн дараа ${c} + {k}n$ терабайт, хадгалсан өгөгдөл ${ex(a, b, 'n')}$ терабайт болно. $n$-ийн ямар бүхэл утганд сул зай хамгийн их байх вэ?", f"After $n$ years a server has room for ${c} + {k}n$ terabytes and holds ${ex(a, b, 'n')}$ terabytes of data. At what whole number $n$ is the free space largest?",
             n(r), [(n(full), "overtaken", ("Тэр жил өгөгдөл багтаамжаас анх давна.", "That is the year when the data first exceed the room.")), (n(0), "from-start", (f"Эхэндээ сул зай ${free(0)}$, харин нэг жилийн дараа ${free(1)}$ терабайт.", f"At first the free space is ${free(0)}$, but after one year it is ${free(1)}$ terabytes.")), (n(r + 1), "one-off", (f"Тэр үед сул зай ${free(r + 1)}$ терабайт, өмнөх жилийнхээсээ бага.", f"The free space is then ${free(r + 1)}$ terabytes, less than a year before."))],
             (f"Багтаамж жил бүр ${k}$ нэмэгдэнэ. Өгөгдлийн жилийн нэмэгдэл: ${',' .join(chr(92) + ' ' + str(a * b ** (i + 1) - a * b ** i) for i in range(r + 1)).lstrip(chr(92) + ' ')}$. Энэ нь {W(k, 'abl')} бага байх хугацаанд сул зай өснө, иймд $n = {r}$ үед хамгийн их, ${free(r)}$ терабайт.", f"The room grows by ${k}$ every year. The data grow by ${',' .join(chr(92) + ' ' + str(a * b ** (i + 1) - a * b ** i) for i in range(r + 1)).lstrip(chr(92) + ' ')}$. While this is less than ${k}$, the free space grows, so it is largest at $n = {r}$, namely ${free(r)}$ terabytes."),
             ("Нэг жилд багтаамж, өгөгдөл тус бүр хэдээр нэмэгдэхийг жишээрэй.", "Compare by how much the room and the data grow in one year."),
             [f"{free(r)} > {free(r - 1)}", f"{free(r)} > {free(r + 1)}", f"Eq({c}+{k}*{r}-{a}*{b}**{r}, {free(r)})"])


@D.kind("explain", 2, [0, 1, 2])
def _(i):
    if i == 0:
        return asn("$a > 0$, $b > 1$ байх $y = a \\cdot b^x$ функцийн утга $y = 1000x$ функцийнхээс ямар нэг $x$-ээс хойш үргэлж их байна.", "For $a > 0$ and $b > 1$ there is an $x$ after which the values of $y = a \\cdot b^x$ stay greater than those of $y = 1000x$.", 0,
                   ("$1000x$ алхам бүрд $1000$-аар нэмэгдэнэ. $a \\cdot b^x$-ийн алхам хязгааргүй өсөх тул эцэст нь $1000$-аас давж, зайг нөхөн түрүүлнэ.", "$1000x$ grows by $1000$ at each step. The steps of $a \\cdot b^x$ grow without limit, so in the end they pass $1000$, make up the gap and go ahead."), ("Хоёр функцийн нэг алхмын нэмэгдлийг жишээрэй.", "Compare the increases of the two functions in one step."),
                   [("$a$ маш бага, $b$ нь $1$-д маш ойр байсан ч алхам нь өссөөр байна. Гүйцэх мөч л хойшилно.", "Even with a tiny $a$ and with $b$ close to $1$ the steps keep growing. Only the moment comes later."), ("$y = 2^x$ функцийг $x = 14$ үед шалгаарай.", "Check $y = 2^x$ at $x = 14$.")],
                   ["2**14 > 1000*14", "Rational(11,10)**200/100 > 1000*200"])
    if i == 1:
        return asn("$a > 0$, $b > 1$. $x$ нэгээр ихсэх бүрд $y = a \\cdot b^x$ функц дараалсан хоёр алхамд ижил тоогоор нэмэгдэнэ.", "Let $a > 0$ and $b > 1$. When $x$ goes up by one and then by one again, $y = a \\cdot b^x$ grows by the same number both times.", 2,
                   ("Хоёр дахь алхмын нэмэгдэл нь эхнийхээсээ $b$ дахин их. $b > 1$ тул тэд тэнцүү байж чадахгүй.", "The second increase is $b$ times the first one. Since $b > 1$, they cannot be equal."), ("$y = 2^x$ функцийн дараалсан нэмэгдлүүдийг бичээд үзээрэй.", "Write down the increases of $y = 2^x$ one after another."),
                   [("$y = 2^x$: $1,\\ 2,\\ 4$ утгуудын нэмэгдэл $1$ ба $2$.", "For $y = 2^x$ the values $1,\\ 2,\\ 4$ grow by $1$ and then by $2$."), ("Нэмэгдлүүдийн харьцаа үргэлж $b$. $b = 1$ байж болох уу?", "The ratio of the increases is always $b$. Can $b$ be $1$ here?")],
                   ["Eq(simplify((x*y**2 - x*y) - y*(x*y - x)), 0)"])
    return asn("Өсөж буй илтгэгч функцийн график ба өсөж буй шугаман функцийн график яг хоёр цэгт огтлолцоно.", "The graph of an increasing exponential function and the graph of an increasing linear function meet at exactly two points.", 1,
               ("$y = 2^x$ ба $y = x + 1$ нь $(0,\\ 1)$, $(1,\\ 2)$ цэгт огтлолцоно. $y = 2^x$ ба $y = x$ огт огтлолцохгүй.", "$y = 2^x$ and $y = x + 1$ meet at $(0,\\ 1)$ and $(1,\\ 2)$. $y = 2^x$ and $y = x$ do not meet at all."), ("$y = 2^x$ графикийг $y = x$, $y = x + 1$ шулуунтай жишээрэй.", "Compare the graph of $y = 2^x$ with the lines $y = x$ and $y = x + 1$."),
               [("$y = 2^x$ ба $y = x$ шулуун огтлолцох уу?", "Do $y = 2^x$ and the line $y = x$ meet?"), ("$y = 2^x$ ба $y = x + 1$ шулууныг $x = 0$, $x = 1$ үед шалгаарай.", "Check $y = 2^x$ and the line $y = x + 1$ at $x = 0$ and $x = 1$.")],
               ["Eq(2**0, 0+1)", "Eq(2**1, 1+1)", "2**Rational(1,2) > Rational(1,2)", "2**1 > 1"])


@D.kind("compare", 3, [(200000, 30000, 20, 6), (100000, 14000, 20, 6), (500000, 60000, 20, 8)])
def _(s, k, p, N):
    A_, B_ = lambda i: Q(s - k * i), lambda i: s * (1 - Q(p, 100)) ** i
    win = [i for i in range(1, N + 1) if B_(i) < A_(i)]
    r = win[-1]
    assert win == list(range(1, r + 1)) and r < N and A_(N) > 0
    row = lambda f: ", ".join(f"${big(math.floor(f(i))) + (dec(f(i) - math.floor(f(i)))[1:] if f(i).q > 1 else '')}$" for i in (r, r + 1))
    zero = next(i for i in range(1, 99) if s - k * i <= 0)
    return P(f"Ижил утас хоёр дэлгүүрт ${big(s)}$ төгрөг байв. Хямдрал ${N}$ долоо хоног үргэлжилж, долоо хоног бүрийн эхэнд үнэ буурна. $A$ дэлгүүр тэр болгонд ${big(k)}$ төгрөг, $B$ дэлгүүр тухайн үеийн үнийн {pc(p)}-ийг хасна. $B$-д үнэ нь бага байх сүүлчийн долоо хоног хэд дэх нь вэ?",
             f"The same phone cost ${big(s)}$ tugriks in two shops. A sale goes on for ${N}$ weeks, and the prices fall at the start of every week. Each time shop $A$ takes off ${big(k)}$ tugriks and shop $B$ takes off {pc(p)} of the price at that time. Find the number of the last week in which the phone is cheaper in $B$.",
             n(r), [(n(N), "never-changes", ("$B$ эхэндээ хямд боловч бууралт нь жижгэрсээр $A$ гүйцнэ.", "$B$ is cheaper at first, but its cuts get smaller and $A$ catches up.")), (n(r + 1), "one-off", (f"Тэр долоо хоногт $A$-д аль хэдийн хямд болсон: {row(A_).split(', ')[1]} ба {row(B_).split(', ')[1]} төгрөг.", f"By that week $A$ is already cheaper: {row(A_).split(', ')[1]} against {row(B_).split(', ')[1]} tugriks.")), (n(1), "first-cut", ("Эхний хямдралыг л жишжээ. Дараагийн долоо хоногуудыг ч шалгаарай.", "That compares only the first cut. Check the weeks after it too."))],
             (f"${r}$ дэх долоо хоногт $A$: {row(A_).split(', ')[0]}, $B$: {row(B_).split(', ')[0]}. ${r + 1}$ дэх долоо хоногт $A$: {row(A_).split(', ')[1]}, $B$: {row(B_).split(', ')[1]}. Цаашид $A$ хямд хэвээр.", f"In week ${r}$: $A$ {row(A_).split(', ')[0]}, $B$ {row(B_).split(', ')[0]}. In week ${r + 1}$: $A$ {row(A_).split(', ')[1]}, $B$ {row(B_).split(', ')[1]}. After that $A$ stays cheaper."),
             ("Хоёр үнийг долоо хоног бүрээр хүснэгтэд бичээрэй.", "Write both prices week by week in a table."),
             [f"{s}*({S(1 - Q(p, 100))})**{i} {'<' if i <= r else '>'} {s}-{k}*{i}" for i in range(1, N + 1)])


@D.kind("figure", 2, [((1, 3, 7), (5, 20, 320), 5, "e"), ((1, 4, 6), (7, 22, 32), 3, "l"), ((0, 2, 6), (729, 324, 64), 4, "e")])
def _(x, y, q, k):
    if k == "e":
        b = {4: Q(2), Q(4, 9): Q(2, 3)}[Q(y[1], y[0])]
        a = y[0] / b ** x[0]
        f = lambda t: a * b ** t
        m = Q(y[1] - y[0], x[1] - x[0])
        other = y[0] + m * (q - x[0])
        nb = Q(y[1], y[0])
    else:
        m = Q(y[1] - y[0], x[1] - x[0])
        f = lambda t: y[0] + m * (t - x[0])
    assert all(f(s) == t for s, t in zip(x, y))
    t = table(["$x$", *cells(x)], [["$y$", *cells(y)]])
    r = f(q)
    if k == "e":
        assert other != r
        wr = [(n(other), "adds-steps", ("Эхний хоёр баганаар шугаман гэж үзжээ. Гурав дахь багана түүнд тохирохгүй.", "The first two columns were taken as linear. The third column does not fit that.")), (n(y[1] * nb ** (q - x[1])), "gap-ignored", (f"$x$ нь {W(x[1] - x[0], 'ins')} ихсэхэд гарсан үржүүлэгчийг нэг алхмынх гэж авчээ.", f"The factor for $x$ going up by ${x[1] - x[0]}$ was used for one step.")), (n(Q(y[1] + y[2], 2)), "average", ("Хоёр утгын дунджийг авчээ.", "That is the average of two values."))]
        why = (f"$x$ нь {W(x[1] - x[0], 'ins')} ихсэхэд $y$ нь ${rat(nb)}$ дахин болдог, иймд нэг алхмын үржүүлэгч ${rat(b)}$. Энэ нь гурав дахь баганад ч тохирно. $y = {y[1]} \\cdot {pw(b, q - x[1])} = {rat(r)}$.", f"When $x$ goes up by ${x[1] - x[0]}$, $y$ is multiplied by ${rat(nb)}$, so one step multiplies by ${rat(b)}$. The third column fits too. $y = {y[1]} \\cdot {pw(b, q - x[1])} = {rat(r)}$.")
        ck = [f"Eq({y[0]}*({S(b)})**{x[1] - x[0]}, {y[1]})", f"Eq({y[1]}*({S(b)})**{x[2] - x[1]}, {y[2]})", f"Eq({y[1]}*({S(b)})**{q - x[1]}, {S(r)})"]
    else:
        wr = [(n(Q(y[0] + y[1], 2)), "average", ("Хоёр утгын дунджийг авчээ. $x$ яг голд нь биш байна.", "That is the average of two values. This $x$ is not halfway.")), (n(y[0] + (y[1] - y[0])), "next-column", ("Энэ нь дараагийн баганын утга.", "That is the value of the next column.")), (n(y[0] + (q - x[0]) * (y[1] - y[0])), "gap-ignored", (f"$x$ нь {W(x[1] - x[0], 'ins')} ихсэхэд гарсан ${y[1] - y[0]}$ нэмэгдлийг нэг алхмынх гэж авчээ.", f"The increase ${y[1] - y[0]}$ for $x$ going up by ${x[1] - x[0]}$ was used for one step."))]
        why = (f"$x$ нь {W(x[1] - x[0], 'ins')} ихсэхэд $y$ нь ${y[1] - y[0]}$, {W(x[2] - x[1], 'ins')} ихсэхэд ${y[2] - y[1]}$ нэмэгдсэн: алхам тутам ${rat(m)}$. Шугаман тул $y = {y[0]} + {q - x[0]} \\cdot {rat(m)} = {rat(r)}$.", f"When $x$ goes up by ${x[1] - x[0]}$, $y$ grows by ${y[1] - y[0]}$, and for ${x[2] - x[1]}$ it grows by ${y[2] - y[1]}$: ${rat(m)}$ for each step. It is linear, so $y = {y[0]} + {q - x[0]} \\cdot {rat(m)} = {rat(r)}$.")
        ck = [f"Eq({y[0]}+{x[1] - x[0]}*{S(m)}, {y[1]})", f"Eq({y[1]}+{x[2] - x[1]}*{S(m)}, {y[2]})", f"Eq({y[0]}+{q - x[0]}*{S(m)}, {S(r)})"]
    return P(f"Хүснэгт шугаман эсвэл илтгэгч функцийнх.{t}$x$-ийн алхам жигд биш болохыг анхаараарай. $x = {q}$ үеийн $y$-ийг олоорой.", f"The table belongs to a linear or to an exponential function.{t}Note that the steps in $x$ are not equal. Find $y$ at $x = {q}$.",
             n(r), wr, why, ("Хоёр загвараа гурван багана бүгдэд нь шалгаарай.", "Test both models on all three columns."), ck)


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Загвар байгуулах", "Building a model"),
         ("$a$ бол $x = 0$ үеийн утга, $b$ бол $x$ нэгээр ихсэхэд үржүүлэх тоо. Загвараа өгөгдөл бүр дээр шалгаарай.", "$a$ is the value at $x = 0$ and $b$ is what one step of $x$ multiplies by. Check your model on all the data."),
         ("Зураг, график, нөхцөлөөс $y = a \\cdot b^x$ загвар байгуулж, нэгж, эхлэлийг нь солих.", "Build $y = a \\cdot b^x$ from a drawing, a graph or conditions, and change its units or its starting point."),
         ("Хоёр цэг $n$ алхмын зайтай бол утгуудын харьцаа $b^n$ болно.", "If two points are $n$ steps apart, the ratio of their values is $b^n$."))

CARPET = [(3, [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)], 9), (3, [(0, 0), (2, 0), (0, 2), (2, 2)], 6), (2, [(0, 0), (1, 0), (0, 1)], 10)]


@E.kind("figure", 2, [0, 1, 2])
def _(i):
    m, keep, side = CARPET[i]
    k, A0 = len(keep), side * side
    r = Q(k, m * m)
    pts, o = {}, []
    W_ = 4.0
    for s in range(3):
        x0 = s * (W_ + 1)
        sq = [(x0, 0.0, W_)]
        for _j in range(s):
            sq = [(x + a * w / m, y + b * w / m, w / m) for x, y, w in sq for a, b in keep]
        for q, (x, y, w) in enumerate(sq):
            ids = [f"p{s}_{q}_{c}" for c in range(4)]
            pts |= dict(zip(ids, ((x, y), (x + w, y), (x + w, y + w), (x, y + w))))
            o.append(polygon(*ids, fill=True))
        fr = [f"f{s}_{c}" for c in range(4)]
        pts |= dict(zip(fr, ((x0, 0), (x0 + W_, 0), (x0 + W_, W_), (x0, W_))))
        o.append(polygon(*fr))
    return P(f"Будсан квадратын тал ${side}$ см. Алхам бүрд будсан квадрат бүрийг ${m * m}$ тэнцүү квадратад хувааж, зарим хэсгийнх нь будгийг арилгана. Зурагт эхлэл ба эхний хоёр алхмыг үзүүлжээ. $n$ алхмын дараах будсан талбай $S$-ийн (см²) томьёог $S = a \\cdot b^n$ хэлбэрээр бичээрэй.",
             f"A shaded square has side ${side}$ cm. At every step each shaded square is cut into ${m * m}$ equal squares and some of them are cleared. The figure shows the start and the first two steps. Write a formula of the form $S = a \\cdot b^n$ for the shaded area $S$ (in cm²) after $n$ steps.",
             eq(A0, r, "n", "S"), [(eq(A0, k, "n", "S"), "count-not-area", (f"Энэ нь квадратын тоог ${k}$ дахин өсгөж байна. Квадрат бүр ${m * m}$ дахин жижгэрдгийг мартжээ.", f"That uses the number of squares, ${k}$ times as many. Each square is also ${m * m}$ times smaller.")), (eq(A0, 1 - r, "n", "S"), "lost-part", ("Энэ нь будгийг нь арилгасан хэсэг. Үржүүлэгч бол будагтай үлдэх хэсэг.", "That is the part that is cleared. The factor is the part that stays shaded.")), (eq(side, r, "n", "S"), "side-for-area", ("Эхний утганд талбайн оронд талыг авчээ.", "The side was taken instead of the area for the starting value.")), (eq(A0, Q(1, m * m), "n", "S"), "one-piece", ("Энэ нь зөвхөн нэг жижиг квадратыг үлдээвэл гарах талбай.", "That is the area if only one small square stayed shaded."))],
             (f"Эхний талбай ${side}^2 = {A0}$ см². Алхам бүрд будсан талбайн $\\frac{{{k}}}{{{m * m}}}$ үлдэнэ. Иймд {eq(A0, r, 'n', 'S')}.", f"The area at the start is ${side}^2 = {A0}$ cm². At every step $\\frac{{{k}}}{{{m * m}}}$ of the shaded area stays. So {eq(A0, r, 'n', 'S')}."),
             ("Нэг алхмын дараа талбайн ямар хэсэг будагтай үлдсэн бэ?", "What part of the area is still shaded after one step?"),
             [f"Eq({A0}*{S(r)}, {k}*Rational({side},{m})**2)", f"Eq({A0}*{S(r)}**2, {k * k}*Rational({side},{m * m})**2)"], fig=geo_fig(pts, o, height=130))


@E.kind("figure", 2, [(16, 3, Q(1, 2), 45), (27, 2, Q(2, 3), 30), (81, 2, Q(1, 3), 38)])
def _(L, k, r, sp):
    N = 3
    b = k * r
    v = L * b ** N
    assert v.q == 1
    pts, o = {"g": (0, 0)}, []
    lv = [("g", 90.0)]
    for s in range(3):
        nx = []
        for q, (p, an) in enumerate(lv):
            angs = [an] if s == 0 else [an + sp * (j - (k - 1) / 2) * (1 if k == 3 else 2) for j in range(k)]
            for j, t in enumerate(angs):
                w = 3 * float(r) ** s
                i = f"b{s}_{q}_{j}"
                pts[i] = (pts[p][0] + w * math.cos(math.radians(t)), pts[p][1] + w * math.sin(math.radians(t)))
                o.append(seg(p, i))
                nx.append((i, t))
        lv = nx
    return P(f"Модны ишийн урт ${L}$ см, энэ нь $0$ дүгээр түвшин. Мөчир бүрийн үзүүрээс дараагийн түвшний ${k}$ шинэ мөчир ургана, тус бүрийн урт өмнөх мөчрийн уртын ${rat(r)}$-тэй тэнцүү. Зурагт $2$ дугаар түвшин хүртэл үзүүлэв. ${N}$ дугаар түвшний бүх мөчрийн уртын нийлбэрийг олоорой.",
             f"The trunk of a drawn tree is ${L}$ cm long, and this is level $0$. From the end of every branch grow ${k}$ new branches of the next level, each ${rat(r)}$ as long as the branch before. The figure shows the tree up to level $2$. Find the total length of all the branches of level ${N}$.",
             u(v, "см", "cm"), [(u(L * r ** N, "см", "cm") if (L * r ** N).q == 1 else (f"${rat(L * r ** N)}$ см", f"${rat(L * r ** N)}$ cm"), "one-branch", ("Энэ нь энэ түвшний нэг мөчрийн урт.", "That is the length of one branch of this level.")), (u(L * b ** (N - 1), "см", "cm"), "one-off", ("Энэ нь $2$ дугаар түвшний нийт урт.", "That is the total length of level $2$.")), (u(L * k ** N, "см", "cm"), "length-kept", ("Мөчрийн тоог л тооцжээ. Мөчрүүд богиносдог.", "That uses only the number of branches. The branches also get shorter."))],
             (f"Түвшин бүрд мөчрийн тоо ${k}$ дахин, урт нь ${rat(r)}$ дахин болно. Нийт урт ${k} \\cdot {rat(r)} = {rat(b)}$ дахин болох тул ${L} \\cdot {pw(b, N)} = {v}$ см.", f"From level to level there are ${k}$ times as many branches, each ${rat(r)}$ as long. The total length is multiplied by ${k} \\cdot {rat(r)} = {rat(b)}$, so it is ${L} \\cdot {pw(b, N)} = {v}$ cm."),
             ("Нэг түвшнээс нөгөөд шилжихэд мөчрийн тоо, урт хоёул өөрчлөгдөнө.", "From one level to the next both the number and the length of the branches change."),
             [f"Eq({k}**{N}*{L}*({S(r)})**{N}, {v})"], fig=geo_fig(pts, o, height=170))


@E.kind("reverse", 3, [(3, Q(2)), (6, Q(3)), (16, Q(1, 2))])
def _(a, b):
    f = lambda x: a * b ** x
    p, t, m = f(0) * f(2), f(3), f(1)
    assert p == m * m and t / m == b * b
    fx = lambda c, d_: f"$f(x) = {ex(c, d_)}$"
    return P(f"$f(x) = a \\cdot b^x$ функцийн хувьд $a > 0$, $b > 0$, мөн $f(0) \\cdot f(2) = {rat(p)}$, $f(3) = {rat(t)}$. $f(x)$-ийн томьёог $a$, $b$-гийн тоон утгатай бичээрэй.", f"For the function $f(x) = a \\cdot b^x$ with $a > 0$ and $b > 0$ it is known that $f(0) \\cdot f(2) = {rat(p)}$ and $f(3) = {rat(t)}$. Write the formula for $f(x)$ with the values of $a$ and $b$.",
             fx(a, b), [(fx(m, b), "one-off", (f"${rat(m)}$ нь $f(1)$-ийн утга, $f(0)$-ийнх биш.", f"${rat(m)}$ is the value of $f(1)$, not of $f(0)$.")), (fx(a, b * b), "total-factor", (f"${rat(b * b)}$ нь $x = 1$-ээс $x = 3$ хүртэлх хоёр алхмын үржүүлэгч.", f"${rat(b * b)}$ is the factor of the two steps from $x = 1$ to $x = 3$.")), (fx(m * b, b), "wrong-way", ("$f(1)$-ээс $f(0)$ руу буцахад үржүүлэх биш, хуваана.", "To go back from $f(1)$ to $f(0)$, divide instead of multiplying."))],
             (f"$f(0) \\cdot f(2) = a \\cdot a \\cdot b^2 = (a \\cdot b)^2 = {rat(p)}$ тул $f(1) = a \\cdot b = {rat(m)}$. $b^2 = f(3) : f(1) = {rat(t)} : {rat(m)} = {rat(b * b)}$, $b = {rat(b)}$, $a = {rat(m)} : {par(b)} = {a}$.", f"$f(0) \\cdot f(2) = a \\cdot a \\cdot b^2 = (a \\cdot b)^2 = {rat(p)}$, so $f(1) = a \\cdot b = {rat(m)}$. Then $b^2 = f(3) : f(1) = {rat(t)} : {rat(m)} = {rat(b * b)}$, $b = {rat(b)}$ and $a = {rat(m)} : {par(b)} = {a}$."),
             ("$f(0) \\cdot f(2)$ үржвэрийг $a$, $b$-ээр бичээд, $f(1)$-тэй жишээрэй.", "Write the product $f(0) \\cdot f(2)$ with $a$ and $b$ and compare it with $f(1)$."),
             [f"Eq({a}*({a}*({S(b)})**2), {S(p)})", f"Eq({a}*({S(b)})**3, {S(t)})"])


PCT = [(60, Q(1, 2), (0, 100), 25, ("Саванд үлдсэн усны хэмжээ", "The amount of water left in a tank"), ("цагийн", "hours"), ("л", "L")),
       (40, Q(3, 2), (0, 250), 25, ("Нууран дахь загасны тоо", "The number of fish in a lake"), ("жилийн", "years"), ("загас", "fish")),
       (18, Q(2), (0, 400), 100, ("Талхан дээрх хөгцний талбай", "The area of the mould on a piece of bread"), ("хоногийн", "days"), ("см²", "cm²"))]


@E.kind("figure", 2, [0, 1, 2])
def _(i):
    a, b, y, st, q, tm, un = PCT[i]
    p2, v = 100 * b ** 2, a * b ** 2
    assert v.q == 1 and p2.q == 1 and p2 % st == 0 and (100 * b) % st == 0
    return P(f"{q[0]} илтгэгч байдлаар өөрчлөгдөнө. Зурагт $x$ {tm[0]} дараах утга нь эхний утгын хэдэн хувьтай тэнцүү болохыг үзүүлэв. $x = 2$ үед бодит утга нь ${v}$ {un[0]} байв. $x$ {tm[0]} дараах бодит утга $y$-ийг $y = a \\cdot b^x$ хэлбэрээр бичээрэй.".replace("загас байв", "байв"),
             f"{q[1]} changes exponentially. The figure shows what percent of the starting value it is after $x$ {tm[1]}. At $x = 2$ the real value was ${v}$ {un[1]}. Write the real value $y$ after $x$ {tm[1]} in the form $y = a \\cdot b^x$.",
             eq(a, b), [(eq(100, b), "percent-as-amount", ("$100$ нь хувь. Эхний бодит утгыг олоорой.", "$100$ is a percent. Find the real value at the start.")), (eq(v, b), "wrong-start", (f"${v}$ нь $x = 2$ үеийн утга, $x = 0$ үеийнх биш.", f"${v}$ is the value at $x = 2$, not at $x = 0$.")), (eq(a, b ** 2), "total-factor", (f"${rat(b ** 2)}$ нь хоёр алхмын нийт үржүүлэгч.", f"${rat(b ** 2)}$ is the total factor of two steps."))],
             (f"График $100\\%$, {pc(100 * b)}, {pc(p2)} гэсэн цэгүүдийг дайрах тул $b = {rat(b)}$. $x = 2$ үеийн ${v}$ нь эхний утгын {pc(p2)}: $a = {v} : {dec(b ** 2)} = {a}$. Иймд {eq(a, b)}.", f"The graph passes through $100\\%$, {pc(100 * b)} and {pc(p2)}, so $b = {rat(b)}$. The ${v}$ at $x = 2$ is {pc(p2)} of the starting value: $a = {v} : {dec(b ** 2)} = {a}$. So {eq(a, b)}."),
             ("$x = 2$ үед график хэдэн хувийг үзүүлж байна вэ?", "What percent does the graph show at $x = 2$?"),
             [f"Eq({a}*({S(b)})**2, {v})", f"Eq(Rational({v}, {a})*100, {p2})"],
             fig=gf([flt(100, b)], 0, 4 if b < 1 else 3, 1, y, pi=False, ys=st, h=6, height=220, names=("x", "%")))


@E.kind("figure", 2, [(3, Q(3), 2, 30, 5), (6, Q(2), 2, 28, 4), (16, Q(1, 2), 2, 20, 4)])
def _(a, b, k, top, st):
    y2 = a * b ** k
    m = Q(y2 - a, k)
    L = f"{rat(m)}x + {a}"
    assert m.q == 1
    X = (-1, 3)
    return P(f"$y = {L}$ шулуун ба $y = a \\cdot b^x$ функцийн график $x = 0$, $x = {k}$ үед огтлолцоно. Зураг масштабгүй. Илтгэгч функцийн тэгшитгэлийг $a$, $b$-гийн тоон утгатай бичээрэй, $b > 0$.",
             f"The line $y = {L}$ and the graph of $y = a \\cdot b^x$ meet at $x = 0$ and at $x = {k}$. Not to scale. Write the equation of the exponential function with the values of $a$ and $b$, where $b > 0$.",
             eq(a, b), [(eq(a, b ** k), "total-factor", (f"${rat(b ** k)}$ нь ${k}$ алхмын нийт үржүүлэгч.", f"${rat(b ** k)}$ is the total factor of ${k}$ steps.")), (eq(a, Q(b ** k) / k), "divided", ("Нийт үржүүлэгчийг алхмын тоонд хуваажээ. Язгуур хэрэгтэй.", "The total factor was divided by the number of steps. A root is needed.")), (eq(y2, b), "wrong-start", (f"Энэ нь $x = {k}$ үеийн утгыг $a$ гэж авсан байна.", f"This takes the value at $x = {k}$ for $a$.")), (eq(a, 1 / b), "wrong-way", ("Харьцааг эсрэгээр авчээ.", "The ratio is the wrong way round."))],
             (f"Шулуунаас $x = 0$ үед $y = {a}$, $x = {k}$ үед $y = {rat(y2)}$. $b^{k} = {rat(y2)} : {a} = {rat(b ** k)}$ тул $b = {rat(b)}$, {eq(a, b)}.", f"The line gives $y = {a}$ at $x = 0$ and $y = {rat(y2)}$ at $x = {k}$. So $b^{k} = {rat(y2)} : {a} = {rat(b ** k)}$, $b = {rat(b)}$ and {eq(a, b)}."),
             ("Огтлолцлын хоёр цэгийг шулууны тэгшитгэлээс олоорой.", "Find the two meeting points from the equation of the line."),
             [f"Eq({S(m)}*0+{a}, {a})", f"Eq({S(m)}*{k}+{a}, {a}*({S(b)})**{k})"],
             fig=gf([flt(a, b), lambda x: float(m) * x + a], X[0], X[1], 1, (0, top), pi=False, noy=True, nox=True, ys=st, blue=(1,), h=5, height=190))


@E.kind("reverse", 3, [(Q(1, 2), 31), (Q(2, 3), 26), (Q(3, 4), 15)])
def _(q, k):
    c = int(1 / (1 - q))
    r = next(i for i in range(1, 20) if c ** i == k + 1)
    left = lambda i: (1 - q) ** i
    assert (1 - left(r)) / left(r) == k and [i for i in range(1, 20) if (1 - left(i)) == k * left(i)] == [r]
    return P(f"$A$ саванд ус бий, $B$ сав хоосон. Цаг бүр $A$-д тухайн үед байгаа усны ${rat(q)}$ хэсэг нь $B$ рүү урсана. Гаднаас ус нэмэгдэхгүй, гадагш ус гарахгүй. Хэдэн цагийн дараа $B$ дахь ус $A$ дахь уснаас ${k}$ дахин их болох вэ?",
             f"Tank $A$ holds water and tank $B$ is empty. Every hour ${rat(q)}$ of the water that is in $A$ at that time flows into $B$. No water is added from outside and none is lost. After how many hours is there ${k}$ times as much water in $B$ as in $A$?",
             n(r), [(n(r - 1), "too-early", (f"Тэр үед $B$ дахь ус $A$ дахиас ${c ** (r - 1) - 1}$ дахин их байна.", f"At that time $B$ holds ${c ** (r - 1) - 1}$ times as much as $A$.")), (n(r + 1), "too-late", (f"Тэр үед $B$ дахь ус $A$ дахиас ${c ** (r + 1) - 1}$ дахин их байна.", f"At that time $B$ holds ${c ** (r + 1) - 1}$ times as much as $A$.")), (n(k + 1), "halfway", ("Энэ нь нийт ус $A$ дахь уснаас хэд дахин их болохыг үзүүлнэ.", "That is how many times as much water there is in all as in $A$."))],
             (f"$A$-д ус $m$ бол $B$-д ${k}m$, нийт ${k + 1}m$. Иймд $A$-д анхны усны $\\frac{{1}}{{{k + 1}}}$ үлдсэн байна. Цаг бүр $A$-д ${rat(1 - q)}$ хэсэг нь үлдэнэ: ${pw(1 - q, r)} = \\frac{{1}}{{{k + 1}}}$, өөрөөр хэлбэл ${r}$ цаг.", f"If $A$ holds $m$, then $B$ holds ${k}m$ and there is ${k + 1}m$ in all. So $\\frac{{1}}{{{k + 1}}}$ of the first water is left in $A$. Every hour ${rat(1 - q)}$ of it stays: ${pw(1 - q, r)} = \\frac{{1}}{{{k + 1}}}$, which takes ${r}$ hours."),
             ("Хоёр савны нийт ус өөрчлөгдөхгүй. Тэр үед нийт усны ямар хэсэг нь $A$-д байх вэ?", "The total in the two tanks does not change. What part of it is in $A$ at that time?"),
             [f"Eq(1 - ({S(1 - q)})**{r}, {k}*({S(1 - q)})**{r})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Амьдрал дахь илтгэгч өөрчлөлт", "Exponential change around us"),
          ("Нэг алхам гэж юу болохыг эхлээд тогтоогоод, үржүүлэгчийг нь олоорой. Хариу бодит байдалд тохирох ёстой.", "First settle what one step is and find its factor. The answer must make sense in real life."),
          ("Бодит нөхцөлийг илтгэгч загвараар бичиж, хамгийн бага, хамгийн их тохирох утгыг олох.", "Model a real situation with powers and find the least or greatest value that works."),
          ("Нөхцөл анх биелэх эсвэл зөрчигдөх мөчийг зэргүүдийг дарааллаар нь бодож олно.", "Work out the powers in order to see when a condition is first met or broken."))


@F_.kind("modelling", 2, [(512, 60, 5), (800, 100, 4), (640, 30, 2)])
def _(z, D_, c):
    lim = Q(D_, c)
    r = next(i for i in range(1, 30) if Q(z, 2 ** (i - 1)) <= lim)
    v = [Q(z, 2 ** i) for i in range(r)]
    return P(f"Газрын зургийн программд $1$ дүгээр түвшинд дэлгэцийн $1$ см нь ${z}$ км-ийг үзүүлнэ. Түвшин нэгээр нэмэгдэх бүрд энэ зай $2$ дахин багасна. ${D_}$ км зайтай хоёр тосгон дэлгэц дээр хоорондоо ${c}$ см-ээс багагүй зайтай харагдах хамгийн бага түвшин хэд вэ?",
             f"In a map program $1$ cm on the screen shows ${z}$ km at level $1$. Every time the level goes up by one, this distance is divided by $2$. What is the lowest level at which two villages ${D_}$ km apart are at least ${c}$ cm apart on the screen?",
             n(r), [(n(r - 1), "one-off", (f"Тэр түвшинд $1$ см нь ${rat(v[-2])}$ км тул хоёр тосгон ${c}$ см-ээс ойр харагдана.", f"At that level $1$ cm shows ${rat(v[-2])}$ km, so the villages are less than ${c}$ cm apart.")), (n(r + 1), "too-late", ("Үүнээс өмнөх түвшинд нөхцөл аль хэдийн биелсэн.", "The condition already holds one level before that.")), (n(lim), "halfway", (f"Энэ нь $1$ см-т оногдох хамгийн их зай, км-ээр.", "That is the greatest distance that $1$ cm may show, in km."))],
             (f"$1$ см нь ${D_} : {c} = {rat(lim)}$ км-ээс ихгүйг үзүүлэх ёстой. Түвшнүүд: ${ls(v)}$ км. Нөхцөл анх ${r}$ дүгээр түвшинд биелнэ.", f"$1$ cm must show at most ${D_} : {c} = {rat(lim)}$ km. Level by level: ${ls(v)}$ km. The condition first holds at level ${r}$."),
             ("Дэлгэцийн $1$ см хамгийн ихдээ хэдэн км-ийг үзүүлж болох вэ?", "How many kilometres may $1$ cm of the screen show at most?"),
             [f"Rational({z}, 2**{r - 1})*{c} <= {D_}", f"Rational({z}, 2**{r - 2})*{c} > {D_}"])


@F_.kind("modelling", 2, [(100, 2, 50000), (500, 2, 100000), (100, 3, 100000)])
def _(a, b, T):
    tot = lambda i: sum(a * b ** j for j in range(i))
    r = max(i for i in range(1, 40) if tot(i) <= T)
    last = max(i for i in range(1, 40) if a * b ** (i - 1) <= T)
    assert last != r
    return P(f"Тэмүүжин хуримтлалын хайрцагт эхний өдөр ${a}$ төгрөг, дараагийн өдөр бүр өмнөх өдрийнхөөсөө ${b}$ дахин их мөнгө хийнэ. Түүнд нийт ${big(T)}$ төгрөг бий. Энэ журмаар хамгийн олондоо хэдэн өдөр мөнгө хийж чадах вэ?",
             f"Temuujin puts ${a}$ tugriks into a savings box on the first day and every next day ${b}$ times as much as the day before. He has ${big(T)}$ tugriks in all. For at most how many days can he follow this rule?",
             n(r), [(n(last), "sum-ignored", (f"Тэр өдрийн ${big(a * b ** (last - 1))}$ төгрөг дангаараа багтах боловч өмнөх өдрүүдийн мөнгийг нэмээгүй байна.", f"The ${big(a * b ** (last - 1))}$ tugriks of that day alone would fit, but the earlier days were not added.")), (n(r - 1), "too-early", ("Дахиад нэг өдөр хийх мөнгө үлдэнэ.", "There is enough money left for one more day.")), (n(T // a), "constant", ("Өдөр бүр ижил мөнгө хийнэ гэж үзжээ.", "This takes the same amount every day."))],
             (f"${r}$ өдөрт нийт ${big(tot(r))}$ төгрөг хийнэ. Дараагийн өдөр ${big(a * b ** r)}$ төгрөг хэрэгтэй, нийт ${big(tot(r + 1))}$ болж {W(T, 'abl')} давна.", f"In ${r}$ days he puts in ${big(tot(r))}$ tugriks. The next day needs ${big(a * b ** r)}$ tugriks, ${big(tot(r + 1))}$ in all, which is more than ${big(T)}$."),
             ("Өдөр бүрийн нийт дүнг хүснэгтэд бичээрэй.", "Write the running total day by day in a table."),
             [f"Eq({'+'.join(str(a * b ** j) for j in range(r))}, {tot(r)})", f"{tot(r)} <= {T}", f"{tot(r) + a * b ** r} > {T}"])


def paper():
    """A0 = 1 m², cut in halves: A1, A2, A3, A4, to scale (sides in the ratio 1 : root 2)."""
    w, h = 4 * 2 ** .5, 4.0
    pts = {"a": (0, 0), "b": (w, 0), "c": (w, h), "d": (0, h)}
    o = [polygon("a", "b", "c", "d")]
    x0, y0, x1, y1 = 0.0, 0.0, w, h
    for i in range(1, 5):
        if i % 2:
            m = (x0 + x1) / 2
            pts |= {f"s{i}": (m, y0), f"e{i}": (m, y1), f"t{i}": ((x0 + m) / 2, (y0 + y1) / 2)}
            x0 = m
        else:
            m = (y0 + y1) / 2
            pts |= {f"s{i}": (x0, m), f"e{i}": (x1, m), f"t{i}": ((x0 + x1) / 2, (m + y1) / 2)}
            y1 = m
        o += [seg(f"s{i}", f"e{i}"), note(f"t{i}", f"A{i}")]
    return geo_fig(pts, o, height=170)


@F_.kind("figure", 2, [(4, 80), (3, 120), (2, 100)])
def _(k, g):
    v = Q(g, 2 ** k)
    assert v.q == 1
    c = lambda x: u(x, "г", "g")
    return P(f"$A0$ хэмжээтэй цаасны талбай $1$ м². Түүнийг хагаслахад $A1$, дахин хагаслахад $A2$ гарна, цааш мөн адил. Зурагт бүтэн тэгш өнцөгт нь $A0$. $1$ м² нь ${g}$ г жинтэй цаасны нэг $A{k}$ хуудас хэдэн грамм вэ?", f"A sheet of size $A0$ has area $1$ m². Cutting it in half gives $A1$, cutting that in half gives $A2$, and so on. In the figure the whole rectangle is $A0$. The paper weighs ${g}$ g for each $1$ m². How many grams does one $A{k}$ sheet weigh?",
             c(v), [(c(v * 2), "one-off", (f"Энэ нь $A{k - 1}$ хуудасны жин.", f"That is the weight of an $A{k - 1}$ sheet.")), (c(v / 2), "one-off", (f"Энэ нь $A{k + 1}$ хуудасны жин.", f"That is the weight of an $A{k + 1}$ sheet.")), ((f"${rat(Q(g, k))}$ г", f"${rat(Q(g, k))}$ g") if k != 2 else c(g), "divided", (("$A0$ хуудсыг дугаарынх нь тоонд хуваажээ. Алхам бүрд хагаслана.", "The $A0$ sheet was divided by the number in the name. Every step halves it.") if k != 2 else ("Энэ нь $A0$ хуудасны жин.", "That is the weight of an $A0$ sheet.")))],
             (f"$A{k}$-ийн талбай $\\left(\\frac{{1}}{{2}}\\right)^{k} = \\frac{{1}}{{{2 ** k}}}$ м², жин ${g} \\cdot \\frac{{1}}{{{2 ** k}}} = {v}$ г.", f"The area of $A{k}$ is $\\left(\\frac{{1}}{{2}}\\right)^{k} = \\frac{{1}}{{{2 ** k}}}$ m² and its weight is ${g} \\cdot \\frac{{1}}{{{2 ** k}}} = {v}$ g."),
             (f"$A0$ хуудсаас хэдэн $A{k}$ хуудас гарах вэ?", f"How many $A{k}$ sheets come out of one $A0$ sheet?"),
             [f"Eq({v}*2**{k}, {g})"], fig=paper())


@F_.kind("modelling", 2, [(440, 20000, 1), (440, 20, -1), (110, 20000, 1)])
def _(f0, lim, s):
    up = s > 0
    f = lambda i: Q(f0) * Q(2) ** (s * i)
    ok = lambda i: f(i) <= lim if up else f(i) >= lim
    r = max(i for i in range(30) if ok(i))
    sh = lambda v: big(v) if v.q == 1 else dec(v)
    lin = int(Q(lim, f0)) if up else Q(f0, lim)
    return P(f"Авиа нэг октав {'дээшлэхэд түүний давтамж $2$ дахин ихэснэ' if up else 'доошлоход түүний давтамж $2$ дахин багасна'}. Хүний чих ойролцоогоор ${big(lim)}$ герц{'ээс ихгүй' if up else 'ээс багагүй'} давтамжтай авиаг сонсдог. ${f0}$ герц давтамжтай авиаг хамгийн олондоо хэдэн бүтэн октав {'дээшлүүлэхэд' if up else 'доошлуулахад'} сонсогдсон хэвээр байх вэ?",
             f"When a note goes {'up' if up else 'down'} by one octave, its frequency is {'multiplied' if up else 'divided'} by $2$. People hear notes of {'at most' if up else 'at least'} about ${big(lim)}$ hertz. By at most how many whole octaves can a note of ${f0}$ hertz go {'up' if up else 'down'} and still be heard?",
             n(r), [(n(r + 1), "one-off", (f"Тэр үед давтамж ${sh(f(r + 1))}$ герц, сонсголын хязгаараас гарна.", f"The frequency would be ${sh(f(r + 1))}$ hertz, outside the range of hearing.")), (n(r - 1), "too-early", (f"Тэр үед ${sh(f(r - 1))}$ герц. Дахиад нэг октав багтана.", f"That gives ${sh(f(r - 1))}$ hertz. One more octave fits.")), (n(lin), "divided", ("Хоёр давтамжийг нэг удаа хуваажээ. Октав бүрд давтамж $2$ дахин өөрчлөгдөнө.", "The two frequencies were divided once. Every octave changes the frequency by a factor of $2$."))],
             (f"${',' .join(chr(92) + ' ' + sh(f(i)) for i in range(r + 2)).lstrip(chr(92) + ' ')}$. Сүүлийнх нь хязгаараас гарсан тул ${r}$ октав.", f"${',' .join(chr(92) + ' ' + sh(f(i)) for i in range(r + 2)).lstrip(chr(92) + ' ')}$. The last one is outside the range, so ${r}$ octaves."),
             ("Давтамжуудыг октав октаваар дараалуулан бичээрэй.", "Write the frequencies octave by octave."),
             [f"{S(f(r))} {'<=' if up else '>='} {lim}", f"{S(f(r + 1))} {'>' if up else '<'} {lim}"])


@F_.kind("modelling", 2, [(512, 4), (1024, 3), (256, 5)])
def _(N, k):
    left = N // 2 ** k
    r = left // 2
    return P(f"Барилдаанд ${N}$ бөх оролцоно. Тойрог бүрд үлдсэн бөхчүүд хос хосоороо барилдаж, унасан нь хасагдана. Яг ${k}$ удаа давж, дараа нь унасан хэдэн бөх байх вэ?", f"${N}$ wrestlers enter a contest. In every round those still in it wrestle in pairs, and the one who falls is out. How many wrestlers win exactly ${k}$ times and then fall?",
             n(r), [(n(left), "at-least", (f"Энэ нь ${k}$ ба түүнээс олон удаа давсан бөхийн тоо.", f"That is the number of wrestlers who win ${k}$ times or more.")), (n(left * 2), "one-off", (f"Энэ нь ${k}$ дугаар тойрогт барилдсан бөхийн тоо.", f"That is the number who wrestle in round ${k}$.")), (n(N - left), "fewer-wins", (f"Энэ нь ${k}$-аас цөөн удаа давсан бөхийн тоо.".replace(f"${k}$-аас", W(k, "abl")), f"That is the number of wrestlers who win fewer than ${k}$ times."))],
             (f"${k}$ тойргийн дараа ${N} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{k} = {left}$ бөх үлдэнэ. Дараагийн тойрогт тэдний тал нь, ${r}$ нь унана.", f"After ${k}$ rounds ${N} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{k} = {left}$ wrestlers are left. In the next round half of them, ${r}$, fall."),
             (f"Яг ${k}$ удаа давсан бөх хэд дүгээр тойрогт унасан бэ?", f"In which round does a wrestler with exactly ${k}$ wins fall?"),
             [f"Eq({N}/2**{k} - {N}/2**{k + 1}, {r})"])


@F_.kind("modelling", 3, [(3, 6, 40, 200), (4, 12, 15, 150), (2, 6, 10, 100)])
def _(h, t, lo, hi):
    k = t // h
    m = lo * 2 ** k
    assert t % h == 0 and m < hi
    iv = lambda a, b: f"${rat(a)} \\le D \\le {rat(b)}$"
    return P(f"Эмийн хэмжээ бие дотор ${h}$ цаг тутамд хагасална. Биед $D$ мг эмийг нэг дор тарив. Анхнаасаа эхлэн ${t}$ цагийн турш биед байгаа эм ${lo}$ мг-аас багагүй, ${hi}$ мг-аас ихгүй байх ёстой. $D$-ийн боломжит утгыг давхар тэнцэтгэл бишээр бичээрэй.",
             f"The amount of a medicine in the body is halved every ${h}$ hours. A dose of $D$ mg is injected all at once. For ${t}$ hours from that moment there must be no less than ${lo}$ mg and no more than ${hi}$ mg in the body. Write the possible values of $D$ as a double inequality.",
             iv(m, hi), [(iv(lo, hi), "decay-ignored", (f"${t}$ цагийн турш эм багасахыг тооцоогүй байна.", f"The fall during the ${t}$ hours is not used.")), (iv(lo * k, hi), "adds-steps", (f"Хагаслалтын тоогоор үржүүлжээ. ${k}$ хагаслалт нь ${2 ** k}$ дахин бууруулна.", f"This multiplies by the number of halvings. ${k}$ halvings make the amount ${2 ** k}$ times smaller.")), (iv(lo, Q(hi, 2 ** k)), "end-for-start", ("Энэ нь хугацааны эцэст үлдсэн эмийн хязгаар. $D$ бол анхны хэмжээ.", "These are limits for what is left at the end. $D$ is the amount at the start."))],
             (f"Хамгийн их нь эхэндээ: $D \\le {hi}$. Хамгийн бага нь эцэст нь, ${t} : {h} = {k}$ хагаслалтын дараа: $\\frac{{D}}{{{2 ** k}}} \\ge {lo}$, өөрөөр хэлбэл $D \\ge {m}$.", f"The amount is largest at the start: $D \\le {hi}$. It is smallest at the end, after ${t} : {h} = {k}$ halvings: $\\frac{{D}}{{{2 ** k}}} \\ge {lo}$, so $D \\ge {m}$."),
             ("Эм хэзээ хамгийн их, хэзээ хамгийн бага байх вэ?", "When is the amount largest and when is it smallest?"),
             [f"Eq({m}*Rational(1,2)**{k}, {lo})", f"{m} < {hi}"])


@F_.kind("modelling", 2, [(320, 4, 3), (250, 5, 3), (270, 3, 3)])
def _(V, q, k):
    r = 1 - Q(1, q)
    v = V * r ** k
    assert v.q == 1
    c = lambda x: u(x, "мл", "ml") if Q(10 * x).q == 1 or Q(x).q == 1 else (f"${rat(x)}$ мл", f"${rat(x)}$ ml")
    return P(f"Аяганд ${V}$ мл цэвэр шүүс байв. Аяганд байгаа шингэний $\\frac{{1}}{{{q}}}$-ийг уугаад, оронд нь ижил хэмжээний ус нэмж холив. Үүнийг нийт ${k}$ удаа хийв. Аяганд хэдэн миллилитр шүүс үлдсэн бэ?".replace(f"$\\frac{{1}}{{{q}}}$-ийг", f"$\\frac{{1}}{{{q}}}$ хэсгийг"), f"A cup held ${V}$ ml of pure juice. Someone drank $\\frac{{1}}{{{q}}}$ of the liquid in the cup, added the same amount of water and stirred. This was done ${k}$ times in all. How many millilitres of juice are left in the cup?",
             c(v), [(c(V * (1 - Q(k, q))), "adds-steps", ("Удаа бүр ижил хэмжээний шүүс ууна гэж үзжээ. Хоёр дахь удаагаас холимог ууж байгаа.", "This takes the same amount of juice each time. From the second time on it is a mixture.")), (c(V * r ** (k - 1)), "one-off", ("Энэ нь нэг удаа цөөн хийсний дараах хэмжээ.", "That is the amount after one time fewer.")), (c(V - v), "drunk", ("Энэ нь уусан шүүс.", "That is the juice that was drunk."))],
             (f"Удаа бүр шүүсний ${rat(r)}$ хэсэг үлдэнэ: ${V} \\cdot {pw(r, k)} = {v}$ мл.", f"Each time ${rat(r)}$ of the juice stays: ${V} \\cdot {pw(r, k)} = {v}$ ml."),
             ("Ус нэмэхэд шүүсний хэмжээ өөрчлөгдөх үү?", "Does adding water change the amount of juice?"),
             [f"Eq({V}*({S(r)})**{k}, {v})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олж засах", "Find and correct the mistake"),
         ("Бодолт бүрд нэг алдаа бий. Асуусан зүйлийг зөвөөр нь бичээрэй.", "Every solution has one mistake. Write correctly what is asked."),
         ("Үржүүлэгч, эхний утга, хугацаанд гардаг алдааг таньж засах.", "Spot and correct mistakes with the factor, the starting value and the time."),
         ("Гарсан загварыг өгөгдсөн цэг бүрд орлуулж шалгаарай.", "Put every given point into the model to check it."))


@G.kind("find-the-mistake", 2, [(10,), (30,), (7,)])
def _(a):
    b, up = Q(3, 2), lambda v: math.floor(v + Q(1, 2))
    his, ex_ = [a], [Q(a)]
    for _i in range(3):
        his.append(up(his[-1] * b)), ex_.append(ex_[-1] * b)
    r = up(ex_[3])
    assert his[3] != r
    t = table(["$x$", "$0$", "$1$", "$2$", "$3$"], [["$y$", *[f"${v}$" for v in his]]])
    return P(f"$y = {a} \\cdot 1.5^x$ загвараар Анужин хүснэгт бөглөжээ. Тэрээр алхам бүрд гарсан тоогоо бүхэл хүртэл тоймлоод, тоймолсон тоогоо цааш $1.5$-аар үржүүлсэн тул сүүлийн утга буруу.{t}Дунд нь тоймлохгүй бодож, $x = 3$ үеийн утгыг зөвхөн төгсгөлд нь бүхэл хүртэл тоймлож бичээрэй.",
             f"Anujin filled in a table for the model $y = {a} \\cdot 1.5^x$. At every step she rounded the result to a whole number and went on multiplying the rounded number by $1.5$, so the last value is wrong.{t}Work without rounding on the way, and write the value at $x = 3$ rounded to a whole number only at the end.",
             n(r), [(n(his[3]), "rounded-early", ("Энэ нь дунд нь тоймолсон утга.", "That is the value with rounding on the way.")), (n(r - 1), "arith", (f"Яг утга ${dec(ex_[3])}$. Түүнд хамгийн ойр бүхэл тоог олоорой.", f"The exact value is ${dec(ex_[3])}$. Find the whole number nearest to it.")), (n(his[2]), "one-off", ("Энэ нь хүснэгтийн $x = 2$ үеийн утга.", "That is the value at $x = 2$ in the table.")), (d(a * (1 + 3 * Q(1, 2))), "adds-steps")],
             (f"${a} \\cdot 1.5^3 = {a} \\cdot 3.375 = {dec(ex_[3])} \\approx {r}$. Алхам бүрийн тоймлолын алдаа дараагийн үржүүлэлтээр томорчээ.", f"${a} \\cdot 1.5^3 = {a} \\cdot 3.375 = {dec(ex_[3])} \\approx {r}$. The rounding error of every step grew with the next multiplication."),
             ("$1.5^3$-ийг эхлээд яг бодоорой.", "Work out $1.5^3$ exactly first."),
             [f"Eq({a}*Rational(3,2)**3, {S(ex_[3])})", f"Eq(floor({S(ex_[3])}+Rational(1,2)), {r})", f"Ne({his[3]}, {r})"])


@G.kind("find-the-mistake", 3, [(4, 2, 2, 3), (3, 2, 1, 4), (5, 3, 1, 2)])
def _(a, b, p, q):
    f = lambda x: a * b ** x
    return P(f"$f(x) = {ex(a, b)}$. Саруул «${p} + {q} = {p + q}$ тул $f({p}) \\cdot f({q}) = f({p + q})$» гэжээ. Энэ буруу. $f({p}) \\cdot f({q}) = k \\cdot f({p + q})$ байх $k$ тоог олоорой.", f"Let $f(x) = {ex(a, b)}$. Saruul says, “${p} + {q} = {p + q}$, so $f({p}) \\cdot f({q}) = f({p + q})$.” This is wrong. Find the number $k$ for which $f({p}) \\cdot f({q}) = k \\cdot f({p + q})$.",
             n(a), [(n(1), "claim-kept", ("Энэ бол Саруулын хэлсэн буруу тэнцэтгэл.", "That is Saruul's false equality.")), (n(a * a), "both-counted", (f"Зүүн талд ${a}$ хоёр удаа орсон, гэвч $f({p + q})$-д нэг нь бий.".replace(f"$f({p + q})$-д", f"$f({p + q})$ дотор"), f"On the left ${a}$ occurs twice, but one of them is in $f({p + q})$ already.")), (n(b), "base-taken", ("Суурь нь хоёр талд ижил зэрэгтэй, хураагдана.", "The base has the same exponent on both sides and cancels.")), (n(2 * a), "doubled", (f"${a}$-г хоёр удаа нэмсэн биш, үржүүлсэн.".replace(f"${a}$-г", W(a, 'acc')), f"The two factors ${a}$ are multiplied, not added."))],
             (f"$f({p}) \\cdot f({q}) = {a} \\cdot {a} \\cdot {b}^{{{p + q}}}$, харин $f({p + q}) = {a} \\cdot {b}^{{{p + q}}}$. Иймд $k = {a}$.", f"$f({p}) \\cdot f({q}) = {a} \\cdot {a} \\cdot {b}^{{{p + q}}}$, but $f({p + q}) = {a} \\cdot {b}^{{{p + q}}}$. So $k = {a}$."),
             (f"Үржвэрт ${a}$ гэсэн үржигдэхүүн хэдэн удаа орох вэ?", f"How many times does the factor ${a}$ occur in the product?"),
             [f"Eq({f(p)}*{f(q)}, {a}*{f(p + q)})"])


@G.kind("find-the-mistake", 2, [(200, 5, 3), (300, 2, 3), (150, 16, 2)])
def _(p, a, t):
    b, w = 1 + Q(p, 100), Q(p, 100)
    r, his, lin_ = a * b ** t, a * w ** t, a * (1 + t * w)
    assert r.q == his.q == lin_.q == 1
    c = lambda v: u(v, "мг", "mg")
    return P(f"Бактерийн масс цаг бүр {pc(p)}-иар өснө. Эхэндээ ${a}$ мг байв. Отгон «{pc(p)}-иар өснө гэдэг нь ${dec(w)}$ дахин болно гэсэн үг» гээд ${t}$ цагийн дараах массыг ${a} \\cdot {dec(w)}^{t} = {his}$ мг гэж олжээ. Энэ буруу. Зөв массыг олоорой.",
             f"The mass of some bacteria grows by {pc(p)} every hour. At the start it was ${a}$ mg. Otgon says, “Growing by {pc(p)} means becoming ${dec(w)}$ times as large”, and finds ${a} \\cdot {dec(w)}^{t} = {his}$ mg for the mass after ${t}$ hours. This is wrong. Find the correct mass.",
             c(r), [(c(his), "claim-kept", ("Энэ бол Отгоны олсон буруу утга. Өсөлт дээр өмнө нь байсан массыг нэмэх ёстой.", "That is Otgon's wrong value. The mass that was there before must be added to the growth.")), (c(lin_), "adds-steps", (f"Цаг бүр анхны массын {pc(p)}-ийг нэмжээ. Хувь нь тухайн үеийн массаас бодогдоно.", f"This adds {pc(p)} of the first mass every hour. The percent is taken from the mass at that time.")), (c(a * b ** (t - 1)), "one-off", (f"Энэ нь ${t - 1}$ цагийн дараах масс.", f"That is the mass after ${t - 1}$ {'hour' if t == 2 else 'hours'}."))],
             (f"{pc(p)}-иар өсвөл $100\\% + {p}\\% = {100 + p}\\%$ болно, үржүүлэгч ${dec(b)}$. ${a} \\cdot {dec(b)}^{t} = {r}$ мг.", f"After growing by {pc(p)} there is $100\\% + {p}\\% = {100 + p}\\%$, so the factor is ${dec(b)}$. ${a} \\cdot {dec(b)}^{t} = {r}$ mg."),
             ("$100\\%$-иар өсвөл хэд дахин болох вэ?", "How many times as large does something become when it grows by $100\\%$?"),
             [f"Eq({a}*(1+Rational({p},100))**{t}, {r})", f"Ne({his}, {r})"])


@G.kind("find-the-mistake", 2, [(80, 100, 120, 10), (40, 50, 75, 5), (100, 200, 150, 10)])
def _(base, p, q, st):
    b, seen = Q(q, p), Q(q - base, p - base)
    top = max(p, q) + st
    lab = lambda k: plane(x=(0.25, 3.75), y=(base, top), xStep=50, yStep=st, data=True, regions=[[(.7, base), (1.5, base), (1.5, p), (.7, p)], [(2.5, base), (3.3, base), (3.3, q), (2.5, q)]])
    say = f"${rat(seen)}$"
    return P(f"Илтгэгч байдлаар өөрчлөгддөг хэмжигдэхүүний дараалсан хоёр жилийн утгыг баганаар үзүүлжээ: зүүн нь эхний, баруун нь дараагийн жилийнх. Дорж баганын өндрийг жишээд, жилийн үржүүлэгч нь {say} гэжээ. Энэ буруу. Зөв үржүүлэгчийг аравтын бутархайгаар бичээрэй.",
             f"The bars show the values in two consecutive years of a quantity that changes exponentially: the left bar is the first year, the right bar the next one. Dorj compared the heights of the bars and said that the yearly factor is {say}. This is wrong. Write the correct factor as a decimal.",
             d(b), [(n(seen), "cut-axis", (f"Босоо тэнхлэг $0$-ээс биш, {W(base, 'abl')} эхэлсэн.", f"The vertical axis starts at ${base}$, not at $0$.")), (n(1 / b), "wrong-way", ("Харьцааг эсрэгээр авчээ.", "The ratio is the wrong way round.")), (n(abs(q - p)), "difference", ("Энэ нь ялгавар. Үржүүлэгч бол харьцаа.", "That is the difference. The factor is a ratio.")), (d(abs(b - 1)), "change-only", ("Энэ нь зөвхөн өөрчлөгдсөн хэсэг.", "That is only the part that changed."))],
             (f"Утгууд нь ${p}$ ба ${q}$. Үржүүлэгч ${q} : {p} = {dec(b)}$. Тэнхлэг {W(base, 'abl')} эхэлсэн тул баганын өндрийн харьцаа утгынхтай тэнцүү биш.", f"The values are ${p}$ and ${q}$. The factor is ${q} : {p} = {dec(b)}$. The axis starts at ${base}$, so the ratio of the heights is not the ratio of the values."),
             ("Босоо тэнхлэгийн хамгийн доод тоог хараарай.", "Look at the lowest number on the vertical axis."),
             [f"Eq({p}*{S(b)}, {q})", f"Ne({S(seen)}, {S(b)})"], fig=lab(0))


@G.kind("find-the-mistake", 3, [(2, 6), (3, 6), (4, 8)])
def _(H, T):
    e = T - Q(T, H)
    k = 2 ** int(e)
    return P(f"Бодисын хэмжээ ${H}$ цаг тутамд хагасална. Анар $t$ цагийн дараах хэмжээг $y = a \\cdot \\left(\\frac{{1}}{{2}}\\right)^t$ гэж буруу бичжээ. Түүний томьёогоор $t = {T}$ үед гарах утга зөв утгаас хэд дахин бага вэ?", f"The amount of a substance is halved every ${H}$ hours. For the amount after $t$ hours Anar wrote $y = a \\cdot \\left(\\frac{{1}}{{2}}\\right)^t$, which is wrong. How many times smaller than the correct value is the value from his formula at $t = {T}$?",
             n(k), [(n(2 ** T), "his-only", ("Энэ нь Анарын томьёогоор анхныхаасаа хэд дахин багассаныг үзүүлнэ.", "That is how many times smaller than at the start the amount is by his formula.")), (n(2 ** (T // H)), "right-only", ("Энэ нь зөв утга анхныхаасаа хэд дахин бага болохыг үзүүлнэ.", "That is how many times smaller than at the start the correct value is.")), (n(H), "periods", ("Илтгэгчүүд ийм дахин зөрнө, утгууд нь биш.", "The exponents differ by this factor, not the values.")), (n(e), "exponent", ("Энэ нь илтгэгчүүдийн ялгавар.", "That is the difference of the exponents."))],
             (f"Анарын томьёогоор хэмжээ ${T}$ удаа хагасалж, $2^{{{T}}}$ дахин багасна. Үнэндээ ${T} : {H} = {T // H}$ удаа л хагасалж, $2^{{{T // H}}}$ дахин багасна. Анарын утга зөв утгаас $2^{{{T}}} : 2^{{{T // H}}} = {k}$ дахин бага.", f"By his formula the amount is halved ${T}$ times and becomes $2^{{{T}}}$ times smaller. In fact it is halved only ${T} : {H} = {T // H}$ times and becomes $2^{{{T // H}}}$ times smaller. His value is $2^{{{T}}} : 2^{{{T // H}}} = {k}$ times smaller than the correct one."),
             (f"${T}$ цагт хэдэн удаа хагасалсан бэ? Анар хэд гэж тооцсон бэ?", f"How many halvings are there in ${T}$ hours? How many did Anar use?"),
             [f"Eq(Rational(1,2)**{T // H} / Rational(1,2)**{T}, {k})"])


@G.kind("find-the-mistake", 2, [(2, 5, Q(2), 3), (1, 3, Q(2), 5), (2, 4, Q(1, 2), 80)])
def _(p, q, b, a):
    k, u1, u2 = q - p, a * b ** p, a * b ** q
    pt_ = lambda x, y: f"({x},\\ {rat(y)})"
    t = lambda h: table(h, [["$1$", f"${q} - {p} = {k}$"], ["$2$", f"$b^{k} = {rat(u2)} : {rat(u1)} = {rat(b ** k)}$"], ["$3$", f"$b = {rat(b)}$"], ["$4$", f"$a = {rat(u1)}$"], ["$5$", eq(u1, b)]])
    return P(f"Алтан ${pt_(p, u1)}$, ${pt_(q, u2)}$ цэгийг дайрах $y = a \\cdot b^x$ функцийг ($b > 0$) ингэж олжээ.{t(['Мөр', 'Бодолт'])}Тэгшитгэл нь эхний цэгт ч тохирохгүй байна. Зөв тэгшитгэлийг бичээрэй.", f"Altan looked for the function $y = a \\cdot b^x$, $b > 0$, through ${pt_(p, u1)}$ and ${pt_(q, u2)}$ like this.{t(['Line', 'Working'])}His equation does not fit even the first point. Write the correct equation.",
             eq(a, b), [(eq(u1, b), "wrong-start", (f"${rat(u1)}$ нь $x = {p}$ үеийн утга, $x = 0$ үеийнх биш.", f"${rat(u1)}$ is the value at $x = {p}$, not at $x = 0$.")), (eq(a, b ** k), "total-factor", (f"Нэг алхмын оронд ${k}$ алхмын нийт үржүүлэгчийг авчээ.", f"This uses the total factor of ${k}$ steps.")), (eq(u1 * b ** p, b), "wrong-way", ("$x = 0$ руу буцахын тулд үржүүлэх биш, хуваана.", "To go back to $x = 0$, divide instead of multiplying."))],
             (f"$b = {rat(b)}$ зөв. $4$ дүгээр мөр буруу: ${rat(u1)}$ нь $x = {p}$ үеийн утга. $a = {rat(u1)} : {pw(b, p) if p > 1 else rat(b)} = {a}$, иймд {eq(a, b)}.", f"$b = {rat(b)}$ is right. Line $4$ is wrong: ${rat(u1)}$ is the value at $x = {p}$. $a = {rat(u1)} : {pw(b, p) if p > 1 else rat(b)} = {a}$, so {eq(a, b)}."),
             ("$a$ нь $x$-ийн ямар утганд харгалзах ёстой вэ?", "To which value of $x$ must $a$ belong?"),
             [f"Eq({a}*({S(b)})**{p}, {S(u1)})", f"Eq({a}*({S(b)})**{q}, {S(u2)})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Хэд хэдэн санаа нийлэх нь", "Several ideas together"),
         ("Зураг, тэгшитгэл, нөхцөлөөс зэргийг олж хараад, асуусан зүйлд хүртэл бодоорой.", "Find the power hidden in the figure, the equation or the condition, then go on to what is asked."),
         ("Илтгэгч функцийг геометр, шулуун, тэгшитгэлтэй хослуулан хэрэглэх.", "Use exponential functions together with geometry, lines and equations."),
         ("Нийтлэг үржигдэхүүн $b^n$-ийг хаалтын өмнө гаргахад бодлого хялбарчлагдана.", "Taking the common factor $b^n$ out of the bracket makes the problem simpler."))


@H.kind("figure", 3, [(2, 2, 96), (3, 1, 27), (2, 3, 84)])
def _(b, g, area):
    c = Q(g * (b ** g - 1), 2)
    r = next(i for i in range(1, 12) if c * b ** i == area)
    top = b ** (1 + g) * 1.0
    X, Y = lambda t: t * 1.25, lambda v: v / top * 3
    lo, hi = 1, 1 + g
    pts = {"A": (X(lo), Y(b ** lo)), "B": (X(hi), Y(b ** hi)), "C": (X(hi), Y(b ** lo)), "xs": (X(-.6), 0), "xe": (X(hi + .6), 0), "o0": (0, -.2), "ye": (0, 3.5), "nx": (X(hi + .6) + .2, 0), "ny": (0, 3.75)}
    ids = []
    for i in range(41):
        t = -.5 + (hi + .1 + .5) * i / 40
        pts[f"c{i}"] = (X(t), Y(b ** t))
        ids.append(f"c{i}")
    cc = rat(c)
    return P(f"$A$, $B$ цэгүүд $y = {b}^x$ функцийн график дээр байна. Тэдгээрийн $x$ координат нь $n$ ба $n + {g}$, $n$ нь натурал тоо. Тэгш өнцөгт гурвалжин $ABC$-ийн катетууд тэнхлэгүүдтэй параллель, талбай нь ${area}$. $n$-ийг олоорой. Зураг масштабгүй.",
             f"The points $A$ and $B$ lie on the graph of $y = {b}^x$. Their $x$-coordinates are $n$ and $n + {g}$, where $n$ is a natural number. The legs of the right triangle $ABC$ are parallel to the axes, and its area is ${area}$. Find $n$. Not to scale.",
             n(r), [(n(r + g), "other-point", ("Энэ нь $B$ цэгийн $x$ координат.", "That is the $x$-coordinate of $B$.")), (n(r - 1), "one-off", (f"Тэр үед талбай ${rat(c * Q(b) ** (r - 1))}$ болно.", f"The area would then be ${rat(c * Q(b) ** (r - 1))}$.")), (n(r + 1), "one-off", (f"Тэр үед талбай ${rat(c * b ** (r + 1))}$ болно.", f"The area would then be ${rat(c * b ** (r + 1))}$.")), (n(b ** r), "halfway", ("Энэ нь $A$ цэгийн $y$ координат.", "That is the $y$-coordinate of $A$."))],
             (f"$AC = {g}$, $BC = {b}^{{n + {g}}} - {b}^n = {b ** g - 1} \\cdot {b}^n$. Талбай $\\frac{{1}}{{2}} \\cdot {g} \\cdot {b ** g - 1} \\cdot {b}^n = {area}$, эндээс ${b}^n = {b ** r}$, $n = {r}$.", f"$AC = {g}$ and $BC = {b}^{{n + {g}}} - {b}^n = {b ** g - 1} \\cdot {b}^n$. The area is $\\frac{{1}}{{2}} \\cdot {g} \\cdot {b ** g - 1} \\cdot {b}^n = {area}$, so ${b}^n = {b ** r}$ and $n = {r}$."),
             (f"${b}^{{n + {g}}}$-ийг ${b}^n$-ээр илэрхийлээрэй.", f"Write ${b}^{{n + {g}}}$ in terms of ${b}^n$."),
             [f"Eq(Rational(1,2)*{g}*({b}**({r}+{g})-{b}**{r}), {area})"],
             fig=geo_fig(pts, [seg("xs", "xe"), seg("o0", "ye"), polygon(*ids, *ids[-2:0:-1], color="accent"), seg("A", "C"), seg("B", "C"), seg("A", "B"), note("nx", "x"), note("ny", "y")], show=("A", "B", "C"), height=190))


@H.kind("reverse", 3, [(2, 56), (3, 78), (2, 96)])
def _(b, T):
    s = [(m, k) for m in range(0, 14) for k in range(m + 1, 14) if b ** k - b ** m == T]
    assert len(s) == 1
    m, k = s[0]
    pr = lambda x, y: f"$({x},\\ {y})$"
    odd = T // b ** m
    return P(f"$f(x) = {b}^x$. $m < k$ байх бүхэл тоонуудын хувьд $f(k) - f(m) = {T}$. $(m,\\ k)$ хосыг олоорой.", f"Let $f(x) = {b}^x$. For two integers $m < k$ we have $f(k) - f(m) = {T}$. Find the pair $(m,\\ k)$.",
             pr(m, k), [(pr(k, m), "swapped", ("Хосын дараалал солигджээ: эхлээд бага тоо $m$.", "The order in the pair is swapped: the smaller number $m$ comes first.")), (pr(b ** m, b ** k), "values", ("Эдгээр нь функцийн утгууд. $m$, $k$ нь илтгэгчүүд.", "These are the values of the function. $m$ and $k$ are the exponents.")), (pr(m, k - m), "halfway", (f"${b}^m$-ийг хаалтын өмнө гаргахад хаалтан дотор илтгэгч $k - m$ үлдсэн. $k$-г олоорой.", f"With ${b}^m$ outside the bracket, the exponent inside is $k - m$. Find $k$.")), (pr(m + 1, k + 1), "one-off", (f"Тэр үед ялгавар ${b * T}$ болно.", f"The difference would then be ${b * T}$."))],
             (f"${b}^k - {b}^m = {b}^m \\cdot ({b}^{{k - m}} - 1)$. Хаалтан доторх тоо {W(b, 'dat')} хуваагдахгүй. ${T} = {b ** m} \\cdot {odd}$ тул ${b}^m = {b ** m}$, ${b}^{{k - m}} = {odd + 1}$. Иймд $m = {m}$, $k = {k}$.", f"${b}^k - {b}^m = {b}^m \\cdot ({b}^{{k - m}} - 1)$, and the number in the bracket is not divisible by ${b}$. Since ${T} = {b ** m} \\cdot {odd}$, ${b}^m = {b ** m}$ and ${b}^{{k - m}} = {odd + 1}$. So $m = {m}$, $k = {k}$."),
             (f"${b}^m$-ийг хаалтын өмнө гаргаарай.", f"Take ${b}^m$ out of the bracket."),
             [f"Eq({b}**{k}-{b}**{m}, {T})", f"Ne(Mod({odd}, {b}), 0)"])


@H.kind("figure", 3, [(2, 64), (3, 81), (2, 32)])
def _(b, a):
    e = next(i for i in range(1, 9) if b ** i == a)
    r = Q(e, 2)
    f, g = flt(1, b), flt(a, Q(1, b))
    y = (0, a + a // 8)
    return P(f"Зурагт $y = {b}^x$ (улбар шар) ба $y = {ex(a, Q(1, b))}$ (цэнхэр) функцүүдийн графикийг өгчээ. Хоёр график $x = m$ босоо шулууны хувьд тэгш хэмтэй. $m$-ийг олоорой.", f"The figure shows the graphs of $y = {b}^x$ (orange) and $y = {ex(a, Q(1, b))}$ (blue). The two graphs are mirror images of each other in the vertical line $x = m$. Find $m$.",
             n(r), [(n(e), "other-crossing", ("Энэ $x$ дээр цэнхэр график $1$ утгатай болно. Улбар шар нь $x = 0$ дээр $1$ байна. Тэгш хэмийн шулуун голд нь.", "At this $x$ the blue graph has the value $1$, and the orange one has it at $x = 0$. The mirror line is halfway.")), (n(0), "y-axis", (f"$x = 0$ үед утгууд нь $1$ ба ${a}$, тэнцүү биш.", f"At $x = 0$ the values are $1$ and ${a}$, not equal.")), (n(Q(a, 2)), "half-of-value", (f"${a}$ бол $y$ координат. $x$ координатуудыг ашиглаарай.", f"${a}$ is a $y$-coordinate. Work with $x$-coordinates."))],
             (f"$x = 0$ үед ${b}^x = 1$. Цэнхэр график $1$ утгыг ${b}^x = {a}$, өөрөөр хэлбэл $x = {e}$ үед авна. Тэгш хэмийн шулуун $0$ ба ${e}$-ийн голд: $m = {rat(r)}$.".replace(f"${e}$-ийн", W(e, "gen")), f"At $x = 0$, ${b}^x = 1$. The blue graph has the value $1$ when ${b}^x = {a}$, that is at $x = {e}$. The mirror line is halfway between $0$ and ${e}$: $m = {rat(r)}$."),
             ("Хоёр график дээр ижил өндөртэй хос цэг олоорой.", "Find a pair of points at the same height, one on each graph."),
             [f"Eq({b}**({S(r)}+{k}), {a}*Rational(1,{b})**({S(r)}-{k}))" for k in (0, 1, 2)], fig=gf([f, g], -1, e + 1, 1, y, pi=False, nox=True, noy=True, ys=a // 4 if a != 81 else 27, blue=(1,), h=5, height=190))


@H.kind("figure", 2, [(2, 4, 360), (3, 4, 360), (2, 4, 180)])
def _(b, k, T):
    s = sum(b ** i for i in range(k))
    x = Q(T, s)
    big_ = x * b ** (k - 1)
    assert x.q == 1
    pts, o = {"O": (0, 0)}, [arc("O", 2, 0, T) if T < 360 else circle("O", 2)]
    t = 0
    for i in range(k + 1):
        pts[f"r{i}"] = (2 * math.cos(math.radians(t)), 2 * math.sin(math.radians(t)))
        o.append(seg("O", f"r{i}"))
        t += float(x * b ** i)
    full = T == 360
    return P(f"{'Дугуйг' if full else 'Хагас дугуйг'} ${k}$ сектор болгон хуваажээ. Хамгийн багаас нь эхлэн сектор бүрийн төв өнцөг өмнөхөөсөө ${b}$ дахин их. Хамгийн том секторын төв өнцгийг олоорой.", f"{'A circle' if full else 'A half circle'} is cut into ${k}$ sectors. Starting from the smallest, the angle at the centre of each sector is ${b}$ times the one before. Find the angle at the centre of the largest sector.",
             f"${big_}^\\circ$", [(f"${x}^\\circ$", "smallest", ("Энэ нь хамгийн бага сектор.", "That is the smallest sector.")), (f"${x * b ** (k - 2)}^\\circ$", "one-off", ("Энэ нь хоёр дахь том сектор.", "That is the second largest sector.")), (f"${Q(T, k)}^\\circ$", "equal", ("Энэ нь бүх сектор тэнцүү үед гарах өнцөг.", "That is the angle if all the sectors were equal."))],
             (f"Хамгийн бага өнцөг $x$ бол $x \\cdot ({' + '.join(str(b ** i) for i in range(k))}) = {T}^\\circ$, $x = {x}^\\circ$. Хамгийн том нь ${x}^\\circ \\cdot {b}^{k - 1} = {big_}^\\circ$.", f"If the smallest angle is $x$, then $x \\cdot ({' + '.join(str(b ** i) for i in range(k))}) = {T}^\\circ$ and $x = {x}^\\circ$. The largest is ${x}^\\circ \\cdot {b}^{k - 1} = {big_}^\\circ$."),
             ("Бүх өнцгийг хамгийн бага өнцгөөр илэрхийлээрэй.", "Write all the angles in terms of the smallest one."),
             [f"Eq({'+'.join(str(x * b ** i) for i in range(k))}, {T})"], fig=geo_fig(pts, o, height=150 if full else 120))


@H.kind("figure", 3, [(64, Q(1, 2), 3, (0, 70), 10), (81, Q(2, 3), 4, (0, 90), 10), (125, Q(4, 5), 3, (0, 140), 20)])
def _(a, b, z, y, st):
    r = a * b ** z
    assert r.q == 1
    X = (0, 6)
    return P(f"Савнаас ус алдаж байна. $x$ цагийн дараах усыг (литр) шулуун (цэнхэр) ба $y = {ex(a, b)}$ муруй (улбар шар) гэсэн хоёр загвараар зурагт үзүүлэв. Шулуун загвар сав хоосорно гэж таамагласан мөчид илтгэгч загвараар саванд хэдэн литр ус байх вэ?", f"Water is leaking from a tank. The figure shows two models for the water (in litres) after $x$ hours: a line (blue) and the curve $y = {ex(a, b)}$ (orange). At the moment when the line predicts an empty tank, how many litres are left by the exponential model?",
             u(r, "л", "L"), [(u(0, "л", "L"), "line-value", ("Энэ нь шулуун загварын утга. Илтгэгч функц хэзээ ч $0$ болохгүй.", "That is the value of the line. An exponential function is never $0$.")), (u(a * b ** (z - 1), "л", "L") if Q(10000 * a * b ** (z - 1)).q == 1 else (f"${rat(a * b ** (z - 1))}$ л", f"${rat(a * b ** (z - 1))}$ L"), "one-off", (f"Энэ нь $x = {z - 1}$ үеийн утга.", f"That is the value at $x = {z - 1}$.")), (u(z, "л", "L"), "time", ("Энэ нь хугацаа, цагаар.", "That is the time in hours.")), ((f"${rat(a * b ** (z + 1))}$ л", f"${rat(a * b ** (z + 1))}$ L"), "one-off", (f"Энэ нь $x = {z + 1}$ үеийн утга.", f"That is the value at $x = {z + 1}$."))],
             (f"Шулуун $x$ тэнхлэгийг $x = {z}$ дээр огтолно. Тэр үед ${ex(a, b, z)} = {r}$ литр.", f"The line crosses the $x$-axis at $x = {z}$. Then ${ex(a, b, z)} = {r}$ litres."),
             ("Хоосон савтай тохирох цэгийг шулуун дээрээс олоорой.", "Find the point of the line that stands for an empty tank."),
             [f"Eq({a}*({S(b)})**{z}, {r})"], fig=gf([flt(a, b), lambda x: a - a * x / z], *X, 1, y, pi=False, ys=st, blue=(1,), h=6, height=220))


@H.kind("figure", 3, [(Q(2), (1, 10), (3, 90), 10), (Q(3), (1, 15), (2, 75), 15), (Q(1, 2), (1, 6), (3, 3), 1)])
def _(b, p, q, st):
    lo, hi = p[1] / b ** p[0], q[1] / b ** q[0]
    good = [a for a in range(1, 200) if a * b ** p[0] > p[1] and a * b ** q[0] < q[1]]
    r, m, M = len(good), good[0], good[-1]
    assert lo.q == 1 and m == lo + 1 and M == math.ceil(hi) - 1 and good == list(range(m, M + 1))
    top = max(p[1], q[1]) + 2 * st
    bx = lambda x: f"{b ** x}a" if b > 1 else f"\\frac{{a}}{{{(1 / b) ** x}}}"
    return P(f"$a$ нь натурал тоо. $y = a \\cdot {pw(b, 'x')}$ функцийн график зурагт үзүүлсэн $P$ цэгийн дээгүүр, $Q$ цэгийн доогуур өнгөрнө. Аль ч цэгийг дайрахгүй. $a$ хэдэн янзын утга авч болох вэ?",
             f"The number $a$ is natural. The graph of $y = a \\cdot {pw(b, 'x')}$ passes above the point $P$ and below the point $Q$ shown in the figure, and goes through neither of them. How many values can $a$ have?",
             n(r), [(n(r + 1), "edge-counted", (f"$a = {lo}$ утгыг бас тоолжээ. Тэр үед график $P$ цэгийг дайрна.", f"The value $a = {lo}$ was counted too. With it the graph goes through $P$.")), (n(r - 1), "one-missing", (f"${M} - {m}$ гэж хасжээ. Хоёр захын утга хоёулаа тохирох тул нэгийг нэмнэ.", f"This is ${M} - {m}$. Both end values work, so one more is needed.")), (n(M), "greatest", ("Энэ нь $a$-гийн хамгийн их утга. $P$ цэгийн нөхцөл бага утгуудыг хасна.", "That is the greatest value of $a$. The condition for $P$ rules out the small values."))],
             (f"$P({p[0]},\\ {p[1]})$: ${bx(p[0])} > {p[1]}$ тул $a > {lo}$. $Q({q[0]},\\ {q[1]})$: ${bx(q[0])} < {q[1]}$ тул $a < {rat(hi)}$. Натурал утгууд нь ${m}$-ээс ${M}$ хүртэл, нийт ${r}$.".replace(f"${m}$-ээс", W(m, "abl")), f"$P({p[0]},\\ {p[1]})$ gives ${bx(p[0])} > {p[1]}$, so $a > {lo}$. $Q({q[0]},\\ {q[1]})$ gives ${bx(q[0])} < {q[1]}$, so $a < {rat(hi)}$. The natural values run from ${m}$ to ${M}$, ${r}$ in all."),
             (f"$x = {p[0]}$ ба $x = {q[0]}$ үед графикийн өндөр ямар байх ёстой вэ?", f"What must the height of the graph be at $x = {p[0]}$ and at $x = {q[0]}$?"),
             [f"{m}*({S(b)})**{p[0]} > {p[1]}", f"{M}*({S(b)})**{q[0]} < {q[1]}", f"{m - 1}*({S(b)})**{p[0]} <= {p[1]}", f"{M + 1}*({S(b)})**{q[0]} >= {q[1]}", f"Eq({M}-{m}+1, {r})"],
             fig=gf([], 0, 4, 1, (0, top), pi=False, ys=st, pts={"P": p, "Q": q}, h=5.6, height=210))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Эхлээд жижиг тоон дээр туршаад, зүй тогтлыг нь хараарай.", "Try small numbers first and look for the pattern."),
         ("Илтгэгч өөрчлөлтийн санааг шинэ нөхцөлд өөрөө олж хэрэглэх.", "Find on your own how exponential change helps in a new situation."),
         ("Юу алхам бүрд тогтмол тоогоор үржигдэж байгааг олоорой.", "Look for what is multiplied by a constant number at every step."))


@Z.kind("figure", 4, [(2, 10), (2, 20), (3, 45)])
def _(b, c):
    v = {x: Q(b ** x + c, x) for x in range(1, 12)}
    r = min(v.values())
    at = [x for x in v if v[x] == r]
    assert r.q == 1 and len(at) == 1
    x0 = at[0]
    top = b ** (x0 + (1 if b == 2 else 0))
    st = {10: 5, 20: 5, 45: 15}[c]
    y = (-c - st, math.ceil(top / st) * st)
    dots = [(x, b ** x) for x in range(1, 7) if b ** x <= y[1]]
    return P(f"$x$-ийн бүх натурал утганд ${b}^x \\ge kx - {c}$ байх хамгийн их $k$ тоог олоорой. Зурагт $y = {b}^x$ функцийн натурал $x$-д харгалзах цэгүүд ба бүх $y = kx - {c}$ шулууны нийтлэг цэг $C$-г тэмдэглэжээ.",
             f"Find the greatest number $k$ for which ${b}^x \\ge kx - {c}$ for every natural number $x$. The figure shows the points of $y = {b}^x$ for natural $x$ and the point $C$ that all the lines $y = kx - {c}$ share.",
             n(r), [(n(v[1]), "first-only", ("Зөвхөн $x = 1$ үед шалгажээ. Том $x$-д нөхцөл зөрчигдөнө.", "Only $x = 1$ was checked. The condition fails for larger $x$.")), (n(r + 1), "too-steep", (f"$x = {x0}$ үед ${b}^{x0} = {b ** x0}$, харин $kx - {c}$ нь ${(r + 1) * x0 - c}$ болж, нөхцөл зөрчигдөнө.", f"At $x = {x0}$, ${b}^{x0} = {b ** x0}$ but $kx - {c}$ is ${(r + 1) * x0 - c}$, so the condition fails.")), (n(r - 1), "too-flat", ("Энэ $k$ тохирно, гэхдээ илүү их нь бас тохирно.", "This $k$ works, but a larger one works too."))],
             (f"Нөхцөл: $k \\le \\frac{{{b}^x + {c}}}{{x}}$ бүх натурал $x$-д. " + ", ".join(f"$x = {x}$: ${rat(v[x])}$" for x in range(1, x0 + 2)) + f". Цаашид өснө. Хамгийн бага нь ${r}$, иймд $k = {r}$.", f"The condition is $k \\le \\frac{{{b}^x + {c}}}{{x}}$ for every natural $x$. " + ", ".join(f"$x = {x}$: ${rat(v[x])}$" for x in range(1, x0 + 2)) + f". After that it grows. The least value is ${r}$, so $k = {r}$."),
             ("$C$-г цэг бүртэй холбосон шулууны налалтыг жишээрэй.", "Compare the slopes of the lines that join $C$ to each of the points."),
             [f"{b}**{x} >= {r}*{x}-{c}" for x in range(1, 12)] + [f"Eq({b}**{x0}, {r}*{x0}-{c})"],
             fig=dotted(gf([], -1, 6, 1, y, pi=False, ys=st, pts={"C": (0, -c), **{f"d{x}": p for x, p in enumerate(dots)}}, h=6.5, height=230)))


@Z.kind("figure", 4, [(3, 3, 2), (5, 1, 1), (-4, 20, 3)])
def _(m, c, k):
    f = lambda x: m * x + c + k * 2 ** x
    v = [f(x) for x in range(4)]
    d1 = [b - a for a, b in zip(v, v[1:])]
    d2 = [b - a for a, b in zip(d1, d1[1:])]
    t = table(["$x$", *[f"${i}$" for i in range(4)]], [["$y$", *[f"${x}$" for x in v]]])
    r = f(5)
    sq = v[3] + 2 * (d1[2] + (d1[2] - d1[1])) + (d1[2] - d1[1])
    s4 = f(4)
    return P(f"Хүснэгтэд шугаман функц ба $k \\cdot 2^x$ функцийн нийлбэр $y$-ийг өгчээ.{t}$x = 5$ үеийн $y$-ийг олоорой.", f"The table shows $y$, the sum of a linear function and of a function $k \\cdot 2^x$.{t}Find $y$ at $x = 5$.",
             n(r), [(n(v[3] + 2 * d1[2]), "adds-steps", ("Сүүлийн нэмэгдлийг тогтмол гэж үзжээ. Энэ нь зөвхөн шугаман функцэд үнэн.", "The last increase was kept constant. That is true only for a linear function.")), (n(s4), "one-off", ("Энэ нь $x = 4$ үеийн утга.", "That is the value at $x = 4$.")), (n(r - m), "one-off", ("Шугаман хэсгийг нэг алхмаар дутуу авчээ.", "The linear part is one step short.")), (n(k * 32), "part-only", ("Энэ нь зөвхөн илтгэгч хэсгийн утга.", "That is only the exponential part."))],
             (f"Нэмэгдлүүд ${ls(d1)}$, тэдгээрийн нэмэгдлүүд ${ls(d2)}$. Сүүлийн хоёр тоонд шугаман хэсэг хураагдаж, $k \\cdot 2^x$-ээс $k,\\ 2k$ гарна. Иймд $k = {k}$. Үлдсэн нь {'$y = ' + (f'{m}x + {c}' if m != 1 else f'x + {c}') + '$'} шугаман хэсэг. $x = 5$ үед ${m * 5 + c} + {k * 32} = {r}$.", f"The increases are ${ls(d1)}$ and their increases are ${ls(d2)}$. The linear part cancels in the last two numbers, and $k \\cdot 2^x$ gives $k,\\ 2k$ there. So $k = {k}$. What is left is the linear part {'$y = ' + (f'{m}x + {c}' if m != 1 else f'x + {c}') + '$'}. At $x = 5$ the sum is ${m * 5 + c} + {k * 32} = {r}$."),
             ("Дараалсан утгуудын нэмэгдлийг, дараа нь тэдгээр нэмэгдлийн нэмэгдлийг бичээрэй.", "Write the increases between neighbours, then the increases of those increases."),
             [f"Eq({m}*{i}+{c}+{k}*2**{i}, {v[i]})" for i in range(4)] + [f"Eq({m}*5+{c}+{k}*2**5, {r})"])


@Z.kind("reverse", 4, [(2, 72), (2, 144), (3, 216)])
def _(e, T):
    s = [(T // b ** e, b) for b in range(2, T + 1) if T % b ** e == 0]
    r = len(s)
    dv = [i for i in range(1, T + 1) if T % i == 0]
    return P(f"$f(x) = a \\cdot b^x$ функцийн $a$, $b$ нь натурал тоо, $b > 1$, мөн $f({e}) = {T}$. Ийм хэдэн функц байх вэ?", f"In the function $f(x) = a \\cdot b^x$ the numbers $a$ and $b$ are natural, $b > 1$ and $f({e}) = {T}$. How many such functions are there?",
             n(r), [(n(r + 1), "one-counted", ("$b = 1$ тохиолдлыг бас тоолжээ. Нөхцөлд $b > 1$.", "The case $b = 1$ was counted too, but $b > 1$ is given.")), (n(r - 1), "one-missing", (f"Нэг тохиолдол дутуу. $a = {min(x[0] for x in s)}$ үеийг шалгасан уу?", f"One case is missing. Did you check $a = {min(x[0] for x in s)}$?")), (n(len(dv)), "all-divisors", (f"Энэ нь {W(T, 'gen')} бүх хуваагчийн тоо. ${T}$ нь $b^{e}$-д хуваагдах ёстой.".replace(f"$b^{e}$-д", f"$b^{e}$ тоонд"), f"That is the number of all divisors of ${T}$. It is $b^{e}$ that must divide ${T}$."))],
             (f"$a \\cdot b^{e} = {T}$ тул $b^{e}$ нь {W(T, 'gen')} хуваагч. $b > 1$ үед: " + ", ".join(f"${a} \\cdot {b}^{e}$" for a, b in s) + f". Нийт ${r}$.", f"$a \\cdot b^{e} = {T}$, so $b^{e}$ divides ${T}$. For $b > 1$: " + ", ".join(f"${a} \\cdot {b}^{e}$" for a, b in s) + f". In all ${r}$."),
             (f"$b = 2, 3, 4, \\ldots$ гэж $b^{e}$ хуваагч болох эсэхийг шалгаарай.", f"Go through $b = 2, 3, 4, \\ldots$ and see whether $b^{e}$ is a divisor."),
             [f"Eq({a}*{b}**{e}, {T})" for a, b in s] + [f"Eq(Sum(Piecewise((1, Eq(Mod({T}, x**{e}), 0)), (0, True)), (x, 2, {int(T ** (1 / e) + 1e-6)})).doit(), {r})"])


@Z.kind("modelling", 4, [((3, 3), (2, 2), 6, Q(3, 2)), ((5, 4), (2, 2), 4, Q(3)), ((2, 3), (3, 6), 6, Q(2))])
def _(A_, B_, L, lim):
    a, b = A_[0] ** (L // A_[1]), B_[0] ** (L // B_[1])
    q = Q(a, b)
    r = next(i for i in range(1, 40) if q ** i > lim)
    lin = next(i for i in range(1, 60) if 1 + i * (q - 1) > lim)
    v = [q ** i for i in range(1, r + 1)]
    ap = lambda x: ("= " if Q(100 * x).q == 1 else "\\approx ") + f"{math.floor(100 * x + Q(1, 2)) / 100:.2f}"
    return P(f"$A$, $B$ хоёр саванд эс өсгөж байна. Анх хоёуланд нь ижил тооны эс байв. $A$ савны эсийн тоо ${A_[1]}$ хоног тутамд ${A_[0]}$ дахин, $B$ савных ${B_[1]}$ хоног тутамд ${B_[0]}$ дахин болно. Эсийг ${L}$ хоног тутамд тоолно, анх удаа ${L}$ хоногийн дараа тоолно. Хэд дэх удаагаа тоолоход $A$ савны эс $B$ савныхаас ${rat(lim)}$ дахинаас илүү их болсон байх вэ? Хамгийн эхний ийм удааг бичээрэй.",
             f"Cells are grown in two dishes, $A$ and $B$, which start with the same number of cells. The number in dish $A$ becomes ${A_[0]}$ times as large every ${A_[1]}$ days and the number in dish $B$ ${B_[0]}$ times as large every ${B_[1]}$ days. The cells are counted every ${L}$ days, for the first time after ${L}$ days. At which count does $A$ for the first time have more than ${rat(lim)}$ times as many cells as $B$?",
             n(r), [(n(r - 1), "too-early", (f"Тэр үед $A$-д ${rat(q ** (r - 1))} {ap(q ** (r - 1))}$ дахин олон эс байна.", f"By then $A$ has only ${rat(q ** (r - 1))} {ap(q ** (r - 1))}$ times as many cells.")), (n(lin) if lin != r else n(r + 1), "adds-steps" if lin != r else "too-late", ("Харьцаа тоолох бүрд ижил тоогоор нэмэгдэнэ гэж үзжээ. Харьцаа ижил тоогоор үржигдэнэ.", "This adds the same number to the ratio at every count. The ratio is multiplied.") if lin != r else ("Өмнөх удаа тоолоход нөхцөл аль хэдийн биелсэн.", "The condition already holds one count earlier.")), (n(r * L), "days", ("Энэ нь хоногийн тоо. Хэд дэх удаагаа тоолсныг асуусан.", "That is the number of days. The question asks for the number of the count.")), (n(r + 2), "too-late", ("Нөхцөл үүнээс эрт биелнэ.", "The condition holds earlier than that."))],
             (f"${L}$ хоногт $A$ ${a}$ дахин, $B$ ${b}$ дахин өснө. Харьцаа тоолох бүрд ${rat(q)}$ дахин болно: ".replace(f"$A$ ${a}$", f"$A$ нь ${a}$").replace(f"$B$ ${b}$", f"$B$ нь ${b}$") + ", ".join(f"${i + 1}$: ${rat(x)} {ap(x)}$" for i, x in enumerate(v)) + f". Анх ${r}$ дэх удаагаа ${rat(lim)}$-ийг давна.".replace(f"${rat(lim)}$-ийг", f"${rat(lim)}$ дахиныг"), f"In ${L}$ days $A$ becomes ${a}$ times and $B$ ${b}$ times as large. The ratio is multiplied by ${rat(q)}$ at every count: " + ", ".join(f"${i + 1}$: ${rat(x)} {ap(x)}$" for i, x in enumerate(v)) + f". It passes ${rat(lim)}$ first at count ${r}$."),
             (f"${L}$ хоногт сав бүрийн эсийн тоо хэд дахин өсөхийг олоод, харьцааг нь аваарай.", f"Find by what the number in each dish is multiplied in ${L}$ days, then take the ratio."),
             [f"({S(q)})**{r} > {S(lim)}", f"({S(q)})**{r - 1} <= {S(lim)}", f"Eq({A_[0]}**{L // A_[1]}, {a})", f"Eq({B_[0]}**{L // B_[1]}, {b})"])


def pieces_by_folding(k):
    """Fold the strip [0, 2^k * 2] in half k times, cut the packet across the middle: count the pieces of the strip."""
    N = 2 ** k
    # layer i covers [i, i + 1]; each layer is cut once in its middle
    cuts = [i + .5 for i in range(N)]
    return len(cuts) + 1


@Z.kind("figure", 3, [(4,), (5,), (6,)])
def _(k):
    r = 2 ** k + 1
    assert pieces_by_folding(k) == r
    pts, o = {}, []
    for i in range(4):
        pts |= {f"a{i}": (0, i * .7), f"b{i}": (6, i * .7)}
        o.append(seg(f"a{i}", f"b{i}"))
    t = math.radians
    for c, (x, y, R_, s) in enumerate([(0, 1.05, 1.05, 90), (0, 1.05, .35, 90), (6, 1.75, .35, -90)]):
        pts[f"o{c}"] = (x, y)
        o.append(arc(f"o{c}", R_, s, s + 180))
    pts |= {"x0": (3, -.5), "x1": (3, 2.6)}
    o.append(seg("x0", "x1", dashed=True, color="blue"))
    return P(f"Олсыг хагаслан нугалж, нугалсныг нь дахин хагаслан нугалсаар нийт ${k}$ удаа нугалав. Дараа нь бүх давхаргыг нугалаасгүй газраар нэг удаа хөндлөн таслав. Зурагт $2$ удаа нугалсан олсыг, таслах газрыг тасархай шулуунаар үзүүлжээ. Олс хэдэн хэсэг болсон бэ?",
             f"A rope is folded in half, the folded rope is folded in half again, and so on, ${k}$ times in all. Then all the layers are cut straight across once, away from the folds. The figure shows a rope folded $2$ times, with a dashed line where it would be cut. Into how many pieces does the rope fall?",
             n(r), [(n(2 ** k), "layers", ("Энэ нь давхаргын тоо, мөн олсны таслагдсан газрын тоо.", "That is the number of layers and also of the places where the rope is cut.")), (n(2 ** (k + 1)), "both-halves", ("Давхарга бүрийг хоёр тусдаа хэсэг болсон гэж үзжээ. Нугалаасаар хэсгүүд холбогдсон хэвээр.", "This counts two separate pieces for every layer. The folds still join them.")), (n(2 * k + 1), "adds-steps", ("Нугалах бүрд давхарга хоёроор нэмэгдэнэ гэж үзжээ. Давхарга хоёр дахин болдог.", "This adds two layers at every fold. In fact the number of layers doubles."))],
             (f"${k}$ удаа нугалахад $2^{k} = {2 ** k}$ давхар болно, олс ${2 ** k}$ газраар таслагдана. ${2 ** k}$ таслалт олсыг ${2 ** k} + 1 = {r}$ хэсэг болгоно.", f"Folding ${k}$ times gives $2^{k} = {2 ** k}$ layers, so the rope is cut in ${2 ** k}$ places. ${2 ** k}$ cuts make ${2 ** k} + 1 = {r}$ pieces."),
             ("$1$ ба $2$ удаа нугалсан тохиолдлыг зураад тоолоорой.", "Draw the cases of $1$ and $2$ folds and count."),
             [f"Eq(2**{k}+1, {r})"], fig=geo_fig(pts, o, height=130))


PARTS = [A, B, C, D, E, F_, G, H, Z]
