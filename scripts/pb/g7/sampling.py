# -*- coding: utf-8 -*-
"""Grade 7 · Sampling & Statistics.

Skill: judge whether a sample can speak for a population, scale it up, and
compare two sets of data by centre and spread.
What goes wrong: a big biased sample trusted, part over the other part, the
median taken from an unsorted list, a frequency table averaged without its
counts, signed distances added up in the mean absolute deviation.
Can do it: picks a fair sample, estimates a population from it, finds mean,
median, range and MAD, and says how clearly two groups differ.
"""
from bank_kit import WHY, P, Part, W, big, plane, rat, table
from sympy import Rational as Q

UNIT, PREFIX = "sampling-and-statistics", "g7-sa"
TITLE = ("Түүвэрлэлт ба статистик", "Sampling & Statistics")
BLURB = ("Популяци ба түүвэр, санамсаргүй сонголт, хазайлт, түүврээр үнэлэх, дундаж, медиан, далайц, дундаж абсолют хазайлт, хоёр бүлгийг харьцуулах.",
         "Populations and samples, random choice, bias, estimating from a sample, mean, median, range, mean absolute deviation and comparing two groups.")
MASTERY = {
    "skill": ("Түүвэр популяцийг төлөөлж чадах эсэхийг шалгаж, түүврээр популяцийг үнэлж, хоёр өгөгдлийг төв ба тархалтаар нь харьцуулна.",
              "Check whether a sample represents its population, estimate the population from it, and compare two sets of data by centre and spread."),
    "mistakes": [
        ("Хазайлттай түүврийг том учраас найдвартай гэж үзэх.", "Trusting a biased sample because it is big."),
        ("Түүврийн хэсгийг бүх түүвэрт биш, үлдсэн хэсэгт нь хуваах.", "Dividing a part of the sample by the other part instead of by the whole sample."),
        ("Өгөгдлийг эрэмбэлэлгүй голын тоог медиан гэж авах.", "Taking the middle number as the median without ordering the data."),
        ("Давтамжийн хүснэгтээс дундаж олохдоо давтамжийг тооцохгүй орхих.", "Leaving out the frequencies when finding a mean from a table."),
        ("Дундаж абсолют хазайлтыг олохдоо зайг сөрөг тоогоор авах.", "Using negative distances in the mean absolute deviation."),
    ],
    "canDo": ("Санамсаргүй түүврээр популяцийг үнэлж, дундаж, медиан, далайц, дундаж абсолют хазайлтыг олж, хоёр бүлгийн ялгаа хэр тод болохыг тайлбарлана.",
              "Estimate a population from a random sample, find the mean, median, range and mean absolute deviation, and explain how clearly two groups differ."),
}
WHY.update({
    "swapped": ("Хоёр хэмжигдэхүүний байрыг сольжээ.", "The two quantities have changed places."),
    "part-to-part": ("Нийт тоонд биш, үлдсэн хэсэгт нь хуваажээ.", "Divided by the other part instead of by the total."),
    "the-rest": ("Энэ нь үлдсэн хэсгийн тоо.", "That is the number in the remaining part."),
    "not-scaled": ("Энэ нь зөвхөн түүврийн тоо. Популяци руу шилжүүлээрэй.", "That is the number in the sample only. Scale it up to the population."),
    "wrong-base": ("Өөр тоонд хуваажээ. Юуны хэсгийг асууж байгааг хараарай.", "Divided by the wrong number. See what it should be a part of."),
    "biased": ("Энэ түүвэр хазайлттай. Том байх нь хазайлтыг засахгүй.", "This sample is biased. Being big does not repair bias."),
    "unsorted": ("Эхлээд тоонуудыг өсөх дарааллаар бичих хэрэгтэй.", "The numbers have to be put in order first."),
    "one-middle": ("Утгын тоо тэгш тул голын хоёр утгыг хоёуланг нь авна.", "There is an even number of values, so both middle ones are needed."),
    "mean-for-median": ("Энэ нь дундаж. Медианыг асуусан.", "That is the mean. The question asks for the median."),
    "median-for-mean": ("Энэ нь медиан. Дунджийг асуусан.", "That is the median. The question asks for the mean."),
    "no-counts": ("Утга бүр хэдэн удаа гарсныг тооцоогүй байна.", "How many times each value occurs was left out."),
    "not-divided": ("Нийлбэрийг утгын тоонд хуваагаагүй байна.", "The sum was not divided by the number of values."),
    "divided-wrong": ("Нийлбэрийг буруу тоонд хуваажээ. Утгуудыг дахин тоолоорой.", "The sum was divided by the wrong number. Count the values again."),
    "signed": ("Зай сөрөг байдаггүй. Дундаж хүртэлх зай бүрийг эерэг тоогоор авна.", "A distance is never negative. Take each distance from the mean as a positive number."),
    "range-for-mad": ("Энэ нь далайц.", "That is the range."),
    "biggest": ("Энэ нь хамгийн их утга.", "That is the greatest value."),
    "sign-slip": ("Сөрөг тоог хасахад нэмэх үйлдэл болно.", "Subtracting a negative number becomes addition."),
    "other-group": ("Энэ утга нөгөө бүлгийнх.", "This value belongs to the other group."),
    "half": ("Зөвхөн нэг боломжийг олжээ. Нөгөөг нь ч бичээрэй.", "Only one possibility was found. Write the other one too."),
    "one-step-short": ("Бодолт дуусаагүй байна. Асуултыг дахин уншаарай.", "The solution stops too early. Read the question again."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-reason": ("Энэ шалтгаан буруу.", "This reason is not right."),
    "wrong-choice": ("Энэ сонголт буруу.", "This choice is not right."),
})


# --- helpers ---------------------------------------------------------------
def n_(v):
    """12000 -> 12\\,000, 12/5 -> 2.4 (use inside $…$)."""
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


def plus(xs):
    return " + ".join(n_(x) if x >= 0 else f"({n_(x)})" for x in xs)


def add(xs):
    return "(" + "+".join(f"({Q(x)})" for x in xs) + ")"


def mean(xs):
    return Q(sum(xs), len(xs))


def med(xs):
    s, k = sorted(xs), len(xs)
    return Q(s[k // 2]) if k % 2 else Q(s[k // 2 - 1] + s[k // 2], 2)


def mad(xs):
    a = mean(xs)
    return sum(abs(x - a) for x in xs) / len(xs)


def madx(xs):
    return "(" + "+".join(f"Abs({x}-({mean(xs)}))" for x in xs) + f")/{len(xs)}"


def dots(count, x, xl, yl=("Сурагчийн тоо", "Pupils")):
    """A dot plot: count = {value: how many}."""
    pts = [(v, i) for v, c in count.items() for i in range(1, c + 1)]
    return tuple(plane(x=x, y=(0, max(count.values()) + 1), points=pts, data=True, xStep=1, yStep=1, xLabel=xl[k], yLabel=yl[k]) for k in (0, 1))


def spread(count):
    return [v for v, c in sorted(count.items()) for _ in range(c)]


# --- A ---------------------------------------------------------------------
A = Part("A", 1, ("Популяци ба түүвэр", "Population and sample"),
         ("Эх олонлог буюу популяци нь судлах бүх бүлэг. Түүвэр нь түүний судалгаанд хамрагдсан хэсэг.", "The population is the whole group being studied. The sample is the part of it that is studied."),
         ("Популяци, түүврийг ялгах, түүврийн хэмжээг тооцох.", "Tell a population from a sample and work out sample sizes."),
         ("Юуны тухай мэдэх гэж байгааг эхлээд тодруулна. Тэр нь популяци.", "First decide what you want to know about. That is the population."))


@A.kind("direct", 1, [(0, 1200, 80), (1, 5000, 150), (2, 640, 40)])
def _(i, N, n):
    st = [(f"Сургууль ${big(N)}$ сурагчтай. Өдрийн хоолны талаар мэдэхийн тулд санамсаргүй сонгосон ${n}$ сурагчаас асуув. Популяци ба түүвэр тус бүр хэдэн сурагчтай вэ?", f"A school has ${big(N)}$ pupils. To find out about school lunch, ${n}$ pupils chosen at random were asked. How many pupils are in the population and how many in the sample?"),
          (f"Үйлдвэр нэг өдөрт ${big(N)}$ гэрлийн чийдэн хийж, санамсаргүй ${n}$ чийдэнг шалгав. Популяци ба түүвэр тус бүр хэдэн чийдэнтэй вэ?", f"A factory makes ${big(N)}$ light bulbs in a day and tests ${n}$ of them at random. How many bulbs are in the population and how many in the sample?"),
          (f"Малчин ${big(N)}$ хониныхоо дундаж жинг мэдэхийн тулд санамсаргүй ${n}$ хонь жинлэв. Популяци ба түүвэр тус бүр хэдэн хоньтой вэ?", f"A herder has ${big(N)}$ sheep. To learn their mean weight he weighs ${n}$ of them at random. How many sheep are in the population and how many in the sample?")][i]
    o = lambda a, b: (f"популяци ${big(a)}$, түүвэр ${big(b)}$", f"population ${big(a)}$, sample ${big(b)}$")
    return P(*st, o(N, n), [(o(n, N), "swapped"), (o(N - n, n), "wrong-base", ("Шалгасан хэсэг нь ч популяцид багтана.", "The part that was checked belongs to the population too.")), (o(N, N - n), "the-rest", ("Түүвэр нь шалгасан хэсэг, үлдсэн хэсэг биш.", "The sample is the part that was checked, not the rest."))],
             (f"Бүх бүлэг буюу популяци ${big(N)}$. Шалгасан хэсэг буюу түүвэр ${n}$.", f"The whole group, the population, is ${big(N)}$. The part that was checked, the sample, is ${n}$."),
             ("Бүгдийг нь шалгасан уу, хэсгийг нь үү?", "Was everything checked, or only a part?"), [f"{n} < {N}"])


@A.kind("explain", 1, [(0,), (1,), (2,)])
def _(i):
    st = [("Үйлдвэр батарейг дуустал нь ажиллуулж, хэдэн цаг ажилладгийг шалгадаг. Бүх батарейг шалгах уу, түүвэр авах уу? Шалтгааныг бичээрэй.", "A factory finds out how long its batteries last by running them until they are empty. Should it test every battery or take a sample? Give the reason."),
          ("Багш ангийнхаа $28$ сурагчийн дундаж өндрийг мэдэх хэрэгтэй. Бүх сурагчийг хэмжих үү, түүвэр авах уу? Шалтгааныг бичээрэй.", "A teacher needs the mean height of the $28$ pupils in her class. Should she measure every pupil or take a sample? Give the reason."),
          ("Судлаач Хөвсгөл нуурын загасны дундаж уртыг мэдэх хэрэгтэй. Бүх загасыг хэмжих үү, түүвэр авах уу? Шалтгааныг бичээрэй.", "A scientist needs the mean length of the fish in Lake Khuvsgul. Should she measure every fish or take a sample? Give the reason.")][i]
    s = ("түүвэр, ", "a sample, ")
    c = ("бүгдийг, ", "all of them, ")
    j = lambda a, mn, en: (a[0] + mn, a[1] + en)
    ans = [j(s, "шалгасан батарей дуусдаг", "a tested battery is used up"), j(c, "цөөн тул амархан", "there are few, so it is easy"), j(s, "бүх загасыг барих боломжгүй", "nobody can catch every fish")][i]
    wr = [[(j(c, "ингэвэл хамгийн үнэн зөв", "that is the most exact"), "wrong-reason", ("Бүгдийг шалгавал зарах батарей үлдэхгүй.", "If all are tested, none are left to sell.")), (j(s, "батарей бүр адилхан ажилладаг", "every battery lasts the same time"), "wrong-reason"), (j(c, "батарей хямд", "batteries are cheap"), "wrong-reason")],
          [(j(s, "түүвэр үргэлж илүү зөв", "a sample is always more exact"), "wrong-reason"), (j(s, "популяци хэт том", "the population is too big"), "wrong-reason", ("Нэг анги бол жижиг популяци.", "One class is a small population.")), (j(c, "түүврээр дундаж олж болдоггүй", "a sample has no mean"), "wrong-reason")],
          [(j(c, "түүвэр үргэлж буруу байдаг", "a sample is always wrong"), "wrong-reason"), (j(s, "загас бүр ижил урттай", "all fish have the same length"), "wrong-reason"), (j(c, "загас цөөн", "there are few fish"), "wrong-reason")]][i]
    why = [("Шалгалт батарейг хэрэглэж дуусгадаг тул зөвхөн хэсгийг нь шалгана.", "The test uses the battery up, so only a part can be tested."),
           ("$28$ сурагчийг бүгдийг нь хэмжиж амжина. Тэгвэл үнэлэх шаардлагагүй, яг дундаж гарна.", "All $28$ pupils can be measured. Then nothing is estimated and the mean is exact."),
           ("Нуурын бүх загасыг барьж хэмжих боломжгүй тул санамсаргүй барьсан хэсгээр үнэлнэ.", "Not every fish in the lake can be caught and measured, so the mean is estimated from fish caught at random.")][i]
    return P(*st, ans, wr, why, ("Бүгдийг нь шалгах боломжтой юу? Шалгасны дараа юу болох вэ?", "Is it possible to check them all? What happens to them afterwards?"), None)


@A.kind("direct", 1, [(800, 40, 0), (1500, 60, 1), (2500, 50, 2)])
def _(N, n, i):
    v = Q(100 * n, N)
    st = [(f"${big(N)}$ сурагчтай сургуулийн ${n}$ сурагчаас санал асуув. Түүвэр популяцийн хэдэн хувь вэ?", f"In a school of ${big(N)}$ pupils, ${n}$ were asked for their opinion. What percent of the population is the sample?"),
          (f"Сумын ${big(N)}$ өрхийн ${n}$ нь судалгаанд оролцов. Түүвэр популяцийн хэдэн хувь вэ?", f"${n}$ of the ${big(N)}$ households of a soum took part in a study. What percent of the population is the sample?"),
          (f"Агуулахад байгаа ${big(N)}$ шил жимсний шүүсний ${n}$-ийг шалгав. Түүвэр популяцийн хэдэн хувь вэ?", f"Out of ${big(N)}$ bottles of juice in a store, ${n}$ were checked. What percent of the population is the sample?")][i]
    return P(*st, pc(v), ws((Q(N, n), "swapped", ("Популяцийг түүвэрт хуваажээ.", "The population was divided by the sample.")), (v / 10, "arith"), (v * 10, "arith"), (100 - v, "the-rest", ("Энэ нь шалгаагүй хэсгийн хувь.", "That is the percent that was not checked.")), f=pc),
             (f"${n} \\div {big(N)} = {n_(v / 100)} = {n_(v)}\\%$.",) * 2, ("Аль тоо нь бүхэл вэ?", "Which number is the whole?"), [eq(f"100*{n}/{N}", v)])


@A.kind("figure", 2, [((120, 90, 60, 30), 50, 1), ((100, 140, 80, 80), 40, 1), ((75, 150, 125, 100), 90, 2)])
def _(c, n, k):
    N, g = sum(c), 6 + k
    v = Q(c[k] * n, N)
    t = lambda h: table(h, [[f"${6 + i}$", f"${x}$"] for i, x in enumerate(c)])
    return P(f"Сургуулийн ангиудаас нийт ${n}$ сурагч сонгоно. Анги бүрээс сонгох тоо тухайн ангийн сурагчийн тоотой пропорционал байна. ${g}$ дугаар ангиас хэдэн сурагч сонгох вэ?" + t(["Анги", "Сурагчийн тоо"]), f"A sample of ${n}$ pupils is taken from the grades of a school. The number from each grade is proportional to the size of the grade. How many pupils are taken from grade ${g}$?" + t(["Grade", "Pupils"]),
             m(v), ws((Q(n, 4), "wrong-base", ("Ангиуд ижил тооны сурагчтай биш тул тэнцүү хувааж болохгүй.", "The grades are not the same size, so equal shares do not fit.")), (n - v, "the-rest"), (c[k], "wrong-base", ("Энэ нь тухайн ангийн бүх сурагчийн тоо.", "That is the number of all pupils in the grade.")), (v + 1, "arith")),
             (f"Нийт ${' + '.join(map(str, c))} = {N}$ сурагч. ${c[k]} \\cdot \\frac{{{n}}}{{{N}}} = {n_(v)}$.", f"There are ${' + '.join(map(str, c))} = {N}$ pupils. ${c[k]} \\cdot \\frac{{{n}}}{{{N}}} = {n_(v)}$."),
             ("Түүвэр нийт сурагчийн ямар хэсэг вэ?", "What fraction of the school is the sample?"), [eq(f"{c[k]}*{n}/{add(c)}", v)])


@A.kind("multi-step", 2, [(7, 15, 6), (4, 12, 9), (11, 20, 8)])
def _(a, d, k):
    v = a + (k - 1) * d
    return P(f"Дугаарласан жагсаалтаас түүвэр авна. Эхлээд ${a}$ дугаартай сурагчийг, дараа нь дугаарыг {W(d, 'ins')} нэмэгдүүлсээр сонгоно." + f" Нийт ${k}$ сурагч сонгосон бол хамгийн сүүлийнх нь хэдэн дугаартай вэ?",
             f"A sample is taken from a numbered list. The first pupil chosen has number ${a}$, and then the number goes up by ${d}$ each time. If ${k}$ pupils are chosen, what number does the last one have?",
             m(v), ws((a + k * d, "arith", ("Эхний сурагчийн дараа нэгээр цөөн алхам хийнэ.", "After the first pupil there is one step fewer.")), (k * d, "one-step-short", ("Эхний дугаарыг тооцоогүй байна.", "The first number was left out.")), ((k - 1) * d, "one-step-short", ("Эхний дугаарыг нэмээгүй байна.", "The first number was not added.")), (a * k + d, "arith")),
             (f"Эхнийхийн дараа ${k - 1}$ алхам хийнэ: ${a} + {k - 1} \\cdot {d} = {v}$.", f"After the first one there are ${k - 1}$ steps: ${a} + {k - 1} \\cdot {d} = {v}$."),
             ("Хоёр дахь, гурав дахь дугаарыг бичиж үзээрэй.", "Write down the second and the third number."), [eq(f"{a}+({k}-1)*{d}", v)])


@A.kind("compare", 2, [((200, 100, 100), (10, 10, 10), (20, 10, 10)), ((60, 180, 60), (6, 18, 6), (10, 10, 10)), ((150, 150, 300), (12, 12, 12), (9, 9, 18))])
def _(c, a, b):
    good, bad, G0 = ("K", "L", a) if Q(a[0], sum(a)) == Q(c[0], sum(c)) else ("L", "K", b)
    t = lambda h: table(h, [[f"${7 + i}$", f"${c[i]}$", f"${a[i]}$", f"${b[i]}$"] for i in range(3)])
    i = max(range(3), key=lambda j: c[j])
    p = Q(100 * c[i], sum(c))
    same = ("анги бүрийн эзлэх хувь сургуулийнхтай ижил", "each grade has the same share as in the school")
    o = lambda s, r: (f"${s}$, {r[0]}", f"${s}$, {r[1]}")
    return P("Сургуулиас $K$ ба $L$ гэсэн хоёр түүвэр авчээ. Хүснэгтэд ангийн сурагчийн тоог харуулав. Аль түүвэр сургуулийг илүү сайн төлөөлөх вэ? Шалтгааныг бичээрэй." + t(["Анги", "Сургууль", "$K$ түүвэр", "$L$ түүвэр"]),
             "Two samples, $K$ and $L$, were taken from a school. The table shows the number of pupils from each grade. Which sample represents the school better? Give the reason." + t(["Grade", "School", "Sample $K$", "Sample $L$"]),
             o(good, same), [(o(bad, ("анги бүрээс ижил тооны сурагч орсон", "it has the same number of pupils from each grade")), "wrong-choice", ("Ангиуд ижил тооны сурагчтай биш.", "The grades are not the same size.")), (o(bad, same), "wrong-choice", ("Эзлэх хувийг шалгаарай.", "Check the shares.")), (o(good, ("анги бүрээс ижил тооны сурагч орсон", "it has the same number of pupils from each grade")), "wrong-reason")],
             (f"Сургуулийн ${n_(p)}\\%$ нь ${7 + i}$ {'дүгээр' if i == 2 else 'дугаар'} анги. ${good}$ түүвэрт энэ хувь мөн ${G0[i]} \\div {sum(G0)} = {n_(p)}\\%$.", f"Grade ${7 + i}$ is ${n_(p)}\\%$ of the school. In sample ${good}$ the share is the same, ${G0[i]} \\div {sum(G0)} = {n_(p)}\\%$."),
             ("Хамгийн том анги түүврийн хэдэн хувийг эзэлж байна вэ?", "What percent of each sample is the biggest grade?"), [eq(f"{G0[j]}/{sum(G0)}", f"{c[j]}/{sum(c)}") for j in range(3)])


# --- B ---------------------------------------------------------------------
B = Part("B", 2, ("Санамсаргүй сонголт ба хазайлт", "Random choice and bias"),
         ("Санамсаргүй түүвэрт популяцийн хүн бүр адил боломжоор орно.", "In a random sample everyone in the population has the same chance of being chosen."),
         ("Түүвэр шударга эсэхийг шалгах, хазайлтыг олж харах.", "Check whether a sample is fair and spot bias."),
         ("«Хэн энэ түүвэрт орох боломжгүй байсан бэ?» гэж асууна.", "Ask: who had no chance of being in this sample?"))


@B.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    st = [("Номын санд сууж байсан сурагчдаас «Сард хэдэн ном уншдаг вэ?» гэж асууж, дунджийг олов. Энэ нь бүх сургуулийн дунджаас их гарах уу, бага гарах уу? Шалтгааныг бичээрэй.", "Pupils sitting in the library were asked: “How many books do you read in a month?” The mean was found. Is it likely to be higher or lower than the mean of the whole school? Give the reason."),
          ("Явган хүний замаар алхаж яваа хүмүүсээс «Өдөрт хэдэн минут машин барьдаг вэ?» гэж асууж, дунджийг олов. Энэ нь хотын бүх оршин суугчийн дунджаас их гарах уу, бага гарах уу? Шалтгааныг бичээрэй.", "People walking along the pavement were asked: “How many minutes a day do you drive?” The mean was found. Is it likely to be higher or lower than the mean of everyone in the city? Give the reason."),
          ("Сагсан бөмбөгийн багийн сурагчдын өндрийг хэмжиж, дунджийг олов. Энэ нь тэр насны бүх сурагчийн дунджаас их гарах уу, бага гарах уу? Шалтгааныг бичээрэй.", "The heights of the pupils in the basketball team were measured and the mean was found. Is it likely to be higher or lower than the mean of all pupils of that age? Give the reason.")][i]
    H, L = ("их, ", "higher, "), ("бага, ", "lower, ")
    j = lambda a, t: (a[0] + t[0], a[1] + t[1])
    r = [(("ном их уншдаг сурагч олон орсон", "keen readers are over-represented"), ("номын санд цөөн хүн суудаг", "few people sit in the library"), ("сурагч бүр адил уншдаг", "all pupils read the same amount")),
         (("жолооч нар цөөн орсон", "drivers are under-represented"), ("явган хүн хурдан алхдаг", "walkers move fast"), ("хүн бүр адил удаан машин барьдаг", "everyone drives for the same time")),
         (("багт өндөр сурагчид олон байдаг", "a team has many tall pupils"), ("баг цөөн хүнтэй", "a team is small"), ("сурагчид бүгд ижил өндөр", "all pupils are the same height"))][i]
    up, dn = (L, H) if i == 1 else (H, L)
    why = [("Номын санд ном уншдаг сурагч илүү олон ирдэг. Ном бага уншдаг сурагчид түүвэрт бараг ороогүй.", "Pupils who read a lot come to the library more often. Pupils who read little are almost missing from the sample."),
           ("Тэр үед машин барьж явсан хүмүүс түүвэрт орох боломжгүй байв.", "People who were driving at that time had no chance of being in the sample."),
           ("Сагсан бөмбөгийн багт өндөр сурагчдыг илүү олон сонгодог.", "Tall pupils are chosen for a basketball team more often.")][i]
    return P(*st, j(up, r[0]), [(j(dn, r[0]), "wrong-choice", ("Шалтгаан нь зөв ч чиглэл нь эсрэг.", "The reason is right, but it points the other way.")), (j(up, r[1]), "wrong-reason"), (j(dn, r[2]), "wrong-reason")], why, ("Энэ багт ямар сурагчид илүү олон байдаг вэ?", "What kind of pupils are more common in this team?") if i == 2 else ("Энэ газарт ямар хүмүүс илүү олон байдаг вэ?", "What kind of people are found in this place more often?"), None)


@B.kind("open", 1, [(0,), (1,), (2,)])
def _(i):
    st = [("Сургуулийн $600$ сурагчаас $30$ сурагчийг санамсаргүй сонгох нэг арга бичээрэй.", "Describe one way to choose $30$ of the $600$ pupils of a school at random."),
          ("Агуулахын $2000$ хайрцаг $1$-ээс $2000$ хүртэл дугаартай. Шалгах $50$ хайрцгийг санамсаргүй сонгох нэг арга бичээрэй.", "The $2000$ boxes in a store are numbered from $1$ to $2000$. Describe one way to choose $50$ boxes to check at random."),
          ("Сумын $900$ өрхөөс судалгаанд оролцох $45$ өрхийг санамсаргүй сонгох нэг арга бичээрэй.", "Describe one way to choose $45$ of the $900$ households of a soum for a study at random.")][i]
    ans = [("бүх нэрийг хайрцагт хийж, харалгүй сугалах", "put all the names in a box and draw without looking"), ("компьютероор $1$-ээс $2000$ хүртэлх $50$ өөр санамсаргүй тоо гаргах", "let a computer give $50$ different random numbers from $1$ to $2000$"), ("бүх өрхийг дугаарлаад дугаарыг нь сугалах", "number all the households and draw the numbers from a box")][i]
    wr = [[(("үүдээр түрүүлж орсон $30$ сурагчийг авах", "take the first $30$ pupils through the door"), "biased", ("Оройтож ирдэг сурагч сонгогдох боломжгүй.", "Pupils who come late have no chance.")), (("өөрсдөө оролцох хүсэлтэй $30$ сурагчийг авах", "take $30$ volunteers"), "biased", ("Сайн дураараа оролцогчид бусдаас өөр байж болно.", "Volunteers may differ from the others.")), (("нэг ангийн $30$ сурагчийг авах", "take the $30$ pupils of one class"), "biased", ("Бусад ангийн сурагч сонгогдох боломжгүй.", "Pupils of other classes have no chance."))],
          [(("хаалганд ойр $50$ хайрцгийг авах", "take the $50$ boxes nearest the door"), "biased", ("Хол байгаа хайрцаг сонгогдох боломжгүй.", "Boxes far from the door have no chance.")), (("$1$-ээс $50$ хүртэл дугаартайг авах", "take numbers $1$ to $50$"), "biased", ("Бусад хайрцаг сонгогдох боломжгүй.", "The other boxes have no chance.")), (("гэмтэлтэй харагдсан $50$ хайрцгийг авах", "take $50$ boxes that look damaged"), "biased", ("Ингэвэл гэмтэлтэй хайрцаг хэт олон орно.", "Then there are too many damaged boxes in the sample."))],
          [(("төвд ойр $45$ өрхийг авах", "take the $45$ households nearest the centre"), "biased", ("Хөдөөгийн өрх сонгогдох боломжгүй.", "Households far away have no chance.")), (("утсаа авсан эхний $45$ өрхийг авах", "take the first $45$ households that answer the phone"), "biased", ("Утасгүй өрх сонгогдох боломжгүй.", "Households without a phone have no chance.")), (("даргын таньдаг $45$ өрхийг авах", "take $45$ households the governor knows"), "biased", ("Бусад өрх сонгогдох боломжгүй.", "The other households have no chance."))]][i]
    return P(*st, ans, wr, ("Энэ аргаар хүн бүр эсвэл зүйл бүр адил боломжтой сонгогдоно. Өөр зөв арга ч бий.", "This way each one has the same chance of being chosen. Other correct ways exist."), [("Сурагч бүр адил боломжтой байх ёстой.", "Each pupil must have the same chance."), ("Хайрцаг бүр адил боломжтой байх ёстой.", "Each box must have the same chance."), ("Өрх бүр адил боломжтой байх ёстой.", "Each household must have the same chance.")][i], None)


@B.kind("compare", 2, [(50, 40, 21, 0), (40, 34, 18, 1), (80, 60, 28, 2)])
def _(n, a, b, i):
    p, q = Q(100 * a, n), Q(100 * b, n)
    st = [(f"Спорт заалнаас асуусан ${n}$ сурагчийн ${a}$ нь, санамсаргүй сонгосон ${n}$ сурагчийн ${b}$ нь өдөр бүр дасгал хийдэг гэжээ. Ингэж хариулсан хувь хоёр түүвэрт хэдээр зөрж байна вэ?", f"${a}$ of ${n}$ pupils asked in the gym and ${b}$ of ${n}$ pupils chosen at random said that they exercise every day. What is the difference between the percents who said this in the two samples?"),
          (f"Кино театрын үүдэнд асуусан ${n}$ хүний ${a}$ нь, санамсаргүй сонгосон ${n}$ хүний ${b}$ нь сар бүр кино үздэг гэжээ. Ингэж хариулсан хувь хоёр түүвэрт хэдээр зөрж байна вэ?", f"${a}$ of ${n}$ people asked outside a cinema and ${b}$ of ${n}$ people chosen at random said that they see a film every month. What is the difference between the percents who said this in the two samples?"),
          (f"Шатрын дугуйлангаас асуусан ${n}$ сурагчийн ${a}$ нь, санамсаргүй сонгосон ${n}$ сурагчийн ${b}$ нь математикт дуртай гэжээ. Ингэж хариулсан хувь хоёр түүвэрт хэдээр зөрж байна вэ?", f"${a}$ of ${n}$ pupils asked in the chess club and ${b}$ of ${n}$ pupils chosen at random said that they like mathematics. What is the difference between the percents who said this in the two samples?")][i]
    return P(*st, pc(p - q), ws((a - b, "one-step-short", ("Энэ нь хүний тооны зөрүү, хувь биш.", "That is a difference in people, not in percents.")), (p, "one-step-short", ("Энэ нь зөвхөн эхний түүврийн хувь.", "That is the percent for the first sample only.")), (q, "one-step-short", ("Энэ нь зөвхөн санамсаргүй түүврийн хувь.", "That is the percent for the random sample only.")), (p + q, "arith"), f=pc),
             (f"${a} \\div {n} = {n_(p)}\\%$, ${b} \\div {n} = {n_(q)}\\%$. Зөрүү ${n_(p - q)}\\%$. Эхний түүвэр хазайлттай.", f"${a} \\div {n} = {n_(p)}\\%$, ${b} \\div {n} = {n_(q)}\\%$. The difference is ${n_(p - q)}\\%$. The first sample is biased."),
             ("Эхлээд хоёр хувийг тус тусад нь олоорой.", "Find the two percents separately first."), [eq(f"100*{a}/{n}-100*{b}/{n}", p - q)])


@B.kind("reverse", 2, [(80, 15), (60, 12), (45, 20)])
def _(n, k):
    return P(f"Сургуулиас ${n}$ сурагчийг санамсаргүй сонгоход сурагч бүр сонгогдох магадлал $\\frac{{1}}{{{k}}}$ байв. Сургууль хэдэн сурагчтай вэ?", f"When ${n}$ pupils of a school are chosen at random, each pupil has a probability of $\\frac{{1}}{{{k}}}$ of being chosen. How many pupils does the school have?",
             m(n * k), ws((Q(n, k), "wrong-base", ("Хуваах биш, үржүүлнэ. Сургууль түүврээс том.", "Multiply, do not divide. The school is bigger than the sample.")), (n + k, "arith", ("Нэмэх биш, үржүүлнэ.", "Multiply, do not add.")), (n * (k - 1), "the-rest", ("Энэ нь сонгогдоогүй сурагчдын тоо.", "That is the number of pupils who were not chosen.")), (n * (k + 1), "arith")),
             (f"$\\frac{{{n}}}{{N}} = \\frac{{1}}{{{k}}}$, $N = {n} \\cdot {k} = {n * k}$.",) * 2, ("Түүвэр популяцийн ямар хэсэг вэ?", "What fraction of the population is the sample?"), [eq(f"{n}/{n * k}", f"1/{k}")])


@B.kind("multi-step", 2, [(40, "57 12 08 63 12 35 91 40 22", 4), (30, "31 05 27 44 05 18 90 11 02", 4), (50, "72 49 03 51 49 16 88 03 24 50", 4)])
def _(N, row, k):
    xs, out, seen = row.split(), [], []
    for x in xs:
        if 1 <= int(x) <= N and x not in out:
            out.append(x)
    ans = out[:k]
    o = lambda r: "$" + ",\\ ".join(r) + "$"
    dup = [x for x in xs if 1 <= int(x) <= N][:k]
    return P(f"${N}$ сурагчийг $01$-ээс ${N}$ хүртэл дугаарлаад, санамсаргүй тоог зүүнээс эхлэн уншина: ${',\\ '.join(xs)}$. Жагсаалтад байхгүй дугаар ба давтагдсан дугаарыг алгасна. Эхний ${k}$ сурагчийн дугаарыг бичээрэй.",
             f"${N}$ pupils are numbered from $01$ to ${N}$ and random numbers are read from the left: ${',\\ '.join(xs)}$. Numbers that are not on the list and repeated numbers are skipped. Write the numbers of the first ${k}$ pupils chosen.",
             o(ans), [(o(xs[:k]), "wrong-choice", (f"Жагсаалтад зөвхөн ${N}$ хүртэлх дугаар бий.", f"The list only goes up to ${N}$.")), (o(dup), "wrong-choice", ("Нэг сурагчийг хоёр удаа сонгожээ.", "One pupil was chosen twice.")), (o(sorted(ans[:k - 1] + [out[k]])), "wrong-choice", ("Дарааллаар нь уншаарай, нэг дугаарыг алгасжээ.", "Read in order. One number was missed.")), (o(out[1:k + 1]), "wrong-choice", ("Эхний тохирох дугаарыг алгасжээ.", "The first suitable number was missed."))],
             (f"{W(N, 'abl')} их ба давтагдсан тоог хасвал эхний ${k}$ нь {o(ans)}.", f"Leave out the numbers above ${N}$ and the repeats. The first ${k}$ left are {o(ans)}."),
             ("Дугаар бүрийг жагсаалтад байгаа эсэхээр нь шалгаарай.", "Check for each number whether it is on the list."), [f"Max({', '.join(str(int(x)) for x in ans)}) <= {N}", eq(add([int(x) for x in ans]), sum(int(x) for x in out[:k]))])


@B.kind("multi-step", 2, [(500, 90, 72), (400, 50, 40), (250, 60, 45)])
def _(N, r, y):
    v = Q(100 * y, N)
    return P(f"Сэтгүүл ${N}$ уншигчид асуулга илгээхэд ${r}$ нь хариу ирүүлжээ. Хариулсан хүмүүсийн ${y}$ нь сэтгүүлд сэтгэл хангалуун гэв. Энэ нь асуулга авсан бүх хүний хэдэн хувь вэ?",
             f"A magazine sent a questionnaire to ${N}$ readers and ${r}$ replied. Of those who replied, ${y}$ said they were happy with the magazine. What percent is this of everyone who got the questionnaire?",
             pc(v), ws((Q(100 * y, r), "wrong-base", ("Энэ нь зөвхөн хариулсан хүмүүсийн хувь.", "That is the percent of those who replied only.")), (Q(100 * r, N), "one-step-short", ("Энэ нь хариулсан хүмүүсийн эзлэх хувь.", "That is the percent who replied.")), (100 - v, "the-rest", ("Үлдсэн хүмүүсийн хувийг олжээ.", "That is the percent of the others.")), (y, "one-step-short", ("Энэ нь хүний тоо, хувь биш.", "That is a number of people, not a percent.")), f=pc),
             (f"${y} \\div {N} = {n_(v / 100)} = {n_(v)}\\%$. Хариулаагүй хүмүүс юу бодож байгааг мэдэхгүй.", f"${y} \\div {N} = {n_(v / 100)} = {n_(v)}\\%$. Nothing is known about the people who did not reply."),
             ("Аль тоо нь бүхэл вэ?", "Which number is the whole?"), [eq(f"100*{y}/{N}", v)])


# --- C ---------------------------------------------------------------------
C = Part("C", 1, ("Дасгал: зөвхөн нэг алхам", "Drill: one step only"),
         ("Бодлогыг бүтнээр нь бодохгүй. Зөвхөн асуусан алхмыг хийнэ.", "Do not solve the whole problem. Do only the step that is asked for."),
         ("Дундаж, медиан, хазайлт, пропорцын нэг алхмыг зөв хийх.", "Do one step of a mean, a median, a deviation or a proportion correctly."),
         ("Юу асуусныг уншаад тэр алхмыг л бичнэ.", "Read what is asked and write only that step."))


@C.kind("stripped-drill", 1, [(23,), (35,), (51,)])
def _(n):
    v = (n + 1) // 2
    return P(f"${n}$ утгыг өсөх дарааллаар бичжээ. Медиан нь эхнээсээ хэддүгээрт байх вэ?", f"${n}$ values are written in increasing order. What is the position of the median, counting from the first?",
             m(v), ws((Q(n, 2), "arith", ("Байрны дугаар бүхэл тоо байна.", "A position is a whole number.")), (v - 1, "arith", ("Хоёр талд нь ижил тооны утга үлдэж байна уу?", "Are there equally many values on both sides?")), (v + 1, "arith", ("Хоёр талд нь ижил тооны утга үлдэж байна уу?", "Are there equally many values on both sides?"))),
             (f"$({n} + 1) \\div 2 = {v}$. Хоёр талд нь ${v - 1}$ утга үлдэнэ.", f"$({n} + 1) \\div 2 = {v}$. There are ${v - 1}$ values on each side."),
             ("Голын утгын хоёр талд ижил тооны утга байна.", "The middle value has equally many values on each side."), [eq(f"({n}+1)/2", v), eq(f"{n}-{v}", v - 1)])


@C.kind("stripped-drill", 1, [(60, 24, 900, 0), (50, 18, 2000, 1), (80, 28, 1200, 2)])
def _(n, k, N, i):
    st = [(f"Түүврийн ${n}$ хүний ${k}$ нь өглөө цай уудаг. Популяци ${N}$ хүнтэй.", f"In a sample of ${n}$ people, ${k}$ drink tea in the morning. The population has ${N}$ people."),
          (f"Түүврийн ${n}$ айлын ${k}$ нь нохойтой. Популяци ${N}$ айлтай.", f"In a sample of ${n}$ families, ${k}$ have a dog. The population has ${N}$ families."),
          (f"Түүврийн ${n}$ сурагчийн ${k}$ нь хөгжим тоглодог. Популяци ${N}$ сурагчтай.", f"In a sample of ${n}$ pupils, ${k}$ play an instrument. The population has ${N}$ pupils.")][i]
    what = [("цай уудаг хүний", "people who drink tea"), ("нохойтой айлын", "families with a dog"), ("хөгжим тоглодог сурагчийн", "pupils who play")][i]
    f = lambda a, b, c, d: f"$\\frac{{{a}}}{{{b}}} = \\frac{{{c}}}{{{d}}}$"
    return P(st[0] + f" Популяци дахь {what[0]} тоог $x$ гэвэл $x$-ийг олох пропорц бичээрэй. Хоёр талд нь хэсгийг бүхэлд харьцуулна. Бодох шаардлагагүй.", st[1] + f" Let $x$ be the number of {what[1]} in the population. Write a proportion for $x$ with part over whole on both sides. Do not solve it.",
             f(k, n, "x", N), [(f(k, n, N, "x"), "swapped", ("Хоёр талд хэсгийг бүхэлд нь харьцуулна.", "Compare part to whole on both sides.")), (f(k, n - k, "x", N), "part-to-part"), (f(k, N, "x", n), "swapped", ("Түүврийн хэсгийг популяцид харьцуулжээ.", "A part of the sample was compared with the population."))],
             (f"Хоёр талд хэсгийг бүхэлд нь харьцуулна: {f(k, n, 'x', N)}.", f"Compare part to whole on both sides: {f(k, n, 'x', N)}."),
             ("Аль хоёр тоо түүвэрт хамаарах вэ?", "Which two numbers belong to the sample?"), [eq(f"{k}/{n}", f"{Q(k * N, n)}/{N}")])


@C.kind("stripped-drill", 1, [((4, 7, 9, 12),), ((10, 13, 20, 21),), ((2, 3, 8, 11),)])
def _(xs):
    a = mean(xs)
    d = [abs(x - a) for x in xs]
    o = lambda r: "$" + ",\\ ".join(n_(x) for x in r) + "$"
    return P(f"{lst(xs)} тоонуудын дундаж {m(a)}. Тоо тус бүрийн дундаж хүртэлх зайг дарааллаар нь бичээрэй.", f"The mean of {lst(xs)} is {m(a)}. Write the distance of each number from the mean, in the same order.",
             o(d), [(o([x - a for x in xs]), "signed"), (o([d[0]] + [xs[i + 1] - xs[i] for i in range(3)]), "wrong-base", ("Хөрш тоонуудын хоорондох зай биш, дундаж хүртэлх зай хэрэгтэй.", "The distance to the mean is needed, not to the next number.")), (o([x + a for x in xs]), "arith", ("Зайг олохдоо хасна.", "Subtract to find a distance.")), (o([a] * 4), "wrong-base")],
             ("Их тооноос багыг нь хасна: " + ", ".join(f"${n_(max(x, a))} - {n_(min(x, a))} = {n_(abs(x - a))}$" for x in xs) + ".", "Take the smaller number from the bigger one: " + ", ".join(f"${n_(max(x, a))} - {n_(min(x, a))} = {n_(abs(x - a))}$" for x in xs) + "."),
             ("Зай сөрөг байж болох уу?", "Can a distance be negative?"), [eq(f"{add(xs)}/4", a)] + [eq(f"Abs({x}-{a})", y) for x, y in zip(xs, d)])


@C.kind("stripped-drill", 1, [((9, 4, 12, 7, 15, 6),), ((21, 30, 18, 25, 16, 28),), ((3, 11, 8, 2, 14, 5, 9, 6),)])
def _(xs):
    s, h = sorted(xs), len(xs) // 2
    o = lambda a, b: (f"${a}$ ба ${b}$", f"${a}$ and ${b}$")
    return P(f"Дараах тоонуудын медианыг олохын тулд аль хоёр тооны дунджийг авах вэ? {lst(xs)}", f"To find the median of these numbers, which two numbers do you take the mean of? {lst(xs)}",
             o(s[h - 1], s[h]), [(o(xs[h - 1], xs[h]), "unsorted"), (o(s[0], s[-1]), "wrong-choice", ("Эдгээр нь хамгийн бага ба хамгийн их тоо.", "These are the least and the greatest numbers.")), (o(s[h], s[h + 1]), "wrong-choice", ("Хоёр талд нь ижил тооны утга үлдэх ёстой.", "Equally many values must be left on both sides.")), (o(s[h - 2], s[h - 1]), "wrong-choice", ("Хоёр талд нь ижил тооны утга үлдэх ёстой.", "Equally many values must be left on both sides."))],
             (f"Өсөх дарааллаар: {lst(s)}. Голын хоёр нь ${s[h - 1]}$, ${s[h]}$.", f"In order: {lst(s)}. The two in the middle are ${s[h - 1]}$, ${s[h]}$."),
             ("Эхлээд өсөх дарааллаар бичээрэй.", "Write them in increasing order first."), [eq(" + ".join(f"Heaviside({s[h - 1]}-({x}), 1)" for x in xs), h)])


@C.kind("figure", 1, [({2: 2, 3: 4, 4: 3, 5: 1, 11: 1}, (0, 12), 0), ({1: 1, 8: 2, 9: 4, 10: 3, 11: 2}, (0, 12), 1), ({4: 3, 5: 5, 6: 2, 7: 1, 13: 1}, (0, 14), 2)])
def _(c, x, i):
    xl = [("Ном", "Books"), ("Оноо", "Score"), ("Дуудлагын тоо", "Calls")][i]
    st = [("Цэгэн диаграммд сурагчдын сард уншсан номын тоог үзүүлэв. Аль утга онцгой утга вэ?", "The dot plot shows how many books pupils read in a month. Which value is an outlier?"), ("Цэгэн диаграммд сурагчдын шалгалтын оноог үзүүлэв. Аль утга онцгой утга вэ?", "The dot plot shows the test scores of some pupils. Which value is an outlier?"), ("Цэгэн диаграммд сурагчдын нэг өдөр хийсэн утасны дуудлагын тоог үзүүлэв. Аль утга онцгой утга вэ?", "The dot plot shows how many phone calls pupils made in one day. Which value is an outlier?")][i]
    vs = sorted(c)
    v = max(vs, key=lambda t: min(abs(t - u) for u in vs if u != t))
    top = max(vs, key=lambda t: c[t])
    near = vs[-2] if v == vs[-1] else vs[-1]
    return P(*st, m(v), ws((top, "wrong-choice", ("Энэ нь хамгийн олон удаа гарсан утга.", "That is the most frequent value.")), (near, "wrong-choice", ("Энэ утга бусадтайгаа зэргэлдээ байна.", "This value lies next to the others.")), (c[v], "wrong-choice", ("Энэ нь цэгийн тоо, утга биш.", "That is the number of dots, not the value.")), (sorted(vs)[1], "wrong-choice", ("Энэ утга бусадтайгаа зэргэлдээ байна.", "This value lies next to the others."))),
             (f"Бусад цэг хоорондоо ойр, харин ${v}$ тусдаа хол байна.", f"The other dots are close together, but ${v}$ lies far away from them."), ("Бусдаасаа хамгийн хол цэгийг хайгаарай.", "Look for the dot that is farthest from the rest."),
             [f"{min(abs(v - u) for u in vs if u != v)} > {max(b - a for a, b in zip([t for t in vs if t != v], [t for t in vs if t != v][1:]))}"], fig=dots(c, x, xl))


@C.kind("reverse", 1, [(25, 18, 0), (12, 45, 1), (30, 14, 2)])
def _(n, a, i):
    st = [(f"${n}$ сурагчийн шалгалтын дундаж оноо ${a}$. Бүх сурагчийн оноо нийлээд хэд вэ?", f"The mean test score of ${n}$ pupils is ${a}$. What do all their scores add up to?"), (f"${n}$ хайрцаг дунджаар ${a}$ килограмм жинтэй. Бүх хайрцаг нийлээд хэдэн килограмм вэ?", f"${n}$ boxes have a mean weight of ${a}$ kilograms. How many kilograms do they weigh together?"), (f"Дэлгүүр ${n}$ хоногт өдөрт дунджаар ${a}$ дугуй зарав. Нийт хэдэн дугуй зарсан бэ?", f"Over ${n}$ days a shop sold a mean of ${a}$ bicycles a day. How many bicycles did it sell in all?")][i]
    return P(*st, m(n * a), ws((n + a, "arith", ("Нэмэх биш, үржүүлнэ.", "Multiply, do not add.")), ((n - 1) * a, "divided-wrong", ("Утгын тоог нэгээр дутуу авчээ.", "One value too few was counted.")), (n * a // 2, "arith"), (n * a + a, "arith")),
             (f"${n} \\cdot {a} = {n * a}$.",) * 2, ("Дундаж нь нийлбэрийг тоонд нь хуваасан хариу.", "The mean is the total divided by how many there are."), [eq(f"{n * a}/{n}", a)])


# --- D ---------------------------------------------------------------------
D = Part("D", 2, ("Түүврээр үнэлэх", "Estimating from a sample"),
         ("Хариу нь яг тоо биш, үнэлгээ. Түүврүүдийг санамсаргүй авсан гэж үзнэ.", "The answers are estimates, not exact numbers. Take the samples to be random."),
         ("Түүврийн хувь хэмжээгээр популяцийг үнэлэх.", "Estimate a population from the proportion in a sample."),
         ("Түүврийн хэсгийг бүх түүвэрт хувааж, популяцийн тоогоор үржүүлнэ.", "Divide the part of the sample by the whole sample, then multiply by the population."))


@D.kind("figure", 2, [((20, 14, 10, 6), 800, 0, 5), ((9, 15, 12, 4), 1000, 2, 5), ((16, 24, 12, 28), 600, 1, 10)])
def _(c, N, k, step):
    n = sum(c)
    v = Q(c[k] * N, n)
    L = (("Сагс", "Волейбол", "Бөх", "Шатар"), ("Basketball", "Volleyball", "Wrestling", "Chess"))
    a = ("сагсан бөмбөгт", "волейболд", "бөхөд", "шатарт")[k]
    fig = tuple({"mode": "barChart", "barChart": {"categories": [{"label": s, "value": x} for s, x in zip(L[j], c)], "step": step, "unit": ("сурагч", "pupils")[j]}} for j in (0, 1))
    return P(f"Сургуулийн ${N}$ сурагчаас санамсаргүй түүвэр авч, хамгийн дуртай спортыг нь асуув. Хариуг диаграммд үзүүлэв. Сургуулийн ойролцоогоор хэдэн сурагч {a} хамгийн дуртай вэ?", f"Some of the ${N}$ pupils of a school were chosen at random and asked for their favourite sport. The chart shows the answers. About how many pupils in the school like {L[1][k].lower()} best?",
             m(v), ws((Q(N, 4), "wrong-base", ("Дөрвөн спорт бий ч сонгосон хүний тоо өөр өөр.", "There are four sports, but different numbers chose them.")), (c[k], "not-scaled"), (N - v, "the-rest"), (v * 2, "arith"), (N - c[k], "arith")),
             (f"Түүвэрт ${' + '.join(map(str, c))} = {n}$ сурагч байна. $\\frac{{{c[k]}}}{{{n}}} \\cdot {N} = {n_(v)}$.", f"There are ${' + '.join(map(str, c))} = {n}$ pupils in the sample. $\\frac{{{c[k]}}}{{{n}}} \\cdot {N} = {n_(v)}$."),
             ("Эхлээд түүвэрт хэдэн сурагч байгааг олоорой.", "First find how many pupils are in the sample."), [eq(f"{c[k]}/{add(c)}*{N}", v)], fig=fig)


@D.kind("modelling", 3, [(60, 50, 12), (80, 40, 8), (45, 60, 9)])
def _(t, c, k):
    v = Q(t * c, k)
    return P(f"Нуураас ${t}$ загас барьж, тэмдэглээд буцааж тавив. Дараа нь дахин ${c}$ загас барихад ${k}$ нь тэмдэгтэй байв. Нуурт ойролцоогоор хэдэн загас байна вэ?", f"${t}$ fish are caught in a lake, marked and put back. Later ${c}$ fish are caught and ${k}$ of them have a mark. About how many fish are in the lake?",
             m(v), ws((t + c - k, "arith", ("Энэ нь ердөө барьсан загасны тоо.", "That is only the number of fish that were caught.")), (t * c, "one-step-short", ("Тэмдэгтэй загасны тоонд хуваагаагүй байна.", "It was not divided by the number of marked fish.")), (Q(t * c, k) - t, "the-rest", ("Энэ нь тэмдэггүй загасны тоо.", "That is the number of fish without a mark.")), (t * k, "swapped")),
             (f"Нуурын загасны тоог $x$ гэвэл $\\frac{{{t}}}{{x}} = \\frac{{{k}}}{{{c}}}$, $x = {t} \\cdot {c} \\div {k} = {n_(v)}$.", f"Let $x$ be the number of fish in the lake: $\\frac{{{t}}}{{x}} = \\frac{{{k}}}{{{c}}}$, $x = {t} \\cdot {c} \\div {k} = {n_(v)}$."),
             ("Хоёр дахь удаа барьсан загасны ямар хэсэг нь тэмдэгтэй вэ?", "What fraction of the second catch has a mark?"), [eq(f"{t}/{v}", f"{k}/{c}")])


@D.kind("multi-step", 2, [(40, (14, 18, 16), 600), (50, (21, 17, 22), 800), (30, (8, 11, 11), 900)])
def _(n, ks, N):
    a = mean(ks)
    v = a * N / n
    return P(f"${N}$ сурагчаас тус бүр ${n}$ сурагчтай гурван санамсаргүй түүвэр авав. Дугуйтай сурагч түүврүүдэд {lst(ks)} байв. Гурван түүврийн дунджийг ашиглаж, нийт хэдэн сурагч дугуйтайг үнэлээрэй.", f"Three random samples of ${n}$ pupils each are taken from ${N}$ pupils. The numbers of pupils with a bicycle in the samples are {lst(ks)}. Use the mean of the three samples to estimate how many of all the pupils have a bicycle.",
             m(v), ws((Q(sum(ks) * N, n), "not-divided"), (Q(ks[0] * N, n), "one-step-short", ("Зөвхөн эхний түүврийг ашигласан.", "Only the first sample was used.")), (a, "not-scaled"), (N - v, "the-rest"), (Q(max(ks) * N, n), "one-step-short", ("Зөвхөн нэг түүврийг ашигласан.", "Only one sample was used."))),
             (f"$({plus(ks)}) \\div 3 = {n_(a)}$, $\\frac{{{n_(a)}}}{{{n}}} \\cdot {N} = {n_(v)}$.",) * 2, ("Эхлээд гурван тооны дунджийг олоорой.", "Find the mean of the three numbers first."), [eq(f"{add(ks)}/3/{n}*{N}", v)])


@D.kind("reverse", 2, [(50, 35, 420, 0), (40, 12, 270, 1), (80, 20, 350, 2)])
def _(n, k, T, i):
    v = Q(T * n, k)
    st = [(f"Санамсаргүй сонгосон ${n}$ сурагчийн ${k}$ нь гар утастай байв. Үүгээр тооцоход сургуулийн ойролцоогоор ${T}$ сурагч гар утастай. Сургууль ойролцоогоор хэдэн сурагчтай вэ?", f"${k}$ of ${n}$ pupils chosen at random have a mobile phone. This gives an estimate of ${T}$ pupils with a phone in the whole school. About how many pupils does the school have?"),
          (f"Санамсаргүй сонгосон ${n}$ айлын ${k}$ нь жуулчин хүлээж авдаг ажээ. Үүгээр тооцоход суманд ойролцоогоор ${T}$ ийм айл бий. Сум ойролцоогоор хэдэн айлтай вэ?", f"${k}$ of ${n}$ families chosen at random take in tourists. This gives an estimate of ${T}$ such families in the soum. About how many families does the soum have?"),
          (f"Санамсаргүй сонгосон ${n}$ модны ${k}$ нь нарс байв. Үүгээр тооцоход төглийн ойролцоогоор ${T}$ мод нь нарс. Төгөлд ойролцоогоор хэдэн мод байна вэ?", f"${k}$ of ${n}$ trees chosen at random are pines. This gives an estimate of ${T}$ pines in the grove. About how many trees are in the grove?")][i]
    return P(*st, m(v), ws((Q(T * k, n), "swapped", ("Хариу мэдэгдэж буй хэсгээс бага гарч болохгүй.", "The answer cannot be less than the known part.")), (v - T, "the-rest"), (T + n - k, "arith", ("Нэмж хасах биш, пропорц ашиглана.", "Use a proportion, not adding and subtracting.")), (T * n, "one-step-short", ("Бүхэлд шилжүүлэхийн тулд хуваах алхам дутуу.", "The step of dividing is missing."))),
             (f"$\\frac{{{k}}}{{{n}}} = \\frac{{{T}}}{{x}}$, $x = {T} \\cdot {n} \\div {k} = {n_(v)}$.",) * 2, ("Мэдэгдэж буй тоо популяцийн хэсэг үү, бүхэл үү?", "Is the known number a part of the population or the whole?"), [eq(f"{k}/{n}*{v}", T)])


@D.kind("compare", 3, [(50000, 400, 120, 3000, 2400), (20000, 250, 100, 1500, 1200), (80000, 500, 175, 4000, 3000)])
def _(N, n, k, n2, k2):
    v, u = Q(k * N, n), Q(k2 * N, n2)
    return P(f"${big(N)}$ хүнтэй хотод шинэ зам барихыг санамсаргүй сонгосон ${n}$ хүний ${k}$ нь, цахим хуудсанд сайн дураараа хариулсан ${n2}$ хүний ${k2}$ нь дэмжив. Илүү найдвартай түүврээр хотын хэдэн хүн дэмжихийг үнэлээрэй.",
             f"In a city of ${big(N)}$ people, a new road is supported by ${k}$ of ${n}$ people chosen at random and by ${k2}$ of ${n2}$ people who chose to answer on a web page. Use the more reliable sample to estimate how many people in the city support the road.",
             m(v), ws((u, "biased"), (Q((k + k2) * N, n + n2) if Q((k + k2) * N, n + n2).q == 1 else (u + v) / 2, "biased", ("Хазайлттай түүврийг хольжээ.", "The biased sample was mixed in.")), (N - v, "the-rest"), (k, "not-scaled")),
             (f"Санамсаргүй түүвэр найдвартай: $\\frac{{{k}}}{{{n}}} \\cdot {big(N)} = {n_(v)}$.", f"The random sample is reliable: $\\frac{{{k}}}{{{n}}} \\cdot {big(N)} = {n_(v)}$."),
             ("Том түүвэр үү, санамсаргүй түүвэр үү? Аль нь чухал вэ?", "A big sample or a random one: which matters more?"), [eq(f"{k}/{n}*{N}", v)])


@D.kind("modelling", 2, [(250, (280, 310, 295, 305, 310)), (180, (240, 260, 235, 265, 250)), (320, (190, 220, 205, 215, 220))])
def _(p, xs):
    a = mean(xs)
    v = a * p
    return P(f"${p}$ хуудастай номын санамсаргүй сонгосон таван хуудсанд {lst(xs)} үг байв. Номд нийт ойролцоогоор хэдэн үг байна вэ?", f"Five pages chosen at random from a book of ${p}$ pages have {lst(xs)} words. About how many words are in the whole book?",
             m(v), ws((sum(xs), "not-scaled", ("Энэ нь зөвхөн таван хуудасны үг.", "That is the number of words on five pages only.")), (a, "one-step-short", ("Энэ нь нэг хуудсанд ногдох дундаж.", "That is the mean for one page.")), (sum(xs) * p, "not-divided"), (Q(sum(xs) * p, 5) * 2, "arith")),
             (f"Нэг хуудсанд дунджаар ${sum(xs)} \\div 5 = {n_(a)}$ үг. ${n_(a)} \\cdot {p} = {n_(v)}$.", f"The mean for one page is ${sum(xs)} \\div 5 = {n_(a)}$ words. ${n_(a)} \\cdot {p} = {n_(v)}$."),
             ("Нэг хуудсанд дунджаар хэдэн үг байна вэ?", "How many words are there on a page on average?"), [eq(f"{add(xs)}/5*{p}", v)])


# --- E ---------------------------------------------------------------------
E = Part("E", 2, ("Дундаж, медиан, онцгой утга", "Mean, median and outliers"),
         ("Утгын тоо тэгш бол медиан нь голын хоёр утгын дундаж.", "With an even number of values, the median is the mean of the two in the middle."),
         ("Дундаж ба медианыг олох, аль нь тохирохыг сонгох.", "Find the mean and the median and choose which one fits."),
         ("Дундаж: нийлбэрийг тоонд нь хуваана. Медиан: эрэмбэлээд голынхыг авна.", "Mean: divide the total by how many there are. Median: put in order and take the middle."))


@E.kind("direct", 1, [((12, 15, 9, 20, 14), 0), ((35, 28, 40, 33, 24), 1), ((7, 11, 6, 9, 12, 9), 2)])
def _(xs, i):
    n, a = len(xs), mean(xs)
    st = [(f"Номин таван өдөр {lst(xs)} хуудас ном уншжээ. Өдөрт дунджаар хэдэн хуудас уншсан бэ?", f"Nomin read {lst(xs)} pages on five days. What is the mean number of pages a day?"),
          (f"Дорж таван удаа сургууль руугаа алхахад {lst(xs)} минут зарцуулжээ. Нэг удаад дунджаар хэдэн минут алхсан бэ?", f"Dorj walked to school five times. It took {lst(xs)} minutes. What is the mean time in minutes?"),
          (f"Баг зургаан тоглолтод {lst(xs)} оноо авчээ. Нэг тоглолтод дунджаар хэдэн оноо авсан бэ?", f"A team scored {lst(xs)} points in six games. What is the mean number of points in a game?")][i]
    return P(*st, m(a), ws((sum(xs), "not-divided"), (xs[n // 2], "unsorted", ("Энэ нь жагсаалтын голын тоо, дундаж биш.", "That is the number in the middle of the list, not the mean.")), (max(xs) - min(xs), "range-for-mad", ("Энэ нь далайц.", "That is the range.")), (Q(max(xs) + min(xs), 2), "arith", ("Зөвхөн хамгийн их, хамгийн бага хоёрыг ашигласан.", "Only the greatest and the least were used.")), (a + 1, "arith")),
             (f"$({plus(xs)}) \\div {n} = {sum(xs)} \\div {n} = {n_(a)}$.",) * 2, ("Бүгдийг нэмээд хэдэн тоо байгаад хуваана.", "Add them all and divide by how many there are."), [eq(f"{add(xs)}/{n}", a)])


@E.kind("figure", 1, [({1: 2, 2: 3, 3: 1, 4: 4, 6: 2}, 0), ({1: 4, 2: 1, 3: 3, 4: 2}, 1), ({2: 1, 3: 4, 5: 3, 6: 2, 7: 2}, 2)])
def _(c, i):
    s = spread(c)
    v, h = med(s), len(s) // 2
    st = [("Цэгэн диаграммд сурагчдын гэр бүлийн хүүхдийн тоог үзүүлэв. Медианыг олоорой.", "The dot plot shows the number of children in the families of some pupils. Find the median."), ("Цэгэн диаграммд сурагчдын тэжээдэг амьтны тоог үзүүлэв. Медианыг олоорой.", "The dot plot shows how many pets some pupils have. Find the median."), ("Цэгэн диаграммд сурагчдын долоо хоногт спортоор хичээллэсэн цагийг үзүүлэв. Медианыг олоорой.", "The dot plot shows how many hours of sport some pupils did in a week. Find the median.")][i]
    xl = [("Хүүхдийн тоо", "Children"), ("Амьтны тоо", "Pets"), ("Цаг", "Hours")][i]
    u = sorted(c)
    return P(*st, m(v), ws((med(u), "no-counts", ("Цэг бүр нэг утга. Давтагдсан утгыг ч тоолно.", "Each dot is one value. Repeated values count too.")), (max(u, key=lambda t: c[t]), "wrong-choice", ("Энэ нь хамгийн олон удаа гарсан утга.", "That is the most frequent value.")), (s[h], "one-middle"), (s[h - 1], "one-middle"), (h, "wrong-choice", ("Энэ нь байрны дугаар, утга биш.", "That is a position, not a value.")), (max(u), "biggest"), (v + 1, "arith")),
             (f"Нийт ${len(s)}$ утга бий. ${h}$ ба ${h + 1}$ дугаар байрны утга нь ${s[h - 1]}$, ${s[h]}$. Медиан ${n_(v)}$.", f"There are ${len(s)}$ values. Values number ${h}$ and ${h + 1}$ are ${s[h - 1]}$, ${s[h]}$. The median is ${n_(v)}$."),
             ("Цэгүүдийг зүүнээс нь дараалан тоолоорой.", "Count the dots from the left."), [eq(f"({s[h - 1]}+{s[h]})/2", v), eq(len(s), "+".join(map(str, c.values())))], fig=dots(c, (0, 8), xl))


@E.kind("figure", 2, [((1, 2, 3, 4), (4, 6, 8, 2), 0), ((0, 1, 2, 3), (5, 8, 4, 3), 1), ((3, 4, 5, 6), (2, 9, 6, 3), 2)])
def _(xs, fs, i):
    S, n = sum(a * b for a, b in zip(xs, fs)), sum(fs)
    v = Q(S, n)
    st = [("Хүснэгтэд сурагчдын сард уншсан номын тоог үзүүлэв. Нэг сурагч дунджаар хэдэн ном уншсан бэ?", "The table shows how many books pupils read in a month. What is the mean number of books for a pupil?", "Ном", "Books", "Сурагчийн тоо", "Pupils"),
          ("Хүснэгтэд багийн тоглолт бүрд оруулсан гоолын тоог үзүүлэв. Нэг тоглолтод дунджаар хэдэн гоол оруулсан бэ?", "The table shows how many goals a team scored in its games. What is the mean number of goals in a game?", "Гоол", "Goals", "Тоглолтын тоо", "Games"),
          ("Хүснэгтэд айлуудын ам бүлийн тоог үзүүлэв. Нэг айл дунджаар хэдэн ам бүлтэй вэ?", "The table shows the number of people in some families. What is the mean number of people in a family?", "Ам бүл", "People", "Айлын тоо", "Families")][i]
    t = lambda a, b: table([a] + [f"${x}$" for x in xs], [[b] + [f"${f}$" for f in fs]])
    ex = " + ".join(f"{a} \\cdot {b}" for a, b in zip(xs, fs))
    return P(st[0] + t(st[2], st[4]), st[1] + t(st[3], st[5]), m(v), ws((mean(xs), "no-counts"), (Q(S, 4), "divided-wrong", ("Дөрвөн багана биш, бүх давтамжийн нийлбэрт хуваана.", "Divide by the sum of the frequencies, not by the four columns.")), (Q(n, 4), "wrong-choice", ("Энэ нь давтамжийн дундаж.", "That is the mean of the frequencies.")), (S, "not-divided")),
             (f"${ex} = {S}$. Нийт ${n}$ утга: ${S} \\div {n} = {n_(v)}$.", f"${ex} = {S}$. There are ${n}$ values: ${S} \\div {n} = {n_(v)}$."),
             ("Утга бүр хэдэн удаа гарсан бэ?", "How many times does each value occur?"), [eq("(" + "+".join(f"{a}*{b}" for a, b in zip(xs, fs)) + f")/{add(fs)}", v)])


@E.kind("reverse", 2, [(4, 82, 84), (3, 75, 78), (5, 60, 65)])
def _(k, a, b):
    v = b * (k + 1) - a * k
    return P(f"Анугийн эхний ${k}$ шалгалтын дундаж оноо ${a}$. Дараагийн шалгалтад хэдэн оноо авбал дундаж нь ${b}$ болох вэ?", f"The mean of Anu's first ${k}$ test scores is ${a}$. What score on the next test makes her mean ${b}$?",
             m(v), ws((b, "wrong-base", ("Ингэвэл дундаж хүрэхгүй. Өмнөх оноог нөхөх ёстой.", "That is not enough. The earlier scores have to be made up for.")), (2 * b - a, "wrong-base", ("Дунджийн өсөлтийг зөвхөн нэг удаа нэмжээ. Өмнөх шалгалтын тоог тооцоорой.", "The rise of the mean was added only once. Take the number of earlier tests into account.")), (v - b if v - b > 0 else v + 1, "arith"), (b + k, "arith"), (v - 2, "arith")),
             (f"Нийт оноо ${b} \\cdot {k + 1} = {b * (k + 1)}$ байх ёстой. Одоо ${a} \\cdot {k} = {a * k}$. ${b * (k + 1)} - {a * k} = {v}$.", f"The total must be ${b} \\cdot {k + 1} = {b * (k + 1)}$. It is now ${a} \\cdot {k} = {a * k}$. ${b * (k + 1)} - {a * k} = {v}$."),
             ("Дунджийн оронд нийлбэрээр бодоорой.", "Work with totals instead of means."), [eq(f"({a}*{k}+{v})/({k}+1)", b)])


@E.kind("multi-step", 3, [((10, 12, 14, 16, 18), 50), ((20, 21, 25, 26, 28), 60), ((4, 6, 7, 8, 10), 37)])
def _(xs, y):
    zs = list(xs) + [y]
    da, dm = mean(zs) - mean(xs), med(zs) - med(xs)
    o = lambda a, b: (f"дундаж ${n_(a)}$, медиан ${n_(b)}$", f"mean ${n_(a)}$, median ${n_(b)}$")
    return P(f"{lst(xs)} гэсэн өгөгдөлд {W(y, 'acc')} нэмж бичив. Дундаж ба медиан тус бүр хэдээр нэмэгдсэн бэ?", f"The value ${y}$ is added to the data {lst(xs)}. By how much does the mean go up, and by how much does the median go up?",
             o(da, dm), [(o(dm, da), "swapped"), (o(mean(zs), med(zs)), "one-step-short", ("Эдгээр нь шинэ утгууд. Хэдээр нэмэгдсэнийг асуусан.", "These are the new values. The question asks for the increase.")), (o(da, 0), "arith", ("Одоо зургаан утга байгаа тул медиан ч өөрчлөгдөнө.", "There are six values now, so the median changes too.")), (o(da, da), "wrong-choice", ("Онцгой утга медианд бага нөлөөлнө.", "An outlier has little effect on the median."))],
             (f"Дундаж: {W(mean(xs), 'abl')} ${n_(mean(zs))}$ болж өсөв. Медиан: {W(med(xs), 'abl')} ${n_(med(zs))}$ болж өсөв.", f"The mean goes from ${n_(mean(xs))}$ to ${n_(mean(zs))}$. The median goes from ${n_(med(xs))}$ to ${n_(med(zs))}$."),
             ("Нэмэхээс өмнөх ба дараах утгыг тус тусад нь олоорой.", "Find both values before and after."), [eq(f"{add(zs)}/6-{add(xs)}/5", da), eq(f"({sorted(zs)[2]}+{sorted(zs)[3]})/2-({med(xs)})", dm)])


@E.kind("compare", 2, [((900, 950, 1000, 1050, 6100), 0), ((60, 70, 75, 80, 415), 1), ((8, 9, 10, 11, 62), 2)])
def _(xs, i):
    a, d = mean(xs), med(xs)
    st = [(f"Жижиг компанийн таван хүний сарын цалин {lst(xs)} мянган төгрөг. Ихэнх хүний цалинг дундаж, медиан хоёрын аль нь илүү сайн илэрхийлэх вэ? Утгыг нь хамт бичээрэй.", f"The monthly pay of the five people in a small company is {lst(xs)} thousand tugriks. Which describes the pay of most of them better, the mean or the median? Write its value too."),
          (f"Нэг гудамжны таван байшингийн үнэ {lst(xs)} сая төгрөг. Ихэнх байшингийн үнийг дундаж, медиан хоёрын аль нь илүү сайн илэрхийлэх вэ? Утгыг нь хамт бичээрэй.", f"The prices of five houses in a street are {lst(xs)} million tugriks. Which describes the price of most of the houses better, the mean or the median? Write its value too."),
          (f"Таван хүн автобусны буудалд {lst(xs)} минут хүлээжээ. Ихэнх хүний хүлээсэн хугацааг дундаж, медиан хоёрын аль нь илүү сайн илэрхийлэх вэ? Утгыг нь хамт бичээрэй.", f"Five people waited {lst(xs)} minutes at a bus stop. Which describes the waiting time of most of them better, the mean or the median? Write its value too.")][i]
    M, N = ("дундаж", "mean"), ("медиан", "median")
    o = lambda s, v: (f"{s[0]}, ${n_(v)}$", f"{s[1]}, ${n_(v)}$")
    return P(*st, o(N, d), [(o(M, a), "wrong-choice", ("Онцгой утга дунджийг хэт өсгөжээ.", "The outlier has pulled the mean up too far.")), (o(M, d), "wrong-choice", ("Энэ нь медианы утга.", "That is the value of the median.")), (o(N, a), "mean-for-median", ("Энэ нь дунджийн утга.", "That is the value of the mean."))],
             (f"Дундаж ${n_(a)}$ нь таван утгын дөрвөөс нь их. ${n_(xs[-1])}$ гэсэн онцгой утга медианд нөлөөлөхгүй: ${n_(d)}$.", f"The mean ${n_(a)}$ is above four of the five values. The outlier ${n_(xs[-1])}$ does not affect the median: ${n_(d)}$."),
             ("Нэг утга бусдаасаа хол байна уу?", "Is one value far from the others?"), [eq(f"{add(xs)}/5", a), f"{xs[3]} < {a}", f"{d} < {a}"])


@E.kind("multi-step", 3, [(20, 15, 30, 10), (12, 50, 18, 45), (10, 24, 15, 34)])
def _(n1, a, n2, b):
    v = Q(n1 * a + n2 * b, n1 + n2)
    return P(f"Ангийн ${n1}$ охины дундаж оноо ${a}$, ${n2}$ хөвгүүний дундаж оноо ${b}$. Бүх ангийн дундаж оноо хэд вэ?", f"In a class the mean score of the ${n1}$ girls is ${a}$ and the mean score of the ${n2}$ boys is ${b}$. What is the mean score of the whole class?",
             m(v), ws((Q(a + b, 2), "wrong-base", ("Хоёр бүлэг ижил тооны хүнтэй биш.", "The two groups are not the same size.")), (a + b, "not-divided"), (Q(n1 * b + n2 * a, n1 + n2), "swapped", ("Бүлгийн дунджийг нөгөө бүлгийн тоогоор үржүүлжээ.", "Each mean was multiplied by the size of the other group.")), (v + 1, "arith")),
             (f"${n1} \\cdot {a} + {n2} \\cdot {b} = {n1 * a + n2 * b}$. ${n1 * a + n2 * b} \\div {n1 + n2} = {n_(v)}$.",) * 2, ("Бүлэг тус бүрийн нийт оноог олоорой.", "Find the total score of each group."), [eq(f"({n1}*{a}+{n2}*{b})/({n1}+{n2})", v)])


# --- F ---------------------------------------------------------------------
G_ = Part("F", 2, ("Далайц ба дундаж абсолют хазайлт", "Range and mean absolute deviation"),
          ("Дундаж абсолют хазайлт нь утгуудын дундаж хүртэлх зайн дундаж.", "The mean absolute deviation is the mean of the distances from the mean."),
          ("Өгөгдлийн тархалтыг хэмжих.", "Measure how spread out data are."),
          ("Дундаж олно, зай бүрийг олно, тэр зайнуудын дунджийг авна.", "Find the mean, find each distance, then take the mean of the distances."))


@G_.kind("direct", 1, [((-18, -7, -22, -11, 3),), ((-5, 4, -9, 0, 6),), ((-31, -24, -19, -27, -12),)])
def _(xs):
    v = max(xs) - min(xs)
    return P(f"Таван өдрийн агаарын температур {', '.join(f'${x}^\\circ$' for x in xs)} байв. Температурын далайцыг олоорой.", f"The temperatures on five days were {', '.join(f'${x}^\\circ$' for x in xs)}. Find the range of the temperatures.",
             f"${v}^\\circ$", [(f"${x}^\\circ$", *t) for x, *t in ((abs(max(xs) + min(xs)), "sign-slip"), (-v, "signed", ("Далайц сөрөг байдаггүй.", "A range is never negative.")), (max(xs), "biggest"), (abs(xs[-1] - xs[0]), "unsorted", ("Эхний ба сүүлийн утгыг биш, хамгийн их ба хамгийн багыг авна.", "Use the greatest and the least values, not the first and the last.")), (v + 1, "arith"))],
             (f"Хамгийн их ${max(xs)}^\\circ$, хамгийн бага ${min(xs)}^\\circ$. ${max(xs)} - ({min(xs)}) = {v}$.", f"The greatest is ${max(xs)}^\\circ$, the least is ${min(xs)}^\\circ$. ${max(xs)} - ({min(xs)}) = {v}$."),
             ("Хамгийн хүйтэн өдөр аль нь вэ?", "Which day was the coldest?"), [eq(f"Max({', '.join(map(str, xs))})-Min({', '.join(map(str, xs))})", v)])


@G_.kind("direct", 2, [((4, 7, 8, 11, 15),), ((20, 23, 25, 26, 31),), ((3, 6, 10, 10, 16),)])
def _(xs):
    a, v = mean(xs), mad(xs)
    d = [abs(x - a) for x in xs]
    return P(f"{lst(xs)} өгөгдлийн дундаж абсолют хазайлтыг олоорой.", f"Find the mean absolute deviation of the data {lst(xs)}.",
             m(v), ws((0, "signed"), (sum(d), "not-divided"), (a, "one-step-short", ("Энэ нь дундаж. Зайнуудыг олоорой.", "That is the mean. Find the distances.")), (xs[-1] - xs[0], "range-for-mad")),
             (f"Дундаж ${n_(a)}$. Зайнууд {lst(d)}. $({plus(d)}) \\div 5 = {n_(v)}$.", f"The mean is ${n_(a)}$. The distances are {lst(d)}. $({plus(d)}) \\div 5 = {n_(v)}$."),
             ("Эхлээд дунджийг олоорой.", "Find the mean first."), [eq(f"{add(xs)}/5", a), eq(madx(xs), v)])


@G_.kind("figure", 3, [((3, 4, 5, 6, 7), (0, 2, 5, 8, 10)), ((1, 5, 8, 12, 14), (6, 7, 8, 9, 10)), ((9, 10, 12, 14, 15), (5, 8, 12, 15, 20))])
def _(a, b):
    assert mean(a) == mean(b)
    ma, mb = mad(a), mad(b)
    best, v = ("A", ma) if ma < mb else ("B", mb)
    other, u = ("B", mb) if ma < mb else ("A", ma)
    t = lambda h: table(h, [["$A$", *[f"${x}$" for x in a]], ["$B$", *[f"${x}$" for x in b]]])
    o = lambda s, x: f"${s}$, ${n_(x)}$"
    return P("Хоёр автобусны таван өдрийн хоцролтыг минутаар бичжээ. Дундаж абсолют хазайлт нь бага автобусыг илүү тогтмол гэж үзнэ. Аль автобус илүү тогтмол вэ? Дундаж абсолют хазайлтыг нь хамт бичээрэй." + t(["Автобус", *["Даваа", "Мягмар", "Лхагва", "Пүрэв", "Баасан"]]),
             "The table shows how many minutes late two buses were on five days. The bus with the smaller mean absolute deviation is the steadier one. Which bus is steadier? Write its mean absolute deviation too." + t(["Bus", "Mon", "Tue", "Wed", "Thu", "Fri"]),
             o(best, v), [(o(other, u), "wrong-choice", ("Хазайлт их бол тогтмол биш.", "A larger deviation means less steady.")), (o(best, u), "other-group", ("Энэ утга нөгөө автобусных.", "This value belongs to the other bus.")), (o(other, v), "other-group", ("Энэ утга нөгөө автобусных.", "This value belongs to the other bus.")), (o(best, mean(a)), "one-step-short")],
             (f"Хоёулангийнх нь дундаж ${n_(mean(a))}$. Хазайлт: $A$ ${n_(ma)}$, $B$ ${n_(mb)}$.", f"Both have mean ${n_(mean(a))}$. The deviations are: $A$ ${n_(ma)}$, $B$ ${n_(mb)}$."),
             ("Эхлээд хоёр автобусны дунджийг олоорой.", "Find the mean for each bus first."), [eq(madx(a), ma), eq(madx(b), mb), f"{v} < {u}"])


@G_.kind("reverse", 3, [((12, 20, 15, 9), 15), ((31, 25, 28, 34), 14), ((6, 10, 3, 8), 11)])
def _(xs, r):
    lo, hi = max(xs) - r, min(xs) + r
    o = lambda a, b: (f"${a}$ эсвэл ${b}$", f"${a}$ or ${b}$")
    return P(f"{lst(xs)}, $x$ гэсэн таван тооны далайц ${r}$. $x$-ийн боломжит бүх утгыг олоорой.", f"The range of the five numbers {lst(xs)}, $x$ is ${r}$. Find every possible value of $x$.",
             o(lo, hi), [((f"зөвхөн ${hi}$", f"only ${hi}$"), "half"), ((f"зөвхөн ${lo}$", f"only ${lo}$"), "half"), (o(max(xs) - r + 1, min(xs) + r + 1), "arith"), (o(min(xs) - r, max(xs) + r), "swapped", ("Хамгийн их тооноос хасаж, хамгийн бага тоон дээр нэмнэ.", "Subtract from the greatest number and add to the least."))],
             (f"$x$ хамгийн их бол $x = {min(xs)} + {r} = {hi}$. $x$ хамгийн бага бол $x = {max(xs)} - {r} = {lo}$.", f"If $x$ is the greatest, $x = {min(xs)} + {r} = {hi}$. If $x$ is the least, $x = {max(xs)} - {r} = {lo}$."),
             ("$x$ хамгийн их ч, хамгийн бага ч байж болно.", "$x$ can be the greatest or the least."), [f"{max(xs) - min(xs)} < {r}"] + [eq(f"Max({', '.join(map(str, xs))}, {q})-Min({', '.join(map(str, xs))}, {q})", r) for q in (lo, hi)])


@G_.kind("figure", 3, [({2: 1, 4: 2, 5: 4, 6: 2, 8: 1}, 0), ({1: 2, 3: 2, 4: 2, 5: 2, 7: 2}, 1), ({3: 2, 5: 1, 6: 2, 7: 1, 9: 2}, 2)])
def _(c, i):
    s = spread(c)
    a, v = mean(s), mad(s)
    T = sum(abs(x - a) for x in s)
    st = [("Цэгэн диаграммд сурагчдын гэрээсээ сургууль хүртэл явдаг километрийг үзүүлэв. Дундаж абсолют хазайлтыг олоорой.", "The dot plot shows how many kilometres pupils travel to school. Find the mean absolute deviation."), ("Цэгэн диаграммд сурагчдын цээж бичигт гаргасан алдааны тоог үзүүлэв. Дундаж абсолют хазайлтыг олоорой.", "The dot plot shows how many mistakes pupils made in a dictation. Find the mean absolute deviation."), ("Цэгэн диаграммд сурагчдын тоглоомд авсан оноог үзүүлэв. Дундаж абсолют хазайлтыг олоорой.", "The dot plot shows the points pupils scored in a game. Find the mean absolute deviation.")][i]
    xl = [("Километр", "Kilometres"), ("Алдааны тоо", "Mistakes"), ("Оноо", "Points")][i]
    u = sorted(c)
    parts = " + ".join(f"{c[x]} \\cdot {n_(abs(x - a))}" for x in u)
    return P(*st, m(v), ws((mad(u), "no-counts"), (T, "not-divided"), (a, "one-step-short", ("Энэ нь дундаж.", "That is the mean.")), (max(u) - min(u), "range-for-mad"), (0, "signed")),
             (f"${len(s)}$ утгын дундаж ${n_(a)}$. Зайнуудын нийлбэр ${parts} = {n_(T)}$. ${n_(T)} \\div {len(s)} = {n_(v)}$.", f"The mean of the ${len(s)}$ values is ${n_(a)}$. The distances add up to ${parts} = {n_(T)}$. ${n_(T)} \\div {len(s)} = {n_(v)}$."),
             ("Цэг бүрийн дундаж хүртэлх зайг олоорой.", "Find the distance of each dot from the mean."), [eq(f"{add(s)}/{len(s)}", a), eq(madx(s), v)], fig=dots(c, (0, 10), xl))


@G_.kind("recall", 2, [(12, 3, "add", 5), (14, 4, "mul", 2), (9, 2, "mul", 3)])
def _(r, d, op, k):
    R2, D2 = (r, d) if op == "add" else (r * k, d * k)
    mn, en = {"add": (f"Утга бүр дээр {W(k, 'acc')} нэмэв.", f"${k}$ is added to every value."), "mul": (f"Утга бүрийг {W(k, 'ins')} үржүүлэв.", f"Every value is multiplied by ${k}$.")}[op]
    o = lambda a, b: (f"далайц ${a}$, хазайлт ${b}$", f"range ${a}$, deviation ${b}$")
    wr = [(o(r + k, d + k), "wrong-choice", ("Хоёр утгын хоорондох зай хэрхэн өөрчлөгдөхийг жишээгээр шалгаарай.", "Try an example to see how the distance between two values changes.")), (o(R2, d + k if op == "add" else d), "wrong-choice", ("Хазайлт далайцтай адилаар өөрчлөгдөнө.", "The deviation changes in the same way as the range.")), (o(r + k if op == "add" else r, D2), "wrong-choice", ("Далайц хазайлттай адилаар өөрчлөгдөнө.", "The range changes in the same way as the deviation.")), (o(r * k, d * k) if op == "add" else o(r, d), "wrong-choice", ("Үйлдэл зайд хэрхэн нөлөөлөхийг шалгаарай.", "Check what the operation does to distances."))]
    why = ("Бүх утга адил шилжих тул хоорондын зай хэвээр үлдэнэ.", "All values move together, so the distances stay the same.") if op == "add" else (f"Бүх зай мөн ${k}$ дахин ихсэнэ: ${r} \\cdot {k} = {R2}$, ${d} \\cdot {k} = {D2}$.", f"Every distance is also ${k}$ times as big: ${r} \\cdot {k} = {R2}$, ${d} \\cdot {k} = {D2}$.")
    j = f"{'+' if op == 'add' else '*'}{k}"
    return P(f"Өгөгдлийн далайц ${r}$, дундаж абсолют хазайлт ${d}$. {mn} Шинэ далайц ба дундаж абсолют хазайлтыг олоорой.", f"A set of data has range ${r}$ and mean absolute deviation ${d}$. {en} Find the new range and the new mean absolute deviation.",
             o(R2, D2), wr, why, ("Хоёр утга аваад хоорондох зайг нь шалгаарай.", "Take two values and check the distance between them."), [eq(f"({r}{j})-(0{j})", R2), eq(f"({d}{j})-(0{j})", D2)])


# --- G ---------------------------------------------------------------------
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Алдааг нэрлээд зөв хариуг бичнэ.", "Say what went wrong and write the right answer."),
         ("Статистикийн түгээмэл алдааг олж засах.", "Find and correct common mistakes in statistics."),
         ("Эрэмбэлсэн үү, бүх утгыг тооцсон уу, түүвэр шударга уу гэдгийг шалгана.", "Check the order, check that every value was used and check that the sample was fair."))


@G.kind("find-the-mistake", 1, [((8, 3, 11, 5, 9),), ((14, 20, 9, 17, 12),), ((6, 2, 13, 7, 4, 10, 5),)])
def _(xs):
    v, w, s = med(xs), xs[len(xs) // 2], sorted(xs)
    return P(f"Сараа {lst(xs)} тоонуудын медианыг ${w}$ гэж бичжээ. Алдааг засаж, зөв медианыг олоорой.", f"Saraa says that the median of {lst(xs)} is ${w}$. Correct the mistake and find the median.",
             m(v), ws((w, "unsorted"), (mean(xs), "mean-for-median") if mean(xs).q in (1, 2, 5) else (s[0], "wrong-choice", ("Энэ нь хамгийн бага утга. Голын утгыг олоорой.", "That is the least value. Find the middle one.")), (s[len(s) // 2 + 1], "wrong-choice", ("Хоёр талд нь ижил тооны утга үлдэх ёстой.", "Equally many values must be left on both sides.")), (s[-1] - s[0], "range-for-mad"), (s[-1], "biggest")),
             (f"Сараа тоонуудыг эрэмбэлээгүй байна. Өсөх дарааллаар: {lst(s)}. Голынх нь ${n_(v)}$.", f"Saraa did not put the numbers in order. In order: {lst(s)}. The middle one is ${n_(v)}$."),
             ("Тоонууд өсөх дарааллаар байна уу?", "Are the numbers in increasing order?"), [eq("+".join(f"Heaviside({v}-{x}, 1)" for x in xs), (len(xs) + 1) // 2)])


@G.kind("find-the-mistake", 2, [((2, 5, 6, 11),), ((7, 9, 14, 18),), ((10, 15, 16, 19),)])
def _(xs):
    a, v = mean(xs), mad(xs)
    d = [x - a for x in xs]
    return P(f"{lst(xs)} тоонуудын дундаж ${n_(a)}$. Дорж дундаж абсолют хазайлтыг $({plus(d)}) \\div 4 = 0$ гэж бодов. Алдааг засаж, зөв хариуг олоорой.", f"The mean of {lst(xs)} is ${n_(a)}$. Dorj finds the mean absolute deviation as $({plus(d)}) \\div 4 = 0$. Correct the mistake and find the right answer.",
             m(v), ws((0, "signed"), (sum(map(abs, d)), "not-divided"), (v / 2, "signed", ("Зөвхөн нэг талын зайг нэмжээ.", "Only the distances on one side were added.")), (xs[-1] - xs[0], "range-for-mad")),
             (f"Зай сөрөг байдаггүй: $({plus([abs(x) for x in d])}) \\div 4 = {n_(v)}$.", f"Distances are not negative: $({plus([abs(x) for x in d])}) \\div 4 = {n_(v)}$."),
             ("Зай сөрөг тоо байж болох уу?", "Can a distance be a negative number?"), [eq(f"{add(xs)}/4", a), eq(madx(xs), v)])


@G.kind("find-the-mistake", 2, [(30, 20, 1000), (24, 16, 800), (45, 15, 1200)])
def _(y, n, N):
    v, w = Q(y * N, y + n), Q(y * N, n)
    return P(f"Санамсаргүй түүврийн ${y}$ хүн «тийм», ${n}$ хүн «үгүй» гэж хариулав. Ану ${N}$ хүний хэд нь «тийм» гэж хариулахыг $\\frac{{{y}}}{{{n}}} \\cdot {N} = {n_(w)}$ гэж үнэлжээ. Алдааг засаж, зөв үнэлгээг олоорой.", f"In a random sample ${y}$ people said yes and ${n}$ said no. Anu estimates how many of ${N}$ people would say yes: $\\frac{{{y}}}{{{n}}} \\cdot {N} = {n_(w)}$. Correct the mistake and find the right estimate.",
             m(v), ws((w, "part-to-part"), (N - v, "the-rest", ("Энэ нь «үгүй» гэж хариулах хүний тоо.", "That is the number who would say no.")), (Q(N, 2), "wrong-choice", ("Хоёр хариулт бий ч хариулсан хүний тоо тэнцүү биш.", "There are two answers, but not equally many people gave them.")), (y, "not-scaled")),
             (f"Хариу популяциас их гарч болохгүй. Бүх түүвэр ${y} + {n} = {y + n}$ хүн: $\\frac{{{y}}}{{{y + n}}} \\cdot {N} = {n_(v)}$.", f"The answer cannot be more than the population. The whole sample is ${y} + {n} = {y + n}$ people: $\\frac{{{y}}}{{{y + n}}} \\cdot {N} = {n_(v)}$."),
             ("Түүвэрт нийт хэдэн хүн байна вэ?", "How many people are in the sample altogether?"), [eq(f"{y}/({y}+{n})*{N}", v), f"{w} > {N}"])


@G.kind("find-the-mistake", 2, [((1, 2, 3, 4), (10, 5, 3, 2)), ((5, 6, 7, 8), (1, 2, 5, 12)), ((0, 2, 4, 6), (8, 6, 4, 2))])
def _(xs, fs):
    S, n = sum(a * b for a, b in zip(xs, fs)), sum(fs)
    v, w = Q(S, n), mean(xs)
    t = lambda a, b: table([a] + [f"${x}$" for x in xs], [[b] + [f"${f}$" for f in fs]])
    return P(f"Бат хүснэгтэд өгсөн онооны дунджийг $({plus(xs)}) \\div 4 = {n_(w)}$ гэж бодов. Алдааг засаж, зөв дунджийг олоорой." + t("Оноо", "Сурагчийн тоо"), f"Bat finds the mean of the scores in the table as $({plus(xs)}) \\div 4 = {n_(w)}$. Correct the mistake and find the mean." + t("Score", "Pupils"),
             m(v), ws((w, "no-counts"), (Q(S, 4), "divided-wrong"), (S, "not-divided"), (Q(n, 4), "wrong-choice", ("Энэ нь сурагчийн тооны дундаж.", "That is the mean of the numbers of pupils."))),
             (f"Оноо бүрийг сурагчийн тоогоор үржүүлнэ: ${' + '.join(f'{a} \\cdot {b}' for a, b in zip(xs, fs))} = {S}$. ${S} \\div {n} = {n_(v)}$.", f"Multiply each score by its number of pupils: ${' + '.join(f'{a} \\cdot {b}' for a, b in zip(xs, fs))} = {S}$. ${S} \\div {n} = {n_(v)}$."),
             ("Нийт хэдэн сурагч байна вэ?", "How many pupils are there in all?"), [eq("(" + "+".join(f"{a}*{b}" for a, b in zip(xs, fs)) + f")/{add(fs)}", v)])


@G.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    st = [("Радио сонсогчдоо утасдахыг уриалахад $10\\,000$ хүн утасдаж, $90\\%$ нь замын хураамжийг эсэргүүцэв. Нэвтрүүлэгч: «Түүвэр маш том тул улсын хүн амын $90\\%$ нь эсэргүүцдэг». Энэ дүгнэлтийн алдаа юу вэ?", "A radio station asked its listeners to call. $10\\,000$ people called and $90\\%$ of them were against the road toll. The presenter says: “The sample is huge, so $90\\%$ of the country is against it.” What is wrong with this conclusion?"),
          ("Захирал $8$ дугаар ангийн бүх $120$ сурагчаас асуухад $75\\%$ нь хичээлийг орой эхлүүлэхийг хүсэв. Захирал: «Сургуулийн бүх сурагчийн $75\\%$ нь ингэж хүсдэг». Энэ дүгнэлтийн алдаа юу вэ?", "A principal asked all $120$ pupils of grade $8$, and $75\\%$ wanted school to start later. The principal says: “$75\\%$ of all pupils in the school want this.” What is wrong with this conclusion?"),
          ("Бат санамсаргүй сонгосон $5$ сурагчаас асуухад $4$ нь шатар тоглодог байв. Бат: «Сургуулийн яг $80\\%$ нь шатар тоглодог». Энэ дүгнэлтийн алдаа юу вэ?", "Bat asked $5$ pupils chosen at random and $4$ of them play chess. Bat says: “Exactly $80\\%$ of the school plays chess.” What is wrong with this conclusion?")][i]
    a = [("сайн дураараа утасдсан хүмүүс улсыг төлөөлөхгүй", "people who choose to call do not represent the country"), ("нэг анги бүх сургуулийг төлөөлөхгүй", "one grade does not represent the whole school"), ("түүвэр хэт жижиг", "the sample is far too small")]
    small, pct, none = ("түүвэр хэт жижиг", "the sample is far too small"), ("хувийг буруу бодсон", "the percent was worked out wrongly"), ("алдаа байхгүй", "there is no mistake")
    wr = [[(small, "wrong-reason", ("$10\\,000$ хүн цөөн биш.", "$10\\,000$ people are not few.")), (pct, "wrong-reason"), (none, "biased")],
          [(small, "wrong-reason", ("$120$ сурагч цөөн биш. Асуудал нь хэнийг сонгосонд байна.", "$120$ pupils are not few. The problem is who was chosen.")), (pct, "wrong-reason"), (none, "biased")],
          [(("түүвэр санамсаргүй биш", "the sample is not random"), "wrong-reason", ("Сурагчдыг санамсаргүй сонгосон гэж өгсөн.", "The problem says that the pupils were chosen at random.")), (pct, "wrong-reason"), (none, "wrong-reason", ("$5$ сурагчаас яг хувь гаргаж болохгүй.", "An exact percent cannot come from $5$ pupils."))]][i]
    why = [("Хураамжид дургүй хүмүүс илүү их утасддаг. Түүврийн хэмжээ энэ хазайлтыг засахгүй.", "People who dislike the toll are more likely to call. The size of the sample does not repair this bias."),
           ("Бусад ангийн сурагчид түүвэрт орох боломжгүй байсан.", "Pupils of other grades had no chance of being in the sample."),
           ("Таван сурагчийн нэг нь өөрөөр хариулахад л хувь $20$ нэгжээр өөрчлөгдөнө. Илүү том санамсаргүй түүвэр хэрэгтэй.", "If just one of the five pupils answered differently, the percent would change by $20$. A bigger random sample is needed.")][i]
    return P(*st, a[i], wr, why, ("Хэнээс, хэдэн хүнээс, хэрхэн асуусныг хараарай.", "Look at who was asked, how many and how."), None)


@G.kind("find-the-mistake", 2, [((6, 0, 9, 5, 10),), ((8, 12, 0, 4, 16),), ((3, 0, 7, 0, 10),)])
def _(xs):
    v, k = mean(xs), sum(1 for x in xs if x)
    w = Q(sum(xs), k)
    shown = f"${sum(xs)} \\div {k} = {n_(w)}$"
    return P(f"Дэлгүүр таван өдөр {lst(xs)} дугуй зарав. Марал нэг өдрийн дунджийг {shown} гэж бодов. Алдааг засаж, зөв дунджийг олоорой.", f"A shop sold {lst(xs)} bicycles on five days. Maral finds the mean for a day as {shown}. Correct the mistake and find the mean.",
             m(v), [(m(w), "divided-wrong", ("Юу ч зараагүй өдөр ч бас нэг өдөр.", "A day with no sales is still a day.")), *ws((sum(xs), "not-divided"), (med(xs), "median-for-mean"), (v + 1, "arith"), (max(xs), "biggest"))],
             (f"$0$ ч бас утга. Нийт таван өдөр байна: ${sum(xs)} \\div 5 = {n_(v)}$.", f"$0$ is a value too. There are five days: ${sum(xs)} \\div 5 = {n_(v)}$."),
             ("Нийт хэдэн өдөр байсан бэ?", "How many days were there?"), [eq(f"{add(xs)}/5", v)])


# --- H ---------------------------------------------------------------------
H = Part("H", 3, ("Хоёр бүлгийг харьцуулах", "Comparing two groups"),
         ("Дунджийн зөрүүг дундаж абсолют хазайлттай харьцуулж, ялгаа хэр тод болохыг хэлнэ.", "Compare the difference of the means with the mean absolute deviation to say how clear the difference is."),
         ("Хоёр популяцийг төв ба тархалтаар нь харьцуулах.", "Compare two populations by centre and spread."),
         ("Дунджийн зөрүүг хазайлтад хуваана. Хариу их байх тусам ялгаа тод.", "Divide the difference of the means by the deviation. The bigger the answer, the clearer the difference."))


@H.kind("direct", 2, [(62, 50, 4, 0), (171, 156, 6, 1), (48, 27, 7, 2)])
def _(a, b, d, i):
    v = Q(a - b, d)
    st = [(f"Хоёр ангийн дундаж оноо ${a}$ ба ${b}$. Хоёр ангийн дундаж абсолют хазайлт тус бүр ${d}$.", f"The mean scores of two classes are ${a}$ and ${b}$. Each class has a mean absolute deviation of ${d}$."), (f"Волейбол ба гимнастикийн багийн дундаж өндөр ${a}$ ба ${b}$ сантиметр. Хоёр багийн дундаж абсолют хазайлт тус бүр ${d}$ сантиметр.", f"The mean heights of a volleyball team and a gymnastics team are ${a}$ and ${b}$ centimetres. Each team has a mean absolute deviation of ${d}$ centimetres."), (f"Хонины ба ямааны дундаж жин ${a}$ ба ${b}$ килограмм. Хоёр сүргийн дундаж абсолют хазайлт тус бүр ${d}$ килограмм.", f"The mean weights of the sheep and the goats of a herder are ${a}$ and ${b}$ kilograms. Each herd has a mean absolute deviation of ${d}$ kilograms.")][i]
    return P(st[0] + " Дунджийн зөрүү хазайлтаас хэд дахин их вэ?", st[1] + " How many times as big as the deviation is the difference of the means?",
             m(v), ws((a - b, "one-step-short", ("Энэ нь дунджийн зөрүү. Хазайлтад хуваагаарай.", "That is the difference of the means. Divide it by the deviation.")), (a - b - d, "arith", ("Хасах биш, хуваана.", "Divide, do not subtract.")), (Q(a - b, 2 * d), "arith", ("Нэг бүлгийн хазайлтад л хуваана.", "Divide by the deviation of one group only.")), ((a - b) * d, "arith", ("Үржүүлэх биш, хуваана.", "Divide, do not multiply."))),
             (f"${a} - {b} = {a - b}$, ${a - b} \\div {d} = {n_(v)}$.",) * 2, ("Эхлээд дунджийн зөрүүг олоорой.", "Find the difference of the means first."), [eq(f"({a}-{b})/{d}", v)])


@H.kind("multi-step", 3, [((4, 6, 8, 10, 12), (10, 12, 14, 16, 18)), ((12, 13, 15, 17, 18), (3, 4, 6, 8, 9)), ((20, 25, 25, 25, 30), (26, 31, 31, 31, 36))])
def _(a, b):
    d, gap = mad(a), abs(mean(a) - mean(b))
    v = gap / d
    assert mad(a) == mad(b)
    return P(f"$A$ бүлгийн оноо: {lst(a)}. $B$ бүлгийн оноо: {lst(b)}. Хоёр бүлгийн дундаж абсолют хазайлт тэнцүү. Дунджийн зөрүү энэ хазайлтаас хэд дахин их вэ?", f"The scores of group $A$ are {lst(a)}. The scores of group $B$ are {lst(b)}. Both groups have the same mean absolute deviation. How many times as big as this deviation is the difference of the means?",
             m(v), ws((gap, "one-step-short", ("Энэ нь дунджийн зөрүү.", "That is the difference of the means.")), (d, "one-step-short", ("Энэ нь дундаж абсолют хазайлт.", "That is the mean absolute deviation.")), (gap - d, "arith", ("Хасах биш, хуваана.", "Divide, do not subtract.")), (Q(gap, max(a) - min(a)), "range-for-mad", ("Далайцад хуваажээ.", "It was divided by the range.")), (v + 1, "arith")),
             (f"Дунджууд ${n_(mean(a))}$, ${n_(mean(b))}$, зөрүү ${n_(gap)}$. Хазайлт ${n_(d)}$. ${n_(gap)} \\div {n_(d)} = {n_(v)}$.", f"The means are ${n_(mean(a))}$, ${n_(mean(b))}$ and the difference is ${n_(gap)}$. The deviation is ${n_(d)}$. ${n_(gap)} \\div {n_(d)} = {n_(v)}$."),
             ("Дундаж, хазайлт хоёрыг дэс дараалан олоорой.", "Find the means, then the deviation."), [eq(madx(a), d), eq(madx(b), d), eq(f"Abs({add(a)}-{add(b)})/5/({d})", v)])


@H.kind("compare", 3, [((55, 59, 2), (55, 70, 20)), ((30, 42, 8), (64, 70, 2)), ((18, 21, 1), (40, 50, 5))])
def _(p, q):
    r = [Q(b - a, d) for a, b, d in (p, q)]
    k = 0 if r[0] > r[1] else 1
    nm = [("I хос", "pair I"), ("II хос", "pair II")]
    o = lambda j, v: (f"{nm[j][0]}, ${n_(v)}$ дахин", f"{nm[j][1]}, ${n_(v)}$ times")
    t = lambda h: table(h, [["I", f"${p[0]}$, ${p[1]}$", f"${p[2]}$"], ["II", f"${q[0]}$, ${q[1]}$", f"${q[2]}$"]])
    return P("Хос бүрд хоёр бүлгийн дундаж ба тэдний ижил дундаж абсолют хазайлтыг өгөв. Аль хосын хоёр бүлэг илүү тод ялгаатай вэ? Дунджийн зөрүү хазайлтаас хэд дахин их болохыг хамт бичээрэй." + t(["Хос", "Хоёр дундаж", "Хазайлт"]),
             "For each pair the table gives the means of two groups and the mean absolute deviation, which is the same in both groups. In which pair are the groups more clearly different? Write how many times as big as the deviation the difference of the means is." + t(["Pair", "Two means", "Deviation"]),
             o(k, r[k]), [(o(1 - k, r[1 - k]), "wrong-choice", ("Зөрүү том мэт боловч хазайлттай харьцуулахад бага.", "The difference may look big, but it is smaller compared with the deviation.")), (o(1 - k, r[k]), "other-group", ("Энэ утга нөгөө хосынх.", "This value belongs to the other pair.")), (o(k, r[1 - k]), "other-group", ("Энэ утга нөгөө хосынх.", "This value belongs to the other pair.")), (o(k, (p, q)[k][1] - (p, q)[k][0]), "one-step-short")],
             (f"I: ${p[1] - p[0]} \\div {p[2]} = {n_(r[0])}$. II: ${q[1] - q[0]} \\div {q[2]} = {n_(r[1])}$.",) * 2, ("Хос бүрд дунджийн зөрүүг хазайлтад хуваагаарай.", "For each pair divide the difference of the means by the deviation."), [eq(f"({p[1]}-{p[0]})/{p[2]}", r[0]), eq(f"({q[1]}-{q[0]})/{q[2]}", r[1]), f"{r[k]} > {r[1 - k]}"])


@H.kind("compare", 3, [(600, 40, 12, 900, 50, 8), (500, 25, 9, 800, 40, 11), (1200, 60, 14, 700, 50, 24)])
def _(N1, n1, k1, N2, n2, k2):
    a, b = Q(N1 * k1, n1), Q(N2 * k2, n2)
    best, w, v = ("A", "B", a - b) if a > b else ("B", "A", b - a)
    o = lambda s, x: (f"${s}$, {W(x, 'ins')}", f"${s}$, by ${n_(x)}$")
    return P(f"$A$ сургууль ${N1}$ сурагчтай, санамсаргүй сонгосон ${n1}$ сурагчийн ${k1}$ нь хөгжим тоглодог. $B$ сургууль ${N2}$ сурагчтай, санамсаргүй сонгосон ${n2}$ сурагчийн ${k2}$ нь хөгжим тоглодог. Аль сургуульд хөгжим тоглодог сурагч олон, ойролцоогоор хэдээр олон бэ?",
             f"School $A$ has ${N1}$ pupils, and ${k1}$ of ${n1}$ chosen at random play an instrument. School $B$ has ${N2}$ pupils, and ${k2}$ of ${n2}$ chosen at random play an instrument. Which school has more pupils who play, and by about how many?",
             o(best, v), [(o(w, v), "wrong-choice", ("Зөрүү зөв. Аль сургуулийн үнэлгээ их болохыг дахин хараарай.", "The difference is right. Look again at which school has the greater estimate.")), (o("A" if k1 > k2 else "B", abs(k1 - k2)), "not-scaled"), (o(w, abs(N1 - N2)), "wrong-base", ("Сургуулийн хэмжээг л харьцуулжээ.", "Only the sizes of the schools were compared.")), (o(best, max(a, b)), "one-step-short", ("Энэ нь зөрүү биш, нэг сургуулийн үнэлгээ.", "That is the estimate for one school, not the difference."))],
             (f"$A$: $\\frac{{{k1}}}{{{n1}}} \\cdot {N1} = {n_(a)}$. $B$: $\\frac{{{k2}}}{{{n2}}} \\cdot {N2} = {n_(b)}$. Зөрүү ${n_(v)}$.", f"$A$: $\\frac{{{k1}}}{{{n1}}} \\cdot {N1} = {n_(a)}$. $B$: $\\frac{{{k2}}}{{{n2}}} \\cdot {N2} = {n_(b)}$. The difference is ${n_(v)}$."),
             ("Сургууль бүрийн үнэлгээг тусад нь олоорой.", "Find the estimate for each school separately."), [eq(f"Abs({k1}/{n1}*{N1}-{k2}/{n2}*{N2})", v)])


@H.kind("figure", 3, [((6, 9, 8, 12, 10), (4, 5, 9, 6, 6)), ((3, 7, 5, 6, 4), (8, 9, 7, 12, 9)), ((10, 8, 11, 7, 14), (5, 9, 6, 8, 7))])
def _(a, b):
    v = abs(mean(a) - mean(b))
    days = (("Да", "Мя", "Лх", "Пү", "Ба"), ("Mon", "Tue", "Wed", "Thu", "Fri"))
    nm = (("Бат", "Сараа"), ("Bat", "Saraa"))
    fig = tuple({"mode": "lineGraph", "lineGraph": {"points": [{"label": d, "value": x} for d, x in zip(days[k], a)], "step": 2, "unit": ("хуудас", "pages")[k], "seriesLabel": nm[k][0], "series": [{"label": nm[k][1], "values": list(b)}]}} for k in (0, 1))
    return P("Бат, Сараа хоёрын таван өдөр уншсан хуудасны тоог графикт үзүүлэв. Тэдний өдөрт дунджаар уншсан хуудасны зөрүүг олоорой.", "The graph shows how many pages Bat and Saraa read on five days. Find the difference between their mean numbers of pages a day.",
             m(v), ws((abs(sum(a) - sum(b)), "not-divided"), (mean(a), "one-step-short", ("Энэ нь Батын дундаж.", "That is Bat's mean.")), (mean(b), "one-step-short", ("Энэ нь Сараагийн дундаж.", "That is Saraa's mean.")), (abs(max(a) - max(b)), "wrong-choice", ("Хамгийн их утгуудыг харьцуулжээ.", "The greatest values were compared."))),
             (f"Бат: ${sum(a)} \\div 5 = {n_(mean(a))}$. Сараа: ${sum(b)} \\div 5 = {n_(mean(b))}$. Зөрүү ${n_(v)}$.", f"Bat: ${sum(a)} \\div 5 = {n_(mean(a))}$. Saraa: ${sum(b)} \\div 5 = {n_(mean(b))}$. The difference is ${n_(v)}$."),
             ("Хүн тус бүрийн таван утгыг графикаас уншаарай.", "Read the five values for each person from the graph."), [eq(f"Abs({add(a)}-{add(b)})/5", v)], fig=fig)


# --- Challenge -------------------------------------------------------------
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг нэгтгэнэ.", "These combine several ideas."),
         ("Дундаж, медиан, хазайлтын утгаас буцааж бодох.", "Reason backwards from a mean, a median or a deviation."),
         ("Нийлбэрээс эхэлж, мэдэгдэж буй нөхцөл бүрийг бичнэ.", "Start from the total and write down every condition you know."))


@X.kind("multi-step", 3, [(10, 9), (12, 8), (9, 6)])
def _(a, d):
    v = 5 * a - (1 + 2 + d + d + 1)
    return P(f"Таван өөр натурал тооны дундаж ${a}$, медиан ${d}$. Хамгийн их тоо нь ихдээ хэд байж болох вэ?", f"Five different positive whole numbers have mean ${a}$ and median ${d}$. What is the greatest possible value of the largest number?",
             m(v), ws((5 * a - (1 + 1 + d + d), "wrong-choice", ("Тоонууд бүгд өөр байх ёстой.", "The numbers must all be different.")), (5 * a - (3 + d), "one-step-short", ("Дөрөвдүгээр тоог хасаагүй байна.", "The fourth number was not subtracted.")), (v - 1, "arith"), (5 * a - (0 + 1 + d + d + 1), "wrong-choice", ("$0$ натурал тоо биш.", "$0$ is not a positive number."))),
             (f"Нийлбэр ${5 * a}$. Бусад тоог хамгийн бага авна: $1$, $2$, ${d}$, ${d + 1}$. ${5 * a} - (1 + 2 + {d} + {d + 1}) = {v}$.", f"The total is ${5 * a}$. Make the others as small as possible: $1$, $2$, ${d}$, ${d + 1}$. ${5 * a} - (1 + 2 + {d} + {d + 1}) = {v}$."),
             ("Бусад дөрвөн тоо аль болох бага байх хэрэгтэй.", "The other four numbers should be as small as possible."), [eq(f"(1+2+{d}+({d}+1)+{v})/5", a), f"{v} > {d + 1}"])


@X.kind("reverse", 3, [(20, 4), (15, 2), (50, 6)])
def _(a, d):
    v = a + Q(5 * d, 2)
    return P(f"Таван тооны дундаж ${a}$, дундаж абсолют хазайлт ${d}$. Тэдний зөвхөн нэг нь дунджаас их. Тэр тоог олоорой.", f"Five numbers have mean ${a}$ and mean absolute deviation ${d}$. Only one of them is greater than the mean. Find that number.",
             m(v), ws((a + 5 * d, "one-step-short", ("Дунджаас бага талын зайг тооцоогүй байна.", "The distances below the mean were left out.")), (a + d, "wrong-choice", ("Хазайлт бол дундаж зай, энэ тооны зай биш.", "The deviation is a mean distance, not the distance of this number.")), (Q(5 * d, 2), "one-step-short", ("Энэ нь дундаж хүртэлх зай.", "That is the distance from the mean.")), (a - Q(5 * d, 2), "swapped", ("Тэр тоо дунджаас их.", "The number is greater than the mean."))),
             (f"Зайнуудын нийлбэр $5 \\cdot {d} = {5 * d}$. Дунджаас их талын зай бага талын зайнуудын нийлбэртэй тэнцүү: ${5 * d} \\div 2 = {n_(Q(5 * d, 2))}$. ${a} + {n_(Q(5 * d, 2))} = {n_(v)}$.", f"The distances add up to $5 \\cdot {d} = {5 * d}$. The distances above and below the mean are equal, so the part above is ${5 * d} \\div 2 = {n_(Q(5 * d, 2))}$. ${a} + {n_(Q(5 * d, 2))} = {n_(v)}$."),
             ("Дунджаас их талын зай, бага талын зайнуудын нийлбэрийг харьцуулаарай.", "Compare the total distance above the mean with the total distance below it."), [eq(f"(({v}-{a})+4*Abs(({5 * a}-{v})/4-{a}))/5", d)])


@X.kind("modelling", 3, [(400, 60, 20, 15, 80, 20), (500, 40, 50, 30, 25, 5), (600, 50, 20, 12, 60, 15)])
def _(N, g, n1, k1, n2, k2):
    G1 = Q(N * g, 100)
    B1 = N - G1
    v = G1 * k1 / n1 + B1 * k2 / n2
    raw = Q(N * (k1 + k2), n1 + n2)
    return P(f"Сургуулийн ${N}$ сурагчийн ${g}\\%$ нь охид. Санамсаргүй сонгосон ${n1}$ охины ${k1}$ нь, ${n2}$ хөвгүүний ${k2}$ нь дуулах дуртай. Түүвэр дэх охид, хөвгүүдийн харьцаа сургуулийнхаас өөр байгааг тооцож, сургуулийн хэдэн сурагч дуулах дуртайг үнэлээрэй.",
             f"${g}\\%$ of the ${N}$ pupils of a school are girls. ${k1}$ of ${n1}$ girls and ${k2}$ of ${n2}$ boys chosen at random like singing. The ratio of girls to boys in the sample is not the same as in the school. Allow for this and estimate how many pupils in the school like singing.",
             m(v), ws((raw if raw.q == 1 else Q(round(raw)), "biased", ("Хоёр бүлгийг шууд нийлүүлжээ. Түүвэрт нэг бүлэг хэт олон байна.", "The two groups were simply put together. One of them is too big in the sample.")), (G1 * k1 / n1, "one-step-short", ("Энэ нь зөвхөн охид.", "That is the girls only.")), (B1 * k2 / n2, "one-step-short", ("Энэ нь зөвхөн хөвгүүд.", "That is the boys only.")), (k1 + k2, "not-scaled")),
             (f"Охид ${n_(G1)}$: $\\frac{{{k1}}}{{{n1}}} \\cdot {n_(G1)} = {n_(G1 * k1 / n1)}$. Хөвгүүд ${n_(B1)}$: $\\frac{{{k2}}}{{{n2}}} \\cdot {n_(B1)} = {n_(B1 * k2 / n2)}$. Нийт ${n_(v)}$.", f"Girls, ${n_(G1)}$: $\\frac{{{k1}}}{{{n1}}} \\cdot {n_(G1)} = {n_(G1 * k1 / n1)}$. Boys, ${n_(B1)}$: $\\frac{{{k2}}}{{{n2}}} \\cdot {n_(B1)} = {n_(B1 * k2 / n2)}$. In all ${n_(v)}$."),
             ("Охид ба хөвгүүдийг тусад нь үнэлээрэй.", "Estimate the girls and the boys separately."), [eq(f"{N}*{g}/100*{k1}/{n1}+{N}*(100-{g})/100*{k2}/{n2}", v)])


PARTS = [A, B, C, D, E, G_, G, H, X]
