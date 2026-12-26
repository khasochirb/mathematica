# -*- coding: utf-8 -*-
"""Probability and statistics · Probability models.

Skill: describe a random experiment by a set of equally likely outcomes, count
the outcomes of an event in that same set, and pass between an event, its
complement, a union and an intersection; read odds, long-run frequency and
geometric probability as the same ratio.
What goes wrong: outcomes that are not equally likely counted as equal, ordered
and unordered counts mixed in one fraction, the wrong complement of "at least",
the overlap added twice, a whole set written in the "only" part of a diagram,
odds a : b read as a/b, lengths compared where areas are needed.
Can do it: sets up the outcome space of an unfamiliar problem, counts it (or
measures it) in one consistent way and checks the answer by a second count.
"""
from itertools import combinations, permutations, product
from math import comb, cos, pi, prod, sin

from bank_kit import WHY, F, P, Part, Q, S, W, circle, dec, geo_fig, note, plane, polygon, rat, region, seg, table
from chart_kit import slots, spinner, venn, venn3

UNIT, PREFIX = "probability-models", "pst-pr"
TITLE = ("Магадлалын загвар", "Probability Models")
BLURB = ("Адил боломжтой үр дүн, гүйцээлт, магадлалын нийлбэрийн дүрэм, хоёр чиглэлт хүснэгт ба Венн диаграмм, хэсэглэлтэй магадлал, боломжийн харьцаа, урт хугацааны давтамж, геометр магадлал.",
         "Equally likely outcomes, complements, the addition rule, two-way tables and Venn diagrams, probability with combinations, odds, long-run frequency and geometric probability.")
MASTERY = {
    "skill": ("Туршилтын адил боломжтой үр дүнгүүдийг тогтоож, нийт ба таатай үр дүнг нэг аргаар тоолж эсвэл хэмжиж магадлал олно.",
              "Set up the equally likely outcomes of an experiment, count or measure all of them and the favourable ones in the same way, and find a probability."),
    "mistakes": [
        ("Адил боломжтой биш үр дүнг адил боломжтой гэж үзэх.", "Treating outcomes that are not equally likely as if they were."),
        ("Таатай үр дүнг дараалалгүй, нийт үр дүнг дараалалтай тоолох.", "Counting the favourable outcomes without order and all outcomes with order."),
        ("«Дор хаяж» гэсэн үзэгдлийн гүйцээлтийг буруу бичих.", "Writing the wrong complement of “at least”."),
        ("Хоёр үзэгдлийн давхцлыг хоёр удаа тоолох.", "Counting the overlap of two events twice."),
        ("$a:b$ боломжийн харьцааг $\\frac{a}{b}$ магадлал гэж унших.", "Reading odds of $a:b$ as the probability $\\frac{a}{b}$."),
        ("Талбайн оронд уртыг харьцуулах.", "Comparing lengths where areas are needed."),
    ],
    "canDo": ("Танил биш бодлогын боломжит үр дүнгийн орныг өөрөө байгуулж, магадлалыг олоод, хариугаа өөр аргаар шалгана.",
              "Build the outcome space of an unfamiliar problem, find the probability and check it by a second method."),
}
WHY.update({
    "not-equally": ("Эдгээр тохиолдол адил боломжтой биш тул зүгээр л тоолж болохгүй.", "These cases are not equally likely, so they cannot simply be counted."),
    "complement-given": ("Энэ нь эсрэг үзэгдлийн, өөрөөр хэлбэл гүйцээлтийн магадлал.", "That is the probability of the complement, the opposite event."),
    "order-mixed": ("Таатай үр дүнг дараалалгүй, нийт үр дүнг дараалалтай тоолжээ. Хоёуланг нь нэг аргаар тоолно.", "The favourable outcomes were counted without order and all outcomes with order. Count both in the same way."),
    "part-to-part": ("Нийт үр дүнд биш, таагүй үр дүнд хуваажээ.", "Divided by the unfavourable outcomes instead of by all of them."),
    "overlap-twice": ("Давхцлыг хоёр удаа тоолжээ. Нэг удаа хасах ёстой.", "The overlap was counted twice. Subtract it once."),
    "other-event": ("Энэ нь өөр үзэгдлийн магадлал. Асуултыг дахин уншаарай.", "That is the probability of another event. Read the question again."),
    "odds-as-prob": ("Энэ нь магадлал. Боломжийн харьцаа таатайг таагүйтэй харьцуулдаг.", "That is a probability. Odds compare favourable with unfavourable."),
    "odds-reversed": ("Харьцааны дарааллыг сольжээ. Таатай нь эхэнд бичигдэнэ.", "The order is reversed. Favourable comes first."),
    "one-side": ("Тэгш хэмтэй хоёр тохиолдлын зөвхөн нэгийг тоолжээ.", "Only one of two symmetric cases was counted."),
    "claim": ("Хэд хэдэн жишээ авч шалгаарай.", "Test it on several examples."),
})


# --- helpers ---------------------------------------------------------------
def m(v):
    return f"${rat(v)}$"


def d(v):
    return f"${dec(v)}$"


def pr(space, ok):
    """The exact probability by listing every outcome."""
    space = list(space)
    return Q(sum(1 for s in space if ok(s)), len(space))


def fr(k, n):
    """k/n and its lowest terms: '6/20 = 3/10', or just '7/36'."""
    return F(k, n) + ("" if Q(k, n).q == n else " = " + rat(Q(k, n)))


def odds(v):
    v = Q(v)
    return f"{v.p}:{v.q}"


def eq(a, v):
    return f"Eq({a}, {S(v)})"


def lst(xs):
    return ", ".join(f"${x}$" for x in xs)


def C(n, r):
    return f"C_{{{n}}}^{{{r}}}"


def bag(*n):
    return [c for c, k in enumerate(n) for _ in range(k)]


def plain(fig):
    """The same drawing with dots but no letters."""
    for q in fig["geo"]["points"]:
        q["label"] = " "  # an empty label would hide the dot too
    return fig


DICE = list(product(range(1, 7), repeat=2))

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Адил боломжтой үр дүн", "Equally likely outcomes"),
         ("Магадлалыг хялбарчилсан бутархайгаар бичнэ. Шоо, зоос бүгд шударга.", "Write each probability as a fraction in lowest terms. All dice and coins are fair."),
         ("Боломжит үр дүнгийн орныг тогтоож, таатай үр дүнг тоолох.", "Set up the outcome space and count the favourable outcomes."),
         ("Адил боломжтой үр дүнд магадлал нь таатай үр дүнгийн тоог нийт үр дүнгийн тоонд хуваасантай тэнцүү.", "For equally likely outcomes the probability is the number of favourable outcomes divided by the number of all outcomes."))


@A.kind("figure", 1, [([("A", 120), ("B", None), ("C", 168)],), ([("A", 90), ("B", None), ("C", 100), ("D", 50)],), ([("A", 72), ("B", None), ("C", 108), ("D", 135)],)])
def _(s):
    known = [a for _, a in s if a]
    x, k = 360 - sum(known), len(s)
    assert 0 < x < 360
    p, ks = Q(x, 360), " - ".join(map(str, known))
    return P("Эргэгчийн хэсэг бүрийн өнцгийг зурагт бичсэн, зөвхөн $B$ хэсгийн өнцгийг бичээгүй. Зүү хаана ч адил боломжтой зогсоно. Зүү $B$ дээр зогсох магадлал хэд вэ?", "The angle of each sector of the spinner is written in the figure, except for sector $B$. The pointer is equally likely to stop anywhere. What is the probability that it stops on $B$?",
             m(p), [(m(Q(1, k)), "not-equally", ("Хэсгүүдийн өнцөг өөр өөр тул тэд адил боломжтой биш.", "The sectors have different angles, so they are not equally likely.")), (m(1 - p), "complement-given"), (m(Q(x, 360 - x)), "part-to-part", ("Бусад хэсгийн өнцгийн нийлбэрт биш, бүтэн $360°$-т хуваана.", "Divide by the full $360°$, not by the angles of the other sectors."))],
             (f"$B$ хэсгийн өнцөг $360 - {ks} = {x}$ градус. Магадлал ${fr(x, 360)}$.", f"Sector $B$ has $360 - {ks} = {x}$ degrees. The probability is ${fr(x, 360)}$."),
             ("Бүх өнцгийн нийлбэр $360°$.", "All the angles add up to $360°$."), [eq(f"Rational(360-{'-'.join(map(str, known))},360)", p)], fig=spinner([(f"{n} {a}°" if a else "B ?", a or x) for n, a in s], height=185))


@A.kind("figure", 1, [("AABC", "ABBCC"), ("ABBBC", "AABCDD"), ("AAAB", "ABBB")])
def _(u, v):
    p = pr(product(u, v), lambda t: t[0] == t[1])
    com = sorted(set(u) & set(v))
    n = len(u) * len(v)
    k = int(p * n)
    T = [table([h, c], [["$1$", lst(u)], ["$2$", lst(v)]]) for h, c in (("Хайрцаг", "Картууд"), ("Box", "Cards"))]
    terms = " + ".join(f"{u.count(c)} \\cdot {v.count(c)}" for c in com)
    return P(f"Хоёр хайрцагт үсэгтэй картууд бий. Хайрцаг бүрээс нэг карт санамсаргүйгээр авна. Хоёр карт ижил үсэгтэй байх магадлал хэд вэ?{T[0]}", f"Two boxes hold cards with letters. One card is taken at random from each box. What is the probability that the two cards have the same letter?{T[1]}",
             m(p), [(m(Q(len(com), n)), "one-per-letter", ("Үсэг бүрийг нэг удаа тоолжээ. Ижил үсэгтэй карт хэд хэд байгааг харгалзана.", "Each letter was counted once. Take into account how many cards carry it.")), (m(1 - p), "complement-given"), (m(Q(k, n - k)), "part-to-part")],
             (f"Нийт ${len(u)} \\cdot {len(v)} = {n}$ хос. Ижил үсэгтэй нь ${terms} = {k}$. Магадлал ${fr(k, n)}$.", f"There are ${len(u)} \\cdot {len(v)} = {n}$ pairs. Those with equal letters: ${terms} = {k}$. The probability is ${fr(k, n)}$."),
             ("Үсэг тус бүрээр ижил хосыг тоолоод нэмээрэй.", "Count the equal pairs letter by letter and add."), [eq(f"Rational({terms.replace(chr(92) + 'cdot', '*')},{n})", p)])


@A.kind("direct", 2, [("max", 4), ("min", 2), ("max", 3)])
def _(w, k):
    f = max if w == "max" else min
    p = pr(DICE, lambda t: f(t) == k)
    j = k if w == "max" else 7 - k
    c = 2 * j - 1
    assert p == Q(c, 36)
    mn, en = ("их", "larger") if w == "max" else ("бага", "smaller")
    L = ",\\ ".join(f"({a},{b})" for a, b in DICE if f(a, b) == k)
    return P(f"Хоёр шоо шидэв. Буусан хоёр тооны {mn} нь ${k}$ байх магадлал хэд вэ? Хоёр тоо тэнцүү бол тэр тоог {mn} нь гэж үзнэ.", f"Two dice are rolled. What is the probability that the {en} of the two numbers is ${k}$? If the numbers are equal, that number counts as the {en} one.",
             m(p), [(m(Q(2 * j, 36)), "double-twice", (f"$({k},{k})$ үр дүнг хоёр удаа тоолжээ.", f"The outcome $({k},{k})$ was counted twice.")), (m(Q(j * j, 36)), "strict", (f"Энд {mn} нь ${k}$ биш үр дүнгүүд ч орсон.", f"This also includes outcomes where the {en} number is not ${k}$.")), (m(Q(j, 21)), "not-equally", ("Дараалалгүй $21$ хос адил боломжтой биш. Дараалалтай $36$ үр дүнг тоолно.", "The $21$ unordered pairs are not equally likely. Count the $36$ ordered outcomes."))],
             (f"$36$ үр дүнгээс таатай нь: ${L}$, нийт ${c}$. Магадлал ${fr(c, 36)}$.", f"Of the $36$ outcomes the favourable ones are ${L}$, that is ${c}$. The probability is ${fr(c, 36)}$."),
             (f"Нэг шоо ${k}$, нөгөө нь ямар тоо байж болохыг бичээрэй.", f"One die shows ${k}$. Write down what the other may show."), [eq(f"Rational({j}**2-{j - 1}**2,36)", p)])


@A.kind("compare", 2, [(4, 2, 3), (5, 3, 4), (6, 3, 4)])
def _(n, a, b):
    f = lambda k: pr(product((0, 1), repeat=n), lambda t: sum(t) in (k, n - k))
    cnt = lambda k: (1 if 2 * k == n else 2) * comb(n, k)
    p, o, kw = max((f(a), f(b), a), (f(b), f(a), b))
    assert 2 * kw != n
    N = 2 ** n
    lo = b if kw == a else a
    half = ("Аль тал нь олон буухыг заагаагүй. Сүлдтэй тал олон байх, тоотой тал олон байх хоёр тохиолдлыг хоёуланг нь тоолно.", "It is not said which side comes up more often. Count both the case with more heads and the case with more tails.")
    if Q(comb(n, kw), N) == o:  # one number, two different slips
        half = (f"Энэ нь ${lo}$ ба ${n - lo}$ удаа буух, боломж багатай үр дүнгийн магадлал. Мөн ${kw}$ ба ${n - kw}$ удаа буухыг тоолохдоо зөвхөн нэг талыг авбал ийм тоо гарна. Аль ч тал нь олон буух боломжтой.", f"That is the probability of ${lo}$ and ${n - lo}$, the less likely result. You also get it if you count ${kw}$ and ${n - kw}$ for one side only. Either side may come up more often.")
    return P(f"Зоосыг ${n}$ удаа шидэв. Аль нь илүү боломжтой вэ: нэг тал нь ${a}$ удаа, нөгөө тал нь ${n - a}$ удаа буух уу, эсвэл нэг тал нь ${b}$ удаа, нөгөө тал нь ${n - b}$ удаа буух уу? Илүү боломжтойгийнх нь магадлалыг бичээрэй.", f"A coin is tossed ${n}$ times. Is it more likely that one side comes up ${a}$ times and the other ${n - a}$ times, or that one side comes up ${b}$ times and the other ${n - b}$ {'time' if n - b == 1 else 'times'}? Write the probability of the more likely result.",
             m(p), [(m(Q(comb(n, kw), N)), "one-side", half),
                    (m(o), "other-event", ("Энэ нь боломж багатай үр дүнгийн магадлал.", "That is the probability of the less likely result.")),
                    (m(Q(1, n // 2 + 1)), "not-equally", ("Ийм хуваарилалтууд адил боломжтой биш. Шидэлтийн дараалал бүрийг тоолно.", "These splits are not equally likely. Count the sequences of tosses.")), (m(1 - p), "complement-given")],
             (f"Нийт $2^{n} = {N}$ адил боломжтой дараалал бий. ${a}$ ба ${n - a}$ удаа: ${cnt(a)}$ дараалал. ${b}$ ба ${n - b}$ удаа: ${cnt(b)}$ дараалал. Илүү нь ${fr(cnt(kw), N)}$.", f"There are $2^{n} = {N}$ equally likely sequences. ${a}$ and ${n - a}$ times: ${cnt(a)}$ sequences. ${b}$ and ${n - b}$ {'time' if n - b == 1 else 'times'}: ${cnt(b)}$ sequences. The larger probability is ${fr(cnt(kw), N)}$."),
             ("Аль ч тал нь олон удаа буух боломжтойг мартаж болохгүй.", "Remember that either side may be the one that comes up more often."), [eq(f"Max({'2*' if 2 * a != n else ''}binomial({n},{a}), {'2*' if 2 * b != n else ''}binomial({n},{b}))/{N}", p)])


@A.kind("figure", 2, [(5, 5, 2, 2), (6, 4, 0, 1), (4, 4, 0, 0)])
def _(w, h, x, y):
    cells = [(i, j) for i in range(w) for j in range(h) if (i, j) != (x, y)]
    near = [c for c in cells if max(abs(c[0] - x), abs(c[1] - y)) == 1]
    side = [c for c in cells if abs(c[0] - x) + abs(c[1] - y) == 1]
    k, n = len(near), len(cells)
    p = Q(k, n)
    pts, ob = {"A": (x + .5, y + .5)}, []
    for i in range(w + 1):
        pts[f"u{i}"], pts[f"v{i}"] = (i, 0), (i, h)
        ob.append(seg(f"u{i}", f"v{i}"))
    for j in range(h + 1):
        pts[f"s{j}"], pts[f"t{j}"] = (0, j), (w, j)
        ob.append(seg(f"s{j}", f"t{j}"))
    return P("Зураг дээрх самбарын $A$ нүдэнд чулуу байна. Бусад нүднээс нэгийг санамсаргүйгээр зааж, тэнд хоёр дахь чулууг тавина. Чулуутай хоёр нүд нэг талаараа эсвэл нэг оройгоороо хүрэлцэх магадлал хэд вэ?", "There is a counter on square $A$ of the board in the figure. One of the other squares is picked at random and a second counter is put there. What is the probability that the two squares with counters touch along a side or at a corner?",
             m(p), [(m(Q(len(side), n)), "corner-missed", ("Оройгоороо хүрэлцэх нүднүүдийг орхижээ.", "The squares that touch at a corner were left out.")), (m(Q(k, n + 1)), "own-cell", ("$A$ нүдийг ч нийт тоонд оруулжээ. Хоёр дахь чулуу тэнд тавигдахгүй.", "Square $A$ itself was counted in the total. The second counter cannot go there.")), (m(1 - p), "complement-given")],
             (f"Хоёр дахь чулуунд ${w} \\cdot {h} - 1 = {n}$ нүд бий. ${k}$ нь $A$ нүдтэй хүрэлцэнэ. Магадлал ${fr(k, n)}$.", f"There are ${w} \\cdot {h} - 1 = {n}$ squares for the second counter. ${k}$ of them touch $A$. The probability is ${fr(k, n)}$."),
             ("$A$ нүдийг тойрсон нүднүүдийг тоолоорой. Нийт тоонд $A$ орохгүй.", "Count the squares around $A$. Square $A$ is not in the total."), [eq(f"Rational({k},{w}*{h}-1)", p)], fig=geo_fig(pts, [*ob, note("A", "A")]))


@A.kind("reverse", 3, [(30, Q(2, 5), Q(1, 4), 6), (18, Q(1, 3), Q(1, 7), 4), (40, Q(1, 2), Q(3, 8), 8)])
def _(n, p, q, k):
    r = n * p
    assert r.q == 1 and Q(r - k, n - k) == q
    bad = k / (p - q)
    pn = F("n" if p.p == 1 else f"{p.p}n", p.q)
    return P(f"Уутнаас санамсаргүйгээр нэг бөмбөг авахад улаан гарах магадлал ${rat(p)}$. Уутнаас ${k}$ улаан бөмбөг гаргасны дараа энэ магадлал ${rat(q)}$ болов. Анх уутанд хэдэн бөмбөг байсан бэ?", f"When one ball is taken at random from a bag, the probability that it is red is ${rat(p)}$. After ${k}$ red balls are removed from the bag, this probability becomes ${rat(q)}$. How many balls were in the bag at first?",
             f"${n}$", [(m(bad), "not-updated", ("Улаан бөмбөг гаргахад уутан дахь нийт тоо ч багасна.", "When red balls are removed, the total in the bag goes down too.")), (f"${n - k}$", "halfway", ("Энэ нь уутанд үлдсэн бөмбөгийн тоо. Анхны тоог асуусан.", "That is the number of balls left. The question asks for the number at first.")), (m(r), "halfway", ("Энэ нь анхны улаан бөмбөгийн тоо. Бүх бөмбөгийн тоог асуусан.", "That is the number of red balls at first. The question asks for all the balls."))],
             (f"Анх $n$ бөмбөг байсан гэе. Улаан нь ${pn}$. $({pn} - {k}) \\div (n - {k}) = {rat(q)}$ тэгшитгэлээс $n = {n}$. Шалгалт: ${r}$ улаанаас ${r - k}$ үлдэнэ, ${fr(r - k, n - k)}$.", f"Let there be $n$ balls at first. The red ones are ${pn}$. The equation $({pn} - {k}) \\div (n - {k}) = {rat(q)}$ gives $n = {n}$. Check: of ${r}$ red balls ${r - k}$ are left, and ${fr(r - k, n - k)}$."),
             ("Нийт бөмбөгийг $n$ гээд улаан ба нийт тоог хоёуланг нь шинэчлээрэй.", "Call the number of balls $n$ and update both the red balls and the total."), [f"Eq(({S(p)}*{n}-{k})/({n}-{k}), {S(q)})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Үзэгдэл ба гүйцээлт", "Events and complements"),
         ("$\\bar{A}$ нь $A$ үзэгдлийн гүйцээлт буюу $A$ болохгүй гэсэн үзэгдэл. Өөрөөр заагаагүй бол магадлалыг хялбарчилсан бутархайгаар бичнэ. Шоо бүгд шударга.", "$\\bar{A}$ is the complement of $A$: the event that $A$ does not happen. Unless told otherwise, write a probability as a fraction in lowest terms. All dice are fair."),
         ("Гүйцээлтийг зөв бичиж, магадлалыг түүгээр олох.", "Write the right complement and use it to find a probability."),
         ("$P(A) = 1 - P(\\bar{A})$. «Дор хаяж нэг» гэдгийн гүйцээлт нь «нэг ч үгүй».", "$P(A) = 1 - P(\\bar{A})$. The complement of “at least one” is “none”."))


@B.kind("stripped-drill", 1, [("ge", 3), ("le", 4), ("lt", 6)])
def _(w, k):
    N = 10
    ans = {"ge": k - 1, "le": k + 1, "lt": k}[w]
    e = {"ge": (f"дор хаяж ${k}$ удаа онох", f"at least ${k}$ hits"), "le": (f"хамгийн ихдээ ${k}$ удаа онох", f"at most ${k}$ hits"), "lt": (f"{W(k, 'abl')} цөөн удаа онох", f"fewer than ${k}$ hits")}[w]
    g = ("хамгийн ихдээ $k$ удаа онох", "at most $k$ hits") if w == "ge" else ("дор хаяж $k$ удаа онох", "at least $k$ hits")
    event = {i for i in range(N + 1) if (i >= k if w == "ge" else i <= k if w == "le" else i < k)}
    other = lambda v: {i for i in range(N + 1) if (i <= v if w == "ge" else i >= v)}
    comp = other(ans)
    assert not event & comp and len(event | comp) == N + 1 and all(other(v) != comp for v in range(N + 1) if v != ans)
    wrong = []
    for v in (ans - 1, ans + 1, ans + 2):
        both, none = other(v) & event, set(range(N + 1)) - other(v) - event
        if both:
            t = min(both) if w == "ge" else max(both)
            wrong.append((f"${v}$", "strict", (f"Тэгвэл ${t}$ удаа онох нь $A$-д ч, $\\bar{{A}}$-д ч орно. Хоёр үзэгдэл давхцах ёсгүй.", f"Then ${t}$ hits would be in both $A$ and $\\bar{{A}}$. The two may not overlap.")))
        else:
            t = max(none) if w == "ge" else min(none)
            wrong.append((f"${v}$", "strict", (f"Тэгвэл ${t}$ удаа онох нь $A$-д ч, $\\bar{{A}}$-д ч орохгүй үлдэнэ.", f"Then ${t}$ hits would be in neither $A$ nor $\\bar{{A}}$.")))
    a, b = sorted(event), sorted(comp)
    return P(f"Харваач ${N}$ сум харвана. $A$ үзэгдэл: «{e[0]}». $\\bar{{A}}$ үзэгдэл: «{g[0]}». $k$ хэдтэй тэнцүү вэ?", f"An archer shoots ${N}$ arrows. Event $A$: “{e[1]}”. Event $\\bar{{A}}$: “{g[1]}”. What is $k$?",
             f"${ans}$", wrong,
             (f"$A$ үзэгдэлд оносон тоо ${a[0]}, \\ldots, {a[-1]}$. Үлдсэн ${b[0]}, \\ldots, {b[-1]}$ нь $\\bar{{A}}$-д орно. Иймд $k = {ans}$.", f"In $A$ the number of hits is ${a[0]}, \\ldots, {a[-1]}$. The others, ${b[0]}, \\ldots, {b[-1]}$, belong to $\\bar{{A}}$. So $k = {ans}$."),
             (f"$0$-ээс ${N}$ хүртэлх тоо бүр $A$, $\\bar{{A}}$ хоёрын яг нэгэнд нь орно.", f"Every number from $0$ to ${N}$ belongs to exactly one of $A$ and $\\bar{{A}}$."), [f"Eq({len(event)}+{len(comp)}, {N}+1)", f"Eq({ans}, {k}{'-1' if w == 'ge' else '+1' if w == 'le' else ''})"])


@B.kind("figure", 1, [(2, ["0.15", "0.3"]), (1, ["0.12", "0.3"]), (3, ["0.1", "0.2", "0.25"])])
def _(t, ps):
    q = [Q(x) for x in ps]
    assert sum(q) < 1
    below = sum(q[:t])
    ans = 1 - below
    row = [f"${x}$" for x in ps] + ["?"] * (5 - len(ps))
    T = [table([h, "$0$", "$1$", "$2$", "$3$", u], [[a, *row]]) for h, a, u in (("Номын тоо", "Магадлал", "$4$ ба түүнээс олон"), ("Books", "Probability", "$4$ or more"))]
    bk = lambda n: "book" if n == 1 else "books"
    near = (d(1 - q[0] - q[1]), "strict", ("Энэ нь дор хаяж $2$ ном авах магадлал.", "That is the probability of at least $2$ books.")) if t == 1 else (d(1 - sum(q[:t - 1])), "strict", (f"Энд ${t - 1}$ ном авах тохиолдол ч орсон.", f"This also includes taking ${t - 1}$ {bk(t - 1)}."))
    s = " + ".join(ps[:t])
    s = f"({s})" if t > 1 else s
    return P(f"Номын санд орсон хүн хэдэн ном авах магадлалыг хүснэгтэд бичсэн. Зарим нүдийг бөглөөгүй. Дор хаяж ${t}$ ном авах магадлалыг аравтын бутархайгаар бичээрэй.{T[0]}", f"The table gives the probability that a visitor to a library takes a certain number of books. Some cells are not filled in. Write the probability of at least ${t}$ {bk(t)} as a decimal.{T[1]}",
             d(ans), [(d(below), "complement-given"), near, (d(Q(5 - t, 5)), "not-equally", ("Хүснэгтийн багануудыг тоолжээ. Тэд адил боломжтой биш.", "The columns were counted. They are not equally likely."))],
             (f"Гүйцээлт нь {W(t, 'abl')} цөөн ном авах үзэгдэл. $1 - {s} = {dec(ans)}$.", f"The complement is taking fewer than ${t}$ {bk(t)}. $1 - {s} = {dec(ans)}$."),
             ("Бүх магадлалын нийлбэр $1$. Хоосон нүд бүрийг олох хэрэггүй.", "All the probabilities add up to $1$. The empty cells need not be found one by one."), [f"Eq(1-({'+'.join(S(x) for x in q[:t])}), {S(ans)})"])


@B.kind("multi-step", 2, [(3, 5), (2, 3), (3, 2)])
def _(n, k):
    bad = 6 - 6 // k
    p = pr(product(range(1, 7), repeat=n), lambda t: prod(t) % k == 0)
    assert p == 1 - Q(bad ** n, 6 ** n)
    g = Q(6 // k, 6)
    N = ("Хоёр", "Two") if n == 2 else ("Гурван", "Three")
    return P(f"{N[0]} шоо шидэж, буусан тоонуудыг үржүүлэв. Үржвэр нь {W(k, 'dat')} хуваагдах магадлал хэд вэ?", f"{N[1]} dice are rolled and the numbers are multiplied. What is the probability that the product is divisible by ${k}$?",
             m(p), [(m(1 - p), "complement-given"), (m(g ** n), "all-not-one", ("Энэ нь бүх шоонд тийм тоо буух магадлал. Нэг шоонд буухад л хангалттай.", "That is the probability that every die shows such a number. One die is enough.")), (m(g), "one-die", ("Зөвхөн нэг шоог тооцжээ.", "Only one die was taken into account.")), (m(n * g * (1 - g) ** (n - 1)), "exactly-one", ("Энэ нь яг нэг шоонд тийм тоо буух магадлал. Хэд хэдэн шоонд бууж ч болно.", "That is the probability that exactly one die shows such a number. Several dice may show one."))],
             (f"Гүйцээлт: нэг ч шоонд {W(k, 'dat')} хуваагддаг тоо буухгүй. Шоонд {W(k, 'dat')} хуваагддаггүй ${bad}$ тоо бий. $1 - {F(f'{bad}^{n}', f'6^{n}')} = {rat(p)}$.", f"The complement: no die shows a number divisible by ${k}$. On a die ${bad}$ numbers are not divisible by ${k}$. $1 - {F(f'{bad}^{n}', f'6^{n}')} = {rat(p)}$."),
             (f"${k}$ анхны тоо. Үржвэр түүнд хуваагдахын тулд шоонуудад ямар тоо буух ёстой вэ?", f"${k}$ is a prime number. What must the dice show for the product to be divisible by it?"), [eq(f"1-Rational({bad}**{n},6**{n})", p)])


@B.kind("reverse", 2, [("0.7", "0.55"), ("0.8", "0.65"), ("0.9", "0.45")])
def _(a, b):
    p, q = 1 - Q(a), 1 - Q(b)
    ans = 1 - p - q
    assert ans > 0
    return P(f"Уралдаанд Ану, Сараа, Номин гурав л оролцож, яг нэг нь түрүүлнэ. Ану түрүүлэхгүй байх магадлал ${a}$, Сараа түрүүлэхгүй байх магадлал ${b}$. Номин түрүүлэх магадлалыг аравтын бутархайгаар бичээрэй.", f"Only Anu, Saraa and Nomin take part in a race, and exactly one of them wins. The probability that Anu does not win is ${a}$, and the probability that Saraa does not win is ${b}$. Write the probability that Nomin wins as a decimal.",
             d(ans), [(d(1 - ans), "complement-given", ("Энэ нь Номин түрүүлэхгүй байх магадлал.", "That is the probability that Nomin does not win.")), (d(q), "other-event", ("Энэ нь Сараа түрүүлэх магадлал.", "That is the probability that Saraa wins.")), (d(p), "other-event", ("Энэ нь Ану түрүүлэх магадлал.", "That is the probability that Anu wins."))],
             (f"Ану түрүүлэх магадлал $1 - {a} = {dec(p)}$, Сараа түрүүлэх магадлал $1 - {b} = {dec(q)}$. Номиных $1 - {dec(p)} - {dec(q)} = {dec(ans)}$.", f"Anu wins with probability $1 - {a} = {dec(p)}$ and Saraa with $1 - {b} = {dec(q)}$. Nomin: $1 - {dec(p)} - {dec(q)} = {dec(ans)}$."),
             ("Гурван охины түрүүлэх магадлалын нийлбэр $1$.", "The three probabilities of winning add up to $1$."), [f"Eq(1-(1-{S(a)})-(1-{S(b)}), {S(ans)})"])


@B.kind("multi-step", 3, [("7",), ("0",), ("e",)])
def _(w):
    p = pr(range(100, 1000), {"7": lambda v: "7" in str(v), "0": lambda v: "0" in str(v), "e": lambda v: any(c in "02468" for c in str(v))}[w])
    bad, expr = {"7": (648, "8 \\cdot 9 \\cdot 9"), "0": (729, "9 \\cdot 9 \\cdot 9"), "e": (125, "5 \\cdot 5 \\cdot 5")}[w]
    assert p == 1 - Q(bad, 900)
    ev = {"7": ("дор хаяж нэг $7$ гэсэн цифр байх", "it has at least one digit $7$"), "0": ("дор хаяж нэг $0$ гэсэн цифр байх", "it has at least one digit $0$"), "e": ("дор хаяж нэг тэгш цифр байх", "it has at least one even digit")}[w]
    non = {"7": ("$7$ ороогүй тоо", "Numbers without a $7$"), "0": ("$0$ ороогүй тоо", "Numbers without a $0$"), "e": ("Бүх цифр нь сондгой тоо", "Numbers with only odd digits")}[w]
    lead = ("Эхний цифр $0$ байж болно гэж үзжээ. Гурван оронтой $900$ тоо бий.", "The first digit was allowed to be $0$. There are $900$ three-digit numbers.")
    wr = {"7": [(m(Q(271, 1000)), "leading-zero", lead), (m(Q(1, 3)), "counted-twice", ("Орон бүрээр $100$ гэж тоолоод нэмжээ. $7$ хоёр удаа орсон тоог давхар тоолсон, эхний цифр $0$ байж болохгүйг ч мартсан.", "This adds $100$ for each place. Numbers with two $7$s were counted twice, and it was forgotten that the first digit cannot be $0$."))],
          "0": [(m(Q(271, 1000)), "leading-zero", lead), (m(Q(1, 5)), "counted-twice", ("Сүүлийн хоёр орон бүрээр $90$ гэж тоолоод нэмжээ. $100$ мэт хоёр тэгтэй тоог хоёр удаа тоолсон.", "This adds $90$ for each of the last two places. Numbers with two zeros, such as $100$, were counted twice."))],
          "e": [(m(Q(7, 8)), "leading-zero", lead), (m(Q(1, 2)), "last-digit", ("Энэ нь зөвхөн сүүлийн цифр нь тэгш байх магадлал. Бусад оронд ч тэгш цифр байж болно.", "That is the probability that the last digit is even. The other places may have an even digit too."))]}[w]
    return P(f"Гурван оронтой натурал тоог санамсаргүйгээр нэрлэв. Түүнд {ev[0]} магадлал хэд вэ?", f"A three-digit natural number is named at random. What is the probability that {ev[1]}?",
             m(p), [(m(1 - p), "complement-given"), *wr],
             (f"Гурван оронтой $900$ тоо бий. {non[0]}: ${expr} = {bad}$. $1 - {F(bad, 900)} = {rat(p)}$.", f"There are $900$ three-digit numbers. {non[1]}: ${expr} = {bad}$. $1 - {F(bad, 900)} = {rat(p)}$."),
             ("Ийм цифр огт байхгүй тоог тоолоорой. Эхний цифр $0$ байж болохгүй.", "Count the numbers without any such digit. The first digit cannot be $0$."), [eq(f"1-Rational({expr.replace(chr(92) + 'cdot', '*')},999-99)", p)])


@B.kind("explain", 3, [("s",), ("n",), ("a",)])
def _(w):
    O = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}
    st = {"s": ("$P(A) < P(\\bar{A})$.", "$P(A) < P(\\bar{A})$."),
          "n": ("$P(A)$ ба $P(\\bar{A})$ хоёулаа $0.6$-гаас их.", "$P(A)$ and $P(\\bar{A})$ are both greater than $0.6$."),
          "a": ("$A$ үзэгдлийн үр дүн бүр $B$ үзэгдэлд ордог бол $P(\\bar{B}) \\le P(\\bar{A})$.", "If every outcome of $A$ is also in $B$, then $P(\\bar{B}) \\le P(\\bar{A})$.")}[w]
    why = {"s": ("$P(A) = 0.3$ бол $0.3 < 0.7$, үнэн. $P(A) = 0.8$ бол $0.8 > 0.2$, худал.", "If $P(A) = 0.3$, then $0.3 < 0.7$ and it is true. If $P(A) = 0.8$, then $0.8 > 0.2$ and it is false."),
           "n": ("$P(A) + P(\\bar{A}) = 1$. Хоёулаа $0.6$-гаас их бол нийлбэр нь $1.2$-оос их болно. Энэ боломжгүй.", "$P(A) + P(\\bar{A}) = 1$. If both were greater than $0.6$, the sum would be greater than $1.2$. That is impossible."),
           "a": ("$B$ үзэгдэлд $A$ үзэгдлийн бүх үр дүн орно: $P(A) \\le P(B)$. Иймд $1 - P(B) \\le 1 - P(A)$.", "$B$ holds all the outcomes of $A$: $P(A) \\le P(B)$. So $1 - P(B) \\le 1 - P(A)$.")}[w]
    ck = {"s": ["Rational('0.3') < 1-Rational('0.3')", "Rational('0.8') > 1-Rational('0.8')"], "n": ["Rational('0.6')+Rational('0.6') > 1"], "a": ["1-Rational('0.5') <= 1-Rational('0.4')", "1-Rational('0.4') <= 1-Rational('0.4')"]}[w]
    return P(f"Дараах өгүүлбэр хэр олон тохиолдолд үнэн бэ? «{st[0]}» Хариуг «үргэлж», «заримдаа» эсвэл «хэзээ ч үгүй» гэж бичээрэй.", f"How often is this statement true? “{st[1]}” Write always, sometimes or never.",
             O[w], [(O[k], "claim") for k in "asn" if k != w] + [(("зөвхөн $P(A) = \\frac{1}{2}$ үед", "only when $P(A) = \\frac{1}{2}$"), "claim")], why,
             ("Шооны үзэгдлүүд дээр шалгаад үзээрэй.", "Try it on some events for a die."), ck)


# ---------------------------------------------------------------- C
C_ = Part("C", 2, ("Магадлалын нийлбэрийн дүрэм", "The addition rule"),
          ("$A \\cup B$: $A$, $B$ хоёрын дор хаяж нэг нь болно. $A \\cap B$: хоёулаа болно. Шоо бүгд шударга.", "$A \\cup B$: at least one of $A$ and $B$ happens. $A \\cap B$: both happen. All dice are fair."),
          ("Давхцлыг нэг удаа хасаж, нийцгүй үзэгдлийг таних.", "Subtract the overlap once and recognise mutually exclusive events."),
          ("$P(A \\cup B) = P(A) + P(B) - P(A \\cap B)$. Нийцгүй үзэгдэлд давхцал байхгүй.", "$P(A \\cup B) = P(A) + P(B) - P(A \\cap B)$. Mutually exclusive events have no overlap."))

EV = {"even": ("тэгш тоо", "an even number", lambda v: v % 2 == 0), "lt3": ("$3$-аас бага тоо", "a number less than $3$", lambda v: v < 3),
      "prime": ("анхны тоо", "a prime number", lambda v: v in (2, 3, 5, 7, 11, 13)), "gt4": ("$4$-өөс их тоо", "a number greater than $4$", lambda v: v > 4),
      "m3": ("$3$-т хуваагддаг тоо", "a multiple of $3$", lambda v: v % 3 == 0), "d4": ("$4$-ийн хуваагч", "a divisor of $4$", lambda v: 4 % v == 0),
      "one": ("$1$ гэсэн тоо", "the number $1$", lambda v: v == 1), "gt7": ("$7$-гоос их тоо", "a number greater than $7$", lambda v: v > 7),
      "m4": ("$4$-т хуваагддаг тоо", "a multiple of $4$", lambda v: v % 4 == 0), "sq": ("бүтэн квадрат тоо", "a perfect square", lambda v: v in (1, 4, 9)),
      "odd": ("сондгой тоо", "an odd number", lambda v: v % 2 == 1), "m5": ("$5$-д хуваагддаг тоо", "a multiple of $5$", lambda v: v % 5 == 0),
      "m6": ("$6$-д хуваагддаг тоо", "a multiple of $6$", lambda v: v % 6 == 0), "m7": ("$7$-д хуваагддаг тоо", "a multiple of $7$", lambda v: v % 7 == 0),
      "gt12": ("$12$-оос их тоо", "a number greater than $12$", lambda v: v > 12), "d15": ("$15$-ын хуваагч", "a divisor of $15$", lambda v: 15 % v == 0)}


@C_.kind("stripped-drill", 1, [(6, [("even", "lt3"), ("prime", "gt4"), ("m3", "d4"), ("one", "prime")]), (10, [("gt7", "prime"), ("m4", "m3"), ("sq", "odd"), ("even", "m5")]), (15, [("m4", "m6"), ("m5", "m7"), ("gt12", "prime"), ("m4", "d15")])])
def _(N, ps):
    ov = [[v for v in range(1, N + 1) if EV[a][2](v) and EV[b][2](v)] for a, b in ps]
    L = "KLMN"
    good, bad = [L[i] for i in range(4) if not ov[i]], [L[i] for i in range(4) if ov[i]]
    assert len(good) == 2
    T = [table([h, a_, b_], [[f"${L[i]}$", EV[a][k], EV[b][k]] for i, (a, b) in enumerate(ps)]) for k, (h, a_, b_) in enumerate((("Хос", "Нэг дэх үзэгдэл", "Хоёр дахь үзэгдэл"), ("Pair", "First event", "Second event")))]
    s = lambda xs: "$" + ",\\ ".join(xs) + "$"
    sh = ". ".join(f"${L[i]}$: {lst(ov[i])}" for i in range(4) if ov[i])
    fb = lambda c: (f"${c}$ хосод давхцал бий: {lst(ov[L.index(c)])}.", f"Pair ${c}$ has an overlap: {lst(ov[L.index(c)])}.")
    return P(f"$1$-ээс ${N}$ хүртэл дугаарласан ${N}$ картаас нэгийг авна. Хүснэгтийн мөр бүрд хоёр үзэгдэл бий. Нийцгүй, өөрөөр хэлбэл зэрэг болох боломжгүй хосуудын үсгийг бичээрэй.{T[0]}", f"One card is taken from ${N}$ cards numbered $1$ to ${N}$. Each row of the table has two events. Write the letters of the pairs that are mutually exclusive, that is, cannot happen together.{T[1]}",
             s(good), [(s(bad), "opposite", ("Эдгээр хосод хоёр үзэгдэлд зэрэг орох тоо бий.", "In these pairs some number belongs to both events.")), *[(s(sorted([*good, c])), "overlap-missed", fb(c)) for c in bad]],
             (f"Хоёр үзэгдэлд зэрэг орох тоо. {sh}. Бусад хоёр хосод ийм тоо байхгүй тул тэд нийцгүй.", f"Numbers that belong to both events. {sh}. The other two pairs have no such number, so they are mutually exclusive."),
             ("Хос бүрд хоёр үзэгдэлд зэрэг орох тоо хайгаарай.", "In each pair look for a number that belongs to both events."), [f"Eq({'+'.join(str(int(bool(o))) for o in ov)}, 4-{len(good)})"])


@C_.kind("direct", 1, [(8,), (7,), (10,)])
def _(s):
    a, both = [t for t in DICE if sum(t) == s], [t for t in DICE if sum(t) == s and t[0] == t[1]]
    p = pr(DICE, lambda t: sum(t) == s or t[0] == t[1])
    un = len({tuple(sorted(t)) for t in a}) + 6 - len(both)
    ov = (f"$({s // 2},{s // 2})$ хоёуланд нь орно", f"$({s // 2},{s // 2})$ is in both") if both else ("Давхцал байхгүй", "There is no overlap")
    sub = " - 1" if both else ""
    return P(f"Хоёр шоо шидэв. Буусан хоёр тоо тэнцүү эсвэл нийлбэр нь ${s}$ байх магадлалыг хялбарчилсан бутархайгаар бичээрэй.", f"Two dice are rolled. Write the probability that the two numbers are equal or that their sum is ${s}$, as a fraction in lowest terms.",
             m(p), [(m(Q(len(a) + 6, 36)), "overlap-twice"), (m(Q(un, 36)), "order-mixed", ("Нийлбэрийн хосуудыг дараалалгүй тоолжээ. $36$ үр дүнд хоёр шоог ялгадаг.", "The pairs with that sum were counted without order. In the $36$ outcomes the two dice are told apart.")), (m(Q(1, 6)), "other-event", ("Энэ нь зөвхөн хоёр тоо тэнцүү байх магадлал.", "That is only the probability that the two numbers are equal.")), (m(Q(len(a) + 5, 36)), "needless", ("Энэ хоёр үзэгдэлд хасах давхцал байхгүй.", "These two events have no overlap to subtract."))],
             (f"Нийлбэр ${s}$: ${len(a)}$ үр дүн. Тэнцүү тоо: $6$ үр дүн. {ov[0]}. ${F(f'{len(a)} + 6{sub}', 36)} = {rat(p)}$.", f"Sum ${s}$: ${len(a)}$ outcomes. Equal numbers: $6$ outcomes. {ov[1]}. ${F(f'{len(a)} + 6{sub}', 36)} = {rat(p)}$."),
             ("Хоёр үзэгдэлд зэрэг орох үр дүн байгаа эсэхийг шалгаарай.", "Check whether some outcome belongs to both events."), [eq(f"Rational({len(a)}+6{sub},36)", p)])


@C_.kind("reverse", 2, [("0.5", "0.7", "0.35"), ("0.6", "0.45", "0.2"), ("0.45", "0.4", "0.15")])
def _(a, nb, out):
    p, q, O = Q(a), 1 - Q(nb), Q(out)
    u = 1 - O
    x = p + q - u
    assert 0 < x <= min(p, q)
    return P(f"$P(A) = {a}$, $P(\\bar{{B}}) = {nb}$. $A$, $B$ хоёрын аль нь ч болохгүй байх магадлал ${out}$. $P(A \\cap B)$ магадлалыг аравтын бутархайгаар бичээрэй. Энд $\\bar{{B}}$ нь $B$ үзэгдлийн гүйцээлт.", f"$P(A) = {a}$ and $P(\\bar{{B}}) = {nb}$. The probability that neither $A$ nor $B$ happens is ${out}$. Write $P(A \\cap B)$ as a decimal. Here $\\bar{{B}}$ is the complement of $B$.",
             d(x), [(d(p + Q(nb) - u), "complement-given", (f"${nb}$ бол $B$ болохгүй байх магадлал. Эхлээд $P(B)$ магадлалыг олно.", f"${nb}$ is the probability that $B$ does not happen. Find $P(B)$ first.")), (d(p + q - O), "union-mixed", (f"${out}$ бол $A \\cup B$ үзэгдлийн биш, түүний гүйцээлтийн магадлал.", f"${out}$ is not the probability of $A \\cup B$ but of its complement.")), (d(u), "halfway", ("Энэ нь $P(A \\cup B)$.", "That is $P(A \\cup B)$."))],
             (f"$P(B) = 1 - {nb} = {dec(q)}$, $P(A \\cup B) = 1 - {out} = {dec(u)}$. $P(A \\cap B) = {a} + {dec(q)} - {dec(u)} = {dec(x)}$.",) * 2,
             ("Эхлээд $B$ ба $A \\cup B$ үзэгдлийн магадлалыг гүйцээлтээр олоорой.", "Use complements to find $P(B)$ and $P(A \\cup B)$ first."), [eq(f"{S(a)}+(1-{S(nb)})-(1-{S(out)})", x)])


@C_.kind("recall", 2, [("0.7", "0.6"), ("0.3", "0.45"), ("0.5", "0.35")])
def _(a, b):
    p, q = Q(a), Q(b)
    lo, hi = max(p, q), min(Q(1), p + q)
    pp = lambda u, v: f"$({dec(u)},\\ {dec(v)})$"
    n, i, j = 20, int(p * 20), int(q * 20)  # second way: every overlap among 20 equally likely outcomes
    un = [i + j - o for o in range(min(i, j) + 1) if i + j - o <= n]
    assert Q(min(un), n) == lo and Q(max(un), n) == hi
    over = p + q > 1
    top = (pp(lo, p + q), "over-one", ("Магадлал $1$-ээс их байж чадахгүй. Энд хоёр үзэгдэл заавал давхцана.", "A probability cannot be greater than $1$. Here the two events must overlap.")) if over else (pp(lo, 1), "claim", ("Хоёр магадлалын нийлбэр $1$-ээс бага тул $P(A \\cup B)$ ч $1$ хүрэхгүй.", "The two probabilities add up to less than $1$, so $P(A \\cup B)$ cannot reach $1$."))
    return P(f"$P(A) = {a}$, $P(B) = {b}$. $P(A \\cup B)$ хамгийн багадаа, хамгийн ихдээ хэд байж болох вэ? Хариуг (хамгийн бага, хамгийн их) гэсэн хосоор, аравтын бутархай эсвэл бүхэл тоогоор бичээрэй.", f"$P(A) = {a}$ and $P(B) = {b}$. What are the least and the greatest possible values of $P(A \\cup B)$? Write the answer as a pair (least, greatest), using decimals or whole numbers.",
             pp(lo, hi), [top, (pp(min(p, q), hi), "claim", ("$A \\cup B$ үзэгдэлд $A$ ч, $B$ ч бүхлээрээ орно. Иймд магадлал нь хоёр магадлалын ихээс нь бага байж чадахгүй.", "$A \\cup B$ contains all of $A$ and all of $B$, so it cannot be less likely than the more likely of the two.")), (pp(max(Q(0), p + q - 1), min(p, q)), "union-mixed", ("Эдгээр нь $A \\cap B$ үзэгдлийн, өөрөөр хэлбэл хоёулаа болох магадлалын хязгаар.", "These are the limits for $A \\cap B$, that is, for both happening."))],
             (f"Нэг үзэгдэл нөгөөдөө бүхлээрээ орвол хамгийн бага: ${dec(lo)}$. Давхцал аль болох бага бол хамгийн их. ${a} + {b} = {dec(p + q)}$" + (", энэ нь $1$-ээс их тул хамгийн их утга $1$." if over else ". Давхцалгүй байж болох тул хамгийн их утга энэ."),
              f"It is least when one event lies wholly inside the other: ${dec(lo)}$. It is greatest when the overlap is as small as possible. ${a} + {b} = {dec(p + q)}$" + (", which is more than $1$, so the greatest value is $1$." if over else ". The events may have no overlap, so this is the greatest value.")),
             ("Хоёр тойргийг хамгийн их, дараа нь хамгийн бага давхцуулж зурж үзээрэй.", "Draw two circles with the largest and then with the smallest possible overlap."), [f"Eq(Max({S(a)},{S(b)}), {S(lo)})", f"Eq(Min(1,{S(a)}+{S(b)}), {S(hi)})"])


@C_.kind("multi-step", 3, [("0.6", "0.9", "0.7"), ("0.7", "0.85", "0.55"), ("0.35", "0.75", "0.6")])
def _(a, u, e):
    p, U, X = Q(a), Q(u), Q(e)
    i = U - X
    b = U - p + i
    assert i > 0 and p - i > 0 and b - i > 0 and U <= 1 and (p - i) + (b - i) == X
    return P(f"$P(A) = {a}$, $P(A \\cup B) = {u}$. $A$, $B$ хоёрын яг нэг нь болох магадлал ${e}$. $P(B)$ магадлалыг аравтын бутархайгаар бичээрэй.", f"$P(A) = {a}$ and $P(A \\cup B) = {u}$. The probability that exactly one of $A$ and $B$ happens is ${e}$. Write $P(B)$ as a decimal.",
             d(b), [(d(U - p), "only-part", ("Энэ нь $B$ болж, $A$ болохгүй байх магадлал.", "That is the probability that $B$ happens and $A$ does not.")), (d(i), "halfway", ("Энэ нь хоёулаа болох магадлал.", "That is the probability that both happen.")), (d(U), "only-part", ("Энэ нь $P(A \\cup B)$. Түүнд $A$ болж, $B$ болохгүй хэсэг ч орсон.", "That is $P(A \\cup B)$. It also includes the part where $A$ happens and $B$ does not."))],
             (f"$P(A \\cap B) = {u} - {e} = {dec(i)}$. $P(B) = {u} - {a} + {dec(i)} = {dec(b)}$.",) * 2,
             ("«Дор хаяж нэг» гэдгээс «яг нэг» гэдгийг хасвал юу үлдэх вэ?", "What is left of “at least one” when you take away “exactly one”?"), [f"Eq({S(a)}+{S(b)}-2*{S(i)}, {S(e)})", f"Eq({S(a)}+{S(b)}-{S(i)}, {S(u)})"])


@C_.kind("find-the-mistake", 3, [([("0.6", "0.5", "0.2"), ("0.7", "0.5", "0.1"), ("0.3", "0.4", "0.3"), ("0.2", "0.6", "0")],), ([("0.4", "0.3", "0.35"), ("0.8", "0.6", "0.4"), ("0.2", "0.5", "0"), ("0.5", "0.5", "0.5")],), ([("0.9", "0.4", "0.3"), ("0.5", "0.5", "0"), ("0.6", "0.25", "0.25"), ("0.8", "0.35", "0.1")],)])
def _(rows):
    V = [tuple(map(Q, r)) for r in rows]
    bad = [i for i, (a, b, c) in enumerate(V) if a + b - c > 1 or c > min(a, b)]
    assert len(bad) == 1
    i = bad[0]
    a, b, c = V[i]
    T = [table([h, "$P(A)$", "$P(B)$", "$P(A \\cap B)$"], [[f"${j + 1}$", *(f"${x}$" for x in r)] for j, r in enumerate(rows)]) for h in ("Мөр", "Row")]
    if c > min(a, b):
        why = (f"${i + 1}$-р мөр: ${dec(c)} > {dec(min(a, b))}$. Хоёулаа болох магадлал нэг үзэгдлийн магадлалаас их байж чадахгүй.", f"Row ${i + 1}$: ${dec(c)} > {dec(min(a, b))}$. The probability of both cannot be greater than the probability of one of the events.")
        ck = [f"{S(c)} > {S(min(a, b))}"]
    else:
        why = (f"${i + 1}$-р мөр: $P(A \\cup B) = {dec(a)} + {dec(b)} - {dec(c)} = {dec(a + b - c)}$. Магадлал $1$-ээс их байж чадахгүй.", f"Row ${i + 1}$: $P(A \\cup B) = {dec(a)} + {dec(b)} - {dec(c)} = {dec(a + b - c)}$. A probability cannot be greater than $1$.")
        ck = [f"{S(a)}+{S(b)}-{S(c)} > 1"]

    def fb(j):
        x, y, z = V[j]
        s = f"${dec(x)} + {dec(y)} - {dec(z)} = {dec(x + y - z)}$"
        return (f"Энэ мөрөнд $P(A \\cup B)$ нь {s}, $1$-ээс хэтрээгүй. $P(A \\cap B)$ ч бусад хоёр тооноос их биш. Ийм байж болно.", f"In this row $P(A \\cup B)$ is {s}, which is not more than $1$, and $P(A \\cap B)$ is not greater than the other two numbers. This is possible.")
    return P(f"Мөр бүрд $A$, $B$ хоёр үзэгдлийн магадлалыг бичжээ. Нэг мөрийн тоонууд зэрэг үнэн байж чадахгүй. Тэр мөрийн дугаарыг бичээрэй.{T[0]}", f"Each row gives probabilities for two events $A$ and $B$. In one row the numbers cannot all be true together. Write the number of that row.{T[1]}",
             f"${i + 1}$", [(f"${j + 1}$", "possible-row", fb(j)) for j in range(4) if j != i], why,
             ("Мөр бүрд $P(A \\cup B)$ хэд болохыг олж, $P(A \\cap B)$ бусад хоёр тооноос их эсэхийг шалгаарай.", "In each row find $P(A \\cup B)$ and check whether $P(A \\cap B)$ is greater than one of the other two numbers."), ck)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Венн диаграмм ба хоёр чиглэлт хүснэгт", "Venn diagrams and two-way tables"),
         ("Диаграммын муж бүрд зөвхөн тэр мужид орох хүний тоог бичнэ. Өөрөөр заагаагүй бол магадлалыг хялбарчилсан бутархайгаар бичнэ.", "Each region of a diagram shows only the people in that region. Unless told otherwise, write probabilities as fractions in lowest terms."),
         ("Муж ба нүднээс магадлал унших, дутуу тоог сэргээх.", "Read probabilities from regions and cells and restore missing numbers."),
         ("Эхлээд давхцлыг бөглөнө. Дөрвөн мужийн нийлбэр нийт тоотой тэнцүү.", "Fill in the overlap first. The four regions add up to the total."))
DESC = [("$A$, $B$ хоёрын яг нэг нь болно", "exactly one of $A$ and $B$ happens"), ("$A$, $B$ хоёрын дор хаяж нэг нь болохгүй", "$A$ and $B$ do not both happen"), ("$A$ болно, $B$ болохгүй", "$A$ happens and $B$ does not"), ("$A$, $B$ хоёрын аль нь ч болохгүй", "neither $A$ nor $B$ happens"), ("$A$, $B$ хоёрын дор хаяж нэг нь болно", "at least one of $A$ and $B$ happens")]
REG = [{"a", "b"}, {"a", "b", "out"}, {"a"}, {"out"}, {"a", "b", "ab"}]
NAMEREG = {"a": ("зөвхөн $A$", "only $A$"), "ab": ("давхцал", "the overlap"), "b": ("зөвхөн $B$", "only $B$"), "out": ("хоёр тойргийн гадна тал", "outside both circles")}


@D.kind("stripped-drill", 1, [(1, [0, 1, 2, 4]), (3, [4, 0, 1, 3]), (2, [1, 3, 0, 2])])
def _(k, order):
    """k: the right row; order: the descriptions that stand in the table."""
    sh = REG[order[k - 1]]
    T = [table([h[0], h[1]], [[f"${j + 1}$", DESC[i][t]] for j, i in enumerate(order)]) for t, h in enumerate((("Дугаар", "Үзэгдэл"), ("Number", "Event")))]
    wr = []
    for j, i in enumerate(order):
        if j != k - 1:
            dif = sorted(REG[i] ^ sh)[0]
            inn = dif in REG[i]
            wr.append((f"${j + 1}$", "wrong-region", (f"Энэ үзэгдэлд «{NAMEREG[dif][0]}» гэсэн муж {'орно, гэвч зурагт будаагүй' if inn else 'орохгүй, гэвч зурагт будсан'} байна.", f"This event {'includes' if inn else 'does not include'} the region “{NAMEREG[dif][1]}”, but in the figure it is {'not shaded' if inn else 'shaded'}.")))
    names = [", ".join(q.format(NAMEREG[r][t]) for r in NAMEREG if r in sh) for t, q in enumerate(("«{}»", "“{}”"))]
    return P(f"Зургийн будсан хэсэгт тохирох үзэгдлийн дугаарыг бичээрэй.{T[0]}", f"Write the number of the event that matches the shaded part of the figure.{T[1]}",
             f"${k}$", wr,
             (f"Будсан хэсэг: {names[0]}. Энэ нь ${k}$ дугаартай үзэгдэл.", f"Shaded: {names[1]}. This is event number ${k}$."),
             ("Дөрвөн мужийг нэг нэгээр нь шалгаарай: зөвхөн $A$, давхцал, зөвхөн $B$, гадна тал.", "Check the four regions one by one: only $A$, the overlap, only $B$, outside."), [f"Eq({'+'.join(str(int(REG[i] == sh)) for i in order)}, 1)", f"Eq({[int(REG[i] == sh) for i in order].index(1)}+1, {k})"], fig=venn(shade=tuple(sorted(sh))))


@D.kind("figure", 1, [((9, 6, 10, 5), ("a", "b", "out")), ((8, 7, 6, 3), ("ab", "out")), ((12, 4, 8, 6), ("b", "out"))])
def _(n, sh):
    R = dict(zip(("a", "ab", "b", "out"), n))
    N, k = sum(n), sum(R[s] for s in sh)
    p, add, al = Q(k, N), " + ".join(str(R[r]) for r in R if r in sh), " + ".join(map(str, n))
    return P("Венн диаграммд $A$, $B$ хоёр дугуйлангаар ангийн сурагчдын тоог бичсэн. Нэг сурагчийг санамсаргүйгээр дуудав. Тэр сурагч будсан хэсэгт байх магадлал хэд вэ?", "The Venn diagram shows the numbers of pupils of a class in two clubs, $A$ and $B$. One pupil is called at random. What is the probability that this pupil is in the shaded part?",
             m(p), [(m(1 - p), "complement-given"), (m(Q(k - R["out"], N)), "wrong-region", ("Хоёр тойргийн гаднах хэсэг ч будагдсан.", "The part outside both circles is shaded too.")), (m(Q(k, N - R["out"])), "outside-lost", ("Аль ч дугуйланд явдаггүй сурагчдыг нийт тоонд оруулаагүй байна.", "The pupils in neither club were left out of the total."))],
             (f"Нийт ${al} = {N}$ сурагч. Будсан хэсэгт ${add} = {k}$. Магадлал ${fr(k, N)}$.", f"There are ${al} = {N}$ pupils. The shaded part has ${add} = {k}$. The probability is ${fr(k, N)}$."),
             ("Эхлээд дөрвөн мужийн бүх сурагчийг нэмээрэй.", "First add the pupils in all four regions."), [eq(f"Rational({add},{al})", p)], fig=venn(*n, shade=sh))


@D.kind("figure", 2, [("0.2", "0.5", "0.25"), ("0.12", "0.3", "0.4"), ("0.35", "0.6", "0.1")])
def _(ab, a, nn):
    x, p, o = Q(ab), Q(a), Q(nn)
    nb = 1 - p - o
    b = x + nb
    assert min(x, p - x, nb, o) > 0 and x + (p - x) + nb + o == 1
    T = [table(["", "$B$", "$\\bar{B}$", t], [["$A$", f"${ab}$", "…", f"${a}$"], ["$\\bar{A}$", "…", f"${nn}$", "…"], [t, "?", "…", "$1$"]]) for t in ("Нийт", "Total")]
    return P(f"Хүснэгтийн нүднүүдэд магадлал бичсэн. Жишээ нь $P(A \\cap B) = {ab}$. $P(B)$ магадлалыг олж аравтын бутархайгаар бичээрэй.{T[0]}", f"The cells of the table hold probabilities. For example, $P(A \\cap B) = {ab}$. Find $P(B)$ and write it as a decimal.{T[1]}",
             d(b), [(d(nb), "wrong-region", ("Энэ нь $A$ болохгүй, $B$ болох магадлал. $B$ баганын дээд нүдийг ч нэмнэ.", "That is the probability that $B$ happens without $A$. Add the upper cell of column $B$ as well.")), (d(1 - o), "union-mixed", ("Энэ нь $P(A \\cup B)$.", "That is $P(A \\cup B)$.")), (d(1 - b), "complement-given")],
             (f"$P(\\bar{{A}}) = 1 - {a} = {dec(1 - p)}$. $\\bar{{A}}$ мөрийн $B$ баганад ${dec(1 - p)} - {nn} = {dec(nb)}$. $P(B) = {ab} + {dec(nb)} = {dec(b)}$.", f"$P(\\bar{{A}}) = 1 - {a} = {dec(1 - p)}$. In row $\\bar{{A}}$, column $B$ there is ${dec(1 - p)} - {nn} = {dec(nb)}$. $P(B) = {ab} + {dec(nb)} = {dec(b)}$."),
             ("$\\bar{A}$ мөрийн нийтийг эхлээд олоорой.", "Find the total of the $\\bar{A}$ row first."), [eq(f"1-{S(a)}-{S(nn)}+{S(ab)}", b)])


@D.kind("reverse", 2, [(("2x", "x", "x + 3", "5"), 40, "ab"), (("x", "4", "3x", "6"), 30, "b"), (("x + 2", "2x", "x", "6"), 36, "a")])
def _(ex, N, w):
    val = lambda e, x: eval(e.replace("2x", "2*x").replace("3x", "3*x"))
    x = [t for t in range(1, N) if sum(val(e, t) for e in ex) == N]
    assert len(x) == 1
    x = x[0]
    a, ab, b, o = (val(e, x) for e in ex)
    k = {"ab": ab, "b": ab + b, "a": a + ab}[w]
    p = Q(k, N)
    ev = {"ab": ("хоёр дугуйланд хоёуланд нь", "both clubs"), "b": ("$B$ дугуйланд", "club $B$"), "a": ("$A$ дугуйланд", "club $A$")}[w]
    only = {"ab": (Q(a, N), ("Энэ нь зөвхөн $A$ дугуйланд явдаг байх магадлал.", "That is the probability of going only to club $A$.")), "b": (Q(b, N), ("Хоёр дугуйланд хоёуланд нь явдаг сурагчид ч $B$ дугуйланд явдаг.", "The pupils in both clubs go to club $B$ too.")), "a": (Q(a, N), ("Хоёр дугуйланд хоёуланд нь явдаг сурагчид ч $A$ дугуйланд явдаг.", "The pupils in both clubs go to club $A$ too."))}[w]
    c = sum(val(e, 0) for e in ex)
    q = sum(val(e, 1) for e in ex) - c
    s = {"ab": f"{ab}", "b": f"{ab} + {b}", "a": f"{a} + {ab}"}[w]
    return P(f"Ангийн ${N}$ сурагчийг $A$, $B$ хоёр дугуйлангаар Венн диаграммд үзүүлэв. Муж бүрд сурагчийн тоог бичсэн. Санамсаргүйгээр дуудсан сурагч {ev[0]} явдаг байх магадлал хэд вэ?", f"The Venn diagram shows the ${N}$ pupils of a class in two clubs, $A$ and $B$. Each region shows its number of pupils. One pupil is called at random. What is the probability that this pupil goes to {ev[1]}?",
             m(p), [(m(only[0]), "only-part", only[1]), (m(Q(k, N - o)), "outside-lost", ("Аль ч дугуйланд явдаггүй сурагчид ч нийт тоонд орно.", "The pupils in neither club belong to the total as well.")), (f"${x}$", "halfway", ("Энэ бол $x$. Магадлалыг олоорой.", "That is $x$. Find the probability."))],
             (f"Мужуудын нийлбэр ${q}x + {c} = {N}$, $x = {x}$. Таатай нь ${s}{'' if w == 'ab' else f' = {k}'}$ сурагч. Магадлал ${fr(k, N)}$.", f"The regions add up to ${q}x + {c} = {N}$, so $x = {x}$. Favourable: ${s}{'' if w == 'ab' else f' = {k}'}$ pupils. The probability is ${fr(k, N)}$."),
             ("Дөрвөн мужийн нийлбэрээр тэгшитгэл зохиож $x$-ийг олоорой.", "Write an equation with the sum of the four regions and find $x$."), [f"Eq({q}*{x}+{c}, {N})", eq(f"Rational({s},{N})", p)], fig=venn(*ex))


@D.kind("reverse", 3, [((9, 5, 6, 4), Q(1, 3)), ((8, 6, 7, 3), Q(1, 4)), ((7, 3, 8, 7), Q(2, 5))])
def _(n, q):
    U, o, N = sum(n[:3]), n[3], sum(n)
    ks = [t for t in range(1, 100) if Q(o + t, N + t) == q]
    assert len(ks) == 1
    k, lazy = ks[0], q * N - o
    assert lazy.q == 1
    return P(f"Зурагт ангийн сурагчдыг $A$, $B$ хоёр дугуйлангаар үзүүлэв. Ангид хэд хэдэн шинэ сурагч ирсэн бөгөөд тэдний хэн нь ч дугуйланд явдаггүй. Одоо санамсаргүйгээр дуудсан сурагч аль ч дугуйланд явдаггүй байх магадлал ${rat(q)}$ болов. Хэдэн шинэ сурагч ирсэн бэ?", f"The figure shows the pupils of a class in two clubs, $A$ and $B$. Some new pupils came, and none of them goes to a club. Now the probability that a pupil called at random goes to neither club is ${rat(q)}$. How many new pupils came?",
             f"${k}$", [(m(lazy), "not-updated", ("Шинэ сурагчид ирэхэд ангийн нийт тоо ч нэмэгдэнэ.", "When new pupils come, the total number in the class grows too.")), (f"${o + k}$", "halfway", ("Энэ нь дугуйланд явдаггүй сурагчдын одоогийн тоо.", "That is the number of pupils who are in no club now.")), (f"${N + k}$", "halfway", ("Энэ нь ангийн сурагчдын одоогийн тоо.", "That is the number of pupils in the class now."))],
             (f"Дугуйланд явдаг ${' + '.join(map(str, n[:3]))} = {U}$ сурагчийн тоо өөрчлөгдөхгүй. Тэд одоо ангийн ${rat(1 - q)}$ хэсэг болсон. Ангид ${U} \\div {rat(1 - q)} = {N + k}$ сурагч болов. Өмнө нь ${N}$ байсан: ${N + k} - {N} = {k}$.", f"The ${' + '.join(map(str, n[:3]))} = {U}$ pupils who go to a club stay the same. They are now ${rat(1 - q)}$ of the class. So the class has ${U} \\div {rat(1 - q)} = {N + k}$ pupils. Before there were ${N}$: ${N + k} - {N} = {k}$."),
             ("Дугуйланд явдаг сурагчдын тоо хэвээр үлдэнэ. Тэд одоо ангийн хэдэн хэсэг вэ?", "The number of pupils in the clubs does not change. What part of the class are they now?"), [f"Eq(Rational({o}+{k},{N}+{k}), {S(q)})"], fig=venn(*n))


@D.kind("multi-step", 3, [(40, 35, 30, 15, 12, 10, 5), (50, 40, 30, 20, 15, 10, 5), (45, 38, 25, 18, 10, 12, 6)])
def _(a, b, c, ab, ac, bc, t):
    r = [a - ab - ac + t, b - ab - bc + t, c - ac - bc + t, ab - t, ac - t, bc - t, t]
    U = sum(r)
    assert min(r) >= 0 and U < 100
    pc = lambda v: f"${v}\\%$"
    T = [table([h, "$A$", "$B$", "$C$", f"$A$ {w} $B$", f"$A$ {w} $C$", f"$B$ {w} $C$"], [[s, *[pc(v) for v in (a, b, c, ab, ac, bc)]]]) for h, w, s in (("Ном", "ба", "Уншсан"), ("Book", "and", "Read"))]
    s1, s2 = a + b + c, ab + ac + bc
    return P(f"Сургуулийн сурагчдын хэдэн хувь нь $A$, $B$, $C$ номыг уншсаныг хүснэгтэд бичсэн. Гурван номыг бүгдийг нь ${t}\\%$ уншсан, тэд хүснэгтийн бүх баганад тоологдсон. Санамсаргүйгээр дуудсан сурагч эдгээр номын алийг нь ч уншаагүй байх магадлалыг хувиар бичээрэй.{T[0]}", f"The table shows what percentage of the pupils of a school have read the books $A$, $B$ and $C$. All three books have been read by ${t}\\%$, and these pupils are counted in every column. A pupil is called at random. Write the probability, in percent, that this pupil has read none of the books.{T[1]}",
             pc(100 - U), [(pc(100 - U + t), "triple-lost", ("Гурвууланг нь уншсан сурагчдыг гурван удаа нэмж, гурван удаа хасжээ. Тэднийг буцааж нэг удаа нэмнэ.", "Those who read all three were added three times and taken away three times. Add them back once.")), (pc(U), "complement-given", ("Энэ нь дор хаяж нэг номыг уншсан байх магадлал.", "That is the probability of having read at least one of the books.")), (pc(100 - U + 2 * t), "triple-sign", ("Гурвууланг нь уншсан хувийг нэмэх ёстой байтал хассан байна.", "The percentage for all three books should be added, but it was subtracted."))],
             (f"${a} + {b} + {c} = {s1}$, ${ab} + {ac} + {bc} = {s2}$. Дор хаяж нэгийг уншсан нь ${s1} - {s2} + {t} = {U}$ хувь. Нэгийг ч уншаагүй нь $100 - {U} = {100 - U}$ хувь.", f"${a} + {b} + {c} = {s1}$ and ${ab} + {ac} + {bc} = {s2}$. At least one book: ${s1} - {s2} + {t} = {U}$ percent. None: $100 - {U} = {100 - U}$ percent."),
             ("Зургийн гурван тойргийг голоос нь гадагш бөглөөрэй.", "Fill in the three circles of the figure from the middle outwards."), [f"Eq(100-({a}+{b}+{c}-{ab}-{ac}-{bc}+{t}), {100 - U})", f"Eq({'+'.join(map(str, r))}, {U})"], fig=venn3({}))


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Хэсэглэлтэй магадлал", "Probability with combinations"),
          ("$C_n^r$ нь $n$ зүйлээс $r$-ийг дараалал харгалзахгүй авах аргын тоо. Магадлалыг хялбарчилсан бутархайгаар бичнэ.", "$C_n^r$ is the number of ways to take $r$ of $n$ things when order does not matter. Write probabilities as fractions in lowest terms."),
          ("Нэг дор авах үеийн магадлалыг хэсэглэлээр олох.", "Find probabilities with combinations when things are taken at once."),
          ("Хүртвэр, хуваарийг хоёуланг нь дараалалгүй тоолно.", "Count both the numerator and the denominator without order."))


@E_.kind("direct", 1, [(2, 3, 4), (3, 3, 4), (2, 4, 5)])
def _(r, b, g):
    n = r + b + g
    p = pr(combinations(bag(r, b, g), 3), lambda t: len(set(t)) == 3)
    k, N = r * b * g, comb(n, 3)
    return P(f"Уутанд ${r}$ улаан, ${b}$ цэнхэр, ${g}$ ногоон бөмбөг бий. $3$ бөмбөгийг санамсаргүйгээр зэрэг авна. Гурвуулаа өөр өнгөтэй байх магадлал хэд вэ?", f"A bag holds ${r}$ red, ${b}$ blue and ${g}$ green balls. $3$ balls are taken at random at the same time. What is the probability that all three have different colours?",
             m(p), [(m(Q(k, n * (n - 1) * (n - 2))), "order-mixed"), (m(Q(n, N)), "added", ("Өнгө тус бүрээс нэг бөмбөг авах аргын тоог нэмжээ. Үржүүлэх ёстой.", "The ways to take one ball of each colour were added. They have to be multiplied.")), (m(1 - p), "complement-given")],
             (f"Нийт ${C(n, 3)} = {N}$ арга. Өнгө бүрээс нэгийг: ${r} \\cdot {b} \\cdot {g} = {k}$. Магадлал ${fr(k, N)}$.", f"In all: ${C(n, 3)} = {N}$ ways. One of each colour: ${r} \\cdot {b} \\cdot {g} = {k}$. The probability is ${fr(k, N)}$."),
             ("Өнгө бүрээс яг нэг бөмбөг авна.", "Exactly one ball of each colour is taken."), [eq(f"Rational({r}*{b}*{g})/binomial({n},3)", p)])


@E_.kind("multi-step", 2, [(8, 3), (10, 3), (9, 3)])
def _(n, k):
    N, c = comb(n, k), comb(n - 2, k - 1)
    p = pr(combinations(range(n), k), lambda t: 0 in t and 1 not in t)
    assert p == Q(c, N)
    return P(f"Ану, Бат нар ${n}$ найзын дунд бий. Кино үзэх ${k}$ хүнийг сугалаагаар тодруулна. Ану сугалаанд таарч, Бат таарахгүй байх магадлал хэд вэ?", f"Anu and Bat are among ${n}$ friends. ${k}$ people who will see a film are drawn by lot. What is the probability that Anu is drawn and Bat is not?",
             m(p), [(m(Q(k, n)), "condition-lost", ("Бат таарахгүй гэсэн нөхцөлийг мартжээ. Энэ нь зүгээр л Ану таарах магадлал.", "The condition that Bat is not drawn was forgotten. This is just the probability that Anu is drawn.")), (m(Q(comb(n - 2, k - 2), N)), "other-event", ("Энэ нь Ану, Бат хоёулаа таарах магадлал.", "That is the probability that Anu and Bat are both drawn.")), (m(Q(comb(n - 2, k), N)), "other-event", ("Энэ нь Ану, Бат хоёрын аль нь ч таарахгүй байх магадлал.", "That is the probability that neither Anu nor Bat is drawn."))],
             (f"Нийт ${C(n, k)} = {N}$ арга. Ануд нэг байр оногдоно. Үлдсэн ${k - 1}$ хүнийг Ану, Бат хоёроос бусад ${n - 2}$ найзаас авна: ${C(n - 2, k - 1)} = {c}$. Магадлал ${fr(c, N)}$.", f"In all: ${C(n, k)} = {N}$ ways. Anu has one place. The other ${k - 1}$ people come from the ${n - 2}$ friends besides Anu and Bat: ${C(n - 2, k - 1)} = {c}$. The probability is ${fr(c, N)}$."),
             ("Анугийн байр тодорхой. Бусад байранд хэн хэн орж болох вэ?", "Anu's place is fixed. Who can take the other places?"), [eq(f"binomial({n}-2,{k}-1)/binomial({n},{k})", p)])


@E_.kind("recall", 2, [(6,), (8,), (10,)])
def _(n):
    N, h = comb(n, 3), n // 2
    k = h * (n - 2)
    V = [(3 * cos(2 * pi * i / n + .3), 3 * sin(2 * pi * i / n + .3)) for i in range(n)]
    dot = lambda o, a, b: (a[0] - o[0]) * (b[0] - o[0]) + (a[1] - o[1]) * (b[1] - o[1])
    p = pr(combinations(V, 3), lambda t: any(abs(dot(t[i], t[i - 1], t[i - 2])) < 1e-9 for i in range(3)))
    assert p == Q(k, N)
    fig = plain(geo_fig({"o": (0, 0), **{f"p{i}": v for i, v in enumerate(V)}}, [circle("o", 3)], show=[f"p{i}" for i in range(n)], height=165))
    return P(f"Зурагт тойргийг ${n}$ тэнцүү нумд хуваасан цэгүүдийг үзүүлэв. Гурван цэгийг санамсаргүйгээр авч гурвалжны орой болгоно. Гурвалжин тэгш өнцөгт байх магадлал хэд вэ? Тойрогт багтсан, диаметрт тулсан өнцөг $90°$ байдаг.", f"The figure shows the points that divide a circle into ${n}$ equal arcs. Three of the points are taken at random as the vertices of a triangle. What is the probability that the triangle has a right angle? An inscribed angle on a diameter is $90°$.",
             m(p), [(m(Q(h, N)), "third-lost", ("Диаметр бүрд нэг гурвалжин тоолжээ. Гурав дахь оройг хэд хэдэн янзаар авна.", "One triangle was counted for each diameter. The third vertex can be taken in several ways.")), (m(Q(h * n, N)), "third-wrong", ("Гурав дахь орой диаметрийн үзүүр дээр байж болохгүй.", "The third vertex cannot be an end of the diameter.")), (m(Q(k, 2 * N)), "one-side", ("Гурав дахь оройг диаметрийн зөвхөн нэг талаас авчээ.", "The third vertex was taken from only one side of the diameter."))],
             (f"Нийт ${C(n, 3)} = {N}$ гурвалжин. ${h}$ диаметр бий, тус бүрд гурав дахь оройг ${n - 2}$ янзаар авна: ${h} \\cdot {n - 2} = {k}$. Магадлал ${fr(k, N)}$.", f"There are ${C(n, 3)} = {N}$ triangles. There are ${h}$ diameters, and for each the third vertex can be taken in ${n - 2}$ ways: ${h} \\cdot {n - 2} = {k}$. The probability is ${fr(k, N)}$."),
             ("Эхлээд цэгүүдийн хооронд хэдэн диаметр татаж болохыг тоолоорой.", "First count how many diameters can be drawn between the points."), [eq(f"Rational({h}*({n}-2))/binomial({n},3)", p)], fig=fig)


@E_.kind("figure", 2, [(3, 3), (4, 3), (4, 4)])
def _(w, h):
    G_ = list(product(range(w), range(h)))
    D2 = lambda t: (t[0][0] - t[1][0]) ** 2 + (t[0][1] - t[1][1]) ** 2
    n, N = w * h, comb(w * h, 2)
    p = pr(combinations(G_, 2), lambda t: D2(t) == 1)
    hor, ver, dg = (w - 1) * h, (h - 1) * w, 2 * (w - 1) * (h - 1)
    k = hor + ver
    assert p == Q(k, N) and pr(combinations(G_, 2), lambda t: D2(t) == 2) == Q(dg, N)
    fig = plain(geo_fig({f"g{x}{y}": (x, y) for x, y in G_}, [], show=[f"g{x}{y}" for x, y in G_], height=60 + 25 * h))
    return P("Зурагт хэвтээ ба босоо чиглэлд зэргэлдээ цэгүүдийн хоорондох зай $1$ см. Зургийн цэгүүдээс хоёрыг санамсаргүйгээр авна. Тэдний хоорондох зай яг $1$ см байх магадлал хэд вэ?", "In the figure neighbouring points in the horizontal and vertical directions are $1$ cm apart. Two of the points are taken at random. What is the probability that the distance between them is exactly $1$ cm?",
             m(p), [(m(Q(k + dg, N)), "diagonal", ("Диагональ дагуух хосуудыг ч тоолжээ. Тэдний зай $\\sqrt{2}$ см.", "Diagonal pairs were counted too. Their distance is $\\sqrt{2}$ cm.")), (m(Q(k, 2 * N)), "order-mixed"), (m(Q(hor, N)), "one-direction", ("Зөвхөн хэвтээ хосуудыг тоолжээ.", "Only the horizontal pairs were counted.")), (m(1 - p), "complement-given")],
             (f"Нийт ${C(n, 2)} = {N}$ хос. $1$ см зайтай хос: хэвтээ ${hor}$, босоо ${ver}$, нийт ${k}$. Магадлал ${fr(k, N)}$.", f"There are ${C(n, 2)} = {N}$ pairs. Pairs $1$ cm apart: ${hor}$ horizontal, ${ver}$ vertical, ${k}$ in all. The probability is ${fr(k, N)}$."),
             ("Хэвтээ ба босоо зэргэлдээ хосуудыг тусад нь тоолоорой.", "Count the horizontal and the vertical neighbours separately."), [eq(f"Rational({hor}+{ver})/binomial({n},2)", p)], fig=fig)


@E_.kind("multi-step", 3, [(4,), (3,), (5,)])
def _(k):
    n = 2 * k
    p = pr(combinations(range(n), k), lambda t: (0 in t) == (1 in t))
    N, c = comb(n, k), 2 * comb(n - 2, k - 2)
    assert p == Q(k - 1, n - 1) == Q(c, N)
    cc = F(f"2 \\cdot {C(n - 2, k - 2)}", C(n, k))
    return P(f"${n}$ тоглогчийг сугалаагаар ${k}$, ${k}$ хүнтэй хоёр багт хуваана. Ану, Бат нар энэ ${n}$ хүний дунд бий. Тэр хоёр нэг багт орох магадлал хэд вэ?", f"${n}$ players are divided by lot into two teams, ${k}$ in one and ${k}$ in the other. Anu and Bat are among the ${n}$. What is the probability that the two of them are in the same team?",
             m(p), [(m(Q(1, 2)), "not-equally", ("Ануг нэг багт оруулсны дараа тэр багийн сул байр нөгөө багийнхаас нэгээр цөөн үлдэнэ.", "Once Anu is in a team, that team has one free place fewer than the other.")), (m(1 - p), "complement-given", ("Энэ нь тэр хоёр өөр багт орох магадлал.", "That is the probability that they are in different teams.")), (m(Q(k - 1, n)), "own-place", (f"Бат Анугийн байранд орж чадахгүй. Түүнд ${n - 1}$ байр үлдэнэ.", f"Bat cannot take Anu's place. There are ${n - 1}$ places left for him."))],
             (f"Ануг аль нэг багт байрлуулъя. Батад ${n - 1}$ адил боломжтой байр үлдэнэ, ${k - 1}$ нь Анутай нэг багт. Магадлал ${rat(p)}$. Хэсэглэлээр ч ийм гарна: ${cc} = {fr(c, N)}$.", f"Put Anu in one of the teams. ${n - 1}$ equally likely places are left for Bat, and ${k - 1}$ of them are in Anu's team. The probability is ${rat(p)}$. Combinations give the same: ${cc} = {fr(c, N)}$."),
             ("Ануг эхлээд байрлуулаад, Батад үлдэх байруудыг тоолоорой.", "Place Anu first and count the places left for Bat."), [eq(f"2*binomial({n}-2,{k}-2)/binomial({n},{k})", p)])


@E_.kind("reverse", 3, [(10, 6), (8, 5), (9, 5)])
def _(n, r):
    N = comb(n, 3)
    P0, P3 = Q(comb(n - r, 3), N), Q(comb(r, 3), N)
    assert [t for t in range(n + 1) if Q(comb(n - t, 3), N) == P0 and Q(comb(t, 3), N) == P3] == [r]
    T = [table([h, "$0$", "$1$", "$2$", "$3$"], [[a, m(P0), "?", "?", m(P3)]]) for h, a in (("Улаан бөмбөгийн тоо", "Магадлал"), ("Red balls", "Probability"))]
    return P(f"Уутан дахь ${n}$ бөмбөг улаан, цагаан хоёр өнгөтэй. $3$ бөмбөгийг санамсаргүйгээр зэрэг авахад хэдэн улаан гарах магадлалыг хүснэгтэд бичсэн. Уутанд хэдэн улаан бөмбөг байгаа вэ?{T[0]}", f"The ${n}$ balls in a bag are red or white. $3$ balls are taken at random at the same time. The table gives the probabilities for the number of red balls taken. How many red balls are in the bag?{T[1]}",
             f"${r}$", [(f"${n - r}$", "colours-swapped", ("Энэ нь цагаан бөмбөгийн тоо.", "That is the number of white balls.")), (f"${comb(r, 3)}$", "halfway", ("Энэ нь гурван улаан бөмбөг авах аргын тоо.", "That is the number of ways to take three red balls."))] + ([("$3$", "claim", (f"Улаан нь $3$ байсан бол гурвууланг нь авах магадлал ${F(1, N)}$ байх байсан.", f"With $3$ red balls the probability of taking all three would be ${F(1, N)}$."))] if n - r != 3 else [("$4$", "claim", (f"Улаан нь $4$ байсан бол гурвуулаа улаан байх магадлал ${fr(4, N)}$ байх байсан.", f"With $4$ red balls the probability that all three are red would be ${fr(4, N)}$."))]),
             (f"Нийт ${C(n, 3)} = {N}$ арга. Гурвуулаа улаан байх арга ${N} \\cdot {rat(P3)} = {comb(r, 3)}$. ${C(r, 3)} = {comb(r, 3)}$ тул ${r}$ улаан бий. Шалгалт: гурвуулаа цагаан байх магадлал ${F(C(n - r, 3), C(n, 3))} = {rat(P0)}$.", f"There are ${C(n, 3)} = {N}$ ways in all. All three are red in ${N} \\cdot {rat(P3)} = {comb(r, 3)}$ of them. ${C(r, 3)} = {comb(r, 3)}$, so there are ${r}$ red balls. Check: all three are white with probability ${F(C(n - r, 3), C(n, 3))} = {rat(P0)}$."),
             ("Гурван улаан бөмбөг авах аргын тоог эхлээд олоорой.", "First find the number of ways to take three red balls."), [f"Eq(binomial({r},3)/binomial({n},3), {S(P3)})", f"Eq(binomial({n}-{r},3)/binomial({n},3), {S(P0)})"])


# ---------------------------------------------------------------- F
O_ = Part("F", 2, ("Боломжийн харьцаа ба урт хугацаа", "Odds and the long run"),
          ("Таатай боломжийн харьцаа $a:b$ нь $a$ таатай, $b$ таагүй гэсэн үг. Харьцааг хялбарчилж $a:b$ хэлбэрээр бичнэ.", "Odds in favour of $a:b$ mean $a$ favourable to $b$ unfavourable. Write odds in the form $a:b$ in lowest terms."),
          ("Боломжийн харьцаа ба магадлалыг хооронд нь хөрвүүлж, урт хугацааны давтамжийг унших.", "Convert between odds and probability and read long-run frequency."),
          ("Таатай боломжийн харьцаа $a:b$ бол магадлал нь $\\frac{a}{a + b}$.", "Odds in favour of $a:b$ mean a probability of $\\frac{a}{a + b}$."))


@O_.kind("figure", 1, [([1, 4, 2, 6, 3, 8, 5, 9], ("$5$-аас их тоон дээр", "on a number greater than $5$"), lambda v: v > 5), ([3, 7, 12, 5, 10, 8, 15, 1, 6, 20], ("$5$-д хуваагддаг тоон дээр", "on a multiple of $5$"), lambda v: v % 5 == 0), ([2, 9, 4, 11, 6, 7, 13, 8, 10], ("сондгой тоон дээр", "on an odd number"), lambda v: v % 2 == 1)])
def _(L, ev, ok):
    n, k = len(L), sum(map(ok, L))
    v = Q(k, n - k)
    end = f"{k}:{n - k}" + ("" if v.p == k else f" = {odds(v)}")
    return P(f"Эргэгчийн хэсгүүд тэнцүү. Зүү {ev[0]} зогсох үзэгдлийн таатай боломжийн харьцааг бичээрэй.", f"The sectors of the spinner are equal. Write the odds in favour of the pointer stopping {ev[1]}.",
             f"${odds(v)}$", [(f"${odds(Q(k, n))}$", "odds-as-prob", ("Хоёр дахь тоо нь бүх хэсгийн биш, таагүй хэсгийн тоо.", "The second number is the number of unfavourable sectors, not of all sectors.")), (f"${odds(1 / v)}$", "odds-reversed"), (f"${odds(Q(n - k, n))}$", "complement-given", ("Таагүй хэсгийг бүх хэсэгтэй харьцуулжээ.", "This compares the unfavourable sectors with all sectors."))],
             (f"Таатай ${k}$, таагүй ${n} - {k} = {n - k}$ хэсэг. Харьцаа ${end}$.", f"Favourable: ${k}$ sectors, unfavourable: ${n} - {k} = {n - k}$. The odds are ${end}$."),
             ("Таатай хэсэг ба таагүй хэсгийг тус тусад нь тоолоорой.", "Count the favourable and the unfavourable sectors separately."), [eq(f"Rational({'+'.join(str(int(ok(x))) for x in L)},{'+'.join(str(int(not ok(x))) for x in L)})", v)], fig=spinner([(str(x), 360 / n) for x in L]))


@O_.kind("compare", 1, [([(3, 5), (2, 3), (4, 7), (5, 9)],), ([(1, 2), (3, 8), (5, 11), (4, 9)],), ([(3, 4), (5, 8), (4, 5), (7, 9)],)])
def _(o):
    ps = [Q(a, a + b) for a, b in o]
    i = ps.index(max(ps))
    assert len(set(ps)) == 4
    L = "KLMN"
    T = [table([h, *[f"${x}$" for x in L]], [[r, *[f"${a}:{b}$" for a, b in o]]]) for h, r in (("Үзэгдэл", "Таатай боломжийн харьцаа"), ("Event", "Odds in favour"))]
    return P(f"Хүснэгтэд дөрвөн үзэгдлийн таатай боломжийн харьцааг бичсэн. Хамгийн их магадлалтай үзэгдлийн үсгийг бичээрэй.{T[0]}", f"The table gives the odds in favour of four events. Write the letter of the event with the greatest probability.{T[1]}",
             f"${L[i]}$", [(f"${L[j]}$", "claim", (f"Энэ үзэгдлийн магадлал ${rat(ps[j])}$. Түүнээс их магадлалтай үзэгдэл бий.", f"This event has probability ${rat(ps[j])}$. Another event has a greater one.")) for j in range(4) if j != i],
             (f"Магадлалууд дарааллаараа: {', '.join(m(p) for p in ps)}. Хамгийн их нь ${rat(ps[i])}$, энэ нь ${L[i]}$ үзэгдэл.", f"The probabilities in order: {', '.join(m(p) for p in ps)}. The greatest is ${rat(ps[i])}$, event ${L[i]}$."),
             ("Харьцаа бүрийг магадлал болгоод жишээрэй.", "Turn each of the odds into a probability and compare."), [f"Eq(Max({', '.join(f'Rational({a},{a}+{b})' for a, b in o)}), {S(ps[i])})"])


@O_.kind("find-the-mistake", 2, [(1, 3), (1, 1), (1, 5)])
def _(a, b):
    p, q = Q(a, a + b), Q(2 * a, 2 * a + b)
    return P(f"Үзэгдлийн таатай боломжийн харьцаа ${a}:{b}$ байснаа ${2 * a}:{b}$ болов. Бат: «Магадлал нь хоёр дахин ихэслээ» гэв. Энэ буруу. Магадлал үнэндээ хэдээр ихэссэн бэ? Хялбарчилсан бутархайгаар бичээрэй.", f"The odds in favour of an event changed from ${a}:{b}$ to ${2 * a}:{b}$. Bat says: “The probability has doubled.” This is wrong. By how much has the probability really increased? Write a fraction in lowest terms.",
             m(q - p), [(m(p), "doubled", ("Ингэж ихэсвэл магадлал яг хоёр дахин ихэснэ. Батын алдаа энэ.", "With this increase the probability would exactly double. That is Bat's mistake.")), (m(Q(2 * a, b) - Q(a, b)), "odds-as-prob", ("Харьцааг шууд бутархай болгожээ. Хуваарь нь таатай, таагүй хоёрын нийлбэр.", "The odds were read directly as fractions. The denominator is favourable plus unfavourable.")), (m(q), "halfway", ("Энэ нь шинэ магадлал. Хэдээр ихэссэнийг асуусан.", "That is the new probability. The question asks for the increase."))],
             (f"Өмнө нь ${F(a, f'{a} + {b}')} = {rat(p)}$, одоо ${F(2 * a, f'{2 * a} + {b}')} = {rat(q)}$. Ялгавар ${rat(q)} - {rat(p)} = {rat(q - p)}$.", f"Before: ${F(a, f'{a} + {b}')} = {rat(p)}$, now: ${F(2 * a, f'{2 * a} + {b}')} = {rat(q)}$. The difference is ${rat(q)} - {rat(p)} = {rat(q - p)}$."),
             ("Хоёр харьцааг тус тусад нь магадлал болгоорой.", "Turn both odds into probabilities."), [eq(f"Rational(2*{a},2*{a}+{b})-Rational({a},{a}+{b})", q - p)])


@O_.kind("recall", 2, [(2, 3, 1, 4), (1, 3, 1, 5), (3, 7, 1, 3)])
def _(a, b, c, e):
    p, q = Q(a, a + b), Q(c, c + e)
    s = p + q
    assert s < 1
    v = s / (1 - s)
    return P(f"$A$, $B$ нийцгүй үзэгдлүүд. $A$ үзэгдлийн таатай боломжийн харьцаа ${a}:{b}$, $B$ үзэгдлийнх ${c}:{e}$. «$A$ эсвэл $B$ болно» гэсэн үзэгдлийн таатай боломжийн харьцааг бичээрэй.", f"$A$ and $B$ are mutually exclusive events. The odds in favour of $A$ are ${a}:{b}$ and the odds in favour of $B$ are ${c}:{e}$. Write the odds in favour of the event “$A$ or $B$ happens”.",
             f"${odds(v)}$", [(f"${odds(Q(a + c, b + e))}$", "termwise", ("Харьцааг гишүүнчлэн нэмжээ. Магадлалуудыг нэмнэ.", "The odds were added term by term. Add the probabilities.")), (f"${odds(s)}$", "odds-as-prob", ("Энэ нь магадлалын хүртвэр, хуваарь. Хоёр дахь тоо нь таагүй хэсэг байх ёстой.", "These are the numerator and denominator of the probability. The second number should be the unfavourable part.")), (f"${odds(1 / v)}$", "odds-reversed")],
             (f"$P(A) = {rat(p)}$, $P(B) = {rat(q)}$, нийцгүй тул магадлалуудыг нэмнэ: ${rat(p)} + {rat(q)} = {rat(s)}$. ${s.p}$ таатай, ${s.q} - {s.p} = {s.q - s.p}$ таагүй: ${odds(v)}$.", f"$P(A) = {rat(p)}$ and $P(B) = {rat(q)}$. The events are mutually exclusive, so add: ${rat(p)} + {rat(q)} = {rat(s)}$. That is ${s.p}$ favourable and ${s.q} - {s.p} = {s.q - s.p}$ unfavourable: ${odds(v)}$."),
             ("Эхлээд хоёр харьцааг магадлал болгоорой.", "First turn both odds into probabilities."), [f"Eq((Rational({a},{a + b})+Rational({c},{c + e}))/(1-Rational({a},{a + b})-Rational({c},{c + e})), {S(v)})"])


@O_.kind("figure", 2, [([(50, 8), (100, 6), (150, 6), (200, 5), (250, 5)], 100, 200), ([(20, 3), (40, 4), (60, 4), (80, 5), (100, 5)], 40, 80), ([(100, 5), (200, 4), (300, 5), (400, 4), (500, 4)], 200, 300)])
def _(g, u, v):
    H_ = {0: 0, **{n: n * f // 10 for n, f in g}}
    assert all(n * f % 10 == 0 for n, f in g)
    ks = sorted(H_)
    assert all(0 <= H_[b] - H_[a] <= b - a for a, b in zip(ks, ks[1:]))
    k, st = H_[v] - H_[u], g[0][0]
    f = {n: Q(x, 10) for n, x in g}
    pts = [(n, x / 10) for n, x in g]
    pic = [plane(x=(0, g[-1][0] + st), y=(0, 1), paths=[pts], points=pts, data=True, xStep=st, yStep=.1, xLabel=a, yLabel=b) for a, b in (("Шидэлтийн тоо", "Харьцангуй давтамж"), ("Tosses", "Relative frequency"))]
    return P(f"Шударга биш зоосыг олон удаа шидэв. Зурагт эхний $n$ шидэлтэд сүлдтэй талын харьцангуй давтамж ямар байсныг үзүүлэв. Эхний ${u}$ шидэлтийн дараагийн ${v - u}$ шидэлтэд сүлдтэй тал хэдэн удаа буусан бэ?", f"An unfair coin was tossed many times. The figure shows the relative frequency of heads in the first $n$ tosses. How many heads were there in the ${v - u}$ tosses that came right after the first ${u}$?",
             f"${k}$", [(m(f[v] * (v - u)), "average-used", (f"${dec(f[v])}$ нь эхний ${v}$ шидэлтийн давтамж, зөвхөн энэ хэсгийнх биш.", f"${dec(f[v])}$ is the frequency for the first ${v}$ tosses, not for this part alone.")), (f"${H_[v]}$", "halfway", (f"Энэ нь эхний ${v}$ шидэлтэд буусан сүлдтэй талын тоо.", f"That is the number of heads in the first ${v}$ tosses.")), (f"${H_[u]}$", "halfway", (f"Энэ нь эхний ${u}$ шидэлтэд буусан сүлдтэй талын тоо.", f"That is the number of heads in the first ${u}$ tosses."))],
             (f"Эхний ${v}$ шидэлтэд ${v} \\cdot {dec(f[v])} = {H_[v]}$, эхний ${u}$ шидэлтэд ${u} \\cdot {dec(f[u])} = {H_[u]}$ удаа. Ялгавар ${H_[v]} - {H_[u]} = {k}$.", f"Heads in the first ${v}$ tosses: ${v} \\cdot {dec(f[v])} = {H_[v]}$, in the first ${u}$: ${u} \\cdot {dec(f[u])} = {H_[u]}$. The difference is ${H_[v]} - {H_[u]} = {k}$."),
             (f"Эхний ${v}$ ба эхний ${u}$ шидэлтэд буусан тоог тус тусад нь олоорой.", f"Find the number of heads in the first ${v}$ and in the first ${u}$ tosses."), [f"Eq({v}*{S(f[v])}-{u}*{S(f[u])}, {k})"], fig=tuple(pic))


@O_.kind("explain", 3, [(10, 10, 90), (10, 8, 190), (20, 15, 180)])
def _(n, h, r):
    N, half = n + r, r // 2
    f = Q(h + half, N)
    return P(f"Шударга зоосыг ${n}$ удаа шидэхэд сүлдтэй тал ${h}$ удаа буув. Дараагийн ${r}$ шидэлтийн яг хагаст нь сүлдтэй тал буув. Нийт ${N}$ шидэлтэд сүлдтэй талын харьцангуй давтамж хэд вэ? Аравтын бутархайгаар бичээрэй.", f"A fair coin was tossed ${n}$ times and landed heads ${h}$ times. In the next ${r}$ tosses exactly half were heads. What is the relative frequency of heads in all ${N}$ tosses? Write a decimal.",
             d(f), [(d(Q(1, 2)), "due", ("Тоотой тал илүү бууж эхний зөрүүг нөхөөгүй. Сүлдтэй тал илүү буусан тоо хэвээр үлдсэн.", "Extra tails did not make up for the start. The surplus of heads is still there.")), (d((Q(h, n) + Q(1, 2)) / 2), "mean-of-means", ("Хоёр давтамжийн дунджийг авчээ. Хоёр хэсгийн шидэлтийн тоо тэнцүү биш.", "The two frequencies were averaged. The two parts do not have the same number of tosses.")), (d(Q(h, n)), "first-part", ("Энэ нь зөвхөн эхний шидэлтүүдийн давтамж.", "That is the frequency for the first tosses only."))],
             (f"Сүлдтэй тал ${h} + {half} = {h + half}$ удаа буув. ${F(h + half, N)} = {dec(f)}$. Тоотой тал илүү буугаагүй ч давтамж $0.5$ руу ойртсон: олон шидэлтэд эхний зөрүү бага нөлөөтэй.", f"There were ${h} + {half} = {h + half}$ heads. ${F(h + half, N)} = {dec(f)}$. There were no extra tails, yet the frequency came closer to $0.5$: among many tosses the first surplus matters little."),
             ("Нийт хэдэн удаа сүлдтэй тал буусныг тоолоорой.", "Count all the heads."), [eq(f"Rational({h}+{r}/2,{N})", f)])


@O_.kind("modelling", 3, [(8, 800, (297, 204, 299), 1), (10, 500, (148, 103, 249), 0), (12, 600, (247, 151, 202), 2)])
def _(n, s, ob, i):
    ks = [round(Q(o * n, s)) for o in ob]
    assert sum(ob) == s and sum(ks) == n and all(abs(Q(o * n, s) - k) < Q(1, 5) for o, k in zip(ob, ks))
    k, L, u = int(ks[i]), "KLM", s // n
    T = [table([h, *[f"${x}$" for x in L]], [[r, *[f"${o}$" for o in ob]]]) for h, r in (("Үсэг", "Хэдэн удаа зогссон"), ("Letter", "Times stopped"))]
    fb = lambda j: (f"${j}$ хэсэг байсан бол зүү ойролцоогоор ${j} \\cdot {u} = {j * u}$ удаа зогсох байсан. Энэ нь хүснэгтийн тооноос хол зөрнө.", f"With ${j}$ {'sector' if j == 1 else 'sectors'} about ${j} \\cdot {u} = {j * u}$ stops would be expected. That is far from the number in the table.")
    return P(f"Эргэгчийн ${n}$ тэнцүү хэсэг бүрд $K$, $L$, $M$ үсгийн нэгийг бичсэн. Зүү үсэг бүр дээр хэдэн удаа зогссоныг хүснэгтэд үзүүлэв, нийт ${s}$ удаа эргүүлсэн. Үүнээс харахад ${L[i]}$ үсгийг хэдэн хэсэгт бичсэн байх нь хамгийн боломжтой вэ?{T[0]}", f"On each of the ${n}$ equal sectors of a spinner one of the letters $K$, $L$, $M$ is written. The table shows how many times the pointer stopped on each letter in ${s}$ spins. Judging by this, on how many sectors is the letter ${L[i]}$ most likely written?{T[1]}",
             f"${k}$", [(f"${k + 1}$", "far-off", fb(k + 1)), (f"${k - 1}$", "far-off", fb(k - 1)), (f"${n - k}$", "complement-given", ("Энэ нь бусад хоёр үсэгтэй хэсгийн тоо.", "That is the number of sectors with the other two letters."))],
             (f"Нэг хэсэг дээр ойролцоогоор ${s} \\div {n} = {u}$ удаа зогсоно. ${ob[i]} \\approx {k} \\cdot {u}$ тул ${k}$ хэсэг.", f"The pointer stops on one sector about ${s} \\div {n} = {u}$ times. ${ob[i]} \\approx {k} \\cdot {u}$, so ${k}$ sectors."),
             ("Нэг хэсэг дээр ойролцоогоор хэдэн удаа зогсох вэ?", "About how many times does the pointer stop on one sector?"), [f"Abs(Rational({ob[i]}*{n},{s})-{k}) < Rational(1,5)"])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Геометр магадлал", "Geometric probability"),
         ("Цэг эсвэл агшин хаана ч адил боломжтой байна. Магадлалыг хялбарчилсан бутархайгаар бичнэ.", "The point or the moment is equally likely to be anywhere. Write probabilities as fractions in lowest terms."),
         ("Магадлалыг урт ба талбайн харьцаагаар олох.", "Find a probability as a ratio of lengths or areas."),
         ("Таатай урт эсвэл талбайг нийт урт эсвэл талбайд хуваана.", "Divide the favourable length or area by the total length or area."))


@G.kind("figure", 1, [(10, 2, 3), (12, 10, 5), (8, 1, 2)])
def _(L, c, r):
    lo, hi = max(0, c - r), min(L, c + r)
    p = Q(hi - lo, L)
    assert hi - lo < 2 * r and pr(range(100 * L), lambda i: abs(Q(2 * i + 1, 200) - c) < r) == p
    pts, ob = {"A": (0, 0), "B": (L, 0), "C": (c, 0)}, [seg("A", "B")]
    for i in range(L + 1):
        pts[f"u{i}"], pts[f"v{i}"] = (i, -.18), (i, .18)
        ob.append(seg(f"u{i}", f"v{i}"))
    near, side = ("A", c) if c - r < 0 else ("B", L - c)
    return P(f"Зурагт $AB = {L}$ см хэрчмийг $1$ см тутамд хуваажээ. $AB$ хэрчим дээр $X$ цэгийг санамсаргүйгээр тэмдэглэв. $X$ цэгээс $C$ цэг хүртэлх зай ${r}$ см-ээс бага байх магадлал хэд вэ?", f"In the figure the segment $AB = {L}$ cm is marked every $1$ cm. A point $X$ is marked at random on $AB$. What is the probability that the distance from $X$ to $C$ is less than ${r}$ cm?",
             m(p), [(m(Q(2 * r, L)), "outside-segment", (f"$C$ цэгээс хоёр тийш ${r}$ см авчээ. ${near}$ үзүүр ойр тул нэг хэсэг нь хэрчмээс гарна.", f"This takes ${r}$ cm on both sides of $C$. End ${near}$ is near, so a part of that is outside the segment.")), (m(Q(r, L)), "one-side", (f"$C$ цэгээс зөвхөн нэг тийш ${r}$ см авчээ.", f"Only ${r}$ cm on one side of $C$ were taken.")), (m(Q(side, L)), "one-side", (f"Зөвхөн $C$ ба ${near}$ цэгийн хоорондох хэсгийг авчээ.", f"Only the part between $C$ and ${near}$ was used."))],
             (f"$C$ цэгийн нэг талд ${side}$ см, нөгөө талд ${r}$ см таатай: ${side} + {r} = {side + r}$ см. Магадлал ${fr(side + r, L)}$.", f"On one side of $C$ there are ${side}$ favourable cm, on the other ${r}$ cm: ${side} + {r} = {side + r}$ cm. The probability is ${fr(side + r, L)}$."),
             ("Таатай хэсгийг зураг дээр тэмдэглээрэй. Тэр хэсэг хэрчмээс гарахгүй.", "Mark the favourable part in the figure. It cannot leave the segment."), [eq(f"Rational(Min({L},{c}+{r})-Max(0,{c}-{r}),{L})", p)], fig=geo_fig(pts, ob, show=["A", "B", "C"], height=80))


@G.kind("modelling", 2, [(40, 5, 35, 20), (45, 5, 40, 15), (30, 5, 25, 18)])
def _(g, y, r, t):
    N, k = g + y + r, y + r - t
    p = Q(k, N)
    assert pr(range(4 * N), lambda s: s >= 4 * g and N - Q(2 * s + 1, 8) > t) == p
    T = [table([h, *n], [[a, *(f"${v}$" for v in (g, y, r))]]) for h, n, a in (("Гэрэл", ("ногоон", "шар", "улаан"), "Секунд"), ("Light", ("green", "yellow", "red"), "Seconds"))]
    return P(f"Гэрлэн дохио ногоон, шар, улаан гэсэн дарааллаар асаж, дараа нь эхнээсээ давтана. Жолооч санамсаргүй агшинд ирж, шар эсвэл улаан асаж байвал ногоон асахыг хүлээнэ. ${t}$ секундээс удаан хүлээх магадлал хэд вэ?{T[0]}", f"A traffic light shows green, yellow and red in this order and then starts again. A driver arrives at a random moment. If the light is yellow or red, the driver waits until it turns green. What is the probability of waiting more than ${t}$ seconds?{T[1]}",
             m(p), [(m(Q(r - t, N)), "yellow-lost", ("Шар асаж байхад ирсэн жолооч ч хүлээнэ.", "A driver who arrives on yellow also waits.")), (m(Q(y + r, N)), "condition-lost", (f"Энэ нь ямар нэг хугацаагаар хүлээх магадлал. Зарим жолооч ${t}$ секундээс бага хүлээнэ.", f"That is the probability of waiting at all. Some drivers wait less than ${t}$ seconds.")), (m(1 - p), "complement-given")],
             (f"Нэг мөчлөг ${g} + {y} + {r} = {N}$ секунд. Хамгийн удаан хүлээлт ${y} + {r} = {y + r}$ секунд. Шар асснаас хойших эхний ${y + r} - {t} = {k}$ секундэд ирвэл таатай. Магадлал ${fr(k, N)}$.", f"One cycle takes ${g} + {y} + {r} = {N}$ seconds. The longest wait is ${y} + {r} = {y + r}$ seconds. Arriving in the first ${y + r} - {t} = {k}$ seconds after yellow comes on is favourable. The probability is ${fr(k, N)}$."),
             ("Нэг мөчлөгийг хэрчим болгон зурж, агшин бүрд хэр удаан хүлээхийг бодоорой.", "Draw one cycle as a segment and think how long the wait is at each moment."), [eq(f"Rational({y}+{r}-{t},{g}+{y}+{r})", p)])


@G.kind("multi-step", 2, [(20, 3), (15, 4), (18, 5)])
def _(L, k):
    x = Q(L, k + 1)
    p = 2 * x / L
    n = 200 * (k + 1)  # second way: a fine grid of cuts
    assert pr(range(n), lambda i: max(2 * i + 1, 2 * n - 2 * i - 1) >= k * min(2 * i + 1, 2 * n - 2 * i - 1)) == p
    top = F(f"2 \\cdot {rat(x)}", L)
    return P(f"${L}$ м урт олсыг санамсаргүй цэгээр нь хоёр хэсэг болгон таслав. Урт хэсэг нь богино хэсгээсээ дор хаяж ${k}$ дахин урт байх магадлал хэд вэ?", f"A rope ${L}$ m long is cut into two parts at a random point. What is the probability that the longer part is at least ${k}$ times as long as the shorter one?",
             m(p), [(m(p / 2), "one-side", ("Богино хэсэг олсны аль ч үзүүрт байж болно.", "The shorter part can be at either end of the rope.")), (m(Q(1, k)), "ratio-part", (f"Хамгийн захын тохиолдолд богино хэсэг олсны ${F(1, k)}$ биш, ${F(1, k + 1)}$ хэсэг болно.", f"In the boundary case the shorter part is not ${F(1, k)}$ of the rope but ${F(1, k + 1)}$.")), (m(Q(k, k + 1)), "ratio-part", ("Энэ нь захын тохиолдолд урт хэсэг олсны хэдэн хэсэг байхыг заана. Магадлал биш.", "That is the share of the longer part in the boundary case, not a probability."))],
             (f"Богино хэсэг хамгийн ихдээ ${L} \\div {k + 1} = {rat(x)}$ м. Тасалсан цэг аль нэг үзүүрээс ${rat(x)}$ м-ээс холгүй: ${top} = {rat(p)}$.", f"The shorter part is at most ${L} \\div {k + 1} = {rat(x)}$ m. The cut is within ${rat(x)}$ m of one of the ends: ${top} = {rat(p)}$."),
             (f"Урт хэсэг яг ${k}$ дахин урт байхад хаана тасалсан бэ?", f"Where is the cut when the longer part is exactly ${k}$ times as long?"), [eq(f"2*Rational({L},{k}+1)/{L}", p)])


@G.kind("reverse", 2, [(10, Q(3, 4), 5), (12, Q(8, 9), 4), (15, Q(21, 25), 6)])
def _(R, q, r):
    assert Q(R * R - r * r, R * R) == q
    pts = {"o": (0, 0), "a": (R * cos(.5), R * sin(.5)), "b": (-r, 0), "la": (R * .72 * cos(.5) - .07 * R, R * .72 * sin(.5) + .11 * R), "lb": (-r / 2, .11 * R)}
    fig = geo_fig(pts, [circle("o", R, fill=True), circle("o", r, fill="paper"), circle("o", r), seg("o", "a"), seg("o", "b"), note("la", R), note("lb", "r")], height=190)
    return P(f"Зурагт нэг төвтэй хоёр тойрог бий, том тойргийн радиус ${R}$ см. Том тойрог дотор санамсаргүйгээр авсан цэг будсан цагирагт тусах магадлал ${rat(q)}$. Бага тойргийн радиус $r$ хэдэн см вэ?", f"The figure shows two circles with the same centre. The radius of the large circle is ${R}$ cm. A point taken at random inside the large circle falls in the shaded ring with probability ${rat(q)}$. What is the radius $r$ of the small circle in cm?",
             f"${r}$", [(m(R * (1 - q)), "length-for-area", ("Радиусыг шууд магадлалаар үржүүлжээ. Талбай радиусын квадраттай пропорционал.", "The radius was multiplied by the probability. Area is proportional to the square of the radius.")), (f"${r * r}$", "root-lost", ("Энэ нь $r^2$. Квадрат язгуур авна.", "That is $r^2$. Take the square root.")), (m(R * q), "complement-given", ("Бага тойрогт тусах магадлалыг хэрэглэнэ. Бас радиусыг биш, талбайг харьцуулна.", "Use the probability of the small circle, and compare areas, not radii."))],
             (f"Бага тойрогт тусах магадлал $1 - {rat(q)} = {rat(1 - q)}$. ${F('r^2', f'{R}^2')} = {rat(1 - q)}$, $r^2 = {r * r}$, $r = {r}$.", f"The probability of the small circle is $1 - {rat(q)} = {rat(1 - q)}$. ${F('r^2', f'{R}^2')} = {rat(1 - q)}$, $r^2 = {r * r}$, $r = {r}$."),
             ("Талбайн харьцаа радиусын харьцааны квадраттай тэнцүү.", "The ratio of areas is the square of the ratio of radii."), [f"Eq(1-Rational({r}**2,{R}**2), {S(q)})"], fig=fig)


@G.kind("multi-step", 2, [(10, 1), (12, 3), (8, 1)])
def _(a, w):
    b = a - 2 * w
    p = 1 - Q(b * b, a * a)
    n = 4
    assert pr(product(range(a * n), repeat=2), lambda t: min(*(2 * v + 1 for v in t), *(2 * a * n - 2 * v - 1 for v in t)) < 2 * w * n) == p
    sq = {"A": (0, 0), "B": (a, 0), "C": (a, a), "D": (0, a)}
    fig = tuple(geo_fig(sq, [seg("A", "B", f"{a} {u}"), seg("B", "C"), seg("C", "D"), seg("D", "A")], show="ABCD", height=165) for u in ("см", "cm"))
    return P(f"Зурагт үзүүлсэн $ABCD$ квадрат дотор цэгийг санамсаргүйгээр авна. Цэгээс хамгийн ойр тал хүртэлх зай ${w}$ см-ээс бага байх магадлал хэд вэ?", f"A point is taken at random inside the square $ABCD$ in the figure. What is the probability that the distance from the point to the nearest side is less than ${w}$ cm?",
             m(p), [(m(1 - p), "complement-given"), (m(Q(4 * w, a)), "overlap-twice", ("Дөрвөн зурвасын талбайг нэмжээ. Булангууд хоёр удаа тоологдсон.", "The areas of four strips were added. The corners were counted twice.")), (m(1 - Q((a - w) ** 2, a * a)), "one-side", (f"Дотоод квадратын тал хоёр талаасаа ${w}$ см богиносно.", f"The side of the inner square is ${w}$ cm shorter at both ends."))],
             (f"Таагүй цэгүүд дотоод квадрат үүсгэнэ, тал нь ${a} - 2 \\cdot {w} = {b}$ см. $1 - {F(f'{b}^2', f'{a}^2')} = {rat(p)}$.", f"The unfavourable points form an inner square with side ${a} - 2 \\cdot {w} = {b}$ cm. $1 - {F(f'{b}^2', f'{a}^2')} = {rat(p)}$."),
             ("Бүх талаас хол байх цэгүүд ямар дүрс үүсгэх вэ?", "What shape do the points far from every side form?"), [eq(f"1-Rational(({a}-2*{w})**2,{a}**2)", p)], fig=fig)


@G.kind("recall", 3, [(2, 3, 3, 1), (1, 3, 1, 2), (3, 1, 2, 1)])
def _(a, b, u, v):
    pB, pC, pA = (0, 0), (8, 0), (2.4, 5.4)
    t, s = a / (a + b), u / (u + v)
    pD = (8 * t, 0)
    pE = (pA[0] + s * (pD[0] - pA[0]), pA[1] + s * (pD[1] - pA[1]))
    p1, p2 = Q(a, a + b), Q(u, u + v)
    p = p1 * p2
    area = lambda *q: abs((q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[2][0] - q[0][0]) * (q[1][1] - q[0][1])) / 2
    assert abs(area(pA, pB, pE) / area(pA, pB, pC) - float(p)) < 1e-9
    fig = geo_fig({"A": pA, "B": pB, "C": pC, "D": pD, "E": pE}, [polygon("A", "B", "E", fill=True), seg("A", "B"), seg("B", "C"), seg("C", "A"), seg("A", "D"), seg("B", "E")], show="ABCDE", height=175)
    return P(f"$ABC$ гурвалжны $BC$ тал дээр $D$ цэгийг $BD:DC = {a}:{b}$ байхаар, $AD$ хэрчим дээр $E$ цэгийг $AE:ED = {u}:{v}$ байхаар авчээ. $ABC$ гурвалжин дотор санамсаргүйгээр авсан цэг зургийн будсан $ABE$ гурвалжинд тусах магадлал хэд вэ?", f"In triangle $ABC$ the point $D$ is on side $BC$ with $BD:DC = {a}:{b}$, and the point $E$ is on segment $AD$ with $AE:ED = {u}:{v}$. A point is taken at random inside triangle $ABC$. What is the probability that it falls in triangle $ABE$, shaded in the figure?",
             m(p), [(m(p1), "halfway", ("Энэ нь $ABD$ гурвалжинд тусах магадлал.", "That is the probability for triangle $ABD$.")), (m(p2), "halfway", ("Энэ нь $ABE$ гурвалжин $ABD$ гурвалжны хэдэн хэсэг болохыг заана. Цэгийг $ABC$ гурвалжнаас авсан.", "That is the part of triangle $ABD$ that $ABE$ covers. The point is taken from triangle $ABC$.")), (m(p1 * (1 - p2)), "wrong-region", ("Энэ нь $BDE$ гурвалжинд тусах магадлал.", "That is the probability for triangle $BDE$."))],
             (f"Өндөр нь ижил гурвалжнуудын талбай суурьтайгаа пропорционал. $ABD$ нь $ABC$ гурвалжны ${rat(p1)}$, $ABE$ нь $ABD$ гурвалжны ${rat(p2)}$ хэсэг. ${rat(p1)} \\cdot {rat(p2)} = {rat(p)}$.", f"Triangles with the same height have areas proportional to their bases. $ABD$ is ${rat(p1)}$ of $ABC$ and $ABE$ is ${rat(p2)}$ of $ABD$. ${rat(p1)} \\cdot {rat(p2)} = {rat(p)}$."),
             ("Эхлээд $ABD$ гурвалжин $ABC$ гурвалжны хэдэн хэсэг болохыг олоорой.", "First find what part of triangle $ABC$ the triangle $ABD$ is."), [eq(f"Rational({a},{a}+{b})*Rational({u},{u}+{v})", p)], fig=fig)


def shoelace(q):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1]))) / 2


@G.kind("multi-step", 3, [(6, "x + y < 4", (1, 1, 4), 4, Q(4, 6), "(0,\\ 0),\\ (4,\\ 0),\\ (0,\\ 4)"), (5, "x + y > 7", (-1, -1, -7), 3, Q(3, 5), "(5,\\ 5),\\ (2,\\ 5),\\ (5,\\ 2)"), (8, "y > x + 2", (1, -1, -2), 6, Q(6, 8), "(0,\\ 2),\\ (0,\\ 8),\\ (6,\\ 8)")])
def _(a, cond, half, leg, linear, corner):
    p = Q(leg * leg, 2 * a * a)
    assert abs(shoelace(region((0, a), (0, a), [half])) / a ** 2 - float(p)) < 1e-9
    line = cond.replace("<", "=").replace(">", "=")
    return P(f"$0$-ээс ${a}$ хүртэлх $x$, $y$ хоёр тоог санамсаргүйгээр авна. Тоонууд бүхэл байх албагүй: $(x,\\ y)$ цэг зургийн квадрат дотор хаана ч адил боломжтой байна. ${cond}$ байх магадлал хэд вэ?", f"Two numbers $x$, $y$ from $0$ to ${a}$ are taken at random. They need not be whole numbers: the point $(x,\\ y)$ is equally likely to be anywhere in the square in the figure. What is the probability that ${cond}$?",
             m(p), [(m(2 * p), "half-lost", ("Тэгш өнцөгт гурвалжны талбайг олохдоо $2$-т хуваахаа мартжээ.", "The area of a right triangle needs a division by $2$.")), (m(1 - p), "complement-given"), (m(linear), "length-for-area", ("Гурвалжин, квадрат хоёрын талын уртыг харьцуулжээ. Хоёр тоо санамсаргүй тул талбайг харьцуулна.", "The sides of the triangle and of the square were compared. With two random numbers you compare areas."))],
             (f"Таатай цэгүүд ${corner}$ оройтой тэгш өнцөгт гурвалжин үүсгэнэ. Талбай нь ${F(f'{leg}^2', 2)} = {rat(Q(leg * leg, 2))}$, квадратынх ${a * a}$. Магадлал ${rat(p)}$.", f"The favourable points form a right triangle with vertices ${corner}$. Its area is ${F(f'{leg}^2', 2)} = {rat(Q(leg * leg, 2))}$ and the square has area ${a * a}$. The probability is ${rat(p)}$."),
             (f"${line}$ шулууныг квадрат дээр зураарай.", f"Draw the line ${line}$ on the square."), [eq(f"Rational({leg}**2,2*{a}**2)", p)], fig=plane(x=(0, a + 1), y=(0, a + 1), paths=[[(0, 0), (a, 0), (a, a), (0, a), (0, 0)]]))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдааг олох ба холимог бодлого", "Find the mistake and mixed problems"),
         ("Алдаатай бодолтын оронд зөв хариуг бичнэ. Магадлалыг хялбарчилсан бутархайгаар бичнэ. Шоо, зоос бүгд шударга.", "Where a solution has a mistake, write the right answer. Write probabilities as fractions in lowest terms. All dice and coins are fair."),
         ("Бусдын бодолтыг шалгаж, хэд хэдэн санааг нэгтгэх.", "Check someone's working and join several ideas."),
         ("Эхлээд нийт үр дүн юу болохыг тогтооно, дараа нь таатайг яг тэр аргаар тоолно.", "First decide what all the outcomes are, then count the favourable ones in exactly the same way."))


@H.kind("find-the-mistake", 1, [(9,), (6,), (10,)])
def _(s):
    o = [t for t in DICE if sum(t) == s]
    u = sorted({tuple(sorted(t)) for t in o})
    p, k = pr(DICE, lambda t: sum(t) == s), len(u)
    L = ", ".join(f"${a} + {b}$" for a, b in u)
    return P(f"Хоёр шооны нийлбэр ${s}$ байх магадлалыг Дорж ингэж олов: «Хоёр шоогоор $21$ өөр хос гарна. Нийлбэр ${s}$ болох нь {L}. Магадлал ${fr(k, 21)}$». Энэ буруу. Зөв магадлалыг бичээрэй.", f"Dorj finds the probability that the sum of two dice is ${s}$: “Two dice give $21$ different pairs. The sum is ${s}$ for {L}. The probability is ${fr(k, 21)}$.” This is wrong. Write the right probability.",
             m(p), [(m(Q(k, 21)), "not-equally", ("Энэ бол Доржийн хариу. $21$ хос адил боломжтой биш: $1$ ба $2$ хоёр янзаар, $1$ ба $1$ нэг янзаар бууна.", "That is Dorj's answer. The $21$ pairs are not equally likely: $1$ and $2$ can fall in two ways, $1$ and $1$ in one way.")), (m(Q(k, 36)), "order-mixed", ("Хуваарийг засжээ. Одоо таатай үр дүнг ч дараалалтай тоолно.", "The denominator is right now. The favourable outcomes have to be counted with order too.")), (m(Q(len(o), 21)), "order-mixed", ("Таатай үр дүнг дараалалтай, нийт хосыг дараалалгүй тоолжээ.", "The favourable outcomes were counted with order and all pairs without order."))],
             (f"$21$ хос адил боломжтой биш. Дараалалтай $36$ үр дүн адил боломжтой, нийлбэр ${s}$ байх нь ${len(o)}$. Магадлал ${fr(len(o), 36)}$.", f"The $21$ pairs are not equally likely. The $36$ ordered outcomes are, and ${len(o)}$ of them have sum ${s}$. The probability is ${fr(len(o), 36)}$."),
             ("Хоёр шоог улаан, цэнхэр гэж төсөөлөөд үр дүнг дахин тоолоорой.", "Imagine one red and one blue die and count again."), [eq(f"Rational({len(o)},6*6)", p)])


@H.kind("find-the-mistake", 2, [(6, 4), (5, 3), (4, 5)])
def _(r, b):
    n = r + b
    rr, rb, bb = (pr(combinations(bag(r, b), 2), lambda t, s=s: sum(t) == s) for s in range(3))
    assert rr + bb + rb == 1
    N = comb(n, 2)
    return P(f"Уутанд ${r}$ улаан, ${b}$ цэнхэр бөмбөг бий. Хоёр бөмбөгийг санамсаргүйгээр зэрэг авна. Сараа: «Хоёулаа улаан байх магадлал ${rat(rr)}$. Иймд хоёулаа цэнхэр байх магадлал $1 - {rat(rr)} = {rat(1 - rr)}$» гэв. Энэ дүгнэлт буруу. Хоёулаа цэнхэр байх зөв магадлалыг бичээрэй.", f"A bag holds ${r}$ red and ${b}$ blue balls. Two balls are taken at random at the same time. Saraa says: “The probability that both are red is ${rat(rr)}$. So the probability that both are blue is $1 - {rat(rr)} = {rat(1 - rr)}$.” This conclusion is wrong. Write the right probability that both are blue.",
             m(bb), [(m(1 - rr), "wrong-complement", ("Энэ нь Сараагийн хариу. Түүнд нэг улаан, нэг цэнхэр гарах тохиолдол ч орсон.", "That is Saraa's answer. It also includes one red and one blue ball.")), (m(rb), "other-event", ("Энэ нь хоёр өөр өнгө гарах магадлал.", "That is the probability of two different colours.")), (m(rr), "other-event", ("Энэ нь хоёулаа улаан байх магадлал.", "That is the probability that both are red."))],
             (f"«Хоёулаа улаан» гэдгийн гүйцээлт нь «дор хаяж нэг цэнхэр». Шууд тоолбол ${F(C(b, 2), C(n, 2))} = {fr(comb(b, 2), N)}$.", f"The complement of “both red” is “at least one blue”. Counting directly: ${F(C(b, 2), C(n, 2))} = {fr(comb(b, 2), N)}$."),
             ("«Хоёулаа улаан биш» гэдэгт ямар өнгийн хосууд орох вэ?", "What pairs of colours are there in “not both red”?"), [eq(f"binomial({b},2)/binomial({n},2)", bb)])


@H.kind("find-the-mistake", 2, [(18, 15, 7, 45), (20, 12, 8, 50), (16, 14, 6, 40)])
def _(a, b, ab, N):
    u = a + b - ab
    p, q = Q(N - u, N), Q(N - a - b - ab, N)
    assert q > 0
    return P(f"${N}$ сурагчийн ${a}$ нь дугуйтай, ${b}$ нь тэшүүртэй, ${ab}$ нь хоёулантай. Номин зургийн Венн диаграммыг зурсан боловч алдаа гаргажээ. Санамсаргүйгээр дуудсан сурагч дугуй ч, тэшүүр ч үгүй байх зөв магадлалыг бичээрэй.", f"Of ${N}$ pupils ${a}$ have a bike, ${b}$ have skates and ${ab}$ have both. Nomin drew the Venn diagram in the figure, but she made a mistake. Write the right probability that a pupil called at random has neither a bike nor skates.",
             m(p), [(m(q), "whole-as-only", (f"Энэ нь Номингийн диаграммаас гарах хариу. Дугуйтай ${a}$ сурагчийн дотор хоёулантай ${ab}$ нь аль хэдийн орсон.", f"That is what Nomin's diagram gives. The ${a}$ pupils with a bike already include the ${ab}$ with both.")), (m(Q(N - a - b, N)), "overlap-twice"), (m(Q(u, N)), "complement-given")],
             (f"Зөвхөн дугуйтай ${a} - {ab} = {a - ab}$, зөвхөн тэшүүртэй ${b} - {ab} = {b - ab}$. Аль нь ч үгүй ${N} - {a - ab} - {b - ab} - {ab} = {N - u}$. Магадлал ${fr(N - u, N)}$.", f"Only a bike: ${a} - {ab} = {a - ab}$, only skates: ${b} - {ab} = {b - ab}$. Neither: ${N} - {a - ab} - {b - ab} - {ab} = {N - u}$. The probability is ${fr(N - u, N)}$."),
             ("Номингийн зургаар хэдэн сурагч дугуйтай болж байна вэ?", "How many pupils have a bike according to Nomin's drawing?"), [eq(f"Rational({N}-({a}+{b}-{ab}),{N})", p)], fig=venn(a, ab, b, N - a - b - ab, names=(("дугуй", "bike"), ("тэшүүр", "skates"))))


@H.kind("multi-step", 2, [((1, 2, 3, 4, 5),), ((1, 2, 4, 5, 7),), ((1, 2, 3, 4, 5, 6, 7),)])
def _(D_):
    good = [t for t in combinations(D_, 3) if sum(t) % 3 == 0]
    n, k = len(D_), len(good)
    N = comb(n, 3)
    p = pr(permutations(D_, 3), lambda t: (100 * t[0] + 10 * t[1] + t[2]) % 3 == 0)
    assert p == Q(k, N)
    if k > 6:
        assert [[v for v in D_ if v % 3 == r] for r in range(3)] == [[3, 6], [1, 4, 7], [2, 5]]
        det = (f"Цифрүүдийг $3$-т хуваахад гарах үлдэгдлээр бүлэглэе: $3, 6$ ба $1, 4, 7$ ба $2, 5$. Бүлэг бүрээс нэг цифр: $2 \\cdot 3 \\cdot 2 = 12$, эсвэл $1, 4, 7$ гурвуулаа: $1$. Нийт ${k}$.", f"Group the digits by the remainder on division by $3$: $3, 6$ and $1, 4, 7$ and $2, 5$. One digit from each group: $2 \\cdot 3 \\cdot 2 = 12$, or all of $1, 4, 7$: $1$. In all ${k}$.")
    else:
        G_ = ", ".join("$" + " + ".join(map(str, t)) + "$" for t in good)
        det = (f"Нийлбэр нь $3$-т хуваагдах нь ${k}$: {G_}.", f"The sum is divisible by $3$ for ${k}$ of them: {G_}.")
    return P(f"{lst(D_)} цифртэй картуудаас гурвыг санамсаргүйгээр авч, эгнүүлэн тавьж гурван оронтой тоо гаргав. Тэр тоо $3$-т хуваагдах магадлал хэд вэ?", f"Three cards are taken at random from the cards with the digits {lst(D_)} and put in a row to make a three-digit number. What is the probability that the number is divisible by $3$?",
             m(p), [(m(Q(1, 3)), "not-equally", ("Дараалсан гурван тооны нэг нь $3$-т хуваагддаг боловч эдгээр цифрээр зохиосон тоонд ийм байх албагүй.", "One of any three consecutive numbers is divisible by $3$, but this need not hold for the numbers made from these digits.")), (m(Q(k, 6 * N)), "order-mixed", ("Цифрийн гурвалыг дараалалгүй, нийт тоог дараалалтай тоолжээ.", "The triples of digits were counted without order and all the numbers with order.")), (m(1 - p), "complement-given")],
             (f"Тоо $3$-т хуваагдах эсэх нь цифрүүдийн дарааллаас биш, нийлбэрээс хамаарна. Гурван цифрийг ${C(n, 3)} = {N}$ янзаар авна. {det[0]} Магадлал ${fr(k, N)}$.", f"Whether a number is divisible by $3$ depends on the sum of its digits, not on their order. Three digits can be taken in ${C(n, 3)} = {N}$ ways. {det[1]} The probability is ${fr(k, N)}$."),
             ("$3$-т хуваагдах шинжийг санаарай. Цифрийн дараалал нөлөөлөх үү?", "Recall the test for divisibility by $3$. Does the order of the digits matter?"), [eq(f"Rational({k})/binomial({n},3)", p)])


@H.kind("recall", 3, [("ge",), ("gt",), ("eq",)])
def _(w):
    f = {"ge": lambda t: t[0] ** 2 >= 4 * t[1], "gt": lambda t: t[0] ** 2 > 4 * t[1], "eq": lambda t: t[0] ** 2 == 4 * t[1]}
    c = {k: int(pr(DICE, g) * 36) for k, g in f.items()}
    assert c == {"ge": 19, "gt": 17, "eq": 2}
    p = Q(c[w], 36)
    ev = {"ge": ("дор хаяж нэг бодит язгууртай", "has at least one real root"), "gt": ("хоёр ялгаатай бодит язгууртай", "has two different real roots"), "eq": ("яг нэг бодит язгууртай", "has exactly one real root")}[w]
    sgn = {"ge": "\\ge", "gt": ">", "eq": "="}[w]
    f4 = pr(DICE, {"ge": lambda t: t[0] ** 2 >= t[1], "gt": lambda t: t[0] ** 2 > t[1], "eq": lambda t: t[0] ** 2 == t[1]}[w])
    four = (m(f4), "four-lost", ("Дискриминантын $4$ гэсэн үржүүлэгчийг мартжээ.", "The factor $4$ in the discriminant was forgotten."))
    wr = {"ge": [(m(Q(17, 36)), "strict", ("Дискриминант тэг байхад ч бодит язгууртай.", "When the discriminant is zero there is a real root as well.")), four, (m(Q(1, 18)), "other-event", ("Энэ нь дискриминант тэг байх магадлал.", "That is the probability that the discriminant is zero."))],
          "gt": [(m(Q(19, 36)), "strict", ("Дискриминант тэг бол язгуур нь нэг. Энэ тохиолдлыг хасна.", "When the discriminant is zero there is one root. Leave that case out.")), four, (m(Q(1, 2)), "not-equally", ("Хоёр язгууртай байх, байхгүй байх нь адил боломжтой биш.", "Having two roots and not having them are not equally likely."))],
          "eq": [(m(Q(17, 36)), "other-event", ("Энэ нь хоёр ялгаатай язгууртай байх магадлал.", "That is the probability of two different roots.")), (m(Q(1, 36)), "missed-case", ("Хоёр тохиолдол бий. Нэгийг нь орхижээ.", "There are two cases. One was missed.")), (m(Q(19, 36)), "other-event", ("Энэ нь дор хаяж нэг бодит язгууртай байх магадлал.", "That is the probability of at least one real root."))]}[w]
    cnt = " + ".join(str(sum(1 for b in range(1, 7) if f[w]((a, b)))) for a in range(1, 7))
    return P(f"Шоог хоёр удаа шидэв. Эхний тоог $a$, хоёр дахь тоог $b$ гэе. $x^2 + ax + b = 0$ тэгшитгэл {ev[0]} байх магадлал хэд вэ?", f"A die is rolled twice. Let the first number be $a$ and the second $b$. What is the probability that the equation $x^2 + ax + b = 0$ {ev[1]}?",
             m(p), wr, (f"Нөхцөл: $a^2 - 4b {sgn} 0$. $a = 1, 2, \\ldots, 6$ бүрд тохирох $b$-г тоолбол ${cnt} = {c[w]}$. Магадлал ${fr(c[w], 36)}$.", f"The condition is $a^2 - 4b {sgn} 0$. Counting the suitable $b$ for $a = 1, 2, \\ldots, 6$ gives ${cnt} = {c[w]}$. The probability is ${fr(c[w], 36)}$."),
             ("Дискриминантаар нөхцөл бичээд, $a$ бүрд тохирох $b$-г тоолоорой.", "Write the condition with the discriminant and count the suitable $b$ for each $a$."), [f"Eq({cnt}, {c[w]})", eq(f"Rational({c[w]},36)", p)])


@H.kind("figure", 3, [(Q(1, 2), 1), (Q(-1), 5), (Q(2), -2)])
def _(k, b):
    ab, on = pr(DICE, lambda t: t[1] > k * t[0] + b), pr(DICE, lambda t: t[1] == k * t[0] + b)
    cnt = " + ".join(str(sum(1 for y in range(1, 7) if y > k * x + b)) for x in range(1, 7))
    n = int(ab * 36)
    assert on > 0
    return P("Улаан, цэнхэр хоёр шоо шидэв. Улаан шооны тоог $x$, цэнхэр шооны тоог $y$ гэж $(x,\\ y)$ цэгийг тэмдэглэнэ. Зурагт боломжит бүх цэг ба нэг шулуун бий. Тэмдэглэсэн цэг шулуунаас дээш байх магадлал хэд вэ? Шулуун дээрх цэгийг тооцохгүй.", "A red and a blue die are rolled. The number on the red die is $x$, the number on the blue die is $y$, and the point $(x,\\ y)$ is marked. The figure shows all the possible points and a line. What is the probability that the marked point is above the line? A point on the line does not count.",
             m(ab), [(m(ab + on), "strict", ("Шулуун дээрх цэгүүдийг ч тоолжээ.", "The points on the line were counted too.")), (m(1 - ab - on), "wrong-side", ("Энэ нь цэг шулуунаас доош байх магадлал.", "That is the probability that the point is below the line.")), (m(1 - ab), "complement-given")],
             (f"$x = 1, 2, \\ldots, 6$ баганууд дахь шулуунаас дээших цэгүүд: ${cnt} = {n}$. Магадлал ${fr(n, 36)}$.", f"Points above the line in the columns $x = 1, 2, \\ldots, 6$: ${cnt} = {n}$. The probability is ${fr(n, 36)}$."),
             ("Цэгүүдийг баганаар нь тоолоорой.", "Count the points column by column."), [eq(f"Rational({cnt},36)", ab)], fig=plane(x=(0, 7), y=(0, 7), points=DICE, lines=[(k, b)]))


def coins(n, ok):
    return pr(product((0, 1), repeat=n), ok)


GAME = {
    1: (("$3$ зоос шидэхэд бүгд ижил талаараа буух", "$3$ coins are tossed and all show the same side"), coins(3, lambda t: sum(t) in (0, 3)), (2, 8)),
    2: (("хоёр шоо шидэхэд тоонууд тэнцүү эсвэл нийлбэр нь $8$ байх", "two dice show equal numbers or a sum of $8$"), pr(DICE, lambda t: t[0] == t[1] or sum(t) == 8), (10, 36)),
    3: (("$4$ зоос шидэхэд яг $2$ сүлдтэй тал буух", "$4$ coins are tossed and exactly $2$ land heads"), coins(4, lambda t: sum(t) == 2), (6, 16)),
    4: (("хоёр шооны нийлбэр дор хаяж $8$ байх", "the sum of two dice is at least $8$"), pr(DICE, lambda t: sum(t) >= 8), (15, 36)),
    5: (("$1$-ээс $5$ хүртэл дугаарласан картаас хоёрыг зэрэг авахад нийлбэр нь сондгой байх", "two cards taken together from cards numbered $1$ to $5$ have an odd sum"), pr(combinations(range(1, 6), 2), lambda t: sum(t) % 2 == 1), (6, 10)),
    6: (("хоёр шоо шидэхэд дор хаяж нэг нь $3$-т хуваагдах тоо байх", "two dice are rolled and at least one shows a multiple of $3$"), pr(DICE, lambda t: any(v % 3 == 0 for v in t)), (20, 36)),
}
assert all(v == Q(*c) for _, v, c in GAME.values())


@H.kind("compare", 3, [(1, 2, ((Q(1, 8), ("Гурван зоос бүгд сүлдтэй эсвэл бүгд тоотой талаараа бууж болно. Хоёр тохиолдлын нэгийг орхижээ.", "Three coins can all be heads or all be tails. One of the two cases was left out.")), (Q(11, 36), ("Хоёр шооны тоглоомд $(4,4)$ үр дүнг хоёр удаа тоолжээ.", "In the dice game the outcome $(4,4)$ was counted twice.")))),
                       (3, 4, ((Q(5, 18), ("Нийлбэр яг $8$ байх үр дүнг орхижээ. «Дор хаяж» гэдэгт $8$ өөрөө орно.", "The outcomes with a sum of exactly $8$ were left out. “At least” includes $8$ itself.")), (Q(1, 2), ("$2$ сүлдтэй тал бол шидсэн зоосны тэн хагас, гэхдээ ийм үр дүнгийн магадлал $\\frac{1}{2}$ биш.", "$2$ heads are half of the coins, but the probability of that result is not $\\frac{1}{2}$.")))),
                       (5, 6, ((Q(2, 3), ("Хоёр шооны магадлалыг $\\frac{1}{3} + \\frac{1}{3}$ гэж нэмжээ. Хоёуланд нь тийм тоо буух тохиолдол давхар тоологдсон.", "For the dice $\\frac{1}{3} + \\frac{1}{3}$ was added. The case where both dice show such a number was counted twice.")), (Q(3, 10), ("Картын таатай хосыг дараалалгүй, нийт хосыг дараалалтай тоолжээ.", "For the cards the favourable pairs were counted without order and all pairs with order."))))])
def _(i, j, extra):
    (g1, p1, c1), (g2, p2, c2) = GAME[i], GAME[j]
    p, o, n = max(p1, p2), min(p1, p2), 1 if p1 > p2 else 2
    T = [table([h, w], [["$1$", g1[k]], ["$2$", g2[k]]]) for k, (h, w) in enumerate((("Тоглоом", "Хожих нөхцөл"), ("Game", "You win if")))]
    return P(f"Оноо авахын тулд хоёр тоглоомын аль нэгийг нэг удаа тоглоно. Хожих магадлал нь илүү тоглоомыг олж, түүний хожих магадлалыг бичээрэй.{T[0]}", f"To win points you play one of two games once. Find the game with the greater probability of winning and write that probability.{T[1]}",
             m(p), [(m(o), "other-event", ("Энэ нь нөгөө тоглоомын магадлал. Тэр нь бага.", "That is the probability for the other game, which is smaller.")), *[(m(v), "miscount", t) for v, t in extra]],
             (f"$1$-р тоглоом: ${fr(*c1)}$. $2$-р тоглоом: ${fr(*c2)}$. ${rat(p)} > {rat(o)}$ тул ${n}$-р тоглоомд хожих магадлал илүү.", f"Game $1$: ${fr(*c1)}$. Game $2$: ${fr(*c2)}$. ${rat(p)} > {rat(o)}$, so game ${n}$ gives the greater probability."),
             ("Тоглоом бүрийн нийт ба таатай үр дүнг тоолоод, бутархайнуудыг жишээрэй.", "Count all and the favourable outcomes of each game, then compare the fractions."), [f"Eq(Max(Rational({c1[0]},{c1[1]}),Rational({c2[0]},{c2[1]})), {S(p)})"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхам шаардана. Магадлалыг хялбарчилсан бутархайгаар бичнэ.", "These need several steps. Write probabilities as fractions in lowest terms."),
         ("Танил биш нөхцөлд боломжит үр дүнгийн орныг өөрөө байгуулах.", "Build the outcome space yourself in an unfamiliar situation."),
         ("Тэгш хэм, гүйцээлт, эсвэл жижиг тоон дээрх туршилтаас эхлээрэй.", "Start from symmetry, a complement, or a small case."))


@Z.kind("reverse", 3, [(10,), (12,), (9,)])
def _(n):
    f = lambda k: pr(combinations(range(k), 2), lambda t: t[1] - t[0] == 1)
    p = f(n)
    assert [t for t in range(2, 30) if f(t) == p] == [n]
    al = F("n(n - 1)", 2)
    return P(f"$1$-ээс $n$ хүртэл дугаарласан $n$ картаас хоёрыг санамсаргүйгээр зэрэг авна. Хоёр тоо дараалсан натурал тоо байх магадлал ${rat(p)}$. $n$ хэдтэй тэнцүү вэ?", f"Two cards are taken at random at the same time from $n$ cards numbered $1$ to $n$. The probability that the two numbers are consecutive is ${rat(p)}$. What is $n$?",
             f"${n}$", [(f"${n + 1}$", "pairs-miscounted", ("Дараалсан хос $n$ биш, $n - 1$ бий.", "There are $n - 1$ consecutive pairs, not $n$.")), (f"${n - 1}$", "halfway", ("Энэ нь дараалсан хосын тоо.", "That is the number of consecutive pairs.")), (f"${comb(n, 2)}$", "halfway", ("Энэ нь бүх хосын тоо.", "That is the number of all pairs."))],
             (f"Дараалсан хос $n - 1$, нийт хос ${al}$. Магадлал $(n - 1) \\div {al} = {F(2, 'n')}$. ${F(2, 'n')} = {rat(p)}$ тул $n = {n}$.", f"There are $n - 1$ consecutive pairs and ${al}$ pairs in all. The probability is $(n - 1) \\div {al} = {F(2, 'n')}$. ${F(2, 'n')} = {rat(p)}$, so $n = {n}$."),
             ("Дараалсан хосыг $n = 4$, $n = 5$ үед тоолоод зүй тогтлыг олоорой.", "Count the consecutive pairs for $n = 4$ and $n = 5$ and find the pattern."), [f"Eq(({n}-1)/binomial({n},2), {S(p)})"])


@Z.kind("multi-step", 3, [(7, 0), (6, 1), (8, 2)])
def _(n, w):
    ok = [lambda t: t.index(0) < min(t.index(1), t.index(2)), lambda t: t.index(0) < t.index(1) < t.index(2), lambda t: t.index(0) < min(t.index(1), t.index(2), t.index(3))][w]
    p = pr(permutations(range(n)), ok)
    assert p == [Q(1, 3), Q(1, 6), Q(1, 4)][w]
    ev = [("Ану нь Бат, Дорж хоёулангаас нь урд зогсох", "Anu stands ahead of both Bat and Dorj"), ("Ану Батаас урд, Бат Доржоос урд зогсох", "Anu stands ahead of Bat and Bat stands ahead of Dorj"), ("Ану нь Бат, Дорж, Сараа гурвуулангаас нь урд зогсох", "Anu stands ahead of all three of Bat, Dorj and Saraa")][w]
    why = [("Ану, Бат, Дорж гурвын хэн нь ч гурвынхаа хамгийн урд байх нь адил боломжтой. Бусад хүн үүнд нөлөөлөхгүй. Магадлал $\\frac{1}{3}$.", "Each of Anu, Bat and Dorj is equally likely to be the first of the three. The other people do not matter. The probability is $\\frac{1}{3}$."),
           ("Гурван хүний хоорондох $3! = 6$ дараалал адил боломжтой, нэг нь таатай. Бусад хүн үүнд нөлөөлөхгүй. Магадлал $\\frac{1}{6}$.", "The $3! = 6$ orders of the three are equally likely and one is favourable. The other people do not matter. The probability is $\\frac{1}{6}$."),
           ("Ану, Бат, Дорж, Сараа дөрвийн хэн нь ч дөрвийнхөө хамгийн урд байх нь адил боломжтой. Бусад хүн үүнд нөлөөлөхгүй. Магадлал $\\frac{1}{4}$.", "Each of Anu, Bat, Dorj and Saraa is equally likely to be the first of the four. The other people do not matter. The probability is $\\frac{1}{4}$.")][w]
    mult = ("Хүн тус бүртэй жиших $\\frac{1}{2}$ магадлалуудыг үржүүлжээ. Ану нэг хүнээс урд байвал бусдаас нь урд байх боломж нь ихэснэ.", "The probabilities $\\frac{1}{2}$ for each other person were multiplied. If Anu is ahead of one person, she is more likely to be ahead of another too.")
    one = (m(Q(1, 2)), "not-equally", ("Ануг зөвхөн нэг хүнтэй жишжээ.", "Anu was compared with only one person."))
    wr = [[(m(Q(1, 4)), "multiplied", mult), one, (m(Q(1, 7)), "other-event", ("Энэ нь Ану бүх хүний хамгийн урд зогсох магадлал.", "That is the probability that Anu is first in the whole line."))],
          [(m(Q(1, 4)), "multiplied", ("Хоёр нөхцөлийн $\\frac{1}{2}$ магадлалуудыг үржүүлжээ. Эдгээр нөхцөл бие биедээ нөлөөлнө.", "The probabilities $\\frac{1}{2}$ of the two conditions were multiplied. These conditions affect each other.")), (m(Q(1, 3)), "condition-lost", ("Энэ нь Ану гурвынхаа хамгийн урд байх магадлал. Бат, Дорж хоёрын дараалал ч чухал.", "That is the probability that Anu is first of the three. The order of Bat and Dorj matters too.")), (m(Q(1, 30)), "other-event", ("Гурвыг зэрэгцэн зогсоно гэж үзжээ. Хооронд нь өөр хүн байж болно.", "This assumes that the three stand next to one another. Other people may stand between them."))],
          [(m(Q(1, 8)), "multiplied", mult), one, (m(Q(1, 24)), "condition-lost", ("Дөрвүүлэнгийнх нь дарааллыг тогтоожээ. Бат, Дорж, Сараа гурав дурын дарааллаар зогсож болно.", "This fixes the order of all four. Bat, Dorj and Saraa may stand in any order."))]][w]
    if w == 1:
        assert pr(permutations(range(n)), lambda t: t.index(1) == t.index(0) + 1 and t.index(2) == t.index(1) + 1) == Q(1, 30)
    return P(f"${n}$ хүн нэг дараалалд санамсаргүйгээр зогсов. {ev[0]} магадлал хэд вэ? Тэдний хооронд өөр хүн байж болно.", f"${n}$ people stand in one line in random order. What is the probability that {ev[1]}? Other people may stand between them.",
             m(p), wr, why, ("Зөвхөн нэр нь дурдагдсан хүмүүсийн хоорондох дарааллыг хараарай.", "Look only at the order of the people who are named."), [["Eq(Rational(factorial(2),factorial(3)), Rational(1,3))"], ["Eq(Rational(1,factorial(3)), Rational(1,6))"], ["Eq(Rational(factorial(3),factorial(4)), Rational(1,4))"]][w])


@Z.kind("modelling", 3, [(10, 15, 3), (8, 12, 2), (10, 20, 4)])
def _(a, b, t):
    p = 1 - Q((a - t) * (b - t), a * b)
    assert pr(product(range(2 * a), range(2 * b)), lambda c: c[0] < 2 * t or c[1] < 2 * t) == p
    st = 1 if b < 16 else 2
    ex = F(f"{a - t} \\cdot {b - t}", f"{a} \\cdot {b}")
    return P(f"Буудалд нэг дэх автобус ${a}$ минут тутамд, хоёр дахь автобус ${b}$ минут тутамд ирдэг. Санамсаргүй агшинд буудалд ирсэн хүн нэг дэх автобусыг $x$ минут, хоёр дахийг $y$ минут хүлээх байсан. $(x,\\ y)$ цэг зургийн тэгш өнцөгт дотор хаана ч адил боломжтой байна гэж үзье. Хоёр автобусын дор хаяж нэг нь ${t}$ минут хүрэхгүй хугацаанд ирэх магадлал хэд вэ?", f"At a stop the first bus comes every ${a}$ minutes and the second bus comes every ${b}$ minutes. A person who reaches the stop at a random moment would wait $x$ minutes for the first bus and $y$ minutes for the second. Suppose that the point $(x,\\ y)$ is equally likely to be anywhere in the rectangle in the figure. What is the probability that at least one of the two buses comes in less than ${t}$ minutes?",
             m(p), [(m(Q(t, a) + Q(t, b)), "overlap-twice", (f"Хоёр автобус хоёулаа ${t}$ минут хүрэхгүй хугацаанд ирэх тохиолдлыг хоёр удаа тоолжээ.", f"The case where both buses come in less than ${t}$ minutes was counted twice.")), (m(1 - p), "complement-given"), (m(Q(t * t, a * b)), "other-event", (f"Энэ нь хоёр автобус хоёулаа ${t}$ минут хүрэхгүй хугацаанд ирэх магадлал.", f"That is the probability that both buses come in less than ${t}$ minutes."))],
             (f"Гүйцээлт нь $x \\ge {t}$ ба $y \\ge {t}$. Энэ нь ${a - t} \\times {b - t}$ хэмжээтэй тэгш өнцөгт. $1 - {ex} = {rat(p)}$.", f"The complement is $x \\ge {t}$ and $y \\ge {t}$, a ${a - t} \\times {b - t}$ rectangle. $1 - {ex} = {rat(p)}$."),
             (f"Гүйцээлтийг аваарай: ${t}$ минутын дотор аль ч автобус ирэхгүй.", f"Use the complement: neither bus comes within ${t}$ minutes."), [eq(f"1-Rational(({a}-{t})*({b}-{t}),{a}*{b})", p)],
             fig=tuple(plane(x=(0, a + st), y=(0, b + st), data=True, xStep=st, yStep=st, paths=[[(0, 0), (a, 0), (a, b), (0, b), (0, 0)]], xLabel=u, yLabel=v) for u, v in (("x, минут", "y, минут"), ("x, minutes", "y, minutes"))))


@Z.kind("multi-step", 3, [(4,), (5,), (6,)])
def _(n):
    N = 2 ** n
    sp = list(product((0, 1), repeat=n))
    ok = lambda t: all(not (a and b) for a, b in zip(t, t[1:]))
    p = pr(sp, ok)
    by = [sum(1 for t in sp if sum(t) == j and ok(t)) for j in range(n + 1)]
    k = sum(by)
    L = [comb(n - j + 1, j) for j in range(n + 1) if by[j]]
    assert L == [x for x in by if x]
    s = " + ".join(map(str, L))
    return P(f"Зурагт эгнээгээр байрласан ${n}$ чийдэнг үзүүлэв. Чийдэн бүр асаалттай эсвэл унтраалттай, бүх ${N}$ байдал адил боломжтой. Зэргэлдээ ямар ч хоёр чийдэн зэрэг асаалттай биш байх магадлал хэд вэ?", f"The figure shows ${n}$ lamps in a row. Each lamp is on or off, and all ${N}$ states are equally likely. What is the probability that no two neighbouring lamps are both on?",
             m(p), [(m(Q(k - 1, N)), "empty-missed", ("Бүх чийдэн унтраалттай байдлыг орхижээ. Тэр ч нөхцөлийг хангана.", "The state with all lamps off was left out. It satisfies the condition too.")), (m(Q(n + 1, N)), "case-missed", ("Хамгийн ихдээ нэг чийдэн асаалттай байдлыг л тоолжээ. Зэргэлдээ биш хоёр чийдэн асаалттай байж болно.", "Only the states with at most one lamp on were counted. Two lamps that are not neighbours may be on.")), (m(1 - p), "complement-given"), (m(Q(1, 4)), "one-pair", ("Энэ нь тодорхой хоёр чийдэн зэрэг асаалттай байх магадлал.", "That is the probability that two particular lamps are both on."))],
             (f"$0$, $1$, $2$ гэх мэт асаалттай чийдэнгийн тоогоор ангилж тоолбол ${s} = {k}$ байдал таатай. Магадлал ${fr(k, N)}$.", f"Counting separately for $0$, $1$, $2$ and so on lamps that are on gives ${s} = {k}$ favourable states. The probability is ${fr(k, N)}$."),
             ("Асаалттай чийдэнгийн тоогоор ангилж тоолоорой.", "Count separately by the number of lamps that are on."), [eq(f"Rational({s},2**{n})", p)], fig=slots([""] * n))


PARTS = [A, B, C_, D, E_, O_, G, H, Z]
