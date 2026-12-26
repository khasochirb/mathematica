# -*- coding: utf-8 -*-
"""Probability and Statistics · Permutations and arrangements.

Skill: count the ways of arranging all or some different things, things of
which some are alike, people round a table, and rows with a condition
(together, apart, in turn, at the ends, in a fixed order).
What goes wrong: factorials cancelled or added like plain numbers, dividing by
the number of equal letters instead of its factorial, a round table counted as
a row, the inside of a block forgotten, "no two together" read as "not all
together".
Can do it: says what makes two arrangements the same, picks the tool, works
backwards from a count, and proves a small case by listing.
Every key is also found by listing all arrangements (the asserts).
"""
from itertools import permutations, product
from math import factorial as fa, perm, prod

from bank_kit import WHY, P, Part, W, big, box_fig, geo_fig, note, polygon, prism_fig, pyramid_fig, rat, table
from chart_kit import slots, table_round, tree
from sympy import Rational as Q

UNIT, PREFIX = "permutations", "pst-pm"
TITLE = ("Сэлгэмэл ба байрлуулалт", "Permutations & Arrangements")
BLURB = ("Факториал, бүх буюу зарим зүйлийн байрлуулалт, ижил зүйлтэй байрлуулалт, дугуй ширээ, хамт ба тусдаа байх нөхцөл.",
         "Factorials, arranging all or some things, equal things, round tables, and rows where some stand together or apart.")
MASTERY = {
    "skill": ("Ялгаатай ба ижил зүйлсийг эгнээнд болон тойрогт байрлуулах аргын тоог нөхцөлтэй, нөхцөлгүй үед олно.",
              "Count arrangements of different and equal things in a row and round a table, with and without conditions."),
    "mistakes": [
        ("Факториалыг энгийн тоо шиг нэмэх, хураах.", "Adding or cancelling factorials like plain numbers."),
        ("Ижил зүйлсийн тооны факториалд биш, тоонд нь хуваах.", "Dividing by the number of equal things instead of its factorial."),
        ("Дугуй ширээний суултыг эгнээ шиг тоолох.", "Counting a round table as if it were a row."),
        ("Хамт байх хүмүүсийн доторх дарааллыг мартах.", "Forgetting the order inside a group that stays together."),
        ("«Аль ч хоёр нь зэрэгцэхгүй» гэснийг «бүгд хамт байхгүй» гэж ойлгох.", "Reading “no two next to each other” as “not all together”."),
    ],
    "canDo": ("Хоёр байрлуулалтыг юу ижил болгож байгааг хэлж, тохирох аргаа олж, тооноос нь буцааж хүний тоог олж чадна.",
              "Say what makes two arrangements the same, find the right tool, and work back from a count to the number of people."),
}
WHY.update({
    "no-condition": ("Нөхцөлийг тооцоогүй бүх байрлуулалтын тоо байна.", "That is the number of all arrangements, without the condition."),
    "opposite": ("Энэ нь нөхцөл зөрчигдөх байрлуулалтын тоо.", "That is the number of arrangements that break the condition."),
    "all-different": ("Ижил зүйлсийг ялгаатай мэт тоолжээ. Байраа солиход нь харагдах байдал өөрчлөгдөхгүй.", "The equal things were counted as different. Swapping them changes nothing you can see."),
    "as-row": ("Эгнээ шиг тоолжээ. Бүгд нэг суудлаар шилжихэд суулт хэвээр үлдэнэ.", "That counts a row. When everybody moves on by one seat, the seating stays the same."),
    "pupil": ("Энэ нь алдаатай бодолтын хариу.", "That is the answer of the wrong working."),
    "reuse": ("Нэг зүйлийг дахин ашиглахыг зөвшөөрсөн тоо байна.", "That count lets the same thing be used again."),
    "inside": ("Хамт байгаа бүлгийн доторх дарааллыг тооцоогүй байна.", "The order inside the group was not counted."),
    "swap": ("Хоёр хүн байраа солиход өөр байрлуулалт гарна. Үүнийг тооцоогүй байна.", "When the two people swap places it is a new arrangement. This was not counted."),
    "glued": ("Энэ бол хүүхдүүд бүгд зэрэгцэн зогсох тохиолдлын тоо.", "That counts only the rows where all the children stand side by side."),
})


# --- helpers ----------------------------------------------------------------
def N(v):
    return f"${big(v)}$"


def ws(*w):
    """(value, tag[, (mn, en)]) -> wrong options."""
    return [(N(x[0]), *x[1:]) for x in w]


def dn(n, k):
    return " \\cdot ".join(str(n - i) for i in range(k))


def fall(n, k):
    """n(n-1)... with k factors, for a check."""
    return "*".join(str(n - i) for i in range(k))


def rows(n, ok=lambda p: True):
    """How many orders of 0..n-1 pass the test, by listing them."""
    return sum(1 for p in permutations(range(n)) if ok(p))


def rings(n, ok=lambda p: True):
    """The same round a table: person 0 is kept in one place."""
    return sum(1 for q in permutations(range(1, n)) if ok((0, *q)))


def near(p, a, b, ring=False):
    d = abs(p.index(a) - p.index(b))
    return d == 1 or (ring and d == len(p) - 1)


def words(t):
    return set(permutations(t))


def cnt(t):
    """How many of each letter, for the letters met more than once."""
    return [t.count(c) for c in sorted(set(t)) if t.count(c) > 1]


def under(t):
    return " \\cdot ".join(f"{k}!" for k in cnt(t))


def _multi(left, n):
    """All rows of n cards when `left` = {letter: how many}, one by one."""
    if n == 0:
        yield ()
    for c in left:
        if left[c]:
            for w in _multi({**left, c: left[c] - 1}, n - 1):
                yield (c, *w)


def seats(rs, height=150, shade=()):
    """Places drawn as squares, row by row from the top; each row is centred."""
    def draw(k):
        pts, objs = {}, []
        for i, r in enumerate(rs):
            for j, l in enumerate(r):
                x, y = 1.35 * (j - (len(r) - 1) / 2), -1.5 * i
                for c, (u, v) in enumerate(((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))):
                    pts[f"q{i}_{j}_{c}"] = (x + u, y + v)
                objs.append(polygon(*[f"q{i}_{j}_{c}" for c in range(4)], **({"fill": True} if (i, j) in shade else {})))
                t = l[k] if isinstance(l, tuple) else l
                if t:
                    pts[f"n{i}_{j}"] = (x, y)
                    objs.append(note(f"n{i}_{j}", t))
        return geo_fig(pts, objs, height=height)
    return draw(0), draw(1)


def board(n, bad):
    pts, objs = {}, []
    for i in range(n):
        for j in range(n):
            for c, (u, v) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
                pts[f"q{i}{j}{c}"] = (j + u, -i + v)
            objs.append(polygon(*[f"q{i}{j}{c}" for c in range(4)]))
            if (i, j) in bad:
                pts[f"n{i}{j}"] = (j + .5, -i + .5)
                objs.append(note(f"n{i}{j}", "×"))
    f = geo_fig(pts, objs, height=150)
    return f, f


CARDS = ("Зурагт үсэгтэй картуудыг үзүүлэв. Ижил үсэгтэй картууд ялгагдахгүй.", "The figure shows cards with letters. Cards with the same letter look exactly alike.")
AN, BT = ("А", "A"), ("Б", "B")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Факториал", "Factorials"),
         ("Том факториалыг багыг нь гартал задалж хураагаарай.", "Open the larger factorial until the smaller one appears, then cancel."),
         ("Факториалтай илэрхийллийг бодохгүйгээр хялбарчлах, факториалаас тоог нь буцааж олох.", "Simplify expressions with factorials without computing them, and work back from a factorial."),
         ("$n! = n \\cdot (n-1) \\cdot \\ldots \\cdot 2 \\cdot 1$. Иймд $n! = n \\cdot (n-1)!$ ба $0! = 1$.", "$n! = n \\cdot (n-1) \\cdot \\ldots \\cdot 2 \\cdot 1$. So $n! = n \\cdot (n-1)!$ and $0! = 1$."))


@A.kind("direct", 1, [(10, -1), (8, 1), (12, -1)])
def _(n, s):
    o = "+" if s > 0 else "-"
    v = n * (n - 1) + s * (n - 1)
    assert v * fa(n - 2) == fa(n) + s * fa(n - 1)
    ex = f"\\frac{{{n}! {o} {n-1}!}}{{{n-2}!}}"
    return P(f"${ex}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${ex}$.", N(v),
             ws((n + s, "divisor", (f"${n-1}!$-д хуваажээ. Хуваарь нь ${n-2}!$.", f"That divides by ${n-1}!$. The denominator is ${n-2}!$.")),
                (n * (n - 1), "one-term", ("Зөвхөн эхний нэмэгдэхүүнийг тооцжээ.", "Only the first term was used.")),
                (n * (n - 1) + s, "second-term", (f"$\\frac{{{n-1}!}}{{{n-2}!}}$ нь $1$ биш, ${n-1}$.", f"$\\frac{{{n-1}!}}{{{n-2}!}}$ is ${n-1}$, not $1$."))),
             (f"${n}! = {n} \\cdot {n-1} \\cdot {n-2}!$ ба ${n-1}! = {n-1} \\cdot {n-2}!$. Хураавал ${n} \\cdot {n-1} {o} {n-1} = {v}$.", f"${n}! = {n} \\cdot {n-1} \\cdot {n-2}!$ and ${n-1}! = {n-1} \\cdot {n-2}!$. After cancelling, ${n} \\cdot {n-1} {o} {n-1} = {v}$."),
             (f"Хоёр факториалыг хоёуланг нь ${n-2}!$ гартал задлаарай.", f"Open both factorials until ${n-2}!$ appears."), [f"Eq((factorial({n})+({s})*factorial({n-1}))/factorial({n-2}), {v})"])


@A.kind("modelling", 1, [(5, 30), (6, 15), (7, 10)])
def _(n, s):
    v = rows(n) * s // 60
    assert v * 60 == fa(n) * s
    return P(f"Гэрэл зурагчин ${n}$ найзыг эгнээнд боломжит бүх дарааллаар нь зогсоож, дараалал бүрд нэг зураг авна. Нэг дараалалд ${s}$ секунд орно. Бүх зургийг авахад хэдэн минут шаардагдах вэ?", f"A photographer takes one photo of ${n}$ friends in every possible order in a row. One order takes ${s}$ seconds. How many minutes do all the photos take?", N(v),
             ws((fa(n), "count-only", ("Энэ нь дарааллын тоо. Хугацааг асуусан.", "That is the number of orders. The question asks for the time.")), (fa(n) * s, "units", ("Энэ нь секундээр илэрхийлсэн хугацаа.", "That is the time in seconds.")),
                (fa(n - 1) * s // 60, "one-short", (f"${n-1}!$ дараалал гэж тоолжээ. Бүх ${n}$ найз эгнээнд зогсоно.", f"That uses ${n-1}!$ orders. All ${n}$ friends stand in the row.")), (n * n * s // 60, "square", (f"Дарааллын тоо ${n}^2$ биш, ${n}!$.", f"The number of orders is ${n}!$, not ${n}^2$."))),
             (f"${n}! = {fa(n)}$ дараалал бий. ${fa(n)} \\cdot {s} : 60 = {v}$ минут.", f"There are ${n}! = {fa(n)}$ orders. ${fa(n)} \\cdot {s} : 60 = {v}$ minutes."),
             ("Эхлээд хэдэн дараалал байгааг олоорой.", "First find how many orders there are."), [f"Eq(factorial({n})*{s}/60, {v})"])


@A.kind("reverse", 2, [(9, 6), (13, 9), (8, 3)])
def _(a, b):
    v = perm(a, a - b)
    assert [(x, y) for x in range(1, 20) for y in range(1, x) if fa(x) == v * fa(y)] == [(a, b)]
    pr = lambda x, y: f"$({x},\\ {y})$"
    return P(f"${dn(a, a-b)} = \\frac{{a!}}{{b!}}$ бөгөөд $a < 20$. Натурал $a$, $b$ тоог олж, $(a, b)$ хосоор бичээрэй.", f"${dn(a, a-b)} = \\frac{{a!}}{{b!}}$, where $a < 20$. Find the natural numbers $a$ and $b$ and write them as the pair $(a, b)$.",
             pr(a, b), [(pr(a, b + 1), "last-factor", (f"${b+1}!$-д хуваавал ${b+1}$ гэсэн үржигдэхүүн бас хураагдана.", f"Dividing by ${b+1}!$ also cancels the factor ${b+1}$.")), (pr(a, a - b), "count-only", (f"${a-b}$ нь үржигдэхүүний тоо. Хуваарьт хураагдах хэсгийн факториал байна." if a - b != b else "", f"${a-b}$ is the number of factors. The denominator is the factorial of the part that cancels.")), (pr(a, b - 1), "last-factor", (f"${b-1}!$-д хуваавал ${b}$ гэсэн үржигдэхүүн илүү үлдэнэ.", f"Dividing by ${b-1}!$ leaves an extra factor ${b}$."))],
             (f"${a}! = {dn(a, a-b)} \\cdot {b}!$. Иймд $a = {a}$, $b = {b}$.", f"${a}! = {dn(a, a-b)} \\cdot {b}!$. So $a = {a}$ and $b = {b}$."),
             ("Хамгийн том үржигдэхүүн $a$. Хамгийн бага үржигдэхүүнээс доош байгаа тоонууд хураагдсан.", "The largest factor is $a$. The numbers below the smallest factor were cancelled."), [f"Eq(factorial({a})/factorial({b}), {fall(a, a-b)})"])


@A.kind("compare", 2, [
    (("2 \\cdot 4!", "(2 + 3)!", "4! + 3!"), (48, 120, 30), "r < p < q", [("r < q < p", "$2 \\cdot 4!$", "$(2 \\cdot 4)!$"), ("q < r < p", "$(2 + 3)!$", "$2! + 3!$"), ("p < q < r", "$4! + 3!$", "$(4 + 3)!$")]),
    (("(3!)!", "4! - 3!", "3! \\cdot 3!"), (720, 18, 36), "q < r < p", [("q < p < r", "$3! \\cdot 3!$", "$(3 \\cdot 3)!$"), ("p < q < r", "$(3!)!$", "$3!$"), ("p < r < q", None, None)]),
    (("\\frac{6!}{4!}", "(4 - 1)!", "2 \\cdot 3!"), (30, 6, 12), "q < r < p", [("p < q < r", "$\\frac{6!}{4!}$", "$(6 - 4)!$"), ("r < q < p", "$(4 - 1)!$", "$4! - 1$"), ("q < p < r", "$2 \\cdot 3!$", "$(2 \\cdot 3)!$")])])
def _(ex, vals, ans, wrong):
    d = dict(zip("pqr", vals))
    assert " < ".join(sorted("pqr", key=d.get)) == ans
    say = lambda x, y: (f"{x} ба {y} нь ялгаатай. Факториал зөвхөн өөрийн өмнөх тоо буюу хаалтад үйлчилнэ.", f"{x} is not the same as {y}. The sign acts only on the number or the bracket just before it.") if x else ("Ихээс бага руу эрэмбэлжээ. $<$ тэмдгийн зүүн талд бага тоо байна.", "That runs from the largest down. The smaller number stands to the left of $<$.")
    return P(f"$p = {ex[0]}$, $q = {ex[1]}$, $r = {ex[2]}$. Гурван тоог багаас нь эхлэн $<$ тэмдгээр холбож, $p$, $q$, $r$ үсгээр бичээрэй.", f"$p = {ex[0]}$, $q = {ex[1]}$, $r = {ex[2]}$. Write the letters $p$, $q$, $r$ from the smallest number to the largest, with the sign $<$ between them.",
             f"${ans}$", [(f"${w}$", "factorial-scope", say(x, y)) for w, x, y in wrong],
             (f"$p = {vals[0]}$, $q = {vals[1]}$, $r = {vals[2]}$. Иймд ${ans}$.", f"$p = {vals[0]}$, $q = {vals[1]}$ and $r = {vals[2]}$, so ${ans}$."),
             ("Хаалт байвал доторх үйлдлийг эхэлж хийнэ.", "If there are brackets, do what is inside them first."),
             [f"Eq({s}, {v})" for s, v in zip({"r < p < q": ("2*factorial(4)", "factorial(5)", "factorial(4)+factorial(3)")}.get(ans) or (("factorial(6)", "factorial(4)-factorial(3)", "factorial(3)**2") if vals[0] == 720 else ("factorial(6)/factorial(4)", "factorial(3)", "2*factorial(3)")), vals)])


@A.kind("figure", 2, [(5,), (6,), (7,)])
def _(n):
    a, b, c = fa(n - 1), fa(n), fa(n + 1)
    t = table(["$a!$", "$b!$", "$c!$"], [[N(a), "?", N(c)]])
    return P(f"$a < b < c$ нь дараалсан гурван натурал тоо. Хүснэгтээс $b!$-ын утгыг олоорой.{t}", f"$a < b < c$ are three consecutive natural numbers. Find the value of $b!$ from the table.{t}", N(b),
             ws(((a + c) // 2, "mean", ("Арифметик дундаж авчээ. Факториалууд тэнцүү зайтай өсдөггүй.", "That is the average. Factorials do not grow by equal steps.")), (c // a, "ratio", ("Энэ нь захын хоёр тооны ногдвор.", "That is the quotient of the two outer numbers.")), (n, "not-factorial", ("Энэ нь $b$ тоо өөрөө. Факториалыг нь асуусан.", "That is the number $b$ itself. Its factorial is asked for."))),
             (f"${big(c)} : {a} = {c//a} = {n} \\cdot {n+1}$. Иймд дундах нь ${n}! = {a} \\cdot {n} = {b}$.", f"${big(c)} : {a} = {c//a} = {n} \\cdot {n+1}$. So the middle one is ${n}! = {a} \\cdot {n} = {b}$."),
             ("Захын хоёр тооны ногдвор нь дараалсан хоёр тооны үржвэр.", "The quotient of the outer numbers is a product of two consecutive numbers."), [f"Eq({a}*{n}, {b})", f"Eq({b}*{n+1}, {c})"])


@A.kind("reverse", 3, [(4,), (5,), (6,)])
def _(n):
    d = fa(n + 1) - fa(n)
    assert [k for k in range(1, 12) if fa(k + 1) - fa(k) == d] == [n]
    chk = lambda k: (f"${k}$ номтой байсан бол өсөлт ${k+1}! - {k}! = {big(fa(k+1)-fa(k))}$ болно.", f"With ${k}$ books the increase would be ${k+1}! - {k}! = {big(fa(k+1)-fa(k))}$.")
    return P(f"Тавиурт хэдэн ялгаатай ном эгнүүлж тавьжээ. Дахин нэг өөр ном нэмэхэд номуудыг эгнүүлэх аргын тоо ${big(d)}$-{W(d, 'ins').rsplit('-', 1)[1]} нэмэгдэв. Анх хэдэн ном байсан бэ?", f"Some different books stand in a row on a shelf. When one more different book is added, the number of ways to arrange the books goes up by ${big(d)}$. How many books were there at first?", N(n),
             ws((n + 1, "after", ("Энэ нь ном нэмсний дараах тоо.", "That is the number of books after one was added.")), (n - 1, "test-it", chk(n - 1)), (n + 2, "test-it", chk(n + 2))),
             (f"Анх $n$ ном байсан гэвэл $(n+1)! - n! = n! \\cdot (n + 1 - 1) = n \\cdot n!$. ${n} \\cdot {n}! = {big(d)}$ тул $n = {n}$.", f"If there were $n$ books, then $(n+1)! - n! = n! \\cdot (n + 1 - 1) = n \\cdot n!$. Since ${n} \\cdot {n}! = {big(d)}$, $n = {n}$."),
             ("$(n+1)! - n!$ ялгаварт $n!$-ыг хаалтын гадна гаргаарай.", "Take $n!$ out as a common factor in $(n+1)! - n!$."), [f"Eq(factorial({n+1})-factorial({n}), {d})"])


@A.kind("multi-step", 3, [(16,), (23,), (27,)])
def _(n):
    z = len(str(fa(n))) - len(str(fa(n)).rstrip("0"))
    twos = sum(n // 2 ** i for i in range(1, 6))
    m5 = n // 5
    extra = z - m5
    return P(f"${n}!$ тоог бүтнээр нь бичвэл төгсгөлдөө дараалсан хэдэн тэгтэй байх вэ?", f"If ${n}!$ is written out in full, how many zeros in a row does it end with?", N(z),
             ws((n // 10, "tens-only", ("Зөвхөн $10$-т хуваагддаг тоонуудыг тооцжээ. $2 \\cdot 5$ ч тэг өгнө.", "Only the multiples of $10$ were counted. $2 \\cdot 5$ gives a zero too.")), (twos, "twos", ("Энэ нь $2$ гэсэн үржигдэхүүний тоо. $5$ нь түүнээс цөөн тул тэгийн тоог $5$ шийднэ.", "That is the number of factors $2$. There are fewer factors $5$, and they decide.")),
                (m5 if extra else m5 + 1, "fives", ("$25$-д $5$ хоёр удаа орсныг нэг удаа тоолжээ.", "The number $25$ holds two factors $5$; only one was counted.") if extra else (f"${n} : 5$ ногдворыг дээш нь тоймложээ. ${n}$ хүртэл $5$-д хуваагддаг ${m5}$ тоо бий.", f"The quotient ${n} : 5$ was rounded up. There are only ${m5}$ multiples of $5$ up to ${n}$."))),
             (f"Тэг бүр $2 \\cdot 5$-аас гарна, $2$ хангалттай олон. $5$-д хуваагддаг ${m5}$ тоо байна." + (" $25$-д $5$ хоёр удаа орно." if extra else "") + f" Нийт ${z}$ тэг.", f"Each zero comes from $2 \\cdot 5$, and there are plenty of factors $2$. There are ${m5}$ multiples of $5$." + (" $25$ holds two factors $5$." if extra else "") + f" That makes ${z}$ zeros."),
             ("Үржвэрт $5$ гэсэн үржигдэхүүн хэдэн удаа орохыг тоолоорой.", "Count how many times the factor $5$ appears in the product."), [f"Eq(Mod(factorial({n}), 10**{z}), 0)", f"Ne(Mod(factorial({n}), 10**{z+1}), 0)"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Заримыг нь байрлуулах", "Arranging some of them"),
         ("Байр бүрийг хэдэн янзаар дүүргэж болохыг дарааллаар нь бичээд үржүүлээрэй.", "Write how many choices each place has, in order, and multiply."),
         ("Ялгаатай зүйлсийн заримыг дарааллаар нь байрлуулах аргыг нөхцөлтэй ба нөхцөлгүй үед тоолох.", "Count the ways to arrange some of several different things, with and without a condition."),
         ("$n$ зүйлээс $r$-ийг дарааллаар нь байрлуулах аргын тоо: $A_n^r = \\frac{n!}{(n-r)!}$ (сэлгэмэл). Энэ нь $n$-ээс эхэлж нэгээр буурсан $r$ тооны үржвэр.", "The number of ways to place $r$ of $n$ things in order is $A_n^r = \\frac{n!}{(n-r)!}$, also written $P(n, r)$. It is a product of $r$ numbers going down by one from $n$."))


@B.kind("figure", 1, [(3, 1, 8), (3, 1, 11), (4, 2, 5)])
def _(k, i, v):
    n = v + i
    a = perm(n, k)
    assert a == sum(1 for _ in permutations(range(n), k))
    lab = [""] * k
    lab[i] = str(v)
    return P(f"Гүйлтийн тэмцээний эхний ${k}$ байр тус бүрийг хэдэн хүн эзэлж болохыг зургийн нүднүүдэд зүүнээс баруун тийш дарааллаар нь бичжээ. Нэг тоо л үлдэж, бусад нь арилсан байна. Эхний ${k}$ байр хэдэн янзаар эзлэгдэж болох вэ? Тэнцэж ирсэн хүн байхгүй.", f"The boxes in the figure, from left to right, held the number of runners who could still take first place, then second, and so on, for the first ${k}$ places of a race. Only one number is left. In how many ways can the first ${k}$ places be taken? There are no ties.", N(a),
             ws((v ** k, "reuse", ("Байр бүрд ижил тооны хүн үлдэнэ гэж тооцжээ.", "That keeps the same number of runners for every place.")), (perm(v, k), "start", (f"Эхний нүдэнд ${v}$ байсан гэж үзжээ. ${v}$ бол ${i+1}$ дахь тоо.", f"That puts ${v}$ into the first box. It is number ${i+1}$ in the row.")), (sum(n - j for j in range(k)), "added", ("Нүдэн дэх тоонуудыг нэмжээ. Байр бүрийн сонголтыг үржүүлнэ.", "The numbers in the boxes were added. The choices for the places are multiplied."))),
             (f"Нүднүүдэд ${', '.join(str(n-j) for j in range(k))}$ байсан. ${dn(n, k)} = {a}$.", f"The boxes held ${', '.join(str(n-j) for j in range(k))}$. ${dn(n, k)} = {a}$."),
             ("Нэг байр эзлэгдэх бүрд сонголт нэгээр цөөрнө.", "Each place that is taken leaves one choice fewer."), [f"Eq({fall(n, k)}, {a})"], fig=slots(lab))


@B.kind("figure", 2, [("_x__x__x", 3), ("x__x___x_", 4), ("__x___x_x_", 3)])
def _(row, k):
    e, n = row.count("_"), len(row)
    v = sum(1 for _ in permutations(range(e), k))
    return P(f"Зурагт кино театрын нэг эгнээний суудлуудыг үзүүлэв. × тэмдэгтэй суудалд хүн суусан. ${k}$ найз энэ эгнээний сул суудлуудад хэдэн янзаар сууж болох вэ? Зэрэгцэж суух албагүй.", f"The figure shows one row of seats in a cinema. The seats marked × are taken. In how many ways can ${k}$ friends sit down in the free seats of this row? They need not sit side by side.", N(v),
             ws((perm(n, k), "taken-seats", ("Хүнтэй суудлыг бас тооцжээ.", "The taken seats were counted too.")), (fa(k), "chosen-seats", (f"Найзууд сууж болох суудлууд ${k}$-аас олон. Аль суудал сул үлдэх нь ч ялгаатай." if k == 3 else f"Найзууд сууж болох суудлууд ${k}$-өөс олон. Аль суудал сул үлдэх нь ч ялгаатай.", f"There are more than ${k}$ free seats, and it matters which seats stay empty.")), (e ** k, "reuse", ("Нэг суудалд хоёр хүн сууж болно гэж тооцжээ.", "That lets two people share one seat."))),
             (f"${e}$ сул суудал бий. Найзууд ээлжлэн сууна: ${dn(e, k)} = {v}$.", f"There are ${e}$ free seats. The friends sit down one after another: ${dn(e, k)} = {v}$."),
             ("Эхний найзад хэдэн сул суудал байна вэ? Дараагийнх нь?", "How many free seats does the first friend have? And the next one?"), [f"Eq({fall(e, k)}, {v})"], fig=slots(["×" if c == "x" else "" for c in row]))


@B.kind("direct", 2, [(9, 3), (12, 4), (7, 5)])
def _(n, r):
    ex = f"\\frac{{A_{{{n}}}^{{{r}}}}}{{A_{{{n-1}}}^{{{r-1}}}}}"
    assert perm(n, r) == n * perm(n - 1, r - 1)
    return P(f"$A_n^r$ нь ялгаатай $n$ зүйлээс $r$ зүйлийг эгнээнд байрлуулах аргын тоо. ${ex}$ ногдворыг олоорой.", f"$A_n^r$ is the number of ways to arrange $r$ of $n$ different things in a row. Find the quotient ${ex}$.", N(n),
             ws((n - r + 1, "wrong-cancel", (f"Хамгийн бага үржигдэхүүн ${n-r+1}$ хоёр үржвэрт хоёуланд нь байгаа тул хураагдана.", f"The smallest factor ${n-r+1}$ is in both products, so it cancels.")), (n * (n - 1), "wrong-cancel", (f"${n-1}$ хуваарьт бас байгаа тул хураагдана.", f"${n-1}$ is in the denominator too, so it cancels.")), (n - 1, "wrong-cancel", (f"${n-1}$ хураагдаж, ${n}$ үлдэнэ.", f"${n-1}$ cancels and ${n}$ is left."))),
             (f"$\\frac{{{dn(n, r)}}}{{{dn(n-1, r-1)}}} = {n}$. Эхний байранд ${n}$ сонголт, үлдсэнд нь $A_{{{n-1}}}^{{{r-1}}}$ арга бий.", f"$\\frac{{{dn(n, r)}}}{{{dn(n-1, r-1)}}} = {n}$. The first place has ${n}$ choices and the rest can be filled in $A_{{{n-1}}}^{{{r-1}}}$ ways."),
             ("Хоёр үржвэрийг дэлгэж бичээд хураагаарай.", "Write both products out and cancel."), [f"Eq(({fall(n, r)})/({fall(n-1, r-1)}), {n})"])


@B.kind("multi-step", 3, [(5, 3), (4, 4), (6, 3)])
def _(n, m):
    parts = [perm(n, k) for k in range(1, m + 1)]
    v = sum(parts)
    assert v == sum(1 for k in range(1, m + 1) for _ in permutations(range(n), k))
    nomo = sum(p // fa(k) for k, p in enumerate(parts, 1))
    return P(f"Дохио өгөхөөр нэг шонд тугнуудыг дээрээс доош мандуулна. ${n}$ өөр өнгийн туг тус бүр нэг ширхэг бий. Нэг дохионд $1$-ээс ${m}$ хүртэл туг хэрэглэх бөгөөд өнгө, дараалал нь дохиог ялгана. Нийт хэдэн өөр дохио өгч болох вэ?", f"A signal is made by hanging flags one below another on one pole. There are ${n}$ flags, all of different colours. A signal uses from $1$ to ${m}$ flags, and the colours and their order make the signal. How many different signals are there?", N(v),
             ws((parts[-1], "one-case", (f"Зөвхөн ${m}$ тугтай дохиог тоолжээ.", f"Only the signals with ${m}$ flags were counted.")), (nomo, "order-ignored", ("Тугнуудын дарааллыг тооцоогүй байна.", "The order of the flags was ignored.")), (sum(n ** k for k in range(1, m + 1)), "reuse")),
             (f"Тугны тоогоор ангилъя: ${' + '.join(map(str, parts))} = {v}$.", f"Split by the number of flags: ${' + '.join(map(str, parts))} = {v}$."),
             ("Нэг, хоёр, гэх мэт тугтай дохиог тус тусад нь тоолоорой.", "Count the signals with one flag, with two flags and so on separately."), [f"Eq({'+'.join(fall(n, k) for k in range(1, m + 1))}, {v})"])


@B.kind("figure", 3, [(7, 4, (1,)), (7, 4, (1, 2)), (6, 4, (1, 4))])
def _(n, k, bad):
    v = sum(1 for p in permutations(range(n), k) if all(p[b - 1] for b in bad))
    al, one = perm(n, k), perm(n - 1, k - 1)
    assert v == al - len(bad) * one
    T = lambda h, r, no, ok: table([h, *(f"${i}$" for i in range(1, k + 1))], [[r, *(no if i in bad else ok for i in range(1, k + 1))]])
    return P(f"Өдөрт ${k}$ хичээл ордог, бүгд өөр байна. ${n}$ хичээлээс хуваарь зохионо, биеийн тамир тэдгээрийн нэг. Биеийн тамир хэд дэх цагт орж болохыг хүснэгтэд үзүүлэв. Тухайн өдөр биеийн тамир огт орохгүй байж ч болно. Хэдэн өөр хуваарь зохиож болох вэ?{T('Цаг', 'Биеийн тамир', 'болохгүй', 'болно')}", f"A school day has ${k}$ lessons, all in different subjects. The timetable is made from ${n}$ subjects, and PE is one of them. The table shows in which lessons PE is allowed. There may also be no PE on that day. How many different timetables can be made?{T('Lesson', 'PE', 'no', 'yes')}", N(v),
             ws((al, "no-condition"), (len(bad) * one, "opposite"), (perm(n - 1, k), "one-case", ("Зөвхөн биеийн тамиргүй хуваарийг тоолжээ.", "Only the timetables without PE were counted.")), (al - one, "one-case", ("Хориотой хоёр цагийн зөвхөн нэгийг нь хасчээ.", "Only one of the two forbidden lessons was taken away."))),
             (f"Бүх хуваарь ${dn(n, k)} = {al}$. Биеийн тамир хориотой нэг цагт орвол үлдсэн цагуудад ${dn(n-1, k-1)} = {one}$ арга бий. ${al} - {str(len(bad)) + ' ' + chr(92) + 'cdot ' if len(bad) > 1 else ''}{one} = {v}$.", f"There are ${dn(n, k)} = {al}$ timetables in all. With PE in one forbidden lesson, the others can be filled in ${dn(n-1, k-1)} = {one}$ ways. ${al} - {str(len(bad)) + ' ' + chr(92) + 'cdot ' if len(bad) > 1 else ''}{one} = {v}$."),
             ("Биеийн тамир хориотой цагт орсон хуваарийг бүх хуваариас хасаарай.", "Take the timetables with PE in a forbidden lesson away from all timetables."), [f"Eq({fall(n, k)}-{len(bad)}*{fall(n-1, k-1)}, {v})"])


@B.kind("multi-step", 3, [(8,), (6,), (7,)])
def _(n):
    v = sum(1 for p in permutations(range(n), 3) if 0 not in p[1:])
    a, b = perm(n - 1, 3), perm(n - 1, 2)
    assert v == a + b
    return P(f"${n}$ гишүүнтэй клуб дарга, нарийн бичгийн дарга, нярваа томилно. Нэг хүн нэг л албатай. Гишүүдийн нэг болох Бат зөвхөн дарга болохыг зөвшөөрнө, бусад албыг авахгүй. Албуудыг хэдэн янзаар хуваарилж болох вэ?", f"A club of ${n}$ members names a president, a secretary and a treasurer, one person for each post. One of the members, Bat, agrees only to be president and will take no other post. In how many ways can the posts be given out?", N(v),
             ws((a, "one-case", ("Зөвхөн Бат албагүй үлдэх тохиолдлыг тоолжээ.", "Only the cases where Bat has no post were counted.")), (b, "one-case", ("Зөвхөн Бат дарга болох тохиолдлыг тоолжээ.", "Only the cases where Bat is president were counted.")), (perm(n, 3), "no-condition", ("Батын нөхцөлийг тооцоогүй байна.", "Bat's condition was not used."))),
             (f"Бат дарга бол ${dn(n-1, 2)} = {b}$, Бат албагүй бол ${dn(n-1, 3)} = {a}$. Нийт ${b} + {a} = {v}$.", f"With Bat as president there are ${dn(n-1, 2)} = {b}$ ways, and with no post for Bat ${dn(n-1, 3)} = {a}$. In all ${b} + {a} = {v}$."),
             ("Бат дарга болох, Бат албагүй үлдэх гэсэн хоёр тохиолдолд хуваагаарай.", "Split into two cases: Bat is president, or Bat has no post."), [f"Eq({fall(n-1, 2)}+{fall(n-1, 3)}, {v})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: юуг яаж тоолох вэ", "Drill: what is being counted"),
         ("Бүтэн бодолт хийхгүй. Асуусан нэг алхмыг л хийгээрэй.", "Do not solve a whole problem. Do only the one step that is asked for."),
         ("Ямар зүйлсийг хэдэн удаа давхар тоолсныг, хэдэн нэгж ба завсар байгааг олох.", "Say how many times something is counted, and how many units and gaps there are."),
         ("Дөрвөн зүйл асуугаарай: давтагдаж болох уу, дараалал чухал уу, ижил зүйл бий юу, тойрог уу.", "Ask four things: may it repeat, does order matter, are some things alike, is it a circle?"))

_T1 = [("4!", 24, [("$4$ өөр ном эгнүүлэх", "putting $4$ different books in a row", 24), ("$4$ хүн дугуй ширээ тойрон суух (эргүүлэхэд давхцвал нэг суулт)", "seating $4$ people round a table (seatings that match after turning are the same)", 6), ("$1$, $1$, $2$, $3$ гэсэн картуудыг эгнүүлэх", "putting cards $1$, $1$, $2$, $3$ in a row", 12), ("$4$ өөр захиаг $4$ хүнд нэг нэгээр өгөх", "giving $4$ different letters to $4$ people, one each", 24)],
        [("A, B, D", "circle", ("Дугуй ширээнд эргүүлэхэд давхцах суултууд ижил тул $4!$ биш.", "Round a table, seatings that turn into each other are the same, so it is not $4!$.")), ("A, C, D", "all-different", ("Хоёр ижил карт байгаа тул $4!$ байрлуулалт гарахгүй.", "Two of the cards are alike, so there are fewer than $4!$ rows.")), ("A", "one-case", ("Захиа бүр өөр хүнд очно. Энэ нь эгнүүлэхтэй адил.", "Each letter goes to another person. That is the same as making a row."))]),
       ("5!", 120, [("$5$ асуултад тийм, үгүй гэж хариулах", "answering $5$ yes or no questions", 32), ("$5$ гүйгч тэнцэлгүй барианд орох", "$5$ runners finishing with no ties", 120), ("$6$ хүн дугуй ширээ тойрон суух (эргүүлэхэд давхцвал нэг суулт)", "seating $6$ people round a table (seatings that match after turning are the same)", 120), ("$1$, $1$, $2$, $3$, $4$ гэсэн картуудыг эгнүүлэх", "putting cards $1$, $1$, $2$, $3$, $4$ in a row", 60)],
        [("B", "circle", ("$6$ хүнийг дугуй ширээнд суулгах арга $5!$.", "Seating $6$ people round a table can be done in $5!$ ways.")), ("A, B, C", "reuse", ("Тийм, үгүй хариулт давтагдана: $2^5$.", "Yes and no may repeat: that is $2^5$.")), ("B, C, D", "all-different", ("Хоёр ижил карт байгаа тул $5!$-аас цөөн.", "Two of the cards are alike, so there are fewer than $5!$."))]),
       ("3!", 6, [("зоосыг $3$ удаа хаях", "tossing a coin $3$ times", 8), ("$4$ хүн дугуй ширээ тойрон суух (эргүүлэхэд давхцвал нэг суулт)", "seating $4$ people round a table (seatings that match after turning are the same)", 6), ("$1$, $2$, $2$ гэсэн картуудыг эгнүүлэх", "putting cards $1$, $2$, $2$ in a row", 3), ("$3$ өөр албыг $3$ хүнд нэг нэгээр өгөх", "giving $3$ different posts to $3$ people, one each", 6)],
        [("D", "circle", ("$4$ хүнийг дугуй ширээнд суулгах арга $3!$.", "Seating $4$ people round a table can be done in $3!$ ways.")), ("B, C, D", "all-different", ("Хоёр ижил карт байгаа тул $3!$-аас цөөн.", "Two of the cards are alike, so there are fewer than $3!$.")), ("A, B, D", "reuse", ("Зоосны талууд давтагдана: $2^3$.", "The sides of a coin may repeat: that is $2^3$."))])]


@C.kind("recall", 1, _T1)
def _(f, val, ts, wrong):
    real = {"$1$, $1$, $2$, $3$": len(words("1123")), "$1$, $1$, $2$, $3$, $4$": len(words("11234")), "$1$, $2$, $2$": len(words("122"))}
    for t in ts:
        for q, c in real.items():
            assert f"cards {q} in" not in t[1] or c == t[2]
        assert "round a table" not in t[1] or rings(int(t[1][9])) == t[2]
    ans = ", ".join("ABCD"[i] for i, t in enumerate(ts) if t[2] == val)
    T = lambda k, a, b: table([a, b], [[f"${'ABCD'[i]}$", t[k]] for i, t in enumerate(ts)])
    m = lambda s: f"${s.replace(', ', ',' + chr(92) + ' ')}$"
    return P(f"Хүснэгтийн ямар ажлыг яг ${f}$ янзаар хийж болох вэ? Тохирох бүх үсгийг таслалаар зааглан бичээрэй.{T(0, 'Үсэг', 'Ажил')}", f"Some tasks in the table can be done in exactly ${f}$ ways. Write all their letters, with commas between them.{T(1, 'Letter', 'Task')}", m(ans),
             [(m(w[0]), *w[1:]) for w in wrong],
             (f"Аргын тоо дарааллаараа ${', '.join(str(t[2]) for t in ts)}$. ${f} = {val}$ тул {m(ans)}.", f"The numbers of ways are ${', '.join(str(t[2]) for t in ts)}$ in order. ${f} = {val}$, so {m(ans)}."),
             ("Мөр бүрд асуугаарай: давталт бий юу, ижил зүйл бий юу, тойрог уу?", "For each row ask: can things repeat, are some alike, is it a circle?"), [f"Eq(factorial({f[0]}), {val})", f"Eq({len(ans.split(', '))}, {[t[2] for t in ts].count(val)})"])


@C.kind("stripped-drill", 1, [("ABACABA",), ("DBAABCAE",), ("CABCCADCAC",)])
def _(t):
    n = len(t)
    x, y = sorted(cnt(t), reverse=True)
    v = fa(n) // (fa(x) * fa(y))
    assert x > y and v == sum(1 for _ in _multi({c: t.count(c) for c in t}, n))
    pr = lambda a, b: f"$({a},\\ {b})$"
    return P(f"{CARDS[0]} Бүх картыг эгнүүлэх өөр байрлуулалтын тоо $\\frac{{{n}!}}{{x! \\cdot y!}}$, энд $x > y > 1$. Утгыг нь бодохгүйгээр $(x, y)$ хосыг бичээрэй.", f"{CARDS[1]} The number of different arrangements of all the cards in a row is $\\frac{{{n}!}}{{x! \\cdot y!}}$, where $x > y > 1$. Do not work it out. Write the pair $(x, y)$.", pr(x, y),
             [(pr(fa(x), fa(y)), "factorial-twice", ("Бутархайд факториалын тэмдэг аль хэдийн бий. Зөвхөн картын тоог бичнэ.", "The fraction already has the factorial signs. Write only the numbers of cards.")), (pr(x, 1), "one-group", ("Нэг удаа орсон үсэг юу ч өөрчлөхгүй. Өөр нэг үсэг бас давтагдсан.", "A letter that appears once changes nothing. Another letter is repeated too.")), (pr(n, x), "total", (f"${n}$ бол бүх картын тоо, тэр нь хүртвэрт бий.", f"${n}$ is the number of all cards. It is in the numerator already."))],
             (f"Нэг үсэг ${x}$ удаа, өөр нэг үсэг ${y}$ удаа давтагдсан, бусад нь нэг нэг удаа орсон. Иймд ${pr(x, y)[1:]}.", f"One letter appears ${x}$ times and another ${y}$ times; the others appear once. So ${pr(x, y)[1:]}."),
             ("Үсэг бүр хэдэн удаа байгааг эхлээд тоолоорой.", "First count how many times each letter appears."), [f"Eq(factorial({n})/(factorial({x})*factorial({y})), {v})"], fig=slots(list(t)))


@C.kind("stripped-drill", 2, [(0,), (1,), (2,)])
def _(i):
    if i == 0:
        t = "ABBACB"
        assert Q(fa(6), len(words(t))) == 12
        return P(f"{CARDS[0]} Бүх картыг ялгаатай гэж үзвэл $6!$ байрлуулалт гарна. Ингэхэд ялгагдах нэг байрлуулалтыг хэдэн удаа тоолсон бэ?", f"{CARDS[1]} If all cards are treated as different, there are $6!$ arrangements. How many times is each arrangement that you can really tell apart counted?", N(12),
                 ws((6, "number-not-factorial", ("$2 \\cdot 3$ биш. $3$ ижил карт хоорондоо $3!$ янзаар байраа солино.", "It is not $2 \\cdot 3$. The $3$ equal cards can change places in $3!$ ways.")), (5, "added", ("Хоёр бүлгийн тоог нэмжээ. Бүлэг бүрийн дотоод сэлгэлтийг үржүүлнэ.", "The sizes were added. Multiply the inner orders of the two groups.")), (60, "result", ("Энэ нь ялгагдах байрлуулалтын тоо.", "That is the number of arrangements you can tell apart."))),
                 ("$2! \\cdot 3! = 12$: $2$ ижил $A$ карт, $3$ ижил $B$ карт хоорондоо байраа солиход юу ч өөрчлөгдөхгүй.", "$2! \\cdot 3! = 12$: nothing changes when the $2$ cards $A$ or the $3$ cards $B$ change places among themselves."),
                 ("Ижил картууд хоорондоо хэдэн янзаар байраа сольж чадах вэ?", "In how many ways can equal cards change places among themselves?"), ["Eq(factorial(2)*factorial(3), 12)"], fig=slots(list(t)))
    if i == 1:
        assert Q(fa(7), rings(7)) == 7
        return P("$7$ хүн дугуй ширээ тойрон сууна. Эргүүлэхэд давхцах суултыг нэг гэж үзнэ. Суудлуудыг эгнээ шиг тоолбол $7!$ гарна. Ингэхэд нэг суултыг хэдэн удаа тоолсон бэ?", "$7$ people sit round a table. Seatings that match after turning are the same. Counting the seats as if they were in a row gives $7!$. How many times is each seating counted then?", N(7),
                 ws((6, "one-short", ("Анхны байрлалыг нь бас тоолно.", "The first position itself counts too.")), (720, "result", ("Энэ нь ялгаатай суултын тоо.", "That is the number of different seatings.")), (14, "flip", ("Толин тусгал шиг суулт өөр суулт. Зүүн, баруун талын хүн солигдоно.", "A mirror image is another seating: the left and right neighbours change over."))),
                 ("Бүгдийг $0$-ээс $6$ хүртэлх суудлаар шилжүүлэхэд $7$ бичлэг гарах боловч суулт нь нэг.", "Moving everybody on by $0$ to $6$ seats gives $7$ lists but only one seating."),
                 ("Бүгд нэг зэрэг хэдэн янзаар шилжиж чадах вэ?", "In how many ways can everybody move on together?"), ["Eq(factorial(7)/factorial(6), 7)"])
    same = set()
    for q in permutations(range(1, 6)):
        p = (0, *q)
        same.add(min(tuple(x[(i + j) % 6] for j in range(6)) for x in (p, p[::-1]) for i in range(6)))
    assert Q(fa(6), len(same)) == 12
    return P("$6$ өөр өнгийн сувдаар цагираг бугуйвч хийнэ. Бугуйвчийг эргүүлэх, нөгөө талаар нь харуулахад давхцаж байвал ижил гэж үзнэ. Сувдыг эгнээ шиг тоолбол $6!$ гарна. Ингэхэд нэг бугуйвчийг хэдэн удаа тоолсон бэ?", "A closed bracelet is made of $6$ beads of different colours. Bracelets that match after turning round or turning over are the same. Counting the beads as a row gives $6!$. How many times is each bracelet counted then?", N(12),
             ws((6, "flip", ("Нөгөө талаар нь харуулахыг тооцоогүй байна.", "Turning the bracelet over was not counted.")), (2, "rotation", ("Тойруулан эргүүлэхийг тооцоогүй байна.", "Turning it round was not counted.")), (60, "result", ("Энэ нь ялгаатай бугуйвчийн тоо.", "That is the number of different bracelets."))),
             ("Эргүүлэхэд $6$ байрлал, нөгөө талаар нь харуулахад дахин $6$ байрлал: $6 \\cdot 2 = 12$.", "Turning round gives $6$ positions and turning over gives $6$ more: $6 \\cdot 2 = 12$."),
             ("Нэг бугуйвчийг ширээн дээр хэдэн янзаар тавьж болох вэ?", "In how many positions can one bracelet lie on the table?"), ["Eq(6*2, 12)"])


@C.kind("stripped-drill", 2, [(7, 3, 0), (8, 4, 0), (9, 3, 2)])
def _(n, a, b):
    u, w = n - a + 1 - (b - 1 if b else 0), fa(a) * fa(b)
    if n < 9:
        assert rows(n, lambda p: max(p.index(i) for i in range(a)) - min(p.index(i) for i in range(a)) == a - 1) == fa(u) * w
    pr = lambda x, y: f"$({x},\\ {y})$"
    more = (f", ${b}$ атлас бас зэрэгцэн", f" and the ${b}$ atlases must also stand side by side") if b else ("", "")
    has = (f"${a}$ нь толь бичиг, ${b}$ нь атлас", f"${a}$ are dictionaries and ${b}$ are atlases") if b else (f"${a}$ нь толь бичиг", f"${a}$ are dictionaries")
    rem = n - a - b
    bad = a * b if b else a
    return P(f"Ялгаатай ${n}$ номын {has[0]}. Номуудыг эгнүүлэхэд ${a}$ толь бичиг зэрэгцэн{more[0]} байрлах ёстой. Зэрэгцэх номуудыг нэг блок болгон наалаа гэж үзээрэй. Байрлуулах нэгжийн тоо $u$, блок доторх бүх дарааллын тоо $w$ бол $(u, w)$ хосыг бичээрэй.", f"Of ${n}$ different books {has[1]}. The books go in a row, and the ${a}$ dictionaries must stand side by side{more[1]}. Glue the books that stay side by side into one block. Let $u$ be the number of units to arrange and $w$ the number of orders inside the blocks. Write the pair $(u, w)$.", pr(u, w),
             [(pr(rem, w), "block-missed", ("Блок өөрөө бас нэг нэгж болно.", "A block is a unit too.")), (pr(u, bad), "number-not-factorial", ("Блок доторх дарааллын тоо бол номын тоо биш, түүний факториал.", "The number of orders inside a block is a factorial, not the number of books.")), (pr(n, w), "not-glued", ("Наасан номууд нэг нэгж болж байрлана.", "The glued books move as one unit."))],
             (f"Бусад ${rem}$ ном ба {'хоёр блок' if b else 'нэг блок'} нийлээд ${u}$ нэгж. Дотоод дараалал ${f'{a}! {chr(92)}cdot {b}!' if b else f'{a}!'} = {w}$.", f"The other ${rem}$ books and {'two blocks' if b else 'one block'} make ${u}$ units. Inside there are ${f'{a}! {chr(92)}cdot {b}!' if b else f'{a}!'} = {w}$ orders."),
             ("Блокийг нэг зузаан ном гэж төсөөлөөрэй.", "Think of a block as one thick book."), [f"Eq({rem}+{2 if b else 1}, {u})", f"Eq(factorial({a})*factorial({b}), {w})"])


@C.kind("stripped-drill", 2, [(4, 2), (5, 3), (3, 3)])
def _(a, c):
    v = sum(1 for _ in permutations(range(a + 1), c))
    return P(f"Зурагт Т гэж тэмдэглэсэн ${a}$ том хүн аль хэдийн эгнэж зогсжээ. Одоо ${c}$ хүүхдийг зэрэгцсэн хоёр том хүний хооронд эсвэл эгнээний захад зогсооно. Нэг завсарт нэгээс олон хүүхэд орохгүй. Хүүхдүүдийг хэдэн янзаар зогсоож болох вэ? Том хүмүүс байраа солихгүй.", f"The ${a}$ adults marked A in the figure already stand in a row. Now ${c}$ children take places between two neighbouring adults or at the ends of the row, at most one child in each gap. In how many ways can the children be placed? The adults do not change places.", N(v),
             ws((perm(a, c), "gap-missed", (f"Нэг завсрыг орхижээ. Хоёр захыг оролцуулаад ${a+1}$ завсар бий.", f"One gap was missed. With both ends there are ${a+1}$ gaps.")), ((a + 1) ** c, "reuse", ("Нэг завсарт хоёр хүүхэд орж болно гэж тооцжээ.", "That lets two children stand in the same gap.")), (v // fa(c), "order-ignored", ("Хүүхдүүд хоорондоо байраа солиход өөр эгнээ гарна.", "When the children change places among themselves, the row is different."))),
             (f"${a+1}$ завсар бий. Хүүхдүүд ээлжлэн завсраа эзэлнэ: ${dn(a+1, c)} = {v}$.", f"There are ${a+1}$ gaps. The children take gaps one after another: ${dn(a+1, c)} = {v}$."),
             ("Хоёр захыг оролцуулан хэдэн завсар байгааг зургаас тоолоорой.", "Count the gaps in the figure, with both ends."), [f"Eq({fall(a+1, c)}, {v})"], fig=slots([("Т", "A")] * a))


@C.kind("explain", 3, [("$n!$ тэгш тоо байна.", "$n!$ is even.", 0, lambda n: fa(n) % 2 == 0), ("$n!$ нь $n + 1$-д хуваагдана.", "$n!$ is divisible by $n + 1$.", 1, lambda n: fa(n) % (n + 1) == 0), ("$n!$ нь $5$ цифрээр төгсөнө.", "$n!$ ends in the digit $5$.", 2, lambda n: fa(n) % 10 == 5)])
def _(m, e, k, f):
    r = [f(n) for n in range(2, 30)]
    assert k == (0 if all(r) else 1 if any(r) else 2)
    W3 = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    why = [("$n \\ge 2$ үед үржвэрт $2$ орсон тул $n!$ тэгш.", "For $n \\ge 2$ the product contains $2$, so $n!$ is even."), ("$5! = 120$ нь $6$-д хуваагдана. Харин $4! = 24$ нь $5$-д хуваагдахгүй.", "$5! = 120$ is divisible by $6$, but $4! = 24$ is not divisible by $5$."), ("$n \\ge 2$ үед $n!$ тэгш тоо. $5$ цифрээр төгссөн тоо сондгой.", "For $n \\ge 2$ the number $n!$ is even, and a number that ends in $5$ is odd.")][k]
    return P(f"$n \\ge 2$ нь натурал тоо. «{m[:-1]}». Энэ хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсний нэгийг бичээрэй.", f"Let $n \\ge 2$ be a natural number. “{e[:-1]}.” How often is this true? Write one of the words always, sometimes, never.", W3[k],
             [(w, "test-it", why) for i, w in enumerate(W3) if i != k] + [(("зөвхөн $n = 3$ үед", "only for $n = 3$"), "test-it", why)],
             why, ("$n = 2, 3, 4, 5$ үед шалгаад, дараа нь шалтгааныг нь олоорой.", "Try $n = 2, 3, 4, 5$, then look for the reason."), [["Eq(Mod(factorial(2), 2), 0)", "Eq(Mod(factorial(7), 2), 0)"], ["Eq(Mod(factorial(5), 6), 0)", "Ne(Mod(factorial(4), 5), 0)"], ["Eq(Mod(factorial(2), 2), 0)", "Ne(Mod(factorial(5), 10), 5)"]][k])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Ижил зүйлтэй байрлуулалт", "Arrangements with equal things"),
         ("Үсэг эсвэл өнгө бүр хэдэн удаа давтагдсаныг эхлээд тоолоорой.", "First count how many times each letter or colour appears."),
         ("Зарим нь ижил зүйлсийг байрлуулах аргыг тоолж, ижил зүйлсийн тоог буцааж олох.", "Count arrangements where some things are alike, and work back to the number of equal things."),
         ("$n$ зүйлийн $a$ нь нэг төрлийн, $b$ нь өөр нэг төрлийн ижил бол байрлуулалтын тоо $\\frac{n!}{a! \\cdot b!}$.", "If $a$ of $n$ things are alike and $b$ others are alike, there are $\\frac{n!}{a! \\cdot b!}$ arrangements."))


@D.kind("direct", 1, [("САНСАР", "COFFEE", "С", "F"), ("АНАНАС", "BANANA", "А", "A"), ("ХӨВСГӨЛ", "CHICKEN", "Ө", "C")])
def _(m, e, lm, le):
    n = len(m)
    v = sum(1 for w in words(m) if w[0] == lm)
    assert v == sum(1 for w in words(e) if w[0] == le) and len(words(m)) == len(words(e))
    rest = m.replace(lm, "", 1)
    k = cnt(rest)
    div = f"\\frac{{{n-1}!}}{{{under(rest)}}}" if k else f"{n-1}!"
    kk = prod(map(fa, cnt(m)))
    return P(f"«{m}» гэдэг үгийн бүх үсгийг сэлгэж бичнэ, утгагүй үг ч байж болно. {lm} үсгээр эхэлсэн хэдэн өөр байрлуулалт гарах вэ?", f"All the letters of the word {e} are rearranged; the result need not have a meaning. How many different arrangements begin with the letter {le}?", N(v),
             ws((len(words(m)), "no-condition"), (fa(n - 1), "all-different"), (fa(n - 1) // kk, "divided-twice", (f"Эхэнд тавьсан {lm} үсэг үлдсэн үсгүүдэд орохгүй. Үлдсэн үсгүүдийг дахин тоолоорой.", f"The {le} at the front is no longer among the others. Count the remaining letters again.")), (fa(n), "all-different")),
             (f"Эхний үсэг тогтсон. Үлдсэн ${n-1}$ үсгийг байрлуулна: ${div} = {v}$.", f"The first letter is fixed. Arrange the other ${n-1}$ letters: ${div} = {v}$."),
             ("Эхний үсгийг тавиад, үлдсэн үсгүүдийн давталтыг шинээр тоолоорой.", "Put the first letter down and count the repeats among the letters that are left."), [f"Eq(factorial({n-1})/{prod(map(fa, k)) if k else 1}, {v})"])


@D.kind("figure", 2, [("AABAB", "A", 3), ("BABCBB", "B", 4), ("ABCAB", "A", 2)])
def _(t, l, k):
    a = len(words(t))
    b = len(words(t.replace(l, "D", 1)))
    assert b == k * a and t.count(l) == k
    return P(f"{CARDS[0]} Нэг ${l}$ картыг $D$ үсэгтэй картаар сольжээ. Бүх картыг эгнүүлэх өөр байрлуулалтын тоо хэд дахин нэмэгдэх вэ?", f"{CARDS[1]} One card ${l}$ is replaced by a card $D$. By what factor does the number of different arrangements of all the cards grow?", N(k),
             ws((fa(k), "factorial-ratio", (f"${k}!$ бүхэлдээ хураагдахгүй. ${k-1}$ ижил ${l}$ карт үлдсэн.", f"The ${k}!$ does not cancel completely. There are still ${k-1}$ equal cards ${l}$.")) if k > 2 else (1, "unchanged", ("Ижил картын тоо цөөрсөн тул байрлуулалт олширно.", "There are fewer equal cards, so there are more arrangements.")), (b, "result", ("Энэ нь сольсны дараах байрлуулалтын тоо.", "That is the number of arrangements after the change.")), (b - a, "difference", ("Энэ нь хэдээр нэмэгдсэн тоо. Хэд дахин гэж асуусан.", "That is the difference. The question asks for the factor.")), (k - 1 if k > 2 else k + 1, "test-it", ("Хоёр байрлуулалтын тоог тус тусад нь бичээд ногдворыг нь олоорой.", "Write both numbers of arrangements and divide."))),
             (f"Хуваарьт байсан ${k}!$-ын оронд ${k-1}!$ болно. ${b} : {a} = {k}$.", f"In the denominator ${k}!$ becomes ${k-1}!$. ${b} : {a} = {k}$."),
             ("Солихоос өмнөх ба дараах бутархайг бичээд хуваарийг нь жишээрэй.", "Write the fraction before and after and compare the denominators."), [f"Eq(factorial({k})/factorial({k-1}), {k})", f"Eq({b}/{a}, {k})"], fig=slots(list(t)))


@D.kind("reverse", 2, [(6, 2), (7, 3), (9, 2)])
def _(n, x):
    f = lambda k: fa(n) // (fa(k) * fa(n - k))
    v = f(x)
    assert v == len({p for p in product("RB", repeat=n) if p.count("R") == x}) and [k for k in range(n // 2 + 1) if f(k) == v] == [x]
    chk = lambda k: (f"${k}$ улаан туг байвал $\\frac{{{n}!}}{{{k}! \\cdot {n-k}!}} = {f(k)}$ байрлуулалт гарна.", f"With ${k}$ red {'flag' if k == 1 else 'flags'} there are $\\frac{{{n}!}}{{{k}! \\cdot {n-k}!}} = {f(k)}$ arrangements.")
    return P(f"Олсонд ${n}$ туг эгнүүлэн уяна. Туг бүр улаан эсвэл цэнхэр, ижил өнгийн тугнууд ялгагдахгүй. Улаан нь цэнхрээсээ цөөн. Тугнуудыг яг ${v}$ янзаар байрлуулж болдог бол хэдэн улаан туг байна вэ?", f"A string holds ${n}$ flags in a row. Each is red or blue, and flags of one colour look alike. There are fewer red than blue flags. The flags can be arranged in exactly ${v}$ ways. How many red flags are there?", N(x),
             ws((n - x, "other-colour", ("Энэ нь цэнхэр тугны тоо.", "That is the number of blue flags.")), (x + 1, "test-it", chk(x + 1)), (x - 1, "test-it", chk(x - 1)), (x + 2, "test-it", chk(x + 2))),
             (f"$\\frac{{{n}!}}{{{x}! \\cdot {n-x}!}} = {v}$ тул ${x}$ улаан туг байна.", f"$\\frac{{{n}!}}{{{x}! \\cdot {n-x}!}} = {v}$, so there are ${x}$ red flags."),
             ("Улаан тугны тоог $1$-ээс эхлэн өсгөж, байрлуулалтын тоог олоорой.", "Try $1$ red flag, then more, and find the number of arrangements each time."), [f"Eq(factorial({n})/(factorial({x})*factorial({n-x})), {v})"])


@D.kind("multi-step", 2, [("011222",), ("00335",), ("005558",)])
def _(t):
    n, z = len(t), t.count("0")
    al = len(words(t))
    lead = sum(1 for w in words(t) if w[0] == "0")
    v = al - lead
    rest = t.replace("0", "", 1)
    return P(f"${',\\ '.join(t)}$ цифртэй ${n}$ карт байна. Бүх картыг эгнүүлж ${n}$ оронтой тоо зохионо. Хэдэн өөр тоо гарах вэ?", f"There are ${n}$ cards with the digits ${',\\ '.join(t)}$. All the cards are put in a row to make a ${n}$-digit number. How many different numbers can be made?", N(v),
             ws((al, "zero-first", ("$0$-ээр эхэлсэн бичлэгийг мөн тоолжээ. Тэр нь " + f"${n}$ оронтой тоо биш.", f"Rows that begin with $0$ were counted too. They are not ${n}$-digit numbers.")), (lead, "opposite", ("Энэ нь $0$-ээр эхэлсэн бичлэгийн тоо.", "That is the number of rows that begin with $0$.")), ((n - z) * fa(n - 1), "all-different", ("Ижил цифртэй картуудыг ялгаатай мэт тоолжээ.", "Cards with the same digit were counted as different."))),
             (f"Бүх байрлуулалт $\\frac{{{n}!}}{{{under(t)}}} = {al}$. $0$-ээр эхэлсэн нь $\\frac{{{n-1}!}}{{{under(rest)}}} = {lead}$. ${al} - {lead} = {v}$.", f"There are $\\frac{{{n}!}}{{{under(t)}}} = {al}$ arrangements in all and $\\frac{{{n-1}!}}{{{under(rest)}}} = {lead}$ of them begin with $0$. ${al} - {lead} = {v}$."),
             ("$0$ эхэнд байж болохгүй. Ийм бичлэг хэд байгааг олоод хасаарай.", "$0$ cannot stand first. Find how many rows do begin with it and subtract."), [f"Eq(factorial({n})/({'*'.join(f'factorial({x})' for x in cnt(t))}) - factorial({n-1})/({'*'.join(f'factorial({x})' for x in cnt(rest))}), {v})"])


@D.kind("figure", 3, [("AABCD", 1), ("AABCDE", 1), ("AABBC", 1)])
def _(t, _u):
    n = len(t)
    al = len(words(t))
    tog = sum(1 for w in words(t) if "AA" in "".join(w))
    v = al - tog
    rest = t.replace("A", "", 1)
    d1 = f"\\frac{{{n}!}}{{{under(t)}}}"
    d2 = f"\\frac{{{n-1}!}}{{{under(rest)}}}" if cnt(rest) else f"{n-1}!"
    return P(f"{CARDS[0]} Бүх картыг эгнүүлэхдээ хоёр $A$-г зэрэгцүүлэхгүй. Хэдэн өөр байрлуулалт гарах вэ?", f"{CARDS[1]} All the cards are put in a row so that the two cards $A$ are not next to each other. How many different arrangements are there?", N(v),
             ws((al, "no-condition"), (tog, "opposite", ("Энэ нь хоёр $A$ зэрэгцсэн байрлуулалтын тоо.", "That is the number of arrangements with the two cards $A$ side by side.")), (al - 2 * tog, "alike-swapped", ("Хоёр $A$ ижил тул блок доторх дараалал нэг л байна, $2$-оор үржүүлэхгүй.", "The two cards $A$ are alike, so the block has one inner order. Do not multiply by $2$.")), (fa(n) - 2 * fa(n - 1), "all-different", ("Ижил картуудыг ялгаатай мэт тоолжээ.", "The equal cards were counted as different."))),
             (f"Бүгд ${d1} = {al}$. Хоёр $A$ зэрэгцсэн нь ${d2} = {tog}$. ${al} - {tog} = {v}$.", f"In all ${d1} = {al}$. With the two $A$ side by side ${d2} = {tog}$. ${al} - {tog} = {v}$."),
             ("Хоёр $A$-г наавал хэдэн нэгж болох вэ? Наасан хос дотроо хэдэн янзаар байрлах вэ?", "How many units are there if the two $A$ are glued? How many inner orders does the glued pair have?"), [f"Eq(factorial({n})/({'*'.join(f'factorial({x})' for x in cnt(t))}) - {f'factorial({n-1})' if not cnt(rest) else f'factorial({n-1})/2'}, {v})"], fig=slots(sorted(t, key="ABCDE".index)[::-1]))


@D.kind("multi-step", 3, [(6, 3), (7, 3), (8, 5)])
def _(n, k):
    v = rows(n, lambda p: all(p.index(i) < p.index(i + 1) for i in range(k - 1)))
    assert v == fa(n) // fa(k)
    return P(f"${n}$ хүүхэд эгнэнэ, тэдний ${k}$ нь охин. Охид бүгд өөр өндөртэй бөгөөд зүүнээс баруун тийш намхнаасаа өндөр рүү зогсоно. Тэдний хооронд хүү орж болно. Хүүхэд бүр өөр хүн. Хэдэн өөр эгнээ байх вэ?", f"${n}$ children line up, and ${k}$ of them are girls of different heights. From left to right the girls must stand from the shortest to the tallest, but boys may stand between them. The children are all different people. How many different rows are there?", N(v),
             ws((fa(n), "no-condition"), (fa(n - k + 1), "glued", ("Охидыг зэрэгцүүлж наажээ. Тэдний хооронд хүү орж болно.", "The girls were glued side by side. Boys may stand between them.")), (fa(n) // k, "number-not-factorial", (f"Охид хоорондоо ${k}!$ янзаар байраа солино, ${k}$ янзаар биш.", f"The girls can change places in ${k}!$ ways, not in ${k}$ ways.")), (fa(n - k), "places-missed", ("Зөвхөн хөвгүүдийн дарааллыг тоолжээ. Охид аль байранд зогсох нь бас өөр байна.", "Only the order of the boys was counted. The places of the girls can differ too."))),
             (f"Охидын ${k}!$ дарааллаас нэг нь л тохирно. $\\frac{{{n}!}}{{{k}!}} = {v}$.", f"Of the ${k}!$ orders of the girls only one is allowed. $\\frac{{{n}!}}{{{k}!}} = {v}$."),
             ("Охидын дараалал тогтсон тул тэднийг ижил үсгүүд гэж бодож болно.", "The order of the girls is fixed, so you may think of them as equal letters."), [f"Eq(factorial({n})/factorial({k}), {v})"])


@D.kind("figure", 3, [("AAAABBC",), ("AABBCCD",), ("AAAAAABBC",)])
def _(t):
    n, h = len(t), len(t) // 2
    half = "".join(c * (t.count(c) // 2) for c in sorted(set(t)))
    v = len(words(half))
    mid = next(c for c in t if t.count(c) % 2)
    if n < 9:
        assert v == sum(1 for w in words(t) if w == w[::-1])
    al = fa(n) // prod(map(fa, cnt(t)))
    d = f"\\frac{{{h}!}}{{{under(half)}}}" if cnt(half) else f"{h}!"
    return P(f"{CARDS[0]} Бүх картыг эгнүүлэхэд зүүнээс нь ч, баруунаас нь ч ижил уншигдах хэдэн байрлуулалт гарах вэ?", f"{CARDS[1]} All the cards are put in a row. How many arrangements read the same from the left and from the right?", N(v),
             ws((al, "no-condition"), (fa(h + 1), "middle", (f"Дунд нь зөвхөн ${mid}$ байж чадна. Түүнийг сэлгэхгүй.", f"Only ${mid}$ can stand in the middle. It does not move.")), (fa(h), "all-different", ("Зүүн хагаст ижил картууд бий.", "There are equal cards in the left half.")), (h, "count-only", ("Энэ нь зүүн хагаст байх картын тоо.", "That is the number of cards in the left half."))),
             (f"Дунд ${mid}$ байна. Зүүн хагаст ${',\\ '.join(half)}$ картууд ${d} = {v}$ янзаар байрлана, баруун хагас нь түүнийг давтана.", f"${mid}$ stands in the middle. The left half holds ${',\\ '.join(half)}$, which can be arranged in ${d} = {v}$ ways, and the right half repeats it."),
             ("Сондгой тооны карттай үсэг хаана байх ёстой вэ? Зүүн хагаст ямар картууд орох вэ?", "Where must the letter with an odd number of cards go? What cards are in the left half?"), [f"Eq(factorial({h})/({'*'.join(f'factorial({x})' for x in cnt(half)) or 1}), {v})"], fig=slots(list(t)))


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Дугуй ширээ ба бугуйвч", "Round tables and bracelets"),
          ("Дугуй ширээний суудлууд ялгаагүй. Эргүүлэхэд давхцах суултыг нэг гэж тооцно.", "The seats at a round table look alike. Seatings that match after turning are the same."),
          ("Тойргоор байрлуулах аргыг нэг хүнийг тогтоох замаар, нөхцөлтэй ба нөхцөлгүй тоолох.", "Count arrangements round a circle by fixing one person, with and without conditions."),
          ("Нэг хүнийг тогтооно. Үлдсэн $n - 1$ хүн $(n-1)!$ янзаар сууна.", "Fix one person. The other $n - 1$ can sit in $(n-1)!$ ways."))


@E_.kind("figure", 1, [(["A", "", "B", "", "", "", ""],), (["A", "B", "", "C", "", "D", "", ""],), (["A", "", "", "B", "", "", "", ""],)])
def _(l):
    n, r = len(l), l.count("")
    s = n - r
    v = rows(r)
    who = ",\\ ".join(x for x in l if x)
    return P(f"Дугуй ширээ тойрон ${n}$ суудал бий. Зурагт үзүүлснээр ${who}$ гэсэн ${s}$ хүн аль хэдийн сууж, байраа солихгүй. Өөр ${r}$ хүн үлдсэн суудлуудад хэдэн янзаар сууж болох вэ?", f"There are ${n}$ seats round a table. As the figure shows, the ${s}$ people ${who}$ already sit and will not move. In how many ways can ${r}$ other people take the empty seats?", N(v),
             ws((fa(r - 1), "circle-twice", ("Сууж байгаа хүмүүс суудлуудыг ялгаж өгсөн. Дахин нэг хүнийг тогтоохгүй.", "The people already seated make the seats different. Do not fix one more person.")), (fa(n - 1), "no-condition", ("Энэ нь бүх хүн шинээр суух аргын тоо.", "That is the number of ways if everybody sits down anew.")), (r ** r, "reuse", ("Нэг суудалд хэд хэдэн хүн сууж болно гэж тооцжээ.", "That lets several people share one seat."))),
             (f"Сууж байгаа хүмүүстэй харьцуулахад ${r}$ сул суудал бүгд ялгаатай: ${r}! = {v}$.", f"Compared with the people already seated, all ${r}$ empty seats are different: ${r}! = {v}$."),
             ("Сул хоёр суудлыг бие биеэс нь ялгаж чадах уу?", "Can you tell two empty seats apart?"), [f"Eq(factorial({r}), {v})"], fig=table_round(l))


@E_.kind("figure", 2, [("ABCDE", ("CDEAB", "EDCBA", "BCDEA", "ACBDE"), False), ("ACBD", ("CBDA", "DBCA", "BDAC", "DACB"), False), ("ABCDEF", ("DEFABC", "FEDCBA", "BADCFE", "CBAFED"), True)])
def _(t, ls, flip):
    n = len(t)
    rot = {t[i:] + t[:i] for i in range(n)}
    rev = {x[::-1] for x in rot}
    v = sum(x in rot or (flip and x in rev) for x in ls)
    r1 = sum(x in rot for x in ls)
    lst = "$, $".join(ls)  # apart, so a narrow card can break the line
    if flip:
        st = (f"Зурагт ${n}$ өөр өнгийн сувдтай бугуйвчийг үсгээр тэмдэглэн үзүүлэв. Тойруулан эргүүлэх, нөгөө талаар нь харуулахад давхцаж байвал ижил бугуйвч гэнэ. Дөрвөн бугуйвчийн сувдыг цагийн зүүний дагуу уншвал ${lst}$. Тэдний хэд нь зурагтай ижил вэ?", f"The figure shows a bracelet of ${n}$ beads of different colours, marked with letters. Bracelets that match after turning round or turning over are the same. Read clockwise, the beads of four bracelets are ${lst}$. How many of the four are the same as the one in the figure?")
    else:
        st = (f"Зурагт дугуй ширээ тойрон суусан ${n}$ хүнийг үзүүлэв. Эргүүлэхэд давхцах суултыг ижил гэж үзнэ. Дөрвөн суултыг цагийн зүүний дагуу уншвал ${lst}$. Тэдний хэд нь зурагтай ижил вэ?", f"The figure shows ${n}$ people round a table. Seatings that match after turning are the same. Read clockwise, four seatings are ${lst}$. How many of the four are the same as the one in the figure?")
    good = ",\\ ".join(x for x in ls if x in rot or (flip and x in rev))
    lead = ("Ижил нь", "The same ones are")
    return P(*st, N(v),
             ws((0, "rotation", ("$A$-аас эхэлж уншаагүй ч ижил байж болно. Эргүүлж жишээрэй.", "A list may start with another letter and still be the same. Turn it and compare.")), (4, "neighbours", ("Дөрөв бүгд тохирохгүй. Хүн бүрийн баруун, зүүн талд хэн суусныг тус тусад нь шалгаарай." if not flip else "Дөрөв бүгд тохирохгүй. Сувд бүрийн хоёр хөршийг шалгаарай.", "Not all four match. Check who sits on the right and who on the left of each person." if not flip else "Not all four match. Check the two neighbours of every bead.")),
                (r1 if flip else v + sum(x in rev for x in ls), "flip", ("Нөгөө талаар нь харуулахыг тооцоогүй байна.", "Turning the bracelet over was not used.") if flip else ("Эсрэг чиглэлд уншигдах суулт өөр. Зүүн, баруун талын хөрш солигдоно.", "A seating read the other way round is different: left and right neighbours change over.")), (1 if not flip else 2, "one-case", ("Нэгээс олон нь тохирно. Дараалал бүрийг $A$-аас эхэлж уншаарай." if not flip else "Хоёроос олон нь тохирно. Бүгдийг нь хоёр чиглэлд уншаарай.", "More than one matches. Read each list again starting from $A$." if not flip else "More than two match. Read each one in both directions."))),
             (f"{lead[0]} ${good}$. Нийт ${v}$.", f"{lead[1]} ${good}$. That is ${v}$."),
             ("Дараалал бүрийг $A$-аас эхлүүлж дахин бичээрэй." + (" Дараа нь эсрэг чиглэлд ч уншаарай." if flip else ""), "Write each list again so that it starts with $A$." + (" Then read it backwards as well." if flip else "")), [f"Eq({sum(x in rot for x in ls)}+{sum(x in rev for x in ls) if flip else 0}, {v})"], fig=table_round(list(t)))


@E_.kind("direct", 2, [(7,), (6,), (8,)])
def _(n):
    v = rings(n, lambda p: near(p, 0, 1, True) and near(p, 0, 2, True))
    assert v == 2 * fa(n - 3)
    return P(f"${n}$ хүн дугуй ширээ тойрон сууна. Тэдний дунд нэг ээж хоёр хүүхдийн хамт байгаа бөгөөд ээж хоёр хүүхдийнхээ яг дунд сууна. Эргүүлэхэд давхцах суултыг нэг гэж үзнэ. Хэдэн өөр суулт байх вэ?", f"${n}$ people sit round a table. Among them are a mother and her two children, and the mother sits right between the two children. Seatings that match after turning are the same. How many different seatings are there?", N(v),
             ws((fa(n - 3), "swap", ("Хоёр хүүхэд ээжийнхээ хоёр талд байраа сольж болно.", "The two children can change sides.")), (6 * fa(n - 3), "block-order", ("Гурвыг нь ямар ч дарааллаар суулгажээ. Ээж дунд нь байх ёстой.", "That lets the three sit in any order. The mother must be in the middle.")), (2 * fa(n - 2), "as-row", ("Блок болгосны дараа эгнээ шиг тоолжээ. Блокийг тогтоогоод үлдсэн хүмүүсийг суулгаарай.", "After gluing, the units were counted as a row. Fix the block and seat the others."))),
             (f"Гурвыг нэг блок болгож тогтооно. Үлдсэн ${n-3}$ хүн ${n-3}!$ янзаар, хүүхдүүд $2$ янзаар сууна: $2 \\cdot {n-3}! = {v}$.", f"Glue the three into a block and fix it. The other ${n-3}$ people sit in ${n-3}!$ ways and the children in $2$: $2 \\cdot {n-3}! = {v}$."),
             ("Ээжийг тогтоогоод эхэлбэл амар.", "It is easiest to fix the mother first."), [f"Eq(2*factorial({n-3}), {v})"])


@E_.kind("figure", 2, [(6,), (8,), (10,)])
def _(n):
    v = rings(n, lambda p: p.index(1) == n // 2)
    assert v == fa(n - 2)
    return P(f"Зурагт дугуй ширээний ${n}$ суудлыг үзүүлэв. ${n}$ хүн суух бөгөөд $A$ аль хэдийн суужээ. $B$ нь $A$-гийн яг эсрэг талд суух ёстой. Нийт хэдэн өөр суулт байх вэ?", f"The figure shows the ${n}$ seats of a round table for ${n}$ people. $A$ already sits. $B$ must sit exactly opposite $A$. How many different seatings are there?", N(v),
             ws((fa(n - 1), "no-condition", ("$B$ ямар ч суудалд сууж болно гэж тооцжээ.", "That lets $B$ sit anywhere.")), (2 * fa(n - 2), "swap-circle", ("$A$, $B$ хоёр байраа солих нь ширээг хагас эргүүлэхтэй адил. $2$-оор үржүүлэхгүй.", "Swapping $A$ and $B$ is the same as half a turn of the table. Do not multiply by $2$.")), (fa(n - 3), "circle-twice", ("Нэг хүнийг илүү тогтоожээ.", "One person too many was fixed."))),
             (f"$B$-гийн суудал ганц. Үлдсэн ${n-2}$ хүн ${n-2}! = {big(v)}$ янзаар сууна.", f"There is one seat for $B$. The other ${n-2}$ people sit in ${n-2}! = {big(v)}$ ways."),
             ("$A$-г тогтоосон бол $B$-д хэдэн суудал үлдэх вэ?", "Once $A$ is fixed, how many seats are left for $B$?"), [f"Eq(factorial({n-2}), {v})"], fig=table_round(["A"] + [""] * (n - 1)))


@E_.kind("figure", 3, [(6,), (8,), (10,)])
def _(n):
    k = n // 2
    v = rings(n, lambda p: all((p[i] + p[i - 1]) % 2 for i in range(n)))
    assert v == fa(k - 1) * fa(k)
    lab = [("Х", "B") if i % 2 == 0 else ("О", "G") for i in range(n)]
    return P(f"${k}$ хүү, ${k}$ охин дугуй ширээ тойрон ээлжлэн сууна. Зурагт хүүг Х, охиныг О гэж тэмдэглэв. Хүүхэд бүр өөр хүн. Эргүүлэхэд давхцах суултыг нэг гэж үзвэл хэдэн өөр суулт байх вэ?", f"${k}$ boys and ${k}$ girls sit round a table, boys and girls alternately. In the figure B is a boy and G is a girl. The children are all different people. Seatings that match after turning are the same. How many different seatings are there?", N(v),
             ws((fa(k) ** 2, "as-row", ("Эргүүлэхэд давхцах суултуудыг тусад нь тоолжээ. Нэг хүүг тогтоогоорой.", "Seatings that match after turning were counted separately. Fix one boy.")), (fa(k - 1) ** 2, "circle-twice", ("Охидыг ч бас тойрог шиг тоолжээ. Хөвгүүд суусны дараа охидын суудал ялгаатай болно.", "The girls were counted as a circle too. Once the boys sit, the girls' seats are all different.")), (2 * fa(k) ** 2, "as-row", ("Энэ нь эгнээнд ээлжлэн зогсох аргын тоо.", "That is the number of ways to alternate in a row."))),
             (f"Хөвгүүд ${k-1}!$ янзаар, дараа нь охид ${k}!$ янзаар сууна: ${k-1}! \\cdot {k}! = {v}$.", f"The boys sit in ${k-1}!$ ways and then the girls in ${k}!$ ways: ${k-1}! \\cdot {k}! = {v}$."),
             ("Эхлээд зөвхөн хөвгүүдийг дугуй ширээнд суулгаарай.", "First seat only the boys round the table."), [f"Eq(factorial({k-1})*factorial({k}), {v})"], fig=table_round(lab))


@E_.kind("figure", 3, [(6,), (5,), (7,)])
def _(n):
    s = set()
    for q in permutations(range(1, n)):
        p = (0, *q)
        if near(p, 0, 1, True):
            s.add(min(p, (0, *q[::-1])))
    v = len(s)
    assert v == fa(n - 2)
    return P(f"${n}$ өөр өнгийн сувдаар бугуйвч хийнэ. Зурагт үзүүлсэн шиг $A$, $B$ хоёр сувд заавал зэрэгцэнэ. Тойруулан эргүүлэх, нөгөө талаар нь харуулахад давхцах бугуйвчийг ижил гэж үзвэл хэдэн өөр бугуйвч хийж болох вэ?", f"A bracelet is made of ${n}$ beads of different colours. The beads $A$ and $B$ must be neighbours, as in the figure. Bracelets that match after turning round or turning over are the same. How many different bracelets can be made?", N(v),
             ws((2 * fa(n - 2), "flip", ("Нөгөө талаар нь харуулахад $A$, $B$ хоёрын дараалал солигдоно. Энэ хоёр ижил бугуйвч.", "Turning the bracelet over swaps the order of $A$ and $B$. Those two are the same bracelet.")), (fa(n - 1), "no-condition", ("$A$, $B$ зэрэгцэх нөхцөл, нөгөө талаар нь харуулах хоёрыг тооцоогүй байна.", "Neither the condition on $A$ and $B$ nor turning over was used.")), (fa(n - 1) // 2, "no-condition", ("$A$, $B$ зэрэгцэх нөхцөлийг тооцоогүй байна.", "The condition on $A$ and $B$ was not used.")), (fa(n - 3), "circle-twice", ("$A$, $B$ хоёрыг тогтоосны дараа бусад сувдын байр бүгд ялгаатай.", "Once $A$ and $B$ are fixed, all the other places are different."))),
             (f"$AB$ блокийг тогтооно. Бусад ${n-2}$ сувд ${n-2}!$ янзаар байрлана. Блокийн $2$ дотоод дарааллыг нөгөө талаар нь харуулахад нэг болно: $\\frac{{2 \\cdot {n-2}!}}{{2}} = {v}$.", f"Fix the block $AB$. The other ${n-2}$ beads go in ${n-2}!$ ways. The $2$ inner orders of the block become one by turning over: $\\frac{{2 \\cdot {n-2}!}}{{2}} = {v}$."),
             ("Бугуйвчийг $A$ зүүн талд нь байхаар үргэлж тавьж болно.", "You can always lay the bracelet down with $A$ to the left of $B$."), [f"Eq(2*factorial({n-2})/2, {v})"], fig=table_round(["A", "B"] + [""] * (n - 2)))


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Хамт, тусдаа, ээлжлэн", "Together, apart, alternating"),
          ("Хамт байх хүмүүсийг блок болгоно. Тусдаа байх хүмүүсийг завсарт нь оруулна эсвэл бүгдээс хасна.", "Glue those who stay together. Put those who stay apart into gaps, or subtract from all."),
          ("Нөхцөлтэй эгнээг блок, завсар, хасалтын аргаар тоолох.", "Count rows with a condition by gluing, by gaps and by subtracting."),
          ("Хамт: блок болгож, дотоод дарааллаар үржүүлнэ. Тусдаа: бүгдээс хамт байхыг хасна.", "Together: glue, then multiply by the inner orders. Apart: all minus together."))


@FF.kind("reverse", 1, [(5,), (6,), (7,)])
def _(n):
    v = rows(n, lambda p: near(p, 0, 1))
    assert v == 2 * fa(n - 1)
    chk = lambda k: (f"${k}$ хүнтэй бол $2 \\cdot {k-1}! = {big(2*fa(k-1))}$ арга гарна.", f"With ${k}$ people there are $2 \\cdot {k-1}! = {big(2*fa(k-1))}$ ways.")
    return P(f"Хэсэг хүн эгнээнд зогсоход Ану, Бат хоёр зэрэгцэж байх арга яг ${v}$ байжээ. Ану, Батыг оролцуулаад эгнээнд нийт хэдэн хүн байгаа вэ?", f"Some people stand in a row, and there are exactly ${v}$ ways in which Anu and Bat are next to each other. How many people are in the row, with Anu and Bat?", N(n),
             ws((n - 1, "block-missed", (f"${n-1}$ бол нэгжийн тоо. Нэг нэгжид Ану, Бат хоёр хоёулаа бий.", f"${n-1}$ is the number of units. One unit holds both Anu and Bat.")), (n + 1, "test-it", chk(n + 1)), (n - 2, "without-pair", ("Энэ нь Ану, Батаас бусад хүний тоо.", "That is the number of people other than Anu and Bat."))),
             (f"$n$ хүн байвал $2 \\cdot (n-1)! = {v}$, эндээс $(n-1)! = {v//2} = {n-1}!$ буюу $n = {n}$.", f"With $n$ people $2 \\cdot (n-1)! = {v}$, so $(n-1)! = {v//2} = {n-1}!$ and $n = {n}$."),
             ("Ану, Батыг нэг блок болгоод томьёогоо $n$-ээр бичээрэй.", "Glue Anu and Bat into a block and write the count with $n$."), [f"Eq(2*factorial({n-1}), {v})"])


@FF.kind("figure", 2, [(2, 3), (2, 4), (3, 2)])
def _(r, c):
    n = r * c
    v = rows(n, lambda p: p.index(0) // c == p.index(1) // c)
    assert v == r * c * (c - 1) * fa(n - 2)
    return P(f"Зурагт анги дахь ${n}$ сандлын байрлалыг үзүүлэв. Сандал бүр өөр. ${n}$ сурагч бүгд сууна. Ану, Бат хоёр зурагт хэвтээ нэг эгнээнд сууна, зэрэгцэх албагүй. Хэдэн өөр суулт байх вэ?", f"The figure shows how ${n}$ chairs stand in a classroom. The chairs are all different. ${n}$ students take all the chairs. Anu and Bat sit in the same horizontal row of the figure, but they need not be neighbours. How many seatings are there?", N(v),
             ws((v // r, "one-case", ("Зөвхөн нэг эгнээг тооцжээ. Тэд аль ч эгнээнд сууж болно.", "Only one of the rows was counted. They may sit in any of them.")), (fa(n), "no-condition"), (fa(n) - v, "opposite", ("Энэ нь Ану, Бат өөр эгнээнд суух тохиолдол.", "That is when Anu and Bat sit in different rows.")), (v // 2, "swap")),
             (f"Ануд ${n}$ сандал, Батад тэр эгнээний үлдсэн ${c-1}$ сандал, бусдад ${n-2}!$ арга бий: ${n} \\cdot {c-1} \\cdot {n-2}! = {big(v)}$.", f"Anu has ${n}$ chairs, Bat has the other ${c-1}$ in that row, and the rest sit in ${n-2}!$ ways: ${n} \\cdot {c-1} \\cdot {n-2}! = {big(v)}$."),
             ("Эхлээд Ануг, дараа нь Батыг суулгаарай.", "Seat Anu first and then Bat."), [f"Eq({n}*{c-1}*factorial({n-2}), {v})"], fig=seats([[""] * c] * r, height=60 * r + 20))


@FF.kind("figure", 2, [(6, 1), (6, 2), (7, 2)])
def _(n, g):
    v = rows(n, lambda p: abs(p.index(0) - p.index(1)) == g + 1)
    pl = n - g - 1
    assert v == 2 * pl * fa(n - 2)
    lab = [""] * n
    lab[1], lab[2 + g] = AN, BT
    return P(f"${n}$ хүн эгнээнд зогсоно. Ану, Бат хоёрын хооронд яг ${g}$ хүн зогсоно. Зурагт нэг жишээг үзүүлэв: А нь Ану, Б нь Бат. Хэдэн өөр эгнээ байх вэ?", f"${n}$ people stand in a row with exactly ${g}$ {'person' if g == 1 else 'people'} between Anu and Bat. The figure shows one example: A is Anu and B is Bat. How many different rows are there?", N(v),
             ws((v // 2, "swap"), (2 * fa(n - 2), "one-case", ("Зөвхөн зурагт үзүүлсэн хоёр байрыг тооцжээ. Хосыг эгнээний дагуу шилжүүлж болно.", "Only the two places in the figure were used. The pair can slide along the row.")), (2 * fa(n - 1), "adjacent", ("Энэ нь Ану, Бат зэрэгцэж зогсох тохиолдлын тоо.", "That is the number of rows with Anu and Bat side by side.")), (fa(n), "no-condition")),
             (f"Хос байрыг ${pl}$ янзаар авна, Ану, Бат $2$ янзаар, бусад ${n-2}!$ янзаар зогсоно: ${pl} \\cdot 2 \\cdot {n-2}! = {v}$.", f"The pair of places can be taken in ${pl}$ ways, Anu and Bat stand in $2$ ways and the others in ${n-2}!$: ${pl} \\cdot 2 \\cdot {n-2}! = {v}$."),
             ("Зүүн талынх нь хэд дэх байранд зогсож болох вэ?", "In what places can the left one of the two stand?"), [f"Eq({pl}*2*factorial({n-2}), {v})"], fig=slots(lab))


@FF.kind("multi-step", 2, [(5,), (6,), (7,)])
def _(n):
    three = lambda p: max(map(p.index, (0, 1, 2))) - min(map(p.index, (0, 1, 2))) == 2
    v = rows(n, lambda p: not three(p))
    tog = 6 * fa(n - 2)
    assert v == fa(n) - tog
    none = fa(n - 3) * perm(n - 2, 3)
    return P(f"${n}$ сурагч эгнээнд зогсоно. Ану, Бат, Сараа гурав гурвуулаа зэрэгцэж болохгүй, харин хоёр нь зэрэгцэж болно. Хэдэн өөр эгнээ байх вэ?", f"${n}$ students stand in a row. Anu, Bat and Saraa may not all three stand side by side, but two of them may. How many different rows are there?", N(v),
             ws((tog, "opposite", ("Энэ нь гурвуулаа зэрэгцсэн эгнээний тоо.", "That is the number of rows with all three side by side.")), (fa(n) - fa(n - 2), "inside", ("Гурвын доторх $3!$ дарааллыг тооцоогүй байна.", "The $3!$ orders inside the group of three were left out.")), (none, "too-strict", ("Аль ч хоёр нь зэрэгцэхгүй гэж тоолжээ. Хоёр нь зэрэгцэж болно.", "That lets no two of them stand together. Two of them may.")), (fa(n), "no-condition")),
             (f"Бүгд ${n}! = {fa(n)}$. Гурвуулаа хамт ${n-2}! \\cdot 3! = {tog}$. ${fa(n)} - {tog} = {v}$.", f"In all ${n}! = {fa(n)}$. All three together: ${n-2}! \\cdot 3! = {tog}$. ${fa(n)} - {tog} = {v}$."),
             ("Гурвуулаа зэрэгцсэн эгнээг бүх эгнээнээс хасаарай.", "Subtract the rows with all three side by side from all rows."), [f"Eq(factorial({n})-factorial({n-2})*factorial(3), {v})"])


@FF.kind("multi-step", 3, [(4, 2), (4, 3), (5, 2)])
def _(a, c):
    n = a + c
    v = rows(n, lambda p: all(p[i] >= c or p[i + 1] >= c for i in range(n - 1)))
    assert v == fa(a) * perm(a + 1, c)
    tog = fa(a + 1) * fa(c)
    return P(f"${a}$ том хүн, ${c}$ хүүхэд эгнээнд зогсоно. Аль ч хоёр хүүхэд зэрэгцэхгүй. Хэдэн өөр эгнээ байх вэ?", f"${a}$ adults and ${c}$ children stand in a row, and no two children stand next to each other. How many different rows are there?", N(v),
             ws(*([(fa(n) - tog, "too-weak", ("Хүүхдүүд бүгд хамт байхыг л хасчээ. Хоёр хүүхэд зэрэгцсэн эгнээ үлдсэн байна.", "Only the rows with all children together were removed. Rows with two of them side by side are still there."))] if c > 2 else []), (tog, "glued"), (fa(a) * perm(a, c), "gap-missed", (f"${a}$ том хүний эгнээнд захыг оролцуулаад ${a+1}$ завсар бий.", f"A row of ${a}$ adults has ${a+1}$ gaps, with the ends.")), (fa(n), "no-condition")),
             (f"Том хүмүүс ${a}!$ янзаар зогсоно. Хүүхдүүд ${a+1}$ завсраас өөр өөрийг эзэлнэ: ${a}! \\cdot {dn(a+1, c)} = {v}$.", f"The adults stand in ${a}!$ ways. The children take different gaps out of ${a+1}$: ${a}! \\cdot {dn(a+1, c)} = {v}$."),
             ("Эхлээд том хүмүүсийг зогсоож, хүүхдүүдийг завсраар нь оруулаарай.", "Let the adults stand first, then put the children into the gaps."), [f"Eq(factorial({a})*{fall(a+1, c)}, {v})"])


@FF.kind("multi-step", 3, [(3,), (2,), (4,)])
def _(k):
    n = 2 * k
    alt = lambda p: all((p[i] + p[i + 1]) % 2 for i in range(n - 1))
    v = rows(n, lambda p: alt(p) and near(p, 0, 1))
    al = 2 * fa(k) ** 2
    assert v == 2 * (n - 1) * fa(k - 1) ** 2 and al == rows(n, alt)
    return P(f"${k}$ хүү, ${k}$ охин эгнээнд ээлжлэн зогсоно. Охидын нэг Ану, хөвгүүдийн нэг Бат хоёр заавал зэрэгцэж зогсоно. Хэдэн өөр эгнээ байх вэ?", f"${k}$ boys and ${k}$ girls stand in a row, boys and girls alternately. One of the girls, Anu, and one of the boys, Bat, must stand next to each other. How many different rows are there?", N(v),
             ws((al, "no-condition", ("Ану, Бат зэрэгцэх нөхцөлийг тооцоогүй байна.", "The condition that Anu and Bat are neighbours was not used.")), (v // 2, "one-pattern", ("Эгнээ хүүгээр ч, охиноор ч эхэлж болно. Зөвхөн нэгийг нь тооцжээ.", "The row may begin with a boy or with a girl. Only one of these was counted.")), (2 * fa(n - 1), "no-alternation", ("Ээлжлэх нөхцөлийг тооцоогүй байна.", "The condition that boys and girls alternate was not used."))),
             (f"Эхний хүн хүү эсвэл охин: $2$. Зэрэгцэх хос байр ${n-1}$. Бусад хүү, охид ${k-1}! \\cdot {k-1}!$. Нийт $2 \\cdot {n-1} \\cdot {k-1}! \\cdot {k-1}! = {v}$.", f"The row begins with a boy or a girl: $2$. There are ${n-1}$ pairs of neighbouring places. The other boys and girls: ${k-1}! \\cdot {k-1}!$. In all $2 \\cdot {n-1} \\cdot {k-1}! \\cdot {k-1}! = {v}$."),
             ("Эхэнд охин, хөвгүүний аль нь зогсохыг тогтоогоод Ану, Бат хаана зогсож болохыг тоолоорой.", "Fix who begins, then count the places where Anu and Bat can stand."), [f"Eq(2*{n-1}*factorial({k-1})**2, {v})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг ол", "Find the mistake"),
         ("Бодолт бүрд нэг алдаа бий. Алдааг олоод зөв хариуг бичээрэй.", "Each solution has one mistake. Find it and write the right answer."),
         ("Бусдын тооллоос алдааг олж засах.", "Find and correct the mistake in somebody else's count."),
         ("Жижиг тоо авч жагсаагаад бодолтыг шалгаж болно.", "You can test a method by listing a small case."))


@G.kind("find-the-mistake", 1, [(4, 3), (5, 3), (3, 2)])
def _(a, b):
    n, t = a + b, fa(a) + fa(b)
    v = fa(n) // t
    assert v * t == fa(n)
    sm = f"{a}! + {b}!"
    return P(f"Болд ${sm} = {n}!$ гэж бичжээ. Энэ нь буруу. Үнэндээ ${n}!$ нь ${sm}$ нийлбэрээс хэд дахин их вэ?", f"Bold wrote ${sm} = {n}!$. This is wrong. How many times as large as the sum ${sm}$ is ${n}!$ really?", N(v),
             ws((1, "pupil"), (fa(n) // fa(a), "one-term", (f"Зөвхөн ${a}!$-д хуваажээ. Нийлбэрт ${b}!$ бас бий.", f"That divides by ${a}!$ only. The sum contains ${b}!$ too.")), (fa(n) - t, "difference", ("Энэ нь хоёр тооны ялгавар. Ногдворыг асуусан.", "That is the difference. The question asks for the quotient."))),
             (f"${sm} = {fa(a)} + {fa(b)} = {t}$, ${n}! = {big(fa(n))}$. ${big(fa(n))} : {t} = {v}$. Факториалыг энгийн тоо шиг нэмж болохгүй.", f"${sm} = {fa(a)} + {fa(b)} = {t}$ and ${n}! = {big(fa(n))}$. ${big(fa(n))} : {t} = {v}$. Factorials do not add like plain numbers."),
             ("Факториал бүрийг тус тусад нь бодоорой.", "Work out each factorial on its own."), [f"Eq(factorial({n})/(factorial({a})+factorial({b})), {v})"])


@G.kind("find-the-mistake", 2, [("AABABC",), ("BAACABA",), ("ABABCBA",)])
def _(t):
    n, k = len(t), cnt(t)
    v = len(words(t))
    b = fa(n) // prod(k)
    return P(f"{CARDS[0]} Сараа бүх картыг эгнүүлэх аргын тоог $\\frac{{{n}!}}{{{' \\cdot '.join(map(str, k))}}} = {b}$ гэж олов. Алдааг засаж, зөв тоог бичээрэй.", f"{CARDS[1]} For the number of ways to put all the cards in a row Saraa found $\\frac{{{n}!}}{{{' \\cdot '.join(map(str, k))}}} = {b}$. Correct the mistake and write the right number.", N(v),
             ws((b, "pupil"), (fa(n), "all-different"), (fa(n) // fa(sum(k)), "one-group", ("$A$, $B$ картуудыг хоорондоо ижил мэт тоолжээ.", "The cards $A$ and $B$ were treated as alike."))),
             (f"Ижил картын тооны факториалд хуваана: $\\frac{{{n}!}}{{{under(t)}}} = {v}$.", f"Divide by the factorials of the numbers of equal cards: $\\frac{{{n}!}}{{{under(t)}}} = {v}$."),
             (f"${max(k)}$ ижил карт хоорондоо хэдэн янзаар байраа солих вэ?", f"In how many ways can ${max(k)}$ equal cards change places?"), [f"Eq(factorial({n})/({'*'.join(f'factorial({x})' for x in k)}), {v})"], fig=slots(list(t)))


@G.kind("find-the-mistake", 2, [(5,), (6,), (7,)])
def _(n):
    v = fa(n)
    assert v == rows(n)
    return P(f"Эргэдэг тоглоомын ${n}$ суудал $1$-ээс ${n}$ хүртэл дугаартай, дугаар бүр өөр төрлийн амьтан. ${n}$ хүүхэд бүгд сууна. Тэмүүлэн «Тойрог болохоор ${n-1}! = {fa(n-1)}$ арга» гэв. Алдааг засаж, зөв тоог бичээрэй.", f"The ${n}$ seats of a merry-go-round are numbered from $1$ to ${n}$, and every number is a different animal. ${n}$ children take all the seats. Temuulen says: “It is a circle, so there are ${n-1}! = {fa(n-1)}$ ways.” Correct the mistake and write the right number.", N(v),
             ws((fa(n - 1), "pupil"), (fa(n - 1) // 2, "flip", ("Тойрог гэдэг нь хуваах шалтгаан биш. Энд суудлууд ялгаатай.", "A circle alone is no reason to divide. Here the seats are different.")), (n ** n, "reuse", ("Нэг суудалд хэд хэдэн хүүхэд сууж болно гэж тооцжээ.", "That lets several children share one seat."))),
             (f"Суудлууд дугаартай тул бүгд нэг суудлаар шилжвэл өөр суулт гарна. ${n}! = {v}$.", f"The seats are numbered, so moving everybody on by one seat gives a new seating. ${n}! = {v}$."),
             ("Хүүхдүүд бүгд нэг суудлаар шилжвэл хэн юун дээр суух нь өөрчлөгдөх үү?", "If all the children move on by one seat, does anyone ride another animal?"), [f"Eq(factorial({n}), {v})"])


@G.kind("find-the-mistake", 2, [(5,), (6,), (8,)])
def _(n):
    v = rows(n, lambda p: not near(p, 0, 1))
    b = fa(n) - fa(n - 1)
    assert v == fa(n) - 2 * fa(n - 1)
    return P(f"${n}$ дуучин эгнээнд зогсоно, Ану, Бат хоёр зэрэгцэхгүй. Оюун ${n}! - {n-1}! = {big(b)}$ эгнээ байна гэв. Алдааг засаж, зөв тоог бичээрэй.", f"${n}$ singers stand in a row, and Anu and Bat are not next to each other. Oyun says there are ${n}! - {n-1}! = {big(b)}$ rows. Correct the mistake and write the right number.", N(v),
             ws((b, "pupil"), (2 * fa(n - 1), "opposite", ("Энэ нь Ану, Бат зэрэгцсэн эгнээний тоо.", "That is the number of rows with Anu and Bat side by side.")), (fa(n), "no-condition")),
             (f"Зэрэгцсэн үед Ану, Бат $2$ янзаар зогсоно. ${n}! - 2 \\cdot {n-1}! = {big(v)}$.", f"When they are side by side, Anu and Bat can stand in $2$ orders. ${n}! - 2 \\cdot {n-1}! = {big(v)}$."),
             ("Ану, Бат хоёрын блок дотор хэдэн дараалал байх вэ?", "How many orders are there inside the block of Anu and Bat?"), [f"Eq(factorial({n})-2*factorial({n-1}), {v})"])


@G.kind("find-the-mistake", 3, [("AABC",), ("AABB",), ("AAAB",)])
def _(t):
    n = len(t)
    v = len({p for p in permutations(t, 2)})
    d = 12 // prod(map(fa, cnt(t)))
    lst = ",\\ ".join(sorted("".join(p) for p in set(permutations(t, 2))))
    br = [(None, a, [(None, b) for j, b in enumerate(t) if j != i]) for i, a in enumerate(t)]
    return P(f"${',\\ '.join(t)}$ гэсэн дөрвөн картаас хоёрыг дараалан сугалж, зүүнээс баруун тийш тавина. Ижил үсэгтэй картууд ялгагдахгүй. Номин зурагт үзүүлсэн модыг зурж, мөчрийн үзүүрийг тоолоод $12$ өөр үг гарна гэв. Алдааг засаж, хоёр үсэгтэй хэдэн өөр үг гарахыг бичээрэй. Утгагүй үг ч байж болно.", f"Two of the four cards ${',\\ '.join(t)}$ are drawn one after the other and laid down from left to right. Cards with the same letter look alike. Nomin drew the tree in the figure, counted the ends of the branches and said there are $12$ different words. Correct the mistake and write how many different two-letter words there are. The words need not have a meaning.", N(v),
             ws((12, "pupil"), (d, "formula", ("Бүх картыг хэрэглээгүй тул ижил картын факториалд хуваах дүрэм энд таарахгүй. Үгсийг жагсаагаарай.", "Not all cards are used, so dividing by the factorials of equal cards does not work here. List the words.")), (16, "reuse", ("Нэг картыг хоёр удаа хэрэглэжээ.", "That uses one card twice."))),
             (f"Модны хэд хэдэн үзүүр ижил үг өгнө. Ялгаатай үгс: ${lst}$. Нийт ${v}$.", f"Several ends of the tree give the same word. The different words are ${lst}$. There are ${v}$."),
             ("Мод дээрх үгсийг уншаад давхардсаныг нь нэг удаа бичээрэй.", "Read the words off the tree and write each one only once."), [f"Eq({len(lst.split(','))}, {v})", "Eq(4*3, 12)"], fig=tree(br, height=330))


@G.kind("find-the-mistake", 3, [(5,), (6,), (8,)])
def _(n):
    a = n - 3
    v = rows(n, lambda p: all(p[i] > 2 or p[i + 1] > 2 for i in range(n - 1)))
    tog = 6 * fa(n - 2)
    b = fa(n) - tog
    assert v == fa(a) * perm(a + 1, 3)
    return P(f"Тавиурт ялгаатай ${n}$ ном эгнүүлнэ, $3$ нь улаан. Аль ч хоёр улаан ном зэрэгцэхгүй. Ганаа ${n}! - {n-2}! \\cdot 3! = {big(b)}$ гэж бодов. Алдааг засаж, зөв тоог бичээрэй.", f"${n}$ different books go in a row on a shelf, and $3$ of them are red. No two red books may be next to each other. Ganaa worked out ${n}! - {n-2}! \\cdot 3! = {big(b)}$. Correct the mistake and write the right number.", N(v),
             ws((b, "pupil", ("Ганаа гурван улаан ном бүгд хамт байхыг л хассан. Хоёр нь зэрэгцсэн эгнээ үлджээ.", "Ganaa removed only the rows with all three red books together. Rows with two of them side by side remain.")), (tog, "glued", ("Энэ нь гурван улаан ном бүгд хамт байх эгнээний тоо.", "That is the number of rows with all three red books together.")), (fa(n), "no-condition"), *([(fa(a) * perm(a, 3), "gap-missed", (f"${a}$ номын эгнээнд захыг оролцуулаад ${a+1}$ завсар бий.", f"A row of ${a}$ books has ${a+1}$ gaps, with the ends."))] if a > 2 else [])),
             (f"Бусад ${a}$ ном ${a}!$ янзаар байрлаж, ${a+1}$ завсар үүсгэнэ. Улаан номнууд өөр өөр завсарт орно: ${a}! \\cdot {dn(a+1, 3)} = {big(v)}$.", f"The other ${a}$ books stand in ${a}!$ ways and leave ${a+1}$ gaps. The red books go into different gaps: ${a}! \\cdot {dn(a+1, 3)} = {big(v)}$."),
             ("Хасалтын дараа хоёр улаан ном зэрэгцсэн эгнээ үлдсэн үү?", "After the subtraction, are there still rows with two red books side by side?"), [f"Eq(factorial({a})*{fall(a+1, 3)}, {v})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Хосолсон бодлого", "Mixed problems"),
         ("Хамгийн хатуу нөхцөлөөс эхлээрэй. Нэг бодлогод хэд хэдэн арга хэрэглэнэ.", "Begin with the strictest condition. One problem may need several tools."),
         ("Хэд хэдэн нөхцөлтэй байрлуулалтыг алхам алхмаар тоолох.", "Count arrangements with several conditions, step by step."),
         ("Хамгийн хатуу нөхцөлтэйг эхэлж байрлуулаад, үлдсэнийг нь дараа нь байрлуулна.", "Place what has the strictest condition first and the rest after it."))


@H.kind("figure", 2, [(5, 2, 5), (4, 3, 5), (5, 3, 7)])
def _(p, d, s):
    v = sum(1 for q in permutations(range(s), p) if 0 in q[:d])  # q[i] = the seat of person i; 0 is the driver's seat
    assert v == d * perm(s - 1, p - 1)
    D_ = ("Ж", "D")
    lay = [[D_, ""], ["", "", ""]] if s == 5 else [[D_, ""], ["", ""], ["", "", ""]]
    return P(f"Зурагт ${s}$ суудалтай машиныг дээрээс нь үзүүлэв, Ж нь жолоочийн суудал. ${p}$ найз хамт явна, тэдний ${d}$ нь жолооны үнэмлэхтэй. Машиныг үнэмлэхтэй хүн барина. Тэд машинд хэдэн янзаар сууж болох вэ?", f"The figure shows a car with ${s}$ seats from above; D is the driver's seat. ${p}$ friends travel together, and ${d}$ of them have a driving licence. Somebody with a licence must drive. In how many ways can they sit in the car?", N(v),
             ws((perm(s, p), "no-condition", ("Хэн ч жолоо барьж болно, эсвэл жолоочийн суудал хоосон байж болно гэж тооцжээ." if p < s else "Хэн ч жолоо барьж болно гэж тооцжээ.", "That lets anybody drive or leaves the driver's seat empty." if p < s else "That lets anybody drive.")), (perm(s - 1, p - 1), "one-case", (f"Жолоочоор ${d}$ хүний аль нэг нь сууж болохыг тооцоогүй байна.", f"The ${d}$ possible drivers were not counted.")), (d * perm(s, p), "driver-twice", ("Жолоочийг суулгасны дараа нэг хүн, нэг суудал цөөрнө.", "Once the driver sits, there is one person and one seat fewer."))),
             (f"Жолооч ${d}$ янзаар. Үлдсэн ${p-1}$ хүн ${s-1}$ суудалд ${dn(s-1, p-1)}$ янзаар сууна. ${d} \\cdot {perm(s-1, p-1)} = {v}$.", f"There are ${d}$ choices for the driver. The other ${p-1}$ people take the ${s-1}$ other seats in ${dn(s-1, p-1)}$ ways. ${d} \\cdot {perm(s-1, p-1)} = {v}$."),
             ("Жолоочийн суудлаас эхлээрэй.", "Begin with the driver's seat."), [f"Eq({d}*{fall(s-1, p-1)}, {v})"], fig=seats(lay, height=60 * len(lay) + 20))


@H.kind("figure", 3, [(3, 1, 1), (3, 2, 1), (4, 2, 1)])
def _(c, a, b):
    n = 2 * c
    v = rows(n, lambda p: all(p.index(i) < c for i in range(a)) and all(p.index(i) >= c for i in range(a, a + b)))
    r = n - a - b
    assert v == perm(c, a) * perm(c, b) * fa(r)
    who = {1: ("нэг", "one"), 2: ("хоёр", "two")}
    return P(f"Галт тэрэгний тасалгаанд ${c}$ суудалтай хоёр эгнээ харалдаа байна. Зургийн дээд эгнээ явах чиглэл рүү, доод эгнээ эсрэг тийш харна. ${n}$ зорчигчийн {who[a][0]} нь зөвхөн явах чиглэл рүү, өөр {who[b][0]} нь зөвхөн эсрэг тийш харж сууна, бусдад хамаагүй. Тэд бүх суудалд хэдэн янзаар сууж болох вэ?", f"In a train compartment two rows of ${c}$ seats face each other. The upper row in the figure faces forwards and the lower row faces backwards. Of ${n}$ passengers {who[a][1]} will sit only facing forwards, another {who[b][1]} only facing backwards, and the rest do not mind. In how many ways can they take all the seats?", N(v),
             ws((fa(n), "no-condition"), (perm(c, a) * perm(c, b), "rest-missed", (f"Бусад ${r}$ зорчигчийг суулгаагүй байна.", f"The other ${r}$ passengers have not been seated.")), (2 * v, "doubled", ("Чиглэл бүрийн эгнээ тогтсон тул хоёр эгнээг солихгүй, $2$-оор үржүүлэхгүй.", "Each direction has its own row, so the rows are not swapped. Do not multiply by $2$."))),
             (f"Явах чиглэл рүү харахыг хүссэн нь ${dn(c, a)}$, эсрэг тийш харахыг хүссэн нь ${dn(c, b)}$, бусад нь ${r}!$ янзаар сууна. ${perm(c, a)} \\cdot {perm(c, b)} \\cdot {fa(r)} = {v}$.", f"Those who want to face forwards sit in ${dn(c, a)}$ ways, those who want to face backwards in ${dn(c, b)}$ and the rest in ${r}!$. ${perm(c, a)} \\cdot {perm(c, b)} \\cdot {fa(r)} = {v}$."),
             ("Хүсэлттэй зорчигчдыг эхэлж суулгаарай.", "Seat the passengers with a wish first."), [f"Eq({fall(c, a)}*{fall(c, b)}*factorial({r}), {v})"], fig=seats([[""] * c] * 2, height=130))


@H.kind("multi-step", 3, [(6,), (7,), (8,)])
def _(n):
    ends = lambda p: {p[0], p[-1]} == {0, 1}
    v = rows(n, lambda p: ends(p) and not near(p, 2, 3))
    m = n - 2
    assert v == 2 * (fa(m) - 2 * fa(m - 1))
    return P(f"Тоглолтын жагсаалтад өөр өөр ${n}$ дуу бий. Хамгийн алдартай хоёр дууны нэгээр нь эхэлж, нөгөөгөөр нь төгсгөнө. Үлдсэн дуунуудын хоёр нь удаан, тэр хоёрыг дараалуулж дуулахгүй. Жагсаалтыг хэдэн янзаар зохиож болох вэ?", f"A concert has ${n}$ different songs. It opens with one of the two most famous songs and closes with the other. Two of the remaining songs are slow, and they may not be sung one right after the other. In how many ways can the programme be ordered?", N(v),
             ws((2 * fa(m), "one-condition", ("Удаан хоёр дууны нөхцөлийг тооцоогүй байна.", "The condition on the two slow songs was not used.")), (v // 2, "ends-swap", ("Алдартай хоёр дууны аль нь ч эхэнд байж болно.", "Either of the two famous songs may come first.")), (fa(n) - 2 * fa(n - 1), "one-condition", ("Эхний ба сүүлийн дууны нөхцөлийг тооцоогүй байна.", "The condition on the first and last song was not used.")), (4 * fa(m - 1), "opposite", ("Энэ нь удаан хоёр дуу дараалсан жагсаалтын тоо.", "That is the number of programmes with the two slow songs in a row."))),
             (f"Захын дуу $2$ янзаар. Дундах ${m}$ дуу: ${m}! - 2 \\cdot {m-1}! = {fa(m)-2*fa(m-1)}$. $2 \\cdot {fa(m)-2*fa(m-1)} = {v}$.", f"The first and last songs: $2$ ways. The ${m}$ songs in the middle: ${m}! - 2 \\cdot {m-1}! = {fa(m)-2*fa(m-1)}$. $2 \\cdot {fa(m)-2*fa(m-1)} = {v}$."),
             ("Хоёр захыг байрлуулаад, дундах дуунуудыг тусад нь тоолоорой.", "Fix the two ends, then count the songs in the middle on their own."), [f"Eq(2*(factorial({m})-2*factorial({m-1})), {v})"])


@H.kind("reverse", 3, [(2,), (3,), (4,)])
def _(k):
    n = 2 * k + 2
    q = lambda m: Q(fa(m) - 2 * fa(m - 1), 2 * fa(m - 1))
    assert q(n) == k and [m for m in range(3, 30) if q(m) == k] == [n]
    if n <= 8:
        t = rows(n, lambda p: near(p, 0, 1))
        assert fa(n) - t == k * t
    chk = lambda m: (f"${m}$ хүнтэй бол ${rat(q(m))}$ дахин олон болно.", f"With ${m}$ people it would be ${rat(q(m))}$ times as many.")
    return P(f"Ану, Бат хоёр бусад хүмүүсийн хамт эгнээнд зогсоно. Тэр хоёр зэрэгцэхгүй эгнээний тоо зэрэгцсэн эгнээний тооноос ${k}$ дахин олон. Эгнээнд нийт хэдэн хүн байгаа вэ?", f"Anu and Bat stand in a row with some other people. There are ${k}$ times as many rows in which the two are not neighbours as rows in which they are neighbours. How many people are in the row altogether?", N(n),
             ws((2 * k, "total-ratio", (f"Бүх эгнээг зэрэгцсэн эгнээнээс ${k}$ дахин олон гэж авчээ. Харьцааг зэрэгцээгүй эгнээгээр өгсөн.", f"That takes all rows to be ${k}$ times the rows with neighbours. The ratio is given for the rows where they are not neighbours.")), (2 * k + 1, "test-it", chk(2 * k + 1)), (2 * k + 3, "test-it", chk(2 * k + 3))),
             (f"Зэрэгцсэн нь $2 \\cdot (n-1)!$. Бүх эгнээ түүнээс ${k+1}$ дахин олон: $n! = {k+1} \\cdot 2 \\cdot (n-1)!$, эндээс $n = {n}$.", f"There are $2 \\cdot (n-1)!$ rows with neighbours. All rows are ${k+1}$ times as many: $n! = {k+1} \\cdot 2 \\cdot (n-1)!$, so $n = {n}$."),
             ("Бүх эгнээ зэрэгцсэн эгнээнээс хэд дахин олон бэ?", "How many times as many are all the rows as the rows with neighbours?"), [f"Eq(factorial({n})-2*factorial({n-1}), {k}*2*factorial({n-1}))"])


@H.kind("figure", 3, [(4, ((1, 2),)), (5, ((0, 3),)), (4, ((2, 0), (2, 3)))])
def _(n, bad):
    v = rows(n, lambda p: all(p[i] != j for i, j in bad))
    b = len(bad)
    assert v == fa(n) - b * fa(n - 1)
    return P(f"Зурагт ${n}$ мөр, ${n}$ баганатай самбар байна. Ижил ${n}$ чулууг мөр бүрд яг нэг, багана бүрд яг нэг байхаар тавина. × тэмдэгтэй нүдэнд тавьж болохгүй. Хэдэн янзаар тавьж болох вэ?", f"The board in the figure has ${n}$ rows and ${n}$ columns. ${n}$ equal counters are placed so that every row and every column holds exactly one. The squares marked × may not be used. In how many ways can this be done?", N(v),
             ws((fa(n), "no-condition", ("× тэмдэгтэй нүдийг тооцоогүй байна.", "The squares marked × were not taken into account.")), (b * fa(n - 1), "opposite", ("Энэ нь × тэмдэгтэй нүдэнд чулуу байх тохиолдлын тоо.", "That is the number of cases with a counter on a square marked ×.")), (v * fa(n), "all-different", ("Чулуунууд ижил тул хоорондоо байраа солиход юу ч өөрчлөгдөхгүй.", "The counters are equal, so swapping them changes nothing.")), (fa(n - 1), "one-row", ("Нэг мөрийг орхижээ. Мөр бүрд чулуу тавина.", "One row was left out. Every row gets a counter."))),
             (f"Мөр бүрийн чулууны багана өөр байх тул ${n}! = {fa(n)}$ арга. × дээр чулуутай нь ${str(b) + ' ' + chr(92) + 'cdot ' if b > 1 else ''}{n-1}! = {b*fa(n-1)}$. ${fa(n)} - {b*fa(n-1)} = {v}$.", f"The counters of the rows stand in different columns: ${n}! = {fa(n)}$ ways. With a counter on × there are ${str(b) + ' ' + chr(92) + 'cdot ' if b > 1 else ''}{n-1}! = {b*fa(n-1)}$. ${fa(n)} - {b*fa(n-1)} = {v}$."),
             ("Мөр бүрийн чулуу хэд дэх баганад байгааг дараалан бичвэл юу гарах вэ?", "Write down the column of the counter in each row, one after another. What do you get?"), [f"Eq(factorial({n})-{b}*factorial({n-1}), {v})"], fig=board(n, bad))


@H.kind("multi-step", 3, [(4, 2), (5, 3), (5, 2)])
def _(a, c):
    n = a + c
    v = rings(n, lambda p: all(p[i] < a or p[i - 1] < a for i in range(n)))
    assert v == fa(a - 1) * perm(a, c)
    return P(f"${a}$ том хүн, ${c}$ хүүхэд дугуй ширээ тойрон сууна. Аль ч хоёр хүүхэд зэрэгцэхгүй. Эргүүлэхэд давхцах суултыг нэг гэж үзвэл хэдэн өөр суулт байх вэ?", f"${a}$ adults and ${c}$ children sit round a table, and no two children sit next to each other. Seatings that match after turning are the same. How many different seatings are there?", N(v),
             ws((fa(a - 1) * perm(a + 1, c), "gap-extra", (f"Тойрогт зах байхгүй. ${a}$ хүний хооронд ${a}$ завсар бий.", f"A circle has no ends. Between ${a}$ people there are ${a}$ gaps.")), (fa(a) * perm(a, c), "as-row", ("Том хүмүүсийг эгнээ шиг тоолжээ.", "The adults were counted as a row.")), (fa(a) * fa(c), "glued", ("Энэ нь хүүхдүүд бүгд зэрэгцэж суух аргын тоо.", "That is the number of ways with all the children side by side.")), (fa(n - 1), "no-condition")),
             (f"Том хүмүүс ${a-1}!$ янзаар сууж, ${a}$ завсар үүснэ. Хүүхдүүд ${dn(a, c)}$ янзаар орно. ${a-1}! \\cdot {dn(a, c)} = {v}$.", f"The adults sit in ${a-1}!$ ways and leave ${a}$ gaps. The children take gaps in ${dn(a, c)}$ ways. ${a-1}! \\cdot {dn(a, c)} = {v}$."),
             ("Том хүмүүсийг эхэлж суулгаад завсрыг тоолоорой.", "Seat the adults first and count the gaps."), [f"Eq(factorial({a-1})*{fall(a, c)}, {v})"])


@H.kind("figure", 3, [("258", 4), ("1379", 5), ("046", 5)])
def _(ks, m):
    k = len(ks)
    v = sum(1 for p in product(ks, repeat=m) if set(p) == set(ks))
    pad = [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"], ["0"]]
    sh = {(i, j) for i, r in enumerate(pad) for j, x in enumerate(r) if x in ks}
    assert len(sh) == k
    if m == k + 1:
        one = fa(m) // 2
        assert v == k * one
        wr = [(k ** m, "some-missing", ("Зарим товчийг огт дараагүй кодыг мөн тоолжээ.", "Codes that miss one of the keys were counted too.")), (one, "one-case", ("Аль цифр хоёр удаа орохыг тогтсон гэж үзжээ.", "That takes it as known which digit is used twice.")), (fa(m), "all-different", ("Кодод хоёр ижил цифр байгаа, түүнийг ялгаатай мэт тоолжээ.", "The code has two equal digits, and they were counted as different."))]
        why = (f"Нэг цифр хоёр удаа орно, ${k}$ сонголттой. Байрлуулалт $\\frac{{{m}!}}{{2!}} = {one}$. ${k} \\cdot {one} = {v}$.", f"One digit is used twice: ${k}$ choices. There are $\\frac{{{m}!}}{{2!}} = {one}$ arrangements. ${k} \\cdot {one} = {v}$.")
        ck = f"Eq({k}*factorial({m})/2, {v})"
    else:
        assert v == 3 * 20 + 3 * 30
        wr = [(k ** m, "some-missing", ("Зарим товчийг огт дараагүй кодыг мөн тоолжээ.", "Codes that miss one of the keys were counted too.")), (60, "one-case", ("Зөвхөн нэг цифр гурван удаа орсон кодыг тоолжээ.", "Only the codes with one digit used three times were counted.")), (90, "one-case", ("Зөвхөн хоёр цифр хоёр хоёр удаа орсон кодыг тоолжээ.", "Only the codes with two digits used twice were counted."))]
        why = ("Нэг цифр $3$ удаа: $3 \\cdot \\frac{5!}{3!} = 60$. Хоёр цифр $2$ удаа: $3 \\cdot \\frac{5!}{2! \\cdot 2!} = 90$. $60 + 90 = 150$.", "One digit $3$ times: $3 \\cdot \\frac{5!}{3!} = 60$. Two digits $2$ times each: $3 \\cdot \\frac{5!}{2! \\cdot 2!} = 90$. $60 + 90 = 150$.")
        ck = "Eq(3*factorial(5)/factorial(3)+3*factorial(5)/(factorial(2)*factorial(2)), 150)"
    return P(f"Хаалганы код ${m}$ оронтой, $0$-ээр ч эхэлж болно. Зурагт сүүдэрлэсэн товчнууд элэгдсэн байгаа тул кодод яг эдгээр цифр орно, тус бүр дор хаяж нэг удаа. Ийм хэдэн код байж болох вэ?", f"The code of a door has ${m}$ digits and may begin with $0$. The shaded keys in the figure are worn, so the code uses exactly these digits, each at least once. How many such codes are possible?", N(v),
             ws(*wr), why, (f"${k}$ товчоор ${m}$ оронг дүүргэхэд аль цифр хэдэн удаа давтагдах вэ?", f"${k}$ keys fill ${m}$ places. How often can each digit be repeated?"), [ck], fig=seats(pad, height=190, shade=sh))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Яарахгүй бодоорой. Жижиг тохиолдлыг эхлээд жагсаагаарай.", "Take your time. List a small case first."),
         ("Байрлуулалтын тооллыг шинэ нөхцөлд хэрэглэх.", "Use the counting of arrangements in new situations."),
         ("Тэгш хэм хайгаарай: ямар байрлуулалтууд ижил тоотой, эсвэл хоорондоо давхцаж байна вэ?", "Look for symmetry: what arrangements come in equal numbers, or turn into each other?"))


@X.kind("multi-step", 4, [("146",), ("2346",), ("3355",)])
def _(t):
    n = len(t)
    nums = {int("".join(p)) for p in permutations(t)}
    v, m, s = sum(nums), len(nums), sum(map(int, t))
    col, rep = s * m // n, int("1" * n)
    assert v == col * rep
    two = len(set(t)) < n
    return P(f"${',\\ '.join(t)}$ гэсэн ${n}$ картыг бүгдийг нь эгнүүлж гарах бүх өөр тоог нэмжээ. Нийлбэр нь хэд вэ?" + (" Ижил картаар гарах ижил тоог нэг удаа нэмнэ." if two else ""), f"The ${n}$ cards ${',\\ '.join(t)}$ are all put in a row, and all the different numbers that can be made are added. What is the sum?" + (" A number that comes up more than once because of equal cards is added only once." if two else ""), N(v),
             ws((col, "one-place", ("Энэ нь зөвхөн нэгжийн орны цифрүүдийн нийлбэр.", "That is only the sum of the digits in the ones place.")), (s * rep, "count-missed", ("Цифр бүр орон бүрд хэдэн удаа гарахыг тооцоогүй байна.", "How often each digit stands in each place was not counted.")), (s * m * rep, "count-missed", ("Цифр бүр тоо бүрийн орон бүрд гарна гэж тооцжээ.", "That puts every digit into every place of every number."))),
             (f"${m}$ тоо гарна. Орон бүрийн цифрүүдийн нийлбэр ${m} \\cdot {s} : {n} = {col}$. Иймд ${col} \\cdot {rep} = {big(v)}$.", f"There are ${m}$ numbers. In each place the digits add up to ${m} \\cdot {s} : {n} = {col}$. So the sum is ${col} \\cdot {rep} = {big(v)}$."),
             ("Нэгжийн оронд цифр бүр хэдэн удаа гарах вэ? Бусад оронд ч адилхан.", "How many times does each card's digit stand in the ones place? The other places are the same."), [f"Eq({'+'.join(map(str, sorted(nums)))}, {v})"])


@X.kind("figure", 4, [(6,), (4,), (8,)])
def _(n):
    k = n // 2
    v = rows(n, lambda p: all(p[i] > p[i + k] for i in range(k)))
    assert v * 2 ** k == fa(n)
    return P(f"Бүгд өөр өндөртэй ${n}$ хүүхэд зурагт үзүүлсэн шиг ${k}$ хүүхэдтэй хоёр эгнээгээр зургаа авахуулна. Дээд нүднүүд нь арын эгнээ. Арын хүүхэд бүр яг урдаа зогссон хүүхдээс өндөр байна. Хэдэн янзаар зогсож болох вэ?", f"${n}$ children of different heights stand for a photo in two rows of ${k}$, as in the figure. The upper squares are the back row. Each child in the back row must be taller than the child right in front. In how many ways can they stand?", N(v),
             ws((fa(n), "no-condition"), (fa(n) // 2, "one-column", ("Нөхцөлийг зөвхөн нэг хосод тооцжээ.", "The condition was used for one pair only.")), (fa(k) ** 2, "too-strict", ("Өндөр хүүхдүүд бүгд ард зогсоно гэж үзжээ. Энэ шаардлагагүй.", "That puts all the taller children in the back row. This is not required."))),
             (f"Хос бүрийн хоёр хүүхдийг байрыг нь солиход яг нэг нь тохирно. ${k}$ хос байгаа тул ${n}! : 2^{k} = {v}$.", f"For each pair, front and back, exactly one of the two orders is right. There are ${k}$ pairs, so ${n}! : 2^{k} = {v}$."),
             ("Урд, хойно зогссон нэг хос хүүхэд байраа солиход нөхцөл яах вэ?", "What happens to the condition when a front child and the child behind change places?"), [f"Eq(factorial({n})/2**{k}, {v})"], fig=seats([[""] * k] * 2, height=130))


def _orbits(n, gens):
    """The colourings of n faces with n colours, up to the turns that gens make; and the number of turns."""
    turns, new = {tuple(range(n))}, [tuple(range(n))]
    while new:
        g = new.pop()
        for h in gens:
            x = tuple(g[h[i]] for i in range(n))
            if x not in turns:
                turns.add(x)
                new.append(x)
    return len({min(tuple(p[i] for i in g) for g in turns) for p in permutations(range(n))}), len(turns)


_SOL = [
    # faces: base, then the four sides in turn
    (("Суурь нь квадрат зөв пирамид", "A regular pyramid with a square base"), 5, [(0, 2, 3, 4, 1)], lambda: pyramid_fig(4, 4, 4.4),
     [(24, "one-case", ("Суурийн өнгийг тогтсон гэж үзэж, эргүүлэхийг тооцоогүй байна.", "That fixes the colour of the base and forgets the turns.")), (6, "one-case", ("Суурийн өнгийг тогтсон гэж үзжээ. Суурь ямар ч өнгөтэй байж болно.", "That fixes the colour of the base. The base may have any colour."))]),
    # faces: two triangles, then three sides
    (("Зөв гурвалжин суурьтай, хажуу талсууд нь квадрат шулуун призм", "A right prism with equilateral triangles as bases and squares as sides"), 5, [(0, 1, 3, 4, 2), (1, 0, 2, 4, 3)], lambda: prism_fig([(0, 0), (4, 0), (2, 3.464)], 4),
     [(40, "turn-over", ("Призмийг хөмрүүлж, хоёр суурийг солихыг тооцоогүй байна.", "Turning the prism over, so that the bases change places, was forgotten.")), (60, "rotation", ("Гурвалжин суурийг нь тойруулан эргүүлэхийг тооцоогүй байна.", "Turning the triangle round was forgotten."))]),
    # faces: top, bottom, then four round
    (("Куб", "A cube"), 6, [(0, 1, 3, 4, 5, 2), (2, 4, 1, 3, 0, 5)], lambda: box_fig(3, 3, 3),
     [(120, "rotation", ("Аль талс доор байхыг л тооцжээ. Дараа нь кубыг тойруулан бас эргүүлж болно.", "Only the choice of the bottom face was used. After that the cube can still be turned round.")), (180, "rotation", ("Босоо тэнхлэгийг тойруулах $4$ эргэлтийг л тооцжээ. Аль ч талс доор байж болно.", "Only the $4$ turns about a vertical axis were used. Any face can be at the bottom."))]),
]


@X.kind("figure", 5, [(0,), (1,), (2,)])
def _(i):
    nm, f, gens, draw, wr = _SOL[i]
    v, g = _orbits(f, gens)
    assert g == (4, 6, 24)[i] and v * g == fa(f)
    say = (("Пирамидыг тэнхлэгээр нь тойруулан $4$ янзаар байранд нь тавьж болно.", "The pyramid can be put back into its place in $4$ ways, by turning it about its axis."), ("Призмийг $3 \\cdot 2 = 6$ янзаар байранд нь тавьж болно: $3$ эргэлт, хоёр суурийн аль нь ч урд байж болно.", "The prism can be put back into its place in $3 \\cdot 2 = 6$ ways: $3$ turns, with either base in front."), ("Кубыг $6 \\cdot 4 = 24$ янзаар байранд нь тавьж болно: $6$ талсын аль нь ч доор байж, дараа нь $4$ эргэлт хийнэ.", "The cube can be put back into its place in $6 \\cdot 4 = 24$ ways: any of the $6$ faces at the bottom, then $4$ turns."))[i]
    return P(f"{nm[0]} зурагт байна. Түүний ${f}$ талсыг ${f}$ өөр өнгөөр, талс бүрийг нэг өнгөөр будна. Биетийг эргүүлэхэд давхцах будалтыг ижил гэж үзвэл хэдэн өөр будалт байх вэ?", f"{nm[1]} is shown in the figure. Its ${f}$ faces are painted with ${f}$ different colours, one colour on each face. Paintings that match after turning the solid are the same. How many different paintings are there?", N(v),
             ws((fa(f), "as-row", ("Биетийг эргүүлэхэд давхцах будалтуудыг тусад нь тоолжээ.", "Paintings that match after turning the solid were counted separately.")), *wr),
             (f"{say[0]} ${f}! : {g} = {v}$.", f"{say[1]} ${f}! : {g} = {v}$."),
             ("Биетийг хэдэн янзаар эргүүлж яг өмнөх байранд нь тавьж болох вэ?", "In how many ways can the solid be turned and put back exactly into its place?"), [f"Eq(factorial({f})/{g}, {v})"], fig=draw())


@X.kind("multi-step", 5, [(5,), (4,), (6,)])
def _(n):
    v = rows(n, lambda p: all(p[i] > max(p[:i]) or p[i] < min(p[:i]) for i in range(1, n)))
    assert v == 2 ** (n - 1)
    return P(f"Бүгд өөр өндөртэй ${n}$ хүүхэд танхимд нэг нэгээр орж ирэв. Хоёр дахь хүүхдээс эхлэн орж ирсэн хүүхэд бүр тэр үед танхимд байсан бүх хүүхдээс өндөр эсвэл бүгдээс нь намхан байжээ. Хүүхдүүд хэдэн өөр дарааллаар орж ирсэн байж болох вэ?", f"${n}$ children of different heights come into a hall one at a time. From the second child on, each one is either taller than all the children already there or shorter than all of them. In how many different orders can the children have come in?", N(v),
             ws((fa(n), "no-condition"), (2 ** n, "last-choice", ("Эцэст нь ганц хүүхэд үлдэхэд сонголт нэг л байна.", "When only one child is left, there is just one choice.")), (2 * (n - 1), "added", ("Алхам бүрийн $2$ сонголтыг нэмжээ. Үржүүлэх ёстой.", "The $2$ choices at each step were added. They must be multiplied."))),
             (f"Сүүлээс нь бодъё. Сүүлийн хүүхэд бүгдээс өндөр эсвэл бүгдээс намхан: $2$ сонголт. Түүний өмнөх нь ч үлдсэн дундаа мөн адил. ${n-1}$ удаа $2$ сонголт, эхний хүүхдэд $1$: $2^{{{n-1}}} = {v}$.", f"Work from the end. The last child is the tallest or the shortest of all: $2$ choices. The one before is the same among those left. That is $2$ choices ${n-1}$ times and $1$ for the first child: $2^{{{n-1}}} = {v}$."),
             ("Хамгийн сүүлд орсон хүүхэд хэн байж болох вэ?", "Who can the last child to come in be?"), [f"Eq(2**{n-1}, {v})"])


PARTS = [A, B, C, D, E_, FF, G, H, X]
