# -*- coding: utf-8 -*-
"""Probability and Statistics 4 · Pascal's triangle and the binomial theorem.

Skill: read and build Pascal's triangle, use the row sum 2^n, expand (a + b)^n,
find one term of an expansion without the others, and count shortest routes.
What goes wrong: rows and places counted from 1, the number inside b not raised
to its power, a sign lost, C(n, k) taken for the whole coefficient, the empty
set forgotten, the two parts of a route added instead of multiplied.
Can do it: pass between the triangle, an expansion and a street map, work back
from a coefficient to the power or the missing number, and use the theorem on
numbers (remainders, approximations, whole parts of roots).
"""
from itertools import combinations, product
from math import comb

import sympy as sp

from bank_kit import WHY, P, Part, Q, W, big, box_fig, circle, geo_fig, note, seg, table
from chart_kit import distbars, pascal, streets

UNIT, PREFIX = "binomial-theorem", "pst-bt"
TITLE = ("Паскалийн гурвалжин ба биномын теорем", "Pascal's Triangle & the Binomial Theorem")
BLURB = ("Паскалийн гурвалжин, мөрийн нийлбэр ба дэд олонлог, биномын задаргаа, ерөнхий гишүүн, торон дээрх хамгийн богино зам.",
         "Pascal's triangle, row sums and subsets, binomial expansions, the general term, and shortest routes on a street grid.")
MASTERY = {
    "skill": ("Паскалийн гурвалжин, биномын теоремыг ашиглан зэргийн задаргаа, түүний тодорхой гишүүн, торон дээрх замын тоог олно.",
              "Use Pascal's triangle and the binomial theorem to expand a power, find one term of it, and count routes on a grid."),
    "mistakes": [
        ("Мөр, байрыг $0$-ээс биш, $1$-ээс тоолох.", "Counting rows and places from $1$ instead of $0$."),
        ("$b$ доторх тоог зэрэгт дэвшүүлэхээ мартах.", "Forgetting to raise the number inside $b$ to its power."),
        ("$C_n^k$ тоог бүтэн коэффициент гэж үзэх.", "Taking $C_n^k$ for the whole coefficient."),
        ("Дэд олонлог тоолохдоо хоосон олонлогийг анзаарахгүй байх.", "Overlooking the empty set when counting subsets."),
        ("Цэгээр дайрах замын хоёр хэсгийг үржүүлэхийн оронд нэмэх.", "Adding the two parts of a route through a point instead of multiplying them."),
    ],
    "canDo": ("Гурвалжин, задаргаа, гудамжны зургийн хооронд чөлөөтэй шилжиж, коэффициентээс зэрэг ба үл мэдэгдэх тоог буцааж олж, теоремыг үлдэгдэл, ойролцоо тооцоонд хэрэглэнэ.",
              "Move freely between the triangle, an expansion and a street map, work back from a coefficient, and use the theorem for remainders and approximations."),
}
WHY.update({
    "row-off": ("Мөрийн дугаар нэгээр зөрсөн байна. Мөрийг $0$-ээс тоолно.", "The row is off by one. Rows are counted from $0$."),
    "choice-only": ("Тооноос зөвхөн $C_n^k$-г авчээ. Хаалтан доторх тоо ч зэрэгт дэвшиж үржигдэнэ.", "The only number used is $C_n^k$. The numbers in the bracket are raised to their powers and multiplied in as well."),
    "not-raised": ("Хаалтан доторх тоог зэрэгт дэвшүүлээгүй байна.", "The numbers in the bracket were not raised to their powers."),
    "no-choice": ("$C_n^k$ тоогоор үржүүлээгүй байна. Ийм гишүүн олон удаа гардаг.", "The factor $C_n^k$ is missing. Such a term comes up many times."),
    "one-of-two": ("Хоёр шийдтэй. Нэгийг нь орхижээ.", "There are two solutions. One is missing."),
    "all-routes": ("Энэ нь ямар ч нөхцөлгүй бүх хамгийн богино замын тоо.", "That is the number of all shortest routes, with no condition."),
    "added": ("Замын хоёр хэсгийг нэмжээ. Эхний хэсгийн зам бүр хоёр дахь хэсгийн зам бүртэй нийлэх тул үржүүлнэ.", "The two parts of the route were added. Every first part goes with every second part, so multiply."),
})


# --- helpers ----------------------------------------------------------------
def m(v):
    v = Q(v)
    return f"${big(int(v))}$" if v.q == 1 else f"$\\frac{{{v.p}}}{{{v.q}}}$"


def sf(n, case):
    """Only the ending: after $x^3$ or $C_9^4$ it follows the last number read."""
    return W(n, case).rsplit("-", 1)[1]


def po(cs, v="x"):
    """{power: coefficient} as a textbook prints it, highest power first."""
    out = ""
    for p in sorted(cs, reverse=True):
        c = int(cs[p])
        if not c:
            continue
        t = "" if p == 0 else pw(v, p)
        a = big(abs(c)) if abs(c) != 1 or p == 0 else ""
        out += (f" {'-' if c < 0 else '+'} " if out else "-" if c < 0 else "") + a + t
    return out or "0"


def ex(a, b, n):
    """(ax + b)^n as {power: coefficient}, multiplied out one bracket at a time and compared with the theorem."""
    r = {0: 1}
    for _ in range(n):
        s = {}
        for p, c in r.items():
            s[p + 1], s[p] = s.get(p + 1, 0) + a * c, s.get(p, 0) + b * c
        r = s
    assert all(r[k] == comb(n, k) * a ** k * b ** (n - k) for k in range(n + 1))
    return r


def br(a, b, v="x"):
    return po({1: a, 0: b}, v)


def pw(t, n):
    return t if n == 1 else f"{t}^{n}" if n < 10 else f"{t}^{{{n}}}"


def C(n, k):
    u = lambda i: str(i) if i < 10 else f"{{{i}}}"
    return f"C_{u(n)}^{u(k)}"


def ls(v):
    return ",\\ ".join(map(str, v))


def ways(w, h, holes=(), closed=(), start=(0, 0)):
    """Routes right or up from start to (w, h), counted corner by corner."""
    shut = {frozenset(e) for e in closed}
    r = {}
    for x in range(start[0], w + 1):
        for y in range(start[1], h + 1):
            if (x, y) in holes:
                r[x, y] = 0
            else:
                r[x, y] = 1 if (x, y) == start else sum(r.get(p, 0) for p in ((x - 1, y), (x, y - 1)) if frozenset((p, (x, y))) not in shut)
    return r[w, h]


def routes(w, h):
    """Every route as its list of corners."""
    for up in combinations(range(w + h), h):
        x = y = 0
        r = [(0, 0)]
        for i in range(w + h):
            x, y = (x, y + 1) if i in up else (x + 1, y)
            r.append((x, y))
        yield r


RU = ("Зөвхөн баруун тийш эсвэл дээш явна.", "You go only to the right or up.")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Паскалийн гурвалжин", "Pascal's triangle"),
         ("Мөр ба байрыг $0$-ээс эхлэн тоолно. $n$-р мөрийн $k$-р байрт $C_n^k$ байна.", "Rows and places are counted from $0$. Place $k$ of row $n$ holds $C_n^k$."),
         ("Гурвалжныг нэмэх дүрмээр байгуулж, мөр, диагоналийн зүй тогтлыг ашиглах.", "Build the triangle with the adding rule and use the patterns of its rows and diagonals."),
         ("Тоо бүр дээд талын хоёр тооны нийлбэр: $C_n^k = C_{n-1}^{k-1} + C_{n-1}^k$. $C_n^k$ тоог $\\binom{n}{k}$ гэж бас бичдэг.", "Each number is the sum of the two above it: $C_n^k = C_{n-1}^{k-1} + C_{n-1}^k$. $C_n^k$ is also written $\\binom{n}{k}$."))


@A.kind("figure", 1, [(5, 2), (6, 2), (7, 3)])
def _(n, k):
    p, q = comb(n, k), comb(n, k + 1)
    r = p + q
    return P("Зурагт Паскалийн гурвалжны хэсгийг үзүүлэв. Хоёр тооны оронд $p$, $q$ үсэг бичжээ. $q$ хэд вэ?", "The figure shows part of Pascal's triangle. Two of its numbers were replaced by the letters $p$ and $q$. What is $q$?",
             m(r), [(m(p), "halfway", ("Энэ нь $p$. $q$ түүний доорх мөрөнд байна.", "That is $p$. $q$ is in the row below it.")),
                    (m(comb(n + 1, k)), "place-off", ("Энэ нь $q$-гийн зүүн талын тоо.", "That is the number to the left of $q$.")),
                    (m(comb(n + 2, k + 1)), "row-off", ("Энэ тоо нэг мөр доор байрлана.", "That number is one row lower."))],
             (f"$p = {comb(n-1, k-1)} + {comb(n-1, k)} = {p}$. $q = {p} + {q} = {r}$.",) * 2,
             ("Эхлээд $p$-г дээрх хоёр тооноос нь олоорой.", "Find $p$ first, from the two numbers above it."),
             [f"Eq(binomial({n+1}, {k+1}), {r})", f"Eq({comb(n-1, k-1)} + {comb(n-1, k)} + {q}, {r})"],
             fig=pascal(n + 1, hide={(n, k): "p", (n + 1, k + 1): "q"}, first=n - 2))


@A.kind("reverse", 2, [(10, 3), (9, 2), (11, 1)])
def _(n, k):
    a, b, c = (comb(n, k + i) for i in range(3))
    p, d, t = a + b, b + c, a + 2 * b + c
    pts = {"a": (-2, 2.4), "b": (0, 2.4), "c": (2, 2.4), "p": (-1, 1.2), "d": (1, 1.2), "t": (0, 0)}
    f = geo_fig(pts, [note(i, s) for i, s in (("a", a), ("b", "b"), ("c", "c"), ("p", p), ("d", "d"), ("t", t))], height=120)
    return P("Паскалийн гурвалжны дараалсан гурван мөрийн хэсгийг зурагт үзүүлэв. Гурван тооны оронд үсэг бичжээ. $c$ хэд вэ?", "The figure shows a piece of three neighbouring rows of Pascal's triangle. Three of the numbers were replaced by letters. What is $c$?",
             m(c), [(m(b), "halfway", ("Энэ нь $b$.", "That is $b$.")), (m(d), "halfway", ("Энэ нь $d$.", "That is $d$.")),
                    (m(d + b), "added", ("$d = b + c$ тул $c$-г олохдоо $d$-ээс $b$-г хасна. Энд нэмжээ.", "Since $d = b + c$, subtract $b$ from $d$ to get $c$. Here they were added."))],
             (f"$b = {p} - {a} = {b}$, $d = {t} - {p} = {d}$, $c = {d} - {b} = {c}$.",) * 2,
             ("Доод тоо нь дээрх хоёрын нийлбэр. Хасах үйлдлээр дээш буцаарай.", "A lower number is the sum of the two above it. Go back up by subtracting."),
             [f"Eq({a} + {b}, {p})", f"Eq({b} + {c}, {t} - {p})", f"Eq(binomial({n}, {k+2}), {c})"], fig=f)


@A.kind("reverse", 2, [(8, True), (6, False), (10, True)])
def _(k, one):
    n = 2 * k if one else 2 * k + 1
    row = [comb(n, i) for i in range(n + 1)]
    assert [i for i, v in enumerate(row) if v == max(row)] == ([k] if one else [k, k + 1])
    st = ((f"Паскалийн гурвалжны нэг мөрийн хамгийн их тоо зөвхөн нэг удаа, ${k}$-р байрт бичигдсэн.", f"The largest number in a row of Pascal's triangle stands there only once, at place ${k}$.") if one else
          (f"Паскалийн гурвалжны нэг мөрийн хамгийн их тоо хоёр удаа, ${k}$-р ба ${k+1}$-р байрт бичигдсэн.", f"The largest number in a row of Pascal's triangle stands there twice, at places ${k}$ and ${k+1}$."))
    why = ((f"Дунд байр нь ${k}$ тул сүүлийн байр $2 \\cdot {k} = {n}$.", f"The middle place is ${k}$, so the last place is $2 \\cdot {k} = {n}$.") if one else
           (f"Дундын хоёр байр ${k}$ ба ${k+1}$ тул сүүлийн байр ${k} + {k+1} = {n}$.", f"The two middle places are ${k}$ and ${k+1}$, so the last place is ${k} + {k+1} = {n}$."))
    return P(f"{st[0]} Байрыг $0$-ээс тоолно. Энэ мөрийн $1$-р байрт ямар тоо байх вэ?", f"{st[1]} Places are counted from $0$. What number stands at place $1$ of this row?",
             m(n), [(m(n + 1), "row-off", ("Энэ нь мөрөнд хэдэн тоо байгааг заана. $1$-р байрын тоо мөрийн дугаартай тэнцүү.", "That is how many numbers the row has. The number at place $1$ equals the row's number.")),
                    (m(k), "halfway", ("Энэ нь дунд байрын дугаар, мөрийн дугаар биш.", "That is the number of a middle place, not of the row.")),
                    (m(n - 1), "row-off")],
             (f"{why[0]} Энэ нь ${n}$-р мөр, $1$-р байрт ${C(n, 1)} = {n}$.", f"{why[1]} This is row ${n}$, and place $1$ holds ${C(n, 1)} = {n}$."),
             ("Мөр тэгш хэмтэй. Сүүлийн тоо хэддүгээр байрт байх вэ?", "The row is symmetric. At what place is its last number?"),
             [f"Eq(binomial({n}, 1), {n})", f"binomial({n}, {k}) > binomial({n}, {k-1})", f"Eq(binomial({n}, {k}), binomial({n}, {n-k}))"])


@A.kind("figure", 3, [(2, 10), (2, 12), (3, 9)])
def _(j, n):
    v = [comb(i, j) for i in range(j, n + 1)]
    s = sum(v)
    assert s == comb(n + 1, j + 1)
    return P(f"Паскалийн гурвалжны ${j}$-р мөрөөс ${n}$-р мөр хүртэлх мөр бүрийн ${j}$-р байрын тоог нэмэв: ${v[0]} + {v[1]} + {v[2]} + {v[3]} + \\ldots + {v[-1]}$. Мөр, байрыг $0$-ээс тоолно. Зурагт гурвалжны эхлэлийг үзүүлэв. Нийлбэрийг олоорой.", f"The numbers at place ${j}$ of every row from row ${j}$ to row ${n}$ of Pascal's triangle are added: ${v[0]} + {v[1]} + {v[2]} + {v[3]} + \\ldots + {v[-1]}$. Rows and places are counted from $0$. The figure shows the top of the triangle. Find the sum.",
             m(s), [(m(v[-1]), "halfway", ("Энэ нь зөвхөн сүүлийн нэмэгдэхүүн.", "That is only the last number added.")),
                    (m(comb(n, j + 1)), "row-off", ("Энэ нийлбэрт сүүлийн нэмэгдэхүүн ороогүй байна. Нэг мөр доош харна.", "The last number is missing from this sum. Look one row lower.")),
                    (m(comb(n + 1, j)), "place-off", ("Доорх мөрийн буруу байрыг авчээ. Гурвалжны эхэнд богино нийлбэрээр шалгаарай.", "That is the wrong place of the row below. Test it on a short sum at the top of the triangle."))],
             (f"Гурвалжинд ${v[0]} + {v[1]} = {comb(j+2, j+1)}$, ${v[0]} + {v[1]} + {v[2]} = {comb(j+3, j+1)}$. Ийм нийлбэр сүүлийн нэмэгдэхүүний доорх мөрөнд, нэг байр цааш бичээстэй байдаг. Иймд нийлбэр ${C(n+1, j+1)} = {s}$.", f"In the triangle ${v[0]} + {v[1]} = {comb(j+2, j+1)}$ and ${v[0]} + {v[1]} + {v[2]} = {comb(j+3, j+1)}$. Such a sum stands one row below the last number added, one place further on. So the sum is ${C(n+1, j+1)} = {s}$."),
             ("Эхний хоёр, дараа нь эхний гурван тоог нэмж, нийлбэрүүдийг зургаас олоорой.", "Add the first two, then the first three numbers, and find these sums in the figure."),
             [f"Eq(Sum(binomial(i, {j}), (i, {j}, {n})).doit(), {s})", f"Eq({'+'.join(map(str, v))}, {s})"], fig=pascal(6))


@A.kind("figure", 2, [9, 10, 11])
def _(n):
    odd = sum(comb(n, k) % 2 for k in range(n + 1))
    ev = n + 1 - odd
    return P(f"Зурагт Паскалийн гурвалжны $0$-ээс $7$ хүртэлх мөрийг тэмдгээр үзүүлэв: ● нь сондгой тоо, ○ нь тэгш тоо. Мөрийг $0$-ээс дугаарлана. ${n}$-р мөрөнд хэдэн тэгш тоо байх вэ?", f"The figure shows rows $0$ to $7$ of Pascal's triangle with signs: ● is an odd number and ○ an even one. Rows are numbered from $0$. How many even numbers are there in row ${n}$?",
             m(ev), [(m(odd), "halfway", ("Энэ нь сондгой тооны ширхэг.", "That is how many odd numbers there are.")),
                     (m(n + 1), "halfway", ("Энэ нь мөрөнд байгаа бүх тооны ширхэг.", "That is how many numbers the row has in all.")),
                     (m(n - odd), "row-off", (f"${n}$-р мөрөнд ${n}$ биш, ${n+1}$ тоо байдаг.", f"Row ${n}$ has ${n+1}$ numbers, not ${n}$."))],
             (f"Ижил хоёр тэмдгийн доор ○, өөр хоёр тэмдгийн доор ● гарна. Ингэж үргэлжлүүлбэл ${n}$-р мөрөнд ${odd}$ ширхэг ● байна. ${n+1} - {odd} = {ev}$.", f"Below two equal signs comes ○, below two different signs comes ●. Continued this way, row ${n}$ has ${odd}$ of the signs ●. ${n+1} - {odd} = {ev}$."),
             ("Сондгой ба сондгойн нийлбэр тэгш, тэгш ба сондгойн нийлбэр сондгой.", "Odd plus odd is even, and even plus odd is odd."),
             ["Eq(" + "+".join(f"Mod(binomial({n}, {i}) + 1, 2)" for i in range(n + 1)) + f", {ev})"],
             fig=pascal(7, hide={(r, k): "●" if comb(r, k) % 2 else "○" for r in range(8) for k in range(r + 1)}))


@A.kind("explain", 2, [(11, False), (13, True), (15, False)])
def _(n, back):
    k = n // 2
    a, b = (max(comb(i, j) for j in range(i + 1)) for i in (n, n + 1))
    assert n % 2 and b == 2 * a
    v, given = (a, b) if back else (b, a)
    t = lambda x, y: table([x, f"${n}$", f"${n+1}$"], [[y, *(("?", f"${big(b)}$") if back else (f"${big(a)}$", "?"))]])
    if back:
        wr = [(m(b), "row-off", (f"Энэ нь ${n+1}$-р мөрийн тоо. Түүнийг ${n}$-р мөрийн хоёр тоо нэмж гаргасан.", f"That is the number in row ${n+1}$. It is the sum of two numbers in row ${n}$.")),
              (m(2 * b), "arith", ("Эсрэг тийш явжээ. Дээд мөрийн хамгийн их тоо бага байна.", "That goes the wrong way. The largest number in the row above is smaller.")),
              (m(comb(n, k - 1)), "place-off", (f"Энэ нь ${n}$-р мөрийн хамгийн их тооны хажуугийн тоо.", f"That is the number beside the largest one in row ${n}$."))]
        end = (f"$\\frac{{{big(b)}}}{{2}} = {big(a)}$",) * 2
    else:
        wr = [(m(a), "row-off", (f"Энэ нь ${n}$-р мөрийн тоо. Доорх мөрийн хамгийн их тоо илүү их байна.", f"That is the number in row ${n}$. The largest number in the row below is greater.")),
              (m(comb(n + 1, k)), "place-off", (f"Энэ нь ${n+1}$-р мөрийн хамгийн их тооны хажуугийн тоо.", f"That is the number beside the largest one in row ${n+1}$.")),
              (m(comb(n + 2, k + 1)), "row-off", (f"Энэ нь ${n+2}$-р мөрийн хамгийн их тоо.", f"That is the largest number in row ${n+2}$."))]
        end = (f"$2 \\cdot {big(a)} = {big(b)}$",) * 2
    return P(f"Хүснэгтэд Паскалийн гурвалжны зэргэлдээ хоёр мөрийн хамгийн их тоог бичжээ. Мөрийг $0$-ээс тоолно. «?» тэмдгийн оронд байх тоог олоорой.{t('Мөр', 'Хамгийн их тоо')}", f"The table gives the largest number in each of two neighbouring rows of Pascal's triangle. Rows are counted from $0$. Find the number in place of “?”.{t('Row', 'Largest number')}",
             m(v), wr,
             (f"${n}$-р мөрөнд ${n+1}$ тоо байгаа тул хамгийн их тоо дунд нь хоёр удаа зэрэгцэн бичигдэнэ. Тэр хоёрын нийлбэр нь ${n+1}$-р мөрийн дунд байх хамгийн их тоо. Иймд {end[0]}.", f"Row ${n}$ has ${n+1}$ numbers, so its largest number stands twice, side by side in the middle. These two add up to the middle number of row ${n+1}$, which is its largest. So {end[1]}."),
             (f"${n}$-р мөрийн хамгийн их тоо хэдэн удаа бичигдэх вэ? Гурвалжны $3$, $4$-р мөр дээр туршиж үзээрэй.", f"How many times is the largest number written in row ${n}$? Try it with rows $3$ and $4$ of the triangle."),
             [f"Eq(binomial({n}, {k}), {a})", f"Eq(binomial({n+1}, {k+1}), {b})", f"Eq(2*{a}, {b})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Мөрийн нийлбэр ба дэд олонлог", "Row sums and subsets"),
         ("Хоосон олонлогийг тооцох эсэхийг эхлээд шийднэ.", "Decide first whether the empty set counts."),
         ("Дурын хэмжээтэй бүлгийн тоог $2^n$ зэргээр, нөхцөлтэй бүлгийн тоог түүнээс олох.", "Count groups of any size with $2^n$, and groups with a condition from it."),
         ("$n$ элементтэй олонлог $2^n$ дэд олонлогтой: $C_n^0 + C_n^1 + \\ldots + C_n^n = 2^n$.", "A set of $n$ elements has $2^n$ subsets: $C_n^0 + C_n^1 + \\ldots + C_n^n = 2^n$."))


@B.kind("reverse", 1, [9, 11, 12])
def _(n):
    s = sum(comb(n, k) for k in range(n + 1))
    assert s == 2 ** n
    return P(f"Паскалийн гурвалжны нэг мөрийн бүх тооны нийлбэр ${s}$. Энэ мөрөнд хэдэн тоо байгаа вэ?", f"All the numbers in one row of Pascal's triangle add up to ${s}$. How many numbers are there in this row?",
             m(n + 1), [(m(n), "row-off", ("Энэ нь мөрийн дугаар. Байрыг $0$-ээс тоолдог болохоор мөрөнд үүнээс нэг илүү тоо байна.", "That is the row's number. Places start at $0$, so there is one number more.")),
                        (m(n + 2), "arith", (f"${s} = {pw('2', n)}$. Зэрэг дээр нэгийг нэг л удаа нэмнэ.", f"${s} = {pw('2', n)}$. Add one to the exponent only once.")),
                        (m(s // 2), "arith", ("Нийлбэрийг $2$-т хуваажээ. $2$-ын хэддүгээр зэрэг болохыг олно.", "The sum was divided by $2$. Find which power of $2$ it is."))],
             (f"${s} = {pw('2', n)}$ тул энэ нь ${n}$-р мөр. $0$-ээс ${n}$ хүртэл ${n+1}$ байр бий.", f"${s} = {pw('2', n)}$, so this is row ${n}$. From $0$ to ${n}$ there are ${n+1}$ places."),
             ("Нийлбэрийг $2$-ын зэрэг болгон бичээрэй.", "Write the sum as a power of $2$."), ["Eq(" + "+".join(str(comb(n, i)) for i in range(n + 1)) + f", {s})", f"Eq(2**({n+1} - 1), {s})"])


@B.kind("direct", 2, [(9, 6), (10, 5), (8, 7)])
def _(n, g):
    v = sum(1 for r in range(1, n + 1) for c in combinations(range(1, n + 1), r) if max(c) == g)
    assert v == 2 ** (g - 1)
    return P(f"$1$, $2$, …, ${n}$ тоонуудаас нэг буюу түүнээс олныг авч олонлог зохионо. Хамгийн их элемент нь ${g}$ байх хэдэн олонлог бий вэ?", f"Sets are made by taking one or more of the numbers $1$, $2$, …, ${n}$. How many of these sets have ${g}$ as their greatest element?",
             m(v), [(m(2 ** g), "free-choice", (f"${g}$ заавал орох ёстой тул түүний хувьд хоёр боломж байхгүй.", f"${g}$ has to be in the set, so there are not two possibilities for it.")),
                    (m(v - 1), "empty-set", (f"Зөвхөн ${g}$ гэсэн ганц элементтэй олонлогийг орхижээ.", f"The set with ${g}$ alone was left out.")),
                    (m(2 ** (n - 1)), "free-choice", (f"{W(g, 'abl')} их тоо орж болохгүй.", f"Numbers greater than ${g}$ must not be in the set.")),
                    (m(g - 1), "one-case", (f"Энэ нь ${g}$ ба өөр яг нэг тоотой олонлогийн тоо.", f"That counts only the sets made of ${g}$ and one other number."))],
             (f"${g}$ заавал орно, түүнээс их тоо орохгүй. Түүнээс бага ${g-1}$ тоо тус бүр орох эсвэл орохгүй: $2^{g-1} = {v}$.", f"${g}$ is in, and nothing greater is. Each of the ${g-1}$ smaller numbers is in or out: $2^{g-1} = {v}$."),
             ("Тоо бүрийн хувьд асуугаарай: заавал орох уу, орж болохгүй юу, чөлөөтэй юу?", "Ask about each number: must it be in, must it be out, or is it free?"),
             ["Eq(" + "+".join(str(comb(g - 1, i)) for i in range(g)) + f", {v})", f"Eq(2**({g}-1), {v})"])


@B.kind("compare", 2, [(7, 9, 4), (6, 8, 3), (8, 10, 5)])
def _(a, b, k):
    u, v = sum(1 for _ in product((0, 1), repeat=a)), sum(1 for _ in combinations(range(b), k))
    d = u - v
    assert d > 1 and u == 2 ** a and v == comb(b, k)
    t = lambda h, r1, r2: table(h, [["$A$", f"${a}$", r1], ["$B$", f"${b}$", r2]])
    return P(f"Хоёр пиццаны газар нэмэлтийг дараах дүрмээр авна. Нэг төрлийн нэмэлтийг давтаж авахгүй.{t(['Газар', 'Нэмэлтийн төрөл', 'Дүрэм'], 'хэдийг ч авч болно, огт авахгүй байж ч болно', f'яг ${k}$ төрөл')}$A$ газарт $B$ газраас хэдээр олон өөр пицца захиалж болох вэ?", f"Two pizza places have these rules for toppings. No topping is taken twice.{t(['Place', 'Kinds of topping', 'Rule'], 'any number, even none', f'exactly ${k}$ kinds')}How many more different pizzas can be ordered at $A$ than at $B$?",
             m(d), [(m(d - 1), "empty-set", ("Нэмэлтгүй пиццаг хасжээ. $A$ газарт үүнийг зөвшөөрдөг.", "The pizza with no topping was left out. Place $A$ allows it.")),
                    (m(v), "halfway", ("Энэ нь $B$ газрын пиццаны тоо.", "That is the number of pizzas at $B$.")), (m(u), "halfway", ("Энэ нь $A$ газрын пиццаны тоо.", "That is the number of pizzas at $A$."))],
             (f"$A$: $2^{a} = {u}$. $B$: ${C(b, k)} = {v}$. Ялгавар ${u} - {v} = {d}$.", f"$A$: $2^{a} = {u}$. $B$: ${C(b, k)} = {v}$. The difference is ${u} - {v} = {d}$."),
             ("$A$ газарт нэмэлт бүрийг авах эсэхээ шийднэ. $B$ газарт хэдийг авах нь тогтсон.", "At $A$ you decide yes or no for every topping. At $B$ the number taken is fixed."),
             [f"Eq(2**{a} - binomial({b}, {k}), {d})"])


@B.kind("modelling", 2, [6, 8, 10])
def _(n):
    v = sum(1 for s in product((0, 1), repeat=n) if sum(s) > n / 2)
    mid = comb(n, n // 2)
    assert v == (2 ** n - mid) // 2
    return P(f"Тест ${n}$ асуулттай. Асуулт бүрд «үнэн» эсвэл «худал» гэж хариулна. «Үнэн» хариулт нь «худал» хариултаасаа олон байхаар тестийг хэдэн янзаар бөглөж болох вэ?", f"A test has ${n}$ questions. Each is answered “true” or “false”. In how many ways can the test be filled in with more “true” answers than “false” ones?",
             m(v), [(m(2 ** (n - 1)), "tie-forgotten", ("Бүх боломжийг шууд хоёр хуваажээ. Хоёр хариулт тэнцүү тоотой байх тохиолдол аль талд нь ч орохгүй.", "All the ways were simply halved. The cases with equal numbers of both answers belong to neither side.")),
                    (m(2 ** n - mid), "halfway", ("Энэ тоонд «худал» нь олон байх тохиолдол бас орсон.", "That also counts the cases with more “false” answers.")),
                    (m(comb(n, n // 2 + 1)), "one-case", (f"Энэ нь яг ${n//2+1}$ «үнэн» хариулттай тохиолдлын тоо. Үүнээс олон «үнэн» байж бас болно.", f"That counts only the cases with exactly ${n//2+1}$ “true” answers. There may be more of them."))],
             (f"Нийт ${pw('2', n)} = {2**n}$ боломж бий, үүнээс ${C(n, n//2)} = {mid}$ үед хоёр хариулт тэнцүү. Үлдсэнийх нь яг талд нь «үнэн» олон: $\\frac{{{2**n} - {mid}}}{{2}} = {v}$.", f"There are ${pw('2', n)} = {2**n}$ ways, and in ${C(n, n//2)} = {mid}$ of them the numbers are equal. In exactly half of the rest “true” wins: $\\frac{{{2**n} - {mid}}}{{2}} = {v}$."),
             ("Бүх хариултыг эсрэгээр нь сольж үзээрэй. «Үнэн» нь олон байсан тест юу болох вэ?", "Turn every answer into its opposite. What becomes of a test with more “true” answers?"),
             ["Eq(" + "+".join(str(comb(n, i)) for i in range(n // 2 + 1, n + 1)) + f", {v})", f"Eq((2**{n} - binomial({n}, {n//2}))/2, {v})"])


@B.kind("reverse", 3, [60, 250, 1020])
def _(need):
    f = lambda n: 2 ** n - 1 - n
    n = next(i for i in range(2, 30) if f(i) >= need)
    assert 2 ** (n - 1) >= need > f(n - 1) and f(n) == sum(comb(n, i) for i in range(2, n + 1))
    return P(f"Салатны газарт хүн бүр дор хаяж хоёр өөр төрлийн нэмэлт авна, хэдэн төрлийг ч авч болно. ${need}$-аас цөөнгүй өөр салат захиалах боломжтой байхын тулд хамгийн цөөндөө хэдэн төрлийн нэмэлт хэрэгтэй вэ?".replace(f"${need}$-аас", W(need, "abl")), f"At a salad bar everyone takes at least two different kinds of topping, with no upper limit. What is the smallest number of kinds of topping that makes at least ${need}$ different salads possible?",
             m(n), [(m(n - 1), "empty-set", (f"${pw('2', n-1)} = {2**(n-1)}$ боловч нэмэлтгүй ба ганц нэмэлттэй салатыг хасахад ${f(n-1)}$ үлдэнэ.", f"${pw('2', n-1)} = {2**(n-1)}$, but without the salads of no topping or one topping only ${f(n-1)}$ are left.")),
                    (m(n + 1), "not-least", ("Хүрэлцэнэ, гэхдээ хамгийн цөөн нь биш. Нэг төрлөөр цөөлж шалгаарай.", "That is enough, but not the smallest number. Try one kind fewer.")),
                    (m(need // 2), "linear", ("Салатны тоог $2n$ гэж тооцжээ. Нэмэлт бүр дэд олонлогийн тоог хоёр дахин өсгөдөг.", "The number of salads was taken as $2n$. Each new topping doubles the number of subsets."))],
             (f"$n$ төрөл бол $2^n - 1 - n$ салат. $n = {n-1}$ үед ${2**(n-1)} - 1 - {n-1} = {f(n-1)}$, $n = {n}$ үед ${2**n} - 1 - {n} = {f(n)}$.", f"With $n$ kinds there are $2^n - 1 - n$ salads. For $n = {n-1}$ this is ${2**(n-1)} - 1 - {n-1} = {f(n-1)}$, for $n = {n}$ it is ${2**n} - 1 - {n} = {f(n)}$."),
             ("Бүх дэд олонлогоос ямар хоёр хэмжээтэйг нь хасах вэ?", "Subsets of what two sizes must be taken away from all the subsets?"),
             [f"2**{n} - 1 - {n} >= {need}", f"2**{n-1} - 1 - {n-1} < {need}"])


@B.kind("multi-step", 3, [5, 6, 7])
def _(n):
    v = sum(sum(s) for s in product((0, 1), repeat=n))
    assert v == n * 2 ** (n - 1) and sum(sum(s) for s in product((0, 1), repeat=2)) == 4
    t = lambda h, ab: table(h, [["$1$", "$A$", "$1$"], ["$2$", "$B$", "$1$"], ["$3$", ab, "$2$"]])
    return P(f"Сурагчдаас бүрдүүлж болох хоосон биш бүлэг бүр яг нэг өдөр жижүүр хийнэ. Тэр өдөр жижүүр бүр нэг хоолны талон авна. Хүснэгтэд $A$, $B$ хоёр сурагчтай үеийг үзүүлэв: нийт $4$ талон.{t(['Өдөр', 'Жижүүр', 'Талон'], '$A$ ба $B$')}Хэрэв сурагч ${n}$ бол бүх өдөр нийлээд хэдэн талон өгөх вэ?", f"Every non-empty group that can be formed from the pupils is on duty for exactly one day. That day each pupil on duty gets one lunch ticket. The table shows the case of two pupils, $A$ and $B$: $4$ tickets in all.{t(['Day', 'On duty', 'Tickets'], '$A$ and $B$')}How many tickets are given out over all the days if there are ${n}$ pupils?",
             m(v), [(m(2 ** (n - 1)), "halfway", ("Энэ нь нэг сурагчийн авах талоны тоо.", "That is how many tickets one pupil gets.")), (m(2 ** n - 1), "halfway", ("Энэ нь өдрийн тоо.", "That is the number of days.")),
                    (m(n * (2 ** n - 1)), "all-every-day", ("Өдөр бүр бүх сурагч жижүүр хийдэг мэт тооцжээ.", "That would be right only if all the pupils were on duty every day."))],
             (f"Нэг сурагч орсон бүлэг $2^{n-1} = {2**(n-1)}$ байна, учир нь бусад ${n-1}$ сурагч тус бүр орох эсвэл орохгүй. Иймд нийт ${n} \\cdot {2**(n-1)} = {v}$ талон.", f"One given pupil is in $2^{n-1} = {2**(n-1)}$ groups, because each of the other ${n-1}$ pupils is in or out. So ${n} \\cdot {2**(n-1)} = {v}$ tickets in all."),
             ("Өдрөөр биш, нэг сурагчаар тоолоорой: тэр хэдэн бүлэгт орох вэ?", "Count by pupil and not by day: how many groups is one pupil in?"),
             ["Eq(" + "+".join(f"{i}*binomial({n}, {i})" for i in range(1, n + 1)) + f", {v})"])


# ---------------------------------------------------------------- C
Cc = Part("C", 2, ("Биномын задаргаа", "Expanding a binomial"),
          ("$(a+b)^n$ илэрхийллийн хаалтыг нээхэд гарах олон гишүүнтийг түүний задаргаа гэнэ.", "The polynomial you get from $(a+b)^n$ by opening the brackets is called its expansion."),
          ("$(a+b)^n$ илэрхийллийн хаалтыг нээх, задаргаанаас нь зэргийг буцааж олох.", "Expand $(a+b)^n$, and find the power again from its expansion."),
          ("$(a+b)^n = C_n^0 a^n + C_n^1 a^{n-1}b + \\ldots + C_n^n b^n$. $a$-гийн зэрэг нэгээр буурч, $b$-гийн зэрэг нэгээр өснө.", "$(a+b)^n = C_n^0 a^n + C_n^1 a^{n-1}b + \\ldots + C_n^n b^n$. The power of $a$ goes down by one and that of $b$ goes up by one."))


@Cc.kind("direct", 1, [("x", 3, 4), ("y", -4, 3), ("a", -2, 5)])
def _(v, b, n):
    r = ex(1, b, n)
    f = lambda d: f"${po(d, v)}$"
    e = br(1, b, v)
    row, pows = ls(comb(n, k) for k in range(n + 1)), ls(b ** k for k in range(n + 1))
    return P(f"$({e})^{n}$ илэрхийллийн хаалтыг нээж, ${v}$-ийн зэрэг буурах дарааллаар бичээрэй.", f"Expand $({e})^{n}$. Write the powers of ${v}$ in descending order.",
             f(r), [(f({n: 1, 0: b ** n}), "ends-only", ("Хоёр гишүүнтийг зэрэгт дэвшүүлэхэд зөвхөн захын хоёр гишүүн гардаггүй. Дундах гишүүдийг орхижээ.", "A power of a binomial has more than the two end terms. The terms in between are missing.")),
                    (f({n - k: comb(n, k) * (b if k else 1) for k in range(n + 1)}), "not-raised", (f"${b}$ тоог зэрэгт дэвшүүлээгүй байна.", f"The number ${b}$ was not raised to its powers.")),
                    (f({n - k: b ** k for k in range(n + 1)}), "no-choice", ("Паскалийн гурвалжны мөрийн тоонуудаар үржүүлээгүй байна.", "The numbers from the row of Pascal's triangle were not multiplied in."))],
             (f"${n}$-р мөр: ${row}$. ${b}$ тооны зэргүүд: ${pows}$. Харгалзах тоонуудыг үржүүлнэ: ${po(r, v)}$.", f"Row ${n}$: ${row}$. Powers of ${b}$: ${pows}$. Multiply them in pairs: ${po(r, v)}$."),
             ("Эхлээд гурвалжны мөрийг, доор нь хоёр дахь тооны зэргүүдийг бичээрэй.", "Write the row of the triangle first, and the powers of the second number below it."),
             [f"Eq(expand((x+({b}))**{n}).coeff(x, {i}), {r[i]})" for i in range(n + 1)])


@Cc.kind("reverse", 2, [(1, -4, 3), (1, 2, 5), (2, 1, 4)])
def _(a, b, n):
    r = ex(a, b, n)
    f = lambda a, b, n: f"$({br(a, b)})^{n}$"
    raw = f(1, r[0], n) if abs(b) > 1 else f(r[n], 1, n)
    return P(f"${po(r)}$ олон гишүүнтийг $(px + q)^n$ хэлбэрээр бичээрэй. Энд $p$, $q$ нь бүхэл тоо, $p > 0$.", f"Write the polynomial ${po(r)}$ in the form $(px + q)^n$, where $p$ and $q$ are integers and $p > 0$.",
             f(a, b, n), [(f(a, -b, n), "sign", ("Хоёр дахь гишүүний тэмдгийг $q$-гийн тэмдэгтэй жишээрэй.", "Compare the sign of the second term with the sign of $q$.")),
                          (f(a, b, n + 1), "row-off", ("Гишүүний тоог зэрэг гэж авчээ. Гишүүн нь зэргээсээ нэгээр олон.", "The number of terms was taken for the exponent. There is one term more than that.")),
                          (raw, "not-rooted", ("Захын гишүүний тоог шууд авчээ. Тэр тоо нь $p$ эсвэл $q$-гийн $n$ зэрэг.", "The number of an end term was taken as it is. It is the $n$-th power of $p$ or $q$."))],
             (f"${n+1}$ гишүүнтэй тул $n = {n}$. $p^{n} = {r[n]}$, $q^{n} = {r[0]}$ ба хоёр дахь гишүүний тэмдгээс $p = {a}$, $q = {b}$.", f"There are ${n+1}$ terms, so $n = {n}$. From $p^{n} = {r[n]}$, $q^{n} = {r[0]}$ and the sign of the second term, $p = {a}$ and $q = {b}$."),
             ("Гишүүний тоо $n$-ийг, эхний ба сүүлийн гишүүн $p$, $q$-г өгнө.", "The number of terms gives $n$, and the first and last terms give $p$ and $q$."),
             [f"Eq(expand(({a}*x+({b}))**{n}).coeff(x, {i}), {r[i]})" for i in range(n + 1)])


@Cc.kind("reverse", 2, [(4, 5), (5, -3), (6, 2)])
def _(n, a):
    c1, c2 = comb(n, 1) * a, comb(n, 2) * a * a
    assert ex(1, a, n)[n - 2] == c2
    t = lambda p, c: table([p, f"$x^{n}$", f"$x^{n-1}$", f"$x^{n-2}$"], [[c, "$1$", f"${c1}$", "?"]])
    return P(f"$(x + a)^{n}$ илэрхийллийн задаргааны эхний гурван гишүүний коэффициентийг хүснэгтэд бичив. «?» тэмдгийн оронд байх тоог олоорой.{t('Зэрэг', 'Коэффициент')}", f"The table lists the coefficients of the first three terms of the expansion of $(x + a)^{n}$. Find the number in place of “?”.{t('Power', 'Coefficient')}",
             m(c2), [(m(a * a), "no-choice"), (m(comb(n, 2) * a), "not-raised", ("$a$-г квадрат зэрэгт дэвшүүлээгүй байна.", "$a$ was not squared.")), (m(a), "halfway", ("Энэ нь $a$.", "That is $a$."))],
             (f"${n}a = {c1}$, $a = {a}$. «?» тэмдгийн оронд ${C(n, 2)} \\cdot a^2 = {comb(n, 2)} \\cdot {a*a} = {c2}$.", f"${n}a = {c1}$, so $a = {a}$. In place of “?” stands ${C(n, 2)} \\cdot a^2 = {comb(n, 2)} \\cdot {a*a} = {c2}$."),
             (f"$x^{n-1}$ агуулсан гишүүнээс эхлээд $a$-г олоорой.", f"Find $a$ first, from the term with $x^{n-1}$."), [f"Eq(expand((x+({a}))**{n}).coeff(x, {n-1}), {c1})", f"Eq(expand((x+({a}))**{n}).coeff(x, {n-2}), {c2})"])


def cube(b):
    """A cube whose edges are cut into x and b; only the visible faces are drawn."""
    s = 6.0
    u = s - {3: 2.0, 4: 2.4, 5: 2.7}[b]
    dx, dy = .42, .34
    more = {"e1": (u, 0), "e2": (u, s), "e3": (u + dx * s, s + dy * s), "f1": (0, u), "f2": (s, u), "f3": (s + dx * s, u + dy * s),
            "g0": (dx * u, s + dy * u), "g1": (s + dx * u, s + dy * u), "g2": (s + dx * u, dy * u),
            "t1": (u / 2, -.55), "t2": ((u + s) / 2, -.55), "t3": (-.45, u / 2), "t4": (-.45, (u + s) / 2),
            "t5": (s + dx * u / 2 + .4, dy * u / 2 - .3), "t6": (s + dx * (u + s) / 2 + .4, dy * (u + s) / 2 - .3)}
    objs = [seg("e1", "e2"), seg("e2", "e3"), seg("f1", "f2"), seg("f2", "f3"), seg("g0", "g1"), seg("g1", "g2")]
    objs += [note(f"t{i}", b if i % 2 == 0 else "x") for i in range(1, 7)]
    f = box_fig(s, s, s, extra=objs, more=more, height=190)
    f["geo"]["objects"] = [o for o in f["geo"]["objects"] if not o.get("dashed")]
    return f


@Cc.kind("figure", 3, [(3, 1), (4, 2), (5, 1)])
def _(b, j):
    n = sum(1 for s in product("xb", repeat=3) if s.count("b") == j)
    c, o = n * b ** j, n * b ** (3 - j)
    f = lambda c, p: f"${po({p: c})}$"
    size = (f"$x$, $x$, ${b}$", f"$x$, $x$ and ${b}$") if j == 1 else (f"$x$, ${b}$, ${b}$", f"$x$, ${b}$ and ${b}$")
    pr = f"3 \\cdot {'x^2' if j == 1 else 'x'} \\cdot {b}{'^2' if j == 2 else ''}"
    return P(f"Кубийн ирмэг бүрийг $x$ ба ${b}$ урттай хоёр хэсэгт хувааж, кубийг зурагт үзүүлснээр $8$ хэсэг болгон огтлов. Ирмэгүүд нь {size[0]} урттай бүх хэсгийн нийт эзлэхүүнийг $x$-ээр илэрхийлээрэй.", f"Each edge of a cube is divided into a part of length $x$ and a part of length ${b}$, and the cube is cut into $8$ pieces as in the figure. Write the total volume of all the pieces with edges {size[1]} in terms of $x$.",
             f(c, 3 - j), [(f(b ** j, 3 - j), "no-choice", ("Энэ нь зөвхөн нэг хэсгийн эзлэхүүн.", "That is the volume of only one such piece.")), (f(2 * b ** j, 3 - j), "no-choice", ("Ийм хэсэг хоёр биш. Гурван чиглэл тус бүрд нэг байна.", "There are more than two such pieces: one for each of the three directions.")),
                           (f(o, j), "swapped", ("Энэ нь нөгөө төрлийн гурван хэсгийн эзлэхүүн.", "That is the volume of the three pieces of the other kind."))],
             (f"Бүтэн эзлэхүүн $(x + {b})^3$. Гурван хаалтын аль нэгээс нь бусдаасаа өөр ирмэгийг авна: $C_3^1 = 3$ хэсэг. ${pr} = {f(c, 3-j)[1:-1]}$.", f"The whole volume is $(x + {b})^3$. One of the three brackets gives the edge that differs from the other two: $C_3^1 = 3$ pieces. ${pr} = {f(c, 3-j)[1:-1]}$."),
             ("Нэг хэсгийн эзлэхүүнийг олоод, ийм хэсэг хэд байгааг тоолоорой.", "Find the volume of one piece and count how many such pieces there are."),
             [f"Eq(expand((x+{b})**3).coeff(x, {3-j}), {c})"], fig=cube(b))


@Cc.kind("explain", 2, [(7, 2), (6, 3), (8, 3)])
def _(n, k):
    v = sum(1 for s in product("ab", repeat=n) if s.count("b") == k)
    assert v == comb(n, k)
    t = lambda p, c: table([p, "$1$", "$2$", "$3$", "…", "$N$"], [[c, "$2$", "$4$", "$8$", "…", f"${2**n}$"]])
    return P(f"$(a+b)^n$ илэрхийллийн бүх хаалтыг нээж, төсөөтэй гишүүдийг эмхэтгээгүй үед хэдэн үржвэр гарахыг хүснэгтэд бичив.{t('$n$', 'Үржвэрийн тоо')}$(a+b)^N$ илэрхийллийн төсөөтэй гишүүдийг эмхэтгэхэд $b^{k}$ агуулсан гишүүний коэффициент хэд болох вэ?", f"The table shows how many products appear when all the brackets of $(a+b)^n$ are opened and like terms are not yet collected.{t('$n$', 'Number of products')}When like terms of $(a+b)^N$ are collected, what is the coefficient of the term with $b^{k}$?",
             m(v), [(m(comb(n + 1, k)), "row-off", (f"${2**n} = 2^{n}$ тул $N = {n}$. Энд нэгээр их авчээ.", f"${2**n} = 2^{n}$, so $N = {n}$. Here it was taken one too large.")), (m(comb(n - 1, k)), "row-off", (f"${2**n} = 2^{n}$ тул $N = {n}$. Энд нэгээр бага авчээ.", f"${2**n} = 2^{n}$, so $N = {n}$. Here it was taken one too small.")),
                    (m(comb(n, k - 1)), "place-off", (f"Энэ нь ${pw('b', k-1)}$ агуулсан гишүүний коэффициент.", f"That is the coefficient of the term with ${pw('b', k-1)}$."))],
             (f"$2^N = {2**n}$, $N = {n}$. ${n}$ хаалтын ${k}$ нь $b$ өгөх боломж ${C(n, k)} = {v}$ байна. Ийм олон ижил үржвэр нийлнэ.", f"$2^N = {2**n}$, so $N = {n}$. There are ${C(n, k)} = {v}$ ways for ${k}$ of the ${n}$ brackets to give $b$. That many equal products are collected."),
             ("Хаалт бүр $a$ эсвэл $b$ өгдөг. Үржвэрийн тооноос $N$-ийг олоорой.", "Every bracket gives $a$ or $b$. Find $N$ from the number of products."),
             [f"Eq(2**{n}, {2**n})", f"Eq(expand((1+x)**{n}).coeff(x, {k}), {v})"])


@Cc.kind("multi-step", 3, [(2, 4, -1), (1, 5, -1), (3, 4, 1)])
def _(b, n, s):
    u, w = ex(1, b, n), ex(1, -b, n)
    r = {p: u[p] + s * w[p] for p in u}
    f = lambda d: f"${po(d)}$"
    sg = "+" if s > 0 else "-"
    e = f"(x + {b})^{n} {sg} (x - {b})^{n}"
    od = ("хоёр дахь, дөрөв дэх", "second and fourth terms") if n == 4 else ("хоёр дахь, дөрөв дэх, зургаа дахь", "second, fourth and sixth terms")
    go = (("Нэмэхэд эсрэг тэмдэгтэй гишүүд устаж, ижил тэмдэгтэй нь", "In the sum the terms with opposite signs cancel and those with the same sign are doubled") if s > 0 else
          ("Хасахад ижил тэмдэгтэй гишүүд устаж, эсрэг тэмдэгтэй нь", "In the difference the terms with the same sign cancel and those with opposite signs are doubled"))
    return P(f"${e}$ илэрхийллийг хялбарчилж, стандарт хэлбэрийн олон гишүүнт болгон бичээрэй.", f"Simplify ${e}$ and write it as a polynomial in standard form.",
             f(r), [(f({p: c // 2 for p, c in r.items()}), "one-copy", ("Үлдэх гишүүд хоёр задаргаанд хоёуланд нь байгаа тул хоёр дахин авна.", "The terms that stay come from both expansions, so each is counted twice.")),
                    (f({p: u[p] - s * w[p] for p in u}), "swapped", ("Устах гишүүдийг үлдээж, үлдэх гишүүдийг нь хасжээ.", "The terms that cancel were kept, and the ones that stay were dropped.")),
                    (f({n: 1 + s, 0: b ** n + s * (-b) ** n}), "ends-only", ("Хаалт нээхэд гарах дундах гишүүдийг орхижээ.", "The middle terms of the two expansions were left out."))],
             (f"Хоёр задаргаа зөвхөн {od[0]} гишүүний тэмдгээр ялгаатай. {go[0]} хоёр дахин авагдана: ${po(r)}$.", f"The two expansions differ only in the signs of the {od[1]}. {go[1]}: ${po(r)}$."),
             ("Хоёр задаргаанд ямар гишүүд ижил тэмдэгтэй, ямар нь эсрэг тэмдэгтэй вэ?", "What terms have the same sign in both expansions, and what terms have opposite signs?"),
             [f"Eq(expand((x+{b})**{n} {sg} (x-{b})**{n}).coeff(x, {i}), {r[i]})" for i in range(n + 1)])


@Cc.kind("explain", 3, [
    ("(a+b)^6(a-b)^6", 7, "((a+b)*(a-b))**6",
     [(49, ("Хоёр задаргааны гишүүний тоог үржүүлжээ. Төсөөтэй гишүүд нийлж, зарим нь устана.", "The numbers of terms were multiplied. Like terms combine, and some cancel.")), (13, ("$12$ зэргийн бүх гишүүн үлддэггүй. Эхлээд $(a+b)(a-b)$ үржвэрийг олоорой.", "Not every term of degree $12$ survives. Work out $(a+b)(a-b)$ first.")), (6, ("Энэ нь зэрэг. Гишүүн нь нэгээр олон.", "That is the exponent. There is one term more."))],
     ("$(a+b)^6(a-b)^6 = (a^2 - b^2)^6$. Зэрэг нь $6$ тул $7$ гишүүнтэй.", "$(a+b)^6(a-b)^6 = (a^2 - b^2)^6$. The exponent is $6$, so there are $7$ terms.")),
    ("(x^2 + 2x + 1)^6", 13, "(x**2+2*x+1)**6",
     [(7, ("Энэ нь хоёр гишүүнтийн зэрэгт тохирно. Хаалтад гурван гишүүн байна.", "That holds for a power of two terms. This bracket has three.")), (18, ("Гишүүний тоог зэргээр үржүүлжээ.", "The number of terms was multiplied by the exponent.")), (12, ("Энэ нь зэрэг. Гишүүн нь нэгээр олон.", "That is the degree. There is one term more."))],
     ("$x^2 + 2x + 1 = (x+1)^2$ тул илэрхийлэл $(x+1)^{12}$. Гишүүний тоо $12 + 1 = 13$.", "$x^2 + 2x + 1 = (x+1)^2$, so the expression is $(x+1)^{12}$. The number of terms is $12 + 1 = 13$.")),
    ("(x+3)^9 + (x-3)^9", 5, "(x+3)**9+(x-3)**9",
     [(10, ("Энэ нь нэг задаргааны гишүүний тоо. Нэмэхэд тал нь устана.", "That is the number of terms in one expansion. Half of them cancel in the sum.")), (20, ("Хоёр задаргаанд $20$ гишүүн байгаа ч ижил зэрэгтэй нь нийлнэ.", "The two expansions have $20$ terms, but equal powers combine.")), (9, ("Энэ нь зэрэг. Ямар зэргүүд үлдэхийг бичээд үзээрэй.", "That is the degree. Write down what powers stay."))],
     ("Тэгш зэрэгтэй гишүүд устаж, $x^9$, $x^7$, $x^5$, $x^3$, $x$ агуулсан $5$ гишүүн үлдэнэ.", "The even powers cancel, and $5$ terms are left, with $x^9$, $x^7$, $x^5$, $x^3$ and $x$."))])
def _(t, v, s, wr, why):
    assert len(sp.expand(s).as_ordered_terms()) == v
    return P(f"${t}$ илэрхийллийн хаалтуудыг нээж, төсөөтэй гишүүдийг эмхэтгэв. Хэдэн гишүүн гарах вэ?", f"The brackets of ${t}$ are opened and like terms are collected. How many terms are there?",
             m(v), [(m(a), "terms", f) for a, f in wr], why, ("Хаалт нээхээсээ өмнө илэрхийллийг хялбар хэлбэрт оруулах, эсвэл ямар зэргүүд үлдэхийг бодох нь тустай.", "Before opening any brackets, find a simpler form or think what powers will stay."),
             [f"Eq(Poly({s}).length(), {v})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Ерөнхий гишүүний хэсгүүд", "The parts of the general term"),
         ("Асуусан хэсгийг л бичнэ. Бүтэн гишүүнийг бодохгүй.", "Write only the part you are asked for. Do not work out the whole term."),
         ("Ерөнхий гишүүнээс $k$, зэрэг, тэмдгийг тус тусад нь зөв тогтоох.", "Read off $k$, the powers and the sign of the general term one at a time."),
         ("$(a+b)^n$ илэрхийллийн ерөнхий гишүүн: $T_{k+1} = C_n^k a^{n-k} b^k$. $a$ нь эхний, $b$ нь тэмдэгтэйгээ хоёр дахь нэмэгдэхүүн.", "The general term of $(a+b)^n$ is $T_{k+1} = C_n^k a^{n-k} b^k$. Here $a$ is the first and $b$ the second part, with its sign."))


@D.kind("stripped-drill", 1, [("x^2 + 5", "x^2", "5", 10, 6, lambda k: 2 * (10 - k), "2(10 - k) = 6"), ("3 + x^2", "3", "x^2", 12, 10, lambda k: 2 * k, "2k = 10"), ("2x^3 - 1", "2x^3", "-1", 7, 15, lambda k: 3 * (7 - k), "3(7 - k) = 15")])
def _(t, a, b, n, p, f, eq):
    k, = [k for k in range(n + 1) if f(k) == p]
    N = str(n) if n < 10 else f"{{{n}}}"
    X = pw("x", p)
    y = lambda s: s.replace("^", "**").replace("2x", "2*x")
    return P(f"$({t})^{N}$ илэрхийллийн задаргааны ерөнхий гишүүнийг $C_{N}^k a^{{{n}-k}} b^k$ гэж бичнэ. Энд $a = {a}$, $b = {b}$. ${X}$ агуулсан гишүүнд $k$ хэд байх вэ?", f"The general term of the expansion of $({t})^{N}$ is $C_{N}^k a^{{{n}-k}} b^k$, where $a = {a}$ and $b = {b}$. What is $k$ in the term with ${X}$?",
             m(k), [(m(n - k), "swapped", (f"Энэ нь $a$-гийн зэрэг ${n} - k$.", f"That is ${n} - k$, the power of $a$.")), (m(k + 1), "term-number", ("Энэ нь гишүүний дугаар. $k$ түүнээс нэгээр бага.", "That is the number of the term. $k$ is one less.")),
                    (m(k - 1), "arith", (f"$k = {k-1}$ үед ${pw('x', f(k-1))}$ агуулсан гишүүн гарна.", f"With $k = {k-1}$ you get the term with ${pw('x', f(k-1))}$."))],
             (f"$x$-ийн зэргийг тэнцүүлнэ: ${eq}$. Иймд $k = {k}$.", f"Compare the powers of $x$: ${eq}$. So $k = {k}$."), ("$x$ хоёр нэмэгдэхүүний алинд байгааг хараад, зэргийг нь $k$-гаар бичээрэй.", "See which of the two parts holds $x$ and write its power in terms of $k$."),
             [f"Eq(degree(({y(a)})**({n}-{k})*({y(b)})**{k}, x), {p})"])


@D.kind("stripped-drill", 2, [("2x - 3", "-3", 11), ("a - b", "-b", 10), ("-2a + b", "-2a", 8)])
def _(t, who, n):
    # the negative part appears k times for k = 0 … n, once each
    v = sum(1 for k in range(n + 1) if k % 2)
    e = sp.expand(sp.sympify(f"({t.replace('2x', '2*x').replace('2a', '2*a')})**{n}"))
    assert sum(1 for c in sp.Poly(e).coeffs() if c < 0) == v
    return P(f"$({t})^{n if n < 10 else '{%d}' % n}$ илэрхийллийн задаргааны хэдэн гишүүн хасах тэмдэгтэй вэ? Гишүүдийг бодох шаардлагагүй.", f"How many terms of the expansion of $({t})^{n if n < 10 else '{%d}' % n}$ have a minus sign? There is no need to work out the terms.",
             m(v), [(m(n + 1), "halfway", ("Энэ нь бүх гишүүний тоо.", "That is the number of all the terms.")), (m(1), "sign", (f"Хасах тэмдэг нэг биш, $({who})$ сондгой зэрэгтэй орсон гишүүн бүрд гарна.", f"The minus appears not in one term but wherever $({who})$ has an odd power.")), (m(n + 1 - v), "swapped", ("Энэ нь нэмэх тэмдэгтэй гишүүний тоо.", "That is the number of terms with a plus sign.")), (m(n), "arith", ("Бараг бүх гишүүн хасах тэмдэгтэй биш. Тэмдэг ээлжилнэ.", "It is not true that nearly every term is negative. The signs alternate."))],
             (f"$({who})$ сондгой зэрэгтэй байхад хасах тэмдэг гарна. $0$-ээс ${n}$ хүртэл ${v}$ сондгой тоо байна.", f"A minus appears when $({who})$ has an odd power. There are ${v}$ odd numbers from $0$ to ${n}$."),
             ("Сөрөг нэмэгдэхүүний ямар зэрэг нь сөрөг байх вэ?", "What powers of the negative part are negative?"), ["Eq(" + "+".join(f"Mod({i}, 2)" for i in range(n + 1)) + f", {v})"])


@D.kind("stripped-drill", 2, [("2x + 3", "2*x+3", 9, 4, 4, 5), ("3x + 2", "3*x+2", 8, 6, 2, 6), ("2x^2 - 3", "2*x**2-3", 7, 6, 3, 4)])
def _(t, s, n, p, e2, e3):
    c = sp.Poly(sp.expand(f"({s})**{n}"), sp.Symbol("x")).coeff_monomial(f"x**{p}")
    assert c == comb(n, e2) * 2 ** e2 * 3 ** e3 and e2 + e3 == n
    f = lambda a, b: f"$({a},\\ {b})$"
    last3 = t[-1] == "3"
    w1, w2 = (f(e2, 1), f(1, e3)) if last3 else (f(1, e3), f(e2, 1))
    first, second = (e2, e3) if last3 else (e3, e2)
    return P(f"$({t})^{n}$ илэрхийллийн задаргаанд $x^{p}$ агуулсан гишүүний коэффициентийг $C_{n}^k \\cdot 2^u \\cdot 3^v$ хэлбэрээр бичнэ. $(u,\\ v)$ хосыг олоорой. Коэффициентийг бодох шаардлагагүй.", f"In the expansion of $({t})^{n}$ the coefficient of the term with $x^{p}$ is written as $C_{n}^k \\cdot 2^u \\cdot 3^v$. Find the pair $(u,\\ v)$. There is no need to work out the coefficient.",
             f(e2, e3), [(w1, "not-raised", ("Хоёр дахь нэмэгдэхүүний тоог зэрэгт дэвшүүлээгүй байна.", "The number in the second part was not raised to its power.")), (w2, "not-raised", ("$x$-ийн өмнөх тоо $x$-тэй хамт зэрэгт дэвшинэ.", "The number in front of $x$ is raised together with $x$.")), (f(n, n), "arith", (f"Хоёр зэргийн нийлбэр ${n}$ байх ёстой.", f"The two exponents must add up to ${n}$."))],
             (f"Энэ гишүүнд эхний нэмэгдэхүүн ${first}$, хоёр дахь нь ${second}$ удаа үржигдэнэ. Иймд $u = {e2}$, $v = {e3}$.", f"In this term the first part is taken ${first}$ times and the second ${second}$ times. So $u = {e2}$ and $v = {e3}$."),
             (f"$x^{p}$ гарахын тулд эхний нэмэгдэхүүнийг хэдэн удаа үржүүлэх вэ?", f"How many times must the first part be taken to give $x^{p}$?"),
             [f"Eq(Poly(({s})**{n}, x).coeff_monomial(x**{p}), binomial({n}, {e2})*2**{e2}*3**{e3})"])


@D.kind("reverse", 3, [(6, 3, 2), (8, 2, 1), (5, 4, 3)])
def _(n, p, q):
    e = [p * (n - k) - q * k for k in range(3)]
    t = lambda a, b: table([a, "$1$", "$2$", "$3$"], [[b, *(f"${v}$" for v in e)]])
    d = p + q
    f = lambda a, b: f"$({a},\\ {b})$"
    return P(f"$\\left(x^p + \\frac{{1}}{{x^q}}\\right)^{n}$ илэрхийллийн задаргааны эхний гурван гишүүн дэх $x$-ийн зэргийг хүснэгтэд бичив. Задаргаа $x^p$-ийн хамгийн их зэргээс эхэлнэ.{t('Гишүүн', 'Зэрэг')}$(p,\\ q)$ хосыг олоорой.", f"The table gives the power of $x$ in each of the first three terms of the expansion of $\\left(x^p + \\frac{{1}}{{x^q}}\\right)^{n}$. The expansion begins with the highest power of $x^p$.{t('Term', 'Power')}Find the pair $(p,\\ q)$.",
             f(p, q), [(f(p, d), "halfway", (f"${d}$ бол зэргийн бууралт. Нэг $x^p$-ийн оронд $\\frac{{1}}{{x^q}}$ орох тул бууралт нь $p + q$.", f"${d}$ is the drop in the power. One $x^p$ is replaced by $\\frac{{1}}{{x^q}}$, so the drop is $p + q$.")),
                       (f(e[0], d), "halfway", (f"Хүснэгтийн эхний зэрэг нь $p$ биш, ${n}p$.", f"The first power in the table is not $p$ but ${n}p$.")), (f(p, -q), "sign", ("Хуваарьт $x^q$ байгаа тул $q$ эерэг.", "The denominator is $x^q$, so $q$ is positive."))],
             (f"${n}p = {e[0]}$, $p = {p}$. Гишүүн бүрд зэрэг $p + q$ хэмжээгээр буурна: $p + q = {d}$, $q = {q}$.", f"${n}p = {e[0]}$, so $p = {p}$. From one term to the next the power drops by $p + q$: $p + q = {d}$, so $q = {q}$."),
             (f"Эхний гишүүн $(x^p)^{n}$. Дараагийнх нь үүнээс юугаараа ялгаатай вэ?", f"The first term is $(x^p)^{n}$. How does the next one differ from it?"),
             [f"Eq(expand((x**{p}+x**(-{q}))**{n}).coeff(x, {v}), binomial({n}, {i}))" for i, v in enumerate(e)])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Нэг гишүүнийг олох", "Finding one term"),
          ("Бүтэн задаргаа бичихгүйгээр зөвхөн хэрэгтэй гишүүнийг бодно.", "Work out only the term you need, not the whole expansion."),
          ("Ерөнхий гишүүнээр коэффициент олох, коэффициентээс үл мэдэгдэх тоог буцааж олох.", "Find a coefficient from the general term, and find an unknown number from a coefficient."),
          ("Ерөнхий гишүүн $T_{k+1} = C_n^k a^{n-k} b^k$. Эхлээд $k$-г олно. Коэффициентэд $C_n^k$, тоонуудын зэрэг, тэмдэг бүгд орно.", "The general term is $T_{k+1} = C_n^k a^{n-k} b^k$. Find $k$ first. The coefficient takes in $C_n^k$, the powers of the numbers and the sign."))


@E_.kind("direct", 1, [(1, -2, 9, 6), (3, 1, 7, 3), (2, -5, 5, 3)])
def _(a, b, n, p):
    k = n - p
    c = ex(a, b, n)[p]
    pr = [str(comb(n, k))] + ([str(a ** p)] if a != 1 else []) + ([f"({b**k})" if b ** k < 0 else str(b ** k)] if b != 1 else [])
    return P(f"$({br(a, b)})^{n}$ илэрхийллийн задаргаанд $x^{p}$ агуулсан гишүүний коэффициентийг олоорой.", f"Find the coefficient of the term with $x^{p}$ in the expansion of $({br(a, b)})^{n}$.",
             m(c), [(m(comb(n, k)), "choice-only"), (m(comb(n, k) * a * b), "not-raised"), (m(a ** p * b ** k), "no-choice")],
             (f"$k = {n} - {p} = {k}$. ${' \\cdot '.join(pr)} = {big(c)}$.",) * 2, (f"$x^{p}$ гарахад хоёр дахь нэмэгдэхүүн хэдэн удаа үржигдэх вэ?", f"How many times is the second part taken when $x^{p}$ appears?"),
             [f"Eq(Poly(({a}*x+({b}))**{n}, x).coeff_monomial(x**{p}), {c})"])


@E_.kind("direct", 2, [
    ("x - 2y", 6, "-160x^3y^3", "(x-2*y)**6", "-160*x**3*y**3", "20 \\cdot x^3 \\cdot (-2y)^3",
     [("20x^3y^3", "choice-only"), ("-40x^3y^3", "not-raised"), ("160x^3y^3", "sign")]),
    ("2a + b", 8, "1120a^4b^4", "(2*a+b)**8", "1120*a**4*b**4", "70 \\cdot (2a)^4 \\cdot b^4",
     [("70a^4b^4", "choice-only"), ("140a^4b^4", "not-raised"), ("448a^3b^5", "place-off")]),
    ("x^2 - 3", 4, "54x^4", "(x**2-3)**4", "54*x**4", "6 \\cdot (x^2)^2 \\cdot (-3)^2",
     [("6x^4", "choice-only"), ("-18x^4", "not-raised"), ("-54x^4", "sign")])])
def _(t, n, v, s, sv, w, wr):
    k = n // 2
    assert sp.sympify(sv) in sp.expand(s).args and len(sp.expand(s).args) == n + 1
    fb = {"sign": ("Сөрөг нэмэгдэхүүнийг зэрэгт дэвшүүлэхэд гарах тэмдгийг дахин шалгаарай.", "Check again the sign you get when the negative part is raised to its power."), "place-off": ("Энэ нь дунд гишүүний дараагийн гишүүн.", "That is the term after the middle one.")}
    return P(f"$({t})^{n}$ илэрхийллийн задаргааны дунд гишүүнийг хялбарчилж бичээрэй.", f"Write the middle term of the expansion of $({t})^{n}$ in its simplest form.",
             f"${v}$", [(f"${x}$", g, *([fb[g]] if g in fb else [])) for x, g in wr],
             (f"${n+1}$ гишүүнтэй тул дунд нь ${k+1}$-р гишүүн, $k = {k}$: ${w} = {v}$.", f"There are ${n+1}$ terms, so the middle one is term number ${k+1}$, with $k = {k}$: ${w} = {v}$."),
             ("Гишүүний тоог олоод, дунд нь $k$ хэд болохыг тогтоогоорой.", "Find the number of terms, and then $k$ for the middle one."),
             [f"Eq(expand(binomial({n}, {k})*{ {6: 'x**3*(-2*y)**3', 8: '(2*a)**4*b**4', 4: '(x**2)**2*(-3)**2'}[n] }), {sv})"])


@E_.kind("reverse", 2, [(2, 1, 3), (1, 2, 3), (2, 3, 2)])
def _(a, b, n):
    r = {k: comb(n, k) * a ** (n - k) * b ** k for k in range(n + 1)}
    f = lambda *t: f"$({ls(t)})$"
    assert [(u, v, w) for w in range(1, 6) for u in range(1, 30) for v in range(1, 30) if [comb(w, k) * u ** (w - k) * v ** k for k in range(w + 1)] == list(r.values())] == [(a, b, n)]
    w3 = f(r[0], b, n) if a > 1 else f(a, r[n], n)
    return P("Баганан диаграммд $(a + bx)^n$ илэрхийллийн задаргааны бүх коэффициентийг $x$-ийн зэрэг бүрээр үзүүлэв. $a$, $b$, $n$ нь натурал тоо. $(a,\\ b,\\ n)$ гурвалыг олоорой.", "The bar graph shows all the coefficients of the expansion of $(a + bx)^n$, one bar for each power of $x$. The numbers $a$, $b$ and $n$ are natural. Find the triple $(a,\\ b,\\ n)$.",
             f(a, b, n), [(f(a, b, n + 1), "row-off", (f"Багана ${n+1}$ байна. Зэрэг $n$ үүнээс нэгээр бага.", f"There are ${n+1}$ bars. The exponent $n$ is one less.")), (w3, "not-rooted", ("Захын баганын өндөр $a$, $b$ биш, $a^n$ ба $b^n$.", "The heights of the end bars are not $a$ and $b$ but $a^n$ and $b^n$.")), (f(1, 1, n), "arith", ("$a = b = 1$ бол баганууд тэгш хэмтэй байх байсан.", "With $a = b = 1$ the bars would be symmetric."))],
             (f"${n+1}$ багана тул $n = {n}$. $a^{n} = {r[0]}$, $b^{n} = {r[n]}$, эндээс $a = {a}$, $b = {b}$. Шалгалт: ${n} \\cdot {pw(str(a), n-1)} \\cdot {b} = {r[1]}$.", f"There are ${n+1}$ bars, so $n = {n}$. $a^{n} = {r[0]}$ and $b^{n} = {r[n]}$ give $a = {a}$ and $b = {b}$. Check: ${n} \\cdot {pw(str(a), n-1)} \\cdot {b} = {r[1]}$."),
             ("Баганын тоо $n$-ийг, хоёр захын багана $a$, $b$-г өгнө.", "The number of bars gives $n$, and the two end bars give $a$ and $b$."),
             [f"Eq(expand(({a}+{b}*x)**{n}).coeff(x, {k}), {v})" for k, v in r.items()], fig=distbars(r, xl=("x-ийн зэрэг", "Power of x"), yl=("Коэффициент", "Coefficient"), step=1))


@E_.kind("reverse", 2, [(1, 6, 2), (3, 4, 3), (2, 3, 5)])
def _(p, n, a):
    k = Q(p * n, p + 1)
    assert k.q == 1
    k = int(k)
    c = comb(n, k)
    v = c * a ** k
    X, l = pw("x", p), "" if p == 1 else p
    return P(f"$a > 0$. $\\left({X} + \\frac{{a}}{{x}}\\right)^{n}$ илэрхийллийн задаргааны сул гишүүн ${v}$. $a$-г олоорой.", f"$a > 0$. The constant term of the expansion of $\\left({X} + \\frac{{a}}{{x}}\\right)^{n}$ is ${v}$. Find $a$.",
             m(a), [(m(a ** k), "halfway", (f"Энэ нь $a^{k}$.", f"That is $a^{k}$.")), (m(c), "halfway", (f"Энэ нь ${C(n, k)}$, $a$ биш.", f"That is ${C(n, k)}$, not $a$.")), (m(-a), "sign", ("Бодлогод $a > 0$ гэж өгсөн.", "The problem says that $a > 0$."))],
             (f"Сул гишүүнд $x$-ийн зэрэг тэг: ${f'{l}({n} - k)' if l else f'{n} - k'} - k = 0$, $k = {k}$. ${C(n, k)} a^{k} = {c}a^{k} = {v}$, $a^{k} = {a**k}$, $a = {a}$.", f"In the constant term the power of $x$ is zero: ${f'{l}({n} - k)' if l else f'{n} - k'} - k = 0$, so $k = {k}$. ${C(n, k)} a^{k} = {c}a^{k} = {v}$, $a^{k} = {a**k}$, $a = {a}$."),
             ("$x$ оролцохгүй байх $k$-г эхэлж олоорой.", "First find the $k$ for which $x$ disappears."), [f"Eq(expand((x**{p}+{a}/x)**{n}).coeff(x, 0), {v})"])


@E_.kind("multi-step", 3, [(8, [1, -2, 1], 4), (9, [3, 0, -1], 4), (10, [1, 1, 1], 3)])
def _(n, q, p):
    x = sp.Symbol("x")
    parts = [(q[i], comb(n, p - i)) for i in range(3) if q[i]]
    v = sum(a * b for a, b in parts)
    assert v == sp.Poly((1 + x) ** n * sum(c * x ** i for i, c in enumerate(q)), x).coeff_monomial(x ** p)
    qt = f"{q[0]}" + "".join(f" {'-' if c < 0 else '+'} {'' if abs(c) == 1 else abs(c)}{'x' if i == 1 else 'x^2'}" for i, c in enumerate(q) if i and c)
    t = lambda a, b: table([a, *(f"${s}$" for s in ("1", "x", "x^2", "x^3", "x^4"))], [[b, *(f"${comb(n, i)}$" for i in range(5))]])
    ab = lambda c: "" if abs(c) == 1 else f"{abs(c)} \\cdot "
    calc = f"{ab(parts[0][0])}{parts[0][1]}" + "".join(f" {'-' if a < 0 else '+'} {ab(a)}{b}" for a, b in parts[1:])
    e = pw("(1+x)", n)
    return P(f"${e}$ илэрхийллийн задаргааны эхний таван гишүүний коэффициентийг хүснэгтэд бичив.{t('Зэрэг', 'Коэффициент')}$({qt}){e}$ илэрхийллийн задаргаанд $x^{p}$ агуулсан гишүүний коэффициентийг олоорой.", f"The table gives the coefficients of the first five terms of the expansion of ${e}$.{t('Power', 'Coefficient')}Find the coefficient of the term with $x^{p}$ in the expansion of $({qt}){e}$.",
             m(v), [(m(parts[0][0] * parts[0][1]), "one-case", ("Эхний хаалтын зөвхөн сул гишүүнийг үржүүлжээ. $x$ агуулсан гишүүд нь бас ийм зэрэг өгнө.", "Only the constant of the first bracket was used. Its terms with $x$ give this power too.")),
                    (m(sum(q) * comb(n, p)), "place-off", (f"Эхний хаалтын бүх гишүүнийг хүснэгтийн $x^{p}$ баганын тоогоор үржүүлжээ. $x$-ээр үржүүлэхэд зэрэг өөрчлөгдөнө.", f"Every term of the first bracket was multiplied by the number under $x^{p}$. Multiplying by $x$ changes the power.")),
                    (m(sum(a * b for a, b in parts[:-1])), "one-case", ("Эхний хаалтын $x^2$ агуулсан гишүүний өгөх хэсгийг орхижээ.", "The part coming from the term with $x^2$ in the first bracket was left out.")),
                    (m(sum(abs(a) * b for a, b in parts)), "sign", ("Эхний хаалтын хасах тэмдгийг алджээ.", "The minus in the first bracket was lost."))],
             (f"Эхний хаалтын гишүүн бүрийг үржвэр нь $x^{p}$ болох гишүүнтэй хослуулна: ${calc} = {v}$.", f"Pair each term of the first bracket with the term that makes $x^{p}$: ${calc} = {v}$."),
             (f"$x^{p}$ ямар хоёр гишүүний үржвэрээс гарч болох вэ? Бүх боломжийг бичээрэй.", f"What pairs of terms can multiply to $x^{p}$? Write down all the ways."),
             [f"Eq(Poly((({q[0]})+({q[1]})*x+({q[2]})*x**2)*(1+x)**{n}, x).coeff_monomial(x**{p}), {v})"])


@E_.kind("reverse", 3, [(8, 2), (15, 3), (9, 1)])
def _(n, k):
    a = Q(n - k, k + 1)
    assert a.q == 1 and comb(n, k) * a ** (n - k) == comb(n, k + 1) * a ** (n - k - 1)
    a = int(a)
    X = lambda k: pw("x", k)
    A1, A2 = pw("a", n - k), pw("a", n - k - 1)
    return P(f"$a \\ne 0$. ${pw('(a + x)', n)}$ илэрхийллийн задаргаанд ${X(k)}$ ба ${X(k+1)}$ агуулсан гишүүдийн коэффициент тэнцүү. $a$-г олоорой.", f"$a \\ne 0$. In the expansion of ${pw('(a + x)', n)}$ the terms with ${X(k)}$ and ${X(k+1)}$ have equal coefficients. Find $a$.",
             m(a), [(m(Q(1, a)), "inverted", ("Харьцааг урвуугаар авчээ.", "The ratio was taken upside down.")), (m(n - k), "arith", (f"${C(n, k+1)}$ нь ${C(n, k)}$ тоог {W(n-k, 'ins')} үржүүлээд {W(k+1, 'dat')} хуваасантай тэнцүү. Хуваахаа мартжээ.", f"${C(n, k+1)}$ is ${C(n, k)}$ multiplied by ${n-k}$ and divided by ${k+1}$. The division was forgotten.")), (m(1), "arith", (f"$a = 1$ үед коэффициентүүд ${comb(n, k)}$ ба ${comb(n, k+1)}$, тэнцүү биш.", f"With $a = 1$ the coefficients are ${comb(n, k)}$ and ${comb(n, k+1)}$, which are not equal."))],
             (f"${C(n, k)} {A1} = {C(n, k+1)} {A2}$. Хоёр талыг ${A2}$ илэрхийлэлд хуваахад ${comb(n, k)}a = {comb(n, k+1)}$, $a = {a}$.", f"${C(n, k)} {A1} = {C(n, k+1)} {A2}$. Dividing both sides by ${A2}$ gives ${comb(n, k)}a = {comb(n, k+1)}$, so $a = {a}$."),
             ("Хоёр коэффициентийг $a$-гийн зэрэгтэй нь бичиж тэнцүүлээд, $a$-гийн ижил зэрэгт хуваагаарай.", "Write both coefficients with their powers of $a$, set them equal, and divide by the common power of $a$."),
             [f"Eq(binomial({n}, {k})*{a}**{n-k}, binomial({n}, {k+1})*{a}**{n-k-1})"])


@E_.kind("multi-step", 3, [(2, 3, 12), (3, 2, 20), (5, 2, 9)])
def _(p, q, n):
    # the k-th term is rational exactly when the 6th power of its root part, p^(3(n-k)) q^(2k), is a perfect 6th power
    ok = [k for k in range(n + 1) if sp.integer_nthroot(p ** (3 * (n - k)) * q ** (2 * k), 6)[1]]
    v = len(ok)
    s2, s3 = [k for k in range(n + 1) if (n - k) % 2 == 0], [k for k in range(n + 1) if k % 3 == 0]
    assert ok == [k for k in s2 if k in s3]
    e = pw(f"(\\sqrt{{{p}}} + \\sqrt[3]{{{q}}})", n)
    return P(f"${e}$ илэрхийллийг биномын теоремоор задлахад гарах гишүүдийн хэд нь рационал тоо вэ?", f"How many of the terms in the binomial expansion of ${e}$ are rational numbers?",
             m(v), [(m(len(s2)), "one-condition", ("Зөвхөн квадрат язгуурыг харгалзжээ. Куб язгуур бас арилах ёстой.", "Only the square root was looked at. The cube root has to disappear too.")), (m(len(s3)), "one-condition", ("Зөвхөн куб язгуурыг харгалзжээ. Квадрат язгуур бас арилах ёстой.", "Only the cube root was looked at. The square root has to disappear too.")), (m(n + 1), "halfway", ("Энэ нь бүх гишүүний тоо.", "That is the number of all the terms."))],
             (f"${n} - k$ тэгш, $k$ нь $3$-т хуваагдах ёстой: $k = {ls(ok)}$. Нийт ${v}$ гишүүн.", f"${n} - k$ must be even and $k$ divisible by $3$: $k = {ls(ok)}$. That is ${v}$ terms."),
             (f"Ерөнхий гишүүнд $(\\sqrt{{{p}}})^{{{n}-k}}$ ба $(\\sqrt[3]{{{q}}})^k$ орно. Хоёулаа язгуургүй болох $k$ ямар байх вэ?", f"The general term contains $(\\sqrt{{{p}}})^{{{n}-k}}$ and $(\\sqrt[3]{{{q}}})^k$. For what $k$ do both lose their roots?"),
             ["Eq(" + "+".join(f"(1 - Mod({n-i}, 2))*(1 - ceiling(Mod({i}, 3)/2))" for i in range(n + 1)) + f", {v})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Торон дээрх хамгийн богино зам", "Shortest routes on a grid"),
          ("Торны шугам нь гудамж. Зөвхөн баруун тийш эсвэл дээш явна.", "The lines of the grid are streets. You go only to the right or up."),
          ("Хамгийн богино замын тоог хэсэглэлээр болон уулзвар бүрд тоо бичих аргаар олох.", "Count shortest routes with combinations and by writing a number at every corner."),
          ("Баруун тийш $m$, дээш $k$ алхам хийх зам $C_{m+k}^k$ байна. Уулзварт хүрэх замын тоо нь зүүн ба доод хөрш уулзварын тооны нийлбэр.", "There are $C_{m+k}^k$ routes of $m$ steps to the right and $k$ steps up. The number of routes to a corner is the sum of the numbers at the corners to its left and below."))


@F_.kind("figure", 1, [(6, 4, (1, 0), (5, 3)), (6, 4, (0, 1), (5, 4)), (7, 3, (1, 1), (7, 3))])
def _(w, h, a, b):
    x, y = b[0] - a[0], b[1] - a[1]
    v = ways(*b, start=a)
    assert v == comb(x + y, y) == sum(1 for _ in routes(x, y))
    return P(f"Зурагт гудамжнуудыг үзүүлэв. {RU[0]} $A$ уулзвараас $B$ уулзвар хүртэл хэдэн өөр зам байх вэ?", f"The figure shows some streets. {RU[1]} How many different routes are there from corner $A$ to corner $B$?",
             m(v), [(m(comb(w + h, h)), "all-routes", ("Энэ нь бүх торны нэг булангаас нөгөө булан хүртэлх замын тоо. $A$, $B$ хоёрын байрлалыг хараарай.", "That is the number of routes across the whole grid. Look where $A$ and $B$ are.")), (m(x * y), "arith", ("Баруун тийш ба дээш алхмын тоог үржүүлжээ. Алхмуудын дарааллыг тоолох хэрэгтэй.", "The numbers of steps were multiplied. It is the orders of the steps that must be counted.")),
                    (m(comb(x, y)), "wrong-n", (f"Энэ нь ${C(x, y)}$. Дээш алхмын байрыг ${x}$ биш, нийт ${x+y}$ алхмын дундаас тогтооно.", f"That is ${C(x, y)}$. The places of the steps up are taken among all ${x+y}$ steps, not among ${x}$.")),
                    (m(comb(x + y + 2, y + 1)), "corner-count", ("Алхмын оронд уулзваруудыг тоолжээ.", "Corners were counted in place of steps."))],
             (f"Баруун тийш ${x}$, дээш ${y}$ алхам. Нийт ${x+y}$ алхмын ${y}$ нь дээш: ${C(x+y, y)} = {v}$.", f"There are ${x}$ steps to the right and ${y}$ up. ${y}$ of the ${x+y}$ steps go up: ${C(x+y, y)} = {v}$."),
             ("$A$-аас $B$ хүртэл баруун тийш хэд, дээш хэд алхахыг зургаас тоолоорой.", "Count in the figure how many steps to the right and how many up lead from $A$ to $B$."), [f"Eq(binomial({x+y}, {y}), {v})"], fig=streets(w, h, marks={"A": a, "B": b}))


@F_.kind("reverse", 2, [7, 8, 10])
def _(n):
    v = ways(n, 2)
    half = (m(v // 2), "arith", ("Замын тоог $2$-т хуваажээ. Замын тоо нүдний тоотой шууд пропорционал биш.", "The number of routes was divided by $2$. It is not proportional to the number of blocks."))
    if v % 2:
        half = (m(v - 2), "arith", ("Замын тооноос дээш явах $2$ нүдийг хасжээ. Зам ба нүд хоёр өөр зүйл.", "The $2$ blocks up were subtracted from the number of routes. Routes and blocks are different things."))
    return P(f"Гудамжнууд ижил квадрат нүдтэй тор үүсгэнэ. $B$ уулзвар $A$ уулзвараас $2$ нүд дээш, хэд хэдэн нүд баруун тийш байрлана. {RU[0]} $A$-аас $B$ хүртэл яг ${v}$ зам байдаг бол $B$ нь $A$-аас хэдэн нүд баруун тийш байрлах вэ?", f"The streets form a grid of equal square blocks. Corner $B$ is $2$ blocks above corner $A$ and some blocks to the right of it. {RU[1]} There are exactly ${v}$ routes from $A$ to $B$. How many blocks to the right of $A$ is $B$?",
             m(n), [(m(n + 2), "halfway", ("Энэ нь бүх алхмын тоо. Дээш явах $2$ алхмыг хасна.", "That is the number of all the steps. Take away the $2$ steps up.")), (m(n + 1), "arith", ("$(n+2)(n+1)$ үржвэрийн бага үржигдэхүүнийг авчээ. Тэр нь $n$ биш, $n + 1$.", "The smaller factor of $(n+2)(n+1)$ was taken. That is $n + 1$ and not $n$.")), half],
             (f"Баруун тийш $n$ алхам бол $C_{{n+2}}^2 = \\frac{{(n+2)(n+1)}}{{2}} = {v}$. $(n+2)(n+1) = {2*v} = {n+2} \\cdot {n+1}$, $n = {n}$.", f"With $n$ steps to the right, $C_{{n+2}}^2 = \\frac{{(n+2)(n+1)}}{{2}} = {v}$. $(n+2)(n+1) = {2*v} = {n+2} \\cdot {n+1}$, so $n = {n}$."),
             ("Баруун тийш алхмыг $n$ гэж тэмдэглэвэл нийт $n + 2$ алхам болно.", "Call the steps to the right $n$. Then there are $n + 2$ steps in all."), [f"Eq(binomial({n}+2, 2), {v})", f"Eq({n+2}*{n+1}, {2*v})"])


def digits(lens):
    pts, objs = {}, []
    for i, l in enumerate(lens):
        for j in range(l):
            pts[f"n{i}_{j}"] = (2 * j - (l - 1), -1.3 * i)
            objs.append(note(f"n{i}_{j}", i + 1))
    return geo_fig(pts, objs, height=32 * len(lens) + 14)


@F_.kind("figure", 2, [(1, 2, 3, 4, 3, 2, 1), (1, 2, 3, 4, 3), (1, 2, 3, 4, 5, 4)])
def _(*lens):
    rows = [[1]]
    for l in lens[1:]:
        o = rows[-1]
        rows.append([(o[j - 1] if j else 0) + (o[j] if j < len(o) else 0) for j in range(l)] if l > len(o) else [o[j] + o[j + 1] for j in range(l)])
    v, z = sum(rows[-1]), len(lens)

    def go(i, x):  # walk through the picture itself, x as drawn
        return 1 if i == z - 1 else sum(go(i + 1, y) for y in (x - 1, x + 1) if abs(y) < lens[i + 1])
    assert go(0, 0) == v
    top = max(lens)
    return P(f"Зурагт дээд талын $1$-ээс эхэлж, доорх мөрийн хамгийн ойр тоо руу зүүн доош эсвэл баруун доош шилжинэ. Ирмэг дээр нэг л чиглэл үлдэж болно. $1$, $2$, …, ${z}$ гэж хэдэн өөр замаар уншиж болох вэ?", f"In the figure start from the $1$ at the top and move to a nearest number in the row below, down to the left or down to the right. At an edge there may be only one way on. Along how many different paths can you read $1$, $2$, …, ${z}$?",
             m(v), [(m(2 ** (z - 1)), "edge-forgotten", ("Алхам бүрд хоёр боломжтой гэж үзжээ. Зураг нарийсах хэсгийн ирмэг дээр нэг боломж л үлдэнэ.", "Two ways were counted at every step. Where the figure gets narrower there is only one way on at the edge.")), (m(2 ** (top - 1)), "halfway", ("Энэ нь хамгийн өргөн мөрөнд хүрэх замын тоо.", "That is the number of paths as far as the widest row.")), (m(sum(lens)), "arith", ("Энэ нь зурагт байгаа тооны ширхэг.", "That is how many numbers there are in the figure."))],
             (f"Тоо бүрд хүрэх замын тоог мөр мөрөөр нь нэмж олно. Хамгийн өргөн мөрөнд ${ls(rows[top-1])}$, сүүлийн мөрөнд ${ls(rows[-1])}$. Нийт ${v}$.", f"Find row by row how many paths reach each number, by adding. In the widest row they are ${ls(rows[top-1])}$ and in the last row ${ls(rows[-1])}$. The total is ${v}$."),
             ("Тоо бүрийн дэргэд түүнд хэдэн замаар хүрэхийг бичээрэй. Паскалийн гурвалжин шиг нэмэгдэнэ.", "Write beside each number how many paths reach it. They add up as in Pascal's triangle."),
             [f"Eq({'+'.join(map(str, rows[-1]))}, {v})", f"Eq({'+'.join(map(str, rows[top-1]))}, 2**{top-1})"], fig=digits(lens))


@F_.kind("figure", 3, [(5, 4, (2, 2), (3, 2)), (4, 4, (2, 1), (2, 2)), (6, 3, (2, 1), (3, 1))])
def _(w, h, p, q):
    v = ways(w, h, holes=(p, q))
    al = ways(w, h)
    assert v == sum(1 for r in routes(w, h) if p not in r and q not in r)
    tp = lambda c: comb(sum(c), c[1]) * comb(w + h - sum(c), h - c[1])
    left = ways(w - 1, h, holes=(p, q))
    both = (m(al - tp(p) - tp(q)), "double-subtract", ("Цэцэрлэгийн оронд байх байсан хоёр уулзварыг хоёуланг нь дайрах замыг хоёр удаа хасжээ.", "Routes through both of the missing corners were taken away twice."))
    if al - tp(p) - tp(q) < 0:  # a pupil would see at once that this cannot be a number of routes
        both = (m(al - tp(p)), "one-case", ("Цэцэрлэгийн оронд байх байсан нэг уулзвараар дайрах замыг л хасжээ. Ийм уулзвар хоёр бий.", "Only the routes through one of the missing corners were taken away. There are two such corners."))
    return P(f"Гудамжнуудын дунд том цэцэрлэг бий, түүн дотуур гудамж байхгүй (зураг). {RU[0]} $A$-аас $B$ хүртэл хэдэн зам байх вэ?", f"There is a large park among the streets, with no streets through it (see the figure). {RU[1]} How many routes are there from $A$ to $B$?",
             m(v), [(m(al), "all-routes", ("Цэцэрлэг байхгүй мэт бүх замыг тоолжээ.", "All routes were counted, as if there were no park.")), both, (m(left), "halfway", ("Энэ нь $B$-ийн зүүн талын уулзварт хүрэх замын тоо. Доод талаас ирэх замыг нэмнэ.", "That is the number of routes to the corner left of $B$. Add those that come from below."))],
             (f"$A$-аас эхлэн уулзвар бүрд түүнд хүрэх замын тоог бичнэ: зүүн ба доод хөршийн тооны нийлбэр. $B$-д ${left} + {v-left} = {v}$ гарна.", f"Starting from $A$, write at every corner the number of routes to it: the sum of the numbers to the left and below. At $B$ this gives ${left} + {v-left} = {v}$."),
             ("Доод ба зүүн захын бүх уулзварт $1$ гэж бичээд, цааш нэмээрэй. Гудамжгүй талаас юу ч нэмэгдэхгүй.", "Write $1$ at every corner of the bottom and left edges and keep adding. Nothing arrives from a side with no street."),
             [f"Eq(binomial({w+h}, {h}) - {tp(p)} - {tp(q)} + binomial({sum(p)}, {p[1]})*binomial({w+h-sum(q)}, {h-q[1]}), {v})"], fig=streets(w, h, holes=(p, q)))


@F_.kind("figure", 3, [(5, 4, (1, 1), (3, 3)), (4, 4, (2, 1), (3, 3)), (6, 3, (2, 1), (4, 2))])
def _(w, h, c, d):
    R = list(routes(w, h))
    c_, d_, cd = (sum(1 for r in R if f(r)) for f in (lambda r: c in r, lambda r: d in r, lambda r: c in r and d in r))
    v = sum(1 for r in R if (c in r) != (d in r))
    assert v == c_ + d_ - 2 * cd
    a1, a2 = comb(sum(c), c[1]), comb(w + h - sum(c), h - c[1])
    b1, b2 = comb(sum(d), d[1]), comb(w + h - sum(d), h - d[1])
    mid = comb(sum(d) - sum(c), d[1] - c[1])
    return P(f"Зурагт $C$ нь дэлгүүр, $D$ нь шуудан. {RU[0]} $A$-аас $B$ хүрэх замуудын хэд нь $C$, $D$ хоёрын яг нэгээр нь дайрах вэ?", f"In the figure $C$ is a shop and $D$ is a post office. {RU[1]} How many of the routes from $A$ to $B$ pass through exactly one of $C$ and $D$?",
             m(v), [(m(c_ + d_), "double-count", ("Хоёуланг нь дайрах замыг хасаагүй, бүр хоёр удаа тоолжээ.", "Routes through both points were not removed. They are even counted twice.")), (m(c_ + d_ - cd), "exactly-one", ("Энэ тоонд хоёуланг нь дайрах зам бас орсон.", "That still includes the routes through both points.")), (m(cd), "swapped", ("Энэ нь хоёуланг нь дайрах замын тоо.", "That is the number of routes through both points."))],
             (f"$C$-ээр ${a1} \\cdot {a2} = {c_}$, $D$-ээр ${b1} \\cdot {b2} = {d_}$, хоёулангаар нь ${a1} \\cdot {mid} \\cdot {b2} = {cd}$. Яг нэгээр нь: ${c_} + {d_} - 2 \\cdot {cd} = {v}$.", f"Through $C$: ${a1} \\cdot {a2} = {c_}$, through $D$: ${b1} \\cdot {b2} = {d_}$, through both: ${a1} \\cdot {mid} \\cdot {b2} = {cd}$. Through exactly one: ${c_} + {d_} - 2 \\cdot {cd} = {v}$."),
             ("$C$-ээр, $D$-ээр, хоёулангаар нь дайрах замыг тус тусад нь тоолоорой.", "Count the routes through $C$, through $D$ and through both separately."),
             [f"Eq({a1}*{a2} + {b1}*{b2} - 2*{a1}*{mid}*{b2}, {v})", f"{v} < binomial({w+h}, {h})"], fig=streets(w, h, marks={"A": (0, 0), "B": (w, h), "C": c, "D": d}))


@F_.kind("figure", 3, [(4, 3), (5, 3), (5, 4)])
def _(w, h):
    turns = lambda r: sum(1 for p, q, s in zip(r, r[1:], r[2:]) if (p[0] == q[0]) != (q[0] == s[0]))
    R = list(routes(w, h))
    v = sum(1 for r in R if turns(r) == 3)
    assert v == 2 * (w - 1) * (h - 1)
    two = sum(1 for r in R if turns(r) == 2)
    one = [(0, 0), (1, 0), (1, 1), (1, 2), *((x, 2) for x in range(2, w + 1)), *((w, y) for y in range(3, h + 1))]
    assert turns(one) == 3 and one in R
    return P(f"{RU[0]} Зурагт $A$-аас $B$ хүртэл яг гурван удаа эргэсэн нэг замыг өнгөөр тэмдэглэв. Яг гурван удаа эргэдэг зам нийт хэд байх вэ?", f"{RU[1]} In the figure one route from $A$ to $B$ with exactly three turns is marked in colour. How many routes with exactly three turns are there in all?",
             m(v), [(m(v // 2), "one-case", ("Зөвхөн нэг чиглэлд эхэлсэн замуудыг тоолжээ. Эхний алхам баруун тийш ч, дээш ч байж болно.", "Only routes with one first direction were counted. The first step may go right or up.")), (m(2 * w * h), "corner-count", ("Хэсэг бүр дор хаяж нэг алхамтай байх ёстойг анзаарсангүй.", "Every straight part must have at least one step. That was overlooked.")), (m(two), "wrong-turns", ("Энэ нь яг хоёр удаа эргэсэн замын тоо.", "That is the number of routes with exactly two turns."))],
             (f"Баруун тийш эхэлсэн зам баруун, дээш, баруун, дээш гэсэн $4$ хэсэгтэй. Баруун тийш ${w}$ алхмыг хоёр хэсэгт ${w-1}$ янзаар, дээш ${h}$ алхмыг ${h-1}$ янзаар хуваана: ${w-1} \\cdot {h-1} = {v//2}$. Дээш эхэлсэн нь мөн ${v//2}$. Нийт ${v}$.", f"A route that starts to the right has $4$ parts: right, up, right, up. The ${w}$ steps to the right are split in two in ${w-1}$ ways and the ${h}$ steps up in ${h-1}$ ways: ${w-1} \\cdot {h-1} = {v//2}$. Starting up gives ${v//2}$ more. In all ${v}$."),
             ("Гурван эргэлттэй зам хэдэн шулуун хэсэгтэй вэ? Тэдгээрийн уртыг хэдэн янзаар авч болох вэ?", "How many straight parts does a route with three turns have? In how many ways can their lengths be taken?"), [f"Eq(2*binomial({w-1}, 1)*binomial({h-1}, 1), {v})"], fig=streets(w, h, path=one))


@F_.kind("figure", 3, [(4, 4), (6, 3), (5, 5)])
def _(w, h):
    holes = [(x, y) for x in range(w + 1) for y in range(h + 1) if y > x]
    v = ways(w, h, holes=holes)
    assert v == sum(1 for r in routes(w, h) if all(y <= x for x, y in r))
    cor = (w + 1) * (h + 1) - len(holes)
    al = comb(w + h, h)
    col = [ways(h, y, holes=holes) for y in range(h + 1)]
    return P(f"Уулын бэл дэх суурингийн гудамжнууд зүүн дээд талдаа шат хэлбэрийн хилээр төгсдөг (зураг). {RU[0]} $A$-аас $B$ хүртэл хэдэн зам байх вэ?", f"The streets of a settlement at the foot of a mountain end in a stepped edge at the upper left (see the figure). {RU[1]} How many routes are there from $A$ to $B$?",
             m(v), [(m(al), "all-routes", ("Энэ нь тэгш өнцөгт бүтэн торны замын тоо. Зүүн дээд талд гудамж байхгүй.", "That is the number for a full rectangular grid. There are no streets at the upper left.")), (m(cor), "corner-count", ("Энэ нь уулзварын тоо.", "That is the number of corners.")), (m(al // 2), "halved", ("Бүтэн торны замын талыг авчээ. Хилээс гадуур гардаг замууд яг тал нь биш.", "Half of the routes of the full grid were taken. The routes that would cross the edge are not exactly half."))],
             (f"Уулзвар бүрд хүрэх замын тоог зүүн ба доод хөршийн тооны нийлбэрээр бичнэ. $A$-аас ${h}$ нүд баруун тийш байрлах босоо гудамжинд доороосоо ${ls(col)}$ гарна. $B$-д ${v}$.", f"Write at every corner the number of routes to it, adding the numbers to the left and below. On the vertical street ${h}$ blocks to the right of $A$ they are ${ls(col)}$ from the bottom up. At $B$ the number is ${v}$."),
             ("Доод гудамжны бүх уулзварт $1$ гэж бичээд, баруун дээш нэмээрэй.", "Write $1$ at every corner of the bottom street and keep adding to the right and up."), [f"Eq(Rational({w-h+1}, {w+1})*binomial({w+h}, {h}), {v})"], fig=streets(w, h, holes=holes, height=190))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олох", "Find the mistake"),
         ("Бодолтын хаана алдаа гарсныг олоод, асуусан зүйлийг бичнэ.", "Find where the working goes wrong and write what is asked."),
         ("Гурвалжин, задаргаа, замын тоололт дахь түгээмэл алдааг илрүүлж засах.", "Spot and correct the usual slips with the triangle, expansions and routes."),
         ("$(a+b)^n$ илэрхийллийн задаргааг шалгах гурван арга: $n + 1$ гишүүнтэй эсэх, зэргүүдийн нийлбэр $n$ эсэх, $C_n^k$ тоонууд тэгш хэмтэй эсэх.", "Three checks for the expansion of $(a+b)^n$: it has $n + 1$ terms, the exponents in each term add up to $n$, and the numbers $C_n^k$ are symmetric."))


@G.kind("find-the-mistake", 1, [(7, 6, 2, 16), (8, 7, 3, 36), (8, 6, 3, 21)])
def _(N, n, k, bad):
    v = comb(n, k)
    return P("Паскалийн гурвалжныг хуулж бичихдээ яг нэг тоог буруу бичжээ (зураг). Түүний оронд байх зөв тоог олоорой.", "Exactly one number was copied wrongly in this Pascal's triangle (see the figure). Find the correct number that should stand in its place.",
             m(v), [(m(bad), "halfway", ("Энэ нь буруу бичсэн тоо. Зөвийг нь дээрх хоёр тоог нэмж олоорой.", "That is the wrong number. Find the right one by adding the two above it.")), (m(2 * bad - v), "arith", ("Засахдаа эсрэг тийш өөрчилжээ. Дээрх хоёр тоог нэмээрэй.", "The correction went the wrong way. Add the two numbers above.")), (m(comb(n, k - 1)), "place-off", ("Энэ нь буруу тооны зүүн талын хөрш, тэр зөв байна.", "That is the left neighbour of the wrong number, and it is correct."))],
             (f"${n}$-р мөрөнд ${bad}$ гэж бичжээ. Гэтэл дээрх хоёр тооны нийлбэр ${comb(n-1, k-1)} + {comb(n-1, k)} = {v}$.", f"Row ${n}$ has ${bad}$, but the two numbers above it add up to ${comb(n-1, k-1)} + {comb(n-1, k)} = {v}$."),
             ("Нэмэх дүрмийг мөр бүр дээр дээрээс нь эхлэн шалгаарай.", "Check the adding rule in every row, starting from the top."), [f"Eq(binomial({n}, {k}), {v})", f"Ne({bad}, {comb(n-1, k-1)} + {comb(n-1, k)})"], fig=pascal(N, hide={(n, k): str(bad)}))


@G.kind("find-the-mistake", 2, [(2, 1, 4), (3, 1, 5), (5, 1, 3)])
def _(a, b, n):
    r = ex(a, b, n)
    w = {p: comb(n, p) * (a if p else 1) for p in r}
    v = sum(1 for p in r if r[p] != w[p])
    assert v == n - 1
    head = [f"${pw('x', q)}$" for q in range(n, 0, -1)] + ["$1$"]
    body = [f"${w[q]}$" for q in range(n, -1, -1)]
    good = ls(r[p] for p in range(n, -1, -1))
    t = lambda p, c: table([p, *head], [[c, *body]]) if n < 5 else table([p, c], [[x, y] for x, y in zip(head, body)])
    return P(f"Сарнай $({br(a, b)})^{n}$ илэрхийллийн задаргааны коэффициентүүдийг хүснэгтэд бичжээ.{t('Зэрэг', 'Коэффициент')}Үүний хэд нь буруу вэ?", f"Sarnai wrote the coefficients of the expansion of $({br(a, b)})^{n}$ in a table.{t('Power', 'Coefficient')}How many of them are wrong?",
             m(v), [(m(1), "one-case", (f"Зөвхөн эхнийх нь биш. $x$ хэддүгээр зэрэгтэй байна, ${a}$ тоо мөн тийм зэрэгт дэвшинэ.", f"Not only the first one. The number ${a}$ is raised to the same power as $x$ in every term.")), (m(n), "arith", (f"$x$ нэгдүгээр зэрэгтэй гишүүнд ${a}$ нэг л удаа үржигдэх тул түүний коэффициент зөв.", f"In the term with $x$ to the first power ${a}$ is taken only once, so its coefficient is right.")), (m(n + 1), "arith", ("Сүүлийн хоёр коэффициент зөв байна.", "The last two coefficients are right."))],
             (f"Зөв коэффициентүүд: ${good}$. Сарнай ${a}$ тоог зэрэгт дэвшүүлээгүй. Сүүлийн хоёроос бусад нь, өөрөөр хэлбэл ${v}$ нь буруу.", f"The correct coefficients are ${good}$. Sarnai did not raise ${a}$ to its powers. All but the last two are wrong, that is ${v}$ of them."),
             (f"$({a}x)^{n}$ хэдтэй тэнцүү вэ? Хүснэгтийн эхний тоотой жишээрэй.", f"What is $({a}x)^{n}$? Compare it with the first number in the table."),
             [f"Eq(expand(({a}*x+{b})**{n}).coeff(x, {p}), {r[p]})" for p in range(n + 1)] + [f"Eq({n} - 1, {v})"])


@G.kind("find-the-mistake", 2, [9, 7, 11])
def _(n):
    k = n // 2
    c = comb(n, k)
    f = lambda c, p, q: f"${c}a^{p}b^{q}$"
    e = pw("(a+b)", n)
    return P(f"Тэмүүлэн «${e}$ илэрхийллийн задаргааны дунд гишүүн нь ${c}a^{k+1}b^{k}$» гэжээ. Гэтэл дунд гишүүн хоёр байдаг. Нөгөөг нь бичээрэй.", f"Temuulen says: “The middle term of the expansion of ${e}$ is ${c}a^{k+1}b^{k}$.” But there are two middle terms. Write the other one.",
             f(c, k, k + 1), [(f(c, k, k), "arith", (f"Гишүүн бүрд зэргүүдийн нийлбэр ${n}$ байх ёстой.", f"The exponents in every term must add up to ${n}$.")), (f(comb(n, k - 1), k + 2, k - 1), "place-off", ("Энэ нь Тэмүүлэний бичсэн гишүүний өмнөх гишүүн.", "That is the term before the one Temuulen wrote.")), (f(comb(n, k + 2), k - 1, k + 2), "place-off", ("Энэ нь хоёр дунд гишүүний дараагийн гишүүн.", "That is the term after the two middle ones."))],
             (f"Задаргаанд ${n+1}$ гишүүн байгаа тул дунд нь ${k+1}$-р ба ${k+2}$-р гишүүн. $k = {k+1}$ үед ${C(n, k+1)} a^{k} b^{k+1} = {c}a^{k}b^{k+1}$.", f"The expansion has ${n+1}$ terms, so terms ${k+1}$ and ${k+2}$ are in the middle. For $k = {k+1}$ we get ${C(n, k+1)} a^{k} b^{k+1} = {c}a^{k}b^{k+1}$."),
             ("Паскалийн гурвалжны энэ мөрөнд хамгийн их тоо хоёр удаа бичигдэнэ.", "In this row of Pascal's triangle the largest number is written twice."), [f"Eq(expand((a+b)**{n}).coeff(a, {k}).coeff(b, {k+1}), {c})"])


@G.kind("find-the-mistake", 3, [
    ("(x - 3)^6", "x^4", ["C_6^k x^{6-k} (-3)^k", "6 - k = 4,\\ k = 2", "C_6^2 = 15", "(-3)^2 = -9", "15 \\cdot (-9) = -135"], 4, "(x-3)**6", 4, 135,
     ("$(-3)^2 = 9$, эерэг тоо. Зөв коэффициент $15 \\cdot 9 = 135$.", "$(-3)^2 = 9$ is positive. The correct coefficient is $15 \\cdot 9 = 135$.")),
    ("(x^2 + 2)^6", "x^4", ["C_6^k (x^2)^{6-k} \\cdot 2^k", "6 - k = 4,\\ k = 2", "C_6^2 = 15", "2^2 = 4", "15 \\cdot 4 = 60"], 2, "(x**2+2)**6", 4, 240,
     ("$x$-ийн зэрэг $2(6-k) = 4$ байх тул $k = 4$. Зөв коэффициент $C_6^4 \\cdot 2^4 = 240$.", "The power of $x$ is $2(6-k) = 4$, so $k = 4$. The correct coefficient is $C_6^4 \\cdot 2^4 = 240$.")),
    ("(3 - x)^5", "x^3", ["C_5^k \\cdot 3^{5-k} (-x)^k", "k = 3", "C_5^3 = 15", "3^2 \\cdot (-1)^3 = -9", "15 \\cdot (-9) = -135"], 3, "(3-x)**5", 3, -90,
     ("$C_5^3 = 10$. Зөв коэффициент $10 \\cdot (-9) = -90$.", "$C_5^3 = 10$. The correct coefficient is $10 \\cdot (-9) = -90$."))])
def _(t, X, L, bad, s, p, v, why):
    tb = lambda a, b: table([a, b], [[f"${i}$", f"${l}$"] for i, l in enumerate(L, 1)])
    early = ("Энэ мөр зөв байна.", "That line is right.")
    late = ("Энэ мөрөнд шинэ алдаа алга. Анхны алдаа түүнээс дээр байна.", "There is no new mistake in that line. The first one is above it.")
    return P(f"Сурагч ${t}$ илэрхийллийн задаргаанд ${X}$ агуулсан гишүүний коэффициентийг ингэж олжээ.{tb('Мөр', 'Бодолт')}Анхны алдаа хэддүгээр мөрөнд гарсан бэ? Мөрийн дугаарыг бичээрэй.", f"A pupil found the coefficient of the term with ${X}$ in the expansion of ${t}$ like this.{tb('Line', 'Working')}In what line is the first mistake? Write the number of the line.",
             m(bad), [(m(i), "wrong-line", early if i < bad else late) for i in ([5, 2, 3] if bad == 4 else [5, bad - 1, bad + 1])], why,
             ("Мөр бүрийг дээрээс нь эхлэн өөрөө бодож тулгаарай.", "Work out every line yourself, starting from the top, and compare."), [f"Eq(Poly({s}, x).coeff_monomial(x**{p}), {v})", f"Ne({v}, {L[-1].split(' = ')[1]})"])


@G.kind("find-the-mistake", 3, [(5, 3, (2, 1), (3, 1)), (4, 4, (1, 2), (1, 3)), (6, 3, (3, 1), (4, 1))])
def _(w, h, c, d):
    v = ways(w, h, closed=[(c, d)])
    al = ways(w, h)
    assert v == sum(1 for r in routes(w, h) if (c, d) not in zip(r, r[1:]))
    # the kit would put both letters into the gap, one on top of the other
    f = streets(w, h, closed=[(c, d)])[0]
    ids = {(p["x"], p["y"]): p["id"] for p in f["geo"]["points"]}
    for q, l in ((c, "C"), (d, "D")):
        f["geo"]["points"].append({"id": "t" + l, "x": q[0] - .27, "y": q[1] + .27})
        f["geo"]["hidePoints"].append("t" + l)
        f["geo"]["objects"] += [circle(ids[q], .07, fill=True), note("t" + l, l)]
    a, fd, fc = ways(*c), comb(w + h - sum(d), h - d[1]), comb(w + h - sum(c), h - c[1])
    return P(f"$C$ ба $D$ уулзварын хоорондох гудамж засвартай тул хаалттай (зураг). {RU[0]} Билгүүн $A$-аас $B$ хүрэх замыг ${al} - {a} \\cdot {fc} = {al-a*fc}$ гэж тоолжээ. Тэр $C$-ээр дайрах бүх замыг хассан нь буруу. Зөв тоог олоорой.", f"The street between corners $C$ and $D$ is closed for repairs (see the figure). {RU[1]} Bilguun counted the routes from $A$ to $B$ as ${al} - {a} \\cdot {fc} = {al-a*fc}$. He took away every route through $C$, which is wrong. Find the correct number.",
             m(v), [(m(a * fd), "halfway", ("Энэ нь хаалттай гудамжаар явах байсан замын тоо. Түүнийг бүх замаас хасна.", "That is the number of routes that would use the closed street. Subtract it from all the routes.")), (m(al), "all-routes"), (m(al - a - fd), "added", ("Хаалттай гудамж хүртэлх ба түүнээс цаашхи хэсгийн тоог үржүүлэхийн оронд нэмжээ.", "The numbers for the parts before and after the closed street were added in place of being multiplied."))],
             (f"Зөвхөн $CD$ гудамжаар явах замыг хасна. $C$ хүртэл ${a}$, $D$-ээс $B$ хүртэл ${fd}$ зам: ${al} - {a} \\cdot {fd} = {v}$.", f"Only the routes along the street $CD$ are lost. There are ${a}$ routes to $C$ and ${fd}$ from $D$ to $B$: ${al} - {a} \\cdot {fd} = {v}$."),
             ("$C$-д хүрсэн хүн өөр гудамжаар цааш явж болох уу?", "Can someone who has reached $C$ go on along another street?"), [f"Eq(binomial({w+h}, {h}) - binomial({sum(c)}, {c[1]})*binomial({w+h-sum(d)}, {h-d[1]}), {v})"],
             fig=(f, f))


S_, N_, A_ = ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"), ("үргэлж", "always")


@G.kind("explain", 3, [
    ("$n$-р мөрийн захын хоёр $1$-ээс бусад бүх тоо $n$-д хуваагдана.", "In row $n$, every number except the $1$ at each end is divisible by $n$.", S_,
     ("$n = 5$ үед $5$, $10$ хоёулаа $5$-д хуваагдана. $n = 4$ үед $6$ тоо $4$-т хуваагдахгүй.", "For $n = 5$ both $5$ and $10$ are divisible by $5$. For $n = 4$ the number $6$ is not divisible by $4$."),
     lambda n: all(comb(n, k) % n == 0 for k in range(1, n)), ["Eq(Mod(binomial(5, 2), 5), 0)", "Ne(Mod(binomial(4, 2), 4), 0)"]),
    ("$n$-р мөрийн тоонуудын өмнө $+$, $-$, $+$, $-$, … тэмдгийг ээлжлэн тавьж нэмбэл $0$ гарна.", "If the signs $+$, $-$, $+$, $-$, … are put in turn before the numbers of row $n$, their sum is $0$.", A_,
     ("Ийм нийлбэр $(1 - 1)^n$ илэрхийллийн задаргаа тул $0^n = 0$.", "This sum is the expansion of $(1 - 1)^n$, so it is $0^n = 0$."),
     lambda n: sum((-1) ** k * comb(n, k) for k in range(n + 1)) == 0, ["Eq(1 - 4 + 6 - 4 + 1, 0)", "Eq(1 - 5 + 10 - 10 + 5 - 1, 0)"]),
    ("$n$-р мөрийн бүх тооны нийлбэр $3$-т хуваагдана.", "The sum of all the numbers in row $n$ is divisible by $3$.", N_,
     ("Нийлбэр нь $2^n$. Түүний цорын ганц анхны хуваагч нь $2$ тул $3$-т хуваагдахгүй.", "The sum is $2^n$. Its only prime factor is $2$, so it is not divisible by $3$."),
     lambda n: sum(comb(n, k) for k in range(n + 1)) % 3 == 0, ["Ne(Mod(2**6, 3), 0)", "Ne(Mod(2**9, 3), 0)"])])
def _(mn, en, ans, why, test, chk):
    got = {test(n) for n in range(2, 40)}
    assert ans == (S_ if len(got) == 2 else A_ if got == {True} else N_)
    fb = {S_: ("Нөхцөл биелдэг мөр ч, биелдэггүй мөр ч бий.", "There are rows where it holds and rows where it does not."), A_: ("Өөр хэд хэдэн мөр дээр шалгаарай. Биелэхгүй мөр олдохгүй.", "Test some other rows. No row breaks the claim."), N_: ("Өөр хэд хэдэн мөр дээр шалгаарай. Биелэх мөр олдохгүй.", "Test some other rows. There is no row where it holds.")}[ans]
    return P(f"$n$ нь $1$-ээс их натурал тоо. Паскалийн гурвалжны тухай дараах дүгнэлт хэр олон удаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй. «{mn}»", f"$n$ is a natural number greater than $1$. How often is this claim about Pascal's triangle true? Write one of the three answers: always, sometimes, never. “{en}”",
             ans, [(o, "example", fb) for o in (S_, A_, N_) if o != ans] + [(("зөвхөн $n = 2$ үед", "only for $n = 2$"), "example", ("$n$-ийн бусад утгад бас шалгаад, өгсөн гурван хариултын нэгийг бичээрэй.", "Test other values of $n$ as well, and give one of the three answers."))], why,
             ("Гурвалжны $2$-оос $6$ хүртэлх мөр дээр шалгаад, дараа нь шалтгааныг нь хайгаарай.", "Test rows $2$ to $6$ of the triangle first, then look for the reason."), chk)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Өгсөн зүйлд ямар зэргийн задаргаа тохирохыг эхлээд олно.", "First find what power and what expansion fit the problem."),
         ("Биномын теоремыг тэгшитгэл, үлдэгдэл, ойролцоо тооцоо, тооллын бодлогод хэрэглэх.", "Use the binomial theorem in equations, remainders, approximations and counting."),
         ("Тоо эсвэл илэрхийллийг $(a+b)^n$ хэлбэрт оруулна. Ихэнх гишүүнийг бодох шаардлагагүй байдаг.", "Write the number or expression as $(a+b)^n$. Most of the terms need no work."))


def dc(v):
    """An exact short decimal."""
    s = f"{float(v):.10f}".rstrip("0").rstrip(".")
    assert Q(s) == v
    return s


@H.kind("modelling", 1, [("1.02", "0.02", 5), ("0.99", "-0.01", 6), ("1.01", "0.01", 8)])
def _(t, d, n):
    d = Q(d)
    T = [comb(n, k) * d ** k for k in range(3)]
    f = lambda v: f"${dc(v)}$"
    v = sum(T)
    assert abs(float(v) - float(Q(t)) ** n) < 1e-3
    s, a = "-" if d < 0 else "+", dc(abs(d))
    pr = f"1 {s} {n} \\cdot {a} + {comb(n, 2)} \\cdot {dc(d*d)}"
    return P(f"${t}^{n}$ тоог $(1 {s} {a})^{n}$ гэж бичээд, задаргааных нь зөвхөн эхний гурван гишүүнийг нэмбэл ойролцоо утга гарна. Энэ ойролцоо утгыг бүх аравтын оронтой нь бичээрэй.", f"Write ${t}^{n}$ as $(1 {s} {a})^{n}$. Adding only the first three terms of the expansion gives an approximation. Write this approximation with all its decimal places.",
             f(v), [(f(T[0] + T[1]), "one-case", ("Энэ нь эхний хоёр гишүүний нийлбэр.", "That is the sum of the first two terms.")), (f(1 + d + d * d), "no-choice", ("Паскалийн гурвалжны тоонуудаар үржүүлээгүй байна.", "The numbers from Pascal's triangle were not multiplied in.")), (f(1 + n * d + comb(n, 2) * d), "not-raised", ("Гурав дахь гишүүнд жижиг тоог квадрат зэрэгт дэвшүүлээгүй байна.", "In the third term the small number was not squared."))],
             (f"${pr} = {dc(v)}$.",) * 2, (f"${C(n, 1)}$ ба ${C(n, 2)}$ хэд вэ? Жижиг тооны квадратыг тусад нь бодоорой.", f"What are ${C(n, 1)}$ and ${C(n, 2)}$? Work out the square of the small number separately."),
             [f"Eq(1 + {n}*Rational({d.p},{d.q}) + binomial({n}, 2)*Rational({d.p},{d.q})**2, Rational({v.p},{v.q}))"])


@H.kind("reverse", 2, [("x^4 + 4x^3 + 6x^2 + 4x = 80", 1, 1, 4, 81), ("x^4 - 8x^3 + 24x^2 - 32x = 65", 1, -2, 4, 81), ("16x^4 - 32x^3 + 24x^2 - 8x = 15", 2, -1, 4, 16)])
def _(t, a, b, n, R):
    x = sp.Symbol("x", real=True)
    L, r0 = t.split(" = ")
    assert po(ex(a, b, n)).rsplit(" ", 2)[0] == L and int(r0) + b ** n == R
    root = int(sp.root(R, n))
    s = sorted([Q(root - b, a), Q(-root - b, a)])
    assert s == sorted(sp.solveset((a * x + b) ** n - R, x, sp.S.Reals))
    one = lambda z: f"x = {'-' if z < 0 else ''}{m(abs(z))[1:-1]}"
    f = lambda *v: "$" + ",\\ ".join(one(z) for z in sorted(v)) + "$"
    e = br(a, b)
    return P(f"${t}$ тэгшитгэлийн бүх бодит шийдийг олоорой.", f"Find all the real solutions of ${t}$.",
             f(*s), [(f(s[1]), "one-of-two"), (f(*(-z for z in s)), "sign", (f"Хаалтад ${e}$ байна. ${b}$ тоог нөгөө тал руу шилжүүлэхэд тэмдэг нь өөрчлөгдөнө.", f"The bracket is ${e}$. The number ${b}$ changes sign when it is moved to the other side.")), (f(Q(root, a), Q(-root, a)), "halfway", (f"Энэ хариунд ${e}$ хаалтын ${b}$ тоо тооцогдоогүй байна.", f"This answer leaves out the number ${b}$ of the bracket ${e}$."))],
             (f"Хоёр талд {W(b**n, 'acc')} нэмбэл $({e})^{n} = {R}$ болно. Эндээс ${e} = \\pm {root}$, {f(*s)}.", f"Adding ${b**n}$ to both sides gives $({e})^{n} = {R}$. So ${e} = \\pm {root}$ and {f(*s)}."),
             (f"Зүүн тал нь $n = {n}$ үеийн задаргаа юм шиг, гэхдээ нэг гишүүн дутуу. Юу дутуу вэ?", f"The left side looks like an expansion with $n = {n}$, but one term is missing. What is it?"), [f"Eq(({a}*Rational({z.p},{z.q})+({b}))**{n} - {b**n}, {r0})" for z in s])


@H.kind("explain", 2, [(12, 2, 4), (10, 3, 3), (15, 2, 6)])
def _(n, d, k):
    c = [comb(d, i) for i in range(d + 1)]
    v = sum(a * comb(n, k + i) for i, a in enumerate(c))
    N, top = n + d, k + d
    assert v == comb(N, top) and [j for j in range(top, 60) if comb(j, top) == v] == [N]
    L = " + ".join(("" if a == 1 else str(a)) + C(n, k + i) for i, a in enumerate(c))
    return P(f"${L} = C_n^{top}$ байх натурал тоо $n$-ийг олоорой. Нийлбэрийг бодож гаргах шаардлагагүй.", f"Find the natural number $n$ for which ${L} = C_n^{top}$. There is no need to work out the sum.",
             m(N), [(m(n), "arith", (f"Хөршүүдийг нэмэхэд ${n}$-р мөрөөс доош бууна.", f"Adding neighbours takes you down from row ${n}$.")), (m(n + 1), "one-case", ("Паскалийн адилтгалыг нэг л удаа хэрэглэжээ. Гарсан тоонуудыг дахин нэмнэ.", "Pascal's identity was used only once. The numbers you get are added again.")), (m(N + 1), "row-off", ("Нэг мөр хэтэрчээ.", "That is one row too far."))],
             (f"Дундах нэмэгдэхүүнийг салгаж, хөршүүдийг хосоор нь нэмнэ: ${C(n, k)} + {C(n, k+1)} = {C(n+1, k+1)}$ гэх мэт. Нэг удаа нэмэх бүрд нэг мөр доошилно. ${d}$ удаа нэмэхэд $n = {n} + {d} = {N}$.", f"Split the middle terms and add neighbours in pairs: ${C(n, k)} + {C(n, k+1)} = {C(n+1, k+1)}$ and so on. Each round moves one row down. After ${d}$ rounds $n = {n} + {d} = {N}$."),
             ("Дундах нэмэгдэхүүнийг салгаад, Паскалийн адилтгалыг хөрш хос бүрд хэрэглээрэй.", "Split the middle terms and use Pascal's identity on every pair of neighbours."), [f"Eq({'+'.join(f'{a}*binomial({n}, {k+i})' for i, a in enumerate(c))}, binomial({N}, {top}))"])


@H.kind("figure", 2, [(5, 4, (2, 1)), (4, 4, (1, 2)), (6, 3, (3, 1))])
def _(w, h, c):
    d = (c[0] + 1, c[1] + 1)
    a, b, to_b = ways(*c), ways(w, h, start=d), ways(w, h, start=c)
    v, al = a * b, ways(w, h)
    f = streets(w, h)[0]
    ids = {(p["x"], p["y"]): p["id"] for p in f["geo"]["points"]}
    f["geo"]["objects"].append(seg(ids[c], ids[d], color="accent"))
    return P("Гудамжнууд ижил квадрат нүдтэй тор үүсгэнэ. Нэг нүдийг диагоналиар нь дайрсан явган зам шинээр нээжээ (зургийн өнгөт хэрчим). Одоо $A$-аас $B$ хүрэх хамгийн богино замын тоо хэд вэ?", "The streets form a grid of equal square blocks. A new footpath cuts diagonally across one block (the coloured segment in the figure). How many shortest routes are there now from $A$ to $B$?",
             m(v), [(m(al), "all-routes", ("Диагоналиар явдаггүй замыг бас тоолжээ. Тэдгээр нь диагоналиар дайрсан замаас урт.", "Routes that do not use the diagonal were counted. They are longer than those that do.")), (m(a + b), "added"), (m(al + v), "one-case", ("Диагоналиар яваагүй замууд урт тул хамгийн богинод орохгүй.", "Routes without the diagonal are longer, so they are not shortest routes.")), (m(a * to_b), "place-off", ("Диагоналийн төгсгөлөөс биш, эхлэлээс нь цааш тоолжээ.", "The second part was counted from the start of the diagonal and not from its end."))],
             (f"Диагональ нь квадратын хоёр талаас богино тул хамгийн богино зам бүр түүгээр явна. Эхлэл хүртэл нь ${a}$, төгсгөлөөс нь $B$ хүртэл ${b}$ зам: ${a} \\cdot {b} = {v}$.", f"The diagonal is shorter than two sides of a block, so every shortest route uses it. There are ${a}$ routes to its start and ${b}$ from its end to $B$: ${a} \\cdot {b} = {v}$."),
             ("Диагоналиар явсан ба яваагүй хоёр замын уртыг жишээрэй.", "Compare the lengths of a route with the diagonal and a route without it."), [f"Eq(binomial({sum(c)}, {c[1]})*binomial({w+h-sum(d)}, {h-d[1]}), {v})", "sqrt(2) < 2"], fig=(f, f))


@H.kind("modelling", 2, [(1, 10, 3), (2, 5, 3), (1, 10, 4)])
def _(M, p, n):
    M *= 10 ** 6
    r = Q(p, 100)
    a = Q(M)
    for _ in range(n):  # year by year
        a += a * r
    b = M * (1 + n * r)
    v = a - b
    T = [M * comb(n, k) * r ** k for k in range(n + 1)]
    assert v == sum(T[2:]) and v.q == 1
    u = lambda v: (f"${big(int(v))}$ төгрөг", f"${big(int(v))}$ tugriks")
    ks = " + ".join(f"{comb(n, k)} \\cdot {dc(r)}^{k}" if k < n else f"{dc(r)}^{k}" for k in range(2, n + 1))
    return P(f"Хоёр банкинд тус бүр ${big(M)}$ төгрөгийг жилийн ${p}\\%$ хүүтэй ${n}$ жил хадгалуулав. Эхний банк жил бүр хүүг хадгаламж дээр нэмж, дараа жил нь нийт мөнгөнөөс хүү бодно. Хоёр дахь банк жил бүр зөвхөн анхны мөнгөнөөс хүү бодно. ${n}$ жилийн дараа эхний банкны мөнгө хэдэн төгрөгөөр илүү байх вэ?", f"${big(M)}$ tugriks are saved at each of two banks for ${n}$ years at ${p}\\%$ a year. The first bank adds the interest to the savings every year and works out the next interest from the whole amount. The second works out the interest every year from the first amount only. After ${n}$ years, by how many tugriks is the amount at the first bank larger?",
             u(v), [(u(T[2]), "one-case", ("Зөвхөн $k = 2$ гишүүнийг авчээ. Дараагийн гишүүд бас зөрүүнд орно.", "Only the term with $k = 2$ was taken. The later terms belong to the difference too.")), (u(a - M), "halfway", ("Энэ нь эхний банкны бүх хүү.", "That is all the interest at the first bank.")), (u(b - M), "halfway", ("Энэ нь хоёр дахь банкны бүх хүү.", "That is all the interest at the second bank."))],
             (f"$x = {dc(r)}$ бол анхны мөнгө эхний банкинд $(1+x)^{n}$ дахин, хоёр дахь банкинд $1 + {n}x$ дахин өснө. Зөрүү нь задаргааны $k \\ge 2$ гишүүд: ${big(M)}({ks}) = {big(int(v))}$ төгрөг.", f"With $x = {dc(r)}$ the first amount is multiplied by $(1+x)^{n}$ and the second by $1 + {n}x$. The difference is the terms of the expansion with $k \\ge 2$: ${big(M)}({ks}) = {big(int(v))}$ tugriks."),
             (f"$(1+x)^{n}$ илэрхийллийн задаргааг $1 + {n}x$ илэрхийлэлтэй жишээрэй. Юу илүү үлдэх вэ?", f"Compare the expansion of $(1+x)^{n}$ with $1 + {n}x$. What is left over?"), [f"Eq({M}*(1+Rational({p},100))**{n} - {M}*(1+{n}*Rational({p},100)), {v})"])


@H.kind("multi-step", 3, [(7, 6, 10), (6, 5, 12), (8, 7, 9)])
def _(a, d, n):
    M = d * d
    v = 1
    for _ in range(n):
        v = v * a % M
    s = 1 + n * d
    assert v == s % M
    e = pw(f"({d} + 1)", n)
    return P(f"${pw(str(a), n)}$ тоог {W(M, 'dat')} хуваахад хэдэн үлдэгдэл гарах вэ?", f"What is the remainder when ${pw(str(a), n)}$ is divided by ${M}$?",
             m(v), [(m(s), "not-reduced", (f"Үлдэгдэл {W(M, 'abl')} бага байх ёстой. Дахин хуваагаарай.", f"A remainder must be less than ${M}$. Divide once more.")), (m(1), "one-case", (f"Энэ нь {W(d, 'dat')} хуваахад гарах үлдэгдэл. ${n} \\cdot {d}$ гишүүн {W(M, 'dat')} хуваагддаггүй.", f"That is the remainder on division by ${d}$. The term ${n} \\cdot {d}$ is not divisible by ${M}$.")), (m(n * d % M), "one-case", ("Сүүлийн гишүүн $1$-ийг мартжээ.", "The last term, $1$, was forgotten."))],
             (f"${a} = {d} + 1$. ${e}$ илэрхийллийн задаргаанд сүүлийн хоёроос бусад гишүүн бүр ${d}^2 = {M}$ тоонд хуваагдана. Сүүлийн хоёрын нийлбэр ${n} \\cdot {d} + 1 = {s}$, ${s} - {s//M*M} = {v}$.", f"${a} = {d} + 1$. In the expansion of ${e}$ every term but the last two is divisible by ${d}^2 = {M}$. The last two add up to ${n} \\cdot {d} + 1 = {s}$, and ${s} - {s//M*M} = {v}$."),
             (f"${a}$ тоог ${d} + 1$ гэж бичээрэй. Задаргааны ямар гишүүд ${d}^2$ тоонд хуваагдах вэ?", f"Write ${a}$ as ${d} + 1$. What terms of the expansion are divisible by ${d}^2$?"), [f"Eq(Mod({a}**{n}, {M}), {v})"])


@H.kind("explain", 3, [(7, 2), (5, 3), (7, -3)])
def _(n, r):
    v = sum(comb(n, k) * r ** k for k in range(n + 1))
    assert v == (1 + r) ** n
    a = abs(r)
    s = "-" if r < 0 else "+"
    L = f"C_{n}^0 {s} {a}C_{n}^1 + {a}^2 C_{n}^2 {s} {a}^3 C_{n}^3 + \\ldots {s if n % 2 else '+'} {a}^{n} C_{n}^{n}"
    plain = (m(2 ** n), "halfway", (f"Энэ нь ${a}$ тооны зэргүүдээр үржүүлээгүй үеийн нийлбэр.", f"That is the plain row sum, without the powers of ${a}$."))
    if v == -2 ** n:  # the same number also comes from a lost minus, and that is the likelier slip
        plain = (m(-v), "sign", (f"$(1 - {a})^{n} = ({1 + r})^{n}$. Сондгой зэрэгт хасах тэмдэг үлдэнэ.", f"$(1 - {a})^{n} = ({1 + r})^{n}$. An odd power keeps the minus sign."))
    return P(f"${L}$ нийлбэрийг олоорой.", f"Find the sum ${L}$.",
             m(v), [plain, (m(r * 2 ** n), "arith", (f"Нэмэгдэхүүн бүрд ${a}$ тооны өөр зэрэг байгаа тул нэг ерөнхий үржигдэхүүнийг хаалтын өмнө гаргаж болохгүй.", f"Every term has a different power of ${a}$, so no single factor can be taken out for all of them.")), (m((1 + r) * n), "arith", ("Зэрэгт дэвшүүлэхийн оронд үржүүлжээ.", "The exponent was used as a factor."))],
             (f"$(a+b)^{n}$ илэрхийллийн задаргаанд $a = 1$, $b = {r}$ гэж авбал яг энэ нийлбэр гарна: $(1 {s} {a})^{n} = {big(v)}$.", f"Put $a = 1$ and $b = {r}$ into the expansion of $(a+b)^{n}$ and you get exactly this sum: $(1 {s} {a})^{n} = {big(v)}$."),
             (f"$(a+b)^{n}$ илэрхийллийн задаргаанд $a$, $b$-гийн оронд ямар тоо тавибал энэ нийлбэр гарах вэ?", f"What numbers must stand for $a$ and $b$ in the expansion of $(a+b)^{n}$ to give this sum?"), ["Eq(" + "+".join(f"({comb(n, k) * r ** k})" for k in range(n + 1)) + f", {v})", f"Eq((1+({r}))**{n}, {v})"])


@H.kind("multi-step", 3, [(2, 2, 1), (3, 2, 1), (3, 2, 2)])
def _(i, j, k):
    n = i + j + k
    v = sum(1 for s in product("abc", repeat=n) if (s.count("a"), s.count("b")) == (i, j))
    f1, f2 = comb(n, i), comb(n - i, j)
    assert v == f1 * f2
    X = pw("a", i) + pw("b", j) + pw("c", k)
    return P(f"$(a + b + c)^{n}$ илэрхийллийн задаргаанд ${X}$ агуулсан гишүүний коэффициентийг олоорой.", f"Find the coefficient of the term with ${X}$ in the expansion of $(a + b + c)^{n}$.",
             m(v), [(m(f1), "halfway", ("Зөвхөн $a$ өгөх хаалтуудыг тоолжээ. Үлдсэн хаалтуудаас $b$ өгөхийг нь бас тоолно.", "Only the brackets that give $a$ were counted. Those that give $b$ must still be picked from the rest.")), (m(f1 * comb(n, j)), "arith", (f"$a$ өгсөн хаалт $b$ бас өгч чадахгүй. Хоёр дахь удаад зөвхөн ${n-i}$ хаалт үлдэнэ.", f"A bracket that gives $a$ cannot give $b$ as well. The second time only ${n-i}$ brackets are left.")), (m(i * j * k), "arith", ("Зэргүүдийг хооронд нь үржүүлжээ.", "The exponents were multiplied."))],
             (f"${n}$ хаалтын ${i}$ нь $a$ өгнө: ${C(n, i)} = {f1}$ янз. Үлдсэн ${n-i}$ хаалтын ${j}$ нь $b$ өгнө: ${C(n-i, j)} = {f2}$ янз. ${f1} \\cdot {f2} = {v}$.", f"${i}$ of the ${n}$ brackets give $a$: ${C(n, i)} = {f1}$ ways. ${j}$ of the other ${n-i}$ give $b$: ${C(n-i, j)} = {f2}$ ways. ${f1} \\cdot {f2} = {v}$."),
             ("Хаалт бүр $a$, $b$, $c$ гурвын нэгийг өгнө. Эхлээд $a$ өгөх хаалтуудыг тогтоогоорой.", "Every bracket gives one of $a$, $b$, $c$. Decide first which of them give $a$."), [f"Eq(expand((a+b+c)**{n}).coeff(a, {i}).coeff(b, {j}).coeff(c, {k}), {v})"])


# ---------------------------------------------------------------- Challenge
Ch = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Биномын теоремын санаа далд байгаа, олон алхамтай бодлогууд.", "Longer problems in which the idea of the binomial theorem is hidden."),
          ("Задаргаа, гурвалжин, замын тоололтыг хослуулан стандарт бус бодлого бодох.", "Combine expansions, the triangle and route counting in unusual problems."),
          ("Нэг зүйлийг хоёр аргаар тоолох, эсвэл тохирох хос илэрхийлэл нэмэх санааг эрээрэй.", "Look for a second way to count the same thing, or for a partner expression to add."))


@Ch.kind("multi-step", 3, [(2, 3, 4), (1, 2, 6), (2, 5, 4)])
def _(a, d, n):
    x, y = sp.expand((a + sp.sqrt(d)) ** n), sp.expand((a - sp.sqrt(d)) ** n)
    s, v = int(sp.expand(x + y)), int(sp.floor(x))
    assert v == s - 1 and 0 < sp.N(y) < 1
    half = s // 2
    rt = f"\\sqrt{{{d}}}"
    big_, small = f"({a} + {rt})^{n}", f"({a} - {rt})^{n}"
    return P(f"${big_}$ тооноос хэтрэхгүй хамгийн их бүхэл тоог олоорой.", f"Find the greatest integer that is not greater than ${big_}$.",
             m(v), [(m(s), "floor-up", (f"${big_} + {small} = {s}$ боловч ${big_}$ өөрөө үүнээс арай бага.", f"${big_} + {small} = {s}$, but ${big_}$ itself is slightly less.")), (m(half), "one-copy", ("Задаргааны язгуургүй гишүүдийг л нэмжээ. Язгууртай гишүүд бас эерэг.", "Only the terms without a root were added. The terms with a root are positive too.")), (m(v - 1), "arith", (f"$0 < {small} < 1$ тул ${s}$ тооноос нэгээс бага зөрнө.", f"Since $0 < {small} < 1$, the number is less than one away from ${s}$."))],
             (f"${big_} + {small}$ нийлбэрт язгууртай гишүүд устаж, $2 \\cdot {half} = {s}$ үлдэнэ. $0 < {small} < 1$ тул ${v} < {big_} < {s}$.", f"In ${big_} + {small}$ the terms with roots cancel and $2 \\cdot {half} = {s}$ is left. Since $0 < {small} < 1$, we have ${v} < {big_} < {s}$."),
             (f"${small}$ хэр том тоо вэ? Түүнийг өгсөн тоон дээр нэмээд үзээрэй.", f"How large is ${small}$? Try adding it to the given number."),
             [f"Eq(floor(({a}+sqrt({d}))**{n}), {v})", f"Eq(expand(({a}+sqrt({d}))**{n} + ({a}-sqrt({d}))**{n}), {s})"])


@Ch.kind("figure", 3, [3, 4, 5])
def _(n):
    at = {}
    for s in product((0, 1), repeat=n):
        at[sum(s)] = at.get(sum(s), 0) + 1  # where one walker is after n steps
    v = sum(at[k] * at[n - k] for k in at)  # the other walker comes from the opposite corner
    assert v == comb(2 * n, n)
    sq = " + ".join(f"{comb(n, k)}^2" for k in range(n + 1))
    return P(f"Ану $A$-аас баруун тийш эсвэл дээш, Бат $B$-ээс зүүн тийш эсвэл доош явна (зураг). Тэд зэрэг гарч, ижил хурдтай алхаад, тус бүр ${n}$ алхам хийхэд нэг уулзвар дээр уулзжээ. Анугийн ба Батын явсан замын хэдэн өөр хос байж болох вэ? Нэг алхам нь нэг уулзвараас дараагийн уулзвар хүртэлх зай.", f"Anu walks from $A$, to the right or up, and Bat from $B$, to the left or down (see the figure). They started together, walked at the same speed, and after ${n}$ steps each they met at a corner. How many different pairs of routes, one for Anu and one for Bat, are possible? One step is the distance from a corner to the next.",
             m(v), [(m(4 ** n), "no-condition", ("Энэ нь хоёр хүний бүх боломжит замын хос. Ихэнхэд нь тэд уулзахгүй.", "That counts all pairs of routes. In most of them the two do not meet.")), (m(2 ** n), "halfway", ("Энэ нь зөвхөн нэг хүний замын тоо.", "That is the number of routes of one person only.")), (m(n + 1), "halfway", ("Энэ нь уулзаж болох уулзварын тоо.", "That is the number of corners where they can meet."))],
             (f"Анугийн замыг Батын урвуу замтай залгавал $A$-аас $B$ хүртэлх бүтэн зам болно. Эсрэгээр нь, бүтэн зам бүрийг дундуур нь хувааж ийм хос гаргана. Иймд ${C(2*n, n)} = {v}$. Шалгалт: ${sq} = {v}$.", f"Anu's route followed by Bat's route backwards makes a full route from $A$ to $B$. The other way round, every full route cut in the middle gives such a pair. So the number is ${C(2*n, n)} = {v}$. Check: ${sq} = {v}$."),
             ("Уулзсан мөчид хоёр замыг нийлүүлээд харвал юу гарах вэ?", "What do the two routes form together at the moment they meet?"), ["Eq(" + "+".join(f"binomial({n}, {i})**2" for i in range(n + 1)) + f", {v})"], fig=streets(n, n))


@Ch.kind("multi-step", 3, [(3, 5, 10), (2, 6, 11), (4, 6, 9)])
def _(p, lo, hi):
    x = sp.Symbol("x")
    v = sum(comb(i, p) for i in range(lo, hi + 1))
    assert v == comb(hi + 1, p + 1) - comb(lo, p + 1) == sp.Poly(sum((1 + x) ** i for i in range(lo, hi + 1)), x).coeff_monomial(x ** p)
    T = lambda n: pw("(1+x)", n)
    c1, c2 = comb(hi + 1, p + 1), comb(lo, p + 1)
    return P(f"${T(lo)} + {T(lo+1)} + \\ldots + {T(hi)}$ нийлбэрийн хаалтуудыг нээж, төсөөтэй гишүүдийг эмхэтгэв. $x^{p}$ агуулсан гишүүний коэффициентийг олоорой.", f"The sum ${T(lo)} + {T(lo+1)} + \\ldots + {T(hi)}$ is expanded and like terms are collected. Find the coefficient of the term with $x^{p}$.",
             m(v), [(m(c1), "one-case", (f"Нийлбэр ${T(p)}$ илэрхийллээс эхэлсэн бол ийм хариу гарах байсан. Энд эхний хэдэн нэмэгдэхүүн байхгүй.", f"That would be right if the sum started at ${T(p)}$. Here the first few terms are not there.")), (m(v - comb(lo, p)), "row-off", (f"${T(lo)}$ илэрхийллийн өгөх хэсгийг бас хасжээ. Тэр нь нийлбэрт байгаа.", f"The part from ${T(lo)}$ was taken away as well, but it is in the sum.")), (m(comb(hi, p)), "one-case", ("Энэ нь зөвхөн сүүлийн нэмэгдэхүүний өгөх хэсэг.", "That comes from the last power only."))],
             (f"Коэффициент нь ${C(lo, p)} + \\ldots + {C(hi, p)}$. Гурвалжны диагоналийн нийлбэрээр ${p}$-р мөрөөс ${hi}$-р мөр хүртэл ${C(hi+1, p+1)} = {c1}$, ${p}$-р мөрөөс ${lo-1}$-р мөр хүртэл ${C(lo, p+1)} = {c2}$. ${c1} - {c2} = {v}$.", f"The coefficient is ${C(lo, p)} + \\ldots + {C(hi, p)}$. Down a diagonal of the triangle, the sum from row ${p}$ to row ${hi}$ is ${C(hi+1, p+1)} = {c1}$ and from row ${p}$ to row ${lo-1}$ it is ${C(lo, p+1)} = {c2}$. ${c1} - {c2} = {v}$."),
             ("Нэмэгдэхүүн бүрийн өгөх коэффициентийг $C_n^k$ хэлбэрээр бичээрэй. Тэд гурвалжны нэг диагональ дээр байрлана.", "Write the coefficient that comes from each power in the form $C_n^k$. They lie on one diagonal of the triangle."), ["Eq(" + "+".join(f"binomial({i}, {p})" for i in range(lo, hi + 1)) + f", {v})"])


@Ch.kind("multi-step", 3, [(5, 4), (4, 5), (6, 3)])
def _(n, q):
    x = sp.Symbol("x")
    js = [j for j in range(q // 2 + 1) if j <= n and q - 2 * j <= n]
    pr = [(comb(n, q - 2 * j), comb(n, j)) for j in js]
    v = sum(a * b for a, b in pr)
    assert v == sum(1 for s in product(range(4), repeat=n) if sum(s) == q) == sp.Poly((1 + x + x ** 2 + x ** 3) ** n, x).coeff_monomial(x ** q)
    calc = " + ".join(f"{a} \\cdot {b}" for a, b in pr)
    return P(f"$(1 + x + x^2 + x^3)^{n}$ илэрхийллийн задаргаанд $x^{q}$ агуулсан гишүүний коэффициентийг олоорой.", f"Find the coefficient of the term with $x^{q}$ in the expansion of $(1 + x + x^2 + x^3)^{n}$.",
             m(v), [(m(comb(3 * n, q)), "wrong-power", ("Хаалтад байгаа олон гишүүнтийг $(1+x)^3$ гэж үзжээ. $(1+x)^3 = 1 + 3x + 3x^2 + x^3$.", "The polynomial in the bracket was taken for $(1+x)^3$. But $(1+x)^3 = 1 + 3x + 3x^2 + x^3$.")), (m(sum(a + b for a, b in pr)), "added", ("Хосолсон коэффициентүүдийг үржүүлэхийн оронд нэмжээ.", "The paired coefficients were added in place of being multiplied.")), (m(max(a * b for a, b in pr)), "one-case", (f"$x^{q}$ гарах боломжуудын зөвхөн нэгийг авчээ.", f"Only one of the ways to make $x^{q}$ was taken."))],
             (f"$1 + x + x^2 + x^3 = (1+x)(1+x^2)$ тул илэрхийлэл $(1+x)^{n}(1+x^2)^{n}$. Эхний зэргээс $x^{{{q}-2j}}$, хоёр дахиас $x^{{2j}}$ авч, бүх $j$-ээр нэмнэ: ${calc} = {v}$.", f"$1 + x + x^2 + x^3 = (1+x)(1+x^2)$, so the expression is $(1+x)^{n}(1+x^2)^{n}$. Take $x^{{{q}-2j}}$ from the first power and $x^{{2j}}$ from the second, and add over all $j$: ${calc} = {v}$."),
             ("Хаалтан доторх олон гишүүнтийг бүлэглэж, хоёр хоёр гишүүнтийн үржвэр болгоорой.", "Group the polynomial in the bracket and factor it into two binomials."), [f"Eq(Poly((1+x+x**2+x**3)**{n}, x).coeff_monomial(x**{q}), {v})"])


PARTS = [A, B, Cc, D, E_, F_, G, H, Ch]
