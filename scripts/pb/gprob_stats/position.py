# -*- coding: utf-8 -*-
"""Probability and Statistics · Distribution shape and position.

Skill: see a whole distribution in a histogram, say where one value stands in
its crowd by a percentile rank or a z-score, and pass between values, z-scores
and percents on the normal curve with the 68, 95, 99.7 rule.
What goes wrong: a value on a border counted on the wrong side, a shape trusted
from one width, a percentile counted from the top or read as a mark, the sign
of z dropped, both tails taken for one, an exact percent invented between whole
standard deviations, the normal bridge used on skewed data.
Can do it: rebuild a distribution from partial facts, compare places in two
different crowds, turn a percent into a limit and a limit into a percent, and
say when the normal model may not be used.
"""
import math
from fractions import Fraction as Fr

from bank_kit import WHY, P, Part, Q, S, W, big, dec, table
from chart_kit import bell, cumulative, dotplot, hist

UNIT, PREFIX = "distributions-and-position", "pst-dp"
TITLE = ("Тархалтын хэлбэр ба байрлал", "Distribution Shape & Position")
BLURB = ("Гистограмм ба тархалтын хэлбэр, перцентиль, $z$ утга, хэвийн муруй ба эмпирик дүрэм.",
         "Histograms and shape, percentiles, z-scores, the normal curve and the empirical rule.")
MASTERY = {
    "skill": ("Тархалтыг гистограммаар уншиж, утгын байрлалыг перцентилийн эрэмбэ, $z$ утгаар илэрхийлж, хэвийн муруйгаар утга ба хувийг хоёр чиглэлд олно.",
              "Read a distribution from its histogram, describe the place of a value by its percentile rank or z-score, and pass between values and percents on the normal curve."),
    "mistakes": [
        ("Интервалын зах дээрх утгыг буруу талд тоолох.", "Counting a value on a border on the wrong side."),
        ("Перцентилийг дээрээс нь тоолох эсвэл авсан онооны хувь гэж унших.", "Counting a percentile from the top or reading it as a mark."),
        ("$z$ утгын тэмдгийг хаях.", "Dropping the sign of a $z$-score."),
        ("Нэг сүүлийг асуухад хоёр сүүлийг хамтад нь авах.", "Taking both tails when one tail is asked for."),
        ("Хазайсан өгөгдөлд хэвийн муруйн хувийг хэрэглэх.", "Using the percents of the normal curve on skewed data."),
    ],
    "canDo": ("Дутуу мэдээллээс тархалтыг сэргээж, хоёр өөр бүлгийн байрлалыг харьцуулж, хувиас хил, хилээс хувийг олж, хэвийн загвар тохирох эсэхийг хэлнэ.",
              "Rebuild a distribution from partial facts, compare places in two different groups, pass between a limit and a percent, and say whether the normal model fits."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "count-not-percent": ("Энэ нь хүний тоо. Хувь болгоогүй байна.", "That is a number of people. It was not turned into a percent."),
    "one-bar": ("Зөвхөн нэг баганыг харжээ.", "Only one bar was used."),
    "from-top": ("Дээрээс нь тоолжээ. Перцентилийн эрэмбэ тухайн утгаас ихгүй утгуудыг тоолно.", "That counts from the top. A percentile rank counts the values that are not greater."),
    "strict": ("Тухайн утга өөрөө, түүнтэй тэнцүү утгууд ч бас тоологдоно.", "The value itself and the values equal to it are counted too."),
    "sign": ("$z$ утгын тэмдэг буруу. Тэмдэг нь дунджаас аль талд байгааг заана.", "The sign of the $z$-score is wrong. It tells the side of the mean."),
    "sd-only": ("Энэ нь $\\sigma$. Асуусан зүйл биш.", "That is $\\sigma$, not what was asked for."),
    "wrong-order": ("Дараалал буруу. Хэсэг бүрийн хувийг тус тусад нь олоорой.", "The order is wrong. Find the percent of each part first."),
})

ER = ("Эмпирик дүрмийг ($68\\%$, $95\\%$, $99.7\\%$) ашиглаарай.", "Use the empirical rule ($68\\%$, $95\\%$, $99.7\\%$).")
LEFT = ("Интервалд зүүн зах нь орно, баруун зах нь орохгүй.", "An interval includes its left end but not its right end.")
PR = ("Перцентилийн эрэмбэ нь тухайн утгаас ихгүй утгуудын хувь юм.", "The percentile rank is the percent of values that are not greater than the given value.")
NP = ("Тоог $\\%$ тэмдэггүй бичээрэй.", "Write the number without the $\\%$ sign.")
SCORE, PUPILS = ("Оноо", "Score"), ("Сурагчийн тоо", "Pupils")
SOFAR = ("Хуримтлагдсан тоо", "Pupils so far")
VALUE, COUNT = ("Утга", "Value"), ("Тоо", "Count")

# percent of a normal distribution below z, by the empirical rule; checked against the true curve
CUM = {-3: Q(15, 100), -2: Q(5, 2), -1: Q(16), 0: Q(50), 1: Q(84), 2: Q(195, 2), 3: Q(9985, 100)}
ATZ = {v: k for k, v in CUM.items()}


def phi(z):
    return 50 * (1 + math.erf(float(z) / math.sqrt(2)))


assert all(abs(float(p) - phi(z)) < .4 for z, p in CUM.items())


# --- helpers ----------------------------------------------------------------
def n_(v):
    v = Q(v)
    return big(v) if v.q == 1 else dec(v)


def N(v):
    return f"${n_(v)}$"


def pc(v):
    return f"${n_(v)}\\%$"


def e_(v, case):
    """The ending alone of a number, whole or decimal: what is read last decides."""
    v = Q(v)
    t = str(abs(v)) if v.q == 1 else dec(abs(v)).split(".")[1]
    return W(int(t), case).rsplit("-", 1)[1]


def D(v, case):
    return f"{N(v)}-{e_(v, case)}"


def neg(v):
    """A number after an operation sign."""
    return f"({n_(v)})" if Q(v) < 0 else n_(v)


def eq(a, b):
    return f"Eq({a}, {S(b)})"


def iv(a, b):
    return f"$[{n_(a)},\\ {n_(b)})$"


def J(v):
    return " + ".join(map(str, v))


def lst(v):
    return ",\\ ".join(map(str, v))


def pair(a, b):
    return f"$({n_(a)},\\ {n_(b)})$"


def frac(v):
    v = Q(v)
    return f"\\frac{{{v.p}}}{{{v.q}}}"


def named(w, v):
    return f"{w[0]}, {N(v)}", f"{w[1]}, {N(v)}"


def share(lo, hi):
    """Percent between two whole z values (None: open end), checked on the real curve."""
    a, b = (Q(0) if lo is None else CUM[lo]), (Q(100) if hi is None else CUM[hi])
    real = (100 if hi is None else phi(hi)) - (0 if lo is None else phi(lo))
    assert abs(real - float(b - a)) < .7, (lo, hi)
    return b - a


def rank(data, x):
    data = list(data)
    return Q(100 * sum(v <= x for v in data), len(data))


ANU, BAT, SARAA = ("Ану", "Anu"), ("Бат", "Bat"), ("Сараа", "Saraa")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Гистограмм унших, сэргээх", "Reading and rebuilding histograms"),
         ("Интервал бүрд зүүн зах нь орно, баруун зах нь орохгүй.", "Every interval includes its left end but not its right end."),
         ("Гистограммын баганаас тоо, хувь, дутуу мэдээллийг олох.", "Find counts, percents and missing facts from the bars of a histogram."),
         ("Баганын өндөр нь интервалд орсон утгын тоо. Бүх баганын өндрийн нийлбэр нь нийт утгын тоо.", "The height of a bar is the number of values in its interval. The heights add up to the number of all values."))


@A.kind("figure", 1, [(0, 10, [3, 7, 8, 4, 2], 25, 30), (40, 10, [4, 8, 13, 9, 4, 2], 15, 80), (0, 5, [4, 6, 10, 9, 8, 3], 50, 15)])
def _(lo, w, c, p, b):
    n, i = sum(c), (b - lo) // w
    k, up = sum(c[i:]), J(c[i:][::-1])
    assert Q(100 * k, n) == p and [j for j in range(len(c)) if Q(100 * sum(c[j:]), n) == p] == [i]
    return P(f"Гистограммд сурагчдын оноог үзүүлэв. Нэг интервалын зах дээрх буюу түүнээс дээш оноог сурагчдын яг {pc(p)} нь авчээ. Тэр зах ямар оноо вэ? {LEFT[0]}",
             f"The histogram shows the scores of some pupils. Exactly {pc(p)} of them scored at or above one of the interval ends. What score is that end? {LEFT[1]}",
             N(b), [(N(b + w), "tail-short", ("Энэ оноо буюу түүнээс дээш авсан сурагчдын хувь бага гарна.", "Too few pupils scored at or above that end.")),
                    (N(b - w), "tail-long", ("Энэ оноо буюу түүнээс дээш авсан сурагчдын хувь их гарна.", "Too many pupils scored at or above that end.")),
                    (N(k), "count-not-score", ("Энэ нь тэр хэсгийн сурагчдын тоо. Оноог нь олоорой.", "That is the number of pupils in that part. Find the score.")),
                    (N(p), "percent-as-score", ("Энэ нь хувь. Оноо биш.", "That is the percent, not a score."))],
             (f"Нийт {N(n)} сурагч байна. {pc(p)} нь {N(k)} сурагч. Баруун талаас баганын өндрийг нэмбэл ${up} = {k}$. Энэ хэсэг {D(b, 'abl')} эхэлнэ.",
              f"There are {N(n)} pupils, and {pc(p)} of them is {N(k)}. Adding the heights from the right gives ${up} = {k}$. That part starts at {N(b)}."),
             ("Нийт тоог олоод, хэдэн сурагч байх ёстойг бодоорой. Дараа нь баруун талаас нэмээрэй.", "Find the total and how many pupils that percent is. Then add from the right."),
             [eq(f"100*({J(c[i:])})/({J(c)})", p)], fig=hist(lo, w, c, SCORE, PUPILS))


@A.kind("figure", 1, [(0, 10, [4, 6, 0, 5, 3], 2, 40), (50, 10, [3, 5, 9, 0, 7], 3, 25), (10, 5, [5, 0, 11, 8, 4], 1, 20)])
def _(lo, w, c, j, p):
    s = sum(c)
    h = Q(p * s, 100 - p)
    n = s + h
    assert h.q == 1 and c[j] == 0 and Q(100 * h, n) == p
    a, b = lo + j * w, lo + (j + 1) * w
    return P(f"Гистограммд {iv(a, b)} интервалын баганыг хараахан зураагүй байна. Бүх сурагчийн {pc(p)} нь энэ интервалд орсон. Дутуу баганын өндөр хэд байх ёстой вэ?",
             f"The bar for the interval {iv(a, b)} is not drawn yet. {pc(p)} of all the pupils are in this interval. How high should the missing bar be?",
             N(h), [(N(Q(p * s, 100)), "percent-of-rest", (f"{pc(p)}-ийг зөвхөн зурсан багануудаас олжээ. Энэ хувь бүх сурагчаас тооцогдоно.", f"That takes {pc(p)} of the drawn bars only. The percent is of all the pupils.")),
                    (N(s), "rest", ("Энэ нь зурсан баганын өндрийн нийлбэр.", "That is the sum of the bars that are drawn.")),
                    (N(n), "total", ("Энэ нь бүх сурагчийн тоо.", "That is the number of all the pupils."))],
             (f"Зурсан багануудад {N(s)} сурагч байгаа нь {pc(100 - p)}. Нийт $\\frac{{{s} \\cdot 100}}{{{100 - p}}} = {n_(n)}$ сурагч. Дутуу багана ${n_(n)} - {s} = {n_(h)}$.",
              f"The drawn bars hold {N(s)} pupils, which is {pc(100 - p)}. In all there are $\\frac{{{s} \\cdot 100}}{{{100 - p}}} = {n_(n)}$ pupils. The missing bar is ${n_(n)} - {s} = {n_(h)}$."),
             ("Зурсан баганууд нийтийн хэдэн хувь вэ?", "What percent of all the pupils do the drawn bars hold?"),
             [eq(f"100*{h}/({s}+{h})", p)], fig=hist(lo, w, c, SCORE, PUPILS))


@A.kind("reverse", 2, [(0, 10, [10, 25, 30, 20, 15], 3, 40), (0, 10, [5, 15, 35, 30, 15], 0, 60), (0, 10, [10, 20, 40, 25, 5], 2, 80)])
def _(lo, w, p, i, n):
    s = p[i] + p[i + 1]
    k = Q(s * n, 100)
    assert sum(p) == 100 and all(x * n % 100 == 0 for x in p) and k.q == 1
    part = iv(lo + i * w, lo + (i + 2) * w)
    return P(f"Энэ гистограммын баганын өндөр нь сурагчийн тоо биш, бүх сурагчийн хувь. {N(k)} сурагчийн оноо {part} хэсэгт байгаа бол нийт хэдэн сурагч шалгалт өгсөн бэ?",
             f"In this histogram the height of a bar is not a count but a percent of all the pupils. {N(k)} pupils have scores in {part}. How many pupils took the test?",
             N(n), [(N(s), "percent-as-count", ("Энэ нь хувийн нийлбэр. Нийт сурагчийн тоо биш.", "That is the sum of the percents, not the number of pupils.")),
                    (N(k + s), "added", ("Хүний тоо, хувь хоёрыг хооронд нь нэмж болохгүй.", "A number of people and a percent cannot be added.")),
                    (N(2 * n), "half", ("Багануудын хувийг хоёр дахин бага авчээ.", "Half of the right percent was used for the bars."))],
             (f"Хоёр багана нийлээд ${p[i]} + {p[i + 1]} = {s}$ хувь. $\\frac{{{k} \\cdot 100}}{{{s}}} = {n}$.", f"The two bars together are ${p[i]} + {p[i + 1]} = {s}$ percent. $\\frac{{{k} \\cdot 100}}{{{s}}} = {n}$."),
             ("Тэр хэсэг бүх сурагчийн хэдэн хувь вэ?", "What percent of all the pupils is in that part?"),
             [eq(f"{n}*({p[i]}+{p[i + 1]})/100", k)], fig=hist(lo, w, p, SCORE, ("Хувь", "Percent"), yStep=5))


@A.kind("multi-step", 3, [((5, 8, 9, 6), (2, 3, 1), 1), ((7, 10, 6, 5), (1, 4, 2), 2), ((4, 9, 12, 8), (3, 5, 2), 1)])
def _(c, b, j):
    bat = (c[0] + b[0], c[1] - b[0] + b[1], c[2] - b[1] + b[2], c[3] - b[2])
    inner = [c[0], c[1] - b[0], c[2] - b[1], c[3] - b[2]]
    raw = [10 * (i + 1) for i, k in enumerate(b) for _ in range(k)] + [10 * i + 5 for i, k in enumerate(inner) for _ in range(k)]
    x, up, lo = 10 * (j + 1), sum(bat[:j + 1]), sum(c[:j + 1])
    # rebuild the data and count it both ways
    assert min(inner) >= 0 and raw.count(x) == up - lo == b[j]
    assert tuple(sum(10 * i <= v < 10 * i + 10 for v in raw) for i in range(4)) == c and tuple(sum(10 * i < v <= 10 * i + 10 for v in raw) for i in range(4)) == bat
    T = [table([h, "$1$", "$2$", "$3$", "$4$"], [[r, *map(N, c)], [s, *map(N, bat)]]) for h, r, s in (("Интервал", "Зөв тоо", "Батын тоо"), ("Interval", "Correct", "Bat's"))]
    return P(f"$0,\\ 10,\\ 20,\\ 30,\\ 40$ захтай дөрвөн интервалд утгуудыг бүлэглэв. Зах дээр таарсан утгыг баруун талын интервалд тоолох ёстой байтал Бат зүүн талынхад нь тоолжээ. Өгөгдөлд $0$ ба $40$ байхгүй. {N(x)} гэсэн утга хэдэн удаа орсон бэ?{T[0]}",
             f"Values are grouped into four intervals with ends $0,\\ 10,\\ 20,\\ 30,\\ 40$. A value on a border belongs to the interval on its right, but Bat counted it in the one on its left. There is no $0$ and no $40$ in the data. How many times does the value {N(x)} occur?{T[1]}",
             N(b[j]), [(N(abs(bat[j] - c[j])), "one-column", ("Нэг баганын зөрүүг л авчээ. Тэр интервалаас зүүн зах дээрх утгууд нь бас гарсан.", "Only one column was compared. The values on the left end of that interval have left it too.")),
                       (N(b[j - 1]), "other-border", ("Энэ нь өмнөх зах дээрх утгын тоо.", "That is the number of values on the border before it.")),
                       (N(b[j] + b[j - 1]), "both-borders", ("Хоёр зах дээрх утгыг хамтад нь тоолжээ.", "The values on two borders were counted together.")),
                       (N(sum(b)), "all-borders", ("Бүх зах дээрх утгыг хамтад нь тоолжээ.", "The values on all the borders were counted together."))],
             (f"Батын тоонд {D(x, 'abl')} ихгүй утга ${J(bat[:j + 1])} = {up}$. Зөв тоонд {D(x, 'abl')} бага утга ${J(c[:j + 1])} = {lo}$. Зөрүү ${up} - {lo} = {b[j]}$ нь яг {D(x, 'com')} тэнцүү утгууд.",
              f"In Bat's count the values up to {N(x)} are ${J(bat[:j + 1])} = {up}$. In the correct count the values below {N(x)} are ${J(c[:j + 1])} = {lo}$. The difference ${up} - {lo} = {b[j]}$ is the values equal to {N(x)}."),
             ("Тэр зах хүртэлх бүх утгыг хоёр мөр дээр нэмж, нийлбэрүүдийг харьцуулаарай.", "Add up everything before that border in both rows and compare the sums."),
             [eq(f"({J(bat[:j + 1])})-({J(c[:j + 1])})", b[j])])


@A.kind("figure", 2, [(20, [4, 9, 8, 1, 6, 2]), (40, [2, 3, 9, 8, 4, 2]), (10, [1, 7, 6, 6, 9, 3])])
def _(lo, c):
    s0 = [c[0] + c[1], c[2] + c[3], c[4] + c[5]]
    s1 = [c[0], c[1] + c[2], c[3] + c[4], c[5]]
    a, b, t = max(s0), max(s1), max(c)
    assert a != b and sum(s0) == sum(s1) == sum(c)
    return P(f"Гистограммын интервалын өргөн $5$. Ижил өгөгдлийг $10$ өргөнтэй интервалаар хоёр удаа дахин зурав. Эхнийх нь {D(lo, 'abl')}, хоёр дахь нь {D(lo - 5, 'abl')} эхэлсэн. Эхний шинэ гистограммын хамгийн өндөр баганын өндрийг $a$, хоёр дахийнхыг $b$ гэе. $(a,\\ b)$ хосыг бичээрэй.",
             f"The intervals of this histogram are $5$ wide. The same data is drawn twice more with intervals $10$ wide, the first time starting at {N(lo)} and the second time at {N(lo - 5)}. Let $a$ be the height of the tallest bar in the first new histogram and $b$ in the second. Write the pair $(a,\\ b)$.",
             pair(a, b), [(pair(a, a), "start-ignored", ("Эхлэх цэг өөрчлөгдөхөд өөр баганууд хосолно.", "When the starting point changes, different bars are paired.")),
                          (pair(t, t), "old-bar", ("Энэ нь хуучин гистограммын хамгийн өндөр багана.", "That is the tallest bar of the old histogram.")),
                          (pair(2 * t, 2 * t), "doubled", ("Хамгийн өндөр баганыг хоёр дахин авчээ. Хөрш хоёр баганыг нэмнэ.", "The tallest bar was doubled. Two neighbouring bars have to be added."))],
             (f"{D(lo, 'abl')} эхэлбэл өндрүүд ${lst(s0)}$. {D(lo - 5, 'abl')} эхэлбэл ${lst(s1)}$. Гистограммын хэлбэр интервалын сонголтоос шалтгаална.",
              f"Starting at {N(lo)} the heights are ${lst(s0)}$. Starting at {N(lo - 5)} they are ${lst(s1)}$. The shape depends on how the intervals are set."),
             (f"{D(lo - 5, 'abl')} эхэлбэл эхний шинэ баганад зөвхөн нэг хуучин багана орно.", f"If the start is {N(lo - 5)}, the first new bar holds only one old bar."),
             [eq(f"Max({c[0]}+{c[1]},{c[2]}+{c[3]},{c[4]}+{c[5]})", a), eq(f"Max({c[0]},{c[1]}+{c[2]},{c[3]}+{c[4]},{c[5]})", b)], fig=hist(lo, 5, c, SCORE, PUPILS))


@A.kind("figure", 2, [([3, 8, 4, 1, 0, 0], [0, 1, 4, 5, 8, 2]), ([2, 9, 5, 1, 0, 0], [0, 0, 2, 8, 10, 5]), ([4, 13, 6, 2, 0, 0], [0, 0, 2, 16, 9, 3])])
def _(five, el):
    mix = [a + b for a, b in zip(five, el)]
    n, k = sum(el), sum(el[4:])
    p = Q(100 * k, n)
    T = [table([h, *[iv(120 + 10 * i, 130 + 10 * i) for i in range(4)]], [[r, *map(N, five[:4])]]) for h, r in (("Өндөр (см)", "$5$-р анги"), ("Height (cm)", "Grade $5$"))]
    diff = lst([f"{m} - {f}" if f else m for m, f in zip(mix, five)])
    return P(f"Гистограммд $5$ ба $11$-р ангийн сурагчдын өндрийг хамтад нь зурсан тул хоёр овгор гарчээ. Хүснэгтэд зөвхөн $5$-р ангийнхныг тоолов. Тэдний дунд $160$ см буюу түүнээс өндөр сурагч байхгүй. $11$-р ангийн сурагчдын хэдэн хувь нь $160$ см буюу түүнээс өндөр вэ?{T[0]}",
             f"The histogram shows the heights of the pupils of grades $5$ and $11$ together, so it has two humps. The table counts grade $5$ only, and nobody in it is $160$ cm or taller. What percent of the grade $11$ pupils are $160$ cm or taller?{T[1]}",
             pc(p), [(N(k), "count-not-percent", ("Энэ нь $160$ см буюу түүнээс өндөр сурагчдын тоо. Хувь болгоогүй байна.", "That is the number of pupils who are $160$ cm or taller. It was not turned into a percent.")),
                     (pc(100 - p), "complement", ("Энэ нь $160$ см-ээс намхан сурагчдын хувь.", "That is the percent of those shorter than $160$ cm.")),
                     (pc(Q(100 * el[4], n)), "one-bar"), (pc(p + 10), "arith")],
             (f"$11$-р ангийн баганууд ${diff}$, нийт {N(n)} сурагч. $160$ см буюу түүнээс өндөр нь ${el[4]} + {el[5]} = {k}$. $\\frac{{{k}}}{{{n}}} \\cdot 100 = {n_(p)}$.",
              f"The bars of grade $11$ are ${diff}$, {N(n)} pupils in all. Of these ${el[4]} + {el[5]} = {k}$ are $160$ cm or taller. $\\frac{{{k}}}{{{n}}} \\cdot 100 = {n_(p)}$."),
             ("Багана бүрээс $5$-р ангийн тоог хасаарай.", "Take the grade $5$ count off every bar."),
             [eq(f"100*({mix[4]}+{mix[5]})/(({J(mix)})-({J(five)}))", p)], fig=hist(120, 10, mix, ("Өндөр (см)", "Height (cm)"), PUPILS))


@A.kind("figure", 2, [(40, [3, 7, 9, 6, 2], 65), (0, [2, 5, 8, 11, 4], 32), (50, [1, 6, 10, 7, 5], 78)])
def _(lo, c, x):
    i = (x - lo) // 10
    a = sum(c[i + 1:])
    b, a0 = a + c[i], lo + 10 * i
    # both extremes happen: put that interval's whole-number scores at its lower or upper end
    assert a0 < x < a0 + 10 and sum(v >= x for v in [a0] * c[i]) == 0 and sum(v >= x for v in [a0 + 9] * c[i]) == c[i]
    s = f"${J(c[i + 1:])} = {a}$" if len(c[i + 1:]) > 1 else N(a)
    return P(f"Гистограммд сурагчдын оноог үзүүлэв. Бүх оноо бүхэл тоо. {N(x)} буюу түүнээс дээш оноо авсан сурагчдын тоо хамгийн багадаа $a$, хамгийн ихдээ $b$ байж болно. $(a,\\ b)$ хосыг бичээрэй. {LEFT[0]}",
             f"The histogram shows the scores of some pupils. All scores are whole numbers. The number of pupils who scored {N(x)} or more can be at least $a$ and at most $b$. Write the pair $(a,\\ b)$. {LEFT[1]}",
             pair(a, b), [(pair(a, a), "sure-only", ("Энэ оноог агуулсан интервалын сурагчид ч бас орж болно.", "The pupils in the interval that holds this score may belong as well.")),
                          (pair(b, b), "all-in", ("Тэр интервалын бүх сурагч заавал энэ оноонд хүрсэн гэсэн үг биш.", "The pupils of that interval need not all have reached this score.")),
                          (pair(a, sum(c)), "everyone", ("Доод интервалуудын сурагчид энэ оноонд хүрэхгүй.", "The pupils in lower intervals cannot reach this score."))],
             (f"{N(a0 + 10)} буюу түүнээс дээш оноотой {s} сурагч заавал орно. {iv(a0, a0 + 10)} интервалын {N(c[i])} сурагчийн аль нь ч орохгүй эсвэл бүгд орж болно. Хамгийн ихдээ ${a} + {c[i]} = {b}$.",
              f"The pupils with {N(a0 + 10)} or more certainly count: {s}. Of the {N(c[i])} pupils in {iv(a0, a0 + 10)} none or all may count. At most there are ${a} + {c[i]} = {b}$."),
             ("Энэ оноо аль интервалд байна вэ? Тэр интервалын утгууд дотроо хаана ч байж болно.", "In what interval is this score? The values of that interval can be anywhere in it."),
             [eq(J(c[i + 1:]), a), eq(J(c[i:]), b)], fig=hist(lo, 10, c, SCORE, PUPILS))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тархалтын хэлбэр", "The shape of a distribution"),
         ("Тархалтын хазайсан талыг урт сүүлээр нь нэрлэнэ. Баганын талбай нь утгын тоотой пропорционал.", "Skew is named after the side of the long tail. The area of a bar is proportional to the number of values it holds."),
         ("Гистограммын хэлбэрийг тайлбарлаж, хэлбэрээс тооцоо хийх.", "Explain the shape of a histogram and calculate from it."),
         ("Овгор нь утгууд бөөгнөрсөн газрыг, сүүл нь цөөн хэдэн хол утгыг харуулна.", "A hump shows where the values crowd, and a tail shows the few values far away."))


@B.kind("recall", 1, [("Амархан шалгалтад ихэнх сурагч бараг бүтэн оноо авч, цөөн хэд нь маш бага оноо авав.", "On an easy test most pupils came close to full marks and a few scored very low.", 0),
                      ("Үйлчлүүлэгч бүрийн хүлээсэн хугацааг тэмдэглэв. Ихэнх нь хэдхэн минут, цөөн хэд нь бараг хоёр цаг хүлээжээ.", "The waiting time of every customer was written down. Most waited a few minutes and a few waited almost two hours.", 1),
                      ("Батарей бүрийн ажилласан хугацааг тэмдэглэв. Ихэнх нь олон цаг ажилласан ч цөөн хэд нь удалгүй зогсжээ.", "The working time of every battery was written down. Most worked for many hours, but a few stopped very soon.", 0)])
def _(mn, en, k):
    s = (("зүүн", "left"), ("баруун", "right"))
    return P(f"{mn} Энэ өгөгдлийн гистограммын урт сүүл аль талд байх вэ? «зүүн» эсвэл «баруун» гэж бичээрэй.", f"{en} On what side is the long tail of the histogram of this data? Write “left” or “right”.",
             s[k], [(s[1 - k], "hump-as-tail", ("Энэ талд олон утга бөөгнөрсөн байна. Сүүл бол цөөн утгатай тал.", "The many values are piled up on that side. The tail is the side with the few.")),
                    (("хоёр тал", "both"), "symmetric", ("Хол байгаа утгууд зөвхөн нэг талд байна.", "The far values are on one side only.")),
                    (("сүүлгүй", "none"), "no-tail", ("Цөөн хэдэн утга бусдаасаа хол байгаа тул сүүл үүснэ.", "A few values are far from the others, so there is a tail."))],
             (f"Цөөн хэдэн утга бусдаасаа хамаагүй {('бага', 'их')[k]}. Тэд {s[k][0]} тийш сунасан сүүл үүсгэнэ.", f"A few values are much {('smaller', 'larger')[k]} than the rest. They make a tail on the {s[k][1]}."),
             ("Цөөн хэдэн хол утга тоон тэнхлэгийн аль талд байна вэ?", "On what side of the number line are the few far values?"), None)


@B.kind("figure", 2, [(50, [2, 5, 9, 6, 3], 20), (60, [1, 4, 8, 10, 5, 2], 30), (50, [4, 8, 7, 5, 6], 10)])
def _(t, c, m):
    i = (t - m) // 10
    k = sum(c[i:])
    raw = [10 * j + 5 for j, v in enumerate(c) for _ in range(v)]
    assert sum(t - v < m for v in raw) == k and len(c) * 10 == t
    one = len(c[i:]) == 1
    return P(f"{N(t)} асуулттай шалгалтад сурагч бүр хэдэн зөв хариулсныг гистограммд үзүүлэв. Хэн ч яг интервалын зах дээр таараагүй. {D(m, 'abl')} цөөн алдаатай хэдэн сурагч байна вэ? Хариулаагүй асуултыг алдаа гэж тооцно.",
             f"The histogram shows how many of the {N(t)} questions each pupil answered correctly. Nobody is exactly on an interval end. How many pupils made fewer than {N(m)} mistakes? A question left blank counts as a mistake.",
             N(k), [(N(sum(c[:m // 10])), "not-reflected", (f"Энэ нь {D(m, 'abl')} цөөн зөв хариулсан сурагчид.", f"Those are the pupils with fewer than {N(m)} correct answers.")),
                    (N(sum(c) - k), "complement", (f"Энэ нь {D(m, 'abl')} олон алдсан сурагчид.", f"Those are the pupils with more than {N(m)} mistakes.")),
                    (N(sum(c[i - 1:])), "one-too-many", ("Нэг баганыг илүү тоолжээ.", "One bar too many was counted.")),
                    (N(sum(c)), "all", ("Энэ нь бүх сурагчийн тоо.", "That is the number of all the pupils."))],
             (f"{D(m, 'abl')} цөөн алдсан нь ${t} - {m} = {t - m}$-{e_(t - m, 'abl')} олон зөв хариулсан гэсэн үг. " + (f"Энэ хэсэгт сүүлийн багана л байна: {N(k)} сурагч." if one else f"${J(c[i:])} = {k}$."),
              f"Fewer than {N(m)} mistakes means more than ${t} - {m} = {t - m}$ correct answers. " + (f"Only the last bar is in that part: {N(k)} pupils." if one else f"${J(c[i:])} = {k}$.")),
             ("Алдааны тоо ба зөв хариултын тоо нийлээд хэд болох вэ?", "What do the mistakes and the correct answers add up to?"),
             [eq(J(c[i:]), k)], fig=hist(0, 10, c, ("Зөв хариулт", "Correct answers"), PUPILS))


@B.kind("figure", 2, [(0, 10, [4, 10, 8, 6], 15, 35), (0, 20, [6, 12, 16, 4], 30, 70), (50, 10, [4, 12, 10, 6, 2], 55, 75)])
def _(lo, w, c, a, b):
    part = [Fr(max(0, min(b, lo + (i + 1) * w) - max(a, lo + i * w)), w) * k for i, k in enumerate(c)]
    k = sum(part)
    raw = [lo + i * w + Fr(w * (2 * j + 1), 2 * v) for i, v in enumerate(c) for j in range(v)]  # spread evenly and counted
    assert k.denominator == 1 and sum(a < v < b for v in raw) == k
    whole = sum(v for p, v in zip(part, c) if p == v)
    touched = sum(v for p, v in zip(part, c) if p)
    t = " + ".join(f"\\frac{{{v}}}{{2}}" if p != v else str(v) for p, v in zip(part, c) if p)
    return P(f"Интервал бүрийн доторх утгууд жигд тархсан гэж үзье. {D(a, 'abl')} {N(b)} хүртэлх хэсэгт ойролцоогоор хэдэн утга байх вэ?", f"Suppose the values inside each interval are spread evenly. About how many values lie between {N(a)} and {N(b)}?",
             N(k), [(N(touched), "all-bars", ("Захын хоёр интервалын зөвхөн нэг хэсэг нь орж байхад бүтэн баганыг нь тоолжээ.", "Whole bars were counted although only parts of the two outer intervals belong.")),
                    (N(whole), "whole-only", ("Зөвхөн бүтэн багтсан интервалыг тоолжээ. Захын хоёр интервалын нэг хэсэг нь бас орно.", "Only what fits completely was counted. Parts of the two outer intervals belong too.")),
                    (N(sum(c)), "all", ("Энэ нь бүх утгын тоо.", "That is the number of all the values.")), (N(k + 2), "arith")],
             (f"Захын хоёр интервалын тал нь л орно: ${t} = {k}$.", f"Only half of each outer interval belongs: ${t} = {k}$."),
             ("Захын интервалын хэчнээн хэсэг нь орохыг эхлээд олоорой.", "First find what part of each outer interval belongs."),
             [eq("+".join(f"Rational({p.numerator},{p.denominator})" for p in part), k)], fig=hist(lo, w, c, VALUE, COUNT))


@B.kind("multi-step", 2, [(0, [3, 12, 6, 4], 1, 2), (0, [4, 5, 11, 8, 2], 1, 3), (40, [2, 8, 14, 5, 1], 1, 2)])
def _(lo, c, i, m):
    part = c[i:i + m]
    s = sum(part)
    h = Q(s, m)
    assert h.q == 1 and h * m * 10 == sum(10 * v for v in part)
    a, b = lo + 10 * i, lo + 10 * (i + m)
    return P(f"Баганын талбай нь утгын тоотой пропорционал. Гистограммын {iv(a, b)} хэсгийн {N(m)} баганыг нийлүүлж нэг өргөн багана болгов. Нийт талбай өөрчлөгдөхгүй байхын тулд шинэ багана ямар өндөртэй байх вэ?",
             f"The area of a bar is proportional to the number of values it holds. The {N(m)} bars of the part {iv(a, b)} are joined into one wide bar. How high must the new bar be if the total area is to stay the same?",
             N(h), [(N(s), "heights-added", (f"Өндрүүдийг нэмжээ. Өргөн нь ч {N(m)} дахин ихэссэн тул талбай хэт том болно.", f"The heights were added. The bar is also {N(m)} times as wide, so its area would be too large.")),
                    (N(max(part)), "tallest", ("Хамгийн өндөр баганын өндрийг авбал талбай нэмэгдэнэ.", "With the height of the tallest bar the area would grow.")),
                    (N(min(part)), "lowest", ("Хамгийн намхан баганын өндрийг авбал талбай багасна.", "With the height of the lowest bar the area would shrink."))],
             (f"Талбай $10 \\cdot ({J(part)}) = {10 * s}$. Шинэ өргөн {N(10 * m)}, өндөр $\\frac{{{10 * s}}}{{{10 * m}}} = {n_(h)}$.", f"The area is $10 \\cdot ({J(part)}) = {10 * s}$. The new width is {N(10 * m)} and the height is $\\frac{{{10 * s}}}{{{10 * m}}} = {n_(h)}$."),
             ("Хуучин багануудын талбайг нэмээд шинэ өргөнд хуваагаарай.", "Add the areas of the old bars and divide by the new width."),
             [eq(f"10*({J(part)})/{10 * m}", h)], fig=hist(lo, 10, c, VALUE, COUNT))


@B.kind("figure", 2, [(0, [4, 8, 1, 8, 4]), (50, [5, 12, 6, 12, 5]), (20, [3, 7, 0, 7, 3])])
def _(lo, c):
    n, m = sum(c), c[2]
    p = Q(100 * m, n)
    assert Q(sum((lo + 10 * i + 5) * k for i, k in enumerate(c)), n) == lo + 25 and c == c[::-1]
    a = lo + 20
    return P("Өгөгдөл голынхоо хувьд яг тэгш хэмтэй. Дунджийг агуулсан интервалд бүх сурагчийн хэдэн хувь нь байна вэ?", "The data is exactly symmetric about its middle. What percent of all the pupils are in the interval that contains the mean?",
             pc(p), [(pc(Q(100 * c[1], n)), "hump", ("Энэ нь нэг өндөр баганын хувь. Дундаж нь хоёр овгорын яг голд байна.", "That is the percent in one tall bar. The mean is midway between the two humps.")),
                     (pc(Q(200 * c[1], n)), "two-humps", ("Энэ нь хоёр өндөр баганын нийлбэр хувь.", "That is the percent in the two tall bars together.")),
                     (pc(20), "equal-shares", ("Таван интервалд сурагчид тэнцүү хуваагдаагүй байна.", "The pupils are not shared equally among the five intervals."))],
             (f"Тэгш хэмээс үзвэл дундаж нь {iv(a, a + 10)} интервалын голд байна. Тэнд {N(n)} сурагчаас {N(m)} нь байгаа: {pc(p)}. Нэг дундаж хоёр овгорыг төлөөлж чадахгүй.",
              f"By symmetry the mean is in the middle of {iv(a, a + 10)}. That interval holds {N(m)} of the {N(n)} pupils: {pc(p)}. One mean cannot stand for two humps."),
             ("Тэгш хэмтэй өгөгдлийн дундаж хаана байх вэ?", "Where is the mean of symmetric data?"),
             [eq(f"Rational(100*{m}, {n})", p), eq(J(c), n)], fig=hist(lo, 10, c, SCORE, PUPILS))


W3 = {"always": ("үргэлж", "always"), "sometimes": ("заримдаа", "sometimes"), "never": ("хэзээ ч үгүй", "never")}
ASK3 = ("Энэ дүгнэлт хэр олон тохиолдолд үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурвын нэгийг бичээрэй.", "How often is this claim true? Write one of the three answers: always, sometimes, never.")
UNKNOWN = (("мэдэх боломжгүй", "cannot be known"), "unknown", ("Жишээ зохиож шалгавал хариултыг мэдэж болно.", "The answer can be found by making up examples."))


def claim(mn, en, k, why, hint, ways):
    """ways: the feedback for each of the two wrong words."""
    return P(f"«{mn}» {ASK3[0]}", f"“{en}” {ASK3[1]}", W3[k], [(W3[j], f"not-{j}", ways[j]) for j in W3 if j != k] + [UNKNOWN], why, hint, None)


@B.kind("explain", 2, [
    ("Гистограммын интервалыг хоёр дахин өргөн болгоход овгорын тоо өөрчлөгдөхгүй.", "When the intervals of a histogram are made twice as wide, the number of humps stays the same.", "sometimes",
     ("Ганц овгортой жигд өгөгдөлд хэвээр үлддэг. Харин баганын өндрүүд $1,\\ 3,\\ 1,\\ 3$ байсан бол нийлээд $4,\\ 4$ болж, хоёр овгор арилна.", "For smooth data with one hump it stays. But if the heights were $1,\\ 3,\\ 1,\\ 3$, they become $4,\\ 4$ and the two humps are gone."),
     ("$1,\\ 3,\\ 1,\\ 3$ өндөртэй багануудыг хос хосоор нь нийлүүлээд үзээрэй.", "Try joining bars with heights $1,\\ 3,\\ 1,\\ 3$ in pairs."),
     {"always": ("$1,\\ 3,\\ 1,\\ 3$ өндөртэй багануудыг хосоор нь нийлүүлбэл овгорууд арилна.", "If bars of heights $1,\\ 3,\\ 1,\\ 3$ are joined in pairs, the humps disappear."), "never": ("Ганц овгортой жигд өгөгдлийн овгор хэвээр үлдэж болно.", "Smooth data with one hump can keep its one hump.")}),
    ("Баганын өндөр нь интервалд орсон утгын тоо бол ижил өгөгдлийн гистограммын интервалын өргөнийг өөрчлөхөд өндрүүдийн нийлбэр өөрчлөгдөхгүй.", "If the height of a bar is the number of values in its interval, then changing the width of the intervals for the same data leaves the sum of the heights the same.", "always",
     ("Утга бүр яг нэг интервалд тоологдоно. Тиймээс өндрүүдийн нийлбэр ямагт бүх утгын тоотой тэнцүү.", "Every value is counted in exactly one interval, so the heights always add up to the number of values."),
     ("Баганын өндөр юуг тоолдог вэ?", "What does the height of a bar count?"),
     {"sometimes": ("Утга бүр нэг л удаа тоологддог тул нийлбэр өөрчлөгдөх тохиолдол байхгүй.", "Each value is counted once, so there is no case where the sum changes."), "never": ("$10$ утгыг яаж ч бүлэглэсэн нийт $10$ хэвээр.", "However $10$ values are grouped, there are still $10$ of them.")}),
    ("Зөв зурсан гистограммд хоёр хөрш интервалын заагт таарсан утга хоёр баганад хоёуланд нь тоологдоно.", "In a correct histogram a value on the border of two neighbouring intervals is counted in both bars.", "never",
     ("Утга бүр нэг л удаа тоологдоно. Интервал зүүн захаа л агуулдаг тул заагт таарсан утга баруун талын баганад орно.", "Every value is counted once. An interval includes only its left end, so a value on the border goes into the bar on the right."),
     ("Хоёр баганад тоолбол өндрүүдийн нийлбэр юу болох вэ?", "What would happen to the sum of the heights if it were counted twice?"),
     {"sometimes": ("Дүрэм бүх зааг дээр адилхан: утга нэг л удаа тоологдоно.", "The rule is the same on every border: a value is counted once."), "always": ("Тэгвэл өндрүүдийн нийлбэр утгын тооноос илүү гарна.", "Then the heights would add up to more than the number of values.")}),
])
def _(*a):
    return claim(*a)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Перцентилийн эрэмбэ", "Percentile rank"),
         ("Перцентилийн эрэмбэ нь тухайн утгаас ихгүй (бага буюу тэнцүү) утгуудын хувь.", "The percentile rank of a value is the percent of values less than or equal to it."),
         ("Утгын перцентилийн эрэмбийг өгөгдөл, графикаас олж, буцааж бодох.", "Find a percentile rank from data or a graph, and work backwards from it."),
         ("Тухайн утгаас ихгүй утгуудыг тоолж, нийт тоонд хуваагаад $100$-аар үржүүлнэ.", "Count the values that are not greater, divide by the number of values and multiply by $100$."))


@C.kind("direct", 1, [([62, 75, 58, 90, 75, 81, 67, 75, 88, 70], 75), ([15, 12, 9, 15, 20, 11, 18, 15], 15), ([4, 7, 4, 9, 6, 4, 8, 10, 7, 5], 4)])
def _(d, x):
    n, p, k, lt = len(d), rank(d, x), sum(v <= x for v in d), sum(v < x for v in d)
    L = ", ".join(map(N, d))
    return P(f"Сорилын оноо: {L}. {N(x)} онооны перцентилийн эрэмбийг олоорой. {PR[0]} {NP[0]}", f"Quiz scores: {L}. Find the percentile rank of the score {N(x)}. {PR[1]} {NP[1]}",
             N(p), [(N(Q(100 * lt, n)), "strict"), (N(Q(100 * (lt + 1), n)), "one-tie", ("Тэнцүү оноонуудаас нэгийг нь л тоолжээ.", "Only one of the equal scores was counted.")), (N(100 - p), "from-top"), (N(k), "count-not-percent")],
             (f"{D(n, 'gen')} {N(k)} нь {D(x, 'abl')} ихгүй. $\\frac{{{k}}}{{{n}}} \\cdot 100 = {n_(p)}$.", f"{N(k)} of the {N(n)} scores are not greater than {N(x)}. $\\frac{{{k}}}{{{n}}} \\cdot 100 = {n_(p)}$."),
             ("Тэнцүү оноонуудыг бүгдийг нь тоолоорой.", "Count all of the equal scores."), [eq(f"Rational(100*{k}, {n})", p)])


@C.kind("reverse", 2, [(25, 24), (40, 35), (50, 8)])
def _(n, p):
    k = Q(p * n, 100)
    assert k.q == 1 and rank(range(1, n + 1), int(k)) == p
    return P(f"Гүйлтийн тэмцээнд {N(n)} хүн оролцож, бүгд өөр хугацаагаар барианд орлоо. Батын хугацааны перцентилийн эрэмбэ {N(p)}. Тэр хэддүгээр байрт орсон бэ? {PR[0]}",
             f"{N(n)} people ran a race and all their times were different. The percentile rank of Bat's time is {N(p)}. In what place did he finish? {PR[1]}",
             N(k), [(N(n - k + 1), "wrong-end", ("Байрыг удаан талаас нь тоолжээ. Гүйлтэд бага хугацаа нь сайн.", "The place was counted from the slow end. In a race a short time is a good one.")),
                    (N(n - k), "slower", ("Энэ нь Батаас удаан гүйсэн хүмүүсийн тоо.", "That is how many runners were slower than Bat.")),
                    (N(p), "rank-as-place", ("Эрэмбэ бол хувь. Байр биш.", "The rank is a percent, not a place."))],
             (f"Батынхаас ихгүй хугацаа $\\frac{{{p} \\cdot {n}}}{{100}} = {n_(k)}$. Үүнд Батынх өөрөө орсон. Бага хугацаатай нь түрүүлдэг тул байр нь {N(k)}.",
              f"The times not greater than Bat's number $\\frac{{{p} \\cdot {n}}}{{100}} = {n_(k)}$. His own is one of them. The shortest time wins, so his place is {N(k)}."),
             ("Батынхаас ихгүй хугацаа хэд байна вэ? Тэд түүний өмнө орсон уу, хойно нь орсон уу?", "How many times are not greater than Bat's? Did those people finish before or after him?"),
             [eq(f"Rational(100*{k}, {n})", p)])


@C.kind("figure", 1, [([(0, 0), (10, 4), (20, 16), (30, 32), (40, 40)], 4, 30), ([(0, 0), (10, 5), (20, 20), (30, 35), (40, 45), (50, 50)], 5, 20), ([(40, 0), (50, 6), (60, 24), (70, 42), (80, 54), (90, 60)], 6, 60)])
def _(kn, st, x):
    n, k = kn[-1][1], dict(kn)[x]
    p = Q(100 * k, n)
    return P(f"Муруй нь оноо бүрийн хувьд түүнээс ихгүй оноо авсан сурагчдын тоог харуулна. {N(x)} онооны перцентилийн эрэмбийг олоорой. {NP[0]}", f"For each score the curve shows how many pupils scored no more than that. Find the percentile rank of the score {N(x)}. {NP[1]}",
             N(p), [(N(k), "count-not-percent"), (N(100 - p), "from-top"), (N(n), "total", ("Энэ нь бүх сурагчийн тоо.", "That is the number of all the pupils.")), (N(p + 10), "arith")],
             (f"Графикаас {D(x, 'abl')} ихгүй оноотой {N(k)} сурагч, нийт {N(n)} сурагч байна. $\\frac{{{k}}}{{{n}}} \\cdot 100 = {n_(p)}$.", f"From the graph {N(k)} pupils scored no more than {N(x)}, out of {N(n)}. $\\frac{{{k}}}{{{n}}} \\cdot 100 = {n_(p)}$."),
             ("Муруйн төгсгөл бүх сурагчийн тоог харуулна.", "The end of the curve shows the number of all the pupils."), [eq(f"Rational(100*{k}, {n})", p)], fig=cumulative(kn, SCORE, SOFAR, 10, st))


@C.kind("figure", 2, [({3: 1, 4: 2, 5: 5, 6: 6, 7: 3, 8: 2, 9: 1}, 80), ({1: 2, 2: 4, 3: 6, 4: 5, 5: 2, 6: 1}, 60), ({10: 1, 11: 3, 12: 4, 13: 5, 14: 2, 15: 1}, 75)])
def _(c, p):
    d = [v for v, k in c.items() for _ in range(k)]
    n = len(d)
    x = min(v for v in c if rank(d, v) >= p)
    top = max(v for v in c if Q(100 * sum(u >= v for u in d), n) >= p)
    near = x - 1
    kn, kx = sum(v <= near for v in d), sum(v <= x for v in d)
    return P(f"Цэгэн диаграммд сурагчдын оноог үзүүлэв. Перцентилийн эрэмбэ нь {D(p, 'abl')} багагүй байх хамгийн бага оноог олоорой. {PR[0]}", f"The dot plot shows the scores of some pupils. Find the lowest score whose percentile rank is at least {N(p)}. {PR[1]}",
             N(x), [(N(near), "too-low", ("Энэ онооны эрэмбэ шаардсан хэмжээнд хүрэхгүй.", "The rank of that score does not reach the given number.")),
                    (N(x + 1), "not-lowest", ("Эрэмбэ нь хүрэлцэнэ. Гэвч үүнээс бага оноо ч шаардлагыг хангана.", "Its rank is high enough, but a lower score is enough too.")),
                    (N(top), "from-top"), (N(kx), "count-not-score", ("Энэ нь цэгийн тоо. Оноог нь бичээрэй.", "That is a number of dots. Write the score.")), (N(p), "percent-as-score", ("Энэ нь хувь. Оноо биш.", "That is the percent, not a score."))],
             (f"Нийт {N(n)} цэг. {D(near, 'abl')} ихгүй нь {N(kn)}, эрэмбэ {N(rank(d, near))}. {D(x, 'abl')} ихгүй нь {N(kx)}, эрэмбэ {N(rank(d, x))}. Шаардлагыг хамгийн түрүүнд {N(x)} хангана.",
              f"There are {N(n)} dots. {N(kn)} are not greater than {N(near)}: rank {N(rank(d, near))}. {N(kx)} are not greater than {N(x)}: rank {N(rank(d, x))}. The first score to reach it is {N(x)}."),
             (f"{D(n, 'gen')} {pc(p)} нь хэдэн цэг вэ? Зүүн талаас нь тоолоорой.", f"How many dots are {pc(p)} of {N(n)}? Count from the left."),
             [f"Rational(100*{kx},{n}) >= {p}", f"Rational(100*{kn},{n}) < {p}"], fig=dotplot(c, SCORE, PUPILS))


@C.kind("multi-step", 2, [(20, 70, 0, 5), (24, 75, 6, 0), (40, 55, 8, 2)])
def _(n, p, lo, hi):
    k, m = Q(p * n, 100), lo + hi
    q = Q(100 * (k + lo), n + m)
    assert k.q == 1 and rank([1] * int(k) + [2] * (n - int(k)) + [0] * lo + [3] * hi, 1) == q
    who = (("тэд бүгд Сараагаас их оноо авчээ", "all of them scored more than Saraa") if lo == 0 else ("тэд бүгд Сараагаас бага оноо авчээ", "all of them scored less than Saraa") if hi == 0 else
           (f"тэдний {N(lo)} нь Сараагаас бага, {N(hi)} нь их оноо авчээ", f"{N(lo)} of them scored less and {N(hi)} scored more than Saraa"))
    return P(f"{N(n)} сурагчийн шалгалтад Сараагийн перцентилийн эрэмбэ {N(p)} байв. Дараа нь {N(m)} сурагч нэмж шалгалт өгөхөд {who[0]}. Сараагийн шинэ эрэмбэ хэд вэ? {PR[0]} {NP[0]}",
             f"In a test taken by {N(n)} pupils Saraa's percentile rank was {N(p)}. Then {N(m)} more pupils took the test, and {who[1]}. What is Saraa's new rank? {PR[1]} {NP[1]}",
             N(q), [(N(p), "crowd-ignored", ("Бүлэг өөрчлөгдсөн тул эрэмбийг шинээр тооцоолно.", "The group has changed, so the rank has to be worked out again.")),
                    (N(k + lo), "count-not-percent"), (N(100 - q), "from-top"), (N(Q(100 * (k + lo), n)), "old-total", ("Хуучин нийт тоонд хуваажээ.", "The old total was used."))],
             (f"Анх Сараагийнхаас ихгүй оноотой $\\frac{{{p} \\cdot {n}}}{{100}} = {n_(k)}$ сурагч байв. Одоо нийт ${n} + {m} = {n + m}$ сурагчаас {N(k + lo)} нь ийм: $\\frac{{{n_(k + lo)}}}{{{n + m}}} \\cdot 100 = {n_(q)}$.",
              f"At first $\\frac{{{p} \\cdot {n}}}{{100}} = {n_(k)}$ pupils scored no more than Saraa. Now it is {N(k + lo)} of ${n} + {m} = {n + m}$ pupils: $\\frac{{{n_(k + lo)}}}{{{n + m}}} \\cdot 100 = {n_(q)}$."),
             ("Эхлээд эрэмбийг сурагчийн тоо болгоорой.", "First turn the rank into a number of pupils."), [eq(f"100*(Rational({p}*{n},100)+{lo})/({n}+{m})", q)])


@C.kind("compare", 3, [(20, 85), (25, 60), (10, 70)])
def _(n, p):
    k = Q(p * n, 100)
    q = 100 - p + Q(100, n)
    assert k.q == 1 and rank([n - v for v in range(1, n + 1)], n - int(k)) == q
    return P(f"{N(n)} сурагч бүгд өөр оноо авав. Анугийн онооны перцентилийн эрэмбэ {N(p)}. Дараа нь сурагч бүрийн алдааны тоог жагсаав. Их оноотой сурагч цөөн алдаатай. Анугийн алдааны тооны перцентилийн эрэмбэ хэд вэ? {PR[0]} {NP[0]}",
             f"{N(n)} pupils all got different scores. The percentile rank of Anu's score is {N(p)}. Then the number of mistakes of every pupil was listed. The higher the score, the fewer the mistakes. What is the percentile rank of Anu's number of mistakes? {PR[1]} {NP[1]}",
             N(q), [(N(100 - p), "self-lost", ("Ануг өөрийг нь тоолоогүй байна. Тэр хоёр жагсаалтад хоёуланд нь тоологдоно.", "Anu herself was left out. She counts in both lists.")),
                    (N(p), "direction", ("Жагсаалтын чиглэл эсрэг болсон тул эрэмбэ хэвээр үлдэхгүй.", "The list now runs the other way, so the rank does not stay.")),
                    (N(n - k + 1), "count-not-percent")],
             (f"Анугаас их оноотой нь ${n} - {n_(k)} = {n_(n - k)}$ сурагч. Тэдний алдаа цөөн. Ануг нэмээд {N(n - k + 1)} сурагч: $\\frac{{{n_(n - k + 1)}}}{{{n}}} \\cdot 100 = {n_(q)}$.",
              f"${n} - {n_(k)} = {n_(n - k)}$ pupils scored more than Anu, so they made fewer mistakes. With Anu herself that is {N(n - k + 1)}: $\\frac{{{n_(n - k + 1)}}}{{{n}}} \\cdot 100 = {n_(q)}$."),
             ("Анугаас цөөн алдсан хэдэн сурагч байна вэ? Ану өөрөө ч тоологдоно.", "How many pupils made fewer mistakes than Anu? She is counted as well."), [eq(f"Rational(100*({n}-{k}+1), {n})", q)])


# ---------------------------------------------------------------- D
DD = Part("D", 2, ("Перцентилийн шкалаар ажиллах", "Working with the percentile scale"),
          ("$P_{k}$ нь утгуудын $k$ хувь нь түүнээс ихгүй байх утга.", "$P_{k}$ is the value that $k$ percent of the values do not exceed."),
          ("Перцентилийг хүснэгт, графикаас уншиж, байрлалыг харьцуулах.", "Read percentiles from tables and graphs and compare places."),
          ("Хувь бол хүний тоотой холбоотой, харин $P_{k}$ нь онооны тэнхлэг дээр байна. Ихэнхдээ хувийг эхлээд хүний тоо болгох хэрэгтэй.", "A percent counts people, while $P_{k}$ is a point on the score axis. Most often the percent has to be turned into a number of people first."))


@DD.kind("figure", 2, [([(0, 0), (10, 4), (20, 12), (30, 28), (40, 36), (50, 40)], 4, 10, 90), ([(50, 0), (60, 5), (70, 10), (80, 30), (90, 45), (100, 50)], 5, 20, 90), ([(0, 0), (20, 8), (40, 24), (60, 56), (80, 72), (100, 80)], 8, 10, 70)])
def _(kn, st, p, q):
    n = kn[-1][1]
    inv = {y: x for x, y in kn}
    u, v = Q(p * n, 100), Q(q * n, 100)
    a, b = inv[u], inv[v]
    return P(f"Муруй нь {N(n)} сурагчаас хэд нь тухайн оноог даваагүйг харуулна. $P_{{{p}}}$ нь сурагчдын {pc(p)} нь түүнээс ихгүй оноо авсан байх оноо. $P_{{{q}}} - P_{{{p}}}$ ялгаврыг олоорой.",
             f"For each score the curve shows how many of the {N(n)} pupils did not score above it. $P_{{{p}}}$ is the score that {pc(p)} of the pupils did not exceed. Find the difference $P_{{{q}}} - P_{{{p}}}$.",
             N(b - a), [(N(v - u), "count-difference", ("Энэ нь сурагчдын тооны ялгавар. Онооны тэнхлэгээс уншаарай.", "That is a difference of numbers of pupils. Read the scores on the other axis.")),
                        (N(q - p), "percent-difference", ("Хоёр хувийг хооронд нь хасжээ. Тэдэнд харгалзах оноог олоорой.", "The two percents were subtracted. Find the scores that belong to them.")),
                        (N(b), "no-subtraction", ("Энэ нь зөвхөн их перцентильд харгалзах оноо.", "That is only the score at the higher percentile.")), (N(a), "low-only", ("Энэ нь зөвхөн бага перцентильд харгалзах оноо.", "That is only the score at the lower percentile."))],
             (f"{D(n, 'gen')} {pc(p)} нь {N(u)}, харгалзах оноо {N(a)}. {pc(q)} нь {N(v)}, харгалзах оноо {N(b)}. ${b} - {a} = {b - a}$.", f"{pc(p)} of {N(n)} is {N(u)}, at the score {N(a)}. {pc(q)} is {N(v)}, at the score {N(b)}. ${b} - {a} = {b - a}$."),
             ("Хувь бүрийг сурагчийн тоо болгоод босоо тэнхлэгээс эхлэн уншаарай.", "Turn each percent into a number of pupils and start reading from the vertical axis."),
             [eq(f"Rational({p}*{n},100)", u), eq(f"Rational({q}*{n},100)", v), eq(f"{b}-{a}", b - a)], fig=cumulative(kn, SCORE, SOFAR, kn[1][0] - kn[0][0], st))


@DD.kind("multi-step", 1, [(40, 35, 80), (50, 24, 90), (25, 20, 72)])
def _(n, p, q):
    u, v = Q(p * n, 100), Q(q * n, 100)
    k = v - u - 1
    # list the pupils from the lowest score up and count those whose rank is strictly between
    assert u.q == v.q == 1 and sum(bool(p < rank(range(1, n + 1), x) < q) for x in range(1, n + 1)) == k
    return P(f"{N(n)} сурагч бүгд өөр оноо авав. Анугийн онооны перцентилийн эрэмбэ {N(p)}, Батынх {N(q)}. Хэдэн сурагч Анугаас их, Батаас бага оноо авсан бэ? {PR[0]}",
             f"{N(n)} pupils all got different scores. The percentile rank of Anu's score is {N(p)} and that of Bat's score is {N(q)}. How many pupils scored more than Anu but less than Bat? {PR[1]}",
             N(k), [(N(v - u), "end-counted", ("Батыг өөрийг нь тоолжээ. Тэр өөрөөсөө бага оноо аваагүй.", "Bat himself was counted. He did not score less than himself.")),
                    (N(q - p), "percent-as-count", ("Энэ нь эрэмбийн ялгавар буюу хувь. Сурагчийн тоо болгоорой.", "That is the difference of the ranks, a percent. Turn it into a number of pupils.")),
                    (N(v - u + 1), "both-ends", ("Ану, Бат хоёрыг хоёуланг нь тоолжээ.", "Both Anu and Bat were counted."))],
             (f"Анугийнхаас ихгүй оноотой ${n} \\cdot {n_(Q(p, 100))} = {u}$, Батынхаас ихгүй оноотой ${n} \\cdot {n_(Q(q, 100))} = {v}$ сурагч. Ялгавар ${v} - {u} = {v - u}$ дотор Бат өөрөө орсон. Түүнийг хасвал {N(k)}.",
              f"${n} \\cdot {n_(Q(p, 100))} = {u}$ pupils scored no more than Anu, and ${n} \\cdot {n_(Q(q, 100))} = {v}$ no more than Bat. The difference ${v} - {u} = {v - u}$ includes Bat himself. Without him it is {N(k)}."),
             ("Хоёр эрэмбийг сурагчийн тоо болгоорой. Ану, Бат өөрсдөө аль тоонд орсон бэ?", "Turn both ranks into numbers of pupils. In what counts are Anu and Bat themselves?"),
             [eq(f"Rational({q}*{n},100)-Rational({p}*{n},100)-1", k)])


@DD.kind("compare", 2, [((50, 60, 80, 90), (62, 64, 73, 81)), ((10, 20, 40, 50), (31, 42, 55, 58)), ((50, 60, 80, 90), (60, 65, 78, 90))])
def _(p, x):
    b, s = x[1] - x[0], x[3] - x[2]
    who, oth = (BAT, SARAA) if b > s else (SARAA, BAT)
    d = abs(b - s)
    T = [table([h, *[f"$P_{{{q}}}$" for q in p]], [[r, *map(N, x)]]) for h, r in (("Перцентиль", "Оноо"), ("Percentile", "Score"))]
    less = ("Сараагийн" if oth is SARAA else "Батын") + " оноо бага өссөн байна."
    return P(f"Хүснэгтэд олон хүн өгсөн шалгалтын зарим перцентилийг өгөв. Батын оноо $P_{{{p[0]}}}$ байснаа $P_{{{p[1]}}}$, Сараагийнх $P_{{{p[2]}}}$ байснаа $P_{{{p[3]}}}$ болов. Хэний оноо илүү их өссөн бэ? Нэрийг нь, мөн нөгөөгийнхөөс хэдэн оноогоор илүү өссөнийг бичээрэй.{T[0]}",
             f"The table gives some percentiles of a test taken by many people. Bat's score moved from $P_{{{p[0]}}}$ to $P_{{{p[1]}}}$ and Saraa's from $P_{{{p[2]}}}$ to $P_{{{p[3]}}}$. Whose score rose more? Write the name and by how many points more than the other's.{T[1]}",
             named(who, d), [(named(oth, d), "wrong-name", (less, f"{oth[1]}'s score rose less.")), (named(who, max(b, s)), "not-compared", ("Энэ нь бүтэн өсөлт. Нөгөөгийнх нь өсөлтийг хасаагүй байна.", "That is the full rise. The other rise was not subtracted.")),
                             (named(who, 10), "percent-steps", ("Энэ нь перцентилийн алхам. Онооны зөрүүг асуусан.", "That is the step in percentiles. The question is about points."))],
             (f"Бат: ${x[1]} - {x[0]} = {b}$. Сараа: ${x[3]} - {x[2]} = {s}$. Зөрүү {N(d)}. Перцентиль $10$ нэгжээр өсөх нь онооны ижил өсөлт биш.", f"Bat: ${x[1]} - {x[0]} = {b}$. Saraa: ${x[3]} - {x[2]} = {s}$. The difference is {N(d)}. A step of $10$ percentiles is not always the same step in score."),
             ("Хүн бүрийн онооны өөрчлөлтийг хүснэгтээс олоорой.", "Find the change in score of each person from the table."), [eq(f"Abs(({x[1]}-{x[0]})-({x[3]}-{x[2]}))", d)])


@DD.kind("compare", 2, [((10, 12, 14), (17, 20, 24), 2, 1), ((8, 11, 13), (15, 19, 22), 0, 1), ((9, 12, 16), (18, 21, 27), 1, 0)])
def _(r2, r4, i, j):
    q = (25, 50, 75)
    a, b, k = r2[i], r4[j], 3 - i - j
    T = [table([h, *[f"$P_{{{v}}}$" for v in q]], [[f"$2$ {w}", *map(N, r2)], [f"$4$ {w}", *map(N, r4)]]) for h, w in (("Нас", "долоо хоног"), ("Age", "weeks"))]
    return P(f"Хүснэгтэд нэг төрлийн олон суулгацын өндрийн (см) перцентилийг өгөв. Номины суулгац $2$ долоо хоногтойдоо {N(a)} см, $4$ долоо хоногтойдоо {N(b)} см байв. Өндөр нь эхлээд $P_{{a}}$, дараа нь $P_{{b}}$ дээр байжээ. $(a,\\ b)$ хосыг бичээрэй.{T[0]}",
             f"The table gives percentiles of the heights (in cm) of many seedlings of one kind. Nomin's seedling was {N(a)} cm tall at $2$ weeks and {N(b)} cm at $4$ weeks. Its height was at $P_{{a}}$ first and at $P_{{b}}$ later. Write the pair $(a,\\ b)$.{T[1]}",
             pair(q[i], q[j]), [(pair(q[i], q[i]), "same-place", ("Суулгац ургасан ч бусадтай харьцуулсан байр нь өөрчлөгдсөн.", "The seedling grew, but its place among the others changed.")), (pair(q[j], q[j]), "last-only", ("Эхний насны мөрийг дахин хараарай.", "Look again at the row of the first age.")),
                                (pair(q[i], q[k]), "column-misread", ("Хоёр дахь насны мөрөөс буруу багана уншжээ.", "The wrong column was read in the row of the second age."))],
             (f"$2$ долоо хоногийн мөрд {N(a)} нь $P_{{{q[i]}}}$, $4$ долоо хоногийн мөрд {N(b)} нь $P_{{{q[j]}}}$. Суулгац {N(b - a)} см ургасан ч бусдын дундах байр нь {'доошилжээ' if j < i else 'дээшилжээ'}.", f"In the row for $2$ weeks {N(a)} is $P_{{{q[i]}}}$, and in the row for $4$ weeks {N(b)} is $P_{{{q[j]}}}$. The seedling grew {N(b - a)} cm, and its place among the others went {'down' if j < i else 'up'}."),
             ("Нас бүрийг өөрийнх нь мөрөөс уншаарай.", "Read each age in its own row."), [eq(f"{r2.index(a)}*25+25", q[i]), eq(f"{r4.index(b)}*25+25", q[j])])


@DD.kind("multi-step", 2, [(20, 80, 30, 9), (24, 75, 16, 14), (30, 70, 20, 17)])
def _(n, p, m, k):
    a, pb = Q(p * n, 100), Q(100 * k, m)
    q = Q(100 * (a + k), n + m)
    assert a.q == 1 and rank([0] * int(a) + [2] * (n - int(a)) + [1] * k + [3] * (m - k), 1) == q
    return P(f"Тэмүүлэн $A$ ангид сурдаг. Ангийнхаа {N(n)} сурагч дотор түүний онооны перцентилийн эрэмбэ {N(p)}. $B$ ангийн {N(m)} сурагчаас {N(k)} нь Тэмүүлэнгийнхээс ихгүй оноо авчээ. Хоёр ангийг нийлүүлэхэд Тэмүүлэнгийн эрэмбэ хэд болох вэ? {PR[0]} {NP[0]}",
             f"Temuulen is in class $A$. Among the {N(n)} pupils of his class his score has percentile rank {N(p)}. In class $B$, {N(k)} of the {N(m)} pupils scored no more than Temuulen. What is his rank when the two classes are put together? {PR[1]} {NP[1]}",
             N(q), [(N((p + pb) / 2), "ranks-averaged", ("Хоёр ангийн хувийг дундажлажээ. Ангиуд өөр хэмжээтэй тул сурагчдыг нь тоолно.", "The percents in the two classes were averaged. The classes differ in size, so count pupils instead.")),
                    (N(p), "one-class", ("Энэ нь зөвхөн $A$ ангийн доторх эрэмбэ.", "That is his rank in class $A$ only.")), (N(a + k), "count-not-percent"), (N(100 - q), "from-top")],
             (f"$A$ ангид $\\frac{{{p} \\cdot {n}}}{{100}} = {n_(a)}$, $B$ ангид {N(k)}. Нийлээд $\\frac{{{n_(a)} + {k}}}{{{n} + {m}}} \\cdot 100 = {n_(q)}$.", f"In $A$ there are $\\frac{{{p} \\cdot {n}}}{{100}} = {n_(a)}$, in $B$ {N(k)}. Together $\\frac{{{n_(a)} + {k}}}{{{n} + {m}}} \\cdot 100 = {n_(q)}$."),
             ("$A$ ангийн эрэмбийг сурагчийн тоо болгоорой.", "Turn the rank in class $A$ into a number of pupils."), [eq(f"100*(Rational({p}*{n},100)+{k})/({n}+{m})", q)])


@DD.kind("modelling", 3, [(240, 15, (98, 95, 93, 90, 88), (6, 9, 11, 14, 20)), (200, 10, (50, 49, 48, 47, 46), (3, 5, 8, 6, 9)), (150, 20, (30, 29, 28, 27, 26), (4, 6, 9, 11, 8))])
def _(n, p, x, c):
    lim = Q(n * p, 100)
    i = max(j for j in range(5) if sum(c[:j + 1]) <= lim)
    t, u = sum(c[:i + 1]), sum(c[:i + 2])
    full = t == lim
    T = [table([h, *map(N, x)], [[r, *map(N, c)]]) for h, r in (("Оноо", "Сурагч"), ("Score", "Pupils"))]
    return P(f"{N(n)} сурагч шалгалт өгөв. Хүснэгтэд хамгийн өндөр таван оноог үзүүлэв. Өргөмжлөл авах сурагчид нийт сурагчдын {pc(p)}-иас хэтрэхгүй. Ижил оноотой сурагчдад бүгдэд нь олгоно, эсвэл хэнд нь ч олгохгүй. Аль болох олон хүнд олговол өргөмжлөл авах хамгийн бага оноо хэд байх вэ?{T[0]}",
             f"{N(n)} pupils took a test. The table shows the five highest scores. Certificates go to no more than {pc(p)} of the pupils. Pupils with equal scores all get one or none of them does. As many certificates as possible are given. What is the lowest score that earns one?{T[1]}",
             N(x[i]), [(N(x[i + 1]), "over-limit", ("Энэ оноо хүртэл олговол зөвшөөрсөн хувиас хэтэрнэ.", "Going down to that score gives more certificates than allowed.")), (N(x[i - 1]), "not-most", ("Дараагийн оноотой хүмүүст ч бас хүрэлцэнэ.", "There is room for the pupils with the next score too.")),
                       (N(t), "people", ("Энэ нь өргөмжлөл авах хүний тоо. Оноог асуусан.", "That is how many pupils get one. The score was asked for.")), (N(lim), "count-not-score", ("Энэ нь өргөмжлөлийн дээд тоо. Оноог нь олоорой.", "That is the largest number of certificates. Find the score."))],
             (f"{D(n, 'gen')} {pc(p)} нь {N(lim)}. Дээд онооноос нэмбэл ${J(c[:i + 1])} = {t}$ {'нь яг таарна' if full else 'багтана'}. Дараагийн оноотойг нэмбэл {N(u)} болж хэтэрнэ. Хил нь {N(x[i])}.", f"{pc(p)} of {N(n)} is {N(lim)}. Adding from the top, ${J(c[:i + 1])} = {t}$ {'is exactly that' if full else 'fits'}. With the next score it would be {N(u)}, too many. The limit is {N(x[i])}."),
             ("Хамгийн ихдээ хэдэн өргөмжлөл байхыг олоод, дээд онооноос эхлэн сурагчдыг нэмээрэй.", "Find the largest number of certificates, then add pupils from the highest score down."), [f"{J(c[:i + 1])} <= {lim}", f"{J(c[:i + 2])} > {lim}", eq(f"Rational({n}*{p},100)", lim)])


# ---------------------------------------------------------------- E
EE = Part("E", 2, ("Стандартчилсан утга", "Standardized values"),
          ("$z = \\frac{x - \\mu}{\\sigma}$. Энд $\\mu$ нь дундаж, $\\sigma$ нь стандарт хазайлт.", "$z = \\frac{x - \\mu}{\\sigma}$, where $\\mu$ is the mean and $\\sigma$ the standard deviation."),
          ("$z$ утгыг утга, дундаж, стандарт хазайлттай нь хоёр чиглэлд холбох.", "Connect a $z$-score with the value, the mean and the standard deviation, in both directions."),
          ("Дунджийг хасаж, стандарт хазайлтад хуваана. Буцаахдаа $x = \\mu + z \\cdot \\sigma$.", "Subtract the mean and divide by the standard deviation. To go back, $x = \\mu + z \\cdot \\sigma$."))


@EE.kind("figure", 1, [(60, 10, 75, 15, (30, 90)), (96, 8, 84, 12, (60, 132)), (50, 4, 60, 10, (30, 70))])
def _(m, s, x, st, ax):
    z = Q(x - m, s)
    return P(f"Хэвийн муруйн дундаж дээр ба өөр нэг утга дээр тасархай шугам татав. Тэр утгын $z$ утга {N(z)}. Стандарт хазайлтыг олоорой.", f"Dashed lines are drawn on a normal curve at the mean and at another value. The $z$-score of that value is {N(z)}. Find the standard deviation.",
             N(s), [(N(abs(x - m)), "one-sd-assumed", (f"Энэ зай нэг $\\sigma$ биш, {N(abs(z))} дахин авсан $\\sigma$.", f"This distance is not one $\\sigma$ but {N(abs(z))} times $\\sigma$.")), (N(abs(x - m) * abs(z)), "multiplied", ("Зайг $z$ утгаар үржүүлжээ. Хуваах ёстой.", "The distance was multiplied by the $z$-score. It should be divided.")),
                    (N(m), "mean", ("Энэ нь дундаж.", "That is the mean."))],
             (f"Дундаж нь муруйн оройн доорх {N(m)}, нөгөө утга {N(x)}. $\\sigma = \\frac{{{x} - {m}}}{{{n_(z)}}} = {s}$.", f"The mean is under the peak, at {N(m)}, and the other value is {N(x)}. $\\sigma = \\frac{{{x} - {m}}}{{{n_(z)}}} = {s}$."),
             ("Хоёр шугамын хоорондох зай хэдэн $\\sigma$ вэ?", "How many $\\sigma$ is the distance between the two lines?"), [eq(f"Rational({x}-{m},{s})", z)], fig=bell(m, s, SCORE, marks=(m, x), x=ax, step=st))


@EE.kind("reverse", 2, [(6, Q(3, 2), -10), (9, Q(3, 5), -12), (-8, -2, 14)])
def _(d, z, e):
    s = Q(d) / z
    v = Q(e) / s
    mn, en = (lambda t: "дээш" if t > 0 else "доош"), (lambda t: "above" if t > 0 else "below")
    return P(f"Нэг шалгалтад дунджаас {N(abs(d))} оноогоор {mn(d)} байгаа онооны $z$ утга {N(z)}. Дунджаас {N(abs(e))} оноогоор {mn(e)} байгаа онооны $z$ утга хэд вэ?", f"On a test the $z$-score of a result {N(abs(d))} points {en(d)} the mean is {N(z)}. What is the $z$-score of a result {N(abs(e))} points {en(e)} the mean?",
             N(v), [(N(-v), "sign"), (N(s), "sd-only"), (N(Q(e) * z), "multiplied", ("Зөрүүг $z$ утгаар үржүүлжээ. Эхлээд $\\sigma$-г олоорой.", "The distance was multiplied by the $z$-score. Find $\\sigma$ first."))],
             (f"$\\sigma = \\frac{{{d}}}{{{n_(z)}}} = {n_(s)}$. $z = \\frac{{{e}}}{{{n_(s)}}} = {n_(v)}$. Дунджийг мэдэх шаардлагагүй.", f"$\\sigma = \\frac{{{d}}}{{{n_(z)}}} = {n_(s)}$. $z = \\frac{{{e}}}{{{n_(s)}}} = {n_(v)}$. The mean is not needed."),
             ("Эхний онооноос $\\sigma$ хэд болохыг олоорой.", "Find $\\sigma$ from the first result."), [eq(f"{e}/({d}/{S(z)})", v)])


@EE.kind("multi-step", 2, [((-5, -2, -1, 1, 7), 4, 4), ((-6, -3, 1, 3, 5), 4, 0), ((-5, -3, -1, 3, 6), 4, 3)])
def _(t, s, j):
    z = [Q(v, s) for v in t]
    assert sum(z) == 0 and sum(v * v for v in z) == len(z)  # such scores exist: mean 0, standard deviation 1
    nm = (ANU, BAT, SARAA, ("Дорж", "Dorj"), ("Оюу", "Oyu"))
    who = {4: "Оюугийн", 0: "Анугийн", 3: "Доржийн"}[j]
    T = [table([h, *[a[k] for a in nm]], [["$z$", *["?" if i == j else N(v) for i, v in enumerate(z)]]]) for k, h in enumerate(("Сурагч", "Pupil"))]
    others = [v for i, v in enumerate(z) if i != j]
    rest, top = sum(others), max(others, key=abs)
    return P(f"Таван сурагчийн онооны $z$ утгыг яг энэ таван онооны дундаж, стандарт хазайлтаар олж хүснэгтэд бичив. {who} $z$ утгыг олоорой.{T[0]}", f"The $z$-scores of five pupils were found with the mean and the standard deviation of these same five scores. Find {nm[j][1]}'s $z$-score.{T[1]}",
             N(z[j]), [(N(rest), "sign"), ("$0$", "zero", ("Бүх $z$ утгын нийлбэр нь тэг. Энэ нэг утга тэг байх албагүй.", "It is the sum of all the $z$-scores that is zero, not this one.")), (N(-top), "opposite-of-one", ("Өөр нэг $z$ утгын эсрэг тоог л авчээ.", "That is just the opposite of one of the other $z$-scores."))],
             (f"Дунджаас зөрөх зөрүүнүүдийн нийлбэр тэг тул $z$ утгуудын нийлбэр ч тэг. Бусад дөрвийн нийлбэр {N(rest)}, дутуу нь {N(z[j])}.", f"The deviations from the mean add up to zero, so the $z$-scores do too. The other four add up to {N(rest)}, so the missing one is {N(z[j])}."),
             ("Дунджаас зөрөх зөрүүнүүдийн нийлбэр хэд байдаг вэ?", "What do the deviations from the mean always add up to?"), [eq("+".join(S(v) for v in z), 0)])


@EE.kind("compare", 2, [((70, 10, 90, 75), (50, 4, 48, 60)), ((60, 8, 56, 72), (40, 5, 50, 35)), ((80, 5, 85, 75), (65, 10, 60, 85))])
def _(a, b):
    (m1, s1, x1, y1), (m2, s2, x2, y2) = a, b
    bat, anu = Q(x1 - m1, s1) + Q(x2 - m2, s2), Q(y1 - m1, s1) + Q(y2 - m2, s2)
    raw = {BAT: x1 + x2, ANU: y1 + y2}
    (win, v), (lose, u) = sorted(((BAT, bat), (ANU, anu)), key=lambda t: -t[1])
    assert v != u
    T = [table([h, "$\\mu$", "$\\sigma$", p, q], [[r, *map(N, (m1, s1, x1, y1))], [t, *map(N, (m2, s2, x2, y2))]]) for h, p, q, r, t in (("Хичээл", "Бат", "Ану", "Математик", "Физик"), ("Subject", "Bat", "Anu", "Maths", "Physics"))]
    return P(f"Олимпиадын багт хоёр хичээлийн $z$ утгын нийлбэр нь их сурагчийг авна. Бат, Ану хоёрын хэн нь багт орох вэ? Нэр ба $z$ утгуудынх нь нийлбэрийг бичээрэй.{T[0]}", f"A place in a team goes to the pupil whose $z$-scores in two subjects have the greater sum. Who gets the place, Bat or Anu? Write the name and the sum of that pupil's $z$-scores.{T[1]}",
             named(win, v), [(named(lose, u), "wrong-name", ("Нөгөө сурагчийн нийлбэр үүнээс их.", "The other pupil has a greater sum.")), (named(win, raw[win]), "raw-sum", ("Энэ нь оноонуудын нийлбэр. Эхлээд оноо бүрийг стандартчилна.", "That is the sum of the scores. Each score has to be standardized first.")),
                             (named(lose, v), "name", ("Нийлбэр зөв, харин өөр сурагчийнх.", "The sum is right, but it belongs to the other pupil."))],
             (f"Бат: $\\frac{{{x1} - {m1}}}{{{s1}}} + \\frac{{{x2} - {m2}}}{{{s2}}} = {n_(bat)}$. Ану: $\\frac{{{y1} - {m1}}}{{{s1}}} + \\frac{{{y2} - {m2}}}{{{s2}}} = {n_(anu)}$.", f"Bat: $\\frac{{{x1} - {m1}}}{{{s1}}} + \\frac{{{x2} - {m2}}}{{{s2}}} = {n_(bat)}$. Anu: $\\frac{{{y1} - {m1}}}{{{s1}}} + \\frac{{{y2} - {m2}}}{{{s2}}} = {n_(anu)}$."),
             ("Хичээл бүрийн оноог тэр хичээлийн дундаж, стандарт хазайлтаар стандартчилаарай.", "Standardize each score with the mean and the standard deviation of its own subject."),
             [eq(f"Rational({x1}-{m1},{s1})+Rational({x2}-{m2},{s2})", bat), eq(f"Rational({y1}-{m1},{s1})+Rational({y2}-{m2},{s2})", anu), f"{S(v)} > {S(u)}"])


@EE.kind("multi-step", 2, [(70, 10, Q(8, 5), 74, 8), (60, 5, Q(2), 55, 6), (40, 8, Q(-3, 2), 30, 5)])
def _(m, s, z, m2, s2):
    x = m + z * s
    v = (x - m2) / s2
    back = f"{m} + {neg(z)} \\cdot {s} = {n_(x)}"
    return P(f"Анугийн $z$ утга {N(z)} гэж гарсан байв. Гэвч тооцоонд дунджийг {N(m)}, стандарт хазайлтыг {N(s)} гэж буруу авчээ. Зөв нь {N(m2)} ба {N(s2)}. Анугийн оноо зөв байсан. Зөв $z$ утгыг олоорой.", f"Anu's $z$-score was found to be {N(z)}, but the mean {N(m)} and the standard deviation {N(s)} used for it were wrong. The right ones are {N(m2)} and {N(s2)}. Anu's score itself was right. Find the right $z$-score.",
             N(v), [(N(z), "unchanged", ("Дундаж, стандарт хазайлт өөрчлөгдсөн тул $z$ утга ч өөр болно.", "The mean and the standard deviation have changed, so the $z$-score changes.")), (N(x), "raw", ("Энэ нь Анугийн оноо. Одоо стандартчилаарай.", "That is Anu's score. Now standardize it.")),
                    (N(x - m2), "not-divided", ("Стандарт хазайлтад хуваагаагүй байна.", "It was not divided by the standard deviation.")), (N(-v), "sign")],
             (f"Оноо нь ${back}$. Зөв утга $z = \\frac{{{n_(x)} - {m2}}}{{{s2}}} = {n_(v)}$.", f"The score is ${back}$. The right value is $z = \\frac{{{n_(x)} - {m2}}}{{{s2}}} = {n_(v)}$."),
             ("Эхлээд буруу тоонуудаар нь оноог буцааж олоорой.", "First use the wrong numbers to get the score back."), [eq(f"({m}+{S(z)}*{s}-{m2})/{s2}", v)])


@EE.kind("modelling", 3, [(60, 8, 50, 10), (40, 5, 100, 15), (70, 10, 500, 100)])
def _(m, s, M, t):
    a = Q(t, s)
    b = M - a * m
    f = lambda a, b: f"$T = {'' if a == 1 else n_(a)}x {'-' if b < 0 else '+'} {n_(abs(b))}$"
    assert all((a * x + b - M) / t == Q(x - m, s) for x in (m, m + s, m - 3 * s))
    return P(f"Шалгалтын $x$ онооны дундаж {N(m)}, стандарт хазайлт {N(s)}. Шинэ $T$ онооны дундаж {N(M)}, стандарт хазайлт {N(t)} байх ба сурагч бүрийн $z$ утга хэвээр үлдэнэ. $T$-г $T = ax + b$ хэлбэрээр бичээрэй.", f"Test scores $x$ have mean {N(m)} and standard deviation {N(s)}. New scores $T$ are to have mean {N(M)} and standard deviation {N(t)}, and every pupil keeps the same $z$-score. Write $T$ in the form $T = ax + b$.",
             f(a, b), [(f(a, Q(M)), "mean-not-removed", ("Хуучин дунджийг хасаагүй байна. $x$-ийн оронд хуучин дунджийг тавьж шалгаарай.", "The old mean was not taken away. Test it by putting the old mean in for $x$.")), (f(Q(1), Q(M - m)), "shift-only", ("Зөвхөн дундаж нь таарна. Стандарт хазайлт хуучнаараа үлдэнэ.", "Only the mean fits. The standard deviation stays as it was.")),
                       (f(Q(t), Q(M - t * m)), "sd-not-divided", ("Хуучин стандарт хазайлтад хуваагаагүй байна.", "It was not divided by the old standard deviation."))],
             (f"$\\frac{{T - {M}}}{{{t}}} = \\frac{{x - {m}}}{{{s}}}$ тул $T = {M} + {n_(a)}(x - {m})$. Хаалт нээвэл {f(a, b)}.", f"$\\frac{{T - {M}}}{{{t}}} = \\frac{{x - {m}}}{{{s}}}$, so $T = {M} + {n_(a)}(x - {m})$. Opening the brackets gives {f(a, b)}."),
             ("Хоёр шкал дээрх $z$ утгыг тэнцүүлээрэй.", "Set the $z$-scores on the two scales equal."), [eq(f"{S(a)}*{m}+({S(b)})", M), eq(f"{S(a)}*{s}", t)])


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Хэвийн муруйн хэсгүүд", "Slices of the normal curve"),
          ("Эмпирик дүрэм: хэвийн тархалтын $68\\%$ нь дунджаас $1\\sigma$, $95\\%$ нь $2\\sigma$, $99.7\\%$ нь $3\\sigma$ зайд багтана. Хувь бүр ойролцоо.", "Empirical rule: $68\\%$ of a normal distribution is within $1\\sigma$ of the mean, $95\\%$ within $2\\sigma$ and $99.7\\%$ within $3\\sigma$. All the percents are approximate."),
          ("Хэвийн муруйг $\\sigma$ өргөнтэй зурвасуудад хувааж, хувийг нь нэмэх, хасах.", "Cut the normal curve into strips one $\\sigma$ wide and add or subtract their percents."),
          ("Дунджаас нэг тийш зурвасуудын хувь $34$, $13.5$, $2.35$. Ноорог зураад асуусан хэсгийг будна.", "Going out from the mean on one side the strips hold $34$, $13.5$ and $2.35$ percent. Sketch the curve and shade what is asked."))


@FF.kind("figure", 1, [(60, 10, [(None, -1), (2, None)]), (80, 5, [(-2, -1), (1, 2)]), (40, 4, [(None, -2), (0, 1)])])
def _(m, s, sh):
    v = [share(*q) for q in sh]
    p = sum(v)
    return P(f"Хэвийн муруйн дундаж {N(m)}, стандарт хазайлт {N(s)}. Будсан хоёр хэсэгт нийлээд утгуудын ойролцоогоор хэдэн хувь нь байх вэ? {ER[0]}", f"The normal curve has mean {N(m)} and standard deviation {N(s)}. About what percent of the values are in the two shaded parts together? {ER[1]}",
             pc(p), [(pc(max(v)), "one-part", ("Зөвхөн нэг хэсгийг тооцжээ.", "Only one of the two parts was counted.")), (pc(100 - p), "unshaded", ("Энэ нь будаагүй хэсгийн хувь.", "That is the percent of the part that is not shaded.")),
                     (pc(2 * p), "both-sides", ("Дүрмийн хувь дунджийн хоёр талыг хамардаг. Тэгш хэмээр хагаслаагүй байна.", "The percents of the rule cover both sides of the mean. They were not halved."))],
             (f"Хэсгүүдийн хил дунджаас бүтэн тооны $\\sigma$ зайд байна. Хувь нь {pc(v[0])} ба {pc(v[1])}. ${n_(v[0])} + {n_(v[1])} = {n_(p)}$.", f"The edges are whole numbers of $\\sigma$ from the mean. The parts hold {pc(v[0])} and {pc(v[1])}. ${n_(v[0])} + {n_(v[1])} = {n_(p)}$."),
             ("Хэсэг бүрийн хил дунджаас хэдэн $\\sigma$ зайд байна вэ?", "How many $\\sigma$ from the mean are the edges of each part?"), [eq(f"{S(v[0])}+{S(v[1])}", p)], fig=bell(m, s, VALUE, shade=[tuple(None if e is None else m + e * s for e in q) for q in sh]))


@FF.kind("compare", 2, [(60, 10, [(0, 1), (1, None), (1, 2), (None, -2)]), (100, 20, [(1, 2), (-1, 0), (2, None), (None, -1)]), (45, 5, [(None, -1), (-2, -1), (None, 0), (0, 1)])])
def _(m, s, zs):
    v = [share(*q) for q in zs]
    o = [i for i in sorted(range(4), key=lambda i: v[i])]
    assert len(set(v)) == 4

    def tx(q):
        a, b = (None if e is None else m + e * s for e in q)
        return f"$x > {a}$" if b is None else f"$x < {b}$" if a is None else f"${a} < x < {b}$"
    T = [table([h, k], [[f"${'ABCD'[i]}$", tx(q)] for i, q in enumerate(zs)]) for h, k in (("Хэсэг", "Утга"), ("Part", "Values"))]
    ch = lambda *t: "$" + " < ".join("ABCD"[o[i]] for i in t) + "$"
    each = lambda: ", ".join(f"${'ABCD'[i]}$: {pc(v[i])}" for i in range(4))
    w = sorted(v)
    return P(f"Хэвийн тархалтын дундаж {N(m)}, стандарт хазайлт {N(s)}. Хүснэгтийн дөрвөн хэсэгт ногдох хувь өөр өөр. Хэсгүүдийн үсгийг хувь нь өсөх дарааллаар $<$ тэмдгээр холбож бичээрэй. {ER[0]}{T[0]}", f"A normal distribution has mean {N(m)} and standard deviation {N(s)}. The four parts in the table hold different percents of the values. Write their letters in increasing order of these percents, joined by $<$. {ER[1]}{T[1]}",
             ch(0, 1, 2, 3), [(ch(0, 2, 1, 3), "wrong-order"), (ch(3, 2, 1, 0), "reversed", ("Буурах дарааллаар бичжээ.", "That is decreasing order.")), (ch(0, 1, 3, 2), "wrong-order")],
             (f"{each()}. Иймээс {ch(0, 1, 2, 3)}.", f"{each()}. So {ch(0, 1, 2, 3)}."),
             ("Нээлттэй сүүл ба хоёр талаасаа хязгаартай зурвасыг ялгаарай.", "Tell an open tail from a strip with two ends."), [f"{S(a)} < {S(b)}" for a, b in zip(w, w[1:])])


@FF.kind("multi-step", 2, [(170, 6, 1, 1, None), (50, 8, -1, None, -2), (64, 7, 1, 1, 2)])
def _(m, s, side, z1, z2):
    p = share(z1, z2)
    r = 2 * p
    a, b = (None if e is None else m + e * s for e in (z1, z2))
    t = (f"{D(a, 'abl')} их", f"greater than {N(a)}") if b is None else (f"{D(b, 'abl')} бага", f"less than {N(b)}") if a is None else (f"{N(a)} ба {N(b)} хоёрын хооронд", f"between {N(a)} and {N(b)}")
    h = (f"{D(m, 'abl')} {'их' if side > 0 else 'бага'}", f"{'greater' if side > 0 else 'less'} than {N(m)}")
    return P(f"Хэвийн тархалтын дундаж {N(m)}, стандарт хазайлт {N(s)}. Зөвхөн {h[0]} утгуудыг авч үзье. Тэдний ойролцоогоор хэдэн хувь нь {t[0]} байх вэ? {ER[0]}", f"A normal distribution has mean {N(m)} and standard deviation {N(s)}. Look only at the values {h[1]}. About what percent of them are {t[1]}? {ER[1]}",
             pc(r), [(pc(p), "of-all", ("Энэ нь бүх утгаас тооцсон хувь. Одоо зөвхөн тэн хагасыг нь авч үзэж байна.", "That is the percent of all the values. Now only half of them are looked at.")), (pc(p / 2), "halved", ("Хоёр дахин бага болгожээ. Авч үзэх бүлэг жижгэрсэн тул хувь өснө.", "It was halved. The group looked at is smaller, so the percent gets larger.")),
                     (pc(100 - r), "complement", ("Энэ нь тэр хагасын үлдсэн хэсгийн хувь.", "That is the rest of that half."))],
             (f"Бүх утгын {pc(p)} нь {t[0]}, {pc(50)} нь {h[0]}. $\\frac{{{n_(p)}}}{{50}} \\cdot 100 = {n_(r)}$.", f"{pc(p)} of all the values are {t[1]}, and {pc(50)} are {h[1]}. $\\frac{{{n_(p)}}}{{50}} \\cdot 100 = {n_(r)}$."),
             ("Авч үзэж буй бүлэгт бүх утгын хэдэн хувь нь орох вэ?", "What percent of all the values are in the group looked at?"), [eq(f"{S(p)}/50*100", r)])


@FF.kind("multi-step", 2, [(1010, 8, 1000), (60, 8, 80), (40, 6, 43)])
def _(m, s, x):
    z = Q(x - m, s)
    f, below = math.floor(z), m == 1010
    lo, hi = (CUM[f], CUM[f + 1]) if below else (100 - CUM[f + 1], 100 - CUM[f])
    other = (100 - hi, 100 - lo)
    near = (CUM[-3], CUM[-2]) if below else (100 - CUM[2], 100 - CUM[1])
    real = phi(z) if below else 100 - phi(z)
    assert z.q > 1 and float(lo) < real < float(hi) and near != (lo, hi)
    st = {1010: (f"Савласан гурилын жин (грамм) хэвийн тархалттай, дундаж {N(m)}, стандарт хазайлт {N(s)}. {D(x, 'abl')} хөнгөн савлагааны хувь", f"The weights of some packets of flour, in grams, are normal with mean {N(m)} and standard deviation {N(s)}. The percent of packets lighter than {N(x)}"),
          60: (f"Шалгалтын оноо хэвийн тархалттай, дундаж {N(m)}, стандарт хазайлт {N(s)}. {D(x, 'abl')} дээш оноо авсан сурагчдын хувь", f"The scores on a test are normal with mean {N(m)} and standard deviation {N(s)}. The percent of pupils who scored above {N(x)}"),
          40: (f"Замд явах хугацаа (минут) хэвийн тархалттай, дундаж {N(m)}, стандарт хазайлт {N(s)}. {D(x, 'abl')} удаан явсан өдрүүдийн хувь", f"The time of a journey, in minutes, is normal with mean {N(m)} and standard deviation {N(s)}. The percent of days on which it takes longer than {N(x)}")}[m]
    return P(f"{st[0]} ямар хоёр тооны хооронд байх вэ? Эмпирик дүрэм ($68\\%$, $95\\%$, $99.7\\%$) зөвхөн бүтэн тооны $\\sigma$ зайд хувь өгдөг тул хамгийн ойрын хоёр хувийг авна. Багыг нь $a$, ихийг нь $b$ гээд $(a,\\ b)$ хосыг $\\%$ тэмдэггүй бичээрэй.", f"{st[1]} lies between what two numbers? The empirical rule ($68\\%$, $95\\%$, $99.7\\%$) gives percents only at whole numbers of $\\sigma$, so take the two nearest percents, $a$ the smaller and $b$ the greater. Write the pair $(a,\\ b)$ without the $\\%$ sign.",
             pair(lo, hi), [(pair(*other), "other-side", ("Энэ нь хилийн нөгөө талын хувь.", "Those are the percents on the other side of the limit.")), (pair(*near), "neighbour", ("Хил нь өөр хоёр бүтэн $z$ утгын хооронд байна. $z$ утгыг дахин олоорой.", "The limit is between two other whole values of $z$. Find its $z$-score again.")),
                            (pair(2 * lo, 2 * hi), "two-tails", ("Энэ хоёр хувь хоёр сүүлийг нийлүүлж тооцсон.", "Those two percents take both tails together."))],
             (f"$z = \\frac{{{x} - {m}}}{{{s}}} = {n_(z)}$. Энэ нь {N(f)} ба {N(f + 1)} хоёрын хооронд. Асуусан талд тэдэнд {pc(lo)} ба {pc(hi)} харгалзана.", f"$z = \\frac{{{x} - {m}}}{{{s}}} = {n_(z)}$. This is between {N(f)} and {N(f + 1)}. On the side asked for the percents are {pc(lo)} and {pc(hi)}."),
             ("$z$ утгыг олоод, хажуугийн хоёр бүтэн $z$ дээрх хувийг бодоорой.", "Find the $z$-score, then the percents at the whole values of $z$ on both sides of it."), [f"{f} < Rational({x}-{m},{s})", f"Rational({x}-{m},{s}) < {f + 1}", f"{S(lo)} < {S(hi)}"])


@FF.kind("figure", 2, [(20, 4, [2, 4, 10, 16, 18, 18, 16, 10, 4, 2], 2), (100, 5, [1, 2, 5, 8, 9, 9, 8, 5, 2, 1], 1), (0, 2, [4, 8, 20, 32, 36, 36, 32, 20, 8, 4], 4)])
def _(lo, w, c, st):
    n, m, s, k = sum(c), lo + 5 * w, 2 * w, sum(c[3:7])
    assert Q(100 * k, n) == 68 and c == c[::-1]
    t = pair
    return P(f"Гистограммд {N(n)} хэмжилтийг үзүүлэв. Хэлбэр нь хонхтой төстэй, голынхоо хувьд тэгш хэмтэй. $\\mu$ нь дундаж бөгөөд хэмжилтийн яг $68\\%$ нь $\\mu - \\sigma$ ба $\\mu + \\sigma$ хоёрын хооронд байна. Энэ хоёр хил интервалын зах дээр таарна. $(\\mu,\\ \\sigma)$ хосыг бичээрэй.", f"The histogram shows {N(n)} readings. Its shape is like a bell, symmetric about its middle. $\\mu$ is the mean, and exactly $68\\%$ of the readings are between $\\mu - \\sigma$ and $\\mu + \\sigma$. Both of these limits are interval ends. Write the pair $(\\mu,\\ \\sigma)$.",
             t(m, s), [(t(m, w), "bar-width", ("Нэг баганын өргөнийг авчээ. Энэ хэсэгт $68\\%$ хүрэхгүй.", "The width of one bar was used. That part holds less than $68\\%$.")), (t(m, 2 * s), "full-width", ("Зурвасын бүтэн өргөнийг авчээ. $\\sigma$ нь голоос зах хүртэлх зай.", "The full width of the band was used. $\\sigma$ is the distance from the middle to its edge.")),
                       (t(lo, s), "left-end", ("Дундаж гистограммын голд байна. Зүүн захад биш.", "The mean is in the middle of the histogram, not at its left end."))],
             (f"Гол нь {N(m)}. {D(n, 'gen')} $68\\%$ нь {N(k)}. Голын дөрвөн багана ${J(c[3:7])} = {k}$ бөгөөд {D(m - s, 'abl')} {N(m + s)} хүртэл үргэлжилнэ. $\\sigma = {m + s} - {m} = {s}$.", f"The middle is {N(m)}. $68\\%$ of {N(n)} is {N(k)}. The four middle bars hold ${J(c[3:7])} = {k}$ and go from {N(m - s)} to {N(m + s)}. $\\sigma = {m + s} - {m} = {s}$."),
             ("Голоос хоёр тийш тэнцүү хэмжээгээр тэлж, баганын өндрийг нэмээрэй.", "Go out from the middle by the same amount both ways, adding the bars."), [eq(f"100*({J(c[3:7])})/({J(c)})", 68)], fig=hist(lo, w, c, VALUE, COUNT, yStep=st))


@FF.kind("reverse", 2, [(24, Q(5, 2), 0), (80, Q(16), 1), (18, Q(5), 2)])
def _(k, p, i):
    assert p == (share(None, -2), share(1, None), share(None, -2) + share(2, None))[i]
    n = k / p * 100
    assert n.q == 1
    st = [(f"Нэг үйлдвэрийн савлагаан дахь сүүний хэмжээ хэвийн тархалттай. {N(k)} савлагаанд $\\mu - 2\\sigma$ хэмжээнээс бага сүү орсон байв. Нийт ойролцоогоор хэдэн савлагаа байсан бэ?", f"The amount of milk in the cartons of a dairy is normal. {N(k)} of the cartons hold less than $\\mu - 2\\sigma$. About how many cartons are there in all?"),
          (f"Шалгалтын оноо хэвийн тархалттай. {N(k)} сурагч $\\mu + \\sigma$ онооноос дээш авчээ. Нийт ойролцоогоор хэдэн сурагч шалгалт өгсөн бэ?", f"The scores on a test are normal. {N(k)} pupils scored above $\\mu + \\sigma$. About how many pupils took the test?"),
          (f"Боолтны урт хэвийн тархалттай. Дунджаас $2\\sigma$-аас их зөрсөн, өөрөөр хэлбэл хэт богино эсвэл хэт урт {N(k)} боолт гарчээ. Нийт ойролцоогоор хэдэн боолт байсан бэ?", f"The lengths of some bolts are normal. {N(k)} of the bolts differ from the mean by more than $2\\sigma$, so they are too short or too long. About how many bolts are there in all?")][i]
    bad = p / 2 if i == 2 else 2 * p
    return P(f"{st[0]} {ER[0]}", f"{st[1]} {ER[1]}", N(n), [(N(k / bad * 100), "tail-choice", ("Нэг сүүл, хоёр сүүлийн алийг нь асууж байгааг дахин уншаарай.", "Read again whether one tail or both tails are meant.")), (N(2 * k), "half", ("Энэ хэсэг нийтийн тал нь биш.", "This part is not half of the whole.")),
                                                             (N(n - k), "rest", ("Энэ нь үлдсэн хэсгийн тоо. Нийтийг асуусан.", "That is the number of the others. The total was asked for."))],
             (f"Тоолсон хэсэг нийтийн {pc(p)}. $\\frac{{{k} \\cdot 100}}{{{n_(p)}}} = {n_(n)}$.", f"The part that was counted is {pc(p)} of the whole. $\\frac{{{k} \\cdot 100}}{{{n_(p)}}} = {n_(n)}$."),
             ("Тоолсон хэсэг нийтийн хэдэн хувь вэ?", "What percent of the whole was counted?"), [eq(f"{n}*{S(p)}/100", k)])


@FF.kind("figure", 3, [(50, 10, 1, 200, 300, (20, 100)), (30, 5, 2, 400, 600, (15, 65)), (40, 5, 1, 500, 250, (25, 65))])
def _(m, s, h, na, nb, ax):
    m2, cut = m + 2 * h * s, m + h * s
    p = share(h, None)
    k, a, b = Q(p * (na + nb), 100), Q(p * na, 100), Q(p * nb, 100)
    assert k.q == 1 and abs((cut - m) - (m2 - cut)) == 0  # equal curves cross midway between their means
    hs = "\\sigma" if h == 1 else f"{h}\\sigma"
    return P(f"{N(na)} ширхэг $A$ төрлийн, {N(nb)} ширхэг $B$ төрлийн үр холилджээ. Төрөл бүрийн үрийн жин (мг) хэвийн тархалттай, стандарт хазайлт нь хоёуланд {N(s)}. Зурагт зүүн муруй нь $A$, баруун муруй нь $B$. Муруйнуудын огтлолцсон жингээс хөнгөн үрийг $A$, хүндийг $B$ гэж ялгавал ойролцоогоор хэдэн үр буруу ялгагдах вэ? {ER[0]}",
             f"{N(na)} seeds of kind $A$ and {N(nb)} seeds of kind $B$ are mixed. The weights of the seeds of each kind, in mg, are normal, both with standard deviation {N(s)}. In the figure the left curve is $A$ and the right one is $B$. Seeds lighter than the weight where the curves cross are sorted as $A$, heavier ones as $B$. About how many seeds are sorted wrongly? {ER[1]}",
             N(k), [(N(a), "one-kind", ("Зөвхөн $A$ төрлийн буруу ялгагдсан үрийг тоолжээ.", "Only the wrongly sorted seeds of kind $A$ were counted.")), (N(b), "one-kind-b", ("Зөвхөн $B$ төрлийн буруу ялгагдсан үрийг тоолжээ.", "Only the wrongly sorted seeds of kind $B$ were counted.")), (N(2 * k), "two-tails", ("Төрөл бүрийн зөвхөн нэг сүүл нь хилийн буруу талд байна.", "Only one tail of each kind is on the wrong side of the limit."))],
             (f"Дунджууд {N(m)} ба {N(m2)}, муруйнууд {N(cut)} дээр огтлолцоно. Энэ нь дундаж бүрээс ${hs}$ зайд. Төрөл бүрийн {pc(p)} нь буруу талд орно: ${n_(a)} + {n_(b)} = {n_(k)}$.", f"The means are {N(m)} and {N(m2)} and the curves cross at {N(cut)}. This is ${hs}$ from each mean. {pc(p)} of each kind is on the wrong side: ${n_(a)} + {n_(b)} = {n_(k)}$."),
             ("Огтлолцол нь муруй бүрийн дунджаас хэдэн $\\sigma$ зайд байгааг зургаас олоорой.", "Read from the figure how many $\\sigma$ the crossing is from each mean."), [eq(f"{S(p)}*({na}+{nb})/100", k)], fig=bell(m, s, ("Жин (мг)", "Weight (mg)"), others=[(m2, s)], x=ax, step=s))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Утга, хувь, перцентиль хооронд шилжих", "Between values, percents and percentiles"),
         ("Эмпирик дүрэм: хэвийн тархалтын $68\\%$ нь дунджаас $1\\sigma$, $95\\%$ нь $2\\sigma$, $99.7\\%$ нь $3\\sigma$ зайд багтана.", "Empirical rule: $68\\%$ of a normal distribution is within $1\\sigma$ of the mean, $95\\%$ within $2\\sigma$ and $99.7\\%$ within $3\\sigma$."),
         ("Хувиас хилийг, хилээс хувийг олж, шийдвэр гаргах.", "Find a limit from a percent and a percent from a limit, and use them to decide."),
         ("Хэвийн тархалтад $P_{16}$, $P_{50}$, $P_{84}$, $P_{97.5}$ нь $z = -1,\\ 0,\\ 1,\\ 2$ дээр байна. Дараа нь $x = \\mu + z \\cdot \\sigma$.", "In a normal distribution $P_{16}$, $P_{50}$, $P_{84}$ and $P_{97.5}$ are at $z = -1,\\ 0,\\ 1,\\ 2$. Then $x = \\mu + z \\cdot \\sigma$."))


@G.kind("multi-step", 2, [(62, 9, 1), (70, 8, 3), (54, 12, 2)])
def _(m, s, i):
    pp = (Q(5, 2), Q(27, 2), Q(34), Q(34), Q(16))
    g, up = f"${'ABCDE'[i]}$", sum(pp[:i + 1])
    z = ATZ[100 - up]
    x = m + z * s
    assert sum(pp) == 100
    T = [table([h, *[f"${c}$" for c in "ABCDE"]], [[r, *map(pc, pp)]]) for h, r in (("Дүн", "Сурагч"), ("Grade", "Pupils"))]
    w = [m + k * s for k in (z + 1, z - 1, 2 if z != 1 else -1) if m + k * s != x]
    no = ("Энэ нь өөр дүнгийн хил. Тухайн дүн хүртэлх хувиудыг дээрээс нь нэмээрэй.", "That is the limit of another grade. Add the percents from the top down to this grade.")
    calc = f"{m} + {neg(z)} \\cdot {s} = {x}"
    return P(f"Шалгалтын оноо хэвийн тархалттай, дундаж {N(m)}, стандарт хазайлт {N(s)}. Хамгийн өндөр онооноос эхлэн дүнг хүснэгтийн хувиар тавина. {g} дүн авах хамгийн бага оноог олоорой. {ER[0]}{T[0]}", f"The scores on a test are normal with mean {N(m)} and standard deviation {N(s)}. Grades are given by the percents in the table, starting from the highest scores. Find the lowest score that gets a {g}. {ER[1]}{T[1]}",
             N(x), [(N(v), "wrong-limit", no) for v in w] + [(N(x + s // 2), "arith")],
             (f"{g} буюу түүнээс дээш дүнг ${' + '.join(map(n_, pp[:i + 1]))} = {n_(up)}$ хувь нь авна. Дээр нь ийм хувь байх хил $z = {z}$. ${calc}$.", f"A grade of {g} or better goes to ${' + '.join(map(n_, pp[:i + 1]))} = {n_(up)}$ percent. The limit with that percent above it is $z = {z}$. ${calc}$."),
             ("Энэ дүн ба түүнээс дээш дүнгийн хувийг нэмээрэй.", "Add the percents of this grade and of the better ones."), [eq("+".join(S(v) for v in pp[:i + 1]), 100 - CUM[z]), eq(f"{m}+({z})*{s}", x)])


@G.kind("reverse", 2, [(-1, 2, 24), (-2, 1, 27), (0, 2, 14)])
def _(a, b, d):
    k = b - a
    s = Q(d, k)
    assert s.q == 1
    pa, pb = n_(CUM[a]), n_(CUM[b])
    return P(f"Насанд хүрсэн хүмүүсийн нэг бүлгийн пульс (минутад цохилтын тоо) хэвийн тархалттай. Болдын пульс $P_{{{pa}}}$, Туяагийнх $P_{{{pb}}}$ дээр байна. Хоёрын пульс {D(d, 'ins')} зөрнө. Стандарт хазайлтыг олоорой. {ER[0]}", f"The pulse rates of a group of adults, in beats per minute, are normal. Bold's rate is at $P_{{{pa}}}$ and Tuya's is at $P_{{{pb}}}$. The two rates differ by {N(d)}. Find the standard deviation. {ER[1]}",
             N(s), [(N(d), "one-sd-assumed", (f"Хоёр байрлалын хооронд нэг биш, {N(k)} $\\sigma$ багтана.", f"Not one but {N(k)} $\\sigma$ lie between the two places.")), (N(Q(d, 4)) , "wrong-steps", ("Хоёр байрлалын хооронд дөрвөн $\\sigma$ гэж үзжээ. Перцентилүүдийн $z$ утгыг дахин олоорой.", "Four $\\sigma$ were taken between the two places. Find the $z$-scores of the percentiles again.")),
                    (N(s * 2), "doubled", ("Хоёр дахин их гарчээ. Перцентилүүдийн $z$ утгыг дахин олоорой.", "That is twice as large. Find the $z$-scores of the percentiles again.")), (N(s + 1), "arith")],
             (f"$P_{{{pa}}}$ нь $z = {a}$, $P_{{{pb}}}$ нь $z = {b}$. Хооронд нь ${b} - {neg(a)} = {k}$ ширхэг $\\sigma$ багтана. $\\sigma = \\frac{{{d}}}{{{k}}} = {n_(s)}$.", f"$P_{{{pa}}}$ is at $z = {a}$ and $P_{{{pb}}}$ at $z = {b}$. Between them there are ${b} - {neg(a)} = {k}$ steps of $\\sigma$. $\\sigma = \\frac{{{d}}}{{{k}}} = {n_(s)}$."),
             ("Перцентиль бүрийг $z$ утга болгоорой.", "Turn each percentile into a $z$-score."), [eq(f"{s}*({b}-({a}))", d)])


@G.kind("modelling", 3, [(30, 8, 38, 3, 2), (25, 5, 20, 9, 2), (40, 6, 35, 10, 1)])
def _(m1, s1, m2, s2, z):
    p = share(z, None)
    a, b = m1 + z * s1, m2 + z * s2
    assert a != b
    (w, x, sw), (l, y, _s) = sorted((("I", a, s1), ("II", b, s2)), key=lambda t: t[1])
    T = [table([h, "$\\mu$", "$\\sigma$"], [["I", N(m1), N(s1)], ["II", N(m2), N(s2)]]) for h in ("Зам", "Route")]
    t = lambda r, v: f"{r}, {N(v)}"
    return P(f"Сургууль хүрэх хоёр замын хугацаа (минут) хэвийн тархалттай. Хоцрох магадлал ойролцоогоор {pc(p)}-иас хэтрэхгүй байх ёстой. Хамгийн орой гарч болох замын дугаарыг, мөн хичээл эхлэхээс хэдэн минутын өмнө гарахыг бичээрэй. {ER[0]}{T[0]}",
             f"The times of two routes to school, in minutes, are normal. The chance of being late must be no more than about {pc(p)}. Write the number of the route that lets you leave latest, and how many minutes before the lesson you leave. {ER[1]}{T[1]}",
             t(w, x), [(t(l, y), "wrong-route", ("Энэ замаар явбал илүү эрт гарах хэрэгтэй болно.", "With this route you have to leave earlier.")), (t("I" if m1 < m2 else "II", min(m1, m2)), "mean-only", ("Дундаж хугацааны өмнө гарвал өдрүүдийн талд нь хоцорно.", "Leaving only the mean time before means being late on half of the days.")),
                       (t(w, x + sw), "one-sd-more", ("Нэг $\\sigma$ илүү авчээ. Ийм эрт гарах шаардлагагүй.", "One $\\sigma$ too many was added. There is no need to leave so early."))],
             (f"Дээд сүүлд {pc(p)} байх хил $z = {z}$. I: ${m1} + {z} \\cdot {s1} = {a}$. II: ${m2} + {z} \\cdot {s2} = {b}$. Бага нь {t(w, x)}.", f"The limit with {pc(p)} above it is $z = {z}$. I: ${m1} + {z} \\cdot {s1} = {a}$. II: ${m2} + {z} \\cdot {s2} = {b}$. The smaller one is {t(w, x)}."),
             ("Зам бүрд хугацааны дээд сүүлийн хилийг олоорой.", "For each route find the limit of the upper tail of its times."), [eq(f"{m1}+{z}*{s1}", a), eq(f"{m2}+{z}*{s2}", b), f"{x} < {y}"])


@G.kind("compare", 3, [(6, 1, 2), (12, 1, 3), (9, 2, 3)])
def _(d, a, b):
    in_ = {1: Q(68), 2: Q(95), 3: Q(997, 10)}
    r, s1, s2 = Q(b, a), Q(d, a), Q(d, b)
    assert all(abs(2 * phi(k) - 100 - float(v)) < .5 for k, v in in_.items())
    ks = lambda k: "\\sigma" if k == 1 else f"{k}\\sigma"
    return P(f"Машины савласан цайны жин хэвийн тархалттай. Одоо хайрцагны {pc(in_[a])} нь дунджаас {N(d)} граммаас ихгүй зөрдөг. Дунджийг хэвээр үлдээж, хайрцагны {pc(in_[b])} нь энэ хязгаарт багтдаг болгоё. Стандарт хазайлтыг хэд дахин багасгах вэ? {ER[0]}", f"The weights of tea boxes filled by a machine are normal. Now {pc(in_[a])} of the boxes differ from the mean by no more than {N(d)} grams. The mean is to stay, but {pc(in_[b])} of the boxes should be within this limit. How many times smaller must the standard deviation be? {ER[1]}",
             N(r), [(N(s2), "new-sd", ("Энэ нь шинэ $\\sigma$. Хуучныг үүнд хуваана.", "That is the new $\\sigma$. Divide the old one by it.")), (N(s1), "old-sd", ("Энэ нь хуучин $\\sigma$. Харьцааг асуусан.", "That is the old $\\sigma$. The ratio was asked for.")), (N(in_[b] - in_[a]), "percent-difference", ("Хувиудыг хасжээ. Хязгаар хэдэн $\\sigma$ байхыг харьцуулна.", "The percents were subtracted. Compare how many $\\sigma$ the limit is.")), (N(2 * r), "arith")],
             (f"Одоо {N(d)} грамм нь ${ks(a)}$, иймээс $\\sigma = {n_(s1)}$. Дараа нь {N(d)} грамм нь ${ks(b)}$ байх ёстой, иймээс $\\sigma = {n_(s2)}$. $\\frac{{{n_(s1)}}}{{{n_(s2)}}} = {n_(r)}$.", f"Now {N(d)} grams is ${ks(a)}$, so $\\sigma = {n_(s1)}$. Later {N(d)} grams must be ${ks(b)}$, so $\\sigma = {n_(s2)}$. $\\frac{{{n_(s1)}}}{{{n_(s2)}}} = {n_(r)}$."),
             ("Хоёр хувь тус бүрд зөрүүний хязгаар хэдэн $\\sigma$ байх вэ?", "At each of the two percents, how many $\\sigma$ is the limit?"), [eq(f"({S(s1)})/({S(s2)})", r)])


@G.kind("compare", 2, [(500, 80, 1, 40, 36), (60, 12, 2, 50, 46), (30, 6, -1, 25, 5)])
def _(m, s, z, n, k):
    x, a, b = m + z * s, CUM[z], Q(100 * k, n)
    assert rank(range(n), k - 1) == b
    w, l = (ANU, BAT) if a > b else (BAT, ANU)
    d = abs(a - b)
    return P(f"Шалгалтын оноо хэвийн тархалттай, дундаж {N(m)}, стандарт хазайлт {N(s)}. Ану {N(x)} оноо авчээ. Бат өөр шалгалт өгсөн {N(n)} хүний дотор доороосоо тоолоход {N(k)} дугаар байранд орсон, тэнцүү оноо байгаагүй. Хэн нь өөрийн бүлэгт илүү өндөр перцентильд байна вэ? Нэр ба хоёр перцентилийн зөрүүг бичээрэй. {PR[0]} {ER[0]}",
             f"The scores on a test are normal with mean {N(m)} and standard deviation {N(s)}. Anu scored {N(x)}. Bat took another test and was number {N(k)} from the bottom among {N(n)} people with no equal scores. Who is at the higher percentile in their own group? Write the name and the difference of the two percentiles. {PR[1]} {ER[1]}",
             named(w, d), [(named(l, d), "wrong-name", ("Нөгөөгийнх нь перцентиль илүү өндөр.", "The other one is at a higher percentile.")), (named(w, max(a, b)), "not-compared", ("Энэ нь нэг хүний перцентиль. Зөрүүг асуусан.", "That is one person's percentile. The difference was asked for.")), (named(w, d + 1), "arith")],
             (f"Ану: $z = \\frac{{{x} - {m}}}{{{s}}} = {z}$, перцентиль {N(a)}. Бат: $\\frac{{{k}}}{{{n}}} \\cdot 100 = {n_(b)}$. Зөрүү {N(d)}.", f"Anu: $z = \\frac{{{x} - {m}}}{{{s}}} = {z}$, percentile {N(a)}. Bat: $\\frac{{{k}}}{{{n}}} \\cdot 100 = {n_(b)}$. The difference is {N(d)}."),
             ("Анугийн $z$ утгыг перцентиль болгож, Батын байрыг бүлгийнх нь тоонд хуваагаарай.", "Turn Anu's $z$-score into a percentile and divide Bat's place by the size of his group."), [eq(f"Rational({x}-{m},{s})", z), eq(f"Abs({S(a)}-Rational(100*{k},{n}))", d)])


ZT = {Q(1, 2): Q(691, 10), Q(1): Q(841, 10), Q(3, 2): Q(933, 10), Q(2): Q(977, 10)}  # a real table, one decimal
assert all(abs(float(v) - phi(k)) < .06 for k, v in ZT.items())


@G.kind("multi-step", 3, [(500, 100, 450, 650), (60, 8, 64, 76), (40, 6, 31, 46)])
def _(m, s, a, b):
    za, zb = Q(a - m, s), Q(b - m, s)
    f = lambda z: ZT[z] if z > 0 else 100 - ZT[-z]
    p = f(zb) - f(za)
    assert abs(float(p) - phi(zb) + phi(za)) < .15
    T = [table(["$z$", *map(N, ZT)], [[r, *map(pc, ZT.values())]]) for r in ("Доош нь", "Below")]
    slip = f(zb) - ZT[-za] if za < 0 else f(zb) - (100 - f(za))
    sym = (f"Тэгш хэмээр {D(za, 'abl')} доош $100 - {n_(ZT[-za])} = {n_(f(za))}$ хувь. ", f"By symmetry $100 - {n_(ZT[-za])} = {n_(f(za))}$ percent is below {N(za)}. ") if za < 0 else ("", "")
    return P(f"Хүснэгт нь хэвийн тархалтын хэдэн хувь нь $z$ утгаас доош байгааг харуулна. Дундаж {N(m)}, стандарт хазайлт {N(s)} бол утгуудын хэдэн хувь нь {N(a)} ба {N(b)} хоёрын хооронд байх вэ?{T[0]}", f"The table shows what percent of a normal distribution is below a $z$-score. The mean is {N(m)} and the standard deviation is {N(s)}. What percent of the values are between {N(a)} and {N(b)}?{T[1]}",
             pc(p), [(pc(abs(slip)), "symmetry", ("Доод хилд хүснэгтийг буруу хэрэглэжээ. Доод хилээс доош хэдэн хувь байгааг олоорой.", "The table was used wrongly at the lower limit. Find what percent is below that limit.")), (pc(f(zb)), "not-subtracted", ("Энэ нь дээд хилээс доош бүх хувь. Доод хилээс доошхыг хасна.", "That is everything below the upper limit. What is below the lower limit has to be taken off.")), (pc(100 - p), "outside", ("Энэ нь хоёр хилийн гаднах хувь.", "That is the percent outside the two limits."))],
             (f"Хилүүдийн $z$ утга {N(za)} ба {N(zb)}. {sym[0]}${n_(f(zb))} - {n_(f(za))} = {n_(p)}$.", f"The limits have $z$-scores {N(za)} and {N(zb)}. {sym[1]}${n_(f(zb))} - {n_(f(za))} = {n_(p)}$."),
             ("Хил бүрийг $z$ утга болгоорой. $z$ утга сөрөг бол муруйн тэгш хэмийг ашиглаарай.", "Turn each limit into a $z$-score. If one is negative, use the symmetry of the curve."), [eq(f"{S(f(zb))}-{S(f(za))}", p), eq(f"Rational({a}-{m},{s})", za), eq(f"Rational({b}-{m},{s})", zb)])


@G.kind("figure", 3, [((6, 7, 5, 2, 2, 1, 0, 2), 1, 0), ((5, 5, 4, 2, 2, 1, 0, 0, 1), -1, 1), ((3, 8, 3, 3, 2, 0, 0, 0, 0, 1), 1, 2)])
def _(c, z, i):
    d = [v for v, k in enumerate(c) for _ in range(k)]
    n = len(d)
    m = Q(sum(d), n)
    assert m == 2 and Q(sum((v - m) ** 2 for v in d), n) == 4
    x, t = 2 + 2 * z, CUM[z]
    r, k = rank(d, x), sum(v <= x for v in d)
    e = abs(r - t)
    xl = [("Уншсан ном", "Books read"), ("Алдааны тоо", "Mistakes"), ("Хоцорсон өдөр", "Days late")][i]
    who = [("уншсан номын тоог", "how many books each of", "read"), ("сорилд гаргасан алдааны тоог", "how many mistakes each of", "made in a quiz"), ("хичээлээс хоцорсон өдрийн тоог", "on how many days each of", "was late for school")][i]
    return P(f"Цэгэн диаграммд {N(n)} сурагчийн {who[0]} үзүүлэв. Дундаж $2$, стандарт хазайлт $2$. Тархалт хэвийн биш, баруун тийш хазайсан. {N(x)} утгын жинхэнэ перцентилийн эрэмбэ эмпирик дүрмээр гарах {D(t, 'abl')} хэдээр зөрөх вэ? {PR[0]} {NP[0]}",
             f"The dot plot shows {who[1]} {N(n)} pupils {who[2]}. The mean is $2$ and the standard deviation is $2$. The distribution is not normal but right-skewed. By how much does the true percentile rank of the value {N(x)} differ from the {N(t)} given by the empirical rule? {PR[1]} {NP[1]}",
             N(e), [(N(r), "not-compared", ("Энэ нь жинхэнэ эрэмбэ. Зөрүүг асуусан.", "That is the true rank. The difference was asked for.")), (N(k), "count-not-percent"), ("$0$", "normal-assumed", ("Хазайсан өгөгдөлд дүрмийн хувь яг таарахгүй.", "On skewed data the percent of the rule does not fit.")), (N(e + 5), "arith")],
             (f"{D(x, 'abl')} ихгүй нь {N(k)} сурагч: $\\frac{{{k}}}{{{n}}} \\cdot 100 = {n_(r)}$. Зөрүү $|{n_(r)} - {n_(t)}| = {n_(e)}$.", f"For {N(k)} pupils the value is not greater than {N(x)}: $\\frac{{{k}}}{{{n}}} \\cdot 100 = {n_(r)}$. The difference is $|{n_(r)} - {n_(t)}| = {n_(e)}$."),
             ("Жинхэнэ эрэмбийг цэгүүдийг тоолж олно.", "Find the true rank by counting dots."), [eq(f"Abs(Rational(100*{k},{n})-{S(t)})", e)], fig=dotplot({v: k for v, k in enumerate(c) if k}, xl, PUPILS, x=(-1, len(c))))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдааг олох ба холимог бодлого", "Find the mistake and mixed problems"),
         ("Алдаатай бодолтын оронд зөв хариуг бичнэ.", "Where a solution is wrong, write the right answer."),
         ("Байрлалын тухай буруу дүгнэлтийг таньж, хэд хэдэн алхмыг холбох.", "Spot a wrong conclusion about position and join several steps."),
         ("Ямар бүлэг, аль чиглэл, нэг сүүл үү, хоёр сүүл үү гэдгийг эхлээд тогтооно.", "First settle what the group is, what the direction is, and whether one tail or two are meant."))


@H.kind("find-the-mistake", 1, [(1, 68), (2, 95), (-1, 32)])
def _(z, bad):
    p = CUM[z]
    said = {1: ("$68\\%$ нь $z = -1$ ба $z = 1$ хоёрын хооронд байна", "$68\\%$ lie between $z = -1$ and $z = 1$"), 2: ("$95\\%$ нь $z = -2$ ба $z = 2$ хоёрын хооронд байна", "$95\\%$ lie between $z = -2$ and $z = 2$"), -1: ("$32\\%$ нь $z = -1$ ба $z = 1$ хоёрын гадна байна", "$32\\%$ lie outside $z = -1$ and $z = 1$")}[z]
    calc = {1: "50 + \\frac{68}{2} = 84", 2: "50 + \\frac{95}{2} = 97.5", -1: "\\frac{32}{2} = 16"}[z]
    third = (N(Q(68)), "band", ("Энэ нь дунд зурвасын хувь.", "That is the percent of the middle band.")) if z < 0 else (N(Q(bad, 2)), "half-only", ("Энэ нь дунджаас Оюу хүртэлх хувь. Дунджаас доош байгаа талыг нэмээрэй.", "That is the percent from the mean up to Oyu. Add the half that is below the mean."))
    return P(f"Хэвийн тархалттай шалгалтад Оюугийн $z$ утга {N(z)}. Дорж «Утгуудын {said[0]}, тиймээс Оюугийн перцентиль {N(bad)}» гэж буруу хэлэв. Зөв перцентилийг олоорой. {NP[0]}", f"On a test with normal scores Oyu's $z$-score is {N(z)}. Dorj says: “{said[1]}, so Oyu's percentile is {N(bad)}.” This is wrong. Find the right percentile. {NP[1]}",
             N(p), [(N(bad), "band-as-percentile", ("Энэ нь Доржийн алдаа. Перцентиль нь нэг цэгээс доош байгаа бүх хувь.", "That is Dorj's mistake. A percentile is everything below one point.")), (N(100 - p), "from-top"), third],
             (f"Перцентиль бол тухайн цэгээс доош байгаа бүх утгын хувь: ${calc}$.", f"A percentile is the percent of all values below the point: ${calc}$."),
             ("Хонх зурж, Оюугийн цэгээс зүүн тийш бүгдийг будаарай.", "Sketch the bell and shade everything to the left of Oyu's point."), [eq(f"50{'+' if z > 0 else '-'}Rational({68 if abs(z) == 1 else 95},2)", p)])


@H.kind("find-the-mistake", 3, [(1,), (0,), (-1,)])
def _(k):
    half = Q(27, 4)
    if k == 0:
        guess, real, sh, calc = 34 + half, phi(1.5) - 50, (0, 1.5), "34 + \\frac{13.5}{2}"
        q, chk = ("$z = 0$ ба $z = 1.5$ хоёрын хооронд байх", "between $z = 0$ and $z = 1.5$"), f"50*erf(Rational(3,2)/sqrt(2)) > {S(guess)}"
    else:
        guess, real, calc = Q(5, 2) + half, 100 - phi(1.5), "2.5 + \\frac{13.5}{2}"
        sh, q = ((1.5, None), ("$z = 1.5$-аас дээш байх", "above $z = 1.5$")) if k == 1 else ((None, -1.5), ("$z = -1.5$-аас доош байх", "below $z = -1.5$"))
        chk = f"50*(1-erf(Rational(3,2)/sqrt(2))) < {S(guess)}"
    up = real > guess
    a, b = (("их", "greater"), ("бага", "less"))[::1 if up else -1]
    st = ("$z = 1$ ба $z = 2$ хоёрын хоорондох", "between $z = 1$ and $z = 2$") if k >= 0 else ("$z = -2$ ба $z = -1$ хоёрын хоорондох", "between $z = -2$ and $z = -1$")
    return P(f"Зурагт хэвийн муруйн {q[0]} хэсгийг будсан. Наран {st[0]} $13.5\\%$-ийг тэнцүү хоёр хуваагаад, будсан хэсгийг ${calc} = {n_(guess)}$ хувь гэж олов. Энэ нь буруу. Жинхэнэ хувь {D(guess, 'abl')} их үү, бага уу? «их», «бага» хоёрын нэгийг бичээрэй.",
             f"In the figure the part of the normal curve {q[1]} is shaded. Naran split the $13.5\\%$ {st[1]} into two equal halves and found ${calc} = {n_(guess)}$ percent for the shaded part. This is wrong. Is the true percent greater or less than {N(guess)}? Write “greater” or “less”.",
             a, [(b, "wrong-side", ("Муруй дундаждаа ойр талд өндөр. Зурвасын аль хагаст илүү олон утга байх вэ?", "The curve is higher on the side nearer the mean. What half of the strip holds more values?")), (("тэнцүү", "equal"), "even", ("Зурвасын дотор муруйн өндөр өөрчлөгддөг тул хоёр хагас тэнцүү биш.", "The curve is not level inside the strip, so its halves are not equal.")), (("мэдэх боломжгүй", "cannot be known"), "unknown", ("Яг тоог нь мэдэхгүй ч муруйн хэлбэрээс чиглэлийг нь хэлж болно.", "The exact number is not known, but the shape of the curve tells the direction."))],
             ("Дунджаас холдох тусам муруй намсана. Тиймээс зурвасын дундаждаа ойр хагаст $13.5\\%$-ийн талаас илүү нь байна. " + ("Будсан хэсэгт яг тэр хагас орсон." if up else "Будсан хэсэгт нөгөө хагас нь орсон.") + f" Жинхэнэ хувь {a[0]}.",
              "The curve gets lower away from the mean, so the half of the strip nearer the mean holds more than half of the $13.5\\%$. " + ("The shaded part has exactly that half." if up else "The shaded part has the other half.") + f" The true percent is {a[1]}."),
             ("Зурвасын хоёр хагасын аль дээр нь муруй өндөр байна вэ?", "Over what half of the strip is the curve higher?"), [chk], fig=bell(0, 1, "z", shade=[sh], x=(-3, 3), step=.5))


@H.kind("multi-step", 2, [(50, 2, 65, -1), (60, 2, 68, 1), (80, -1, 62, 2)])
def _(m1, z1, m2, z2):
    s = Q(m2 - m1, z1 - z2)
    x = m1 + z1 * s
    assert s > 0 and s.q == 1 and x == m2 + z2 * s
    t = lambda m, z: f"{m} {'+' if z > 0 else '-'} {'' if abs(z) == 1 else abs(z)}\\sigma"
    return P(f"$A$ ангийн онооны дундаж {N(m1)}, $B$ ангийнх {N(m2)}, стандарт хазайлт нь ижил. Нэг тодорхой оноо $A$ ангийн дотор $z = {z1}$, $B$ ангийн дотор $z = {z2}$ утгатай. Тэр оноог олоорой.", f"Class $A$ has mean score {N(m1)}, class $B$ has {N(m2)}, and their standard deviations are equal. A certain score has $z = {z1}$ in class $A$ and $z = {z2}$ in class $B$. Find that score.",
             N(x), [(N(s), "sd-only"), (N(m1 - z1 * s), "sign"), (N(Q(m1 + m2, 2)), "middle", ("Хоёр дунджийн голыг авчээ. $z$ утгуудыг ашиглаагүй байна.", "That is midway between the two means. The $z$-scores were not used."))],
             (f"$x = {t(m1, z1)}$ ба $x = {t(m2, z2)}$. Тэнцүүлбэл $\\sigma = {n_(s)}$, $x = {n_(x)}$.", f"$x = {t(m1, z1)}$ and $x = {t(m2, z2)}$. Setting them equal gives $\\sigma = {n_(s)}$ and $x = {n_(x)}$."),
             ("Энэ оноог хоёр ангид тус бүрд $\\mu + z \\cdot \\sigma$ хэлбэрээр бичиж тэнцүүлээрэй.", "Write the score as $\\mu + z \\cdot \\sigma$ in both classes and set the two equal."), [eq(f"({x}-{m1})/{s}", z1), eq(f"({x}-{m2})/{s}", z2)])


@H.kind("find-the-mistake", 2, [(1400, 100, Q(3, 2), 1700, 120, Q(1, 2)), (1500, 80, Q(2), 1800, 120, Q(-1, 2)), (1300, 120, Q(1), 1600, 90, Q(-1))])
def _(m1, s1, z1, m2, s2, z2):
    a, b = m1 + z1 * s1, m2 + z2 * s2
    d = b - a
    assert d > 0 and z1 > z2
    c = (f"{m1} + {n_(z1)} \\cdot {s1} = {n_(a)}", f"{m2} + {neg(z2)} \\cdot {s2} = {n_(b)}")
    return P(f"Шатрын $A$ клубын рейтингийн дундаж {N(m1)}, стандарт хазайлт {N(s1)}. $B$ клубынх {N(m2)} ба {N(s2)}. $A$ клубын Батын $z$ утга {N(z1)}, $B$ клубын Доржийнх {N(z2)}. Бат «Миний $z$ утга их, тиймээс рейтинг минь ч их» гэв. Энэ нь буруу. Доржийн рейтинг Батынхаас хэдээр их вэ?",
             f"In chess club $A$ the ratings have mean {N(m1)} and standard deviation {N(s1)}. In club $B$ these are {N(m2)} and {N(s2)}. Bat of club $A$ has $z$-score {N(z1)} and Dorj of club $B$ has {N(z2)}. Bat says: “My $z$-score is greater, so my rating is greater too.” This is wrong. How much higher is Dorj's rating than Bat's?",
             N(d), [(N(m2 - m1), "means-only", ("Зөвхөн дунджуудыг харьцуулжээ.", "Only the means were compared.")), (N(z1 - z2), "z-difference", ("Энэ нь $z$ утгуудын зөрүү. Рейтинг биш.", "That is the difference of the $z$-scores, not of the ratings.")), (N(b), "one-rating", ("Энэ нь Доржийн рейтинг. Зөрүүг асуусан.", "That is Dorj's rating. The difference was asked for."))],
             (f"Бат: ${c[0]}$. Дорж: ${c[1]}$. Зөрүү {N(d)}. $z$ утга зөвхөн өөрийн бүлэг доторх байрыг хэлнэ.", f"Bat: ${c[0]}$. Dorj: ${c[1]}$. The difference is {N(d)}. A $z$-score tells only the place in one's own group."),
             ("$z$ утга бүрийг рейтинг болгож буцаагаарай.", "Turn each $z$-score back into a rating."), [eq(f"({m2}+({S(z2)})*{s2})-({m1}+{S(z1)}*{s1})", d)])


@H.kind("modelling", 3, [(2000, 25), (600, 20), (3000, 50)])
def _(n, k):
    f = Q(5 * n, 100)
    r = 100 * f / (f + k)
    assert r.q == 1
    return P(f"Үйлдвэр {N(n)} бүтэн, {N(k)} гэмтэлтэй эд ангийг шалгав. Бүтэн эд ангийн хэмжилт хэвийн тархалттай. Тэдний дунджаас $2\\sigma$-аас их зөрсөн бүх эд ангийг буцаадаг. Гэмтэлтэй нь бүгд буцаагдсан. Буцаагдсан эд ангийн ойролцоогоор хэдэн хувь нь үнэндээ бүтэн бэ? {ER[0]}",
             f"A factory tests {N(n)} sound parts and {N(k)} faulty ones. The readings of the sound parts are normal. Every part that differs from their mean by more than $2\\sigma$ is sent back. All the faulty parts are sent back. About what percent of the parts sent back are in fact sound? {ER[1]}",
             pc(r), [(pc(5), "condition-swapped", ("Энэ нь бүтэн эд ангийн хэдэн хувь нь буцаагдахыг хэлнэ. Асуулт эсрэг чиглэлтэй.", "That is what percent of the sound parts are sent back. The question goes the other way.")), (pc(100 - r), "complement", ("Энэ нь буцаагдсан эд ангийн дотор гэмтэлтэй нь хэдэн хувь болохыг хэлнэ.", "That is the percent of faulty ones among those sent back.")),
                     (N(f), "count-not-percent", ("Энэ нь буцаагдсан бүтэн эд ангийн тоо. Хувь биш.", "That is the number of sound parts sent back, not a percent."))],
             (f"Бүтэн эд ангийн $5\\%$ буцаагдана: $0.05 \\cdot {n} = {n_(f)}$. Нийт ${n_(f)} + {k} = {n_(f + k)}$ буцаагдсан. $\\frac{{{n_(f)}}}{{{n_(f + k)}}} \\cdot 100 = {n_(r)}$.", f"$5\\%$ of the sound parts are sent back: $0.05 \\cdot {n} = {n_(f)}$. In all ${n_(f)} + {k} = {n_(f + k)}$ are sent back. $\\frac{{{n_(f)}}}{{{n_(f + k)}}} \\cdot 100 = {n_(r)}$."),
             ("Буцаагдсан бүтэн, гэмтэлтэй эд ангийг тус тусад нь тоолоорой.", "Count the sound and the faulty parts that are sent back separately."), [eq(f"100*Rational({n}*5,100)/(Rational({n}*5,100)+{k})", r)])


@H.kind("explain", 3, [
    ("Ангийн дундаж, стандарт хазайлтаар олсон $z$ утга нь эерэг сурагч ангийнхаа талаас олон сурагчаас өндөр оноо авсан.", "If a pupil's $z$-score, found with the mean and the standard deviation of the class, is positive, the pupil scored higher than more than half of the class.", "sometimes",
     ("Дундаж ба медиан ойролцоо бол үнэн байж болно. Харин $0,\\ 9,\\ 10,\\ 10$ онооны дундаж $7.25$ тул $9$-ийн $z$ утга эерэг боловч түүнээс бага нь зөвхөн нэг оноо байна.", "It can be true when the mean and the median are close. But the scores $0,\\ 9,\\ 10,\\ 10$ have mean $7.25$, so $9$ has a positive $z$-score, yet only one score is lower."),
     ("$0,\\ 9,\\ 10,\\ 10$ онооны дундаж ба $9$-ийн байрыг хараарай.", "Look at the mean of the scores $0,\\ 9,\\ 10,\\ 10$ and at the place of the $9$."),
     {"always": ("Зүүн тийш хазайсан өгөгдөлд хүмүүсийн талаас олон нь дунджаас дээш байж болно.", "In left-skewed data more than half of the people can be above the mean."), "never": ("Хамгийн өндөр оноотой сурагчийг авч үзээрэй.", "Think of the pupil with the highest score.")}),
    ("Хэвийн тархалтад $z$ утга нь эерэг оноо медианаас их байна.", "In a normal distribution a score with a positive $z$-score is greater than the median.", "always",
     ("Хэвийн тархалт тэгш хэмтэй тул дундаж нь медиантай давхцана. $z > 0$ бол оноо дунджаас, иймээс медианаас их.", "A normal distribution is symmetric, so its mean and median agree. If $z > 0$, the score is above the mean and so above the median."),
     ("Тэгш хэмтэй муруйн медиан хаана байдаг вэ?", "Where is the median of a symmetric curve?"),
     {"sometimes": ("Хэвийн муруйд дундаж, медиан хоёр үргэлж давхцдаг тул өөр тохиолдол гарахгүй.", "On a normal curve the mean and the median are always the same point, so there is no other case."), "never": ("$z = 1$ утгатай оноог медиантай харьцуулж үзээрэй.", "Compare the score with $z = 1$ with the median.")}),
    ("Нэг ангийн бүх сурагчийн $z$ утгыг тэр ангийн дундаж, стандарт хазайлтаар олоход бүгд эерэг гарав.", "The $z$-scores of all the pupils in a class, found with the mean and the standard deviation of that class, are all positive.", "never",
     ("Дунджаас зөрөх зөрүүнүүдийн нийлбэр тэг. Бүгд эерэг бол нийлбэр нь тэг болж чадахгүй.", "The deviations from the mean add up to zero. If they were all positive, the sum could not be zero."),
     ("Бүх $z$ утгыг нэмбэл хэд гарах вэ?", "What do you get if you add all the $z$-scores?"),
     {"sometimes": ("Бүх сурагч ангийнхаа дунджаас дээш байж чадахгүй.", "Not every pupil can be above the mean of the class."), "always": ("Дунджаас дээш хүн байвал доош хүн заавал байна.", "If somebody is above the mean, somebody else must be below it.")}),
])
def _(*a):
    return claim(*a)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Дисперсийг олохдоо утгын тоонд хуваана.", "For the variance divide by the number of values."),
         ("Байрлалын тухай мэдлэгээ шинэ нөхцөлд хэрэглэх.", "Use what you know about position in a new situation."),
         ("Үл мэдэгдэгчийг тэмдэглээрэй. Өгөгдлийн бүх $z$ утгын нийлбэр $0$, квадратуудынх нь дундаж $1$ байдаг.", "Name the unknown. The $z$-scores of a whole data set add up to $0$, and the mean of their squares is $1$."))


@Z.kind("multi-step", 3, [(10,), (17,), (26,)])
def _(n):
    r = math.isqrt(n - 1)
    d = [0] * (n - 1) + [1]
    m = Q(1, n)
    assert (1 - m) ** 2 == r * r * Q(sum((v - m) ** 2 for v in d), n)
    k = n - 1
    return P(f"{N(n)} тооны {N(k)} нь хоорондоо тэнцүү, үлдсэн нэг нь тэднээс их. Тэр нэг тооны $z$ утгыг олоорой. Дисперсийг олохдоо утгын тоонд буюу {D(n, 'dat')} хуваана.", f"{N(k)} of {N(n)} numbers are equal and the last one is greater than them. Find the $z$-score of that one number. For the variance divide by the number of values, {N(n)}.",
             N(r), [(N(k), "root-forgotten", ("Энэ нь $z$ утгын квадрат. Язгуур гаргаагүй байна.", "That is the square of the $z$-score. The root was not taken.")), (N(-r), "sign"), (N(1), "one", ("Нэг тоо бусдаасаа тусдаа тул дунджаас нэг $\\sigma$-аас илүү зөрнө.", "One number stands apart from the rest, so it is more than one $\\sigma$ away."))],
             (f"Тэнцүү тоонуудыг $a$, их тоог $a + {n}d$ гэе. Дундаж $a + d$. Дисперс $\\frac{{{k} \\cdot d^2 + ({k}d)^2}}{{{n}}} = {k}d^2$, иймээс $\\sigma = {r}d$. $z = \\frac{{{k}d}}{{{r}d}} = {r}$.", f"Let the equal numbers be $a$ and the greater one $a + {n}d$. The mean is $a + d$. The variance is $\\frac{{{k} \\cdot d^2 + ({k}d)^2}}{{{n}}} = {k}d^2$, so $\\sigma = {r}d$. $z = \\frac{{{k}d}}{{{r}d}} = {r}$."),
             (f"Тоонуудыг өөрөө зохиож болно. Тэнцүү нь $0$, их нь {N(n)} гэж үзээрэй.", f"You may make up the numbers. Take $0$ for the equal ones and {N(n)} for the other."), [eq(f"({n}-1)/sqrt((({n}-1)+({n}-1)**2)/{n})", r)])


@Z.kind("multi-step", 3, [(10, 2, (2, -2)), (20, 3, (3, -3)), (15, 2, (2, 2, -2))])
def _(n, c, ex):
    k, q = n // (c * c), c * c
    left, rest, tot = n - k, n - k * q, -sum(ex)
    assert len(ex) == k and q * (k + 1) > n and rest > 0 and rest * left > tot * tot and rest / left < 1  # such data exists
    return P(f"{N(n)} тооны дундаж, стандарт хазайлтыг олж, тоо бүрийн $z$ утгыг бодов. Дисперсийг олохдоо {D(n, 'dat')} хуваасан. $|z| \\ge {c}$ байх тоо хамгийн олондоо хэд байж болох вэ? Тархалт хэвийн гэж хэлээгүй.", f"The mean and the standard deviation of {N(n)} numbers were found, and then the $z$-score of each. For the variance the sum was divided by {N(n)}. At most how many of the numbers can have $|z| \\ge {c}$? The data need not be normal.",
             N(k), [(N(n // c), "not-squared", (f"{D(c, 'acc')} квадрат зэрэг дэвшүүлээгүй байна.", f"{N(c)} was not squared.")), ("$0$", "normal-rule", ("Хэвийн тархалтад ч, бусад өгөгдөлд ч ийм цөөн тоо байж болно.", "In normal data and in other data a few such numbers are possible.")), (N(k + 1), "one-too-many", ("Тэгвэл квадратуудын нийлбэр хэтэрнэ.", "Then the sum of the squares would be too large."))],
             (f"$z$ утгуудын квадратын дундаж $1$ тул нийлбэр нь {N(n)}. Ийм тоо бүр хамгийн багадаа ${c}^2 = {q}$-{e_(q, 'acc')} нэмнэ. ${q} \\cdot {k + 1} > {n}$ тул хамгийн олондоо {N(k)}. Тэдний $z$ утга ${lst(ex)}$, бусад нь $0$-ийн орчим байх өгөгдөл зохиож болно.", f"The squares of the $z$-scores have mean $1$, so they add up to {N(n)}. Each such number gives at least ${c}^2 = {q}$. Since ${q} \\cdot {k + 1} > {n}$, there are at most {N(k)}. Such data can be made: these $z$-scores are ${lst(ex)}$ and the others are near $0$."),
             ("Бүх $z$ утгын квадратуудын нийлбэр хэд вэ?", "What do the squares of all the $z$-scores add up to?"), [f"{c}**2*{k} <= {n}", f"{c}**2*({k}+1) > {n}"])


@Z.kind("reverse", 3, [(75, 5, 4, 76), (60, 10, 0, 50), (80, 5, 1, 70)])
def _(p, k, lo, q):
    n = Q(q * k - 100 * lo, p - q)
    a = Q(p * n, 100)
    assert n.q == 1 and a.q == 1 and rank([0] * int(a) + [2] * int(n - a) + [0] * lo + [2] * (k - lo), 0) == q
    who = (f"тэдний {N(lo)} нь Номиноос бага, бусад нь их оноо авч", f"{N(lo)} of them scored less than Nomin and the rest scored more") if lo else ("тэд бүгд Номиноос их оноо авч", "all of them scored more than Nomin")
    top = f"{n_(Q(p, 100))}n" + (f" + {lo}" if lo else "")
    calc = f"\\frac{{{top}}}{{n + {k}}} = {n_(Q(q, 100))}"
    return P(f"Номины онооны перцентилийн эрэмбэ {N(p)} байв. Дараа нь {N(k)} сурагч нэмж шалгалт өгөхөд {who[0]}, Номины эрэмбэ {N(q)} болов. Анх хэдэн сурагч шалгалт өгсөн бэ? {PR[0]}", f"The percentile rank of Nomin's score was {N(p)}. Then {N(k)} more pupils took the test. {who[1][0].upper() + who[1][1:]}, and Nomin's rank became {N(q)}. How many pupils took the test at first? {PR[1]}",
             N(n), [(N(n + k), "after", ("Энэ нь эцсийн тоо. Анхных нь биш.", "That is the final number, not the first one.")), (N(a), "below-only", ("Энэ нь анх Номиныхоос ихгүй оноотой байсан сурагчдын тоо.", "That is how many pupils at first scored no more than Nomin.")), (N(n * 2), "arith")],
             (f"Анх $n$ сурагч байсан бол ${calc}$. Эндээс $n = {n_(n)}$.", f"With $n$ pupils at first, ${calc}$. This gives $n = {n_(n)}$."),
             ("Анхны тоог $n$ гээд, Номиныхоос ихгүй оноотой сурагчдын тоог $n$-ээр илэрхийлээрэй.", "Call the first number $n$ and write the number of pupils who scored no more than Nomin in terms of $n$."), [eq(f"(Rational({p},100)*{n}+{lo})/({n}+{k})", Q(q, 100))])


@Z.kind("modelling", 3, [(800, 60, 5, 200, 70, 8, 70), (600, 50, 10, 200, 70, 10, 60), (800, 65, 5, 500, 65, 10, 75)])
def _(na, m1, s1, nb, m2, s2, x):
    z1, z2 = Q(x - m1, s1), Q(x - m2, s2)
    assert z1.q == z2.q == 1
    p1, p2 = share(int(z1), None), share(int(z2), None)
    a, b = p1 * na / 100, p2 * nb / 100
    r = b / (a + b)
    assert a.q == b.q == 1
    fr = lambda v: f"${frac(v)}$"
    T = [table([h, k, "$\\mu$", "$\\sigma$"], [["$A$", N(na), N(m1), N(s1)], ["$B$", N(nb), N(m2), N(s2)]]) for h, k in (("Сорт", "Тоо"), ("Kind", "Number"))]
    return P(f"Хайрцагт хоёр сортын өндөг бий. Сорт бүрийн өндөгний жин (грамм) хэвийн тархалттай. {D(x, 'abl')} хүнд өндөгнүүдээс нэгийг санамсаргүйгээр авав. Энэ нь $B$ сортынх байх магадлалыг хялбарчилсан бутархайгаар бичээрэй. {ER[0]}{T[0]}", f"A box holds two kinds of egg. The weights of the eggs of each kind, in grams, are normal. One egg is taken at random from those heavier than {N(x)}. Write the probability that it is of kind $B$ as a fraction in lowest terms. {ER[1]}{T[1]}",
             fr(r), [(fr(1 - r), "other-kind", ("Энэ нь $A$ сортынх байх магадлал.", "That is the probability of kind $A$.")), (fr(Q(nb, na + nb)), "weight-ignored", ("Жингийн нөхцөлийг ашиглаагүй байна.", "The condition on the weight was not used.")), (fr(p2 / 100), "condition-swapped", ("Энэ нь $B$ сортын өндөг ийм хүнд байх магадлал. Нөхцөл нь эсрэгээрээ байна.", "That is the probability that a $B$ egg is that heavy. The condition is the other way round.")), (fr(p2 / (p1 + p2)), "sizes-ignored", ("Хоёр сортын өндөгний тоо ялгаатайг тооцоогүй байна.", "The different numbers of the two kinds were not used."))],
             (f"$A$: $z = {n_(z1)}$, хүнд нь {pc(p1)} буюу {N(a)}. $B$: $z = {n_(z2)}$, хүнд нь {pc(p2)} буюу {N(b)}. $\\frac{{{n_(b)}}}{{{n_(a)} + {n_(b)}}} = {frac(r)}$.", f"$A$: $z = {n_(z1)}$, {pc(p1)} are heavier, which is {N(a)}. $B$: $z = {n_(z2)}$, {pc(p2)} are heavier, which is {N(b)}. $\\frac{{{n_(b)}}}{{{n_(a)} + {n_(b)}}} = {frac(r)}$."),
             ("Сорт бүрээс ийм хүнд хэдэн өндөг гарахыг олоорой.", "Find how many eggs that heavy each kind gives."), [eq(f"{S(p2)}*{nb}/({S(p1)}*{na}+{S(p2)}*{nb})", r)])


PARTS = [A, B, C, DD, EE, FF, G, H, Z]
