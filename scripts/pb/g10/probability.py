# -*- coding: utf-8 -*-
"""Grade 10 · Probability and counting.

Skill: count the outcomes of a choice made in steps, decide whether order
matters and whether repeats are allowed, and build probabilities on the counts.
What goes wrong: stages added instead of multiplied, a group counted once for
every order, a zero put in front of a number, the second fraction not updated,
"at least one" added up instead of taken from the opposite event, and a
fraction whose top counts groups while its bottom counts orders.
Can do it: reads a story, says what makes two results different, counts all and
favourable results in the same way, and gives the probability.
"""
from itertools import combinations, permutations, product
from math import comb, cos, factorial as fa, perm, pi, sin

from bank_kit import WHY, P, Part, W, big, circle, dec, geo_fig, plane, polygon, rat, seg, table
from sympy import Rational as Q

UNIT, PREFIX = "probability-and-counting", "g10-pc"
TITLE = ("Магадлал ба тоолол", "Probability & Counting")
BLURB = ("Тооллын зарчим, сэлгэмэл ба хэсэглэл, мөн тэдгээр дээр тулгуурласан магадлал.",
         "The counting principle, permutations and combinations, and probability built on top of them.")
MASTERY = {
    "skill": ("Алхам алхмаар хийх сонголтын бүх үр дүнг тоолж, дараалал чухал эсэх, давталт болох эсэхийг ялгаж, тооллоо ашиглан магадлал олно.",
              "Count the results of a choice made in steps, decide whether order matters and whether repeats are allowed, and use the counts to find a probability."),
    "mistakes": [
        ("Алхам бүрийн сонголтын тоог үржүүлэхийн оронд нэмэх.", "Adding the numbers of choices instead of multiplying them."),
        ("Дараалал хамаагүй бүлгийг дараалал бүрээр нь давхар тоолох.", "Counting a group again for every order of its members."),
        ("Олон оронтой тоог $0$-ээр эхлүүлж тоолох.", "Counting numbers that begin with $0$."),
        ("Буцааж тавихгүй авах үед дараагийн бутархайг шинэчлэхгүй орхих.", "Not updating the next fraction when nothing is put back."),
        ("«Дор хаяж нэг» гэсэн магадлалыг олохдоо магадлалуудыг шууд нэмэх.", "Adding probabilities to find “at least one”."),
        ("Хүртвэрт бүлгийг, хуваарьт дарааллыг тоолох.", "Counting groups in the numerator and orders in the denominator."),
    ],
    "canDo": ("Бодлогоос хоёр үр дүн юугаараа ялгаатайг тогтоож, нийт ба таатай үр дүнг нэг аргаар тоолоод магадлалыг олно.",
              "Work out from a story what makes two results different, count all results and favourable results in the same way, and find the probability."),
}
WHY.update({
    "added-stages": ("Алхмуудыг нэмжээ. Дараалсан сонголтын тоог үржүүлнэ.", "The stages were added. The numbers of choices in a row are multiplied."),
    "one-stage": ("Нэг алхмыг орхижээ.", "One of the steps was left out."),
    "order-counted": ("Нэг бүлгийг дараалал бүрээр нь давхар тоолжээ. Энд дараалал хамаагүй.", "The same group was counted once for every order. Order does not matter here."),
    "order-ignored": ("Дарааллаараа ялгаатай үр дүнгүүдийг нэг гэж тоолжээ. Энд дараалал чухал.", "Results that differ in order were counted as one. Order matters here."),
    "repeats-counted": ("Давталт болохгүй нөхцөлийг тооцоогүй байна.", "This also counts results with repeats, which are not allowed."),
    "no-condition": ("Энэ нь нөхцөлгүй бүх тохиолдлын тоо.", "That is the number of all cases without the condition."),
    "opposite": ("Энэ нь эсрэг үзэгдлийнх.", "That belongs to the opposite event."),
    "opposite-count": ("Энэ нь нөхцөл биелэхгүй тохиолдлын тоо.", "That is the number of cases that break the condition."),
    "zero-first": ("$0$-ээр эхэлсэн бичлэгийг мөн тоолжээ.", "This also counts strings that begin with $0$."),
    "zero-never": ("$0$-ийг огт ашиглаагүй байна. Эхнийхээс бусад оронд $0$ байж болно.", "The digit $0$ was never used. It may stand anywhere except first."),
    "times-not-power": ("Сонголтын тоог алхмын тоогоор үржүүлжээ. Алхам бүрийн сонголтыг хооронд нь үржүүлнэ.", "The number of choices was multiplied by the number of steps. Multiply the choices of each step together."),
    "neighbour": ("Нэгээр зөрсөн байна. Тооллоо шалгаарай.", "This is one out. Check your count."),
    "other-event": ("Энэ нь өөр үзэгдлийн магадлал. Асуултыг дахин уншаарай.", "That is the probability of another event. Read the question again."),
    "not-updated": ("Эхний удаа авсны дараа үлдсэн тоо цөөрнө.", "After the first draw there are fewer left."),
    "one-order": ("Зөвхөн нэг дарааллыг тооцжээ. Эсрэг дараалал нь ч тохирно.", "Only one order was counted. The other order fits too."),
    "overlap": ("Хоёр нөхцөлийг зэрэг хангах тохиолдлыг хоёр удаа тоолжээ.", "The cases that satisfy both conditions were counted twice."),
    "wrong-total": ("Нийт тоог буруу авчээ.", "The wrong total was used."),
    "mixed-count": ("Хүртвэр, хуваарийг өөр аргаар тоолжээ. Хоёуланд нь дарааллыг тооцох эсвэл хоёуланд нь тооцохгүй.", "The top and the bottom were counted in different ways. Use order in both or in neither."),
    "too-few": ("Ийм цөөн удаа хангалтгүй. Магадлалыг нь шалгаарай.", "That is not enough. Check the probability."),
    "too-many": ("Үүнээс цөөн удаад ч хүрнэ.", "Fewer are already enough."),
    "factorial-cancel": ("Факториалыг энгийн тоо шиг хураажээ. Эхлээд үржвэр болгон задална.", "Factorials were cancelled like plain numbers. Write them out as products first."),
    "wrong-claim": ("Хэд хэдэн жишээгээр шалгаарай. Энэ хариулт таарахгүй.", "Test the claim with several examples. This answer does not hold."),
})


# --- helpers ---------------------------------------------------------------
def m(v):
    return f"${rat(v)}$"


def N(v):
    return f"${big(v)}$"


def D_(v):
    return f"${dec(v)}$"


def ws(*pairs, f=m):
    """Wrong values with their tags; values that cannot be answers are dropped."""
    return [(f(p[0]), *p[1:]) for p in pairs if p[0] is not None and p[0] > 0]


def eq(a, v):
    return f"Eq({a}, {v})"


def dn(n, k, op=" \\cdot "):
    """n(n-1)... with k factors."""
    return op.join(str(n - i) for i in range(k))


def pw(n, k):
    return " \\cdot ".join([str(n)] * k)


def st_(s):
    return s.replace(" \\cdot ", "*")


def cf(n, k):
    """C(n, k) written out: falling product over k!."""
    return f"\\frac{{{dn(n, k)}}}{{{dn(k, k)}}}" if k > 1 else str(n)


def lst(xs):
    return ", ".join(f"${x}$" for x in xs)


def two(a, b):
    return f"${big(a)},\\ {big(b)}$"


KW = {2: ("хоёр", "two"), 3: ("гурван", "three"), 4: ("дөрвөн", "four"), 5: ("таван", "five"), 6: ("зургаан", "six"), 7: ("долоон", "seven")}


def roads(a, b, d=0):
    """Towns A, B, C: a roads from A to B, b from B to C and d that miss B."""
    pts, obj, show = {"A": (0, 0), "B": (6, 0), "C": (12, 0)}, [], ("A", "B", "C")
    for u, v, n, x in (("A", "B", a, 3), ("B", "C", b, 9)):
        for i in range(n):
            pts[f"{u}{i}"] = (x, (i - (n - 1) / 2) * 1.5)
            obj += [seg(u, f"{u}{i}"), seg(f"{u}{i}", v)]
    for i in range(d):
        y = -3.2 - 1.1 * i
        pts[f"p{i}"], pts[f"q{i}"] = (2.5 - i * .7, y), (9.5 + i * .7, y)
        obj += [seg("A", f"p{i}"), seg(f"p{i}", f"q{i}"), seg(f"q{i}", "C")]
    return geo_fig(pts, obj, show=show, height=170 if d else 120)


def flag(k):
    """A flag of k horizontal stripes on a pole."""
    pts, obj = {"u": (0, k + .4), "v": (0, -2.5)}, [seg("u", "v")]
    for i in range(k):
        for c, (x, y) in enumerate(((0, i), (7, i), (7, i + 1), (0, i + 1))):
            pts[f"s{i}{c}"] = (x, y)
        obj.append(polygon(*[f"s{i}{c}" for c in range(4)]))
    return geo_fig(pts, obj, height=140)


def shelf(k, j):
    """k shaded books together, then j plain ones, on a shelf."""
    pts, obj = {"L": (-.5, 0), "R": (k + j + .5, 0)}, [seg("L", "R")]
    for i in range(k + j):
        h = 3 - .3 * (i % 3)
        for c, (x, y) in enumerate(((i, 0), (i + 1, 0), (i + 1, h), (i, h))):
            pts[f"b{i}{c}"] = (x, y)
        obj.append(polygon(*[f"b{i}{c}" for c in range(4)], **({"fill": True} if 1 <= i <= k else {})))
    return geo_fig(pts, obj, height=130)


def ring(n, sides=False):
    """n dots spaced evenly on a circle, or the regular n-gon through them."""
    pts = {"o": (0, 0), **{f"p{i}": (3 * cos(pi / 2 + 2 * pi * i / n), 3 * sin(pi / 2 + 2 * pi * i / n)) for i in range(n)}}
    ds = [f"p{i}" for i in range(n)]
    f = geo_fig(pts, [polygon(*ds)] if sides else [circle("o", 3)], show=ds, height=170)
    for p in f["geo"]["points"]:
        p["label"] = " "  # a dot without a letter
    return f


def two_lines(a, b):
    """a dots on one line, b dots on a parallel line."""
    w = 2 * (max(a, b) - 1)
    pts = {"l": (-1, 0), "r": (w + 1, 0), "s": (-1, 3), "t": (w + 1, 3)}
    ds = []
    for n, y, c in ((a, 3, "a"), (b, 0, "b")):
        for i in range(n):
            pts[f"{c}{i}"] = (w / 2 + 2 * (i - (n - 1) / 2), y)
            ds.append(f"{c}{i}")
    f = geo_fig(pts, [seg("s", "t"), seg("l", "r")], show=ds, height=140)
    for p in f["geo"]["points"]:
        p["label"] = " "  # a dot without a letter
    return f


def chairs(n):
    pts, obj = {}, []
    for i in range(n):
        for c, (x, y) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
            pts[f"c{i}{c}"] = (1.5 * i + x, y)
        obj.append(polygon(*[f"c{i}{c}" for c in range(4)]))
    return geo_fig(pts, obj, height=70)


def venn(a, c, b):
    """Two circles A and B with the numbers of members in each part."""
    pts, objs = {"o0": (0, 0), "o1": (3.4, 0)}, [circle("o0", 2.9), circle("o1", 2.9)]
    for j, (x, y, t) in enumerate(((-1.7, 2.75, "A"), (5.1, 2.75, "B"), (-1.2, -.3, a), (1.7, -.3, c), (4.6, -.3, b))):
        pts[f"a{j}"], pts[f"b{j}"] = (x - .17, y), (x + .17, y)
        objs.append(seg(f"a{j}", f"b{j}", str(t), bare=True))
    for j in range(90):  # weight at the bottom: every number then sits above its stroke
        pts[f"w{j}"] = (1.7, -3)
    return geo_fig(pts, objs, height=170)


def tree(first, after):
    """Two draws of A or B: first = labels of the two branches, after = labels of the next two for each."""
    pts, objs = {"t": (0, 0)}, []
    for i, y in ((0, 3.4), (1, -3.4)):
        pts["AB"[i]] = (7, y)
        objs.append(seg("t", "AB"[i], first[i]))
        for j, z in ((0, 1.6), (1, -1.6)):
            pts[f"{'AB'[i]}{'AB'[j]}"] = (14, y + z)
            objs.append(seg("AB"[i], f"{'AB'[i]}{'AB'[j]}", after[i][j]))
    f = geo_fig(pts, objs, show=[p for p in pts if p != "t"], height=230)
    for p in f["geo"]["points"]:
        p["label"] = "" if p["id"] == "t" else p["id"][-1]
    return f


DICE = list(product(range(1, 7), repeat=2))


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Тооллын зарчим", "The counting principle"),
         ("Дараалсан алхам бүрд байгаа боломжийн тоог үржүүлнэ.", "Multiply the numbers of choices of steps made one after another."),
         ("Олон алхамтай сонголтын бүх үр дүнг жагсаалгүй тоолох.", "Count all the results of a choice made in steps without listing them."),
         ("Алхмуудаа нэрлээд, алхам бүрд хэдэн сонголт байгааг бичээд үржүүлнэ.", "Name the steps, write the number of choices for each and multiply."))

DISH = [(("Шөл", "Soup"), ["банштай", "гурилтай", "ногоотой", "мөөгтэй"], ["dumpling", "noodle", "vegetable", "mushroom"]),
        (("Хоёрдугаар хоол", "Main dish"), ["цуйван", "хуушуур", "бууз", "гуляш", "будаатай хуурга"], ["tsuivan", "khuushuur", "buuz", "goulash", "rice with meat"]),
        (("Ундаа", "Drink"), ["цай", "жүүс", "ус", "кофе"], ["tea", "juice", "water", "coffee"])]


@A.kind("figure", 1, [(3, 5, 2), (4, 3, 3), (2, 4, 4)])
def _(a, b, c):
    n = a * b * c
    T = [table([("Төрөл", "Course")[k], ("Цэсэнд байгаа нь", "On the menu")[k]], [[h[k], ", ".join((mn, en)[k][:q])] for (h, mn, en), q in zip(DISH, (a, b, c))]) for k in (0, 1)]
    return P(f"Багц хоолонд нэг шөл, нэг хоёрдугаар хоол, нэг ундаа орно. Энэ цэсээс хэдэн өөр багц бүрдүүлж болох вэ?{T[0]}", f"A set lunch has one soup, one main dish and one drink. How many different sets can be made from this menu?{T[1]}",
             N(n), ws((a + b + c, "added-stages"), (a * b, "one-stage"), (b * c, "one-stage"), (a * b * c - 1, "neighbour"), f=N),
             (f"Шөл ${a}$, хоёрдугаар хоол ${b}$, ундаа ${c}$ сонголттой: ${a} \\cdot {b} \\cdot {c} = {n}$.", f"There are ${a}$ soups, ${b}$ main dishes and ${c}$ drinks: ${a} \\cdot {b} \\cdot {c} = {n}$."),
             ("Мөр бүрд хэдэн нэр байгааг тоолоорой.", "Count the items in each row."), [eq(f"{a}*{b}*{c}", n)])


@A.kind("compare", 1, [(4, 3, 2), (5, 4, 3), (6, 2, 4)])
def _(a, b, c):
    v = b * c
    return P(f"Болдод ${a}$ цамц, ${b}$ өмд, ${c}$ малгай бий, бүгд өөр. Тэр цамц, өмд, малгай тус бүрээс нэгийг өмсдөг. Дахин нэг шинэ цамц авбал хувцаслах аргын тоо хэдээр нэмэгдэх вэ?", f"Bold has ${a}$ shirts, ${b}$ pairs of trousers and ${c}$ hats, all different. He always wears one of each. If he buys one more new shirt, by how much does the number of outfits increase?",
             N(v), [("$1$", "added-stages", ("Шинэ цамц өмд, малгайн хослол бүртэй хослоно.", "The new shirt goes with every pair of trousers and every hat."))] + ws(((a + 1) * b * c, "no-condition", ("Энэ нь шинэ нийт тоо. Хэдээр нэмэгдсэнийг асууж байна.", "That is the new total. The question asks for the increase.")), (a * b * c, "no-condition", ("Энэ нь өмнөх нийт тоо.", "That is the old total.")), (b + c, "added-stages"), f=N),
             (f"Шинэ цамцыг ${b}$ өмд, ${c}$ малгайтай хослуулна: ${b} \\cdot {c} = {v}$ шинэ арга.", f"The new shirt goes with ${b}$ pairs of trousers and ${c}$ hats: ${b} \\cdot {c} = {v}$ new outfits."),
             ("Шинэ цамцтай хувцаслалтыг л тоолоорой.", "Count only the outfits with the new shirt."), [eq(f"({a}+1)*{b}*{c} - {a}*{b}*{c}", v)])


@A.kind("figure", 2, [(3, 2, 1), (2, 4, 2), (4, 3, 1)])
def _(a, b, d):
    v = a * b + d
    return P(f"Зурагт $A$, $B$, $C$ хотын хоорондох замуудыг үзүүлэв. Хамгийн доод талын {'зам' if d == 1 else 'хоёр зам'} $B$ хотоор дайрахгүй. $A$ хотоос $C$ хотод буцалгүй хэдэн янзаар хүрч болох вэ?", f"The picture shows the roads between towns $A$, $B$ and $C$. {'The road' if d == 1 else 'The two roads'} at the bottom {'does' if d == 1 else 'do'} not pass through $B$. In how many ways can you get from $A$ to $C$ without turning back?",
             N(v), ws((a * b, "one-stage", ("$B$ хотоор дайрахгүй замыг орхижээ.", "The way that misses $B$ was left out.")), (a + b + d, "added-stages", ("$B$ хотоор дайрах хоёр хэсгийн сонголтыг үржүүлнэ.", "The two parts of the trip through $B$ are multiplied.")), (a * b * (d + 1), "times-not-power", ("Доод зам бол тусдаа сонголт. Түүнийг нэмнэ.", "The bottom road is a separate choice. It is added.")), (a + b, "added-stages"), f=N),
             (f"$B$ хотоор дайрвал ${a} \\cdot {b} = {a * b}$ арга. $B$ хотоор дайрахгүй ${d}$ арга. Нийт ${a * b} + {d} = {v}$.", f"Through $B$ there are ${a} \\cdot {b} = {a * b}$ ways. Without $B$ there is ${d}$. Together ${a * b} + {d} = {v}$." if d == 1 else f"Through $B$ there are ${a} \\cdot {b} = {a * b}$ ways. Without $B$ there are ${d}$. Together ${a * b} + {d} = {v}$."),
             ("Хоёр өөр тохиолдол бий: $B$ хотоор дайрах, дайрахгүй.", "There are two cases: through $B$ or not."), [eq(f"{a}*{b}+{d}", v)], fig=roads(a, b, d))


@A.kind("reverse", 2, [(2, 6), (3, 4), (4, 3)])
def _(k, n):
    t = k ** n
    return P(f"Тестийн асуулт бүр ${k}$ хариулттай, асуулт бүрд яг нэг хариултыг тэмдэглэнэ. Хариултын хуудсыг ${t}$ өөр янзаар бөглөж болно. Тест хэдэн асуулттай вэ?", f"Every question of a test has ${k}$ answers and exactly one is marked for each question. The answer sheet can be filled in ${t}$ different ways. How many questions are there?",
             N(n), ws((t // k, "times-not-power", ("Нэг удаа хувааснаар асуултын тоо гарахгүй. Хэдэн ижил үржигдэхүүн байгааг олно.", "One division does not give the number of questions. Find how many equal factors there are.")), (n + 1, "neighbour"), (n - 1, "neighbour"), (t - k, "added-stages"), f=N),
             (f"${pw(k, n)} = {t}$ тул ${n}$ асуулттай.", f"${pw(k, n)} = {t}$, so there are ${n}$ questions."),
             (f"{W(t, 'acc')} {W(k, 'gen')} зэрэг болгон бичээрэй. Илтгэгч нь хэд вэ?", f"Write ${t}$ as a power of ${k}$. What is the exponent?"), [eq(f"{k}**{n}", t)])


@A.kind("figure", 2, [(3, 4), (4, 3), (3, 5)])
def _(k, c):
    v = c * (c - 1) ** (k - 1)
    assert v == sum(all(x != y for x, y in zip(t, t[1:])) for t in product(range(c), repeat=k))
    r = " \\cdot ".join([str(c)] + [str(c - 1)] * (k - 1))
    return P(f"Ишинд бэхэлсэн тугны ${k}$ зурвасыг ${c}$ өнгийн будгаар будна. Бүх өнгийг хэрэглэх албагүй. Зэргэлдээ хоёр зурвас өөр өнгөтэй байх ёстой, харин зэргэлдээ биш зурвасууд ижил өнгөтэй байж болно. Хэдэн өөр туг гарах вэ?", f"The ${k}$ stripes of a flag fixed to a pole are painted. There are ${c}$ colours of paint, and not all of them have to be used. Stripes that touch must have different colours, but stripes that do not touch may have the same colour. How many different flags can be made?",
             N(v), ws((c ** k, "repeats-counted", ("Зэргэлдээ зурвас ижил өнгөтэй тугийг ч тоолжээ.", "This also counts flags where touching stripes have the same colour.")), (perm(c, k), "order-ignored", ("Зэргэлдээ биш зурвасууд ижил өнгөтэй байж болно.", "Stripes that do not touch may share a colour.")), (c + (c - 1) * (k - 1), "added-stages"), (c * (c - 1), "one-stage", ("Зөвхөн хоёр зурвасыг тооцжээ.", "Only two of the stripes were counted.")), f=N),
             (f"Дээд зурвасыг ${c}$ өнгөөр, дараагийнх бүрийг дээд талынхаас нь өөр ${c - 1}$ өнгөөр будна: ${r} = {v}$.", f"The top stripe has ${c}$ choices. Each next stripe has ${c - 1}$, any colour except the one above it: ${r} = {v}$."),
             ("Дээд талаас нь эхлээд нэг нэгээр нь будаарай.", "Paint them one by one from the top."), [eq(st_(r), v)], fig=flag(k))


@A.kind("figure", 3, [(3, 2), (4, 3), (3, 3)])
def _(a, b):
    v = a * b * (b - 1) * (a - 1)
    return P("Жолооч $A$ хотоос $B$ хотоор дайран $C$ хот руу яваад, мөн $B$ хотоор дайран буцаж ирнэ. Тэр нэг замаар хоёр удаа явахгүй. Аяллаа хэдэн янзаар хийж болох вэ?", "A driver goes from town $A$ through $B$ to $C$ and comes back through $B$. No road is used twice. In how many ways can the whole trip be made?",
             N(v), ws(((a * b) ** 2, "repeats-counted", ("Буцахдаа явсан замаа дахин ашигласан тохиолдлыг ч тоолжээ.", "This also counts trips that use a road again on the way back.")), (a * b, "one-stage", ("Буцах замыг тооцоогүй байна.", "The way back was not counted.")), (a * b + (a - 1) * (b - 1), "added-stages"), (a * b * 2, "times-not-power", ("Буцах замын сонголтыг тусад нь тоолоорой.", "Count the choices for the way back on their own.")), f=N),
             (f"Явахдаа ${a} \\cdot {b}$, буцахдаа ${b - 1} \\cdot {a - 1}$ арга: ${a} \\cdot {b} \\cdot {b - 1} \\cdot {a - 1} = {v}$.", f"There are ${a} \\cdot {b}$ ways to go and ${b - 1} \\cdot {a - 1}$ ways to return: ${a} \\cdot {b} \\cdot {b - 1} \\cdot {a - 1} = {v}$."),
             ("Буцах үед хэсэг бүрд хэдэн зам үлдэх вэ?", "How many roads are left on each part for the way back?"), [eq(f"{a}*{b}*({b}-1)*({a}-1)", v)], fig=roads(a, b))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Давталт ба хязгаарлалт", "Repeats and restrictions"),
         ("Нэг зүйлийг дахин хэрэглэж болох эсэхийг эхлээд тогтооно.", "First decide whether a thing may be used again."),
         ("Давталттай ба давталтгүй код, тоог нөхцөл харгалзан тоолох.", "Count codes and numbers with and without repeats, under conditions."),
         ("Хамгийн хатуу нөхцөлтэй байрнаас эхэлж бөглөнө.", "Fill the place with the strictest condition first."))


@B.kind("stripped-drill", 1, [(4, 3), (5, 2), (6, 3)])
def _(n, k):
    a, b = n ** k, perm(n, k)
    return P(f"$1$-ээс ${n}$ хүртэл дугаарласан ${n}$ картаас {KW[k][0]} удаа нэг карт авч, дугаарыг нь авсан дарааллаар бичиж код гаргана. Авсан картаа буцааж тавьдаг бол хэдэн код, буцааж тавьдаггүй бол хэдэн код гарах вэ? Хоёр тоог энэ дарааллаар бичээрэй.", f"One card is taken {'twice' if k == 2 else KW[k][1] + ' times'} from ${n}$ cards numbered $1$ to ${n}$, and the numbers are written in the order drawn to make a code. How many codes are possible if each card is put back? How many if it is not? Write the two numbers in this order.",
             two(a, b), [(two(a, a), "repeats-counted", ("Буцааж тавихгүй бол сонголт алхам бүрд цөөрнө.", "If the card is not put back, there are fewer choices each time.")), (two(a, b // fa(k)), "order-ignored"), (two(n * k, b), "times-not-power"), (two(b, b), "one-stage", ("Буцааж тавьбал сонголт цөөрөхгүй.", "If the card is put back, the number of choices stays the same."))],
             (f"Буцааж тавьбал ${pw(n, k)} = {a}$. Буцааж тавихгүй бол ${dn(n, k)} = {b}$.", f"If it is put back, ${pw(n, k)} = {a}$. If not, ${dn(n, k)} = {b}$."),
             ("Хоёр дахь удаад хэдэн карт байх вэ?", "How many cards are there the second time?"), [eq(f"{n}**{k}", a), eq(f"ff({n},{k})", b)])


@B.kind("multi-step", 2, [((0, 2, 5, 7), 3), ((0, 1, 4, 6, 9), 3), ((0, 3, 5, 6, 8), 2)])
def _(ds, k):
    L = len(ds)
    v = (L - 1) * perm(L - 1, k - 1)
    assert v == sum(p[0] != 0 for p in permutations(ds, k))
    s = f"{L - 1} \\cdot {dn(L - 1, k - 1)}"
    return P(f"{lst(ds)} цифрээр {KW[k][0]} оронтой тоо зохионо. Нэг тоонд нэг цифрийг хоёр удаа хэрэглэхгүй. Хэдэн өөр тоо гарах вэ?", f"{KW[k][1].capitalize()}-digit numbers are made with the digits {lst(ds)}. No digit is used twice in one number. How many different numbers can be made?",
             N(v), ws((perm(L, k), "zero-first"), (perm(L - 1, k), "zero-never"), ((L - 1) * L ** (k - 1), "repeats-counted"), (v // 2, "order-ignored"), f=N),
             (f"Эхний цифр $0$ байж болохгүй тул ${L - 1}$ сонголттой. Дараа нь $0$ орж болно: ${s} = {v}$.", f"The first digit cannot be $0$, so it has ${L - 1}$ choices. After that $0$ is allowed: ${s} = {v}$."),
             ("Хамгийн зүүн талын цифр ямар байж болохгүй вэ?", "What can the first digit on the left not be?"), [eq(st_(s), v)])


@B.kind("multi-step", 2, [((1, 2, 3, 4, 5), "e"), ((2, 3, 4, 6, 7, 9), "o"), ((1, 3, 5, 6, 7), "f")])
def _(ds, w):
    c, ok = {"e": (("тэгш", "even"), lambda d: d % 2 == 0), "o": (("сондгой", "odd"), lambda d: d % 2 == 1), "f": (("$5$-д хуваагддаг", "divisible by $5$"), lambda d: d % 5 == 0)}[w]
    L, g = len(ds), [d for d in ds if ok(d)]
    q = len(g)
    v = q * (L - 1) * (L - 2)
    assert v == sum(ok(p[2]) for p in permutations(ds, 3))
    return P(f"{lst(ds)} цифрээр гурван оронтой, цифрүүд нь бүгд өөр тоо зохионо. Тэдгээрийн хэд нь {c[0]} вэ?", f"Three-digit numbers with all digits different are made from {lst(ds)}. How many of them are {c[1]}?",
             N(v), ws((perm(L, 3), "no-condition"), (q * L * L, "repeats-counted"), (q + L - 1 + L - 2, "added-stages"), (perm(L, 3) - v, "opposite-count"), f=N),
             (f"Сүүлийн цифр {'зөвхөн ' if q == 1 else ''}{lst(g)} {'байна' if q == 1 else 'байж болно'}: ${q}$ сонголт. Үлдсэн хоёр оронд ${L - 1}$, ${L - 2}$ сонголт: ${q} \\cdot {L - 1} \\cdot {L - 2} = {v}$.", f"The last digit can {'only ' if q == 1 else ''}be {lst(g)}: ${q}$ {'choice' if q == 1 else 'choices'}. The other two places have ${L - 1}$ and ${L - 2}$: ${q} \\cdot {L - 1} \\cdot {L - 2} = {v}$."),
             ("Сүүлийн цифрээс эхлээрэй.", "Start with the last digit."), [eq(f"{q}*({L}-1)*({L}-2)", v)])


@B.kind("recall", 2, [(3, 747), (5, 30803), (4, 5225)])
def _(d, ex):
    h = (d + 1) // 2
    v = 9 * 10 ** (h - 1)
    assert v == sum(str(x) == str(x)[::-1] for x in range(10 ** (d - 1), 10 ** d))
    s = " \\cdot ".join(["9"] + ["10"] * (h - 1))
    return P(f"{W(ex, 'acc')} урагш, хойш уншихад ижил байдаг. Ийм {KW[d][0]} оронтой хэдэн тоо байдаг вэ?", f"The number ${big(ex)}$ reads the same forwards and backwards. How many {KW[d][1]}-digit numbers do this?",
             N(v), ws((10 ** h, "zero-first"), (9 * 10 ** (d - 1), "no-condition"), (9 * perm(9, h - 1), "repeats-counted", ("Цифрүүд ялгаатай байх албагүй.", "The digits do not have to be different.")), f=N),
             (f"Эхний ${h}$ цифр үлдсэнийг нь тодорхойлно. Эхнийх нь $0$ биш: ${s} = {v}$.", f"The first ${h}$ digits fix the rest. The first is not $0$: ${s} = {v}$."),
             ("Зүүн талын хэдэн цифрийг чөлөөтэй бичиж болох вэ?", "How many digits on the left can you write freely?"), [eq(f"9*10**({h}-1)", v)])


@B.kind("figure", 3, [(3,), (4,), (5,)])
def _(n):
    v = n * n * (n - 1) ** 2
    return P("Зураг дээрх самбарын нүднүүдэд нэг улаан, нэг цэнхэр чулуу тавина. Хоёр чулуу нэг мөрөнд ч, нэг баганад ч байж болохгүй. Хэдэн янзаар тавьж болох вэ?", "One red and one blue counter are placed on squares of the board in the picture. They may not be in the same row or in the same column. In how many ways can this be done?",
             N(v), ws((n * n * (n * n - 1), "no-condition", ("Мөр, баганын нөхцөлийг тооцоогүй байна.", "The condition about rows and columns was not used.")), (v // 2, "order-ignored", ("Чулуунууд өөр өнгөтэй тул байрыг нь солиход өөр байрлал гарна.", "The counters have different colours, so swapping them gives a different position.")), (n * n + (n - 1) ** 2, "added-stages"), f=N),
             (f"Улаан чулуунд ${n} \\cdot {n} = {n * n}$ нүд бий. Нэг мөр, нэг баганыг хасвал цэнхэрт ${n - 1} \\cdot {n - 1} = {(n - 1) ** 2}$ нүд үлдэнэ: ${n * n} \\cdot {(n - 1) ** 2} = {v}$.", f"The red counter has ${n} \\cdot {n} = {n * n}$ squares. Without one row and one column, ${n - 1} \\cdot {n - 1} = {(n - 1) ** 2}$ squares are left for the blue one: ${n * n} \\cdot {(n - 1) ** 2} = {v}$."),
             ("Улаан чулууг тавьсны дараа цэнхэр чулуунд хэдэн нүд үлдэх вэ?", "After the red counter is placed, how many squares are left for the blue one?"), [eq(f"{n}**2*({n}-1)**2", v)], fig=plane(x=(0, n), y=(0, n), bare=True))


@B.kind("multi-step", 3, [(5, 3), (10, 3), (6, 4)])
def _(n, k):
    a, b = n ** k, perm(n, k)
    v = a - b
    r = ("$0$-ээс $9$", "from $0$ to $9$") if n == 10 else (f"$1$-ээс ${n}$", f"from $1$ to ${n}$")
    return P(f"Цоожны код {KW[k][0]} цифртэй. Байр бүрд {r[0]} хүртэлх дурын цифр байж болно. Дор хаяж хоёр цифр нь ижил хэдэн код байх вэ?", f"The code of a lock has {KW[k][1]} digits. Each place can hold any digit {r[1]}. How many codes have at least two equal digits?",
             N(v), ws((a, "no-condition"), (b, "opposite-count"), (n, "one-stage", ("Зөвхөн бүх цифр нь ижил кодыг тоолжээ.", "Only the codes with all digits equal were counted.")), (a - b // fa(k), "order-ignored"), f=N),
             (f"Бүх код ${pw(n, k)} = {a}$. Бүх цифр нь өөр код ${dn(n, k)} = {b}$. Үлдсэн нь ${a} - {b} = {v}$.", f"There are ${pw(n, k)} = {a}$ codes in all and ${dn(n, k)} = {b}$ with all digits different. The rest are ${a} - {b} = {v}$."),
             ("Бүх цифр нь өөр кодыг тоолж, нийт тооноос хасаарай.", "Count the codes with all digits different and subtract."), [eq(f"{n}**{k} - ff({n},{k})", v)])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Факториал ба сэлгэмэл", "Factorials and permutations"),
         ("Дараалал чухал. $n$ өөр зүйлийг эгнээнд $n!$ янзаар байрлуулна.", "Order matters here. $n$ different things can be put in a row in $n!$ ways."),
         ("Факториалтай илэрхийлэл хялбарчлах, дараалсан байрлалыг тоолох.", "Simplify expressions with factorials and count arrangements in order."),
         ("Эхний байрнаас эхлээд сонголтын тоо нэг нэгээр цөөрнө.", "From the first place on, the number of choices goes down by one."))


@C.kind("direct", 1, [(0,), (1,), (2,)])
def _(i):
    t, ck, v, bad, why = [
        ("\\frac{9!}{7!}", "factorial(9)/factorial(7)", 72, [(Q(9, 7), "factorial-cancel"), (2, "factorial-cancel"), (9, "one-stage", ("Үржигдэхүүн $8$ дутуу байна.", "The factor $8$ is missing."))], "\\frac{9!}{7!} = 9 \\cdot 8 = 72"),
        ("\\frac{7!}{3! \\cdot 4!}", "factorial(7)/(factorial(3)*factorial(4))", 35, [(1, "factorial-cancel"), (210, "one-stage", ("$3!$-д хуваагаагүй байна.", "It was not divided by $3!$.")), (840, "one-stage", ("$4!$-д хуваагаагүй байна.", "It was not divided by $4!$."))], "\\frac{7!}{3! \\cdot 4!} = \\frac{7 \\cdot 6 \\cdot 5}{3 \\cdot 2 \\cdot 1} = 35"),
        ("\\frac{6! - 5!}{4!}", "(factorial(6)-factorial(5))/factorial(4)", 25, [(Q(1, 24), "factorial-cancel", ("Факториалуудын ялгаврыг $1!$ гэж авч болохгүй.", "The difference of the factorials is not $1!$.")), (30, "one-stage", ("$5!$-ийг хасаагүй байна.", "The $5!$ was not subtracted.")), (Q(1, 4), "factorial-cancel")], "\\frac{6! - 5!}{4!} = 6 \\cdot 5 - 5 = 25")][i]
    return P(f"${t}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${t}$.", m(v), ws(*bad), (f"${why}$.",) * 2,
             ("Том факториалыг задалж, хуваарьтай хураагаарай.", "Write out the larger factorial and cancel."), [eq(ck, v)])


@C.kind("direct", 1, [(9, 3, "run"), (7, 4, "song"), (10, 3, "post")])
def _(n, k, w):
    v = perm(n, k)
    st = {"run": (f"${n}$ цаначин уралдаж, хэн ч тэнцсэнгүй. Алт, мөнгө, хүрэл медаль хэдэн янзаар хуваарилагдаж болох вэ?", f"${n}$ skiers race and nobody ties. In how many ways can the gold, silver and bronze medals be given?"),
          "song": (f"${n}$ өөр дуунаас ${k}$ дууг концертод дуулах дарааллаар нь жагсаана. Нэг дууг хоёр удаа дуулахгүй. Хэдэн өөр жагсаалт гарах вэ?", f"${k}$ of ${n}$ different songs are listed in the order in which they will be sung. No song is sung twice. How many different lists are possible?"),
          "post": (f"${n}$ гишүүнтэй клуб дарга, дэд дарга, нярав сонгоно. Нэг хүн хоёр албан тушаал хаших боломжгүй. Хэдэн өөр үр дүн гарах вэ?", f"A club of ${n}$ members elects a chair, a deputy and a treasurer. Nobody can hold two posts. How many different results are possible?")}[w]
    return P(*st, N(v), ws((comb(n, k), "order-ignored"), (n ** k, "repeats-counted"), (n * k, "times-not-power"), (perm(n, k - 1), "one-stage"), f=N),
             (f"${dn(n, k)} = {v}$.",) * 2, ("Байр бүрийн сонголтыг дарааллаар нь бичээрэй.", "Write the choices for each place in order."), [eq(f"ff({n},{k})", v)])


@C.kind("reverse", 2, [(0,), (1,), (2,)])
def _(i):
    t, ck, v, bad, why = [
        ("\\frac{n!}{(n-2)!} = 56", "8*7", 8, (7, 28, 58), "n(n-1) = 56 = 8 \\cdot 7"),
        ("\\frac{(n+1)!}{(n-1)!} = 90", "10*9", 9, (10, 45, 89), "(n+1)n = 90 = 10 \\cdot 9"),
        ("n! = 20 \\cdot (n-2)!", "5*4", 5, (4, 10, 22), "n(n-1) = 20 = 5 \\cdot 4")][i]
    r = (56, 90, 20)[i]
    return P(f"${t}$ бол натурал тоо $n$-ийг олоорой.", f"Find the natural number $n$ if ${t}$.", m(v),
             ws((bad[0], "neighbour", ("Нөгөө үржигдэхүүнийг авчээ. Орлуулж шалгаарай.", "That is the other factor. Substitute it to check.")), (bad[1], "factorial-cancel", ("Хагаслах биш, дараалсан хоёр тооны үржвэрт задална.", "Do not halve. Write the number as a product of two consecutive numbers.")), (bad[2], "added-stages", ("Дараалсан хоёр тоо үржигдэж байна. Нэмж хасахгүй.", "Two consecutive numbers are multiplied here, not added or subtracted."))),
             (f"${why}$, $n = {v}$.",) * 2, ("Факториалуудыг хураавал дараалсан хоёр тооны үржвэр үлдэнэ.", "After cancelling, a product of two consecutive numbers is left."),
             [eq(ck, r), eq([f"factorial({v})/factorial({v}-2)", f"factorial({v}+1)/factorial({v}-1)", f"factorial({v})/factorial({v}-2)"][i], r)])


@C.kind("compare", 2, [(5, 4), (6, 4), (7, 4)])
def _(n, k):
    v = fa(n - k)
    a, b = fa(n), perm(n, k)
    return P(f"${n}$ гүйгч уралдаж, хэн ч тэнцэхгүй. Эхний ${k}$ байр $p$ янзаар, бүх ${n}$ байр $q$ янзаар хуваарилагдаж болох бол $\\frac{{q}}{{p}}$-г олоорой.", f"${n}$ runners race and nobody ties. The first ${k}$ places can be filled in $p$ ways, and all ${n}$ places in $q$ ways. Find $\\frac{{q}}{{p}}$.",
             N(v), ws((Q(n, k), "factorial-cancel", ("Байрны тоог биш, аргын тоог харьцуулна.", "Compare the numbers of ways, not the numbers of places.")), (n, "one-stage", ("Байрлаагүй үлдсэн хүмүүсийн тоогоор бодоорой.", "Work with the runners who are not placed yet.")), (n - k, "times-not-power", ("Энэ нь үлдсэн гүйгчдийн тоо.", "That is the number of runners left.")), (b, "one-stage", (f"Энэ нь эхний ${k}$ байрны аргын тоо.", f"That is the number of ways for the first ${k}$ places."))),
             (f"Бүх байр: ${n}! = {a}$. Эхний ${k}$ байр: ${dn(n, k)} = {b}$. ${a} \\div {b} = {v}$.", f"All places: ${n}! = {a}$. The first ${k}$: ${dn(n, k)} = {b}$. ${a} \\div {b} = {v}$."),
             (f"Эхний ${k}$ байр тодорсны дараа хэдэн гүйгч үлдэх вэ?", f"How many runners are left after the first ${k}$ places are known?"), [eq(f"factorial({n})/ff({n},{k})", v)])


@C.kind("figure", 3, [(3, 3), (2, 4), (3, 4)])
def _(k, j):
    v = fa(k) * fa(j + 1)
    assert v == sum(max(p.index(i) for i in range(k)) - min(p.index(i) for i in range(k)) == k - 1 for p in permutations(range(k + j)))
    return P(f"Тавиурт ${k}$ өөр математикийн ном, ${j}$ өөр роман эгнүүлнэ. Математикийн номууд хооронд нь роман орохгүйгээр зэрэгцэн байх ёстой. Зурагт нэг жишээг үзүүлэв: будсан нь математикийн ном. Нийт хэдэн янзаар өрж болох вэ?", f"${k}$ different maths books and ${j}$ different novels are put in a row on a shelf. The maths books must stand together with no novel between them. The picture shows one example, with the maths books shaded. In how many ways can the row be made?",
             N(v), ws((fa(j + 1), "one-stage", ("Математикийн номуудын хоорондох дарааллыг тооцоогүй байна.", "The order of the maths books among themselves was not counted.")), (fa(k + j), "no-condition"), (fa(k) * fa(j), "one-stage", ("Математикийн номын багц романуудын хооронд, эхэнд эсвэл төгсгөлд байж болно.", "The block of maths books can stand at either end or between novels.")), (fa(k) + fa(j + 1), "added-stages"), f=N),
             (f"Математикийн номуудыг нэг багц гэвэл ${j + 1}$ зүйл эгнэнэ: ${j + 1}! = {fa(j + 1)}$. Багц дотроо ${k}! = {fa(k)}$ янз. ${fa(j + 1)} \\cdot {fa(k)} = {v}$.", f"Treat the maths books as one block. Then ${j + 1}$ things are in a row: ${j + 1}! = {fa(j + 1)}$. Inside the block there are ${k}! = {fa(k)}$ orders. ${fa(j + 1)} \\cdot {fa(k)} = {v}$."),
             ("Математикийн номуудыг наасан нэг багц гэж бодоорой.", "Imagine that the maths books are glued into one block."), [eq(f"factorial({j}+1)*factorial({k})", v)], fig=shelf(k, j))


@C.kind("multi-step", 3, [(3, 2), (3, 3), (4, 3)])
def _(b, g):
    same = b == g
    v = fa(b) * fa(g) * (2 if same else 1)
    assert v == sum(all((x < b) != (y < b) for x, y in zip(p, p[1:])) for p in permutations(range(b + g)))
    h = fa(b) * fa(g)
    bad = (h, "one-stage", ("Охиноор эхэлсэн эгнээг орхижээ.", "Rows that start with a girl were left out.")) if same else (2 * h, "no-condition", ("Хүү, охины тоо тэнцүү биш тул эгнээ зөвхөн хүүгээр эхэлнэ.", "The numbers of boys and girls are not equal, so the row can start only with a boy."))
    return P(f"${b}$ хүү, ${g}$ охин нэг эгнээнд ээлжлэн зогсоно: хоёр хүү ч, хоёр охин ч зэрэгцэхгүй. Хэдэн янзаар зогсож болох вэ?", f"${b}$ boys and ${g}$ girls stand in one row and alternate: no two boys and no two girls are next to each other. In how many ways can they stand?",
             N(v), ws(bad, (fa(b + g), "no-condition"), (fa(b) + fa(g), "added-stages"), (b * g, "times-not-power", ("Хүүхдүүд бие биеэсээ ялгаатай тул дараалал бүрийг тоолно.", "The children are all different, so every order counts.")), f=N),
             (f"Эгнээ хүүгээр эсвэл охиноор эхэлж болно: $2 \\cdot {b}! \\cdot {g}! = 2 \\cdot {fa(b)} \\cdot {fa(g)} = {v}$.", f"The row can start with a boy or with a girl: $2 \\cdot {b}! \\cdot {g}! = 2 \\cdot {fa(b)} \\cdot {fa(g)} = {v}$.") if same else (f"Хүү нэгээр илүү тул эгнээ хүүгээр эхэлж, хүүгээр төгсөнө: ${b}! \\cdot {g}! = {fa(b)} \\cdot {fa(g)} = {v}$.", f"There is one more boy, so the row starts and ends with a boy: ${b}! \\cdot {g}! = {fa(b)} \\cdot {fa(g)} = {v}$."),
             ("Эгнээ хэнээр эхэлж болохыг эхлээд тогтоогоорой.", "First decide who can stand at the start of the row."), [eq(f"{'2*' if same else ''}factorial({b})*factorial({g})", v)])


@C.kind("open", 3, [((1, 2, 3, 4), 15), ((2, 5, 7, 9), 8), ((1, 3, 6, 8), 21)])
def _(ds, k):
    L = [int("".join(map(str, p))) for p in permutations(ds)]
    assert L == sorted(L)
    v = L[k - 1]
    g = (k - 1) // 6
    r = k - 6 * g
    lead = [f"${d}$" for d in ds[:g]]
    return P(f"{lst(ds)} цифр бүрийг яг нэг удаа хэрэглэж зохиосон дөрвөн оронтой бүх тоог багаас нь эхлэн жагсаав. Жагсаалтын ${k}$ {'дэх' if k == 21 else 'дахь'} тоог олоорой.", f"All four-digit numbers that use each of the digits {lst(ds)} exactly once are listed from the smallest up. Which number is number ${k}$ in the list?",
             f"${v}$", [(f"${L[k]}$", "neighbour"), (f"${L[k - 2]}$", "neighbour"), (f"${L[6 * g + 5]}$", "neighbour", (f"{W(ds[g], 'ins')} эхэлсэн тоонуудын хамгийн сүүлийнхийг авчээ.", f"That is the last of the numbers that begin with ${ds[g]}$.")), (f"${L[6 * g]}$", "neighbour", (f"{W(ds[g], 'ins')} эхэлсэн тоонуудын хамгийн эхнийхийг авчээ.", f"That is the first of the numbers that begin with ${ds[g]}$."))],
             (f"Нэг цифрээр $3! = 6$ тоо эхэлнэ. {', '.join(lead)} цифрээр эхэлсэн ${6 * g}$ тооны дараа {W(ds[g], 'ins')} эхэлсэн ${r}$ дугаар тоог авна: ${v}$.", f"$3! = 6$ numbers begin with each digit. After the ${6 * g}$ numbers that begin with {', '.join(lead)}, take number ${r}$ of those that begin with ${ds[g]}$: ${v}$."),
             ("Нэг цифрээр эхэлсэн хэдэн тоо байх вэ?", "How many numbers begin with the same digit?"), [eq(f"6*{g} + {r}", k), eq(f"{'+'.join(str(int(x <= v)) for x in L)}", k)])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хэсэглэл", "Combinations"),
         ("Дараалал хамаагүй. $C_n^r$ нь $n$ зүйлээс $r$-ийг авах аргын тоо.", "Order does not matter. $C_n^r$, also written $_nC_r$, is the number of ways to take $r$ things from $n$."),
         ("Дараалал чухал эсэхийг ялгаж, бүлгийн тоог олох.", "Decide whether order matters and count groups."),
         ("Дараалалтай тоолоод, нэг бүлгийн $r!$ дараалалд хуваана.", "Count with order, then divide by the $r!$ orders of one group."))

SIT = {"post": (1, "дарга, орлогч дарга томилох", "naming a captain and a deputy"), "bag": (0, "цүнхэнд хийх гурван ном авах", "taking three books to put in a bag"),
       "pin": (1, "ялгаатай дөрвөн цифртэй код зохиох", "making a code of four different digits"), "duty": (0, "ижил үүрэгтэй хоёр жижүүр томилох", "naming two pupils for the same duty"),
       "medal": (1, "алт, мөнгө, хүрэл медаль олгох", "giving gold, silver and bronze medals"), "salad": (0, "салатад гурван ногоо холих", "mixing three vegetables in a salad"),
       "relay": (1, "буухианд дөрвөн гүйгчийг гүйх дарааллаар нь бичих", "listing four relay runners in running order"), "ice": (0, "аяганд хоёр төрлийн зайрмаг хийх", "putting two flavours of ice cream in a cup"),
       "lot": (0, "ижил шагналтай гурван азтан тодруулах", "drawing three winners of equal prizes"), "seat": (1, "гурван хүнийг дугаартай гурван суудалд суулгах", "seating three people in three numbered seats")}


@D.kind("stripped-drill", 1, [("post", "bag", "pin", "duty"), ("salad", "medal", "ice", "relay"), ("lot", "seat", "post", "salad")])
def _(*ks):
    L = "ABCD"
    good = [L[i] for i, k in enumerate(ks) if SIT[k][0]]
    bad = [c for c in L if c not in good]
    j = lambda xs: "$" + ",\\ ".join(xs) + "$"
    T = [table([h, t], [[f"${L[i]}$", SIT[k][1 + z]] for i, k in enumerate(ks)]) for z, (h, t) in enumerate((("Үсэг", "Үйлдэл"), ("Letter", "Task")))]
    one = ("Хоёр хүн эсвэл хоёр зүйлийн байрыг солиод, үр дүн өөрчлөгдөхийг шалгаарай.", "Swap two of the people or things and see whether the result changes.")
    return P(f"Хүснэгтийн аль үйлдлүүдэд дараалал чухал вэ? Үсгүүдийг нь бичээрэй. Тоолох шаардлагагүй.{T[0]}", f"In which tasks in the table does order matter? Write their letters. Do not count anything.{T[1]}",
             j(good), [(j(bad), "order-counted", ("Эдгээрт байрыг нь солиход үр дүн өөрчлөгдөхгүй.", "In these a swap changes nothing.")), (j(sorted(good + bad[:1])), "order-counted", one), (j([good[0], bad[1]] if good[0] < bad[1] else [bad[1], good[0]]), "order-counted", one)],
             (f"{', '.join(f'${c}$' for c in good)} үйлдэлд байрыг солиход үр дүн өөрчлөгдөнө. Бусдад нь өөрчлөгдөхгүй.", f"In {' and '.join(f'${c}$' for c in good)} a swap changes the result. In the others it does not."),
             ("Сонгосон хоёроо солиход үр дүн өөрчлөгдөх үү?", "Does the result change if you swap two of those taken?"), [eq("+".join(str(SIT[k][0]) for k in ks), len(good))])


@D.kind("direct", 1, [(10, 2, "duty"), (8, 3, "box"), (7, 4, "bag")])
def _(n, k, w):
    v = comb(n, k)
    st = {"duty": (f"${n}$ сурагчаас ${k}$ хүн өнөөдөр жижүүр хийнэ. Хоёулаа ижил үүрэгтэй. Жижүүрүүдийг хэдэн янзаар томилж болох вэ?", f"${k}$ of ${n}$ pupils are on duty today, both with the same job. In how many ways can they be named?"),
          "box": (f"Дэлгүүрт ${n}$ өөр төрлийн чихэр бий. Бэлгийн уутанд ${k}$ өөр төрлөөс нэг нэгийг хийнэ. Хэдэн өөр бэлэг гарах вэ?", f"A shop has ${n}$ different kinds of sweets. A gift bag gets one sweet of each of ${k}$ different kinds. How many different gifts are possible?"),
          "bag": (f"Номин ${n}$ өөр номоос ${k}$ номыг аялалд авч явахаар цүнхэндээ хийнэ. Хэдэн янзаар авч болох вэ?", f"Nomin puts ${k}$ of her ${n}$ different books in a bag for a trip. In how many ways can she do it?")}[w]
    return P(*st, N(v), ws((perm(n, k), "order-counted"), (n * k, "times-not-power"), (Q(perm(n, k), k) if k > 2 else None, "order-counted", (f"{W(k, 'dat')} биш, ${k}!$-д хуваана.", f"Divide by ${k}!$, not by ${k}$.")), (n ** k, "repeats-counted")),
             (f"${cf(n, k)} = {v}$.",) * 2, ("Нэг бүлэг хэдэн дарааллаар давхар тоологдох вэ?", "How many orders does one group have?"), [eq(f"binomial({n},{k})", v)])


@D.kind("reverse", 2, [(10, "chess"), (8, "hand"), (12, "ball")])
def _(n, w):
    g = comb(n, 2)
    st = {"chess": (f"Шатрын тэмцээнд оролцогч бүр бусад хүн бүртэй яг нэг удаа тоглов. Нийт ${g}$ өрөг болжээ. Хэдэн хүн оролцсон бэ?", f"In a chess tournament everyone played everyone else exactly once. There were ${g}$ games. How many people took part?"),
          "hand": (f"Уулзалтад ирсэн хүн бүр бусад хүн бүртэй нэг удаа гар барив. Нийт ${g}$ удаа гар барьжээ. Хэдэн хүн ирсэн бэ?", f"Everyone at a meeting shook hands once with everyone else. There were ${g}$ handshakes. How many people came?"),
          "ball": (f"Волейболын лигт баг бүр бусад баг бүртэй нэг удаа тоглодог. Улиралд ${g}$ тоглолт болдог. Лигт хэдэн баг бий вэ?", f"In a volleyball league every team plays every other team once. There are ${g}$ matches in a season. How many teams are there?")}[w]
    return P(*st, N(n), ws((n - 1, "neighbour", (f"${n - 1}$ бол нэг оролцогчийн тоглолт, уулзалтын тоо.", f"${n - 1}$ is the number of meetings of one participant.")), (g // 2 if g % 2 == 0 else (g + 1) // 2, "times-not-power", ("Хагаслахад оролцогчийн тоо гарахгүй. Хос бүрийг тоолоорой.", "Halving does not give the number of participants. Count the pairs.")), (n + 1, "neighbour"), (2 * g, "order-counted"), f=N),
             (f"$\\frac{{n(n-1)}}{{2}} = {g}$, $n(n-1) = {2 * g} = {n} \\cdot {n - 1}$, $n = {n}$.",) * 2, ("$n$ оролцогчоос хэдэн хос гарах вэ?", "How many pairs can be made from $n$ participants?"), [eq(f"{n}*({n}-1)/2", g)])


@D.kind("figure", 2, [(7, 2), (6, 3), (8, 3)])
def _(n, k):
    v = comb(n, k)
    q = ("Эдгээрийн хоёрыг холбосон хэдэн хэрчим татаж болох вэ?", "How many segments can be drawn that join two of them?") if k == 2 else ("Гурван орой нь эдгээр цэгт байх хэдэн гурвалжин зурж болох вэ?", "How many triangles can be drawn with all three vertices at these points?")
    return P(f"Тойрог дээр ${n}$ цэг тэмдэглэв. {q[0]}", f"${n}$ points are marked on a circle. {q[1]}",
             N(v), ws((perm(n, k), "order-counted"), (n * k, "times-not-power"), (n, "one-stage", ("Зөвхөн зэргэлдээ цэгүүдийг тооцжээ.", "Only neighbouring points were used.")), (perm(n, k) // k if k > 2 else None, "order-counted", ("Гурвалжны гурван оройг $3!$ дарааллаар нэрлэж болно.", "The three vertices can be named in $3!$ orders.")), f=N),
             (f"Дараалал хамаагүй: ${cf(n, k)} = {v}$.", f"Order does not matter: ${cf(n, k)} = {v}$."),
             ("Нэг дүрсийг хэдэн удаа тоолж байгаагаа бодоорой.", "Think how many times you count the same shape."), [eq(f"binomial({n},{k})", v)], fig=ring(n))


@D.kind("multi-step", 2, [(5, 4, 2, 1), (6, 3, 2, 2), (4, 6, 1, 3)])
def _(g, b, i, j):
    x, y = comb(g, i), comb(b, j)
    v = x * y
    return P(f"${g}$ охин, ${b}$ хүүгээс ижил үүрэгтэй ${i + j}$ хүний баг бүрдүүлнэ. Багт яг ${i}$ охин, ${j}$ хүү байна. Хэдэн өөр баг гарах вэ?", f"A team of ${i + j}$ people with equal roles is formed from ${g}$ girls and ${b}$ boys. It must have exactly ${i}$ {'girl' if i == 1 else 'girls'} and ${j}$ {'boy' if j == 1 else 'boys'}. How many different teams are possible?",
             N(v), ws((x + y, "added-stages"), (comb(g + b, i + j), "no-condition"), (perm(g, i) * perm(b, j), "order-counted"), (g * b, "one-stage", ("Нэг охин, нэг хүү авах аргын тоо гарчээ.", "That is the number of ways to take one girl and one boy.")), f=N),
             (f"Охидыг ${cf(g, i)}{'' if i == 1 else f' = {x}'}$, хөвгүүдийг ${cf(b, j)}{'' if j == 1 else f' = {y}'}$ янзаар авна: ${x} \\cdot {y} = {v}$.", f"The girls can be taken in ${cf(g, i)}{'' if i == 1 else f' = {x}'}$ ways and the boys in ${cf(b, j)}{'' if j == 1 else f' = {y}'}$: ${x} \\cdot {y} = {v}$."),
             ("Охид, хөвгүүдийг тусад нь тоолоод үржүүлээрэй.", "Count the girls and the boys separately, then multiply."), [eq(f"binomial({g},{i})*binomial({b},{j})", v)])


@D.kind("multi-step", 2, [(12, 10), (9, 7), (15, 13)])
def _(n, k):
    v = comb(n, 2)
    return P(f"Дасгалжигч ${n}$ тоглогчоос ${k}$ хүнийг тэмцээнд авч явна. Тоглогчдод үүрэг хуваарилахгүй. Энэ ажлыг хэдэн янзаар хийж болох вэ? Гэртээ үлдэх хүмүүсийг тоолж үзээрэй.", f"A coach takes ${k}$ of ${n}$ players to a tournament. No roles are given out. In how many ways can this be done? Try counting the players who stay at home.",
             N(v), ws((n * (n - 1), "order-counted"), (2 * n, "times-not-power"), (n * k, "times-not-power"), (n - k, "one-stage", ("Энэ нь гэртээ үлдэх хүний тоо.", "That is the number of players who stay at home.")), f=N),
             (f"${k}$ хүнийг авч явах бүрд ${n - k}$ хүн үлдэнэ. Үлдэх хоёрыг ${cf(n, 2)} = {v}$ янзаар тогтооно.", f"Each time ${k}$ players go, ${n - k}$ stay. The two who stay can be named in ${cf(n, 2)} = {v}$ ways."),
             ("Гэртээ хэдэн хүн үлдэх вэ?", "How many players stay at home?"), [eq(f"binomial({n},{k})", v), eq(f"{n}*({n}-1)/2", v)])


@D.kind("reverse", 2, [(3, 7), (2, 9), (4, 8)])
def _(a, b):
    n = a + b
    return P(f"$C_n^r$ нь $n$ өөр зүйлээс $r$ зүйлийг дараалал харгалзахгүй авах аргын тоо. $C_n^{{{a}}} = C_n^{{{b}}}$, $n \\ge {b}$ бол $n$-ийг олоорой.", f"$C_n^r$ is the number of ways to take $r$ of $n$ different things when order does not matter. Find $n$ if $C_n^{{{a}}} = C_n^{{{b}}}$ and $n \\ge {b}$.",
             N(n), ws((b - a, "added-stages", ("Авах ба үлдэх тооны нийлбэр $n$ байна.", "The number taken and the number left add up to $n$.")), (a * b, "times-not-power", ("Авах ба үлдэх тооны нийлбэр $n$ байна.", "The number taken and the number left add up to $n$.")), (n + 1, "neighbour"), (n - 1, "neighbour"), f=N),
             (f"{W(a, 'acc')} авах нь ${b}$ зүйлийг үлдээхтэй адил тул $n = {a} + {b} = {n}$.", f"Taking ${a}$ is the same as leaving ${b}$, so $n = {a} + {b} = {n}$."),
             ("$r$ зүйл авахад хэдэн зүйл үлдэх вэ?", "When $r$ things are taken, how many are left?"), [eq(f"binomial({n},{a})", f"binomial({n},{b})"), f"Ne({a}, {b})"])


@D.kind("figure", 3, [((2, 1), (4, 3)), ((1, 2), (4, 3)), ((2, 2), (5, 3))])
def _(p, b):
    u, w = b[0] - p[0], b[1] - p[1]
    x, y = comb(sum(p), p[0]), comb(u + w, u)
    v = x * y
    return P("Торны шугамын дагуу зөвхөн баруун тийш эсвэл дээш алхана. $A$ цэгээс $P$ цэгээр дайран $B$ цэгт хэдэн өөр замаар хүрч болох вэ?", "You move along the grid lines, only right or up. How many different paths go from $A$ through $P$ to $B$?",
             N(v), ws((comb(sum(b), b[0]), "no-condition", ("$P$ цэгээр дайрахгүй замыг ч тоолжээ.", "This also counts paths that miss $P$.")), (x + y, "added-stages"), (x, "one-stage"), (y, "one-stage"), f=N),
             (f"$A$ цэгээс $P$ хүртэл ${sum(p)}$ алхмын ${p[0]}$ нь баруун тийш: ${x}$ зам. $P$ цэгээс $B$ хүртэл ${u + w}$ алхмын ${u}$ нь баруун тийш: ${y}$ зам. ${x} \\cdot {y} = {v}$.", f"From $A$ to $P$, ${p[0]}$ of ${sum(p)}$ steps {'is' if p[0] == 1 else 'are'} to the right: ${x}$ paths. From $P$ to $B$, ${u}$ of ${u + w}$ steps are to the right: ${y}$ paths. ${x} \\cdot {y} = {v}$."),
             ("Замыг хоёр хэсэгт хуваагаарай. Алхмуудын аль нь баруун тийш байх вэ?", "Split the path into two parts. In each part, which steps go right?"), [eq(f"binomial({sum(p)},{p[0]})*binomial({u + w},{u})", v)],
             fig=plane(x=(0, b[0]), y=(0, b[1]), bare=True, points=[(0, 0, "A"), (*p, "P"), (*b, "B")]))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Магадлалын үндэс", "Probability basics"),
         ("Адил боломжтой үр дүнд магадлал нь таатай тоог нийт тоонд хуваасантай тэнцүү.", "For equally likely outcomes, probability is favourable outcomes divided by all outcomes."),
         ("Хүснэгт, диаграмм, нөхцөлөөс нийт ба таатай тоог олж магадлал бодох.", "Find the total and the favourable count from tables, diagrams and conditions, then the probability."),
         ("Нийт тоо, таатай тоо, эсрэг үзэгдэл гурвын аль нь хялбар болохыг хараарай.", "See which is easier: the favourable outcomes or the opposite event."))


@E.kind("figure", 1, [(6, 16, 10, 30), (5, 14, 12, 32), (8, 20, 14, 36)])
def _(gy, gt, yt, n):
    bt, by = n - gt, yt - gy
    v = bt - by
    T = [table([h, a, b, t], [[g, f"${gy}$", "…", f"${gt}$"], [o, "…", "?", "…"], [t, f"${yt}$", "…", f"${n}$"]]) for h, a, b, t, g, o in (("Сурагч", "Нүдний шилтэй", "Шилгүй", "Нийт", "Охин", "Хүү"), ("Pupils", "Glasses", "No glasses", "Total", "Girls", "Boys"))]
    return P(f"Ангийн сурагчдын тухай хүснэгт дутуу байна. Нэг сурагчийг санамсаргүйгээр дуудахад нүдний шилгүй хүү байх магадлал хэд вэ?{T[0]}", f"The table about a class is not complete. One pupil is called at random. What is the probability that it is a boy without glasses?{T[1]}",
             m(Q(v, n)), ws((Q(v, bt), "wrong-total", ("Зөвхөн хөвгүүдийн тоонд хуваажээ. Бүх сурагчаас дуудаж байна.", "Divided by the number of boys only. The pupil is called from the whole class.")), (Q(by, n), "other-event", ("Энэ нь нүдний шилтэй хүү байх магадлал.", "That is the probability of a boy with glasses.")), (Q(gt - gy, n), "other-event", ("Энэ нь нүдний шилгүй охин байх магадлал.", "That is the probability of a girl without glasses.")), (Q(bt, n), "other-event", ("Энэ нь хүү байх магадлал.", "That is the probability of a boy."))),
             (f"Хөвгүүд ${n} - {gt} = {bt}$. Шилтэй хөвгүүд ${yt} - {gy} = {by}$. Шилгүй нь ${bt} - {by} = {v}$. Магадлал ${v} \\div {n} = {rat(Q(v, n))}$.", f"There are ${n} - {gt} = {bt}$ boys and ${yt} - {gy} = {by}$ of them wear glasses. ${bt} - {by} = {v}$ do not. The probability is ${v} \\div {n} = {rat(Q(v, n))}$."),
             ("Эхлээд хөвгүүдийн нийт тоог нөхөөрэй.", "First fill in the total number of boys."), [eq(f"(({n}-{gt})-({yt}-{gy}))/{n}", Q(v, n))])


@E.kind("figure", 2, [(8, 4, 6, 6), (5, 3, 10, 2), (9, 6, 3, 12)])
def _(a, c, b, o):
    n = a + b + c + o
    v = Q(a + b, n)
    return P(f"Зураг дахь $A$ тойрог шатрын, $B$ тойрог волейболын дугуйланд явдаг сурагчдын тоог заана. Өөр ${o}$ сурагч эдгээрийн алинд нь ч явдаггүй. Санамсаргүйгээр дуудсан сурагч яг нэг дугуйланд явдаг байх магадлал хэд вэ?", f"In the picture, circle $A$ shows the pupils in the chess club and circle $B$ those in the volleyball club. Another ${o}$ pupils go to neither. A pupil is called at random. What is the probability that this pupil goes to exactly one club?",
             m(v), ws((Q(a + b, a + b + c), "wrong-total", ("Аль ч дугуйланд явдаггүй сурагчдыг нийт тоонд оруулаагүй байна.", "The pupils in neither club were left out of the total.")), (Q(a + b + c, n), "other-event", ("Хоёр дугуйланд хоёуланд нь явдаг сурагчдыг хасаагүй байна.", "The pupils in both clubs were not left out.")), (Q(c, n), "other-event", ("Энэ нь хоёуланд нь явдаг байх магадлал.", "That is the probability of being in both clubs.")), (Q(a, n), "one-stage", ("Зөвхөн шатрын дугуйланг тооцжээ.", "Only the chess club was used."))),
             (f"Нийт ${a} + {c} + {b} + {o} = {n}$ сурагч. Яг нэгд явдаг нь ${a} + {b} = {a + b}$. Магадлал ${rat(v)}$.", f"There are ${a} + {c} + {b} + {o} = {n}$ pupils. ${a} + {b} = {a + b}$ go to exactly one. The probability is ${rat(v)}$."),
             ("Голын тоо хоёр тойрогт хоёуланд нь багтана.", "The number in the middle is in both circles."), [eq(f"({a}+{b})/({a}+{b}+{c}+{o})", v)], fig=venn(a, c, b))


@E.kind("reverse", 2, [(10,), (9,), (11,)])
def _(s):
    k = sum(x + y >= s for x, y in DICE)
    v = Q(k, 36)
    L = (("Улаан шоо", "Цэнхэр шоо"), ("Red die", "Blue die"))
    return P(f"Улаан, цэнхэр хоёр шоо шидэв. Зургийн цэг бүр нэг үр дүнг заана. Хоёр тооны нийлбэр $s$ буюу түүнээс их байх магадлал ${rat(v)}$ бол $s$-ийг олоорой.", f"A red die and a blue die are rolled. Each point in the picture is one outcome. The probability that the sum is $s$ or more is ${rat(v)}$. Find $s$.",
             N(s), ws((s - 1, "neighbour"), (s + 1, "neighbour"), (k, "one-stage", ("Энэ нь таатай үр дүнгийн тоо.", "That is the number of favourable outcomes.")), (s - 2, "too-many", ("Энэ утгад таатай үр дүн хэтэрхий олон болно.", "With this value there are too many favourable outcomes.")), f=N),
             (f"$36 \\cdot {rat(v)} = {k}$ үр дүн таатай. Нийлбэр $12$-оос доош тоолбол ${' + '.join(str(13 - t) for t in range(12, s - 1, -1))} = {k}$ гарна. Тиймээс $s = {s}$.", f"$36 \\cdot {rat(v)} = {k}$ outcomes are favourable. Counting down from the sum $12$ gives ${' + '.join(str(13 - t) for t in range(12, s - 1, -1))} = {k}$. So $s = {s}$."),
             ("Нийлбэр $12$, $11$, $10$ тус бүр хэдэн цэгээр гарах вэ?", "How many points give the sum $12$, then $11$, then $10$?"), [eq(f"({'+'.join(str(int(x + y >= s)) for x, y in DICE)})/36", v)],
             fig=tuple(plane(x=(0, 7), y=(0, 7), points=DICE, xLabel=a, yLabel=b) for a, b in L))


@E.kind("modelling", 2, [(Q(2, 10), 3), (Q(3, 10), 4), (Q(1, 10), 5)])
def _(l, k):
    d = (1 - l) / (k + 1)
    v = k * d
    return P(f"Багийн дараагийн тоглолт хожил, тэнцээ, хожигдлын аль нэгээр дуусна. Хожигдох магадлал ${dec(l)}$. Хожих магадлал тэнцэх магадлалаас ${k}$ дахин их. Хожих магадлалыг аравтын бутархайгаар бичээрэй.", f"A team's next match ends in a win, a draw or a loss. The probability of a loss is ${dec(l)}$. A win is ${k}$ times as likely as a draw. Write the probability of a win as a decimal.",
             D_(v), ws((d, "other-event", ("Энэ нь тэнцэх магадлал.", "That is the probability of a draw.")), (1 - l, "other-event", ("Энэ нь хожих эсвэл тэнцэх магадлал.", "That is the probability of a win or a draw.")), (k * l if k * l < 1 else None, "wrong-total", ("Хожигдох магадлалаас биш, тэнцэх магадлалаас олон дахин их.", "The comparison is with a draw, not with a loss.")), (v - d, "wrong-total", ("Тэнцэх магадлалыг $x$ гээд нийлбэрийг $1$-тэй тэнцүүлээрэй.", "Call the draw $x$ and make the three probabilities add up to $1$.")), f=D_),
             (f"Тэнцэх магадлал $x$ бол $x + {k}x = 1 - {dec(l)} = {dec(1 - l)}$, $x = {dec(d)}$. Хожих нь ${k} \\cdot {dec(d)} = {dec(v)}$.", f"If a draw has probability $x$, then $x + {k}x = 1 - {dec(l)} = {dec(1 - l)}$ and $x = {dec(d)}$. A win has ${k} \\cdot {dec(d)} = {dec(v)}$."),
             ("Гурван магадлалын нийлбэр хэд вэ?", "What do the three probabilities add up to?"), [eq(f"{v} + {v}/{k} + {l}", 1)])


@E.kind("multi-step", 3, [(60, 4, 6), (50, 2, 5), (36, 3, 4)])
def _(n, a, b):
    from math import lcm
    x, y, z = n // a, n // b, n // lcm(a, b)
    k = x + y - z
    assert k == sum(t % a == 0 or t % b == 0 for t in range(1, n + 1))
    return P(f"$1$-ээс ${n}$ хүртэлх натурал тооноос нэгийг санамсаргүйгээр авав. Тэр тоо ${a}$, ${b}$ хоёрын дор хаяж нэгд нь хуваагдах магадлал хэд вэ?", f"One natural number from $1$ to ${n}$ is taken at random. What is the probability that it is divisible by at least one of ${a}$ and ${b}$?",
             m(Q(k, n)), ws((Q(x + y, n), "overlap"), (Q(z, n), "other-event", ("Энэ нь хоёуланд нь хуваагдах магадлал.", "That is the probability of being divisible by both.")), (Q(n - k, n), "opposite"), (Q(x, n), "one-stage", (f"Зөвхөн {W(a, 'dat')} хуваагдах тоог тоолжээ.", f"Only the numbers divisible by ${a}$ were counted.")), (Q(x + y - 2 * z, n), "other-event", ("Хоёуланд нь хуваагдах тоо ч бас тохирно.", "Numbers divisible by both also fit."))),
             (f"{W(a, 'dat')} хуваагдах ${x}$, {W(b, 'dat')} хуваагдах ${y}$, хоёуланд нь хуваагдах ${z}$ тоо бий. ${x} + {y} - {z} = {k}$. Магадлал ${rat(Q(k, n))}$.", f"${x}$ numbers are divisible by ${a}$, ${y}$ by ${b}$ and ${z}$ by both. ${x} + {y} - {z} = {k}$. The probability is ${rat(Q(k, n))}$."),
             ("Хоёуланд нь хуваагддаг тоо хоёр удаа тоологдоно.", "Numbers divisible by both get counted twice."), [eq(f"(floor({n}/{a})+floor({n}/{b})-floor({n}/{lcm(a, b)}))/{n}", Q(k, n))])


@E.kind("explain", 3, [("s",), ("a",), ("n",)])
def _(w):
    O = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}
    st = {"s": ("«$P(A) + P(B) = 1$ бол $B$ нь $A$ үзэгдлийн эсрэг үзэгдэл (гүйцээлт)». Энэ өгүүлбэр хэр үнэн бэ? Хариуд «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын аль тохирохыг бичээрэй.", "“If $P(A) + P(B) = 1$, then $B$ is the complement of $A$.” Is this true always, sometimes or never? Write one of these three words."),
          "a": ("$A$, $B$ үзэгдэл хараат бус, хоёулангийнх нь магадлал $0$-ээс их, $1$-ээс бага. «Хоёулаа болох магадлал $A$ үзэгдлийн магадлалаас бага». Энэ өгүүлбэр хэр үнэн бэ? Хариуд «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын аль тохирохыг бичээрэй.", "$A$ and $B$ are independent and both probabilities are greater than $0$ and less than $1$. “The probability that both happen is less than the probability of $A$.” Is this true always, sometimes or never? Write one of these three words."),
          "n": ("$A$, $B$ үзэгдэл зэрэг болох боломжгүй. «$P(A) + P(B) > 1$». Энэ өгүүлбэр хэр үнэн бэ? Хариуд «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын аль тохирохыг бичээрэй.", "$A$ and $B$ cannot happen together. “$P(A) + P(B) > 1$.” Is this true always, sometimes or never? Write one of these three words.")}[w]
    why = {"s": ("Шоонд «тэгш тоо» ба «сондгой тоо» бол эсрэг үзэгдэл. Харин «тэгш тоо» ба «$4$-өөс бага тоо»-ны магадлал тус бүр $\\frac{1}{2}$ ч эсрэг үзэгдэл биш, $2$ хоёуланд нь орно.", "On a die “even” and “odd” are complements. But “even” and “less than $4$” also have probability $\\frac{1}{2}$ each and are not complements, because $2$ is in both."),
           "a": ("$P(A) \\cdot P(B)$ үржвэрт $P(B) < 1$ тул үржвэр $P(A)$-аас бага.", "In the product $P(A) \\cdot P(B)$ we have $P(B) < 1$, so the product is less than $P(A)$."),
           "n": ("Зэрэг болохгүй бол аль нэг нь болох магадлал $P(A) + P(B)$. Магадлал $1$-ээс их байхгүй.", "If they cannot happen together, $P(A) + P(B)$ is the probability that one of them happens. A probability is never more than $1$.")}[w]
    ck = {"s": ["Eq(Rational(3,6)+Rational(3,6), 1)", "Ne(1+1+1+0+1+1, 6)"], "a": ["Rational(9,10)*Rational(9,10) < Rational(9,10)"], "n": ["Rational(3,6)+Rational(3,6) <= 1"]}[w]
    return P(*st, O[w], [(O[k], "wrong-claim") for k in "asn" if k != w] + [(("зөвхөн $P(A) = P(B)$ үед", "only when $P(A) = P(B)$"), "wrong-claim")], why,
             ("Магадлал нь өөр хэд хэдэн жишээ авч шалгаарай.", "Try several examples with different probabilities."), ck)


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Нийлмэл үзэгдэл", "Compound events"),
          ("Дараалсан үзэгдлийн магадлалыг үржүүлнэ. Буцааж тавихгүй бол бутархай шинэчлэгдэнэ.", "Multiply along a chain of events. If nothing is put back, update the fraction."),
          ("Хараат бус ба хамаарах үзэгдэл, «дор хаяж нэг» гэсэн үзэгдлийн магадлал олох.", "Find probabilities for independent and dependent events and for “at least one”."),
          ("«Дор хаяж нэг» гэвэл «нэг ч биш» магадлалыг $1$-ээс хасна.", "For “at least one”, subtract the probability of “none” from $1$."))


@G_.kind("direct", 1, [(5, 6, 4), (8, 5, 7), (9, 5, 4)])
def _(a, b, c):
    p, q, r = Q(a, 10), Q(b, 10), Q(c, 10)
    v = p * q * r
    return P(f"Замд гурван гэрлэн дохио бий. Ногоон гэрэл тааралдах магадлал нь дарааллаараа ${dec(p)}$, ${dec(q)}$, ${dec(r)}$. Дохионууд хараат бус ажилладаг. Гурвуулаа ногоон байх магадлалыг аравтын бутархайгаар бичээрэй.", f"There are three traffic lights on a road. The probabilities of meeting green are ${dec(p)}$, ${dec(q)}$ and ${dec(r)}$ in order. The lights work independently. Write the probability that all three are green as a decimal.",
             D_(v), ws((p * q, "one-stage", ("Гурав дахь дохиог тооцоогүй байна.", "The third light was not used.")), (q * r, "one-stage", ("Эхний дохиог тооцоогүй байна.", "The first light was not used.")), (1 - v, "opposite"), (min(p, q, r), "one-stage", ("Зөвхөн нэг дохиог тооцжээ.", "Only one light was used.")), f=D_),
             (f"${dec(p)} \\cdot {dec(q)} \\cdot {dec(r)} = {dec(v)}$.",) * 2, ("Дохионууд бие биедээ нөлөөлөхгүй.", "The lights do not affect one another."), [eq(f"Rational({a},10)*Rational({b},10)*Rational({c},10)", v)])


@G_.kind("figure", 2, [(5, 3), (4, 6), (3, 4)])
def _(a, b):
    n = a + b
    v = Q(2 * a * b, n * (n - 1))
    fr = lambda x, y: f"\\frac{{{x}}}{{{y}}}"
    return P(f"Уутанд $A$ үсэгтэй ${a}$, $B$ үсэгтэй ${b}$ бөмбөлөг бий. Хоёр бөмбөлгийг буцааж тавихгүйгээр дараалан сугална. Модны схемийн дутуу бутархайг бодож олоод, хоёр бөмбөлөг өөр үсэгтэй байх магадлалыг бичээрэй.", f"A bag holds ${a}$ marbles with the letter $A$ and ${b}$ with the letter $B$. Two marbles are drawn one after the other and not put back. Work out the missing fractions on the tree, then write only the probability that the two marbles have different letters.",
             m(v), ws((v / 2, "one-order"), (Q(2 * a * b, n * n), "not-updated"), (1 - v, "opposite"), (Q(a * (a - 1), n * (n - 1)), "other-event", ("Энэ нь хоёулаа $A$ байх магадлал.", "That is the probability of two marbles with $A$."))),
             (f"${fr(a, n)} \\cdot {fr(b, n - 1)} + {fr(b, n)} \\cdot {fr(a, n - 1)} = {rat(v)}$.",) * 2, ("Хоёр зам тохирно: эхлээд $A$ эсвэл эхлээд $B$.", "Two paths fit: $A$ first or $B$ first."), [eq(f"1 - Rational({a}*{a - 1} + {b}*{b - 1}, {n}*{n - 1})", v)],
             fig=tree((f"{a}/{n}", "?"), ((f"{a - 1}/{n - 1}", "?"), ("?", f"{b - 1}/{n - 1}"))))


@G_.kind("multi-step", 2, [(6,), (4,), (7,)])
def _(a):
    p = Q(a, 10)
    q = 1 - p
    v = 1 - q ** 3
    return P(f"Сагсан бөмбөгчин нэг шидэлтээ ${dec(p)}$ магадлалтай оруулдаг. Шидэлтүүд хараат бус. Гурван шидэлтийн дор хаяж нэг нь орох магадлалыг аравтын бутархайгаар бичээрэй.", f"A basketball player scores on each shot with probability ${dec(p)}$, and the shots are independent. Write the probability that at least one of three shots goes in as a decimal.",
             D_(v), ws((q ** 3, "opposite", ("Энэ нь нэг ч орохгүй байх магадлал.", "That is the probability that none goes in.")), (1 - p ** 3, "other-event", ("Энэ нь дор хаяж нэгийг алдах магадлал.", "That is the probability of at least one miss.")), (p ** 3, "other-event", ("Энэ нь гурвуулаа орох магадлал.", "That is the probability that all three go in.")), (3 * p * q * q, "other-event", ("Энэ нь яг нэг орох магадлал.", "That is the probability that exactly one goes in.")), f=D_),
             (f"Нэг ч орохгүй байх магадлал ${dec(q)} \\cdot {dec(q)} \\cdot {dec(q)} = {dec(q ** 3)}$. $1 - {dec(q ** 3)} = {dec(v)}$.", f"The probability that none goes in is ${dec(q)} \\cdot {dec(q)} \\cdot {dec(q)} = {dec(q ** 3)}$. $1 - {dec(q ** 3)} = {dec(v)}$."),
             ("«Нэг ч орохгүй» үзэгдлээс эхлээрэй.", "Start with “none goes in”."), [eq(f"1-(1-Rational({a},10))**3", v)])


@G_.kind("compare", 2, [(3, 3), (5, 2), (4, 2)])
def _(r, b):
    n = r + b
    d = Q(2 * r * b, n * (n - 1))
    s = 1 - d
    v = max(d, s)
    name = ("өөр өнгөтэй", "different colours") if d > s else ("ижил өнгөтэй", "the same colour")
    return P(f"Хайрцагт ${r}$ хар, ${b}$ цагаан оймс бий. Харалгүйгээр хоёр оймс зэрэг авав. Ижил өнгөтэй байх, өөр өнгөтэй байх хоёрын аль нь илүү магадлалтай вэ? Илүү магадлалтайнх нь магадлалыг бичээрэй.", f"A box holds ${r}$ black and ${b}$ white socks. Two socks are taken at once without looking. Is it more likely that they have the same colour or different colours? Write the probability of the more likely one.",
             m(v), ws((1 - v, "opposite", ("Энэ нь магадлал багатай нь.", "That is the less likely one.")), (Q(max(2 * r * b, r * r + b * b), n * n), "not-updated"), (d / 2, "one-order"), (Q(r, n), "one-stage", ("Зөвхөн нэг оймсыг тооцжээ.", "Only one sock was used."))),
             (f"Өөр өнгө: $\\frac{{2 \\cdot {r} \\cdot {b}}}{{{n} \\cdot {n - 1}}} = {rat(d)}$. Ижил өнгө: $1 - {rat(d)} = {rat(s)}$. {name[0].capitalize()} байх нь илүү магадлалтай.", f"Different colours: $\\frac{{2 \\cdot {r} \\cdot {b}}}{{{n} \\cdot {n - 1}}} = {rat(d)}$. The same colour: $1 - {rat(d)} = {rat(s)}$. {name[1][0].upper() + name[1][1:]} {'is' if s > d else 'are'} more likely."),
             ("Нэгийг нь олбол нөгөө нь эсрэг үзэгдэл тул $1$-ээс хасаж олно.", "Find one of them. The other is its complement, so subtract from $1$."), [eq(f"Max(Rational(2*{r}*{b},{n}*{n - 1}), 1-Rational(2*{r}*{b},{n}*{n - 1}))", v)])


@G_.kind("reverse", 2, [(91,), (64,), (84,)])
def _(t):
    T = Q(t, 100)
    q = {91: Q(3, 10), 64: Q(6, 10), 84: Q(4, 10)}[t]
    v = 1 - q
    return P(f"Харваач хоёр сум харвана. Сум бүр байг ижил магадлалтай онох ба харвалтууд хараат бус. Дор хаяж нэг сум онох магадлал ${dec(T)}$. Нэг сум байг онох магадлалыг аравтын бутархайгаар бичээрэй.", f"An archer shoots two arrows. Each hits the target with the same probability, and the shots are independent. The probability of at least one hit is ${dec(T)}$. Write the probability that a single arrow hits as a decimal.",
             D_(v), ws((q, "opposite", ("Энэ нь нэг сум алдах магадлал.", "That is the probability that one arrow misses.")), (T / 2, "added-stages", ("Хагаслаж болохгүй. Хоёулаа алдах магадлалаас эхэлнэ.", "Halving does not work. Start with the probability that both miss.")), (1 - T, "opposite", ("Энэ нь хоёулаа алдах магадлал.", "That is the probability that both miss.")), f=D_),
             (f"Хоёулаа алдах магадлал $1 - {dec(T)} = {dec(1 - T)} = {dec(q)} \\cdot {dec(q)}$. Нэг сум алдах нь ${dec(q)}$, онох нь $1 - {dec(q)} = {dec(v)}$.", f"Both miss with probability $1 - {dec(T)} = {dec(1 - T)} = {dec(q)} \\cdot {dec(q)}$. One arrow misses with ${dec(q)}$ and hits with $1 - {dec(q)} = {dec(v)}$."),
             ("Хоёр сум хоёулаа алдах магадлал хэд вэ?", "What is the probability that both arrows miss?"), [eq(f"1-(1-{v})**2", T)])


@G_.kind("figure", 3, [(60, 24, 20), (50, 20, 15), (80, 32, 30)])
def _(n, a, b):
    v = Q(a * b, n)
    assert v.q == 1
    T = [table([h, y, x, t], [[g, "?", "…", f"${a}$"], [o, "…", "…", "…"], [t, f"${b}$", "…", f"${n}$"]]) for h, y, x, t, g, o in (("Сурагч", "Дугуйтай", "Дугуйгүй", "Нийт", "Охин", "Хүү"), ("Pupils", "Has a bicycle", "No bicycle", "Total", "Girls", "Boys"))]
    return P(f"Санамсаргүйгээр дуудсан сурагч охин байх, дугуйтай байх хоёр үзэгдэл хараат бус. Хэдэн охин дугуйтай вэ?{T[0]}", f"A pupil is called at random. Being a girl and having a bicycle are independent events. How many girls have a bicycle?{T[1]}",
             m(v), ws((Q(b, 2) if b % 2 == 0 else None, "wrong-total", ("Охид ба хөвгүүдийн тоо тэнцүү биш.", "The numbers of girls and boys are not equal.")), (b - v, "other-event", ("Энэ нь дугуйтай хөвгүүдийн тоо.", "That is the number of boys with a bicycle.")), (a - v, "other-event", ("Энэ нь дугуйгүй охидын тоо.", "That is the number of girls without a bicycle.")), (a - b, "added-stages", ("Хасах биш, магадлалуудыг үржүүлнэ.", "Multiply the probabilities instead of subtracting."))),
             (f"$\\frac{{{a}}}{{{n}}} \\cdot \\frac{{{b}}}{{{n}}} = \\frac{{x}}{{{n}}}$, $x = \\frac{{{a} \\cdot {b}}}{{{n}}} = {v}$.",) * 2, ("Хараат бус бол хоёулаа болох магадлал нь үржвэр.", "For independent events the probability of both is the product."), [eq(f"({v}/{n})", f"Rational({a},{n})*Rational({b},{n})")])


@G_.kind("multi-step", 3, [(5, 3), (4, 2), (6, 4)])
def _(n, k):
    fr = [Q(n - 1 - i, n - i) for i in range(k - 1)] + [Q(1, n - k + 1)]
    s = " \\cdot ".join(f"\\frac{{{n - 1 - i}}}{{{n - i}}}" for i in range(k - 1)) + f" \\cdot \\frac{{1}}{{{n - k + 1}}}"
    o = {2: ("хоёр дахь", "second"), 3: ("гурав дахь", "third"), 4: ("дөрөв дэх", "fourth")}[k]
    return P(f"Ижил харагдах ${n}$ түлхүүрийн зөвхөн нэг нь хаалгыг онгойлгоно. Дорж түлхүүрүүдийг санамсаргүйгээр нэг нэгээр нь туршиж, таараагүйг нь тусад нь тавина. Хаалга яг {o[0]} оролдлогоор онгойх магадлал хэд вэ?", f"Only one of ${n}$ keys that look alike opens a door. Dorj tries the keys one by one at random and puts aside each key that does not fit. What is the probability that the door opens exactly on the {o[1]} try?",
             m(Q(1, n)), ws((Q(1, n - k + 1), "one-stage", ("Өмнөх оролдлогууд бүтэлгүйтэх магадлалыг тооцоогүй байна.", "The probability that the earlier tries fail was not used.")), (Q((n - 1) ** (k - 1), n ** k), "not-updated", ("Таараагүй түлхүүрийг дахин туршихгүй тул тоо нь цөөрнө.", "A key that failed is not tried again, so fewer are left.")), (Q(k, n), "other-event", ("Энэ нь тэр оролдлого хүртэл (түүнийг оруулаад) онгойсон байх магадлал.", "That is the probability that it opens on that try or earlier.")), (Q(n - 1, n), "opposite")),
             (f"${s} = {rat(Q(1, n))}$. Зөв түлхүүр дарааллын байр бүрд адил боломжтой.", f"${s} = {rat(Q(1, n))}$. The right key is equally likely to be in any place in the order."),
             ("Эхний оролдлогууд бүтэхгүй, дараагийнх нь бүтэх ёстой.", "The first tries must fail and the next must work."), [eq("*".join(f"({x})" for x in fr), Q(1, n))])


@G_.kind("reverse", 3, [("coin", Q(1, 2), 95, 5), ("die", Q(1, 6), 50, 4), ("spin", Q(1, 3), 70, 3)])
def _(w, p, t, n):
    T, q = Q(t, 100), 1 - p
    assert 1 - q ** n > T > 1 - q ** (n - 1)
    st = {"coin": ("Зоосыг хамгийн цөөндөө хэдэн удаа шидвэл дор хаяж нэг удаа сүлдтэй тал буух магадлал", "What is the smallest number of coin tosses for which the probability of at least one head is"),
          "die": ("Шоог хамгийн цөөндөө хэдэн удаа шидвэл дор хаяж нэг удаа $6$ буух магадлал", "What is the smallest number of rolls of a die for which the probability of at least one $6$ is"),
          "spin": ("Гурван тэнцүү хэсгийн нэг нь улаан эргэгчийг хамгийн цөөндөө хэдэн удаа эргүүлбэл дор хаяж нэг удаа улаан гарах магадлал", "A spinner has three equal sectors and one is red. What is the smallest number of spins for which the probability of at least one red is")}[w]
    a, b = q ** (n - 1), q ** n
    return P(f"{st[0]} ${dec(T)}$-{'гоос' if t == 70 else 'аас'} их болох вэ?", f"{st[1]} greater than ${dec(T)}$?",
             N(n), ws((n - 1, "too-few"), (n + 1, "too-many"), (n + 2, "too-many"), f=N),
             (f"Нэг ч гарахгүй байх магадлал $1 - {dec(T)} = {dec(1 - T)}$-аас бага болох ёстой. ${n - 1}$ удаад ${rat(a)}$ хангалттай бага биш, ${n}$ удаад ${rat(b)}$ хангалттай бага.", f"The probability of none must be less than $1 - {dec(T)} = {dec(1 - T)}$. After ${n - 1}$ tries it is ${rat(a)}$, not small enough. After ${n}$ tries it is ${rat(b)}$, small enough."),
             ("Нэг ч гарахгүй байх магадлалыг $1$, $2$, $3$ гэх мэт удаад бодоорой.", "Work out the probability of none for $1$, $2$, $3$ and so on."), [f"1-({q})**{n} > {T}", f"1-({q})**{n - 1} < {T}"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолтын алдааг олж, зөв хариуг бичнэ.", "Find the mistake in the working and write the right answer."),
         ("Тоолол, магадлалын түгээмэл алдааг таньж засах.", "Recognise and correct common mistakes in counting and probability."),
         ("Дараалал чухал уу? Давхар тоолсон уу? Нийт ба таатайг нэг аргаар тоолсон уу?", "Does order matter? Was something counted twice? Were both counts made in the same way?"))


@G.kind("find-the-mistake", 1, [(9, 3), (8, 2), (10, 3)])
def _(n, k):
    a, v = perm(n, k), comb(n, k)
    return P(f"${n}$ сурагчаас мод тарих ${k}$ хүнийг томилно. Тэд ижил ажил хийнэ. Бат аргын тоог ${dn(n, k)} = {a}$ гэж олжээ. Алдааг засаж, зөв тоог бичээрэй.", f"${k}$ of ${n}$ pupils are named to plant trees. They all do the same work. Bat found ${dn(n, k)} = {a}$ ways. Correct the mistake and write the right number.",
             N(v), ws((a, "order-counted"), (a // k if k > 2 else None, "order-counted", (f"Нэг бүлэг ${k}$ биш, ${k}! = {fa(k)}$ дараалалтай.", f"One group has ${k}! = {fa(k)}$ orders, not ${k}$.")), (n * k, "times-not-power"), (n ** k, "repeats-counted"), f=N),
             (f"Бат бүлэг бүрийг ${k}! = {fa(k)}$ удаа тоолжээ: ${a} \\div {fa(k)} = {v}$.", f"Bat counted each group ${k}! = {fa(k)}$ times: ${a} \\div {fa(k)} = {v}$."),
             ("Нэг хэсэг хүнийг өөр дарааллаар нэрлэвэл өөр бүлэг болох уу?", "If the same people are named in another order, is it a different group?"), [eq(f"ff({n},{k})/factorial({k})", v)])


@G.kind("find-the-mistake", 1, [(6, 3), (8, 4), (6, 2)])
def _(a, b):
    c = a // b
    v = perm(a, a - b)
    return P(f"Сараа $\\frac{{{a}!}}{{{b}!}} = {c}! = {fa(c)}$ гэж бодов. Алдааг засаж, зөв утгыг бичээрэй.", f"Saraa wrote $\\frac{{{a}!}}{{{b}!}} = {c}! = {fa(c)}$. Correct the mistake and write the right value.",
             N(v), ws((fa(c), "factorial-cancel"), (fa(a - b), "factorial-cancel", ("Факториалуудыг хуваахад тоонуудыг нь хасаж болохгүй.", "Dividing factorials does not mean subtracting the numbers.")), (v // (b + 1), "one-stage", (f"Үржигдэхүүн ${b + 1}$ дутуу байна.", f"The factor ${b + 1}$ is missing.")), (c, "factorial-cancel"), f=N),
             (f"${a}! = {dn(a, a - b)} \\cdot {b}!$ тул ${b}!$ хураагдаж, ${dn(a, a - b)} = {v}$ үлдэнэ.", f"${a}! = {dn(a, a - b)} \\cdot {b}!$, so ${b}!$ cancels and ${dn(a, a - b)} = {v}$ is left."),
             (f"${a}!$-ийг ${b}!$ хүртэл задалж бичээрэй.", f"Write out ${a}!$ as far as ${b}!$."), [eq(f"factorial({a})/factorial({b})", v)])


@G.kind("find-the-mistake", 2, [(2,), (3,), (4,)])
def _(k):
    a, v = perm(10, k), 9 * perm(9, k - 1)
    return P(f"Дорж бүх цифр нь өөр {KW[k][0]} оронтой тоо ${dn(10, k)} = {a}$ ширхэг гэж тоолжээ. Алдааг засаж, зөв тоог бичээрэй.", f"Dorj counted ${dn(10, k)} = {a}$ {KW[k][1]}-digit numbers with all digits different. Correct the mistake and write the right number.",
             N(v), ws((a, "zero-first"), (perm(9, k), "zero-never"), (9 * 10 ** (k - 1), "repeats-counted"), (10 ** k, "repeats-counted", ("Давталт болохгүй, эхний цифр $0$ байж болохгүй гэсэн хоёр нөхцөлийг тооцоогүй байна.", "Two conditions were left out: no digit is repeated and the first digit is not $0$.")), f=N),
             (f"Эхний цифр $0$ байж болохгүй: $9$ сонголт. Хоёр дахь оронд $0$ нэмэгдэж, мөн $9$ сонголт байна: $9 \\cdot {dn(9, k - 1)} = {v}$.", f"The first digit cannot be $0$, so it has $9$ choices. In the second place $0$ is allowed and there are again $9$: $9 \\cdot {dn(9, k - 1)} = {v}$."),
             ("Доржийн тоолсон бичлэгүүд дунд $0$-ээр эхэлсэн нь бий юу?", "Do some of the strings Dorj counted begin with $0$?"), [eq(f"ff(10,{k}) - ff(9,{k}-1)", v)])


@G.kind("find-the-mistake", 2, [("coin", 2, 2), ("spin", 5, 2), ("die", 6, 3)])
def _(w, d, n):
    p = Q(1, d)
    v = 1 - (1 - p) ** n
    st = {"coin": ("Зоосыг хоёр удаа шидэхэд дор хаяж нэг удаа сүлдтэй тал буух", "at least one head in two tosses of a coin"), "spin": ("Таван тэнцүү хэсгийн нэг нь улаан эргэгчийг хоёр удаа эргүүлэхэд дор хаяж нэг удаа улаан гарах", "at least one red in two spins of a spinner with five equal sectors, one of them red"), "die": ("Шоог гурван удаа шидэхэд дор хаяж нэг удаа $6$ буух", "at least one $6$ in three rolls of a die")}[w]
    s = " + ".join([rat(p)] * n)
    q = " \\cdot ".join([rat(1 - p)] * n)
    return P(f"{st[0]} магадлалыг Марал ${s} = {rat(n * p)}$ гэж бодов. Алдааг засаж, зөв магадлалыг олоорой.", f"Maral gave ${s} = {rat(n * p)}$ as the probability of {st[1]}. Correct the mistake and find the right probability.",
             m(v), ws((n * p, "overlap", ("Нэгээс олон удаа гарах тохиолдол давхар тоологджээ.", "The cases where it happens more than once were counted more than once.")), ((1 - p) ** n, "opposite", ("Энэ нь нэг ч удаа гарахгүй байх магадлал.", "That is the probability that it never happens.")), (p ** n, "other-event", ("Энэ нь бүх удаад гарах магадлал.", "That is the probability that it happens every time.")), (n * p * (1 - p) ** (n - 1), "other-event", ("Энэ нь яг нэг удаа гарах магадлал.", "That is the probability that it happens exactly once."))),
             (f"Эдгээр үзэгдэл зэрэг болж чадах тул шууд нэмж болохгүй. $1 - {q} = 1 - {rat((1 - p) ** n)} = {rat(v)}$.", f"These events can happen together, so they cannot simply be added. $1 - {q} = 1 - {rat((1 - p) ** n)} = {rat(v)}$."),
             ("Шидэлтийн тоог нэмсээр байвал Маралын аргаар магадлал $1$-ээс давах уу?" if w != "spin" else "Эргүүлэх тоог нэмсээр байвал Маралын аргаар магадлал $1$-ээс давах уу?", "What would Maral's method give for many more tries? Could it pass $1$?"), [eq(f"1-(1-{p})**{n}", v)])


@G.kind("find-the-mistake", 2, [(7,), (8,), (6,)])
def _(a):
    p = Q(a, 10)
    q = 1 - p
    v = 2 * p * q
    return P(f"Хаалгач торгуулийн цохилтыг ${dec(p)}$ магадлалтай хаадаг. Цохилтууд хараат бус. Хоёр цохилтоос яг нэгийг хаах магадлалыг Тэмүүлэн ${dec(p)} \\cdot {dec(q)} = {dec(p * q)}$ гэж бодов. Алдааг засаж, зөв магадлалыг аравтын бутархайгаар бичээрэй.", f"A goalkeeper saves a penalty with probability ${dec(p)}$, and the kicks are independent. For saving exactly one of two kicks Temuulen wrote ${dec(p)} \\cdot {dec(q)} = {dec(p * q)}$. Correct the mistake and write the right probability as a decimal.",
             D_(v), ws((p * q, "one-order"), (p * p, "other-event", ("Энэ нь хоёуланг нь хаах магадлал.", "That is the probability of saving both.")), (1 - q * q, "other-event", ("Энэ нь дор хаяж нэгийг хаах магадлал.", "That is the probability of saving at least one.")), (q * q, "other-event", ("Энэ нь нэгийг ч хаахгүй байх магадлал.", "That is the probability of saving neither.")), f=D_),
             (f"Эхнийхийг эсвэл хоёр дахийг нь хааж болно: ${dec(p)} \\cdot {dec(q)} + {dec(q)} \\cdot {dec(p)} = {dec(v)}$.", f"He can save the first or the second: ${dec(p)} \\cdot {dec(q)} + {dec(q)} \\cdot {dec(p)} = {dec(v)}$."),
             ("Аль цохилтыг хаасан бэ? Хэдэн тохиолдол бий вэ?", "Which kick was saved? How many cases are there?"), [eq(f"1-({p})**2-({q})**2", v)])


@G.kind("find-the-mistake", 3, [(5, 4), (3, 5), (4, 6)])
def _(g, b):
    n = g + b
    c = comb(g, 2)
    v = Q(c, comb(n, 2))
    return P(f"${g}$ охин, ${b}$ хүүгээс хоёр хүнийг сугалаагаар зэрэг тодруулна. Хоёулаа охин байх магадлалыг Билгүүн $\\frac{{{c}}}{{{n} \\cdot {n - 1}}}$ гэж бичив: хүртвэр нь охидын хосын тоо. Алдааг засаж, зөв магадлалыг олоорой.", f"Two people are drawn by lot at once from ${g}$ girls and ${b}$ boys. For the probability that both are girls Bilguun wrote $\\frac{{{c}}}{{{n} \\cdot {n - 1}}}$, with the number of pairs of girls on top. Correct the mistake and find the right probability.",
             m(v), ws((Q(c, n * (n - 1)), "mixed-count"), (Q(g * g, n * n), "not-updated"), (Q(2, n), "wrong-total", ("Нийт хосын тоог буруу тоолжээ. Бүх хүнээс хэдэн хос гарахыг олоорой.", "The number of all pairs is wrong. Find how many pairs can be made from all the people.")), (Q(g, n), "one-stage", ("Зөвхөн нэг хүнийг тооцжээ.", "Only one person was used."))),
             (f"Хуваарьт хос бүр хоёр дарааллаар тоологджээ. Нийт хос ${cf(n, 2)} = {comb(n, 2)}$. Магадлал ${c} \\div {comb(n, 2)} = {rat(v)}$.", f"The bottom counts each pair in two orders. There are ${cf(n, 2)} = {comb(n, 2)}$ pairs. The probability is ${c} \\div {comb(n, 2)} = {rat(v)}$."),
             ("Хүртвэрт дарааллыг тооцсон уу? Хуваарьт тооцсон уу?", "Does the top count order? Does the bottom?"), [eq(f"binomial({g},2)/binomial({n},2)", v), eq(f"Rational({g},{n})*Rational({g - 1},{n - 1})", v)])


@G.kind("find-the-mistake", 3, [(2, 5), (3, 4), (4, 5)])
def _(g, b):
    n = g + b
    w = g * comb(n - 1, 2)
    t, z = comb(n, 3), comb(b, 3)
    v = t - z
    return P(f"${g}$ охин, ${b}$ хүүгээс ижил үүрэгтэй гурван хүний баг бүрдүүлнэ. Багт дор хаяж нэг охин байх ёстой. Мөнхөө эхлээд нэг охин, дараа нь үлдсэн хүмүүсээс хоёрыг авч ${g} \\cdot {comb(n - 1, 2)} = {w}$ гэж тоолжээ. Тэр зарим багийг давхар тоолсон. Зөв тоог олоорой.", f"A team of three people with equal roles is formed from ${g}$ girls and ${b}$ boys. It must have at least one girl. Munkhuu took one girl first and then two of the people left: ${g} \\cdot {comb(n - 1, 2)} = {w}$. Some teams were counted more than once. Find the right number.",
             N(v), ws((w, "overlap", ("Хоёр буюу түүнээс олон охинтой багийг давхар тоолжээ.", "Teams with two or more girls were counted more than once.")), (t, "no-condition"), (z, "opposite-count"), (g * comb(b, 2), "one-stage", ("Энэ нь яг нэг охинтой багийн тоо.", "That is the number of teams with exactly one girl.")), f=N),
             (f"Нийт ${cf(n, 3)} = {t}$ баг. Охингүй нь ${cf(b, 3)} = {z}$. ${t} - {z} = {v}$.", f"There are ${cf(n, 3)} = {t}$ teams in all and ${cf(b, 3)} = {z}$ without a girl. ${t} - {z} = {v}$."),
             ("Охингүй багийг тоолж, нийтээс хасаарай.", "Count the teams without a girl and subtract."), [eq(f"binomial({n},3)-binomial({b},3)", v), eq(f"binomial({g},1)*binomial({b},2)+binomial({g},2)*{b}+binomial({g},3)", v)])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Тооллоор магадлал олох", "Probability by counting"),
         ("Нийт ба таатай үр дүнг нэг аргаар тоолж, харьцааг нь авна.", "Count all outcomes and favourable outcomes in the same way and take their ratio."),
         ("Тооллын зарчим, сэлгэмэл, хэсэглэлийг магадлалтай хослуулах.", "Combine the counting principle, permutations and combinations with probability."),
         ("Дарааллыг тооцох эсэхээ эхлээд шийдэж, хоёр тоололд хоёуланд нь баримтална.", "Decide first whether to count order, and keep to it in both counts."))


@H.kind("figure", 2, [(5,), (6,), (8,)])
def _(n):
    t = comb(n, 2)
    v = Q(t - n, t)
    return P(f"Зурагт ${n}$ талтай олон өнцөгт өгөв. Оройнуудаас нь хоёрыг санамсаргүйгээр авч хэрчмээр холбоно. Энэ хэрчим диагональ байх магадлал хэд вэ?", f"The picture shows a polygon with ${n}$ sides. Two of its vertices are taken at random and joined by a segment. What is the probability that the segment is a diagonal?",
             m(v), ws((1 - v, "opposite", ("Энэ нь тал байх магадлал.", "That is the probability of a side.")), (Q(t - n, n * (n - 1)), "mixed-count"), (Q(n - 2, n), "wrong-total", ("Эхний оройн дараа өөрөөс нь бусад оройг л тоолно.", "After the first vertex only the others can be taken.")), (Q(1, t), "one-stage", ("Зөвхөн нэг диагоналийг тоолжээ.", "Only one diagonal was counted."))),
             (f"Нийт ${cf(n, 2)} = {t}$ хэрчим. ${n}$ нь тал, ${t} - {n} = {t - n}$ нь диагональ. Магадлал ${rat(v)}$.", f"There are ${cf(n, 2)} = {t}$ segments. ${n}$ are sides and ${t} - {n} = {t - n}$ are diagonals. The probability is ${rat(v)}$."),
             ("Хоёр оройг холбосон хэрчим тал эсвэл диагональ байна.", "A segment joining two vertices is a side or a diagonal."), [eq(f"(binomial({n},2)-{n})/binomial({n},2)", v)], fig=ring(n, True))


@H.kind("multi-step", 2, [(5,), (6,), (7,)])
def _(n):
    v = Q(2, n)
    f = 2 * fa(n - 1)
    return P(f"${n}$ найз нэг эгнээний ${n}$ суудалд санамсаргүйгээр суув. Тэдний дунд Ану, Бат хоёр бий. Ану, Бат зэрэгцэж суух магадлал хэд вэ?", f"${n}$ friends sit down at random in a row of ${n}$ seats. Anu and Bat are among them. What is the probability that Anu and Bat sit next to each other?",
             m(v), ws((Q(1, n), "one-order", ("Ану, Бат хоёр байраа сольж болно.", "Anu and Bat can swap seats.")), (1 - v, "opposite"), (Q(2, fa(n)), "one-stage", ("Бусад найзын байрлал, хосын байрыг тооцоогүй байна.", "The other friends and the place of the pair were not counted.")), (Q(1, comb(n, 2)), "one-stage", ("Зэргэлдээ суудлын зөвхөн нэг хосыг тоолжээ.", "Only one pair of neighbouring seats was counted."))),
             (f"Хосыг нэг багц гэвэл ${n - 1}!$ дараалал, дотроо $2$ янз: $\\frac{{2 \\cdot {n - 1}!}}{{{n}!}} = \\frac{{2}}{{{n}}}{'' if v.q == n else f' = {rat(v)}'}$.", f"Take the pair as one block: ${n - 1}!$ orders, with $2$ inside the block. $\\frac{{2 \\cdot {n - 1}!}}{{{n}!}} = \\frac{{2}}{{{n}}}{'' if v.q == n else f' = {rat(v)}'}$."),
             ("Ану, Бат хоёрыг нэг багц гэж үзээрэй.", "Treat Anu and Bat as one block."), [eq(f"2*factorial({n}-1)/factorial({n})", v)])


@H.kind("modelling", 2, [(12, 3), (7, 3), (7, 4)])
def _(d, k):
    v = Q(perm(d, k), d ** k)
    w, we = ("сар", "month") if d == 12 else ("гараг", "day of the week")
    return P(f"{KW[k][0].capitalize()} найз тус бүр ${d}$ {'сарын' if d == 12 else 'гарагийн'} аль нэгэнд төрсөн. Бүх {w} адил боломжтой, хүмүүсийн төрсөн {w} бие биеэсээ хамаарахгүй гэж үзнэ. Бүгд өөр өөр {'сард' if d == 12 else 'гарагт'} төрсөн байх магадлал хэд вэ?", f"Each of {KW[k][1]} friends was born {'in one of the' if d == 12 else 'on one of the'} ${d}$ {'months' if d == 12 else 'days of the week'}. Suppose that every {we} is equally likely and that the friends do not affect one another. What is the probability that no two of them were born {'in the same month' if d == 12 else 'on the same day of the week'}?",
             m(v), ws((1 - v, "opposite"), (Q(comb(d, k), d ** k), "mixed-count"), (Q(1, d ** k), "one-stage", ("Зөвхөн нэг таатай үр дүнг тоолжээ.", "Only one favourable result was counted.")), (Q(k, d), "times-not-power")),
             (f"Нийт ${pw(d, k)} = {d ** k}$, таатай ${dn(d, k)} = {perm(d, k)}$ үр дүн. Магадлал ${rat(v)}$.", f"There are ${pw(d, k)} = {d ** k}$ results in all and ${dn(d, k)} = {perm(d, k)}$ are favourable. The probability is ${rat(v)}$."),
             ("Нэг хүний дараа дараагийнхад нь хэдэн сонголт үлдэх вэ?", "After one person, how many choices are left for the next?"), [eq(f"ff({d},{k})/{d}**{k}", v)])


@H.kind("figure", 3, [(4, 3), (5, 2), (3, 3)])
def _(a, b):
    x, y, t = comb(a, 2) * b, a * comb(b, 2), comb(a + b, 3)
    k = x + y
    v = Q(k, t)
    return P("Зурагт хоёр параллель шулуун дээр цэгүүд тэмдэглэжээ. Эдгээр цэгээс гурвыг санамсаргүйгээр авна. Авсан гурван цэг гурвалжны орой болох магадлал хэд вэ?", "Points are marked on two parallel lines. Three of these points are taken at random. What is the probability that they are the vertices of a triangle?",
             m(v), ws((1 - v, "opposite", ("Энэ нь гурван цэг нэг шулуун дээр байх магадлал.", "That is the probability that the three points are on one line.")), (Q(x, t), "one-stage", ("Хоёр орой нь доод шулуун дээр байх гурвалжныг орхижээ.", "Triangles with two vertices on the lower line were left out.")), (Q(y, t), "one-stage", ("Хоёр орой нь дээд шулуун дээр байх гурвалжныг орхижээ.", "Triangles with two vertices on the upper line were left out.")), (Q(k, perm(a + b, 3)), "mixed-count")),
             (f"Нийт ${cf(a + b, 3)} = {t}$ янзаар гурван цэг авч болно. Дээд шулуунаас хоёр, доодоос нэг: ${comb(a, 2)} \\cdot {b} = {x}$. Дээдээс нэг, доодоос хоёр: ${a} \\cdot {comb(b, 2)} = {y}$. Магадлал $({x} + {y}) \\div {t} = {rat(v)}$.", f"There are ${cf(a + b, 3)} = {t}$ sets of three. Two from the upper line and one from the lower: ${comb(a, 2)} \\cdot {b} = {x}$. One from the upper and two from the lower: ${a} \\cdot {comb(b, 2)} = {y}$. The probability is $({x} + {y}) \\div {t} = {rat(v)}$."),
             ("Гурван цэг хэзээ гурвалжин үүсгэхгүй вэ?", "When do three points not make a triangle?"), [eq(f"1-(binomial({a},3)+binomial({b},3))/binomial({a}+{b},3)", v)], fig=two_lines(a, b))


@H.kind("modelling", 3, [(8,), (9,), (10,)])
def _(n):
    t, k = comb(n, 3), 3 * (n - 3)
    v = Q(k, t)
    return P(f"Сугалааны тасалбар дээр $1$-ээс ${n}$ хүртэлх тооноос гурван өөр тоог тэмдэглэнэ. Дараа нь машин мөн гурван өөр тоог санамсаргүйгээр гаргана. Дараалал хамаагүй. Яг хоёр тоо таарах магадлал хэд вэ?", f"On a lottery ticket you mark three different numbers from $1$ to ${n}$. Then a machine draws three different numbers at random. Order does not matter. What is the probability that exactly two numbers match?",
             m(v), ws((Q(3, t), "one-stage", ("Таараагүй гурав дахь тоог авах аргыг тооцоогүй байна.", "The ways to draw the third number, the one that does not match, were not counted.")), (Q(1, t), "other-event", ("Энэ нь гурвуулаа таарах магадлал.", "That is the probability that all three match.")), (Q(k, perm(n, 3)), "mixed-count"), (Q(k + 1, t), "other-event", ("Гурвуулаа таарах тохиолдлыг ч оруулжээ.", "The case where all three match was included too."))),
             (f"Нийт ${cf(n, 3)} = {t}$. Тэмдэглэсэн гурваас хоёр нь $3$ янзаар, үлдсэн {W(n - 3, 'abl')} нэг нь ${n - 3}$ янзаар гарна: $3 \\cdot {n - 3} = {k}$. Магадлал ${rat(v)}$.", f"There are ${cf(n, 3)} = {t}$ draws. Two of the three marked numbers can come in $3$ ways and one of the other ${n - 3}$ in ${n - 3}$ ways: $3 \\cdot {n - 3} = {k}$. The probability is ${rat(v)}$."),
             ("Гарсан тооны хоёр нь тэмдэглэсэн, нэг нь тэмдэглээгүй байх ёстой.", "Two of the numbers drawn are marked and one is not."), [eq(f"binomial(3,2)*binomial({n}-3,1)/binomial({n},3)", v)])


@H.kind("multi-step", 3, [(10, 3, 2), (8, 2, 3), (9, 3, 3)])
def _(n, f, k):
    t, z = comb(n, k), comb(n - f, k)
    v = 1 - Q(z, t)
    ex = Q(f * comb(n - f, k - 1), t)
    return P(f"Хайрцагт ${n}$ чийдэн байгаагийн ${f}$ нь гэмтэлтэй. Шалгагч ${k}$ чийдэнг санамсаргүйгээр зэрэг авна. Дор хаяж нэг гэмтэлтэй чийдэн авах магадлал хэд вэ?", f"${f}$ of the ${n}$ bulbs in a box are faulty. An inspector takes ${k}$ bulbs at random at the same time. What is the probability that at least one of them is faulty?",
             m(v), ws((Q(z, t), "opposite", ("Энэ нь авсан чийдэн бүгд бүрэн бүтэн байх магадлал.", "That is the probability that all the bulbs taken are good.")), (ex, "other-event", ("Энэ нь яг нэг гэмтэлтэй байх магадлал.", "That is the probability of exactly one faulty bulb.")), (1 - (1 - Q(f, n)) ** k, "not-updated"), (Q(f, n), "one-stage", ("Зөвхөн нэг чийдэнг тооцжээ.", "Only one bulb was used."))),
             (f"Нийт ${cf(n, k)} = {t}$, гэмтэлгүй нь ${cf(n - f, k)} = {z}$ бүлэг. $1 - \\frac{{{z}}}{{{t}}} = {rat(v)}$.", f"There are ${cf(n, k)} = {t}$ groups and ${cf(n - f, k)} = {z}$ have no faulty bulb. $1 - \\frac{{{z}}}{{{t}}} = {rat(v)}$."),
             ("Гэмтэлгүй чийдэнгээс л бүрдсэн бүлгийг тоолоорой.", "Count the groups made only of good bulbs."), [eq(f"1-binomial({n}-{f},{k})/binomial({n},{k})", v)])


@H.kind("multi-step", 3, [(2, (3, 5), (3, 10)), (3, (1, 4), (5, 8)), (1, (3, 4), (3, 10))])
def _(k, a, b):
    p = Q(k, 6)
    x, y = Q(*a), Q(*b)
    v = p * x + (1 - p) * y
    c = {1: ("$1$ буувал", "it shows $1$"), 2: ("$1$ эсвэл $2$ буувал", "it shows $1$ or $2$"), 3: ("тэгш тоо буувал", "it shows an even number")}[k]
    return P(f"$A$ уутны ${a[1]}$ бөмбөлгийн ${a[0]}$ нь, $B$ уутны ${b[1]}$ бөмбөлгийн ${b[0]}$ нь улаан. Шоо шидээд, {c[0]} $A$ уутнаас, бусад үед $B$ уутнаас нэг бөмбөлөг сугална. Улаан бөмбөлөг гарах магадлал хэд вэ?", f"${a[0]}$ of the ${a[1]}$ marbles in bag $A$ and ${b[0]}$ of the ${b[1]}$ marbles in bag $B$ are red. A die is rolled. If {c[1]}, one marble is drawn from bag $A$, otherwise from bag $B$. What is the probability of a red marble?",
             m(v), ws(((x + y) / 2 if k != 3 else None, "wrong-total", ("Хоёр уут адил боломжтой биш.", "The two bags are not equally likely.")), (Q(a[0] + b[0], a[1] + b[1]), "wrong-total", ("Хоёр уутыг нийлүүлж болохгүй. Эхлээд шоо аль уутыг авахыг шийднэ.", "The bags cannot be put together. The die decides first which bag is used.")), (p * x, "one-stage", ("Зөвхөн $A$ уутны тохиолдлыг тооцжээ.", "Only the case of bag $A$ was used.")), ((1 - p) * y, "one-stage", ("Зөвхөн $B$ уутны тохиолдлыг тооцжээ.", "Only the case of bag $B$ was used.")), (p * x * (1 - p) * y, "wrong-total", ("Хоёр тохиолдлын магадлалыг үржүүлжээ. Тэднийг нэмнэ.", "The probabilities of the two cases were multiplied. They are added."))),
             (f"${rat(p)} \\cdot {rat(x)} + {rat(1 - p)} \\cdot {rat(y)} = {rat(v)}$.",) * 2, ("Хоёр тохиолдлыг тусад нь бодоод нэмээрэй.", "Work out the two cases separately and add."), [eq(f"({p})*({x})+(1-{p})*({y})", v)])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү бодлого. Хэд хэдэн алхам шаардана.", "Stretch problems that take several steps."),
         ("Тоолол, магадлалын мэдлэгээ шинэ нөхцөлд хэрэглэх.", "Use counting and probability in a new setting."),
         ("Жижиг тоогоор эхлээд туршиж, зүй тогтлыг ажиглаарай.", "Try a smaller case first and look for a pattern."))


@X.kind("figure", 5, [(6, 2), (7, 3), (8, 3)])
def _(n, k):
    v = perm(n - k + 1, k)
    assert v == sum(all(abs(x - y) > 1 for x, y in combinations(p, 2)) for p in permutations(range(n), k))
    nm = {2: ("Ану, Бат хоёр", "Anu and Bat"), 3: ("Ану, Бат, Сараа гурав", "Anu, Bat and Saraa")}[k]
    return P(f"Зурагт нэг эгнээ сандал үзүүлэв. {nm[0]} эдгээр сандалд сууна. {'Тэр хоёр зэрэгцэж суухгүй.' if k == 2 else 'Тэдний аль ч хоёр нь зэрэгцэж суухгүй.'} Хэдэн янзаар сууж болох вэ?", f"The picture shows one row of chairs. {nm[1]} sit down on them so that {'they' if k == 2 else 'no two of them'} are {'not ' if k == 2 else ''}next to each other. In how many ways can they sit?",
             N(v), ws((perm(n, k), "no-condition"), (comb(n - k + 1, k), "order-ignored", ("Хүмүүс байраа солиход өөр суудлын байрлал гарна.", "If the people swap places, the seating is different.")), (comb(n, k), "order-ignored", ("Хүмүүсийн дарааллыг ч, зэрэгцэхгүй байх нөхцөлийг ч тооцоогүй байна.", "Neither the order of the people nor the condition was used.")), (perm(n, k) - v, "opposite-count"), f=N),
             (f"${n - k}$ хоосон сандлыг эгнүүлбэл хооронд ба хоёр захад нь ${n - k + 1}$ зай гарна. Хүмүүсийг өөр өөр зайд суулгана: ${dn(n - k + 1, k)} = {v}$.", f"Put the ${n - k}$ empty chairs in a row. Between them and at the ends there are ${n - k + 1}$ gaps. Each person takes a different gap: ${dn(n - k + 1, k)} = {v}$."),
             ("Хоосон сандлуудыг эхлээд эгнүүлээд, хүмүүсийг хооронд нь оруулаарай.", "Line up the empty chairs first and then put the people between them."), [eq(f"ff({n}-{k}+1,{k})", v)], fig=chairs(n))


@X.kind("reverse", 5, [(3, 6), (6, 10), (10, 15)])
def _(r, b):
    n = r + b
    assert [x for x in range(r + 1, 200) if 4 * r * x == (r + x) * (r + x - 1)] == [b]
    return P(f"Уутанд ${r}$ улаан, түүнээс олон цагаан бөмбөлөг бий. Хоёр бөмбөлөг зэрэг авахад ижил өнгөтэй байх, өөр өнгөтэй байх магадлал тэнцүү. Хэдэн цагаан бөмбөлөг байна вэ?", f"A bag holds ${r}$ red marbles and more white ones than red. When two marbles are taken at once, the same colour and different colours are equally likely. How many white marbles are there?",
             N(b), ws((n, "wrong-total", ("Энэ нь нийт бөмбөлгийн тоо.", "That is the number of all the marbles.")), (r + 1, "neighbour", ("Орлуулж хоёр магадлалыг шалгаарай. Тэнцүү гарахгүй.", "Substitute it and check the two probabilities. They are not equal.")) if r + 1 != b else (b + 2, "neighbour"), (2 * r, "times-not-power", ("Орлуулж хоёр магадлалыг шалгаарай. Тэнцүү гарахгүй.", "Substitute it and check the two probabilities. They are not equal.")), (b + 1, "neighbour", ("Орлуулж хоёр магадлалыг шалгаарай. Тэнцүү гарахгүй.", "Substitute it and check the two probabilities. They are not equal.")), f=N),
             (f"Цагааныг $x$ гэвэл өөр өнгөтэй хос ${r}x$, нийт хосын хагас нь: ${r}x = \\frac{{({r} + x)({r} + x - 1)}}{{4}}$. $x = {b}$ үед ${r} \\cdot {b} = {r * b}$, $\\frac{{{n} \\cdot {n - 1}}}{{4}} = {r * b}$.", f"With $x$ white marbles there are ${r}x$ pairs of different colours, half of all pairs: ${r}x = \\frac{{({r} + x)({r} + x - 1)}}{{4}}$. For $x = {b}$, ${r} \\cdot {b} = {r * b}$ and $\\frac{{{n} \\cdot {n - 1}}}{{4}} = {r * b}$."),
             ("Өөр өнгөтэй хосын тоо бүх хосын хагастай тэнцүү.", "The pairs of different colours make half of all the pairs."), [eq(f"{r}*{b}/binomial({n},2)", "Rational(1,2)")])


@X.kind("multi-step", 5, [(0,), (1,), (2,)])
def _(k):
    t = [sum(p[i] == i for i in range(4)) for p in permutations(range(4))]
    c = t.count(k)
    v = Q(c, 24)
    q = {0: ("нэг ч захидал зөв дугтуйндаа орохгүй байх", "no letter is in the right envelope"), 1: ("яг нэг захидал зөв дугтуйндаа орох", "exactly one letter is in the right envelope"), 2: ("яг хоёр захидал зөв дугтуйндаа орох", "exactly two letters are in the right envelopes")}[k]
    why = {0: ("Дугтуй $1$-д $2$, $3$ эсвэл $4$ дугаар захидал орно. Тус бүрд үлдсэнийг буруу хийх $3$ арга бий: $3 \\cdot 3 = 9$.", "Envelope $1$ gets letter $2$, $3$ or $4$. In each case there are $3$ ways to put the others in wrongly: $3 \\cdot 3 = 9$."),
           1: ("Зөв орох захидал $4$ янз. Үлдсэн гурвыг бүгдийг нь буруу хийх $2$ арга бий: $4 \\cdot 2 = 8$.", "The right letter can be any of $4$. The other three can all be put in wrongly in $2$ ways: $4 \\cdot 2 = 8$."),
           2: ("Зөв орох хоёр захидлыг $\\frac{4 \\cdot 3}{2} = 6$ янзаар авна. Үлдсэн хоёр нь байраа солино: $6 \\cdot 1 = 6$.", "The two right letters can be taken in $\\frac{4 \\cdot 3}{2} = 6$ ways. The other two are swapped: $6 \\cdot 1 = 6$.")}[k]
    return P(f"Өөр өөр хүнд бичсэн дөрвөн захидлыг хаягтай дөрвөн дугтуйд санамсаргүйгээр нэг нэгээр нь хийв. Дугтуй бүр нэг захидалтай. Энэ үед {q[0]} магадлал хэд вэ?", f"Four letters to different people are put at random into four addressed envelopes, one in each. What is the probability that {q[1]}?",
             m(v), ws(*[(Q(t.count(j), 24), "other-event", ({0: "Энэ нь нэг ч захидал зөв орохгүй байх магадлал.", 1: "Энэ нь яг нэг захидал зөв орох магадлал.", 2: "Энэ нь яг хоёр захидал зөв орох магадлал."}[j], {0: "That is the probability that no letter is right.", 1: "That is the probability that exactly one letter is right.", 2: "That is the probability that exactly two letters are right."}[j])) for j in (0, 1, 2) if j != k], (1 - v, "opposite"), (Q(1, 24), "other-event", ("Энэ нь дөрвүүлээ зөв орох магадлал.", "That is the probability that all four are right."))),
             (f"Нийт $4! = 24$ арга. {why[0]} Магадлал ${c} \\div 24 = {rat(v)}$.", f"There are $4! = 24$ ways. {why[1]} The probability is ${c} \\div 24 = {rat(v)}$."),
             ("Захидал, дугтуйг дугаарлаад байрлалуудыг эмхтэй жагсаагаарай.", "Number the letters and envelopes and list the arrangements in order."), [eq(f"({'+'.join(str(int(x == k)) for x in t)})/factorial(4)", v)])


PARTS = [A, B, C, D, E, G_, G, H, X]
