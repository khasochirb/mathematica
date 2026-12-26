# -*- coding: utf-8 -*-
"""Probability and Statistics · Random variables and expected value.

Skill: turn the outcomes of an experiment into a number, write its
distribution, find and use its expected value, variance and standard
deviation, combine variables, and read the distribution function F.
What goes wrong: values taken as equally likely, values averaged without
their probabilities, the expected value read as a promise, the fee of a game
forgotten or counted twice, deviations not squared, a shift allowed to change
the spread, F(x) read as P(X = x), an end point lost in F(b) - F(a).
Can do it: builds a distribution from a story, works back from a mean to a
missing number, prices a game or an insurance, splits a sum or a count into
small parts, and moves between a table, a graph and F.
Every key is found a second way in an assert: by listing all outcomes, or from
the whole distribution in exact fractions.
"""
from itertools import combinations, permutations, product
from math import comb

from bank_kit import WHY, F, P, Part, S, W, big, br, dec, plane, rat, table
from chart_kit import distbars, slots, spinner, tree
from sympy import Rational as Q

UNIT, PREFIX = "random-variables", "pst-rv"
TITLE = ("Санамсаргүй хувьсагч ба математик дундаж", "Random Variables & Expected Value")
BLURB = ("Санамсаргүй хувьсагчийн тархалт, математик дундаж, шударга тоглоом ба даатгал, дисперс ба стандарт хазайлт, хувьсагчдыг нийлүүлэх, тархалтын функц.",
         "Distributions of random variables, expected value, fair games and insurance, variance and standard deviation, combining variables, and the distribution function.")
MASTERY = {
    "skill": ("Туршилтын үр дүнг тоо болгож тархалтыг нь зохиогоод, математик дундаж, дисперс, тархалтын функцийг олж хэрэглэнэ.",
              "Turn the outcomes of an experiment into numbers, write their distribution, and find and use the expected value, the variance and the distribution function."),
    "mistakes": [
        ("Утга бүрийг адил боломжтой гэж үзэх.", "Taking every value as equally likely."),
        ("Утгуудыг магадлалгүйгээр дундажлах.", "Averaging the values without their probabilities."),
        ("Тоглоомын хураамжийг мартах, эсвэл хожсон үед хураамж буцдаг гэж бодох.", "Forgetting the fee of a game, or thinking that the winner gets it back."),
        ("Дунджаас хазайсан зайг квадрат зэрэгт дэвшүүлэхгүй орхих.", "Not squaring the distances from the mean."),
        ("$F(x)$-ийг $P(X = x)$ гэж унших.", "Reading $F(x)$ as $P(X = x)$."),
    ],
    "canDo": ("Өгүүлбэрээс тархалт зохиож, дунджаас нь буцааж үл мэдэгдэх тоог олж, тоглоом ба даатгалын үнийг тогтоож, нийлбэрийг жижиг хэсгүүдэд задалж бодно.",
              "Build a distribution from a story, work back from a mean to a missing number, price a game or an insurance, and split a sum into small parts."),
}
WHY.update({
    "equal-values": ("Утга бүрийг адил боломжтой гэж үзжээ. Утга тус бүрд хэдэн үр дүн харгалзахыг тоолно.", "The values were taken as equally likely. Count how many outcomes give each value."),
    "count": ("Тохирох үр дүнг дутуу эсвэл илүү тоолжээ. Бүгдийг нь жагсааж бичээрэй.", "The outcomes were miscounted. List them all."),
    "pupil": ("Энэ нь алдаатай бодолтын хариу.", "That is the answer of the wrong working."),
    "no-weights": ("Утгуудыг магадлалаар нь үржүүлэлгүй дундажилжээ.", "The values were averaged without their probabilities."),
    "most-likely": ("Энэ нь хамгийн магадлалтай утга. Математик дундаж нь бүх утгын жинтэй дундаж.", "That is the most likely value. The expected value is the weighted mean of all the values."),
    "one-only": ("Энэ нь зөвхөн нэг хэсгийнх. Асуултыг дахин уншаарай.", "That is for one part only. Read the question again."),
    "no-root": ("Энэ нь дисперс. Стандарт хазайлт нь дисперсийн квадрат язгуур.", "That is the variance. The standard deviation is its square root."),
    "no-square": ("Энэ нь $E(X^2)$. Дунджийн квадратыг хасаагүй байна.", "That is $E(X^2)$. The square of the mean was not subtracted."),
    "not-best": ("Үүнээс дээр хариу бий.", "There is a better answer."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "end-point": ("Завсрын захын утгыг буруу тооцжээ. $F(x)$-д $x$ өөрөө бас орно.", "An end point was treated wrongly. $F(x)$ includes $x$ itself."),
    "cumulative": ("Энэ нь хуримтлагдсан магадлал $F$. Нэг утгын магадлал нь $F$-ийн үсрэлт.", "That is the cumulative probability $F$. The probability of one value is the jump of $F$."),
})


# --- helpers ----------------------------------------------------------------
def E(d):
    assert sum(d.values()) == 1 and all(0 <= p <= 1 for p in d.values()), d
    return sum((Q(x) * p for x, p in d.items()), Q(0))


def V(d):
    m = E(d)
    v = sum(((Q(x) - m) ** 2 * p for x, p in d.items()), Q(0))
    assert v == sum((Q(x) ** 2 * p for x, p in d.items()), Q(0)) - m * m  # the short formula agrees
    return v


def pr(d):
    """{value: probability text} -> exact fractions."""
    return {x: Q(p) for x, p in d.items()}


def tally(outs, f):
    """The distribution of f over equally likely outcomes, by listing them."""
    outs, d = list(outs), {}
    for o in outs:
        d[f(o)] = d.get(f(o), 0) + Q(1, len(outs))
    return dict(sorted(d.items()))


def n(v):
    return f"${rat(v)}$"


def N(v):
    return f"${big(v)}$"


def d_(v):
    return f"${dec(v)}$"


def t_(v):
    """A whole number or a short decimal where there is one, otherwise a fraction."""
    v = Q(v)
    return dec(v) if v.q in (1, 2, 4, 5, 10, 20, 25, 50, 100) else rat(v)


def m_(v):
    return f"${t_(v)}$"


def ws(f, *w):
    return [(f(x[0]), *x[1:]) for x in w]


def suf(v, case):
    return W(abs(int(v)), case).rsplit("-", 1)[1]


def Pk(k, case="acc"):
    """$P(X = k)$ with the ending of the number read last."""
    return f"$P(X = {k})$-{suf(k, case)}"


def row(d, f=dec, name="$P(X = x)$"):
    return [name, *(f"${f(p)}$" for p in d.values())]


def dtab(d, *more):
    return table(["$x$", *(f"${x}$" for x in d)], [row(d), *more])


def dot(*pairs):
    """a1 * b1 + a2 * b2 + ... written out."""
    return " + ".join(f"{a} \\cdot {b}" for a, b in pairs)


def Es(d, f=dec):
    return dot(*((br(x), f(p)) for x, p in d.items()))


def chkE(d, v, g="{}"):
    return f"Eq({' + '.join('(' + g.format(f'({S(x)})') + f')*{S(p)}' for x, p in d.items())}, {S(v)})"


def seq(v):
    return "$" + ",\\ ".join(rat(x) for x in v) + "$"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Үр дүнг тоо болгох", "From outcomes to numbers"),
         ("Үр дүн бүрд тоо харгалзуулаад, ижил тоотой үр дүнгүүдийг нэгтгэнэ. Магадлалыг хялбарчилсан бутархайгаар бичнэ.", "Give every outcome its number and put the outcomes with the same number together. Write a probability as a fraction in lowest terms."),
         ("Туршилтын үр дүнгээс санамсаргүй хувьсагчийн утгууд ба тархалтыг олох.", "Find the values and the distribution of a random variable from the outcomes of an experiment."),
         ("$P(X = x)$ нь $X$ хувьсагч яг $x$ утгыг авах магадлал.", "$P(X = x)$ is the probability that $X$ takes exactly the value $x$."))


@A.kind("recall", 1, [(3, 1, 1), (2, 5, 2), (3, 2, 1)])
def _(t, a, b):
    vals = sorted({sum(o) for o in product((a, -b), repeat=t)})
    assert vals == [a * k - b * (t - k) for k in range(t + 1)]
    pts = lambda v: f"${v}$ {'point' if v == 1 else 'points'}"
    return P(f"Тоглогч $0$ оноотой эхэлж, зоосыг ${t}$ удаа шиднэ. Сүлдтэй тал буух бүрд ${a}$ оноо нэмж, тоотой тал буух бүрд ${b}$ оноо хасна. $X$ нь төгсгөлийн оноо. $X$-ийн авч болох бүх утгыг багаас нь эхлэн бичээрэй.", f"A player starts with $0$ points and tosses a coin ${t}$ times. Every head adds {pts(a)} and every tail takes away {pts(b)}. $X$ is the final score. Write all the values $X$ can take, starting with the least.",
             seq(vals), [(seq([vals[0], vals[-1]]), "count", ("Энэ нь зөвхөн бүгд ижил буух хоёр тохиолдол. Сүлдтэй, тоотой тал хоёулаа буух тохиолдол бас бий.", "Those are only the two cases where every toss lands the same way. Heads and tails can be mixed.")),
                         (seq([a * k for k in range(t + 1)]), "count", ("Тоотой тал буухад хасах оноог тооцоогүй байна.", "The points taken away for tails were left out.")),
                         (seq(range(vals[0], vals[-1] + 1)), "count", ("Дундах зарим оноо гарах боломжгүй. Нэг шидэлт тоотой талын оронд сүлдтэй тал буухад оноо хэдээр өсөхийг бодоорой.", "Some scores in between cannot happen. Think how much the score grows when one tail becomes a head."))],
             (f"Сүлдтэй тал $0$-ээс ${t}$ хүртэл удаа бууж болно. Нэг шидэлт тоотой талын оронд сүлдтэй тал буухад оноо ${a} + {b} = {a+b}$-{suf(a+b, 'ins')} өснө: {seq(vals)}.", f"There can be from $0$ to ${t}$ heads. Each time a tail becomes a head the score grows by ${a} + {b} = {a+b}$: {seq(vals)}."),
             ("Сүлдтэй талын тоо бүрд оноог тусад нь бодоорой.", "Work out the score for each number of heads."),
             [f"Eq({a}*{k} - {b}*({t}-{k}), {v})" for k, v in enumerate(vals)])


H3 = list(product("HT", repeat=3))
RUNS = [(lambda o: sum(x != y for x, y in zip(o, o[1:])), 1, ("өмнөх шидэлтээс өөр талаараа буусан удаагийн тоо", "the number of times the side changes from one toss to the next"), ["HHT", "HTT", "TTH", "THH"]),
        (lambda o: max(map(len, "".join(o).split("T"))), 2, ("сүлдтэй тал дараалж буусан хамгийн урт цувааны урт", "the length of the longest run of heads in a row"), ["HHT", "THH"]),
        (lambda o: ("".join(o) + "T").index("T"), 2, ("анхны тоотой тал буухаас өмнө сүлдтэй тал буусан удаагийн тоо (гурвуулаа сүлдтэй тал бол $X = 3$)", "the number of heads before the first tail (if all three are heads, $X = 3$)"), ["HHT"])]


@A.kind("figure", 2, [0, 1, 2])
def _(i):
    f, k, t, good = RUNS[i]
    d = tally(H3, f)
    assert sorted(good) == sorted("".join(o) for o in H3 if f(o) == k) and d[k] == Q(len(good), 8)

    def T(h, tt, left=3):
        return [(None, h, T(h, tt, left - 1)), (None, tt, T(h, tt, left - 1))] if left else []
    mn = ", ".join(good).replace("H", "С").replace("T", "Т")
    return P(f"Зурагт зоосыг $3$ удаа шидэхэд гарах бүх үр дүнг харуулав: С нь сүлдтэй тал, Т нь тоотой тал. $X$ нь {t[0]}. {Pk(k)} олоорой.", f"The tree shows every outcome of $3$ tosses of a coin: H is heads and T is tails. $X$ is {t[1]}. Find $P(X = {k})$.",
             n(d[k]), ws(n, (Q(comb(3, k), 8), "count", (f"Энэ нь нийт ${k}$ удаа сүлдтэй тал буух магадлал. $X$-ийн тодорхойлолтыг дахин уншаарай.", f"That is the probability of ${k}$ {'head' if k == 1 else 'heads'} altogether. Read again what $X$ is.")), (Q(1, len(d)), "equal-values"),
                         (Q(len(good) + 1, 8), "count"), (Q(1, 8), "count"), (Q(len(good) + 3, 8), "count")),
             (f"$8$ үр дүнгээс тохирох нь {mn}: $P(X = {k}) = {rat(d[k])}$.", f"Of the $8$ outcomes these fit: {', '.join(good)}. So $P(X = {k}) = {rat(d[k])}$."),
             ("Модны мөчир бүрийн төгсгөлд $X$-ийн утгыг бичээрэй.", "Write the value of $X$ at the end of every branch."), [f"Eq(Rational({len(good)}, 2**3), {S(d[k])})"], fig=(tree(T("С", "Т"))[0], tree(T("H", "T"))[1]))


NM = [("Ану", "Anu"), ("Бат", "Bat"), ("Сараа", "Saraa")]


def balls(*b):
    l = ", ".join(f"${x}$" for x in b)
    return (f"{l} гэсэн тоотой ${len(b)}$ бөмбөгнөөс нэгийг таамгаар авч, тоог нь харав", f"takes one of ${len(b)}$ balls at random, numbered {l}, and reads the number"), tally(b, lambda x: x)


def heads(k):
    return (f"зоосыг ${k}$ удаа шидэж, сүлдтэй тал буусан удааг тоолов", f"tosses a coin ${k}$ times and counts the heads"), tally(product((0, 1), repeat=k), sum)


MATCH = [([heads(2), balls(0, 0, 1, 2), balls(0, 1, 2, 2)], 1, .25),
         ([heads(3), balls(0, 1, 1, 1, 1, 2, 2, 3), (("зоосыг $3$ удаа шидэж, анхны тоотой тал буухаас өмнө сүлдтэй тал буусан удааг тоолов (гурвуулаа сүлдтэй тал бол $3$)", "tosses a coin $3$ times and counts the heads before the first tail (three heads give $3$)"), tally(H3, RUNS[2][0]))], 2, .125),
         ([(("$1$, $2$, $3$, $4$ гэсэн дөрвөн тэнцүү хэсэгтэй эргэгчийг хоёр удаа эргүүлж, их тооноос багыг нь хасав (тэнцүү бол $0$)", "spins a spinner with four equal sectors $1$, $2$, $3$, $4$ twice and takes the smaller number from the greater (equal numbers give $0$)"), tally(product(range(1, 5), repeat=2), lambda o: abs(o[0] - o[1]))), balls(0, 0, 0, 1, 1, 2, 2, 3), heads(3)], 0, .125)]


@A.kind("figure", 3, [0, 1, 2])
def _(i):
    ex, r, st = MATCH[i]
    d = ex[r][1]
    assert [e[1] == d for e in ex].count(True) == 1
    bad, ch = [], [f"Eq({S(sum(d.values()))}, 1)"]
    for j, e in enumerate(ex):
        if j != r:
            v = next(x for x in range(4) if e[1].get(x, 0) != d.get(x, 0))
            q = e[1].get(v, 0)
            bad.append((NM[j], "equal-values", (f"Энэ туршилтад $P(X = {v}) = {rat(q)}$, зурагт ${rat(d[v])}$ байна.", f"In that experiment $P(X = {v}) = {rat(q)}$, but the graph shows ${rat(d[v])}$.")))
            ch.append(f"Ne({S(q)}, {S(d[v])})")
    bad.append((("хэн нь ч биш", "nobody"), "count", ("Гурван туршилтын $P(X = 0)$-ийг зурагтай жишээрэй.", "Compare $P(X = 0)$ in the three experiments with the graph.")))
    m, e = ("; ".join(f"{NM[j][k]} {ex[j][0][k]}" for j in range(3)) for k in (0, 1))
    ds = ", ".join(f"$P(X = {x}) = {rat(p)}$" for x, p in d.items())
    return P(f"Гурван хүүхэд туршилт хийж, гарсан тоогоо $X$ гэв. {m}. Зурагт нэгнийх нь $X$-ийн тархалтыг харуулав. Тэр хүүхдийн нэрийг бичээрэй.", f"Three children each do an experiment and call the resulting number $X$. {e}. The graph shows the distribution of $X$ for one of them. Write the name of that child.",
             NM[r], bad, (f"{NM[r][0]}: {ds}. Энэ нь зурагтай таарна.", f"{NM[r][1]}: {ds}. This agrees with the graph."),
             ("$0$ гарах магадлалыг гурвууланд нь олоод баганатай жишээрэй.", "Find the probability of $0$ for all three and compare it with the bar."), ch, fig=distbars(d, step=st))


SLIP = [(("Зоосыг $3$ удаа шидэхэд сүлдтэй тал буух удаагийн тоо $X$ нь $0$, $1$, $2$, $3$ гэсэн $4$ утга авна", "The number $X$ of heads in $3$ tosses of a coin takes $4$ values: $0$, $1$, $2$, $3$"), 4, list(product((0, 1), repeat=3)), sum, 1, ("нэг удаа сүлдтэй тал буух $3$ үр дүн", "$3$ outcomes with one head"), [(Q(1, 2), "one-only", ("Энэ нь нэг шидэлтэд сүлдтэй тал буух магадлал.", "That is the probability of a head in one toss.")), (Q(1, 8), "count", ("Сүлдтэй тал эхний, хоёр дахь, эсвэл гурав дахь шидэлтэд бууж болно.", "The head can come on the first, the second or the third toss."))]),
        (("Шоо шидэхэд буусан тооны хуваагчийн тоог $X$ гэе. Жишээлбэл $4$ нь $1$, $2$, $4$ гэсэн $3$ хуваагчтай тул $4$ буухад $X = 3$. $X$ нь $1$, $2$, $3$, $4$ гэсэн $4$ утга авна", "A die is rolled and $X$ is the number of divisors of the result. For example, $4$ has the $3$ divisors $1$, $2$, $4$, so $X = 3$ for a $4$. $X$ takes $4$ values: $1$, $2$, $3$, $4$"), 4, list(range(1, 7)), lambda o: sum(o % j == 0 for j in range(1, o + 1)), 2, ("$2$, $3$, $5$ гэсэн $3$ үр дүн", "$3$ outcomes with two divisors: $2$, $3$, $5$"), [(Q(2, 6), "count", ("Нэг тоог орхижээ. $2$, $3$, $5$ гурвуулаа яг $2$ хуваагчтай.", "One number was missed. $2$, $3$ and $5$ all have exactly $2$ divisors.")), (Q(4, 6), "count", ("Нэг тоог илүү тоолжээ. $1$ нь ганц хуваагчтай, $4$ нь гурван хуваагчтай.", "One number too many was counted. $1$ has one divisor and $4$ has three."))]),
        (("$1$-ээс $20$ хүртэл дугаарласан $20$ картаас нэгийг таамгаар авав. $X$ нь карт дээрх тооны цифрүүдийн нийлбэр. $X$ нь $1$-ээс $10$ хүртэлх $10$ утга авна", "One of $20$ cards numbered from $1$ to $20$ is taken at random. $X$ is the sum of the digits of the number on it. $X$ takes $10$ values, from $1$ to $10$"), 10, list(range(1, 21)), lambda o: sum(map(int, str(o))), 2, ("$2$, $11$, $20$ гэсэн $3$ үр дүн", "$3$ outcomes with the digit sum $2$: $2$, $11$, $20$"), [(Q(1, 20), "count", ("Хоёр оронтой тоонуудыг мартжээ. Жишээлбэл $11$-ийн цифрүүдийн нийлбэр ч $2$.", "The two-digit numbers were forgotten. For example, the digits of $11$ also add to $2$.")), (Q(4, 20), "count", ("Нэг картыг илүү тоолжээ. Тохирох тоонуудыг жагсааж бичээрэй.", "One card too many was counted. List the numbers that fit."))])]


@A.kind("find-the-mistake", 2, [(0, ("Тэмүүжин", "Temuujin")), (1, ("Номин", "Nomin")), (2, ("Билгүүн", "Bilguun"))])
def _(i, nm):
    t, c, outs, f, k, how, w = SLIP[i]
    d = tally(outs, f)
    m, tot = sum(1 for o in outs if f(o) == k), len(outs)
    assert len(d) == c and d[k] == Q(m, tot)
    r = f"P(X = {k}) = {F(m, tot)}{'' if d[k].q == tot else ' = ' + rat(d[k])}"
    return P(f"{t[0]}. {nm[0]}: «Утга бүрийн магадлал ${F(1, c)}$». Энэ нь буруу. {Pk(k, 'gen')} зөв утгыг олоорой.", f"{t[1]}. {nm[1]} says: “Each value has probability ${F(1, c)}$.” This is wrong. Find the correct value of $P(X = {k})$.",
             n(d[k]), ws(n, (Q(1, c), "equal-values"), *w),
             (f"Адил боломжтой нь утгууд биш, ${tot}$ үр дүн. Үүнээс {how[0]} тохирно: ${r}$.", f"It is the ${tot}$ outcomes that are equally likely, not the values. There are {how[1]}: ${r}$."),
             ("Юу нь адил боломжтой вэ: утгууд уу, үр дүнгүүд үү?", "What is equally likely here: the values or the outcomes?"), [f"Eq(Rational({m}, {tot}), {S(d[k])})"])


@A.kind("multi-step", 3, [(6, 3, 2, 5), (7, 3, 1, 4), (6, 2, 0, 2)])
def _(c, k, pos, m):
    d = tally(combinations(range(1, c + 1), k), lambda o: o[pos])
    tot, good = comb(c, k), comb(m - 1, pos) * comb(c - m, k - 1 - pos)
    assert d[m] == Q(good, tot)
    nm, how = [(("бага", "smaller"), (f"${m}$ орж, нөгөө карт түүнээс их ${c-m}$ картаас гарна: ${good}$ арга", f"${m}$ is there and the other card is one of the ${c-m}$ greater ones: ${good}$ ways")),
               (("дундах", "middle"), (f"${m}$ орж, нэг карт түүнээс бага ${m-1}$, нэг нь түүнээс их ${c-m}$ картаас гарна: ${m-1} \\cdot {c-m} = {good}$", f"${m}$ is there, one card comes from the ${m-1}$ smaller ones and one from the ${c-m}$ greater ones: ${m-1} \\cdot {c-m} = {good}$")),
               (("хамгийн их", "greatest"), (f"${m}$ орж, үлдсэн $2$ карт түүнээс бага ${m-1}$ картаас гарна: $C_{{{m-1}}}^2 = {good}$", f"${m}$ is there and the other $2$ cards come from the ${m-1}$ smaller ones: $C_{{{m-1}}}^2 = {good}$"))][pos]
    return P(f"$1$-ээс ${c}$ хүртэл дугаарласан ${c}$ картаас ${k}$ картыг зэрэг таамгаар авав. $X$ нь авсан картуудын {nm[0]} тоо. {Pk(m)} олоорой.", f"There are ${c}$ cards numbered from $1$ to ${c}$. ${k}$ of them are taken at random at the same time. $X$ is the {nm[1]} number on them. Find $P(X = {m})$.",
             n(d[m]), ws(n, (Q(k, c), "count", (f"Энэ нь ${m}$ тоотой карт авсан картуудын дунд байх магадлал. Бусад карттай жишсэн байрыг нь тооцоогүй байна.", f"That is the probability that the card ${m}$ is among those taken. How it compares with the others was not used.")), (Q(1, len(d)), "equal-values"), (Q(good - 1, tot), "count"), (Q(good + 1, tot), "count"), *([(Q(m - 1, tot), "count", (f"Энэ нь их тоо нь ${m}$ байх магадлал.", f"That is the probability that the greater number is ${m}$."))] if pos == 0 else [])),
             (f"Нийт $C_{{{c}}}^{k} = {tot}$ арга. {how[0]}. $P(X = {m}) = {rat(d[m])}$.", f"There are $C_{{{c}}}^{k} = {tot}$ ways in all. {how[1]}. So $P(X = {m}) = {rat(d[m])}$."),
             (f"${m}$ заавал орсон байх ёстой. Бусад карт хаанаас гарах вэ?", f"${m}$ has to be there. Where do the other cards come from?"), [f"Eq(binomial({m-1},{pos})*binomial({c-m},{k-1-pos})/binomial({c},{k}), {S(d[m])})"])


@A.kind("figure", 3, [(2, 3), (2, 2), (2, 4)])
def _(r, w):
    d = tally(set(permutations("R" * r + "W" * w)), lambda o: o.index("W") + 1)
    p, t = [d[k] for k in (1, 2, 3)], r + w
    g = lambda R_, W_: tree([("?", W_), ("?", R_, [("?", W_), ("?", R_, [("?", W_)])])])
    work = f"$P(X = 1) = {rat(p[0])}$, $P(X = 2) = {F(r, t)} \\cdot {F(w, t-1)} = {rat(p[1])}$, $P(X = 3) = {F(r, t)} \\cdot {F(r-1, t-1)} \\cdot 1 = {rat(p[2])}$"
    return P(f"Уутанд ${r}$ улаан, ${w}$ цагаан бөмбөг бий. Цагаан бөмбөг гартал нэг нэгээр нь, буцааж тавихгүйгээр таамгаар авна. $X$ нь авсан бөмбөгний тоо. Зургийн У нь улаан, Ц нь цагаан. $P(X = 1)$, $P(X = 2)$, $P(X = 3)$-ыг энэ дарааллаар нь хялбарчилсан бутархайгаар бичээрэй.", f"A bag has ${r}$ red and ${w}$ white balls. Balls are taken at random one at a time, without putting them back, until a white one comes. $X$ is the number of balls taken. In the tree R is red and W is white. Write $P(X = 1)$, $P(X = 2)$, $P(X = 3)$ in this order, as fractions in lowest terms.",
             seq(p), [(seq([Q(w, t), Q(r * w, t * t), Q(r * r * w, t ** 3)]), "count", ("Бөмбөгийг буцааж тавьсан мэт боджээ. Нийлбэр нь $1$ биш байна.", "That treats the balls as put back. The sum is not $1$.")),
                      (seq([Q(w, t), Q(w, t - 1), Q(1)]), "count", ("Энэ нь мөчир дээрх магадлалууд. Өмнөх мөчрүүдийн магадлалаар үржүүлнэ.", "Those are the numbers on single branches. Multiply by the branches before them.")),
                      (seq([Q(1, 3)] * 3), "equal-values", ("Гурван утга адил боломжтой биш. Мөчрүүдийн магадлалыг бичээрэй.", "The three values are not equally likely. Write the probabilities on the branches."))],
             (f"{work}. Нийлбэр нь $1$.", f"{work}. The sum is $1$."),
             ("Мөчир бүрийн магадлалыг бичээд, замын дагуу үржүүлээрэй.", "Write the probability on every branch and multiply along each path."), [f"Eq(Rational({r},{t})*Rational({w},{t-1}), {S(p[1])})", f"Eq({S(p[0])}+{S(p[1])}+{S(p[2])}, 1)"], fig=(g("У", "Ц")[0], g("R", "W")[1]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тархалтын хүснэгт ба график", "Distribution tables and graphs"),
         ("Бүх магадлалын нийлбэр $1$, аль нь ч сөрөг биш.", "All the probabilities add to $1$ and none is negative."),
         ("Дутуу магадлал ба параметрийг олох, шинэ хувьсагчийн тархалтыг гаргах.", "Find missing probabilities and parameters, and the distribution of a new variable."),
         ("Нийлбэр $1$ гэдгээс тэгшитгэл гарна. Шинэ хувьсагчийн нэг утгад хүрэх бүх $x$-ийн магадлалыг нэмнэ.", "The sum $1$ gives an equation. For a new variable, add the probabilities of all the $x$ that lead to the same value."))


@B.kind("figure", 1, [({1: ".1", 3: ".2", 4: ".3"}, 2, 5, 3, "0"), ({0: ".2", 2: ".1", 3: ".1"}, 1, 4, 2, "0"), ({1: ".2", 2: ".1", 4: ".2"}, 3, 5, 0, ".1")])
def _(known, u, v, m, a):
    known, a = pr(known), Q(a)
    r = 1 - sum(known.values())
    pv = r / (m + 1) if m else (r - a) / 2
    pu = r - pv
    E({**known, u: pu, v: pv})
    assert pu == (m or 1) * pv + a
    c = (f"$P(X = {u})$ нь $P(X = {v})$-{suf(v, 'abl')} {f'${m}$ дахин' if m else f'${dec(a)}$-ээр'} их", f"$P(X = {u})$ is {f'${m}$ times' if m else f'${dec(a)}$ more than'} $P(X = {v})$")
    eq = f"{m}p + p = {dec(r)}" if m else f"p + {dec(a)} + p = {dec(r)}"
    s = " + ".join(dec(p) for p in known.values())
    return P(f"Зурагт $X$-ийн тархалтын графикийг өгсөн боловч $x = {u}$ ба $x = {v}$ дээрх баганыг зураагүй. $X$ өөр утга авахгүй. {c[0]}. {Pk(u)} аравтын бутархайгаар бичээрэй.", f"The graph shows the distribution of $X$, but the bars at $x = {u}$ and $x = {v}$ are not drawn. $X$ takes no other values. {c[1]}. Write $P(X = {u})$ as a decimal.",
             d_(pu), ws(d_, (pv, "one-only", (f"Энэ нь $P(X = {v})$.", f"That is $P(X = {v})$.")), (r, "count", ("Энэ нь дутуу хоёр баганын нийлбэр.", "That is the sum of the two missing bars.")), (r / 2, "equal-values", ("Үлдсэн магадлалыг тэнцүү хуваажээ.", "The rest was shared equally."))),
             (f"Зурсан баганууд: ${s} = {dec(1-r)}$. Үлдэх нь ${dec(r)}$. $P(X = {v}) = p$ гэвэл ${eq}$, $p = {dec(pv)}$. $P(X = {u}) = {dec(pu)}$.", f"The bars drawn add to ${s} = {dec(1-r)}$, which leaves ${dec(r)}$. With $P(X = {v}) = p$: ${eq}$, so $p = {dec(pv)}$ and $P(X = {u}) = {dec(pu)}$."),
             ("Зурсан багануудын өндрийг нэмээд, $1$-д хэд дутаж байгааг олоорой.", "Add the heights of the bars and see how much is missing to $1$."), [f"Eq({' + '.join(map(S, known.values()))} + {S(pu)} + {S(pv)}, 1)", f"Eq({S(pu)}, {S(pv)}*{m or 1} + {S(a)})"], fig=distbars(dict(sorted({**known, u: Q(0), v: Q(0)}.items()))))


@B.kind("reverse", 2, [("\\frac{x}{21}", lambda x: x, 21, 6), ("\\frac{2x - 1}{25}", lambda x: 2 * x - 1, 25, 5), ("\\frac{x^2}{30}", lambda x: x * x, 30, 4)])
def _(t, f, q, r):
    s = lambda k: Q(sum(f(x) for x in range(1, k + 1)), q)
    assert s(r) == 1
    fb = lambda k: (f"$x = 1$-ээс $x = {k}$ хүртэлх магадлалын нийлбэр ${rat(s(k))}$ болно. Нийлбэр $1$ байх ёстой.", f"The probabilities from $x = 1$ to $x = {k}$ add to ${rat(s(k))}$. The sum has to be $1$.")
    w = " + ".join(F(f(x), q) for x in range(1, r + 1))
    return P(f"$X$ нь $1$-ээс $n$ хүртэлх бүхэл утгуудыг $P(X = x) = {t}$ магадлалаар авна. $n$-ийг олоорой.", f"$X$ takes the whole values from $1$ to $n$ with $P(X = x) = {t}$. Find $n$.",
             n(r), ws(n, *((k, "count", fb(k)) for k in (r - 1, r + 1, r + 2))),
             (f"Магадлалуудыг нэмнэ: ${w} = 1$. Энд ${r}$ нэмэгдэхүүн байна.", f"Add the probabilities: ${w} = 1$. That takes ${r}$ terms."),
             ("$x = 1$-ээс эхлээд магадлалуудыг нэг нэгээр нь нэмээрэй.", "Start with $x = 1$ and add the probabilities one by one."), [f"Eq(Rational({'+'.join(str(f(x)) for x in range(1, r + 1))}, {q}), 1)".replace("Rational(", "(").replace(f", {q})", f")/{q}")])


PR = [(["0.2", "2p", "0.8 - 2p"], ["2*p", "Rational(4,5)-2*p"], ("0", ".4"), [(("0", ".8"), ("$0.8 - 2p \\ge 0$-ийг $2$-т хуваагаагүй байна.", "In $0.8 - 2p \\ge 0$ the division by $2$ was missed.")), (("0", "1"), ("$p = 1$ бол $0.8 - 2p$ сөрөг болно.", "For $p = 1$ the entry $0.8 - 2p$ is negative.")), (("0", ".5"), ("$p = 0.5$ бол $0.8 - 2p$ сөрөг болно.", "For $p = 0.5$ the entry $0.8 - 2p$ is negative."))], "$2p \\ge 0$, $0.8 - 2p \\ge 0$"),
      (["0.3 - p", "0.5", "0.2 + p"], ["Rational(3,10)-p", "Rational(1,5)+p"], ("-.2", ".3"), [(("0", ".3"), ("$p$ өөрөө магадлал биш тул сөрөг байж болно.", "$p$ itself is not a probability, so it may be negative.")), (("-.3", ".2"), ("Хоёр хязгаарын тэмдгийг сольжээ. $p = -0.3$ бол $0.2 + p$ сөрөг болно.", "The signs of the two limits are swapped. For $p = -0.3$ the entry $0.2 + p$ is negative.")), (("0", "1"), ("$p = 1$ бол $0.3 - p$ сөрөг болно.", "For $p = 1$ the entry $0.3 - p$ is negative."))], "$0.3 - p \\ge 0$, $0.2 + p \\ge 0$"),
      (["0.1 + 2p", "0.6 - p", "0.3 - p"], ["Rational(1,10)+2*p", "Rational(3,5)-p", "Rational(3,10)-p"], ("-.05", ".3"), [(("0", ".3"), ("$p$ өөрөө магадлал биш тул сөрөг байж болно.", "$p$ itself is not a probability, so it may be negative.")), (("-.05", ".6"), ("$p = 0.6$ бол $0.3 - p$ сөрөг болно.", "For $p = 0.6$ the entry $0.3 - p$ is negative.")), (("-.1", ".3"), ("$0.1 + 2p \\ge 0$-ийг $2$-т хуваагаагүй байна.", "In $0.1 + 2p \\ge 0$ the division by $2$ was missed."))], "$0.1 + 2p \\ge 0$, $0.6 - p \\ge 0$, $0.3 - p \\ge 0$")]


@B.kind("explain", 3, [0, 1, 2])
def _(i):
    c, sy, (lo, hi), bad, conds = PR[i]
    I = lambda a, b: f"${dec(a)} \\le p \\le {dec(b)}$"
    tb = table(["$x$", "$1$", "$2$", "$3$"], [["$P(X = x)$", *(f"${t}$" for t in c)]])
    ch = [f"Min({', '.join(s.replace('p', S(v)) for s in sy)}) {o} 0" for v, o in ((lo, ">="), (hi, ">="), (Q(lo) - Q(1, 100), "<"), (Q(hi) + Q(1, 100), "<"))]
    return P(f"Хүснэгт $X$-ийн тархалт болох $p$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй. Магадлал $0$ байж болно.{tb}", f"Write all the values of $p$ for which the table is a distribution of $X$ as a double inequality. A probability may be $0$.{tb}",
             I(lo, hi), [(I(*b), "count", w) for b, w in bad],
             (f"Нийлбэр нь ямар ч $p$-д $1$. Харин магадлал бүр сөрөг биш байх ёстой: {conds}. Зэрэг биелэхэд {I(lo, hi)}.", f"The sum is $1$ for every $p$. But no probability may be negative: {conds}. Together they give {I(lo, hi)}."),
             ("Нийлбэрээс гадна өөр ямар нөхцөл шалгах вэ?", "Besides the sum, what else has to be checked?"), ch)


NEW = [({-2: ".1", -1: ".2", 0: ".3", 1: ".1", 2: ".3"}, "X^2", "({0})**2", lambda x: x * x, 4, (-2, 2)),
       ({0: ".15", 1: ".35", 2: ".25", 3: ".2", 4: ".05"}, "|X - 1|", "Abs({0}-1)", lambda x: abs(x - 1), 1, (0, 2)),
       ({-1: ".1", 0: ".25", 1: ".3", 2: ".2", 3: ".15"}, "X^2 - 2X", "({0})**2-2*({0})", lambda x: x * x - 2 * x, 3, (-1, 3))]


@B.kind("multi-step", 2, [0, 1, 2])
def _(i):
    d, t, sy, f, y, (a, b) = NEW[i]
    d = pr(d)
    assert [x for x in d if f(x) == y] == [a, b] and E(d) is not None
    r = d[a] + d[b]
    return P(f"Хүснэгтэд $X$-ийн тархалтыг өгөв. $Y = {t}$ бол $P(Y = {y})$-{suf(y, 'acc')} олоорой.{dtab(d)}", f"The table gives the distribution of $X$, and $Y = {t}$. Find $P(Y = {y})$.{dtab(d)}",
             d_(r), ws(d_, (d[b], "one-only", (f"Энэ нь зөвхөн $x = {b}$ байх магадлал. $x = {a}$ үед ч $Y = {y}$.", f"That is only the probability of $x = {b}$. For $x = {a}$ also $Y = {y}$.")), (d[a], "one-only", (f"Энэ нь зөвхөн $x = {a}$ байх магадлал. $x = {b}$ үед ч $Y = {y}$.", f"That is only the probability of $x = {a}$. For $x = {b}$ also $Y = {y}$.")), (d[a] * d[b], "count", ("Зэрэг тохиолдохгүй хоёр утгын магадлалыг үржүүлэхгүй, нэмнэ.", "The two values cannot happen together, so add the probabilities, do not multiply them."))),
             (f"$Y = {y}$ байх утгууд нь $x = {a}$ ба $x = {b}$. $P(Y = {y}) = {dec(d[a])} + {dec(d[b])} = {dec(r)}$.", f"$Y = {y}$ for $x = {a}$ and for $x = {b}$. So $P(Y = {y}) = {dec(d[a])} + {dec(d[b])} = {dec(r)}$."),
             ("Хүснэгтийн $x$ бүрд $Y$-ийг бодоорой.", "Work out $Y$ for every $x$ in the table."), [f"Eq({S(d[a])}+{S(d[b])}, {S(r)})", *(f"Eq({sy.format(x)}, {y})" for x in (a, b))])


@B.kind("modelling", 3, [({0: ".5", 1: ".3", 2: ".2"}, 2), ({0: ".3", 1: ".4", 2: ".2", 3: ".1"}, 3), ({0: ".2", 1: ".5", 2: ".3"}, 3)])
def _(d, s):
    d = pr(d)
    ps = [(a, b) for a in d for b in d if a + b == s]
    tot = {}
    for a, b in product(d, d):
        tot[a + b] = tot.get(a + b, 0) + d[a] * d[b]
    r = sum(d[a] * d[b] for a, b in ps)
    assert E(tot) == 2 * E(d) and tot[s] == r
    one = (d[s], "one-only", (f"Энэ нь нэг цагт ${s}$ хүн ирэх магадлал.", f"That is the probability of ${s}$ people in one hour.")) if s in d else (d[2] ** 2, "count", ("Энэ нь хоёр цагт хоёуланд нь $2$ хүн ирэх магадлал. Тэгвэл нийт $4$ хүн болно.", "That is the probability of $2$ people in each of the two hours, which makes $4$ in all."))
    prs, w = ", ".join(f"$({a}, {b})$" for a, b in ps), dot(*((dec(d[a]), dec(d[b])) for a, b in ps))
    return P(f"Дугуй засварын газарт нэг цагт ирэх хүний тоо $X$-ийн тархалтыг зурагт харуулав. Өөр өөр цагт ирэх хүний тоо бие биеэсээ хараат бус. Эхний хоёр цагт нийт ${s}$ хүн ирэх магадлалыг аравтын бутархайгаар бичээрэй.", f"The graph shows the distribution of $X$, the number of people who come to a bicycle repair shop in one hour. The numbers in different hours are independent. Write as a decimal the probability that ${s}$ people in all come in the first two hours.",
             d_(r), ws(d_, (sum(d[a] * d[b] for a, b in ps if a <= b), "count", ("Цагуудын дарааллыг тооцоогүй байна. Эхний ба хоёр дахь цагийн тоо солигдвол өөр үр дүн болно.", "The order of the hours was left out. When the numbers of the first and the second hour change places, it is another outcome.")), one, (sum(p for x, p in tot.items() if x >= s), "count", (f"Энэ нь нийт ${s}$ буюу түүнээс олон хүн ирэх магадлал.", f"That is the probability of ${s}$ people or more."))),
             (f"Боломжит хосууд: {prs}. ${w} = {dec(r)}$.", f"The possible pairs: {prs}. ${w} = {dec(r)}$."),
             (f"Нийлбэр нь ${s}$ болох бүх (эхний цаг, хоёр дахь цаг) хосыг бичээрэй.", f"Write every pair (first hour, second hour) with the sum ${s}$."), [f"Eq({' + '.join(f'{S(d[a])}*{S(d[b])}' for a, b in ps)}, {S(r)})"], fig=distbars(d))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Математик дундаж", "Expected value"),
         ("Утга бүрийг магадлалаар нь үржүүлж нэмнэ.", "Multiply every value by its probability and add."),
         ("Графикаас, хүснэгтээс, туршилтаас математик дунджийг олж, утгыг нь тайлбарлах.", "Find the expected value from a graph, a table or an experiment, and say what it means."),
         ("$E(X)$ нь бүх $x \\cdot P(X = x)$ үржвэрийн нийлбэр. Олон удаа давтахад гарах дундаж үүнтэй ойролцоо байна.", "$E(X)$ is the sum of all the products $x \\cdot P(X = x)$. Over many repeats the average comes close to it."))


@C.kind("figure", 1, [{-1: ".3", 0: ".1", 2: ".4", 4: ".2"}, {-3: ".2", -2: ".4", 1: ".3", 3: ".1"}, {-2: ".5", 1: ".1", 3: ".2", 4: ".2"}])
def _(d):
    d = pr(d)
    m = E(d)
    return P("Зурагт $X$-ийн тархалтыг харуулав. $E(X)$-ийг олоорой.", "The graph shows the distribution of $X$. Find $E(X)$.",
             d_(m), ws(d_, (sum(abs(x) * p for x, p in d.items()), "arith", ("Сөрөг утгын тэмдгийг мартжээ.", "The minus sign of the negative values was lost.")), (max(d, key=d.get), "most-likely"), (sum(x * p for x, p in d.items() if x > 0), "count", ("Сөрөг утгуудыг орхижээ.", "The negative values were left out."))),
             (f"$E(X) = {Es(d)} = {dec(m)}$.",) * 2,
             ("Багана бүрийн $x$-ийг өндрөөр нь үржүүлээрэй.", "Multiply the $x$ of each bar by its height."), [chkE(d, m)], fig=distbars(d))


@C.kind("figure", 1, [([1, 5, 1, 3, 2, 0, 3, 1], 50), ([4, 1, 1, 6, 1, 2], 60), ([0, 10, 0, 5, 0, 5, 0, 0], 40)])
def _(s, k):
    m = Q(sum(s), len(s))
    assert m == E(tally(s, lambda x: x))
    u = Q(sum(set(s)), len(set(s)))
    w = f"E(X) = {F(' + '.join(map(str, s)), len(s))} = {dec(m)}"
    return P(f"Эргэгчийн ${len(s)}$ хэсэг тэнцүү, сум зогссон хэсгийн тоогоор оноо өгнө. ${k}$ удаа эргүүлэхэд авах нийт онооны математик дунджийг олоорой.", f"The ${len(s)}$ sectors of the spinner are equal, and the number where the pointer stops is the score. Find the expected total score in ${k}$ spins.",
             n(m * k), ws(m_, (m, "one-only", ("Энэ нь нэг удаа эргүүлэхэд авах онооны математик дундаж.", "That is the expected score of one spin.")), (u * k, "no-weights", ("Хэд хэдэн хэсэгт бичсэн тоог нэг л удаа тооцжээ.", "A number written in several sectors was counted only once.")), (max(s) * k, "most-likely", ("Энэ нь боломжит хамгийн их нийлбэр.", "That is the greatest total that can happen."))),
             (f"Нэг удаад ${w}$. ${k}$ удаад ${k} \\cdot {dec(m)} = {rat(m*k)}$ оноо.", f"One spin: ${w}$. In ${k}$ spins: ${k} \\cdot {dec(m)} = {rat(m*k)}$ points."),
             ("Нэг удаагийн дундаж оноог эхэлж олоорой.", "First find the mean score of one spin."), [f"Eq(({'+'.join(map(str, s))})*{k}/{len(s)}, {rat(m*k)})"], fig=spinner([(str(x), 360 / len(s)) for x in s]))


@C.kind("explain", 2, [([3, 5, 7, 9, 11], "abcba"), ([10, 20, 30, 40], "abba"), ([-4, -1, 2, 5, 8], "abcba")])
def _(xs, l):
    mid, k = Q(xs[0] + xs[-1], 2), len(xs)
    for a in (Q(1, 10), Q(1, 7), Q(1, 20)):  # any such distribution has the same mean
        assert E(dict(zip(xs, [a, Q(3, 20), Q(7, 10) - 2 * a, Q(3, 20), a] if k == 5 else [a, Q(1, 2) - a, Q(1, 2) - a, a]))) == mid
    tb = table(["$x$", *(f"${x}$" for x in xs)], [["$P(X = x)$", *(f"${c}$" for c in l)]])
    ls = "$, $".join(sorted(set(l)))
    return P(f"$X$-ийн тархалтыг хүснэгтээр өгсөн боловч ${ls}$ тоонууд үл мэдэгдэнэ. $E(X)$-ийг тоогоор олоорой.{tb}", f"The table gives the distribution of $X$, but the numbers ${ls}$ are not known. Find $E(X)$ as a number.{tb}",
             n(mid), ws(n, (sum(xs), "no-weights", ("Энэ нь утгуудын нийлбэр. Магадлалаар үржүүлээгүй байна.", "That is the sum of the values. The probabilities were not used.")), (xs[1], "most-likely", ("Энэ тооны хоёр талд магадлал ижил биш байна. Хүснэгт ямар тооны хувьд тэгш хэмтэй вэ?", "The probabilities on the two sides of this number do not match. About which number is the table symmetric?")), (xs[-1], "most-likely", ("Энэ нь хамгийн их утга.", "That is the greatest value."))),
             (f"Хүснэгт ${rat(mid)}$-{suf(mid, 'gen')} хоёр талд тэгш хэмтэй. Энэ тооноос ижил зайтай хоёр утгын магадлал тэнцүү тул тэнцвэрийн цэг нь ${rat(mid)}$: $E(X) = {rat(mid)}$.", f"The table is symmetric about ${rat(mid)}$. Values at the same distance from it have equal probabilities, so the balance point is ${rat(mid)}$: $E(X) = {rat(mid)}$."),
             ("Хүснэгтийг зүүнээс ба баруунаас нь уншиж жишээрэй.", "Read the table from the left and from the right and compare."), [f"Eq({x}+({y}), 2*({rat(mid)}))" for x, y in zip(xs[:k // 2], xs[::-1])])


@C.kind("find-the-mistake", 2, [({0: ".5", 5: ".3", 10: ".2"}, ("Мишээл", "Misheel")), ({2: ".7", 4: ".1", 12: ".2"}, ("Эрдэнэ", "Erdene")), ({1: ".1", 5: ".2", 9: ".7"}, ("Хулан", "Khulan"))])
def _(d, nm):
    d = pr(d)
    m, w = E(d), Q(sum(d), len(d))
    assert w.q == 1
    pw = f"{F(' + '.join(map(str, d)), len(d))} = {w}"
    return P(f"{nm[0]} энэ тархалтын математик дунджийг ${pw}$ гэж олжээ. Алдааг засаж, зөв $E(X)$-ийг олоорой.{dtab(d)}", f"{nm[1]} found the expected value of this distribution as ${pw}$. Correct the mistake and find the right $E(X)$.{dtab(d)}",
             d_(m), ws(m_, (w, "pupil", ("Энэ нь алдаатай бодолтын хариу. Утгууд адил боломжтой биш.", "That is the answer of the wrong working. The values are not equally likely.")), (max(d, key=d.get), "most-likely"), (m / len(d), "arith", ("Үржвэрүүдийн нийлбэрийг дахин хуваахгүй. Магадлалын нийлбэр аль хэдийн $1$.", "The sum of the products is not divided again. The probabilities already add to $1$."))),
             (f"Утга бүрийг магадлалаар нь үржүүлнэ: $E(X) = {Es(d)} = {dec(m)}$.", f"Every value is multiplied by its probability: $E(X) = {Es(d)} = {dec(m)}$."),
             ("Аль утга олон гарах вэ? Дундаж түүн рүү татагдана.", "Which value comes up most often? It pulls the mean towards itself."), [chkE(d, m)])


GRID = [(3, max, ("хоёр тооны их нь (тэнцүү бол тэр тоо өөрөө)", "the greater of the two numbers (or that number itself when they are equal)")), (4, min, ("хоёр тооны бага нь (тэнцүү бол тэр тоо өөрөө)", "the smaller of the two numbers (or that number itself when they are equal)")), (4, lambda a, b: abs(a - b), ("их тооноос багыг нь хассан ялгавар (тэнцүү бол $0$)", "the greater number minus the smaller one ($0$ when they are equal)"))]


@C.kind("figure", 2, [0, 1, 2])
def _(i):
    m, f, t = GRID[i]
    d = tally(product(range(1, m + 1), repeat=2), lambda o: f(*o))
    v, c = E(d), m * m
    tb = table([" ", *(f"${b}$" for b in range(1, m + 1))], [[f"${a}$", *((f"${f(a, b)}$" if a == 1 else "?") for b in range(1, m + 1))] for a in range(1, m + 1)])
    ps = ", ".join(f"$P(X = {x}) = {F(p*c, c)}$" for x, p in d.items())
    w = f"$E(X) = {F(dot(*((x, p*c) for x, p in d.items())), c)} = {rat(v)}$"
    return P(f"$1$-ээс ${m}$ хүртэлх тоо бичсэн ${m}$ тэнцүү хэсэгтэй эргэгчийг хоёр удаа эргүүлэв. $X$ нь {t[0]}. Хүснэгтэд $X$-ийн утгуудыг бичиж эхэлжээ: мөр нь эхний, багана нь хоёр дахь тоо. $E(X)$-ийг хялбарчилсан бутархайгаар бичээрэй.{tb}", f"A spinner with ${m}$ equal sectors, numbered from $1$ to ${m}$, is spun twice. $X$ is {t[1]}. The table of the values of $X$ has been started: the row is the first number and the column is the second. Write $E(X)$ as a fraction in lowest terms.{tb}",
             n(v), ws(n, (Q(sum(d), len(d)), "no-weights", ("$X$-ийн утгууд адил боломжтой биш. Хүснэгтэд утга бүр хэдэн удаа гарахыг тоолно.", "The values of $X$ are not equally likely. Count how often each one stands in the table.")), (Q(m + 1, 2), "one-only", ("Энэ нь нэг удаа эргүүлэхэд гарах тооны математик дундаж.", "That is the expected number of one spin.")), (v - Q(1, c), "arith", ("Хүснэгтийн нэг нүдийг буруу бөглөсөн бололтой.", "One cell of the table is probably filled in wrongly.")), (v + Q(1, c), "arith", ("Хүснэгтийн нэг нүдийг буруу бөглөсөн бололтой.", "One cell of the table is probably filled in wrongly."))),
             (f"${c}$ нүдийг бөглөхөд {ps}. {w}.", f"Filling in the ${c}$ cells gives {ps}. {w}."),
             ("Бүх нүд адил боломжтой. Нүд бүрийн тоог нэмээд нүдний тоонд хувааж болно.", "All the cells are equally likely. You can add the numbers in the cells and divide by the number of cells."), [chkE(d, v)])


@C.kind("modelling", 3, [5, 4, 6])
def _(k):
    d = tally(combinations(range(1, k + 1), 2), max)
    v, t = E(d), comb(k, 2)
    w = f"$P(X = x) = {F('x - 1', t)}$. $E(X) = {F(dot(*((x, x - 1) for x in d)), t)} = {rat(v)}$"
    ask = ("$E(X)$-ийг олоорой.", "Find $E(X)$.") if v.q == 1 else ("$E(X)$-ийг хялбарчилсан бутархайгаар бичээрэй.", "Write $E(X)$ as a fraction in lowest terms.")
    return P(f"${k}$ зайны $2$ нь цэнэггүй. Зайг таамгаар нэг нэгээр нь шалгаж, хоёр дахь цэнэггүй зайг олмогц зогсоно. $X$ нь шалгасан зайны тоо. {ask[0]}", f"${k}$ batteries are in a box, and $2$ of them are dead. They are tested one at a time in random order until the second dead one is found. $X$ is the number of batteries tested. {ask[1]}",
             n(v), ws(n, (Q(k + 2, 2), "no-weights", (f"$2$-оос ${k}$ хүртэлх утгууд адил боломжтой биш. Хоёр дахь нь сүүл рүү гарах магадлал их.", f"The values from $2$ to ${k}$ are not equally likely. A late second one is more probable.")), (Q(k + 1, 3), "one-only", ("Энэ нь анхны цэнэггүй зайг олох хүртэлх шалгалтын дундаж тоо.", "That is the mean number of tests up to the first dead battery.")), (k, "most-likely")),
             (f"Цэнэггүй хоёр зайны байр $C_{k}^2 = {t}$ янз. Хоёр дахь нь $x$ дүгээр байранд бол эхнийх нь өмнөх $x - 1$ байрны нэгд байна: {w}.", f"The two dead batteries can stand in $C_{k}^2 = {t}$ pairs of places. If the second one is in place $x$, the first is in one of the $x - 1$ places before it: {w}."),
             ("Бүх зайг шалгах дарааллаар нь эгнүүлсэн гэж төсөөлөөд, цэнэггүй хоёрын байрыг бодоорой.", "Imagine all the batteries in a row in the order of testing and think of the two places of the dead ones."), [f"Eq({' + '.join(f'{x}*Rational({x-1},{t})' for x in d)}, {S(v)})"])


@C.kind("compare", 3, [(15, 30, 45), (20, 32, 44), (12, 24, 36)])
def _(*a):
    s = sum(a)
    x, y = Q(s, 3), Q(sum(t * t for t in a), s)
    assert y == E(tally([t for t in a for _ in range(t)], lambda t: t)) and y > x
    wx, wy = f"$E(X) = {F(' + '.join(map(str, a)), 3)} = {t_(x)}$", f"$E(Y) = {dot(*((t, F(t, s)) for t in a))} = {t_(y)}$"
    return P(f"Гурван автобусанд ${a[0]}$, ${a[1]}$, ${a[2]}$ сурагч суужээ. Нэг автобусыг таамгаар авбал түүнд суусан сурагчийн тоо $X$. Харин бүх ${s}$ сурагчаас нэгийг таамгаар дуудвал түүний автобусанд суусан сурагчийн тоо $Y$. $E(Y)$ нь $E(X)$-ээс хэдээр их вэ?", f"Three buses carry ${a[0]}$, ${a[1]}$ and ${a[2]}$ pupils. If a bus is taken at random, the number of pupils on it is $X$. If one of all ${s}$ pupils is called at random, the number of pupils on the bus of that pupil is $Y$. By how much is $E(Y)$ greater than $E(X)$?",
             n(y - x), ws(n, (0, "equal-values", ("Хоёр дундаж тэнцүү биш. Олон хүнтэй автобусны сурагч дуудагдах магадлал их.", "The two means are not equal. A pupil from a full bus is more likely to be called.")), (y, "one-only", ("Энэ нь $E(Y)$. $E(X)$-ийг хасаагүй байна.", "That is $E(Y)$. $E(X)$ was not subtracted.")), (x, "one-only", ("Энэ нь $E(X)$.", "That is $E(X)$."))),
             (f"{wx}. {wy}. Ялгавар нь ${rat(y-x)}$.", f"{wx}. {wy}. The difference is ${rat(y-x)}$."),
             (f"$Y = {a[2]}$ байх магадлал хэд вэ? ${s}$ сурагчаас хэд нь тэр автобусанд байна?", f"What is the probability that $Y = {a[2]}$? How many of the ${s}$ pupils are on that bus?"), [f"Eq({' + '.join(f'{t}*Rational({t},{s})' for t in a)} - Rational({s},3), {S(y-x)})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Дунджаас буцааж бодох", "Working back from the mean"),
         ("Дунджийн томьёог тэгшитгэл болгож, үл мэдэгдэхийг олно.", "Turn the formula of the mean into an equation and find the unknown."),
         ("Математик дундаж нь мэдэгдэж байхад утга, магадлал, тоо ширхгийг олох.", "Find a value, a probability or a number of things when the expected value is known."),
         ("Адил боломжтой $n$ картын тоонуудын нийлбэр нь $n \\cdot E(X)$.", "For $n$ equally likely cards the sum of the numbers is $n \\cdot E(X)$."))


@D.kind("reverse", 1, [([1, 4, None], [".5", ".3", ".2"], 9), ([None, 2, 6], [".4", ".5", ".1"], -3), ([0, None, 10], [".15", ".6", ".25"], 5)])
def _(xs, ps, m):
    ps, i = [Q(p) for p in ps], xs.index(None)
    d = dict(zip([m if x is None else x for x in xs], ps))
    e = E(d)
    oth = [(x, p) for x, p in zip(xs, ps) if x is not None]
    rest = sum(x * p for x, p in oth)
    tb = table(["$x$", *("$m$" if x is None else f"${x}$" for x in xs)], [["$P(X = x)$", *(f"${dec(p)}$" for p in ps)]])
    eq = " + ".join(f"{dec(p)}m" if x is None else f"{x} \\cdot {dec(p)}" for x, p in zip(xs, ps))
    return P(f"$X$-ийн нэг утга $m$ нь үл мэдэгдэнэ. $E(X) = {dec(e)}$ бол $m$-ийг олоорой.{tb}", f"One value $m$ of $X$ is not known. $E(X) = {dec(e)}$. Find $m$.{tb}",
             n(m), ws(m_, (3 * e - sum(x for x, _ in oth), "no-weights", ("Гурван утгыг адил боломжтой гэж үзжээ. Магадлалаар нь үржүүлнэ.", "The three values were taken as equally likely. They have to be multiplied by their probabilities.")), (e - rest, "arith", (f"Энэ нь ${dec(ps[i])}m$-ийн утга. ${dec(ps[i])}$-{suf(int(dec(ps[i])[-1]), 'dat')} хуваах үлдсэн.", f"That is the value of ${dec(ps[i])}m$. It still has to be divided by ${dec(ps[i])}$.")), (e / ps[i], "count", ("Бусад утгын үржвэрүүдийг хасаагүй байна.", "The products of the other values were not subtracted."))),
             (f"${eq} = {dec(e)}$. ${dec(ps[i])}m = {dec(e - rest)}$, $m = {m}$.",) * 2,
             ("$E(X)$-ийн томьёонд $m$-ийг үлдээж тэгшитгэл бичээрэй.", "Write the formula of $E(X)$ with $m$ in it."), [chkE(d, e)])


@D.kind("reverse", 2, [({1: ".4", 3: ".2", 5: ".3", 9: ".1"}, 1, 5, ".2"), ({-2: ".3", 0: ".2", 4: ".4", 6: ".1"}, 4, 0, ".3"), ({10: ".25", 20: ".35", 40: ".1", 50: ".3"}, 20, 50, ".1")])
def _(d, a, b, q):
    d, q = pr(d), Q(q)
    new = {x: p - q if x == a else p + q if x == b else p for x, p in d.items()}
    e, e2 = E(d), E(new)
    g, k = abs(e2 - e), abs(b - a)
    assert [y for y in d if q * (y - a) == e2 - e] == [b] and g == q * k
    up, o, dq, dg = b > a, 1 if b > a else -1, dec(q), dec(g)
    ins = lambda v: suf(int(dec(v)[-1]), "ins")
    dirs = (("өсөв", "нэмнэ", "rose", "Add it to"), ("буурав", "хасна", "fell", "Take it from"))[not up]
    y = next(x for x in sorted(d, reverse=up) if x not in (a, b) and (x > a) == up)
    c = abs(q * (y - a))
    return P(f"Хүснэгтэд $X$-ийн тархалтыг өгөв. $x = {a}$ утгын магадлалыг ${dq}$-{ins(q)} багасгаж, хүснэгтийн өөр нэг утгын магадлалыг ${dq}$-{ins(q)} нэмэгдүүлэхэд $E(X)$ нь ${dg}$-{ins(g)} {dirs[0]}. Аль утгын магадлалыг нэмэгдүүлсэн бэ?{dtab(d)}", f"The table gives the distribution of $X$. The probability of $x = {a}$ was made smaller by ${dq}$ and the probability of another value in the table greater by ${dq}$. This way $E(X)$ {dirs[2]} by ${dg}$. Which value got the greater probability?{dtab(d)}",
             n(b), ws(n, (k, "one-only", (f"Энэ нь хоёр утгын хоорондын зай. Үүнийг ${a}$-{suf(a, 'dat' if up else 'abl')} {dirs[1]}.", f"That is the distance between the two values. {dirs[3]} ${a}$.")), (a - o * k, "arith", (f"Чиглэл буруу байна. $E(X)$ {'өссөн тул утга нь' if up else 'буурсан тул утга нь'} ${a}$-{suf(a, 'abl')} {'их' if up else 'бага'}.", f"The direction is wrong. $E(X)$ {dirs[2]}, so the value is {'greater' if up else 'less'} than ${a}$.")), (y, "arith", (f"Тэгвэл $E(X)$ нь ${dg}$ биш, ${dec(c)}$-{ins(c)} {'өсөх' if up else 'буурах'} байсан.", f"Then $E(X)$ would have {'risen' if up else 'fallen'} by ${dec(c)}$, not by ${dg}$."))),
             (f"Нэмэгдүүлсэн утгыг $m$ гэе. $E(X)$-ийн өөрчлөлт нь ${dq}m - {dq} \\cdot {a} = {dec(e2 - e)}$. Эндээс $m - {a} = {b - a}$, $m = {b}$.", f"Call the other value $m$. The change of $E(X)$ is ${dq}m - {dq} \\cdot {a} = {dec(e2 - e)}$. So $m - {a} = {b - a}$ and $m = {b}$."),
             ("Бусад утгын үржвэр хэвээр үлдэнэ. Зөвхөн хоёр нэмэгдэхүүний өөрчлөлтийг бичээрэй.", "The products of the other values stay the same. Write only the change of two terms."), [chkE(d, e), chkE(new, e2), f"Eq({S(q)}*({b} - {a}), {S(e2 - e)})"])


@D.kind("reverse", 2, [(8, 5, "4"), (6, 7, "8"), (11, 6, "6.2")])
def _(k, m, v):
    v = Q(v)
    r = k * m - (k - 1) * v
    assert r.q == 1 and r > 0
    return P(f"Хайрцагт тоо бичсэн ${k}$ карт бий. Нэг картыг таамгаар авахад гарах тооны математик дундаж ${m}$. Хайрцгаас нэг картыг бүрмөсөн гаргаж хаяхад энэ дундаж ${dec(v)}$ болов. Хаясан карт дээр ямар тоо байсан бэ?", f"A box holds ${k}$ cards with numbers on them. If one card is taken at random, the expected number is ${m}$. After one card was removed for good, the expected number became ${dec(v)}$. What number was on the removed card?",
             n(r), ws(m_, (abs(m - v), "arith", ("Энэ нь дунджийн өөрчлөлт. Бүх картын нийлбэр хэрхэн өөрчлөгдсөнийг бодоорой.", "That is the change of the mean. Think how the sum of all the numbers changed.")), (abs(k * m - k * v), "count", (f"Хаясны дараа ${k}$ биш, ${k-1}$ карт үлдэнэ.", f"After the removal there are ${k-1}$ cards, not ${k}$.")), (m, "one-only", (f"${m}$ тоотой картыг хаявал дундаж өөрчлөгдөхгүй.", f"Removing a card with ${m}$ would not change the mean."))),
             (f"Нийлбэр анх ${k} \\cdot {m} = {k*m}$, дараа нь ${k-1} \\cdot {dec(v)} = {rat((k-1)*v)}$. Хаясан тоо ${k*m} - {rat((k-1)*v)} = {r}$.", f"The sum was ${k} \\cdot {m} = {k*m}$ and became ${k-1} \\cdot {dec(v)} = {rat((k-1)*v)}$. The removed number is ${k*m} - {rat((k-1)*v)} = {r}$."),
             ("Бүх картын тоонуудын нийлбэрийг өмнө ба дараа нь олоорой.", "Find the sum of the numbers on all the cards before and after."), [f"Eq(({k}*{m} - {r})/Integer({k-1}), {S(v)})"])


@D.kind("reverse", 2, [(12, 6, 0, 4), (12, 3, 8, 4), (15, 8, 2, 5)])
def _(k, m, z, v):
    j = Q(k * (m - v), v - z)
    assert j.q == 1 and E({m: Q(k, k + j), z: Q(j, k + j)}) == v
    sm = f"{k*m}" + (f" + {z}n" if z else "")
    three = (k, "count", (f"Ийм олон карт нэмбэл дундаж нь ${m}$ ба ${z}$-{suf(z, 'gen')} яг дунд, ${dec(Q(m + z, 2))}$ болно.", f"With so many cards the mean would be halfway between ${m}$ and ${z}$, at ${dec(Q(m + z, 2))}$.")) if j != k else (2 * k, "count", ("Энэ нь картын нийт тоо болно.", "That is the total number of cards."))
    return P(f"${k}$ картаас нэгийг таамгаар авахад гарах тооны математик дундаж ${m}$. Эдгээр дээр ${z}$ тоотой хэдэн карт нэмбэл дундаж ${v}$ болох вэ?", f"When one of ${k}$ cards is taken at random, the expected number is ${m}$. How many cards with the number ${z}$ have to be added to make the expected number ${v}$?",
             n(j), ws(n, (abs(m - v) * k, "arith", (f"Энэ нь нийлбэрийн зөрүү. Нэмсэн карт бүр түүнийг ${abs(v-z)}$-{suf(v-z, 'ins')} нөхнө." if abs(v - z) > 1 else "Энэ нь нийлбэрийн зөрүү.", f"That is the gap in the sum. Each added card makes up ${abs(v-z)}$ of it.")), three, (abs(m - v), "arith", ("Энэ нь дунджийн өөрчлөлт, картын тоо биш.", "That is the change of the mean, not a number of cards.")), (j + 1, "arith")),
             (f"$n$ карт нэмбэл нийлбэр нь ${sm}$, картын тоо ${k} + n$. ${sm} = {v}({k} + n)$, $n = {j}$.", f"With $n$ more cards the sum is ${sm}$ and the number of cards is ${k} + n$. ${sm} = {v}({k} + n)$, so $n = {j}$."),
             ("Нэмэх картын тоог $n$ гээд, шинэ нийлбэр ба шинэ тоог бичээрэй.", "Call the number of new cards $n$ and write the new sum and the new number of cards."), [f"Eq(({k*m} + {z}*{j})/Integer({k} + {j}), {v})"])


@D.kind("multi-step", 3, [(2, 8, 6), (10, 4, 9), (5, 11, 8)])
def _(a, b, e):
    k = Q(6 * (b - e), b - a)
    assert k.q == 1 and E({a: k / 6, b: 1 - k / 6}) == e
    first = (6 - k, "count", ("Энэ нь $B$ хайрцагт харгалзах талын тоо.", "That is the number of faces that lead to box $B$.")) if k != 3 else (2, "arith", (f"$k = 2$ бол дундаж ${rat(E({a: Q(1, 3), b: Q(2, 3)}))}$ болно.", f"With $k = 2$ the mean is ${rat(E({a: Q(1, 3), b: Q(2, 3)}))}$."))
    return P(f"$A$ хайрцгаас авах картын тооны математик дундаж ${a}$, $B$ хайрцгийнх ${b}$. Шоо шидэхэд буусан тоо $k$-аас ихгүй бол $A$, их бол $B$ хайрцгаас нэг карт таамгаар авна. Авсан картын тооны математик дундаж ${e}$ бол бүхэл тоо $k$-г олоорой.", f"The expected number on a card taken from box $A$ is ${a}$, and from box $B$ it is ${b}$. A die is rolled. If the result is at most $k$, one card is taken at random from box $A$, otherwise from box $B$. The expected number on the card taken is ${e}$. Find the whole number $k$.",
             n(k), ws(n, first, (Q(a + b, 2), "equal-values", (f"Энэ нь ${a}$ ба ${b}$-{suf(b, 'gen')} дундаж. $k$ нь шооны талын тоо.", f"That is the mean of ${a}$ and ${b}$. But $k$ is a number on the die.")), (6, "count", ("$k = 6$ бол карт үргэлж $A$ хайрцгаас гарна.", "With $k = 6$ the card always comes from box $A$.")), (e, "arith", ("Энэ нь картын тооны дундаж. $k$ нь шооны талын тоо.", "That is the mean of the card. But $k$ is a number on the die."))),
             (f"${a} \\cdot \\frac{{k}}{{6}} + {b} \\cdot \\frac{{6 - k}}{{6}} = {e}$. ${a}k + {6*b} - {b}k = {6*e}$, $k = {k}$.",) * 2,
             ("$A$ хайрцгаас авах магадлалыг $k$-аар илэрхийлээрэй.", "Write the probability of box $A$ in terms of $k$."), [f"Eq({a}*Rational({k},6) + {b}*Rational({6-k},6), {e})"])


@D.kind("explain", 3, [(0, 10, 4), (2, 10, 4), (1, 6, 2)])
def _(lo, hi, m):
    p = Q(m - lo, hi - lo)
    # with the least value mu of the rest, hi gets (m - mu)/(hi - mu): greatest when the rest sits on lo
    assert max(Q(m - x, hi - x) for x in range(lo, m)) == p and E({hi: p, lo: 1 - p}) == m
    w = [(Q(1, hi - lo + 1), "equal-values", ("Утгууд адил боломжтой байх албагүй.", "The values do not have to be equally likely."))]
    if lo:
        w.append((Q(m, hi), "count", (f"Үлдсэн магадлалыг $0$ утга дээр тавьжээ. $X$ хамгийн багадаа ${lo}$.", f"The rest was put on the value $0$, but the least value of $X$ is ${lo}$.")))
    if m - lo > 1:
        w.append((Q(m - lo - 1, hi - lo - 1), "arith", (f"Үлдсэн магадлалыг ${lo+1}$ дээр тавьжээ. ${lo}$ дээр тавивал ${hi}$ илүү их магадлал авч чадна.", f"The rest was put on ${lo+1}$. If it is put on ${lo}$, the value ${hi}$ can get more.")))
    w.append((1 - p, "count", (f"Энэ нь ${lo}$ утгын магадлал.", f"That is the probability of the value ${lo}$.")))
    eq = f"{hi}p + {lo if lo > 1 else ''}(1 - p) = {m}" if lo else f"{hi}p = {m}"
    return P(f"$X$ зөвхөн ${lo}$-{suf(lo, 'abl')} ${hi}$ хүртэлх бүхэл утга авч чадна. $E(X) = {m}$ бол $P(X = {hi})$ хамгийн ихдээ хэд байж болох вэ? Хялбарчилсан бутархайгаар бичээрэй.", f"$X$ can take only whole values from ${lo}$ to ${hi}$. $E(X) = {m}$. What is the greatest possible value of $P(X = {hi})$? Write it as a fraction in lowest terms.",
             n(p), ws(n, *w),
             (f"${hi}$ аль болох их магадлал авахын тулд үлдсэн нь бүгд хамгийн бага утга ${lo}$ дээр байх ёстой. $P(X = {hi}) = p$ гэвэл ${eq}$, $p = {rat(p)}$.", f"For ${hi}$ to get as much as possible, all the rest must be on the least value ${lo}$. With $P(X = {hi}) = p$: ${eq}$, so $p = {rat(p)}$."),
             (f"${hi}$ гэсэн утга олон гарвал дундаж өснө. Үүнийг тэнцвэржүүлэхэд үлдсэн магадлал хаана байвал хамгийн сайн вэ?", f"A frequent ${hi}$ raises the mean. Where is it best to put the rest of the probability to balance this?"), [f"Eq({hi}*{S(p)} + {lo}*(1-{S(p)}), {m})"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Шударга тоглоом ба шийдвэр", "Fair games and decisions"),
          ("Цэвэр дүн нь хожлоос хураамжийг хассан тоо. Дундаж нь $0$ бол тоглоом шударга.", "The net result is what is won minus the fee. The game is fair when its mean is $0$."),
          ("Тоглоомын хураамж, даатгалын үнэ, худалдааны ашгийг математик дунджаар үнэлэх.", "Judge the fee of a game, the price of an insurance or a profit by its expected value."),
          ("Шударга хураамж нь хожлын математик дундажтай тэнцүү.", "A fair fee is equal to the expected winnings."))

FAIR = [([180, 90, 45, 45], [2, 0, 8, 16], ("Дугуй эргэгчийг тал хувааж, нэг талыг нь дахин тал хувааж, гарсан нэг хэсгийг нь дахин тал хуваажээ.", "A round spinner was halved, one half was halved again, and one of those parts was halved again.")),
        ([90, 90, 60, 60, 60], [0, 8, 3, 6, 9], ("Дугуй эргэгчийг тал хувааж, нэг талыг нь $2$, нөгөөг нь $3$ тэнцүү хэсэгт хуваажээ.", "A round spinner was halved, then one half was cut into $2$ equal parts and the other into $3$.")),
        ([120, 120, 60, 60], [0, 9, 3, 15], ("Дугуй эргэгчийг $3$ тэнцүү хэсэгт хувааж, нэг хэсгийг нь дахин тал хуваажээ.", "A round spinner was cut into $3$ equal parts and one of them was halved."))]


@E_.kind("figure", 1, [0, 1, 2])
def _(i):
    a, z, t = FAIR[i]
    d = {x: Q(q, 360) for x, q in zip(z, a)}
    m = E(d)
    assert m.q == 1
    return P(f"{t[0]} Сум зогссон хэсэг дээр бичсэн тооны жетон хожно. Тоглоом шударга байхын тулд нэг удаагийн хураамж хэдэн жетон байх ёстой вэ?", f"{t[1]} A player wins as many tokens as the number where the pointer stops. How many tokens should one turn cost for the game to be fair?",
             n(m), ws(m_, (Q(sum(z), len(z)), "no-weights", ("Хэсгүүд тэнцүү биш. Хэсэг бүрийн магадлалыг тооцох ёстой.", "The sectors are not equal. The probability of each one has to be used.")), (max(z), "most-likely", ("Энэ нь хамгийн том шагнал. Хураамжийг хожлын дундажтай тэнцүүлнэ.", "That is the greatest prize. The fee must equal the mean winnings.")), (m + 1, "arith")),
             (f"Хожлыг $X$ гэе. $E(X) = {Es(d, rat)} = {m}$. Шударга хураамж ${m}$ жетон.", f"Let $X$ be the winnings. $E(X) = {Es(d, rat)} = {m}$. The fair fee is ${m}$ tokens."),
             ("Хэсэг бүр эргэгчийн хэдний хэд болохыг олоорой.", "Find what part of the spinner each sector is."), [f"Eq({' + '.join(f'{x}*Rational({q},360)' for x, q in zip(z, a))}, {m})"], fig=spinner([(str(x), q) for x, q in zip(z, a)]))


@E_.kind("multi-step", 2, [(10, {0: ".5", 10: ".3", 20: ".2"}), (20, {0: ".7", 20: ".2", 50: ".1"}), (5, {0: ".6", 5: ".2", 15: ".2"})])
def _(fee, d):
    d = pr(d)
    m = E(d)
    r = 100 * (fee - m) / fee
    assert r.q == 1 and 0 < r < 100
    pc = lambda v: f"${rat(v)}\\%$"
    tb = lambda a, b: table([a, *(f"${x}$" for x in d)], [row(d, name=b)])
    return P(f"Тоглоомын нэг удаагийн хураамж ${fee}$ жетон. Хүснэгтэд хожих жетоны тооны тархалтыг өгөв. Тоглоомын эзэн хураамжийн хэдэн хувийг дунджаар өөртөө үлдээдэг вэ?{tb('Хожил', 'Магадлал')}", f"One turn of a game costs ${fee}$ tokens. The table gives the distribution of the number of tokens won. What percent of the fee does the owner of the game keep on average?{tb('Winnings', 'Probability')}",
             pc(r), [(pc(100 - r), "count", ("Энэ нь тоглогчдод буцдаг хувь.", "That is the part that goes back to the players.")), (pc(100 * d[0]), "most-likely", ("Энэ нь юу ч хожихгүй байх магадлал.", "That is the probability of winning nothing.")), (pc(fee - m), "arith", ("Энэ нь жетоны тоо. Хураамжид харьцуулж хувь болгоно.", "That is a number of tokens. Compare it with the fee to get a percent."))],
             (f"Хожлын дундаж ${Es(d)} = {rat(m)}$ жетон. Эзэнд ${fee} - {rat(m)} = {rat(fee-m)}$ жетон үлдэнэ: ${F(rat(fee-m), fee)} = {rat(r)}\\%$. Удаан тоглох тусам тоглогч дунджаар улам их алдана.", f"The mean winnings are ${Es(d)} = {rat(m)}$ tokens. The owner keeps ${fee} - {rat(m)} = {rat(fee-m)}$ {'token' if fee - m == 1 else 'tokens'}: ${F(rat(fee-m), fee)} = {rat(r)}\\%$. The longer you play, the more you lose on average."),
             ("Хожлын математик дунджийг хураамжтай жишээрэй.", "Compare the expected winnings with the fee."), [f"Eq(({fee} - ({' + '.join(f'{x}*{S(p)}' for x, p in d.items())}))*100/{fee}, {r})"])


@E_.kind("reverse", 3, [(6, 1, 20, ("Шоо шидэхэд $6$ буувал", "If a die shows $6$,")), (4, 1, 12, ("Зоосыг хоёр удаа шидэхэд хоёуланд нь сүлдтэй тал буувал", "If two tosses of a coin both give heads,")), (6, 2, 10, ("Шоо шидэхэд $5$ эсвэл $6$ буувал", "If a die shows $5$ or $6$,"))])
def _(k, good, w, t):
    p = Q(good, k)
    f = p * w / (1 - p)
    assert f.q == 1 and sum(w if o < good else -f for o in range(k)) == 0
    return P(f"{t[0]} тоглогч ${w}$ жетоны шагнал аваад, дээр нь хураамжаа бүтнээр нь буцааж авна. Бусад үед хураамж нь буцахгүй. Тоглоом шударга бол хураамж хэдэн жетон вэ?", f"{t[1]} the player gets a prize of ${w}$ tokens and also gets the whole fee back. Otherwise the fee is lost. The game is fair. How many tokens is the fee?",
             n(f), ws(n, (p * w, "count", ("Энэ нь хураамж буцдаггүй тоглоомын шударга хураамж.", "That is the fair fee when the fee is never given back.")), (w, "arith", ("Хожих ба алдах магадлал тэнцүү биш.", "Winning and losing are not equally likely.")), ((1 - p) * w, "arith", ("Шагналыг алдах магадлалаар үржүүлжээ.", "The prize was multiplied by the probability of losing."))),
             (f"Хураамжийг $x$ гэе. Цэвэр дүн ${rat(p)}$ магадлалаар ${w}$, ${rat(1-p)}$ магадлалаар $-x$. ${w} \\cdot {rat(p)} - {rat(1-p)}x = 0$, $x = {f}$.", f"Let the fee be $x$. The net result is ${w}$ with probability ${rat(p)}$ and $-x$ with probability ${rat(1-p)}$. ${w} \\cdot {rat(p)} - {rat(1-p)}x = 0$, so $x = {f}$."),
             ("Хожсон үед хураамж буцдаг тул цэвэр дүн нь яг шагналтай тэнцүү.", "The winner gets the fee back, so the net result is exactly the prize."), [f"Eq({w}*{S(p)} - {f}*{S(1-p)}, 0)"])


@E_.kind("reverse", 2, [(24000, 300000, 6000), (45000, 600000, 15000), (18000, 200000, 8000)])
def _(fee, loss, g):
    p = Q(fee - g, loss)
    pc = lambda v: f"${t_(100 * v)}\\%$"
    assert (100 * p).q == 1 and E({fee: 1 - p, fee - loss: p}) == g
    w = f"${big(loss)}p = {big(fee-g)}$, $p = {dec(p)} = {rat(100*p)}\\%$"
    return P(f"Утасны нэг жилийн даатгалын хураамж ${big(fee)}$ төгрөг. Утас эвдэрвэл компани ${big(loss)}$ төгрөг төлнө. Компани нэг даатгалаас дунджаар ${big(g)}$ төгрөгийн ашиг авна гэж тооцжээ. Утас жилийн дотор эвдрэх магадлалыг хэдэн хувь гэж үзсэн бэ?", f"Insuring a phone for one year costs ${big(fee)}$ tugriks. If the phone breaks, the company pays ${big(loss)}$ tugriks. The company expects a mean profit of ${big(g)}$ tugriks per insurance. What probability of breaking within the year, in percent, does it assume?",
             pc(p), [(pc(Q(fee, loss)), "count", ("Ийм магадлалтай бол компанийн дундаж ашиг $0$ болно.", "With this probability the mean profit of the company would be $0$.")), (pc(Q(g, loss)), "arith", ("Ашгийг биш, дунджаар төлөх дүнг хуваана.", "It is the mean payment that has to be divided, not the profit.")) if g * 2 != fee else (pc(Q(fee, loss) / 3), "arith"), (pc(Q(fee + g, loss)), "arith", ("Ашгийг хураамжид нэмэхгүй, хасна.", "The profit is taken away from the fee, not added to it."))],
             (f"Дунджаар төлөх дүн ${big(fee)} - {big(g)} = {big(fee-g)}$ төгрөг. Эвдрэх магадлалыг $p$ гэвэл {w}.", f"The mean payment is ${big(fee)} - {big(g)} = {big(fee-g)}$ tugriks. With $p$ for the probability of breaking: {w}."),
             ("Хураамжаас ашгийг хасахад дунджаар төлөх дүн үлдэнэ.", "The fee minus the profit is the expected payment."), [f"Eq({fee} - {loss}*{S(p)}, {g})"])


@E_.kind("find-the-mistake", 2, [(5, 20, ".2", ("Сарнай", "Sarnai")), (5, 45, ".1", ("Төгөлдөр", "Tuguldur")), (10, 15, ".4", ("Марал", "Maral"))])
def _(f, w, p, nm):
    p = Q(p)
    v = p * w - f
    assert p * w - (1 - p) * f == 0 and v == E({w - f: p, -f: 1 - p})
    bad = f"{w} \\cdot {dec(p)} - {f} \\cdot {dec(1-p)} = 0"
    return P(f"Тоглоомын хураамж ${f}$ жетон бөгөөд хэзээ ч буцаадаггүй. Тоглогч ${dec(p)}$ магадлалаар ${w}$ жетон хожно, бусад үед юу ч хожихгүй. {nm[0]}: «${bad}$ тул тоглоом шударга». Алдааг засаж, цэвэр дүнгийн математик дунджийг олоорой.", f"A game costs ${f}$ tokens, and the fee is never given back. The player wins ${w}$ tokens with probability ${dec(p)}$ and nothing otherwise. {nm[1]} says: “${bad}$, so the game is fair.” Correct the mistake and find the expected net result of the player.",
             d_(v), ws(d_, (0, "pupil", ("Хожсон хүн ч хураамж төлсөн. Цэвэр хожил нь арай бага.", "The winner has paid the fee too, so the net win is smaller.")), (-v, "arith", ("Тоглогч дунджаар алдана. Тэмдгийг шалгаарай.", "On average the player loses. Check the sign.")), (p * w, "count", ("Энэ нь хожлын дундаж. Хураамжийг хасаагүй байна.", "That is the mean of the winnings. The fee was not subtracted."))),
             (f"Хожсон үед цэвэр дүн ${w} - {f} = {w-f}$. Дундаж нь ${w-f} \\cdot {dec(p)} + (-{f}) \\cdot {dec(1-p)} = {dec(v)}$ жетон.", f"The net result of a win is ${w} - {f} = {w-f}$. The mean is ${w-f} \\cdot {dec(p)} + (-{f}) \\cdot {dec(1-p)} = {dec(v)}$ tokens."),
             ("Хожсон тоглогчийн жетон яг хэдээр нэмэгдэх вэ?", "By exactly how many do the tokens of a winner grow?"), [f"Eq({w-f}*{S(p)} - {f}*{S(1-p)}, {S(v)})", f"Eq({w}*{S(p)} - {f}, {S(v)})"])


@E_.kind("modelling", 3, [({1: ".1", 2: ".2", 3: ".4", 4: ".3"}, 20, 8), ({2: ".3", 3: ".3", 4: ".3", 5: ".1"}, 30, 10), ({1: ".2", 2: ".3", 3: ".3", 4: ".2"}, 25, 15)])
def _(d, s, c):
    d = pr(d)
    pf = {q: s * E({**{x: Q(0) for x in range(q + 1)}, **{y: sum(p for x, p in d.items() if min(q, x) == y) for y in {min(q, x) for x in d}}}) - c * q for q in range(min(d), max(d) + 1)}
    b = max(pf, key=pf.get)
    assert list(pf.values()).count(pf[b]) == 1
    th, ge = lambda v: big(1000 * v), lambda q: sum(p for x, p in d.items() if x >= q)
    assert all((s * ge(q) > c) == (pf[q] > pf[q - 1]) for q in pf if q - 1 in pf)  # one more cake pays exactly while s P(X >= q) > c
    fb = lambda q: (f"${q}$ бялуу хийвэл ашгийн дундаж ${th(pf[q])}$ төгрөг. Үүнээс илүү ашиг авах боломжтой.", f"With ${q}$ {'cake' if q == 1 else 'cakes'} the mean profit is ${th(pf[q])}$ tugriks. It can be greater.")
    ln = lambda q: f"${th(s)} \\cdot {dec(ge(q))} = {th(s*ge(q))}$"
    return P(f"Кафе өглөө бүр бялуу хийнэ. Нэг бялууны өртөг ${th(c)}$, зарах үнэ ${th(s)}$ төгрөг, зарагдаагүйг нь хаяна. $X$ нь өдөрт бялуу авахыг хүсэх хүний тоо, хүн бүр нэгийг авна. Ашгийн математик дундаж хамгийн их байхын тулд өдөрт хэдэн бялуу хийх вэ?{dtab(d)}", f"A café bakes cakes every morning. A cake costs ${th(c)}$ tugriks to make and sells for ${th(s)}$ tugriks, and unsold cakes are thrown away. $X$ is the number of people who want a cake that day, one each. How many cakes a day give the greatest expected profit?{dtab(d)}",
             n(b), [(n(q), "not-best", fb(q)) for q in sorted((q for q in pf if q != b), key=lambda q: abs(q - b))],
             (f"$q$ дугаар бялуу зөвхөн $X \\ge q$ үед зарагдана. ${b}$ дугаар бялуу дунджаар {ln(b)} төгрөг оруулж, ${th(c)}$ төгрөгийн өртгөөсөө давна. ${b+1}$ дугаар бялуу {ln(b+1)} төгрөг оруулах тул өртгөө нөхөхгүй.", f"Cake number $q$ is sold only when $X \\ge q$. Cake number ${b}$ brings {ln(b)} tugriks on average, more than its cost of ${th(c)}$ tugriks. Cake number ${b+1}$ brings {ln(b+1)} tugriks, less than it costs."),
             ("Дахиад нэг бялуу хийх нь ашигтай юу? Тэр бялуу зарагдах магадлалыг олоорой.", "Does it pay to bake one more cake? Find the probability that this cake is sold."), [f"{s}*({' + '.join(f'{min(b, x)}*{S(p)}' for x, p in d.items())}) - {c}*{b} > {s}*({' + '.join(f'{min(q, x)}*{S(p)}' for x, p in d.items())}) - {c}*{q}" for q in pf if q != b])


@E_.kind("reverse", 3, [((1,), ("$1$", "$1$")), ((1, 2), ("$1$ эсвэл $2$", "$1$ or $2$")), ((6,), ("$6$", "$6$"))])
def _(lose, t):
    win = [x for x in range(1, 7) if x not in lose]
    s, lp = Q(sum(win), len(lose)), Q(len(lose), 6)
    assert s.q == 1 and sum((0 if x in lose else s + x) for x in range(1, 7)) == 6 * s
    g = f"{F(' + '.join(map(str, win)), 6)} = {t_(Q(sum(win), 6))}"
    first = (sum(win), "count", ("Алдах магадлал $\\frac{1}{6}$ биш, хоёр талд бүх оноогоо алдана.", "The probability of losing is not $\\frac{1}{6}$. Two faces lose everything.")) if len(lose) > 1 else (Q(sum(win), 6), "one-only", ("Энэ нь дунджаар нэмэгдэх оноо. Үүнийг дунджаар алдах оноотой тэнцүүлнэ.", "That is the mean gain. Make it equal to the mean loss."))
    return P(f"Тоглогч $s$ оноотой байна. Одоо зогсвол оноогоо хадгална. Харин шоо шидвэл {t[0]} буухад бүх оноогоо алдаж, бусад тоо буухад тэр тоог оноондоо нэмнэ. $s$ хэд байхад зогсох ба нэг удаа шидэх нь дунджаар ижил вэ?", f"A player has $s$ points. The player may stop and keep them, or roll a die once: {t[1]} loses all the points, and any other number is added to the score. For what $s$ are stopping and rolling once equally good on average?",
             n(s), ws(m_, first, (Q(sum(win), len(win)), "one-only", ("Энэ нь зөвхөн оноо нэмэгдэх үеийн дундаж.", "That is the mean number added when nothing is lost.")), (Q(21, len(lose)), "count", ("Алдах талын тоог ч нэмжээ.", "The losing numbers were added too."))),
             (f"Дунджаар нэмэгдэх нь ${g}$, дунджаар алдах нь ${rat(lp)}s$. Тэнцүү байхад $s = {s}$. Үүнээс бага оноотой бол шидэх, их оноотой бол зогсох нь дээр.", f"The mean gain is ${g}$ and the mean loss is ${rat(lp)}s$. They are equal when $s = {s}$. With fewer points it is better to roll, with more it is better to stop."),
             ("Дунджаар хэдэн оноо нэмэгдэх, хэдэн оноо алдахыг тус тусад нь бичээрэй.", "Write the mean gain and the mean loss separately."), [f"Eq(({'+'.join(f'({s}+{x})' for x in win)})/6, {s})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Дисперс ба стандарт хазайлт", "Variance and standard deviation"),
          ("Дунджаас хазайсан зайг квадрат зэрэгт дэвшүүлээд, магадлалаар нь дундажилна.", "Square the distances from the mean and average them with the probabilities."),
          ("Тархалтын дисперс ба стандарт хазайлтыг олох, жиших, буцааж бодох.", "Find, compare and work back from the variance and the standard deviation of a distribution."),
          ("$\\mu = E(X)$, $\\text{Var}(X) = E(X^2) - \\mu^2$, $\\sigma = \\sqrt{\\text{Var}(X)}$.",) * 2)


def Vs(d):
    m = E(d)
    return dot(*((rat((x - m) ** 2), dec(p)) for x, p in d.items()))


@F_.kind("figure", 1, [{0: ".2", 2: ".3", 4: ".2", 5: ".2", 6: ".1"}, {1: ".5", 3: ".2", 5: ".1", 7: ".2"}, {-4: ".1", 0: ".4", 2: ".3", 4: ".2"}])
def _(d):
    d = pr(d)
    m, v = E(d), V(d)
    assert m.q == 1
    sq = [(x - m) ** 2 for x in d]
    tb = dtab(d, ["$(x - \\mu)^2$", f"${sq[0]}$", *["?"] * (len(d) - 1)])
    w = f"{seq(sq)}. $\\text{{Var}}(X) = {Vs(d)} = {dec(v)}$"
    return P(f"$\\mu = E(X) = {m}$. Хүснэгтийн сүүлийн мөрийг гүйцээж, $\\text{{Var}}(X)$-ийг олоорой.{tb}", f"$\\mu = E(X) = {m}$. Complete the last row of the table and find $\\text{{Var}}(X)$.{tb}",
             d_(v), ws(d_, (sum(abs(x - m) * p for x, p in d.items()), "arith", ("Дунджаас хазайсан зайг квадрат зэрэгт дэвшүүлээгүй байна.", "The distances from the mean were not squared.")), (sum(sq), "no-weights", ("Квадратуудыг магадлалаар нь үржүүлээгүй байна.", "The squares were not multiplied by the probabilities.")), (v + m * m, "no-square")),
             (f"Сүүлийн мөр: {w}.", f"The last row: {w}."),
             (f"$x$ бүрээс ${m}$-{suf(m, 'acc')} хасаад квадрат зэрэгт дэвшүүлээрэй.", f"Take ${m}$ from every $x$ and square the result."), [chkE(d, m), chkE(d, v, "({}-(" + str(m) + "))**2")])


SP = [((".5", ".3", ".2"), (100, 101, 103), (40, 43, 45), (0, 10, 20)), ((".2", ".6", ".2"), (0, 5, 10), (40, 41, 43), (20, 23, 25)), ((".1", ".4", ".5"), (6, 9, 11), (-20, -10, 0), (50, 51, 52))]


@F_.kind("compare", 2, [0, 1, 2])
def _(i):
    ps, *xs = SP[i]
    ds = {k: dict(zip(x, map(Q, ps))) for k, x in zip("ABC", xs)}
    vs = {k: V(d) for k, d in ds.items()}
    o = sorted(vs, key=vs.get)
    assert len(set(vs.values())) == 3 and sorted(ds, key=lambda k: E(ds[k])) == o[::-1]  # the greatest values have the least spread
    ch = lambda *s: "$" + " < ".join(s) + "$"
    tb = lambda w: table([w, *(f"${p}$" for p in map(dec, ps))], [[f"${k}$", *(f"${x}$" for x in d)] for k, d in ds.items()])
    l = ", ".join(f"${k}$: ${dec(v)}$" for k, v in vs.items())
    return P(f"$A$, $B$, $C$ хувьсагч тус бүр гурван утга авна. Хүснэгтийн эхний мөрөнд магадлалыг, дараагийн мөрүүдэд утгуудыг нь бичжээ. $A$, $B$, $C$-г стандарт хазайлт нь багаасаа их рүү байхаар $<$ тэмдгээр холбож бичээрэй.{tb('Магадлал')}", f"Each of the variables $A$, $B$, $C$ takes three values. The first row of the table gives the probabilities and the next rows give the values. Write $A$, $B$, $C$ in a chain with $<$, from the smallest standard deviation to the greatest.{tb('Probability')}",
             ch(*o), [(ch(*o[::-1]), "arith", ("Утга нь том бол хазайлт нь их гэсэн үг биш. Утгууд дунджаасаа хэр хол байгаа нь чухал.", "Great values do not mean a great deviation. What counts is how far the values are from their mean.")), (ch(o[0], o[2], o[1]), "arith", ("Сүүлийн хоёр хувьсагчийн утгуудын хоорондын зайг жишээрэй.", "Compare the distances between the values of the last two variables.")), (ch(o[1], o[0], o[2]), "arith", ("Эхний хоёр хувьсагчийн утгуудын хоорондын зайг жишээрэй.", "Compare the distances between the values of the first two variables."))],
             (f"Магадлал нь ижил тул утгууд хоорондоо хол байх тусам хазайлт их. Дисперсүүд нь {l}. Иймд {ch(*o)}.", f"The probabilities are the same, so the farther apart the values are, the greater the deviation. The variances are {l}. So {ch(*o)}."),
             ("Мөр бүрийн утгууд хоорондоо хэр хол байна вэ?", "How far apart are the values in each row?"), [f"{S(vs[o[0]])} < {S(vs[o[1]])}", f"{S(vs[o[1]])} < {S(vs[o[2]])}", *(chkE(d, vs[k], "({}-(" + S(E(d)) + "))**2") for k, d in ds.items())])


@F_.kind("reverse", 2, [(7, 3), (1, 4), (-2, 5)])
def _(m, s):
    v, a, b = s * s, m - s, m + s
    h = {a: Q(1, 2), b: Q(1, 2)}
    assert V(h) == v and E(h) == m
    T = lambda x, y: f"$({x},\\ {y})$"
    w = f"$\\sigma = \\sqrt{{{v}}} = {s}$. $a = {m} - {s} = {a}$, $b = {m} + {s} = {b}$"
    return P(f"$X$ нь $a$ ба $b$ гэсэн хоёр утга тус бүрийг $\\frac{{1}}{{2}}$ магадлалаар авна, $a < b$. $E(X) = {m}$, $\\text{{Var}}(X) = {v}$ бол $a$ ба $b$-г олж, $(a,\\ b)$ хэлбэрээр бичээрэй.", f"$X$ takes two values $a$ and $b$, each with probability $\\frac{{1}}{{2}}$, and $a < b$. $E(X) = {m}$ and $\\text{{Var}}(X) = {v}$. Find $a$ and $b$ and write them as $(a,\\ b)$.",
             T(a, b), [(T(m - v, m + v), "no-root", (f"Утгууд дунджаас ${v}$ биш, $\\sqrt{{{v}}}$ зайтай.", f"The values are not ${v}$ but $\\sqrt{{{v}}}$ away from the mean.")), (T(-s, s), "count", ("Энэ нь дунджаас хазайсан зай. Дунджийг нэмнэ.", "Those are the distances from the mean. Add the mean.")), (T(m, m + s), "count", (f"Дундаж нь ${m}$ байхын тулд хоёр утга түүний хоёр талд байна.", f"For the mean to be ${m}$ the two values must lie on both sides of it."))],
             (f"Магадлал тэнцүү тул хоёр утга дунджаас ижил зайтай. Энэ зай нь {w}.", f"The probabilities are equal, so both values are equally far from the mean. The distance is {w}."),
             ("Хоёр утга дунджаас хэр зайтай вэ? Энэ зайны квадрат хэдтэй тэнцүү вэ?", "How far are the two values from the mean? What is the square of this distance?"), [f"Eq(({a}+({b}))/2, {m})", f"Eq((({a}-({m}))**2+({b}-({m}))**2)/2, {v})"])


@F_.kind("multi-step", 3, [{3: ".5", 7: ".5"}, {2: ".25", 4: ".5", 6: ".25"}, {1: ".2", 5: ".6", 9: ".2"}])
def _(d):
    d = pr(d)
    m, v = E(d), V(d)
    ea = v + m * m
    w1 = f"$E(X) = {t_(m)}$, $(E(X))^2 = {t_(m*m)}$. $E(X^2) = {dot(*((x * x, dec(p)) for x, p in d.items()))} = {t_(ea)}$"
    w2 = f"${t_(ea)} - {t_(m*m)} = {t_(v)}$"
    return P(f"Машин $X$ см талтай квадрат хавтан зүснэ. Хүснэгтэд $X$-ийн тархалтыг өгөв. Хавтангийн талбайн математик дундаж нь $E(X)$ см талтай квадратын талбайгаас хэдэн квадрат сантиметрээр их вэ?{dtab(d)}", f"A machine cuts square tiles with side $X$ cm. The table gives the distribution of $X$. By how many square centimetres is the expected area of a tile greater than the area of the square with side $E(X)$ cm?{dtab(d)}",
             m_(v), ws(m_, (0, "arith", ("$E(X^2)$ ба $(E(X))^2$ тэнцүү биш. Хавтан бүрийн талбайг тусад нь бодоорой.", "$E(X^2)$ and $(E(X))^2$ are not equal. Work out the area of each tile separately.")), (ea, "no-square", ("Энэ нь талбайн математик дундаж. Нөгөө квадратын талбайг хасаагүй байна.", "That is the expected area. The area of the other square was not subtracted.")), (m * m, "count", ("Энэ нь дундаж талтай квадратын талбай.", "That is the area of the square with the mean side."))),
             (f"{w1}. Ялгавар {w2}, энэ нь яг $\\text{{Var}}(X)$.", f"{w1}. The difference is {w2}, which is exactly $\\text{{Var}}(X)$."),
             ("Талбайн дунджийг хавтан бүрийн талбайгаар бодоорой.", "Find the mean area from the areas of the tiles."), [chkE(d, ea, "{}**2"), f"Eq({S(ea)} - {S(m)}**2, {S(v)})"])


@F_.kind("reverse", 3, [(2, 8, 5), (0, 10, 9), (1, 5, 3)])
def _(a, b, v):
    h = b - a
    r = [p for p in (Q(k, 60) for k in range(61)) if V({a: 1 - p, b: p}) == v]
    assert len(r) == 2 and sum(r) == 1
    w = Q(v, h * h)
    miss = ("Нөгөө утгыг орхижээ. Хоёр магадлал байраа солиход дисперс хэвээр үлдэнэ.", "The other value is missing. When the two probabilities change places, the variance stays the same.")
    sh = (f"Хоёр утгаас ${a}$-{suf(a, 'acc')} хасаж $0$ ба ${h}$ болгоход дисперс өөрчлөгдөхгүй. ", f"Taking ${a}$ from both values gives $0$ and ${h}$ and does not change the variance. ") if a else ("", "")
    eq = f"${h*h}p - ({h}p)^2 = {h*h}p(1 - p) = {v}$. $p^2 - p + {rat(w)} = 0$"
    return P(f"$X$ зөвхөн ${a}$ ба ${b}$ гэсэн хоёр утга авна. $\\text{{Var}}(X) = {v}$. {Pk(b, 'gen')} боломжит хоёр утгыг хялбарчилсан бутархайгаар, багаас нь эхлэн бичээрэй.", f"$X$ takes only the two values ${a}$ and ${b}$. $\\text{{Var}}(X) = {v}$. Write both possible values of $P(X = {b})$ as fractions in lowest terms, the smaller one first.",
             seq(r), [(seq(r[:1]), "count", miss), (seq(r[1:]), "count", miss), (seq([w, 1 - w]), "arith", (f"$p(1 - p) = {rat(w)}$ гэдгээс $p$ нь ${rat(w)}$ гэж гарахгүй. Квадрат тэгшитгэлийг бодоорой.", f"$p(1 - p) = {rat(w)}$ does not mean that $p$ is ${rat(w)}$. Solve the quadratic equation."))],
             (f"$P(X = {b}) = p$ гэе. {sh[0]}Дисперс нь {eq}, эндээс $p = {rat(r[0])}$ эсвэл $p = {rat(r[1])}$.", f"Let $P(X = {b}) = p$. {sh[1]}The variance is {eq}, so $p = {rat(r[0])}$ or $p = {rat(r[1])}$."),
             (f"$P(X = {b}) = p$ гээд $E(X)$ ба $E(X^2)$-ийг $p$-ээр илэрхийлээрэй.", f"Let $P(X = {b}) = p$ and write $E(X)$ and $E(X^2)$ in terms of $p$."), [f"Eq({a}**2*(1-{S(p)})+{b}**2*{S(p)}-({a}*(1-{S(p)})+{b}*{S(p)})**2, {v})" for p in r])


@F_.kind("figure", 3, [{0: ".1", 1: ".2", 2: ".4", 3: ".2", 4: ".1"}, {0: ".2", 1: ".1", 2: ".4", 3: ".1", 4: ".2"}, {0: ".4", 1: ".4", 2: ".1", 4: ".1"}])
def _(d):
    d = pr(d)
    m, v = E(d), V(d)
    ins = [x for x in d if (x - m) ** 2 < v]
    r = sum(d[x] for x in ins)
    assert m.q == 1 and 1 < v < 4 and all((x - m) ** 2 != v for x in d)
    w = f"$E(X) = {m}$, $\\text{{Var}}(X) = {Vs(d)} = {dec(v)}$."
    s = f"${', '.join(map(str, ins))}$", f"${' + '.join(dec(d[x]) for x in ins)} = {dec(r)}$"
    return P("Зурагт $X$-ийн тархалтыг харуулав. $X$-ийн математик дунджаас хазайсан зай нэг стандарт хазайлтаас бага байх магадлалыг аравтын бутархайгаар бичээрэй.", "The graph shows the distribution of $X$. Write as a decimal the probability that $X$ is less than one standard deviation away from its expected value.",
             d_(r), ws(d_, (d[int(m)], "one-only", ("Энэ нь зөвхөн дундажтай тэнцүү байх магадлал.", "That is only the probability of being equal to the mean.")), (1, "count", ("Дунджаас хэт хол утгыг ч оруулжээ. $\\sigma$-г олж шалгаарай.", "Values too far from the mean were included. Find $\\sigma$ and check.")), (1 - r, "count", ("Энэ нь дунджаас нэг стандарт хазайлтаас хол байх магадлал.", "That is the probability of being more than one standard deviation away.")), (r - d[ins[-1]], "count", (f"$x = {ins[-1]}$ утгыг орхижээ.", f"The value $x = {ins[-1]}$ was left out."))),
             (f"{w} $\\sigma = \\sqrt{{{dec(v)}}}$ нь $1$ ба $2$-ын хооронд. Тохирох утгууд {s[0]}, магадлал нь {s[1]}.", f"{w} $\\sigma = \\sqrt{{{dec(v)}}}$ is between $1$ and $2$. The values that fit are {s[0]}, with the probability {s[1]}."),
             ("$\\sigma$-г нарийн бодох шаардлагагүй. Аль хоёр бүхэл тооны хооронд байгааг олоорой.", "You do not need $\\sigma$ exactly. Find the two whole numbers it lies between."), [chkE(d, m), chkE(d, v, "({}-" + str(m) + ")**2"), f"1 < {S(v)}", f"{S(v)} < 4", f"Eq({' + '.join(S(d[x]) for x in ins)}, {S(r)})"], fig=distbars(d))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Хувьсагчдыг нийлүүлэх", "Combining random variables"),
         ("Нийлбэрийн математик дундаж үргэлж нэмэгдэнэ. Дисперс нэмэгдэхийн тулд хувьсагчид хараат бус байх хэрэгтэй.", "Expected values always add. For variances to add, the variables should be independent."),
         ("$aX + b$ болон $X + Y$ хувьсагчийн дундаж ба дисперсийг олох, тоог хэсгүүдэд задлах.", "Find the mean and the variance of $aX + b$ and $X + Y$, and split a count into parts."),
         ("$E(aX + b) = aE(X) + b$, $\\sigma_{aX + b} = |a|\\sigma_X$, $E(X + Y) = E(X) + E(Y)$. Хараат бус бол $\\text{Var}(X \\pm Y) = \\text{Var}(X) + \\text{Var}(Y)$.", "$E(aX + b) = aE(X) + b$, $\\sigma_{aX + b} = |a|\\sigma_X$, $E(X + Y) = E(X) + E(Y)$. If independent, $\\text{Var}(X \\pm Y) = \\text{Var}(X) + \\text{Var}(Y)$."))


@G.kind("multi-step", 1, [(list(range(1, 10)), 4), ([2, 3, 5, 10], 3), ([1, 1, 4, 6, 8], 2)])
def _(c, k):
    v, m = E(tally(combinations(range(len(c)), k), lambda o: sum(c[i] for i in o))), Q(sum(c), len(c))
    assert v == k * m
    l = ", ".join(f"${x}$" for x in c)
    st = (f"{l} гэсэн тоотой ${len(c)}$ картаас", f"There are ${len(c)}$ cards with the numbers {l}") if len(c) < 9 else (f"$1$-ээс ${len(c)}$ хүртэл дугаарласан ${len(c)}$ картаас", f"There are ${len(c)}$ cards numbered from $1$ to ${len(c)}$")
    return P(f"{st[0]} ${k}$ картыг зэрэг таамгаар авав. Авсан картуудын тоонуудын нийлбэрийн математик дунджийг олоорой.", f"{st[1]}. ${k}$ of them are taken at random at the same time. Find the expected sum of the numbers on them.",
             n(v), ws(n, (m, "one-only", ("Энэ нь нэг картын тооны математик дундаж.", "That is the expected number on one card.")), (sum(c), "count", ("Энэ нь бүх картын нийлбэр.", "That is the sum on all the cards.")), (sum(sorted(c)[-k:]), "most-likely", ("Энэ нь боломжит хамгийн их нийлбэр.", "That is the greatest sum that can happen."))),
             (f"Авсан карт тус бүрийн тооны математик дундаж ${F(sum(c), len(c))} = {rat(m)}$. Нийлбэрийнх нь ${k} \\cdot {rat(m)} = {rat(v)}$.", f"Each card taken has the expected number ${F(sum(c), len(c))} = {rat(m)}$. For the sum it is ${k} \\cdot {rat(m)} = {rat(v)}$."),
             ("Нийлбэрийн тархалтыг гаргах хэрэггүй. Карт бүрийн дунджийг нэмээрэй.", "There is no need for the distribution of the sum. Add the means of the single cards."), [f"Eq({k}*({'+'.join(map(str, c))})/{len(c)}, {S(v)})"])


@G.kind("find-the-mistake", 1, [(1500, 2000, "2", ("Анужин", "Anujin"), ("Таксины $X$ км замын төлбөр $Y = 1500X + 2000$ төгрөг.", "A taxi ride of $X$ km costs $Y = 1500X + 2000$ tugriks.")), (800, 3000, "3", ("Дөлгөөн", "Dulguun"), ("$X$ кг ачаа хүргэх төлбөр $Y = 800X + 3000$ төгрөг.", "Delivering $X$ kg of goods costs $Y = 800X + 3000$ tugriks.")), (-8, 50, "0.5", ("Энхлэн", "Enkhlen"), ("Машин $X$ цаг явсны дараа саванд нь $Y = 50 - 8X$ литр бензин үлдэнэ.", "After a car has driven for $X$ hours, $Y = 50 - 8X$ litres of petrol are left in its tank."))])
def _(a, b, ss, nm, st):
    s = Q(ss)
    r, w = abs(a) * s, a * s + b
    assert V({a * (4 - s) + b: Q(1, 2), a * (4 + s) + b: Q(1, 2)}) == r * r  # an X with this deviation
    work = f"{a} \\cdot {ss} + {b} = {rat(w)}" if a > 0 else f"{b} - {-a} \\cdot {ss} = {rat(w)}"
    return P(f"{st[0]} $X$-ийн стандарт хазайлт ${ss}$. {nm[0]} $Y$-ийн стандарт хазайлтыг ${work}$ гэж олжээ. Алдааг засаж, $Y$-ийн стандарт хазайлтыг олоорой.", f"{st[1]} The standard deviation of $X$ is ${ss}$. {nm[1]} found the standard deviation of $Y$ as ${work}$. Correct the mistake and find the standard deviation of $Y$.",
             n(r), ws(m_, (w, "pupil", (f"Тогтмол ${b}$ нь бүх утгыг ижил хэмжээгээр шилжүүлдэг тул утгуудын хоорондын зайг өөрчлөхгүй.", f"The constant ${b}$ moves every value by the same amount, so it does not change the distances between them.")), (s, "count", ("Энэ нь $X$-ийн хазайлт. Үржүүлэгч нь зайг бас өөрчилнө.", "That is the deviation of $X$. The factor changes the distances too.")), (b, "count", ("Энэ нь томьёоны тогтмол. Хазайлтад нөлөөлөхгүй.", "That is the constant of the formula. It has no effect on the deviation."))),
             (f"Тогтмол ${b}$ хазайлтыг өөрчлөхгүй, үржүүлэгч нь модулиараа үйлчилнэ: $\\sigma_Y = {abs(a)} \\cdot {ss} = {rat(r)}$.", f"The constant ${b}$ does not change the deviation, and the factor acts by its absolute value: $\\sigma_Y = {abs(a)} \\cdot {ss} = {rat(r)}$."),
             ("Бүх утгыг ижил тоогоор шилжүүлбэл тархалт өргөсөх үү?", "Does a distribution get wider when every value moves by the same number?"), [f"Eq(sqrt(((({a})*(4-{S(s)})-({a})*4)**2 + (({a})*(4+{S(s)})-({a})*4)**2)/2), {r})"])


JT = [[[".1", ".2", "0"], [".1", ".3", ".1"], ["0", ".1", ".1"]], [[".1", ".1", ".1"], [".1", ".1", ".2"], ["0", ".1", ".2"]], [["0", ".2", ".2"], [".1", ".2", ".1"], [".2", "0", "0"]]]


@G.kind("figure", 2, [0, 1, 2])
def _(i):
    t = [[Q(c) for c in r] for r in JT[i]]
    R_, K = [sum(r) for r in t], [sum(t[a][b] for a in range(3)) for b in range(3)]
    ex, ey = E(dict(enumerate(R_))), E(dict(enumerate(K)))
    v = sum((a + b) * t[a][b] for a in range(3) for b in range(3))
    assert v == ex + ey and v != 2
    tb = table([" ", "$Y = 0$", "$Y = 1$", "$Y = 2$"], [[f"$X = {a}$", *(f"${dec(c)}$" for c in t[a])] for a in range(3)])
    l = lambda P_: f"${',{} '.format(chr(92)).join(dec(p) for p in P_)}$"
    e = lambda s, P_, m: f"$E({s}) = {dec(P_[1])} + 2 \\cdot {dec(P_[2])} = {dec(m)}$"
    end = f"$E(X + Y) = {dec(ex)} + {dec(ey)} = {dec(v)}$"
    return P(f"Баг эхний хагаст $X$, хоёрдугаар хагаст $Y$ гоол оруулна. Хүснэгтийн нүд бүрд хоёр утга зэрэг гарах магадлалыг бичжээ. Тоглолтод оруулах нийт гоолын математик дунджийг олоорой.{tb}", f"A team scores $X$ goals in the first half and $Y$ goals in the second. Each cell of the table gives the probability of the two values together. Find the expected number of goals in the whole match.{tb}",
             d_(v), ws(d_, (ex, "one-only", ("Энэ нь зөвхөн эхний хагасын гоолын математик дундаж.", "That is the expected number of goals in the first half only.")), (2, "no-weights", ("Энэ нь бүх нүдийг адил боломжтой гэж үзсэн хариу.", "That takes all the cells as equally likely.")), (ey, "one-only", ("Энэ нь зөвхөн хоёрдугаар хагасын гоолын математик дундаж.", "That is the expected number of goals in the second half only."))),
             (f"Мөрүүдийн нийлбэр {l(R_)} тул {e('X', R_, ex)}. Багануудын нийлбэр {l(K)} тул {e('Y', K, ey)}. {end}.", f"The rows add to {l(R_)}, so {e('X', R_, ex)}. The columns add to {l(K)}, so {e('Y', K, ey)}. {end}."),
             ("Мөр бүрийг нэмбэл $X$-ийн, багана бүрийг нэмбэл $Y$-ийн тархалт гарна.", "Adding along the rows gives the distribution of $X$, adding down the columns gives that of $Y$."), [f"Eq({' + '.join(f'{a+b}*{S(t[a][b])}' for a in range(3) for b in range(3))}, {S(v)})"])


@G.kind("direct", 2, [(3, 4, "-"), (12, 5, "+"), (8, 6, "-")])
def _(a, b, o):
    v = a * a + b * b
    r = int(v ** .5)
    d = {}
    for x, y in product((-a, a), (-b, b)):
        t = x - y if o == "-" else x + y
        d[t] = d.get(t, 0) + Q(1, 4)
    assert V(d) == r * r == v
    w = f"$\\text{{Var}}(X {o} Y) = {a}^2 + {b}^2 = {v}$, $\\sigma = \\sqrt{{{v}}} = {r}$."
    return P(f"$X$ ба $Y$ хараат бус. Тэдний стандарт хазайлт ${a}$ ба ${b}$. $X {o} Y$ хувьсагчийн стандарт хазайлтыг олоорой.", f"$X$ and $Y$ are independent, with standard deviations ${a}$ and ${b}$. Find the standard deviation of $X {o} Y$.",
             n(r), ws(n, (a + b, "arith", ("Стандарт хазайлтууд биш, дисперсүүд нэмэгдэнэ.", "It is the variances that add, not the standard deviations.")), (abs(a - b), "arith", ("Стандарт хазайлтыг хооронд нь хасдаггүй. Дисперсүүдийг нэмнэ.", "Standard deviations are not subtracted. The variances are added.")), (v, "no-root")),
             (w + (" Ялгаврын дисперс ч нийлбэрээр олдоно." if o == "-" else ""), w + (" The variance of a difference is a sum as well." if o == "-" else "")),
             ("Эхлээд дисперсүүдийг нь олоорой.", "Find the variances first."), [f"Eq(sqrt({a}**2 + {b}**2), {r})"])


_DEP = ("$X$ ба $Y$ хараат бус биш тул дисперсүүдийг нэмж болохгүй.", "$X$ and $Y$ are not independent, so the variances cannot be added.")
_C7 = ("Тогтмол $7$ дисперст нөлөөлөхгүй.", "The constant $7$ has no effect on the variance.")
OPP = [("X + Y", 1, 1, "7", 0, [(Q(35, 6), "arith", _DEP), (7, "count", ("Энэ нь $X + Y$-ийн утга. Дисперс нь хэлбэлзлийг хэмжинэ.", "That is the value of $X + Y$. The variance measures how much it varies.")), (Q(35, 12), "one-only", ("Энэ нь зөвхөн нэг талын тооны дисперс.", "That is the variance of one face only."))]),
       ("X - Y", 1, -1, "2X - 7", 2, [(Q(35, 6), "arith", _DEP), (0, "arith", ("Дисперсүүдийг хасаж болохгүй. $X - Y$ нь янз бүрийн утга авна.", "The variances are not subtracted. $X - Y$ takes different values.")), (Q(35, 3) - 7, "arith", _C7)]),
       ("2X + Y", 2, 1, "X + 7", 1, [(Q(175, 12), "arith", ("$4\\text{Var}(X) + \\text{Var}(Y)$ томьёо хараат бус хувьсагчид зориулагдсан.", "The formula $4\\text{Var}(X) + \\text{Var}(Y)$ is for independent variables.")), (Q(35, 4), "arith", ("$2\\text{Var}(X) + \\text{Var}(Y)$ гэж боджээ. $Y$-ийг $X$-ээр илэрхийлээрэй.", "That is $2\\text{Var}(X) + \\text{Var}(Y)$. Write $Y$ in terms of $X$.")), (Q(35, 12) + 7, "arith", _C7)])]


@G.kind("explain", 3, [0, 1, 2])
def _(i):
    t, a, b, s, k, bad = OPP[i]
    v = V(tally(range(1, 7), lambda x: a * x + b * (7 - x)))
    assert v == k * k * Q(35, 12)
    w = ("Энэ нь үргэлж ижил тоо тул дисперс нь $0$.", "This is always the same number, so the variance is $0$.") if not k else (f"$\\text{{Var}}({s}) = " + (f"2^2 \\cdot \\frac{{35}}{{12}} = {rat(v)}$." if k == 2 else f"\\text{{Var}}(X) = {rat(v)}$."),) * 2
    vals = [f"({a}*{x}+({b})*(7-{x}))" for x in range(1, 7)]
    ask = (f"$\\text{{Var}}({t})$-г олоорой.", f"Find $\\text{{Var}}({t})$.") if v.q == 1 else (f"$\\text{{Var}}({t})$-г хялбарчилсан бутархайгаар бичээрэй.", f"Write $\\text{{Var}}({t})$ as a fraction in lowest terms.")
    return P(f"Шооны эсрэг талуудын тоонуудын нийлбэр $7$. Шоо шидэхэд дээд талд буусан тоо $X$, ширээнд тулсан доод талынх нь $Y$. $\\text{{Var}}(X) = \\text{{Var}}(Y) = \\frac{{35}}{{12}}$. {ask[0]}", f"Opposite faces of a die add to $7$. A die is rolled. $X$ is the number on top and $Y$ is the number on the bottom, touching the table. $\\text{{Var}}(X) = \\text{{Var}}(Y) = \\frac{{35}}{{12}}$. {ask[1]}",
             n(v), ws(n, *bad), (f"$Y = 7 - X$ тул ${t} = {s}$. {w[0]}", f"$Y = 7 - X$, so ${t} = {s}$. {w[1]}"),
             ("$X$ мэдэгдвэл $Y$ бас мэдэгдэнэ. $Y$-ийг $X$-ээр илэрхийлээрэй.", "Once $X$ is known, $Y$ is known. Write $Y$ in terms of $X$."), [f"Eq(({' + '.join(x + '**2' for x in vals)})/6 - (({' + '.join(vals)})/6)**2, {S(v)})"])


@G.kind("multi-step", 3, [(2, 3, "GBBGB"), (3, 3, "GGBGBB"), (4, 6, "BGBBGGBBGB")])
def _(g, b, ex):
    k = g + b
    cnt = lambda o: sum(x != y for x, y in zip(o, o[1:]))
    assert ex.count("G") == g and len(ex) == k
    v, q = E(tally(combinations(range(k), g), lambda c: cnt([i in c for i in range(k)]))), Q(2 * g * b, k * (k - 1))
    assert v == (k - 1) * q
    sl = lambda G_, B_: slots([G_ if c == "G" else B_ for c in ex])
    w = f"$2 \\cdot {F(g, k)} \\cdot {F(b, k-1)} = {rat(q)}$", f"$E(N) = {k-1} \\cdot {rat(q)} = {rat(v)}$"
    return P(f"${g}$ охин (О), ${b}$ хөвгүүн (Х) таамгаар эгнэн зогсоно. $N$ нь зэрэгцэн зогссон охин, хөвгүүний хосын тоо. Жишээлбэл зургийн эгнээнд $N = {cnt(ex)}$. $E(N)$-ийг олоорой.", f"${g}$ girls (G) and ${b}$ boys (B) stand in a row in random order. $N$ is the number of places where a girl and a boy stand next to each other. For example, in the row in the figure $N = {cnt(ex)}$. Find $E(N)$.",
             n(v), ws(n, (q, "one-only", ("Энэ нь тодорхой хоёр зэрэгцээ байранд охин, хөвгүүн хоёр таарах магадлал. Ийм байрны хосын тоогоор үржүүлнэ.", "That is the probability that two given places next to each other hold a girl and a boy. Multiply by the number of such pairs of places.")), (v / 2, "count", ("Охин зүүн талд, эсвэл хөвгүүн зүүн талд байж болно. Энэ хоёрын нэгийг л тооцжээ.", "The girl can be on the left or the boy can. Only one of the two cases was counted.")), (k * q, "count", (f"${k}$ хүний эгнээнд зэрэгцээ байрны хос ${k-1}$ байна.", f"In a row of ${k}$ there are ${k-1}$ pairs of neighbouring places."))),
             (f"Зэрэгцээ хоёр байранд охин, хөвгүүн таарах магадлал {w[0]}. Ийм ${k-1}$ хос байр бий. {w[1]}.", f"Two neighbouring places hold a girl and a boy with probability {w[0]}. There are ${k-1}$ such pairs of places. {w[1]}."),
             ("Зэрэгцээ байрны хос бүрд охин, хөвгүүн таарвал $1$, үгүй бол $0$ гэсэн тоо өгөөд нэмээрэй.", "Give every pair of neighbouring places the number $1$ if it holds a girl and a boy and $0$ if not, and add."), [f"Eq({k-1}*2*Rational({g},{k})*Rational({b},{k-1}), {S(v)})"], fig=(sl("О", "Х")[0], sl("G", "B")[1]))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Тархалтын функц", "The distribution function"),
         ("$F(x)$ нь $X$ хувьсагч $x$-ээс ихгүй байх магадлал.", "$F(x)$ is the probability that $X$ is at most $x$."),
         ("$F(x)$-ийг хүснэгт, график, томьёогоор уншиж, завсрын магадлал ба тархалтыг олох.", "Read $F(x)$ from a table, a graph or a formula and find probabilities of intervals and the distribution."),
         ("$F(x) = P(X \\le x)$, $P(a < X \\le b) = F(b) - F(a)$, $F$-ийн $x$ дээрх үсрэлт нь $P(X = x)$.", "$F(x) = P(X \\le x)$, $P(a < X \\le b) = F(b) - F(a)$, and the jump of $F$ at $x$ is $P(X = x)$."))


def Ft(Fv):
    return table(["$x$", *(f"${x}$" for x in Fv)], [row(Fv, name="$F(x)$")])


def unF(Fv):
    d, last = {}, Q(0)
    for x, p in Fv.items():
        d[x], last = Q(p) - last, Q(p)
    E(d)
    return d


@H.kind("direct", 1, [({1: ".1", 2: ".35", 3: ".6", 4: ".85", 5: "1"}, 2, 4), ({0: ".25", 1: ".4", 2: ".7", 3: ".9", 4: "1"}, 1, 2), ({2: ".05", 3: ".2", 4: ".45", 5: ".8", 6: "1"}, 4, 6)])
def _(Fv, a, b):
    Fv = pr(Fv)
    d = unF(Fv)
    r = sum(p for x, p in d.items() if a <= x <= b)
    assert r == Fv[b] - Fv[a - 1]
    return P(f"$X$-ийн бүх утга ба тархалтын функц $F(x) = P(X \\le x)$-ийн утгуудыг хүснэгтэд өгөв. $P({a} \\le X \\le {b})$-{suf(b, 'acc')} олоорой.{Ft(Fv)}", f"The table gives all the values of $X$ with its distribution function $F(x) = P(X \\le x)$. Find $P({a} \\le X \\le {b})$.{Ft(Fv)}",
             d_(r), ws(d_, (Fv[b] - Fv[a], "end-point", (f"$F({b}) - F({a})$ ялгаварт $X = {a}$ тохиолдол ороогүй.", f"$F({b}) - F({a})$ leaves out the case $X = {a}$.")), (Fv[b], "cumulative", (f"Энэ нь $P(X \\le {b})$. ${a}$-{suf(a, 'abl')} бага утгуудыг хасаагүй байна.", f"That is $P(X \\le {b})$. The values below ${a}$ were not taken away.")), (d[b], "one-only", (f"Энэ нь зөвхөн $P(X = {b})$.", f"That is only $P(X = {b})$.")), (d[a], "one-only", (f"Энэ нь зөвхөн $P(X = {a})$.", f"That is only $P(X = {a})$."))),
             (f"${a}$ өөрөө орох тул ${a-1}$ хүртэлхийг хасна: $F({b}) - F({a-1}) = {dec(Fv[b])} - {dec(Fv[a-1])} = {dec(r)}$.", f"${a}$ itself belongs, so take away everything up to ${a-1}$: $F({b}) - F({a-1}) = {dec(Fv[b])} - {dec(Fv[a-1])} = {dec(r)}$."),
             (f"${b}$ хүртэлх магадлалаас ямар утгуудыг нь хасах вэ?", f"Which values have to be taken away from everything up to ${b}$?"), [f"Eq({S(Fv[b])} - {S(Fv[a-1])}, {S(r)})", f"Eq({' + '.join(S(p) for x, p in d.items() if a <= x <= b)}, {S(r)})"])


@H.kind("figure", 2, [{1: ".2", 2: ".5", 4: "1"}, {0: ".3", 2: ".4", 3: ".8", 5: "1"}, {1: ".1", 3: ".6", 4: ".7", 5: "1"}])
def _(Fv):
    Fv = pr(Fv)
    d = unF(Fv)
    m, xs, lo, hi = E(d), list(Fv), -1, 6
    ends = [*xs[1:], hi]
    fig = plane(x=(lo, hi), y=(0, 1.1), paths=[[(lo, 0), (xs[0], 0)], *([(x, float(Fv[x])), (e, float(Fv[x]))] for x, e in zip(xs, ends))], points=[(x, float(Fv[x])) for x in xs], open=[(x, float(Fv[x] - d[x])) for x in xs], data=True, xStep=1, yStep=.1, xLabel="x", yLabel="F(x)")
    ps = ", ".join(f"$P(X = {x}) = {dec(p)}$" for x, p in d.items())
    top = max(d, key=d.get)
    return P("Зурагт $X$-ийн тархалтын функц $F(x) = P(X \\le x)$-ийн графикийг өгөв. $E(X)$-ийг олоорой.", "The graph shows the distribution function $F(x) = P(X \\le x)$ of $X$. Find $E(X)$.",
             d_(m), ws(m_, (sum(x * p for x, p in Fv.items()), "cumulative", ("$F$-ийн утгуудыг магадлал болгон авчээ. Магадлал нь үсрэлтийн өндөр.", "The values of $F$ were taken as probabilities. A probability is the height of a jump.")), (Q(sum(xs), len(xs)), "no-weights"), (top, "most-likely"), (max(xs), "most-likely", ("Энэ нь хамгийн их утга.", "That is the greatest value."))),
             (f"Үсрэлтүүд: {ps}. $E(X) = {Es(d)} = {dec(m)}$.", f"The jumps: {ps}. $E(X) = {Es(d)} = {dec(m)}$."),
             ("Шат бүрийн өндөр юуг илэрхийлэх вэ?", "What does the height of each step mean?"), [chkE(d, m)], fig=(fig, fig))


@H.kind("reverse", 2, [(0, 20, ".15"), (5, 15, ".3"), (-4, 6, ".1")])
def _(a, b, q):
    q = Q(q)
    c = b - q * (b - a)
    assert c.q == 1 and 1 - Q(c - a, b - a) == q
    e, st = (2, 1) if b - a <= 10 else (5, 5)
    fig = plane(x=(a - e, b + e), y=(0, 1.2), paths=[[(a - e, 0), (a, 0), (b, 1), (b + e, 1)]], data=True, xStep=st, yStep=.2, xLabel="x", yLabel="F(x)")
    fr = lambda x: F(f"{x} {'-' if a > 0 else '+'} {abs(a)}" if a else x, b - a)
    w = f"$F(c) = 1 - {dec(q)} = {dec(1-q)}$", f"$F(x) = {fr('x')}$. ${fr('c')} = {dec(1-q)}$"
    return P(f"Зурагт $X$-ийн тархалтын функц $F(x)$-ийн графикийг өгөв. ${a}$ ба ${b}$-{suf(b, 'gen')} хооронд график шулуун. $P(X > c) = {dec(q)}$ байх $c$ тоог олоорой.", f"The graph shows the distribution function $F(x)$ of $X$. Between ${a}$ and ${b}$ it is a straight line. Find the number $c$ for which $P(X > c) = {dec(q)}$.",
             n(c), ws(m_, (a + q * (b - a), "count", (f"Энэ тоонд $P(X \\le c) = {dec(q)}$ байна.", f"For this number $P(X \\le c) = {dec(q)}$.")), (Q(a + b, 2), "arith", ("Энэ тооноос их байх магадлал $0.5$.", "The probability of being above this number is $0.5$.")), (b, "count", (f"$P(X > {b}) = 0$.",) * 2)),
             (f"{w[0]}. График ${a}$ ба ${b}$-{suf(b, 'gen')} хооронд шулуун: {w[1]}, $c = {c}$.", f"{w[0]}. Between ${a}$ and ${b}$ the graph is a straight line: {w[1]}, so $c = {c}$."),
             ("$P(X > c)$-г $F(c)$-ээр илэрхийлээрэй.", "Write $P(X > c)$ with the help of $F(c)$."), [f"Eq(1 - ({c} - ({a}))/Integer({b} - ({a})), {S(q)})"], fig=(fig, fig))


FF = [("\\frac{x^2}{25}", lambda x: Q(x * x, 25), 5, 4), ("\\frac{x(x + 1)}{42}", lambda x: Q(x * (x + 1), 42), 6, 5), ("\\frac{x^3}{64}", lambda x: Q(x ** 3, 64), 4, 3)]


@H.kind("recall", 2, [0, 1, 2])
def _(i):
    t, f, k, m = FF[i]
    r = unF({x: f(x) for x in range(1, k + 1)})[m]
    return P(f"$X$ нь $1$-ээс ${k}$ хүртэлх бүхэл утга авна. Эдгээр утга дээр тархалтын функц нь $F(x) = {t}$. {Pk(m)} хялбарчилсан бутархайгаар бичээрэй.", f"$X$ takes the whole values from $1$ to ${k}$. At these values its distribution function is $F(x) = {t}$. Write $P(X = {m})$ as a fraction in lowest terms.",
             n(r), ws(n, (f(m), "cumulative", (f"Энэ нь $F({m}) = P(X \\le {m})$.", f"That is $F({m}) = P(X \\le {m})$.")), (Q(1, k), "equal-values", ("Утгууд адил боломжтой биш. $F$-ийн үсрэлтүүд өөр өөр.", "The values are not equally likely. The jumps of $F$ differ.")), (1 - f(m), "count", (f"Энэ нь $P(X > {m})$.", f"That is $P(X > {m})$.")), (f(m - 1), "cumulative", (f"Энэ нь $F({m-1})$.", f"That is $F({m-1})$."))),
             (f"$P(X = {m}) = F({m}) - F({m-1}) = {rat(f(m))} - {rat(f(m-1))} = {rat(r)}$.",) * 2,
             (f"$P(X \\le {m})$-{suf(m, 'abl')} $P(X \\le {m-1})$-{suf(m-1, 'acc')} хасахад юу үлдэх вэ?", f"What is left when $P(X \\le {m-1})$ is taken away from $P(X \\le {m})$?"), [f"Eq({S(f(m))} - {S(f(m-1))}, {S(r)})", f"Eq({S(f(k))}, 1)"])


@H.kind("find-the-mistake", 2, [({0: ".1", 1: ".3", 2: ".55", 3: ".9", 4: "1"}, 3, True, ("Тэлмэн", "Telmen")), ({1: ".15", 2: ".4", 3: ".7", 4: ".95", 5: "1"}, 4, False, ("Солонго", "Solongo")), ({2: ".2", 3: ".45", 4: ".6", 5: ".85", 6: "1"}, 4, True, ("Бямба", "Byamba"))])
def _(Fv, a, ge, nm):
    Fv = pr(Fv)
    d = unF(Fv)
    s, r, w, wt = ("\\ge", 1 - Fv[a - 1], 1 - Fv[a], f"1 - F({a})") if ge else ("<", Fv[a - 1], Fv[a], f"F({a})")
    ok = [p for x, p in d.items() if (x >= a if ge else x < a)]
    assert r == sum(ok)
    ev = f"P(X {s} {a})"
    return P(f"$F(x) = P(X \\le x)$. $X$ нь зөвхөн хүснэгтийн утгуудыг авна. {nm[0]} ${ev} = {wt} = {dec(w)}$ гэж бичжээ. Алдааг засаж, ${ev}$-{suf(a, 'gen')} зөв утгыг олоорой.{Ft(Fv)}", f"$F(x) = P(X \\le x)$, and $X$ takes only the values in the table. {nm[1]} wrote ${ev} = {wt} = {dec(w)}$. Correct the mistake and find the right value of ${ev}$.{Ft(Fv)}",
             d_(r), ws(d_, (w, "pupil", (f"$X = {a}$ тохиолдлыг орхижээ.", f"The case $X = {a}$ was left out.") if ge else (f"$X = {a}$ тохиолдлыг оруулжээ.", f"The case $X = {a}$ was included.")), (1 - r, "count", ("Энэ нь эсрэг үзэгдлийн магадлал.", "That is the probability of the opposite event.")), (d[a], "one-only", (f"Энэ нь зөвхөн $P(X = {a})$.", f"That is only $P(X = {a})$."))),
             (f"$X \\ge {a}$-{suf(a, 'gen')} эсрэг нь $X \\le {a-1}$: $1 - F({a-1}) = 1 - {dec(Fv[a-1])} = {dec(r)}$.", f"The opposite of $X \\ge {a}$ is $X \\le {a-1}$: $1 - F({a-1}) = 1 - {dec(Fv[a-1])} = {dec(r)}$.") if ge else (f"$X < {a}$ гэдэг нь энд $X \\le {a-1}$: $F({a-1}) = {dec(r)}$.", f"Here $X < {a}$ means $X \\le {a-1}$: $F({a-1}) = {dec(r)}$."),
             (f"$X = {a}$ тохиолдол асуусан үзэгдэлд орох уу?", f"Does the case $X = {a}$ belong to the event asked for?"), [f"Eq({' + '.join(map(S, ok))}, {S(r)})"])


@H.kind("multi-step", 3, [({1: ".2", 2: ".5", 3: ".8", 4: "1"}, 3), ({0: ".1", 1: ".4", 2: ".7", 3: "1"}, 2), ({1: ".3", 2: ".6", 3: ".9", 4: "1"}, 2)])
def _(Fv, m):
    Fv = pr(Fv)
    d = unF(Fv)
    u, w = Fv[m], Fv[m - 1]
    r = u ** 2 - w ** 2
    prs = [(a, b) for a in d for b in d if max(a, b) == m]
    assert r == sum(d[a] * d[b] for a, b in prs)
    c = f"$P(M = {m}) = {dec(u)}^2 - {dec(w)}^2 = {dec(u*u)} - {dec(w*w)} = {dec(r)}$"
    return P(f"Хүснэгтэд $X$-ийн тархалтын функцийг өгөв. $X$-ийг хоёр удаа хараат бусаар ажиглаж, гарсан хоёр тооны ихийг $M$ гэе (тэнцүү бол тэр тоо өөрөө). $P(M = {m})$-{suf(m, 'acc')} аравтын бутархайгаар бичээрэй.{Ft(Fv)}", f"The table gives the distribution function of $X$. $X$ is observed twice, independently, and $M$ is the greater of the two numbers (or that number itself when they are equal). Write $P(M = {m})$ as a decimal.{Ft(Fv)}",
             d_(r), ws(d_, (u ** 2, "cumulative", (f"Энэ нь $P(M \\le {m})$.", f"That is $P(M \\le {m})$.")), (d[m] ** 2, "count", (f"Энэ нь хоёр удаа хоёуланд нь ${m}$ гарах магадлал.", f"That is the probability of ${m}$ both times.")), (d[m], "one-only", (f"Энэ нь нэг удаагийн ажиглалтад ${m}$ гарах магадлал.", f"That is the probability of ${m}$ in one observation."))),
             (f"$M \\le x$ байхын тулд хоёр тоо хоёулаа $x$-ээс ихгүй: $P(M \\le x) = F(x)^2$. {c}.", f"For $M \\le x$ both numbers must be at most $x$: $P(M \\le x) = F(x)^2$. So {c}."),
             (f"Эхлээд $P(M \\le {m})$-{suf(m, 'acc')} олоорой. Энэ үед хоёр тоо хоёулаа ямар байх вэ?", f"First find $P(M \\le {m})$. What must then be true of both numbers?"), [f"Eq({' + '.join(f'{S(d[a])}*{S(d[b])}' for a, b in prs)}, {S(r)})"])


@H.kind("modelling", 2, [({0: ".1", 1: ".25", 2: ".3", 3: ".2", 4: ".1", 5: ".05"}, 9), ({1: ".3", 2: ".25", 3: ".2", 4: ".15", 5: ".1"}, 8), ({2: ".05", 3: ".25", 4: ".35", 5: ".2", 6: ".15"}, 8)])
def _(d, t):
    d = pr(d)
    E(d)
    g, cum = Q(t, 10), lambda k: sum(p for x, p in d.items() if x <= k)
    r = next(k for k in d if cum(k) >= g)
    fb = lambda k: (f"${k}$ дугуй хүрэлцэх магадлал ${dec(cum(k))}$, энэ нь ${dec(g)}$-{suf(t, 'abl')} бага.", f"The probability that ${k}$ bicycles are enough is ${dec(cum(k))}$, less than ${dec(g)}$.") if cum(k) < g else (f"${k}$ дугуй нөхцөлийг хангах ч үүнээс цөөн дугуй бас хангана.", f"${k}$ bicycles satisfy the condition, but a smaller number does too.")
    sm = ", ".join(f"$F({x}) = {dec(cum(x))}$" for x in d if x <= r)
    return P(f"Дугуй түрээсийн цэгт нэг өдөр ирэх хүний тоо $X$, хүн бүр нэг дугуй авна. Бүх хүнд дугуй хүрэлцэх магадлал ${10*t}\\%$-иас багагүй байхын тулд хамгийн багадаа хэдэн дугуй бэлэн байх ёстой вэ?{dtab(d)}", f"$X$ is the number of people who come to hire a bicycle in one day, one bicycle each. What is the least number of bicycles for which the probability of having enough for everybody is at least ${10*t}\\%$?{dtab(d)}",
             n(r), [(n(k), "not-best", fb(k)) for k in sorted((k for k in d if k != r), key=lambda k: abs(k - r))],
             (f"Хуримтлагдсан нийлбэр: {sm}. ${dec(g)}$-{suf(t, 'abl')} анх багагүй болох нь $x = {r}$.", f"Running sums: {sm}. The first that is at least ${dec(g)}$ is at $x = {r}$."),
             ("$n$ дугуй хүрэлцэх магадлал нь $F(n) = P(X \\le n)$.", "The probability that $n$ bicycles are enough is $F(n) = P(X \\le n)$."), [f"{' + '.join(S(p) for x, p in d.items() if x <= r)} >= {S(g)}", f"{' + '.join(S(p) for x, p in d.items() if x < r)} < {S(g)}"])


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Эхлээд бага тоогоор туршиж, дараа нь санаагаа бичээрэй.", "Try it with small numbers first, then write down the idea."),
          ("Математик дундаж, тэгшитгэл, задлах аргыг нэг бодлогод нийлүүлэх.", "Bring expected value, equations and splitting into parts together in one problem."),
          ("Том тоог $0$ ба $1$ утгатай жижиг хувьсагчдын нийлбэрт задлаарай.", "Split a count into a sum of small variables with the values $0$ and $1$."))


@X_.kind("multi-step", 4, [6, 4, 5])
def _(k):
    m = Q(k + 1, 2)
    v = max(sum((Q(x) if keep >> (x - 1) & 1 else m) for x in range(1, k + 1)) / k for keep in range(2 ** k))  # every rule tried
    hi = [x for x in range(1, k + 1) if x > m]
    l = k - len(hi)
    assert v == (sum(hi) + l * m) / k
    st = ("Шоо шидэхэд буусан тоо таны оноо болно. Хүсвэл эхний дүнгээ орхиж дахин нэг удаа шидэж болно, гэхдээ хоёр дахь дүн нь эцсийнх.", "You roll a die and the number is your score. If you like, you may give it up and roll once more, but then the second number is final.") if k == 6 else (f"$1$-ээс ${k}$ хүртэлх ${k}$ тэнцүү хэсэгтэй эргэгчийг эргүүлэхэд гарсан тоо таны оноо болно. Хүсвэл эхний дүнгээ орхиж дахин нэг удаа эргүүлж болно, гэхдээ хоёр дахь дүн нь эцсийнх.", f"You spin a spinner with ${k}$ equal sectors numbered from $1$ to ${k}$, and the number is your score. If you like, you may give it up and spin once more, but then the second number is final.")
    w = f"$E = {F(' + '.join(map(str, hi)), k)} + {F(l, k)} \\cdot {dec(m)} = {dec(v)}$"
    hs = f"${',{} '.format(chr(92)).join(map(str, hi))}$"
    return P(f"{st[0]} Дундаж оноогоо хамгийн их байлгахаар шийддэг тоглогчийн онооны математик дунджийг олоорой.", f"{st[1]} Find the expected score of a player who always decides so as to make the mean score as great as possible.",
             d_(v), ws(m_, (m, "one-only", ("Энэ нь нэг удаагийн дундаж. Хоёр дахь боломж дунджийг өсгөнө.", "That is the mean of a single try. The second chance raises it.")), (E(tally(product(range(1, k + 1), repeat=2), max)), "count", ("Энэ нь хоёр дүнгийн ихийг авдаг тоглоомын дундаж. Энд орхисон дүнг буцааж авч болохгүй.", "That is the mean of the greater of two results. Here a number you gave up cannot be taken back.")), (Q(sum(hi), len(hi)), "count", ("Энэ нь зөвхөн эхний дүнгээ хадгалсан үеийн дундаж.", "That is the mean only when the first number is kept."))),
             (f"Хоёр дахь оролдлогын дундаж ${dec(m)}$. Эхний дүн үүнээс их буюу {hs} бол хадгалж, бусад үед дахин оролдоно. {w}.", f"The second try is worth ${dec(m)}$ on average. So keep the first number when it is greater, that is {hs}, and try again otherwise. {w}."),
             ("Дахин оролдох нь дунджаар хэдэн оноо өгөх вэ? Эхний дүнгээ үүнтэй жишээрэй.", "How many points does a second try give on average? Compare the first number with that."), [f"Eq(({'+'.join(map(str, hi))})/Integer({k}) + Rational({l},{k})*{S(m)}, {S(v)})"])


@X_.kind("multi-step", 4, [3, 4, 5])
def _(c):
    s = 2 * c
    if c < 5:  # list the seatings themselves
        outs = [(0, *q) for q in permutations(range(1, s))]
        v = Q(sum(sum(abs(o.index(2 * j) - o.index(2 * j + 1)) in (1, s - 1) for j in range(c)) for o in outs), len(outs))
    else:  # the two seats of one couple, among all pairs of seats
        v = c * Q(sum((b - a) in (1, s - 1) for a, b in combinations(range(s), 2)), comb(s, 2))
    assert v == Q(s, s - 1)
    return P(f"${c}$ гэр бүлийн эхнэр, нөхөр, нийт ${s}$ хүн дугуй ширээ тойрсон ${s}$ сандалд таамгаар суув. Зэрэгцэн суусан эхнэр, нөхрийн хосын тооны математик дунджийг хялбарчилсан бутархайгаар бичээрэй.", f"${c}$ married couples, ${s}$ people in all, sit down at random on ${s}$ chairs round a table. Find the expected number of couples who sit next to each other, as a fraction in lowest terms.",
             n(v), ws(n, (Q(2, s - 1), "one-only", ("Энэ нь нэг хос зэрэгцэн суух магадлал.", "That is the probability that one couple sits together.")), (1, "count", ("Энэ нь шулуун эгнээнд суух үеийн хариу. Дугуй ширээнд эгнээний хоёр зах бас зэрэгцэнэ.", "That is the answer for a straight row. At a round table the two ends of the row are neighbours too.")), (Q(c, s - 1), "count", ("Хүн бүр нэг биш, хоёр хөрштэй.", "Everybody has two neighbours, not one."))),
             (f"Нэг хүн суусны дараа хань нь үлдсэн ${s-1}$ сандлын аль нэгэнд сууна, үүнээс $2$ нь хажууд нь. Магадлал ${F(2, s-1)}$. ${c}$ хосын хувьд нэмбэл ${c} \\cdot {F(2, s-1)} = {rat(v)}$.", f"Seat one person. The partner gets one of the other ${s-1}$ chairs, and $2$ of these are next to the first person: probability ${F(2, s-1)}$. Adding for ${c}$ couples gives ${c} \\cdot {F(2, s-1)} = {rat(v)}$."),
             ("Хос бүрд зэрэгцвэл $1$, үгүй бол $0$ гэсэн хувьсагч авч нэмээрэй.", "For every couple take a variable that is $1$ if they sit together and $0$ if not, and add."), [f"Eq({c}*Rational({s}, binomial({s}, 2)), {S(v)})"])


@X_.kind("explain", 5, [(4, "1.3"), (5, "2.2"), (3, ".9")])
def _(k, s):
    s = Q(s)
    r = k - s
    for w in ([Q(1)] * k, [Q(j + 1) for j in range(k)]):  # two different distributions with this sum of F: the mean is the same
        Fv = [s * x / sum(w) for x in w] + [Q(1)]
        assert E(unF(dict(enumerate(Fv)))) == r
    fs = " + ".join(f"F({x})" for x in range(k))
    sm = "$" + " + ".join(f"P(X \\ge {j})" for j in range(1, k + 1)) + "$"
    return P(f"$X$ нь $0$-ээс ${k}$ хүртэлх бүхэл утга авна, $F(x) = P(X \\le x)$. ${fs} = {dec(s)}$ бол $E(X)$-ийг олоорой.", f"$X$ takes whole values from $0$ to ${k}$, and $F(x) = P(X \\le x)$. ${fs} = {dec(s)}$. Find $E(X)$.",
             d_(r), ws(d_, (s, "cumulative", ("Энэ нийлбэр нь $E(X)$ биш. $F$-ийн утга их байх тусам $X$ дунджаар бага.", "This sum is not $E(X)$. The greater the values of $F$, the smaller $X$ is on average.")), (k + 1 - s, "count", (f"$1 - F(x)$ хэлбэрийн гишүүн ${k}$ байна, ${k+1}$ биш. Дараагийнх нь $1 - F({k}) = 0$.", f"There are ${k}$ terms $1 - F(x)$, not ${k+1}$. The next one is $1 - F({k}) = 0$.")), (Q(k, 2), "equal-values", ("Энэ нь утгууд адил боломжтой үеийн дундаж.", "That is the mean when all the values are equally likely."))),
             (f"{sm} нийлбэрт $P(X = x)$ яг $x$ удаа орох тул энэ нь $E(X)$. Харин $P(X \\ge x) = 1 - F(x - 1)$. Иймд $E(X) = {k} - {dec(s)} = {dec(r)}$.", f"In the sum {sm} the number $P(X = x)$ appears exactly $x$ times, so the sum is $E(X)$. And $P(X \\ge x) = 1 - F(x - 1)$. So $E(X) = {k} - {dec(s)} = {dec(r)}$."),
             ("$E(X)$-ийг $P(X \\ge 1)$, $P(X \\ge 2)$ гэх мэт магадлалуудын нийлбэрээр бичээд үзээрэй.", "Try to write $E(X)$ as a sum of $P(X \\ge 1)$, $P(X \\ge 2)$ and so on."), [f"Eq({k} - {S(s)}, {S(r)})"])


@X_.kind("figure", 5, [(Q(1, 2), 2), (Q(1, 2), 3), (Q(1, 3), 2)])
def _(p, k):
    q = 1 - p
    v = sum(1 / p ** j for j in range(1, k + 1))
    # a second way: follow the chances of every square, throw by throw, for a long time
    st, tot = [1.0] + [0.0] * (k - 1), 0.0
    while sum(st) > 1e-13:
        tot += sum(st)
        st = [float(q) * sum(st)] + [float(p) * x for x in st[:-1]]
    assert abs(tot - float(v)) < 1e-8
    val = [v]  # the mean number still needed from each square
    for j in range(k):
        val.append((val[-1] - 1 - q * v) / p)
    assert val[-1] == 0
    act = ("Зоос шидэхэд сүлдтэй тал буувал чулуу нэг нүд урагшилж, тоотой тал буувал $0$ дугаартай нүд рүү буцна", "A coin is tossed. Heads moves the counter one square forward, tails sends it back to square $0$", "tosses") if p == Q(1, 2) else ("Шоо шидэхэд $5$ эсвэл $6$ буувал чулуу нэг нүд урагшилж, бусад тоо буувал $0$ дугаартай нүд рүү буцна", "A die is rolled. A $5$ or a $6$ moves the counter one square forward, any other number sends it back to square $0$", "rolls")
    eqs = ", ".join(f"${c} = 1 + {rat(p) + 'abc'[j + 1] + ' + ' if j + 1 < k else ''}{rat(q)}a$" for j, c in enumerate("abc"[:k]))
    ls, sq = ("$a$, $b$", "$0$, $1$") if k == 2 else ("$a$, $b$, $c$", "$0$, $1$, $2$")
    return P(f"Чулуу зургийн $0$ дугаартай нүднээс гарна. {act[0]} ($0$ дээр байсан бол хэвээр үлдэнэ). ${k}$ дугаартай нүдэнд анх хүрэх хүртэлх шидэлтийн тооны математик дунджийг олоорой.", f"A counter starts on square $0$ of the figure. {act[1]} (if it is on square $0$, it stays there). Find the expected number of {act[2]} until it first reaches square ${k}$.",
             n(v), ws(n, (k / p, "count", ("Энэ нь чулуу буцдаггүй, байрандаа үлддэг тоглоомын хариу.", "That is the answer when a failure leaves the counter where it is.")), (1 / p ** k, "count", ("Амжилтгүй оролдлогуудад зарцуулсан шидэлтийг бүрэн тоолоогүй байна.", "The throws used up by failed attempts are not all counted.")), (k, "most-likely", ("Энэ нь боломжит хамгийн цөөн шидэлт.", "That is the least possible number of throws.")), (v + 1, "arith")),
             (f"{sq} нүднээс зорилгод хүрэхэд дунджаар үлдэх шидэлтийг {ls} гэе. {eqs}. Эндээс $a = {v}$.", f"Let {ls} be the mean numbers of throws still needed from squares {sq}. {eqs}. This gives $a = {v}$."),
             ("Нүд бүрээс дунджаар үлдэх шидэлтийг үсгээр тэмдэглэж, нэг шидэлтийн дараах байдлаар тэгшитгэл бичээрэй.", "Give a letter to the mean number of throws still needed from each square, and write equations by looking one throw ahead."),
             [f"Eq({S(val[j])}, 1 + {S(p)}*{S(val[j+1])} + {S(q)}*{v})" for j in range(k)], fig=slots([str(j) for j in range(k + 1)], height=70))


@X_.kind("multi-step", 5, [(3, (2, 1, 3)), (4, (2, 1, 4, 3)), (5, (3, 1, 4, 2, 5))])
def _(k, ex):
    rec = lambda o: sum(all(o[i] > y for y in o[:i]) for i in range(len(o)))
    v = E(tally(permutations(range(k)), rec))
    assert v == sum(Q(1, j) for j in range(1, k + 1))
    s = " + ".join(["1"] + [F(1, j) for j in range(2, k + 1)])
    return P(f"$1$-ээс ${k}$ хүртэл дугаарласан ${k}$ картыг таамгаар эгнүүлэв. Зүүн талынхаа бүх картаас их тоотой картыг «оргил» гэе. Хамгийн зүүн карт үргэлж оргил. Жишээлбэл {seq(ex)} эгнээнд ${rec(ex)}$ оргил бий. Оргилын тооны математик дунджийг хялбарчилсан бутархайгаар бичээрэй.", f"${k}$ cards numbered from $1$ to ${k}$ are put in a row in random order. Call a card a “peak” if its number is greater than every number to its left. The first card on the left is always a peak. For example, the row {seq(ex)} has ${rec(ex)}$ peaks. Write the expected number of peaks as a fraction in lowest terms.",
             n(v), ws(n, (Q(k + 1, 2), "equal-values", (f"Оргилын тоо $1$-ээс ${k}$ хүртэлх утгуудыг адил боломжтой авдаггүй.", f"The numbers of peaks from $1$ to ${k}$ are not equally likely.")), (v - 1, "count", ("Хамгийн зүүн картыг тооцоогүй байна.", "The first card was not counted.")), (v - Q(1, k), "count", ("Хамгийн баруун байрыг орхижээ.", "The last place was left out."))),
             (f"$j$ дүгээр байрны карт оргил байхын тулд эхний $j$ картын хамгийн их нь тэнд байх ёстой: магадлал нь $\\frac{{1}}{{j}}$. Бүх байрыг нэмбэл ${s} = {rat(v)}$.", f"The card in place $j$ is a peak when the greatest of the first $j$ cards is there: probability $\\frac{{1}}{{j}}$. Adding over all the places gives ${s} = {rat(v)}$."),
             ("Байр бүрийг тусад нь үзээрэй: тэнд оргил байх магадлал хэд вэ?", "Look at each place separately: what is the probability of a peak there?"), [f"Eq({' + '.join(f'Rational(1,{j})' for j in range(1, k + 1))}, {S(v)})"])


PARTS = [A, B, C, D, E_, F_, G, H, X_]
