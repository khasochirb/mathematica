# -*- coding: utf-8 -*-
"""Probability and Statistics 11 · Two-variable data.

Skill: read a scatter plot by direction, form and strength, say what r sees and
what it does not, find and use the least-squares line, judge it by its
residuals and r squared, and keep association apart from cause.
What goes wrong: r is read as a slope or a percent, r = 0 as "no association",
the line is not taken through the point of the means, the sign of a residual
is turned round, r is not squared, and an association is called a cause.
Can do it: from a plot, a table or a summary finds r and the line, predicts
with an honest error, says what one point changes, and spots a third factor.
"""
from itertools import combinations, permutations, product
from math import comb, isclose, sqrt

from bank_kit import WHY, P, Part, big, dec, geo_fig, note, polygon, rat, scatter, table
from sympy import Rational as Q

UNIT, PREFIX = "two-variable-data", "pst-tv"
TITLE = ("Хоёр хувьсагчтай өгөгдөл", "Two-Variable Data")
BLURB = ("Хамаарлын график, корреляцын коэффициент, хамгийн бага квадратын шулуун, зөрөө, мөн хамаарал яагаад шалтгаан биш вэ.",
         "Scatter plots, the correlation coefficient, the least-squares line, residuals, and why correlation is not causation.")
MASTERY = {
    "skill": ("Хамаарлын графикийг тайлбарлаж, $r$ ба хамгийн бага квадратын шулууныг олж, таамаглалыг зөрөө, $r^2$-аар дүгнэнэ.",
              "Describe a scatter plot, find $r$ and the least-squares line, and judge a prediction by its residuals and $r^2$."),
    "mistakes": [
        ("$r$-ийг налалт эсвэл хувь гэж унших.", "Reading $r$ as a slope or a percent."),
        ("$r = 0$ бол ямар ч хамаарал байхгүй гэж бодох.", "Thinking that $r = 0$ means no association at all."),
        ("Зөрөөг олохдоо таамагласан утгаас ажигласныг хасах.", "Subtracting the actual value from the prediction to get a residual."),
        ("Шулууны тайлбарласан хувийг олохдоо $r$-ийг квадрат зэрэгт дэвшүүлэхгүй байх.", "Not squaring $r$ to find the part that the line explains."),
        ("Хол байрласан нэг цэг шулууныг хэр өөрчлөхийг тооцохгүй байх.", "Ignoring how much a single distant point moves the line."),
        ("Хамаарлыг шалтгаан гэж ойлгох.", "Taking an association for a cause."),
    ],
    "canDo": ("График, хүснэгт, товч үзүүлэлтээс шулууны тэгшитгэл зохион таамаглаж, нэг цэг юуг өөрчлөхийг хэлж, гуравдагч хүчин зүйлийг олж харна.",
              "Build the line from a plot, a table or a summary, predict with it, say what one point changes, and spot a third factor."),
}
AON = ("«Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", "Write one of the answers “always”, “sometimes”, “never”.")
WHY.update({
    "misread": ("Графикийг буруу уншжээ. Тэнхлэгийн хуваарийг шалгаарай.", "The graph was misread. Check the scale on the axes."),
    "swap-axes": ("Хэвтээ ба босоо координатыг сольжээ.", "The two coordinates were swapped."),
    "other-value": ("Энэ нь бодолтын өөр хэсгийн утга. Асуултыг дахин уншаарай.", "That value belongs to another step. Read the question again."),
    "sign": ("Тэмдэг эсрэг гарчээ. Чиглэлийг шалгаарай.", "The sign is the wrong way round. Check the direction."),
    "miscount": ("Нэгээр зөрүүтэй тоолжээ.", "The count is off by one."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "residual-reversed": ("Зөрөөг $y - \\hat{y}$ гэж олно. Эсрэгээр нь хасжээ.", "A residual is $y - \\hat{y}$. The subtraction was done the other way round."),
    "no-square": ("Квадрат зэргийг орхижээ.", "The square was forgotten."),
    "missed-row": ("Энэ жагсаалт таарахгүй. Мөр бүрийг нэг нэгээр нь шалгаарай.", "This list does not fit. Test the rows one by one."),
    "wrong-word": ("Хэд хэдэн жишээ авч шалгаарай. Энэ хариулт таарахгүй.", "Test the claim with several examples. This answer does not hold."),
    "ends": ("Хязгаарын хоёр утга өөрсдөө ч бас болно: $r = 1$ ба $r = -1$ боломжтой.", "The two end values are possible too: $r = 1$ and $r = -1$ can happen."),
    "wrong-point": ("Энэ цэгийн координатыг графикаас дахин уншаарай.", "Read the coordinates of this point from the graph again."),
    "mean-point": ("Шулуун $(\\bar{x},\\ \\bar{y})$ цэгийг дайрах ёстой. Энэ хариу дайрахгүй.", "The line has to pass through $(\\bar{x},\\ \\bar{y})$. This one does not."),
})


# --- helpers ---------------------------------------------------------------
def N(v):
    return f"${v}$"


def D_(v):
    return f"${dec(v)}$"


def pc(v):
    return f"${dec(v)}\\%$"


def m(v):
    return f"${rat(v)}$"


def d(v):
    return dec(v)


def fin(v):
    """Does v end as a short decimal?"""
    return 1000 % Q(v).q == 0


def b_(v):
    """A number after an operation: brackets when negative."""
    s = dec(v)
    return f"({s})" if s.startswith("-") else s


def dp(x, y):
    return f"({dec(x)},\\ {dec(y)})"


def cs_(xs):
    return ",\\ ".join(str(x) for x in xs)


def co(b, x="x"):
    b = Q(b)
    return x if b == 1 else "-" + x if b == -1 else dec(b) + x


def ln(b, a, x="x"):
    """bx + a with decimals."""
    a = Q(a)
    return co(b, x) + (f" {'-' if a < 0 else '+'} {dec(abs(a))}" if a else "")


def eq(b, a):
    return f"$y = {ln(b, a)}$"


def s_(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def ck(expr, v):
    return f"Eq({expr},{s_(v)})"


def count_if(tests):
    """How many of the sympy conditions hold."""
    return "+".join(f"Piecewise((1,{t}),(0,True))" for t in tests)


def w(*items, f=N):
    """(value, tag) or (value, tag, (mn, en)); None is left out."""
    return [((f(i[0]) if not isinstance(i[0], (str, tuple)) else i[0]), *i[1:]) for i in items if i[0] is not None]


def T(mn_head, en_head, rows):
    """The (mn, en) pair of a table; a cell may be a pair."""
    return tuple(table(h, [[c[k] if isinstance(c, tuple) else c for c in r] for r in rows]) for k, h in enumerate((mn_head, en_head)))


def xyt(x, y):
    h = ["$x$"] + [N(v) for v in x]
    return T(h, h, [["$y$"] + [N(v) for v in y]])


def sums(p):
    """The two means, then the sums of (x - mean)^2, (x - mean)(y - mean), (y - mean)^2."""
    n = len(p)
    X, Y = Q(sum(Q(q[0]) for q in p), n), Q(sum(Q(q[1]) for q in p), n)
    return X, Y, sum((q[0] - X) ** 2 for q in p), sum((q[0] - X) * (q[1] - Y) for q in p), sum((q[1] - Y) ** 2 for q in p)


def sse(p, b, a):
    return sum((Q(y) - b * x - a) ** 2 for x, y in p)


def ls(p):
    """The least-squares line (b, a) from the deviations; checked with the normal equations and against neighbouring lines."""
    X, Y, xx, xy, _ = sums(p)
    b = xy / xx
    a = Y - b * X
    n, sx, sy = len(p), sum(x for x, _ in p), sum(Q(y) for _, y in p)
    assert b * sum(x * x for x, _ in p) + a * sx == sum(x * Q(y) for x, y in p) and b * sx + a * n == sy
    for db, da in product((-1, 0, 1), repeat=2):
        assert (db, da) == (0, 0) or sse(p, b + Q(db, 50), a + Q(da, 50)) > sse(p, b, a)
    return b, a


def rr(p):
    """r as a decimal: the mean product of z-scores (standard deviations with n)."""
    n = len(p)
    X, Y, xx, _, yy = sums(p)
    sx, sy = sqrt(xx / n), sqrt(yy / n)
    v = sum(float(q[0] - X) / sx * float(q[1] - Y) / sy for q in p) / n
    assert -1 - 1e-9 <= v <= 1 + 1e-9
    return v


def sxy(p):
    """The sum of products of deviations as a sympy string of the raw numbers."""
    s = lambda k: "(" + "+".join(f"({q[k]})" for q in p) + ")"
    return "(" + "+".join(f"({q[0]})*({q[1]})" for q in p) + f"-{s(0)}*{s(1)}/{len(p)})"


def sxx(xs):
    return sxy([(x, x) for x in xs])


def sc(pts, x, y, xl, yl, xs=1, ys=1, lines=(), **kw):
    """A scatter plot whose points all sit on grid lines; more plane options in kw."""
    for q in pts:
        for v, r, st in ((q[0], x, xs), (q[1], y, ys)):
            assert (Q(v - r[0]) / st).q == 1 and r[0] <= v <= r[1], (q, "off the grid")
    f = scatter([(float(q[0]), float(q[1]), *q[2:]) for q in pts], x, y, xl, yl, xs, ys, lines)
    for k in (0, 1):
        f[k]["plane"].update(kw)
    return f


XY = ("x", "x"), ("y", "y")
XE = ("x", "x"), ("Зөрөө", "Residual")
HRS, SC = ("Хичээллэсэн цаг", "Hours studied"), ("Оноо", "Score")


def panels(clouds, letters="ABCD"):
    """Four small scatter plots, two in a row; each cloud lives in 0..10."""
    pts, objs = {}, []
    for i, c in enumerate(clouds):
        ox, oy = 14 * (i % 2), -12.5 * (i // 2)
        for j, p in enumerate(((0, 0), (10.6, 0), (10.6, 10.6), (0, 10.6))):
            pts[f"f{i}{j}"] = (ox + p[0], oy + p[1])
        objs.append(polygon(*[f"f{i}{j}" for j in range(4)]))
        pts[f"n{i}"] = (ox - 1.2, oy + 9.6)
        objs.append(note(f"n{i}", letters[i]))
        for j, (x, y) in enumerate(c):
            assert 0 < x < 10.6 and 0 < y < 10.6
            pts[f"p{i}_{j}"] = (ox + x, oy + y)
    f = geo_fig(pts, objs, show=[k for k in pts if k[0] == "p"], height=270)
    for p in f["geo"]["points"]:
        p["label"] = " "  # an empty label would hide the dot
    return f, f


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хамаарлын график унших", "Reading a scatter plot"),
         ("Хамаарлын график (цэгэн диаграмм) дээр цэг бүр хоёр тоог зэрэг хэлнэ.", "Every point of a scatter plot tells two numbers at once."),
         ("Хамаарлын графикаас хос утга уншиж, хамаарлын чиглэл, хэлбэр, хүчийг хэлэх.", "Read pairs of values from a scatter plot and name direction, form and strength."),
         ("Тайлбарлагч хувьсагч $x$ тэнхлэг дээр, хариу хувьсагч $y$ тэнхлэг дээр байна.", "The explanatory variable goes on the $x$-axis and the response variable on the $y$-axis."))
MA, PH = ("Математик", "Mathematics"), ("Физик", "Physics")
A1 = [(1, 3), (2, 2), (3, 5), (4, 3), (5, 7), (6, 6), (7, 9), (8, 5), (9, 10)]
A2 = [(2, 1), (3, 5), (4, 4), (5, 3), (6, 8), (7, 5), (8, 6), (9, 9), (10, 7)]
A3 = [(1, 3), (2, 5), (3, 3), (4, 6), (5, 7), (6, 5), (7, 9), (8, 6), (9, 8), (10, 8)]


@A.kind("figure", 1, [(A1, 0), (A2, 1), (A3, 2)])
def _(p, k):
    up, dn, two = (sum(1 for x, y in p if t(y - x)) for t in (lambda v: v > 0, lambda v: v < 0, lambda v: abs(v) == 2))
    ans = (up, dn, two)[k]
    q = [("Хэдэн сурагчийн физикийн оноо математикийнхаасаа их вэ?", "How many pupils have a greater score in physics than in mathematics?"),
         ("Хэдэн сурагчийн математикийн оноо физикийнхээсээ их вэ?", "How many pupils have a greater score in mathematics than in physics?"),
         ("Хэдэн сурагчийн хоёр оноо яг $2$-оор ялгаатай вэ?", "For how many pupils do the two scores differ by exactly $2$?")][k]
    test = ("{y}>{x}", "{x}>{y}", "Eq(Abs({y}-{x}),2)")[k]
    side = [("Энэ нь математикийн оноо нь илүү сурагчдын тоо.", "That counts the pupils with the greater mathematics score."), ("Энэ нь физикийн оноо нь илүү сурагчдын тоо.", "That counts the pupils with the greater physics score."), ("Зөвхөн нэг чиглэлийн ялгааг тоолжээ. Физик нь $2$-оор их ч, математик нь $2$-оор их ч тохирно.", "Only one direction was counted. Either physics or mathematics may be $2$ more.")][k]
    v2 = (dn, up, sum(1 for x, y in p if y - x == 2))[k]
    return P(f"Зурагт ${len(p)}$ сурагчийн математик, физикийн сорилын оноог үзүүлэв. {q[0]}", f"The figure shows the mathematics and physics test scores of ${len(p)}$ pupils. {q[1]}",
             N(ans), w((v2, "sign", side), (ans + 1, "miscount"), (ans - 1, "miscount"), (len(p), "other-value", ("Энэ нь бүх сурагчийн тоо.", "That is the number of all the pupils."))),
             [(f"Хоёр оноо тэнцүү цэгүүд $(0,\\ 0)$ ба $(10,\\ 10)$-ыг дайрсан шулуун дээр байна. Түүнээс дээш ${ans}$ цэг бий.", f"Points with equal scores are on the line through $(0,\\ 0)$ and $(10,\\ 10)$. There are ${ans}$ points above it."),
              (f"Хоёр оноо тэнцүү цэгүүд $(0,\\ 0)$ ба $(10,\\ 10)$-ыг дайрсан шулуун дээр байна. Түүнээс доош ${ans}$ цэг бий.", f"Points with equal scores are on the line through $(0,\\ 0)$ and $(10,\\ 10)$. There are ${ans}$ points below it."),
              (f"Цэг бүрийн хоёр координатыг харьцуулна. Ялгаа нь $2$ байх ${ans}$ цэг бий.", f"Compare the two coordinates of each point. For ${ans}$ points they differ by $2$.")][k],
             ("Хоёр оноо тэнцүү байх цэгүүд хаана байрлах вэ?", "Where do the points with two equal scores lie?") if k < 2 else ("Ялгаа хоёр чиглэлд гарч болно: физик нь их эсвэл математик нь их.", "The difference can go two ways: physics is greater or mathematics is greater."), [ck(count_if(test.format(x=x, y=y) for x, y in p), ans)],
             fig=sc(p, (0, 10), (0, 10), MA, PH))


@A.kind("find-the-mistake", 1, [([(1, 4), (3, 5), (5, 2), (6, 8), (8, 9)], 2, (2, 5)), ([(2, 9), (3, 7), (4, 8), (7, 3), (9, 1)], 3, (7, 6)), ([(1, 2), (4, 3), (5, 6), (7, 4), (8, 8)], 1, (3, 4))])
def _(p, j, bad):
    x, y = p[j]
    drawn = [q if i != j else bad for i, q in enumerate(p)]
    assert bad not in p and len(set(drawn)) == 5
    t = xyt(*zip(*p))
    o = p[(j + 1) % 5]
    return P(f"Хүснэгтийн таван цэгийг зурагт тэмдэглэхдээ нэгийг нь буруу байрлуулжээ. Тэр цэг хаана байх ёстой вэ? Координатыг нь бичээрэй.{t[0]}", f"The five points of the table were marked in the figure, but one was put in the wrong place. Where should that point be? Write its coordinates.{t[1]}",
             f"${dp(x, y)}$", w((f"${dp(*bad)}$", "wrong-point", ("Энэ нь буруу тэмдэглэсэн байрлал. Байх ёстой байрлалыг хүснэгтээс олно.", "That is the wrong place itself. Take the right one from the table.")), (f"${dp(y, x)}$", "swap-axes"), (f"${dp(*o)}$", "wrong-point", ("Энэ цэгийг зурагт зөв тэмдэглэсэн байна.", "This point is marked correctly.")), (f"${dp(*p[(j + 2) % 5])}$", "wrong-point", ("Энэ цэгийг зурагт зөв тэмдэглэсэн байна.", "This point is marked correctly."))),
             (f"Зурагт ${dp(*bad)}$ цэг байгаа боловч хүснэгтэд алга. Хүснэгтийн ${dp(x, y)}$ цэг зурагт алга.", f"The figure has the point ${dp(*bad)}$, which is not in the table. The point ${dp(x, y)}$ of the table is missing from the figure."),
             ("Хүснэгтийн багана бүрийг нэг цэг гэж уншаад зурагтай тулгаарай.", "Read each column of the table as one point and compare with the figure."), [f"Eq(({sum(q[0] for q in p)})-({sum(q[0] for q in drawn)})+({bad[0]}),{x})", f"Eq(({sum(q[1] for q in p)})-({sum(q[1] for q in drawn)})+({bad[1]}),{y})"],
             fig=sc(drawn, (0, 10), (0, 10), *XY))


@A.kind("figure", 2, [("t", [(1, 4, "A"), (2, 9, "B"), (3, 12, "C"), (5, 18, "D"), (6, 24, "E")]), ("p", [(2, 5, "A"), (3, 9, "B"), (4, 10, "C"), (6, 12, "D"), (8, 18, "E")]), ("f", [(2, 6, "A"), (4, 14, "B"), (5, 10, "C"), (7, 20, "D"), (8, 24, "E")])])
def _(k, p):
    r = {q[2]: Q(q[1], q[0]) for q in p}
    best, worst = (max(r, key=r.get), min(r, key=r.get)) if k == "t" else (min(r, key=r.get), max(r, key=r.get))
    assert list(r.values()).count(r[best]) == 1
    end = max(p, key=lambda q: q[1])[2] if k == "t" else min(p, key=lambda q: q[1])[2]
    st = {"t": ("Зурагт таван дугуйчны явсан хугацаа ба замыг үзүүлэв. Хамгийн их дундаж хурдтай явсан дугуйчны үсгийг бичээрэй.", "The figure shows the time and the distance of five cyclists. Write the letter of the cyclist with the greatest average speed."),
          "p": ("Зурагт таван дэлгүүрийн нэг уут будааны жин ба үнийг үзүүлэв. Нэг килограмм нь хамгийн хямд дэлгүүрийн үсгийг бичээрэй.", "The figure shows the weight and the price of one bag of rice in each of five shops. Write the letter of the shop where one kilogram is cheapest."),
          "f": ("Зурагт таван ажлын хугацаа ба хөлсийг үзүүлэв. Нэг цагийн хөлс нь хамгийн бага ажлын үсгийг бичээрэй.", "The figure shows the time and the pay of five jobs. Write the letter of the job with the lowest pay per hour.")}[k]
    ax = {"t": ((0, 7), (0, 27), ("Хугацаа (цаг)", "Time (hours)"), ("Зам (км)", "Distance (km)"), 1, 3), "p": ((0, 9), (0, 20), ("Жин (кг)", "Weight (kg)"), ("Үнэ (мянган ₮)", "Price (thousand ₮)"), 1, 1),
          "f": ((0, 9), (0, 26), ("Хугацаа (цаг)", "Time (hours)"), ("Хөлс (мянган ₮)", "Pay (thousand ₮)"), 1, 2)}[k]
    if k == "t":
        ax = (ax[0], (0, 26), *ax[2:5], 1)
    say = lambda z: (f"Энэ цэгт $\\frac{{y}}{{x}} = {rat(r[z])}$. Асуусан цэгийнх үүнээс {'их' if k == 't' else 'бага'}.", f"Here $\\frac{{y}}{{x}} = {rat(r[z])}$. For the right point it is {'greater' if k == 't' else 'smaller'}.")
    word = {"t": ("хурд", "speed"), "p": ("$1$ кг-ийн үнэ", "price of $1$ kg"), "f": ("$1$ цагийн хөлс", "pay for $1$ hour")}[k]
    return P(*st, f"${best}$", [(f"${z}$", "misread", say(z)) for z in dict.fromkeys([end, worst, *"ABCDE"]) if z != best],
             (f"$\\frac{{y}}{{x}}$ нь {word[0]}. Цэгүүд дээр дарааллаараа ${cs_(rat(v) for v in r.values())}$. Хариу нь ${best}$.", f"$\\frac{{y}}{{x}}$ is the {word[1]}. For the points in order it is ${cs_(rat(v) for v in r.values())}$. The answer is ${best}$."),
             ("Цэг бүрийг $(0,\\ 0)$-тэй холбосон шулууны налалт юуг хэлэх вэ?", "What does the slope of the line from $(0,\\ 0)$ to each point tell you?"),
             [f"{s_(r[best])} {'>' if k == 't' else '<'} Rational({z[1]},{z[0]})" for z in p if z[2] != best], fig=sc(p, *ax))


A5 = [
    [("Бордооны хэмжээ", "Amount of fertiliser", "Ургацын хэмжээ", "Size of the harvest", 1), ("Халаалтын зардал", "Heating cost", "Гадаах температур", "Outdoor temperature", 0), ("Хичээллэсэн цаг", "Hours studied", "Шалгалтын оноо", "Exam score", 1), ("Явсан зай", "Distance driven", "Зарцуулсан түлш", "Fuel used", 1)],
    [("Чийдэнгийн тод байдал", "Brightness of a lamp", "Ургамлын өсөлт", "Growth of a plant under it", 1), ("Шөнө унтсан хугацаа", "Hours slept at night", "Унтахын өмнө уусан кофе", "Coffee drunk just before going to bed", 0), ("Лаа шатсан хугацаа", "Time a candle has burned", "Лааны өндөр", "Height of the candle", 1), ("Уснаас гарах уурын хэмжээ", "Steam rising from water", "Усны температур", "Temperature of the water", 0)],
    [("Гүйгчийн судасны цохилт", "Pulse of a runner", "Гүйлтийн хурд", "Speed of the run", 0), ("Уусан халуун бууруулах эм", "Dose of a fever medicine", "Нэг цагийн дараах биеийн халуун", "Body temperature one hour later", 1), ("Хашаа будахад зарцуулсан хугацаа", "Time taken to paint a fence", "Хашаа будсан хүний тоо", "Number of people painting it", 0), ("Голын усны түвшин", "Water level of a river", "Борооны хэмжээ", "Amount of rain", 0)],
]


@A.kind("recall", 1, [(i,) for i in range(3)])
def _(i):
    r = A5[i]
    ok = [k + 1 for k, z in enumerate(r) if z[4]]
    t = T(["", "Эхний хувьсагч", "Хоёр дахь хувьсагч"], ["", "First variable", "Second variable"], [[N(k + 1), (z[0], z[1]), (z[2], z[3])] for k, z in enumerate(r)])
    j = lambda s: f"${cs_(s)}$"
    no = [k for k in range(1, 5) if k not in ok]
    alt = [no, ok + no[:1], ok[:-1] + no[-1:], [1, 2, 3, 4], [1, 2]]
    return P(f"Хос бүрийн нэг хувьсагч нөгөөдөө нөлөөлнө. Эхний хувьсагч нь тайлбарлагч хувьсагч болох бүх мөрийн дугаарыг бичээрэй.{t[0]}", f"In each pair one variable influences the other. Write the numbers of all the rows in which the first variable is the explanatory one.{t[1]}",
             j(ok), [(j(no), "missed-row", (f"{'Энэ' if len(no) == 1 else 'Эдгээр'} мөрөнд эхний хувьсагч нь хариу хувьсагч байна.", f"In {'this row' if len(no) == 1 else 'these rows'} the first variable is the response."))] + [(j(sorted(a)), "missed-row") for a in alt[1:] if a and sorted(a) != ok],
             (f"Нөлөөлж байгаа нь тайлбарлагч, үр дүн нь хариу хувьсагч. Эхний хувьсагч нөлөөлж байгаа мөр: {j(ok)}.", f"The one that influences is explanatory, the result is the response. The first variable does the influencing in: {j(ok)}."),
             ("Нэг нь өөрчлөгдөхөд нөгөө нь дагаж өөрчлөгдөнө. Нөлөөлөгч нь аль вэ?", "When one changes, the other follows. Which one does the influencing?"), None)


C_ = [(1, 9), (2, 8), (3, 8), (4, 6), (5, 5), (6, 5), (7, 3), (8, 2), (9, 1)]
U_ = [(1, 9), (2, 6), (3, 4), (4, 3), (5, 2), (6, 2), (7, 1), (8, 1), (9, 1)]
WK = [(1, 5), (2, 2), (3, 8), (4, 4), (5, 9), (6, 3), (7, 8), (8, 5), (9, 7)]
assert rr(C_) < -.95 and .2 < rr(WK) < .45
W3 = {"neg": ("сөрөг", "negative"), "cur": ("муруй", "curved"), "weak": ("сул", "weak"), "pos": ("эерэг", "positive"), "lin": ("шугаман", "linear"), "str": ("хүчтэй", "strong")}
W3G = {"pos": 0, "neg": 0, "lin": 1, "cur": 1, "str": 2, "weak": 2}


@A.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(k):
    p, said, ans = [(C_, ("pos", "lin", "str"), "neg"), (U_, ("neg", "lin", "str"), "cur"), (WK, ("pos", "lin", "str"), "weak")][k]
    nm = [("Сараа", "Saraa"), ("Бат", "Bat"), ("Ану", "Anu")][k]
    tx = [", ".join(W3[z][i] for z in said) for i in (0, 1)]
    why = [("Цэгүүд баруун тийш доошилж байгаа тул чиглэл нь сөрөг. Бусад хоёр үг зөв.", "The points fall to the right, so the direction is negative. The other two words are right."),
           ("Цэгүүд эхэндээ огцом буураад дараа нь аажмаар тэгширч байна. Энэ нь муруй хэлбэр. Бусад хоёр үг зөв.", "The points fall steeply at first and then level off. That is a curve. The other two words are right."),
           ("Цэгүүд өгсөх хандлагатай боловч их тархсан тул хамаарал сул. Бусад хоёр үг зөв.", "The points tend to rise but are widely spread, so the association is weak. The other two words are right.")][k]
    g3 = [("чиглэлийг", "direction"), ("хэлбэрийг", "form"), ("хүчийг", "strength")]

    def msg(z):
        if W3G[z] == W3G[ans]:
            return "Энэ нь засах ёстой үг өөрөө.", "That is the very word that has to be replaced."
        return f"{nm[0]} {g3[W3G[z]][0]} зөв нэрлэсэн. Өөр үгийг нь шалгаарай.", f"{nm[1]} named the {g3[W3G[z]][1]} correctly. Check another word."
    chk = {0: [f"{sxy(p)} < 0"], 1: [f"{p[0][1]}-{p[1][1]} > {p[4][1]}-{p[5][1]}", f"{p[0][1]}-{p[2][1]} > {p[2][1]}-{p[8][1]}"], 2: [f"{sxy(p)} > 0", f"{sxy(p)}**2/({sxx([x for x, _ in p])}*{sxx([y for _, y in p])}) < Rational(1,4)"]}[k]
    return P(f"{nm[0]} зурагт үзүүлсэн хамаарлыг «{tx[0]}» гэж тайлбарлав. Нэг үг нь буруу. Түүний оронд бичих үгийг олоорой. Чиглэл: эерэг, сөрөг. Хэлбэр: шугаман, муруй. Хүч: хүчтэй, сул.", f"{nm[1]} described the association in the figure as “{tx[1]}”. One word is wrong. Write the word that should replace it. Direction: positive, negative. Form: linear, curved. Strength: strong, weak.",
             W3[ans], [(W3[z], "misread", msg(z)) for z in W3 if z != ans], why,
             ("Чиглэл, хэлбэр, хүчийг нэг нэгээр нь зурагтай тулгаарай.", "Check direction, form and strength against the figure one at a time."), chk, fig=sc(p, (0, 10), (0, 10), *XY))


@A.kind("figure", 2, [([(1, 6), (2, 3), (4, 9), (5, 5), (7, 8), (8, 10), (9, 7)],), ([(2, 9), (3, 6), (4, 8), (6, 3), (7, 4), (8, 1), (10, 2)],), ([(1, 2), (3, 7), (4, 1), (6, 8), (7, 9), (9, 4), (10, 5)],)])
def _(p):
    xs, ys = sorted(q[0] for q in p), sorted(q[1] for q in p)
    a, b = xs[3], ys[3]
    on = dict(p)[a]
    assert (a, b) not in p and a != b
    return P("Зурагт $7$ цэг өгөгдсөн. $x$ утгуудын медиан ба $y$ утгуудын медианыг олоорой. Тэднийг координатаа болгосон цэгийг $(x,\\ y)$ хэлбэрээр бичээрэй.", "The figure shows $7$ points. Find the median of the $x$-values and the median of the $y$-values. Write the point with these coordinates in the form $(x,\\ y)$.",
             f"${dp(a, b)}$", w((f"${dp(a, on)}$", "misread", ("Энэ нь $x$-ээрээ дундах цэг. $y$ утгуудыг тусад нь эрэмбэлнэ.", "That is the point in the middle by $x$. The $y$-values have to be put in order separately.")), (f"${dp(b, a)}$", "swap-axes"), (f"${dp(a, ys[4])}$", "miscount", ("$y$ утгуудын дундахыг биш, дараагийнхыг нь авчээ.", "The value after the middle one was taken for $y$.")), (f"${dp(xs[2], b)}$", "miscount", ("$x$ утгуудын дундахыг биш, өмнөхийг нь авчээ.", "The value before the middle one was taken for $x$."))),
             (f"$x$: ${cs_(xs)}$, медиан нь ${a}$. $y$: ${cs_(ys)}$, медиан нь ${b}$. Энэ цэг өгөгдөлд байх албагүй.", f"$x$: ${cs_(xs)}$ with median ${a}$. $y$: ${cs_(ys)}$ with median ${b}$. This point need not belong to the data."),
             ("Долоон утгыг өсөхөөр эрэмбэлэхэд хэд дэх нь дунд нь байх вэ?", "When seven values are in order, which one is in the middle?"),
             [ck(count_if(f"{x}<{a}" for x in xs), 3), ck(count_if(f"{y}<{b}" for y in ys), 3)], fig=sc(p, (0, 11), (0, 11), *XY))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Корреляцын коэффициент юуг хардаг вэ", "What the correlation coefficient sees"),
         ("$r$-ийн тэмдэг чиглэлийг, $|r|$ нь цэгүүд шулуунд хэр ойр байгааг хэлнэ.", "The sign of $r$ gives the direction, and $|r|$ tells how close the points are to a line."),
         ("$r$-ийн тэмдэг, хэмжээ, боломжит утгыг тайлбарлаж, юуг харуулахгүйг нь мэдэх.", "Know the sign, the size and the possible values of $r$, and what it cannot see."),
         ("$-1 \\le r \\le 1$. $r = 1$ эсвэл $r = -1$ бол бүх цэг налуу нэг шулуун дээр байна. $r$ нэгжээс хамаарахгүй.", "$-1 \\le r \\le 1$. If $r = 1$ or $r = -1$, all the points are on one slanted line. $r$ does not depend on units."))
CL = {"n": [(1, 9.5), (2, 8.2), (3, 7.8), (4, 6.3), (5, 5.6), (6, 4.2), (7, 3.9), (8, 2.4), (9.5, 1.2)],
      "w": [(1, 8), (2, 5.2), (3, 9), (4, 4), (5, 7), (6, 6.4), (7, 2.4), (8, 6), (9, 3.4)],
      "o": [(1, 5), (2, 8.5), (3, 2), (4, 6), (5, 9), (6, 1.5), (7, 6.5), (8, 3), (9, 5.6)],
      "m": [(1, 2), (2, 5), (3, 2.4), (4, 6.5), (5, 4), (6, 4.6), (7, 9), (8, 5.6), (9, 8.6)],
      "s": [(1, 1.2), (2, 2.4), (3, 2.7), (4, 4.3), (5, 4.8), (6, 6.3), (7, 6.8), (8, 8.3), (9, 8.8)]}
CQ = {k: [(Q(str(a)), Q(str(b))) for a, b in v] for k, v in CL.items()}
CR = {k: rr(v) for k, v in CQ.items()}
assert sorted(CR, key=CR.get) == list("nwoms") and all(CR[b] - CR[a] > .15 for a, b in zip("nwom", "woms")), CR


@B.kind("figure", 1, [("swno",), ("mnsw",), ("onms",)])
def _(o):
    L = dict(zip(o, "ABCD"))
    chain = lambda ks: "$" + " < ".join(f"r_{L[k]}" for k in ks) + "$"
    s = sorted(o, key="nwoms".index)
    ab = sorted(o, key=lambda k: abs(CR[k]))
    rs = lambda k: f"{sxy([(s_(a), s_(b)) for a, b in CQ[k]])}/sqrt({sxx([s_(a) for a, _ in CQ[k]])}*{sxx([s_(b) for _, b in CQ[k]])})"
    pr = lambda i, j: (f"${L[s[i]]}$ ба ${L[s[j]]}$ графикийг дахин харьцуулаарай.", f"Compare plots ${L[s[i]]}$ and ${L[s[j]]}$ again.")
    return P("Зурагт дөрвөн өгөгдлийн хамаарлын графикийг ижил хуваариар үзүүлэв. Корреляцын коэффициентүүд нь $r_A,\\ r_B,\\ r_C,\\ r_D$. Эдгээр дөрвөн тоог өсөх дарааллаар $<$ тэмдгээр холбож бичээрэй.", "The figure shows scatter plots of four data sets on the same scale. Their correlation coefficients are $r_A,\\ r_B,\\ r_C,\\ r_D$. Write the four numbers from least to greatest, joined with $<$.",
             chain(s), [(chain(s[::-1]), "sign", ("Буурах дарааллаар бичжээ.", "The order goes from greatest to least.")), (chain(ab), "sign", ("Зөвхөн нягтыг нь харьцуулж, тэмдгийг орхижээ. Уруудсан цэгүүдийн $r$ сөрөг тоо.", "Only the tightness was compared. Falling points have a negative $r$.")), (chain([s[1], s[0], *s[2:]]), "misread", pr(0, 1)), (chain([*s[:2], s[3], s[2]]), "misread", pr(2, 3))],
             (f"Цэгүүд уруудсан шулуунд ойр байх тусам $r$ нь $-1$ рүү, өгссөн шулуунд ойр байх тусам $1$ рүү дөхнө. Чиглэлгүй бол $0$ орчим. Дараалал: {chain(s)}.", f"The closer the points are to a falling line, the nearer $r$ is to $-1$. The closer to a rising line, the nearer to $1$. With no direction $r$ is near $0$. The order is {chain(s)}."),
             ("Эхлээд уруудсан, чиглэлгүй, өгссөн гэж ялгаарай.", "First sort them into falling, without direction and rising."),
             [f"{rs(x)} < {rs(y)}" for x, y in zip(s, s[1:])], fig=panels([CL[k] for k in o]))


@B.kind("reverse", 2, [("\\frac{k - 4}{3}", "(({k})-4)/3", 1, 7), ("2k - 3", "2*({k})-3", 1, 2), ("1 - \\frac{k}{5}", "1-({k})/5", 0, 10)])
def _(e, f, lo, hi):
    import sympy as sp
    v = [sp.sympify(f.format(k=f"Integer({z})")) for z in (lo, hi)]
    assert set(v) == {Q(-1), Q(1)}
    zero = Q(lo + hi, 2)
    pos, neg = ((zero, hi), (lo, zero)) if v[1] == 1 else ((lo, zero), (zero, hi))
    g = lambda a, b: f"${dec(a)} \\le k \\le {dec(b)}$"
    return P(f"Нэг өгөгдлийн корреляцын коэффициент $r = {e}$. $k$ тоо ямар утгуудыг авч болох вэ? Давхар тэнцэтгэл бишээр бичээрэй.", f"The correlation coefficient of some data is $r = {e}$. What values can the number $k$ take? Write a double inequality.",
             g(lo, hi), [(f"${lo} < k < {hi}$", "ends"), (g(*pos), "sign", ("Энэ завсарт $r$ зөвхөн $0$-ээс $1$ хүртэл байна. $r$ сөрөг ч байж болно.", "Here $r$ lies only between $0$ and $1$. It can be negative too.")), (g(*neg), "sign", ("Энэ завсарт $r$ зөвхөн $-1$-ээс $0$ хүртэл байна. $r$ эерэг ч байж болно.", "Here $r$ lies only between $-1$ and $0$. It can be positive too."))],
             (f"$-1 \\le {e} \\le 1$ тэнцэтгэл бишийг бодвол {g(lo, hi)}.", f"Solve $-1 \\le {e} \\le 1$. This gives {g(lo, hi)}."),
             ("$r$ ямар хоёр тооны хооронд байдаг вэ?", "Between what two numbers does $r$ always lie?"),
             [ck(f.format(k=f"Integer({z})"), u) for z, u in zip((lo, hi), v)])


@B.kind("reverse", 2, [((2, 5, "p", 11), (7, 13, 19, "q"), 1), ((1, 3, "p", 7), (20, 14, 5, "q"), -1), ((0, 4, 10, "p"), (9, 7, "q", 1), -1)])
def _(x, y, r):
    b = Q(y[1] - y[0], x[1] - x[0])
    a = y[0] - b * x[0]
    yp = next(v for u, v in zip(x, y) if u == "p")
    xq = next(u for u, v in zip(x, y) if v == "q")
    p, q = (yp - a) / b, b * xq + a
    assert isclose(rr([(p if u == "p" else u, q if v == "q" else v) for u, v in zip(x, y)]), r) and p.q == q.q == 1
    t = xyt(x, y)
    return P(f"Дөрвөн цэгийн корреляцын коэффициент $r = {r}$. $p$ ба $q$-г олж, $(p,\\ q)$ хосоор бичээрэй.{t[0]}", f"The correlation coefficient of four points is $r = {r}$. Find $p$ and $q$ and write them as the pair $(p,\\ q)$.{t[1]}",
             f"${dp(p, q)}$", w((f"${dp(q, p)}$", "swap-axes", ("Хосын дарааллыг сольжээ. Эхэнд нь $p$ бичнэ.", "The order of the pair is swapped. $p$ comes first.")), (f"${dp(p, q - b if (q - b).q == 1 else q + 1)}$", "arith", ("$p$ зөв, $q$ буруу. Шулууны тэгшитгэлд $x$-ийг дахин орлуулаарай.", "$p$ is right but $q$ is not. Put $x$ into the equation of the line again.")), (f"${dp(p + 1, q)}$", "arith", ("$q$ зөв, $p$ нэгээр зөржээ. Шулууны тэгшитгэлд орлуулж шалгаарай.", "$q$ is right but $p$ is off by one. Test it in the equation of the line."))),
             (f"$r = {r}$ тул бүх цэг нэг шулуун дээр байна. Эхний хоёр цэгээс $y = {ln(b, a)}$. Эндээс $p = {d(p)}$, $q = {d(q)}$.", f"Since $r = {r}$, all the points are on one line. The first two give $y = {ln(b, a)}$. So $p = {d(p)}$ and $q = {d(q)}$."),
             (f"$r = {r}$ үед цэгүүд яаж байрлах вэ?", f"How do the points lie when $r = {r}$?"), [ck(f"{s_(b)}*({p})+{s_(a)}", yp), ck(f"{s_(b)}*({xq})+{s_(a)}", q)])


OP = {
    "swap": (("$x$ ба $y$-ийн байрыг солих", "swap $x$ and $y$"), lambda p: [(b, a) for a, b in p], 1),
    "3x": (("$x$ бүрийг $3$-аар үржүүлэх", "multiply each $x$ by $3$"), lambda p: [(3 * a, b) for a, b in p], 1),
    "50-y": (("$y$ бүрийг $50 - y$ болгох", "replace each $y$ by $50 - y$"), lambda p: [(a, 50 - b) for a, b in p], -1),
    "twice": (("цэг бүрийг хоёр удаа бичих", "write each point twice"), lambda p: p + p, 1),
    "y-10": (("$y$ бүрээс $10$-ыг хасах", "subtract $10$ from each $y$"), lambda p: [(a, b - 10) for a, b in p], 1),
    "-2x": (("$x$ бүрийг $-2$-оор үржүүлэх", "multiply each $x$ by $-2$"), lambda p: [(-2 * a, b) for a, b in p], -1),
    "both": (("$x$-ийг $5 - x$, $y$-ийг $5 - y$ болгох", "replace $x$ by $5 - x$ and $y$ by $5 - y$"), lambda p: [(5 - a, 5 - b) for a, b in p], 1),
    "x/10": (("$x$ бүрийг $10$-т хуваах", "divide each $x$ by $10$"), lambda p: [(Q(a, 10), b) for a, b in p], 1),
    "1-y": (("$y$ бүрийг $1 - y$ болгох", "replace each $y$ by $1 - y$"), lambda p: [(a, 1 - b) for a, b in p], -1),
}


@B.kind("compare", 2, [(("swap", "3x", "50-y", "twice"), "0.7"), (("y-10", "-2x", "50-y", "swap"), "-0.4"), (("both", "x/10", "twice", "1-y"), "0.6")])
def _(ops, r):
    pts = [(1, 3), (2, 2), (4, 7), (5, 4), (8, 9)]
    for o in ops:
        assert isclose(rr(OP[o][1](pts)), OP[o][2] * rr(pts))
    ok = [i + 1 for i, o in enumerate(ops) if OP[o][2] < 0]
    j = lambda s: f"${cs_(s)}$"
    t = T(["", "Өөрчлөлт"], ["", "Change"], [[N(i + 1), OP[o][0]] for i, o in enumerate(ops)])
    alt = [[i for i in range(1, 5) if i not in ok], [1, 2], [1], [2, 4], [1, 4], [3, 4]]
    return P(f"Өгөгдлийн корреляцын коэффициент $r = {r}$. Хүснэгтийн өөрчлөлтүүдийг анхны өгөгдөлд тус тусад нь хийв. $r$-ийг өөрчлөх бүх мөрийн дугаарыг бичээрэй.{t[0]}", f"Some data have correlation coefficient $r = {r}$. Each change in the table is made to the original data on its own. Write the numbers of all the changes that alter $r$.{t[1]}",
             j(ok), [(j(alt[0]), "missed-row", ("Эдгээр нь $r$-ийг өөрчлөхгүй мөрүүд.", "These are the changes that leave $r$ as it is."))] + [(j(a), "missed-row", ("Нэгж солих, тогтмол тоо нэмэх, хувьсагчдын байрыг солих нь $r$-ийг өөрчлөхгүй. Чиглэл эсрэг болох эсэхийг мөр бүрд шалгаарай.", "New units, an added constant or swapped variables do not alter $r$. Test for each row whether the direction turns round.")) for a in alt[1:] if a != ok],
             (f"$r$ зөвхөн чиглэл эсрэг болоход өөрчлөгдөнө. Тийм мөр: {j(ok)}. Тэгэхэд $r = {d(-Q(r))}$ болно.", f"Here $r$ changes only when the direction turns round. That happens in: {j(ok)}. Then $r = {d(-Q(r))}$."),
             ("Цэгүүдийн чиглэл эсвэл нягт өөрчлөгдөх үү?", "Does the direction or the tightness of the points change?"),
             [f"Eq(sign({sxy(OP[o][1](pts))}/{sxy(pts)}),{OP[o][2]})" for o in ops])


@B.kind("explain", 2, [
    ("$r = 0$ бол хоёр хувьсагчийн хооронд ямар ч хамаарал байхгүй", "If $r = 0$, there is no association of any kind between the two variables", 1,
     ("Санамсаргүй тархсан цэгүүдэд энэ үнэн. Харин $U$ хэлбэрийн муруй дээр хүчтэй хамаарал байгаа атал $r = 0$ байж болно.", "It is true for points scattered at random. But on a $U$-shaped curve the association can be strong while $r = 0$."), ("$U$ хэлбэрийн муруй дээрх цэгүүдийн $r$ хэд орчим байх вэ?", "What is $r$ for points on a $U$-shaped curve?")),
    ("Дөрвөн өөр цэг бүгд налалт нь $0.1$ байх нэг шулуун дээр байвал $r = 1$", "If four different points all lie on one line with slope $0.1$, then $r = 1$", 0,
     ("$r$ нь шулууны налалтыг биш, цэгүүд шулуунд хэр ойр байгааг хэмжинэ. Бүх цэг өгсөх шулуун дээр байвал $r = 1$.", "$r$ measures how close the points are to a line, not how steep it is. Points exactly on a rising line give $r = 1$."), ("$r$ нь налалтыг хэмждэг үү?", "Does $r$ measure the slope?")),
    ("$r = -0.9$ байх өгөгдлийн шугаман хамаарал $r = 0.5$ байх өгөгдлийнхөөс сул", "The linear association in data with $r = -0.9$ is weaker than in data with $r = 0.5$", 2,
     ("Хүчийг $|r|$ хэлнэ: $0.9 > 0.5$. Хасах тэмдэг зөвхөн чиглэлийг заана.", "The strength is $|r|$, and $0.9 > 0.5$. The minus sign gives only the direction."), ("Хамаарлын хүчийг $r$-ийн тэмдэг хэлэх үү, хэмжээ нь хэлэх үү?", "Is the strength told by the sign of $r$ or by its size?"))])
def _(mn, en, k, why, hint):
    o = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    return P(f"«{mn}». Энэ хэллэг хэр олонтаа үнэн бэ? {AON[0]}", f"“{en}.” How often is this statement true? {AON[1]}", o[k],
             [(o[j], "wrong-word") for j in range(3) if j != k] + [(("зөвхөн $x$ эерэг үед", "only when $x$ is positive"), "wrong-word", ("$x$-ийн тэмдэг энд хамаагүй.", "The sign of $x$ does not matter here."))], why, hint, None)


@B.kind("figure", 3, [([5, 2, 1, 2, 5], 1), ([5, 8, 9, 8, 5], 1), ([9, 5, 1, 5, 9], -1)])
def _(ys, k):
    L = "ABCDE"
    p = [(2 * i + 1, y) for i, y in enumerate(ys)]
    assert abs(rr(p)) < 1e-12
    v = {L[i]: rr(p[:i] + p[i + 1:]) for i in range(5)}
    o = sorted(v, key=lambda z: k * v[z])
    best, opp = o[-1], o[0]
    assert k * v[best] - k * v[o[-2]] > .1 and isclose(v[best], -v[opp])
    i = L.index(best)
    q = p[:i] + p[i + 1:]
    want = ("хамгийн их", "greatest") if k > 0 else ("хамгийн бага", "least")
    go = ("өгсөнө", "rise") if k > 0 else ("уруудна", "fall")

    def msg(z):
        if z == "C":
            return "Энэ цэгийг хасахад үлдсэн нь тэгш хэмтэй хэвээр, $r = 0$.", "Without this point the rest is still symmetric, and $r = 0$."
        return "Энэ цэгийг хасахад $r$ өөрчлөгдөнө, гэхдээ асуусан утгад хүрэхгүй.", "Without this point $r$ does change, but it does not reach the value asked for."
    return P(f"Зурагт өгсөн таван цэгийн хувьд $r = 0$. Үлдсэн дөрвөн цэгийн $r$ {want[0]} байхаар нэг цэгийг хасав. Хассан цэгийн үсгийг бичээрэй.", f"For the five points in the figure $r = 0$. One point is removed so that $r$ for the other four is the {want[1]} possible. Write the letter of the removed point.",
             f"${best}$", [(f"${opp}$", "sign", ("Энэ цэгийг хасахад $r$-ийн хэмжээ ижил, тэмдэг нь эсрэг гарна.", "Removing this point gives $r$ the same size but the opposite sign."))] + [(f"${z}$", "misread", msg(z)) for z in L if z not in (best, opp)],
             (f"${best}$-г хасахад үлдсэн цэгүүд ихэнхдээ {go[0]}: $r \\approx {v[best]:.2f}$. ${opp}$-г хасвал эсрэгээр $r \\approx {v[opp]:.2f}$, $C$-г хасвал $r = 0$ хэвээр.", f"Without ${best}$ the other points mostly {go[1]}: $r \\approx {v[best]:.2f}$. Without ${opp}$ it is the opposite, $r \\approx {v[opp]:.2f}$, and without $C$ it stays $r = 0$."),
             (f"Үлдсэн цэгүүд нэг {'өгсөх' if k > 0 else 'уруудах'} шулуунд хамгийн ойр байхын тулд аль захыг нь авах вэ?", f"To bring the rest closest to a {'rising' if k > 0 else 'falling'} line, at which end should a point go?"),
             [f"{sxy(q)} {'>' if k > 0 else '<'} 0", ck(sxy(p), 0)], fig=sc([(x, y, L[i]) for i, (x, y) in enumerate(p)], (0, 10), (0, 10), *XY))


@B.kind("figure", 2, [([(1, 1), (1, 3), (3, 1), (3, 3)], [(7, 7), (7, 9), (9, 7), (9, 9)], 0, 0), ([(1, 4), (2, 3), (3, 2)], [(6, 9), (7, 8), (8, 7)], 0, -1), ([(1, 7), (2, 8), (3, 9)], [(7, 1), (8, 2), (9, 3)], 1, 1)])
def _(g, h, side, r):
    part, al = (g, h)[side], rr(g + h)
    assert isclose(rr(part), r, abs_tol=1e-12) and al * (1 if r < 1 else -1) > .7
    s = f"{al:.1f}"
    nm = [("зүүн", "left"), ("баруун", "right")][side]
    tail = (" Нийт цэгийн $r$ хоёр бүлэг хаана байрласнаас гарчээ.", " The overall $r$ comes from where the two groups lie.")
    why = {0: ("Бүлэг дотор $x$ их байх нь $y$ их байхтай холбоогүй тул $r = 0$.", "Inside the group a greater $x$ does not go with a greater $y$, so $r = 0$."),
           -1: ("Бүлгийн гурван цэг нэг уруудах шулуун дээр байгаа тул $r = -1$.", "The three points of the group are on one falling line, so $r = -1$."),
           1: ("Бүлгийн гурван цэг нэг өгсөх шулуун дээр байгаа тул $r = 1$.", "The three points of the group are on one rising line, so $r = 1$.")}[r]
    msg = {0: ("Бүлэг дотор цэгүүд нэг налуу шулуун дээр байна.", "Inside the group the points are on one slanted line."),
           1: ("Бүлэг дотор цэгүүд нэг өгсөх шулуун дээр байрлаагүй.", "Inside the group the points are not on one rising line."), -1: ("Бүлэг дотор цэгүүд нэг уруудах шулуун дээр байрлаагүй.", "Inside the group the points are not on one falling line.")}
    return P(f"Зурагт тусдаа хоёр бүлэг цэг бий. Бүх цэгийн хувьд $r \\approx {s}$. Зөвхөн {nm[0]} талын бүлгийн цэгүүдийн $r$ хэд вэ?", f"The figure shows two separate groups of points. For all the points together $r \\approx {s}$. What is $r$ for the points of the {nm[1]} group alone?",
             N(r), [(f"${s}$", "other-value", ("Энэ нь бүх цэгийн $r$. Нэг бүлгийн $r$ өөр байж болно.", "That is $r$ for all the points. One group can have a different $r$."))] + [(N(z), "misread", msg[z]) for z in (1, -1, 0) if z != r],
             (why[0] + tail[0], why[1] + tail[1]), ("Нөгөө бүлгийг гараараа халхлаад хараарай.", "Cover the other group with your hand and look again."),
             [ck(f"{sxy(part)}/sqrt({sxx([a for a, _ in part])}*{sxx([b for _, b in part])})", r)], fig=sc(g + h, (0, 10), (0, 10), *XY))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Корреляцыг тооцоолох", "Working out the correlation"),
         ("$z = \\frac{x - \\bar{x}}{s}$. Энэ хэсэгт стандарт хазайлт $s$-ийг цэгийн тоо $n$-д хувааж олсон гэж үзнэ.", "$z = \\frac{x - \\bar{x}}{s}$. In this part every standard deviation $s$ was found by dividing by the number of points $n$."),
         ("$z$ утгуудын үржвэрийн дундаж болгон корреляцын коэффициентийг тооцоолох.", "Work out the correlation coefficient as the mean product of $z$-scores."),
         ("$r$ нь бүх цэгийн $z_x \\cdot z_y$ үржвэрүүдийн дундаж.", "$r$ is the mean of the products $z_x \\cdot z_y$ over all the points."))


@C.kind("stripped-drill", 1, [(177, 165, 8, 66, 58, 10, 0), (-16, 4, 10, 68, 50, 12, 1), (3, 4, "0.8", "7.2", 8, "0.5", 2)])
def _(x, X, sx, y, Y, sy, k):
    sx, y, sy = Q(sx), Q(y), Q(sy)
    a, b = (x - X) / sx, (y - Y) / sy
    v = a * b
    st = [(f"Сурагчдын өндрийн дундаж ${X}$ см, стандарт хазайлт ${d(sx)}$ см. Жингийн дундаж ${Y}$ кг, стандарт хазайлт ${d(sy)}$ кг. Тэмүүлэн ${x}$ см өндөр, ${d(y)}$ кг жинтэй.", f"The heights of the pupils have mean ${X}$ cm and standard deviation ${d(sx)}$ cm. Their weights have mean ${Y}$ kg and standard deviation ${d(sy)}$ kg. Temuulen is ${x}$ cm tall and weighs ${d(y)}$ kg."),
          (f"Өдрийн температурын дундаж ${X}$ °C, стандарт хазайлт ${d(sx)}$ °C. Зарсан цайны дундаж ${Y}$ аяга, стандарт хазайлт ${d(sy)}$ аяга. Нэг өдөр ${x}$ °C байж, ${d(y)}$ аяга цай зарав.", f"The daily temperatures have mean ${X}$ °C and standard deviation ${d(sx)}$ °C. The numbers of cups of tea sold have mean ${Y}$ and standard deviation ${d(sy)}$. One day it was ${x}$ °C and ${d(y)}$ cups were sold."),
          (f"Утас ашигласан хугацааны дундаж ${X}$ цаг, стандарт хазайлт ${d(sx)}$ цаг. Унтсан хугацааны дундаж ${Y}$ цаг, стандарт хазайлт ${d(sy)}$ цаг. Номин утсаа ${x}$ цаг ашиглаж, ${d(y)}$ цаг унтав.", f"The times spent on the phone have mean ${X}$ hours and standard deviation ${d(sx)}$ hours. The times slept have mean ${Y}$ hours and standard deviation ${d(sy)}$ hours. Nomin used her phone for ${x}$ hours and slept ${d(y)}$ hours.")][k]
    ax = [("Өндөр нь $x$, жин нь $y$.", "Let $x$ be the height and $y$ the weight."), ("Температур нь $x$, зарсан цай нь $y$.", "Let $x$ be the temperature and $y$ the number of cups."), ("Утас ашигласан цаг нь $x$, унтсан цаг нь $y$.", "Let $x$ be the phone time and $y$ the sleep.")][k]
    tail = [("өгсөх", "rising"), ("уруудах", "falling")][1 if v < 0 else 0]
    f = lambda u, M, s, z, n: f"z_{n} = \\frac{{{d(u)} - {d(M)}}}{{{d(s)}}} = {d(z)}"
    return P(f"{st[0]} {ax[0]} Энэ цэгийн $z_x \\cdot z_y$ үржвэрийг олоорой.", f"{st[1]} {ax[1]} Find the product $z_x \\cdot z_y$ for this point.",
             D_(v), w((-v, "sign"), (a + b, "arith", ("Хоёр $z$ утгыг нэмжээ. Үржүүлэх ёстой.", "The two $z$-scores were added. They should be multiplied.")), ((x - X) * (y - Y), "other-value", ("Хазайлтуудыг стандарт хазайлтад хуваагаагүй байна.", "The deviations were not divided by the standard deviations.")), (a, "other-value", ("Энэ нь зөвхөн $z_x$.", "That is only $z_x$.")), f=D_),
             (f"${f(x, X, sx, a, 'x')}$, ${f(y, Y, sy, b, 'y')}$. Үржвэр нь ${d(a)} \\cdot {b_(b)} = {d(v)}$. Энэ цэг {tail[0]} хандлагыг дэмжинэ.", f"${f(x, X, sx, a, 'x')}$ and ${f(y, Y, sy, b, 'y')}$. The product is ${d(a)} \\cdot {b_(b)} = {d(v)}$. This point supports a {tail[1]} trend."),
             ("Утга бүр дунджаасаа хэдэн стандарт хазайлтаар зөрж байна вэ?", "By how many standard deviations is each value away from its mean?"), [ck(f"(({x})-({X}))/{s_(sx)}*({s_(y)}-({Y}))/{s_(sy)}", v)])


@C.kind("figure", 1, [([(1, 4), (2, 1), (3, 2), (4, 7), (5, 7), (6, 11), (7, 4), (8, 10), (9, 8)], 1), ([(2, 8), (3, 6), (4, 11), (5, 9), (6, 6), (7, 9), (8, 8), (9, 2), (10, 4)], -1), ([(1, 1), (3, 4), (4, 5), (5, 10), (6, 10), (7, 2), (8, 1), (9, 10), (11, 11)], 1)])
def _(p, s):
    X, Y, *_r = sums(p)
    v = [int((x - X) * (y - Y)) for x, y in p]
    pos, neg, z = sum(q > 0 for q in v), sum(q < 0 for q in v), sum(q == 0 for q in v)
    ans, oth = (pos, neg) if s > 0 else (neg, pos)
    assert z == 1 and X.q == Y.q == 1
    sg = ("эерэг", "positive") if s > 0 else ("сөрөг", "negative")
    f = sc(p, (0, 12), (0, 12), *XY, lines=[(0, Y, None, True)], verticals=[dict(x=float(X), dashed=True)])
    rl = [("баруун дээд ба зүүн доод", "top right and bottom left"), ("зүүн дээд ба баруун доод", "top left and bottom right")][1 if s < 0 else 0]
    return P(f"Зурагт $x = \\bar{{x}}$ ба $y = \\bar{{y}}$ шулуунуудыг тасархай зурсан. Хэдэн цэгийн $z_x \\cdot z_y$ үржвэр {sg[0]} вэ?", f"In the figure the dashed lines are $x = \\bar{{x}}$ and $y = \\bar{{y}}$. For how many points is the product $z_x \\cdot z_y$ {sg[1]}?",
             N(ans), w((oth, "sign", ("Нөгөө тэмдэгтэй үржвэрүүдийг тоолжээ.", "That counts the products with the other sign.")), (ans + 1, "miscount", ("Тасархай шулуун дээрх цэгийн үржвэр $0$. Түүнийг тоолохгүй.", "The point on a dashed line has product $0$ and is not counted.")), (ans - 1, "miscount"), (len(p), "other-value", ("Энэ нь бүх цэгийн тоо.", "That is the number of all the points."))),
             (f"Үржвэр {sg[0]} байх цэгүүд {rl[0]} хэсэгт байна. Тийм ${ans}$ цэг бий. Тасархай шулуун дээрх цэгийн үржвэр $0$.", f"The product is {sg[1]} in the {rl[1]} parts. There are ${ans}$ such points. The point on a dashed line has product $0$."),
             ("Тасархай шулуунууд зургийг дөрвөн хэсэгт хуваана. Хэсэг бүрд хоёр $z$ утгын тэмдэг ямар байх вэ?", "The dashed lines cut the figure into four parts. What are the signs of the two $z$-scores in each part?"),
             [ck(count_if(f"({x}-{X})*({y}-{Y}){'>' if s > 0 else '<'}0" for x, y in p), ans)], fig=f)


Z5 = ("-1.5", "-0.5", "0", "0.5", "1.5")
Z4 = ("-1.4", "-0.2", "0.2", "1.4")


@C.kind("direct", 2, [(Z5, ("-0.5", "-1.5", "0", "0.5", "1.5")), (Z5, ("1.5", "0", "0.5", "-1.5", "-0.5")), (Z4, ("-0.2", "-1.4", "1.4", "0.2"))])
def _(zx, zy):
    for z in (zx, zy):
        assert sum(map(Q, z)) == 0 and sum(Q(v) ** 2 for v in z) == len(z)
    pr = [Q(a) * Q(b) for a, b in zip(zx, zy)]
    n = len(pr)
    r = Q(sum(pr), n)
    assert isclose(rr([(Q(a), Q(b)) for a, b in zip(zx, zy)]), float(r))
    h = ["$z_x$"] + [N(v) for v in zx]
    t = T(h, h, [["$z_y$"] + [N(v) for v in zy]])
    return P(f"Хүснэгтэд ${n}$ цэгийн $z$ утгуудыг өгөв. Стандарт хазайлтуудыг цэгийн тоонд хувааж олсон. Корреляцын коэффициентийг олоорой. Аравтын бутархайгаар бичээрэй.{t[0]}", f"The table gives the $z$-scores of ${n}$ points. The standard deviations were found by dividing by the number of points. Find the correlation coefficient. Write a decimal.{t[1]}",
             D_(r), w((sum(pr), "other-value", ("Энэ нь үржвэрүүдийн нийлбэр. Дунджийг нь авна.", "That is the sum of the products. Take their mean.")), (-r, "sign"), (0, "other-value", ("Үржвэрүүдийг биш, $z$ утгуудыг нэмжээ. Тэдний нийлбэр үргэлж $0$.", "The $z$-scores were added instead of the products. They always add up to $0$.")), f=D_),
             (f"Үржвэрүүд: ${cs_(d(v) for v in pr)}$. Нийлбэр нь ${d(sum(pr))}$. $r = \\frac{{{d(sum(pr))}}}{{{n}}} = {d(r)}$.", f"The products are ${cs_(d(v) for v in pr)}$, and they add up to ${d(sum(pr))}$. $r = \\frac{{{d(sum(pr))}}}{{{n}}} = {d(r)}$."),
             ("Багана бүрд хоёр тоог үржүүлээд, үржвэрүүдийн дунджийг олоорой.", "Multiply the two numbers in each column, then find the mean of the products."), [ck(f"({'+'.join(f'{s_(a)}*{s_(b)}' for a, b in zip(zx, zy))})/{n}", r)])


@C.kind("reverse", 3, [(10, "0.6", "4.5", "1.5"), (8, "-0.5", "-5.2", "0.8"), (12, "0.7", "9", "0.5")])
def _(n, r, s, z):
    r, s, z = Q(r), Q(s), Q(z)
    last = n * r - s
    v = last / z
    assert abs(v) < 2 and (s + v * z) / n == r
    return P(f"${n}$ цэгийн корреляцын коэффициент ${d(r)}$. Стандарт хазайлтуудыг цэгийн тоонд хувааж олсон. Эхний ${n - 1}$ цэгийн $z_x \\cdot z_y$ үржвэрүүдийн нийлбэр ${d(s)}$. Сүүлийн цэгийн $z_x = {d(z)}$ бол $z_y$ нь хэд вэ?", f"The correlation coefficient of ${n}$ points is ${d(r)}$. The standard deviations were found by dividing by the number of points. For the first ${n - 1}$ points the products $z_x \\cdot z_y$ add up to ${d(s)}$. The last point has $z_x = {d(z)}$. What is its $z_y$?",
             D_(v), w((last, "other-value", ("Энэ нь сүүлийн цэгийн үржвэр. $z_x$-д хуваагаарай.", "That is the product for the last point. Divide it by $z_x$.")), (-v, "sign"), (last * z, "arith", ("Хуваахын оронд үржүүлжээ.", "This multiplies by $z_x$ instead of dividing.")), (n * r, "other-value", ("Энэ нь бүх цэгийн үржвэрүүдийн нийлбэр.", "That is the sum of the products over all the points.")), f=D_),
             (f"Бүх үржвэрийн нийлбэр ${n} \\cdot {b_(r)} = {d(n * r)}$. Сүүлийн цэгийнх ${d(n * r)} - {b_(s)} = {d(last)}$. $z_y = \\frac{{{d(last)}}}{{{d(z)}}} = {d(v)}$.", f"All the products add up to ${n} \\cdot {b_(r)} = {d(n * r)}$. The last one is ${d(n * r)} - {b_(s)} = {d(last)}$. So $z_y = \\frac{{{d(last)}}}{{{d(z)}}} = {d(v)}$."),
             ("$r$ нь дундаж бол бүх үржвэрийн нийлбэр хэд вэ?", "If $r$ is a mean, what do all the products add up to?"), [ck(f"({s_(s)}+{s_(z)}*{s_(v)})/{n}", r)])


@C.kind("multi-step", 3, [((1, 2, 3, 4, 5), (2, 1, 4, 3, 5)), ((2, 4, 6, 8, 10), (15, 13, 14, 12, 11)), ((1, 3, 5, 7), (4, 10, 6, 8))])
def _(x, y):
    p = list(zip(x, y))
    X, Y, xx, xy, yy = sums(p)
    r = xy / Q(int(sqrt(xx * yy)))
    assert r * r == xy * xy / (xx * yy) and isclose(rr(p), float(r))
    t = xyt(x, y)
    fm = "r = \\frac{\\sum (x - \\bar{x})(y - \\bar{y})}{\\sqrt{\\sum (x - \\bar{x})^2 \\cdot \\sum (y - \\bar{y})^2}}"
    dv = lambda a, M: cs_(d(v - M) for v in a)
    near = r - Q(1, 10) if r > 0 else r + Q(1, 10)
    return P(f"${fm}$ томьёогоор хүснэгтийн өгөгдлийн корреляцын коэффициентийг олоорой. Аравтын бутархайгаар бичээрэй.{t[0]}", f"Use the formula ${fm}$ to find the correlation coefficient of the data in the table. Write a decimal.{t[1]}",
             D_(r), w((-r, "sign"), (r * r, "other-value", ("Энэ нь $r^2$.", "That is $r^2$.")), (1 if r > 0 else -1, "misread", ("Цэгүүд нэг шулуун дээр байрлаагүй тул $r$ энэ утгыг авахгүй.", "The points are not all on one line, so $r$ cannot take this value.")), (near, "arith"), f=D_),
             (f"$\\bar{{x}} = {d(X)}$, $\\bar{{y}} = {d(Y)}$. $x$-ийн хазайлт: ${dv(x, X)}$. $y$-ийн хазайлт: ${dv(y, Y)}$. Үржвэрүүдийн нийлбэр ${d(xy)}$, квадратуудын нийлбэр ${d(xx)}$ ба ${d(yy)}$. $r = \\frac{{{d(xy)}}}{{\\sqrt{{{d(xx)} \\cdot {d(yy)}}}}} = {d(r)}$.", f"$\\bar{{x}} = {d(X)}$, $\\bar{{y}} = {d(Y)}$. Deviations of $x$: ${dv(x, X)}$. Deviations of $y$: ${dv(y, Y)}$. The products add up to ${d(xy)}$, the squares to ${d(xx)}$ and ${d(yy)}$. $r = \\frac{{{d(xy)}}}{{\\sqrt{{{d(xx)} \\cdot {d(yy)}}}}} = {d(r)}$."),
             ("Эхлээд хоёр дундаж, дараа нь хазайлтуудыг бичээрэй.", "Write the two means first, then the deviations."), [ck(f"{sxy(p)}/sqrt({sxx(x)}*{sxx(y)})", r)])


@C.kind("find-the-mistake", 2, [(5, "4.8", ("Ганаа", "Ganaa")), (4, "3.84", ("Марал", "Maral")), (8, "-7.2", ("Дорж", "Dorj"))])
def _(n, s, nm):
    s = Q(s)
    r, bad = s / n, s / (n - 1)
    assert abs(r) <= 1 < abs(bad)
    lim = 1 if s > 0 else -1
    return P(f"${n}$ цэгийн $z_x \\cdot z_y$ үржвэрүүдийн нийлбэр ${d(s)}$. Стандарт хазайлтуудыг цэгийн тоонд хувааж олсон. {nm[0]} нийлбэрийг $n$-д биш, $n - 1$-д хуваагаад боломжгүй $r$ гаргажээ. Зөв $r$ хэд вэ?", f"For ${n}$ points the products $z_x \\cdot z_y$ add up to ${d(s)}$. The standard deviations were found by dividing by the number of points. {nm[1]} divided the sum by $n - 1$ instead of $n$ and got an impossible $r$. What is the right $r$?",
             D_(r), w((s, "other-value", ("Энэ нь нийлбэр өөрөө. Дунджийг нь авна.", "That is the sum itself. Take the mean.")), (bad if fin(bad) else None, "arith", ("Энэ нь боломжгүй утга өөрөө: $r$ нь $-1$-ээс $1$ хүртэл байна.", "That is the impossible value itself: $r$ lies between $-1$ and $1$.")), (lim, "misread", ("Хамгийн ойрын боломжит тоогоор сольж болохгүй. Дахин хуваагаарай.", "The nearest possible number will not do. Divide again.")), (-r, "sign"), f=D_),
             (f"Дунджийг олохдоо үржвэрийн тоонд хуваана. $n = {n}$ тул $r = \\frac{{{d(s)}}}{{{n}}} = {d(r)}$. $n - 1$-д хуваахад $|r| > 1$ гарна, ийм байж болохгүй.", f"A mean divides by the number of products. Here $n = {n}$, so $r = \\frac{{{d(s)}}}{{{n}}} = {d(r)}$. Dividing by $n - 1$ gives $|r| > 1$, which cannot be."),
             ("$r$ нь хэдэн үржвэрийн дундаж вэ?", "$r$ is the mean of how many products?"), [ck(f"{s_(s)}/{n}", r), f"Abs({s_(s)}/{n - 1}) > 1"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хамгийн бага квадратын шулуун", "The least-squares line"),
         ("Энэ шулуун зөрөөнүүдийн квадратын нийлбэрийг хамгийн бага болгоно.", "This line makes the sum of the squared residuals as small as possible."),
         ("Хамгийн бага квадратын шулууныг цэгүүд ба товч үзүүлэлтээс олох.", "Find the least-squares line from points and from a summary."),
         ("Зөрөө нь ажигласан утгаас таамагласныг хассан ялгавар: $y - \\hat{y}$. Шулуун $(\\bar{x},\\ \\bar{y})$ цэгийг дайрна.", "A residual is the actual value minus the prediction: $y - \\hat{y}$. The line passes through $(\\bar{x},\\ \\bar{y})$."))


@D.kind("find-the-mistake", 1, [([("0.8", 3, 10), ("-0.6", -2, 40), ("-0.7", 4, 5), ("0.3", "0.5", 12)], 3), ([("-0.9", -5, 60), ("0.4", -1, 25), ("0.95", "0.2", 3), ("-0.2", -4, 80)], 2), ([("0.5", 6, 1), ("-0.95", "-0.1", 7), ("0.1", 2, 30), ("-1.2", -3, 50)], 4)])
def _(rows, k):
    assert [i + 1 for i, (r, b, a) in enumerate(rows) if abs(Q(r)) > 1 or Q(r) * Q(b) < 0] == [k]
    t = T(["", "$r$", "Шулуун"], ["", "$r$", "Line"], [[N(i + 1), N(r), f"$\\hat{{y}} = {ln(b, a)}$"] for i, (r, b, a) in enumerate(rows)])
    r, b, _a = rows[k - 1]
    out = abs(Q(r)) > 1
    why = ("$r$ нь $-1$-ээс бага байж болохгүй.", "$r$ cannot be less than $-1$.") if out else (f"$r = {r}$ боловч налалт ${d(Q(b))}$. Налалт ба $r$ ижил тэмдэгтэй байх ёстой.", f"$r = {r}$ but the slope is ${d(Q(b))}$. The slope and $r$ must have the same sign.")
    msg = ("Энд $r$ ба налалт ижил тэмдэгтэй, $|r|$ нь $1$-ээс ихгүй. Налалт $r$-тэй тэнцэх албагүй.", "Here $r$ and the slope have the same sign and $|r|$ is not above $1$. The slope need not equal $r$.")
    return P(f"Дөрвөн сурагч тус бүр өөрийн өгөгдлөөс $r$ ба хамгийн бага квадратын шулууныг олов. Гарцаагүй алдаатай мөрийн дугаарыг бичээрэй.{t[0]}", f"Four pupils each found $r$ and the least-squares line for their own data. Write the number of the row that must contain a mistake.{t[1]}",
             N(k), [(N(i + 1), "misread", msg) for i in range(4) if i + 1 != k], why,
             ("Шулуун өгсөж байвал $r$ ямар тэмдэгтэй вэ? $r$ ямар завсарт байдаг вэ?", "What sign has $r$ when the line rises? In what interval does $r$ lie?"),
             [f"{s_(Q(r))} < -1" if out else f"{s_(Q(r))}*{s_(Q(b))} < 0"] + [f"{s_(Q(u))}*{s_(Q(v))} > 0" for i, (u, v, _a) in enumerate(rows) if i + 1 != k])


@D.kind("figure", 1, [([(1, 4), (2, 3), (3, 7), (4, 11), (5, 10)], 2, 1), ([(1, 8), (3, 9), (4, 5), (6, 5), (7, 2)], -1, 10), ([(2, 4), (3, 6), (4, 4), (6, 10), (7, 8), (8, 10)], 1, 2)])
def _(p, b, a):
    assert ls(p) == (b, a)
    e = [y - b * x - a for x, y in p]
    v, ab = sum(t * t for t in e), sum(map(abs, e))
    assert sum(e) == 0
    return P(f"Зурагт өгөгдөл ба түүний хамгийн бага квадратын шулуун $\\hat{{y}} = {ln(b, a)}$ байна. Зөрөөнүүдийн квадратын нийлбэрийг олоорой.", f"The figure shows some data and their least-squares line $\\hat{{y}} = {ln(b, a)}$. Find the sum of the squares of the residuals.",
             N(v), w((ab, "no-square", ("Зөрөөний хэмжээнүүдийг нэмжээ. Эхлээд квадрат зэрэгт дэвшүүлнэ.", "The sizes of the residuals were added. Square them first.")), (0, "no-square", ("Зөрөөнүүдийг өөрсдийг нь нэмбэл $0$ гарна. Квадратуудыг нь нэмнэ.", "The residuals themselves add up to $0$. Add their squares.")), (ab * ab, "arith", ("Нийлбэрийг квадрат зэрэгт дэвшүүлжээ. Зөрөө бүрийг тусад нь дэвшүүлнэ.", "The sum was squared. Each residual has to be squared separately."))),
             (f"Зөрөөнүүд дарааллаараа ${cs_(e)}$. Квадратуудын нийлбэр ${' + '.join(str(t * t) for t in e)} = {v}$.", f"In order the residuals are ${cs_(e)}$. The squares add up to ${' + '.join(str(t * t) for t in e)} = {v}$."),
             ("Цэг бүр шулуунаас босоогоор хэдэн нэгжээр зөрж байна вэ?", "How far is each point from the line, measured vertically?"), [ck("+".join(f"({y}-({b})*{x}-({a}))**2" for x, y in p), v)], fig=sc(p, (0, 9), (0, 12), *XY, lines=[(b, a)]))


@D.kind("compare", 2, [((-4, -2, 2, -2), (1, 0, 1, -6)), ((1, 0, 7, 1), (-4, -4, 4, -1)), ((7, -1, 1, 1), (4, -2, 2, 4))])
def _(e, f):
    se, sf = sum(t * t for t in e), sum(t * t for t in f)
    ae, af = sum(map(abs, e)), sum(map(abs, f))
    v, u = min(se, sf), max(se, sf)
    assert (se < sf) != (ae < af)
    g = [a - b for a, b in zip(e, f)]
    assert g[1] - g[0] == g[2] - g[1] == g[3] - g[2] != 0  # two lines: their residuals differ by a linear function of x
    h = ["$x$", "$1$", "$2$", "$3$", "$4$"]
    t = T(h, h, [["$k$"] + [N(z) for z in e], ["$m$"] + [N(z) for z in f]])
    nm = "k" if se < sf else "m"
    sq = lambda q: " + ".join(str(z * z) for z in q)
    return P(f"Дөрвөн цэгт $k$ ба $m$ шулууныг тааруулж, зөрөөнүүдийг нь хүснэгтэд бичив. Хамгийн бага квадратын аргаар илүү сайн гэж үзэх шулууны зөрөөнүүдийн квадратын нийлбэр хэд вэ?{t[0]}", f"Two lines $k$ and $m$ were tried on the same four points, and the table gives their residuals. The least-squares method prefers one of them. What is the sum of its squared residuals?{t[1]}",
             N(v), w((u, "arith", ("Энэ шулууны зөрөөний хэмжээнүүдийн нийлбэр бага ч квадратуудын нийлбэр нь их. Нэг том алдаа квадрат зэрэгт хүчтэй нөлөөлнө.", "For this line the sizes add up to less, but the squares add up to more. One large error counts heavily once it is squared.")), (min(ae, af), "no-square"), (max(ae, af), "no-square"), (u - v, "other-value", ("Энэ нь хоёр нийлбэрийн ялгавар.", "That is the difference of the two sums."))),
             (f"$k$: ${sq(e)} = {se}$. $m$: ${sq(f)} = {sf}$. Бага нь ${nm}$ шулууных: ${v}$.", f"$k$: ${sq(e)} = {se}$. $m$: ${sq(f)} = {sf}$. The smaller one belongs to ${nm}$: ${v}$."),
             ("Зөрөө бүрийг квадрат зэрэгт дэвшүүлээд, мөр бүрийг нэмээрэй.", "Square every residual, then add along each row."), [ck(f"Min({'+'.join(f'({z})**2' for z in e)},{'+'.join(f'({z})**2' for z in f)})", v)])


@D.kind("direct", 2, [(5, 70, 2, 10, "0.8"), (10, 40, 5, 8, "-0.5"), (12, 30, 4, 6, "0.6")])
def _(X, Y, sx, sy, r):
    r = Q(r)
    b = r * sy / sx
    a = Y - b * X
    # a second way: four points with exactly this summary, and the least-squares slope of those points
    q = sqrt(1 - float(r) ** 2)
    pts = [(X + sx * u, Y + sy * (float(r) * u + q * t)) for u, t in product((-1, 1), repeat=2)]
    assert isclose(sum((x - X) * (y - Y) for x, y in pts) / sum((x - X) ** 2 for x, _ in pts), float(b)) and isclose(sqrt(sum((y - Y) ** 2 for _, y in pts) / 4), sy)
    return P(f"Өгөгдлийн $\\bar{{x}} = {X}$, $\\bar{{y}} = {Y}$, стандарт хазайлт нь $s_x = {sx}$, $s_y = {sy}$, мөн $r = {d(r)}$. Хамгийн бага квадратын шулууны налалт $b = r \\cdot \\frac{{s_y}}{{s_x}}$. Шулууны тэгшитгэлийг $y = bx + a$ хэлбэрээр бичээрэй.", f"Some data have $\\bar{{x}} = {X}$, $\\bar{{y}} = {Y}$, standard deviations $s_x = {sx}$, $s_y = {sy}$, and $r = {d(r)}$. The slope of the least-squares line is $b = r \\cdot \\frac{{s_y}}{{s_x}}$. Write the equation of the line in the form $y = bx + a$.",
             eq(b, a), [(eq(b, Y), "mean-point", ("$\\bar{y}$ нь огтлол биш. $a = \\bar{y} - b\\bar{x}$.", "$\\bar{y}$ is not the intercept. $a = \\bar{y} - b\\bar{x}$.")), (eq(b, Y + b * X), "sign", ("$a = \\bar{y} - b\\bar{x}$. Хасахын оронд нэмжээ.", "$a = \\bar{y} - b\\bar{x}$. This added instead of subtracting.")), (eq(r, Y - r * X), "other-value", ("$r$-ийг налалт болгожээ. $\\frac{s_y}{s_x}$-ээр үржүүлнэ.", "$r$ was used as the slope. Multiply it by $\\frac{s_y}{s_x}$."))],
             (f"$b = {d(r)} \\cdot \\frac{{{sy}}}{{{sx}}} = {d(b)}$. $a = {Y} - {b_(b)} \\cdot {X} = {d(a)}$. Тэгшитгэл нь {eq(b, a)}.", f"$b = {d(r)} \\cdot \\frac{{{sy}}}{{{sx}}} = {d(b)}$. $a = {Y} - {b_(b)} \\cdot {X} = {d(a)}$. The equation is {eq(b, a)}."),
             ("Налалтыг олоод, шулуун үргэлж дайрдаг цэгийг ашиглаарай.", "After the slope, use the point that the line always passes through."), [ck(f"{s_(r)}*{sy}/{sx}", b), ck(f"{Y}-{s_(b)}*{X}", a)])


@D.kind("multi-step", 3, [((1, 2, 3, 4, 5), (3, 6, 5, 8, 8)), ((2, 4, 6, 8), (20, 17, 13, 10)), ((1, 2, 4, 5), (4, 3, 9, 8))])
def _(x, y):
    p = list(zip(x, y))
    X, Y, xx, xy, yy = sums(p)
    b, a = ls(p)
    t = xyt(x, y)
    fm = "b = \\frac{\\sum (x - \\bar{x})(y - \\bar{y})}{\\sum (x - \\bar{x})^2}"
    e = Q(y[-1] - y[0], x[-1] - x[0])
    ea = y[0] - e * x[0]
    dv = lambda z, M: cs_(d(v - M) for v in z)
    ends = [(eq(e, ea), "misread", ("Энэ нь эхний ба сүүлийн цэгийг холбосон шулуун.", "That is the line through the first and the last point."))] if fin(e) and fin(ea) and e != b else []
    return P(f"Хамгийн бага квадратын шулууны налалт ${fm}$. Хүснэгтийн өгөгдлийн шулууныг $y = bx + a$ хэлбэрээр бичээрэй.{t[0]}", f"The slope of the least-squares line is ${fm}$. Write the line for the data in the table in the form $y = bx + a$.{t[1]}",
             eq(b, a), ends + [(eq(b, Y), "mean-point", ("$\\bar{y}$ нь огтлол биш. $a = \\bar{y} - b\\bar{x}$.", "$\\bar{y}$ is not the intercept. $a = \\bar{y} - b\\bar{x}$.")), (eq(b, Y + b * X), "sign", ("$a = \\bar{y} - b\\bar{x}$. Хасахын оронд нэмжээ.", "$a = \\bar{y} - b\\bar{x}$. This added instead of subtracting.")), (eq(-b, Y + b * X), "sign", ("Налалтын тэмдэг эсрэг байна. Хазайлтуудын үржвэрийн тэмдгийг шалгаарай.", "The slope has the wrong sign. Check the signs of the products of deviations."))],
             (f"$\\bar{{x}} = {d(X)}$, $\\bar{{y}} = {d(Y)}$. Хазайлтууд: ${dv(x, X)}$ ба ${dv(y, Y)}$. $b = \\frac{{{d(xy)}}}{{{d(xx)}}} = {d(b)}$, $a = {d(Y)} - {b_(b)} \\cdot {d(X)} = {d(a)}$.", f"$\\bar{{x}} = {d(X)}$, $\\bar{{y}} = {d(Y)}$. The deviations are ${dv(x, X)}$ and ${dv(y, Y)}$. $b = \\frac{{{d(xy)}}}{{{d(xx)}}} = {d(b)}$, $a = {d(Y)} - {b_(b)} \\cdot {d(X)} = {d(a)}$."),
             ("Хоёр дунджийг олж, хазайлтуудыг мөрөөр нь бичээрэй.", "Find the two means and write the deviations in rows."), [ck(f"{sxy(p)}/{sxx(x)}", b), ck(f"{s_(b)}*{s_(X)}+{s_(a)}", Y)])


@D.kind("figure", 2, [([(1, 5), (2, 4), (4, 7), (5, 8)], 1, 1), ([(1, 6), (3, 5), (4, 1), (6, 2)], -1, 10), ([(1, 5), (2, 8), (3, 8), (4, 11)], 2, 1)])
def _(p, b, a0):
    X, Y, *_r = sums(p)
    a = Y - b * X
    n = len(p)
    e = [y - b * x - a0 for x, y in p]
    mv = Q(sum(e), n)
    assert mv.q == 1 and mv != 0 and a == a0 + mv and all(sse(p, b, a) < sse(p, b, a + Q(t, 10)) for t in (-1, 1))
    return P(f"Зурагт $\\hat{{y}} = {ln(b, a0)}$ шулуун байна. Налалтыг нь хэвээр үлдээж, зөрөөнүүдийн квадратын нийлбэр хамгийн бага болтол шулууныг дээш эсвэл доош шилжүүлэв. Шинэ шулууны тэгшитгэлийг $y = bx + a$ хэлбэрээр бичээрэй.", f"The figure shows the line $\\hat{{y}} = {ln(b, a0)}$. It is moved up or down, with the same slope, until the sum of the squared residuals is as small as possible. Write the equation of the new line in the form $y = bx + a$.",
             eq(b, a), [(eq(b, a0 - mv), "sign", ("Шулууныг эсрэг тийш шилжүүлжээ. Зөрөөний дундаж ямар тэмдэгтэй вэ?", "The line was moved the wrong way. What is the sign of the mean residual?")), (eq(b, a0 + sum(e)), "other-value", ("Зөрөөнүүдийн нийлбэрээр шилжүүлжээ. Дунджаар нь шилжүүлнэ.", "The line was moved by the sum of the residuals. Move it by their mean.")), (eq(b, a0), "other-value", ("Энэ нь анхны шулуун. Түүний зөрөөнүүдийн дундаж $0$ биш.", "That is the first line. The mean of its residuals is not $0$."))],
             (f"Зөрөөнүүд: ${cs_(e)}$, дундаж нь ${d(mv)}$. Дундаж нь $0$ болоход шулуун $(\\bar{{x}},\\ \\bar{{y}})$ цэгийг дайрна. Тиймээс $a = {a0} + {b_(mv)} = {d(a)}$.", f"The residuals are ${cs_(e)}$ with mean ${d(mv)}$. When the mean is $0$ the line passes through $(\\bar{{x}},\\ \\bar{{y}})$. So $a = {a0} + {b_(mv)} = {d(a)}$."),
             ("Хамгийн сайн байрлалд зөрөөнүүдийн дундаж хэд байх вэ?", "What is the mean of the residuals in the best position?"), [ck(f"({'+'.join(f'({y}-({b})*{x})' for x, y in p)})/{n}", a)], fig=sc(p, (0, 8), (0, 12), *XY, lines=[(b, a0)]))


@D.kind("modelling", 3, [
    ((60, 66, 72), (74, 78, 85), ("Нэмэлт хичээлд суугаагүй сурагчийн $x = 0$, суусан сурагчийн $x = 1$. $y$ нь шалгалтын оноо.", "Pupils who did not go to the extra lessons have $x = 0$, those who did have $x = 1$. $y$ is the exam score.")),
    ((9, 8, 10, 9), (7, 6), ("Орондоо утас оруулдаггүй хүний $x = 0$, оруулдаг хүний $x = 1$. $y$ нь унтсан цаг.", "People who do not take their phone to bed have $x = 0$, those who do have $x = 1$. $y$ is the hours slept.")),
    ((20, 25), (31, 35, 30, 32), ("Бордоогүй ургамлын $x = 0$, бордсон ургамлын $x = 1$. $y$ нь сантиметрээр хэмжсэн өндөр.", "Plants without fertiliser have $x = 0$, those with it have $x = 1$. $y$ is the height in centimetres."))])
def _(u, v, st):
    p = [(0, y) for y in u] + [(1, y) for y in v]
    b, a = ls(p)
    mu, mv = Q(sum(u), len(u)), Q(sum(v), len(v))
    assert (b, a) == (mv - mu, mu)
    j = lambda s: f"${cs_(s)}$"
    t = T(["$x$", "$y$"], ["$x$", "$y$"], [["$0$", j(u)], ["$1$", j(v)]])
    return P(f"{st[0]} Хамгийн бага квадратын шулууны тэгшитгэлийг $y = bx + a$ хэлбэрээр бичээрэй.{t[0]}", f"{st[1]} Write the equation of the least-squares line in the form $y = bx + a$.{t[1]}",
             eq(b, a), [(eq(-b, mv), "sign", ("Бүлгүүдийг сольжээ. $x = 0$ үед шулуун эхний бүлгийн дунджийг өгнө.", "The groups are swapped. At $x = 0$ the line gives the mean of the first group.")), (eq(mv, mu), "other-value", ("Налалт нь хоёр дахь бүлгийн дундаж биш, хоёр дунджийн ялгавар.", "The slope is not the second mean but the difference of the two means.")), (eq(b, mv), "other-value", ("Огтлол нь $x = 0$ бүлгийн дундаж байна.", "The intercept is the mean of the group with $x = 0$."))],
             (f"$x$ ердөө хоёр утга авах тул шулуун бүлэг бүрийн дунджийг дайрахад квадратуудын нийлбэр хамгийн бага. Дунджууд ${d(mu)}$ ба ${d(mv)}$. $a = {d(mu)}$, $b = {d(mv)} - {d(mu)} = {d(b)}$.", f"$x$ takes only two values, so the squares are least when the line passes through the mean of each group. The means are ${d(mu)}$ and ${d(mv)}$. $a = {d(mu)}$, $b = {d(mv)} - {d(mu)} = {d(b)}$."),
             ("Нэг $x$ дээр хэд хэдэн $y$ байвал хамгийн сайн таамаглал нь юу вэ?", "For several values of $y$ at the same $x$, what is the best prediction?"), [ck(f"{sxy(p)}/{sxx([q for q, _ in p])}", b), ck(f"({'+'.join(map(str, u))})/Integer({len(u)})", a)])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Шулуунаар таамаглах", "Predicting with the line"),
         ("$\\hat{y}$ нь таамагласан, $y$ нь ажигласан утга. Зөрөө нь $y - \\hat{y}$.", "$\\hat{y}$ is the predicted value and $y$ the actual one. The residual is $y - \\hat{y}$."),
         ("Шулуунаар таамаглаж, коэффициент бүрийн утгыг нөхцөлд нь тайлбарлах.", "Predict with a line and use the meaning of its coefficients in context."),
         ("Налалт нь $x$ нэгээр өсөхөд $\\hat{y}$ хэдээр өөрчлөгдөхийг хэлнэ.", "The slope tells how much $\\hat{y}$ changes when $x$ grows by one."))


@E.kind("recall", 1, [(70, 4, 6, 8, 0), (45, -3, 10, 7, 1), (120, "2.5", 20, 26, 2)])
def _(c, b, h, X, k):
    b = Q(b)
    v = c + b * (X - h)
    st = [("$x$ нь хичээллэсэн цаг, $y$ нь оноо", "Let $x$ be the hours studied and $y$ the score"), ("$x$ нь температур (°C), $y$ нь зарсан цай (аяга)", "Let $x$ be the temperature (°C) and $y$ the number of cups of tea sold"), ("$x$ нь сурталчилгааны хуудасны тоо, $y$ нь ирсэн хүний тоо", "Let $x$ be the number of posters and $y$ the number of visitors")][k]
    g = f"{'-' if b < 0 else '+'} {d(abs(b))}"
    return P(f"{st[0]}. Хамгийн бага квадратын шулуун нь $\\hat{{y}} = {c} {g}(x - {h})$, харин $x$ утгуудын дундаж $\\bar{{x}} = {X}$. $\\bar{{y}}$-г олоорой.", f"{st[1]}. The least-squares line is $\\hat{{y}} = {c} {g}(x - {h})$, and the mean of the $x$-values is $\\bar{{x}} = {X}$. Find $\\bar{{y}}$.",
             D_(v), w((c, "other-value", (f"Энэ нь $x = {h}$ үеийн таамаглал. Харин $\\bar{{x}} = {X}$.", f"That is the prediction at $x = {h}$, but $\\bar{{x}} = {X}$.")), (c - b * h, "other-value", ("Энэ нь $x = 0$ үеийн утга.", "That is the value at $x = 0$.")), (c - b * (X - h), "sign"), f=D_),
             (f"Шулуун $(\\bar{{x}},\\ \\bar{{y}})$ цэгийг дайрна. $\\bar{{y}} = {c} {g} \\cdot {b_(X - h)} = {d(v)}$.", f"The line passes through $(\\bar{{x}},\\ \\bar{{y}})$. $\\bar{{y}} = {c} {g} \\cdot {b_(X - h)} = {d(v)}$."),
             ("Хамгийн бага квадратын шулуун ямар цэгийг үргэлж дайрдаг вэ?", "Through what point does a least-squares line always pass?"), [ck(f"{c}+{s_(b)}*({X}-{h})", v)])


@E.kind("compare", 1, [(42, 5, (6, 80), (3, 68), (("Ану", "Anu"), ("Бат", "Bat")), 0), (150, -4, (5, 121), (10, 104), (("Тулга", "Tulga"), ("Номин", "Nomin")), 1), (40, 6, (7, 71), (4, 59), (("Сараа", "Saraa"), ("Дорж", "Dorj")), 2)])
def _(a, b, p, q, nm, k):
    pr = [a + b * p[0], a + b * q[0]]
    e = [p[1] - pr[0], q[1] - pr[1]]
    ans = max(e) if k == 0 else min(e)
    i = e.index(ans)
    # the one who looks best (or worst) by the raw value is not the answer
    assert e[0] != e[1] and (max if k == 0 else min)((0, 1), key=lambda j: (p, q)[j][1]) != i
    study = lambda ask: (f"Хичээллэсэн $x$ цагаас хамаарах оноог $\\hat{{y}} = {ln(b, a)}$ шулуунаар таамаглана. {nm[0][0]} ${p[0]}$ цаг хичээллээд ${p[1]}$ оноо, {nm[1][0]} ${q[0]}$ цаг хичээллээд ${q[1]}$ оноо авчээ. {ask[0]}", f"The score is predicted from the hours studied $x$ by the line $\\hat{{y}} = {ln(b, a)}$. {nm[0][1]} studied for ${p[0]}$ hours and scored ${p[1]}$. {nm[1][1]} studied for ${q[0]}$ hours and scored ${q[1]}$. {ask[1]}")
    st = [study(("Таамаглалаасаа илүү их давсан сурагчийн зөрөөг бичээрэй.", "Write the residual of the pupil who beat the prediction by more.")),
          (f"$x$ долоо хоног бэлтгэсэн хүн нэг тойргийг $\\hat{{y}} = {ln(b, a)}$ секундэд гүйнэ гэж таамаглана. {nm[0][0]} ${p[0]}$ долоо хоног бэлтгээд ${p[1]}$ секундэд, {nm[1][0]} ${q[0]}$ долоо хоног бэлтгээд ${q[1]}$ секундэд гүйжээ. Таамаглалаасаа илүү их хурдалсан хүний зөрөөг бичээрэй.", f"After $x$ weeks of training a runner is predicted to need $\\hat{{y}} = {ln(b, a)}$ seconds for a lap. {nm[0][1]} trained for ${p[0]}$ weeks and needed ${p[1]}$ seconds. {nm[1][1]} trained for ${q[0]}$ weeks and needed ${q[1]}$ seconds. Write the residual of the runner who beat the prediction by more."),
          study(("Таамаглалаасаа илүү их хоцорсон сурагчийн зөрөөг бичээрэй.", "Write the residual of the pupil who fell short of the prediction by more."))][k]
    return P(*st, N(ans), w((e[1 - i], "other-value", ("Энэ нь нөгөө хүний зөрөө. Түүнийх таамаглалдаа илүү ойр.", "That is the residual of the other person, which is closer to the prediction.")), (-ans, "residual-reversed"), (abs(e[0] - e[1]), "other-value", ("Энэ нь хоёр зөрөөний ялгавар.", "That is the difference of the two residuals.")), (pr[i], "other-value", ("Энэ нь таамагласан утга.", "That is the predicted value."))),
             (f"{nm[0][0]}: ${p[1]} - {pr[0]} = {e[0]}$. {nm[1][0]}: ${q[1]} - {pr[1]} = {e[1]}$. Хариу ${ans}$.", f"{nm[0][1]}: ${p[1]} - {pr[0]} = {e[0]}$. {nm[1][1]}: ${q[1]} - {pr[1]} = {e[1]}$. The answer is ${ans}$."),
             ("Хүн тус бүрийн таамагласан утгыг эхлээд олоорой.", "Find the predicted value for each person first."), [ck(f"{'Max' if k == 0 else 'Min'}({p[1]}-({a}+({b})*{p[0]}),{q[1]}-({a}+({b})*{q[0]}))", ans)])


@E.kind("find-the-mistake", 2, [(4, 20, (10, 20), (50, 110), 10, 15, ("Мөнхөө", "Munkhuu")), (-6, 140, (10, 20), (10, 90), 10, 15, ("Энхжин", "Enkhjin")), (2, 22, (4, 14), (28, 52), 2, 9, ("Билгүүн", "Bilguun"))])
def _(b, a, x, y, ys, x2, nm):
    x1 = x[0]
    y1, y2 = b * x1 + a, b * x2 + a
    f = sc([(x1, y1), (x2, y2)], x, y, *XY, 1, ys, lines=[(b, a)])
    return P(f"Зурагт хамгийн бага квадратын шулуун ба түүн дээрх хоёр цэгийг үзүүлэв. {nm[0]}: «Шулуун босоо тэнхлэгийг $y = {y1}$ дээр огтолж байгаа тул $a = {y1}$». Алдааг засаж, шулууныг $y = bx + a$ хэлбэрээр бичээрэй.", f"The figure shows a least-squares line and two points on it. {nm[1]} says: “The line meets the vertical axis at $y = {y1}$, so $a = {y1}$.” Correct the mistake and write the line in the form $y = bx + a$.",
             eq(b, a), [(eq(b, y1), "misread", (f"Зургийн зүүн захад $x = {x1}$ байна, $x = 0$ биш.", f"At the left edge of the figure $x = {x1}$, not $x = 0$.")), (eq(b, y1 + b * x1), "sign", ("$x = 0$ руу буцахдаа эсрэг тийш явжээ.", "Going back to $x = 0$ went the wrong way.")), (eq(-b, a), "sign", ("Налалтын тэмдэг эсрэг байна. Шулуун өгсөж байна уу, уруудаж байна уу?", "The slope has the wrong sign. Does the line rise or fall?"))],
             (f"$b = \\frac{{{y2} - {y1}}}{{{x2} - {x1}}} = {b}$. $x = {x1}$ үед $y = {y1}$ тул $a = {y1} - {b_(b)} \\cdot {x1} = {a}$. Зургийн $x$ тэнхлэг $0$-ээс эхлээгүй байна.", f"$b = \\frac{{{y2} - {y1}}}{{{x2} - {x1}}} = {b}$. At $x = {x1}$ we have $y = {y1}$, so $a = {y1} - {b_(b)} \\cdot {x1} = {a}$. The $x$-axis of the figure does not start at $0$."),
             ("$x$ тэнхлэг хэдээс эхэлж байна вэ?", "At what number does the $x$-axis start?"), [ck(f"Rational({y2}-({y1}),{x2}-{x1})", b), ck(f"{y1}-({b})*{x1}", a)], fig=f)


@E.kind("figure", 2, [(5, 40, (4, 75), 3, ("Анужин", "Anujin")), (10, 20, (3, 40), 4, ("Ганбат", "Ganbat")), (5, 30, (6, 45), 2, ("Марал", "Maral"))])
def _(b, a, A_, h, nm):
    x, y = A_
    e = y - b * x - a
    v = y + b * h
    f = sc([(x, y, "A")], (0, 10), (0, 100), HRS, SC, 1, 5, lines=[(b, a)])
    below = ("доор", "below") if e < 0 else ("дээр", "above")
    return P(f"Зурагт оноог таамаглах шулуун байна. {nm[0]} шалгалт өгөхөд $A$ цэг гарчээ. Дараагийн шалгалтад ${h}$ цаг илүү хичээллээд, шулуунаас мөн ийм зайд {below[0]} нь байвал хэдэн оноо авах вэ?", f"The figure shows a line that predicts the score. Point $A$ is the result of {nm[1]}. For the next exam {nm[1]} studies ${h}$ hours more and again ends up the same distance {below[1]} the line. What is the new score?",
             N(v), w((b * (x + h) + a, "other-value", ("Энэ нь шулуун дээрх утга. Шулуунаас зөрөх зайг тооцоогүй байна.", "That is the value on the line. The distance from the line was left out.")), (y + h, "arith", ("Нэг цагт нэг оноо нэмжээ. Налалтыг зургаас уншаарай.", "This adds one point per hour. Read the slope from the figure.")), (b * (x + h) + a - e, "sign", ("Цэгийг шулууны нөгөө талд байрлуулжээ.", "This puts the point on the other side of the line."))),
             (f"Шулуун нэг цагт ${b}$ оноогоор өснө. Зөрөө хэвээр тул оноо ч төдий чинээ өснө: ${y} + {b} \\cdot {h} = {v}$.", f"The line rises by ${b}$ points per hour. The residual stays the same, so the score rises just as much: ${y} + {b} \\cdot {h} = {v}$."),
             ("Зөрөө хэвээр бол цэг шулуунтай зэрэг хэдээр дээшлэх вэ?", "If the residual stays the same, how far does the point rise together with the line?"), [ck(f"{b}*({x}+{h})+{a}+({e})", v)], fig=f)


@E.kind("multi-step", 3, [(60, 10, 64, 12, "0.5", 80, "y"), (70, 8, 72, 10, "0.6", 58, "y"), (50, 10, 60, 15, "0.4", 70, "r")])
def _(X, sx, Y, sy, r, x, ask):
    r = Q(r)
    k = Q(x - X, sx)
    v = Y + r * k * sy
    assert v == Y + r * Q(sy, sx) * (x - X)  # the least-squares line itself
    base = (f"Явцын шалгалтын дундаж ${X}$, стандарт хазайлт ${sx}$. Эцсийн шалгалтын дундаж ${Y}$, стандарт хазайлт ${sy}$. $x$ нь дунджаасаа $k$ стандарт хазайлтаар зөрвөл $\\hat{{y}}$ нь дунджаасаа $r \\cdot k$ стандарт хазайлтаар зөрнө.",
            f"The midterm has mean ${X}$ and standard deviation ${sx}$. The final exam has mean ${Y}$ and standard deviation ${sy}$. If $x$ is $k$ standard deviations from its mean, then $\\hat{{y}}$ is $r \\cdot k$ standard deviations from its mean.")
    calc = f"k = \\frac{{{x} - {X}}}{{{sx}}} = {d(k)}"
    if ask == "y":
        return P(f"{base[0]} $r = {d(r)}$ бол явцын шалгалтад ${x}$ оноо авсан сурагчийн эцсийн шалгалтын оноог таамаглаарай.", f"{base[1]} Here $r = {d(r)}$. Predict the final score of a pupil who got ${x}$ in the midterm.",
                 D_(v), w((Y + k * sy, "other-value", ("$r$-ээр үржүүлээгүй байна. Ийм таамаглал $r = 1$ үед л гарна.", "The factor $r$ is missing. This is right only when $r = 1$.")), (Y - r * k * sy, "sign"), (Y + r * k * sx, "other-value", ("Эцсийн шалгалтын стандарт хазайлтыг авах ёстой.", "The standard deviation of the final exam should be used.")), f=D_),
                 (f"${calc}$. $\\hat{{y}} = {Y} + {d(r)} \\cdot {b_(k)} \\cdot {sy} = {d(v)}$. Стандарт хазайлтаар бодоход таамаглал дундаждаа ойртож байна.", f"${calc}$. $\\hat{{y}} = {Y} + {d(r)} \\cdot {b_(k)} \\cdot {sy} = {d(v)}$. Counted in standard deviations, the prediction is closer to the mean."),
                 ("Эхлээд явцын оноо дунджаасаа хэдэн стандарт хазайлтаар зөрснийг олоорой.", "First find how many standard deviations the midterm score is from its mean."), [ck(f"{Y}+{s_(r)}*Rational({x}-{X},{sx})*{sy}", v)])
    u = (v - Y) / sy
    return P(f"{base[0]} Явцын шалгалтад ${x}$ оноо авсан сурагчид ${d(v)}$ оноо таамаглажээ. $r$-ийг олоорой. Аравтын бутархайгаар бичээрэй.", f"{base[1]} For a pupil with ${x}$ in the midterm the prediction is ${d(v)}$. Find $r$. Write a decimal.",
             D_(r), w((u, "other-value", ("Энэ нь $\\hat{y}$ дунджаасаа хэдэн стандарт хазайлтаар зөрснийг хэлнэ. Үүнийг $k$-д хуваана.", "That is how many standard deviations $\\hat{y}$ is from its mean. Divide it by $k$.")), ((v - Y) / (x - X), "other-value", ("Энэ нь шулууны налалт. Стандарт хазайлтуудыг тооцоогүй байна.", "That is the slope of the line. The standard deviations were left out.")), (r * r, "other-value", ("Энэ нь $r^2$.", "That is $r^2$.")), f=D_),
             (f"${calc}$. Таамаглал дунджаасаа $\\frac{{{d(v)} - {Y}}}{{{sy}}} = {d(u)}$ стандарт хазайлтаар зөрнө. $r = \\frac{{{d(u)}}}{{{d(k)}}} = {d(r)}$.", f"${calc}$. The prediction is $\\frac{{{d(v)} - {Y}}}{{{sy}}} = {d(u)}$ standard deviations from its mean. $r = \\frac{{{d(u)}}}{{{d(k)}}} = {d(r)}$."),
             ("Хоёр оноог хоёуланг нь стандарт хазайлтын тоогоор илэрхийлээрэй.", "Express both scores as a number of standard deviations."), [ck(f"({s_(v)}-{Y})/{sy}/Rational({x}-{X},{sx})", r)])


@E.kind("modelling", 2, [(6, -30, 25, 12, 1500, 0), (-2, 90, -15, 10, 300, 1), (3, 40, 60, 15, 1200, 2)])
def _(b, a, x, e, c, k):
    y = b * x + a
    v = (y + e) * c
    st = [(f"Өдөрт зарах зайрмагны тоог температураас $\\hat{{y}} = {ln(b, a)}$ гэж таамаглана. Маргааш ${x}$ °C. Нэг зайрмагны өртөг ${c}$ ₮.", f"The number of ice creams sold in a day is predicted from the temperature by $\\hat{{y}} = {ln(b, a)}$. Tomorrow it will be ${x}$ °C. One ice cream costs the seller ${c}$ ₮."),
          (f"Өдөрт зарах цайны аяганы тоог температураас $\\hat{{y}} = {ln(b, a)}$ гэж таамаглана. Маргааш ${x}$ °C. Нэг аяга цайны өртөг ${c}$ ₮.", f"The number of cups of tea sold in a day is predicted from the temperature by $\\hat{{y}} = {ln(b, a)}$. Tomorrow it will be ${x}$ °C. One cup of tea costs the seller ${c}$ ₮."),
          (f"Гуанзанд зарах хоолны тоог урьдчилсан захиалгын тооноос $\\hat{{y}} = {ln(b, a)}$ гэж таамаглана. Маргааш ${x}$ захиалга бий. Нэг хоолны өртөг ${c}$ ₮.", f"The number of meals a canteen sells is predicted from the number of orders placed in advance by $\\hat{{y}} = {ln(b, a)}$. There are ${x}$ orders for tomorrow. One meal costs the canteen ${c}$ ₮.")][k]
    t = lambda q: (f"${big(q)}$ төгрөг", f"${big(q)}$ tugriks")
    return P(f"{st[0]} Таамаглалын ердийн алдаа $\\pm {e}$. Борлуулалт ийм хэмжээгээр илүү гарсан ч хүрэлцэхээр бэлтгэхэд хэдэн төгрөг хэрэгтэй вэ?", f"{st[1]} The typical error of the prediction is $\\pm {e}$. How many tugriks are needed to prepare enough even if sales are that much higher than predicted?",
             t(v), [(t(y * c), "other-value", ("Ердийн алдааг нэмээгүй байна.", "The typical error was not added.")), (t((y - e) * c), "sign", ("Алдааг хасжээ. Борлуулалт их байхад ч хүрэлцэх ёстой.", "The error was subtracted. There must be enough even when sales are high.")), (t(y * c + e), "arith", ("Алдааг төгрөгт нэмжээ. Эхлээд тоо ширхэгт нь нэмнэ.", "The error was added to the money. Add it to the number of items first."))],
             (f"$\\hat{{y}} = {d(b)} \\cdot {b_(x)} {'-' if a < 0 else '+'} {abs(a)} = {y}$. Алдааг нэмбэл ${y} + {e} = {y + e}$. ${y + e} \\cdot {c} = {big(v)}$ төгрөг.", f"$\\hat{{y}} = {d(b)} \\cdot {b_(x)} {'-' if a < 0 else '+'} {abs(a)} = {y}$. With the error it is ${y} + {e} = {y + e}$. ${y + e} \\cdot {c} = {big(v)}$ tugriks."),
             ("Таамаглал дээр ердийн алдааг нэмбэл хэд болох вэ?", "What is the prediction plus the typical error?"), [ck(f"(({b})*({x})+({a})+{e})*{c}", v)])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Зөрөө ба шулууны чанар", "Residuals and how good the line is"),
          ("Шулууныг үлдээсэн зөрөөгөөр нь дүгнэнэ.", "Judge a line by the residuals it leaves."),
          ("Зөрөөний график, $r^2$, шулуунд хүчтэй нөлөөлөх цэгээр шулууны чанарыг дүгнэх.", "Judge a line by its residual plot, by $r^2$ and by influential points."),
          ("$r^2$ нь $y$-ийн хэлбэлзлийн шулуунаар тайлбарлагдах хэсэг. Үлдсэн $1 - r^2$ хэсэг нь зөрөөнд үлдэнэ.", "$r^2$ is the part of the variation in $y$ explained by the line. The rest, $1 - r^2$, stays in the residuals."))


@G_.kind("find-the-mistake", 1, [([(1, 1), (2, 7), (3, 9), (4, 7), (5, 11)], 2, 1, 3, 2), ([(1, 10), (2, 5), (6, 2), (7, 2), (8, 2)], -1, 9, 1, 2), ([(1, 4), (3, 4), (4, 5), (6, 10), (8, 11)], 1, 2, 3, 3)])
def _(p, b, a, j, bad):
    e = [y - b * x - a for x, y in p]
    assert bad != e[j]
    t = T(*(["$x$"] + [N(q[0]) for q in p],) * 2, [[("Зөрөө", "Residual")] + [N(bad if i == j else z) for i, z in enumerate(e)]])
    x, y = p[j]
    v, pr = e[j], b * x + a
    wrong = ("Тэмдэг нь буруу. Цэг шулуунаас дээш үү, доош уу?", "The sign is wrong. Is the point above or below the line?") if bad == -v else ("Энэ нь хүснэгтийн буруу тоо өөрөө. $y - \\hat{y}$ гэж дахин бодоорой.", "That is the wrong number itself. Work out $y - \\hat{y}$ again.")
    return P(f"Зурагт өгөгдөл ба $\\hat{{y}} = {ln(b, a)}$ шулуун байна. Зөрөөнүүдийн хүснэгтэд нэг тоо буруу. Түүний оронд бичих зөв тоог олоорой.{t[0]}", f"The figure shows some data and the line $\\hat{{y}} = {ln(b, a)}$. One number in the table of residuals is wrong. Find the right number that should replace it.{t[1]}",
             N(v), w((bad, "residual-reversed", wrong), (y, "other-value", ("Энэ нь ажигласан утга.", "That is the actual value.")), (pr, "other-value", ("Энэ нь таамагласан утга.", "That is the predicted value.")), (v - 1, "arith")),
             (f"$x = {x}$ үед $y = {y}$, $\\hat{{y}} = {pr}$. Зөрөө нь ${y} - {b_(pr)} = {v}$. Бусад дөрөв нь зөв.", f"At $x = {x}$ we have $y = {y}$ and $\\hat{{y}} = {pr}$. The residual is ${y} - {b_(pr)} = {v}$. The other four are right."),
             ("Шулуунаас дээш байгаа цэгийн зөрөө ямар тэмдэгтэй вэ?", "What sign has the residual of a point above the line?"), [ck(f"{y}-(({b})*{x}+({a}))", v)], fig=sc(p, (0, 10), (0, 12), *XY, lines=[(b, a)]))


@G_.kind("figure", 2, [([1, -1, 1, 1, -3, 2, -5, 4], 3, 10, 7), ([1, -1, -1, 1, 4, -5, -2, 3], 5, 20, 6), ([1, 1, -1, -1, -5, 4, 3, -2], 4, 15, 8)])
def _(e, b, a, x):
    p = [(i + 1, t) for i, t in enumerate(e)]
    assert ls([(i, b * i + a + t) for i, t in p]) == (b, a)
    near, far = max(abs(t) for t in e[:4]), max(abs(t) for t in e[4:])
    y = b * x + a
    g = lambda r: f"${y - r} \\le y \\le {y + r}$"
    ma = "Max(" + ",".join(f"Abs({t})" for t in e[4:]) + ")"
    return P(f"$x$ нь хүргэлтийн зай (км), $y$ нь хугацаа (минут). Зурагт $\\hat{{y}} = {ln(b, a)}$ шулууны зөрөөнүүд байна. ${x}$ км-ийн хүргэлтэд $x \\ge 5$ үеийн хамгийн том алдаа хоёр тийшээ гарч болно гэж үзье. $y$-ийн боломжит утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"Let $x$ be the distance of a delivery (km) and $y$ its time (minutes). The figure shows the residuals of the line $\\hat{{y}} = {ln(b, a)}$. For a delivery of ${x}$ km allow, in both directions, the largest error seen for $x \\ge 5$. Write the possible times as a double inequality for $y$.",
             g(far), [(g(near), "misread", ("Ойрын хүргэлтийн алдааг авчээ. $x \\ge 5$ үед алдаа илүү том.", "The error of the short deliveries was used. For $x \\ge 5$ the errors are larger.")), (g(far - 1), "misread", ("Хамгийн том алдаа үүнээс их. Сөрөг зөрөөний хэмжээг ч үзээрэй.", "The largest error is greater than this. Look at the size of the negative residuals too.")), (f"${-far} \\le y \\le {far}$", "other-value", ("Энэ нь зөрөөний хязгаар. Таамаглалыг нэмнэ.", "Those are the limits for the residual. Add the prediction."))],
             (f"$\\hat{{y}} = {b} \\cdot {x} + {a} = {y}$. $x \\ge 5$ үед хамгийн том алдаа ${far}$. ${y} - {far} = {y - far}$, ${y} + {far} = {y + far}$.", f"$\\hat{{y}} = {b} \\cdot {x} + {a} = {y}$. For $x \\ge 5$ the largest error is ${far}$. ${y} - {far} = {y - far}$, ${y} + {far} = {y + far}$."),
             ("Таамаглалыг олоод, зургийн баруун хагасаас хамгийн том алдааг уншаарай.", "Find the prediction, then read the largest error from the right half of the figure."), [ck(f"{b}*{x}+{a}-{ma}", y - far), ck(f"{b}*{x}+{a}+{ma}", y + far)], fig=sc(p, (0, 9), (-6, 6), *XE))


@G_.kind("reverse", 1, [(64, -3, 50, 0), (49, "0.5", 12, 0), (19, -2, 85, 1)])
def _(q, b, a, left):
    b = Q(b)
    r2 = Q(100 - q if left else q, 100)
    s = -1 if b < 0 else 1
    r = s * Q(int(round(100 * sqrt(r2))), 100)
    assert r * r == r2
    st = (f"$y$-ийн хэлбэлзлийн ${q}\\%$ нь тайлбарлагдахгүй үлдэнэ", f"It leaves ${q}\\%$ of the variation in $y$ unexplained") if left else (f"Энэ шулуун $y$-ийн хэлбэлзлийн ${q}\\%$-ийг тайлбарлана", f"It explains ${q}\\%$ of the variation in $y$")
    pre = (f"Тайлбарласан хэсэг $100\\% - {q}\\% = {100 - q}\\%$. ", f"The explained part is $100\\% - {q}\\% = {100 - q}\\%$. ") if left else ("", "")
    return P(f"Хамгийн бага квадратын шулуун $\\hat{{y}} = {ln(b, a)}$. {st[0]}. $r$-ийг олоорой. Аравтын бутархайгаар бичээрэй.", f"The least-squares line is $\\hat{{y}} = {ln(b, a)}$. {st[1]}. Find $r$. Write a decimal.",
             D_(r), w((-r, "sign", ("$r$ нь налалттай ижил тэмдэгтэй байна.", "$r$ has the same sign as the slope.")), (s * r2, "other-value", ("Язгуур гаргаагүй байна. $r^2$ нь хэд вэ?", "The square root was not taken. What is $r^2$?")), (s * (1 - r2), "other-value", ("Тайлбарлагдаагүй хэсгийг авчээ. $r^2$ нь тайлбарласан хэсэг.", "The unexplained part was used. $r^2$ is the explained part.")), (b, "other-value", ("Энэ нь налалт.", "That is the slope.")), f=D_),
             (pre[0] + f"$r^2 = {d(r2)}$. Шулуун {'уруудаж' if s < 0 else 'өгсөж'} байгаа тул $r = {d(r)}$.", pre[1] + f"$r^2 = {d(r2)}$. The line {'falls' if s < 0 else 'rises'}, so $r = {d(r)}$."),
             ("$r^2$ нь хэд вэ? Тэмдгийг юунаас мэдэх вэ?", "What is $r^2$? What tells you the sign?"), [ck(f"{s_(r)}**2", Q(q, 100) if not left else 1 - Q(q, 100)), f"{s_(r)}*{s_(b)} > 0"])


@G_.kind("multi-step", 3, [((1, 3, 2, 5, 4),), ((10, 20, 30, 50, 40),), ((10, 6, 4, 8, 2),)])
def _(y):
    p = [(i + 1, v) for i, v in enumerate(y)]
    b, a = ls(p)
    f = [b * x + a for x, _ in p]
    X, Y, xx, xy, yy = sums(p)
    s = sse(p, b, a)
    r2 = 1 - s / yy
    assert r2 == xy ** 2 / (xx * yy) and isclose(rr(p) ** 2, float(r2))
    h = ["$y$"] + [N(v) for v in y]
    t = T(h, h, [["$\\hat{y}$"] + [D_(v) for v in f]])
    v = 100 * r2
    fm = "r^2 = 1 - \\frac{\\sum (y - \\hat{y})^2}{\\sum (y - \\bar{y})^2}"
    e = cs_(d(u - g) for u, g in zip(y, f))
    return P(f"Хүснэгтэд ажигласан $y$ ба хамгийн бага квадратын шулуунаар таамагласан $\\hat{{y}}$ утгууд байна. ${fm}$ томьёог ашиглан шулуун $y$-ийн хэлбэлзлийн хэдэн хувийг тайлбарлахыг олоорой.{t[0]}", f"The table gives the actual values $y$ and the values $\\hat{{y}}$ predicted by the least-squares line. Use the formula ${fm}$ to find what percent of the variation in $y$ the line explains.{t[1]}",
             pc(v), w((100 - v, "other-value", ("Энэ нь тайлбарлагдаагүй үлдсэн хувь.", "That is the percent left unexplained.")), (Q(int(round(1000 * sqrt(r2))), 10), "other-value", ("Энэ нь $|r|$-ийг хувиар бичсэн нь. $r^2$ хэрэгтэй.", "That is $|r|$ written as a percent. $r^2$ is needed.")), (100, "other-value", ("Зөрөөнүүд $0$ биш тул шулуун бүх хэлбэлзлийг тайлбарлахгүй.", "The residuals are not $0$, so the line does not explain everything.")), f=pc),
             (f"$\\bar{{y}} = {d(Y)}$. Зөрөөнүүд ${e}$, квадратуудын нийлбэр ${d(s)}$. Дунджаас хазайсан хазайлтуудын квадратын нийлбэр ${d(yy)}$. $r^2 = 1 - \\frac{{{d(s)}}}{{{d(yy)}}} = {d(r2)}$.", f"$\\bar{{y}} = {d(Y)}$. The residuals are ${e}$, and their squares add up to ${d(s)}$. The squares of the deviations from the mean add up to ${d(yy)}$. $r^2 = 1 - \\frac{{{d(s)}}}{{{d(yy)}}} = {d(r2)}$."),
             ("Хоёр нийлбэрийг тусад нь олоорой: нэг нь зөрөөнийх, нөгөө нь дунджаас хазайх хазайлтынх.", "Find the two sums separately: one for the residuals, one for the deviations from the mean."), [ck(f"100*(1-({'+'.join(f'({u}-{s_(g)})**2' for u, g in zip(y, f))})/{sxx(y)})", v)])


@G_.kind("reverse", 2, [(10, "0.6", 0), (25, "-0.8", 0), (13, None, 5)])
def _(sy, r, e):
    law = ("Зөрөөнүүдийн дисперс нь $y$-ийн дисперсийг $1 - r^2$ тоогоор үржүүлсэнтэй тэнцүү.", "The variance of the residuals equals the variance of $y$ multiplied by $1 - r^2$.")
    if r:
        r = Q(r)
        v = Q(int(round(sy * sqrt(1 - r * r))))
        assert v * v == sy * sy * (1 - r * r)
        return P(f"{law[0]} $y$-ийн стандарт хазайлт ${sy}$, $r = {d(r)}$ бол зөрөөнүүдийн стандарт хазайлт хэд вэ?", f"{law[1]} The standard deviation of $y$ is ${sy}$ and $r = {d(r)}$. What is the standard deviation of the residuals?",
                 D_(v), w((sy * (1 - r * r), "no-square", ("$1 - r^2$-аар дисперсийг үржүүлнэ, стандарт хазайлтыг биш.", "The factor $1 - r^2$ multiplies the variance, not the standard deviation.")), (sy * abs(r), "other-value", ("Энэ нь таамагласан утгуудын стандарт хазайлт.", "That is the standard deviation of the predicted values.")), (v * v, "other-value", ("Энэ нь дисперс. Язгуур гаргаарай.", "That is the variance. Take the square root.")), f=D_),
                 (f"$y$-ийн дисперс ${sy}^2 = {sy * sy}$. Зөрөөнийх ${sy * sy} \\cdot (1 - {d(r * r)}) = {d(v * v)}$. Стандарт хазайлт $\\sqrt{{{d(v * v)}}} = {d(v)}$.", f"The variance of $y$ is ${sy}^2 = {sy * sy}$. For the residuals it is ${sy * sy} \\cdot (1 - {d(r * r)}) = {d(v * v)}$. The standard deviation is $\\sqrt{{{d(v * v)}}} = {d(v)}$."),
                 ("Эхлээд дисперсүүдийг бичээрэй.", "Write down the variances first."), [ck(f"sqrt({sy}**2*(1-{s_(r)}**2))", v)])
    r2 = 1 - Q(e * e, sy * sy)
    v = Q(12, 13)
    assert v * v == r2
    return P(f"{law[0]} $y$-ийн стандарт хазайлт ${sy}$, зөрөөнүүдийнх ${e}$. Шулуун өгсөж байгаа бол $r$ хэд вэ? Хураасан энгийн бутархайгаар бичээрэй.", f"{law[1]} The standard deviation of $y$ is ${sy}$ and that of the residuals is ${e}$. The line rises. What is $r$? Write a fraction in lowest terms.",
             m(v), w((-v, "sign", ("Шулуун өгсөж байгаа тул $r$ эерэг.", "The line rises, so $r$ is positive.")), (r2, "other-value", ("Энэ нь $r^2$. Язгуур гаргаарай.", "That is $r^2$. Take the square root.")), (Q(e, sy), "other-value", ("Энэ нь хоёр стандарт хазайлтын харьцаа. Квадрат нь $1 - r^2$-тай тэнцүү.", "That is the ratio of the two standard deviations. Its square equals $1 - r^2$.")), f=m),
             (f"$1 - r^2 = \\frac{{{e * e}}}{{{sy * sy}}}$, $r^2 = \\frac{{{sy * sy - e * e}}}{{{sy * sy}}}$. Шулуун өгсөж байгаа тул $r = {rat(v)}$.", f"$1 - r^2 = \\frac{{{e * e}}}{{{sy * sy}}}$, so $r^2 = \\frac{{{sy * sy - e * e}}}{{{sy * sy}}}$. The line rises, so $r = {rat(v)}$."),
             ("Хоёр дисперсийн харьцаа юутай тэнцүү вэ?", "What does the ratio of the two variances equal?"), [ck(f"{sy}**2*(1-{s_(v)}**2)", e * e)])


@G_.kind("find-the-mistake", 1, [("0.4", "0.8", ("Тэмүүжин", "Temuujin")), ("0.3", "0.9", ("Уянга", "Uyanga")), ("0.2", "0.5", ("Болд", "Bold"))])
def _(a, b, nm):
    a, b = Q(a), Q(b)
    k, v = b / a, (b / a) ** 2
    return P(f"$A$ шулууны $r = {d(a)}$, $B$ шулууны $r = {d(b)}$. {nm[0]}: «$B$ шулуун хэлбэлзлийн ${d(k)}$ дахин их хэсгийг тайлбарлана». Энэ буруу. Үнэндээ хэд дахин их хэсгийг тайлбарлах вэ?", f"Line $A$ has $r = {d(a)}$ and line $B$ has $r = {d(b)}$. {nm[1]} says: “Line $B$ explains ${d(k)}$ times as much of the variation.” This is wrong. How many times as much does it really explain?",
             D_(v), w((k, "no-square", ("Энэ нь буруу хариу өөрөө. $r$ биш, $r^2$ утгуудыг харьцуулна.", "That is the wrong answer itself. Compare the values of $r^2$, not of $r$.")), (b * b - a * a, "other-value", ("Энэ нь хоёр $r^2$ утгын ялгавар. Хэд дахин их гэдгийг хуваалтаар олно.", "That is the difference of the two values of $r^2$. How many times as much is found by dividing.")), (2 * k if 2 * k != v else k + 1, "arith"), (b * b, "other-value", ("Энэ нь $B$ шулууны тайлбарлах хэсэг.", "That is the part explained by line $B$.")), f=D_),
             (f"$A$: ${d(a)}^2 = {d(a * a)}$. $B$: ${d(b)}^2 = {d(b * b)}$. $\\frac{{{d(b * b)}}}{{{d(a * a)}}} = {d(v)}$.", f"$A$: ${d(a)}^2 = {d(a * a)}$. $B$: ${d(b)}^2 = {d(b * b)}$. $\\frac{{{d(b * b)}}}{{{d(a * a)}}} = {d(v)}$."),
             ("Тайлбарласан хэсгийг $r$ хэлэх үү, $r^2$ хэлэх үү?", "Is the explained part given by $r$ or by $r^2$?"), [ck(f"{s_(b)}**2/{s_(a)}**2", v)])


@G_.kind("figure", 2, [([(1, 2), (1, 4), (3, 2), (3, 4)], (7, 9)), ([(1, 1), (2, 3), (3, 5), (4, 7)], (10, 4)), ([(1, 6), (2, 5), (3, 4), (4, 3)], (10, 7))])
def _(p, A_):
    b1, a1 = ls(p + [A_])
    b, a = ls(p)
    why = ("Үлдсэн дөрвөн цэг квадратын оройнууд. $x = 1$ ба $x = 3$ үед $y$-ийн дундаж адилхан тул налалт $0$.", "The other four points are the corners of a square. The mean of $y$ is the same at $x = 1$ and at $x = 3$, so the slope is $0$.") if b == 0 else (f"Үлдсэн дөрвөн цэг $y = {ln(b, a)}$ шулуун дээр байрлана. Налалт нь ${d(b)}$. Хол байсан ганц цэг шулууныг өөр тийш татаж байжээ.", f"The other four points lie on $y = {ln(b, a)}$. The slope is ${d(b)}$. A single distant point had pulled the line away.")
    return P(f"Зурагт өгсөн таван цэгийн хамгийн бага квадратын шулууны налалт ${d(b1)}$. $A$ цэгийг хасвал үлдсэн дөрвөн цэгийн шулууны налалт хэд болох вэ?", f"The least-squares line of the five points in the figure has slope ${d(b1)}$. Point $A$ is removed. What is the slope of the least-squares line of the other four points?",
             D_(b), w((b1, "other-value", ("Энэ нь $A$ цэгтэй үеийн налалт. $A$ бусдаасаа хол тул түүнийг хасахад налалт өөрчлөгдөнө.", "That is the slope with point $A$. It is far from the rest, so the slope changes without it.")), (-b if b else -1, "sign", ("Үлдсэн цэгүүдийн чиглэлийг дахин хараарай.", "Look at the direction of the remaining points again.")), (Q(1, 2), "arith", ("Үлдсэн дөрвөн цэгийн координатыг зургаас дахин уншаарай.", "Read the coordinates of the other four points again.")), f=D_),
             why, ("$A$ цэгийг халхлаад үлдсэн дөрвийг хараарай.", "Cover point $A$ and look at the other four."), [ck(f"{sxy(p)}/{sxx([q for q, _ in p])}", b), ck(f"{sxy(p + [A_])}/{sxx([q for q, _ in p + [A_]])}", b1)], fig=sc(p + [(*A_, "A")], (0, 11), (0, 10), *XY))


# ---------------------------------------------------------------- G
H_ = Part("G", 2, ("Хамаарал ба шалтгаан", "Association and cause"),
          ("Хамаарал бүрийн ард өөр өөр тайлбар байж болно. Тоогоор шалгаарай.", "An association can have several explanations. Test them with numbers."),
          ("Гуравдагч хүчин зүйл, урвуу шалтгаан, тохиолдлыг жинхэнэ шалтгаанаас ялгах.", "Tell a third factor, reverse causation and chance from a real cause."),
          ("Гуравдагч хүчин зүйлийг шалгахдаа түүнийг адилхан байлгаад дахин харьцуулна.", "To test for a third factor, keep it the same and compare again."))


@H_.kind("explain", 1, [
    (3, ("уншсан номын тоо", "number of books read"), ("гутлын хэмжээ", "shoe size"), ("Олон ном уншсан хүүхдүүд илүү том гуталтай байв. Ижил насны хүүхдүүдийг харьцуулахад энэ хамаарал алга болов.", "Children who had read many books wore larger shoes. When children of the same age were compared, the association disappeared.")),
    (2, ("харуулын тоо", "number of guards"), ("хулгайн тоо", "number of thefts"), ("Харуул олонтой дэлгүүрт хулгай олон гарсан байв. Бүртгэлээс үзэхэд дэлгүүрүүд хулгай гарсны дараа харуулаа нэмжээ.", "Shops with more guards had more thefts. The records show that the shops hired more guards after thefts had happened.")),
    (4, ("эхний хувьсагч", "first variable of a pair"), ("хоёр дахь хувьсагч", "second variable"), ("Судлаач $200$ хос хувьсагч шалгаад ганц хосод нь $r = 0.7$ олов. Шинэ, том түүвэр дээр тэр хосын $r$ бараг $0$ гарчээ.", "A researcher tested $200$ pairs of variables and found $r = 0.7$ for only one pair. In a new, large sample that pair had $r$ close to $0$."))])
def _(k, a, b, st):
    t = T(["", "Тайлбар"], ["", "Explanation"], [["$1$", ("$A$ нь $B$-г үүсгэнэ", "$A$ causes $B$")], ["$2$", ("$B$ нь $A$-г үүсгэнэ", "$B$ causes $A$")], ["$3$", ("гуравдагч хүчин зүйл хоёуланд нь нөлөөлнө", "a third factor influences both")], ["$4$", ("тохиолдол", "chance")]])
    why = {3: ("Нас ахих тусам уншсан номын тоо ч, гутлын хэмжээ ч нэмэгдэнэ. Нас бол гуравдагч хүчин зүйл.", "With age both the number of books read and the shoe size grow. Age is the third factor."), 2: ("Эхлээд хулгай гарч, дараа нь харуул нэмэгдсэн. Энэ бол урвуу шалтгаан.", "The thefts came first and the guards followed. This is reverse causation."), 4: ("$200$ хосын дунд нэг нь тохиолдлоор том $r$ өгч болно. Шинэ түүвэр түүнийг батлаагүй.", "Among $200$ pairs one can have a large $r$ by chance. The new sample did not confirm it.")}[k]
    msg = {1: ("Мэдээлэлд $A$ нь $B$-г үүсгэснийг харуулах зүйл алга.", "Nothing in the text shows that $A$ causes $B$."), 2: ("Мэдээлэлд $B$ эхэлж өөрчлөгдсөн гэж хэлээгүй.", "The text does not say that $B$ changed first."), 3: ("Мэдээлэлд хоёуланд нь нөлөөлсөн гурав дахь зүйл дурдагдаагүй.", "The text mentions no third thing that influences both."), 4: ("Мэдээлэлд хамаарал тохиолдлоор үүссэн шинж алга.", "The text gives no sign that the association arose by chance.")}
    return P(f"$A$ нь {a[0]}, $B$ нь {b[0]}. {st[0]} Энэ мэдээлэлд хамгийн сайн тохирох тайлбарын дугаарыг бичээрэй.{t[0]}", f"$A$ is the {a[1]} and $B$ is the {b[1]}. {st[1]} Write the number of the explanation that fits this information best.{t[1]}",
             N(k), [(N(j), "missed-row", msg[j]) for j in range(1, 5) if j != k], why, ("Сүүлийн өгүүлбэр шинээр юу хэлж байна вэ?", "What new fact does the last sentence give?"), None)


@H_.kind("compare", 2, [
    (6, 2, 2, 6, 50, 10, ("Цаг агаар", "Weather"), ("халуун", "hot"), ("сэрүүн", "cool"), ("Нарны шил", "Sunglasses"), ("их", "many"), ("бага", "few"), ("Долоо хоног", "Weeks"), ("Дундаж зайрмаг", "Mean ice creams"),
     ("Нарны шил их зарагдсан долоо хоногт дэлгүүр зайрмаг ч их зардаг. Нарны шил их зарагдсан бүх долоо хоногийн дундаж зайрмаг нарны шил бага зарагдсан бүх долоо хоногийнхоос хэдээр их вэ?", "In weeks when a shop sells many sunglasses it also sells much ice cream. By how much is the mean ice cream number of all the weeks with many sunglasses greater than that of all the weeks with few?")),
    (8, 2, 2, 8, 90, 40, ("Нас", "Age"), ("$10$ нас", "$10$ years"), ("$7$ нас", "$7$ years"), ("Гутал", "Shoes"), ("том", "large"), ("жижиг", "small"), ("Хүүхэд", "Children"), ("Дундаж үг", "Mean words"),
     ("Том гуталтай хүүхэд минутад олон үг уншдаг. Том гуталтай бүх хүүхдийн минутад унших дундаж үг жижиг гуталтай бүх хүүхдийнхээс хэдээр их вэ?", "Children with large shoes read more words per minute. By how much is the mean number of words of all the children with large shoes greater than that of all those with small shoes?")),
    (4, 1, 1, 4, 30, 5, ("Гал", "Fire"), ("том", "large"), ("жижиг", "small"), ("Машин", "Engines"), ("олон", "many"), ("цөөн", "few"), ("Түймэр", "Cases"), ("Дундаж хохирол", "Mean damage"),
     ("Гал унтраах олон машин очсон түймэрт хохирол их гардаг. Хүснэгтэд хохирлыг сая төгрөгөөр өгөв. Олон машин очсон бүх түймрийн дундаж хохирол цөөн машин очсоныхоос хэдэн сая төгрөгөөр их вэ?", "Fires to which many engines come cause more damage. The table gives the damage in million tugriks. By how many million tugriks is the mean damage of all the fires with many engines greater than that of all those with few?"))])
def _(h1, l1, h2, l2, m1, m2, c0, hot, cool, c1, hi, lo, c2, c3, st):
    raw = lambda n1, n2: Q(sum([m1] * n1 + [m2] * n2), n1 + n2)
    a, b = Q(h1 * m1 + h2 * m2, h1 + h2), Q(l1 * m1 + l2 * m2, l1 + l2)
    v = a - b
    assert (a, b) == (raw(h1, h2), raw(l1, l2))
    t = T([z[0] for z in (c0, c1, c2, c3)], [z[1] for z in (c0, c1, c2, c3)], [[hot, hi, N(h1), N(m1)], [hot, lo, N(l1), N(m1)], [cool, hi, N(h2), N(m2)], [cool, lo, N(l2), N(m2)]])
    fr = lambda n1, n2, q: f"\\frac{{{n1} \\cdot {m1} + {n2} \\cdot {m2}}}{{{n1 + n2}}} = {d(q)}"
    c = [z.lower() for z in c0]
    return P(st[0] + t[0], st[1] + t[1], D_(v), w((m1 - m2, "other-value", ("Энэ нь хүснэгтийн хоёр өөр дунджийн ялгавар. Мөрүүдийн тоог тооцоогүй байна.", "That is the difference of the two different means in the table. The counts of the rows were ignored.")), (0, "other-value", (f"«{c0[0]}» ижил байхад ялгаа $0$. Асуулт бүгдийг нь нийлүүлсэн дунджийн тухай байна.", f"With the same entry under “{c0[1]}” the difference is $0$. The question is about the means over all the cases.")), (a, "other-value", ("Энэ нь эхний бүлгийн дундаж. Нөгөө бүлгийнхийг хасаагүй байна.", "That is the mean of the first group. The other one was not subtracted.")), (Q(m1 + m2, 2), "other-value", ("Хоёр дунджийг шууд дундажилжээ. Мөрүүдийн тоог тооцоогүй байна.", "This is the plain mean of the two means. The counts of the rows were ignored.")), f=D_),
             (f"${fr(h1, h2, a)}$, ${fr(l1, l2, b)}$. Ялгаа нь ${d(v)}$. Харин «{c0[0]}» баганад ижил утгатай мөрүүдийн дундаж тэнцүү. Энэ ялгааг гуравдагч хүчин зүйл бүрэн тайлбарлана.", f"${fr(h1, h2, a)}$, ${fr(l1, l2, b)}$. The difference is ${d(v)}$. But rows with the same entry under “{c0[1]}” have equal means. The third factor accounts for the whole difference."),
             ("Бүлэг бүрд хоёр мөр бий. Мөр бүрийн тоог дунджаар нь үржүүлж нэмээрэй.", "Each group has two rows. Multiply each count by its mean and add."), [ck(f"Rational({h1}*{m1}+{h2}*{m2},{h1 + h2})-Rational({l1}*{m1}+{l2}*{m2},{l1 + l2})", v)])


@H_.kind("multi-step", 2, [(16, 5), (25, 4), (21, 10)])
def _(n, q):
    c = len(list(combinations(range(n), 2)))
    v = Q(c * q, 100)
    assert v.q == 1 and c == comb(n, 2)
    return P(f"Судлаач огт хамааралгүй ${n}$ хувьсагчийн бүх хосын $r$-ийг олов. Түүвэр жижиг тул хамааралгүй хосуудын ${q}\\%$ нь тохиолдлоор том $r$ өгдөг. Дунджаар хэдэн хос ингэж хуурамч хамаарал үзүүлэх вэ?", f"A researcher finds $r$ for every pair among ${n}$ variables that have nothing to do with one another. Because the sample is small, ${q}\\%$ of unrelated pairs give a large $r$ by chance. On average, how many pairs will show such a false association?",
             N(v), w((2 * v, "miscount", ("Хос бүрийг хоёр удаа тоолжээ.", "Every pair was counted twice.")), (Q(n * q, 100), "other-value", ("Хосуудыг биш, хувьсагчдыг тоолжээ.", "This counts the variables, not the pairs.")), (c, "other-value", ("Энэ нь бүх хосын тоо.", "That is the number of all the pairs.")), f=D_),
             (f"Хосын тоо $\\frac{{{n} \\cdot {n - 1}}}{{2}} = {c}$. Үүний ${q}\\%$ нь ${c} \\cdot {d(Q(q, 100))} = {v}$.", f"The number of pairs is $\\frac{{{n} \\cdot {n - 1}}}{{2}} = {c}$. ${q}\\%$ of them is ${c} \\cdot {d(Q(q, 100))} = {v}$."),
             (f"${n}$ хувьсагчаас хэдэн хос бүтэх вэ?", f"How many pairs can be made from ${n}$ variables?"), [ck(f"binomial({n},2)*Rational({q},100)", v)])


@H_.kind("modelling", 2, [(("60", "74"), ("60", "69"), 0), (("58", "73"), ("64", "72"), 1), (("16.2", "14.6"), ("16.4", "15.7"), 2)])
def _(p, q, k):
    a, b = Q(p[1]) - Q(p[0]), Q(q[1]) - Q(q[0])
    v = abs(a - b)
    st = [("Сурагчдыг хоёр бүлэгт санамсаргүйгээр хуваарилж, $A$ бүлэгт шинэ аргаар, $B$ бүлэгт хуучин аргаар хичээл заав. Хүснэгтэд дундаж оноо бий. Шинэ арга дунджийг хуучнаасаа хэдэн оноогоор илүү ахиулсан бэ?", "Pupils were put into two groups at random. Group $A$ was taught by a new method and group $B$ by the old one. The table gives mean scores. By how many points more did the new method raise the mean?"),
          ("$A$ сургууль шинэ сурах бичиг хэрэглэж, $B$ сургууль хуучнаараа үлдэв. Хүснэгтэд дундаж оноо бий. $A$ сургуулийн дундаж $B$ сургуулийнхаас хэдэн оноогоор илүү ахисан бэ?", "School $A$ took up a new textbook and school $B$ kept the old one. The table gives mean scores. By how many points more did the mean of school $A$ rise than that of school $B$?"),
          ("Гүйгчдийг хоёр бүлэгт санамсаргүйгээр хуваарилж, $A$ бүлэг шинэ, $B$ бүлэг хуучин аргаар бэлтгэл хийв. Хүснэгтэд $100$ м гүйсэн дундаж хугацааг секундээр өгөв. Шинэ арга хугацааг хуучнаасаа хэдэн секундээр илүү багасгасан бэ?", "Runners were put into two groups at random. Group $A$ trained in a new way and group $B$ in the old way. The table gives mean times for $100$ m in seconds. By how many seconds more did the new training cut the mean time?")][k]
    t = T(["", "Өмнө", "Дараа"], ["", "Before", "After"], [["$A$", N(p[0]), N(p[1])], ["$B$", N(q[0]), N(q[1])]])
    after = abs(Q(p[1]) - Q(q[1]))
    dif = lambda z: f"{d(max(map(Q, z)))} - {d(min(map(Q, z)))}"
    end = ("Санамсаргүй хуваарилаагүй тул энэ тоо дангаараа шалтгааныг батлахгүй.", "Nothing was assigned at random, so this number alone does not prove a cause.") if k == 1 else ("Санамсаргүй хуваарилсан тул бусад нөлөө хоёр бүлэгт ойролцоо байна.", "Because of the random assignment, other influences are about the same in both groups.")
    return P(st[0] + t[0], st[1] + t[1], D_(v), w((abs(a), "other-value", ("Энэ нь зөвхөн $A$-ийн өөрчлөлт. $B$ ч бас өөрчлөгдсөн.", "That is only the change in $A$. $B$ changed too.")), (after if after != v else None, "other-value", ("Зөвхөн дараах утгуудыг харьцуулжээ. Хоёр бүлэг ижил түвшнээс эхлээгүй.", "Only the values after were compared. The two groups did not start at the same level.")), (abs(b), "other-value", ("Энэ нь зөвхөн $B$-ийн өөрчлөлт.", "That is only the change in $B$.")), (abs(a) + abs(b), "arith", ("Хоёр өөрчлөлтийг нэмжээ. Харьцуулахдаа хасна.", "The two changes were added. To compare, subtract.")), f=D_),
             (f"$A$: ${dif(p)} = {d(abs(a))}$. $B$: ${dif(q)} = {d(abs(b))}$. ${d(abs(a))} - {d(abs(b))} = {d(v)}$. {end[0]}", f"$A$: ${dif(p)} = {d(abs(a))}$. $B$: ${dif(q)} = {d(abs(b))}$. ${d(abs(a))} - {d(abs(b))} = {d(v)}$. {end[1]}"),
             ("Бүлэг тус бүр хэдээр өөрчлөгдсөнийг олоорой.", "Find how much each group changed."), [ck(f"Abs(({s_(p[1])}-{s_(p[0])})-({s_(q[1])}-{s_(q[0])}))", v)])


@H_.kind("compare", 1, [([(20, 4, 30), (50, 9, 60), (80, 15, 88), (40, 8, 52)], 0), ([(10, 3, 12), (60, 14, 48), (25, 6, 35), (40, 11, 36)], 2), ([(30, 5, 27), (90, 16, 72), (60, 12, 48), (15, 3, 18)], 3)])
def _(rows, best):
    rt = [Q(z[2], z[0]) for z in rows]
    assert rt.index(max(rt)) == best and rt.count(max(rt)) == 1 and rr([(z[1], z[2]) for z in rows]) > .6
    top = max(range(4), key=lambda i: rows[i][2])
    assert top != best
    L = "ABCD"
    t = T(["Хот", "Хүн ам (мянга)", "Номын сан", "Алдагдсан дугуй"], ["Town", "People (thousand)", "Libraries", "Bikes lost"], [[N(L[i]), *map(N, z)] for i, z in enumerate(rows)])
    say = lambda i: (f"Энэ хотод мянган хүнд ${d(rt[i])}$ дугуй ногдоно.", f"Here it is ${d(rt[i])}$ bikes per thousand people.")
    return P(f"Зохиомол дөрвөн хотын жилийн мэдээг өгөв. Номын сан олонтой хотод дугуй олон алдагддаг мэт боловч үүний цаана хүн амын тоо бий. Мянган хүнд хамгийн олон алдагдсан дугуй ногдох хотын үсгийг бичээрэй.{t[0]}", f"The table gives one year's data for four invented towns. Towns with more libraries seem to lose more bikes, but behind this is the number of people. Write the letter of the town with the most lost bikes per thousand people.{t[1]}",
             f"${L[best]}$", [(f"${L[i]}$", "other-value", say(i)) for i in sorted((i for i in range(4) if i != best), key=lambda i: i != top)],
             (f"Дугуйн тоог мянгаар илэрхийлсэн хүн амд хуваахад дарааллаараа ${cs_(d(q) for q in rt)}$. Хамгийн их нь ${L[best]}$ хотынх.", f"Bikes divided by thousands of people give, in order, ${cs_(d(q) for q in rt)}$. The greatest belongs to town ${L[best]}$."),
             ("Хүн амын нөлөөг арилгахын тулд юунд хуваах вэ?", "What should you divide by to remove the effect of the number of people?"), [f"{s_(rt[best])} > {s_(rt[i])}" for i in range(4) if i != best])


@H_.kind("figure", 3, [(0,), (1,), (2,)])
def _(k):
    al = [(x, y) for x in range(1, 6) for y in range(1, 6)]
    keep = [z for z in al if (z[0] + z[1] >= 7, abs(z[0] - z[1]) <= 1, z[0] >= 3)[k]]
    r = rr(keep)
    assert abs(rr(al)) < 1e-12 and (r < -.4, r > .7, abs(r) < 1e-12)[k]
    st = [("$x$ ба $y$ нь хүүхдүүдийн хоёр сорилын оноо. Нийлбэр нь $7$ ба түүнээс их хүүхдүүдийг л дугуйланд авав.", "Let $x$ and $y$ be the scores of children in two tests. Only children with a total of $7$ or more were taken into a club."),
          ("$x$ ба $y$ нь хоёр шүүгчийн нэг бүтээлд өгсөн оноо. Хоёр оноо нь $1$-ээс илүү зөрсөн бүтээлүүдийг хасчээ.", "Let $x$ and $y$ be the marks of two judges for a piece of art. The pieces whose two marks differ by more than $1$ were left out."),
          ("$x$ ба $y$ нь хүүхдүүдийн хоёр сорилын оноо. $x$ нь $3$ ба түүнээс их хүүхдүүдийг л дугуйланд авав.", "Let $x$ and $y$ be the scores of children in two tests. Only children with $x$ equal to $3$ or more were taken into a club.")][k]
    who = ("Үлдсэн бүтээлүүдийн", "of the pieces that are left") if k == 1 else ("Дугуйланд орсон хүүхдүүдийн", "of the children in the club")
    o = {-1: ("сөрөг", "negative"), 1: ("эерэг", "positive"), 0: ("тэг", "zero")}
    a = (-1, 1, 0)[k]
    msg = {-1: ("Үлдсэн цэгүүдийг зурж үзээрэй. Тэд уруудахгүй байна.", "Draw the points that are left. They do not fall."), 1: ("Үлдсэн цэгүүдийг зурж үзээрэй. Тэд өгсөхгүй байна.", "Draw the points that are left. They do not rise."), 0: ("Бүх цэгийн $r$ тэг байсан ч үлдсэн цэгүүд чиглэлтэй болжээ.", "For all the points $r$ was zero, but the points that are left have a direction.")}
    why = [("Дугуйланд орсон хүүхдүүдийн цэгүүд баруун дээд буланд гурвалжин үүсгэнэ. Тэнд $x$ бага бол $y$ заавал их байна. Тиймээс $r$ сөрөг. Шалгаруулалт өөрөө хамаарал үүсгэжээ.", "The points of the children in the club form a triangle in the top right corner. There a small $x$ needs a large $y$, so $r$ is negative. The selection itself has created an association."),
           ("Үлдсэн цэгүүд $y = x$ шулууны дагуу нарийн зурвас үүсгэнэ. Тиймээс $r$ эерэг. Шалгаруулалт өөрөө хамаарал үүсгэжээ.", "The points that are left form a narrow band along the line $y = x$, so $r$ is positive. The selection itself has created an association."),
           ("Үлдсэн $x$ бүрд $y$ нь $1$-ээс $5$ хүртэлх бүх утгыг авсаар байна. Тиймээс $r$ тэг хэвээр.", "For every $x$ that is left, $y$ still takes all the values from $1$ to $5$. So $r$ stays zero.")][k]
    return P(f"{st[0]} Зурагт бүх үр дүнг үзүүлэв. Тэдгээрийн хувьд $r = 0$. {who[0]} цэгүүдийн $r$ эерэг, сөрөг, тэг гурвын аль нь вэ? Нэг үгээр бичээрэй.", f"{st[1]} The figure shows all the results, and for them $r = 0$. For the points {who[1]}, is $r$ positive, negative or zero? Write one word.",
             o[a], [(o[j], "misread", msg[j]) for j in (0, 1, -1) if j != a] + [(("тодорхойгүй", "unknown"), "misread", ("Үлдэх цэгүүдийг зургаас яг тодорхой мэдэж болно.", "The figure shows exactly which points are left."))], why,
             ("Хасагдах цэгүүдийг зураг дээр дарж, үлдсэнийг нь хараарай.", "Cross out the points that are left out and look at the rest."), [f"{sxy(keep)} {('< 0', '> 0')[k]}" if k < 2 else ck(sxy(keep), 0)], fig=sc(al, (0, 6), (0, 6), *XY))


@H_.kind("modelling", 2, [((40, 20), (15, 5), ("цэцэрлэгийн модны өндөр (см)", "the height of a tree in a park (cm)", "сургуулийн номын тавиурын тоо", "the number of bookshelves in a school")), ((100, -4), (90, 6), ("хуучин утасны батарейны багтаамж (хувиар)", "the battery capacity of an old phone (in percent)", "хүүхдийн өндөр (см)", "the height of a child (cm)")), ((12, 3), (50, 12), ("дугуйлангийн гишүүдийн тоо", "the number of members of a club", "гудамжны модны тоо", "the number of trees in a street"))])
def _(u, v, nm):
    b = Q(v[1], u[1])
    a = v[0] - b * u[0]
    p = [(u[0] + u[1] * t, v[0] + v[1] * t) for t in range(5)]
    assert ls(p) == (b, a) and isclose(rr(p), 1 if b > 0 else -1)
    g = lambda z: f"{z[0]} {'-' if z[1] < 0 else '+'} {abs(z[1])}t"
    r = 1 if b > 0 else -1
    return P(f"$t$ жилийн дараа {nm[0]} $x = {g(u)}$, {nm[2]} $y = {g(v)}$ болно. Эдгээр нь бие биедээ нөлөөлдөггүй ч бүх $(x,\\ y)$ цэг нэг шулуун дээр байна. Энэ шулууны тэгшитгэлийг $y = bx + a$ хэлбэрээр бичээрэй.", f"After $t$ years {nm[1]} is $x = {g(u)}$ and {nm[3]} is $y = {g(v)}$. Neither influences the other, yet all the points $(x,\\ y)$ are on one line. Write its equation in the form $y = bx + a$.",
             eq(b, a), [(eq(v[1], v[0]), "other-value", ("Энэ томьёо $t$-ээс хамаарна, $x$-ээс биш. $t$-г $x$-ээр илэрхийлэх хэрэгтэй.", "This formula depends on $t$, not on $x$. Express $t$ through $x$.")), (eq(b, v[0]), "arith", ("Налалт зөв. $t = 0$ үеийн цэгийг орлуулж $a$-г шалгаарай.", "The slope is right. Test $a$ with the point for $t = 0$.")), (eq(b, v[0] + b * u[0]), "sign", ("Налалт зөв. $t = 0$ үеийн цэгийг орлуулж $a$-ийн тэмдгийг шалгаарай.", "The slope is right. Use the point for $t = 0$ to check a sign in $a$."))],
             (f"$t = \\frac{{x - {u[0]}}}{{{u[1]}}}$. Үүнийг $y$-д орлуулбал {eq(b, a)}. Хоёулаа цаг хугацааны явцад жигд өөрчлөгддөг учраас $r = {r}$ гарна. Цаг хугацаа бол гуравдагч хүчин зүйл.", f"$t = \\frac{{x - {u[0]}}}{{{u[1]}}}$. Put this into $y$ to get {eq(b, a)}. Both change steadily with time, and that is why $r = {r}$. Time is the third factor."),
             ("$t$-г $x$-ээр илэрхийлээд $y$-д орлуулаарай.", "Express $t$ through $x$ and put it into $y$."), [ck(f"{s_(b)}*({p[i][0]})+{s_(a)}", p[i][1]) for i in (0, 3)])


# ---------------------------------------------------------------- H
J = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Дундаж цэг, налалт, зөрөө гурвыг хамтад нь хэрэглэнэ.", "Use the point of the means, the slope and the residuals together."),
         ("Шулуун, $r$, зөрөөг нэг бодлогод хослуулж, нэг өөрчлөлтийн үр дагаврыг олох.", "Combine the line, $r$ and residuals in one problem and find what a single change does."),
         ("Шулуун $(\\bar{x},\\ \\bar{y})$ цэгийг дайрна. Налалт нь $b = r \\cdot \\frac{s_y}{s_x}$, энд $s_x$ ба $s_y$ нь стандарт хазайлтууд.", "The line passes through $(\\bar{x},\\ \\bar{y})$. Its slope is $b = r \\cdot \\frac{s_y}{s_x}$, where $s_x$ and $s_y$ are the standard deviations."))


@J.kind("multi-step", 2, [(20, 4, 50, 10, 36, -1, 26), (8, 2, 60, 15, 64, 1, 5), (15, 3, 40, 12, 25, -1, 11)])
def _(X, sx, Y, sy, q, s, x):
    r = s * Q(int(round(10 * sqrt(q / 100))), 10)
    assert r * r == Q(q, 100)
    b = r * sy / sx
    v = Y + b * (x - X)
    go = ("өгсөж", "rises") if s > 0 else ("уруудаж", "falls")
    return P(f"Өгөгдлийн $\\bar{{x}} = {X}$, $\\bar{{y}} = {Y}$, стандарт хазайлт нь $s_x = {sx}$, $s_y = {sy}$. Хамгийн бага квадратын шулуун {go[0]}, $y$-ийн хэлбэлзлийн ${q}\\%$-ийг тайлбарлана. Налалт нь $b = r \\cdot \\frac{{s_y}}{{s_x}}$. $x = {x}$ үед $\\hat{{y}}$ хэд вэ?", f"Some data have $\\bar{{x}} = {X}$, $\\bar{{y}} = {Y}$ and standard deviations $s_x = {sx}$, $s_y = {sy}$. The least-squares line {go[1]} and explains ${q}\\%$ of the variation in $y$. Its slope is $b = r \\cdot \\frac{{s_y}}{{s_x}}$. What is $\\hat{{y}}$ at $x = {x}$?",
             D_(v), w((Y - b * (x - X), "sign", ("Тэмдэг эсрэг байна. $r$-ийн тэмдэг шулууны чиглэлтэй таарах ёстой.", "The sign is wrong. The sign of $r$ has to match the direction of the line.")), (Y + s * Q(q, 100) * sy / sx * (x - X), "no-square", ("$r$-ийн оронд $r^2$-ыг хэрэглэжээ. Язгуур гаргаарай.", "$r^2$ was used in place of $r$. Take the square root.")), (Y + r * (x - X), "other-value", ("$\\frac{s_y}{s_x}$-ээр үржүүлээгүй байна.", "The factor $\\frac{s_y}{s_x}$ is missing.")), f=D_),
             (f"$r^2 = {d(r * r)}$, шулуун {go[0]} байгаа тул $r = {d(r)}$. $b = {d(r)} \\cdot \\frac{{{sy}}}{{{sx}}} = {d(b)}$. $\\hat{{y}} = {Y} + {b_(b)} \\cdot {b_(x - X)} = {d(v)}$.", f"$r^2 = {d(r * r)}$ and the line {go[1]}, so $r = {d(r)}$. $b = {d(r)} \\cdot \\frac{{{sy}}}{{{sx}}} = {d(b)}$. $\\hat{{y}} = {Y} + {b_(b)} \\cdot {b_(x - X)} = {d(v)}$."),
             ("$r^2$-аас $r$-ийг, түүнээс налалтыг олоод, дундаж цэгээс эхлээрэй.", "Get $r$ from $r^2$, then the slope, then start from the point of the means."), [ck(f"{Y}+({s})*sqrt(Rational({q},100))*{sy}/{sx}*({x}-{X})", v)])


@J.kind("figure", 2, [(2, 10, "0.5", -2, (0, 2, 4, 6, 8)), (-1, 30, "-0.5", 3, (0, 2, 4, 8, 10)), (4, 5, -1, 4, (1, 2, 5, 6, 8))])
def _(b, a, c, e, xs):
    c = Q(c)
    p = [(x, c * x + e) for x in xs]
    nb, na = b + c, a + e
    assert ls([(x, b * x + a + t) for x, t in p]) == (nb, na)
    add = f"({ln(b, a)}) + ({ln(c, e)}) = {ln(nb, na)}"
    return P(f"Туяа өгөгдөлд нүдэн баримжаагаар $\\hat{{y}} = {ln(b, a)}$ шулуун татаад, зөрөөнүүдийг нь зурагт тэмдэглэв. Зөрөөнүүд нэг шулуун дээр байрлажээ. Өгөгдлийн бүх цэгийг дайрах шулууныг $y = bx + a$ хэлбэрээр бичээрэй.", f"Tuya drew the line $\\hat{{y}} = {ln(b, a)}$ through some data by eye and marked its residuals in the figure. The residuals lie on one line. Write the line that passes through all the data points in the form $y = bx + a$.",
             eq(nb, na), [(eq(c, e), "other-value", ("Энэ нь зөрөөнүүдийн шулуун. Түүнийг анхны шулуун дээр нэмнэ.", "That is the line of the residuals. Add it to the first line.")), (eq(b - c, a - e), "sign", ("Зөрөө нь $y - \\hat{y}$ тул нэмнэ, хасахгүй.", "A residual is $y - \\hat{y}$, so add it, do not subtract it.")), (eq(b, na), "other-value", ("Зөвхөн огтлолыг зассан байна. Зөрөө $x$-ээс хамаарч өөрчлөгдөж байна.", "Only the intercept was corrected. The residuals change with $x$."))],
             (f"Зургаас зөрөө нь ${ln(c, e)}$. Ажигласан утга нь таамаглал дээр зөрөөг нэмсэнтэй тэнцүү: $y = {add}$.", f"In the figure the residual is ${ln(c, e)}$. The actual value is the prediction plus the residual: $y = {add}$."),
             ("Зургийн цэгүүдийг дайрах шулууны тэгшитгэлийг эхлээд олоорой.", "First find the equation of the line through the points of the figure."), [ck(f"({b})*{x}+({a})+({s_(t)})-({s_(nb)}*{x}+({na}))", 0) for x, t in p[:3]], fig=sc(p, (0, 10), (-5, 5), *XE))


@J.kind("find-the-mistake", 2, [((1, 3, 5, 7), (4, 8, 6, 10), 5), ((2, 4, 6, 8), (10, 9, 5, 4), 2), ((1, 2, 4, 5), (3, 6, 9, 10), 4)])
def _(x, y, k):
    p = list(zip(x, y))
    X, Y, xx, xy, yy = sums(p)
    b, a = ls(p)
    f = lambda v: d(v) if fin(v) else rat(v)
    S2 = sum(abs((u - X) * (v - Y)) for u, v in p)
    c2 = S2 if k == 2 else xy
    c4 = xx / c2 if k == 4 else c2 / xx
    c5 = Y + c4 * X if k == 5 else Y - c4 * X
    assert (k != 2 or S2 != xy) and (k != 4 or c4 != b)
    row = [f"$\\bar{{x}} = {d(X)},\\ \\bar{{y}} = {d(Y)}$", f"$\\sum (x - \\bar{{x}})(y - \\bar{{y}}) = {d(c2)}$", f"$\\sum (x - \\bar{{x}})^2 = {d(xx)}$", f"$b = {f(c4)}$", f"$a = {f(c5)}$"]
    t = T(["", "Тооцоо"], ["", "Working"], [[N(i + 1), z] for i, z in enumerate(row)])
    why = {5: (f"$a = \\bar{{y}} - b\\bar{{x}} = {d(Y)} - {d(b)} \\cdot {d(X)} = {d(a)}$ байх ёстой. Хасахын оронд нэмжээ", f"It should be $a = \\bar{{y}} - b\\bar{{x}} = {d(Y)} - {d(b)} \\cdot {d(X)} = {d(a)}$. This added instead of subtracting"),
           2: (f"$x$ өсөхөд $y$ буурч байгаа тул үржвэрүүд сөрөг, нийлбэр нь ${d(xy)}$. Хасах тэмдгийг орхижээ", f"As $x$ grows $y$ falls, so the products are negative and their sum is ${d(xy)}$. The minus signs were dropped"),
           4: (f"$b = \\frac{{{d(xy)}}}{{{d(xx)}}} = {d(b)}$ байх ёстой. Хуваагдагч ба хуваагчийг сольжээ", f"It should be $b = \\frac{{{d(xy)}}}{{{d(xx)}}} = {d(b)}$. The division was done upside down")}[k]
    data = ",\\ ".join(dp(u, v) for u, v in p)
    msg = lambda i: ("Энэ мөр зөв.", "This step is right.") if i < k or (k == 2 and i == 3) else ("Энэ мөр өмнөх буруу тооноос гарсан. Анхны алдааг олоорой.", "This step follows from an earlier wrong number. Look for the first mistake.")
    return P(f"${data}$ цэгүүдийн хамгийн бага квадратын шулуун $\\hat{{y}} = bx + a$-г хүснэгтэд бодов. Анхны буруу мөрийн дугаарыг бичээрэй.{t[0]}", f"The table works out the least-squares line $\\hat{{y}} = bx + a$ of the points ${data}$. Write the number of the first wrong step.{t[1]}",
             N(k), [(N(i), "missed-row", msg(i)) for i in (5, 3, 4, 2, 1) if i != k], (f"${k}$ {'дүгээр' if k == 4 else 'дугаар'} мөр буруу. {why[0]}.", f"Step ${k}$ is wrong. {why[1]}."),
             ("Мөр бүрийг өөрөө бодож, эхнийхээс нь эхлэн тулгаарай.", "Work out each step yourself and compare, starting from the first."), [ck(sxy(p), xy), ck(sxx(x), xx), ck(f"{sxy(p)}/{sxx(x)}", b), ck(f"{s_(Y)}-{s_(b)}*{s_(X)}", a)])


@J.kind("figure", 3, [([(1, 4), (2, 3), (3, 7), (4, 11), (5, 10)], 2, 1, [(1, 7), (3, 4), (2, 5), (5, 5)]), ([(1, 8), (3, 9), (4, 5), (6, 5), (7, 2)], -1, 10, [(8, 2), (2, 5), (8, 6), (5, 8)]), ([(2, 4), (3, 6), (4, 4), (6, 10), (7, 8), (8, 10)], 1, 2, [(4, 11), (1, 6), (9, 8), (1, 3)])])
def _(p, b, a, c):
    assert ls(p) == (b, a)
    L = "ABCD"
    same = [i for i, q in enumerate(c) if ls(p + [q]) == (b, a)]
    assert len(same) == 1
    j = same[0]

    def msg(i):
        up = c[i][1] > b * c[i][0] + a
        if ls(p + [c[i]])[0] == b:
            return f"Энэ цэг $\\bar{{x}}$ дээр байгаа тул налалт хэвээр ч шулуун {'дээшилнэ' if up else 'доошилно'}.", f"This point is at $\\bar{{x}}$, so the slope stays, but the line moves {'up' if up else 'down'}."
        return f"Энэ цэг шулуунаас {'дээш' if up else 'доош'} байгаа тул шулууныг өөр рүүгээ татна.", f"This point is {'above' if up else 'below'} the line and pulls the line towards itself."
    q = p + [c[j]]
    return P("Зурагт үсэггүй цэгүүд нь өгөгдөл, шулуун нь тэдний хамгийн бага квадратын шулуун. $A,\\ B,\\ C,\\ D$ цэгийн нэгийг өгөгдөлд нэмээд шулууныг дахин бодоход яг хэвээрээ гарчээ. Нэмсэн цэгийн үсгийг бичээрэй.", "In the figure the points without letters are the data, with their least-squares line. One of the points $A,\\ B,\\ C,\\ D$ was added to the data. The line was worked out again and came out exactly the same. Write the letter of the added point.",
             f"${L[j]}$", [(f"${L[i]}$", "misread", msg(i)) for i in range(4) if i != j],
             (f"${L[j]}$ цэг шулуун дээр байна. Түүний зөрөө $0$ тул квадратуудын нийлбэр өсөхгүй, өмнөх шулуун хамгийн сайн хэвээр.", f"Point ${L[j]}$ is on the line. Its residual is $0$, so the sum of squares does not grow and the old line is still the best."),
             ("Шинэ цэг ямар зөрөөтэй байвал шулууныг татахгүй вэ?", "What residual must a new point have so that it does not pull the line?"), [ck(f"({b})*{c[j][0]}+({a})", c[j][1]), ck(f"{sxy(q)}/{sxx([z for z, _ in q])}", b)], fig=sc(p + [(*z, L[i]) for i, z in enumerate(c)], (0, 10), (0, 12), *XY, lines=[(b, a)]))


@J.kind("multi-step", 3, [((1, 2, 3), 2, 5, 6), ((1, 2, 3, 4, 5), -3, 40, 10), ((0, 4, 8), "0.5", 20, -9)])
def _(xs, b, a, up):
    b = Q(b)
    n = len(xs)
    i = n // 2
    p = [(x, b * x + a + t) for x, t in zip(xs, {3: (1, -2, 1), 5: (1, -2, 2, -2, 1)}[n])]  # one data set with this line
    assert ls(p) == (b, a)
    q = [(x, y + (up if j == i else 0)) for j, (x, y) in enumerate(p)]
    mv = Q(up, n)
    na = a + mv
    assert ls(q) == (b, na)
    X = sums(p)[0]
    say = ("нэмэгдүүлэв", "increased") if up > 0 else ("багасгав", "decreased")
    go = ("өсөж", "дээшилнэ", "rises", "up") if up > 0 else ("буурч", "доошилно", "falls", "down")
    return P(f"${n}$ цэгийн $x$ утгууд нь ${cs_(xs)}$, хамгийн бага квадратын шулуун нь $\\hat{{y}} = {ln(b, a)}$. $x = {xs[i]}$ байх цэгийн $y$-ийг ${abs(up)}$ нэгжээр {say[0]}. Шинэ хамгийн бага квадратын шулууныг $y = bx + a$ хэлбэрээр бичээрэй.", f"${n}$ points have the $x$-values ${cs_(xs)}$, and their least-squares line is $\\hat{{y}} = {ln(b, a)}$. The value of $y$ at the point with $x = {xs[i]}$ is {say[1]} by ${abs(up)}$. Write the new least-squares line in the form $y = bx + a$.",
             eq(b, na), [(eq(b, a + up), "arith", ("Шулууныг цэгтэй ижил хэмжээгээр шилжүүлжээ. Зөвхөн нэг цэг өөрчлөгдсөн.", "The line was moved as far as the point. Only one point has changed.")), (eq(b, a - mv), "sign", ("Шулууныг эсрэг тийш шилжүүлжээ.", "The line was moved the wrong way.")), (eq(b, a), "other-value", ("$\\bar{y}$ өөрчлөгдсөн тул шулуун ч шилжинэ.", "$\\bar{y}$ has changed, so the line moves too."))],
             (f"$\\bar{{x}} = {d(X)}$ тул энэ цэгийн $x - \\bar{{x}} = 0$, налалтад нөлөөлөхгүй. $\\bar{{y}}$ нь $\\frac{{{abs(up)}}}{{{n}}} = {d(abs(mv))}$ нэгжээр {go[0]}, шулуун ч төдий чинээ {go[1]}: {eq(b, na)}.", f"Since $\\bar{{x}} = {d(X)}$, this point has $x - \\bar{{x}} = 0$ and does not affect the slope. $\\bar{{y}}$ {go[2]} by $\\frac{{{abs(up)}}}{{{n}}} = {d(abs(mv))}$, and the line moves {go[3]} by as much: {eq(b, na)}."),
             ("Өөрчлөгдсөн цэгийн $x - \\bar{x}$ хэд вэ? $\\bar{y}$ хэдээр өөрчлөгдөх вэ?", "What is $x - \\bar{x}$ for the changed point? By how much does $\\bar{y}$ change?"), [ck(f"{sxy([(x, s_(y)) for x, y in q])}/{sxx(xs)}", b), ck(f"({'+'.join(s_(y) for _, y in q)})/{n}-{s_(b)}*({'+'.join(map(str, xs))})/{n}", na)])


@J.kind("reverse", 2, [("1.2", 5, 10, "5.5"), ("-4", "1.5", "7.5", 60), ("0.3", 14, 6, 8)])
def _(b, sx, sy, a):
    b, sx, sy = Q(b), Q(sx), Q(sy)
    r = b * sx / sy
    assert abs(r) <= 1
    v = 100 * r * r
    return P(f"Хамгийн бага квадратын шулуун $\\hat{{y}} = {ln(b, a)}$. Стандарт хазайлтууд нь $s_x = {d(sx)}$, $s_y = {d(sy)}$, налалт нь $b = r \\cdot \\frac{{s_y}}{{s_x}}$. Энэ шулуун $y$-ийн хэлбэлзлийн хэдэн хувийг тайлбарлах вэ?", f"The least-squares line is $\\hat{{y}} = {ln(b, a)}$. The standard deviations are $s_x = {d(sx)}$ and $s_y = {d(sy)}$, and the slope is $b = r \\cdot \\frac{{s_y}}{{s_x}}$. What percent of the variation in $y$ does this line explain?",
             pc(v), w((100 * abs(r), "no-square", ("Энэ нь $|r|$-ийг хувиар бичсэн нь. $r$-ийг квадрат зэрэгт дэвшүүлээрэй.", "That is $|r|$ written as a percent. Square $r$.")), (100 - v, "other-value", ("Энэ нь тайлбарлагдаагүй үлдсэн хувь.", "That is the percent left unexplained.")), (100 * (1 - abs(r)), "no-square", ("$1 - |r|$-ийг авчээ. Тайлбарласан хэсэг нь $r^2$.", "This took $1 - |r|$. The explained part is $r^2$.")), (100 * abs(b) if abs(b) < 1 else 10 * abs(b), "other-value", ("Налалтыг хувь болгожээ. Налалт хувь хэмжээ биш.", "The slope was turned into a percent. A slope is not a percent.")), f=pc),
             (f"$r = b \\cdot \\frac{{s_x}}{{s_y}} = {d(b)} \\cdot \\frac{{{d(sx)}}}{{{d(sy)}}} = {d(r)}$. $r^2 = {d(r * r)}$, өөрөөр хэлбэл ${d(v)}\\%$.", f"$r = b \\cdot \\frac{{s_x}}{{s_y}} = {d(b)} \\cdot \\frac{{{d(sx)}}}{{{d(sy)}}} = {d(r)}$. $r^2 = {d(r * r)}$, that is ${d(v)}\\%$."),
             ("Томьёоноос $r$-ийг олоорой.", "Solve the formula for $r$."), [ck(f"100*({s_(b)}*{s_(sx)}/{s_(sy)})**2", v)])


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Хэд хэдэн санааг нэг бодлогод холбоно.", "Each problem joins several ideas."),
          ("Корреляц ба шулууны шинжийг тоолол, тэгшитгэлтэй холбох.", "Join the properties of correlation and of the line with counting and equations."),
          ("Мэдэж байгаа нийлбэрүүдээ тэгшитгэл болгож бичнэ.", "Write the sums that you know as equations."))


@X_.kind("multi-step", 4, [(4, "0.8"), (4, "0.4"), (5, "0.9")])
def _(n, r):
    r = Q(r)
    xs = range(1, n + 1)
    xx = sums([(i, i) for i in xs])[2]
    ok = [q for q in permutations(xs) if sums(list(zip(xs, q)))[3] / xx == r]
    v = len(ok)
    D2 = 2 * xx * (1 - r)
    assert ok == [q for q in permutations(xs) if sum((a - b) ** 2 for a, b in zip(xs, q)) == D2]
    o = ",\\ ".join("".join(map(str, q)) for q in ok)
    tot = len(list(permutations(xs)))
    return P(f"${n}$ цэгийн $x$ нь дарааллаараа ${cs_(xs)}$. $y$ нь мөн эдгээр тоог ямар нэг дарааллаар нэг нэг удаа авна. Тэгвэл $r = 1 - \\frac{{D}}{{{d(2 * xx)}}}$, энд $D$ нь $(x - y)^2$ тоонуудын нийлбэр. $y$-ийн хэдэн дараалалд $r = {d(r)}$ гарах вэ?", f"For ${n}$ points $x$ is ${cs_(xs)}$ in this order, and $y$ takes the same numbers once each in some order. Then $r = 1 - \\frac{{D}}{{{d(2 * xx)}}}$, where $D$ is the sum of the numbers $(x - y)^2$. For how many orders of $y$ is $r = {d(r)}$?",
             N(v), w((v + 1, "miscount"), (v - 1, "miscount"), (tot, "other-value", ("Энэ нь бүх боломжит дарааллын тоо.", "That is the number of all the orders.")), (2 * v, "miscount", ("Дараалал бүрийг хоёр удаа тоолжээ.", "Every order was counted twice."))),
             (f"$D = {d(2 * xx)} \\cdot (1 - {d(r)}) = {d(D2)}$ байх ёстой. Ийм $y$ дараалал: ${o}$. Нийт ${v}$.", f"We need $D = {d(2 * xx)} \\cdot (1 - {d(r)}) = {d(D2)}$. The orders of $y$ are ${o}$. There are ${v}$."),
             ("Эхлээд $D$-г олоорой. Дараа нь ийм нийлбэр өгөх дарааллуудыг жагсаагаарай.", "Find $D$ first. Then list the orders that give this sum."), [ck(f"1-Rational({D2},{2 * xx})", r)] + [ck("+".join(f"({a}-{b})**2" for a, b in zip(xs, q)), D2) for q in ok])


@X_.kind("multi-step", 4, [((2, -1, -3),), ((1, 2, -2),), ((-3, 1, 1),)])
def _(e):
    e1, e3, e4 = e
    sol = [(p, q) for p in range(-30, 31) for q in range(-30, 31) if e1 + p + e3 + e4 + q == 0 and e1 + 2 * p + 3 * e3 + 4 * e4 + 5 * q == 0]
    assert len(sol) == 1
    p, q = sol[0]
    assert ls([(i + 1, 3 * (i + 1) + 7 + t) for i, t in enumerate((e1, p, e3, e4, q))]) == (3, 7)
    h = ["$x$", "$1$", "$2$", "$3$", "$4$", "$5$"]
    t = T(h, h, [[("Зөрөө", "Residual"), N(e1), "$p$", N(e3), N(e4), "$q$"]])
    s, u = -(e1 + e3 + e4), -(e1 + 3 * e3 + 4 * e4)
    one = ("Зөрөөнүүдийн нийлбэр $0$ боловч $x$-ээр үржүүлсэн нийлбэр $0$ биш.", "The residuals add up to $0$, but the products with $x$ do not.")
    return P(f"Хамгийн бага квадратын шулууны зөрөөнүүд хоёр шинжтэй: нийлбэр нь $0$, мөн $x$ бүрийг зөрөөгөөр нь үржүүлсэн үржвэрүүдийн нийлбэр бас $0$. $p$ ба $q$-г олж, $(p,\\ q)$ хосоор бичээрэй.{t[0]}", f"The residuals of a least-squares line have two properties: they add up to $0$, and the products of each $x$ with its residual also add up to $0$. Find $p$ and $q$ and write them as the pair $(p,\\ q)$.{t[1]}",
             f"${dp(p, q)}$", w((f"${dp(q, p)}$", "swap-axes", ("Хосын дарааллыг сольжээ. Эхэнд нь $p$ бичнэ.", "The order of the pair is swapped. $p$ comes first.")), (f"${dp(s, 0)}$", "other-value", one), (f"${dp(0, s)}$", "other-value", one), (f"${dp(p + 1, q - 1)}$", "other-value", one)),
             (f"$p + q = {s}$, $2p + 5q = {u}$. Хоёр дахиас эхнийхийг $2$ дахин авч хасвал $3q = {u - 2 * s}$. $q = {q}$, $p = {p}$.", f"$p + q = {s}$ and $2p + 5q = {u}$. Subtract twice the first equation from the second: $3q = {u - 2 * s}$. So $q = {q}$ and $p = {p}$."),
             ("Хоёр шинжээс хоёр тэгшитгэл зохиогоорой.", "Turn the two properties into two equations."), [ck(f"{e1}+({p})+({e3})+({e4})+({q})", 0), ck(f"{e1}+2*({p})+3*({e3})+4*({e4})+5*({q})", 0)])


@X_.kind("reverse", 4, [((1, 2, 3, 4, 5), (6, 8, 5, 4, "p")), ((2, 4, 6, 8), (10, "p", 6, 9)), ((1, 2, 4, 5, 8), (7, 6, 9, 5, "p"))])
def _(x, y):
    n = len(x)
    X = Q(sum(x), n)
    j = y.index("p")
    v = -sum((u - X) * v for u, v in zip(x, y) if v != "p") / (x[j] - X)
    p = [(u, v if t == "p" else t) for u, t in zip(x, y)]
    assert v.q == 1 and ls(p)[0] == 0 and abs(rr(p)) < 1e-12
    oth = Q(sum(t for t in y if t != "p"), n - 1)
    mir = y[0] if y[j] != y[0] and y[0] != v else None
    t = xyt(x, y)
    lhs = ""
    for u, z in zip(x, y):
        c = u - X
        if c:
            k = "" if z == "p" and abs(c) == 1 else d(abs(c)) + ("" if z == "p" else " \\cdot ")
            lhs += (" - " if c < 0 else " + ") + k + str(z) if lhs else ("-" if c < 0 else "") + k + str(z)
    return P(f"Хүснэгтийн өгөгдлийн корреляцын коэффициент $0$ байх $p$-г олоорой.{t[0]}", f"Find $p$ so that the correlation coefficient of the data in the table is $0$.{t[1]}",
             N(v), w((0, "other-value", ("$r = 0$ үед $p = 0$ байх албагүй.", "$r = 0$ does not make $p = 0$.")), (oth if fin(oth) else None, "other-value", ("Энэ нь бусад $y$ утгуудын дундаж. Цэгүүд $\\bar{x}$-ээс өөр өөр зайд байгааг тооцоорой.", "That is the mean of the other $y$-values. The points are at different distances from $\\bar{x}$.")), (mir, "misread", ("Энэ нь эхний цэгийн $y$. Бүх цэгийн үржвэрийг тооцоорой.", "That is $y$ of the first point. Use the products of all the points.")), (v + 1, "arith"), (v - 1, "arith"), f=D_),
             (f"$r = 0$ бол хазайлтуудын үржвэрийн нийлбэр $0$. $x$-ийн хазайлтууд нийлээд $0$ болдог тул $\\sum (x - \\bar{{x}}) \\cdot y = 0$ байхад хангалттай. $\\bar{{x}} = {d(X)}$ тул ${lhs} = 0$. Эндээс $p = {v}$.", f"If $r = 0$, the products of the deviations add up to $0$. The deviations of $x$ add up to $0$, so it is enough that $\\sum (x - \\bar{{x}}) \\cdot y = 0$. Here $\\bar{{x}} = {d(X)}$, so ${lhs} = 0$. This gives $p = {v}$."),
             ("$r = 0$ үед $\\sum (x - \\bar{x})(y - \\bar{y})$ хэд вэ?", "What is $\\sum (x - \\bar{x})(y - \\bar{y})$ when $r = 0$?"), [ck(sxy(p), 0)])


@X_.kind("multi-step", 5, [(3, 4), (8, 6), (5, 12)])
def _(sa, sb):
    st = int(sqrt(sa * sa + sb * sb))
    assert st * st == sa * sa + sb * sb
    v = Q(sa, st)
    # an exact example: four equally likely pairs with correlation 0 and these standard deviations
    p = [(i * sa, i * sa + j * sb) for i, j in product((-1, 1), repeat=2)]
    assert isclose(rr(p), float(v)) and ls(p) == (1, 0)
    return P(f"Математик ба уран зургийн онооны хооронд корреляц $0$. Стандарт хазайлт нь харгалзан ${sa}$ ба ${sb}$. Хоёр оноог нэмж нийт оноог гаргав. Корреляц $0$ үед нийлбэрийн дисперс дисперсүүдийн нийлбэртэй тэнцүү, шулууны налалт нь $b = r \\cdot \\frac{{s_y}}{{s_x}}$. Математикийн оноо $x$ ба нийт оноо $y$-ийн корреляцын коэффициентийг олоорой. Хураасан энгийн бутархайгаар бичээрэй.", f"Scores in mathematics and in art have correlation $0$. Their standard deviations are ${sa}$ and ${sb}$, in this order. The two scores are added to give the total. When the correlation is $0$, the variance of a sum is the sum of the variances. The slope of a least-squares line is $b = r \\cdot \\frac{{s_y}}{{s_x}}$. Find the correlation coefficient between the mathematics score $x$ and the total $y$. Write a fraction in lowest terms.",
             m(v), w((Q(sb, st), "other-value", ("Энэ нь уран зургийн оноо ба нийт онооны корреляц.", "That is the correlation between the art score and the total.")), (Q(sa, sa + sb), "no-square", ("Стандарт хазайлтуудыг нэмжээ. Дисперсүүд нэмэгдэнэ.", "The standard deviations were added. It is the variances that add up.")), (Q(sa * sa, st * st), "no-square", ("Энэ нь $r^2$.", "That is $r^2$.")), f=m),
             (f"Нийт онооны стандарт хазайлт $\\sqrt{{{sa * sa} + {sb * sb}}} = {st}$. Математикийн оноо $1$-ээр өсөхөд уран зургийн онооны таамаглал өөрчлөгдөхгүй тул нийт онооных $1$-ээр өснө: $b = 1$. $1 = r \\cdot \\frac{{{st}}}{{{sa}}}$ тэгшитгэлээс $r = {rat(v)}$.", f"The standard deviation of the total is $\\sqrt{{{sa * sa} + {sb * sb}}} = {st}$. When the mathematics score grows by $1$, the predicted art score does not change, so the predicted total grows by $1$: $b = 1$. From $1 = r \\cdot \\frac{{{st}}}{{{sa}}}$ we get $r = {rat(v)}$."),
             ("Математикийн оноо нэгээр өсөхөд нийт онооны таамаглал хэдээр өсөх вэ?", "When the mathematics score grows by one, by how much does the predicted total grow?"), [ck(f"Rational({sa})/sqrt({sa}**2+{sb}**2)", v)])


PARTS = [A, B, C, D, E, G_, H_, J, X_]
