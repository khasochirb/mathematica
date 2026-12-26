# -*- coding: utf-8 -*-
"""Probability and Statistics 6 · Conditional probability and independence.

Skill: let new information cut the sample space down, multiply along a chain of
events, add across cases, and turn a condition round (from effect to cause).
What goes wrong: the old total stays in the denominator, P(A|B) is taken for
P(B|A), dependent events are multiplied as if independent, rates of groups of
different sizes are averaged, and the size of a rare group is forgotten.
Can do it: reads a story, says what is known, draws the tree or the table,
picks the right paths and divides by the probability of what is known.
"""
from fractions import Fraction as Fr
from itertools import permutations, product
from math import comb, factorial as fa

from bank_kit import WHY, P, Part, dec, geo_fig, nline, note, plane, rat, seg, table
from chart_kit import slots, spinner, square_model, tree, venn, venn3
from sympy import Rational as Q

UNIT, PREFIX = "conditional-probability", "pst-cp"
TITLE = ("Нөхцөлт магадлал ба хараат бус байдал", "Conditional Probability & Independence")
BLURB = ("Мэдээлэл магадлалыг хэрхэн өөрчилдөг вэ: нөхцөлт магадлал, үржвэрийн дүрэм, хараат бус үзэгдэл, бүтэн магадлал, Байесийн томьёо.",
         "How information changes a probability: conditional probability, the multiplication rule, independence, total probability and Bayes' theorem.")
MASTERY = {
    "skill": ("Мэдэгдсэн зүйлээр үр дүнг хязгаарлаж нөхцөлт магадлал олох, модны схемээр үржүүлж нэмэх, үр дагавраас шалтгаан руу буцаж бодох.",
              "Use what is known to limit the outcomes, multiply and add on a tree, and reason back from an effect to its cause."),
    "mistakes": [
        ("Нөхцөл мэдэгдсэн хойно хуучин нийт тоог хуваарьт үлдээх.", "Keeping the old total in the denominator after a condition is known."),
        ("$P(A \\mid B)$ ба $P(B \\mid A)$ хоёрыг андуурах.", "Mixing up $P(A \\mid B)$ and $P(B \\mid A)$."),
        ("Хамаарах үзэгдлийн магадлалыг хараат бус мэт үржүүлэх.", "Multiplying the probabilities of dependent events as if they were independent."),
        ("Нийцгүй үзэгдлийг хараат бус гэж бодох.", "Thinking that mutually exclusive events are independent."),
        ("Өөр хэмжээтэй бүлгүүдийн хувийг шууд дундажлах.", "Averaging the rates of groups of different sizes."),
        ("Шинжилгээ эерэг гарсан хүн өвчтэй байх магадлалыг олохдоо өвчин ховор эсэхийг тооцохгүй байх.", "Ignoring how rare the condition is when a test is positive."),
    ],
    "canDo": ("Өгүүлбэрээс юу мэдэгдсэнийг ялгаж, схем эсвэл хүснэгт зохион, тохирох замуудыг мэдэгдсэн үзэгдлийн магадлалд хуваана.",
              "Tell from a story what is known, make a tree or a table, and divide the paths that fit by the probability of what is known."),
}
AON = ("«Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", "Write one of the answers “always”, “sometimes”, “never”.")
WHY.update({
    "old-total": ("Хуваарьт бүх үр дүнг үлдээжээ. Мэдэгдсэн нөхцөлд тохирохыг нь л үлдээнэ.", "The denominator still holds every outcome. Keep only those that fit what is known."),
    "condition-only": ("Энэ нь мэдэгдсэн нөхцөлийн өөрийнх нь магадлал.", "That is the probability of the known condition itself."),
    "no-condition": ("Энэ нь нөхцөлгүй үеийн магадлал.", "That is the probability without the condition."),
    "opposite": ("Энэ нь эсрэг үзэгдлийн магадлал.", "That is the probability of the opposite event."),
    "path-only": ("Энэ нь бүтэн замын магадлал. Түүнийг мэдэгдсэн үзэгдлийн магадлалд хуваана.", "That is the probability of the whole path. Divide it by the probability of what is known."),
    "reversed": ("Нөхцөл ба үзэгдлийн байрыг сольжээ.", "The condition and the event have changed places."),
    "not-updated": ("Өмнөх сугалалтын дараах тоог бүрэн шинэчлээгүй байна.", "The numbers were not fully updated after the earlier draws."),
    "other-value": ("Энэ нь бодолтын өөр хэсгийн утга. Асуултыг дахин уншаарай.", "That value belongs to another step. Read the question again."),
    "unweighted": ("Тохиолдлууд ижил магадлалтай биш. Тус бүрийг өөрийн магадлалаар нь үржүүлнэ.", "The cases are not equally likely. Multiply each by its own probability."),
    "path-missing": ("Нэг замыг орхижээ.", "One path was left out."),
    "wrong-word": ("Хэд хэдэн жишээ авч шалгаарай. Энэ хариулт таарахгүй.", "Test the claim with several examples. This answer does not hold."),
    "cannot-tell": ("Өгсөн мэдээллээр тогтоож болно.", "The given information is enough to decide."),
    "assumed-independent": ("Энд хоёр үзэгдлийг хараат бус гэж үзэж болохгүй.", "The two events cannot be treated as independent here."),
})
FR = (" Хураасан энгийн бутархайгаар бичээрэй.", " Write a fraction in lowest terms.")
DC = (" Аравтын бутархайгаар бичээрэй.", " Write a decimal.")


# --- helpers ---------------------------------------------------------------
def m(v):
    return f"${rat(v)}$"


def D_(v):
    return f"${dec(v)}$"


def N(v):
    return f"${v}$"


def pc(v):
    return f"${dec(v)}\\%$"


def d(p):
    """Hundredths as an exact decimal text: 40 -> 0.4."""
    return dec(Q(p) / 100)


def ws(*pairs, f=m, top=1):
    """Wrong values with their tags; values that cannot be answers are dropped."""
    return [(f(p[0]), *p[1:]) for p in pairs if p[0] is not None and p[0] > 0 and (top is None or p[0] < top)]


def _s(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def eq(a, v):
    return f"Eq({a}, {_s(v)})"


def fr(v):
    v = Q(v)
    return Fr(int(v.p), int(v.q))


def cnd(space, ev, given):
    """P(ev | given), by adding up a list of equally likely outcomes or of (weight, outcome) pairs with Fraction weights."""
    space = [s if isinstance(s, tuple) and isinstance(s[0], Fr) else (Fr(1), s) for s in space]
    x = sum((w for w, s in space if given(s) and ev(s)), Fr(0)) / sum(w for w, s in space if given(s))
    return Q(x.numerator, x.denominator)


def words(k):
    """An always/sometimes/never answer: the right one, then the wrong ones."""
    w = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    return w[k], [(x, "wrong-word") for i, x in enumerate(w) if i != k] + [(("тогтоох боломжгүй", "impossible to tell"), "cannot-tell")]


ANY = lambda s: True
DICE = list(product(range(1, 7), repeat=2))
CL = {"r": ("улаан", "red"), "w": ("цагаан", "white"), "b": ("хөх", "blue")}


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Нөхцөл үр дүнг цөөлнө", "A condition leaves fewer outcomes"),
         ("Мэдэгдсэн нөхцөлд тохирох үр дүнг л үлдээгээд, тэдгээрээс таатайг нь тоолно.", "Keep only the outcomes that fit what is known, then count the favourable ones among them."),
         ("Мэдээлэл өгсний дараа боломжит үр дүнг цөөлж магадлал олох.", "Find a probability after new information has made the outcomes fewer."),
         ("Хуваарьт нөхцөлд тохирох үр дүнгийн тоо, хүртвэрт тэдгээрийн дундах таатай үр дүнгийн тоо бичигдэнэ.", "The denominator counts the outcomes that fit the condition; the numerator counts the favourable ones among them."))


@A.kind("figure", 1, [([1, 2, 3, 4, 5, 3, 2, 5], ("$2$-оос их", "greater than $2$"), lambda x: x > 2, 5), ([2, 5, 6, 1, 6, 4, 6, 3, 2, 4], ("тэгш", "even"), lambda x: x % 2 == 0, 6), ([1, 3, 2, 3, 5, 4, 3, 1, 2], ("сондгой", "odd"), lambda x: x % 2 == 1, 3)])
def _(L, c, ok, t):
    n, g, k = len(L), sum(map(ok, L)), L.count(t)
    v = Q(k, g)
    assert v == cnd(list(enumerate(L)), lambda s: s[1] == t, lambda s: ok(s[1]))
    return P(f"Эргэгчийн бүх хэсэг тэнцүү. Сум {c[0]} тоон дээр зогссон гэдгийг мэдэв. Тэр тоо ${t}$ байх магадлал хэд вэ?{FR[0]}", f"All sectors of the spinner are equal. You know that the arrow has stopped on a number that is {c[1]}. What is the probability that the number is ${t}$?{FR[1]}",
             m(v), ws((Q(k, n), "old-total"), (Q(g, n), "condition-only"), (Q(1, g), "path-missing", (f"${t}$ гэсэн хэсэг нэгээс олон бий.", f"More than one sector has the number ${t}$.")), (1 - v, "opposite")),
             (f"Нөхцөлд ${g}$ хэсэг тохирно. Тэдний ${k}$ нь ${t}$ гэсэн тоотой: ${rat(v)}$.", f"The condition leaves ${g}$ sectors, and ${k}$ of them show ${t}$: ${rat(v)}$."),
             ("Нөхцөлд тохирохгүй хэсгүүдийг дарж харвал хэдэн хэсэг үлдэх вэ?", "Cover the sectors that do not fit the condition. How many are left?"), [eq(f"Rational({k},{n})/Rational({g},{n})", v)],
             fig=spinner([(x, 360 / n) for x in L]))


@A.kind("figure", 2, [(("улаан шооны тоо хөхийнхөөс их", "the red number is greater than the blue one"), lambda r, b: r > b, ("улаан шоо $6$ буусан", "the red die shows $6$"), lambda r, b: r == 6),
                      (("хоёр тооны нийлбэр $5$-аас ихгүй", "the sum of the two numbers is at most $5$"), lambda r, b: r + b <= 5, ("хоёр шоо ижил тоо буусан", "the two dice show the same number"), lambda r, b: r == b),
                      (("дор хаяж нэг шоо $5$ буусан", "at least one die shows $5$"), lambda r, b: 5 in (r, b), ("хоёр тооны нийлбэр тэгш", "the sum of the two numbers is even"), lambda r, b: (r + b) % 2 == 0)])
def _(c, C_, e, E):
    n, k, u = sum(C_(*s) for s in DICE), sum(C_(*s) and E(*s) for s in DICE), sum(E(*s) for s in DICE)
    v = Q(k, n)
    figs = tuple(plane(x=(0, 7), y=(0, 7), points=DICE, data=True, xStep=1, yStep=1, xLabel=("Улаан", "Red")[i], yLabel=("Хөх", "Blue")[i]) for i in (0, 1))
    return P(f"Улаан, хөх хоёр шоо шидэв. Зургийн цэг бүр нэг үр дүн. Танд зөвхөн нэг зүйл мэдэгдэв: {c[0]}. Энэ үед {e[0]} байх магадлал хэд вэ?{FR[0]}", f"A red die and a blue die are rolled. Each point in the figure is one outcome. You are told only one thing: {c[1]}. What is the probability that {e[1]}?{FR[1]}",
             m(v), ws((Q(k, 36), "old-total"), (Q(n, 36), "condition-only"), (Q(u, 36), "no-condition"), (1 - v, "opposite")),
             (f"Нөхцөлд ${n}$ цэг тохирно. Тэдний ${k}$ нь таатай: ${rat(v)}$.", f"The condition leaves ${n}$ points, and ${k}$ of them are favourable: ${rat(v)}$."),
             ("Нөхцөлд тохирох цэгүүдийг эхлээд дугуйлаарай.", "First circle the points that fit the condition."), [eq(f"Rational({k},36)/Rational({n},36)", v)], fig=figs)


@A.kind("figure", 2, [([200, 180, 150, 90, 30], 2, 3), ([500, 450, 360, 210, 60], 1, 4), ([120, 108, 90, 60, 24], 3, 4)])
def _(L, g, y):
    x = L[y - 1] - L[y]
    v = Q(x, L[g])
    life = [next((i for i in range(1, 5) if j >= L[i]), 5) for j in range(L[0])]  # the year in which lamp j fails
    assert v == cnd(life, lambda t: t == y, lambda t: t > g)
    ys = f"${g}$ {'year' if g == 1 else 'years'}"
    T = [table([("Жил", "Years")[k], *(f"${i}$" for i in range(5))], [[("Асаж байгаа", "Still working")[k], *map(N, L)]]) for k in (0, 1)]
    return P(f"${L[0]}$ чийдэнг туршив. Хэдэн жилийн дараа хэд нь асаж байсныг хүснэгтэд бичжээ. Нэг чийдэн ${g}$ жилийн дараа асаж байв. Энэ чийдэн {'дөрөв' if y == 4 else 'гурав'} дэх жилдээ шатах магадлал хэд вэ?{FR[0]}{T[0]}", f"${L[0]}$ lamps were tested. The table shows how many still worked after each number of years. One lamp was working after {ys}. What is the probability that it fails during its {'fourth' if y == 4 else 'third'} year?{FR[1]}{T[1]}",
             m(v), ws((Q(x, L[0]), "old-total"), (Q(L[y], L[g]), "other-value", (f"Энэ нь ${y}$ жилийн дараа асаж байх магадлал.", f"That is the probability of still working after ${y}$ years.")), (Q(x, L[y - 1]) if g != y - 1 else None, "old-total", (f"Нөхцөл нь ${g}$ жилийн дараа асаж байсан гэдэг.", f"The condition is that it worked after {ys}.")), (Q(L[g], L[0]), "condition-only")),
             (f"Нөхцөлд ${L[g]}$ чийдэн тохирно. Асуусан жилд ${L[y - 1]} - {L[y]} = {x}$ нь шатсан: ${rat(v)}$.", f"The condition leaves ${L[g]}$ lamps. In that year ${L[y - 1]} - {L[y]} = {x}$ of them failed: ${rat(v)}$."),
             ("Асуусан жилийн эхэнд, төгсгөлд хэдэн чийдэн асаж байсан бэ?", "How many lamps worked at the start and at the end of that year?"), [eq(f"Rational({L[y - 1]}-{L[y]}, {L[g]})", v)])


@A.kind("modelling", 2, [(20, 5, 6), (30, 12, 3), (24, 8, 10)])
def _(T, w, k):
    v = Q(k, T - w)
    assert v == cnd(range(T), lambda t: t < w + k, lambda t: t >= w)  # minute by minute
    return P(f"Таныг буудалд ирснээс хойш ${T}$ минутын дотор автобус заавал ирнэ. Энэ хугацааны аль ч агшинд ирэх боломж нь адил. Та ${w}$ минут хүлээхэд автобус ирсэнгүй. Дараагийн ${k}$ минутад ирэх магадлал хэд вэ?{FR[0]}", f"A bus is certain to come within ${T}$ minutes after you reach the stop, and every moment of that time is equally likely. You have waited ${w}$ minutes and no bus has come. What is the probability that it comes in the next ${k}$ minutes?{FR[1]}",
             m(v), ws((Q(k, T), "old-total", (f"Өнгөрсөн ${w}$ минутыг хасаагүй байна.", f"The ${w}$ minutes that have passed were not taken away.")), (Q(w + k, T), "no-condition", (f"Энэ нь эхнээсээ ${w + k}$ минутын дотор ирэх магадлал.", f"That is the probability of coming in the first ${w + k}$ minutes.")), (1 - v, "opposite")),
             (f"${T} - {w} = {T - w}$ минут үлдсэн. Тэдний ${k}$ нь таатай: ${rat(v)}$.", f"${T} - {w} = {T - w}$ minutes are left, and ${k}$ of them are favourable: ${rat(v)}$."),
             ("Автобус ирэх боломжтой хэдэн минут үлдсэн бэ?", "How many minutes are left in which the bus can come?"), [eq(f"Rational({k},{T})/(1-Rational({w},{T}))", v)])


@A.kind("compare", 3, [(2,), (3,), (4,)])
def _(n):
    T = list(product("HT", repeat=n))
    p, q = cnd(T, lambda s: "T" not in s, lambda s: s[0] == "H"), cnd(T, lambda s: "T" not in s, lambda s: "H" in s)
    v, a, b = p - q, 2 ** (n - 1), 2 ** n - 1
    return P(f"Зоосыг ${n}$ удаа шидэв. Эхний удаа сүлдтэй тал буусныг мэдсэн үед бүгд сүлдтэй тал байх магадлалыг $p$ гэе. Дор хаяж нэг удаа сүлдтэй тал буусан гэдгийг л мэдсэн үед бүгд сүлдтэй тал байх магадлалыг $q$ гэе. $p - q$ хэд вэ?{FR[0]}", f"A coin is tossed ${n}$ times. Let $p$ be the probability that every toss is heads if you know that the first toss was heads. Let $q$ be the probability that every toss is heads if you know only that at least one toss was heads. What is $p - q$?{FR[1]}",
             m(v), ws((Q(1, 2 ** n), "old-total", ("$q$-г олохдоо нэг ч сүлдтэй тал буугаагүй үр дүнг хасаагүй байна.", "The outcome with no heads was not taken out when finding $q$.")), (p, "other-value", ("Энэ нь $p$. Одоо $q$-г хасна.", "That is $p$. Now subtract $q$.")), (q, "other-value", ("Энэ нь $q$. Үүнийг $p$-ээс хасна.", "That is $q$. Subtract it from $p$."))),
             (f"Эхний шидэлт мэдэгдвэл ${a}$ үр дүн үлдэнэ: $p = {rat(p)}$. Нэг ч сүлдтэй тал буугаагүй үр дүнг хасвал ${b}$ үлдэнэ: $q = {rat(q)}$. $p - q = {rat(v)}$.", f"If the first toss is known, ${a}$ outcomes are left: $p = {rat(p)}$. If only the outcome with no heads is ruled out, ${b}$ are left: $q = {rat(q)}$. $p - q = {rat(v)}$."),
             ("Мэдээлэл бүрийн дараа хэдэн үр дүн үлдэхийг тусад нь тоолоорой.", "Count how many outcomes are left after each piece of information."), [eq(f"Rational(1,2**({n}-1)) - 1/(Rational(2)**{n}-1)", v)])


@A.kind("multi-step", 3, [(5, ("Ану хамгийн сүүлд", "Anu finished last"), lambda s: s[-1] == "A", 4, ("Ану сүүлд орсон бол Бат заавал түүнээс түрүүлсэн", "If Anu is last, Bat is certainly ahead of her")),
                          (7, ("Ану хоёрдугаарт", "Anu finished second"), lambda s: s[1] == "A", 5, ("Ану хоёрдугаарт орсон бол Бат нэгдүгээрт орсон", "If Anu is second, Bat must be first")),
                          (6, ("Бат нэгдүгээрт", "Bat finished first"), lambda s: s[0] == "B", 5, ("Бат нэгдүгээрт орсон бол Анугаас заавал түрүүлсэн", "If Bat is first, he is certainly ahead of Anu"))])
def _(n, e, ok, k, why):
    v = cnd(permutations("ABCDEFG"[:n]), ok, lambda s: s.index("B") < s.index("A"))
    f, h = fa(k), fa(n) // 2
    assert v == Q(f, h)
    return P(f"Ану, Бат хоёр болон өөр ${n - 2}$ хүүхэд уралдав. Тэнцсэн хүн байхгүй, барианд орох бүх дараалал ижил боломжтой. Бат Анугаас түрүүлж орсныг мэдэв. {e[0]} орсон байх магадлал хэд вэ?{FR[0]}", f"Anu, Bat and ${n - 2}$ other children ran a race. Nobody tied, and every finishing order is equally likely. You learn that Bat finished ahead of Anu. What is the probability that {e[1]}?{FR[1]}",
             m(v), ws((Q(1, n), "no-condition"), (Q(1, 2), "condition-only", ("Энэ нь Бат Анугаас түрүүлэх магадлал.", "That is the probability that Bat is ahead of Anu.")), (Q(1, n - 1), "old-total", ("Үлдсэн дарааллуудад байр бүр ижил боломжтой биш болсон.", "Among the orders that are left, the places are no longer equally likely.")), (1 - v, "opposite")),
             (f"Дарааллын тэн хагаст нь Бат Анугаас түрүүлнэ: ${n}! : 2 = {h}$. {why[0]}, үлдсэн хүүхдүүд ${k}! = {f}$ янзаар орно. Магадлал ${rat(v)}$.", f"Bat is ahead of Anu in half of the orders: ${n}! : 2 = {h}$. {why[1]}, and the others can finish in ${k}! = {f}$ ways. The probability is ${rat(v)}$."),
             ("Бүх дарааллын аль хэсэгт нь Бат Анугаас түрүүлэх вэ?", "In what part of all the orders is Bat ahead of Anu?"), [eq(f"factorial({k})/(factorial({n})/2)", v)])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Томьёо ба нөхцөлийн чиглэл", "The formula and its direction"),
         ("$P(A \\mid B)$ нь $B$ үзэгдэл болсон үед $A$ үзэгдэл болох магадлал.", "$P(A \\mid B)$ is the probability of $A$ when it is known that $B$ has happened."),
         ("Нөхцөлт магадлалыг томьёо, Венн диаграмм, өгүүлбэрээс олж, чиглэлийг нь ялгах.", "Find conditional probabilities from the formula, a Venn diagram or words, and tell the two directions apart."),
         ("$P(A \\mid B) = \\frac{P(A \\cap B)}{P(B)}$. Энд $A$ нь асуусан үзэгдэл, $B$ нь мэдэгдсэн үзэгдэл.", "$P(A \\mid B) = \\frac{P(A \\cap B)}{P(B)}$, where $A$ is the event asked about and $B$ is the event that is known."))


@B.kind("stripped-drill", 1, [(0, 30, 60, 12), (1, 30, 75, 15), (2, 40, 80, 24)])
def _(w, ba, ab, both):
    pa, pb = Q(both, ba), Q(both, ab)
    assert pa + pb - Q(both, 100) <= 1
    v = [Q(ab, 100), Q(ba, 100), 1 - Q(ab, 100)][w]
    s = ["P(A \\mid B)", "P(B \\mid A)", "P(\\bar{A} \\mid B)"][w]
    st = [(f"$A$ нь бороо орох, $B$ нь автобус хоцрох үзэгдэл. Бороотой өдрүүдийн ${ba}\\%$-д автобус хоцордог. Автобус хоцорсон өдрүүдийн ${ab}\\%$-д бороо ордог. Бүх өдрийн ${both}\\%$-д бороо ч орж, автобус ч хоцордог.", f"$A$ is the event that it rains and $B$ that the bus is late. The bus is late on ${ba}\\%$ of rainy days. It rains on ${ab}\\%$ of the days when the bus is late. On ${both}\\%$ of all days it rains and the bus is late."),
          (f"$A$ нь сурагч сагсан бөмбөг тоглодог, $B$ нь усанд сэлдэг байх үзэгдэл. Сагсан бөмбөг тоглодог сурагчдын ${ba}\\%$ нь усанд сэлдэг. Усанд сэлдэг сурагчдын ${ab}\\%$ нь сагсан бөмбөг тоглодог. Бүх сурагчийн ${both}\\%$ нь хоёуланг нь хийдэг.", f"$A$ is the event that a pupil plays basketball and $B$ that the pupil swims. Of those who play basketball ${ba}\\%$ swim. Of those who swim ${ab}\\%$ play basketball. ${both}\\%$ of all pupils do both."),
          (f"$A$ нь ном роман байх, $B$ нь орчуулга байх үзэгдэл. $\\bar{{A}}$ нь $A$-ийн эсрэг үзэгдэл. Номын сангийн романуудын ${ba}\\%$ нь орчуулга. Орчуулгуудын ${ab}\\%$ нь роман. Бүх номын ${both}\\%$ нь орчуулгын роман.", f"$A$ is the event that a book is a novel and $B$ that it is a translation. $\\bar{{A}}$ is the opposite of $A$. In a library ${ba}\\%$ of the novels are translations. ${ab}\\%$ of the translations are novels. ${both}\\%$ of all the books are translated novels.")][w]
    why = [(f"Зураасны баруун талд $B$ байгаа тул автобус хоцорсон өдрүүдийг үзнэ. Тэдний ${ab}\\%$-д бороо ордог: ${s} = {dec(v)}$.", f"$B$ stands to the right of the bar, so look only at the days when the bus is late. It rains on ${ab}\\%$ of them: ${s} = {dec(v)}$."),
           (f"Зураасны баруун талд $A$ байгаа тул сагсан бөмбөг тоглодог сурагчдыг үзнэ. Тэдний ${ba}\\%$ нь усанд сэлдэг: ${s} = {dec(v)}$.", f"$A$ stands to the right of the bar, so look only at those who play basketball. Of them ${ba}\\%$ swim: ${s} = {dec(v)}$."),
           (f"Зураасны баруун талд $B$ байгаа тул орчуулгуудыг үзнэ. Тэдний ${ab}\\%$ нь роман, үлдсэн ${100 - ab}\\%$ нь роман биш: ${s} = {dec(v)}$.", f"$B$ stands to the right of the bar, so look only at the translations. ${ab}\\%$ of them are novels and the other ${100 - ab}\\%$ are not: ${s} = {dec(v)}$.")][w]
    return P(f"{st[0]} ${s}$-г аравтын бутархайгаар бичээрэй.", f"{st[1]} Write ${s}$ as a decimal.",
             D_(v), ws((Q(ba if w != 1 else ab, 100), "reversed"), (Q(both, 100), "path-only", ("Энэ нь хоёр үзэгдэл хамт болох магадлал.", "That is the probability of both events together.")), (1 - v, "opposite"), f=D_),
             why, ("Зураасны баруун талд байгаа үзэгдэл аль бүлгийг үзэхийг заана.", "The event to the right of the bar tells you which group to look at."),
             [eq([f"Rational({both},100)/{_s(pb)}", f"Rational({both},100)/{_s(pa)}", f"1-Rational({both},100)/{_s(pb)}"][w], v)])


@B.kind("figure", 2, [(12, 5, 8, 6), (9, 7, 10, 15), (10, 6, 13, 15)])
def _(a, c, b, o):
    v, n = Q(a, a + o), a + b + c + o
    assert v == cnd("a" * a + "c" * c + "b" * b + "o" * o, lambda s: s in "ac", lambda s: s in "ao")
    return P(f"Венн диаграммд $A$, $B$ хоёр дугуйлангийн сурагчдын тоог бичжээ. Санамсаргүйгээр дуудсан сурагч $B$ дугуйланд явдаггүй байв. Тэр $A$ дугуйланд явдаг байх магадлал хэд вэ?{FR[0]}", f"The Venn diagram shows the numbers of pupils in two clubs, $A$ and $B$. A pupil called at random is not in club $B$. What is the probability that this pupil is in club $A$?{FR[1]}",
             m(v), ws((Q(a, n), "old-total"), (Q(a + c, n), "no-condition"), (Q(o, a + o), "opposite"), (Q(a, a + c), "reversed")),
             (f"$B$ дугуйлангийн гадна ${a} + {o} = {a + o}$ сурагч бий. Тэдний ${a}$ нь $A$ дугуйланд явдаг: ${rat(v)}$.", f"Outside $B$ there are ${a} + {o} = {a + o}$ pupils, and ${a}$ of them are in $A$: ${rat(v)}$."),
             ("$B$ дугуйгаас гадуур ямар хоёр тоо байна вэ?", "Which two numbers are outside circle $B$?"), [eq(f"Rational({a},{a}+{o})", v)], fig=venn(a, c, b, o))


@B.kind("figure", 2, [((40, 30, 20, 10), 0, 1), ((25, 35, 10, 30), 1, 3), ((20, 45, 5, 30), 1, 0)])
def _(ps, out, w):
    L = "ABCD"
    v = Q(ps[w], 100 - ps[out])
    assert sum(ps) == 100 and v == cnd([L[i] for i in range(4) for _ in range(ps[i])], lambda s: s == L[w], lambda s: s != L[out])
    T = [table([("Баг", "Team")[k], *(f"${x}$" for x in L)], [[("Түрүүлэх магадлал", "Probability of winning")[k], *(f"${d(p)}$" for p in ps)]]) for k in (0, 1)]
    return P(f"Тэмцээнд дөрвөн баг оролцож, нэг нь түрүүлнэ. Тэмцээний өмнөх магадлалыг хүснэгтэд өгөв. Тэмцээн дууссан хойно та зөвхөн ${L[out]}$ баг түрүүлээгүй гэдгийг сонсов. Одоо ${L[w]}$ баг түрүүлсэн байх магадлал хэд вэ?{FR[0]}{T[0]}", f"Four teams play in a tournament and one of them wins. The table gives the probabilities before the start. When it is over, you hear only that team ${L[out]}$ did not win. What is now the probability that team ${L[w]}$ won?{FR[1]}{T[1]}",
             m(v), ws((Q(ps[w], 100), "no-condition"), (Q(ps[w], 100) + Q(ps[out], 300), "unweighted", (f"${L[out]}$ багийн магадлалыг бусдад нь тэнцүү хуваажээ. Бусад магадлалын харьцаа хэвээр үлдэх ёстой.", f"The share of ${L[out]}$ was split equally. The others must keep their ratios.")), (Q(1, 3), "unweighted", ("Үлдсэн гурван баг ижил боломжтой биш.", "The three teams that are left are not equally likely.")), (Q(ps[w] + ps[out], 100), "other-value", (f"${L[out]}$ багийн магадлалыг бүхэлд нь нэг багт өгчээ.", f"The whole share of ${L[out]}$ was given to one team."))),
             (f"${L[out]}$ түрүүлээгүй байх магадлал $1 - {d(ps[out])} = {d(100 - ps[out])}$. Иймд ${d(ps[w])} : {d(100 - ps[out])} = {rat(v)}$.", f"The probability that ${L[out]}$ does not win is $1 - {d(ps[out])} = {d(100 - ps[out])}$. So ${d(ps[w])} : {d(100 - ps[out])} = {rat(v)}$."),
             ("Үлдсэн гурван магадлалын нийлбэр хэд вэ?", "What do the three remaining probabilities add up to?"), [eq(f"Rational({ps[w]},100)/(1-Rational({ps[out]},100))", v)])


@B.kind("explain", 2, [(0, 12, 30), (1, 15, 40), (2, 10, 45)])
def _(i, a, b):
    v = Q(a, b)
    assert v == cnd(range(100), lambda s: s < a, lambda s: s < b)
    st = [(f"Математикийн олимпиадын багийн сурагч бүр математикийн дугуйланд явдаг. Бүх сурагчийн ${a}\\%$ нь багт, ${b}\\%$ нь дугуйланд бий. Дугуйлангийн нэг сурагчийг санамсаргүйгээр дуудав. Тэр багт байх магадлал хэд вэ?", f"Every pupil in the maths olympiad team goes to the maths club. ${a}\\%$ of all pupils are in the team and ${b}\\%$ are in the club. One pupil of the club is called at random. What is the probability that this pupil is in the team?"),
          (f"Дэлгүүрийн бүх зөгийн бал дотоодын бүтээгдэхүүн. Нийт барааны ${a}\\%$ нь зөгийн бал, ${b}\\%$ нь дотоодын бүтээгдэхүүн. Дотоодын бүтээгдэхүүнээс нэгийг санамсаргүйгээр авав. Тэр нь зөгийн бал байх магадлал хэд вэ?", f"All the honey in a shop is a local product. ${a}\\%$ of the goods are honey and ${b}\\%$ are local products. One of the local products is taken at random. What is the probability that it is honey?"),
          (f"Сургуулийн найрал хөгжмийн гишүүн бүр хөгжим тоглодог. Бүх сурагчийн ${a}\\%$ нь найрал хөгжмийн гишүүн, ${b}\\%$ нь хөгжим тоглодог. Хөгжим тоглодог нэг сурагчийг санамсаргүйгээр дуудав. Тэр найрал хөгжмийн гишүүн байх магадлал хэд вэ?", f"Every member of the school orchestra plays an instrument. ${a}\\%$ of all pupils are in the orchestra and ${b}\\%$ play an instrument. One pupil who plays an instrument is called at random. What is the probability that this pupil is in the orchestra?")][i]
    return P(st[0] + FR[0], st[1] + FR[1],
             m(v), ws((Q(a, 100), "no-condition"), (Q(a * b, 10000), "assumed-independent", ("Жижиг бүлэг том бүлэгтээ бүхэлдээ багтдаг тул хувиудыг үржүүлж болохгүй.", "The small group lies wholly inside the large one, so the percentages are not multiplied.")), (Q(a, a + b), "old-total", ("Жижиг бүлэг том бүлэг дотроо аль хэдийн тоологдсон.", "The small group is already counted inside the large one.")), (1 - v, "opposite")),
             (f"Жижиг бүлэг том бүлэгтээ бүтнээрээ багтах тул хоёуланд нь орох хувь нь ${a}\\%$. Магадлал ${rat(Q(a, 100))} : {rat(Q(b, 100))} = {rat(v)}$.", f"The small group lies inside the large one, so ${a}\\%$ belong to both. The probability is ${rat(Q(a, 100))} : {rat(Q(b, 100))} = {rat(v)}$."),
             ("Хоёр бүлэгт зэрэг багтах хувь хэд вэ? Венн диаграмм зурж үзээрэй.", "What percentage belongs to both groups? Draw a Venn diagram."), [eq(f"Rational({a},100)/Rational({b},100)", v)])


@B.kind("figure", 2, [(dict(a=5, b=7, c=4, ab=3, ac=2, bc=5, abc=4), "C"), (dict(a=8, b=6, c=9, ab=7, ac=3, bc=5, abc=2), "A"), (dict(a=3, b=5, c=6, ab=4, ac=2, bc=3, abc=1), "B")])
def _(p, w):
    in_ = [k for k in ("ab", "ac", "bc") if w.lower() in k]
    two, x = p["ab"] + p["ac"] + p["bc"], sum(p[k] for k in in_)
    v, t, n = Q(x, two), p["abc"], sum(p.values())
    assert v == cnd([k for k, c in p.items() for _ in range(c)], lambda s: w.lower() in s, lambda s: len(s) == 2)
    xs = " + ".join(str(p[k]) for k in in_)
    return P(f"Диаграммд $A$, $B$, $C$ гурван дугуйлангийн сурагчдын тоог бичжээ. Санамсаргүйгээр дуудсан сурагч яг хоёр дугуйланд явдаг байв. Тэдний нэг нь ${w}$ дугуйлан байх магадлал хэд вэ?{FR[0]}", f"The diagram shows the numbers of pupils in three clubs, $A$, $B$ and $C$. A pupil called at random goes to exactly two clubs. What is the probability that one of them is club ${w}$?{FR[1]}",
             m(v), ws((Q(x + t, two + t), "path-missing", ("Гурван дугуйланд явдаг сурагчдыг нөхцөл хасна.", "The condition rules out the pupils who are in all three clubs.")), (Q(x, n), "old-total"), (Q(max(p[k] for k in in_), two), "path-missing", (f"${w}$ дугуйлан хоёр давхцалд багтана.", f"Club ${w}$ is part of two of the overlaps.")), (1 - v, "opposite")),
             (f"Яг хоёр дугуйланд ${p['ab']} + {p['ac']} + {p['bc']} = {two}$ сурагч явдаг. ${w}$ дугуйлан орсон нь ${xs} = {x}$: ${rat(v)}$.", f"${p['ab']} + {p['ac']} + {p['bc']} = {two}$ pupils go to exactly two clubs. Club ${w}$ is there for ${xs} = {x}$ of them: ${rat(v)}$."),
             ("Яг хоёр дугуй давхацсан гурван хэсгийг олоорой.", "Find the three regions where exactly two circles overlap."), [eq(f"Rational({xs}, {p['ab']}+{p['ac']}+{p['bc']})", v)], fig=venn3(p))


@B.kind("reverse", 3, [(4, 60), (5, 40), (2, 70)])
def _(k, p):
    v = Q(p, k)
    assert v == 100 * cnd([(s, t) for s, t, c in ((1, 1, p), (1, 0, 100 - p), (0, 1, 100 * k - p)) for _ in range(c)], lambda s: s[0], lambda s: s[1])
    f = f"\\frac{{{p}}}{{{100 * k}}} = {dec(v / 100)}"
    return P(f"Сургуульд цанаар гулгадаг сурагч тэшүүрээр гулгадаг сурагчаас ${k}$ дахин олон. Тэшүүрээр гулгадаг сурагчдын ${p}\\%$ нь цанаар ч гулгадаг. Цанаар гулгадаг сурагчдын хэдэн хувь нь тэшүүрээр гулгадаг вэ?", f"In a school, ${k}$ times as many pupils ski as skate. ${p}\\%$ of those who skate also ski. What percentage of those who ski also skate?",
             pc(v), ws((p, "reversed"), (100 - p, "opposite", ("Энэ нь тэшүүрээр гулгадаг боловч цанаар гулгадаггүй хувь.", "That is the percentage of skaters who do not ski.")), (Q(100, k), "other-value", (f"Энэ нь хоёр бүлгийн тооны харьцаа. ${p}\\%$-ийг ашиглаагүй байна.", f"That only compares the sizes of the groups. The ${p}\\%$ was not used.")), f=pc, top=100),
             (f"$100$ сурагч тэшүүрээр гулгадаг гэвэл ${p}$ нь хоёуланг нь хийнэ. Цанаар ${100 * k}$ сурагч гулгана. ${f}$, өөрөөр хэлбэл ${dec(v)}\\%$.", f"Suppose $100$ pupils skate. Then ${p}$ do both and ${100 * k}$ ski. ${f}$, that is ${dec(v)}\\%$."),
             ("Тэшүүрээр гулгадаг $100$ сурагч байна гэж үзээрэй.", "Suppose that $100$ pupils skate."), [eq(f"Rational({p},100*{k})*100", v)])


@B.kind("explain", 3, [("$P(A \\mid B) < P(A \\cap B)$", "$P(A \\mid B) < P(A \\cap B)$", 2, ("$P(B)$ нь $1$-ээс ихгүй. $P(A \\cap B)$-г түүнд хуваахад багасахгүй.", "$P(B)$ is at most $1$. Dividing $P(A \\cap B)$ by it cannot make it smaller."), lambda a, b: Q(len(a & b), len(b)) < Q(len(a & b), 6)),
                        ("$P(A) = P(B)$ бол $P(A \\mid B) = P(B \\mid A)$", "If $P(A) = P(B)$, then $P(A \\mid B) = P(B \\mid A)$", 0, ("Хоёр бутархайн хүртвэр хоёулаа $P(A \\cap B)$, хуваариуд нь тэнцүү.", "Both fractions have the numerator $P(A \\cap B)$, and their denominators are equal."), lambda a, b: len(a) != len(b) or Q(len(a & b), len(b)) == Q(len(a & b), len(a))),
                        ("$P(A \\mid B) > P(A)$", "$P(A \\mid B) > P(A)$", 1, ("Шоонд $A$ нь $6$ буух үзэгдэл бол $P(A) = \\frac{1}{6}$. $B$ нь тэгш тоо буух бол магадлал $\\frac{1}{3}$ болж өснө. $B$ нь сондгой тоо буух бол $0$ болно.", "Roll a die and let $A$ be a $6$: $P(A) = \\frac{1}{6}$. If $B$ is an even number, the probability grows to $\\frac{1}{3}$. If $B$ is an odd number, it becomes $0$."), lambda a, b: Q(len(a & b), len(b)) > Q(len(a), 6))])
def _(mn, en, k, why, test):
    S6 = [frozenset(x for x in range(6) if n >> x & 1) for n in range(1, 64)]  # every pair of events on a die
    assert {test(a, b) for a in S6 for b in S6} == ({True}, {True, False}, {False})[k]
    ans, wrong = words(k)
    return P(f"$A$, $B$ үзэгдлийн магадлал эерэг. «{mn}» гэдэг хэр олонтаа үнэн бэ? {AON[0]}", f"Events $A$ and $B$ have positive probabilities. How often is the statement “{en}” true? {AON[1]}",
             ans, wrong, why, ("$P(A \\mid B) = \\frac{P(A \\cap B)}{P(B)}$ томьёог ашиглаарай. Шооны жишээгээр шалгаж болно.", "Use $P(A \\mid B) = \\frac{P(A \\cap B)}{P(B)}$. You can test it with a die."),
             ["Rational(1,6)/Rational(1,2) > Rational(1,6)", "Eq(Rational(1,6)/Rational(1,2), Rational(1,3))", "Eq(Rational(0)/Rational(1,2), 0)"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Үржвэрийн дүрэм ба модны схем", "The multiplication rule and trees"),
         ("Модны схемийн салбарын дагуу магадлалыг үржүүлнэ.", "Multiply the probabilities along the branches of a tree."),
         ("Дараалсан туршилтын магадлалыг үржвэрийн дүрмээр олж, дутуу салбарыг нь сэргээх.", "Find probabilities of steps in a row with the multiplication rule, and recover missing branches."),
         ("$P(A \\cap B) = P(A) \\cdot P(B \\mid A)$. Энд $A$ нь эхний, $B$ нь дараагийн алхмын үзэгдэл.", "$P(A \\cap B) = P(A) \\cdot P(B \\mid A)$, where $A$ belongs to the first step and $B$ to the next one."))


@C.kind("stripped-drill", 1, [((5, 4, 3), "rw", "r"), ((6, 5, 4), "rr", "w"), ((7, 3, 5), "brb", "b")])
def _(n, seq, t):
    bag = dict(zip("rwb", n))
    T, k, x, y = sum(n), len(seq), bag[t], bag[t] - seq.count(t)
    v = Q(y, T - k)
    left = "".join(c * q for c, q in bag.items())
    for c in seq:
        left = left.replace(c, "", 1)
    assert v == Q(left.count(t), len(left))
    s = [", ".join(CL[c][j] for c in seq) for j in (0, 1)]
    return P(f"Уутанд ${n[0]}$ улаан, ${n[1]}$ цагаан, ${n[2]}$ хөх бөмбөлөг байв. Буцааж тавихгүйгээр дараалан сугалахад гарсан өнгө: {s[0]}. Дараагийн бөмбөлөг {CL[t][0]} байх магадлалыг л бичээрэй.{FR[0]}", f"A bag held ${n[0]}$ red, ${n[1]}$ white and ${n[2]}$ blue marbles. Marbles are drawn one after another and not put back. The colours so far, in order: {s[1]}. Write only the probability that the next marble is {CL[t][1]}.{FR[1]}",
             m(v), ws((Q(x, T), "not-updated", ("Гарсан бөмбөлгүүдийг хасаагүй байна.", "The marbles already drawn were not taken away.")), (Q(x, T - k) if x != y else None, "not-updated", ("Хуваарийг шинэчилсэн боловч хүртвэрийг шинэчлээгүй байна.", "The denominator was updated, but the numerator was not.")), (Q(y, T), "not-updated", (f"Уутанд одоо ${T}$ бөмбөлөг байхгүй.", f"There are no longer ${T}$ marbles in the bag.")), (Q(y, T - k + 1), "not-updated", (f"Нийт ${k}$ бөмбөлөг гарсан.", f"${k}$ marbles have been taken out.")), (Q(y - 1, T - k), "not-updated", ("Гараагүй бөмбөлгийг ч хасжээ.", "A marble was taken away that was never drawn."))),
             (f"Уутанд ${T} - {k} = {T - k}$ бөмбөлөг үлдсэн. {CL[t][0].capitalize()} нь ${y}$: ${rat(v)}$.", f"${T} - {k} = {T - k}$ marbles are left, and ${y}$ of them are {CL[t][1]}: ${rat(v)}$."),
             ("Уутанд яг одоо ямар бөмбөлгүүд байна вэ?", "What is in the bag at this moment?"), [eq(f"Rational({x}-{seq.count(t)}, {T}-{k})", v)])


@C.kind("figure", 2, [(60, 30, 50, 0), (80, 65, 40, 2), (40, 25, 70, 2)])
def _(p, q, r, w):
    L = [Q(p * q, 10000), Q(p * (100 - q), 10000), Q((100 - p) * r, 10000), Q((100 - p) * (100 - r), 10000)]
    i = w // 2
    top = L[2 * i] + L[2 * i + 1]
    v = L[w] / top
    assert sum(L) == 1 and v == Q((q, r)[i], 100)
    lab = lambda j: "?" if j == w else None
    fig = tree([(None, "A", [(lab(0), dec(L[0])), (lab(1), dec(L[1]))]), (None, "B", [(lab(2), dec(L[2])), (lab(3), dec(L[3]))])])
    X = "AB"[i]
    return P(f"Модны схемийн төгсгөл бүрд тухайн бүтэн замын магадлалыг бичжээ. Асуултын тэмдэгтэй салбарын магадлалыг олоорой.{DC[0]}", f"At each end of the tree stands the probability of the whole path that leads there. Find the probability of the branch with the question mark.{DC[1]}",
             D_(v), ws((L[w], "path-only", ("Энэ нь бүтэн замын магадлал. Нэг салбарынхыг асууж байна.", "That is the probability of the whole path. The question is about one branch.")), (top, "other-value", (f"Энэ нь ${X}$ руу очих салбарын магадлал.", f"That is the probability of the branch that leads to ${X}$.")), (1 - v, "opposite", ("Энэ нь зэргэлдээ салбарын магадлал.", "That is the probability of the branch next to it.")), f=D_),
             (f"$P({X}) = {dec(L[2 * i])} + {dec(L[2 * i + 1])} = {dec(top)}$. Замын магадлалыг үүнд хуваана: ${dec(L[w])} : {dec(top)} = {dec(v)}$.", f"$P({X}) = {dec(L[2 * i])} + {dec(L[2 * i + 1])} = {dec(top)}$. Divide the path by it: ${dec(L[w])} : {dec(top)} = {dec(v)}$."),
             (f"${X}$ цэгээс гарсан хоёр замын магадлалын нийлбэр юуг заах вэ?", f"What do the two paths through ${X}$ add up to?"), [eq(f"{_s(L[w])}/({_s(L[2 * i])}+{_s(L[2 * i + 1])})", v)], fig=fig)


@C.kind("multi-step", 2, [(2, 3, 1), (3, 4, 1), (4, 2, 2)])
def _(r, w, k):
    n = r + w
    v = Q(r, n) * Q(r + k, n + k)
    allp = [(x, y) for x in range(n) for y in range(n + k)]  # the bag of the second draw: first the n marbles, then the k added ones
    assert v == Q(sum(x < r and (y < r or y >= n) for x, y in allp), len(allp))
    e = f"{rat(Q(r, n))} \\cdot {rat(Q(r + k, n + k))} = {rat(v)}"
    return P(f"Уутанд ${r}$ улаан, ${w}$ цагаан бөмбөлөг бий. Нэг бөмбөлөг сугалаад буцааж тавихдаа тэр өнгийн дахин ${k}$ бөмбөлөг нэмж хийнэ. Дараа нь хоёр дахь бөмбөлгийг сугална. Хоёулаа улаан байх магадлал хэд вэ?{FR[0]}", f"A bag holds ${r}$ red and ${w}$ white marbles. One marble is drawn and put back together with ${k}$ more of the same colour. Then a second marble is drawn. What is the probability that both are red?{FR[1]}",
             m(v), ws((Q(r, n) ** 2, "not-updated", ("Энэ нь бөмбөлөг нэмээгүй үеийн магадлал.", "That is the probability when no marble is added.")), (Q(r * (r - 1), n * (n - 1)), "not-updated", ("Энэ нь эхний бөмбөлгийг буцааж тавиагүй үеийн магадлал.", "That is the probability when the first marble is not put back.")), (Q(r * (r + k), n * n), "not-updated", ("Нэмсэн бөмбөлгөөр нийт тоо ч өснө.", "The added marbles increase the total as well."))),
             (f"Эхнийх улаан байх магадлал ${rat(Q(r, n))}$. Дараа нь ${n + k}$ бөмбөлгийн ${r + k}$ нь улаан болно. ${e}$.", f"The first is red with probability ${rat(Q(r, n))}$. Then ${r + k}$ of the ${n + k}$ marbles are red. ${e}$."),
             ("Эхнийх улаан гарвал уутанд ямар бөмбөлгүүд байх вэ?", "What is in the bag if the first marble was red?"), [eq(f"Rational({r},{r}+{w})*Rational({r}+{k},{r}+{w}+{k})", v)])


@C.kind("figure", 3, [(50, 60), (40, 50), (60, 50)])
def _(p, q):
    s2 = Q((100 - p) * q, 10000)
    tot = Q(p, 100) + s2
    v = s2 / tot
    assert v == cnd([(1, None) if x < p else (2, y < q) for x in range(100) for y in range(100)], lambda s: s[0] == 2, lambda s: s[0] == 1 or s[1])
    fig = tree([(d(p), ("тэнцсэн", "passes")), ("?", ("тэнцээгүй", "fails"), [(d(q), ("тэнцсэн", "passes")), ("?", ("тэнцээгүй", "fails"))])])
    return P(f"Билгүүн шалгалтад хамгийн ихдээ хоёр удаа орно. Эхний удаа тэнцвэл дахиж орохгүй. Магадлалыг модны схемд бичжээ. Билгүүн эцэст нь тэнцсэн гэдгийг мэдэв. Тэр хоёр дахь удаадаа тэнцсэн байх магадлал хэд вэ?{FR[0]}", f"Bilguun takes a test at most twice. If he passes the first time, he does not take it again. The tree shows the probabilities. You hear that in the end he passed. What is the probability that he passed the second time?{FR[1]}",
             m(v), ws((s2, "path-only"), (Q(q, 100), "other-value", ("Энэ нь эхний удаа тэнцээгүй бол дараа нь тэнцэх магадлал.", "That is the probability of passing the second time if the first time was a fail.")), (1 - v, "opposite", ("Энэ нь эхний удаадаа тэнцсэн байх магадлал.", "That is the probability that he passed the first time."))),
             (f"Хоёр дахь удаадаа тэнцэх зам: ${d(100 - p)} \\cdot {d(q)} = {dec(s2)}$. Тэнцэх магадлал ${d(p)} + {dec(s2)} = {dec(tot)}$. Иймд ${dec(s2)} : {dec(tot)} = {rat(v)}$.", f"The path to a pass the second time: ${d(100 - p)} \\cdot {d(q)} = {dec(s2)}$. He passes with probability ${d(p)} + {dec(s2)} = {dec(tot)}$. So ${dec(s2)} : {dec(tot)} = {rat(v)}$."),
             ("Тэнцсэн гэж төгсөх хоёр замын магадлалыг олоорой.", "Find the probabilities of the two paths that end with a pass."), [eq(f"(1-{_s(Q(p, 100))})*{_s(Q(q, 100))}/({_s(Q(p, 100))}+(1-{_s(Q(p, 100))})*{_s(Q(q, 100))})", v)], fig=fig)


@C.kind("explain", 3, [(4, 1, 10, 0), (5, 1, 4, 1), (6, 2, 10, 2)])
def _(k, s, g, i):
    n, left = 40 - s, g - s
    v = Q(left, n)
    # add over every possible number j of such cards among the k hidden ones
    assert v == sum(Q(comb(left, j) * comb(n - left, k - j), comb(n, k)) * Q(left - j, n - k) for j in range(min(k, left) + 1))
    one = [("Эхний карт улаан байв", "The first card is red"), ("Эхний карт $7$ гэсэн тоотой байв", "The first card has the number $7$"), ("Эхний хоёр карт хоёулаа хөх байв", "The first two cards are both blue")][i]
    two = [("улаан", "red"), ("$7$ гэсэн тоотой", "a card with the number $7$"), ("хөх", "blue")][i]
    return P(f"Улаан, хөх, ногоон, шар өнгө тус бүрийн $10$ карт, нийт $40$ карт бий. Өнгө бүрийн картыг $1$-ээс $10$ хүртэл дугаарласан. Картуудыг холиод нэг нэгээр нь авна, буцааж тавихгүй. {one[0]}. Дараагийн ${k}$ картыг харалгүйгээр хажууд тавив. Тэдний дараах карт {two[0]} байх магадлал хэд вэ?{FR[0]}", f"There are $10$ cards in each of the colours red, blue, green and yellow, $40$ cards in all. The cards of each colour are numbered $1$ to $10$. The cards are shuffled, then taken one by one and not put back. {one[1]}. The next ${k}$ cards are put aside without being looked at. What is the probability that the card after them is {two[1]}?{FR[1]}",
             m(v), ws((Q(left, n - k), "not-updated", (f"Хараагүй ${k}$ карт дунд ямар карт байгаа нь мэдэгдэхгүй. Тэднийг зөвхөн хуваариас хасаж болохгүй.", f"Nobody knows what the ${k}$ hidden cards are. They cannot be taken from the denominator alone.")), (Q(g, 40), "no-condition"), (Q(left, 40), "not-updated", ("Харсан картыг нийт тооноос хасаагүй байна.", "What was seen was not taken from the total.")), (Q(g, n), "not-updated", ("Харсан картыг хүртвэрээс хасаагүй байна.", "What was seen was not taken from the numerator."))),
             (f"Хараагүй картууд ямар ч мэдээлэл өгөхгүй. Мэдэгдээгүй ${n}$ карт бүр энэ байранд байх нь ижил боломжтой, тэдний ${left}$ нь тохирно: ${rat(v)}$.", f"Hidden cards give no information. Each of the ${n}$ unknown cards is equally likely to be in that place, and ${left}$ of them fit: ${rat(v)}$."),
             ("Хажууд тавьсан картууд танд ямар мэдээлэл өгсөн бэ?", "What have the cards put aside told you?"), [eq(f"Rational({g}-{s}, 40-{s})", v)])


@C.kind("reverse", 3, [(9, 15), (6, 9), (7, 14)])
def _(r, n):
    p, q = Q(r, n), Q(r - 1, n - 1)
    assert [(a, b) for b in range(2, 200) for a in range(1, b) if Q(a, b) == p and Q(a - 1, b - 1) == q] == [(r, n)]
    a, b = "" if p.p == 1 else p.p, p.q
    return P(f"Уутнаас хоёр бөмбөлгийг буцааж тавихгүйгээр дараалан сугална. Эхнийх нь улаан байх магадлал ${rat(p)}$. Эхнийх нь улаан гарсан бол хоёр дахь нь улаан байх магадлал ${rat(q)}$. Уутанд анх хэдэн бөмбөлөг байсан бэ?", f"Two marbles are drawn from a bag one after the other and not put back. The probability that the first is red is ${rat(p)}$. If the first was red, the probability that the second is red is ${rat(q)}$. How many marbles were in the bag at first?",
             N(n), ws((r, "other-value", ("Энэ нь улаан бөмбөлгийн тоо.", "That is the number of red marbles.")), (n - 1, "not-updated", ("Энэ нь нэг бөмбөлөг авсны дараах тоо.", "That is the number after one marble was taken.")), (n + 1, "not-updated", ("Нэгээр илүү байна. Хариугаа хоёр нөхцөлд хоёуланд нь орлуулж шалгаарай.", "This is one too many. Put your answer into both conditions.")), f=N, top=None),
             (f"Улаан нь ${a}k$, бүгд ${b}k$ гэвэл $\\frac{{{a}k - 1}}{{{b}k - 1}} = {rat(q)}$. Эндээс $k = {n // b}$, нийт ${b} \\cdot {n // b} = {n}$ бөмбөлөг.", f"Let there be ${a}k$ red marbles out of ${b}k$. Then $\\frac{{{a}k - 1}}{{{b}k - 1}} = {rat(q)}$, so $k = {n // b}$ and there were ${b} \\cdot {n // b} = {n}$ marbles."),
             ("Эхний магадлалаас улаан ба нийт бөмбөлгийн тоог нэг хувьсагчаар илэрхийлээрэй.", "Use the first probability to write the red marbles and all the marbles with one variable."), [eq(f"Rational({r}-1,{n}-1)", q), eq(f"Rational({r},{n})", p)])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хараат бус байдлыг шалгах", "Testing for independence"),
         ("Хараат бус эсэхийг таамаглахгүй, тоогоор шалгана.", "Do not guess whether events are independent: check with numbers."),
         ("Хоёр үзэгдэл хараат бус эсэхийг тоогоор шалгаж, хараат бус үед магадлалыг үржүүлэх.", "Check with numbers whether two events are independent, and multiply probabilities when they are."),
         ("$P(A \\cap B) = P(A) \\cdot P(B)$ биелбэл $A$, $B$ үзэгдэл хараат бус, биелэхгүй бол хамаарах.", "Events $A$ and $B$ are independent when $P(A \\cap B) = P(A) \\cdot P(B)$, and dependent otherwise."))


@D.kind("figure", 2, [([(30, 50, 80), (40, 50, 70), (60, 50, 90), (20, 80, 90)], 2), ([(20, 50, 60), (60, 30, 90), (50, 40, 50), (40, 40, 70)], 1), ([(60, 20, 80), (70, 50, 80), (80, 50, 90), (30, 40, 50)], 3)])
def _(R_, k):
    bo = [Q(a + b - u, 100) for a, b, u in R_]
    pr = [Q(a * b, 10000) for a, b, u in R_]
    assert [i + 1 for i in range(4) if bo[i] == pr[i]] == [k] and all(max(a, b) <= u <= min(100, a + b) for a, b, u in R_)
    T = [table([("Хос", "Pair")[j], "$P(A)$", "$P(B)$", "$P(A \\cup B)$"], [[f"${i + 1}$", *(f"${d(x)}$" for x in r)] for i, r in enumerate(R_)]) for j in (0, 1)]
    f = lambda i: (f"${i + 1}$ дугаартай хосод $P(A \\cap B) = {dec(bo[i])}$, харин үржвэр нь ${dec(pr[i])}$.", f"For pair ${i + 1}$, $P(A \\cap B) = {dec(bo[i])}$, but the product is ${dec(pr[i])}$.")
    a, b, u = R_[k - 1]
    return P(f"Хүснэгтэд дөрвөн хос үзэгдлийн магадлалыг өгөв. Яг нэг хосод $A$, $B$ үзэгдэл хараат бус. Энэ хосын дугаарыг бичээрэй.{T[0]}", f"The table gives probabilities for four pairs of events. In exactly one pair, $A$ and $B$ are independent. Write the number of that pair.{T[1]}",
             N(k), [(N(i + 1), "assumed-independent", f(i)) for i in range(4) if i + 1 != k],
             (f"$P(A \\cap B) = P(A) + P(B) - P(A \\cup B)$. ${k}$ дугаартай хосод ${d(a)} + {d(b)} - {d(u)} = {dec(bo[k - 1])}$, мөн ${d(a)} \\cdot {d(b)} = {dec(pr[k - 1])}$. Бусад хосод энэ хоёр тоо тэнцэхгүй.", f"$P(A \\cap B) = P(A) + P(B) - P(A \\cup B)$. For pair ${k}$, ${d(a)} + {d(b)} - {d(u)} = {dec(bo[k - 1])}$ and also ${d(a)} \\cdot {d(b)} = {dec(pr[k - 1])}$. In the other pairs the two numbers differ."),
             ("Мөр бүрд эхлээд $P(A \\cap B)$-г олоорой.", "First find $P(A \\cap B)$ for each pair."), [eq(f"{_s(Q(a, 100))}+{_s(Q(b, 100))}-{_s(Q(u, 100))}", Q(a * b, 10000))])


@D.kind("explain", 2, [(("$A$, $B$ нийцгүй бол тэдгээр хараат бус", "If $A$ and $B$ are mutually exclusive, then they are independent"), 2, ("Нийцгүй бол $P(A \\cap B) = 0$, харин $P(A) \\cdot P(B) > 0$. Энэ хоёр хэзээ ч тэнцэхгүй.", "If they are mutually exclusive, $P(A \\cap B) = 0$, but $P(A) \\cdot P(B) > 0$. The two are never equal.")),
                        (("$A$, $B$ хараат бус бол $A$ ба $B$-ийн эсрэг үзэгдэл ч хараат бус", "If $A$ and $B$ are independent, then $A$ and the opposite of $B$ are independent too"), 0, ("$A$ болж, $B$ болохгүй байх магадлал $P(A) - P(A) \\cdot P(B) = P(A) \\cdot (1 - P(B))$. Энэ нь хоёр магадлалын үржвэр мөн.", "The probability of $A$ without $B$ is $P(A) - P(A) \\cdot P(B) = P(A) \\cdot (1 - P(B))$. That is the product of the two probabilities.")),
                        (("$P(A) = P(B) = \\frac{1}{2}$ бол $A$, $B$ хараат бус", "If $P(A) = P(B) = \\frac{1}{2}$, then $A$ and $B$ are independent"), 1, ("Хоёр өөр зоос тус бүр сүлдтэй талаараа буух үзэгдлүүд хараат бус. Харин нэг зоос сүлдтэй талаараа буух, тоотой талаараа буух үзэгдлүүд хамаарна.", "Heads on one coin and heads on another coin are independent. Heads and tails on the same coin are dependent."))])
def _(c, k, why):
    S4 = [frozenset(x for x in range(4) if n >> x & 1) for n in range(1, 15)]
    ind = lambda a, b: Q(len(a & b), 4) == Q(len(a) * len(b), 16)
    U, pairs = frozenset(range(4)), [(a, b) for a in S4 for b in S4]
    r = {2: {ind(a, b) for a, b in pairs if not a & b}, 0: {ind(a, U - b) for a, b in pairs if ind(a, b)}, 1: {ind(a, b) for a, b in pairs if len(a) == len(b) == 2}}[k]
    assert r == ({True}, {True, False}, {False})[k]
    ans, wrong = words(k)
    return P(f"$A$, $B$ үзэгдлийн магадлал $0$-ээс их, $1$-ээс бага. «{c[0]}» гэдэг хэр олонтаа үнэн бэ? {AON[0]}", f"The probabilities of events $A$ and $B$ are greater than $0$ and less than $1$. How often is the statement “{c[1]}” true? {AON[1]}",
             ans, wrong, why, ("$P(A \\cap B)$ ба $P(A) \\cdot P(B)$ хоёрыг жишээрэй.", "Compare $P(A \\cap B)$ with $P(A) \\cdot P(B)$."),
             ["Rational(1,2)*Rational(1,2) > 0", "Eq(expand(a - a*b - a*(1-b)), 0)", "Eq(Rational(1,2)*Rational(1,2), Rational(1,4))"])


@D.kind("figure", 2, [(30, 40, ("ab", "xb"), "ay"), (60, 70, ("ab", "ay"), "xb"), (20, 60, ("xb", "xy"), "ab")])
def _(a, b, shown, ask):
    val = {"ab": Q(a * b, 10000), "xb": Q((100 - a) * b, 10000), "ay": Q(a * (100 - b), 10000), "xy": Q((100 - a) * (100 - b), 10000)}
    assert sum(val.values()) == 1
    v, s = val[ask], [val[k] for k in shown]
    other = next(val[k] for k in val if k not in shown and k != ask)
    cell = lambda k: dec(val[k]) if k in shown else "?" if k == ask else ""
    fig = square_model([a / 100, 1 - a / 100], [b / 100, 1 - b / 100], [[cell("ab"), cell("xb")], [cell("ay"), cell("xy")]], ("B", "B̄"), ("A", "Ā"))
    nm = {"a": ("A", Q(a, 100)), "x": ("\\bar{A}", 1 - Q(a, 100)), "b": ("B", Q(b, 100)), "y": ("\\bar{B}", 1 - Q(b, 100))}
    row = shown[0][1] == shown[1][1]  # the two known parts share a row (or a column)
    l1, side = nm[shown[0][1] if row else shown[0][0]]
    l2, nxt = nm[shown[0][0] if row else shown[0][1]]
    assert side == s[0] + s[1] and nxt == s[0] / side
    (n1, p1), (n2, p2) = nm[ask[0]], nm[ask[1]]
    return P(f"$1$ талтай квадратыг хоёр шулуунаар хуваажээ. $A$, $B$ хараат бус үзэгдэл, $\\bar{{A}}$, $\\bar{{B}}$ нь тэдгээрийн эсрэг үзэгдэл. Хэсэг бүрийн талбай нь харгалзах хоёр үзэгдэл хамт болох магадлалтай тэнцүү. Асуултын тэмдэгтэй хэсгийн магадлалыг олоорой.{DC[0]}", f"A square with side $1$ is cut by two straight lines. $A$ and $B$ are independent events, and $\\bar{{A}}$ and $\\bar{{B}}$ are their opposites. The area of each part is the probability that its two events happen together. Find the probability of the part with the question mark.{DC[1]}",
             D_(v), ws((other, "other-value", ("Энэ нь хоосон үлдсэн нөгөө хэсгийн магадлал.", "That is the probability of the other part, the empty one.")), (1 - s[0] - s[1], "other-value", ("Энэ нь мэдэгдээгүй хоёр хэсгийн нийлбэр.", "That is the sum of the two unknown parts.")), ((1 - s[0] - s[1]) / 2, "unweighted", ("Мэдэгдээгүй хоёр хэсэг тэнцүү биш.", "The two unknown parts are not equal.")), f=D_),
             (f"$P({l1}) = {dec(s[0])} + {dec(s[1])} = {dec(side)}$, $P({l2}) = {dec(s[0])} : {dec(side)} = {dec(nxt)}$. Иймд $P({n1}) \\cdot P({n2}) = {dec(p1)} \\cdot {dec(p2)} = {dec(v)}$.", f"$P({l1}) = {dec(s[0])} + {dec(s[1])} = {dec(side)}$, $P({l2}) = {dec(s[0])} : {dec(side)} = {dec(nxt)}$. So $P({n1}) \\cdot P({n2}) = {dec(p1)} \\cdot {dec(p2)} = {dec(v)}$."),
             ("Мэдэгдсэн хоёр хэсгийн нийлбэр аль үзэгдлийн магадлал вэ?", "The two known parts add up to the probability of which event?"), [eq(f"{_s(p1)}*{_s(p2)}", v), eq(f"{_s(s[0])}/({_s(s[0])}+{_s(s[1])})", nxt)], fig=fig)


def roads(kind, p, q, r):
    """Roads between towns M and N: "s" two in a row above and one below, "p" two side by side and then one."""
    if kind == "s":
        pts = {"M": (0, 0), "K": (6, 2.6), "N": (12, 0), "u": (3, -2.4), "v": (9, -2.4), "a": (2.2, 2.1), "b": (9.8, 2.1), "c": (6, -3.3)}
        obj = [seg("M", "K"), seg("K", "N"), seg("M", "u"), seg("u", "v"), seg("v", "N")]
    else:
        pts = {"M": (0, 0), "K": (7, 0), "N": (12.5, 0), "u": (2, 2), "v": (5, 2), "x": (2, -2), "y": (5, -2), "a": (3.5, 2.9), "b": (3.5, -2.9), "c": (9.9, .9)}
        obj = [seg("M", "u"), seg("u", "v"), seg("v", "K"), seg("M", "x"), seg("x", "y"), seg("y", "K"), seg("K", "N")]
    return geo_fig(pts, obj + [note(k, d(x)) for k, x in zip("abc", (p, q, r))], show=("M", "K", "N"), height=170)


@D.kind("figure", 3, [("s", 90, 80, 50), ("p", 70, 60, 50), ("s", 50, 80, 70)])
def _(kind, p, q, r):
    a, b, c = (Q(x, 100) for x in (p, q, r))
    v = a * b + c - a * b * c if kind == "s" else (a + b - a * b) * c
    w = lambda s: (fr(a) if s[0] else 1 - fr(a)) * (fr(b) if s[1] else 1 - fr(b)) * (fr(c) if s[2] else 1 - fr(c))
    ok = (lambda s: s[0] and s[1] or s[2]) if kind == "s" else (lambda s: (s[0] or s[1]) and s[2])
    assert fr(v) == sum(w(s) for s in product((1, 0), repeat=3) if ok(s))
    every = (a * b * c, "other-value", ("Энэ нь гурван зам бүгд нээлттэй байх магадлал.", "That is the probability that all three roads are open."))
    if kind == "s":
        no = (1 - a * b) * (1 - c)
        why = (f"Дээд хоёр зам хоёулаа нээлттэй байх магадлал ${d(p)} \\cdot {d(q)} = {dec(a * b)}$. Дээгүүр ч, доогуур ч явж болохгүй байх магадлал ${dec(1 - a * b)} \\cdot {dec(1 - c)} = {dec(no)}$. Иймд $1 - {dec(no)} = {dec(v)}$.",
               f"Both upper roads are open with probability ${d(p)} \\cdot {d(q)} = {dec(a * b)}$. Neither the upper nor the lower way works with probability ${dec(1 - a * b)} \\cdot {dec(1 - c)} = {dec(no)}$. So $1 - {dec(no)} = {dec(v)}$.")
        wrong = ws((a * b, "path-missing", ("Доод замыг тооцоогүй байна.", "The lower road was not counted.")), every, (1 - (1 - a) * (1 - b) * (1 - c), "other-value", ("Энэ нь дор хаяж нэг зам нээлттэй байх магадлал. Дээгүүр явахад хоёр зам хоёулаа хэрэгтэй.", "That is the probability that at least one road is open. The upper way needs both of its roads.")), f=D_)
    else:
        u = 1 - (1 - a) * (1 - b)
        why = (f"$M$, $K$ хоёрын хооронд дор хаяж нэг зам нээлттэй байх магадлал $1 - {dec(1 - a)} \\cdot {dec(1 - b)} = {dec(u)}$. Дараагийн зам ч нээлттэй байх ёстой: ${dec(u)} \\cdot {d(r)} = {dec(v)}$.",
               f"At least one road between $M$ and $K$ is open with probability $1 - {dec(1 - a)} \\cdot {dec(1 - b)} = {dec(u)}$. The next road must be open too: ${dec(u)} \\cdot {d(r)} = {dec(v)}$.")
        wrong = ws(every, (u, "path-missing", ("$K$ хотоос $N$ хот руух замыг тооцоогүй байна.", "The road from $K$ to $N$ was not counted.")), (a * c, "path-missing", ("$M$, $K$ хоёрын хоорондох хоёр дахь замыг орхижээ.", "The second road between $M$ and $K$ was left out.")), f=D_)
    return P(f"Зурагт $M$, $K$, $N$ хотын хоорондох замуудыг үзүүлэв. Зам бүрийн дэргэдэх тоо нь цас орсон өдөр тэр зам нээлттэй байх магадлал. Замууд бие биеэсээ хараат бус нээлттэй эсвэл хаалттай байна. Цас орсон өдөр $M$ хотоос $N$ хотод хүрч болох магадлал хэд вэ?{DC[0]}", f"The figure shows the roads between towns $M$, $K$ and $N$. The number beside each road is the probability that it is open on a snowy day. The roads are open or closed independently. What is the probability that you can get from $M$ to $N$ on a snowy day?{DC[1]}",
             D_(v), wrong, why, ("Хүрч болох бүх замыг нэрлээрэй. Хялбар бол эсрэг үзэгдлээр нь бодоорой.", "Name every way to get there, and use the opposite event where that is easier."),
             [eq(f"1-(1-{_s(a)}*{_s(b)})*(1-{_s(c)})" if kind == "s" else f"(1-(1-{_s(a)})*(1-{_s(b)}))*{_s(c)}", v)], fig=roads(kind, p, q, r))


@D.kind("reverse", 3, [(6, 2, [("$2$", "$k = 4$ үед ч биелнэ.", "It also holds for $k = 4$."), ("$3$", "$3$-аас их гурван тооны хоёр нь тэгш, гэтэл бүх зургаан тооны хагас нь тэгш.", "Two of the three numbers greater than $3$ are even, but only half of all six numbers are."), ("$1,\\ 3,\\ 5$", "$k = 5$ үед зөвхөн $6$ үлдэнэ, тэгэхээр тэгш байх нь гарцаагүй.", "For $k = 5$ only $6$ is left, so the number is certainly even.")]),
                       (12, 3, [("$3,\\ 6$", "$k = 9$ үед ч биелнэ.", "It also holds for $k = 9$."), ("$6$", "$k = 3$ ба $k = 9$ үед ч биелнэ.", "It also holds for $k = 3$ and $k = 9$."), ("$4,\\ 8$", "$4$-өөс их найман тооны гурав нь $3$-т хуваагдана. Гуравны нэг биш.", "Three of the eight numbers greater than $4$ are divisible by $3$, which is not one third.")]),
                       (10, 5, [("$4$", "$4$-өөс их зургаан тооны хоёр нь $5$-д хуваагдана: гуравны нэг.", "Two of the six numbers greater than $4$ are divisible by $5$, which is one third."), ("$2$", "$2$-оос их найман тооны хоёр нь $5$-д хуваагдана: дөрөвний нэг.", "Two of the eight numbers greater than $2$ are divisible by $5$, which is one quarter."), ("$6$", "$6$-аас их дөрвөн тооны нэг нь $5$-д хуваагдана: дөрөвний нэг.", "One of the four numbers greater than $6$ is divisible by $5$, which is one quarter.")])])
def _(n, t, wr):
    ok = [k for k in range(1, n) if Q(sum(x % t == 0 for x in range(k + 1, n + 1)), n - k) == Q(n // t, n)]
    assert ok == list(range(t, n, t))
    nm = ("тэгш", "even") if t == 2 else (f"${t}$-{'т' if t == 3 else 'д'} хуваагддаг", f"divisible by ${t}$")
    s = "$" + ",\\ ".join(map(str, ok)) + "$"
    return P(f"$1$-ээс ${n}$ хүртэл дугаарласан ${n}$ картаас нэгийг санамсаргүйгээр авна. $A$: тоо нь {nm[0]}. $B$: тоо нь $k$-аас их. Энд $k$ нь $1$-ээс ${n - 1}$ хүртэлх натурал тоо. $A$, $B$ хараат бус байх $k$-ийн бүх утгыг олоорой.", f"One card is taken at random from ${n}$ cards numbered $1$ to ${n}$. $A$: the number is {nm[1]}. $B$: the number is greater than $k$. Here $k$ is a natural number from $1$ to ${n - 1}$. Find all values of $k$ for which $A$ and $B$ are independent.",
             s, [(w[0], "path-missing", (w[1], w[2])) for w in wr],
             (f"$P(A) = {rat(Q(1, t))}$. Иймд $k$-аас их тоонуудын яг ${rat(Q(1, t))}$ хэсэг нь {nm[0]} байх ёстой. Утга бүрийг шалгахад $k$ нь {s} байна.", f"$P(A) = {rat(Q(1, t))}$, so exactly ${rat(Q(1, t))}$ of the numbers greater than $k$ must be {nm[1]}. Testing each value gives {s} for $k$."),
             ("$B$ болсныг мэдэхэд $A$-ийн магадлал өөрчлөгдөхгүй байх ёстой.", "Knowing that $B$ happened must not change the probability of $A$."), [eq(f"Rational({n}//{t} - {k}//{t}, {n}-{k})", Q(1, t)) for k in ok])


@D.kind("reverse", 3, [(70, 60), (80, 50), (90, 40)])
def _(p, q):
    a, b = Q(p, 100), Q(q, 100)
    x, y, s = a * b, (1 - a) * (1 - b), a + b
    assert [(i, j) for i in range(101) for j in range(i) if i * j == x * 10000 and (100 - i) * (100 - j) == y * 10000] == [(p, q)]
    return P(f"Бат, Дорж хоёр байг нэг нэг удаа харвана. Харвалтууд хараат бус. Хоёулаа онох магадлал ${dec(x)}$, хоёулаа алдах магадлал ${dec(y)}$. Бат Доржоос илүү сайн харвадаг. Бат онох магадлалыг олоорой.{DC[0]}", f"Bat and Dorj each shoot once at a target, independently. The probability that both hit is ${dec(x)}$ and the probability that both miss is ${dec(y)}$. Bat is the better shot. Find the probability that Bat hits.{DC[1]}",
             D_(a), ws((b, "other-value", ("Энэ нь Дорж онох магадлал.", "That is the probability that Dorj hits.")), (s / 2, "unweighted", ("Энэ нь хоёр магадлалын дундаж. Тэд тэнцүү биш.", "That is the average of the two probabilities, but they are not equal.")), (1 - y, "other-value", ("Энэ нь дор хаяж нэг нь онох магадлал.", "That is the probability that at least one of them hits.")), f=D_),
             (f"Магадлалуудыг $p$, $q$ гэе. $pq = {dec(x)}$. $(1 - p)(1 - q) = 1 - (p + q) + pq = {dec(y)}$ тул $p + q = {dec(s)}$. Иймд $p$, $q$ нь ${dec(a)}$ ба ${dec(b)}$. Бат илүү сайн харвадаг тул ихийг нь авна: ${dec(a)}$.", f"Call the probabilities $p$ and $q$. $pq = {dec(x)}$. From $(1 - p)(1 - q) = 1 - (p + q) + pq = {dec(y)}$ we get $p + q = {dec(s)}$. So $p$ and $q$ are ${dec(a)}$ and ${dec(b)}$, and Bat, the better shot, has the greater one: ${dec(a)}$."),
             ("Хоёулаа алдах магадлалыг $p$, $q$-ээр бичээд хаалт нээж, $p + q$-г олоорой.", "Write the probability that both miss with $p$ and $q$, open the brackets and find $p + q$."), [eq(f"{_s(a)}*{_s(b)}", x), eq(f"(1-{_s(a)})*(1-{_s(b)})", y)])


@D.kind("explain", 3, [(8, (1, 2, 3, 4), (1, 2, 5, 6), (1, 2, 7, 8)), (9, (1, 2, 3), (1, 4, 5), (1, 6, 7)), (12, (1, 2, 3, 4, 5, 6), (1, 2, 3, 7, 8, 9), (1, 4, 5, 7, 8, 10))])
def _(n, a, b, c):
    X = [set(a), set(b), set(c)]
    assert all(Q(len(x & y), n) == Q(len(x), n) * Q(len(y), n) for x, y in ((X[0], X[1]), (X[0], X[2]), (X[1], X[2])))
    ab, t, p = X[0] & X[1], X[0] & X[1] & X[2], Q(len(c), n)
    g = Q(len(t), len(ab))
    v = abs(g - p)
    st = lambda s: "$\\{" + ",\\ ".join(map(str, sorted(s))) + "\\}$"
    return P(f"$1$-ээс ${n}$ хүртэл дугаарласан ${n}$ картаас нэгийг санамсаргүйгээр авна. Гарсан тоо {st(a)} дотор байвал $A$, {st(b)} дотор байвал $B$, {st(c)} дотор байвал $C$ үзэгдэл болно. Эдгээрийн дурын хоёр нь хараат бус. $A$, $B$ хоёулаа болсныг мэдсэн үеийн $C$-ийн магадлал $P(C)$-ээс хэдээр ялгаатай вэ?{FR[0]}", f"One card is taken at random from ${n}$ cards numbered $1$ to ${n}$. $A$ happens if the number is in {st(a)}, $B$ if it is in {st(b)}, and $C$ if it is in {st(c)}. Any two of these events are independent. By how much does the probability of $C$, when you know that $A$ and $B$ have both happened, differ from $P(C)$?{FR[1]}",
             m(v), [("$0$", "assumed-independent", ("Хос хосоороо хараат бус байх нь гурвуулаа хараат бус гэсэн үг биш.", "Independent in pairs does not mean that all three are independent."))] + ws((p, "other-value", ("Энэ нь $P(C)$.", "That is $P(C)$.")), (g, "other-value", ("Энэ нь нөхцөлт магадлал. Ялгаврыг олно.", "That is the conditional probability. Find the difference.")), (Q(len(t), n), "path-only", ("Энэ нь гурван үзэгдэл хамт болох магадлал.", "That is the probability that all three happen.")), top=2),
             (f"$A$, $B$ хоёулаа болсон бол {st(ab)} үлдэнэ. Үүнээс $C$-д {st(t)} багтах тул нөхцөлт магадлал ${rat(g)}$. $P(C) = {rat(p)}$ тул ялгавар ${rat(v)}$.", f"If both $A$ and $B$ happened, {st(ab)} is left. Of these, {st(t)} belongs to $C$, so the conditional probability is ${rat(g)}$. $P(C) = {rat(p)}$, so the difference is ${rat(v)}$."),
             ("$A$ ба $B$-д хоёуланд нь багтах тоонуудыг бичээрэй.", "Write the numbers that are in both $A$ and $B$."), [eq(f"Abs(Rational({len(t)},{len(ab)})-Rational({len(c)},{n}))", v)])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Бүтэн магадлал", "Total probability"),
          ("Замын дагуу үржүүлж, замуудын хооронд нэмнэ.", "Multiply along each path and add the paths together."),
          ("Үзэгдэл хэд хэдэн тохиолдлоор болж болох үед түүний магадлалыг олох, эсвэл нийт магадлалаас буцааж бодох.", "Find the probability of an event that can happen in several cases, or work back from the total."),
          ("Тохиолдол бүрийн магадлалыг тэр үеийн нөхцөлт магадлалаар үржүүлээд нэмнэ. Тохиолдлуудын магадлалын нийлбэр $1$.", "Multiply the probability of each case by the conditional probability in that case, then add. The probabilities of the cases add up to $1$."))


@E_.kind("figure", 2, [((50, 30, 20), (2, 3, 5), 2), ((40, 35, 25), (10, 20, 4), 1), ((60, 30, 10), (5, 10, 20), 0)])
def _(w, c, h):
    pr = [Q(a * b, 10000) for a, b in zip(w, c)]
    v = sum(pr)
    assert sum(w) == 100 and v == cnd([y < c[i] for i in range(3) for x in range(w[i]) for y in range(100)], lambda s: s, ANY)
    fig = tree([("?" if i == h else d(w[i]), "I" * (i + 1), [(d(c[i]), ("гэмтэлтэй", "faulty")), (None, ("бүтэн", "good"))]) for i in range(3)], gap=2.2)
    sm = " + ".join(f"{d(a)} \\cdot {d(b)}" for a, b in zip(w, c))
    x, y = [w[i] for i in range(3) if i != h]
    return P(f"Үйлдвэр чийдэнг гурван шугамаар хийдэг. Санамсаргүйгээр авсан чийдэн аль шугамынх байх, гэмтэлтэй байх магадлалыг модны схемд бичжээ. Нэг шугамын магадлалыг асуултын тэмдгээр орлуулав. Санамсаргүйгээр авсан чийдэн гэмтэлтэй байх магадлалыг олоорой.{DC[0]}", f"A factory makes lamps on three lines. For a lamp taken at random, the tree shows the probabilities of the line it comes from and of a fault. A question mark stands in place of the probability of one line. Find the probability that a lamp taken at random is faulty.{DC[1]}",
             D_(v), ws((Q(sum(c), 100), "unweighted", ("Гэмтлийн гурван магадлалыг шууд нэмжээ. Тус бүрийг шугамынх нь магадлалаар үржүүлнэ.", "The three rates were simply added. Multiply each by the probability of its line.")), (v - pr[h], "path-missing", ("Асуултын тэмдэгтэй шугамын замыг орхижээ.", "The path of the line with the question mark was left out.")), (1 - v, "opposite"), f=D_),
             (f"Дутуу магадлал $1 - {d(x)} - {d(y)} = {d(w[h])}$. ${sm} = {dec(v)}$.", f"The missing probability is $1 - {d(x)} - {d(y)} = {d(w[h])}$. ${sm} = {dec(v)}$."),
             ("Гурван шугамын магадлалын нийлбэр хэд байх ёстой вэ?", "What must the probabilities of the three lines add up to?"), [eq("+".join(f"Rational({a},100)*Rational({b},100)" for a, b in zip(w, c)), v)], fig=fig)


@E_.kind("figure", 3, [((180, 90, 90), ("$1$ гэсэн хэсэг дугуйн хагас, үлдсэн хоёр хэсэг тэнцүү", "The sector $1$ is half of the circle and the other two sectors are equal")), ((90, 180, 90), ("$2$ гэсэн хэсэг дугуйн хагас, үлдсэн хоёр хэсэг тэнцүү", "The sector $2$ is half of the circle and the other two sectors are equal")), ((120, 120, 120), ("Гурван хэсэг тэнцүү", "The three sectors are equal"))])
def _(an, t):
    w = [Q(a, 360) for a in an]
    v = sum(p * Q(1, 2 ** (i + 1)) for i, p in enumerate(w))
    assert v == cnd([(fr(w[i]) * Fr(1, 2 ** (i + 1)), "".join(s)) for i in range(3) for s in product("HT", repeat=i + 1)], lambda s: "T" not in s, ANY)
    sm = " + ".join(f"{rat(p)} \\cdot {rat(Q(1, 2 ** (i + 1)))}" for i, p in enumerate(w))
    return P(f"Эргэгчийг эргүүлээд, гарсан тоогоор зоосыг төдөн удаа шиднэ. {t[0]}. Бүх шидэлтэд сүлдтэй тал буух магадлал хэд вэ?{FR[0]}", f"The spinner is spun, and then a coin is tossed as many times as the number shown. {t[1]}. What is the probability that every toss is heads?{FR[1]}",
             m(v), ws((Q(7, 24), "unweighted", ("Гурван тоог ижил боломжтой гэж үзжээ. Хэсгүүдийн хэмжээ өөр.", "The three numbers were treated as equally likely, but the sectors differ in size.")), (Q(7, 8), "unweighted", ("Магадлалуудыг эргэгчийн магадлалаар үржүүлэлгүй шууд нэмжээ.", "The probabilities were added without multiplying by those of the spinner.")), (w[0] / 2, "path-missing", ("Зөвхөн $1$ гарах замыг тооцжээ.", "Only the path through $1$ was counted.")), (1 - v, "opposite")),
             (f"$1$, $2$, $3$ гарсан үед бүгд сүлдтэй тал байх магадлал дарааллаараа $\\frac{{1}}{{2}}$, $\\frac{{1}}{{4}}$, $\\frac{{1}}{{8}}$. ${sm} = {rat(v)}$.", f"For the numbers $1$, $2$, $3$ the probability of all heads is $\\frac{{1}}{{2}}$, $\\frac{{1}}{{4}}$, $\\frac{{1}}{{8}}$. ${sm} = {rat(v)}$."),
             ("Эргэгчийн гурван тоогоор гурван тохиолдолд хуваагаарай.", "Split the problem into three cases, one for each number on the spinner."), [eq("+".join(f"Rational({a},360)*Rational(1,2)**{i + 1}" for i, a in enumerate(an)), v)], fig=spinner([(i + 1, a) for i, a in enumerate(an)]))


@E_.kind("compare", 3, [(60, (50, 10), (5, 60)), (30, (40, 10), (10, 50)), (70, (30, 20), (10, 50))])
def _(p, L, R_):
    f = lambda r: Q(p * r[0] + (100 - p) * r[1], 10000)
    a, b = f(L), f(R_)
    assert a != b and a == cnd([(x < p, y) for x in range(100) for y in range(100)], lambda s: s[1] < (L[0] if s[0] else L[1]), ANY)
    v, r, o = (a, L, b) if a > b else (b, R_, a)
    sd = ("Зүүн", "left") if a > b else ("Баруун", "right")
    big1 = p * r[0] > (100 - p) * r[1]
    T = [table([("Хаалгач үсрэх тал", "Keeper jumps")[k], ("Бөмбөг зүүн тийш", "Ball to the left")[k], ("Бөмбөг баруун тийш", "Ball to the right")[k]], [[("Зүүн", "Left")[k], f"${d(L[0])}$", f"${d(L[1])}$"], [("Баруун", "Right")[k], f"${d(R_[0])}$", f"${d(R_[1])}$"]]) for k in (0, 1)]
    return P(f"Тоглогч торгуулийн цохилтыг ${d(p)}$ магадлалтай зүүн тийш, бусад үед баруун тийш цохидог. Хаалгач бөмбөгийг хаах нөхцөлт магадлалыг хүснэгтэд өгөв. Хаалгач үргэлж нэг тал руу үсрэхээр шийджээ. Тэр илүү ашигтай тал руу үсэрвэл бөмбөгийг хаах магадлал хэд болох вэ?{DC[0]}{T[0]}", f"A player kicks a penalty to the left with probability ${d(p)}$ and otherwise to the right. The table gives the conditional probabilities that the keeper saves the ball. The keeper decides always to jump to the same side. If he jumps to the better side, what is his probability of a save?{DC[1]}{T[1]}",
             D_(v), ws((o, "other-value", ("Энэ нь ашиг багатай талынх.", "That belongs to the worse side.")), (Q(sum(r), 200), "unweighted", ("Мөрийн хоёр тоог шууд дундажлажээ. Цохилтын хоёр чиглэл ижил боломжтой биш.", "The two numbers in the row were averaged, but the two directions are not equally likely.")), (Q(max(r), 100), "no-condition", ("Энэ нь бөмбөг яг тэр тал руу ирсэн үеийн магадлал.", "That is the probability only when the ball comes to that side.")), f=D_),
             (f"Зүүн тийш үсэрвэл ${d(p)} \\cdot {d(L[0])} + {d(100 - p)} \\cdot {d(L[1])} = {dec(a)}$. Баруун тийш үсэрвэл ${d(p)} \\cdot {d(R_[0])} + {d(100 - p)} \\cdot {d(R_[1])} = {dec(b)}$. {sd[0]} тал нь ашигтай: ${dec(v)}$.", f"Jumping left gives ${d(p)} \\cdot {d(L[0])} + {d(100 - p)} \\cdot {d(L[1])} = {dec(a)}$. Jumping right gives ${d(p)} \\cdot {d(R_[0])} + {d(100 - p)} \\cdot {d(R_[1])} = {dec(b)}$. The {sd[1]} side is better: ${dec(v)}$."),
             ("Хүснэгтийн мөр бүрд бүтэн магадлалыг олоорой.", "Find the total probability for each row of the table."), [eq(f"Max({_s(a)}, {_s(b)})", v), eq(f"Rational({p},100)*Rational({r[0]},100)+(1-Rational({p},100))*Rational({r[1]},100)", v)])


@E_.kind("reverse", 3, [(50, 80, 60, 72, 30), (60, 90, 60, 80, 40), (80, 75, 35, 45, 20)])
def _(n, a, b, t, k):
    assert [x for x in range(n + 1) if a * x + b * (n - x) == t * n] == [k] and a * k % 100 == 0 == b * (n - k) % 100
    return P(f"Хоёр бүлэгт нийт ${n}$ сурагч бий. Шалгалтад нэгдүгээр бүлгийн ${a}\\%$, хоёрдугаар бүлгийн ${b}\\%$, бүх сурагчийн ${t}\\%$ нь тэнцжээ. Нэгдүгээр бүлэгт хэдэн сурагч байна вэ?", f"Two groups have ${n}$ pupils together. In a test ${a}\\%$ of the first group, ${b}\\%$ of the second group and ${t}\\%$ of all the pupils passed. How many pupils are in the first group?",
             N(k), ws((n - k, "other-value", ("Энэ нь хоёрдугаар бүлгийн сурагчдын тоо.", "That is the number of pupils in the second group.")), (n // 2, "unweighted", (f"Бүлгүүд тэнцүү бол нийт хувь ${dec(Q(a + b, 2))}\\%$ байх байсан.", f"With equal groups the total would be ${dec(Q(a + b, 2))}\\%$.")), (t * n // 100, "other-value", ("Энэ нь тэнцсэн бүх сурагчийн тоо.", "That is the number of all the pupils who passed.")), f=N, top=None),
             (f"Нэгдүгээр бүлэгт $x$ сурагч байна гэе. ${d(a)}x + {d(b)}({n} - x) = {d(t)} \\cdot {n}$. Эндээс ${dec(Q(a - b, 100))}x = {dec(Q(t * n - b * n, 100))}$, $x = {k}$.", f"Let the first group have $x$ pupils. ${d(a)}x + {d(b)}({n} - x) = {d(t)} \\cdot {n}$. So ${dec(Q(a - b, 100))}x = {dec(Q(t * n - b * n, 100))}$, $x = {k}$."),
             ("Нэгдүгээр бүлгийн сурагчдын тоог $x$ гээд тэнцсэн сурагчдын тоог хоёр аргаар бичээрэй.", "Let the first group have $x$ pupils and write the number who passed in two ways."), [eq(f"Rational({a},100)*{k}+Rational({b},100)*({n}-{k})", Q(t * n, 100))])


@E_.kind("modelling", 3, [(200, 130), (300, 180), (160, 100)])
def _(n, y):
    h = n // 2
    v = Q(100 * (y - h), h)
    assert Q(1, 2) + Q(1, 2) * v / 100 == Q(y, n)
    return P(f"«Та гэрийн даалгавраа хуулдаг уу?» гэсэн асуултад сурагчид нууцаар хариулав. Хүн бүр зоос шидээд хэнд ч үзүүлэхгүй. Сүлдтэй тал буувал «тийм» гэж, тоотой тал буувал үнэнээ бичнэ. ${n}$ сурагчийн ${y}$ нь «тийм» гэж бичжээ. Яг хагаст нь сүлдтэй тал буусан гэж үзвэл сурагчдын ойролцоогоор хэдэн хувь нь даалгавраа хуулдаг вэ?", f"Pupils answered a private question: “Do you copy your homework?” Each one tossed a coin and showed it to nobody. After heads they wrote “yes”, and after tails they wrote the truth. ${y}$ of the ${n}$ pupils wrote “yes”. Suppose that exactly half of them tossed heads. About what percentage of the pupils copy their homework?",
             pc(v), ws((Q(100 * y, n), "no-condition", ("Энд сүлдтэй тал буусан учраас «тийм» гэж бичсэн сурагчид ч орсон.", "This also includes the pupils who wrote “yes” only because of heads.")), (Q(100 * (y - h), n), "old-total", ("Бүх сурагч биш, тэдний хагас нь л үнэнээ бичсэн.", "Only half of the pupils wrote the truth, not all of them.")), (100 - v, "opposite", ("Энэ нь даалгавраа хуулдаггүй хувь.", "That is the percentage who do not copy.")), f=pc, top=100),
             (f"${h}$ сурагч зоосны улмаас «тийм» гэсэн. Үнэнээ бичсэн ${h}$ сурагчийн ${y} - {h} = {y - h}$ нь «тийм» гэсэн: ${dec(v)}\\%$.", f"${h}$ pupils wrote “yes” because of the coin. Of the ${h}$ who wrote the truth, ${y} - {h} = {y - h}$ wrote “yes”: ${dec(v)}\\%$."),
             ("Зоосны улмаас «тийм» гэж бичсэн сурагчдыг эхлээд хасаарай.", "First take away those who wrote “yes” because of the coin."), [eq(f"100*Rational({y}-{h}, {h})", v)])


@E_.kind("reverse", 3, [(70, 20), (60, 10), (80, 30)])
def _(a, b):
    v = Q(b, 100 - a + b)
    x = .5
    for _i in range(200):  # start anywhere and follow the days: the probability settles at v
        x = x * a / 100 + (1 - x) * b / 100
    assert abs(x - float(v)) < 1e-9
    return P(f"Загварт бороотой өдрийн маргааш бороо орох магадлал ${d(a)}$, бороогүй өдрийн маргааш бороо орох магадлал ${d(b)}$. Бороо орох магадлал өдөр бүр ижил $x$ гэж үзээд $x$-ийг олоорой.{DC[0]}", f"In a model, the probability of rain is ${d(a)}$ on the day after a rainy day and ${d(b)}$ on the day after a dry day. Suppose that the probability of rain is the same number $x$ on every day. Find $x$.{DC[1]}",
             D_(v), ws((Q(a + b, 200), "unweighted", ("Хоёр магадлалын дундаж авчээ. Бороотой, бороогүй өдөр ижил боломжтой биш.", "The two probabilities were averaged, but rainy and dry days are not equally likely.")), (1 - v, "opposite", ("Энэ нь бороо орохгүй байх магадлал.", "That is the probability of a dry day.")), (Q(a - b, 100), "other-value", ("Энэ нь хоёр нөхцөлт магадлалын ялгавар.", "That is the difference of the two conditional probabilities.")), f=D_),
             (f"Маргааш бороо орох магадлал: $x = {d(a)}x + {d(b)}(1 - x)$. Эндээс ${dec(Q(100 - a + b, 100))}x = {d(b)}$, $x = {dec(v)}$.", f"For tomorrow, $x = {d(a)}x + {d(b)}(1 - x)$. So ${dec(Q(100 - a + b, 100))}x = {d(b)}$, $x = {dec(v)}$."),
             ("Маргааш бороо орох магадлалыг өнөөдрийн хоёр тохиолдлоор, $x$ ашиглан бичээрэй.", "Write tomorrow's probability of rain in terms of $x$, using the two cases for today."), [eq(f"{_s(Q(a, 100))}*{_s(v)}+{_s(Q(b, 100))}*(1-{_s(v)})", v)])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Үр дагавраас шалтгаан руу", "From the effect back to the cause"),
          ("Мэдэгдсэн үр дагаварт хүргэх бүх замыг нэмээд хуваарьт бичнэ.", "Add every path that leads to the known effect and put the sum in the denominator."),
          ("Байесийн томьёо эсвэл давтамжийн хүснэгтээр үр дагавраас шалтгааны магадлалыг олох.", "Use Bayes' theorem or a table of counts to find the probability of a cause from its effect."),
          ("$P(B \\mid A) = \\frac{P(B) \\cdot P(A \\mid B)}{P(A)}$. Энд $B$ нь шалтгаан, $A$ нь мэдэгдсэн үр дагавар, $P(A)$ нь бүтэн магадлал.", "$P(B \\mid A) = \\frac{P(B) \\cdot P(A \\mid B)}{P(A)}$, where $B$ is the cause, $A$ is the known effect and $P(A)$ is its total probability."))


@G_.kind("stripped-drill", 1, [(200, 90, 800, 5), (50, 80, 950, 10), (100, 95, 900, 20)])
def _(s, h, g, f):
    a, b = s * h // 100, g * f // 100
    assert a * 100 == s * h and b * 100 == g * f and s + g == 1000
    T = [table([("Имэйл", "Emails")[k], ("Тоо", "Number")[k], ("Тэмдэглэсэн хувь", "Marked")[k]], [[("Спам", "Spam")[k], N(s), f"${h}\\%$"], [("Энгийн", "Ordinary")[k], N(g), f"${f}\\%$"]]) for k in (0, 1)]
    return P(f"Шүүлтүүр $1000$ имэйлийн заримыг тэмдэглэжээ. Тэмдэглэсэн имэйл спам байх магадлалыг имэйлийн тоогоор бутархай болгон бичнэ. Хураахаас өмнө энэ бутархайн хуваарь хэд вэ?{T[0]}", f"A filter marked some of $1000$ emails. The probability that a marked email is spam is written as a fraction of two numbers of emails. What is the denominator of this fraction before it is simplified?{T[1]}",
             N(a + b), ws((a, "other-value", ("Энэ нь хүртвэрт бичих тоо: тэмдэглэсэн спам.", "That number is for the numerator: the marked spam.")), (s, "reversed", ("Энэ нь бүх спамын тоо. Нөхцөл нь имэйл тэмдэглэгдсэн байх.", "That is all the spam. The condition is that the email was marked.")), (1000, "old-total"), f=N, top=None),
             (f"Тэмдэглэсэн спам ${a}$, тэмдэглэсэн энгийн имэйл ${b}$. Хуваарьт бүх тэмдэглэсэн имэйлийн тоо бичигдэнэ: ${a} + {b} = {a + b}$.", f"${a}$ spam emails and ${b}$ ordinary emails were marked. The denominator is the number of all marked emails: ${a} + {b} = {a + b}$."),
             ("Мөр бүрд хэдэн имэйл тэмдэглэгдсэнийг олоорой.", "Find how many emails were marked in each row."), [eq(f"Rational({s}*{h}+{g}*{f},100)", a + b)])


@G_.kind("explain", 2, [(30, 60, 20, 0), (40, 30, 70, 1), (20, 40, 40, 2)])
def _(r, a, b, k):
    po = Q(r * a, r * a + (100 - r) * b)
    assert (po > Q(r, 100), po < Q(r, 100), po == Q(r, 100))[k]
    assert po == cnd([(x < r, y) for x in range(100) for y in range(100)], lambda s: s[0], lambda s: s[1] < (a if s[0] else b))
    wd = [("өснө", "increases"), ("буурна", "decreases"), ("өөрчлөгдөхгүй", "stays the same")]
    T = [table([("Өдөр", "Day")[j], ("Өглөө нь үүлтэй байх магадлал", "Probability of a cloudy morning")[j]], [[("Бороотой", "Rainy")[j], f"${d(a)}$"], [("Бороогүй", "Dry")[j], f"${d(b)}$"]]) for j in (0, 1)]
    c = f"{d(a)} {'><='[k]} {d(b)}"
    why = [("Үүлтэй өглөө бороотой өдөр илүү элбэг тул бороо орох магадлал өснө", "A cloudy morning is more usual on rainy days, so the probability of rain increases"), ("Үүлтэй өглөө бороогүй өдөр илүү элбэг тул бороо орох магадлал буурна", "A cloudy morning is more usual on dry days, so the probability of rain decreases"), ("Үүлтэй өглөө хоёр төрлийн өдөрт ижил элбэг тул мэдээлэл өгөхгүй", "A cloudy morning is equally usual on both kinds of day, so it tells us nothing")][k]
    return P(f"Нэгэн загварт өдөр бороотой байх магадлал ${d(r)}$. Өглөө нь үүлтэй байх магадлалыг хүснэгтэд өгөв. Өнөө өглөө үүлтэй байна. Үүнийг мэдсэний дараа өнөөдөр бороо орох магадлал яаж өөрчлөгдөх вэ? «Өснө», «буурна», «өөрчлөгдөхгүй» гэсэн хариултын нэгийг бичээрэй.{T[0]}", f"In a model the probability that a day is rainy is ${d(r)}$. The table gives the probabilities of a cloudy morning. This morning is cloudy. What happens to the probability of rain today when you learn this? Write one of the answers “increases”, “decreases”, “stays the same”.{T[1]}",
             wd[k], [(wd[i], "reversed", (f"Хүснэгтийн хоёр магадлалыг жишээрэй: ${c}$.", f"Compare the two probabilities in the table: ${c}$.")) for i in range(3) if i != k] + [(("тогтоох боломжгүй", "impossible to tell"), "cannot-tell")],
             (f"${c}$. {why[0]}. Одоо магадлал ${rat(po)}$.", f"${c}$. {why[1]}. The probability is now ${rat(po)}$."),
             ("Үүлтэй өглөө ямар өдөр илүү элбэг вэ?", "On which kind of day is a cloudy morning more usual?"), [f"Rational({r * a},{r * a + (100 - r) * b}) {'>' if k == 0 else '<' if k == 1 else '<='} Rational({r},100)"] + ([eq(f"Rational({r * a},{r * a + (100 - r) * b})", Q(r, 100))] if k == 2 else []))


@G_.kind("figure", 2, [((4, 2), (3, 3), 0), ((3, 2), (2, 3), 0), ((1, 3), (3, 3), 1)])
def _(a, b, c):
    f = lambda x: Q(x[c] * (x[c] - 1), sum(x) * (sum(x) - 1))
    o = lambda x: Q(x[c], sum(x))
    p, q = f(a), f(b)
    v = p / (p + q)
    space = [(Fr(1, 2 * sum(x) * (sum(x) - 1)), (n, i < x[c] and j < x[c])) for n, x in (("A", a), ("B", b)) for i, j in permutations(range(sum(x)), 2)]
    assert v == cnd(space, lambda s: s[0] == "A", lambda s: s[1])
    col = CL["rw"[c]]
    T = [table([("Уут", "Bag")[k], ("Улаан", "Red")[k], ("Цагаан", "White")[k]], [["$A$", N(a[0]), N(a[1])], ["$B$", N(b[0]), N(b[1])]]) for k in (0, 1)]
    ab = lambda x: " \\cdot ".join((rat(Q(x[c], sum(x))), rat(Q(x[c] - 1, sum(x) - 1)))) + f" = {rat(f(x))}"
    return P(f"Хүснэгтэд хоёр уутан дахь бөмбөлгийн тоог өгөв. Зоос шидэж аль уутыг авахыг шийдэв. Тэр уутнаас хоёр бөмбөлгийг буцааж тавихгүйгээр сугалахад хоёулаа {col[0]} гарчээ. Энэ нь $A$ уут байх магадлал хэд вэ?{FR[0]}{T[0]}", f"The table shows the marbles in two bags. A coin is tossed to decide which bag is used. Two marbles are drawn from that bag and not put back, and both are {col[1]}. What is the probability that it was bag $A$?{FR[1]}{T[1]}",
             m(v), ws((Q(1, 2), "no-condition", ("Энэ нь бөмбөлөг сугалахаас өмнөх магадлал.", "That is the probability before any marble is drawn.")), (o(a) / (o(a) + o(b)), "path-missing", ("Зөвхөн нэг бөмбөлгийг тооцжээ.", "Only one marble was taken into account.")), (p, "reversed", (f"Энэ нь $A$ уутнаас хоёр {col[0]} бөмбөлөг гарах магадлал.", f"That is the probability of two {col[1]} marbles from bag $A$.")), (1 - v, "opposite", ("Энэ нь $B$ уут байх магадлал.", "That is the probability of bag $B$."))),
             (f"Хоёр {col[0]} гарах магадлал: $A$ уутнаас ${ab(a)}$, $B$ уутнаас ${ab(b)}$. Уутууд ижил боломжтой тул ${rat(p)} : ({rat(p)} + {rat(q)}) = {rat(v)}$.", f"The probability of two {col[1]} marbles is ${ab(a)}$ for bag $A$ and ${ab(b)}$ for bag $B$. The bags are equally likely, so ${rat(p)} : ({rat(p)} + {rat(q)}) = {rat(v)}$."),
             (f"Уут тус бүрээс хоёр {col[0]} бөмбөлөг гарах магадлалыг эхлээд олоорой.", f"First find the probability of two {col[1]} marbles for each bag."), [eq(f"{_s(p)}/2/({_s(p)}/2+{_s(q)}/2)", v)])


@G_.kind("multi-step", 3, [(2, 3, 1), (1, 4, 2), (3, 2, 1)])
def _(a, b, c):
    v, n = Q(2 * a, 2 * a + b), a + b + c
    sides = [s for s, k in (("RR", a), ("RW", b), ("WW", c)) for _ in range(k)]
    assert v == cnd([(s[i], s[1 - i]) for s in sides for i in (0, 1)], lambda s: s[1] == "R", lambda s: s[0] == "R")
    T = [table([("Картын хоёр тал", "Two sides of the card")[k], ("Картын тоо", "Cards")[k]], [[("улаан, улаан", "red, red")[k], N(a)], [("улаан, цагаан", "red, white")[k], N(b)], [("цагаан, цагаан", "white, white")[k], N(c)]]) for k in (0, 1)]
    return P(f"Хайрцагт хоёр талыг нь будсан ${n}$ карт бий. Нэг картыг санамсаргүйгээр авч ширээн дээр тавив. Аль ч тал нь дээш харах нь ижил боломжтой. Дээд тал нь улаан байв. Доод тал нь ч улаан байх магадлал хэд вэ?{FR[0]}{T[0]}", f"A box holds ${n}$ cards with painted sides. One card is taken at random and laid on the table, and either side is equally likely to be on top. The top side is red. What is the probability that the bottom side is red too?{FR[1]}{T[1]}",
             m(v), ws((Q(a, a + b), "unweighted", ("Хоёр тал нь улаан карт улаан талаараа дээш харах боломж хоёр дахин их.", "A card that is red on both sides is twice as likely to show red.")), (Q(a, n), "no-condition"), (Q(1, 2), "unweighted", ("Улаан тал бүхий хоёр төрлийн карт ижил боломжтой биш.", "The two kinds of card with a red side are not equally likely.")), (1 - v, "opposite")),
             (f"Улаан тал нийт $2 \\cdot {a} + {b} = {2 * a + b}$ бий, аль нь ч дээш харах нь ижил боломжтой. Үүнээс нөгөө тал нь ч улаан байх нь ${2 * a}$: ${rat(v)}$.", f"There are $2 \\cdot {a} + {b} = {2 * a + b}$ red sides, all equally likely to be on top. For ${2 * a}$ of them the other side is red too: ${rat(v)}$."),
             ("Картыг биш, улаан талуудыг тоолоорой.", "Count red sides, not cards."), [eq(f"Rational(2*{a},2*{a}+{b})", v)])


@G_.kind("figure", 3, [((50, 30, 20), 80), ((60, 30, 10), 50), ((40, 35, 25), 75)])
def _(p, f):
    a = Q(p[0] * (100 - f), 10000)
    rest = Q(p[1] + p[2], 100)
    v = a / (a + rest)
    assert sum(p) == 100 and v == cnd([(i, y >= f) for i in range(3) for _ in range(p[i]) for y in range(100)], lambda s: s[0] == 0, lambda s: s[0] or s[1])
    fig = tree([(d(p[1]), ("хүрэм", "coat")), (d(p[0]), ("цүнх", "bag"), [(d(f), ("олдоно", "found")), ("?", ("олдохгүй", "not found"))]), (d(p[2]), ("гэр", "home"))], gap=2.4)
    return P(f"Номин утсаа цүнхэндээ, хүрмэндээ эсвэл гэртээ үлдээжээ. Магадлалыг модны схемд өгөв. Утас цүнхэнд байвал яаран хайхад ${d(f)}$ магадлалтай олдоно. Тэр цүнхэн дотроо яаран хайгаад утсаа олсонгүй. Одоо утас цүнхэнд байх магадлал хэд вэ?{FR[0]}", f"Nomin left her phone in her bag, in her coat or at home. The tree shows the probabilities. If the phone is in the bag, a quick search finds it with probability ${d(f)}$. She searched the bag quickly and did not find it. What is now the probability that the phone is in the bag?{FR[1]}",
             m(v), ws((Q(100 - f, 100), "reversed", ("Энэ нь утас цүнхэнд байгаа үед олдохгүй байх магадлал.", "That is the probability of missing the phone when it is in the bag.")), (a, "path-only"), (Q(p[0], 100), "no-condition", ("Энэ нь хайхаас өмнөх магадлал.", "That is the probability before the search.")), (1 - v, "opposite")),
             (f"Цүнхэнд байгаа боловч олдохгүй: ${d(p[0])} \\cdot {d(100 - f)} = {dec(a)}$. Өөр газар байх: ${d(p[1])} + {d(p[2])} = {dec(rest)}$. Иймд ${dec(a)} : ({dec(a)} + {dec(rest)}) = {rat(v)}$.", f"In the bag but not found: ${d(p[0])} \\cdot {d(100 - f)} = {dec(a)}$. Somewhere else: ${d(p[1])} + {d(p[2])} = {dec(rest)}$. So ${dec(a)} : ({dec(a)} + {dec(rest)}) = {rat(v)}$."),
             ("Утас цүнхнээс олдохгүй байх гурван замыг бүгдийг нь тооцоорой.", "Count all three paths on which the phone is not found in the bag."), [eq(f"{_s(a)}/({_s(a)}+{_s(rest)})", v)], fig=fig)


@G_.kind("compare", 3, [(90, 30, 25, 10), (80, 10, 50, 20), (60, 20, 40, 10)])
def _(h, f, r1, r2):
    po = lambda r: Q(r * h, r * h + (100 - r) * f)
    u, w = po(r1), po(r2)
    for r in (r1, r2):
        assert po(r) == cnd([(x < r, y) for x in range(100) for y in range(100)], lambda s: s[0], lambda s: s[1] < (h if s[0] else f))
    v = u - w
    T = [table([("Цех", "Workshop")[k], ("Гэмтэлтэй бүтээгдэхүүн", "Faulty items")[k]], [["$X$", f"${r1}\\%$"], ["$Y$", f"${r2}\\%$"]]) for k in (0, 1)]
    j = lambda r: Q(r * h, 10000)
    return P(f"Мэдрэгч гэмтэлтэй бүтээгдэхүүний ${h}\\%$-д, бүтэн бүтээгдэхүүний ${f}\\%$-д дохио өгдөг. Түүнийг хоёр цехэд ашигладаг. Цех тус бүрд нэг бүтээгдэхүүн дээр дохио өгөв. $X$ цехийнх нь гэмтэлтэй байх магадлал $Y$ цехийнхээс хэдээр их вэ?{FR[0]}{T[0]}", f"A sensor gives a signal for ${h}\\%$ of faulty items and for ${f}\\%$ of good items. It is used in two workshops. In each workshop it has just given a signal for one item. By how much is the probability that the item is faulty greater in workshop $X$ than in $Y$?{FR[1]}{T[1]}",
             m(v), [("$0$", "no-condition", ("Мэдрэгч ижил боловч гэмтэлтэй бүтээгдэхүүний хувь өөр тул хариу ч өөр.", "The sensor is the same, but the share of faulty items differs, so the results differ."))] + ws((Q(r1 - r2, 100), "no-condition", ("Энэ нь дохио өгөхөөс өмнөх магадлалын ялгавар.", "That is the difference before any signal.")), (u, "other-value", ("Энэ нь зөвхөн $X$ цехийн магадлал.", "That is the probability for workshop $X$ only.")), (j(r1) - j(r2), "path-only", ("Дохио өгөх бүтэн магадлалд хуваагаагүй байна.", "The results were not divided by the total probability of a signal."))),
             (f"$X$ цехийн $1000$ бүтээгдэхүүнээс гэмтэлтэй ${r1 * h // 10}$, бүтэн ${(100 - r1) * f // 10}$ дээр дохио өгнө: ${rat(u)}$. $Y$ цехэд ${r2 * h // 10}$ ба ${(100 - r2) * f // 10}$: ${rat(w)}$. Ялгавар ${rat(v)}$.", f"Of $1000$ items in workshop $X$, ${r1 * h // 10}$ faulty and ${(100 - r1) * f // 10}$ good ones give a signal: ${rat(u)}$. In $Y$ the numbers are ${r2 * h // 10}$ and ${(100 - r2) * f // 10}$: ${rat(w)}$. The difference is ${rat(v)}$."),
             ("Цех бүрд $1000$ бүтээгдэхүүн байна гэж үзээд дохионы тоог олоорой.", "Suppose each workshop has $1000$ items and count the signals."), [eq(f"Rational({r1}*{h},{r1}*{h}+{100 - r1}*{f}) - Rational({r2}*{h},{r2}*{h}+{100 - r2}*{f})", v)])


@G_.kind("reverse", 3, [(50, 4), (60, 3), (40, 5)])
def _(p, k):
    f = lambda j: Q(p, 100) / (Q(p, 100) + Q(100 - p, 100 * j))
    v = f(k)
    assert [j for j in range(1, 60) if f(j) == v] == [k]
    say = lambda j: (f"${j}$ хувилбартай бол энэ магадлал ${rat(f(j))}$ байх байсан.", f"With ${j}$ answers this probability would be ${rat(f(j))}$.")
    e = f"\\frac{{{d(p)}}}{{{d(p)} + \\frac{{{d(100 - p)}}}{{k}}}} = {rat(v)}"
    return P(f"Асуулт бүр $k$ хувилбартай, нэг нь зөв. Сараа хариуг ${d(p)}$ магадлалтай мэднэ, мэдвэл зөв хариулна. Мэдэхгүй бол нэг хувилбарыг санамсаргүйгээр тэмдэглэнэ. Түүний нэг хариулт зөв байв. Тэр хариуг үнэхээр мэдсэн байх магадлал ${rat(v)}$. $k$-г олоорой.", f"Each question has $k$ possible answers and one of them is right. Saraa knows the answer with probability ${d(p)}$, and then she answers correctly. Otherwise she marks one answer at random. One of her answers was right. The probability that she really knew it is ${rat(v)}$. Find $k$.",
             N(k), [(N(j), "other-value", say(j)) for j in (k + 1, k - 1, k + 2)],
             (f"Зөв хариулах магадлал ${d(p)} + \\frac{{{d(100 - p)}}}{{k}}$. ${e}$ тэгшитгэлээс $k = {k}$.", f"She answers correctly with probability ${d(p)} + \\frac{{{d(100 - p)}}}{{k}}$. The equation ${e}$ gives $k = {k}$."),
             ("Зөв хариулах хоёр зам бий: мэдсэн, эсвэл таасан.", "There are two paths to a right answer: she knew it or she guessed."), [eq(f"Rational({p},100)/(Rational({p},100)+Rational({100 - p},100)/{k})", v)])


# ---------------------------------------------------------------- G
H = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолтын алдааг олж, зөв хариуг бичнэ.", "Find the error in the reasoning and write the right answer."),
         ("Нөхцөлт магадлалын түгээмэл алдааг таньж засах.", "Recognise and correct the usual mistakes with conditional probability."),
         ("Юу мэдэгдсэн, юуг асуусан, хуваарьт юу байх ёстойг шалгана.", "Check what is known, what is asked and what belongs in the denominator."))


@H.kind("find-the-mistake", 1, [(12, 18, 8, 22, ("Мөнхөө", "Munkhuu")), (9, 6, 15, 20, ("Ананд", "Anand")), (10, 15, 6, 14, ("Марал", "Maral"))])
def _(a, b, c, e, nm):
    v, n = Q(a, a + c), a + b + c + e
    assert v == cnd("a" * a + "b" * b + "c" * c + "e" * e, lambda s: s in "ab", lambda s: s in "ac")
    T = [table([("Сурагч", "Pupils")[k], ("Хөгжим тоглодог", "Play an instrument")[k], ("Тоглодоггүй", "Do not play")[k]], [[("Охин", "Girls")[k], N(a), N(b)], [("Хүү", "Boys")[k], N(c), N(e)]]) for k in (0, 1)]
    bad = f"\\frac{{{a}}}{{{a + b}}}"
    return P(f"Хөгжим тоглодог сурагчдаас нэгийг санамсаргүйгээр дуудав. Тэр охин байх магадлалыг {nm[0]} ${bad}$ гэж бичжээ. Алдааг засаж, зөв магадлалыг олоорой.{FR[0]}{T[0]}", f"One of the pupils who play an instrument is called at random. For the probability that this pupil is a girl, {nm[1]} wrote ${bad}$. Correct the mistake and find the right probability.{FR[1]}{T[1]}",
             m(v), ws((Q(a, a + b), "reversed", ("Энэ нь буруу хариуны утга хэвээрээ. Охидын аль хэсэг нь хөгжим тоглодгийг заана.", "This is still the value of the wrong answer. It says what part of the girls play.")), (Q(a, n), "old-total"), (Q(a + b, n), "no-condition"), (1 - v, "opposite")),
             (f"Нөхцөл нь хөгжим тоглодог байх тул мөрийг биш, баганыг үзнэ: ${a} + {c} = {a + c}$. Магадлал ${rat(v)}$.", f"The condition is playing an instrument, so take the column, not the row: ${a} + {c} = {a + c}$. The probability is ${rat(v)}$."),
             ("Сурагчийг хэний дундаас дуудсан бэ?", "From which group was the pupil called?"), [eq(f"Rational({a},{a}+{c})", v)])


@H.kind("find-the-mistake", 2, [(10, 3), (16, 2), (9, 2)])
def _(a, b):
    v = Q(5 * a + 2 * b, 7)
    assert v.q == 1 and v == 100 * cnd([y < (a if day < 5 else b) for day in range(7) for y in range(100)], lambda s: s, ANY)
    av = f"\\frac{{{a} + {b}}}{{2}} = {dec(Q(a + b, 2))}"
    return P(f"Автобус ажлын өдөр ${a}\\%$, амралтын өдөр ${b}\\%$ магадлалтай хоцорно. Долоо хоногт $5$ ажлын, $2$ амралтын өдөр бий. Долоо хоногийн санамсаргүй нэг өдөр автобус хоцрох магадлалыг Тэмүүлэн ${av}$ хувь гэж бодов. Алдааг засаж, зөв магадлалыг хувиар бичээрэй.", f"A bus is late with probability ${a}\\%$ on a working day and ${b}\\%$ on a weekend day. A week has $5$ working days and $2$ weekend days. For the probability that the bus is late on a random day of the week, Temuulen worked out ${av}$ percent. Correct the mistake and write the right probability in percent.",
             pc(v), ws((Q(a + b, 2), "unweighted", ("Энэ нь Тэмүүлэний хариу. Ажлын өдөр амралтын өдрөөс олон.", "That is Temuulen's answer. There are more working days than weekend days.")), (Q(2 * a + 5 * b, 7), "reversed", ("Өдрийн тоог сольж үржүүлжээ.", "The numbers of days were swapped.")), (a + b, "unweighted", ("Хоёр хувийг шууд нэмжээ.", "The two percentages were simply added.")), f=pc, top=100),
             (f"$\\frac{{5}}{{7}} \\cdot {a} + \\frac{{2}}{{7}} \\cdot {b} = \\frac{{{5 * a + 2 * b}}}{{7}} = {v}$, өөрөөр хэлбэл ${v}\\%$.", f"$\\frac{{5}}{{7}} \\cdot {a} + \\frac{{2}}{{7}} \\cdot {b} = \\frac{{{5 * a + 2 * b}}}{{7}} = {v}$, that is ${v}\\%$."),
             ("Санамсаргүй өдөр ажлын өдөр байх магадлал хэд вэ?", "What is the probability that a random day is a working day?"), [eq(f"Rational(5,7)*{a}+Rational(2,7)*{b}", v)])


@H.kind("find-the-mistake", 2, [(60, 5, 10, 3), (70, 10, 20, 2), (80, 5, 15, 4)])
def _(w, a, b, k):
    p1, q2 = Q(w * a, 10000), Q((100 - w) * b, 10000)
    s = p1 + q2
    right = p1 / s
    assert right == cnd([(x < w, y) for x in range(100) for y in range(100)], lambda t: t[0], lambda t: t[1] < (a if t[0] else b))
    L = [f"$P(M \\cap F) = {d(w)} \\cdot {d(a)} = {dec(p1)}$", f"$P(N \\cap F) = {d(100 - w)} \\cdot {d(b)} = {dec(q2)}$", f"$P(F) = {dec(p1)} + {dec(q2)} = {dec(s)}$", f"$P(M \\mid F) = {dec(p1)} : {dec(s)} = {rat(right)}$"]
    if k == 3:
        bad = Q(a + b, 200)
        L[2:] = [f"$P(F) = \\frac{{{d(a)} + {d(b)}}}{{2}} = {dec(bad)}$", f"$P(M \\mid F) = {dec(p1)} : {dec(bad)} = {rat(p1 / bad)}$"]
        why = (f"$P(F)$ нь дундаж биш, хоёр замын нийлбэр: ${dec(p1)} + {dec(q2)} = {dec(s)}$", f"$P(F)$ is not an average but the sum of the two paths: ${dec(p1)} + {dec(q2)} = {dec(s)}$")
    elif k == 2:
        q2 = Q((100 - w) * (100 - b), 10000)
        s = p1 + q2
        L[1:] = [f"$P(N \\cap F) = {d(100 - w)} \\cdot {d(100 - b)} = {dec(q2)}$", f"$P(F) = {dec(p1)} + {dec(q2)} = {dec(s)}$", f"$P(M \\mid F) = {dec(p1)} : {dec(s)} = {rat(p1 / s)}$"]
        why = (f"$N$ машины эд анги гэмтэлтэй байх магадлал ${d(b)}$, харин ${d(100 - b)}$ нь бүтэн байх магадлал", f"A part from machine $N$ is faulty with probability ${d(b)}$, while ${d(100 - b)}$ is the probability of a good one")
    else:
        L[3] = f"$P(M \\mid F) = {dec(p1)} : {d(w)} = {rat(p1 / Q(w, 100))}$"
        why = (f"$P(F) = {dec(s)}$ тоонд хуваах ёстой, харин $P(M) = {d(w)}$ тоонд хуваажээ", f"The division should be by $P(F) = {dec(s)}$, not by $P(M) = {d(w)}$")
    T = [table([("Мөр", "Line")[j], ("Бодолт", "Working")[j]], [[f"${i + 1}$", x] for i, x in enumerate(L)]) for j in (0, 1)]
    wrong = [(N(i), "other-value", ("Энэ мөр зөв.", "This line is right.") if i < k else ("Энэ мөрийн тоо өмнөх алдаанаас болж буруу гарсан. Анхны буруу мөрийг олно.", "The number in this line is wrong because of an earlier mistake. Find the first wrong line.")) for i in range(1, 5) if i != k]
    return P(f"$M$ машин эд ангийн ${w}\\%$-ийг, $N$ машин үлдсэнийг нь хийдэг. $M$ машины эд ангийн ${a}\\%$, $N$ машиных ${b}\\%$ нь гэмтэлтэй. $F$ нь санамсаргүйгээр авсан эд анги гэмтэлтэй байх үзэгдэл. Гэмтэлтэй эд ангийг $M$ машин хийсэн байх магадлалыг хүснэгтэд бодов. Анхны буруу мөрийн дугаарыг бичээрэй.{T[0]}", f"Machine $M$ makes ${w}\\%$ of the parts and machine $N$ makes the rest. ${a}\\%$ of the parts from $M$ and ${b}\\%$ of those from $N$ are faulty. $F$ is the event that a part taken at random is faulty. The table works out the probability that a faulty part was made by machine $M$. Write the number of the first wrong line.{T[1]}",
             N(k), wrong, (f"${k}$ дугаар мөр буруу. {why[0]}. Зөв хариу ${rat(right)}$.", f"Line ${k}$ is wrong. {why[1]}. The right answer is ${rat(right)}$."),
             ("Мөр бүрийг өөрөө бодож, эхнийхээс нь эхлэн тулгаарай.", "Work out each line yourself and compare, starting from the first."), [eq(f"Rational({w * a},{w * a}+{(100 - w) * b})", right)])


@H.kind("find-the-mistake", 3, [(25, 40, 19), (20, 70, 22), (30, 60, 32)])
def _(r, a, t):
    j = Q(r * a, 10000)
    v = (Q(t, 100) - j) / Q(100 - r, 100)
    n0 = int(100 * v)  # of 100 days without snow
    assert v == Q(n0, 100) and Q(t, 100) == cnd([y < (a if x < r else n0) for x in range(100) for y in range(100)], lambda s: s, ANY)
    return P(f"Өдрүүдийн ${r}\\%$-д цас ордог. Цастай өдөр Анугийн автобус ${d(a)}$ магадлалтай хоцорно. Эндээс Ану цасгүй өдөр хоцрох магадлалыг $1 - {d(a)} = {d(100 - a)}$ гэж дүгнэжээ. Энэ буруу. Бүх өдрийн ${t}\\%$-д автобус хоцордог бол цасгүй өдөр хоцрох магадлалыг олоорой.{DC[0]}", f"It snows on ${r}\\%$ of days. On a snowy day Anu's bus is late with probability ${d(a)}$. From this Anu concludes that on a day without snow it is late with probability $1 - {d(a)} = {d(100 - a)}$. This is wrong. The bus is late on ${t}\\%$ of all days. Find the probability that it is late on a day without snow.{DC[1]}",
             D_(v), ws((Q(100 - a, 100), "opposite", ("Энэ нь цастай өдөр хоцрохгүй байх магадлал.", "That is the probability of being on time on a snowy day.")), (Q(t, 100) - j, "path-only", (f"Энэ нь цасгүй бөгөөд автобус хоцрох магадлал. Үүнийг ${d(100 - r)}$ тоонд хуваана.", f"That is the probability of no snow together with a late bus. Divide it by ${d(100 - r)}$.")), (Q(t, 100), "no-condition", ("Энэ нь бүх өдрийн хоцрох магадлал.", "That is the probability for all days.")), f=D_),
             (f"Цастай бөгөөд хоцрох: ${d(r)} \\cdot {d(a)} = {dec(j)}$. Цасгүй бөгөөд хоцрох: ${d(t)} - {dec(j)} = {dec(Q(t, 100) - j)}$. Иймд ${dec(Q(t, 100) - j)} : {d(100 - r)} = {dec(v)}$.", f"Snow and late: ${d(r)} \\cdot {d(a)} = {dec(j)}$. No snow and late: ${d(t)} - {dec(j)} = {dec(Q(t, 100) - j)}$. So ${dec(Q(t, 100) - j)} : {d(100 - r)} = {dec(v)}$."),
             ("Автобус хоцрох өдрүүдийг цастай, цасгүй гэж хоёр хуваагаарай.", "Split the late days into snowy ones and the others."), [eq(f"Rational({r},100)*Rational({a},100)+(1-Rational({r},100))*{_s(v)}", Q(t, 100))])


@H.kind("find-the-mistake", 3, [(3, 2, ("Номин", "Nomin")), (4, 2, ("Бат", "Bat")), (3, 3, ("Сараа", "Saraa"))])
def _(r, w, nm):
    n = r + w
    v = cnd(permutations(range(n), 2), lambda s: s[0] < r and s[1] < r, lambda s: s[0] < r or s[1] < r)
    assert v == Q(comb(r, 2), comb(n, 2) - comb(w, 2))
    said, z = Q(r - 1, n - 1), comb(w, 2)
    return P(f"Уутанд ${r}$ улаан, ${w}$ цагаан бөмбөлөг бий. Хоёр бөмбөлөг зэрэг авав. Хоёуланг нь харсан хүнээс «Дор хаяж нэг нь улаан уу?» гэж асуухад үнэнээр нь «тийм» гэв. {nm[0]}: «Нэг нь улаан тул нөгөө нь ч улаан байх магадлал ${rat(said)}$». Энэ буруу. Дор хаяж нэг нь улаан гэдгийг мэдсэн үед хоёулаа улаан байх магадлалыг олоорой.{FR[0]}", f"A bag holds ${r}$ red and ${w}$ white marbles. Two marbles are taken at the same time. Someone who has seen both is asked “Is at least one of them red?” and truthfully answers “yes”. {nm[1]} says: “One is red, so the other is red too with probability ${rat(said)}$.” This is wrong. Find the probability that both are red when you know that at least one is red.{FR[1]}",
             m(v), ws((said, "unweighted", ("Энэ нь хоёр бөмбөлгийн санамсаргүй нэгийг нь харахад улаан байсан үед л зөв.", "That is right only if you look at one of the two at random and see that it is red.")), (Q(comb(r, 2), comb(n, 2)), "old-total", ("Дор хаяж нэг нь улаан байх магадлалд хуваагаагүй байна.", "This was not divided by the probability of at least one red.")), (Q(r, n), "no-condition", ("Энэ нь нэг бөмбөлөг авахад улаан гарах магадлал.", "That is the probability that a single marble is red."))),
             (f"Нийт ${comb(n, 2)}$ хосоос ${z}$ хосод улаан байхгүй тул ${comb(n, 2)} - {z} = {comb(n, 2) - z}$ хос үлдэнэ. Тэдний ${comb(r, 2)}$ нь хоёулаа улаан: ${rat(v)}$.", f"There are ${comb(n, 2)}$ pairs in all, and ${z}$ with no red marble, so ${comb(n, 2)} - {z} = {comb(n, 2) - z}$ are left. In ${comb(r, 2)}$ of them both are red: ${rat(v)}$."),
             ("Нөхцөл бүх хосоос аль хосыг хасах вэ?", "Which pairs does the condition rule out?"), [eq(f"binomial({r},2)/(binomial({n},2)-binomial({w},2))", v)])


@H.kind("find-the-mistake", 3, [(3, True), (4, True), (3, False)])
def _(n, know):
    # boxes 0..n-1; Dorj points to box 0; one other box is opened and is empty
    sp_ = []
    for z in range(n):
        can = [j for j in range(1, n) if j != z] if know else list(range(1, n))
        sp_ += [(Fr(1, n * len(can)), (z, j)) for j in can]
    v = cnd(sp_, lambda s: s[0] == n - 1, lambda s: s[1] == 1 and s[0] != 1)
    op = ("Шагнал хаана байгааг мэддэг хөтлөгч үлдсэн хайрцгуудаас хоосон нэгийг заавал нээх дүрэмтэй. Тэр нэг хоосон хайрцаг нээв", "The host knows where the prize is, and by the rules he must always open an empty one of the other boxes. He opens an empty box") if know else ("Шагнал хаана байгааг мэдэхгүй хүн үлдсэн хоёр хайрцгийн нэгийг санамсаргүйгээр нээхэд хоосон байв", "Someone who does not know where the prize is opens one of the other two boxes at random, and it is empty")
    ask = ("нөгөө битүү хайрцагт шилжвэл", "to the other closed box") if n == 3 else ("үлдсэн хоёр битүү хайрцгийн аль нэгэнд санамсаргүйгээр шилжвэл", "to one of the other two closed boxes at random")
    i = (4 if n == 4 else 3, know)
    said, ans, why, wr, ck = {
        (3, True): (Q(1, 2), Q(2, 3), ("Заасан хайрцагт шагнал байх магадлал $\\frac{1}{3}$ хэвээр. Хөтлөгч хоосон хайрцгийг мэдэж нээсэн тул нөгөө хайрцагт $\\frac{2}{3}$ ногдоно.", "The box Dorj pointed to still has the prize with probability $\\frac{1}{3}$. The host opened an empty box on purpose, so the other box has $\\frac{2}{3}$."),
                    [(Q(1, 2), ("Хоёр битүү хайрцаг ижил боломжтой биш. Хөтлөгч хоосон хайрцгийг мэдэж нээсэн.", "The two closed boxes are not equally likely. The host knew which box was empty.")), (Q(1, 3), ("Энэ нь хайрцгаа солихгүй бол хожих магадлал.", "That is the probability of winning without moving.")), (Q(1, 6), ("Хожих хоёр боломжийг хоёуланг нь тооцоогүй байна.", "Not both ways of winning were counted."))], "1-Rational(1,3)"),
        (4, True): (Q(1, 3), Q(3, 8), ("Заасан хайрцагт шагнал байх магадлал $\\frac{1}{4}$ хэвээр. Үлдсэн $\\frac{3}{4}$ хоёр битүү хайрцагт тэнцүү хуваагдана: $\\frac{3}{8}$.", "The box Dorj pointed to still has the prize with probability $\\frac{1}{4}$. The other $\\frac{3}{4}$ is shared equally by the two closed boxes: $\\frac{3}{8}$."),
                    [(Q(1, 3), ("Гурван битүү хайрцаг ижил боломжтой биш. Хөтлөгч хоосон хайрцгийг мэдэж нээсэн.", "The three closed boxes are not equally likely. The host knew which box was empty.")), (Q(1, 4), ("Энэ нь хайрцгаа солихгүй бол хожих магадлал.", "That is the probability of winning without moving.")), (Q(3, 4), ("Энэ магадлал хоёр битүү хайрцагт хуваагдана.", "This probability is shared by two closed boxes."))], "(1-Rational(1,4))/2"),
        (3, False): (Q(2, 3), Q(1, 2), ("Нээсэн хайрцаг хоосон гарах магадлал $\\frac{2}{3}$. Хоосон гарч, шагнал нөгөө битүү хайрцагт байх магадлал $\\frac{1}{3}$. $\\frac{1}{3} : \\frac{2}{3} = \\frac{1}{2}$.", "The opened box is empty with probability $\\frac{2}{3}$. It is empty and the prize is in the other closed box with probability $\\frac{1}{3}$. $\\frac{1}{3} : \\frac{2}{3} = \\frac{1}{2}$."),
                     [(Q(2, 3), ("Энэ нь хоосон хайрцгийг мэдэж нээсэн үед л зөв.", "That is right only if an empty box is opened on purpose.")), (Q(1, 3), ("Энэ нь хайрцаг нээхээс өмнөх магадлал.", "That is the probability before a box was opened.")), (Q(1, 6), ("Нээсэн хайрцаг хоосон байх магадлалд хуваагаагүй байна.", "The result was not divided by the probability that the opened box is empty."))], "Rational(1,3)*1/(Rational(1,3)+Rational(1,3))")}[i]
    assert v == ans
    return P(f"${n}$ битүү хайрцгийн нэгэнд шагнал бий. Дорж нэг хайрцгийг заав. {op[0]}. Дорж одоо {ask[0]} хожих магадлал нь ${rat(said)}$ гэж бодов. Энэ буруу. Зөв магадлал хэд вэ?{FR[0]}", f"One of ${n}$ closed boxes holds a prize. Dorj points to one box. {op[1]}. Dorj thinks that if he now moves {ask[1]}, he wins with probability ${rat(said)}$. This is wrong. What is the right probability?{FR[1]}",
             m(v), [(m(x), "unweighted", t) for x, t in wr], why, ("Хайрцаг нээсэн хүн шагнал хаана байгааг мэдэж байсан уу?", "Did the person who opened the box know where the prize was?"), [eq(ck, v)])


# ---------------------------------------------------------------- H
J = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Юу мэдэгдсэнийг эхлээд бичиж, схем эсвэл хүснэгт зохионо.", "Write down first what is known, then make a tree or a table."),
         ("Нөхцөлт магадлал, хараат бус байдал, бүтэн магадлалыг нэг бодлогод хослуулах.", "Combine conditional probability, independence and total probability in one problem."),
         ("Мэдэгдсэн үзэгдэлд хүргэх бүх замыг олж, асуусан замыг нийлбэрт нь хуваана.", "Find every path that leads to the known event and divide the wanted path by their sum."))


@J.kind("multi-step", 2, [(5, 4), (6, 3), (4, 6)])
def _(g, b):
    x, y, n = comb(g, 2), comb(b, 2), g + b
    v = Q(x, x + y)
    assert v == cnd(permutations("g" * g + "b" * b, 2), lambda s: s == ("g", "g"), lambda s: s[0] == s[1])
    return P(f"${g}$ охин, ${b}$ хүүгээс хоёр жижүүрийг сугалаагаар тодруулав. Хоёр жижүүр ижил хүйстэй болсныг мэдэв. Хоёулаа охин байх магадлал хэд вэ?{FR[0]}", f"Two pupils on duty are drawn by lot from ${g}$ girls and ${b}$ boys. You learn that the two are of the same sex. What is the probability that both are girls?{FR[1]}",
             m(v), ws((Q(x, comb(n, 2)), "old-total"), (Q(g, n), "no-condition", ("Энэ нь нэг жижүүр охин байх магадлал.", "That is the probability that one pupil is a girl.")), (Q(x + y, comb(n, 2)), "condition-only"), (1 - v, "opposite", ("Энэ нь хоёулаа хүү байх магадлал.", "That is the probability that both are boys."))),
             (f"Хоёр охины хос ${x}$, хоёр хүүгийн хос ${y}$. Нөхцөлд ${x} + {y} = {x + y}$ хос тохирно: ${rat(v)}$.", f"There are ${x}$ pairs of girls and ${y}$ pairs of boys. The condition leaves ${x} + {y} = {x + y}$ pairs: ${rat(v)}$."),
             ("Ижил хүйстэй хэдэн хос бүрдэх вэ?", "How many pairs of the same sex are there?"), [eq(f"binomial({g},2)/(binomial({g},2)+binomial({b},2))", v)])


@J.kind("figure", 2, [(6, 12, 8), (10, 6, 15), (8, 9, 12)])
def _(a, b, o):
    x = Q(a * b, o)
    assert [y for y in range(1, 500) if Q(y, a + b + o + y) == Q(a + y, a + b + o + y) * Q(b + y, a + b + o + y)] == [x]
    i = lambda v: v if Q(v).q == 1 and v > 0 else None
    opp = ("Эсрэг талын хэсгүүдийг үржүүлнэ. $x$ ба дугуйнуудын гаднах тоо нэг үржвэрт орно.", "Multiply opposite parts: $x$ and the number outside the circles belong to the same product.")
    return P("Венн диаграммд $A$, $B$ бүлгийн сурагчдын тоог бичжээ. Санамсаргүйгээр дуудсан сурагч $A$ бүлэгт байх, $B$ бүлэгт байх хоёр үзэгдэл хараат бус. $x$-ийг олоорой.", "The Venn diagram shows numbers of pupils in groups $A$ and $B$. For a pupil called at random, being in $A$ and being in $B$ are independent events. Find $x$.",
             N(x), ws((i(Q(b * o, a)), "reversed", opp), (i(Q(a * o, b)), "reversed", opp), (i(a + b - o), "assumed-independent", ("Хараат бус байдлыг нийлбэрээр биш, үржвэрээр шалгана.", "Independence is tested with products, not with sums.")), (o, "other-value", ("Энэ нь аль ч бүлэгт байхгүй сурагчдын тоо.", "That is the number of pupils in neither group.")), (a + x, "other-value", ("Энэ нь $A$ бүлгийн бүх сурагчийн тоо.", "That is the number of all the pupils in group $A$.")), f=N, top=None),
             (f"$A$ бүлгийн дотор ба гадна $B$-ийн эзлэх хэсэг тэнцүү: $\\frac{{x}}{{{a} + x}} = \\frac{{{b}}}{{{b} + {o}}}$. Эндээс ${o}x = {a} \\cdot {b}$, $x = {x}$.", f"$B$ must have the same share inside $A$ and outside $A$: $\\frac{{x}}{{{a} + x}} = \\frac{{{b}}}{{{b} + {o}}}$. So ${o}x = {a} \\cdot {b}$, $x = {x}$."),
             ("$A$ бүлэгт байгаа, байхгүй сурагчдын дунд $B$-ийн эзлэх хэсэг ижил байх ёстой.", "$B$ must have the same share among the pupils in $A$ and among those not in $A$."), [eq(f"Rational({x},{a}+{x})", Q(b, b + o))], fig=venn(a, "x", b, o))


@J.kind("figure", 3, [(9, 5), (7, 4), (10, 7)])
def _(n, k):
    v = Q(1, k - 1)
    pos = [(i, j) for j in range(1, n + 1) for i in range(1, j)]  # places of the two red marbles
    assert v == cnd(pos, lambda s: s[0] == 1, lambda s: s[1] == k)
    return P(f"Уутанд $2$ улаан, ${n - 2}$ цагаан бөмбөлөг байв. Бөмбөлгүүдийг буцааж тавихгүйгээр нэг нэгээр нь сугалахад хоёр дахь улаан нь яг ${k}$ дахь удаад гарчээ. Зурагт эхний ${k}$ сугалалтыг үзүүлэв. $R$ нь улаан. Хамгийн эхний бөмбөлөг улаан байсан байх магадлал хэд вэ?{FR[0]}", f"A bag held $2$ red and ${n - 2}$ white marbles. They were drawn one by one and not put back, and the second red one came out exactly on draw number ${k}$. The figure shows the first ${k}$ draws, and $R$ means red. What is the probability that the very first marble was red?{FR[1]}",
             m(v), ws((Q(2, n), "no-condition"), (Q(1, k), "old-total", ("$R$ гэсэн байранд хоёр дахь улаан аль хэдийн байгаа.", "The place marked $R$ is already taken by the second red marble.")), (Q(1, n - 1), "old-total", (f"Эхний улаан нь ${k}$ дахь удаагаас өмнө гарсан нь мэдэгдэж байна.", f"You know that the first red marble came out before draw number ${k}$.")), (1 - v, "opposite")),
             (f"Хоёр дахь улаан ${k}$ дахь байранд байгаа. Нөгөө улаан өмнөх ${k} - 1 = {k - 1}$ байрны алинд ч байх нь ижил боломжтой: ${rat(v)}$.", f"The second red marble is in place ${k}$. The other one is equally likely to be in any of the ${k} - 1 = {k - 1}$ places before it: ${rat(v)}$."),
             ("Нөгөө улаан бөмбөлөг ямар байруудад байж болох вэ?", "In which places can the other red marble be?"), [eq(f"(1/binomial({n},2))/(({k}-1)/binomial({n},2))", v)], fig=slots(["?"] + [""] * (k - 2) + ["R"]))


def maze(net):
    """A tube maze: S at the top, junctions X, Y, (Z) below it, exits A, B, C, ... at the bottom."""
    mids, ends = list(net), sorted({e for v in net.values() for e in v})
    pts = {"S": (0, 6)}
    pts |= {k: (5 * (i - (len(mids) - 1) / 2), 3.2) for i, k in enumerate(mids)}
    pts |= {e: (4 * (i - (len(ends) - 1) / 2), 0) for i, e in enumerate(ends)}
    return geo_fig(pts, [seg("S", k) for k in mids] + [seg(k, e) for k, v in net.items() for e in v], show=list(pts), height=200)


@J.kind("figure", 3, [(dict(X="AB", Y="BCD"), "B", "Y"), (dict(X="AB", Y="B", Z="BC"), "B", "X"), (dict(X="A", Y="ABC", Z="C"), "C", "Z")])
def _(net, e, j):
    n = len(net)
    v = cnd([(Fr(1, n * len(o)), (k, x)) for k, o in net.items() for x in o], lambda s: s[0] == j, lambda s: s[1] == e)
    ways = [k for k, x in net.items() if e in x]
    each = {k: Q(1, n * len(net[k])) for k in ways}
    tot = sum(each.values())
    sm = " + ".join(f"\\frac{{1}}{{{n}}} \\cdot {rat(Q(1, len(net[k])))}" if len(net[k]) > 1 else f"\\frac{{1}}{{{n}}}" for k in ways)
    return P(f"Бөмбөлөг $S$ цэгээс доош өнхөрнө. Салаа бүрд доош явах замуудын алинаар нь ч явах нь ижил магадлалтай. Бөмбөлөг ${e}$ гарцаар гарчээ. ${j}$ цэгээр дайрсан байх магадлал хэд вэ?{FR[0]}", f"A ball rolls down from point $S$. At every fork it takes each of the ways down with the same probability. The ball came out at exit ${e}$. What is the probability that it passed through ${j}$?{FR[1]}",
             m(v), ws((each[j], "path-only"), (Q(1, len(ways)), "unweighted", (f"${e}$ гарцад хүрэх замууд ижил магадлалтай биш.", f"The ways to exit ${e}$ are not equally likely.")), (tot, "condition-only", (f"Энэ нь ${e}$ гарцад хүрэх бүтэн магадлал.", f"That is the total probability of reaching exit ${e}$.")), (1 - v, "opposite")),
             (f"${e}$ гарцад хүрэх магадлал ${sm} = {rat(tot)}$. Үүнээс ${j}$ цэгээр дайрсан нь ${rat(each[j])}$. Иймд ${rat(each[j])} : {rat(tot)} = {rat(v)}$.", f"The probability of reaching ${e}$ is ${sm} = {rat(tot)}$. The way through ${j}$ has ${rat(each[j])}$. So ${rat(each[j])} : {rat(tot)} = {rat(v)}$."),
             (f"${e}$ гарцад хүрэх зам бүрийн магадлалыг олоорой.", f"Find the probability of each way to exit ${e}$."), [eq(f"{_s(each[j])}/({'+'.join(_s(x) for x in each.values())})", v)], fig=maze(net))


@J.kind("multi-step", 3, [(60, 40), (80, 60), (50, 40, 20)])
def _(*p):
    ps = [Q(x, 100) for x in p]
    k = len(ps)
    sp_ = []
    for s in product((1, 0), repeat=k):
        w = Fr(1)
        for h, x in zip(s, ps):
            w *= fr(x) if h else 1 - fr(x)
        sp_.append((w, s))
    on = [Q(1)] * k
    for i in range(k):
        for j, x in enumerate(ps):
            on[i] *= x if j == i else 1 - x
    tot = sum(on)
    v = on[0] / tot
    assert v == cnd(sp_, lambda s: s[0] == 1, lambda s: sum(s) == 1)
    nm = [("Бат, Дорж хоёр", "Bat and Dorj"), ("Бат, Дорж, Ану гурав", "Bat, Dorj and Anu")][k - 2]
    nums = ", ".join(f"${d(x)}$" for x in p)
    one = " \\cdot ".join(d(x) if j == 0 else d(100 - x) for j, x in enumerate(p)) + f" = {dec(on[0])}"
    sm = " + ".join(dec(x) for x in on)
    return P(f"{nm[0]} байг нэг нэг удаа харвав. Онох магадлал нь дарааллаараа {nums}, харвалтууд хараат бус. Байд яг нэг сум оносон байв. Энэ нь Батын сум байх магадлал хэд вэ?{FR[0]}", f"{nm[1]} each shot one arrow at a target. The probabilities of a hit are, in this order, {nums}, and the shots are independent. Exactly one arrow hit the target. What is the probability that it was Bat's?{FR[1]}",
             m(v), ws((ps[0], "no-condition", ("Энэ нь ямар ч мэдээлэлгүй үед Бат онох магадлал.", "That is the probability that Bat hits when nothing else is known.")), (on[0], "path-only", ("Энэ нь зөвхөн Бат онох магадлал. Яг нэг сум онох магадлалд хуваана.", "That is the probability that only Bat hits. Divide it by the probability of exactly one hit.")), (ps[0] / sum(ps), "unweighted", ("Бусад нь алдсан байх магадлалыг тооцоогүй байна.", "The probability that the others missed was not used.")), (1 - v, "opposite")),
             (f"Зөвхөн Бат онох: ${one}$. Яг нэг сум онох: ${sm} = {dec(tot)}$. Иймд ${dec(on[0])} : {dec(tot)} = {rat(v)}$.", f"Only Bat hits: ${one}$. Exactly one arrow hits: ${sm} = {dec(tot)}$. So ${dec(on[0])} : {dec(tot)} = {rat(v)}$."),
             ("Яг нэг сум онох тохиолдол бүрийг тусад нь бичээрэй.", "Write out each case with exactly one hit."), [eq(f"{_s(on[0])}/({'+'.join(_s(x) for x in on)})", v)])


@J.kind("figure", 3, [(20,), (30,), (40,)])
def _(x):
    a = Q(x, 100)
    t = a * 2 * a + (1 - a) * a
    assert [i for i in range(51) if Q(i, 100) ** 2 + Q(i, 100) == t] == [x]
    fig = tree([("x", "A", [("2x", "B"), (None, "B̄")]), (None, "Ā", [("x", "B"), (None, "B̄")])])
    return P(f"Модны схемд $A$, $B$ үзэгдэл ба тэдгээрийн эсрэг $\\bar{{A}}$, $\\bar{{B}}$ үзэгдлийг үзүүлэв. $P(B) = {dec(t)}$. $x$-ийг олоорой.{DC[0]}", f"The tree shows the events $A$ and $B$ and their opposites $\\bar{{A}}$ and $\\bar{{B}}$. $P(B) = {dec(t)}$. Find $x$.{DC[1]}",
             D_(a), ws((1 - a, "opposite", ("Энэ нь $A$ болохгүй байх магадлал.", "That is the probability that $A$ does not happen.")), (2 * a, "other-value", ("Энэ нь $P(B \\mid A)$.", "That is $P(B \\mid A)$.")), (2 * a * a, "path-missing", ("Энэ нь зөвхөн $A$ үзэгдлээр дамжих замын магадлал.", "That is the probability of the path through $A$ only.")), f=D_),
             (f"$P(B) = x \\cdot 2x + (1 - x) \\cdot x = x^2 + x$. $x^2 + x = {dec(t)}$ тэгшитгэлийн эерэг шийд $x = {dec(a)}$.", f"$P(B) = x \\cdot 2x + (1 - x) \\cdot x = x^2 + x$. The positive solution of $x^2 + x = {dec(t)}$ is $x = {dec(a)}$."),
             ("$B$-д хүрэх хоёр зам бий. $\\bar{A}$ руу очих салбарын магадлалыг $x$-ээр бичээрэй.", "There are two paths to $B$. Write the probability of the branch to $\\bar{A}$ in terms of $x$."), [eq(f"{_s(a)}*2*{_s(a)}+(1-{_s(a)})*{_s(a)}", t)], fig=fig)


# ---------------------------------------------------------------- Challenge
K = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү бодлого. Хэд хэдэн алхам шаардана.", "Hard problems that need several steps."),
         ("Нөхцөлт магадлалын санааг шинэ нөхцөл байдалд өөрөө олж хэрэглэх.", "Find and use the ideas of conditional probability in a new situation."),
         ("Боломжит шалтгаан бүрийн магадлалыг тухайн шалтгаанаас үр дагавар гарах магадлалаар үржүүлж жишнэ.", "For each possible cause, multiply its probability by the probability that it gives the effect, then compare."))


@K.kind("multi-step", 4, [((Q(1, 2), Q(1, 3), Q(1, 6)), 3, 2), ((Q(1, 4), Q(1, 4), Q(1, 2)), 2, 3), ((Q(2, 5), Q(1, 5), Q(2, 5)), 3, 2)])
def _(p, o, t):
    sp_ = []
    for z in (1, 2, 3):
        can = [j for j in (2, 3) if j != z]
        sp_ += [(fr(p[z - 1]) / len(can), (z, j)) for j in can]
    v = cnd(sp_, lambda s: s[0] == t, lambda s: s[1] == o)
    a, b = p[t - 1], p[0] / 2
    assert sum(p) == 1 and v == a / (a + b)
    T = [table([("Хайрцаг", "Box")[k], "$1$", "$2$", "$3$"], [[("Шагналтай байх магадлал", "Probability of the prize")[k], *map(m, p)]]) for k in (0, 1)]
    return P(f"Гурван хайрцгийн нэгэнд шагнал бий. Та $1$ дугаартай хайрцгийг заав. Шагнал хаана байгааг мэддэг хөтлөгч үлдсэн хоёроос хоосон нэгийг заавал нээнэ. Хоёулаа хоосон бол алийг нь ч ижил магадлалтай нээнэ. Тэр ${o}$ дугаартайг нээв. Шагнал ${t}$ дугаартай хайрцагт байх магадлал хэд вэ?{FR[0]}{T[0]}", f"One of three boxes holds a prize. You point to box $1$. The host knows where the prize is and always opens an empty one of the other two boxes. If both are empty, he opens either of them with the same probability. He opens box ${o}$. What is the probability that the prize is in box ${t}$?{FR[1]}{T[1]}",
             m(v), ws((a / (a + p[0]), "unweighted", ("Хөтлөгч яагаад яг энэ хайрцгийг нээснийг тооцоогүй байна.", "This does not use the reason why the host opened that box.")), (a, "no-condition"), (1 - v, "opposite", ("Энэ нь шагнал $1$ дугаартай хайрцагт байх магадлал.", "That is the probability that the prize is in box $1$.")), (Q(2, 3), "unweighted", ("Гурван хайрцаг анхнаасаа ижил боломжтой биш байсан.", "The three boxes were not equally likely at the start."))),
             (f"Шагнал ${t}$ дугаартайд бол хөтлөгч ${o}$ дугаартайг заавал нээнэ: ${rat(a)}$. $1$ дугаартайд бол хагас магадлалтай нээнэ: ${rat(p[0])} \\cdot \\frac{{1}}{{2}} = {rat(b)}$. Иймд ${rat(a)} : ({rat(a)} + {rat(b)}) = {rat(v)}$.", f"If the prize is in box ${t}$, the host must open box ${o}$: ${rat(a)}$. If it is in box $1$, he opens it half of the time: ${rat(p[0])} \\cdot \\frac{{1}}{{2}} = {rat(b)}$. So ${rat(a)} : ({rat(a)} + {rat(b)}) = {rat(v)}$."),
             ("Шагнал хайрцаг бүрд байх тохиолдолд хөтлөгч яг энэ хайрцгийг нээх магадлал хэд вэ?", "For each place of the prize, how likely is the host to open that very box?"), [eq(f"{_s(a)}/({_s(a)}+{_s(p[0])}/2)", v)])


@K.kind("multi-step", 4, [((3, 4), (2, 3)), ((4, 5), (3, 4)), ((5, 6), (3, 5))])
def _(s, t):
    p, q = Q(*s), Q(*t)
    yes, no = Q(1, 6) * p * (1 - q), Q(5, 6) * (1 - p) * q
    v = yes / (yes + no)
    sp_ = [(Fr(1, 6) * (fr(p) if a else 1 - fr(p)) * (fr(q) if b else 1 - fr(q)), (z, a, b)) for z in range(1, 7) for a in (1, 0) for b in (1, 0)]
    says = lambda z, h: (z == 6) == bool(h)  # "yes": a six and he tells the truth, or no six and he lies
    assert v == cnd(sp_, lambda x: x[0] == 6, lambda x: says(x[0], x[1]) and not says(x[0], x[2]))
    one = Q(1, 6) * p / (Q(1, 6) * p + Q(5, 6) * (1 - p))
    flat = p * (1 - q) / (p * (1 - q) + (1 - p) * q)
    return P(f"Шоо шидсэн үр дүнг зөвхөн Бат, Дорж хоёр харав. Бат ${rat(p)}$, Дорж ${rat(q)}$ магадлалтай үнэн хэлдэг бөгөөд бие биеэсээ хараат бус хариулна. «$6$ буусан уу?» гэхэд Бат «тийм», Дорж «үгүй» гэв. $6$ буусан байх магадлал хэд вэ?{FR[0]}", f"A die is rolled, and only Bat and Dorj see the result. Bat tells the truth with probability ${rat(p)}$ and Dorj with probability ${rat(q)}$, and they answer independently. Asked “Was it a $6$?”, Bat says “yes” and Dorj says “no”. What is the probability that it was a $6$?{FR[1]}",
             m(v), ws((one, "path-missing", ("Зөвхөн Батын хариултыг ашиглажээ.", "Only Bat's answer was used.")), (Q(1, 6), "no-condition", ("Энэ нь хариултуудыг сонсохоос өмнөх магадлал.", "That is the probability before the answers.")), (flat, "unweighted", ("$6$ буух, буухгүй байх хоёрыг ижил боломжтой гэж үзжээ.", "A $6$ and no $6$ were treated as equally likely.")), (1 - v, "opposite")),
             (f"$6$ буусан бол Бат үнэн, Дорж худал хэлсэн: $\\frac{{1}}{{6}} \\cdot {rat(p)} \\cdot {rat(1 - q)} = {rat(yes)}$. Буугаагүй бол эсрэгээрээ: $\\frac{{5}}{{6}} \\cdot {rat(1 - p)} \\cdot {rat(q)} = {rat(no)}$. Иймд ${rat(yes)} : ({rat(yes)} + {rat(no)}) = {rat(v)}$.", f"If it was a $6$, Bat told the truth and Dorj lied: $\\frac{{1}}{{6}} \\cdot {rat(p)} \\cdot {rat(1 - q)} = {rat(yes)}$. If not, it was the other way round: $\\frac{{5}}{{6}} \\cdot {rat(1 - p)} \\cdot {rat(q)} = {rat(no)}$. So ${rat(yes)} : ({rat(yes)} + {rat(no)}) = {rat(v)}$."),
             ("$6$ буусан, буугаагүй гэсэн хоёр тохиолдлыг авч үзээрэй. Тус бүрд хэн үнэн хэлсэн бэ?", "Take two cases: a $6$ or not. Who told the truth in each?"), [eq(f"(Rational(1,6)*{_s(p)}*(1-{_s(q)}))/(Rational(1,6)*{_s(p)}*(1-{_s(q)})+Rational(5,6)*(1-{_s(p)})*{_s(q)})", v)])


@K.kind("multi-step", 4, [(4,), (5,), (6,)])
def _(n):
    w = [r * (r - 1) for r in range(n + 1)]
    v = Q(w[n], sum(w))
    assert v == cnd([(r, i < r and j < r) for r in range(n + 1) for i, j in permutations(range(n), 2)], lambda s: s[0] == n, lambda s: s[1])
    s = " + ".join(str(x) for x in w[2:])
    return P(f"Уутанд ${n}$ бөмбөлөг бий. Улаан бөмбөлгийн тоо $0$-ээс ${n}$ хүртэлх аль ч бүхэл тоо байх нь ижил боломжтой. Хоёр бөмбөлгийг буцааж тавихгүйгээр сугалахад хоёулаа улаан гарав. Анх уутан дахь бүх бөмбөлөг улаан байсан байх магадлал хэд вэ?{FR[0]}", f"A bag holds ${n}$ marbles. The number of red ones is equally likely to be any whole number from $0$ to ${n}$. Two marbles are drawn and not put back, and both are red. What is the probability that all the marbles in the bag were red at first?{FR[1]}",
             m(v), ws((Q(1, n + 1), "no-condition", ("Энэ нь сугалахаас өмнөх магадлал.", "That is the probability before the draws.")), (Q(1, n - 1), "unweighted", ("Боломжгүй тохиолдлыг хассан боловч үлдсэнийг ижил магадлалтай гэж үзжээ.", "The impossible cases were removed, but the rest are no longer equally likely.")), (Q(2, n + 1), "path-missing", ("Энэ нь зөвхөн нэг бөмбөлөг сугалж, улаан гарсан үеийн хариу.", "That is the answer after a single draw that gives red."))),
             (f"Улаан нь $r$ бол хоёр улаан гарах магадлал $\\frac{{r(r - 1)}}{{{n} \\cdot {n - 1}}}$. $r$ нь $2$-оос ${n}$ хүртэл байхад хүртвэрүүдийн нийлбэр ${s} = {sum(w)}$. $r = {n}$ үед хүртвэр ${w[n]}$. Магадлал ${rat(v)}$.", f"With $r$ red marbles the probability of two reds is $\\frac{{r(r - 1)}}{{{n} \\cdot {n - 1}}}$. For $r$ from $2$ to ${n}$ the numerators add up to ${s} = {sum(w)}$. For $r = {n}$ the numerator is ${w[n]}$. The probability is ${rat(v)}$."),
             ("Улаан бөмбөлгийн тоо бүрд хоёр улаан гарах магадлалыг бичээд жишээрэй.", "For each number of red marbles, write the probability of drawing two reds."), [eq(f"Rational({n}*{n - 1}, {'+'.join(f'{r}*{r - 1}' for r in range(2, n + 1))})", v)])


@K.kind("figure", 4, [(2, 3), (3, 4), (1, 2)])
def _(a, b):
    p = Q(a, b)
    q = 1 - p
    v = p * p / (1 - p * q)
    st = [0.0, 1.0, 0.0, 0.0]
    for _i in range(400):  # follow the frog jump by jump
        st = [st[0] + float(q) * st[1], float(q) * st[2], float(p) * st[1], st[3] + float(p) * st[2]]
    assert abs(st[3] - float(v)) < 1e-9
    return P(f"Мэлхий $M$ цэгт, тоон шулууны $1$ дээр байна. Үсрэлт бүрд ${rat(p)}$ магадлалтай баруун тийш, ${rat(q)}$ магадлалтай зүүн тийш нэг нэгж явна. Үсрэлтүүд хараат бус. $0$ эсвэл $3$ дээр очмогц зогсоно. $3$ дээр зогсох магадлал хэд вэ?{FR[0]}", f"A frog sits at point $M$, at $1$ on the number line. With each jump it moves one unit, to the right with probability ${rat(p)}$ and to the left with probability ${rat(q)}$. The jumps are independent. It stops as soon as it reaches $0$ or $3$. What is the probability that it stops at $3$?{FR[1]}",
             m(v), ws((p * p, "path-missing", ("Энэ нь дараалан хоёр удаа баруун тийш үсрэх магадлал. Мэлхий $2$ дээрээс буцаж ч болно.", "That is two jumps to the right in a row. The frog can also go back from $2$.")), (p * p + p * p * p * q, "path-missing", ("Мэлхий $1$, $2$ хоёрын хооронд нэгээс олон удаа ч буцаж болно.", "The frog can go back and forth between $1$ and $2$ more than once.")), (1 - v, "opposite", ("Энэ нь $0$ дээр зогсох магадлал.", "That is the probability of stopping at $0$."))),
             (f"$1$ дээрээс $3$-т хүрэх магадлалыг $x$, $2$ дээрээс хүрэхийг $y$ гэе. $x = {rat(p)}y$, $y = {rat(p)} + {rat(q)}x$. Орлуулбал $x = {rat(p * p)} + {rat(p * q)}x$, $x = {rat(v)}$.", f"Let $x$ be the probability of reaching $3$ from $1$ and $y$ the same from $2$. $x = {rat(p)}y$, $y = {rat(p)} + {rat(q)}x$. So $x = {rat(p * p)} + {rat(p * q)}x$, $x = {rat(v)}$."),
             ("$1$ ба $2$ дээрээс $3$-т хүрэх магадлалыг $x$, $y$ гээд хоёр тэгшитгэл бичээрэй.", "Let $x$ and $y$ be the probabilities of reaching $3$ from $1$ and from $2$, and write two equations."), [eq(f"{_s(p)}*({_s(p)}+{_s(q)}*{_s(v)})", v)], fig=nline(0, 3, 1, [("M", 1)]))


PARTS = [A, B, C, D, E_, G_, H, J, K]
