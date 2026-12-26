# -*- coding: utf-8 -*-
"""Probability and Statistics 3 · Combinations.

Skill: count the ways of taking some things when order does not matter: one
group, several groups, at least and at most, conditions on people, and alike
things shared out with stars and bars.
What goes wrong: order counted where it does not matter (or lost where it
does), parts added instead of multiplied, "at least two" built by fixing two
first, "not both" read as "neither", one bar too many, alike things treated
as different.
Can do it: turn a story into cases and back, take the shorter of two roads,
find where a pupil's count is too large, and check a count a second way.
Every key is also found by listing (itertools) in this file.
"""
import math
import random
from itertools import combinations as sub, permutations as perm, product

from bank_kit import WHY, P, Part, W, big, geo_fig, polygon, seg, table
from chart_kit import slots, table_round, venn

UNIT, PREFIX = "combinations", "pst-cb"
TITLE = ("Хэсэглэл", "Combinations")
BLURB = ("Дараалал хамаагүй үеийн тоолол: $C_n^r$, хэд хэдэн бүлэг, «дор хаяж» ба «хамгийн ихдээ», нөхцөлтэй баг, од ба зураасны арга.",
         "Counting when order does not matter: $C_n^r$, several groups, at least and at most, teams with conditions, stars and bars.")
MASTERY = {
    "skill": ("Дараалал хамаагүй үед хэдэн арга байгааг хэсэглэл, тохиолдол, гүйцээлтээр тоолно.",
              "Count the ways when order does not matter, using combinations, cases and the complement."),
    "mistakes": [
        ("Тэгш эрхтэй хүмүүсийн дарааллыг тоолох.", "Counting the order of people with equal roles."),
        ("Хоёр бүлгийн аргын тоог үржүүлэхийн оронд нэмэх.", "Adding the counts of two groups instead of multiplying them."),
        ("«Дор хаяж хоёр» гэхэд эхлээд хоёрыг аваад үлдсэнийг бүгдээс авах.", "For “at least two”, taking two first and the rest from everyone."),
        ("«Хоёулаа зэрэг биш» гэснийг «аль нь ч биш» гэж ойлгох.", "Reading “not both” as “neither”."),
        ("$k$ бүлэгт $k-1$ биш, $k$ зураас ашиглах.", "Using $k$ bars for $k$ groups instead of $k-1$."),
    ],
    "canDo": ("Нөхцөлтэй бодлогыг тохиолдолд хувааж эсвэл бүгдээс хасаж тоолоод, хариугаа өөр аргаар шалгаж, буруу тоололд юу давхар тоологдсоныг тайлбарлана.",
              "Split a problem with conditions into cases or subtract from all, check the answer a second way, and explain what a wrong count counted twice."),
}
WHY.update({
    "order-counted": ("Дарааллыг бас тоолжээ. Энд дараалал хамаагүй.", "That also counts the order, which does not matter here."),
    "all": ("Энэ нь нөхцөлгүй бүх аргын тоо. Нөхцөлөө ашиглаарай.", "That is the number of all ways, with no condition. Use the condition."),
    "k-bars": ("Зураасны тоог нэгээр илүү авчээ. Зураас бүлгүүдийн хооронд байрлана.", "That uses one bar too many. The bars stand between the groups."),
    "listed": ("Энэ баг хүснэгтэд байгаа.", "This team is already in the table."),
    "line": ("Энэ мөр хамгийн эхний буруу мөр биш. Мөр бүрийг дээрээс нь эхлэн шалгаарай.", "This is not the first wrong line. Check the lines from the top."),
})

cb, pm = math.comb, math.perm
DOT = " \\cdot "


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${big(v)}$"


def C(a, b):
    return f"C_{{{a}}}^{{{b}}}"


def plus(v):
    return " + ".join(map(str, v))


def times(v):
    return DOT.join(map(str, v))


def tup(*v):
    return "$(" + ",\\ ".join(map(str, v)) + ")$"


def cnt(items, r, ok=lambda s: True):
    """How many r-element choices satisfy ok: by listing them all."""
    return sum(1 for s in sub(items, r) if ok(s))


def bars(total, k, ok=lambda t: True):
    """How many (x1, ..., xk) of whole numbers >= 0 with this sum satisfy ok: by listing."""
    return sum(1 for t in product(range(total + 1), repeat=k) if sum(t) == total and ok(t))


def two(a, b):
    """a people of the first kind and b of the second."""
    return [(0, i) for i in range(a)] + [(1, i) for i in range(b)]


def firsts(s):
    return sum(1 for p in s if p[0] == 0)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Дараалал хамаагүй үед", "When order does not matter"),
         ("Хоёр хүний байрыг солиход үр дүн өөрчлөгдөхгүй бол дарааллыг тоолохгүй.", "If swapping two of the people changes nothing, do not count the order."),
         ("Дараалалтай тооллоос дараалалгүй тоололд шилжих.", "Go from a count with order to a count without order."),
         ("$r$ хүнийг $r!$ янзаар эгнүүлж болох тул дараалалтай тооллыг $r!$-д хуваана.", "$r$ people can stand in $r!$ orders, so divide the ordered count by $r!$."))


@A.kind("figure", 1, [(5, 3, "ACE", 3), (5, 2, "BD", 3), (6, 2, "CE", 5)])
def _(N, r, miss, cols):
    L = "ABCDEF"[:N]
    teams = ["".join(s) for s in sub(L, r)]
    assert len(teams) == cb(N, r)
    teams.remove(miss)
    random.Random(7).shuffle(teams)
    cells = [f"${t}$" for t in teams] + [""] * (-len(teams) % cols)
    rows = [cells[i:i + cols] for i in range(0, len(cells), cols)]
    t = table(rows[0], rows[1:])
    names = ", ".join(f"${x}$" for x in L)
    near = sorted(teams, key=lambda s: -len(set(s) & set(miss)))[:3]
    first = miss[0]
    has = sum(first in x for x in teams)
    return P(f"${N}$ сурагчийг {names} үсгээр тэмдэглэв. Тэднээс ${r}$ хүний баг бүрдүүлнэ, гишүүд нь тэгш эрхтэй. Хүснэгтэд нэгээс бусад бүх багийг бичжээ.{t}Дутуу багийн үсгүүдийг цагаан толгойн дарааллаар бичээрэй.",
             f"${N}$ pupils are called {names}. Teams of ${r}$ are formed from them, and the members have equal roles. The table lists every team but one.{t}Write the letters of the missing team in alphabetical order.",
             f"${miss}$", [(f"${x}$", "listed") for x in near],
             (f"Нийт ${C(N, r)} = {cb(N, r)}$ баг байх ёстой, хүснэгтэд ${cb(N, r) - 1}$ байна. ${first}$ үсэгтэй баг ${C(N-1, r-1)} = {cb(N-1, r-1)}$ байх ёстой боловч ${has}$ л байна. Дутуу нь ${miss}$.",
              f"There should be ${C(N, r)} = {cb(N, r)}$ teams, and the table has ${cb(N, r) - 1}$. There should be ${C(N-1, r-1)} = {cb(N-1, r-1)}$ teams with ${first}$, but only ${has}$ are there. The missing one is ${miss}$."),
             ("Эхлээд $A$ үсэгтэй бүх багийг, дараа нь $A$ үсэггүй багуудыг цагаан толгойн дарааллаар шалгаарай.", "Check all teams with $A$ first, then those without $A$, in alphabetical order."),
             [f"Eq(binomial({N},{r}) - 1, {len(teams)})", f"Eq(binomial({N-1},{r-1}) - 1, {has})"])


@A.kind("direct", 1, [(3, 10), (4, 9), (5, 8)])
def _(r, N):
    T, f = pm(N, r), math.factorial(r)
    a = T // f
    assert T == sum(1 for _ in perm(range(N), r)) and a == cnt(range(N), r)
    return P(f"Дугуйлангийн гишүүдээс ${r}$ хүнийг эгнүүлж зогсоох нийт ${T}$ арга байна. Харин тэгш эрхтэй ${r}$ хүний хэдэн баг бүрдүүлж болох вэ?",
             f"There are ${T}$ ways to stand ${r}$ members of a club in a row. How many teams of ${r}$ members with equal roles can be formed?",
             n(a), [(n(T // r), "divided-by-r", (f"{W(r, 'dat')} хуваасан байна. ${r}$ хүнийг ${r}! = {f}$ янзаар эгнүүлж болно.", f"That divides by ${r}$. But ${r}$ people can stand in ${r}! = {f}$ orders.")),
                    (n(T // 2), "divided-by-two", ("$2$-т хуваасан байна. Энэ нь зөвхөн хоёр хүнтэй багт тохирно.", "That divides by $2$, which is right only for a team of two.")), (n(T), "order-counted")],
             (f"Нэг багийн ${r}$ хүн ${r}! = {f}$ янзаар эгнэнэ. Иймд нэг баг ${f}$ удаа тоологджээ. $\\frac{{{T}}}{{{f}}} = {a}$.", f"The ${r}$ people of one team can stand in ${r}! = {f}$ orders, so each team was counted ${f}$ times. $\\frac{{{T}}}{{{f}}} = {a}$."),
             ("Нэг багийн хүмүүс хоорондоо хэдэн янзаар эгнэх вэ?", "In how many orders can the people of one team stand?"), [f"Eq({T}/factorial({r}), {a})", f"Eq(binomial({N},{r}), {a})"])


ROLES = [("жолооч", "a driver"), ("тогооч", "a cook"), ("хөтөч", "a guide"), ("эмч", "a medic")]


@A.kind("compare", 2, [(9, 3), (10, 3), (7, 4)])
def _(N, r):
    f, p, c = math.factorial(r), pm(N, r), cb(N, r)
    d = p - c
    assert d == sum(1 for _ in perm(range(N), r)) - cnt(range(N), r)
    mr, er = ", ".join(x[0] for x in ROLES[:r]), ", ".join(x[1] for x in ROLES[:r])
    return P(f"Аялалд ${N}$ хүнээс ${r}$ нь явна. Хүн бүр ямар ч үүргийг хийж чадна.{table(['Төлөвлөгөө', 'Явах хүмүүс'], [['I', f'тэгш эрхтэй ${r}$ хүн'], ['II', mr]])}II төлөвлөгөөгөөр явах аргын тоо I төлөвлөгөөнийхөөс хэдээр олон вэ?",
             f"${r}$ of ${N}$ people go on a trip. Everyone can do every job.{table(['Plan', 'Who goes'], [['I', f'${r}$ people with equal roles'], ['II', er]])}How many more ways are there for plan II than for plan I?",
             n(d), [(n(p), "one-part", ("Энэ нь зөвхөн II төлөвлөгөөний аргын тоо.", "That is the count for plan II only.")), (n(c), "one-part", ("Энэ нь зөвхөн I төлөвлөгөөний аргын тоо.", "That is the count for plan I only.")),
                    (n(f), "times-not-more", ("Энэ нь хэд дахин олон болохыг заана. Хэдээр олныг олоорой.", "That says how many times as many. Find how many more."))],
             (f"I: ${C(N, r)} = {c}$. II: ${c} \\cdot {r}! = {big(p)}$. ${big(p)} - {c} = {d}$.",) * 2,
             ("Нэг багийн дотор үүргийг хэдэн янзаар хуваарилах вэ?", "In how many ways can the jobs be shared out inside one team?"), [f"Eq(ff({N},{r}) - binomial({N},{r}), {d})"])


@A.kind("multi-step", 2, [(8, 1, 2), (7, 1, 3), (6, 2, 2)])
def _(N, d, e):
    old, a, fe = pm(N, d + e), pm(N, d) * cb(N - d, e), math.factorial(e)
    assert a == len({(s[:d], frozenset(s[d:])) for s in perm(range(N), d + e)}) and a * fe == old
    new = (f"нэг тэргүүн шагнал, ${e}$ ижил урамшууллын шагнал", f"one first prize and ${e}$ equal consolation prizes") if d == 1 else (f"нэг тэргүүн шагнал, нэг дэд шагнал, ${e}$ ижил урамшууллын шагнал", f"one first prize, one second prize and ${e}$ equal consolation prizes")
    both = pm(N, d) * cb(N, e)
    return P(f"${N}$ зургаас ${d+e}$ нь шагнал авна. Нэг зураг нэгээс илүү шагнал авахгүй.{table(['', 'Шагнал', 'Аргын тоо'], [['Өмнө', f'${d+e}$ өөр шагнал', f'${old}$'], ['Одоо', new[0], '?']])}Одоо шагналыг хэдэн янзаар өгч болох вэ?",
             f"${d+e}$ of ${N}$ paintings win a prize. No painting gets more than one prize.{table(['', 'Prizes', 'Ways'], [['Before', f'${d+e}$ different prizes', f'${old}$'], ['Now', new[1], '?']])}In how many ways can the prizes be given now?",
             n(a), [(n(cb(N, d + e)), "all-equal", (f"Бүх шагналыг ижил гэж тооцжээ. Зөвхөн ${e}$ шагнал ижил.", f"That treats all the prizes as equal. Only ${e}$ of them are.")), (n(old), "order-counted", ("Энэ нь шагнал бүр өөр үеийн тоо. Ижил шагналуудыг солиход юу ч өөрчлөгдөхгүй.", "That is the count when all prizes differ. Swapping two equal prizes changes nothing.")),
                    (n(both), "pool-not-reduced", ("Урамшууллын шагналыг бүх зургаас өгчээ. Өмнө нь шагнал авсан зургийг хасна.", "The equal prizes were given from all the paintings. Leave out those that already have a prize."))],
             (f"${e}$ ижил шагналын ${e}! = {fe}$ дараалал ялгарахгүй болсон. $\\frac{{{old}}}{{{fe}}} = {a}$.", f"The ${e}! = {fe}$ orders of the ${e}$ equal prizes no longer differ. $\\frac{{{old}}}{{{fe}}} = {a}$."),
             ("Зөвхөн ижил шагналуудыг хооронд нь солиход үр дүн өөрчлөгдөхгүй.", "Only swaps among the equal prizes leave the result the same."), [f"Eq(ff({N},{d})*binomial({N-d},{e}), {a})", f"Eq({old}/factorial({e}), {a})"])


@A.kind("figure", 2, [(5, 1), (4, 2), (6, 2)])
def _(k, m):
    a = m * cb(k, 2)
    lines = [("ray", i) for i in range(k)] + [("level", i) for i in range(m)]
    assert a == cnt(lines, 3, lambda s: sum(q[0] == "level" for q in s) == 1)
    pts, objs = {"S": (0, 6)}, []
    few = ("Зөвхөн зэрэгцээ хоёр хэрчмийн хоорондох гурвалжныг тоолжээ.", "That counts only the triangles between neighbouring segments from the top.")
    if m * (k - 1) == cb(k, 2):  # the same number also comes from one level segment only
        few = ("Зарим гурвалжныг орхижээ. Дээд оройгоос гарсан хос хэрчим бүр хөндлөн хэрчим бүртэй нэг гурвалжин үүсгэнэ.", "Some triangles were left out. Every pair of segments from the top makes a triangle with each segment that goes across.")
    x = [-4.6 + 8.8 * i / (k - 1) for i in range(k)]
    lev = [1.0] if m == 1 else [0.55, 1.0]
    for j, t in enumerate(lev):
        for i in range(k):
            pts[f"p{j}{i}"] = (x[i] * t, 6 - 6 * t)
        objs.append(seg(f"p{j}0", f"p{j}{k-1}"))
    objs += [seg("S", f"p{len(lev)-1}{i}") for i in range(k)]
    return P("Зурагт хэдэн гурвалжин байна вэ? Жижиг, том бүх гурвалжныг тоолоорой." + (" Хоёр хөндлөн хэрчим параллель." if m == 2 else ""),
             "How many triangles are there in the figure? Count the small ones and the large ones." + (" The two segments that go across are parallel." if m == 2 else ""),
             n(a), [(n(m * (k - 1)), "smallest-only", few), (n(2 * a), "order-counted", ("Хос хэрчим бүрийг хоёр удаа тоолжээ.", "That counts every pair of segments twice.")),
                    (n(m * k), "lines-not-pairs", ("Хэрчмүүдийг өөрсдийг нь тоолжээ. Нэг гурвалжинд дээд оройгоос гарсан хоёр хэрчим хэрэгтэй.", "That counts segments, not pairs. One triangle needs two of the segments from the top."))],
             (f"Дээд оройгоос гарсан ${k}$ хэрчмийн хоёр нь гурвалжны хоёр талыг өгнө: ${C(k, 2)} = {cb(k, 2)}$. Гурав дахь тал нь хөндлөн хэрчим дээр байх ба ${m}$ боломжтой: ${m} \\cdot {cb(k, 2)} = {a}$.", f"Two of the ${k}$ segments from the top give two sides: ${C(k, 2)} = {cb(k, 2)}$. The third side is on a segment that goes across, ${m}$ possible: ${m} \\cdot {cb(k, 2)} = {a}$."),
             ("Нэг гурвалжинд дээд оройгоос гарсан хэдэн хэрчим орох вэ?", "How many of the segments from the top does one triangle use?"), [f"Eq({m}*binomial({k},2), {a})"], fig=geo_fig(pts, objs, height=165))


@A.kind("modelling", 2, [4, 5, 6])
def _(c):
    N = 2 * c
    a = cb(N, 2) - c
    assert a == cnt(range(N), 2, lambda s: s[0] // 2 != s[1] // 2)
    return P(f"Уулзалтад ${c}$ гэр бүлийн эхнэр, нөхөр ирэв. Хүн бүр өөрийн эхнэр эсвэл нөхрөөс бусад бүх хүнтэй нэг удаа гар барив. Нийт хэдэн удаа гар барьсан бэ?",
             f"${c}$ married couples came to a meeting. Everyone shook hands once with every person except their own husband or wife. How many handshakes were there?",
             n(a), [(n(cb(N, 2)), "all", ("Энэ нь бүх хосын тоо. Эхнэр, нөхөр хоорондоо гар бариагүй.", "That is the number of all pairs. Husbands and wives did not shake hands.")), (n(cb(N, 2) - N), "subtracted-people", (f"Хүний тоог хасжээ. Гар бариагүй хос ${c}$ байна.", f"That subtracts the number of people. There are ${c}$ pairs that did not shake hands.")), (n(2 * a), "order-counted", ("Гар барилт бүрийг хоёр хүн дээр хоёр удаа тоолжээ.", "That counts each handshake twice, once for each person."))],
             (f"${N}$ хүнээс ${C(N, 2)} = {cb(N, 2)}$ хос гарна. Гар бариагүй ${c}$ хосыг хасна: ${cb(N, 2)} - {c} = {a}$.", f"${N}$ people make ${C(N, 2)} = {cb(N, 2)}$ pairs. Take away the ${c}$ married pairs: ${cb(N, 2)} - {c} = {a}$."),
             ("Бүх хосын тооноос гар бариагүй хосын тоог хасаарай.", "From all pairs take away the pairs that did not shake hands."), [f"Eq(binomial({N},2) - {c}, {a})", f"Eq({N}*({N}-2)/2, {a})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Хэсэглэлийн томьёо ба тэгш хэм", "The formula and its symmetry"),
         ("$C_n^r$ гэдэг нь $n$ өөр зүйлээс $r$ зүйлийг дараалал харгалзахгүй авах аргын тоо.", "$C_n^r$ is the number of ways to take $r$ of $n$ different things when order does not matter."),
         ("Хэсэглэлийн тоог хурдан бодох, түүгээр тэгшитгэл зохиох.", "Work out numbers of combinations quickly and use them in equations."),
         ("$C_n^r = \\frac{n!}{r!(n-r)!}$. $r$ зүйлийг авах нь $n-r$ зүйлийг үлдээхтэй адил тул $C_n^r = C_n^{n-r}$. Үүнийг $\\binom{n}{r}$ гэж бас бичдэг.", "$C_n^r = \\frac{n!}{r!(n-r)!}$. Taking $r$ things is the same as leaving $n-r$, so $C_n^r = C_n^{n-r}$. It is also written $\\binom{n}{r}$."))


@B.kind("direct", 1, [(20, 17), (16, 13), (25, 23)])
def _(N, r):
    k = N - r
    a = cb(N, r)
    assert a == cnt(range(N), k)
    return P(f"Хэсэглэлийн тоо ${C(N, r)}$ хэдтэй тэнцүү вэ?", f"Find the value of ${C(N, r)}$.",
             n(a), [(n(pm(N, k)), "order-counted", (f"Хүртвэрийг л бодсон байна. Одоо ${k}!$-д хуваана.", f"That is only the numerator. Now divide by ${k}!$.")), (n(cb(N, k - 1)), "one-factor-short", (f"Энэ нь ${C(N, k-1)}$. Доод, дээд хоёр тооны ялгавар нь ${k}$.", f"That is ${C(N, k-1)}$. The lower and the upper number differ by ${k}$.")), (n(N * k), "product", (f"${N}$ ба ${k}$ хоёрыг үржүүлсэн байна. Томьёогоор бодоорой.", f"That multiplies ${N}$ and ${k}$. Use the formula."))],
             (f"${C(N, r)} = {C(N, k)} = \\frac{{{times(N - i for i in range(k))}}}{{{k}!}} = {a}$.",) * 2,
             (f"${r}$ зүйлийг авах нь хэдэн зүйлийг үлдээхтэй адил вэ?", f"Taking ${r}$ things is the same as leaving how many?"), [f"Eq(binomial({N},{r}), {a})"])


@B.kind("reverse", 2, [3, 4, 5])
def _(k):
    a = 3 * k + 2
    assert [m for m in range(3, 60) if cb(m, 3) == k * cb(m, 2)] == [a]
    return P(f"$n \\ge 3$ бөгөөд $C_n^3 = {k} \\cdot C_n^2$ бол $n$ хэдтэй тэнцүү вэ?", f"$n \\ge 3$ and $C_n^3 = {k} \\cdot C_n^2$. Find $n$.",
             n(a), [(n(3 * k), "lost-two", (f"Энэ нь $n - 2$-ын утга. $2$-ыг нэмэхээ мартжээ.", f"That is the value of $n - 2$. The $2$ was not added.")), (n(k + 2), "lost-three", (f"$\\frac{{n-2}}{{3}} = {k}$ тэгшитгэлийн $3$ гэсэн хуваарийг мартжээ.", f"The denominator $3$ in $\\frac{{n-2}}{{3}} = {k}$ was forgotten.")), (n(3 * k - 2), "sign", ("$2$-ыг нэмэхийн оронд хасжээ.", "The $2$ was subtracted instead of added."))],
             (f"$\\frac{{n(n-1)(n-2)}}{{6}} = {k} \\cdot \\frac{{n(n-1)}}{{2}}$. Хоёр талыг $\\frac{{n(n-1)}}{{2}}$ илэрхийлэлд хуваавал $\\frac{{n-2}}{{3}} = {k}$, эндээс $n = {a}$.", f"$\\frac{{n(n-1)(n-2)}}{{6}} = {k} \\cdot \\frac{{n(n-1)}}{{2}}$. Divide both sides by $\\frac{{n(n-1)}}{{2}}$: $\\frac{{n-2}}{{3}} = {k}$, so $n = {a}$."),
             ("Хоёр талыг $n$-ээр илэрхийлээд ижил үржигдэхүүнүүдийг хураагаарай.", "Write both sides with $n$ and cancel what they share."), [f"Eq(binomial({a},3), {k}*binomial({a},2))"])


@B.kind("recall", 2, [(17, 6), (15, 4), (18, 5)])
def _(N, r):
    g, a = cb(N, r), cb(N, r + 1)
    assert g * (N - r) == a * (r + 1) and g * (N - r - 1) % (r + 1) == 0
    return P(f"${C(N, r)} = {big(g)}$ гэж өгөв. Үүнийг ашиглан ${C(N, r+1)}$ хэдтэй тэнцүүг олоорой.", f"It is given that ${C(N, r)} = {big(g)}$. Use this to find the value of ${C(N, r+1)}$.",
             n(a), [(n(g * (N - r - 1) // (r + 1)), "wrong-factor", (f"{W(N - r - 1, 'ins')} үржүүлжээ. Хүртвэрт нэмэгдэх дараагийн үржигдэхүүн нь ${N-r}$.", f"That multiplies by ${N-r-1}$. The next factor on top is ${N-r}$.")),
                    (n(g), "not-symmetric", (f"Тэгш хэмийн чанар энд үйлчлэхгүй, учир нь ${r} + {r+1} \\ne {N}$.", f"Symmetry does not apply here, because ${r} + {r+1} \\ne {N}$.")), (n(g * (N - r)), "no-division", (f"Хуваарьт шинээр орж ирэх ${r+1}$ гэсэн үржигдэхүүнийг мартжээ.", f"The new factor ${r+1}$ in the denominator was forgotten."))],
             (f"${C(N, r+1)}$ бутархайн хүртвэрт ${N-r}$, хуваарьт ${r+1}$ гэсэн үржигдэхүүн нэмэгдэнэ. ${C(N, r+1)} = {big(g)} \\cdot \\frac{{{N-r}}}{{{r+1}}} = {big(a)}$.", f"The fraction for ${C(N, r+1)}$ has one more factor on top, ${N-r}$, and one more below, ${r+1}$. ${C(N, r+1)} = {big(g)} \\cdot \\frac{{{N-r}}}{{{r+1}}} = {big(a)}$."),
             ("Хоёр хэсэглэлийг бутархай хэлбэрээр бичээд шинээр нэмэгдсэн хоёр үржигдэхүүнийг олоорой.", "Write both combinations as fractions and find the two factors that are new."), [f"Eq(binomial({N},{r}), {g})", f"Eq(binomial({N},{r+1}), {a})"])


@B.kind("figure", 2, [(11, 1, 5, 7), (13, 2, 6, 9), (12, 2, 6, 8)])
def _(N, lo, hi, r):
    a = cb(N, r) + cb(N, r + 1)
    assert a == cnt(range(N), r) + cnt(range(N), r + 1) and hi < r
    t = table(["$r$", *[f"${i}$" for i in range(lo, hi + 1)]], [[f"$C_{{{N}}}^r$", *[n(cb(N, i)) for i in range(lo, hi + 1)]]])
    return P(f"Номын сан ${N}$ өөр номоос ${r}$ эсвэл ${r+1}$ номыг сургуульд өгнө. Өгөх номуудыг хэдэн янзаар авч болох вэ? Хүснэгтийг ашиглаарай.{t}", f"A library will give a school ${r}$ or ${r+1}$ of its ${N}$ different books. In how many ways can the books be taken? Use the table.{t}",
             n(a), [(n(cb(N, r)), "one-part", (f"Энэ нь зөвхөн ${r}$ ном өгөх аргын тоо.", f"That is the number of ways to give ${r}$ books only.")), (n(cb(N, r + 1)), "one-part", (f"Энэ нь зөвхөн ${r+1}$ ном өгөх аргын тоо.", f"That is the number of ways to give ${r+1}$ books only.")),
                    (n(cb(N, r) * cb(N, r + 1)), "or-multiplied", ("Хоёр аргын тоог үржүүлжээ. «Эсвэл» гэвэл нэмнэ.", "That multiplies the two counts. “Or” means add."))],
             (f"${C(N, r)} = {C(N, N-r)} = {cb(N, r)}$, ${C(N, r+1)} = {C(N, N-r-1)} = {cb(N, r+1)}$. Нийт ${cb(N, r)} + {cb(N, r+1)} = {a}$.", f"${C(N, r)} = {C(N, N-r)} = {cb(N, r)}$ and ${C(N, r+1)} = {C(N, N-r-1)} = {cb(N, r+1)}$. In all ${cb(N, r)} + {cb(N, r+1)} = {a}$."),
             ("Өгөх номын оронд санд үлдэх номыг тоолоорой.", "Count the books that stay in the library instead."), [f"Eq(binomial({N},{N-r}) + binomial({N},{N-r-1}), {a})"])


@B.kind("reverse", 2, [9, 12, 15])
def _(d):
    a = cb(d, 2)
    assert cnt(range(d + 1), 2) - cnt(range(d), 2) == d
    return P(f"Бүлэгт нэг хүн шинээр нэмэгдэхэд жижүүр хийх хоёр хүнийг томилох аргын тоо {W(d, 'ins')} нэмэгдэв. Хоёр жижүүр ижил үүрэгтэй. Шинэ хүн ирэхээс өмнө хэдэн арга байсан бэ?", f"Two people of a group are named for duty, both with the same job. When one new person joined, the number of ways to do this grew by ${d}$. How many ways were there before the new person came?",
             n(a), [(n(cb(d + 1, 2)), "after-not-before", ("Энэ нь шинэ хүн ирснээс хойшхи аргын тоо.", "That is the number of ways after the new person came.")), (n(cb(d - 1, 2)), "off-by-one", (f"Өмнө нь ${d-1}$ хүн байсан гэж үзжээ. Шинэ хүн хуучин хүн бүртэй нэг хос үүсгэнэ.", f"That takes ${d-1}$ people before. The new person makes one pair with each old member.")), (n(d), "one-part", ("Энэ нь зөвхөн нэмэгдсэн аргын тоо.", "That is only the number of new ways."))],
             (f"Шинэ хүн хуучин хүн бүртэй нэг хос үүсгэнэ. Тэгэхээр өмнө нь ${d}$ хүн байжээ. ${C(d, 2)} = \\frac{{{d} \\cdot {d-1}}}{{2}} = {a}$.", f"The new person makes one new pair with each old member, so there were ${d}$ people before. ${C(d, 2)} = \\frac{{{d} \\cdot {d-1}}}{{2}} = {a}$."),
             ("Нэмэгдсэн хос бүрд шинэ хүн орно.", "Every new pair contains the new person."), [f"Eq(binomial({d+1},2) - binomial({d},2), {d})", f"Eq(binomial({d},2), {a})"])


@B.kind("reverse", 2, [8, 10, 12])
def _(m):
    T = 1 + m + cb(m, 2)
    assert T == sum(cnt(range(m), i) for i in range(3)) and [q for q in range(1, 60) if 1 + q + cb(q, 2) == T] == [m]
    return P(f"Кафед зайрмагийг нэмэлтгүй, нэг нэмэлттэй эсвэл хоёр өөр нэмэлттэй захиалж болно. Ингэхэд нийт ${T}$ өөр захиалга гарна. Кафед хэдэн төрлийн нэмэлт байгаа вэ?", f"A café sells ice cream with no topping, one topping or two different toppings. This makes ${T}$ different orders in all. How many toppings does the café have?",
             n(m), [(n(cb(m, 2)), "one-part", ("Энэ нь хоёр нэмэлттэй захиалгын тоо.", "That is the number of orders with two toppings.")), (n(m + 1), "off-by-one", (f"Ингэвэл $1 + {m+1} + {C(m+1, 2)} = {1 + m + 1 + cb(m+1, 2)}$ захиалга гарах байсан.", f"That would give $1 + {m+1} + {C(m+1, 2)} = {1 + m + 1 + cb(m+1, 2)}$ orders.")), (n(T - 1), "one-part", ("Энэ нь дор хаяж нэг нэмэлттэй захиалгын тоо.", "That is the number of orders with at least one topping."))],
             (f"Нэмэлтийн тоог $n$ гэе. $1 + n + \\frac{{n(n-1)}}{{2}} = {T}$, $n(n+1) = {2*(T-1)} = {m} \\cdot {m+1}$. Иймд $n = {m}$.", f"Let $n$ be the number of toppings. $1 + n + \\frac{{n(n-1)}}{{2}} = {T}$, $n(n+1) = {2*(T-1)} = {m} \\cdot {m+1}$. So $n = {m}$."),
             ("Нэмэлтийн тоог $n$ гээд гурван тохиолдлыг нэмж тэгшитгэл зохиогоорой.", "Call the number of toppings $n$ and add the three cases to get an equation."), [f"Eq(1 + {m} + binomial({m},2), {T})"])


ASN = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}
assert cb(3, 2) == 3 and cb(4, 2) > 4 and all(cb(m, 2) == cb(m, m - 2) for m in range(3, 40))
assert not any(cb(m, 2) == p for m in range(4, 60) for p in range(2, 2000) if all(p % q for q in range(2, int(p ** .5) + 1)))


@B.kind("explain", 3, [
    ("s", ("$n \\ge 3$ бол $C_n^2$ нь $n$ тооноос их байна.", "If $n \\ge 3$, then $C_n^2$ is greater than $n$."),
     ("$n = 3$ үед $C_3^2 = 3$ буюу тэнцүү. $n = 4$ үед $C_4^2 = 6$ нь $4$-өөс их. Иймд заримдаа үнэн.", "For $n = 3$ we get $C_3^2 = 3$, which is equal. For $n = 4$ we get $C_4^2 = 6$, which is greater than $4$. So it is sometimes true."),
     ("Хамгийн бага $n$ тооноос эхлээд хоёр, гурван утга туршаарай.", "Try two or three values, starting with the smallest $n$."), ["Eq(binomial(3,2), 3)", "binomial(4,2) > 4"]),
    ("a", ("$n \\ge 3$ бол $n$ хүнээс $2$ хүний баг бүрдүүлэх аргын тоо $n - 2$ хүний баг бүрдүүлэх аргын тоотой тэнцүү.", "If $n \\ge 3$, then $n$ people can form as many teams of $2$ as teams of $n - 2$."),
     ("Багт $2$ хүн орох бүрд $n - 2$ хүн гадна үлдэнэ. Тиймээс $C_n^2 = C_n^{n-2}$ үргэлж биелнэ.", "Each time $2$ people are taken, $n - 2$ people are left out. So $C_n^2 = C_n^{n-2}$ always holds."),
     ("Багт ороогүй хүмүүсийг хараарай.", "Look at the people who are not in the team."), ["Eq(binomial(3,2), binomial(3,1))", "Eq(binomial(9,2), binomial(9,7))"]),
    ("n", ("$n \\ge 4$ бол $C_n^2$ анхны тоо байна.", "If $n \\ge 4$, then $C_n^2$ is a prime number."),
     ("$C_n^2 = \\frac{n(n-1)}{2}$. $n$, $n - 1$ хоёрын нэг нь тэгш тул $2$-т хуваасны дараа $1$-ээс их хоёр натурал тооны үржвэр үлдэнэ. Иймд анхны тоо хэзээ ч болохгүй.", "$C_n^2 = \\frac{n(n-1)}{2}$. One of $n$, $n - 1$ is even, so after dividing by $2$ a product of two natural numbers greater than $1$ is left. So it is never prime."),
     ("$C_n^2$ тоог хоёр натурал тооны үржвэр болгон бичээрэй.", "Write $C_n^2$ as a product of two natural numbers."), ["Eq(binomial(4,2), 2*3)", "Eq(binomial(7,2), 7*3)"]),
])
def _(k, claim, why, hint, chk):
    say = {"s": ("Нөхцөлд тохирох $n$ бүр ижил хариу өгөх үү? Хэд хэдэн утгаар шалгаж, ерөнхий томьёог хараарай.", "Does every allowed $n$ give the same verdict? Test several values and look at the general formula."),
           "a": ("Дүгнэлт таарахгүй байх $n$ байгаа. Хамгийн бага утгуудаас эхлэн шалгаарай.", "There is an $n$ for which the claim fails. Test from the smallest values up."), "n": ("Дүгнэлт таарах $n$ байгаа. Хэд хэдэн утга дээр бодож үзээрэй.", "There is an $n$ for which the claim holds. Work it out for several values.")}
    return P(f"«{claim[0]}» Энэ дүгнэлт хэр олон удаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурвын нэгийг бичээрэй.", f"“{claim[1]}” How often is this claim true? Write one of the three answers: always, sometimes, never.",
             ASN[k], [(ASN[j], "one-example", say[j]) for j in "asn" if j != k] + [(("зөвхөн $n$ тэгш үед", "only when $n$ is even"), "parity", ("$n = 5$ ба $n = 6$ гэж шалгаарай. Тэгш, сондгой нь хамаагүй.", "Test $n = 5$ and $n = 6$. Even or odd makes no difference."))],
             why, hint, chk)


# ---------------------------------------------------------------- C
CC = Part("C", 2, ("Хэд хэдэн бүлгээс авах", "Taking from several groups"),
          ("Бүлэг бүрээс авах аргыг тус тусад нь олоод үржүүлнэ.", "Find the number of ways for each group and multiply."),
          ("Хэд хэдэн бүлгээс тодорхой тоогоор авах аргыг тоолох.", "Count the ways of taking a fixed number from each of several groups."),
          ("«Ба» гэвэл үржүүлнэ, «эсвэл» гэвэл нэмнэ.", "“And” means multiply, “or” means add."))


@CC.kind("figure", 1, [((6, 2), (5, 1), (4, 2)), ((5, 3), (7, 2), (3, 1)), ((4, 2), (6, 3), (8, 1))])
def _(*g):
    cs = [cb(*q) for q in g]
    a = math.prod(cs)
    N, r = sum(q[0] for q in g), sum(q[1] for q in g)
    who = [i for i, q in enumerate(g) for _ in range(q[0])]
    assert a == cnt(range(N), r, lambda s: [sum(who[i] == j for i in s) for j in range(3)] == [q[1] for q in g])
    t = lambda h, x, y, f: table([h, *map(f, (9, 10, 11))], [[x, *[f"${q[0]}$" for q in g]], [y, *[f"${q[1]}$" for q in g]]])
    ps = math.prod(pm(*q) for q in g)
    return P(f"Дугуйлангийн гурван ангийн сурагчдаас нэг баг бүрдүүлнэ. Багийн гишүүд тэгш эрхтэй.{t('', 'Нийт сурагч', 'Багт орох', lambda c: f'${c}$-р анги')}Хэдэн өөр баг байж болох вэ?", f"One team is formed from the pupils of three grades in a club. Its members have equal roles.{t('', 'Pupils', 'In the team', lambda c: f'Grade ${c}$')}How many different teams are possible?",
             n(a), [(n(sum(cs)), "added", ("Гурван тоог нэмжээ. Баг бүрд гурван анги тус бүрээс сурагч орох тул үржүүлнэ.", "That adds the three numbers. Every team takes pupils from all three grades, so multiply.")), (n(cb(N, r)), "whole-pool", ("Бүх сурагчаас чөлөөтэй авчээ. Анги бүрээс хэд орохыг өгсөн.", "That takes freely from all the pupils. The number from each grade is fixed.")), (n(ps), "order-counted")],
             (f"${times(C(*q) for q in g)} = {times(cs)} = {a}$.",) * 2,
             ("Анги бүрийн хувьд хэсэглэлийг тусад нь бодоорой.", "Work out one combination for each grade."), [f"Eq({'*'.join(f'binomial({x},{y})' for x, y in g)}, {a})"])


@CC.kind("figure", 2, [(4, 3), (5, 3), (4, 4)])
def _(w, h):
    a = cb(w + 1, 2) * cb(h + 1, 2)
    assert a == sum((w - i + 1) * (h - j + 1) for i in range(1, w + 1) for j in range(1, h + 1))
    pts, objs = {}, []
    for i in range(w + 1):
        pts[f"b{i}"], pts[f"t{i}"] = (i, 0), (i, h)
        objs.append(seg(f"b{i}", f"t{i}"))
    for j in range(h + 1):
        pts[f"l{j}"], pts[f"r{j}"] = (0, j), (w, j)
        objs.append(seg(f"l{j}", f"r{j}"))
    return P("Зураг дээрх торны шугамуудаас хэдэн тэгш өнцөгт үүсэх вэ? Квадрат бас тэгш өнцөгт. Жижиг, том бүгдийг тоолоорой.", "How many rectangles are formed by the lines of the grid in the figure? Squares count as rectangles. Count the small ones and the large ones.",
             n(a), [(n(w * h), "smallest-only", ("Зөвхөн хамгийн жижиг нүднүүдийг тоолжээ.", "That counts only the smallest cells.")), (n(cb(w, 2) * cb(h, 2)), "cells-not-lines", (f"Шугамын оронд нүдийг тоолжээ. Босоо шугам ${w+1}$, хэвтээ шугам ${h+1}$ байна.", f"That counts cells instead of lines. There are ${w+1}$ upright lines and ${h+1}$ level ones.")), (n(cb(w + 1, 2) + cb(h + 1, 2)), "added", ("Босоо, хэвтээ шугамын хосын тоог нэмжээ. Тэгш өнцөгтөд хоёр хос хоёулаа хэрэгтэй тул үржүүлнэ.", "That adds the two numbers of pairs. A rectangle needs both pairs, so multiply."))],
             (f"Тэгш өнцөгтийг $2$ босоо, $2$ хэвтээ шугам тодорхойлно: ${C(w+1, 2)} \\cdot {C(h+1, 2)} = {cb(w+1, 2)} \\cdot {cb(h+1, 2)} = {a}$.", f"A rectangle is fixed by $2$ upright and $2$ level lines: ${C(w+1, 2)} \\cdot {C(h+1, 2)} = {cb(w+1, 2)} \\cdot {cb(h+1, 2)} = {a}$."),
             ("Нэг тэгш өнцөгтийн талууд хэдэн босоо, хэдэн хэвтээ шугам дээр байх вэ?", "How many upright and how many level lines hold the sides of one rectangle?"), [f"Eq(binomial({w+1},2)*binomial({h+1},2), {a})"], fig=geo_fig(pts, objs, height=165))


@CC.kind("reverse", 2, [(5, 1, 6, 2), (4, 2, 7, 2), (6, 2, 5, 3)])
def _(b, rb, g, rg):
    T = cb(b, rb) * cb(g, rg)
    assert T == cnt(two(g, b), rb + rg, lambda s: firsts(s) == rg) and [q for q in range(1, 40) if cb(b, rb) * cb(q, rg) == T] == [g]
    t = lambda x, y, u, v: table(["", x, y], [[u, "?", f"${b}$"], [v, f"${rg}$", f"${rb}$"]])
    G = cb(g, rg)
    return P(f"Ангийн сурагчдаас тэгш эрхтэй гишүүдтэй баг бүрдүүлнэ. Ийм баг нийт ${T}$ байж болно.{t('Охин', 'Хөвгүүн', 'Ангид', 'Багт')}Ангид хэдэн охин байгаа вэ?", f"A team whose members have equal roles is formed from a class. There are ${T}$ possible teams in all.{t('Girls', 'Boys', 'In the class', 'In the team')}How many girls are in the class?",
             n(g), [(n(G), "one-part", ("Энэ нь охидыг авах аргын тоо. Охидын тоог олоорой.", "That is the number of ways to take the girls. Find the number of girls.")), (n(b + g), "one-part", ("Энэ нь ангийн нийт сурагчийн тоо.", "That is the number of all the pupils in the class.")), (n(g - 1), "off-by-one", (f"Ингэвэл охидыг ${C(g-1, rg)} = {cb(g-1, rg)}$ янзаар л авна.", f"Then the girls could be taken in only ${C(g-1, rg)} = {cb(g-1, rg)}$ ways."))],
             (f"Хөвгүүдийг ${C(b, rb)} = {cb(b, rb)}$ янзаар авна. Охидыг авах аргын тоо $\\frac{{{T}}}{{{cb(b, rb)}}} = {G}$. ${C(g, rg)} = {G}$ тул охин ${g}$.", f"The boys can be taken in ${C(b, rb)} = {cb(b, rb)}$ ways, so the girls in $\\frac{{{T}}}{{{cb(b, rb)}}} = {G}$ ways. ${C(g, rg)} = {G}$, so there are ${g}$ girls."),
             ("Эхлээд хөвгүүдийг авах аргын тоогоор хуваагаарай.", "First divide by the number of ways to take the boys."), [f"Eq(binomial({b},{rb})*binomial({g},{rg}), {T})"])


def deck(m):
    return [(v, c) for v in range(m) for c in range(4)]


def shape(s):
    v = [q[0] for q in s]
    return sorted(v.count(x) for x in set(v))


@CC.kind("multi-step", 3, [(6, 4, 2), (5, 1, 3), (7, 6, 7)])
def _(m, p, q):
    a = m * 4 * (m - 1) * 6
    assert a == cnt(deck(m), 5, lambda s: shape(s) == [2, 3])
    return P(f"Хайрцагт $4$ өнгийн карт байна. Өнгө бүрд $1$-ээс ${m}$ хүртэлх тоог нэг нэг карт дээр бичжээ. $5$ картын гурав нь нэг ижил тоотой, үлдсэн хоёр нь өөр нэг ижил тоотой байх ёстой. Зурагт нэг жишээ байна. Ийм $5$ картыг хэдэн янзаар авч болох вэ? Дараалал хамаагүй.",
             f"A box holds cards of $4$ colours. In each colour the numbers from $1$ to ${m}$ are written on one card each. Of $5$ cards, three must share one number and the other two must share another number. The figure shows one example. In how many ways can such $5$ cards be taken? Order does not matter.",
             n(a), [(n(a // 2), "roles-lost", ("Хоёр тоог тэгш эрхтэй гэж үзжээ. Гурван карт дээрх тоо, хоёр карт дээрх тоо хоёр өөр үүрэгтэй.", "That treats the two numbers as equals. The number on three cards and the number on two cards have different roles.")), (n(m * 4 * 6), "one-part", ("Хоёр карт дээрх тоог авах боломжийг тооцоогүй байна.", "The number on the two cards can also vary. That was left out.")), (n(m * 4 * m * 6), "pool-not-reduced", ("Хоёр карт дээрх тоо гурван карт дээрх тооноос өөр байх ёстой.", "The number on the two cards must differ from the number on the three."))],
             (f"Гурван картын тоо ${m}$ янз, өнгө нь ${C(4, 3)} = 4$ янз. Хоёр картын тоо ${m-1}$ янз, өнгө нь ${C(4, 2)} = 6$ янз. ${m} \\cdot 4 \\cdot {m-1} \\cdot 6 = {a}$.", f"The number on the three cards: ${m}$ ways, their colours: ${C(4, 3)} = 4$. The number on the two cards: ${m-1}$ ways, their colours: ${C(4, 2)} = 6$. ${m} \\cdot 4 \\cdot {m-1} \\cdot 6 = {a}$."),
             ("Эхлээд тоог нь, дараа нь өнгийг нь тогтоогоорой.", "First fix the numbers, then the colours."), [f"Eq({m}*binomial(4,3)*{m-1}*binomial(4,2), {a})"], fig=slots([p, p, p, q, q]))


@CC.kind("compare", 3, [(8, 3, 2), (7, 2, 2), (6, 2, 1)])
def _(N, u, v):
    yes, no = cb(N, u) * cb(N, v), cb(N, u) * cb(N - u, v)
    d = yes - no
    assert d == sum(1 for s in sub(range(N), u) for t in sub(range(N), v) if set(s) & set(t))
    return P(f"Дугуйлангийн ${N}$ хүнээс хоёр ажилд хүн томилно.{table(['Ажил', 'Хэдэн хүн'], [['Тайз засах', f'${u}$'], ['Хөгжим бэлдэх', f'${v}$']])}Нэг ажил хийх хүмүүс тэгш эрхтэй. Нэг хүнд хоёр ажлыг зэрэг өгч болдог бол болдоггүй үеийнхээс аргын тоо хэдээр олон вэ?", f"People are named for two jobs from the ${N}$ members of a club.{table(['Job', 'People'], [['Set up the stage', f'${u}$'], ['Prepare the music', f'${v}$']])}People doing the same job have equal roles. How many more ways are there if one person may be given both jobs than if nobody may?",
             n(d), [(n(yes), "one-part", ("Энэ нь хоёр ажлыг зэрэг өгч болдог үеийн тоо. Нөгөө тоог нь хасна.", "That is the count when both jobs are allowed. Subtract the other count.")), (n(no), "one-part", ("Энэ нь хоёр ажлыг зэрэг өгч болдоггүй үеийн тоо.", "That is the count when nobody may have both jobs.")), (n(cb(N, v) - cb(N - u, v)), "one-group-forgotten", ("Тайз засах хүмүүсийг авах аргын тоогоор үржүүлээгүй байна.", "The ways to take the stage group were not multiplied in."))],
             (f"Болдог үед: ${C(N, u)} \\cdot {C(N, v)} = {yes}$. Болдоггүй үед: ${C(N, u)} \\cdot {C(N-u, v)} = {no}$. ${yes} - {no} = {d}$.", f"Allowed: ${C(N, u)} \\cdot {C(N, v)} = {yes}$. Not allowed: ${C(N, u)} \\cdot {C(N-u, v)} = {no}$. ${yes} - {no} = {d}$."),
             ("Хоёр дахь ажилд хэдэн хүнээс авч болохыг хоёр тохиолдолд харьцуулаарай.", "Compare how many people are free for the second job in the two cases."), [f"Eq(binomial({N},{u})*(binomial({N},{v}) - binomial({N-u},{v})), {d})"])


@CC.kind("reverse", 2, [(8, 2, 6, 3), (9, 4, 5, 2), (7, 3, 10, 2)])
def _(g, x, b, y):
    a = g + b - x - y
    return P(f"Ангийн охид, хөвгүүдээс нэг баг бүрдүүлэх аргын тоог ${C(g, x)} \\cdot {C(b, y)}$ гэж бичжээ. Эхний үржигдэхүүн охидод хамаарна. Ангийн хэдэн сурагч багт орохгүй үлдэх вэ?", f"The number of ways to form a team from the girls and boys of a class is written as ${C(g, x)} \\cdot {C(b, y)}$. The first factor is about the girls. How many pupils of the class are not in the team?",
             n(a), [(n(x + y), "one-part", ("Энэ нь багийн хүний тоо.", "That is the number of people in the team.")), (n(g + b), "one-part", ("Энэ нь ангийн нийт сурагчийн тоо.", "That is the number of all the pupils.")), (n(g - x), "one-part", ("Энэ нь зөвхөн багт ороогүй охидын тоо.", "That is only the number of girls who are not in the team."))],
             (f"Ангид ${g} + {b} = {g+b}$ сурагч, багт ${x} + {y} = {x+y}$ хүн байна. ${g+b} - {x+y} = {a}$.", f"There are ${g} + {b} = {g+b}$ pupils in the class and ${x} + {y} = {x+y}$ in the team. ${g+b} - {x+y} = {a}$."),
             ("Доод тоо нь бүлэгт хэдэн хүн байгааг, дээд тоо нь хэдийг авахыг заана.", "The lower number says how many are in the group, the upper one how many are taken."), [f"Eq({g}+{b}-{x}-{y}, {a})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Дор хаяж ба хамгийн ихдээ", "At least and at most"),
         ("Зөвшөөрөгдсөн тохиолдлуудыг нэмэх үү, хориглосныг бүгдээс хасах уу? Богиныг нь хэрэглээрэй.", "Add the allowed cases, or subtract the forbidden ones from all? Use the shorter road."),
         ("«Дор хаяж», «хамгийн ихдээ» гэсэн нөхцөлийг тохиолдлоор эсвэл гүйцээлтээр тоолох.", "Count with “at least” and “at most” by cases or by the complement."),
         ("Тохиолдол бүрд яг хэд байхыг заавал тохиолдлууд давхцахгүй.", "Cases with exact numbers never overlap."))


@D.kind("stripped-drill", 1, [(6, 8, 7, 2), (7, 9, 8, 5), (4, 5, 6, 1)])
def _(r, g, b, k):
    seen = {firsts(s) for s in sub(two(g, b), r)}
    u, v = len([i for i in seen if i >= k]), len([i for i in seen if i < k])
    assert u == r - k + 1 and v == k
    ends = (f"Хасах: охин $0$-ээс ${k-1}$ хүртэл буюу ${v}$ тохиолдол.", f"Subtract: from $0$ to ${k-1}$ girls, that is ${v}$ cases.") if v > 1 else (f"Хасах: зөвхөн охингүй баг буюу ${v}$ тохиолдол.", f"Subtract: only the teams with no girl, that is ${v}$ case.")
    third = (tup(u, v - 1), "zero-missed", ("Охингүй багийн тохиолдлыг мартжээ.", "The case of a team with no girl was forgotten."))
    return P(f"${g}$ охин, ${b}$ хөвгүүнээс ${r}$ хүний баг бүрдүүлнэ. Багт дор хаяж ${k}$ охин орно. Багуудыг охидын тоогоор нь тохиолдолд хуваав. Зөвшөөрөгдсөн тохиолдлын тоо $u$, хориглосон тохиолдлын тоо $v$ бол $(u,\\ v)$ хосыг бичээрэй. Багийн тоог бодохгүй.",
             f"A team of ${r}$ is formed from ${g}$ girls and ${b}$ boys. It must have at least ${k}$ {'girl' if k == 1 else 'girls'}. The teams are split into cases by the exact number of girls. $u$ is the number of allowed cases and $v$ the number of forbidden cases. Write the pair $(u,\\ v)$. Do not count the teams.",
             tup(u, v), [(tup(u - 1, v), "end-missed", (f"Захын нэг тохиолдлыг орхижээ. Яг ${k}$ охинтой баг, яг ${r}$ охинтой баг хоёулаа зөвшөөрөгдөнө.", f"One end was missed. Teams with exactly ${k}$ and with exactly ${r}$ girls are both allowed.")), third, (tup(u - 1, v + 1), "at-least-strict", (f"Яг ${k}$ охинтой багийг хориглосон гэж үзжээ. «Дор хаяж» гэдэгт тэр тоо өөрөө орно.", f"That forbids teams with exactly ${k}$. “At least” includes that number itself."))],
             (f"Зөвшөөрөгдсөн нь охин {W(k, 'abl')} ${r}$ хүртэл буюу ${r} - {k} + 1 = {u}$ тохиолдол. " + ends[0].replace("Хасах:", "Хориглосон нь"), f"Allowed: from ${k}$ to ${r}$ girls, that is ${r} - {k} + 1 = {u}$ cases. " + ends[1].replace("Subtract:", "Forbidden:")),
             ("Багт байж болох охины тоог $0$-ээс эхлэн бүгдийг бичээд хоёр хуваагаарай.", "List every possible number of girls, starting with $0$, and split the list in two."), [f"Eq({r}-{k}+1, {u})", f"Eq({u}+{v}, {r}+1)"])


@D.kind("figure", 2, [(5, 4, 5, 3, 1), (6, 4, 5, 4, 1), (4, 6, 6, 2, 0)])
def _(p, q, r, k, least):
    cs = [(i, cb(p, i) * cb(q, r - i)) for i in (range(k, min(p, r) + 1) if least else range(max(0, r - q), k + 1))]
    a = sum(c for _, c in cs)
    assert a == cnt(two(p, q), r, lambda s: firsts(s) >= k if least else firsts(s) <= k)
    t = lambda h, u: table([h, "I", "II"], [[u, f"${p}$", f"${q}$"]])
    w = " + ".join(f"{C(p, i)} \\cdot {C(q, r-i)}" for i, _ in cs)
    exact = cb(p, k) * cb(q, r - k)
    rule = (f"Үүнээс дор хаяж ${k}$ нь I хэсгийнх байх ёстой.", f"at least ${k}$ of them must be from section I") if least else (f"Үүнээс хамгийн ихдээ ${k}$ нь I хэсгийнх байж болно.", f"at most ${k}$ of them may be from section I")
    slip = (n(cb(p, k) * cb(p + q - k, r - k)), "fixed-first", (f"Эхлээд I хэсгээс ${k}$ асуулт аваад үлдсэнийг бүгдээс авчээ. Ингэвэл зарим багцыг хэд хэдэн удаа тоолно.", f"That takes ${k}$ questions of section I first and the rest from everything, so some sets are counted several times.")) if least else (n(a - exact), "at-most-strict", (f"I хэсгээс яг ${k}$ асуулт авах тохиолдлыг орхижээ. «Хамгийн ихдээ» гэдэгт тэр тоо өөрөө орно.", f"The case of exactly ${k}$ questions from section I was left out. “At most” includes that number itself."))
    return P(f"Шалгалт хоёр хэсэгтэй.{t('Хэсэг', 'Асуултын тоо')}Сурагч яг ${r}$ асуултад хариулна. {rule[0]} Хариулах асуултуудыг хэдэн янзаар авч болох вэ?", f"A test has two sections.{t('Section', 'Questions')}A pupil answers exactly ${r}$ questions, and {rule[1]}. In how many ways can the pupil pick the questions?",
             n(a), [(n(exact), "one-part", (f"Энэ нь I хэсгээс яг ${k}$ асуулт авах үеийн тоо.", f"That is the count for exactly ${k}$ questions from section I.")), slip, (n(cb(p + q, r)), "all")],
             (f"${w} = {plus(c for _, c in cs)} = {a}$.",) * 2,
             ("I хэсгээс авах асуултын тоо ямар байж болохыг бүгдийг нь бичээрэй.", "List all the possible numbers of questions from section I."), [f"Eq({' + '.join(f'binomial({p},{i})*binomial({q},{r-i})' for i, _ in cs)}, {a})"])


@D.kind("multi-step", 2, [(6, 5, 4), (7, 4, 3), (5, 6, 5)])
def _(g, b, r):
    T = cb(g + b, r)
    a = T - cb(g, r) - cb(b, r)
    assert a == cnt(two(g, b), r, lambda s: 0 < firsts(s) < r)
    return P(f"Бүжигчид, дуучдаас тэгш эрхтэй ${r}$ хүний хамтлаг бүрдүүлнэ.{table(['', 'Бүжигчин', 'Дуучин'], [['Хүний тоо', f'${g}$', f'${b}$']])}Хамтлагт дор хаяж нэг бүжигчин, дор хаяж нэг дуучин орох ёстой. Хэдэн өөр хамтлаг байж болох вэ?", f"A group of ${r}$ people with equal roles is formed from dancers and singers.{table(['', 'Dancers', 'Singers'], [['People', f'${g}$', f'${b}$']])}The group must have at least one dancer and at least one singer. How many different groups are possible?",
             n(a), [(n(T), "all"), (n(T - cb(g, r)), "one-forbidden-case", ("Зөвхөн бүжигчдээс бүрдсэн хамтлагийг хасжээ. Зөвхөн дуучдаас бүрдсэнийг бас хасна.", "Only the groups made of dancers alone were taken away. Take away those of singers alone as well.")), (n(g * b * cb(g + b - 2, r - 2)), "fixed-first", ("Нэг бүжигчин, нэг дуучныг эхлээд аваад үлдсэнийг бүгдээс авчээ. Ингэвэл нэг хамтлагийг давхар тоолно.", "That takes one dancer and one singer first and the rest from everyone, so the same group is counted more than once."))],
             (f"Бүгд: ${C(g+b, r)} = {T}$. Зөвхөн бүжигчид: ${C(g, r)} = {cb(g, r)}$, зөвхөн дуучид: ${C(b, r)} = {cb(b, r)}$. ${T} - {cb(g, r)} - {cb(b, r)} = {a}$.", f"All: ${C(g+b, r)} = {T}$. Dancers only: ${C(g, r)} = {cb(g, r)}$, singers only: ${C(b, r)} = {cb(b, r)}$. ${T} - {cb(g, r)} - {cb(b, r)} = {a}$."),
             ("Нөхцөлийг зөрчсөн хамтлаг ямар бүрэлдэхүүнтэй байх вэ?", "What do the groups that break the rule look like?"), [f"Eq(binomial({g+b},{r}) - binomial({g},{r}) - binomial({b},{r}), {a})"])


@D.kind("explain", 3, [(6, 5), (5, 3), (4, 5)])
def _(m, r):
    T = cb(2 * m, r)
    a, h = T // 2, (r + 1) // 2
    assert a == cnt(two(m, m), r, lambda s: firsts(s) > r - firsts(s)) and T % 2 == 0
    e = cb(m, h) * cb(m, r - h)
    return P(f"${m}$ охин, ${m}$ хөвгүүнээс тэгш эрхтэй ${r}$ хүний баг бүрдүүлнэ. Охин нь хөвгүүнээсээ олон хэдэн баг байж болох вэ?", f"A team of ${r}$ people with equal roles is formed from ${m}$ girls and ${m}$ boys. How many possible teams have more girls than boys?",
             n(a), [(n(T), "all"), (n(e), "one-part", (f"Энэ нь яг ${h}$ охинтой багийн тоо. Охин үүнээс ч олон байж болно.", f"That is the number of teams with exactly ${h}$ girls. There may be even more girls.")), (n(cb(m, h)), "one-group-forgotten", ("Зөвхөн охидыг авчээ. Багийн үлдсэн хүмүүсийг тооцоогүй байна.", "That takes only the girls. The rest of the team was not counted."))],
             (f"${r}$ сондгой тул охин, хөвгүүн тэнцүү байж чадахгүй. Охин, хөвгүүний үүргийг солиход охин олонтой баг бүр хөвгүүн олонтой нэг багтай хосолно. Иймд бүх багийн яг хагас нь: ${C(2*m, r)} = {T}$, $\\frac{{{T}}}{{2}} = {a}$.", f"${r}$ is odd, so the numbers of girls and boys cannot be equal. Swapping the roles of girls and boys pairs each team with more girls with a team with more boys. So it is exactly half of all: ${C(2*m, r)} = {T}$, $\\frac{{{T}}}{{2}} = {a}$."),
             ("Охин олонтой баг, хөвгүүн олонтой баг хоёрын тоог харьцуулаарай.", "Compare the number of teams with more girls and the number with more boys."), [f"Eq(binomial({2*m},{r})/2, {a})"])


@D.kind("figure", 3, [(3, 4, 2), (4, 3, 3), (2, 3, 5)])
def _(p, q, s):
    N = p + q + s
    V = [(0, 0), (9, 0), (3.2, 6.2)]
    pts, col = dict(zip("uvw", V)), []
    for side, k in enumerate((p, q, s)):
        (x0, y0), (x1, y1) = V[side], V[(side + 1) % 3]
        for i in range(1, k + 1):
            t = i / (k + 1)
            pts[f"d{side}{i}"] = (x0 + t * (x1 - x0), y0 + t * (y1 - y0))
            col.append(f"d{side}{i}")
    area = lambda u, v, w: abs((v[0] - u[0]) * (w[1] - u[1]) - (w[0] - u[0]) * (v[1] - u[1]))
    a = cnt([pts[i] for i in col], 3, lambda t: area(*t) > 1e-6)
    T, bad = cb(N, 3), [cb(k, 3) for k in (p, q, s)]
    assert a == T - sum(bad)
    f = geo_fig(pts, [polygon("u", "v", "w")], show=col, height=175)
    for d in f["geo"]["points"]:
        d["label"] = " "
    return P("Зурагт том гурвалжны талууд дээр цэгүүд тэмдэглэжээ. Тэмдэглэсэн цэгүүдийн гурвыг орой болгож хэдэн гурвалжин байгуулж болох вэ? Том гурвалжны өөрийнх нь орой тоонд орохгүй.", "In the figure points are marked on the sides of a large triangle. How many triangles have three of the marked points as vertices? The vertices of the large triangle itself are not used.",
             n(a), [(n(T), "all", ("Нэг тал дээрх гурван цэг гурвалжин үүсгэхгүй. Тэдгээрийг хасна.", "Three points on one side make no triangle. Take those away.")), (n(p * q * s), "one-each-side", ("Зөвхөн гурван өөр тал дээр оройтой гурвалжныг тоолжээ. Нэг тал дээр хоёр орой байж болно.", "That counts only triangles with a vertex on each side. Two vertices may be on the same side.")), (n(T - 3), "sides-not-triples", ("Талын тоог хасжээ. Нэг тал дээрх гурван цэгийг авах аргын тоог хасна.", "That subtracts the number of sides. Subtract the ways to take three points on one side."))],
             (f"Зурагт ${N}$ цэг байна: ${C(N, 3)} = {T}$. Нэг тал дээрх гурван цэгийг авах арга: ${plus(bad)} = {sum(bad)}$. ${T} - {sum(bad)} = {a}$.", f"There are ${N}$ points: ${C(N, 3)} = {T}$. Ways to take three points on one side: ${plus(bad)} = {sum(bad)}$. ${T} - {sum(bad)} = {a}$."),
             ("Ямар үед гурван цэг гурвалжин үүсгэхгүй вэ?", "When do three points fail to make a triangle?"), [f"Eq(binomial({N},3) - {' - '.join(f'binomial({k},3)' for k in (p, q, s))}, {a})"], fig=f)


@D.kind("reverse", 3, [(3, 9), (4, 10), (2, 12)])
def _(w, N):
    f = lambda q: cb(q, 2) - cb(q - w, 2)
    T = f(N)
    assert T == cnt(two(w, N - w), 2, lambda s: firsts(s) >= 1) and [q for q in range(w + 1, 60) if f(q) == T] == [N]
    return P(f"$n$ хүний ${w}$ нь машин барьж чадна. Тэднээс тэгш эрхтэй хоёр хүнийг явуулна. Дор хаяж нэг нь машин барьж чаддаг байх ${T}$ арга байдаг бол $n$ хэдтэй тэнцүү вэ?", f"${w}$ of $n$ people can drive. Two of these people are sent, with equal roles. There are ${T}$ ways to do it so that at least one of the two can drive. Find $n$.",
             n(N), [(n(N - w), "one-part", ("Энэ нь машин барьж чаддаггүй хүний тоо.", "That is the number of people who cannot drive.")), (n(N - 1), "off-by-one", (f"Ингэвэл аргын тоо ${f(N-1)}$ болно.", f"That would give ${f(N-1)}$ ways.")), (n(N + 1), "off-by-one", (f"Ингэвэл аргын тоо ${f(N+1)}$ болно.", f"That would give ${f(N+1)}$ ways."))],
             (f"Хоёулаа чаддаг: ${C(w, 2)} = {cb(w, 2)}$. Яг нэг нь чаддаг: ${w}(n - {w})$. ${cb(w, 2)} + {w}(n - {w}) = {T}$, $n - {w} = {N-w}$, $n = {N}$.", f"Both can drive: ${C(w, 2)} = {cb(w, 2)}$. Exactly one can: ${w}(n - {w})$. ${cb(w, 2)} + {w}(n - {w}) = {T}$, $n - {w} = {N-w}$, $n = {N}$."),
             ("Хоёулаа чаддаг, яг нэг нь чаддаг гэсэн хоёр тохиолдлыг $n$-ээр илэрхийлээрэй.", "Write the two cases, both can drive and exactly one can, with $n$."), [f"Eq(binomial({w},2) + {w}*({N}-{w}), {T})"])


# ---------------------------------------------------------------- E
EE = Part("E", 2, ("Нөхцөлтэй баг", "Teams with conditions"),
          ("Эхлээд нөхцөл хэнд хамаарч байгааг олж, тэдний байж болох тохиолдлыг бичээрэй.", "First find whom the condition is about and write the cases that are possible for them."),
          ("Заавал орох, хамт орохгүй, бие биеэсээ хамаарах нөхцөлтэй багийг тоолох.", "Count teams with people who must, must not or may only come together."),
          ("Заавал орох хүний суудлыг, орохгүй хүнийг эхлээд хасаад үлдсэнийг тоолно.", "Take away the seat of a person who is in and the person who is out, then count the rest."))


@EE.kind("direct", 1, [(10, 4), (9, 3), (11, 5)])
def _(N, r):
    h = cb(N - 2, r - 1)
    a = 2 * h
    assert a == cnt(range(N), r, lambda s: (0 in s) != (1 in s))
    return P(f"Бүлгийн ${N}$ сурагчаас тэгш эрхтэй ${r}$ хүний баг бүрдүүлнэ. Бүлэгт ихэр Ану, Анир хоёр бий. Тэдний яг нэг нь багт орох ёстой. Хэдэн баг байж болох вэ?", f"A team of ${r}$ people with equal roles is formed from a group of ${N}$ pupils. The twins Anu and Anir are in the group, and exactly one of them must be in the team. How many teams are possible?",
             n(a), [(n(h), "one-part", ("Зөвхөн нэг ихэр орсон багийг тоолжээ. Нөгөө нь орсон баг бас бий.", "That counts only the teams with one of the twins by name. The other twin may be the one who is in.")), (n(cb(N - 2, r - 2)), "both-in", ("Энэ нь ихрүүд хоёулаа орсон багийн тоо.", "That is the number of teams with both twins.")), (n(cb(N, r) - cb(N - 2, r - 2)), "neither-kept", ("Ихрүүдийн аль нь ч ороогүй багийг хасаагүй байна.", "The teams with neither twin were not taken out."))],
             (f"Орох ихрийг $2$ янзаар авна. Үлдсэн ${r-1}$ хүнийг бусад ${N-2}$ сурагчаас авна: $2 \\cdot {C(N-2, r-1)} = 2 \\cdot {h} = {a}$.", f"The twin who is in can be either of $2$. The other ${r-1}$ people come from the remaining ${N-2}$ pupils: $2 \\cdot {C(N-2, r-1)} = 2 \\cdot {h} = {a}$."),
             ("Нэг ихэр орвол нөгөө нь орохгүй. Үлдсэн суудлыг хэнээс дүүргэх вэ?", "If one twin is in, the other is out. From whom are the other seats filled?"), [f"Eq(2*binomial({N-2},{r-1}), {a})"])


@EE.kind("multi-step", 2, [(9, 4), (8, 3), (10, 3)])
def _(N, r):
    T, bad = cb(N, r), cb(N - 2, r - 1)
    a = T - bad
    assert a == cnt(range(N), r, lambda s: 0 not in s or 1 in s)
    return P(f"${N}$ хүнээс ${r}$ нь аялалд явна, бүгд тэгш эрхтэй. Тэдний дунд бага насны Анужин, түүний эгч Болор бий. Анужин явбал Болор заавал явна. Болор Анужингүй ч явж болно. Явах хүмүүсийг хэдэн янзаар бүрдүүлж болох вэ?", f"${r}$ of ${N}$ people go on a trip, all with equal roles. Among the people are little Anujin and her elder sister Bolor. If Anujin goes, Bolor must go too. Bolor may go without Anujin. In how many ways can the group be made up?",
             n(a), [(n(cb(N - 2, r - 2)), "one-part", ("Энэ нь эгч дүүс хоёулаа явах үеийн тоо.", "That is the count when both sisters go.")), (n(cb(N - 2, r - 2) + cb(N - 2, r)), "both-or-neither", ("Болор Анужингүй явах тохиолдлыг орхижээ.", "The case when Bolor goes without Anujin was left out.")), (n(T - cb(N - 2, r - 2)), "wrong-case-removed", ("Хоёулаа явах бүлгийг хасжээ. Харин тэр нь зөвшөөрөгдөнө.", "The groups with both sisters were taken away, but those are allowed."))],
             (f"Зөвхөн «Анужин явж, Болор явахгүй» тохиолдол хориотой: ${C(N-2, r-1)} = {bad}$. ${C(N, r)} - {C(N-2, r-1)} = {T} - {bad} = {a}$.", f"Only the case “Anujin goes and Bolor does not” is forbidden: ${C(N-2, r-1)} = {bad}$. ${C(N, r)} - {C(N-2, r-1)} = {T} - {bad} = {a}$."),
             ("Нөхцөл ганцхан тохиолдлыг хориглоно. Тэр ямар тохиолдол вэ?", "The rule forbids just one case. What is it?"), [f"Eq(binomial({N},{r}) - binomial({N-2},{r-1}), {a})"])


@EE.kind("figure", 3, [(6, ["AB", "BC", "DE"]), (7, ["AB", "CD", "EF"]), (7, ["AB", "BC", "DE", "EF"])])
def _(N, edges):
    L = "ABCDEFG"[:N]
    bad = lambda s: sum(set(e) <= set(s) for e in edges)
    T, e = cb(N, 3), len(edges)
    a, dbl = cnt(L, 3, lambda s: bad(s) == 0), cnt(L, 3, lambda s: bad(s) == 2)
    f = e * (N - 2)
    assert cnt(L, 3, lambda s: bad(s) == 3) == 0 and a == T - f + dbl
    pts = {x: (3 * math.cos(math.pi / 2 - 2 * math.pi * i / N), 3 * math.sin(math.pi / 2 - 2 * math.pi * i / N)) for i, x in enumerate("ADBECFG"[:N])}
    mid = (f"Нэг зураас ${N-2}$ багийг хориглоно: ${e} \\cdot {N-2} = {f}$.", f"One line forbids ${N-2}$ teams: ${e} \\cdot {N-2} = {f}$.")
    tail = (f" Хоёр зураастай ${dbl}$ баг байгаа. Ийм багийг хоёр удаа хассан тул нэг удаа буцааж нэмнэ: ${T} - {f} + {dbl} = {a}$.", f" There {'is' if dbl == 1 else 'are'} ${dbl}$ {'team' if dbl == 1 else 'teams'} with two lines, taken away twice, so add {'it' if dbl == 1 else 'them'} back once: ${T} - {f} + {dbl} = {a}$.") if dbl else (f" Нэг багт хоёр зураас орохгүй тул ${T} - {f} = {a}$.", f" No team has two lines, so ${T} - {f} = {a}$.")
    return P("Зургийн цэг бүр нэг хүүхэд. Хамт ажиллаж чадахгүй хоёр хүүхдийг зураасаар холбожээ. Ийм хоёр хүүхэд нэг багт орохгүй бол тэгш эрхтэй $3$ хүүхдийн хэдэн баг бүрдүүлж болох вэ?", "Each point in the figure is a child. A line joins two children who cannot work together. Such a pair may not be in one team. How many teams of $3$ children with equal roles are possible?",
             n(a), [(n(T), "all"), (n(T - e), "lines-not-teams", (f"Зураасны тоог хасжээ. Нэг зураас ${N-2}$ багийг хориглоно.", f"That subtracts the number of lines. One line forbids ${N-2}$ teams.")), *([(n(T - f), "subtracted-twice", ("Хоёр зураастай багийг хоёр удаа хасжээ.", "The teams with two lines were taken away twice."))] if dbl else []), (n(f), "forbidden-counted", ("Энэ нь хориглосон багийн тоо.", "That is the number of forbidden teams."))],
             (f"Бүх баг ${C(N, 3)} = {T}$. " + mid[0] + tail[0], f"All teams: ${C(N, 3)} = {T}$. " + mid[1] + tail[1]),
             ("Нэг зураасны хоёр хүүхэд хоёулаа орсон хэдэн баг байх вэ?", "How many teams contain both children of one line?"), [f"Eq({T} - {e}*({N}-2) + {dbl}, {a})"], fig=geo_fig(pts, [seg(*x) for x in edges], show=list(L), height=170))


@EE.kind("figure", 2, [(3, 2, 4), (4, 3, 2), (5, 2, 3)])
def _(x, c, y):
    N = x + c + y
    T = cb(N, 2)
    a = T - cb(x, 2) - cb(y, 2)
    who = ["E"] * x + ["EG"] * c + ["G"] * y
    assert a == cnt(range(N), 2, lambda s: {"E", "G"} <= set(who[s[0]] + who[s[1]]))
    return P("Венний диаграммд англи хэлтэй, герман хэлтэй ажилтны тоог үзүүлэв. Ажилтан бүр энэ хоёр хэлний ядаж нэгийг мэднэ. Зочинтой уулзах хоёр ажилтны дунд англи хэл мэддэг хүн ч, герман хэл мэддэг хүн ч байх ёстой. Хоёр хэлтэй нэг хүн байхад хангалттай. Хоёр ажилтан тэгш эрхтэй бол тэднийг хэдэн янзаар томилж болох вэ?", "The Venn diagram shows how many workers speak English and how many speak German. Every worker speaks at least one of the two languages. Two workers with equal roles meet a guest. Between them they must cover both languages, and one person who speaks both is enough. In how many ways can the two workers be named?",
             n(a), [(n(x * y), "both-speakers-forgotten", ("Хоёр хэлтэй хүмүүсийг оролцуулаагүй байна.", "The people who speak both languages were left out.")), (n(T), "all"), (n((x + c) * (y + c)), "fixed-first", ("Англи хэлтэй нэг, герман хэлтэй нэг хүнийг тусад нь авчээ. Ингэвэл нэг хүн хоёр удаа орох, нэг хос хоёр удаа тоологдох нь бий.", "That takes one English speaker and one German speaker separately, so one person may be taken twice and some pairs are counted twice."))],
             (f"Нийт ${N}$ хүн: ${C(N, 2)} = {T}$. Хоёулаа зөвхөн англи хэлтэй: ${C(x, 2)} = {cb(x, 2)}$, хоёулаа зөвхөн герман хэлтэй: ${C(y, 2)} = {cb(y, 2)}$. ${T} - {cb(x, 2)} - {cb(y, 2)} = {a}$.", f"${N}$ people in all: ${C(N, 2)} = {T}$. Both speak English only: ${C(x, 2)} = {cb(x, 2)}$, both speak German only: ${C(y, 2)} = {cb(y, 2)}$. ${T} - {cb(x, 2)} - {cb(y, 2)} = {a}$."),
             ("Ямар хос нэг хэлгүй үлдэх вэ?", "What kind of pair is missing a language?"), [f"Eq(binomial({N},2) - binomial({x},2) - binomial({y},2), {a})"], fig=venn(x, c, y, names=(("Англи", "English"), ("Герман", "German"))))


@EE.kind("multi-step", 3, [(9, 0), (11, 1), (13, 0)])
def _(N, odd):
    ev, od = N // 2, N - N // 2
    m, o = (od, ev) if odd else (ev, od)  # three of the first kind, or one of it and two of the other
    c1, c2 = cb(m, 3), m * cb(o, 2)
    a = c1 + c2
    assert a == cnt(range(1, N + 1), 3, lambda s: sum(s) % 2 == odd)
    q = ("сондгой", "odd") if odd else ("тэгш", "even")
    t1 = ("гурвуулаа сондгой", "all three odd") if odd else ("гурвуулаа тэгш", "all three even")
    t2 = ("нэг сондгой, хоёр тэгш", "one odd and two even") if odd else ("нэг тэгш, хоёр сондгой", "one even and two odd")
    more = lambda t: (f"Зөвхөн «{t[0]}» тохиолдлыг тоолжээ. Өөр нэг тохиолдол бий.", f"That counts only one case: {t[1]}. There is another.")
    return P(f"$1$-ээс ${N}$ хүртэлх натурал тоонуудаас өөр өөр гурван тоог дараалал харгалзахгүй авна. Гурван тооны нийлбэр {q[0]} байх хэдэн арга байна вэ?", f"Three different numbers are taken from the natural numbers from $1$ to ${N}$, and order does not matter. In how many ways is the sum of the three {q[1]}?",
             n(a), [(n(c1), "one-part", more(t1)), (n(c2), "one-part", more(t2)), (n(cb(N, 3)), "all")],
             (f"Тэгш тоо ${ev}$, сондгой тоо ${od}$ байна. {t1[0].capitalize()}: ${C(m, 3)} = {c1}$. {t2[0].capitalize()}: ${m} \\cdot {C(o, 2)} = {c2}$. Нийт ${c1} + {c2} = {a}$.", f"There are ${ev}$ even and ${od}$ odd numbers. For {t1[1]}: ${C(m, 3)} = {c1}$. For {t2[1]}: ${m} \\cdot {C(o, 2)} = {c2}$. In all ${c1} + {c2} = {a}$."),
             ("Нийлбэрийн тэгш, сондгойг хэдэн сондгой тоо авсан нь шийднэ.", "How many of the three are odd decides whether the sum is even or odd."), [f"Eq(binomial({m},3) + {m}*binomial({o},2), {a})"])


@EE.kind("figure", 3, [(11, 5), (10, 6), (12, 8)])
def _(N, m):
    lo, hi = m - 1, N - m
    a = cb(lo, 2) * cb(hi, 2)
    assert a == cnt(range(1, N + 1), 5, lambda s: s[2] == m)
    return P(f"$1$-ээс ${N}$ хүртэл дугаарласан ${N}$ картаас $5$ картыг авч, багаас их рүү нь эгнүүлэв. Зурагт зөвхөн дунд талын картын дугаар харагдаж байна. Ийм $5$ картыг хэдэн янзаар авсан байж болох вэ?", f"$5$ cards are taken from ${N}$ cards numbered from $1$ to ${N}$ and put in a row from the smallest to the largest. Only the number of the middle card is shown in the figure. In how many ways can such $5$ cards have been taken?",
             n(a), [(n(cb(lo, 2) + cb(hi, 2)), "added", ("Бага, их хоёр талын аргын тоог нэмжээ. Хоёр тал хоёулаа хэрэгтэй тул үржүүлнэ.", "That adds the ways for the two sides. Both sides are needed, so multiply.")), (n(cb(N - 1, 4)), "condition-forgotten", ("Үлдсэн $4$ картыг чөлөөтэй авчээ. Хоёр нь бага, хоёр нь их байх ёстой.", "That takes the other $4$ cards freely. Two must be smaller and two larger.")), (n(lo * hi), "one-each-side", ("Хоёр талаас нэг нэг карт авчээ. Тал бүрээс хоёр карт хэрэгтэй.", "That takes one card from each side. Each side needs two."))],
             (f"Дунд картаас бага ${lo}$ карт, их ${hi}$ карт байна. ${C(lo, 2)} \\cdot {C(hi, 2)} = {cb(lo, 2)} \\cdot {cb(hi, 2)} = {a}$.", f"There are ${lo}$ cards below the middle one and ${hi}$ above it. ${C(lo, 2)} \\cdot {C(hi, 2)} = {cb(lo, 2)} \\cdot {cb(hi, 2)} = {a}$."),
             ("Дунд картын зүүн талд ямар дугаартай карт байж болох вэ?", "What numbers can stand to the left of the middle card?"), [f"Eq(binomial({lo},2)*binomial({hi},2), {a})"], fig=slots(["", "", m, "", ""]))


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Авах ба байрлуулах", "Taking and arranging"),
          ("Дараалал хамаатай шат, хамаагүй шатыг ялгаарай.", "Tell the steps where order matters from the steps where it does not."),
          ("Хэсэглэл, сэлгэмэл хоёр хамт орсон бодлогыг шатаар нь бодох.", "Work step by step when combinations and arrangements come together."),
          ("Эхлээд авна, дараа нь байрлуулна. Бүлгүүд нэргүй бол тэдний дарааллын тоонд хуваана.", "Take first, arrange after. If the groups have no names, divide by the number of their orders."))

TASK = {"bag": (lambda N, r: (f"${N}$ өөр номоос ${r}$ номыг уутанд хийх", f"put ${r}$ of ${N}$ different books in a bag"), 1),
        "medal": (lambda N, r: (f"${N}$ гүйгчээс гуравт нь алт, мөнгө, хүрэл медаль өгөх", f"give gold, silver and bronze medals to three of ${N}$ runners"), 0),
        "lamps": (lambda N, r: (f"эгнээний ${N}$ чийдэнгээс яг ${N-r}$ чийдэнг асаах", f"switch on exactly ${N-r}$ of ${N}$ lamps in a row"), 1),
        "code": (lambda N, r: (f"${N}$ өөр үсгээс ${r}$ өөр үсэгтэй код зохиох", f"make a code of ${r}$ different letters from ${N}$ letters"), 0),
        "bench": (lambda N, r: (f"эгнээний ${N}$ сандлаас ${r}$ сандлыг улаан, бусдыг цагаанаар будах", f"paint ${r}$ of ${N}$ benches in a row red and the rest white"), 1),
        "diff": (lambda N, r: (f"${r}$ өөр номыг ${N}$ хүнд өгөх, нэг хүн нэгээс илүү авахгүй", f"give ${r}$ different books to ${N}$ people, at most one each"), 0),
        "same": (lambda N, r: (f"${r}$ ижил номыг ${N}$ хүнд өгөх, нэг хүн нэгээс илүү авахгүй", f"give ${r}$ identical books to ${N}$ people, at most one each"), 1)}


@FF.kind("figure", 1, [(7, 3, ("bag", "medal", "lamps", "diff")), (8, 3, ("code", "same", "bench", "medal")), (9, 4, ("diff", "lamps", "code", "same"))])
def _(N, r, ts):
    ids = "ABCD"
    good = [ids[i] for i, t in enumerate(ts) if TASK[t][1]]
    out = [x for x in ids if x not in good]
    c = cb(N, r)
    assert len(good) == 2 and ("medal" not in ts or r == 3)
    assert c == cnt(range(N), r) == cnt(range(N), N - r) and pm(N, r) == sum(1 for _ in perm(range(N), r))
    row = lambda k: [[f"${ids[i]}$", TASK[t][0](N, r)[k]] for i, t in enumerate(ts)]
    f = lambda *v: "$" + ",\\ ".join(v) + "$"
    return P(f"Хүснэгтэд дөрвөн ажил байна.{table(['Үсэг', 'Ажил'], row(0))}Яг ${c}$ янзаар хийж болох бүх ажлын үсгийг бичээрэй.", f"The table shows four tasks.{table(['Letter', 'Task'], row(1))}Write the letters of all the tasks that can be done in exactly ${c}$ ways.",
             f(*good), [(f(good[0]), "one-of-two", ("Өөр нэг ажил бас ийм тоотой. Ажил бүр нэг бүлэг авахтай адил эсэхийг бодоорой.", "One more task has the same count. For each task ask whether it is the same as taking one group.")), (f(*out), "order-counted", (f"Энэ хоёр ажилд солиход үр дүн өөрчлөгдөх тул арга ${r}!$ дахин олон.", f"In these two tasks a swap changes the result, so there are ${r}!$ times as many ways.")), (f(*sorted((good[1], out[0]))), "order-counted", (f"${out[0]}$ ажилд хоёр зүйлийг солиход үр дүн өөрчлөгдөнө.", f"In task ${out[0]}$ swapping two things changes the result."))],
             (f"${C(N, r)} = {c}$. ${good[0]}$ ба ${good[1]}$ ажилд зөвхөн нэг бүлгийг ялгаж авна. ${out[0]}$ ба ${out[1]}$ ажилд солиход үр дүн өөрчлөгдөх тул ${big(pm(N, r))}$ арга байна.", f"${C(N, r)} = {c}$. In ${good[0]}$ and ${good[1]}$ only one group is picked out. In ${out[0]}$ and ${out[1]}$ a swap changes the result, so there are ${big(pm(N, r))}$ ways."),
             ("Хоёр зүйлийг хооронд нь солиход үр дүн өөрчлөгдөх үү?", "Does swapping two of the things change the result?"), [f"Eq(binomial({N},{r}), {c})", f"Eq(ff({N},{r}), {pm(N, r)})"])


@FF.kind("reverse", 2, [(12, 5, 2), (9, 6, 2), (15, 6, 4)])
def _(N, r, k):
    x, y = N - k, r - k
    assert cb(N, r) * cb(r, k) == cb(N, k) * cb(x, y)
    assert cb(7, 4) * cb(4, 2) == sum(1 for s in sub(range(7), 4) for t in sub(s, 2)) == sum(1 for t in sub(range(7), 2) for _ in sub(range(5), 2))
    return P(f"${N}$ хүнээс ${r}$ нь аялалд явж, тэдний ${k}$ нь тогооч болно. Хоёр сурагч үүнийг хоёр янзаар тоолов.{table(['', 'Эхлээд авах', 'Дараа нь авах', 'Тооцоо'], [['Бат', 'явах хүмүүс', 'тэднээс тогоочид', f'${C(N, r)} \\cdot {C(r, k)}$'], ['Нараа', 'тогоочид', 'үлдсэн $x$ хүнээс дутуу $y$ хүн', f'${C(N, k)} \\cdot C_x^y$']])}$(x,\\ y)$ хосыг бичээрэй.",
             f"${r}$ of ${N}$ people go on a trip, and ${k}$ of those will cook. Two pupils count this in two ways.{table(['', 'Takes first', 'Takes next', 'Working'], [['Bat', 'the travellers', 'the cooks among them', f'${C(N, r)} \\cdot {C(r, k)}$'], ['Naraa', 'the cooks', 'the $y$ people still needed, from the $x$ people left', f'${C(N, k)} \\cdot C_x^y$']])}Write the pair $(x,\\ y)$.",
             tup(x, y), [(tup(N, y), "pool-not-reduced", ("Тогоочдыг нийт хүний тооноос хасаагүй байна.", "The cooks were not taken away from all the people.")), (tup(x, r), "seats-not-reduced", ("Тогоочид аль хэдийн багт орсон. Дутуу хүний тоо цөөрнө.", "The cooks are already in the group, so fewer people are still needed.")), (tup(N - r, y), "wrong-pool", ("Гэртээ үлдэх хүний тоог авчээ. Нараагийн хоёр дахь алхамд зөвхөн тогоочид тодорхой байна.", "That uses the number who stay at home. At Naraa's second step only the cooks are known."))],
             (f"Тогоочдыг авсны дараа $x = {N} - {k} = {x}$ хүн үлдэнэ. Багт $y = {r} - {k} = {y}$ хүн дутуу.", f"With the cooks taken, $x = {N} - {k} = {x}$ people are left. The group still needs $y = {r} - {k} = {y}$ people."),
             ("Нараагийн хоёр дахь алхамд хэдэн хүн үлдсэн, хэд нь дутуу байна вэ?", "At Naraa's second step, how many people are left and how many are still needed?"), [f"Eq(binomial({N},{r})*binomial({r},{k}), binomial({N},{k})*binomial({x},{y}))"])


@FF.kind("multi-step", 2, [(5, 2, 6, 2), (4, 1, 6, 3), (6, 2, 5, 1)])
def _(L, l, D_, d):
    r = l + d
    fr, c = math.factorial(r), cb(L, l) * cb(D_, d)
    a = c * fr
    pool = [("L", i) for i in range(L)] + [("D", i) for i in range(D_)]
    assert a == sum(1 for s in perm(pool, r) if sum(q[0] == "L" for q in s) == l)
    return P(f"Зургийн ${r}$ нүдийг бөглөж код зохионо. Кодод ${L}$ өөр үсгээс авсан ${l}$ {'үсэг' if l == 1 else 'өөр үсэг'}, ${D_}$ өөр цифрээс авсан ${d}$ {'цифр' if d == 1 else 'өөр цифр'} орно. Үсэг, цифр ямар ч дарааллаар байж болно. Хэдэн өөр код зохиож болох вэ?",
             f"A code is made by filling the ${r}$ boxes of the figure. It has ${l}$ {'letter' if l == 1 else 'different letters'} taken from ${L}$ different letters and ${d}$ {'digit' if d == 1 else 'different digits'} taken from ${D_}$ different digits. Letters and digits may stand in any order. How many different codes are possible?",
             n(a), [(n(c), "not-arranged", ("Тэмдэгтүүдийг авсан ч байрлуулаагүй байна. Кодод дараалал хамаатай.", "The symbols were taken but not arranged. In a code order matters.")), (n(pm(L, l) * pm(D_, d)), "places-fixed", ("Үсэг эхэнд, цифр төгсгөлд байна гэж үзжээ. Тэд холилдож болно.", "That keeps the letters first and the digits last. They may be mixed.")), (n(pm(L + D_, r)), "condition-forgotten", ("Хэдэн үсэг, хэдэн цифр орох ёстойг анхаараагүй байна.", "The required numbers of letters and digits were not used."))],
             (f"Тэмдэгтүүдийг авах: ${C(L, l)} \\cdot {C(D_, d)} = {c}$. Байрлуулах: ${r}! = {fr}$. ${c} \\cdot {fr} = {a}$.", f"Take the symbols: ${C(L, l)} \\cdot {C(D_, d)} = {c}$. Arrange them: ${r}! = {fr}$. ${c} \\cdot {fr} = {a}$."),
             ("Эхлээд ямар тэмдэгт орохыг, дараа нь тэд ямар дарааллаар байхыг тоолоорой.", "First count which symbols are used, then the orders they can stand in."), [f"Eq(binomial({L},{l})*binomial({D_},{d})*factorial({r}), {a})"], fig=slots([""] * r))


def splits(items, s):
    """All ways to cut the list into unnamed groups of s, by listing."""
    if not items:
        return 1
    return sum(splits([x for x in items[1:] if x not in c], s) for c in sub(items[1:], s - 1))


@FF.kind("multi-step", 3, [(6, 2), (9, 3), (8, 2)])
def _(N, s):
    g = N // s
    fg = math.factorial(g)
    T = math.factorial(N) // math.factorial(s) ** g
    a = T // fg
    assert a == splits(list(range(N)), s)
    chain = times(C(N - s * i, s) for i in range(g))
    return P(f"${N}$ сурагч ${s}$ хүнтэй бүлгүүдэд хуваагдаж, бүх бүлэг ижил даалгавар хийнэ. Бүлгүүд нэр, дугааргүй. Сурагчид хэдэн янзаар хуваагдаж болох вэ?", f"${N}$ pupils split into groups of ${s}$, and all the groups do the same task. The groups have no names or numbers. In how many ways can the pupils split?",
             n(a), [(n(T), "groups-named", ("Бүлгүүдийг дугаартай мэт тоолжээ. Бүлгүүдийг солиход юу ч өөрчлөгдөхгүй.", "That counts the groups as if they were numbered. Swapping groups changes nothing.")), (n(T // g), "divided-by-r", (f"{W(g, 'dat')} хуваажээ. ${g}$ бүлгийг ${g}!$ янзаар эгнүүлж болно.", f"That divides by ${g}$. But ${g}$ groups can stand in ${g}!$ orders.")), (n(cb(N, s) * g), "one-group-times", ("Нэг бүлгийг авах аргын тоог бүлгийн тоогоор үржүүлжээ. Дараагийн бүлгийг үлдсэн сурагчдаас авна.", "That multiplies the ways for one group by the number of groups. The next group comes from the pupils left."))],
             (f"Бүлгүүд дугаартай бол ${chain} = {T}$. Дугааргүй үед бүлгүүдийн ${g}! = {fg}$ дараалал ялгарахгүй: $\\frac{{{T}}}{{{fg}}} = {a}$.", f"With numbered groups: ${chain} = {T}$. Without numbers the ${g}! = {fg}$ orders of the groups do not differ: $\\frac{{{T}}}{{{fg}}} = {a}$."),
             ("Эхлээд бүлгүүдийг дугаартай гэж тоолоод, дараа нь давхар тоолсноо арилгаарай.", "Count first as if the groups were numbered, then remove what was counted again."), [f"Eq(factorial({N})/(factorial({s})**{g}*factorial({g})), {a})"])


@FF.kind("modelling", 3, [(4, 4), (3, 5), (5, 4)])
def _(g, k):
    N, f = g * k, 2 * g
    one, st, fi = cb(N, 2), g * cb(k, 2), cb(f, 2)
    a = one - st - fi
    assert st == cnt(range(N), 2, lambda s: s[0] // k == s[1] // k) and a > 0
    t = lambda h, x, u, v: table([h, x], [["I", u], ["II", v]])
    return P(f"Шатрын тэмцээнд ${N}$ хүн оролцоно.{t('Шат', 'Хэсэг', f'${g}$ хэсэг, хэсэг бүрд ${k}$ хүн', 'I шатны хэсэг бүрийн эхний $2$ хүн нэг хэсэгт')}Шат бүрд нэг хэсгийн хоёр хүн бүр хоорондоо нэг өрөг тоглоно. Хэрэв ${N}$ хүн бүгд нэг хэсэгт, нэг л шатаар тоглосон бол хэдэн өрөг илүү тоглох байсан бэ?",
             f"${N}$ people play in a chess tournament.{t('Stage', 'Groups', f'${g}$ groups of ${k}$ people', 'the best $2$ of every stage I group, all in one group')}In each stage every two people of the same group play one game. How many more games would there be if all ${N}$ people played in one group and in one stage only?",
             n(a), [(n(st + fi), "one-part", ("Энэ нь хоёр шатанд тоглох өргийн тоо. Нэг хэсэгт тоглох тооноос хасаарай.", "That is the number of games in the two stages. Subtract it from the count for one group.")), (n(one), "one-part", ("Энэ нь бүгд нэг хэсэгт тоглох үеийн тоо.", "That is the count when all play in one group.")), (n(one - st), "stage-forgotten", ("II шатны өргийг мартжээ.", "The games of stage II were forgotten."))],
             (f"I шат: ${g} \\cdot {C(k, 2)} = {st}$. II шат: ${C(f, 2)} = {fi}$. Бүгд нэг хэсэгт: ${C(N, 2)} = {one}$. ${one} - {st} - {fi} = {a}$.", f"Stage I: ${g} \\cdot {C(k, 2)} = {st}$. Stage II: ${C(f, 2)} = {fi}$. All in one group: ${C(N, 2)} = {one}$. ${one} - {st} - {fi} = {a}$."),
             ("II шатанд хэдэн хүн үлдэх вэ?", "How many people are left for stage II?"), [f"Eq(binomial({N},2) - {g}*binomial({k},2) - binomial({f},2), {a})"])


@FF.kind("explain", 3, [(5, 4, 3), (6, 4, 2), (5, 5, 3)])
def _(g, b, k):
    x, y, f = cb(g, k), cb(b, k), math.factorial(k)
    a = x * y * f
    assert a == cnt(product(range(g), range(b)), k, lambda s: len({p[0] for p in s}) == len({p[1] for p in s}) == k)
    return P(f"Бүжгийн дугуйлангийн ${g}$ охин, ${b}$ хөвгүүнээс ${k}$ хос бүрдүүлж, бүх хос зэрэг бүжиглэнэ. Хос бүр нэг охин, нэг хөвгүүнтэй. Нэг хүн нэг л хосод орно. Хосуудын дараалал хамаагүй. Хэдэн янзаар хос бүрдүүлж болох вэ?", f"In a dance club ${k}$ pairs are formed from ${g}$ girls and ${b}$ boys, and all the pairs dance at the same time. Each pair is one girl and one boy, and nobody is in two pairs. The order of the pairs does not matter. In how many ways can the pairs be formed?",
             n(a), [(n(x * y), "not-arranged", ("Бүжиглэх хүмүүсийг авсан ч хэн хэнтэй хос болохыг тоолоогүй байна.", "The dancers were taken, but who dances with whom was not counted.")), (n(a * f), "order-counted", ("Хосуудын дарааллыг бас тоолжээ. Энд хосуудын дараалал хамаагүй.", "That also counts the order of the pairs, which does not matter here.")), (n(cb(g * b, k)), "person-twice", ("Нэг хүн хоёр хосод зэрэг орсон тохиолдлыг бас тоолжээ.", "That also counts cases with one person in two pairs."))],
             (f"Охидыг ${C(g, k)} = {x}$, хөвгүүдийг ${C(b, k)} = {y}$ янзаар авна. Авсан охидод хөвгүүдийг ${k}! = {f}$ янзаар хуваарилна. ${x} \\cdot {y} \\cdot {f} = {a}$.", f"The girls can be taken in ${C(g, k)} = {x}$ ways and the boys in ${C(b, k)} = {y}$ ways. The boys can be matched with these girls in ${k}! = {f}$ ways. ${x} \\cdot {y} \\cdot {f} = {a}$."),
             ("Эхлээд бүжиглэх охид, хөвгүүдийг авна. Дараа нь эхний охин хэдэн хөвгүүнтэй хос болж чадах вэ?", "First take the girls and boys who will dance. Then how many boys can the first girl be paired with?"), [f"Eq(binomial({g},{k})*binomial({b},{k})*factorial({k}), {a})", f"Eq(ff({g},{k})*ff({b},{k})/factorial({k}), {a})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олж, хоёр янзаар тоолох", "Find the mistake, count two ways"),
         ("Буруу тоололд юу давхар орсон, юу орхигдсоныг хайгаарай.", "Look for what a wrong count took twice or left out."),
         ("Тооллын алдааг олж засах, нэг зүйлийг хоёр янзаар тоолж шалгах.", "Find and correct a mistake in a count, and check by counting the same thing two ways."),
         ("Нэг тодорхой баг аваад буруу тоололд хэдэн удаа орсныг шалгаарай.", "Take one definite team and see how many times the wrong count takes it."))


@G.kind("find-the-mistake", 2, [(6, 3, 5), (5, 1, 4), (7, 2, 6)])
def _(m, p, q):
    w = m * 6 * (m - 1) * 6
    a, c = w // 2, cb(m, 2)
    assert a == cnt(deck(m), 4, lambda s: shape(s) == [2, 2])
    ex = f"${m} \\cdot {C(4, 2)} \\cdot {m-1} \\cdot {C(4, 2)} = {w}$"
    return P(f"$4$ өнгийн карт байна. Өнгө бүрд $1$-ээс ${m}$ хүртэлх тоог нэг нэг карт дээр бичжээ. $4$ карт авахад зурагт үзүүлсэн шиг хоёр хос гарах ёстой: хос бүр ижил тоотой, хоёр хосын тоо өөр. Дараалал хамаагүй. Тэмүүлэн ийм картуудыг авах аргын тоог {ex} гэж олов. Алдааг засаж зөв тоог бичээрэй.",
             f"There are cards of $4$ colours. In each colour the numbers from $1$ to ${m}$ are written on one card each. $4$ cards must make two pairs as in the figure: each pair has equal numbers, and the two pairs have different numbers. Order does not matter. Temuulen finds the number of ways to take such cards as {ex}. Correct the mistake and write the right number.",
             n(a), [(n(w), "order-counted", ("Энэ нь Тэмүүлэнгийн хариу. Хоёр хосын алийг нь түрүүлж авсан нь хамаагүй.", "That is Temuulen's answer. It does not matter which pair was taken first.")), (n(c * 6), "one-part", ("Зөвхөн нэг хосын өнгийг тооцжээ. Нөгөө хосын өнгийг бас тооцно.", "That counts the colours of one pair only. The other pair has colours too.")), (n(w // 4), "divided-by-four", ("$4$-т хуваажээ. Нэг багц картыг хоёр л удаа тоолсон.", "That divides by $4$. Each set of cards was counted only twice."))],
             (f"Жишээ нь ${p}$, ${q}$ гэсэн хоёр хосыг хоёр дарааллаар буюу хоёр удаа тоолжээ. Хоёр тоог ${C(m, 2)} = {c}$ янзаар авна: ${c} \\cdot 6 \\cdot 6 = {a}$.", f"The pairs of ${p}$, ${q}$, for example, were counted in both orders, so twice. The two numbers can be taken in ${C(m, 2)} = {c}$ ways: ${c} \\cdot 6 \\cdot 6 = {a}$."),
             ("Хоёр хосыг эсрэг дарааллаар авбал картууд өөрчлөгдөх үү?", "If the two pairs are taken in the other order, do the cards change?"), [f"Eq(binomial({m},2)*binomial(4,2)**2, {a})"], fig=slots([p, p, q, q]))


@G.kind("find-the-mistake", 2, [(11, 4), (8, 3), (12, 5)])
def _(N, r):
    T, both, w = cb(N, r), cb(N - 2, r - 2), cb(N - 2, r)
    a = T - both
    assert a == cnt(range(N), r, lambda s: not (0 in s and 1 in s))
    return P(f"Дэлгүүрийн ${N}$ ажилтнаас ${r}$ нь сургалтад явна. Дарга, орлогч дарга хоёр ${N}$ ажилтанд багтана, гэвч хоёулаа зэрэг явж болохгүй. Сувдаа ${C(N-2, r)} = {w}$ арга гэж бодов. Алдааг засаж зөв тоог бичээрэй.", f"${r}$ of the ${N}$ workers of a shop go to a training course. The manager and the deputy are among the ${N}$ workers, but they may not both go. Suvdaa found ${C(N-2, r)} = {w}$ ways. Correct the mistake and write the right number.",
             n(a), [(n(w), "not-both-is-neither", ("Энэ нь хоёулаа явахгүй үеийн тоо. Нэг нь явж болно.", "That is the count when neither goes. One of them may go.")), (n(both), "both-in", ("Энэ нь хоёулаа явах үеийн тоо буюу хориглосон тохиолдол.", "That is the count when both go, which is the forbidden case.")), (n(2 * cb(N - 2, r - 1)), "one-part", ("Энэ нь яг нэг нь явах үеийн тоо. Хоёулаа үлдэж бас болно.", "That is the count when exactly one goes. Both may also stay."))],
             (f"Сувдаа хоёуланг нь үлдээжээ. Зөвхөн хоёулаа явах ${C(N-2, r-2)} = {both}$ аргыг хасна: ${C(N, r)} - {C(N-2, r-2)} = {T} - {both} = {a}$.", f"Suvdaa kept both of them at home. Take away only the ways in which both go, ${C(N-2, r-2)} = {both}$: ${C(N, r)} - {C(N-2, r-2)} = {T} - {both} = {a}$."),
             ("Дарга явж, орлогч нь үлдсэн бүлэг зөвшөөрөгдөх үү?", "Is a group with the manager but not the deputy allowed?"), [f"Eq(binomial({N},{r}) - binomial({N-2},{r-2}), {a})"])


@G.kind("explain", 3, [(7, 6, 5, 2, 4), (8, 5, 4, 2, 3), (9, 7, 6, 3, 5)])
def _(g, b, r, k, t):
    a = cb(t, k)
    team = set(range(t)) | {100 + i for i in range(r - t)}
    people = [*range(g), *(100 + i for i in range(b))]
    assert a == sum(1 for s in sub(range(g), k) if set(s) <= team for u in sub([x for x in people if x not in s], r - k) if set(s) | set(u) == team)
    o = [(n(t), "girls-counted", ("Энэ нь багийн охины тоо. Эхэлж авсан охид хэдэн янз байж болохыг тоолоорой.", "That is the number of girls. Count how many different groups of girls could have been taken first.")), (n(pm(t, k)), "order-counted", ("Эхэлж авсан охидын дарааллыг бас тоолжээ. Мөнх тэднийг нэг дор авсан.", "That counts the order of the first girls as well. Munkh took them all at once.")), (n(1), "counted-once", ("Багийн өөр охид эхэлж авагдсан байж болох тул баг олон удаа тоологдсон.", "Other girls of the team could have been the first ones, so it was counted several times.")), (n(k), "first-group-size", ("Энэ нь эхэлж авсан охины тоо.", "That is the number of girls taken first."))]
    return P(f"${g}$ охин, ${b}$ хөвгүүнээс дор хаяж ${k}$ охинтой, ${r}$ хүний баг бүрдүүлнэ. Мөнх эхлээд ${k}$ охиныг нэг дор, дараа нь үлдсэн бүх хүнээс ${r-k}$ хүнийг авч ${C(g, k)} \\cdot {C(g+b-k, r-k)}$ гэж тоолов. Яг ${t}$ охинтой нэг тодорхой багийг Мөнх хэдэн удаа тоолсон бэ?",
             f"A team of ${r}$ with at least ${k}$ girls is formed from ${g}$ girls and ${b}$ boys. Munkh takes ${k}$ girls at once and then ${r-k}$ of all the people left, and counts ${C(g, k)} \\cdot {C(g+b-k, r-k)}$. How many times does he count one particular team that has exactly ${t}$ girls?",
             n(a), o if t != a else o[1:],
             (f"Багийн ${t}$ охины дурын ${k}$ нь эхэлж авагдсан байж болно: ${C(t, k)} = {a}$. Тиймээс энэ багийг ${a}$ удаа тоолсон.", f"Any ${k}$ of the ${t}$ girls of the team could have been taken first: ${C(t, k)} = {a}$. So this team was counted ${a}$ times."),
             ("Багийн охидоос хэн хэн нь эхэлж авагдсан байж болох вэ?", "Who among the girls of the team could have been taken first?"), [f"Eq(binomial({t},{k}), {a})"])


@G.kind("find-the-mistake", 2, [(6, 5, 4, 3), (5, 4, 3, 1), (5, 6, 4, 2)])
def _(g, b, r, bad):
    T, z, o = cb(g + b, r), cb(b, r), g * cb(b, r - 1)
    a = T - z - o
    assert a == cnt(two(g, b), r, lambda s: firsts(s) >= 2)
    s1, s2, s3 = f"{C(g+b, r)} = {T}", f"{C(b, r)} = {z}", f"{C(g, 1)} \\cdot {C(b, r-1)} = {o}"
    v = [T, z, o]
    if bad == 1:
        v[0] = pm(g + b, r)
        s1 = f"{C(g+b, r)} = {times(g + b - i for i in range(r))} = {v[0]}"
        fix = (f"$1$-р мөрд ${r}!$-д хуваагаагүй. Зөв нь ${C(g+b, r)} = {T}$", f"Line $1$ was not divided by ${r}!$. It should be ${C(g+b, r)} = {T}$")
    elif bad == 2:
        v[1] = cb(g, r)
        s2 = f"{C(g, r)} = {v[1]}"
        fix = (f"$2$-р мөрд охингүй багийг охидоос бүрдүүлжээ. Зөв нь ${C(b, r)} = {z}$", f"Line $2$ makes the teams with no girl out of girls. It should be ${C(b, r)} = {z}$")
    else:
        v[2] = g + cb(b, r - 1)
        s3 = f"{C(g, 1)} + {C(b, r-1)} = {v[2]}"
        fix = (f"$3$-р мөрд үржүүлэхийн оронд нэмжээ. Зөв нь ${C(g, 1)} \\cdot {C(b, r-1)} = {o}$", f"Line $3$ adds where it should multiply. It should be ${C(g, 1)} \\cdot {C(b, r-1)} = {o}$")
    assert v[bad - 1] != [T, z, o][bad - 1] and v[0] > v[1] + v[2]
    s4 = f"{v[0]} - {v[1]} - {v[2]} = {v[0]-v[1]-v[2]}"
    names = (("Бүх баг", "All teams"), ("Охингүй баг", "Teams with no girl"), ("Яг нэг охинтой баг", "Teams with exactly one girl"), ("Хариу", "Answer"))
    rows = lambda k: [[f"${i}$", w[k], f"${s}$"] for i, (w, s) in enumerate(zip(names, (s1, s2, s3, s4)), 1)]
    return P(f"${g}$ охин, ${b}$ хөвгүүнээс дор хаяж $2$ охинтой, ${r}$ хүний баг бүрдүүлэх аргын тоог хүснэгтэд бодсон байна.{table(['Мөр', 'Юуг тоолсон', 'Тооцоо'], rows(0))}Хамгийн эхний буруу мөрийн дугаарыг бичээрэй.", f"The table works out the number of teams of ${r}$ with at least $2$ girls, formed from ${g}$ girls and ${b}$ boys.{table(['Line', 'What is counted', 'Working'], rows(1))}Write the number of the first wrong line.",
             n(bad), [(n(i), "line") if i < 4 else (n(4), "follow-on", ("Энэ мөрд дээрх тоонуудыг зөв хассан. Алдаа түүнээс өмнө гарсан.", "This line subtracts the numbers above it correctly. The mistake came earlier.")) for i in range(1, 5) if i != bad],
             (f"{fix[0]}. Зөв хариу ${T} - {z} - {o} = {a}$.", f"{fix[1]}. The right answer is ${T} - {z} - {o} = {a}$."),
             ("Мөр бүрийн хэсэглэл тайлбартайгаа таарч байгаа эсэхийг, тооцоог нь шалгаарай.", "Check that the combinations in each line fit its words and that the working is right."), [f"Eq({T} - {z} - {o}, {a})", f"Ne({v[bad-1]}, {[T, z, o][bad-1]})"])


@G.kind("reverse", 3, [(10, 4), (9, 3), (12, 5)])
def _(N, r):
    T, e = cb(N, r), cb(N - 1, r - 1)
    assert T * r == e * N and e == cnt(range(N), r, lambda s: 0 in s)
    return P(f"Клубийн гишүүдээс бүрдүүлж болох ${r}$ хүний бүх багийг жагсаахад ${T}$ баг гарав. Гишүүн бүр яг ${e}$ багт орсон байна. Клуб хэдэн гишүүнтэй вэ?", f"All possible teams of ${r}$ members of a club are listed. There are ${T}$ teams, and each member is in exactly ${e}$ of them. How many members does the club have?",
             n(N), [(n(T - e), "other-count", ("Энэ нь нэг тодорхой гишүүн ороогүй багийн тоо.", "That is the number of teams without one given member.")), (n(N - 1), "off-by-one", (f"${C(N-1, r)} = {cb(N-1, r)}$ тул багийн тоо таарахгүй.", f"${C(N-1, r)} = {cb(N-1, r)}$, so the number of teams does not fit.")), (n(N + 1), "off-by-one", (f"${C(N+1, r)} = {cb(N+1, r)}$ тул багийн тоо таарахгүй.", f"${C(N+1, r)} = {cb(N+1, r)}$, so the number of teams does not fit."))],
             (f"Жагсаалтад бичсэн бүх нэрийг хоёр янзаар тоолно. Багаар: ${T} \\cdot {r} = {T*r}$. Гишүүний тоог $n$ гэвэл гишүүнээр: ${e} \\cdot n$. Иймд $n = \\frac{{{T*r}}}{{{e}}} = {N}$.", f"Count all the names on the list in two ways. By teams: ${T} \\cdot {r} = {T*r}$. By members, if there are $n$ of them: ${e} \\cdot n$. So $n = \\frac{{{T*r}}}{{{e}}} = {N}$."),
             ("Жагсаалтад нийт хэдэн нэр бичигдсэн бэ? Багаар ба гишүүнээр тус тус тоолоорой.", "How many names are written on the list? Count them by teams and by members."), [f"Eq(binomial({N},{r}), {T})", f"Eq(Rational({T*r},{e}), {N})"])


@G.kind("explain", 3, [9, 7, 11])
def _(N):
    S0, T = 3 * (N + 1) // 2, cb(N, 3)
    e = cnt(range(1, N + 1), 3, lambda s: sum(s) == S0)
    a = (T - e) // 2
    assert a == cnt(range(1, N + 1), 3, lambda s: sum(s) > S0) == cnt(range(1, N + 1), 3, lambda s: sum(s) < S0)
    return P(f"$1$-ээс ${N}$ хүртэлх натурал тоонуудаас өөр өөр гурван тоог дараалал харгалзахгүй авна. Нийлбэр нь яг ${S0}$ байх ${e}$ арга байдаг. Нийлбэр нь {W(S0, 'abl')} их байх хэдэн арга байна вэ?", f"Three different numbers are taken from the natural numbers from $1$ to ${N}$, and order does not matter. There are ${e}$ ways to get a sum of exactly ${S0}$. How many ways give a sum greater than ${S0}$?",
             n(a), [(n(T - e), "not-halved", (f"Энд нийлбэр нь ${S0}$ биш бүх арга орсон. Тэдний тал нь бага нийлбэртэй.", f"That counts every sum other than ${S0}$. Half of those sums are smaller.")), (n(T - a), "equal-kept", (f"Нийлбэр нь яг ${S0}$ байх аргуудыг бас оруулжээ.", f"That includes the ways with a sum of exactly ${S0}$.")), (n(T), "all")],
             (f"Бүх арга ${C(N, 3)} = {T}$. Авсан тоо бүрийг $x$ гээд ${N+1} - x$ тоогоор солиход $S$ нийлбэр ${3*(N+1)} - S$ болно. Тиймээс {W(S0, 'abl')} их ба бага нийлбэрүүд хосолж, тоо нь тэнцүү: $\\frac{{{T} - {e}}}{{2}} = {a}$.", f"There are ${C(N, 3)} = {T}$ ways in all. Replace each number $x$ by ${N+1} - x$. The sum $S$ becomes ${3*(N+1)} - S$. So sums above and below ${S0}$ pair off and are equally many: $\\frac{{{T} - {e}}}{{2}} = {a}$."),
             (f"$x$ тоог ${N+1} - x$ тоотой хослуулаарай. Нийлбэр яаж өөрчлөгдөх вэ?", f"Pair each number $x$ with ${N+1} - x$. What happens to the sum?"), [f"Eq((binomial({N},3) - {e})/2, {a})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Од ба зураас", "Stars and bars"),
         ("Ижил зүйлийг хуваахад аль нь хэнд очсон биш, хэд очсон нь л чухал.", "When alike things are shared out, only how many each one gets matters."),
         ("Ижил зүйлийг ялгаатай бүлгүүдэд хуваах аргыг од, зураасаар тоолох (давталттай хэсэглэл).", "Count the ways to share alike things among different groups with stars and bars."),
         ("$n$ ижил зүйлийг $k$ бүлэгт хуваахад $n$ од, $k-1$ зураас эгнүүлнэ. Бүлэг хоосон байж болох бол $C_{n+k-1}^{k-1}$ арга.", "To share $n$ alike things among $k$ groups, put $n$ stars and $k-1$ bars in a row. If a group may be empty, there are $C_{n+k-1}^{k-1}$ ways."))


@H.kind("figure", 1, [(3, 0, 4), (0, 4, 2), (2, 1, 0, 3)])
def _(*v):
    k, lab = len(v), []
    for i, x in enumerate(v):
        lab += ["★"] * x + (["|"] if i < k - 1 else [])
    assert [len(p) for p in "".join(lab).split("|")] == list(v)
    ch = lambda i, d: tup(*(x + d if j == i else x for j, x in enumerate(v)))
    return P(f"Ижил чихрийг ${k}$ хүүхдэд хуваасныг зурагт од, зураасаар үзүүлэв. Од бүр нэг чихэр. Зураас нэг хүүхдийн чихрийг дараагийн хүүхдийнхээс тусгаарлана. Хүүхэд бүр хэдэн чихэр авсныг зүүнээс эхлэн дараалуулж, хаалтад бичээрэй.",
             f"The figure shows with stars and bars how alike sweets were shared among ${k}$ children. Each star is one sweet. A bar separates the sweets of one child from those of the next. Write how many sweets each child got, in order from the left, in brackets.",
             tup(*v), [(ch(v.index(0), 1), "empty-is-one", ("Нэг хүүхдэд од оногдоогүй. Тэр хүүхэд чихэр аваагүй.", "One child has no star. That child got no sweet.")), (tup(*(x + (j < k - 1) for j, x in enumerate(v))), "bar-as-star", ("Зураасыг бас чихэр гэж тоолжээ.", "The bars were counted as sweets.")), (ch(v.index(max(v)), -1), "miscount", ("Нэг бүлгийн одыг дутуу тоолжээ.", "One star of a group was missed."))],
             (f"Зураасууд одыг ${k}$ бүлэгт хуваана: {tup(*v)}. Одгүй бүлэг $0$ байна. Нийт ${plus(v)} = {sum(v)}$ чихэр.", f"The bars cut the stars into ${k}$ groups: {tup(*v)}. A group with no star is $0$. In all there are ${plus(v)} = {sum(v)}$ sweets."),
             (f"${k}$ бүлэг гарах ёстой. Хоосон бүлгийг бас бичнэ.", f"There must be ${k}$ groups. An empty group is written too."), [f"Eq({'+'.join(map(str, v))}, {lab.count('★')})", f"Eq({lab.count('|')} + 1, {k})"], fig=slots(lab))


@H.kind("direct", 2, [(6, 4), (5, 3), (8, 3)])
def _(N, k):
    a = cb(N + k - 1, k - 1)
    assert a == bars(N, k)
    return P(f"Нарийн боовны газар ${k}$ төрлийн боов зарна. Төрөл бүрийнх хангалттай олон, нэг төрлийн боовнууд ижил. Бат ${N}$ боов авна. Зарим төрлөөс аваагүй ч болно. Бат боовоо хэдэн янзаар авч болох вэ? Дараалал хамаагүй.", f"A bakery sells ${k}$ kinds of bun. There are plenty of each kind, and buns of one kind are alike. Bat buys ${N}$ buns and need not take every kind. In how many ways can he do it? Order does not matter.",
             n(a), [(n(k ** N), "alike-as-different", ("Боов бүрийг тусад нь ялгаатай гэж тоолжээ. Төрөл бүрээс хэдийг авсан нь л чухал.", "That treats every bun as different. Only the number of each kind matters.")), (n(cb(N + k, k)), "k-bars"), (n(cb(N - 1, k - 1)), "nobody-empty", ("Энэ нь төрөл бүрээс дор хаяж нэгийг авах үеийн тоо.", "That is the count when at least one of every kind is bought."))],
             (f"${N}$ од, ${k-1}$ зураас, нийт ${N+k-1}$ байр. Зураасны байрыг ${C(N+k-1, k-1)} = {a}$ янзаар авна.", f"${N}$ stars and ${k-1}$ bars make ${N+k-1}$ places. The places of the bars can be taken in ${C(N+k-1, k-1)} = {a}$ ways."),
             ("Боов бүрийг од гэж үзээрэй. Төрлүүдийг хэдэн зураас тусгаарлах вэ?", "Make every bun a star. How many bars separate the kinds?"), [f"Eq(binomial({N+k-1},{k-1}), {a})"])


@H.kind("reverse", 2, [7, 10, 12])
def _(N):
    T = cb(N + 2, 2)
    assert T == bars(N, 3) and [q for q in range(1, 60) if cb(q + 2, 2) == T] == [N]
    return P(f"Ижил дэвтрүүдийг $3$ сурагчид ${T}$ янзаар тарааж болно. Бүх дэвтрийг тараах боловч зарим сурагч дэвтэр аваагүй ч болно. Хэдэн дэвтэр байгаа вэ?", f"Some identical notebooks can be shared among $3$ pupils in ${T}$ ways. All the notebooks are given out, but a pupil may get none. How many notebooks are there?",
             n(N), [(n(N + 2), "places-not-stars", ("Энэ нь од, зураасны нийт байрны тоо. Хоёр зураасыг хасна.", "That is the number of places for stars and bars. Take away the two bars.")), (n(N + 3), "nobody-empty", ("Энэ нь сурагч бүр дор хаяж нэгийг авдаг бол таарна. Энд дэвтэр аваагүй сурагч байж болно.", "That fits if every pupil gets at least one. Here a pupil may get none.")), (n(N + 1), "off-by-one", (f"Ингэвэл ${C(N+3, 2)} = {cb(N+3, 2)}$ арга болно.", f"That would give ${C(N+3, 2)} = {cb(N+3, 2)}$ ways."))],
             (f"Дэвтрийн тоог $n$ гэе. $C_{{n+2}}^2 = \\frac{{(n+2)(n+1)}}{{2}} = {T}$, $(n+2)(n+1) = {2*T} = {N+2} \\cdot {N+1}$. Иймд $n = {N}$.", f"Let there be $n$ notebooks. $C_{{n+2}}^2 = \\frac{{(n+2)(n+1)}}{{2}} = {T}$, $(n+2)(n+1) = {2*T} = {N+2} \\cdot {N+1}$. So $n = {N}$."),
             ("Дэвтрийн тоог $n$ гээд од, зураасны томьёог бичээрэй.", "Call the number of notebooks $n$ and write the stars and bars count."), [f"Eq(binomial({N}+2,2), {T})"])


@H.kind("multi-step", 2, [(10, (0, 2, 3)), (12, (2, 3, 1)), (15, (3, 0, 4))])
def _(N, lo):
    m = N - sum(lo)
    a = cb(m + 2, 2)
    assert a == bars(N, 3, lambda t: all(x >= y for x, y in zip(t, lo)))
    t = lambda h, u: table([h, '$x$', '$y$', '$z$'], [[u, *[f'${l}$' for l in lo]]])
    return P(f"$x + y + z = {N}$ тэгшитгэлийн бүхэл шийдүүдийг авч үзье. Хувьсагч бүр хүснэгтэд өгсөн утгаас багагүй байна.{t('Хувьсагч', 'Хамгийн бага утга')}Ийм хэдэн шийд байх вэ? Шийд бүр $(x,\\ y,\\ z)$ гэсэн гурвал.", f"Take the integer solutions of $x + y + z = {N}$ in which no variable is less than the value given in the table.{t('Variable', 'Least value')}How many such solutions are there? Each solution is a triple $(x,\\ y,\\ z)$.",
             n(a), [(n(cb(N + 2, 2)), "minimum-forgotten", ("Энэ нь гурвуулаа $0$ байж болох үеийн тоо. Өгсөн доод утгуудыг ашиглаарай.", "That is the count when all three may be $0$. Use the given least values.")), (n(cb(N - 1, 2)), "minimum-one", ("Энэ нь гурвуулаа дор хаяж $1$ байх үеийн тоо.", "That is the count when all three are at least $1$.")), (n(cb(m - 1, 2)), "nobody-empty", ("Доод утгыг өгсний дараа хувьсагчид нэмж юу ч өгөхгүй байж болно.", "After the least values are given out, a variable may get nothing more."))],
             (f"Доод утгуудыг эхлээд өгнө: ${plus(lo)} = {sum(lo)}$. Үлдэх нь ${N} - {sum(lo)} = {m}$. Үүнийг чөлөөтэй хуваана: ${C(m+2, 2)} = {a}$.", f"Give out the least values first: ${plus(lo)} = {sum(lo)}$. This leaves ${N} - {sum(lo)} = {m}$. Share it freely: ${C(m+2, 2)} = {a}$."),
             ("Хувьсагч бүрд доод утгыг нь эхлээд өгөөд үлдсэнийг хуваагаарай.", "Give each variable its least value first, then share what is left."), [f"Eq(binomial({m}+2,2), {a})"])


@H.kind("multi-step", 3, [6, 7, 9])
def _(N):
    a = cb(N + 3, 3)
    assert a == sum(bars(i, 3) for i in range(N + 1))
    return P(f"Багшид ижил ${N}$ наалт бий. Тэдгээрийг $3$ сурагчид тараана. Багш зарим наалтыг эсвэл бүгдийг нь өөртөө үлдээж болно. Наалт аваагүй сурагч ч байж болно. Хэдэн янзаар тарааж болох вэ?", f"A teacher has ${N}$ identical stickers for $3$ pupils. The teacher may keep some or all of them, and a pupil may get none. In how many ways can the stickers be given out?",
             n(a), [(n(cb(N + 2, 2)), "all-given", ("Бүх наалтыг заавал тараана гэж тоолжээ. Багшид үлдэж болно.", "That counts only the ways that give out every sticker. Some may be kept.")), (n(4 ** N), "alike-as-different", ("Наалт бүрийг ялгаатай гэж тоолжээ. Наалтууд ижил.", "That treats every sticker as different. They are alike.")), (n(cb(N + 4, 4)), "k-bars", ("Зураасны тоог нэгээр илүү авчээ. Дөрвөн хэсгийг гурван зураас тусгаарлана.", "That uses one bar too many. Three bars separate four parts."))],
             (f"Багшид үлдэх хэсгийг дөрөв дэх бүлэг гэж үзнэ. ${N}$ од, $3$ зураас: ${C(N+3, 3)} = {a}$.", f"Treat the part the teacher keeps as a fourth group. ${N}$ stars and $3$ bars: ${C(N+3, 3)} = {a}$."),
             ("Багшид үлдсэн наалтыг бас нэг бүлэг гэж үзээрэй.", "Treat the stickers the teacher keeps as one more group."), [f"Eq(binomial({N}+3,3), {a})", f"Eq({' + '.join(f'binomial({i}+2,2)' for i in range(N + 1))}, {a})"])


@H.kind("multi-step", 3, [(10, 6), (9, 5), (12, 7)])
def _(N, c):
    T, over = cb(N + 2, 2), cb(N - c + 1, 2)
    a = T - 3 * over
    assert a == bars(N, 3, lambda t: max(t) <= c) and 2 * (c + 1) > N
    return P(f"Ижил ${N}$ бөмбөгийг ялгаатай $3$ хайрцагт хийнэ. Нэг хайрцагт хамгийн ихдээ ${c}$ бөмбөг багтана, хайрцаг хоосон байж болно. Хэдэн арга байна вэ?", f"${N}$ identical balls are put into $3$ different boxes. A box holds at most ${c}$ balls and may be empty. How many ways are there?",
             n(a), [(n(T), "all", ("Нэг хайрцагт багтахаасаа олон бөмбөг орох аргуудыг хасаагүй байна.", "The ways that put too many balls in a box were not taken away.")), (n(T - over), "one-box-only", ("Зөвхөн нэг тодорхой хайрцаг хэтрэх аргуудыг хасжээ. Гурван хайрцгийн аль нь ч хэтэрч болно.", "That takes away the ways for one box only. Any of the three boxes may be too full.")), (n(3 * over), "forbidden-counted", ("Энэ нь хориглосон аргуудын тоо.", "That is the number of forbidden ways."))],
             (f"Бүх арга ${C(N+2, 2)} = {T}$. Нэг хайрцагт эхлээд ${c+1}$ бөмбөг хийвэл үлдсэн ${N-c-1}$ бөмбөгийг ${C(N-c+1, 2)} = {over}$ янзаар хуваана. Хоёр хайрцаг зэрэг хэтрэхгүй. ${T} - 3 \\cdot {over} = {a}$.", f"All ways: ${C(N+2, 2)} = {T}$. If one box gets ${c+1}$ balls first, the other ${N-c-1}$ balls are shared in ${C(N-c+1, 2)} = {over}$ ways. Two boxes cannot both be too full. ${T} - 3 \\cdot {over} = {a}$."),
             ("Нэг хайрцаг хэтрэх аргуудыг тоолоорой. Тэр хайрцагт хамгийн багадаа хэдэн бөмбөг орсон бэ?", "Count the ways in which one box is too full. What is the least number of balls in it?"), [f"Eq(binomial({N}+2,2) - 3*binomial({N-c-1}+2,2), {a})"])


@H.kind("find-the-mistake", 2, [(9, 3), (5, 4), (4, 5)])
def _(N, k):
    w, a = k ** N, cb(N + k - 1, k - 1)
    assert a == bars(N, k)
    return P(f"Ижил ${N}$ зоосыг ялгаатай ${k}$ хайрцагт хийнэ. Хайрцаг хоосон байж болно. Эрдэнэ зоос бүрд ${k}$ боломж байна гээд ${k}^{N} = {big(w)}$ арга гэж олов. Алдааг засаж зөв тоог бичээрэй.", f"${N}$ identical coins are put into ${k}$ different boxes. A box may be empty. Erdene says each coin has ${k}$ places to go and finds ${k}^{N} = {big(w)}$ ways. Correct the mistake and write the right number.",
             n(a), [(n(w), "alike-as-different", ("Энэ нь Эрдэнийн хариу. Зоос ижил тул аль зоос хаана орсон нь хамаагүй.", "That is Erdene's answer. The coins are alike, so it does not matter which coin goes where.")), (n(cb(N + k, k)), "k-bars"), (n(cb(N + k - 1, k)), "one-bar-swapped", (f"Байрны тоо зөв. Харин зураас ${k}$ биш, ${k-1}$ байх ёстой.", f"The number of places is right, but there are ${k-1}$ bars, not ${k}$."))],
             (f"Ижил зоосны хувьд хайрцаг бүрд хэд орсон нь л чухал. ${N}$ од, ${k-1}$ зураас: ${C(N+k-1, k-1)} = {a}$.", f"With alike coins only the number in each box matters. ${N}$ stars and ${k-1}$ bars: ${C(N+k-1, k-1)} = {a}$."),
             ("Хоёр ижил зоосны байрыг солиход үр дүн өөрчлөгдөх үү?", "Does swapping two identical coins change the result?"), [f"Eq(binomial({N+k-1},{k-1}), {a})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Эхлээд бага тоон дээр жагсааж, зүй тогтлыг олоорой.", "List a smaller case first and look for the pattern."),
         ("Хэсэглэлийн хэд хэдэн санааг нэг бодлогод хослуулах.", "Bring several ideas about combinations together in one problem."),
         ("Тоолох зүйл бүрээ нэг хэсэглэлтэй харгалзуулж, илүү тоолсноо хасна.", "Match each thing you count with one combination and take away what was counted too often."))


@X.kind("figure", 4, [9, 10, 8])
def _(N):
    adj = lambda s: sum((y - x) % N in (1, N - 1) for x, y in sub(s, 2))
    a, T, m = cnt(range(N), 3, lambda s: adj(s) == 0), cb(N, 3), N * (N - 4)
    assert a == T - m - N and cnt(range(N), 3, lambda s: adj(s) == 2) == N and cnt(range(N), 3, lambda s: adj(s) == 1) == m
    return P(f"Зурагт дугуй ширээний ${N}$ дугаартай суудлыг үзүүлэв. Захиалсан $3$ суудлын аль ч хоёр нь зэрэгцээгүй байх ёстой. Захиалах $3$ суудлыг хэдэн янзаар авч болох вэ? Суудлыг ямар дарааллаар захиалсан нь хамаагүй.", f"The figure shows the ${N}$ numbered seats at a round table. $3$ seats are booked so that no two of them are next to each other. In how many ways can the $3$ seats be taken? The order of booking does not matter.",
             n(a), [(n(T), "all"), (n(T - N), "one-case-only", ("Гурвуулаа дараалсан суудлыг л хасжээ. Яг хоёр нь зэрэгцсэн тохиолдол бас хориотой.", "Only three seats in a row were taken away. Exactly two neighbours are forbidden as well.")), (n(T - N * (N - 2)), "subtracted-twice", ("Гурвуулаа дараалсан тохиолдолд хоёр зэрэгцээ хос байгаа тул хоёр удаа хасагджээ.", "Three seats in a row contain two neighbouring pairs, so they were taken away twice."))],
             (f"Бүгд ${C(N, 3)} = {T}$. Гурвуулаа дараалсан: ${N}$. Яг хоёр нь зэрэгцсэн: ${N}$ хос, гурав дахь суудалд ${N-4}$ боломж, нийт ${N} \\cdot {N-4} = {m}$. ${T} - {N} - {m} = {a}$.", f"All: ${C(N, 3)} = {T}$. Three in a row: ${N}$. Exactly two neighbours: ${N}$ pairs, with ${N-4}$ places for the third seat, so ${N} \\cdot {N-4} = {m}$. ${T} - {N} - {m} = {a}$."),
             ("Хориотой тохиолдлыг хоёр хуваагаарай: яг хоёр нь зэрэгцсэн, гурвуулаа дараалсан.", "Split the forbidden cases in two: exactly two neighbours, and three in a row."), [f"Eq(binomial({N},3) - {N} - {N}*({N}-4), {a})"], fig=table_round(list(range(1, N + 1)), height=180))


@X.kind("multi-step", 4, [(3, 0, 377), (4, 0, 2558), (3, 1, 885)])
def _(k, down, ex):
    test = (lambda s: all(x >= y for x, y in zip(s, s[1:]))) if down else (lambda s: all(x <= y for x, y in zip(s, s[1:])))
    pool = 10 if down else 9
    M = cb(k + pool - 1, k)
    a = M - down
    assert test(str(ex)) and a == sum(test(str(v)) for v in range(10 ** (k - 1), 10 ** k))
    word = ("цифр бүр өмнөхөөсөө ихгүй", "no digit is greater than the one before it") if down else ("цифр бүр өмнөхөөсөө багагүй", "no digit is less than the one before it")
    tail = (f" Гэхдээ бүх цифр нь $0$ байвал ${k}$ оронтой тоо болохгүй: ${M} - 1 = {a}$.", f" But the case with all digits $0$ is not a ${k}$-digit number: ${M} - 1 = {a}$.") if down else (" $0$ цифр эхэнд бичигдэх болох тул ашиглагдахгүй.", " The digit $0$ would have to come first, so it is not used.")
    third = (n(M), "zero", ("Бүх цифр нь $0$ байх тохиолдлыг хасаагүй байна.", "The case with all digits $0$ was not taken away.")) if down else (n(cb(k + 9, k)), "zero", ("$0$ цифрийг бас ашиглажээ. Тэр эхэнд бичигдэх болох тул болохгүй.", "That uses the digit $0$ too, but it would have to come first."))
    return P(f"${ex}$ тоонд зүүнээс баруун тийш {word[0]}. Ийм шинжтэй ${k}$ оронтой хэдэн тоо байдаг вэ?", f"In the number ${ex}$, read from the left, {word[1]}. How many ${k}$-digit numbers have this property?",
             n(a), [(n(cb(pool, k)), "repeats-forgotten", ("Зөвхөн цифрүүд нь бүгд өөр тоонуудыг тоолжээ. Тэнцүү цифр зэрэгцэж болно.", "That counts only numbers whose digits are all different. Equal digits may stand side by side.")), third, (n(pool ** k), "order-counted", ("Цифрүүдийг бүх дарааллаар бичжээ. Зөвхөн нэг дараалал тохирно.", "That writes the digits in every order. Only one order fits."))],
             (f"Цифр бүрийг хэдэн удаа авсан нь тоог бүрэн тодорхойлно. ${k}$ од, ${pool-1}$ зураас: ${C(k+pool-1, k)} = {M}$.{tail[0]}", f"The number is fixed by how many times each digit is used. ${k}$ stars and ${pool-1}$ bars: ${C(k+pool-1, k)} = {M}$.{tail[1]}"),
             ("Цифрүүдийн дараалал тодорхой. Цифр бүрийг хэдэн удаа авсныг од, зураасаар тоолоорой.", "The order of the digits is forced. Use stars and bars to count how often each digit is taken."), [f"Eq(binomial({k+pool-1},{k}) - {down}, {a})"])


@X.kind("multi-step", 4, [10, 11, 12])
def _(N):
    cl = [sum(1 for v in range(1, N + 1) if v % 3 == j) for j in (0, 1, 2)]
    pr, same = math.prod(cl), [cb(c, 3) for c in cl]
    a = pr + sum(same)
    assert a == cnt(range(1, N + 1), 3, lambda s: sum(s) % 3 == 0)
    return P(f"$1$-ээс ${N}$ хүртэлх натурал тоонуудаас өөр өөр гурван тоог дараалал харгалзахгүй авна. Нийлбэр нь $3$-т хуваагддаг хэдэн арга байна вэ?", f"Three different numbers are taken from the natural numbers from $1$ to ${N}$, and order does not matter. How many ways give a sum divisible by $3$?",
             n(a), [(n(pr), "one-part", ("Гурван өөр үлдэгдэлтэй тоо авах тохиолдлыг л тоолжээ. Гурвуулаа ижил үлдэгдэлтэй байж бас болно.", "That counts only three numbers with three different remainders. All three may also have the same remainder.")), (n(sum(same)), "one-part", ("Гурвуулаа ижил үлдэгдэлтэй тохиолдлыг л тоолжээ.", "That counts only three numbers with the same remainder.")), (n(same[0]), "multiples-only", ("Зөвхөн $3$-т хуваагддаг тоонуудыг авчээ. Бусад тоо ч ийм нийлбэр өгч чадна.", "That takes only multiples of $3$. Other numbers can also give such a sum."))],
             (f"$3$-т хуваахад $0$, $1$, $2$ үлддэг тоо харгалзан ${cl[0]}$, ${cl[1]}$, ${cl[2]}$ байна. Гурвуулаа ижил үлдэгдэлтэй: ${plus(same)} = {sum(same)}$. Гурвуулаа өөр үлдэгдэлтэй: ${times(cl)} = {pr}$. Нийт ${sum(same)} + {pr} = {a}$.", f"There are ${cl[0]}$, ${cl[1]}$, ${cl[2]}$ numbers that leave $0$, $1$, $2$ on division by $3$, in this order. All three with the same remainder: ${plus(same)} = {sum(same)}$. All with different remainders: ${times(cl)} = {pr}$. In all ${sum(same)} + {pr} = {a}$."),
             ("Тоонуудыг $3$-т хуваахад гарах үлдэгдлээр нь гурван бүлэгт хуваагаарай.", "Sort the numbers into three groups by their remainder on division by $3$."), [f"Eq({' + '.join(f'binomial({c},3)' for c in cl)} + {cl[0]}*{cl[1]}*{cl[2]}, {a})"])


@X.kind("multi-step", 5, [11, 12, 13])
def _(s):
    T, u, v = cb(s + 1, 2), cb(s - 8, 2), cb(s - 9, 2)
    a = T - u - 2 * v
    assert a == sum(1 for q in range(100, 1000) if sum(map(int, str(q))) == s)
    return P(f"Цифрүүдийнх нь нийлбэр ${s}$ байх гурван оронтой хэдэн тоо байдаг вэ?", f"How many three-digit numbers have digits that add up to ${s}$?",
             n(a), [(n(T), "digit-too-big", ("Аль нэг цифр $9$-өөс их гарах тохиолдлыг хасаагүй байна.", "The cases with a digit greater than $9$ were not taken away.")), (n(cb(s + 2, 2)), "first-digit-zero", ("Эхний цифр $0$ байж болохгүй. $9$-өөс их цифр ч байж болохгүй.", "The first digit may not be $0$, and no digit may be greater than $9$.")), (n(T - u), "one-case-only", ("Зөвхөн эхний цифр $9$-өөс их гарах тохиолдлыг хасжээ. Нөгөө хоёр цифр бас хэтэрч болно.", "That takes away only the cases where the first digit is above $9$. The other two may be too large as well."))],
             (f"Цифрүүдийг $x$, $y$, $z$ гэе: $x + y + z = {s}$, $x \\ge 1$. Эхлээд $x$ цифрд $1$-ийг өгвөл ${C(s+1, 2)} = {T}$. Дараа нь $x \\ge 10$ байх ${C(s-8, 2)} = {u}$, $y \\ge 10$ байх ${C(s-9, 2)} = {v}$, $z \\ge 10$ байх мөн ${v}$ аргыг хасна. ${T} - {u} - 2 \\cdot {v} = {a}$.", f"Let the digits be $x$, $y$, $z$: $x + y + z = {s}$, $x \\ge 1$. Give $x$ its $1$ first: ${C(s+1, 2)} = {T}$. Take away the ways with $x \\ge 10$, ${C(s-8, 2)} = {u}$, those with $y \\ge 10$, ${C(s-9, 2)} = {v}$, and those with $z \\ge 10$, again ${v}$. ${T} - {u} - 2 \\cdot {v} = {a}$."),
             ("Цифрүүдийг $x$, $y$, $z$ гээрэй. Цифр бүр ямар завсарт байх ёстой вэ?", "Call the digits $x$, $y$, $z$. Between what limits must each digit be?"), [f"Eq(binomial({s+1},2) - binomial({s-8},2) - 2*binomial({s-9},2), {a})"])


@X.kind("figure", 4, [7, 8, 9])
def _(N):
    V = [(3.9 * math.cos(t), 3.1 * math.sin(t)) for t in (2 * math.pi * (i + .13 * math.sin(3 * i)) / N + .3 for i in range(N))]
    cr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
    assert all(cr(V[i], V[(i + 1) % N], V[j]) > 0 for i in range(N) for j in range(N) if j not in (i, (i + 1) % N)), "not convex"
    dg = [(i, j) for i, j in sub(range(N), 2) if (j - i) % N not in (1, N - 1)]
    hits = []
    for (i, j), (k, l) in sub(dg, 2):
        if len({i, j, k, l}) == 4 and cr(V[i], V[j], V[k]) * cr(V[i], V[j], V[l]) < 0 and cr(V[k], V[l], V[i]) * cr(V[k], V[l], V[j]) < 0:
            t = cr(V[k], V[l], V[i]) / (cr(V[k], V[l], V[i]) - cr(V[k], V[l], V[j]))
            hits.append((V[i][0] + t * (V[j][0] - V[i][0]), V[i][1] + t * (V[j][1] - V[i][1])))
    a, d, c = cb(N, 4), len(dg), N // 2
    assert a == len(hits) and all(math.dist(p, q) > 1e-6 for p, q in sub(hits, 2)) and d == N * (N - 3) // 2
    pts = {f"v{i}": p for i, p in enumerate(V)}
    objs = [polygon(*pts), seg("v0", f"v{c}", dashed=True), seg("v1", f"v{c+1}", dashed=True)]
    return P(f"Зурагт гүдгэр ${N}$ өнцөгт, түүний огтлолцсон хоёр диагональ байна. Бүх диагоналийг татахад олон өнцөгтийн дотор аль ч гурван диагональ нэг цэгт огтлолцохгүй. Диагоналиуд олон өнцөгтийн дотор нийт хэдэн цэгт огтлолцох вэ?", f"The figure shows a convex polygon with ${N}$ sides and two of its diagonals that cross. When all the diagonals are drawn, no three of them meet at one inside point. At how many points inside the polygon do the diagonals cross?",
             n(a), [(n(cb(d, 2)), "all-pairs", ("Диагоналийн бүх хосыг тоолжээ. Зарим хос олон өнцөгтийн дотор огтлолцохгүй.", "That counts every pair of diagonals. Some pairs do not cross inside the polygon.")), (n(d), "diagonals-counted", ("Энэ нь диагоналийн тоо.", "That is the number of diagonals.")), (n(cb(N, 2)), "pairs-of-vertices", ("Энэ нь оройн бүх хосын тоо буюу тал, диагоналийн нийт тоо.", "That is the number of pairs of vertices, that is, all sides and diagonals together."))],
             (f"Огтлолцох хоёр диагональ $4$ өөр оройг холбоно. Харин $4$ орой бүрээс яг нэг хос огтлолцсон диагональ гарна. Иймд ${C(N, 4)} = {a}$.", f"Two diagonals that cross use $4$ different vertices, and every $4$ vertices give exactly one pair of crossing diagonals. So ${C(N, 4)} = {a}$."),
             ("Нэг огтлолцлын цэгийг хэдэн орой тодорхойлох вэ?", "How many vertices fix one crossing point?"), [f"Eq(binomial({N},4), {a})"], fig=geo_fig(pts, objs, show=[], height=175))


PARTS = [A, B, CC, D, EE, FF, G, H, X]
