# -*- coding: utf-8 -*-
"""Grade 8 · Scatter plots and bivariate data.

Skill: draw and read a scatter plot, describe the association, use a line of
fit to predict, and read two-way tables with relative frequencies.
What goes wrong: swaps the axes, takes association for cause, trusts a
prediction far outside the data, divides by the wrong total in a table.
Can do it: describes what real paired data show, predicts with a line of fit
and says how far the prediction can be trusted.
"""
from bank_kit import WHY, F, P, Part, W, big, lin, plane, pt, rat, scatter, sg, table
from sympy import Rational as Q

UNIT, PREFIX = "scatter-plots-and-bivariate-data", "g8-sc"
TITLE = ("Хамаарлын график ба хоёр хувьсагчтай өгөгдөл", "Scatter Plots and Bivariate Data")
BLURB = ("Хамаарлын график унших ба байгуулах, хамаарлын чиглэл, онцгой утга, хандлагын шулуун, хоёр чиглэлт хүснэгт, харьцангуй давтамж.",
         "Reading and drawing scatter plots, direction of association, outliers, lines of fit, two-way tables and relative frequency.")
MASTERY = {
    "skill": ("Хоёр хэмжигдэхүүний хамаарлыг графикаас таньж, хандлагын шулуунаар таамаглаж, хоёр чиглэлт хүснэгтээс харьцангуй давтамж олно.",
              "Recognise an association between two quantities, predict with a line of fit, and find relative frequencies in a two-way table."),
    "mistakes": [
        ("Цэгийн хэвтээ ба босоо координатыг солих.", "Swapping the horizontal and vertical coordinate of a point."),
        ("Хамаарлыг шалтгаан гэж ойлгох.", "Taking an association for a cause."),
        ("Өгөгдлийн мужаас хол утгад таамаглалыг итгэх.", "Trusting a prediction far outside the data."),
        ("Хандлагын шулууны налалт ба огтлолын утгыг андуурах.", "Mixing up the meaning of the slope and the intercept of a line of fit."),
        ("Харьцангуй давтамж олохдоо буруу нийлбэрт хуваах.", "Dividing by the wrong total for a relative frequency."),
    ],
    "canDo": ("Бодит өгөгдлийн график, хүснэгтээс хамаарлыг тайлбарлаж, таамаглал гаргаад хэр найдвартайг нь хэлнэ.",
              "Explain what a graph or table of real data shows, make a prediction and say how reliable it is."),
}
WHY.update({
    "swap-axes": ("Хэвтээ ба босоо тэнхлэгийг сольж уншжээ.", "The two axes were swapped."),
    "misread": ("Графикийг буруу уншжээ. Тэнхлэгийн хуваарийг шалгаарай.", "The graph was misread. Check the scale."),
    "direction": ("Чиглэлийг эсрэгээр нь авчээ.", "The direction is the wrong way round."),
    "cause": ("Хамаарал шалтгааныг батлахгүй.", "An association does not prove a cause."),
    "no-pattern": ("Цэгүүд тодорхой чиглэлтэй байна.", "The points do show a direction."),
    "wrong-total": ("Буруу нийлбэрт хуваажээ.", "Divided by the wrong total."),
    "slope-intercept": ("Налалт ба огтлолыг сольжээ.", "The slope and the intercept are swapped."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "sign": ("Тэмдэг алдсан байна.", "A sign was lost."),
    "whole": ("Энэ нь нийт дүн, асуусан хэсэг биш.", "That is the whole total, not the part asked for."),
    "extrapolate": ("Энэ утга өгөгдлийн мужаас хол гадна байна.", "This value lies far outside the data."),
    "wrong-reason": ("Энэ шалтгаан буруу.", "This reason is not right."),
})

HRS, SC = ("Хичээллэсэн цаг", "Hours studied"), ("Оноо", "Score")
TMP, TEA = ("Температур (°C)", "Temperature (°C)"), ("Зарсан цай (аяга)", "Tea sold (cups)")
AGE, PRC = ("Утасны нас (жил)", "Phone age (years)"), ("Үнэ (мянган ₮)", "Price (thousand ₮)")
DST, TIM = ("Зай (км)", "Distance (km)"), ("Хугацаа (мин)", "Time (min)")
HGT, FT = ("Өндөр (см)", "Height (cm)"), ("Гутлын размер", "Shoe size")


D1 = [(1, 40), (2, 50), (3, 55), (4, 65), (5, 70), (6, 80), (7, 85), (8, 95)]
D2 = [(-20, 90), (-15, 80), (-10, 70), (-5, 65), (0, 50), (5, 40), (10, 35), (15, 20)]
D3 = [(0, 900), (1, 800), (2, 650), (3, 600), (4, 450), (5, 350), (6, 200)]
D4 = [(1, 8), (2, 10), (3, 16), (4, 18), (5, 26), (6, 28), (7, 36), (8, 38)]


def s1(pts=D1, **k):
    return scatter(pts, (0, 10), (0, 100), HRS, SC, 1, 10, **k)


def s2(pts=D2, **k):
    return scatter(pts, (-25, 20), (0, 100), TMP, TEA, 5, 10, **k)


def s3(pts=D3, **k):
    return scatter(pts, (0, 8), (0, 1000), AGE, PRC, 1, 100, **k)


def s4(pts=D4, **k):
    return scatter(pts, (0, 10), (0, 50), DST, TIM, 1, 5, **k)


def cov(ps, sign):
    """The direction of the association, computed from the points."""
    n = len(ps)
    return f"{n}*({'+'.join(f'({rat(a) if Q(a).q == 1 else float(a)})*({b})' for a, b in ps)}) - ({'+'.join(f'({a})' for a, _ in ps)})*({'+'.join(f'({b})' for _, b in ps)}) {sign} 0"


def r2(ps):
    """The squared correlation, exact: how close the points are to a line."""
    n = len(ps)
    x, y = [Q(a) for a, _ in ps], [Q(b) for _, b in ps]
    sxy, sx, sy = n * sum(a * b for a, b in zip(x, y)) - sum(x) * sum(y), n * sum(a * a for a in x) - sum(x)**2, n * sum(b * b for b in y) - sum(y)**2
    return Q(sxy**2, sx * sy)


def among(p, ps):
    """The point read off really is one of the points drawn."""
    return f"Contains(Tuple({p[0]},{p[1]}), FiniteSet({','.join(f'Tuple({a},{b})' for a, b in ps)}))"


def far(o, ps):
    """The outlier is more than 25 away from the line the other points follow, and no other point is."""
    q = [t for t in ps if t != o]
    n = len(q)
    sx, sy = sum(a for a, _ in q), sum(b for _, b in q)
    m = Q(n * sum(a * b for a, b in q) - sx * sy, n * sum(a * a for a, _ in q) - sx * sx)
    b = Q(sy - m * sx, n)
    e = lambda t: Q(abs(t[1] - m * t[0] - b))
    assert e(o) > 25 and max(e(t) for t in q) < 25
    return [f"{e(o)} > 25", *[f"{e(t)} < 25" for t in q]]


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хамаарлын график унших", "Reading a scatter plot"),
         ("Цэг бүр нэг хүн эсвэл нэг хэмжилтийг илэрхийлнэ.", "Each point stands for one person or one measurement."),
         ("Цэгийн хоёр утгыг уншиж, графикийг байгуулах.", "Read the two values of a point and draw a scatter plot."),
         ("Эхлээд тэнхлэг бүр юуг илэрхийлэхийг унш.", "First read what each axis stands for."))


@A.kind("figure", 1, [(4,), (6,), (2,)])
def _(h):
    y = dict(D1)[h]
    return P(f"Графикт найман сурагчийн хичээллэсэн цаг ба онооны хамаарлыг өгөв. ${h}$ цаг хичээллэсэн сурагч хэдэн оноо авсан бэ?", f"The graph shows hours studied and scores of eight students. What did the student who studied ${h}$ hours score?", f"${y}$", [(f"${y-10}$", "misread"), (f"${y+10}$", "misread"), (f"${dict(D1)[h+1]}$", "misread"), (f"${h}$", "swap-axes")],
             (f"${h}$ цагийн дээрх цэгийн өндөр ${y}$.", f"The point above ${h}$ is at height ${y}$."), ("Хэвтээ тэнхлэгээс эхлээрэй.", "Start from the horizontal axis."), [among((h, y), D1)], fig=s1())


@A.kind("figure", 1, [(70,), (90,), (35,)])
def _(y):
    x = [a for a, b in D2 if b == y][0]
    return P(f"Цайны газарт яг ${y}$ аяга цай зарсан өдөр хэдэн градус байсан бэ?", f"What was the temperature on the day when exactly ${y}$ cups of tea were sold?", f"${x}$ °C", [(f"${-x}$ °C", "sign"), (f"${x+5}$ °C", "misread"), (f"${y}$ °C", "swap-axes"), (f"${x-5}$ °C", "misread")],
             (f"Босоо тэнхлэгийн ${y}$-ын түвшний цэг ${x}$ градусын дээр байна.".replace(f"${y}$-ын түвшний", f"${y}$ гэсэн түвшний"), f"The point at height ${y}$ is above ${x}$ degrees."), ("Босоо тэнхлэгээс эхлээрэй.", "Start from the vertical axis."), [among((x, y), D2)], fig=s2())


@A.kind("figure", 2, [(15,), (25,), (35,)])
def _(k):
    n = sum(1 for a, b in D4 if b > k)
    return P(f"Графикт автобусны найман аялал байна. Хэд нь ${k}$-аас олон минут үргэлжилсэн бэ?".replace(f"${k}$-аас", W(k, "abl")), f"The graph shows eight bus trips. How many of them took more than ${k}$ minutes?", f"${n}$", [(f"${8-n}$", "direction", ("Энэ нь бусад аяллын тоо.", "That is how many did not.")), (f"${n+1}$", "misread"), (f"${n-1}$", "misread"), ("$8$", "whole")],
             (f"${k}$ гэсэн түвшнээс дээш ${n}$ цэг байна.", f"There are ${n}$ points above ${k}$."), ("Энэ түвшинд хэвтээ шулуун татаж үзээрэй.", "Imagine a horizontal line at that height."), [f"Eq({n}, {'+'.join(str(int(b > k)) for _, b in D4)})"], fig=s4())


@A.kind("figure", 2, [(0, 4), (1, 5), (2, 6)])
def _(a, b):
    d = dict(D3)
    return P(f"${a}$ жил хэрэглэсэн утас ${b}$ жил хэрэглэснээс хэдэн төгрөгөөр үнэтэй вэ?" if a else f"Шинэ утас ${b}$ жил хэрэглэснээс хэдэн төгрөгөөр үнэтэй вэ?", f"By how much is a phone used for ${a}$ year{'s' if a != 1 else ''} dearer than one used for ${b}$ year{'s' if b != 1 else ''}?" if a else f"By how much is a new phone dearer than one used for ${b}$ year{'s' if b != 1 else ''}?", (f"${big((d[a]-d[b])*1000)}$ төгрөг", f"${big((d[a]-d[b])*1000)}$ tugriks"),
             [((f"${big(d[a]-d[b])}$ төгрөг", f"${big(d[a]-d[b])}$ tugriks"), "misread", ("Босоо тэнхлэг мянган төгрөгөөр байна.", "The vertical axis is in thousands.")), ((f"${big((d[a]+d[b])*1000)}$ төгрөг", f"${big((d[a]+d[b])*1000)}$ tugriks"), "sign"), ((f"${big(d[a]*1000)}$ төгрөг", f"${big(d[a]*1000)}$ tugriks"), "misread")],
             (f"${d[a]} - {d[b]} = {d[a]-d[b]}$ мянган төгрөг.", f"${d[a]} - {d[b]} = {d[a]-d[b]}$ thousand tugriks."), ("Хоёр цэгийн өндрийг уншаарай.", "Read the heights of both points."), [among((a, d[a]), D3), among((b, d[b]), D3)], fig=s3())


T1 = [[(3, 12), (5, 20), (8, 30)], [(2, 14), (6, 10), (9, 4)], [(1, 5), (4, 15), (7, 25)]]


@A.kind("recall", 1, [(0,), (1,), (2,)])
def _(i):
    ps = T1[i]
    p = ps[1]
    T = table(["$x$", *[f"${a}$" for a, _ in ps]], [["$y$", *[f"${b}$" for _, b in ps]]])
    return P(f"Хүснэгтийн өгөгдлөөр хамаарлын график байгуулна. Дундах баганад тохирох цэгийг бичээрэй.{T}", f"A scatter plot is made from the table. Write the point for the middle column.{T}", f"${pt(*p)}$", [(f"${pt(p[1], p[0])}$", "swap-axes"), (f"${pt(p[0], ps[0][1])}$", "misread"), (f"${pt(ps[2][0], p[1])}$", "misread")],
             (f"$x = {p[0]}$, $y = {p[1]}$ тул цэг ${pt(*p)}$.", f"$x = {p[0]}$ and $y = {p[1]}$, so the point is ${pt(*p)}$."), ("Эхлээд $x$, дараа нь $y$.", "First $x$, then $y$."), [among(p, ps)])


@A.kind("open", 2, [(HRS, SC, ("хичээллэсэн цаг", "hours studied"), ("оноо", "score")), (DST, TIM, ("зай", "distance"), ("хугацаа", "travel time")), (AGE, PRC, ("утасны нас", "age of a phone"), ("үнэ", "price"))])
def _(x, y, a, b):
    return P(f"Судлаач {b[0]} нь {a[0]} гэсэн хэмжигдэхүүнээс хэрхэн хамаарахыг харуулах график зурна. Аль хэмжигдэхүүнийг хэвтээ тэнхлэгт авах вэ? Яагаад?", f"A graph should show how the {b[1]} depends on the {a[1]}. Which quantity goes on the horizontal axis, and why?", (f"{a[0]}, учир нь тайлбарлах хэмжигдэхүүн", f"the {a[1]}, because it does the explaining"),
             [((f"{b[0]}, учир нь илүү чухал", f"the {b[1]}, because it matters more"), "swap-axes"), (("аль нь ч болно, утга өөрчлөгдөхгүй", "either, the meaning stays the same"), "wrong-reason", ("Тэнхлэгийг солиход хандлагын шулууны утга өөрчлөгдөнө.", "Swapping the axes changes the meaning of the line of fit.")), ((f"{b[0]}, учир нь эхэлж хэмжинэ", f"the {b[1]}, because it is measured first"), "wrong-reason")],
             (f"Хамаарах хэмжигдэхүүн нь {b[0]} тул босоо тэнхлэгт, {a[0]} нь хэвтээ тэнхлэгт орно.", f"The {b[1]} depends on the other quantity, so it goes on the vertical axis and the {a[1]} on the horizontal one."), ("Аль нь нөгөөгөөсөө хамаарч байна вэ?", "Which one depends on the other?"), None)


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Хамаарлын төрөл", "Kinds of association"),
         ("Цэгүүдийн ерөнхий чиглэлийг зүүнээс баруун тийш харна.", "Look at the general direction from left to right."),
         ("Эерэг, сөрөг хамаарал, хамааралгүй тохиолдлыг ялгах.", "Tell positive, negative and no association apart."),
         ("Нэг цэгээр биш, бүх цэгээр дүгнэнэ.", "Judge by all the points, not by one."))
POS, NEG, NON = ("эерэг хамаарал", "positive association"), ("сөрөг хамаарал", "negative association"), ("хамааралгүй", "no association")


def assoc(i):
    return [(t, "direction" if {i, j} == {0, 1} else ("no-pattern" if i < 2 else "wrong-reason"), *([] if i < 2 else [("Цэгүүд тодорхой чиглэлгүй тархсан.", "The points are spread with no direction.")])) for j, t in enumerate((POS, NEG, NON)) if j != i] + [(("шалтгаант хамаарал", "one causes the other"), "cause")]


CLOUD = [(1, 60), (2, 20), (3, 85), (4, 45), (5, 75), (6, 15), (7, 55), (8, 80), (9, 35)]


@B.kind("figure", 1, [(s4, D4, 0), (s2, D2, 1), (s1, CLOUD, 2)])
def _(sf, ps, i):
    return P("Графикт ямар хамаарал харагдаж байна вэ? Чиглэлийг нь үгээр тайлбарлаарай.", "What kind of association does the graph show? Describe the direction in words.", (POS, NEG, NON)[i], assoc(i),
             [("$x$ өсөхөд $y$ ерөнхийдөө өснө.", "As $x$ grows, $y$ tends to grow."), ("$x$ өсөхөд $y$ ерөнхийдөө буурна.", "As $x$ grows, $y$ tends to fall."), ("$x$ өсөхөд $y$ тодорхой чиглэлээр өөрчлөгдөхгүй.", "As $x$ grows, $y$ does not move in one direction.")][i], ("Зүүнээс баруун тийш цэгүүд өгсөж байна уу?", "Do the points climb from left to right?"), [cov(ps, ">"), f"{r2(ps)} > Rational(9,10)"] if i == 0 else [cov(ps, "<"), f"{r2(ps)} > Rational(9,10)"] if i == 1 else [f"{r2(ps)} < Rational(1,20)"], fig=sf(ps))


@B.kind("recall", 1, [("гадаах температур ба халаалтын зардал", "outdoor temperature and heating cost", 1), ("хүүхдийн өндөр ба жин", "a child's height and mass", 0), ("төрсөн сар ба математикийн оноо", "month of birth and mathematics score", 2)])
def _(a, b, i):
    return P(f"Ямар хамаарал хүлээх вэ: {a}?", f"What association would you expect: {b}?", (POS, NEG, NON)[i], assoc(i),
             [("Нэг нь их байх тусам нөгөө нь их байх хандлагатай.", "Larger values of one tend to go with larger values of the other."), ("Нэг нь их байх тусам нөгөө нь бага байх хандлагатай.", "Larger values of one tend to go with smaller values of the other."), ("Нэг хэмжигдэхүүн нөгөөгийн талаар юу ч хэлэхгүй.", "One quantity tells nothing about the other.")][i], ("Нэг нь өсөхөд нөгөө нь яах вэ?", "When one grows, what happens to the other?"), None)


@B.kind("explain", 2, [([(1, 9), (2, 7), (3, 6), (4, 4), (5, 2)], 1), ([(2, 3), (4, 5), (6, 6), (8, 9), (10, 11)], 0), ([(1, 5), (2, 9), (3, 2), (4, 8), (5, 4)], 2)])
def _(ps, i):
    T = table(["$x$", *[f"${a}$" for a, _ in ps]], [["$y$", *[f"${b}$" for _, b in ps]]])
    return P(f"График зурахгүйгээр хүснэгтээс хамаарлын төрлийг тодорхойлоорой. Яаж мэдсэнээ бичээрэй.{T}", f"Decide the kind of association from the table without drawing. Write how you know.{T}", (POS, NEG, NON)[i], assoc(i),
             [("$x$ өсөх бүрд $y$ өссөн.", "Each time $x$ grows, $y$ grows."), ("$x$ өсөх бүрд $y$ буурсан.", "Each time $x$ grows, $y$ falls."), ("$y$ нэг өсөж, нэг буурч байна.", "$y$ goes up and down.")][i], ("$y$-ийн мөрийг дарааллаар нь уншаарай.", "Read the row of $y$ in order."), [cov(ps, ">"), f"{r2(ps)} > Rational(4,5)"] if i == 0 else [cov(ps, "<"), f"{r2(ps)} > Rational(4,5)"] if i == 1 else [f"{r2(ps)} < Rational(1,20)"])


CURVE = [[(0, 25), (1, 16), (2, 9), (3, 4), (4, 1), (5, 0), (6, 1), (7, 4), (8, 9), (9, 16)], [(0, 0), (1, 9), (2, 16), (3, 21), (4, 24), (5, 25), (6, 24), (7, 21), (8, 16), (9, 9)], [(0, 2), (1, 2.5), (2, 3), (3, 4), (4, 6), (5, 8), (6, 12), (7, 17), (8, 24), (9, 29)]]


@B.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    return P("Цэгүүд хамааралтай боловч шулуун дагуу байна уу, муруй дагуу байна уу? Үндэслэлээ бичээрэй.", "The points are related. Do they follow a line or a curve? Give your reason.", ("муруй, өөрчлөлтийн хурд тогтмол биш", "a curve, the rate of change is not constant"), [(("шулуун, цэгүүд дараалсан", "a line, the points come in order"), "wrong-reason", ("Дараалал шулууныг батлахгүй. Налалтуудыг жишээрэй.", "Being in order does not make a line. Compare the slopes.")), (("шулуун, өөрчлөлтийн хурд тогтмол", "a line, the rate of change is constant"), "misread"), (("хамааралгүй, цэгүүд тархсан", "no relation, the points are scattered"), "no-pattern")],
             ("Адил алхамд $y$ өөр өөр хэмжээгээр өөрчлөгдөж байна.", "Over equal steps $y$ changes by different amounts."), ("Хажуу хажуугийн цэгүүдийн өндрийн зөрүүг жишээрэй.", "Compare the height differences of neighbouring points."), [f"Ne({CURVE[i][1][1]}-({CURVE[i][0][1]}), {CURVE[i][-1][1]}-({CURVE[i][-2][1]}))"], fig=plane(x=(0, 10), y=(0, 30), points=CURVE[i], data=True, xStep=1, yStep=5))


TIGHT = [(1, 11), (2, 19), (3, 31), (4, 39), (5, 51), (6, 59), (7, 71), (8, 80)]
LOOSE = [(1, 5), (2, 35), (3, 20), (4, 60), (5, 30), (6, 75), (7, 45), (8, 90)]


@B.kind("compare", 2, [(0, 0), (1, 0), (0, 1)])
def _(right, down):
    f = lambda ps, dx: [(x + dx, 95 - y if down else y) for x, y in ps]
    a, b = f(LOOSE if right else TIGHT, 0), f(TIGHT if right else LOOSE, 10)
    sd = (("зүүн", "left"), ("баруун", "right"))
    g, w = (sd[1], sd[0]) if right else (sd[0], sd[1])
    return P("Зүүн талын бүлэг цэг ба баруун талын бүлэг цэгийн аль нь илүү хүчтэй хамааралтай вэ? Яагаад?", "Which group of points shows the stronger association, the left or the right? Why?", (f"{g[0]}, шулуунд илүү ойрхон", f"the {g[1]}, closer to a line"), [((f"{w[0]}, илүү өргөн тархсан", f"the {w[1]}, more spread out"), "direction", ("Өргөн тархалт хамаарал сул гэсэн үг.", "A wide spread means a weak association.")), (("адилхан, чиглэл нь ижил", "the same, both go the same way"), "wrong-reason", ("Чиглэл ижил ч хүч өөр байж болно.", "The direction can be the same and the strength different.")), ((f"{w[0]}, хамгийн өндөр цэгтэй", f"the {w[1]}, it has the highest point"), "wrong-reason")],
             ("Цэгүүд шулуунд ойр байх тусам хамаарал хүчтэй.", "The closer the points are to a line, the stronger the association."), ("Бүлэг бүрт шулуун татаж төсөөлөөрэй.", "Imagine a line through each group."), [f"{r2(TIGHT)} > {r2(LOOSE)}"], fig=plane(x=(0, 20), y=(0, 100), points=a + b, data=True, xStep=2, yStep=10))


@B.kind("explain", 3, [("Зайрмагийн борлуулалт", "ice cream sales", "живэлтийн тоо", "the number of drownings", "халуун өдрүүд", "hot days"), ("Гутлын размер", "shoe size", "уншиж чадах үгийн тоо", "the number of words a child can read", "хүүхдийн нас", "the child's age"), ("Галын машины тоо", "the number of fire engines", "галын хохирол", "the damage from a fire", "галын хэмжээ", "the size of the fire")])
def _(a, ae, b, be, c, ce):
    return P(f"{a} ба {b} эерэг хамааралтай. Нэг нь нөгөөгийн шалтгаан гэж хэлж болох уу? Боломжит тайлбар бичээрэй.", f"There is a positive association between {ae} and {be}. Can we say that one causes the other? Suggest an explanation.", (f"үгүй, хоёуланд нь {c} нөлөөлж болно", f"no, {ce} may affect both"), [(("тийм, эерэг хамаарал шалтгааныг батална", "yes, a positive association proves a cause"), "cause"), (("үгүй, хамаарал огт байхгүй", "no, there is no association"), "no-pattern", ("Хамаарал байгаа гэж нөхцөлд хэлсэн.", "The problem says there is an association.")), (("тийм, хоёулаа өсдөг тул", "yes, because both grow"), "cause")],
             (f"Гурав дахь хүчин зүйл буюу {c} хоёр хэмжигдэхүүнийг хоёуланг нь өсгөж болно.", f"A third factor, {ce}, can make both quantities larger."), ("Хоёуланд нь нөлөөлөх гурав дахь зүйл байна уу?", "Is there a third thing that affects both?"), None)


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Онцгой утга ба бөөгнөрөл", "Outliers and clusters"),
         ("Бусдаасаа тусдаа байгаа цэгийг онцгой утга гэнэ.", "A point that stands apart from the rest is an outlier."),
         ("Онцгой утга, бөөгнөрлийг олж, утгыг нь тайлбарлах.", "Find outliers and clusters and say what they mean."),
         ("Онцгой утгыг шууд хаяхгүй, эхлээд шалтгааныг нь асууна.", "Do not just delete an outlier. Ask first why it is there."))


@C.kind("figure", 1, [((-15, 20), 0), ((5, 95), 0), ((10, 90), 0)])
def _(o, _k):
    ps = [p for p in D2 if p[0] != o[0]] + [o]
    ps.sort()
    n = [p for p in ps if p != o]
    return P("Графикаас онцгой утгыг олж, координатыг нь бичээрэй.", "Find the outlier in the graph and write its coordinates.", f"${pt(*o)}$", [(f"${pt(o[1], o[0])}$", "swap-axes"), (f"${pt(*n[-1])}$", "misread", ("Энэ цэг бусадтай нэг чиглэлд байна.", "This point follows the others.")), (f"${pt(*n[0])}$", "misread", ("Энэ цэг бусадтай нэг чиглэлд байна.", "This point follows the others."))],
             (f"${pt(*o)}$ цэг бусад цэгийн чиглэлээс хол байна.", f"The point ${pt(*o)}$ is far from the direction of the others."), ("Аль цэг бусадтайгаа нэг эгнээнд биш вэ?", "Which point is out of line?"), far(o, ps), fig=s2(ps))


@C.kind("explain", 2, [((7, 20), 0), ((2, 90), 1), ((8, 30), 0)])
def _(o, i):
    ps = sorted([p for p in D1 if p[0] != o[0]] + [o])
    lo = ("олон цаг хичээллэсэн ч бага оноо авсан", "studied for many hours but scored low")
    hi = ("цөөн цаг хичээллэсэн ч өндөр оноо авсан", "studied for few hours but scored high")
    r, w = (lo, hi) if i == 0 else (hi, lo)
    return P(f"${pt(*o)}$ онцгой утга ямар сурагчийг илэрхийлж байна вэ? Боломжит нэг шалтгаан нэмж бичээрэй.", f"Which student does the outlier ${pt(*o)}$ stand for? Add one possible reason.", r, [(w, "swap-axes"), (("олон цаг хичээллэж, өндөр оноо авсан", "studied for many hours and scored high"), "misread"), (("цөөн цаг хичээллэж, бага оноо авсан", "studied for few hours and scored low"), "misread")],
             (f"${o[0]}$ цаг хичээллэж, ${o[1]}$ оноо авсан. Жишээ нь: " + ("тэр өдөр өвдсөн байж болно." if i == 0 else "сэдвийг өмнө нь мэддэг байсан байж болно."), f"The student studied for ${o[0]}$ hours and scored ${o[1]}$. For example: " + ("they may have been ill that day." if i == 0 else "they may have known the topic already.")), ("Хоёр координатыг үгээр уншаарай.", "Read both coordinates in words."), far(o, ps), fig=s1(ps))


CL = [([(1, 20), (1.5, 30), (2, 25), (2.5, 35), (2, 15), (7, 75), (7.5, 85), (8, 80), (8.5, 90)], 2, 5), ([(1, 80), (1.5, 90), (2, 85), (5, 45), (5.5, 55), (5, 50), (9, 15), (8.5, 20), (9, 25)], 3, 3), ([(2, 40), (2.5, 50), (3, 45), (2, 50), (3, 55), (3.5, 45), (8, 40), (8.5, 45), (9, 50)], 2, 6)]


@C.kind("figure", 1, [(0,), (1,), (2,)])
def _(i):
    ps, n, m = CL[i]
    return P("График хэдэн бөөгнөрөлтэй вэ? Хамгийн зүүн талын бөөгнөрөлд хэдэн цэг байна вэ?", "How many clusters does the graph have? How many points are in the leftmost one?", f"${n},\\ {m}$", [(f"${n+1},\\ {m}$", "misread"), (f"${len(ps)},\\ {m}$", "whole"), (f"${n},\\ {m+1}$", "misread"), (f"$1,\\ {len(ps)}$", "misread")],
             (f"Цэгүүд ${n}$ бүлэгт хуваагдана. Зүүн талынх нь ${m}$ цэгтэй.", f"The points fall into ${n}$ groups. The left one has ${m}$ points."), ("Хоорондоо ойр цэгүүдийг дугуйлаарай.", "Circle points that lie close together."), [f"{m} <= {len(ps)}"], fig=plane(x=(0, 10), y=(0, 100), points=ps, data=True, xStep=1, yStep=10))


@C.kind("multi-step", 3, [([4, 5, 6, 5, 40], 40), ([12, 14, 13, 13, 38], 38), ([20, 22, 21, 21, 1], 1)])
def _(v, o):
    a, b = Q(sum(v), 5), Q(sum(v) - o, 4)
    j = ",\\ ".join(map(str, v))
    return P(f"Өгөгдөл: ${j}$. Онцгой утгатай ба түүнгүй дунджийг олоорой. Хоёр дундаж хэдээр зөрөх вэ?", f"Data: ${j}$. Find the mean with and without the outlier. By how much do they differ?", f"${rat(abs(a-b))}$", [(f"${rat(abs(a-Q(sum(v)-o, 5)))}$", "wrong-total", ("Онцгой утгыг хасвал дөрвөн тоо үлдэнэ.", "Without the outlier only four numbers are left.")), (f"${rat(a)}$", "whole", ("Энэ нь онцгой утгатай дундаж.", "That is the mean with the outlier.")), (f"${rat(b)}$", "whole", ("Энэ нь онцгой утгагүй дундаж.", "That is the mean without the outlier."))],
             (f"${sum(v)} \\div 5 = {rat(a)}$, ${sum(v)-o} \\div 4 = {rat(b)}$. Зөрүү ${rat(abs(a-b))}$.", f"${sum(v)} \\div 5 = {rat(a)}$, ${sum(v)-o} \\div 4 = {rat(b)}$. The difference is ${rat(abs(a-b))}$."), ("Бусдаасаа хол тоо аль нь вэ?", "Which number is far from the rest?"), [f"Eq(Rational({sum(v)},5), {a})", f"Eq(Rational({sum(v)-o},4), {b})"])


@C.kind("open", 2, [("Хэмжилтийн алдаа гарсан нь тогтоогдсон", "It turned out to be a measuring mistake", 0), ("Хэмжилт зөв, өвөрмөц тохиолдол байсан", "The measurement is right, the case was unusual", 1), ("Хоёр тоог бичихдээ байрыг нь сольсон нь тогтоогдсон", "It turned out that two numbers were written in the wrong order", 2)])
def _(a, b, i):
    o = [("хасаад, хассанаа тэмдэглэх", "leave it out and say so"), ("үлдээгээд, тайлбар бичих", "keep it and explain it"), ("засаад, зөв утгаар нь тэмдэглэх", "correct it and plot the right value")]
    t = [("Буруу хэмжсэн утга бодит байдлыг харуулахгүй.", "A wrong measurement does not show what really happened."), ("Зөв хэмжсэн утга бодит мэдээлэл тул хасахгүй.", "A correct value is real information, so it stays."), ("Зөв утга нь мэдэгдэж байгаа тул засаж болно.", "The right value is known, so it can be corrected.")]
    return P(f"Графикт нэг онцгой утга гарав. {a}. Та юу хийх вэ?", f"A graph has one outlier. {b}. What would you do?", o[i], [(o[j], "wrong-reason", t[i]) for j in range(3) if j != i] + [(("чимээгүй устгах", "delete it silently"), "wrong-reason", ("Өгөгдлийг өөрчилснөө үргэлж тэмдэглэнэ.", "Always say when data were changed."))],
             t[i], ("Энэ утга бодит байдлыг харуулж байна уу?", "Does the value show what really happened?"), None)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хандлагын шулуун", "The line of fit"),
         ("Шулуун цэгүүдийн дундуур явж, хоёр талд нь ойролцоогоор тэнцүү цэг үлдэнэ.", "The line goes through the middle, with about as many points on each side."),
         ("Хандлагын шулууныг сонгож, тэгшитгэлийг нь бичих.", "Choose a line of fit and write its equation."),
         ("Шулуун бүх цэгийг дайрах албагүй.", "The line does not have to pass through every point."))


@D.kind("figure", 1, [("a",), ("b",), ("c",)])
def _(k):
    y0 = {"a": 0, "b": 10, "c": 20}[k]
    s = {"a": 10, "b": 8, "c": 6}[k]
    d = [4, -3, 3, -4, 4, -3, 3, -4]
    ps = [(x, y0 + s * x + d[x - 1]) for x in range(1, 9)]
    ls = [(s, y0, "k"), (s, y0 + 18, "m"), (-s, y0 + 9 * s, "n")]
    return P("$k$, $m$, $n$ шулуунаас аль нь хандлагын шулуун байж болох вэ? Бусад нь яагаад болохгүй вэ?", "Which of the lines $k$, $m$, $n$ can be the line of fit? Why not the others?", "$k$", [("$m$", "misread", ("Бүх цэг энэ шулууны нэг талд байна.", "All the points are on one side of this line.")), ("$n$", "direction"), (("бүгд", "all of them"), "wrong-reason", ("Шулуун цэгүүдийн дундуур явах ёстой.", "The line has to run through the middle of the points."))],
             ("$k$ цэгүүдийн дундуур явна. $m$ дээр байрласан, $n$ эсрэг чиглэлтэй.", "$k$ runs through the middle. $m$ is too high and $n$ goes the wrong way."), ("Хоёр талд нь хэдэн цэг байна вэ?", "How many points lie on each side?"), [f"Eq({sum(1 for a, b in ps if b > s*a + y0)}, 4)", f"Eq({sum(1 for a, b in ps if b > s*a + y0 + 18)}, 0)"], fig=plane(x=(0, 10), y=(0, 100), points=ps, data=True, xStep=1, yStep=10, lines=ls))


@D.kind("direct", 2, [((2, 30), (6, 70)), ((1, 25), (5, 45)), ((3, 80), (7, 40))])
def _(p, q):
    m = Q(q[1] - p[1], q[0] - p[0])
    b = p[1] - m * p[0]
    return P(f"Хандлагын шулуун ${pt(*p)}$ ба ${pt(*q)}$ цэгийг дайрна. Тэгшитгэлийг нь $y = mx + b$ хэлбэрээр бичээрэй.", f"A line of fit passes through ${pt(*p)}$ and ${pt(*q)}$. Write its equation as $y = mx + b$.", f"$y = {lin(m, b)}$", [(f"$y = {lin(b, m)}$", "slope-intercept"), (f"$y = {lin(m, p[1])}$", "arith", ("Огтлол нь цэгийн $y$ биш.", "The intercept is not the $y$ of the point.")), (f"$y = {lin(-m, b)}$", "sign"), (f"$y = {lin(m, 0)}$", "arith", ("Огтлолыг орхижээ.", "The intercept was left out."))],
             (f"$m = \\frac{{{q[1]} - {p[1]}}}{{{q[0]} - {p[0]}}} = {rat(m)}$, $b = {p[1]} - ({rat(m)}) \\cdot {p[0]} = {rat(b)}$.",) * 2, ("Эхлээд налалтыг ол.", "Find the slope first."), [f"Eq({m}*{p[0]}+{b}, {p[1]})", f"Eq({m}*{q[0]}+{b}, {q[1]})"])


@D.kind("figure", 2, [((8, 20), s1, D1), ((-2, 50), s2, D2), ((-100, 800), s3, D3)])
def _(l, sf, _d):
    m, b = l
    # points spread about this very line, so the picture and the line agree
    xs, k = {8: (range(1, 9), 4), -2: (range(-20, 20, 5), 5), -100: (range(0, 7), 40)}[m]
    ps = [(x, m * x + b + k * (1 if j % 3 else -1) * (1 if j % 2 else -1)) for j, x in enumerate(xs)]
    a = f"y = {lin(m, b)}"
    return P("Графикт татсан хандлагын шулууны тэгшитгэлийг бичээрэй.", "Write the equation of the line of fit in the graph.", f"${a}$", [(f"$y = {lin(-m, b)}$", "direction"), (f"$y = {lin(b, m)}$", "slope-intercept"), (f"$y = {lin(m, 0)}$", "arith", ("Огтлолыг орхижээ.", "The intercept was left out.")), (f"$y = {lin(m, b + abs(m) * 5)}$", "misread")],
             (f"$x = 0$ үед $y = {b}$, $x$ нэгээр өсөхөд $y$-ийн өөрчлөлт ${m}$.", f"At $x = 0$, $y = {b}$. When $x$ grows by one, the change in $y$ is ${m}$."), ("$y$ тэнхлэгийг хаана огтолж байна вэ?", "Where does it cross the $y$-axis?"), [f"Eq({m}*0+{b}, {b})"], fig=sf(ps, lines=[(m, b)]))


@D.kind("compare", 2, [((1, 14), (2, 15), (3, 22), (4, 23), 4, 9), ((1, 21), (2, 16), (3, 17), (4, 12), -2, 22), ((1, 8), (2, 14), (3, 16), (4, 22), 4, 5)])
def _(p, q, r, s, m, b):
    n = [y - (m * x + b) for x, y in (p, q, r, s)]
    up, dn = sum(1 for v in n if v > 0), sum(1 for v in n if v < 0)
    j = ",\\ ".join(pt(*t) for t in (p, q, r, s))
    return P(f"$y = {lin(m, b)}$ шулууны дээр хэдэн цэг, доор хэдэн цэг байна вэ? Цэгүүд: ${j}$.", f"How many of the points are above the line $y = {lin(m, b)}$ and how many below? Points: ${j}$.", (f"дээр ${up}$, доор ${dn}$", f"${up}$ above, ${dn}$ below"), [((f"дээр ${a}$, доор ${c}$", f"${a}$ above, ${c}$ below"), "misread", ("Цэг бүрийн $y$-ийг шулуун дээрх $y$-тэй жишээрэй.", "Compare each $y$ with the $y$ on the line.")) for a, c in ((dn, up), (4, 0), (0, 4), (3, 1), (1, 3)) if (a, c) != (up, dn)],
             ("Шулуун дээрх утгууд: " + ", ".join(f"${m*x+b}$" for x in (1, 2, 3, 4)) + ".", "Values on the line: " + ", ".join(f"${m*x+b}$" for x in (1, 2, 3, 4)) + "."), ("$x = 1, 2, 3, 4$ үед шулуун дээрх утгыг ол.", "Find the values on the line at $x = 1, 2, 3, 4$."), [f"Eq({up}+{dn}, {sum(1 for v in n if v)})"])


@D.kind("recall", 1, [("цэгүүд тодорхой чиглэлгүй тархсан", "the points are spread with no direction", 0), ("цэгүүд шулуунд ойрхон, өгсөж байна", "the points climb close to a line", 1), ("цэгүүд парабол дагуу байрласан", "the points follow a parabola", 2)])
def _(a, b, i):
    o = [("болохгүй, хамааралгүй", "no, there is no association"), ("болно, шугаман хамаарал", "yes, the association is linear"), ("болохгүй, хамаарал муруй", "no, the association is curved")]
    return P(f"Графикт {a}. Хандлагын шулуун татах нь утга учиртай юу?", f"In a graph {b}. Does a line of fit make sense?", o[i], [(o[j], "wrong-reason") for j in range(3) if j != i] + [(("болно, ямар ч графикт татаж болно", "yes, any graph can have one"), "wrong-reason", ("Шулуун зөвхөн шугаман хамаарлыг тайлбарлана.", "A line describes only a linear association."))],
             [("Чиглэлгүй бол шулуун юу ч тайлбарлахгүй.", "With no direction, a line explains nothing."), ("Цэгүүд шулуунд ойр байвал шулуун тэдгээрийг сайн илэрхийлнэ.", "When the points lie near a line, the line describes them well."), ("Муруйг шулуунаар илэрхийлбэл таамаглал буруу гарна.", "A line in place of a curve gives wrong predictions.")][i], ("Цэгүүд шулуунтай төстэй юу?", "Do the points look like a line?"), None)


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Таамаглал ба тайлбар", "Predicting and explaining"),
         ("Хариу бүрийг нэгжтэй нь бичиж, утгыг нь үгээр тайлбарлана.", "Give units with every answer and say what it means."),
         ("Хандлагын шулуунаар таамаглаж, налалт, огтлолын утгыг хэлэх.", "Predict with a line of fit and explain its slope and intercept."),
         ("Өгөгдлийн мужаас холдох тусам таамаглал найдваргүй болно.", "The further from the data, the less you can trust a prediction."))


def ex(e):
    """'$y = -2x + 50$' -> ('(-2)', '-2', '50')."""
    import re
    m, b = re.match(r"\$y = (-?[\d.]+)x \+ (\d+)\$", e).groups()
    return f"({m})", m, b


M1 = [(8, 30, 5), (6, 40, 7), (9, 20, 6)]


@E.kind("modelling", 1, M1)
def _(m, b, x):
    y = m * x + b
    return P(f"$x$ цаг хичээллэсэн сурагчийн оноог $y = {lin(m, b)}$ шулуунаар таамаглана. ${x}$ цаг хичээллэвэл хэдэн оноо авах вэ?", f"The line $y = {lin(m, b)}$ predicts the score after $x$ hours of study. What score does it predict for ${x}$ hours?", f"${y}$", [(f"${m*x}$", "arith", ("Огтлолыг нэмээгүй байна.", "The intercept was not added.")), (f"${m+x+b}$", "arith", ("Налалтыг $x$-ээр үржүүлнэ, нэмэхгүй.", "Multiply the slope by $x$, do not add.")), (f"${b*x+m}$", "slope-intercept"), (f"${y+m}$", "arith")],
             (f"$y = {m} \\cdot {x} + {b} = {y}$.",) * 2, (f"$x = {x}$ утгыг орлуулаарай.", f"Put in $x = {x}$."), [f"Eq({m}*{x}+{b}, {y})"])


@E.kind("reverse", 2, [(8, 30, 6), (5, 45, 7), (7, 25, 9)])
def _(m, b, x):
    y = m * x + b
    return P(f"Оноог $y = {lin(m, b)}$ шулуунаар таамаглана. ${y}$ оноо авахын тулд хэдэн цаг хичээллэх хэрэгтэй вэ?", f"The line $y = {lin(m, b)}$ predicts scores. How many hours of study give a predicted score of ${y}$?", (f"${x}$ цаг", f"${x}$ hours"), [((f"${m*y+b}$ цаг", f"${m*y+b}$ hours"), "swap-axes", (f"Өгсөн тоо нь $y$, $x$ биш.", "The given number is $y$, not $x$.")), ((f"${rat(Q(y+b, m))}$ цаг", f"${rat(Q(y+b, m))}$ hours"), "sign"), ((f"${y-b}$ цаг", f"${y-b}$ hours"), "arith", ("Налалтад хуваах үлджээ.", "It still has to be divided by the slope.")), ((f"${x+1}$ цаг", f"${x+1}$ hours"), "arith")],
             (f"${y} = {lin(m, b)}$, ${y-b} = {m}x$, $x = {x}$.",) * 2, ("$y$-ийг мэдэж байна, $x$-ийг олно.", "You know $y$ and need $x$."), [f"Eq({m}*{x}+{b}, {y})"])


@E.kind("explain", 2, [("$y = -2x + 50$", "Температур $x$ (°C), зарсан цай $y$ (аяга)", "temperature $x$ (°C), cups of tea sold $y$", ("градус нэмэгдэхэд цай ойролцоогоор $2$ аягаар цөөрнө", "each extra degree means about $2$ fewer cups"), ("$0$ градуст ойролцоогоор $50$ аяга зарна", "at $0$ degrees about $50$ cups are sold"), ("градус нэмэгдэхэд цай $50$ аягаар цөөрнө", "each extra degree means $50$ fewer cups"), ("градус нэмэгдэхэд цай $2$ аягаар нэмэгдэнэ", "each extra degree means $2$ more cups")),
                        ("$y = -100x + 800$", "Утасны нас $x$ (жил), үнэ $y$ (мянган төгрөг)", "age of a phone $x$ (years), price $y$ (thousand tugriks)", ("жил бүр үнэ ойролцоогоор $100$ мянгаар буурна", "each year the price falls by about $100$ thousand"), ("шинэ утас ойролцоогоор $800$ мянган төгрөг", "a new phone costs about $800$ thousand"), ("жил бүр үнэ $800$ мянгаар буурна", "each year the price falls by $800$ thousand"), ("жил бүр үнэ $100$ мянгаар өснө", "each year the price rises by $100$ thousand")),
                        ("$y = 4x + 3$", "Зай $x$ (км), хугацаа $y$ (мин)", "distance $x$ (km), time $y$ (min)", ("км тутамд ойролцоогоор $4$ минут нэмэгдэнэ", "each kilometre adds about $4$ minutes"), ("$0$ км-т ойролцоогоор $3$ минут", "$0$ km takes about $3$ minutes"), ("км тутамд $3$ минут нэмэгдэнэ", "each kilometre adds $3$ minutes"), ("$4$ км тутамд $1$ минут нэмэгдэнэ", "each $4$ km add $1$ minute"))])
def _(e, c, ce, s, i, w1, w2):
    return P(f"Хандлагын шулуун {e}. {c}. Налалтын утгыг өгүүлбэрээр тайлбарлаарай.", f"The line of fit is {e}, with {ce}. Explain the slope in a sentence.", s, [(i, "slope-intercept", ("Энэ нь огтлолын утга.", "That is what the intercept says.")), (w1, "slope-intercept"), (w2, "direction", ("Налалтын тэмдэг ба нэгжийг шалгаарай.", "Check the sign and the units of the slope."))],
             ("Налалт нь $x$ нэгээр нэмэгдэхэд $y$ хэдээр өөрчлөгдөхийг хэлнэ.", "The slope says how much $y$ changes when $x$ grows by one."), ("$x$ нэгээр өсөхөд юу болох вэ?", "What happens when $x$ grows by one?"), [f"Eq(expand({ex(e)[0]}*(x + 1) - {ex(e)[0]}*x), {ex(e)[1]})"])


@E.kind("explain", 2, [("$y = 8x + 30$", ("огт хичээллээгүй сурагч ойролцоогоор $30$ оноо авна", "a student who does not study scores about $30$"), ("цаг тутамд оноо $30$-аар нэмэгдэнэ", "each hour adds $30$ points"), ("$30$ цаг хичээллэвэл $0$ оноо авна", "$30$ hours of study give $0$ points"), "Хичээллэсэн цаг $x$, оноо $y$", "hours studied $x$, score $y$"),
                        ("$y = -100x + 900$", ("шинэ утас ойролцоогоор $900$ мянган төгрөг", "a new phone costs about $900$ thousand"), ("жил бүр үнэ $900$ мянгаар буурна", "each year the price falls by $900$ thousand"), ("$900$ жилийн дараа үнэгүй болно", "after $900$ years it is worth nothing"), "Утасны нас $x$ (жил), үнэ $y$ (мянган төгрөг)", "age of a phone $x$ (years), price $y$ (thousand tugriks)"),
                        ("$y = 0.5x + 20$", ("тэжээл өгөөгүй ургамал ойролцоогоор $20$ см", "a plant with no feed is about $20$ cm tall"), ("грамм тутамд өндөр $20$ см нэмэгдэнэ", "each gram adds $20$ cm"), ("$20$ г тэжээлд өндөр $0$ см", "$20$ g of feed give $0$ cm"), "Ургамлын тэжээл $x$ (г), өндөр $y$ (см)", "plant feed $x$ (g), height $y$ (cm)")])
def _(e, a, w1, w2, c, ce):
    return P(f"{c}. Хандлагын шулуун {e}. Огтлолын утгыг өгүүлбэрээр тайлбарлаарай.", f"The line of fit is {e}, with {ce}. Explain the intercept in a sentence.", a, [(w1, "slope-intercept", ("Ингэвэл энэ тоо налалт байх ёстой.", "Then this number would have to be the slope.")), (w2, "swap-axes"), (("энэ тоо утга учиргүй", "this number has no meaning"), "wrong-reason", ("$x = 0$ үед ямар утга гарахыг бодоорой.", "Think what comes out at $x = 0$."))],
             ("Огтлол нь $x = 0$ үеийн $y$-ийн таамаглал.", "The intercept is the predicted $y$ at $x = 0$."), ("$x = 0$ юу гэсэн үг вэ?", "What does $x = 0$ mean here?"), [f"Eq({ex(e)[0]}*0 + {ex(e)[2]}, {ex(e)[2]})"])


@E.kind("explain", 3, [(8, 30, 1, 8, 4, 20), (6, 40, 2, 9, 5, 15), (9, 20, 1, 7, 3, 12)])
def _(m, b, lo, hi, x, z):
    return P(f"Өгөгдөл ${lo}$ цагаас ${hi}$ цаг хүртэл байсан. $y = {lin(m, b)}$ шулуунаар $x = {x}$ ба $x = {z}$ үеийн оноог таамаглав. Аль таамаглал найдвартай вэ? Яагаад?", f"The data ran from ${lo}$ to ${hi}$ hours. The line $y = {lin(m, b)}$ is used to predict scores at $x = {x}$ and $x = {z}$. Which prediction can be trusted, and why?", (f"$x = {x}$, өгөгдлийн мужид байна", f"$x = {x}$, it is inside the data"), [((f"$x = {z}$, утга нь их", f"$x = {z}$, the value is larger"), "extrapolate"), (("хоёулаа, шулуун нэг", "both, it is the same line"), "extrapolate"), (("аль нь ч биш, таамаглал үргэлж буруу", "neither, predictions are always wrong"), "wrong-reason", ("Мужийн дотор таамаглал сайн ажиллана.", "Inside the data a prediction works well."))],
             (f"$x = {z}$ үед $y = {m*z+b}$ гарна. Энэ нь $100$ онооноос их, боломжгүй.", f"At $x = {z}$ the line gives $y = {m*z+b}$, more than $100$ points, which is impossible."), ("Хоёр утгыг өгөгдлийн мужтай жишээрэй.", "Compare both values with the range of the data."), [f"{lo} <= {x}", f"{x} <= {hi}", f"{z} > {hi}", f"{m*z+b} > 100"])


@E.kind("multi-step", 3, [(8, 30, 5, 75), (6, 40, 8, 80), (9, 20, 4, 60)])
def _(m, b, x, y):
    p = m * x + b
    d = y - p
    return P(f"Шулуун $y = {lin(m, b)}$. ${x}$ цаг хичээллэсэн сурагч үнэндээ ${y}$ оноо авчээ. Жинхэнэ онооноос таамаглалыг хасаарай. Тэмдэг нь юу хэлж байна вэ?", f"The line is $y = {lin(m, b)}$. A student who studied for ${x}$ hours really scored ${y}$. Subtract the prediction from the real score. What does the sign tell you?", f"${d}$",
             [(f"${-d}$", "direction", ("Хасах дарааллыг сольжээ.", "Subtracted in the wrong order.")), (f"${y - m*x}$", "arith", ("Огтлолыг орхижээ.", "The intercept was left out.")), (f"${p}$", "misread", ("Энэ нь таамаглал өөрөө.", "That is the prediction itself."))],
             (f"Таамаглал ${m} \\cdot {x} + {b} = {p}$. ${y} - {p} = {d}$: " + ("эерэг тул оноо таамаглалаас өндөр." if d > 0 else "сөрөг тул оноо таамаглалаас доогуур."), f"The prediction is ${m} \\cdot {x} + {b} = {p}$. ${y} - {p} = {d}$: " + ("positive, so the score is above the prediction." if d > 0 else "negative, so the score is below the prediction.")), ("Эхлээд таамаглалыг ол.", "Find the prediction first."), [f"Eq({m}*{x}+{b}, {p})", f"Eq({y}-{p}, {d})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Хоёр чиглэлт хүснэгт", "Two-way tables"),
          ("Мөр ба баганын нийлбэрийг эхэлж шалгана.", "Check the row and column totals first."),
          ("Хүснэгтийг гүйцээж, харьцангуй давтамж олох.", "Complete a table and find relative frequencies."),
          ("«Хүү нарын дундаас» гэвэл зөвхөн хүү нарын нийлбэрт хуваана.", "“Of the boys” means dividing by the boys' total only."))
TW = [(18, 12, 9, 21, ("Дугуйлантай", "In a club"), ("Дугуйлангүй", "Not in a club")), (22, 18, 14, 26, ("Нохойтой", "Has a dog"), ("Нохойгүй", "No dog")), (35, 15, 20, 30, ("Унадаг дугуйтай", "Has a bicycle"), ("Унадаг дугуйгүй", "No bicycle"))]
BOY, GIRL, TOT = ("Хүү", "Boys"), ("Охин", "Girls"), ("Нийт", "Total")


def tw(i, hide=()):
    a, b, c, d, p, q = TW[i]
    v = {"a": a, "b": b, "c": c, "d": d, "ab": a + b, "cd": c + d, "ac": a + c, "bd": b + d, "n": a + b + c + d}
    g = lambda k: hide[k] if isinstance(hide, dict) and k in hide else f"${v[k]}$"
    return v, tuple(table(["", p[k], q[k], TOT[k]], [[BOY[k], g("a"), g("b"), g("ab")], [GIRL[k], g("c"), g("d"), g("cd")], [TOT[k], g("ac"), g("bd"), g("n")]]) for k in (0, 1))


@G_.kind("direct", 1, [(0,), (1,), (2,)])
def _(i):
    v, T = tw(i, {"b": "$x$", "cd": "$y$"})
    return P(f"$x$ ба $y$-ийг олоорой.{T[0]}", f"Find $x$ and $y$.{T[1]}", f"$x = {v['b']},\\ y = {v['cd']}$", [(f"$x = {v['ab']+v['a']},\\ y = {v['cd']}$", "sign", ("Нийлбэрээс хасна, нэмэхгүй.", "Subtract from the total, do not add.")), (f"$x = {v['cd']},\\ y = {v['b']}$", "swap-axes", ("Хоёр хариуг сольжээ.", "The two answers are swapped.")), (f"$x = {v['b']},\\ y = {abs(v['c']-v['d'])}$", "sign", ("Мөрийн нийлбэрийг олохдоо нэмнэ.", "Add to get a row total.")), (f"$x = {v['b']+1},\\ y = {v['cd']-1}$", "arith")],
             (f"$x = {v['ab']} - {v['a']} = {v['b']}$, $y = {v['c']} + {v['d']} = {v['cd']}$.",) * 2, ("Мөр бүрийн нийлбэрийг ашиглаарай.", "Use the total of each row."), [f"Eq({v['ab']}-{v['a']}, {v['b']})", f"Eq({v['c']}+{v['d']}, {v['cd']})"])


@G_.kind("direct", 1, [(0,), (1,), (2,)])
def _(i):
    v, T = tw(i)
    p = TW[i][4]
    r = lambda a, b: f"${rat(Q(a, b))}$"
    return P(f"Бүх сурагчийн хэдэн хэсэг нь энэ хүснэгтийн эхний баганад («{p[0]}») орсон бэ?{T[0]}", f"What fraction of all the students is in the first column (“{p[1]}”)?{T[1]}", r(v["ac"], v["n"]), [(r(v["a"], v["n"]), "wrong-total", ("Зөвхөн хүү нарыг тоолжээ.", "Only the boys were counted.")), (r(v["ac"], v["bd"]), "wrong-total", ("Нийт сурагчийн тоонд хуваана.", "Divide by the number of all students.")), (r(v["ac"], v["ab"]), "wrong-total"), (r(v["bd"], v["n"]), "misread")],
             (f"${F(v['ac'], v['n'])} = {rat(Q(v['ac'], v['n']))}$.",) * 2, ("Нийт хэдэн сурагч байна вэ?", "How many students are there in all?"), [f"Eq(Rational({v['ac']},{v['n']}), {Q(v['ac'], v['n']) if Q(v['ac'], v['n']).q == 1 else 'Rational(%d,%d)' % (Q(v['ac'], v['n']).p, Q(v['ac'], v['n']).q)})"])


@G_.kind("direct", 2, [(0,), (1,), (2,)])
def _(i):
    v, T = tw(i)
    p = TW[i][4]
    pc = lambda a, b: f"${rat(Q(100*a, b))}\\%$"
    r = Q(100 * v["a"], v["ab"])
    return P(f"Хүү нарын дундаас хэдэн хувь нь «{p[0]}» баганад орсон бэ?{T[0]}", f"What percentage of the boys is in the column “{p[1]}”?{T[1]}", pc(v["a"], v["ab"]), [(f"${round(100*v['a']/v['n'])}\\%$", "wrong-total", ("Хүү нарын нийлбэрт хуваана.", "Divide by the number of boys.")), (pc(v["b"], v["ab"]), "misread", ("Нөгөө баганыг авчээ.", "The other column was used.")), (f"${round(100*v['a']/v['ac'])}\\%$", "wrong-total", ("Багана биш, мөрийн нийлбэрт хуваана.", "Divide by the row total, not the column total.")), (f"${v['a']}\\%$", "arith", ("Энэ нь хүний тоо, хувь биш.", "That is a number of people, not a percentage."))],
             (f"${F(v['a'], v['ab'])} = {rat(r)}\\%$.",) * 2, ("Хүү нар нийт хэд вэ?", "How many boys are there?"), [f"Eq(Rational({100*v['a']},{v['ab']}), {r})"])


@G_.kind("compare", 3, [(0,), (1,), (2,)])
def _(i):
    v, T = tw(i)
    b, g = Q(100 * v["a"], v["ab"]), Q(100 * v["c"], v["cd"])
    assert abs(b - g) >= 10
    A1 = (f"тийм, ${rat(b)}\\%$ ба ${rat(g)}\\%$ ялгаатай", f"yes, ${rat(b)}\\%$ and ${rat(g)}\\%$ differ")
    return P(f"Эхний баганад орсон хүү ба охидын хувийг тус тусад нь олоорой. Хүйс ба энэ шинж хамааралтай юу?{T[0]}", f"Find what percentage of the boys and of the girls is in the first column. Is there an association between the two?{T[1]}", A1, [((f"үгүй, ${rat(b)}\\%$ ба ${rat(g)}\\%$ ойролцоо", f"no, ${rat(b)}\\%$ and ${rat(g)}\\%$ are close"), "wrong-reason", ("Энэ хоёр хувь илэрхий ялгаатай.", "These percentages clearly differ.")), ((f"тийм, ${v['a']}$ ба ${v['c']}$ ялгаатай", f"yes, ${v['a']}$ and ${v['c']}$ differ"), "wrong-total", ("Хүний тоог биш, хувийг жишнэ.", "Compare percentages, not numbers of people.")), (("үгүй, нийт тоо адил", "no, the totals match"), "wrong-reason")],
             (f"${F(v['a'], v['ab'])} = {rat(b)}\\%$, ${F(v['c'], v['cd'])} = {rat(g)}\\%$. Хувиуд илэрхий ялгаатай тул хамаарал бий.", f"${F(v['a'], v['ab'])} = {rat(b)}\\%$, ${F(v['c'], v['cd'])} = {rat(g)}\\%$. The percentages clearly differ, so there is an association."), ("Мөр бүрийг өөрийнх нь нийлбэрт хуваана.", "Divide each row by its own total."), [f"Eq(Rational({100*v['a']},{v['ab']}), Rational({b.p},{b.q}))", f"Eq(Rational({100*v['c']},{v['cd']}), Rational({g.p},{g.q}))"])


@G_.kind("multi-step", 2, [(50, 30, 14, 9), (80, 45, 28, 15), (60, 36, 20, 11)])
def _(n, m, a, c):
    # n people; m like football, of them a boys... build whole table
    boys = a + c
    d = n - m - c
    return P(f"${n}$ сурагчаас ${m}$ нь өглөөний цай уудаг. Хүү нар ${boys}$, тэдний ${a}$ нь өглөөний цай уудаг. Өглөөний цай уудаггүй охин хэд вэ? Хүснэгт зохиогоорой.", f"Of ${n}$ students ${m}$ eat breakfast. There are ${boys}$ boys, of whom ${a}$ eat breakfast. How many girls do not eat breakfast? Make a table.", f"${d}$", [(f"${n-m}$", "whole", ("Энэ нь өглөөний цай уудаггүй бүх сурагч.", "That is everyone who does not eat breakfast.")), (f"${m-a}$", "misread", ("Энэ нь өглөөний цай уудаг охид.", "Those are the girls who do eat breakfast.")), (f"${n-boys}$", "whole", ("Энэ нь бүх охин.", "That is all the girls.")), (f"${c}$", "misread")],
             (f"Уудаггүй нийт ${n} - {m} = {n-m}$, үүнээс хүү ${boys} - {a} = {c}$. ${n-m} - {c} = {d}$.", f"In all ${n} - {m} = {n-m}$ do not, of whom ${boys} - {a} = {c}$ are boys. ${n-m} - {c} = {d}$."), ("Хүснэгтэд мэдэх тоонуудаа бичээрэй.", "Write the numbers you know in a table."), [f"Eq({n}-{m}-{c}, {d})", f"{d} > 0"])


@G_.kind("reverse", 3, [(40, 25, 35), (60, 40, 45), (75, 60, 40)])
def _(pc, b, g):
    # pc% of b boys + 40/20% of g girls
    a = Q(pc * b, 100)
    q = 40 if g != 45 else 20
    c = Q(q * g, 100)
    if a.q != 1:
        b = 20
        a = Q(pc * b, 100)
    return P(f"Ангийн ${b}$ хүүгийн ${pc}\\%$, ${g}$ охины ${q}\\%$ нь шатар тоглодог. Нийт хэдэн сурагч шатар тоглодог вэ?", f"Of ${b}$ boys ${pc}\\%$ play chess, and of ${g}$ girls ${q}\\%$ do. How many students play chess altogether?", f"${a+c}$", [(f"${a}$", "whole", ("Зөвхөн хүү нарыг тоолжээ.", "Only the boys were counted.")), (f"${rat(Q((pc+q)*(b+g), 200))}$", "wrong-total", ("Хувиудыг дундажилж болохгүй: бүлгүүд өөр хэмжээтэй.", "The percentages cannot be averaged: the groups differ in size.")), (f"${pc+q}$", "arith"), (f"${a+c+2}$", "arith")],
             (f"${b} \\cdot {F(pc, 100)} = {a}$, ${g} \\cdot {F(q, 100)} = {c}$. ${a} + {c} = {a+c}$.",) * 2, ("Бүлэг бүрийг тусад нь бодоорой.", "Work out each group on its own."), [f"Eq(Rational({pc*b},100), {a})", f"Eq(Rational({q*g},100), {c})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Дүгнэлт бүрийг өгөгдөлтэй тулгаж шалгана.", "Check every conclusion against the data."),
         ("Өгөгдлөөс гаргасан буруу дүгнэлтийг таньж засах.", "Recognise and correct wrong conclusions from data."),
         ("«Өгөгдөл үүнийг үнэхээр хэлж байна уу?» гэж асуугаарай.", "Ask: “Do the data really say that?”"))


@G.kind("find-the-mistake", 1, [((3, 55), s1), ((5, 26), s4), ((2, 650), s3)])
def _(p, sf):
    return P(f"Тэмүүлэн графикийн нэг цэгийг ${pt(p[1], p[0])}$ гэж бичив. Юуг андуурсан бэ? Зөв бичээрэй.", f"Temuulen wrote one of the points of the graph as ${pt(p[1], p[0])}$. What was mixed up? Write it correctly.", (f"тэнхлэгүүдийг сольсон, ${pt(*p)}$", f"the axes were swapped, ${pt(*p)}$"), [((f"алдаагүй, ${pt(p[1], p[0])}$", f"nothing, ${pt(p[1], p[0])}$"), "swap-axes"), ((f"тэмдгийг алдсан, ${pt(-p[1], p[0])}$", f"the sign was lost, ${pt(-p[1], p[0])}$"), "sign"), ((f"тэнхлэгүүдийг сольсон, ${pt(p[0]+1, p[1])}$", f"the axes were swapped, ${pt(p[0]+1, p[1])}$"), "misread")],
             (f"Хэвтээ координат эхэнд бичигдэнэ: ${pt(*p)}$.", f"The horizontal coordinate comes first: ${pt(*p)}$."), ("Аль координат эхэнд бичигддэг вэ?", "Which coordinate is written first?"), [among(p, {s1: D1, s4: D4, s3: D3}[sf])], fig=sf())


@G.kind("find-the-mistake", 2, [("Гар утас их хэрэглэдэг сурагчид бага унтдаг. Тиймээс утас нойр хулжаадаг нь батлагдсан.", "Students who use their phones more sleep less. So it is proved that phones ruin sleep."), ("Ном их уншдаг хүүхэд өндөр оноо авдаг. Тиймээс ном унших нь оноог өсгөдөг нь батлагдсан.", "Children who read more score higher. So it is proved that reading raises scores."), ("Нүдний шилтэй хүмүүс илүү олон ном уншдаг. Тиймээс шил зүүвэл хүн ном унших дуртай болно.", "People with glasses read more books. So wearing glasses makes you like reading.")])
def _(a, b):
    return P(f"Анужингийн дүгнэлтийг шалгаарай: «{a}» Юу нь буруу вэ?", f"Check Anujin's conclusion: “{b}” What is wrong with it?", ("хамаарлаас шалтгаан гаргасан", "it takes an association for a cause"), [(("хамаарал сөрөг байх ёстой", "the association should be negative"), "direction"), (("буруу зүйл алга", "nothing is wrong"), "cause"), (("график зураагүй", "no graph was drawn"), "wrong-reason", ("График зурсан ч шалтгаан батлагдахгүй.", "Even a graph would not prove a cause."))],
             ("Хамаарал хоёр зүйл хамт өөрчлөгдөхийг л харуулна. Өөр хүчин зүйл нөлөөлсөн байж болно.", "An association only shows that two things change together. Something else may be behind it."), ("Өгөгдөл шалтгааныг харуулж байна уу?", "Do the data show a cause?"), None)


@G.kind("find-the-mistake", 2, [(8, 30, 5), (6, 40, 4), (9, 25, 7)])
def _(m, b, x):
    return P(f"Мөнхөө $y = {lin(m, b)}$ шулуунаар $x = {x}$ үед $y = ({m} + {b}) \\cdot {x} = {(m+b)*x}$ гэж бодов. Алдааг засаарай.", f"With the line $y = {lin(m, b)}$ Munkhuu worked out $y = ({m} + {b}) \\cdot {x} = {(m+b)*x}$ at $x = {x}$. Correct the mistake.", f"${m*x+b}$", [(f"${m*x}$", "arith", ("Огтлолыг нэмэх үлджээ.", "The intercept still has to be added.")), (f"${m+x+b}$", "arith"), (f"${b*x+m}$", "slope-intercept"), (f"${(m+b)*x}$", "arith")],
             (f"$x$ зөвхөн налалтаар үржигдэнэ: ${m} \\cdot {x} + {b} = {m*x+b}$.", f"Only the slope is multiplied by $x$: ${m} \\cdot {x} + {b} = {m*x+b}$."), ("Аль тоо $x$-ээр үржигдэж байна вэ?", "Which number is multiplied by $x$?"), [f"Eq({m}*{x}+{b}, {m*x+b})"])


@G.kind("find-the-mistake", 3, [(12, 40, 8, 20), (15, 60, 12, 40), (18, 45, 14, 28)])
def _(a, n, c, k):
    p, q = Q(100 * a, n), Q(100 * c, k)
    return P(f"$8$А ангийн ${n}$ сурагчийн ${a}$, $8$Б ангийн ${k}$ сурагчийн ${c}$ нь сагс тоглодог. Дөлгөөн «$8$А ангид сагс илүү түгээмэл, ${a} > {c}$» гэв. Зөв үү? Хувиар жишээрэй.", f"In class $8$A ${a}$ of ${n}$ students play basketball, in class $8$B ${c}$ of ${k}$. Dulguun says “basketball is more common in $8$A, ${a} > {c}$”. Is that right? Compare percentages.", (f"үгүй, ${rat(p)}\\% < {rat(q)}\\%$", f"no, ${rat(p)}\\% < {rat(q)}\\%$"), [((f"тийм, ${a} > {c}$", f"yes, ${a} > {c}$"), "wrong-total", ("Ангиуд өөр тооны сурагчтай.", "The classes have different sizes.")), ((f"тийм, ${rat(q)}\\% > {rat(p)}\\%$", f"yes, ${rat(q)}\\% > {rat(p)}\\%$"), "direction"), (("адилхан", "they are the same"), "arith")],
             (f"${F(a, n)} = {rat(p)}\\%$, ${F(c, k)} = {rat(q)}\\%$.",) * 2, ("Анги бүр хэдэн сурагчтай вэ?", "How many students are in each class?"), [f"Eq(Rational({100*a},{n}), Rational({p.p},{p.q}))", f"Eq(Rational({100*c},{k}), Rational({q.p},{q.q}))", f"{a}*{k} < {c}*{n}"])


@G.kind("find-the-mistake", 2, [(-100, 900, 12), (-80, 720, 10), (-150, 1200, 9)])
def _(m, b, x):
    y = m * x + b
    z = Q(-b, m)
    return P(f"Утасны үнэ (мянган төгрөг) $y = {lin(m, b)}$. Билгүүн ${x}$ жилийн дараах үнийг ${y}$ гэж таамаглав. Тооцоо зөв үү? Таамаглал утга учиртай юу?", f"The price of a phone (thousand tugriks) follows $y = {lin(m, b)}$. Bilguun predicts ${y}$ after ${x}$ years. Is the calculation right? Does the prediction make sense?", ("тооцоо зөв, утга учиргүй: үнэ сөрөг болохгүй", "the calculation is right but it makes no sense: a price is not negative"), [(("тооцоо зөв, утга учиртай", "the calculation is right and it makes sense"), "extrapolate"), (("тооцоо буруу", "the calculation is wrong"), "arith", ("Орлуулж шалгаарай.", "Substitute and check.")), (("тооцоо буруу, утга учиртай", "the calculation is wrong but it makes sense"), "arith")],
             (f"${m} \\cdot {x} + {b} = {y}$. Шулуун $x = {rat(z)}$ үед тэгд хүрнэ, түүнээс цааш хэрэглэж болохгүй.", f"${m} \\cdot {x} + {b} = {y}$. The line reaches zero at $x = {rat(z)}$ and cannot be used beyond that."), ("Гарсан тоо үнэ байж чадах уу?", "Can this number be a price?"), [f"Eq({m}*{x}+{b}, {y})", f"{y} < 0"])


@G.kind("find-the-mistake", 2, [((7, 20),), ((8, 30),), ((6, 10),)])
def _(o):
    ps = sorted([p for p in D1 if p[0] != o[0]] + [o])
    return P("Сараа «Нэг цэг доор байгаа тул хичээллэсэн цаг ба оноо хамааралгүй» гэв. Засаарай.", "Saraa says “one point is low, so hours studied and score are not associated”. Correct this.", ("эерэг хамаарал, нэг онцгой утгатай", "a positive association with one outlier"), [(("сөрөг хамаарал, нэг онцгой утгатай", "a negative association with one outlier"), "direction"), (("хамааралгүй, нэг цэг хангалттай", "no association, one point is enough"), "no-pattern"), (("эерэг хамаарал, онцгой утгагүй", "a positive association with no outlier"), "misread")],
             (f"${pt(*o)}$ цэгээс бусад нь тодорхой өгсөж байна.", f"All the points except ${pt(*o)}$ clearly climb."), ("Бусад цэг ямар чиглэлтэй вэ?", "Which way do the other points go?"), [cov([p for p in ps if p != o], ">"), *far(o, ps)], fig=s1(ps))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Бодит өгөгдөл", "Real data"),
         ("График, тооцоо, тайлбар гурвыг хослуулна.", "Combine a graph, a calculation and an explanation."),
         ("Нэг өгөгдлийг эхнээс нь дуустал судлах.", "Study one set of data from start to finish."),
         ("Тоо бүрийн цаана ямар бодит утга байгааг хэлээрэй.", "Say what each number means in real life."))


@H.kind("modelling", 2, [((1, 7), (6, 27), 9, 1), ((2, 13), (7, 38), 5, 2), ((1, 9), (8, 37), 6, 3)])
def _(p, q, x, _k):
    m = Q(q[1] - p[1], q[0] - p[0])
    b = p[1] - m * p[0]
    y = m * x + b
    return P(f"Автобус ${p[0]}$ км замыг ${p[1]}$ минутад, ${q[0]}$ км замыг ${q[1]}$ минутад туулдаг. Шугаман загвар зохиож, ${x}$ км замд зарцуулах хугацааг таамаглаарай.", f"A bus covers ${p[0]}$ km in ${p[1]}$ minutes and ${q[0]}$ km in ${q[1]}$ minutes. Make a linear model and predict the time for ${x}$ km.", (f"${y}$ минут", f"${y}$ minutes"), [((f"${m*x}$ минут", f"${m*x}$ minutes"), "arith", ("Огтлолыг орхижээ.", "The intercept was left out.")), ((f"${p[1]*x}$ минут", f"${p[1]*x}$ minutes"), "arith", ("Хугацаа зайтай пропорциональ биш.", "The time is not proportional to the distance.")), ((f"${y+m}$ минут", f"${y+m}$ minutes"), "arith")],
             (f"$m = \\frac{{{q[1]} - {p[1]}}}{{{q[0]} - {p[0]}}} = {m}$, $b = {b}$. $y = {m} \\cdot {x} + {b} = {y}$.",) * 2, ("Хоёр цэгээр налалтыг ол.", "Find the slope from the two points."), [f"Eq({m}*{p[0]}+{b}, {p[1]})", f"Eq({m}*{q[0]}+{b}, {q[1]})", f"Eq({m}*{x}+{b}, {y})"])


@H.kind("figure", 3, [(8, 30, 5), (8, 30, 7), (8, 30, 3)])
def _(m, b, x):
    ps = [(h, m * h + b + [4, -4, 3, -3, 4, -4, 3, -3][h - 1]) for h in range(1, 9)]
    a = dict(ps)[x]
    y = m * x + b
    d = a - y
    return P(f"Графикт хандлагын шулуун $y = {lin(m, b)}$ ба сурагчдын оноо байна. ${x}$ цаг хичээллэсэн сурагчийн жинхэнэ оноо ${a}$. Шулууны таамаглалаас хэдээр өөр вэ?", f"The graph shows the line of fit $y = {lin(m, b)}$ and the students' scores. The student who studied ${x}$ hours really scored ${a}$. How far is that from the prediction?", f"${abs(d)}$", [(f"${y}$", "misread", ("Энэ нь таамаглал.", "That is the prediction.")), (f"${a - m*x}$", "arith", ("Огтлолыг орхижээ.", "The intercept was left out.")), (f"${abs(d)+m}$", "arith")],
             (f"${m} \\cdot {x} + {b} = {y}$. ${a} - {y} = {d}$.",) * 2, ("Таамаглалыг тэгшитгэлээр бодоорой.", "Work out the prediction from the equation."), [f"Eq({m}*{x}+{b}, {y})", f"Eq({a}-{y}, {d})"], fig=s1(ps, lines=[(m, b)]))


@H.kind("modelling", 3, [(-2, 60, -25, 10), (-3, 70, -20, 15), (-2, 45, -30, 5)])
def _(m, b, x1, x2):
    y1, y2 = m*x1 + b, m*x2 + b
    return P(f"Өдрийн температур $x$ (°C) ба цайны газарт зарсан цай $y$ (аяга): $y = {lin(m, b)}$. ${x1}$ °C ба ${x2}$ °C өдрийн борлуулалтын зөрүүг таамаглаарай.", f"The temperature $x$ (°C) and the cups of tea sold $y$ follow $y = {lin(m, b)}$. Predict the difference in sales between a day at ${x1}$ °C and a day at ${x2}$ °C.", (f"${y1-y2}$ аяга", f"${y1-y2}$ cups"), [((f"${abs(m)*abs(x1+x2)}$ аяга", f"${abs(m)*abs(x1+x2)}$ cups"), "sign", ("Сөрөг температурыг хасахад зөрүү томорно.", "Subtracting a negative temperature makes the gap larger.")), ((f"${y1+y2}$ аяга", f"${y1+y2}$ cups"), "sign"), ((f"${x2-x1}$ аяга", f"${x2-x1}$ cups"), "arith", ("Энэ нь температурын зөрүү.", "That is the difference in temperature."))],
             (f"${y1}$ ба ${y2}$ аяга. ${y1} - {y2} = {y1-y2}$.", f"${y1}$ and ${y2}$ cups. ${y1} - {y2} = {y1-y2}$."), ("Өдөр бүрийн таамаглалыг ол.", "Find the prediction for each day."), [f"Eq({m}*({x1})+{b}, {y1})", f"Eq({m}*({x2})+{b}, {y2})", f"{y2} > 0"])


@H.kind("modelling", 3, [(40, 60, 36, 24), (45, 105, 42, 14), (50, 50, 48, 32)])
def _(a, n_, c, e):
    # city: a yes of a+n_ ; countryside c yes, e no
    p, q = Q(100*a, a + n_), Q(100*c, c + e)
    T = tuple(table(["", h[0], h[1]], [[h[2], f"${a}$", f"${n_}$"], [h[3], f"${c}$", f"${e}$"]]) for h in (("Морь унаж чадна", "Чадахгүй", "Хот", "Хөдөө"), ("Can ride a horse", "Cannot", "City", "Countryside")))
    return P(f"Хот, хөдөөгийн хүүхдүүдээс асуув. Аль бүлэгт морь унаж чаддаг хүүхэд харьцангуй олон вэ?{T[0]}", f"Children in the city and in the countryside were asked. In which group is riding a horse relatively more common?{T[1]}", (f"хөдөө, ${rat(q)}\\% > {rat(p)}\\%$", f"the countryside, ${rat(q)}\\% > {rat(p)}\\%$"), [((f"хот, ${a} > {c}$" if a > c else f"хөдөө, ${c} > {a}$", f"the city, ${a} > {c}$" if a > c else f"the countryside, ${c} > {a}$"), "wrong-total", ("Бүлгүүдийн хэмжээ өөр тул хувиар жишнэ.", "The groups differ in size, so compare percentages.")), (("адилхан", "they are the same"), "arith"), ((f"хот, ${rat(p)}\\% > {rat(q)}\\%$", f"the city, ${rat(p)}\\% > {rat(q)}\\%$"), "direction")],
             (f"Хот: ${F(a, a+n_)} = {rat(p)}\\%$. Хөдөө: ${F(c, c+e)} = {rat(q)}\\%$.", f"City: ${F(a, a+n_)} = {rat(p)}\\%$. Countryside: ${F(c, c+e)} = {rat(q)}\\%$."), ("Бүлэг бүрийн нийт тоог ол.", "Find the size of each group."), [f"Eq(Rational({100*a},{a+n_}), Rational({p.p},{p.q}))", f"Eq(Rational({100*c},{c+e}), Rational({q.p},{q.q}))", f"{a}*{c+e} < {c}*{a+n_}"])


@H.kind("open", 2, [("өдөрт алхсан алхмын тоо", "the number of steps walked in a day", "нойрны цаг", "hours of sleep"), ("цүнхний жин", "the mass of a school bag", "хичээлийн тоо", "the number of lessons that day"), ("дэлгэцийн цаг", "screen time", "ном уншсан цаг", "time spent reading")])
def _(a, ae, b, be):
    return P(f"Ангийнхан {a} ба {b} хамааралтай эсэхийг судлах гэж байна. Судалгааны алхмуудыг дарааллаар нь бичээрэй.", f"A class wants to find out whether {ae} and {be} are associated. Write the steps of the study in order.", ("хоёр утгыг хүн бүрээс авч, график зурж, чиглэлийг харна", "collect both values from each person, draw a scatter plot, look for a direction"), [(("хүн бүрээс нэг утга авч, дундаж олно", "collect one value from each person and find the mean"), "wrong-reason", ("Хамаарал харахад хүн бүрийн хоёр утга хэрэгтэй.", "To see an association you need two values from each person.")), (("хоёр хүнээс асууж, шууд дүгнэнэ", "ask two people and decide"), "wrong-reason", ("Хоёр цэгээр чиглэлийг дүгнэж болохгүй.", "Two points are not enough to see a direction.")), (("шулуун зурж, дараа нь өгөгдөл цуглуулна", "draw a line and then collect the data"), "wrong-reason", ("Эхлээд өгөгдөл, дараа нь шулуун.", "First the data, then the line."))],
             (f"Цэг бүр нэг хүн: хэвтээ тэнхлэгт {a}, босоо тэнхлэгт {b}.", f"Each point is one person: {ae} on the horizontal axis, {be} on the vertical one."), ("Графикийн нэг цэгт хэдэн тоо хэрэгтэй вэ?", "How many numbers does one point need?"), None)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү бодлого. Хэд хэдэн алхам шаардана.", "Stretch problems that take several steps."),
         ("Өгөгдлийн талаар мэддэгээ шинэ нөхцөлд ашиглах.", "Use what you know about data in a new setting."),
         ("Мэдэхгүй тоогоо үсгээр тэмдэглээд, нөхцөлийг тэгшитгэл болгоно.", "Name the unknown and turn the condition into an equation."))


@X.kind("multi-step", 4, [((2, 20), (4, 32), (6, 38)), ((1, 10), (3, 22), (5, 28)), ((2, 50), (4, 38), (6, 32))])
def _(p, q, r):
    # line through the mean point with slope of the ends
    mx, my = Q(p[0]+q[0]+r[0], 3), Q(p[1]+q[1]+r[1], 3)
    m = Q(r[1]-p[1], r[0]-p[0])
    b = my - m*mx
    b1 = p[1] - m*p[0]
    j = ",\\ ".join(pt(*t) for t in (p, q, r))
    return P(f"${j}$ гурван цэг өгөв. Хандлагын шулуун эхний ба сүүлийн цэгийг холбосон хэрчимтэй параллель бөгөөд координат нь $x$-ийн дундаж, $y$-ийн дундаж болох цэгийг дайрна. Тэгшитгэлийг бичээрэй.", f"Three points are given: ${j}$. The line of fit is parallel to the segment from the first point to the last and passes through the point whose coordinates are the mean of $x$ and the mean of $y$. Write its equation.", f"$y = {lin(m, b)}$", [(f"$y = {lin(m, b1)}$", "arith", ("Энэ шулуун дунджийн цэгийг дайрахгүй.", "This line misses the point of the means.")), (f"$y = {lin(-m, b)}$", "direction"), (f"$y = {lin(m, my)}$", "arith", ("Огтлол нь дунджийн $y$ биш.", "The intercept is not the mean of $y$.")), (f"$y = {lin(b, m)}$", "slope-intercept")],
             (f"Дунджийн цэг ${pt(mx, my)}$, налалт ${rat(m)}$. $b = {rat(my)} - ({rat(m)}) \\cdot {rat(mx)} = {rat(b)}$.", f"The point of the means is ${pt(mx, my)}$ and the slope is ${rat(m)}$. $b = {rat(my)} - ({rat(m)}) \\cdot {rat(mx)} = {rat(b)}$."), ("$x$-ийн дундаж ба $y$-ийн дунджийг ол.", "Find the mean of $x$ and the mean of $y$."), [f"Eq(Rational({p[1]+q[1]+r[1]},3), {my})", f"Eq({m}*{mx}+{b}, {my})", f"Eq({m}*{r[0]-p[0]}, {r[1]-p[1]})"])


@X.kind("reverse", 5, [(40, 60, 24), (50, 30, 20), (60, 90, 36)])
def _(b, g, a):
    c = Q(a * g, b)
    return P(f"${b}$ хүүгийн ${a}$ нь усанд сэлж чаддаг. ${g}$ охинд хүйс ба сэлэх чадвар огт хамааралгүй бол хэдэн охин сэлж чаддаг байх вэ?", f"Of ${b}$ boys ${a}$ can swim. If being a boy or a girl had nothing to do with swimming, how many of ${g}$ girls could swim?", f"${c}$", [(f"${a}$", "wrong-total", ("Хамааралгүй гэдэг нь тоо биш, хувь тэнцүү гэсэн үг.", "No association means equal percentages, not equal numbers.")), (f"${a+g-b}$", "wrong-total", ("Тоогоор биш, хувиар тэнцүү байх ёстой.", "The percentages must match, not the gap in numbers.")), (f"${g-a}$", "arith"), (f"${rat(Q(g, 2))}$", "wrong-reason"), (f"${g-c}$", "misread", ("Энэ нь сэлж чадахгүй охид.", "Those are the girls who cannot swim."))],
             (f"${F(a, b)} = {rat(Q(100*a, b))}\\%$. ${g} \\cdot {rat(Q(a, b))} = {c}$.",) * 2, ("Хамааралгүй бол хоёр бүлгийн хувь ямар байх вэ?", "With no association, how do the percentages compare?"), [f"Eq(Rational({a},{b}), Rational({c},{g}))"])


@X.kind("reverse", 5, [(5, 60, 7, 68), (4, 70, 6, 74), (9, 80, 10, 82)])
def _(n, m1, k, m2):
    # n values with mean m1; one outlier removed/added -> k... use: n values mean m1, adding (k-n) equal value v
    v = Q(k*m2 - n*m1, k - n)
    return P(f"${n}$ сурагчийн дундаж оноо ${m1}$. Ижил оноотой ${k-n}$ сурагч нэмэгдэхэд дундаж ${m2}$ болов. Шинэ сурагч бүр хэдэн оноо авсан бэ?" if k - n > 1 else f"${n}$ сурагчийн дундаж оноо ${m1}$. Нэг сурагч нэмэгдэхэд дундаж ${m2}$ болов. Шинэ сурагч хэдэн оноо авсан бэ?", f"${n}$ students have a mean score of ${m1}$. After ${k-n}$ students with equal scores join, the mean is ${m2}$. What did each new student score?" if k - n > 1 else f"${n}$ students have a mean score of ${m1}$. After one more student joins, the mean is ${m2}$. What did the new student score?", f"${rat(v)}$", [(f"${m2}$", "whole", ("Энэ нь шинэ дундаж.", "That is the new mean.")), (f"${2*m2-m1}$", "arith", ("Бүлгүүд өөр хэмжээтэй.", "The groups differ in size.")), (f"${rat(v+5)}$", "arith"), (f"${k*m2-n*m1+1}$", "arith")],
             (f"${k} \\cdot {m2} = {k*m2}$, ${n} \\cdot {m1} = {n*m1}$. $({k*m2} - {n*m1}) \\div {k-n} = {rat(v)}$." if k - n > 1 else f"${k} \\cdot {m2} = {k*m2}$, ${n} \\cdot {m1} = {n*m1}$. ${k*m2} - {n*m1} = {rat(v)}$.",) * 2, ("Нийт оноог өмнө ба дараа нь ол.", "Find the total score before and after."), [f"Eq({n}*{m1} + {k-n}*{v}, {k}*{m2})", f"{v} <= 100"])


PARTS = [A, B, C, D, E, G_, G, H, X]
