# -*- coding: utf-8 -*-
"""Integrated Math 1 · Describing data.

Skill: describe data by centre, spread and shape, compare groups, read a
two-way table with the right denominator, and use a line of fit together with
its residuals, knowing what an association does and does not show.
What goes wrong: a mean taken without looking at how many values stand behind
it, a range or an IQR changed by a shift, fences measured without the 1.5, a
percent of the wrong group, a residual with its sign turned, a line trusted far
outside its data, a cause read from an association.
Can do it: find the numbers behind a summary, a graph or a table, use an
equation, an inequality, a sequence or a drawing to do so, and say which
conclusion the data allows.
"""
import itertools
import math
import random

import sympy as sp

from bank_kit import WHY, P, Part, Q, S, W, big, boxplots, dec, geo_fig, lin, note, plane, polygon, rat, seg, table
from chart_kit import dotplot
from graph_kit import GREY

UNIT, PREFIX = "data-and-statistics", "im1-ds"
TITLE = ("Өгөгдлийг дүрслэх", "Describing Data")
BLURB = ("Төв ба тархалт, тархалтын хэлбэр ба харьцуулалт, хоёр чиглэлт хүснэгт, хамаарлын график, тохирлын шулуун ба зөрөө, хамаарлаас шалтгааныг ялгах.",
         "Centre and spread, shape and comparison, two-way tables, scatter plots, lines of fit and residuals, and telling an association from a cause.")
MASTERY = {
    "skill": ("Өгөгдлийг төв, тархалт, хэлбэрээр нь дүрсэлж, хүснэгтийн хувийг зөв бүлэгт нь бодож, тохирлын шулуунаар таамаглаж, зөрөөгөөр нь шалгана.",
              "Describe data by centre, spread and shape, take a percent of the right group in a table, predict with a line of fit and test it by its residuals."),
    "mistakes": [
        ("Дунджийн цаана хэдэн утга байгааг тооцохгүй орхих.", "Not asking how many values stand behind a mean."),
        ("Бүх утгад ижил тоо нэмэхэд КХД өөрчлөгдөнө гэж бодох.", "Thinking that adding one number to every value changes the IQR."),
        ("Онцгой утгын хилийг $1.5$-гүйгээр бодох.", "Working out the outlier fences without the $1.5$."),
        ("Хувийг буруу бүлгийн тоонд хувааж олох.", "Dividing by the size of the wrong group to find a percent."),
        ("Зөрөөний тэмдгийг эсрэгээр бичих.", "Writing a residual with the wrong sign."),
        ("Хамаарлаас шууд шалтгаан гаргах.", "Reading a cause straight from an association."),
    ],
    "canDo": ("Хураангуй тоо, график, хүснэгтийн цаана байгаа утгыг тэгшитгэл, тэнцэтгэл биш, дараалал, зургаар олж, өгөгдөл ямар дүгнэлт зөвшөөрөхийг хэлнэ.",
              "Find the values behind a summary, a graph or a table with an equation, an inequality, a sequence or a drawing, and say what the data allows one to conclude."),
}
WHY.update({
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "example": ("Цөөн тоотой өгөгдөл зохиож шалгаарай.", "Make up a small set of data and test it."),
})
QR = ("$Q_1$, $Q_3$ нь доод, дээд хагасын медиан.", "$Q_1$ and $Q_3$ are the medians of the lower and upper halves.")


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def q(v):
    """An exact number from a decimal or a fraction."""
    return Q(str(v)) if isinstance(v, float) else Q(v)


def d(v):
    return f"${dec(q(v))}$"


def pc(v):
    return f"${dec(q(v))}\\%$"


def u(v, mn, en):
    return (f"${dec(q(v))}$ {mn}", f"${dec(q(v))}$ {en}")


def pair(a, b):
    return f"$({dec(q(a))},\\ {dec(q(b))})$"


def lst(v):
    return ", ".join(f"${x}$" for x in v)


def Y(m, b, y="y"):
    return f"${y} = {lin(m, b)}$"


def between(a, t, b, s="\\le"):
    return f"${rat(a)} \\le {t} {s} {rat(b)}$"


def mean(v):
    return Q(sum(q(x) for x in v), 1) / len(v)


def med(v):
    v = sorted(q(x) for x in v)
    k = len(v)
    return v[k // 2] if k % 2 else (v[k // 2 - 1] + v[k // 2]) / 2


def quart(v):
    v = sorted(q(x) for x in v)
    k = len(v) // 2
    return med(v[:k]), med(v[-k:])


def two(f):
    return f(0), f(1)


def br(v):
    v = q(v)
    return f"({dec(v)})" if v < 0 else dec(v)


def plus(v):
    v = q(v)
    return f"{'-' if v < 0 else '+'} {dec(abs(v))}"


def summ(v):
    """Numbers added, brackets only round a negative one that is not first."""
    return " + ".join(dec(q(x)) if i == 0 else br(x) for i, x in enumerate(v))


def grid(w, h, shapes, notes, height=165, lines=()):
    """Squared paper w by h: shapes = [(corners, filled)], notes = [(x, y, text)], lines = [((x, y), (x, y))]. Texts may be (mn, en)."""
    def draw(k):
        pts, objs = {}, []

        def line(i, a, b, **kw):
            pts[i + "s"], pts[i + "e"] = a, b
            objs.append(seg(i + "s", i + "e", **kw))
        for j, (c, fill) in enumerate(shapes):
            if fill:
                for t, p in enumerate(c):
                    pts[f"p{j}_{t}"] = p
                objs.append(polygon(*[f"p{j}_{t}" for t in range(len(c))], fill=True))
        for x in range(w + 1):
            line(f"v{x}", (x, 0), (x, h), color=GREY)
        for y in range(h + 1):
            line(f"h{y}", (0, y), (w, y), color=GREY)
        for j, (c, fill) in enumerate(shapes):
            for t, p in enumerate(c):
                pts[f"q{j}_{t}"] = p
            objs.append(polygon(*[f"q{j}_{t}" for t in range(len(c))]))
        for j, (a, b) in enumerate(lines):
            line(f"l{j}", a, b)
        for j, (x, y, t) in enumerate(notes):
            pts[f"n{j}"] = (x, y)
            objs.append(note(f"n{j}", t[k] if isinstance(t, tuple) else t))
        return geo_fig(pts, objs, height=height)
    return two(draw)


def rect(x, y, w, h):
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def axis(lo, hi, step, rows, xl, height=170, marks=()):
    """One number line. rows = [(name, values)]: a row of stacked dots each, the first row at the top; marks = [(letter, value)] above the line."""
    wide = 11.0
    X = lambda v: (v - lo) / (hi - lo) * wide

    def draw(k):
        pts, objs, dots = {"L": (-.25, 0), "R": (wide + .25, 0)}, [seg("L", "R")], []
        tall = [max((list(v).count(x) for x in v), default=0) for _, v in rows]
        gap, y0 = .42, .45
        base = []
        for t in reversed(tall):
            base.insert(0, y0)
            y0 += gap * t + .55
        top = y0 - .3 if rows else .3
        for i in range(int((hi - lo) / step) + 1):
            v = lo + i * step
            pts[f"a{i}"], pts[f"b{i}"], pts[f"t{i}"] = (X(v), -.12), (X(v), top), (X(v), -.55)
            objs += [seg(f"a{i}", f"b{i}", color=GREY), note(f"t{i}", v)]
        for r, (name, vals) in enumerate(rows):
            seen = {}
            for i, v in enumerate(vals):
                seen[v] = seen.get(v, 0) + 1
                pts[f"d{r}_{i}"] = (X(v), base[r] + gap * (seen[v] - 1))
                dots.append(f"d{r}_{i}")
            if name:
                pts[f"r{r}"] = (-.75, base[r] + .1)
                objs.append(note(f"r{r}", name))
        for i, (name, v) in enumerate(marks):
            pts[f"m{i}"], pts[f"w{i}"] = (X(v), 0), (X(v), .62)
            dots.append(f"m{i}")
            objs.append(note(f"w{i}", name))
        if xl:
            pts["xl"] = (wide / 2, -1.15)
            objs.append(note("xl", xl[k]))
        f = geo_fig(pts, objs, show=dots, height=height)
        for p in f["geo"]["points"]:
            p["label"] = " " if p["id"] in dots else ""
        return f
    return two(draw)


def vis_text(p, i):
    """The visible values added up, as one piece of maths."""
    return f"${' + '.join(str(t[i]) for t in p)} = {sum(t[i] for t in p)}$"


ASN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Дундаж ба медиан", "Mean and median"),
         ("Дунджийг нийлбэрээр, медианыг эрэмбэлсэн жагсаалтын голын байраар олно.", "Find a mean from the total and a median from the middle place of the ordered list."),
         ("Дундаж ба медианыг дүрс, дараалал, графиктай холбож бодох.", "Work with the mean and the median through shapes, sequences and graphs."),
         ("Нийлбэр $=$ дундаж $\\cdot$ утгын тоо. Далайц нь хамгийн их, хамгийн бага хоёр утгын ялгавар.", "Total $=$ mean $\\cdot$ number of values. The range is the greatest value minus the least."))

POLY = {5: [(0, 0), (5, -.6), (6.4, 2.4), (3.4, 4.6), (-.8, 2.6)],
        6: [(0, 0), (3.6, -.8), (6.6, .8), (6.2, 3.2), (3, 4.8), (-.8, 2.8)],
        8: [(.8, 0), (3.6, -.7), (6, .1), (7.2, 2), (6.6, 3.9), (4, 5), (1.2, 4.4), (-.4, 2.2)]}


def convex(c):
    k = len(c)
    return all((c[(i + 1) % k][0] - c[i][0]) * (c[(i + 2) % k][1] - c[(i + 1) % k][1]) - (c[(i + 1) % k][1] - c[i][1]) * (c[(i + 2) % k][0] - c[(i + 1) % k][0]) > 0 for i in range(k))


@A.kind("figure", 1, [5, 6, 8])
def _(k):
    c = POLY[k]
    assert convex(c)
    an = []
    for i in range(k):
        p, a, b = c[i], c[i - 1], c[(i + 1) % k]
        an.append(math.degrees(abs(math.remainder(math.atan2(a[1] - p[1], a[0] - p[0]) - math.atan2(b[1] - p[1], b[0] - p[0]), 2 * math.pi))))
    m, s = Q(180 * (k - 2), k), 180 * (k - 2)
    assert abs(sum(an) / k - float(m)) < 1e-9 and max(an) - min(an) > 5
    pts = {f"p{i}": p for i, p in enumerate(c)}
    return P("Зурагт нэг олон өнцөгт байна. Түүний бүх дотоод өнцгийн дундаж хэдэн градус вэ?", "The figure shows a polygon. What is the mean of all its interior angles, in degrees?",
             d(m), [(d(s), "halfway", ("Энэ нь бүх өнцгийн нийлбэр. Өнцгийн тоонд хуваагаарай.", "That is the sum of all the angles. Divide it by the number of angles.")),
                    (d(Q(360, k)), "exterior", ("Энэ нь гадаад өнцгүүдийн дундаж.", "That is the mean of the exterior angles.")),
                    (d(Q(180 * (k - 1), k)), "one-triangle-too-many", (f"Нэг оройгоос диагональ татахад ${k-1}$ биш, ${k-2}$ гурвалжин гарна.", f"Diagonals from one vertex give ${k-2}$ triangles, not ${k-1}$."))],
             (f"Дүрс ${k}$ өнцөгтэй. Нэг оройгоос диагональ татвал ${k-2}$ гурвалжин гарах тул өнцгүүдийн нийлбэр ${k-2} \\cdot 180^\\circ = {s}^\\circ$. Дундаж нь ${s} : {k} = {dec(m)}$ градус.", f"The shape has ${k}$ angles. Diagonals from one vertex cut it into ${k-2}$ triangles, so the angles add up to ${k-2} \\cdot 180^\\circ = {s}^\\circ$. The mean is ${s} : {k} = {dec(m)}$ degrees."),
             ("Өнцөг бүрийг мэдэх шаардлагагүй. Нийлбэрийг нь гурвалжнуудад хувааж олоорой.", "You do not need each angle. Find their sum by cutting the shape into triangles."),
             [f"Eq(Rational(180*({k}-2), {k}), {S(m)})", f"Eq(180 - Rational(360, {k}), {S(m)})"],
             fig=geo_fig(pts, [polygon(*pts)], height=150))


@A.kind("multi-step", 2, [(7, 4), (10, 6), (Q(17, 2), 3)])
def _(m, r):
    m = Q(m)
    a, b = m + Q(r, 2), m - Q(r, 2)
    assert a.q == b.q == 1 and b > 0 and mean([a, b, a, b]) == m
    sm = lambda v: (f"${dec(v)}$ см²", f"${dec(v)}$ cm²")
    return P(f"Тэгш өнцөгтийн дөрвөн талын уртын дундаж ${dec(m)}$ см, далайц нь ${r}$ см. Талбайг олоорой.", f"The lengths of the four sides of a rectangle have mean ${dec(m)}$ cm and range ${r}$ cm. Find the area.",
             sm(a * b), [(sm(m * m), "square-assumed", ("Дөрвөн тал тэнцүү бол далайц $0$ байх байсан.", "If all four sides were equal, the range would be $0$.")),
                         (sm((m + r) * (m - r)), "range-from-the-mean", ("Далайц нь хоёр талын хоорондын ялгавар болохоос дунджаас тал хүртэлх зай биш.", "The range is the difference of the two sides, not the distance from the mean to a side.")),
                         (sm(4 * m), "perimeter", ("Энэ тоо нь дөрвөн талын нийлбэр буюу периметр.", "That number is the sum of the four sides, the perimeter."))],
             (f"Урт $a$, өргөн $b$ гэе. Дундаж нь $\\frac{{a + b}}{{2}} = {dec(m)}$ тул $a + b = {dec(2*m)}$. Далайц нь $a - b = {r}$. Эндээс $a = {a}$, $b = {b}$, талбай ${a} \\cdot {b} = {a*b}$ см².", f"Let the length be $a$ and the width $b$. The mean is $\\frac{{a + b}}{{2}} = {dec(m)}$, so $a + b = {dec(2*m)}$. The range is $a - b = {r}$. This gives $a = {a}$ and $b = {b}$, and the area is ${a} \\cdot {b} = {a*b}$ cm²."),
             ("Дөрвөн талын уртад хоёрхон өөр тоо бий. Дундаж, далайц тус бүр нэг тэгшитгэл өгнө.", "The four lengths are only two different numbers. The mean and the range give one equation each."),
             [f"Eq(Rational({2*a+2*b}, 4), {S(m)})", f"Eq({a} - {b}, {r})", f"Eq({a}*{b}, {a*b})"])


@A.kind("reverse", 2, [(65, 35, "min"), (58, 26, "max"), (44, 52, "min")])
def _(m, r, ask):
    a, c = Q(180 - m - r, 2), Q(180 - m + r, 2)
    assert a.q == c.q == 1 and 0 < a <= m <= c and a + m + c == 180
    lo = ask == "min"
    x, o = (a, c) if lo else (c, a)
    return P(f"Гурвалжны гурван өнцгийн медиан ${m}^\\circ$, далайц ${r}^\\circ$. Хамгийн {'бага' if lo else 'их'} өнцгийг олоорой.", f"The three angles of a triangle have median ${m}^\\circ$ and range ${r}^\\circ$. Find the {'smallest' if lo else 'greatest'} angle.",
             f"${x}^\\circ$", [(f"${o}^\\circ$", "other-end", (f"Энэ нь хамгийн {'их' if lo else 'бага'} өнцөг.", f"That is the {'greatest' if lo else 'smallest'} angle.")),
                               (f"${dec(Q(180-m, 2))}^\\circ$", "range-ignored", ("Үлдсэн хоёр өнцгийг тэнцүү гэж үзжээ. Тэгвэл далайц өөр гарна.", "The other two angles were taken as equal. Then the range would be different.")),
                               ("$60^\\circ$", "mean-of-angles", ("Энэ нь гурван өнцгийн дундаж.", "That is the mean of the three angles.")),
                               (f"${180-m}^\\circ$", "halfway", ("Энэ нь хоёр өнцгийн нийлбэр.", "That is the sum of two angles."))],
             (f"Медиан нь дунд талын өнцөг. Үлдсэн хоёр өнцөг $a$, $c$ бол $a + c = 180 - {m} = {180-m}$, $c - a = {r}$. Эндээс $c = {c}$, $a = {a}$. Гурван өнцөг ${a}^\\circ$, ${m}^\\circ$, ${c}^\\circ$.", f"The median is the middle angle. For the other two, $a$ and $c$, we have $a + c = 180 - {m} = {180-m}$ and $c - a = {r}$. So $c = {c}$ and $a = {a}$. The angles are ${a}^\\circ$, ${m}^\\circ$, ${c}^\\circ$."),
             ("Гурвалжны өнцгүүдийн нийлбэр мэдэгдэж байгаа. Медиан нь аль өнцөг вэ?", "The sum of the angles of a triangle is known. Which angle is the median?"),
             [f"Eq({a}+{m}+{c}, 180)", f"Eq({c}-{a}, {r})", f"({a} <= {m}) & ({m} <= {c})"])


@A.kind("figure", 2, [(3, [10, 13, 11, 13, 16, 15], 6), (3, [14, 15, 12, 13, 17, 14], 8), (4, [9, 12, 11, 10, 12, 14], 8)])
def _(k, M, day):
    m = {k + i: v for i, v in enumerate(M)}
    a, b = m[day - 1], m[day]
    x, first = k * (b - a), day - k
    # one real run of temperatures behind the points
    t = [m[k]] * k
    for j in range(k + 1, k + len(M)):
        t.append(t[j - k - 1] + k * (m[j] - m[j - 1]))
    assert all(mean(t[j - k:j]) == m[j] for j in m) and t[day - 1] - t[first - 1] == x
    up, r = x > 0, abs(x)
    dm, de = ("дулаан", "warmer") if up else ("сэрүүн", "colder")
    common = ", ".join(f"${j}$" for j in range(first + 1, day))
    f = two(lambda i: plane(x=(k - 1, k + len(M)), y=(min(M) - 2, max(M) + 2), points=list(m.items()), data=True, xStep=1, yStep=1, xLabel=("Өдөр", "Day")[i], yLabel=(f"{k} өдрийн дундаж, °C", f"{k}-day mean, °C")[i]))
    return P(f"Цэг бүр тухайн өдөр ба түүний өмнөх ${k-1}$ өдрийн, нийт ${k}$ өдрийн үдийн температурын дунджийг заана. ${day}$ дахь өдөр ${first}$ дахь өдрөөс хэдэн градусаар {dm} байсан бэ?", f"Each point is the mean noon temperature of ${k}$ days: that day and the ${k-1}$ days before it. By how many degrees was day ${day}$ {de} than day ${first}$?",
             n(r), [(n(abs(b - a)), "difference-of-means", (f"Энэ нь дунджийн өөрчлөлт. Дундаж бүрийн цаана ${k}$ өдөр байгаа.", f"That is the change in the mean. There are ${k}$ days behind each mean.")),
                    (n(abs(b - m[k + (first - k)])) if first >= k else n(abs(b - m[k])), "points-read-as-days", ("Графикийн цэг нэг өдрийн температур биш, хэд хэдэн өдрийн дундаж.", "A point of the graph is not the temperature of one day but a mean of several days.")),
                    (n(b), "one-point-only", ("Энэ нь нэг цэгийн өндөр. Хоёр дунджийг харьцуулна.", "That is the height of one point. Two means have to be compared.")),
                    (n(k * b), "sum-of-days", (f"Энэ нь ${k}$ өдрийн нийлбэр.", f"That is the sum over ${k}$ days."))],
             (f"${day-1}$ дахь цэгийн дундаж ${a}$, ${day}$ дахь цэгийнх ${b}$ тул нийлбэрүүд нь ${k} \\cdot {a} = {k*a}$ ба ${k} \\cdot {b} = {k*b}$. {common} дахь өдөр хоёуланд нь орсон. Иймд ялгавар нь зөвхөн ${day}$ ба ${first}$ дахь өдрийнх: ${k*b} - {k*a} = {x}$." + ("" if up else f" Өөрөөр хэлбэл ${r}$ градусаар сэрүүн."),
              f"The mean at point ${day-1}$ is ${a}$ and at point ${day}$ it is ${b}$, so the sums are ${k} \\cdot {a} = {k*a}$ and ${k} \\cdot {b} = {k*b}$. Days {common} are in both. The difference comes only from days ${day}$ and ${first}$: ${k*b} - {k*a} = {x}$." + ("" if up else f" That is ${r}$ degrees colder.")),
             (f"${day-1}$ ба ${day}$ дахь цэгийн цаана ямар өдрүүд байгааг бичээд, давхцсан өдрүүдийг хасаарай.", f"List the days behind points ${day-1}$ and ${day}$, then cancel the days they share."),
             [f"Eq({'+'.join(map(str, t[day-k:day]))}, {k*b})", f"Eq({'+'.join(map(str, t[day-1-k:day-1]))}, {k*a})", f"Eq(Abs({t[day-1]} - ({t[first-1]})), {r})"], fig=f)


@A.kind("multi-step", 2, [(2, 12, "x"), (3, 18, "x"), (2, 20, "/")])
def _(r, m, way):
    t = [Q(m) * Q(r) ** (i - 2) for i in range(5)]
    if way == "/":
        t = t[::-1]
    assert all(x.q == 1 for x in t) and med(t) == m
    M = mean(t)
    k = Q(r) if way == "x" else Q(1, r)
    return P(f"Геометр прогрессийн хуваарь ${rat(k)}$. Эхний $5$ гишүүний медиан ${m}$. Энэ $5$ гишүүний дунджийг олоорой.", f"A geometric sequence has common ratio ${rat(k)}$. The median of its first $5$ terms is ${m}$. Find the mean of these $5$ terms.",
             d(M), [(n(m), "mean-equals-median", ("Дундаж медиантай тэнцэнэ гэж үзжээ. Энэ гишүүд голынхоо хоёр талд тэгш хэмтэй байрлахгүй.", "The mean was taken to be equal to the median. These terms are not symmetric about the middle one.")),
                    (d((t[0] + t[4]) / 2), "ends-only", ("Зөвхөн хоёр захын гишүүний дунджийг авчээ.", "Only the two end terms were averaged.")),
                    (n(sum(t)), "halfway", ("Энэ нь нийлбэр. Гишүүний тоонд хуваагаарай.", "That is the sum. Divide by the number of terms."))],
             (f"Гишүүд {'өсөх' if way == 'x' else 'буурах'} дараалалтай тул медиан нь $3$ дахь гишүүн. Гишүүд: {lst(t)}. Нийлбэр ${sum(t)}$, дундаж ${sum(t)} : 5 = {dec(M)}$.", f"The terms are in {'increasing' if way == 'x' else 'decreasing'} order, so the median is term $3$. The terms are {lst(t)}. Their sum is ${sum(t)}$ and the mean is ${sum(t)} : 5 = {dec(M)}$."),
             ("Таван гишүүний аль нь эрэмбийн голд байх вэ? Тэндээс хоёр тийш яваарай.", "Which of the five terms stands in the middle of the order? Go both ways from it."),
             [f"Eq(({'+'.join(map(str, t))})/5, {S(M)})", f"Eq(Rational({t[3]}, {t[2]}), {S(k)})", f"Eq({sorted(t)[2]}, {m})"])


@A.kind("figure", 3, [("up", 10), ("down", 10), ("up", 8)])
def _(way, N):
    cnt = {v: v if way == "up" else N + 1 - v for v in range(1, N + 1)}
    data = [v for v, c in cnt.items() for _ in range(c)]
    T, m = len(data), med(data)
    assert m.q == 1
    show = {v: cnt[v] for v in range(1, 5)}
    run = list(itertools.accumulate(cnt.values()))
    before = run[m - 2] if m > 1 else 0
    pos = (f"${(T+1)//2}$ дахь утга", f"value number ${(T+1)//2}$") if T % 2 else (f"${T//2}$ ба ${T//2+1}$ дахь утгын дундаж", f"the mean of values ${T//2}$ and ${T//2+1}$")
    rule = ((f"Багана бүр өмнөхөөсөө нэг цэгээр өндөр бөгөөд хамгийн сүүлийн багана ${N}$ гэсэн тоон дээр байна.", f"Each column has one dot more than the column before it, and the last column is above ${N}$.") if way == "up" else
            ("Багана бүр өмнөхөөсөө нэг цэгээр намхан бөгөөд хамгийн сүүлийн баганад $1$ цэг байна.", "Each column has one dot less than the column before it, and the last column has $1$ dot."))
    mode = N if way == "up" else 1
    return P(f"Зурагт цэгэн диаграммын эхний $4$ баганыг үзүүлэв. {rule[0]} Бүх өгөгдлийн медианыг олоорой.", f"The figure shows the first $4$ columns of a dot plot. {rule[1]} Find the median of all the data.",
             n(m), [(d(Q(N + 1, 2)), "frequency-ignored", (f"Энэ нь $1$, $2$, …, ${N}$ тоонуудын гол. Утга бүр хэдэн удаа давтагдсаныг тооцоогүй байна.", f"That is the middle of $1$, $2$, …, ${N}$. How often each value occurs was left out.")),
                    (n(mode), "mode", ("Энэ нь хамгийн олон удаа гарсан утга.", "That is the value that occurs most often.")),
                    (n(T), "count-of-values", ("Энэ нь бүх цэгийн тоо.", "That is the number of all the dots."))],
             (f"Нийт ${' + '.join(str(cnt[v]) for v in (1, 2, 3))} + \\ldots + {cnt[N]} = {T}$ цэг бий. Медиан нь {pos[0]}. Эхний ${m-1}$ баганад ${before}$, эхний ${m}$ баганад ${run[m-1]}$ цэг байгаа тул медиан ${m}$.", f"There are ${' + '.join(str(cnt[v]) for v in (1, 2, 3))} + \\ldots + {cnt[N]} = {T}$ dots. The median is {pos[1]}. The first ${m-1}$ columns hold ${before}$ dots and the first ${m}$ columns hold ${run[m-1]}$, so the median is ${m}$."),
             ("Эхлээд бүх цэгийг тоолж, голын байрыг олоорой. Дараа нь баганын цэгүүдийг дараалан нэмээрэй.", "Count all the dots first and find the middle place. Then add up the columns one by one."),
             [f"Eq({'+'.join(str(c) for c in cnt.values())}, {T})", f"({before} < {Q(T, 2)}) & ({Q(T, 2) + (1 if T % 2 == 0 else Q(1, 2))} <= {run[m-1]})"],
             fig=dotplot(show, ("Утга", "Value"), ("Тоо", "Count"), x=(0, 5)))


@A.kind("figure", 3, [([2, 3, 4, 6, 7, 8, 9], 2), ([1, 3, 3, 5, 6, 8, 8, 9, 10], 2), ([2, 4, 5, 8, 10], 3)])
def _(kn, miss):
    N = len(kn) + miss
    lo, hi, m0 = med(kn + [-99] * miss), med(kn + [99] * miss), med(kn)
    for extra in itertools.product(range(-3, 15), repeat=miss):
        assert lo <= med(kn + list(extra)) <= hi
    assert lo < m0 < hi
    cnt = {v: kn.count(v) for v in sorted(set(kn))}
    mid = (f"${(N+1)//2}$ дахь утга", f"value number ${(N+1)//2}$") if N % 2 else (f"${N//2}$ ба ${N//2+1}$ дахь утгын дундаж", f"the mean of values ${N//2}$ and ${N//2+1}$")
    return P(f"${N}$ хүүхдийн оноогоор цэгэн диаграмм зуржээ. Дараа нь ${miss}$ цэг баларчихсан, үлдсэн нь зурагт байна. Баларсан оноо ямар ч тоо байж болно. ${N}$ онооны медиан $m$ ямар утга авч болох вэ? Давхар тэнцэтгэл биш бичээрэй.", f"A dot plot showed the scores of ${N}$ children. Then ${miss}$ dots were rubbed out, and the rest are in the figure. The lost scores can be any numbers. What values can the median $m$ of the ${N}$ scores take? Write a double inequality.",
             between(lo, "m", hi), [(between(min(kn), "m", max(kn)), "whole-range", ("Энэ нь үлдсэн онооны хоёр зах. Медиан ийм хол явж чадахгүй.", "Those are the ends of the scores that are left. The median cannot move that far.")),
                                    (between(m0, "m", hi), "one-side", ("Баларсан оноо бүгд их байх тохиолдлыг л авчээ. Бүгд бага ч байж болно.", "Only the case with large lost scores was taken. They can all be small too.")),
                                    (between(lo, "m", m0), "one-side", ("Баларсан оноо бүгд бага байх тохиолдлыг л авчээ. Бүгд их ч байж болно.", "Only the case with small lost scores was taken. They can all be large too."))],
             (f"Медиан нь {mid[0]}. Баларсан оноо бүгд хамгийн бага бол медиан ${rat(lo)}$, бүгд хамгийн их бол ${rat(hi)}$ болно. Бусад тохиолдолд медиан энэ хоёрын хооронд байна.", f"The median is {mid[1]}. If all the lost scores are the lowest, the median is ${rat(lo)}$; if they are all the highest, it is ${rat(hi)}$. In every other case it lies between these two."),
             ("Хоёр туйлын тохиолдлыг үзээрэй: баларсан оноо бүгд зүүн захад, эсвэл бүгд баруун захад байна.", "Look at two extreme cases: all the lost dots at the far left, or all at the far right."),
             [f"Eq({S(med(kn + [-99]*miss))}, {S(lo)})", f"Eq({S(med(kn + [99]*miss))}, {S(hi)})"],
             fig=dotplot(cnt, ("Оноо", "Score"), ("Хүүхэд", "Children"), x=(0, 11)))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тархалт ба онцгой утга", "Spread and outliers"),
         ("Далайц ба КХД (квартил хоорондын далайц) нь байрлалыг биш, өгөгдлийн өргөнийг хэмжинэ.", "The range and the IQR (interquartile range) measure how wide the data is, not where it stands."),
         ("Далайц, КХД, онцгой утгын хилийг зай, тэнцэтгэл биш гэж ойлгож ашиглах.", "Use the range, the IQR and the outlier fences as distances and inequalities."),
         ("КХД $= Q_3 - Q_1$. Онцгой утга нь $Q_1 - 1.5 \\cdot (Q_3 - Q_1)$-ээс бага эсвэл $Q_3 + 1.5 \\cdot (Q_3 - Q_1)$-ээс их.", "IQR $= Q_3 - Q_1$. An outlier is less than $Q_1 - 1.5 \\cdot (Q_3 - Q_1)$ or greater than $Q_3 + 1.5 \\cdot (Q_3 - Q_1)$."))

PARTS_BOX = {"range": (0, 4, "далайц", "range"), "iqr": (1, 3, "КХД", "IQR"), "right": (2, 3, "медианаас $Q_3$ хүртэлх зай", "distance from the median to $Q_3$")}


@B.kind("figure", 1, [((1, 4, 6, 9, 13), "range", 48, "iqr"), ((0, 3, 7, 9, 15), "iqr", 24, "range"), ((2, 5, 6, 13, 14), "right", 21, "iqr")])
def _(b, known, kv, ask):
    i, j, kmn, ken = PARTS_BOX[known]
    a, c, amn, aen = PARTS_BOX[ask]
    ks, sq = b[j] - b[i], b[c] - b[a]
    one = Q(kv, ks)
    assert one.q == 1
    r = one * sq
    part = one * (b[2] - b[a])
    box = [(b[1], 1), (b[3], 1), (b[3], 3), (b[1], 3), (b[1], 1)]
    f = plane(x=(0, 16), y=(0, 4), bare=True, regions=[box[:4]], paths=[box, [(b[2], 1), (b[2], 3)], [(b[0], 2), (b[1], 2)], [(b[3], 2), (b[4], 2)], [(b[0], 1.5), (b[0], 2.5)], [(b[4], 1.5), (b[4], 2.5)]])
    return P(f"Хайрцган диаграммыг тоо бичээгүй дөрвөлжин торон дээр зурав. Өгөгдлийн {kmn} ${kv}$. {'КХД-г' if ask == 'iqr' else 'Далайцыг'} олоорой.", f"A box plot is drawn on squared paper with no numbers. The {ken} of the data is ${kv}$. Find the {aen}.",
             n(r), [(n(sq), "squares-not-units", ("Энэ нь нүдний тоо. Нэг нүд хэдтэй тэнцэхийг олж үржүүлээрэй.", "That is the number of squares. Find what one square is worth and multiply.")),
                    (n(one), "halfway", ("Энэ нь нэг нүдний утга.", "That is what one square is worth.")),
                    (n(part), "part-of-the-length", ("Зөвхөн медиан хүртэлх хэсгийг авчээ.", "Only the part up to the median was taken.")),
                    (n(one * (b[4] - b[0] + b[1] - b[3] if ask == "range" else b[4] - b[0])), "other-measure", ("Энэ нь хоёр захын хоорондох зай буюу далайц.", "That is the distance between the two ends, the range.") if ask == "iqr" else ("Энэ нь хоёр сүүлийн уртын нийлбэр. Хайрцгийн уртыг бас нэмээрэй.", "That is the two whiskers together. Add the length of the box too."))],
             (f"Өгсөн зай ${ks}$ нүд эзэлж байгаа тул нэг нүд ${kv} : {ks} = {one}$. {'Хайрцгийн урт' if ask == 'iqr' else 'Хоёр захын хоорондох зай'} ${sq}$ нүд, өөрөөр хэлбэл ${sq} \\cdot {one} = {r}$.", f"The given distance takes ${ks}$ squares, so one square is ${kv} : {ks} = {one}$. {'The box' if ask == 'iqr' else 'The distance between the two ends'} is ${sq}$ squares long, that is ${sq} \\cdot {one} = {r}$."),
             ("Мэдэгдэж байгаа зай хэдэн нүд эзэлж байна вэ?", "How many squares does the known distance take?"),
             [f"Eq(Rational({kv}, {b[j]}-{b[i]})*({b[c]}-{b[a]}), {r})"], fig=f)


@B.kind("reverse", 2, [(12, 9), (10, 15), (20, 8)])
def _(a, b):
    hi, s, df = max(a, b), a + b, abs(a - b)
    seen = {max(a, t + b) - min(0, t) for t in range(-b, a + 1)}
    assert min(seen) == hi and max(seen) == s
    return P(f"$A$ бүлгийн онооны далайц ${a}$, $B$ бүлгийнх ${b}$. Хоёр бүлэгт хоёуланд нь гарсан ядаж нэг ижил оноо бий. Хоёр бүлгийг нэгтгэхэд онооны далайц $R$ ямар утга авч болох вэ? Давхар тэнцэтгэл биш бичээрэй.", f"The scores of group $A$ have range ${a}$ and those of group $B$ have range ${b}$. At least one score occurs in both groups. The two groups are put together. What values can the range $R$ of all the scores take? Write a double inequality.",
             between(hi, "R", s), [(between(df, "R", s), "narrower-than-a-part", (f"Нэгтгэсэн өгөгдөл өргөн бүлгээ бүхэлд нь агуулах тул далайц нь {W(hi, 'abl')} бага байж чадахгүй.", f"The joined data holds the whole of the wider group, so its range cannot be less than ${hi}$.")),
                                   (between(min(a, b), "R", hi), "between-the-two", ("Хоёр бүлэг бие биенээсээ цааш гарч болох тул далайц хоёулангийнх нь далайцаас их байж болно.", "One group can reach beyond the other, so the range can be greater than both.")),
                                   (between(0, "R", s), "narrower-than-a-part", ("Доод талыг нарийвчлаарай. Нэг бүлэг нөгөөгийнхөө дотор байх тохиолдлыг үзээрэй.", "Make the lower end sharper. Look at the case where one group lies inside the other."))],
             (f"Бүлэг бүрийг тоон шулуун дээрх хэрчим гэж үзье. Урт нь ${a}$ ба ${b}$, ерөнхий цэгтэй. Нэг нь нөгөөгийнхөө дотор байвал $R = {hi}$, зөвхөн үзүүрээрээ нийлвэл $R = {a} + {b} = {s}$. Иймд ${hi} \\le R \\le {s}$.", f"Think of each group as a segment on a number line. Their lengths are ${a}$ and ${b}$, and they have a common point. If one lies inside the other, $R = {hi}$. If they meet only at an end, $R = {a} + {b} = {s}$. So ${hi} \\le R \\le {s}$."),
             ("Хоёр хэрчим ерөнхий цэгтэй. Хамгийн их, хамгийн бага давхцах байрлалыг зураарай.", "Two segments have a point in common. Draw them overlapping as much and as little as possible."),
             [f"Eq({min(seen)}, {hi})", f"Eq({a}+{b}, {s})"])


@B.kind("figure", 2, [[(1, 3), (3, 6), (4, 2), (6, 5), (5, 8), (9, 4)], [(2, 1), (3, 4), (5, 5), (7, 9), (8, 3), (9, 4)], [(0, 9), (3, 6), (4, 4), (6, 5), (8, 2), (5, 1)]])
def _(p):
    ar = lambda v: ((max(x for x, _ in v) - min(x for x, _ in v)), (max(y for _, y in v) - min(y for _, y in v)))
    w0, h0 = ar(p)
    al = sorted((math.prod(ar([x for x in p if x != t])), t) for t in p)
    assert al[0][0] < al[1][0] < al[2][0] < w0 * h0
    best, t = al[0]
    w, h = ar([x for x in p if x != t])
    return P("График дээрх бүх цэгийг багтаасан, талууд нь тэнхлэгүүдтэй параллель хамгийн жижиг тэгш өнцөгт зурна. Дараа нь нэг цэгийг хасаж, үлдсэн цэгүүдийг багтаасан ийм тэгш өнцөгтийг дахин зурна. Шинэ талбай хамгийн багадаа хэд байж болох вэ?", "Draw the smallest rectangle, with sides parallel to the axes, that holds all the points of the graph. Then one point is left out and such a rectangle is drawn again for the other points. What is the least that the new area can be?",
             n(best), [(n(w0 * h0), "nothing-removed", ("Энэ нь бүх цэгтэй үеийн талбай.", "That is the area with all the points.")),
                       (n(al[1][0]), "wrong-point-removed", (f"Энэ нь $({al[1][1][0]},\\ {al[1][1][1]})$ цэгийг хассан талбай. Өөр цэг хасвал бүр бага гарна.", f"That is the area without $({al[1][1][0]},\\ {al[1][1][1]})$. Another point makes it smaller still.")),
                       (n(al[2][0]), "wrong-point-removed", (f"Энэ нь $({al[2][1][0]},\\ {al[2][1][1]})$ цэгийг хассан талбай. Захын бусад цэгийг бас шалгаарай.", f"That is the area without $({al[2][1][0]},\\ {al[2][1][1]})$. Test the other outer points too."))],
             (f"Тэгш өнцөгтийн талууд нь $x$ ба $y$-ийн далайц. Бүх цэгтэй үед ${w0} \\cdot {h0} = {w0*h0}$. Захын цэг бүрийг хасаж үзвэл $({t[0]},\\ {t[1]})$ цэгийг хасахад далайцууд ${w}$ ба ${h}$ болж, талбай хамгийн бага буюу ${w} \\cdot {h} = {best}$ болно.", f"The sides of the rectangle are the ranges of $x$ and of $y$. With all the points the area is ${w0} \\cdot {h0} = {w0*h0}$. Trying every outer point, leaving out $({t[0]},\\ {t[1]})$ gives ranges ${w}$ and ${h}$, and the least area ${w} \\cdot {h} = {best}$."),
             ("Тэгш өнцөгтийн өргөн нь $x$-ийн далайц, өндөр нь $y$-ийн далайц. Захын цэгүүдийг нэг нэгээр хасаж үзээрэй.", "The width of the rectangle is the range of $x$ and its height the range of $y$. Leave out the outer points one at a time."),
             [f"Eq({w}*{h}, {best})", f"Eq(Min({', '.join(str(v) for v, _ in al)}), {best})"],
             fig=plane(x=(0, 10), y=(0, 10), points=p, data=True, xStep=1, yStep=1, xLabel="x", yLabel="y"))


@B.kind("reverse", 2, [("max", 8), ("min", 50), ("top", 10, 5)])
def _(ask, v, *more):
    if ask == "max":
        r = 4 * v
        t = [-Q(3 * v, 2), 0, 0, 0, v, v, v, v + Q(3 * v, 2)]
        assert quart(t) == (0, v) and max(t) - min(t) == r
        return P(f"Өгөгдлийн КХД ${v}$. $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр онцгой утга байхгүй. Далайц хамгийн ихдээ хэд байж болох вэ?", f"The IQR of some data is ${v}$. By the $1.5 \\cdot (Q_3 - Q_1)$ rule there are no outliers. What is the greatest that the range can be?",
                 n(r), [(n(3 * v), "box-left-out", ("Хайрцгийн хоёр талын зайг нэмсэн ч хайрцгийн өөрийнх нь уртыг орхижээ.", "The stretches on both sides of the box were added, but the length of the box itself was left out.")),
                        (d(Q(5 * v, 2)), "one-side-only", ("Зөвхөн нэг талын хилийг авчээ.", "Only the fence on one side was taken.")),
                        (d(Q(3 * v, 2)), "halfway", ("Энэ нь хайрцгаас нэг хил хүртэлх зай.", "That is the distance from the box to one fence."))],
                 (f"Хил нь хайрцгаас хоёр тийш $1.5 \\cdot {v} = {dec(Q(3*v, 2))}$ зайд байна. Бүх утга хоёр хилийн хооронд байх тул далайц хамгийн ихдээ ${dec(Q(3*v, 2))} + {v} + {dec(Q(3*v, 2))} = {r}$.", f"The fences are $1.5 \\cdot {v} = {dec(Q(3*v, 2))}$ away from the box on both sides. All values lie between the fences, so the range is at most ${dec(Q(3*v, 2))} + {v} + {dec(Q(3*v, 2))} = {r}$."),
                 ("Хоёр хилийн хоорондох зай КХД-аас хэд дахин урт вэ?", "How many IQRs is it from one fence to the other?"),
                 [f"Eq({v} + 2*Rational(3,2)*{v}, {r})"])
    if ask == "min":
        r = Q(v, 4)
        return P(f"Өгөгдлийн далайц ${v}$. $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр онцгой утга байхгүй. КХД хамгийн багадаа хэд байж болох вэ?", f"The range of some data is ${v}$. By the $1.5 \\cdot (Q_3 - Q_1)$ rule there are no outliers. What is the least that the IQR can be?",
                 d(r), [(d(Q(2 * v, 5)), "one-side-only", ("Зөвхөн нэг талын хилийг тооцжээ.", "Only the fence on one side was used.")),
                        (d(Q(v, 2)), "half-the-range", ("Дунд хагаст утгын тал нь байна гэдэг нь КХД далайцын тал гэсэн үг биш.", "The middle half holds half of the values. That does not make the IQR half of the range.")),
                        (n(4 * v), "wrong-way", ("КХД далайцаас их байж чадахгүй.", "The IQR cannot be greater than the range."))],
                 (f"КХД-г $k$ гэе. Хоёр хилийн хоорондох зай $1.5k + k + 1.5k = 4k$. Онцгой утга байхгүй тул ${v} \\le 4k$, эндээс $k \\ge {dec(r)}$.", f"Let the IQR be $k$. The fences are $1.5k + k + 1.5k = 4k$ apart. There are no outliers, so ${v} \\le 4k$, which gives $k \\ge {dec(r)}$."),
                 ("КХД-г $k$ гээд хоёр хилийн хоорондох зайг $k$-аар илэрхийлээрэй.", "Call the IQR $k$ and write the distance between the fences in terms of $k$."),
                 [f"Eq(4*{S(r)}, {v})"])
    lo = more[0]
    r = lo + 4 * v
    return P(f"Өгөгдлийн КХД ${v}$, хамгийн бага утга ${lo}$. $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр онцгой утга байхгүй. Хамгийн их утга ихдээ хэд байж болох вэ?", f"Some data has IQR ${v}$ and least value ${lo}$. By the $1.5 \\cdot (Q_3 - Q_1)$ rule there are no outliers. What is the greatest that the largest value can be?",
             n(r), [(n(4 * v), "halfway", ("Энэ нь хамгийн их далайц. Хамгийн бага утгаас эхлүүлээрэй.", "That is the greatest range. Start from the least value.")),
                    (n(lo + 3 * v), "box-left-out", ("Хайрцгийн өөрийнх нь уртыг орхижээ.", "The length of the box itself was left out.")),
                    (n(lo + Q(5 * v, 2)), "one-side-only", ("Хамгийн бага утга $Q_1$-тэй тэнцүү гэж үзжээ. $Q_1$ үүнээс цааш байж болно.", "The least value was taken to be $Q_1$. But $Q_1$ can lie further on."))],
             (f"Хамгийн бага утга доод хил дээр байвал $Q_1 = {lo} + 1.5 \\cdot {v} = {lo + Q(3*v, 2)}$, $Q_3 = {lo + Q(5*v, 2)}$, дээд хил ${lo + Q(5*v, 2)} + {Q(3*v, 2)} = {r}$. $Q_1$ үүнээс их байвал ${lo}$ онцгой утга болно.", f"If the least value is on the lower fence, then $Q_1 = {lo} + 1.5 \\cdot {v} = {lo + Q(3*v, 2)}$, $Q_3 = {lo + Q(5*v, 2)}$ and the upper fence is ${lo + Q(5*v, 2)} + {Q(3*v, 2)} = {r}$. With a greater $Q_1$ the value ${lo}$ would be an outlier."),
             ("$Q_1$ хамгийн ихдээ хэд байж болох вэ? Хамгийн бага утга доод хилээс доош гарч болохгүй.", "How large can $Q_1$ be? The least value must not fall below the lower fence."),
             [f"Eq({lo} + Rational(3,2)*{v} + {v} + Rational(3,2)*{v}, {r})"])


@B.kind("direct", 2, [("f", 20, 28), ("f", 31, 37), ("b", 25, 30)])
def _(way, a, b):
    if way == "f":
        i, c, D = b - a, Q(a + b, 2), 2 * (b - a)
        lo, hi = a - Q(3 * i, 2), b + Q(3 * i, 2)
        assert lo == c - D and hi == c + D
        return P(f"$Q_1 = {a}$, $Q_3 = {b}$. $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр $x$ нь яг $|x - c| > d$ үед онцгой утга болно. $c$, $d$-г олж $(c,\\ d)$ хэлбэрээр бичээрэй.", f"$Q_1 = {a}$ and $Q_3 = {b}$. By the $1.5 \\cdot (Q_3 - Q_1)$ rule, $x$ is an outlier exactly when $|x - c| > d$. Find $c$ and $d$ and write them as $(c,\\ d)$.",
                 pair(c, D), [(pair(c, Q(3 * i, 2)), "from-the-box-edge", ("$d$-г хайрцгийн захаас хэмжжээ. Төвөөс нь хэмжинэ.", "$d$ was measured from the edge of the box. Measure it from the centre.")),
                              (pair(c, Q(i, 2)), "box-not-fence", ("Энэ нь хайрцгийн хоёр зах. Онцгой утга хилээс цааш байна.", "That describes the ends of the box. An outlier lies beyond a fence.")),
                              (pair(c, 2 * D), "whole-distance", ("$d$ нь хоёр хилийн хоорондох бүтэн зай биш, түүний тал.", "$d$ is not the whole distance between the fences but half of it."))],
                 (f"КХД ${b} - {a} = {i}$. Хилүүд ${a} - {dec(Q(3*i, 2))} = {dec(lo)}$ ба ${b} + {dec(Q(3*i, 2))} = {dec(hi)}$. Тэдний голын цэг $c = {dec(c)}$, хил хүртэлх зай $d = {dec(hi)} - {dec(c)} = {D}$.", f"The IQR is ${b} - {a} = {i}$. The fences are ${a} - {dec(Q(3*i, 2))} = {dec(lo)}$ and ${b} + {dec(Q(3*i, 2))} = {dec(hi)}$. Halfway between them is $c = {dec(c)}$, and the distance to a fence is $d = {dec(hi)} - {dec(c)} = {D}$."),
                 ("$|x - c| > d$ гэдэг нь $x$ тоо $c$-ээс $d$-ээс хол байна гэсэн үг. Хоёр хилийн голын цэг хаана вэ?", "$|x - c| > d$ says that $x$ is more than $d$ away from $c$. Where is the point halfway between the fences?"),
                 [f"Eq({S(c)} - {D}, {S(lo)})", f"Eq({S(c)} + {D}, {S(hi)})"])
    q1, c = a, b
    q3 = 2 * c - q1
    i, D = q3 - q1, 2 * (q3 - q1)
    assert q1 - Q(3 * i, 2) == c - D and q3 + Q(3 * i, 2) == c + D
    return P(f"$Q_1 = {q1}$. $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр $x$ нь яг $|x - {c}| > d$ үед онцгой утга болно. $Q_3$ ба $d$-г олж $(Q_3,\\ d)$ хэлбэрээр бичээрэй.", f"$Q_1 = {q1}$. By the $1.5 \\cdot (Q_3 - Q_1)$ rule, $x$ is an outlier exactly when $|x - {c}| > d$. Find $Q_3$ and $d$ and write them as $(Q_3,\\ d)$.",
             pair(q3, D), [(pair(q3, Q(3 * i, 2)), "from-the-box-edge", ("$Q_3$ зөв. Харин $d$-г хайрцгийн захаас хэмжжээ. Төвөөс нь хэмжинэ.", "$Q_3$ is right. But $d$ was measured from the edge of the box. Measure it from the centre.")),
                           (pair(q3, 2 * D), "whole-distance", ("$Q_3$ зөв. Харин $d$ нь хоёр хилийн хоорондох бүтэн зай биш, түүний тал.", "$Q_3$ is right. But $d$ is not the whole distance between the fences but half of it.")),
                           (pair(c, c - q1), "centre-as-quartile", (f"${c}$ нь хайрцгийн голын цэг болохоос $Q_3$ биш.", f"The ${c}$ is the middle of the box, not $Q_3$."))],
             (f"Хоёр хил ${c}$-аас ижил зайтай тул ${c}$ нь хайрцгийн голын цэг мөн: $Q_3 = {c} + ({c} - {q1}) = {q3}$. КХД ${q3} - {q1} = {i}$, дээд хил ${q3} + 1.5 \\cdot {i} = {c+D}$. Иймд $d = {c+D} - {c} = {D}$.".replace(f"${c}$-аас", W(c, "abl")), f"Both fences are the same distance from ${c}$, so ${c}$ is also the middle of the box: $Q_3 = {c} + ({c} - {q1}) = {q3}$. The IQR is ${q3} - {q1} = {i}$ and the upper fence is ${q3} + 1.5 \\cdot {i} = {c+D}$. So $d = {c+D} - {c} = {D}$."),
             ("Хоёр хилийн голын цэг хайрцгийн хаана байх вэ?", "Where in the box is the point halfway between the fences?"),
             [f"Eq({q1} - Rational(3,2)*({q3}-{q1}), {c-D})", f"Eq({q3} + Rational(3,2)*({q3}-{q1}), {c+D})"])


@B.kind("compare", 3, [(500, 2, {"A": [500, 493, 507, 498, 502], "B": [510, 510, 511, 510, 514], "C": [503, 505, 508, 510, 504], "D": [488, 490, 495, 491, 489]}, "B", "A"),
                       (200, 3, {"A": [200, 196, 205, 199, 200], "B": [203, 211, 207, 204, 206], "C": [193, 201, 196, 198, 195], "D": [188, 189, 190, 189, 194]}, "D", "A"),
                       (1000, 5, {"A": [1013, 1021, 1022, 1023, 1021], "B": [1000, 992, 1007, 998, 1003], "C": [985, 996, 990, 988, 983], "D": [1004, 1016, 1009, 1001, 1011]}, "A", "B")])
def _(true, tol, data, best, even):
    fit = {k: max(v) - min(v) for k, v in data.items()}
    assert fit[best] == 2 * tol and all(r > 2 * tol for k, r in fit.items() if k != best) and mean(data[even]) == true
    v = data[best]
    c, byme = true - Q(max(v) + min(v), 2), true - mean(v)
    assert all(abs(x + c - true) <= tol for x in v) and c != byme and max(abs(x + byme - true) for x in v) > tol
    ans = lambda k, t: f"$({k},\\ {dec(t)})$"
    T = [table([h, *(f"${i}$" for i in range(1, 6))], [[f"${k}$", *(f"${x}$" for x in w)] for k, w in data.items()]) for h in ("Жин", "Scale")]
    return P(f"Дөрвөн жингээр яг ${true}$ г ачааг $5$ удаа хэмжив. Хүснэгтэд заалтыг граммаар өгчээ.{T[0]}Нэг жингийн бүх заалтад ижил $c$ тоог нэмээд, заалт бүрийн алдааг ${tol}$ г-аас ихгүй болгож болно. Тэр жин ба $c$-г $(\\text{{жин}},\\ c)$ хэлбэрээр бичээрэй.", f"A load of exactly ${true}$ g was weighed $5$ times on each of four scales. The table gives the readings in grams.{T[1]}For one scale, the same number $c$ can be added to all its readings so that no reading is wrong by more than ${tol}$ g. Write this scale and $c$ as $(\\text{{scale}},\\ c)$.",
             ans(best, c), [(ans(even, 0), "mean-only", (f"Дундаж нь зөв ч заалтууд нь хэт тархмал. Далайц нь ${fit[even]}$ г тул тоо нэмээд засаж чадахгүй.", f"Its mean is right, but its readings are too spread out. The range is ${fit[even]}$ g, and adding a number cannot mend that.")),
                            (ans(best, -c), "wrong-sign", ("Жин зөв. Гэхдээ $c$-г нэмэхэд заалт бодит жинд ойртох ёстой.", "The scale is right. But adding $c$ must bring the readings closer to the true mass.")),
                            (ans(best, byme), "mean-correction", (f"Дунджаар нь засжээ. Тэгвэл нэг заалт ${tol}$ г-аас илүү зөрнө.", f"The mean was used for the correction. Then one reading is wrong by more than ${tol}$ g."))],
             (f"Тоо нэмэхэд далайц өөрчлөгдөхгүй. Алдаа ${tol}$ г-аас ихгүй байхын тулд далайц {W(2*tol, 'abl')} ихгүй байх ёстой. Ийм жин зөвхөн ${best}$: ${max(v)} - {min(v)} = {fit[best]}$. Заалтын хоёр захын гол ${dec(Q(max(v)+min(v), 2))}$ тул $c = {true} - {dec(Q(max(v)+min(v), 2))} = {dec(c)}$.", f"Adding a number does not change the range. For errors of at most ${tol}$ g the range must be at most ${2*tol}$. Only scale ${best}$ has that: ${max(v)} - {min(v)} = {fit[best]}$. The middle of its two end readings is ${dec(Q(max(v)+min(v), 2))}$, so $c = {true} - {dec(Q(max(v)+min(v), 2))} = {dec(c)}$."),
             ("Бүх заалтад нэг тоо нэмэхэд төв нь зөөгдөнө, тархалт нь яах вэ?", "Adding one number to all readings moves the centre. What happens to the spread?"),
             [f"Eq(Max({', '.join(f'Abs({x}+({c})-{true})' for x in v)}), {tol})"] + [f"{fit[k]} > {2*tol}" for k in data if k != best])


@B.kind("multi-step", 3, [((60, 40, 6), (5, 3, 2)), ((50, 30, 10), (4, 2, 3)), ((90, 70, 15), (6, 4, 2))])
def _(a, b):
    (ma, ia, s), (mb, ib, r) = a, b
    k = next(t for t in range(1, 30) if ib * r ** t > ia)
    grow = next(t for t in range(1, 30) if ib * r ** t > ia + s * t)
    step = ib * (r - 1)
    linr = next(t for t in range(1, 99) if ib + step * t > ia)
    assert len({k, grow, linr, k - 1}) == 4
    T = [table(h, [["$A$", f"${ma}$", f"${ia}$"], ["$B$", f"${mb}$", f"${ib}$"]]) for h in (["Бүлэг", "Медиан", "КХД"], ["Group", "Median", "IQR"])]
    pw = lambda t: f"{ib} \\cdot {r}^{{{t}}}" if t != "k" and t > 9 else f"{ib} \\cdot {r}^{t}"
    return P(f"Хүснэгтэд хоёр бүлэг тооны эхний хураангуйг өгчээ.{T[0]}Алхам бүрд $A$ бүлгийн тоо бүр дээр {W(s, 'acc')} нэмж, $B$ бүлгийн тоо бүрийг {W(r, 'ins')} үржүүлнэ. $B$-ийн КХД хэдэн алхмын дараа $A$-ийн КХД-аас анх удаа их болох вэ?", f"The table gives the starting summaries of two groups of numbers.{T[1]}In each step ${s}$ is added to every number of $A$, and every number of $B$ is multiplied by ${r}$. After how many steps is the IQR of $B$ first greater than the IQR of $A$?",
             n(k), [(n(grow), "shift-changes-spread", (f"$A$-ийн КХД ч өснө гэж үзжээ. Бүх тоонд {W(s, 'acc')} нэмэхэд $Q_3 - Q_1$ өөрчлөгдөхгүй.", f"The IQR of $A$ was taken to grow as well. Adding ${s}$ to every number leaves $Q_3 - Q_1$ the same.")),
                    (n(linr), "multiplying-as-adding", (f"$B$-ийн КХД алхам бүрд ижил тоогоор нэмэгдэхгүй, ${r}$ дахин өснө.", f"The IQR of $B$ does not grow by the same amount each time. It is multiplied by ${r}$.")),
                    (n(k - 1), "one-step-early", (f"${k-1}$ алхмын дараа ${pw(k-1)} = {ib*r**(k-1)}$, энэ нь {W(ia, 'abl')} бага.", f"After ${k-1}$ steps it is ${pw(k-1)} = {ib*r**(k-1)}$, which is less than ${ia}$."))],
             (f"Тоо нэмэхэд КХД өөрчлөгдөхгүй тул $A$-ийнх үргэлж ${ia}$. $B$-ийнх алхам бүрд ${r}$ дахин өсөж, ${pw('k')}$ болно. ${pw(k-1)} = {ib*r**(k-1)} < {ia}$, ${pw(k)} = {ib*r**k} > {ia}$. Иймд ${k}$ алхам.", f"Adding a number leaves the IQR alone, so that of $A$ is always ${ia}$. That of $B$ is multiplied by ${r}$ in each step and becomes ${pw('k')}$. ${pw(k-1)} = {ib*r**(k-1)} < {ia}$ and ${pw(k)} = {ib*r**k} > {ia}$. So ${k}$ steps are needed."),
             ("Нэмэх, үржүүлэх хоёр үйлдэл тус бүр $Q_3 - Q_1$ ялгаврыг яаж өөрчлөх вэ?", "What does adding, and what does multiplying, do to the difference $Q_3 - Q_1$?"),
             [f"{ib*r**(k-1)} <= {ia}", f"{ib}*{r}**{k} > {ia}"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Өгөгдөл ба алгебр", "Data meets algebra"),
         ("Өгөгдлийг томьёогоор хувиргах, эсвэл нэг утга нь хувьсагч байх үед хураангуй тоо яаж өөрчлөгдөхийг харна.", "See how a summary changes when a formula is applied to the data or one value is a variable."),
         ("Хувиргалт, хувьсагч, жин өгөгдлийн хураангуйд яаж нөлөөлөхийг тооцоолох.", "Work out how a rule, a variable or a weight acts on the summaries of data."),
         ("$y = ax + b$ дүрэм медианыг $a \\cdot \\text{медиан} + b$ болгоно. $a < 0$ бол эрэмбэ эсрэгээрээ болно. Шугаман биш дүрэмд дундаж ингэж шилжихгүй.", "The rule $y = ax + b$ turns the median into $a \\cdot \\text{median} + b$. If $a < 0$, the order is reversed. A rule that is not linear does not carry the mean along like this."))


@C.kind("figure", 2, [((2, 4, 6, 10, 14), -2, 30), ((4, 6, 10, 18, 24), -1, 32), ((4, 8, 12, 20, 28), Q(-1, 2), 18)])
def _(b, a, c):
    a = Q(a)
    f = [a * v + c for v in reversed(b)]
    assert all(v.q == 1 and v % 2 == 0 for v in f) and f == sorted(f)
    pos = -a
    c1, sh, inv = f[0] - pos * b[0], f[2] - b[2], 1 / a
    assert [pos * v + c1 for v in b] != f and [v + sh for v in b] != f
    opts = [(Y(pos, c1), "reversal-missed", ("Ийм дүрэмд урт сүүл баруун талдаа үлдэнэ. Доод диаграммын урт сүүл аль талд байна вэ?", "This rule would leave the long whisker on the right. On which side is it in the lower plot?")),
            (Y(1, sh), "shift-only", ("Медиан таарч байгаа ч бусад утга таарахгүй. Хоёр хайрцгийг бүхэлд нь тулгаарай.", "The medians agree, but the other numbers do not. Compare the whole of both plots."))]
    if inv != a:
        opts.append((Y(inv, f[2] - inv * b[2]), "slope-upside-down", ("Уртын харьцааг урвуугаар нь авчээ. Доод хайрцгийн уртыг дээд хайрцгийн уртад хуваана.", "The ratio of the lengths was turned over. Divide the length of the lower box by that of the upper one.")))
    opts.append((Y(a, f[4]), "end-as-intercept", (f"$x = {b[0]}$ үед ${rat(a*b[0]+f[4])}$ гарна. Энэ нь доод диаграммын хамгийн их утга биш.", f"For $x = {b[0]}$ this gives ${rat(a*b[0]+f[4])}$, which is not the greatest value of the lower plot.")))
    top = 32 if max(max(b), max(f)) > 28 else 28
    fr = f"-\\frac{{{f[3]-f[1]}}}{{{b[3]-b[1]}}}"
    ratio = f"$a = {fr}$" if fr == rat(a) else f"$a = {fr} = {rat(a)}$"
    w0, w1 = b[3] - b[1], f[3] - f[1]
    bx = (f"Хайрцгийн урт {W(w0, 'abl')} ${w1}$ болсон", f"The box went from length ${w0}$ to ${w1}$") if w0 != w1 else (f"Хайрцгийн урт хоёуланд нь ${w0}$", f"Both boxes have length ${w0}$")
    am = f"-{b[2]}" if a == -1 else f"{rat(a)} \\cdot {b[2]}"
    return P("Өгөгдлийн $x$ тоо бүрийг $y = ax + b$ дүрмээр шинэ тоогоор сольжээ. Дээд хайрцган диаграмм нь анхны, доод нь шинэ өгөгдлийнх. Дүрмийг $y = ax + b$ хэлбэрээр бичээрэй.", "Every number $x$ of some data was replaced by a new number with the rule $y = ax + b$. The upper box plot shows the old data and the lower one the new data. Write the rule in the form $y = ax + b$.",
             Y(a, c), opts,
             (f"Дээд диаграммын баруун хэсэг урт, доодынх зүүн хэсэг урт. Эрэмбэ эсрэгээрээ болсон тул $a < 0$. {bx[0]} тул {ratio}. Медиан ${b[2]}$ нь ${f[2]}$ болсон: ${f[2]} = {am} + b$, $b = {c}$.", f"In the upper plot the right side is long, in the lower plot the left side is. The order is reversed, so $a < 0$. {bx[1]}, so {ratio}. The median ${b[2]}$ became ${f[2]}$: ${f[2]} = {am} + b$, so $b = {c}$."),
             ("Урт сүүл аль талдаа байгааг хоёр зурагт харьцуулаарай. Энэ нь $a$-ийн тэмдгийг хэлнэ.", "Compare on which side the long whisker is in the two plots. That tells you the sign of $a$."),
             [f"Eq({S(a)}*{x} + {c}, {y})" for x, y in zip(b, reversed(f))],
             fig=boxplots([(("Анхны", "Old"), *b), (("Шинэ", "New"), *f)], (0, top), 2, ("Утга", "Value")))


@C.kind("figure", 2, [((1,), 3, 7, (9,), 10), ((1, 2), 4, 9, (11, 12), 12), ((), 2, 8, (), 10)])
def _(lo, p, r, hi, X):
    k = len(lo) + len(hi) + 3
    assert len(lo) == len(hi) and k % 2
    for x in range(-2, X + 5):
        assert med([*lo, p, r, *hi, x]) == min(max(x, p), r)
    given = [f"${v}$" for v in lo] + ["$p$", "$q$"] + [f"${v}$" for v in hi] + ["$x$"]
    opts = [(f"$({p},\\ {X})$", "end-of-the-picture", ("График баруун талдаа хэвтээ болсон өндрийг хараарай.", "Look at the height at which the graph becomes level on the right.")),
            (f"$(0,\\ {r})$", "end-of-the-picture", ("График зүүн талдаа ямар өндөрт хэвтээ байна вэ?", "At what height is the graph level on the left?")),
            (f"$({dec(Q(p+r, 2))},\\ {r})$", "middle-of-the-slope", ("Энэ нь налуу хэсгийн гол. График хугарч байгаа цэгүүдийг хараарай.", "That is the middle of the sloping part. Look at the points where the graph bends."))]
    return P(f"Өгөгдөл: {', '.join(given)}. Энд $p < q$. График нь $x$ өөрчлөгдөхөд энэ ${k}$ тооны медиан $m$ хэрхэн өөрчлөгдөхийг үзүүлнэ. $p$, $q$-г олж $(p,\\ q)$ хэлбэрээр бичээрэй.", f"The data is {', '.join(given)}, with $p < q$. The graph shows how the median $m$ of these ${k}$ numbers changes with $x$. Find $p$ and $q$ and write them as $(p,\\ q)$.",
             f"$({p},\\ {r})$", opts,
             (f"$x$ маш бага бол эрэмбийн голд $p$ байх тул $m = p$. График зүүн талд ${p}$ өндөрт хэвтээ, иймд $p = {p}$. $x$ маш их бол голд $q$ байна, график баруун талд ${r}$ өндөрт хэвтээ тул $q = {r}$. Хооронд нь $x$ өөрөө медиан болно.", f"When $x$ is very small, $p$ is in the middle, so $m = p$. The graph is level at height ${p}$ on the left, so $p = {p}$. When $x$ is very large, $q$ is in the middle, and the graph is level at ${r}$ on the right, so $q = {r}$. In between, $x$ itself is the median."),
             ("$x$ бүх тооноос бага байвал голд аль тоо байх вэ?", "If $x$ is less than all the other numbers, which number is in the middle?"),
             [f"Eq({S(med([*lo, p, r, *hi, -9]))}, {p})", f"Eq({S(med([*lo, p, r, *hi, 99]))}, {r})", f"Eq({S(med([*lo, p, r, *hi, p+1]))}, {p+1})"],
             fig=plane(x=(0, X), y=(0, X), paths=[[(0, p), (p, p), (r, r), (X, r)]], yLabel="m"))


@C.kind("multi-step", 2, [(12, 3, "range"), (10, 4, "range"), (8, 5, "iqr")])
def _(k, D_, ask):
    v = [5 + D_ * i for i in range(k)]
    q1, q3 = quart(v)
    R, I = v[-1] - v[0], q3 - q1
    st = I / D_
    assert R == (k - 1) * D_ and st == Q(k, 2) and st.q == 1
    h = k // 2
    assert (h % 2 == 0 and q1 == Q(v[h // 2 - 1] + v[h // 2], 2) and q3 == Q(v[h + h // 2 - 1] + v[h + h // 2], 2)) or (h % 2 == 1 and q1 == v[h // 2] and q3 == v[h + h // 2])
    at = lambda t: (f"${t + h // 2}$ ба ${t + h // 2 + 1}$ дүгээр гишүүний яг голд", f"halfway between terms ${t + h // 2}$ and ${t + h // 2 + 1}$") if h % 2 == 0 else (f"${t + h // 2 + 1}$ дүгээр гишүүн дээр", f"at term ${t + h // 2 + 1}$")
    p1, p3 = at(0), at(h)
    al = ask == "range"
    r = R if al else I
    given = ("$Q_3 - Q_1$ ялгавар", "The difference $Q_3 - Q_1$", I, "далайцыг", "the range") if al else ("Далайц", "The range", R, "$Q_3 - Q_1$ ялгаврыг", "the difference $Q_3 - Q_1$")
    opts = [(n(D_), "halfway", ("Энэ нь прогрессийн ялгавар.", "That is the common difference of the sequence."))]
    if al:
        opts += [(n(k * D_), "terms-not-steps", (f"Эхний ба сүүлийн гишүүний хооронд ${k}$ биш, ${k-1}$ алхам бий.", f"From the first term to the last there are ${k-1}$ steps, not ${k}$.")),
                 (n((k - 2) * D_), "terms-not-steps", (f"Эхний ба сүүлийн гишүүний хооронд ${k-2}$ биш, ${k-1}$ алхам бий.", f"From the first term to the last there are ${k-1}$ steps, not ${k-2}$."))]
    else:
        opts += [(d(Q(R, 2)), "half-of-the-range", (f"Далайцын яг талыг авчээ. Далайц ${k-1}$ алхам, хоёр квартилын хооронд ${st}$ алхам бий.", f"Half of the range was taken. The range is ${k-1}$ steps, and there are ${st}$ steps between the quartiles.")),
                 (n((st - 1) * D_), "steps-miscounted", (f"Хоёр квартилын хооронд ${st-1}$ биш, ${st}$ алхам бий.", f"Between the quartiles there are ${st}$ steps, not ${st-1}$."))]
    work = (f"${st}d = {I}$, $d = {D_}$. Далайц нь ${k-1}$ алхам: ${k-1} \\cdot {D_} = {R}$.", f"${st}d = {I}$, so $d = {D_}$. The range is ${k-1}$ steps: ${k-1} \\cdot {D_} = {R}$.") if al else (f"Далайц нь ${k-1}$ алхам: ${k-1}d = {R}$, $d = {D_}$. Иймд $Q_3 - Q_1 = {st} \\cdot {D_} = {I}$.", f"The range is ${k-1}$ steps: ${k-1}d = {R}$, so $d = {D_}$. Hence $Q_3 - Q_1 = {st} \\cdot {D_} = {I}$.")
    return P(f"Өсөх арифметик прогрессийн эхний ${k}$ гишүүнийг өгөгдөл гэж үзье. {QR[0]} {given[0]} ${given[2]}$ бол {given[3]} олоорой.", f"Take the first ${k}$ terms of an increasing arithmetic sequence as data. {QR[1]} {given[1]} is ${given[2]}$. Find {given[4]}.",
             n(r), opts,
             (f"Прогрессийн ялгаврыг $d$ гэе. $Q_1$ нь {p1[0]}, $Q_3$ нь {p3[0]} байна. Тэдний хооронд ${st}$ алхам бий. {work[0]}", f"Let $d$ be the common difference. $Q_1$ is {p1[1]} and $Q_3$ is {p3[1]}. There are ${st}$ steps between them. {work[1]}"),
             ("Квартил бүр ямар гишүүн дээр, эсвэл ямар хоёр гишүүний голд байх вэ? Тэдний хооронд хэдэн алхам бий вэ?", "At or between which terms do the quartiles lie? How many steps are there from one to the other?"),
             [f"Eq({st}*{D_}, {I})", f"Eq({k-1}*{D_}, {R})", f"Eq({S(q3)} - {S(q1)}, {I})"])


@C.kind("multi-step", 2, [((1, 3, 5), 2), ((1, 2, 3), 3), ((1, 1, 4, 6), 2)])
def _(*a):
    xs, r = a
    ys = [r ** x for x in xs]
    mx, my = mean(xs), mean(ys)
    v = r ** int(mx)
    assert mx.q == my.q == 1
    return P(f"$x$ нь {lst(xs)} утга авна. Утга бүрд $y = {r}^x$-ийг олно. $y$-ийн утгуудын дундаж нь $x$-ийн дундаж дээрх $y$-ийн утгаас хэдээр их вэ?", f"$x$ takes the values {lst(xs)}, and $y = {r}^x$ is found for each of them. By how much is the mean of the $y$-values greater than the value of $y$ at the mean of $x$?",
             n(my - v), [("$0$", "linear-thinking", ("Энэ нь зөвхөн шугаман функцэд үргэлж үнэн. Хоёр тоог тус тусад нь бодоорой.", "That always holds only for a linear function. Work out the two numbers separately.")),
                         (n(my), "halfway", ("Энэ нь $y$-ийн утгуудын дундаж. Нөгөө тоог хасаагүй байна.", "That is the mean of the $y$-values. The other number has not been taken away.")),
                         (n(v), "halfway", ("Энэ нь $x$-ийн дундаж дээрх $y$-ийн утга.", "That is the value of $y$ at the mean of $x$."))],
             (f"$y$-ийн утгууд: {lst(ys)}, дундаж нь ${sum(ys)} : {len(xs)} = {my}$. $x$-ийн дундаж ${mx}$, тэнд $y = {r}^{mx} = {v}$. Ялгавар ${my} - {v} = {my-v}$.", f"The $y$-values are {lst(ys)}, with mean ${sum(ys)} : {len(xs)} = {my}$. The mean of $x$ is ${mx}$, and there $y = {r}^{mx} = {v}$. The difference is ${my} - {v} = {my-v}$."),
             ("Хоёр өөр дараалал бий: эхлээд зэрэг дэвшүүлээд дундажлах, эсвэл эхлээд дундажлаад зэрэг дэвшүүлэх.", "There are two orders: take powers and then the mean, or take the mean and then the power."),
             [f"Eq(Rational({sum(ys)}, {len(xs)}) - {r}**{mx}, {my-v})"])


FACTS = [
    ("$9$ квадратын талын урт", "The sides of $9$ squares", "Квадратууд бүгд ижил биш.", "The squares are not all equal.", [3, 3, 3, 4, 4, 5, 6, 8, 9], "см", "cm", [
        (("Периметрийн дундаж", "Mean perimeter"), "$20$", 1, lambda t: mean([4 * x for x in t]) == 20), (("Периметрийн медиан", "Median perimeter"), "$16$", 1, lambda t: med([4 * x for x in t]) == 16),
        (("Талбайн медиан", "Median area"), "$16$", 2, lambda t: med([x * x for x in t]) == 16), (("Талбайн дундаж", "Mean area"), "$25$", 0, lambda t: mean([x * x for x in t]) == 25)]),
    ("$7$ кубын ирмэг", "The edges of $7$ cubes", "Кубууд бүгд ижил биш.", "The cubes are not all equal.", [2, 3, 3, 3, 4, 6, 7], "см", "cm", [
        (("Эзлэхүүний медиан", "Median volume"), "$27$", 2, lambda t: med([x ** 3 for x in t]) == 27), (("Эзлэхүүний дундаж", "Mean volume"), "$64$", 0, lambda t: mean([x ** 3 for x in t]) == 64),
        (("Бүх ирмэгийн нийлбэрийн дундаж", "Mean of the sum of all edges"), "$48$", 1, lambda t: mean([12 * x for x in t]) == 48), (("Бүх ирмэгийн нийлбэрийн далайц", "Range of the sum of all edges"), "$60$", 1, lambda t: 12 * (max(t) - min(t)) == 60)]),
    ("$11$ дугуйн радиус", "The radii of $11$ circles", "Дугуйнууд бүгд ижил биш.", "The circles are not all equal.", [3, 3, 4, 4, 5, 5, 6, 7, 8, 10, 11], "см", "cm", [
        (("Тойргийн уртын дундаж", "Mean circumference"), "$12\\pi$", 1, lambda t: mean([2 * x for x in t]) == 12), (("Талбайн медиан", "Median area"), "$25\\pi$", 2, lambda t: med([x * x for x in t]) == 25),
        (("Талбайн дундаж", "Mean area"), "$36\\pi$", 0, lambda t: mean([x * x for x in t]) == 36), (("Тойргийн уртын далайц", "Range of the circumferences"), "$16\\pi$", 1, lambda t: 2 * (max(t) - min(t)) == 16)]),
]


@C.kind("find-the-mistake", 3, [0, 1, 2])
def _(i):
    mn, en, nm, ne, t, cm, ce, rows = FACTS[i]
    bad = next(j for j, r in enumerate(rows) if r[2] == 0) + 1
    assert all(r[3](t) == (r[2] != 0) for r in rows)
    M, D, R = mean(t), med(t), max(t) - min(t)
    fb = {1: ("Энэ хэмжээ уртаас шууд пропорционалаар хамаарах тул дундаж, медиан, далайц нь ижил тоогоор үржигдэнэ.", "This quantity is proportional to the length, so its mean, median and range are multiplied by the same number."),
          2: ("Том дүрсийнх нь том хэвээр, эрэмбэ өөрчлөгдөхгүй. Иймд голын дүрс нь голдоо үлдэнэ.", "The order does not change: a larger shape has the larger number. So the middle shape stays in the middle.")}
    T = [table(h, [[f"${j+1}$", r[0][k], r[1]] for j, r in enumerate(rows)]) for k, h in enumerate((["№", "Хэмжигдэхүүн", "Утга"], ["No.", "Quantity", "Value"]))]
    pw, wd = (3, ("эзлэхүүн", "volume")) if i == 1 else (2, ("талбай", "area"))
    ex = (f"Жишээ нь уртууд ${int(M)-1}$ ба ${int(M)+1}$ бол дундаж урт ${int(M)}$, харин зэргүүдийн дундаж $\\frac{{{int(M)-1}^{pw} + {int(M)+1}^{pw}}}{{2}} = {(int(M-1)**pw + int(M+1)**pw)//2}$ буюу ${int(M)}^{pw} = {W(int(M)**pw, 'abl')[1:]} их.",
          f"For example, for lengths ${int(M)-1}$ and ${int(M)+1}$ the mean length is ${int(M)}$, but the mean of the powers is $\\frac{{{int(M)-1}^{pw} + {int(M)+1}^{pw}}}{{2}} = {(int(M-1)**pw + int(M+1)**pw)//2}$, more than ${int(M)}^{pw} = {int(M)**pw}$.")
    return P(f"{mn} {cm}-ээр өгөгдсөн: дундаж ${M}$, медиан ${D}$, далайц ${R}$. {nm} Хүснэгтийн нэг мөр заавал буруу. Тэр мөрийн дугаарыг бичээрэй.{T[0]}", f"{en} in {ce} have mean ${M}$, median ${D}$ and range ${R}$. {ne} One row of the table must be wrong. Write the number of that row.{T[1]}",
             n(bad), [(n(j + 1), "other-row", fb[r[2]]) for j, r in enumerate(rows) if r[2]],
             (f"Урттай пропорционал хэмжээний хураангуй тоонууд ижил тоогоор үржигдэнэ, медианы дүрс голдоо үлдэнэ. Харин {wd[0]} урттай пропорционал биш тул дундаж {wd[0]} нь дундаж уртын {wd[0]}тай тэнцэхгүй. {ex[0]} Буруу мөр: ${bad}$.", f"For a quantity proportional to the length all summaries are multiplied by the same number, and the middle shape stays in the middle. But {wd[1]} is not proportional to length, so the mean {wd[1]} is not the {wd[1]} for the mean length. {ex[1]} The wrong row is ${bad}$."),
             ("Мөр бүрд асуугаарай: энэ хэмжээ урт хоёр дахин өсөхөд яг хоёр дахин өсөх үү? Эсвэл зөвхөн эрэмбэ хэрэгтэй юу?", "Ask in each row: does this quantity double when the length doubles? Or does only the order matter?"),
             [f"Gt(Rational({sum(x**pw for x in t)}, {len(t)}), {int(M)**pw})", f"Eq(Rational({sum(t)}, {len(t)}), {M})"])


@C.kind("modelling", 3, [(10, 10, 40), (6, 12, 30), (5, 5, 10, 30)])
def _(*c):
    s, sq = sum(c), sum(x * x for x in c)
    m, plain = Q(sq, s), mean(c)
    terms = " + ".join(f"{x} \\cdot {x}" for x in c)
    return P(f"${len(c)}$ дугуйланд {lst(c)} сурагч явдаг, хоёр дугуйланд зэрэг явдаг хүүхэд байхгүй. Эдгээр ${s}$ сурагч бүрээс «Танай дугуйланд хэдэн сурагч байдаг вэ?» гэж асуужээ. ${s}$ хариултын дундаж хэд вэ?", f"${len(c)}$ clubs have {lst(c)} members, and nobody is in two clubs. Each of these ${s}$ pupils is asked, “How many members does your club have?” What is the mean of the ${s}$ answers?",
             d(m), [(d(plain), "clubs-not-pupils", ("Энэ нь дугуйлангуудын дундаж хэмжээ. Том дугуйлангаас олон хүүхэд хариулна.", "That is the mean size of a club. Many more pupils answer from the large club.")),
                    (n(max(c)), "largest-only", ("Энэ нь зөвхөн хамгийн том дугуйлангийн хариулт.", "That is the answer from the largest club only.")),
                    (d(Q(sq, len(c))), "divided-by-clubs", (f"Нийлбэрийг дугуйлангийн тоонд хуваажээ. Хариулт ${s}$ байгаа.", f"The sum was divided by the number of clubs. There are ${s}$ answers."))],
             (f"${c[-1]}$ сурагч «${c[-1]}$» гэж хариулна, бусад дугуйланд мөн адил. Хариултуудын нийлбэр ${terms} = {sq}$. Дундаж ${sq} : {s} = {dec(m)}$.", f"The answer “${c[-1]}$” is given by ${c[-1]}$ pupils, and it is the same way in the other clubs. The answers add up to ${terms} = {sq}$. The mean is ${sq} : {s} = {dec(m)}$."),
             ("Хариулт тус бүр хэдэн удаа давтагдах вэ?", "How many times does each answer occur?"),
             [f"Eq(Rational({'+'.join(f'{x}*{x}' for x in c)}, {'+'.join(map(str, c))}), {S(m)})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Тархалтын хэлбэр ба харьцуулах", "Shape and comparing"),
         ("$[a,\\ b)$ интервалд зүүн зах $a$ нь орно, баруун зах $b$ нь орохгүй.", "An interval $[a,\\ b)$ includes its left end $a$ but not its right end $b$."),
         ("Тархалтын хэлбэр, дүрслэлийг уншиж, хоёр бүлгийг шалгуураар нь харьцуулах.", "Read shapes and displays and compare two groups by the test that matters."),
         ("Тэгш хэмтэй тархалтын дундаж ба медиан тэгш хэмийн тэнхлэг дээр байна. Хайрцган диаграммын хэсэг бүрд утгуудын ойролцоогоор дөрөвний нэг оршино.", "In a symmetric distribution the mean and the median lie on the axis of symmetry. Each section of a box plot holds about a quarter of the values."))


def symmetric(c):
    v = sorted(c.elements()) if hasattr(c, "elements") else sorted(c)
    s = v[0] + v[-1]
    return all(a + b == s for a, b in zip(v, reversed(v)))


@D.kind("figure", 2, [{1: 1, 2: 1, 3: 1, 4: 2, 5: 1, 7: 1, 8: 1, 9: 1}, {3: 1, 4: 2, 6: 1, 7: 2, 8: 2, 9: 1}, {1: 1, 2: 2, 3: 1, 4: 1, 5: 2, 6: 3}])
def _(cnt):
    v = [x for x, c in cnt.items() for _ in range(c)]
    lo, hi = 0, 10
    ok = {(a, b) for a in cnt for b in (Q(h, 2) for h in range(2 * lo - 20, 2 * hi + 21)) if a != b and symmetric([*(lambda t: (t.remove(a), t)[1])(list(v)), b])}
    assert not symmetric(v) and len(ok) == 1, ok
    a, b = ok.pop()
    new = sorted([*(lambda t: (t.remove(a), t)[1])(list(v)), b])
    ax = Q(new[0] + new[-1], 2)
    near = b + (1 if a > b else -1)
    top = max(cnt, key=lambda x: cnt[x])
    opts = [(near_, tag, f) for near_, tag, f in (
        (f"$({a},\\ {near})$", "symmetry-not-checked", ("Зөөсний дараа тэнхлэгийн хоёр талын баганыг хос хосоор нь тулгаарай.", "After the move, compare the columns on the two sides of the axis pair by pair.")),
        (f"$({a},\\ {top})$" if top not in (a, b) else f"$({a},\\ {b + 2})$", "symmetry-not-checked", ("Энэ зөөлтийн дараа хоёр талын багана тэнцэхгүй.", "After this move the columns on the two sides do not match.")),
        (f"$({b},\\ {a})$", "axes-swapped", ("Дараалал нь эсрэгээрээ байна. Эхлээд аль тооноос авахаа бичнэ.", "The order is the other way round. The first number is where the dot is taken from.")),
        (f"$({a},\\ {b + 3})$", "symmetry-not-checked", ("Энэ зөөлтийн дараа хоёр талын багана тэнцэхгүй.", "After this move the columns on the two sides do not match.")))]
    return P("Цэгэн диаграммын нэг цэгийг $a$ тооноос $b$ тоон дээр зөөхөд диаграмм яг тэгш хэмтэй болно. $(a,\\ b)$-г олоорой.", "When one dot of the dot plot is moved from the number $a$ to the number $b$, the plot becomes exactly symmetric. Find $(a,\\ b)$.",
             f"$({a},\\ {b})$", opts,
             (f"{W(a, 'abl')} нэг цэгийг ${b}$ дээр зөөвөл утгууд {lst(new)} болно. Хоёр захаас нь хослуулахад нийлбэр бүр ${new[0]+new[-1]}$, өөрөөр хэлбэл диаграмм ${dec(ax)}$-ийг дайрсан босоо шулууны хувьд тэгш хэмтэй.", f"Moving one dot from ${a}$ to ${b}$ gives the values {lst(new)}. Paired from the two ends they always add up to ${new[0]+new[-1]}$, so the plot is symmetric about the vertical line through ${dec(ax)}$."),
             ("Тэгш хэмийн тэнхлэг хаана байж болохыг таамаглаад, түүний хоёр талын баганыг харьцуулаарай.", "Guess where the axis of symmetry can be and compare the columns on both sides of it."),
             [f"Eq({x}+{y}, {new[0]+new[-1]})" for x, y in zip(new[:(len(new) + 1) // 2], reversed(new))] + [f"Ne({a}, {b})"],
             fig=dotplot(cnt, ("Утга", "Value"), ("Тоо", "Count"), x=(lo, hi)))


@D.kind("figure", 3, [((40, 60, 70, 90, 100), (10, 30, 40, 50, 80), 75, 25), ((20, 40, 70, 80, 100), (10, 30, 40, 50, 90), 50, 25), ((30, 60, 70, 80, 100), (10, 20, 40, 70, 90), 75, 50)])
def _(a, b, pa, pb):
    at = lambda box, p: box[(100 - p) // 25]        # the mark that exactly p percent of the class are above
    above = lambda box, s: 100 - 25 * box.index(s)  # the same read the other way
    lo, hi = at(b, pb), at(a, pa)
    wh, wl = at(a, 25), at(b, 75)
    assert lo < hi < wh and wl < lo and above(a, hi) == pa and above(b, lo) == pb and above(b, wl) == 75
    nm = {75: ("$Q_1$", "$Q_1$"), 50: ("медиан", "median"), 25: ("$Q_3$", "$Q_3$")}
    fh = (f"$s = {wh}$ бол $A$ ангийн ердөө $25\\%$ нь тэнцэнэ.", f"With $s = {wh}$ only $25\\%$ of class $A$ pass.")
    fl = (f"$s = {wl}$ бол $B$ ангийн $75\\%$ нь тэнцэнэ.", f"With $s = {wl}$ as many as $75\\%$ of class $B$ pass.")
    return P(f"Диаграмм нь $A$, $B$ хоёр ангийн шалгалтын оноог үзүүлнэ. Диаграммын хэсэг бүрд ангийнхаа сурагчдын яг $25\\%$ нь байгаа бөгөөд хэний ч оноо квартил, медиантай тэнцүү биш. $s$ буюу түүнээс их оноо авсан сурагч тэнцэнэ. $A$ ангийн дор хаяж ${pa}\\%$ нь тэнцсэн, $B$ ангийн хамгийн ихдээ ${pb}\\%$ нь тэнцсэн гэж диаграммаас баттай хэлж болохын тулд $s$ ямар байх ёстой вэ? Давхар тэнцэтгэл биш бичээрэй.",
             f"The diagram shows the test scores of two classes, $A$ and $B$. Each section of a box plot holds exactly $25\\%$ of the pupils of the class, and nobody's score is equal to a quartile or a median. A pupil with a score of $s$ or more passes. What must $s$ be so that the diagram makes it certain that at least ${pa}\\%$ of class $A$ and at most ${pb}\\%$ of class $B$ pass? Write a double inequality.",
             between(lo, "s", hi), [(between(lo, "s", wh), "wrong-quartile", fh), (between(wl, "s", hi), "wrong-quartile", fl), (between(wl, "s", wh), "wrong-quartile", (fh[0] + " " + fl[0], fh[1] + " " + fl[1]))],
             (f"$A$ ангийн ${pa}\\%$ нь {nm[pa][0]} буюу ${hi}$-аас их оноотой. $s$ үүнээс их бол тэдний зарим нь тэнцэхгүй байж болзошгүй тул $s \\le {hi}$. $B$ ангийн ${pb}\\%$ нь {nm[pb][0]} буюу ${lo}$-аас их оноотой. $s$ үүнээс бага бол бусдаас нь ч тэнцэж болзошгүй тул $s \\ge {lo}$. Иймд ${lo} \\le s \\le {hi}$.".replace(f"${hi}$-аас", W(hi, "abl")).replace(f"${lo}$-аас", W(lo, "abl")),
              f"In class $A$, ${pa}\\%$ scored more than the {nm[pa][1]}, which is ${hi}$. With a greater $s$ some of them might fail, so $s \\le {hi}$. In class $B$, ${pb}\\%$ scored more than the {nm[pb][1]}, which is ${lo}$. With a smaller $s$ some of the others might pass, so $s \\ge {lo}$. Together ${lo} \\le s \\le {hi}$.".replace("the $Q", "$Q")),
             ("Анги бүрд тэнцэх хувь нь хайрцгийн ямар зах, эсвэл медиантай тохирч байна вэ?", "For each class, what end of the box, or the median, goes with the given percent?"),
             [f"Eq({above(a, hi)}, {pa})", f"Eq({above(b, lo)}, {pb})", f"{lo} < {hi}"],
             fig=boxplots([("A", *a), ("B", *b)], (0, 100), 10, ("Оноо", "Score")))


FIT = [((2, 6, 5, 4, 3), {"A": (0, 5, 25, 35, 45), "B": (5, 10, 25, 35, 45), "C": (5, 10, 15, 35, 45), "D": (5, 15, 20, 25, 45)}, "B"),
       ((6, 7, 3, 2, 2), {"A": (0, 10, 15, 25, 40), "B": (0, 5, 20, 25, 45), "C": (0, 5, 15, 35, 45), "D": (0, 5, 15, 25, 40)}, "D"),
       ((1, 2, 5, 8, 4), {"A": (5, 25, 30, 35, 45), "B": (5, 15, 30, 35, 45), "C": (5, 20, 25, 35, 45), "D": (5, 25, 35, 40, 45)}, "A")]


@D.kind("figure", 3, [0, 1, 2])
def _(i):
    c, bx, good = FIT[i]
    N, cum = sum(c), list(itertools.accumulate(c))
    assert N == 20
    cls = lambda place: next(j for j, t in enumerate(cum) if t >= place)
    want = {1: cls(5), 2: cls(10), 3: cls(15)}
    assert cls(6) == want[1] and cls(11) == want[2] and cls(16) == want[3]
    inside = lambda v, j: 10 * j <= v < 10 * j + 10
    miss = {k: [j for j in (1, 2, 3) if not inside(b[j], want[j])] for k, b in bx.items()}
    assert miss[good] == [] and all(len(m) == 1 for k, m in miss.items() if k != good) and all(inside(b[0], next(j for j, x in enumerate(c) if x)) and inside(b[4], 4) for b in bx.values())
    nm = {1: ("$Q_1$", "$Q_1$"), 2: ("медиан", "the median"), 3: ("$Q_3$", "$Q_3$")}
    iv = [f"$[{10*j},\\ {10*j+10})$" for j in range(5)]
    T = [table([h, *iv], [[r, *(f"${x}$" for x in c)]]) for h, r in (("Оноо", "Сурагч"), ("Score", "Pupils"))]
    fb = lambda k: (f"${k}$ диаграммд {nm[miss[k][0]][0]} нь {iv[want[miss[k][0]]]} интервалд биш байна.", f"In plot ${k}$, {nm[miss[k][0]][1]} is not in the interval {iv[want[miss[k][0]]]}.")
    return P(f"Хүснэгтэд ${N}$ сурагчийн оноог бүлэглэжээ.{T[0]}Зурагт дөрвөн хайрцган диаграмм байна. Тэдний зөвхөн нэг нь энэ өгөгдлийнх байж чадна. Үсгийг нь бичээрэй. {QR[0]}", f"The table groups the scores of ${N}$ pupils.{T[1]}The figure shows four box plots. Only one of them can belong to this data. Write its letter. {QR[1]}",
             f"${good}$", [(f"${k}$", "quartile-in-wrong-interval", fb(k)) for k in bx if k != good],
             (f"$20$ утгын $Q_1$ нь $5$ ба $6$ дахь утгын дундаж, медиан нь $10$ ба $11$ дэх, $Q_3$ нь $15$ ба $16$ дахь утгынх. Давтамжийг дараалан нэмбэл ${',\\ '.join(map(str, cum))}$. Иймд $Q_1$ нь {iv[want[1]]}, медиан {iv[want[2]]}, $Q_3$ {iv[want[3]]} интервалд байна. Энэ нь зөвхөн ${good}$ диаграммд таарна.", f"For $20$ values $Q_1$ is the mean of values $5$ and $6$, the median that of values $10$ and $11$, and $Q_3$ that of values $15$ and $16$. Adding up the frequencies gives ${',\\ '.join(map(str, cum))}$. So $Q_1$ is in {iv[want[1]]}, the median in {iv[want[2]]} and $Q_3$ in {iv[want[3]]}. Only plot ${good}$ fits."),
             ("$20$ утгын квартилууд хэд дэх байранд байх вэ? Тэр байрууд аль интервалд орохыг хүснэгтээс олоорой.", "In which places of $20$ values are the quartiles? Find in the table the intervals that hold those places."),
             [f"({(cum[want[j]-1] if want[j] else 0)} < {5*j}) & ({5*j+1} <= {cum[want[j]]})" for j in (1, 2, 3)],
             fig=boxplots([(k, *b) for k, b in bx.items()], (0, 50), 5, ("Оноо", "Score")))


SAY = [
    (1, "Өгөгдлийн дундаж медиантайгаа тэнцүү бол тархалт нь яг тэгш хэмтэй.", "If the mean of some data equals its median, the distribution is exactly symmetric.",
     "$1$, $2$, $3$ тоонд үнэн: тэгш хэмтэй. $1$, $4$, $5$, $5$, $10$ тоонд дундаж ба медиан хоёулаа $5$, гэвч тархалт тэгш хэмтэй биш. Иймд заримдаа үнэн.", "It is true for $1$, $2$, $3$, which is symmetric. For $1$, $4$, $5$, $5$, $10$ both the mean and the median are $5$, but the data is not symmetric. So it is sometimes true.",
     [(1, 2, 3), (1, 4, 5, 5, 10)], lambda t: symmetric(t) if mean(t) == med(t) else None),
    (0, "Тархалт яг тэгш хэмтэй бол дундаж нь медиантайгаа тэнцүү.", "If a distribution is exactly symmetric, its mean equals its median.",
     "Тэгш хэмтэй өгөгдлийн утгуудыг тэнхлэгээс ижил зайтай хосуудад хувааж болно. Хос бүрийн дундаж тэнхлэг дээр байх тул нийт дундаж ч, медиан ч тэнд байна. Иймд үргэлж үнэн.", "Symmetric data can be split into pairs at equal distances from the axis. The mean of each pair is on the axis, so the overall mean is there, and so is the median. It is always true.",
     [(1, 2, 3), (1, 1, 4, 7, 7), (2, 3, 5, 6)], lambda t: mean(t) == med(t) if symmetric(t) else None),
    (2, "Ядаж хоёр өөр утгатай өгөгдөлд дунджаасаа бага утга нэг ч байхгүй.", "In data with at least two different values, no value is less than the mean.",
     "Нэг ч утга дунджаас бага биш, ядаж нэг нь дунджаас их бол нийлбэр нь дундаж ба тооны үржвэрээс их болно. Энэ боломжгүй. Иймд хэзээ ч үнэн биш.", "If no value were less than the mean and at least one were greater, the total would be more than the mean times the number of values. That is impossible. So it is never true.",
     [(1, 2, 3), (5, 5, 6), (0, 9, 9, 9)], lambda t: all(x >= mean(t) for x in t))]


@D.kind("explain", 2, [0, 1, 2])
def _(i):
    k, mn, en, wm, we, tests, f = SAY[i]
    v = [f(t) for t in tests]
    assert None not in v and k == (0 if all(v) else 2 if not any(v) else 1)
    return P(f"«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", f"“{en}” How often is this true? Answer with one of these: “always”, “sometimes”, “never”.",
             ASN[k], [(ASN[j], "example") for j in range(3) if j != k] + [(("тодорхойлох боломжгүй", "impossible to tell"), "example", ("Мэдээлэл хангалттай. Цөөн тоотой жишээ зохиож шалгаарай.", "There is enough information. Make up small examples and test them."))],
             (wm, we), ("$3$ эсвэл $5$ тоотой хэд хэдэн өгөгдөл зохиож үзээрэй.", "Make up a few data sets of $3$ or $5$ numbers."),
             [f"Eq({sum(v)}, {len(v)})" if k == 0 else f"Eq({sum(v)}, 0)" if k == 2 else f"(0 < {sum(v)}) & ({sum(v)} < {len(v)})"])


@D.kind("figure", 3, [((20, 21, 22, 24, 26, 28, 30, 32, 33, 34), (25, 26, 27, 27, 28, 28, 28, 29, 29, 30)),
                      ((10, 11, 13, 15, 16, 18, 20, 22, 23, 24), (14, 15, 16, 17, 17, 17, 18, 18, 19, 20)),
                      ((30, 31, 32, 36, 38, 40, 42, 43), (33, 34, 35, 35, 36, 36, 37, 38))])
def _(a, b):
    F_ = lambda v, t: sum(x <= t for x in v)
    lo, hi = min(a + b), max(a + b)
    t = next(x for x in range(lo, hi + 1) if F_(b, x) > F_(a, x))
    first, sure = min(b), max(b)
    fb = lambda x: (f"$T = {x}$ үед $A$ автобус ${F_(a, x)}$, $B$ автобус ${F_(b, x)}$ удаа амжина.", f"With $T = {x}$ the number of trips in time is ${F_(a, x)}$ for bus $A$ and ${F_(b, x)}$ for bus $B$.")
    return P(f"Зурагт хоёр автобусны тус бүр ${len(a)}$ удаагийн явсан хугацааг (минут) өгчээ. Танд $T$ минут байгаа, $T$ нь бүхэл тоо. Хугацаа $T$-ээс ихгүй бол амжина. $T$ хамгийн багадаа хэд байхад $B$ автобус $A$-аас олон удаа амжих вэ?", f"The figure shows the times (in minutes) of ${len(a)}$ trips on each of two buses. You have $T$ minutes, where $T$ is a whole number, and you are in time if the trip takes no more than $T$. What is the least $T$ for which bus $B$ is in time more often than bus $A$?",
             n(t), [(n(t - 1), "one-early", fb(t - 1)), (n(first), "first-arrival", fb(first)),
                    (n(sure), "always-in-time", (f"Энэ үед $B$ үргэлж амжина. Гэхдээ $B$ үүнээс өмнө ч $A$-аас олон удаа амжиж байсан.", f"Then $B$ is always in time. But $B$ was in time more often than $A$ even before that.")),
                    (n(t + 1), "one-late", ("Үүнээс бага $T$ ч нөхцөлийг хангана.", "A smaller $T$ already satisfies the condition."))],
             (f"$T$ бүрд түүнээс ихгүй хугацааг тоолно. $T = {t-1}$: $A$ нь ${F_(a, t-1)}$, $B$ нь ${F_(b, t-1)}$. $T = {t}$: $A$ нь ${F_(a, t)}$, $B$ нь ${F_(b, t)}$. Үүнээс бага $T$ бүрд $B$ илүү олон биш тул хариу ${t}$.", f"For each $T$ count the trips that take no more than $T$. For $T = {t-1}$ it is ${F_(a, t-1)}$ for $A$ and ${F_(b, t-1)}$ for $B$. For $T = {t}$ it is ${F_(a, t)}$ for $A$ and ${F_(b, t)}$ for $B$. For no smaller $T$ does $B$ have more, so the answer is ${t}$."),
             ("$T$-г нэг нэгээр ихэсгэж, зүүн талд нь (өөрийг нь оруулаад) хэдэн цэг байгааг мөр бүрд тоолоорой.", "Increase $T$ one by one and count in each row the dots up to and including it."),
             [f"{F_(b, t)} > {F_(a, t)}"] + [f"{F_(b, x)} <= {F_(a, x)}" for x in range(lo, t)],
             fig=axis(lo, hi, 1, [("A", a), ("B", b)], ("Минут", "Minutes"), 165))


@D.kind("figure", 3, [("mean", (1, 1, 2, 2, 2, 3, 5, 8), 5), ("line", (2, 3, 3, 3, 4, 5, 8), Q(13, 2)), ("all", (1, 2, 2, 3, 3, 4, 4, 4), 6)])
def _(ask, v, c):
    c = Q(c)
    m = mean(v)
    B_ = [2 * c - x for x in v]
    mb = mean(B_)
    assert mb == 2 * c - m and mean([*v, *B_]) == c and m < c
    cnt = {x: v.count(x) for x in sorted(set(v))}
    summ_ = summ(v)
    known = (f"$A$-гийн дундаж $\\frac{{{summ_}}}{{{len(v)}}} = {dec(m)}$.", f"The mean of $A$ is $\\frac{{{summ_}}}{{{len(v)}}} = {dec(m)}$.")
    fig = dotplot(cnt, ("Утга", "Value"), ("Тоо", "Count"), x=(0, 10))
    st = ("Цэгэн диаграмм $A$ өгөгдлийг үзүүлнэ.", "The dot plot shows the data $A$.")
    if ask == "line":
        return P(f"{st[0]} Үүнийг $x = c$ босоо шулууны хувьд тэгш хэмтэй хувиргахад $B$ өгөгдлийн диаграмм гарна. $B$-гийн дундаж ${dec(mb)}$ бол $c$-г олоорой.", f"{st[1]} Its reflection in the vertical line $x = c$ is the dot plot of the data $B$. The mean of $B$ is ${dec(mb)}$. Find $c$.",
                 d(c), [(d(mb - m), "distance-not-line", ("Энэ нь хоёр дунджийн хоорондох зай.", "That is the distance between the two means.")),
                        (d((mb - m) / 2), "distance-not-line", ("Энэ нь дунджаас шулуун хүртэлх зай. Шулууны байрлалыг олоорой.", "That is the distance from a mean to the line. Find where the line is.")),
                        (d(mb + m), "not-halved", ("Энэ нь хоёр дунджийн нийлбэр. Шулуун тэдний яг голд байна.", "That is the sum of the two means. The line is halfway between them."))],
                 (f"{known[0]} Тэгш хэмтэй хувиргахад дундаж нь бусад утгын адил шулууны нөгөө талд ижил зайд очно. Иймд шулуун хоёр дунджийн яг голд байна: $c = \\frac{{{dec(m)} + {dec(mb)}}}{{2}} = {dec(c)}$.", f"{known[1]} In the reflection the mean goes, like every value, to the same distance on the other side of the line. So the line is halfway between the two means: $c = \\frac{{{dec(m)} + {dec(mb)}}}{{2}} = {dec(c)}$."),
                 ("Тэгш хэмтэй хувиргахад дундаж нь хаана очих вэ?", "Where does the mean go in the reflection?"), [f"Eq(Rational({sum(v)}, {len(v)}), {S(m)})", f"Eq(2*{S(c)} - {S(m)}, {S(mb)})"], fig=fig)
    base = (f"{st[0]} Үүнийг $x = {rat(c)}$ босоо шулууны хувьд тэгш хэмтэй хувиргахад $B$ өгөгдлийн диаграмм гарна.", f"{st[1]} Its reflection in the vertical line $x = {rat(c)}$ is the dot plot of the data $B$.")
    if ask == "mean":
        return P(f"{base[0]} $B$-гийн дунджийг олоорой.", f"{base[1]} Find the mean of $B$.",
                 d(mb), [(d(m), "mean-stays", ("Энэ нь $A$-гийн дундаж. Тэгш хэмтэй хувиргахад дундаж ч шилжинэ.", "That is the mean of $A$. The reflection moves the mean as well.")),
                         (d(c), "line-taken", ("Энэ нь шулууны байрлал. Дундаж нь шулууны нөгөө талд очно.", "That is where the line is. The mean goes to the other side of it.")),
                         (d(m + c), "added", (f"$A$-гийн дундажид ${rat(c)}$-ыг нэмжээ. Дунджаас шулуун хүртэлх зайг ашиглаарай.".replace(f"${rat(c)}$-ыг", W(c, "acc")), f"The ${rat(c)}$ was added to the mean of $A$. Use the distance from the mean to the line."))],
                 (f"{known[0]} Энэ нь шулуунаас ${rat(c)} - {dec(m)} = {dec(c-m)}$ нэгж зүүн талд байна. Тэгш хэмтэй хувиргахад дундаж нь баруун талд ижил зайд очно: ${rat(c)} + {dec(c-m)} = {dec(mb)}$.", f"{known[1]} It is ${rat(c)} - {dec(m)} = {dec(c-m)}$ units to the left of the line. The reflection takes the mean to the same distance on the right: ${rat(c)} + {dec(c-m)} = {dec(mb)}$."),
                 ("$A$-гийн дундаж шулуунаас хэр зайтай вэ?", "How far is the mean of $A$ from the line?"), [f"Eq(Rational({sum(v)}, {len(v)}), {S(m)})", f"Eq(Rational({sum(B_)}, {len(v)}), {S(mb)})"], fig=fig)
    return P(f"{base[0]} $A$, $B$ хоёрын бүх утгыг нийлүүлэхэд дундаж нь хэд болох вэ?", f"{base[1]} All the values of $A$ and $B$ are put together. What is their mean?",
             d(c), [(d(m), "one-group-only", ("Энэ нь зөвхөн $A$-гийн дундаж.", "That is the mean of $A$ only.")), (d(mb), "one-group-only", ("Энэ нь зөвхөн $B$-гийн дундаж.", "That is the mean of $B$ only.")),
                    (d(2 * c), "not-halved", ("Энэ нь тэгш хэмтэй хоёр утгын нийлбэр. Дундаж нь түүний тал.", "That is the sum of a value and its mirror image. The mean is half of it."))],
             (f"$A$-гийн $x$ утгад $B$-гийн ${rat(2*c)} - x$ утга харгалзана. Ийм хос бүрийн нийлбэр ${rat(2*c)}$, дундаж ${rat(c)}$. Иймд бүх утгын дундаж ${rat(c)}$.", f"Each value $x$ of $A$ has the value ${rat(2*c)} - x$ of $B$ as its mirror image. Every such pair adds up to ${rat(2*c)}$ and has mean ${rat(c)}$. So the mean of all the values is ${rat(c)}$."),
             ("Цэг бүрийг тэгш хэмтэй цэгтэй нь хослуулаарай.", "Pair every dot with its mirror image."), [f"Eq(Rational({sum(v) + sum(B_)}, {2*len(v)}), {S(c)})"], fig=fig)


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Хоёр чиглэлт хүснэгт", "Two-way tables"),
          ("Хувь олохын өмнө «хэний хэдэн хувь» гэж асуусныг тодруулна. Тэр бүлгийн тоо хуваарь болно.", "Before finding a percent, make clear whose percent is asked. The size of that group is the denominator."),
          ("Хоёр чиглэлт хүснэгтээс хувийг зөв бүлэгт нь олж, хоёр хувьсагчийн холбоог дүгнэх.", "Find percents of the right group in a two-way table and judge an association."),
          ("Хамтын давтамж: нүд ба ерөнхий нийлбэрийн харьцаа. Нөхцөлт давтамж: нүд ба мөр эсвэл баганын нийлбэрийн харьцаа.", "Joint frequency: a cell over the grand total. Conditional frequency: a cell over its row or column total."))
GEN = [("Охид", "Girls"), ("Хөвгүүд", "Boys")]


def tw(rows, cols, cells):
    """A two-way table in both languages; cells are strings."""
    return [table(["", *(c[k] for c in cols)], [[r[k], *cells[i]] for i, r in enumerate(rows)]) for k in (0, 1)]


@E_.kind("stripped-drill", 1, [((18, 12, 14, 26), "col"), ((21, 9, 15, 35), "all"), ((16, 24, 27, 13), "row")])
def _(c, ask):
    a, b, e, f = c
    T = tw(GEN, [("Дугуйтай", "Has a bicycle"), ("Дугуйгүй", "Has none")], [[f"${a}$", f"${b}$"], [f"${e}$", f"${f}$"]])
    tot = {"all": sum(c), "col": a + e, "row": e + f}
    q_ = {"col": ("Дугуйтай сурагчдын хэдэн хувь нь охид вэ?", "What percent of the pupils with a bicycle are girls?"),
          "all": ("Бүх сурагчийн хэдэн хувь нь дугуйтай охид вэ?", "What percent of all the pupils are girls with a bicycle?"),
          "row": ("Хөвгүүдийн хэдэн хувь нь дугуйгүй вэ?", "What percent of the boys have no bicycle?")}[ask]
    top = {"col": a, "all": a, "row": f}[ask]
    x = tot[ask]
    what = {"col": ("дугуйтай сурагчдын", "the pupils with a bicycle", f"{a} + {e}"), "all": ("бүх сурагчийн", "all the pupils", f"{a} + {b} + {e} + {f}"), "row": ("хөвгүүдийн", "the boys", f"{e} + {f}")}[ask]
    fb = {"all": ("Энэ нь бүх сурагчийн тоо. Асуулт тодорхой нэг бүлгийн тухай.", "That is the number of all pupils. The question is about one group only."),
          "col": ("Энэ нь дугуйтай сурагчдын тоо. Асуулт өөр бүлгийн тухай.", "That is the number of pupils with a bicycle. The question is about another group."),
          "row": ("Энэ нь хөвгүүдийн тоо. Асуулт өөр бүлгийн тухай.", "That is the number of boys. The question is about another group.")}
    return P(f"Хүснэгтэд нэг сургуулийн сурагчдын тоог өгчээ.{T[0]}«{q_[0]}» гэсэн асуултад хариулахын тулд хүснэгтийн нэг нүдний тоог ямар тоонд хуваах вэ? Зөвхөн тэр тоог бичээрэй. Хувийг бүү бодоорой.", f"The table gives the numbers of pupils in a school.{T[1]}“{q_[1]}” To answer this question one cell of the table is divided by a number. Write only that number. Do not work out the percent.",
             n(x), [(n(v), "wrong-group", fb[k]) for k, v in tot.items() if k != ask] + [(n(top), "numerator", ("Энэ нь хуваагдах тоо буюу нүд өөрөө.", "That is the cell itself, the number to be divided."))],
             (f"Асуулт {what[0]} тухай тул тэдний тоонд хуваана: ${what[2]} = {x}$.", f"The question is about {what[1]}, so their number is the denominator: ${what[2]} = {x}$."),
             ("«Хэний хэдэн хувь» гэж асуусныг олоорой. Тэр бүлэгт хэдэн сурагч байгаа вэ?", "Find whose percent is asked. How many pupils are in that group?"),
             [f"Eq({what[2]}, {x})"])


@E_.kind("figure", 2, [(5, 9, 3), (7, 9, 4), (2, 9, 4)])
def _(w, h1, h2):
    a, b = w * h1, (10 - w) * h2
    r = Q(100 * a, a + b)
    assert r.q == 1
    f = grid(10, 10, [(rect(0, 0, w, h1), True), (rect(w, 0, 10 - w, h2), True)], [(w / 2, 10.6, ("Охид", "Girls")), (w + (10 - w) / 2, 10.6, ("Хөвгүүд", "Boys"))], height=190, lines=[((w, 0), (w, 10))])
    return P("Том квадрат нь сургуулийн бүх сурагчийг дүрсэлнэ. Шулуунаар охид, хөвгүүд гэж хоёр хуваажээ. Будсан хэсэг нь явган ирдэг сурагчид. Явган ирдэг сурагчдын хэдэн хувь нь охид вэ?", "The large square stands for all the pupils of a school. A line divides it into girls and boys. The shaded part stands for the pupils who walk to school. What percent of the pupils who walk are girls?",
             pc(r), [(pc(a), "of-everyone", ("Энэ нь бүх сурагчаас явган ирдэг охидын эзлэх хувь.", "That is the share of girls who walk among all the pupils.")),
                     (pc(10 * h1), "other-direction", ("Энэ нь охидын хэдэн хувь нь явган ирдгийг заана. Асуулт эсрэгээрээ.", "That tells what percent of the girls walk. The question goes the other way.")),
                     (pc(10 * w), "of-everyone", ("Энэ нь бүх сурагчаас охидын эзлэх хувь.", "That is the share of girls among all the pupils.")),
                     (pc(a + b), "of-everyone", ("Энэ нь явган ирдэг бүх сурагчийн хувь.", "That is the percent of all pupils who walk."))],
             (f"$100$ нүдний ${w} \\cdot {h1} = {a}$ нь явган ирдэг охид, ${10-w} \\cdot {h2} = {b}$ нь явган ирдэг хөвгүүд. Будсан нийт ${a+b}$ нүдний ${a}$ нь охид: ${a} : {a+b} = {dec(r/100)}$, өөрөөр хэлбэл ${r}\\%$.", f"Of the $100$ small squares ${w} \\cdot {h1} = {a}$ are girls who walk and ${10-w} \\cdot {h2} = {b}$ are boys who walk. Of the ${a+b}$ shaded squares ${a}$ are girls: ${a} : {a+b} = {dec(r/100)}$, that is ${r}\\%$."),
             ("Хуваарь нь бүх нүд биш, зөвхөн будсан нүднүүд.", "The denominator is the shaded squares, not all the squares."),
             [f"Eq(Rational({w}*{h1}, {w}*{h1} + {10-w}*{h2}), {S(r/100)})"], fig=f)


@E_.kind("figure", 2, [({"A": (15, 10), "B": (20, 10), "C": (25, 15), "D": (30, 15), "E": (35, 15)}, (0, 40), (0, 20)),
                       ({"A": (25, 10), "B": (30, 15), "C": (40, 15), "D": (45, 20), "E": (50, 20)}, (0, 55), (0, 25)),
                       ({"A": (20, 15), "B": (25, 20), "C": (30, 20), "D": (35, 25), "E": (40, 30)}, (0, 45), (0, 35))])
def _(p, x, y):
    sh = {k: Q(b, a) for k, (a, b) in p.items()}
    eq = [(a, b) for a, b in itertools.combinations(p, 2) if sh[a] == sh[b]]
    assert len(eq) == 1
    a, b = eq[0]
    prs = list(itertools.combinations(p, 2))
    samey = [t for t in prs if p[t[0]][1] == p[t[1]][1] and t != (a, b)]
    samed = [t for t in prs if p[t[0]][0] - p[t[0]][1] == p[t[1]][0] - p[t[1]][1] and t != (a, b) and t not in samey]
    close = sorted((abs(sh[s] - sh[t]), (s, t)) for s, t in prs if (s, t) != (a, b))
    nm = lambda t: f"${t[0]},\\ {t[1]}$"
    say = lambda t: f"${rat(sh[t[0]])}$ ба ${rat(sh[t[1]])}$"
    sae = lambda t: f"${rat(sh[t[0]])}$ and ${rat(sh[t[1]])}$"
    opts = [(nm(t), "same-count", ("Энэ хоёр ангиас явган ирдэг сурагчийн тоо тэнцүү, харин эзлэх хэсэг нь өөр.", "These two classes have equal numbers of walkers, but the walkers are different parts of the classes.")) for t in samey[:1]]
    opts += [(nm(t), "same-difference", ("Энэ хоёр ангид явган ирдэггүй сурагчийн тоо тэнцүү, харин эзлэх хэсэг нь өөр.", "These two classes have equal numbers of pupils who do not walk, but these are different parts of the classes.")) for t in samed[:1]]
    opts += [(nm(t), "shares-not-compared", (f"Явган ирдэг хэсэг нь {say(t)}. Эдгээр тэнцүү биш.", f"The parts who walk are {sae(t)}. They are not equal.")) for _, t in close]
    f = two(lambda k: plane(x=x, y=y, points=[(*v, t) for t, v in p.items()], data=True, xStep=5, yStep=5, xLabel=("Ангийн бүх сурагч", "Pupils in the class")[k], yLabel=("Явган ирдэг", "Walk to school")[k]))
    return P("Цэг бүр нэг ангийг заана. Хоёр ангийг аваад «анги», «явган ирдэг эсэх» гэсэн хоёр чиглэлт хүснэгт хийхэд хоёр хувьсагчийн хооронд ямар ч холбоо харагдсангүй. Аль хоёр анги вэ? Хоёр үсгийг цагаан толгойн дарааллаар бичээрэй.", "Each point stands for a class. For two of the classes a two-way table was made of the class and whether a pupil walks to school, and it showed no association at all. Write the letters of these two classes in alphabetical order.",
             nm((a, b)), opts,
             (f"Холбоо байхгүй бол хоёр ангид явган ирдэг сурагчдын эзлэх хэсэг тэнцүү. ${a}$: ${p[a][1]} : {p[a][0]} = {rat(sh[a])}$, ${b}$: ${p[b][1]} : {p[b][0]} = {rat(sh[b])}$. Ийм цэгүүд координатын эхийг дайрсан нэг шулуун дээр байна.", f"No association means that the walkers are the same part of both classes. ${a}$: ${p[a][1]} : {p[a][0]} = {rat(sh[a])}$, ${b}$: ${p[b][1]} : {p[b][0]} = {rat(sh[b])}$. Such points lie on one line through the origin."),
             ("Холбоо байхгүй бол явган ирдэг сурагчдын хувь хоёр ангид ижил байна.", "With no association the percent of walkers is the same in both classes."),
             [f"Eq(Rational({p[a][1]}, {p[a][0]}), Rational({p[b][1]}, {p[b][0]}))"] + [f"Ne({S(sh[s])}, {S(sh[t])})" for s, t in prs if (s, t) != (a, b)], fig=f)


@E_.kind("figure", 3, [(30, 20, 35, 15), (24, 16, 18, 22), (45, 15, 28, 32)])
def _(r1, r2, c1, c2):
    N = r1 + r2
    assert N == c1 + c2
    good = [x for x in range(0, N + 1) if min(x, r1 - x, c1 - x, r2 - c1 + x) >= 0]
    lo, hi = good[0], good[-1]
    assert lo == c1 - r2 > 0 and hi == min(r1, c1)
    big_ = max(r1, c1)
    T = [table(["", *h], [[a, "$x$", "", f"${r1}$"], [b, "", "", f"${r2}$"], [t, f"${c1}$", f"${c2}$", f"${N}$"]]) for h, a, b, t in ((("Дугуйтай", "Дугуйгүй", "Бүгд"), "Охид", "Хөвгүүд", "Бүгд"), (("Has a bicycle", "Has none", "Total"), "Girls", "Boys", "Total"))]
    return P(f"Хүснэгтийн зөвхөн нийлбэрүүд нь мэдэгдэж байна.{T[0]}Дугуйтай охидын тоо $x$ ямар утга авч болох вэ? Давхар тэнцэтгэл биш бичээрэй.", f"Only the totals of the table are known.{T[1]}What values can the number $x$ of girls with a bicycle take? Write a double inequality.",
             between(lo, "x", hi), [(between(0, "x", hi), "lower-end-missed", (f"$x = 0$ бол дугуйтай ${c1}$ сурагч бүгд хөвгүүд байх ёстой. Хөвгүүд ердөө ${r2}$.", f"With $x = 0$ all ${c1}$ pupils with a bicycle would be boys. There are only ${r2}$ boys.")),
                                    (between(lo, "x", big_), "upper-end-missed", (f"$x$ нь өөрийн мөрийн нийлбэрээс ч, баганын нийлбэрээс ч их байж болохгүй.", "$x$ can be greater neither than its row total nor than its column total.")),
                                    (between(0, "x", big_), "both-ends-missed", ("Бусад гурван нүдийг $x$-ээр илэрхийлээд, тэд сөрөг болохгүй байх нөхцөлийг бичээрэй.", "Write the other three cells in terms of $x$ and demand that none of them is negative."))],
             (f"Бусад нүд: дугуйгүй охид ${r1} - x$, дугуйтай хөвгүүд ${c1} - x$, дугуйгүй хөвгүүд ${r2} - ({c1} - x) = x - {lo}$. Нэг нь ч сөрөг биш тул $x \\le {r1}$, $x \\le {c1}$, $x \\ge {lo}$. Иймд ${lo} \\le x \\le {hi}$.", f"The other cells are ${r1} - x$ girls without a bicycle, ${c1} - x$ boys with one and ${r2} - ({c1} - x) = x - {lo}$ boys without one. None is negative, so $x \\le {r1}$, $x \\le {c1}$ and $x \\ge {lo}$. That gives ${lo} \\le x \\le {hi}$."),
             ("Хоосон гурван нүдийг $x$-ээр илэрхийлээрэй. Хүний тоо сөрөг байж чадахгүй.", "Fill the three empty cells in terms of $x$. A number of people cannot be negative."),
             [f"Eq({c1} - {r2}, {lo})", f"Eq(Min({r1}, {c1}), {hi})", f"Eq({len(good)}, {hi}-{lo}+1)"])


@E_.kind("reverse", 3, [(60, 45, 40, "all"), (25, 20, 30, "all"), (40, 30, 60, "boys")])
def _(p, q_, g, ask):
    c = Q(q_ * g, 100)
    own = c * 100 / p
    assert c.q == own.q == 1
    r = own if ask == "all" else own - c
    al = ask == "all"
    opts = [(n(c), "halfway", ("Энэ нь дугуйтай охидын тоо.", "That is the number of girls with a bicycle.")),
            (n(own - c), "halfway", ("Энэ нь дугуйтай хөвгүүдийн тоо.", "That is the number of boys with a bicycle.")) if al else (n(own), "halfway", ("Энэ нь дугуйтай бүх сурагчийн тоо.", "That is the number of all pupils with a bicycle.")),
            (d(Q(p * g, 100)), "wrong-whole", (f"${p}\\%$ нь охидын биш, дугуйтай сурагчдын хувь.", f"The ${p}\\%$ are of the pupils with a bicycle, not of the girls.")),
            (d(c * p / 100), "wrong-way", (f"Дугуйтай охид нь дугуйтай сурагчдын ${p}\\%$ юм. Бүтнийг олохдоо үржүүлэх биш, хуваана.", f"The girls with a bicycle are ${p}\\%$ of the owners. To find the whole, divide instead of multiplying."))]
    return P(f"Дугуйтай сурагчдын ${p}\\%$ нь охид. Охидын ${q_}\\%$ нь дугуйтай. Нийт ${g}$ охин бий. {'Хэдэн сурагч' if al else 'Хэдэн хөвгүүн'} дугуйтай вэ?", f"${p}\\%$ of the pupils with a bicycle are girls. ${q_}\\%$ of the girls have a bicycle. There are ${g}$ girls. How many {'pupils' if al else 'boys'} have a bicycle?",
             n(r), opts,
             (f"Дугуйтай охид: ${dec(Q(q_, 100))} \\cdot {g} = {c}$. Энэ нь дугуйтай бүх сурагч $k$-ийн ${p}\\%$ мөн: ${dec(Q(p, 100))}k = {c}$, $k = {own}$." + ("" if al else f" Дугуйтай хөвгүүд ${own} - {c} = {r}$."), f"Girls with a bicycle: ${dec(Q(q_, 100))} \\cdot {g} = {c}$. The same girls are ${p}\\%$ of all $k$ pupils with a bicycle: ${dec(Q(p, 100))}k = {c}$, so $k = {own}$." + ("" if al else f" Boys with a bicycle: ${own} - {c} = {r}$.")),
             ("Хоёр өгүүлбэрт нэг ижил бүлэг хүүхэд орсон. Тэр ямар бүлэг вэ?", "One and the same group of children is in both sentences. Which group is it?"),
             [f"Eq(Rational({p}, 100)*{own}, Rational({q_}, 100)*{g})", f"Eq({own} - {0 if al else c}, {r})"])


@E_.kind("find-the-mistake", 3, [((14, 9, 7), (8, 12, 5), (0, 1), (1, 1)), ((16, 11, 9), (10, 13, 6), (0, 0), (0, 2)), ((12, 15, 8), (17, 9, 14), (0, 1), (1, 0))])
def _(g, b, c1, c2):
    t = [list(g), list(b)]
    rs, cs = [sum(r) for r in t], [sum(c) for c in zip(*t)]
    t[c1[0]][c1[1]], t[c2[0]][c2[1]] = t[c2[0]][c2[1]], t[c1[0]][c1[1]]
    cells = [(i, j) for i in (0, 1) for j in (0, 1, 2)]
    assert len({t[i][j] for i, j in cells}) == 6
    names = [("Охид", "Girls"), ("Хөвгүүд", "Boys")], [("Явган", "On foot"), ("Автобус", "By bus"), ("Машин", "By car")]

    def after(p, q_):
        w = [r[:] for r in t]
        w[p[0]][p[1]], w[q_[0]][q_[1]] = w[q_[0]][q_[1]], w[p[0]][p[1]]
        return [(names[0][i], sum(w[i]), rs[i]) for i in (0, 1) if sum(w[i]) != rs[i]] + [(names[1][j], w[0][j] + w[1][j], cs[j]) for j in (0, 1, 2) if w[0][j] + w[1][j] != cs[j]]
    prs = list(itertools.combinations(cells, 2))
    assert [p for p in prs if not after(*p)] == [tuple(sorted((c1, c2)))]
    val = lambda p: sorted((t[p[0][0]][p[0][1]], t[p[1][0]][p[1][1]]))
    txt = lambda p: f"${val(p)[0]},\\ {val(p)[1]}$"
    good = tuple(sorted((c1, c2)))
    wrong = sorted((p for p in prs if p != good), key=lambda p: (len(after(*p)), val(p)))[:3]

    def fb(p):
        (nm, got, want) = after(*p)[0]
        return (f"Энэ хоёрыг солиход «{nm[0]}» гэсэн {'мөрийн' if nm in names[0] else 'баганын'} нийлбэр ${got}$ болно. Хүснэгтэд ${want}$ гэж байгаа.", f"With these two exchanged, the {'row' if nm in names[0] else 'column'} “{nm[1]}” adds up to ${got}$. The table says ${want}$.")
    T = [table(["", *(x[k] for x in names[1]), ("Бүгд", "Total")[k]], [[names[0][i][k], *(f"${x}$" for x in t[i]), f"${rs[i]}$"] for i in (0, 1)] + [[("Бүгд", "Total")[k], *(f"${x}$" for x in cs), f"${sum(rs)}$"]]) for k in (0, 1)]
    offr = [(names[0][i], sum(t[i]), rs[i]) for i in (0, 1) if sum(t[i]) != rs[i]]
    offc = [(names[1][j], t[0][j] + t[1][j], cs[j]) for j in (0, 1, 2) if t[0][j] + t[1][j] != cs[j]]
    say = lambda o, k: ", ".join(f"{('«' + x[0][0] + '»') if k == 0 else ('“' + x[0][1] + '”')} ${x[1]}$ ({('байх ёстой нь', 'should be')[k]} ${x[2]}$)" for x in o)
    lines = (" ".join(s for s in (f"Мөрийн нийлбэр: {say(offr, 0)}." if offr else "Мөрийн нийлбэрүүд таарч байгаа тул хоёр тоо нэг мөрөнд байна.", f"Баганын нийлбэр: {say(offc, 0)}." if offc else "Баганын нийлбэрүүд таарч байгаа тул хоёр тоо нэг баганад байна.")),
             " ".join(s for s in (f"Row totals: {say(offr, 1)}." if offr else "The rows add up correctly, so the two numbers are in one row.", f"Column totals: {say(offc, 1)}." if offc else "The columns add up correctly, so the two numbers are in one column.")))
    x, y = val(good)
    return P(f"Хүснэгтэд сурагчид сургуульдаа яаж ирдгийг бичжээ. Мөр, баганын нийлбэрүүд зөв. Харин бусад зургаан тооны хоёрынх нь байрыг сольж бичжээ.{T[0]}Байр нь солигдсон хоёр тоог бага тооноос нь эхлэн таслалаар зааглаж бичээрэй.", f"The table shows how pupils come to school. The totals of the rows and columns are correct. But two of the other six numbers have been written in each other's place.{T[1]}Write these two numbers, the smaller one first, with a comma between them.",
             txt(good), [(txt(p), "totals-not-checked", fb(p)) for p in wrong],
             (f"{lines[0]} Зөрүү бүр ${y-x}$ тул хоёр тооны ялгавар ${y-x}$. Ялгавар нь ийм бөгөөд бүх нийлбэрийг засах хос нь ${x}$ ба ${y}$.", f"{lines[1]} Each total is off by ${y-x}$, so the two numbers differ by ${y-x}$. The pair with this difference that puts every total right is ${x}$ and ${y}$."),
             ("Мөр, багана бүрийг нэмж, бичсэн нийлбэртэй нь харьцуулаарай.", "Add up every row and column and compare with the total written there."),
             [f"Eq({'+'.join(str(t[c2[0]][c2[1]] if (i, j) == c1 else t[c1[0]][c1[1]] if (i, j) == c2 else t[i][j]) for j in range(3))}, {rs[i]})" for i in (0, 1)] + [f"Eq({'+'.join(str(t[c2[0]][c2[1]] if (i, j) == c1 else t[c1[0]][c1[1]] if (i, j) == c2 else t[i][j]) for i in (0, 1))}, {cs[j]})" for j in range(3)])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Хамаарлын график ба тохирлын шулуун", "Scatter plots and lines of fit"),
          ("Зөрөө нь бодит утгаас шулууны таамагласан утгыг хассан тоо.", "A residual is the actual value minus the value the line predicts."),
          ("Хамаарлын графикийг уншиж, тохирлын шулууныг байгуулж, зөрөөгөөр нь дүгнэх.", "Read scatter plots, build a line of fit and judge it by its residuals."),
          ("Тохирлын шулууны налалт нь $x$ нэг нэгжээр ихсэхэд $y$ хэдээр өөрчлөгдөхийг таамаглана. Шулуунаас дээш цэгийн зөрөө эерэг, доош цэгийнх сөрөг.", "The slope of a line of fit is the predicted change of $y$ when $x$ grows by one. A point above the line has a positive residual, a point below it a negative one."))


def cloud(seed, ra, rb, la, lb):
    """ra points right and above of (4, 50), rb right below, la left above, lb left below."""
    g = random.Random(seed)
    cells = lambda X, Yy: [(x, y) for x in X for y in Yy]
    pick = lambda c, k: g.sample(c, k)
    hi_, lo_, R_, L_ = (60, 70, 80, 90), (20, 30, 40), (5, 6, 7, 8), (1, 2, 3)
    return sorted(pick(cells(R_, hi_), ra) + pick(cells(R_, lo_), rb) + pick(cells(L_, hi_), la) + pick(cells(L_, lo_), lb))


@F_.kind("figure", 1, [("right", 6, 2, 4, 8), ("above", 9, 3, 6, 6), ("both", 8, 4, 2, 6)])
def _(ask, ra, rb, la, lb):
    v = cloud(7, ra, rb, la, lb)
    N = len(v)
    cnt = lambda f: sum(1 for x, y in v if f(x, y))
    if ask == "right":
        top, bot = cnt(lambda x, y: x > 4 and y > 50), cnt(lambda x, y: x > 4)
        st = ("$4$ цагаас олон хичээллэсэн сурагчдын хэдэн хувь нь $50$-аас их оноо авсан бэ?", "What percent of the pupils who studied more than $4$ hours scored more than $50$?")
        base = ("$4$ цагаас олон хичээллэсэн сурагч", "pupils who studied more than $4$ hours")
        o = [(Q(100 * top, N), "of-everyone", ("Бүх сурагчийн тоонд хуваажээ. Асуулт зөвхөн $4$ цагаас олон хичээллэсэн сурагчдын тухай.", "This was divided by the number of all pupils. The question is only about those who studied more than $4$ hours.")),
             (Q(100 * top, ra + la), "other-direction", ("$50$-аас их оноо авсан сурагчдын тоонд хуваажээ. Энэ нь өөр асуулт.", "This was divided by the number of pupils above $50$. That is another question."))]
        what = ("$50$-аас их оноо авсан", "scored more than $50$")
    elif ask == "above":
        top, bot = cnt(lambda x, y: x > 4 and y > 50), cnt(lambda x, y: y > 50)
        st = ("$50$-аас их оноо авсан сурагчдын хэдэн хувь нь $4$ цагаас олон хичээллэсэн бэ?", "What percent of the pupils who scored more than $50$ studied more than $4$ hours?")
        base = ("$50$-аас их оноо авсан сурагч", "pupils who scored more than $50$")
        o = [(Q(100 * top, N), "of-everyone", ("Бүх сурагчийн тоонд хуваажээ. Асуулт зөвхөн $50$-аас их оноо авсан сурагчдын тухай.", "This was divided by the number of all pupils. The question is only about those who scored more than $50$.")),
             (Q(100 * top, ra + rb), "other-direction", ("$4$ цагаас олон хичээллэсэн сурагчдын тоонд хуваажээ. Энэ нь өөр асуулт.", "This was divided by the number of pupils who studied more than $4$ hours. That is another question."))]
        what = ("$4$ цагаас олон хичээллэсэн", "studied more than $4$ hours")
    else:
        top, bot = cnt(lambda x, y: x < 4 and y < 50), N
        st = ("Бүх сурагчийн хэдэн хувь нь $4$ цагаас цөөн хичээллэсэн бөгөөд $50$-аас бага оноо авсан бэ?", "What percent of all the pupils studied less than $4$ hours and scored less than $50$?")
        base = ("бүх сурагч", "pupils in all")
        o = [(Q(100 * top, la + lb), "part-as-whole", ("$4$ цагаас цөөн хичээллэсэн сурагчдын тоонд хуваажээ. Асуулт бүх сурагчийн тухай.", "This was divided by the number who studied less than $4$ hours. The question is about all the pupils.")),
             (Q(100 * top, rb + lb), "part-as-whole", ("$50$-аас бага оноо авсан сурагчдын тоонд хуваажээ. Асуулт бүх сурагчийн тухай.", "This was divided by the number who scored less than $50$. The question is about all the pupils."))]
        what = ("энэ хоёр нөхцөлийг хангана", "meet both conditions")
    r = Q(100 * top, bot)
    o += [(100 - r, "complement", ("Энэ нь үлдсэн сурагчдын хувь.", "That is the percent of the others."))]
    f = two(lambda k: plane(x=(0, 9), y=(10, 100), points=v, data=True, xStep=1, yStep=10, lines=[(0, 50, None, True)], verticals=[dict(x=4, dashed=True)], xLabel=("Хичээллэсэн цаг", "Hours studied")[k], yLabel=("Оноо", "Score")[k]))
    return P(f"Цэг бүр нэг сурагч. Тасархай шулуунууд нь $4$ цаг ба $50$ оноог заана. {st[0]}", f"Each point is one pupil. The dashed lines mark $4$ hours and a score of $50$. {st[1]}",
             pc(r), [(pc(a), t, w) for a, t, w in o],
             (f"Дөрвөн хэсэгт байгаа цэгүүдийг тоолно. Хуваарь нь {base[0]}: ${bot}$. Тэдний ${top}$ нь {what[0]}. ${top} : {bot} = {dec(r/100)}$, энэ нь ${dec(r)}\\%$.", f"Count the points in the four parts. The denominator is the number of {base[1]}: ${bot}$. Of these, ${top}$ {what[1]}. ${top} : {bot} = {dec(r/100)}$, which is ${dec(r)}\\%$."),
             ("Дөрвөн хэсгийн цэгүүдийг тоолж, хоёр чиглэлт хүснэгт болгоорой.", "Count the points in the four parts and make a two-way table of them."),
             [f"Eq(Rational(100*{top}, {bot}), {S(r)})", f"Eq({ra}+{rb}+{la}+{lb}, {N})"], fig=f)


@F_.kind("figure", 2, [(2, (5, 1, 8, 3, 2, 6)), (-1, (11, 6, 14, 9, 12, 7)), (1, (4, 1, 6, 0, 2, 7, 5, 1))])
def _(m, e):
    p = [(i + 1, m * (i + 1) + v) for i, v in enumerate(e)]
    s, h = sorted(e), len(e) // 2
    lo, hi = s[h - 1], s[h]
    assert hi - lo == 2 and all(y > 0 for _, y in p)
    b = lo + 1
    ok = [t for t in range(-30, 40) if sum(y > m * x + t for x, y in p) == h and sum(y < m * x + t for x, y in p) == h]
    assert ok == [b]
    up = lambda t: sum(y > m * x + t for x, y in p)
    dn = lambda t: sum(y < m * x + t for x, y in p)
    fb = lambda t: (f"Ийм шулуунаас дээш ${up(t)}$, доош ${dn(t)}$ цэг байна.", f"This line has ${up(t)}$ points above it and ${dn(t)}$ below.")
    top = max(y for _, y in p) + 1
    name = lin(m, 0) + " + b"
    return P(f"$y = {name}$ шулууныг графикийн цэгүүдийн яг тал нь түүнээс дээш, тал нь доош байхаар татжээ. $b$ нь бүхэл тоо, шулуун дээр нэг ч цэг байхгүй. Шулууны тэгшитгэлийг бичээрэй.", f"The line $y = {name}$ has exactly half of the points of the graph above it and half below it. Here $b$ is an integer and no point lies on the line. Write the equation of the line.",
             Y(m, b), [(Y(m, t), "not-halfway", fb(t)) for t in (hi, lo, s[-1], 0) if t != b],
             (f"Цэг бүрд $b = y {'-' if m > 0 else '+'} {'' if abs(m) == 1 else abs(m)}x$ тоог олбол шулуун тэр цэгийг дайрах $b$ гарна: {lst(e)}. Эрэмбэлбэл {lst(s)}. Голын хоёр нь ${lo}$ ба ${hi}$, тэдний хоорондох бүхэл тоо $b = {b}$.", f"For each point $b = y {'-' if m > 0 else '+'} {'' if abs(m) == 1 else abs(m)}x$ is the value for which the line goes through it: {lst(e)}. In order they are {lst(s)}. The two middle ones are ${lo}$ and ${hi}$, and the integer between them is $b = {b}$."),
             (f"Цэг бүрийг дайрах шулууны $b$-г олоод, тэдгээрийг эрэмбэлээрэй.", "For each point find the $b$ of the line through it, then put these numbers in order."),
             [f"Eq({'+'.join(str(int(y > m * x + b)) for x, y in p)}, {h})", f"Eq({'+'.join(str(int(y < m * x + b)) for x, y in p)}, {h})"],
             fig=plane(x=(0, len(e) + 1), y=(0, top), points=p, data=True, xStep=1, yStep=1, xLabel="x", yLabel="y"))


@F_.kind("figure", 3, [([(1, 4), (2, 9), (3, 5)], [(4, 10), (5, 9), (6, 14)], [(7, 17), (8, 3), (9, 19)], (0, 10), (0, 20)),
                       ([(1, 15), (2, 18), (3, 14)], [(4, 14), (5, 12), (6, 11)], [(7, 9), (8, 1), (9, 10)], (0, 10), (0, 20)),
                       ([(1, 6), (2, 5), (3, 15)], [(5, 8), (6, 7), (7, 9)], [(9, 10), (10, 9), (11, 13)], (0, 12), (0, 16))])
def _(l, mid, r, X, Yr):
    mp = lambda v: (med([a for a, _ in v]), med([b for _, b in v]))
    A_, B_ = mp(l), mp(r)
    sl = lambda p, q_: Q(q_[1] - p[1], q_[0] - p[0])
    m = sl(A_, B_)
    b = A_[1] - m * A_[0]
    m2 = sl(l[1], r[1])
    m3 = sl(l[0], r[2])
    pt = lambda t: f"({rat(t[0])},\\ {rat(t[1])})"
    return P("Тохирлын шулууныг ингэж байгуулна. Хамгийн зүүн талын $3$ цэгийн $x$-ийн медиан ба $y$-ийн медианаар $P$ цэг, хамгийн баруун талын $3$ цэгээс мөн ингэж $Q$ цэг авна. $PQ$ шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", "A line of fit is made like this. The median of the $x$-values and the median of the $y$-values of the $3$ leftmost points give the point $P$. The $3$ rightmost points give the point $Q$ in the same way. Write the equation of the line $PQ$ in the form $y = mx + b$.",
             Y(m, b), [(Y(m2, l[1][1] - m2 * l[1][0]), "middle-point-taken", ("Гурван цэгийн голынхыг нь авчээ. $y$-ийн медианыг $x$-ээс тусад нь олно.", "The middle one of the three points was taken. The median of the $y$-values is found separately from the $x$-values.")),
                       (Y(m3, l[0][1] - m3 * l[0][0]), "end-points-taken", ("Хамгийн захын хоёр цэгийг холбосон байна.", "The first and the last point were joined.")),
                       (Y(m, B_[1]), "b-wrong", ("Налалт зөв. $b$ нь $x = 0$ үеийн өндөр болохоос $Q$ цэгийн өндөр биш.", "The slope is right. But $b$ is the height at $x = 0$, not the height of $Q$."))],
             (f"Зүүн $3$ цэг: $x$-ийн медиан ${rat(A_[0])}$, $y$-ийн медиан ${rat(A_[1])}$, $P{pt(A_)}$. Баруун $3$ цэг: $Q{pt(B_)}$. Налалт $m = \\frac{{{B_[1]} - {A_[1]}}}{{{B_[0]} - {A_[0]}}} = {rat(m)}$, $b = {A_[1]} {'-' if m > 0 else '+'} {rat(abs(m)) + ' ' + chr(92) + 'cdot ' if abs(m) != 1 else ''}{A_[0]} = {rat(b)}$.", f"The $3$ points on the left have median $x$-value ${rat(A_[0])}$ and median $y$-value ${rat(A_[1])}$, so $P{pt(A_)}$. The $3$ on the right give $Q{pt(B_)}$. The slope is $m = \\frac{{{B_[1]} - {A_[1]}}}{{{B_[0]} - {A_[0]}}} = {rat(m)}$ and $b = {A_[1]} {'-' if m > 0 else '+'} {rat(abs(m)) + ' ' + chr(92) + 'cdot ' if abs(m) != 1 else ''}{A_[0]} = {rat(b)}$."),
             ("Гурван $y$ утгыг эрэмбэлээд голынхыг нь аваарай. Энэ нь голын цэгийн $y$ байх албагүй.", "Put the three $y$-values in order and take the middle one. It need not belong to the middle point."),
             [f"Eq({S(m)}*{A_[0]} + {S(b)}, {A_[1]})", f"Eq({S(m)}*{B_[0]} + {S(b)}, {B_[1]})"],
             fig=plane(x=X, y=Yr, points=l + mid + r, data=True, xStep=1, yStep=1, xLabel="x", yLabel="y"))


@F_.kind("figure", 2, [((5, 8, 10, 15, 20), ("15.9", "25.0", "31.2", "44.1", "63.0"), 3), ((10, 14, 20, 25, 30), ("31.6", "44.1", "57.3", "78.4", "94.0"), 2), ((6, 10, 16, 24, 30), ("18.7", "31.5", "50.3", "75.4", "96.4"), 4)])
def _(dia, c, bad):
    pr = [Q("3.14") * x for x in dia]
    ms = [Q(x) for x in c]
    e = [a - b for a, b in zip(ms, pr)]
    assert all(abs(v) < Q(1, 2) for i, v in enumerate(e) if i != bad) and abs(e[bad]) > 1
    r = e[bad]
    other = max((abs(v), v) for i, v in enumerate(e) if i != bad)[1]
    T = [table([a, *(f"${x}$" for x in dia)], [[b, *(f"${x}$" for x in c)]]) for a, b in (("Диаметр, см", "Тойргийн урт, см"), ("Diameter, cm", "Circumference, cm"))]
    return P(f"Таван дугуй таваг, аяганы диаметр ба тойргийн уртыг хэмжжээ.{T[0]}Тойргийн уртыг $C = 3.14d$ шулуунаар таамаглана. Нэг хэмжилт алдаатай: хэмжсэн ба таамагласан уртын ялгаа нь $1$ см-ээс их. Тэр хэмжилтийн зөрөөг (бодит утгаас таамагласныг хасаж) олоорой.", f"The diameter and the circumference of five round plates and cups were measured.{T[1]}The line $C = 3.14d$ predicts the circumference. One measurement is faulty: the measured and the predicted length differ by more than $1$ cm. Find the residual of this measurement (actual minus predicted).",
             d(r), [(d(-r), "residual-sign", ("Тэмдэг эсрэгээрээ байна. Бодит утгаас таамагласныг хасна.", "The sign is the other way round. Take the predicted value away from the actual one.")),
                    (d(pr[bad]), "halfway", ("Энэ нь таамагласан урт.", "That is the predicted length.")),
                    (d(other), "good-row", ("Энэ мөрийн хэмжилт шулуунтай сайн таарч байна.", "That measurement agrees well with the line."))],
             (f"Таамагласан уртууд: {', '.join(d(v) for v in pr)}. Зөвхөн $d = {dia[bad]}$ үед ялгаа $1$ см-ээс их: ${c[bad]} - {dec(pr[bad])} = {dec(r)}$.", f"The predicted lengths are {', '.join(d(v) for v in pr)}. Only for $d = {dia[bad]}$ is the difference more than $1$ cm: ${c[bad]} - {dec(pr[bad])} = {dec(r)}$."),
             ("Диаметр бүрийг $3.14$-өөр үржүүлж, хэмжсэн урттай харьцуулаарай.", "Multiply each diameter by $3.14$ and compare with the measured length."),
             [f"Eq({S(ms[bad])} - Rational(314,100)*{dia[bad]}, {S(r)})"] + [f"Abs({S(v)}) < 1" for i, v in enumerate(e) if i != bad])


@F_.kind("figure", 2, [(5, 40, 2, 70, (30, 90)), (10, 20, 2, 70, (10, 100)), (5, 35, 9, 60, (30, 90))])
def _(m, b, x, y, Yr):
    x0 = Q(y - b, m)
    e = y - (m * x + b)
    assert x0.q == 1 and e != 0
    r = abs(x0 - x)
    less = x < x0
    step = 5 if Yr[1] - Yr[0] <= 60 else 10
    dm, de = ("цөөн", "fewer") if less else ("олон", "more")
    f = two(lambda k: plane(x=(0, 10), y=Yr, lines=[(m, b)], points=[(x, y, "A")], data=True, xStep=1, yStep=step, xLabel=("Хичээллэсэн цаг", "Hours studied")[k], yLabel=("Оноо", "Score")[k]))
    return P(f"Графикт тохирлын шулуун ба Анугийн үр дүн болох $A$ цэг байна. Ану шулууны дагуу яг ийм оноо авах сурагчаас хэдэн цагаар {dm} хичээллэсэн бэ?", f"The graph shows a line of fit and point $A$, the result of Anu. By how many hours did Anu study {de} than a pupil who gets exactly this score according to the line?",
             u(r, "цаг", "hours"), [(u(abs(e), "цаг", "hours"), "vertical-distance", ("Энэ нь оноогоор хэмжсэн босоо зай буюу зөрөөний хэмжээ. Асуулт цагийн тухай.", "That is the vertical distance in points, the size of the residual. The question is about hours.")),
                                    (u(x0, "цаг", "hours"), "halfway", ("Энэ нь шулууны дагуу хэрэгтэй цаг. Ануг хичээллэсэн цагтай харьцуулаарай.", "That is the time the line asks for. Compare it with the time Anu studied.")),
                                    (u(x, "цаг", "hours"), "read-only", ("Энэ нь Ану өөрөө хичээллэсэн цаг.", "That is the time Anu studied."))],
             (f"$A({x},\\ {y})$ цэгээс хэвтээ чиглэлд шулуун хүртэл явна. ${y}$ оноо шулуун дээр $x = {x0}$ үед гарна. Ялгавар $|{x0} - {x}| = {r}$ цаг. Босоо зөрөө ${e}$ оноо, налалт ${m}$ тул ${abs(e)} : {m} = {r}$ гэж бас олж болно.", f"From $A({x},\\ {y})$ go across to the line. The line has the score ${y}$ at $x = {x0}$. The difference is $|{x0} - {x}| = {r}$ hours. The residual is ${e}$ points and the slope is ${m}$, so ${abs(e)} : {m} = {r}$ gives the same."),
             ("$A$ цэгээс дээш доош биш, хажуу тийш шулуун хүртэл хэдэн цаг байна вэ?", "From $A$, how many hours is it to the line going sideways, not up or down?"),
             [f"Eq({m}*{x0} + {b}, {y})", f"Eq(Abs({x0} - {x}), {r})", f"Eq(Rational({abs(e)}, {m}), {r})"], fig=f)


@F_.kind("reverse", 2, [(2, -6, -1), (-4, 8, 1), (-3, 12, -1)])
def _(a, b, r):
    k0 = Q(-b, a)
    less = (a > 0) == (r < 0)  # a k + b has the sign of r
    ok = lambda k: (a * k + b) * r > 0
    assert ok(k0 + (-1 if less else 1)) and not ok(k0 + (1 if less else -1))
    s, o = ("<", ">") if less else (">", "<")
    e = f"({lin(a, b, 'a')})x + 5"
    e2 = lin(a, b, "a")
    return P(f"Хэд хэдэн цэг бүгд $y = {e}$ шулуун дээр байна. Тэдний $x$ координатууд бүгд ялгаатай. Корреляцын коэффициент нь $r = {r}$. $a$ ямар утга авч болох вэ? Тэнцэтгэл биш бичээрэй.", f"Several points all lie on the line $y = {e}$, and their $x$-coordinates are all different. Their correlation coefficient is $r = {r}$. What values can $a$ take? Write an inequality.",
             f"$a {s} {k0}$", [(f"$a {o} {k0}$", "wrong-direction", (f"Ийм $a$-д налалт {'эерэг' if r < 0 else 'сөрөг'} болно.", f"For such $a$ the slope is {'positive' if r < 0 else 'negative'}.")),
                               (f"$a {'le' if less else 'ge'} {k0}$".replace("a ", "a \\", 1), "end-included", (f"$a = {k0}$ бол шулуун хэвтээ, $y$ бүгд тэнцүү болно. Тэгвэл $r$ тодорхойлогдохгүй.", f"For $a = {k0}$ the line is level and all $y$ are equal. Then $r$ is not defined.")),
                               (f"$a = {k0}$", "zero-slope", ("Энэ үед налалт $0$ болно.", "Then the slope is $0$."))],
             (f"Бүх цэг нэг шулуун дээр байх үед $r = {r}$ нь налалт {'сөрөг' if r < 0 else 'эерэг'} гэсэн үг. ${e2} {'<' if r < 0 else '>'} 0$" + (f", ${rat(a)}a {'<' if r < 0 else '>'} {-b}$" + (". Сөрөг тоонд хуваахад тэмдэг эргэнэ: " if a < 0 else ", ")) + f"$a {s} {k0}$.",
              f"When all points are on one line, $r = {r}$ means that the slope is {'negative' if r < 0 else 'positive'}. ${e2} {'<' if r < 0 else '>'} 0$" + (f", ${rat(a)}a {'<' if r < 0 else '>'} {-b}$" + (". Dividing by a negative number turns the sign round: " if a < 0 else ", so ")) + f"$a {s} {k0}$."),
             ("Цэгүүд яг нэг шулуун дээр байвал $r$ нь $1$ эсвэл $-1$. Аль нь болохыг юу шийдэх вэ?", "If the points lie exactly on one line, $r$ is $1$ or $-1$. What decides between them?"),
             [f"Eq({a}*{k0} + {b}, 0)", f"({a}*({k0 + (-1 if less else 1)}) + {b})*({r}) > 0", f"({a}*({k0 + (1 if less else -1)}) + {b})*({r}) < 0"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдаа ба дүгнэлт", "Mistakes and conclusions"),
         ("Тоо зөв байсан ч дүгнэлт буруу байж болно. Нэгж, хуваарь, тооцооны мөр бүрийг шалгана.", "The numbers can be right and the conclusion still wrong. Check the unit, the denominator and each line of the working."),
         ("Статистик дүгнэлтийн алдааг олж засах, хамаарлыг шалтгаанаас ялгах.", "Find and mend mistakes in statistical conclusions and tell an association from a cause."),
         ("Дүгнэлт бүрд асууна: хуваарь зөв үү, нэгж таарч байна уу, өгөгдлийн мужид байна уу, өөр шалтгаан байж болох уу?", "Ask of every conclusion: is the denominator right, do the units agree, are we inside the data, could there be another cause?"))


@G.kind("find-the-mistake", 2, [("start", 2, 6, 84, 100), ("other", 2, 7, 50, 75), ("zero", 2, 8, 100, 130)])
def _(ask, ha, hb, a, b):
    one = Q(b - a, hb - ha)
    s = a - one * ha
    assert one.q == 1 and s > 0 and s == b - one * hb
    look = Q(hb, ha)
    f = grid(7, hb + 1, [(rect(1, 0, 2, ha), True), (rect(4, 0, 2, hb), True)], [(2, ha + .45, f"A: {a}"), (5, hb + .45, "B" if ask == "other" else f"B: {b}")], height=170)
    st = (f"Зурагт $A$, $B$ хоёр номын санд нэг өдөр ирсэн хүний тоог баганаар дүрсэлжээ. Нэг нүд ижил тооны хүнийг заана. Бат баганын өндрийг хараад «$B$ номын санд $A$ номын сангаас ${dec(look)}$ дахин олон хүн иржээ» гэв. Энэ буруу, учир нь босоо тэнхлэг $0$-ээс эхлээгүй.",
          f"The picture shows with bars how many people came to two libraries, $A$ and $B$, on one day. Every small square stands for the same number of people. Bat looks at the heights and says, “${dec(look)}$ times as many people came to $B$ as to $A$.” This is wrong, because the vertical axis does not start at $0$.")
    unit = (f"Хоёр баганын өндрийн ялгавар ${hb} - {ha} = {hb-ha}$ нүд, хүний тооных ${b} - {a} = {b-a}$. Нэг нүд ${b-a} : {hb-ha} = {one}$ хүн.", f"The bars differ by ${hb} - {ha} = {hb-ha}$ squares and the numbers by ${b} - {a} = {b-a}$. So one square stands for ${b-a} : {hb-ha} = {one}$ people.")
    if ask == "start":
        return P(f"{st[0]} Тэнхлэг ямар тооноос эхэлсэн бэ?", f"{st[1]} At what number does the axis start?",
                 n(s), [(n(one), "halfway", ("Энэ нь нэг нүдний заах хүний тоо.", "That is the number of people one square stands for.")), (n(a - one), "one-square-only", (f"$A$ багана ${ha}$ нүд өндөр. Баганын бүх нүдийг хасна.", f"Bar $A$ is ${ha}$ squares high. Take away every square of the bar.")),
                        (n(b - a), "difference", ("Энэ нь хоёр номын санд ирсэн хүний тооны ялгавар.", "That is the difference of the two numbers of people."))],
                 (f"{unit[0]} $A$ багана ${ha}$ нүд буюу ${ha*one}$ хүн тул тэнхлэг ${a} - {ha*one} = {s}$ тооноос эхэлсэн. Шалгавал ${s} + {hb} \\cdot {one} = {b}$.", f"{unit[1]} Bar $A$ is ${ha}$ squares, that is ${ha*one}$ people, so the axis starts at ${a} - {ha*one} = {s}$. Check: ${s} + {hb} \\cdot {one} = {b}$."),
                 ("Эхлээд нэг нүд хэдэн хүнийг заахыг олоорой.", "Find first how many people one square stands for."), [f"Eq({s} + {ha}*{one}, {a})", f"Eq({s} + {hb}*{one}, {b})"], fig=f)
    if ask == "other":
        return P(f"{st[0]} Тэнхлэг ${s}$ гэсэн тооноос эхэлжээ. $B$ номын санд үнэндээ хэдэн хүн ирсэн бэ?", f"{st[1]} The axis starts at ${s}$. How many people really came to library $B$?",
                 n(b), [(n(a * look), "heights-compared", ("Баганын өндрийн харьцаагаар бодсон нь Батын алдаа мөн.", "This uses the ratio of the heights, which is exactly Bat's mistake.")), (n(one * hb), "start-forgotten", (f"Тэнхлэг $0$-ээс биш, ${s}$ гэсэн тооноос эхэлснийг орхижээ.", f"It was forgotten that the axis starts at ${s}$, not at $0$.")),
                        (n(a + hb - ha), "square-as-one", (f"Нэг нүдийг $1$ хүн гэж үзжээ. Нэг нүд ${one}$ хүнийг заана.", f"One square was taken as $1$ person. It stands for ${one}$ people."))],
                 (f"$A$ багана ${ha}$ нүд бөгөөд ${a} - {s} = {a-s}$ хүнийг заана. Нэг нүд ${a-s} : {ha} = {one}$ хүн. $B$ багана ${hb}$ нүд тул ${s} + {hb} \\cdot {one} = {b}$ хүн.", f"Bar $A$ is ${ha}$ squares high and shows ${a} - {s} = {a-s}$ people above the start. One square is ${a-s} : {ha} = {one}$ people. Bar $B$ is ${hb}$ squares high, so it shows ${s} + {hb} \\cdot {one} = {b}$ people."),
                 (f"$A$ баганын нүднүүд ${s}$ дээр хэдэн хүн нэмж байна вэ?", f"How many people do the squares of bar $A$ add to ${s}$?"), [f"Eq({s} + {ha}*{one}, {a})", f"Eq({s} + {hb}*{one}, {b})"], fig=f)
    full = Q(a) / one
    assert full.q == 1
    return P(f"{st[0]} Нэг нүдний заах тоог хэвээр үлдээж, тэнхлэгийг $0$-ээс эхлүүлбэл $A$ багана хэдэн нүд өндөр болох вэ?", f"{st[1]} The axis is now started at $0$, and a square goes on standing for the same number of people. How many squares high will bar $A$ be?",
             n(full), [(n(full - ha), "drawn-part-forgotten", (f"Зурагт байгаа ${ha}$ нүдийг нэмээгүй байна.", f"The ${ha}$ squares already in the picture were not added.")), (n(Q(b) / one), "other-bar", ("Энэ нь $B$ баганын өндөр болно.", "That will be the height of bar $B$.")),
                       (n(one), "halfway", ("Энэ нь нэг нүдний заах хүний тоо.", "That is the number of people one square stands for."))],
             (f"{unit[0]} $A$ номын санд ${a}$ хүн ирсэн тул багана ${a} : {one} = {full}$ нүд болно. $B$ багана ${b} : {one} = {rat(Q(b)/one)}$ нүд болох тул өндөр нь ердөө ${dec(Q(b, a))}$ дахин их.", f"{unit[1]} As ${a}$ people came to library $A$, its bar will be ${a} : {one} = {full}$ squares high. Bar $B$ will be ${b} : {one} = {rat(Q(b)/one)}$ squares, only ${dec(Q(b, a))}$ times as high."),
             ("Эхлээд нэг нүд хэдэн хүнийг заахыг олоорой.", "Find first how many people one square stands for."), [f"Eq({hb-ha}*{one}, {b-a})", f"Eq({full}*{one}, {a})"], fig=f)


@G.kind("find-the-mistake", 1, [("0.5", 20, "1.5"), ("0.4", 30, "2.5"), ("0.25", 40, 2)])
def _(m, b, h):
    m, h = Q(m), Q(h)
    mi = 60 * h
    r, w = m * mi + b, m * h + b
    return P(f"Хичээллэсэн хугацаа $x$ (минут) ба оноо $y$-ийн тохирлын шулуун $y = {dec(m)}x + {b}$. ${dec(h)}$ цаг хичээллэсэн сурагчийн оноог Бат $y = {dec(m)} \\cdot {dec(h)} + {b} = {dec(w)}$ гэж таамаглав. Алдааг нь засаж, зөв таамаглалыг олоорой.", f"The line of fit for the time studied $x$ (in minutes) and the score $y$ is $y = {dec(m)}x + {b}$. For a pupil who studied ${dec(h)}$ hours Bat predicted $y = {dec(m)} \\cdot {dec(h)} + {b} = {dec(w)}$. Correct his mistake and find the right prediction.",
             d(r), [(d(m * h * 100 + b), "hundred-minutes", ("$1$ цагийг $100$ минут гэж бодсон байна.", "One hour was taken as $100$ minutes.")),
                    (d(m * mi), "start-ignored", (f"${b}$-г нэмээгүй байна.", f"The ${b}$ was not added.")),
                    (d(mi + b), "slope-ignored", (f"Минутыг ${dec(m)}$ коэффициентоор үржүүлээгүй байна.", f"The minutes were not multiplied by the coefficient ${dec(m)}$."))],
             (f"$x$ минутаар хэмжигдэнэ: ${dec(h)} \\cdot 60 = {dec(mi)}$. $y = {dec(m)} \\cdot {dec(mi)} + {b} = {dec(r)}$.", f"$x$ is measured in minutes: ${dec(h)} \\cdot 60 = {dec(mi)}$. $y = {dec(m)} \\cdot {dec(mi)} + {b} = {dec(r)}$."),
             ("$x$ ямар нэгжтэй вэ?", "What is the unit of $x$?"), [f"Eq({S(m)}*{S(h)}*60 + {b}, {S(r)})"])


@G.kind("find-the-mistake", 3, [([(4, "3.5"), (3, "2.7"), (6, "4.4"), (5, "3.6")], 3), ([(7, "3.8"), (6, "2.7"), (3, "4.3"), (5, "1.8")], 1), ([(3, "2.3"), (6, "1.8"), (8, "2.5"), (9, "2.5")], 4)])
def _(g, bad):
    def total(k, m):
        t = [s for s in range(0, 100) if abs(Q(s, k) - Q(m)) < Q(1, 20)]
        assert all(abs(Q(s, k) - Q(m)) != Q(1, 20) for s in range(100))
        return t
    tt = [total(*x) for x in g]
    assert [i + 1 for i, t in enumerate(tt) if not t] == [bad] and all(len(t) <= 1 for t in tt)
    k, m = g[bad - 1]
    s0 = int(Q(m) * k)
    lo, hi = Q(s0, k), Q(s0 + 1, k)
    T = [table(h, [[f"${i+1}$", f"${a}$", f"${b}$"] for i, (a, b) in enumerate(g)]) for h in (["№", "Хүүхдийн тоо", "Номын тооны дундаж"], ["No.", "Children", "Mean number of books"])]
    r1 = lambda v: dec(Q(sp.floor(v * 10 + Q(1, 2)), 10))
    return P(f"Дөрвөн бүлгийн хүүхэд бүрээс хэдэн ном уншсаныг асуужээ. Дунджийг аравны орон хүртэл тоймлов.{T[0]}Нэг бүлгийн дундаж ийм байх боломжгүй. Тэр мөрийн дугаарыг бичээрэй.", f"Every child of four groups was asked how many books they had read. The means are rounded to one decimal place.{T[1]}In one group the mean cannot be like this. Write the number of that row.",
             n(bad), [(n(i + 1), "possible-row", (f"Энэ боломжтой: ${a}$ хүүхэд нийт ${tt[i][0]}$ ном уншвал дундаж ойролцоогоор ${b}$ болно.", f"This is possible: if ${a}$ children read ${tt[i][0]}$ books in all, the mean is about ${b}$.")) for i, (a, b) in enumerate(g) if i + 1 != bad],
             (f"Номын нийт тоо бүхэл байна. ${bad}$ дугаартай мөрөнд ${m} \\cdot {k} = {dec(Q(m)*k)}$. Хамгийн ойрын бүхэл нийлбэрүүд ${s0}$ ба ${s0+1}$: ${s0} : {k} \\approx {r1(lo)}$, ${s0+1} : {k} \\approx {r1(hi)}$. Аль нь ч ${m}$ биш.", f"The number of books in all is whole. In row ${bad}$, ${m} \\cdot {k} = {dec(Q(m)*k)}$. The nearest whole totals are ${s0}$ and ${s0+1}$: ${s0} : {k} \\approx {r1(lo)}$ and ${s0+1} : {k} \\approx {r1(hi)}$. Neither is ${m}$."),
             ("Дундаж ба хүүхдийн тооны үржвэрт ойрхон бүхэл тоонуудыг туршиж үзээрэй.", "Try the whole numbers that are close to the mean times the number of children."),
             [f"Abs(Rational({s0}, {k}) - {S(m)}) > Rational(1,20)", f"Abs(Rational({s0+1}, {k}) - {S(m)}) > Rational(1,20)"] + [f"Abs(Rational({tt[i][0]}, {a}) - {S(b)}) < Rational(1,20)" for i, (a, b) in enumerate(g) if i + 1 != bad])


OUTL = [((12, 7, 30, 10, 14, 9, 11, 15), 2, (10, 15), None, None), ((20, 26, 22, 41, 24, 28, 18, 30), 5, None, None, "41"), ((16, 5, 19, 13, 27, 11, 17, 14), 4, None, (6, 24), "5, 27")]


@G.kind("find-the-mistake", 3, [0, 1, 2])
def _(i):
    v, bad, wq, wf, wo = OUTL[i]
    s = sorted(v)
    q1, q3 = quart(v)
    a, b = wq or (q1, q3)
    k = q3 - q1
    k2 = b - a
    fl, fh = wf or (a - Q(3, 2) * k2, b + Q(3, 2) * k2)
    tl, th = q1 - Q(3, 2) * k, q3 + Q(3, 2) * k
    out = [x for x in s if x < fl or x > fh]
    true = [x for x in s if x < tl or x > th]
    if bad == 5:
        assert out == [] and true == [] and 41 == th
        shown = [41]
    else:
        shown = out
    if bad == 4:
        assert (wf == (q1 - k, q3 + k)) and shown == [5, 27] and true == []
    if bad == 2:
        assert shown == true == [30] and (s[2], s[6]) == wq
    J = ",\\ ".join
    rows = [(("Эрэмбэлэх", "Put in order"), None), (("Квартилууд", "Quartiles"), f"$Q_1 = {dec(a)},\\ Q_3 = {dec(b)}$"), (("КХД", "IQR"), f"${dec(k2)}$"), (("Хилүүд", "Fences"), f"${dec(fl)},\\ {dec(fh)}$"), (("Онцгой утга", "Outliers"), f"${J(map(str, shown))}$")]
    order = f"${J(map(str, s[:4]))},$ ${J(map(str, s[4:]))}$"
    T = [table(h, [[f"${j+1}$", r[0][t], r[1] or order] for j, r in enumerate(rows)]) for t, h in enumerate((["Мөр", "Алхам", "Сараагийн бичсэн"], ["Line", "Step", "What Saraa wrote"]))]
    why = {2: (f"Эхний хагас нь {lst(s[:4])}, түүний медиан $Q_1 = \\frac{{{s[1]} + {s[2]}}}{{2}} = {dec(q1)}$. Мөн $Q_3 = \\frac{{{s[5]} + {s[6]}}}{{2}} = {dec(q3)}$. Сараа голын хоёр утгын дунджийг авалгүй их утгыг нь бичжээ. Анхны буруу мөр $2$.", f"The lower half is {lst(s[:4])}, and its median is $Q_1 = \\frac{{{s[1]} + {s[2]}}}{{2}} = {dec(q1)}$. In the same way $Q_3 = \\frac{{{s[5]} + {s[6]}}}{{2}} = {dec(q3)}$. Saraa wrote the larger of the two middle values instead of their mean. The first wrong line is $2$."),
           5: (f"Эхний дөрвөн мөр зөв: дээд хил ${dec(th)}$. Онцгой утга хилээс цааш байх ёстой, харин $41$ яг хил дээр байна. Иймд онцгой утга байхгүй, анхны буруу мөр $5$.", f"The first four lines are right, and the upper fence is ${dec(th)}$. An outlier must lie beyond a fence, but $41$ is exactly on it. So there is no outlier, and the first wrong line is $5$."),
           4: (f"Хилийг КХД-ын $1.5$ дахинаар хэмжинэ: ${dec(q1)} - 1.5 \\cdot {dec(k)} = {dec(tl)}$, ${dec(q3)} + 1.5 \\cdot {dec(k)} = {dec(th)}$. Сараа $1.5$-ээр үржүүлээгүй. Анхны буруу мөр $4$.", f"The fences are $1.5$ IQRs away: ${dec(q1)} - 1.5 \\cdot {dec(k)} = {dec(tl)}$ and ${dec(q3)} + 1.5 \\cdot {dec(k)} = {dec(th)}$. Saraa did not multiply by $1.5$. The first wrong line is $4$.")}[bad]
    fb = {1: ("Эрэмбэ зөв, бүх утга орсон.", "The order is right and every value is there."),
          2: ("Хоёр хагасын голын хоёр утгын дунджийг шалгаарай. Энэ мөр зөв.", "Check the mean of the two middle values of each half. This line is right."),
          3: ("КХД нь өмнөх мөрийн квартилуудаас зөв бодогдсон.", "The IQR follows correctly from the quartiles in the line before."),
          4: ("Энэ мөр өмнөх мөрүүдийн тооноос зөв бодогдсон.", "This line follows correctly from the lines before it."),
          5: ("Энэ мөр өмнөх мөрийн хилүүдээс зөв гарсан. Алдаа үүнээс өмнө гарсан.", "This line follows correctly from the fences above it. The mistake was made earlier.")}
    return P(f"Сараа {lst(v)} өгөгдлийн онцгой утгыг $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр хайжээ. {QR[0]}{T[0]}Анхны буруу мөрийн дугаарыг бичээрэй.", f"Saraa looked for the outliers of {lst(v)} with the $1.5 \\cdot (Q_3 - Q_1)$ rule. {QR[1]}{T[1]}Write the number of the first wrong line.",
             n(bad), [(n(j), "other-line", fb[j]) for j in ((5, 4, 3, 1, 2) if bad == 2 else (2, 3, 4, 5, 1)) if j != bad],
             why, ("Мөр бүрийг өмнөх мөрөөс нь дахин бодоорой.", "Work out each line again from the line before it."),
             [f"Eq({S(q1)}, Rational({s[1]+s[2]}, 2))", f"Eq({S(q3)}, Rational({s[5]+s[6]}, 2))", f"Eq({S(tl)}, {S(q1)} - Rational(3,2)*({S(q3)}-{S(q1)}))"] + ([f"Ne({S(a)}, {S(q1)})"] if bad == 2 else [f"Ne({S(fl)}, {S(tl)})"] if bad == 4 else [f"Eq({S(th)}, 41)"]))


SELF = ("Бүлгүүд өөр шалтгаанаар ч ялгаатай байж болно. Хэн аль бүлэгт орохыг санамсаргүйгээр тогтоогоогүй.", "The groups can differ for other reasons as well. It was not decided at random who is in which group.")
OPIN = ("Энэ нь хүмүүсийн санаа бодол, хэмжилт биш.", "Those are opinions, not measurements.")
CORR = ("Хамт өөрчлөгдөж байгаа нь шалтгаан гэдгийг харуулахгүй. Гуравдагч хүчин зүйл байж болно.", "Changing together does not show a cause. There can be a third factor behind both.")
STUDY = [
    (("Хөгжимтэй хичээллэх нь үг цээжлэхэд сайнаар нөлөөлдөг үү?", "Does learning with music help one to learn words by heart?"), 2, [
        (("Хөгжимтэй хичээллэдэг ба хөгжимгүй хичээллэдэг сурагчдын дүнг харьцуулах", "Compare the marks of pupils who usually learn with music and those who do not"), SELF),
        (("$60$ сурагчийг санамсаргүйгээр хоёр хувааж, нэг хэсгийг нь хөгжимтэй, нөгөөг нь хөгжимгүй цээжлүүлэх", "Split $60$ pupils at random and let one half learn with music and the other half without"), None),
        (("Сурагчдаас хөгжим тусалдаг эсэхийг асуух", "Ask pupils whether music helps them"), OPIN),
        (("Хөгжмийн сургууль ба энгийн сургуулийн дүнг харьцуулах", "Compare the marks of a music school and an ordinary school"), SELF)]),
    (("Шинэ бордоо ургамлыг өндөр ургуулдаг уу?", "Does a new fertiliser make plants grow taller?"), 4, [
        (("Бордоо хэрэглэдэг ба хэрэглэдэггүй айлын ургамлыг харьцуулах", "Compare the plants of families who use it and families who do not"), SELF),
        (("Он бүрийн бордооны хэмжээ ба ургацын хамаарлын график зурах", "Draw a scatter plot of fertiliser sold and harvest, year by year"), CORR),
        (("Тариаланчдаас бордоо сайн эсэхийг асуух", "Ask farmers whether the fertiliser is good"), OPIN),
        (("$40$ ижил саванд ургамал тарьж, санамсаргүйгээр талыг нь бордох", "Plant $40$ equal pots and feed half of them, taken at random"), None)]),
    (("Өглөөний дасгал анхаарал төвлөрөлтийг сайжруулдаг уу?", "Does morning exercise improve attention?"), 1, [
        (("$80$ сурагчийг санамсаргүйгээр хоёр хувааж, зөвхөн нэг хэсгийг нь өглөө бүр дасгал хийлгэх", "Split $80$ pupils at random and let only one half do exercise every morning"), None),
        (("Дасгалд өөрсдөө дуртай ирдэг сурагчдыг бусадтай харьцуулах", "Compare the pupils who come to exercise of their own accord with the others"), SELF),
        (("Дасгал хийсэн цаг ба анхаарлын сорилын онооны хамаарлыг $300$ хүнээс олох", "Find the correlation between hours of exercise and attention scores of $300$ people"), CORR),
        (("Багш нараас дасгал тустай эсэхийг асуух", "Ask teachers whether exercise helps"), OPIN)]),
]


@G.kind("recall", 2, [0, 1, 2])
def _(i):
    (qm, qe), good, rows = STUDY[i]
    T = [table(h, [[f"${j+1}$", r[0][k]] for j, r in enumerate(rows)]) for k, h in enumerate((["№", "Судалгаа"], ["No.", "Study"]))]
    return P(f"«{qm}» гэдгийг мэдэхийн тулд дөрвөн судалгаа санал болгожээ.{T[0]}Зөвхөн нэг судалгаа шалтгааныг харуулж чадна. Дугаарыг нь бичээрэй.", f"Four studies are proposed to answer the question “{qe}”{T[1]}Only one of them can show a cause. Write its number.",
             n(good), [(n(j + 1), "no-control", r[1]) for j, r in enumerate(rows) if r[1]],
             (f"${good}$ дугаартай нь хяналттай туршилт. Санамсаргүйгээр хуваасан хоёр бүлэг бусад бүх талаараа ойролцоо байх тул гарсан ялгааг туршсан зүйлээр тайлбарлаж болно. Бусад нь зөвхөн хамаарал эсвэл санаа бодол харуулна.", f"Number ${good}$ is a controlled experiment. Two groups made at random are alike in everything else, so a difference can be put down to the thing that was tried. The others show only an association or an opinion."),
             ("Аль судалгаанд хоёр бүлэг зөвхөн нэг зүйлээрээ ялгаатай байх вэ?", "In what study do the two groups differ in one thing only?"), None)


@G.kind("find-the-mistake", 3, [("y", [(1, 3), (2, 5), (3, 4), (4, 6), (5, 8), (6, 7), (7, 9)], 1, (5, 8)), ("y", [(1, 2), (2, 4), (3, 3), (4, 6), (5, 5), (7, 10)], 2, (2, 4)), ("x", [(1, 10), (2, 8), (3, 9), (5, 7), (6, 8), (8, 6)], 2, (3, 9))])
def _(ax, p, more, hid):
    i = "xy".index(ax)
    N = len(p) + more
    M = Q(sum(t[i] for t in p) + more * hid[i], N)
    ok = [t for t in p if Q(sum(z[i] for z in p) + more * t[i], N) == M]
    assert ok == [hid]
    vis = sum(t[i] for t in p)
    mw = {2: ("хоёр", "two"), 3: ("гурван", "three")}[more + 1]
    lab = (("Хичээллэсэн цаг", "Hours studied"), ("Оноо", "Score")) if ax == "y" else (("Утсаа барьсан цаг", "Hours on the phone"), ("Унтсан цаг", "Hours of sleep"))
    what = (f"${N}$ сурагчийн онооны дундаж ${dec(M)}$ байв.", f"The mean score of the ${N}$ pupils was ${dec(M)}$.") if ax == "y" else (f"${N}$ сурагчийн утсаа барьсан цагийн дундаж ${dec(M)}$ байв.", f"The mean time the ${N}$ pupils spent on the phone was ${dec(M)}$ hours.")
    fb = lambda t: (f"Энэ цэг давхцсан бол ${N}$ сурагчийн дундаж ${dec(Q(vis + more * t[i], N))}$ болох байсан.", f"If this were the shared point, the mean of the ${N}$ pupils would be ${dec(Q(vis + more * t[i], N))}$.")
    others = [t for t in sorted(p, key=lambda t: abs(t[i] - hid[i])) if t != hid]
    seen, w = {hid[i]}, []
    for t in others:
        if t[i] not in seen:
            seen.add(t[i])
            w.append(t)
    one = more == 1
    f = two(lambda k: plane(x=(0, 9), y=(0, 11), points=p, data=True, xStep=1, yStep=1, xLabel=lab[0][k], yLabel=lab[1][k]))
    return P(f"Дорж хамаарлын графикт ${len(p)}$ цэг байгааг хараад «${len(p)}$ сурагч оролцжээ» гэв. Үнэндээ ${N}$ сурагч оролцсон, {mw[0]} сурагчийн цэг яг давхцсан байна. {what[0]} Давхцсан цэгийн координатыг бичээрэй.", f"Dorj sees ${len(p)}$ points on the scatter plot and says, “${len(p)}$ pupils took part.” In fact there were ${N}$ pupils, and the points of {mw[1]} of them are in exactly the same place. {what[1]} Write the coordinates of the shared point.",
             pair(*hid), [(pair(*t), "mean-not-used", fb(t)) for t in w[:4]],
             (f"${N}$ сурагчийн нийлбэр ${N} \\cdot {dec(M)} = {N*M}$. Харагдаж байгаа ${len(p)}$ цэгийн ${ax}$-ийн нийлбэр {vis_text(p, i)}. Дутуу ${N*M} - {vis} = {N*M-vis}$ нь далд үлдсэн {'нэг сурагчийнх' if one else 'хоёр сурагчийнх'}" + ("" if one else f", тус бүр ${hid[i]}$") + f". ${ax} = {hid[i]}$ байх цэг зөвхөн {pair(*hid)}.".replace("..", "."),
              f"The ${N}$ pupils together have ${N} \\cdot {dec(M)} = {N*M}$. The ${ax}$-values of the ${len(p)}$ points one can see add up to {vis_text(p, i)}. The missing ${N*M} - {vis} = {N*M-vis}$ belong to the {'one hidden pupil' if one else 'two hidden pupils'}" + ("" if one else f", ${hid[i]}$ each") + f". The only point with ${ax} = {hid[i]}$ is {pair(*hid)}."),
             (f"${N}$ сурагчийн нийлбэрийг дунджаас нь олоод, графикт харагдаж байгаа цэгүүдийн нийлбэртэй харьцуулаарай.", f"Find the total of the ${N}$ pupils from the mean and compare it with the total of the points you see."),
             [f"Eq({vis} + {more}*{hid[i]}, {N}*{S(M)})", f"Eq({'+'.join(str(t[i]) for t in p)}, {vis})"], fig=f)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Өгөгдөл, шулуун, тэнцэтгэл биш, хүснэгтийг нэг бодлогод хослуулна.", "Data, lines, inequalities and tables meet in one problem."),
         ("График, хүснэгтээс уншсан мэдээллээр шийдвэр гаргаж, хариугаа шалгах.", "Decide from what a graph or a table tells and test the answer."),
         ("Эхлээд юуг тоолох, юуг тэгшитгэлээр олохыг ялгана. Бүхэл тоо шаардсан бол хажуугийн тоог нь бас шалгана.", "First sort out what has to be counted and what comes from an equation. If a whole number is asked, test its neighbours too."))


@H.kind("figure", 3, [([(0, 0), (4, 8), (10, 5)], 6), ([(0, 3), (3, 12), (8, 7)], 9), ([(0, 10), (4, 2), (10, 5)], 4)])
def _(p, L):
    T = p[-1][0]

    def above(v):
        s = Q(0)
        for (a, b), (c, e) in zip(p, p[1:]):
            if b >= v and e >= v:
                s += c - a
            elif (b - v) * (e - v) < 0:
                x = a + Q((v - b) * (c - a), e - b)
                s += (c - x) if e > v else (x - a)
        return s
    assert above(L) == Q(T, 2) and above(L - 1) > Q(T, 2) > above(L + 1)
    ys = [y for _, y in p]
    cross = [a + Q((L - b) * (c - a), e - b) for (a, b), (c, e) in zip(p, p[1:]) if (b - L) * (e - L) < 0]
    peak = p[1][1] > p[0][1]
    midr = Q(max(ys) + min(ys), 2)
    ends = Q(ys[0] + ys[2], 2)
    s1, s2 = Q(p[1][1] - p[0][1], p[1][0]), Q(p[2][1] - p[1][1], T - p[1][0])
    fr = lambda s: rat(abs(s))
    mt = Q(ys[1]) + s2 * (Q(T, 2) - p[1][0])
    f = two(lambda k: plane(x=(0, T), y=(0, max(ys) + 1), paths=[p], data=True, xStep=1, yStep=1, xLabel=("Цаг", "Hours")[k], yLabel="°C"))
    M = p[1][1]
    w1, w2 = Q(M - L) / s1, Q(M - L) / s2
    where = ("дээш", "above") if peak else ("доош", "below")
    a1, a2 = abs(w1), abs(w2)
    unit1 = 1 / abs(s1)
    unit2 = 1 / abs(s2)
    dv = "M - L" if peak else "L - M"
    return P(f"Графикт ${T}$ цагийн туршид температур яаж өөрчлөгдсөнийг үзүүлэв. Хугацааны яг талд нь температур $L$ градусаас дээш, талд нь доош байсан. $L$-ийг олоорой.", f"The graph shows how the temperature changed during ${T}$ hours. For exactly half of the time it was above $L$ degrees, and for half of the time below. Find $L$.",
             n(L), [(d(midr), "midpoint-of-range", (f"Энэ нь хамгийн их ба бага температурын гол. Температур үүнээс дээш ${rat(above(midr))}$ цаг байсан.", f"That is halfway between the highest and the lowest temperature. It was above this for ${rat(above(midr))}$ hours.")),
                    (d(ends), "mean-of-ends", ("Энэ нь эхний ба сүүлийн температурын дундаж.", "That is the mean of the first and the last temperature.")),
                    (d(mt), "halfway-in-time", ("Энэ нь хугацааны голын температур.", "That is the temperature at the middle of the time.")) if (mt * 1000).q == 1 else (n(M), "turning-point", ("Энэ нь эргэлтийн цэгийн температур.", "That is the temperature at the turning point.")),
                    (n(M), "turning-point", ("Энэ нь эргэлтийн цэгийн температур.", "That is the temperature at the turning point."))],
             (f"Температур $1$ градусаар өөрчлөгдөхөд эхний хэсэгт ${rat(unit1)}$ цаг, хоёр дахь хэсэгт ${rat(unit2)}$ цаг ордог. Эргэлтийн цэгийн температур ${M}$. $L$-ээс {where[0]} байсан хугацаа $({rat(unit1)} + {rat(unit2)}) \\cdot {f'({M} - L)' if peak else f'(L - {M})'} = {rat(Q(T, 2))}$. Эндээс $L = {L}$.", f"A change of $1$ degree takes ${rat(unit1)}$ hours in the first part and ${rat(unit2)}$ hours in the second. The temperature at the turning point is ${M}$. The time {where[1]} $L$ is $({rat(unit1)} + {rat(unit2)}) \\cdot {f'({M} - L)' if peak else f'(L - {M})'} = {rat(Q(T, 2))}$. This gives $L = {L}$."),
             (f"$L$ өндөрт хэвтээ шугам татаад, түүнээс дээш байсан хугацааг хэмжээрэй. Энэ нь ${rat(Q(T, 2))}$ цаг байх ёстой.", f"Draw a level line at height $L$ and measure the time above it. It must be ${rat(Q(T, 2))}$ hours."),
             [f"Eq({S(unit1)}*Abs({M}-{L}) + {S(unit2)}*Abs({M}-{L}), Rational({T}, 2))"], fig=f)


@H.kind("figure", 3, [(200, 3000, 50, {15: 1, 17: 2, 18: 1, 20: 2, 21: 3, 22: 1, 24: 2}, "II"), (150, 1800, 30, {11: 2, 12: 1, 14: 3, 15: 1, 16: 2, 18: 1, 19: 1}, "I"), (180, 2400, 30, {12: 1, 13: 2, 15: 1, 16: 3, 17: 1, 19: 3, 20: 1}, "II")])
def _(a, f0, b, cnt, ask):
    k = Q(f0, a - b)
    assert k.q == 1 and k in cnt
    up, eq, dn = sum(c for x, c in cnt.items() if x > k), cnt[int(k)], sum(c for x, c in cnt.items() if x < k)
    r, o = (up, dn) if ask == "II" else (dn, up)
    assert r == sum(c for x, c in cnt.items() if (f0 + b * x < a * x) == (ask == "II") and f0 + b * x != a * x)
    s = ">" if ask == "II" else "<"
    return P(f"Хэвлэх газрын $\\text{{I}}$ үнэ: хуудас бүр ${a}$ ₮. $\\text{{II}}$ үнэ: долоо хоног бүр ${big(f0)}$ ₮, дээр нь хуудас бүр ${b}$ ₮. Цэгэн диаграмм нь Номинийн долоо хоног бүрд хэвлэсэн хуудсыг үзүүлнэ. Хэдэн долоо хоногт $\\text{{{ask}}}$ үнэ хямд байсан бэ?", f"A print shop has two prices. Price $\\text{{I}}$: ${a}$ ₮ a page. Price $\\text{{II}}$: ${big(f0)}$ ₮ a week and ${b}$ ₮ a page. The dot plot shows how many pages Nomin printed each week. In how many weeks was price $\\text{{{ask}}}$ cheaper?",
             n(r), [(n(r + eq), "equal-counted", (f"${k}$ хуудастай долоо хоногуудыг бас тоолжээ. Тэнд хоёр үнэ тэнцүү.", f"The weeks with ${k}$ pages were counted too. There the two prices are equal.")),
                    (n(o), "wrong-side", (f"Энэ долоо хоногуудад нөгөө үнэ хямд. ${k}$-аас хоёр тийш нэг нэг тоо авч шалгаарай.", f"In these weeks the other price is cheaper. Test one number on each side of ${k}$.")),
                    (n(k), "halfway", ("Энэ нь хоёр үнэ тэнцэх хуудасны тоо. Одоо цэгүүдийг тоолоорой.", "That is the number of pages for which the prices are equal. Now count the dots."))],
             (f"Хоёр үнэ ${a}x = {big(f0)} + {b}x$ үед тэнцэнэ: ${a-b}x = {big(f0)}$, $x = {k}$. $\\text{{{ask}}}$ үнэ $x {s} {k}$ үед хямд. Диаграммд ийм ${r}$ цэг бий.", f"The prices are equal when ${a}x = {big(f0)} + {b}x$: ${a-b}x = {big(f0)}$, $x = {k}$. Price $\\text{{{ask}}}$ is cheaper for $x {s} {k}$. The plot has ${r}$ such dots."),
             ("Эхлээд хэдэн хуудсанд хоёр үнэ тэнцэхийг тэгшитгэлээр олоорой.", "Find first with an equation for how many pages the two prices are equal."),
             [f"Eq({a}*{k}, {f0} + {b}*{k})", f"Eq({'+'.join(str(c) for x, c in cnt.items() if (x > k) == (ask == 'II') and x != k)}, {r})"],
             fig=dotplot(cnt, ("Хуудас", "Pages"), ("Долоо хоног", "Weeks")))


@H.kind("figure", 3, [(5, 6, (0, 10), (0, 10)), (4, 6, (0, 8), (0, 10)), (6, 5, (0, 12), (0, 8))])
def _(k, m0, X_, Y_):
    s = k * m0
    x1 = X_[1]
    m1 = m0 + Q(x1, k)
    assert m1.q == 1 and Q(s + x1, k) == m1 and [(a, b) for a in range(2, 20) for b in range(1, 200) if Q(b, a) == m0 and Q(b + x1, a) == m1] == [(k, s)]
    f = plane(x=X_, y=Y_, paths=[[(0, m0), (x1, int(m1))]], xStep=1, yStep=1, xLabel="x", yLabel="M")
    return P("Хэд хэдэн тоо байгаагийн нэг нь $x$, бусад нь өөрчлөгдөхгүй. График нь $x$ өөрчлөгдөхөд бүх тооны дундаж $M$ хэрхэн өөрчлөгдөхийг үзүүлнэ. $x$-ийг оролцуулаад $n$ тоо байгаа бөгөөд $x$-ээс бусдынх нь нийлбэр $S$. $(n,\\ S)$-г олоорой.", "One of several numbers is $x$, and the others do not change. The graph shows how the mean $M$ of all the numbers changes with $x$. There are $n$ numbers, $x$ included, and all the numbers except $x$ add up to $S$. Find $(n,\\ S)$.",
             pair(k, s), [(pair(k, m0), "mean-as-sum", (f"${m0}$ нь $x = 0$ үеийн дундаж. Нийлбэр нь түүнээс $n$ дахин их.", f"The ${m0}$ is the mean for $x = 0$. The sum is $n$ times as large.")),
                          (pair(k, (k - 1) * m0), "x-not-counted", ("$x = 0$ үед ч $x$ нь нэг тоо хэвээр. Дунджийг $n$ тоогоор үржүүлнэ.", "Even when $x = 0$, it is still one of the numbers. Multiply the mean by $n$.")),
                          (pair(k - 1, s), "x-not-counted", ("$n$ тоонд $x$ өөрөө ч орно.", "The number $n$ includes $x$ itself.")),
                          (pair(x1, x1 * m0), "last-x-as-count", ("Энэ нь зурагт байгаа хамгийн их $x$. Тооны тоог шулууны налалтаас олно.", "That is the greatest $x$ in the picture. The number of numbers comes from the slope of the line."))],
             (f"$M = \\frac{{S + x}}{{n}}$ тул график нь $\\frac{{1}}{{n}}$ налалттай шулуун. $x$ нь ${x1}$-ээр ихсэхэд $M$ нь ${m1 - m0}$-оор ихэссэн: $\\frac{{1}}{{n}} = \\frac{{{m1-m0}}}{{{x1}}}$, $n = {k}$. $x = 0$ үед $\\frac{{S}}{{{k}}} = {m0}$ тул $S = {s}$.".replace(f"${x1}$-ээр", W(x1, "ins")).replace(f"${m1-m0}$-оор", W(m1 - m0, "ins")), f"As $M = \\frac{{S + x}}{{n}}$, the graph is a line with slope $\\frac{{1}}{{n}}$. When $x$ grows by ${x1}$, $M$ grows by ${m1-m0}$: $\\frac{{1}}{{n}} = \\frac{{{m1-m0}}}{{{x1}}}$, so $n = {k}$. At $x = 0$ we have $\\frac{{S}}{{{k}}} = {m0}$, so $S = {s}$."),
             ("$x$ нэгээр ихсэхэд дундаж хэдээр ихсэх вэ? Шулууны налалттай харьцуулаарай.", "By how much does the mean grow when $x$ grows by $1$? Compare with the slope of the line."),
             [f"Eq(Rational({s}, {k}), {m0})", f"Eq(Rational({s} + {x1}, {k}), {m1})"], fig=f)


@H.kind("figure", 3, [((10, 20), (1, 25), (2, 45), (3, 45), (4, 65), (5, 65), 120, (0, 6), (0, 100), 0), ((5, 40), (1, 50), (2, 45), (3, 60), (4, 55), (6, 75), 90, (0, 7), (0, 100), 1), ((-5, 90), (1, 80), (2, 85), (4, 65), (5, 70), (7, 50), 30, (0, 8), (0, 110), 2)])
def _(ln, p1, p2, p3, p4, p5, y0, Xr, Yr, i):
    (a, b), h = ln, 10
    pts = [p1, p2, p3, p4, p5]
    assert all(abs(y - a * x - b) <= h for x, y in pts)
    ends = sorted((Q(y0 - b - h, a), Q(y0 - b + h, a)))
    lo, hi = ends
    mid = Q(y0 - b, a)
    assert lo.q == hi.q == 1 and lo >= Xr[1] and all((abs(y0 - a * x - b) <= h) == (lo <= x <= hi) for x in range(0, 40))
    ctx = [(("ургамлын нас $x$ (долоо хоног) ба өндөр $y$ (см)", "the age $x$ (in weeks) and the height $y$ (in cm) of some plants"), (f"Өөр нэг ургамал ${y0}$ см өндөр", f"Another plant is ${y0}$ cm high"), ("Түүний нас $x$", "its age $x$"), ("Долоо хоног", "Weeks"), ("Өндөр, см", "Height, cm")),
           (("хүргэгчийн хүргэсэн илгээмжийн тоо $x$ ба зарцуулсан хугацаа $y$ (минут)", "the number $x$ of parcels a courier delivered and the time $y$ it took (in minutes)"), (f"Нэг удаа тэр ${y0}$ минут зарцуулсан", f"One round took ${y0}$ minutes"), ("Тэр үед хүргэсэн илгээмжийн тоо $x$", "the number $x$ of parcels on that round"), ("Илгээмж", "Parcels"), ("Минут", "Minutes")),
           (("утсыг цэнэглэснээс хойш өнгөрсөн цаг $x$ ба үлдсэн цэнэг $y$ (хувь)", "the time $x$ since a phone was charged (in hours) and the charge $y$ that is left (in percent)"), (f"Нэг удаа цэнэг ${y0}\\%$ үлдсэн", f"Once ${y0}\\%$ of the charge was left"), ("Тэр үед өнгөрсөн цаг $x$", "the time $x$ that had passed"), ("Цаг", "Hours"), ("Цэнэг, хувь", "Charge, percent"))][i]
    f = two(lambda k: plane(x=Xr, y=Yr, points=pts, data=True, xStep=1, yStep=10, lines=[(a, b), (a, b - h, None, True), (a, b + h, None, True)], xLabel=ctx[3][k], yLabel=ctx[4][k]))
    return P(f"Графикт {ctx[0][0]} хоёрын хамаарал, тохирлын шулуун {Y(a, b)} ба түүнтэй параллель хоёр тасархай шулууныг үзүүлжээ. Цэг бүр тасархай хоёр шулууны хооронд оршино. {ctx[1][0]}. Энэ цэг ч тасархай шулуунуудын хооронд, эсвэл тэдгээр дээр байна гэж үзье. {ctx[2][0]} ямар байж болох вэ? Давхар тэнцэтгэл биш бичээрэй.",
             f"The graph shows {ctx[0][1]}, the line of fit {Y(a, b)} and two dashed lines parallel to it. Every point lies between the dashed lines. {ctx[1][1]}. Take it that this point too lies between the dashed lines or on one of them. What can {ctx[2][1]} be? Write a double inequality.",
             between(lo, "x", hi), [(between(lo, "x", mid), "one-side-only", (f"Цэг тохирлын шулуунаас аль ч талд байж болно. Нэг талыг нь орхижээ.", "The point can be on either side of the line of fit. One side was left out.")), (between(mid, "x", hi), "one-side-only", (f"Цэг тохирлын шулуунаас аль ч талд байж болно. Нэг талыг нь орхижээ.", "The point can be on either side of the line of fit. One side was left out.")),
                                    (between(mid - h, "x", mid + h), "vertical-as-horizontal", (f"${h}$ нь босоо зай. Хэвтээ зайг олохдоо тасархай шулууны тэгшитгэлийг ашиглаарай.", f"The ${h}$ is a vertical distance. To find the horizontal one, use the equations of the dashed lines.")),
                                    (between(y0 - h, "x", y0 + h), "y-instead-of-x", (f"Энэ нь $y$-ийн утгууд. Асуулт $x$-ийн тухай.", "Those are values of $y$. The question is about $x$."))],
             (f"Графикаас тасархай шулуунууд {Y(a, b-h)} ба {Y(a, b+h)}. $y = {y0}$ үед ${lin(a, b-h)} = {y0}$ тэгшитгэлээс $x = {rat(Q(y0-b+h, a))}$, ${lin(a, b+h)} = {y0}$ тэгшитгэлээс $x = {rat(Q(y0-b-h, a))}$. Цэгийн $x$ энэ хоёр тооны хооронд байх тул ${lo} \\le x \\le {hi}$.", f"From the graph the dashed lines are {Y(a, b-h)} and {Y(a, b+h)}. At $y = {y0}$ the first gives $x = {rat(Q(y0-b+h, a))}$ and the second $x = {rat(Q(y0-b-h, a))}$. The $x$ of the point lies between these two numbers, so ${lo} \\le x \\le {hi}$."),
             ("Тасархай шулуунуудын тэгшитгэлийг графикаас бичээрэй. Тэд тохирлын шулуунаас хэдээр дээш, доош байна вэ?", "Write the equations of the dashed lines from the graph. How far above and below the line of fit are they?"),
             [f"Eq({a}*{lo} + {b} + {h if a > 0 else -h}, {y0})", f"Eq({a}*{hi} + {b} - {h if a > 0 else -h}, {y0})"], fig=f)


@H.kind("figure", 3, [(2, 10, (2, 0, -2, 0, -8, 2, -2, 0), (8, 30), 2), (-2, 30, (2, -2, 0, 10, -2, 0, 2, -2), (10, 34), 2), (1, 6, (1, -1, 0, 2, -1, 0, -6, 1), (4, 18), 1)])
def _(m, b, e, Yr, st):
    p = [(i + 1, m * (i + 1) + b + v) for i, v in enumerate(e)]
    q1, q3 = quart(e)
    k = q3 - q1
    lo, hi = q1 - Q(3, 2) * k, q3 + Q(3, 2) * k
    out = [t for t, v in zip(p, e) if v < lo or v > hi]
    assert len(out) == 1 and all(Yr[0] <= y <= Yr[1] and (y - Yr[0]) % st == 0 for _, y in p)
    s = sorted(e)
    f = plane(x=(0, 9), y=Yr, points=p, lines=[(m, b)], data=True, xStep=1, yStep=st, xLabel="x", yLabel="y")
    return P(f"Графикт $8$ цэг ба {Y(m, b)} тохирлын шулуун байна. $8$ зөрөөг өгөгдөл гэж үзээд, $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр доод, дээд хилийг нь олж $(\\text{{доод}},\\ \\text{{дээд}})$ гэж бичээрэй. {QR[0]}", f"The graph shows $8$ points and the line of fit {Y(m, b)}. Take the $8$ residuals as data and find their fences by the $1.5 \\cdot (Q_3 - Q_1)$ rule. Write them as $(\\text{{lower}},\\ \\text{{upper}})$. {QR[1]}",
             pair(lo, hi), [(pair(q1, q3), "quartiles-not-fences", ("Энэ нь квартилууд. Хил нь тэднээс $1.5$ КХД-ын зайд байна.", "Those are the quartiles. The fences are $1.5$ IQRs away from them.")),
                            (pair(q1 - k, q3 + k), "factor-forgotten", ("КХД-г $1.5$-аар үржүүлээгүй байна.", "The IQR was not multiplied by $1.5$.")),
                            (pair(s[0], s[-1]), "ends-not-fences", ("Энэ нь хамгийн бага ба хамгийн их зөрөө.", "Those are the least and the greatest residual."))],
             (f"Зөрөөнүүд: {lst(e)}. Эрэмбэлбэл {lst(s)}. $Q_1 = {dec(q1)}$, $Q_3 = {dec(q3)}$, КХД ${dec(k)}$. Хилүүд ${dec(q1)} - 1.5 \\cdot {dec(k)} = {dec(lo)}$ ба ${dec(q3)} + 1.5 \\cdot {dec(k)} = {dec(hi)}$. Зөвхөн $({out[0][0]},\\ {out[0][1]})$ цэгийн зөрөө хилээс гарна.", f"The residuals are {lst(e)}, in order {lst(s)}. $Q_1 = {dec(q1)}$, $Q_3 = {dec(q3)}$ and the IQR is ${dec(k)}$. The fences are ${dec(q1)} - 1.5 \\cdot {dec(k)} = {dec(lo)}$ and ${dec(q3)} + 1.5 \\cdot {dec(k)} = {dec(hi)}$. Only the residual of $({out[0][0]},\\ {out[0][1]})$ lies outside."),
             ("Цэг бүр шулуунаас хэдэн нэгж дээш, доош байгааг торноос уншаарай.", "Read from the grid how many units each point is above or below the line."),
             [f"Eq({S(q1)}, Rational({s[1]+s[2]}, 2))", f"Eq({S(q3)}, Rational({s[5]+s[6]}, 2))", f"Eq({S(q1)} - Rational(3,2)*{S(k)}, {S(lo)})", f"Eq({S(q3)} + Rational(3,2)*{S(k)}, {S(hi)})"], fig=f)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Зураг, туйлын тохиолдол, жижиг тоогоор эхлээд туршиж үзээрэй.", "Start by trying a drawing, an extreme case or small numbers."),
         ("Өгөгдлийн хураангуй ямар боломж үлдээдгийг олж, үндэслэх.", "Find what possibilities a summary leaves open and give the reason."),
         ("Хамгийн их, хамгийн бага утгыг олсон бол түүнээс цааш явж болохгүйг бас шалгана.", "When you find a greatest or least value, check also that nothing beyond it is possible."))


@X.kind("figure", 4, [((2, 4, 4, 7, 8), (0, 10), 18, 3), ((1, 3, 3, 9), (0, 10), 24, 4), ((2, 2, 5, 6, 6, 9), (0, 11), 27, 3)])
def _(v, xr, top, st):
    S_ = lambda a: sum(abs(Q(x) - a) for x in v)
    N, bends = len(v), sorted(set(v))
    assert all(S_(a) % st == 0 and S_(a) <= top for a in bends)
    pts = [(Q(a), S_(a)) for a in bends]
    lx, rx = max(Q(xr[0]), bends[0] - (top - pts[0][1]) / N), min(Q(xr[1]), bends[-1] + (top - pts[-1][1]) / N)
    path = [(float(x), float(S_(x))) for x in (lx, *bends, rx)]
    sl = [-N] + [int((q_[1] - p[1]) / (q_[0] - p[0])) for p, q_ in zip(pts, pts[1:])] + [N]
    assert [(b - a) // 2 for a, b in zip(sl, sl[1:])] == [v.count(a) for a in bends]
    J = lambda t: "$" + ",\\ ".join(map(str, t)) + "$"
    dup = max(bends, key=v.count)
    alt = next(a for a in bends if v.count(a) == 1)
    w1 = sorted([x for i, x in enumerate(v) if not (x == dup and i == v.index(dup))] + [alt])
    single = [a for a in bends if v.count(a) == 1]
    w2 = sorted([x for i, x in enumerate(v) if not (x == dup and i == v.index(dup))] + [single[-1]]) if single[-1] != alt else sorted(bends + [bends[0] + 1] * (N - len(bends)))
    return P(f"${N}$ бүхэл тоо бий, зарим нь тэнцүү байж болно. $S(a)$ нь $a$ тооноос эдгээр ${N}$ тоо тус бүр хүртэлх зайн нийлбэр. Зурагт $S(a)$-ийн графикийг өгчээ. ${N}$ тоог өсөх дарааллаар бичээрэй.", f"There are ${N}$ whole numbers, and some may be equal. $S(a)$ is the sum of the distances from the number $a$ to each of the ${N}$ numbers. The figure shows the graph of $S(a)$. Write the ${N}$ numbers in increasing order.",
             J(v), [(J(bends), "repeats-missed", (f"Хугарсан цэгүүд зөв, гэхдээ ${N}$ тоо байх ёстой. Налалт аль цэг дээр илүү их өөрчлөгдсөн бэ?", f"The bends are right, but there must be ${N}$ numbers. At what bends does the slope change more?")),
                    (J(w1), "wrong-repeat", ("Давтагдсан тоог буруу олжээ. Хугарал бүр дээр налалт хэдээр өөрчлөгдсөнийг тооцоорой.", "The wrong number is repeated. Work out by how much the slope changes at each bend.")),
                    (J(w2), "wrong-repeat", ("Хугарал бүр дээр налалтын өөрчлөлтийг бодоод дахин үзээрэй.", "Work out the change of the slope at each bend and look again."))],
             (f"График зөвхөн өгөгдлийн тоон дээр хугарна: {lst(bends)}. $a$ нэг тоог өнгөрөхөд түүний зай багасахын оронд өсөж эхлэх тул налалт $2$-оор ихэснэ. Хэсгүүдийн налалт дараалан {lst(sl)}. Өөрчлөлтийг $2$-т хуваавал тоо бүр хэдэн удаа орсон нь гарна: {lst(v.count(a) for a in bends)}.", f"The graph bends only at the numbers of the data: {lst(bends)}. When $a$ passes one number, its distance starts to grow instead of getting smaller, so the slope goes up by $2$. The slopes of the parts are {lst(sl)}. Half of each change tells how often the number occurs: {lst(v.count(a) for a in bends)}."),
             ("График хаана хугарч байна вэ? Нэг тоог өнгөрөхөд налалт хэдээр өөрчлөгдөх вэ?", "Where does the graph bend? By how much does the slope change when one number is passed?"),
             [f"Eq({'+'.join(f'Abs({x}-{a})' for x in v)}, {S_(a)})" for a in bends],
             fig=plane(x=xr, y=(0, top), paths=[path], data=True, xStep=1, yStep=st, xLabel="a", yLabel="S(a)"))


@X.kind("multi-step", 4, [((2, 5), (12,), 7, "le"), ((1, 4), (10,), 6, "le"), ((3,), (11,), 8, "ge")])
def _(lo, hi, M, way):
    N = len(lo) + len(hi) + 2
    a, b = lo[-1], hi[0]
    c = N * M - sum(lo) - sum(hi)
    ok = [(x, y) for x in range(a, b + 1) for y in range(x, b + 1) if (x + y <= c if way == "le" else x + y >= c)]
    r = len(ok)
    strict = sum(x < y for x, y in ok)
    free = sum(1 for x in range(a, b + 1) for y in range(x, b + 1))
    by = [(x, sum(1 for p in ok if p[0] == x)) for x in range(a, b + 1)]
    by = [t for t in by if t[1]]
    edge = sum(x + y != c for x, y in ok)
    data = [*map(str, lo), "x", "y", *map(str, hi)]
    s = "\\" + way
    wm, we = ("ихгүй", "at most") if way == "le" else ("багагүй", "at least")
    return P(f"{lst(data)} нь буурахгүй дарааллаар бичсэн бүхэл тоонууд, өөрөөр хэлбэл хөрш тоонууд тэнцүү байж болно. Тэдний дундаж ${M}$-аас {wm}. Ийм хэдэн $(x,\\ y)$ хос байх вэ?".replace(f"${M}$-аас", W(M, "abl")), f"The whole numbers {lst(data)} are written in order, and neighbours may be equal. Their mean is {we} ${M}$. How many such pairs $(x,\\ y)$ are there?",
             n(r), [(n(strict), "equal-left-out", ("$x = y$ тохиолдлыг орхижээ.", "The cases with $x = y$ were left out.")),
                    (n(edge), "boundary-left-out", (f"Дундаж яг ${M}$ байх тохиолдлыг орхижээ.", f"The cases with mean exactly ${M}$ were left out.")),
                    (n(2 * r - (r - strict)), "order-ignored", ("$x \\le y$ гэдгийг орхижээ. Тоонууд эрэмбэтэй бичигдсэн.", "The condition $x \\le y$ was left out. The numbers are written in order.")),
                    (n(free), "mean-ignored", ("Дунджийн нөхцөлийг ашиглаагүй байна.", "The condition on the mean was not used."))],
             (f"Нийлбэр {W(N*M, 'abl')} {wm} тул $x + y {s} {c}$. Мөн ${a} \\le x \\le y \\le {b}$. $x = {by[0][0]}, \\ldots, {by[-1][0]}$ бүрд $y$-ийн тоо: {lst(t[1] for t in by)}. Нийт ${' + '.join(str(t[1]) for t in by)} = {r}$ хос.", f"The total is {we} ${N*M}$, so $x + y {s} {c}$. Also ${a} \\le x \\le y \\le {b}$. For $x = {by[0][0]}, \\ldots, {by[-1][0]}$ the numbers of possible $y$ are {lst(t[1] for t in by)}. That makes ${' + '.join(str(t[1]) for t in by)} = {r}$ pairs."),
             ("Дунджийн нөхцөлийг $x + y$-ийн тэнцэтгэл биш болгоод, $x$ бүрд тохирох $y$-г тоолоорой.", "Turn the condition on the mean into an inequality for $x + y$ and count the $y$ for each $x$."),
             [f"Eq({'+'.join(str(t[1]) for t in by)}, {r})", f"Eq({N}*{M} - {sum(lo) + sum(hi)}, {c})"])


@X.kind("reverse", 4, [17, 43, 36])
def _(p):
    near = lambda t: [s for s in range(t + 1) if abs(Q(100 * s, t) - p) < Q(1, 2)]
    exact = lambda t: any(abs(Q(100 * s, t) - p) == Q(1, 2) for s in range(t + 1))
    k = next(t for t in range(1, 101) if near(t))
    assert not any(exact(t) for t in range(1, k + 1))
    s = near(k)[0]
    k2 = next(t for t in range(k + 1, 101) if near(t))
    v = Q(100 * s, k)
    ap = dec(Q(sp.floor(v * 100 + Q(1, 2)), 100))
    c1 = [min(range(t + 1), key=lambda z: abs(Q(100 * z, t) - p)) for t in range(1, k)]
    best = min(range(1, k), key=lambda t: abs(Q(100 * c1[t - 1], t) - p))
    bs = c1[best - 1]
    bv = int(sp.floor(Q(100 * bs, best) + Q(1, 2)))
    return P(f"Бүлгийн хүүхдүүдийн ${p}\\%$ нь шатар тоглодог гэж бичжээ. Энэ хувийг бүхэл тоо хүртэл тоймлосон. Бүлэгт хамгийн багадаа хэдэн хүүхэд байх вэ?", f"A report says that ${p}\\%$ of the children in a group play chess. The percent was rounded to a whole number. What is the least number of children the group can have?",
             n(k), [(n(100), "no-rounding", ("Энэ нь хувь яг бүхэл байх тохиолдол. Тоймлосон гэдгийг ашиглаарай.", "That is for an exact percent. Use the fact that it was rounded.")),
                    (n(k2), "not-the-least", (f"${k2}$ хүүхэдтэй бүлэг боломжтой, гэхдээ үүнээс цөөн байж болно.", f"A group of ${k2}$ is possible, but a smaller one is too.")),
                    (n(best), "nearest-miss", (f"${bs} : {best}$ нь тоймлоод ${bv}\\%$ болно.", f"${bs} : {best}$ rounds to ${bv}\\%$."))],
             (f"${dec(Q(2*p-1, 2))}\\%$-аас ${dec(Q(2*p+1, 2))}\\%$ хүртэлх бутархай хэрэгтэй. Хуваарийг $1$-ээс эхлэн дараалан шалгавал эхний тохирох нь ${rat(Q(s, k))} \\approx {ap}\\%$. Үүнээс бага хуваарьтай хамгийн ойр бутархай ${rat(Q(bs, best))}$ нь ${bv}\\%$ болж тоймлогдоно. Хариу ${k}$.", f"We need a fraction between ${dec(Q(2*p-1, 2))}\\%$ and ${dec(Q(2*p+1, 2))}\\%$. Trying the denominators from $1$ up, the first that works is ${rat(Q(s, k))} \\approx {ap}\\%$. The closest fraction with a smaller denominator is ${rat(Q(bs, best))}$, which rounds to ${bv}\\%$. The answer is ${k}$."),
             ("Энэ хувьд ойрхон, жижиг хуваарьтай бутархайнуудыг дараалан туршаарай.", "Try fractions with small denominators that are close to this percent."),
             [f"Abs(Rational({100*s}, {k}) - {p}) < Rational(1,2)", f"Eq({sum(1 for t in range(1, k) if near(t))}, 0)"])


@X.kind("reverse", 4, [(5, 0, 10), (7, 0, 14), (9, 2, 20)])
def _(N, lo, hi):
    h = N // 2
    ex = [lo] * (h + 1) + [hi] * h
    r = mean(ex) - med(ex)
    assert r.q == 1
    g = random.Random(3)
    assert all(mean(t) - med(t) <= r for t in ([g.randint(lo, hi) for _ in range(N)] for _ in range(4000)))
    return P(f"${N}$ тоо бүгд ${lo}$-ээс багагүй, ${hi}$-оос ихгүй. Тэнцүү тоо байж болно. Дундаж нь медианаасаа хамгийн ихдээ хэдээр их байж болох вэ?".replace(f"${lo}$-ээс", W(lo, "abl")).replace(f"${hi}$-оос", W(hi, "abl")), f"Each of ${N}$ numbers is at least ${lo}$ and at most ${hi}$. Some may be equal. By how much, at most, can their mean be greater than their median?",
             n(r), [(d(Q(hi - lo, 2)), "half-the-range", ("Энэ нь далайцын тал. Үүнд хүрэхийн тулд хэдэн тоо их байх ёстойг шалгаарай.", "That is half of the range. Check how many of the numbers would have to be large.")),
                    (n(mean(ex)) if lo else n(hi - lo), "halfway", ("Энэ нь дундаж. Медианыг хасаарай.", "That is the mean. Take the median away from it.") if lo else ("Энэ нь хамгийн их далайц.", "That is the greatest range.")),
                    (d(mean([lo] * (N - 1) + [hi]) - lo) if ((Q(hi - lo, N)) * 1000).q == 1 else n(Q(hi - lo, N)), "one-large-only", ("Зөвхөн нэг тоог их болгожээ. Медианыг хөдөлгөлгүй илүү олон тоог их болгож болно.", "Only one number was made large. More of them can be, without moving the median.")),
                    (n(hi - lo), "range", ("Энэ нь хамгийн их далайц.", "That is the greatest range."))],
             (f"Медиан $m$ бол ${h+1}$ тоо $m$-ээс ихгүй, үлдсэн ${h}$ нь ${hi}$-оос ихгүй. Дундаж хамгийн ихдээ $\\frac{{{h+1}m + {h} \\cdot {hi}}}{{{N}}}$, ялгавар нь $\\frac{{{h} \\cdot ({hi} - m)}}{{{N}}}$. $m$ бага байх тусам энэ их, $m = {lo}$ үед ${r}$. Жишээ: {lst(ex)}.".replace(f"${hi}$-оос", W(hi, "abl")), f"If the median is $m$, then ${h+1}$ numbers are at most $m$ and the other ${h}$ are at most ${hi}$. The mean is at most $\\frac{{{h+1}m + {h} \\cdot {hi}}}{{{N}}}$, so the difference is at most $\\frac{{{h} \\cdot ({hi} - m)}}{{{N}}}$. This is greatest for the smallest $m$, and $m = {lo}$ gives ${r}$. An example is {lst(ex)}."),
             ("Медианыг бага байлгаад, хэдэн тоог хамгийн их болгож болох вэ?", "Keep the median small. How many of the numbers can then be as large as possible?"),
             [f"Eq(Rational({sum(ex)}, {N}) - {lo}, {r})", f"Eq(Rational({h}*({hi}-{lo}), {N}), {r})"])


@X.kind("reverse", 5, [((2, 5, None, 11, 20), 7), ((3, None, 10, 14, 25), 7), ((1, 4, None, 12, 15, 30), 9)])
def _(v, x):
    k, at = len(v), v.index(None)
    full = [x if t is None else t for t in v]
    assert full == sorted(full) and len(set(full)) == k
    tr = list(itertools.combinations(full, 3))
    M, T_ = mean([t[1] for t in tr]), len(tr)
    w = [i * (k - 1 - i) for i in range(k)]
    assert sum(w) == T_ and sum(a * b for a, b in zip(w, full)) == M * T_
    fits = [y for y in range(v[at - 1] + 1, v[at + 1]) if mean([t[1] for t in itertools.combinations([y if t is None else t for t in v], 3)]) == M]
    assert fits == [x]
    show = ", ".join("$x$" if t is None else f"${t}$" for t in v)
    kw = {5: ("Таван", "Five"), 6: ("Зургаан", "Six")}[k]
    known = sum(a * t for a, t in zip(w, v) if t is not None)
    inner = Q(M * (k - 2)) - sum(t for t in v[1:-1] if t is not None)
    res = lambda y: mean([t[1] for t in itertools.combinations([y if t is None else t for t in v], 3)])
    fb = lambda y: (f"$x = {y}$ бол медиануудын дундаж ${dec(res(y))}$ болно.", f"With $x = {y}$ the mean of the medians would be ${dec(res(y))}$.")
    assert inner != x
    eq = " + ".join(f"{a}x" if t is None else f"{a} \\cdot {t}" for a, t in zip(w, v) if a)
    ws = ", ".join(f"${a}$" for a in w)
    return P(f"{kw[0]} тоог өсөх дарааллаар бичвэл {show}. Эдгээрээс гурван тоо авах бүх боломж ${T_}$ бий. Гурвал бүрийн медианыг бичжээ. Бичсэн ${T_}$ тооны дундаж ${dec(M)}$. $x$-ийг олоорой.", f"{kw[1]} numbers in increasing order are {show}. There are ${T_}$ ways to take three of them, and the median of each three is written down. The mean of the ${T_}$ medians is ${dec(M)}$. Find $x$.",
             n(x), [(d(inner), "equal-weights", ("Дундах тоо бүр адил олон удаа медиан болно гэж үзжээ. Хэдэн гурвалд голд орохыг нь тоолоорой.", "Each of the inner numbers was taken to be the median equally often. Count in how many threes each is in the middle.")),
                    (n(x - 1), "arith", fb(x - 1)), (n(x + 1), "arith", fb(x + 1)), (d(M), "mean-taken", ("Энэ нь медиануудын дундаж.", "That is the mean of the medians."))],
             (f"Аль нэг тоо гурвалын медиан болохын тулд нөгөө хоёрын нэг нь түүнээс бага, нэг нь их байх ёстой. Зүүн талын тооны тоог баруун талынхаар үржүүлбэл тоонууд дарааллаараа {ws} удаа медиан болно. Иймд ${eq} = {T_} \\cdot {dec(M)} = {dec(M*T_)}$. ${known} + {w[at]}x = {dec(M*T_)}$, $x = {x}$.", f"A number is the median of a three when one of the other two is less and one is greater. Multiplying how many numbers stand before it by how many stand after it shows that the numbers, in order, are medians {ws} times. So ${eq} = {T_} \\cdot {dec(M)} = {dec(M*T_)}$. This is ${known} + {w[at]}x = {dec(M*T_)}$, and $x = {x}$."),
             ("Аль нэг тоо хэдэн гурвалд голын тоо болох вэ? Зүүн, баруун талд нь хэдэн тоо байгааг хараарай.", "In how many threes is a given number the middle one? See how many numbers stand on each side of it."),
             [f"Eq({'+'.join(f'{a}*{t}' for a, t in zip(w, full))}, {S(M*T_)})", f"Eq({'+'.join(map(str, w))}, {T_})"])


PARTS = [A, B, C, D, E_, F_, G, H, X]
