# -*- coding: utf-8 -*-
"""Probability and Statistics · Sampling, studies and inference.

Skill: ask first how the data were obtained, then work out how far a random
sample may fall from the truth and judge a claim by that distance.
What goes wrong: a big biased sample trusted, bias expected to shrink with n,
the spread thought to halve when n doubles, the margin worked out from the
population, two overlapping intervals called a lead, counts compared where
the groups differ in size, the sample share put where the claim belongs.
Can do it: finds the size and direction of a bias, designs a fair comparison,
passes between p, n, spread, margin and z in every direction, and says
whether a claim is consistent, strained or incompatible with a sample.

Grade 7 sampling and the SAT and IB banks already scale samples up, read
given margins and name study types; here those are only steps. Every answer
is proved a second way: by listing all samples or assignments, or by exact sums.
"""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb, gcd, isqrt

from bank_kit import WHY, P, Part, Q, W, big, boxplots, circle, dec, geo_fig, plane, polygon, rat, note, table
from chart_kit import bell, dotplot, slots, table_round, tree

UNIT, PREFIX = "inference-and-studies", "pst-in"
TITLE = ("Түүвэрлэлт, судалгаа ба дүгнэлт", "Sampling, Studies & Inference")
BLURB = ("Санамсаргүй түүвэр, хазайлтын чиглэл ба хэмжээ, туршилт зохиох, түүврийн хэлбэлзэл, алдааны хязгаар, мэдэгдлийг өгөгдлөөр шүүх.",
         "Random samples, the direction and size of bias, designing experiments, sampling variability, the margin of error and judging claims with data.")
MASTERY = {
    "skill": ("Өгөгдлийг хэрхэн олж авсныг шалгаж, түүврийн хэлбэлзлийг тооцоолж, мэдэгдэл түүвэртэй нийцэж байгаа эсэхийг дүгнэнэ.",
              "Check how the data were obtained, work out the sampling variability, and judge whether a claim agrees with a sample."),
    "mistakes": [
        ("Том түүвэр хазайлтыг засна гэж бодох.", "Thinking that a large sample repairs bias."),
        ("$n$ хоёр дахин өсөхөд хэлбэлзэл хоёр дахин багасна гэж бодох.", "Thinking that doubling $n$ halves the variability."),
        ("Алдааны хязгаарыг түүврийн биш, популяцийн хэмжээгээр бодох.", "Working out the margin of error from the population size and not from the sample size."),
        ("Хоёр муж давхцаж байхад тэргүүлэгч бий гэж үзэх.", "Calling a lead real when the two ranges overlap."),
        ("Хэмжээ нь өөр бүлгүүдийг хувиар биш, тоогоор жиших.", "Comparing groups of different sizes by counts and not by percents."),
    ],
    "canDo": ("Хазайлтын хэмжээг тооцож, шударга туршилт зохиож, $p$, $n$, стандарт хазайлт, $z$ утгын аль нэгийг бусдаар нь олж, тохируулсан дүгнэлт хийнэ.",
              "Work out the size of a bias, design a fair experiment, find any one of $p$, $n$, the standard deviation and $z$ from the others, and give a measured verdict."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the calculation. Check it again."),
    "sign": ("Тэмдэг эсрэгээр гарчээ. Түүврийн утгаас мэдэгдлийн утгыг хасна.", "The sign is the wrong way round. Subtract the claimed value from the value in the sample."),
    "no-root": ("Квадрат язгуур аваагүй байна.", "The square root was not taken."),
    "count-spread": ("Энэ нь ширхгийн тооны стандарт хазайлт $\\sqrt{np(1-p)}$. Хувийг асуусан.", "That is the standard deviation $\\sqrt{np(1-p)}$ of the count. The question is about the percent."),
    "linear": ("Хэлбэлзэл $\\frac{1}{n}$-ээр биш, $\\frac{1}{\\sqrt{n}}$-ээр өөрчлөгдөнө.", "The variability changes like $\\frac{1}{\\sqrt{n}}$, not like $\\frac{1}{n}$."),
    "wrong-end": ("Энэ нь мужийн нөгөө зах.", "That is the other end of the range."),
    "no-margin": ("Энэ нь үнэлгээ өөрөө. Алдааны хязгаарыг тооцоогүй байна.", "That is the estimate itself. The margin of error was left out."),
    "complement": ("Энэ нь эсрэг үзэгдлийн магадлал.", "That is the probability of the opposite event."),
    "swapped": ("Хоёр утгын байрыг сольжээ.", "The two values have changed places."),
    "one-missing": ("Нэгийг нь орхижээ. Бүгдийг нь шалгаарай.", "One is missing. Check them all."),
    "not-this": ("Энэ нь нөхцөлийг хангахгүй. Нэг бүрийг нь тооцож шалгаарай.", "That one does not meet the condition. Work each one out."),
    "order": ("Дараалал буруу байна. Гурван стандарт хазайлтыг бодоод жишээрэй.", "The order is wrong. Work out the three standard deviations and compare them."),
    "by-n": ("Зөвхөн $n$-ийг харжээ. $p$ ч бас нөлөөлнө.", "Only $n$ was looked at. $p$ matters as well."),
    "other-bias": ("Энэ судалгаанд өөр төрлийн хазайлт давамгайлна.", "Another kind of bias dominates in that survey."),
    "verdict": ("Түүврийн утга мэдэгдлээс хэдэн стандарт хазайлтын зайд байгааг дахин хэмжээрэй.", "Measure again how many standard deviations the sample is from the claim."),
    "groups": ("Яг юуг тоолохыг асуултаас дахин уншаарай.", "Read again what is being counted."),
    "word": ("Нэг жишээ, нэг эсрэг жишээ хайж үзээрэй.", "Look for one example and one counterexample."),
})
FR = (" Хураасан энгийн бутархайгаар бичээрэй.", " Write a fraction in lowest terms.")
DC = (" Аравтын бутархайгаар бичээрэй.", " Write a decimal.")
QUICK = (" Алдааны хязгаарыг $\\frac{1}{\\sqrt{n}}$ гэж авна.", " Take the margin of error as $\\frac{1}{\\sqrt{n}}$.")
RULE = (" Хэвийн тархалтын $68\\%$ нь дунджаас $1\\sigma$, $95\\%$ нь $2\\sigma$, $99.7\\%$ нь $3\\sigma$ зайн дотор байдаг.",
        " In a normal distribution $68\\%$ lies within $1\\sigma$ of the mean, $95\\%$ within $2\\sigma$ and $99.7\\%$ within $3\\sigma$.")
SCALE = (" Дүгнэлт: $|z| < 2$ бол нийцтэй, $2 \\le |z| \\le 3$ бол эргэлзээтэй, $|z| > 3$ бол нийцгүй.",
         " Verdict: consistent if $|z| < 2$, strained if $2 \\le |z| \\le 3$, incompatible if $|z| > 3$.")


# --- helpers ----------------------------------------------------------------
def nm(v):
    """A number for use inside maths: whole, terminating decimal, or a fraction."""
    v = Q(v)
    if v.q == 1:
        return big(v)
    q = v.q
    for f in (2, 5):
        while q % f == 0:
            q //= f
    return dec(v) if q == 1 else rat(v)


def m(v):
    return f"${nm(v)}$"


def f_(v):
    return f"${rat(v)}$"


def pc(v):
    return f"${nm(v)}\\%$"


def ws(*pairs, f=m):
    return [(f(p[0]), *p[1:]) for p in pairs]


def s_(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def eq(a, v):
    return f"Eq({a}, {s_(v)})"


def H(p):
    """Percent -> exact fraction."""
    return Q(p) / 100


def root(v):
    v = Q(v)
    r = Q(isqrt(v.p), isqrt(v.q))
    assert r * r == v, ("not a square", v)
    return r


def sd(p, n):
    """Exact standard deviation of a sample proportion."""
    return root(Q(p) * (1 - Q(p)) / n)


def var_by_sum(p, n):
    """The same variance from the whole binomial distribution, with Fractions: the second way."""
    p = Fr(int(Q(p).p), int(Q(p).q))
    ps = [comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
    mu = sum(Fr(k, n) * w for k, w in enumerate(ps))
    assert mu == p
    return sum((Fr(k, n) - mu) ** 2 * w for k, w in enumerate(ps))


def sdc(p, n):
    v = sd(p, n)
    if n <= 100:
        w = var_by_sum(p, n)
        assert Q(w.numerator, w.denominator) == v * v
    return v


def sde(p, n):
    return f"sqrt({s_(p)}*(1-{s_(p)})/{n})"


def quick(n):
    """The quick margin of error in percentage points."""
    return 100 / root(n)


def ls(xs):
    return "$" + ",\\ ".join(str(x) for x in xs) + "$"


def pr(a, b, f=nm):
    return f"$({f(a)},\\ {f(b)})$"


def two(f):
    return f(0), f(1)


def pts(v, w="points"):
    """1 point, 2 points."""
    return w[:-1] if Q(v) == 1 else w


def th(n):
    return {1: "st", 2: "nd", 3: "rd"}.get(n % 10 if n not in (11, 12, 13) else 0, "th")


def nth(n, w="дахь"):
    """дахь or дэх, дугаар or дүгээр: vowel harmony with the last digit."""
    front = str(n)[-1] in "149"
    return {"дахь": "дэх", "дугаар": "дүгээр"}[w] if front else w


NUM = ("№", "No.")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Популяциас түүвэр авах", "Taking a sample from a population"),
         ("Популяцийн (эх олонлогийн) тухай найдвартай дүгнэлтийг санамсаргүй механизмаар авсан түүврээс л хийнэ.", "Only a sample drawn by a random mechanism supports a reliable conclusion about the population."),
         ("Энгийн санамсаргүй, давхаргат, систематик түүврийн бүтцийг тооцох.", "Work out what simple random, stratified and systematic samples look like."),
         ("Давхаргат түүвэрт бүлэг бүрээс ижил хэсгийг, систематик түүвэрт жагсаалтаас $k$ дахь бүрийг авна.", "A stratified sample takes the same fraction of every group. A systematic sample takes every $k$-th item of a list."))


@A.kind("reverse", 1, [((300, 450, 210), 15, 2), ((160, 240, 280), 8, 0), ((125, 350, 200), 25, 1)])
def _(N, k, i):
    n = [x // k for x in N]
    assert all(x % k == 0 for x in N) and all(Q(a, sum(n)) == Q(b, sum(N)) for a, b in zip(n, N))
    j = (i + 1) % 3
    o = [t for t in range(3) if t != i]
    t = lambda h: table(h, [[f"${10 + r}$", "?" if r == i else f"${N[r]}$", f"${n[r]}$"] for r in range(3)])
    return P("Сургуулиас давхаргат түүвэр авчээ: анги бүрээс авсан сурагчийн тоо тухайн ангийн хэмжээтэй пропорционал. Хүснэгтэд «?» тавьсан ангид бүгд хэдэн сурагч байдаг вэ?" + t(["Анги", "Бүх сурагч", "Түүвэрт"]),
             "A stratified sample was taken in a school: the number from each grade is proportional to the size of the grade. How many pupils are there in the grade marked “?”?" + t(["Grade", "All pupils", "In the sample"]),
             m(N[i]), ws((N[j] + n[i] - n[j], "arith", ("Түүврийн зөрүүг нэмжээ. Энд зөрүү биш, харьцаа хэвээр байдаг.", "The difference in the sample was added. Here it is the ratio that stays, not the difference.")),
                         (Q(N[o[0]] + N[o[1]], 2), "arith", ("Энэ нь нөгөө хоёр ангийн дундаж. Түүвэрт орсон тоог нь ашиглаагүй байна.", "That is the mean of the other two grades. The number in the sample was not used.")),
                         (sum(n) * k - N[j], "arith", ("Энэ нь хоёр ангийн нийлбэр. Нэг ангийг асуусан.", "That is two grades together. The question asks for one.")), (n[i] * (k + 1), "arith")),
             (f"Мэдэгдэж байгаа ангид ${N[j]} \\div {n[j]} = {k}$, өөрөөр хэлбэл ${k}$ сурагч тутмаас нэгийг авчээ. ${n[i]} \\cdot {k} = {N[i]}$.", f"In a grade that is known, ${N[j]} \\div {n[j]} = {k}$, so one pupil in every ${k}$ was taken. ${n[i]} \\cdot {k} = {N[i]}$."),
             ("Мэдэгдэж байгаа ангид хэдэн сурагч тутмаас нэгийг авсан бэ?", "In a grade that is known, one pupil out of how many was taken?"), [eq(f"{n[i]}*Rational({N[j]},{n[j]})", N[i]), eq(f"{n[i]}*Rational({N[o[0]]},{n[o[0]]})", N[i])])


@A.kind("figure", 2, [(8, 12), (10, 15), (12, 8)])
def _(c, k):
    seen = {(k * t - 1) % c + 1 for t in range(1, 5 * c)}
    ans, g = c - len(seen), gcd(c, k)
    assert len(seen) == c // g
    s = ", ".join(f"${x}$" for x in sorted(seen))
    return P(f"Шил дүүргэдэг машин зурагт үзүүлсэн ${c}$ хошуутай. Хошуунууд дугаарынхаа дарааллаар ажиллаж, {W(c, 'gen')} дараа дахин $1$ дүгээр хошуу ажиллана. Чанар шалгагч ${k}$ {nth(k)} шил бүрийг буюу ${k}$, ${2*k}$, ${3*k}$, … дугаартай шилийг шалгадаг. Хэдэн хошууны шил хэзээ ч шалгагдахгүй вэ?",
             f"A bottling machine has the ${c}$ nozzles shown in the figure. They work in the order of their numbers, and after ${c}$ comes nozzle $1$ again. An inspector checks every ${k}${th(k)} bottle, that is, bottles ${k}$, ${2*k}$, ${3*k}$, …. How many nozzles never have a bottle checked?",
             m(ans), ws((0, "groups", ("Систематик түүвэр машины мөчлөгтэй таарч, зарим хошууг огт үзэхгүй.", "The systematic sample falls in step with the cycle of the machine and misses some nozzles completely.")),
                        (len(seen), "groups", ("Энэ нь шалгагддаг хошууны тоо.", "That is the number of nozzles that are checked.")),
                        (c - 1, "groups", ("Нэгээс олон хошуу шалгагдана. Дараагийн шалгах шилийг бичиж үзээрэй.", "More than one nozzle is checked. Write down the next bottles that are checked.")), (g, "arith")),
             (f"Шалгасан шилийг дүүргэсэн хошууны дугаар: {s}, дараа нь давтагдана. ${c} - {len(seen)} = {ans}$ хошуу хэзээ ч шалгагдахгүй.", f"The nozzles of the checked bottles are {s}, and then they repeat. So ${c} - {len(seen)} = {ans}$ nozzles are never checked."),
             (f"${k}$, ${2*k}$, ${3*k}$ дугаартай шилийг аль хошуу дүүргэснийг олоорой.", f"Find the nozzle that filled bottles ${k}$, ${2*k}$ and ${3*k}$."), [eq(f"{c}-{c}/gcd({c},{k})", ans)], fig=table_round([str(i + 1) for i in range(c)]))


@A.kind("multi-step", 3, [(6, 3, 3), (8, 4, 3), (6, 4, 5)])
def _(g, b, n):
    x, y = Q(n * g, g + b), Q(n * b, g + b)
    assert x.q == y.q == 1
    al = list(combinations(range(g + b), n))
    v = Q(sum(1 for c in al if sum(1 for t in c if t < g) == x), len(al))
    assert v == Q(comb(g, x) * comb(b, y), comb(g + b, n))
    p = Q(g, g + b)
    return P(f"Дугуйланд ${g}$ охин, ${b}$ хүү бий. Давхаргат түүвэр авбал {W(n, 'gen')} яг ${x}$ нь охин байна. Оронд нь ${g+b}$ сурагчаас ${n}$ сурагчийг энгийн санамсаргүй түүврээр авав. Энэ түүвэрт мөн яг ${x}$ охин орох магадлалыг олоорой.{FR[0]}",
             f"A club has ${g}$ girls and ${b}$ boys. In a stratified sample of ${n}$ exactly ${x}$ are girls. Instead, ${n}$ of the ${g+b}$ pupils are taken as a simple random sample. Find the probability that this sample also has exactly ${x}$ girls.{FR[1]}",
             f_(v), ws((1, "groups", ("Энгийн санамсаргүй түүвэр бүтцийг дунджаар л тусгана, яг тусгах нь баталгаагүй.", "A simple random sample mirrors the structure only on average, not for certain.")),
                       (comb(n, x) * p ** x * (1 - p) ** y, "arith", ("Ингэж бодвол нэг сурагч хоёр удаа орж болно. Түүврийг буцаалтгүй авна.", "That lets a pupil be taken twice. The sample is drawn without replacement.")),
                       (p, "groups", ("Энэ нь нэг сурагч охин байх магадлал.", "That is the probability that one pupil is a girl.")), (1 - v, "complement"), f=f_),
             (f"$\\frac{{C_{{{g}}}^{{{x}}} \\cdot C_{{{b}}}^{{{y}}}}}{{C_{{{g+b}}}^{{{n}}}}} = \\frac{{{comb(g,x)} \\cdot {comb(b,y)}}}{{{comb(g+b,n)}}} = {rat(v)}$.",) * 2,
             ("Энгийн санамсаргүй түүвэрт бүх бүлэг адил боломжтой. Тэдгээрийг тоолоорой.", "In a simple random sample every group is equally likely. Count the groups."), [eq(f"binomial({g},{x})*binomial({b},{y})/binomial({g+b},{n})", v)])


def desks(t, s):
    """t round tables with s seats, to scale."""
    import math
    pts, objs = {}, []
    for i in range(t):
        cx, cy = 4 * (i % 3), -3.8 * (i // 3)
        pts[f"o{i}"] = (cx, cy)
        objs.append(circle(f"o{i}", .85))
        for j in range(s):
            a = math.pi / 2 + 2 * math.pi * j / s
            pts[f"s{i}_{j}"] = (cx + 1.3 * math.cos(a), cy + 1.3 * math.sin(a))
            objs.append(circle(f"s{i}_{j}", .2, fill=True))
    f = geo_fig(pts, objs, height=110 if t <= 3 else 170)
    return f, f


@A.kind("compare", 3, [(6, 2), (5, 3), (3, 4)])
def _(t, s):
    N = t * s
    seat = {i: i // s for i in range(N)}
    v = sum(1 for c in combinations(range(N), s) if len({seat[i] for i in c}) > 1)
    al = comb(N, s)
    assert v == al - t
    return P(f"Ангийн ${t}$ ширээ бүрд ${s}$ сурагч суудаг. Багш нэг ширээг сугалаад, тэнд суусан ${s}$ сурагчийг түүвэр болгож авав. Сурагч бүрийн түүвэрт орох боломж тэнцүү ч энэ нь энгийн санамсаргүй түүвэр биш. Нийт ${N}$ сурагчаас ${s}$ сурагчтай бүлэг бүрдүүлэхэд хэдэн бүлэг нь түүвэр болох ямар ч боломжгүй вэ?",
             f"Each of the ${t}$ tables in a classroom seats ${s}$ pupils. The teacher draws one table by lot and takes the ${s}$ pupils at it as the sample. Every pupil has the same chance, but this is not a simple random sample. How many groups of ${s}$ out of the ${N}$ pupils have no chance at all of being the sample?",
             m(v), ws((0, "groups", ("Хүн бүрийн боломж тэнцүү ч бүлэг бүрийнх тэнцүү биш. Өөр ширээний хоёр сурагч хамт орж чадахгүй.", "Every pupil has the same chance, but not every group. Two pupils from different tables can never be in it together.")),
                      (al, "groups", ("Энэ нь бүх бүлгийн тоо. Түүвэр болж чадах бүлгүүдийг хасаарай.", "That is the number of all groups. Take away those that can be the sample.")),
                      (t, "groups", ("Энэ нь түүвэр болж чадах бүлгийн тоо.", "That is the number of groups that can be the sample.")), (al - 1, "arith")),
             (f"Бүх бүлэг $C_{{{N}}}^{{{s}}} = {al}$. Түүвэр болж чадах нь зөвхөн ${t}$ ширээ. ${al} - {t} = {v}$.", f"There are $C_{{{N}}}^{{{s}}} = {al}$ groups in all. Only the ${t}$ tables can be the sample. ${al} - {t} = {v}$."),
             (f"${s}$ сурагчтай бүх бүлгийн тоог олоод, сугалагдаж чадахыг нь хасаарай.", f"Find the number of all groups of ${s}$ and take away those that can be drawn."), [eq(f"binomial({N},{s})-{t}", v)], fig=desks(t, s))


@A.kind("figure", 2, [((3, 5, 2, 6, 4, 8, 1, 7, 5, 8, 3, 8), 2, 4), ((9, 8, 4, 7, 6, 10, 5, 6, 8, 7), 3, 5), ((9, 6, 7, 11, 5, 8, 10, 6, 9, 8, 7, 10), 1, 3)])
def _(xs, a, k):
    sm = list(xs)[a - 1::k]
    mu, mb = Q(sum(xs), len(xs)), Q(sum(sm), len(sm))
    d = mb - mu
    pl = lambda t: "+".join(map(str, t))
    pos = ", ".join(f"${i}$" for i in range(a, len(xs) + 1, k))
    return P(f"Зурагт дугуйлангийн ${len(xs)}$ гишүүний долоо хоногт дасгал хийдэг цагийг жагсаалтын дарааллаар бичжээ. Систематик түүврээр ${a}$ {nth(a)} гишүүнээс эхлэн ${k}$ {nth(k)} бүрийг авав. Түүврийн дунджаас популяцийн дунджийг хасахад хэд гарах вэ?",
             f"The figure gives the weekly hours of training of the ${len(xs)}$ members of a club, in the order of the list. A systematic sample starts at member ${a}$ and takes every ${k}${th(k)} member from there. What do you get when you subtract the population mean from the sample mean?",
             m(d), ws((-d, "sign", ("Хасах дараалал эсрэг байна.", "The subtraction is the wrong way round.")), (mb, "arith", ("Энэ нь түүврийн дундаж. Популяцийн дунджийг хасаагүй байна.", "That is the sample mean. The population mean was not subtracted.")), (mu, "arith", ("Энэ нь популяцийн дундаж.", "That is the population mean.")), (0, "arith", ("Түүврийн дундаж популяцийн дундажтай яг тэнцэх албагүй. Энэ бол түүврийн хэлбэлзэл.", "A sample mean need not equal the population mean. That is sampling variability."))),
             (f"Түүвэрт {pos} дугаартай гишүүн орно: $\\frac{{{' + '.join(map(str, sm))}}}{{{len(sm)}}} = {nm(mb)}$. Популяцийн дундаж $\\frac{{{sum(xs)}}}{{{len(xs)}}} = {nm(mu)}$. Ялгавар ${nm(d)}$.", f"The sample has members {pos}: $\\frac{{{' + '.join(map(str, sm))}}}{{{len(sm)}}} = {nm(mb)}$. The population mean is $\\frac{{{sum(xs)}}}{{{len(xs)}}} = {nm(mu)}$. The difference is ${nm(d)}$."),
             ("Түүвэрт орсон гишүүдийн дугаарыг эхлээд бичээрэй.", "First write the numbers of the members in the sample."), [eq(f"Rational({pl(sm)},{len(sm)})-Rational({pl(xs)},{len(xs)})", d)], fig=slots(list(map(str, xs))))


@A.kind("multi-step", 2, [((84, 126, 210), 0), ((80, 120, 280), 1), ((45, 75, 180), 2)])
def _(N, i):
    g = gcd(*N)
    v = sum(N) // g
    assert v == next(n for n in range(1, sum(N) + 1) if all(n * x % sum(N) == 0 for x in N))
    st = [("Компанид ${}$ жолооч, ${}$ борлуулагч, ${}$ үйлдвэрийн ажилтан бий.", "A company has ${}$ drivers, ${}$ sales staff and ${}$ factory workers."),
          ("Номын санд ${}$ толь бичиг, ${}$ сурах бичиг, ${}$ уран зохиолын ном бий.", "A library has ${}$ dictionaries, ${}$ textbooks and ${}$ novels."),
          ("Малчин ${}$ ямаа, ${}$ үхэр, ${}$ хоньтой.", "A herder has ${}$ goats, ${}$ cattle and ${}$ sheep.")][i]
    parts = " + ".join(str(x // g) for x in N)
    return P(st[0].format(*N) + " Бүлэг бүрээс авах тоо нь бүлгийн хэмжээтэй яг пропорционал байх давхаргат түүврийн хамгийн бага хэмжээг олоорой.", st[1].format(*N) + " Find the smallest size of a stratified sample in which the number from each group is exactly proportional to the size of the group.",
             m(v), ws((g, "arith", ("Энэ нь бүлгүүдийн хэмжээний хамгийн их ерөнхий хуваагч. Бүлэг бүрийг түүнд хуваагаарай.", "That is the greatest common divisor of the group sizes. Divide each group by it.")), (3, "arith", ("Бүлэг бүрээс нэгийг авбал пропорционал болохгүй, учир нь бүлгүүдийн хэмжээ өөр.", "One from each group is not proportional, because the groups differ in size.")), (2 * v, "arith", ("Энэ түүвэр пропорционал ч хамгийн бага нь биш.", "This sample is proportional, but it is not the smallest."))),
             (f"Хамгийн их ерөнхий хуваагч ${g}$. Бүлгүүдээс {ls([x // g for x in N])} нэгж авна: ${parts} = {v}$.", f"The greatest common divisor is ${g}$. The groups give {ls([x // g for x in N])}: ${parts} = {v}$."),
             ("Гурван тооны харьцааг хамгийн бага натурал тоогоор бичээрэй.", "Write the ratio of the three numbers with the smallest natural numbers."), [eq(f"({'+'.join(map(str, N))})/igcd({','.join(map(str, N))})", v)])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Хазайлтын төрөл, чиглэл, хэмжээ", "Bias: its kind, direction and size"),
         ("Хазайлт бол аргаас болж үр дүн үнэнээс нэг тийш тогтмол зөрөх явдал. Аль тийш, хэр их зөрснийг олоорой.", "Bias is a constant shift away from the truth caused by the method. Find which way it goes and how far."),
         ("Хазайлтын төрлийг таньж, үр дүнг хэдэн пунктээр өөрчилснийг тооцох.", "Recognise the kind of bias and work out by how many points it moves the result."),
         ("Хэн түүвэрт илүү олон орж, хэн орж чадахгүй байгааг эхлээд асууна. Нэг пункт нь нэг хувийн зөрүү: $40\\%$ ба $43\\%$ хоёр $3$ пунктээр зөрнө.", "First ask who gets into the sample too often and who cannot get in. A point is one percent of difference: $40\\%$ and $43\\%$ differ by $3$ points."))

CASES = {
    "conv": [("Судлаач үүдэнд зогсоод, дэргэдүүр нь өнгөрсөн эхний хүмүүсээс асуув.", "The researcher stands at a door and asks the first people who walk past."), ("Багш хамгийн ойр байсан тул зөвхөн өөрийн ангийнхнаас асуув.", "A teacher asks only her own class because it is the nearest.")],
    "vol": [("Сургууль бүх сурагчдаа зориулж «Хүсвэл саналаа бичиж хийгээрэй» гэсэн хайрцаг тавив.", "A school puts out a box for all its pupils: “Drop in your opinion if you like”."), ("Сайт дээр «Хүсвэл санал өгөөрэй» гэсэн товч байрлуулав.", "A website shows a button “Vote here if you like”.")],
    "und": [("Бүх өрхийн тухай судлахдаа дугаарыг суурин утасны лавлахаас сугалав.", "To study all households, numbers are drawn from a landline directory."), ("Хотын бүх хүний тухай судлахдаа нэрсийг машин эзэмшигчдийн жагсаалтаас сугалав.", "To study everyone in a city, names are drawn from a list of car owners.")],
    "non": [("Бүртгэлээс сугалсан хүмүүст захидал илгээхэд цөөхөн нь л хариу бичив.", "Letters go to people drawn from a full register, and only a few write back."), ("Бүрэн жагсаалтаас сугалсан айлуудын ихэнх нь хаалгаа тайлсангүй.", "Most of the homes drawn from a full list do not open the door.")],
    "resp": [("«Байгалиа хайрладаг хүн бүрийн адил та энэ хуулийг дэмжих үү?» гэж асуув.", "People are asked: “Like everyone who loves nature, do you support this law?”"), ("Санамсаргүй авсан сурагч бүрээс багш нь нүүр тулан «Та хуулдаг уу?» гэж асуув.", "A teacher asks each randomly drawn pupil face to face: “Do you cheat?”")],
}
BIAS = {"conv": ("хялбар түүвэр", "convenience sampling"), "vol": ("сайн дурын хариу", "voluntary response"), "und": ("дутуу хамралт", "undercoverage"), "non": ("хариу өгөөгүйн хазайлт", "nonresponse bias"), "resp": ("хариултын хазайлт", "response bias")}


@B.kind("recall", 1, [(("vol", "und", "resp", "conv"), 0, "und"), (("non", "conv", "vol", "resp"), 1, "resp"), (("und", "vol", "conv", "non"), 1, "non")])
def _(ks, w, ask):
    v = ks.index(ask) + 1
    t = lambda k, h: table([NUM[k], h], [[f"${i + 1}$", CASES[c][w][k]] for i, c in enumerate(ks)])
    ex = {"und": ("суурин утасгүй өрх жагсаалтад огт байхгүй", "households without a landline are not on the list at all"), "resp": ("нэрээ мэдэгдэж байгаа сурагч үнэнээ хэлэхээс зүрхшээнэ, тиймээс хариулт өөрөө үнэнээс хазайна", "a pupil who can be recognised may not dare to tell the truth, so the answers themselves are biased"), "non": ("жагсаалт бүрэн, харин сугалагдсан айлуудын ихэнх нь хариулаагүй", "the list is complete, but most of the homes drawn did not answer")}[ask]
    return P(f"Судалгаа бүрд нэг төрлийн хазайлт давамгайлж байна. Гол хазайлт нь «{BIAS[ask][0]}» болох судалгааны дугаарыг бичээрэй.{t(0, 'Судалгаа')}", f"In each survey one kind of bias dominates. Write the number of the survey whose main problem is {BIAS[ask][1]}.{t(1, 'Survey')}",
             m(v), [(m(i + 1), "other-bias", (f"Энэ судалгааны гол асуудал нь «{BIAS[c][0]}».", f"The main problem of that survey is {BIAS[c][1]}.")) for i, c in enumerate(ks) if c != ask],
             (f"${v}$ {nth(v, 'дугаар')} судалгаанд {ex[0]}.", f"In survey ${v}$ {ex[1]}."),
             ("Хүн жагсаалтад байхгүй юу, өөрөө орсон уу, хариулаагүй юу, хариулт нь үнэнээс хазайсан уу гэж ялгаарай.", "Ask of each: were people missing from the list, did they volunteer, did they not answer, or were the answers themselves biased?"), None)


@B.kind("figure", 2, [(50, 4, 1), (40, 6, 1), (25, 6, 2)])
def _(d, a, b):
    x, y = H(d) * H(a), (1 - H(d)) * H(b)
    c = 100 * x / (x + y)
    v = c - d
    people = 10000
    assert Q(people * d * a, 10000) / (Q(people * d * a, 10000) + Q(people * (100 - d) * b, 10000)) * 100 == c
    T = lambda s, r: [(dec(r), ("залгана", "calls")), (dec(1 - r), ("залгахгүй", "no call"))]
    return P("Радио сонсогчдоо шинэ татварын талаар залгаж саналаа хэлэхийг уриалав. Модны схемд хотынхны жинхэнэ хуваарь ба залгах магадлалыг үзүүлэв. Залгагчдын дундах эсэргүүцэгчдийн хувь хотын жинхэнэ хувиас хэдэн пунктээр их гарах вэ?",
             "A radio station invites its listeners to call in about a new tax. The tree shows how the town is really split and how likely each side is to call. By how many percentage points is the share of opponents among the callers larger than the true share in the town?",
             m(v), ws((c, "arith", ("Энэ нь залгагчдын дундах хувь. Хотын жинхэнэ хувиас хэр зөрөхийг асуусан.", "That is the share among the callers. The question asks how far it is from the true share.")), (d, "arith", ("Энэ нь хотын жинхэнэ хувь.", "That is the true share in the town.")), (a - b, "arith", ("Энэ нь хоёр талын залгах магадлалын зөрүү.", "That is the difference between the two chances of calling.")), (100 - c, "arith", ("Энэ нь залгагчдын дундах дэмжигчдийн хувь.", "That is the share of supporters among the callers.")), (100 - d, "arith", ("Энэ нь хотын дэмжигчдийн хувь.", "That is the share of supporters in the town."))),
             (f"$10\\,000$ хүнээс эсэргүүцэгч ${nm(x * people)}$, дэмжигч ${nm(y * people)}$ нь залгана. Залгагчдын дунд эсэргүүцэгч ${nm(c)}\\%$. ${nm(c)} - {d} = {nm(v)}$ пункт.", f"Out of $10\\,000$ people, ${nm(x * people)}$ opponents and ${nm(y * people)}$ supporters call. Among the callers ${nm(c)}\\%$ are opponents. ${nm(c)} - {d} = {nm(v)}$ points."),
             ("$10\\,000$ хүнтэй хот гэж бодоод, хоёр талаас хэдэн хүн залгахыг тоолоорой.", "Imagine a town of $10\\,000$ people and count how many of each side call."), [eq(f"100*{s_(x)}/({s_(x)}+{s_(y)})-{d}", v)],
             fig=tree([(dec(H(d)), ("эсэргүүцнэ", "against"), T(0, H(a))), (dec(1 - H(d)), ("дэмжинэ", "for"), T(0, H(b)))]))


@B.kind("multi-step", 2, [(30, 40, 70), (20, 60, 35), (40, 50, 25)])
def _(u, a, b):
    t = H(100 - u) * a + H(u) * b
    v = abs(a - t)
    assert v == H(u) * abs(a - b) and t.q == 1
    tb = lambda h, r1, r2: table(h, [[r1, pc(100 - u), pc(a)], [r2, pc(u), pc(b)]])
    return P("Сумынхнаас утсаар санал асуухад сүлжээ барьдаггүй айлууд түүвэрт орж чадсангүй. Хүснэгтэд хоёр бүлгийн эзлэх хувь ба шинэ зам барихыг дэмжих хувийг өгөв. Утасны судалгааны хүлээгдэх үр дүн бүх сумынхны жинхэнэ хувиас хэдэн пунктээр зөрөх вэ?" + tb(["Айл", "Эзлэх хувь", "Дэмжинэ"], "сүлжээтэй", "сүлжээгүй"),
             "A survey in a district was made by phone, so homes without a signal could not get into the sample. The table gives the share of the two groups and their support for a new road. By how many percentage points does the expected result of the phone survey differ from the true support in the whole district?" + tb(["Homes", "Share", "Support"], "with a signal", "no signal"),
             m(v), ws((abs(a - b), "arith", ("Энэ нь хоёр бүлгийн хоорондын зөрүү. Орхигдсон бүлэг хүн амын зөвхөн нэг хэсэг.", "That is the gap between the two groups. The missing group is only a part of the district.")), (t, "arith", ("Энэ нь жинхэнэ хувь. Судалгааны үр дүнтэй жишээрэй.", "That is the true support. Compare it with the result of the survey.")), (Q(abs(a - b), 2), "arith", ("Хоёр бүлгийг тэнцүү хэмжээтэй гэж тооцжээ.", "The two groups were taken to be of equal size."))),
             (f"Жинхэнэ хувь ${dec(H(100-u))} \\cdot {a} + {dec(H(u))} \\cdot {b} = {nm(t)}$. Утасны судалгаанд зөвхөн сүлжээтэй айл орж, ${a}\\%$ гарна. Зөрүү ${nm(v)}$ пункт.", f"The true support is ${dec(H(100-u))} \\cdot {a} + {dec(H(u))} \\cdot {b} = {nm(t)}$. Only homes with a signal are in the survey, so it gives ${a}\\%$. The difference is ${nm(v)}$ points."),
             ("Бүх сумын жинхэнэ хувийг хоёр бүлгийн эзлэх хувиар жигнэж олоорой.", "Find the true support by weighting the two groups by their shares."), [eq(f"Abs({a}-({s_(H(100-u))}*{a}+{s_(H(u))}*{b}))", v)])


@B.kind("modelling", 3, [(30, 18, 12), (40, 30, 27), (50, 20, 14)])
def _(a, f, x):
    v = Q(x * a, f)
    assert v * f == x * a and v.q == 1 and v * (1 - Q(a - f, a)) == x
    t = lambda h, r: table(h, [[r[0], pc(a)], [r[1], pc(f)]])
    return P(f"$K$ сургуулийн сурагчдаас санамсаргүй хоёр түүвэр авч, «Та гэрийн даалгавраа хуулж байсан уу?» гэж асуув. Нэргүй асуухад бүгд үнэнээ хэлсэн, харин багш нүүр тулан асуухад зарим хуулсан сурагч үнэнээ нуусан гэж үзье. $L$ сургуульд зөвхөн нүүр тулан асуухад ${x}\\%$ нь «тийм» гэв. Хуулсан сурагчдын адил хэсэг нь үнэнээ нуусан бол $L$ сургуульд үнэндээ хэдэн хувь нь хуулсан бэ?" + t(["$K$ сургууль", "«Тийм»"], ["нэргүй", "нүүр тулан"]),
             f"Two random samples of the pupils of school $K$ were asked: “Have you ever copied your homework?” Suppose that everyone told the truth when no names were taken, but that some of those who had copied hid it when a teacher asked them face to face. In school $L$ pupils were asked only face to face, and ${x}\\%$ said “yes”. If the same fraction of those who had copied hid the truth there, what percent had really copied in school $L$?" + t(["School $K$", "“Yes”"], ["no names", "face to face"]),
             pc(v), ws((x + a - f, "arith", ("Зөрүүг пунктээр нэмжээ. Хуулсан сурагчдын адил хэсэг нуусан тул харьцаагаар бодно.", "The difference in points was added. The same fraction of the copiers hid it, so work with the ratio.")), (x, "arith", ("Энэ нь зөвхөн үнэнээ хэлсэн сурагчид.", "Those are only the pupils who told the truth.")), (Q(x * f, a), "arith", ("Харьцааг эсрэгээр хэрэглэжээ. Жинхэнэ хувь нь хэлснээс их байх ёстой.", "The ratio was used the wrong way round. The true percent must be larger than the percent who said it.")), (a, "arith", ("Энэ нь $K$ сургуулийн хувь.", "That is the percent in school $K$.")), f=pc),
             (f"$K$ сургуульд хуулсан сурагчдын $\\frac{{{f}}}{{{a}}} = {rat(Q(f, a))}$ хэсэг нь нүүр тулахад үнэнээ хэлжээ. $L$ сургуульд ч мөн адил: ${x} \\div {rat(Q(f, a))} = {nm(v)}$, өөрөөр хэлбэл ${nm(v)}\\%$.", f"In school $K$ the fraction of the copiers who told the truth face to face is $\\frac{{{f}}}{{{a}}} = {rat(Q(f, a))}$. It is the same in school $L$: ${x} \\div {rat(Q(f, a))} = {nm(v)}$, that is, ${nm(v)}\\%$."),
             ("$K$ сургуульд хуулсан сурагчдын ямар хэсэг нь нүүр тулахад үнэнээ хэлсэн бэ?", "In school $K$, what fraction of those who had copied told the truth face to face?"), [eq(f"{x}/Rational({f},{a})", v)])


@B.kind("figure", 3, [(240, (48, 15, 42, 51)), (200, (41, 38, 12, 45)), (360, (22, 78, 81, 69))])
def _(N, r):
    e = N // 4
    assert N % 4 == 0 and all(x <= e for x in r)
    i, j = r.index(min(r)), r.index(max(r))
    L = "KLMN"
    v = e - r[i]
    t = lambda h: table(h, [[f"${L[k]}$", f"${x}$"] for k, x in enumerate(r)])
    A_ = lambda a, b: f"${a},\\ {b}$"
    return P(f"Шуурганд ниссэн ${N}$ дрон бүрийн $K$, $L$, $M$, $N$ хэсгийн яг нэг нь гэмтжээ. Хэсэг бүр адил олон удаа гэмтсэн гэж үзнэ. Хүснэгтэд буцаж ирсэн дронуудыг гэмтсэн хэсгээр нь тоолов. Аль хэсэг нь гэмтсэн дрон хамгийн олноор буцаж ирээгүй вэ? Хэсгийн үсэг ба буцаж ирээгүй дроны тоог бичээрэй, жишээ нь $P,\\ 7$." + t(["Гэмтсэн хэсэг", "Буцаж ирсэн дрон"]),
             f"Each of ${N}$ drones that flew in a storm was damaged in exactly one of the parts $K$, $L$, $M$, $N$. Take it that every part was damaged equally often. The table counts the drones that came back by the damaged part. Damage to which part kept the most drones from coming back? Write the letter and the number of those drones, for example $P,\\ 7$." + t(["Damaged part", "Drones that came back"]),
             A_(L[i], v), [(A_(L[j], e - r[j]), "arith", ("Буцаж ирсэн дронд олон тохиолдох гэмтэл бол тэсвэрлэж болох гэмтэл. Алга болсныг нь хараарай.", "Damage that is common on drones that came back is damage they survive. Look at those that are missing.")), (A_(L[i], r[i]), "arith", ("Энэ нь буцаж ирсэн дроны тоо.", "That is the number that did come back.")), (A_(L[j], r[j]), "arith", ("Хамгийн олон буцаж ирсэн хэсгийг бичжээ.", "This is the part with the most drones that came back."))],
             (f"Хэсэг бүр ${N} \\div 4 = {e}$ дрон дээр гэмтсэн. ${L[i]}$ хэсэг нь гэмтсэн дроноос ердөө ${r[i]}$ буцаж ирсэн тул ${e} - {r[i]} = {v}$ нь ирээгүй. Энэ нь хамгийн их.", f"Every part was damaged on ${N} \\div 4 = {e}$ drones. Only ${r[i]}$ of those damaged at ${L[i]}$ came back, so ${e} - {r[i]} = {v}$ did not. That is the most."),
             ("Хэсэг бүр хэдэн дрон дээр гэмтсэн байх ёстой вэ?", "On how many drones was each part damaged?"), [eq(f"{N}/4-{r[i]}", v), f"{r[i]} < {sorted(r)[1]}"])


DIR = {
    "gym": ("Дасгалын заалнаас гарч буй хүмүүсээс: «Долоо хоногт хэдэн удаа дасгал хийдэг вэ?»", "People leaving a gym: “How often do you exercise in a week?”", 1),
    "study": ("Багш сурагчдаас нүүр тулан: «Өдөрт хэдэн цаг хичээлээ давтдаг вэ?»", "A teacher asks pupils face to face: “How many hours a day do you study?”", 1),
    "clinic": ("Эмнэлэгт дугаарлаж буй хүмүүсээс: «Жилд хэдэн удаа эмчид үзүүлдэг вэ?»", "People waiting at a clinic: “How often do you see a doctor in a year?”", 1),
    "sweet": ("Цагдаа санамсаргүй зогсоосон жолооч нараас нүүр тулан: «Сард хэдэн удаа хурд хэтрүүлдэг вэ?»", "A police officer asks drivers stopped at random, face to face: “How many times a month do you drive too fast?”", -1),
    "home": ("Өдрийн $2$ цагт хаалгыг нь тогшиход гэртээ байсан хүмүүсээс: «Өдөрт хэдэн цаг гэрээсээ гадуур байдаг вэ?»", "People found at home at $2$ in the afternoon: “How many hours a day are you out?”", -1),
    "quick": ("Асуулгад завтай тул хариулсан хүмүүсээс: «Долоо хоногт хэдэн цаг ажилладаг вэ?»", "People who had time to answer a long form: “How many hours a week do you work?”", -1),
}


@B.kind("explain", 2, [(("sweet", "gym", "home", "study"),), (("clinic", "home", "study", "sweet"),), (("gym", "quick", "clinic", "sweet"),)])
def _(ks):
    up = [i + 1 for i, k in enumerate(ks) if DIR[k][2] > 0]
    dn = [i + 1 for i in range(4) if i + 1 not in up]
    # a driver survey speaks about drivers: among all adults the non-drivers would count as 0
    who = ("бүх насанд хүрэгчийн, бүх жолоочийн эсвэл бүх сурагчийн", "all adults, of all drivers or of all pupils") if "study" in ks else ("бүх насанд хүрэгчийн эсвэл бүх жолоочийн", "all adults or of all drivers")
    t = lambda k, h: table([NUM[k], h], [[f"${i + 1}$", DIR[c][k]] for i, c in enumerate(ks)])
    return P(f"Судалгаа бүрийн хариултын дунджийг {who[0]} дундаж гэж мэдээлжээ. Хазайлтаас болж жинхэнэ дунджаас их гарах магадлалтай судалгаануудын дугаарыг өсөх дарааллаар бичээрэй.{t(0, 'Хэнээс, юу асуусан бэ')}", f"Each survey reports the mean of its answers as the mean of {who[1]}. Write the numbers of the surveys whose result is likely to be too large because of bias, in increasing order.{t(1, 'Who was asked, and what')}",
             ls(up), [(ls(dn), "not-this", ("Эдгээр судалгаанд бага хэлэх шалтгаантай эсвэл бага утгатай хүмүүс олон орсон.", "In these surveys people have a reason to say less, or people with small values are over-represented.")), (ls([up[0]]), "one-missing"), (ls([1, 2, 3, 4]), "not-this", ("Бүх хазайлт дээш чиглэдэггүй. Чиглэлийг нэг бүрээр нь бодоорой.", "Not every bias points upwards. Think about the direction of each one."))],
             (f"{ls(up)} дугаартай судалгаанд тэр зүйлийг олон хийдэг хүмүүс орсон эсвэл олон гэж хэлэх нь сайхан сонсогддог. Нөгөө хоёрт нь эсрэгээр, үр дүн бага гарна.", f"Surveys {ls(up)} reach people who do the thing often, or make a large answer sound better. In the other two it is the opposite, and the result is too small."),
             ("Хэн хариулж байна, тэр хүн үнэнээ хэлэхээс санаа зовох уу?", "Who is answering, and would that person be shy of the truth?"), None)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: зөвхөн нэг алхам", "Drill: one step only"),
         ("Асуусан нэг алхмыг л хийгээд зогсоорой.", "Do only the one step that is asked for, then stop."),
         ("$p$ ба $\\hat{p}$-г ялгах, язгуур доорх тоо, $z$ утга, дүгнэлтийн шат, пункт ба хувь.", "Tell $p$ from $\\hat{p}$, find the number under the root, the $z$-score, the verdict, and tell points from percents."),
         ("$p$ нь популяцийн буюу мэдэгдлийн хувь, $\\hat{p}$ нь түүврийн хувь. $\\hat{p}$-ийн стандарт хазайлт $\\sigma_{\\hat{p}} = \\sqrt{\\frac{p(1-p)}{n}}$, $z = \\frac{\\hat{p} - p}{\\sigma_{\\hat{p}}}$.", "$p$ is the share in the population or in the claim, $\\hat{p}$ is the share in the sample. The standard deviation of $\\hat{p}$ is $\\sigma_{\\hat{p}} = \\sqrt{\\frac{p(1-p)}{n}}$, and $z = \\frac{\\hat{p} - p}{\\sigma_{\\hat{p}}}$."))


@C.kind("stripped-drill", 1, [(90, 50, 9, 0), (75, 80, 28, 1), (60, 40, 13, 2)])
def _(p, n, bad, i):
    P_, h = H(p), Q(n - bad, n)
    st = [(f"Үйлдвэр гэрлийн чийдэнгийнхээ ${p}\\%$ нь нэг жилээс удаан ажилладаг гэж мэдэгдэв. Санамсаргүй авсан ${n}$ чийдэнгийн ${bad}$ нь жил хүрэлгүй шатжээ.", f"A factory claims that ${p}\\%$ of its light bulbs last longer than a year. In a random sample of ${n}$ bulbs, ${bad}$ burned out before the year was over."),
          (f"Автобусны компани аяллын ${p}\\%$ нь цагтаа явдаг гэж мэдэгдэв. Санамсаргүй авсан ${n}$ аяллын ${bad}$ нь хоцорсон байв.", f"A bus company claims that ${p}\\%$ of its trips are on time. In a random sample of ${n}$ trips, ${bad}$ were late."),
          (f"Цэцгийн дэлгүүр үрийн ${p}\\%$ нь соёолдог гэж мэдэгдэв. Санамсаргүй авсан ${n}$ үрийн ${bad}$ нь соёолсонгүй.", f"A garden shop claims that ${p}\\%$ of its seeds sprout. In a random sample of ${n}$ seeds, ${bad}$ did not sprout.")][i]
    good = [("жилээс удаан ажилласан", "lasted longer"), ("цагтаа явсан", "were on time"), ("соёолсон", "sprouted")][i]
    return P(st[0] + " Мэдэгдлийн хувь $p$ ба түүврийн харгалзах хувь $\\hat{p}$-г $(p,\\ \\hat{p})$ хосоор, аравтын бутархайгаар бичээрэй.", st[1] + " Write the claimed share $p$ and the matching share $\\hat{p}$ in the sample as a pair $(p,\\ \\hat{p})$, in decimals.",
             pr(P_, h), [(pr(P_, 1 - h), "arith", ("Мэдэгдэл сайн талын тухай, харин энэ нь муу талын хувь.", "The claim is about the good ones, and this is the share of the bad ones.")), (pr(h, P_), "swapped"), (pr(1 - P_, h), "arith", ("$p$ ба $\\hat{p}$ хоёр нэг зүйлийн хувь байх ёстой.", "$p$ and $\\hat{p}$ have to be shares of the same thing."))],
             (f"Мэдэгдлээс $p = {dec(P_)}$. Түүвэрт ${n} - {bad} = {n - bad}$ нь {good[0]} тул $\\hat{{p}} = \\frac{{{n - bad}}}{{{n}}} = {dec(h)}$.", f"The claim gives $p = {dec(P_)}$. In the sample ${n} - {bad} = {n - bad}$ {good[1]}, so $\\hat{{p}} = \\frac{{{n - bad}}}{{{n}}} = {dec(h)}$."),
             ("Мэдэгдэл юуны хувийг хэлж байна вэ? Түүвэрт яг тэр зүйлийг тоолоорой.", "What is the claim a share of? Count exactly that in the sample."), [eq(f"1-Rational({bad},{n})", h)])


@C.kind("stripped-drill", 1, [("0.5", 100), ("0.2", 400), ("0.1", 900)])
def _(p, n):
    p = Q(p)
    v = p * (1 - p) / n
    assert sdc(p, n) ** 2 == v
    return P(f"$p = {dec(p)}$, $n = {n}$. $\\hat{{p}}$-ийн стандарт хазайлтын томьёонд язгуур доор гарах тоог л аравтын бутархайгаар бичээрэй. Язгуурыг нь бүү аваарай.", f"$p = {dec(p)}$, $n = {n}$. Write only the number that stands under the root in the formula for the standard deviation of $\\hat{{p}}$, as a decimal. Do not take the root.",
             m(v), ws((sd(p, n), "no-root", ("Язгуурыг аль хэдийн авчээ. Зөвхөн язгуур доорх тоог асуусан.", "The root has already been taken. Only the number under it was asked for.")), (p * (1 - p) / isqrt(n), "arith", ("$n$-ийн оронд $\\sqrt{n}$-д хуваажээ.", "It was divided by $\\sqrt{n}$ and not by $n$.")), (p * (1 - p), "arith", ("$n$-д хуваагаагүй байна.", "It was not divided by $n$."))),
             (f"$\\frac{{p(1-p)}}{{n}} = \\frac{{{dec(p)} \\cdot {dec(1-p)}}}{{{n}}} = {dec(v)}$.",) * 2,
             ("$p$-г $1 - p$-ээр үржүүлээд $n$-д хуваана.", "Multiply $p$ by $1 - p$ and divide by $n$."), [eq(f"{s_(p)}*(1-{s_(p)})/{n}", v)])


@C.kind("stripped-drill", 1, [("0.56", "0.5", "0.04"), ("0.71", "0.8", "0.03"), ("0.34", "0.3", "0.016")])
def _(h, p, s):
    h_, p_, s0 = Q(h), Q(p), Q(s)
    z = (h_ - p_) / s0
    return P(f"$p = {p}$, $\\hat{{p}} = {h}$, $\\hat{{p}}$-ийн стандарт хазайлт ${s}$. $z$ утгыг олоорой.", f"$p = {p}$, $\\hat{{p}} = {h}$, and the standard deviation of $\\hat{{p}}$ is ${s}$. Find the $z$-score.",
             m(z), ws((-z, "sign"), (h_ - p_, "arith", ("Энэ нь зөвхөн зөрүү. Стандарт хазайлтад хуваагаагүй байна.", "That is only the difference. It was not divided by the standard deviation.")), (s0 / (h_ - p_), "swapped", ("Хуваах дараалал эсрэг байна.", "The division is the wrong way round.")), (h_ / s0, "arith", ("$p$-г хасаагүй байна.", "$p$ was not subtracted."))),
             (f"$z = \\frac{{{h} - {p}}}{{{s}}} = \\frac{{{dec(h_ - p_)}}}{{{s}}} = {nm(z)}$.",) * 2, ("Зөрүүнд хэдэн стандарт хазайлт багтах вэ?", "How many standard deviations fit into the difference?"), [eq(f"({s_(h_)}-{s_(p_)})/{s_(s0)}", z)])


@C.kind("stripped-drill", 2, [(((5, 4), (9, 4), (8, 2), (5, 2)), 1), (((6, 4), (12, 3), (4, 5), (5, 2)), 0), (((7, 3), (10, 3), (9, 2), (12, 5)), 2)])
def _(rows, w):
    zs = [Q(a, b) for a, b in rows]
    assert all(z not in (2, 3) for z in zs)
    kind = [0 if z < 2 else 1 if z <= 3 else 2 for z in zs]
    nmv = [("нийцтэй", "consistent"), ("эргэлзээтэй", "strained"), ("нийцгүй", "incompatible")][w]
    v = [i + 1 for i in range(4) if kind[i] == w]
    rest = [i + 1 for i in range(4) if kind[i] != w]
    big_ = max(range(4), key=lambda i: rows[i][0]) + 1
    assert len(v) == 2
    t = lambda h: table(h, [[f"${i + 1}$", f"${a}$", f"${b}$"] for i, (a, b) in enumerate(rows)])
    z_ = ",\\ ".join(nm(z) if Q(z).q in (1, 2, 4, 5) else f"{float(z):.1f}" for z in zs)
    return P(f"Хүснэгтэд түүврийн хувь мэдэгдлээс хэр зөрснийг ба $\\hat{{p}}$-ийн стандарт хазайлтыг пунктээр өгөв.{SCALE[0]} «{nmv[0]}» гэж дүгнэх түүврүүдийн дугаарыг өсөх дарааллаар бичээрэй." + t([NUM[0], "Зөрүү", "Стандарт хазайлт"]),
             f"For each sample the table gives its distance from the claim and the standard deviation of $\\hat{{p}}$, both in percentage points.{SCALE[1]} Write the numbers of the samples with the verdict “{nmv[1]}”, in increasing order." + t([NUM[1], "Distance", "Standard deviation"]),
             ls(v), [(ls(rest), "not-this", ("Эдгээр түүврийн дүгнэлт өөр.", "These samples get another verdict.")), (ls(v[:1]), "one-missing"), (ls(v[1:]), "one-missing"), (ls([1, 2, 3, 4]), "not-this")],
             (f"$|z|$ нь дарааллаараа ойролцоогоор ${z_}$. «{nmv[0]}» нь {ls(v)} дугаартай түүвэр.", f"In order, $|z|$ is about ${z_}$. The verdict “{nmv[1]}” fits samples {ls(v)}."),
             ("Зөрүү бүрийг тэр мөрийн стандарт хазайлтад хуваагаарай.", "Divide each distance by the standard deviation beside it."), [eq(f"{sum(1 for a, b in rows if [Q(a, b) < 2, 2 <= Q(a, b) <= 3, Q(a, b) > 3][w])}", len(v)), *[(f"{a}/Integer({b}) < 2", f"And({a}/Integer({b}) >= 2, {a}/Integer({b}) <= 3)", f"{a}/Integer({b}) > 3")[w] for i, (a, b) in enumerate(rows) if i + 1 in v]])


@C.kind("stripped-drill", 2, [(4,), (10,), ("2.5",)])
def _(e):
    e = Q(e)
    r = 100 / e
    n = r * r
    assert quick(n) == e
    return P(f"Санал асуулгын алдааны хязгаар ${nm(e)}$ пункт байх ёстой. $\\frac{{1}}{{\\sqrt{{n}}}}$ дүрмээр хэдэн хүнээс асуух вэ?", f"The margin of error of a poll must be ${nm(e)}$ percentage points. By the rule $\\frac{{1}}{{\\sqrt{{n}}}}$, how many people must be asked?",
             m(n), ws((r, "no-root", ("Энэ нь $\\sqrt{n}$. Квадрат зэрэгт дэвшүүлээрэй.", "That is $\\sqrt{n}$. Square it.")), (4 * n, "arith", (f"Энэ $n$-ээр хязгаар ${nm(e/2)}$ пункт болно.", f"With this $n$ the margin is ${nm(e/2)}$ points.")), (n / 4, "arith", (f"Энэ $n$-ээр хязгаар ${nm(2*e)}$ пункт болно.", f"With this $n$ the margin is ${nm(2*e)}$ points."))),
             (f"$\\frac{{1}}{{\\sqrt{{n}}}} = {dec(e/100)}$, эндээс $\\sqrt{{n}} = {nm(r)}$, $n = {nm(n)}$.", f"$\\frac{{1}}{{\\sqrt{{n}}}} = {dec(e/100)}$, so $\\sqrt{{n}} = {nm(r)}$ and $n = {nm(n)}$."),
             (f"${nm(e)}$ пунктийг эхлээд аравтын бутархай болгоорой.", f"First write ${nm(e)}$ points as a decimal."), [eq(f"1/sqrt({n})", e / 100)])


@C.kind("compare", 2, [(40, 46), (50, 45), (20, 27)])
def _(a, b):
    d, r = abs(b - a), Q(100 * abs(b - a), a)
    up = b > a
    return P(f"Дэмжлэг өнгөрсөн сард ${a}\\%$, энэ сард ${b}\\%$ байв. Дэмжлэг хэдэн пунктээр, мөн өнгөрсөн сарынхаас хэдэн хувиар {'өссөн' if up else 'буурсан'} бэ? Хариуг (пункт, хувь) хосоор бичээрэй.", f"Support was ${a}\\%$ last month and ${b}\\%$ this month. By how many percentage points, and by how many percent of last month's value, did it {'rise' if up else 'fall'}? Write the answer as a pair (points, percent).",
             pr(d, r), [(pr(r, d), "swapped"), (pr(d, d), "arith", ("Пункт бол хасаж гарсан зөрүү, хувь бол өмнөх утгад харьцуулсан зөрүү.", "Points are the plain difference. The percent compares it with the earlier value.")), (pr(d, Q(d, a)), "arith", ("Хоёр дахь тоог хувь руу шилжүүлээгүй байна.", "The second number was not turned into a percent."))],
             (f"Зөрүү ${d}$ пункт. Өмнөх утгад харьцуулбал $\\frac{{{d}}}{{{a}}} = {dec(Q(d, a))} = {nm(r)}\\%$.", f"The difference is ${d}$ points. Compared with the earlier value it is $\\frac{{{d}}}{{{a}}} = {dec(Q(d, a))} = {nm(r)}\\%$."),
             (f"Хувийг олоход ямар тоонд хуваах вэ: ${a}$ уу, ${b}$ уу?", f"For the percent, which number do you divide by: ${a}$ or ${b}$?"), [eq(f"100*Abs({b}-{a})/Integer({a})", r)])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Туршилт зохиох", "Designing an experiment"),
         ("Туршилтад бүлгийг хүн өөрөө биш, санамсаргүй механизм тогтооно.", "In an experiment a random mechanism, not the person, decides the group."),
         ("Санамсаргүй хуваарилалт, хяналт, плацебо, хослуулалтыг тоогоор ашиглах.", "Use random assignment, control, placebo and pairing with numbers."),
         ("Хяналтын бүлэгтэй жишиж байж эмчилгээний нөлөөг олно. Плацебо нь зөвхөн «эмчлүүлж байна» гэсэн хүлээлтийн нөлөөг харуулна.", "The effect is found by comparing with the control group. The placebo shows the effect of merely being treated."))


@D.kind("multi-step", 2, [(6, 3), (8, 3), (8, 4)])
def _(n, a):
    k = n // 2
    al = list(combinations(range(n), k))
    v = Q(sum(1 for c in al if sum(1 for x in c if x < a) in (0, a)), len(al))
    fav = 2 * comb(n - a, k - a)
    assert v == Q(fav, comb(n, k))
    return P(f"Витамины туршилтад оролцох ${n}$ сайн дурынхны ${a}$ нь тамирчин. Тэднийг сугалаагаар ${k}$, ${k}$ хүнтэй туршилтын ба хяналтын бүлэгт хуваав. Бүх тамирчин нэг бүлэгт орох магадлалыг олоорой.{FR[0]}", f"Of the ${n}$ volunteers in a vitamin experiment, ${a}$ are athletes. They are divided by lot into a treatment group of ${k}$ and a control group of ${k}$. Find the probability that all the athletes land in the same group.{FR[1]}",
             f_(v), ws((v / 2, "arith", ("Зөвхөн нэг бүлгийг тооцжээ. Тамирчид туршилтын ч, хяналтын ч бүлэгт бүгд орж болно.", "Only one group was counted. The athletes may all be in the treatment group or all in the control group.")), (Q(1, 2 ** (a - 1)), "arith", ("Хүн бүрд тусад нь зоос шидсэн мэт бодсон байна. Энд бүлгийн хэмжээ тогтмол.", "That treats it as a separate coin toss for each person. Here the group sizes are fixed.")), (Q(1, 2 ** a), "arith"), (1 - v, "complement"), f=f_),
             (f"Нийт $C_{{{n}}}^{{{k}}} = {comb(n,k)}$ хуваарилалт. Бүх тамирчин нэг бүлэгт орох нь $2 \\cdot C_{{{n-a}}}^{{{k-a}}} = {fav}$. Магадлал $\\frac{{{fav}}}{{{comb(n,k)}}}" + (f" = {rat(v)}$." if Q(fav, comb(n, k)).q != comb(n, k) else "$."), f"There are $C_{{{n}}}^{{{k}}} = {comb(n,k)}$ assignments. All the athletes are together in $2 \\cdot C_{{{n-a}}}^{{{k-a}}} = {fav}$ of them. The probability is $\\frac{{{fav}}}{{{comb(n,k)}}}" + (f" = {rat(v)}$." if Q(fav, comb(n, k)).q != comb(n, k) else "$.")),
             (f"Туршилтын бүлгийн ${k}$ хүнийг хэдэн аргаар бүрдүүлж болох вэ?", f"In how many ways can the ${k}$ people of the treatment group be drawn?"), [eq(f"2*binomial({n-a},{k-a})/binomial({n},{k})", v)])


@D.kind("figure", 2, [((100, 68), (80, 40), (50, 15)), ((120, 90), (100, 55), (60, 24)), ((80, 52), (60, 30), (40, 10))])
def _(a, b, c):
    x, y, z = (Q(100 * t, n) for n, t in (a, b, c))
    v = (x - y, y - z)
    t = lambda h, r: table(h, [[r[i], f"${g[0]}$", f"${g[1]}$"] for i, g in enumerate((a, b, c))])
    return P("Толгойн өвчний эмийн туршилтад хүмүүсийг гурван бүлэгт санамсаргүй хуваарилжээ. Энэ дүнгээр үнэлбэл эмийн бодис өөрөө сайжирсан хүмүүсийн хувийг хэдэн пунктээр өсгөсөн, плацебо нөлөө хэдэн пунктээр өсгөсөн бэ? Хариуг (бодис, плацебо) хосоор бичээрэй." + t(["Бүлэг", "Хүн", "Сайжирсан"], ["эм", "плацебо", "юу ч аваагүй"]),
             "In a trial of a headache medicine people were assigned at random to three groups. Judging by these results, by how many percentage points did the substance itself raise the percent of people who got better, and by how many did the placebo effect raise it? Write the answer as a pair (substance, placebo)." + t(["Group", "People", "Got better"], ["medicine", "placebo", "nothing"]),
             pr(*v), [(pr(v[1], v[0]), "swapped"), (pr(x - z, y - z), "arith", ("Эмийн бүлгийг юу ч аваагүй бүлэгтэй жишжээ. Ингэвэл плацебо нөлөө хольцолдоно.", "The medicine was compared with no treatment. That mixes in the placebo effect.")), (pr(a[1] - b[1], b[1] - c[1]), "arith", ("Хүний тоог хасжээ. Бүлгүүд өөр хэмжээтэй тул хувийг жишнэ.", "Numbers of people were subtracted. The groups differ in size, so compare percents."))],
             (f"Сайжирсан хувь: эм ${nm(x)}\\%$, плацебо ${nm(y)}\\%$, юу ч аваагүй ${nm(z)}\\%$. Бодис ${nm(x)} - {nm(y)} = {nm(v[0])}$, плацебо ${nm(y)} - {nm(z)} = {nm(v[1])}$ пункт.", f"The percents who got better are ${nm(x)}\\%$ with the medicine, ${nm(y)}\\%$ with the placebo and ${nm(z)}\\%$ with nothing. The substance gives ${nm(x)} - {nm(y)} = {nm(v[0])}$ points and the placebo ${nm(y)} - {nm(z)} = {nm(v[1])}$ points."),
             ("Эм ба плацебо хоёр бүлэг ганцхан юугаар ялгаатай вэ?", "What is the only difference between the medicine group and the placebo group?"), [eq(f"100*{a[1]}/Integer({a[0]})-100*{b[1]}/Integer({b[0]})", v[0]), eq(f"100*{b[1]}/Integer({b[0]})-100*{c[1]}/Integer({c[0]})", v[1])])


@D.kind("figure", 2, [((62, 70, 66, 75, 67), (60, 67, 66, 70, 67)), ((58, 64, 72, 69, 75), (59, 60, 66, 70, 68)), ((61, 66, 70, 73), (58, 68, 69, 69))])
def _(o, w):
    d = [a - b for a, b in zip(o, w)]
    v = Q(sum(d), len(d))
    assert v == Q(sum(o), len(o)) - Q(sum(w), len(w))
    t = lambda h: table(h, [[f"${i + 1}$", f"${a}$", f"${b}$"] for i, (a, b) in enumerate(zip(o, w))])
    nz = [x for x in d if x]
    s = " + ".join(f"({x})" if x < 0 else str(x) for x in d)
    return P("Гүйгч бүр $400$ метрийг нэг удаа хуучин, нэг удаа шинэ гутлаар гүйв. Аль гутлаар эхлэхийг нь зоос шидэж тогтоожээ. Хүснэгтэд секундээр хугацааг өгөв. Нэг гүйгч шинэ гутлаар дунджаар хэдэн секундээр хурдан гүйсэн бэ?" + t(["Гүйгч", "Хуучин", "Шинэ"]),
             "Each runner ran $400$ metres once in old shoes and once in new shoes. A coin decided which pair came first. The table gives the times in seconds. By how many seconds, on average, was a runner faster in the new shoes?" + t(["Runner", "Old", "New"]),
             m(v), ws((Q(sum(map(abs, d)), len(d)), "sign", ("Шинэ гутлаар удаан гүйсэн хүн ч бий. Тэр зөрүүг сөрөг тоогоор авна.", "Some were slower in the new shoes. That difference counts as negative.")), (sum(d), "arith", ("Энэ нь зөрүүнүүдийн нийлбэр. Гүйгчийн тоонд хуваагаагүй байна.", "That is the sum of the differences. It was not divided by the number of runners.")), (max(d), "arith", ("Энэ нь хамгийн их зөрүү.", "That is the greatest difference.")), (Q(sum(d), len(nz)), "arith", ("Ялгаагүй гүйсэн хүмүүсийг дундажид оруулаагүй байна.", "Runners with no difference were left out of the mean.")), (-v, "sign", ("Шинэ гутлаар хугацаа богиносжээ. Хуучин хугацаанаас шинийг хасна.", "The times are shorter in the new shoes. Subtract the new time from the old one."))),
             (f"Зөрүү (хуучин хасах шинэ): {', '.join(m(x) for x in d)}. Дундаж $\\frac{{{s}}}{{{len(d)}}} = {nm(v)}$ секунд.", f"The differences, old minus new, are {', '.join(m(x) for x in d)}. The mean is $\\frac{{{s}}}{{{len(d)}}} = {nm(v)}$ seconds."),
             ("Гүйгч бүрийг өөртэй нь жишээрэй: хуучин хугацаанаас шинийг хасна.", "Compare the two times of each runner: old time minus new time."), [eq(f"({'+'.join(f'({x})' for x in o)}-({'+'.join(map(str, w))}))/Integer({len(d)})", v)])


@D.kind("modelling", 2, [(3, 2, 40), (2, 3, 54), (4, 3, 60)])
def _(f, w, N):
    g = len(set(product(range(f + 1), range(w))))
    v = Q(N, g)
    assert v.q == 1
    return P(f"Төмсний ${N}$ талбайд ${f}$ төрлийн бордоог туршина. Бордоогүй хяналтын бүлэг ч байна. Бордооны тохиолдол бүрийг ${w}$ янзын услалттай хослуулж, хослол бүрд тэнцүү тооны талбайг сугалаагаар оноов. Нэг хослолд хэдэн талбай ногдох вэ?", f"${f}$ kinds of fertiliser are tested on ${N}$ potato plots. There is also a control group with no fertiliser. Each of these cases is combined with each of ${w}$ ways of watering, and every combination gets the same number of plots by lot. How many plots does one combination get?",
             m(v), ws((Q(N, f * w), "arith", ("Бордоогүй хяналтын бүлгийг мартжээ.", "The control group with no fertiliser was forgotten.")), (Q(N, f + 1), "arith", ("Услалтын ялгааг тооцоогүй байна.", "The ways of watering were left out.")), (g, "groups", ("Энэ нь хослолын тоо. Нэг хослолд ногдох талбайг асуусан.", "That is the number of combinations. The question asks for the plots in one of them.")), (Q(N, f + 1 + w), "arith", ("Хослолын тоог олохдоо нэмэх биш, үржүүлнэ.", "The numbers of cases are multiplied, not added.")), (Q(N, f), "arith")),
             (f"Бордооны ${f} + 1 = {f+1}$ тохиолдол, ${w}$ услалт: ${f+1} \\cdot {w} = {g}$ хослол. ${N} \\div {g} = {v}$.", f"${f} + 1 = {f+1}$ cases of fertiliser and ${w}$ ways of watering make ${f+1} \\cdot {w} = {g}$ combinations. ${N} \\div {g} = {v}$."),
             ("Хяналтын бүлгийг оруулбал бордооны хэдэн тохиолдол бий вэ?", "With the control group, how many cases of fertiliser are there?"), [eq(f"{N}/Integer(({f}+1)*{w})", v)])


@D.kind("reverse", 3, [(120, 60), (90, 44), (60, 36)])
def _(N, c):
    sol = [t for t in range(N + 1) if t + Q(N - t, 3) == c]
    assert len(sol) == 1
    v = sol[0]
    return P(f"Амтлагч бүрд гурван аяга өгөв: хоёрт нь ижил ундаа, нэгд нь өөр ундаа бий. Аль нь өөр болохыг ${N}$ хүнээс ${c}$ нь зөв заалаа. Амтыг үнэхээр ялгадаг хүн үргэлж зөв заадаг, бусад нь таамгаар нэг аягыг заадаг. Энэ загвараар хэдэн хүн амтыг үнэхээр ялгадаг гэж үнэлэх вэ?", f"Each taster gets three cups: two hold the same drink and one holds a different drink. ${c}$ of ${N}$ people point to the odd cup correctly. People who can really taste the difference are always right, and the others point to a cup at random. By this model, about how many people can really taste the difference?",
             m(v), ws((c, "arith", ("Зөв заасан хүмүүсийн зарим нь азаар таажээ.", "Some of those who were right just guessed well.")), (c - Q(N, 3), "arith", (f"${N}$ хүн бүгд таамаглаагүй. Зөвхөн ялгадаггүй хүмүүсийн гуравны нэг нь азаар таана.", f"Not all ${N}$ people guess. Only a third of those who cannot taste the difference are right by luck.")), (Q(N, 3), "arith", ("Энэ нь хэн ч ялгадаггүй үед азаар зөв заах хүний тоо.", "That is the number who would be right by luck if nobody could tell.")), (N - c, "arith", ("Энэ нь буруу заасан хүний тоо.", "That is the number who were wrong."))),
             (f"Ялгадаг хүний тоог $x$ гэе. $x + \\frac{{{N} - x}}{{3}} = {c}$, $2x = {3*c - N}$, $x = {v}$.", f"Let $x$ be the number who can tell. $x + \\frac{{{N} - x}}{{3}} = {c}$, $2x = {3*c - N}$, $x = {v}$."),
             ("Ялгадаггүй хүн зөв заах магадлал хэд вэ?", "What is the probability that a person who cannot tell is right?"), [eq(f"{v}+({N}-{v})/Integer(3)", c)])


def fields(k):
    """k pairs of plots: two squares side by side in every pair."""
    def draw(j):
        pts, objs = {}, []
        for i in range(k):
            for s in (0, 1):
                x, y = 1.35 * s + 3.6 * i, 0
                for c, p in enumerate(((x, y), (x + 1.25, y), (x + 1.25, y + 1.25), (x, y + 1.25))):
                    pts[f"q{i}{s}{c}"] = p
                objs.append(polygon(*[f"q{i}{s}{c}" for c in range(4)]))
            pts[f"n{i}"] = (1.3 + 3.6 * i, -.65)
            objs.append(note(f"n{i}", f"{i + 1}"))
        return geo_fig(pts, objs, height=85)
    return two(draw)


@D.kind("figure", 3, [(4,), (3,), (5,)])
def _(k):
    n = 2 * k
    v = sum(1 for c in combinations(range(n), k) if len({x // 2 for x in c}) < k)
    al = comb(n, k)
    assert v == al - 2 ** k
    return P(f"Зурагт хөрсөөрөө ижил хоёр хоёроор нь хослуулсан ${n}$ талбайг үзүүлэв. Шинэ үрийг ${k}$ талбайд тарина. Хос бүрд зоос шидэж, хоёр талбайн аль нэгд нь шинэ үр тарьдаг. Шинэ үр тарих ${k}$ талбайг ялган авах бүх аргын хэд нь ийм зохиомжид гарах боломжгүй вэ?", f"The figure shows ${n}$ plots in pairs, and the two plots of a pair have the same soil. New seed is sown on ${k}$ plots: a coin tossed for each pair decides which of its two plots gets the new seed. Of all the ways to pick ${k}$ plots for the new seed, how many cannot happen in this design?",
             m(v), ws((al, "groups", ("Энэ нь бүх арга. Зохиомжид гарч болохыг нь хасаарай.", "That is the number of all ways. Take away those that the design allows.")), (2 ** k, "groups", ("Энэ нь зохиомжид гарч болох аргын тоо.", "That is the number of ways the design allows.")), (al - n, "arith", (f"Хос бүрийн аргын тоог үржүүлж олно: $2^{k}$.", f"For the pairs the numbers of ways are multiplied: $2^{k}$.")), (al - k * k, "arith")),
             (f"Бүх арга $C_{{{n}}}^{{{k}}} = {al}$. Зохиомжид $2^{k} = {2**k}$ арга гарна. ${al} - {2**k} = {v}$. Эдгээр нь аль нэг хосын хоёр талбай хоёулаа шинэ үртэй болох тэнцвэргүй хуваарилалтууд.", f"There are $C_{{{n}}}^{{{k}}} = {al}$ ways in all. The design allows $2^{k} = {2**k}$. ${al} - {2**k} = {v}$. These are the unbalanced assignments, in which both plots of some pair get the new seed."),
             (f"${k}$ зоос хэдэн өөр үр дүн өгөх вэ?", f"How many different results do ${k}$ coins give?"), [eq(f"binomial({n},{k})-2**{k}", v)], fig=fields(k))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Түүврийн хэлбэлзэл", "Sampling variability"),
         ("Үнэн байрандаа байна, түүвэр бүр түүний эргэн тойронд өөр утга өгнө.", "The truth stands still, and every sample gives a different value around it."),
         ("Түүврийн хувийн стандарт хазайлтыг олж, $n$-ээс хэрхэн хамаарахыг ашиглах.", "Find the standard deviation of a sample share and use how it depends on $n$."),
         ("Санамсаргүй түүвэрт $\\sigma_{\\hat{p}} = \\sqrt{\\frac{p(1-p)}{n}}$. Түүврийг $4$ дахин өсгөвөл хэлбэлзэл $2$ дахин багасна.", "For a random sample $\\sigma_{\\hat{p}} = \\sqrt{\\frac{p(1-p)}{n}}$. A sample $4$ times as large halves the variability."))


@E.kind("direct", 1, [("0.2", 400, 0), ("0.9", 900, 1), ("0.36", 144, 2)])
def _(p, n, i):
    p = Q(p)
    s = sdc(p, n)
    v = 100 * s
    st = [(f"Хотын айлуудын ${nm(100*p)}\\%$ нь нохойтой. Санамсаргүй ${n}$ айлаас асуувал нохойтой айлын хувь түүврээс түүвэрт хэлбэлзэнэ.", f"In a town ${nm(100*p)}\\%$ of the homes have a dog. If ${n}$ homes are asked at random, the percent with a dog varies from sample to sample."),
          (f"Захидлын ${nm(100*p)}\\%$ нь нэг хоногийн дотор хүрдэг. Санамсаргүй ${n}$ захидлыг шалгавал цагтаа хүрсэн захидлын хувь түүврээс түүвэрт хэлбэлзэнэ.", f"${nm(100*p)}\\%$ of letters arrive within a day. If ${n}$ letters are checked at random, the percent that arrive in time varies from sample to sample."),
          (f"Номын сангийн номын ${nm(100*p)}\\%$ нь зурагтай. Санамсаргүй ${n}$ ном авбал зурагтай номын хувь түүврээс түүвэрт хэлбэлзэнэ.", f"${nm(100*p)}\\%$ of the books in a library have pictures. If ${n}$ books are taken at random, the percent with pictures varies from sample to sample.")][i]
    return P(st[0] + " Энэ хувийн стандарт хазайлтыг пунктээр олоорой.", st[1] + " Find the standard deviation of this percent, in percentage points.",
             m(v), ws((n * s, "count-spread"), (2 * v, "arith", ("Энэ нь хоёр стандарт хазайлт.", "That is two standard deviations.")), (100 * root(p * (1 - p)) / n, "no-root", ("$n$-ээс квадрат язгуур аваагүй байна.", "The square root of $n$ was not taken.")), (100 * s * s, "no-root")),
             (f"$\\sqrt{{\\frac{{{dec(p)} \\cdot {dec(1-p)}}}{{{n}}}}} = {dec(s)}$, өөрөөр хэлбэл ${nm(v)}$ пункт.", f"$\\sqrt{{\\frac{{{dec(p)} \\cdot {dec(1-p)}}}{{{n}}}}} = {dec(s)}$, that is, ${nm(v)}$ {pts(v)}."),
             ("Хувийг аравтын бутархай болгоод томьёонд орлуулаарай.", "Turn the percent into a decimal and use the formula."), [eq(f"100*{sde(p, n)}", v)])


@E.kind("reverse", 2, [("0.1", 3), ("0.5", "2.5"), ("0.2", 1)])
def _(p, v):
    p, v = Q(p), Q(v)
    n = p * (1 - p) / (v / 100) ** 2
    assert n.q == 1 and 100 * sdc(p, int(n)) == v
    r = root(n)
    return P(f"Популяцийн хувь $p = {dec(p)}$. Түүврийн хувь $\\hat{{p}}$-ийн стандарт хазайлт ${nm(v)}$ пункт байхын тулд санамсаргүй түүвэрт хэдэн хүн байх ёстой вэ?", f"The population share is $p = {dec(p)}$. How many people must a random sample have for the standard deviation of the sample share $\\hat{{p}}$ to be ${nm(v)}$ percentage {pts(v)}?",
             m(n), ws((r, "no-root", ("Энэ нь $\\sqrt{n}$. Квадрат зэрэгт дэвшүүлээрэй.", "That is $\\sqrt{n}$. Square it.")), (p * (1 - p) / (v / 100), "arith", ("Стандарт хазайлтыг квадрат зэрэгт дэвшүүлээгүй байна.", "The standard deviation was not squared.")), (4 * n, "arith", (f"Энэ нь ${nm(v/2)}$ пунктийн хэлбэлзэлд хэрэгтэй түүвэр.", f"That sample gives a spread of ${nm(v/2)}$ points."))),
             (f"$\\frac{{{dec(p)} \\cdot {dec(1-p)}}}{{n}} = {dec(v/100)}^2$, $n = \\frac{{{dec(p*(1-p))}}}{{{dec((v/100)**2)}}} = {nm(n)}$.",) * 2,
             ("Пунктийг аравтын бутархай болгоод, томьёоны хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Turn the points into a decimal and square both sides of the formula."), [eq(f"100*{sde(p, n)}", v)])


@E.kind("figure", 2, [(30, (26, 44, 50, 56, 74), (42, 48, 50, 52, 58), "B", 2), (30, (36, 45, 48, 51, 60), (24, 42, 48, 54, 72), "A", 3), (280, (42, 48, 50, 52, 58), (34, 46, 50, 54, 66), "B", 2)])
def _(n0, a, b, ask, st):
    ia, ib = a[3] - a[1], b[3] - b[1]
    # the known sample size belongs to the other box
    know, want = (ia, ib) if ask == "B" else (ib, ia)
    k = Q(know, want)
    assert Q(*((x[4] - x[0]) for x in ((a, b) if ask == "B" else (b, a)))) == k  # whiskers tell the same story
    v = n0 * k * k
    assert v.q == 1
    for box, n in ((a, v if ask == "A" else n0), (b, v if ask == "B" else n0)):  # the drawn boxes are what such samples really give
        true = 1.349 * 100 * (box[2] / 100 * (1 - box[2] / 100) / n) ** .5
        assert abs((box[3] - box[1]) - true) < .5, (box, true)
    o = "A" if ask == "B" else "B"
    return P(f"Нэг популяциас санамсаргүй авсан олон түүврийн хувийг хоёр хайрцган диаграммаар үзүүлэв. ${o}$ диаграммын түүвэр бүр ${n0}$ хүнтэй. ${ask}$ диаграммын түүвэр бүр ойролцоогоор хэдэн хүнтэй вэ?", f"The two box plots show the percents found in many random samples from the same population. Every sample in plot ${o}$ has ${n0}$ people. About how many people are there in every sample in plot ${ask}$?",
             m(v), ws((n0 * k, "linear"), (n0 / k, "linear", ("Чиглэл эсрэг, квадрат зэрэгт бас дэвшүүлээгүй байна. Нарийн тархалт том түүврийнх.", "The direction is wrong and the ratio was not squared. The narrower plot belongs to the larger sample.")), (n0 / k ** 2, "linear", ("Чиглэл эсрэг байна. Нарийн тархалт том түүврийнх.", "The direction is wrong. The narrower plot belongs to the larger sample.")), (n0, "linear", ("Тархалт өөр тул түүврийн хэмжээ ч өөр.", "The spreads differ, so the sample sizes differ too."))),
             (f"Хайрцгийн өргөн ${o}$ дээр ${know}$, ${ask}$ дээр ${want}$: " + (f"${ask}$-гийн хэлбэлзэл ${nm(k)}$ дахин бага тул түүвэр ${nm(k)}^2 = {nm(k*k)}$ дахин том." if k > 1 else f"${ask}$-гийн хэлбэлзэл ${nm(1/k)}$ дахин их тул түүвэр ${nm(1/k)}^2 = {nm(1/k**2)}$ дахин бага.") + f" Хариу: ${nm(v)}$.",
              f"The box is ${know}$ wide in ${o}$ and ${want}$ wide in ${ask}$: " + (f"the spread in ${ask}$ is ${nm(k)}$ times as small, so the sample is ${nm(k)}^2 = {nm(k*k)}$ times as large." if k > 1 else f"the spread in ${ask}$ is ${nm(1/k)}$ times as large, so the sample is ${nm(1/k)}^2 = {nm(1/k**2)}$ times as small.") + f" The answer is ${nm(v)}$."),
             ("Хоёр хайрцгийн өргөнийг жишээрэй. Хэлбэлзэл $\\frac{1}{\\sqrt{n}}$-тэй пропорционал.", "Compare the widths of the boxes. The spread is proportional to $\\frac{1}{\\sqrt{n}}$."), [eq(f"{n0}*Rational({know},{want})**2", v)],
             fig=boxplots([("A", *a), ("B", *b)], (min(a + b) - st, max(a + b) + st), st, ("Түүврийн хувь", "Sample percent")))


@E.kind("compare", 2, [(30, 25, 8, 400, 0), (5, 100, 6, 400, 1), (12, 36, 10, 900, 2)])
def _(b, n1, s1, n2, i):
    k = root(Q(n2, n1))
    s2 = Q(s1) / k
    st = [(f"Гурилын үйлдвэрийн жин уут бүрийг үнэн жингээс нь ${b}$ граммаар их заадаг. ${n1}$ ууттай санамсаргүй түүврийн дундаж ${s1}$ граммын стандарт хазайлттай хэлбэлзэнэ.", f"The scale in a flour mill shows every bag as ${b}$ grams heavier than it is. The mean of a random sample of ${n1}$ bags varies with a standard deviation of ${s1}$ grams.", "граммаар", "grams"),
          (f"Эмнэлгийн өндөр хэмжигч хүн бүрийг ${b}$ миллиметрээр намхан заадаг. ${n1}$ хүнтэй санамсаргүй түүврийн дундаж ${s1}$ миллиметрийн стандарт хазайлттай хэлбэлзэнэ.", f"The height gauge in a clinic shows everyone ${b}$ millimetres too short. The mean of a random sample of ${n1}$ people varies with a standard deviation of ${s1}$ millimetres.", "миллиметрээр", "millimetres"),
          (f"Утасны апп гүйлт бүрийн хугацааг ${b}$ секундээр урт бүртгэдэг. ${n1}$ гүйлттэй санамсаргүй түүврийн дундаж ${s1}$ секундийн стандарт хазайлттай хэлбэлзэнэ.", f"A phone app records every run as ${b}$ seconds too long. The mean of a random sample of ${n1}$ runs varies with a standard deviation of ${s1}$ seconds.", "секундээр", "seconds")][i]
    return P(st[0] + f" Түүврийн хэмжээг ${n2}$ болгож томруулбал системтэй хазайлт ба стандарт хазайлт ямар болох вэ? Хариуг (системтэй хазайлт, стандарт хазайлт) хосоор, хоёуланг нь эерэг тоогоор бичээрэй.", st[1] + f" The sample is made larger, to ${n2}$. What are the bias and the standard deviation now, in {st[3]}? Write a pair (bias, standard deviation), with both numbers positive.",
             pr(b, s2), [(pr(b / k, s2), "arith", ("Системтэй хазайлт бол хэрэгслийн тогтмол алдаа. Хэмжилт олширсноор багасахгүй.", "The bias is a constant error of the instrument. More measurements do not shrink it.")), (pr(b, s1), "linear", ("Түүвэр томроход санамсаргүй хэлбэлзэл багасна.", "The random variability shrinks when the sample grows.")), (pr(b, Q(s1 * n1, n2)), "linear")],
             (f"Жинхэнэ утгаас тогтмол {W(b, 'ins')} зөрөх нь хэвээр. Түүвэр ${nm(k*k)}$ дахин том болсон тул стандарт хазайлт $\\sqrt{{{nm(k*k)}}} = {nm(k)}$ дахин багасна: ${s1} \\div {nm(k)} = {nm(s2)}$.", f"The constant error of ${b}$ stays. The sample is ${nm(k*k)}$ times as large, so the standard deviation is $\\sqrt{{{nm(k*k)}}} = {nm(k)}$ times as small: ${s1} \\div {nm(k)} = {nm(s2)}$."),
             ("Аль алдаа нь хэмжилт бүрд ижил давтагддаг вэ?", "Which of the two errors is repeated in every measurement?"), [eq(f"{s1}/sqrt(Rational({n2},{n1}))", s2)])


@E.kind("figure", 3, [((2, 4, 6, 12), 2), ((2, 4, 6, 8, 10), 2), ((1, 2, 3, 4, 10), 3)])
def _(xs, k):
    mu = Q(sum(xs), len(xs))
    ms = [Q(sum(c), k) for c in combinations(xs, k)]
    assert Q(sum(ms), len(ms)) == mu
    ok = sum(1 for x in ms if abs(x - mu) <= 1)
    v = Q(ok, len(ms))
    ind = Q(sum(1 for x in xs if abs(x - mu) <= 1), len(xs))
    strict = Q(sum(1 for x in ms if abs(x - mu) < 1), len(ms))
    good = ", ".join(f"${'+'.join(map(str, c))}$" for c in combinations(xs, k) if abs(Q(sum(c), k) - mu) <= 1).replace("+", " + ")
    return P(f"Зурагт хайрцаг дахь бүх картыг харуулав. Хайрцгаас ${k}$ картыг санамсаргүй, буцаалтгүй аваад дунджийг нь олно. Энэ дундаж бүх картын дунджаас $1$-ээс ихгүй зөрөх магадлалыг олоорой.{FR[0]}", f"The figure shows all the cards in a box. ${k}$ cards are taken at random without replacement and their mean is found. Find the probability that it differs from the mean of all the cards by at most $1$.{FR[1]}",
             f_(v), ws((ind, "arith", ("Энэ нь нэг картын тухай магадлал. Түүврийн дундаж нэг картаас бага хэлбэлзэнэ.", "That is about a single card. A sample mean varies less than a single card.")), (1 - v, "complement"), (strict, "arith", ("Яг $1$-ээр зөрөх түүвэр ч тохирно.", "Samples that differ by exactly $1$ count too.")), (1, "arith", ("Түүврийн дундаж популяцийн дунджаас $1$-ээс илүү зөрөх тохиолдол бий.", "Some sample means differ by more than $1$ from the population mean.")), f=f_),
             (f"Бүх картын дундаж ${nm(mu)}$. $C_{{{len(xs)}}}^{{{k}}} = {len(ms)}$ түүврээс тохирох нь {good}: нийт ${ok}$. Магадлал ${rat(v)}$.", f"The mean of all the cards is ${nm(mu)}$. Of the $C_{{{len(xs)}}}^{{{k}}} = {len(ms)}$ samples these fit: {good}, that is ${ok}$. The probability is ${rat(v)}$."),
             (f"${k}$ карттай бүх түүврийг бичээд, дунджийг нь олоорой.", f"List all samples of ${k}$ cards and find their means."), [eq(f"Rational({ok},binomial({len(xs)},{k}))", v), eq(f"Rational({'+'.join(map(str, xs))},{len(xs)})", mu)], fig=slots(list(map(str, xs))))


@E.kind("compare", 2, [((("0.2", 100), ("0.1", 36), ("0.5", 400), ("0.5", 100)),), ((("0.8", 100), ("0.2", 400), ("0.9", 225), ("0.5", 100)),), ((("0.1", 900), ("0.5", 2500), ("0.2", 400), ("0.9", 100)),)])
def _(rows):
    L = "ABCD"
    s = [100 * sdc(Q(p), n) for p, n in rows]
    pairs = [(i, j) for i, j in combinations(range(4), 2) if s[i] == s[j]]
    assert len(pairs) == 1
    v = [L[i] for i in pairs[0]]
    t = lambda h: table(h, [[f"${L[i]}$", f"${p}$", f"${n}$"] for i, (p, n) in enumerate(rows)])
    same = [(L[i], L[j]) for i, j in combinations(range(4), 2) if rows[i][1] == rows[j][1] or Q(rows[i][0]) in (Q(rows[j][0]), 1 - Q(rows[j][0]))]
    same = [x for x in same if list(x) != v]
    rest = [x for x in combinations(L, 2) if list(x) != v and x not in same]
    w = []
    for x, y in same + rest:
        i, j = L.index(x), L.index(y)
        fb = ("Түүврийн хэмжээ тэнцүү ч популяцийн хувь өөр.", "The sample sizes are equal, but the population shares have different variability.") if rows[i][1] == rows[j][1] else ("Популяцийн хувь адил хэлбэлзэл өгөх ч түүврийн хэмжээ өөр.", "The population shares alone would give equal variability, but the sample sizes differ.") if (x, y) in same else None
        w.append((ls([x, y]), "not-this") if fb is None else (ls([x, y]), "not-this", fb))
    return P("$A$, $B$, $C$, $D$ популяци бүрээс санамсаргүй түүвэр авна. Популяцийн хувь $p$ ба түүврийн хэмжээ $n$-ийг хүснэгтэд өгөв. Түүврийн хувь $\\hat{p}$-ийн стандарт хазайлт нь тэнцүү хоёр популяцийн үсгийг бичээрэй." + t(["Популяци", "$p$", "$n$"]),
             "A random sample is taken from each of the populations $A$, $B$, $C$, $D$. The table gives the population share $p$ and the sample size $n$. Write the letters of the two populations for which the standard deviation of the sample share $\\hat{p}$ is the same." + t(["Population", "$p$", "$n$"]),
             ls(v), w[:4],
             ("Стандарт хазайлт пунктээр: " + ", ".join(f"${L[i]}$: ${nm(s[i])}$" for i in range(4)) + f". Тэнцүү нь {ls(v)}.", "The standard deviations in points: " + ", ".join(f"${L[i]}$: ${nm(s[i])}$" for i in range(4)) + f". The equal ones are {ls(v)}."),
             ("Дөрвүүлэнг нь томьёогоор бодоорой. $p$ ба $n$ хоёулаа нөлөөлнө.", "Work out all four with the formula. Both $p$ and $n$ matter."), [f"Eq({sde(Q(rows[pairs[0][0]][0]), rows[pairs[0][0]][1])}, {sde(Q(rows[pairs[0][1]][0]), rows[pairs[0][1]][1])})"])


@E.kind("figure", 3, [("0.5", 100, 400, 2, None, "2.5"), ("0.2", 100, 200, -2, 0, "47.5"), ("0.9", 900, 500, None, -1, "16")])
def _(p, n, N, lo, hi, share):
    p, share = Q(p), Q(share)
    s = 100 * sdc(p, n)
    mu = 100 * p
    # the share again from the 68-95 rule
    inside = {1: Q(68), 2: Q(95)}
    assert share == ((100 - inside[2]) / 2 if hi is None else inside[2] / 2 if lo is not None else (100 - inside[1]) / 2)
    v = N * share / 100
    a = None if lo is None else mu + lo * s
    b = None if hi is None else mu + hi * s
    cond = (f"{nm(a)}\\%$-иас их", f"more than ${nm(a)}\\%$") if b is None else (f"{nm(b)}\\%$-иас бага", f"less than ${nm(b)}\\%$") if a is None else (f"{nm(a)}\\%$ ба ${nm(b)}\\%$-ийн хооронд", f"between ${nm(a)}\\%$ and ${nm(b)}\\%$")
    w2 = N - v if a is None or b is None else N * Q(68, 200)
    zt = lo if hi is None else hi if lo is None else lo
    return P(f"Популяцийн ${nm(mu)}\\%$ нь «тийм» гэдэг. Компьютер ${n}$ хүнтэй ${N}$ санамсаргүй түүвэр загварчлав. Түүврийн хувийн тархалтыг зурагт хэвийн муруйгаар үзүүлэв. Ойролцоогоор хэдэн түүврийн хувь ${cond[0]} гарах вэ?{RULE[0]}", f"In a population ${nm(mu)}\\%$ say “yes”. A computer simulates ${N}$ random samples of ${n}$ people. The figure shows the distribution of the sample percents as a normal curve. About how many samples give a percent {cond[1]}?{RULE[1]}",
             m(v), ws((2 * v, "arith", ("Дунджийн хоёр талыг хоёуланг нь тооцжээ. Энд зөвхөн нэг тал хэрэгтэй.", "Both sides of the mean were counted. Only one side is needed here.")), (w2, "arith", ("Энэ нь үлдсэн түүврийн тоо.", "That is the number of the other samples.") if a is None or b is None else ("$2\\sigma$ биш, $1\\sigma$-ийн хувийг авчээ.", "The percent for $1\\sigma$ was used, not the one for $2\\sigma$.")), (share, "arith", ("Энэ нь хувь. Түүврийн тоог асуусан.", "That is a percent. The question asks for the number of samples.")), (N * share / 1000, "arith")),
             (f"Стандарт хазайлт $\\sqrt{{\\frac{{{dec(p)} \\cdot {dec(1-p)}}}{{{n}}}}} = {dec(s/100)}$ буюу ${nm(s)}$ пункт. ${nm(mu + zt*s)}\\%$ нь дунджаас ${abs(zt)}$ стандарт хазайлтын зайд. Будсан хэсэг ${nm(share)}\\%$: ${dec(share/100)} \\cdot {N} = {nm(v)}$.", f"The standard deviation is $\\sqrt{{\\frac{{{dec(p)} \\cdot {dec(1-p)}}}{{{n}}}}} = {dec(s/100)}$, or ${nm(s)}$ {pts(s)}. ${nm(mu + zt*s)}\\%$ is ${abs(zt)}$ standard deviation{'s' if abs(zt) > 1 else ''} from the mean. The shaded part is ${nm(share)}\\%$: ${dec(share/100)} \\cdot {N} = {nm(v)}$."),
             ("Эхлээд түүврийн хувийн стандарт хазайлтыг олоод, заасан хувь дунджаас хэдэн $\\sigma$ зайд байгааг хараарай.", "First find the standard deviation of the sample percent, then see how many $\\sigma$ the given percent is from the mean."), [eq(f"100*{sde(p, n)}", s), eq(f"{N}*{s_(share)}/100", v)],
             fig=bell(int(mu), int(s), ("Түүврийн хувь", "Sample percent"), shade=[(None if a is None else int(a), None if b is None else int(b))]))


# ---------------------------------------------------------------- F
G_NOTE = ("Үнэлгээ $\\pm$ алдааны хязгаар нь үнэмшилтэй муж. $95\\%$-ийн итгэлийн түвшинд хязгаар ойролцоогоор $\\frac{1}{\\sqrt{n}}$.", "The estimate $\\pm$ the margin of error is the plausible range. At the $95\\%$ confidence level the margin is about $\\frac{1}{\\sqrt{n}}$.")
F_ = Part("F", 2, ("Алдааны хязгаар", "The margin of error"),
          ("Хязгаар түүврийн хэмжээнээс хамаарна, популяцийн хэмжээнээс биш.", "The margin depends on the size of the sample, not of the population."),
          ("$\\frac{1}{\\sqrt{n}}$ дүрмээр санал асуулгыг унших, төлөвлөх, нэгтгэх.", "Read, plan and combine polls with the rule $\\frac{1}{\\sqrt{n}}$."), G_NOTE)


def segfig(a, b, x, step):
    path = [[(a, 1), (b, 1)], [(a, .8), (a, 1.2)], [(b, .8), (b, 1.2)]]
    return two(lambda k: plane(x=x, y=(0, 2), paths=path, data=True, xStep=step, yStep=100, xLabel=("Дэмжих хувь", "Percent in favour")[k]))


@F_.kind("figure", 2, [(40, 48, (36, 52)), (25, 35, (20, 40)), (50, 54, (44, 60))])
def _(a, b, x):
    e, c = Q(b - a, 2), Q(a + b, 2)
    n = (100 / e) ** 2
    v = n * c / 100
    assert v.q == 1 and quick(n) == e
    n2 = (Q(100) / (b - a)) ** 2
    return P(f"Санал асуулгаар олсон үнэмшилтэй мужийг зурагт хэрчмээр үзүүлэв. Муж нь үнэлгээ $\\pm \\frac{{1}}{{\\sqrt{{n}}}}$ гэж гарсан. Асуулгад оролцсон хүмүүсээс хэд нь дэмжсэн бэ?", f"The segment in the figure shows the plausible range found by a poll. It was worked out as the estimate $\\pm \\frac{{1}}{{\\sqrt{{n}}}}$. How many of the people in the poll were in favour?",
             m(v), ws((n, "arith", ("Энэ нь асуусан бүх хүний тоо.", "That is the number of all the people asked.")), (n * a / 100, "wrong-end", ("Мужийн зүүн захын хувийг авчээ. Үнэлгээ нь мужийн дунд байдаг.", "The percent at the left end was used. The estimate is in the middle of the range.")), (n2 * c / 100, "arith", ("Мужийн бүтэн уртыг алдааны хязгаар гэж авчээ. Хязгаар нь түүний хагас.", "The whole length of the range was taken as the margin. The margin is half of it.")), (n - v, "arith")),
             (f"Муж ${a}\\%$-иас ${b}\\%$: үнэлгээ ${nm(c)}\\%$, хязгаар ${nm(e)}$ пункт. $\\frac{{1}}{{\\sqrt{{n}}}} = {dec(e/100)}$, $n = {nm(n)}$. ${dec(c/100)} \\cdot {nm(n)} = {nm(v)}$.", f"The range runs from ${a}\\%$ to ${b}\\%$: the estimate is ${nm(c)}\\%$ and the margin ${nm(e)}$ points. $\\frac{{1}}{{\\sqrt{{n}}}} = {dec(e/100)}$, $n = {nm(n)}$. ${dec(c/100)} \\cdot {nm(n)} = {nm(v)}$."),
             ("Мужийн дунд цэг ба хагас уртыг уншаарай.", "Read the middle of the range and half of its length."), [eq(f"(100/Rational({b-a},2))**2*Rational({a+b},200)", v)], fig=segfig(a, b, x, 2))


@F_.kind("figure", 2, [((100, 58), (400, 56), (1600, 52), (2500, 53)), ((100, 62), (400, 54), (625, 55), (1600, 52)), ((400, 57), (2500, 51), (100, 59), (1600, 53))])
def _(*rows):
    L = "KLMN"
    real = [L[i] for i, (n, a) in enumerate(rows) if a - quick(n) > (100 - a) + quick(n)]
    tie = [x for x in L if x not in real]
    assert len(real) == 2 and all(a - quick(n) != 100 - a + quick(n) for n, a in rows)
    top = L[max(range(4), key=lambda i: rows[i][1])]
    oth = [x for x in L if x != top]
    t = lambda h: table(h, [[f"${L[i]}$", f"${n}$", f"${a}\\%$", f"${100-a}\\%$"] for i, (n, a) in enumerate(rows)])
    lead = ", ".join(f"${L[i]}$: ${a} \\pm {nm(quick(n))}$, ${100-a} \\pm {nm(quick(n))}$" for i, (n, a) in enumerate(rows))
    return P(f"Дөрвөн хот тус бүрд хотын даргын төлөө хоёр нэр дэвшигч өрсөлдөв. Хүснэгтэд санал асуулгын хэмжээ $n$ ба хоёр нэр дэвшигчийн хувийг өгөв.{QUICK[0]} Хоёр нэр дэвшигчийн үнэмшилтэй муж давхцахгүй бол тэргүүлэлтийг бодит гэж үзнэ. Тэргүүлэлтийг бодит гэж үзэх хотуудын үсгийг бичээрэй." + t(["Хот", "$n$", "Эхний", "Хоёр дахь"]),
             f"In each of four cities two candidates run for mayor. The table gives the size $n$ of the poll and the percents of the two candidates.{QUICK[1]} If the plausible ranges of the two candidates do not overlap, the lead is taken as real. Write the letters of the cities where the lead is taken as real." + t(["City", "$n$", "First", "Second"]),
             ls(real), [(ls(tie), "not-this", ("Эдгээр хотод мужууд давхцана. Аль нэр дэвшигч түрүүлж байгаа нь тодорхойгүй.", "In these cities the ranges overlap. It is not clear which candidate is ahead.")), (ls(real[:1]), "one-missing"), (ls(real[1:]), "one-missing"), (ls("KLMN"), "not-this", ("Хувь нь илүү байх нь хангалтгүй. Зөрүүг хязгаартай жишээрэй.", "A larger percent is not enough. Compare the gap with the margin."))],
             (f"Мужууд: {lead}. Зөвхөн {ls(real)} хотод давхцахгүй.", f"The ranges are {lead}. Only in cities {ls(real)} do they not overlap."),
             ("Хоёр муж давхцахгүйн тулд хувийн зөрүү хязгаарыг хоёр дахин авснаас их байх ёстой.", "For the ranges not to overlap, the gap must be more than twice the margin."), [f"{(2*rows[L.index(x)][1]-100)} > 200/sqrt({rows[L.index(x)][0]})" for x in real] + [f"{2*rows[L.index(x)][1]-100} < 200/sqrt({rows[L.index(x)][0]})" for x in tie])


@F_.kind("multi-step", 2, [(1600, 25, 60, 0), (2500, 4, 48, 1), (2500, 25, 71, 2)])
def _(n, s, p, i):
    k = Q(n * s, 100)
    e, E0 = quick(k), quick(n)
    v = p - e
    g = [("$60$-аас дээш настай хүн", "aged over $60$"), ("ганцаараа амьдардаг хүн", "living alone"), ("оюутан", "students")][i]
    g2 = [("настнуудын", "older people"), ("ганцаараа амьдардаг хүмүүсийн", "people living alone"), ("оюутнуудын", "students")][i]
    return P(f"Санамсаргүй ${big(n)}$ хүнээс санал асуухад тэдний ${s}\\%$ нь {g[0]} байв. Энэ бүлгийн ${p}\\%$ нь шинэ хуулийг дэмжив.{QUICK[0]} Бүх {g2[0]} дундах дэмжлэгийн хамгийн бага үнэмшилтэй хувийг олоорой.", f"In a random poll of ${big(n)}$ people, ${s}\\%$ were {g[1]}. Of this group ${p}\\%$ support a new law.{QUICK[1]} Find the least plausible percent of support among all {g2[1]}.",
             pc(v), ws((p - E0, "arith", ("Бүх асуулгын $n$-ийг авчээ. Дүгнэлт нэг бүлгийн тухай тул тэр бүлгийн тоог авна.", "The $n$ of the whole poll was used. The conclusion is about one group, so use the size of that group.")), (p + e, "wrong-end"), (p, "no-margin"), f=pc),
             (f"Бүлэгт ${dec(H(s))} \\cdot {n} = {nm(k)}$ хүн байв. Хязгаар $\\frac{{1}}{{\\sqrt{{{nm(k)}}}}}$ буюу ${nm(e)}$ пункт. ${p} - {nm(e)} = {nm(v)}$.", f"There were ${dec(H(s))} \\cdot {n} = {nm(k)}$ people in the group. The margin is $\\frac{{1}}{{\\sqrt{{{nm(k)}}}}}$, or ${nm(e)}$ points. ${p} - {nm(e)} = {nm(v)}$."),
             ("Асуулгад энэ бүлгийн хэдэн хүн орсон бэ?", "How many people of this group were in the poll?"), [eq(f"{p}-100/sqrt({n}*{s}/Integer(100))", v)])


@F_.kind("modelling", 2, [(5, "2.5", 5000), (10, 4, 4000), (4, 2, 2000)])
def _(e1, e2, c):
    e1, e2 = Q(e1), Q(e2)
    n1, n2 = (100 / e1) ** 2, (100 / e2) ** 2
    v = (n2 - n1) * c
    T = lambda x: (f"${big(x)}$ төгрөг", f"${big(x)}$ tugriks")
    lin_ = n1 * e1 / e2
    return P(f"Санал асуулгад нэг хүнээс асуух зардал ${big(c)}$ төгрөг. Захиалагч алдааны хязгаарыг ${nm(e1)}$ пунктээс ${nm(e2)}$ пункт болгож багасгахыг хүсэв.{QUICK[0]} Асуух зардал хэдэн төгрөгөөр нэмэгдэх вэ?", f"In a poll it costs ${big(c)}$ tugriks to ask one person. The client wants the margin of error cut from ${nm(e1)}$ to ${nm(e2)}$ percentage points.{QUICK[1]} By how many tugriks does the cost of asking go up?",
             T(v), [(T((lin_ - n1) * c), "linear", ("Хязгаарын бууралттай ижил харьцаагаар хүний тоог өсгөжээ. Харьцааг квадрат зэрэгт дэвшүүлнэ.", "The number of people was raised in the same ratio as the margin fell. The ratio has to be squared.")), (T(n2 * c), "arith", ("Энэ нь шинэ асуулгын бүтэн зардал. Нэмэгдсэн хэсгийг асуусан.", "That is the whole cost of the new poll. The question asks for the increase.")), (T(n1 * c), "arith", ("Энэ нь анхны зардал.", "That is the first cost.")), (T(n2 - n1), "arith", ("Энэ нь нэмж асуух хүний тоо. Нэг хүний зардлаар үржүүлээрэй.", "That is the number of extra people. Multiply it by the cost for one person."))],
             (f"${nm(e1)}$ пунктэд $n = {nm(n1)}$, ${nm(e2)}$ пунктэд $n = {nm(n2)}$. Нэмж ${nm(n2-n1)}$ хүнээс асууна: ${nm(n2-n1)} \\cdot {big(c)} = {big(v)}$ төгрөг.", f"For ${nm(e1)}$ points $n = {nm(n1)}$ and for ${nm(e2)}$ points $n = {nm(n2)}$. That is ${nm(n2-n1)}$ more people: ${nm(n2-n1)} \\cdot {big(c)} = {big(v)}$ tugriks."),
             ("Хязгаар бүрд хэдэн хүн хэрэгтэйг олоорой.", "Find how many people each margin needs."), [eq(f"((100/{s_(e2)})**2-(100/{s_(e1)})**2)*{c}", v)])


@F_.kind("multi-step", 3, [((400, 52), (1200, 56)), ((100, 40), (300, 48)), ((125, 60), (500, 50))])
def _(a, b):
    N = a[0] + b[0]
    y = Q(a[0] * a[1] + b[0] * b[1], 100)
    p = 100 * y / N
    e = quick(N)
    v = p - e
    t = lambda h: table(h, [[f"${i + 1}$", f"${n}$", f"${q}\\%$"] for i, (n, q) in enumerate((a, b))])
    return P(f"Нэг долоо хоногт нэг хотод хоёр санамсаргүй, хараат бус санал асуулга ижил асуулт тавив. Хоёр асуулгыг нэг том түүвэр болгож нэгтгэв.{QUICK[0]} Нэгтгэсэн түүврийн үнэмшилтэй мужийн доод захыг олоорой." + t(["Асуулга", "$n$", "Дэмжсэн"]),
             f"In one week two independent random polls asked the same question in the same city. The two are put together into one large sample.{QUICK[1]} Find the lower end of the plausible range for the combined sample." + t(["Poll", "$n$", "In favour"]),
             pc(v), ws((Q(a[1] + b[1], 2) - e, "arith", ("Хоёр хувийг шууд дундажлажээ. Түүврүүдийн хэмжээ өөр.", "The two percents were simply averaged. The samples differ in size.")), (p, "no-margin"), (p + e, "wrong-end"), f=pc),
             (f"Дэмжсэн хүн ${nm(Q(a[0]*a[1],100))} + {nm(Q(b[0]*b[1],100))} = {nm(y)}$, нийт ${nm(N)}$: ${nm(p)}\\%$. Хязгаар $\\frac{{1}}{{\\sqrt{{{N}}}}}$ буюу ${nm(e)}$ пункт. ${nm(p)} - {nm(e)} = {nm(v)}$.", f"In favour: ${nm(Q(a[0]*a[1],100))} + {nm(Q(b[0]*b[1],100))} = {nm(y)}$ out of ${nm(N)}$, or ${nm(p)}\\%$. The margin is $\\frac{{1}}{{\\sqrt{{{N}}}}}$, or ${nm(e)}$ points. ${nm(p)} - {nm(e)} = {nm(v)}$."),
             ("Дэмжсэн хүмүүсийн тоог асуулга бүрд олоод нэмээрэй.", "Find the number in favour in each poll and add."), [eq(f"({a[0]}*{a[1]}+{b[0]}*{b[1]})/Integer({N})-100/sqrt({N})", v)])


@F_.kind("recall", 3, [(95,), (90,), (80,)])
def _(c):
    q = H(c)
    v = sum((q if x else 1 - q) * (q if y else 1 - q) for x, y in product((0, 1), repeat=2) if x + y == 1)
    return P(f"Итгэлийн түвшин ${c}\\%$ байх аргаар гаргасан муж ${c}\\%$ тохиолдолд популяцийн жинхэнэ хувийг агуулдаг. Хоёр хараат бус санамсаргүй түүврээс ийм хоёр муж гаргав. Яг нэг нь жинхэнэ хувийг агуулахгүй байх магадлалыг олоорой.{DC[0]}", f"A method with a confidence level of ${c}\\%$ gives ranges that contain the true population percent in ${c}\\%$ of cases. Two such ranges are made from two independent random samples. Find the probability that exactly one of them misses the true percent.{DC[1]}",
             m(v), ws((1 - q, "arith", ("Энэ нь нэг муж алдах магадлал.", "That is the probability that one given range misses.")), (q * q, "arith", ("Энэ нь хоёулаа агуулах магадлал.", "That is the probability that both contain it.")), (2 * (1 - q), "arith", ("Хоёулаа алдах тохиолдлыг хасаагүй байна.", "The case in which both miss was not taken out.")), (q * (1 - q), "arith", ("Аль нь алдахыг хоёр янзаар тооцно.", "There are two ways: either the first or the second one misses."))),
             (f"$2 \\cdot {dec(q)} \\cdot {dec(1-q)} = {dec(v)}$.",) * 2, ("Эхнийх нь алдах, хоёр дахь нь алдах гэсэн хоёр тохиолдлыг нэмээрэй.", "Add the two cases: the first misses, or the second misses."), [eq(f"2*{s_(q)}*(1-{s_(q)})", v)])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Мэдэгдлийг шүүх", "Judging a claim"),
         ("Мэдэгдлийг үнэн гэж таамаглаад, түүвэр хэдэн стандарт хазайлтын зайд буусныг хараарай.", "Suppose the claim is true and see how many standard deviations away the sample lands."),
         ("Таамаглах, хэлбэлзлийг тооцоолох, байршуулах, тохируулсан дүгнэлт хийх.", "Suppose, compute the variability, locate the sample and give a measured verdict."),
         ("$\\sigma_{\\hat{p}} = \\sqrt{\\frac{p(1-p)}{n}}$-д мэдэгдлийн $p$-г орлуулна. $z = \\frac{\\hat{p} - p}{\\sigma_{\\hat{p}}}$. $|z| < 2$ нийцтэй, $2$-оос $3$ хүртэл эргэлзээтэй, $|z| > 3$ нийцгүй.", "Put the claimed $p$ into $\\sigma_{\\hat{p}} = \\sqrt{\\frac{p(1-p)}{n}}$. $z = \\frac{\\hat{p} - p}{\\sigma_{\\hat{p}}}$. $|z| < 2$ is consistent, from $2$ to $3$ strained, $|z| > 3$ incompatible."))


@G.kind("multi-step", 2, [(80, 100, 66, 0), (50, 400, 220, 1), (10, 900, 117, 2)])
def _(p, n, k, i):
    P_, h = H(p), Q(k, n)
    s = sdc(P_, n)
    z = (h - P_) / s
    assert z == (k - n * P_) / root(n * P_ * (1 - P_))
    st = [(f"Цайны компани үйлчлүүлэгчдийн ${p}\\%$ нь шинэ цайг илүүд үздэг гэж мэдэгдэв. Санамсаргүй ${n}$ үйлчлүүлэгчээс ${k}$ нь илүүд үзэв.", f"A tea company claims that ${p}\\%$ of its customers prefer its new tea. In a random sample of ${n}$ customers, ${k}$ prefer it."),
          (f"Тоглоомын зоос ${p}\\%$ магадлалтай сүлдтэй талаараа буудаг гэж мэдэгдэв. ${n}$ шидэлтэд сүлдтэй тал ${k}$ удаа буув.", f"It is claimed that a coin used in a game lands heads with probability ${p}\\%$. In ${n}$ tosses it landed heads ${k}$ times."),
          (f"Үйлдвэр аяганыхаа ${p}\\%$ нь л өнгөний гажигтай гэж мэдэгдэв. Санамсаргүй ${n}$ аяганаас ${k}$ нь гажигтай байв.", f"A factory claims that only ${p}\\%$ of its cups have a flaw in the colour. In a random sample of ${n}$ cups, ${k}$ have a flaw.")][i]
    return P(st[0] + " Мэдэгдэл үнэн гэж үзээд түүврийн $z$ утгыг олоорой.", st[1] + " Suppose the claim is true and find the $z$-score of the sample.",
             m(z), ws((-z, "sign"), (100 * (h - P_), "arith", ("Энэ нь пунктээр илэрхийлсэн зөрүү. Стандарт хазайлтад хуваагаарай.", "That is the difference in points. Divide it by the standard deviation.")), ((h - P_) * root(n), "arith", ("Стандарт хазайлтын оронд $\\frac{1}{\\sqrt{n}}$ авчээ. Мэдэгдлийн $p$-ээр яг тооцоолно.", "$\\frac{1}{\\sqrt{n}}$ was used in place of the standard deviation. Work it out from the claimed $p$.")), (z / root(n), "count-spread", ("Язгуур доор $n$-д хуваагаагүй байна.", "The division by $n$ under the root was left out."))),
             (f"$\\hat{{p}} = {dec(h)}$, $\\sigma_{{\\hat{{p}}}} = \\sqrt{{\\frac{{{dec(P_)} \\cdot {dec(1-P_)}}}{{{n}}}}} = {dec(s)}$. $z = \\frac{{{dec(h)} - {dec(P_)}}}{{{dec(s)}}} = {nm(z)}$.",) * 2,
             ("Язгуур дотор мэдэгдлийн хувийг, хүртвэрт түүвэр ба мэдэгдлийн зөрүүг бичнэ.", "The claimed share goes under the root, and the difference between sample and claim goes on top."), [eq(f"(Rational({k},{n})-{s_(P_)})/{sde(P_, n)}", z)])


@G.kind("figure", 2, [(40, 4, 46), (60, 5, "47.5"), (30, 3, "40.5")])
def _(mu, s, x):
    x = Q(x)
    z = (x - mu) / s
    w = 0 if abs(z) < 2 else 1 if abs(z) <= 3 else 2
    names = [("нийцтэй", "consistent"), ("эргэлзээтэй", "strained"), ("нийцгүй", "incompatible"), ("тодорхойгүй", "unknown")]
    lo, hi = (mu - Q(7, 2) * s, mu + Q(7, 2) * s) if abs(z) < 3 else (mu - Q(5, 2) * s, mu + 4 * s)
    st = Q(s, 2)
    f = lambda v: int(v) if Q(v).q == 1 else float(v)
    return P(f"Мэдэгдэл үнэн бол түүврийн хувь зурагт үзүүлсэн хэвийн муруйгаар хэлбэлзэнэ. Будсан хэсэг нь дунджаас нэг стандарт хазайлтын дотор байгаа хэсэг. Тасархай шугам нь бидний түүврийн үр дүн.{SCALE[0]} Энэ түүвэрт тохирох дүгнэлтийг нэг үгээр бичээрэй.", f"If the claim is true, the sample percent varies as the normal curve in the figure shows. The shaded part is everything within one standard deviation of the mean. The dashed line is the result of our sample.{SCALE[1]} Write the verdict for this sample in one word.",
             names[w], [(names[i], "verdict") if i < 3 else (names[i], "verdict", ("Зургаас дундаж, стандарт хазайлт, түүврийн утга гурвыг уншиж болно.", "The mean, the standard deviation and the sample value can all be read from the figure.")) for i in range(4) if i != w],
             (f"Зургаас дундаж ${mu}$, стандарт хазайлт ${s}$, түүвэр ${nm(x)}$. $z = \\frac{{{nm(x)} - {mu}}}{{{s}}} = {nm(z)}$ тул дүгнэлт: {names[w][0]}.", f"From the figure the mean is ${mu}$, the standard deviation ${s}$ and the sample ${nm(x)}$. $z = \\frac{{{nm(x)} - {mu}}}{{{s}}} = {nm(z)}$, so the verdict is: {names[w][1]}."),
             ("Будсан хэсгийн хагас өргөн нь нэг стандарт хазайлт.", "Half the width of the shaded part is one standard deviation."), [eq(f"({s_(x)}-{mu})/Integer({s})", z), [f"Abs({s_(z)}) < 2", f"And(Abs({s_(z)}) >= 2, Abs({s_(z)}) <= 3)", f"Abs({s_(z)}) > 3"][w]],
             fig=bell(mu, s, ("Түүврийн хувь", "Sample percent"), shade=[(mu - s, mu + s)], marks=[x], x=(f(lo), f(hi)), step=f(st)))


@G.kind("reverse", 3, [(50, 100, 1, 0), (20, 100, -1, 1), (90, 400, -1, 2)])
def _(p, n, sg_, i):
    P_ = H(p)
    s = root(n * P_ * (1 - P_))
    mu = n * P_
    assert s == n * sd(P_, n)
    good = [k for k in range(n + 1) if sg_ * (k - mu) / s > 3]
    v = min(good) if sg_ > 0 else max(good)
    st = [(f"Зоос шударга гэж мэдэгдэв. Түүнийг ${n}$ удаа шидэхэд сүлдтэй тал дунджаар ${nm(mu)}$ удаа буух ёстой. Хамгийн цөөндөө хэдэн удаа сүлдтэй тал буувал $z > 3$ болж, мэдэгдэл «нийцгүй» болох вэ?", f"A coin is claimed to be fair. In ${n}$ tosses it should land heads ${nm(mu)}$ times on average. What is the least number of heads for which $z > 3$, so that the claim is “incompatible”?"),
          (f"Дэлгүүр шоколадныхаа ${p}\\%$-д бэлэг бий гэж мэдэгдэв. Та ${n}$ шоколадыг санамсаргүй авлаа. Хамгийн олондоо хэдэн бэлэг гарвал $z < -3$ болж, мэдэгдэл «нийцгүй» болох вэ?", f"A shop claims that ${p}\\%$ of its chocolate bars hold a prize. You take ${n}$ bars at random. What is the greatest number of prizes for which $z < -3$, so that the claim is “incompatible”?"),
          (f"Үйлдвэр зайныхаа ${p}\\%$ нь $500$ цэнэглэлт даадаг гэж мэдэгдэв. Санамсаргүй ${n}$ зайг шалгана. Хамгийн олондоо хэд нь даавал $z < -3$ болж, мэдэгдэл «нийцгүй» болох вэ?", f"A factory claims that ${p}\\%$ of its batteries last for $500$ charges. ${n}$ batteries are tested at random. What is the greatest number that last for which $z < -3$, so that the claim is “incompatible”?")][i]
    edge = mu + 3 * sg_ * s
    return P(*st, m(v), ws((edge, "arith", (f"Энэ үед $z$ яг ${3*sg_}$ болно. Түүнээс цааш байх ёстой.", f"Here $z$ is exactly ${3*sg_}$. It has to go beyond that.")), (mu + 2 * sg_ * s + sg_, "arith", ("Энэ нь $2$ стандарт хазайлтаас цааш эхний тоо. $3$ хэрэгтэй.", "That is the first number beyond $2$ standard deviations. $3$ are needed.")), (3 * s, "arith", ("Энэ нь зөвхөн $3$ стандарт хазайлт. Дундаж утгаас тоолно.", "That is only the $3$ standard deviations. Count them from the mean."))),
             (f"Тооны дундаж ${nm(mu)}$, стандарт хазайлт $\\sqrt{{{n} \\cdot {dec(P_)} \\cdot {dec(1-P_)}}} = {nm(s)}$. Зааг ${nm(mu)} {'+' if sg_ > 0 else '-'} 3 \\cdot {nm(s)} = {nm(edge)}$, түүнээс цаашхи эхний бүхэл тоо ${v}$.", f"The number has mean ${nm(mu)}$ and standard deviation $\\sqrt{{{n} \\cdot {dec(P_)} \\cdot {dec(1-P_)}}} = {nm(s)}$. The limit is ${nm(mu)} {'+' if sg_ > 0 else '-'} 3 \\cdot {nm(s)} = {nm(edge)}$, and the first whole number beyond it is ${v}$."),
             ("Удаагийн тооны стандарт хазайлт $\\sqrt{np(1-p)}$." if i == 0 else "Ширхгийн тооны стандарт хазайлт $\\sqrt{np(1-p)}$.", "The standard deviation of a count is $\\sqrt{np(1-p)}$."), [f"{sg_}*({v}-{nm(mu)})/sqrt({n}*{s_(P_)}*(1-{s_(P_)})) > 3", f"{sg_}*({v}-({sg_})-{nm(mu)})/sqrt({n}*{s_(P_)}*(1-{s_(P_)})) <= 3"])


@G.kind("compare", 3, [(100, "1.2", 625), (400, "2.4", 100), (900, "-1.5", 3600)])
def _(n1, z1, n2):
    z1 = Q(z1)
    k = root(Q(n2, n1))
    v = z1 * k
    # second way: a claim p = 0.5 and the share that gives z1
    h = Q(1, 2) + z1 * sd(Q(1, 2), n1)
    assert (h - Q(1, 2)) / sd(Q(1, 2), n2) == v
    up = k > 1
    return P(f"Мэдэгдлийг ${big(n1)}$ хүнтэй санамсаргүй түүврээр шалгахад $z = {nm(z1)}$ гарав. Ижил мэдэгдлийг ${big(n2)}$ хүнтэй санамсаргүй түүврээр шалгахад түүврийн хувь яг ижил гарсан бол $z$ хэд байх вэ?", f"A claim is tested with a random sample of ${big(n1)}$ people, and $z = {nm(z1)}$. If the same claim is tested with a random sample of ${big(n2)}$ people and the sample share comes out exactly the same, what is $z$?",
             m(v), ws((z1, "arith", ("Хувийн зөрүү хэвээр ч стандарт хазайлт нь өөрчлөгдөнө.", "The difference in the shares stays, but the standard deviation changes.")), (z1 * k * k, "linear", ("$z$ нь $n$-тэй биш, $\\sqrt{n}$-тэй пропорционал.", "$z$ is proportional to $\\sqrt{n}$, not to $n$.")), (z1 / k, "swapped", ("Чиглэл эсрэг байна. Том түүвэрт ижил зөрүү илүү жинтэй.", "The direction is wrong. In a larger sample the same difference weighs more.")), (-v, "sign", ("Зөрүүний тэмдэг өөрчлөгдөхгүй.", "The sign of the difference does not change."))),
             (f"Хувийн зөрүү хэвээр, стандарт хазайлт $\\frac{{1}}{{\\sqrt{{n}}}}$-тэй пропорционал. Тиймээс $z = {nm(z1)} \\cdot \\sqrt{{\\frac{{{n2}}}{{{n1}}}}} = {nm(z1)} \\cdot {nm(k)} = {nm(v)}$.", f"The difference in the shares stays, and the standard deviation is proportional to $\\frac{{1}}{{\\sqrt{{n}}}}$. So $z = {nm(z1)} \\cdot \\sqrt{{\\frac{{{n2}}}{{{n1}}}}} = {nm(z1)} \\cdot {nm(k)} = {nm(v)}$."),
             ("$z$-ийн хүртвэр өөрчлөгдөх үү? Хуваарь нь хэд дахин өөрчлөгдөх вэ?", "Does the top of the fraction for $z$ change? By what factor does the bottom change?"), [eq(f"{s_(z1)}*sqrt(Rational({n2},{n1}))", v)])


@G.kind("compare", 3, [(100, 15, (10, 20, 50)), (100, 86, (50, 80, 90)), (100, 42, (36, 20, 50))])
def _(n, k, ps):
    h = Q(k, n)
    L = "ABC"
    z = [(h - H(p)) / sdc(H(p), n) for p in ps]
    ok = [L[i] for i in range(3) if abs(z[i]) < 2]
    assert len(ok) == 2 and all(abs(x) != 2 for x in z)
    bad = [x for x in L if x not in ok]
    t = lambda h_: table(h_, [[f"${L[i]}$", f"${p}\\%$"] for i, p in enumerate(ps)])
    zt = ", ".join(f"${L[i]}$: ${nm(x)}$" if Q(x).q in (1, 2, 4, 5, 10) else f"${L[i]}$: ${rat(x)}$" for i, x in enumerate(z))
    st_ = ", ".join(f"${L[i]}$: ${nm(100*sd(H(p), n))}$" for i, p in enumerate(ps))
    return P(f"Санамсаргүй ${n}$ хүнээс ${k}$ нь өглөө бүр цай уудаг гэж хариулав. Бүх хүн амын дундах ийм хүмүүсийн хувийн тухай гурван мэдэгдэл бий. $|z| < 2$ байвал мэдэгдлийг түүвэртэй нийцтэй гэнэ. Түүвэртэй нийцтэй мэдэгдлүүдийн үсгийг бичээрэй." + t(["Мэдэгдэл", "Популяцийн хувь"]),
             f"In a random sample of ${n}$ people, ${k}$ drink tea every morning. There are three claims about the percent of such people in the whole population. A claim is consistent with the sample if $|z| < 2$. Write the letters of the claims that are consistent with the sample." + t(["Claim", "Population percent"]),
             ls(ok), [(ls(bad), "not-this"), (ls(ok[:1]), "one-missing", ("Нэг түүвэр хэд хэдэн мэдэгдэлтэй нийцэж болно.", "One sample can be consistent with several claims.")), (ls(ok[1:]), "one-missing", ("Нэг түүвэр хэд хэдэн мэдэгдэлтэй нийцэж болно.", "One sample can be consistent with several claims.")), (ls(L), "not-this")],
             (f"$\\hat{{p}} = {dec(h)}$. Стандарт хазайлт пунктээр {st_}. $z$ утга {zt}. Нийцтэй нь {ls(ok)}.", f"$\\hat{{p}} = {dec(h)}$. The standard deviations in points are {st_}. The $z$-scores are {zt}. The consistent ones are {ls(ok)}."),
             ("Мэдэгдэл бүрийн $p$ өөр тул стандарт хазайлт ч өөр.", "Each claim has its own $p$, so each has its own standard deviation."), [f"Abs({s_(h)}-{s_(H(ps[L.index(x)]))})/{sde(H(ps[L.index(x)]), n)} < 2" for x in ok] + [f"Abs({s_(h)}-{s_(H(ps[L.index(x)]))})/{sde(H(ps[L.index(x)]), n)} > 2" for x in bad])


@G.kind("figure", 2, [({2: 1, 3: 5, 4: 9, 5: 11, 6: 7, 7: 5, 8: 2},), ({1: 1, 2: 2, 3: 7, 4: 12, 5: 15, 6: 12, 7: 7, 8: 3, 9: 1},), ({1: 1, 2: 1, 3: 2, 4: 4, 5: 5, 6: 4, 7: 2, 8: 1},)])
def _(c):
    xs = sorted(x for x, f in c.items() for _ in range(f))
    N = len(xs)
    k = N // 20
    assert 20 * k == N
    rest = xs[k:-k]
    a, b = rest[0], rest[-1]
    ch = lambda q: pr(q[0], q[-1])
    return P(f"«Хүмүүсийн тал нь шинэ ундааг илүүд үздэг» гэсэн мэдэгдлийг үнэн гэж үзээд $10$ хүнтэй ${N}$ түүврийг компьютероор загварчлав. Цэг бүр нь нэг түүвэрт хэдэн хүн илүүд үзсэнийг харуулна. Хамгийн бага $5\\%$ ба хамгийн их $5\\%$ түүврийг хасахад үлдсэн $90\\%$ нь хэдээс хэдийн хооронд байна вэ? Хариуг (хамгийн бага, хамгийн их) хосоор бичээрэй.",
             f"A computer simulates ${N}$ samples of $10$ people as if the claim “half of all people prefer the new drink” were true. Each dot shows how many people in one sample prefer it. The lowest $5\\%$ and the highest $5\\%$ of the samples are removed. Between what values do the remaining $90\\%$ lie? Write a pair (least, greatest).",
             ch(rest), [(ch(xs), "arith", ("Захын түүврүүдийг хасаагүй байна.", "The samples at the ends were not removed.")), (pr(a, xs[-1]), "one-missing", ("Зөвхөн доод захаас хасжээ.", "Only the lower end was cut.")), (pr(xs[0], b), "one-missing", ("Зөвхөн дээд захаас хасжээ.", "Only the upper end was cut.")), (pr(a + 1, b - 1), "arith", ("Хэт олон түүврийг хасжээ. $5\\%$ нь хэдэн цэг болохыг бодоорой.", "Too many samples were removed. Work out how many dots $5\\%$ is."))],
             (f"${N}$ түүврийн $5\\%$ нь ${k}$. Зүүн захаас ${k}$, баруун захаас ${k}$ цэг хасвал үлдсэн нь ${a}$ ба ${b}$ хооронд байна. Мэдэгдэл үнэн бол түүврийн үр дүн ихэвчлэн энэ мужид гарна.", f"$5\\%$ of ${N}$ samples is ${k}$. With ${k}$ removed on the left and ${k}$ on the right, the rest lie between ${a}$ and ${b}$. If the claim is true, the result of a sample is usually in this range."),
             (f"${N}$ түүврийн $5\\%$ нь хэдэн цэг вэ?", f"How many dots are $5\\%$ of the ${N}$ samples?"), [eq(f"{N}*5/Integer(100)", k), f"And({sum(f for x, f in c.items() if x < a)} <= {k}, {sum(f for x, f in c.items() if x <= a)} > {k})", f"And({sum(f for x, f in c.items() if x > b)} <= {k}, {sum(f for x, f in c.items() if x >= b)} > {k})"],
             fig=dotplot(c, ("Илүүд үзсэн хүний тоо", "People who prefer it"), ("Түүврийн тоо", "Samples"), x=(0, 10)))


@G.kind("figure", 3, [((9, 8, 5), (6, 4, 3)), ((12, 10, 9), (7, 6, 4)), ((10, 8), (9, 5, 4, 3))])
def _(a, b):
    al = a + b
    k = len(a)
    cs = list(combinations(al, k))
    good = [c for c in cs if Q(sum(c), k) - Q(sum(al) - sum(c), len(b)) >= Q(sum(a), k) - Q(sum(b), len(b))]
    assert len(good) == sum(1 for c in cs if sum(c) >= sum(a))
    v = Q(len(good), len(cs))
    L = lambda t: ", ".join(f"${x}$" for x in t)
    t = lambda h, r: table(h, [[r[0], L(a)], [r[1], L(b)]])
    lst = "; ".join(L(sorted(c, reverse=True)) for c in good)
    return P(f"Ой тогтоолтын дасгалын туршилтад ${len(al)}$ хүнийг сугалаагаар хоёр бүлэгт хуваажээ. Хүснэгтэд онооных нь жагсаалтыг өгөв. Дасгал огт нөлөөгүй бол хүн бүр аль ч бүлэгт орсон ижил оноо авах байв. Тэгвэл бүх боломжит хуваарилалтын ямар хэсэгт дасгалын бүлгийн дундаж туршилтынхаас багагүй гарах вэ?{FR[0]}" + t(["Бүлэг", "Оноо"], ["дасгал", "хяналт"]),
             f"In an experiment with memory exercises ${len(al)}$ people were divided by lot into two groups. The table gives their scores. If the exercises have no effect, everyone would get the same score in either group. In that case, in what fraction of all possible assignments is the mean of the exercise group at least as large as in the experiment?{FR[1]}" + t(["Group", "Scores"], ["exercises", "control"]),
             f_(v), ws((Q(len(good) - 1, len(cs)), "arith", ("Туршилтад гарсан хуваарилалтыг өөрийг нь тооцоогүй байна.", "The assignment that really happened was not counted.")), (Q(1, 2), "arith", ("Бүх хуваарилалт адил боломжтой ч тэдний цөөхөн нь л ийм том дундаж өгнө.", "All assignments are equally likely, but only a few give such a large mean.")), (2 * v, "arith", ("Эсрэг талын хуваарилалтыг бас тооцжээ. Асуулт зөвхөн дасгалын бүлэг их гарсан тохиолдлын тухай.", "The opposite assignments were counted too. The question is only about a larger mean in the exercise group.")), f=f_),
             (f"$C_{{{len(al)}}}^{{{k}}} = {len(cs)}$ хуваарилалт бий. Дасгалын бүлгийн нийлбэр ${sum(a)}$ буюу түүнээс их байх нь {lst}: нийт ${len(good)}$. Хэсэг нь $\\frac{{{len(good)}}}{{{len(cs)}}}" + (f" = {rat(v)}$." if v.q != len(cs) else "$."), f"There are $C_{{{len(al)}}}^{{{k}}} = {len(cs)}$ assignments. The exercise group has a sum of ${sum(a)}$ or more for {lst}: ${len(good)}$ in all. The fraction is $\\frac{{{len(good)}}}{{{len(cs)}}}" + (f" = {rat(v)}$." if v.q != len(cs) else "$.")),
             (f"Бүх ${len(al)}$ оноог нэгтгээд, нийлбэр нь ${sum(a)}$ буюу түүнээс их ${k}$ оноог хайгаарай.", f"Put all ${len(al)}$ scores together and look for ${k}$ of them with a sum of ${sum(a)}$ or more."), [eq(f"Rational({len(good)},binomial({len(al)},{k}))", v)])


# ---------------------------------------------------------------- H
Hh = Part("H", 3, ("Алдааг олох ба холимог бодлого", "Find the mistake, and mixed problems"),
          ("Тооцооноос өмнө өгөгдөл хаанаас, хэдэн хүнээс ирснийг шалгаарай.", "Before you calculate, check where the data came from and how many people gave them."),
          ("Буруу дүгнэлтийг тоогоор засаж, хэд хэдэн алхмыг холбох.", "Correct a wrong conclusion with numbers and join several steps."),
          ("Эхлээд арга, дараа нь $n$, эцэст нь хэлбэлзэл. $\\pm$ нь хазайлтыг хамардаггүй.", "First the method, then $n$, and the variability last. The $\\pm$ does not cover bias."))


@Hh.kind("find-the-mistake", 2, [(400, 2, "Дорж", "Dorj"), (100, 3, "Анужин", "Anujin"), (250, 4, "Тэмүүлэн", "Temuulen")])
def _(n, k, mn, en):
    v = n * k * k
    w = {2: ("хоёр", "half as large"), 3: ("гурав", "a third as large"), 4: ("дөрөв", "a quarter as large")}[k]
    return P(f"Санал асуулгад санамсаргүй ${n}$ хүн оролцов. Түүврийн хувийн стандарт хазайлтыг {w[0]} дахин багасгахын тулд {mn} «${n} \\cdot {k} = {n*k}$ хүнээс асуухад хангалттай» гэв. Алдааг засаад, хэрэгтэй хүний тоог бичээрэй.", f"A poll asked ${n}$ people at random. To make the standard deviation of the sample share {w[1]}, {en} says: “It is enough to ask ${n} \\cdot {k} = {n*k}$ people.” Correct the mistake and write the number of people needed.",
             m(v), ws((n * k, "linear", ("Энэ бол алдаатай хариу. Хэлбэлзэл $\\sqrt{n}$-ээр багасдаг.", "That is the mistaken answer. The variability falls with $\\sqrt{n}$.")), (v - n, "arith", ("Энэ нь нэмж асуух хүний тоо. Нийт тоог асуусан.", "That is the number of extra people. The question asks for the total.")), (n * k ** 3, "arith"), (n + k * k, "arith")),
             (f"Хэлбэлзэл $\\frac{{1}}{{\\sqrt{{n}}}}$-тэй пропорционал. Түүнийг ${k}$ дахин багасгахад $n$-ийг ${k}^2 = {k*k}$ дахин өсгөнө: ${n} \\cdot {k*k} = {v}$.", f"The variability is proportional to $\\frac{{1}}{{\\sqrt{{n}}}}$. To divide it by ${k}$, multiply $n$ by ${k}^2 = {k*k}$: ${n} \\cdot {k*k} = {v}$."),
             (f"$\\sqrt{{n}}$ хэд дахин өсөх ёстой вэ?", f"How many times as large must $\\sqrt{{n}}$ become?"), [eq(f"sqrt(Rational({v},{n}))", k)])


@Hh.kind("find-the-mistake", 2, [(40000, 400), (1000000, 2500), (10000, 625)])
def _(N, n):
    v, w = quick(n), quick(N)
    return P(f"Хотын ${big(N)}$ оршин суугчаас санамсаргүй ${n}$ хүнээс асуув. Сувд алдааны хязгаарыг $\\frac{{1}}{{\\sqrt{{{big(N)}}}}}$ буюу ${nm(w)}$ пункт гэж бодов. Алдааг засаад, хязгаарыг пунктээр бичээрэй.", f"${n}$ of the ${big(N)}$ residents of a city were asked at random. Suvd works out the margin of error as $\\frac{{1}}{{\\sqrt{{{big(N)}}}}}$, or ${nm(w)}$ percentage {pts(w)}. Correct the mistake and write the margin in points.",
             m(v), ws((w, "arith", ("Энэ бол алдаатай хариу. Хязгаар популяциас биш, түүврээс хамаарна.", "That is the mistaken answer. The margin depends on the sample, not on the population.")), (Q(100 * n, N), "arith", ("Энэ нь асуусан хүмүүс хотын хэдэн хувь болохыг харуулна.", "That is what percent of the city was asked.")), (2 * v, "arith"), (v / 2, "arith")),
             (f"Дүрэмд түүврийн хэмжээ $n = {n}$ орно: $\\frac{{1}}{{\\sqrt{{{n}}}}} = {dec(v/100)}$ буюу ${nm(v)}$ пункт. Популяци түүврээс хамаагүй том тул хэмжээ нь бараг нөлөөлөхгүй.", f"The rule uses the size of the sample, $n = {n}$: $\\frac{{1}}{{\\sqrt{{{n}}}}} = {dec(v/100)}$, or ${nm(v)}$ points. The population is much larger than the sample, so its size hardly matters."),
             ("Дүрэм дэх $n$ нь юуны тоо вэ?", "What does $n$ count in the rule?"), [eq(f"100/sqrt({n})", v)])


@Hh.kind("find-the-mistake", 2, [((75, 45), (40, 28)), ((120, 54), (50, 30)), ((80, 36), (25, 13))])
def _(a, b):
    x, y = Q(100 * a[1], a[0]), Q(100 * b[1], b[0])
    v = y - x
    assert v > 0 and a[1] > b[1]
    t = lambda h, r: table(h, [[r[0], f"${a[0]}$", f"${a[1]}$"], [r[1], f"${b[0]}$", f"${b[1]}$"]])
    return P(f"Ханиадны шинэ эмийн туршилтад хүмүүсийг санамсаргүй хуваарилжээ. Билгүүн «Шинэ эмээр ${a[1]}$, плацебогоор ${b[1]}$ хүн эдгэрсэн тул шинэ эм илүү» гэв. Алдааг засаарай: эдгэрсэн хүмүүсийн хувь плацебо бүлэгт хэдэн пунктээр их байна вэ?" + t(["Бүлэг", "Хүн", "Эдгэрсэн"], ["шинэ эм", "плацебо"]),
             f"In a trial of a new cold medicine people were assigned at random. Bilguun says: “${a[1]}$ people got well with the new medicine and ${b[1]}$ with the placebo, so the new medicine is better.” Correct the mistake: by how many percentage points is the percent who got well higher in the placebo group?" + t(["Group", "People", "Got well"], ["new medicine", "placebo"]),
             m(v), ws((a[1] - b[1], "arith", ("Энэ нь хүний тооны зөрүү. Бүлгүүдийн хэмжээ өөр.", "That is a difference of counts. The groups differ in size.")), (y, "arith", ("Энэ нь плацебо бүлгийн хувь өөрөө.", "That is the percent in the placebo group itself.")), (a[0] - b[0], "arith", ("Энэ нь бүлгүүдийн хэмжээний зөрүү.", "That is the difference in the sizes of the groups.")), (x, "arith", ("Энэ нь эмийн бүлгийн хувь.", "That is the percent in the medicine group."))),
             (f"Шинэ эм $\\frac{{{a[1]}}}{{{a[0]}}} = {nm(x)}\\%$, плацебо $\\frac{{{b[1]}}}{{{b[0]}}} = {nm(y)}\\%$. Плацебо бүлэгт ${nm(y)} - {nm(x)} = {nm(v)}$ пунктээр их тул энэ дүн шинэ эм илүү гэдгийг харуулахгүй.", f"New medicine $\\frac{{{a[1]}}}{{{a[0]}}} = {nm(x)}\\%$, placebo $\\frac{{{b[1]}}}{{{b[0]}}} = {nm(y)}\\%$. The placebo group is ${nm(y)} - {nm(x)} = {nm(v)}$ points higher, so these results do not show that the new medicine is better."),
             ("Эдгэрсэн хүний тоог бүлгийнх нь хэмжээнд хуваагаарай.", "Divide the number who got well by the size of the group."), [eq(f"100*Rational({b[1]},{b[0]})-100*Rational({a[1]},{a[0]})", v)])


@Hh.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    S_ = [("Санамсаргүй түүвэрт асуусан хүний тоог хоёр дахин өсгөхөд $\\frac{1}{\\sqrt{n}}$ дүрмээр олсон алдааны хязгаар яг хоёр дахин багасна.", "When the number of people in a random sample is doubled, the margin of error found by the rule $\\frac{1}{\\sqrt{n}}$ becomes exactly half as large.", 2),
          ("Түүврийн хувь $\\hat{p}$ нь $\\hat{p}$ $\\pm$ алдааны хязгаар гэсэн мужид багтана.", "The sample share $\\hat{p}$ lies in the range $\\hat{p}$ $\\pm$ the margin of error.", 0),
          ("$400$ хүнтэй санамсаргүй түүврийн хувь $100$ хүнтэй санамсаргүй түүврийнхээс популяцийн жинхэнэ хувьд илүү ойр гарна.", "The share in a random sample of $400$ is closer to the true population share than the share in a random sample of $100$.", 1)][i]
    wd = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    k = S_[2]
    why = [("Хязгаар $\\frac{1}{\\sqrt{n}}$-ээр өөрчлөгдөх тул $n$ хоёр дахин өсөхөд зөвхөн $\\sqrt{2}$ дахин багасна.", "The margin changes like $\\frac{1}{\\sqrt{n}}$, so doubling $n$ divides it only by $\\sqrt{2}$."),
           ("$\\hat{p}$ нь мужийн яг дунд байдаг. Муж агуулахгүй байж болох зүйл бол популяцийн жинхэнэ хувь $p$.", "$\\hat{p}$ is the very middle of the range. What the range may fail to contain is the true population share $p$."),
           ("Том түүврийн хэлбэлзэл бага тул ихэвчлэн ойр гарна, гэвч жижиг түүвэр азаар үнэнд илүү ойр буух тохиолдол бий.", "The larger sample varies less, so it is usually closer, but by luck the smaller one can land nearer to the truth.")][i]
    hint = [("$n = 100$ ба $n = 200$ үеийн хязгаарыг жишээрэй.", "Compare the margins for $n = 100$ and $n = 200$."), ("Мужийн дунд цэг юу вэ?", "What is the middle of the range?"), ("Том түүвэр азгүй, жижиг нь азтай байж болох уу?", "Can the large sample be unlucky and the small one lucky?")][i]
    fb = [[("Хязгаар $\\sqrt{2}$ дахин л багасдаг.", "The margin only gets $\\sqrt{2}$ times as small.")] * 3,
          [("Энэ нь ямар ч түүвэрт адил: $\\hat{p}$ хаана байрлахыг бодоорой.", "It is the same for every sample: think where $\\hat{p}$ lies in the range.")] * 3,
          [("Жижиг түүвэр азаар илүү ойр гарах нь бий.", "By luck the smaller sample is closer now and then."), None, ("Том түүврийн хэлбэлзэл бага тул ихэвчлэн ойр гардаг.", "The larger sample varies less, so it is usually closer.")]][i]
    return P(f"Дараах өгүүлбэр хэр олонтаа үнэн бэ? «{S_[0]}» «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", f"How often is this statement true? “{S_[1]}” Write one of the answers “always”, “sometimes”, “never”.",
             wd[k], [(wd[j], "word", fb[j]) for j in range(3) if j != k] + [(("зөвхөн том популяцид", "only for a large population"), "word", ("Популяцийн хэмжээ энд нөлөөлөхгүй.", "The size of the population does not matter here."))],
             why, hint, None)


@Hh.kind("reverse", 3, [(60, 20, 75), (20, 40, 60), (40, 10, 50)])
def _(r1, r2, o):
    sol = [h for h in range(1, 100) if Q(h * r1, h * r1 + (100 - h) * r2) == H(o)]
    assert len(sol) == 1
    v = sol[0]
    fwd = Q(100 * o * r1, o * r1 + (100 - o) * r2)
    t = lambda h, r: table(h, [[r[0], pc(r1)], [r[1], pc(r2)]])
    return P(f"Компани бүх ажилтандаа асуулга илгээв. Хүснэгтэд хоёр бүлгийн хэдэн хувь нь хариулсныг өгөв. Хариулсан хүмүүсийн ${o}\\%$ нь ажилдаа сэтгэл хангалуун байв. Бүх ажилтны хэдэн хувь нь сэтгэл хангалуун вэ?" + t(["Ажилтан", "Хариулсан"], ["хангалуун", "хангалуун бус"]),
             f"A company sent a form to all its workers. The table shows what percent of each group answered. Of those who answered, ${o}\\%$ are happy with their job. What percent of all the workers are happy with their job?" + t(["Workers", "Answered"], ["happy", "unhappy"]),
             pc(v), ws((o, "arith", ("Энэ нь хариулсан хүмүүсийн хувь. Хоёр бүлэг өөр хувиар хариулсан.", "That is the percent among those who answered. The two groups answered at different rates.")), *([] if fwd.q != 1 else [(fwd, "arith", ("Хариулсан хувиар дахин үржүүлжээ. Эсрэгээр нь хуваах хэрэгтэй.", "The rate of answering was applied once more. It has to be undone by dividing."))]), (Q(o * r1, 100), "arith"), (r1, "arith", ("Энэ нь хангалуун ажилтнуудын хэдэн хувь нь хариулсныг харуулна.", "That is the percent of happy workers who answered.")), f=pc),
             (f"$100$ хариулт авъя: ${o}$ нь хангалуун, ${100-o}$ нь хангалуун бус. Тэд ${o} \\div {dec(H(r1))} = {nm(o/H(r1))}$ ба ${100-o} \\div {dec(H(r2))} = {nm((100-o)/H(r2))}$ ажилтныг төлөөлнө. $\\frac{{{nm(o/H(r1))}}}{{{nm(o/H(r1)+(100-o)/H(r2))}}} = {v}\\%$.", f"Take $100$ answers: ${o}$ happy and ${100-o}$ unhappy. They stand for ${o} \\div {dec(H(r1))} = {nm(o/H(r1))}$ and ${100-o} \\div {dec(H(r2))} = {nm((100-o)/H(r2))}$ workers. $\\frac{{{nm(o/H(r1))}}}{{{nm(o/H(r1)+(100-o)/H(r2))}}} = {v}\\%$."),
             ("$100$ хариулт ирсэн гэж бодоод, бүлэг бүр хэдэн ажилтантай байсныг буцааж олоорой.", "Imagine $100$ answers and work back to the number of workers in each group."), [eq(f"100*{v}*{r1}/Integer({v}*{r1}+(100-{v})*{r2})", o)])


@Hh.kind("multi-step", 3, [(84, 50), (57, 200), ("68.75", 30)])
def _(p, lim):
    p = Q(p)
    ns = [n for n in range(1, lim) if (p * n / 100).q == 1]
    assert len(ns) == 1
    n = ns[0]
    e = quick(n)
    v = p - e
    return P(f"Зар: «Асуусан хүмүүсийн яг ${nm(p)}\\%$ нь манай саванг санал болгов.» Жижиг бичгээр: «{W(lim, 'abl')} цөөн хүнээс асуусан.» Түүврийг санамсаргүй гэж үзье.{QUICK[0]} Үнэмшилтэй мужийн доод захыг олоорой.", f"An advertisement says: “Exactly ${nm(p)}\\%$ of the people we asked recommend our soap.” In small print it says: “Fewer than ${lim}$ people were asked.” Suppose that the sample was random.{QUICK[1]} Find the lower end of the plausible range.",
             pc(v), ws(*([(p + e, "wrong-end")] if p + e <= 100 else []), (p, "no-margin"), (p - e / 2, "arith", ("Хязгаарын хагасыг л хасжээ.", "Only half of the margin was subtracted.")), (n, "arith", ("Энэ нь асуусан хүний тоо.", "That is the number of people asked.")), f=pc),
             (f"${nm(p)}\\% = {rat(p/100)}$ тул хүний тоо {W(n, 'gen')} үржвэр байна. {W(lim, 'abl')} бага ийм тоо нь зөвхөн ${n}$. Хязгаар $\\frac{{1}}{{\\sqrt{{{n}}}}}$ буюу ${nm(e)}$ пункт. ${nm(p)} - {nm(e)} = {nm(v)}$.", f"${nm(p)}\\% = {rat(p/100)}$, so the number of people is a multiple of ${n}$. The only one below ${lim}$ is ${n}$ itself. The margin is $\\frac{{1}}{{\\sqrt{{{n}}}}}$, or ${nm(e)}$ points. ${nm(p)} - {nm(e)} = {nm(v)}$."),
             ("Хувийг хураасан бутархай болгоорой. Хуваарь нь хүний тооны тухай юу хэлэх вэ?", "Write the percent as a fraction in lowest terms. What does the denominator say about the number of people?"), [eq(f"{s_(p)}-100/sqrt(denom({s_(p/100)}))", v)])


@Hh.kind("multi-step", 3, [(20, "0.36"), (10, "0.6"), (14, "0.49")])
def _(k, q):
    assert abs(Fr(95, 100) ** k - Fr(q)) < Fr(1, 200)
    q = Q(q)
    v = 1 - q
    return P(f"Эрдэмтэд ${k}$ өөр ургамлын цай ой тогтоолтыг сайжруулдаг эсэхийг хараат бусаар шалгав. Үнэндээ аль нь ч нөлөөгүй. Нөлөөгүй цайны туршилт $0.05$ магадлалтай санамсаргүйгээр «нөлөөтэй» гэсэн дүн өгдөг. Дор хаяж нэг цай «нөлөөтэй» гарах магадлалыг олоорой. $0.95^{{{k}}} \\approx {dec(q)}$ гэж авна.", f"Scientists test independently whether ${k}$ different herbal teas improve memory. In fact none of them has any effect. The test of a tea with no effect still says “it works” by chance with probability $0.05$. Find the probability that at least one tea seems to work. Take $0.95^{{{k}}} \\approx {dec(q)}$.",
             m(v), ws((q, "complement", ("Энэ нь аль ч цай «нөлөөтэй» гарахгүй байх магадлал.", "That is the probability that no tea seems to work.")), (Q(5, 100), "arith", ("Энэ нь нэг цайны магадлал.", "That is the probability for one tea.")), (Q(5 * k, 100), "arith", ("Магадлалуудыг шууд нэмжээ. Хэд хэдэн цай зэрэг «нөлөөтэй» гарч болно.", "The probabilities were simply added. Several teas may seem to work at the same time.")), (Q(95, 100), "complement", ("Энэ нь нэг цай «нөлөөтэй» гарахгүй байх магадлал.", "That is the probability that one tea does not seem to work."))),
             (f"Бүх ${k}$ туршилт зөв дүн өгөх магадлал $0.95^{{{k}}} \\approx {dec(q)}$. Эсрэг үзэгдэл $1 - {dec(q)} = {dec(v)}$. Олон зүйл шалгаад ганц амжилтыг нь мэдээлэх нь ийм учраас төөрөгдүүлдэг.", f"All ${k}$ tests are right with probability $0.95^{{{k}}} \\approx {dec(q)}$. The opposite event has $1 - {dec(q)} = {dec(v)}$. That is why testing many things and reporting only one success misleads."),
             ("«Дор хаяж нэг» гэсэн үзэгдлийн эсрэгийг бодоорой.", "Think of the opposite of “at least one”."), [eq(f"1-{s_(q)}", v), f"Abs(Rational(19,20)**{k}-{s_(q)}) < Rational(1,200)"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг нэг бодлогод холбоно.", "Each problem joins several ideas."),
         ("Хэлбэлзлийн хуулийг тэгшитгэл, тэнцэтгэл биш болгож бодох.", "Turn the law of variability into equations and inequalities."),
         ("Үл мэдэгдэгчийг тэмдэглээд, $z$ эсвэл алдааны хязгаарын томьёонд орлуулна.", "Name the unknown and put it into the formula for $z$ or for the margin of error."))


@Z.kind("multi-step", 4, [(100, 60, 1), (100, 62, "1.5"), (400, 230, 2)])
def _(n, k, z):
    z = Q(z)
    d = k - Q(n, 2)
    z0 = 2 * d / root(n)
    N = (2 * d / z) ** 2
    assert N.q == 1 and (N - n) % 2 == 0
    heads = k + (N - n) / 2
    assert (heads / N - Q(1, 2)) / sd(Q(1, 2), int(N)) == z
    v = N - n
    return P(f"Зоосыг ${n}$ удаа шидэхэд ${k}$ удаа сүлдтэй тал буув. Зоос шударга гэж үзвэл $z = {nm(z0)}$. Дараагийн шидэлтүүдийн яг хагаст нь сүлдтэй тал буув. Бүх шидэлтийг нийлүүлэхэд $z = {nm(z)}$ болсон бол нэмж хэдэн удаа шидсэн бэ?", f"A coin is tossed ${n}$ times and lands heads ${k}$ times. For a fair coin this gives $z = {nm(z0)}$. Exactly half of the tosses after that are heads. For all the tosses together $z = {nm(z)}$. How many more times was the coin tossed?",
             m(v), ws((N, "arith", ("Энэ нь нийт шидэлтийн тоо.", "That is the number of all the tosses.")), (n * z0 / z - n, "linear", ("$z$ нь $\\frac{1}{n}$-ээр биш, $\\frac{1}{\\sqrt{n}}$-ээр буурна.", "$z$ falls like $\\frac{1}{\\sqrt{n}}$, not like $\\frac{1}{n}$.")), (n * z0 / z, "linear", ("$z$ нь $\\frac{1}{\\sqrt{n}}$-ээр буурна, мөн энэ нь нийт шидэлт болж гарчээ.", "$z$ falls like $\\frac{1}{\\sqrt{n}}$, and this would be the total number of tosses.")), (n, "arith")),
             (f"Сүлдтэй тал хагасаас илүү буусан тоо ${k} - {nm(Q(n,2))} = {nm(d)}$ хэвээр үлдэнэ. Нийт $N$ шидэлтэд сүлдтэй талын тооны стандарт хазайлт $\\frac{{\\sqrt{{N}}}}{{2}}$ тул $\\frac{{{nm(2*d)}}}{{\\sqrt{{N}}}} = {nm(z)}$, $N = {nm(N)}$. Нэмж ${nm(N)} - {n} = {nm(v)}$ удаа шидсэн.", f"The surplus of ${k} - {nm(Q(n,2))} = {nm(d)}$ heads stays. For $N$ tosses in all, the number of heads has standard deviation $\\frac{{\\sqrt{{N}}}}{{2}}$, so $\\frac{{{nm(2*d)}}}{{\\sqrt{{N}}}} = {nm(z)}$ and $N = {nm(N)}$. That is ${nm(N)} - {n} = {nm(v)}$ more tosses."),
             ("Сүлдтэй тал хагасаас илүү буусан тоо өөрчлөгдөх үү?", "Does the number of heads above one half change?"), [eq(f"{nm(d)}/sqrt(({n}+{v})*Rational(1,4))", z)])


@Z.kind("multi-step", 4, [(3, 4), (15, 20), ("3.75", 5)])
def _(a, b):
    a, b = Q(a), Q(b)
    v = a * b / root(a * a + b * b)
    na, nb = (100 / a) ** 2, (100 / b) ** 2
    assert (100 / v) ** 2 == na + nb
    r = b / a
    return P(f"Нэг популяциас авсан хоёр хараат бус санамсаргүй түүврийн алдааны хязгаар ${nm(a)}$ ба ${nm(b)}$ пункт. Хязгаар нь $\\frac{{1}}{{\\sqrt{{n}}}}$ дүрмээр гарсан. Хоёр түүврийг нэгтгэвэл хязгаар хэдэн пункт болох вэ?", f"Two independent random samples from one population have margins of error of ${nm(a)}$ and ${nm(b)}$ percentage points. The margins come from the rule $\\frac{{1}}{{\\sqrt{{n}}}}$. What is the margin, in points, when the two samples are put together?",
             m(v), ws(((a + b) / 2, "arith", ("Хязгааруудыг дундажлаж болохгүй. Нэгтгэсэн түүвэр хоёулангаас нь том тул хязгаар нь хоёулангаас нь бага.", "Margins cannot be averaged. The combined sample is larger than either one, so its margin is smaller than both.")), (root(a * a + b * b), "arith", ("Нэгтгэхэд хязгаар ихсэх ёсгүй.", "Putting samples together cannot make the margin larger.")), (a * b / (a + b), "linear", ("Түүврийн хэмжээ $\\frac{1}{x}$-тэй биш, $\\frac{1}{x^2}$-тай пропорционал, энд $x$ нь хязгаар.", "The sample size is proportional to $\\frac{1}{x^2}$, not to $\\frac{1}{x}$, where $x$ is the margin.")), (a, "arith")),
             (f"Хязгаар $x$ пункт бол $n = \\frac{{100^2}}{{x^2}}$. Түүврүүд нэмэгдэнэ: $\\frac{{1}}{{x^2}} = \\frac{{1}}{{{nm(a)}^2}} + \\frac{{1}}{{{nm(b)}^2}}$. Эндээс $x = {nm(v)}$.", f"A margin of $x$ points means $n = \\frac{{100^2}}{{x^2}}$. The samples add up: $\\frac{{1}}{{x^2}} = \\frac{{1}}{{{nm(a)}^2}} + \\frac{{1}}{{{nm(b)}^2}}$. So $x = {nm(v)}$."),
             ("Хязгаар биш, хүмүүсийн тоо нэмэгдэнэ.", "It is the numbers of people that add up, not the margins."), [eq(f"1/sqrt(1/{s_(a)}**2+1/{s_(b)}**2)", v)])


@Z.kind("reverse", 4, [(50,), (200,), (1000,)])
def _(L):
    k = next(k for k in range(1, 20) if comb(2 * k, k) > L)
    if k <= 7:
        assert sum(1 for _ in combinations(range(2 * k), k)) == comb(2 * k, k)
    v = 2 * k
    ind = 2 * next(j for j in range(1, 20) if 2 ** (2 * j) > L)
    return P(f"Цэрмаа хоёр айлын таргийг амтаар нь ялгадаг гэнэ. Түүнд хоёр айлын таргаас ижил тооны аягыг санамсаргүй дарааллаар өгөөд, айл бүрийнхээс хэдэн аяга байгааг хэлнэ. Зөвхөн таадаг хүн бүх аягыг зөв ялгах магадлал $\\frac{{1}}{{{L}}}$-ээс бага байхын тулд хамгийн цөөндөө нийт хэдэн аяга хэрэгтэй вэ?", f"Tsermaa says that she can tell the yoghurt of two families apart by its taste. She is given the same number of cups from each family in random order and is told how many there are from each. What is the least number of cups in all for which a person who only guesses sorts every cup correctly with probability less than $\\frac{{1}}{{{L}}}$?",
             m(v), ws((k, "arith", ("Энэ нь нэг айлын аяганы тоо. Нийт тоог асуусан.", "That is the number of cups from one family. The question asks for all the cups.")), (v - 2, "arith", (f"Ийм үед магадлал $\\frac{{1}}{{{comb(v-2,k-1)}}}$ бөгөөд хангалттай бага биш.", f"Then the probability is $\\frac{{1}}{{{comb(v-2,k-1)}}}$, which is not small enough.")), (v + 2, "arith", ("Энэ хангалттай ч хамгийн цөөн нь биш.", "That is enough, but it is not the least number.")), (ind, "arith")),
             (f"Айл бүрээс $k$ аяга байвал $C_{{2k}}^{{k}}$ хуваарилалт адил боломжтой, нэг нь зөв. $C_{{{v-2}}}^{{{k-1}}} = {comb(v-2,k-1)}$ бага, $C_{{{v}}}^{{{k}}} = {comb(v,k)}$ хангалттай. Нийт ${v}$ аяга.", f"With $k$ cups from each family, $C_{{2k}}^{{k}}$ ways of sorting are equally likely and one is right. $C_{{{v-2}}}^{{{k-1}}} = {comb(v-2,k-1)}$ is too few, and $C_{{{v}}}^{{{k}}} = {comb(v,k)}$ is enough. That is ${v}$ cups in all."),
             ("Бүх аяганаас нэг айлынхыг хэдэн аргаар ялган авч болох вэ?", "In how many ways can the cups from one family be picked out of all the cups?"), [f"binomial({v},{k}) > {L}", f"binomial({v-2},{k-1}) <= {L}"])


@Z.kind("multi-step", 5, [(96, 48), (50, 10), (32, 16)])
def _(n, k):
    h = Q(k, n)
    r = root(n * h * (1 - h) + 1)
    lo, hi = (k + 2 - 2 * r) / (n + 4), (k + 2 + 2 * r) / (n + 4)
    for x in (lo, hi):
        assert (h - x) ** 2 * n == 4 * x * (1 - x) and 0 < x < 1
    s = lambda a, b: f"${rat(a)} \\le p \\le {rat(b)}$"
    w = [(s(lo, h), "one-missing", ("Зөвхөн доод талыг олжээ. $p$ нь түүврийн хувиас их ч байж болно.", "Only the lower side was found. $p$ may also be larger than the sample share.")),
         (s(h, hi), "one-missing", ("Зөвхөн дээд талыг олжээ. $p$ нь түүврийн хувиас бага ч байж болно.", "Only the upper side was found. $p$ may also be smaller than the sample share.")),
         (s((h + lo) / 2, (h + hi) / 2), "arith", ("Мужийн өргөнийг хагаслажээ. $|z| \\le 2$ гэдэг нь хоёр тийш тус бүр хоёр стандарт хазайлт.", "The width was halved. $|z| \\le 2$ means two standard deviations on each side."))]
    a, b, c = n + 4, 2 * k + 4, Q(k * k, n)
    g = gcd(gcd(int(a * c.q), int(b * c.q)), int(c * c.q))
    A0, B0, C0 = int(a * c.q) // g, int(b * c.q) // g, int(c * c.q) // g
    qd = f"{'' if A0 == 1 else A0}p^2 - {B0}p + {C0}"
    return P(f"Санамсаргүй ${n}$ хүнээс ${k}$ нь «тийм» гэв. Популяцийн хувь $p$-ийн тухай мэдэгдлийг түүвэрт $|z| \\le 2$ байвал няцаахгүй. Няцаагдахгүй бүх $p$-г $a \\le p \\le b$ хэлбэрээр, хураасан энгийн бутархайгаар бичээрэй.", f"Of ${n}$ people asked at random, ${k}$ said “yes”. A claim about the population share $p$ is not rejected if $|z| \\le 2$ for the sample. Write all values of $p$ that are not rejected in the form $a \\le p \\le b$, with fractions in lowest terms.",
             s(lo, hi), w,
             (f"$\\hat{{p}} = {rat(h)}$. $|z| \\le 2$ нөхцөлийг квадрат зэрэгт дэвшүүлбэл $\\left({rat(h)} - p\\right)^2 \\le 4 \\cdot \\frac{{p(1-p)}}{{{n}}}$. Эндээс ${qd} \\le 0$. Язгуурууд нь ${rat(lo)}$ ба ${rat(hi)}$ тул ${rat(lo)} \\le p \\le {rat(hi)}$.", f"$\\hat{{p}} = {rat(h)}$. Squaring $|z| \\le 2$ gives $\\left({rat(h)} - p\\right)^2 \\le 4 \\cdot \\frac{{p(1-p)}}{{{n}}}$. This becomes ${qd} \\le 0$. The roots are ${rat(lo)}$ and ${rat(hi)}$, so ${rat(lo)} \\le p \\le {rat(hi)}$."),
             ("Стандарт хазайлтад үл мэдэгдэх $p$ өөрөө орно. Хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "The unknown $p$ is itself in the standard deviation. Square both sides."), [eq(f"({s_(h)}-{s_(x)})**2-4*{s_(x)}*(1-{s_(x)})/{n}", 0) for x in (lo, hi)] + [eq(f"{A0}*{s_(x)}**2-{B0}*{s_(x)}+{C0}", 0) for x in (lo, hi)] + [f"{s_(lo)} < {s_(hi)}"])


PARTS = [A, B, C, D, E, F_, G, Hh, Z]
