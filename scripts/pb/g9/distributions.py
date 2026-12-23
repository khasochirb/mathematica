# -*- coding: utf-8 -*-
"""Grade 9 · Data Distributions.

Skill: read and build dot plots, histograms and box plots, name the shape,
find quartiles, IQR and outlier fences, and compare two distributions.
What goes wrong: quartiles taken from an unsorted list, a bar or a long box
plot section read as "more", the skew named after the peak, fences built from
the median, two groups compared by the median alone.
Can do it: goes from raw data to a five-number summary, flags outliers by the
rule, and says with numbers which group is higher and which is steadier.

Quartiles: the median of each half; with an odd count the middle value is in
neither half (the lesson's rule). five() refuses a list whose quartiles depend
on the method unless the statement names the method (loose=True).
"""
from bank_kit import WHY, P, Part, W, big, boxplots, plane, rat, table
from sympy import Rational as Q

UNIT, PREFIX = "data-distributions", "g9-dd"
TITLE = ("Өгөгдлийн тархалт", "Data Distributions")
BLURB = ("Цэгэн диаграмм, гистограмм, тархалтын хэлбэр, квартил, КХД, хайрцган диаграмм, онцгой утгын хил, хоёр тархалтыг харьцуулах.",
         "Dot plots, histograms, the shape of data, quartiles, the IQR, box plots, outlier fences and comparing two distributions.")
MASTERY = {
    "skill": ("Өгөгдлийг диаграмм ба таван тоон хураангуйгаар дүрсэлж, хэлбэр, төв, тархалт, онцгой утгаар нь тайлбарлаж, харьцуулна.",
              "Show data with a diagram and a five-number summary, then describe and compare it by shape, centre, spread and outliers."),
    "mistakes": [
        ("Өгөгдлийг эрэмбэлэхээс өмнө квартилыг олох.", "Finding quartiles before the data is in order."),
        ("Хайрцган диаграммын урт хэсэгт олон утга байна гэж үзэх.", "Thinking a long section of a box plot holds more values."),
        ("Хазайлтыг сүүлээр нь биш, оргилоор нь нэрлэх.", "Naming the skew after the peak instead of the tail."),
        ("Онцгой утгын хилийг квартилаас биш, медианаас тоолох.", "Measuring the outlier fences from the median instead of the quartiles."),
        ("Хоёр бүлгийг зөвхөн медианаар харьцуулж, тархалтыг орхих.", "Comparing two groups by the median alone and ignoring the spread."),
    ],
    "canDo": ("Түүхий өгөгдлөөс таван тоон хураангуй гаргаж, онцгой утгыг дүрмээр илрүүлж, аль бүлэг өндөр, аль нь тогтвортойг тоогоор үндэслэнэ.",
              "Go from raw data to a five-number summary, find outliers by the rule, and show with numbers which group is higher and which is steadier."),
}
WHY.update({
    "edge-value": ("Захын утгыг зөв тоолсон эсэхээ шалгаарай.", "Check whether the value at the edge should be counted."),
    "columns-not-dots": ("Цэгийг биш, баганыг тоолжээ.", "The columns were counted, not the dots."),
    "bars-not-values": ("Баганын тоог биш, баганад байгаа утгын тоог тооцно.", "Count the values inside the bars, not the bars."),
    "the-rest": ("Энэ нь үлдсэн хэсэг.", "That is the other part."),
    "not-percent": ("Энэ нь утгын тоо. Нийт тоонд харьцуулаарай.", "That is a number of values. Compare it with the total."),
    "unsorted": ("Эхлээд тоонуудыг өсөх дарааллаар бичих хэрэгтэй.", "The numbers have to be put in order first."),
    "one-middle": ("Голын хоёр утгыг хоёуланг нь авч дундажлана.", "Both middle values are needed: take their average."),
    "whole-range": ("Энэ нь хамгийн их ба хамгийн бага утгын зөрүү.", "That is the difference between the greatest and least values."),
    "q-not-iqr": ("Энэ нь нэг квартил. Хоёр квартилын зөрүүг олно.", "That is one quartile. Find the difference of the two."),
    "half-box": ("Хайрцгийн зөвхөн нэг хагасыг авчээ.", "Only one half of the box was used."),
    "median-taken": ("Медиан ба квартилыг андуурчээ.", "The median and a quartile were mixed up."),
    "peak-names": ("Хазайлтыг оргилоор биш, урт сүүлээр нь нэрлэнэ.", "The long tail names the skew, not the peak."),
    "wrong-shape": ("Диаграммын хоёр талыг харьцуулаарай.", "Compare the two sides of the diagram."),
    "long-is-many": ("Хэсэг урт байх нь утгууд нь сийрэг гэсэн үг. Хэсэг бүрд утгын дөрөвний нэг оршино.", "A long section means the values are spread out. Each section holds a quarter of them."),
    "no-1.5": ("КХД-ыг $1.5$-аар үржүүлээгүй байна.", "The IQR was not multiplied by $1.5$."),
    "from-median": ("Хилийг медианаас биш, квартилаас тоолно.", "The fences are measured from the quartiles, not the median."),
    "from-wrong-q": ("Хилийг буруу квартилаас тоолжээ.", "The fence was measured from the wrong quartile."),
    "fence-not-value": ("Хил нь өгөгдлийн утга биш. Сүүл хилийн доторх сүүлчийн утга дээр дуусна.", "The fence is not a data value. The whisker ends at the last value inside it."),
    "outlier-kept": ("Сүүл онцгой утга хүртэл сунахгүй.", "The whisker does not reach out to an outlier."),
    "wrong-group": ("Хоёр бүлгийг сольж уншжээ.", "The two groups were read the wrong way round."),
    "one-step-short": ("Бодолт дуусаагүй байна. Асуултыг дахин уншаарай.", "The solution stops too early. Read the question again."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-idea": ("Энэ дүгнэлт өгөгдөлтэй нийцэхгүй.", "This does not agree with the data."),
})
HM = ("Доод, дээд квартилыг доод, дээд хагасын медиан гэж авна.", "Take the lower and upper quartiles as the medians of the lower and upper halves.")
EDGE = ("Интервалд зүүн захын утга орж, баруун захын утга орохгүй.", "An interval includes its left end but not its right end.")


# --- helpers ---------------------------------------------------------------
def n_(v):
    """12/5 -> 2.4 (use inside $…$)."""
    v = Q(v)
    q = v.q
    for f in (2, 5):
        while q % f == 0:
            q //= f
    return big(v) if v.q == 1 else f"{float(v):g}" if q == 1 else rat(v)


def m(v):
    return f"${n_(v)}$"


def pc(v):
    return f"${n_(v)}\\%$"


def ws(*pairs, f=m):
    return [(f(p[0]), *p[1:]) for p in pairs]


def eq(a, v):
    return f"Eq({a}, {v})"


def lst(xs):
    return ", ".join(m(x) for x in xs)


def seq(xs):
    return "$" + ",\\ ".join(n_(x) for x in xs) + "$"


def iv(a, b):
    return f"[{a},\\ {b})"


def med(s):
    k = len(s)
    return Q(s[k // 2]) if k % 2 else Q(s[k // 2 - 1] + s[k // 2], 2)


def mx(s):
    """The median of an ordered list, as something for sympy to work out."""
    k = len(s)
    return f"Rational({s[k // 2]})" if k % 2 else f"(({s[k // 2 - 1]})+({s[k // 2]}))/2"


def halves(xs):
    s = sorted(xs)
    return s[:len(s) // 2], s[(len(s) + 1) // 2:]


def five(xs, loose=False):
    s = sorted(xs)
    lo, hi = halves(s)
    q1, q3 = med(lo), med(hi)
    if not loose:
        k = len(s)
        inc = (med(s[:(k + 1) // 2]), med(s[k // 2:]))

        def at(p):
            i = int(p)
            return s[i - 1] + (p - i) * (s[min(i, k - 1)] - s[i - 1])
        a, b = Q(k + 1, 4), 1 + Q(k - 1, 4)
        assert inc == (q1, q3) == (at(a), at(3 * a)) == (at(b), at(1 + 3 * (b - 1))), ("quartiles depend on the method", s)
    return s[0], q1, med(s), q3, s[-1]


def q1x(xs):
    return mx(halves(xs)[0])


def q3x(xs):
    return mx(halves(xs)[1])


def pull(count):
    return [v for v, c in sorted(count.items()) for _ in range(c)]


def dots(count, x, xl, yl=("Сурагчийн тоо", "Pupils"), xStep=1):
    pts = [(v, i) for v, c in count.items() for i in range(1, c + 1)]
    return tuple(plane(x=x, y=(0, max(count.values()) + 1), points=pts, data=True, xStep=xStep, yStep=1, xLabel=xl[k], yLabel=yl[k]) for k in (0, 1))


def hist(a, w, cs, xl, yl=("Сурагчийн тоо", "Pupils"), yStep=1):
    """Touching bars: the first starts at a, each is w wide."""
    top = (max(cs) // yStep + 1) * yStep
    assert all(c % yStep == 0 for c in cs), "a bar must end on a grid line"
    bars = [[(a + i * w, 0), (a + i * w, c), (a + (i + 1) * w, c), (a + (i + 1) * w, 0)] for i, c in enumerate(cs)]
    return tuple(plane(x=(a, a + w * len(cs)), y=(0, top), regions=[b for b in bars if b[1][1]], paths=[b for b in bars if b[1][1]], data=True, xStep=w, yStep=yStep, xLabel=xl[k], yLabel=yl[k]) for k in (0, 1))


def fenced(lo, q1, md, q3, hi, outs, x, xStep, xl):
    """A box plot whose whiskers stop inside the fences, outliers as dots."""
    box = [(q1, 1.4), (q3, 1.4), (q3, 2.6), (q1, 2.6)]
    return tuple(plane(x=x, y=(0.5, 3.5), regions=[box], paths=[box + box[:1], [(md, 1.4), (md, 2.6)], [(lo, 2), (q1, 2)], [(q3, 2), (hi, 2)], [(lo, 1.7), (lo, 2.3)], [(hi, 1.7), (hi, 2.3)]],
                       points=[(o, 2) for o in outs], data=True, xStep=xStep, yStep=100, xLabel=xl[k]) for k in (0, 1))


def Qs(a, b):
    return f"$Q_1 = {n_(a)},\\ Q_3 = {n_(b)}$"


def sfx(q):
    """$Q_1$-ийг but $Q_3$-ыг: the ending follows the number that is read."""
    return "ий" if q == "Q_1" else "ы"


def ri(r, i):
    return (f"далайц {m(r)}, КХД {m(i)}", f"range {m(r)}, IQR {m(i)}")


def cx(cs):
    return "(" + "+".join(map(str, cs)) + ")"


# --- A ---------------------------------------------------------------------
A = Part("A", 1, ("Цэгэн диаграмм ба гистограмм", "Dot plots and histograms"),
         ("Гистограммын баганын өндөр нь тухайн интервалд орсон утгын тоо. Интервалд зүүн захын утга орж, баруун захын утга орохгүй.", "The height of a histogram bar is the number of values in its interval. An interval includes its left end but not its right end."),
         ("Цэгэн диаграмм, гистограммыг унших, байгуулах.", "Read and build dot plots and histograms."),
         ("Утга бүрийг нэг л удаа тоолно. Бүх баганын өндрийн нийлбэр нь утгын тоотой тэнцүү.", "Count each value once. The bar heights add up to the number of values."))


@A.kind("figure", 1, [({1: 2, 2: 4, 3: 5, 4: 3, 5: 2, 6: 1}, 3), ({1: 1, 2: 3, 3: 2, 4: 6, 5: 4, 6: 2}, 3), ({2: 3, 3: 5, 4: 4, 5: 4, 7: 2, 8: 1}, 4)])
def _(c, v):
    hi = [k for k in c if k > v]
    a = sum(c[k] for k in hi)
    return P(f"Цэгэн диаграммд сурагчдын долоо хоногт спортоор хичээллэсэн цагийг үзүүлэв. ${v}$ цагаас илүү хичээллэсэн хэдэн сурагч байна вэ?",
             f"The dot plot shows how many hours a week some pupils do sport. How many pupils do sport for more than ${v}$ hours?",
             m(a), ws((a + c[v], "edge-value"), (len(hi), "columns-not-dots"), (sum(c.values()) - a, "the-rest"), (c[v], "one-step-short", (f"Энэ нь яг ${v}$ цаг хичээллэсэн сурагчид.", f"Those are the pupils with exactly ${v}$ hours.")), (a + 1, "arith")),
             (f"{W(v, 'gen')} баруун талын цэгүүдийг тоолно: ${' + '.join(str(c[k]) for k in hi)} = {a}$.", f"Count the dots to the right of ${v}$: ${' + '.join(str(c[k]) for k in hi)} = {a}$."),
             (f"Яг ${v}$ цаг хичээллэсэн сурагчид орох уу?", f"Do pupils with exactly ${v}$ hours count?"),
             [eq("+".join(str(c[k]) for k in hi), a), eq(f"{sum(c.values())}-" + "-".join(str(c[k]) for k in c if k <= v), a)],
             fig=dots(c, (min(c) - 1, max(c) + 1), ("Цаг", "Hours")))


@A.kind("figure", 2, [((4, 7, 6, 3), 2, 5), ((3, 5, 8, 6, 3), 2, 5), ((2, 6, 9, 5, 2, 1), 3, 10)])
def _(cs, k, w):
    t, a, n = k * w, sum(cs[:k]), sum(cs)
    return P(f"Гистограммд зорчигчдын автобус хүлээсэн хугацааг үзүүлэв. Зорчигчдын хэдэн хувь нь ${t}$ минутаас бага хүлээсэн бэ? {EDGE[0]}",
             f"The histogram shows how long some passengers waited for a bus. What percent of them waited less than ${t}$ minutes? {EDGE[1]}",
             pc(Q(100 * a, n)), ws((Q(100 * k, len(cs)), "bars-not-values"), (100 - Q(100 * a, n), "the-rest"), (a, "not-percent"), (Q(100 * cs[k - 1], n), "one-step-short", ("Зөвхөн нэг интервалыг авчээ.", "Only one interval was used.")), (Q(100 * a, n) + 5, "arith"), f=pc),
             (f"Нийт ${' + '.join(map(str, cs))} = {n}$ зорчигч. ${t}$ минутаас бага: ${' + '.join(map(str, cs[:k]))} = {a}$. $\\frac{{{a}}}{{{n}}} = {n_(Q(100 * a, n))}\\%$.", f"There are ${' + '.join(map(str, cs))} = {n}$ passengers. Less than ${t}$: ${' + '.join(map(str, cs[:k]))} = {a}$. $\\frac{{{a}}}{{{n}}} = {n_(Q(100 * a, n))}\\%$."),
             ("Эхлээд бүх баганын өндрийг нэмээрэй.", "First add the heights of all the bars."), [eq(f"100*{cx(cs[:k])}/{cx(cs)}", Q(100 * a, n))],
             fig=hist(0, w, cs, ("Минут", "Minutes"), ("Зорчигчийн тоо", "Passengers")))


@A.kind("direct", 2, [((12, 20, 31, 8, 25, 27, 38, 15, 24, 30, 36), 10, 0, 4), ((41, 55, 62, 50, 68, 74, 60, 59, 77, 63, 70, 52), 10, 40, 4), ((5, 11, 3, 10, 14, 17, 9, 15, 12, 6, 13, 18), 5, 0, 4)])
def _(xs, w, a, k):
    cs = [sum(1 for x in xs if a + i * w <= x < a + (i + 1) * w) for i in range(k)]
    wr = [sum(1 for x in xs if a + i * w < x <= a + (i + 1) * w) for i in range(k)]
    edges = [f"{a + i * w}" for i in range(k + 1)]
    names = ", ".join(f"${iv(a + i * w, a + (i + 1) * w)}$" for i in range(k))
    return P(f"Өгөгдлийг {names} интервалуудад бүлэглэнэ. Интервал бүрд хэдэн утга орохыг дарааллаар нь бичээрэй. {lst(xs)}",
             f"Sort the data into the intervals {names}. Write how many values fall in each, in order. {lst(xs)}",
             seq(cs), [(seq(wr), "edge-value", ("Захын утгыг буруу интервалд оруулжээ. Жишээ нь " + f"${edges[2]}$ нь ${iv(edges[2], edges[3])}$ интервалд орно.", "A value at an edge was put in the wrong interval. " + f"For example ${edges[2]}$ belongs to ${iv(edges[2], edges[3])}$.")),
                       (seq([cs[0], cs[1] - 1, cs[2] + 1, cs[3]]), "arith"), (seq([cs[0] + 1, cs[1], cs[2] - 1, cs[3]]), "arith"), (seq([sum(cs[:i + 1]) for i in range(k)]), "one-step-short", ("Өмнөх интервалуудын утгыг нэмж тоолжээ.", "The values of the earlier intervals were added in."))],
             (f"${edges[2]}$ нь ${iv(edges[1], edges[2])}$-д биш, ${iv(edges[2], edges[3])}$-д орно. Тоонууд нь {seq(cs)}, нийлбэр нь ${len(xs)}$.", f"${edges[2]}$ belongs to ${iv(edges[2], edges[3])}$, not to ${iv(edges[1], edges[2])}$. The counts are {seq(cs)} and they add up to ${len(xs)}$."),
             ("Утга бүрийг нэг удаа тоолоод, нийлбэрийг шалгаарай.", "Count each value once, then check the total."),
             [eq("+".join(f"Piecewise((1, ({x}>={a + i * w}) & ({x}<{a + (i + 1) * w})), (0, True))" for x in xs), c) for i, c in enumerate(cs)])


@A.kind("reverse", 2, [(30, (4, None, None, 5), 2), (40, (6, None, 10, None), 3), (50, (None, 12, 14, None), 5)])
def _(n, cs, r):
    known = sum(c for c in cs if c)
    x = Q(n - known, r + 1)
    first = cs.index(None)
    row = [m(c) if c else ("$x$" if i == first else f"${r}x$") for i, c in enumerate(cs)]
    tb = lambda k: table([("Оноо", "Score")[k], *[f"${iv(10 * i, 10 * i + 10)}$" for i in range(4)]], [[("Сурагчийн тоо", "Pupils")[k], *row]])
    return P(f"Шалгалт өгсөн ${n}$ сурагчийн оноог хүснэгтэд бүлэглэв. $x$-ийг олоорой.{tb(0)}", f"The scores of ${n}$ pupils are grouped in the table. Find $x$.{tb(1)}",
             m(x), ws((n - known, "one-step-short", ("Энэ нь үл мэдэгдэх хоёр интервалын нийт сурагч.", "That is the two unknown intervals together.")), (r * x, "wrong-idea", (f"Энэ нь ${r}x$.", f"That is ${r}x$.")), (Q(n - known, r), "arith", (f"$x + {r}x$ нь ${r + 1}x$ болно.", f"$x + {r}x$ is ${r + 1}x$.")), (x + 1, "arith")),
             (f"${' + '.join(q.strip('$') for q in row)} = {n}$, ${r + 1}x = {n - known}$, $x = {x}$.",) * 2,
             ("Бүх интервалын сурагчдын нийлбэр мэдэгдэж байна.", "You know the total of all the intervals."), [eq("+".join(str(c) if c else (f"{x}" if i == first else f"{r}*{x}") for i, c in enumerate(cs)), n)])


@A.kind("figure", 2, [((2, 5, 6, 8, 4, 1), 5), ((1, 3, 7, 4, 5, 2), 10), ((3, 3, 2, 7, 9, 4), 2)])
def _(cs, w):
    v = [cs[i] + cs[i + 1] for i in (0, 2, 4)]
    return P(f"Гистограммын интервалын өргөн ${w}$. Энэ өгөгдлөөр интервалын өргөнийг {W(2 * w, 'ins')} авч гистограммыг дахин зурвал баганууд ямар өндөртэй болох вэ? Зүүнээс нь эхлэн бичээрэй.",
             f"The intervals of this histogram are ${w}$ wide. The same data is drawn again with intervals ${2 * w}$ wide. How high are the new bars, from left to right?",
             seq(v), [(seq([Q(x, 2) for x in v]), "wrong-idea", ("Өндрүүдийг дундажлахгүй, нэмнэ.", "The heights are added, not averaged.")), (seq([max(cs[i], cs[i + 1]) for i in (0, 2, 4)]), "wrong-idea", ("Хос бүрийн зөвхөн өндөр баганыг авчээ.", "Only the taller bar of each pair was used.")), (seq([2 * c for c in cs[:3]]), "wrong-idea", ("Багана бүрийг хоёр дахин өсгөхгүй. Зэргэлдээ хоёрыг нэгтгэнэ.", "Bars are not doubled. Neighbours are joined.")), (seq([v[0], v[1] + 1, v[2] - 1]), "arith")],
             (f"Зэргэлдээ хоёр интервал нэг болно: ${cs[0]} + {cs[1]} = {v[0]}$, ${cs[2]} + {cs[3]} = {v[1]}$, ${cs[4]} + {cs[5]} = {v[2]}$.", f"Two neighbouring intervals become one: ${cs[0]} + {cs[1]} = {v[0]}$, ${cs[2]} + {cs[3]} = {v[1]}$, ${cs[4]} + {cs[5]} = {v[2]}$."),
             ("Шинэ интервал бүрд хуучин хэдэн интервал багтах вэ?", "How many old intervals fit into a new one?"), [eq(f"{cs[2 * i]}+{cs[2 * i + 1]}", v[i]) for i in range(3)] + [eq(cx(v), cx(cs))],
             fig=hist(0, w, cs, ("Утга", "Value"), ("Давтамж", "Frequency")))


@A.kind("multi-step", 3, [((3, 5, 8, 4, 1), 10, 0), ((7, 6, 5, 2, 1), 5, 0), ((1, 2, 4, 6, 10), 10, 50)])
def _(cs, w, a):
    n = sum(cs)
    p = (n + 1) // 2
    assert n % 2
    i = next(j for j in range(len(cs)) if sum(cs[:j + 1]) >= p)
    I = lambda j: f"${iv(a + j * w, a + (j + 1) * w)}$"
    top, mid = cs.index(max(cs)), len(cs) // 2
    assert i, "the solution counts the values before the median's interval"
    pre = " + ".join(map(str, cs[:i])) + (f" = {sum(cs[:i])}" if i > 1 else "")
    ways = [(I(top), "wrong-idea", ("Энэ бол хамгийн өндөр багана. Медиан тэнд заавал байхгүй.", "That is the tallest bar. The median need not be there.")), (I(mid), "bars-not-values"), (I(i + 1 if i + 1 < len(cs) else i - 1), "arith"), (I(i - 1 if i else 4), "arith"), (I(0), "wrong-idea"), (I(4), "wrong-idea")]
    return P(f"Гистограммд ${n}$ сурагчийн оноог үзүүлэв. Медиан аль интервалд байна вэ?", f"The histogram shows the scores of ${n}$ pupils. Which interval contains the median?",
             I(i), ways,
             (f"${n}$ утгын голынх нь ${p}$-р байранд байна. {I(i)} интервалаас өмнө ${pre}$ утга, түүнийг оруулбал ${sum(cs[:i + 1])}$ утга байна. Тиймээс ${p}$-р утга {I(i)} интервалд орно.", f"The middle of ${n}$ values is number ${p}$. There are ${pre}$ values before {I(i)} and ${sum(cs[:i + 1])}$ with it included. So value number ${p}$ is in {I(i)}."),
             ("Голын утга хэддүгээр байранд байх вэ? Баганын өндрийг зүүнээс нэмээрэй.", "Which place is the middle value in? Add the bar heights from the left."),
             [eq(f"({cx(cs)}+1)/2", p), f"{sum(cs[:i])} < {p}", f"{cx(cs[:i + 1])} >= {p}"], fig=hist(a, w, cs, ("Оноо", "Score")))


@A.kind("recall", 3, [(3, 58, 10, 0), (4, 60, 10, 0), (32, 75, 5, 30)])
def _(lo, hi, w, a):
    k = (hi - a) // w + 1
    return P(f"Өгөгдлийн хамгийн бага утга ${lo}$, хамгийн их утга ${hi}$. Эхний интервал {W(a, 'abl')} эхэлнэ, интервал бүрийн өргөн ${w}$. {EDGE[0]} Бүх утгыг багтаахад хэдэн интервал хэрэгтэй вэ?",
             f"The least value of the data is ${lo}$ and the greatest is ${hi}$. The first interval starts at ${a}$ and each interval is ${w}$ wide. {EDGE[1]} How many intervals are needed to hold all the values?",
             m(k), ws((k - 1, "edge-value", ("Хамгийн их утга сүүлчийн интервалд орох эсэхийг шалгаарай.", "Check that the greatest value is inside the last interval.")), (k + 1, "arith"), (hi // w + 1, "wrong-idea", ("Эхний интервал хаанаас эхэлж байгааг хараарай.", "See where the first interval starts.")), (w, "wrong-idea", ("Энэ нь интервалын өргөн.", "That is the width of an interval.")), (k + 2, "arith")),
             (f"Сүүлчийн интервал нь ${iv(a + (k - 1) * w, a + k * w)}$, түүнд ${hi}$ орно. $({a + k * w} - {a}) \\div {w} = {k}$.", f"The last interval is ${iv(a + (k - 1) * w, a + k * w)}$, which contains ${hi}$. $({a + k * w} - {a}) \\div {w} = {k}$."),
             ("Хамгийн их утга аль интервалд орох вэ?", "Which interval holds the greatest value?"), [f"{a}+{k}*{w} > {hi}", f"{a}+({k}-1)*{w} <= {hi}"])


# --- B ---------------------------------------------------------------------
B = Part("B", 1, ("Тархалтын хэлбэр", "The shape of data"),
         ("Хазайлтыг урт сүүлийн чиглэлээр нэрлэнэ. Дундаж сүүл рүү татагддаг, медиан бараг хөдөлдөггүй.", "The long tail names the skew. The mean is pulled towards the tail, the median hardly moves."),
         ("Тархалтын хэлбэрийг нэрлэж, дундаж ба медиантай холбох.", "Name the shape of a distribution and link it to the mean and the median."),
         ("Эхлээд оргил, сүүлийг ол, дараа нь дундаж ба медианыг харьцуулна.", "Find the peak and the tail first, then compare the mean and the median."))
SHAPES = {"r": ("баруун тийш хазайсан", "right-skewed"), "l": ("зүүн тийш хазайсан", "left-skewed"), "s": ("тэгш хэмтэй", "symmetric"), "u": ("жигд", "uniform"), "b": ("хоёр оргилтой", "bimodal")}


@B.kind("figure", 1, [((6, 9, 5, 3, 2, 1, 1), "r", ("баруун тийш сунасан урт сүүлтэй", "has a long tail to the right")), ((1, 1, 2, 4, 6, 9, 5), "l", ("зүүн тийш сунасан урт сүүлтэй", "has a long tail to the left")), ((3, 8, 4, 1, 3, 9, 4), "b", ("хоёр тусдаа оргилтой", "has two separate peaks"))])
def _(cs, s, why):
    tag = {"r": "l", "l": "r", "b": "s"}[s]
    ch = {"r": [f"{cs[1]} > {cs[2]}", f"{cx(cs[:2])} > {cx(cs[4:])}"], "l": [f"{cs[5]} > {cs[4]}", f"{cx(cs[5:])} > {cx(cs[:3])}"], "b": [f"{cs[1]} > {cs[3]}", f"{cs[5]} > {cs[3]}"]}[s]
    return P("Гистограммын хэлбэрийг нэг үг эсвэл хэллэгээр нэрлээрэй.", "Name the shape of this histogram in a word or two.",
             SHAPES[s], [(SHAPES[tag], "peak-names" if s != "b" else "wrong-shape"), *[(SHAPES[t], "wrong-shape") for t in "subr" if t not in (s, tag)]],
             (f"Гистограмм {why[0]} тул {SHAPES[s][0]}.", f"The histogram {why[1]}, so it is {SHAPES[s][1]}.") if s != "b" else
             (f"Гистограммд ${iv(10, 20)}$ ба ${iv(50, 60)}$ дээр хоёр тусдаа оргил байна. Ийм хэлбэрийг {SHAPES[s][0]} гэнэ.", f"The histogram {why[1]}, at ${iv(10, 20)}$ and ${iv(50, 60)}$. This shape is called {SHAPES[s][1]}."),
             ("Урт сүүл аль талд байна вэ? Хэдэн оргил байна вэ?", "Where is the long tail? How many peaks are there?"), ch,
             fig=hist(0, 10, cs, ("Утга", "Value"), ("Давтамж", "Frequency")))


@B.kind("compare", 1, [(54, 41), (62, 75), (180, 120)])
def _(a, b):
    r = a > b
    R_, L_ = ("баруун", "right"), ("зүүн", "left")
    return P(f"Нэг оргилтой тархалтын дундаж ${a}$, медиан ${b}$. Урт сүүл нь аль талд байх магадлалтай вэ?", f"A distribution with one peak has mean ${a}$ and median ${b}$. On which side is its long tail likely to be?",
             R_ if r else L_, [(L_ if r else R_, "peak-names", ("Дундаж сүүл рүү татагддаг.", "The mean is pulled towards the tail.")), (("аль ч талд биш", "neither side"), "wrong-idea", ("Сүүлгүй бол дундаж ба медиан ойролцоо байна.", "Without a tail the mean and the median would be close.")), (("хоёр талд адил", "both sides equally"), "wrong-idea", ("Тэгш хэмтэй бол дундаж ба медиан ойролцоо байна.", "In a symmetric distribution the mean and the median are close."))],
             (f"${a} {'>' if r else '<'} {b}$. Дундаж медианаас {'их' if r else 'бага'} тул {'их' if r else 'бага'} утгууд дунджийг {'баруун' if r else 'зүүн'} тийш татжээ.", f"${a} {'>' if r else '<'} {b}$. The mean is {'above' if r else 'below'} the median, so {'large' if r else 'small'} values pull it to the {'right' if r else 'left'}."),
             ("Дундаж аль тийш татагдсан байна вэ?", "Which way was the mean pulled?"), [f"{a} {'>' if r else '<'} {b}"])


@B.kind("direct", 1, [(("Шударга шоог", "A fair die is rolled"), ("шидэж, буусан нүд", "number"), 6, 600), (("Дөрвөн тэнцүү хэсэгтэй хүрдийг", "A spinner with four equal parts is spun"), ("эргүүлж, зогссон хэсэг", "part"), 4, 260), (("Дугаарласан арван картаас нэгийг санамсаргүй сугалж, буцааж хийх үйлдлийг", "A card is drawn at random from ten numbered cards and put back. This is done"), ("давтаж, гарсан карт", "card"), 10, 450)])
def _(s, t, k, n):
    return P(f"{s[0]} ${n}$ удаа {t[0]} бүрийн давтамжийг баганаар дүрслэв. Багана бүрийн өндөр ойролцоогоор хэд байх вэ?",
             f"{s[1]} ${n}$ times. A bar graph shows how often each {t[1]} came up. About how high is each bar?",
             m(Q(n, k)), ws((n, "one-step-short", ("Энэ нь бүх баганын өндрийн нийлбэр.", "That is all the bars together.")), (k, "wrong-idea", ("Энэ нь баганын тоо.", "That is the number of bars.")), (Q(n, k) / 2, "arith"), (Q(n, k) + k, "arith")),
             (f"Үр дүн бүр адил боломжтой тул тархалт жигд: ${n} \\div {k} = {n_(Q(n, k))}$.", f"Every result is equally likely, so the distribution is uniform: ${n} \\div {k} = {n_(Q(n, k))}$."),
             ("Үр дүн бүр адил боломжтой бол баганууд ямар байх вэ?", "What do the bars look like if every result is equally likely?"), [eq(f"{k}*{Q(n, k)}", n)])


@B.kind("reverse", 2, [((3, 8, 10), 5), ((2, 5, 9, 12), 7), ((4, 7, 11), 6)])
def _(cs, k):
    full = [*cs, *reversed(cs[:k - len(cs)])]
    assert len(full) == k and full == full[::-1]
    n = sum(full)
    return P(f"${k}$ баганатай гистограмм яг тэгш хэмтэй. Зүүн талын эхний ${len(cs)}$ баганын өндөр {seq(cs)}. Өгөгдөлд нийт хэдэн утга байна вэ?",
             f"A histogram with ${k}$ bars is exactly symmetric. The first ${len(cs)}$ bars from the left have heights {seq(cs)}. How many values are there in all?",
             m(n), ws((sum(cs), "one-step-short", ("Баруун талын баганууд үлджээ.", "The bars on the right were left out.")), (2 * sum(cs) if k % 2 else sum(cs) + cs[-1], "wrong-idea", ("Голын баганыг зөв тоолсон эсэхээ шалгаарай.", "Check how the middle of the histogram was counted.")), (n + cs[0], "arith"), (n - cs[0], "arith")),
             (f"Бүх баганын өндөр {seq(full)}. Нийлбэр нь ${n}$.", f"All the heights are {seq(full)}. They add up to ${n}$."),
             ("Баруун талын баганууд зүүн талынхаа толин дүрс.", "The bars on the right mirror those on the left."), [eq(f"2*{cx(cs[:k // 2])}" + (f"+{cs[-1]}" if k % 2 else ""), n)])


@B.kind("figure", 2, [({1: 3, 2: 3, 3: 2, 4: 1, 11: 1}, 1), ({2: 2, 3: 3, 4: 1, 6: 1, 7: 1, 15: 1}, 1), ({1: 2, 5: 1, 8: 5, 9: 2}, -1)])
def _(c, sgn):
    s = pull(c)
    n, T = len(s), sum(s)
    a, md = Q(T, n), med(s)
    d = abs(a - md)
    assert (a > md) == (sgn > 0)
    return P("Цэгэн диаграммын дундаж ба медианы зөрүү хэд вэ? (Ихээс нь багыг нь хасна.)", "What is the difference between the mean and the median of the dot plot (larger minus smaller)?",
             m(d), ws((a, "one-step-short", ("Энэ нь дундаж.", "That is the mean.")), (md, "one-step-short", ("Энэ нь медиан.", "That is the median.")), (abs(Q(sum(c), len(c)) - md), "columns-not-dots", ("Давтагдсан утга бүрийг тоолоогүй байна.", "Repeated values were counted only once.")), (d + 1, "arith"), (d + Q(1, 2), "arith")),
             (f"Дундаж ${T} \\div {n} = {n_(a)}$, медиан {m(md)}. Зөрүү нь {m(d)}. Урт сүүл {'баруун' if sgn > 0 else 'зүүн'} талд байгаа тул дундаж {'их' if sgn > 0 else 'бага'} гарчээ.", f"The mean is ${T} \\div {n} = {n_(a)}$ and the median is {m(md)}. The difference is {m(d)}. The long tail is on the {'right' if sgn > 0 else 'left'}, so the mean is {'larger' if sgn > 0 else 'smaller'}."),
             ("Цэг бүр нэг утга. Давтагдсаныг бүгдийг нь нэмээрэй.", "Each dot is one value. Add the repeated ones too."), [eq(f"Abs(({'+'.join(f'{v}*{k}' for v, k in c.items())})/{cx(c.values())} - {mx(s)})", d)],
             fig=dots(c, (0, max(c) + 1), ("Утга", "Value"), ("Давтамж", "Frequency")))


@B.kind("figure", 3, [({2: 1, 3: 3, 4: 2, 5: 1, 19: 1, 20: 3, 21: 2, 22: 1}, 5, 0), ({1: 2, 2: 3, 3: 1, 11: 1, 19: 1, 20: 3, 21: 2}, 5, 1), ({4: 2, 5: 3, 6: 2, 22: 3, 23: 2, 24: 2}, 6, 0)])
def _(c, r, v):
    s = pull(c)
    md = med(s)
    got = sum(1 for x in s if abs(x - md) <= r)
    assert got == v
    a = Q(sum(s), len(s))
    return P(f"Цэгэн диаграммд зугаалгад оролцсон хүмүүсийн насыг үзүүлэв. Нас нь наснуудын медианаас ${r}$ жилээс илүүгүй зөрөх хэдэн хүн байна вэ?",
             f"The dot plot shows the ages of the people on a picnic. How many people are within ${r}$ years of the median age?",
             m(v), ws((len(s) // 2, "wrong-idea", ("Медианы ойролцоо олон хүн байх албагүй.", "There need not be many people near the median.")), (max(c.values()), "wrong-idea", ("Энэ нь хамгийн өндөр баганын цэгийн тоо.", "That is the height of the tallest column.")), (len(s), "one-step-short", ("Энэ нь нийт хүний тоо.", "That is everyone.")), (v + 2, "arith")),
             (f"Медиан {m(md)}. Түүнд ойр насны {'ганц хүн байна' if v else 'хүн алга, хариу ' + m(0)}. Хоёр оргилтой өгөгдөлд медиан ихэнх хүний насыг төлөөлж чадахгүй.", f"The median is {m(md)}. {'Only one person is' if v else 'Nobody is'} close to it{'' if v else ', so the answer is ' + m(0)}. When there are two peaks, the median may describe almost nobody."),
             ("Медианыг олоод, түүний хоёр талыг диаграммаас хараарай.", "Find the median, then look on both sides of it."),
             [eq("+".join(f"Piecewise(({k}, Abs({x}-{mx(s)})<={r}), (0, True))" for x, k in c.items()), v)],
             fig=dots(c, (0, 26), ("Нас", "Age"), ("Хүний тоо", "People")))


@B.kind("multi-step", 3, [(12, 48, 84), (9, 35, 53), (15, 41, 86)])
def _(n, x, y):
    d = Q(y - x, n)
    return P(f"${n}$ сурагчийн онооны дундаж, медианыг бодоход хамгийн их оноо болох {W(x, 'acc')} андуурч ${y}$ гэж бичсэн байв. Алдааг засахад дундаж ба медиан тус бүр хэдээр буурах вэ? Зассаны дараа ч энэ нь хамгийн их оноо хэвээр байна.",
             f"When the mean and median of ${n}$ scores were found, the highest score ${x}$ was written as ${y}$ by mistake. By how much do the mean and the median go down when this is corrected? It is still the highest score afterwards.",
             seq([d, 0]), [(seq([y - x, 0]), "one-step-short", (f"Нийлбэрийн өөрчлөлтийг {W(n, 'dat')} хуваана.", f"Divide the change of the sum by ${n}$.")), (seq([d, d]), "wrong-idea", ("Хамгийн их утга өөрчлөгдөхөд голын утга хөдлөхгүй.", "Changing the greatest value does not move the middle.")), (seq([d, y - x]), "wrong-idea", ("Медиан нь зөвхөн голын утгаас хамаарна.", "The median depends only on the middle values."))],
             (f"Нийлбэр {W(y - x, 'ins')} багасна. Дундаж ${y - x} \\div {n} = {n_(d)}$ нэгжээр буурна. Голын утгууд хэвээр тул медиан өөрчлөгдөхгүй.", f"The sum goes down by ${y - x}$. The mean goes down by ${y - x} \\div {n} = {n_(d)}$. The middle values stay the same, so the median does not change."),
             ("Нийлбэр хэдээр өөрчлөгдөх вэ? Голын утга хөдлөх үү?", "By how much does the sum change? Does the middle move?"), [eq(f"Rational({y}-{x},{n})", d), f"{x} < {y}"])


# --- C ---------------------------------------------------------------------
C = Part("C", 1, ("Дасгал: зөвхөн нэг алхам", "Drill: one step only"),
         ("Бодлогыг бүтнээр нь бодохгүй. Зөвхөн асуусан алхмыг хийнэ.", "Do not solve everything. Do only the step asked for."),
         ("Эрэмбэлэх, байр тоолох, диаграммаас тоо унших, хил дээрх утгыг шийдэх.", "Order the data, count places, read a box plot, and decide about values at a fence."),
         ("Квартил бол эрэмбэлсэн жагсаалт дахь байр. Эхлээд заавал эрэмбэлнэ.", "A quartile is a place in the ordered list. Always put the data in order first."))


@C.kind("stripped-drill", 1, [((9, 4, 15, 7, 12, 3, 10, 6),), ((21, 34, 18, 27, 40, 25, 19, 30),), ((-2, 5, -7, 0, 3, 8, -4, 1),)])
def _(xs):
    lo, hi = halves(xs)
    return P(f"Өгөгдлийн доод хагасыг өсөх дарааллаар бичээрэй. {lst(xs)}", f"Write the lower half of the data in increasing order. {lst(xs)}",
             seq(lo), [(seq(sorted(xs[:4])), "unsorted", ("Эхний дөрвөн тоог авчээ. Эхлээд бүх өгөгдлийг эрэмбэлнэ.", "The first four numbers were taken. Order all the data first.")), (seq(hi), "wrong-idea", ("Энэ нь дээд хагас.", "That is the upper half.")), (seq(lo[:3]), "one-step-short", ("Доод хагаст дөрвөн утга орно.", "The lower half has four values.")), (seq([*lo, hi[0]]), "one-step-short", ("Доод хагаст дөрвөн утга орно.", "The lower half has four values."))],
             (f"Эрэмбэлбэл {seq(sorted(xs))}. Эхний ${len(lo)}$ нь доод хагас.", f"In order: {seq(sorted(xs))}. The first ${len(lo)}$ make the lower half."),
             ("Бүх тоог эрэмбэлээд хоёр тэнцүү хуваагаарай.", "Order all the numbers, then cut the list in two."), [f"Max({','.join(map(str, lo))}) < Min({','.join(map(str, hi))})", eq(len(lo), len(hi))])


@C.kind("stripped-drill", 2, [(11,), (23,), (39,)])
def _(n):
    h = (n - 1) // 2
    p = (h + 1) // 2
    assert h % 2
    return P(f"${n}$ утгыг өсөх дарааллаар бичжээ. Голын утгыг аль ч хагаст оруулахгүй. Доод хагасын медиан болох $Q_1$ эхнээсээ хэддүгээр байранд байх вэ?",
             f"${n}$ values are written in order. The middle value belongs to neither half. $Q_1$ is the median of the lower half. Which place is it in, counting from the start?",
             m(p), ws((h + 1, "median-taken", ("Энэ нь бүх өгөгдлийн медианы байр.", "That is the place of the median of all the data.")), (h, "one-step-short", ("Энэ нь доод хагасын утгын тоо.", "That is how many values the lower half has.")), (p + 1, "arith"), (p - 1, "arith"), (n - p + 1, "wrong-idea", ("Энэ нь $Q_3$-ын байр.", "That is the place of $Q_3$."))),
             (f"Хагас бүрд $({n} - 1) \\div 2 = {h}$ утга орно. Тэдгээрийн голынх нь $({h} + 1) \\div 2 = {p}$.", f"Each half has $({n} - 1) \\div 2 = {h}$ values. The middle one is number $({h} + 1) \\div 2 = {p}$."),
             ("Доод хагаст хэдэн утга үлдэх вэ?", "How many values are left in the lower half?"), [eq(f"(({n}-1)/2+1)/2", p)])


@C.kind("stripped-drill", 1, [(12, 20), (31, 45), (8, 17)])
def _(a, b):
    v = Q(3, 2) * (b - a)
    return P(f"$Q_1 = {a}$, $Q_3 = {b}$. $1.5 \\cdot (Q_3 - Q_1)$ илэрхийллийн утгыг олоорой.", f"$Q_1 = {a}$ and $Q_3 = {b}$. Find the value of $1.5 \\cdot (Q_3 - Q_1)$.",
             m(v), ws((b - a, "no-1.5"), (Q(3, 2) * b, "q-not-iqr"), (b + v, "wrong-idea", ("Энэ нь дээд хил. Зөвхөн үржвэрийг асуусан.", "That is the upper fence. Only the product was asked for.")), (Q(1, 2) * (b - a), "arith", ("$1.5$-ын оронд $0.5$-аар үржүүлжээ.", "Multiplied by $0.5$ instead of $1.5$."))),
             (f"${b} - {a} = {b - a}$, $1.5 \\cdot {b - a} = {n_(v)}$.",) * 2,
             ("Эхлээд хаалтыг бодно.", "Work out the bracket first."), [eq(f"Rational(3,2)*({b}-{a})", v)])


@C.kind("figure", 1, [((10, 25, 35, 40, 60), (0, 70), 5, ("Оноо", "Score")), ((4, 10, 12, 18, 24), (0, 26), 2, ("Минут", "Minutes")), ((-20, -14, -8, -6, 2), (-22, 4), 2, ("Температур (°C)", "Temperature (°C)"))])
def _(f, x, st, xl):
    a, b, c, d, e = f
    return P("Хайрцган диаграммаас таван тоон хураангуйг уншиж, багаас их рүү нь бичээрэй.", "Read the five-number summary from the box plot. Write it from least to greatest.",
             seq(f), [(seq([a, b, Q(b + d, 2) if Q(b + d, 2) != c else c + st, d, e]), "median-taken", ("Медиан хайрцгийн яг голд байх албагүй. Доторх шугамыг уншина.", "The median need not be in the middle of the box. Read the line inside it.")), (seq([a, b, d, e]), "one-step-short", ("Хайрцаг доторх шугам үлджээ.", "The line inside the box was left out.")), (seq([x[0], b, c, d, e]), "wrong-idea", ("Тэнхлэгийн эхлэлийг биш, сүүлийн үзүүрийг уншина.", "Read the end of the whisker, not the start of the axis.")), (seq([a, b, c, d, x[1]]), "wrong-idea", ("Тэнхлэгийн төгсгөлийг биш, сүүлийн үзүүрийг уншина.", "Read the end of the whisker, not the end of the axis."))],
             (f"Зүүн сүүл {m(a)} дээр эхэлнэ, хайрцаг {m(b)} ба {m(d)} дээр хязгаарлагдана, доторх шугам {m(c)} дээр, баруун сүүл {m(e)} дээр дуусна.", f"The left whisker starts at {m(a)}, the box has ends {m(b)} and {m(d)}, the line inside is at {m(c)} and the right whisker ends at {m(e)}."),
             ("Сүүл, хайрцгийн ирмэг, шугам, ирмэг, сүүл гэсэн дарааллаар уншаарай.", "Read whisker, edge of the box, line, edge, whisker."), [f"{p} < {q}" for p, q in zip(f, f[1:])], fig=boxplots([(None, *f)], x, st, xl))


@C.kind("stripped-drill", 2, [((2, 3, 4, 5, 6), (3, 5, 6, 4, 3)), ((0, 1, 2, 3, 4), (6, 5, 4, 3, 2)), ((5, 6, 7, 8, 9), (1, 2, 4, 6, 10))])
def _(vs, cs):
    s = pull(dict(zip(vs, cs)))
    n, md = len(s), med(s)
    tb = lambda k: table([("Утга", "Value")[k], *map(m, vs)], [[("Давтамж", "Frequency")[k], *map(m, cs)]])
    p = (n + 1) // 2
    return P(f"Хүснэгтэд өгсөн өгөгдлийн медианыг олоорой.{tb(0)}", f"Find the median of the data in the table.{tb(1)}",
             m(md), ws((vs[2], "wrong-idea", ("Утгуудын дундахыг авчээ. Давтамжийг тооцно.", "The middle of the listed values was taken. Use the frequencies.")), (sorted(cs)[2], "wrong-idea", ("Энэ нь давтамж. Утгыг асуусан.", "That is a frequency. The question asks for a value.")), (vs[cs.index(max(cs))], "wrong-idea", ("Энэ нь хамгийн олон давтагдсан утга.", "That is the value that occurs most often.")), (md + 1, "arith"), (md - 1, "arith"), (p, "one-step-short", ("Энэ нь медианы байр.", "That is the place of the median.")), (md + 2, "arith")),
             (f"Нийт ${' + '.join(map(str, cs))} = {n}$ утга." + (f" Голынх нь ${p}$-р байранд байгаа {m(md)}." if n % 2 else f" Голын хоёр нь ${p}$ ба ${p + 1}$-р байранд байна, хоёулаа {m(md)}."), f"There are ${' + '.join(map(str, cs))} = {n}$ values." + (f" The middle one is number ${p}$, which is {m(md)}." if n % 2 else f" The middle two are numbers ${p}$ and ${p + 1}$, and both are {m(md)}.")),
             ("Давтамжуудыг нэмж, голын байрыг олоорой.", "Add the frequencies and find the middle place."), [eq(mx(s), md), f"{cx([c for v, c in zip(vs, cs) if v < md] or [0])} < {n}/2", f"{cx([c for v, c in zip(vs, cs) if v <= md])} > {n}/2"])


@C.kind("stripped-drill", 2, [(4, 36, (3, 4, 20, 36, 37)), (-5, 19, (-6, -4, 0, 19, 21)), (12, 60, (12, 14, 59, 60, 61))])
def _(a, b, xs):
    out = [x for x in xs if x < a or x > b]
    inc = [x for x in xs if x <= a or x >= b]
    alt = [x for x in xs if x <= a or x > b] if len(inc) != len(out) else xs[:2]
    return P(f"Онцгой утгын доод хил ${a}$, дээд хил ${b}$. {lst(xs)} утгуудаас онцгой утга бүрийг бичээрэй.", f"The lower outlier fence is ${a}$ and the upper fence is ${b}$. Write every outlier among {lst(xs)}.",
             seq(out), [(seq(inc), "edge-value", ("Яг хил дээр байгаа утга онцгой биш. Хилээс цааш гарсан байх ёстой.", "A value exactly on a fence is not an outlier. It must be beyond the fence.")), (seq([x for x in xs if x not in out]), "wrong-idea", ("Эдгээр нь хилийн доторх утгууд.", "Those are the values inside the fences.")), (seq([xs[0], xs[-1]]), "wrong-idea", ("Хамгийн бага, хамгийн их утга заавал онцгой байдаггүй.", "The least and greatest values are not always outliers.")), (seq(alt), "edge-value"), (seq([x for x in xs if x >= b]), "edge-value"), (seq(xs[:2]), "wrong-idea")],
             (f"{W(a, 'abl')} бага эсвэл {W(b, 'abl')} их утга онцгой: {seq(out)}. Хил дээр яг таарсан утга онцгойд тооцогдохгүй.", f"Outliers are less than ${a}$ or greater than ${b}$: {seq(out)}. A value exactly on a fence does not count."),
             ("Яг хил дээр байгаа утга хилээс гарсан уу?", "Is a value exactly on the fence beyond it?"), [f"({x} < {a}) | ({x} > {b})" for x in out] + [f"({x} >= {a}) & ({x} <= {b})" for x in xs if x not in out])


# --- D ---------------------------------------------------------------------
D = Part("D", 2, ("Квартил ба КХД", "Quartiles and the IQR"),
         ("Квартил хоорондын далайц (КХД) нь дээд ба доод квартилын зөрүү. Утгын тоо тэгш бол өгөгдлийг хоёр тэнцүү хагаст хуваана, сондгой бол голын утгыг аль ч хагаст оруулахгүй.", "The interquartile range (IQR) is the upper quartile minus the lower quartile. Cut an even number of values into two equal halves. With an odd number, the middle value goes in neither half."),
         ("Квартил, КХД-ыг жагсаалт, хүснэгт, диаграммаас олж, тэдгээрээс буцааж бодох.", "Find quartiles and the IQR from a list, a table or a diagram, and work backwards from them."),
         ("Эрэмбэлж, медианаар хоёр хувааж, хагас бүрийн медианыг олно.", "Order the data, cut it at the median, and find the median of each half."))


@D.kind("direct", 1, [((2, 5, 5, 8, 10, 13, 13, 17),), ((3, 6, 6, 9, 14, 14, 20),), ((1, 2, 4, 4, 7, 8, 10, 11, 15, 15, 16, 21),)])
def _(xs):
    f = five(xs)
    lo, hi = halves(xs)
    return P(f"Эрэмбэлсэн өгөгдлийн $Q_1$, $Q_3$ квартилыг олоорой. {lst(xs)}", f"Find the quartiles $Q_1$ and $Q_3$ of the ordered data. {lst(xs)}",
             Qs(f[1], f[3]), [(Qs(f[1], f[2]), "median-taken"), (Qs(f[0], f[4]), "whole-range", ("Эдгээр нь хамгийн бага ба хамгийн их утга.", "Those are the least and greatest values.")), (Qs(f[2], f[3]), "median-taken"), (Qs(f[1] + 1, f[3]), "arith")],
             (f"Доод хагас {seq(lo)}, медиан нь {m(f[1])}. Дээд хагас {seq(hi)}, медиан нь {m(f[3])}.", f"The lower half is {seq(lo)} with median {m(f[1])}. The upper half is {seq(hi)} with median {m(f[3])}."),
             ("Өгөгдлийг хоёр хагаст хувааж, хагас бүрийн медианыг олоорой.", "Cut the data into halves and find the median of each."), [eq(q1x(xs), f[1]), eq(q3x(xs), f[3])])


@D.kind("modelling", 2, [((28, 15, 22, 40, 19, 33, 24, 17),), ((64, 52, 71, 58, 80, 49, 66, 55),), ((9, 21, 14, 6, 30, 17, 12, 25),)])
def _(xs):
    f = five(xs, loose=True)
    s = sorted(xs)
    raw = abs(med(xs[4:]) - med(xs[:4]))
    v = f[3] - f[1]
    return P(f"Найман сурагчийн гэрийн даалгавраа хийхэд зарцуулсан хугацаа (минутаар): {lst(xs)}. {HM[0]} Квартил хоорондын далайцыг (КХД) олоорой.", f"Eight pupils finished their homework in these numbers of minutes: {lst(xs)}. {HM[1]} Find the interquartile range (IQR).",
             m(v), ws((s[-1] - s[0], "whole-range"), (raw, "unsorted"), (s[6] - s[2], "one-middle"), (f[3] - f[2], "half-box"), (s[5] - s[1], "one-middle")),
             (f"Эрэмбэлбэл {seq(s)}. $Q_1 = \\frac{{{s[1]} + {s[2]}}}{{2}} = {n_(f[1])}$, $Q_3 = \\frac{{{s[5]} + {s[6]}}}{{2}} = {n_(f[3])}$, КХД нь ${n_(f[3])} - {n_(f[1])} = {n_(v)}$.", f"In order: {seq(s)}. $Q_1 = \\frac{{{s[1]} + {s[2]}}}{{2}} = {n_(f[1])}$ and $Q_3 = \\frac{{{s[5]} + {s[6]}}}{{2}} = {n_(f[3])}$, so the IQR is ${n_(f[3])} - {n_(f[1])} = {n_(v)}$."),
             ("Эхлээд эрэмбэлээд дөрөв дөрвөөр нь хуваагаарай.", "Order the numbers, then split them four and four."), [eq(f"{q3x(xs)}-{q1x(xs)}", v)])


@D.kind("figure", 2, [({1: 1, 2: 3, 3: 2, 5: 1, 6: 3, 8: 1},), ({3: 1, 4: 1, 5: 3, 6: 1, 7: 1, 9: 3, 10: 1, 12: 1},), ({1: 2, 2: 4, 3: 2, 4: 2, 6: 4, 9: 1},)])
def _(c):
    s = pull(c)
    f = five(s)
    v = f[3] - f[1]
    return P("Цэгэн диаграммд сурагчдын сард уншсан номын тоог үзүүлэв. КХД-ыг олоорой.", "The dot plot shows how many books some pupils read in a month. Find the IQR.",
             m(v), ws((f[4] - f[0], "whole-range"), (f[3], "q-not-iqr"), (f[2], "median-taken", ("Энэ нь медиан.", "That is the median.")), (f[3] - f[2], "half-box"), (v + 1, "arith"), (v + 2, "arith")),
             (f"${len(s)}$ утга байна. $Q_1 = {n_(f[1])}$, $Q_3 = {n_(f[3])}$, КХД нь ${n_(f[3])} - {n_(f[1])} = {n_(v)}$.", f"There are ${len(s)}$ values. $Q_1 = {n_(f[1])}$ and $Q_3 = {n_(f[3])}$, so the IQR is ${n_(f[3])} - {n_(f[1])} = {n_(v)}$."),
             ("Цэгүүдийг зүүнээс нь тоолж, медиан ба хагас бүрийн голыг олоорой.", "Count the dots from the left to find the median and the middle of each half."), [eq(f"{q3x(s)}-{q1x(s)}", v)],
             fig=dots(c, (0, max(c) + 1), ("Номын тоо", "Books")))


@D.kind("figure", 2, [((10, 20, 30, 40, 50), (2, 9, 6, 4, 3)), ((36, 37, 38, 39, 40), (8, 6, 5, 3, 2)), ((1, 2, 3, 4, 5), (2, 4, 6, 7, 9))])
def _(vs, cs):
    s = pull(dict(zip(vs, cs)))
    f = five(s)
    n, v = len(s), f[3] - f[1]
    st = vs[1] - vs[0]
    naive = med(vs[3:]) - med(vs[:2])  # the listed values without their frequencies
    assert naive != v, "ignoring the frequencies must not give the key"
    q = n // 4
    tb = lambda k: table([("Утга", "Value")[k], *map(m, vs)], [[("Давтамж", "Frequency")[k], *map(m, cs)]])
    return P(f"Хүснэгтэд өгсөн өгөгдлийн КХД-ыг олоорой.{tb(0)}", f"Find the IQR of the data in the table.{tb(1)}",
             m(v), ws((vs[-1] - vs[0], "whole-range"), (naive, "wrong-idea", ("Давтамжийг тооцоогүй байна.", "The frequencies were not used.")), (f[3], "q-not-iqr"), (f[3] - f[2], "half-box", ("Энэ нь $Q_3$ ба медианы зөрүү.", "That is the difference of $Q_3$ and the median.")), (f[1], "q-not-iqr"), (v + st, "arith"), (f[2], "median-taken")),
             (f"Нийт ${n}$ утга, хагас бүрд ${n // 2}$. $Q_1$ нь ${q}$ ба ${q + 1}$-р байрын утгын дундаж: {m(f[1])}. $Q_3$ нь ${n // 2 + q}$ ба ${n // 2 + q + 1}$-р байрынх: {m(f[3])}. КХД нь {m(v)}.", f"There are ${n}$ values, ${n // 2}$ in each half. $Q_1$ is the average of numbers ${q}$ and ${q + 1}$: {m(f[1])}. $Q_3$ comes from numbers ${n // 2 + q}$ and ${n // 2 + q + 1}$: {m(f[3])}. The IQR is {m(v)}."),
             ("Нийт хэдэн утга байна вэ? Хагас бүрийн голын байрыг олоорой.", "How many values are there? Find the middle places of each half."), [eq(f"{q3x(s)}-{q1x(s)}", v), eq(cx(cs), n)])


@D.kind("reverse", 3, [((2, 5, 7, 9, 11, 14, None, 23), 10), ((1, 4, 6, 10, 13, 15, None, 26), 12), ((12, None, 20, 24, 27, 30, 34, 41), 14)])
def _(xs, r):
    i = xs.index(None)
    hi = i > 3
    a = med([v for v in (xs[:4] if hi else xs[4:])])
    q = a + r if hi else a - r
    nb = xs[5] if hi else xs[2]
    x = 2 * q - nb
    full = [x if v is None else v for v in xs]
    assert full == sorted(full) and x.q == 1, full
    show = "$" + ",\\ ".join("x" if v is None else str(v) for v in xs) + "$"
    A_, B_ = ("Q_1", "Q_3") if hi else ("Q_3", "Q_1")
    pos = f"\\frac{{{nb} + x}}{{2}}" if hi else f"\\frac{{x + {nb}}}{{2}}"
    return P(f"{show} өгөгдлийг өсөх дарааллаар бичжээ. {HM[0]} КХД нь ${r}$ бол $x$-ийг олоорой.", f"The data {show} is in increasing order. {HM[1]} The IQR is ${r}$. Find $x$.",
             m(x), ws((q, "one-step-short", (f"Энэ нь ${B_}$, $x$ биш.", f"That is ${B_}$, not $x$.")), ((xs[2] + r) if hi else xs[5] - r, "one-middle"), (x + 1, "arith"), (x - 1, "arith"), (x + 2, "arith")),
             (f"${A_} = {n_(a)}$ тул ${B_} = {n_(a)} {'+' if hi else '-'} {r} = {n_(q)}$. ${pos} = {n_(q)}$, эндээс $x = {n_(x)}$.", f"${A_} = {n_(a)}$, so ${B_} = {n_(a)} {'+' if hi else '-'} {r} = {n_(q)}$. ${pos} = {n_(q)}$ gives $x = {n_(x)}$."),
             (f"${A_}$-{sfx(A_)}г шууд олж болно.", f"${A_}$ can be found at once."), [eq(f"{q3x(full)}-{q1x(full)}", r), f"{full[i - 1]} <= {x}", f"{x} <= {full[i + 1]}"])


@D.kind("compare", 2, [((6, 8, 8, 11, 13, 15, 15, 18), 60), ((20, 23, 23, 25, 28, 28, 31), 90), ((3, 7, 7, 10, 12, 16, 16, 19), 100)])
def _(xs, y):
    f = five(xs)
    ys = [*xs[:-1], y]
    v = f[3] - f[1]
    r = y - xs[0]
    return P(f"{lst(xs)} өгөгдлийн хамгийн их утгын оронд ${y}$ гэж бичжээ. Шинэ далайц ба КХД хэд вэ?", f"In the data {lst(xs)} the greatest value is replaced by ${y}$. What are the new range and IQR?",
             ri(r, v), [(ri(f[4] - f[0], v), "one-step-short", ("Далайц хамгийн их утгаас хамаарна. Шинээр бодоорой.", "The range depends on the greatest value. Work it out again.")), (ri(r, r), "wrong-idea", ("КХД хоёр захын утгыг ашигладаггүй.", "The IQR does not use the end values.")), (ri(r, v + y - xs[-1]), "wrong-idea", ("Хамгийн их утга өөрчлөгдөхөд $Q_3$ хөдлөхгүй.", "Changing the greatest value does not move $Q_3$.")), (ri(y, v), "arith", ("Хамгийн бага утгыг хасаагүй байна.", "The least value was not subtracted."))],
             (f"Далайц ${y} - {xs[0]} = {r}$. $Q_1 = {n_(f[1])}$, $Q_3 = {n_(f[3])}$ хэвээр тул КХД ${n_(f[3])} - {n_(f[1])} = {n_(v)}$ хэвээр үлдэнэ.", f"The range is ${y} - {xs[0]} = {r}$. $Q_1 = {n_(f[1])}$ and $Q_3 = {n_(f[3])}$ do not change, so the IQR is still ${n_(f[3])} - {n_(f[1])} = {n_(v)}$."),
             ("Аль хэмжигдэхүүн хамгийн их утгыг ашигладаг вэ?", "Which of the two uses the greatest value?"), [eq(f"{q3x(ys)}-{q1x(ys)}", v), eq(f"{y}-{xs[0]}", r)])


@D.kind("multi-step", 3, [(20, 6, 3, 5), (14, 5, 4, -10), (30, 8, 2, 7)])
def _(md, i, k, c):
    M, I = k * md + c, k * i
    f = lambda a, b: (f"медиан {m(a)}, КХД {m(b)}", f"median {m(a)}, IQR {m(b)}")
    act = (f"{W(c, 'acc')} нэмэв", f"${c}$ is added") if c > 0 else (f"{W(-c, 'acc')} хасав", f"${-c}$ is subtracted")
    return P(f"Өгөгдлийн медиан ${md}$, КХД ${i}$. Утга бүрийг {W(k, 'ins')} үржүүлээд, {act[0]}. Шинэ медиан ба КХД-ыг олоорой.", f"A data set has median ${md}$ and IQR ${i}$. Every value is multiplied by ${k}$ and then {act[1]}. Find the new median and IQR.",
             f(M, I), [(f(M, I + c), "wrong-idea", ("Бүх утгыг адил хэмжээгээр шилжүүлэхэд квартилуудын зөрүү өөрчлөгдөхгүй.", "Moving every value by the same amount does not change the difference of the quartiles.")), (f(M, i), "one-step-short", (f"Утгуудыг {W(k, 'ins')} үржүүлэхэд зөрүү нь бас ${k}$ дахин өснө.", f"Multiplying the values by ${k}$ multiplies their differences by ${k}$ too.")), (f(k * md, I), "one-step-short", ("Хоёр дахь үйлдэл медианд нөлөөлнө.", "The second step does change the median.")), (f(k * (md + c), I), "wrong-idea", ("Үйлдлийн дарааллыг сольжээ.", "The two steps were done in the wrong order."))],
             (f"Медиан: ${k} \\cdot {md} {'+' if c > 0 else '-'} {abs(c)} = {M}$. КХД зөвхөн үржихэд өөрчлөгдөнө: ${k} \\cdot {i} = {I}$.", f"Median: ${k} \\cdot {md} {'+' if c > 0 else '-'} {abs(c)} = {M}$. Only the multiplying changes the IQR: ${k} \\cdot {i} = {I}$."),
             ("$Q_1$ ба $Q_3$ хоёулаа ижил хэмжээгээр шилжвэл зөрүү нь өөрчлөгдөх үү?", "If $Q_1$ and $Q_3$ both move by the same amount, does their difference change?"), [eq(f"{k}*{md}+({c})", M), eq(f"({k}*({md}+{i})+({c}))-({k}*{md}+({c}))", I)])


@D.kind("explain", 2, [
    (("КХД нь далайцаас их байж болох уу? Шалтгааныг бичээрэй.", "Can the IQR be greater than the range? Give a reason."),
     ("Үгүй. Хоёр квартил хоёулаа захын утгуудын хооронд байна.", "No. Both quartiles lie between the end values."),
     [(("Тийм. КХД бүх утгыг ашигладаг.", "Yes. The IQR uses all the values."), "wrong-idea", ("КХД зөвхөн хоёр квартилаас хамаарна.", "The IQR depends only on the two quartiles.")), (("Тийм. Өгөгдөл хазайсан үед.", "Yes. When the data is skewed."), "wrong-idea", ("Өгөгдөл хазайсан ч квартилууд хамгийн бага ба хамгийн их утгын хооронд байна.", "Even in skewed data the quartiles lie between the least and greatest values.")), (("Заримдаа. Онцгой утгатай үед.", "Sometimes. When there is an outlier."), "wrong-idea", ("Онцгой утга далайцыг ихэсгэнэ, КХД-ыг биш.", "An outlier makes the range larger, not the IQR."))],
     ("$Q_1$ хамгийн бага утгаас багагүй, $Q_3$ хамгийн их утгаас ихгүй. Тиймээс $Q_3 - Q_1$ далайцаас хэтрэхгүй.", "$Q_1$ is not below the least value and $Q_3$ is not above the greatest. So $Q_3 - Q_1$ cannot be more than the range."), None),
    (("Далайц нь $0$ биш боловч КХД нь $0$ байх өгөгдөл байж болох уу? Шалтгааныг бичээрэй.", "Can a data set have IQR $0$ but a range that is not $0$? Give a reason."),
     ("Тийм. Голын хагасын утгууд бүгд ижил байж болно.", "Yes. The values in the middle half can all be equal."),
     [(("Үгүй. Утгууд ялгаатай бол КХД эерэг.", "No. If values differ, the IQR is positive."), "wrong-idea", ("$1, 5, 5, 5, 5, 5, 9$ өгөгдлөөр шалгаарай.", "Check it with the data $1, 5, 5, 5, 5, 5, 9$.")), (("Үгүй. КХД далайцын хагастай тэнцүү.", "No. The IQR is half the range."), "wrong-idea", ("$1, 5, 5, 5, 5, 5, 9$ өгөгдлөөр шалгаарай.", "Check it with the data $1, 5, 5, 5, 5, 5, 9$.")), (("Хэзээ ч биш. Квартилууд үргэлж ялгаатай.", "Never. The quartiles are always different."), "wrong-idea", ("$1, 5, 5, 5, 5, 5, 9$ өгөгдлөөр шалгаарай.", "Check it with the data $1, 5, 5, 5, 5, 5, 9$."))],
     ("Жишээ нь $1, 5, 5, 5, 5, 5, 9$ өгөгдөлд $Q_1 = Q_3 = 5$, харин далайц нь $8$.", "For example in $1, 5, 5, 5, 5, 5, 9$ we have $Q_1 = Q_3 = 5$, while the range is $8$."), [eq(q3x([1, 5, 5, 5, 5, 5, 9]) + "-" + q1x([1, 5, 5, 5, 5, 5, 9]), 0), "Ne(9-1, 0)"]),
    (("Медиан нь $Q_1$-тэй тэнцүү байж болох уу? Шалтгааныг бичээрэй.", "Can the median be equal to $Q_1$? Give a reason."),
     ("Тийм. $Q_1$ ба медианы хоорондох утгууд ижил байж болно.", "Yes. The values between $Q_1$ and the median can be equal."),
     [(("Үгүй. Медиан үргэлж $Q_1$-ээс их.", "No. The median is always greater than $Q_1$."), "wrong-idea", ("$2, 4, 4, 4, 7, 7, 9$ өгөгдлөөр шалгаарай.", "Check it with the data $2, 4, 4, 4, 7, 7, 9$.")), (("Үгүй. Медиан хайрцгийн яг голд байна.", "No. The median is in the middle of the box."), "wrong-idea", ("$2, 4, 4, 4, 7, 7, 9$ өгөгдлөөр шалгаарай.", "Check it with the data $2, 4, 4, 4, 7, 7, 9$.")), (("Хэзээ ч биш. Хагасууд өөр утгатай.", "Never. The halves have different values."), "wrong-idea", ("$2, 4, 4, 4, 7, 7, 9$ өгөгдлөөр шалгаарай.", "Check it with the data $2, 4, 4, 4, 7, 7, 9$."))],
     ("Жишээ нь $2, 4, 4, 4, 7, 7, 9$ өгөгдөлд $Q_1 = 4$, медиан нь ч $4$.", "For example in $2, 4, 4, 4, 7, 7, 9$ we have $Q_1 = 4$ and the median is also $4$."), [eq(q1x([2, 4, 4, 4, 7, 7, 9]), mx([2, 4, 4, 4, 7, 7, 9]))])])
def _(st, ans, wrong, why, check):
    return P(st[0], st[1], ans, wrong, why, ("Долоон тоотой жижиг жишээ зохиож шалгаарай.", "Try a small example with seven numbers."), check)


# --- E ---------------------------------------------------------------------
E = Part("E", 2, ("Хайрцган диаграмм", "Box plots"),
         ("Сүүл ба хайрцгийн хоёр хэсэг тус бүрд утгуудын ойролцоогоор дөрөвний нэг оршино. Доторх шугам нь медиан.", "Each whisker and each half of the box holds about a quarter of the values. The line inside is the median."),
         ("Хайрцган диаграммыг уншиж, хэсэг бүрийн уртыг тайлбарлах.", "Read box plots and say what the length of each section means."),
         ("Уншихдаа хэсгийн урт нь тархалтыг, харин тоо нь үргэлж дөрөвний нэгийг илэрхийлнэ гэж санана.", "Remember that the length of a section shows spread, while its share is always a quarter."))


@E.kind("figure", 1, [((5, 20, 30, 40, 55), (0, 60), 5, ("Оноо", "Score")), ((12, 14, 20, 24, 34), (10, 36), 2, ("Минут", "Minutes")), ((-8, -3, 0, 2, 4), (-9, 5), 1, ("Температур (°C)", "Temperature (°C)"))])
def _(f, x, st, xl):
    r, v = f[4] - f[0], f[3] - f[1]
    return P("Хайрцган диаграммаас далайц ба КХД-ыг олоорой.", "Find the range and the IQR from the box plot.",
             ri(r, v), [(ri(v, r), "wrong-idea", ("Далайц ба КХД-ыг сольжээ.", "The range and the IQR have changed places.")), (ri(r, f[3] - f[2]), "half-box"), (ri(x[1] - x[0], v), "wrong-idea", ("Тэнхлэгийн урт биш, сүүлүүдийн үзүүрийн зөрүүг олно.", "Use the ends of the whiskers, not the ends of the axis.")), (ri(f[4], v), "arith", ("Хамгийн бага утгыг хасаагүй байна.", "The least value was not subtracted."))],
             (f"Далайц ${f[4]} - {par_(f[0])} = {r}$. КХД ${f[3]} - {par_(f[1])} = {v}$.", f"Range: ${f[4]} - {par_(f[0])} = {r}$. IQR: ${f[3]} - {par_(f[1])} = {v}$."),
             ("Далайц нь сүүлүүдийн үзүүр хоорондын зай, КХД нь хайрцгийн урт.", "The range runs between the ends of the whiskers, the IQR is the length of the box."), [eq(f"{f[4]}-({f[0]})", r), eq(f"{f[3]}-({f[1]})", v)], fig=boxplots([(None, *f)], x, st, xl))


def par_(v):
    return f"({v})" if v < 0 else str(v)


@E.kind("figure", 2, [((20, 45, 60, 70, 95), 40, 3, None), ((30, 50, 55, 75, 90), 60, 1, None), ((25, 40, 65, 70, 100), 84, 1, 3)])
def _(f, n, i, j):
    parts = (j or 4) - i
    v = Q(n * parts, 4)
    q = (f"{W(f[i], 'abl')} {m(f[j])} хүртэл", f"between {m(f[i])} and {m(f[j])}") if j else (f"{W(f[i], 'abl')} дээш", f"above {m(f[i])}")
    return P(f"Хайрцган диаграммд ${n}$ сурагчийн оноог үзүүлэв. Ойролцоогоор хэдэн сурагч {q[0]} оноо авсан бэ?", f"The box plot shows the scores of ${n}$ pupils. About how many pupils scored {q[1]}?",
             m(v), ws((n - v, "the-rest"), (Q(n * parts, 5), "wrong-idea", ("Диаграмм таван биш, дөрвөн хэсэгтэй.", "The plot has four sections, not five.")), (Q(100 * parts, 4), "wrong-idea", ("Энэ нь хувь. Сурагчийн тоог асуусан.", "That is a percent. The question asks for a number of pupils.")), (Q(n, 4) if parts > 1 else Q(n, 2), "one-step-short", ("Хэдэн хэсэг орж байгааг дахин тоолоорой.", "Count again how many sections are included.")), (v + 5, "arith")),
             (f"Энэ мужид дөрвөн хэсгийн ${parts}$ нь орно: ${n} \\cdot {rat(Q(parts, 4))} = {v}$.", f"This covers ${parts}$ of the four sections: ${n} \\cdot {rat(Q(parts, 4))} = {v}$."),
             ("Хэсэг бүрд сурагчдын дөрөвний нэг оршино.", "Each section holds a quarter of the pupils."), [eq(f"{n}*{parts}/4", v)], fig=boxplots([(None, *f)], (f[0] // 10 * 10, 100), 5, ("Оноо", "Score")))


@E.kind("figure", 2, [((10, 30, 35, 45, 60), (5, 65), 5), ((4, 8, 16, 28, 30), (2, 32), 2), ((2, 6, 14, 17, 25), (0, 26), 1)])
def _(f, x, st):
    ds = [b - a for a, b in zip(f, f[1:])]
    k = ds.index(min(ds))
    assert ds.count(min(ds)) == 1
    I = lambda j: (f"{W(f[j], 'abl')} {m(f[j + 1])} хүртэл", f"from {m(f[j])} to {m(f[j + 1])}")
    big_ = ds.index(max(ds))
    order = [big_] + [j for j in range(4) if j not in (k, big_)]
    return P("Хайрцган диаграммын аль хэсэгт утгууд хамгийн нягт байрласан бэ? Хэсгийн хоёр захын тоог бичээрэй.", "In which section of the box plot are the values packed most closely? Give the two ends of the section.",
             I(k), [(I(order[0]), "long-is-many"), (I(order[1]), "wrong-idea", ("Үүнээс богино хэсэг бий.", "There is a shorter section than this one.")), (I(order[2]), "wrong-idea", ("Үүнээс богино хэсэг бий.", "There is a shorter section than this one."))],
             (f"Дөрвөн хэсгийн урт {seq(ds)}. Хэсэг бүрд ижил тооны утга байгаа тул хамгийн богино нь хамгийн нягт: {I(k)[0]}.", f"The four sections are {seq(ds)} long. Each holds the same number of values, so the shortest is the most crowded: {I(k)[1]}."),
             ("Хэсэг бүрд ижил тооны утга бий. Уртыг нь харьцуулаарай.", "Each section holds equally many values. Compare their lengths."), [eq(f"Min({','.join(f'{b}-{a}' for a, b in zip(f, f[1:]))})", f"{f[k + 1]}-{f[k]}")], fig=boxplots([(None, *f)], x, st, ("Утга", "Value")))


@E.kind("figure", 2, [((20, 25, 30, 40, 60), (15, 65), 5), ((10, 34, 40, 44, 50), (8, 52), 2), ((3, 5, 6, 9, 15), (2, 16), 1)])
def _(f, x, st):
    a, b = f[1] - f[0], f[4] - f[3]
    r = b > a
    k = Q(max(a, b), min(a, b))
    R_, L_ = ("баруун тийш", "to the right"), ("зүүн тийш", "to the left")
    t = lambda v, s: (f"{m(v)}, {s[0]}", f"{m(v)}, {s[1]}")
    d = abs(a - b)
    return P("Хайрцган диаграммын урт сүүл богиноосоо хэд дахин урт вэ? Тархалт аль тийш хазайсан бэ?", "How many times as long as the short whisker is the long one? Which way is the distribution skewed?",
             t(k, R_ if r else L_), [(t(k, L_ if r else R_), "peak-names"), (t(d, R_ if r else L_), "wrong-idea", ("Энэ нь уртын зөрүү. Хэд дахин гэдгийг хуваалтаар олно.", "That is the difference of the lengths. Divide to find how many times.")), (t(d, L_ if r else R_), "peak-names"), (t(k + 1, R_ if r else L_), "arith")],
             (f"Зүүн сүүл ${f[1]} - {f[0]} = {a}$, баруун сүүл ${f[4]} - {f[3]} = {b}$. ${max(a, b)} \\div {min(a, b)} = {n_(k)}$. {'Баруун' if r else 'Зүүн'} сүүл урт тул тэр тийшээ хазайсан.", f"Left whisker: ${f[1]} - {f[0]} = {a}$. Right whisker: ${f[4]} - {f[3]} = {b}$. ${max(a, b)} \\div {min(a, b)} = {n_(k)}$. The {'right' if r else 'left'} whisker is longer, so the skew is that way."),
             ("Хоёр сүүлийн уртыг тус тусад нь олоорой.", "Find the length of each whisker."), [eq(f"{k}*Min({f[1]}-{f[0]},{f[4]}-{f[3]})", f"Max({f[1]}-{f[0]},{f[4]}-{f[3]})"), f"{f[4]}-{f[3]} {'>' if r else '<'} {f[1]}-{f[0]}"], fig=boxplots([(None, *f)], x, st, ("Утга", "Value")))


@E.kind("reverse", 3, [(10, 50, 12, 18, 7), (5, 32, 6, 14, 4), (24, 40, 9, 20, 12)])
def _(a, r, w1, i, h):
    f = (a, a + w1, a + w1 + h, a + w1 + i, a + r)
    return P(f"Хайрцган диаграммын зүүн сүүл {W(a, 'abl')} эхэлж, урт нь ${w1}$. Хайрцгийн урт ${i}$, медиан хайрцгийн зүүн ирмэгээс ${h}$ нэгж зайтай. Далайц нь ${r}$. Таван тоон хураангуйг бичээрэй.",
             f"The left whisker of a box plot starts at ${a}$ and is ${w1}$ long. The box is ${i}$ long and the median is ${h}$ units from its left edge. The range is ${r}$. Write the five-number summary.",
             seq(f), [(seq([a, a + w1, a + w1 + h, a + w1 + h + i, a + r]), "wrong-idea", ("$Q_3$-ыг медианаас биш, хайрцгийн зүүн ирмэгээс тоолно.", "$Q_3$ is measured from the left edge of the box, not from the median.")), (seq([*f[:4], r]), "one-step-short", ("Далайц нь хамгийн их утга биш. Хамгийн бага утгыг нэмнэ.", "The range is not the greatest value. Add the least value.")), (seq([a, w1, w1 + h, w1 + i, a + r]), "wrong-idea", ("Уртыг эхлэх цэг дээр нь нэмнэ.", "The lengths are added to the starting point.")), (seq([a, a + w1, a + w1 + Q(i, 2), a + w1 + i, a + r]), "median-taken", ("Медиан хайрцгийн голд байгаа гэж үзжээ.", "The median was put in the middle of the box."))],
             (f"$Q_1 = {a} + {w1} = {f[1]}$, медиан ${f[1]} + {h} = {f[2]}$, $Q_3 = {f[1]} + {i} = {f[3]}$, хамгийн их утга ${a} + {r} = {f[4]}$.", f"$Q_1 = {a} + {w1} = {f[1]}$, median ${f[1]} + {h} = {f[2]}$, $Q_3 = {f[1]} + {i} = {f[3]}$, greatest value ${a} + {r} = {f[4]}$."),
             ("Тоон шулуун дээр зүүнээс баруун тийш алхаарай.", "Walk along the number line from left to right."), [eq(f"{f[4]}-{f[0]}", r), eq(f"{f[3]}-{f[1]}", i), eq(f"{f[1]}-{f[0]}", w1), eq(f"{f[2]}-{f[1]}", h)])


@E.kind("figure", 3, [((3, 6, 6, 8, 10, 13, 13, 16), 2, 11, (2, 17)), ((2, 5, 5, 7, 11, 11, 14), 3, 13, (1, 15)), ((4, 7, 7, 9, 13, 15, 15, 17), 1, 9, (3, 18))])
def _(xs, i, bad, x):
    f = five(xs)
    g = [*f[:i], bad, *f[i + 1:]]
    nm = [("хамгийн бага утга", "least value"), ("$Q_1$", "$Q_1$"), ("медиан", "median"), ("$Q_3$", "$Q_3$"), ("хамгийн их утга", "greatest value")]
    o = [j for j in (1, 2, 3) if j != i]
    t = lambda j, v: (f"{nm[j][0]}, {m(v)}", f"{nm[j][1]}, {m(v)}")
    return P(f"{lst(xs)} өгөгдлийн хайрцган диаграммыг зурахдаа таван тооны нэгийг буруу тэмдэглэжээ. Аль нь буруу вэ, зөв нь хэд вэ?", f"In the box plot of {lst(xs)} one of the five numbers is in the wrong place. Which one is it, and what should it be?",
             t(i, f[i]), [(t(i, bad), "one-step-short", ("Энэ нь зурагт байгаа буруу тоо.", "That is the wrong number from the picture.")), (t(o[0], f[o[0]]), "wrong-idea", ("Энэ тоо зурагт зөв байна.", "This number is right in the picture.")), (t(o[1], f[o[1]]), "wrong-idea", ("Энэ тоо зурагт зөв байна.", "This number is right in the picture."))],
             (f"Өгөгдлийн хураангуй {seq(f)}, зурагт {seq(g)}. {nm[i][0][0].upper() + nm[i][0][1:]} нь {m(bad)} биш, {m(f[i])} байх ёстой.", f"The data gives {seq(f)} but the picture shows {seq(g)}. The {nm[i][1]} should be {m(f[i])}, not {m(bad)}."),
             ("Таван тоог өөрөө олоод зурагтай тулгаарай.", "Work out the five numbers yourself and check them against the picture."), [eq([q1x(xs), mx(sorted(xs)), q3x(xs)][i - 1], f[i]), f"Ne({bad}, {f[i]})"], fig=boxplots([(None, *g)], x, 1, ("Утга", "Value")))


@E.kind("recall", 2, [((10, 20, 25, 35, 50), (5, 55), 5), ((2, 8, 12, 14, 20), (0, 22), 2), ((40, 60, 75, 80, 90), (35, 95), 5)])
def _(f, x, st):
    return P("Дундаж, медиан, далайц, КХД гэсэн дөрвөн хэмжигдэхүүний нэгийг нь энэ хайрцган диаграммаас олох боломжгүй. Аль нь вэ?", "One of these four cannot be found from this box plot: mean, median, range, IQR. Which one?",
             ("дундаж", "mean"), [(("медиан", "median"), "wrong-idea", ("Хайрцаг доторх шугам медианыг заана.", "The line inside the box shows the median.")), (("далайц", "range"), "wrong-idea", ("Сүүлүүдийн үзүүрээр далайцыг олно.", "The ends of the whiskers give the range.")), (("КХД", "IQR"), "wrong-idea", ("Хайрцгийн урт нь КХД.", "The length of the box is the IQR."))],
             (f"Медиан ${f[2]}$, далайц ${f[4] - f[0]}$, КХД ${f[3] - f[1]}$ гэж уншина. Дунджийг олоход бүх утга хэрэгтэй, диаграммд тэдгээр нь харагдахгүй.", f"We can read median ${f[2]}$, range ${f[4] - f[0]}$ and IQR ${f[3] - f[1]}$. The mean needs every value, and the plot does not show them."),
             ("Аль хэмжигдэхүүнд бүх утга хэрэгтэй вэ?", "Which of them needs every single value?"), None, fig=boxplots([(None, *f)], x, st, ("Утга", "Value")))


# --- F ---------------------------------------------------------------------
G_ = Part("F", 2, ("Онцгой утга ба хил", "Outliers and fences"),
          ("Доод квартилаас КХД-ын 1.5 дахиныг хасаж доод хилийг, дээд квартилд нэмж дээд хилийг олно. Хилээс цааш гарсан утга онцгой.", "Subtract 1.5 times the IQR from the lower quartile for the lower fence, and add it to the upper quartile for the upper fence. Values beyond a fence are outliers."),
          ("Онцгой утгыг дүрмээр илрүүлж, учрыг нь тайлбарлах.", "Find outliers by the rule and decide what they mean."),
          ("КХД, түүний 1.5 дахин, хоёр хил, шийдвэр гэсэн дарааллаар бодно.", "Go in order: IQR, 1.5 times it, the two fences, the decision."))


def fen(a, b):
    s = Q(3, 2) * (b - a)
    return a - s, b + s


def fx(a, b):
    return f"({a})-Rational(3,2)*(({b})-({a}))", f"({b})+Rational(3,2)*(({b})-({a}))"


@G_.kind("direct", 1, [(20, 30), (14, 22), (3, 9)])
def _(a, b):
    lo, hi = fen(a, b)
    i, md = b - a, Q(a + b, 2)
    return P(f"$Q_1 = {a}$, $Q_3 = {b}$. $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр онцгой утгын доод ба дээд хилийг олоорой.", f"$Q_1 = {a}$ and $Q_3 = {b}$. Use the $1.5 \\cdot (Q_3 - Q_1)$ rule to find the lower and upper outlier fences.",
             seq([lo, hi]), [(seq([a - i, b + i]), "no-1.5"), (seq([md - Q(3, 2) * i, md + Q(3, 2) * i]), "from-median"), (seq([b - Q(3, 2) * i, a + Q(3, 2) * i]), "from-wrong-q"), (seq([a, b]), "one-step-short", ("Эдгээр нь квартилууд.", "Those are the quartiles."))],
             (f"КХД нь ${i}$, $1.5 \\cdot {i} = {n_(Q(3, 2) * i)}$. Доод хил ${a} - {n_(Q(3, 2) * i)} = {n_(lo)}$, дээд хил ${b} + {n_(Q(3, 2) * i)} = {n_(hi)}$.", f"The IQR is ${i}$ and $1.5 \\cdot {i} = {n_(Q(3, 2) * i)}$. Lower fence: ${a} - {n_(Q(3, 2) * i)} = {n_(lo)}$. Upper fence: ${b} + {n_(Q(3, 2) * i)} = {n_(hi)}$."),
             ("Эхлээд КХД-ын $1.5$ дахиныг олоорой.", "First find $1.5$ times the IQR."), [eq(fx(a, b)[0], lo), eq(fx(a, b)[1], hi)])


RULE = ("$1.5 \\cdot (Q_3 - Q_1)$ дүрмээр", "By the $1.5 \\cdot (Q_3 - Q_1)$ rule")


@G_.kind("multi-step", 2, [((16, 30, 12, 15, 12, 10, 16, 13), 1), ((41, 38, 20, 44, 40, 46, 38, 44), 1), ((9, 25, 3, 5, 24, 8, 9, 5, 3, 6, 5, 9), 2)])
def _(xs, k):
    f = five(xs)
    lo, hi = fen(f[1], f[3])
    s = sorted(xs)
    out = [x for x in s if x < lo or x > hi]
    assert len(out) == k and not any(x in (lo, hi) for x in xs), (out, lo, hi)
    one = out[0] if out[0] < lo else s[0]
    return P(f"{RULE[0]} дараах өгөгдлийн онцгой утга бүрийг олоорой. {lst(xs)}", f"{RULE[1]}, find every outlier in the data. {lst(xs)}",
             seq(out), [(seq([s[0], s[-1]]), "wrong-idea", ("Хамгийн бага, хамгийн их утга заавал онцгой байдаггүй. Хилийг олоорой.", "The least and greatest values are not always outliers. Find the fences.")), (seq([hi]) if out[0] > hi else seq([lo]), "fence-not-value", ("Энэ нь хил. Өгөгдлийн утгыг бичнэ.", "That is a fence. Write a value from the data.")), (seq([s[-1] if out[0] < lo else s[0]]), "wrong-idea", ("Энэ утга хилийн дотор байна.", "This value is inside the fences.")), (seq(s[-3:]), "no-1.5"), (seq(s[-2:-1]), "wrong-idea", ("Онцгой утга бүрийг бичээгүй эсвэл буруу утга бичжээ.", "An outlier is missing or a wrong value was written."))],
             (f"$Q_1 = {n_(f[1])}$, $Q_3 = {n_(f[3])}$. Хил: ${n_(f[1])} - {n_(Q(3, 2) * (f[3] - f[1]))} = {n_(lo)}$ ба ${n_(f[3])} + {n_(Q(3, 2) * (f[3] - f[1]))} = {n_(hi)}$. Хилээс цааш гарсан нь {seq(out)}.", f"$Q_1 = {n_(f[1])}$ and $Q_3 = {n_(f[3])}$. Fences: ${n_(f[1])} - {n_(Q(3, 2) * (f[3] - f[1]))} = {n_(lo)}$ and ${n_(f[3])} + {n_(Q(3, 2) * (f[3] - f[1]))} = {n_(hi)}$. Beyond them: {seq(out)}."),
             ("Эрэмбэлж, квартилуудыг олоод хилээ тогтоогоорой.", "Order the data, find the quartiles, then the fences."), [eq(q1x(xs), f[1]), eq(q3x(xs), f[3]), *[f"({x} < {fx(f[1], f[3])[0]}) | ({x} > {fx(f[1], f[3])[1]})" for x in out], *[f"({x} >= {fx(f[1], f[3])[0]}) & ({x} <= {fx(f[1], f[3])[1]})" for x in s if x not in out]])


@G_.kind("figure", 2, [((10, 20, 25, 30, 50), (5, 55), 5), ((6, 14, 16, 22, 32), (4, 34), 2), ((10, 45, 50, 65, 90), (5, 95), 5)])
def _(f, x, st):
    lo, hi = fen(f[1], f[3])
    out = [v for v in (f[0], f[4]) if v < lo or v > hi]
    no = ("байхгүй", "none")
    ans = m(out[0]) if out else no
    rest = [v for v in (f[0], f[4]) if v not in out]
    return P(f"Энэ хайрцган диаграммын сүүлүүдийг хамгийн бага ба хамгийн их утга хүртэл зурсан. {RULE[0]} эдгээр хоёр утгын аль нь онцгой вэ? Аль нь ч биш бол «байхгүй» гэж бичээрэй.",
             f"The whiskers of this box plot were drawn all the way to the least and greatest values. {RULE[1]}, which of those two values is an outlier? If neither is, write “none”.",
             ans, [*[(m(v), "wrong-idea", ("Энэ утга хилийн дотор байна.", "This value is inside the fences.")) for v in rest], *([(no, "wrong-idea", ("Хилийг олоод дахин шалгаарай.", "Find the fences and check again."))] if out else []), (seq([f[0], f[4]]), "wrong-idea", ("Хил тус бүрийг тусад нь шалгаарай.", "Check each fence separately.")), (m(hi), "fence-not-value", ("Энэ нь хил, өгөгдлийн утга биш.", "That is a fence, not a data value."))],
             (f"$Q_1 = {f[1]}$, $Q_3 = {f[3]}$, хил нь {m(lo)} ба {m(hi)}. " + (f"{m(out[0])} хилээс цааш байна." if out else f"${f[0]}$ ба ${f[4]}$ хоёулаа хилийн дотор байна."), f"$Q_1 = {f[1]}$ and $Q_3 = {f[3]}$, so the fences are {m(lo)} and {m(hi)}. " + (f"{m(out[0])} is beyond a fence." if out else f"Both ${f[0]}$ and ${f[4]}$ are inside.")),
             ("Хайрцгийн уртаас хилийг олоорой.", "Use the length of the box to find the fences."), [f"({v} < {fx(f[1], f[3])[0]}) | ({v} > {fx(f[1], f[3])[1]})" for v in out] + [f"({v} >= {fx(f[1], f[3])[0]}) & ({v} <= {fx(f[1], f[3])[1]})" for v in rest], fig=boxplots([(None, *f)], x, st, ("Утга", "Value")))


@G_.kind("reverse", 3, [("u", 29, 44), ("l", 40, 22), ("u", 50, 83)])
def _(side, q, h):
    i = Q(abs(h - q) * 2, 3)
    v = q - i if side == "u" else q + i
    A_, B_ = ("Q_3", "Q_1") if side == "u" else ("Q_1", "Q_3")
    nm = ("дээд", "upper") if side == "u" else ("доод", "lower")
    s = 1 if side == "u" else -1
    return P(f"${A_} = {q}$ бөгөөд онцгой утгын {nm[0]} хил ${h}$ байв. Хилийг $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр олсон бол ${B_}$ хэд вэ?", f"${A_} = {q}$ and the {nm[1]} outlier fence is ${h}$. The fence was found with the $1.5 \\cdot (Q_3 - Q_1)$ rule. What is ${B_}$?",
             m(v), ws((i, "one-step-short", (f"Энэ нь $Q_3 - Q_1$. Үүнээс ${B_}$-{sfx(B_)}г олно.", f"That is $Q_3 - Q_1$. Use it to find ${B_}$.")), (q - s * abs(h - q), "no-1.5", (f"Хил ба квартилын зай нь КХД-ын $1.5$ дахин.", "The distance from the quartile to the fence is $1.5$ times the IQR.")), (q + s * i, "wrong-idea", (f"${B_}$ нь ${A_}$-{sfx(A_)}н нөгөө талд байна.", f"${B_}$ is on the other side of ${A_}$.")), (v + 1, "arith")),
             (f"Хил хүртэлх зай ${max(h, q)} - {min(h, q)} = {abs(h - q)}$, КХД ${abs(h - q)} \\div 1.5 = {n_(i)}$. ${B_} = {q} {'-' if s > 0 else '+'} {n_(i)} = {n_(v)}$.", f"The distance to the fence is ${max(h, q)} - {min(h, q)} = {abs(h - q)}$, so the IQR is ${abs(h - q)} \\div 1.5 = {n_(i)}$. ${B_} = {q} {'-' if s > 0 else '+'} {n_(i)} = {n_(v)}$."),
             ("Квартилаас хил хүртэлх зай КХД-ын хэд дахин вэ?", "How many IQRs is it from the quartile to the fence?"), [eq(fx(v, q)[1] if s > 0 else fx(q, v)[0], h)])


@G_.kind("multi-step", 3, [((11, 12, 14, 14, 16, 17, 19, 20, 20, 27, 33), 1), ((2, 18, 24, 24, 26, 27, 29, 30, 30, 33, 35), -1), ((50, 52, 55, 55, 57, 58, 60, 61, 62, 62, 68, 85), 1)])
def _(xs, side):
    f = five(xs)
    lo, hi = fen(f[1], f[3])
    ins = [x for x in xs if lo <= x <= hi]
    out = [x for x in xs if x not in ins]
    v = ins[-1] if side > 0 else ins[0]
    h = hi if side > 0 else lo
    end = xs[-1] if side > 0 else xs[0]
    assert end in out, (xs, lo, hi)
    nm = ("баруун", "right") if side > 0 else ("зүүн", "left")
    nx = ins[-2] if side > 0 else ins[1]
    return P(f"{lst(xs)} өгөгдлийн хайрцган диаграммд онцгой утгыг тусдаа цэгээр тэмдэглэнэ. {RULE[0]} хилийг олоорой. {nm[0].capitalize()} сүүл аль тоо дээр дуусах вэ?",
             f"In a box plot of {lst(xs)} the outliers are drawn as separate dots. Find the fences by the $1.5 \\cdot (Q_3 - Q_1)$ rule. At which number does the {nm[1]} whisker end?",
             m(v), ws((h, "fence-not-value"), (end, "outlier-kept"), (f[3] if side > 0 else f[1], "wrong-idea", ("Энэ нь хайрцгийн ирмэг.", "That is the edge of the box.")), (nx, "arith"), (f[2], "median-taken")),
             (f"$Q_1 = {n_(f[1])}$, $Q_3 = {n_(f[3])}$, {'дээд' if side > 0 else 'доод'} хил {m(h)}. {m(end)} онцгой утга. Хилийн доторх хамгийн {'их' if side > 0 else 'бага'} утга {m(v)}, сүүл тэнд дуусна.", f"$Q_1 = {n_(f[1])}$ and $Q_3 = {n_(f[3])}$, so the {'upper' if side > 0 else 'lower'} fence is {m(h)}. {m(end)} is an outlier. The {'greatest' if side > 0 else 'least'} value inside the fence is {m(v)}, and the whisker ends there."),
             ("Сүүл хил дээр биш, өгөгдлийн утга дээр дуусна.", "A whisker ends at a data value, not at the fence."), [eq(q1x(xs), f[1]), eq(q3x(xs), f[3]), f"{v} {'<=' if side > 0 else '>='} {fx(f[1], f[3])[side > 0]}", f"{(sorted(out)[0] if side > 0 else out[-1])} {'>' if side > 0 else '<'} {fx(f[1], f[3])[side > 0]}"])


@G_.kind("figure", 2, [((12, 20, 24, 28, 36), (44, 48), (8, 52), 4), ((30, 36, 40, 42, 48), (10, 14, 22), (6, 52), 2), ((15, 25, 30, 35, 45), (5, 55), (0, 60), 5)])
def _(f, outs, x, st):
    lo, hi = fen(f[1], f[3])
    assert all(o < lo or o > hi for o in outs) and lo <= f[0] and f[4] <= hi, (lo, hi)
    a, b = min(f[0], *outs), max(f[4], *outs)
    r = b - a
    return P("Хайрцган диаграммд онцгой утгыг тусдаа цэгээр тэмдэглэв. Бүх өгөгдлийн далайц хэд вэ?", "In this box plot the outliers are separate dots. What is the range of all the data?",
             m(r), ws((f[4] - f[0], "outlier-kept", ("Онцгой утгууд ч өгөгдлийн нэг хэсэг. Тэдгээрийг орхижээ.", "The outliers are part of the data too. They were left out.")), (f[3] - f[1], "wrong-idea", ("Энэ нь КХД.", "That is the IQR.")), (b, "arith", ("Хамгийн бага утгыг хасаагүй байна.", "The least value was not subtracted.")), (r + st, "arith"), (r - st, "arith")),
             (f"Хамгийн бага утга ${a}$, хамгийн их утга ${b}$. Онцгой утгыг оруулж тооцно: ${b} - {a} = {r}$.", f"The least value is ${a}$ and the greatest is ${b}$. The outliers count: ${b} - {a} = {r}$."),
             ("Тусдаа цэгүүд ч өгөгдлийн утга.", "The separate dots are data values too."), [eq(f"Max({b},{f[4]})-Min({a},{f[0]})", r), *[f"({o} < {fx(f[1], f[3])[0]}) | ({o} > {fx(f[1], f[3])[1]})" for o in outs]], fig=fenced(*f, outs, x, st, ("Утга", "Value")))


@G_.kind("modelling", 3, [((158, 170, "1.62", 155, 166, 160, 167), 162, ("Сурагчдын өндрийг сантиметрээр", "The heights of some pupils were written in centimetres"), ("метрээр", "metres")), ((150, 164, 145, 171, "0.158", 166, 154), 158, ("Алимнуудын жинг граммаар", "The masses of some apples were written in grams"), ("килограммаар", "kilograms")), ((820, 760, 900, 850, "0.83", 700, 810), 830, ("Сурагчдын гэрээс сургууль хүртэлх зайг метрээр", "The distances from home to school were written in metres"), ("километрээр", "kilometres"))])
def _(xs, x, s, u):
    fixed = sorted(x if isinstance(v, str) else v for v in xs)
    rest = sorted(v for v in xs if not isinstance(v, str))
    bad = [v for v in xs if isinstance(v, str)][0]
    v = med(fixed)
    show = ", ".join(f"${a}$" for a in xs)
    k = Q(x) / Q(bad)
    wrongmed = sorted([Q(bad), *rest])[3]
    raw = xs[3] if not isinstance(xs[3], str) else x
    assert wrongmed != v
    return P(f"{s[0]} бичжээ: {show}. Нэг утгыг андуурч {u[0]} бичсэн байна. Алдааг засаад медианыг олоорой.", f"{s[1]}: {show}. One value was written in {u[1]} by mistake. Correct it and find the median.",
             m(v), ws((wrongmed, "one-step-short", ("Алдаатай утгыг засаагүй байна.", "The wrong value was not corrected.")), (med(rest), "wrong-idea", ("Утгыг устгахгүй, засна.", "The value should be corrected, not removed.")), (raw, "unsorted"), (fixed[4], "arith"), (fixed[2], "arith")),
             (f"${bad}$ бусдаас хэт бага. Нэгжийг шилжүүлбэл ${bad} \\cdot {k} = {x}$. Эрэмбэлбэл {seq(fixed)}, голынх нь {m(v)}.", f"${bad}$ is far below the rest. Changing the unit gives ${bad} \\cdot {k} = {x}$. In order: {seq(fixed)}, and the middle one is {m(v)}."),
             ("Аль утга бусдаасаа илт өөр байна вэ? Нэгжийг нь шилжүүлээрэй.", "Which value is clearly different? Change its unit."), [eq(f"Rational('{bad}')*{k}", x), eq(mx(fixed), v)])


# --- G ---------------------------------------------------------------------
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолт бүрд нэг алдаа бий. Алдааг олоод зөв хариуг бичнэ.", "Each solution has one mistake. Find it and write the right answer."),
         ("Тархалтын бодлогод түгээмэл гардаг алдааг таньж засах.", "Recognise and correct the common mistakes about distributions."),
         ("Алхам бүрийг өөрөө хийгээд, аль нь зөрж байгааг харна.", "Do each step yourself and see where it differs."))


@G.kind("find-the-mistake", 1, [((7, 3, 11, 9, 14, 5, 16, 12), ("Бат", "Bat")), ((20, 8, 15, 12, 6, 18, 9, 25), ("Сараа", "Saraa")), ((31, 26, 40, 22, 35, 28, 44, 37), ("Тэмүүлэн", "Temuulen"))])
def _(xs, w):
    f = five(xs, loose=True)
    raw = Q(xs[1] + xs[2], 2)
    s = sorted(xs)
    assert med(sorted(xs[:4])) != f[1], "ordering only the first four must not give the key"
    return P(f"{w[0]} {lst(xs)} өгөгдлийн доод хагасыг {seq(xs[:4])} гэж аваад $Q_1 = \\frac{{{xs[1]} + {xs[2]}}}{{2}} = {n_(raw)}$ гэж бичив. {HM[0]} Зөв $Q_1$ хэд вэ?",
             f"For the data {lst(xs)}, {w[1]} took {seq(xs[:4])} as the lower half and wrote $Q_1 = \\frac{{{xs[1]} + {xs[2]}}}{{2}} = {n_(raw)}$. {HM[1]} What is the right $Q_1$?",
             m(f[1]), ws((med(sorted(xs[:4])), "unsorted", ("Зөвхөн эхний дөрвөн тоог эрэмбэлжээ. Бүх өгөгдлийг эрэмбэлнэ.", "Only the first four numbers were ordered. Order all the data.")), (f[3], "wrong-idea", ("Энэ нь $Q_3$.", "That is $Q_3$.")), (s[1], "one-middle"), (f[2], "median-taken"), (s[2], "one-middle")),
             (f"Өгөгдлийг эрэмбэлээгүй нь алдаа. Эрэмбэлбэл {seq(s)}, доод хагас {seq(s[:4])}, $Q_1 = \\frac{{{s[1]} + {s[2]}}}{{2}} = {n_(f[1])}$.", f"The data was not put in order. In order it is {seq(s)}, the lower half is {seq(s[:4])} and $Q_1 = \\frac{{{s[1]} + {s[2]}}}{{2}} = {n_(f[1])}$."),
             ("Доод хагас нь хамгийн бага дөрвөн утга.", "The lower half is the four least values."), [eq(q1x(xs), f[1]), f"Ne({raw}, {f[1]})"])


@G.kind("find-the-mistake", 1, [((7, 10, 6, 3, 2, 1), "r"), ((1, 1, 3, 4, 9, 7), "l"), ((8, 9, 4, 2, 1, 1), "r")])
def _(cs, s):
    r = s == "r"
    side = ("зүүн", "left") if r else ("баруун", "right")
    a, b = SHAPES[s], SHAPES["l" if r else "r"]
    return P(f"«Ихэнх утга {side[0]} талд овоорсон тул гистограмм {side[0]} тийш хазайсан» гэж Ану хэлэв. Алдааг засаж, хэлбэрийг зөв нэрлээрэй.", f"Anu says: “Most values are piled up on the {side[1]}, so the histogram is {side[1]}-skewed.” Correct her mistake and name the shape.",
             a, [(b, "peak-names"), (SHAPES["s"], "wrong-shape"), (SHAPES["b"], "wrong-shape")],
             (f"Хазайлтыг овоорсон талаар биш, урт сүүлээр нь нэрлэнэ. Сүүл нь {'баруун' if r else 'зүүн'} талд байна.", f"The long tail names the skew, not the pile. The tail is on the {'right' if r else 'left'}."),
             ("Урт сүүл аль талд байна вэ?", "On which side is the long tail?"), [f"{cx(cs[:2])} {'>' if r else '<'} {cx(cs[-2:])}", f"{cs[1]} > {cs[-1]}" if r else f"{cs[-2]} > {cs[0]}"],
             fig=hist(0, 5, cs, ("Утга", "Value"), ("Давтамж", "Frequency")))


@G.kind("find-the-mistake", 2, [((40, 60, 65, 70, 75), 48, (35, 80), ("Зүүн", "left"), ("баруун", "right")), ((10, 15, 20, 30, 60), 80, (5, 65), ("Баруун", "right"), ("зүүн", "left")), ((20, 25, 40, 50, 85), 36, (15, 90), ("Баруун", "right"), ("зүүн", "left"))])
def _(f, n, x, a, b):
    v = Q(n, 4)
    A_, B_ = (f[1] - f[0], f[4] - f[3]) if a[1] == "left" else (f[4] - f[3], f[1] - f[0])
    k = Q(A_, B_)
    return P(f"Диаграммд тоглолт үзсэн ${n}$ хүний насыг үзүүлэв. Дорж: «{a[0]} сүүл {b[0]} сүүлээс ${n_(k)}$ дахин урт тул тэнд ${n_(k)}$ дахин олон хүн байна». Алдааг засаарай. {a[0]} сүүлд ойролцоогоор хэдэн хүн байна вэ?",
             f"The plot shows the ages of ${n}$ people at a concert. Dorj says: “The {a[1]} whisker is ${n_(k)}$ times as long as the {b[1]} one, so it holds ${n_(k)}$ times as many people.” Correct his mistake. About how many people are in the {a[1]} whisker?",
             m(v), ws((v * k, "long-is-many"), (Q(n, 2), "wrong-idea", ("Нэг сүүл хагас биш, дөрөвний нэгийг агуулна.", "A whisker holds a quarter, not a half.")), (A_, "wrong-idea", ("Энэ нь сүүлийн урт, хүний тоо биш.", "That is the length of the whisker, not a number of people.")), (n - v, "the-rest"), (v + 1, "arith")),
             (f"Урт сүүл нь наснууд илүү тархсан гэсэн үг. Сүүл бүрд дөрөвний нэг нь оршино: ${n} \\div 4 = {v}$.", f"A long whisker means the ages are more spread out. Each whisker holds a quarter: ${n} \\div 4 = {v}$."),
             ("Дөрвөн хэсэг бүрд өгөгдлийн ямар хэсэг оршдог вэ?", "What part of the data is in each of the four sections?"), [eq(f"4*{v}", n), eq(f"{k}*{B_}", A_)], fig=boxplots([(None, *f)], x, 5, ("Нас", "Age")))


@G.kind("find-the-mistake", 2, [(20, 26, 30, "u"), (40, 46, 56, "l"), (12, 18, 20, "u")])
def _(a, md, b, side):
    lo, hi = fen(a, b)
    s = Q(3, 2) * (b - a)
    up = side == "u"
    v, bad, q, op = (hi, md + s, b, "+") if up else (lo, md - s, a, "-")
    nm = ("дээд", "upper") if up else ("доод", "lower")
    return P(f"$Q_1 = {a}$, медиан ${md}$, $Q_3 = {b}$. Болд онцгой утгын {nm[0]} хилийг ${md} {op} 1.5 \\cdot {b - a} = {n_(bad)}$ гэж олов. Алдааг засаж, зөв хилийг олоорой.", f"$Q_1 = {a}$, the median is ${md}$ and $Q_3 = {b}$. Bold found the {nm[1]} outlier fence as ${md} {op} 1.5 \\cdot {b - a} = {n_(bad)}$. Correct his mistake and find the right fence.",
             m(v), ws((q + (b - a) * (1 if up else -1), "no-1.5"), (a + s if up else b - s, "from-wrong-q"), (lo if up else hi, "wrong-idea", ("Энэ нь нөгөө хил.", "That is the other fence.")), (s, "one-step-short", ("Үүнийг квартил дээр нэмэх эсвэл хасах үлджээ.", "This still has to be added to or taken from a quartile."))),
             (f"Хилийг медианаас биш, $Q_{3 if up else 1}$-{'аас' if up else 'ээс'} тоолно: ${q} {op} 1.5 \\cdot {b - a} = {n_(v)}$.", f"The fence is measured from $Q_{3 if up else 1}$, not from the median: ${q} {op} 1.5 \\cdot {b - a} = {n_(v)}$."),
             (f"{nm[0].capitalize()} хилийг аль тооноос эхэлж тоолох вэ?", f"From which number is the {nm[1]} fence measured?"), [eq(fx(a, b)[up], v), f"Ne({bad}, {v})"])


@G.kind("find-the-mistake", 2, [((2, 4, 9, 7, 3), 10, 2), ((8, 7, 5, 3, 2), 5, 2), ((1, 3, 5, 8, 3), 20, 3)])
def _(cs, w, k):
    n, a = sum(cs), sum(cs[:k])
    v, bad = Q(100 * a, n), Q(100 * k, len(cs))
    return P(f"Гистограммд ажилтнуудын замд зарцуулсан минутыг үзүүлэв. Нараа: «Таван баганын ${k}$ нь {W(k * w, 'gen')} зүүн талд байгаа тул ажилтнуудын ${n_(bad)}\\%$ нь ${k * w}$ минутаас бага зарцуулсан». Алдааг засаж, зөв хувийг олоорой. {EDGE[0]}",
             f"The histogram shows how many minutes some workers travel. Naraa says: “${k}$ of the five bars are to the left of ${k * w}$, so ${n_(bad)}\\%$ of the workers travel less than ${k * w}$ minutes.” Correct her mistake and find the right percent. {EDGE[1]}",
             pc(v), ws((100 - v, "the-rest"), (a, "not-percent"), (Q(100 * cs[k - 1], n), "one-step-short", ("Зөвхөн нэг интервалыг авчээ.", "Only one interval was used.")), (v + 10, "arith"), (v - 10, "arith"), f=pc),
             (f"Баганыг биш, баганад байгаа хүнийг тоолно: ${' + '.join(map(str, cs[:k]))} = {a}$, нийт ${n}$. $\\frac{{{a}}}{{{n}}} = {n_(v)}\\%$.", f"Count the people in the bars, not the bars: ${' + '.join(map(str, cs[:k]))} = {a}$ out of ${n}$. $\\frac{{{a}}}{{{n}}} = {n_(v)}\\%$."),
             ("Баганын өндөр юуг илэрхийлдэг вэ?", "What does the height of a bar tell you?"), [eq(f"100*{cx(cs[:k])}/{cx(cs)}", v), f"Ne({bad}, {v})"],
             fig=hist(0, w, cs, ("Минут", "Minutes"), ("Ажилтны тоо", "Workers")))


@G.kind("find-the-mistake", 3, [((12, 14, 15, 17, 18, 62),), ((20, 21, 23, 26, 100),), ((3, 41, 43, 44, 45, 46, 51),)])
def _(xs):
    f = max(xs, key=lambda x: abs(x - med(xs)))
    rest = [x for x in xs if x != f]
    T, n = sum(rest), len(xs)
    bad, v = Q(T, n), Q(T, n - 1)
    return P(f"{lst(xs)} өгөгдлийн {W(f, 'acc')} бичгийн алдаа гэж үзээд хасав. Үлдсэн утгуудын дунджийг Оюу ${T} \\div {n}$ гэж бодов. Алдааг засаж, зөв дунджийг олоорой.", f"In the data {lst(xs)}, the value ${f}$ is a typing mistake and is removed. Oyu works out the mean of the rest as ${T} \\div {n}$. Correct her mistake and find the right mean.",
             m(v), ws((Q(sum(xs), n), "outlier-kept", (f"{W(f, 'acc')} хасаагүй байна.", f"The ${f}$ was not removed.")), (Q(sum(xs), n - 1), "outlier-kept", (f"Нийлбэрээс {W(f, 'acc')} хасаагүй байна.", f"The ${f}$ is still in the sum.")), (med(rest), "median-taken", ("Энэ нь медиан.", "That is the median.")), (v + 1, "arith"), (v - 1, "arith")),
             (f"Нэг утгыг хассан тул ${n - 1}$ утга үлдэнэ: ${T} \\div {n - 1} = {n_(v)}$.", f"One value was removed, so ${n - 1}$ values are left: ${T} \\div {n - 1} = {n_(v)}$."),
             ("Хассаны дараа хэдэн утга үлдсэн бэ?", "How many values are left?"), [eq(f"({cx(xs)}-{f})/({n}-1)", v)])


# --- H ---------------------------------------------------------------------
H = Part("H", 3, ("Хоёр тархалтыг харьцуулах", "Comparing two distributions"),
         ("Нэг тэнхлэг дээр төвийг медианаар, тархалтыг КХД-аар харьцуулна. КХД бага бол голын хагас илүү тогтвортой.", "On one scale, compare the centres by the medians and the spreads by the IQRs. A smaller IQR means a steadier middle half."),
         ("Хоёр бүлгийг медиан, КХД, хэлбэрээр харьцуулж, тоогоор үндэслэн шийдвэр гаргах.", "Compare two groups by median, IQR and shape, and give numbers for the decision."),
         ("Ижил нэгж, ижил тэнхлэг дээр байгаа эсэхийг шалгаад төв, тархалт, хэлбэрийг дарааллаар нь харна.", "Check that the units and the scale are the same, then look at centre, spread and shape in turn."))


def two(f, g, x, st, xl):
    return boxplots([("A", *f), ("B", *g)], x, st, xl)


@H.kind("figure", 1, [((50, 60, 70, 80, 90), (55, 65, 75, 80, 95), (45, 100), 5), ((20, 30, 35, 40, 60), (15, 20, 40, 45, 50), (10, 65), 5), ((8, 12, 18, 24, 26), (4, 14, 16, 20, 30), (2, 32), 2)])
def _(f, g, x, st):
    i, j = f[3] - f[1], g[3] - g[1]
    L, v, o, u = ("A", i, "B", j) if i < j else ("B", j, "A", i)
    R_ = (f if L == "A" else g)
    t = lambda a, b: f"${a},\\ {b}$"
    return P("Диаграммд $A$, $B$ ангийн оноог үзүүлэв. КХД багатай анги илүү тогтвортой гэж үзвэл аль анги илүү тогтвортой вэ? КХД-ыг нь хамт бичээрэй.", "The plots show the scores of classes $A$ and $B$. The class with the smaller IQR is called steadier. Which class is steadier? Give its IQR too.",
             t(L, v), [(t(o, u), "wrong-idea", ("КХД их бол оноо илүү тархсан.", "A larger IQR means the scores are more spread out.")), (t(L, R_[4] - R_[0]), "whole-range"), (t(o, v), "wrong-group"), (t(L, u), "wrong-group")],
             (f"$A$: ${f[3]} - {f[1]} = {i}$. $B$: ${g[3]} - {g[1]} = {j}$. ${v} < {u}$ тул ${L}$ илүү тогтвортой.", f"$A$: ${f[3]} - {f[1]} = {i}$. $B$: ${g[3]} - {g[1]} = {j}$. ${v} < {u}$, so ${L}$ is steadier."),
             ("Хайрцгуудын уртыг харьцуулаарай.", "Compare the lengths of the boxes."), [eq(f"Min({f[3]}-{f[1]},{g[3]}-{g[1]})", v), f"Ne({i}, {j})"], fig=two(f, g, x, st, ("Оноо", "Score")))


@H.kind("figure", 2, [((30, 45, 55, 60, 80), (40, 60, 70, 80, 95), 75), ((20, 40, 65, 75, 90), (35, 50, 70, 85, 100), 50), ((25, 50, 60, 80, 95), (20, 35, 50, 65, 85), 25)])
def _(f, g, v):
    md = f[2]
    k = next(i for i in (1, 2, 3) if g[i] > md)
    assert v == 100 - 25 * k and g[k - 1] < md
    return P("$A$, $B$ ангийн оноог диаграммд үзүүлэв. $B$ ангийн хамгийн багадаа хэдэн хувь нь $A$ ангийн медианаас өндөр оноо авсан гэж итгэлтэй хэлж болох вэ? Нэг хэсгийг $25\\%$ гэж үзнэ.", "The plots show the scores of classes $A$ and $B$. At least what percent of class $B$ surely scored above the median of class $A$? Count each section as $25\\%$.",
             pc(v), ws((100 - v, "the-rest"), (50 if v != 50 else 75, "wrong-idea", ("$B$-ийн медианыг биш, $A$-ийн медианыг $B$-ийн диаграммтай харьцуулна.", "Compare the median of $A$ with the plot of $B$.")), (100, "wrong-idea", ("$B$ ангийн зарим сурагч $A$-ийн медианаас доогуур оноо авсан.", "Some pupils of $B$ scored below the median of $A$.")), (25 if v != 25 else 50, "arith"), (v + 10, "arith"), f=pc),
             (f"$A$-ийн медиан ${md}$. $B$-ийн {['', '$Q_1$', 'медиан', '$Q_3$'][k]} нь ${g[k]} > {md}$ тул түүнээс баруун талын ${4 - k}$ хэсэг бүхэлдээ өндөр: ${v}\\%$.", f"The median of $A$ is ${md}$. For $B$, {['', '$Q_1$', 'the median', '$Q_3$'][k]} is ${g[k]} > {md}$, so the ${4 - k}$ section{'s' if k < 3 else ''} to its right {'are' if k < 3 else 'is'} all higher: ${v}\\%$."),
             ("$A$-ийн медианаас $B$-ийн диаграмм руу босоо шугам татаж үзээрэй.", "Draw a vertical line from the median of $A$ to the plot of $B$."), [f"{g[k]} > {md}", f"{g[k - 1]} < {md}", eq(f"(4-{k})*25", v)], fig=two(f, g, (15, 105), 5, ("Оноо", "Score")))


@H.kind("modelling", 2, [((18, 22, 25, 30, 48), (24, 26, 28, 33, 36), 30), ((30, 38, 42, 52, 60), (35, 40, 44, 48, 75), 50), ((10, 14, 20, 27, 31), (15, 18, 21, 24, 45), 25)])
def _(f, g, t):
    a, b = f[3] <= t, g[3] <= t
    assert a != b
    L, F_, G2 = ("A", f, g) if a else ("B", g, f)
    o = "B" if a else "A"
    hd = lambda k: table([("Зам", "Route")[k], ("Бага", "Least")[k], "$Q_1$", ("Медиан", "Median")[k], "$Q_3$", ("Их", "Greatest")[k]], [["$A$", *map(m, f)], ["$B$", *map(m, g)]])
    q = lambda a, b: f"${a},\\ {b}$"
    return P(f"Хичээлдээ явах хоёр замын хугацааг олон өдөр хэмжиж, минутаар нэгтгэв. Танд ${t}$ минут байна. Өдрүүдийн дор хаяж дөрөвний гуравт нь цагтаа амжих замыг олоод, $Q_3$-ыг нь хамт бичээрэй.{hd(0)}",
             f"The times of two routes to school were measured on many days, in minutes. You have ${t}$ minutes. Find the route that gets you there in time on at least three quarters of the days, and give its $Q_3$.{hd(1)}",
             q(L, F_[3]), [(q(o, G2[3]), "wrong-idea", (f"Энэ замын $Q_3$ нь {W(t, 'abl')} их.", f"The $Q_3$ of this route is more than ${t}$.")), (q(L, F_[2]), "median-taken", ("Энэ нь медиан. Зөвхөн өдрүүдийн хагасыг баталгаажуулна.", "That is the median. It speaks for only half of the days.")), (q(o, G2[2]), "median-taken", ("Медиан зөвхөн өдрүүдийн хагасыг баталгаажуулна.", "The median speaks for only half of the days.")), (q(L, F_[4]), "whole-range", ("Энэ нь хамгийн их утга.", "That is the greatest value."))],
             (f"Өдрүүдийн дөрөвний гуравт хугацаа $Q_3$-аас хэтрэхгүй. ${L}$: $Q_3 = {F_[3]}$, ${F_[3]} \\le {t}$. ${o}$: $Q_3 = {G2[3]}$, ${G2[3]} > {t}$.", f"On three quarters of the days the time is not more than $Q_3$. ${L}$: $Q_3 = {F_[3]}$ and ${F_[3]} \\le {t}$. ${o}$: $Q_3 = {G2[3]}$ and ${G2[3]} > {t}$."),
             ("Утгуудын дөрөвний гурав нь аль тооноос хэтрэхгүй вэ?", "Which number is not exceeded by three quarters of the values?"), [f"{F_[3]} <= {t}", f"{G2[3]} > {t}"])


@H.kind("compare", 2, [((2, 5, 6, 7), (6, 12, 14, 8)), ((4, 8, 5, 3), (3, 8, 8, 6)), ((1, 7, 8, 9), (10, 14, 15, 11))])
def _(a, b):
    n, k = sum(a), sum(b)
    p, q = Q(100 * a[3], n), Q(100 * b[3], k)
    L, v, o, u = ("A", p, "B", q) if p > q else ("B", q, "A", p)
    t = lambda x, y: f"${x},\\ {n_(y)}\\%$"
    more = ("Сурагчийн тоо олон байх нь хувь нь өндөр гэсэн үг биш.", "More pupils does not mean a higher percent.") if (b[3] > a[3]) == (o == "B") else ("Энэ бол хоёр хувийн бага нь. Өндөр хувийг асуусан.", "That is the lower of the two percents. The question asks for the higher one.")
    tb = lambda j: table([("Оноо", "Score")[j], *[f"${iv(s, s + 10)}$" for s in (0, 10, 20, 30)]], [[("$A$ анги", "Class $A$")[j], *map(m, a)], [("$B$ анги", "Class $B$")[j], *map(m, b)]])
    return P(f"Хүснэгтэд хоёр ангийн сурагчдын тоог оноогоор нь бүлэглэв. $30$ ба түүнээс дээш оноо авсан сурагчийн эзлэх хувь аль ангид өндөр вэ? Хувийг нь хамт бичээрэй.{tb(0)}", f"The table groups the pupils of two classes by score. In which class is the percent of pupils with $30$ or more higher? Give that percent too.{tb(1)}",
             t(L, v), [(t(o, u), "wrong-idea", more), (t(o, v), "wrong-group"), (t(L, u), "wrong-group"), (t(L, 100 - v), "the-rest")],
             (f"$A$: $\\frac{{{a[3]}}}{{{n}}} = {n_(p)}\\%$. $B$: $\\frac{{{b[3]}}}{{{k}}} = {n_(q)}\\%$. ${L}$ ангид өндөр.", f"$A$: $\\frac{{{a[3]}}}{{{n}}} = {n_(p)}\\%$. $B$: $\\frac{{{b[3]}}}{{{k}}} = {n_(q)}\\%$. It is higher in class ${L}$."),
             ("Хоёр ангийн сурагчдын нийт тоо ижил үү?", "Do the two classes have the same number of pupils?"), [eq(f"Max(Rational({100 * a[3]},{n}), Rational({100 * b[3]},{k}))", v), eq(cx(a), n), eq(cx(b), k)])


@H.kind("figure", 2, [((10, 20, 30, 45, 60), (15, 35, 50, 55, 70), (5, 75), 5), ((6, 12, 16, 22, 28), (2, 8, 10, 14, 24), (0, 30), 2), ((30, 50, 60, 75, 90), (20, 40, 45, 65, 80), (15, 95), 5)])
def _(f, g, x, st):
    a, b = max(f[1], g[1]), min(f[3], g[3])
    I = lambda u, v: (f"{W(u, 'abl')} {m(v)} хүртэл", f"from {m(u)} to {m(v)}")
    c, d = max(f[0], g[0]), min(f[4], g[4])
    return P("$A$, $B$ хоёр бүлгийн голын хагасууд тоон шулууны аль хэсэгт давхцаж байна вэ? Хоёр захын тоог бичээрэй.", "On which part of the number line do the middle halves of groups $A$ and $B$ overlap? Give its two ends.",
             I(a, b), [(I(min(f[1], g[1]), max(f[3], g[3])), "wrong-idea", ("Хоёр хайрцгийг нийлүүлжээ. Зөвхөн хоёуланд нь байгаа хэсгийг авна.", "The two boxes were joined. Take only the part that is in both.")), (I(c, d), "whole-range", ("Сүүлүүдийн давхцлыг олжээ. Голын хагас нь хайрцаг.", "That is where the whiskers overlap. The middle half is the box.")), (I(*sorted((f[2], g[2]))), "median-taken", ("Эдгээр нь медианууд.", "Those are the medians."))],
             (f"$A$-ийн хайрцаг {I(f[1], f[3])[0]}, $B$-ийнх {I(g[1], g[3])[0]}. Хоёуланд нь байгаа хэсэг {I(a, b)[0]}.", f"The box of $A$ runs {I(f[1], f[3])[1]}, the box of $B$ {I(g[1], g[3])[1]}. The part in both is {I(a, b)[1]}."),
             ("Голын хагасыг диаграммын аль хэсэг дүрсэлдэг вэ?", "Which part of the plot shows the middle half?"), [eq(f"Max({f[1]},{g[1]})", a), eq(f"Min({f[3]},{g[3]})", b), f"{a} < {b}"], fig=two(f, g, x, st, ("Утга", "Value")))


@H.kind("recall", 3, [(("1.2", "1.5"), (65, 80), 60, ("цагаар", "hours"), ("минутаар", "minutes")), (("2.4", "2.9"), (180, 240), 100, ("метрээр", "metres"), ("сантиметрээр", "centimetres")), (("0.8", "1.1"), (700, 1050), 1000, ("килограммаар", "kilograms"), ("граммаар", "grams"))])
def _(a, b, k, u, w):
    i, j = (Q(a[1]) - Q(a[0])) * k, Q(b[1] - b[0])
    L, v, o, z = ("A", i, "B", j) if i < j else ("B", j, "A", i)
    t = lambda x, y: f"${x},\\ {n_(y)}$"
    raw = Q(a[1]) - Q(a[0])
    return P(f"$A$ бүлгийг {u[0]} хэмжихэд $Q_1 = {a[0]}$, $Q_3 = {a[1]}$ гарав. $B$ бүлгийг {w[0]} хэмжихэд $Q_1 = {b[0]}$, $Q_3 = {b[1]}$ гарав. Аль бүлгийн КХД бага вэ? КХД-ыг {w[0]} бичээрэй.", f"Group $A$ was measured in {u[1]}: $Q_1 = {a[0]}$, $Q_3 = {a[1]}$. Group $B$ was measured in {w[1]}: $Q_1 = {b[0]}$, $Q_3 = {b[1]}$. Which group has the smaller IQR? Give that IQR in {w[1]}.",
             t(L, v), [(t("A", raw), "wrong-idea", ("Нэгж нь өөр байна. Эхлээд ижил нэгжид шилжүүлнэ.", "The units are different. Change them to the same unit first.")), (t(o, z), "wrong-idea", ("Энэ бүлгийн КХД их.", "This group has the larger IQR.")), (t(L, z), "wrong-group"), (t(o, v), "wrong-group")],
             (f"$A$: $({a[1]} - {a[0]}) \\cdot {k} = {n_(i)}$. $B$: ${b[1]} - {b[0]} = {n_(j)}$. ${n_(v)} < {n_(z)}$ тул ${L}$-ийн КХД бага.", f"$A$: $({a[1]} - {a[0]}) \\cdot {k} = {n_(i)}$. $B$: ${b[1]} - {b[0]} = {n_(j)}$. ${n_(v)} < {n_(z)}$, so ${L}$ has the smaller IQR."),
             ("Хоёр КХД-ыг ижил нэгжээр илэрхийлээрэй.", "Write both IQRs in the same unit."), [eq(f"Min((Rational('{a[1]}')-Rational('{a[0]}'))*{k}, {b[1]}-{b[0]})", v), f"Ne({i}, {j})"])


@H.kind("multi-step", 3, [((62, 58, 66), (78, 74, 82)), ((34, 31, 36), (44, 42, 47)), ((120, 112, 124), (150, 145, 157))])
def _(f, g):
    i, j = f[2] - f[1], g[2] - g[1]
    assert i == j
    d = g[0] - f[0]
    v = Q(d, i)
    tb = lambda k: table([("Бүлэг", "Group")[k], "$Q_1$", ("Медиан", "Median")[k], "$Q_3$"], [["$A$", m(f[1]), m(f[0]), m(f[2])], ["$B$", m(g[1]), m(g[0]), m(g[2])]])
    return P(f"Хоёр бүлгийн КХД ижил. Медиануудын зөрүү КХД-аас хэд дахин их вэ?{tb(0)}", f"The two groups have the same IQR. How many times the IQR is the difference of the medians?{tb(1)}",
             m(v), ws((d, "one-step-short", ("Энэ нь медиануудын зөрүү. КХД-д хуваана.", "That is the difference of the medians. Divide it by the IQR.")), (i, "one-step-short", ("Энэ нь КХД.", "That is the IQR.")), (d - i, "wrong-idea", ("Хасахгүй, хуваана.", "Divide, do not subtract.")), (v / 2, "arith"), (v + 1, "arith")),
             (f"Медиануудын зөрүү ${g[0]} - {f[0]} = {d}$, КХД ${f[2]} - {f[1]} = {i}$. ${d} \\div {i} = {n_(v)}$. Хайрцгууд огт давхцахгүй тул ялгаа тод байна.", f"The medians differ by ${g[0]} - {f[0]} = {d}$ and the IQR is ${f[2]} - {f[1]} = {i}$. ${d} \\div {i} = {n_(v)}$. The boxes do not overlap at all, so the difference is clear."),
             ("Эхлээд медиануудын зөрүүг олоорой.", "Find the difference of the medians first."), [eq(f"Rational({g[0]}-{f[0]}, {f[2]}-{f[1]})", v), eq(f"{f[2]}-{f[1]}", f"{g[2]}-{g[1]}"), f"{f[2]} < {g[1]}"])


# --- Challenge -------------------------------------------------------------
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг нэг дор хэрэглэнэ.", "Several ideas are needed at once."),
         ("Тархалтын санаануудыг нэгтгэн, урвуугаар бодох.", "Combine the ideas about distributions and work backwards."),
         ("Мэдэгдэж байгаа бүх нөхцөлийг бичээд, үл мэдэгдэхийг эрэмбэлсэн жагсаалтад байрлуулна.", "Write down everything you know and place the unknowns in the ordered list."))


@X.kind("reverse", 5, [((2, 5, 9, 14, 20), 10, 4), ((1, 6, 10, 15, 24), 11, 5), ((4, 8, 15, 21, 30), 16, 6)])
def _(f, a, d):
    T = 7 * a
    s = T - sum(f)
    p, q = Q(s - d, 2), Q(s + d, 2)
    assert p.q == 1 and f[1] < p < f[2] < q < f[3], (p, q)
    return P(f"Өсөх дарааллаар бичсэн долоон тооны таван тоон хураангуй {seq(f)}. Голын тоог аль ч хагаст оруулаагүй. Долоон тооны дундаж ${a}$, үлдсэн хоёр тооны зөрүү ${d}$. Тэр хоёр тоог олоорой.", f"Seven numbers in increasing order have the five-number summary {seq(f)}. The middle number was in neither half. The mean of the seven numbers is ${a}$ and the other two numbers differ by ${d}$. Find those two numbers.",
             seq([p, q]), [(seq([p - 1, q + 1]), "wrong-idea", ("Хоёр тооны зөрүүг шалгаарай.", "Check the difference of the two numbers.")), (seq([p + 1, q - 1]), "wrong-idea", ("Хоёр тооны зөрүүг шалгаарай.", "Check the difference of the two numbers.")), (seq([p + 1, q + 1]), "arith", ("Нийлбэр нь таарахгүй байна.", "The sum does not fit.")), (seq([s, d]), "one-step-short", ("Эдгээр нь хоёр тооны нийлбэр ба зөрүү.", "Those are the sum and the difference of the two numbers."))],
             (f"Нийлбэр $7 \\cdot {a} = {T}$, мэдэгдэх таван тооных {m(sum(f))}. Үлдсэн хоёрын нийлбэр {m(s)}, зөрүү ${d}$: {m(p)} ба {m(q)}.", f"The total is $7 \\cdot {a} = {T}$ and the five known numbers make {m(sum(f))}. The other two add up to {m(s)} and differ by ${d}$: {m(p)} and {m(q)}."),
             ("Долоон тооны хураангуйд аль таван тоо шууд харагдах вэ?", "Which five of the seven numbers can you see in the summary?"), [eq(f"{cx(f)}+{p}+{q}", f"7*{a}"), eq(f"{q}-{p}", d), f"({f[1]} <= {p}) & ({p} <= {f[2]}) & ({f[2]} <= {q}) & ({q} <= {f[3]})"])


@X.kind("figure", 5, [((3, 6, 4, 2), 10, 0), ((2, 5, 7, 3, 1), 5, 10), ((4, 7, 5), 20, 40)])
def _(cs, w, a):
    k = len(cs)
    hi = (a + k * w - 1) - a
    lo = (a + (k - 1) * w) - (a + w - 1)
    return P(f"Гистограммын бүх утга бүхэл тоо. {EDGE[0]} Энэ өгөгдлийн далайцын байж болох хамгийн бага ба хамгийн их утгыг олоорой.", f"All the values in this histogram are whole numbers. {EDGE[1]} Find the least and the greatest possible range of the data.",
             seq([lo, hi]), [(seq([lo - 1, hi + 1]), "edge-value", ("Бүхэл тоо ба интервалын захыг анхаараарай.", "Think about whole numbers and the ends of the intervals.")), (seq([w * (k - 1), w * k]), "edge-value", ("Баруун захын утга интервалд орохгүй.", "The right end is not in the interval.")), (seq([lo, hi + 1]), "edge-value", ("Баруун захын утга интервалд орохгүй.", "The right end is not in the interval.")), (seq([0, hi]), "wrong-idea", ("Эхний ба сүүлчийн интервал хоёуланд нь утга бий.", "There are values in both the first and the last interval."))],
             (f"Хамгийн бага утга багадаа ${a}$, ихдээ ${a + w - 1}$ байж болно. Хамгийн их утга багадаа ${a + (k - 1) * w}$, ихдээ ${a + k * w - 1}$ байж болно. Хамгийн бага далайц ${a + (k - 1) * w} - {a + w - 1} = {lo}$, хамгийн их далайц ${a + k * w - 1} - {a} = {hi}$.", f"The least value can be from ${a}$ to ${a + w - 1}$ and the greatest from ${a + (k - 1) * w}$ to ${a + k * w - 1}$. Smallest range: ${a + (k - 1) * w} - {a + w - 1} = {lo}$. Largest range: ${a + k * w - 1} - {a} = {hi}$."),
             ("Хамгийн бага ба хамгийн их утга аль интервалд байгаа вэ? Тэд хэр ойр, хэр хол байж болох вэ?", "In which intervals are the least and greatest values? How close and how far apart can they be?"), [eq(f"({a}+{k - 1}*{w})-({a}+{w}-1)", lo), eq(f"({a}+{k}*{w}-1)-{a}", hi)],
             fig=hist(a, w, cs, ("Утга", "Value"), ("Давтамж", "Frequency")))


@X.kind("multi-step", 5, [((12, 12, 12, 14, 16, 16, 16),), ((20, 20, 20, 23, 26, 26, 26),), ((7, 7, 7, 10, 15, 15, 15),)])
def _(xs):
    a, b = xs[0], xs[-1]
    lo, hi = fen(a, b)
    for x in (int(lo) - 3, int(hi) + 3):
        f = five([*xs, x])
        assert (f[1], f[3]) == (a, b)
    t = lambda p, q, s="<", r=">": f"$x {s} {n_(p)}$, $x {r} {n_(q)}$"
    i = b - a
    return P(f"{lst(xs)} гэсэн долоон тоонд $x$ тоог нэмж бичжээ. {RULE[0]} $x$ нь найман тооны дунд онцгой утга болох $x$-ийн бүх утгыг хоёр тэнцэтгэл бишээр бичээрэй.", f"A number $x$ is added to the seven numbers {lst(xs)}. {RULE[1]}, for which $x$ is $x$ an outlier among the eight numbers? Write two inequalities.",
             t(lo, hi), [(t(a - i, b + i), "no-1.5"), (t(lo, hi, "\\le", "\\ge"), "edge-value", ("Яг хил дээр байгаа утга онцгой биш.", "A value exactly on a fence is not an outlier.")), (t(xs[3] - Q(3, 2) * i, xs[3] + Q(3, 2) * i), "from-median"), (t(a, b), "one-step-short", ("Квартилаас цааш гарсан утга бүр онцгой биш.", "Not every value beyond a quartile is an outlier."))],
             (f"$x$ хэт бага ч, хэт их ч бай $Q_1 = {a}$, $Q_3 = {b}$ хэвээр. КХД ${i}$, $1.5 \\cdot {i} = {n_(Q(3, 2) * i)}$. Хил нь {m(lo)} ба {m(hi)}.", f"Whether $x$ is very small or very large, $Q_1 = {a}$ and $Q_3 = {b}$. The IQR is ${i}$ and $1.5 \\cdot {i} = {n_(Q(3, 2) * i)}$. The fences are {m(lo)} and {m(hi)}."),
             ("$x$ маш бага үед ба маш их үед квартилууд хэд байхыг шалгаарай.", "Find the quartiles when $x$ is very small and when it is very large."), [eq(fx(q1x([*xs, -99]), q3x([*xs, -99]))[0], lo), eq(fx(q1x([*xs, 999]), q3x([*xs, 999]))[1], hi)])


PARTS = [A, B, C, D, E, G_, G, H, X]
