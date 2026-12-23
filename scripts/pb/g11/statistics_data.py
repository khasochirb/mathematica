# -*- coding: utf-8 -*-
"""Grade 11 · Statistics and data.

Skill: describe data by a centre and a spread that suit it, measure distance
from the mean in standard deviations (z), and use the 68-95-99.7 rule both ways.
What goes wrong: the root taken before averaging or not at all, the sign of z
lost, a two-sided percent used for one tail, a percentile read as a mark,
raw counts or cropped pictures compared without asking what they are out of.
Can do it: goes from data to mean, SD and z, from a value to a percent and from
a percent back to a value, and says with numbers how a headline misleads.

The standard deviation is the population one (divide by n), as in the lesson.
Grades 7 and 9 already ask for plain means, medians, quartiles and outlier
fences; here those are only tools.
"""
import math

from bank_kit import WHY, F, P, Part, Q, S, W, big, plane, rat, table

UNIT, PREFIX = "statistics-and-data", "g11-st"
TITLE = ("Статистик ба өгөгдөл", "Statistics & Data")
BLURB = ("Дундаж ба медианыг жиших, тархалт ба стандарт хазайлт, $z$ утга, хэвийн тархалт, перцентиль, төөрөгдүүлэх тоо баримт.",
         "Mean against median, spread and standard deviation, z-scores, the normal model, percentiles and misleading statistics.")
MASTERY = {
    "skill": ("Өгөгдлийг төв ба тархалтаар нь дүрсэлж, дунджаас хэр зайтайг стандарт хазайлтаар хэмжиж, эмпирик дүрмийг хоёр чиглэлд хэрэглэнэ.",
              "Describe data by its centre and spread, measure distance from the mean in standard deviations, and use the empirical rule in both directions."),
    "mistakes": [
        ("Стандарт хазайлтыг олохдоо язгуур гаргахаа мартах эсвэл дундажлахаас өмнө гаргах.", "Forgetting the square root in the standard deviation, or taking it before averaging."),
        ("$z$ утгын тэмдгийг орхих эсвэл ялгаврыг урвуу хасах.", "Losing the sign of $z$, or subtracting the wrong way round."),
        ("Хоёр талын хувийг нэг сүүлийн хувь гэж авах.", "Using the percent for both tails as the percent for one tail."),
        ("Перцентилийг зөв хариулсан хувь гэж ойлгох.", "Reading a percentile as the percent of correct answers."),
        ("Тайрсан тэнхлэг, нийт тоо, хазайсан түүвэрт итгэх.", "Trusting a cropped axis, a raw count or a biased sample."),
    ],
    "canDo": ("Өгөгдлөөс дундаж, стандарт хазайлт, $z$ утгыг олж, хэвийн загвараар хувь ба утгыг хоёр чиглэлд бодож, төөрөгдүүлсэн дүгнэлтийг тоогоор няцаана.",
              "Find the mean, standard deviation and $z$ from data, work from value to percent and back in the normal model, and answer a misleading claim with numbers."),
}
WHY.update({
    "unsorted": ("Медианыг олохын өмнө тоонуудыг эрэмбэлэх хэрэгтэй.", "The numbers have to be put in order before the median is taken."),
    "sign-lost": ("Тэмдэг эсрэгээр гарсан байна. Утга дунджаас дээш үү, доош уу?", "The sign is the wrong way round. Is the value above or below the mean?"),
    "variance-not-sd": ("Энэ нь дисперс. Стандарт хазайлт нь түүний язгуур.", "That is the variance. The standard deviation is its square root."),
    "sum-not-average": ("Энэ нь хазайлтын квадратуудын нийлбэр. Утгын тоонд хуваагаагүй байна.", "That is the sum of the squared deviations. It was not divided by the number of values."),
    "absolute-average": ("Хазайлтуудын модулийг дундажлажээ. Стандарт хазайлтад квадратуудыг дундажлаад язгуур гаргана.", "The sizes of the deviations were averaged. For the standard deviation, average their squares and take the root."),
    "raw-difference": ("Энэ нь утга ба дунджийн ялгавар. Стандарт хазайлтад хуваах үлджээ.", "That is the difference from the mean. It still has to be divided by the standard deviation."),
    "both-tails": ("Энэ нь хоёр сүүлийг нийлүүлсэн хариу. Нэг сүүлд хагас нь ногдоно.", "That is for both tails together. One tail has half of it."),
    "not-halved": ("Дүрмийн хувь дунджийн хоёр талыг хамарна. Энд нэг талынх нь хэрэгтэй.", "The percent in the rule covers both sides of the mean. Only one side is needed here."),
    "complement": ("Энэ нь үлдсэн хэсгийн хувь.", "That is the percent of the other part."),
    "other-side": ("Дунджийн нөгөө тал руу явжээ.", "This goes to the other side of the mean."),
    "wrong-step": ("Стандарт хазайлтын тоог буруу авчээ.", "The wrong number of standard deviations was used."),
})
RULE = ("Хэвийн тархалтын $68\\%$ нь дунджаас $1\\sigma$, $95\\%$ нь $2\\sigma$, $99.7\\%$ нь $3\\sigma$ зайнд багтана.",
        "In a normal distribution $68\\%$ lies within $1\\sigma$ of the mean, $95\\%$ within $2\\sigma$ and $99.7\\%$ within $3\\sigma$.")
BY_N = ("Дисперсийг олохдоо утгын тоо $n$-д хуваана.", "For the variance divide by $n$, the number of values.")


# --- helpers ---------------------------------------------------------------
def q_(v):
    return Q(str(v)) if isinstance(v, float) else Q(v)


def n_(v):
    """A number as a decimal when it ends, as a fraction when it does not (inside $…$)."""
    v = q_(v)
    q = v.q
    for f in (2, 5):
        while q % f == 0:
            q //= f
    return big(v) if v.q == 1 else f"{float(v):.10g}" if q == 1 else rat(v)


def m(v):
    return f"${n_(v)}$"


def pc(v):
    return f"${n_(v)}\\%$"


def b_(v):
    return f"({n_(v)})" if q_(v) < 0 else n_(v)


def sep(xs):
    return ",\\ ".join(n_(x) for x in xs)


def pr(*v):
    return f"${sep(v)}$"


def let(c, v, pct=False):
    """A letter and a number: $A,\\ 5$."""
    return f"${c},\\ {n_(v)}{'\\%' if pct else ''}$"


def ms(mu, sd):
    return f"$\\mu = {n_(mu)},\\ \\sigma = {n_(sd)}$"


def lst(xs):
    return ", ".join(m(x) for x in xs)


def sig(k):
    return f"{n_(k)}\\sigma" if k != 1 else "\\sigma"


def mean(xs):
    return sum(map(q_, xs), Q(0)) / len(xs)


def med(xs):
    s, k = sorted(map(q_, xs)), len(xs)
    return s[k // 2] if k % 2 else (s[k // 2 - 1] + s[k // 2]) / 2


def var(xs):
    u = mean(xs)
    return sum((q_(x) - u) ** 2 for x in xs) / len(xs)


def root(v):
    r = Q(math.isqrt(int(v * 10000)), 100)
    assert r * r == v, ("not a square", v)
    return r


def mad(xs):
    u = mean(xs)
    return sum(abs(q_(x) - u) for x in xs) / len(xs)


def squares(xs):
    u = mean(xs)
    return " + ".join(n_((q_(x) - u) ** 2) for x in xs)


def mx(xs):
    return "((" + "+".join(f"({S(q_(x))})" for x in xs) + f")/{len(xs)})"


def vx(xs):
    """The population variance as sympy has to work it out."""
    u = mx(xs)
    return "((" + "+".join(f"({S(q_(x))}-{u})**2" for x in xs) + f")/{len(xs)})"


def eq(a, v):
    return f"Eq({a}, {S(q_(v))})"


def pull(c):
    return [v for v, k in sorted(c.items()) for _ in range(k)]


CUM = {-3: Q(15, 100), -2: Q(5, 2), -1: Q(16), 0: Q(50), 1: Q(84), 2: Q(195, 2), 3: Q(9985, 100)}
IN = {1: Q(68), 2: Q(95), 3: Q(997, 10)}


def zone(a, b):
    """Percent between a and b standard deviations; None is an open end."""
    return (Q(100) if b is None else CUM[b]) - (Q(0) if a is None else CUM[a])


def cx(z):
    """The percent below z, worked out from the rule itself."""
    if z is None:
        return "100"
    return "50" if z == 0 else f"(50{'+' if z > 0 else '-'}{S(IN[abs(z)])}/2)"


def zx(a, b):
    return f"({cx(b)}-{'0' if a is None else cx(a)})"


def z_(x, mu, sd):
    return (q_(x) - q_(mu)) / q_(sd)


def zw(x, mu, sd):
    return f"\\frac{{{n_(x)} - {b_(mu)}}}{{{n_(sd)}}} = {n_(z_(x, mu, sd))}"


def zc(x, mu, sd, v):
    return eq(f"(({S(q_(x))})-({S(q_(mu))}))/({S(q_(sd))})", v)


def ord_(p):
    """84 дэх, 97.5 дахь: the ordinal follows the last number that is read."""
    return f"${n_(p)}$ {'дэх' if n_(p)[-1] in '49' else 'дахь'}"


def bell(mu, sd, shade=None, dashed=(), others=(), xl=("Утга", "Value"), x=None, step=None):
    """A normal curve over an axis in steps of one SD; shade=(a, b) on that axis, None for an open end."""
    lo, hi = map(float, x or (mu - 4 * sd, mu + 4 * sd))
    curves = [(float(mu), float(sd)), *((float(u), float(s)) for u, s in others)]
    top = min(s for _, s in curves)

    def line(u, s, a, b, n=120):
        t = [a + (b - a) * i / n for i in range(n + 1)]
        return [(round(v, 4), round(1 + top / s * math.exp(-((v - u) / s) ** 2 / 2), 4)) for v in t]
    kw = {}
    if shade:
        a, b = lo if shade[0] is None else float(shade[0]), hi if shade[1] is None else float(shade[1])
        kw["regions"] = [[(a, 1), *line(*curves[0], a, b, 60), (b, 1)]]
    if others:
        kw["points"] = [(u, round(1 + top / s, 4), c) for (u, s), c in zip(curves, "AB")]
    if dashed:
        kw["verticals"] = [dict(x=float(v), dashed=True) for v in dashed]
    return tuple(plane(x=(lo, hi), y=(1, 2.2), data=True, xStep=float(step or sd), yStep=100, xLabel=xl[k], paths=[line(u, s, lo, hi) for u, s in curves], **kw) for k in (0, 1))


def dots(c, x, xl, xStep=1):
    pts = [(v, i) for v, k in c.items() for i in range(1, k + 1)]
    return tuple(plane(x=x, y=(0, max(c.values()) + 1), points=pts, data=True, xStep=xStep, yStep=1, xLabel=xl[k], yLabel=("Сурагчийн тоо", "Pupils")[k]) for k in (0, 1))


def rects(rs, x, y, xStep, yStep, xl, yl):
    """Bars given as (left, right, height), standing on the bottom of the frame."""
    r = [[(a, y[0]), (a, h), (b, h), (b, y[0])] for a, b, h in rs]
    return tuple(plane(x=x, y=y, regions=r, paths=r, data=True, xStep=xStep, yStep=yStep, xLabel=xl[k], yLabel=yl[k]) for k in (0, 1))


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Дундаж ба медиан", "Mean and median"),
         ("Дундаж бүх утгыг тооцдог. Медиан нь эрэмбэлсэн өгөгдлийн дундах утга.", "The mean uses every value. The median is the middle of the ordered data."),
         ("Дундаж, медианыг олж, хоорондох ялгааг нь тайлбарлах.", "Find the mean and the median and explain the difference between them."),
         ("Нийлбэр нь дундаж ба утгын тооны үржвэр. Онцгой утга дунджийг өөр рүүгээ татна.", "The total is the mean times the number of values. An extreme value pulls the mean towards itself."))


@A.kind("direct", 1, [([42, 35, 60, 38, 45, 50],), ([-8, -3, -12, 1, -5, -9],), ([2.5, 4, 1.5, 3, 9],)])
def _(xs):
    u, d, k, s = mean(xs), med(xs), len(xs), sorted(xs)
    raw = q_(xs[k // 2]) if k % 2 else (q_(xs[k // 2 - 1]) + q_(xs[k // 2])) / 2
    mid = n_(d) if k % 2 else f"\\frac{{{n_(s[k // 2 - 1])} + {b_(s[k // 2])}}}{{2}} = {n_(d)}"
    return P(f"{lst(xs)} гэсэн өгөгдлийн дундаж, медианыг энэ дарааллаар бичээрэй.", f"Find the mean and the median of {lst(xs)}. Write them in this order.",
             pr(u, d), [(pr(u, raw), "unsorted"), (pr(u, u), "mean-median-mixed", ("Медиан дундажтай тэнцүү байх албагүй. Дундах утгыг тусад нь олоорой.", "The median need not equal the mean. Find the middle separately.")), (pr((q_(s[0]) + q_(s[-1])) / 2, d), "midrange", ("Дундаж нь захын хоёр утгын дундаж биш. Бүх утгыг нэмнэ.", "The mean is not halfway between the two end values. Add all the values."))],
             (f"Нийлбэр ${n_(u * k)}$, утгын тоо ${k}$, дундаж ${n_(u)}$. Эрэмбэлбэл ${sep(s)}$, медиан ${mid}$.", f"The total is ${n_(u * k)}$ and there are ${k}$ values, so the mean is ${n_(u)}$. In order: ${sep(s)}$. The median is ${mid}$."),
             ("Медианыг олохын өмнө тоонуудыг эрэмбэлээрэй.", "Put the numbers in order before you look for the median."), [eq(mx(xs), u), eq(mx([s[(k - 1) // 2], s[k // 2]]), d)])


@A.kind("figure", 2, [({2: 1, 4: 2, 5: 1, 6: 2, 7: 1}, 5), ({1: 1, 2: 1, 3: 2, 4: 1, 6: 2}, 4), ({1: 2, 2: 3, 3: 1, 4: 2, 6: 1}, 3)])
def _(c, u):
    k, s = sum(c.values()), sum(pull(c))
    x = u * (k + 1) - s
    return P(f"${k + 1}$ сурагч дунджаар ${u}$ ном уншжээ. Цэгэн диаграммд нэг сурагчийн цэг дутуу байна. Тэр сурагч хэдэн ном уншсан бэ?", f"${k + 1}$ pupils read ${u}$ books each on average. One pupil’s dot is missing from the dot plot. How many books did that pupil read?",
             m(x), [(m(abs(u * k - s)), "wrong-total", (f"Нийт номыг ${k}$ сурагчаар бодсон байна. Дутуу сурагчийг оруулаад ${k + 1}$ болно.", f"The total was worked out for ${k}$ pupils. With the missing pupil there are ${k + 1}$.")), (m(u), "missing-is-mean", (f"Дундаж нь ${u}$ байхад дутуу утга заавал ${u}$ байх албагүй. Нийлбэрийг шалгаарай.", f"A mean of ${u}$ does not make the missing value ${u}$. Check the total.")), (m(2 * u - x), "other-side", ("Дунджаас ижил зайтай боловч нөгөө талд байна.", "This is the same distance from the mean but on the other side."))],
             (f"Нийт ${k + 1} \\cdot {u} = {u * (k + 1)}$ ном. Диаграммд нийлээд ${s}$ ном байна. ${u * (k + 1)} - {s} = {x}$.", f"There are ${k + 1} \\cdot {u} = {u * (k + 1)}$ books in all. The dots shown add up to ${s}$. ${u * (k + 1)} - {s} = {x}$."),
             ("Бүх сурагч нийлээд хэдэн ном уншсан бэ?", "How many books did all the pupils read together?"), [eq(mx([*pull(c), x]), u)], fig=dots(c, (0, 8), ("Уншсан ном", "Books read")))


@A.kind("compare", 2, [([120, 130, 135, 140, 475], 0), ([900, 1000, 950, 4600, 1050, 1100], 1), ([80, 10, 92, 85, 15, 90], 2)])
def _(xs, i):
    st = [("Таван байрны үнэ (сая төгрөг)", "The prices of five flats, in millions of tugriks, are"), ("Зургаан ажилтны сарын цалин (мянган төгрөг)", "The monthly pay of six workers, in thousands of tugriks, is"), ("Зургаан сурагчийн оноо", "The marks of six pupils are")][i]
    u, k = mean(xs), len(xs)
    b = sum(1 for x in xs if x < u)
    return P(f"{st[0]}: {lst(xs)}. Дундаж хэд вэ? Хэдэн утга дунджаас бага вэ? Хоёр тоог энэ дарааллаар бичээрэй.", f"{st[1]} {lst(xs)}. What is the mean? How many of the values are below it? Write the two numbers in this order.",
             pr(u, b), [(pr(med(xs), k // 2), "mean-median-mixed", ("Энэ нь медиан ба түүнээс бага утгын тоо.", "That is the median and the number of values below it.")), (pr(u, k - b), "other-side", ("Дунджаас их утгуудыг тоолжээ.", "The values above the mean were counted.")), (pr(u, k // 2), "half-below-mean", ("Утгуудын тэн хагас нь дунджаас бага байх албагүй. Нэг бүрчлэн жишээрэй.", "Half of the values need not lie below the mean. Compare them one by one."))],
             (f"Дундаж ${F(n_(u * k), k)} = {n_(u)}$. Түүнээс бага ${b}$ утга, их ${k - b}$ утга байна.", f"The mean is ${F(n_(u * k), k)} = {n_(u)}$. There are ${b}$ values below it and ${k - b}$ above it."),
             ("Дунджийг олоод утга бүрийг түүнтэй жишээрэй.", "Find the mean and compare each value with it."), [eq(mx(xs), u), *[f"{x} {'<' if x < u else '>'} {S(u)}" for x in xs]])


@A.kind("figure", 2, [(4, 5, None, (0, 12), 1), (4, 5, 12, (0, 12), 1), (20, 25, None, (0, 55), 5)])
def _(d, u, flip, x, st):
    s2 = 2 * math.log(u / d)  # a log-normal shape: median d, mean u exactly

    def g(t):
        return math.exp(-(math.log(t / d)) ** 2 / (2 * s2)) / t if t > 0 else 0
    pk = d * math.exp(-s2)
    pts = [(i / 160 * x[1], g(i / 160 * x[1]) / g(pk)) for i in range(161)]
    D, U, K = d, u, round(pk)
    if flip:
        D, U, K, pts = flip - d, flip - u, flip - K, [(flip - a, b) for a, b in pts][::-1]
    fig = tuple(plane(x=x, y=(1, 2.2), data=True, xStep=st, yStep=100, xLabel=("Утга", "Value")[k], paths=[[(round(a, 4), round(1 + b, 4)) for a, b in pts]], verticals=[dict(x=D, dashed=True), dict(x=U, dashed=True)]) for k in (0, 1))
    side = ("зүүн", "left") if flip else ("баруун", "right")
    return P("Муруй нь өгөгдлийн тархалтын хэлбэрийг харуулна. Хоёр тасархай шугамын нэг нь дунджийг, нөгөө нь медианыг заана. Дундаж хэд вэ?", "The curve shows the shape of some data. One dashed line marks the mean and the other marks the median. What is the mean?",
             m(U), [(m(D), "mean-median-mixed", ("Энэ нь медиан. Урт сүүл дунджийг илүү хүчтэй татна.", "That is the median. The long tail pulls the mean further.")), (m(K), "peak-is-mean", ("Энэ нь муруйн орой орчмын утга. Дундаж нь тасархай шугамын нэг дээр байна.", "That is near the top of the curve. The mean is on one of the dashed lines.")), (m(Q(D + U, 2)), "halfway", ("Хоёр шугамын голыг авчээ. Дундаж нь шугамын аль нэг дээр байна.", "This is halfway between the lines. The mean is on one of them."))],
             (f"Урт сүүл {side[0]} талд байна. Сүүл дунджийг өөр рүүгээ татдаг тул дундаж нь {side[0]} талын шугам: ${U}$.", f"The long tail is on the {side[1]}. It pulls the mean towards itself, so the mean is the line on the {side[1]}: ${U}$."),
             ("Урт сүүл аль талд байна вэ? Тэр сүүл дундаж, медиан хоёрын алиныг нь илүү татдаг вэ?", "On which side is the long tail? Does it pull the mean or the median more?"),
             [f"Eq({d}*exp((2*log(Rational({u},{d})))/2), {u})", f"{U} {'<' if flip else '>'} {D}"], fig=fig)


@A.kind("explain", 2, [(10, 0), (15, 1), (12, 1)])
def _(k, md):
    a = k // 2 if md else k - 1
    if not md:
        w = [(k, "all-above", ("Бүгд дунджаас өндөр байх боломжгүй.", "Not everyone can be above the mean.")), (k // 2, "mean-median-mixed", ("Тэн хагас гэдэг нь медианы шинж. Дундаж утгуудыг хоёр тэнцүү хуваах албагүй.", "Half and half is a property of the median. The mean need not split the values equally.")), (k // 2 + 1, "extreme-case", ("Хэтэрхий цөөн. Нэг хүн маш бага цалинтай байвал яах вэ?", "That is too few. What if one person earns very little?"))]
        why = (f"Нэг хүн маш бага, бусад нь бараг ижил өндөр цалинтай бол дундаж тэр ${a}$ хүнийхээс доогуур гарна. Бүгд дунджаас өндөр байж болохгүй.", f"If one person earns very little and the others earn almost the same high pay, the mean lies below the pay of those ${a}$. Not everyone can be above the mean.")
        hint = ("Нэг хүний цалин бусдаас маш бага үед юу болохыг бодоорой.", "Think of one person who earns far less than the rest.")
    else:
        w = [(k, "all-above", ("Бүгд медианаас өндөр байх боломжгүй.", "Not everyone can be above the median.")), (k - 1, "mean-median-mixed", ("Энэ нь дунджийн хувьд боломжтой. Медианаас дээш хагасаас олон утга байж чадахгүй.", "That is possible for the mean. No more than half of the values can be above the median.")), (k // 2 + 1, "one-off", ("Медианаас дээш ба доош ижил тооны хүн байна.", "There are as many people above the median as below it."))]
        why = (("Дундах хүн яг медиан дээр байгаа тул " if k % 2 else "Медиан дундах хоёр хүний хооронд байгаа тул ") + f"дээр нь ${a}$, доор нь ${a}$ хүн байна.", ("The middle person is exactly at the median, so " if k % 2 else "The median lies between the two middle people, so ") + f"${a}$ people are above it and ${a}$ are below it.")
        hint = ("Цалинг өсөх дарааллаар бичвэл медиан хаана байх вэ?", "If the pay is written in order, where is the median?")
    t = ("медианаас", "median") if md else ("дунджаас", "mean")
    return P(f"${k}$ хүний цалин бүгд өөр өөр. Хамгийн олондоо хэдэн хүний цалин бүлгийн {t[0]} өндөр байж болох вэ?", f"${k}$ people all have different pay. At most how many of them can earn more than the {t[1]} of the group?",
             m(a), [(m(x[0]), *x[1:]) for x in w], why, hint, [f"Eq(floor({S(Q(k, 2))}), {a})"] if md else [f"{S(Q(k - 1, k))} < 1", f"Eq({k}-1, {a})"])


@A.kind("reverse", 3, [([3, 5, 8, 10], 2), ([12, 14, 15, 16], 3), ([4, 6, 7, 9, 10], 1)])
def _(xs, d):
    k = len(xs) + 1
    M = med([*xs, 99])
    T, x = k * (M + d), k * (M + d) - sum(xs)
    return P(f"Өсөх дарааллаар бичсэн ${sep(xs)},\\ x$ тоонуудын дундаж нь медианаасаа {W(d, 'ins')} их. $x$-ийг олоорой.", f"The numbers ${sep(xs)},\\ x$ are in increasing order. Their mean is ${d}$ more than their median. Find $x$.",
             m(x), [(m(k * M - sum(xs)), "mean-median-mixed", ("Энэ үед дундаж нь медиантай тэнцүү болно.", "This makes the mean equal to the median.")), (m(T), "total-not-value", ("Энэ нь бүх тооны нийлбэр. Мэдэгдэж буй тоонуудыг хасна.", "That is the total of all the numbers. Subtract the known ones.")), (m(k * (M - d) - sum(xs)), "other-side", (f"$x$ хамгийн их тоо тул {W(xs[-1], 'abl')} их байх ёстой.", f"$x$ is the greatest number, so it has to be more than ${xs[-1]}$."))],
             (f"$x$ хамгийн их тул медиан ${n_(M)}$, дундаж ${n_(M)} + {d} = {n_(M + d)}$. Нийлбэр ${k} \\cdot {n_(M + d)} = {n_(T)}$, $x = {n_(T)} - {sum(xs)} = {n_(x)}$.", f"$x$ is the greatest, so the median is ${n_(M)}$ and the mean is ${n_(M)} + {d} = {n_(M + d)}$. The total is ${k} \\cdot {n_(M + d)} = {n_(T)}$, so $x = {n_(T)} - {sum(xs)} = {n_(x)}$."),
             ("$x$ хамгийн их тоо. Тэгвэл медиан хэд вэ?", "$x$ is the greatest number. What is the median then?"), [eq(f"{mx([*xs, x])}-{S(M)}", d), f"{x} > {xs[-1]}"])


@A.kind("reverse", 3, [(20, 12, 18, 14, 0), (15, 70, 82, 79, 0), (40, 15, 39, 19, 1)])
def _(na, a, b, u, i):
    x = Q(na * (u - a), b - u)
    st = [(f"$A$ ангийн ${na}$ сурагчийн дундаж оноо ${a}$, $B$ ангийнх ${b}$. Хоёр ангийн нийт дундаж ${u}$ бол $B$ ангид хэдэн сурагч байна вэ?", f"The ${na}$ pupils of class $A$ have a mean mark of ${a}$, and class $B$ has a mean of ${b}$. The mean of the two classes together is ${u}$. How many pupils are in class $B$?"),
          (f"Аялалд явсан ${na}$ сурагчийн дундаж нас ${a}$, багш нарынх ${b}$. Бүгдийнх нь дундаж нас ${u}$ бол хэдэн багш явсан бэ?", f"On a trip the mean age of the ${na}$ pupils is ${a}$ and the mean age of the teachers is ${b}$. The mean age of everyone is ${u}$. How many teachers went?")][i]
    return P(*st, m(x), [(m(na), "simple-average", ("Хоёр бүлэг ижил тоотой бол нийт дундаж яг голд нь байх байсан.", "If the groups were the same size, the overall mean would be exactly halfway.")), (m(Q(na * (b - u), u - a)), "upside-down", ("Харьцааг урвуу авчээ. Нийт дундаж олон хүнтэй бүлэг рүүгээ ойр байна.", "The ratio is upside down. The overall mean is closer to the larger group.")), (m(na + x), "total-not-value", ("Энэ нь хоёр бүлгийн нийт хүний тоо.", "That is the number of people in both groups together."))],
             (f"Хоёр дахь бүлгийг $n$ хүнтэй гэвэл ${na} \\cdot {a} + {b}n = {u}({na} + n)$. ${b - u}n = {na * (u - a)}$, $n = {n_(x)}$.", f"Let the second group have $n$ people: ${na} \\cdot {a} + {b}n = {u}({na} + n)$. Then ${b - u}n = {na * (u - a)}$ and $n = {n_(x)}$."),
             ("Нийлбэрийн тэгшитгэл зохиогоорой: бүлэг бүрийн нийлбэр нь дундаж ба хүний тооны үржвэр.", "Write an equation for the total: for each group it is the mean times the number of people."), [eq(f"({na}*{a}+{x}*{b})/({na}+{x})", u)])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тархалт ба стандарт хазайлт", "Spread and the standard deviation"),
         ("Дисперс нь хазайлтын квадратуудын дундаж, стандарт хазайлт нь дисперсийн язгуур. Утгын тоо $n$-д хуваана.", "The variance is the average of the squared deviations and the standard deviation is its square root. Divide by $n$, the number of values."),
         ("Стандарт хазайлтыг бодож, утгууд өөрчлөгдөхөд хэрхэн өөрчлөгдөхийг тайлбарлах.", "Work out the standard deviation and say how it changes when the data changes."),
         ("Дунджийг олно, хазайлтуудыг квадрат зэрэгт дэвшүүлнэ, дундажлана, язгуур гаргана.", "Find the mean, square the deviations, average them, take the root."))


@B.kind("reverse", 1, [([-3, 1, -2, 5], 1), ([4, -6, 2, -3, 1], 1), ([-4, -4, 2], 2)])
def _(ds, k):
    d, t = Q(-sum(ds), k), sum(ds)
    kd = "d" if k == 1 else f"{k}d"
    return P(f"Утга бүрийн дунджаасаа хазайх хазайлт: ${sep(ds)}{',\\ d' * k}$. $d$-г олоорой.", f"The deviations of some values from their mean are ${sep(ds)}{',\\ d' * k}$. Find $d$.",
             m(d), [(m(-d), "sign-lost", ("Тэмдэг эсрэг байна. Бүх хазайлтын нийлбэрийг шалгаарай.", "The sign is wrong. Check the sum of all the deviations.")), ("$0$", "zero-deviation", ("Нэг хазайлт биш, бүх хазайлтын нийлбэр тэг байна.", "It is the sum of all the deviations that is zero, not this one.")), (m(sum(map(abs, ds))), "absolute-average", ("Тэмдгийг орхиод модулийг нь нэмжээ.", "The signs were dropped and the sizes were added."))],
             (f"Хазайлтуудын нийлбэр үргэлж тэг. Мэдэгдэж буй хазайлтуудын нийлбэр ${t}$ тул ${kd} = {-t}$" + (f", $d = {n_(d)}$." if k > 1 else "."), f"The deviations always add up to zero. The known ones add up to ${t}$, so ${kd} = {-t}$" + (f" and $d = {n_(d)}$." if k > 1 else ".")),
             ("Дунджаас хазайх бүх хазайлтыг нэмбэл хэд гардаг вэ?", "What do the deviations from the mean always add up to?"), [eq("+".join(f"({v})" for v in ds) + f"+{k}*({S(d)})", 0)])


@B.kind("direct", 2, [([5, 7, 8, 9, 11],), ([11, 3, 5, 5],), ([-5, -4, -1, -1, 1, -2],)])
def _(xs):
    u, v, k = mean(xs), var(xs), len(xs)
    s = root(v)
    return P(f"{lst(xs)} гэсэн өгөгдлийн стандарт хазайлтыг олоорой.", f"Find the standard deviation of {lst(xs)}.",
             m(s), [(m(v), "variance-not-sd"), (m(mad(xs)), "absolute-average"), (m(v * k), "sum-not-average")],
             (f"Дундаж ${n_(u)}$. Хазайлтын квадратуудын нийлбэр ${squares(xs)} = {n_(v * k)}$. Дисперс ${F(n_(v * k), k)} = {n_(v)}$, $\\sigma = {n_(s)}$.", f"The mean is ${n_(u)}$. The squared deviations add up to ${squares(xs)} = {n_(v * k)}$. The variance is ${F(n_(v * k), k)} = {n_(v)}$, so $\\sigma = {n_(s)}$."),
             ("Дунджийг олоод утга бүрийн хазайлтыг квадрат зэрэгт дэвшүүлээрэй.", "Find the mean, then square the deviation of each value."), [eq(f"sqrt({vx(xs)})", s)])


@B.kind("figure", 2, [({2: 1, 3: 1, 4: 1, 5: 3, 8: 2}, (1, 9), 1), ({2: 2, 5: 2, 7: 4, 10: 2, 11: 2}, (1, 12), 1), ({6: 4, 10: 3, 14: 2, 18: 1}, (4, 20), 2)])
def _(c, x, st):
    xs = pull(c)
    u, v, k = mean(xs), var(xs), len(xs)
    s = root(v)
    sq = " + ".join(f"{n} \\cdot {n_((a - u) ** 2)}" for a, n in c.items())
    return P("Цэгэн диаграммд сурагчдын сард спортоор хичээллэсэн цагийг үзүүлэв. Стандарт хазайлтыг олоорой.", "The dot plot shows the hours of sport some pupils did in a month. Find the standard deviation.",
             m(s), [(m(v), "variance-not-sd"), (m(mad(xs)), "absolute-average"), (m(v * k), "sum-not-average")],
             (f"Нийт ${k}$ сурагч, дундаж ${n_(u)}$. Хазайлтын квадратуудын нийлбэр ${sq} = {n_(v * k)}$. Дисперс ${F(n_(v * k), k)} = {n_(v)}$, $\\sigma = {n_(s)}$.", f"There are ${k}$ pupils and the mean is ${n_(u)}$. The squared deviations add up to ${sq} = {n_(v * k)}$. The variance is ${F(n_(v * k), k)} = {n_(v)}$, so $\\sigma = {n_(s)}$."),
             ("Цэг бүр нэг сурагч. Багана бүрд хэдэн цэг байгааг тооцоорой.", "Each dot is one pupil. Mind the number of dots in each column."), [eq(f"sqrt({vx(xs)})", s)], fig=dots(c, x, ("Цаг", "Hours"), st))


@B.kind("multi-step", 2, [((2, 4, 6, 8),), ((8, 7, 2, 3),), ((2, 6, 6, 2, 4),)])
def _(cs):
    xs = [i for i, c in enumerate(cs) for _ in range(c)]
    u, v, k = mean(xs), var(xs), len(xs)
    un = sum((i - u) ** 2 for i in range(len(cs))) / len(cs)
    sq = " + ".join(f"{c} \\cdot {n_((i - u) ** 2)}" for i, c in enumerate(cs))

    def t(a, b):
        return table([a, *[m(i) for i in range(len(cs))]], [[b, *map(m, cs)]])
    return P(f"Багийн ${k}$ тоглолтод оруулсан гоолын тоог хүснэгтэд өгөв. Дисперсийг олоорой.{t('Гоол', 'Тоглолтын тоо')}", f"The table gives the goals a team scored in ${k}$ matches. Find the variance.{t('Goals', 'Matches')}",
             m(v), [(m(un), "frequency-ignored", ("Тоглолтын тоог тооцоогүй байна. Гоолын тоо бүр хэдэн удаа гарсныг үзээрэй.", "The numbers of matches were ignored. See how often each number of goals came up.")), (m(v * k / len(cs)), "divide-by-columns", (f"Баганын тоонд хуваажээ. Нийт ${k}$ тоглолтод хуваана.", f"This divides by the number of columns. Divide by the ${k}$ matches.")), (m(v * k), "sum-not-average")],
             (f"Дундаж ${F(sum(xs), k)} = {n_(u)}$. Хазайлтын квадратуудын нийлбэр ${sq} = {n_(v * k)}$. Дисперс ${F(n_(v * k), k)} = {n_(v)}$.", f"The mean is ${F(sum(xs), k)} = {n_(u)}$. The squared deviations add up to ${sq} = {n_(v * k)}$. The variance is ${F(n_(v * k), k)} = {n_(v)}$."),
             ("Квадрат бүрийг тоглолтын тоогоор нь үржүүлээрэй.", "Multiply each square by its number of matches."), [eq(vx(xs), v)])


@B.kind("figure", 2, [({2: 3, 8: 3}, {1: 1, 5: 4, 9: 1}, {4: 3, 6: 3}), ({2: 2, 3: 1, 7: 1, 8: 2}, {4: 1, 5: 4, 6: 1}, {1: 1, 5: 4, 9: 1}), ({2: 1, 5: 4, 8: 1}, {3: 3, 7: 3}, {4: 2, 5: 2, 6: 2})])
def _(*rows):
    R = dict(zip("ABC", rows))
    v = {n: var(pull(r)) for n, r in R.items()}
    o = sorted("ABC", key=lambda n: v[n])
    byr = sorted("ABC", key=lambda n: max(R[n]) - min(R[n]))
    assert o != byr

    def ch(q):
        return "$" + " < ".join(q) + "$"
    pts = [(x, 13.5 - 5.5 * i + j) for i, r in enumerate(rows) for x, c in r.items() for j in range(1, c + 1)]
    fig = plane(x=(0, 10), y=(0.5, 18.5), points=pts, data=True, xStep=1, yStep=100, lines=[(0, 13.5 - 5.5 * i, n) for i, n in enumerate("ABC")])
    close = ("Зөвхөн захын цэгүүд биш, бүх цэг дунджаас хэр хол байгаа нь стандарт хазайлтыг тогтооно.", "The standard deviation depends on how far all the dots are from the mean, not only the two at the ends.")
    rest = [q for q in ([o[0], o[2], o[1]], [o[1], o[0], o[2]], [o[2], o[0], o[1]], [o[1], o[2], o[0]]) if q != byr]
    vs = ", ".join(f"${n}$: ${n_(v[n])}$" for n in "ABC")
    return P("$A$, $B$, $C$ бүлэг тус бүр $6$ утгатай, бүгдийнх нь дундаж $5$. Үсгүүдийг стандарт хазайлтын өсөх дарааллаар $<$ тэмдэгтэй бичээрэй.", "Each of the groups $A$, $B$, $C$ has $6$ values with mean $5$. Write the letters in increasing order of standard deviation, using $<$.",
             ch(o), [(ch(byr), "range-for-sd", (f"Энэ нь далайцын дараалал. {close[0]}", f"This is the order of the ranges. {close[1]}")), (ch(o[::-1]), "reversed", ("Дараалал эсрэгээрээ байна.", "The order is reversed.")), *[(ch(q), "range-for-sd", close) for q in rest]],
             (f"Дисперс нь {vs}. Далайц их ч ихэнх утга дундаж дээр байвал стандарт хазайлт бага гарч болно.", f"The variances are {vs}. Even with a wide range, the standard deviation can be small when most values sit at the mean."),
             ("Бүлэг бүрийн хазайлтын квадратуудын нийлбэрийг олоорой.", "Find the sum of the squared deviations for each group."), [f"{vx(pull(R[a]))} < {vx(pull(R[b]))}" for a, b in zip(o, o[1:])], fig=fig)


@B.kind("explain", 2, [(5, 7), (8, -3), (12, 2.5)])
def _(k, v):
    return P(f"${k}$ тооны стандарт хазайлт $0$. Нэг нь ${n_(v)}$ бол бүх тооны нийлбэр хэд вэ?", f"The standard deviation of ${k}$ numbers is $0$. One of them is ${n_(v)}$. What is the sum of all the numbers?",
             m(k * q_(v)), [("$0$", "spread-is-sum", ("Тэг нь нийлбэр биш, тархалт.", "It is the spread that is zero, not the sum.")), (m(v), "one-value-only", ("Энэ нь зөвхөн нэг тоо.", "That is only one of the numbers.")), (m(k + q_(v)), "added-not-multiplied", ("Үржүүлэхийн оронд нэмжээ.", "Added instead of multiplying."))],
             (f"Хазайлт бүр $0$ тул бүх тоо дундажтайгаа, иймд хоорондоо тэнцүү. ${k} \\cdot {b_(v)} = {n_(k * q_(v))}$.", f"Every deviation is $0$, so all the numbers equal their mean, and so each other. ${k} \\cdot {b_(v)} = {n_(k * q_(v))}$."),
             ("Квадратуудын нийлбэр тэг байхын тулд хазайлт бүр хэд байх ёстой вэ?", "For the squares to add up to zero, what must each deviation be?"), [eq(f"sqrt({vx([v] * k)})", 0), eq(f"{k}*({S(q_(v))})", k * q_(v))])


@B.kind("reverse", 3, [(3, 6), (3, 9), (5, 4)])
def _(k, d):
    h = k // 2
    c = sum(i * i for i in range(-h, h + 1))
    v = Q(c * d * d, k)
    dev = ",\\ ".join("0" if i == 0 else ("-" if i < 0 else "") + ("" if abs(i) == 1 else str(abs(i))) + "d" for i in range(-h, h + 1))
    return P(f"${k}$ тоог өсөх дарааллаар бичжээ. Дараагийн тоо бүр өмнөхөөсөө ижил $d$ хэмжээгээр их. Дисперс нь ${n_(v)}$ бол $d$-г олоорой.", f"${k}$ numbers are in increasing order, each one $d$ more than the one before. Their variance is ${n_(v)}$. Find $d$.",
             m(d), [(m(d * d), "root-forgotten", ("Энэ нь $d^2$. Язгуур гаргах үлджээ.", "That is $d^2$. The square root is still to be taken.")), (m(d * (k - 1)), "range-for-sd", ("Энэ нь хамгийн их ба хамгийн бага тооны зөрүү.", "That is the difference between the greatest and least numbers.")), (m(v / k), "averaged-twice", (f"Дисперс нь өөрөө дундаж. Дахин {W(k, 'dat')} хуваахгүй.", f"The variance is already an average. Do not divide it by ${k}$ again.")), (m(v * k), "sum-not-average", ("Энэ нь хазайлтын квадратуудын нийлбэр, $d$ биш.", "That is the sum of the squared deviations, not $d$."))],
             (f"Хазайлтууд ${dev}$. Дисперс ${F(f'{c}d^2', k)} = {n_(v)}$, $d^2 = {d * d}$, $d = {d}$.", f"The deviations are ${dev}$. The variance is ${F(f'{c}d^2', k)} = {n_(v)}$, so $d^2 = {d * d}$ and $d = {d}$."),
             ("Дундаж нь голын тоо. Хазайлтуудыг $d$-ээр илэрхийлээрэй.", "The mean is the middle number. Write the deviations in terms of $d$."), [eq(vx([i * d for i in range(k)]), v)])


@B.kind("multi-step", 3, [(4, 20, 10, 1), (5, 30, 12, 1), (6, 15, 8, 2)])
def _(k, u, v, j):
    a = Q(k * v, k + j)
    add = (f"дахин нэг ${u}$", f"One more ${u}$ is") if j == 1 else (f"дахин ${j}$ ширхэг ${u}$", f"${j}$ more values of ${u}$ are")
    return P(f"${k}$ утгын дундаж ${u}$, дисперс ${v}$. Өгөгдөлд {add[0]} нэмж бичив. Шинэ дисперсийг олоорой.", f"${k}$ values have mean ${u}$ and variance ${v}$. {add[1]} added to the data. Find the new variance.",
             m(a), [(m(v), "new-values-ignored", ("Квадратуудын нийлбэр хэвээр боловч утгын тоо өссөн.", "The sum of the squares is the same, but there are more values now.")), (m(Q(v * (k + j), k)), "upside-down", ("Дундажтай тэнцүү утга нэмэхэд дисперс ихсэхгүй.", "Adding values equal to the mean cannot increase the variance.")), (m(Q(v, k + j)), "variance-as-sum", (f"Дисперсийг эхлээд {W(k, 'ins')} үржүүлж, квадратуудын нийлбэрийг олоорой.", f"First multiply the variance by ${k}$ to get the sum of the squares."))],
             (f"Дундаж ${u}$ хэвээр. Хазайлтын квадратуудын нийлбэр ${k} \\cdot {v} = {k * v}$, шинэ утгын хазайлт $0$. ${F(k * v, k + j)} = {n_(a)}$.", f"The mean is still ${u}$. The squared deviations add up to ${k} \\cdot {v} = {k * v}$, and a new value has deviation $0$. ${F(k * v, k + j)} = {n_(a)}$."),
             ("Шинэ утгын хазайлт хэд вэ?", "What is the deviation of a new value?"), [eq(f"({k}*{v}+{j}*({u}-{u})**2)/({k}+{j})", a)])


@B.kind("multi-step", 3, [(0, 20, 5, Q(9, 5), 32), (1, 20000, 3000, Q(9, 10), 500), (2, 24, 6, Q(-1), 100)])
def _(i, u, s, a, c):
    e = ["y = 1.8x + 32", "y = 0.9x + 500", "y = 100 - x"][i]
    st = [(f"Өдрийн температур Цельсээр $x$, Фаренгейтээр ${e}$.", f"A daily temperature is $x$ in degrees Celsius and ${e}$ in degrees Fahrenheit."),
          (f"Барааны үнэ $x$ төгрөг. Хямдарч, хүргэлтийн хөлс нэмэгдээд ${e}$ төгрөг болно.", f"An item costs $x$ tugriks. After a discount and a delivery fee it costs ${e}$ tugriks."),
          (f"Шалгалтад $x$ оноо алдсан сурагчийн дүн ${e}$.", f"A pupil who loses $x$ marks in a test scores ${e}$.")][i]
    U, T = a * u + c, abs(a) * s
    third = (pr(U, s), "factor-ignored", ("Стандарт хазайлтыг ч үржүүлэгчээр үржүүлнэ.", "The standard deviation is multiplied by the factor too.")) if i < 2 else (pr(U, -s), "sign-lost", ("Стандарт хазайлт сөрөг байж болохгүй.", "A standard deviation cannot be negative."))
    wk = [f"1.8 \\cdot {n_(u)} + 32", f"0.9 \\cdot {n_(u)} + 500", f"100 - {n_(u)}"][i]
    tail = (f"Тогтмол тоо нэмэхэд тархалт өөрчлөгдөхгүй: ${n_(a)} \\cdot {n_(s)} = {n_(T)}$.", f"Adding a constant does not change the spread: ${n_(a)} \\cdot {n_(s)} = {n_(T)}$.") if i < 2 else (f"Дунджаас хазайх зай хэвээр үлдэх тул стандарт хазайлт ${n_(T)}$ хэвээр.", f"The distances from the mean stay the same, so the standard deviation is still ${n_(T)}$.")
    return P(f"{st[0]} $x$-ийн дундаж ${n_(u)}$, стандарт хазайлт ${n_(s)}$. $y$-ийн дундаж, стандарт хазайлтыг энэ дарааллаар бичээрэй.", f"{st[1]} The mean of $x$ is ${n_(u)}$ and its standard deviation is ${n_(s)}$. Write the mean and the standard deviation of $y$ in this order.",
             pr(U, T), [(pr(U, a * s + c), "shift-in-sd", ("Бүх утга ижил тоогоор шилжихэд тархалт өөрчлөгдөхгүй.", "Shifting every value by the same number does not change the spread.")), (pr(a * u, T), "constant-forgotten", ("Дундажд тогтмол тоог нэмэх үлджээ.", "The constant still has to be added to the mean.")), third],
             (f"Дундаж ${wk} = {n_(U)}$. {tail[0]}", f"The mean is ${wk} = {n_(U)}$. {tail[1]}"),
             ("Бүх утга ижил тоогоор шилжвэл хоорондох зай нь өөрчлөгдөх үү?", "If every value moves by the same amount, do the gaps between them change?"), [eq(mx([a * (u - s) + c, a * (u + s) + c]), U), eq(f"sqrt({vx([a * (u - s) + c, a * (u + s) + c])})", T)])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: зөвхөн нэг алхам", "Drill: one step only"),
         ("Зөвхөн асуусан алхмыг хийнэ.", "Do only the step that is asked for."),
         ("Стандарт хазайлт, z утга, хэвийн тархалтын бодолтын нэг алхмыг алдаагүй хийх.", "Do one step of a standard deviation, z-score or normal problem without a slip."),
         ("Хэвийн тархалтын $68\\%$ нь дунджаас $1\\sigma$, $95\\%$ нь $2\\sigma$, $99.7\\%$ нь $3\\sigma$ зайнд багтана.", "In a normal distribution $68\\%$ lies within $1\\sigma$ of the mean, $95\\%$ within $2\\sigma$ and $99.7\\%$ within $3\\sigma$."))


@C.kind("stripped-drill", 1, [([6, 9, 11, 14],), ([-2, 1, 4, 5],), ([3.5, 5, 6.5],)])
def _(xs):
    u = mean(xs)
    t = sum((q_(x) - u) ** 2 for x in xs)
    return P(f"{lst(xs)} тоонуудын дундаж ${n_(u)}$. Зөвхөн хазайлтын квадратуудын нийлбэрийг олоорой.", f"The mean of {lst(xs)} is ${n_(u)}$. Find only the sum of the squared deviations.",
             m(t), [("$0$", "squares-forgotten", ("Энэ нь хазайлтуудын нийлбэр. Нэмэхийн өмнө квадрат зэрэгт дэвшүүлнэ.", "That is the sum of the deviations. Square each one before adding.")), (m(sum(abs(q_(x) - u) for x in xs)), "absolute-average", ("Хазайлтуудын модулийг нэмжээ. Квадратыг нь нэмнэ.", "The sizes were added. Add the squares.")), (m(sum(q_(x) ** 2 for x in xs)), "squared-values", ("Тоонуудыг биш, дунджаас хазайх хазайлтыг нь квадрат зэрэгт дэвшүүлнэ.", "Square the deviations from the mean, not the numbers themselves."))],
             (f"${' + '.join(f'({n_(q_(x) - u)})^2' if q_(x) < u else f'{n_(q_(x) - u)}^2' for x in xs)} = {n_(t)}$.",) * 2, ("Тоо бүрээс дунджийг хасаарай.", "Subtract the mean from each number."), [eq(f"{vx(xs)}*{len(xs)}", t)])


@C.kind("stripped-drill", 1, [(36, 0), (2.25, 1), (0.04, 2)])
def _(v, i):
    un = [("см", "cm"), ("мин", "min"), ("кг", "kg")][i]
    s = root(q_(v))

    def o(x, sq=False):
        return tuple(f"${n_(x)}$ {w}{'²' if sq else ''}" for w in un)
    return P(f"Дисперс нь {o(v, True)[0]}. Стандарт хазайлтыг нэгжтэй нь бичээрэй.", f"The variance is {o(v, True)[1]}. Write the standard deviation with its unit.",
             o(s), [(o(q_(v) / 2), "halved-not-rooted", ("Хагаслахгүй, квадрат язгуур гаргана.", "Do not halve it. Take the square root.")), (o(s, True), "unit", ("Язгуур гаргахад нэгж нь ч анхны нэгждээ буцна.", "The root brings the unit back to the original one too.")), (o(v), "variance-not-sd", ("Нэгжийг засаад зогсох нь хангалтгүй, тооноос нь ч язгуур гаргана.", "Changing the unit is not enough. Take the root of the number too."))],
             (f"$\\sqrt{{{n_(v)}}} = {n_(s)}$, нэгж нь өгөгдлийнхтэй ижил.", f"$\\sqrt{{{n_(v)}}} = {n_(s)}$, and the unit is the same as for the data."),
             ("Аль тоог квадрат зэрэгт дэвшүүлбэл дисперс гарах вэ?", "What number has this variance as its square?"), [eq(f"sqrt({S(q_(v))})", s)])


@C.kind("stripped-drill", 1, [(62, 50, 8), (-14, -20, 4), (3.1, 3.5, 0.2)])
def _(x, u, s):
    def fr(a, sn, b, c):
        return f"$\\frac{{{n_(a)} {sn} {b_(b)}}}{{{n_(c)}}}$"
    return P(f"$x = {n_(x)}$, $\\mu = {n_(u)}$, $\\sigma = {n_(s)}$. Зөвхөн $z$ утгыг олох бутархайг бичээрэй. Бодох шаардлагагүй.", f"$x = {n_(x)}$, $\\mu = {n_(u)}$, $\\sigma = {n_(s)}$. Write only the fraction that gives $z$. Do not work it out.",
             fr(x, "-", u, s), [(fr(u, "-", x, s), "sign-lost", ("Утгаас дунджийг хасна. Энд урвуу хасжээ.", "Subtract the mean from the value. Here it is the other way round.")), (f"$\\frac{{{n_(s)}}}{{{n_(x)} - {b_(u)}}}$", "upside-down", ("Бутархай урвуу байна. Стандарт хазайлтад хуваана.", "The fraction is upside down. Divide by the standard deviation.")), (fr(x, "+", u, s), "added-mean", ("Дунджийг нэмэхгүй, хасна.", "Subtract the mean, do not add it."))],
             ("$z = \\frac{x - \\mu}{\\sigma}$ томьёонд орлуулна.", "Substitute into $z = \\frac{x - \\mu}{\\sigma}$."), ("Утга дунджаас хэдээр зөрөхийг эхлээд бичээрэй.", "First write how far the value is from the mean."), [zc(x, u, s, z_(x, u, s)), f"Ne({S(q_(x) - q_(u))}, 0)"])


@C.kind("figure", 1, [(50, 10), (24, 4), (500, 100)])
def _(u, s):
    return P("Хэвийн муруйд дунджаас нэг стандарт хазайлтын зайд хоёр тасархай шугам татав. $\\mu$ ба $\\sigma$-г зургаас уншиж бичээрэй.", "Two dashed lines are drawn on a normal curve, each one standard deviation from the mean. Read $\\mu$ and $\\sigma$ from the figure.",
             ms(u, s), [(ms(u, 2 * s), "wrong-step", ("Энэ нь хоёр шугамын хоорондох зай. Дунджаас нэг шугам хүртэлх зайг авна.", "That is the distance between the two lines. Take the distance from the mean to one line.")), (ms(u + s, s), "peak-is-mean", ("Дундаж нь баруун шугам биш, муруйн оройн доор байна.", "The mean is not the right line. It is under the top of the curve.")), (ms(u - s, 2 * s), "peak-is-mean", ("Дундаж нь зүүн шугам биш, хоёр шугамын гол.", "The mean is not the left line but the middle of the two."))],
             (f"Орой нь ${u}$ дээр байна. Шугамууд ${u - s}$ ба ${u + s}$ дээр тул $\\sigma = {u + s} - {u} = {s}$.", f"The top is at ${u}$. The lines are at ${u - s}$ and ${u + s}$, so $\\sigma = {u + s} - {u} = {s}$."),
             ("Дундаж муруйн оройн яг доор байна.", "The mean is right under the top of the curve."), [eq(f"({u - s}+{u + s})/2", u), eq(f"({u + s}-{u - s})/2", s)], fig=bell(u, s, dashed=(u - s, u + s)))


@C.kind("stripped-drill", 2, [(1, 2), (-3, -2), (0, 2)])
def _(a, b):
    v = zone(a, b)
    wk = {1: "\\frac{95 - 68}{2} = 13.5", -3: "\\frac{99.7 - 95}{2} = 2.35", 0: "\\frac{95}{2} = 47.5"}[a]
    w = {1: [(Q(163, 2), ("Энэ нь $z = -1$ ба $z = 2$ хоёрын хоорондох хувь.", "That is the percent between $z = -1$ and $z = 2$.")), (Q(95, 2), ("Энэ нь $z = 0$ ба $z = 2$ хоёрын хоорондох хувь.", "That is the percent between $z = 0$ and $z = 2$."))],
         -3: [(Q(5, 2), ("Энэ нь $z = -2$-оос доош байгаа бүх хувь. $z = -3$-аас доошхыг хасна.", "That is everything below $z = -2$. Take away what is below $z = -3$.")), (Q(27, 2), ("Энэ нь $z = -2$ ба $z = -1$ хоёрын хоорондох хувь.", "That is the percent between $z = -2$ and $z = -1$."))],
         0: [(Q(195, 2), ("Энэ нь $z = 2$-оос доош байгаа бүх хувь.", "That is everything below $z = 2$.")), (Q(27, 2), ("Энэ нь $z = 1$ ба $z = 2$ хоёрын хоорондох хувь.", "That is the percent between $z = 1$ and $z = 2$."))]}[a]
    return P(f"Хэвийн тархалтын $z = {a}$ ба $z = {b}$ хоёрын хооронд утгуудын ойролцоогоор хэдэн хувь нь байх вэ? {RULE[0]}", f"About what percent of a normal distribution lies between $z = {a}$ and $z = {b}$? {RULE[1]}",
             pc(v), [(pc(2 * v), "not-halved"), *[(pc(x), "wrong-zone", y) for x, y in w]],
             (f"${wk}$.",) * 2, ("Дүрмийн хувийг тэгш хэмээр хоёр хуваана.", "Split the percent in the rule in half, by symmetry."), [eq(zx(a, b), v)])


@C.kind("stripped-drill", 2, [(16,), (97.5,), (2.5,)])
def _(p):
    z = {v: k for k, v in CUM.items()}[q_(p)]
    wk = {-1: "50 - \\frac{68}{2} = 16", 2: "50 + \\frac{95}{2} = 97.5", -2: "50 - \\frac{95}{2} = 2.5"}[z]
    return P(f"Хэвийн тархалтын утгуудын ойролцоогоор ${n_(p)}\\%$ нь $x$-ээс бага. $x$-ийн $z$ утгыг олоорой. {RULE[0]}", f"About ${n_(p)}\\%$ of the values of a normal distribution are below $x$. Find the $z$-score of $x$. {RULE[1]}",
             m(z), [(m(-z), "sign-lost", ("Утгуудын хагасаас цөөн нь доор байвал $z$ сөрөг, олон нь байвал эерэг.", "If fewer than half are below, $z$ is negative. If more than half are below, it is positive.")), (m({-1: -2, 2: 1, -2: -1}[z]), "wrong-step"), ("$0$", "wrong-zone", ("$z = 0$ үед яг $50\\%$ нь доор байна.", "At $z = 0$ exactly $50\\%$ are below."))],
             (f"${wk}$ тул $z = {z}$.", f"${wk}$, so $z = {z}$."), ("Дунджаас доош $50\\%$ байна. Энд түүнээс хэдэн хувиар зөрж байна вэ?", "There are $50\\%$ below the mean. How far from that is the percent here?"), [eq(cx(z), p)])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("z утга: дунджаас хэр зайтай вэ", "z-scores: how far from the mean"),
         ("$z = \\frac{x - \\mu}{\\sigma}$. Тэмдэг нь чиглэлийг, хэмжээ нь хэр ховрыг заана.", "$z = \\frac{x - \\mu}{\\sigma}$. The sign gives the direction and the size tells how unusual the value is."),
         ("z утгыг олж, тайлбарлаж, өөр хэмжүүртэй утгуудыг жиших.", "Find and interpret z-scores and compare values on different scales."),
         ("Урвуу чиглэлд $x = \\mu + z\\sigma$.", "Backwards, $x = \\mu + z\\sigma$."))


@D.kind("direct", 1, [(-30, -22, 4, 0), (174, 168, 4, 1), (13.4, 14, 0.4, 2)])
def _(x, u, s, i):
    st = [("Нэг сумын нэгдүгээр сарын өдрүүдийн дундаж температур $\\mu = -22$ хэм, $\\sigma = 4$ хэм. $-30$ хэм байсан өдрийн", "In a village the January days have mean temperature $\\mu = -22$ degrees with $\\sigma = 4$ degrees. Find the $z$-score of a day of $-30$ degrees."),
          ("Багийн тоглогчдын өндрийн $\\mu = 168$ см, $\\sigma = 4$ см. $174$ см өндөр тоглогчийн", "The players of a team have mean height $\\mu = 168$ cm with $\\sigma = 4$ cm. Find the $z$-score of a player who is $174$ cm tall."),
          ("Ангийн сурагчдын $100$ метрт гүйсэн хугацааны $\\mu = 14$ секунд, $\\sigma = 0.4$ секунд. $13.4$ секундэд гүйсэн сурагчийн", "A class runs $100$ metres in a mean time of $\\mu = 14$ seconds with $\\sigma = 0.4$ seconds. Find the $z$-score of a pupil who runs it in $13.4$ seconds.")][i]
    z = z_(x, u, s)
    return P(f"{st[0]} $z$ утгыг олоорой.", st[1],
             m(z), [(m(-z), "sign-lost"), (m(q_(x) - q_(u)), "raw-difference"), (m(q_(x) / q_(s)), "mean-forgotten", ("Дунджийг хасаагүй байна.", "The mean was not subtracted."))],
             (f"$z = {zw(x, u, s)}$.",) * 2, ("Утгаас дунджийг хасаад стандарт хазайлтад хуваана.", "Subtract the mean from the value and divide by the standard deviation."), [zc(x, u, s, z)])


@D.kind("reverse", 2, [(64, 50, 7, 500, 100), (55, 70, 10, 62, 8), (172, 160, 8, 70, 20)])
def _(x, u, s, U, T):
    z = z_(x, u, s)
    y = U + z * T
    return P(f"$A$ шалгалтын онооны дундаж ${u}$, стандарт хазайлт ${s}$. $B$ шалгалтынх ${U}$ ба ${T}$. $A$ шалгалтын ${x}$ оноотой ижил $z$ утгатай $B$ шалгалтын оноог олоорой.", f"Test $A$ has mean ${u}$ and standard deviation ${s}$. Test $B$ has mean ${U}$ and standard deviation ${T}$. Find the score on test $B$ with the same $z$-score as ${x}$ on test $A$.",
             m(y), [(m(U + x - u), "raw-difference", ("Онооны зөрүүг шууд шилжүүлжээ. Хоёр шалгалтын тархалт өөр.", "The difference in marks was carried over. The two tests have different spreads.")), (m(U - z * T), "other-side"), (m(z * T), "mean-forgotten", ("Дунджийг нэмэх үлджээ.", "The mean still has to be added."))],
             (f"$z = {zw(x, u, s)}$. $B$ шалгалтад ${U} + {b_(z)} \\cdot {T} = {n_(y)}$.", f"$z = {zw(x, u, s)}$. On test $B$ this is ${U} + {b_(z)} \\cdot {T} = {n_(y)}$."),
             ("Эхлээд $A$ шалгалтын $z$ утгыг олоорой.", "First find the $z$-score on test $A$."), [f"Eq(({S(y)}-{U})/{T}, Rational({x - u},{s}))"])


@D.kind("compare", 2, [((13.2, 14, 0.5), (480, 450, 25), 0), ((3, 9, 2.4), (60, 50, 5), 1), ((31, 32, 1), (28, 20, 4), 2)])
def _(a, b, i):
    n1, n2 = [(("гүйлт", "running"), ("харайлт", "jumping")), (("алдаа", "mistakes"), ("хурд", "speed")), (("сэлэлт", "swimming"), ("шидэлт", "throwing"))][i]
    st = [("Сараа $100$ метрийг $13.2$ секундэд гүйж, уртын харайлтад $480$ см харайв. Ангийнх нь гүйлтийн $\\mu = 14$, $\\sigma = 0.5$, харайлтын $\\mu = 450$, $\\sigma = 25$. Гүйлт, харайлт хоёрын алинд нь ангийнхантайгаа харьцуулахад илүү сайн амжилт гаргасан бэ?",
           "Saraa ran $100$ metres in $13.2$ seconds and jumped $480$ cm in the long jump. In her class running has $\\mu = 14$, $\\sigma = 0.5$ and jumping has $\\mu = 450$, $\\sigma = 25$. Compared with the class, did she do better in running or in jumping?"),
          ("Бичээчийн тэмцээнд Номин $3$ алдаа гаргаж, минутад $60$ үг бичив. Алдааны $\\mu = 9$, $\\sigma = 2.4$, хурдны $\\mu = 50$, $\\sigma = 5$. Алдаа, хурд хоёрын алинд нь бусадтай харьцуулахад илүү сайн байв?",
           "In a typing contest Nomin made $3$ mistakes and typed $60$ words a minute. Mistakes have $\\mu = 9$, $\\sigma = 2.4$ and speed has $\\mu = 50$, $\\sigma = 5$. Compared with the others, was she better in mistakes or in speed?"),
          ("Тэмүүлэн $50$ метрийг $31$ секундэд сэлж, бөмбөгийг $28$ метр шидэв. Сэлэлтийн $\\mu = 32$, $\\sigma = 1$, шидэлтийн $\\mu = 20$, $\\sigma = 4$. Сэлэлт, шидэлт хоёрын алинд нь бусадтай харьцуулахад илүү сайн амжилт гаргасан бэ?",
           "Temuulen swam $50$ metres in $31$ seconds and threw a ball $28$ metres. Swimming has $\\mu = 32$, $\\sigma = 1$ and throwing has $\\mu = 20$, $\\sigma = 4$. Compared with the others, did he do better in swimming or in throwing?")][i]
    za, zb = z_(*a), z_(*b)
    R_, zr, O_, zo = (n1, za, n2, zb) if -za > zb else (n2, zb, n1, za)

    def o(n, z):
        return f"{n[0]}, $z = {n_(z)}$", f"{n[1]}, $z = {n_(z)}$"
    low = (["хугацаа", "алдаа", "хугацаа"][i], ["time", "number of mistakes", "time"][i])
    return P(f"{st[0]} $z$ утгыг нь хамт бичээрэй.", f"{st[1]} Give that $z$-score too.",
             o(R_, zr), [(o(O_, zo), "wrong-group", (f"Дунджаас сайн тал руугаа хэдэн стандарт хазайлтаар зөрснийг жишээрэй. Бага {low[0]} сайн.", f"Compare how many standard deviations each is on the good side. A low {low[1]} is good.")), (o(O_, zr), "values-mixed", ("Нөгөө үзүүлэлтийн $z$ утгыг бичжээ. Хоёуланг нь дахин бодоорой.", "This is the $z$-score of the other one. Work out both again.")), (("адил", "the same"), "no-comparison", ("Хоёр $z$ утгын хэмжээ өөр байна.", "The two $z$-scores have different sizes."))],
             (f"{n1[0].capitalize()}: $z = {zw(*a)}$, бага байх нь сайн. {n2[0].capitalize()}: $z = {zw(*b)}$, их байх нь сайн. {n_(abs(zr)) and '$' + n_(abs(zr)) + ' > ' + n_(abs(zo)) + '$'}.", f"{n1[1].capitalize()}: $z = {zw(*a)}$, where lower is better. {n2[1].capitalize()}: $z = {zw(*b)}$, where higher is better. ${n_(abs(zr))} > {n_(abs(zo))}$."),
             ("Аль үзүүлэлтэд бага утга сайн бэ?", "For which of the two is a low value good?"), [zc(*a, za), zc(*b, zb), f"{S(abs(zr))} > {S(abs(zo))}"])


@D.kind("figure", 3, [((70, 1), (90, 3), -0.5), ((48, -1), (60, 0.5), 2), ((30, -2), (45, 1), -1)])
def _(p, q, z):
    dz = q_(q[1]) - q_(p[1])
    s = (q[0] - p[0]) / dz
    u = p[0] - p[1] * s
    x = u + q_(z) * s

    def t(*h):
        return table(list(h[:4]), [[h[4], m(p[0]), m(q[0]), "$x$"], ["$z$", m(p[1]), m(q[1]), m(z)]])
    return P(f"Нэг шалгалтын оноо ба $z$ утгыг хүснэгтэд өгөв. Доржийн $x$ оноог олоорой.{t('Сурагч', 'Болд', 'Ану', 'Дорж', 'Оноо')}", f"The table gives scores on one test and their $z$-scores. Find Dorj’s score $x$.{t('Pupil', 'Bold', 'Anu', 'Dorj', 'Score')}",
             m(x), [(m(u - q_(z) * s), "other-side", ("Доржийн $z$ утгын тэмдгийг анхаараарай.", "Mind the sign of Dorj’s $z$-score.")), (m(u), "mean-as-value", ("Энэ нь дундаж оноо. Доржийн $z$ утгыг ашиглах үлджээ.", "That is the mean. Dorj’s $z$-score still has to be used.")), (m(p[0] + q_(z) * s), "from-wrong-point", ("Болдын онооноос биш, дунджаас тоолно.", "Count from the mean, not from Bold’s score.")), (m(q[0] + q_(z) * s), "from-wrong-point", ("Анугийн онооноос биш, дунджаас тоолно.", "Count from the mean, not from Anu’s score."))],
             (f"$z$ утга ${n_(dz)}$ нэгжээр өсөхөд оноо ${q[0] - p[0]}$ нэмэгдэв, $\\sigma = {n_(s)}$. $\\mu = {p[0]} - {b_(p[1])} \\cdot {n_(s)} = {n_(u)}$. $x = {n_(u)} + {b_(z)} \\cdot {n_(s)} = {n_(x)}$.", f"$z$ goes up by ${n_(dz)}$ while the score goes up by ${q[0] - p[0]}$, so $\\sigma = {n_(s)}$. $\\mu = {p[0]} - {b_(p[1])} \\cdot {n_(s)} = {n_(u)}$. $x = {n_(u)} + {b_(z)} \\cdot {n_(s)} = {n_(x)}$."),
             ("Болд, Ану хоёрын онооны зөрүү хэдэн стандарт хазайлт вэ?", "How many standard deviations apart are Bold and Anu?"), [zc(p[0], u, s, p[1]), zc(q[0], u, s, q[1]), zc(x, u, s, z)])


@D.kind("reverse", 2, [(46, 62, 2), (-18, -6, 1.5), (3.1, 3.7, 1)])
def _(a, b, k):
    u, d = (q_(a) + q_(b)) / 2, q_(b) - q_(a)
    s = d / 2 / q_(k)
    far = f"${n_(k)}\\sigma$" if k != 1 else "$\\sigma$"
    fin = f" $\\sigma = {n_(s)}$." if k != 1 else ""
    return P(f"${n_(a)}$ ба ${n_(b)}$ тоонуудын $z$ утга харгалзан ${n_(-q_(k))}$ ба ${n_(k)}$. $\\mu$ ба $\\sigma$-г олоорой.", f"The $z$-scores of ${n_(a)}$ and ${n_(b)}$ are ${n_(-q_(k))}$ and ${n_(k)}$ in that order. Find $\\mu$ and $\\sigma$.",
             ms(u, s), [(ms(u, 2 * s), "wrong-step", ("Хоёр тооны хоорондох зай нь дундаж хүртэлх зайнаас хоёр дахин их.", "The distance between the two numbers is twice the distance to the mean.")), (ms(a, s), "from-wrong-point", ("Дундаж нь хоёр тооны яг голд байна.", "The mean is exactly halfway between the two numbers.")), (ms(u, s / 2), "wrong-step", ("Хэт бага байна. $\\mu + z\\sigma$-г бодож шалгаарай.", "That is too small. Check it with $\\mu + z\\sigma$."))],
             (f"$z$ утгууд эсрэг тэмдэгтэй тул дундаж яг голд нь: $\\mu = {n_(u)}$. Дунджаас ${n_(b)}$ хүртэл ${n_(d / 2)}$, энэ нь {far}.{fin}", f"The $z$-scores are opposite, so the mean is halfway: $\\mu = {n_(u)}$. From the mean to ${n_(b)}$ is ${n_(d / 2)}$, which is {far}.{fin}"),
             ("Эсрэг $z$ утгатай хоёр тоо дунджаас ижил зайд байна.", "Two numbers with opposite $z$-scores are equally far from the mean."), [zc(a, u, s, -q_(k)), zc(b, u, s, k)])


@D.kind("figure", 2, [(80, 5, [71, 90, 68, 88, 92]), (-10, 4, [-19, -2, -16, 1, -5]), (3.5, 0.25, [3, 4.1, 2.9, 3.9, 3.2])])
def _(u, s, xs):
    def pick(f):
        return sorted(x for x in xs if f(abs(z_(x, u, s))))
    hit = pick(lambda z: z > 2)
    lo, hi = q_(u) - 2 * q_(s), q_(u) + 2 * q_(s)
    edge = [x for x in xs if abs(z_(x, u, s)) == 2][0]

    def t(a):
        return table([a, *(f"${i}$" for i in range(1, 6))], [["$x$", *map(m, xs)]])
    return P(f"$\\mu = {n_(u)}$, $\\sigma = {n_(s)}$. $|z| > 2$ бол утгыг ховор гэе. Хүснэгт дэх ховор утга бүрийг багаас нь эхлэн бичээрэй.{t('Хэмжилт')}", f"$\\mu = {n_(u)}$ and $\\sigma = {n_(s)}$. Call a value unusual if $|z| > 2$. Write every unusual value in the table, smallest first.{t('Reading')}",
             pr(*hit), [(pr(*pick(lambda z: z >= 2)), "edge-value", (f"${n_(edge)}$ үед $|z|$ яг $2$, өөрөөр хэлбэл $2$-оос их биш.", f"For ${n_(edge)}$, $|z|$ is exactly $2$, which is not more than $2$.")), (pr(hit[-1]), "one-side-only", ("Зөвхөн дунджаас дээш талыг шалгажээ. Доош нь ч ховор утга бий.", "Only the side above the mean was checked. There is an unusual value below it too.")), (pr(*pick(lambda z: z > 1)), "wrong-step", ("Нэг стандарт хазайлтаас цааш бүгдийг авчээ. Хил нь хоёр стандарт хазайлт.", "This takes everything beyond one standard deviation. The limit is two."))],
             (f"$\\mu - 2\\sigma = {n_(lo)}$, $\\mu + 2\\sigma = {n_(hi)}$. Энэ хоёрын гадна {lst(hit)} байна.", f"$\\mu - 2\\sigma = {n_(lo)}$ and $\\mu + 2\\sigma = {n_(hi)}$. Outside these are {lst(hit)}."),
             ("$\\mu - 2\\sigma$ ба $\\mu + 2\\sigma$ хилийг олоорой.", "Find the limits $\\mu - 2\\sigma$ and $\\mu + 2\\sigma$."), [f"Abs(({S(q_(x))}-({S(q_(u))}))/({S(q_(s))})) {'>' if x in hit else '<='} 2" for x in xs])


@D.kind("explain", 3, [(64, 8, 0, 1), (58, 12, 50, 10), (31, 6, 500, 100)])
def _(u, s, c, a):
    T = c != 0
    e = f"y = {a}z + {c}"
    ask = (f"Дараа нь ${e}$ томьёогоор шинэ оноо гаргав. Шинэ онооны", f"Then new marks are made by ${e}$. Write the mean and the standard deviation of the new marks in this order.") if T else ("Бүх $z$ утгын", "Write the mean and the standard deviation of all the $z$-scores in this order.")
    more = (f" Шинэ дундаж ${a} \\cdot 0 + {c} = {c}$, стандарт хазайлт ${a} \\cdot 1 = {a}$.", f" The new mean is ${a} \\cdot 0 + {c} = {c}$ and the new standard deviation is ${a} \\cdot 1 = {a}$.") if T else ("", "")
    return P(f"Ангийн онооны дундаж ${u}$, стандарт хазайлт ${s}$. Оноо бүрийг $z$ утга болгов. {ask[0]} дундаж, стандарт хазайлтыг энэ дарааллаар бичээрэй.", f"The marks of a class have mean ${u}$ and standard deviation ${s}$. Every mark is turned into its $z$-score. {ask[1]}",
             pr(c, a), [(pr(u, s), "unchanged", ("Энэ нь анхны онооны дундаж ба стандарт хазайлт.", "Those are the mean and standard deviation of the first marks.")), (pr(c + a, a), "mean-z-one", ("Дундаж оноотой сурагчийн $z$ утга $1$ биш, $0$.", "A pupil at the mean has $z = 0$, not $1$.")), (pr(c, a * s), "sd-kept", ("$z$ утгыг олохдоо стандарт хазайлтад хуваасан тул тархалт $1$ болсон.", "The marks were divided by the standard deviation to get $z$, so the spread became $1$."))],
             (f"$z$ утгуудын дундаж $\\frac{{{u} - {u}}}{{{s}}} = 0$, стандарт хазайлт $\\frac{{{s}}}{{{s}}} = 1$.{more[0]}", f"The $z$-scores have mean $\\frac{{{u} - {u}}}{{{s}}} = 0$ and standard deviation $\\frac{{{s}}}{{{s}}} = 1$.{more[1]}"),
             ("Дундаж оноо ямар утга болох вэ? Дунджаас нэг стандарт хазайлтаар их оноо ямар утга болох вэ?", "What does the mean turn into? What does a mark one standard deviation above it turn into?"), [eq(mx([a * Q(v - u, s) + c for v in (u - s, u + s)]), c), eq(f"sqrt({vx([a * Q(v - u, s) + c for v in (u - s, u + s)])})", a)])


@D.kind("explain", 2, [(1.5, 0), (-0.8, 1), (2.4, 2)])
def _(z, i):
    v = q_(z)
    st = [("Өндрийг сантиметрээр хэмжихэд Батын $z$ утга $1.5$ гарав. Бүх өндрийг метрт шилжүүлбэл Батын $z$ утга хэд болох вэ?", "With heights in centimetres, Bat’s $z$-score is $1.5$. All the heights are changed to metres. What is Bat’s $z$-score now?"),
          ("Замд явах хугацааг минутаар хэмжихэд Анугийн $z$ утга $-0.8$ гарав. Бүх хугацааг секундэд шилжүүлбэл Анугийн $z$ утга хэд болох вэ?", "With travel times in minutes, Anu’s $z$-score is $-0.8$. All the times are changed to seconds. What is Anu’s $z$-score now?"),
          ("Шалгалтад Сарнайн $z$ утга $2.4$ гарав. Багш сурагч бүрд $5$ оноо нэмжээ. Сарнайн шинэ $z$ утга хэд вэ?", "In a test Sarnai’s $z$-score is $2.4$. The teacher adds $5$ marks to every pupil’s score. What is Sarnai’s new $z$-score?")][i]
    un = ("Утга, дундаж, стандарт хазайлт гурвуулаа ижил дахин өөрчлөгдөнө.", "The value, the mean and the standard deviation all change by the same factor.")
    ze = ("Энэ нь дундажтай тэнцүү гэсэн үг. Утга дунджаасаа зөрсөн хэвээр байна.", "That would mean the value equals the mean. It is still away from the mean.")
    up = ("Дундаж ч $5$ оноогоор өссөн тул зөрүү хэвээр.", "The mean went up by $5$ too, so the difference is the same.")
    w = [[(v / 100, un), (v * 100, un), (0, ze)], [(v * 60, un), (v / 60, un), (-v, ("Нэгж солиход чиглэл өөрчлөгдөхгүй.", "Changing the unit does not change the direction."))], [(v + 5, up), (v - 5, up), (0, ze)]][i]
    ck = [f"Eq((Rational(1,100)*(170+8*{S(v)})-Rational(170,100))/Rational(8,100), {S(v)})", f"Eq((60*(25+5*({S(v)}))-60*25)/(60*5), {S(v)})", f"Eq(((50+7*({S(v)})+5)-(50+5))/7, {S(v)})"][i]
    return P(*st, m(z), [(m(a), "unit" if i < 2 else "shift-in-z", b) for a, b in w],
             ("$x - \\mu$ ба $\\sigma$ ижил дахин өөрчлөгдөх тул харьцаа хэвээр. $z$ утга нэгжгүй.", "$x - \\mu$ and $\\sigma$ change by the same factor, so the ratio stays. A $z$-score has no unit.") if i < 2 else ("Оноо ба дундаж хоёулаа $5$-аар өсөх тул $x - \\mu$ хэвээр. $\\sigma$ ч өөрчлөгдөхгүй.", "The mark and the mean both rise by $5$, so $x - \\mu$ stays. $\\sigma$ does not change either."),
             ("$x - \\mu$ ба $\\sigma$ тус бүр хэрхэн өөрчлөгдөх вэ?", "How do $x - \\mu$ and $\\sigma$ each change?"), [ck])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Хэвийн муруй", "The normal curve"),
         ("Эмпирик дүрэм: утгуудын $68\\%$ нь дунджаас $1\\sigma$, $95\\%$ нь $2\\sigma$, $99.7\\%$ нь $3\\sigma$ зайнд багтана.", "The empirical rule: $68\\%$ of the values lie within $1\\sigma$ of the mean, $95\\%$ within $2\\sigma$ and $99.7\\%$ within $3\\sigma$."),
         ("Хэвийн муруйн хэлбэрийг унших, эмпирик дүрмийг хэрэглэх.", "Read a normal curve and use the empirical rule."),
         ("Муруй дунджийн хоёр талд тэгш хэмтэй. Тал тус бүрд $50\\%$ байна.", "The curve is symmetric about the mean, with $50\\%$ on each side."))


@E.kind("figure", 1, [(50, 10, -1, 1), (24, 4, 0, 2), (500, 100, 2, None)])
def _(u, s, a, b):
    v = zone(a, b)
    w = {-1: [(95, "wrong-step", ("Энэ нь дунджаас $2\\sigma$ зайнд багтах хувь.", "That is the percent within $2\\sigma$ of the mean.")), (34, "one-side-only", ("Дунджийн зөвхөн нэг талыг авчээ.", "Only one side of the mean was used.")), (32, "complement")],
         0: [(95, "not-halved"), (34, "wrong-step", ("Энэ нь дунджаас нэг стандарт хазайлт хүртэлх хувь.", "That is the percent up to one standard deviation from the mean.")), (Q(195, 2), "wrong-zone", ("Дунджаас доош байгаа хагасыг нэмжээ.", "The half below the mean was added."))],
         2: [(5, "both-tails"), (16, "wrong-step", ("Энэ нь $1\\sigma$-аас цааш байгаа нэг сүүлийн хувь.", "That is the percent in one tail beyond $1\\sigma$.")), (Q(95, 2), "wrong-zone", ("Энэ нь дундаж ба $2\\sigma$ хоёрын хоорондох хувь.", "That is the percent between the mean and $2\\sigma$."))]}[a]
    wk = {-1: ("Будсан хэсэг дунджаас $1\\sigma$ зайнд багтана: $68\\%$.", "The shaded part is within $1\\sigma$ of the mean: $68\\%$."), 0: ("Будсан хэсэг дунджаас нэг тийш $2\\sigma$ хүртэл үргэлжилнэ: $\\frac{95}{2} = 47.5$.", "The shaded part goes from the mean to $2\\sigma$ on one side: $\\frac{95}{2} = 47.5$."), 2: ("Будсан хэсэг дунджаас $2\\sigma$-аас илүү дээш байна: $\\frac{100 - 95}{2} = 2.5$.", "The shaded part is more than $2\\sigma$ above the mean: $\\frac{100 - 95}{2} = 2.5$.")}[a]
    return P(f"Хэвийн муруйн дундаж ${u}$, стандарт хазайлт ${s}$. Будсан хэсэгт утгуудын ойролцоогоор хэдэн хувь нь байх вэ?", f"The normal curve has mean ${u}$ and standard deviation ${s}$. About what percent of the values are in the shaded part?",
             pc(v), [(pc(x[0]), *x[1:]) for x in w], wk, ("Будсан хэсгийн захууд дунджаас хэдэн стандарт хазайлтын зайд байна вэ?", "How many standard deviations from the mean are the edges of the shaded part?"), [eq(zx(a, b), v)], fig=bell(u, s, (u + a * s, None if b is None else u + b * s)))


@E.kind("direct", 1, [(170, 8, 2, 0), (3.4, 0.5, 1, 1), (1200, 50, 3, 2)])
def _(u, s, k, i):
    st = [("Насанд хүрсэн эрчүүдийн өндөр (см)", "The heights of some adult men in cm"), ("Нярай хүүхдийн жин (кг)", "The weights of some newborn babies in kg"), ("Чийдэнгийн ажиллах хугацаа (цаг)", "The lifetimes of some light bulbs in hours")][i]
    u, s = q_(u), q_(s)
    o = 1 if k > 1 else 2

    def iv(d, e=None):
        return f"${n_(u - d)} < x < {n_(u + (d if e is None else e))}$"
    return P(f"{st[0]} хэвийн тархалттай, $\\mu = {n_(u)}$, $\\sigma = {n_(s)}$ гэж үзнэ. Дундаж орчмын ${n_(IN[k])}\\%$ нь хоёр талдаа тэгш хэмтэй байрлана. Энэ интервалыг эмпирик дүрмээр олж, $a < x < b$ хэлбэрээр бичээрэй.", f"{st[1]} are taken as normal with $\\mu = {n_(u)}$ and $\\sigma = {n_(s)}$. The middle ${n_(IN[k])}\\%$ lies symmetrically about the mean. Find its interval by the empirical rule and write it as $a < x < b$.",
             iv(k * s), [(iv(o * s), "wrong-step"), (iv(0, k * s), "one-side-only", ("Зөвхөн дунджаас дээш талыг авчээ.", "Only the part above the mean was used.")), (iv(k * s / 2), "distance-halved", ("Зайг хагаслажээ. Тал тус бүрд бүтэн зайгаар нь явна.", "The distance was halved. Go the full distance on each side.")), (iv(k * s + s), "wrong-step")],
             (f"${n_(IN[k])}\\%$ нь дунджаас ${sig(k)}$ зайнд багтана: ${n_(u)} - {n_(k * s)} = {n_(u - k * s)}$, ${n_(u)} + {n_(k * s)} = {n_(u + k * s)}$.", f"${n_(IN[k])}\\%$ lies within ${sig(k)}$ of the mean: ${n_(u)} - {n_(k * s)} = {n_(u - k * s)}$, ${n_(u)} + {n_(k * s)} = {n_(u + k * s)}$."),
             ("Энэ хувь хэдэн стандарт хазайлтад харгалзах вэ?", "How many standard deviations does this percent go with?"), [zc(u - k * s, u, s, -k), zc(u + k * s, u, s, k)])


@E.kind("modelling", 2, [(2000, 1200, 50, 0), (400, 70, 10, 1), (1000, 25, 4, 2)])
def _(N, u, s, i):
    p = [CUM[-2], CUM[-1], Q(34)][i]
    a = N * p / 100
    x = [u + 2 * s, u - s, u + s][i]
    st = [(f"${N}$ батарейны ажиллах хугацаа хэвийн тархалттай, дундаж ${u}$ минут, $\\sigma = {s}$ минут. Эмпирик дүрмээр ойролцоогоор хэдэн батарей ${x}$ минутаас удаан ажиллах вэ?", f"The lifetimes of ${N}$ batteries are normal with mean ${u}$ minutes and $\\sigma = {s}$ minutes. By the empirical rule, about how many batteries last longer than ${x}$ minutes?"),
          (f"${N}$ сурагчийн оноо хэвийн тархалттай, дундаж ${u}$, $\\sigma = {s}$. Эмпирик дүрмээр ойролцоогоор хэдэн сурагч {W(x, 'abl')} бага оноо авсан бэ?", f"The marks of ${N}$ pupils are normal with mean ${u}$ and $\\sigma = {s}$. By the empirical rule, about how many pupils scored less than ${x}$?"),
          (f"${N}$ зорчигчийн замд явах хугацаа хэвийн тархалттай, дундаж ${u}$ минут, $\\sigma = {s}$ минут. Эмпирик дүрмээр ойролцоогоор хэдэн зорчигч ${u}$ ба ${x}$ минутын хооронд явах вэ?", f"The travel times of ${N}$ passengers are normal with mean ${u}$ minutes and $\\sigma = {s}$ minutes. By the empirical rule, about how many passengers travel between ${u}$ and ${x}$ minutes?")][i]
    k = [2, 1, 1][i]
    wk = (f"${x}$ нь дунджаас ${sig(k)}$ зайд байна. Нэг сүүлд $\\frac{{100 - {n_(IN[k])}}}{{2}} = {n_(p)}$ хувь байна.", f"${x}$ is ${sig(k)}$ from the mean. One tail has $\\frac{{100 - {n_(IN[k])}}}{{2}} = {n_(p)}$ percent.") if i < 2 else (f"${x}$ нь дунджаас $\\sigma$ зайд байна. Нэг талд $\\frac{{68}}{{2}} = 34$ хувь байна.", f"${x}$ is $\\sigma$ from the mean. One side has $\\frac{{68}}{{2}} = 34$ percent.")
    calc = f" ${n_(p / 100)} \\cdot {N} = {n_(a)}$."
    return P(*st, m(a), [(m(2 * a), "both-tails" if i < 2 else "not-halved"), (m(N - a), "complement", ("Энэ нь үлдсэн хэсгийн тоо.", "That is the number in the other part.")), (m(p), "percent-not-count", ("Энэ нь хувь. Тоо ширхгийг нь олно.", "That is the percent. Find how many."))],
             (wk[0] + calc, wk[1] + calc), ("Эхлээд хувийг, дараа нь тоог олоорой.", "Find the percent first, then the number."), [eq(f"{N}*{[zx(2, None), zx(None, -1), zx(0, 1)][i]}/100", a), zc(x, u, s, [2, -1, 1][i])])


@E.kind("figure", 2, [((40, 5), (60, 10), (20, 100), 10), ((30, 10), (50, 5), (0, 70), 10), ((100, 20), (140, 10), (40, 190), 20)])
def _(a, b, x, st):
    d = b[0] - a[0]
    g, o = ("A", "B") if a[1] > b[1] else ("B", "A")
    sd = dict(A=a[1], B=b[1])
    return P("Зурагт $A$, $B$ хоёр хэвийн муруй өгөв. Аль муруйн стандарт хазайлт их вэ? $B$ муруйн дундаж $A$ муруйнхаас хэдээр их вэ? Үсэг ба дунджийн зөрүүг, жишээ нь $C,\\ 7$ гэж бичээрэй.", "The figure shows two normal curves, $A$ and $B$. Which curve has the greater standard deviation? By how much is the mean of $B$ greater than the mean of $A$? Write the letter and the difference of the means, for example $C,\\ 7$.",
             let(g, d), [(let(o, d), "tall-is-wide", ("Өндөр, нарийн муруйн утгууд дундаж орчмоо бөөгнөрсөн тул стандарт хазайлт нь бага.", "A tall, narrow curve has its values close to the mean, so its standard deviation is small.")), (let(g, b[0]), "mean-not-difference", ("Энэ тоо нь $B$ муруйн дундаж. Зөрүүг нь олно.", "That number is the mean of $B$. Find the difference.")), (let(g, d // 2), "arith", ("Хоёр оройн хоорондох зайг тэнхлэг дээр дахин тоолоорой.", "Count the distance between the two tops on the axis again."))],
             (f"Дундаж нь оройн доор байна: ${b[0]} - {a[0]} = {d}$. ${g}$ муруй намхан, өргөн тул стандарт хазайлт нь их.", f"Each mean is under the top: ${b[0]} - {a[0]} = {d}$. Curve ${g}$ is lower and wider, so its standard deviation is greater."),
             ("Дундаж нь оройн байрлалыг, стандарт хазайлт нь муруйн өргөнийг тогтооно.", "The mean sets where the top is, and the standard deviation sets the width."), [eq(f"{b[0]}-{a[0]}", d), f"{sd[g]} > {sd[o]}"], fig=bell(*a, others=[b], x=x, step=st))


@E.kind("reverse", 2, [(42, 58, 1), (20, 44, 2), (4.4, 5.6, 3)])
def _(a, b, k):
    u, d = (q_(a) + q_(b)) / 2, q_(b) - q_(a)
    s = d / 2 / k
    return P(f"Хэвийн тархалтын дундаж орчмын ${n_(IN[k])}\\%$ нь хоёр талдаа тэгш хэмтэй, ${n_(a)}$ ба ${n_(b)}$ хоёрын хооронд байна. Эмпирик дүрмээр $\\mu$ ба $\\sigma$-г олоорой.", f"The middle ${n_(IN[k])}\\%$ of a normal distribution lies symmetrically between ${n_(a)}$ and ${n_(b)}$. Use the empirical rule to find $\\mu$ and $\\sigma$.",
             ms(u, s), [(ms(u, 2 * s), "wrong-step", ("Энэ интервал дунджийн хоёр талыг хамарна. Нэг талын зайг авна.", "The interval covers both sides of the mean. Use one side.")), (ms(a, s), "from-wrong-point", ("Дундаж нь зүүн зах биш, хоёр захын гол.", "The mean is not the left end but the middle.")), (ms(u, s / 2), "wrong-step", ("Хэт бага байна. Дунджаас зах хүртэл хэдэн стандарт хазайлт байхыг шалгаарай.", "That is too small. Check how many standard deviations it is from the mean to the end."))],
             (f"$\\mu = \\frac{{{n_(a)} + {n_(b)}}}{{2}} = {n_(u)}$. Дунджаас зах хүртэл ${sig(k)} = {n_(d / 2)}$" + (f", $\\sigma = {n_(s)}$." if k > 1 else "."), f"$\\mu = \\frac{{{n_(a)} + {n_(b)}}}{{2}} = {n_(u)}$. From the mean to the end is ${sig(k)} = {n_(d / 2)}$" + (f", so $\\sigma = {n_(s)}$." if k > 1 else ".")),
             ("Хоёр захын дундах тоог олоорой.", "Find the number halfway between the two ends."), [zc(a, u, s, -k), zc(b, u, s, k)])


@E.kind("explain", 2, [(60, 75, 35, 0), (100, 88, 30, 1), (20, 26, 10, 2)])
def _(u, x, p, i):
    r = 2 * u - x
    a = [50 - p, 2 * p, 100 - 2 * p][i]
    st = [(f"Утгуудын ${p}\\%$ нь ${u}$ ба ${x}$ хоёрын хооронд байна. Хэдэн хувь нь {W(x, 'abl')} их вэ?", f"${p}\\%$ of the values lie between ${u}$ and ${x}$. What percent are greater than ${x}$?"),
          (f"Утгуудын ${p}\\%$ нь ${x}$ ба ${u}$ хоёрын хооронд байна. Хэдэн хувь нь ${x}$ ба ${r}$ хоёрын хооронд байх вэ?", f"${p}\\%$ of the values lie between ${x}$ and ${u}$. What percent lie between ${x}$ and ${r}$?"),
          (f"Утгуудын ${p}\\%$ нь {W(x, 'abl')} их. Хэдэн хувь нь ${r}$ ба ${x}$ хоёрын хооронд байх вэ?", f"${p}\\%$ of the values are greater than ${x}$. What percent lie between ${r}$ and ${x}$?")][i]
    one = ("Дунджийн зөвхөн нэг талыг авчээ.", "Only one side of the mean was used.")
    w = [[(100 - p, ("Дунджаас дээш $100\\%$ биш, $50\\%$ байна.", "There are $50\\%$ above the mean, not $100\\%$.")), (p, ("Өгсөн хувийг давтжээ. Дунджаас дээш нийт хэдэн хувь байдаг вэ?", "That repeats the given percent. How much is above the mean in all?")), (100 - 2 * p, ("Хоёр сүүлийг нийлүүлжээ. Нэгийг нь асуусан.", "That is both tails together. Only one is asked for."))],
         [(p, one), (100 - 2 * p, ("Энэ нь гадна үлдэх хувь.", "That is the percent outside.")), (50 - p, ("Энэ нь нэг сүүлийн хувь.", "That is the percent in one tail."))],
         [(100 - p, ("Нөгөө сүүлийг хасаагүй байна.", "The other tail was not taken away.")), (50 - p, one), (2 * p, ("Энэ нь хоёр сүүлийн хувь.", "That is the percent in the two tails."))]][i]
    wk = [(f"Дунджаас дээш $50\\%$ байна: $50 - {p} = {a}$.", f"There are $50\\%$ above the mean: $50 - {p} = {a}$."), (f"${x}$ ба ${r}$ дунджаас ижил зайтай тул нөгөө талд ч ${p}\\%$: $2 \\cdot {p} = {a}$.", f"${x}$ and ${r}$ are equally far from the mean, so there is ${p}\\%$ on the other side too: $2 \\cdot {p} = {a}$."), (f"${r}$ ба ${x}$ дунджаас ижил зайтай тул сүүл бүрд ${p}\\%$: $100 - 2 \\cdot {p} = {a}$.", f"${r}$ and ${x}$ are equally far from the mean, so each tail has ${p}\\%$: $100 - 2 \\cdot {p} = {a}$.")][i]
    return P(f"Хэвийн тархалтын дундаж ${u}$. {st[0]}", f"A normal distribution has mean ${u}$. {st[1]}", pc(a), [(pc(v), "wrong-zone", y) for v, y in w], wk, ("Стандарт хазайлт хэрэггүй. Тэгш хэмийг ашиглаарай.", "You do not need the standard deviation. Use symmetry."), [f"Eq({[f'50-{p}', f'2*{p}', f'100-2*{p}'][i]}, {a})", f"Eq({u}-{r}, {x}-{u})"])


@E.kind("figure", 3, [((2, 4, 18, 20, 4, 2), 2, 22, 50, 10), ((2, 10, 28, 30, 8, 2), 2, 32, 160, 10), ((4, 12, 32, 40, 8, 4), 4, 44, 24, 4)])
def _(cs, ys, top, u, s):
    n, k = sum(cs), cs[2] + cs[3]

    def o(c):
        return pr(Q(100 * c, n), abs(Q(100 * c, n) - 68))
    p = Q(100 * k, n)
    d = abs(p - 68)
    x0 = u - 3 * s
    fig = rects([(x0 + i * s, x0 + (i + 1) * s, c) for i, c in enumerate(cs)], (x0, u + 3 * s), (0, top), s, ys, ("Утга", "Value"), ("Хэмжилтийн тоо", "Readings"))
    return P(f"Гистограммд ${n}$ хэмжилтийг үзүүлэв, $\\mu = {u}$, $\\sigma = {s}$. Хэмжилтийн хэдэн хувь нь дунджаас $1\\sigma$ зайнд багтсан бэ? Энэ нь хэвийн загварын $68\\%$-иас хэдэн нэгж хувиар зөрөх вэ? Хоёр тоог энэ дарааллаар бичээрэй.", f"The histogram shows ${n}$ readings with $\\mu = {u}$ and $\\sigma = {s}$. What percent of them lie within $1\\sigma$ of the mean? By how many percentage points does this differ from the $68\\%$ of the normal model? Write the two numbers in this order.",
             pr(p, d), [(pr(k, abs(k - 68)), "percent-not-count", ("Энэ нь хэмжилтийн тоо. Нийт тоонд хувааж хувь болгоно.", "That is the number of readings. Divide by the total to get a percent.")), (o(cs[3]), "one-side-only", ("Дунджийн зөвхөн баруун талыг авчээ.", "Only the right side of the mean was used.")), (o(k + cs[1] + cs[4]), "wrong-step", ("Дунджаас $2\\sigma$ зайнд багтах дөрвөн баганыг авчээ.", "This takes the four bars within $2\\sigma$ of the mean.")), (o(cs[2]), "one-side-only", ("Дунджийн зөвхөн зүүн талыг авчээ.", "Only the left side of the mean was used.")), (pr(100 - p, d), "complement", ("Эхний тоо нь $1\\sigma$ зайнаас гадна байгаа хэмжилтийн хувь.", "The first number is the percent of readings outside $1\\sigma$."))],
             (f"${u - s}$ ба ${u + s}$ хоёрын хооронд ${cs[2]} + {cs[3]} = {k}$ хэмжилт байна. $100 \\cdot \\frac{{{k}}}{{{n}}} = {n_(p)}$. Зөрүү ${n_(d)}$.", f"Between ${u - s}$ and ${u + s}$ there are ${cs[2]} + {cs[3]} = {k}$ readings. $100 \\cdot \\frac{{{k}}}{{{n}}} = {n_(p)}$. The difference is ${n_(d)}$."),
             ("$\\mu - \\sigma$ ба $\\mu + \\sigma$ хоёрын хооронд аль баганууд байна вэ?", "Which bars lie between $\\mu - \\sigma$ and $\\mu + \\sigma$?"), [eq(f"100*({cs[2]}+{cs[3]})/({'+'.join(map(str, cs))})", p), eq(f"Abs({S(p)}-68)", d)], fig=fig)


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Хэвийн загвартай хоёр чиглэлд ажиллах", "The normal model in both directions"),
          ("Утгаас $z$ утга, дараа нь хувь руу явна, эсвэл урвуугаар нь. Эмпирик дүрэм: $1\\sigma$ зайнд $68\\%$, $2\\sigma$ зайнд $95\\%$, $3\\sigma$ зайнд $99.7\\%$ багтана.", "Go from a value to $z$ and then to a percent, or back again. The empirical rule: $68\\%$ lies within $1\\sigma$, $95\\%$ within $2\\sigma$ and $99.7\\%$ within $3\\sigma$."),
          ("Утгаас хувь, перцентиль руу, мөн хувиас утга руу шилжих.", "Go from a value to a percent or percentile, and from a percent back to a value."),
          ("Перцентиль нь тухайн утгаас доош байгаа хувь. $z = 1$ бол $50 + 34 = 84$, $z = 2$ бол $50 + 47.5 = 97.5$.", "A percentile is the percent below a value. For $z = 1$ it is $50 + 34 = 84$ and for $z = 2$ it is $50 + 47.5 = 97.5$."))


@FF.kind("direct", 1, [(58, 50, 8), (31, 45, 7), (700, 500, 100)])
def _(x, u, s):
    z = int(z_(x, u, s))
    v = CUM[z]
    o = {1: Q(68), -2: Q(5), 2: Q(95)}[z]
    third = {1: 2, -2: -1, 2: 1}[z]
    wk = {1: "50 + 34 = 84", -2: "50 - 47.5 = 2.5", 2: "50 + 47.5 = 97.5"}[z]
    return P(f"Онооны тархалт хэвийн, $\\mu = {u}$, $\\sigma = {s}$. ${x}$ оноо хэд дэх перцентильд харгалзах вэ? Эмпирик дүрмээр олоод тоог нь бичээрэй.", f"Scores are normal with $\\mu = {u}$ and $\\sigma = {s}$. What percentile is a score of ${x}$? Use the empirical rule and write the number.",
             m(v), [(m(o), "two-sided-percent", ("Хоёр талыг хамарсан хувийг авчээ. Перцентильд утгаас доош байгаа бүх хувийг тооцно.", "This is a percent that covers both sides. A percentile counts everything below the value.")), (m(100 - v), "complement", ("Энэ нь утгаас дээш байгаа хувь. Перцентиль доош байгааг тооцно.", "That is the percent above. A percentile counts what is below.")), (m(CUM[third]), "wrong-step", (f"Энэ нь $z = {third}$ үеийн перцентиль.", f"That is the percentile for $z = {third}$."))],
             (f"$z = {zw(x, u, s)}$. ${wk}$.",) * 2, ("$z$ утгыг олоод, утгаас доош хэдэн хувь байгааг бодоорой.", "Find $z$, then work out the percent below the value."), [zc(x, u, s, z), eq(cx(z), v)])


@FF.kind("reverse", 2, [(60, 12, 1, 16, 0), (500, 100, 2, 2.5, 0), (15, 0.8, -1, 16, 1)])
def _(u, s, z, p, i):
    x = u + z * q_(s)
    st = [(f"Шалгалтын оноо хэвийн тархалттай, $\\mu = {u}$, $\\sigma = {n_(s)}$. Хамгийн өндөр оноотой ойролцоогоор ${n_(p)}\\%$ нь шагнал авна. Шагнал авах хамгийн бага оноог эмпирик дүрмээр олоорой.", f"Test scores are normal with $\\mu = {u}$ and $\\sigma = {n_(s)}$. About the top ${n_(p)}\\%$ win a prize. Use the empirical rule to find the lowest score that wins."),
          (f"Гүйгчдийн хугацаа хэвийн тархалттай, $\\mu = {u}$ секунд, $\\sigma = {n_(s)}$ секунд. Хамгийн хурдан ойролцоогоор ${n_(p)}\\%$ нь дараагийн шатанд гарна. Дараагийн шатанд гарах хамгийн удаан хугацаа хэдэн секунд болохыг эмпирик дүрмээр олоорой.", f"Runners’ times are normal with $\\mu = {u}$ seconds and $\\sigma = {n_(s)}$ seconds. About the fastest ${n_(p)}\\%$ go to the next round. Use the empirical rule to find the slowest time, in seconds, that goes through.")][i]
    ot = (3 - abs(z)) * (1 if z > 0 else -1)
    return P(*st, m(x), [(m(2 * u - x), "other-side", ("Нөгөө сүүлийг авчээ. Өндөр оноо дунджаас дээш байна.", "This is the other tail. High scores are above the mean.") if i == 0 else ("Нөгөө сүүлийг авчээ. Хурдан гүйгчийн хугацаа дунджаас бага.", "This is the other tail. A fast runner’s time is below the mean.")), (m(u + ot * q_(s)), "wrong-step"), (m(u), "wrong-zone", ("Дундаж нь $50\\%$-ийг тусгаарлана.", "The mean cuts off $50\\%$."))],
             (f"Энэ сүүлд ${n_(p)}\\%$ байгаа тул хил нь $z = {z}$. $x = {u} + {b_(z)} \\cdot {n_(s)} = {n_(x)}$.", f"This tail has ${n_(p)}\\%$, so its edge is at $z = {z}$. $x = {u} + {b_(z)} \\cdot {n_(s)} = {n_(x)}$."),
             (f"Хоёр сүүл тус бүрд ${n_(p)}\\%$ байвал дунд нь хэдэн хувь үлдэх вэ?", f"If each of the two tails has ${n_(p)}\\%$, how much is left in the middle?"), [zc(x, u, s, z), eq(zx(z, None) if z > 0 else cx(z), p)])


@FF.kind("multi-step", 2, [(30, 5, -1, 2, 0), (180, 10, -3, 1, 1), (40, 6, 1, 3, 2)])
def _(u, s, a, b, i):
    v = zone(a, b)
    lo, hi = u + a * s, u + b * s
    st = [("Автобусаар явах хугацаа (минут)", "Bus journeys, in minutes, are"), ("Боовны жин (грамм)", "The weights of some buns, in grams, are"), ("Дуудлагын хугацаа (секунд)", "The lengths of some calls, in seconds, are")][i]
    parts = ["34 + 47.5 = 81.5", "49.85 + 34 = 83.85", "49.85 - 34 = 15.85"][i]
    opp = ("Хасахын оронд нэмнэ: хоёр хил дунджийн хоёр талд байна.", "Add, do not subtract: the limits are on opposite sides of the mean.")
    w = [[(95, "two-sided-percent", ("Энэ нь хоёр талдаа $2\\sigma$ хүртэлх хувь. Доод хил нь ердөө $1\\sigma$ зайд байна.", "That is $2\\sigma$ on both sides. The lower limit is only $1\\sigma$ away.")), (Q(95, 2), "one-side-only", ("Дунджаас дээш хэсгийг л авчээ.", "Only the part above the mean was used.")), (Q(27, 2), "wrong-zone", opp)],
         [(Q(997, 10), "two-sided-percent", ("Энэ нь хоёр талдаа $3\\sigma$ хүртэлх хувь. Дээд хил нь ердөө $1\\sigma$ зайд байна.", "That is $3\\sigma$ on both sides. The upper limit is only $1\\sigma$ away.")), (Q(4985, 100), "one-side-only", ("Дунджаас доош хэсгийг л авчээ.", "Only the part below the mean was used.")), (Q(1585, 100), "wrong-zone", opp)],
         [(Q(317, 10), "not-halved", ("Ялгаврыг хагаслаагүй байна. Энэ нь хоёр талыг нийлүүлсэн хувь.", "The difference was not halved. That is both sides together.")), (Q(8385, 100), "wrong-zone", ("Хоёр хил дунджийн нэг талд байгаа тул нэмэхгүй, хасна.", "Both limits are on the same side of the mean, so subtract instead of adding.")), (16, "wrong-zone", ("$3\\sigma$-аас цааш байгаа хэсгийг хасаагүй байна.", "The part beyond $3\\sigma$ was not taken away."))]][i]
    return P(f"{st[0]} хэвийн тархалттай, $\\mu = {u}$, $\\sigma = {s}$. Эмпирик дүрмээр утгуудын ойролцоогоор хэдэн хувь нь ${lo}$ ба ${hi}$ хоёрын хооронд байх вэ?", f"{st[1]} normal with $\\mu = {u}$ and $\\sigma = {s}$. By the empirical rule, about what percent of the values lie between ${lo}$ and ${hi}$?",
             pc(v), [(pc(q), *r) for q, *r in w], (f"Хилийн $z$ утга ${a}$ ба ${b}$. ${parts}$.", f"The limits have $z$-scores ${a}$ and ${b}$. ${parts}$."), ("Дунджаас хил бүр хүртэлх хувийг тус тусад нь олоорой.", "Find the percent from the mean to each limit separately."), [zc(lo, u, s, a), zc(hi, u, s, b), eq(zx(a, b), v)])


@FF.kind("reverse", 2, [(500, 490, 2, 0), (60, 68, 1, 1), (1000, 1090, 3, 2)])
def _(u, x, k, i):
    p = CUM[-k]
    d = abs(x - u)
    s = Q(d, k)
    st = [(f"Ууттай гурилын жин хэвийн тархалттай, дундаж нь ${u}$ грамм. Уутны ойролцоогоор ${n_(p)}\\%$ нь ${x}$ граммаас хөнгөн.", f"The weights of some bags of flour are normal with mean ${u}$ grams. About ${n_(p)}\\%$ of the bags weigh less than ${x}$ grams."),
          (f"Онооны тархалт хэвийн, дундаж нь ${u}$. Сурагчдын ойролцоогоор ${n_(p)}\\%$ нь {W(x, 'abl')} дээш оноо авсан.", f"Scores are normal with mean ${u}$. About ${n_(p)}\\%$ of the pupils scored more than ${x}$."),
          (f"Чийдэнгийн ажиллах хугацаа хэвийн тархалттай, дундаж нь ${u}$ цаг. Ойролцоогоор ${n_(p)}\\%$ нь ${x}$ цагаас удаан ажилладаг.", f"The lifetimes of some bulbs are normal with mean ${u}$ hours. About ${n_(p)}\\%$ of them last longer than ${x}$ hours.")][i]
    full = (f"Энэ нь ${k}\\sigma$. {W(k, 'dat')} хуваах үлджээ.", f"That is ${k}\\sigma$. It still has to be divided by ${k}$.")
    times = ("Хуваахын оронд үржүүлжээ.", "Multiplied instead of dividing.")
    w = {2: [(d, "not-divided", full), (Q(d, 3), "wrong-step"), (2 * d, "upside-down", times)],
         1: [(Q(d, 2), "wrong-step", ("Нэг сүүлд $16\\%$ байвал хил нь $2\\sigma$ биш, $1\\sigma$ зайд байна.", "With $16\\%$ in one tail the limit is $1\\sigma$ away, not $2\\sigma$.")), (2 * d, "wrong-step", ("Дунджийн хоёр талын зайг нийлүүлжээ.", "This is the distance across both sides of the mean.")), (x, "value-not-spread", ("Энэ нь оноо, тархалт биш.", "That is a score, not a spread."))],
         3: [(d, "not-divided", full), (Q(d, 2), "wrong-step", ("$2\\sigma$-аас цааш нэг сүүлд $2.5\\%$ байдаг. Энд түүнээс хамаагүй бага.", "Beyond $2\\sigma$ one tail has $2.5\\%$. Here it is much less.")), (3 * d, "upside-down", times)]}[k]
    end = (f", $\\sigma = {n_(s)}$.", f", so $\\sigma = {n_(s)}$.") if k > 1 else (".", ".")
    return P(f"{st[0]} Эмпирик дүрмээр стандарт хазайлтыг олоорой.", f"{st[1]} Use the empirical rule to find the standard deviation.", m(s), [(m(v), *r) for v, *r in w],
             (f"Нэг сүүлд ${n_(p)}\\%$ байгаа тул хил нь дунджаас ${sig(k)}$ зайд байна. ${sig(k)} = {d}${end[0]}", f"One tail has ${n_(p)}\\%$, so the limit is ${sig(k)}$ from the mean. ${sig(k)} = {d}${end[1]}"),
             ("Энэ сүүл дунджаас хэдэн стандарт хазайлтын зайнаас эхэлдэг вэ?", "How many standard deviations from the mean does this tail begin?"), [eq(f"(100-{S(IN[k])})/2", p), eq(f"{k}*{S(s)}", d)])


@FF.kind("reverse", 3, [(162, -1, 186, 2, 0), (40, -2, 70, 1, 0), (75, 1, 80, 2, 1)])
def _(a, za, b, zb, i):
    n = zb - za
    s = Q(b - a, n)
    u = a - za * s
    pa, pb = CUM[za], CUM[zb]
    st = (f"Хэвийн тархалтад утгуудын ойролцоогоор ${n_(pa)}\\%$ нь {W(a, 'abl')} бага, ${n_(100 - pb)}\\%$ нь {W(b, 'abl')} их.", f"In a normal distribution about ${n_(pa)}\\%$ of the values are less than ${a}$ and ${n_(100 - pb)}\\%$ are greater than ${b}$.") if i == 0 else (f"Онооны тархалт хэвийн. ${a}$ оноо ойролцоогоор {ord_(pa)}, ${b}$ оноо {ord_(pb)} перцентильд харгалзана.", f"Scores are normal. A score of ${a}$ is at about percentile ${n_(pa)}$ and a score of ${b}$ is at percentile ${n_(pb)}$.")
    calc = (f"${n}\\sigma = {b - a}$, $\\sigma = {n_(s)}$." if n > 1 else f"$\\sigma = {b} - {a} = {n_(s)}$.") + f" $\\mu = {a} - {b_(za)} \\cdot {n_(s)} = {n_(u)}$."
    w = [(ms(Q(a + b, 2), s), "midpoint", ("Хоёр хил дунджаас ижил зайд биш тул дундаж яг голд нь байхгүй.", "The two limits are not equally far from the mean, so the mean is not halfway.") if i == 0 else ("Хоёр оноо дунджийн нэг талд байгаа тул дундаж тэдний голд байхгүй.", "Both scores are on the same side of the mean, so the mean is not between them."))]
    w += [(ms(u, b - a), "wrong-step", (f"Хоёр хилийн зөрүү $\\sigma$ биш, ${n}\\sigma$.", f"The difference of the two limits is ${n}\\sigma$, not $\\sigma$.")), (ms(a, s), "from-wrong-point", (f"${a}$ нь дундаж биш, доод хил. Түүний $z$ утга ${za}$.", f"${a}$ is the lower limit, not the mean. Its $z$-score is ${za}$."))] if i == 0 else [(ms(a, s), "from-wrong-point", (f"${a}$ оноо дундаж биш. Түүний $z$ утга $1$.", f"A score of ${a}$ is not the mean. Its $z$-score is $1$.")), (ms(u, Q(b - a, 2)), "wrong-step", ("Хоёр онооны хооронд яг нэг стандарт хазайлт байна.", "There is exactly one standard deviation between the two scores."))]
    return P(f"{st[0]} Эмпирик дүрмээр $\\mu$ ба $\\sigma$-г олоорой.", f"{st[1]} Use the empirical rule to find $\\mu$ and $\\sigma$.",
             ms(u, s), w, (f"${a}$ нь $z = {za}$, ${b}$ нь $z = {zb}$. {calc}", f"${a}$ is at $z = {za}$ and ${b}$ is at $z = {zb}$. {calc}"),
             ("Хувь бүрийг $z$ утга болгоорой.", "Turn each percent into a $z$-score."), [zc(a, u, s, za), zc(b, u, s, zb), eq(cx(za), pa), eq(cx(zb), pb)])


@FF.kind("compare", 3, [(100, 2, 1, 2, 1000, 0), (20, 0.3, 0.1, 0.3, 1000, 1), (500, 12, 4, 6, 2000, 2)])
def _(u, t, s1, s2, N, i):
    k1, k2 = int(q_(t) / q_(s1)), int(q_(t) / q_(s2))
    p1, p2 = 100 - IN[k1], 100 - IN[k2]
    d = abs(N * (p2 - p1) / 100)
    lo, hi = q_(u) - q_(t), q_(u) + q_(t)
    st = [("Боолтны урт (мм)", "Bolt lengths, in mm,"), ("Хавтангийн зузаан (мм)", "Tile thicknesses, in mm,"), ("Савласан гурилын жин (грамм)", "The weights of flour packs, in grams,")][i]
    return P(f"{st[0]} хэвийн тархалттай, хоёр машинд хоёуланд нь $\\mu = {u}$. $A$ машинд $\\sigma = {n_(s1)}$, $B$ машинд $\\sigma = {n_(s2)}$. ${n_(lo)}$ ба ${n_(hi)}$ хоёрын хооронд ороогүй бүтээгдэхүүнийг гологдол гэнэ. ${N}$ бүтээгдэхүүн тутамд $B$ машин $A$ машинаас ойролцоогоор хэдээр олон гологдол гаргах вэ?", f"{st[1]} are normal, with $\\mu = {u}$ on both machines. Machine $A$ has $\\sigma = {n_(s1)}$ and machine $B$ has $\\sigma = {n_(s2)}$. Anything not between ${n_(lo)}$ and ${n_(hi)}$ is rejected. In every ${N}$ items, about how many more rejects does $B$ make than $A$?",
             m(d), [(m(d / 2), "one-side-only", ("Гологдол хоёр талд хоёуланд нь гарна. Зөвхөн нэг сүүлийг авчээ.", "There are rejects on both sides. Only one tail was used.")), (m(N * p2 / 100), "one-group-only", ("Энэ нь $B$ машины гологдол. $A$ машиныхыг хасна.", "Those are the rejects of $B$. Subtract those of $A$.")), (m(p2 - p1), "percent-not-count", ("Энэ нь хувийн зөрүү. Тоог нь олно.", "That is the difference in percent. Find the number."))],
             (f"Хил нь $A$ машинд ${sig(k1)}$, $B$ машинд ${sig(k2)}$ зайд байна. Гологдол ${n_(p1)}\\%$ ба ${n_(p2)}\\%$. ${n_(N * p2 / 100)} - {n_(N * p1 / 100)} = {n_(d)}$.", f"The limits are ${sig(k1)}$ away on $A$ and ${sig(k2)}$ away on $B$. The rejects are ${n_(p1)}\\%$ and ${n_(p2)}\\%$. ${n_(N * p2 / 100)} - {n_(N * p1 / 100)} = {n_(d)}$."),
             ("Хил машин бүрд хэдэн стандарт хазайлтын зайд байна вэ?", "How many standard deviations away are the limits on each machine?"), [zc(hi, u, s1, k1), zc(hi, u, s2, k2), eq(f"{N}*((100-{S(IN[k2])})-(100-{S(IN[k1])}))/100", d)])


@FF.kind("compare", 3, [(70, 10, 0, 1, 1, 2), (50, 8, 2, 3, -2, -1), (60, 5, -3, -2, 0, 1)])
def _(u, s, a, b, c, d):
    p, q = zone(a, b), zone(c, d)
    X, Y = ("Бат", "Bat"), ("Сараа", "Saraa")
    R_, O_, g = (X, Y, p - q) if p > q else (Y, X, q - p)

    def o(n, v):
        return f"{n[0]}, ${n_(v)}$", f"{n[1]}, ${n_(v)}$"
    return P(f"Онооны тархалт хэвийн, $\\mu = {u}$, $\\sigma = {s}$. Батын оноо {W(u + a * s, 'abl')} ${u + b * s}$, Сараагийнх {W(u + c * s, 'abl')} ${u + d * s}$ болж өсөв. Хэний перцентиль илүү их өссөн бэ? Нөгөөгийнхөөсөө хэдээр илүү өссөнийг нь хамт бичээрэй.", f"Scores are normal with $\\mu = {u}$ and $\\sigma = {s}$. Bat’s score rose from ${u + a * s}$ to ${u + b * s}$ and Saraa’s from ${u + c * s}$ to ${u + d * s}$. Whose percentile rose more? Also write by how much more it rose than the other’s.",
             o(R_, g), [(o(O_, g), "wrong-group", ("Дундаж орчимд хүн олон тул тэнд ижил оноо нэмэхэд илүү олон хүнийг гүйцнэ.", "Most people are near the mean, so the same rise there passes more of them.")), (("адил, $0$", "the same, $0$"), "equal-steps", ("Оноо ижил өссөн ч перцентиль ижил өсөхгүй.", "The scores rose by the same amount, but the percentiles did not.")), (o(O_, min(p, q)), "one-group-only", ("Хоёр өсөлтийг олоод ихээс нь багыг нь хасна.", "Find the two rises and subtract the smaller from the larger."))],
             (f"Батынх ${n_(CUM[b])} - {n_(CUM[a])} = {n_(p)}$, Сараагийнх ${n_(CUM[d])} - {n_(CUM[c])} = {n_(q)}$. Зөрүү ${n_(g)}$.", f"Bat’s rise is ${n_(CUM[b])} - {n_(CUM[a])} = {n_(p)}$ and Saraa’s is ${n_(CUM[d])} - {n_(CUM[c])} = {n_(q)}$. The difference is ${n_(g)}$."),
             ("Дөрвөн онооны перцентилийг тус тусад нь олоорой.", "Find the percentile of each of the four scores."), [eq(zx(a, b), p), eq(zx(c, d), q), eq(f"Abs({zx(a, b)}-{zx(c, d)})", g)])


@FF.kind("figure", 2, [(8, 8), (10, 5), (12, 12)])
def _(u, s):
    k = -(u // s)
    v = CUM[k]
    mid = (50 - v, "wrong-zone", ("Энэ нь $0$ ба дунджийн хоорондох хувь.", "That is the percent between $0$ and the mean."))
    return P(f"Дуудлага хүлээсэн хугацааны дундаж ${u}$ минут, стандарт хазайлт ${s}$ минут. Хэвийн загвар хэрэглэвэл эмпирик дүрмээр сөрөг хугацаанд ойролцоогоор хэдэн хувь ногдох вэ? Энэ хэсгийг зурагт будсан.", f"The time callers wait has mean ${u}$ minutes and standard deviation ${s}$ minutes. If a normal model is used, about what percent falls on negative times by the empirical rule? This part is shaded in the figure.",
             pc(v), [(pc(x[0]), *x[1:]) for x in ((2 * v, "both-tails"), mid, (CUM[{-1: -2, -2: -1}[k]], "wrong-step"))],
             (f"$0$ минутын $z$ утга ${zw(0, u, s)}$. Доош нь $\\frac{{100 - {n_(IN[-k])}}}{{2}} = {n_(v)}$ хувь байна. Хугацаа сөрөг байж чадахгүй тул энэ хувь нь загварын алдаа.", f"For $0$ minutes $z$ is ${zw(0, u, s)}$. Below it lies $\\frac{{100 - {n_(IN[-k])}}}{{2}} = {n_(v)}$ percent. A time cannot be negative, so this percent is an error of the model."),
             ("$x = 0$ үеийн $z$ утгыг олоорой.", "Find the $z$-score of $x = 0$."), [zc(0, u, s, k), eq(cx(k), v)], fig=bell(u, s, (None, 0), xl=("Минут", "Minutes")))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Тоо баримт хэрхэн төөрөгдүүлдэг вэ", "How data misleads"),
         ("Хэнээс асуусан, юутай харьцуулсан, тэнхлэг хаанаас эхэлснийг шалгана.", "Ask who was asked, what it is compared with and where the axis starts."),
         ("График, дундаж, түүвэр, хамаарлын төөрөгдлийг тоогоор илрүүлэх.", "Use numbers to expose a misleading graph, average, sample or link."),
         ("Нийт тоог хүн амд, өөрчлөлтийг анхны утгад харьцуулна. Хамаарал нь шалтгаан гэсэн үг биш.", "Set a count against the population and a change against the first value. A link is not a cause."))


@G.kind("figure", 1, [(90, 100, 120, 130, 10), (60, 80, 100, 110, 10), (45, 50, 70, 75, 5)])
def _(y0, a, b, top, st):
    k, p = Q(b - y0, a - y0), Q(100 * (b - a), a)

    def o(x, q):
        return f"${n_(x)},\\ {n_(q)}\\%$"
    fig = rects([(2, 3, a), (4, 5, b)], (1, 6), (y0, top), 100, st, ("Өнгөрсөн жил, энэ жил", "Last year, this year"), ("Борлуулалт", "Sales"))
    return P("Зүүн багана өнгөрсөн жилийн, баруун багана энэ жилийн борлуулалт. Баруун багана зүүн баганаас хэд дахин өндөр харагдаж байна вэ? Борлуулалт үнэндээ хэдэн хувиар өссөн бэ? Хариуг энэ дарааллаар бичээрэй.", "The left bar shows last year’s sales and the right bar this year’s. How many times as tall as the left bar does the right bar look? By what percent did sales really grow? Write the answers in this order.",
             o(k, p), [(o(k, 100 * (k - 1)), "cropped-axis", ("Хувийг баганын харагдах өндрөөс биш, тэнхлэгийн утгаас бодно.", "Work out the percent from the values on the axis, not from the heights you see.")), (o(Q(b, a), p), "cropped-axis", (f"Энэ нь утгуудын харьцаа. Тэнхлэг {W(y0, 'abl')} эхэлсэн тул харагдах өндрийг тэндээс хэмжинэ.", f"That is the ratio of the values. The axis starts at ${y0}$, so the height you see is measured from there.")), (o(k, Q(100 * b, a)), "whole-not-change", ("Шинэ борлуулалт хуучны хэдэн хувь болохыг олжээ. Өсөлтийг нь олно.", "That is the new sales as a percent of the old. Find the growth."))],
             (f"Харагдах өндөр ${a} - {y0} = {a - y0}$ ба ${b} - {y0} = {b - y0}$, харьцаа нь ${n_(k)}$. Бодит өсөлт $100 \\cdot \\frac{{{b - a}}}{{{a}}} = {n_(p)}$ хувь.", f"The heights seen are ${a} - {y0} = {a - y0}$ and ${b} - {y0} = {b - y0}$, and their ratio is ${n_(k)}$. The real growth is $100 \\cdot \\frac{{{b - a}}}{{{a}}} = {n_(p)}$ percent."),
             ("Босоо тэнхлэг хаанаас эхэлж байна вэ?", "Where does the vertical axis start?"), [eq(f"Rational({b}-{y0},{a}-{y0})", k), eq(f"100*Rational({b}-{a},{a})", p)], fig=fig)


@G.kind("figure", 1, [((20000, 60), (5000, 25)), ((80000, 160), (12000, 36)), ((15000, 90), (40000, 200))])
def _(a, b):
    r = dict(A=Q(1000 * a[1], a[0]), B=Q(1000 * b[1], b[0]))
    g, o = ("A", "B") if r["A"] > r["B"] else ("B", "A")

    def t(*h):
        return table(list(h), [["$A$", m(a[0]), m(a[1])], ["$B$", m(b[0]), m(b[1])]])

    def wk(c, v):
        return f"${c}$: $\\frac{{{v[1]}}}{{{v[0] // 1000}}} = {n_(r[c])}$."
    return P(f"Хоёр хотын хүн ам ба жилд гарсан түймрийн тоог өгөв. $1000$ хүнд ногдох түймэр аль хотод олон бэ? Хотын үсэг ба $1000$ хүнд ногдох түймрийн тоог бичээрэй.{t('Хот', 'Хүн ам', 'Түймэр')}", f"The table gives the population and the number of fires in a year for two towns. Which town has more fires per $1000$ people? Write its letter and the number of fires per $1000$ people.{t('Town', 'People', 'Fires')}",
             let(g, r[g]), [(let(o, r[o]), "wrong-group", ("Энэ хотод хүн амд ногдох түймэр цөөн. Хоёр харьцааг дахин жишээрэй.", "This town has fewer fires for its size. Compare the two rates again.")), (let(o, dict(A=a, B=b)[o][1]), "raw-count", ("Түймрийн нийт тоог шууд жишжээ. Хүн амд нь харьцуулах хэрэгтэй.", "The raw numbers of fires were compared. They have to be set against the population.")), (let(g, r[g] / 10), "wrong-base", ("Энэ нь $100$ хүнд ногдох тоо. $1000$ хүнд ногдохыг олно.", "That is the number per $100$ people. Find it per $1000$."))],
             (f"{wk('A', a)} {wk('B', b)} Хотуудыг түймрийн нийт тоогоор биш, хүн амд харьцуулж жишнэ.", f"{wk('A', a)} {wk('B', b)} Compare the towns by rate, not by the raw number of fires."),
             ("Хот бүрд хэдэн мянган хүн амьдардаг вэ?", "How many thousands of people live in each town?"), [eq(f"1000*Rational({a[1]},{a[0]})", r["A"]), eq(f"1000*Rational({b[1]},{b[0]})", r["B"]), f"{S(r[g])} > {S(r[o])}"])


@G.kind("figure", 2, [((40, 36, 24, 28, 32, 36), 4, 3, 6, 50, 1), ((80, 70, 50, 60), 10, 3, 4, 20, 1), ((20, 30, 40, 35, 30), 5, 3, 5, 25, -1)])
def _(v, st, i, j, p, sgn):
    a, b = v[0], v[-1]
    c = Q(100 * (b - a), a)
    up = c > 0

    def t(q, g):
        return f"${n_(abs(q))}\\%$-иар {'өссөн' if g else 'буурсан'}", f"${n_(abs(q))}\\%$ {'rise' if g else 'fall'}"
    pts = [(n + 1, y) for n, y in enumerate(v)]
    fig = tuple(plane(x=(0, len(v) + 1), y=(0, max(v) + st), points=pts, paths=[pts], data=True, xStep=1, yStep=st, xLabel=("Сар", "Month")[k], yLabel=("Үнэ (мянган төгрөг)", "Price (thousand tugriks)")[k]) for k in (0, 1))
    return P(f"График барааны үнийг сар бүрээр үзүүлэв. Сонинд «${i}$ дугаар сараас ${j}$ дугаар сар хүртэл үнэ ${p}\\%$-иар {'өссөн' if sgn > 0 else 'буурсан'}» гэжээ. Харин графикийн эхнээс төгсгөл хүртэл үнэ хэдэн хувиар өссөн эсвэл буурсан бэ? Хувь ба «өссөн» эсвэл «буурсан» гэсэн үгийг бичээрэй.", f"The graph shows the price of an item month by month. A newspaper says: “From month ${i}$ to month ${j}$ the price {'rose' if sgn > 0 else 'fell'} by ${p}\\%$.” By what percent did the price rise or fall from the start of the graph to its end? Write the percent and the word “rise” or “fall”.",
             t(c, up), [(t(c, not up), "other-side", ("Эхний ба сүүлийн утгыг жишээрэй. Аль нь их вэ?", "Compare the first and the last value. Which is greater?")), (t(p, sgn > 0), "cherry-picked", ("Энэ нь зөвхөн сонины сонгосон хугацаанд хамаарна.", "That is only for the months the newspaper picked.")), (t(Q(100 * (b - a), b), up), "wrong-base", ("Өөрчлөлтийг эцсийн үнэд биш, анхны үнэд харьцуулна.", "Compare the change with the first price, not the last."))],
             (f"Үнэ эхэнд ${a}$, төгсгөлд ${b}$ мянган төгрөг, өөрчлөлт нь ${abs(b - a)}$. $100 \\cdot \\frac{{{abs(b - a)}}}{{{a}}} = {n_(abs(c))}$. Сонин графикийн зөвхөн нэг хэсгийг авчээ.", f"The price starts at ${a}$ and ends at ${b}$ thousand tugriks, a change of ${abs(b - a)}$. $100 \\cdot \\frac{{{abs(b - a)}}}{{{a}}} = {n_(abs(c))}$. The newspaper used only one part of the graph."),
             ("Эхний сарын ба сүүлийн сарын үнийг уншаарай.", "Read the price in the first month and in the last month."), [eq(f"100*Rational({b - a},{a})", c), eq(f"100*Rational({v[j - 1] - v[i - 1]},{v[i - 1]})", sgn * p)], fig=fig)


@G.kind("figure", 2, [(2, 6), (2, 4), (4, 6)])
def _(a, b):
    k = Q(b, a)
    A_ = k * k
    p1, p2 = [(1, 0), (1 + a, 0), (1 + a, a), (1, a)], [(a + 2, 0), (a + 2 + b, 0), (a + 2 + b, b), (a + 2, b)]
    fig = plane(x=(0, a + b + 3), y=(0, b + 1), bare=True, paths=[p1 + p1[:1], p2 + p2[:1]], regions=[p1, p2])
    return P(f"Баригдсан байрны тоо ${n_(k)}$ дахин өсжээ. Сэтгүүлд үүнийг талын урт нь ${n_(k)}$ дахин урт квадратаар дүрслэв. Том квадратын талбай жижгийнхээс хэд дахин их вэ?", f"The number of flats built grew to ${n_(k)}$ times as many. A magazine showed this with a square whose side is ${n_(k)}$ times as long. How many times as large as the small square is the big one in area?",
             m(A_), [(m(k), "length-for-area", ("Энэ нь талуудын харьцаа. Талбай хоёр чиглэлд өснө.", "That is the ratio of the sides. The area grows in two directions.")), (m(A_ - 1), "change-not-ratio", ("Энэ нь зөвхөн нэмэгдсэн хэсэг. Нийт харьцааг олно.", "That is only the extra area. Find the whole ratio.")), (m(k ** 3), "volume-for-area", ("Энэ нь эзлэхүүний харьцаа болно. Талбай хоёр хэмжээстэй.", "That would be a ratio of volumes. Area has two dimensions."))],
             (f"Талбай нь ${a}^2 = {a * a}$ ба ${b}^2 = {b * b}$. $\\frac{{{b * b}}}{{{a * a}}} = {n_(A_)}$. Иймд зураг ${n_(k)}$ дахин өсөлтийг ${n_(A_)}$ дахин мэт харагдуулна.", f"The areas are ${a}^2 = {a * a}$ and ${b}^2 = {b * b}$. $\\frac{{{b * b}}}{{{a * a}}} = {n_(A_)}$. So the picture makes a growth of ${n_(k)}$ times look like ${n_(A_)}$ times."),
             ("Квадрат бүрийн доторх нүдийг тоолоорой.", "Count the small squares inside each square."), [eq(f"Rational({b}**2,{a}**2)", A_)], fig=fig)


@G.kind("modelling", 2, [(2, 10000, 50, 40000, 1), (1, 5000, 100, 30000, 1), (5, 1000, 40, 2000, -1)])
def _(r, per, p, N, sgn):
    base = Q(r * N, per)
    a = base * p / 100
    v = ("өссөн", "has risen", "олон", "more") if sgn > 0 else ("буурсан", "has fallen", "цөөн", "fewer")
    return P(f"Мэдээний гарчиг: «Өвчлөх эрсдэл ${p}\\%$-иар {v[0]}». Өмнө нь ${n_(per)}$ хүн тутмын ${r}$ нь өвчилдөг байв. ${n_(N)}$ хүнтэй хотод өмнөхөөс хэдэн хүнээр {v[2]} өвчлөх вэ?", f"A headline says: “The risk of illness {v[1]} by ${p}\\%$.” Before, ${r}$ in every ${n_(per)}$ people became ill. In a town of ${n_(N)}$ people, how many {v[3]} people become ill than before?",
             m(a), [(m(Q(p * N, 100)), "wrong-base", (f"${p}\\%$ нь хотын хүн амаас биш, өмнө өвчилдөг байсан хүний тооноос авах хувь.", f"The ${p}\\%$ is of the earlier number of cases, not of the whole town.")), (m(base + sgn * a), "whole-not-change", ("Энэ нь одоо өвчлөх хүний нийт тоо. Өөрчлөлтийг нь олно.", "That is the total number of cases now. Find the change.")), (m(Q(r * p, 100)), "not-scaled", (f"Энэ нь ${n_(per)}$ хүнд ногдох өөрчлөлт. Хотын хүн амд шилжүүлнэ.", f"That is the change for ${n_(per)}$ people. Scale it to the town."))],
             (f"Хотод өмнө нь ${n_(base)}$ хүн өвчилдөг байв. ${n_(base)} \\cdot {n_(Q(p, 100))} = {n_(a)}$. Том хувь цөөн хүнийг илэрхийлж болно.", f"In the town ${n_(base)}$ people became ill before. ${n_(base)} \\cdot {n_(Q(p, 100))} = {n_(a)}$. A large percent can stand for few people."),
             ("Хотод өмнө нь хэдэн хүн өвчилдөг байсан бэ?", "How many people in the town became ill before?"), [eq(f"Rational({r}*{N},{per})*Rational({p},100)", a)])


@G.kind("multi-step", 3, [(40, 30, 24), (200, 120, 90), (50, 40, 30)])
def _(n, r, y):
    lo, sm, hi = Q(100 * y, n), Q(100 * y, r), Q(100 * (y + n - r), n)

    def o(a, b):
        return f"${n_(a)}\\%,\\ {n_(b)}\\%$"
    return P(f"Дэлгүүр ${n}$ худалдан авагчаас санал асуухад ${r}$ нь хариулж, тэдний ${y}$ нь сэтгэл хангалуун гэжээ. Үлдсэн хүмүүсийн бодлыг мэдэхгүй. Бүх ${n}$ хүний хамгийн багадаа хэдэн хувь нь, хамгийн ихдээ хэдэн хувь нь сэтгэл хангалуун байж болох вэ? Хариуг энэ дарааллаар бичээрэй.", f"A shop asked ${n}$ customers for their opinion. ${r}$ answered, and ${y}$ of these were satisfied. Nobody knows what the others think. What are the least and the greatest possible percents of satisfied people among all ${n}$? Write them in this order.",
             o(lo, hi), [(o(lo, sm), "biased-sample", ("Хариулаагүй хүмүүс бүгд сэтгэл хангалуун байж ч болно.", "The people who did not answer could all be satisfied.")), (o(sm, hi), "biased-sample", ("Хариулаагүй хүмүүс бүгд сэтгэл дундуур байж ч болно.", "The people who did not answer could all be dissatisfied.")), (o(lo, 100), "answers-ignored", (f"Хариулснаас ${r - y}$ нь сэтгэл хангалуун биш тул $100\\%$ болохгүй.", f"${r - y}$ of those who answered were not satisfied, so it cannot be $100\\%$."))],
             (f"Хариулаагүй хүн ${n - r}$. Бүгд сэтгэл дундуур бол $100 \\cdot \\frac{{{y}}}{{{n}}} = {n_(lo)}$, бүгд сэтгэл хангалуун бол $100 \\cdot \\frac{{{y + n - r}}}{{{n}}} = {n_(hi)}$.", f"${n - r}$ people did not answer. If all of them are dissatisfied, $100 \\cdot \\frac{{{y}}}{{{n}}} = {n_(lo)}$. If all are satisfied, $100 \\cdot \\frac{{{y + n - r}}}{{{n}}} = {n_(hi)}$."),
             ("Хариулаагүй хүмүүсийн хувьд хамгийн муу, хамгийн сайн тохиолдлыг авч үзээрэй.", "Take the worst case and the best case for those who did not answer."), [eq(f"100*Rational({y},{n})", lo), eq(f"100*Rational({y}+{n}-{r},{n})", hi)])


@G.kind("figure", 3, [(8, 2, 20, 60), (15, 5, 30, 50), (7, 3, 20, 70)])
def _(a, b, p, q):
    n = a + b
    s, l = Q(a * p + b * q, n), Q(b * p + a * q, n)
    d = l - s

    def t(*h):
        return table(list(h), [["$1$", m(a), m(b), m(p)], ["$5$", m(b), m(a), m(q)]])
    return P(f"Хоёр ангиас уншлагын шалгалт авав. Хүснэгтэд хүүхдийн тоо ба дундаж оноог өгөв. Анги дотроо гутлын хэмжээнээс үл хамааран дундаж оноо ижил. Том гуталтай бүх хүүхдийн дундаж оноо жижиг гуталтай бүх хүүхдийнхээс хэдээр их вэ?{t('Анги', 'Жижиг гуталтай', 'Том гуталтай', 'Дундаж оноо')}", f"Two classes took a reading test. The table gives the numbers of children and the mean marks. Inside each class the mean mark is the same for small and large shoes. By how much is the mean mark of all children with large shoes greater than that of all children with small shoes?{t('Grade', 'Small shoes', 'Large shoes', 'Mean mark')}",
             m(d), [("$0$", "third-factor", ("Анги тус бүр дотроо зөрүү $0$. Харин хоёр ангийг нийлүүлэхэд зөрүү гарна.", "The gap is $0$ inside each class. It appears when the classes are put together.")), (m(q - p), "groups-mixed", ("Энэ нь хоёр ангийн дунджийн зөрүү. Гутлын бүлэг бүрд хоёр ангийн хүүхэд бий.", "That is the gap between the classes. Each shoe group has children from both.")), (m(l), "one-group-only", ("Энэ нь том гуталтай хүүхдүүдийн дундаж. Зөрүүг олно.", "That is the mean for large shoes. Find the difference."))],
             (f"Жижиг: $\\frac{{{a} \\cdot {p} + {b} \\cdot {q}}}{{{n}}} = {n_(s)}$. Том: $\\frac{{{b} \\cdot {p} + {a} \\cdot {q}}}{{{n}}} = {n_(l)}$. Зөрүү ${n_(d)}$. Гуравдагч хүчин зүйл нь нас: том хүүхдийн гутал том бөгөөд уншлага нь сайн.", f"Small: $\\frac{{{a} \\cdot {p} + {b} \\cdot {q}}}{{{n}}} = {n_(s)}$. Large: $\\frac{{{b} \\cdot {p} + {a} \\cdot {q}}}{{{n}}} = {n_(l)}$. The gap is ${n_(d)}$. The third factor is age: older children have larger shoes and read better."),
             ("Гутлын бүлэг бүрийн нийт оноог олоод хүүхдийн тоонд нь хуваагаарай.", "Find the total marks for each shoe group and divide by the number of children."), [eq(f"Rational({b}*{p}+{a}*{q},{n})-Rational({a}*{p}+{b}*{q},{n})", d)])


@G.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    ask = ("Хоёуланг нь зэрэг ихэсгэдэг гуравдагч хүчин зүйлийг нэрлээрэй.", "Name the third factor that makes both of them larger.")
    st = [("Сургууль олонтой хотод зам тээврийн осол ч олон гардаг. Гэвч сургууль нь ослын шалтгаан биш.", "Towns with more schools also have more road accidents, but the schools are not the cause."),
          ("Халуун цай их зарагддаг өдөр айлууд түлш их түлдэг. Гэвч цай нь түлш их түлэхийн шалтгаан биш.", "On days when more hot tea is sold, homes burn more fuel, but the tea is not the cause."),
          ("Бага сургуулийн хүүхдүүдийн дотор өндөр нь илүү олон үг мэддэг. Гэвч өндөр нь үг мэдэхийн шалтгаан биш.", "Among the children of a primary school, the taller ones know more words, but height is not the cause.")][i]
    a = [("хүн амын тоо", "population"), ("хүйтэн цаг агаар", "cold weather"), ("нас", "age")][i]
    w = [[(("замын чанар", "road quality"), ("Замын чанар сургуулийн тоог ихэсгэхгүй.", "Road quality does not make the number of schools larger.")), (("жолоочийн туршлага", "drivers’ experience"), ("Жолоочийн туршлага сургуулийн тоонд нөлөөлөхгүй.", "Drivers’ experience does not affect the number of schools.")), (("сургуулийн барилгын хэмжээ", "size of the school buildings"), ("Барилгын хэмжээ ослыг ихэсгэхгүй.", "The size of the buildings does not make accidents more frequent."))],
         [(("цайны үнэ", "price of tea"), ("Цайны үнэ айлын түлшинд нөлөөлөхгүй.", "The price of tea does not affect the fuel burned at home.")), (("түлшний чанар", "fuel quality"), ("Түлшний чанар цайны борлуулалтыг ихэсгэхгүй.", "Fuel quality does not increase the sale of tea.")), (("дэлгүүрийн тоо", "number of shops"), ("Дэлгүүрийн тоо өдөр бүр өөрчлөгдөхгүй, түлшинд ч нөлөөлөхгүй.", "The number of shops does not change from day to day and does not affect fuel."))],
         [(("ангийн хүүхдийн тоо", "class size"), ("Ангийн хүүхдийн тоо өндрийг нэмэхгүй.", "Class size does not make children taller.")), (("уншсан номын тоо", "number of books read"), ("Ном үгийн санг нэмэх ч өндрийг нэмэхгүй.", "Books add words but not height.")), (("гутлын хэмжээ", "shoe size"), ("Гутлын хэмжээ үгийн санг нэмэхгүй. Түүнийг ч өөр хүчин зүйл ихэсгэдэг.", "Shoe size does not add words. Another factor makes it larger too."))]][i]
    ex = [("Хүн ам олонтой хотод сургууль ч, машин ч, осол ч олон байна.", "A town with more people has more schools, more cars and more accidents."), ("Хүйтэн өдөр хүмүүс халуун цай их ууж, гэрээ их халаана.", "On a cold day people drink more hot tea and heat their homes more."), ("Насаар ах хүүхэд илүү өндөр бөгөөд илүү олон үг сурсан байна.", "Older children are taller and have learned more words.")][i]
    return P(f"{st[0]} {ask[0]}", f"{st[1]} {ask[1]}", a, [(o, "third-factor", y) for o, y in w], ex, ("Юу өөрчлөгдвөл хоёулаа зэрэг өсөх вэ?", "What change would make both of them grow together?"), None)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдаа олох ба нийлмэл бодлого", "Find the mistake and mixed problems"),
         ("Бодолтод алдаа байвал засна. Бусад бодлогод хэд хэдэн алхам хэрэгтэй.", "Where there is a mistake, correct it. The other problems need several steps."),
         ("Алдааг олж засах, төв, тархалт, хэвийн загварыг хослуулан хэрэглэх.", "Find and correct mistakes, and combine centre, spread and the normal model."),
         ("Хэвийн тархалтын $68\\%$ нь $1\\sigma$, $95\\%$ нь $2\\sigma$, $99.7\\%$ нь $3\\sigma$ зайнд багтана.", "A normal distribution has $68\\%$ within $1\\sigma$, $95\\%$ within $2\\sigma$ and $99.7\\%$ within $3\\sigma$."))


@H.kind("find-the-mistake", 2, [(4, 100), (9, 144), (16, 36)])
def _(n, t):
    r, v = math.isqrt(t), Q(t, n)
    s, b = Q(r, math.isqrt(n)), Q(r, n)
    return P(f"${n}$ утгын хазайлтын квадратуудын нийлбэр ${t}$. {BY_N[0]} Болд стандарт хазайлтыг $\\frac{{\\sqrt{{{t}}}}}{{{n}}} = {n_(b)}$ гэж олов. Алдааг засаж, зөв хариуг бичээрэй.", f"The squared deviations of ${n}$ values add up to ${t}$. {BY_N[1]} Bold found the standard deviation as $\\frac{{\\sqrt{{{t}}}}}{{{n}}} = {n_(b)}$. Correct the mistake and write the right answer.",
             m(s), [(m(v), "variance-not-sd"), (m(r), "sum-not-average", (f"{W(n, 'dat')} хуваагаагүй байна.", f"This was not divided by ${n}$.")), (m(v / 2), "halved-not-rooted", ("Дисперсийг хагаслахгүй, язгуур гаргана.", "Do not halve the variance. Take its square root."))],
             (f"Эхлээд дундажлаад, дараа нь язгуур гаргана: $\\sqrt{{\\frac{{{t}}}{{{n}}}}} = {n_(s)}$. Болд хуваахаасаа өмнө язгуур гаргажээ.", f"Average first, then take the root: $\\sqrt{{\\frac{{{t}}}{{{n}}}}} = {n_(s)}$. Bold took the root before dividing."),
             ("Язгуур гаргах, хуваах хоёрын аль нь түрүүлэх вэ?", "Which comes first, the root or the division?"), [eq(f"sqrt(Rational({t},{n}))", s), f"Ne({S(b)}, {S(s)})"])


@H.kind("find-the-mistake", 2, [((-2.4, -0.3, 1.1), 0), ((-2.6, 0.4, 1.9), 1), ((-1.4, 0.6, -0.5), 0)])
def _(zs, far):
    o = sorted(zs, key=abs)
    a, said = (o[-1], max(zs)) if far else (o[0], min(zs))
    w = ("ховор", "most unusual", "Дунджаас хамгийн хол", "furthest from the mean", "хамгийн их", "greatest") if far else ("ердийн", "most ordinary", "Дундажтай хамгийн ойр", "closest to the mean", "хамгийн бага", "least")
    near = ("", "") if far else (", өөрөөр хэлбэл дундажтай хамгийн ойр", ", the one closest to the mean")
    rest = [z for z in zs if z != a]
    return P(f"Гурван утгын $z$ утга ${sep(zs)}$. Дорж «${n_(said)}$ нь {w[4]} тоо учраас хамгийн {w[0]} утгад харгалзана» гэв. Алдааг засаж, хамгийн {w[0]}{near[0]} утгын $z$ утгыг бичээрэй.", f"Three values have $z$-scores ${sep(zs)}$. Dorj says: “${n_(said)}$ is the {w[5]} number, so it belongs to the {w[1]} value.” Correct him and write the $z$-score of the {w[1]} value{near[1]}.",
             m(a), [*[(m(z), "sign-lost", ("$z$ утгын тэмдгийг биш, тэгээс хэр хол байгааг жишээрэй.", "Compare how far each $z$ is from zero, not its sign.")) for z in rest], ("$0$", "wrong-zone", ("$z = 0$ нь дундаж. Энэ нь өгсөн гурвын нэг биш.", "$z = 0$ is the mean. It is not one of the three given."))],
             (f"Тэгээс зай нь ${sep(abs(q_(z)) for z in zs)}$. {w[2]} нь ${n_(a)}$.", f"The distances from zero are ${sep(abs(q_(z)) for z in zs)}$. The one {w[3]} is ${n_(a)}$."),
             ("Сөрөг тэмдэг нь зөвхөн чиглэлийг заана.", "The minus sign only gives the direction."), [f"Abs({S(q_(a))}) {'>' if far else '<'} Abs({S(q_(z))})" for z in rest])


@H.kind("find-the-mistake", 2, [(400, 2, 1), (500, 1, 1), (2000, 2, -1)])
def _(N, k, sd):
    out = 100 - IN[k]
    bad, a = N * out / 100, N * out / 200
    w = ("их", "greater", "+") if sd > 0 else ("бага", "less", "-")
    lim = f"\\mu {w[2]} {sig(k)}"
    return P(f"Хэвийн тархалттай ${N}$ хэмжилтийн хэд нь ${lim}$-аас {w[0]} байхыг Ану ${N} \\cdot {n_(out / 100)} = {n_(bad)}$ гэж тооцов. Алдааг засаж, зөв тоог бичээрэй. {RULE[0]}", f"For ${N}$ readings that are normal, Anu worked out how many are {w[1]} than ${lim}$ as ${N} \\cdot {n_(out / 100)} = {n_(bad)}$. Correct the mistake and write the right number. {RULE[1]}",
             m(a), [(m(N - bad), "complement", (f"Энэ нь дунджаас ${sig(k)}$ зайнд багтах хэмжилтийн тоо.", f"That is the number of readings within ${sig(k)}$ of the mean.")), (m(out / 2), "percent-not-count", ("Энэ нь хувь. Хэмжилтийн тоог олно.", "That is the percent. Find the number of readings.")), (m(N - a), "complement", ("Энэ нь хилийн нөгөө талд байгаа бүх хэмжилт.", "Those are all the readings on the other side of the limit."))],
             (f"${n_(out)}\\%$ нь хоёр сүүлийг нийлүүлсэн хувь. Нэг сүүлд ${n_(out / 2)}\\%$: ${N} \\cdot {n_(out / 200)} = {n_(a)}$.", f"${n_(out)}\\%$ is for both tails together. One tail has ${n_(out / 2)}\\%$: ${N} \\cdot {n_(out / 200)} = {n_(a)}$."),
             (f"Үлдсэн ${n_(out)}\\%$ хаана байрлах вэ?", f"Where does the remaining ${n_(out)}\\%$ lie?"), [eq(f"{N}*{zx(k, None) if sd > 0 else cx(-k)}/100", a)])


@H.kind("find-the-mistake", 2, [(200, 84, 50), (150, 16, 25), (1000, 97.5, 80)])
def _(N, p, T):
    a = N * q_(p) / 100
    f = {84: ("Туяа", "Tuya"), 16: ("Ганаа", "Ganaa"), 97.5: ("Оюу", "Oyu")}[p]
    return P(f"${T}$ асуулттай шалгалтыг ${N}$ сурагч өгөв. {f[0]} {ord_(p)} перцентильд орсон тул «Асуултын ${n_(p)}\\%$-д зөв хариулжээ» гэв. Энэ нь буруу ойлголт. Хэдэн сурагч {f[0]}гаас бага оноо авсан бэ?", f"${N}$ pupils took a test with ${T}$ questions. {f[1]} was at percentile ${n_(p)}$ and said: “I answered ${n_(p)}\\%$ of the questions correctly.” That is a misunderstanding. How many pupils scored less than {f[1]}?",
             m(a), [(m(T * q_(p) / 100), "percentile-as-mark", ("Хувийг асуултын тооноос авчээ. Перцентиль сурагчдыг жишдэг.", "The percent was taken of the questions. A percentile compares pupils.")), (m(N - a), "complement", ("Энэ нь үлдсэн сурагчдын тоо. Бага оноо авсныг нь олно.", "That is the number of the remaining pupils. Find how many scored less.")), (m(p), "percent-not-count", ("Энэ нь хувь. Сурагчийн тоог олно.", "That is the percent. Find the number of pupils."))],
             (f"Перцентиль нь бага оноо авсан сурагчдын хувь: ${n_(q_(p) / 100)} \\cdot {N} = {n_(a)}$.", f"A percentile is the percent of pupils who scored less: ${n_(q_(p) / 100)} \\cdot {N} = {n_(a)}$."),
             ("Перцентиль нь асуултын хувь уу, сурагчдын хувь уу?", "Is a percentile a percent of the questions or of the pupils?"), [eq(f"{N}*{S(q_(p))}/100", a)])


@H.kind("multi-step", 3, [([14, 18, 20, 22, 26], 26), ([14, 9, 9, 9, 9], 14), ([15, 7, 9, 9], 7)])
def _(xs, x):
    u, v = mean(xs), var(xs)
    s = root(v)
    z = z_(x, u, s)
    return P(f"{lst(xs)} гэсэн өгөгдлийн ${x}$ утгын $z$ утгыг олоорой. {BY_N[0]}", f"In the data {lst(xs)}, find the $z$-score of the value ${x}$. {BY_N[1]}",
             m(z), [(m((x - u) / v), "variance-not-sd", ("Дисперст хуваажээ. Язгуурыг нь авах хэрэгтэй.", "This divides by the variance. Take its square root first.")), (m(x - u), "raw-difference"), (m(-z), "sign-lost")],
             (f"$\\mu = {n_(u)}$. Дисперс $\\frac{{{n_(v * len(xs))}}}{{{len(xs)}}} = {n_(v)}$, $\\sigma = {n_(s)}$. $z = {zw(x, u, s)}$.", f"$\\mu = {n_(u)}$. The variance is $\\frac{{{n_(v * len(xs))}}}{{{len(xs)}}} = {n_(v)}$, so $\\sigma = {n_(s)}$. $z = {zw(x, u, s)}$."),
             ("Эхлээд дундаж ба стандарт хазайлтыг олоорой.", "First find the mean and the standard deviation."), [eq(f"({x}-{mx(xs)})/sqrt({vx(xs)})", z)])


@H.kind("compare", 3, [((70, 10), (74, 3), 80), ((60, 8), (64, 4), 76), ((66, 2), (60, 10), 70)])
def _(a, b, t):
    za, zb = int(z_(t, *a)), int(z_(t, *b))
    pa, pb = zone(za, None), zone(zb, None)
    g, o, d = ("A", "B", pa - pb) if pa > pb else ("B", "A", pb - pa)
    return P(f"$A$ ангийн онооны $\\mu = {a[0]}$, $\\sigma = {a[1]}$. $B$ ангийнх $\\mu = {b[0]}$, $\\sigma = {b[1]}$. Хоёулаа хэвийн тархалттай. {W(t, 'abl')} дээш оноо авсан сурагчдын хувь аль ангид их вэ? Ангийн үсэг ба хоёр хувийн зөрүүг бичээрэй. {RULE[0]}", f"Class $A$ has $\\mu = {a[0]}$, $\\sigma = {a[1]}$. Class $B$ has $\\mu = {b[0]}$, $\\sigma = {b[1]}$. Both are normal. Which class has the greater percent of pupils above ${t}$? Write its letter and the difference of the two percents. {RULE[1]}",
             let(g, d), [(let(o, d), "wrong-group", (f"${o}$ ангийн дундаж өндөр ч оноо нь дундаж орчмоо бөөгнөрсөн.", f"Class ${o}$ has the higher mean, but its marks stay close to it.")), (let(g, 2 * d), "both-tails", ("Хоёр сүүлийг нийлүүлж авчээ. Зөвхөн дээд сүүл хэрэгтэй.", "Both tails were used. Only the upper tail is needed.")), (let(g, max(pa, pb)), "one-group-only", (f"Энэ нь ${g}$ ангийн хувь. Зөрүүг олно.", f"That is the percent for class ${g}$. Find the difference."))],
             (f"$A$: $z = {zw(t, *a)}$, дээш нь ${n_(pa)}\\%$. $B$: $z = {zw(t, *b)}$, дээш нь ${n_(pb)}\\%$. Зөрүү ${n_(d)}$.", f"$A$: $z = {zw(t, *a)}$, with ${n_(pa)}\\%$ above. $B$: $z = {zw(t, *b)}$, with ${n_(pb)}\\%$ above. The difference is ${n_(d)}$."),
             (f"${t}$ онооны $z$ утгыг анги бүрд олоорой.", f"Find the $z$-score of ${t}$ in each class."), [eq(zx(za, None), pa), eq(zx(zb, None), pb), zc(t, *a, za), zc(t, *b, zb), eq(f"Abs({S(pa)}-{S(pb)})", d), f"{dict(A=a, B=b)[o][0]} > {dict(A=a, B=b)[g][0]}"])


@H.kind("modelling", 3, [(500, 4, 1.5, 2), (1000, 6, 2.5, 1), (250, 5, 2, 3)])
def _(L, s1, s2, k):
    p = CUM[-k]
    d = k * (q_(s1) - q_(s2))
    m1, m2 = L + k * q_(s1), L + k * q_(s2)
    ot = 1 if k != 1 else 2
    return P(f"Машин саванд шингэн савлана. Савласан шингэний хэмжээ хэвийн тархалттай. Савны ойролцоогоор ${n_(p)}\\%$ нь ${L}$ мл-ээс дутуу байхаар дунджийг тохируулна. Засварын дараа $\\sigma$ нь ${s1}$ мл байснаа ${n_(s2)}$ мл болов. Дутуу савны хувийг хэвээр байлгаад дунджийг хэдэн мл-ээр багасгаж болох вэ? {RULE[0]}", f"A machine fills bottles with normally distributed amounts. The mean is set so that about ${n_(p)}\\%$ of the bottles hold less than ${L}$ ml. After a repair $\\sigma$ falls from ${s1}$ ml to ${n_(s2)}$ ml. By how many ml can the mean be lowered if the percent of such bottles is to stay the same? {RULE[1]}",
             m(d), [(m(m2), "whole-not-change", ("Энэ нь шинэ дундаж. Хэдээр буурсныг олно.", "That is the new mean. Find by how much it fell.")), (m(ot * (q_(s1) - q_(s2))), "wrong-step", ("Хил дунджаас хэдэн стандарт хазайлтын зайд байхыг шалгаарай.", "Check how many standard deviations the limit is from the mean.")), (m(k * q_(s2)), "one-group-only", ("Энэ нь шинэ дундаж хилээс хэдээр их байхыг заана. Хуучин дундажтай жишнэ.", "That is how far the new mean is above the limit. Compare it with the old mean."))],
             (f"Доод сүүлд ${n_(p)}\\%$ байхын тулд дундаж хилээс ${sig(k)}$ дээш байна. Хуучин дундаж ${n_(m1)}$, шинэ нь ${n_(m2)}$, зөрүү нь ${n_(d)}$ мл.", f"To have ${n_(p)}\\%$ in the lower tail, the mean is ${sig(k)}$ above the limit. The old mean is ${n_(m1)}$ and the new one ${n_(m2)}$, a difference of ${n_(d)}$ ml."),
             ("Засварын өмнөх ба дараах дунджийг тус тусад нь олоорой.", "Find the mean before the repair and after it."), [eq(f"(100-{S(IN[k])})/2", p), eq(f"({L}+{k}*{S(q_(s1))})-({L}+{k}*{S(q_(s2))})", d)])


@H.kind("find-the-mistake", 3, [((1, 7), (9, 15)), ((2, 12), (26, 36)), ((2, 18), (14, 30))])
def _(a, b):
    xs = [*a, *b]
    w, v = Q(a[1] - a[0], 2), var(xs)
    s, d, u = root(v), (mean(b) - mean(a)) / 2, mean(xs)
    return P(f"$A$ бүлгийн утгууд ${a[0]}$ ба ${a[1]}$, $B$ бүлгийнх ${b[0]}$ ба ${b[1]}$. Бүлэг бүрийн стандарт хазайлт ${n_(w)}$. Номин «Дөрвөн утгын стандарт хазайлт ч ${n_(w)}$» гэв. Алдааг засаж, зөв хариуг олоорой.", f"Group $A$ has the values ${a[0]}$ and ${a[1]}$, and group $B$ has ${b[0]}$ and ${b[1]}$. Each group has standard deviation ${n_(w)}$. Nomin says: “The standard deviation of all four values is also ${n_(w)}$.” Correct the mistake and find the right answer.",
             m(s), [(m(2 * w), "sd-added", ("Стандарт хазайлтуудыг нэмж болохгүй.", "Standard deviations are not added.")), (m(d), "between-only", ("Энэ нь нийт дундаж бүлгийн дунджаас хэр зөрөхийг заана. Дөрвөн утгын хазайлтыг бодоорой.", "That is how far the overall mean is from each group’s mean. Use the deviations of the four values.")), (m(v), "variance-not-sd")],
             (f"Нийт дундаж ${n_(u)}$. Хазайлтын квадратуудын нийлбэр ${squares(xs)} = {n_(4 * v)}$. Дисперс ${n_(v)}$, $\\sigma = {n_(s)}$. Бүлгүүдийн дундаж өөр тул нийт тархалт их.", f"The overall mean is ${n_(u)}$. The squared deviations add up to ${squares(xs)} = {n_(4 * v)}$. The variance is ${n_(v)}$, so $\\sigma = {n_(s)}$. The group means differ, so the whole is more spread out."),
             ("Дөрвөн утгын нийт дунджийг эхлээд олоорой.", "First find the mean of all four values."), [eq(f"sqrt({vx(xs)})", s), eq(f"sqrt({vx(a)})", w), eq(f"sqrt({vx(b)})", w)])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг нэгтгэнэ.", "Bring several ideas together."),
         ("Дундаж, медиан, стандарт хазайлт, хэвийн загварыг шинэ нөхцөлд хэрэглэх.", "Use the mean, median, standard deviation and normal model in new situations."),
         ("Боломжит тохиолдол бүрийг авч үзэж, хариугаа нөхцөлд буцааж шалгана.", "Consider every possible case and check the answer against the conditions."))


@X.kind("multi-step", 4, [(2, 6, 10), (1, 5, 12), (3, 4, 11)])
def _(a, b, c):
    t = a + b + c
    lo, md, hi = 2 * (a + b) - t, t - 2 * b, 2 * (b + c) - t
    return P(f"${a}$, ${b}$, ${c}$, $x$ дөрвөн тооны дундаж медиантайгаа тэнцүү. $x$-ийн бүх боломжит утгыг багаас нь эхлэн бичээрэй.", f"The mean of the four numbers ${a}$, ${b}$, ${c}$, $x$ equals their median. Write all possible values of $x$, smallest first.",
             pr(lo, md, hi), [(pr(hi), "cases-missed", ("Зөвхөн $x$ хамгийн их байх тохиолдлыг авчээ.", "Only the case where $x$ is the greatest was used.")), (pr(md), "cases-missed", ("$x$ хамгийн бага эсвэл хамгийн их байж ч болно.", "$x$ can also be the least or the greatest number.")), (pr(lo, hi), "cases-missed", ("$x$ голд нь байх тохиолдлыг орхижээ.", "The case where $x$ is in the middle was missed."))],
             (f"Дундаж $\\frac{{{t} + x}}{{4}}$. $x$ хамгийн бага бол медиан ${n_(Q(a + b, 2))}$, $x = {lo}$. $x$ хамгийн их бол медиан ${n_(Q(b + c, 2))}$, $x = {hi}$. $x$ голд нь байвал медиан $\\frac{{{b} + x}}{{2}}$, $x = {md}$. Гурвуулаа нөхцөлөө хангана.", f"The mean is $\\frac{{{t} + x}}{{4}}$. If $x$ is the least, the median is ${n_(Q(a + b, 2))}$ and $x = {lo}$. If $x$ is the greatest, the median is ${n_(Q(b + c, 2))}$ and $x = {hi}$. If $x$ is in the middle, the median is $\\frac{{{b} + x}}{{2}}$ and $x = {md}$. All three fit their cases."),
             ("$x$ хамгийн бага, голд нь, хамгийн их байх гурван тохиолдлыг тусад нь бодоорой.", "Treat three cases: $x$ is the least, in the middle, or the greatest."), [*[eq(mx([a, b, c, x]), med([a, b, c, x])) for x in (lo, md, hi)], f"{lo} < {a}", f"{a} < {md}", f"{md} < {c}", f"{hi} > {c}"])


@X.kind("figure", 4, [((9, 10, 10, 40), (32, 40, 2, 10)), ((18, 20, 24, 80), (64, 80, 4, 20)), ((28, 40, 1, 10), (8, 10, 12, 40))])
def _(a, b):
    n = a[1] + a[3]
    pa, pb = Q(100 * (a[0] + a[2]), n), Q(100 * (b[0] + b[2]), n)
    ra, rb = (Q(100 * a[0], a[1]), Q(100 * a[2], a[3])), (Q(100 * b[0], b[1]), Q(100 * b[2], b[3]))
    bt = "A" if ra[0] > rb[0] else "B"
    g, o, d = ("A", "B", pa - pb) if pa > pb else ("B", "A", pb - pa)
    assert bt == o

    def t(h, x, y, s):
        return table([h, x, y], [[f"${c}$", *(f"${v[i]}$ {s} ${v[i + 1]}$" for i in (0, 2))] for c, v in (("A", a), ("B", b))])
    return P(f"Хоёр тоглогчийн ойроос, холоос шидсэн шидэлтийг хүснэгтэд өгөв. Эхний тоо нь оносон, хоёр дахь нь нийт шидэлт. ${bt}$ тоглогч ойроос ч, холоос ч өндөр хувьтай. Бүх шидэлтийг нийлүүлбэл хэний хувь өндөр вэ? Үсэг ба хоёр хувийн зөрүүг бичээрэй.{t('Тоглогч', 'Ойроос', 'Холоос', '/')}", f"The table gives two players’ shots from near and from far. The first number is the shots scored and the second is all shots. Player ${bt}$ has the higher percent both from near and from far. With all shots put together, who has the higher percent? Write the letter and the difference of the two percents.{t('Player', 'Near', 'Far', '/')}",
             let(g, d), [(let(o, d), "third-factor", ("Бүх шидэлтийг нийлүүлэхэд дараалал эсрэгээр болно.", "When all shots are put together the order turns round.")), (let(o, abs(ra[0] - rb[0])), "third-factor", ("Энэ нь зөвхөн ойрын шидэлтийн зөрүү.", "That is the difference for near shots only.")), (let(g, max(pa, pb)), "one-group-only", (f"Энэ нь ${g}$ тоглогчийн хувь. Зөрүүг олно.", f"That is the percent of player ${g}$. Find the difference."))],
             (f"$A$: $100 \\cdot \\frac{{{a[0]} + {a[2]}}}{{{n}}} = {n_(pa)}$. $B$: $100 \\cdot \\frac{{{b[0]} + {b[2]}}}{{{n}}} = {n_(pb)}$. Зөрүү ${n_(d)}$. ${g}$ тоглогч ихэнхдээ оноход амар ойроос шидсэн.", f"$A$: $100 \\cdot \\frac{{{a[0]} + {a[2]}}}{{{n}}} = {n_(pa)}$. $B$: $100 \\cdot \\frac{{{b[0]} + {b[2]}}}{{{n}}} = {n_(pb)}$. The difference is ${n_(d)}$. Player ${g}$ shot mostly from near, where it is easier to score."),
             ("Тоглогч бүрийн бүх оносон шидэлтийг нийт шидэлтэд нь хуваагаарай.", "For each player divide all scored shots by all shots."), [eq(f"100*Rational({a[0]}+{a[2]},{a[1]}+{a[3]})", pa), eq(f"100*Rational({b[0]}+{b[2]},{b[1]}+{b[3]})", pb), *[f"{S(x)} {'>' if bt == 'A' else '<'} {S(y)}" for x, y in zip(ra, rb)]])


@X.kind("reverse", 4, [(5, 10, 2), (10, 20, 3), (5, 50, 6)])
def _(n, u, s):
    d = s * math.isqrt(n - 1)
    e = Q(d, n - 1)
    wk = f"$d^2 + {n - 1} \\cdot \\frac{{d^2}}{{{(n - 1) ** 2}}} = {n} \\cdot {s * s}$, $d^2 = {d * d}$, $d = {d}$. ${u} + {d} = {u + d}$."
    return P(f"${n}$ тооны дундаж ${u}$, стандарт хазайлт ${s}$. Тэдгээрийн ${n - 1}$ нь хоорондоо тэнцүү, үлдсэн нэг нь бусдаасаа их. Тэр нэг тоог олоорой. {BY_N[0]}", f"${n}$ numbers have mean ${u}$ and standard deviation ${s}$. ${n - 1}$ of them are equal and the remaining one is greater than the rest. Find that one number. {BY_N[1]}",
             m(u + d), [(m(u - d), "other-side", ("Энэ тоо дунджаас бага байна. Хайж буй тоо бусдаасаа их.", "This number is below the mean. The one we want is greater than the rest.")), (m(u + s), "wrong-step", ("Бусад тоо дундажтай ойр байгаа тул энэ тоо нэг стандарт хазайлтаас илүү хол байна.", "The others are close to the mean, so this number is more than one standard deviation away.")), (m(u - e), "one-value-only", ("Энэ нь тэнцүү тоонуудын утга.", "That is the value of the equal numbers."))],
             (f"Их тооны хазайлтыг $d$ гэвэл бусдынх $-\\frac{{d}}{{{n - 1}}}$. {wk}", f"Let the greatest number have deviation $d$. The others have $-\\frac{{d}}{{{n - 1}}}$. {wk}"),
             ("Хазайлтуудын нийлбэр тэг. Бусад тооны хазайлтыг $d$-ээр илэрхийлээрэй.", "The deviations add up to zero. Write the other deviations in terms of $d$."), [eq(mx([u - e] * (n - 1) + [u + d]), u), eq(f"sqrt({vx([u - e] * (n - 1) + [u + d])})", s)])


@X.kind("reverse", 4, [(66, 74, 1, 2), (20, 26, -2, -1), (30, 60, -1, 2)])
def _(a, b, za, zb):
    n = zb - za
    s = Q(b - a, n)
    u = a - za * s
    low = za == -2
    p, t = zone(za, zb), CUM[-2]
    e, ze, f, zf = (a, za, b, zb) if low else (b, zb, a, za)
    end = (f"${n}\\sigma = {b - a}$, " if n > 1 else "") + f"$\\sigma = {n_(s)}$, $\\mu = {n_(u)}$."
    tot = f"${n_(t)} + {n_(p)} = {n_(t + p)}$"
    return P(f"Хэвийн тархалтад утгуудын ойролцоогоор ${n_(p)}\\%$ нь ${a}$ ба ${b}$ хоёрын хооронд, ${n_(t)}\\%$ нь {W(e, 'abl')} {'бага' if low else 'их'} байна. $\\mu$ ба $\\sigma$-г олоорой. {RULE[0]}", f"In a normal distribution about ${n_(p)}\\%$ of the values lie between ${a}$ and ${b}$, and ${n_(t)}\\%$ are {'less' if low else 'greater'} than ${e}$. Find $\\mu$ and $\\sigma$. {RULE[1]}",
             ms(u, s), [(ms(Q(a + b, 2), s), "midpoint", ("Дунджийг хоёр тооны голд авчээ. Хоёр талд гадна нь үлдэх хувь ижил биш.", "This puts the mean halfway between the two numbers. The percents left outside on the two sides are not equal.")), (ms(2 * e - u, s), "other-side", (f"Дунджийг {W(e, 'gen')} нөгөө талд авчээ. ${n_(t)}\\%$ нь сүүл, дундаж тэнд байхгүй.", f"This puts the mean on the other side of ${e}$. The ${n_(t)}\\%$ is a tail, and the mean is not there.")), (ms(u, 2 * s), "wrong-step", ("Хоёр тооны хооронд хэдэн стандарт хазайлт байгааг дахин шалгаарай.", "Check again how many standard deviations there are between the two numbers."))],
             (f"Нэг сүүлд ${n_(t)}\\%$ байгаа тул ${e}$ нь $z = {ze}$. {W(f, 'abl')} {'доош' if low else 'дээш'} {tot} хувь байгаа тул $z = {zf}$. {end}", f"One tail has ${n_(t)}\\%$, so ${e}$ is at $z = {ze}$. {'Below' if low else 'Above'} ${f}$ there is {tot} percent, so $z = {zf}$. {end}"),
             ("Сүүл эхлэх тооны $z$ утгыг эхлээд олоорой. Дараа нь хоёр хувийг нэмээрэй.", "First find $z$ for the number where the tail begins. Then add the two percents."), [zc(a, u, s, za), zc(b, u, s, zb), eq(zx(za, zb), p)])


PARTS = [A, B, C, D, E, FF, G, H, X]
