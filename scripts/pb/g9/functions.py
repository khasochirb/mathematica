# -*- coding: utf-8 -*-
"""Grade 9 · Introduction to functions.

Skill: treat a function as one output for each input, and use that idea in every
form: pairs, a table, a rule in f(x) notation, a graph and a story.
What goes wrong: f(3) read as "f times 3", input and output swapped, a repeated
output called a fault, the range read off the x-axis, x put in without brackets.
Can do it: from a graph or a rule say which inputs are allowed, which outputs
appear, where the function reaches a value, and whether it is linear.
"""
from bank_kit import F, P, Part, WHY, W, S, big, br, lin, plane, polygon, geo_fig, pt, rat, seg, sg, table
from sympy import Rational as Q

UNIT, PREFIX = "introduction-to-functions", "g9-fn"
TITLE = ("Функцийн үндэс", "Introduction to Functions")
BLURB = ("Функц мөн эсэхийг таних, $f(x)$ тэмдэглэгээ, тодорхойлогдох муж ба утгын муж, график унших, шугаман эсэхийг шалгах, графикаар үйл явдлыг тайлбарлах.",
         "Recognising a function, $f(x)$ notation, domain and range, reading graphs, testing for linearity and telling the story behind a graph.")
MASTERY = {
    "skill": ("Оролт бүрд яг нэг гаралт харгалзана гэсэн санааг хос, хүснэгт, томьёо, график, өгүүлбэр гэсэн бүх хэлбэрт хэрэглэнэ.",
              "Use the idea of one output for each input in every form: pairs, a table, a rule, a graph and a story."),
    "mistakes": [
        ("$f(3)$-ыг $f$ ба $3$-ын үржвэр гэж унших.", "Reading $f(3)$ as $f$ times $3$."),
        ("Оролт ба гаралтыг солих.", "Swapping the input and the output."),
        ("Гаралт давтагдвал функц биш гэж үзэх.", "Thinking a repeated output breaks a function."),
        ("Утгын мужийг $x$ тэнхлэгээс унших.", "Reading the range off the $x$-axis."),
        ("Сөрөг тоо эсвэл илэрхийллийг хаалтгүй орлуулах.", "Substituting a negative number or an expression without brackets."),
    ],
    "canDo": ("График эсвэл томьёоноос аль оролт зөвшөөрөгдөх, ямар гаралт гарах, функц өгсөн утгыг хаана авах, шугаман эсэхийг тодорхойлно.",
              "From a graph or a rule, say which inputs are allowed, which outputs appear, where a value is reached and whether the function is linear."),
}
WHY.update({
    "output-repeat": ("Гаралт давтагдаж болно. Нэг оролтод хоёр өөр гаралт харгалзаж байна уу гэдгийг шалгана.", "Outputs may repeat. Look for one input with two different outputs."),
    "swap-io": ("Оролт ба гаралтыг сольжээ.", "The input and the output are swapped."),
    "product": ("$f$-ийн ард байгаа хаалт үржүүлэх үйлдэл биш, оролтыг заана.", "The bracket after $f$ is not multiplication. It holds the input."),
    "sign-square": ("Сөрөг тооны квадрат эерэг. Тоог хаалттай орлуулаарай.", "The square of a negative is positive. Substitute it in brackets."),
    "sign-lost": ("Тэмдэг алдсан байна.", "A sign was lost."),
    "arith": ("Тооцоондоо алдсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "one-step-off": ("Нэгээр зөрсөн байна. Дахин тоолоорой.", "It is out by one. Count again."),
    "partial-answer": ("Энэ нь хариуны зөвхөн нэг хэсэг.", "That is only part of the answer."),
    "boundary": ("Захын утга орох эсэхийг буруу тогтоожээ.", "Whether the end value counts is wrong."),
    "axis-swap": ("Нөгөө тэнхлэгээс уншжээ: тодорхойлогдох мужийг $x$ тэнхлэгээс, утгын мужийг $y$ тэнхлэгээс уншина.", "Read from the wrong axis: the domain is on the $x$-axis and the range on the $y$-axis."),
    "numerator-zero": ("Хүртвэр тэг байж болно. Зөвхөн хуваарь тэг байж болохгүй.", "The numerator may be zero. Only the denominator may not."),
    "order": ("Үйлдлийн дарааллыг сольжээ.", "The steps were done in the wrong order."),
    "part-substituted": ("$x$ байгаа газар бүрд бүтэн оролтыг орлуулна.", "The whole input goes in at every $x$."),
    "wrong-reason": ("Алдаа энд биш.", "That is not where the mistake is."),
    "uneven-steps": ("$x$-ийн алхам тэнцүү эсэхийг эхлээд шалгана.", "First check whether the steps in $x$ are equal."),
    "misread": ("Графикийг буруу уншжээ. Хоёр тэнхлэгийг дахин хараарай.", "The graph was misread. Look at both axes again."),
    "forgot-constant": ("Сул гишүүнийг орхижээ.", "The constant term was left out."),
    "min-is-end": ("Хамгийн их ба бага утга зөвхөн төгсгөлд байдаггүй.", "The greatest and least values are not always at the ends."),
})
YES, NO = ("Тийм", "yes"), ("Үгүй", "no")


def qd(a, b, c, x="x"):
    """ax^2 + bx + c."""
    t = {1: "", -1: "-"}.get(a, str(a)) + f"{x}^2"
    if b:
        t += f" {'-' if b < 0 else '+'} {'' if abs(b) == 1 else abs(b)}{x}"
    return t + (f" {sg(c)}" if c else "")


def ps(pairs):
    return "\\{" + ",\\ ".join(pt(*p) for p in pairs) + "\\}"


def st(vals):
    return "\\{" + ",\\ ".join(rat(v) for v in vals) + "\\}"


def ev(path, x):
    """The height of a joined-up graph at x."""
    for (a, b), (c, d) in zip(path, path[1:]):
        if a <= x <= c:
            return b + Q(d - b, c - a) * (x - a)
    raise ValueError(x)


def cross(path, k):
    """Every x where the joined-up graph has height k."""
    o = set()
    for (a, b), (c, d) in zip(path, path[1:]):
        assert b != d or b != k, "flat at this height"
        if b != d and min(b, d) <= k <= max(b, d):
            o.add(a + Q(k - b, 1) * Q(c - a, d - b))
    return sorted(o)


def on(path, x, y):
    """sympy check that (x, y) is on the piece of the graph above x."""
    for (a, b), (c, d) in zip(path, path[1:]):
        if a <= x <= c:
            return f"Eq({b} + {S(Q(d - b, c - a))}*({S(x)} - ({a})), {S(y)})"


def j(yn, t, u=None):
    """'Тийм, …' / 'yes, …' as a pair."""
    return (f"{yn[0]}, {t}", f"{yn[1]}, {u or t}")


def u(v, mn, en):
    return (f"${v if isinstance(v, str) else rat(v)}$ {mn}", f"${v if isinstance(v, str) else rat(v)}$ {en}")


def dfig(xl, yl, x, y, xs, ys, **kw):
    """A graph from a story: named axes at the left and bottom; the (mn, en) pair."""
    return tuple(plane(x=x, y=y, data=True, xStep=xs, yStep=ys, xLabel=xl[k], yLabel=yl[k], **{a: list(b) for a, b in kw.items()}) for k in (0, 1))


def tab(xs, ys, y="$y$"):
    c = lambda v: v if isinstance(v, str) else f"${rat(v)}$"
    return table(["$x$", *map(c, xs)], [[y, *map(c, ys)]])


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Функц мөн үү?", "Is it a function?"),
         ("Оролт бүрд яг нэг гаралт харгалзвал хамаарлыг функц гэнэ.", "A relation is a function when each input has exactly one output."),
         ("Функцийг хос, хүснэгт, график, тэгшитгэлээс таних.", "Recognise a function from pairs, a table, a graph or an equation."),
         ("Хоёр өөр гаралттай нэг оролт байгаа эсэхийг хайна.", "Look for one input with two different outputs."))


@A.kind("direct", 1, [([(1, 4), (3, 7), (5, 4), (3, 9)], 3, 4), ([(-2, 0), (4, 6), (0, 6), (-2, 5)], -2, 6), ([(7, 1), (2, -3), (8, 1), (2, 3)], 2, 1)])
def _(s, x, rep):
    a, b = [p[1] for p in s if p[0] == x]
    o = [p[0] for p in s if p[0] != x]
    return P(f"${ps(s)}$ хамаарал функц биш. Аль оролт үүнийг харуулж байна вэ?", f"The relation ${ps(s)}$ is not a function. Which input shows this?", f"$x = {x}$",
             [(f"$x = {rep}$", "output-repeat"), (f"$x = {o[0]}$", "output-repeat"), (f"$x = {o[1]}$", "output-repeat"), (f"$x = {a}$", "swap-io")],
             (f"$x = {x}$ гэсэн оролтод ${a}$ ба ${b}$ гэсэн хоёр өөр гаралт харгалзаж байна.", f"The input $x = {x}$ has two different outputs, ${a}$ and ${b}$."),
             ("Хос бүрийн эхний тоо нь оролт.", "The first number of each pair is the input."), [f"Ne({a}, {b})"])


MAPS = [("төрсөн сарыг", "month of birth", "Төрсөн сар", "Month", "Сар бүрд тэр сард төрсөн хүүхдийг", "each month to the children born in it", "{}-р сар", "month {}", (5, 9, 5, 2, 11)),
        ("насыг", "age", "Нас", "Age", "Нас бүрд тийм настай хүүхдийг", "each age to the children of that age", "{} нас", "age {}", (14, 13, 16, 15, 13)),
        ("суудаг орцыг", "entrance to the building", "Орц", "Entrance", "Орц бүрд тэнд суудаг хүүхдийг", "each entrance to the children who live there", "{}-р орц", "entrance {}", (3, 1, 4, 1, 6))]


@A.kind("figure", 1, [0, 1, 2])
def _(i):
    a, b, h, k, c, d, m, e, v = MAPS[i]
    nm, ne = ["Ану", "Бат", "Сараа", "Тэмүүн", "Энхээ"], ["Anu", "Bat", "Saraa", "Temuun", "Enkhee"]
    r = next(x for x in v if v.count(x) == 2)
    t = [x for x in v if x != r]
    w = lambda x: (m.format(f"${x}$"), e.format(f"${x}$"))
    at = [n for n, x in zip(nm, v) if x == r], [n for n, x in zip(ne, v) if x == r]
    num = [f"${x}$" for x in v]
    return P(f"Хүснэгтэд хүүхэд бүрийн {a} бичжээ.{table(['Нэр', *nm], [[h, *num]])}{c} харгалзуулбал функц болохгүй. Яагаад? Хүснэгтээс жишээ бичээрэй.",
             f"The table gives each child's {b}.{table(['Name', *ne], [[k, *num]])}Matching {d} is not a function. Why? Give the example from the table.",
             (f"{w(r)[0]}: {at[0][0]} ба {at[0][1]}", f"{w(r)[1]}: {at[1][0]} and {at[1][1]}"),
             [((f"{w(t[0])[0]}: ганцхан хүүхэд", f"{w(t[0])[1]}: only one child"), "wrong-reason", ("Нэг оролтод нэг гаралт байвал зөрчил биш.", "One input with one output breaks nothing.")),
              ((f"{w(t[1])[0]}: ганцхан хүүхэд", f"{w(t[1])[1]}: only one child"), "wrong-reason", ("Нэг оролтод нэг гаралт байвал зөрчил биш.", "One input with one output breaks nothing.")),
              (("Хүүхдийн нэрс бүгд өөр", "the names are all different"), "swap-io", ("Энд нэр нь гаралт болсон.", "Here the names are the outputs."))],
             (f"{w(r)[0]} гэсэн нэг оролтод {at[0][0]}, {at[0][1]} гэсэн хоёр гаралт харгалзана.", f"The one input, {w(r)[1]}, has two outputs, {at[1][0]} and {at[1][1]}."),
             ("Одоо хүснэгтийн доод мөр оролт болсон.", "Now the lower row is the input."), [f"Eq({list(v).count(r)}, 2)"])


@A.kind("figure", 2, [((1, 0), 4), ((-3, 1), 0), ((-2, -1), 1)])
def _(v, a):
    (h, k), d = v, a - v[0]
    e = 5 - max(abs(k), 0)
    path = [(h + e, k + e), (h, k), (h + e, k - e)]
    return P(f"Энэ график функцийг дүрслэхгүй. Үүнийг харуулахын тулд $x = {a}$ үеийн $y$-ийн бүх утгыг бичээрэй.", f"This is not the graph of a function. To show it, write every value of $y$ at $x = {a}$.", (f"${k-d}$ ба ${k+d}$", f"${k-d}$ and ${k+d}$"),
             [(f"${k+d}$", "partial-answer", ("График $x$-ийн энэ утган дээр хоёр цэгтэй.", "The graph has two points at this $x$.")), ((f"${h-d}$ ба ${h+d}$", f"${h-d}$ and ${h+d}$"), "misread"), (f"${k}$", "misread", ("Энэ нь графикийн хугарлын цэгийн $y$.", "That is the $y$ of the corner.")), ((f"${k-d-1}$ ба ${k+d+1}$", f"${k-d-1}$ and ${k+d+1}$"), "misread")],
             (f"$x = {a}$ босоо шулуун графикийг ${pt(a, k-d)}$ ба ${pt(a, k+d)}$ цэгт огтолно. Нэг оролтод хоёр гаралт харгалзаж байна.", f"The vertical line $x = {a}$ meets the graph at ${pt(a, k-d)}$ and ${pt(a, k+d)}$. One input has two outputs."),
             (f"$x = {a}$ гэсэн босоо шулууныг төсөөлөөрэй.", f"Imagine the vertical line $x = {a}$."), [on([(h, k), (h + e, k + e)], a, k + d), on([(h, k), (h + e, k - e)], a, k - d)], fig=plane(paths=[path]))


@A.kind("figure", 2, [([(-4, 2), (-1, 5), (1, -3), (3, 1), (1, 4)], "CE"), ([(-3, -2), (0, 1), (2, 4), (-3, 3), (5, 1)], "AD"), ([(-5, 0), (4, 3), (-2, 3), (2, -4), (4, -2)], "BE")])
def _(s, r):
    L = "ABCDE"
    a, b = r
    o = [c for c in L if c not in r]
    x = s[L.index(a)][0]
    y1, y2 = s[L.index(a)][1], s[L.index(b)][1]
    pr = lambda p, q: (f"${p}$ эсвэл ${q}$", f"${p}$ or ${q}$")
    dx = ("Энэ хоёр цэгийн $x$ өөр. $x$ нь ижил хоёр цэгийг хайгаарай.", "These two points have different $x$. Look for two points with the same $x$.")
    return P("Цэгүүд функц үүсгэхгүй байна. Аль нэг цэгийг хасвал функц болох вэ? Боломжит хоёр хариуг бичээрэй.", "The points do not form a function. Which one point could be removed to make it a function? Write both possible answers.", pr(a, b),
             [(pr(o[0], o[1]), "misread"), (pr(a, o[2]), "output-repeat", dx), (pr(b, o[0]), "output-repeat", dx)],
             (f"${a}$ ба ${b}$ цэгийн $x$ ижил, $x = {x}$. Аль нэгийг нь хасахад оролт бүрд нэг гаралт үлдэнэ.", f"${a}$ and ${b}$ have the same $x$, $x = {x}$. Removing either leaves one output for each input."),
             ("Нэг босоо шулуун дээр байгаа хоёр цэгийг хайгаарай.", "Look for two points on one vertical line."), [f"Ne({y1}, {y2})", f"Eq({s[L.index(a)][0]} - ({s[L.index(b)][0]}), 0)"],
             fig=plane(points=[(*p, L[i]) for i, p in enumerate(s)]))


@A.kind("explain", 2, [("y^2 = x", 9, 3, "{y}**2 - 9"), ("|y| = x", 4, 4, "Abs({y}) - 4"), ("y^2 = x + 1", 24, 5, "{y}**2 - 25")])
def _(e, x, y, c):
    sq = WHY["swap-io"] if x == y * y else (f"Энд квадрат зэрэг байхгүй. $|y| = {x}$ байх $y$-ийг олно.", f"Nothing is squared here. Find the $y$ with $|y| = {x}$.") if x == y else (f"Квадрат зэрэгт дэвшүүлэх биш, квадрат нь ${y*y}$ байх $y$-ийг олно.", f"Do not square. Find the $y$ whose square is ${y*y}$.")
    return P(f"${e}$ тэгшитгэлд $y$ нь $x$-ийн функц болохгүй. Үүнийг харуулахын тулд $x = {x}$ үеийн $y$-ийн бүх утгыг бичээрэй.", f"In the equation ${e}$, $y$ is not a function of $x$. To show this, write every value of $y$ when $x = {x}$.", f"$y = {y},\\ y = {-y}$",
             [(f"$y = {y}$", "partial-answer", ("Сөрөг утга ч тохирно.", "A negative value works too.")), (f"$y = {x*x},\\ y = {-x*x}$", "swap-io", sq), (f"$y = {y+1},\\ y = {-y-1}$", "arith"), (f"$y = {-y}$", "partial-answer", ("Эерэг утга ч тохирно.", "A positive value works too."))],
             (f"$y = {y}$ ба $y = {-y}$ хоёулаа тэгшитгэлийг хангана. Нэг оролтод хоёр гаралт харгалзаж байна.", f"Both $y = {y}$ and $y = {-y}$ satisfy the equation. One input has two outputs."),
             ("Эерэг, сөрөг хоёр утгыг хоёуланг нь шалгаарай.", "Test a positive and a negative value."), [f"Eq({c.format(y=y)}, 0)", f"Eq({c.format(y=f'(-{y})')}, 0)"])


@A.kind("reverse", 3, [(3, 1, 4, 2, 5), (5, -2, 3, -1, 7), (2, 9, -6, 4, 6)])
def _(p, q, a, x, z):
    k = p * a + q - a
    last = f"$a = {a}$" if p == 2 else f"${lin(p - 1, 0, 'a')} = {k - q}$, $a = {a}$"
    return P(f"$({x},\\ {lin(p, q, 'a')})$, $({z},\\ 1)$, $({x},\\ {lin(1, k, 'a')})$ хосууд функц үүсгэнэ. $a$-г олоорой.", f"The pairs $({x},\\ {lin(p, q, 'a')})$, $({z},\\ 1)$, $({x},\\ {lin(1, k, 'a')})$ form a function. Find $a$.", f"$a = {a}$",
             [(f"$a = {rat(Q(k + q, p - 1))}$", "sign-lost"), (f"$a = {rat(Q(k - q, p + 1))}$", "sign-lost"), (f"$a = {rat(Q(1 - q, p))}$", "misread", (f"${z}$ өөр оролт тул түүний гаралттай тэнцэх албагүй.", f"${z}$ is a different input, so its output does not have to match.")), (f"$a = {k - q}$", "partial-answer", ("Коэффициентод хуваах үлджээ.", "It still has to be divided by the coefficient."))],
             (f"${x}$ гэсэн оролт хоёр удаа орсон тул гаралтууд нь тэнцүү байна: ${lin(p, q, 'a')} = {lin(1, k, 'a')}$, {last}.", f"The input ${x}$ appears twice, so its outputs must be equal: ${lin(p, q, 'a')} = {lin(1, k, 'a')}$, {last}."),
             ("Давтагдсан оролтын хоёр гаралт ямар байх ёстой вэ?", "What must be true of the two outputs of the repeated input?"), [f"Eq({p}*({a}) + ({q}), ({a}) + ({k}))"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Функцийн тэмдэглэгээ", "Function notation"),
         ("Хаалтан доторх тоо бол оролт. Түүнийг хувьсагч байгаа газар бүрд орлуулна.", "The number in the bracket is the input. It replaces the variable everywhere."),
         ("Функцийн тэмдэглэгээг унших, бичих, утгыг бодох.", "Read, write and evaluate function notation."),
         ("Оролтыг хаалттай орлуулаад үйлдлийн дарааллаар бодно.", "Substitute the input in brackets and follow the order of operations."))


@B.kind("recall", 1, [(6, 10, 14, 0), (8, 11, -5, 0), (7, 13, 21, 0)])
def _(s, c, v, _z):
    t = c - s
    return P(f"$T(t)$ нь өглөөний ${s}$ цагаас хойш $t$ цаг өнгөрсний дараах агаарын температур (°C). ${c}$ цагт ${v}$ °C байв. Үүнийг функцийн тэмдэглэгээгээр бичээрэй.", f"$T(t)$ is the air temperature (°C) $t$ hours after ${s}$ in the morning. At ${c}$ o'clock it was ${v}$ °C. Write this in function notation.", f"$T({t}) = {v}$",
             [(f"$T({c}) = {v}$", "swap-io", (f"$t$-г ${s}$ цагаас эхлэн тоолно.", f"$t$ is counted from ${s}$ o'clock.")), (f"$T({v}) = {t}$", "swap-io"), (f"$T({s}) = {v}$", "misread", (f"${s}$ бол тоолж эхэлсэн цаг.", f"${s}$ is the starting hour.")), (f"$T({v}) = {c}$", "swap-io")],
             (f"${c} - {s} = {t}$ цаг өнгөрсөн тул оролт нь ${t}$, гаралт нь ${v}$: $T({t}) = {v}$.", f"${c} - {s} = {t}$ hours have passed, so the input is ${t}$ and the output ${v}$: $T({t}) = {v}$."),
             (f"${s}$ цагаас хойш хэдэн цаг өнгөрсөн бэ?", f"How many hours have passed since ${s}$ o'clock?"), [f"Eq({c} - {s}, {t})"])


RULE = [("Оролтоос $3$-ыг хасаад, гарсан тоог квадрат зэрэгт дэвшүүлнэ.", "Subtract $3$ from the input, then square the result.", "(x - 3)^2", ["x^2 - 3", "x^2 - 9", "(3 - x)^2 - 3"], "(9 - 3)**2 - 36", "$9$-ийг оруулбал $36$ гарна", "The input $9$ gives $36$",
         [None, ("Ялгаврын квадрат нь квадратуудын ялгавартай тэнцүү биш.", "The square of a difference is not the difference of the squares."), ("$3$-ыг хоёр удаа хассан байна.", "The $3$ was subtracted twice.")]),
        ("Оролтыг квадрат зэрэгт дэвшүүлээд, гарсан тоонд $5$-ыг нэмнэ.", "Square the input, then add $5$ to the result.", "x^2 + 5", ["(x + 5)^2", "2x + 5", "x^2 + 25"], "2**2 + 5 - 9", "$2$-ыг оруулбал $9$ гарна", "The input $2$ gives $9$",
         [None, ("Квадрат зэрэг нь хоёр дахин авахтай адил биш.", "Squaring is not doubling."), ("Зөвхөн оролтыг квадрат зэрэгт дэвшүүлнэ, $5$-ыг биш.", "Only the input is squared, not the $5$.")]),
        ("Оролтод $4$-ийг нэмээд, гарсан тоог $2$-т хуваана.", "Add $4$ to the input, then divide the result by $2$.", "\\frac{x + 4}{2}", ["\\frac{x}{2} + 4", "x + 2", "2(x + 4)"], "Rational(6 + 4, 2) - 5", "$6$-г оруулбал $5$ гарна", "The input $6$ gives $5$",
         [None, ("$x$-ийг ч $2$-т хуваана.", "The $x$ is divided by $2$ too."), ("Хуваахын оронд үржүүлжээ.", "Multiplied instead of dividing.")])]


@B.kind("open", 1, [0, 1, 2])
def _(i):
    m, e, r, w, c, a, b, fb = RULE[i]
    return P(f"$f$ функц ингэж ажиллана: {m[0].lower() + m[1:]} $f(x)$-ийн томьёог бичээрэй.", f"The function $f$ works like this: {e[0].lower() + e[1:]} Write a rule for $f(x)$.", f"$f(x) = {r}$",
             [(f"$f(x) = {t}$", "order", z or WHY["order"]) for t, z in zip(w, fb)],
             (f"Эхлээд хийх үйлдлийг $x$ дээр шууд бичнэ: $f(x) = {r}$. {a}.", f"Write the first step directly on $x$: $f(x) = {r}$. {b}."),
             ("Аль үйлдлийг түрүүлж хийх вэ? Хаалт хэрэгтэй юу?", "Which step comes first? Is a bracket needed?"), [f"Eq({c}, 0)"])


@B.kind("direct", 1, [(1, -3, 1, -2), (2, 5, -4, -3), (-1, 2, 7, -4)])
def _(a, b, c, x):
    v = a * x * x + b * x + c
    k = "" if a == 1 else "-" if a == -1 else f"{a} \\cdot "
    return P(f"$g(x) = {qd(a, b, c)}$ бол $g({x})$ утгыг олоорой.", f"If $g(x) = {qd(a, b, c)}$, find $g({x})$.", f"${v}$",
             [(f"${-a*x*x + b*x + c}$", "sign-square", WHY["sign-square"] if a > 0 else (f"$({x})^2 = {x*x}$, гэхдээ өмнөх хасах тэмдэг хэвээр үлдэнэ: $-({x})^2 = {-x*x}$.", f"$({x})^2 = {x*x}$, but the minus sign in front stays: $-({x})^2 = {-x*x}$.")), (f"${a*x*x - b*x + c}$", "sign-lost"), (f"${a*x*x + b*x}$", "forgot-constant"), (f"${2*a*x + b*x + c}$", "arith", ("Квадрат зэрэгт дэвшүүлэхийн оронд хоёроор үржүүлжээ.", "Doubled instead of squaring."))],
             (f"$g({x}) = {k}({x})^2 {sg(b)} \\cdot ({x}) {sg(c)} = {v}$.",) * 2, ("Сөрөг тоог хаалттай орлуулаарай.", "Substitute the negative number in brackets."), [f"Eq(({a})*({x})**2 + ({b})*({x}) + ({c}), {v})"])


@B.kind("compare", 2, [(1, -2, 3), (1, 4, 2), (2, -3, 2)])
def _(a, b, n):
    f = lambda x: a * x * x + b * x
    p, q = 2 * f(n), f(2 * n)
    d = q - p
    return P(f"$f(x) = {qd(a, b, 0)}$. $f({2*n})$ ба $2f({n})$ тэнцүү юу? $f({2*n}) - 2f({n})$ ялгаврыг олоорой.", f"$f(x) = {qd(a, b, 0)}$. Are $f({2*n})$ and $2f({n})$ equal? Find the difference $f({2*n}) - 2f({n})$.", f"${d}$",
             [("$0$", "product", (f"$f({2*n})$ ба $2f({n})$ ижил биш. Тус бүрийг нь бодож үзээрэй.", f"$f({2*n})$ and $2f({n})$ are not the same. Work out each.")), (f"${q - f(n)}$", "partial-answer", (f"$f({n})$ утгыг хоёр дахин аваагүй байна.", f"$f({n})$ was not doubled.")), (f"${q}$", "partial-answer", (f"Энэ нь $f({2*n})$. Ялгаврыг олно.", f"That is $f({2*n})$. Find the difference.")), (f"${q + p}$", "arith")],
             (f"$f({2*n}) = {q}$, $2f({n}) = 2 \\cdot {br(f(n))} = {p}$. Ялгавар нь ${q} - {br(p)} = {d}$.", f"$f({2*n}) = {q}$ and $2f({n}) = 2 \\cdot {br(f(n))} = {p}$. The difference is ${q} - {br(p)} = {d}$."),
             ("Нэгд нь оролт, нөгөөд нь гаралт хоёр дахин авагдсан.", "In one the input is doubled, in the other the output."), [f"Eq(({a}*{2*n}**2 + ({b})*{2*n}) - 2*({a}*{n}**2 + ({b})*{n}), {d})"])


@B.kind("figure", 2, [((3, 5, 1, 2, 4), (4, 1, 5, 3, 2), 2), ((2, 4, 5, 1, 3), (5, 3, 4, 2, 1), 2), ((5, 1, 4, 3, 2), (2, 5, 1, 4, 3), 5)])
def _(f, g, x):
    a = g[x - 1]
    v = f[a - 1]
    t = table(["$x$", *[f"${i}$" for i in range(1, 6)]], [["$f(x)$", *[f"${i}$" for i in f]], ["$g(x)$", *[f"${i}$" for i in g]]])
    z = g[f[x - 1] - 1]
    return P(f"Хүснэгтийг ашиглан $f(g({x}))$ утгыг олоорой.{t}", f"Use the table to find $f(g({x}))$.{t}", f"${v}$",
             [(f"${z}$", "order", ("Дотор талын $g$-г түрүүлж олно.", "Find the inside one, $g$, first.")), (f"${a}$", "partial-answer", (f"Энэ нь $g({x})$. Үүнийг $f$-д оруулах үлджээ.", f"That is $g({x})$. It still has to go into $f$.")), (f"${f[x-1]*a}$", "product"), (f"${f[x-1]}$", "partial-answer", (f"Энэ нь $f({x})$. Эхлээд $g({x})$-ийг олж, түүнийг $f$-д оруулна.", f"That is $f({x})$. Find $g({x})$ first and put it into $f$.")), (f"${v+1}$", "misread", ("Хүснэгтийн баганыг дахин хараарай.", "Look at the column again."))],
             (f"$g({x}) = {a}$, дараа нь $f({a}) = {v}$.", f"$g({x}) = {a}$, then $f({a}) = {v}$."), (f"$g({x})$-ийн гаралт нь $f$-ийн оролт болно.", f"The output $g({x})$ becomes the input of $f$."),
             [f"Eq({list(g)}[{x-1}], {a})".replace("Eq([", "Eq(Tuple(").replace("][", ")["), f"Eq({list(f)}[{a-1}], {v})".replace("Eq([", "Eq(Tuple(").replace("][", ")[")])


@B.kind("multi-step", 3, [(3, -5, 2), (-2, 7, 3), (4, 1, -1)])
def _(m, b, k):
    e = lin(1, k, "a")
    c = m * k + b
    return P(f"$f(x) = {lin(m, b)}$. $f({e})$ илэрхийллийг хялбарчлаарай.", f"$f(x) = {lin(m, b)}$. Simplify $f({e})$.", f"${lin(m, c, 'a')}$",
             [(f"${lin(m, b + k, 'a')}$", "part-substituted"), (f"${lin(m, b, 'a')}$", "part-substituted"), (f"${lin(m, m*k - b, 'a')}$", "sign-lost"), (f"${lin(m, -m*k + b, 'a')}$", "sign-lost")],
             (f"$f({e}) = {m}({e}) {sg(b)} = {lin(m, m*k, 'a')} {sg(b)} = {lin(m, c, 'a')}$.",) * 2, (f"$x$-ийн оронд ${e}$ илэрхийллийг хаалттай бичээрэй.", f"Write ${e}$ in brackets in place of $x$."), [f"Eq(expand({m}*(a + ({k})) + ({b}) - (({m})*a + ({c}))), 0)"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: оролт уу, гаралт уу?", "Drill: input or output?"),
         ("Зөвхөн асуусан мөрийг бичнэ. Бодож дуусгах шаардлагагүй.", "Write only the line asked for. Do not work it out."),
         ("Өгсөн тоо оролт уу, гаралт уу гэдгийг ялгаж, зөв мөрийг бичих.", "Tell whether the given number is an input or an output and write the right line."),
         ("Хаалтан доторх тоо оролт, тэнцүүгийн нөгөө талынх гаралт.", "The number in the bracket is the input, the one across the equals sign is the output."))


@C.kind("stripped-drill", 1, [(4, -3, 5), (-2, 9, 1), (5, 6, -4)])
def _(m, b, v):
    return P(f"$f(x) = {lin(m, b)}$. $f(x) = {v}$ байх $x$-ийг олох тэгшитгэлийг бичээрэй. Бодох шаардлагагүй.", f"$f(x) = {lin(m, b)}$. Write the equation for the $x$ with $f(x) = {v}$. Do not solve it.", f"${lin(m, b)} = {v}$",
             [(f"${m} \\cdot {br(v)} {sg(b)} = x$", "swap-io"), (f"${lin(m, b)} = {v}x$", "product"), (f"${lin(m, -b)} = {v}$", "sign-lost")],
             (f"${v}$ нь гаралт. Томьёо өөрөө гаралттай тэнцэнэ: ${lin(m, b)} = {v}$.", f"${v}$ is the output. The rule itself equals the output: ${lin(m, b)} = {v}$."),
             (f"${v}$ оролт уу, гаралт уу?", f"Is ${v}$ an input or an output?"), [f"Eq({m}*({S(Q(v - b, m))}) + ({b}), {v})"])


@C.kind("stripped-drill", 1, [(-2, 6), (5, -1), (-4, -3)])
def _(x, y):
    return P(f"$y = f(x)$ функцийн график ${pt(x, y)}$ цэгийг дайрна. Үүнийг $f$ ашиглан тэнцэтгэлээр бичээрэй.", f"The graph of $y = f(x)$ passes through ${pt(x, y)}$. Write this as an equation with $f$.", f"$f({x}) = {y}$",
             [(f"$f({y}) = {x}$", "swap-io"), (f"$f({x}) = {-y}$", "sign-lost"), (f"$f({-x}) = {y}$", "sign-lost")],
             (f"Цэгийн эхний тоо оролт, хоёр дахь тоо гаралт: $f({x}) = {y}$.", f"The first coordinate is the input and the second the output: $f({x}) = {y}$."), ("Цэгийн аль тоо нь $x$ вэ?", "Which coordinate is $x$?"), [f"Ne({x}, {y})"])


@C.kind("stripped-drill", 1, [((0, 5), (3, 0)), ((0, -4), (-2, 0)), ((0, 7), (6, 0))])
def _(p, q):
    return P(f"$f(0) = {p[1]}$, $f({q[0]}) = 0$. График $x$ тэнхлэгийг аль цэгт огтлох вэ?", f"$f(0) = {p[1]}$ and $f({q[0]}) = 0$. At which point does the graph meet the $x$-axis?", f"${pt(*q)}$",
             [(f"${pt(*p)}$", "axis-swap", ("Энэ цэг $y$ тэнхлэг дээр байна.", "That point is on the $y$-axis.")), (f"${pt(0, q[0])}$", "swap-io"), (f"${pt(p[1], 0)}$", "swap-io")],
             (f"$x$ тэнхлэг дээр гаралт $0$ байна. $f({q[0]}) = 0$ тул цэг нь ${pt(*q)}$.", f"On the $x$-axis the output is $0$. Since $f({q[0]}) = 0$, the point is ${pt(*q)}$."), ("$x$ тэнхлэг дээр $y$ хэд вэ?", "What is $y$ on the $x$-axis?"), [f"Ne({q[0]}, 0)", f"Ne({p[1]}, 0)"])


@C.kind("stripped-drill", 2, [(5, 2, -6), (7, 3, 12), (1, 4, -2)])
def _(n, a, b):
    d = lin(a, b)
    return P(f"$f(x) = {F(n, d)}$ функц $x$-ийн аль утганд тодорхойлогдохгүйг олох тэгшитгэлийг бичээрэй. Бодох шаардлагагүй.", f"Write the equation that finds the $x$ where $f(x) = {F(n, d)}$ is not defined. Do not solve it.", f"${d} = 0$",
             [(f"${d} = {n}$", "numerator-zero", ("Хуваарийг хүртвэртэй биш, тэгтэй тэнцүүлнэ.", "Set the denominator equal to zero, not to the numerator.")), ("$x = 0$", "wrong-reason", ("$x$ өөрөө биш, бүтэн хуваарь тэг байж болохгүй.", "It is the whole denominator that may not be zero, not $x$ itself.")), (f"${lin(a, -b)} = 0$", "sign-lost")],
             (f"Тэгд хуваах боломжгүй тул хуваарийг тэгтэй тэнцүүлнэ: ${d} = 0$.", f"Division by zero is impossible, so set the denominator to zero: ${d} = 0$."), ("Бутархайн аль хэсэг тэг байж болохгүй вэ?", "Which part of a fraction may not be zero?"), [f"Eq({a}*({S(Q(-b, a))}) + ({b}), 0)"])


@C.kind("stripped-drill", 1, [(1, -1, 0, -3), (1, 4, 0, -5), (3, -2, 0, -1)])
def _(a, b, c, x):
    k = "" if a == 1 else str(a)
    t = f"{k}({x})^2 {'-' if b < 0 else '+'} {'' if abs(b) == 1 else abs(b)}({x})"
    n = f"{k + chr(92) + 'cdot ' if k else ''}{x}^2 {'-' if b < 0 else '+'} {'' if abs(b) == 1 else abs(b)}({x})"
    v = a * x * x + b * x
    return P(f"$h(x) = {qd(a, b, 0)}$. $h({x})$ утгыг олохын тулд $x$-ийн оронд тоог орлуулсан мөрийг бичээрэй. Бодох шаардлагагүй.", f"$h(x) = {qd(a, b, 0)}$. To find $h({x})$, write the line you get when the number takes the place of $x$. Do not work it out.", f"${t}$",
             [(f"${n}$", "sign-square"), (f"${k}({-x})^2 {'-' if b < 0 else '+'} {'' if abs(b) == 1 else abs(b)}({-x})$", "sign-lost"), (f"${x} \\cdot ({qd(a, b, 0)})$", "product", ("$h$-ийн ард байгаа хаалт үржүүлэх үйлдэл биш, оролтыг заана.", "The bracket after $h$ is not multiplication. It holds the input."))],
             (f"$x$ байгаа газар бүрд $({x})$ гэж хаалттай бичнэ: ${t}$.", f"Write $({x})$ in brackets at every $x$: ${t}$."), ("$x$ хэдэн газар байна вэ?", "In how many places does $x$ appear?"), [f"Eq({a}*({x})**2 + ({b})*({x}), {v})", f"Ne(-{a}*({x})**2 + ({b})*({x}), {v})"])


DEP = [("Утасны дата $d$ гигабайт бол сарын төлбөр $C$ төгрөг. Төлбөр датаны хэмжээнээс хамаарна.", "A plan with $d$ gigabytes of data costs $C$ tugriks a month. The cost depends on the amount of data.", "C", "d"),
       ("Унадаг дугуйгаар $t$ минут явахад $s$ километр туулна. Зам хугацаанаас хамаарна.", "In $t$ minutes a cyclist covers $s$ kilometres. The distance depends on the time.", "s", "t"),
       ("Талх барихад $n$ талханд $m$ грамм гурил орно. Гурилын хэмжээ талхны тооноос хамаарна.", "A baker needs $m$ grams of flour for $n$ loaves. The flour depends on the number of loaves.", "m", "n")]


@C.kind("recall", 1, [0, 1, 2])
def _(i):
    m, e, y, x = DEP[i]
    return P(f"{m} Функцийг $f$ гэж нэрлээд энэ хамаарлыг тэнцэтгэлээр бичээрэй.", f"{e} Call the function $f$ and write this dependence as an equation.", f"${y} = f({x})$",
             [(f"${x} = f({y})$", "swap-io"), (f"${y} + {x}$", "wrong-reason", ("Хоёр хэмжигдэхүүнийг нэмээгүй, нэг нь нөгөөгөөс хамаарч байна.", "The quantities are not added. One depends on the other.")), (f"${y} = {x}$", "wrong-reason", ("Хоёр хэмжигдэхүүн тэнцүү биш, нэг нь нөгөөгөөс хамаарна.", "The quantities are not equal. One depends on the other."))],
             (f"Хамаарч өөрчлөгддөг ${y}$ нь гаралт, ${x}$ нь оролт: ${y} = f({x})$.", f"${y}$ depends on ${x}$, so ${y}$ is the output and ${x}$ the input: ${y} = f({x})$."), ("Оролтыг хаалтан дотор бичнэ.", "The input goes in the bracket."), None)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Тодорхойлогдох муж ба утгын муж", "Domain and range"),
         ("Тодорхойлогдох муж нь зөвшөөрөгдөх оролтууд, утгын муж нь гарч болох гаралтууд.", "The domain is the allowed inputs, the range is the outputs that appear."),
         ("Тодорхойлогдох муж ба утгын мужийг томьёо, график, нөхцөлөөс олох.", "Find the domain and the range from a rule, a graph or a situation."),
         ("Хуваарь тэг болох оролтыг хасна. Графикт $x$ ба $y$ тэнхлэгийг тусад нь уншина.", "Leave out inputs that make a denominator zero. On a graph read the two axes separately."))


@D.kind("direct", 1, [(5, 3, 12), (8, 2, -14), (4, 5, 10)])
def _(n, a, b):
    x = Q(-b, a)
    return P(f"$f(x) = {F(n, lin(a, b))}$ функцийн тодорхойлогдох мужид аль тоо орохгүй вэ?", f"Which number is not in the domain of $f(x) = {F(n, lin(a, b))}$?", f"${x}$",
             [(f"${-x}$", "sign-lost"), ("$0$", "wrong-reason", ("$x = 0$ үед хуваарь тэг биш.", "At $x = 0$ the denominator is not zero.")), (f"${-b}$", "partial-answer", ("$x$-ийн коэффициентод хуваах үлджээ.", "It still has to be divided by the coefficient of $x$.")), (f"${n}$", "numerator-zero")],
             (f"${lin(a, b)} = 0$ үед бутархай утгагүй: $x = {x}$.", f"The fraction has no value when ${lin(a, b)} = 0$, that is $x = {x}$."), ("Хуваарь хэзээ тэг болох вэ?", "When is the denominator zero?"), [f"Eq({a}*({x}) + ({b}), 0)"])


@D.kind("direct", 1, [("x^2 - 1", 0, -1, (-2, 0, 2, 3)), ("x^2 - 4x", -4, 0, (0, 1, 2, 4)), ("x^2 + 2x", 2, 0, (-3, -2, 0, 1))])
def _(e, b, c, dom):
    f = lambda x: x * x + b * x + c
    r = sorted({f(x) for x in dom})
    w1 = [f(x) for x in dom]
    q = sorted({-x * x + b * x + c if x < 0 else f(x) for x in dom} | ({f(dom[-1]) + 1} if min(dom) >= 0 else set()))
    return P(f"$f(x) = {e}$, оролтыг зөвхөн ${st(dom)}$ олонлогоос авна. Утгын мужийг олонлогоор бичээрэй.", f"$f(x) = {e}$ and the inputs come only from the set ${st(dom)}$. Write the range as a set.", f"${st(r)}$",
             [(f"${st(dom)}$", "axis-swap", ("Энэ нь оролтын олонлог.", "That is the set of inputs.")), (f"${st(q)}$", "sign-square" if min(dom) < 0 else "arith"), (f"${st(r[:-1])}$", "partial-answer", ("Нэг гаралт дутуу байна.", "One output is missing.")), (f"${st([v + 1 for v in r])}$", "arith")],
             (f"Гаралтууд: {', '.join(f'$f({x}) = {f(x)}$' for x in dom)}. Давтагдсаныг нэг удаа бичнэ: ${st(r)}$.", f"The outputs are {', '.join(f'$f({x}) = {f(x)}$' for x in dom)}. A repeated value is written once: ${st(r)}$."),
             ("Оролт бүрийг орлуулаад давтагдсан утгыг нэг удаа бичээрэй.", "Substitute each input and write a repeated value once."), [f"Eq(({x})**2 + ({b})*({x}) + ({c}), {f(x)})" for x in dom])


@D.kind("figure", 2, [([(-5, 1), (-2, 4), (1, -2), (4, 3)], 1), ([(-3, -4), (0, 2), (2, 0), (5, 5)], 0), ([(-4, 3), (-1, -1), (3, 2), (6, -3)], 1)])
def _(p, right):
    a, b = p[0], p[-1]
    o, s = (b, a) if right else (a, b)
    ys = [q[1] for q in p]
    L, R = ("\\le", "<") if right else ("<", "\\le")
    return P("Графикаар өгсөн функцийн тодорхойлогдох мужийг тэнцэтгэл бишээр бичээрэй.", "Write the domain of the function in the graph as an inequality.", f"${a[0]} {L} x {R} {b[0]}$",
             [(f"${a[0]} \\le x \\le {b[0]}$", "boundary", ("Хоосон (будаагүй) цэг графикт орохгүй.", "An open point is not part of the graph.")), (f"${min(ys)} \\le y \\le {max(ys)}$", "axis-swap"), (f"${a[0]} {R} x {L} {b[0]}$", "boundary"), (f"${a[0]} < x < {b[0]}$", "boundary")],
             (f"Графикийн хоёр захын $x$ нь ${a[0]}$ ба ${b[0]}$. ${pt(*o)}$ нь хоосон (будаагүй) цэг тул $x = {o[0]}$ орохгүй.", f"The ends of the graph have $x$-values ${a[0]}$ and ${b[0]}$. ${pt(*o)}$ is an open point, so $x = {o[0]}$ is left out."),
             ("Графикийн хамгийн зүүн ба хамгийн баруун захыг хараарай.", "Look at the far left and far right of the graph."), [f"{a[0]} < {b[0]}", f"Eq({len(p)}, 4)"], fig=plane(paths=[p], open=[o], points=[s]))


@D.kind("figure", 2, [([(-4, 1), (-1, 5), (2, -3), (5, 2)],), ([(-5, -1), (-3, 3), (1, -4), (4, 0)],), ([(-2, 2), (0, -5), (3, 4), (6, 1)],)])
def _(p):
    ys, xs = [q[1] for q in p], [q[0] for q in p]
    lo, hi = min(ys), max(ys)
    e = sorted((ys[0], ys[-1]))
    return P("Графикаар өгсөн функцийн утгын мужийг тэнцэтгэл бишээр бичээрэй.", "Write the range of the function in the graph as an inequality.", f"${lo} \\le y \\le {hi}$",
             [(f"${xs[0]} \\le x \\le {xs[-1]}$", "axis-swap"), (f"${e[0]} \\le y \\le {e[1]}$", "min-is-end"), (f"${xs[0]} \\le y \\le {xs[-1]}$", "axis-swap"), (f"$0 \\le y \\le {hi}$", "partial-answer", ("График $x$ тэнхлэгээс доош ч орсон.", "The graph also goes below the $x$-axis."))],
             (f"Хамгийн доод цэгийн $y$ нь ${lo}$, хамгийн дээд цэгийнх ${hi}$. Тиймээс ${lo} \\le y \\le {hi}$.", f"The lowest $y$ is ${lo}$ and the highest is ${hi}$, so ${lo} \\le y \\le {hi}$."),
             ("Хамгийн доод ба хамгийн дээд цэгийг хараарай.", "Look at the lowest and the highest point."), [f"Eq(Min({', '.join(map(str, ys))}), {lo})", f"Eq(Max({', '.join(map(str, ys))}), {hi})"], fig=plane(paths=[p], points=[p[0], p[-1]]))


@D.kind("modelling", 2, [(14, 3000, "Микробус зорчигчийн", "суудалтай", "зорчигч", "A minibus has", "passenger seats", "passengers"), (40, 5000, "Кино заал", "суудалтай", "үзэгч", "A cinema room has", "seats", "viewers"), (25, 8000, "Аяллын завь", "суудалтай", "аялагч", "A tour boat has", "seats", "tourists")])
def _(n, c, a, b, d, e, f, g):
    return P(f"{a} ${n}$ {b}. {d.capitalize()} бүр ${big(c)}$ төгрөг төлнө. $n$ {d}ийн төлбөр $R(n) = {c}n$ төгрөг. Нэг ч {d}гүй байж болно. Энэ функцийн тодорхойлогдох мужид хэдэн тоо орох вэ?", f"{e} ${n}$ {f}. Each person pays ${big(c)}$ tugriks, so $n$ {g} pay $R(n) = {c}n$ tugriks. There may be no {g} at all. How many numbers are in the domain?", f"${n+1}$",
             [(f"${n}$", "one-step-off", (f"Нэг ч {d} байхгүй тохиолдол $n = 0$-ийг мартжээ.", f"The case of no {g}, $n = 0$, was forgotten.")), (f"${big(c*n)}$", "axis-swap", ("Энэ нь хамгийн их орлого.", "That is the greatest income.")), (("Төгсгөлгүй олон", "infinitely many"), "wrong-reason", ("Хүний тоо бүхэл бөгөөд суудлын тооноос хэтрэхгүй.", "The number of people is whole and cannot exceed the seats.")), (f"${n-1}$", "one-step-off")],
             (f"$n$ нь $0, 1, 2, \\ldots, {n}$ байж болно. Нийт ${n} + 1 = {n+1}$ тоо.", f"$n$ can be $0, 1, 2, \\ldots, {n}$. That is ${n} + 1 = {n+1}$ numbers."),
             ("$n$ нь ямар тоонууд байж болох вэ? Хамгийн бага нь хэд вэ?", "Which numbers can $n$ be? What is the smallest?"), [f"Eq({n} - 0 + 1, {n+1})"])


@D.kind("reverse", 2, [(2, 3), (3, -4), (5, 2)])
def _(a, x):
    k = -a * x
    return P(f"$f(x) = {F(1, f'{a}x + k')}$ функцийн тодорхойлогдох муж нь $x \\ne {x}$ байх бүх тоо. $k$-г олоорой.", f"The domain of $f(x) = {F(1, f'{a}x + k')}$ is every number with $x \\ne {x}$. Find $k$.", f"$k = {k}$",
             [(f"$k = {-k}$", "sign-lost"), (f"$k = {-x}$", "part-substituted", ("$x$-ийн коэффициентыг тооцоогүй байна.", "The coefficient of $x$ was not used.")), (f"$k = {x}$", "swap-io", ("Энэ нь хасагдах $x$, $k$ биш.", "That is the excluded $x$, not $k$.")), (f"$k = {1 - a*x}$", "numerator-zero", ("Хуваарь $1$-тэй биш, $0$-тэй тэнцүү байна.", "The denominator equals $0$ there, not $1$."))],
             (f"$x = {x}$ үед хуваарь тэг болно: ${a} \\cdot {br(x)} + k = 0$, $k = {k}$.", f"At $x = {x}$ the denominator is zero: ${a} \\cdot {br(x)} + k = 0$, so $k = {k}$."), (f"$x = {x}$ үед хуваарь хэд вэ?", f"What is the denominator at $x = {x}$?"), [f"Eq({a}*({x}) + ({k}), 0)"])


@D.kind("explain", 2, [(1, -5), (-1, 4), (1, 3)])
def _(a, c):
    s, t = ("\\ge", "\\le") if a > 0 else ("\\le", "\\ge")
    e = qd(a, 0, c) if a > 0 else f"{c} - x^2"
    return P(f"$x$ дурын тоо байж болно. $f(x) = {e}$ функцийн утгын мужийг тэнцэтгэл бишээр бичээрэй.", f"$x$ can be any number. Write the range of $f(x) = {e}$ as an inequality.", f"$y {s} {c}$",
             [(f"$y {t} {c}$", "sign-lost", ("Квадрат нь утгыг аль тийш өөрчилж байна вэ?", "Which way does the square move the value?")), (f"$y {s} 0$", "forgot-constant"), (f"$y {s} {-c}$", "sign-lost")],
             (f"$x^2 \\ge 0$ тул хамгийн {'бага' if a > 0 else 'их'} утга нь $x = 0$ үед ${c}$: $y {s} {c}$.", f"Since $x^2 \\ge 0$, the {'least' if a > 0 else 'greatest'} value is ${c}$, at $x = 0$: $y {s} {c}$."),
             ("$x^2$ хамгийн багадаа хэд байх вэ?", "What is the least that $x^2$ can be?"), [f"Eq(({a})*0**2 + ({c}), {c})", f"({a})*3**2 + ({c}) {'>' if a > 0 else '<'} {c}", f"({a})*(-3)**2 + ({c}) {'>' if a > 0 else '<'} {c}"])


@D.kind("multi-step", 3, [(-2, 5, -1, 4), (3, -4, -2, 3), (-4, 1, 0, 2)])
def _(m, b, p, q):
    u_, v = m * p + b, m * q + b
    lo, hi = min(u_, v), max(u_, v)
    return P(f"$f(x) = {lin(m, b)}$, ${p} \\le x \\le {q}$. Утгын мужийг тэнцэтгэл бишээр бичээрэй.", f"$f(x) = {lin(m, b)}$ for ${p} \\le x \\le {q}$. Write the range as an inequality.", f"${lo} \\le y \\le {hi}$",
             [(f"${p} \\le y \\le {q}$", "axis-swap", ("Энэ нь оролтын завсар.", "That is the interval of inputs.")), (f"${min(m*p, m*q)} \\le y \\le {max(m*p, m*q)}$", "forgot-constant"), (f"${min(m*p - b, m*q - b)} \\le y \\le {max(m*p - b, m*q - b)}$", "sign-lost"), (f"${lo + 1} \\le y \\le {hi}$", "arith")],
             (f"$f({p}) = {u_}$, $f({q}) = {v}$. {'Функц буурах' if m < 0 else 'Функц өсөх'} тул бүх утга эдгээрийн хооронд байна: ${lo} \\le y \\le {hi}$.", f"$f({p}) = {u_}$ and $f({q}) = {v}$. The function is {'decreasing' if m < 0 else 'increasing'}, so every value lies between them: ${lo} \\le y \\le {hi}$."),
             ("Хоёр захын утгыг бодоорой. Бага нь зүүн талд бичигдэнэ.", "Find the values at both ends. The smaller goes on the left."), [f"Eq({m}*({p}) + ({b}), {u_})", f"Eq({m}*({q}) + ({b}), {v})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Графикаас утга унших", "Reading values from a graph"),
         ("Оролтыг $x$ тэнхлэгээс, гаралтыг $y$ тэнхлэгээс уншина.", "Read inputs on the $x$-axis and outputs on the $y$-axis."),
         ("Графикаас функцийн утга, тэгшитгэлийн шийд, тэмдгийг унших.", "Read values, solutions and signs from a graph."),
         ("$f(a)$-г олохдоо $x = a$ дээр босоо явна. $f(x) = k$-г бодохдоо $y = k$ дээр хэвтээ явна.", "For $f(a)$ move vertically at $x = a$. For $f(x) = k$ move horizontally at $y = k$."))
ba = lambda v: (" ба ".join(f"${rat(x)}$" for x in v), " and ".join(f"${rat(x)}$" for x in v))


@E.kind("figure", 1, [([(-5, -2), (-2, 4), (4, -2)], 2), ([(-4, 5), (0, -3), (4, 5)], 1), ([(-6, 1), (-1, -4), (5, 2)], -1)])
def _(p, k):
    s = cross(p, k)
    v = ev(p, k)
    tw = (f"$y = {k}$ хэвтээ шулуун графикийг хоёр удаа огтолно.", f"The horizontal line $y = {k}$ meets the graph twice.")
    return P(f"$y = f(x)$ функцийн графикаас $f(x) = {k}$ байх $x$-ийн бүх утгыг олоорой.", f"The graph shows $y = f(x)$. Find every $x$ with $f(x) = {k}$.", ba(s),
             [(f"${rat(v)}$", *(("partial-answer", tw) if v in s else ("swap-io", (f"Энэ нь $f({k})$.", f"That is $f({k})$.")))), (f"${s[0]}$", "partial-answer", tw), (ba([s[0] - 1, s[1] + 1]), "misread"), (f"${s[1]}$", "partial-answer", tw)],
             (f"$y = {k}$ хэвтээ шулуун графикийг ${pt(s[0], k)}$ ба ${pt(s[1], k)}$ цэгт огтолно.", f"The horizontal line $y = {k}$ meets the graph at ${pt(s[0], k)}$ and ${pt(s[1], k)}$."),
             (f"${k}$ гэдэг нь гаралт. $y$ тэнхлэгээс эхлээрэй.", f"${k}$ is an output. Start on the $y$-axis."), [on(p, x, k) for x in s], fig=plane(paths=[p]))


@E.kind("figure", 1, [([(-5, 4), (-3, 0), (1, -4), (4, 0), (5, 2)],), ([(-6, -3), (-4, 0), (0, 5), (2, 0), (4, -5)],), ([(-5, 3), (-1, 0), (2, -3), (5, 0), (6, 3)],)])
def _(p):
    a, b = [q[0] for q in p if q[1] == 0]
    up = p[2][1] > 0
    s = ">" if up else "<"
    y0 = p[2][1]
    return P(f"$y = f(x)$ функцийн графикаас $f(x) {s} 0$ байх $x$-ийн завсрыг олоорой.", f"From the graph of $y = f(x)$, find the values of $x$ with $f(x) {s} 0$.", f"${a} < x < {b}$",
             [(f"${min(0, y0)} < x < {max(0, y0)}$", "swap-io"), (f"${a} \\le x \\le {b}$", "boundary", ("Захын хоёр цэгт утга нь яг $0$.", "At the two ends the value is exactly $0$.")), (f"$x {s} 0$", "wrong-reason", ("$x$-ийн биш, $f(x)$-ийн тэмдгийг асуужээ.", "The sign of $f(x)$ is asked, not the sign of $x$.")), (f"${a - 1} < x < {b + 1}$", "misread")],
             (f"График $x = {a}$ ба $x = {b}$ хоёрын хооронд $x$ тэнхлэгээс {'дээгүүр' if up else 'доогуур'} байна.", f"Between $x = {a}$ and $x = {b}$ the graph is {'above' if up else 'below'} the $x$-axis."),
             (f"График $x$ тэнхлэгээс {'дээгүүр' if up else 'доогуур'} байх хэсгийг хараарай.", f"Look for the part of the graph {'above' if up else 'below'} the $x$-axis."), [on(p, a, 0), on(p, b, 0), f"{y0} {s} 0"], fig=plane(paths=[p]))


@E.kind("reverse", 2, [(3, -1, 5), (2, 7, -3), (-1, 9, 1)])
def _(m, b, d):
    k = Q(d - b, m - 1)
    return P(f"$(k,\\ {lin(1, d, 'k')})$ цэг $f(x) = {lin(m, b)}$ функцийн график дээр байна. $k$-г олоорой.", f"The point $(k,\\ {lin(1, d, 'k')})$ is on the graph of $f(x) = {lin(m, b)}$. Find $k$.", f"$k = {rat(k)}$",
             [(f"$k = {rat(Q(d + b, m - 1))}$", "sign-lost"), (f"$k = {rat(Q(d - b, m + 1) if m != -1 else -k)}$", "sign-lost"), (f"$k = {rat(Q(d - b, m))}$", "part-substituted", ("$k$ тэгшитгэлийн хоёр талд хоёуланд нь байна.", "$k$ is on both sides of the equation.")), (f"$k = {rat(k + 1)}$", "arith")],
             (f"$f(k)$ нь цэгийн $y$-тэй тэнцүү: ${lin(m, b, 'k')} = {lin(1, d, 'k')}$, эндээс $k = {rat(k)}$.", f"$f(k)$ equals the $y$ of the point: ${lin(m, b, 'k')} = {lin(1, d, 'k')}$, so $k = {rat(k)}$."), ("$x = k$ үед $y$ хэд болохыг бичээд цэгийнхтэй тэнцүүлээрэй.", "Write $y$ at $x = k$ and set it equal to the point's $y$."), [f"Eq({m}*{S(k)} + ({b}), {S(k)} + ({d}))"])


@E.kind("figure", 2, [((1, 1), (-1, 5)), ((-2, 1), (1, -5)), ((2, -3), (-1, 3))])
def _(f, g):
    x = Q(g[1] - f[1], f[0] - g[0])
    y = f[0] * x + f[1]
    s = ">" if f[0] > g[0] else "<"
    o = "<" if s == ">" else ">"
    return P("Графикаас $f(x) > g(x)$ байх $x$-ийн утгыг тэнцэтгэл бишээр бичээрэй.", "From the graphs, write the values of $x$ with $f(x) > g(x)$ as an inequality.", f"$x {s} {x}$",
             [(f"$x {o} {x}$", "misread", ("Аль шулуун дээгүүр байгааг дахин хараарай.", "Look again at which line is higher.")), (f"$x {s} {y}$", "swap-io"), (f"$x {s} 0$", "wrong-reason", ("Огтлолцлын цэг дээр хоёр функц тэнцэнэ, координатын эх дээр биш.", "The functions are equal where the lines cross, not at the origin.")), (f"$x {s} {x + 1}$", "misread")],
             (f"Хоёр график ${pt(x, y)}$ цэгт огтлолцоно. Түүнээс {'баруун' if s == '>' else 'зүүн'} тийш $f$-ийн график дээгүүр байна: $x {s} {x}$.", f"The graphs cross at ${pt(x, y)}$. To the {'right' if s == '>' else 'left'} of it the graph of $f$ is higher: $x {s} {x}$."),
             ("Огтлолцлын цэгийн аль талд $f$ дээгүүр байна вэ?", "On which side of the crossing is $f$ higher?"), [f"Eq({f[0]}*{x} + ({f[1]}), {g[0]}*{x} + ({g[1]}))", f"{f[0]}*({x} + {1 if s == '>' else -1}) + ({f[1]}) > {g[0]}*({x} + {1 if s == '>' else -1}) + ({g[1]})"],
             fig=plane(lines=[(*f, "f"), (*g, "g")]))


@E.kind("figure", 2, [((1, 2, 3, 4), (9, 4, 1, 0), 3, "x + 3", 6, [(-4, -2), (0, 1), (3, 4), (5, 2)]), ((0, 1, 2, 3), (5, 6, 8, 11), 2, "3x - 1", 5, [(-3, 5), (0, -1), (2, 3), (4, 0)]), ((-2, -1, 0, 1), (7, 3, 2, 4), -1, "2 - x", 3, [(-5, 0), (-1, 4), (2, -2), (5, 1)])])
def _(xs, ys, x, e, gv, p):
    fv, hv = ys[xs.index(x)], ev(p, x)
    m = max((fv, "f"), (gv, "g"), (hv, "h"))
    o = sorted([(fv, "f"), (gv, "g"), (hv, "h")])
    al = lambda L, v: f"${L}({x}) = {rat(v)}$"
    return P(f"$f$ хүснэгтээр, $g(x) = {e}$ томьёогоор, $h$ графикаар өгөгдөв. $x = {x}$ үед хамгийн их утгатай функцийн нэр, утгыг бичээрэй.{tab(xs, ys, '$f(x)$')}", f"$f$ is given by the table, $g(x) = {e}$ by a rule and $h$ by the graph. Name the function with the greatest value at $x = {x}$ and write that value.{tab(xs, ys, '$f(x)$')}", al(m[1], m[0]),
             [(al(o[1][1], o[1][0]), "misread", ("Гурван утгыг гурвууланг нь олж жишээрэй.", "Find all three values and compare.")), (al(o[0][1], o[0][0]), "misread", ("Энэ нь хамгийн бага утга.", "That is the least value.")), (al("f", max(ys)), "misread", (f"Хүснэгтийн $x = {x}$ баганыг хараарай.", f"Look at the column $x = {x}$ of the table."))],
             (f"$f({x}) = {fv}$, $g({x}) = {gv}$, $h({x}) = {rat(hv)}$. Хамгийн их нь ${m[1]}$.", f"$f({x}) = {fv}$, $g({x}) = {gv}$, $h({x}) = {rat(hv)}$. The greatest is ${m[1]}$."),
             ("Гурван функцийн утгыг тус бүрд нь олоорой.", "Find the value of each function on its own."), [f"Eq({e.replace('3x', '3*x').replace('x', f'({x})')}, {gv})", on(p, x, hv), f"Eq(Max({fv}, {gv}, {rat(hv)}), {rat(m[0])})"], fig=plane(paths=[p]))


@E.kind("figure", 3, [([(-4, 3), (-1, -3), (2, 0), (5, 3)], -4), ([(-5, -1), (-2, 5), (3, 0), (6, -3)], 0), ([(-6, 2), (-2, -2), (1, 4), (5, 0)], -4)])
def _(p, x):
    a = ev(p, x)
    v = ev(p, a)
    return P(f"$y = f(x)$ функцийн графикийг ашиглан $f(f({x}))$ утгыг олоорой.", f"Use the graph of $y = f(x)$ to find $f(f({x}))$.", f"${rat(v)}$",
             [(f"${rat(a)}$", "partial-answer", (f"Энэ нь $f({x})$. Үүнийг дахин оролт болгоно.", f"That is $f({x})$. Use it as the next input.")), (f"${rat(a*a)}$", "product"), (f"${rat(2*a)}$", "product"), (f"${rat(-v) if v else 1}$", "sign-lost"), (f"${rat(v+1)}$", "misread")],
             (f"$f({x}) = {rat(a)}$, дараа нь $f({rat(a)}) = {rat(v)}$.", f"$f({x}) = {rat(a)}$, then $f({rat(a)}) = {rat(v)}$."), ("Дотор талын утгыг эхлээд олоорой.", "Find the inside value first."), [on(p, x, a), on(p, a, v)], fig=plane(paths=[p]))


@E.kind("figure", 3, [([(-5, 5), (-3, -3), (0, 2), (2, -3), (4, 5)],), ([(-6, 4), (-4, -4), (-1, 1), (2, -4), (5, 5)],), ([(-5, -5), (-2, 4), (1, -2), (3, 4), (6, -5)],)])
def _(p):
    k, m = p[2][1], p[1][1]
    n = lambda v: len(cross(p, v))
    assert n(k) == 3 and n(m) == 2
    return P("$y = f(x)$ функцийн графикийг хараарай. $k$-ийн ямар утганд $f(x) = k$ тэгшитгэл яг гурван шийдтэй байх вэ?", "Look at the graph of $y = f(x)$. For which $k$ does $f(x) = k$ have exactly three solutions?", f"$k = {k}$",
             [(f"$k = {m}$", "misread", ("Энэ хэвтээ шулуун графикийг яг хоёр цэгт огтолно.", "That horizontal line meets the graph at exactly two points.")), ("$k = 3$", "wrong-reason", ("Гурав нь шийдийн тоо, $k$-ийн утга биш.", "Three is the number of solutions, not the value of $k$.")), (f"$k = {p[2][0]}$", "swap-io"), ("$k = 0$", "misread", ("$x$ тэнхлэг графикийг дөрвөн удаа огтолно.", "The $x$-axis meets the graph four times."))],
             (f"$y = {k}$ хэвтээ шулуун ${pt(*p[2])}$ буланг дайрч, хоёр захын хэсгийг нэг нэг удаа огтолно. Нийт гурван цэг.", f"The horizontal line $y = {k}$ passes through the corner ${pt(*p[2])}$ and meets each outer part once. That is three points."),
             ("Хэвтээ шулууныг дээш доош зөөж, огтлолцох цэгийг тоолоорой.", "Slide a horizontal line up and down and count the crossings."), [on(p, x, k) for x in cross(p, k)], fig=plane(paths=[p]))


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Шугаман эсэх, график ба үйл явдал", "Linear or not, and graphs that tell a story"),
          ("$x$-ийн тэнцүү алхамд $y$ тэнцүү хэмжээгээр өөрчлөгдвөл функц шугаман.", "A function is linear when equal steps in $x$ give equal changes in $y$."),
          ("Шугаман функцийг таних, бодит байдлын графикийг тайлбарлах.", "Recognise linear functions and interpret graphs of real situations."),
          ("Хүснэгтэд өөрчлөлтийн харьцааг, графикт хэсэг бүрийн налалтыг харна.", "In a table compare rates of change, on a graph look at the slope of each part."))


@G_.kind("figure", 1, [((1, 2, 3, 5), (4, 7, None, 16)), ((0, 2, 3, 6), (9, 5, 3, None)), ((-1, 1, 4, 5), (2, None, 17, 20))])
def _(xs, ys):
    known = [(x, y) for x, y in zip(xs, ys) if y is not None]
    (a, b), (c, d) = known[0], known[-1]
    m = Q(d - b, c - a)
    i = ys.index(None)
    v = b + m * (xs[i] - a)
    near = ys[i - 1]
    return P(f"Шугаман функцийг хүснэгтээр өгчээ. Дутуу утгыг олоорой.{tab(xs, ['?' if y is None else y for y in ys])}", f"The table shows a linear function. Find the missing value.{tab(xs, ['?' if y is None else y for y in ys])}", f"${v}$",
             [(f"${near + m}$", "uneven-steps"), (f"${v + m}$", "one-step-off"), (f"${v - m}$", "one-step-off"), (f"${rat(near - m)}$", "sign-lost"), (f"${v + 2*m}$", "one-step-off")],
             (f"$x$ нэгээр өсөхөд $y$ нь ${m}$ нэгжээр өөрчлөгдөнө. $x = {xs[i]}$ үед $y = {v}$.", f"When $x$ goes up by one, $y$ changes by ${m}$. At $x = {xs[i]}$, $y = {v}$."),
             ("$x$-ийн алхам бүгд ижил үү?", "Are the steps in $x$ all the same?"), [f"Eq({b} + {S(m)}*({x} - ({a})), {y})" for x, y in known] + [f"Eq({b} + {S(m)}*({xs[i]} - ({a})), {v})"])


@G_.kind("explain", 2, [((1, 2, 4, 7), (3, 6, 9, 12)), ((0, 1, 3, 6), (10, 8, 6, 4)), ((2, 3, 5, 9), (1, 5, 9, 13))])
def _(xs, ys):
    d = ys[1] - ys[0]
    r = [Q(d, b - a) for a, b in zip(xs, xs[1:])]
    s = lambda a, b: (f"${rat(a)}$ ба ${rat(b)}$", f"${rat(a)}$ and ${rat(b)}$")
    w = lambda yn, a, b, t, z: (f"{yn[0]}, {t} {s(a, b)[0]}", f"{yn[1]}, {z} {s(a, b)[1]}")
    return P(f"$y$ алхам бүрд ижил хэмжээгээр өөрчлөгдөж байна. Функц шугаман уу? Эхний хоёр хэсгийн налалтаар үндэслээрэй.{tab(xs, ys)}", f"$y$ changes by the same amount each time. Is the function linear? Use the slopes of the first two parts to explain.{tab(xs, ys)}", w(NO, r[0], r[1], "налалт", "slopes"),
             [(w(YES, d, d, "налалт", "slopes"), "uneven-steps"), (w(NO, 1 / r[0], 1 / r[1], "налалт", "slopes"), "swap-io", ("$y$-ийн өөрчлөлтийг $x$-ийнхэд хуваана.", "Divide the change in $y$ by the change in $x$.")), (w(YES, r[1], r[1], "налалт", "slopes"), "uneven-steps"), (w(NO, -r[0], -r[1], "налалт", "slopes"), "sign-lost")],
             (f"$y$ нь ${d}$ нэгжээр өөрчлөгдөхөд $x$ эхлээд ${xs[1]-xs[0]}$, дараа нь ${xs[2]-xs[1]}$ нэгжээр өссөн. Налалт нь ${rat(r[0])}$ ба ${rat(r[1])}$, ижил биш.", f"While $y$ changes by ${d}$, $x$ goes up first by ${xs[1]-xs[0]}$ and then by ${xs[2]-xs[1]}$. The slopes ${rat(r[0])}$ and ${rat(r[1])}$ are different."),
             ("$x$-ийн алхмыг ч бас шалгаарай.", "Check the steps in $x$ too."), [f"Eq({S(Q(ys[1]-ys[0], xs[1]-xs[0]))}, {S(r[0])})", f"Ne({S(Q(ys[2]-ys[1], xs[2]-xs[1]))}, {S(r[0])})"])


@G_.kind("compare", 2, [("x(x + 3) - x^2", "3x", True, "x*(x+3) - x**2 - 3*x"), ("(x + 2)^2 - 4", "x^2 + 4x", False, "(x+2)**2 - 4 - x**2 - 4*x"), ("2x(x - 1) - 2x^2", "-2x", True, "2*x*(x-1) - 2*x**2 + 2*x")])
def _(e, r, ok, c):
    bad = {"3x": ["x^2 + 3x", "3x - x^2", "2x + 3"], "x^2 + 4x": ["x^2", "4x", "x^2 + 4x + 4"], "-2x": ["2x^2 - 2x", "-1", "2x"]}[r]
    y, n = (YES, NO) if ok else (NO, YES)
    q = lambda yn, t: j(yn, f"$y = {t}$")
    nl = lambda t: NO if "x^2" in t else YES
    why = {"4x": ("arith", ("$x^2$ гишүүнийг орхижээ.", "The $x^2$ term was left out.")), "3x - x^2": ("sign-lost",), "2x": ("sign-lost",)}
    return P(f"$y = {e}$ функц шугаман уу? Хялбарчилсан хэлбэрээр нь үндэслээрэй.", f"Is $y = {e}$ a linear function? Simplify it to decide.", q(y, r), [(q(nl(t), t), *why.get(t, ("arith",))) for t in bad] + [(q(n, r), "wrong-reason", ("Хялбарчилсны дараа $x^2$ үлдсэн үү гэдгийг хараарай.", "See whether an $x^2$ is left after simplifying."))],
             (f"Хаалтыг нээвэл $y = {r}$. {'$x$ зөвхөн нэгдүгээр зэрэгтэй тул шугаман.' if ok else '$x^2$ үлдсэн тул шугаман биш.'}", f"Opening the bracket gives $y = {r}$. {'Only $x$ to the first power is left, so it is linear.' if ok else '$x^2$ is left, so it is not linear.'}"),
             ("Хаалтыг нээж, төсөөтэй гишүүдийг нэгтгээрэй.", "Open the bracket and combine like terms."), [f"Eq(expand({c}), 0)"])


@G_.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    m, e, r, w, c = [("Квадратын талын урт $x$. Түүний периметр $P(x)$ ба талбай $S(x)$-ийн", "A square has side $x$. Of its perimeter $P(x)$ and its area $S(x)$,", "P(x) = 4x", ["S(x) = x^2", "P(x) = x^2", "S(x) = 4x"], "4*3"),
                     ("Кубын ирмэгийн урт $x$. Бүх ирмэгийн уртын нийлбэр $L(x)$ ба гадаргуугийн талбай $S(x)$-ийн", "A cube has edge $x$. Of the total length of its edges $L(x)$ and its surface area $S(x)$,", "L(x) = 12x", ["S(x) = 6x^2", "L(x) = 6x", "S(x) = 12x"], "12*3"),
                     ("Дугуйн радиус $x$. Тойргийн урт $C(x)$ ба дугуйн талбай $S(x)$-ийн", "A circle has radius $x$. Of its circumference $C(x)$ and its area $S(x)$,", "C(x) = 2\\pi x", ["S(x) = \\pi x^2", "C(x) = \\pi x", "S(x) = 2\\pi x"], "2*3")][i]
    k = {0: "Eq(4*(x + 1) - 4*x, 4)", 1: "Eq(expand(12*(x + 1) - 12*x), 12)", 2: "Eq(expand(2*pi*(x + 1) - 2*pi*x), 2*pi)"}[i]
    return P(f"{m} аль нь шугаман функц вэ? Томьёог нь бичээрэй.", f"{e} which is a linear function? Write its rule.", f"${r}$",
             [(f"${w[0]}$", "wrong-reason", ("$x$ квадрат зэрэгтэй тул шугаман биш.", "$x$ is squared, so it is not linear.")), (f"${w[1]}$", "arith", ("Томьёог дахин шалгаарай.", "Check the formula again.")), (f"${w[2]}$", "arith", ("Талбайн томьёо биш байна.", "That is not the area formula."))],
             (f"${r}$ нь $x$-ийн нэгдүгээр зэрэгтэй, харин ${w[0]}$ нь квадрат зэрэгтэй.", f"${r}$ has $x$ to the first power, while ${w[0]}$ has $x$ squared."),
             ("Аль хэмжигдэхүүн уртаар, аль нь талбайгаар хэмжигдэх вэ?", "Which quantity is a length and which is an area?"), [k.replace("Eq(4*(x + 1) - 4*x", "Eq(expand(4*(x + 1) - 4*x)")])


HOUR, KM = ("Хугацаа (цаг)", "Time (hours)"), ("Зам (км)", "Distance (km)")


@G_.kind("figure", 2, [([(0, 0), (2, 8), (3, 8), (5, 12)], 14), ([(0, 0), (1, 2), (3, 12), (5, 12), (6, 14)], 14), ([(0, 0), (2, 6), (4, 6), (5, 12), (6, 14)], 14)])
def _(p, top):
    sp = [Q(d - b, c - a) for (a, b), (c, d) in zip(p, p[1:])]
    v = max(sp)
    i = sp.index(v)
    t, d = p[-1]
    lg = max(b[1] - a[1] for a, b in zip(p, p[1:]))
    km = lambda x: u(x, "км/ц", "km/h")
    return P("Графикт явган аялагчийн туулсан замыг үзүүлэв. Хамгийн хурдан явсан хэсэгт нь хурд хэд байсан бэ?", "The graph shows how far a hiker has walked. What was the speed on the fastest part?", km(v),
             [(km(Q(d, t)), "partial-answer", ("Энэ нь бүх замын дундаж хурд.", "That is the average speed for the whole walk.")), (km(lg), "part-substituted", ("Энэ нь туулсан зам. Хугацаанд нь хуваана.", "That is the distance covered. Divide it by the time.")), (km(sorted(set(sp))[-2]), "misread", ("Хамгийн эгц хэсгийг хараарай.", "Look for the steepest part.")), (km(v + 1), "arith")],
             (f"Хамгийн эгц хэсэг нь ${p[i][0]}$ ба ${p[i+1][0]}$ цагийн хооронд: ${F(f'{p[i+1][1]} - {p[i][1]}', f'{p[i+1][0]} - {p[i][0]}')} = {v}$ км/ц.", f"The steepest part is between hours ${p[i][0]}$ and ${p[i+1][0]}$: ${F(f'{p[i+1][1]} - {p[i][1]}', f'{p[i+1][0]} - {p[i][0]}')} = {v}$ km/h."),
             ("Зам хугацааны графикт налалт нь хурд болно.", "On a distance and time graph the slope is the speed."), [f"Eq({S(Q(p[i+1][1]-p[i][1], p[i+1][0]-p[i][0]))}, {v})"] + [f"{S(x)} < {v}" for x in sp if x != v], fig=dfig(HOUR, KM, (0, 6), (0, top), 1, 2, paths=[p]))


@G_.kind("figure", 1, [([(0, 6), (3, 2), (8, 12), (12, 4)], 1), ([(0, 2), (4, 10), (9, 4), (12, 6)], 0), ([(0, 8), (2, 2), (7, 14), (12, 6)], 1)])
def _(p, up):
    a, b = p[1], p[2]
    return P(f"Графикт өдрийн температурыг үзүүлэв. Температур {'өсөж' if up else 'буурч'} байсан завсрыг $t$-ийн тэнцэтгэл бишээр бичээрэй. Захын хоёр цагийг оруулахгүй.", ("The graph shows the temperature during a day. Write the interval of $t$ in which it was rising as an inequality." if up else "The graph shows the temperature during a day. Write the interval of $t$ in which it was falling as an inequality.") + " Leave out the two end times.", f"${a[0]} < t < {b[0]}$",
             [(f"${min(a[1], b[1])} < t < {max(a[1], b[1])}$", "swap-io", ("Энэ нь температурын утгууд. Завсрыг цагаар бичнэ.", "Those are temperatures. The interval is given in hours.")), (f"$0 < t < {a[0]}$", "misread", ("Энэ хэсэгт график эсрэг чиглэлтэй.", "There the graph goes the other way.")), (f"${b[0]} < t < 12$", "misread", ("Энэ хэсэгт график эсрэг чиглэлтэй.", "There the graph goes the other way.")), (f"$0 < t < {b[0]}$", "partial-answer")],
             (f"$t = {a[0]}$ ба $t = {b[0]}$ хоёрын хооронд график {'өгссөн' if up else 'уруудсан'} байна.", f"Between $t = {a[0]}$ and $t = {b[0]}$ the graph goes {'up' if up else 'down'}."),
             ("Завсрыг хэвтээ тэнхлэгээс уншина.", "Read the interval on the horizontal axis."), [f"{b[1]} {'>' if up else '<'} {a[1]}", f"{a[0]} < {b[0]}"], fig=dfig(("Хугацаа t (цаг)", "Time t (hours)"), ("Температур (°C)", "Temperature (°C)"), (0, 12), (0, 14), 1, 2, paths=[p]))


@G_.kind("figure", 2, [((3, 0), (-1, 16)), ((4, 0), (-2, 18)), ((2, 2), (-3, 17))])
def _(a, b):
    t = Q(b[1] - a[1], a[0] - b[0])
    d = a[0] * t + a[1]
    km = lambda x: u(x, "км", "km")
    return P("Нэг замаар бие биеийн өөдөөс явсан $A$, $B$ хоёр аялагчийн баазаас алслагдсан зайг графикт үзүүлэв. Тэд баазаас хэдэн километрт уулзсан бэ?", "Hikers $A$ and $B$ walk towards each other on one road. The graph shows how far each is from the camp. How many kilometres from the camp did they meet?", km(d),
             [(km(t), "swap-io", ("Энэ нь уулзсан цаг.", "That is the time of the meeting.")), (km(b[1] - a[1]), "misread", ("Энэ нь эхэнд хоёрын хооронд байсан зай.", "That is the distance between them at the start.")), (km(d + 2), "misread"), (km(b[1] - d), "misread", ("Энэ нь $B$ аялагчийн туулсан зам.", "That is how far hiker $B$ walked."))],
             (f"Графикууд ${pt(t, d)}$ цэгт огтлолцоно: ${t}$ цагийн дараа баазаас ${d}$ км зайд уулзана.", f"The graphs cross at ${pt(t, d)}$: they meet after ${t}$ hours, ${d}$ km from the camp."),
             ("Уулзах үед хоёулаа баазаас ижил зайд байна.", "When they meet, both are the same distance from the camp."), [f"Eq({a[0]}*{t} + {a[1]}, {d})", f"Eq({b[0]}*{t} + {b[1]}, {d})"], fig=dfig(HOUR, ("Баазаас алслагдсан зай (км)", "Distance from camp (km)"), (0, 5), (0, 18), 1, 2, lines=[(*a, "A"), (*b, "B")]))


@G_.kind("multi-step", 3, [(20,), (30,), (40,)])
def _(a):
    h = lambda t: a * t - 5 * t * t
    T = a // 5
    m = Q(T, 2)
    v = h(m)
    M = lambda x: u(x, "м", "m")
    return P(f"Дээш шидсэн бөмбөгийн $t$ секундийн дараах өндөр $h(t) = {a}t - 5t^2$ метр. $h(1) = h({T-1})$ болохыг ашиглан хамгийн их өндрийг олоорой.", f"A ball thrown up is $h(t) = {a}t - 5t^2$ metres high after $t$ seconds. Use $h(1) = h({T-1})$ to find its greatest height.", M(v),
             [(M(h(1)), "partial-answer", (f"Энэ нь $h(1)$. Хамгийн өндөр цэг $1$ ба ${T-1}$ секундийн голд байна.", f"That is $h(1)$. The top is halfway between $1$ and ${T-1}$ seconds.")), (M(m), "swap-io", ("Энэ нь хугацаа, өндөр биш.", "That is the time, not the height.")), (M(a * m), "partial-answer", ("$5t^2$-ийг хасах үлджээ.", "$5t^2$ still has to be subtracted.")), (M(v + 5), "arith")],
             (f"Өндөр нь ижил хоёр агшны голд бөмбөг хамгийн дээр байна: $t = {F(f'1 + {T-1}', 2)} = {m}$. $h({m}) = {a} \\cdot {m} - 5 \\cdot {m}^2 = {v}$.", f"The ball is highest halfway between two moments of equal height: $t = {F(f'1 + {T-1}', 2)} = {m}$. $h({m}) = {a} \\cdot {m} - 5 \\cdot {m}^2 = {v}$."),
             ("Бөмбөг дээшлэх, доошлох хөдөлгөөн тэгш хэмтэй.", "The way up and the way down are symmetric."), [f"Eq({a}*1 - 5, {a}*{T-1} - 5*{T-1}**2)", f"Eq({a}*{m} - 5*{m}**2, {v})", f"{h(m-1)} < {v}"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Алдааг товч нэрлээд зөв хариуг бичнэ.", "Name the mistake briefly, then give the right answer."),
         ("Функцтэй холбоотой түгээмэл алдааг таньж засах.", "Recognise and correct the usual mistakes with functions."),
         ("Алхам бүрийг тодорхойлолттой нь тулгаж шалгана.", "Check each step against the definitions."))


@G.kind("find-the-mistake", 1, [(1, 4, 5), (2, -3, 4), (1, -6, 9)])
def _(m, b, x):
    v = m * x + b
    return P(f"$f(x) = {lin(m, b)}$. Билгүүн $f({x})$ утгыг ${x}({lin(m, b)}) = {lin(m*x, b*x)}$ гэж бичжээ. Алдааг нэрлээд $f({x})$ утгыг олоорой.", f"$f(x) = {lin(m, b)}$. Bilguun wrote $f({x})$ as ${x}({lin(m, b)}) = {lin(m*x, b*x)}$. Name the mistake and find $f({x})$.",
             (f"Үржвэр гэж уншсан, $f({x}) = {v}$", f"it was read as a product, $f({x}) = {v}$"),
             [((f"Хаалтыг буруу нээсэн, $f({x}) = {m*x*x + b}$", f"the bracket was opened wrongly, $f({x}) = {m*x*x+b}$"), "wrong-reason"), ((f"Алдаагүй, $f({x}) = {lin(m*x, b*x)}$", f"no mistake, $f({x}) = {lin(m*x, b*x)}$"), "product"), ((f"Тэмдэг алдсан, $f({x}) = {m*x - b}$", f"a sign was lost, $f({x}) = {m*x-b}$"), "wrong-reason")],
             (f"$f({x})$ гэдэг нь $x$-ийн оронд ${x}$ тоог орлуулна гэсэн үг: $f({x}) = {v}$.", f"$f({x})$ means that ${x}$ takes the place of $x$: $f({x}) = {v}$."), ("Хаалт энд юу заадаг вэ?", "What does the bracket tell you here?"), [f"Eq({m}*{x} + ({b}), {v})"])


@G.kind("find-the-mistake", 1, [(3,), (5,), (4,)])
def _(a):
    return P(f"Номин «$f(x) = x^2$ функц биш, учир нь $f({-a}) = f({a}) = {a*a}$» гэв. Энэ зөв үү? Тайлбарлаарай.", f"Nomin says “$f(x) = x^2$ is not a function because $f({-a}) = f({a}) = {a*a}$”. Is that right? Explain.", ("Үгүй, гаралт давтагдаж болно", "no, outputs may repeat"),
             [(("Тийм, гаралт давтагдаж болохгүй", "yes, outputs may not repeat"), "output-repeat"), ((f"Функц мөн, учир нь $f({-a}) = {-a*a}$", f"it is a function, because $f({-a}) = {-a*a}$"), "sign-square"), (("Тийм, $x^2$ хэзээ ч функц болохгүй", "yes, $x^2$ is never a function"), "wrong-reason", ("$x$ бүрд яг нэг квадрат харгалзана.", "Each $x$ has exactly one square."))],
             (f"${-a}$ ба ${a}$ нь хоёр өөр оролт. Тус бүр ганц гаралттай тул энэ нь функц мөн.", f"${-a}$ and ${a}$ are two different inputs. Each has a single output, so it is a function."), ("Нэг оролтод хоёр гаралт байна уу, хоёр оролтод нэг гаралт байна уу?", "Is it one input with two outputs, or two inputs with one output?"), [f"Eq(({-a})**2, {a}**2)", f"Ne({-a}, {a})"])


@G.kind("find-the-mistake", 2, [(2, 1, 3), (3, -4, 2), (5, 2, 1)])
def _(m, b, k):
    v = lin(m, m * k + b)
    w = lin(m, b + k)
    return P(f"$f(x) = {lin(m, b)}$. Сүхээ $f(x + {k}) = {w}$ гэж бичжээ. Зөв хариуг бичээрэй.", f"$f(x) = {lin(m, b)}$. Sukhee wrote $f(x + {k}) = {w}$. Write the right answer.", f"$f(x + {k}) = {v}$",
             [(f"$f(x + {k}) = {lin(m, b*k)}$", "arith"), (f"$f(x + {k}) = {lin(m, m*k)}$", "forgot-constant"), (f"$f(x + {k}) = {lin(m, m*k - b)}$", "sign-lost", WHY["sign-lost"] if m * k - b != b + k else (f"Энэ бол Сүхээгийн буруу хариу. {W(k, 'acc')} гаралтад биш, оролтод нэмнэ.", f"That is Sukhee's wrong answer. The ${k}$ is added to the input, not to the output.")), (f"$f(x + {k}) = {lin(m + k, b)}$", "part-substituted")],
             (f"Сүхээ гаралтад ${k}$ нэмжээ. Оролтыг бүтнээр нь орлуулна: ${m}(x + {k}) {sg(b)} = {v}$.", f"Sukhee added ${k}$ to the output. The whole input is substituted: ${m}(x + {k}) {sg(b)} = {v}$."), ("$x$-ийн оронд хаалттай илэрхийлэл бичээд нээгээрэй.", "Write the bracketed input in place of $x$ and open it."), [f"Eq(expand({m}*(x + {k}) + ({b}) - ({m}*x + ({m*k + b}))), 0)", f"Ne({m*k + b}, {b + k})"])


@G.kind("find-the-mistake", 2, [([(-4, -1), (0, 3), (5, -2)],), ([(-5, 2), (-1, -4), (3, 4)],), ([(-3, 5), (1, -3), (6, 2)],)])
def _(p):
    ys, xs = [q[1] for q in p], [q[0] for q in p]
    lo, hi = min(ys), max(ys)
    R = lambda a, b: f"${a} \\le y \\le {b}$"
    return P(f"Анужин энэ графикийн утгын мужийг ${xs[0]} \\le y \\le {xs[-1]}$ гэж бичжээ. Зөв хариуг бичээрэй.", f"Anujin wrote ${xs[0]} \\le y \\le {xs[-1]}$ for the range of this graph. Write the right answer.", R(lo, hi),
             [(R(*sorted((ys[0], ys[-1]))), "min-is-end"), (f"${xs[0]} \\le x \\le {xs[-1]}$", "axis-swap", ("Энэ нь тодорхойлогдох муж.", "That is the domain.")), (R(lo - 1, hi + 1), "misread"), (R(0, hi), "partial-answer")],
             (f"Анужин $x$ тэнхлэгээс уншжээ. $y$ нь хамгийн багадаа ${lo}$, хамгийн ихдээ ${hi}$: ${lo} \\le y \\le {hi}$.", f"Anujin read the $x$-axis. The least $y$ is ${lo}$ and the greatest ${hi}$: ${lo} \\le y \\le {hi}$."), ("Утгын мужийг аль тэнхлэгээс унших вэ?", "On which axis is the range read?"), [f"Eq(Min({', '.join(map(str, ys))}), {lo})", f"Eq(Max({', '.join(map(str, ys))}), {hi})"], fig=plane(paths=[p], points=[p[0], p[-1]]))


@G.kind("find-the-mistake", 2, [(2, 5), (-3, 4), (6, -1)])
def _(a, b):
    return P(f"$f(x) = {F(lin(1, -a), lin(1, -b))}$. Тэмүүлэн «тодорхойлогдох мужид $x = {a}$ ба $x = {b}$ орохгүй» гэв. Тэр аль тоог буруу хассан бэ? Шалтгааныг бичээрэй.", f"$f(x) = {F(lin(1, -a), lin(1, -b))}$. Temuulen says “$x = {a}$ and $x = {b}$ are not in the domain”. Which number is wrongly excluded? Give a reason.",
             (f"$x = {a}$, учир нь $f({a}) = 0$", f"$x = {a}$, because $f({a}) = 0$"),
             [((f"$x = {b}$, учир нь $f({b}) = 0$", f"$x = {b}$, because $f({b}) = 0$"), "numerator-zero", (f"$x = {b}$ үед хуваарь тэг болно.", f"At $x = {b}$ the denominator is zero.")), (("Аль нь ч биш, хоёуланг нь хасна", "neither, both are excluded"), "numerator-zero"), (("Хоёулаа, хасах тоо байхгүй", "both, nothing is excluded"), "wrong-reason", (f"$x = {b}$ үед тэгд хуваах болно.", f"At $x = {b}$ you would divide by zero."))],
             (f"$x = {a}$ үед хүртвэр тэг, хуваарь ${a-b}$ тул $f({a}) = 0$. Зөвхөн $x = {b}$ хасагдана.", f"At $x = {a}$ the numerator is zero and the denominator is ${a-b}$, so $f({a}) = 0$. Only $x = {b}$ is excluded."), ("Тоо тус бүрийг орлуулж үзээрэй.", "Substitute each number."), [f"Eq(Rational({a} - ({a}), {a} - ({b})), 0)", f"Eq({b} - ({b}), 0)", f"Ne({a}, {b})"])


@G.kind("find-the-mistake", 2, [((1, 2, 4, 7), (3, 5, 9, 15)), ((0, 2, 3, 6), (8, 2, -1, -10)), ((1, 3, 4, 8), (0, 8, 12, 28))])
def _(xs, ys):
    d = [b - a for a, b in zip(ys, ys[1:])]
    m = Q(d[0], xs[1] - xs[0])
    b = ys[0] - m * xs[0]
    ds = ", ".join(f"${x}$" for x in d)
    L = lambda a, c: f"$y = {lin(a, c)}$"
    return P(f"Марал «$y$ нь {ds} гэж өөр өөр өөрчлөгдсөн тул шугаман биш» гэв.{tab(xs, ys)}Энэ нь буруу. Функцийн томьёог бичээрэй.", f"Maral says “$y$ changes by {ds}, which are different, so it is not linear”.{tab(xs, ys)}That is wrong. Write the rule of the function.", L(m, b),
             [(L(d[0], ys[0] - d[0] * xs[0]), "uneven-steps"), (L(m, ys[0]), "forgot-constant", ("Хүснэгтийн эхний $y$ нь $x = 0$ үеийн утга биш." if xs[0] else "Томьёог хүснэгтийн хоёр цэгээр шалгаарай.", "The first $y$ in the table is not the value at $x = 0$." if xs[0] else "Test the rule on two points of the table.")), (L(-m, b), "sign-lost"), (L(m, -b), "sign-lost"), (L(m + 1, b), "arith")],
             (f"$x$-ийн алхам тэнцүү биш. Харьцаа нь ямагт ${F(d[0], xs[1]-xs[0])} = {F(d[1], xs[2]-xs[1])} = {rat(m)}$ тул шугаман: {L(m, b)}.", f"The steps in $x$ are not equal. The rate is always ${F(d[0], xs[1]-xs[0])} = {F(d[1], xs[2]-xs[1])} = {rat(m)}$, so it is linear: {L(m, b)}."),
             ("$y$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваагаарай.", "Divide each change in $y$ by the change in $x$."), [f"Eq({m}*{x} + ({b}), {y})" for x, y in zip(xs, ys)])


@G.kind("find-the-mistake", 1, [([(0, 0), (2, 10), (4, 10), (6, 14)], 0), ([(0, 0), (1, 6), (4, 6), (6, 12)], 0), ([(0, 0), (3, 8), (5, 8), (6, 14)], 0)])
def _(p, _z):
    a, b = p[1], p[2]
    return P(f"График аялагчийн туулсан замыг үзүүлнэ. Сүхээ «${a[0]}$ ба ${b[0]}$ цагийн хооронд тэгш газраар явсан» гэв. Үнэндээ юу болсон бэ?", f"The graph shows how far a hiker has walked. Sukhee says “between hours ${a[0]}$ and ${b[0]}$ the path was flat”. What really happened?", ("Аялагч зогсож байсан", "the hiker was standing still"),
             [(("Тэгш замаар жигд явсан", "a steady walk on level ground"), "misread", ("График замын өндрийг биш, туулсан замын уртыг үзүүлнэ.", "The graph shows distance walked, not the height of the path.")), (("Буцаж явсан", "a walk back"), "misread", ("Туулсан зам нэмэгдээгүй.", "The distance did not change.")), (("Хамгийн хурдан явсан", "the fastest part of the walk"), "misread", ("Хурдан явбал график эгц өгсөнө.", "A fast part would be steep."))],
             (f"Энэ хугацаанд туулсан зам ${a[1]}$ км хэвээр байна. Хурд нь $0$ тул зогсжээ.", f"The distance stays at ${a[1]}$ km all that time. The speed is $0$, so the hiker had stopped."), ("Тэр хугацаанд туулсан зам хэдээр нэмэгдсэн бэ?", "By how much did the distance grow in that time?"), [f"Eq(Rational({b[1]} - {a[1]}, {b[0]} - {a[0]}), 0)"], fig=dfig(HOUR, KM, (0, 6), (0, 14), 1, 2, paths=[p]))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Функцийн хэд хэдэн санааг дараалан ашиглана.", "Use several ideas about functions one after another."),
         ("Утга бодох, тэгшитгэл бодох, тодорхойлогдох мужийг олох алхмуудыг нэгтгэх.", "Combine evaluating, solving and finding a domain."),
         ("Юу өгөгдсөн, юуг олохыг эхлээд ялгана.", "First sort out what is given and what is wanted."))


@H.kind("reverse", 1, [((1, 5), (2, 0), 26), ((3, 0), (1, -4), 17), ((2, 1), (3, 0), 27)])
def _(f, g, v):
    y = Q(v - g[1], g[0])
    x = Q(y - f[1], f[0])
    return P(f"$f(x) = {lin(*f)}$, $g(x) = {lin(*g)}$. Нэг тоог $f$-д оруулж, гарсан гаралтыг $g$-д оруулахад ${v}$ гарчээ. Эхний тоог олоорой.", f"$f(x) = {lin(*f)}$ and $g(x) = {lin(*g)}$. A number goes into $f$, the output goes into $g$, and ${v}$ comes out. Find the first number.", f"${x}$",
             [(f"${y}$", "partial-answer", ("Энэ нь $f$-ийн гаралт.", "That is the output of $f$.")), (f"${g[0]*(f[0]*v + f[1]) + g[1]}$", "swap-io", (f"${v}$ нь эцсийн гаралт, эхний оролт биш.", f"${v}$ is the final output, not the first input.")), (f"${rat(Q(Q(v - f[1], f[0]) - g[1], g[0]))}$", "order"), (f"${x + 1}$", "arith")],
             (f"${lin(*g, 'y')} = {v}$ тул $f$-ийн гаралт $y = {y}$. ${lin(*f)} = {y}$ тул $x = {x}$.", f"${lin(*g, 'y')} = {v}$, so the output of $f$ was $y = {y}$. Then ${lin(*f)} = {y}$ gives $x = {x}$."), ("Төгсгөлөөс нь эхлэн ухраарай.", "Work backwards from the end."), [f"Eq({g[0]}*({f[0]}*{x} + ({f[1]})) + ({g[1]}), {v})"])


@H.kind("multi-step", 2, [(3, -4, 1, 2), (5, 1, 2, -1), (4, 6, 1, -3)])
def _(m, b, n, c):
    x = Q(2 * c - b, m - 2 * n)
    return P(f"$f(x) = {lin(m, b)}$, $g(x) = {lin(n, c)}$. $x$-ийн ямар утганд $f(x) = 2g(x)$ байх вэ?", f"$f(x) = {lin(m, b)}$ and $g(x) = {lin(n, c)}$. For which $x$ is $f(x) = 2g(x)$?", f"$x = {rat(x)}$",
             [(f"$x = {rat(Q(c - b, m - n))}$", "partial-answer", ("$f(x) = g(x)$ тэгшитгэлийг бодсон байна. $2$-ыг ашиглаагүй.", "That solves $f(x) = g(x)$. The $2$ was not used.")), (f"$x = {rat(Q(c - b, m - 2*n))}$", "part-substituted", ("$2$ нь $g(x)$-ийн бүх гишүүнийг үржүүлнэ.", "The $2$ multiplies every term of $g(x)$.")), (f"$x = {rat(-x)}$", "sign-lost"), (f"$x = {rat(x + 1)}$", "arith")],
             (f"${lin(m, b)} = 2({lin(n, c)})$, ${lin(m, b)} = {lin(2*n, 2*c)}$, $x = {rat(x)}$.",) * 2, ("$g(x)$-ийг хаалтанд бичиж $2$-оор үржүүлээрэй.", "Write $g(x)$ in brackets and multiply by $2$."), [f"Eq({m}*{S(x)} + ({b}), 2*({n}*{S(x)} + ({c})))"])


@H.kind("multi-step", 2, [((2, 7), (5, 16), 10), ((-1, 9), (3, 1), 8), ((4, 3), (8, 5), 20)])
def _(p, q, x):
    m = Q(q[1] - p[1], q[0] - p[0])
    b = p[1] - m * p[0]
    v = m * x + b
    return P(f"$f$ шугаман функц, $f({p[0]}) = {p[1]}$, $f({q[0]}) = {q[1]}$. $f({x})$ утгыг олоорой.", f"$f$ is a linear function with $f({p[0]}) = {p[1]}$ and $f({q[0]}) = {q[1]}$. Find $f({x})$.", f"${rat(v)}$",
             [(f"${rat(m*x)}$", "forgot-constant"), (f"${rat(q[1] + m)}$", "one-step-off", ("$x$ хэдээр өссөнийг тооцоорой.", "Work out how much $x$ goes up by.")), (f"${rat(p[1] + q[1])}$", "arith", ("Хоёр гаралтыг нэмж болохгүй.", "The two outputs cannot simply be added.")), (f"${rat(m*x - b)}$", "sign-lost"), (f"${rat(v + 1)}$", "arith")],
             (f"$x$ нь ${q[0]-p[0]}$ нэгжээр өсөхөд утга ${q[1]-p[1]}$ нэгжээр өөрчлөгдөнө, налалт ${rat(m)}$. $f({x}) = {q[1]} + {br(m)} \\cdot {x - q[0]} = {rat(v)}$.", f"When $x$ goes up by ${q[0]-p[0]}$ the value changes by ${q[1]-p[1]}$, so the slope is ${rat(m)}$. $f({x}) = {q[1]} + {br(m)} \\cdot {x - q[0]} = {rat(v)}$."),
             ("Эхлээд налалтыг олоорой.", "Find the slope first."), [f"Eq({S(m)}*({p[0]}) + ({S(b)}), {p[1]})", f"Eq({S(m)}*({q[0]}) + ({S(b)}), {q[1]})", f"Eq({S(m)}*{x} + ({S(b)}), {S(v)})"])


@H.kind("recall", 2, [(1, -5), (1, 7), (2, -6)])
def _(a, b):
    r = Q(-b, a)
    d = f"x({lin(a, b)})"
    pr = lambda p, q: f"$x = {p},\\ x = {q}$"
    return P(f"$f(x) = {F(3, d)}$ функцийн тодорхойлогдох мужид орохгүй бүх тоог олоорой.", f"Find every number that is not in the domain of $f(x) = {F(3, d)}$.", pr(0, r),
             [(f"$x = {r}$", "partial-answer", ("Өөр нэг үржигдэхүүн ч тэг болж болно.", "The other factor can be zero too.")), (pr(0, -r), "sign-lost"), ("$x = 0$", "partial-answer", ("Хаалтан доторх илэрхийлэл ч тэг болж болно.", "The bracket can be zero too.")), (pr(3, r), "numerator-zero")],
             (f"Үржвэр тэг байхын тулд аль нэг үржигдэхүүн тэг байна: $x = 0$ эсвэл ${lin(a, b)} = 0$, $x = {r}$.", f"A product is zero when one of its factors is zero: $x = 0$ or ${lin(a, b)} = 0$, that is $x = {r}$."), ("Үржвэр хэзээ тэгтэй тэнцэх вэ?", "When is a product equal to zero?"), [f"Eq(0*({a}*0 + ({b})), 0)", f"Eq({r}*({a}*({r}) + ({b})), 0)"])


@H.kind("recall", 2, [(1, -5), (2, -8), (3, 12)])
def _(a, b):
    r = Q(-b, a)
    return P(f"$f(x) = \\sqrt{{{lin(a, b)}}}$ функцийн тодорхойлогдох мужийг тэнцэтгэл бишээр бичээрэй.", f"Write the domain of $f(x) = \\sqrt{{{lin(a, b)}}}$ as an inequality.", f"$x \\ge {r}$",
             [(f"$x > {r}$", "boundary", ("Тэгээс язгуур гарна: $\\sqrt{0} = 0$.", "Zero has a square root: $\\sqrt{0} = 0$.")), (f"$x \\le {r}$", "sign-lost", ("Нэг утга орлуулж тэнцэтгэл бишийн чиглэлийг шалгаарай.", "Test a value to check the direction.")), (f"$x \\ge {-r}$", "sign-lost"), ("$x \\ge 0$", "wrong-reason", ("$x$ биш, язгуурын доорх илэрхийлэл сөрөг байж болохгүй.", "It is the whole expression under the root that may not be negative, not $x$."))],
             (f"Язгуурын доорх тоо сөрөг байж болохгүй: ${lin(a, b)} \\ge 0$, $x \\ge {r}$.", f"The number under the root may not be negative: ${lin(a, b)} \\ge 0$, so $x \\ge {r}$."), ("Ямар тооны квадрат язгуур гардаггүй вэ?", "Which numbers have no square root?"), [f"Eq({a}*({r}) + ({b}), 0)", f"{a}*({r} + 1) + ({b}) > 0", f"{a}*({r} - 1) + ({b}) < 0"])


CLAIM = [("$f(2) = f(6)$ бол $f$ шугаман функц биш.", "If $f(2) = f(6)$, then $f$ is not linear.", 1, "Тогтмол функц $f(x) = 5$ нь $y = 0 \\cdot x + 5$ тул шугаман, $f(2) = f(6)$: өгүүлбэр худал. $f(x) = (x - 4)^2$ шугаман биш, $f(2) = f(6)$: өгүүлбэр үнэн.", "A constant function $f(x) = 5$ is linear ($y = 0 \\cdot x + 5$) with $f(2) = f(6)$, so the statement is false. $f(x) = (x - 4)^2$ is not linear and has $f(2) = f(6)$, so it is true."),
         ("Функцийн график $y$ тэнхлэгийг хоёр өөр цэгт огтолно.", "The graph of a function meets the $y$-axis at two different points.", 2, "Тэгвэл $x = 0$ гэсэн нэг оролтод хоёр гаралт харгалзана.", "Then the one input $x = 0$ would have two outputs."),
         ("$f$ функцийн хувьд $a \\ne b$ бол $f(a) \\ne f(b)$.", "For a function $f$, if $a \\ne b$ then $f(a) \\ne f(b)$.", 1, "$f(x) = 2x$ функцийн хувьд үнэн, $f(x) = x^2$ функцийн хувьд $f(-1) = f(1)$ тул худал.", "It is true for $f(x) = 2x$ and false for $f(x) = x^2$, where $f(-1) = f(1)$.")]


@H.kind("explain", 3, [0, 1, 2])
def _(i):
    m, e, k, a, b = CLAIM[i]
    o = [(("Үргэлж үнэн", "always true"), "wrong-reason", ("Эсрэг жишээ хайгаарай.", "Look for a counterexample.")), (("Заримдаа үнэн", "sometimes true"), "wrong-reason", ("Функцийн тодорхойлолтоор шалгаарай.", "Check it against the definition of a function.")), (("Хэзээ ч үнэн биш", "never true"), "wrong-reason", ("Үнэн байх жишээ хайгаарай.", "Look for an example where it is true.")), (("Зөвхөн шугаман функцийн хувьд үнэн", "true only for linear functions"), "wrong-reason", ("Шугаман ба шугаман биш хоёр жишээгээр шалгаарай.", "Test a linear and a non-linear example."))]
    return P(f"«{m[:-1]}» гэсэн өгүүлбэр үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"“{e[:-1]}.” Is this always true, sometimes true or never true?", o[k][0], [x for n, x in enumerate(o) if n != k],
             (a, b), ("Өгүүлбэр биелэх, биелэхгүй хоёр жишээ хайж үзээрэй.", "Look for one example where it holds and one where it fails."), None)


@H.kind("figure", 3, [(20,), (14,), (32,)])
def _(p):
    h = p // 2
    fig = geo_fig({"A": (0, 0), "B": (5, 0), "C": (5, 2.8), "D": (0, 2.8)}, [seg("A", "B", "x"), seg("B", "C"), seg("C", "D"), seg("D", "A")], height=130)
    return P(f"Тэгш өнцөгтийн периметр ${p}$ см, нэг тал нь $x$ см. Талбай нь $S(x) = x({h} - x)$. Энэ функцийн тодорхойлогдох мужийг тэнцэтгэл бишээр бичээрэй.", f"A rectangle has perimeter ${p}$ cm and one side of $x$ cm. Its area is $S(x) = x({h} - x)$. Write the domain of this function as an inequality.", f"$0 < x < {h}$",
             [(f"$0 < x < {p}$", "part-substituted", (f"Хоёр зэргэлдээ талын нийлбэр ${h}$ см.", f"Two neighbouring sides add up to ${h}$ cm.")), ("$x > 0$", "partial-answer", ("Нөгөө талын урт ч эерэг байх ёстой.", "The other side must be positive too.")), (f"$0 \\le x \\le {h}$", "boundary", ("Талын урт $0$ байж болохгүй.", "A side cannot have length $0$."))],
             (f"Хоёр тал хоёулаа эерэг урттай: $x > 0$, ${h} - x > 0$. Эндээс $0 < x < {h}$.", f"Both sides have positive length: $x > 0$ and ${h} - x > 0$, so $0 < x < {h}$."), (f"Нөгөө талын урт ${h} - x$ ямар байх ёстой вэ?", f"What must be true of the other side, ${h} - x$?"), [f"Eq(2*(3 + ({h} - 3)), {p})", f"Eq({h} - {h}, 0)"], fig=fig)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Функцийн тодорхойлолтыг бүтээлчээр ашиглана.", "Use the definition of a function in a new way."),
         ("Функцийн тэмдэглэгээг гүнзгий ойлгох.", "Understand function notation in depth."),
         ("Оролтыг тохируулан сонгож үзнэ.", "Choose the input that helps."))


@X.kind("multi-step", 4, [(3, 2, 5), (10, 1, 6), (-4, 3, 5)])
def _(a, k, n):
    v = a
    s = [a]
    for i in range(1, n):
        v += k * i
        s.append(v)
    kn = "n" if k == 1 else f"{k}n"
    return P(f"$f(1) = {a}$ бөгөөд бүх натурал $n$-ийн хувьд $f(n + 1) = f(n) + {kn}$. $f({n})$ утгыг олоорой.", f"$f(1) = {a}$ and $f(n + 1) = f(n) + {kn}$ for every natural number $n$. Find $f({n})$.", f"${v}$",
             [(f"${v + k*n}$", "one-step-off"), (f"${s[-2]}$", "one-step-off"), (f"${a + k*n}$", "part-substituted", ("Алхам бүрд нэмэгдэх тоо өөр өөр.", "The amount added changes at each step.")), (f"${a + k*(n-1)*(n-1)}$", "arith")],
             (f"Дараалан бодвол ${', '.join(f'f({i+1}) = {x}' for i, x in enumerate(s))}$.", f"Step by step: ${', '.join(f'f({i+1}) = {x}' for i, x in enumerate(s))}$."), ("$n = 1$ гэж орлуулаад $f(2)$ утгыг олоорой.", "Put $n = 1$ to get $f(2)$."), [f"Eq({a} + {k}*{n-1}*{n}/2, {v})"])


@X.kind("multi-step", 4, [(2, 1, 6, 8, 7), (3, -1, 9, 2, 11), (2, 3, 4, 1, 13)])
def _(p, q, m, b, z):
    x = Q(z - q, p)
    v = m * x + b
    return P(f"Бүх $x$-ийн хувьд $f({lin(p, q)}) = {lin(m, b)}$. $f({z})$ утгыг олоорой.", f"For every $x$, $f({lin(p, q)}) = {lin(m, b)}$. Find $f({z})$.", f"${v}$",
             [(f"${m*z + b}$", "part-substituted", (f"${z}$ нь $x$ биш, бүтэн оролт.", f"${z}$ is the whole input, not $x$.")), (f"${x}$", "partial-answer", (f"Энэ нь ${lin(p, q)} = {z}$ байх $x$.", f"That is the $x$ with ${lin(p, q)} = {z}$.")), (f"${m*(p*z + q) + b}$", "order"), (f"${v + m}$", "one-step-off")],
             (f"Оролт ${z}$ байхын тулд ${lin(p, q)} = {z}$, $x = {x}$. Тэгвэл $f({z}) = {m} \\cdot {x} {sg(b)} = {v}$.", f"The input is ${z}$ when ${lin(p, q)} = {z}$, that is $x = {x}$. Then $f({z}) = {m} \\cdot {x} {sg(b)} = {v}$."), (f"${lin(p, q)}$ хэзээ {W(z, 'com')} тэнцэх вэ?", f"When does ${lin(p, q)}$ equal ${z}$?"), [f"Eq({p}*{x} + ({q}), {z})", f"Eq({m}*{x} + {b}, {v})"])


@X.kind("multi-step", 4, [(3, 2), (2, 3), (4, 3)])
def _(n, k):
    A_, B_ = st(range(1, n + 1)), "\\{" + ",\\ ".join("abcd"[:k]) + "\\}"
    v = k**n
    return P(f"Оролтын олонлог ${A_}$, гаралтыг ${B_}$ олонлогоос авна. Ийм хэдэн өөр функц байх вэ? Бүх гаралтыг ашиглах албагүй.", f"The inputs are ${A_}$ and the outputs come from ${B_}$. How many different functions are there? Not every output has to be used.", f"${v}$",
             [(f"${n*k}$", "arith", ("Оролт бүрийн боломжийн тоог нэмэхгүй, үржүүлнэ.", "The choices for the inputs multiply, they do not add.")), (f"${n**k}$" if n**k != v else f"${v-1}$", "swap-io"), (f"${v - k}$", "output-repeat", ("Нэг л гаралттай функцүүдийг хассан байна. Бүх гаралтыг ашиглах албагүй.", "The functions with only one output were left out. Not every output has to be used.")), (f"${v // 2}$", "arith")],
             (f"Оролт бүрд ${k}$ боломж бий: ${' \\cdot '.join([str(k)] * n)} = {v}$.", f"Each input has ${k}$ choices: ${' \\cdot '.join([str(k)] * n)} = {v}$."), ("$1$ гэсэн оролтод хэдэн боломж байна вэ? $2$-т хэд вэ?", "How many choices are there for the input $1$? For $2$?"), [f"Eq({k}**{n}, {v})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
