# -*- coding: utf-8 -*-
"""Integrated Math 3 · Statistical Inference.

Skill: say what a sample can and cannot tell about its population: design a fair
sample, experiment or simulation, place a value with the normal model, and give an
estimate together with its margin of error.
What goes wrong: a sample number is taken for the population number, a large biased
sample is trusted, the outside of a band is not halved, sigma is confused with a band,
one simulated set is taken for the whole picture, the margin is halved by doubling the
sample, a lead inside the margin is called a win.
Can do it: turn the story into a line, an area, a sequence, a quadratic or a normal
band, solve it, and say how sure the conclusion is.
"""
from itertools import combinations
from math import exp, hypot, isqrt, log10, pi, sin, sqrt

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, W, arc, big, circle, curve, dec, geo_fig, note, plane, rat, seg, table
from chart_kit import hist

UNIT, PREFIX = "statistical-inference", "im3-in"
TITLE = ("Статистик дүгнэлт", "Statistical Inference")
BLURB = ("Популяци ба түүвэр, хазайлт, туршилт, хэвийн загвар, загварчлал, түүврийн хэлбэлзэл, алдааны хязгаар.",
         "Populations and samples, bias, experiments, the normal model, simulation, sampling variability and the margin of error.")
MASTERY = {
    "skill": ("Түүвэр, туршилт, загварчлалыг зөв зохиож, хэвийн загвар ба алдааны хязгаараар популяцийн тухай үндэслэлтэй дүгнэлт хийнэ.",
              "Design a fair sample, experiment or simulation, and draw a justified conclusion about the population with the normal model and the margin of error."),
    "mistakes": [
        ("Түүврийн тоог популяцийн яг тоо гэж үзэх.", "Taking the number from a sample for the exact number of the population."),
        ("Хазайлттай том түүвэрт санамсаргүй жижиг түүврээс илүү итгэх.", "Trusting a large biased sample more than a small random one."),
        ("Эмпирик дүрмийн зурвасын гаднах хувийг хоёр сүүлд хуваахаа мартах.", "Forgetting to split the percent outside a band between the two tails."),
        ("Туршилт биш судалгаанаас шалтгаан гаргах.", "Reading a cause out of a study that is not an experiment."),
        ("Алдааны хязгаарыг хагаслахын тулд түүврийг хоёр дахин томруулах.", "Doubling the sample to halve the margin of error."),
        ("Алдааны хязгаар дотор байгаа зөрүүг баттай гэж үзэх.", "Taking a difference inside the margin of error as certain."),
    ],
    "canDo": ("Өгүүлбэр, график, хүснэгтээс хэрэгтэй тоог уншиж, шугаман функц, талбай, дараалал, квадрат тэгшитгэл, хэвийн загвараар бодоод, дүгнэлт хэр найдвартайг хэлнэ.",
              "Read a story, a graph or a table, solve with a linear function, an area, a sequence, a quadratic equation or the normal model, and say how far the conclusion can be trusted."),
}
WHY.update({
    "other-row": ("Мөр бүрийг тус тусад нь шалгаарай.", "Check every row on its own."),
    "other-step": ("Энэ нь бодолтын завсрын тоо. Юуг асуусныг дахин уншаарай.", "This is a number from the middle of the working. Read again what is asked."),
})
E68 = ("Хэвийн тархалтад утгуудын $68\\%$ нь дунджаас $1\\sigma$, $95\\%$ нь $2\\sigma$, $99.7\\%$ нь $3\\sigma$ зайд багтана.",
       "In a normal distribution $68\\%$ of the values are within $1\\sigma$ of the mean, $95\\%$ within $2\\sigma$ and $99.7\\%$ within $3\\sigma$.")
MOE = ("Алдааны хязгаарыг $\\frac{1}{\\sqrt{n}}$ гэж авна.", "Take $\\frac{1}{\\sqrt{n}}$ as the margin of error.")
MS = ("$\\mu$ нь дундаж, $\\sigma$ нь стандарт хазайлт.", "$\\mu$ is the mean and $\\sigma$ is the standard deviation.")


# --- helpers ----------------------------------------------------------------
def nm(v):
    v = Q(v)
    if v.q == 1:
        return big(v)
    q = v.q
    while q % 2 == 0:
        q //= 2
    while q % 5 == 0:
        q //= 5
    return dec(v) if q == 1 else rat(v)


def n(v):
    return f"${nm(v)}$"


def pc(v):
    return f"${nm(v)}\\%$"


def w(v, tag, mn, en):
    return (v if isinstance(v, (str, tuple)) else n(v), tag, (mn, en))


def ls(xs):
    return "$" + ",\\ ".join(str(x) for x in xs) + "$"


def pr(a, b):
    return f"$({a if isinstance(a, str) else nm(a)},\\ {b if isinstance(b, str) else nm(b)})$"


BAND = {0: Q(0), 1: Q(34), 2: Q(95, 2), 3: Q(997, 20)}  # percent between the mean and k sigma


def share(a, b):
    """Percent of a normal distribution between z = a and z = b (None: open end), from the empirical rule."""
    s = lambda z: Q(50) if z is None else BAND[abs(z)] * (1 if z >= 0 else -1)
    return s(b) - (-50 if a is None else s(a))


assert share(None, -1) == 16 and share(2, None) == Q(5, 2) and share(-1, 2) == Q(163, 2) and share(None, None) == 100


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Популяци ба түүвэр", "Population and sample"),
         ("Санамсаргүй түүвэр популяцийг бага хэмжээгээр давтана. Түүврийн тоо нь популяцийн тооны үнэлгээ болно.", "A random sample repeats the population on a small scale. A number from the sample is an estimate for the population."),
         ("Параметр ба статистикийг ялгаж, түүврээс популяцийн тоог үнэлэх.", "Tell a parameter from a statistic and estimate a population number from a sample."),
         ("Эхлээд популяци ба түүврийг нэрлэнэ. Дараа нь хоёуланд нь адил байх харьцааг хайна.", "Name the population and the sample first. Then look for the ratio that is the same in both."))

ROLE = [
    ("Нэг ангийн сурагч бүрээс асуухад $75\\%$ нь сургуульдаа алхаж ирдэг байв.", "Every pupil of one class was asked, and $75\\%$ of them walk to school.",
     [("Энэ ангийн хэдэн хувь нь алхдаг вэ?", "What percent of this class walk?", True), ("Энэ сургуулийн хэдэн хувь нь алхдаг вэ?", "What percent of this school walk?", False),
      ("Дүүргийн сурагчдын хэдэн хувь нь алхдаг вэ?", "What percent of the pupils of the district walk?", False), ("Энэ ангид алхдаг нь бусдаасаа хэд дахин олон бэ?", "How many times as many in this class walk as do not?", True)]),
    ("Нэг гудамжны айл бүрээс асуухад $40\\%$ нь нохойтой байв.", "Every home in one street was asked, and $40\\%$ of them have a dog.",
     [("Хотын айлуудын хэдэн хувь нь нохойтой вэ?", "What percent of the homes in the city have a dog?", False), ("Энэ гудамжны хэдэн хувь нь нохойтой вэ?", "What percent of the homes in this street have a dog?", True),
      ("Энэ гудамжны хэдэн хувь нь нохойгүй вэ?", "What percent of the homes in this street have no dog?", True), ("Дүүргийн айлуудын хэдэн хувь нь нохойтой вэ?", "What percent of the homes in the district have a dog?", False)]),
    ("Хүлэмжийн нэг эгнээний ургамал бүрийг шалгахад $10\\%$ нь өвчтэй байв.", "Every plant in one row of a greenhouse was checked, and $10\\%$ of them are ill.",
     [("Энэ эгнээний хэдэн хувь нь өвчтэй вэ?", "What percent of this row are ill?", True), ("Хүлэмжийн бүх ургамлын хэдэн хувь нь өвчтэй вэ?", "What percent of all the plants in the greenhouse are ill?", False),
      ("Энэ эгнээний хэдэн хувь нь эрүүл вэ?", "What percent of this row are healthy?", True), ("Энэ эгнээнд эрүүл нь өвчтэйгээсээ хэд дахин олон бэ?", "How many times as many in this row are healthy as are ill?", True)]),
]


@A.kind("recall", 1, [(0,), (1,), (2,)])
def _(i):
    mn, en, rows = ROLE[i]
    good, bad = [j + 1 for j, r in enumerate(rows) if r[2]], [j + 1 for j, r in enumerate(rows) if not r[2]]
    t = lambda k, h: table(h, [(f"${j + 1}$", r[k]) for j, r in enumerate(rows)])
    return P(f"{mn} Энэ өгөгдлөөр хүснэгтийн асуултуудад хариулжээ. Зарим асуултын хариу параметр, бусдынх нь статистик. Хариу нь параметр болох асуултуудын дугаарыг бичээрэй.{t(0, ('Дугаар', 'Асуулт'))}",
             f"{en} These data are used to answer the questions in the table. For some questions the answer is a parameter, for the others it is a statistic. Write the numbers of the questions whose answer is a parameter.{t(1, ('Number', 'Question'))}",
             ls(good), [w(ls(bad), "parameter-statistic-swapped", "Ийм асуулт хэмжсэн бүлгээс том бүлгийн тухай. Тэнд энэ өгөгдөл зөвхөн түүвэр болно.", "A question like this is about a group larger than the one measured. There the data are only a sample."),
                        w(ls([1, 2, 3, 4]), "all-rows", "Том бүлгийн тухай асуултад энэ өгөгдөл зөвхөн түүвэр болно.", "For a question about a larger group these data are only a sample."),
                        w(ls(good[:1]), "one-missing", "Хэмжсэн бүлгийн тухай өөр асуулт бас бий.", "There is another question about the very group that was measured.")],
             ("Асуулт хэмжсэн бүлгийнхээ тухай бол тэр бүлэг популяци өөрөө тул хариу нь параметр. Асуулт илүү том бүлгийн тухай бол хэмжсэн бүлэг нь түүвэр, хариу нь статистик.",
              "When the question is about the very group that was measured, that group is the population and the answer is a parameter. When it is about a larger group, the measured group is a sample and the answer is a statistic."),
             ("Асуулт бүрд популяци нь ямар бүлэг вэ? Тэр бүлгийг бүтнээр нь хэмжсэн үү?", "What is the population in each question? Was all of it measured?"), None)


@A.kind("reverse", 2, [(240, 84), (240, 90), (360, 168)])
def _(N, K):
    p = Q(K, N)
    ans = p.q
    assert min(m for m in range(1, N + 1) if any(Q(k, m) == p for k in range(m + 1))) == ans
    return P(f"Багийн ${N}$ өрхийн ${K}$ нь малтай, өөрөөр хэлбэл $p = {F(K, N)}$. Санамсаргүй $n$ өрхийн түүвэр авна. Түүврийн пропорц $\\hat{{p}}$ нь $p$-тэй яг тэнцэж болох хамгийн бага $n$ хэд вэ?",
             f"${K}$ of the ${N}$ homes in a village keep animals, so $p = {F(K, N)}$. A random sample of $n$ homes will be taken. What is the least $n$ for which the sample proportion $\\hat{{p}}$ can be exactly equal to $p$?",
             n(ans), [w(p.p, "numerator", "Энэ бол хураангуйлсан бутархайн хүртвэр буюу түүвэр дэх малтай өрхийн тоо.", "That is the numerator of the reduced fraction, the number of homes with animals in the sample."),
                      w(Q(N, ans), "common-factor", "Энэ бол хураангуйлахдаа хуваасан тоо.", "That is the number by which the fraction was reduced."),
                      w(2 * ans, "not-least", "Ингэж тэнцэж болно, гэхдээ үүнээс бага түүвэр бий.", "It can be equal then, but a smaller sample works too."),
                      w(K, "other-step", "Энэ бол популяци дахь малтай өрхийн тоо.", "That is the number of homes with animals in the population.")],
             (f"$p = {F(K, N)} = {rat(p)}$. $\\hat{{p}} = {F('k', 'n')}$ бөгөөд $k$, $n$ нь натурал тоо. Бутархай ${rat(p)}$ хураагдахгүй тул $n$ нь {W(ans, 'dat')} хуваагдах ёстой. Хамгийн бага нь $n = {ans}$.",
              f"$p = {F(K, N)} = {rat(p)}$. $\\hat{{p}} = {F('k', 'n')}$ with whole numbers $k$ and $n$. The fraction ${rat(p)}$ cannot be reduced, so $n$ must be a multiple of ${ans}$. The least is $n = {ans}$."),
             ("$p$-г хураагдахгүй бутархай болгоорой.", "Write $p$ as a fraction in lowest terms."), [f"Eq(Rational({K},{N}), Rational({p.p},{ans}))", f"Eq(gcd({p.p},{ans}), 1)"])


def flowers(poly, cells, counts):
    spots = {0: [], 1: [(.5, .5)], 2: [(.3, .3), (.7, .7)], 3: [(.25, .25), (.5, .72), (.75, .25)], 4: [(.27, .27), (.73, .27), (.27, .73), (.73, .73)]}
    pts = [(x + a, y + b) for (x, y), c in zip(cells, counts) for a, b in spots[c]]
    sq = [[(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)] for x, y in cells]
    X, Y = max(p[0] for p in poly), max(p[1] for p in poly)
    # every shaded square lies inside the convex bed
    for s in sq:
        for q in s:
            assert all((b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]) >= 0 for a, b in zip(poly, poly[1:] + poly[:1])), (poly, q)
    return plane(x=(-1, X + 1), y=(-1, Y + 1), bare=True, paths=[list(poly) + [poly[0]]] + [s + s[:1] for s in sq], regions=sq, points=pts)


@A.kind("figure", 2, [([(0, 0), (10, 0), (8, 6), (2, 6)], [(1, 1), (4, 4), (6, 2), (8, 0), (3, 2)], [2, 0, 3, 1, 4]),
                      ([(0, 0), (10, 0), (0, 8)], [(0, 6), (2, 1), (4, 3), (7, 0)], [1, 2, 0, 3]),
                      ([(0, 0), (9, 0), (9, 4), (5, 8), (0, 8)], [(1, 1), (3, 6), (7, 2), (5, 4)], [2, 3, 1, 4])])
def _(poly, cells, cnt):
    area = abs(sum(Q(a[0] * b[1] - b[0] * a[1], 2) for a, b in zip(poly, poly[1:] + poly[:1])))
    m, k = Q(sum(cnt), len(cnt)), len(cnt)
    ans = m * area
    assert ans.q == 1 and area.q == 1
    X, Y = max(p[0] for p in poly), max(p[1] for p in poly)
    return P(f"Зурагт цэцгийн мандлыг тороор дүрслэв. Нэг нүд $1$ м². Санамсаргүй авсан ${k}$ нүдийг будаж, тэдгээрт ургасан цэцэг бүрийг цэгээр тэмдэглэжээ. Мандалд нийт ойролцоогоор хэдэн цэцэг ургасан бэ?",
             f"The figure shows a flower bed on a grid. One square is $1$ m². ${k}$ squares taken at random are shaded, and every flower in them is marked with a dot. About how many flowers are there in the whole bed?",
             n(ans), [w(sum(cnt), "sample-for-population", "Энэ бол зөвхөн будсан нүднүүд дэх цэцгийн тоо.", "That counts only the flowers in the shaded squares."),
                      w(m * X * Y, "bounding-rectangle", "Мандлыг бүтэн тэгш өнцөгт гэж үзжээ. Ирмэг нь зарим нүдийг огтолсон.", "This takes the bed for a full rectangle, but its edges cut some of it off."),
                      w(area, "area-only", "Энэ бол мандлын талбай. Нэг нүдэнд дунджаар хэдэн цэцэг байгааг тооцоогүй байна.", "That is the area of the bed. The mean number of flowers in a square has not been used."),
                      w(sum(cnt) * area, "not-divided", f"Цэцгийн тоог ${k}$ нүдэнд хувааж дундаж олоогүй байна.", f"The number of flowers has not been divided by the ${k}$ squares.")],
             (f"Будсан ${k}$ нүдэнд ${sum(cnt)}$ цэцэг байгаа тул нэг нүдэнд дунджаар ${sum(cnt)} : {k} = {nm(m)}$. Мандлын талбай ${area}$ м². Нийт ойролцоогоор ${nm(m)} \\cdot {area} = {ans}$ цэцэг.",
              f"The ${k}$ shaded squares hold ${sum(cnt)}$ flowers, so the mean is ${sum(cnt)} : {k} = {nm(m)}$ a square. The area of the bed is ${area}$ m². In all there are about ${nm(m)} \\cdot {area} = {ans}$ flowers."),
             ("Нэг нүдэнд дунджаар хэдэн цэцэг байна вэ? Мандал хэдэн нүднээс тогтох вэ?", "How many flowers are there in a square on average? How many squares does the bed cover?"),
             [f"Eq(Rational({sum(cnt)},{k})*{area}, {ans})"], fig=flowers(poly, cells, cnt))


@A.kind("figure", 3, [(2, 6, 80, 126), (2, 5, 40, 144), (1, 4, 50, 108)])
def _(r, R, m, a):
    k = Q(R, r) ** 2
    N, t = m * k, Q(a, 360)
    ans = N * t
    assert N.q == 1 and ans.q == 1 and (m * t).q == 1
    pts = {"O": (0, 0), "A": (R, 0), "K": (R + r + 2.2, 0), "B": (R + 2 * r + 2.2, 0)}
    from math import cos, radians
    pts["C"] = (pts["K"][0] + r * cos(radians(a)), r * sin(radians(a)))
    pts["t1"], pts["t2"], pts["t3"] = (R / 2, .13 * R), (pts["K"][0] + .1 * r, -r - .7), (pts["K"][0], r + .6)
    pts["t4"], pts["t5"] = (0, -R - .7), (0, R + .6)

    def fig(j):
        return geo_fig(pts, [circle("O", R), seg("O", "A"), note("t1", f"{R} " + ("см", "cm")[j]), circle("K", r), arc("K", r, 0, a, sector=True, fill=True), note("t3", f"{a}°"),
                             note("t2", f"{r} " + ("см", "cm")[j]), note("t4", ("популяци", "population")[j]), seg("K", "B")], height=190)
    return P(f"Зурагт санал асуулгын дүнг дугуй диаграммаар үзүүлэв. Дугуй бүрийн талбай хүний тоотой пропорционал. Жижиг дугуй нь ${m}$ хүний санамсаргүй түүвэр, түүний будсан сектор «тийм» гэсэн хүмүүс. Дугуйн радиус ${r}$ см ба ${R}$ см. Популяцид «тийм» гэх хүн ойролцоогоор хэд вэ?",
             f"The figure shows the result of a survey with pie charts. The area of each circle is proportional to the number of people. The small circle is a random sample of ${m}$ people, and its shaded sector stands for those who said “yes”. The radii are ${r}$ cm and ${R}$ cm. About how many people in the population would say “yes”?",
             n(ans), [w(m * Q(R, r) * t, "linear-scale", "Радиусын харьцааг квадрат зэрэгт дэвшүүлээгүй байна. Талбайн харьцаа хэрэгтэй.", "The ratio of the radii has not been squared. The ratio of the areas is needed."),
                      w(N, "whole-population", "Энэ бол бүх популяцийн хэмжээ.", "That is the size of the whole population."),
                      w(m * t, "sample-for-population", "Энэ бол түүвэр дэх «тийм» гэсэн хүний тоо.", "That is the number of people who said “yes” in the sample."),
                      w(N - ans, "other-part", "Энэ бол «тийм» гэхгүй хүний тоо.", "That is the number of people who would not say “yes”.")],
             (f"Талбайн харьцаа $\\left({F(R, r)}\\right)^2 = {nm(k)}$ тул популяци ${m} \\cdot {nm(k)} = {N}$ хүнтэй. Түүврийн «тийм» гэсэн хэсэг ${F(a, 360)} = {nm(t)}$. Үнэлгээ нь ${nm(t)} \\cdot {N} = {ans}$.",
              f"The ratio of the areas is $\\left({F(R, r)}\\right)^2 = {nm(k)}$, so the population has ${m} \\cdot {nm(k)} = {N}$ people. The “yes” part of the sample is ${F(a, 360)} = {nm(t)}$. The estimate is ${nm(t)} \\cdot {N} = {ans}$."),
             ("Радиус хэд дахин ихсэхэд талбай хэд дахин ихсэх вэ?", "When the radius is some times as large, how many times as large is the area?"),
             [f"Eq({m}*Rational({R},{r})**2*Rational({a},360), {ans})"], fig=(fig(0), fig(1)))


@A.kind("modelling", 2, [([33, 8, 60, 19, 47],), ([52, 17, 9, 38],), ([28, 72, 5, 44, 21, 57],)])
def _(xs):
    m, k = max(xs), len(xs)
    g = Q(m - k, k)
    ans = m + g
    assert g.q == 1
    return P(f"Гүйлтийн тэмцээнд оролцогчид $1$-ээс эхлэн дараалсан дугаартай. Санамсаргүй таарсан ${k}$ гүйгчийн дугаар ${',\\ '.join(map(str, xs))}$ байв. Хамгийн их дугаар хүртэлх ${k}$ завсар бүрд дунджаар хэдэн үзэгдээгүй дугаар байна, түүнээс цааш бас төдий тооны дугаар байгаа гэж үзье. Нийт хэдэн гүйгч оролцсон гэж үнэлэх вэ?",
             f"The runners in a race are numbered one after another from $1$. ${k}$ runners met at random have the numbers ${',\\ '.join(map(str, xs))}$. Up to the greatest number there are ${k}$ gaps. Find the mean number of unseen numbers in a gap, and suppose that just as many numbers lie beyond the greatest one. What is the estimate for the number of runners?",
             n(ans), [w(m, "sample-maximum", "Энэ бол зөвхөн харсан хамгийн их дугаар. Түүнээс их дугаар үлдсэн байж болно.", "That is only the greatest number seen. Greater ones may be left."),
                      w(m + g + 1, "seen-counted", f"Үзэгдээгүй дугаарыг тоолохдоо харсан ${k}$ дугаарыг хасаагүй байна.", f"The ${k}$ numbers that were seen have not been taken away before dividing."),
                      w(g, "other-step", "Энэ бол нэг завсарт дунджаар ногдох үзэгдээгүй дугаарын тоо.", "That is the mean number of unseen numbers in one gap."),
                      w(m - k, "other-step", "Энэ бол хамгийн их дугаар хүртэлх бүх үзэгдээгүй дугаарын тоо.", "That is the number of all unseen numbers up to the greatest.")],
             (f"Хамгийн их дугаар ${m}$. Түүн хүртэл ${m} - {k} = {m-k}$ дугаар үзэгдээгүй. Нэг завсарт дунджаар ${m-k} : {k} = {g}$ ногдоно. Үнэлгээ нь ${m} + {g} = {ans}$ гүйгч.",
              f"The greatest number is ${m}$. Up to it ${m} - {k} = {m-k}$ numbers were not seen. That is ${m-k} : {k} = {g}$ for a gap on average. The estimate is ${m} + {g} = {ans}$ runners."),
             ("Дугааруудыг өсөх дарааллаар бичээрэй. Эхний завсар $1$-ээс эхэлнэ.", "Write the numbers in increasing order. The first gap starts at $1$."), [f"Eq({m} + Rational({m}-{k},{k}), {ans})"])


@A.kind("reverse", 3, [(60, 50, 5), (60, 40, 4), (70, 40, 7)])
def _(M, c, m):
    T = M * c
    D = Q(T, m) - Q(T, m + 1)
    assert D.q == 1 and Q(T, m).q == 1 and [x for x in range(1, c) if Q(T, x) - Q(T, x + 1) == D] == [m]
    return P(f"Нуурт ${M}$ загасыг тэмдэглээд тавьжээ. Дараа нь санамсаргүй барьсан ${c}$ загасны $m$ нь тэмдэгтэй байв. Нуурын загасны тоог $\\frac{{{M} \\cdot {c}}}{{m}}$ гэж үнэлнэ. Хэрэв барьсан ${c}$ загаснаас нэг илүү нь тэмдэгтэй байсан бол үнэлгээ {W(D, 'ins')} бага гарах байлаа. $m$-ийг олоорой.",
             f"${M}$ fish in a lake were marked and put back. Later $m$ of ${c}$ fish caught at random had a mark. The number of fish in the lake is estimated as $\\frac{{{M} \\cdot {c}}}{{m}}$. If one more of these ${c}$ fish had been marked, the estimate would have been smaller by ${D}$. Find $m$.",
             n(m), [w(m + 1, "wrong-root", "Энэ бол нэгээр нэмэгдсэн тоо буюу $m + 1$.", "That is the number increased by one, $m + 1$."),
                    w(Q(T, D), "product-not-solved", "Энэ бол $m(m + 1)$ үржвэр. $m$-ийг олох үлдсэн.", "That is the product $m(m + 1)$. It is still left to find $m$."),
                    w(Q(T, m), "estimate-for-m", "Энэ бол нуурын загасны үнэлгээ.", "That is the estimate for the number of fish.")],
             (f"$\\frac{{{T}}}{{m}} - \\frac{{{T}}}{{m + 1}} = {D}$. Хоёр талыг $m(m + 1)$-ээр үржүүлбэл ${T} = {D}m(m + 1)$, $m^2 + m - {T // D} = 0$, $(m - {m})(m + {m+1}) = 0$. $m > 0$ тул $m = {m}$.",
              f"$\\frac{{{T}}}{{m}} - \\frac{{{T}}}{{m + 1}} = {D}$. Multiply both sides by $m(m + 1)$: ${T} = {D}m(m + 1)$, so $m^2 + m - {T // D} = 0$ and $(m - {m})(m + {m+1}) = 0$. Since $m > 0$, $m = {m}$."),
             ("Хоёр үнэлгээний ялгаврыг тэгшитгэл болгож бичээрэй.", "Write the difference of the two estimates as an equation."), [f"Eq(Rational({T},{m}) - Rational({T},{m+1}), {D})"])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Хазайлт ба туршилтын төлөвлөгөө", "Bias and the plan of a study"),
         ("Хазайлт нь түүвэр томроход арилахгүй. Туршилтад бүлгүүд зөвхөн нэг зүйлээр ялгаатай байх ёстой.", "Bias does not go away when the sample grows. In an experiment the groups may differ in one thing only."),
         ("Судалгааны хазайлтыг олж, хэмжиж, засах.", "Find, measure and correct the bias of a study."),
         ("Хэнийг, хэзээ, яаж хэмжсэнийг асууна. Дараа нь хазайлтыг тооцоо болгон бичнэ.", "Ask who was measured, when and how. Then write the bias as a calculation."))

L1 = ("Сургуулийн бүх сурагчийн жагсаалтаас $60$ сурагчийг компьютер санамсаргүй авна.", "A computer takes $60$ pupils at random from the list of all pupils of the school.")
L2 = ("Компьютер тэднийг санамсаргүй $30$, $30$ болгон хувааж, нэг бүлэгт апп өгнө.", "The computer divides them at random into $30$ and $30$, and one group gets the app.")
L3 = ("Нэг сарын дараа хоёр бүлэг ижил шалгалт өгнө.", "A month later both groups take the same test.")
L4 = ("Хоёр бүлгийн бүх сурагчийн дундаж оноог харьцуулна.", "The mean scores of all the pupils in the two groups are compared.")
PLAN = [
    (2, [L1, ("Апп авахыг хүссэн $30$ сурагчид апп өгч, бусад нь аппгүй үлдэнэ.", "The $30$ pupils who want the app get it, and the others stay without it."), L3, L4],
     ("Апп хүссэн сурагчид бусдаасаа илүү хичээнгүй байж болно. Бүлгийг санамсаргүй хуваагаагүй тул онооны зөрүү аппаас болсон гэж хэлж чадахгүй.", "Pupils who want the app may work harder than the others. The groups were not formed at random, so the difference cannot be put down to the app.")),
    (3, [L1, L2, ("Апптай бүлэг хоёр сарын дараа, нөгөө бүлэг нэг сарын дараа шалгалт өгнө.", "The group with the app takes the test after two months and the other group after one month."), L4],
     ("Апптай бүлэг нэг сар илүү суралцана. Бүлгүүд хоёр зүйлээр ялгаатай болсон тул зөрүү аль нь болохыг мэдэхгүй.", "The group with the app learns for one month longer. The groups now differ in two things, so it is not known which one makes the difference.")),
    (4, [L1, L2, L3, ("Аппыг өдөр бүр ашигласан сурагчдын дунджийг нөгөө бүлгийн бүх сурагчийн дундажтай харьцуулна.", "The mean of those who used the app every day is compared with the mean of the whole other group.")],
     ("Өдөр бүр ашигласан сурагчид хамгийн хичээнгүй нь байж болно. Зөвхөн тэднийг тоолбол санамсаргүй хуваасан хоёр бүлгийг биш, өөрсдөө бүрдсэн бүлгийг харьцуулна.", "Those who used it every day may be the hardest workers. Counting only them compares a group that formed itself, not the two random groups.")),
]


@B.kind("find-the-mistake", 1, [(0,), (1,), (2,)])
def _(i):
    a, rows, why = PLAN[i]
    t = lambda k, h: table(h, [(f"${j + 1}$", r[k]) for j, r in enumerate(rows)])
    fb = {1: ("Жагсаалтаас санамсаргүй авсан нь зөв. Дүгнэлт бүх сургуульд хамаарна.", "Taking them at random from the list is right. The result then holds for the whole school."),
          2: ("Санамсаргүй хуваасан нь хоёр бүлгийг адил эхлүүлнэ.", "The random division lets the two groups start alike."),
          3: ("Хугацаа ба шалгалт хоёр бүлэгт ижил байна.", "The time and the test are the same for both groups."), 4: ("Хоёр бүлгийг бүтнээр нь харьцуулсан нь зөв.", "Comparing the two whole groups is right.")}
    return P(f"Апп математикийн оноог дээшлүүлдэг эсэхийг шалгах туршилтын төлөвлөгөөг хүснэгтэд бичив. Нэг мөр нь дүгнэлтийг найдваргүй болгоно. Тэр мөрийн дугаарыг бичээрэй.{t(0, ('Мөр', 'Алхам'))}",
             f"The table is the plan of an experiment to test whether an app raises the marks in maths. One line makes the conclusion unreliable. Write the number of that line.{t(1, ('Line', 'Step'))}",
             n(a), [w(j, "sound-step", *fb[j]) for j in range(1, 5) if j != a], why,
             ("Хоёр бүлэг аппаас өөр ямар зүйлээр ялгаатай болж байна вэ?", "In what other way than the app do the two groups become different?"), None)


PLOTS = [
    (2, ("бордооны", "the fertiliser"), [(2, 8, 0), (3, 8, 1), (3, 5, 0), (2, 5, 1), (3, 8, 0)]),
    (0, ("усны", "the water"), [(2, 8, 1), (3, 5, 1), (2, 5, 0), (3, 8, 1), (3, 8, 0)]),
    (1, ("нарны гэрлийн", "the sunlight"), [(3, 5, 0), (2, 8, 0), (3, 5, 1), (3, 8, 1), (2, 5, 1)]),
]


@B.kind("compare", 1, [(0,), (1,), (2,)])
def _(i):
    f, name, rows = PLOTS[i]
    diff = lambda a, b: [j for j in range(3) if rows[a][j] != rows[b][j]]
    good = [(a + 1, b + 1) for a, b in combinations(range(5), 2) if diff(a, b) == [f]]
    other = [(a + 1, b + 1) for a, b in combinations(range(5), 2) if len(diff(a, b)) == 1 and diff(a, b) != [f]]
    many = [(a + 1, b + 1) for a, b in combinations(range(5), 2) if len(diff(a, b)) > 1 and f in diff(a, b)]
    assert len(good) == 1 and other, (good, other)
    (a, b), ra, rb = good[0], rows[good[0][0] - 1], rows[good[0][1] - 1]
    t = lambda h, y: table(h, [(f"${j + 1}$", f"${r[0]}$", f"${r[1]}$", y[r[2]]) for j, r in enumerate(rows)])
    return P(f"Таван талбайд нэг үрийн төмс тарьжээ. Хүснэгтэд долоо хоногт өгөх ус (л/м²), өдрийн нарны цаг, бордоо өгсөн эсэхийг бичив. Зөвхөн {name[0]} нөлөөг харуулах хоёр талбайн дугаарыг бага тооноос нь эхлэн бичээрэй.{t(('Талбай', 'Ус', 'Нар', 'Бордоо'), ('үгүй', 'тийм'))}",
             f"Potatoes of one kind are planted on five plots. The table gives the water in a week (l/m²), the hours of sun in a day and whether fertiliser was used. Write the numbers of the two plots whose comparison shows the effect of {name[1]} alone, the smaller number first.{t(('Plot', 'Water', 'Sun', 'Fertiliser'), ('no', 'yes'))}",
             ls((a, b)), [w(ls(x), "wrong-factor", "Энэ хоёр талбай нэг зүйлээр ялгаатай ч асуусан зүйлээр биш.", "These two plots differ in one thing, but not in the one asked about.") for x in other[:2]]
             + [w(ls(x), "two-factors", "Энэ хоёр талбай нэгээс олон зүйлээр ялгаатай. Аль нь нөлөөлснийг ялгах боломжгүй.", "These two plots differ in more than one thing, so the effects cannot be told apart.") for x in many],
             (f"Бусад хоёр нөхцөл нь ижил, зөвхөн асуусан нөхцөл нь өөр хос хэрэгтэй. Ийм хос ганц байна: ${a}$ ба ${b}$.", f"We need a pair that is alike in the other two conditions and differs only in the one asked about. There is just one such pair: ${a}$ and ${b}$."),
             ("Бусад хоёр багана нь яг ижил хоёр мөрийг хайгаарай.", "Look for two rows that agree in the other two columns."),
             [f"Eq(Abs({ra[0]}-{rb[0]})*{int(f!=0)} + Abs({ra[1]}-{rb[1]})*{int(f!=1)} + Abs({ra[2]}-{rb[2]})*{int(f!=2)}, 0)", f"Ne({ra[f]}, {rb[f]})"])


SURV = [(30, 80, ("спорт зал барихыг дэмждэг үү", "Do you support building a sports hall?")), (20, 95, ("өдөр бүр дасгал хийдэг үү", "Do you exercise every day?")), (60, 10, ("чөлөөт цагаараа ихэвчлэн суудаг уу", "Do you mostly sit in your free time?"))]


@B.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    r, g, (qm, qe) = SURV[i]
    m = Q(g - r, 100)
    v = r + m * 40
    assert v.q == 1 and v % 10 == 0
    fig = tuple(plane(x=(0, 60), y=(0, 70), data=True, xStep=10, yStep=10, paths=[[(0, r), (60, float(r + 60 * m))]], points=[(0, r), (40, int(v))],
                      xLabel=("Заалны үүдэнд (%)", "At the gym door (%)")[k], yLabel=("Тийм (%)", "Yes (%)")[k]) for k in (0, 1))
    return P(f"«Та {qm}?» гэсэн судалгаанд асуусан хүмүүсийн $x\\%$ нь спорт заалны үүдэнд, бусад нь санамсаргүй таарсан хотын иргэд байв. Зурагт «тийм» гэсэн хариултын хувь $x$-ээс яаж хамаарахыг үзүүлэв. Заалны үүдэнд асуусан хүмүүсийн хэдэн хувь нь «тийм» гэдэг вэ?",
             f"In a survey with the question “{qe}”, $x\\%$ of the people were asked at the door of a gym, and the others were residents of the city met at random. The figure shows how the percent of “yes” answers depends on $x$. What percent of the people asked at the gym say “yes”?",
             pc(g), [w(pc(r), "read-at-zero", "Энэ бол $x = 0$ үеийн утга буюу санамсаргүй таарсан иргэдийн хувь.", "That is the value at $x = 0$, the percent among the residents met at random."),
                     w(pc(r + 60 * m), "edge-of-graph", "Энэ бол $x = 60$ үеийн утга. Тэнд асуусан хүмүүсийн $40\\%$ нь санамсаргүй иргэд хэвээр байна.", "That is the value at $x = 60$. There $40\\%$ of the people are still random residents."),
                     w(pc(abs(g - r)), "slope-only", "Энэ бол шулууны $x = 0$-ээс $x = 100$ хүртэлх өөрчлөлт.", "That is the change of the line from $x = 0$ to $x = 100$."),
                     w(pc(v), "read-at-forty", "Энэ бол $x = 40$ үеийн утга.", "That is the value at $x = 40$.")],
             (f"Бүх хүнийг заалны үүдэнд асуувал $x = 100$. Шулуун $(0, {r})$, $(40, {v})$ цэгийг дайрах тул $x$ нь $40$-өөр өсөхөд утга ${nm(abs(v-r))}$ пунктээр {'өснө' if m > 0 else 'буурна'}. $x$ нь $100$-гаар өсөхөд өөрчлөлт ${nm(abs(v-r))} \\cdot 2.5 = {abs(g-r)}$. Иймд ${r} {'+' if m > 0 else '-'} {abs(g-r)} = {g}$ хувь.",
              f"If everybody is asked at the gym, $x = 100$. The line passes through $(0, {r})$ and $(40, {v})$, so when $x$ grows by $40$ the value {'rises' if m > 0 else 'falls'} by ${nm(abs(v-r))}$. For $100$ the change is ${nm(abs(v-r))} \\cdot 2.5 = {abs(g-r)}$. So it is ${r} {'+' if m > 0 else '-'} {abs(g-r)} = {g}$ percent."),
             ("Заалны үүдэнд л асуусан судалгаанд $x$ хэд байх вэ?", "What is $x$ when all the people are asked at the gym?"), [f"Eq({r} + Rational({v}-{r},40)*100, {g})"], fig=fig)


WAVE = [(20, 6, 12, 3, 12), (20, 6, 12, 3, 6), (15, -4, 8, 2, 8)]


@B.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    c, a, T, t0, st = WAVE[i]
    f = lambda t: c + a * sin(2 * pi * t / T)
    vals = [round(f(t0 + j * st), 6) for j in range(int(T / st) * 2)]
    mean = Q(sum(int(round(v)) for v in vals), len(vals))
    ans = mean - c
    assert all(abs(v - round(v)) < 1e-6 for v in vals)
    lo, hi = c - abs(a), c + abs(a)
    X, Y = (0, 2 * T), (lo - 2, hi + 2)
    fig = tuple(plane(x=X, y=Y, data=True, xStep=T // 4, yStep=2 if abs(a) == 6 else 1, paths=curve(f, X, Y, 160), xLabel=("Цаг", "Hours")[k], yLabel="°C") for k in (0, 1))
    seen = sorted({int(round(v)) for v in vals})
    lst = ",\\ ".join(map(str, seen))
    return P(f"Хүлэмжийн температур зурагт үзүүлсэн долгионоор үргэлж давтагдана. Хэмжигч эхлээд ${t0}$ цагийн дараа, цаашид ${st}$ цаг тутам удаан хугацаанд хэмжинэ. Хэмжилтүүдийн дунджаас жинхэнэ дундаж температурыг хасахад хэдэн градус гарах вэ?",
             f"The temperature in a greenhouse repeats for ever as the wave in the figure. A device measures it first after ${t0}$ hours and then every ${st}$ hours for a long time. What do you get, in degrees, when you subtract the true mean temperature from the mean of the measurements?",
             n(ans), [w(mean, "mean-not-difference", "Энэ бол хэмжилтүүдийн дундаж. Жинхэнэ дунджийг хасаагүй байна.", "That is the mean of the measurements. The true mean has not been subtracted."),
                      w(2 * abs(a), "whole-height", "Энэ бол хамгийн их ба хамгийн бага температурын зөрүү.", "That is the difference between the greatest and the least temperature."),
                      w(-ans if ans else a, "sign" if ans else "one-height", *(("Хасах дараалал солигджээ. Хэмжилтийн дунджаас жинхэнэ дунджийг хасна.", "The order is reversed. Subtract the true mean from the mean of the measurements.") if ans else ("Хэмжилтүүд ээлжлэн өндөр, нам гарна. Зөвхөн өндрийг нь авчээ.", "The measurements are high and low in turn. Only the high ones were taken."))),
                      w(0 if ans else -a, "no-bias" if ans else "one-height", *(("Хэмжилт бүр долгионы яг нэг байрлалд таарна. Иймд олон хэмжсэн ч зөрүү арилахгүй.", "Every measurement falls on the same place of the wave. So measuring often does not remove the difference.") if ans else ("Хэмжилтүүд ээлжлэн өндөр, нам гарна. Зөвхөн намыг нь авчээ.", "The measurements are high and low in turn. Only the low ones were taken."))),
                      w(c, "true-mean", "Энэ бол жинхэнэ дундаж температур.", "That is the true mean temperature.")],
             (f"Долгион дунд шулуунтайгаа тэгш хэмтэй тул жинхэнэ дундаж $\\frac{{{lo} + {hi}}}{{2}} = {c}$ градус. Үе нь ${T}$ цаг тул ${st}$ цаг тутмын хэмжилтэд зөвхөн {'нэг утга' if len(seen) == 1 else 'хоёр утга ээлжлэн'} гарна: ${lst}$. Тэдгээрийн дундаж ${nm(mean)}$. Зөрүү нь ${nm(mean)} - {c} = {nm(ans)}$.",
              f"The wave is symmetric about its middle line, so the true mean is $\\frac{{{lo} + {hi}}}{{2}} = {c}$ degrees. The period is ${T}$ hours, so measuring every ${st}$ hours gives only {'one value' if len(seen) == 1 else 'two values in turn'}: ${lst}$. Their mean is ${nm(mean)}$. The difference is ${nm(mean)} - {c} = {nm(ans)}$."),
             ("Хэмжилт бүр долгионы ямар байрлалд таарахыг графикаас хараарай.", "See on the graph where on the wave each measurement falls."), [f"Eq(Rational({sum(seen)},{len(seen)}) - Rational({lo}+{hi},2), {ans})"], fig=fig)


@B.kind("figure", 3, [((2, 5, 3), (5, 2, 10), 1), ((4, 1, 5), (3, 8, 4), 0), ((3, 5, 2), (2, 6, 7), 0)])
def _(ws_, hs, j):
    land = [a * b for a, b in zip(ws_, hs)]
    W_, T = sum(ws_), sum(land)
    assert W_ == 10 and len(set(ws_)) > 1 and len(set(land)) > 1
    one, two = Q(100 * ws_[j], W_), Q(100 * land[j], T)
    ans = one - two
    rel = 100 * ans / two
    assert one.q == two.q == 1 and ans > 0
    nam = (("зүүн захын", "left"), ("дунд талын", "middle"))[j]
    bars, x0 = [], 0
    for a, b in zip(ws_, hs):
        bars.append([(x0, 0), (x0, b), (x0 + a, b), (x0 + a, 0)])
        x0 += a
    fig = tuple(plane(x=(0, 10), y=(0, max(hs) + 1), data=True, regions=bars, paths=bars, xStep=1, yStep=1, xLabel=("км", "km")[k], yLabel=("км", "km")[k]) for k in (0, 1))
    return P(f"Зурагт хэвтээ тэнхлэгийн дагуух шулуун замын хажууд зэрэгцсэн тэгш өнцөгт гурван тариаланг дүрслэв. Түүвэрт нэг тариалан авах хоёр арга бий. I арга: замын $10$ км хэсэгт санамсаргүй нэг цэг тэмдэглээд, хажуугийн тариаланг нь авна. II арга: гурван тариалангийн газар дээр санамсаргүй нэг цэг тэмдэглээд, тэр цэг байгаа тариаланг авна. {nam[0].capitalize()} тариаланг авах магадлал I аргад II аргынхаас хэдэн пунктээр их вэ?",
             f"The figure shows three rectangular fields side by side along a straight road, which is the horizontal axis. There are two ways to take one field as a sample. Way I: mark a random point on the $10$ km of the road and take the field next to it. Way II: mark a random point on the land of the three fields and take the field that holds it. By how many percentage points is the probability of taking the {nam[1]} field greater in way I than in way II?",
             n(ans), [w(one, "one-way-only", "Энэ бол I аргын магадлал. II аргынхыг хасаагүй байна.", "That is the probability in way I. The one in way II has not been subtracted."),
                      w(two, "one-way-only", "Энэ бол II аргын магадлал. I аргынхаас хасаарай.", "That is the probability in way II. Subtract it from the one in way I."),
                      w(rel, "relative-for-points", "Энэ бол II аргын магадлалтай харьцуулсан өсөлтийн хувь. Пунктээр асуусан.", "That is the growth in percent of the probability in way II. Percentage points are asked.") if rel.q == 1 else
                      w(land[j], "land-size", "Энэ бол уг тариалангийн хэмжээ, квадрат километрээр.", "That is the size of this field in square kilometres.")],
             (f"I аргад магадлал зам дагуух уртаас хамаарна: ${F(ws_[j], W_)} = {one}\\%$. II аргад газрын хэмжээнээс хамаарна: ${F(f'{ws_[j]} \\cdot {hs[j]}', ' + '.join(map(str, land)))} = {F(land[j], T)} = {two}\\%$. Зөрүү нь ${one} - {two} = {ans}$ пункт. Аль ч аргаар гурван тариалан адил магадлалтай гарахгүй тул хоёул хазайлттай.",
              f"In way I the probability depends on the length along the road: ${F(ws_[j], W_)} = {one}\\%$. In way II it depends on the size of the land: ${F(f'{ws_[j]} \\cdot {hs[j]}', ' + '.join(map(str, land)))} = {F(land[j], T)} = {two}\\%$. The difference is ${one} - {two} = {ans}$ points. In neither way do the three fields have equal chances, so both ways are biased."),
             ("I аргад юу чухал вэ: тариалангийн өргөн үү, хэмжээ юү? II аргад яах вэ?", "What matters in way I, the width of a field or its size? And in way II?"),
             [f"Eq(100*(Rational({ws_[j]},{W_}) - Rational({land[j]},{T})), {ans})"], fig=fig)


@B.kind("figure", 3, [(2, 6, 2, 7, 3), (1, 5, 2, 8, 4), (2, 8, 2, 3, 6)])
def _(m, b1, b0, x1, x0):
    y1, y0 = m * x1 + b1, m * x0 + b0
    eff, sun = b1 - b0, m * (x1 - x0)
    assert y1 - y0 == eff + sun
    f = tuple(plane(x=(0, 10), y=(0, 24), data=True, xStep=1, yStep=2, paths=[[(0, b1), (9, 9 * m + b1)] if 9 * m + b1 <= 24 else [(0, b1), (8, 8 * m + b1)], [(0, b0), (10, 10 * m + b0)]], blue=[1],
                    points=[(x1, y1), (x0, y0)], xLabel=("Нар (цаг)", "Sun (hours)")[k], yLabel=("Өндөр (см)", "Height (cm)")[k]) for k in (0, 1))
    return P("Зарим айл бордоотой, зарим нь бордоогүй суулгац тарьжээ. Зурагт өдрийн нарны цаг ба суулгацын өндрийн холбоог бордоотой бүлэгт улбар шар, бордоогүй бүлэгт цэнхэр шулуунаар үзүүлэв. Цэг бүр тухайн бүлгийн дундаж. Нар адил байхад бордоотой суулгац хэдэн сантиметр өндөр байх вэ?",
             "Some families used fertiliser for their seedlings and some did not. In the figure the orange line shows how the height of a seedling goes with the hours of sun in a day in the group with fertiliser, and the blue line in the group without it. Each point is the mean of its group. For the same sun, by how many centimetres is a seedling with fertiliser taller?",
             (f"${eff}$ см", f"${eff}$ cm"), [((f"${v}$ см", f"${v}$ cm"), t, x) for v, t, x in (
                 (y1 - y0, "raw-difference", ("Энэ бол хоёр бүлгийн дунджийн зөрүү. Бүлгүүдийн авсан нар адил биш.", "That is the difference of the two means. The groups did not get the same sun.")),
                 (sun, "sun-effect", ("Энэ бол нарны зөрүүнээс гарсан хэсэг.", "That is the part that comes from the difference in sun.")),
                 (eff + m, "one-hour-more", ("Нэг цагаар зөрүүтэй хоёр цэгийг харьцуулжээ.", "Two points one hour apart were compared.")),
                 (y1, "one-value", ("Энэ бол бордоотой бүлгийн дундаж өндөр.", "That is the mean height of the group with fertiliser.")))],
             (f"Нар адил байхад хоёр шулууны босоо зөрүүг харна. $0$ цагт энэ нь ${b1} - {b0} = {eff}$ см, шулуунууд параллель тул бусад цагт ч мөн адил. Дунджуудын зөрүү ${y1} - {y0} = {y1-y0}$ см нь ${x1}$ ба ${x0}$ цагийн нарны ялгааг бас агуулна.",
              f"For the same sun look at the vertical distance of the two lines. At $0$ hours it is ${b1} - {b0} = {eff}$ cm, and the lines are parallel, so it is the same for every number of hours. The difference of the means, ${y1} - {y0} = {y1-y0}$ cm, also contains the difference between ${x1}$ and ${x0}$ hours of sun."),
             ("Нэг босоо шулуун дээр байгаа хоёр цэгийг харьцуулаарай.", "Compare two points on one vertical line."), [f"Eq(({y1}-{y0}) - {m}*({x1}-{x0}), {eff})"], fig=f)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: загварчлал зохиох нэг алхам", "Drill: one step in planning a simulation"),
         ("Загварчлалыг явуулахгүй. Зөвхөн асуусан алхмыг хийнэ.", "Do not run the simulation. Do only the step that is asked."),
         ("Мэдэгдсэн магадлалд тохирох санамсаргүй хэрэгсэл бэлтгэх.", "Prepare a random device that matches a given probability."),
         ("Хэрэгслийн бүх үр дүн адил боломжтой байх ёстой. Хэд нь үзэгдэлд оногдохыг тоолно.", "All outcomes of the device must be equally likely. Count how many of them stand for the event."))


@C.kind("stripped-drill", 1, [(2, 7), (1, 4), (2, 3)])
def _(a, b):
    use = 10 // b * b
    ans = 10 - use
    assert all((u * a) % b for u in range(use + 1, 11)), "a larger use would work"
    return P(f"Магадлал нь ${F(a, b)}$ үзэгдлийг $0$-ээс $9$ хүртэлх нэг санамсаргүй цифрээр загварчилна. Зарим цифрийг алгасаж, дараагийн цифрийг авна. Хамгийн багадаа хэдэн цифрийг алгасах цифр болгох вэ?",
             f"An event with probability ${F(a, b)}$ is simulated with one random digit from $0$ to $9$. Some digits are skipped and the next digit is taken. What is the least number of the ten digits that must be skipped?",
             n(ans), [w(use, "used-not-skipped", "Энэ бол ашиглах цифрийн тоо.", "That is the number of digits in use."), w(use // b * a, "hits-not-skipped", "Энэ бол үзэгдэлд оногдох цифрийн тоо.", "That is the number of digits that stand for the event."),
                      w(10 - a, "fraction-misread", f"Энд зөвхөн {W(a, 'acc')} хассан байна. Хуваарь ${b}$ чухал.", f"This only takes ${a}$ away. The denominator ${b}$ is what matters."), w(0, "all-digits", f"Арван цифрийн ${F(a, b)}$ хэсэг бүхэл тоо биш.", f"${F(a, b)}$ of ten digits is not a whole number.")],
             (f"Ашиглах цифрийн тоо {W(b, 'dat')} хуваагдах ёстой. $10$-аас ихгүй ийм хамгийн их тоо ${use}$. Тэдгээрийн ${use // b * a}$ нь үзэгдэлд оногдоно. Алгасах нь $10 - {use} = {ans}$.",
              f"The number of digits in use must be a multiple of ${b}$. The greatest such number up to $10$ is ${use}$, and ${use // b * a}$ of them stand for the event. So $10 - {use} = {ans}$ are skipped."),
             (f"Ашиглах цифрийн ${F(a, b)}$ хэсэг бүхэл тоо байх ёстой.", f"${F(a, b)}$ of the digits in use must be a whole number."), [f"Eq(10 - {b}*floor(Rational(10,{b})), {ans})"])


@C.kind("stripped-drill", 1, [(3, 8), (5, 16), (3, 32)])
def _(a, b):
    ans = b.bit_length() - 1
    assert 2 ** ans == b and a % 2
    return P(f"Магадлал нь ${F(a, b)}$ үзэгдлийг зөвхөн шударга зоосоор загварчилна. Нэг давталтад зоосыг $n$ удаа шидэж, үр дүнгийн дарааллуудын заримыг үзэгдэлд оноож, нэгийг ч алгасахгүй. Хамгийн бага $n$ хэд вэ?",
             f"An event with probability ${F(a, b)}$ is simulated with fair coins only. In one trial a coin is tossed $n$ times, some of the orders of results stand for the event, and none is skipped. What is the least $n$?",
             n(ans), [w(b // 2, "two-times-n", f"$n$ шидэлтэд $2n$ биш, $2^n$ дараалал гарна.", "In $n$ tosses there are $2^n$ orders, not $2n$."), w(b, "denominator", "Энэ бол үр дүнгийн дарааллын тоо, шидэлтийн тоо биш.", "That is the number of orders, not the number of tosses."),
                      w(ans - 1, "too-few", f"Ийм цөөн шидэлтэд ${2 ** (ans - 1)}$ дараалал л гарна. Магадлал таарахгүй.", f"So few tosses give only ${2 ** (ans - 1)}$ orders, and the probability cannot be matched."), w(a, "numerator", "Энэ бол үзэгдэлд оногдох дарааллын тоо.", "That is the number of orders that stand for the event.")],
             (f"$n$ шидэлтэд $2^n$ адил боломжтой дараалал бий. ${F(a, b)}$ хураагдахгүй тул $2^n$ нь {W(b, 'dat')} хуваагдах ёстой. $2^{ans} = {b}$ тул $n = {ans}$, үзэгдэлд ${a}$ дараалал онооно." if a != ans else
              f"$n$ шидэлтэд $2^n$ адил боломжтой дараалал бий. ${F(a, b)}$ хураагдахгүй тул $2^n$ нь {W(b, 'dat')} хуваагдах ёстой. $2^{ans} = {b}$ тул $n = {ans}$.",
              f"$n$ tosses have $2^n$ equally likely orders. ${F(a, b)}$ cannot be reduced, so $2^n$ must be a multiple of ${b}$. $2^{ans} = {b}$, so $n = {ans}$, and ${a}$ of the orders stand for the event." if a != ans else
              f"$n$ tosses have $2^n$ equally likely orders. ${F(a, b)}$ cannot be reduced, so $2^n$ must be a multiple of ${b}$. $2^{ans} = {b}$, so $n = {ans}$."),
             ("$n$ шидэлтэд хэдэн адил боломжтой дараалал байх вэ?", "How many equally likely orders are there in $n$ tosses?"), [f"Eq(2**{ans}, {b})", f"Eq(gcd({a},{b}), 1)"])


@C.kind("stripped-drill", 1, [(200, 25, 45), (400, 20, 30), (100, 50, Q(25, 2))])
def _(T, m, p):
    d = 1
    while (Q(p) * 10 ** d / 100).q != 1:
        d += 1
    ans = T * m * d
    word = {1: ("нэг цифр", "one digit"), 2: ("хоёр цифр", "two digits"), 3: ("гурван цифр", "three digits")}[d]
    return P(f"Мэдэгдлээр хүмүүсийн {pc(p)} нь шинэ маршрутыг дэмждэг. Үүнийг санамсаргүй цифрээр загварчилна: ${T}$ давталт, давталт бүрд ${m}$ хүн. Нэг хүнд аль болох цөөн, бүгдэд нь ижил тооны цифр авч, нэгийг ч алгасахгүй бол нийт хэдэн цифр хэрэгтэй вэ?",
             f"It is claimed that {pc(p)} of the people support a new route. This is simulated with random digits: ${T}$ trials with ${m}$ people in each. For every person the same number of digits is taken, as few as possible, and nothing is skipped. How many digits are needed in all?",
             n(ans), [w(T * m if d > 1 else 2 * T * m, "digits-per-person", f"{pc(p)} магадлалд нэг хүнд {word[0]} хэрэгтэй.", f"For the probability {pc(p)} each person needs {word[1]}."),
                      w(T * d, "sample-size-left-out", "Нэг давталтад нэг биш, олон хүн байгааг тооцоогүй байна.", "This forgets that there are many people in one trial, not one."),
                      w(m * d, "one-trial", "Энэ бол нэг давталтад хэрэгтэй цифрийн тоо.", "That is the number of digits for one trial."),
                      w((T + m) * d, "added", "Давталтын тоо ба хүний тоог нэмэх биш, үржүүлнэ.", "The number of trials and the number of people are multiplied, not added.")],
             (f"{pc(p)} нь ${F(int(Q(p) * 10 ** d / 100), 10 ** d)}$ тул нэг хүнд {word[0]} хэрэгтэй. Хүний тоо ${T} \\cdot {m} = {big(T * m)}$. Нийт ${big(T * m)} \\cdot {d} = {big(ans)}$ цифр.",
              f"{pc(p)} is ${F(int(Q(p) * 10 ** d / 100), 10 ** d)}$, so each person needs {word[1]}. The number of people is ${T} \\cdot {m} = {big(T * m)}$. In all ${big(T * m)} \\cdot {d} = {big(ans)}$ digits."),
             (f"{pc(p)}-ийг хуваарь нь $10$-ын зэрэг байх бутархайгаар бичээрэй.", f"Write {pc(p)} as a fraction with a power of $10$ below."), [f"Eq({T}*{m}*{d}, {ans})", f"Eq(Mod({S_(p)}*10**{d}, 100), 0)", f"Ne(Mod({S_(p)}*10**{d-1}, 100), 0)"])


def S_(p):
    p = Q(p)
    return f"Rational({p.p},{p.q})"


@C.kind("figure", 1, [(20, 35), (15, 40), (30, 15)])
def _(r, p):
    L = Q(2 * r * p, 100)
    assert L.q == 1
    from math import cos, radians
    a = 3.6 * p
    pts = {"O": (0, 0), "A": (3, 0), "B": (3 * cos(radians(a)), 3 * sin(radians(a))), "r": (1.5, -.35)}
    fig = tuple(geo_fig(pts, [circle("O", 3), arc("O", 3, 0, a, sector=True, fill=True), note("r", f"{r} " + u)], height=170) for u in ("см", "cm"))
    ap = f"${L}\\pi$"
    un = lambda x: (f"{x} см", f"{x} cm")
    return P(f"{pc(p)}-ийн магадлалтай үзэгдлийг загварчлахын тулд зурагт үзүүлсэн дугуйны секторыг будаж, эргэгч хийжээ. Будсан секторын нумын урт хэдэн сантиметр вэ? $\\pi$-г хариундаа үлдээгээрэй.",
             f"To simulate an event with probability {pc(p)}, a sector of the disc in the figure is painted and the disc is used as a spinner. How many centimetres long is the arc of the painted sector? Leave $\\pi$ in the answer.",
             un(ap), [(un(f"${nm(L / 2)}\\pi$"), "radius-for-diameter", ("Тойргийн уртыг $2\\pi r$ биш, $\\pi r$ гэж авчээ.", "The circumference is $2\\pi r$, not $\\pi r$.")),
                      (un(f"${2 * r}\\pi$"), "whole-circle", ("Энэ бол бүтэн тойргийн урт.", "That is the whole circumference.")),
                      (un(f"${2 * r - L}\\pi$"), "other-arc", ("Энэ бол будаагүй хэсгийн нум.", "That is the arc of the part that is not painted.")),
                      (un(f"${nm(Q(r * r * p, 100))}\\pi$"), "area-for-arc", ("Энэ бол секторын талбай см²-ээр. Нумын уртыг асуусан.", "That is the area of the sector in cm². The length of the arc is asked."))],
             (f"Сум дугуйн аль ч хэсэгт адил боломжтой зогсох тул сектор дугуйн {pc(p)} байна. Тойргийн урт $2\\pi \\cdot {r} = {2*r}\\pi$ см. Нум нь ${nm(Q(p, 100))} \\cdot {2*r}\\pi = {L}\\pi$ см.",
              f"The arrow is equally likely to stop anywhere, so the sector is {pc(p)} of the disc. The circumference is $2\\pi \\cdot {r} = {2*r}\\pi$ cm. The arc is ${nm(Q(p, 100))} \\cdot {2*r}\\pi = {L}\\pi$ cm."),
             ("Нум бүтэн тойргийн хэдэн хувь байх ёстой вэ?", "What percent of the whole circle must the arc be?"), [f"Eq(2*{r}*Rational({p},100), {L})"], fig=fig)


@C.kind("stripped-drill", 2, [(4, 3, 1), (3, 5, 1), (2, 6, 2)])
def _(r, a, b):
    late = r * a + (10 - r) * b
    return P(f"Өдөр бороотой байх магадлал ${nm(Q(r, 10))}$. Автобус бороотой өдөр ${nm(Q(a, 10))}$, бусад өдөр ${nm(Q(b, 10))}$ магадлалтайгаар хоцорно. Нэг өдрийг $00$-аас $99$ хүртэлх хос цифрээр загварчилна: эхний цифр цаг агаарыг, хоёр дахь нь автобусыг заана. $100$ хосын хэд нь «хоцорсон» гэсэн утгатай вэ?",
             f"A day is rainy with probability ${nm(Q(r, 10))}$. The bus is late with probability ${nm(Q(a, 10))}$ on a rainy day and ${nm(Q(b, 10))}$ on another day. One day is simulated with a pair of digits from $00$ to $99$: the first digit gives the weather and the second gives the bus. How many of the $100$ pairs mean “late”?",
             n(late), [w(r * a, "one-case", "Энэ бол зөвхөн бороотой бөгөөд хоцорсон хосууд.", "These are only the pairs for a rainy day with a late bus."), w((10 - r) * b, "one-case", "Энэ бол зөвхөн бороогүй бөгөөд хоцорсон хосууд.", "These are only the pairs for a dry day with a late bus."),
                       w(5 * (a + b), "weather-ignored", "Бороотой ба бороогүй өдөр адилхан олон биш.", "Rainy and dry days are not equally frequent."), w(100 - late, "complement", "Энэ бол хоцроогүй хосуудын тоо.", "That is the number of pairs for a bus that is on time.")],
             (f"Бороо: эхний цифрийн ${r}$, хоцрох: хоёр дахийн ${a}$, нийт ${r} \\cdot {a} = {r*a}$ хос. Бороогүй: ${10-r} \\cdot {b} = {(10-r)*b}$ хос. Нийлээд ${r*a} + {(10-r)*b} = {late}$.",
              f"Rain: ${r}$ first digits with ${a}$ second digits for late, ${r} \\cdot {a} = {r*a}$ pairs. No rain: ${10-r} \\cdot {b} = {(10-r)*b}$ pairs. Together ${r*a} + {(10-r)*b} = {late}$."),
             ("Бороотой, бороогүй хоёр тохиолдлыг тус тусад нь тоолоорой.", "Count the rainy case and the dry case separately."), [f"Eq(100*(Rational({r},10)*Rational({a},10) + Rational({10-r},10)*Rational({b},10)), {late})"])


@C.kind("stripped-drill", 1, [(26, 14, 18, 22), (18, 12, 9, 11), (21, 4, 14, 21)])
def _(a, b, c, d):
    t = lambda h, g: table(h, [(g[0], f"${a}$", f"${b}$"), (g[1], f"${c}$", f"${d}$")])
    return P(f"Туршилтын үр дүнг хүснэгтэд үзүүлэв. Бордоо нөлөөгүй гэж үзээд дахин санамсаргүйчилнэ: суулгац бүрд нэг карт бэлдэж, дээр нь «сайн» эсвэл «муу» гэж бичээд, холиод хоёр бүлэгт хуваана. «Сайн» гэсэн $x$ карт бичиж, бордоотой бүлэгт $y$ карт тараана. $(x,\\ y)$ хосыг бичээрэй.{t(('Бүлэг', 'Сайн ургасан', 'Муу ургасан'), ('бордоотой', 'бордоогүй'))}",
             f"The table shows the results of an experiment. To re-randomise, suppose that the fertiliser has no effect: make one card for each seedling, write “good” or “poor” on it, shuffle the cards and deal them into the two groups. $x$ cards say “good”, and $y$ cards are dealt to the group with fertiliser. Write the pair $(x,\\ y)$.{t(('Group', 'Grew well', 'Grew poorly'), ('with fertiliser', 'without'))}",
             pr(a + c, a + b), [w(pr(a, a + b), "one-group", "«Сайн» гэсэн картыг хоёр бүлгээс хамт тоолно.", "The “good” cards are counted from both groups."), w(pr(a + b, a + c), "pair-reversed", "Хосын хоёр тоо байраа сольжээ.", "The two numbers of the pair have changed places."),
                                w(pr(a + c, a + b + c + d), "all-cards", "Энэ бол нийт картын тоо. Нэг бүлэгт түүний зөвхөн нэг хэсэг ногдоно.", "That is the number of all the cards. One group gets only a part of them."),
                                w(pr(a + c, a), "one-group", "Бордоотой бүлэгт муу ургасан суулгац бас бий. Бүлгийн хэмжээ өөрчлөгдөхгүй.", "The group with fertiliser also has seedlings that grew poorly. The size of the group stays the same.")],
             (f"Бордоо нөлөөгүй бол сайн ургасан ${a} + {c} = {a+c}$ суулгац аль ч бүлэгт сайн ургах байсан. Бордоотой бүлгийн хэмжээ ${a} + {b} = {a+b}$ хэвээр. Хос нь ({n(a+c)}, {n(a+b)}).",
              f"If the fertiliser has no effect, the ${a} + {c} = {a+c}$ seedlings that grew well would have done so in either group. The group with fertiliser keeps its size, ${a} + {b} = {a+b}$. The pair is ({n(a+c)}, {n(a+b)})."),
             ("Холиход юу өөрчлөгдөж, юу хэвээр үлдэх вэ?", "What changes when the cards are shuffled, and what stays the same?"), [f"Eq({a}+{c}, {a+c})", f"Eq({a}+{b}+{c}+{d} - ({c}+{d}), {a+b})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хэвийн загвар ба функц", "The normal model and functions"),
         ("$z$ утга нь дунджаас хэдэн стандарт хазайлтын зайд байгааг хэлнэ: $z = \\frac{x - \\mu}{\\sigma}$. Энд $\\mu$ нь дундаж, $\\sigma$ нь стандарт хазайлт.", "The $z$-score tells how many standard deviations a value is from the mean: $z = \\frac{x - \\mu}{\\sigma}$. Here $\\mu$ is the mean and $\\sigma$ is the standard deviation."),
         ("Хэвийн загварыг шулуун, дараалал, тэнцэтгэл биш, талбай, логарифмтай холбох.", "Connect the normal model with lines, sequences, inequalities, areas and logarithms."),
         ("Утга бүрийг $\\mu + z\\sigma$ хэлбэрт бичээд үзээрэй.", "Try writing every value as $\\mu + z\\sigma$."))


@D.kind("figure", 1, [(60, 10, 30, 90), (24, 4, 12, 36), (170, 5, 155, 185)])
def _(m, s, lo, hi):
    assert lo == m - 3 * s and hi == m + 3 * s
    fig = tuple(plane(x=(lo, hi), y=(-3, 3), data=True, xStep=s, yStep=1, lines=[(1 / s, -m / s)], xLabel="x", yLabel="z") for k in (0, 1))
    return P("Зурагт $x$ утгаас түүний $z$ утга яаж хамаарахыг шулуунаар үзүүлэв. Дундаж $\\mu$ ба стандарт хазайлт $\\sigma$-г олж, $(\\mu,\\ \\sigma)$ хосыг бичээрэй.",
             "The line in the figure shows how the $z$-score depends on the value $x$. Find the mean $\\mu$ and the standard deviation $\\sigma$ and write the pair $(\\mu,\\ \\sigma)$.",
             pr(m, s), [w(pr(m + s, s), "read-at-one", "$z = 1$ байх цэгийг дундаж гэж уншжээ. Дундаж дээр $z = 0$.", "The point with $z = 1$ was read as the mean. At the mean $z = 0$."), w(pr(m, 2 * s), "two-sigma", "$z$ хоёроор өөрчлөгдөх зайг авчээ.", "This is the distance over which $z$ changes by two."),
                        w(pr(m, 3 * s), "edge", "Энэ бол дунджаас графикийн зах хүртэлх зай, $3\\sigma$.", "That is the distance from the mean to the edge of the graph, $3\\sigma$."), w(pr(s, m), "pair-reversed", "Хосын хоёр тоо байраа сольжээ.", "The two numbers of the pair have changed places.")],
             (f"$z = 0$ байх $x = {m}$ нь дундаж. $z$ нэгээр өсөхөд $x$ нь $\\sigma$-аар өснө: $x$ нь {W(m, 'abl')} ${m + s}$ болоход $z$ нь $0$-ээс $1$ болно. Иймд $\\sigma = {s}$.",
              f"$z = 0$ at $x = {m}$, so this is the mean. When $z$ grows by one, $x$ grows by $\\sigma$: from ${m}$ to ${m + s}$ the value of $z$ goes from $0$ to $1$. So $\\sigma = {s}$."),
             ("Дундаж дээр $z$ хэд байх вэ? $z = 1$ үед $x$ хэд вэ?", "What is $z$ at the mean? What is $x$ when $z = 1$?"), [f"Eq(Rational({lo}-{m},{s}), -3)", f"Eq(Rational({hi}-{m},{s}), 3)"], fig=fig)


@D.kind("multi-step", 2, [(70, 8, 6), (50, 6, 2), (150, 9, 5)])
def _(m, s, i):
    S7, v, z = 7 * m, m + (i - 4) * s, i - 4
    o = {2: ("хоёр дахь", "second"), 5: ("тав дахь", "fifth"), 6: ("зургаа дахь", "sixth")}[i]
    assert sum(m + j * s for j in range(-3, 4)) == S7
    zt = {2: "\\mu + 2\\sigma", -2: "\\mu - 2\\sigma", 1: "\\mu + \\sigma"}[z]
    return P(f"$\\mu - 3\\sigma$, $\\mu - 2\\sigma$, $\\mu - \\sigma$, $\\mu$, $\\mu + \\sigma$, $\\mu + 2\\sigma$, $\\mu + 3\\sigma$ гэсэн долоон тооны нийлбэр ${S7}$, {o[0]} нь ${v}$. $\\sigma$-г олоорой.",
             f"The seven numbers $\\mu - 3\\sigma$, $\\mu - 2\\sigma$, $\\mu - \\sigma$, $\\mu$, $\\mu + \\sigma$, $\\mu + 2\\sigma$, $\\mu + 3\\sigma$ have sum ${S7}$, and the {o[1]} of them is ${v}$. Find $\\sigma$.",
             n(s), [w(m, "mean-for-sigma", "Энэ бол дундаж $\\mu$.", "That is the mean $\\mu$."), w(abs(v - m) if abs(z) > 1 else 2 * s, "steps-miscounted", f"${v}$ нь дунджаас ${abs(z)}\\sigma$ зайд байна.", f"${v}$ is ${abs(z)}\\sigma$ away from the mean."),
                    w(Q(abs(v - m), i), "steps-from-start", f"Алхмыг эхнээс нь биш, дундаж буюу дөрөв дэх гишүүнээс тоолно.", "The steps are counted from the mean, the fourth term, not from the start."), w(6 * s, "whole-width", "Энэ бол эхний ба сүүлийн тооны ялгавар.", "That is the difference between the last and the first number.")],
             (f"Эдгээр нь ялгавар нь $\\sigma$ арифметик прогресс, дунд гишүүн нь $\\mu$. Нийлбэр $7\\mu = {S7}$ тул $\\mu = {m}$. ${zt} = {v}$ тул $\\sigma = {s}$.",
              f"They form an arithmetic sequence with difference $\\sigma$ and middle term $\\mu$. The sum is $7\\mu = {S7}$, so $\\mu = {m}$. From ${zt} = {v}$ we get $\\sigma = {s}$."),
             ("Долоон тоог нэмэхэд $\\sigma$-тай гишүүд яах вэ?", "What happens to the terms with $\\sigma$ when the seven numbers are added?"), [f"Eq(7*{m}, {S7})", f"Eq({m} + ({z})*{s}, {v})"])


@D.kind("compare", 2, [(60, 10, 50, 20), (50, 15, 60, 10), (62, 6, 58, 8)])
def _(a, s, b, t):
    x = Q(a * t - b * s, t - s)
    assert x.q == 1
    gt = t > s
    A_, o = (">", "<") if gt else ("<", ">")
    t_ = lambda h: table(h, [("$A$", f"${a}$", f"${s}$"), ("$B$", f"${b}$", f"${t}$")])
    for y in range(int(x) - 40, int(x) + 40):
        assert (Q(y - a, s) > Q(y - b, t)) == (y > x if gt else y < x)
    return P(f"Анужин $A$, $B$ хоёр шалгалтад яг ижил $x$ оноо авав. $z$ утгаар жишвэл ямар $x$ оноонд $A$ шалгалтын дүн нь илүү сайн байх вэ? Хариуг $x$-ийн тэнцэтгэл бишээр бичээрэй.{t_(('Шалгалт', 'Дундаж', 'Стандарт хазайлт'))}",
             f"Anujin got exactly the same mark $x$ on two tests, $A$ and $B$. Judged by $z$-scores, for what marks $x$ is her result on test $A$ the better one? Write the answer as an inequality for $x$.{t_(('Test', 'Mean', 'Standard deviation'))}",
             f"$x {A_} {x}$", [w(f"$x {o} {x}$", "inequality-reversed", "Нэг тоо орлуулж шалгаарай. Тэмдэг эсрэг байна.", "Test it with one number. The sign is the wrong way round."),
                                w(f"$x > {max(a, b)}$" if gt else f"$x < {min(a, b)}$", "means-only", "Зөвхөн дунджуудыг харьцуулжээ. Стандарт хазайлтууд өөр байна.", "Only the means were compared, but the standard deviations are different."),
                                w(f"$x {A_} {nm(Q(a + b, 2))}$", "midpoint", "Хоёр дунджийн дунд цэгт $z$ утгууд тэнцүү байх албагүй.", "At the midpoint of the two means the $z$-scores need not be equal.")],
             (f"$\\frac{{x - {a}}}{{{s}}} > \\frac{{x - {b}}}{{{t}}}$. Хоёр талыг ${s*t}$-{sfx(s*t)} үржүүлбэл ${t}(x - {a}) > {s}(x - {b})$. Хаалт нээвэл ${t}x - {t*a} > {s}x - {s*b}$, эндээс $x {A_} {x}$.",
              f"$\\frac{{x - {a}}}{{{s}}} > \\frac{{x - {b}}}{{{t}}}$. Multiply both sides by ${s*t}$: ${t}(x - {a}) > {s}(x - {b})$. Then ${t}x - {t*a} > {s}x - {s*b}$, so $x {A_} {x}$."),
             ("Хоёр $z$ утгыг $x$-ээр бичээд харьцуулаарай.", "Write both $z$-scores in terms of $x$ and compare them."), [f"Eq(Rational({x}-{a},{s}), Rational({x}-{b},{t}))", f"{'Gt' if gt else 'Lt'}(Rational(1,{s}), Rational(1,{t}))"])


@D.kind("figure", 2, [(50, 5, 10, 8), (60, 12, 4, 3), (40, 6, 9, 9)])
def _(m, s, t, h):
    ans = Q(h * s, t)
    assert ans.q == 1
    lo, hi = m - 4 * s, m + 4 * s
    top = max(h, int(ans)) + 1  # the second curve must fit on the grid
    f = lambda x: h * exp(-((x - m) / s) ** 2 / 2)
    fig = tuple(plane(x=(lo, hi), y=(0, top), data=True, xStep=s, yStep=1, paths=curve(f, (lo, hi), (0, top), 120), xLabel="x", yLabel=("Нүд", "Squares")[k]) for k in (0, 1))
    return P(f"Зурагт дундаж нь ${m}$, стандарт хазайлт нь ${s}$ хэвийн тархалтын муруйг дүрслэв. Ийм дундажтай, харин стандарт хазайлт нь ${t}$ муруйг энэ тор дээр ижил масштабаар зурна. Хэвийн муруй бүрийн доорх талбай адил, бүх утгын $100\\%$-ийг илэрхийлнэ. Хоёр дахь муруйн хамгийн өндөр цэг хэдэн нүдний өндөрт байх вэ?",
             f"The figure shows the curve of a normal distribution with mean ${m}$ and standard deviation ${s}$. A second curve with the same mean and standard deviation ${t}$ is drawn on the same grid to the same scale. The area under every normal curve is the same: it stands for $100\\%$ of the values. How many squares high is the highest point of the second curve?",
             n(ans), [w(h, "height-unchanged", "Өндөр нь хэвээр байвал доорх талбай өөрчлөгдөнө.", "If the height stayed the same, the area under the curve would change."), w(Q(h * t, s), "wrong-direction", "Муруй өргөсөхөд намсаж, нарийсахад өндөрснө.", "A curve gets lower when it gets wider, and higher when it gets narrower."),
                      w(h + s - t if h + s - t > 0 else h + t - s, "difference-for-ratio", "Хазайлтуудын ялгавар биш, харьцаа хэрэгтэй.", "The ratio of the standard deviations is needed, not their difference."), w(Q(h * s * s, t * t), "ratio-squared", "Харьцааг илүүдэл квадрат зэрэгт дэвшүүлжээ.", "The ratio has been squared without need.")],
             (f"Нэгдүгээр муруйн өндөр ${h}$ нүд. Хоёр дахь нь хэвтээ чиглэлд ${F(t, s)} = {nm(Q(t, s))}$ дахин сунасан хувилбар. Талбай хэвээр үлдэхийн тулд өндөр мөн тэр тоонд хуваагдана: ${h} : {nm(Q(t, s)) if Q(t, s).q == 1 or 'frac' not in nm(Q(t, s)) else F(t, s)} = {ans}$ нүд.",
              f"The first curve is ${h}$ squares high. The second is the same shape stretched ${F(t, s)} = {nm(Q(t, s))}$ times in the horizontal direction. To keep the area, the height is divided by the same number: ${h} : {nm(Q(t, s)) if Q(t, s).q == 1 or 'frac' not in nm(Q(t, s)) else F(t, s)} = {ans}$ squares."),
             ("Муруй хэвтээ чиглэлд хэд дахин сунах вэ? Талбай хэвээр байх ёстой.", "How many times is the curve stretched sideways? The area must stay the same."), [f"Eq({h}*{s}, {ans}*{t})"], fig=fig)


def sfx(v):
    return W(v, "ins").split("$-")[1]


@D.kind("reverse", 3, [(45, 75, -1, 2), (40, 80, -1, 3), (20, 70, -2, 3)])
def _(lo, hi, a, b):
    s = Q(hi - lo, b - a)
    p = share(a, b)
    ms = sorted([lo - a * s, hi + a * s])
    same = [(i, j) for i in range(1, 4) for j in range(1, 4) if share(-i, j) == p]
    assert sorted(same) == sorted([(-a, b), (b, -a)]) and s.q == 1
    return P(f"Хэвийн тархалтын утгуудын {pc(p)} нь ${lo}$ ба ${hi}$-ийн хооронд оршино. Дундаж энэ завсрын дотор байгаа бөгөөд хоёр зах нь дунджаас $1$, $2$ эсвэл $3$ стандарт хазайлтын зайд байна. {E68[0]} Дундаж ямар хоёр утгатай байж болох вэ? Бага тооноос нь эхлэн бичээрэй.".replace(f"${hi}$-ийн", W(hi, "gen")),
             f"{pc(p)} of the values of a normal distribution are between ${lo}$ and ${hi}$. The mean is inside this interval, and each end is $1$, $2$ or $3$ standard deviations from the mean. {E68[1]} What two values can the mean have? Write the smaller one first.",
             ls(ms), [w(ls([Q(lo + hi, 2) - s, Q(lo + hi, 2) + s]) if (lo + hi) % 2 == 0 else "$0$", "from-midpoint", "Завсрын дундаас биш, хоёр захаас нь алхмыг тоолно.", "Count the steps from the ends, not from the middle of the interval."),
                      w(ls([lo + s / 2, hi - s / 2]) if s % 2 == 0 else ls([nm(lo + s / 2), nm(hi - s / 2)]), "half-steps", "Зах нь дунджаас бүхэл тооны $\\sigma$ зайд байх ёстой.", "The ends must be a whole number of $\\sigma$ away from the mean."),
                      w(ls([lo, hi]), "ends", "Эдгээр нь завсрын хоёр зах.", "These are the two ends of the interval."), *([w(ls([nm(lo + Q(hi - lo, b - a + 1)), nm(hi - Q(hi - lo, b - a + 1))]), "steps-miscounted", f"Хоёр захын хооронд нийт ${b - a}\\sigma$ байна.", f"There are ${b - a}\\sigma$ between the two ends.")] if a == -1 else []),
                      w(ls([Q(lo + hi, 2), Q(lo + hi, 2) + s]), "midpoint", "Дундаж завсрын яг голд байвал хоёр тал тэнцүү хувьтай байх байсан.", "With the mean exactly in the middle the two sides would hold equal percents.")],
             (f"Нэг тал ${nm(BAND[-a])}\\%$, нөгөө тал ${nm(BAND[b])}\\%$ байвал нийлбэр {pc(p)}. Иймд нэг зах {n(-a)}$\\sigma$, нөгөө нь {n(b)}$\\sigma$ зайд. ${b - a}\\sigma = {hi} - {lo} = {hi-lo}$, $\\sigma = {s}$. Аль зах ойр байхаас хамаарч дундаж ${ms[0]}$ эсвэл ${ms[1]}$.".replace("$$", ""),
              f"One side with ${nm(BAND[-a])}\\%$ and the other with ${nm(BAND[b])}\\%$ make {pc(p)}. So one end is {n(-a)}$\\sigma$ away and the other {n(b)}$\\sigma$. ${b - a}\\sigma = {hi} - {lo} = {hi-lo}$, so $\\sigma = {s}$. Depending on which end is nearer, the mean is ${ms[0]}$ or ${ms[1]}$.".replace("$$", "")),
             ("Дунджаас нэг тал руу $1\\sigma$, $2\\sigma$, $3\\sigma$ хүртэл хэдэн хувь байдгийг бичээрэй.", "Write the percent on one side of the mean up to $1\\sigma$, $2\\sigma$ and $3\\sigma$."),
             [f"Eq({ms[0]} - {lo} + {hi} - {ms[0]}, {b - a}*{s})", f"Eq({S_(BAND[-a])} + {S_(BAND[b])}, {S_(p)})", f"Eq({ms[0]} + {ms[1]}, {lo} + {hi})"])


SHAPE = [
    dict(mn="Нэг төрлийн дугуй хавтгай боовны радиус хэвийн тархалттай, дундаж нь $10$ см, стандарт хазайлт нь $1$ см. Боовны ойролцоогоор хэдэн хувийнх нь талбай $121\\pi$ см²-ээс их вэ?",
         en="The radii of flat round loaves of one kind are normal with mean $10$ cm and standard deviation $1$ cm. About what percent of the loaves have an area greater than $121\\pi$ cm²?", mu=10, s=1, a=1, b=None,
         ym="$\\pi r^2 > 121\\pi$ нь $r > 11$ гэсэн үг, өөрөөр хэлбэл $r > \\mu + \\sigma$. $1\\sigma$ зурвасын гадна $32\\%$, нэг талд нь $16\\%$.", ye="$\\pi r^2 > 121\\pi$ means $r > 11$, that is $r > \\mu + \\sigma$. Outside $1\\sigma$ there are $32\\%$, on one side $16\\%$.", chk=["Eq(11**2, 121)"]),
    dict(mn="Мөсөн шооны ирмэгийн урт хэвийн тархалттай, дундаж нь $3$ см, стандарт хазайлт нь $0.5$ см. Шооны ойролцоогоор хэдэн хувийнх нь эзэлхүүн $8$ см³-ээс бага вэ?",
         en="The edges of ice cubes are normal with mean $3$ cm and standard deviation $0.5$ cm. About what percent of the cubes have a volume less than $8$ cm³?", mu=3, s=Q(1, 2), a=None, b=-2,
         ym="$a^3 < 8$ нь $a < 2$ гэсэн үг, өөрөөр хэлбэл $a < \\mu - 2\\sigma$. $2\\sigma$ зурвасын гадна $5\\%$, нэг талд нь $2.5\\%$.", ye="$a^3 < 8$ means $a < 2$, that is $a < \\mu - 2\\sigma$. Outside $2\\sigma$ there are $5\\%$, on one side $2.5\\%$.", chk=["Eq(2**3, 8)"]),
    dict(mn="Квадрат хавтангийн талын урт хэвийн тархалттай, дундаж нь $20$ см, стандарт хазайлт нь $2$ см. Хавтангийн ойролцоогоор хэдэн хувийнх нь талбай $256$ см²-ээс $484$ см² хүртэл вэ?",
         en="The sides of square tiles are normal with mean $20$ cm and standard deviation $2$ cm. About what percent of the tiles have an area from $256$ cm² to $484$ cm²?", mu=20, s=2, a=-2, b=1,
         ym="$256 \\le a^2 \\le 484$ нь $16 \\le a \\le 22$ гэсэн үг, өөрөөр хэлбэл $\\mu - 2\\sigma$-аас $\\mu + \\sigma$ хүртэл. $47.5 + 34 = 81.5$ хувь.", ye="$256 \\le a^2 \\le 484$ means $16 \\le a \\le 22$, that is from $\\mu - 2\\sigma$ to $\\mu + \\sigma$. This is $47.5 + 34 = 81.5$ percent.", chk=["Eq(16**2, 256)", "Eq(22**2, 484)"]),
]


@D.kind("multi-step", 3, [(0,), (1,), (2,)])
def _(i):
    d = SHAPE[i]
    p = share(d["a"], d["b"])
    two = ("Хоёр захын аль алиныг нь тооцох ёстой.", "Both ends must be used.")
    bad = [[(32, "tail-not-halved", ("Зурвасын гаднах хувийг хоёр сүүлд хуваагаагүй байна.", "The percent outside the band was not split between the two tails.")), (Q(5, 2), "wrong-band", ("Радиус $11$ нь дунджаас $1\\sigma$ зайд, $2\\sigma$ биш.", "The radius $11$ is $1\\sigma$ from the mean, not $2\\sigma$.")), (84, "wrong-side", ("Энэ бол талбай нь $121\\pi$-ээс бага боовны хувь.", "That is the percent of loaves with an area less than $121\\pi$."))],
           [(5, "tail-not-halved", ("Зурвасын гаднах хувийг хоёр сүүлд хуваагаагүй байна.", "The percent outside the band was not split between the two tails.")), (16, "wrong-band", ("Ирмэг $2$ см нь дунджаас $2\\sigma$ зайд, $1\\sigma$ биш.", "The edge $2$ cm is $2\\sigma$ from the mean, not $1\\sigma$.")), (Q(195, 2), "wrong-side", ("Энэ бол эзэлхүүн нь $8$ см³-ээс их шооны хувь.", "That is the percent of cubes with a volume greater than $8$ cm³."))],
           [(95, "wrong-band", ("Баруун зах нь $\\mu + 2\\sigma$ биш, $\\mu + \\sigma$.", "The right end is $\\mu + \\sigma$, not $\\mu + 2\\sigma$.")), (68, "wrong-band", ("Зүүн зах нь $\\mu - \\sigma$ биш, $\\mu - 2\\sigma$.", "The left end is $\\mu - 2\\sigma$, not $\\mu - \\sigma$.")), (Q(95, 2), "one-side", two)]][i]
    return P(f"{d['mn']} {E68[0]}", f"{d['en']} {E68[1]}", pc(p), [w(pc(v), t, *f) for v, t, f in bad], (d["ym"], d["ye"]),
             ("Талбай эсвэл эзэлхүүний нөхцөлийг уртын нөхцөл болгоорой.", "Turn the condition on the area or the volume into a condition on the length."), d["chk"] + [f"Eq({S_(p)}, {S_(100 - share(None, d['a']) - share(d['b'], None) if d['a'] is not None and d['b'] is not None else (100 - (68 if i == 0 else 95)) / Q(2))})"])


@D.kind("multi-step", 3, [(4, Q(1), 1), (5, Q(1, 2), 2), (3, Q(1), 2)])
def _(m, s, z):
    lo, hi = m - z * s, m + z * s
    p = {1: 68, 2: 95}[z]
    assert lo.q == 1 and hi.q == 1
    A_, B_ = 10 ** int(lo), 10 ** int(hi)
    assert log10(A_) == float(lo) and log10(B_) == float(hi)
    big_ = 10 ** m
    d = int(10 ** m - 10 ** int(lo))
    return P(f"Усны сорьц дахь бактерийн тоог $N$ гэе. $N$ хэвийн тархалттай биш, харин $\\log_{{10}} N$ хэвийн тархалттай, дундаж нь ${m}$, стандарт хазайлт нь ${nm(s)}$. {E68[0]} $\\log_{{10}} N$-ийн дундажтай тэгш хэмтэй голын ${p}\\%$-д $N$ ямар хоёр тооны хооронд байх вэ? (бага, их) гэсэн хосоор бичээрэй.",
             f"$N$ is the number of bacteria in a sample of water. $N$ is not normal, but $\\log_{{10}} N$ is normal with mean ${m}$ and standard deviation ${nm(s)}$. {E68[1]} Take the middle ${p}\\%$, symmetric about the mean of $\\log_{{10}} N$. Between what two numbers is $N$ there? Write the pair (least, greatest).",
             pr(A_, B_), [w(pr(lo, hi), "log-not-undone", "Эдгээр нь $\\log_{10} N$-ийн хоёр зах. $N$-ийг асуусан.", "These are the ends for $\\log_{10} N$. The question is about $N$."), w(pr(A_, 2 * big_ - A_), "symmetric-in-n", "Тэгш хэм $\\log_{10} N$-д байгаа болохоос $N$-д байхгүй.", "The symmetry is in $\\log_{10} N$, not in $N$."),
                          w(pr(10 * lo, 10 * hi), "times-ten", "$\\log_{10} N = a$ бол $N = 10a$ биш, $N = 10^a$.", "If $\\log_{10} N = a$, then $N = 10^a$, not $N = 10a$."), w(pr(A_, big_), "half-band", "Зурвасын зөвхөн зүүн хагасыг авчээ.", "Only the left half of the band was taken.")],
             (f"Голын ${p}\\%$ нь ${m} - {z} \\cdot {nm(s)} = {lo}$ ба ${m} + {z} \\cdot {nm(s)} = {hi}$ хооронд. $N = 10^{{{lo}}} = {big(A_)}$ ба $N = 10^{{{hi}}} = {big(B_)}$. $\\log_{{10}} N$ тэгш хэмтэй ч $N$ баруун тийш хол сунана.",
              f"The middle ${p}\\%$ is between ${m} - {z} \\cdot {nm(s)} = {lo}$ and ${m} + {z} \\cdot {nm(s)} = {hi}$. This gives $N = 10^{{{lo}}} = {big(A_)}$ and $N = 10^{{{hi}}} = {big(B_)}$. $\\log_{{10}} N$ is symmetric, but $N$ stretches far to the right."),
             ("Эхлээд $\\log_{10} N$-ийн хоёр захыг олоорой.", "Find the two ends for $\\log_{10} N$ first."), [f"Eq(log({A_},10), {S_(lo)})", f"Eq(log({B_},10), {S_(hi)})"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Загварыг өгөгдөлтэй тулгах", "The normal model against data"),
          ("Эмпирик дүрэм: хэвийн тархалтын $68\\%$ нь дунджаас $1\\sigma$, $95\\%$ нь $2\\sigma$, $99.7\\%$ нь $3\\sigma$ зайд багтана. $\\mu$ нь дундаж, $\\sigma$ нь стандарт хазайлт.", "The empirical rule: $68\\%$ of a normal distribution is within $1\\sigma$ of the mean, $95\\%$ within $2\\sigma$ and $99.7\\%$ within $3\\sigma$. $\\mu$ is the mean and $\\sigma$ is the standard deviation."),
          ("Хэвийн загвараас тоо таамаглаж, бодит тоотой харьцуулах.", "Predict counts from the normal model and compare them with real ones."),
          ("Хувийг нийт тоогоор үржүүлж, загварын таамагласан тоог гаргана.", "Multiply the percent by the total to get the count that the model predicts."))
R68 = ("Хэвийн тархалтад утгуудын $68\\%$ нь дунджаас $1\\sigma$ зайд багтана.", "In a normal distribution $68\\%$ of the values are within $1\\sigma$ of the mean.")
R6895 = ("Хэвийн тархалтад утгуудын $68\\%$ нь дунджаас $1\\sigma$, $95\\%$ нь $2\\sigma$ зайд багтана.", "In a normal distribution $68\\%$ of the values are within $1\\sigma$ of the mean and $95\\%$ within $2\\sigma$.")


@E_.kind("compare", 1, [([(5, 34, 11), (8, 34, 8), (20, 60, 20), (16, 34, 16)], 2), ([(32, 136, 32), (16, 68, 32), (50, 100, 50), (4, 68, 28)], 1), ([(10, 30, 10), (30, 136, 34), (24, 68, 24), (24, 102, 24)], 4)])
def _(rows, a):
    ok = [i + 1 for i, r in enumerate(rows) if Q(r[0], sum(r)) == Q(16, 100) == Q(r[2], sum(r))]
    assert ok == [a]
    r = rows[a - 1]
    T = sum(r)
    t = lambda h: table(h, [(f"${i + 1}$", *[f"${v}$" for v in x]) for i, x in enumerate(rows)])
    why = lambda i: (("Нийт тоонд харьцуулсан хувийг тооцоогүй байна.", "The percent of the total has not been worked out.") if rows[i - 1][0] == rows[i - 1][2] else ("Хоёр захын тоо тэнцүү биш. Хэвийн муруй тэгш хэмтэй.", "The two outer counts are not equal, but the normal curve is symmetric."))
    return P(f"Дөрвөн өгөгдөл тус бүрийн дундаж $\\mu$, стандарт хазайлт $\\sigma$-г олж, утгуудыг гурван хэсэгт тоолов. {R68[0]} Гурван хэсгийн тоо нь хэвийн загвартай яг таарах нэг өгөгдлийн дугаарыг бичээрэй.{t(('Дугаар', '$x < \\mu - \\sigma$', 'дунд хэсэг', '$x > \\mu + \\sigma$'))}",
             f"For each of four data sets the mean $\\mu$ and the standard deviation $\\sigma$ were found, and the values were counted in three parts. {R68[1]} Write the number of the one data set whose three counts agree exactly with the normal model.{t(('Number', '$x < \\mu - \\sigma$', 'middle part', '$x > \\mu + \\sigma$'))}",
             n(a), [w(i, "wrong-share", *why(i)) for i in range(1, 5) if i != a],
             (f"Загвараар дунд хэсэгт $68\\%$, зах бүрд $\\frac{{100 - 68}}{{2}} = 16$ хувь байна. ${a}$ дугаартай өгөгдөл ${T}$ утгатай: $0.68 \\cdot {T} = {r[1]}$, $0.16 \\cdot {T} = {r[0]}$. Энэ нь яг таарна.",
              f"By the model the middle part holds $68\\%$ and each outer part $\\frac{{100 - 68}}{{2}} = 16$ percent. Data set ${a}$ has ${T}$ values: $0.68 \\cdot {T} = {r[1]}$ and $0.16 \\cdot {T} = {r[0]}$. This agrees exactly."),
             ("Мөр бүрийн нийт тоог олоод, гурван хэсгийг хувиар бичээрэй.", "Find the total of each row and write the three parts as percents."), [f"Eq(Rational({r[0]},{T}), Rational(16,100))", f"Eq(Rational({r[1]},{T}), Rational(68,100))"])


SIG = [
    [("голын $95\\%$ нь $492$-оос $508$ хүртэл", "the middle $95\\%$ is from $492$ to $508$", 4, "$(508 - 492) : 4 = 4$"), ("$16\\%$ нь $505$-аас их", "$16\\%$ are greater than $505$", 5, "$505 - 500 = 5$"), ("$2.5\\%$ нь $494$-өөс бага", "$2.5\\%$ are less than $494$", 3, "$(500 - 494) : 2 = 3$")],
    [("$2.5\\%$ нь $512$-оос их", "$2.5\\%$ are greater than $512$", 6, "$(512 - 500) : 2 = 6$"), ("голын $68\\%$ нь $497$-оос $503$ хүртэл", "the middle $68\\%$ is from $497$ to $503$", 3, "$(503 - 497) : 2 = 3$"), ("$47.5\\%$ нь $500$-аас $510$ хүртэл", "$47.5\\%$ are from $500$ to $510$", 5, "$(510 - 500) : 2 = 5$")],
    [("$34\\%$ нь $493$-аас $500$ хүртэл", "$34\\%$ are from $493$ to $500$", 7, "$500 - 493 = 7$"), ("$2.5\\%$ нь $490$-ээс бага", "$2.5\\%$ are less than $490$", 5, "$(500 - 490) : 2 = 5$"), ("голын $95\\%$ нь $488$-аас $512$ хүртэл", "the middle $95\\%$ is from $488$ to $512$", 6, "$(512 - 488) : 4 = 6$")],
]


@E_.kind("compare", 2, [(0,), (1,), (2,)])
def _(i):
    rows = SIG[i]
    o = sorted(range(3), key=lambda j: rows[j][2])
    ch = lambda q: "$" + " < ".join("ABC"[j] for j in q) + "$"
    t = lambda k, h: table(h, [(f"${c}$", r[k]) for c, r in zip("ABC", rows)])
    others = [q for q in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)) if list(q) != o]
    fb = lambda q: next((f"${'ABC'[a]}$, ${'ABC'[b]}$ хоёрын дараалал солигдсон. Тэдний стандарт хазайлтыг дахин олоорой.", f"${'ABC'[a]}$ and ${'ABC'[b]}$ are in the wrong order. Find their standard deviations again.") for a, b in zip(q, q[1:]) if rows[a][2] > rows[b][2])
    work = ", ".join(f"${c}$: {r[3]}" for c, r in zip("ABC", rows))
    return P(f"Гурван машин саванд дунджаар $500$ мл шингэн хийдэг, шингэний хэмжээ нь хэвийн тархалттай. {R6895[0]} Машинуудын үсгийг стандарт хазайлт нь өсөх дарааллаар $<$ тэмдгээр холбож бичээрэй.{t(0, ('Машин', 'Шингэний хэмжээ (мл)'))}",
             f"Three machines fill bottles with $500$ ml on average, and the amounts are normal. {R6895[1]} Write the letters of the machines in increasing order of the standard deviation, joined by $<$.{t(1, ('Machine', 'Amounts (ml)'))}",
             ch(o), [w(ch(q), "sigma-misread", *fb(q)) for q in [others[-1], others[0], others[2], others[3]]],
             (f"Дундаж нь $500$. {work}. Иймд {ch(o)}.", f"The mean is $500$. {work}. So {ch(o)}."),
             ("Мөр бүрээс $\\sigma$-г олоорой. Голын $95\\%$ нь $4\\sigma$ өргөн.", "Find $\\sigma$ from each row. The middle $95\\%$ is $4\\sigma$ wide."), [f"Lt({rows[o[0]][2]}, {rows[o[1]][2]})", f"Lt({rows[o[1]][2]}, {rows[o[2]][2]})"])


@E_.kind("figure", 2, [(50, 10, [10, 20, 60, 80, 20, 10]), (60, 5, [10, 30, 70, 60, 20, 10]), (100, 20, [10, 40, 60, 60, 20, 10])])
def _(m, s, c):
    T = sum(c)
    ps = [Q(5, 2), Q(27, 2), Q(34), Q(34), Q(27, 2), Q(5, 2)]
    mod = [p * T / 100 for p in ps]
    d = [abs(a - b) for a, b in zip(c, mod)]
    ans = max(d)
    j = d.index(ans)
    assert T == 200 and d.count(ans) == 1 and all(x.q == 1 for x in mod)
    a, b = m + (j - 3) * s, m + (j - 2) * s
    sec = sorted(set(d))[-2]
    return P(f"Зурагт ${T}$ хэмжилтийн гистограммыг үзүүлэв. Захын хоёр багана цаашхи бүх утгыг багтаасан. Дундаж ${m}$, стандарт хазайлт ${s}$ хэвийн загвар эдгээр зургаан хэсэгт зүүнээс баруун тийш $2.5\\%$, $13.5\\%$, $34\\%$, $34\\%$, $13.5\\%$, $2.5\\%$ таамаглана. Загвараас хамгийн их зөрсөн баганад бодит тоо загварынхаас хэдээр зөрөх вэ?",
             f"The figure is a histogram of ${T}$ measurements. The two outer bars contain all the values beyond them too. The normal model with mean ${m}$ and standard deviation ${s}$ predicts, from left to right, $2.5\\%$, $13.5\\%$, $34\\%$, $34\\%$, $13.5\\%$, $2.5\\%$ for these six parts. Take the bar that differs most from the model. By how many does its count differ from the count of the model?",
             n(ans), [w(sec, "second-largest", "Энэ бол хоёр дахь их зөрүү.", "That is the second greatest difference."), w(abs(Q(c[j]) - ps[j]), "percent-for-count", "Хувийг тоо болгоогүйгээр хассан байна.", "The percent was subtracted without turning it into a count."),
                      w(abs(Q(c[j] * 100, T) - ps[j]), "percent-difference", "Энэ бол хувиар илэрхийлсэн зөрүү. Тоогоор асуусан.", "That is the difference in percentage points. A count is asked."), w(sum(d), "all-added", "Энэ бол бүх баганын зөрүүний нийлбэр.", "That is the sum of the differences of all the bars.")],
             (f"${T}$ хэмжилтэд загварын тоо: ${',\\ '.join(nm(x) for x in mod)}$. Бодит тоо: ${',\\ '.join(map(str, c))}$. Зөрүүнүүд: ${',\\ '.join(nm(x) for x in d)}$. Хамгийн их нь ${a}$ ба ${b}$ хоорондох баганад ${ans}$.",
              f"For ${T}$ measurements the model gives ${',\\ '.join(nm(x) for x in mod)}$. The real counts are ${',\\ '.join(map(str, c))}$. The differences are ${',\\ '.join(nm(x) for x in d)}$. The greatest is ${ans}$, for the bar from ${a}$ to ${b}$."),
             (f"Хувь бүрийг ${T}$-{sfx(T)} үржүүлж, загварын зургаан тоог гаргаарай.", f"Multiply each percent by ${T}$ to get the six counts of the model."), [f"Eq(Abs({c[j]} - {S_(ps[j])}*{T}/100), {ans})"],
             fig=hist(m - 3 * s, s, c, ("Утга", "Value"), ("Тоо", "Count"), yStep=10))


@E_.kind("multi-step", 2, [(1, 2, 1000), (2, 2, 2000), (1, 1, 5000)])
def _(a, b, N):
    pa, pb = {1: 68, 2: 95}[a], {1: 68, 2: 95}[b]
    ans = Q(pa * pb * N, 10000)
    assert ans.q == 1
    W0, H0, sw, sh = 60, 90, Q(1, 2), Q(2, 5)
    r = lambda m, s, z: f"${nm(m - z * s)}$-{sfx_abl(m - z * s)} ${nm(m + z * s)}$ хүртэл"
    e = lambda m, s, z: f"${nm(m - z * s)}$ to ${nm(m + z * s)}$"
    th = lambda q, h, nms: table(h, [(nms[0], f"${W0}$", f"${nm(sw)}$", q(W0, sw, a)), (nms[1], f"${H0}$", f"${nm(sh)}$", q(H0, sh, b))])
    return P(f"Хавтангийн өргөн ба урт (см) тус бүр хэвийн тархалттай, хоорондоо хамааралгүй. Хоёр хэмжээ нь хоёулаа зөвшөөрөх завсарт багтсан хавтанг л авна. {R6895[0]} ${big(N)}$ хавтангийн ойролцоогоор хэдийг нь авах вэ?{th(r, ('Хэмжээ', '$\\mu$', '$\\sigma$', 'Зөвшөөрөх'), ('өргөн', 'урт'))}",
             f"The width and the length (cm) of a board are both normal and do not depend on each other. A board is accepted only if both measures are in the allowed interval. {R6895[1]} About how many of ${big(N)}$ boards are accepted?{th(e, ('Measure', '$\\mu$', '$\\sigma$', 'Allowed'), ('width', 'length'))}",
             n(ans), [w(Q(min(pa, pb) * N, 100), "one-condition", "Зөвхөн нэг нөхцөлийг тооцжээ.", "Only one of the two conditions was used."), w(Q((pa + pb) * N, 200), "averaged", "Хоёр хувийн дунджийг авчээ. Хамааралгүй хоёр нөхцөлийн магадлалыг үржүүлнэ.", "The mean of the two percents was taken. The probabilities of two independent conditions are multiplied."),
                      w(N - ans, "complement", "Энэ бол авахгүй хавтангийн тоо.", "That is the number of boards that are not accepted."), w(Q((pa + pb - 100) * N, 100), "tails-added", "Хоёр гологдлын хувийг шууд нэмжээ. Хоёр нөхцөлийг зэрэг зөрчсөн хавтанг хоёр удаа тоолсон.", "The two percents of rejects were just added. Boards that break both conditions were counted twice.")],
             (f"Өргөн нь $\\mu \\pm {'' if a == 1 else a}\\sigma$ дотор: ${pa}\\%$. Урт нь $\\mu \\pm {'' if b == 1 else b}\\sigma$ дотор: ${pb}\\%$. Хамааралгүй тул $0.{pa} \\cdot 0.{pb} = {nm(Q(pa * pb, 10000))}$. ${nm(Q(pa * pb, 10000))} \\cdot {big(N)} = {ans}$.",
              f"The width is within $\\mu \\pm {'' if a == 1 else a}\\sigma$: ${pa}\\%$. The length is within $\\mu \\pm {'' if b == 1 else b}\\sigma$: ${pb}\\%$. They are independent, so $0.{pa} \\cdot 0.{pb} = {nm(Q(pa * pb, 10000))}$. ${nm(Q(pa * pb, 10000))} \\cdot {big(N)} = {ans}$."),
             ("Завсар бүр дунджаас хэдэн $\\sigma$ зайд байна вэ?", "How many $\\sigma$ from the mean are the ends of each interval?"), [f"Eq(Rational({pa},100)*Rational({pb},100)*{N}, {ans})"])


def sfx_abl(v):
    """The ablative ending of a number or of a one-digit decimal, which is read by its last digit."""
    v = Q(v)
    d = int(v) if v.q == 1 else int(dec(v)[-1])
    return W(d, "abl").split("$-")[1]


def cdf(x, m, s):
    from math import erf
    return 50 * (1 + erf((x - m) / s / sqrt(2)))


@E_.kind("figure", 2, [(50, 10, 1), (24, 3, 1), (170, 5, 2)])
def _(m, s, z):
    lo, hi = m - 4 * s, m + 4 * s
    q = {1: (16, 84), 2: (Q(5, 2), Q(195, 2))}[z]
    assert abs(cdf(m - z * s, m, s) - float(q[0])) < .3
    fig = tuple(plane(x=(lo, hi), y=(0, 100), data=True, xStep=s, yStep=10, paths=curve(lambda x: cdf(x, m, s), (lo, hi), (0, 100), 100), lines=[(0, float(q[0]), None, True), (0, float(q[1]), None, True)], xLabel="x", yLabel="%") for k in (0, 1))
    return P(f"Зурагт хэвийн тархалтын утгуудын хэдэн хувь нь $x$-ээс ихгүй болохыг муруйгаар үзүүлэв. Тасархай шулуунууд {pc(q[0])} ба {pc(q[1])} дээр байна. {R6895[0]} Дундаж ба стандарт хазайлтыг олж, $(\\mu,\\ \\sigma)$ хосыг бичээрэй.",
             f"The curve in the figure shows what percent of the values of a normal distribution are not greater than $x$. The dashed lines are at {pc(q[0])} and {pc(q[1])}. {R6895[1]} Find the mean and the standard deviation and write the pair $(\\mu,\\ \\sigma)$.",
             pr(m, s), [w(pr(m, 2 * z * s), "whole-band", "Хоёр тасархай шулууны огтлолцлын хоорондох бүтэн зайг авчээ.", "This is the whole distance between the two crossings with the dashed lines."), w(pr(m, 2 * s if z == 1 else 3 * s), "steps-miscounted", *((f"{pc(q[1])} дээрх $x$ нь дунджаас $1\\sigma$ зайд байна.", f"The $x$ at {pc(q[1])} is $1\\sigma$ from the mean.") if z == 1 else (f"{pc(q[1])} дээрх $x$ нь дунджаас $2\\sigma$ зайд байна.", f"The $x$ at {pc(q[1])} is $2\\sigma$ from the mean."))),
                        w(pr(m + z * s, s), "upper-for-mean", "Дундаж $50\\%$ дээр байна, дээд тасархай шулуун дээр биш.", "The mean is at $50\\%$, not on the upper dashed line."), w(pr(m - z * s, s), "lower-for-mean", "Дундаж $50\\%$ дээр байна, доод тасархай шулуун дээр биш.", "The mean is at $50\\%$, not on the lower dashed line.")],
             (f"Хэвийн тархалт тэгш хэмтэй тул утгуудын $50\\%$ нь дунджаас ихгүй: $\\mu = {m}$. {pc(q[0])} ба {pc(q[1])} нь $\\mu {'-' } {'' if z == 1 else z}\\sigma = {m - z*s}$ ба $\\mu + {'' if z == 1 else z}\\sigma = {m + z*s}$ дээр. Иймд $\\sigma = {s}$.",
              f"The distribution is symmetric, so $50\\%$ of the values are not greater than the mean: $\\mu = {m}$. {pc(q[0])} and {pc(q[1])} belong to $\\mu - {'' if z == 1 else z}\\sigma = {m - z*s}$ and $\\mu + {'' if z == 1 else z}\\sigma = {m + z*s}$. So $\\sigma = {s}$."),
             ("Дунджаас ихгүй утга хэдэн хувь вэ? Тасархай шулууны хувь ямар $z$ утганд харгалзах вэ?", "What percent of the values are not greater than the mean? Which $z$-scores belong to the dashed lines?"), [f"Eq({m-z*s} + {m+z*s}, 2*{m})", f"Eq({m+z*s} - {m-z*s}, {2*z}*{s})"], fig=fig)


FAN = [((1, 4), (Q(1, 2), 2), 4, 11), ((2, 2), (Q(1, 2), 2), 4, 7), ((1, 5), (Q(1, 2), 1), 6, 10)]


@E_.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    (m, b), (dm, db), t, y = FAN[i]
    mu, two = m * t + b, dm * t + db
    s = two / 2
    z = (y - mu) / s
    assert two.q == 1
    X = (0, 8 if i != 1 else 6)
    top = 18 if i != 1 else 20
    seg_ = lambda k, c: [(0, float(c)), (X[1], float(c + k * X[1]))]
    assert float(b + db + (m + dm) * X[1]) <= top, (b + db + (m + dm) * X[1])
    fig = tuple(plane(x=X, y=(0, top), data=True, xStep=1, yStep=1, lines=[(m, b), (float(m + dm), float(b + db), None, True), (float(m - dm), float(b - db), None, True)], points=[(t, y, "A")], xLabel=("Долоо хоног", "Weeks")[k], yLabel=("Өндөр (см)", "Height (cm)")[k]) for k in (0, 1))
    return P("Нэг төрлийн суулгацын өндөр нас бүрд хэвийн тархалттай. Зурагт дундаж өндөр $\\mu$-г үргэлжилсэн шулуунаар, $\\mu - 2\\sigma$ ба $\\mu + 2\\sigma$-г тасархай шулуунаар үзүүлэв. $A$ цэгээр тэмдэглэсэн суулгацын $z$ утгыг олоорой.",
             "The heights of seedlings of one kind are normal at every age. The solid line in the figure shows the mean height $\\mu$, and the dashed lines show $\\mu - 2\\sigma$ and $\\mu + 2\\sigma$. Find the $z$-score of the seedling marked by the point $A$.",
             n(z), [w(-z, "sign", "Цэг дундаж шулууны аль талд байна вэ? Тэмдгийг шалгаарай.", "On which side of the mean line is the point? Check the sign."), w(z / 2, "two-sigma-as-one", "Дунджаас тасархай шулуун хүртэл $\\sigma$ биш, $2\\sigma$.", "From the mean to a dashed line it is $2\\sigma$, not $\\sigma$."),
                    w(y - mu, "not-standardised", "Энэ бол дунджаас зөрөх сантиметр. Стандарт хазайлтад хуваагаагүй байна.", "That is the distance from the mean in centimetres. It was not divided by the standard deviation."),
                    w(2 * z, "divided-wrong", "Стандарт хазайлтыг хоёр дахин бага авчээ.", "The standard deviation was taken half as large as it is.")],
             (f"$A$ цэг ${t}$ долоо хоног, ${y}$ см. Энэ насанд $\\mu = {mu}$, $\\mu + 2\\sigma = {mu + two}$ тул $2\\sigma = {two}$, $\\sigma = {nm(s)}$. $z = {F(f'{y} - {mu}', nm(s))} = {nm(z)}$.",
              f"The point $A$ is at ${t}$ weeks and ${y}$ cm. At this age $\\mu = {mu}$ and $\\mu + 2\\sigma = {mu + two}$, so $2\\sigma = {two}$ and $\\sigma = {nm(s)}$. $z = {F(f'{y} - {mu}', nm(s))} = {nm(z)}$."),
             ("$A$ цэгийг дайрсан босоо шулуун дээрх гурван утгыг уншаарай.", "Read the three values on the vertical line through $A$."), [f"Eq({mu} + {S_(z)}*{S_(s)}, {y})"], fig=fig)


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Загварчлал ба түүврийн хэлбэлзэл", "Simulation and sampling variability"),
          ("Мэдэгдлийг үнэн гэж үзээд загварчилна. Бодит үр дүнгээс багагүй туйлын үр дүн давталтын $5\\%$-иас цөөнд гарвал мэдэгдлийг эргэлзэнэ.", "Simulate as if the claim were true. If results at least as extreme as the real one come up in fewer than $5\\%$ of the trials, doubt the claim."),
          ("Загварчлалын үр дүнг уншиж, хэлбэлзлийг тооцоогоор дүгнэх.", "Read the results of a simulation and judge the variability by calculation."),
          ("Нэг үр дүнг биш, олон давталтын зургийг бүтнээр нь хараарай.", "Look at the whole picture of many trials, not at one result."))
ASN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
CLAIM = [
    (1, "Нэг популяциас авсан хоёр санамсаргүй түүврийн томынх нь $\\hat{p}$ нь $p$-д илүү ойр байна.", "Of two random samples from one population, the $\\hat{p}$ of the larger one is closer to $p$.",
     "Том түүврийн $\\hat{p}$ нь ихэвчлэн ойр байдаг ч тухайн нэг удаад жижиг түүвэр азаар $p$-тэй яг таарч болно. Хоёр тохиолдол хоёулаа боломжтой.", "The $\\hat{p}$ of a larger sample is usually closer, but in one case a small sample can hit $p$ by luck. Both cases are possible.",
     {0: ("Жижиг түүвэр санамсаргүйгээр $p$-тэй яг таарч болно.", "A small sample can hit $p$ exactly by chance."), 2: ("Том түүвэр ихэвчлэн илүү ойр байдаг.", "A larger sample is closer more often than not.")}),
    (0, "Түүвэрт популяцийн бүх гишүүн орсон бол $\\hat{p} = p$ байна.", "If the sample contains every member of the population, then $\\hat{p} = p$.",
     "Энэ үед түүвэр ба популяци нь нэг бүлэг тул пропорц нь зайлшгүй тэнцүү.", "Then the sample and the population are the same group, so the two proportions must be equal.",
     {1: ("Хэнийг ч үлдээгээгүй тул хэлбэлзэл үүсэх шалтгаан байхгүй.", "Nobody is left out, so there is nothing to vary."), 2: ("Түүвэр ба популяци энэ үед нэг л бүлэг байна.", "Here the sample and the population are one and the same group.")}),
    (2, "Санамсаргүй түүврийн хэмжээг ихэсгэснээр хариултыг нэг тийш чиглүүлсэн асуултаас үүссэн алдаа арилна.", "Taking a larger random sample removes the error made by a leading question.",
     "Томруулахад зөвхөн санамсаргүй хэлбэлзэл багасна. Чиглүүлсэн асуулт хүн бүрийн хариултыг нэг тийш татах тул алдаа хэвээр үлдэнэ.", "A larger sample only calms the chance variation. A leading question pulls everybody's answers the same way, so its error stays.",
     {0: ("Томруулахад санамсаргүй хэлбэлзэл л багасна, асуулт хэвээр байна.", "Only the chance variation gets smaller. The question stays the same."), 1: ("Чиглүүлсэн асуултыг хэдэн хүнээс асуусан ч нөлөө нь хэвээр.", "The pull of a leading question is the same however many people are asked.")}),
]


@F_.kind("explain", 1, [(0,), (1,), (2,)])
def _(i):
    r, mn, en, ym, ye, fb = CLAIM[i]
    return P(f"«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурвын нэгээр хариулаарай.", f"“{en}” How often is this true? Answer with one of these three: always, sometimes, never.",
             ASN[r], [(ASN[k], "claim", fb[k]) for k in range(3) if k != r] + [(("энэ мэдээллээр шийдэж болохгүй", "cannot be decided"), "other-step", ("Гурван үгийн нэгээр хариулна. Жишээ зохиож шалгаарай.", "Answer with one of the three words. Make up examples and test them."))],
             (ym, ye), ("Хоёр өөр жишээ зохиож, өгүүлбэрийг тус бүр дээр нь шалгаарай.", "Make up two different examples and test the sentence on each."), None)


@F_.kind("reverse", 1, [(3,), (4,), (7,)])
def _(k):
    N = next(x for x in range(1, 1000) if Q(k, x) < Q(5, 100))
    assert N == 20 * k + 1
    return P(f"Мэдэгдлийг үнэн гэж үзээд $N$ удаа загварчлахад яг ${k}$ давталтад бодит үр дүнгээс багагүй туйлын үр дүн гарав. Ийм давталт бүх давталтын $5\\%$-иас цөөн бол мэдэгдлийг эргэлзэнэ. Мэдэгдлийг эргэлзэх хамгийн бага $N$ хэд вэ?",
             f"A claim is simulated $N$ times as if it were true, and exactly ${k}$ trials give a result at least as extreme as the real one. The claim is doubted if such trials are fewer than $5\\%$ of all the trials. What is the least $N$ for which the claim is doubted?",
             n(N), [w(20 * k, "boundary", f"$N = {20 * k}$ үед яг $5\\%$ гарна. $5\\%$-иас цөөн байх ёстой.", f"For $N = {20 * k}$ it is exactly $5\\%$. It must be fewer than $5\\%$."), w(5 * k, "five-times", f"$N = {5 * k}$ үед $20\\%$ гарна.", f"For $N = {5 * k}$ it is $20\\%$."),
                    w(100, "always-hundred", *((f"$N = 100$ үед ${k}\\%$ гарна. Үүнээс бага $N$ ч нөхцөлийг хангана.", f"For $N = 100$ it is ${k}\\%$. A smaller $N$ works too.") if k < 5 else (f"$N = 100$ үед ${k}\\%$ гарна. Энэ нь $5\\%$-иас их.", f"For $N = 100$ it is ${k}\\%$. That is more than $5\\%$."))), w(20 * k - 1, "wrong-side", f"$N = {20 * k - 1}$ үед $5\\%$-иас их гарна.", f"For $N = {20 * k - 1}$ it is more than $5\\%$.")],
             (f"$\\frac{{{k}}}{{N}} < 0.05$ байх ёстой. $N > 0$ тул ${k} < 0.05N$, $N > {20*k}$. Хамгийн бага натурал тоо $N = {N}$.", f"We need $\\frac{{{k}}}{{N}} < 0.05$. Since $N > 0$, ${k} < 0.05N$ and $N > {20*k}$. The least whole number is $N = {N}$."),
             (f"${k}$ нь $N$-ийн $5\\%$-иас бага гэсэн тэнцэтгэл биш бичээрэй.", f"Write the inequality that says ${k}$ is less than $5\\%$ of $N$."), [f"Lt(Rational({k},{N}), Rational(5,100))", f"Ge(Rational({k},{N-1}), Rational(5,100))"])


@F_.kind("compare", 2, [(100, 56, 400, 53), (50, 60, 1000, 52), (200, 55, 800, 54)])
def _(a, p, b, q):
    ha, hb = Q(a * p, 100), Q(b * q, 100)
    da, db = 2 * ha - a, 2 * hb - b
    assert ha.q == hb.q == 1 and hb > ha and hb - ha <= b - a
    return P(f"Зоосыг олон удаа шидэв. Эхний ${a}$ шидэлтийн ${p}\\%$, эхний ${b}$ шидэлтийн ${q}\\%$ нь сүлдтэй талаараа буув. Хувь нь $50\\%$-д ойртжээ. Сүлдтэй тал нөгөө талаасаа ${a}$ шидэлтийн дараа хэдээр, ${b}$ шидэлтийн дараа хэдээр олон байсан бэ? Хариуг энэ дарааллаар нь хос болгон бичээрэй.",
             f"A coin was tossed many times. ${p}\\%$ of the first ${a}$ tosses and ${q}\\%$ of the first ${b}$ tosses were heads. The percent came closer to $50\\%$. By how many did heads lead tails after ${a}$ tosses, and by how many after ${b}$ tosses? Write the answer as a pair in this order.",
             pr(da, db), [w(pr(da / 2, db / 2), "from-half", "Энэ бол хагасаас илүү гарсан тоо. Сүлдтэй ба нөгөө талын зөрүү хоёр дахин их.", "That is the number above one half. The difference between heads and tails is twice as large."), w(pr(2 * p - 100, 2 * q - 100), "percent-for-count", "Энэ бол хувийн зөрүү. Тоогоор асуусан.", "Those are the differences in percent. Counts are asked."),
                          w(pr(ha, hb), "heads-only", "Энэ бол сүлдтэй буусан тоо.", "Those are the numbers of heads."), w(pr(db, da), "pair-reversed", "Дараалал солигджээ.", "The order is reversed.")],
             (f"Эхний ${a}$ шидэлтэд ${ha}$ удаа сүлдтэй, ${a - ha}$ удаа нөгөө талаараа: зөрүү ${da}$. Эхний ${b}$ шидэлтэд ${hb}$ ба ${b - hb}$: зөрүү ${db}$. Хувь $50\\%$-д ойртсон ч тооны зөрүү өсжээ.",
              f"In the first ${a}$ tosses there are ${ha}$ heads and ${a - ha}$ tails, a difference of ${da}$. In the first ${b}$ tosses there are ${hb}$ and ${b - hb}$, a difference of ${db}$. The percent came closer to $50\\%$, but the difference of the counts grew."),
             ("Хоёр удаагийн сүлдтэй ба тоотой талын тоог олоорой.", "Find the numbers of heads and tails both times."), [f"Eq(2*Rational({a}*{p},100) - {a}, {da})", f"Eq(2*Rational({b}*{q},100) - {b}, {db})"])


@F_.kind("figure", 2, [(20, 16, 7), (25, 19, 3), (16, 13, 11)])
def _(N, k, seed):
    import random
    rnd = random.Random(seed)
    grid = [(x, y) for x in range(1, 10) for y in range(1, 10) if abs(hypot(x, y) - 10) > .35]
    ins, out = [g for g in grid if hypot(*g) < 10], [g for g in grid if hypot(*g) > 10]
    pts = rnd.sample(ins, k) + rnd.sample(out, N - k)
    assert sum(1 for x, y in pts if x * x + y * y < 100) == k and len(set(pts)) == N
    cs = curve(lambda x: sqrt(max(0, 100 - x * x)), (0, 10), (0, 10), 120)
    fig = plane(x=(0, 10), y=(0, 10), points=pts, paths=cs)
    e = Q(4 * k, N)
    return P(f"Компьютер талын урт нь $10$ квадрат дотор санамсаргүй ${N}$ цэг тавьжээ. Зурагт эдгээр цэг ба төв нь $(0,\\ 0)$, радиус нь $10$ тойргийн дөрөвний нэг нумыг үзүүлэв. Нум доторх цэгийн хувийг талбайн харьцаатай тэнцүүлж $\\pi$-г үнэлээрэй. Хариуг аравтын бутархайгаар бичээрэй.",
             f"A computer puts ${N}$ points at random into a square with side $10$. The figure shows them and a quarter of the circle with centre $(0,\\ 0)$ and radius $10$. Set the share of points inside the quarter circle equal to the ratio of the areas and estimate $\\pi$. Write a decimal.",
             n(e), [w(Q(k, N), "ratio-not-times-four", "Энэ бол цэгийн хувь. Талбайн харьцаа $\\frac{\\pi}{4}$, $\\pi$ биш.", "That is the share of the points. The ratio of the areas is $\\frac{\\pi}{4}$, not $\\pi$."), w(Q(4 * (N - k), N), "outside-counted", "Нумын гаднах цэгүүдийг тоолжээ.", "The points outside the arc were counted."),
                    w(Q(4 * (k + 1), N), "miscounted", "Нумын дотор нэг цэгийг илүү тоолжээ. $x^2 + y^2 < 100$ эсэхийг шалгаарай.", "One point too many was counted inside. Check whether $x^2 + y^2 < 100$."), w(Q(4 * (k - 1), N), "miscounted", "Нумын дотор нэг цэгийг дутуу тоолжээ. $x^2 + y^2 < 100$ эсэхийг шалгаарай.", "One point too few was counted inside. Check whether $x^2 + y^2 < 100$.")],
             (f"Нумын дотор ${k}$ цэг байна. Дөрөвний нэг дугуйн талбай $\\frac{{\\pi \\cdot 10^2}}{{4}} = 25\\pi$, квадратынх $100$. ${F('25\\pi', 100)} \\approx {F(k, N)}$ тул $\\pi \\approx 4 \\cdot {F(k, N)} = {nm(e)}$.",
              f"There are ${k}$ points inside the arc. The quarter of the disc has area $\\frac{{\\pi \\cdot 10^2}}{{4}} = 25\\pi$ and the square $100$. From ${F('25\\pi', 100)} \\approx {F(k, N)}$ we get $\\pi \\approx 4 \\cdot {F(k, N)} = {nm(e)}$."),
             ("Нумын ойролцоох цэгийг $x^2 + y^2$-ийг $100$-тай жишиж шалгаарай.", "Check a point near the arc by comparing $x^2 + y^2$ with $100$."), [f"Eq({'+'.join(f'Piecewise((1, {x}**2+{y}**2 < 100), (0, True))' for x, y in pts)}, {k})", f"Eq(4*Rational({k},{N}), {S_(e)})"], fig=fig)


def coupon(ds):
    out, seen, c = [], set(), 0
    for d in ds:
        c += 1
        if d:
            seen.add((d - 1) // 3)
        else:
            c -= 1
        if len(seen) == 3:
            out.append(c)
            seen, c = set(), 0
    return out, c


@F_.kind("multi-step", 3, [("8448764063951374602538", 4), ("973650262275706825426428", 4), ("71664876962079722471297024", 4)])
def _(s, k):
    ds = [int(c) for c in s.replace(" ", "")]
    t, rest = coupon(ds)
    m = Q(sum(t), len(t))
    assert len(t) == k and rest == 0 and nm(m).find("frac") < 0, (t, rest, m)
    blocks = [ds[i:i + 5] for i in range(0, len(ds), 5)]
    row = "$, $".join("".join(map(str, b)) for b in blocks)
    zeros = ds.count(0)
    return P(f"Ууттай талх бүрд гурван амьтны нэгнийх нь наалт адил магадлалтай байна. Гурвууланг нь цуглуултал хэдэн ууттайг авахыг загварчилна: $1$-ээс $3$ нь тэмээ, $4$-өөс $6$ нь адуу, $7$-гоос $9$ нь хонь, $0$-ийг алгасна. Гурван амьтан бүрдмэгц давталт дуусаж, дараагийн цифрээс шинэ давталт эхэлнэ. Зүүнээс нь уншаарай: ${row}$. Нэг давталтад дунджаар хэдэн ууттай талх авсан бэ?",
             f"Every packet of bread contains a sticker of one of three animals with equal probability. We simulate how many packets are bought until all three are collected: $1$ to $3$ is a camel, $4$ to $6$ a horse, $7$ to $9$ a sheep, and $0$ is skipped. A trial ends as soon as all three animals are there, and the next digit starts a new trial. Read from the left: ${row}$. How many packets were bought in a trial on average?",
             n(m), [w(3, "least-possible", "Гурван амьтан гурван ууттайд яг таарах нь ховор. Давтагдсан наалтыг бас тоолно.", "It is rare to get three animals in three packets. The repeated stickers count too."), w(Q(len(ds), k) if zeros else m + 1, "zeros-counted" if zeros else "one-more", *(("$0$ цифр ууттай талх биш, түүнийг алгасна.", "The digit $0$ is not a packet, it is skipped.") if zeros else ("Давталт сүүлийн шинэ амьтан гармагц дуусна.", "A trial ends as soon as the last new animal appears."))),
                    w(sum(t), "total", "Энэ бол бүх давталтад авсан ууттай талхны тоо.", "That is the number of packets in all the trials."), w(max(t), "longest", "Энэ бол хамгийн урт давталт.", "That is the longest trial.")],
             (f"Давталтуудын урт: ${',\\ '.join(map(str, t))}$. Нийт ${' + '.join(map(str, t))} = {sum(t)}$ ууттай талх, ${k}$ давталт. Дундаж нь ${sum(t)} : {k} = {nm(m)}$.",
              f"The trials have lengths ${',\\ '.join(map(str, t))}$. That is ${' + '.join(map(str, t))} = {sum(t)}$ packets in ${k}$ trials. The mean is ${sum(t)} : {k} = {nm(m)}$."),
             ("Цифр бүрийн доор амьтныг бичиж, гурвуулаа гармагц зураас татаарай.", "Write the animal under each digit and draw a line as soon as all three are there."), [f"Eq(Rational({'+'.join(map(str, t))},{k}), {S_(m)})", f"Eq({'+'.join(map(str, t))} + {zeros}, {len(ds)})"])


FUN = [dict(A=(50, 60), B=(100, 65), C=(200, 55), D=(250, 40), E=(300, 47), F=(400, 57)), dict(A=(50, 38), B=(100, 45), C=(150, 60), D=(250, 52), E=(300, 42), F=(400, 48)), dict(A=(50, 70), B=(100, 57), C=(150, 46), D=(200, 40), E=(300, 60), F=(400, 53))]


@F_.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    pts = FUN[i]
    off = {c: abs(y - 50) - 100 / sqrt(m) for c, (m, y) in pts.items()}
    assert all(abs(v) > 1.5 for v in off.values()), off
    assert all(m * y % 100 == 0 for m, y in pts.values())
    out, ins = [c for c in pts if off[c] > 0], [c for c in pts if off[c] < 0]
    big_gap = sorted(sorted(pts, key=lambda c: -abs(pts[c][1] - 50))[:len(out)])
    X, Y = (0, 450), (20, 80)
    up, dn = (lambda x: None if x < 9 else 50 + 100 / sqrt(x)), (lambda x: None if x < 9 else 50 - 100 / sqrt(x))
    fig = tuple(plane(x=X, y=Y, data=True, xStep=50, yStep=10, paths=curve(up, X, Y, 200) + curve(dn, X, Y, 200), lines=[(0, 50, None, True)], points=[(m, y, c) for c, (m, y) in pts.items()], xLabel=("Түүвэр", "Sample")[k], yLabel="%") for k in (0, 1))
    worst = next((c for c in sorted(ins, key=lambda c: -abs(pts[c][1] - 50))))
    return P("Хотын оршин суугчдын $50\\%$ нь шинэ гүүрийг дэмждэг гэж мэдэгдэв. Зургаан анги тус бүр санамсаргүй түүвэр авчээ. Зурагт цэг бүр түүврийн хэмжээ ба дэмжсэн хувийг, хоёр муруй $50\\%$-иас алдааны хязгаараар хазайх утгуудыг үзүүлнэ. Үр дүн нь мэдэгдэлтэй нийцэхгүй байгаа ангиудын үсгийг цагаан толгойн дарааллаар бичээрэй.",
             "It is claimed that $50\\%$ of the residents of a city support a new bridge. Each of six classes took a random sample. In the figure each point gives the size of a sample and the percent in favour, and the two curves are one margin of error away from $50\\%$. Write in alphabetical order the letters of the classes whose results do not agree with the claim.",
             ls(out), [w(ls(ins), "inside-for-outside", "Хоёр муруйн хооронд байгаа цэгүүд мэдэгдэлтэй нийцнэ.", "The points between the two curves agree with the claim."), w(ls(big_gap) if big_gap != out else ls(out[:-1]), "size-ignored", "Зөвхөн $50\\%$-иас хазайсныг биш, түүврийн хэмжээг хамт харна. Том түүвэрт муруйнууд ойрхон байна.", "Look at the size of the sample too, not only at the distance from $50\\%$. For large samples the curves are close together."),
                       w(ls(sorted(out + [worst])), "one-too-many", f"${worst}$ цэгийг шалгаарай. Тэр хоёр муруйн хооронд байна.", f"Check the point ${worst}$. It lies between the two curves."), w(ls(out[1:]), "one-missing", f"${out[0]}$ цэг муруйн гадна байна.", f"The point ${out[0]}$ is outside the curves.")],
             (f"Хоёр муруйн хоорондох хазайлтыг түүврийн хэлбэлзлээр тайлбарлаж болно. Гадна нь байгаа цэгүүд: {ls(out)}. Түүвэр томрох тусам муруйнууд $50\\%$-д ойртдог тул бага хазайлт ч нийцэхгүй байж болно.",
              f"A deviation between the two curves can be explained by sampling variability. The points outside are {ls(out)}. The curves come closer to $50\\%$ as the sample grows, so even a small deviation may disagree."),
             ("Цэг бүр хоёр муруйн хооронд байна уу, гадна нь байна уу?", "Is each point between the two curves or outside them?"), [f"Gt(({pts[c][1]}-50)**2*{pts[c][0]}, 10000)" for c in out] + [f"Lt(({pts[c][1]}-50)**2*{pts[c][0]}, 10000)" for c in ins], fig=fig)


SHUF = [(20, 13, 9, {-6: 10, -4: 20, -2: 40, 0: 60, 2: 40, 4: 20, 6: 10}, 10), (10, 8, 2, {-6: 2, -4: 10, -2: 22, 0: 32, 2: 22, 4: 10, 6: 2}, 2), (30, 19, 13, {-8: 20, -6: 40, -4: 60, -2: 80, 0: 100, 2: 80, 4: 60, 6: 40, 8: 20}, 20)]


@F_.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    g, a, b, c, st = SHUF[i]
    d, T = a - b, sum(c.values())
    assert T in (100, 200, 500) and all((k + a + b) % 2 == 0 and abs(k) <= min(a + b, 2 * g - a - b) for k in c)
    top = sum(v for k, v in c.items() if k >= d)
    ans = Q(100 * top, T)
    bars = [[(k - .7, 0), (k - .7, v), (k + .7, v), (k + .7, 0)] for k, v in c.items()]
    H = max(c.values()) + st
    fig = tuple(plane(x=(min(c) - 2, max(c) + 2), y=(0, H), data=True, regions=bars, paths=bars, xStep=2, yStep=st, xLabel=("Зөрүү", "Difference")[k], yLabel=("Давталт", "Trials")[k]) for k in (0, 1))
    beyond = sum(v for k, v in c.items() if k > d)
    sym = sum(v for k, v in c.items() if abs(k) >= d)
    cand = [w(pc(Q(100 * beyond, T)) if beyond else pc(Q(100 * c[d - 2], T)), "equal-left-out" if beyond else "wrong-bar", *(("Яг бодит зөрүүтэй тэнцсэн давталтуудыг бас тоолно.", "The trials with exactly the same difference count too.") if beyond else ("Бодит зөрүүнээс бага зөрүүтэй баганыг уншжээ.", "The bar of a difference smaller than the real one was read."))),
            w(pc(Q(100 * sym, T)), "both-sides", "Бордоогүй бүлэг давсан тал бас орсон байна. Асуусан нь зөвхөн бордоотой бүлэг давсан тал.", "The side where the group without fertiliser is ahead is counted too. The question is only about the other side."),
            w(pc(100 - ans), "complement", "Энэ бол бодит зөрүүнээс бага гарсан давталтын хувь.", "That is the percent of the trials with a smaller difference."), w(pc(Q(100 * c[d], T)), "one-bar", "Зөвхөн нэг баганыг авчээ. Түүнээс их зөрүү бас орно.", "Only one bar was taken. Greater differences count too.")]
    return P(f"Санамсаргүй хуваасан хоёр бүлэгт ${g}$, ${g}$ суулгац байв. Бордоотой бүлгийн ${a}$, бордоогүй бүлгийн ${b}$ нь сайн ургажээ. Бордоо нөлөөгүй гэж үзээд ${T}$ удаа дахин санамсаргүйчилж, давталт бүрд сайн ургасан тооны зөрүүг (бордоотойгоос бордоогүйг нь хасна) зурагт үзүүлэв. Давталтын хэдэн хувьд зөрүү бодит зөрүүнээс багагүй гарсан бэ?",
             f"Two groups formed at random had ${g}$ and ${g}$ seedlings. ${a}$ grew well with fertiliser and ${b}$ without it. Supposing that the fertiliser has no effect, the results were re-randomised ${T}$ times. The figure shows the difference of the numbers that grew well (with fertiliser minus without) in these trials. In what percent of the trials is the difference at least as large as the real one?",
             pc(ans), cand, (f"Бодит зөрүү ${a} - {b} = {d}$. {W(d, 'abl')} багагүй зөрүү ${' + '.join(str(v) for k, v in c.items() if k >= d)}{f' = {top}' if beyond else ''}$ давталтад гарсан. ${F(top, T)} = {nm(ans / 100)}$, өөрөөр хэлбэл {pc(ans)}.",
                             f"The real difference is ${a} - {b} = {d}$. Differences of at least ${d}$ came up in ${' + '.join(str(v) for k, v in c.items() if k >= d)}{f' = {top}' if beyond else ''}$ trials. ${F(top, T)} = {nm(ans / 100)}$, that is {pc(ans)}."),
             ("Эхлээд бодит зөрүүг олж, зурагт тэр баганаас баруун тийш тоолоорой.", "Find the real difference first, then count that bar and the bars to its right."), [f"Eq(Rational({'+'.join(str(v) for k, v in c.items() if k >= d)},{T})*100, {S_(ans)})"], fig=fig)


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Алдааны хязгаар", "The margin of error"),
         ("Санамсаргүй $n$ хүний түүвэрт алдааны хязгаар ойролцоогоор $\\frac{1}{\\sqrt{n}}$. Параметр $\\hat{p}$-ээс энэ хязгаараас хэтрэхгүй зайд байна гэж үзнэ.", "For a random sample of $n$ people the margin of error is about $\\frac{1}{\\sqrt{n}}$. The parameter is taken to be no further than this from $\\hat{p}$."),
         ("Алдааны хязгаарыг өөр хэмжигдэхүүн рүү шилжүүлж, түүгээр шийдвэр гаргах.", "Carry the margin of error over to other quantities and decide with it."),
         ("Эхлээд хязгаарыг пунктээр олно. Дараа нь хоёр захыг тус тусад нь тооцно.", "Find the margin in percentage points first. Then work out the two ends separately."))


def moe(m):
    r = isqrt(m)
    assert r * r == m
    return Q(100, r)


@G.kind("multi-step", 2, [(400, 54), (625, 56), (100, 55)])
def _(m, p):
    e = moe(m)
    assert m * p % 100 == 0
    d = 2 * p - 100
    lo, hi = d - 2 * e, d + 2 * e
    f = lambda a, b: f"${nm(a)} \\le d \\le {nm(b)}$"
    return P(f"Сурагчдын зөвлөлийн даргад Ану, Бат хоёр л өрсөлдөв. Санамсаргүй ${m}$ сурагчаас асуухад ${p}\\%$ нь Ануг, бусад нь Батыг дэмжжээ. {MOE[0]} Анугийн дэмжлэг Батынхаас бүх сургуульд $d$ пунктээр их гэе. $d$ ямар утгатай байж болохыг давхар тэнцэтгэл бишээр бичээрэй.",
             f"Only Anu and Bat stand for head of the pupils' council. ${m}$ pupils were asked at random: ${p}\\%$ support Anu and the others support Bat. {MOE[1]} In the whole school Anu's support is $d$ percentage points more than Bat's. Write a double inequality for the values that $d$ can have.",
             f(lo, hi), [w(f(d - e, d + e), "margin-once", "Ану нэг пункт нэмэгдэхэд Бат нэг пункт хасагдана. Иймд зөрүү хоёр дахин их хазайна.", "When Anu gains one point, Bat loses one. So the difference can move twice as far."),
                         w(f(p - e, p + e), "share-for-lead", "Энэ бол Анугийн дэмжлэгийн завсар. Хоёр хүний зөрүүг асуусан.", "That is the interval for Anu's support. The difference of the two is asked."),
                         w(f(0, hi), "negative-dropped" if lo < 0 else "one-end", *(("$d$ сөрөг байж болно. Тэр үед Бат тэргүүлж байна гэсэн үг.", "$d$ can be negative. That would mean that Bat is ahead.") if lo < 0 else ("Доод захыг мөн хязгаараар тооцно.", "The lower end is worked out from the margin too."))),
                         w(f(d, hi), "one-end", "Дэмжлэг хоёр тийш хазайж болно.", "The support can deviate in both directions.")],
             (f"Алдааны хязгаар $\\frac{{1}}{{\\sqrt{{{m}}}}} = {nm(e / 100)}$, өөрөөр хэлбэл ${nm(e)}$ пункт. Анугийн дэмжлэг ${nm(p - e)}\\%$-иас ${nm(p + e)}\\%$ хүртэл. Анугийн дэмжлэг $p\\%$ бол $d = p - (100 - p) = 2p - 100$. Захууд нь $2 \\cdot {nm(p-e)} - 100 = {nm(lo)}$ ба $2 \\cdot {nm(p+e)} - 100 = {nm(hi)}$.",
              f"The margin of error is $\\frac{{1}}{{\\sqrt{{{m}}}}} = {nm(e / 100)}$, that is ${nm(e)}$ points. Anu's support is from ${nm(p - e)}\\%$ to ${nm(p + e)}\\%$. If it is $p\\%$, then $d = p - (100 - p) = 2p - 100$. The ends are $2 \\cdot {nm(p-e)} - 100 = {nm(lo)}$ and $2 \\cdot {nm(p+e)} - 100 = {nm(hi)}$."),
             ("Анугийн дэмжлэг $p\\%$ бол Батынх хэд вэ? $d$-г $p$-ээр бичээрэй.", "If Anu's support is $p\\%$, what is Bat's? Write $d$ in terms of $p$."), [f"Eq(2*({p}-{e})-100, {lo})", f"Eq(2*({p}+{e})-100, {hi})", f"Eq(100/sqrt({m}), {e})"])


@G.kind("figure", 2, [(100, 144), (400, 90), (400, 216)])
def _(m, a):
    from math import cos, radians
    e, p = moe(m), Q(a * 100, 360)
    lo, hi = (p - e) * Q(18, 5), (p + e) * Q(18, 5)
    assert lo.q == hi.q == 1
    pts = {"O": (0, 0), "A": (3, 0), "B": (3 * cos(radians(a)), 3 * sin(radians(a))), "t": (1.75 * cos(radians(a / 2)), 1.75 * sin(radians(a / 2)))}
    fig = geo_fig(pts, [circle("O", 3), arc("O", 3, 0, a, sector=True, fill=True), note("t", f"{a}°")], height=170)
    f = lambda x, y: f"${nm(x)} \\le \\alpha \\le {nm(y)}$"
    return P(f"Санамсаргүй ${m}$ өрхийн түүвэрт машинтай өрхийн хэсгийг зурагт дугуй диаграммын будсан сектороор үзүүлэв. {MOE[0]} Хотын бүх өрхөд ийм диаграмм зурвал энэ секторын өнцөг $\\alpha$ градус байна. $\\alpha$ ямар утгатай байж болохыг давхар тэнцэтгэл бишээр бичээрэй.",
             f"The shaded sector of the pie chart in the figure shows the share of homes with a car in a random sample of ${m}$ homes. {MOE[1]} In such a chart for all the homes of the city this sector has an angle of $\\alpha$ degrees. Write a double inequality for the values that $\\alpha$ can have.",
             f(lo, hi), [w(f(a - e, a + e), "points-as-degrees", "Хувийн пунктийг градус гэж үзжээ. $1\\%$ нь $3.6^\\circ$.", "Percentage points were taken for degrees. $1\\%$ is $3.6^\\circ$."), w(f(p - e, p + e), "percent-for-degrees", "Энэ бол хувиар илэрхийлсэн завсар. Градусаар асуусан.", "That is the interval in percent. It is asked in degrees."),
                         w(f(a * (1 - e / 100), a * (1 + e / 100)), "percent-of-angle", "Хязгаар нь өнцгийн хувь биш, бүтэн дугуйн хувь.", "The margin is a percent of the whole circle, not of the angle."), w(f(a, hi), "one-end", "Хазайлт хоёр тийш гарна.", "The deviation goes in both directions.")],
             (f"${F(a, 360)} = {nm(p / 100)}$, өөрөөр хэлбэл {pc(p)}. Хязгаар $\\frac{{1}}{{\\sqrt{{{m}}}}} = {nm(e / 100)}$ буюу ${nm(e)}$ пункт, энэ нь $360^\\circ \\cdot {nm(e / 100)} = {nm(e * Q(18, 5))}^\\circ$. ${a} - {nm(e * Q(18, 5))} = {nm(lo)}$, ${a} + {nm(e * Q(18, 5))} = {nm(hi)}$.",
              f"${F(a, 360)} = {nm(p / 100)}$, that is {pc(p)}. The margin is $\\frac{{1}}{{\\sqrt{{{m}}}}} = {nm(e / 100)}$, or ${nm(e)}$ points, and this is $360^\\circ \\cdot {nm(e / 100)} = {nm(e * Q(18, 5))}^\\circ$. ${a} - {nm(e * Q(18, 5))} = {nm(lo)}$ and ${a} + {nm(e * Q(18, 5))} = {nm(hi)}$."),
             ("Алдааны хязгаар бүтэн тойргийн хэдэн градустай тэнцэх вэ?", "How many degrees of the whole circle is the margin of error?"), [f"Eq({a} - 360/sqrt({m}), {lo})", f"Eq({a} + 360/sqrt({m}), {hi})"], fig=fig)


@G.kind("reverse", 3, [(100, 8), (400, 3), (25, Q(96, 5))])
def _(m, M):
    e = moe(m)
    k = Q(M) / e
    r2 = 1 - k * k
    r = sp.sqrt(r2)
    assert r.is_Rational
    a, b = (1 - r) / 2, (1 + r) / 2
    pq = k * k / 4
    assert a * b == pq and abs(2 * sqrt(float(a * b) / m) * 100 - float(M)) < 1e-9
    return P(f"Санамсаргүй ${m}$ хүний түүврийн нарийвчилсан алдааны хязгаар $2\\sqrt{{\\frac{{\\hat{{p}}(1 - \\hat{{p}})}}{{{m}}}}}$ нь {n(M)} пункт, өөрөөр хэлбэл ${nm(Q(M) / 100)}$ гарав. $\\hat{{p}}$-ийн боломжит хоёр утгыг олж, бага тооноос нь эхлэн бичээрэй.",
             f"For a random sample of ${m}$ people the refined margin of error $2\\sqrt{{\\frac{{\\hat{{p}}(1 - \\hat{{p}})}}{{{m}}}}}$ is {n(M)} percentage points, that is ${nm(Q(M) / 100)}$. Find the two possible values of $\\hat{{p}}$ and write the smaller one first.",
             ls([nm(a), nm(b)]), [w(ls([nm(pq), nm(1 - pq)]), "product-for-root", f"${nm(pq)}$ нь $\\hat{{p}}(1 - \\hat{{p}})$ үржвэрийн утга, $\\hat{{p}}$ биш.", f"${nm(pq)}$ is the value of the product $\\hat{{p}}(1 - \\hat{{p}})$, not of $\\hat{{p}}$."), w(ls([nm(1 - k), nm(k)] if k > Q(1, 2) else [nm(k), nm(1 - k)]), "ratio-as-share", f"${nm(k)}$ нь нарийвчилсан хязгаарыг $\\frac{{1}}{{\\sqrt{{{m}}}}}$-тэй харьцуулсан харьцаа.", f"${nm(k)}$ is the ratio of the refined margin to $\\frac{{1}}{{\\sqrt{{{m}}}}}$."),
                                  w(ls([nm(Q(1, 2) - k / 4), nm(Q(1, 2) + k / 4)]), "equation-misread", "Энэ хоёр утгыг томьёонд орлуулж шалгаарай. Хязгаар өөр гарна.", "Put these two values into the formula. The margin comes out different."),
                                  w(ls([0, 1]), "degenerate", "$\\hat{p} = 0$ эсвэл $1$ үед томьёо $0$ өгнө.", "For $\\hat{p} = 0$ or $1$ the formula gives $0$.")],
             (f"$2 \\cdot \\frac{{\\sqrt{{\\hat{{p}}(1 - \\hat{{p}})}}}}{{{isqrt(m)}}} = {nm(Q(M) / 100)}$ тул $\\hat{{p}}(1 - \\hat{{p}}) = {nm(k / 2)}^2 = {nm(pq)}$. $\\hat{{p}} = \\frac{{1}}{{2}} \\pm t$ гэвэл $\\frac{{1}}{{4}} - t^2 = {nm(pq)}$, $t^2 = {nm(r2 / 4)}$, $t = {nm(r / 2)}$. Иймд ${nm(a)}$ ба ${nm(b)}$.",
              f"$2 \\cdot \\frac{{\\sqrt{{\\hat{{p}}(1 - \\hat{{p}})}}}}{{{isqrt(m)}}} = {nm(Q(M) / 100)}$, so $\\hat{{p}}(1 - \\hat{{p}}) = {nm(k / 2)}^2 = {nm(pq)}$. Write $\\hat{{p}} = \\frac{{1}}{{2}} \\pm t$: $\\frac{{1}}{{4}} - t^2 = {nm(pq)}$, $t^2 = {nm(r2 / 4)}$ and $t = {nm(r / 2)}$. The values are ${nm(a)}$ and ${nm(b)}$."),
             ("$\\hat{p}$-ийн квадрат тэгшитгэл гаргаарай.", "Get a quadratic equation for $\\hat{p}$."), [f"Eq(4*{S_(a)}*(1-{S_(a)})/{m}, ({S_(M)}/100)**2)", f"Eq({S_(a)}+{S_(b)}, 1)"])


@G.kind("figure", 3, [(100, 8, 20), (400, 3, 30), (100, Q(48, 5), 25)])
def _(m, M, AB):
    k = Q(M, 100) * isqrt(m) / 2
    h = k * AB
    assert h.q == 1 and h < Q(AB, 2)
    r = sp.sqrt(Q(1, 4) - k * k)
    assert r.is_rational and (m * (Q(1, 2) - r)).q == 1
    x = float((Q(1, 2) - r) * 8)
    pts = {"A": (0, 0), "B": (8, 0), "O": (4, 0), "H": (x, 0), "C": (x, float(k) * 8), "t": (5.6, -.75)}
    assert abs(hypot(pts["C"][0] - 4, pts["C"][1]) - 4) < 1e-9
    from bank_kit import ang
    fig = tuple(geo_fig(pts, [arc("O", 4, 0, 180), seg("A", "B"), seg("H", "C"), seg("A", "C"), seg("C", "B"), ang("H", "C", "B", right=True), note("t", f"AB = {AB} " + ("см", "cm")[k_])], show="AHBC", height=180) for k_ in (0, 1))
    un = lambda v: (f"${nm(v)}$ см", f"${nm(v)}$ cm")
    return P(f"Зурагт $AB$ диаметртэй хагас тойрог, $CH \\perp AB$. Санамсаргүй ${m}$ хүний түүврийн $\\hat{{p}}$-г $\\hat{{p}} = \\frac{{AH}}{{AB}}$ байхаар $H$ цэгээр дүрсэлжээ. Энэ түүврийн нарийвчилсан алдааны хязгаар $2\\sqrt{{\\frac{{\\hat{{p}}(1 - \\hat{{p}})}}{{{m}}}}} = {nm(Q(M, 100))}$, $AB = {AB}$ см. $CH$ хэдэн сантиметр вэ? Зураг масштабгүй.",
             f"The figure shows a semicircle with diameter $AB$, and $CH \\perp AB$. The value of $\\hat{{p}}$ in a random sample of ${m}$ people is shown by the point $H$ with $\\hat{{p}} = \\frac{{AH}}{{AB}}$. The refined margin of error of this sample is $2\\sqrt{{\\frac{{\\hat{{p}}(1 - \\hat{{p}})}}{{{m}}}}} = {nm(Q(M, 100))}$, and $AB = {AB}$ cm. How many centimetres long is $CH$? The figure is not to scale.",
             un(h), [(un(2 * h), "factor-two-lost", ("Томьёоны өмнөх $2$-ыг тооцоогүй байна.", "The factor $2$ in front of the root was left out.")), (un(k * k * AB), "root-not-taken", (f"Энд $\\hat{{p}}(1 - \\hat{{p}})$-г $AB$-ээр үржүүлжээ. $CH^2 = AH \\cdot HB$ тул язгуур авна.", f"Here $\\hat{{p}}(1 - \\hat{{p}})$ was multiplied by $AB$. Since $CH^2 = AH \\cdot HB$, a root must be taken.")),
                     (un(Q(M, 100) * AB), "margin-of-ab", ("Хязгаарыг $AB$-ээр шууд үржүүлжээ. $\\sqrt{n}$-ийг тооцоогүй байна.", "The margin was just multiplied by $AB$. $\\sqrt{n}$ was not used.")), (un(Q(AB, 2)), "radius", ("Энэ бол радиус. $CH$ зөвхөн $\\hat{p} = \\frac{1}{2}$ үед радиустай тэнцэнэ.", "That is the radius. $CH$ equals it only for $\\hat{p} = \\frac{1}{2}$."))],
             (f"$\\angle ACB = 90^\\circ$ тул $AHC$, $CHB$ гурвалжин төстэй: $CH^2 = AH \\cdot HB$. $AH = \\hat{{p}} \\cdot AB$, $HB = (1 - \\hat{{p}}) \\cdot AB$ тул $CH = AB\\sqrt{{\\hat{{p}}(1 - \\hat{{p}})}}$. Хязгаараас $\\sqrt{{\\hat{{p}}(1 - \\hat{{p}})}} = {F(f'{nm(Q(M, 100))} \\cdot {isqrt(m)}', 2)} = {nm(k)}$. $CH = {AB} \\cdot {nm(k)} = {h}$ см.",
              f"$\\angle ACB = 90^\\circ$, so the triangles $AHC$ and $CHB$ are similar and $CH^2 = AH \\cdot HB$. With $AH = \\hat{{p}} \\cdot AB$ and $HB = (1 - \\hat{{p}}) \\cdot AB$ we get $CH = AB\\sqrt{{\\hat{{p}}(1 - \\hat{{p}})}}$. The margin gives $\\sqrt{{\\hat{{p}}(1 - \\hat{{p}})}} = {F(f'{nm(Q(M, 100))} \\cdot {isqrt(m)}', 2)} = {nm(k)}$. $CH = {AB} \\cdot {nm(k)} = {h}$ cm."),
             ("$ACB$ тэгш өнцөгт гурвалжинд $CH^2 = AH \\cdot HB$.", "In the right triangle $ACB$, $CH^2 = AH \\cdot HB$."), [f"Eq(2*sqrt((Rational({h},{AB}))**2/{m}), Rational({M},100))"], fig=fig)


@G.kind("modelling", 2, [(400, 30, 2), (100, 20, 3), (1600, 24, Q(1, 2))])
def _(m, p, g):
    e = moe(m)
    t = next(x for x in range(1, 200) if g * x > 2 * e)
    assert all((Q(m, 100) * (p + g * j)).q == 1 for j in range(t + 1))
    s = next(x for x in range(1, 200) if g * x > e)
    unit = ("сар", "month") if g >= 1 else ("долоо хоног", "week")
    ug = {"сар": ("сард", "сар бүр", "сарын"), "долоо хоног": ("долоо хоногт", "долоо хоног бүр", "долоо хоногийн")}[unit[0]]
    eq_ = (2 * e / g).q == 1
    return P(f"Санал асуулгад {ug[1]} шинээр санамсаргүй ${m}$ хүн оролцуулна. Эхний асуулгад дэмжсэн нь ${p}\\%$ байв, цаашид үр дүн нь {ug[1]} {n(g)} пунктээр өснө гэж үзье. {MOE[0]} Эхний асуулгаас хойш хамгийн багадаа хэдэн {ug[2]} дараа шинэ завсар эхний завсартай нэг ч ерөнхий цэггүй болох вэ?",
             f"A poll takes a new random sample of ${m}$ people every {unit[1]}. In the first poll ${p}\\%$ were in favour. Suppose that the result grows by {n(g)} percentage {'point' if g < 1 else 'points'} every {unit[1]}. {MOE[1]} What is the least number of {unit[1]}s after the first poll when the new interval has no point in common with the first one?",
             n(t), [w(s, "margin-once", "Зөвхөн нэг завсрын хязгаарыг тооцжээ. Хоёр завсар хоёулаа өргөнтэй.", "Only one of the two margins was used. Both intervals have a width."),
                    w(t - 1, "touching" if eq_ else "rounded-down", *((f"Тэр үед хоёр завсар нэг цэгээр шүргэлцэнэ. Ерөнхий цэггүй байх ёстой.", "Then the two intervals touch at one point. They must have no common point.") if eq_ else ("Энэ үед хоёр завсар давхацсан хэвээр байна.", "At that time the two intervals still overlap."))),
                    w(Q(4 * e, g) if (4 * e / g).q == 1 else 2 * t, "full-widths", "Хязгаар нь завсрын хагас өргөн. Бүтэн өргөнүүдийг нэмжээ.", "The margin is half the width of an interval. The full widths were added."), w(2 * e, "growth-ignored", f"Энэ бол шаардлагатай пункт. Нэг {ug[2]} өсөлтөд хуваагаагүй байна.", f"That is the number of points needed. It was not divided by the growth in one {unit[1]}.")],
             (f"Хязгаар $\\frac{{1}}{{\\sqrt{{{m}}}}} = {nm(e / 100)}$ буюу ${nm(e)}$ пункт. $t$ {ug[2]} дараах завсрын доод зах ${p} + {coef(g)}t - {nm(e)}$, эхнийхийн дээд зах ${p} + {nm(e)}$. ${coef(g)}t > {nm(2 * e)}$ байх ёстой тул $t > {nm(2 * e / g)}$. Хамгийн бага нь $t = {t}$.",
              f"The margin is $\\frac{{1}}{{\\sqrt{{{m}}}}} = {nm(e / 100)}$, or ${nm(e)}$ points. After $t$ {unit[1]}s the lower end is ${p} + {coef(g)}t - {nm(e)}$, and the upper end of the first interval is ${p} + {nm(e)}$. We need ${coef(g)}t > {nm(2 * e)}$, so $t > {nm(2 * e / g)}$. The least is $t = {t}$."),
             ("Шинэ завсрын доод зах эхний завсрын дээд захаас их байх ёстой.", "The lower end of the new interval must be greater than the upper end of the first."), [f"Gt({S_(g)}*{t}, 200/sqrt({m}))", f"Le({S_(g)}*{t-1}, 200/sqrt({m}))"])


def coef(g):
    return "" if g == 1 else nm(g)


@G.kind("multi-step", 3, [(10, 4), (5, 3), (20, 5)])
def _(M, k):
    n0 = Q(100, M) ** 2
    ts = [n0 * 4 ** i for i in range(k)]
    S = sum(ts)
    assert S == n0 * (4 ** k - 1) / 3
    return P(f"Судалгааны баг ${k}$ удаа санал асуулга явуулжээ. Эхнийх нь алдааны хязгаар ${M}$ пункт, дараагийн асуулга бүрийн хязгаар өмнөхөөсөө хоёр дахин бага байв. {MOE[0]} Энэ ${k}$ асуулгад нийт хэдэн хүнээс асуусан бэ?",
             f"A research team made ${k}$ polls. The first had a margin of error of ${M}$ percentage points, and every next one had half the margin of the poll before it. {MOE[1]} How many people were asked in these ${k}$ polls in all?",
             n(S), [w(n0 * (2 ** k - 1), "doubled-not-quadrupled", "Хязгаарыг хагаслахын тулд түүврийг $2$ биш, $4$ дахин томруулна.", "To halve the margin the sample must be $4$ times as large, not $2$ times."), w(ts[-1], "last-only", "Энэ бол зөвхөн сүүлийн асуулгад оролцсон хүний тоо.", "That is the number of people in the last poll only."),
                    w(k * n0, "same-size", "Бүх асуулгыг ижил хэмжээтэй гэж үзжээ.", "This takes all the polls to be of the same size."), w(S - ts[-1], "one-term-short", "Нийлбэрт сүүлийн асуулга ороогүй байна.", "The last poll is missing from the sum.")],
             (f"Эхний асуулга: $\\frac{{1}}{{\\sqrt{{n}}}} = {nm(Q(M, 100))}$, $n = {n0}$. Хязгаар хагаслах бүрд $n$ нь $4$ дахин ихсэх тул геометр прогресс үүснэ. Нийлбэр нь ${' + '.join(str(x) for x in ts)} = {S}$.",
              f"In the first poll $\\frac{{1}}{{\\sqrt{{n}}}} = {nm(Q(M, 100))}$, so $n = {n0}$. Each time the margin is halved, $n$ becomes $4$ times as large, a geometric sequence. The sum is ${' + '.join(str(x) for x in ts)} = {S}$."),
             ("Хязгаар $2$ дахин багасахад $n$ хэд дахин ихсэх вэ?", "When the margin is half as large, how many times as large is $n$?"), [f"Eq({n0}*(4**{k} - 1)/3, {S})", f"Eq(100/sqrt({n0}), {M})", f"Eq(100/sqrt({ts[-1]}), Rational({M},{2 ** (k-1)}))"])


SQ = [("rise", dict(A=(30, 50), B=(45, 50), C=(55, 35), D=(60, 75))), ("fall", dict(A=(30, 35), B=(40, 65), C=(55, 40), D=(75, 60))), ("open", dict(A=(30, 45), B=(40, 35), C=(55, 60), D=(75, 60)))]


@G.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    what, c = SQ[i]
    st = {k: ("rise" if y - x > 10 else "fall" if x - y > 10 else "open") for k, (x, y) in c.items()}
    assert all(abs(abs(y - x) - 10) > 1 for x, y in c.values())
    # the four corners of each square, one by one
    for k, (x, y) in c.items():
        cs = {(y + b > x + a) - (y + b < x + a) for a in (-5, 5) for b in (-5, 5)}
        assert (cs == {1}) == (st[k] == "rise") and (cs == {-1}) == (st[k] == "fall")
    good = [k for k in c if st[k] == what]
    fig = tuple(plane(x=(20, 85), y=(20, 85), data=True, xStep=5, yStep=5, paths=[[(20, 20), (85, 85)]] + [[(x - 5, y - 5), (x + 5, y - 5), (x + 5, y + 5), (x - 5, y + 5), (x - 5, y - 5)] for x, y in c.values()], blue=[1, 2, 3, 4], points=[(x, y, k) for k, (x, y) in c.items()], xLabel=("Өнгөрсөн жил, %", "Last year, %")[j], yLabel=("Энэ жил, %", "This year, %")[j]) for j in (0, 1))
    ask = {"rise": ("дэмжлэг өссөн нь баттай", "support certainly rose"), "fall": ("дэмжлэг буурсан нь баттай", "support certainly fell"), "open": ("дэмжлэг өссөн эсвэл буурсныг хэлж чадахгүй", "it cannot be said whether support rose or fell")}[what]
    above, below = [k for k in c if c[k][1] > c[k][0]], [k for k in c if c[k][1] < c[k][0]]
    naive = {"rise": above, "fall": below, "open": above}[what]
    non = [k for k in c if k not in good]
    return P(f"Дөрвөн хотод өнгөрсөн жил, энэ жил тус бүр санал асуулга явуулжээ. Зурагт цэг бүр нэг хотын хоёр үр дүнг, түүнийг тойрсон тэгш өнцөгт алдааны хязгаарыг тооцвол хоёр жилийн жинхэнэ хувь байж болох бүх хосыг үзүүлнэ. Мөн $y = x$ шулууныг татав. Хязгаарыг тооцоход {ask[0]} хотуудын үсгийг цагаан толгойн дарааллаар бичээрэй.",
             f"In each of four cities there was a poll last year and a poll this year. In the figure each point shows the two results of one city, and the rectangle around it holds all the pairs that the true percents of the two years can have, with the margin of error taken into account. The line $y = x$ is drawn too. Write in alphabetical order the letters of the cities where, given the margins, {ask[1]}.",
             ls(good), [w(ls(naive) if naive != good else ls(non), "margin-ignored" if naive != good else "opposite", "Тэгш өнцөгтийн бүх цэгийг харах ёстой, зөвхөн голын цэгийг биш.", "Look at all the points of a rectangle, not only at its centre."), w(ls(non), "opposite", "Эдгээр тэгш өнцөгтийн байрлал $y = x$ шулуунтай харьцуулахад асуусан нөхцөлд таарахгүй.", "The position of these rectangles against the line $y = x$ does not fit what is asked."),
                        w(ls("ABCD"), "all-cities", "Тэгш өнцөгт бүр $y = x$ шулууны аль талд байгааг тус тусад нь шалгаарай.", "Check for each rectangle on which side of the line $y = x$ it is."), w(ls(sorted(good + non[:1])), "one-too-many", f"${non[0]}$ хотын тэгш өнцөгтийг дахин шалгаарай.", f"Check the rectangle of city ${non[0]}$ again.")],
             (f"$y = x$ шулууны дээр байгаа цэгт энэ жилийн хувь их, доор нь бага. Шулуунаас бүтнээрээ дээр: {ls([k for k in c if st[k] == 'rise']) if 'rise' in st.values() else 'байхгүй'}. Бүтнээрээ доор: {ls([k for k in c if st[k] == 'fall']) if 'fall' in st.values() else 'байхгүй'}. Шулуун огтолсон: {ls([k for k in c if st[k] == 'open']) if 'open' in st.values() else 'байхгүй'}, энд хоёр тохиолдол хоёулаа боломжтой.",
              f"Above the line $y = x$ the percent of this year is greater, below it is smaller. Wholly above the line: {ls([k for k in c if st[k] == 'rise']) if 'rise' in st.values() else 'none'}. Wholly below: {ls([k for k in c if st[k] == 'fall']) if 'fall' in st.values() else 'none'}. Cut by the line: {ls([k for k in c if st[k] == 'open']) if 'open' in st.values() else 'none'}, where both cases are possible."),
             ("$y = x$ шулууны дээд талын цэгт аль жилийн хувь их вэ?", "In which year is the percent greater at a point above the line $y = x$?"), [f"{'Gt' if st[k] == 'rise' else 'Lt'}({y}-5, {x}+5)" if st[k] == "rise" else f"Lt({y}+5, {x}-5)" if st[k] == "fall" else f"Lt(Abs({y}-{x}), 10)" for k, (x, y) in c.items()], fig=fig)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдааг ол, холимог бодлого", "Find the mistake and mixed problems"),
         ("Тоо зөв байсан ч дүгнэлт буруу байж болно. Томьёо, нэгж, хязгаарыг шалгана.", "The numbers can be right and the conclusion wrong. Check the formula, the units and the margin."),
         ("Бодолтын алдааг олж, хэд хэдэн санааг нэгтгэсэн бодлого бодох.", "Find a mistake in a solution and solve problems that join several ideas."),
         ("Алхам бүрийн ард юу хэлж байгааг өгүүлбэрээр өөртөө тайлбарлаарай.", "Say to yourself in a sentence what each step claims."))


@H.kind("find-the-mistake", 2, [(100, 5000), (400, 12000), (625, 20000)])
def _(m, N):
    e = moe(m) / 100
    ans = e * N
    assert ans.q == 1
    return P(f"${big(N)}$ хэсгийн ачаанаас санамсаргүй авсан ${m}$ хэсэгт нэг ч гологдол гарсангүй. Дорж: «$\\hat{{p}} = 0$ тул $2\\sqrt{{\\frac{{\\hat{{p}}(1 - \\hat{{p}})}}{{{m}}}}} = 0$, алдаа байхгүй, иймд бүх ачаанд гологдол алга» гэжээ. Энэ томьёо $\\hat{{p}} = 0$ үед ажиллахгүй. Хурдан дүрэм $\\frac{{1}}{{\\sqrt{{n}}}}$-аар ачаанд хамгийн олондоо хэдэн гологдол байж болох вэ?",
             f"No fault was found in ${m}$ parts taken at random from a load of ${big(N)}$ parts. Dorj says: “$\\hat{{p}} = 0$, so $2\\sqrt{{\\frac{{\\hat{{p}}(1 - \\hat{{p}})}}{{{m}}}}} = 0$. There is no error, so the whole load has no faulty part.” This formula does not work for $\\hat{{p}} = 0$. By the quick rule $\\frac{{1}}{{\\sqrt{{n}}}}$, at most how many faulty parts can the load have?",
             n(ans), [w(0, "no-margin", "Энэ бол Доржийн хариу. Түүвэрт гологдол байхгүй нь ачаанд байхгүй гэсэн үг биш.", "That is Dorj's answer. No fault in the sample does not mean no fault in the load."), w(Q(N, m), "divided-by-n", f"Квадрат язгуур авалгүй {W(m, 'dat')} хуваажээ.", f"The number was divided by ${m}$ without taking the square root."),
                      w(e * m, "sample-for-load", "Хувийг ачаанд биш, түүвэрт хэрэглэжээ.", "The percent was used on the sample, not on the load."), w(N - m, "all-others", "Энэ бол шалгаагүй бүх хэсгийн тоо.", "That is the number of all the parts that were not checked.")],
             (f"Хурдан дүрмээр хязгаар $\\frac{{1}}{{\\sqrt{{{m}}}}} = {nm(e)}$. Гологдлын хэсэг $0$-ээс ${nm(e)}$ хүртэл байж болно. Хамгийн олондоо ${nm(e)} \\cdot {big(N)} = {ans}$ хэсэг.",
              f"By the quick rule the margin is $\\frac{{1}}{{\\sqrt{{{m}}}}} = {nm(e)}$. The share of faulty parts can be from $0$ to ${nm(e)}$. That is at most ${nm(e)} \\cdot {big(N)} = {ans}$ parts."),
             ("Гологдлын хэсгийн дээд захыг олоод, ачааны хэмжээгээр үржүүлээрэй.", "Find the upper end for the share of faulty parts and multiply by the size of the load."), [f"Eq({N}/sqrt({m}), {ans})"])


BADL = [
    dict(q=("Саван дахь шингэний хэмжээ хэвийн тархалттай, дундаж нь $500$ мл, стандарт хазайлт нь $4$ мл. $1000$ савны ойролцоогоор хэд нь $492$ мл-ээс бага шингэнтэй вэ?", "The amounts in bottles are normal with mean $500$ ml and standard deviation $4$ ml. About how many of $1000$ bottles hold less than $492$ ml?"),
         L=[("$z = \\frac{492 - 500}{4} = -2$",) * 2, ("$2\\sigma$ зурвасын гадна $100 - 95 = 5$ хувь", "Outside $2\\sigma$: $100 - 95 = 5$ percent"), ("$492$-оос бага нь $5$ хувь", "Less than $492$: $5$ percent"), ("$0.05 \\cdot 1000 = 50$ сав", "$0.05 \\cdot 1000 = 50$ bottles")], a=3, v=25, mis=50, other=(160, 950),
         why=("$5$ хувь нь хоёр сүүлд хуваагдах тул $492$-оос бага нь $2.5$ хувь. $0.025 \\cdot 1000 = 25$.", "The $5$ percent are split between two tails, so only $2.5$ percent are less than $492$. $0.025 \\cdot 1000 = 25$."), chk=["Eq(Rational(100-95,2)*1000/100, 25)", "Eq(Rational(492-500,4), -2)"]),
    dict(q=("Модны өндөр хэвийн тархалттай, дундаж нь $12$ м, стандарт хазайлт нь $2$ м. $200$ модны ойролцоогоор хэд нь $10$ м-ээс $16$ м хүртэл өндөр вэ?", "The heights of trees are normal with mean $12$ m and standard deviation $2$ m. About how many of $200$ trees are from $10$ m to $16$ m tall?"),
         L=[("$10$ нь $z = -1$, $16$ нь $z = 2$", "$10$ is $z = -1$, $16$ is $z = 2$"), ("$10$-аас дундаж хүртэл $68 : 2 = 34$ хувь", "From $10$ to the mean: $68 : 2 = 34$ percent"), ("Дунджаас $16$ хүртэл $95 : 2 = 47.5$ хувь", "From the mean to $16$: $95 : 2 = 47.5$ percent"), ("Нийт $47.5 - 34 = 13.5$ хувь", "Together $47.5 - 34 = 13.5$ percent"), ("$0.135 \\cdot 200 = 27$ мод", "$0.135 \\cdot 200 = 27$ trees")], a=4, v=163, mis=27, other=(190, 136),
         why=("$10$ ба $16$ дунджийн хоёр талд байгаа тул хувиудыг нэмнэ: $34 + 47.5 = 81.5$. $0.815 \\cdot 200 = 163$.", "$10$ and $16$ are on the two sides of the mean, so the percents are added: $34 + 47.5 = 81.5$. $0.815 \\cdot 200 = 163$."), chk=["Eq((Rational(68,2)+Rational(95,2))*200/100, 163)", "Eq(Rational(16-12,2), 2)"]),
    dict(q=("Онооны дундаж $70$, стандарт хазайлт $8$. Номингийн $z$ утга $-1.5$. Түүний оноог ол.", "The marks have mean $70$ and standard deviation $8$. Nomin's $z$-score is $-1.5$. Find her mark."),
         L=[("$z = \\frac{x - 70}{8} = -1.5$",) * 2, ("$x = 70 + 1.5 \\cdot 8$",) * 2, ("$x = 70 + 12 = 82$",) * 2], a=2, v=58, mis=82, other=(68, 59),
         why=("$z$ сөрөг тул оноо дунджаас доош байна: $x = 70 - 1.5 \\cdot 8 = 58$.", "$z$ is negative, so the mark is below the mean: $x = 70 - 1.5 \\cdot 8 = 58$."), chk=["Eq(Rational(58-70,8), Rational(-3,2))"]),
]


@H.kind("find-the-mistake", 1, [(0,), (1,), (2,)])
def _(i):
    d = BADL[i]
    t = lambda k, h: table(h, [(f"${j + 1}$", r[k]) for j, r in enumerate(d["L"])])
    a, v, last = d["a"], d["v"], len(d["L"])
    return P(f"Бодлого: «{d['q'][0]}» Хүснэгтэд Батын бодолтыг бичив. Анхны алдаатай мөрийн дугаар ба зөв эцсийн хариуг хос болгон бичээрэй.{t(0, ('Мөр', 'Бодолт'))}",
             f"Problem: “{d['q'][1]}” The table shows Bat's solution. Write the number of the first wrong line and the correct final answer as a pair.{t(1, ('Line', 'Working'))}",
             pr(a, v), [w(pr(a, d["mis"]), "mistake-kept", "Мөрийн дугаар зөв, харин эцсийн хариу Батынхаар үлджээ.", "The line is right, but the final answer is still Bat's."), w(pr(last, v), "last-line", f"Эцсийн хариу зөв, харин алдаа ${last}$ дугаартай мөрөөс өмнө гарсан.", f"The final answer is right, but the mistake was made before line ${last}$."),
                        w(pr(a, d["other"][0]), "corrected-wrongly", "Мөрийн дугаар зөв. Тэр мөрийг засаад цааш дахин бодоорой.", "The line is right. Correct it and work on from there again."), w(pr(1, v), "first-line", "Эцсийн хариу зөв, харин эхний мөрд алдаа алга.", "The final answer is right, but there is no mistake in the first line.")],
             (f"${a}$ дугаартай мөр буруу. {d['why'][0]}", f"Line ${a}$ is wrong. {d['why'][1]}"),
             ("Мөр бүрийг өмнөх мөрөөс нь үнэхээр гарч байгаа эсэхийг шалгаарай.", "Check for each line whether it really follows from the line before."), d["chk"])


UNITF = [
    ("$x$", ["x = (\\mu + z)\\sigma", "x = \\mu + \\frac{z}{\\sigma}", "x = \\mu + z\\sigma", "x = \\mu\\sigma + z"], ["(u+z)*s", "u+z/s", "u+z*s", "u*s+z"], 3),
    ("$\\sigma$", ["\\sigma = \\frac{z}{x - \\mu}", "\\sigma = \\frac{x - \\mu}{z}", "\\sigma = z(x - \\mu)^2", "\\sigma = \\frac{x\\mu}{z}"], ["z/(x-u)", "(x-u)/z", "z*(x-u)**2", "x*u/z"], 2),
    ("$\\mu$", ["\\mu = \\frac{x - z}{\\sigma}", "\\mu = x\\sigma - z", "\\mu = \\frac{x}{\\sigma} - z", "\\mu = x - z\\sigma"], ["(x-z)/s", "x*s-z", "x/s-z", "x-z*s"], 4),
]


@H.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    v, fs, ex, a = UNITF[i]
    x, u, s, z = sp.symbols("x u s z", positive=True)
    for j, e in enumerate(ex):  # lengths scale together, z stays
        g = sp.sympify(e, locals=dict(x=x, u=u, s=s, z=z))
        ok = sp.simplify(g.subs({x: 2 * x, u: 2 * u, s: 2 * s}, simultaneous=True) - 2 * g) == 0
        assert ok == (j + 1 == a)
    t = lambda h: table(h, [(f"${j + 1}$", f"${f}$") for j, f in enumerate(fs)])
    val = {0: "x = \\mu + z\\sigma", 1: "\\sigma = \\frac{x - \\mu}{z}", 2: "\\mu = x - z\\sigma"}[i]
    sub = [e.replace("x", "X").replace("u", "U").replace("s", "S") for e in ex]
    num = lambda e, c: e.replace("x", f"({13*c})").replace("u", f"({7*c})").replace("s", f"({3*c})").replace("z", "2")
    return P(f"Өндөр $x$, дундаж $\\mu$, стандарт хазайлт $\\sigma$ бүгд сантиметрээр, $z$ утга нэгжгүй. Дөрвөн сурагч {v}-г олох томьёо бичжээ. Хариу нь сантиметрээр гарч чадах ганц томьёоны дугаарыг бичээрэй.{t(('Дугаар', 'Томьёо'))}",
             f"The height $x$, the mean $\\mu$ and the standard deviation $\\sigma$ are all in centimetres, and the $z$-score has no unit. Four pupils wrote formulas for {v}. Write the number of the only formula whose result can be in centimetres.{t(('Number', 'Formula'))}",
             n(a), [w(j, "units-do-not-fit", f"Энэ томьёоны хэсэг бүрийн нэгжийг бичээрэй. Нэгжтэй ба нэгжгүй тоог нэмсэн, эсвэл хариу нь сантиметр биш гарсан байна.", "Write the unit of each part of this formula. Either numbers with and without a unit are added, or the result is not in centimetres.") for j in range(1, 5) if j != a],
             (f"$z\\sigma$ сантиметртэй, $\\frac{{x - \\mu}}{{z}}$ мөн сантиметртэй. Сантиметрийг зөвхөн сантиметртэй нэмж, хасна. Зөвхөн ${a}$ дугаартай томьёо энэ шаардлагыг хангаж, хариу нь сантиметрээр гарна: ${val}$. Энэ нь $z = \\frac{{x - \\mu}}{{\\sigma}}$-аас гарна.",
              f"$z\\sigma$ is in centimetres, and so is $\\frac{{x - \\mu}}{{z}}$. Centimetres can be added to or subtracted from centimetres only. Only formula ${a}$ obeys this and has a result in centimetres: ${val}$. It follows from $z = \\frac{{x - \\mu}}{{\\sigma}}$."),
             ("Томьёоны хэсэг бүрийн нэгжийг бичээрэй.", "Write the unit of every part of the formula."),
             [f"{'Eq' if j + 1 == a else 'Ne'}({num(e, 2)}, 2*({num(e, 1)}))" for j, e in enumerate(ex)])


MARG = [(400, 12, 2, 14, "gt", 16, 1), (100, 170, 8, (170, 178), "mid", 34, 1), (625, 500, 5, 495, "lt", 16, -1)]


@H.kind("multi-step", 3, [(0,), (1,), (2,)])
def _(i):
    m, mu, s, c, k, p, side = MARG[i]
    e = moe(m)
    bound = p + side * e
    ans = bound * m / 100
    assert ans.q == 1
    what = {"gt": ("Модны өндөр $\\mu = 12$ м, $\\sigma = 2$ м хэвийн тархалттай гэж үзэв. Шалгахын тулд санамсаргүй $400$ мод хэмжинэ. {} Загварын хувь түүврийн $\\hat{{p}}$-ээс хязгаараас илүү зөрөөгүй бол загварт эргэлзэхгүй. Загварт эргэлзэхгүй байх үед $14$ м-ээс өндөр мод хамгийн олондоо хэд байж болох вэ?",
                    "Tree heights are taken to be normal with $\\mu = 12$ m and $\\sigma = 2$ m. To check this, $400$ trees are measured at random. {} The model is not doubted if its percent differs from $\\hat{{p}}$ of the sample by no more than the margin. What is the greatest possible number of trees taller than $14$ m when the model is not doubted?"),
            "mid": ("Сурагчдын өндөр $\\mu = 170$ см, $\\sigma = 8$ см хэвийн тархалттай гэж үзэв. Шалгахын тулд санамсаргүй $100$ сурагч хэмжинэ. {} Загварын хувь түүврийн $\\hat{{p}}$-ээс хязгаараас илүү зөрөөгүй бол загварт эргэлзэхгүй. Загварт эргэлзэхгүй байх үед $170$ см-ээс $178$ см хүртэл өндөртэй сурагч хамгийн олондоо хэд байж болох вэ?",
                    "The heights of pupils are taken to be normal with $\\mu = 170$ cm and $\\sigma = 8$ cm. To check this, $100$ pupils are measured at random. {} The model is not doubted if its percent differs from $\\hat{{p}}$ of the sample by no more than the margin. What is the greatest possible number of pupils from $170$ cm to $178$ cm tall when the model is not doubted?"),
            "lt": ("Саван дахь шингэний хэмжээ $\\mu = 500$ мл, $\\sigma = 5$ мл хэвийн тархалттай гэж үзэв. Шалгахын тулд санамсаргүй $625$ сав хэмжинэ. {} Загварын хувь түүврийн $\\hat{{p}}$-ээс хязгаараас илүү зөрөөгүй бол загварт эргэлзэхгүй. Загварт эргэлзэхгүй байх үед $495$ мл-ээс бага шингэнтэй сав хамгийн цөөндөө хэд байж болох вэ?",
                   "The amounts in bottles are taken to be normal with $\\mu = 500$ ml and $\\sigma = 5$ ml. To check this, $625$ bottles are measured at random. {} The model is not doubted if its percent differs from $\\hat{{p}}$ of the sample by no more than the margin. What is the least possible number of bottles with less than $495$ ml when the model is not doubted?")}[k]
    mid = (f"{R68[0]} {MOE[0]}", f"{R68[1]} {MOE[1]}")
    half = ("$\\frac{100 - 68}{2} = 16$", "$\\frac{68}{2} = 34$")[k == "mid"]
    return P(what[0].format(mid[0]), what[1].format(mid[1]), n(ans),
             [w(Q(p * m, 100), "margin-left-out", "Энэ бол загварын яг таамагласан тоо. Алдааны хязгаарыг тооцоогүй байна.", "That is exactly the number that the model predicts. The margin was not used."), w((p - side * e) * m / 100, "other-end", "Завсрын нөгөө захыг авчээ.", "The other end of the interval was taken."),
              w((Q(32 if k != "mid" else 68) + side * e) * m / 100, "not-halved", "Загварын хувийг хагаслаагүй байна. Нэг талыг л асуусан.", "The percent of the model was not halved. Only one side is asked."), w(bound, "percent-for-count", "Энэ бол хувь. Тоо ширхэг болгоно.", "That is a percent. Turn it into a count.")],
             (f"Загварын хувь {half}. Хязгаар $\\frac{{1}}{{\\sqrt{{{m}}}}} = {nm(e / 100)}$ буюу ${nm(e)}$ пункт. Зах нь ${p} {'+' if side > 0 else '-'} {nm(e)} = {nm(bound)}$ хувь. ${nm(bound / 100)} \\cdot {m} = {ans}$.",
              f"The percent of the model is {half}. The margin is $\\frac{{1}}{{\\sqrt{{{m}}}}} = {nm(e / 100)}$, or ${nm(e)}$ points. The end is ${p} {'+' if side > 0 else '-'} {nm(e)} = {nm(bound)}$ percent. ${nm(bound / 100)} \\cdot {m} = {ans}$."),
             ("Загвар хэдэн хувь таамаглаж байна вэ? Түүнийг тойрсон завсрыг бичээрэй.", "What percent does the model predict? Write the interval around it."), [f"Eq({m}*Rational({p},100) + ({side})*sqrt({m}), {ans})"])


@H.kind("modelling", 3, [(1200000, 1000, 4000, 400), (300000, 2000, 5000, 100), (1250000, 1000, 3000, 625)])
def _(f, a, b, m):
    assert Q(f, b - a) == m
    e = moe(m)
    t = lambda h: table(h, [("$A$", f"${big(f)}$", f"${big(a)}$"), ("$B$", "$0$", f"${big(b)}$")])
    un = lambda v: (f"${nm(v)}$ пункт", f"${nm(v)}$ points")
    return P(f"Хоёр компани санал асуулга явуулдаг, үнэ нь төгрөгөөр хүснэгтэд байна. {MOE[0]} Захиалагч алдааны хязгаарыг тогтооно. Хоёр компанийн үнэ ямар хязгаарт тэнцэх вэ? Хариуг пунктээр бичээрэй.{t(('Компани', 'Суурь үнэ', 'Нэг хүний үнэ'))}",
             f"Two companies make polls, and the table gives their prices in tugriks. {MOE[1]} The customer names the margin of error. For what margin do the two companies cost the same? Answer in percentage points.{t(('Company', 'Fixed price', 'Price for one person'))}",
             un(e), [(un(e * 2), "factor-two", (f"Энэ хязгаарт ${-(-m // 4)}$ хүн хэрэгтэй. Тэр үед $B$ хямд.", f"This margin needs ${-(-m // 4)}$ people, and then $B$ is cheaper.")), (un(e / 2), "factor-two", (f"Энэ хязгаарт ${4 * m}$ хүн хэрэгтэй. Тэр үед $A$ хямд.", f"This margin needs ${4 * m}$ people, and then $A$ is cheaper.")),
                     (un(m), "people-for-points", ("Энэ бол хүний тоо. Түүнээс хязгаарыг олох үлдсэн.", "That is the number of people. The margin is still to be found.")), (un(isqrt(m)), "root-only", ("Энэ бол хүний тооны квадрат язгуур. Хязгаар нь түүний урвуу.", "That is the square root of the number of people. The margin is its reciprocal."))],
             (f"$n$ хүнээс асуувал ${big(f)} + {big(a)}n = {big(b)}n$. ${big(b - a)}n = {big(f)}$, $n = {m}$. Хязгаар $\\frac{{1}}{{\\sqrt{{{m}}}}} = {nm(e / 100)}$, өөрөөр хэлбэл ${nm(e)}$ пункт. Үүнээс бага хязгаарт хүн олон хэрэгтэй тул $A$ хямд болно.",
              f"For $n$ people ${big(f)} + {big(a)}n = {big(b)}n$. ${big(b - a)}n = {big(f)}$, so $n = {m}$. The margin is $\\frac{{1}}{{\\sqrt{{{m}}}}} = {nm(e / 100)}$, that is ${nm(e)}$ points. A smaller margin needs more people, and then $A$ is cheaper."),
             ("Эхлээд ямар $n$-д үнэ тэнцэхийг олоорой.", "Find first for what $n$ the prices are equal."), [f"Eq({f} + {a}*{m}, {b}*{m})", f"Eq(100/sqrt({m}), {e})"])


@H.kind("figure", 2, [(2, 3, 21, 12, 2), (Q(3, 2), 2, 20, 18, Q(3, 2)), (2, Q(5, 2), 20, 12, 2)])
def _(p, a, L, mu, s):
    h = Q(p) * L / Q(a)
    z = (h - mu) / s
    assert h.q == 1 and z in (1, -2, 2)
    ans = share(int(z), None)
    k = float(Q(p) / Q(a))
    pts = {"a": (0, 0), "b": (4, 0), "c": (4, 4 * k), "d": (6.2, 0), "e": (14.2, 0), "f": (14.2, 8 * k), "t1": (2, -.7), "t2": (10.2, -.7), "t3": (5.0, 2 * k), "t4": (15, 4 * k)}
    fig = tuple(geo_fig(pts, [seg("a", "b"), seg("b", "c", color="accent"), seg("a", "c", dashed=True), seg("d", "e"), seg("e", "f", color="accent"), seg("d", "f", dashed=True), note("t1", nm(a) + u), note("t2", nm(L) + u), note("t3", nm(p) + u), note("t4", "?")], height=170) for u in (" м", " m"))
    return P(f"Ойн модны өндөр хэвийн тархалттай, дундаж нь ${mu}$ м, стандарт хазайлт нь ${nm(s)}$ м. Зурагт нар нэг өнцгөөр тусаж байхад босоо шон ба нэг модны сүүдрийг үзүүлэв: шонгийн өндөр ${nm(p)}$ м, сүүдэр ${nm(a)}$ м, модны сүүдэр ${L}$ м. {R6895[0]} Ойн модны ойролцоогоор хэдэн хувь нь энэ модноос өндөр вэ? Зураг масштабгүй.",
             f"The heights of the trees in a forest are normal with mean ${mu}$ m and standard deviation ${nm(s)}$ m. The figure shows the shadows of a vertical pole and of one tree at the same moment: the pole is ${nm(p)}$ m high with a shadow of ${nm(a)}$ m, and the shadow of the tree is ${L}$ m. {R6895[1]} About what percent of the trees in the forest are taller than this tree? The figure is not to scale.",
             pc(ans), [w(pc(100 - ans), "wrong-side", "Энэ бол энэ модноос намхан модны хувь.", "That is the percent of the trees that are shorter than this one."), w(pc(2 * ans if ans < 50 else 95), "both-tails" if ans < 50 else "band", *(("Зурвасын гаднах хувийг хоёр сүүлд хуваагаагүй байна.", "The percent outside the band was not split between the two tails.") if ans < 50 else ("Энэ бол $2\\sigma$ зурвас доторх хувь. $\\mu + 2\\sigma$-аас өндөр мод бас орно.", "That is the percent inside the $2\\sigma$ band. The trees above $\\mu + 2\\sigma$ count too."))),
                       w(pc({1: Q(5, 2), 2: 16, -2: 84}[int(z)]), "wrong-z", f"Модны өндөр дунджаас яг ${abs(int(z))}\\sigma$ зайд байна.", f"The height of the tree is exactly ${abs(int(z))}\\sigma$ from the mean.")],
             (f"Нарны туяа параллель тул гурвалжнууд төстэй: ${F('h', L)} = {F(nm(p), nm(a))}$, $h = {h}$ м. $z = {F(f'{h} - {mu}', nm(s))} = {nm(z)}$. " + {1: "$1\\sigma$ зурвасын гадна $32$ хувь, дээд талд нь $16$ хувь.", 2: "$2\\sigma$ зурвасын гадна $5$ хувь, дээд талд нь $2.5$ хувь.", -2: "$z = -2$-оос доош $2.5$ хувь тул дээш $100 - 2.5 = 97.5$ хувь."}[int(z)],
              f"The rays of the sun are parallel, so the triangles are similar: ${F('h', L)} = {F(nm(p), nm(a))}$ and $h = {h}$ m. $z = {F(f'{h} - {mu}', nm(s))} = {nm(z)}$. " + {1: "Outside the $1\\sigma$ band there are $32$ percent, above it $16$ percent.", 2: "Outside the $2\\sigma$ band there are $5$ percent, above it $2.5$ percent.", -2: "Below $z = -2$ there are $2.5$ percent, so above it there are $100 - 2.5 = 97.5$ percent."}[int(z)]),
             ("Төстэй гурвалжнаар модны өндрийг олоод, $z$ утгыг нь тооцоорой.", "Find the height of the tree from similar triangles, then its $z$-score."), [f"Eq({S_(p)}*{L}/{S_(a)}, {h})", f"Eq({mu} + {int(z)}*{S_(s)}, {h})"], fig=fig)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг нэг бодлогод холбоно.", "These problems join several ideas."),
         ("Статистикийн санааг тэгшитгэлийн систем, цуваа, хамгийн бага утгатай холбох.", "Join ideas of statistics with systems of equations, series and least values."),
         ("Үл мэдэгдэгчийг нэрлээд, мэдэж байгаа хэсэг бүрийг түүгээр илэрхийлээрэй.", "Name the unknown and write every known part in terms of it."))


@X.kind("multi-step", 3, [(52, 12), (55, 30), (65, 15)])
def _(a, b):
    s = Q(a - b, 100)
    p = Q(b, 100) / (1 - s)
    assert s + (1 - s) * p == Q(a, 100) and (100 * p).q == 1
    return P(f"Сурагчдаас «Та хичээл тасалж байсан уу?» гэж асуужээ. Сурагч бүр эргэгчийг нууцаар эргүүлнэ. Сум будсан секторт зогсоогүй бол үнэнээ хэлнэ. Сум будсан секторт зогсвол I бүлгийнхэн «тийм», II бүлгийнхэн «үгүй» гэж хэлнэ, хоёр бүлгийн эргэгч ижил. «Тийм» гэсэн хариулт I бүлэгт ${a}\\%$, II бүлэгт ${b}\\%$ байв. Секторын хэмжээ мэдэгдэхгүй, хоёр бүлэг хоёулаа том санамсаргүй түүвэр. Хичээл тасалж байсан сурагчид ойролцоогоор хэдэн хувь вэ?",
             f"Pupils were asked, “Have you ever skipped a lesson?” Each pupil spins a spinner in secret. If the arrow does not stop on the painted sector, the pupil tells the truth. If it does, the rule is to say “yes” in group I and to say “no” in group II, with the same kind of spinner. ${a}\\%$ of group I and ${b}\\%$ of group II answered “yes”. The size of the sector is not known, and both groups are large random samples. About what percent of the pupils have skipped a lesson?",
             pc(100 * p), [w(pc(100 * s), "sector-for-share", "Энэ бол будсан секторын хувь.", "That is the percent of the painted sector."), w(pc(Q(a + b, 2)), "averaged", "Хоёр хувийн дундаж нь эргэгчийн нөлөөг арилгахгүй.", "The mean of the two percents does not remove the effect of the spinner."), w(pc(b), "raw-answer", "II бүлэгт зарим хүн эргэгчээс болж «үгүй» гэсэн тул жинхэнэ хувь үүнээс их.", "In group II some said “no” because of the spinner, so the real percent is greater."),
                           w(pc(a), "raw-answer", "I бүлэгт зарим хүн эргэгчээс болж «тийм» гэсэн.", "In group I some said “yes” because of the spinner.")],
             (f"Секторын хэсгийг $s$, асуусан хувийг бутархайгаар $p$ гэе. $s + (1 - s)p = {nm(Q(a, 100))}$, $(1 - s)p = {nm(Q(b, 100))}$. Хасвал $s = {nm(s)}$. Иймд ${nm(1 - s)}p = {nm(Q(b, 100))}$, $p = {nm(p)}$ буюу {pc(100 * p)}.",
              f"Let $s$ be the share of the sector and $p$ the share that we look for. $s + (1 - s)p = {nm(Q(a, 100))}$ and $(1 - s)p = {nm(Q(b, 100))}$. Subtracting gives $s = {nm(s)}$. Then ${nm(1 - s)}p = {nm(Q(b, 100))}$ and $p = {nm(p)}$, that is {pc(100 * p)}."),
             ("Хоёр бүлгийн «тийм»-ийг секторын хэмжээ ба жинхэнэ хувиар илэрхийлээд хасаарай.", "Write the “yes” of both groups with the size of the sector and the true share, then subtract."), [f"Eq({S_(s)} + (1-{S_(s)})*{S_(p)}, Rational({a},100))", f"Eq((1-{S_(s)})*{S_(p)}, Rational({b},100))"])


@X.kind("multi-step", 3, [(1600,), (400,), (2500,)])
def _(N):
    best = min(range(1, N), key=lambda a: Q(1, a) + Q(1, N - a))
    M = Q(200, isqrt(N))
    assert best == N // 2 and Q(1, best) * 2 == (M / 100) ** 2
    un = lambda v: (v if isinstance(v, tuple) else (f"${nm(v)}$ пункт", f"${nm(v)}$ points"))
    q = N // 4
    return P(f"$A$, $B$ хоёр хотын дэмжлэгийн зөрүүг үнэлэхийн тулд $A$-аас $a$, $B$-ээс $b$ хүнийг санамсаргүй авна, $a + b = {N}$. Зөрүүний алдааны хязгаар $\\sqrt{{\\frac{{1}}{{a}} + \\frac{{1}}{{b}}}}$. Энэ хязгаар хамгийн багадаа хэдэн пункт байж болох вэ?",
             f"To estimate the difference in support between two cities $A$ and $B$, $a$ people are taken at random from $A$ and $b$ from $B$, with $a + b = {N}$. The margin of error of the difference is $\\sqrt{{\\frac{{1}}{{a}} + \\frac{{1}}{{b}}}}$. What is the least that this margin can be, in percentage points?",
             un(M), [(un(M / 2), "one-sample", (f"Энэ бол ${N}$ хүнийг нэг хотоос авсан хязгаар. Хоёр хотын зөрүүг хэмжихэд илүү их.", f"That is the margin for ${N}$ people from one city. For a difference of two cities it is larger.")), (un(2 * M), "margins-added", ("Хоёр хотын хязгаарын нийлбэрээс ч их байна. Өгсөн томьёонд $a = b$ гэж орлуулж үзээрэй.", "This is even more than the sum of the two separate margins. Put $a = b$ into the given formula.")),
                     (un(M * M / 100), "root-not-taken", ("Язгуур аваагүй байна. Энэ бол язгуур доорх тоо, хувиар.", "The root was not taken. This is the number under the root, in percent.")), (un(Q(100 * 4, N) * 4), "other-step", ("Томьёонд $a = b$ гэж орлуулаад язгуурыг бодоорой.", "Put $a = b$ into the formula and take the root."))],
             (f"$\\frac{{1}}{{a}} + \\frac{{1}}{{b}} = \\frac{{a + b}}{{ab}} = \\frac{{{N}}}{{ab}}$ тул $ab$ хамгийн их байх ёстой. $a = {N//2} + t$, $b = {N//2} - t$ гэвэл $ab = {N//2}^2 - t^2$, $t = 0$ үед хамгийн их. Хязгаар $\\sqrt{{\\frac{{2}}{{{N//2}}}}} = \\frac{{2}}{{{isqrt(N)}}} = {nm(M / 100)}$ буюу ${nm(M)}$ пункт.",
              f"$\\frac{{1}}{{a}} + \\frac{{1}}{{b}} = \\frac{{a + b}}{{ab}} = \\frac{{{N}}}{{ab}}$, so $ab$ must be as large as possible. With $a = {N//2} + t$ and $b = {N//2} - t$ we have $ab = {N//2}^2 - t^2$, which is greatest for $t = 0$. The margin is $\\sqrt{{\\frac{{2}}{{{N//2}}}}} = \\frac{{2}}{{{isqrt(N)}}} = {nm(M / 100)}$, or ${nm(M)}$ points."),
             ("Язгуур доорх нийлбэрийг нэг бутархай болгоорой.", "Write the sum under the root as one fraction."), [f"Eq(sqrt(Rational(1,{N//2}) + Rational(1,{N//2})), {S_(M / 100)})", f"Gt(Rational(1,{q}) + Rational(1,{N-q}), {S_((M / 100) ** 2)})"])


COIN = [
    (2, 1, 1, "Шударга зоосыг $2$ удаа шиднэ. Хоёр удаа хоёуланд нь сүлдтэй буувал «оносон», хоёуланд нь тоотой буувал тооцохгүй, бүгдийг дахин шиднэ. Бусад үед «алдсан».", "A fair coin is tossed $2$ times. Two heads mean “hit”. Two tails do not count, and all the tosses are repeated. Anything else means “miss”."),
    (3, 1, 1, "Шударга зоосыг $3$ удаа шиднэ. Гурван удаа бүгд сүлдтэй буувал «оносон», бүгд тоотой буувал тооцохгүй, бүгдийг дахин шиднэ. Бусад үед «алдсан».", "A fair coin is tossed $3$ times. Three heads mean “hit”. Three tails do not count, and all the tosses are repeated. Anything else means “miss”."),
    (3, 3, 3, "Шударга зоосыг $3$ удаа шиднэ. Яг нэг удаа сүлдтэй буувал «оносон», яг хоёр удаа сүлдтэй буувал тооцохгүй, бүгдийг дахин шиднэ. Бусад үед «алдсан».", "A fair coin is tossed $3$ times. Exactly one head means “hit”. Exactly two heads do not count, and all the tosses are repeated. Anything else means “miss”."),
]


@X.kind("multi-step", 3, [(0,), (1,), (2,)])
def _(i):
    k, h, r, mn, en = COIN[i]
    T = 2 ** k
    from itertools import product
    heads = [sum(o) for o in product((0, 1), repeat=k)]
    H_, R_ = [(2, 0), (3, 0), (1, 2)][i]
    assert heads.count(H_) == h and heads.count(R_) == r
    p = Q(h, T) / (1 - Q(r, T))
    assert abs(sum(h / T * (r / T) ** j for j in range(200)) - float(p)) < 1e-12
    return P(f"{mn} Дахин шидэхэд мөн энэ дүрмийг хэрэглэж, «оносон» эсвэл «алдсан» гарах хүртэл үргэлжлүүлнэ. Энэ загварчлал ямар магадлалтай үзэгдлийг орлох вэ? «Оносон» гарах магадлалыг хураагдахгүй бутархайгаар бичээрэй.",
             f"{en} The same rule is used after every repeat, until the result is “hit” or “miss”. For an event of what probability does this simulation stand? Write the probability of “hit” as a fraction in lowest terms.",
             f"${rat(p)}$", [w(f"${rat(Q(h, T))}$", "repeats-left-out", "Энэ бол эхний удаад шууд оносон магадлал. Дахин шидсэний дараа ч онож болно.", "That is the probability of a hit at once. A hit can also come after a repeat."), w(f"${rat(Q(h, T) + Q(r, T) * Q(h, T))}$", "one-repeat", "Зөвхөн нэг удаа дахин шидэхийг тооцжээ. Дахин шидэлт олон ч давтагдаж болно.", "Only one repeat was taken into account. There can be many."),
                             w(f"${rat(1 - p)}$", "complement", "Энэ бол «алдсан» гарах магадлал.", "That is the probability of “miss”."), w(f"${rat(Q(h + r, T))}$", "repeat-as-hit", "Дахин шидэхийг онсонд тооцжээ.", "The repeat was counted as a hit."), w("$\\frac{1}{2}$", "two-results", "Хоёр үр дүн байгаа ч магадлал нь тэнцүү биш.", "There are two results, but they are not equally likely.")],
             (f"Нэг удаад оносон магадлал ${rat(Q(h, T))}$, дахин шидэх магадлал ${rat(Q(r, T))}$. Нийт магадлал ${rat(Q(h, T))} + {rat(Q(r, T))} \\cdot {rat(Q(h, T))} + \\left({rat(Q(r, T))}\\right)^2 \\cdot {rat(Q(h, T))} + \\ldots$ гэсэн төгсгөлгүй геометр цуваа. Нийлбэр нь ${rat(Q(h, T))} : \\left(1 - {rat(Q(r, T))}\\right) = {rat(p)}$.",
              f"One round gives a hit with probability ${rat(Q(h, T))}$ and a repeat with probability ${rat(Q(r, T))}$. The total is the infinite geometric series ${rat(Q(h, T))} + {rat(Q(r, T))} \\cdot {rat(Q(h, T))} + \\left({rat(Q(r, T))}\\right)^2 \\cdot {rat(Q(h, T))} + \\ldots$. Its sum is ${rat(Q(h, T))} : \\left(1 - {rat(Q(r, T))}\\right) = {rat(p)}$."),
             ("Эхний удаа, хоёр дахь удаа, гурав дахь удаа оносон магадлалыг бичиж, дараалал үүсгээрэй.", "Write the probability of a hit in the first, the second, the third round and look at the sequence."), [f"Eq(Rational({h},{T})/(1-Rational({r},{T})), {S_(p)})", f"Eq({S_(p)}, Rational({h},{T}) + Rational({r},{T})*{S_(p)})"])


@X.kind("multi-step", 3, [(996, 1012, 4, 1000), (495, 505, 5, 495), (244, 248, 2, 242)])
def _(lo, hi, s, mu):
    a, b = Q(lo - mu, s), Q(hi - mu, s)
    k = Q(hi - lo, 2 * s)
    assert a.q == b.q == k.q == 1
    now, best = share(int(a), int(b)), share(-int(k), int(k))
    g = best - now
    Phi = lambda x: cdf(x, 0, 1)
    vals = [(Phi((hi - t / 10) / s) - Phi((lo - t / 10) / s), t / 10) for t in range(10 * lo - 100, 10 * hi + 100)]
    assert max(vals)[1] == (lo + hi) / 2
    un = lambda v: (f"${nm(v)}$ пункт", f"${nm(v)}$ points")
    side = lambda z: f"{nm(BAND[abs(z)])}"
    ex = f"{side(int(b))} - {side(int(a))}" if a > 0 else (f"{side(int(a))} + {side(int(b))}" if a < 0 else f"{side(int(b))}")
    return P(f"Машин уутанд гурил савлана. Уутны жин хэвийн тархалттай, дундаж нь ${mu}$ г, стандарт хазайлт нь ${s}$ г. ${lo}$ г-аас ${hi}$ г хүртэлх уутыг авна. Стандарт хазайлт хэвээр үлдэж, зөвхөн дунджийг өөрчилж болно. Дунджийг хамгийн сайн тохируулбал авах уутны хувь одоогийнхоос хэдэн пунктээр өсөх вэ? {E68[0]}",
             f"A machine fills bags with flour. The masses are normal with mean ${mu}$ g and standard deviation ${s}$ g. Bags from ${lo}$ g to ${hi}$ g are accepted. The standard deviation stays the same, and only the mean can be changed. If the mean is set in the best way, by how many percentage points does the percent of accepted bags rise? {E68[1]}",
             un(g), [(un(best), "best-not-gain", ("Энэ бол хамгийн сайн тохиргооны хувь. Одоогийнхыг хасаагүй байна.", "That is the percent for the best setting. The present one has not been subtracted.")), (un(now), "present-value", ("Энэ бол одоо авч байгаа уутны хувь.", "That is the percent accepted now.")),
                     (un(100 - now), "all-accepted", ("Бүх уут авагдана гэж үзжээ. Завсрын гадна үргэлж хэдэн хувь үлдэнэ.", "This supposes that every bag is accepted. Some percent always stays outside the interval.")), (un(Q(997, 10) - now), "wrong-band", (f"Завсрын зах дундаас ${nm(k)}\\sigma$ зайд байна, $3\\sigma$ биш.", f"The ends are ${nm(k)}\\sigma$ from the middle, not $3\\sigma$."))],
             (f"Одоо захууд $z = {a}$ ба $z = {b}$: ${ex}{'' if a == 0 else f' = {nm(now)}'}$ хувь. Хэвийн муруй дунджийн орчим хамгийн өндөр, тэгш хэмтэй тул дундаж завсрын дунд $\\frac{{{lo} + {hi}}}{{2}} = {(lo+hi)//2}$ г байхад хамгийн их хувь багтана. Тэгвэл зах бүр ${nm(k)}\\sigma$ зайд, ${best}$ хувь. Өсөлт ${best} - {nm(now)} = {nm(g)}$ пункт.",
              f"Now the ends are at $z = {a}$ and $z = {b}$: ${ex}{'' if a == 0 else f' = {nm(now)}'}$ percent. The normal curve is highest near the mean and symmetric, so the interval holds most when the mean is in its middle, $\\frac{{{lo} + {hi}}}{{2}} = {(lo+hi)//2}$ g. Then each end is ${nm(k)}\\sigma$ away and it holds ${best}$ percent. The gain is ${best} - {nm(now)} = {nm(g)}$ points."),
             ("Дундаж авах завсрын хаана байвал хамгийн олон уут багтах вэ?", "Where in the accepted interval should the mean be to hold the most bags?"), [f"Eq({S_(best)} - {S_(now)}, {S_(g)})", f"Eq(({hi}-{lo})/(2*{s}), {k})", f"Eq({mu} + ({a})*{s}, {lo})"])


PARTS = [A, B, C, D, E_, F_, G, H, X]
