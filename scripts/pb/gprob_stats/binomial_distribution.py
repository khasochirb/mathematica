# -*- coding: utf-8 -*-
"""Probability and Statistics 8 · The binomial distribution.

Skill: recognise n independent trials with one fixed p, price one order and
count the orders, turn words into a list of terms, find the mean and the
spread, and use them to say whether a result is unusual.
What goes wrong: a condition is not checked, p belongs to the wrong outcome,
the number of orders is forgotten, "more than" and "at least" are mixed up,
"at least one" is taken as 1 - p^n, and the variance is used as the standard
deviation.
Can do it: from a story, a graph or a table name n, p and the values of X,
work on the shorter side, go back from a probability or a spread to n or p,
and judge a result by mean and standard deviation.
"""
from fractions import Fraction as Fr
from itertools import product
from math import comb, isqrt

from bank_kit import WHY, P, Part, W, curve, dec, nline, plane, rat, table
from chart_kit import distbars, dotplot, pascal, slots, spinner, tree
from sympy import Rational as Q

UNIT, PREFIX = "binomial-distribution", "pst-bd"
TITLE = ("Бином тархалт", "The Binomial Distribution")
BLURB = ("Давтагдах хараат бус туршилт: бином нөхцөл, томьёо, хуримтлагдах магадлал, дундаж ба стандарт хазайлт, үр дүн ердийн бус эсэхийг дүгнэх.",
         "Repeated independent trials: the binomial conditions, the formula, cumulative probabilities, mean and standard deviation, and judging whether a result is unusual.")
MASTERY = {
    "skill": ("Бином нөхцөлийг таньж, $n$ ба $p$-г нэрлэн, магадлал, дундаж, стандарт хазайлтыг олж, үр дүнг дүгнэх.",
              "Recognise a binomial setting, name $n$ and $p$, find probabilities, the mean and the standard deviation, and judge a result."),
    "mistakes": [
        ("Бином нөхцөлийг шалгахгүйгээр томьёо хэрэглэх.", "Using the formula without checking the binomial conditions."),
        ("Нэг дарааллын магадлалыг олоод дарааллын тоогоор үржүүлэхээ мартах.", "Finding the probability of one order and forgetting to multiply by the number of orders."),
        ("«Олон» ба «дор хаяж» хоёрыг андуурах.", "Mixing up “more than” and “at least”."),
        ("«Дор хаяж нэг» үзэгдлийн магадлалыг $1 - p^n$ гэж бодох.", "Taking the probability of “at least one” as $1 - p^n$."),
        ("Дисперсийг стандарт хазайлт гэж хэрэглэх.", "Using the variance as the standard deviation."),
    ],
    "canDo": ("Өгүүлбэр, график, хүснэгтээс $X$-ийн тархалтыг тодорхойлж, магадлал, $n$, $p$-гийн аль нэгийг нь бусдаар нь олж, үр дүн ердийн бус эсэхийг тайлбарлана.",
              "Describe the distribution of $X$ from a story, a graph or a table, find a probability, $n$ or $p$ from the others, and explain whether a result is unusual."),
}
WHY.update({
    "one-order": ("Энэ нь ганц дарааллын магадлал. Дарааллын тоогоор үржүүлнэ.", "That is the probability of one order only. Multiply by the number of orders."),
    "swapped": ("Амжилт ба бүтэлгүйтлийн магадлалыг сольжээ.", "The probabilities of success and failure have changed places."),
    "opposite": ("Энэ нь эсрэг үзэгдлийн магадлал.", "That is the probability of the opposite event."),
    "off-by-one": ("Захын утгыг оруулах эсэхийг дахин шалгаарай.", "Check again whether the end value belongs to the event."),
    "variance-as-sd": ("Энд дисперсийг хэрэглэжээ. Стандарт хазайлт нь түүний квадрат язгуур.", "The variance was used here. The standard deviation is its square root."),
    "other-value": ("Энэ нь бодолтын өөр алхмын утга. Асуултыг дахин уншаарай.", "That value belongs to another step. Read the question again."),
    "one-case": ("Энэ нь зөвхөн нэг тохиолдол. Бусад тохиолдлыг нэмнэ.", "That is only one of the cases. Add the others."),
    "condition": ("Дөрвөн нөхцөлийг нэг бүрчлэн дахин шалгаарай.", "Go through the four conditions again, one by one."),
    "wrong-order": ("Харьцуулахдаа өөр хэмжигдэхүүнийг авчээ. Мөр бүрийн $np(1-p)$-г олоорой.", "Something else was compared. Find $np(1-p)$ for each row."),
    "wrong-word": ("Хэд хэдэн $n$, $p$ авч шалгаарай. Энэ хариулт таарахгүй.", "Test the claim with several values of $n$ and $p$. This answer does not hold."),
    "cannot-tell": ("Энэ өгүүлбэрийг $n$, $p$-ээр шалгаж болно.", "The claim can be checked in terms of $n$ and $p$."),
    "has-kept": ("Анхны бодолтын алдаа хэвээр байна.", "The mistake is still there."),
})
FR = (" Хураасан энгийн бутархайгаар бичээрэй.", " Write a fraction in lowest terms.")
DC = (" Аравтын бутархайгаар бичээрэй.", " Write a decimal.")
IND = ("Шидэлтүүд хараат бус.", "The throws are independent.")


# --- helpers ---------------------------------------------------------------
def m(v):
    return f"${rat(v)}$"


def D_(v):
    return f"${dec(v)}$"


def N(v):
    return f"${v}$"


def ws(*pairs, f=m):
    """Wrong probabilities with their tags; values no probability can have are dropped."""
    return [(f(p[0]), *p[1:]) for p in pairs if p[0] is not None and 0 < p[0] < 1]


def fr(v):
    v = Q(v)
    return Fr(int(v.p), int(v.q))


def back(v):
    return Q(v.numerator, v.denominator)


def seqs(n, p, ev):
    """P(ev) by adding up every row of n results (1 = success)."""
    p = fr(p)
    return back(sum((p ** sum(s) * (1 - p) ** (n - sum(s)) for s in product((0, 1), repeat=n) if ev(s)), Fr(0)))


def pmf(n, p):
    """P(X = 0), ..., P(X = n), built one trial at a time, without the formula."""
    p, d = fr(p), [Fr(1)]
    for _ in range(n):
        d = [(d[k] if k < len(d) else 0) * (1 - p) + (d[k - 1] * p if k else 0) for k in range(len(d) + 1)]
    return [back(Fr(x)) for x in d]


def bi(n, k, p):
    v = comb(n, k) * Q(p) ** k * (1 - Q(p)) ** (n - k)
    assert v == pmf(n, p)[k]
    return v


def moments(d):
    mu = sum(k * x for k, x in enumerate(d))
    return mu, sum((k - mu) ** 2 * x for k, x in enumerate(d))


def root(v):
    v = Q(v)
    r = Q(isqrt(int(v.p)), isqrt(int(v.q)))
    assert r * r == v, ("not a square", v)
    return r


def _s(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def eq(a, v):
    return f"Eq({a}, {_s(v)})"


def bs(n, k, p):
    """The formula as a sympy string."""
    return f"binomial({n},{k})*{_s(p)}**{k}*(1-{_s(p)})**{n - k}"


def pw(a, k):
    """A power as printed; fractions get brackets."""
    b = f"\\left({a}\\right)" if "frac" in a else a
    return a if k == 1 else f"{b}^{k}"


def one(p, k, n, f=rat):
    """p^k q^(n-k) as printed."""
    return " \\cdot ".join(pw(f(x), j) for x, j in ((Q(p), k), (1 - Q(p), n - k)) if j)


def pair(a, b, f=rat):
    return f"$({f(a)},\\ {f(b)})$"


def words(k):
    w = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    return w[k], [(x, "wrong-word") for i, x in enumerate(w) if i != k] + [(("тогтоох боломжгүй", "impossible to tell"), "cannot-tell")]


def spin(letters):
    return spinner([(x, 360 / len(letters)) for x in letters])


def tab(k, head, rows):
    """table() from (mn, en) pairs."""
    t = lambda c: c[k] if isinstance(c, tuple) else c
    return table([t(c) for c in head], [[t(c) for c in r] for r in rows])


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Бином нөхцөл", "The binomial setting"),
         ("Дөрвөн нөхцөлийг шалгана: хоёр үр дүн, хараат бус туршилт, урьдчилан тогтсон $n$, адил $p$.", "Check four conditions: two outcomes, independent trials, $n$ fixed in advance, the same $p$."),
         ("Туршилт бином нөхцөлд тохирох эсэхийг шалгаж, $n$ ба $p$-г нэрлэх.", "Check whether an experiment is a binomial setting, and name $n$ and $p$."),
         ("$X \\sim B(n,\\ p)$: $X$ нь $n$ хараат бус туршилт дахь амжилтын тоо, $p$ нь нэг туршилтын амжилтын магадлал. Амжилт гэдэг нь тоолж байгаа үр дүн.",
          "$X \\sim B(n,\\ p)$: $X$ is the number of successes in $n$ independent trials, and $p$ is the probability of success in one trial. A success is the outcome that is counted."))

NOTFIX = ("Туршилтын тоо урьдчилан тогтоогүй.", "The number of trials is not fixed in advance.")
NOREP = ("Буцааж тавихгүй тул туршилтууд хамааралтай.", "Nothing is put back, so the trials depend on each other.")
NOCOUNT = ("Энд $X$ нь амжилтын тоо биш.", "Here $X$ is not a number of successes.")
SAMEBUS = ("Нэг автобусаар явсан тул бүгд хамт хоцорно. Туршилтууд хамааралтай.", "They share one bus, so all are late together. The trials are dependent.")
TWOP = ("Ойрын ба холын шидэлтийн $p$ өөр.", "The near and the far throws have different $p$.")


@A.kind("recall", 1, [
    ([("Сүлдтэй тал буутал зоос шиднэ. $X$: шидэлтийн тоо", "Toss a coin until heads comes. $X$: number of tosses", NOTFIX),
      ("$6$ улаан, $6$ хар картаас $4$-ийг буцааж тавихгүйгээр авна. $X$: улаан картын тоо", "Take $4$ cards without replacement from $6$ red and $6$ black ones. $X$: number of red cards", NOREP),
      ("Шоог $10$ удаа шиднэ. $X$: $6$ буусан удаагийн тоо", "Roll a die $10$ times. $X$: how many times $6$ comes up", None),
      ("Шоог $10$ удаа шиднэ. $X$: буусан тоонуудын нийлбэр", "Roll a die $10$ times. $X$: sum of the numbers", NOCOUNT)],),
    ([("$3$ улаан, $7$ цагаан бөмбөлөгтэй уутнаас $5$ удаа нэг бөмбөлөг авч, бүрд нь буцааж хийнэ. $X$: улаан гарсан удаагийн тоо", "From a bag with $3$ red and $7$ white balls take one ball $5$ times, putting it back each time. $X$: number of reds", None),
      ("Нийлбэр нь $20$-оос давтал шоо шиднэ. $X$: шидэлтийн тоо", "Roll a die until the total passes $20$. $X$: number of rolls", NOTFIX),
      ("$5$ найз нэг автобусаар явна. $X$: хоцорсон найзын тоо", "$5$ friends ride the same bus. $X$: number of friends who are late", SAMEBUS),
      ("Ойроос $5$, холоос $5$ удаа бөмбөг шиднэ. $X$: орсон шидэлтийн тоо", "Throw a ball $5$ times from near and $5$ times from far. $X$: number of baskets", TWOP)],),
    ([("$10$ өдрийн температур хэмжинэ. $X$: дундаж температур", "Measure the temperature on $10$ days. $X$: the mean temperature", NOCOUNT),
      ("$3$ удаа онох хүртлээ байг харвана. $X$: харвалтын тоо", "Shoot at a target until there are $3$ hits. $X$: number of shots", NOTFIX),
      ("$4$ охин, $5$ хүүгээс $3$ хүнийг сугалаагаар тодруулна. $X$: охидын тоо", "Draw $3$ different people by lot from $4$ girls and $5$ boys. $X$: number of girls", NOREP),
      ("Зоосыг $20$ удаа шиднэ. $X$: тоотой тал буусан удаагийн тоо", "Toss a coin $20$ times. $X$: number of tails", None)],)])
def _(rows):
    k = [r[2] is None for r in rows].index(True) + 1
    assert sum(r[2] is None for r in rows) == 1
    T = [tab(i, (("Дугаар", "Number"), ("Туршилт ба $X$", "Experiment and $X$")), [(N(j + 1), (r[0], r[1])) for j, r in enumerate(rows)]) for i in (0, 1)]
    flags = "+".join(f"{j + 1}*{int(r[2] is None)}" for j, r in enumerate(rows))
    return P(f"Хүснэгтийн яг нэг мөрд $X$ бином тархалттай. Тэр мөрийн дугаарыг бичээрэй.{T[0]}", f"In exactly one row of the table $X$ has a binomial distribution. Write the number of that row.{T[1]}",
             N(k), [(N(j + 1), "condition", r[2]) for j, r in enumerate(rows) if r[2]],
             (f"${k}$ дугаар мөрд дөрвөн нөхцөл бүгд биелнэ. Бусдад нь: " + " ".join(f"${j + 1}$: {r[2][0]}" for j, r in enumerate(rows) if r[2]),
              f"All four conditions hold in row ${k}$. In the others: " + " ".join(f"${j + 1}$: {r[2][1]}" for j, r in enumerate(rows) if r[2])),
             ("Мөр бүрд асуугаарай: туршилтын тоо урьдчилан тогтсон уу, нэг туршилт нөгөөдөө нөлөөлөх үү, $X$ юуг тоолж байна вэ?", "Ask about each row: is the number of trials fixed, does one trial affect another, and what does $X$ count?"), [f"Eq({flags}, {k})"])


CONDS = [("Туршилт бүр хоёр үр дүнтэй", "Each trial has two outcomes"), ("Туршилтууд хараат бус", "The trials are independent"),
         ("Туршилтын тоо $n$ урьдчилан тогтсон", "The number of trials $n$ is fixed in advance"), ("Амжилтын магадлал $p$ бүх туршилтад адил", "The probability $p$ of success is the same in every trial")]


@A.kind("find-the-mistake", 1, [
    (("Бат алдах хүртлээ торгуулийн шидэлт хийнэ. Шидэлт бүр бусдаасаа хамаарахгүйгээр $0.7$ магадлалтай орно. $X$ нь орсон шидэлтийн тоо.", "Bat shoots free throws until he misses. Each throw goes in with probability $0.7$, independently of the others. $X$ is the number of throws that go in."), 3,
     ("Хэдэн удаа шидэх нь үр дүнгээс хамаарна.", "How many throws there are depends on the results.")),
    (("Сараа $5$ удаа ойроос, $5$ удаа холоос бөмбөг шиднэ. Ойрын шидэлт $0.9$, холынх $0.6$ магадлалтай орно. Шидэлтүүд хараат бус. $X$ нь орсон шидэлтийн тоо.", "Saraa throws a ball $5$ times from near and $5$ times from far. A near throw goes in with probability $0.9$, a far one with probability $0.6$. The throws are independent. $X$ is the number of throws that go in."), 4,
     ("Ойрын болон холын шидэлтийн магадлал $0.9$ ба $0.6$, өөр байна.", "Near and far throws have different probabilities, $0.9$ and $0.6$.")),
    (("$5$ найз сургуульдаа нэг автобусаар явна. Автобус $0.1$ магадлалтай хоцорно, тэгвэл бүгд хоцорно. $X$ нь хоцорсон найзын тоо.", "$5$ friends ride to school on the same bus. The bus is late with probability $0.1$, and then all of them are late. $X$ is the number of friends who are late."), 2,
     ("Нэг нь хоцорвол бусад нь заавал хоцорно.", "If one of them is late, the others are certainly late too."))])
def _(st, k, why):
    T = [tab(i, (("Дугаар", "Number"), ("Нөхцөл", "Condition")), [(N(j + 1), c) for j, c in enumerate(CONDS)]) for i in (0, 1)]
    return P(f"{st[0]} Энд бином тархалтын яг нэг нөхцөл биелэхгүй. Түүний дугаарыг бичээрэй.{T[0]}", f"{st[1]} Exactly one condition of the binomial setting fails here. Write its number.{T[1]}",
             N(k), [(N(j), "condition", ("Энэ нөхцөл биелж байна.", "This condition holds.")) for j in range(1, 5) if j != k],
             (f"{why[0]} Биелэхгүй нь ${k}$ дугаар нөхцөл.", f"{why[1]} Condition ${k}$ fails."),
             ("Туршилт эхлэхээс өмнө юу мэдэгдэж байгаа, юу мэдэгдэхгүй байгааг бичээрэй.", "Write down what is known, and what is not, before the experiment starts."), None)


@A.kind("figure", 1, [("ABACABCA", 20, "A", True), ("ABCABC" + "ABCD", 30, "A", False), ("ABCDABAC", 40, "BC", False)])
def _(L, n, ev, neg):
    g = sum((x in ev) != neg for x in L)
    p = Q(g, len(L))
    e = (f"зүү ${ev}$ дээр зогсоогүй", f"the arrow does not stop on ${ev}$") if neg else (f"зүү ${ev}$ дээр зогссон", f"the arrow stops on ${ev}$") if len(ev) == 1 else ("зүү $B$ эсвэл $C$ дээр зогссон", "the arrow stops on $B$ or on $C$")
    return P(f"Эргэгчийн бүх хэсэг тэнцүү. Түүнийг ${n}$ удаа эргүүлнэ. $X$ нь {e[0]} удаагийн тоо, $X \\sim B(n,\\ p)$. $(n,\\ p)$ хосыг бичээрэй. $p$ нь хураасан энгийн бутархай байна.",
             f"All sectors of the spinner are equal. It is spun ${n}$ times. $X$ is the number of times {e[1]}, and $X \\sim B(n,\\ p)$. Write the pair $(n,\\ p)$, with $p$ as a fraction in lowest terms.",
             pair(n, p), [(pair(n, 1 - p), "swapped", ("$p$ нь тоолж байгаа үр дүнгийн магадлал. Энд эсрэгийг нь авчээ.", "$p$ is the probability of the outcome that is counted. Here the opposite was taken.")),
                          (pair(len(L), p), "other-value", ("$n$ нь эргүүлсэн тоо, хэсгийн тоо биш.", "$n$ is the number of spins, not of sectors.")),
                          (pair(n, Q(1, len(L))), "one-case", ("Нэг л хэсгийг тоолжээ. Тохирох бүх хэсгийг тоолно.", "Only one sector was counted. Count all that fit.")), (pair(n, Q(1, len(set(L)))), "one-case", ("Үсгүүд өөр өөр тооны хэсэгтэй.", "The letters do not have equal numbers of sectors."))],
             (f"${len(L)}$ хэсгийн ${g}$ нь тохирно: $p = {rat(p)}$. Эргүүлсэн тоо $n = {n}$.", f"${g}$ of the ${len(L)}$ sectors fit: $p = {rat(p)}$. The number of spins is $n = {n}$."),
             ("Амжилт гэдэг нь $X$-ийн тоолж байгаа үр дүн.", "A success is the outcome that $X$ counts."), [f"Eq(Rational({g},{len(L)}), {_s(p)})"], fig=spin(L))


@A.kind("reverse", 2, [("s", 450), ("b", 35), ("s", 785)])
def _(kind, v):
    rule = ("Багцаас буцааж тавихгүйгээр түүвэр авахад түүвэр нь багцын $10\\%$-иас ихгүй бол бином загвар хэрэглэж болно гэж үзье.", "When a sample is taken from a batch without replacement, let us accept the binomial model if the sample is at most $10\\%$ of the batch.")
    if kind == "s":
        a = v // 10
        assert 10 * a <= v < 10 * (a + 1)
        q = (f"Багцад ${v}$ эд анги бий. Хамгийн ихдээ хэдэн эд анги авч шалгаж болох вэ?", f"A batch has ${v}$ parts. At most how many parts can be sampled?")
        why = (f"${v}$ эд ангийн $10\\%$ нь ${dec(Q(v, 10))}$. Үүнээс хэтрэхгүй хамгийн их бүхэл тоо ${a}$.", f"$10\\%$ of ${v}$ is ${dec(Q(v, 10))}$. The greatest whole number not above it is ${a}$.")
        w = [(N(10 * v), "swapped", ("Энд $10$-аар үржүүлжээ. Түүвэр багцаас бага байна.", "This multiplies by $10$. The sample is smaller than the batch.")), (N(a + 1), "off-by-one", ("Энэ нь $10\\%$-иас хэтэрнэ.", "This is more than $10\\%$.")), (N(v - a), "opposite", ("Энэ нь түүвэрт ороогүй эд ангийн тоо.", "That is the number of parts left out of the sample.")), (N(a - 1), "off-by-one", ("Дахиад нэг эд анги авч болно.", "One more part can be taken."))]
        ck = [f"{10 * a} <= {v}", f"{10 * (a + 1)} > {v}"]
    else:
        a = 10 * v
        q = (f"Шалгагч ${v}$ эд анги авав. Багцад хамгийн цөөндөө хэдэн эд анги байх ёстой вэ?", f"An inspector takes ${v}$ parts. At least how many parts must the batch have?")
        why = (f"${v}$ нь багцын $10\\%$-иас ихгүй байхын тулд багц ${v} \\cdot 10 = {a}$ буюу түүнээс олон эд ангитай байна.", f"For ${v}$ to be at most $10\\%$ of the batch, the batch needs ${v} \\cdot 10 = {a}$ parts or more.")
        w = [(D_(Q(v, 10)), "swapped", ("Энэ нь түүврийн $10\\%$. Багцын $10\\%$-ийг авна.", "That is $10\\%$ of the sample. Take $10\\%$ of the batch.")), (N(a + v), "other-value", ("Түүврийг хоёр удаа тооцжээ.", "The sample was counted twice.")), (N(a - v), "opposite", ("Энэ нь түүвэрт ороогүй эд ангийн тоо.", "That is the number of parts left out of the sample."))]
        ck = [f"Eq(Rational({a},10), {v})", f"Rational({a - 1},10) < {v}"]
    return P(f"{rule[0]} {q[0]}", f"{rule[1]} {q[1]}", N(a), w, why, ("Түүвэр багцын аравны нэгээс хэтрэх ёсгүй.", "The sample must not be more than a tenth of the batch."), ck)


@A.kind("compare", 2, [(4, 2), (6, 3), (5, 3)])
def _(n, r):
    a, b = Q(r, n) ** 2, Q(r * (r - 1), n * (n - 1))
    v = a - b
    B = [1] * r + [0] * (n - r)
    assert a == Q(sum(x * y for x in B for y in B), n * n) and b == Q(sum(B[i] * B[j] for i in range(n) for j in range(n) if i != j), n * (n - 1))
    return P(f"Уутанд ${n}$ бөмбөлөг бий, ${W(r, 'gen')[1:]} улаан. Дараалан $2$ бөмбөлөг авна. Эхнийхийг буцааж хийвэл улаан бөмбөлгийн тоо бином тархалттай, буцааж хийхгүй бол бином биш. Хоёулаа улаан байх магадлал буцааж хийхэд хэдээр их вэ?{FR[0]}".replace(W(r, 'gen'), f"${r}$ нь"),
             f"A bag has ${n}$ balls, and ${r}$ of them are red. $2$ balls are drawn one after the other. If the first ball is put back, the number of reds is binomial. If not, it is not binomial. By how much is the probability of two reds greater when the ball is put back?{FR[1]}",
             m(v), ws((a, "other-value", ("Энэ нь буцааж хийх үеийн магадлал. Нөгөөг нь хасна.", "That is the probability with the ball put back. Subtract the other one.")), (b, "other-value", ("Энэ нь буцааж хийхгүй үеийн магадлал.", "That is the probability without putting the ball back.")),
                      (Q(r, n) - Q(r - 1, n - 1), "one-case", ("Энэ нь зөвхөн хоёр дахь бөмбөлгийн магадлалын зөрүү. Эхний бөмбөлөг ч улаан байх ёстой.", "That compares only the second ball. The first one must be red too.")), (a + b, "other-value", ("Хоёр магадлалыг нэмжээ. Зөрүүг нь асуусан.", "The two probabilities were added. The difference is asked for."))),
             (f"Буцааж хийвэл ${pw(rat(Q(r, n)), 2)} = {rat(a)}$. Хийхгүй бол ${rat(Q(r, n))} \\cdot {rat(Q(r - 1, n - 1))} = {rat(b)}$. Зөрүү ${rat(a)} - {rat(b)} = {rat(v)}$.", f"With the ball put back: ${pw(rat(Q(r, n)), 2)} = {rat(a)}$. Without: ${rat(Q(r, n))} \\cdot {rat(Q(r - 1, n - 1))} = {rat(b)}$. The difference is ${rat(a)} - {rat(b)} = {rat(v)}$."),
             ("Буцааж хийхгүй бол хоёр дахь авалтын өмнө уутанд хэдэн бөмбөлөг, хэдэн улаан үлдэх вэ?", "If the ball is not put back, how many balls and how many reds are left for the second draw?"), [eq(f"Rational({r},{n})**2 - Rational({r},{n})*Rational({r - 1},{n - 1})", v)])


@A.kind("explain", 2, [
    ([("Ану", "Anu", 6), ("Дорж", "Dorj", 9)], "0.4", True), ([("Бат", "Bat", 8), ("Номин", "Nomin", 12)], "0.7", False), ([("Сараа", "Saraa", 4), ("Билгүүн", "Bilguun", 5), ("Марал", "Maral", 7)], "0.6", True)])
def _(pl, ps, hit):
    ns = [x[2] for x in pl]
    n, k = sum(ns), len(ns)
    p = Q(ps) if hit else 1 - Q(ps)
    conv = [Fr(1)]
    for a in ns:
        d = [fr(x) for x in pmf(a, p)]
        conv = [sum((conv[i] * d[j - i] for i in range(len(conv)) if 0 <= j - i < len(d)), Fr(0)) for j in range(len(conv) + a)]
    assert [back(x) for x in conv] == pmf(n, p)
    who = [", ".join(f"{x[i]} ${x[2]}$" for x in pl) for i in (0, 1)]
    what = ("бүгдийн нийт орсон шидэлтийн тоо", "the total number of throws that go in") if hit else ("бүгдийн нийт алдсан шидэлтийн тоо", "the total number of misses")
    return P(f"Бөмбөгийг {who[0]} удаа шиднэ. Хэн шидсэн ч шидэлт бүр бусдаасаа хамаарахгүйгээр ${ps}$ магадлалтай орно. $T$ нь {what[0]}, $T \\sim B(n,\\ p)$. $(n,\\ p)$ хосыг бичээрэй. $p$ нь аравтын бутархай байна.",
             f"Players throw a ball this many times: {who[1]}. Whoever throws, each throw goes in with probability ${ps}$, independently of the others. $T$ is {what[1]}, and $T \\sim B(n,\\ p)$. Write the pair $(n,\\ p)$, with $p$ as a decimal.",
             pair(n, p, dec), [(pair(n, 1 - p, dec), "swapped", ("$p$ нь $T$-ийн тоолж байгаа үр дүнгийн магадлал. Энд эсрэгийг нь авчээ.", "$p$ is the probability of the outcome that $T$ counts. Here the opposite was taken.")),
                               (pair(n, k * p, dec), "other-value", ("Тоглогчдын магадлалыг нэмэхгүй. $p$ нь нэг шидэлтийн магадлал.", "The probabilities of the players are not added. $p$ belongs to one throw.")),
                               (pair(n, p ** k, dec), "other-value", ("Тоглогчдын магадлалыг үржүүлэхгүй. $p$ нь нэг шидэлтийн магадлал.", "The probabilities of the players are not multiplied. $p$ belongs to one throw.")),
                               (pair(k, p, dec), "other-value", ("Энд тоглогчдыг тоолжээ. $n$ нь бүх шидэлтийн тоо.", "The players were counted. $n$ is the number of all throws."))],
             (f"Туршилт нь нэг шидэлт. Нийт ${' + '.join(map(str, ns))} = {n}$ хараат бус шидэлт бий. Тоолж байгаа үр дүн бүх шидэлтэд ижил ${dec(p)}$ магадлалтай. Иймд $T \\sim B({n},\\ {dec(p)})$.", f"One trial is one throw. There are ${' + '.join(map(str, ns))} = {n}$ independent throws in all. The outcome that is counted has the same probability ${dec(p)}$ in every throw. So $T \\sim B({n},\\ {dec(p)})$."),
             ("Бүх шидэлтийг нэг эгнээнд бичвэл хэдэн туршилт болох вэ? $T$ юуг тоолж байна вэ?", "If all the throws are written in one row, how many trials are there? What does $T$ count?"), [f"Eq({'+'.join(map(str, ns))}, {n})"] + ([] if hit else [eq(f"1-{_s(ps)}", p)]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Нэг дараалал ба дарааллын тоо", "One order, and how many orders"),
         ("Эхлээд нэг дарааллын магадлалыг, дараа нь тийм дарааллын тоог олно.", "Find the probability of one order first, then the number of such orders."),
         ("Яг $k$ амжилт гарах магадлалыг бином томьёогоор олох.", "Find the probability of exactly $k$ successes with the binomial formula."),
         ("$P(X = k) = C_n^k \\, p^k (1-p)^{n-k}$. $C_n^k$ нь дарааллын тоо, $p^k (1-p)^{n-k}$ нь нэг дарааллын магадлал.", "$P(X = k) = C_n^k \\, p^k (1-p)^{n-k}$. $C_n^k$ is the number of orders, and $p^k (1-p)^{n-k}$ is the probability of one order."))


@B.kind("figure", 1, [("-+--", "0.2"), ("+-+", "0.3"), ("++--", "0.6")])
def _(r, ps):
    p, n, k = Q(ps), len(r), r.count("+")
    v = p ** k * (1 - p) ** (n - k)
    assert v == seqs(n, p, lambda s: s == tuple(int(c == "+") for c in r))
    return P(f"Тоглогчийн шидэлт бүр ${ps}$ магадлалтай орно. {IND[0]} Зурагт ${n}$ шидэлтийн үр дүнг дарааллаар нь үзүүлэв: + нь орсон, − нь алдсан. Үр дүн яг энэ дарааллаар гарах магадлал хэд вэ?{DC[0]}", f"Each throw of a player goes in with probability ${ps}$. {IND[1]} The figure shows the results of ${n}$ throws in order: + is in, − is a miss. What is the probability of getting exactly this order?{DC[1]}",
             D_(v), ws((comb(n, k) * v, "other-value", (f"Энэ нь дурын дарааллаар яг ${k}$ удаа орох магадлал. Энд нэг дарааллыг асуусан.", f"That is the probability that exactly ${k}$ go in, in any order. Here one order is asked for.")), ((1 - p) ** k * p ** (n - k) if 2 * k != n else None, "swapped"), (p ** k, "one-case", ("Алдсан шидэлтүүдийг тооцоогүй байна.", "The misses are not taken into account.")), ((1 - p) ** (n - k), "one-case", ("Орсон шидэлтийг тооцоогүй байна.", "The throws that went in are not taken into account.")), (p ** n, "other-value", ("Энэ нь бүх шидэлт орох магадлал.", "That is the probability that every throw goes in.")), f=D_),
             (f"Шидэлт бүрийн магадлалыг үржүүлнэ: ${one(p, k, n, dec)} = {dec(v)}$.", f"Multiply the probabilities of the throws: ${one(p, k, n, dec)} = {dec(v)}$."),
             (f"Орох магадлал ${ps}$ бол алдах магадлал хэд вэ?", f"If a throw goes in with probability ${ps}$, what is the probability of a miss?"), [eq(f"{_s(p)}**{k}*(1-{_s(p)})**{n - k}", v)], fig=slots([c.replace("-", "−") for c in r]))


@B.kind("compare", 2, [("+--+--",), ("-++-+--",), ("+-++-",)])
def _(r):
    n, k = len(r), r.count("+")
    v = comb(n, k)
    assert v == sum(sum(s) == k for s in product((0, 1), repeat=n))
    return P(f"Харваач ${n}$ сум харвав. Харвалтууд хараат бус, онох магадлал адил. Зурагт үр дүнг дарааллаар нь үзүүлэв: + нь оносон, − нь алдсан. Яг ${k}$ удаа онох магадлал яг энэ дарааллын магадлалаас хэд дахин их вэ?", f"An archer shoots ${n}$ arrows. The shots are independent and have the same probability of a hit. The figure shows the results in order: + is a hit, − is a miss. The probability of exactly ${k}$ hits is how many times the probability of exactly this order?",
             N(v), [(N(n * k), "other-value", ("Энэ нь зүгээр л хоёр тооны үржвэр. Дарааллын тоог хэсэглэлээр олно.", "That is only the product of two numbers. Count the orders with a combination.")), (N(2 ** n), "other-value", ("Энэ нь бүх боломжит дарааллын тоо.", "That is the number of all possible orders.")), (N(n), "one-case", ("Энэ нь яг нэг удаа онох дарааллын тоо.", "That is the number of orders with exactly one hit.")), (N(comb(n, k) * (2 if k == 2 else 6)), "other-value", ("Оносон сумнуудыг өөр хооронд нь ялгаж, нэг дарааллыг олон удаа тоолжээ.", "The hits were told apart, so one order was counted several times."))],
             (f"${k}$ удаа оносон дараалал бүр ижил магадлалтай. Тийм дараалал $C_{{{n}}}^{{{k}}} = {v}$ бий.", f"Every order with ${k}$ hits has the same probability. There are $C_{{{n}}}^{{{k}}} = {v}$ such orders."),
             ("Оносон сумнуудын байрыг хэдэн янзаар авч болох вэ?", "In how many ways can the places of the hits be taken?"), [f"Eq(binomial({n},{k}), {v})"], fig=slots([c.replace("-", "−") for c in r]))


@B.kind("figure", 2, [("ABC", 4, 2), ("ABCD", 3, 1), ("ABACD", 3, 2)])
def _(L, n, k):
    p = Q(L.count("A"), len(L))
    v = bi(n, k, p)
    assert v == seqs(n, p, lambda s: sum(s) == k)
    return P(f"Эргэгчийн бүх хэсэг тэнцүү. Түүнийг ${n}$ удаа эргүүлэв. Зүү яг ${k}$ удаа $A$ дээр зогсох магадлал хэд вэ?{FR[0]}", f"All sectors of the spinner are equal. It is spun ${n}$ times. What is the probability that the arrow stops on $A$ exactly {'once' if k == 1 else f'${k}$ times'}?{FR[1]}".replace("once", "$1$ time"),
             m(v), ws((v / comb(n, k), "one-order"), (bi(n, n - k, p) if 2 * k != n else None, "swapped"), (comb(n, k) * p ** k, "one-case", (f"Үлдсэн ${n - k}$ удаа $A$ дээр зогсохгүй байхыг тооцоогүй.", "The spins that do not stop on $A$ were left out.")), (Q(k, n), "other-value", ("Энэ нь зөвхөн амжилтын хувь. Магадлалыг $p$-ээр бодно.", "That is only the share of successes. The probability is worked out from $p$.")), (p ** k, "one-order")),
             (f"$p = {rat(p)}$. ${k}$ удаа $A$ гарах $C_{n}^{k} = {comb(n, k)}$ дараалал бий: ${comb(n, k)} \\cdot {one(p, k, n)} = {rat(v)}$.", f"$p = {rat(p)}$. There are $C_{n}^{k} = {comb(n, k)}$ orders with ${k}$ on $A$: ${comb(n, k)} \\cdot {one(p, k, n)} = {rat(v)}$."),
             ("Нэг дарааллын магадлалыг бичээд, тийм дараалал хэд байгааг тоолоорой.", "Write the probability of one order, then count how many such orders there are."), [eq(bs(n, k, p), v)], fig=spin(L))


@B.kind("reverse", 2, [(9, "0.3", 4), (8, "0.2", 3), (10, "0.6", 6)])
def _(n, ps, k):
    q = dec(1 - Q(ps))
    j = n - k
    assert comb(n, j) * Q(q) ** j * Q(ps) ** k == bi(n, k, ps)
    return P(f"Тоглогчийн шидэлт бүр ${ps}$ магадлалтай орно. {IND[0]} $C_{{{n}}}^{{{j}}} \\cdot {q}^{j} \\cdot {ps}^{k}$ нь ${n}$ шидэлтийн яг $k$ нь орох магадлал. $k$ хэд вэ?", f"Each throw of a player goes in with probability ${ps}$. {IND[1]} $C_{{{n}}}^{{{j}}} \\cdot {q}^{j} \\cdot {ps}^{k}$ is the probability that exactly $k$ of ${n}$ throws go in. What is $k$?",
             N(k), [(N(j), "swapped", (f"Энэ нь алдсан шидэлтийн тоо: ${q}$ нь алдах магадлал.", f"That is the number of misses: ${q}$ is the probability of a miss.")), (N(n), "other-value", ("Энэ нь бүх шидэлтийн тоо.", "That is the number of all throws.")), (N(abs(j - k)), "other-value", ("Хоёр зэргийн илтгэгчийг хасжээ. Зөвхөн орсон шидэлтийнх хэрэгтэй.", "The two exponents were subtracted. Only the one for the throws that go in is needed.")), (N(k + 1), "off-by-one", ("Зэргийн илтгэгчийг дахин уншаарай.", "Read the exponents again."))],
             (f"${ps}$ нь орох магадлал, зэргийн илтгэгч нь ${k}$. Алдсан ${j}$ шидэлтийн байрыг авах нь орсон ${k}$ шидэлтийнхийг авахтай адил: $C_{{{n}}}^{{{j}}} = C_{{{n}}}^{{{k}}}$. $k = {k}$.", f"${ps}$ is the probability of going in, and its exponent is ${k}$. Placing the ${j}$ misses is the same as placing the ${k}$ others: $C_{{{n}}}^{{{j}}} = C_{{{n}}}^{{{k}}}$. $k = {k}$."),
             ("Хоёр зэргийн суурийн аль нь орох магадлал вэ?", "Of the two bases, find the one that is the probability of going in."), [eq(f"binomial({n},{j})*{_s(q)}**{j}*{_s(ps)}**{k}", bi(n, k, ps)), f"Eq({n}-{j}, {k})"])


@B.kind("multi-step", 3, [(4, 2, Q(1, 3)), (5, 3, Q(1, 2)), (5, 2, Q(1, 3))])
def _(n, k, p):
    c, o = n - k + 1, p ** k * (1 - p) ** (n - k)
    v = c * o
    assert v == seqs(n, p, lambda s: sum(s) == k and "1" * k in "".join(map(str, s)))
    return P(f"Харваач ${n}$ сум харвана. Сум бүр бусдаасаа хамаарахгүйгээр ${rat(p)}$ магадлалтай онодог. Яг ${k}$ сум онох бөгөөд тэдгээр нь завсаргүй дараалсан байх магадлал хэд вэ?{FR[0]}", f"An archer shoots ${n}$ arrows. Each arrow hits with probability ${rat(p)}$, independently of the others. What is the probability that exactly ${k}$ arrows hit and these ${k}$ are consecutive?{FR[1]}".replace(f"these ${k}$ are", "they are"),
             m(v), ws((bi(n, k, p), "other-value", (f"Энд оносон сумнууд дараалсан байх албагүй бүх тохиолдлыг авчээ.", "This takes every order, also those where the hits are apart.")), (o, "one-order", (f"Энэ нь ганц дарааллын магадлал. Дараалсан ${k}$ оносон сум хэд хэдэн газраас эхэлж болно.", f"That is the probability of one order only. The run of ${k}$ hits can start at several places.")), (c * p ** k, "one-case", ("Алдсан сумнуудын магадлалыг үржүүлээгүй байна.", "The probabilities of the misses are missing.")), (n * o, "other-value", (f"Дараалсан ${k}$ оносон сум ${n}$ газраас биш, ${c}$ газраас л эхэлж чадна.", f"The run of ${k}$ hits can start at ${c}$ places, not at ${n}$."))),
             (f"Дараалсан ${k}$ оносон сум ${c}$ газраас эхэлж болно. Нэг дарааллын магадлал ${one(p, k, n)} = {rat(o)}$. Нийт ${c} \\cdot {rat(o)} = {rat(v)}$.", f"The run of ${k}$ hits can start at ${c}$ places. One order has probability ${one(p, k, n)} = {rat(o)}$. In all ${c} \\cdot {rat(o)} = {rat(v)}$."),
             ("Тохирох дарааллуудыг + ба − тэмдгээр бүгдийг нь бичээд үзээрэй.", "Write out all the orders that fit, with + and −."), [eq(f"({n}-{k}+1)*{_s(p)}**{k}*(1-{_s(p)})**{n - k}", v)])


@B.kind("figure", 3, [(Q(2, 3), 1), (Q(1, 4), 2), (Q(3, 5), 2)])
def _(p, k):
    v, t = bi(3, k, p), p ** 3
    assert v == seqs(3, p, lambda s: sum(s) == k)
    top = f"A, {t.p}/{t.q}"
    br3 = lambda first: [(None, top if first else "A"), (None, "B")]
    f = tree([(None, "A", [(None, "A", br3(True)), (None, "B", br3(False))]), (None, "B", [(None, "A", br3(False)), (None, "B", br3(False))])], dx=5, gap=1.7)
    return P(f"Ижил туршилтыг $3$ удаа давтана. Туршилтууд хараат бус, үр дүн нь $A$ эсвэл $B$. Модны схемийн хамгийн дээд замын магадлалыг төгсгөлд нь бичжээ. $A$ яг ${k}$ удаа гарах магадлал хэд вэ?{FR[0]}", f"The same trial is repeated $3$ times. The trials are independent, and the outcome is $A$ or $B$. In the tree the probability of the whole top path is written at its end. What is the probability that $A$ comes up exactly {'$1$ time' if k == 1 else f'${k}$ times'}?{FR[1]}",
             m(v), ws((v / 3, "one-order"), (bi(3, 3 - k, p), "swapped"), (p, "other-value", ("Энэ нь нэг туршилтад $A$ гарах магадлал.", "That is the probability of $A$ in one trial."))),
             (f"$p^3 = {rat(t)}$ тул $p = {rat(p)}$. Тохирох $3$ зам бий: $3 \\cdot {one(p, k, 3)} = {rat(v)}$.", f"$p^3 = {rat(t)}$, so $p = {rat(p)}$. There are $3$ paths that fit: $3 \\cdot {one(p, k, 3)} = {rat(v)}$."),
             ("Хамгийн дээд зам $A$, $A$, $A$. Магадлал нь $p^3$.", "The top path is $A$, $A$, $A$. Its probability is $p^3$."), [eq(f"{_s(p)}**3", t), eq(bs(3, k, p), v)], fig=f)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: зөвхөн нэмэхүүнүүдээ нэрлээрэй", "Drill: only name the terms"),
         ("Магадлалыг бодохгүй. $X$-ийн аль утгууд үзэгдэлд орохыг л тогтооно.", "Do not calculate probabilities. Only decide which values of $X$ belong to the event."),
         ("Өгүүлбэрийг $X$-ийн утгуудын жагсаалт болгож, аль талыг нь бодохоо шийдэх.", "Turn words into a list of values of $X$ and decide which side to work on."),
         ("«Дор хаяж $k$»: $X \\ge k$. «$k$-аас олон»: $X \\ge k + 1$. «Хамгийн ихдээ $k$»: $X \\le k$.", "“At least $k$”: $X \\ge k$. “More than $k$”: $X \\ge k + 1$. “At most $k$”: $X \\le k$."))

PH = {">=": (lambda k: (f"дор хаяж ${k}$", f"at least ${k}$"), lambda x, k: x >= k), "<=": (lambda k: (f"хамгийн ихдээ ${k}$", f"at most ${k}$"), lambda x, k: x <= k),
      ">": (lambda k: (f"{W(k, 'abl')} олон", f"more than ${k}$"), lambda x, k: x > k), "<": (lambda k: (f"{W(k, 'abl')} цөөн", f"fewer than ${k}$"), lambda x, k: x < k)}


def ph(op, k):
    return PH[op][0](k)


def vals(op, k, n):
    return [x for x in range(n + 1) if PH[op][1](x, k)]


@C.kind("stripped-drill", 1, [((">=", 4), [(">=", 4), (">", 4), (">", 3), ("<=", 4)]), (("<=", 5), [("<", 5), ("<=", 5), (">=", 5), ("<", 6)]), ((">=", 2), [(">", 2), ("<=", 2), (">=", 2), (">", 1)])])
def _(t, rows):
    n = 9
    ok = [L for L, r in zip("ABCD", rows) if vals(*r, n) == vals(*t, n)]
    assert len(ok) == 2
    bad = [L for L in "ABCD" if L not in ok]
    s = lambda L: "$" + ",\\ ".join(sorted(L)) + "$"
    o = {">=": "\\ge", "<=": "\\le"}[t[0]]
    T = [tab(i, (("Үсэг", "Letter"), ("Өгүүлбэр", "Words")), [(N(L), tuple(f"{x} {y}" for x, y in zip(ph(*r), ("амжилт", "success" if r[1] == 1 else "successes")))) for L, r in zip("ABCD", rows)]) for i in (0, 1)]
    lst = lambda op, k: "$" + ",\\ ".join(map(str, vals(op, k, n))) + "$"
    return P(f"$X$ нь ${n}$ туршилт дахь амжилтын тоо. $X {o} {t[1]}$ гэсэн утгатай хоёр мөрийн үсгийг цагаан толгойн дарааллаар бичээрэй.{T[0]}", f"$X$ is the number of successes in ${n}$ trials. Two rows of the table mean $X {o} {t[1]}$. Write their letters in alphabetical order.{T[1]}",
             s(ok), [(s([ok[0], bad[0]]), "off-by-one", (f"${bad[0]}$ мөрийн утгууд: {lst(*rows['ABCD'.index(bad[0])])}. Энэ таарахгүй.", f"The values for ${bad[0]}$ are {lst(*rows['ABCD'.index(bad[0])])}. They do not fit.")), (s([ok[1], bad[1]]), "off-by-one", (f"${bad[1]}$ мөрийн утгууд: {lst(*rows['ABCD'.index(bad[1])])}. Энэ таарахгүй.", f"The values for ${bad[1]}$ are {lst(*rows['ABCD'.index(bad[1])])}. They do not fit.")), (s(bad), "off-by-one", ("Мөр бүрийн утгуудыг жагсааж шалгаарай.", "List the values for each row and check."))],
             (f"$X {o} {t[1]}$ нь {lst(*t)} утгууд. ${ok[0]}$, ${ok[1]}$ мөрүүд яг эдгээр утгыг өгнө.", f"$X {o} {t[1]}$ means the values {lst(*t)}. Rows ${ok[0]}$ and ${ok[1]}$ give exactly these."),
             ("Захын тоо өөрөө орох эсэхийг мөр бүрд шалгаарай.", "In each row check whether the end number itself is included."), [f"Eq({sum(vals(*rows['ABCD'.index(L)], n))}, {sum(vals(*t, n))})" for L in ok])


@C.kind("stripped-drill", 1, [(12, ">=", 3), (15, "<=", 12), (20, ">=", 17)])
def _(n, op, k):
    a = len(vals(op, k, n))
    b = n + 1 - a
    v = min(a, b)
    o = {">=": "\\ge", "<=": "\\le"}[op]
    side = [x for x in range(n + 1) if (x in vals(op, k, n)) == (a < b)]
    L = "$" + ",\\ ".join(map(str, side)) + "$"
    return P(f"$X \\sim B({n},\\ p)$. $P(X {o} {k})$ магадлалыг олоход $P(X = k)$ хэлбэрийн хамгийн цөөндөө хэдэн магадлал бодох шаардлагатай вэ?", f"$X \\sim B({n},\\ p)$. To find $P(X {o} {k})$, what is the least number of probabilities of the form $P(X = k)$ that must be calculated?",
             N(v), [(N(max(a, b)), "other-value", ("Энэ нь олон утгатай талынх нь тоо. Нөгөө талыг $1$-ээс хасаж болно.", "That is the longer side. The other side can be used with $1$ minus.")), (N(v - 1), "off-by-one", ("Нэг утгыг орхижээ. Утгуудыг жагсааж тоолоорой.", "One value is missing. List the values and count them.")), (N(v + 1), "off-by-one", ("Нэг утгыг илүү тоолжээ. Утгуудыг жагсааж тоолоорой.", "One value too many. List the values and count them.")), (N(n), "other-value", ("Энэ нь туршилтын тоо.", "That is the number of trials."))],
             (f"$X {o} {k}$ үзэгдэлд ${a}$ утга, гүйцээлтэд нь ${b}$ утга бий. Цөөн тал нь {L}: ${v}$ магадлал.", f"The event $X {o} {k}$ has ${a}$ values and its complement has ${b}$. The shorter side is {L}: ${v}$ probabilities."),
             (f"$X$ нь $0$-ээс ${n}$ хүртэл утга авна. Үзэгдэл ба гүйцээлтийн утгуудыг тоолоорой.", f"$X$ goes from $0$ to ${n}$. Count the values in the event and in its complement."), [f"Eq(Min({a}, {n}+1-{a}), {v})"])


@C.kind("stripped-drill", 2, [(10, ">=", 7), (12, "<=", 4), (9, ">", 5)])
def _(n, op, k):
    ys = sorted(n - x for x in vals(op, k, n))
    least = op == "<="
    v = ys[0] if least else ys[-1]
    w = ("дор хаяж", "at least") if least else ("хамгийн ихдээ", "at most")
    e = ph(op, k)
    return P(f"Номин ${n}$ удаа шиднэ. «{e[0].capitalize()} шидэлт орно» гэдгийг алдсан шидэлтээр хэлбэл «{w[0]} $m$ шидэлт алдана» болно. $m$ хэд вэ?", f"Nomin throws ${n}$ times. In terms of misses, “{e[1]} throws go in” means “{w[1]} $m$ throws miss”. What is $m$?",
             N(v), [(N(k), "other-value", (f"Энэ нь орсон шидэлтийн тоо. Алдсаныг ${n}$-аас хасаж олно.".replace(f"${n}$-аас", W(n, "abl")), f"That is a number of throws that go in. For the misses subtract from ${n}$.")), (N(v + 1), "off-by-one"), (N(v - 1), "off-by-one"), (N(n), "other-value", ("Энэ нь бүх шидэлтийн тоо.", "That is the number of all throws."))],
             (f"Орсон тоо {', '.join(N(x) for x in vals(op, k, n))} байна. Алдсан нь ${n} - X$, иймд {', '.join(N(y) for y in ys)}. $m = {v}$.", f"The number that go in is {', '.join(N(x) for x in vals(op, k, n))}. The misses are ${n} - X$, so {', '.join(N(y) for y in ys)}. $m = {v}$."),
             ("Орсон шидэлт олшрох тусам алдсан нь цөөрнө. Захын утгыг шалгаарай.", "The more throws go in, the fewer miss. Check the end value."), [f"Eq({n}-{vals(op, k, n)[-1] if least else vals(op, k, n)[0]}, {v})"])


@C.kind("stripped-drill", 1, [
    (("Эд анги бүр $0.03$ магадлалтай гэмтэлтэй. $20$ эд ангийн дор хаяж нэг нь гэмтэлтэй байх", "Each part is faulty with probability $0.03$. Write an expression for the probability that at least one of $20$ parts is faulty"), 20, "0.03"),
    (("Имэйл бүр $0.08$ магадлалтай спам. $15$ имэйлийн дор хаяж нэг нь спам байх", "Each email is spam with probability $0.08$. Write an expression for the probability that at least one of $15$ emails is spam"), 15, "0.08"),
    (("Үр бүр $0.9$ магадлалтай соёолдог. $30$ үрийн дор хаяж нэг нь соёолохгүй байх", "Each seed sprouts with probability $0.9$. Write an expression for the probability that at least one of $30$ seeds does not sprout"), 30, "0.1")])
def _(st, n, ps):
    q = dec(1 - Q(ps))
    d = pmf(n, ps)
    assert 1 - Q(q) ** n == sum(d[1:])
    e = lambda t: f"${t}$"
    return P(f"{st[0]} магадлалын илэрхийллийг бичээрэй. Хариуг $1 - a^n$ хэлбэрээр бичнэ, утгыг нь бодохгүй. Туршилтууд хараат бус.", f"{st[1]}. Give it in the form $1 - a^n$ and do not calculate. The trials are independent.",
             e(f"1 - {q}^{{{n}}}"), [(e(f"1 - {ps}^{{{n}}}"), "opposite", ("Энэ нь «бүгд амжилт» гэдгийн гүйцээлт. «Дор хаяж нэг»-ийн гүйцээлт нь «нэг ч амжилтгүй».", "That is the complement of “all are successes”. The complement of “at least one” is “none”.")), (e(f"{q}^{{{n}}}"), "opposite", ("Энэ нь нэг ч амжилтгүй байх магадлал. Гүйцээлтийг нь авна.", "That is the probability of no success at all. Take its complement.")), (e(f"{n} \\cdot {ps}"), "other-value", ("Энэ нь математик дундаж, магадлал биш.", "That is the expected number, not a probability."))],
             (f"Тоолж байгаа зүйл нэг туршилтад ${ps}$ магадлалтай, гарахгүй байх нь ${q}$. Нэг ч гарахгүй байх магадлал ${q}^{{{n}}}$, иймд $1 - {q}^{{{n}}}$.", f"What is counted has probability ${ps}$ in one trial, and ${q}$ of not happening. It never happens with probability ${q}^{{{n}}}$, so the answer is $1 - {q}^{{{n}}}$."),
             ("«Дор хаяж нэг»-ийн гүйцээлт юу вэ?", "What is the complement of “at least one”?"), [f"Eq(1-{_s(q)}**{n}, 1-(1-{_s(ps)})**{n})"])


@C.kind("modelling", 2, [(12, 60), (8, 70), (15, 50)])
def _(n, pc):
    k = -(-n * pc // 100)
    v = n - k + 1
    assert v == sum(100 * x >= pc * n for x in range(n + 1)) and (n * pc) % 100
    x = dec(Q(n * pc, 100))
    L = "$" + ",\\ ".join(map(str, range(k, n + 1))) + "$"
    return P(f"Шалгалт ${n}$ асуулттай. Тэнцэхийн тулд асуултын дор хаяж ${pc}\\%$-д зөв хариулна. $X$ нь зөв хариултын тоо. Тэнцэх магадлалыг шууд нэмж олоход $P(X = k)$ хэлбэрийн хэдэн нэмэхүүн гарах вэ?", f"A test has ${n}$ questions. To pass, at least ${pc}\\%$ of them must be answered correctly. $X$ is the number of correct answers. If the probability of passing is added up directly, how many terms of the form $P(X = k)$ are there?",
             N(v), [(N(k), "other-value", ("Энэ нь тэнцэх хамгийн бага зөв хариултын тоо. Нэмэхүүнийг тоолно.", "That is the least number of correct answers for a pass. Count the terms.")), (N(v - 1), "off-by-one", (f"$X = {k}$ ба $X = {n}$ хоёулаа орно.", f"Both $X = {k}$ and $X = {n}$ belong.")), (N(v + 1), "off-by-one", (f"${k - 1}$ зөв хариулт хүрэлцэхгүй.", f"${k - 1}$ correct answers are not enough.")), (N(n), "other-value", ("Энэ нь асуултын тоо.", "That is the number of questions."))],
             (f"${n}$ асуултын ${pc}\\%$ нь ${x}$, иймд дор хаяж ${k}$ зөв хариулт хэрэгтэй. Утгууд нь {L}: ${v}$ нэмэхүүн.", f"${pc}\\%$ of ${n}$ is ${x}$, so at least ${k}$ correct answers are needed. The values are {L}: ${v}$ terms."),
             ("Зөв хариултын тоо бүхэл. Тэнцэх хамгийн бага тоог олоорой.", "The number of correct answers is whole. Find the least one that passes."), [f"Eq({n}-ceiling(Rational({n * pc},100))+1, {v})"])


def _sum(ks):
    return " + ".join(f"P({k})" for k in ks)


@C.kind("stripped-drill", 2, [(4, (">", 2), [(1, (2, 3, 4)), (1, (3, 4)), (-1, (2,)), (-1, (0,))]), (6, (">=", 2), [(-1, (0,)), (-1, (2,)), (-1, (0, 1)), (1, (3, 4, 5, 6))]), (7, ("<", 3), [(1, (0, 1, 2)), (1, (0, 1, 2, 3)), (-1, (3,)), (1, (1, 2))])])
def _(n, e, rows):
    S_ = [set(r[1]) if r[0] == 1 else set(range(n + 1)) - set(r[1]) for r in rows]
    t = set(vals(*e, n))
    k = S_.index(t) + 1
    assert S_.count(t) == 1
    tx = [f"${_sum(r[1])}$" if r[0] == 1 else "$1 - " + " - ".join(f"P({x})" for x in r[1]) + "$" for r in rows]
    T = [tab(i, (("Дугаар", "Number"), ("Илэрхийлэл", "Expression")), [(N(j + 1), x) for j, x in enumerate(tx)]) for i in (0, 1)]
    show = lambda s: "$" + ",\\ ".join(map(str, sorted(s))) + "$"
    w = ph(*e)
    return P(f"$X$ нь ${n}$ туршилт дахь амжилтын тоо, $P(k)$ нь $X = k$ байх магадлал. Амжилт {w[0]} байх магадлалыг өгөх мөрийн дугаарыг бичээрэй.{T[0]}", f"$X$ is the number of successes in ${n}$ trials, and $P(k)$ is the probability of $X = k$. One row gives the probability of {w[1]} successes. Write its number.{T[1]}",
             N(k), [(N(j + 1), "off-by-one", (f"Энэ мөр $X$-ийн {show(s)} утгуудыг авна.", f"This row takes the values {show(s)} of $X$.")) for j, s in enumerate(S_) if j + 1 != k],
             (f"Үзэгдэлд $X$-ийн {show(t)} утгууд орно. Үүнийг ${k}$ дугаар мөр өгнө.", f"The event has the values {show(t)} of $X$. Row ${k}$ gives exactly these."),
             ("Мөр бүр $X$-ийн аль утгуудыг авч байгааг жагсаагаарай.", "List the values of $X$ that each row takes."), [eq("+".join(bs(n, x, Q(1, 3)) for x in sorted(S_[k - 1])), sum(pmf(n, Q(1, 3))[x] for x in t))])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хуримтлагдах магадлал", "Cumulative probabilities"),
         ("Эхлээд утгуудаа жагсаагаад, цөөн нэмэхүүнтэй талыг бодно.", "List the values first, then work on the side with fewer terms."),
         ("Дор хаяж, хамгийн ихдээ, хооронд гэсэн асуултад хариулах.", "Answer questions with at least, at most and between."),
         ("$P(X \\ge 1) = 1 - (1-p)^n$. Бүх утгын магадлалын нийлбэр $1$.", "$P(X \\ge 1) = 1 - (1-p)^n$. The probabilities of all the values add up to $1$."))


@D.kind("figure", 1, [(3, "0.2", "0.128"), (3, "0.1", "0.243"), (3, "0.4", "0.072")])
def _(n, ps, st):
    d = pmf(n, ps)
    v = 1 - d[0] - d[1]
    assert v == seqs(n, ps, lambda s: sum(s) >= 2)
    fig = distbars({0: Fr(str(dec(d[0]))), 1: Fr(str(dec(d[1]))), **{k: 0 for k in range(2, n + 1)}}, xl=("Орсон шидэлт", "Throws that go in"), step=Fr(st))
    return P(f"${n}$ хараат бус шидэлт хийв. $X$ нь орсон шидэлтийн тоо. Зурагт $X$-ийн тархалтын эхний хоёр баганыг л зурсан, бусад баганыг хараахан зураагүй. Дор хаяж $2$ шидэлт орох магадлал хэд вэ?{DC[0]}", f"$X$ is the number of throws that go in out of ${n}$ independent throws. The figure shows only the first two bars of the distribution of $X$. The other bars have not been drawn yet. What is the probability that at least $2$ throws go in?{DC[1]}",
             D_(v), ws((d[0] + d[1], "opposite"), (1 - d[0], "off-by-one", ("Энэ нь дор хаяж $1$ шидэлт орох магадлал.", "That is the probability that at least $1$ throw goes in.")), (1 - d[1], "one-case", ("$X = 0$ тохиолдлыг хасаагүй байна.", "The case $X = 0$ was not subtracted.")), (d[2], "one-case", (f"Энэ нь зөвхөн $X = 2$ үеийн магадлал.", "That is the probability of $X = 2$ only.")), f=D_),
             (f"$P(X = 0) = {dec(d[0])}$, $P(X = 1) = {dec(d[1])}$. $1 - {dec(d[0])} - {dec(d[1])} = {dec(v)}$.", f"$P(X = 0) = {dec(d[0])}$, $P(X = 1) = {dec(d[1])}$. $1 - {dec(d[0])} - {dec(d[1])} = {dec(v)}$."),
             ("Бүх баганын өндрийн нийлбэр хэд вэ?", "What do the heights of all the bars add up to?"), [eq(f"1-({bs(n, 0, ps)})-({bs(n, 1, ps)})", v)], fig=fig)


@D.kind("figure", 2, [("0.4", "<=", 2), ("0.2", ">=", 3), ("0.3", "<=", 1)])
def _(ps, op, k):
    d = pmf(4, ps)
    F = [sum(d[:j + 1]) for j in range(5)]
    q = dec(1 - Q(ps))
    o = {"<=": "\\le", ">=": "\\ge"}[op]
    x = 4 - k
    v = 1 - F[x - 1] if op == "<=" else F[x]
    assert v == seqs(4, q, lambda s: sum(s) in vals(op, k, 4))
    ev = f"X \\ge {x}" if op == "<=" else f"X \\le {x}"
    calc = f"P({ev}) = 1 - P(X \\le {x - 1}) = 1 - {dec(F[x - 1])} = {dec(v)}" if op == "<=" else f"P({ev}) = {dec(v)}"
    raw = F[k] if op == "<=" else 1 - F[k - 1]
    near = 1 - F[x] if op == "<=" else F[x - 1]
    T = table(["$k$", *(N(j) for j in range(5))], [["$P(X \\le k)$", *(D_(z) for z in F)]])
    return P(f"$X \\sim B(4,\\ {ps})$, $Y \\sim B(4,\\ {q})$. Хүснэгтэд зөвхөн $X$-ийн хуримтлагдах магадлалыг өгөв. $P(Y {o} {k})$ магадлалыг олоорой.{DC[0]}{T}", f"$X \\sim B(4,\\ {ps})$ and $Y \\sim B(4,\\ {q})$. The table gives cumulative probabilities only for $X$. Find $P(Y {o} {k})$.{DC[1]}{T}",
             D_(v), ws((raw, "swapped", (f"Энэ нь $P(X {o} {k})$. Хүснэгт $Y$-ийнх биш.", f"That is $P(X {o} {k})$. The table is not for $Y$.")), (near, "off-by-one"), (1 - v, "opposite"), (d[x], "one-case", (f"Энэ нь зөвхөн $Y = {k}$ үеийн магадлал.", f"That is the probability of $Y = {k}$ only.")), f=D_),
             (f"${q} = 1 - {ps}$ тул $Y$-ийн амжилт нь $X$-ийн бүтэлгүйтэлтэй ижил магадлалтай. Иймд $Y$-ийг $4 - X$ гэж үзэж болно. $Y {o} {k}$ нь ${ev}$ гэсэн үг. ${calc}$.", f"${q} = 1 - {ps}$, so a success for $Y$ has the same probability as a failure for $X$. So $Y$ can be taken as $4 - X$. $Y {o} {k}$ means ${ev}$. ${calc}$."),
             ("Хоёр тархалтын $p$-г нэмбэл хэд вэ? $X$-ийн бүтэлгүйтлийг тоолоод үзээрэй.", "What do the two values of $p$ add up to? Try counting the failures of $X$."), [eq("+".join(bs(4, j, q) for j in vals(op, k, 4)), v)])


@D.kind("reverse", 2, [(2, 4, "0.36"), (2, 4, "0.19"), (3, 6, "0.5")])
def _(n, N2, vs):
    q = 1 - Q(vs)
    r = N2 // n
    v = 1 - q ** r
    if n == 2:
        assert v == seqs(N2, 1 - root(q), any)
    return P(f"Бат байг ${n}$ удаа харвахад дор хаяж нэг удаа онох магадлал ${vs}$. Харвалтууд хараат бус, онох магадлал адил. Тэр ${N2}$ удаа харвавал дор хаяж нэг удаа онох магадлал хэд болох вэ?{DC[0]}", f"When Bat shoots ${n}$ arrows, the probability of at least one hit is ${vs}$. The shots are independent and have the same probability of a hit. What is the probability of at least one hit if he shoots ${N2}$ arrows?{DC[1]}",
             D_(v), [(D_(r * Q(vs)), "other-value", ("Харвалтын тоо хоёр дахин ихэссэн ч магадлал хоёр дахин ихсэхгүй.", "Twice as many shots do not make the probability twice as large.")), (D_(q ** r), "opposite", ("Энэ нь нэг ч онохгүй байх магадлал. Гүйцээлтийг нь авна.", "That is the probability of no hit at all. Take its complement.")), (D_(Q(vs) ** r), "swapped", (f"Энэ нь эхний ${n}$, дараагийн ${n}$ харвалтын аль алинд нь дор хаяж нэг онох магадлал.", f"That is the probability of at least one hit both in the first ${n}$ and in the next ${n}$ shots.")), (D_(1 - Q(vs) ** r), "swapped", ("Гүйцээлтийг буруу авчээ. Нэг ч онохгүй байх магадлалыг квадрат зэрэгт дэвшүүлнэ.", "The wrong complement was taken. Square the probability of no hit.")), (D_(Q(vs)), "other-value", ("Энэ нь өмнөх цөөн харвалтынх. Харвалт олшроход магадлал ихэснэ.", "That is the probability for the smaller number of shots. With more shots it grows."))],
             (f"${n}$ харвалтад нэг ч онохгүй байх магадлал $1 - {vs} = {dec(q)}$. ${N2}$ харвалт нь ийм $2$ бүлэг: ${dec(q)}^2 = {dec(q ** 2)}$. Иймд $1 - {dec(q ** 2)} = {dec(v)}$.", f"The probability of no hit in ${n}$ shots is $1 - {vs} = {dec(q)}$. ${N2}$ shots are $2$ such groups: ${dec(q)}^2 = {dec(q ** 2)}$. So $1 - {dec(q ** 2)} = {dec(v)}$."),
             (f"${N2}$ харвалтыг ${n}$ харвалттай хоёр бүлэг гэж үзээрэй. Нэг ч онохгүй байх магадлалаас эхэлнэ.", f"Think of ${N2}$ shots as two groups of ${n}$. Start from the probability of no hit."), [eq(f"1-(1-{_s(vs)})**({N2}/{n})", v)])


@D.kind("compare", 3, [("0.1",), ("0.2",), ("0.3",)])
def _(ps):
    q = 1 - Q(ps)
    a, d = q ** 2, pmf(4, ps)
    b = d[0] + d[1]
    v = b - a
    assert a == seqs(2, ps, lambda s: not any(s)) and b == seqs(4, ps, lambda s: sum(s) <= 1) and v > 0
    T = [tab(i, (("Журам", "Rule"), ("Шалгах тоо", "Parts checked"), ("Зөвшөөрөх гэмтэл", "Faulty parts allowed")), [("$A$", N(2), N(0)), ("$B$", N(4), (f"хамгийн ихдээ $1$", "at most $1$"))]) for i in (0, 1)]
    return P(f"Их багцын эд анги бүр ${ps}$ магадлалтай гэмтэлтэй, эд ангиуд хараат бус. Багцыг хүлээн авах хоёр журмыг хүснэгтэд өгөв. $B$ журмаар багцыг авах магадлал $A$ журмынхаас хэдээр их вэ?{DC[0]}{T[0]}", f"Each part of a large batch is faulty with probability ${ps}$, independently of the others. The table gives two rules for accepting the batch. By how much is the probability of accepting greater under rule $B$ than under rule $A$?{DC[1]}{T[1]}",
             D_(v), ws((b, "other-value", ("Энэ нь $B$ журмын магадлал. $A$ журмынхыг хасна.", "That is the probability for rule $B$. Subtract the one for rule $A$.")), (a, "other-value", ("Энэ нь $A$ журмын магадлал.", "That is the probability for rule $A$.")), (a - d[0], "one-case", ("$B$ журамд яг $1$ гэмтэлтэй байх тохиолдлыг орхижээ.", "The case of exactly $1$ faulty part was left out for rule $B$.")), (abs(d[0] + d[1] / 4 - a), "one-order", ("Яг $1$ гэмтэлтэй байх $4$ дараалал бий.", "There are $4$ orders with exactly $1$ faulty part.")), f=D_),
             (f"$A$: ${dec(q)}^2 = {dec(a)}$. $B$: ${dec(q)}^4 + 4 \\cdot {ps} \\cdot {dec(q)}^3 = {dec(d[0])} + {dec(d[1])} = {dec(b)}$. Зөрүү ${dec(b)} - {dec(a)} = {dec(v)}$.", f"$A$: ${dec(q)}^2 = {dec(a)}$. $B$: ${dec(q)}^4 + 4 \\cdot {ps} \\cdot {dec(q)}^3 = {dec(d[0])} + {dec(d[1])} = {dec(b)}$. The difference is ${dec(b)} - {dec(a)} = {dec(v)}$."),
             ("$B$ журамд хоёр тохиолдол бий: гэмтэлгүй эсвэл яг нэг гэмтэлтэй.", "Rule $B$ has two cases: no faulty part, or exactly one."), [eq(f"({bs(4, 0, ps)})+({bs(4, 1, ps)})-(1-{_s(ps)})**2", v)])


@D.kind("modelling", 3, [("0.6", 5, 3, 2, 1), ("0.9", 5, 4, 2, 2), ("0.4", 6, 3, 2, 1)])
def _(ps, n, need, done, got):
    left, k = n - done, need - got
    d = pmf(left, ps)
    v = sum(d[k:])
    full = lambda s: s[:done] == (1,) * got + (0,) * (done - got)
    assert v == seqs(n, ps, lambda s: full(s) and sum(s) >= need) / seqs(n, ps, full)
    so = (f"Эхний ${done}$ шидэлт хоёулаа оров.", f"The first ${done}$ throws both went in.") if got == done else (f"Эхний ${done}$ шидэлтийн $1$ нь орж, $1$ нь алдав.", f"Of the first ${done}$ throws $1$ went in and $1$ missed.")
    L = " + ".join(dec(d[j]) for j in range(k, left + 1))
    ks = ", ".join(f"${j}$" for j in range(k, left + 1))
    return P(f"Шагнал авахын тулд ${n}$ шидэлтийн дор хаяж {W(need, 'acc')} оруулах ёстой. Тоглогчийн шидэлт бүр ${ps}$ магадлалтай орно. {IND[0]} {so[0]} Тоглогч шагнал авах магадлал одоо хэд вэ?{DC[0]}", f"To win a prize a player must get at least ${need}$ of ${n}$ throws in. Each throw goes in with probability ${ps}$. {IND[1]} {so[1]} What is now the probability of winning the prize?{DC[1]}",
             D_(v), ws((sum(pmf(n, ps)[need:]), "other-value", ("Энэ нь шидэж эхлэхээс өмнөх магадлал. Эхний шидэлтүүдийн үр дүн одоо мэдэгдэж байна.", "That is the probability before the first throw. The results of the first throws are known now.")), (d[k], "one-case", (f"Энэ нь үлдсэн ${left}$ шидэлтийн яг ${k}$ нь орох магадлал. Түүнээс олон орвол ч шагнал авна.", f"That is the probability that exactly ${k}$ of the ${left}$ throws left go in. With more the prize is won too.")), (1 - v, "opposite"), (sum(d[need:]), "other-value", ("Аль хэдийн орсон шидэлтийг тооцоогүй байна.", "The throws that already went in were not counted.")), f=D_),
             (f"${left}$ шидэлт үлдсэн, тэдгээрийн дор хаяж ${k}$ нь орох хэрэгтэй. Үлдсэнээс орох шидэлтийн тоо $X \\sim B({left},\\ {ps})$. $X$ нь {ks} байх магадлалуудыг нэмнэ: ${L} = {dec(v)}$.", f"${left}$ throws are left, and at least ${k}$ of them must go in. The number of these that go in is $X \\sim B({left},\\ {ps})$. Add the probabilities of $X$ equal to {ks}: ${L} = {dec(v)}$."),
             ("Хэдэн шидэлт үлдсэн, тэдгээрийн дор хаяж хэд нь орох хэрэгтэй вэ?", "How many throws are left, and at least how many of them must go in?"), [eq("+".join(f"({bs(left, j, ps)})" for j in range(k, left + 1)), v)])


@D.kind("figure", 2, [("AAB", 3), ("AABA", 3), ("ABA", 4)])
def _(L, n):
    p = Q(L.count("A"), len(L))
    v = p ** n + (1 - p) ** n
    assert v == seqs(n, p, lambda s: len(set(s)) == 1)
    return P(f"Эргэгчийн бүх хэсэг тэнцүү. Түүнийг ${n}$ удаа эргүүлэв. ${n}$ удаа бүгд ижил үсэг гарах магадлал хэд вэ?{FR[0]}", f"All sectors of the spinner are equal. It is spun ${n}$ times. What is the probability that all ${n}$ spins give the same letter?{FR[1]}",
             m(v), ws((p ** n, "one-case", ("Бүгд $B$ гарах тохиолдлыг орхижээ.", "The case where all are $B$ was left out.")), (1 - v, "opposite", ("Энэ нь хоёр үсэг хоёулаа гарах магадлал.", "That is the probability that both letters come up.")), ((1 - p) ** n, "one-case", ("Бүгд $A$ гарах тохиолдлыг орхижээ.", "The case where all are $A$ was left out.")), (2 * Q(1, 2) ** n, "swapped", ("$A$, $B$ хоёр ижил боломжтой биш.", "$A$ and $B$ are not equally likely."))),
             (f"Бүгд $A$: ${pw(rat(p), n)} = {rat(p ** n)}$. Бүгд $B$: ${pw(rat(1 - p), n)} = {rat((1 - p) ** n)}$. Нийлбэр нь ${rat(v)}$.", f"All $A$: ${pw(rat(p), n)} = {rat(p ** n)}$. All $B$: ${pw(rat(1 - p), n)} = {rat((1 - p) ** n)}$. Together ${rat(v)}$."),
             (f"$A$-гийн тоог $X$ гэвэл $X$-ийн ямар хоёр утганд бүх үсэг ижил байх вэ?", "Let $X$ be the number of times $A$ comes up. For what two values of $X$ are all the letters the same?"), [eq(f"({bs(n, n, p)})+({bs(n, 0, p)})", v)], fig=spin(L))


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Дундаж ба стандарт хазайлт", "Mean and standard deviation"),
          ("Тархалтын хүснэгт зохиохгүйгээр $n$ ба $p$-ээс шууд олно.", "Work straight from $n$ and $p$, without a table of the distribution."),
          ("Бином тархалтын дундаж, дисперс, стандарт хазайлтыг олох, тэдгээрээс $n$, $p$ руу буцах.", "Find the mean, variance and standard deviation of a binomial distribution, and go back from them to $n$ or $p$."),
          ("$\\mu = np$, дисперс $\\sigma^2 = np(1-p)$, стандарт хазайлт $\\sigma = \\sqrt{np(1-p)}$.", "$\\mu = np$, the variance is $\\sigma^2 = np(1-p)$, the standard deviation is $\\sigma = \\sqrt{np(1-p)}$."))


@E_.kind("figure", 1, [("ABCBC", 100), ("ABCB", 48), ("ABACAD", 64)])
def _(L, n):
    p = Q(L.count("A"), len(L))
    mu, var = moments(pmf(n, p))
    s = root(var)
    assert mu == n * p and var == n * p * (1 - p)
    return P(f"Эргэгчийн бүх хэсэг тэнцүү. Түүнийг ${n}$ удаа эргүүлнэ. $X$ нь $A$ гарсан удаагийн тоо. $X$-ийн математик дундаж $\\mu$ ба стандарт хазайлт $\\sigma$-г олж, $(\\mu,\\ \\sigma)$ хосоор бичээрэй.", f"All sectors of the spinner are equal. It is spun ${n}$ times. $X$ is the number of times $A$ comes up. Find the mean $\\mu$ and the standard deviation $\\sigma$ of $X$. Write the pair $(\\mu,\\ \\sigma)$.",
             pair(mu, s), [(pair(mu, var), "variance-as-sd"), (pair(s, mu), "swapped", ("Хосын хоёр тооны байрыг сольжээ.", "The two numbers of the pair have changed places.")), (pair(n - mu, s), "swapped", ("Энэ дундаж нь $A$ гараагүй удаагийнх.", "This is the mean number of times $A$ does not come up.")), (pair(mu, 2 * s), "other-value", ("Дисперсийн язгуурыг дахин шалгаарай.", "Check the square root of the variance again.")), (pair(mu, s + 1), "other-value", ("Дисперсийн язгуурыг дахин шалгаарай.", "Check the square root of the variance again."))],
             (f"$p = {rat(p)}$. $\\mu = {n} \\cdot {rat(p)} = {rat(mu)}$, $\\sigma^2 = {rat(mu)} \\cdot {rat(1 - p)} = {rat(var)}$, $\\sigma = {rat(s)}$.", f"$p = {rat(p)}$. $\\mu = {n} \\cdot {rat(p)} = {rat(mu)}$, $\\sigma^2 = {rat(mu)} \\cdot {rat(1 - p)} = {rat(var)}$, $\\sigma = {rat(s)}$."),
             ("Эхлээд нэг эргүүлэлтэд $A$ гарах магадлалыг зургаас олоорой.", "First find the probability of $A$ in one spin from the figure."), [f"Eq({n}*{_s(p)}, {rat(mu)})", f"Eq(sqrt({n}*{_s(p)}*(1-{_s(p)})), {rat(s)})"], fig=spin(L))


@E_.kind("modelling", 1, [("0.9", 180, ("Онгоц", "A plane")), ("0.95", 57, ("Автобус", "A bus")), ("0.8", 120, ("Онгоц", "A plane"))])
def _(ps, seats, w):
    n = Q(seats) / Q(ps)
    assert n.q == 1 and n * Q(ps) == seats
    q = 1 - Q(ps)
    return P(f"{w[0]} ${seats}$ суудалтай. Тасалбар авсан хүн бүр ${ps}$ магадлалтай ирнэ. Ирэх хүний тооны математик дундаж яг ${seats}$ байхын тулд хэдэн тасалбар зарах вэ?", f"{w[1]} has ${seats}$ seats. Each person with a ticket turns up with probability ${ps}$. How many tickets should be sold so that the expected number of people who turn up is exactly ${seats}$?",
             m(n), [(D_(seats * Q(ps)), "swapped", (f"Энэ нь ${seats}$ тасалбар зарвал ирэх хүний дундаж тоо.", f"That is the mean number of people if ${seats}$ tickets are sold.")), (D_(seats * (1 + q)), "other-value", ("Ирэхгүй хувийг суудлын тооноос биш, зарсан тасалбарын тооноос тооцно.", "The share of people who do not come is taken from the tickets, not from the seats.")), (D_(seats / Q(ps) - seats), "other-value", ("Энэ нь зөвхөн илүү зарах тасалбарын тоо.", "That is only the number of extra tickets.")), (N(seats), "other-value", ("Тэгвэл дунджаар зарим суудал хоосон үлдэнэ.", "Then on average some seats stay empty."))],
             (f"$n$ тасалбар зарвал $\\mu = {ps}n$. ${ps}n = {seats}$ тул $n = {rat(n)}$.", f"If $n$ tickets are sold, $\\mu = {ps}n$. ${ps}n = {seats}$, so $n = {rat(n)}$."),
             ("Зарах тасалбарын тоог $n$ гээд дунджийг нь бичээрэй.", "Call the number of tickets $n$ and write the mean."), [f"Eq({rat(n)}*{_s(ps)}, {seats})"])


@E_.kind("reverse", 2, [(100, 3, "0.1", "<"), (25, 2, "0.8", ">"), (48, 3, "0.25", "<")])
def _(n, s, ps, o):
    p = Q(ps)
    assert moments(pmf(n, p))[1] == s * s and ((p < Q(1, 2)) == (o == "<"))
    c = Q(s * s, n)
    return P(f"$X \\sim B({n},\\ p)$, стандарт хазайлт нь ${s}$, $p {o} \\frac{{1}}{{2}}$. $p$-г олоорой.{DC[0]}", f"$X \\sim B({n},\\ p)$ has standard deviation ${s}$, and $p {o} \\frac{{1}}{{2}}$. Find $p$.{DC[1]}",
             D_(p), [(D_(1 - p), "other-value", (f"Энэ ч тэгшитгэлийг хангана, гэвч $p {o} \\frac{{1}}{{2}}$ биш.", f"This also solves the equation, but it is not true that $p {o} \\frac{{1}}{{2}}$.")), (D_(c), "other-value", ("Энэ нь $p(1-p)$, $p$ биш.", "That is $p(1-p)$, not $p$.")), (D_(Q(s, n)), "variance-as-sd", ("Стандарт хазайлтыг квадрат зэрэгт дэвшүүлж, $p(1-p)$-ээс $p$-г олно.", "Square the standard deviation, and find $p$ from $p(1-p)$.")), (D_(Q(1, 2)), "other-value", (f"$p {o} \\frac{{1}}{{2}}$ гэж өгсөн.", f"It is given that $p {o} \\frac{{1}}{{2}}$."))],
             (f"${n}p(1-p) = {s}^2 = {s * s}$, эндээс $p(1-p) = {dec(c)}$. Энэ квадрат тэгшитгэлийн шийдүүд ${dec(min(p, 1 - p))}$ ба ${dec(max(p, 1 - p))}$. $p {o} \\frac{{1}}{{2}}$ тул $p = {ps}$.", f"${n}p(1-p) = {s}^2 = {s * s}$, so $p(1-p) = {dec(c)}$. This quadratic equation has the solutions ${dec(min(p, 1 - p))}$ and ${dec(max(p, 1 - p))}$. As $p {o} \\frac{{1}}{{2}}$, $p = {ps}$."),
             ("Дисперсийн тэгшитгэл бичээрэй. Квадрат тэгшитгэл гарна.", "Write an equation for the variance. It is quadratic."), [f"Eq({n}*{_s(p)}*(1-{_s(p)}), {s}**2)", f"{_s(p)} {o} Rational(1,2)"])


@E_.kind("multi-step", 3, [(100, "0.8"), (100, "0.5"), (25, "0.2")])
def _(n, ps):
    d = pmf(n, ps)
    mu, var = moments(d)
    M_ = sum((2 * k - n) * x for k, x in enumerate(d))
    V_ = sum((2 * k - n - M_) ** 2 * x for k, x in enumerate(d))
    s, S2 = root(var), root(V_)
    assert M_ == 2 * mu - n and S2 == 2 * s
    return P(f"Чулуу тоон шулууны $0$ дээр байна. Нүүдэл бүрд ${ps}$ магадлалтай баруун тийш, бусад үед зүүн тийш $1$ нэгж шилжинэ. Нүүдлүүд хараат бус. ${n}$ нүүдлийн дараах байрлалын математик дундаж $\\mu$, стандарт хазайлт $\\sigma$-г $(\\mu,\\ \\sigma)$ хосоор бичээрэй.", f"A stone is at $0$ on the number line. In each move it goes $1$ unit to the right with probability ${ps}$, otherwise the same distance to the left. The moves are independent. Find the mean $\\mu$ and the standard deviation $\\sigma$ of its position after ${n}$ moves. Write the pair $(\\mu,\\ \\sigma)$.",
             pair(M_, S2), [(pair(mu, s), "other-value", ("Эдгээр нь баруун тийш хийсэн нүүдлийн тооны дундаж ба стандарт хазайлт.", "These are the mean and standard deviation of the number of moves to the right.")), (pair(M_, s), "one-case", ("Нэг нүүдлийн чиглэл өөрчлөгдөхөд байрлал $2$ нэгжээр өөрчлөгдөнө.", "When one move changes direction, the position changes by $2$ units.")), (pair(M_, V_), "variance-as-sd"), (pair(M_, 4 * s), "other-value", ("$2$-оор үржүүлэхэд стандарт хазайлт $2$ дахин ихэснэ, $4$ дахин ихсэх нь дисперс.", "Multiplying by $2$ makes the standard deviation $2$ times as large. The variance becomes $4$ times as large."))],
             (f"Баруун тийш хийсэн нүүдлийн тоо $X \\sim B({n},\\ {ps})$: дундаж нь ${rat(mu)}$, стандарт хазайлт нь ${rat(s)}$. Байрлал нь $X - ({n} - X) = 2X - {n}$. Иймд $\\mu = 2 \\cdot {rat(mu)} - {n} = {rat(M_)}$, $\\sigma = 2 \\cdot {rat(s)} = {rat(S2)}$.", f"The number of moves to the right is $X \\sim B({n},\\ {ps})$, with mean ${rat(mu)}$ and standard deviation ${rat(s)}$. The position is $X - ({n} - X) = 2X - {n}$. So $\\mu = 2 \\cdot {rat(mu)} - {n} = {rat(M_)}$ and $\\sigma = 2 \\cdot {rat(s)} = {rat(S2)}$."),
             ("Баруун тийш хийсэн нүүдлийн тоог $X$ гээд байрлалыг $X$-ээр илэрхийлээрэй.", "Let $X$ be the number of moves to the right, and write the position in terms of $X$."), [f"Eq(2*{n}*{_s(ps)}-{n}, {rat(M_)})", f"Eq(2*sqrt({n}*{_s(ps)}*(1-{_s(ps)})), {rat(S2)})"])


@E_.kind("figure", 2, [(20,), (16,), (24,)])
def _(n):
    top = n // 4
    assert all(moments(pmf(n, Q(k, 10)))[1] <= top for k in range(11)) and moments(pmf(n, Q(1, 2)))[1] == top
    figs = tuple(plane(x=(0, 1), y=(0, top + 1), paths=curve(lambda t: n * t * (1 - t), (0, 1), (0, top + 1)), data=True, xStep=0.1, yStep=1, xLabel="p", yLabel=("Дисперс", "Variance")[k]) for k in (0, 1))
    return P("$X \\sim B(n,\\ p)$. Зурагт $n$ тогтмол байхад $X$-ийн дисперс $p$-ээс хэрхэн хамаарахыг үзүүлэв. $n$-ийг олоорой.", "$X \\sim B(n,\\ p)$. The graph shows how the variance of $X$ depends on $p$ when $n$ is fixed. Find $n$.",
             N(n), [(N(top), "other-value", ("Энэ нь дисперсийн хамгийн их утга. Түүнийг $n$-ээр илэрхийлнэ.", "That is the greatest value of the variance. Write it in terms of $n$.")), (N(2 * top), "other-value", ("$p = 0.5$ үед $p(1-p)$ нь $\\frac{1}{4}$, $\\frac{1}{2}$ биш.", "At $p = 0.5$ the value of $p(1-p)$ is $\\frac{1}{4}$, not $\\frac{1}{2}$.")), (N(top ** 2), "variance-as-sd", ("Энд квадрат зэрэгт дэвшүүлэх шаардлагагүй. График аль хэдийн дисперсийг үзүүлж байна.", "There is nothing to square here. The graph already shows the variance.")), (N(n + 4), "other-value", ("Графикийн оройн утгыг дахин уншаарай.", "Read the height of the top point again."))],
             (f"$p = 0.5$ үед дисперс хамгийн их, ${top}$. $n \\cdot 0.5 \\cdot 0.5 = {top}$ тул $n = {n}$.", f"The variance is greatest at $p = 0.5$, where it is ${top}$. $n \\cdot 0.5 \\cdot 0.5 = {top}$, so $n = {n}$."),
             ("Графикийн орой ямар $p$ дээр байна вэ? Тэнд $np(1-p)$-г бичээрэй.", "At what $p$ is the top of the graph? Write $np(1-p)$ there."), [f"Eq(Rational({n},4), {top})"], fig=figs)


@E_.kind("multi-step", 3, [((50, "0.2"), (50, "0.6")), ((20, "0.5"), (100, "0.1")), ((40, "0.5"), (50, "0.2"))])
def _(a, b):
    da, db = pmf(*a), pmf(*b)
    (m1, v1), (m2, v2) = moments(da), moments(db)
    conv = [Fr(0)] * (len(da) + len(db) - 1)
    fa_, fb_ = [fr(x) for x in da], [fr(x) for x in db]
    for i, x in enumerate(fa_):
        for j, y in enumerate(fb_):
            conv[i + j] += x * y
    mu, var = m1 + m2, v1 + v2
    assert moments([back(x) for x in conv]) == (mu, var)
    n = a[0] + b[0]
    pool = mu * (1 - mu / n)
    T = [tab(i, (("Тоглогч", "Player"), ("Шидэлт", "Throws"), ("Орох магадлал", "Probability")), [(("Ану", "Anu"), N(a[0]), N(a[1])), (("Дорж", "Dorj"), N(b[0]), N(b[1]))]) for i in (0, 1)]
    T[1] = T[1].replace("Probability", "Probability of going in")
    return P(f"Хоёр тоглогчийн бүх шидэлт хараат бус. $T$ нь хоёрын орсон шидэлтийн нийт тоо. $T$-ийн математик дундаж ба дисперсийг (дундаж, дисперс) хосоор бичээрэй.{T[0]}", f"All the throws of two players are independent. $T$ is the total number of throws that go in. Write the mean and the variance of $T$ as a pair (mean, variance).{T[1]}",
             pair(mu, var), [(pair(mu, pool), "other-value", (f"Энд бүх ${n}$ шидэлтэд ижил дундаж магадлал авчээ. $T$ бином тархалттай биш.", f"This uses one average probability for all ${n}$ throws. $T$ is not binomial.")), (pair(mu, abs(v1 - v2)), "other-value", ("Дисперсүүдийг хасахгүй, нэмнэ.", "Variances are added, not subtracted.")), (pair(m1, v1), "one-case", ("Зөвхөн Анугийн шидэлтийг тооцжээ.", "Only Anu's throws were counted.")), (pair(m2, v2), "one-case", ("Зөвхөн Доржийн шидэлтийг тооцжээ.", "Only Dorj's throws were counted."))],
             (f"Ану: $\\mu = {rat(m1)}$, дисперс ${rat(v1)}$. Дорж: $\\mu = {rat(m2)}$, дисперс ${rat(v2)}$. Хараат бус тул нэмнэ: ${rat(m1)} + {rat(m2)} = {rat(mu)}$, ${rat(v1)} + {rat(v2)} = {rat(var)}$.", f"Anu: $\\mu = {rat(m1)}$, variance ${rat(v1)}$. Dorj: $\\mu = {rat(m2)}$, variance ${rat(v2)}$. They are independent, so add: ${rat(m1)} + {rat(m2)} = {rat(mu)}$, ${rat(v1)} + {rat(v2)} = {rat(var)}$."),
             ("Тоглогч бүрийн орсон шидэлтийн тоо тусдаа бином тархалттай.", "The number for each player has its own binomial distribution."), [f"Eq({a[0]}*{_s(a[1])}+{b[0]}*{_s(b[1])}, {rat(mu)})", f"Eq({a[0]}*{_s(a[1])}*(1-{_s(a[1])})+{b[0]}*{_s(b[1])}*(1-{_s(b[1])}), {rat(var)})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Хэлбэр ба ердийн бус үр дүн", "Shape and unusual results"),
          ("Үр дүнг дундажтай нь, стандарт хазайлттай нь харьцуулж дүгнэнэ.", "Judge a result against the mean and the standard deviation."),
          ("Тархалтын хэлбэрийг унших, үр дүн ердийн хүрээнд багтах эсэхийг шийдэх.", "Read the shape of a distribution and decide whether a result is usual."),
          ("Ердийн хүрээ нь $\\mu - 2\\sigma$-аас $\\mu + 2\\sigma$ хүртэл. Түүнээс гадуур гарсан үр дүнг ердийн бус гэнэ.", "The usual range goes from $\\mu - 2\\sigma$ to $\\mu + 2\\sigma$. A result outside it is called unusual."))


@F_.kind("figure", 2, [(10, {0: 5, 1: 15, 2: 20, 3: 25, 4: 15, 5: 10, 6: 10}), (5, {0: 10, 1: 25, 2: 30, 3: 25, 4: 10, 5: 0}), (4, {0: 0, 1: 5, 2: 25, 3: 35, 4: 35})])
def _(n, c):
    t, s = sum(c.values()), sum(k * x for k, x in c.items())
    mean = Q(s, t)
    p = mean / n
    assert t == 100 and max(c) <= n and mean.q == 1
    mode = max(c, key=c.get)
    terms = " + ".join(f"{k} \\cdot {x}" for k, x in c.items() if k and x)
    return P(f"$X \\sim B({n},\\ p)$. Компьютер туршилтыг $100$ удаа давтав. Зурагт $X$-ийн утга бүр хэдэн удаа гарсныг үзүүлэв. Эдгээр үр дүнгийн дунджийг $np$-тэй тэнцүүлж, $p$-г олоорой.{DC[0]}", f"$X \\sim B({n},\\ p)$. A computer repeated the experiment $100$ times. The graph shows how often each value of $X$ came up. Set the mean of these results equal to $np$ and find $p$.{DC[1]}",
             D_(p), [(D_(1 - p), "swapped"), (D_(mean), "other-value", ("Энэ нь үр дүнгийн дундаж. Түүнийг $n$-д хуваана.", "That is the mean of the results. Divide it by $n$.")), (D_(Q(max(c.values()), 100)), "other-value", ("Энэ нь хамгийн өндөр баганын харьцангуй давтамж.", "That is the relative frequency of the tallest bar.")), (D_(mean / 10 if n != 10 else mean / 5), "other-value", ("Дунджийг буруу тоонд хуваажээ. Нэг туршилтын $n$-ийг авна.", "The mean was divided by the wrong number. Use $n$.")), (D_(Q(1, 2)), "other-value", ("Амжилт ба бүтэлгүйтэл ижил боломжтой гэж өгөөгүй.", "It is not given that success and failure are equally likely."))],
             (f"Дундаж нь ${s} \\div 100 = {rat(mean)}$, учир нь ${terms} = {s}$. ${n}p = {rat(mean)}$ тул $p = {dec(p)}$.", f"The mean is ${s} \\div 100 = {rat(mean)}$, because ${terms} = {s}$. ${n}p = {rat(mean)}$, so $p = {dec(p)}$."),
             ("Багана бүрийн өндрийг амжилтын тоогоор үржүүлж нэмээрэй.", "Multiply the height of each bar by its number of successes and add."), [eq("(" + "+".join(f"{k}*{x}" for k, x in c.items()) + f")/Integer(100)/{n}", p)],
             fig=distbars(c, xl=("Амжилтын тоо", "Number of successes"), yl=("Давтамж", "Frequency"), step=5))


@F_.kind("compare", 2, [([(100, "0.9"), (40, "0.5"), (60, "0.2")],), ([(50, "0.2"), (30, "0.5"), (80, "0.1")],), ([(20, "0.5"), (40, "0.95"), (16, "0.25")],)])
def _(rows):
    var = {L: moments(pmf(*r))[1] for L, r in zip("ABC", rows)}
    ch = lambda key: "$" + " < ".join(sorted("ABC", key=key)) + "$"
    ans = ch(var.get)
    g = dict(zip("ABC", rows))
    T = [tab(i, (("Тархалт", "Distribution"), "$n$", "$p$"), [(N(L), N(r[0]), N(r[1])) for L, r in g.items()]) for i in (0, 1)]
    calc = ", ".join(f"${L}$: ${r[0]} \\cdot {r[1]} \\cdot {dec(1 - Q(r[1]))} = {dec(var[L])}$" for L, r in g.items())
    return P(f"Гурван бином тархалтыг хүснэгтэд өгөв. Үсгүүдийг стандарт хазайлтын өсөх дарааллаар $<$ тэмдэгтэй бичээрэй.{T[0]}", f"The table gives three binomial distributions. Write the letters in increasing order of standard deviation, with $<$ signs.{T[1]}",
             ans, [(ch(lambda L: g[L][0] * Q(g[L][1])), "wrong-order", ("Энэ нь дунджийн дараалал.", "That is the order of the means.")), (ch(lambda L: -var[L]), "wrong-order", ("Дараалал эсрэгээрээ байна.", "The order is the other way round.")), (ch(lambda L: g[L][0]), "wrong-order", ("Энэ нь туршилтын тооны дараалал.", "That is the order of the numbers of trials.")), (ch(lambda L: Q(g[L][1])), "wrong-order", ("Энэ нь $p$-гийн дараалал.", "That is the order of the values of $p$.")), *(("$" + " < ".join(x) + "$", "wrong-order") for x in ("ABC", "BAC", "CAB"))],
             (f"Дисперсүүд нь {calc}. Дисперс их бол стандарт хазайлт ч их: {ans}.", f"The variances are {calc}. The greater the variance, the greater the standard deviation: {ans}."),
             ("Язгуур гаргах шаардлагагүй. Дисперсийг харьцуулахад хангалттай.", "There is no need for square roots. Comparing the variances is enough."), [f"{_s(x)} < {_s(y)}" for x, y in zip(sorted(var.values()), sorted(var.values())[1:])])


@F_.kind("direct", 2, [([(100, "0.5", 62), (100, "0.2", 27), (64, "0.5", 22), (400, "0.1", 50)],), ([(25, "0.2", 10), (100, "0.1", 3), (400, "0.5", 215), (48, "0.25", 20)],), ([(36, "0.5", 25), (100, "0.8", 70), (64, "0.5", 37), (100, "0.9", 92)],)])
def _(rows):
    R = []
    for n, ps, x in rows:
        mu, var = moments(pmf(n, ps))
        assert mu == n * Q(ps) and var == mu * (1 - Q(ps))
        R.append((mu, root(var), x))
    out = [bool(abs(x - mu) > 2 * s) for mu, s, x in R]
    v = sum(out)
    one_, big_ = sum(bool(abs(x - mu) > s) for mu, s, x in R), sum(bool(abs(x - mu) > 2 * s * s) for mu, s, x in R)
    up = sum(bool(x > mu + 2 * s) for mu, s, x in R)
    assert len({v, one_, big_, up}) == 4
    T = [tab(i, (("Туршилт", "Experiment"), "$n$", "$p$", ("Амжилтын тоо", "Successes")), [(N(L), N(n), N(ps), N(x)) for L, (n, ps, x) in zip("ABCD", rows)]) for i in (0, 1)]
    rng = ", ".join(f"${L}$: $({rat(mu - 2 * s)},\\ {rat(mu + 2 * s)})$" for L, (mu, s, x) in zip("ABCD", R))
    bad = ", ".join(N(L) for L, o in zip("ABCD", out) if o)
    return P(f"Дөрвөн бином туршилтын үр дүнг хүснэгтэд өгөв. Амжилтын тоо $\\mu - 2\\sigma$-аас бага эсвэл $\\mu + 2\\sigma$-аас их бол үр дүнг ердийн бус гэнэ. Хэдэн туршилтын үр дүн ердийн бус вэ?{T[0]}", f"The table gives the results of four binomial experiments. A result is called unusual if the number of successes is less than $\\mu - 2\\sigma$ or greater than $\\mu + 2\\sigma$. How many of the experiments have an unusual result?{T[1]}",
             N(v), [(N(one_), "one-case", ("Нэг стандарт хазайлт авчээ. Хоёр талдаа $2\\sigma$ авна.", "Only one standard deviation was taken. Take $2\\sigma$ on each side.")), (N(big_), "variance-as-sd"), (N(up), "one-case", ("Дунджаас хэт бага үр дүн ч ердийн бус байж болно.", "A result far below the mean can be unusual as well."))],
             (f"Ердийн хүрээнүүдийн доод ба дээд зах: {rng}. Хүрээнээс гадуур гарсан нь {bad}, нийт ${v}$.", f"The lower and upper ends of the usual ranges: {rng}. The results outside are {bad}, so ${v}$ in all."),
             ("Мөр бүрд дундаж, дараа нь дисперс, дараа нь түүний язгуурыг олоорой.", "For each row find the mean, then the variance, then its square root."), [(f"Abs({x}-{rat(mu)}) > 2*sqrt({n}*{_s(ps)}*(1-{_s(ps)}))" if o else f"Abs({x}-{rat(mu)}) <= 2*sqrt({n}*{_s(ps)}*(1-{_s(ps)}))") for (n, ps, x), (mu, s, _x), o in zip(rows, R, out)])


@F_.kind("reverse", 3, [(60,), (75,), (55,)])
def _(pc):
    e = Q(pc - 50, 100)
    n = 1 / e ** 2
    assert n.q == 1
    mu, var = moments(pmf(int(n), Q(1, 2)))
    s = root(var)
    assert n * Q(pc, 100) == mu + 2 * s and (mu + 2 * s).q == 1
    z = dec(e)
    return P(f"Шударга зоосыг $n$ удаа шидэхэд сүлдтэй тал шидэлтийн яг ${pc}\\%$-д буув. Энэ үр дүн ердийн хүрээний яг дээд зах болох $\\mu + 2\\sigma$ дээр тусав. $n$-ийг олоорой.", f"A fair coin is tossed $n$ times, and heads comes up in exactly ${pc}\\%$ of the tosses. This result is exactly at the upper end of the usual range, $\\mu + 2\\sigma$. Find $n$.",
             m(n), [(m(1 / e), "other-value", ("Энэ нь $\\sqrt{n}$. Квадрат зэрэгт дэвшүүлнэ.", "That is $\\sqrt{n}$. Square it.")), (m(n / 4), "one-case", ("Энд $2\\sigma$-ийн оронд $\\sigma$ авчээ.", "This takes $\\sigma$ in place of $2\\sigma$.")), (m(mu), "other-value", ("Энэ нь сүлдтэй тал буух удаагийн тооны математик дундаж.", "That is the expected number of heads.")), (m(mu + 2 * s), "other-value", ("Энэ нь сүлдтэй тал буусан тоо.", "That is the number of heads."))],
             (f"$\\mu = 0.5n$, $\\sigma = 0.5\\sqrt{{n}}$. ${dec(Q(pc, 100))}n = 0.5n + \\sqrt{{n}}$, эндээс ${z}n = \\sqrt{{n}}$, $\\sqrt{{n}} = {rat(1 / e)}$, $n = {rat(n)}$.", f"$\\mu = 0.5n$, $\\sigma = 0.5\\sqrt{{n}}$. ${dec(Q(pc, 100))}n = 0.5n + \\sqrt{{n}}$, so ${z}n = \\sqrt{{n}}$, $\\sqrt{{n}} = {rat(1 / e)}$, $n = {rat(n)}$."),
             ("Дундаж, стандарт хазайлт, сүлдтэй талын тоог бүгдийг нь $n$-ээр бичээрэй.", "Write the mean, the standard deviation and the number of heads all in terms of $n$."), [f"Eq({_s(Q(pc, 100))}*{rat(n)}, {rat(n)}/2+2*sqrt(Rational({rat(n)},4)))"])


@F_.kind("figure", 3, [(8,), (10,), (6,)])
def _(n):
    tot = 2 ** n
    tail = lambda k: sum(sum(s) >= k for s in product((0, 1), repeat=n))
    k = min(j for j in range(n + 1) if Q(tail(j), tot) < Q(1, 20))
    a, b = tail(k), tail(k - 1)
    assert a == sum(comb(n, j) for j in range(k, n + 1)) and Q(b, tot) > Q(1, 20)
    lim = dec(Q(tot, 20))
    return P(f"Тэмүүлэн зоосны буух талыг урьдчилан мэддэг гэв. Түүнийг ${n}$ шидэлтээр шалгана. Таамаглаж байгаа бол шидэлт бүрд $\\frac{{1}}{{2}}$ магадлалтай зөв хэлнэ. Таамаглагч дор хаяж $k$ удаа зөв хэлэх магадлал $5\\%$-иас бага байх хамгийн бага $k$-г олоорой. Зурагт Паскалийн гурвалжны ${n}$ дугаар мөрийг өгөв, $2^{{{n}}} = {tot}$.", f"Temuulen says that he can tell in advance how a coin will land. He is tested on ${n}$ tosses. If he is only guessing, he is right with probability $\\frac{{1}}{{2}}$ each time. Find the least $k$ for which the probability that a guesser is right at least $k$ times is less than $5\\%$. The figure shows row ${n}$ of Pascal's triangle, and $2^{{{n}}} = {tot}$.",
             N(k), [(N(k - 1), "off-by-one", (f"Дор хаяж ${k - 1}$ удаа зөв хэлэх ${b}$ дараалал бий. $\\frac{{{b}}}{{{tot}}}$ нь $5\\%$-иас их.", f"There are ${b}$ orders with at least ${k - 1}$ right. $\\frac{{{b}}}{{{tot}}}$ is more than $5\\%$.")), (N(n // 2 + 1), "other-value", ("Талаас нь арай олон зөв хэлэх нь таамаглагчид элбэг тохиолдоно.", "A guesser is right a little more than half of the time quite often.")), (N(k + 1), "off-by-one", (f"Үүнээс бага $k$ ч хангалттай.", "A smaller $k$ is enough.")) if k < n else (N(n + 1), "other-value", (f"${n}$ шидэлтэд ийм олон зөв хэлэх боломжгүй.", f"So many right answers are impossible in ${n}$ tosses.")), (N(n // 2), "other-value", ("Энэ нь таамаглагчийн математик дундаж.", "That is the expected number for a guesser."))],
             (f"$5\\%$ нь ${tot}$ дарааллын ${lim}$. Дор хаяж ${k}$ удаа зөв: ${a}$ дараалал, хангалттай цөөн. Дор хаяж ${k - 1}$ удаа зөв: ${b}$ дараалал, хэт олон. $k = {k}$.", f"$5\\%$ of the ${tot}$ orders is ${lim}$. At least ${k}$ right: ${a}$ {'order' if a == 1 else 'orders'}, few enough. At least ${k - 1}$ right: ${b}$ orders, too many. $k = {k}$."),
             ("Мөрийн тоонуудыг баруун захаас нь нэг нэгээр нь нэмээрэй.", "Add the numbers of the row one by one from the right-hand end."), [f"Rational({'+'.join(f'binomial({n},{j})' for j in range(k, n + 1))},{tot}) < Rational(1,20)".replace("Rational(binomial", "(binomial", 1).replace(f",{tot})", f")/Integer({tot})", 1), f"({'+'.join(f'binomial({n},{j})' for j in range(k - 1, n + 1))})/Integer({tot}) > Rational(1,20)"], fig=pascal(n, first=n, height=60))


@F_.kind("figure", 2, [(5, [2, 10, 18, 16, 14, 4], (">=", 4), 2), (4, [4, 10, 8, 7, 3], ("<=", 1), 1), (4, [6, 22, 22, 24, 6], (">=", 3), 2)])
def _(n, c, e, st):
    t = sum(c)
    ks = vals(*e, n)
    ex, ob = t * Q(sum(comb(n, k) for k in ks), 2 ** n), sum(c[k] for k in ks)
    assert ex.q == 1 and ex == t * Q(sum(sum(s) in ks for s in product((0, 1), repeat=n)), 2 ** n) and ob > ex
    v = ob - ex
    w = ph(*e)
    cs = sum(comb(n, k) for k in ks)
    return P(f"${t}$ сурагч тус бүр шударга зоосыг ${n}$ удаа шидэж, сүлдтэй тал буусан тоогоо хэлэв. Үр дүнг зурагт үзүүлэв. Сүлдтэй тал {w[0]} удаа буусан сурагчийн тоо бином загвараар бодсон математик дунджаас хэдээр их вэ?", f"Each of ${t}$ pupils tossed a fair coin ${n}$ times and counted the heads. The graph shows the results. By how many is the number of pupils with {w[1]} {'head' if e[1] == 1 else 'heads'} greater than the number expected from the binomial model?",
             m(v), [(N(ob), "other-value", ("Энэ нь бодитоор гарсан тоо. Загварынхыг хасна.", "That is the observed number. Subtract the number from the model.")), (m(ex), "other-value", ("Энэ нь загвараас хүлээгдэх тоо. Түүнийг бодит тооноос хасна.", "That is the number expected from the model. Subtract it from the observed number.")), (m(ob + ex), "other-value", ("Хоёр тоог нэмжээ. Зөрүүг нь асуусан.", "The two numbers were added. The difference is asked for.")), (N(abs(c[ks[-1]] - c[ks[0]])), "one-case", ("Энд хоёр баганыг хооронд нь харьцуулжээ.", "This compares two bars with each other."))],
             (f"${2 ** n}$ дарааллын ${cs}$ нь тохирно, иймд загвараар ${t} \\cdot \\frac{{{cs}}}{{{2 ** n}}} = {rat(ex)}$ сурагч. Зураг дээр ${' + '.join(str(c[k]) for k in ks)} = {ob}$. Зөрүү ${ob} - {rat(ex)} = {rat(v)}$.", f"${cs}$ of the ${2 ** n}$ orders fit, so the model gives ${t} \\cdot \\frac{{{cs}}}{{{2 ** n}}} = {rat(ex)}$ pupils. The graph shows ${' + '.join(str(c[k]) for k in ks)} = {ob}$. The difference is ${ob} - {rat(ex)} = {rat(v)}$."),
             ("Нэг сурагчид ийм үр дүн гарах магадлалыг олоод сурагчдын тоогоор үржүүлээрэй.", "Find the probability of such a result for one pupil and multiply it by the number of pupils."), [f"Eq({ob}-{t}*({'+'.join(f'binomial({n},{k})' for k in ks)})/Integer({2 ** n}), {rat(v)})"],
             fig=distbars(dict(enumerate(c)), xl=("Сүлдтэй тал", "Heads"), yl=("Сурагчийн тоо", "Pupils"), step=st))


@F_.kind("figure", 2, [
    (("Зоосыг $20$ удаа шидэхэд сүлдтэй тал $15$ удаа буув.", "A coin was tossed $20$ times and heads came up $15$ times."), ("шударга зоосны", "for a fair coin"), {5: 1, 7: 3, 8: 5, 9: 6, 10: 8, 11: 6, 12: 5, 13: 3, 14: 1, 15: 1, 16: 1}, 15, True),
    (("Нэг хайрцаг $10$ чийдэнгийн $4$ нь гэмтэлтэй байв.", "In one box of $10$ lamps, $4$ were faulty."), ("чийдэн бүр $0.2$ магадлалтай гэмтэлтэй гэж үзсэн", "for boxes in which each lamp is faulty with probability $0.2$"), {0: 2, 1: 7, 2: 8, 3: 4, 4: 3, 5: 1}, 4, True),
    (("Тоглогч $12$ шидэлтийн $7$-г нь оруулав.", "A player got $7$ of $12$ throws in."), ("шидэлт бүр $0.75$ магадлалтай ордог гэж үзсэн", "for a player whose throws go in with probability $0.75$"), {6: 1, 7: 2, 8: 4, 9: 5, 10: 4, 11: 3, 12: 1}, 7, False)])
def _(st, mod, c, x, up):
    t = sum(c.values())
    k = sum(v for a, v in c.items() if (a >= x if up else a <= x))
    raw = [a for a, v in c.items() for _ in range(v)]
    assert k == len([a for a in raw if (a >= x if up else a <= x)]) and len(raw) == t
    v = Q(100 * k, t)
    s = Q(100 * (k - c[x]), t)
    o = Q(100 * sum(z for a, z in c.items() if (a <= x if up else a >= x)), t)
    pc = lambda z: f"${dec(z)}\\%$"
    e = (f"${x}$ буюу түүнээс {'их' if up else 'бага'}", f"${x}$ or {'more' if up else 'less'}")
    return P(f"{st[0]} Үүнийг шалгахаар компьютерээр {mod[0]} загварыг ${t}$ удаа давтав. Зургийн цэг бүр нэг давталтын үр дүн. Давталтын хэдэн хувьд {e[0]} тоо гарсан бэ?", f"{st[1]} To judge this, a computer repeated the experiment ${t}$ times {mod[1]}. Each point in the figure is the result of one repeat. In what percent of the repeats was the result {e[1]}?",
             pc(v), [(pc(Q(100 * c[x], t)), "one-case", (f"Зөвхөн яг ${x}$ гарсан давталтыг тоолжээ.", f"Only the repeats with exactly ${x}$ were counted.")), (pc(s) if s else pc(3 * v), "off-by-one", (f"${x}$ өөрөө бас орно.", f"The value ${x}$ itself is included too.") if s else ("Цэгүүдийг дахин тоолоорой.", "Count the points again.")), (N(k), "other-value", ("Энэ нь давталтын тоо. Хувь болгоно.", "That is the number of repeats. Turn it into a percent.")), (pc(o), "opposite", ("Нөгөө талын цэгүүдийг тоолжээ.", "The points on the other side were counted.")), (pc(100 - v), "opposite")],
             (f"Ийм цэг ${k}$ бий, нийт ${t}$. $\\frac{{{k}}}{{{t}}} = {dec(v)}\\%$.", f"There are ${k}$ such points out of ${t}$. $\\frac{{{k}}}{{{t}}} = {dec(v)}\\%$."),
             (f"${x}$-ийн багана дахь цэгүүд ч орно.".replace(f"${x}$-ийн", W(x, "gen")), f"The points above ${x}$ count too."), [f"Eq(Rational(100*{k},{t}), {_s(v)})"],
             fig=dotplot(c, ("Үр дүн", "Result"), ("Давталтын тоо", "Repeats")))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолтын алдааг олж, зөв хариуг бичнэ.", "Find the mistake in the working and write the correct answer."),
         ("Бином бодлогын түгээмэл алдааг таньж засах.", "Recognise and correct the usual mistakes in binomial problems."),
         ("Нөхцөл, дарааллын тоо, захын утга, язгуур: эдгээрийг ээлжлэн шалгана.", "Check in turn: the conditions, the number of orders, the end values, the square root."))


@G.kind("find-the-mistake", 1, [(4, "0.2", 1), (5, "0.1", 2), (3, "0.3", 2)])
def _(n, ps, k):
    p = Q(ps)
    o, v = p ** k * (1 - p) ** (n - k), bi(n, k, p)
    assert v == seqs(n, p, lambda s: sum(s) == k)
    return P(f"Имэйл бүр бусдаасаа хамаарахгүйгээр ${ps}$ магадлалтай спам. ${n}$ имэйлийн яг ${k}$ нь спам байх магадлалыг Марал ${one(p, k, n, dec)} = {dec(o)}$ гэж олов. Алдааг засаж, зөв магадлалыг аравтын бутархайгаар бичээрэй.", f"Each email is spam with probability ${ps}$, independently of the others. Maral found the probability that exactly ${k}$ of ${n}$ emails {'is' if k == 1 else 'are'} spam as ${one(p, k, n, dec)} = {dec(o)}$. Correct the mistake and write the probability as a decimal.",
             D_(v), [(D_(o), "has-kept", ("Марал зөвхөн нэг дарааллыг тооцсон. Энэ алдаа хэвээр байна.", "Maral took only one order. The mistake is still there.")), (D_(k * o) if k > 1 else D_((n - k) * o), "other-value", (f"Дарааллын тоо нь $C_{n}^{k}$.", f"The number of orders is $C_{n}^{k}$.")), (D_(bi(n, n - k, p)), "swapped"), (D_(1 - v), "opposite")],
             (f"Марал нэг дарааллын магадлалыг олсон. Тийм дараалал $C_{n}^{k} = {comb(n, k)}$ бий: ${comb(n, k)} \\cdot {dec(o)} = {dec(v)}$.", f"Maral found the probability of one order. There are $C_{n}^{k} = {comb(n, k)}$ such orders: ${comb(n, k)} \\cdot {dec(o)} = {dec(v)}$."),
             ("Спам имэйлүүд заавал эхэнд байх албагүй.", "The spam emails need not come first."), [eq(bs(n, k, p), v)])


@G.kind("find-the-mistake", 1, [(3, "0.2"), (4, "0.1"), (3, "0.4")])
def _(n, ps):
    p = Q(ps)
    v, w = 1 - (1 - p) ** n, 1 - p ** n
    assert v == seqs(n, p, any)
    return P(f"Автобус өдөр бүр ${ps}$ магадлалтай хоцорно, өдрүүд хараат бус. ${n}$ өдрийн дор хаяж нэгэнд нь хоцрох магадлалыг Дорж $1 - {ps}^{n} = {dec(w)}$ гэж бодов. Алдааг засаж, зөв магадлалыг аравтын бутархайгаар бичээрэй.", f"A bus is late with probability ${ps}$ each day, and the days are independent. Dorj found the probability of being late on at least one of ${n}$ days as $1 - {ps}^{n} = {dec(w)}$. Correct the mistake and write the probability as a decimal.",
             D_(v), [(D_(w), "has-kept", ("Энэ нь дор хаяж нэг өдөр цагтаа ирэх магадлал.", "That is the probability of being on time on at least one day.")), (D_((1 - p) ** n), "opposite", ("Энэ нь нэг ч өдөр хоцрохгүй байх магадлал. Гүйцээлтийг нь авна.", "That is the probability of never being late. Take its complement.")), (D_(n * p), "other-value", ("Өдрүүдийн магадлалыг зүгээр нэмж болохгүй. Автобус хэд хэдэн өдөр хоцорч болно.", "The probabilities of the days cannot simply be added. The bus can be late on more than one day.")), (D_(p ** n), "one-case", ("Энэ нь бүх өдөр хоцрох магадлал.", "That is the probability of being late every day."))],
             (f"«Дор хаяж нэг өдөр»-ийн гүйцээлт нь «нэг ч өдөр хоцрохгүй»: ${dec(1 - p)}^{n} = {dec((1 - p) ** n)}$. $1 - {dec((1 - p) ** n)} = {dec(v)}$.", f"The complement of “at least one day” is “no day”: ${dec(1 - p)}^{n} = {dec((1 - p) ** n)}$. $1 - {dec((1 - p) ** n)} = {dec(v)}$."),
             (f"${ps}^{n}$ нь ямар үзэгдлийн магадлал вэ?", f"What event has the probability ${ps}^{n}$?"), [eq(f"1-(1-{_s(p)})**{n}", v)])


@G.kind("find-the-mistake", 2, [(100, "0.5"), (48, "0.25"), (400, "0.2")])
def _(n, ps):
    mu, var = moments(pmf(n, ps))
    s = root(var)
    v, w = mu + 2 * s, mu + 2 * var
    return P(f"$X \\sim B({n},\\ {ps})$. Билгүүн $np(1-p) = {rat(var)}$ тоог стандарт хазайлт гэж үзээд, ердийн хүрээний дээд зах $\\mu + 2\\sigma$-г ${rat(mu)} + 2 \\cdot {rat(var)} = {rat(w)}$ гэж олов. Алдааг засаж, зөв дээд захыг бичээрэй.", f"$X \\sim B({n},\\ {ps})$. Bilguun took $np(1-p) = {rat(var)}$ for the standard deviation and found the upper end of the usual range, $\\mu + 2\\sigma$, as ${rat(mu)} + 2 \\cdot {rat(var)} = {rat(w)}$. Correct the mistake and write the correct upper end.",
             m(v), [(m(w), "has-kept"), (m(mu + s), "one-case", ("Хоёр стандарт хазайлт нэмнэ. Нэгийг л нэмжээ.", "Two standard deviations are added. Here only one was.")), (m(mu - 2 * s), "swapped", ("Энэ нь доод зах.", "That is the lower end.")), (m(mu + var), "variance-as-sd")],
             (f"${rat(var)}$ нь дисперс. $\\sigma = \\sqrt{{{rat(var)}}} = {rat(s)}$, дээд зах ${rat(mu)} + 2 \\cdot {rat(s)} = {rat(v)}$.", f"${rat(var)}$ is the variance. $\\sigma = \\sqrt{{{rat(var)}}} = {rat(s)}$, and the upper end is ${rat(mu)} + 2 \\cdot {rat(s)} = {rat(v)}$."),
             ("$np(1-p)$ нь юуны томьёо вэ?", "What is $np(1-p)$ the formula for?"), [f"Eq({n}*{_s(ps)}+2*sqrt({n}*{_s(ps)}*(1-{_s(ps)})), {rat(v)})"])


@G.kind("find-the-mistake", 2, [(4,), (6,), (8,)])
def _(n):
    h = n // 2
    v = bi(n, h, Q(1, 2))
    assert v == seqs(n, Q(1, 2), lambda s: sum(s) == h)
    return P(f"Зоосыг $2$ удаа шидэхэд сүлдтэй тал яг $1$ удаа буух магадлал $\\frac{{1}}{{2}}$. Сараа эндээс «${n}$ удаа шидэхэд яг ${h}$ удаа буух магадлал ч $\\frac{{1}}{{2}}$» гэж дүгнэв. Алдааг засаж, зөв магадлалыг хураасан энгийн бутархайгаар бичээрэй.", f"When a coin is tossed $2$ times, the probability of exactly $1$ head is $\\frac{{1}}{{2}}$. Saraa concludes: “In ${n}$ tosses the probability of exactly ${h}$ heads is also $\\frac{{1}}{{2}}$.” Correct the mistake and write the probability as a fraction in lowest terms.",
             m(v), [(m(Q(1, 2)), "has-kept"), (m(Q(1, 2 ** n)), "one-order"), (m(Q(1, 2) ** h), "other-value", (f"Энэ нь ${h}$ удаа дараалан сүлдтэй тал буух магадлал.", f"That is the probability of ${h}$ heads in a row in ${h}$ tosses.")), (m(Q(1, n + 1)), "other-value", (f"Сүлдтэй талын тоо $0$-ээс ${n}$ хүртэл байж болох ч эдгээр нь ижил боломжтой биш.", f"The number of heads can be anything from $0$ to ${n}$, but these are not equally likely."))],
             (f"${2 ** n}$ дарааллын $C_{n}^{h} = {comb(n, h)}$ нь тохирно: $\\frac{{{comb(n, h)}}}{{{2 ** n}}} = {rat(v)}$. Шидэлт олшрох тусам яг тал нь буух магадлал багасна.", f"$C_{n}^{h} = {comb(n, h)}$ of the ${2 ** n}$ orders fit: $\\frac{{{comb(n, h)}}}{{{2 ** n}}} = {rat(v)}$. The more tosses, the smaller the probability of an exact half."),
             ("Нийт хэдэн дараалал бий, тэдгээрийн хэд нь тохирох вэ?", "How many orders are there in all, and how many of them fit?"), [eq(f"binomial({n},{h})/Integer(2)**{n}", v)])


@G.kind("find-the-mistake", 3, [(10, 4, 3, 2), (6, 3, 3, 1), (8, 2, 2, 1)])
def _(M_, r, n, k):
    from itertools import combinations
    v = Q(comb(r, k) * comb(M_ - r, n - k), comb(M_, n))
    assert v == Q(sum(sum(x < r for x in s) == k for s in combinations(range(M_), n)), comb(M_, n))
    p = Q(r, M_)
    w = bi(n, k, p)
    assert w != v
    a, b, t = comb(r, k), comb(M_ - r, n - k), comb(M_, n)
    return P(f"Уутанд ${M_}$ бөмбөлөг бий, ${r}$ нь улаан. ${n}$ бөмбөлгийг буцааж хийлгүй авна. Яг ${k}$ улаан гарах магадлалыг Ану ${comb(n, k)} \\cdot {one(p, k, n)} = {rat(w)}$ гэж бодов. Алдааг засаж, зөв магадлалыг хураасан энгийн бутархайгаар бичээрэй.", f"A bag has ${M_}$ balls, and ${r}$ of them are red. ${n}$ balls are taken without replacement. Anu found the probability of exactly ${k}$ red as ${comb(n, k)} \\cdot {one(p, k, n)} = {rat(w)}$. Correct the mistake and write the probability as a fraction in lowest terms.",
             m(v), ws((w, "has-kept", ("Ану бином томьёо хэрэглэсэн. Буцааж хийхгүй тул авалтууд хамааралтай.", "Anu used the binomial formula. Without replacement the draws depend on each other.")), (Q(a, t), "one-case", ("Улаан биш бөмбөлгүүдийг авах аргыг орхижээ.", "The ways to take the balls that are not red were left out.")), (1 - v, "opposite"), (v / comb(n, k), "one-order"), (Q(k, n), "other-value", ("Энэ нь авсан бөмбөлгийн дундах улааны хувь.", "That is only the share of reds among the balls taken."))),
             (f"Буцааж хийхгүй бол $p$ өөрчлөгдөх тул бином биш. Хэсэглэлээр: $C_{{{r}}}^{{{k}}} \\cdot C_{{{M_ - r}}}^{{{n - k}}} = {a * b}$, нийт $C_{{{M_}}}^{{{n}}} = {t}$. $\\frac{{{a * b}}}{{{t}}} = {rat(v)}$.", f"Without replacement $p$ changes, so this is not binomial. With combinations: $C_{{{r}}}^{{{k}}} \\cdot C_{{{M_ - r}}}^{{{n - k}}} = {a * b}$, out of $C_{{{M_}}}^{{{n}}} = {t}$. $\\frac{{{a * b}}}{{{t}}} = {rat(v)}$."),
             ("Эхний бөмбөлгийг авсны дараа улаан гарах магадлал хэвээр үлдэх үү?", "After the first ball is taken, does the probability of red stay the same?"), [eq(f"binomial({r},{k})*binomial({M_ - r},{n - k})/binomial({M_},{n})", v)])


@G.kind("find-the-mistake", 2, [("0.4", (">", 2), (2, 3, 4)), ("0.5", ("<", 3), (0, 1, 2, 3)), ("0.2", ("<=", 1), (0,))])
def _(ps, e, used):
    d = pmf(4, ps)
    ks = vals(*e, 4)
    v, w = sum(d[k] for k in ks), sum(d[k] for k in used)
    assert v == seqs(4, ps, lambda s: sum(s) in ks)
    T = table(["$k$", *(N(k) for k in range(5))], [["$P(X = k)$", *(D_(x) for x in d)]])
    t = ph(*e)
    miss = [k for k in range(5) if (k in ks) != (k in used)][0]
    ad = " + ".join(dec(d[k]) for k in used)
    wk = f"{ad} = {dec(w)}" if len(used) > 1 else dec(w)
    r = (f"$X = {miss}$ утгыг {'илүү оруулжээ' if miss in used else 'орхижээ'}.", f"The value $X = {miss}$ {'does not belong' if miss in used else 'was left out'}.")
    return P(f"$X$ нь $4$ туршилт дахь амжилтын тоо. Амжилт {t[0]} байх магадлалыг Бат ${wk}$ гэж бичжээ. Алдааг засаж, зөв магадлалыг аравтын бутархайгаар бичээрэй.{T}", f"$X$ is the number of successes in $4$ trials. Bat gave the probability of {t[1]} {'success' if e[1] == 1 else 'successes'} as ${wk}$. Correct the mistake and write the probability as a decimal.{T}",
             D_(v), ws((w, "has-kept"), (1 - v, "opposite"), (1 - w, "opposite", ("Батын алдаа хэвээр, дээрээс нь гүйцээлтийг авчээ.", "Bat's mistake is still there, and the complement was taken as well.")), (d[e[1]], "one-case", (f"Энэ нь яг ${e[1]}$ амжилттай байх магадлал.", f"That is the probability of exactly ${e[1]}$ {'success' if e[1] == 1 else 'successes'}.")), f=D_),
             (f"{r[0]} Зөв нь ${' + '.join(dec(d[k]) for k in ks)} = {dec(v)}$.", f"{r[1]} The correct sum is ${' + '.join(dec(d[k]) for k in ks)} = {dec(v)}$."),
             (f"«{t[0].capitalize()}» гэдэгт $X$-ийн аль утгууд орохыг жагсаагаарай.", f"List the values of $X$ that belong to “{t[1]}”."), [eq("+".join(bs(4, k, ps) for k in ks), v)])


@G.kind("explain", 3, [
    (("$X \\sim B(n,\\ p)$-ийн математик дундаж нь $X$-ийн авч чадах утга байна.", "The mean of $X \\sim B(n,\\ p)$ is a value that $X$ can take."), 1,
     ("$n = 4$, $p = \\frac{1}{2}$ бол дундаж $2$, энэ нь $X$-ийн утга. $n = 3$, $p = \\frac{1}{2}$ бол дундаж $1.5$, ийм утга байхгүй.", "For $n = 4$, $p = \\frac{1}{2}$ the mean is $2$, which is a value of $X$. For $n = 3$, $p = \\frac{1}{2}$ the mean is $1.5$, which is not."),
     ("$np$ заавал бүхэл тоо байх уу?", "Must $np$ be a whole number?"), lambda n, p: (n * p).q == 1, ["Eq(4*Rational(1,2), 2)", "Eq(3*Rational(1,2), Rational(3,2))"]),
    (("$X \\sim B(n,\\ p)$, $0 < p < 1$ бол дисперс нь дунджаасаа бага байна.", "If $X \\sim B(n,\\ p)$ and $0 < p < 1$, the variance is less than the mean."), 0,
     ("Дисперс $np(1-p)$ нь $np$ дунджийг $1$-ээс бага $1 - p$ тоогоор үржүүлсэнтэй тэнцүү.", "The variance $np(1-p)$ is the mean $np$ multiplied by $1 - p$, a number less than $1$."),
     ("$np(1-p)$ ба $np$ хоёр юугаар ялгаатай вэ?", "How do $np(1-p)$ and $np$ differ?"), lambda n, p: n * p * (1 - p) < n * p, ["10*Rational(9,10)*Rational(1,10) < 10*Rational(9,10)"]),
    (("$X \\sim B(n,\\ p)$, $0 < p < \\frac{1}{2}$ бол $P(X = 0) = P(X = n)$ байна.", "If $X \\sim B(n,\\ p)$ and $0 < p < \\frac{1}{2}$, then $P(X = 0) = P(X = n)$."), 2,
     ("$P(X = 0) = (1-p)^n$, $P(X = n) = p^n$. $1 - p > p$ тул эхнийх нь үргэлж их.", "$P(X = 0) = (1-p)^n$ and $P(X = n) = p^n$. As $1 - p > p$, the first is always greater."),
     ("Хоёр магадлалыг $p$, $n$-ээр бичээд харьцуулаарай.", "Write both probabilities in terms of $p$ and $n$, and compare."), lambda n, p: p < Q(1, 2) and (1 - p) ** n == p ** n, ["(1-Rational(1,3))**5 > Rational(1,3)**5"])])
def _(st, k, why, hint, test, ck):
    seen = {bool(test(n, Q(a, 10))) for n in range(1, 9) for a in range(1, 10)}
    assert seen == ({True}, {True, False}, {False})[k]
    a, w = words(k)
    return P(f"«{st[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"“{st[1]}” How often is this true? Write one of the answers “always”, “sometimes”, “never”.", a, w, why, hint, ck)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Эхлээд юуг амжилт гэж тоолохоо тогтооно.", "First decide what counts as a success."),
         ("Бином магадлалыг хэсэглэл, нөхцөлт магадлал, тэгшитгэлтэй хослуулах.", "Combine binomial probabilities with counting, conditional probability and equations."),
         ("Амжилт, $n$, $p$-г бичээд, тохирох дарааллуудыг тоолно. Хэд хэдэн тохиолдолтой бол магадлалуудыг нэмнэ.", "Write down the success, $n$ and $p$, and count the orders that fit. If there are several cases, add their probabilities."))


@H.kind("multi-step", 2, [
    (("гурван зоос зэрэг", "three coins at once"), ("гурвуулаа ижил талаараа буувал", "if all three land the same way"), lambda: [len(set(s)) == 1 for s in product("HT", repeat=3)], 4, 1),
    (("хоёр шоо зэрэг", "two dice at once"), ("хоёр шоо ижил тоогоор буувал", "if the two dice show the same number"), lambda: [a == b for a, b in product(range(6), repeat=2)], 3, 1),
    (("гурван зоос зэрэг", "three coins at once"), ("яг хоёр нь сүлдтэй талаараа буувал", "if exactly two of them show heads"), lambda: [s.count("H") == 2 for s in product("HT", repeat=3)], 2, 1)])
def _(act, win, sp, n, k):
    sp = sp()
    g, t = sum(sp), len(sp)
    p = Q(g, t)
    v = bi(n, k, p)
    assert v == Q(sum(sum(s) == k for s in product(sp, repeat=n)), t ** n)
    return P(f"Тоглоомын үе бүрд {act[0]} шиднэ. {win[0][0].upper() + win[0][1:]} тоглогч оноо авна. ${n}$ үед яг ${k}$ удаа оноо авах магадлал хэд вэ?{FR[0]}", f"In each round of a game a player throws {act[1]} and gets a point {win[1]}. What is the probability of getting exactly ${k}$ point in ${n}$ rounds?{FR[1]}",
             m(v), ws((p, "other-value", ("Энэ нь нэг үед оноо авах магадлал.", "That is the probability of a point in one round.")), (v / comb(n, k), "one-order"), (bi(n, n - k, p) if 2 * k != n else None, "swapped"), (1 - (1 - p) ** n, "other-value", ("Энэ нь дор хаяж нэг удаа оноо авах магадлал.", "That is the probability of at least one point.")), (p ** n, "other-value", ("Энэ нь үе бүрд оноо авах магадлал.", "That is the probability of a point in every round."))),
             (f"Нэг үед ${t}$ үр дүнгийн ${g}$ нь тохирно: $p = {rat(p)}$. ${comb(n, k)} \\cdot {one(p, k, n)} = {rat(v)}$.", f"In one round ${g}$ of the ${t}$ outcomes fit: $p = {rat(p)}$. ${comb(n, k)} \\cdot {one(p, k, n)} = {rat(v)}$."),
             ("Нэг үеийг нэг туршилт гэж үзээд, түүний $p$-г эхлээд олоорой.", "Treat one round as one trial, and find its $p$ first."), [eq(f"binomial({n},{k})*Rational({g},{t})**{k}*(1-Rational({g},{t}))**{n - k}", v)])


@H.kind("explain", 2, [(5, 2, "0.3"), (8, 3, "0.6"), (6, 5, "0.9")])
def _(n, k, ps):
    v = seqs(n, ps, lambda s: s[0] and sum(s) == k) / seqs(n, ps, lambda s: sum(s) == k)
    assert v == Q(k, n)
    return P(f"Тоглогчийн шидэлт бүр ${ps}$ магадлалтай орно. {IND[0]} ${n}$ шидэлтийн яг ${k}$ нь орсон нь мэдэгдэв. Эхний шидэлт орсон байх магадлал хэд вэ?{FR[0]}", f"Each throw of a player goes in with probability ${ps}$. {IND[1]} It is known that exactly ${k}$ of ${n}$ throws went in. What is the probability that the first throw went in?{FR[1]}",
             m(v), [(m(Q(ps)), "other-value", ("Энэ нь юу ч мэдэгдээгүй үеийн магадлал. Одоо орсон шидэлтийн тоо мэдэгдсэн.", "That is the probability when nothing is known. Now the number of throws that went in is known.")), (m(1 - v), "opposite", ("Энэ нь эхний шидэлт алдсан байх магадлал.", "That is the probability that the first throw missed.")), (m(Q(1, n)), "one-case", (f"Эхний байр ${k}$ орсон шидэлтийн аль нэгнийх нь байж болно.", f"The first place can belong to any of the ${k}$ throws that went in.")), (m(Q(1, comb(n, k))), "one-order"), (m(Q(k - 1, n - 1)), "other-value", ("Энэ нь эхнийх нь орсныг мэдсэн үед хоёр дахь нь орсон байх магадлал.", "That is the probability for the second throw when the first is known to have gone in."))],
             (f"${k}$ нь орсон $C_{n}^{k} = {comb(n, k)}$ дараалал бүгд ижил магадлалтай. Эхнийх нь орсон дараалал $C_{{{n - 1}}}^{{{k - 1}}} = {comb(n - 1, k - 1)}$. $\\frac{{{comb(n - 1, k - 1)}}}{{{comb(n, k)}}} = {rat(v)}$, ${ps}$-аас хамаарахгүй.".replace(f"${ps}$-аас хамаарахгүй", f"энд ${ps}$ нөлөөлөхгүй"), f"The $C_{n}^{k} = {comb(n, k)}$ orders with ${k}$ in are all equally likely. In $C_{{{n - 1}}}^{{{k - 1}}} = {comb(n - 1, k - 1)}$ of them the first throw is in. $\\frac{{{comb(n - 1, k - 1)}}}{{{comb(n, k)}}} = {rat(v)}$, and ${ps}$ plays no part."),
             (f"${k}$ нь орсон дараалал бүрийн магадлал ижил үү?", f"Do all the orders with ${k}$ throws in have the same probability?"), [eq(f"binomial({n - 1},{k - 1})/binomial({n},{k})", v)])


@H.kind("reverse", 3, [(2, 4), (3, 2), (3, 3)])
def _(a, r):
    n = r * a + a - 1
    sol = [x for x in range(a, 60) if comb(x, a) == r * comb(x, a - 1)]
    assert sol == [n]
    return P(f"Шударга зоосыг $n$ удаа шидэв, $n \\ge {a}$. Сүлдтэй тал яг ${a}$ удаа буух магадлал яг ${a - 1}$ удаа буух магадлалаас ${r}$ дахин их. $n$-ийг олоорой.", f"A fair coin is tossed $n$ times, and $n \\ge {a}$. The probability of exactly ${a}$ heads is ${r}$ times the probability of exactly ${a - 1}$ {'head' if a == 2 else 'heads'}. Find $n$.",
             N(n), [(N(r * a), "other-value", (f"$n - {a - 1}$ гэсэн үржигдэхүүнийг $n$ гэж авчээ.", f"The factor $n - {a - 1}$ was taken as $n$.")), (N(n + 1), "off-by-one", ("Хялбарчилсан тэгшитгэлээ дахин бодоорой.", "Solve the simplified equation again.")), (N(n - 1), "off-by-one", ("Хялбарчилсан тэгшитгэлээ дахин бодоорой.", "Solve the simplified equation again.")), (N(r + a - 1), "other-value", (f"${a}$-д хуваасныг мартжээ.", f"The division by ${a}$ was forgotten."))],
             (f"Дараалал бүр ижил магадлалтай тул $C_n^{a} = {r} C_n^{a - 1}$. Хялбарчилбал $\\frac{{n - {a - 1}}}{{{a}}} = {r}$, эндээс $n = {n}$.", f"All orders are equally likely, so $C_n^{a} = {r} C_n^{a - 1}$. This simplifies to $\\frac{{n - {a - 1}}}{{{a}}} = {r}$, so $n = {n}$."),
             ("Хоёр магадлал ижил $2^n$ хуваарьтай. Хэсэглэлүүдийг л харьцуулаарай.", "Both probabilities have the same denominator $2^n$. Compare only the combinations."), [f"Eq(binomial({n},{a}), {r}*binomial({n},{a - 1}))"])


@H.kind("modelling", 3, [(Q(2, 3), 3, 4), (Q(1, 2), 3, 5), (Q(1, 3), 3, 4)])
def _(p, w, n):
    v = comb(n - 1, w - 1) * p ** w * (1 - p) ** (n - w)
    assert v == seqs(n, p, lambda s: sum(s) == w and s[-1])
    return P(f"$A$, $B$ хоёр баг эхлээд ${w}$ тоглолтод хожсон нь ялах хүртэл тоглоно. Тоглолт бүрд $A$ баг ${rat(p)}$ магадлалтай хожно, тэнцээ байхгүй, тоглолтууд хараат бус. $A$ баг яг ${n}$ дэх тоглолтын дараа ялах магадлал хэд вэ?{FR[0]}", f"Teams $A$ and $B$ play until one of them has won ${w}$ games and takes the match. Team $A$ wins each game with probability ${rat(p)}$, there are no draws, and the games are independent. What is the probability that team $A$ takes the match with game number ${n}$?{FR[1]}",
             m(v), ws((comb(n, w) * p ** w * (1 - p) ** (n - w), "other-value", (f"Энд сүүлийн тоглолтод $B$ хожсон дарааллыг бас тоолжээ. Тэгвэл $A$ өмнө нь ялсан байна.", "This also counts orders in which $B$ wins the last game. Then $A$ would have taken the match earlier.")), (p ** w * (1 - p) ** (n - w), "one-order"), (p ** w, "other-value", (f"Энэ нь $A$ эхний ${w}$ тоглолтод дараалан хожих магадлал.", f"That is the probability that $A$ wins the first ${w}$ games in a row.")), (comb(n - 1, w - 1) * p ** (w - 1) * (1 - p) ** (n - w), "one-case", ("Сүүлийн тоглолтод хожих магадлалаар үржүүлээгүй байна.", "The probability of winning the last game is missing."))),
             (f"Сүүлийн тоглолтод $A$ хожно. Эхний ${n - 1}$ тоглолтын яг ${w - 1}$-д нь хожсон байна: $C_{n - 1}^{w - 1} = {comb(n - 1, w - 1)}$ дараалал. ${comb(n - 1, w - 1)} \\cdot {one(p, w, n)} = {rat(v)}$.".replace(f"${w - 1}$-д нь", f"{W(w - 1, 'dat')} нь"), f"$A$ wins the last game. Of the first ${n - 1}$ games it wins exactly ${w - 1}$: $C_{n - 1}^{w - 1} = {comb(n - 1, w - 1)}$ orders. ${comb(n - 1, w - 1)} \\cdot {one(p, w, n)} = {rat(v)}$."),
             ("Сүүлийн тоглолтод хэн хожих ёстой вэ?", "Who must win the last game?"), [eq(f"binomial({n - 1},{w - 1})*{_s(p)}**{w}*(1-{_s(p)})**{n - w}", v)])


@H.kind("multi-step", 3, [((2, Q(1, 2)), (2, Q(1, 3))), ((2, Q(1, 2)), (3, Q(1, 2))), ((2, Q(1, 3)), (1, Q(1, 2)))])
def _(a, b):
    da, db = pmf(*a), pmf(*b)
    L = [(k, x * y) for k, (x, y) in enumerate(zip(da, db))]
    v = sum(x for _, x in L)
    assert v == sum(seqs(a[0], a[1], lambda s, k=k: sum(s) == k) * seqs(b[0], b[1], lambda s, k=k: sum(s) == k) for k in range(4))
    T = [tab(i, (("Харваач", "Archer"), ("Сумны тоо", "Arrows"), ("Онох магадлал", "Probability of a hit")), [(("Бат", "Bat"), N(a[0]), m(a[1])), (("Номин", "Nomin"), N(b[0]), m(b[1]))]) for i in (0, 1)]
    calc = " + ".join(f"{rat(da[k])} \\cdot {rat(db[k])}" for k, _ in L)
    return P(f"Бат, Номин хоёрын бүх харвалт хараат бус. Хоёулаа ижил тооны сум онох магадлал хэд вэ? Хоёулаа нэг ч онохгүй бол бас ижил гэж үзнэ.{FR[0]}{T[0]}", f"All the shots of Bat and Nomin are independent. What is the probability that they get the same number of hits? No hits for either also counts as the same number.{FR[1]}{T[1]}",
             m(v), ws((v - L[0][1], "one-case", ("Хоёулаа $0$ онох тохиолдлыг орхижээ.", "The case of $0$ hits for both was left out.")), (L[0][1], "one-case", ("Энэ нь зөвхөн хоёулаа $0$ онох тохиолдол.", "That is only the case of $0$ hits for both.")), (1 - v, "opposite"), (sum(comb(a[0], k) and x / comb(a[0], k) / comb(b[0], k) for k, x in L), "one-order", ("Яг $1$ удаа онох нь хэд хэдэн дараалалтай байдгийг тооцоогүй.", "It was not taken into account that $1$ hit can come in several orders."))),
             (f"$0$, $1$, $\\ldots$ онох тохиолдол бүрд хоёрын магадлалыг үржүүлж нэмнэ: ${calc} = {rat(v)}$.", f"For $0$, $1$, $\\ldots$ hits multiply the two probabilities and add: ${calc} = {rat(v)}$."),
             ("Хүн бүрийн оносон сумны тооны тархалтыг тусад нь бичээрэй.", "Write the distribution of the number of hits for each person."), [eq("+".join(f"({bs(a[0], k, a[1])})*({bs(b[0], k, b[1])})" for k, _ in L), v)])


@H.kind("compare", 3, [(Q(2, 3),), (Q(3, 5),), (Q(3, 4),)])
def _(p):
    b = seqs(3, p, lambda s: sum(s) >= 2)
    v = b - p
    two, three = bi(3, 2, p), p ** 3
    assert b == two + three and v > 0
    return P(f"Ширээний теннисний нэг үед Ану Доржийг ${rat(p)}$ магадлалтай хожно. Үеүд хараат бус, тэнцээ байхгүй. Ялагчийг тодруулах хоёр журам бий: $1$ үе тоглох, эсвэл $3$ үе бүгдийг тоглож, дор хаяж $2$ үед хожсон нь ялах. $3$ үетэй журмаар Ану ялах магадлал $1$ үетэй журмынхаас хэдээр их вэ?{FR[0]}", f"In table tennis Anu beats Dorj in one game with probability ${rat(p)}$. The games are independent, and there are no draws. There are two rules for finding the winner: play $1$ game, or play all $3$ games, and whoever wins at least $2$ of them is the winner. By how much is the probability that Anu is the winner greater under the $3$-game rule than under the $1$-game rule?{FR[1]}",
             m(v), ws((b, "other-value", ("Энэ нь $3$ үетэй журмаар ялах магадлал. $1$ үетэй журмынхыг хасна.", "That is the probability under the $3$-game rule. Subtract the one for the $1$-game rule.")), (1 - b, "opposite", ("Энэ нь $3$ үетэй журмаар Дорж ялах магадлал.", "That is the probability that Dorj wins under the $3$-game rule.")), (two, "one-case", ("Энэ нь яг $2$ үед хожих магадлал. $3$ үед бүгдэд нь хожих тохиолдлыг нэмээд, $1$ үетэй журмынхыг хасна.", "That is the probability of winning exactly $2$ games. Add the case of all $3$, then subtract the $1$-game rule.")), (p, "other-value", ("Энэ нь $1$ үетэй журмаар ялах магадлал.", "That is the probability under the $1$-game rule."))),
             (f"$3$ үетэй журам: яг $2$ үед хожих нь $3 \\cdot {one(p, 2, 3)} = {rat(two)}$, гурвууланд нь хожих нь ${pw(rat(p), 3)} = {rat(three)}$, нийлбэр нь ${rat(b)}$. Зөрүү ${rat(b)} - {rat(p)} = {rat(v)}$.", f"The $3$-game rule: exactly $2$ wins has probability $3 \\cdot {one(p, 2, 3)} = {rat(two)}$, and $3$ wins ${pw(rat(p), 3)} = {rat(three)}$, together ${rat(b)}$. The difference is ${rat(b)} - {rat(p)} = {rat(v)}$."),
             ("$3$ үед хожсон тоо нь бином тархалттай. Аль утгууд нь ялалт өгөх вэ?", "The number of wins in $3$ games is binomial. What values of it make Anu the winner?"), [eq(f"({bs(3, 2, p)})+({bs(3, 3, p)})-{_s(p)}", v)])


@H.kind("figure", 3, [(3, 1, 4, 4, (-4, 6)), (2, 1, 5, 4, (-5, 6)), (1, 2, 6, 0, (-6, 6))])
def _(u, d, n, t, ax):
    hs = [h for h in range(n + 1) if u * h - d * (n - h) == t]
    h = hs[0]
    v = Q(comb(n, h), 2 ** n)
    assert len(hs) == 1 and v == seqs(n, Q(1, 2), lambda s: sum(u if x else -d for x in s) == t)
    pts = [("S", 0), ("T", t)] if t else [("S", 0)]
    goal = (f"$T$ цэг дээр", "at $T$") if t else ("$S$ цэг дээрээ буцаж ирсэн", "back at $S$")
    return P(f"Чулуу зургийн $S$ цэг дээр байна. Шударга зоос шидэж, сүлдтэй тал буувал чулууг ${u}$ нэгж баруун тийш, тоотой тал буувал ${d}$ нэгж зүүн тийш нүүлгэнэ. ${n}$ шидэлтийн дараа чулуу {goal[0]} байх магадлал хэд вэ?{FR[0]}", f"A stone is at $S$ in the figure. A fair coin is tossed. For heads the stone moves ${u}$ {'unit' if u == 1 else 'units'} to the right, for tails ${d}$ {'unit' if d == 1 else 'units'} to the left. What is the probability that the stone is {goal[1]} after ${n}$ tosses?{FR[1]}",
             m(v), ws((Q(1, 2 ** n), "one-order"), (Q(1, n + 1), "other-value", (f"Сүлдтэй талын ${n + 1}$ боломжит тоо ижил магадлалтай биш.", f"The ${n + 1}$ possible numbers of heads are not equally likely.")), (Q(comb(n, h + 1), 2 ** n), "off-by-one", (f"Сүлдтэй тал ${h + 1}$ удаа буувал чулуу өөр цэг дээр очно.", f"With ${h + 1}$ heads the stone ends at another point.")), (1 - v, "opposite"), (Q(h, n), "other-value", ("Энэ нь хэрэгтэй сүлдтэй талын хувь, магадлал биш.", "That is the share of heads that is needed, not a probability.")), (Q(1, 2), "other-value", ("Энэ нь нэг шидэлтийн магадлал.", "That is the probability in one toss."))),
             (f"Сүлдтэй тал $h$ удаа буувал ${'' if u == 1 else u}h - {'' if d == 1 else d}({n} - h) = {t}$, эндээс $h = {h}$. ${2 ** n}$ дарааллын $C_{n}^{h} = {comb(n, h)}$ нь тохирно: ${rat(v)}$.", f"With $h$ heads, ${'' if u == 1 else u}h - {'' if d == 1 else d}({n} - h) = {t}$, so $h = {h}$. $C_{n}^{h} = {comb(n, h)}$ of the ${2 ** n}$ orders fit: ${rat(v)}$."),
             ("Сүлдтэй тал хэдэн удаа буух ёстойг тэгшитгэлээр олоорой.", "Use an equation to find how many heads are needed."), [f"Eq({u}*{h}-{d}*({n}-{h}), {t})", eq(f"binomial({n},{h})/Integer(2)**{n}", v)], fig=nline(*ax, 1, pts))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг нэгтгэнэ.", "Bring several ideas together."),
         ("Бином тархалтын тухай хэцүү бодлогыг өөрөө төлөвлөж бодох.", "Plan and solve hard problems about the binomial distribution."),
         ("Тохиолдлуудыг бүрэн жагсаагаад, тэгш хэм эсвэл харьцаа ашиглаж ажлаа цөөлнө.", "List all the cases, then use symmetry or ratios to save work."))


@Z.kind("multi-step", 3, [(3, Q(1, 3)), (4, Q(1, 3)), (3, Q(1, 4))])
def _(n, p):
    v = seqs(n, p, lambda s: sum(s) % 2 == 0)
    d = pmf(n, p)
    ks = range(0, n + 1, 2)
    assert v == sum(d[k] for k in ks) == (1 + (1 - 2 * p) ** n) / 2
    calc = " + ".join(rat(d[k]) for k in ks)
    return P(f"Гэрэл унтраастай байна. Минут бүрд унтраалгыг ${rat(p)}$ магадлалтай нэг удаа дарна, бусад үед дарахгүй. Дарах бүрд асаалттай гэрэл унтарч, унтраастай гэрэл асна. Минутууд хараат бус. ${n}$ минутын дараа гэрэл унтраастай байх магадлал хэд вэ?{FR[0]}", f"A light is off. In each minute its switch is pressed once with probability ${rat(p)}$, otherwise it is not pressed. Each press changes the light from off to on or from on to off. The minutes are independent. What is the probability that the light is off after ${n}$ minutes?{FR[1]}",
             m(v), ws((d[0], "one-case", ("Энэ нь нэг ч удаа дарагдахгүй байх магадлал. Хоёр удаа дарагдвал ч гэрэл унтарна.", "That is the probability of no press at all. After two presses the light is off as well.")), (1 - v, "opposite", ("Энэ нь гэрэл асаалттай байх магадлал.", "That is the probability that the light is on.")), (Q(1, 2), "other-value", ("Асаалттай, унтраастай байх нь энд ижил магадлалтай биш.", "On and off are not equally likely here.")), (v - d[0], "one-case", ("Нэг ч удаа дарагдахгүй байх тохиолдлыг орхижээ.", "The case of no press was left out."))),
             (f"Даралтын тоо $X \\sim B({n},\\ {rat(p)})$. Гэрэл унтраастай байхын тулд $X$ тэгш: {', '.join(f'$X = {k}$' for k in ks)}. ${calc} = {rat(v)}$.", f"The number of presses is $X \\sim B({n},\\ {rat(p)})$. The light is off when $X$ is even: {', '.join(f'$X = {k}$' for k in ks)}. ${calc} = {rat(v)}$."),
             ("Унтраалга хэдэн удаа дарагдвал гэрэл унтраастай үлдэх вэ?", "For what numbers of presses is the light off at the end?"), [eq("+".join(f"({bs(n, k, p)})" for k in ks), v)])


@Z.kind("compare", 3, [(8, "0.2"), (12, "0.3"), (13, "0.8")])
def _(n, ps):
    d, p = pmf(n, ps), Q(ps)
    k = max(range(n + 1), key=lambda j: d[j])
    assert d.count(d[k]) == 1
    rt = lambda j: Q(n - j + 1, j) * p / (1 - p)
    assert all((d[j] / d[j - 1]) == rt(j) for j in range(1, n + 1))
    mu = n * p
    near = int(mu + Q(1, 2))
    assert near != k
    a, b = rt(k), rt(k + 1)
    assert a > 1 > b
    return P(f"$X \\sim B({n},\\ {ps})$. $X$-ийн хамгийн их магадлалтай утгыг олоорой.", f"$X \\sim B({n},\\ {ps})$. Find the most probable value of $X$.",
             N(k), [(N(near), "other-value", (f"Дундаж ${dec(mu)}$-г бүхэл тоо болгон тоймлоход энэ гарна. Хөрш магадлалуудыг харьцуулж шалгаарай.", f"This comes from rounding the mean ${dec(mu)}$. Compare neighbouring probabilities to check.")), (D_(mu), "other-value", ("Энэ нь дундаж. $X$ зөвхөн бүхэл утга авна.", "That is the mean. $X$ takes only whole values.")), (N(k + 2 if near < k else k - 1), "off-by-one", ("Хөрш хоёр магадлалын харьцааг дахин бодоорой.", "Work out the ratio of neighbouring probabilities again.")), (N(n), "other-value", ("Энэ нь бүх туршилт амжилттай болох тохиолдол.", "That is the case in which every trial succeeds."))],
             (f"$\\frac{{P(X = k)}}{{P(X = k-1)}} = \\frac{{{n} - k + 1}}{{k}} \\cdot \\frac{{{ps}}}{{{dec(1 - p)}}}$. $k = {k}$ үед энэ нь ${rat(a)} > 1$, $k = {k + 1}$ үед ${rat(b)} < 1$. Магадлал $X = {k}$ хүртэл өсөөд дараа нь буурна.", f"$\\frac{{P(X = k)}}{{P(X = k-1)}} = \\frac{{{n} - k + 1}}{{k}} \\cdot \\frac{{{ps}}}{{{dec(1 - p)}}}$. For $k = {k}$ this is ${rat(a)} > 1$, and for $k = {k + 1}$ it is ${rat(b)} < 1$. The probabilities grow up to $X = {k}$ and then fall."),
             ("$P(X = k)$ нь өмнөх $P(X = k-1)$-ээс их байх нөхцөлийг олоорой.", "Find when $P(X = k)$ is greater than the one before it, $P(X = k-1)$."), [f"{bs(n, k, p)} > {bs(n, k - 1, p)}", f"{bs(n, k, p)} > {bs(n, k + 1, p)}"])


@Z.kind("explain", 3, [(2,), (3,), (4,)])
def _(n):
    e = Q(sum(comb(n, k) ** 2 for k in range(n + 1)), 4 ** n)
    v = (1 - e) / 2
    S_ = list(product((0, 1), repeat=n))
    assert v == Q(sum(sum(a) > sum(b) for a in S_ for b in S_), 4 ** n)
    sq = " + ".join(f"{comb(n, k)}^2" for k in range(n + 1))
    return P(f"Ану, Бат хоёр тус бүр шударга зоосыг ${n}$ удаа шидэв. Анугийн зоос Батынхаас олон удаа сүлдтэй талаараа буух магадлал хэд вэ?{FR[0]}", f"Anu and Bat each toss a fair coin ${n}$ times. What is the probability that Anu gets more heads than Bat?{FR[1]}",
             m(v), ws((Q(1, 2), "other-value", ("Хоёр зоос сүлдтэй талаараа ижил удаа бууж болохыг тооцоогүй.", "It was forgotten that they can have the same number of heads.")), (e, "other-value", ("Энэ нь хоёр зоос сүлдтэй талаараа ижил удаа буух магадлал.", "That is the probability that they have the same number of heads.")), (1 - e, "other-value", ("Энд Бат илүү байх тохиолдол бас орсон. Хоёрт хуваана.", "This also has the cases in which Bat has more. Divide by two.")), (Q(1, 3), "other-value", ("Илүү, тэнцүү, дутуу гэсэн гурван тохиолдол ижил магадлалтай биш.", "The three cases more, equal and fewer are not equally likely."))),
             (f"Тэнцүү байх магадлал $\\frac{{{sq}}}{{{4 ** n}}} = {rat(e)}$. Ану илүү, Бат илүү байх нь ижил магадлалтай: $\\left(1 - {rat(e)}\\right) \\div 2 = {rat(v)}$.", f"They are equal with probability $\\frac{{{sq}}}{{{4 ** n}}} = {rat(e)}$. Anu having more and Bat having more are equally likely: $\\left(1 - {rat(e)}\\right) \\div 2 = {rat(v)}$."),
             ("Эхлээд тэнцүү байх магадлалыг олоорой. Үлдсэн хэсэг нь яаж хуваагдах вэ?", "First find the probability that they are equal. How is the rest shared?"), [eq(f"(1-({'+'.join(f'binomial({n},{k})**2' for k in range(n + 1))})/Integer(4)**{n})/2", v)])


@Z.kind("figure", 3, [("0.1",), ("0.2",), ("0.3",)])
def _(ps):
    p = Q(ps)
    q = 1 - p
    v = q ** 2 + 2 * p * q * q ** 2
    assert v == seqs(4, p, lambda s: not any(s[:2]) or (sum(s[:2]) == 1 and not any(s[2:])))
    yes, no = ("авна", "accept"), ("буцаана", "reject")
    f = tree([("?", ("0 гэмтэл", "0 faulty"), [(None, yes)]), ("?", ("1 гэмтэл", "1 faulty"), [("?", yes), ("?", no)]), ("?", ("2 гэмтэл", "2 faulty"), [(None, no)])])
    return P(f"Их багцын эд анги бүр ${ps}$ магадлалтай гэмтэлтэй, эд ангиуд хараат бус. Шалгагч $2$ эд анги үзнэ. Гэмтэлгүй бол багцыг авна, хоёулаа гэмтэлтэй бол буцаана. Яг $1$ нь гэмтэлтэй бол дахин $2$ эд анги үзэж, тэр хоёр гэмтэлгүй бол л авна. Багцыг авах магадлал хэд вэ? Зургийн схемийг ашиглаж болно.{DC[0]}", f"Each part of a large batch is faulty with probability ${ps}$, independently of the others. An inspector checks $2$ parts. If neither is faulty, the batch is accepted. If both are faulty, it is rejected. If exactly $1$ is faulty, $2$ more parts are checked, and the batch is accepted only if both of these are good. What is the probability that the batch is accepted? You may use the tree in the figure.{DC[1]}",
             D_(v), ws((q ** 2, "one-case", ("Энэ нь шууд авах магадлал. Хоёр дахь шалгалтаар ч авч болно.", "That is the probability of accepting at once. The batch can also be accepted after the second check.")), (q ** 2 + p * q * q ** 2, "one-order", ("Эхний хоёрын яг нэг нь гэмтэлтэй байх $2$ дараалал бий.", "There are $2$ orders in which exactly one of the first two is faulty.")), (q ** 2 + 2 * p * q, "one-case", ("Хоёр дахь шалгалтад тэнцэх магадлалаар үржүүлээгүй байна.", "The probability of passing the second check is missing.")), (1 - v, "opposite"), (q ** 4 + 4 * p * q ** 3, "other-value", (f"Энэ нь $4$ эд анги нэг дор үзээд хамгийн ихдээ $1$ гэмтэл зөвшөөрөх журмынх.", "That belongs to another rule: check $4$ parts at once and allow at most $1$ faulty one.")), f=D_),
             (f"Шууд авах: ${dec(q)}^2 = {dec(q ** 2)}$. Яг $1$ гэмтэлтэй байх: $2 \\cdot {ps} \\cdot {dec(q)} = {dec(2 * p * q)}$, дараа нь тэнцэх магадлал ${dec(q ** 2)}$. ${dec(q ** 2)} + {dec(2 * p * q)} \\cdot {dec(q ** 2)} = {dec(v)}$.", f"Accepted at once: ${dec(q)}^2 = {dec(q ** 2)}$. Exactly $1$ faulty: $2 \\cdot {ps} \\cdot {dec(q)} = {dec(2 * p * q)}$, and then the second check is passed with probability ${dec(q ** 2)}$. ${dec(q ** 2)} + {dec(2 * p * q)} \\cdot {dec(q ** 2)} = {dec(v)}$."),
             ("Багцыг авах хоёр зам бий. Тус бүрийн магадлалыг олоод нэмээрэй.", "There are two paths to acceptance. Find the probability of each and add."), [eq(f"(1-{_s(p)})**2+2*{_s(p)}*(1-{_s(p)})**3", v)], fig=f)


PARTS = [A, B, C, D, E_, F_, G, H, Z]
