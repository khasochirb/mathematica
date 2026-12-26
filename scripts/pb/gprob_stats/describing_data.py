# -*- coding: utf-8 -*-
"""Probability and Statistics 9 · Describing data.

Skill: say where data sits and how widely it is spread: mean and median,
quartiles, box plots and fences, the standard deviation, frequency tables,
and the pair of summaries that suits a shape.
What goes wrong: the middle of an unsorted list, the overall median kept in
the halves, fences measured from the median, deviations not squared, n and
n - 1 mixed up, means or deviations of two groups averaged, an outlier
trusted to leave the mean alone.
Can do it: treat the mean as a balance and the median as a place, predict
what a changed value does to every summary, and rebuild missing values,
frequencies or whole groups from summaries.
Every key is also found from raw data or by search in this file. Quartiles
follow the lesson: for an odd number of values the median is in neither half.
"""
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement as cwr, product
from math import isqrt

from bank_kit import WHY, P, Part, Q, S, W, boxplots, curve, dec, nline, plane, rat, table
from chart_kit import box_outliers, distbars, dotplot, hist

UNIT, PREFIX = "describing-data", "pst-dd"
TITLE = ("Өгөгдлийг дүрслэх", "Describing Data")
BLURB = ("Дундаж ба медиан, квартил ба КХД, хайрцган диаграмм ба онцгой утгын хил, стандарт хазайлт, давтамжийн хүснэгт, тархалтын хэлбэр.",
         "Mean and median, quartiles and the IQR, box plots and outlier fences, standard deviation, frequency tables, and shape.")
MASTERY = {
    "skill": ("Өгөгдлийн төв ба тархалтыг олж, нэг утга өөрчлөгдөхөд тэдгээр хэрхэн өөрчлөгдөхийг урьдчилан хэлнэ.",
              "Find the center and the spread of data, and predict how they change when one value changes."),
    "mistakes": [
        ("Эрэмбэлээгүй жагсаалтын голын утгыг медиан гэж авах.", "Taking the middle of an unsorted list as the median."),
        ("Утгын тоо сондгой үед медианыг хоёр хагаст оруулж квартил олох.", "Keeping the median in the halves when the number of values is odd."),
        ("Онцгой утгын хилийг квартилаас биш, медианаас хэмжих.", "Measuring the outlier fences from the median instead of the quartiles."),
        ("Хазайлтыг квадрат зэрэгт дэвшүүлэхгүй нэмэх.", "Adding the deviations without squaring them."),
        ("Хоёр бүлгийн стандарт хазайлтын дунджийг нийт бүлгийнх гэж авах.", "Averaging two standard deviations to get that of the whole group."),
    ],
    "canDo": ("Хураангуй тоонуудаас дутуу утга, давтамж, бүлгийг сэргээж, дундаж, медиан, квартил, стандарт хазайлтын аль нь өөрчлөгдөхийг тайлбарлана.",
              "Rebuild missing values, frequencies or groups from summaries, and explain which of the mean, median, quartiles and standard deviation will change."),
}
WHY.update({
    "unchanged": ("Энэ нь өөрчлөхөөс өмнөх утга.", "That is the value before the change."),
    "median-for-mean": ("Энэ нь медиан. Дундаж биш.", "That is the median, not the mean."),
    "line": ("Энэ мөр хамгийн эхний буруу мөр биш. Мөр бүрийг дээрээс нь эхлэн шалгаарай.", "This is not the first wrong line. Check the lines from the top."),
    "variance": ("Энэ нь дисперс. Квадрат язгуур гаргаагүй байна.", "That is the variance. The square root was not taken."),
    "old-fence": ("Энэ нь утгыг хасахаас өмнөх хил. Квартилуудыг дахин олно.", "That is the fence before the value was removed. Find the quartiles again."),
    "sd-again": ("Хазайлтын квадратуудын нийлбэрийг дахин бодоорой.", "Work out the sum of the squared deviations again."),
})


# --- statistics from raw data ------------------------------------------------
def mean(d):
    return Q(sum(map(Q, d)), len(d))


def med(d):
    d = sorted(map(Q, d))
    k = len(d) // 2
    return d[k] if len(d) % 2 else (d[k - 1] + d[k]) / 2


def five(d):
    d = sorted(map(Q, d))
    k = len(d) // 2
    return d[0], med(d[:k]), med(d), med(d[-k:]), d[-1]


def iqr(d):
    f = five(d)
    return f[3] - f[1]


def var(d, less=0):
    m = mean(d)
    return sum((Q(x) - m) ** 2 for x in d) / (len(d) - less)


def root(v):
    v = Q(v)
    r = Q(isqrt(v.p), isqrt(v.q))
    assert r * r == v, ("not a perfect square", v)
    return r


def flat(f):
    return [v for v, c in f.items() for _ in range(c)]


# --- writing -----------------------------------------------------------------
def t(v):
    """A decimal when it ends, else a fraction."""
    v = Q(v)
    q = v.q
    for p in (2, 5):
        while q % p == 0:
            q //= p
    return dec(v) if q == 1 else rat(v)


def n(v):
    return f"${t(v)}$"


def sq(v):
    """The square root of v: a number when it comes out, else a root."""
    v = Q(v)
    a, b = isqrt(v.p), isqrt(v.q)
    return n(Q(a, b)) if a * a == v.p and b * b == v.q else f"$\\sqrt{{{t(v)}}}$"


def tup(*v):
    return "$(" + ",\\ ".join(map(t, v)) + ")$"


def lst(d):
    return ", ".join(n(x) for x in d)


def cell(d):
    return "$" + ",\\ ".join(t(x) for x in d) + "$"


def plus(d):
    return " + ".join(f"({t(x)})" if Q(x) < 0 else t(x) for x in d)


def eq(a, b):
    return f"Eq({a}, {S(b)})"


def add(d):
    return "(" + "+".join(f"({S(x)})" for x in d) + ")"


def th(k):
    """The place of a value: 2 дахь, 4 дэх."""
    return f"${k}$ {'дэх' if W(k, 'abl')[-2] in 'эө' else 'дахь'}"


def signed(v):
    return f"$+{v}$" if v > 0 else f"${v}$"


DIV = ("Стандарт хазайлтыг олохдоо $n$-д хуваана.", "For the standard deviation divide by $n$.")
HALF = ("Утгын тоо сондгой үед медианыг аль ч хагаст оруулахгүй.", "When the number of values is odd, the median belongs to neither half.")
MEDH = ("$Q_1$, $Q_3$ нь доод, дээд хагасын медиан.", "$Q_1$ and $Q_3$ are the medians of the lower and upper halves.")
RULE = (f"{MEDH[0]} {HALF[0]}", f"{MEDH[1]} {HALF[1]}")
LET = "ABCD"


def odd(k, full=False):
    """The quartile rule for k values. full = the whole rule, outside part C."""
    u = (RULE if full else HALF) if k % 2 else MEDH
    return f" {u[0]}", f" {u[1]}"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Дундаж бол тэнцвэрийн цэг", "The mean as a balance point"),
         ("Дундаж өөрчлөгдөх эсэхийг нийлбэрээр нь шалгана.", "To see whether the mean changes, look at the total."),
         ("Дунджийг тэнцвэрийн цэг гэж ойлгож, нийлбэрээр дамжуулан бодох.", "See the mean as a balance point and work through the total."),
         ("Нийлбэр $=$ дундаж $\\cdot$ утгын тоо. Дунджаас авсан хазайлтуудын нийлбэр үргэлж $0$.", "Total $=$ mean $\\cdot$ number of values. The deviations from the mean always add up to $0$."))


@A.kind("direct", 1, [(500, [-4, 7, -2, 12, -3]), (2000, [15, -25, -10, 30, -35]), (800, [12, -8, 20, -4, 10])])
def _(b, d):
    s, k = sum(d), len(d)
    a = mean([b + x for x in d])
    assert a == b + Q(s, k)
    sgn = "+" if s > 0 else "-"
    h = [f"${i + 1}$" for i in range(k)]
    return P(f"Уутанд ${b}$ г гурил хийх ёстой. Хүснэгтэд уут бүрийн масс {W(b, 'abl')} хэдэн граммаар зөрснийг бичжээ. Уутны дундаж масс хэдэн грамм бэ?{table(['Уут', *h], [['Зөрүү, г', *map(signed, d)]])}",
             f"A bag should hold ${b}$ g of flour. The table shows by how many grams each bag differs from ${b}$. What is the mean mass of a bag in grams?{table(['Bag', *h], [['Difference, g', *map(signed, d)]])}",
             n(a), [(n(b + s), "not-divided", ("Зөрүүнүүдийн нийлбэрийг уутны тоонд хуваагаагүй байна.", "The total of the differences was not divided by the number of bags.")),
                    (n(b - Q(s, k)), "sign", ("Зөрүүний тэмдгийг алджээ.", "The sign of the difference was lost.")),
                    (n(b), "assumed", ("Энэ нь байх ёстой масс. Зөрүүнүүдийн нийлбэр $0$ биш.", "That is the mass it should have. The differences do not add up to $0$."))],
             (f"Зөрүүнүүдийн нийлбэр ${plus(d)} = {s}$. Дундаж зөрүү ${s} \\div {k} = {t(Q(s, k))}$. Дундаж масс ${b} {sgn} {t(abs(Q(s, k)))} = {t(a)}$ г.",
              f"The differences add up to ${plus(d)} = {s}$. The mean difference is ${s} \\div {k} = {t(Q(s, k))}$. The mean mass is ${b} {sgn} {t(abs(Q(s, k)))} = {t(a)}$ g."),
             ("Массуудыг өөрсдийг нь нэмэх шаардлагагүй. Зөрүүнүүдийн дундаж хэд вэ?", "There is no need to add the masses. What is the mean of the differences?"),
             [eq(f"{add([b + x for x in d])}/{k}", a)])


@A.kind("figure", 1, [({2: 1, 4: 2, 5: 3, 6: 2, 9: 1}, 9, 5, 2, 1), ({1: 1, 3: 3, 4: 4, 5: 2, 8: 1}, 1, 4, 8, 1), ({4: 2, 5: 1, 6: 4, 7: 3, 10: 1}, 10, 6, 4, 2)])
def _(f, u, v, w, k):
    a = w + Fr(u - v, k)
    assert a.denominator == 1 and f[u] == 1 and f[w] == k
    a = int(a)
    d, e = flat(f), flat(f)
    e.remove(u), e.append(v)
    for _i in range(k):
        e.remove(w), e.append(a)
    assert mean(d) == mean(e) and a != w
    mv, g, down = abs(u - v), abs(a - w), v < u
    q = (f"${w}$ дээрх ганц цэгийг", f"the only dot at ${w}$") if k == 1 else (f"${w}$ дээрх ${k}$ цэгийг хамтад нь", f"the ${k}$ dots at ${w}$, both together,")
    cnt = ("Хөдлөх зайг буруу тоолжээ. Нийлбэр хуучнаараа байх ёстой.", "The distance was miscounted. The total must stay as it was.")
    L, R = ("зүүн", "left"), ("баруун", "right")
    one, two = (L, R) if down else (R, L)
    step = (f"{two[0]} тийш ${g}$ нэгж", f"by ${g}$ units") if k == 1 else (f"цэг бүрийг {two[0]} тийш ${mv} \\div {k} = {g}$ нэгж", f"each dot by ${mv} \\div {k} = {g}$ units")
    s = "+" if a > w else "-"
    return P(f"Цэгэн диаграммын ${u}$ дээрх ганц цэгийг ${v}$ дээр шилжүүлэв. Дундаж өөрчлөгдөхгүй байхын тулд {q[0]} ямар тоон дээр шилжүүлэх вэ?",
             f"In the dot plot the only dot at ${u}$ is moved to ${v}$. To what number must {q[1]} be moved so that the mean does not change?",
             n(a), [(n(w - (a - w)), "wrong-way", ("Ижил чиглэлд хөдөлгөвөл нийлбэр улам өөрчлөгдөнө.", "Moving in the same direction changes the total even more.")),
                    (n(v), "same-place", ("Цэгүүд нэг газар очих албагүй. Хэдэн нэгж хөдөлснийг харна.", "The dots need not end at the same place. Look at how far they moved.")),
                    (n(a - 1), "miscounted", cnt), (n(a + 1), "miscounted", cnt), (n(a + 2), "miscounted", cnt)],
             (f"Эхний цэг {one[0]} тийш ${mv}$ нэгж хөдөлсөн тул нийлбэр {W(mv, 'ins')} {'багассан' if down else 'ихэссэн'}. Үүнийг тэнцвэржүүлэхийн тулд {step[0]} шилжүүлнэ: ${w} {s} {g} = {a}$.",
              f"The first dot moved ${mv}$ units to the {one[1]}, so the total is ${mv}$ {'smaller' if down else 'greater'}. To balance this, move {step[1]} to the {two[1]}: ${w} {s} {g} = {a}$."),
             ("Дундаж хэвээр байхын тулд бүх утгын нийлбэр хэвээр байх ёстой.", "For the mean to stay, the total of all the values must stay."),
             [f"Eq({add(d)}, {add(e)})"], fig=dotplot(f, ("Оноо", "Score"), ("Сурагчийн тоо", "Pupils")))


@A.kind("figure", 2, [({4: 2, 5: 3, 6: 4, 7: 1}, 5, 2), ({1: 2, 2: 6, 3: 5, 4: 5, 5: 2}, 2, 1), ({6: 4, 7: 5, 8: 4, 9: 3}, 6, 2)])
def _(f, v, g):
    d = flat(f)
    e = [x + g if x == v else x for x in d]
    N, c = len(d), f[v]
    a = mean(e) - mean(d)
    assert a == Q(c * g, N)
    return P(f"Цэгэн диаграмм шалгалтын оноог харуулна. Дараа нь ${v}$ оноотой байсан сурагч бүрийн оноо {W(g, 'ins')} нэмэгдэв. Бусад оноо өөрчлөгдөөгүй. Дундаж оноо хэдээр нэмэгдсэн бэ? Аравтын бутархайгаар бичээрэй.",
             f"The dot plot shows test scores. Later the score of every pupil who had ${v}$ went up by ${g}$. The other scores did not change. By how much did the mean score go up? Write a decimal.",
             n(a), [(n(g), "one-group", (f"Оноо нь нэмэгдсэн сурагч бүгд биш, ердөө ${c}$ байна.", f"Not all pupils gained, only ${c}$ of them.")),
                    (n(c * g), "total", ("Энэ нь нийт оноо хэдээр нэмэгдсэнийг заана. Сурагчдын тоонд хуваана.", "That is how much the total went up. Divide by the number of pupils.")),
                    (n(Q(g, N)), "one-pupil", ("Зөвхөн нэг сурагчийн оноог нэмэгдсэн гэж үзжээ.", "That counts the gain of one pupil only."))],
             (f"${c}$ сурагчийн оноо {W(g, 'ins')} нэмэгдсэн тул нийт оноо ${c} \\cdot {g} = {c * g}$ оноогоор өснө. Нийт ${N}$ сурагч байгаа тул дундаж ${c * g} \\div {N} = {t(a)}$ оноогоор өснө.",
              f"${c}$ pupils gained ${g}$, so the total goes up by ${c} \\cdot {g} = {c * g}$. There are ${N}$ pupils, so the mean goes up by ${c * g} \\div {N} = {t(a)}$."),
             ("Хоёр дунджийг бодох хэрэггүй. Нийт оноо хэдээр нэмэгдсэн бэ?", "You need not find the two means. By how much did the total go up?"),
             [eq(f"({add(e)}-{add(d)})/{N}", a)], fig=dotplot(f, ("Оноо", "Score"), ("Сурагчийн тоо", "Pupils")))


@A.kind("figure", 2, [([8, 12, 7, 13, 20], 4), ([20, 10, 18, 4, 13], 4), ([6, 10, 14, 2, 18], 5)])
def _(x, k):
    ms = [mean(x[:i + 1]) for i in range(5)]
    assert all(m.q == 1 for m in ms)
    a, new, old = x[k - 1], ms[k - 1], ms[k - 2]
    p, q = k * new, (k - 1) * old
    h = [f"${i}$" for i in range(1, 6)]
    return P(f"Тоглогч тоглолт бүрийн дараа тэр үе хүртэлх бүх тоглолтынхоо дундаж оноог бичжээ. Тэр {th(k)} тоглолтод хэдэн оноо авсан бэ?{table(['Тоглолтын тоо', *h], [['Дундаж оноо', *map(n, ms)]])}",
             f"After every game a player wrote down the mean score of all the games so far. How many points did the player get in game ${k}$?{table(['Games so far', *h], [['Mean score', *map(n, ms)]])}",
             n(a), [(n(new), "mean-not-score", (f"Энэ нь эхний ${k}$ тоглолтын дундаж. Нэг тоглолтын оноо биш.", f"That is the mean of the first ${k}$ games, not the score in one game.")),
                    (n(p), "total", (f"Энэ нь эхний ${k}$ тоглолтын нийт оноо.", f"That is the total of the first ${k}$ games.")),
                    (n(2 * new - old), "halfway", (f"Өмнөх дунджийг нэг тоглолтын оноо мэт авчээ. Тэр нь ${k - 1}$ тоглолтын дундаж.", f"The mean before was treated as one game. It is the mean of ${k - 1}$ games."))],
             (f"Эхний ${k}$ тоглолтод ${k} \\cdot {t(new)} = {t(p)}$, эхний ${k - 1}$ тоглолтод ${k - 1} \\cdot {t(old)} = {t(q)}$ оноо. Ялгавар нь ${t(p)} - {t(q)} = {a}$.",
              f"The first ${k}$ games give ${k} \\cdot {t(new)} = {t(p)}$ points and the first ${k - 1}$ games give ${k - 1} \\cdot {t(old)} = {t(q)}$. The difference is ${t(p)} - {t(q)} = {a}$."),
             ("Дундаж бүрээс тэр үеийн нийт оноог олоорой.", "Turn each mean into the total at that moment."), [eq(f"{k}*{t(new)}-{k - 1}*{t(old)}", a)])


@A.kind("reverse", 2, [(4, 10, 16, 12), (5, 8, 13, 10), (3, 15, 9, 13)])
def _(k, p, q, m):
    N = 2 * k - 1
    a = k * p + k * q - N * m
    x = [Q(k * p - a, k - 1)] * (k - 1) + [Q(a)] + [Q(k * q - a, k - 1)] * (k - 1)
    assert mean(x) == m and mean(x[:k]) == p and mean(x[-k:]) == q
    return P(f"${N}$ тоог нэг эгнээнд бичив. Эхний ${k}$ тооны дундаж ${p}$, сүүлийн ${k}$ тооны дундаж ${q}$, бүх ${N}$ тооны дундаж ${m}$. Яг дунд нь бичсэн тоог олоорой.",
             f"${N}$ numbers are written in a row. The mean of the first ${k}$ is ${p}$, the mean of the last ${k}$ is ${q}$, and the mean of all ${N}$ is ${m}$. Find the number written exactly in the middle.",
             n(a), [(n(m), "mean-not-value", ("Энэ нь бүх тооны дундаж. Дунд нь бичсэн тоо дундажтай тэнцүү байх албагүй.", "That is the mean of all the numbers. The number in the middle need not equal it.")),
                    (n(Q(p + q, 2)), "simple-average", ("Хоёр дунджийг дундажлажээ. Хоёр хэсгийн нийлбэрийг олоорой.", "That averages the two means. Find the totals of the two parts.")),
                    (n(p + q - m), "means-as-values", ("Дунджуудыг нийлбэр мэт нэмж хасжээ. Эхлээд тус бүрийн нийлбэрийг олно.", "The means were added and subtracted as if they were totals. Find each total first."))],
             (f"Эхний хэсгийн нийлбэр ${k} \\cdot {p} = {k * p}$, сүүлийн хэсгийнх ${k} \\cdot {q} = {k * q}$, бүгдийнх ${N} \\cdot {m} = {N * m}$. Дундах тоо хоёр хэсэгт хоёуланд нь орсон тул ${k * p} + {k * q} - {N * m} = {a}$.",
              f"The first part adds up to ${k} \\cdot {p} = {k * p}$, the last part to ${k} \\cdot {q} = {k * q}$, and all of them to ${N} \\cdot {m} = {N * m}$. The middle number is in both parts, so it is ${k * p} + {k * q} - {N * m} = {a}$."),
             ("Хоёр хэсгийн нийлбэрийг нэмэхэд аль тоо давхар орох вэ?", "When you add the totals of the two parts, which number is counted twice?"), [eq(f"{k}*{p}+{k}*{q}-{N}*{m}", a), eq(f"{add(x)}/{N}", m)])


@A.kind("compare", 2, [([900, 1100, 1200, 1500, 1800, 5500], 10), ([1000, 1200, 1300, 1400, 2600, 3000], 8), ([1400, 1600, 1700, 2500, 2800], 5)])
def _(d, p):
    k, tot, m = len(d), sum(d), mean(d)
    same = m * p / 100
    a = sum(1 for x in d if same > Q(x * p, 100))
    assert a == sum(1 for x in d if x < m) and m.q == same.q == 1 and all(x != m for x in d)
    tb = lambda w, u: table([w, u], [[f"${i + 1}$", n(x)] for i, x in enumerate(d)])
    return P(f"Хүснэгтэд ${k}$ ажилтны сарын цалинг мянган төгрөгөөр өгчээ. I төлөвлөгөөгөөр хүн бүрийн цалин ${p}\\%$ нэмэгдэнэ. II төлөвлөгөөгөөр хүн бүрийн цалин ижил мөнгөөр нэмэгдэнэ. Хоёр төлөвлөгөөний нийт зардал тэнцүү. Хэдэн ажилтанд II төлөвлөгөө илүү ашигтай вэ?{tb('Ажилтан', 'Цалин, мянган ₮')}",
             f"The table gives the monthly pay of ${k}$ workers in thousands of tugriks. Plan I raises everyone’s pay by ${p}\\%$. Plan II raises everyone’s pay by the same amount of money. Both plans cost the same in all. For how many workers is plan II better?{tb('Worker', 'Pay, thousand ₮')}",
             n(a), [(n(k - a), "other-side", ("Энэ нь I төлөвлөгөө илүү ашигтай ажилтны тоо.", "That is the number of workers for whom plan I is better.")),
                    (n(k), "everyone", ("Нийт зардал тэнцүү тул бүгдэд ашигтай байх боломжгүй.", "The cost is the same in all, so it cannot be better for everyone.")),
                    (n(a - 1), "miscounted", ("Нэг ажилтныг орхижээ. Цалин бүрийг дундаж цалинтай жишээрэй.", "One worker was missed. Compare each pay with the mean pay.")),
                    (n(0), "nobody", ("Хамгийн бага цалинтай хүнийг шалгаарай.", "Check the worker with the lowest pay."))],
             (f"II төлөвлөгөөний нэмэгдэл нь дундаж цалингийн ${p}\\%$ байна. Дундаж цалин ${tot} \\div {k} = {t(m)}$, нэмэгдэл ${t(same)}$. Цалин нь {W(int(m), 'abl')} бага хүн бүрд II төлөвлөгөө ашигтай. Ийм ажилтан ${a}$ байна.",
              f"In plan II the raise is ${p}\\%$ of the mean pay. The mean pay is ${tot} \\div {k} = {t(m)}$ and the raise is ${t(same)}$. Plan II is better for everyone who earns less than ${t(m)}$. There are ${a}$ such workers."),
             ("II төлөвлөгөөгөөр нэг хүнд ногдох нэмэгдэл дундаж цалинтай ямар холбоотой вэ?", "How is the raise per person in plan II connected with the mean pay?"),
             [eq(f"{add(d)}/{k}*{p}/100", same), f"{sorted(d)[a - 1]}*{p}/100 < {S(same)}", f"{sorted(d)[a]}*{p}/100 > {S(same)}"])


@A.kind("reverse", 3, [([6, 14, 20, 28], [4, 7, 9, 12]), ([9, 12, 21, 23, 25], [7, 8, 10, 15]), ([15, 19, 30, 32], [11, 14, 17, 22])])
def _(x, y):
    ok = []
    for v in x:
        r = list(x)
        r.remove(v)
        if mean(r) > mean(x) and mean(y + [v]) > mean(y):
            ok.append(v)
    assert len(ok) == 1
    a = ok[0]
    mx, my = mean(x), mean(y)
    r = [v for v in x if v != a]
    w = [(n(v), "lowers-a", (f"${v}$ нь $A$ багийн дунджаас их. Тийм хүн явбал $A$ багийн дундаж буурна.", f"${v}$ is above the mean of team $A$. When that player leaves, the mean of $A$ falls.")) if v > mx else
         (n(v), "lowers-b", (f"${v}$ нь $B$ багийн дунджаас бага тул $B$ багийн дундаж буурна.", f"${v}$ is below the mean of team $B$, so the mean of $B$ falls.")) for v in r]
    return P(f"Хүснэгтэд хоёр багийн тоглогчдын оноог өгчээ. $A$ багийн нэг тоглогч $B$ багт шилжихэд хоёр багийн дундаж оноо хоёулаа өсөв. Тэр тоглогч хэдэн оноотой вэ?{table(['Баг', 'Оноо'], [['$A$', cell(x)], ['$B$', cell(y)]])}",
             f"The table gives the scores of the players of two teams. When one player moved from team $A$ to team $B$, the mean scores of both teams went up. What was that player’s score?{table(['Team', 'Scores'], [['$A$', cell(x)], ['$B$', cell(y)]])}",
             n(a), w, (f"$A$ багийн дундаж ${t(mx)}$, $B$ багийнх ${t(my)}$. $A$ багийн дундаж өсөхийн тулд түүнээс бага оноотой хүн явна. $B$ багийн дундаж өсөхийн тулд түүнээс их оноотой хүн ирнэ. ${t(my)}$ ба ${t(mx)}$ хоёрын хооронд $A$ багт зөвхөн ${a}$ бий.",
                       f"The mean of team $A$ is ${t(mx)}$ and that of team $B$ is ${t(my)}$. The mean of $A$ goes up when someone below it leaves, and the mean of $B$ goes up when someone above it comes. Between ${t(my)}$ and ${t(mx)}$ team $A$ has only ${a}$."),
             ("Дунджаас бага утгыг хасахад дундаж яах вэ? Дунджаас их утгыг нэмэхэд яах вэ?", "What happens to a mean when a value below it is taken away? When a value above it is added?"),
             [f"{add(r)}/{len(r)} > {add(x)}/{len(x)}", f"{add(y + [a])}/{len(y) + 1} > {add(y)}/{len(y)}"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Медиан бол байрлал", "The median is a place"),
         ("Эхлээд эрэмбэлж, дараа нь голын байрыг олно.", "Put the values in order first, then find the middle place."),
         ("Медианыг байрлалаар нь олж, дунджаас ялгах.", "Find the median by its place and tell it apart from the mean."),
         ("$n$ сондгой бол медиан нь $\\frac{n+1}{2}$ дугаар байрны утга. $n$ тэгш бол голын хоёр утгын дундаж.", "For odd $n$ the median is value number $\\frac{n+1}{2}$. For even $n$ it is the mean of the two middle values."))


@B.kind("figure", 1, [(9, [52, 55, 58, 61, 63]), (11, [48, 49, 53, 54, 58, 60]), (8, [70, 73, 75, 78, 84])])
def _(N, d):
    k = len(d)
    vals = {med(d + [d[-1] + j * s for j in range(1, N - k + 1)]) for s in (1, 7, 100)}
    assert len(vals) == 1
    a = vals.pop()
    i, j = d[(N - 1) // 2], d[N // 2]
    pos = (f"Голын байр нь {th((N + 1) // 2)}. Тэр утга ${t(a)}$.", f"The middle place is number ${(N + 1) // 2}$. That value is ${t(a)}$.") if N % 2 else \
          (f"Голын хоёр байр нь {th(N // 2)} ба {th(N // 2 + 1)}. $\\frac{{{i} + {j}}}{{2}} = {t(a)}$.", f"The two middle places are numbers ${N // 2}$ and ${N // 2 + 1}$. $\\frac{{{i} + {j}}}{{2}} = {t(a)}$.")
    tb = lambda w, u: table([w, u], [[f"${i + 1}$", n(x)] for i, x in enumerate(d)])
    return P(f"Уралдаанд ${N}$ хүүхэд гүйж байна. ${k}$ нь барианд орсон, бусад нь гүйсээр байна. Барианд орсон хүүхдүүдийн хугацааг хүснэгтэд секундээр бичжээ. Бүх ${N}$ хүүхэд барианд орсны дараа хугацаануудын медиан хэдэн секунд байх вэ?{tb('Байр', 'Хугацаа, с')}",
             f"${N}$ children are running a race. ${k}$ of them have finished and the others are still running. The table gives the times of those who have finished, in seconds. How many seconds will the median time be when all ${N}$ children have finished?{tb('Place', 'Time, s')}",
             n(a), [(n(med(d)), "part-only", (f"Энэ нь зөвхөн барианд орсон ${k}$ хүүхдийн медиан.", f"That is the median of the ${k}$ children who have finished only.")),
                    (n(mean(d)), "mean-for-median", ("Энэ нь барианд орсон хүүхдүүдийн дундаж хугацаа.", "That is the mean time of the children who have finished.")),
                    (("олох боломжгүй", "cannot be found"), "needs-all", ("Дунджийг олох боломжгүй, харин медианд зөвхөн голын байрны утга хэрэгтэй.", "The mean cannot be found, but the median needs only the middle place."))],
             ("Гүйж байгаа хүүхдүүдийн хугацаа бүгд илүү урт гарах тул жагсаалтын төгсгөлд орно. " + pos[0], "The children still running will all have longer times, so they go to the end of the list. " + pos[1]),
             (f"${N}$ хугацааг эрэмбэлэхэд голд нь хэд дэх байрны утга орох вэ?", f"When ${N}$ times are in order, which place is in the middle?"), [eq(f"({i}+{j})/2", a)])


RATE = [("маш муу", "very bad"), ("муу", "bad"), ("дунд", "average"), ("сайн", "good"), ("маш сайн", "very good")]


@B.kind("figure", 2, [(3, 4, 7, 10, 13), (3, 6, 9, 11, 4), (13, 6, 7, 5, 4)])
def _(*c):
    N = sum(c)
    d = [i for i, k in enumerate(c) for _i in range(k)]
    a = d[N // 2]
    mode = c.index(max(c))
    assert N % 2 and mode != a and d[(N - 1) // 2] == a
    pos, before = (N + 1) // 2, sum(c[:a])
    w = [(RATE[mode], "mode", ("Энэ нь хамгийн олон хүний өгсөн үнэлгээ, өөрөөр хэлбэл моод.", "That is the answer given most often, the mode."))]
    if a != 2:
        w.append((RATE[2], "middle-word", ("Энэ нь үнэлгээний таван үгийн голынх. Хүмүүсийн голыг олно.", "That is the middle one of the five words. Find the middle of the people.")))
    w += [(RATE[i], "miscounted", ("Хүмүүсийн тоог эхнээс нь нэмж, голын байр аль үнэлгээнд орохыг дахин шалгаарай.", "Add up the numbers of people from the start and check again where the middle place falls.")) for i in (1, 3, 0, 4) if i not in (a, mode)]
    tb = lambda k, h: table(h, [[RATE[i][k], n(c[i])] for i in range(5)])
    return P(f"Кино театр үзэгчдээс киног үнэлэхийг хүсжээ. Үнэлгээ нь үг тул дунджийг нь олох боломжгүй, харин медианыг олж болно. Үнэлгээнүүдийн медианыг үгээр бичээрэй.{tb(0, ['Үнэлгээ', 'Хүний тоо'])}",
             f"A cinema asked viewers to rate a film. The ratings are words, so they have no mean, but they do have a median. Write the median rating in words.{tb(1, ['Rating', 'People'])}",
             RATE[a], w, (f"Нийт ${N}$ хүн байгаа тул голын байр нь {th(pos)}. Үүнээс муу үнэлгээг ${before}$ хүн өгсөн, энэ үнэлгээг оруулбал ${before + c[a]}$ хүн болно. Голын хүн энд орно.",
                          f"There are ${N}$ people, so the middle place is number ${pos}$. ${before}$ people gave a worse rating, and with this rating there are ${before + c[a]}$. The middle person is among these."),
             ("Бүх хүнийг үнэлгээгээр нь муугаас сайн руу эгнүүлнэ гэж бодоорой. Голд ямар үнэлгээ өгсөн хүн зогсох вэ?", "Imagine all the people in a row from the worst rating to the best. What rating did the person in the middle give?"), [f"{before} < ({N}+1)/2", f"{before + c[a]} >= ({N}+1)/2"])


@B.kind("reverse", 2, [([2, 3, 4, 5], [4, 6, None, 3], 7, "3.5"), ([5, 6, 7, 8], [3, None, 9, 5], 11, "6.5"), ([1, 2, 3, 4, 5], [4, 5, None, 6, 8], 5, "3.5")])
def _(v, f, k, m):
    fit = [c for c in range(0, 60) if med([x for x, q in zip(v, f) for _i in range(c if q is None else q)]) == Q(m)]
    assert fit == [k]
    cut = v.index(int(float(m)))
    L, R = f[:cut + 1], f[cut + 1:]
    side = lambda s: " + ".join("k" if q is None else str(q) for q in s)
    other = sum(R if None in L else L)
    tot = sum(q for q in f if q)
    left, right = (L, R) if None in L else (R, L)
    tb = lambda a, b: table([a, *map(n, v)], [[b, *["$k$" if q is None else n(q) for q in f]]])
    return P(f"Хүснэгтэд айлуудын ам бүлийн тоог өгчээ. Медиан нь ${m}$ бол $k$-г олоорой.{tb('Ам бүл', 'Айлын тоо')}",
             f"The table shows the number of people in some families. The median is ${m}$. Find $k$.{tb('People', 'Families')}",
             n(k), [(n(k + 1), "off-by-one", ("Нэг тал нь нэгээр олон болжээ. Хоёр талын айлын тоо яг тэнцүү байна.", "One side gets one too many. The two sides must be exactly equal.")),
                    (n(k - 1), "off-by-one", ("Нэг тал нь нэгээр цөөн байна. Хоёр талын айлын тоо яг тэнцүү байна.", "One side is one short. The two sides must be exactly equal.")),
                    (n(other), "one-side", ("Энэ нь медианы нөгөө талын бүх айл. $k$ байгаа талын мэдэгдэж байгаа айлуудыг хасаагүй байна.", "That is all the families on the other side of the median. The known families on the side of $k$ were not taken away.")),
                    (n(tot), "total", ("Энэ нь мэдэгдэж байгаа айлуудын нийт тоо.", "That is the number of all the known families."))],
             (f"Өгөгдөлд ${m}$ гэсэн утга байхгүй, тиймээс голын хоёр утга нь ${v[cut]}$ ба ${v[cut + 1]}$. Иймд медианы хоёр талд ижил тооны айл байна: ${side(left)} = {side(right)}$, эндээс $k = {k}$.",
              f"${m}$ is not in the data, so the two middle values are ${v[cut]}$ and ${v[cut + 1]}$. The two sides of the median therefore have the same number of families: ${side(left)} = {side(right)}$, so $k = {k}$."),
             (f"Медиан ${m}$ байхын тулд голын хоёр утга ямар тоонууд байх вэ?", f"What must the two middle values be for the median to be ${m}$?"), [f"Eq({side(left).replace('k', str(k))}, {side(right)})"])


ASN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"), ("мэдэх боломжгүй", "it cannot be known")]
OFTEN = ("Дараах өгүүлбэр хэр олонтаа үнэн бэ?", "How often is this statement true?")
TELL = ("«үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", "Write one of the answers “always”, “sometimes”, “never”.")
SURE = ("Жишээ авч шалгавал дүгнэлт хийж болно.", "You can decide this by trying examples.")


def claim(i, st, no, why, hint):
    """An always/sometimes/never problem. st = (setting, statement) in each language, no = {index: feedback} for the two wrong words."""
    q = [f"{a + ' ' if a else ''}{OFTEN[j]} {'«“'[j]}{b}{'»”'[j]} {TELL[j]}" for j, (a, b) in enumerate(st)]
    return P(*q, ASN[i], [*[(ASN[j], "claim-untested", no[j]) for j in no], (ASN[3], "claim-untested", SURE)], why, hint, None)


@B.kind("explain", 2, [0, 1, 2])
def _(k):
    if k == 0:
        base = [3, 5, 8, 9, 12, 14, 15, 20, 25]
        assert all(med(base + [x, y]) == 12 for x in range(12) for y in range(13, 40))
        return claim(0, (("$9$ өөр тооны жагсаалтад медианаас бага нэг тоо, медианаас их нэг тоо нэмэв.", "Медиан өөрчлөгдөхгүй."), ("One number less than the median and one number greater than the median are added to a list of $9$ different numbers.", "The median does not change.")),
                     {1: ("Нэмсэн тоо хэр хол байх нь хамаагүй. Хоёр талд нэг нэг тоо нэмэгдсэн.", "It does not matter how far away the added numbers are. Each side gets one more number."), 2: ("Нэг жишээ авч шалгаарай. Голын тоо байраа алдахгүй.", "Try an example. The middle number keeps its place.")},
                     ("Медианы хоёр талд $4$, $4$ тоо байсан, одоо $5$, $5$ болно. Голын тоо хэвээр.", "There were $4$ and $4$ numbers on the two sides of the median and now there are $5$ and $5$. The middle number stays the same."),
                     ("Медианы хоёр талд хэдэн тоо байсан, одоо хэд болсон бэ?", "How many numbers were on each side of the median, and how many are there now?"))
    if k == 1:
        x = [1, 2, 9]
        assert mean(x) == 4 and mean(x + [3]) == Q(15, 4) and mean(x + [10]) == Q(11, 2)
        return claim(1, (("Өөр өөр тооны жагсаалтад медианаас нь их нэг тоо нэмэв.", "Дундаж ихэснэ."), ("A number greater than the median is added to a list of different numbers.", "The mean goes up.")),
                     {0: ("$1,\\ 2,\\ 9$ жагсаалтад $3$-ыг нэмж шалгаарай. Өмнөх дундаж нь $4$.", "Add $3$ to the list $1,\\ 2,\\ 9$. The mean before was $4$."), 2: ("Дунджаас ч их тоо нэмбэл дундаж ихэснэ.", "If the number is greater than the mean as well, the mean goes up.")},
                     ("$1,\\ 2,\\ 9$ тоонуудын медиан $2$, дундаж $4$. $3$-ыг нэмбэл дундаж $3.75$ болж буурна, $10$-ыг нэмбэл $5.5$ болж ихэснэ.", "The numbers $1,\\ 2,\\ 9$ have median $2$ and mean $4$. Adding $3$ lowers the mean to $3.75$, and adding $10$ raises it to $5.5$."),
                     ("Дундаж ихсэхийн тулд нэмсэн тоо юунаас их байх ёстой вэ?", "What must the added number be greater than for the mean to go up?"))
    return claim(2, (("$7$ өөр тооны хамгийн ихийг нь ихэсгэж, хамгийн багыг нь багасгав.", "Медиан өөрчлөгдөнө."), ("The greatest of $7$ different numbers is made greater and the least is made less.", "The median changes.")),
                 {0: ("Голын байрны тоо өөрчлөгдөөгүй.", "The number in the middle place was not touched."), 1: ("Хэр их өөрчилсөн ч захын хоёр тоо захдаа үлдэнэ.", "However much they change, the two end numbers stay at the ends.")},
                 (f"Захын хоёр тоо захдаа үлдэх тул тоонуудын дараалал хэвээр. {th(4)} тоо өөрчлөгдөөгүй, медиан хэвээр.", "The two end numbers stay at the ends, so the order is the same. Number $4$ in order has not changed, so the median stays."),
                 ("Өөрчилсөн хоёр тоо эрэмбэлсэн жагсаалтын хаана байсан бэ?", "Where in the ordered list were the two numbers that changed?"))


@B.kind("find-the-mistake", 2, [([9, 8, 6, 4, 3], [5, 6, 10, 9, 4]), ([10, 7, 5, 8, 3], [4, 2, 9, 6, 8]), ([6, 2, 9, 7, 10], [5, 8, 3, 9, 1])])
def _(x, y):
    s = [p + q for p, q in zip(x, y)]
    a, w = med(s), med(x) + med(y)
    assert a != w and mean(s) == mean(x) + mean(y)
    h = [f"${i}$" for i in range(1, 6)]
    return P(f"Таван сурагч хоёр шалгалт өгөв. Бат: «Эхний шалгалтын медиан ${t(med(x))}$, хоёр дахийнх ${t(med(y))}$ тул нийт онооны медиан ${t(w)}$» гэв. Энэ буруу. Сурагчдын нийт онооны медианыг олоорой.{table(['Сурагч', *h], [['I шалгалт', *map(n, x)], ['II шалгалт', *map(n, y)]])}",
             f"Five pupils took two tests. Bat says, “The median of the first test is ${t(med(x))}$ and that of the second is ${t(med(y))}$, so the median of the total scores is ${t(w)}$.” This is wrong. Find the median of the pupils’ total scores.{table(['Pupil', *h], [['Test I', *map(n, x)], ['Test II', *map(n, y)]])}",
             n(a), [(n(w), "medians-added", ("Батын алдааг давтжээ. Хоёр шалгалтын голд өөр өөр сурагч байж болно.", "That repeats Bat’s mistake. Different pupils can be in the middle of the two tests.")),
                    (n(mean(s)), "mean-for-median", ("Энэ нь нийт онооны дундаж.", "That is the mean of the totals.")),
                    (n(s[2]), "not-sorted", ("Нийт оноонуудыг эрэмбэлээгүй байна.", "The totals were not put in order.")), (n(max(s)), "greatest", ("Энэ нь хамгийн их нийт оноо.", "That is the greatest total.")), (n(min(s)), "least", ("Энэ нь хамгийн бага нийт оноо.", "That is the least total."))],
             (f"Нийт оноонууд {lst(s)}. Эрэмбэлбэл {lst(sorted(s))}. Медиан нь ${t(a)}$. Дунджуудыг ингэж нэмж болдог, медиануудыг болдоггүй.", f"The totals are {lst(s)}. In order they are {lst(sorted(s))}. The median is ${t(a)}$. Means can be added like this, medians cannot."),
             ("Сурагч бүрийн хоёр оноог эхлээд нэмээрэй.", "Add the two scores of each pupil first."), [eq("Max(" + ", ".join(f"Min({p}, {q}, {r})" for i, p in enumerate(s) for j, q in enumerate(s) for l, r in enumerate(s) if i < j < l) + ")", a)])


@B.kind("modelling", 3, [(1, 2, 4, 9, 14), (0, 2, 3, 8, 12), (2, 3, 9, 10, 11)])
def _(*x):
    tot = lambda p: Q(sum(abs(Q(p) - v) for v in x))
    grid = [Q(i, 10) for i in range(0, 151)]
    best = min(map(tot, grid))
    assert [g for g in grid if tot(g) == best] == [x[2]]
    a, m, mid = x[2], mean(x), Q(x[0] + x[-1], 2)
    sums = lambda p: "+".join(f"Abs({S(p)}-{v})" for v in x)
    return P("Шулуун замын дагуу $A$, $B$, $C$, $D$, $E$ таван айл амьдарна. Зурагт айлуудын байрлалыг километрээр өгчээ. Айл бүрээс худаг хүртэлх зайн нийлбэр хамгийн бага байхаар замын дэргэд нэг худаг гаргана. Худаг зурагт ямар тоон дээр байх вэ?",
             "Five families $A$, $B$, $C$, $D$, $E$ live along a straight road. The figure shows their places in kilometres. One well will be dug beside the road so that the sum of the distances from all the families to the well is as small as possible. At what number in the figure should the well be?",
             n(a), [(n(m), "mean-for-median", (f"Дунджийг авчээ. Тэнд зайн нийлбэр ${t(tot(m))}$ км, харин ${t(best)}$ км болгож багасгаж болно.", f"That is the mean. There the distances add up to ${t(tot(m))}$ km, but the sum can be as small as ${t(best)}$ km.")),
                    (n(mid), "midrange", ("Энэ нь захын хоёр айлын голын цэг. Бусад айлыг тооцоогүй байна.", "That is halfway between the two end families. The other families were left out.")),
                    (n(x[1]), "off-center", ("Худгийг баруун тийш зөөвөл гурван айлд ойртож, хоёр айлаас холдоно.", "Moving the well to the right brings it nearer to three families and farther from two.")),
                    (n(x[3]), "off-center", ("Худгийг зүүн тийш зөөвөл гурван айлд ойртож, хоёр айлаас холдоно.", "Moving the well to the left brings it nearer to three families and farther from two."))],
             (f"Худаг голын айл $C$-ээс баруун тийш холдвол хоёр айлд ойртож, гурван айлаас холдоно. Зүүн тийш ч мөн адил. Тиймээс медиан дээр, ${a}$ км дээр гаргана. Зайн нийлбэр ${t(best)}$ км.",
              f"If the well moves right from the middle family $C$, it gets nearer to two families and farther from three. The same happens to the left. So it belongs at the median, at ${a}$ km. The distances add up to ${t(best)}$ km."),
             ("Худгийг бага зэрэг баруун тийш зөөвөл хэдэн айлд ойртож, хэдэн айлаас холдох вэ?", "If the well moves a little to the right, how many families does it get nearer to, and how many farther from?"),
             [eq(sums(a), best), *[f"{sums(p)} > {S(best)}" for p in (m, mid, x[1], x[3])]], fig=nline(0, max(x) + 1, 1, list(zip("ABCDE", x))))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Квартил ба КХД", "Quartiles and the IQR"),
         ("$Q_1$ нь доод хагасын, $Q_3$ нь дээд хагасын медиан. Утгын тоо сондгой бол медианыг аль ч хагаст оруулахгүй.", "$Q_1$ is the median of the lower half and $Q_3$ of the upper half. For an odd number of values the median is in neither half."),
         ("Квартилыг байрлалаар нь олж, утга өөрчлөгдөхөд КХД яахыг урьдчилан хэлэх.", "Find quartiles by their places and predict what a change does to the IQR."),
         ("Квартил хоорондын далайц: КХД $= Q_3 - Q_1$. Далайц нь хамгийн их, хамгийн бага хоёр утгын ялгавар.", "The interquartile range: IQR $= Q_3 - Q_1$. The range is the greatest value minus the least."))


@C.kind("direct", 1, [19, 22, 16])
def _(N):
    d = list(range(1, N + 1))
    q = five(d)[1]
    a = sum(1 for x in d if x < q)
    h = N // 2
    where = (f"{th(h // 2)} ба {th(h // 2 + 1)} тооны дундаж", f"the mean of numbers ${h // 2}$ and ${h // 2 + 1}$ in order") if h % 2 == 0 else (f"{th((h + 1) // 2)} тоо", f"number ${(h + 1) // 2}$ in order")
    o = odd(N)
    return P(f"${N}$ өөр тооноос хэд нь доод квартил $Q_1$-ээс бага вэ?{o[0]}", f"How many of ${N}$ different numbers are less than the lower quartile $Q_1$?{o[1]}",
             n(a), [(n(a + 1), "place-not-count", ("Нэгээр илүү байна. Зөвхөн $Q_1$-ээс бага тоонуудыг тоолно.", "That is one too many. Count only the numbers less than $Q_1$.")),
                    (n(h), "median-for-quartile", ("Энэ нь доод хагаст байгаа бүх тоо.", "That is all the numbers in the lower half.")),
                    (n(a - 1), "miscounted", ("Нэг тоог орхижээ. Доод хагасын голыг дахин олоорой.", "One number was missed. Find the middle of the lower half again."))],
             (f"Доод хагаст ${h}$ тоо байна. $Q_1$ нь түүний {where[0]}. Иймд $Q_1$-ээс бага ${a}$ тоо байна.", f"The lower half has ${h}$ numbers. $Q_1$ is {where[1]}. So ${a}$ numbers are less than $Q_1$."),
             ("Доод хагаст хэдэн тоо байна вэ? Тэр хагасын гол хаана вэ?", "How many numbers are in the lower half? Where is its middle?"), [f"{a} < {S(q)}", f"{a + 1} >= {S(q)}"])


@C.kind("multi-step", 2, [(15, 6, 5, 12), (11, 2, 20, 9), (12, 3, 8, 14)])
def _(N, k, g, old):
    d = [3 * i for i in range(N)]
    e = d[:N - k] + [x + g for x in d[N - k:]]
    a = old + iqr(e) - iqr(d)
    h = N // 2
    p = (h + 1) // 2
    if a == old:
        w = (f"$Q_3$ нь дээрээсээ {th(p)} тоо. Нэмэгдсэн ${k}$ тоо бүгд түүнээс дээш байгаа тул $Q_3$ хэвээр, КХД ч ${old}$ хэвээр.", f"$Q_3$ is number ${p}$ from the top. The ${k}$ numbers that grew are all above it, so $Q_3$ and the IQR of ${old}$ stay the same.")
    elif a == old + g:
        w = (f"$Q_3$ нь дээрээсээ {th(p)} тоо тул нэмэгдсэн ${k}$ тоонд орно. $Q_3$ нь {W(g, 'ins')} нэмэгдэж, $Q_1$ хэвээр үлдэнэ: ${old} + {g} = {t(a)}$.", f"$Q_3$ is number ${p}$ from the top, so it is among the ${k}$ numbers that grew. $Q_3$ goes up by ${g}$ and $Q_1$ stays: ${old} + {g} = {t(a)}$.")
    else:
        assert h % 2 == 0 and k == h // 2
        w = (f"$Q_3$ нь дээрээсээ {th(h // 2)} ба {th(h // 2 + 1)} тооны дундаж. Энэ хоёроос зөвхөн нэг нь {W(g, 'ins')} нэмэгдсэн тул $Q_3$ нь ${g} \\div 2 = {g // 2}$ нэгжээр өснө: ${old} + {g // 2} = {t(a)}$.", f"$Q_3$ is the mean of numbers ${h // 2}$ and ${h // 2 + 1}$ from the top. Only one of these two grew by ${g}$, so $Q_3$ goes up by ${g} \\div 2 = {g // 2}$: ${old} + {g // 2} = {t(a)}$.")
    pl = ("$Q_3$-ын байрыг буруу тоолжээ. Дээд хагасын голыг олоорой.", "The place of $Q_3$ was miscounted. Find the middle of the upper half.")
    o = odd(N)
    return P(f"${N}$ өөр тооны КХД ${old}$ байв. Хамгийн их ${k}$ тоог тус бүр {W(g, 'ins')} нэмэгдүүлэв. Шинэ КХД хэд вэ?{o[0]}", f"${N}$ different numbers have an IQR of ${old}$. Each of the ${k}$ greatest numbers is increased by ${g}$. What is the new IQR?{o[1]}",
             n(a), [(n(old + g), "place-missed", pl), (n(old), "place-missed", pl), (n(old + Q(g, 2)), "place-missed", pl),
                    (n(old + k * g), "all-added", ("Бүх нэмэгдлийг нийлүүлжээ. $Q_3$ зөвхөн өөрийн байрны утгаас хамаарна.", "That adds all the increases together. $Q_3$ depends only on its own place."))],
             w, ("Дээрээсээ тоолоход $Q_3$ хаана байрлах вэ?", "Counting from the top, where is $Q_3$?"), [eq(f"{old}+({S(five(e)[3])})-({S(five(d)[3])})", a)])


@C.kind("explain", 2, [(13, 2), (15, 3), (12, 3)])
def _(N, i):
    big = 10 ** 6
    a = next(k for k in range(1, N) if five([99] * (N - k) + [big] * k)[i] > 1000)
    nm = ("Медиан", "the median") if i == 2 else ("Дээд квартил $Q_3$", "the upper quartile $Q_3$")
    if i == 2 or (N // 2) % 2:
        w = (f"{nm[0]} нь дээрээсээ {th(a)} тоо. ${a - 1}$ тоог солиход энэ байранд хуучин тоо үлдэнэ, ${a}$ тоог солиход том тоо орно.", f"{nm[1][0].upper() + nm[1][1:]} is number ${a}$ from the top. With ${a - 1}$ replaced an old number is still in that place, and with ${a}$ a large number is there.")
    else:
        w = (f"{nm[0]} нь дээрээсээ {th(a)} ба {th(a + 1)} тооны дундаж. ${a}$ тоог хангалттай том тоогоор солиход энэ дундаж ${1000}$-аас их болно, цөөнийг солиход хоёулаа хуучин тоо хэвээр.", f"{nm[1][0].upper() + nm[1][1:]} is the mean of numbers ${a}$ and ${a + 1}$ from the top. With ${a}$ replaced by large enough numbers this mean passes ${1000}$. With fewer, both are still old numbers.")
    o = odd(N) if i == 3 else ("", "")
    return P(f"${N}$ тоо бүгд {W(100, 'abl')} бага. Заримыг нь хүссэн том тоогоор сольж болно. {nm[0]} нь ${1000}$-аас их болохын тулд хамгийн цөөндөө хэдэн тоог солих вэ?{o[0]}",
             f"${N}$ numbers are all less than ${100}$. Some of them may be replaced by numbers as large as you like. At least how many must be replaced for {nm[1]} to become greater than ${1000}$?{o[1]}",
             n(a), [(n(1), "like-mean", ("Нэг том тоо дунджийг өөрчилнө, харин энэ хэмжүүр байрлалаар тодорхойлогдоно.", "One large number is enough for the mean, but this measure depends on a place.")),
                    (n(a - 1), "one-short", ("Нэг дутуу байна. Байрыг дээрээс нь дахин тоолоорой.", "That is one short. Count the places from the top again.")),
                    (n(a + 1), "one-more", ("Нэг илүү байна. Түүнээс цөөн тоогоор ч болно.", "That is one more than needed."))],
             w, ("Солисон том тоонууд эрэмбэлсэн жагсаалтын төгсгөлд орно. Хэрэгтэй байранд хүрэхэд хэдэн тоо шаардлагатай вэ?", "The large numbers go to the end of the ordered list. How many are needed to reach the place that matters?"),
             [f"{S(five([99] * (N - a) + [big] * a)[i])} > 1000", f"{S(five([99] * (N - a + 1) + [big] * (a - 1))[i])} < 1000"])


@C.kind("compare", 2, [(2, 5, 6, 9, 11, 14, 15, 20, 23), (3, 4, 8, 10, 13, 17, 18), (1, 2, 6, 7, 9, 12, 14, 15, 19, 20, 24)])
def _(*d):
    k = len(d) // 2
    f = five(d)
    lo, hi = med(d[:k + 1]), med(d[k:])
    i1, i2 = f[3] - f[1], hi - lo
    a = i1 - i2
    assert a > 0
    return P(f"Эрэмбэлсэн өгөгдөл: {lst(d)}. I дүрмээр медианыг аль ч хагаст оруулахгүй. II дүрмээр медианыг хоёр хагаст хоёуланд нь оруулна. I дүрмээр олсон КХД нь II дүрмийнхээс хэдээр их вэ?",
             f"Ordered data: {lst(d)}. Rule I leaves the median out of both halves. Rule II puts the median into both halves. By how much is the IQR from rule I greater than the one from rule II?",
             n(a), [(n(i1), "one-rule", ("Энэ нь I дүрмээр олсон КХД. Хоёр КХД-ын ялгаврыг олно.", "That is the IQR from rule I. Find the difference of the two.")), (n(i2), "one-rule", ("Энэ нь II дүрмээр олсон КХД. Хоёр КХД-ын ялгаврыг олно.", "That is the IQR from rule II. Find the difference of the two.")),
                    (n(f[3] - hi), "one-quartile", ("Зөвхөн $Q_3$-ын өөрчлөлтийг авчээ.", "That is the change of $Q_3$ only.")), (n(0), "same", ("Хагаст нэг утга нэмэгдэхэд түүний гол шилжинэ.", "When a half gets one more value, its middle moves."))],
             (f"I дүрэм: $Q_1 = {t(f[1])}$, $Q_3 = {t(f[3])}$, КХД ${t(i1)}$. II дүрэм: $Q_1 = {t(lo)}$, $Q_3 = {t(hi)}$, КХД ${t(i2)}$. Ялгавар ${t(i1)} - {t(i2)} = {t(a)}$.",
              f"Rule I: $Q_1 = {t(f[1])}$, $Q_3 = {t(f[3])}$, IQR ${t(i1)}$. Rule II: $Q_1 = {t(lo)}$, $Q_3 = {t(hi)}$, IQR ${t(i2)}$. The difference is ${t(i1)} - {t(i2)} = {t(a)}$."),
             (f"Хагас бүрд I дүрмээр ${k}$, II дүрмээр ${k + 1}$ утга орно.", f"Each half has ${k}$ values under rule I and ${k + 1}$ under rule II."), [eq(f"({S(f[3])}-{S(f[1])})-({S(hi)}-{S(lo)})", a)])


@C.kind("figure", 3, [(2, 6, 10, 16, 22, (0, 24), 2), (10, 15, 25, 40, 70, (0, 75), 5), (4, 10, 14, 16, 20, (0, 24), 2)])
def _(lo, q1, m, q3, hi, x, st):
    a = Q(lo + hi + 2 * (q1 + m + q3), 8)
    got = set()
    for u, v, w in product(range(q1 - lo + 1), range(m - q1 + 1), range(q3 - m + 1)):
        d = [lo, q1 - u, q1 + u, m - v, m + v, q3 - w, q3 + w, hi]
        if d == sorted(d):
            got.add(Q(sum(d), 8))
    assert got == {a} and five([lo, q1, q1, m, m, q3, q3, hi]) == (lo, q1, m, q3, hi)
    return P("Хайрцган диаграмм $8$ сурагчийн оноог харуулна. Онцгой утга байхгүй. " + MEDH[0] + " $8$ онооны дунджийг олоорой.", "The box plot shows the scores of $8$ pupils. There are no outliers. " + MEDH[1] + " Find the mean of the $8$ scores.",
             n(a), [(n(Q(lo + q1 + m + q3 + hi, 5)), "simple-average", ("Таван тоог шууд дундажлажээ. $Q_1$, медиан, $Q_3$ тус бүр хоёр онооны дундаж.", "That averages the five numbers. $Q_1$, the median and $Q_3$ each stand for two scores.")), (n(m), "median-for-mean"),
                    (n(Q(lo + hi, 2)), "midrange", ("Энэ нь хамгийн бага, хамгийн их хоёр онооны дундаж.", "That is the mean of the least and the greatest score only.")), (n(Q(q1 + q3, 2)), "box-middle", ("Энэ нь хайрцгийн гол цэг.", "That is the middle of the box.")),
                    (n(Q(q1 + m + q3, 3)), "ends-missed", ("$Q_1$, медиан, $Q_3$ гурвыг л дундажлажээ. Захын хоёр оноог орхисон.", "That averages only $Q_1$, the median and $Q_3$. The two end scores were left out."))],
             (f"$8$ онооны $Q_1$ нь {th(2)} ба {th(3)}, медиан нь {th(4)} ба {th(5)}, $Q_3$ нь {th(6)} ба {th(7)} онооны дундаж. Нийлбэр ${lo} + 2 \\cdot {q1} + 2 \\cdot {m} + 2 \\cdot {q3} + {hi} = {t(8 * a)}$, дундаж ${t(8 * a)} \\div 8 = {t(a)}$.",
              f"For $8$ scores $Q_1$ is the mean of scores $2$ and $3$, the median of scores $4$ and $5$, and $Q_3$ of scores $6$ and $7$. The total is ${lo} + 2 \\cdot {q1} + 2 \\cdot {m} + 2 \\cdot {q3} + {hi} = {t(8 * a)}$ and the mean is ${t(8 * a)} \\div 8 = {t(a)}$."),
             ("$Q_1$ нь аль хоёр онооны дундаж вэ? Тэр хоёр онооны нийлбэр хэд вэ?", "$Q_1$ is the mean of which two scores? What do those two add up to?"), [eq(f"({lo}+2*{q1}+2*{m}+2*{q3}+{hi})/8", a)], fig=boxplots([(None, lo, q1, m, q3, hi)], x, st, ("Оноо", "Score")))


@C.kind("explain", 3, [(12, 30), (11, 24), (8, 15)])
def _(N, r):
    a = min(max(d.count(v) for v in d) for d in cwr((0, 1, 2, 3), N) if d[0] < d[-1] and iqr(d) == 0)
    h = N // 2
    lo = h // 2 if h % 2 == 0 else (h + 1) // 2
    hi = N + 1 - lo
    assert a == hi - lo + 1
    o = odd(N)
    pl = (f"$Q_1$ нь {th(lo)} ба {th(lo + 1)} тооны, $Q_3$ нь {th(hi - 1)} ба {th(hi)} тооны дундаж", f"$Q_1$ is the mean of numbers ${lo}$ and ${lo + 1}$ in order, and $Q_3$ of numbers ${hi - 1}$ and ${hi}$") if h % 2 == 0 else (f"$Q_1$ нь {th(lo)}, $Q_3$ нь {th(hi)} тоо", f"$Q_1$ is number ${lo}$ in order and $Q_3$ is number ${hi}$")
    return P(f"${N}$ тооны КХД $0$, далайц нь ${r}$. Хоорондоо тэнцүү тоо хамгийн цөөндөө хэд байх вэ?{o[0]}", f"${N}$ numbers have an IQR of $0$ and a range of ${r}$. At least how many of the numbers must be equal to one another?{o[1]}",
             n(a), [(n(N), "all-equal", (f"Бүх тоо тэнцүү бол далайц ч $0$ байна, гэтэл далайц ${r}$.", f"If all the numbers were equal the range would be $0$ too, but it is ${r}$.")),
                    (n(2), "two", ("$Q_1$ ба $Q_3$ хоёрын хооронд байгаа тоонууд ч тэнцүү байх ёстой.", "The numbers between $Q_1$ and $Q_3$ must be equal as well.")),
                    (n(a - 1), "one-short", ("Нэг дутуу байна. Захын хоёр байрыг хоёуланг нь тоолно.", "That is one short. Count both end places.")), (n(a + 1), "one-more", ("Нэг илүү байна. Захын тоонууд өөр байж болно.", "That is one too many. The numbers at the ends may differ."))],
             (f"{pl[0]}. $Q_1 = Q_3$ тул {th(lo)} тооноос {th(hi)} тоо хүртэл бүгд тэнцүү: ${hi} - {lo} + 1 = {a}$.", f"{pl[1]}. Since $Q_1 = Q_3$, all from number ${lo}$ to number ${hi}$ are equal: ${hi} - {lo} + 1 = {a}$."),
             ("Эрэмбэлсэн жагсаалтын аль байрнаас аль байр хүртэл бүх тоо тэнцүү байх вэ?", "From which place to which place of the ordered list must all the numbers be equal?"), [eq(f"{hi}-{lo}+1", a)])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хайрцган диаграмм ба онцгой утгын хил", "Box plots and outlier fences"),
         ("Хилийг квартилаас нь хэмжинэ. Хилээс цааш байгаа утга онцгой утга болно.", "Measure the fences from the quartiles. A value beyond a fence is an outlier."),
         ("Хайрцган диаграммыг уншиж, хилээр онцгой утгыг ялгах.", "Read box plots and use the fences to find outliers."),
         ("Доод хил $Q_1 - 1.5 \\cdot (Q_3 - Q_1)$, дээд хил $Q_3 + 1.5 \\cdot (Q_3 - Q_1)$. Хайрцаг $Q_1$-ээс $Q_3$ хүртэл, доторх зураас нь медиан.", "Lower fence $Q_1 - 1.5 \\cdot (Q_3 - Q_1)$, upper fence $Q_3 + 1.5 \\cdot (Q_3 - Q_1)$. The box runs from $Q_1$ to $Q_3$ and the line inside is the median."))


@D.kind("figure", 1, [(10, 20, 25, 30, 40, 55, (0, 60), 5), (30, 40, 45, 50, 60, 10, (0, 70), 5), (8, 12, 16, 20, 28, 36, (0, 40), 4)])
def _(lo, q1, m, q3, hi, o, x, st):
    up = o > q3
    i = q3 - q1
    dist = o - q3 if up else q1 - o
    a = Q(dist, i)
    assert a > Q(3, 2)
    nm = ("$Q_3$-аас", "$Q_3$") if up else ("$Q_1$-ээс", "$Q_1$")
    far, wh = abs(o - m), (o - hi if up else lo - o)
    s = f"{o} - {q3}" if up else f"{q1} - {o}"
    return P(f"Зурагт онцгой утгыг цэгээр тэмдэглэжээ. {nm[0]} энэ цэг хүртэлх зай КХД-аас хэд дахин их вэ?", f"In the figure the outlier is drawn as a dot. How many times the IQR is the distance from {nm[1]} to this dot?",
             n(a), [(n(dist), "not-divided", ("Энэ нь зай өөрөө. Түүнийг КХД-д хуваана.", "That is the distance itself. Divide it by the IQR.")), (n(Q(far, i)), "from-median", ("Зайг квартилаас биш, медианаас хэмжжээ.", "The distance was measured from the median, not from the quartile.")),
                    (n(Q(wh, i)), "from-whisker", ("Зайг сүүлийн үзүүрээс хэмжжээ. Хайрцгийн захаас хэмжинэ.", "The distance was measured from the end of the whisker. Measure from the edge of the box.")), (n(Q(3, 2)), "fence", ("$1.5$ нь хил хүртэлх зай. Онцгой утга хилээс цааш байна.", "$1.5$ gives the fence. The outlier lies beyond it."))],
             (f"$Q_1 = {q1}$, $Q_3 = {q3}$ тул КХД ${i}$. Зай нь ${s} = {dist}$, ${dist} \\div {i} = {t(a)}$. Энэ нь $1.5$-аас их тул утга онцгой.", f"$Q_1 = {q1}$ and $Q_3 = {q3}$, so the IQR is ${i}$. The distance is ${s} = {dist}$, and ${dist} \\div {i} = {t(a)}$. This is more than $1.5$, so the value is an outlier."),
             ("Хайрцгийн өргөн хэд вэ? Цэг хайрцгийн захаас хэр хол байна вэ?", "How wide is the box? How far is the dot from its edge?"), [eq(f"Rational({dist},{q3}-{q1})", a)], fig=box_outliers(lo, q1, m, q3, hi, [o], x, st, ("Утга", "Value")))


@D.kind("figure", 2, [((2, 5, 9, 12, 18), 0, [[2, 5, 8, 9, 11, 12, 18], [2, 4, 5, 9, 10, 12, 18], [2, 5, 6, 9, 10, 15, 18], [2, 6, 7, 9, 12, 14, 18]]),
                      ((1, 4, 6, 13, 16), 2, [[1, 4, 5, 6, 8, 11, 16], [1, 3, 4, 6, 7, 13, 16], [1, 4, 4, 6, 10, 13, 16], [1, 5, 6, 6, 13, 14, 16]]),
                      ((3, 7, 14, 15, 19), 3, [[3, 6, 7, 14, 14, 15, 19], [3, 7, 9, 14, 15, 16, 19], [3, 10, 12, 14, 15, 17, 19], [3, 7, 11, 14, 15, 15, 19]])])
def _(f, k, ds):
    assert [i for i, d in enumerate(ds) if five(d) == tuple(map(Q, f))] == [k] and all((min(d), med(d), max(d)) == (f[0], f[2], f[4]) for d in ds)
    w = []
    for i, d in enumerate(ds):
        if i != k:
            q = five(d)
            w.append((f"${LET[i]}$", "other-quartiles", (f"${LET[i]}$ бүлэгт $Q_1 = {t(q[1])}$, $Q_3 = {t(q[3])}$. Хайрцгийн хоёр захтай жишээрэй.", f"Group ${LET[i]}$ has $Q_1 = {t(q[1])}$ and $Q_3 = {t(q[3])}$. Compare these with the ends of the box.")))
    rows = [[f"${LET[i]}$", cell(d)] for i, d in enumerate(ds)]
    return P(f"Зурагт дөрвөн бүлгийн нэгнийх нь хайрцган диаграммыг өгчээ. {RULE[0]} Тэр бүлгийн үсгийг бичээрэй.{table(['Бүлэг', 'Өгөгдөл'], rows)}",
             f"The figure shows the box plot of one of four groups. {RULE[1]} Write the letter of that group.{table(['Group', 'Data'], rows)}",
             f"${LET[k]}$", w, (f"Дөрвөн бүлгийн хамгийн бага утга, медиан, хамгийн их утга ижил. Зургаас $Q_1 = {f[1]}$, $Q_3 = {f[3]}$. Долоон утгын $Q_1$ нь {th(2)}, $Q_3$ нь {th(6)} утга тул ${LET[k]}$ бүлэг тохирно.",
                                f"The least value, the median and the greatest value are the same in all four groups. The figure gives $Q_1 = {f[1]}$ and $Q_3 = {f[3]}$. For seven values $Q_1$ is number $2$ and $Q_3$ is number $6$, so group ${LET[k]}$ fits."),
             ("Бүх бүлгийн захын утга ба медиан ижил тул квартилуудыг нь жишээрэй.", "The end values and medians are all the same, so compare the quartiles."), [eq(ds[k][1], f[1]), eq(ds[k][5], f[3])], fig=boxplots([(None, *f)], (0, 20), 1, ("Утга", "Value")))


@D.kind("figure", 2, [(20, (4, 8, 14, 16, 18), 3), (30, (8, 12, 18, 26, 28), 1), (40, (12, 16, 24, 32, 36), 3)])
def _(N, f, k):
    raw = [f[0], f[1], f[1], f[2], f[2], f[3], f[3], f[4]]
    wrong = [N - v for v in raw]
    other = f[4 - k]
    a = N - other
    assert five(raw) == tuple(map(Q, f)) and five(wrong)[k] == a
    q = ("дээд", "upper") if k == 3 else ("доод", "lower")
    z = ("доод", "lower") if k == 3 else ("дээд", "upper")
    return P(f"Зурагт ${N}$ асуулттай шалгалт өгсөн сурагчдын зөв хариултын тооны хайрцган диаграммыг өгчээ. Сурагч бүр бүх асуултад хариулсан. Буруу хариултын тооны {q[0]} квартилыг олоорой.",
             f"The figure shows the box plot of the number of correct answers that pupils gave in a test with ${N}$ questions. Every pupil answered every question. Find the {q[1]} quartile of the number of wrong answers.",
             n(a), [(n(N - f[k]), "not-reversed", ("Хасахад дараалал эсрэг болно. Олон зөв хариулсан сурагчийн буруу хариулт цөөн.", "Subtracting reverses the order. A pupil with many correct answers has few wrong ones.")), (n(f[k]), "right-not-wrong", ("Энэ нь зөв хариултын тооны квартил.", "That is the quartile of the correct answers.")),
                    (n(N - f[2]), "median-for-quartile", ("Энэ нь буруу хариултын тооны медиан.", "That is the median of the number of wrong answers.")), (n(other), "right-not-wrong", (f"Энэ нь зөв хариултын тоо. Түүнийг {W(N, 'abl')} хасна.", f"That is a number of correct answers. Subtract it from ${N}$."))],
             (f"Буруу хариултын тоо нь ${N}$ ба зөв хариултын тооны ялгавар тул дараалал эсрэг болно. Буруу хариултын {q[0]} квартил зөв хариултын {z[0]} квартилаас гарна: ${N} - {other} = {a}$.",
              f"The number wrong is ${N}$ minus the number right, so the order is reversed. The {q[1]} quartile of the wrong answers comes from the {z[1]} quartile of the correct ones: ${N} - {other} = {a}$."),
             ("Хамгийн олон зөв хариулсан сурагчийн буруу хариулт олон уу, цөөн үү?", "Does the pupil with the most correct answers have many or few wrong ones?"), [eq(f"{N}-{other}", five(wrong)[k])], fig=boxplots([(None, *f)], (0, N), 2 if N < 40 else 4, ("Зөв хариултын тоо", "Correct answers")))


@D.kind("figure", 2, [((40, 60), (20, 35, 45, 50, 65), (25, 40, 50, 60, 70), 50), ((60, 40), (10, 25, 40, 55, 65), (30, 40, 50, 60, 75), 40), ((20, 80), (35, 60, 65, 75, 80), (25, 40, 50, 60, 75), 60)])
def _(ns, x, y, c):
    p = [100 - 25 * list(b).index(c) for b in (x, y)]
    up = [Q(N * q, 100) for N, q in zip(ns, p)]
    N = sum(ns)
    a = Q(100) * sum(up) / N
    assert all(u.q == 1 for u in up) and a.q == 1
    pc = lambda v: f"${t(v)}\\%$"
    return P(f"$A$ ангид ${ns[0]}$, $B$ ангид ${ns[1]}$ сурагч бий. Хайрцган диаграммын дөрвөн хэсэг тус бүрд ангийн сурагчдын $25\\%$ байгаа гэж үзээрэй. Хоёр ангийн нийт сурагчийн хэдэн хувь нь {W(c, 'abl')} дээш оноо авсан бэ?",
             f"Class $A$ has ${ns[0]}$ pupils and class $B$ has ${ns[1]}$. Take it that each of the four sections of a box plot holds $25\\%$ of the class. What percent of all the pupils of the two classes scored above ${c}$?",
             pc(a), [(pc(Q(sum(p), 2)), "simple-average", ("Хоёр хувийг шууд дундажлажээ. Ангиуд өөр өөр тооны сурагчтай.", "That averages the two percents. The classes have different numbers of pupils.")),
                     (pc(p[0]), "one-class", ("Энэ нь зөвхөн $A$ ангийн хувь.", "That is the percent in class $A$ only.")), (pc(p[1]), "one-class", ("Энэ нь зөвхөн $B$ ангийн хувь.", "That is the percent in class $B$ only.")), (pc(100 - a), "below", (f"Энэ нь {W(c, 'abl')} доош оноо авсан сурагчдын хувь.", f"That is the percent of pupils who scored below ${c}$."))],
             (f"$A$ ангийн ${p[0]}\\%$ буюу ${t(up[0])}$ сурагч, $B$ ангийн ${p[1]}\\%$ буюу ${t(up[1])}$ сурагч {W(c, 'abl')} дээш оноо авсан. Нийт ${N}$ сурагчаас ${t(sum(up))}$ нь ийм оноотой: ${t(a)}\\%$.",
              f"Above ${c}$ there are ${p[0]}\\%$ of class $A$, that is ${t(up[0])}$ pupils, and ${p[1]}\\%$ of class $B$, that is ${t(up[1])}$ pupils. That makes ${t(sum(up))}$ of ${N}$ pupils: ${t(a)}\\%$."),
             ("Эхлээд анги тус бүрээс хэдэн сурагч ийм оноо авсныг олоорой.", "First find how many pupils of each class scored that much."), [eq(f"100*({ns[0]}*Rational({p[0]},100)+{ns[1]}*Rational({p[1]},100))/{N}", a)], fig=boxplots([("A", *x), ("B", *y)], (0, 80), 5, ("Оноо", "Score")))


@D.kind("reverse", 2, [(4, 44), (-8, 40), (10, 74)])
def _(lo, hi):
    i = Q(hi - lo, 4)
    a, b = lo + Q(3, 2) * i, hi - Q(3, 2) * i
    assert b - a == i and a.q == 1
    d = f"{hi} - {f'({lo})' if lo < 0 else lo}"
    return P(f"Онцгой утгын доод хил ${lo}$, дээд хил ${hi}$. Хилийг $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр олжээ. Квартилуудыг олж, $(Q_1,\\ Q_3)$ хосыг бичээрэй.",
             f"The lower outlier fence is ${lo}$ and the upper fence is ${hi}$. They were found with the $1.5 \\cdot (Q_3 - Q_1)$ rule. Find the quartiles and write them as $(Q_1,\\ Q_3)$.",
             tup(a, b), [(tup(lo + i, hi - i), "one-iqr", ("Хил бүрээс нэг КХД-аар дотогшилжээ. $1.5$ дахин авна.", "That goes in by one IQR from each fence. It should be $1.5$ times the IQR.")),
                         (tup(lo + Q(hi - lo, 3), hi - Q(hi - lo, 3)), "thirds", ("Зайг гурван тэнцүү хэсэгт хуваажээ. Хилүүдийн хооронд $1.5 + 1 + 1.5 = 4$ КХД багтана.", "The distance was cut into three equal parts. Between the fences there are $1.5 + 1 + 1.5 = 4$ IQRs.")),
                         (tup(a - i / 2, b + i / 2), "half-iqr", ("Энэ хоёр тооноос хилүүдийг буцаан бодож шалгаарай. Таарахгүй байна.", "Work the fences out again from these two numbers. They do not fit.")), *[(tup(a - z, b + z), "arith", ("Энэ хоёр тооноос хилүүдийг буцаан бодож шалгаарай. Таарахгүй байна.", "Work the fences out again from these two numbers. They do not fit.")) for z in (2, 1)]],
             (f"Хилүүдийн хооронд $1.5 + 1 + 1.5 = 4$ КХД багтана. ${d} = {hi - lo}$, иймд КХД ${hi - lo} \\div 4 = {t(i)}$. $Q_1 = {lo} + 1.5 \\cdot {t(i)} = {t(a)}$, $Q_3 = {hi} - 1.5 \\cdot {t(i)} = {t(b)}$.",
              f"Between the fences there are $1.5 + 1 + 1.5 = 4$ IQRs. ${d} = {hi - lo}$, so the IQR is ${hi - lo} \\div 4 = {t(i)}$. $Q_1 = {lo} + 1.5 \\cdot {t(i)} = {t(a)}$ and $Q_3 = {hi} - 1.5 \\cdot {t(i)} = {t(b)}$."),
             ("Хоёр хилийн хооронд хэдэн КХД багтах вэ?", "How many IQRs fit between the two fences?"), [eq(f"{S(a)}-Rational(3,2)*({S(b)}-{S(a)})", lo), eq(f"{S(b)}+Rational(3,2)*({S(b)}-{S(a)})", hi)])


@D.kind("reverse", 3, [12, 18, 9])
def _(q):
    a = Q(5 * q, 3)
    assert a.q == 1 and all((q - Q(3, 2) * (z - q) <= 0) == (z >= a) for z in range(q, 3 * q))
    return P(f"Эмнэлэгт хүлээсэн хугацааны доод квартил $Q_1 = {q}$ минут. Хугацаа сөрөг байж болохгүй. $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр доод талд онцгой утга гарах боломжгүй байхын тулд $Q_3$ хамгийн багадаа хэдэн минут байх вэ?",
             f"The lower quartile of the waiting times at a clinic is $Q_1 = {q}$ minutes. A time cannot be negative. At least how many minutes must $Q_3$ be so that, by the $1.5 \\cdot (Q_3 - Q_1)$ rule, there can be no outlier on the low side?",
             n(a), [(n(a - q), "iqr-only", ("Энэ нь КХД. $Q_3$-ыг олохын тулд $Q_1$-ийг нэмнэ.", "That is the IQR. Add $Q_1$ to get $Q_3$.")), (n(Q(3, 2) * q), "times-1.5", ("$Q_1$-ийг $1.5$-аар үржүүлжээ. $1.5$-аар КХД-г үржүүлнэ.", "$Q_1$ was multiplied by $1.5$. It is the IQR that is multiplied.")),
                    (n(2 * q), "no-1.5", ("Доод хилийг $Q_1$-ээс нэг КХД доош авчээ. $1.5$ дахин авна.", "The fence was put one IQR below $Q_1$. It is $1.5$ times the IQR."))],
             (f"Доод хил $0$-ээс ихгүй бол сөрөг биш хугацаа хилээс доош байж чадахгүй. ${q} - 1.5 \\cdot (Q_3 - {q}) \\le 0$, эндээс $Q_3 - {q} \\ge {t(a - q)}$, $Q_3 \\ge {t(a)}$.",
              f"If the lower fence is not above $0$, no time can be below it. ${q} - 1.5 \\cdot (Q_3 - {q}) \\le 0$ gives $Q_3 - {q} \\ge {t(a - q)}$ and $Q_3 \\ge {t(a)}$."),
             ("Доод хилээс доош хугацаа байх боломжгүй бол доод хил ямар тооноос ихгүй байх вэ?", "If no time can lie below the lower fence, which number must the fence not exceed?"), [eq(f"{q}-Rational(3,2)*({S(a)}-{q})", 0)])


@D.kind("multi-step", 3, [([10, 11, 12, 13, 14, 15, 30, 60], 1), ([20, 22, 23, 24, 26, 27, 45, 80], 1), ([5, 30, 41, 42, 43, 44, 45, 46], 0)])
def _(d, up):
    def fences(e):
        f = five(e)
        i = Q(3, 2) * (f[3] - f[1])
        return f[1] - i, f[3] + i
    out, nxt = (d[-1], d[-2]) if up else (d[0], d[1])
    e = [v for v in d if v != out]
    F0, F1 = fences(d), fences(e)
    assert [v for v in d if not F0[0] <= v <= F0[1]] == [out] and [v for v in e if not F1[0] <= v <= F1[1]] == [nxt]
    a = F1[up]
    f = five(e)
    i = f[3] - f[1]
    edge = f[3] if up else f[1]
    s, g = ("+", 1) if up else ("-", -1)
    nm = ("дээд", "upper") if up else ("доод", "lower")
    return P(f"Эрэмбэлсэн өгөгдөл: {lst(d)}. $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр зөвхөн ${out}$ онцгой утга болов. Энэ нь бичилтийн алдаа байсан тул хасжээ. Үлдсэн $7$ утгын хувьд онцгой утгын {nm[0]} хилийг олоорой. {RULE[0]}",
             f"Ordered data: {lst(d)}. By the $1.5 \\cdot (Q_3 - Q_1)$ rule only ${out}$ is an outlier. It was a typing mistake and is removed. Find the {nm[1]} outlier fence for the $7$ values that are left. {RULE[1]}",
             n(a), [(n(F0[up]), "old-fence"), (n(edge + g * i), "no-1.5", ("КХД-г $1.5$-аар үржүүлээгүй байна.", "The IQR was not multiplied by $1.5$.")), (n(f[2] + g * Q(3, 2) * i), "from-median", ("Хилийг медианаас хэмжжээ. Квартилаас хэмжинэ.", "The fence was measured from the median. Measure it from the quartile.")),
                    (n(F1[1 - up]), "other-fence", ("Энэ нь нөгөө талын хил.", "That is the fence on the other side."))],
             (f"Үлдсэн утгуудын $Q_1 = {t(f[1])}$, $Q_3 = {t(f[3])}$, КХД ${t(i)}$. {nm[0].capitalize()} хил ${t(edge)} {s} 1.5 \\cdot {t(i)} = {t(a)}$. Одоо ${nxt}$ ч хилээс цааш гарлаа. Өмнө нь ${out}$ хилийг холдуулж байжээ.",
              f"The values left have $Q_1 = {t(f[1])}$, $Q_3 = {t(f[3])}$ and IQR ${t(i)}$. The {nm[1]} fence is ${t(edge)} {s} 1.5 \\cdot {t(i)} = {t(a)}$. Now ${nxt}$ is beyond the fence too. Before, ${out}$ was pushing the fence away."),
             ("Нэг утга хасагдахад квартилуудын байр өөрчлөгдөнө. Дахин олоорой.", "When a value is removed, the places of the quartiles change. Find them again."), [eq(f"{S(edge)}{s}Rational(3,2)*({S(f[3])}-{S(f[1])})", a), f"{nxt} {'>' if up else '<'} {S(a)}"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Стандарт хазайлтын алхам бүр", "Standard deviation, one step at a time"),
         ("Бүх бүлгийг хэмжсэн бол $n$-д, түүврээр үнэлж байвал $n - 1$-д хуваана.", "Divide by $n$ when the whole group was measured, and by $n - 1$ when a sample is used to estimate."),
         ("Стандарт хазайлтын томьёоны алхам бүрийг тусад нь ойлгох.", "Understand each step of the standard deviation on its own."),
         ("Хазайлт олох, квадрат зэрэгт дэвшүүлэх, нэмэх, хуваах, язгуур гаргах. Язгуур гаргахын өмнөх тоог дисперс гэнэ.", "Find the deviations, square, add, divide, take the root. The number before the root is the variance."))


@E.kind("stripped-drill", 1, [(28, 0), (16, 5000), (40, 600)])
def _(k, pop):
    st = {28: (f"Багш нэг ангийн ${k}$ сурагчийн өндрийг бүгдийг нь хэмжив. Зөвхөн энэ ангийн сурагчдын өндрийн стандарт хазайлтыг олно.", f"A teacher measured the heights of all ${k}$ pupils of a class and wants the standard deviation of the heights in this class only."),
          16: (f"Үйлдвэр ${pop}$ чийдэн хийжээ. Санамсаргүй авсан ${k}$ чийдэнгийн ашиглалтын хугацааг хэмжиж, бүх чийдэнгийн стандарт хазайлтыг үнэлнэ.", f"A factory made ${pop}$ light bulbs. The lifetimes of ${k}$ bulbs taken at random are measured to estimate the standard deviation for all the bulbs."),
          40: (f"Сургуулийн ${pop}$ сурагчаас ${k}$ сурагчийг санамсаргүй авч, хэдэн номтойг нь асуув. Үүгээр бүх сурагчийн номын тооны стандарт хазайлтыг үнэлнэ.", f"${k}$ of the ${pop}$ pupils of a school were taken at random and asked how many books they have. This is used to estimate the standard deviation for all the pupils.")}[k]
    a = k - 1 if pop else k
    plus1 = (n(k + 1), "plus-one", ("Нэгийг нэмэхгүй.", "Do not add one."))
    w = [(n(k), "n-for-sample", ("Энэ нь түүвэр. Түүврийн үед $n - 1$-д хуваана.", "This is a sample. For a sample divide by $n - 1$.")), (n(pop), "population-size", ("Нийт биш, хэмжсэн утгын тоог ашиглана.", "Use the number of values measured, not the size of the whole.")), plus1] if pop else \
        [(n(k - 1), "sample-for-all", ("Бүх бүлгийг хэмжсэн тул $n$-д хуваана.", "The whole group was measured, so divide by $n$.")), plus1, (n(Q(k, 2)), "half", ("Хагасыг нь авах шаардлагагүй.", "There is no need to take half."))]
    return P(f"{st[0]} Хазайлтын квадратуудын нийлбэрийг хэдэд хуваах вэ? Зөвхөн тоог бичээрэй.", f"{st[1]} By what number is the sum of the squared deviations divided? Write only the number.",
             n(a), w, (f"${k}$ утга нь түүвэр тул $n - 1 = {k} - 1 = {a}$ тоонд хуваана.", f"The ${k}$ values are a sample, so divide by $n - 1 = {k} - 1 = {a}$.") if pop else (f"Сонирхож байгаа бүлгийг бүтнээр нь хэмжсэн тул $n = {k}$ тоонд хуваана.", f"The whole group of interest was measured, so divide by $n = {k}$."),
             ("Хэмжсэн утгууд бүх бүлэг үү, эсвэл түүний нэг хэсэг үү?", "Are the measured values the whole group or only a part of it?"), [eq(f"{k}-{1 if pop else 0}", a)])


@E.kind("figure", 2, [({5: 4, 15: 1}, 15), ({1: 2, 4: 2, 10: 1}, 10), ({2: 1, 8: 1, 10: 3}, 2)])
def _(f, v):
    d = flat(f)
    m = mean(d)
    dv = [x - m for x in d]
    tot = sum(e * e for e in dv)
    z = (v - m) ** 2
    a = z / tot
    ab = abs(v - m) / sum(map(abs, dv))
    return P(f"Цэгэн диаграммд $5$ утга өгчээ. Дунджаас авсан хазайлтын квадратуудын нийлбэрийн ямар хэсгийг ${v}$ гэсэн ганц утга бүрдүүлэх вэ? Үл хураагдах бутархайгаар бичээрэй.",
             f"The dot plot shows $5$ values. What part of the sum of the squared deviations from the mean comes from the single value ${v}$? Write a fraction in lowest terms.",
             f"${rat(a)}$", [(f"${rat(ab)}$", "not-squared", ("Хазайлтуудыг квадрат зэрэгт дэвшүүлээгүй байна.", "The deviations were not squared.")), (f"${rat(Q(1, 5))}$", "one-of-n", ("Утга бүрийг ижил хэмжээтэй нөлөөлнө гэж үзжээ. Дунджаас хол утгын квадрат хамаагүй том.", "That takes every value to add the same. The square of a far value is much larger.")),
                             (f"${rat(Q(v, sum(d)))}$", "values-not-deviations", ("Хазайлтын оронд утгуудыг өөрсдийг нь авчээ.", "The values themselves were used instead of the deviations.")),
                             (f"${rat(Q(v * v, sum(x * x for x in d)))}$", "values-squared", ("Хазайлтын квадратын оронд утгуудын квадратыг авчээ. Эхлээд дунджийг хасна.", "The values were squared instead of the deviations. Subtract the mean first."))],
             (f"Дундаж ${t(m)}$. Хазайлтууд {lst(dv)}, квадратуудын нийлбэр ${t(tot)}$. ${v}$ гэсэн утгын хазайлтын квадрат ${t(z)}$. Хэсэг нь $\\frac{{{t(z)}}}{{{t(tot)}}} = {rat(a)}$.", f"The mean is ${t(m)}$. The deviations are {lst(dv)} and their squares add up to ${t(tot)}$. The value ${v}$ gives the square ${t(z)}$. The part is $\\frac{{{t(z)}}}{{{t(tot)}}} = {rat(a)}$."),
             ("Эхлээд дунджийг олж, утга бүрийн хазайлтыг квадрат зэрэгт дэвшүүлээрэй.", "Find the mean first, then square the deviation of each value."), [eq(f"({v}-{S(m)})**2/({'+'.join(f'({x}-{S(m)})**2' for x in d)})", a)], fig=dotplot(f, ("Утга", "Value"), ("Давтамж", "Frequency")))


@E.kind("reverse", 2, [(5, 6, 2), (10, 3, 4), (4, -5, 3)])
def _(k, m, s):
    a = k * (s * s + m * m)
    if k % 2 == 0:
        d = [m - s] * (k // 2) + [m + s] * (k // 2)
        assert mean(d) == m and var(d) == s * s and sum(x * x for x in d) == a
    else:
        assert var([3, 6, 6, 6, 9]) != 4 and mean([5, 5, 5, 5, 10]) == 6 and var([5, 5, 5, 5, 10]) == 4 and sum(x * x for x in [5, 5, 5, 5, 10]) == a
    mm = f"({m})" if m < 0 else str(m)
    u = s * s + m * m
    return P(f"${k}$ тооны дундаж ${m}$, стандарт хазайлт ${s}$. {DIV[0]} Эдгээр ${k}$ тооны квадратуудын нийлбэрийг олоорой.", f"${k}$ numbers have mean ${m}$ and standard deviation ${s}$. {DIV[1]} Find the sum of the squares of these ${k}$ numbers.",
             n(a), [(n(k * m * m), "no-spread", ("Бүх тоог дундажтай тэнцүү гэж үзжээ. Дисперсийг бас тооцно.", "That treats every number as equal to the mean. The variance counts too.")), (n(k * s * s), "deviations-only", ("Энэ нь дунджаас авсан хазайлтын квадратуудын нийлбэр.", "That is the sum of the squared deviations from the mean.")),
                    (n(u), "not-times-n", ("Энэ нь квадратуудын дундаж. Нийлбэр биш.", "That is the mean of the squares, not their sum.")), (n(k * k * m * m), "square-of-sum", ("Энэ нь нийлбэрийн квадрат. Квадратуудын нийлбэр биш.", "That is the square of the sum, not the sum of the squares."))],
             (f"Квадратуудын дунджаас дунджийн квадратыг хасвал дисперс гарна. Иймд квадратуудын дундаж ${s}^2 + {mm}^2 = {u}$, нийлбэр нь ${k} \\cdot {u} = {a}$.", f"The mean of the squares minus the square of the mean is the variance. So the mean of the squares is ${s}^2 + {mm}^2 = {u}$, and their sum is ${k} \\cdot {u} = {a}$."),
             ("$\\sigma^2 = \\frac{\\sum x^2}{n} - \\bar{x}^2$ томьёоноос квадратуудын нийлбэрийг олоорой. $\\sigma$ нь стандарт хазайлт, $\\bar{x}$ нь дундаж.", "Find the sum of the squares from $\\sigma^2 = \\frac{\\sum x^2}{n} - \\bar{x}^2$. Here $\\sigma$ is the standard deviation and $\\bar{x}$ is the mean."), [eq(f"Rational({a},{k})-({m})**2", s * s)])


@E.kind("reverse", 2, [("18", "24"), ("15", "18"), ("20", "22.5")])
def _(p, q):
    u, v = Q(p), Q(q)
    a = v / (v - u)
    assert a.q == 1 and u * a == v * (a - 1)
    return P(f"Ану нэг өгөгдлийн хазайлтын квадратуудын нийлбэрийг $n$-д хуваагаад ${p}$, Болд $n - 1$-д хуваагаад ${q}$ гаргав. Хоёулаа зөв бодсон. Өгөгдөлд хэдэн утга байгаа вэ?",
             f"Anu divided the sum of the squared deviations of some data by $n$ and got ${p}$. Bold divided the same sum by $n - 1$ and got ${q}$. Both worked correctly. How many values are in the data?",
             n(a), [(n(a - 1), "n-minus-one", ("Энэ нь $n - 1$-ийн утга.", "That is the value of $n - 1$.")), (n(a + 1), "off-by-one", ("Нэгээр илүү байна. Хоёр хуваалтаар ижил нийлбэр гарах эсэхийг шалгаарай.", "That is one too many. Check that both divisions come from the same sum.")), (n(u * a), "total", ("Энэ нь хазайлтын квадратуудын нийлбэр.", "That is the sum of the squared deviations."))],
             (f"Хазайлтын квадратуудын нийлбэр хоёуланд ижил: ${p}n = {q}(n - 1)$. Эндээс ${t(v - u)}n = {q}$, $n = {t(a)}$.", f"The sum of the squared deviations is the same for both: ${p}n = {q}(n - 1)$. So ${t(v - u)}n = {q}$ and $n = {t(a)}$."),
             ("Хазайлтын квадратуудын нийлбэрийг хоёр янзаар бичээрэй.", "Write the sum of the squared deviations in two ways."), [eq(f"{S(u)}*{S(a)}-{S(v)}*({S(a)}-1)", 0)])


@E.kind("explain", 2, [(50, 40), (100, 10), (20, 10)])
def _(N, y):
    d = [1] * y + [0] * (N - y)
    p, v = mean(d), var(d)
    a = root(v)
    return P(f"${N}$ хүнээс нэг асуулт асуужээ. «Тийм» гэсэн хариулт бүрийг $1$, «үгүй» гэснийг $0$ гэж бичив. ${y}$ хүн «тийм» гэсэн. Бичсэн ${N}$ тооны стандарт хазайлтыг олоорой. {DIV[0]}",
             f"${N}$ people were asked one question. Each answer “yes” was written as $1$ and each “no” as $0$. ${y}$ people said yes. Find the standard deviation of the ${N}$ numbers. {DIV[1]}",
             n(a), [(n(v), "variance"), (n(p), "mean-not-sd", ("Энэ нь дундаж.", "That is the mean.")), (n(1 - p), "no-share", ("Энэ нь «үгүй» гэсэн хүмүүсийн эзлэх хэсэг.", "That is the part of the people who said no.")), (n(1), "range", ("Энэ нь далайц.", "That is the range.")),
                    (n(0), "zero", ("Бүх тоо ижил биш тул стандарт хазайлт $0$ биш.", "The numbers are not all the same, so the standard deviation is not $0$."))],
             (f"$0^2 = 0$, $1^2 = 1$ тул квадратуудын дундаж нь тоонуудын дундажтай ижил, ${t(p)}$. Дисперс ${t(p)} - {t(p)}^2 = {t(v)}$. Стандарт хазайлт $\\sqrt{{{t(v)}}} = {t(a)}$.", f"Since $0^2 = 0$ and $1^2 = 1$, the mean of the squares is the same as the mean of the numbers, ${t(p)}$. The variance is ${t(p)} - {t(p)}^2 = {t(v)}$. The standard deviation is $\\sqrt{{{t(v)}}} = {t(a)}$."),
             ("$0$ ба $1$ гэсэн тоонуудын квадрат хэд вэ? Тэгвэл квадратуудын дундаж хэд вэ?", "What are the squares of $0$ and $1$? What, then, is the mean of the squares?"), [eq(f"sqrt(({y}*(1-Rational({y},{N}))**2+({N}-{y})*Rational({y},{N})**2)/{N})", a)])


# ---------------------------------------------------------------- F
F_ = Part("F", 3, ("Стандарт хазайлтыг олох, буцаан бодох", "Standard deviation, forward and back"),
          ("Утга бүрт ижил тоо нэмэхэд стандарт хазайлт өөрчлөгдөхгүй. Утга бүрийг $k$-гаар үржүүлбэл $|k|$ дахин өөрчлөгдөнө.", "Adding the same number to every value does not change the standard deviation. Multiplying every value by $k$ multiplies it by $|k|$."),
          ("Стандарт хазайлтыг бодож, түүнээс үл мэдэгдэх утга, бүлгийг олох.", "Work out standard deviations and find unknown values and groups from them."),
          ("$\\sigma$ нь стандарт хазайлт, $\\bar{x}$ нь дундаж: $\\sigma^2 = \\frac{\\sum (x - \\bar{x})^2}{n} = \\frac{\\sum x^2}{n} - \\bar{x}^2$. Түүврийн $s$-ийг олохдоо $n - 1$-д хуваана.", "With $\\sigma$ the standard deviation and $\\bar{x}$ the mean, $\\sigma^2 = \\frac{\\sum (x - \\bar{x})^2}{n} = \\frac{\\sum x^2}{n} - \\bar{x}^2$. For the $s$ of a sample divide by $n - 1$."))


@F_.kind("direct", 1, [(9, 13, 6, 13, 9), (8, 4, 8, 8), (20, 14, 22, 18, 26, 20)])
def _(*d):
    k, m = len(d), mean(d)
    a = root(var(d, 1))
    tot = var(d) * k
    dv = [x - m for x in d]
    return P(f"Санамсаргүй авсан ${k}$ өдөрт сургуулийн номын санд {lst(d)} хүн иржээ. Энэ түүврийн стандарт хазайлт $s$-ийг олоорой. $n - 1$-д хуваана.", f"On ${k}$ days taken at random, {lst(d)} people came to a school library. Find the standard deviation $s$ of this sample. Divide by $n - 1$.",
             n(a), [(sq(tot / k), "n-for-sample", ("$n$-д хуваажээ. Түүврийн үед $n - 1$-д хуваана.", "That divides by $n$. For a sample divide by $n - 1$.")), (n(a * a), "variance"), (n(sum(map(abs, dv)) / k), "not-squared", ("Хазайлтуудыг квадрат зэрэгт дэвшүүлээгүй, зөвхөн хэмжээг нь дундажлажээ.", "The deviations were not squared. Only their sizes were averaged.")), (sq(tot), "not-divided", ("Нийлбэрийг хуваалгүй язгуур гаргажээ.", "The root was taken without dividing the sum."))],
             (f"Дундаж ${t(m)}$. Хазайлтууд {lst(dv)}, квадратуудын нийлбэр ${t(tot)}$. $s = \\sqrt{{\\frac{{{t(tot)}}}{{{k - 1}}}}} = \\sqrt{{{t(a * a)}}} = {t(a)}$.", f"The mean is ${t(m)}$. The deviations are {lst(dv)} and their squares add up to ${t(tot)}$. $s = \\sqrt{{\\frac{{{t(tot)}}}{{{k - 1}}}}} = \\sqrt{{{t(a * a)}}} = {t(a)}$."),
             ("Дунджийг олоод хазайлт бүрийг квадрат зэрэгт дэвшүүлж нэмээрэй.", "Find the mean, then square each deviation and add."), [eq(f"sqrt(({'+'.join(f'({x}-{S(m)})**2' for x in d)})/{k - 1})", a)])


@F_.kind("figure", 2, [({2: 1, 4: 6, 6: 1}, 3, -1), ({1: 1, 5: 6, 9: 1}, -2, 50), ({4: 4, 9: 1}, Q(1, 2), 3)])
def _(f, k, b):
    d = flat(f)
    s = root(var(d))
    new = [k * x + b for x in d]
    a = root(var(new))
    assert a == abs(k) * s
    rule = f"y = {t(k)}x {'+' if b > 0 else '-'} {abs(b)}" if k > 0 else f"y = {b} - {t(-k)}x"
    m, N = mean(d), len(d)
    tot = var(d) * N
    return P(f"Цэгэн диаграмм тоглогчдын $x$ оноог харуулна. Оноо бүрийг ${rule}$ дүрмээр шинэ оноо болгов. Шинэ оноонуудын стандарт хазайлтыг олоорой. {DIV[0]}", f"The dot plot shows the scores $x$ of some players. Each score is turned into a new score by the rule ${rule}$. Find the standard deviation of the new scores. {DIV[1]}",
             n(a), [(n(s), "unchanged", ("Энэ нь $x$ оноонуудын стандарт хазайлт. Үржүүлэхэд утгуудын хоорондох зай өөрчлөгдөнө.", "That is the standard deviation of $x$. Multiplying changes the distances between the values.")), (n(k * s + b), "shift-added", ("Дүрмийг стандарт хазайлтад шууд хэрэглэжээ. Нэмэх, хасах тогтмол тоо тархалтыг өөрчлөхгүй.", "The rule was applied to the standard deviation itself. A constant that is added or subtracted does not change the spread.")),
                    (n(k * m + b), "mean-not-sd", ("Энэ нь шинэ оноонуудын дундаж.", "That is the mean of the new scores.")), (n(tot), "not-divided", ("Энэ нь $x$ оноонуудын хазайлтын квадратуудын нийлбэр.", "That is the sum of the squared deviations of $x$."))],
             (f"$x$ оноонуудын дундаж ${t(m)}$, хазайлтын квадратуудын нийлбэр ${t(tot)}$, стандарт хазайлт $\\sqrt{{\\frac{{{t(tot)}}}{{{N}}}}} = {t(s)}$. Шинэ оноонуудынх ${t(abs(k))} \\cdot {t(s)} = {t(a)}$.", f"For $x$ the mean is ${t(m)}$, the squared deviations add up to ${t(tot)}$ and the standard deviation is $\\sqrt{{\\frac{{{t(tot)}}}{{{N}}}}} = {t(s)}$. For the new scores it is ${t(abs(k))} \\cdot {t(s)} = {t(a)}$."),
             ("Эхлээд диаграммаас $x$ оноонуудын стандарт хазайлтыг олоорой. Дүрмийн аль хэсэг зайг өөрчлөх вэ?", "First find the standard deviation of $x$ from the plot. Which part of the rule changes distances?"),
             [eq(f"sqrt(({'+'.join(f'({S(x)}-{S(k * m + b)})**2' for x in new)})/{N})", a)], fig=dotplot(f, ("Оноо", "Score"), ("Тоглогчийн тоо", "Players")))


@F_.kind("figure", 2, [(20, 5, 50, 2, 8), (20, 20, 30, 1, 7), (22, 8, 60, 2, 7)])
def _(p, q, m, s, r):
    sm = p * s * s + q * r * r
    v = Q(sm, p + q)
    a = root(v)
    if p % 2 == 0 and q % 2 == 0:
        assert var([m - s, m + s] * (p // 2) + [m - r, m + r] * (q // 2)) == v
    rows = [["$A$", n(p), n(m), n(s)], ["$B$", n(q), n(m), n(r)]]
    return P(f"$A$ ба $B$ бүлгийг нэгтгэв. Нэгтгэсэн бүлгийн онооны стандарт хазайлтыг олоорой. {DIV[0]}{table(['Бүлэг', 'Хүний тоо', 'Дундаж оноо', 'Стандарт хазайлт'], rows)}",
             f"Groups $A$ and $B$ are put together. Find the standard deviation of the scores of the whole group. {DIV[1]}{table(['Group', 'People', 'Mean score', 'Standard deviation'], rows)}",
             n(a), [(n(Q(s + r, 2)), "simple-average", ("Хоёр стандарт хазайлтыг дундажлажээ. Хазайлтын квадратуудын нийлбэрүүдийг нэмнэ.", "That averages the two standard deviations. Add the sums of the squared deviations.")), (n(v), "variance"), (n(s + r), "added", ("Стандарт хазайлтуудыг шууд нэмж болохгүй.", "Standard deviations cannot simply be added.")),
                    (n(Q(p * s + q * r, p + q)), "weighted-sd", ("Стандарт хазайлтуудыг хүний тоогоор жинлэж дундажлажээ. Ингэж дисперсийг дундажлана.", "That averages the standard deviations by group size. It is the variances that are averaged this way."))],
             (f"Дундаж нь ижил тул нэгтгэсэн бүлгийн дундаж ч ${m}$. Хазайлтын квадратуудын нийлбэр ${p} \\cdot {s}^2 + {q} \\cdot {r}^2 = {sm}$. Дисперс ${sm} \\div {p + q} = {t(v)}$, стандарт хазайлт ${t(a)}$.", f"The means are equal, so the whole group has mean ${m}$ too. The squared deviations add up to ${p} \\cdot {s}^2 + {q} \\cdot {r}^2 = {sm}$. The variance is ${sm} \\div {p + q} = {t(v)}$ and the standard deviation is ${t(a)}$."),
             ("Бүлэг бүрийн хазайлтын квадратуудын нийлбэрийг олоод нэмээрэй.", "Find the sum of the squared deviations in each group and add them."), [eq(f"sqrt(Rational({p}*{s}**2+{q}*{r}**2,{p + q}))", a)])


@F_.kind("compare", 2, [(10, 20, 6, 6), (8, 30, 3, 12), (4, 15, 1, 5)])
def _(k, m, s, g):
    sm = k * s * s + 2 * g * g
    v = Q(sm, k + 2)
    a = root(v)
    d = [m - s, m + s] * (k // 2)
    assert var(d) == s * s and var(d + [m - g, m + g]) == v
    end = ("Нэмсэн хоёр тоо дунджаас яг нэг стандарт хазайлтын зайд байгаа тул стандарт хазайлт хэвээр.", "The two new numbers are exactly one standard deviation from the mean, so the standard deviation stays the same.") if g == s else ("Нэмсэн хоёр тоо дунджаас хол байгаа тул стандарт хазайлт ихэссэн.", "The two new numbers are far from the mean, so the standard deviation went up.")
    return P(f"${k}$ тооны дундаж ${m}$, стандарт хазайлт ${s}$. Эдгээр дээр ${m - g}$ ба ${m + g}$ гэсэн хоёр тоо нэмж бичив. Бүх ${k + 2}$ тооны стандарт хазайлтыг олоорой. {DIV[0]}",
             f"${k}$ numbers have mean ${m}$ and standard deviation ${s}$. The two numbers ${m - g}$ and ${m + g}$ are written down with them. Find the standard deviation of all ${k + 2}$ numbers. {DIV[1]}",
             n(a), [(n(s), "unchanged", ("Дундаж хэвээр ч нэмсэн тоонууд дунджаас хол байгаа тул тархалт өөрчлөгдөнө.", "The mean stays, but the new numbers are far from it, so the spread changes.")), (n(v), "variance"),
                    (n(s + g), "added", ("Стандарт хазайлт дээр шинэ хазайлтыг нэмжээ.", "The new deviation was added to the standard deviation.")), (n(a + 1), "sd-again")],
             (f"Дундаж ${m}$ хэвээр. Хазайлтын квадратуудын нийлбэр ${k} \\cdot {s}^2 + 2 \\cdot {g}^2 = {sm}$. Дисперс ${sm} \\div {k + 2} = {t(v)}$, стандарт хазайлт ${t(a)}$. {end[0]}", f"The mean is still ${m}$. The squared deviations add up to ${k} \\cdot {s}^2 + 2 \\cdot {g}^2 = {sm}$. The variance is ${sm} \\div {k + 2} = {t(v)}$ and the standard deviation is ${t(a)}$. {end[1]}"),
             ("Дундаж өөрчлөгдөх үү? Хазайлтын квадратуудын нийлбэрт юу нэмэгдэх вэ?", "Does the mean change? What is added to the sum of the squared deviations?"), [eq(f"sqrt(Rational({k}*{s}**2+2*{g}**2,{k + 2}))", a)])


@F_.kind("figure", 3, [([3, 3, 3, 3, 8], 160, 20), ([3, 3, 9, 9], 216, 36), ([0, 0, 0, 0, 10], 160, 20)])
def _(d, top, st):
    k, m, s = len(d), int(mean(d)), int(root(var(d)))
    base = k * s * s
    g = lambda a: base + k * (a - m) ** 2
    assert m != s and base % st == 0 and g(0) % st == 0 and all(sum((x - p) ** 2 for x in d) == g(p) for p in range(9))
    hi = 2 * m + 2
    return P(f"${k}$ тоо байна. $S(a)$ нь тоо бүрээс $a$-г хасаад гарсан ялгавруудын квадратуудын нийлбэр. Зурагт $S(a)$-гийн графикийг өгчээ. Эдгээр ${k}$ тооны дундаж ба стандарт хазайлтыг олж, (дундаж, стандарт хазайлт) хосыг бичээрэй. {DIV[0]}",
             f"There are ${k}$ numbers. $S(a)$ is the sum of the squares of the differences between each number and $a$. The figure shows the graph of $S(a)$. Find the mean and the standard deviation of the ${k}$ numbers. Write them as (mean, standard deviation). {DIV[1]}",
             tup(m, s), [(tup(m, base), "least-value", ("Хоёр дахь тоо нь графикийн хамгийн бага утга. Түүнийг тоонуудын тоонд хувааж, язгуур гаргана.", "The second number is the least value on the graph. Divide it by how many numbers there are and take the root.")), (tup(m, s * s), "variance"),
                         (tup(0, s), "wrong-point", ("Дундаж нь график хамгийн доор байх $a$-гийн утга.", "The mean is the value of $a$ where the graph is lowest."))],
             (f"Квадратуудын нийлбэр $a$ дундажтай тэнцүү үед хамгийн бага болно. График $a = {m}$ үед хамгийн доор, $S({m}) = {base}$. Дисперс ${base} \\div {k} = {s * s}$, стандарт хазайлт ${s}$.", f"The sum of the squares is least when $a$ equals the mean. The graph is lowest at $a = {m}$, where $S({m}) = {base}$. The variance is ${base} \\div {k} = {s * s}$ and the standard deviation is ${s}$."),
             ("$a$ ямар байхад тоонуудаас $a$ хүртэлх зайн квадратуудын нийлбэр хамгийн бага болох вэ?", "For which $a$ is the sum of the squared distances from the numbers to $a$ least?"), [eq(f"sqrt(({'+'.join(f'({x}-{m})**2' for x in d)})/{k})", s), eq(f"{add(d)}/{k}", m)],
             fig=plane(x=(0, hi), y=(0, top), paths=curve(g, (0, hi), (0, top)), data=True, xStep=1, yStep=st, xLabel="a", yLabel="S(a)"))


@F_.kind("multi-step", 3, [(10, 50, 290, 8, 3), (6, 54, 540, 14, 2), (8, 48, 320, 2, 10)])
def _(k, s, s2, c, w):
    m = Q(s, k)
    v = Q(s2, k) - m * m
    a = root(v)
    ws, ws2 = s - c + w, s2 - c * c + w * w
    reach = {(0, 0)}  # whole-number readings with these sums really exist
    for _i in range(k - 1):
        reach = {(u + x, z + x * x) for u, z in reach for x in range(16) if u + x <= s - c and z + x * x <= s2 - c * c}
    assert (s - c, s2 - c * c) in reach and Q(ws2, k) > Q(ws, k) ** 2
    return P(f"${k}$ хэмжилтийн нийлбэр ${ws}$, квадратуудын нийлбэр ${ws2}$ гарав. Дараа нь ${c}$ гэсэн хэмжилтийг ${w}$ гэж буруу бичсэн нь мэдэгдэв. Алдааг засаад дундаж ба стандарт хазайлтыг олж, (дундаж, стандарт хазайлт) хосыг бичээрэй. {DIV[0]}",
             f"${k}$ readings gave the sum ${ws}$ and the sum of squares ${ws2}$. Then it was found that a reading of ${c}$ had been written as ${w}$ by mistake. Correct this and find the mean and the standard deviation. Write them as (mean, standard deviation). {DIV[1]}",
             tup(m, a), [(tup(m, v), "variance"), (tup(Q(ws, k), a), "mean-not-corrected", ("Дунджийг засаагүй байна.", "The mean was not corrected.")), (tup(s, a), "total", ("Эхний тоо нь нийлбэр. Хэмжилтийн тоонд хуваана.", "The first number is the sum. Divide it by the number of readings.")),
                         (tup(m, a + 1), "sd-again")],
             (f"Зөв нийлбэр ${ws} - {w} + {c} = {s}$, дундаж ${s} \\div {k} = {t(m)}$. Квадратуудын зөв нийлбэр ${ws2} - {w * w} + {c * c} = {s2}$. Дисперс ${s2} \\div {k} - {t(m)}^2 = {t(v)}$, стандарт хазайлт ${t(a)}$.", f"The right sum is ${ws} - {w} + {c} = {s}$ and the mean is ${s} \\div {k} = {t(m)}$. The right sum of squares is ${ws2} - {w * w} + {c * c} = {s2}$. The variance is ${s2} \\div {k} - {t(m)}^2 = {t(v)}$ and the standard deviation is ${t(a)}$."),
             ("Хоёр нийлбэрийг хоёуланг нь засаарай. Дисперс нь квадратуудын дунджаас дунджийн квадратыг хассантай тэнцүү.", "Correct both sums. The variance is the mean of the squares minus the square of the mean."), [eq(f"Rational({ws}-{w}+{c},{k})", m), eq(f"sqrt(Rational({ws2}-{w}**2+{c}**2,{k})-({S(m)})**2)", a)])


@F_.kind("reverse", 3, [(5, 13, 12, 25), (7, 5, 8, 5), (9, 15, 10, 9)])
def _(p, q, m, v):
    sol = [(x, y) for x in range(-40, 60) for y in range(x + 1, 60) if x + y + p + q == 4 * m and (x - m) ** 2 + (y - m) ** 2 + (p - m) ** 2 + (q - m) ** 2 == 4 * v]
    assert len(sol) == 1
    x, y = sol[0]
    s, r = x + y, 4 * v - (p - m) ** 2 - (q - m) ** 2
    e, g = x - m, y - m
    off = ("Нийлбэр нь зөв боловч дисперс таарахгүй байна.", "The sum is right, but the variance does not fit.")
    return P(f"${p}$, ${q}$, $x$, $y$ тоонуудын дундаж ${m}$, дисперс ${v}$. Дисперсийг $n$-д хувааж олсон, $x < y$. $(x,\\ y)$ хосыг олоорой.", f"The numbers ${p}$, ${q}$, $x$, $y$ have mean ${m}$ and variance ${v}$. The variance was found by dividing by $n$, and $x < y$. Find the pair $(x,\\ y)$.",
             tup(x, y), [(tup(x - 1, y + 1), "variance-off", off), (tup(e, g), "deviations", ("Энэ нь тоонуудын хазайлт. Дунджийг нэмнэ.", "Those are the deviations. Add the mean.")), (tup(x - 2, y + 2), "variance-off", off)],
             (f"$x + y = 4 \\cdot {m} - {p} - {q} = {s}$. Дөрвөн хазайлтын квадратуудын нийлбэр $4 \\cdot {v} = {4 * v}$, үүнээс $x$ ба $y$-ийнх ${r}$. Энэ хоёр хазайлтын нийлбэр ${s} - 2 \\cdot {m} = {s - 2 * m}$, квадратуудын нийлбэр ${r}$ тул хазайлтууд нь ${e}$ ба ${g}$. Иймд $x = {x}$, $y = {y}$.",
              f"$x + y = 4 \\cdot {m} - {p} - {q} = {s}$. The four squared deviations add up to $4 \\cdot {v} = {4 * v}$, and those of $x$ and $y$ to ${r}$. These two deviations have the sum ${s} - 2 \\cdot {m} = {s - 2 * m}$ and their squares add up to ${r}$, so they are ${e}$ and ${g}$. So $x = {x}$ and $y = {y}$."),
             ("Дунджаас $x + y$-ийг, дисперсээс $x$ ба $y$-ийн хазайлтын квадратуудын нийлбэрийг олоорой.", "The mean gives $x + y$. The variance gives the sum of the squared deviations of $x$ and $y$."),
             [eq(f"({p}+{q}+({x})+({y}))/4", m), eq(f"(({p}-{m})**2+({q}-{m})**2+({x}-{m})**2+({y}-{m})**2)/4", v)])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Давтамжийн хүснэгт ба тархалтын хэлбэр", "Frequency tables and shape"),
         ("Тэгш хэмтэй тархалтад дундаж ба стандарт хазайлт, хазайсан тархалтад медиан ба КХД тохирно.", "The mean and standard deviation suit a symmetric shape, the median and IQR suit a skewed one."),
         ("Давтамж ба хэлбэрээс хураангуй тоонуудыг олж, тохирох хосыг авах.", "Find summaries from frequencies and shape, and take the pair that fits."),
         ("Утга бүр давтамжийнхаа тоогоор орно. Бүлэглэсэн өгөгдөлд интервалын голын утгыг авна.", "Each value counts as many times as its frequency. For grouped data use the middle of each interval."))


@G.kind("recall", 2, [({2: 1, 4: 6, 6: 1}, 3), ({1: 1, 5: 6, 9: 1}, 2), ({4: 4, 9: 1}, 4)])
def _(f, k):
    s = root(var(flat(f)))
    d2 = flat({v: c * k for v, c in f.items()})
    assert root(var(d2)) == s and mean(d2) == mean(flat(f))
    v = list(f)
    rows = [["$K$", *[n(f[x]) for x in v]], ["$L$", *[n(k * f[x]) for x in v]]]
    return P(f"Хүснэгтэд $K$ ба $L$ бүлгийн утгуудын давтамжийг өгчээ. $K$ бүлгийн стандарт хазайлт ${t(s)}$ бол $L$ бүлгийн стандарт хазайлт хэд вэ? {DIV[0]}{table(['Утга', *map(n, v)], rows)}",
             f"The table gives the frequencies of the values in groups $K$ and $L$. The standard deviation of group $K$ is ${t(s)}$. What is the standard deviation of group $L$? {DIV[1]}{table(['Value', *map(n, v)], rows)}",
             n(s), [(n(k * s), "scaled", (f"Утгууд биш, давтамж нь ${k}$ дахин ихэссэн.", f"The frequencies are ${k}$ times as large, not the values.")), (n(s / k), "divided", ("Утгын тоо олон боллоо гээд тархалт багасахгүй.", "Having more values does not make the spread smaller.")), (n(k * k * s), "scaled", ("Утгууд нь ижил тул тархалт ихсэхгүй.", "The values are the same, so the spread does not grow.")), (n(s + k), "added", ("Давтамжийн өсөлтийг стандарт хазайлт дээр нэмжээ.", "The growth of the frequencies was added to the standard deviation."))],
             (f"$L$ бүлэгт утга бүр ${k}$ дахин олон удаа орсон. Хазайлтын квадратуудын нийлбэр ч, утгын тоо ч ${k}$ дахин их тул хуваахад ижил тоо гарна. Стандарт хазайлт ${t(s)}$ хэвээр.", f"In group $L$ each value occurs ${k}$ times as often. The sum of the squared deviations and the number of values are both ${k}$ times as large, so dividing gives the same number. The standard deviation is still ${t(s)}$."),
             ("Хазайлтын квадратуудын нийлбэр хэд дахин ихэссэн бэ? Утгын тоо хэд дахин ихэссэн бэ?", "How many times as large is the sum of the squared deviations? And the number of values?"),
             [eq(f"sqrt(({'+'.join(f'{k * c}*({x}-{S(mean(d2))})**2' for x, c in f.items())})/{len(d2)})", s)])


@G.kind("figure", 2, [(2, 1, 0, 1, (2, 1, 3, 2, 2)), (2, 1, 1, 1, (3, 3, 1, 2, 1)), (2, 1, 2, 1, (1, 1, 5, 2, 1))])
def _(_a, _b, v0, _c, w):
    vals = [v0 + i for i in range(5)]
    res = {(five(d)[1], five(d)[3]) for d in (flat({v: c * k for v, c in zip(vals, w)}) for k in (1, 2, 3, 4, 7, 10))}
    assert len(res) == 1 and sum(w) == 10
    q1, q3 = res.pop()
    a = q3 - q1
    cum = [Q(sum(w[:i + 1]), 10) for i in range(5)]
    i, j = vals.index(q1), vals.index(q3)
    again = ("Харьцангуй давтамжуудыг эхнээс нь нэмж, $0.25$ ба $0.75$-ыг аль утга дээр давахыг дахин олоорой.", "Add up the relative frequencies from the start and find again at which values they pass $0.25$ and $0.75$.")
    return P("Диаграммд айлын хүүхдийн тооны харьцангуй давтамжийг өгчээ. Жишээ нь $0.2$ гэвэл бүх айлын $20\\%$ гэсэн үг. Нийт хэдэн айл байгаа нь мэдэгдэхгүй. Хүүхдийн тооны КХД-г олоорой.", "The bar graph gives the relative frequency of the number of children in a family. For example, $0.2$ means $20\\%$ of all the families. It is not known how many families there are. Find the IQR of the number of children.",
             n(a), [(n(4), "range", ("Энэ нь далайц.", "That is the range.")), (n(a + 1), "miscounted", again), (n(a - 1), "miscounted", again),
                    (("олох боломжгүй", "cannot be found"), "needs-n", ("Айлын тоо хэд ч байсан харьцангуй давтамжаас квартилуудыг олж болно.", "Whatever the number of families, the quartiles can be found from the relative frequencies."))],
             (f"Харьцангуй давтамжуудыг эхнээс нь нэмбэл {lst(cum)}. Нийлбэр $0.25$-ыг ${t(q1)}$ дээр, $0.75$-ыг ${t(q3)}$ дээр давна. $Q_1 = {t(q1)}$, $Q_3 = {t(q3)}$, КХД ${t(q3)} - {t(q1)} = {t(a)}$.", f"Added up from the start, the relative frequencies give {lst(cum)}. The sum passes $0.25$ at ${t(q1)}$ and $0.75$ at ${t(q3)}$. $Q_1 = {t(q1)}$, $Q_3 = {t(q3)}$ and the IQR is ${t(q3)} - {t(q1)} = {t(a)}$."),
             ("Айлуудыг хүүхдийн тоогоор эгнүүлээд дөрөвний нэгд нь зогсох айл хэдэн хүүхэдтэй вэ?", "If the families stand in order of the number of children, how many children has the family one quarter of the way along?"),
             [f"{S(cum[i])} > Rational(1,4)", f"{S(cum[i] - Q(w[i], 10))} < Rational(1,4)", f"{S(cum[j])} > Rational(3,4)", f"{S(cum[j] - Q(w[j], 10))} < Rational(3,4)", eq(f"{S(q3)}-{S(q1)}", a)],
             fig=distbars({v: Fr(c, 10) for v, c in zip(vals, w)}, ("Хүүхдийн тоо", "Children"), ("Харьцангуй давтамж", "Relative frequency")))


@G.kind("figure", 2, [("r", [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 15, 17, 24, 33, 42]), ("s", [2, 11, 14, 17, 21, 22, 23, 24, 27, 28, 29, 33, 36, 39, 49]), ("l", [4, 13, 27, 32, 36, 38, 41, 42, 43, 44, 45, 46, 47, 48])])
def _(kind, d):
    cs = [sum(1 for x in d if 10 * i <= x < 10 * i + 10) for i in range(5)]
    assert sum(cs) == len(d)
    m, md = mean(d), med(d)
    M, sd, K = Q(round(float(m) * 10), 10), Q(round(float(var(d)) ** .5 * 10), 10), iqr(d)
    assert (cs == cs[::-1]) == (kind == "s") and {"r": m > md + 2, "s": abs(m - md) <= 1, "l": m < md - 2}[kind]
    good, bad = ((M, sd), (md, K)) if kind == "s" else ((md, K), (M, sd))
    shape = {"r": ("Гистограмм баруун тийш хазайсан", "The histogram is skewed to the right"), "s": ("Гистограмм тэгш хэмтэй", "The histogram is symmetric"), "l": ("Гистограмм зүүн тийш хазайсан", "The histogram is skewed to the left")}[kind]
    name = ("дундаж ба стандарт хазайлт", "the mean and the standard deviation") if kind == "s" else ("медиан ба КХД", "the median and the IQR")
    no = ("Тэгш хэмтэй тархалтад бүх утгыг ашигладаг хосыг авна.", "For a symmetric shape take the pair that uses every value.") if kind == "s" else ("Урт сүүл энэ хосыг хоёуланг нь өөр рүүгээ татна. Тэсвэртэй хосыг авна.", "The long tail pulls both of these. Take the resistant pair.")
    mix = ("Мэдрэмтгий ба тэсвэртэй хэмжүүрийг хольжээ. Хичээлд үзсэн хосоор нь авна.", "That mixes a sensitive and a resistant measure. Take them in the pairs from the lesson.")
    row = [[n(M), n(md), n(sd), n(K)]]
    return P(f"Тэгш хэмтэй тархалтыг дундаж ба стандарт хазайлтаар, хазайсан тархалтыг медиан ба КХД-аар дүрсэлдэг. Зурагт өгсөн тархалтад тохирох хоёр тоог хүснэгтээс олж, (төв, тархалт) хосыг бичээрэй.{table(['Дундаж', 'Медиан', 'Стандарт хазайлт', 'КХД'], row)}", f"A symmetric distribution is described by its mean and standard deviation, a skewed one by its median and IQR. Find in the table the pair that suits the distribution in the figure. Write it as (center, spread).{table(['Mean', 'Median', 'Standard deviation', 'IQR'], row)}",
             tup(*good), [(tup(*bad), "wrong-pair", no), (tup(good[0], bad[1]), "mixed-pair", mix), (tup(bad[0], good[1]), "mixed-pair", mix)],
             (f"{shape[0]} тул {name[0]} тохирно: {tup(*good)}.", f"{shape[1]}, so {name[1]} fit: {tup(*good)}."),
             ("Гистограмм тэгш хэмтэй юу, эсвэл нэг талдаа урт сүүлтэй юу?", "Is the histogram symmetric, or does it have a long tail on one side?"), [f"{S(abs(m - md))} {'<= 1' if kind == 's' else '> 2'}"], fig=hist(0, 10, cs, ("Утга", "Value"), ("Давтамж", "Frequency")))


@G.kind("reverse", 2, [({3: 1, 5: 4, 7: 6, 9: 4, 11: 1}, (3, 9)), ({10: 2, 20: 2, 30: 12, 40: 2, 50: 2}, (20, 50)), ({2: 1, 8: 2, 10: 3, 12: 2, 18: 1}, (2, 8))])
def _(f, shown):
    v, d = list(f), flat(f)
    N, m, mid = len(d), mean(d), v[2]
    s = root(var(d))
    end, inn = f[v[0]], f[v[1]]
    assert m == mid and sorted(2 * mid - x for x in d) == d and {min(v.index(x), 4 - v.index(x)) for x in shown} == {0, 1}
    e, g = mid - v[0], mid - v[1]
    tot, mad = 2 * end * e * e + 2 * inn * g * g, Q(2 * end * e + 2 * inn * g, N)
    assert tot == N * s * s
    cells = [n(f[x]) if x in shown else "?" for x in v]
    return P(f"Хүснэгтэд ${N}$ утгын давтамжийг өгчээ. Тархалт голынхоо хувьд яг тэгш хэмтэй. Зарим давтамж дутуу байна. Бүх ${N}$ утгын стандарт хазайлтыг олоорой. {DIV[0]}{table(['Утга', *map(n, v)], [['Давтамж', *cells]])}",
             f"The table gives the frequencies of ${N}$ values. The distribution is exactly symmetric about its middle. Some of the frequencies are missing. Find the standard deviation of all ${N}$ values. {DIV[1]}{table(['Value', *map(n, v)], [['Frequency', *cells]])}",
             n(s), [(n(s * s), "variance"), (n(m), "mean-not-sd", ("Энэ нь дундаж.", "That is the mean.")), (n(mad), "not-squared", ("Хазайлтуудыг квадрат зэрэгт дэвшүүлээгүй, зөвхөн хэмжээг нь дундажлажээ.", "The deviations were not squared. Only their sizes were averaged.")),
                    (n(tot), "not-divided", ("Энэ нь хазайлтын квадратуудын нийлбэр.", "That is the sum of the squared deviations."))],
             (f"Тэгш хэмээс давтамжууд ${end}$, ${inn}$, $?$, ${inn}$, ${end}$ болно. Голынх нь ${N} - 2 \\cdot ({end} + {inn}) = {f[mid]}$. Дундаж нь голын утга ${mid}$. Хазайлтын квадратуудын нийлбэр $2 \\cdot {end} \\cdot {e}^2 + 2 \\cdot {inn} \\cdot {g}^2 = {tot}$. Дисперс ${tot} \\div {N} = {t(s * s)}$, стандарт хазайлт ${t(s)}$.",
              f"By symmetry the frequencies are ${end}$, ${inn}$, $?$, ${inn}$, ${end}$. The middle one is ${N} - 2 \\cdot ({end} + {inn}) = {f[mid]}$. The mean is the middle value ${mid}$. The squared deviations add up to $2 \\cdot {end} \\cdot {e}^2 + 2 \\cdot {inn} \\cdot {g}^2 = {tot}$. The variance is ${tot} \\div {N} = {t(s * s)}$ and the standard deviation is ${t(s)}$."),
             ("Голоос ижил зайд байгаа хоёр утгын давтамж тэнцүү. Дундаж нь аль утга вэ?", "Two values equally far from the middle have equal frequencies. Which value is the mean?"),
             [eq(f"sqrt(({'+'.join(f'{c}*({x}-{mid})**2' for x, c in f.items())})/{N})", s), eq("+".join(map(str, f.values())), N)])


@G.kind("multi-step", 3, [{3: 2, 4: 6, 5: 9, 6: 5, 7: 1, 10: 2}, {1: 3, 8: 2, 9: 5, 10: 12, 11: 6, 12: 2}, {0: 1, 5: 3, 6: 8, 7: 7, 8: 4, 12: 2}])
def _(f):
    d = flat(f)
    N, q = len(d), five(d)
    i = q[3] - q[1]
    lo, hi = q[1] - Q(3, 2) * i, q[3] + Q(3, 2) * i
    v = list(f)
    out = [x for x in v if x < lo or x > hi]
    near = [x for x in v if x not in out]
    a = sum(f[x] for x in out)
    assert out and a != len(out)
    o = odd(N, True)
    tb = lambda b, p: table([b, p], [[n(x), n(f[x])] for x in v])
    return P(f"Хүснэгтэд ${N}$ сурагч тус бүр хэдэн ном уншсаныг өгчээ. $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр хэдэн сурагчийн уншсан номын тоо онцгой утга болох вэ?{o[0]}{tb('Номын тоо', 'Сурагчийн тоо')}",
             f"The table shows how many books ${N}$ pupils read. By the $1.5 \\cdot (Q_3 - Q_1)$ rule, for how many pupils is the number of books an outlier?{o[1]}{tb('Books', 'Pupils')}",
             n(a), [(n(len(out)), "values-not-pupils", ("Хэдэн өөр онцгой утга байгааг тоолжээ. Тийм утгатай сурагчдыг тоолно.", "That counts the different outlying values. Count the pupils who have them.")), (n(0), "none", ("Хоёр хилийг олоод захын утгуудыг шалгаарай.", "Find the two fences and test the end values.")),
                    (n(a + f[near[-1]]), "one-more-value", (f"${near[-1]}$ нь дээд хилээс хэтрээгүй.", f"${near[-1]}$ is not above the upper fence.")), (n(a + f[near[0]]), "one-more-value", (f"${near[0]}$ нь доод хилээс доош ороогүй.", f"${near[0]}$ is not below the lower fence."))],
             (f"$Q_1 = {t(q[1])}$, $Q_3 = {t(q[3])}$, КХД ${t(i)}$. Доод хил ${t(q[1])} - 1.5 \\cdot {t(i)} = {t(lo)}$, дээд хил ${t(q[3])} + 1.5 \\cdot {t(i)} = {t(hi)}$. Хилээс цааш байгаа утга: {lst(out)}. Ийм сурагч нийт ${a}$.", f"$Q_1 = {t(q[1])}$, $Q_3 = {t(q[3])}$ and the IQR is ${t(i)}$. The lower fence is ${t(q[1])} - 1.5 \\cdot {t(i)} = {t(lo)}$ and the upper fence is ${t(q[3])} + 1.5 \\cdot {t(i)} = {t(hi)}$. Values beyond the fences: {lst(out)}. That is ${a}$ pupils in all."),
             ("Давтамжуудыг эхнээс нь нэмж, квартилуудын байрыг олоорой.", "Add up the frequencies from the start to find the places of the quartiles."), [eq(f"{S(q[1])}-Rational(3,2)*({S(q[3])}-{S(q[1])})", lo), eq(f"{S(q[3])}+Rational(3,2)*({S(q[3])}-{S(q[1])})", hi), eq("+".join(str(f[x]) for x in out), a), *[f"Or({x} < {S(lo)}, {x} > {S(hi)})" for x in out], *[f"And({x} >= {S(lo)}, {x} <= {S(hi)})" for x in near]])


@G.kind("reverse", 3, [([0, 10, 20, 30, 40], [3, 7, 5, 5], (1, 2)), ([2, 6, 10, 14, 18], [5, 9, 7, 4], (1, 2)), ([10, 30, 50, 70, 90], [11, 8, 5, 6], (0, 2))])
def _(ed, f, un):
    mid = [Q(a + b, 2) for a, b in zip(ed, ed[1:])]
    N = sum(f)
    m = sum(x * c for x, c in zip(mid, f)) / N
    i, j = un
    kn = [u for u in range(4) if u not in un]
    rest = N - sum(f[u] for u in kn)
    known = sum(mid[u] * f[u] for u in kn)
    need = m * N - known
    assert [(a, rest - a) for a in range(rest + 1) if a * mid[i] + (rest - a) * mid[j] == need] == [(f[i], f[j])]
    a, b = f[i], f[j]
    cells = ["$a$" if u == i else "$b$" if u == j else n(f[u]) for u in range(4)]
    iv = [f"$[{p},\\ {q})$" for p, q in zip(ed, ed[1:])]
    lm = f"{t(mid[i])}a + {t(mid[j])}b"
    off = ("Нийлбэр нь зөв боловч дундаж таарахгүй байна.", "The total is right, but the mean does not fit.")
    return P(f"${N}$ хэмжилтийг бүлэглэжээ. Интервалын голын утгаар тооцсон дундаж ${t(m)}$. $(a,\\ b)$ хосыг олоорой.{table(['Интервал', *iv], [['Давтамж', *cells]])}", f"${N}$ readings are grouped. The mean worked out with the middles of the intervals is ${t(m)}$. Find the pair $(a,\\ b)$.{table(['Interval', *iv], [['Frequency', *cells]])}",
             tup(a, b), [(tup(b, a), "swapped", ("$a$ ба $b$-г сольжээ. Дунджийг бодож шалгаарай.", "$a$ and $b$ are swapped. Check the mean.")), (tup(a + 1, b - 1), "mean-off", off), (tup(a - 1, b + 1), "mean-off", off), (tup(a + 2, b - 2), "mean-off", off)],
             (f"Давтамжаас $a + b = {rest}$. Нийлбэр ${N} \\cdot {t(m)} = {t(N * m)}$, үүнээс мэдэгдэж байгаа хоёр интервалынх ${t(known)}$. Иймд ${lm} = {t(need)}$. Хоёр тэгшитгэлээс $a = {a}$, $b = {b}$.", f"The frequencies give $a + b = {rest}$. The total is ${N} \\cdot {t(m)} = {t(N * m)}$ and the two known intervals give ${t(known)}$ of it. So ${lm} = {t(need)}$. The two equations give $a = {a}$, $b = {b}$."),
             ("Нэг тэгшитгэлийг хэмжилтийн тооноос, нөгөөг нь дунджаас зохиоорой.", "Get one equation from the number of readings and the other from the mean."), [eq(f"({'+'.join(f'{S(x)}*{c}' for x, c in zip(mid, f))})/{N}", m), eq("+".join(map(str, f)), N)])


@G.kind("reverse", 3, [((1, 2, 3), (3, 5, 2)), ((0, 1, 2), (2, 12, 6)), ((1, 3, 5), (2, 5, 3))])
def _(v, f):
    d = flat(dict(zip(v, f)))
    N, m, vv = len(d), mean(d), var(d)
    s = root(vv)
    s1, s2 = m * N, sum(x * x for x in d)
    sol = [(a, b, N - a - b) for a in range(N + 1) for b in range(N + 1 - a) if a * v[0] + b * v[1] + (N - a - b) * v[2] == s1 and a * v[0] ** 2 + b * v[1] ** 2 + (N - a - b) * v[2] ** 2 == s2]
    assert sol == [tuple(f)] and s2 == N * (s * s + m * m)
    lin = lambda c: " + ".join(("" if k == 1 else str(k)) + q for k, q in zip(c, "abc") if k)
    off = ("Дундаж нь таарч байгаа боловч стандарт хазайлт таарахгүй.", "The mean fits, but the standard deviation does not.")
    return P(f"Хүснэгтийн ${N}$ утгын дундаж ${t(m)}$, стандарт хазайлт ${t(s)}$. {DIV[0]} Давтамжуудыг олж, $(a,\\ b,\\ c)$ гэж бичээрэй.{table(['Утга', *map(n, v)], [['Давтамж', '$a$', '$b$', '$c$']])}", f"The ${N}$ values in the table have mean ${t(m)}$ and standard deviation ${t(s)}$. {DIV[1]} Find the frequencies and write them as $(a,\\ b,\\ c)$.{table(['Value', *map(n, v)], [['Frequency', '$a$', '$b$', '$c$']])}",
             tup(*f), [(tup(f[2], f[1], f[0]), "swapped", ("Дараалал эсрэг байна. Дунджийг бодож шалгаарай.", "The order is reversed. Check the mean.")), (tup(f[0] - 1, f[1] + 2, f[2] - 1), "spread-off", off), (tup(f[0] + 1, f[1] - 2, f[2] + 1), "spread-off", off)],
             (f"Утгын тооноос $a + b + c = {N}$. Нийлбэрээс ${lin(v)} = {N} \\cdot {t(m)} = {t(s1)}$. Квадратуудын нийлбэрээс ${lin([x * x for x in v])} = {N} \\cdot ({t(s)}^2 + {t(m)}^2) = {s2}$. Гурван тэгшитгэлээс $a = {f[0]}$, $b = {f[1]}$, $c = {f[2]}$.", f"The number of values gives $a + b + c = {N}$. The sum gives ${lin(v)} = {N} \\cdot {t(m)} = {t(s1)}$. The sum of the squares gives ${lin([x * x for x in v])} = {N} \\cdot ({t(s)}^2 + {t(m)}^2) = {s2}$. The three equations give $a = {f[0]}$, $b = {f[1]}$, $c = {f[2]}$."),
             ("Утгын тоо, нийлбэр, квадратуудын нийлбэрээс гурван тэгшитгэл гарна.", "The number of values, their sum and the sum of their squares give three equations."), [eq(f"({'+'.join(f'{x}*{c}' for x, c in zip(v, f))})/{N}", m), eq(f"sqrt(({'+'.join(f'{x * x}*{c}' for x, c in zip(v, f))})/{N}-({S(m)})**2)", s)])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдааг олох ба холимог бодлого", "Find the mistake and mixed problems"),
         ("Хураангуй тоо бүр аль утгуудаас хамаарахыг бодоорой.", "Think about which values each summary depends on."),
         ("Буруу дүгнэлтийг илрүүлэх, хэд хэдэн хэмжүүрийг хамтад нь ашиглах.", "Spot wrong conclusions and use several measures together."),
         ("$n$ утгын дундаж $\\bar{x}$, стандарт хазайлт $\\sigma$ бол нийлбэр нь $n \\cdot \\bar{x}$, квадратуудын нийлбэр нь $n \\cdot (\\sigma^2 + \\bar{x}^2)$.", "If $n$ values have mean $\\bar{x}$ and standard deviation $\\sigma$, their sum is $n \\cdot \\bar{x}$ and the sum of their squares is $n \\cdot (\\sigma^2 + \\bar{x}^2)$."))


@H.kind("find-the-mistake", 2, [([1, 3, 7, 9], 3), ([2, 6, 8, 12], 4), ([2, 4, 4, 10], 1)])
def _(d, bad):
    k, m = len(d), mean(d)
    m1 = med(d) if bad == 1 else m
    dv = [x - m1 for x in d]
    s = [e * abs(e) if bad == 3 else e * e for e in dv]
    tot, good, true = sum(s), var(d), sum((x - m) ** 2 for x in d)
    div = k - 1 if bad == 4 else k
    assert (m1 != m, False, tot != sum(e * e for e in dv), div != k, False).index(True) == bad - 1
    L = [n(m1), lst(dv), lst(s), f"${t(tot)} \\div {div} = {t(tot / div)}$", sq(tot / div)]
    nm = [("Дундаж", "Mean"), ("Хазайлтууд", "Deviations"), ("Квадратууд", "Squares"), ("Нийлбэрийг хуваах", "Divide the sum"), ("Язгуур", "Root")]
    why = {3: ("Сөрөг тооны квадрат эерэг байна.", "The square of a negative number is positive."), 4: (f"Бүлгийг бүтнээр нь авсан тул ${k - 1}$ биш, ${k}$ тоонд хуваана.", f"The whole group was taken, so divide by ${k}$, not by ${k - 1}$."),
           1: (f"Дунджийн оронд медианыг авчээ. Дундаж нь ${sum(d)} \\div {k} = {t(m)}$.", f"The median was taken in place of the mean. The mean is ${sum(d)} \\div {k} = {t(m)}$.")}[bad]
    tb = lambda i, h: table(h, [[f"${u + 1}$", nm[u][i], L[u]] for u in range(5)])
    return P(f"Бүлгийн бүх гишүүний оноо {lst(d)}. Дорж энэ бүлгийн стандарт хазайлтыг $n$-д хувааж олох ёстой байв. Түүний бодолтын хамгийн эхний буруу мөрийн дугаарыг бичээрэй.{tb(0, ['Мөр', 'Алхам', 'Дорж юу бичсэн'])}",
             f"The scores of all the members of a group are {lst(d)}. Dorj had to find the standard deviation of this group, dividing by $n$. Write the number of the first wrong line in his work.{tb(1, ['Line', 'Step', 'What Dorj wrote'])}",
             n(bad), [(n(i), "line") for i in (4, 5, 2, 3, 1) if i != bad], (f"Алдаа {th(bad)} мөрөнд байна. {why[0]} Зөв дисперс ${t(true)} \\div {k} = {t(good)}$, стандарт хазайлт {sq(good)}.", f"The mistake is in line ${bad}$. {why[1]} The right variance is ${t(true)} \\div {k} = {t(good)}$ and the standard deviation is {sq(good)}."),
             ("Мөр бүрийг өмнөх мөрөөс нь дахин бодоорой.", "Work out each line again from the one before it."), [eq(f"({'+'.join(f'({x}-{S(m)})**2' for x in d)})/{k}", good), {1: f"Ne({S(m1)}, {S(m)})", 3: f"Ne({S(tot)}, {S(true)})", 4: f"Ne({div}, {k})"}[bad]])


@H.kind("compare", 2, [([8, 3, 9, 8, 8], [7, 9, 7, 7, 7]), ([9, 9, 1, 9, 9], [7, 7, 10, 7, 7]), ([5, 5, 5, 10, 5], [8, 0, 8, 8, 5])])
def _(x, y):
    tr = lambda d: mean(sorted(d)[1:-1])
    u, v = tr(x), tr(y)
    old, new = "A" if mean(x) > mean(y) else "B", "A" if u > v else "B"
    a, ds = abs(u - v), abs(mean(x) - mean(y))
    assert old != new and a > 0 and ds > 0
    s = [sum(sorted(z)[1:-1]) for z in (x, y)]
    rows = lambda q: [[f"{q[0]}${z}${q[1]}", *map(n, d)] for z, d in (("A", x), ("B", y))]
    R = [f"${i}$" for i in range(1, 6)]
    return P(f"Дууны тэмцээнд таван шүүгч оноо өгөв. Бүх онооны дунджаар ${old}$ дуучин түрүүлнэ. Шинэ дүрмээр дуучин бүрийн хамгийн их нэг, хамгийн бага нэг оноог хасаад үлдсэнийг нь дундажлана. Шинэ дүрмээр аль дуучин, хэдэн оноогоор түрүүлэх вэ? (дуучны үсэг, дунджийн ялгавар) хосыг бичээрэй.{table(['Шүүгч', *R], rows(('', ' дуучин')))}",
             f"Five judges gave points in a singing contest. By the mean of all the points singer ${old}$ wins. Under a new rule one greatest and one least point of each singer are left out, and the mean of the rest is taken. Which singer wins under the new rule, and by how many points? Write the pair (letter of the singer, difference of the means).{table(['Judge', *R], rows(('Singer ', '')))}",
             f"$({new},\\ {t(a)})$", [(f"$({old},\\ {t(ds)})$", "old-rule", ("Энэ нь хуучин дүрмийн үр дүн.", "That is the result under the old rule.")), (f"$({old},\\ {t(a)})$", "wrong-singer", ("Ялгавар зөв, харин аль дуучны дундаж их болохыг дахин хараарай.", "The difference is right, but look again at whose mean is greater.")), (f"$({new},\\ {t(3 * a)})$", "total", ("Энэ нь үлдсэн гурван онооны нийлбэрийн ялгавар. Дунджийн ялгаврыг олно.", "That is the difference of the totals of the three points left. Find the difference of the means."))],
             (f"$A$: үлдсэн гурван онооны дундаж ${t(s[0])} \\div 3 = {t(u)}$. $B$: ${t(s[1])} \\div 3 = {t(v)}$. ${new}$ дуучин ${t(max(u, v))} - {t(min(u, v))} = {t(a)}$ оноогоор түрүүлнэ. Нэг шүүгчийн хэт өөр оноо дунджийг татаж байжээ.", f"$A$: the mean of the three points left is ${t(s[0])} \\div 3 = {t(u)}$. $B$: ${t(s[1])} \\div 3 = {t(v)}$. Singer ${new}$ wins by ${t(max(u, v))} - {t(min(u, v))} = {t(a)}$. One judge’s very different point had been pulling the mean."),
             ("Дуучин бүрийн оноог эрэмбэлээд хоёр захаас нь нэг нэг оноог хасаарай.", "Put each singer’s points in order and leave out one at each end."), [eq(f"Rational({s[0]},3)-Rational({s[1]},3)", u - v), f"{add(x)} {'>' if old == 'A' else '<'} {add(y)}"])


@H.kind("multi-step", 2, [(10, 20, 22, 19, 13, 28, 1), (8, 40, 37, 41, 30, 50, 0), (12, 15, 16, 14, 10, 24, 1)])
def _(k, m0, m1, md, lo, hi, up):
    ch = k * (m1 - m0)
    was = hi if up else lo
    a = was + ch
    r0, r1 = hi - lo, (a - lo if up else hi - a)
    # data with the first summaries exists: the two middle values are md, the rest lie on their own sides
    rest, side = k * m0 - lo - hi - 2 * md, k // 2 - 2
    assert side * (lo + md) <= rest <= side * (md + hi) and lo < md < hi and r1 - r0 == abs(ch)
    nm = ("хамгийн их", "greatest") if up else ("хамгийн бага", "least")
    vb = ("ихэссэн", "up", "+") if up else ("багассан", "down", "-")
    g = abs(m1 - m0)
    return P(f"${k}$ утгын нэгийг өөрчлөв. Хүснэгтэд өмнөх ба дараах хураангуйг өгчээ. Өмнө нь хамгийн бага утга ${lo}$, хамгийн их утга ${hi}$ байв. Одоо {nm[0]} утга хэд вэ?{table(['', 'Дундаж', 'Медиан', 'Далайц'], [['Өмнө', n(m0), n(md), n(r0)], ['Дараа', n(m1), n(md), n(r1)]])}",
             f"One of ${k}$ values was changed. The table gives the summaries before and after. Before the change the least value was ${lo}$ and the greatest was ${hi}$. What is the {nm[1]} value now?{table(['', 'Mean', 'Median', 'Range'], [['Before', n(m0), n(md), n(r0)], ['After', n(m1), n(md), n(r1)]])}",
             n(a), [(n(was), "unchanged"), (n(was + m1 - m0), "mean-shift", (f"Дунджийн өөрчлөлтийг шууд хэрэглэжээ. Нийлбэр түүнээс ${k}$ дахин их өөрчлөгдсөн.", f"The change of the mean was used directly. The total changed by ${k}$ times as much.")), (n(r1), "range-not-value", ("Энэ нь далайц. Утга биш.", "That is the range, not the value.")), (n(abs(ch)), "change-only", ("Энэ нь утга хэдээр өөрчлөгдснийг заана.", "That is by how much the value changed."))],
             (f"Дундаж {W(g, 'ins')} {vb[0]} тул нийлбэр ${k} \\cdot {g} = {abs(ch)}$ нэгжээр {vb[0]}. Далайц ч яг тэр хэмжээгээр өссөн: ${r1} - {r0} = {abs(ch)}$. Иймд {nm[0]} утга өөрчлөгдсөн: ${was} {vb[2]} {abs(ch)} = {a}$.", f"The mean went {vb[1]} by ${g}$, so the total went {vb[1]} by ${k} \\cdot {g} = {abs(ch)}$. The range grew by exactly the same amount: ${r1} - {r0} = {abs(ch)}$. So it was the {nm[1]} value that changed: ${was} {vb[2]} {abs(ch)} = {a}$."),
             ("Нийлбэр хэдээр өөрчлөгдсөн бэ? Далайцын өөрчлөлттэй жишээрэй.", "By how much did the total change? Compare this with the change of the range."), [eq(f"{was}+{k}*({m1}-{m0})", a), eq(f"{a}-{lo}" if up else f"{hi}-({a})", r1)])


@H.kind("find-the-mistake", 3, [(6, 40, 60, 14), (10, 0, 10, 7), (8, 12, 20, 6)])
def _(k, lo, hi, w):
    a, mid = Q(hi - lo, 2), Q(lo + hi, 2)
    best = max(var([lo] * i + [mid] * j + [hi] * (k - i - j)) for i in range(k + 1) for j in range(k + 1 - i))
    assert best == a * a and w > a and k % 2 == 0
    return P(f"${k}$ сурагчийн оноо бүгд {W(lo, 'abl')} багагүй, {W(hi, 'abl')} ихгүй. Сарнай стандарт хазайлтыг ${w}$ гэж олсон нь боломжгүй хариу. Эдгээр ${k}$ онооны стандарт хазайлт хамгийн ихдээ хэд байж болох вэ? {DIV[0]}",
             f"The scores of ${k}$ pupils are all at least ${lo}$ and at most ${hi}$. Sarnai found a standard deviation of ${w}$, which is impossible. What is the greatest standard deviation that these ${k}$ scores can have? {DIV[1]}",
             n(a), [(n(hi - lo), "range", ("Энэ нь далайц. Дундаж нь захын хоёр онооны хооронд байх тул бүх оноо дунджаас ийм хол байж чадахгүй.", "That is the largest range. The mean lies between the ends, so the scores cannot all be this far from it.")), (n(a * a), "variance"), (n(a / 2), "quarter", ("Оноонуудыг хоёр захад нь байрлуулж шалгаарай. Түүнээс их гарна.", "Put the scores at the two ends and check. It comes out larger.")), (n(mid), "mean-not-sd", ("Энэ нь голын оноо. Тархалтын хэмжүүр биш.", "That is the middle score, not a measure of spread."))],
             (f"Оноонууд дунджаас хамгийн хол байхын тулд тал нь ${lo}$, тал нь ${hi}$ байна. Тэгвэл дундаж ${t(mid)}$, оноо бүр түүнээс ${t(a)}$ зайд байгаа тул стандарт хазайлт ${t(a)}$. Үүнээс их байж чадахгүй.", f"The scores are farthest from the mean when half of them are ${lo}$ and half are ${hi}$. Then the mean is ${t(mid)}$ and every score is ${t(a)}$ away from it, so the standard deviation is ${t(a)}$. It cannot be more."),
             ("Оноонууд дунджаасаа аль болох хол байхын тулд хаана байрлах ёстой вэ?", "Where must the scores be to lie as far as possible from their mean?"), [eq(f"sqrt(({k // 2}*({lo}-{S(mid)})**2+{k // 2}*({hi}-{S(mid)})**2)/{k})", a), f"{w} > {S(a)}"])


@H.kind("explain", 3, [0, 1, 2])
def _(k):
    if k == 0:
        x, y = [0, 5, 5, 5, 5, 5, 5, 10], [1, 1, 1, 1, 9, 9, 9, 9]
        assert var(x) == Q(25, 4) and var(y) == 16 and var([0] * 4 + [10] * 4) == 25
        return claim(1, (("$A$ ба $B$ бүлэг тус бүр $8$ утгатай, $A$ бүлгийн далайц илүү их.", "$A$ бүлгийн стандарт хазайлт бас илүү их."), ("Groups $A$ and $B$ have $8$ values each, and the range of $A$ is greater.", "The standard deviation of $A$ is greater too.")),
                     {0: ("Далайц зөвхөн захын хоёр утгаас хамаарна. Бусад утга нь төвдөө бөөгнөрсөн $A$ бүлэг авч үзээрэй.", "The range depends on two end values only. Try a group $A$ whose other values sit at the center."), 2: ("$A$ бүлгийн утгууд хоёр захдаа байвал стандарт хазайлт нь ч их гарна.", "If the values of $A$ sit at its two ends, its standard deviation is greater too.")},
                     ("$A$ нь $0$, $5$, $5$, $5$, $5$, $5$, $5$, $10$ бол далайц $10$, дисперс $6.25$. $B$ нь $1$, $1$, $1$, $1$, $9$, $9$, $9$, $9$ бол далайц $8$, харин дисперс $16$. Харин $A$-гийн тал нь $0$, тал нь $10$ бол дисперс нь $25$ болно.", "If $A$ is $0$, $5$, $5$, $5$, $5$, $5$, $5$, $10$, its range is $10$ and its variance is $6.25$. If $B$ is $1$, $1$, $1$, $1$, $9$, $9$, $9$, $9$, its range is $8$ but its variance is $16$. But if half of $A$ is $0$ and half is $10$, its variance is $25$."),
                     ("Далайц хэдэн утгаас, стандарт хазайлт хэдэн утгаас хамаарах вэ?", "How many values does the range depend on? And the standard deviation?"))
    if k == 1:
        assert all(iqr(d) == iqr([-v for v in d]) and var(d) == var([-v for v in d]) for d in cwr(range(4), 6))
        return claim(0, (("Бүх утгыг $-1$-ээр үржүүлэв.", "КХД ч, стандарт хазайлт ч өөрчлөгдөхгүй."), ("Every value is multiplied by $-1$.", "Neither the IQR nor the standard deviation changes.")),
                     {1: ("Утгууд эсрэг эрэмбэтэй болох ч хоорондох зай нь бүгд хэвээр.", "The values come in the opposite order, but all the distances between them stay."), 2: ("Тархалт сөрөг болохгүй. Нэг жишээ бодоорой.", "A spread does not become negative. Work out an example.")},
                     ("Утгууд тоон шулуун дээр $0$-ийн нөгөө талд тэгш хэмтэй очно. Хоорондох зай хэвээр тул тархалтын хэмжүүр бүр хэвээр. Харин төв өөрчлөгдөж болно.", "The values are reflected to the other side of $0$ on the number line. The distances between them stay, so every measure of spread stays. The center can change."),
                     ("$1,\\ 2,\\ 5$ гэсэн утгуудын хоорондох зайг $-1$-ээр үржүүлэхээс өмнө ба дараа нь жишээрэй.", "Compare the distances between the values $1,\\ 2,\\ 5$ before and after multiplying by $-1$."))
    assert all(med(d) - five(d)[1] <= iqr(d) for d in cwr(range(4), 7))
    return claim(2, (("", "КХД нь медиан ба $Q_1$ хоёрын ялгавраас бага."), ("", "The IQR is less than the difference between the median and $Q_1$.")),
                 {0: ("Медиан нь $Q_1$ ба $Q_3$ хоёрын хооронд байдаг. Ялгавруудыг жишээрэй.", "The median lies between $Q_1$ and $Q_3$. Compare the differences."), 1: ("Медиан хайрцгийн захад байсан ч ялгавар нь КХД-аас хэтрэхгүй.", "Even when the median is at the edge of the box, the difference is not more than the IQR.")},
                 ("Медиан $Q_3$-аас их байж чадахгүй. Тиймээс медиан ба $Q_1$ хоёрын ялгавар хамгийн ихдээ $Q_3 - Q_1$, өөрөөр хэлбэл КХД байна.", "The median cannot be greater than $Q_3$. So the median minus $Q_1$ is at most $Q_3 - Q_1$, which is the IQR."),
                 ("Хайрцган диаграмм зураад медианы зураас хаана байж болохыг хараарай.", "Sketch a box plot and see where the median line can be."))


@H.kind("reverse", 3, [((30, 10, 6), (10, 8, 2)), ((40, 10, 4), (30, 9, 3)), ((40, 8, 5), (10, 14, 2))])
def _(al, gi):
    (N, m, s), (k, p, r) = al, gi
    j = N - k
    q = Q(N * m - k * p, j)
    x, y = N * (s * s + m * m), k * (r * r + p * p)
    v = Q(x - y, j) - q * q
    a = root(v)
    assert q.q == 1 and k % 2 == j % 2 == 0
    d = [p - r, p + r] * (k // 2) + [q - a, q + a] * (j // 2)
    assert mean(d) == m and var(d) == s * s
    tb = lambda w: table(["", *w[:3]], [[w[3], *map(n, al)], [w[4], *map(n, gi)], [w[5], "", "", "?"]])
    return P(f"Хүснэгтэд нэг дугуйлангийн бүх сурагчийн ба охидын онооны хураангуйг өгчээ. Хөвгүүдийн онооны стандарт хазайлтыг олоорой. {DIV[0]}{tb(['Тоо', 'Дундаж', 'Стандарт хазайлт', 'Бүгд', 'Охид', 'Хөвгүүд'])}",
             f"The table gives summaries of the scores of all the pupils of a club and of the girls. Find the standard deviation of the boys’ scores. {DIV[1]}{tb(['Number', 'Mean', 'Standard deviation', 'All', 'Girls', 'Boys'])}",
             n(a), [(n(v), "variance"), (n(q), "mean-not-sd", ("Энэ нь хөвгүүдийн дундаж оноо.", "That is the boys’ mean score.")), (n(abs(s - r)), "subtracted", ("Стандарт хазайлтуудыг шууд хасаж болохгүй. Квадратуудын нийлбэрээр бодно.", "Standard deviations cannot be subtracted. Work with the sums of squares.")), (n(a + 1), "sd-again")],
             (f"Хөвгүүд ${j}$, онооны нийлбэр ${N} \\cdot {m} - {k} \\cdot {p} = {t(j * q)}$, дундаж ${t(q)}$. Квадратуудын нийлбэр ${N} \\cdot ({s}^2 + {m}^2) - {k} \\cdot ({r}^2 + {p}^2) = {x} - {y} = {x - y}$. Дисперс ${x - y} \\div {j} - {t(q)}^2 = {t(v)}$, стандарт хазайлт ${t(a)}$.", f"There are ${j}$ boys. Their scores add up to ${N} \\cdot {m} - {k} \\cdot {p} = {t(j * q)}$, so the mean is ${t(q)}$. The squares add up to ${N} \\cdot ({s}^2 + {m}^2) - {k} \\cdot ({r}^2 + {p}^2) = {x} - {y} = {x - y}$. The variance is ${x - y} \\div {j} - {t(q)}^2 = {t(v)}$ and the standard deviation is ${t(a)}$."),
             ("Бүх сурагчийн ба охидын онооны нийлбэр, квадратуудын нийлбэрийг олоод хасаарай.", "Find the sum and the sum of squares for all the pupils and for the girls, then subtract."), [eq(f"sqrt(({N}*({s}**2+{m}**2)-{k}*({r}**2+{p}**2))/{j}-({S(q)})**2)", a), eq(f"({k}*{p}+{j}*{S(q)})/{N}", m)])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Эхлээд жишээ зохиож, дараа нь яагаад түүнээс их, бага байж чадахгүйг шалгаарай.", "Start with an example, then check why nothing smaller or larger is possible."),
         ("Хэмжүүрүүдийн авч болох хамгийн их, хамгийн бага утгыг олох.", "Find the greatest and least values that a summary can take."),
         ("Нийлбэр, байрлал, хазайлтын квадратуудын нийлбэр гурвын аль нь хэрэгтэйг эхлээд шийднэ.", "Decide first whether you need the total, the places, or the sum of the squared deviations."))


@X.kind("reverse", 4, [5, 7, 11])
def _(k):
    a = min(var(c) for c in combinations(range(k + 3), k))
    h = k // 2
    dv = list(range(-h, h + 1))
    tot = sum(e * e for e in dv)
    assert a == Q(tot, k) and a.q == 1
    sqs = " + ".join(f"{i}^2" for i in range(1, h + 1))
    return P(f"${k}$ өөр бүхэл тооны дисперс хамгийн багадаа хэд байж болох вэ? Дисперсийг олохдоо $n$-д хуваана.", f"What is the least variance that ${k}$ different integers can have? For the variance divide by $n$.",
             n(a), [(n(0), "all-equal", ("Дисперс $0$ бол бүх тоо ижил байна. Энд тоонууд өөр өөр.", "Variance $0$ means that all the numbers are the same. Here they are different.")), (n(tot), "not-divided", (f"Энэ нь хазайлтын квадратуудын нийлбэр. {W(k, 'dat')} хуваана.", f"That is the sum of the squared deviations. Divide by ${k}$.")), (n(1), "step", ("$1$ нь дараалсан хоёр бүхэл тооны ялгавар. Дисперсийг бодоорой.", "$1$ is the difference between consecutive integers. Work out the variance."))],
             (f"Тоонууд хоорондоо хамгийн ойр байхын тулд дараалсан байна. Тэгвэл хазайлтууд {cell(dv)}, квадратуудын нийлбэр $2 \\cdot ({sqs}) = {tot}$. Дисперс ${tot} \\div {k} = {t(a)}$.", f"The numbers are closest together when they are consecutive. Then the deviations are {cell(dv)} and their squares add up to $2 \\cdot ({sqs}) = {tot}$. The variance is ${tot} \\div {k} = {t(a)}$."),
             ("Тоонууд хоорондоо хамгийн ойр байхын тулд ямар байх ёстой вэ?", "What must the numbers be like to be as close together as possible?"), [eq(f"({'+'.join(f'({e})**2' for e in dv)})/{k}", a)])


@X.kind("reverse", 4, [(20, 3, 5), (14, 5, 13), (12, 8, 10)])
def _(k, s, T):
    g = root(T * T - s * s)
    a = 2 * g
    assert k % 2 == 0 and var([-s, s] * (k // 2) + [a - s, a + s] * (k // 2)) == T * T
    return P(f"Хоёр бүлэг тус бүр ${k}$ утгатай, стандарт хазайлт нь хоёуланд ${s}$. Нэгтгэсэн бүлгийн стандарт хазайлт ${T}$ болов. Хоёр бүлгийн дунджийн зөрүүг олоорой. {DIV[0]}", f"Two groups have ${k}$ values each, and both have standard deviation ${s}$. Put together, they have standard deviation ${T}$. Find the difference between the means of the two groups. {DIV[1]}",
             n(a), [(n(g), "half", ("Энэ нь нэг бүлгийн дунджаас нийт дундаж хүртэлх зай. Хоёр бүлгийн дундаж түүний хоёр талд байна.", "That is the distance from the mean of one group to the overall mean. The two means lie on both sides of it.")), (n(T - s), "subtracted", ("Стандарт хазайлтуудыг шууд хасжээ. Дисперсээр бодно.", "The standard deviations were subtracted. Work with variances.")), (n(g * g), "variance", ("Квадрат язгуур гаргаагүй байна.", "The square root was not taken.")), (n(2 * (T - s)), "subtracted", ("Стандарт хазайлтуудыг шууд хасаж, хоёр дахин авчээ. Дисперсээр бодно.", "The standard deviations were subtracted and the result doubled. Work with variances."))],
             (f"Нийт дундаж хоёр дунджийн яг голд байна. Дундаж бүр түүнээс $d$ зайд байвал нэгтгэсэн дисперс ${s}^2 + d^2 = {T}^2$. Эндээс $d^2 = {T * T} - {s * s} = {t(g * g)}$, $d = {t(g)}$. Дунджийн зөрүү $2 \\cdot {t(g)} = {t(a)}$.", f"The overall mean is exactly halfway between the two means. If each mean is $d$ away from it, the variance of all the values is ${s}^2 + d^2 = {T}^2$. So $d^2 = {T * T} - {s * s} = {t(g * g)}$ and $d = {t(g)}$. The means differ by $2 \\cdot {t(g)} = {t(a)}$."),
             (f"Нийт дундаж ба нэг бүлгийн дунджийн зайг $d$ гэвэл тэр бүлгийн утгуудаас нийт дундаж хүртэлх зайн квадратуудын дундаж ${s}^2 + d^2$ байна.", f"Let $d$ be the distance between the overall mean and the mean of one group. Then the squared distances from the values of that group to the overall mean average ${s}^2 + d^2$."), [eq(f"{s}**2+({S(a)}/2)**2", T * T)])


@X.kind("figure", 4, [((2, 4, 8, 12, 24), 1, (0, 26), 2), ((10, 15, 30, 35, 40), 0, (0, 45), 5), ((5, 15, 25, 40, 60), 1, (0, 65), 5)])
def _(f, up, x, st):
    lo, q1, m, q3, hi = f
    al = {Q(sum(f) + u + v, 7) for u in range(q1, m + 1) for v in range(m, q3 + 1)}
    a, b = (max(al), min(al)) if up else (min(al), max(al))
    assert a.q == 1 and all(five([lo, q1, u, m, v, q3, hi]) == tuple(map(Q, f)) for u in (q1, m) for v in (m, q3)) and lo >= q1 - 1.5 * (q3 - q1) and hi <= q3 + 1.5 * (q3 - q1)
    x3, x5 = (m, q3) if up else (q1, m)
    nm = ("хамгийн ихдээ", "greatest") if up else ("хамгийн багадаа", "least")
    return P(f"Хайрцган диаграмм $7$ утгыг харуулна. Онцгой утга байхгүй. Квартил олохдоо медианыг аль ч хагаст оруулаагүй. Эдгээр $7$ утгын дундаж {nm[0]} хэд байж болох вэ?", f"The box plot shows $7$ values. There are no outliers. The median was left out of both halves when the quartiles were found. What is the {nm[1]} possible mean of these $7$ values?",
             n(a), [(n(m), "median-for-mean"), (n(Q(sum(f), 5)), "simple-average", ("Таван тоог дундажлажээ. Нуугдсан хоёр утгыг бас тооцно.", "That averages the five numbers. Two hidden values must be counted too.")), (n(Q(lo + hi, 2)), "midrange", ("Энэ нь захын хоёр утгын дундаж.", "That is the mean of the two end values.")), (n(b), "other-end", ("Нуугдсан хоёр утгыг эсрэг захад нь авчээ.", "The two hidden values were taken at the wrong ends."))],
             (f"$Q_1$ нь {th(2)}, медиан нь {th(4)}, $Q_3$ нь {th(6)} утга. {th(3)} утга ${q1}$ ба ${m}$ хоёрын, {th(5)} утга ${m}$ ба ${q3}$ хоёрын хооронд байна. Дундаж {nm[0]} байхад эдгээр нь ${x3}$ ба ${x5}$. Нийлбэр ${7 * a}$, дундаж ${7 * a} \\div 7 = {t(a)}$.", f"$Q_1$ is value number $2$, the median number $4$ and $Q_3$ number $6$. Value $3$ is between ${q1}$ and ${m}$, and value $5$ between ${m}$ and ${q3}$. For the {nm[1]} mean they are ${x3}$ and ${x5}$. The total is ${7 * a}$ and the mean is ${7 * a} \\div 7 = {t(a)}$."),
             ("$7$ утгаас тавыг нь диаграммаас шууд уншина. Үлдсэн хоёр нь хаана байж болох вэ?", "Five of the $7$ values can be read from the box plot. Where can the other two be?"), [eq(f"({'+'.join(map(str, f))}+{x3}+{x5})/7", a)], fig=boxplots([(None, *f)], x, st, ("Утга", "Value")))


@X.kind("explain", 5, [11, 15, 20])
def _(N):
    h = N // 2

    def outs(d):  # four times every number, so that halves stay whole
        mid = lambda z: 2 * (z[len(z) // 2] + z[(len(z) - 1) // 2])
        a, b = mid(d[:h]), mid(d[-h:])
        return sum(1 for x in d if 2 * (4 * x - a) < -3 * (b - a) or 2 * (4 * x - b) > 3 * (b - a))
    a = max(map(outs, cwr((-100, -1, 0, 1, 100), N)))
    e = a // 2
    assert a == 2 * ((h - 1) // 2)
    where = (f"$Q_1$ нь {th(e + 1)} утга", f"$Q_1$ is value number ${e + 1}$") if h % 2 else (f"$Q_1$ нь {th(e + 1)} ба {th(e + 2)} утгын дундаж", f"$Q_1$ is the mean of values number ${e + 1}$ and ${e + 2}$")
    o = odd(N, True)
    return P(f"${N}$ утгатай өгөгдөлд $1.5 \\cdot (Q_3 - Q_1)$ дүрмээр онцгой утга хамгийн олондоо хэд байж болох вэ?{o[0]}", f"What is the greatest number of outliers that ${N}$ values can have by the $1.5 \\cdot (Q_3 - Q_1)$ rule?{o[1]}",
             n(a), [(n(e), "one-side", ("Зөвхөн нэг талыг тоолжээ. Онцгой утга хоёр талд байж болно.", "That counts one side only. There can be outliers on both sides.")), (n(a + 2), "quartile-counted", ("Квартилыг бүрдүүлж байгаа утга өөрөө хилээс цааш байж чадахгүй.", "A value that makes up a quartile cannot itself be beyond the fence.")), (n(1), "only-one", ("Онцгой утга нэгээс олон байж болно.", "There can be more than one outlier."))],
             (f"{where[0]}. Үүнээс өмнө ${e}$ утга байна, зөвхөн тэд доод хилээс доош байж чадна. Дээд талд ч мөн ${e}$. Дундах бүх утга тэнцүү байвал КХД $0$ болж, түүнээс өөр захын ${e} + {e} = {a}$ утга бүгд онцгой болно.", f"{where[1]}. There are ${e}$ values before it, and only these can be below the lower fence. The same holds at the top. If all the values in between are equal, the IQR is $0$ and all ${e} + {e} = {a}$ outer values that differ from them are outliers."),
             ("$Q_1$-ийг бүрдүүлж байгаа утга доод хилээс доош байж чадах уу? Түүнээс өмнө хэдэн утга байна вэ?", "Can a value that makes up $Q_1$ be below the lower fence? How many values come before it?"), [eq(f"2*{e}", a), f"{e} < Rational({N},4)"])


PARTS = [A, B, C, D, E, F_, G, H, X]
