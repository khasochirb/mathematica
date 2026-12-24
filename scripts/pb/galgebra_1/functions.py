# -*- coding: utf-8 -*-
"""Algebra 1 · Introduction to functions.

Skill: treat a function as a rule with exactly one output for each input, move
between f(x) = k read forwards and backwards, find which inputs are allowed and
which outputs appear, and say what a graph means in its own units.
What goes wrong: a repeated output called a fault, f(x + 2) read as f(x) + 2,
input and output swapped, the range read from the ends only, a zero denominator
cancelled away, a flat or high piece of a graph misread.
Can do it: chain several functional facts, find an unknown coefficient or
domain from given outputs, and explain a story graph from its axes.
"""
from bank_kit import WHY, F, P, Part, Q, S, W, big, geo_fig, lin, par, plane, pt, rat, seg, sg, table  # noqa: F401

UNIT, PREFIX = "functions", "alg1-fn"
TITLE = ("Функцийн үндэс", "Introduction to Functions")
BLURB = ("Оролт бүрд нэг гаралт гэсэн дүрэм, $f(x)$ тэмдэглэгээ, гаралтаас оролтыг олох, тодорхойлогдох муж ба утгын муж, бодит байдлын графикийг унших.",
         "The one-output rule, $f(x)$ notation, going back from an output to its input, domain and range, and reading graphs of real situations.")
MASTERY = {
    "skill": ("Функцийг хос, хүснэгт, томьёо, графикаар уншиж, оролт ба гаралтыг хоёр тийш нь олно.",
              "Read a function from pairs, a table, a rule or a graph, and go both ways between inputs and outputs."),
    "mistakes": [
        ("Давтагдсан гаралтыг алдаа гэж үзэх.", "Calling a repeated output a fault."),
        ("$f(x + 2)$-ыг $f(x) + 2$ гэж бодох.", "Reading $f(x + 2)$ as $f(x) + 2$."),
        ("$f(x) = k$ үед $k$-г оролт гэж орлуулах.", "Putting $k$ in as the input when $f(x) = k$."),
        ("Утгын мужийг зөвхөн завсрын хоёр захын утгаар олох.", "Finding the range from the two ends of the interval only."),
        ("Графикийн өндрийг хурд гэж, тэгш хэсгийг буруу унших.", "Taking the height of a graph for speed and misreading a flat piece."),
    ],
    "canDo": ("Функцийн тухай хэд хэдэн мэдээллийг холбож үл мэдэгдэх коэффициент, мужийг олж, графикийн үйл явдлыг тэнхлэгийн нэгжээр нь тайлбарлана.",
              "Link several facts about a function to find an unknown coefficient or domain, and explain the story of a graph in the units of its axes."),
}
WHY.update({
    "flip": ("Тэнцэтгэл бишийн тэмдэг эсрэг байна. Нэг тоо авч шалгаарай.", "The inequality points the wrong way. Test one number."),
    "strict": ("Захын утга орох эсэхийг дахин шалгаарай.", "Check again whether the end value counts."),
    "sign": ("Тооцоонд нэг тэмдгийг алджээ.", "A sign was lost in the working."),
    "input-order": ("Оролтуудаар нь биш, гаралтуудаар нь эрэмбэлнэ.", "Order them by the outputs, not by the inputs."),
    "reversed": ("Ихээс бага руу эрэмбэлжээ.", "That goes from the largest to the smallest."),
    "two-swapped": ("Хоёр утгын байр солигджээ. Гурван гаралтыг олоод дахин жишээрэй.", "Two of the values changed places. Find the three outputs and compare again."),
    "one-of-two": ("Энэ нь зөвхөн нэг шийд. Өөр шийд бий.", "That is only one solution. There is another."),
    "student": ("Энэ нь бодлогод өгсөн алдаатай хариу.", "That is the wrong answer given in the problem."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def ls(vals, x=None):
    """2, 5, 7 or x = 2, x = 5, in one pair of dollars."""
    return "$" + ",\\ ".join((f"{x} = " if x else "") + rat(v) for v in vals) + "$"


def st(vals):
    return "$\\{" + ",\\ ".join(rat(v) for v in vals) + "\\}$"


def ps(*pairs):
    return "\\{" + ",\\ ".join(f"({a},\\ {b})" for a, b in pairs) + "\\}"


def qd(a, b, c, x="x"):
    """ax^2 + bx + c."""
    t = {1: "", -1: "-"}.get(a, rat(a)) + f"{x}^2"
    if b:
        t += f" {'-' if b < 0 else '+'} {'' if abs(b) == 1 else rat(abs(Q(b)))}{x}"
    return t + (f" {sg(c)}" if c else "")


def rev(m, b):
    """b - 2x for a negative slope."""
    return lin(m, b) if m > 0 or b <= 0 else f"{b} - {lin(-m, 0)}"


def ev(path, x):
    for (a, b), (c, d) in zip(path, path[1:]):
        if a <= x <= c:
            return b + Q(d - b, c - a) * (x - a)
    raise ValueError(x)


def cross(path, k):
    o = set()
    for (a, b), (c, d) in zip(path, path[1:]):
        if b != d and min(b, d) <= k <= max(b, d):
            o.add(a + Q(k - b) * Q(c - a, d - b))
    return sorted(o)


def on(path, x, y):
    """sympy: (x, y) is on the piece of the broken line above x."""
    for (a, b), (c, d) in zip(path, path[1:]):
        if a <= x <= c:
            return f"Eq({b} + {S(Q(d - b, c - a))}*({S(x)} - ({a})), {S(y)})"


def I(a, b, x="x", s="\\le"):
    return f"${rat(a)} {s} {x} {s} {rat(b)}$"


def tug(v):
    return (f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks")


def dfig(xl, yl, x, y, xs, ys, **kw):
    """A graph from a story: named axes at the left and bottom; the (mn, en) pair."""
    return tuple(plane(x=x, y=y, data=True, xStep=xs, yStep=ys, xLabel=xl[k], yLabel=yl[k], **{a: list(b) for a, b in kw.items()}) for k in (0, 1))


def chain(xs, vals):
    """f(a) < f(b) < f(c), and the wrong orders of the same three."""
    o = [x for _, x in sorted(zip(vals, xs))]
    c = lambda t: "$" + " < ".join(f"f({x})" for x in t) + "$"
    w = [(c(sorted(xs)), "input-order"), (c(o[::-1]), "reversed"), (c([o[1], o[0], o[2]]), "two-swapped"), (c([o[0], o[2], o[1]]), "two-swapped")]
    return c(o), w, [f"{S(a)} < {S(b)}" for a, b in zip(sorted(vals), sorted(vals)[1:])]


BOLD, SARAA, NOMIN, TEMUULEN = ("Болд", "Bold"), ("Сараа", "Saraa"), ("Номин", "Nomin"), ("Тэмүүлэн", "Temuulen")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хамаарал ба функц", "Relations and functions"),
         ("Функцийн оролт бүр яг нэг гаралттай. Гаралт давтагдаж болно.", "Each input of a function has exactly one output. Outputs may repeat."),
         ("Хамаарал функц болох эсэхийг зураг, хос, хүснэгт, графикаас шийдэх.", "Decide from a diagram, pairs, a table or a graph whether a relation is a function."),
         ("Нэг оролтоос хоёр өөр гаралт гарч байгаа эсэхийг шалгана.", "Check whether one input leads to two different outputs."))


@A.kind("figure", 1, [("A1 A3 B2 C2 D1 D3 D4",), ("A2 B1 B3 B4 C3 D4",), ("A1 A2 A3 B3 C1 C2 C4 D4",)])
def _(e):
    e = e.split()
    m = {L: sum(x[0] == L for x in e) for L in "ABCD"}
    v, many = len(e) - 4, [L for L in m if m[L] > 1]
    al = sum(m[L] for L in many)
    pts = {**{L: (0, 3 - i) for i, L in enumerate("ABCD")}, **{str(i + 1): (4, 3 - i) for i in range(4)}}
    return P("Зурагт зүүн талын үсэг бүр оролт, баруун талын тоо бүр гаралт. Хэрчим бүр оролтыг гаралттай нь холбоно. Энэ хамаарлыг функц болгохын тулд хамгийн цөөндөө хэдэн хэрчим арилгах вэ?",
             "In the diagram the letters on the left are inputs and the numbers on the right are outputs. Each segment joins an input to an output. What is the least number of segments to erase to make this relation a function?",
             n(v), [(n(len(many)), "halfway", ("Энэ нь олон гаралттай оролтын тоо. Тэдгээр оролтын илүү хэрчим бүрийг арилгана.", "That counts the inputs with several outputs. Every extra segment has to go.")),
                    (n(al), "too-many", ("Олон гаралттай оролт бүрд нэг хэрчмийг үлдээж болно.", "One segment may stay at each of those inputs.")),
                    (n(len(e)), "too-many", ("Энэ нь бүх хэрчмийн тоо. Оролт бүрд нэг нь үлдэнэ.", "That is the number of all the segments. One stays at each input."))],
             (f"${len(e)}$ хэрчим, $4$ оролт байна. Оролт бүрд нэг хэрчим үлдээхэд ${len(e)} - 4 = {v}$ хэрчим арилна.", f"There are ${len(e)}$ segments and $4$ inputs. One segment stays at each input, so ${len(e)} - 4 = {v}$ are erased."),
             ("Үсэг бүрээс хэдэн хэрчим гарч байгааг тоолоорой.", "Count the segments that leave each letter."), ["Eq(" + "+".join(f"({m[L]}-1)" for L in m) + f", {v})"],
             fig=geo_fig(pts, [seg(x[0], x[1]) for x in e], show=tuple(pts), height=190))


@A.kind("direct", 1, [(5,), (16,), (12,)])
def _(s):
    o = [k for k in range(10, 100) if k // 10 + k % 10 == s]
    v = len(o)
    half = len({tuple(sorted(str(k))) for k in o})
    return P(f"$f$ функц хоёр оронтой натурал тоо бүрд цифрүүдийнх нь нийлбэрийг харгалзуулна. Жишээлбэл, $f(47) = 11$. $f(n) = {s}$ байх хэдэн $n$ байгаа вэ?", f"The function $f$ sends each two-digit number to the sum of its digits. For example, $f(47) = 11$. How many $n$ have $f(n) = {s}$?",
             n(v), [(n(half), "halfway", ("Цифрүүдийнх нь байрыг сольсон тоо өөр оролт.", "The number with its digits swapped is a different input.")), (n(1), "output-repeat", ("Олон оролт нэг гаралттай байж болно.", "Many inputs may share one output.")), (n(v - 1), "arith", ("Нэг тоо орхигджээ. Тоонуудыг эрэмбээр нь бичээрэй.", "One number is missing. List them in order.")), (n(v + 1), "arith", ("Нэгээр илүү байна. Цифр $9$-өөс их байж болохгүй, эхний цифр $0$ байж болохгүй.", "That is one too many. A digit is at most $9$, and the first digit is not $0$."))],
             (f"${',\\ '.join(map(str, o))}$: нийт ${v}$ оролт. Гаралт давтагдаж байгаа ч энэ нь функц хэвээр.", f"${',\\ '.join(map(str, o))}$: that is ${v}$ inputs. The output repeats, and this is still a function."),
             ("Аравтын оронгийн цифрийг бага тооноос нь эхлэн өөрчилж үзээрэй.", "Go through the possible tens digits in order."), ["Eq(" + "+".join(f"({k // 10}+{k % 10}-{s}+1)" for k in o) + f", {v})"])


@A.kind("figure", 2, [((2, None, 5, 9), (4, 7, 7, 1)), ((None, -3, 0, 4), (6, 2, 6, 5)), ((1, 3, None, 8), (-2, 0, -2, 3))])
def _(xs, ys):
    y = ys[xs.index(None)]
    known = [x for x in xs if x is not None]
    bad = [x for x, t in zip(xs, ys) if x is not None and t != y]
    ok = [x for x in known if x not in bad][0]
    c = lambda v: "?" if v is None else n(v)
    t = table(["$x$", *map(c, xs)], [["$y$", *map(n, ys)]])
    return P(f"Хүснэгтийн нэг оролт арилсан, гэхдээ энэ хамаарал функц гэдэг нь мэдэгдэж байгаа. Арилсан оролт ямар тоонууд байж болохгүй вэ? Бүгдийг бичээрэй.{t}", f"One input in the table is smudged. The relation is known to be a function. Which numbers can the smudged input not be? Write all of them.{t}",
             ls(bad), [(ls(known), "output-repeat", (f"${ok}$ байж болно: ижил хос хоёр удаа бичигдэхэд гаралт өөрчлөгдөхгүй.", f"${ok}$ is allowed: the same pair is just written twice.")), (n(ok), "swap", ("Эсрэгээр нь авчээ. Энэ тоо байхад гаралт зөрөхгүй.", "It is the other way round. With this number the outputs agree.")), (n(bad[0]), "one-of-two", ("Өөр нэг тоо бас болохгүй.", "One more number is impossible too.")), (n(y), "swap-io", ("Энэ нь гаралт. Оролтуудыг жишнэ.", "That is an output. Compare the inputs."))],
             (f"Арилсан оролтын гаралт ${y}$. {ls(bad)[:-1]}$ оролтууд өөр гаралттай тул тэдгээрийн аль нь ч байж болохгүй. ${ok}$ оролтын гаралт бас ${y}$ тул зөрчилгүй.", f"The smudged input has the output ${y}$. The inputs {ls(bad)} have other outputs, so neither is possible. The input ${ok}$ also has the output ${y}$, so nothing is broken."),
             ("Мэдэгдэж байгаа оролт бүрийг арилсан тооны оронд тавьж үзээрэй.", "Try each known input in place of the smudged one."), [f"Ne({ys[xs.index(b)]}, {y})" for b in bad] + [f"Eq({ys[xs.index(ok)]} - ({y}), 0)"])


@A.kind("figure", 2, [([(-5, -2), (2, 1), (-1, 3), (5, 5)],), ([(-4, 4), (3, 0), (-2, -2), (5, -4)],), ([(-5, 1), (0, 4), (-3, -3), (4, -1)],)])
def _(p):
    hi, lo = p[1][0], p[2][0]
    y1, y2 = sorted((p[1][1], p[2][1]))
    a, b = p[0][0], p[3][0]
    return P("Энэ график функцийг дүрслэхгүй. Ямар $x$-д босоо шулуун графикийг нэгээс олон цэгт огтлох вэ? Давхар тэнцэтгэл бишээр бичээрэй.", "This is not the graph of a function. For which $x$ does the vertical line at that value meet the graph at more than one point? Write a double inequality.",
             I(lo, hi), [(I(lo, hi, s="<"), "strict", (f"$x = {lo}$ ба $x = {hi}$ шулуунууд графикийг тус бүр хоёр цэгт огтолно.", f"The lines $x = {lo}$ and $x = {hi}$ each meet the graph at two points.")), (I(y1, y2), "axis-swap", ("$y$ тэнхлэгээс уншжээ. Босоо шулууны байрлалыг $x$ тэнхлэг заана.", "That was read from the $y$-axis. A vertical line is placed by the $x$-axis.")), (I(a, b), "misread", ("Энэ нь графикийн бүх $x$. Зарим хэсэгт нь огтлолцол ганц байна.", "Those are all the $x$ of the graph. In some parts there is only one meeting point."))],
             (f"График $x = {hi}$ хүрээд буцаж, $x = {lo}$ дээр дахин баруун тийш эргэнэ. Энэ хоёр шулууны хооронд гурван, хоёр шулуун дээр нь тус бүр хоёр огтлолцол байна.", f"The graph turns back at $x = {hi}$ and turns to the right again at $x = {lo}$. Between these lines there are three meeting points, and on each of the two lines there are two."),
             ("Босоо шулууныг зүүнээс баруун тийш гүйлгэж төсөөлөөрэй.", "Imagine sliding a vertical line from left to right."), [on(p[:2], lo, ev(p[:2], lo)), f"Ne({S(ev(p[:2], lo))}, {p[2][1]})", f"Ne({S(ev(p[2:], hi))}, {p[1][1]})"], fig=plane(paths=[p]))


@A.kind("reverse", 3, [(3, -8, 7), (2, 5, -1), (4, -9, 11)])
def _(m, q, r):
    k1, k3 = Q(-q, m - 1), Q(r - q, m)
    a = sorted({k1, Q(r), k3})
    e = lin(m, q, "k")
    return P(f"$k$-ийн ямар утгуудад ${ps(('k', 1), (e, 5), (r, 2))}$ хамаарал функц болохгүй вэ? Бүгдийг бичээрэй.", f"For which values of $k$ is the relation ${ps(('k', 1), (e, 5), (r, 2))}$ not a function? Write all of them.",
             ls(a, "k"), [(ls([k1], "k"), "partial-answer", ("Зөвхөн эхний хоёр оролтыг жишсэн байна. Гурав дахь хос бас бий.", "Only the first two inputs were compared. There is a third pair.")), (ls(sorted([r, k3]), "k"), "partial-answer", ("Эхний хоёр оролт хоорондоо тэнцэж болохыг орхижээ.", "The first two inputs can also be equal to each other.")), (ls([r], "k"), "partial-answer", ("Хоёр дахь хосын оролтыг жишээгүй байна.", "The input of the second pair was not compared."))],
             (f"Гурван гаралт өөр тул аль ч хоёр оролт тэнцвэл функц болохгүй. $k = {e}$ үед $k = {rat(k1)}$. $k = {r}$ үед эхний ба гурав дахь оролт тэнцэнэ. ${e} = {r}$ үед $k = {rat(k3)}$.", f"The three outputs differ, so the relation fails when any two inputs are equal. $k = {e}$ gives $k = {rat(k1)}$. At $k = {r}$ the first and third inputs are equal. ${e} = {r}$ gives $k = {rat(k3)}$."),
             ("Гурван оролтыг хос хосоор нь тэнцүүлж үзээрэй.", "Set the three inputs equal two at a time."), [f"Eq({m}*({S(k1)})+({q}), {S(k1)})", f"Eq({m}*({S(k3)})+({q}), {r})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Функцийн тэмдэглэгээ", "Function notation"),
         ("Хаалтан доторх илэрхийллийг бүтнээр нь $x$ бүрийн оронд тавина.", "The whole expression in the brackets replaces every $x$."),
         ("Функцийн утгыг тоо ба илэрхийлэл дээр олж, утгуудыг жиших.", "Find values of a function at numbers and expressions, and compare them."),
         ("Орлуулахдаа хаалт хэрэглээд дараа нь хялбарчилна.", "Substitute with brackets, then simplify."))


@B.kind("direct", 1, [(7, -3), (2, -4), (10, -5)])
def _(c, x):
    v = c - x * x
    return P(f"$f(x) = {c} - x^2$ бол $f({x})$ утгыг олоорой.", f"If $f(x) = {c} - x^2$, find $f({x})$.", n(v),
             [(n(c + x * x), "sign", ("Сөрөг тоог квадрат зэрэгт дэвшүүлэхэд эерэг тоо гарна. Дараа нь түүнийг хасна.", "The square of a negative number is positive, and it is subtracted.")), (n(c + 2 * -x), "doubled", ("Квадрат зэрэг нь $2$-оор үржүүлэх биш.", "Squaring is not multiplying by $2$.")), (n(-v), "order", ("Хасах үйлдлийн дарааллыг сольжээ.", "The subtraction was done the wrong way round."))],
             (f"$f({x}) = {c} - ({x})^2 = {c} - {x*x} = {v}$.",) * 2, (f"${x}$ тоог хаалттай орлуулж, эхлээд квадратыг нь олоорой.", f"Put ${x}$ in with brackets and square it first."), [f"Eq({c}-({x})**2, {v})"])


@B.kind("reverse", 2, [(-4, 3, 11, -2), (7, -2, 1, 4), (-1, 4, -9, -3)])
def _(b, p, v, q):
    a = Q(v - b, p)
    r = a * q + b
    return P(f"$f(x) = ax {sg(b)}$ ба $f({p}) = {v}$. $f({q})$ утгыг олоорой.", f"$f(x) = ax {sg(b)}$ and $f({p}) = {v}$. Find $f({q})$.", n(r),
             [(n(a), "halfway", ("Энэ нь $a$. Дараа нь $f$-ийн утгыг олно.", "That is $a$. The value of $f$ comes next.")), (n(a * q), "forgot-constant", (f"${b}$ гишүүнийг орхижээ.", f"The term ${b}$ was left out.")), (n(a * q - b), "sign")],
             (f"${lin(p, 0, 'a')} {sg(b)} = {v}$, эндээс $a = {rat(a)}$. $f({q}) = {rat(a)} \\cdot ({q}) {sg(b)} = {rat(r)}$.", f"${lin(p, 0, 'a')} {sg(b)} = {v}$, so $a = {rat(a)}$. $f({q}) = {rat(a)} \\cdot ({q}) {sg(b)} = {rat(r)}$."),
             (f"$f({p}) = {v}$ гэдгээс эхлээд $a$-г олоорой.", f"Use $f({p}) = {v}$ to find $a$ first."), [f"Eq({S(a)}*({p})+({b}), {v})", f"Eq({S(a)}*({q})+({b}), {S(r)})"])


@B.kind("figure", 1, [([(-5, 2), (-2, -4), (1, 3), (5, -1)], -2, 1), ([(-4, -3), (0, 5), (3, -2), (6, 1)], 0, 3), ([(-6, 1), (-3, 4), (2, -1), (5, 5)], 2, -3)])
def _(p, a, b):
    u, v = ev(p, a), ev(p, b)
    r = 2 * u - v
    return P(f"$y = f(x)$ функцийн графикаас $2f({a}) - f({b})$ илэрхийллийн утгыг олоорой.", f"Use the graph of $y = f(x)$ to find the value of $2f({a}) - f({b})$.", n(r),
             [(n(u - v), "forgot-factor", (f"$f({a})$ утгыг $2$-оор үржүүлээгүй байна.", f"$f({a})$ was not multiplied by $2$.")), (n(2 * u + v), "sign"), (n(2 * (u - v)), "order", (f"$2$ нь зөвхөн $f({a})$ утгыг үржүүлнэ.", f"The $2$ multiplies only $f({a})$.")), (n(2 * v - u), "swap", ("Хоёр утгын байрыг сольжээ.", "The two values were swapped."))],
             (f"$f({a}) = {u}$, $f({b}) = {v}$. $2 \\cdot {par(u)} - {par(v)} = {r}$.",) * 2, (f"$x = {a}$ ба $x = {b}$ дээр графикийн $y$-ийг уншаарай.", f"Read the $y$ of the graph at $x = {a}$ and at $x = {b}$."),
             [on(p, a, u), on(p, b, v), f"Eq(2*({S(u)})-({S(v)}), {S(r)})"], fig=plane(paths=[p]))


@B.kind("compare", 2, [("\\frac{12}{x - 1}", "12/(({})-1)", (-2, 0, 4)), ("\\frac{10}{3 - x}", "10/(3-({}))", (1, 4, -2)), ("\\frac{-6}{x + 2}", "-6/(({})+2)", (-3, 0, 1))])
def _(t, s, xs):
    vals = [Q(eval(s.format(x).replace("/", "//"))) for x in xs]
    ans, wrong, ch = chain(xs, vals)
    lst = ", ".join(f"$f({x})$" for x in xs)
    val = ", ".join(f"$f({x}) = {v}$" for x, v in zip(xs, vals))
    return P(f"$f(x) = {t}$. {lst} утгуудыг багаас нь эхлэн $<$ тэмдгээр холбож бичээрэй. Тоог нь биш, $f({xs[0]})$ гэх мэт тэмдэглэгээг нь бичээрэй.", f"$f(x) = {t}$. Write the values {lst} in order from the smallest, joined by the sign $<$. Write $f({xs[0]})$ and so on, not the numbers.",
             ans, wrong, (f"{val}. Эндээс {ans}.", f"{val}. So {ans}."), ("Хуваарийн тэмдгийг анхаараарай.", "Watch the sign of the denominator."), [f"Eq({s.format(x)}, {v})" for x, v in zip(xs, vals)] + ch)


@B.kind("direct", 2, [(2, 5, 4), (-3, 1, 2), (4, -7, 3)])
def _(m, b, c):
    k = m * c + b
    return P(f"$f(x) = {lin(m, b)}$ бол $f({c} - x)$ илэрхийллийг хялбарчлаарай.", f"If $f(x) = {lin(m, b)}$, simplify $f({c} - x)$.", f"${lin(-m, k)}$",
             [(f"${lin(-1, k)}$", "part-substituted", (f"$x$-ийн өмнөх үржүүлэгч бүтэн ${c} - x$ илэрхийллийг үржүүлнэ.", f"The factor of $x$ multiplies the whole of ${c} - x$.")), (f"${lin(m, k)}$", "sign", ("Хаалт задлахад $x$-ийн тэмдэг алдагджээ.", "The sign of $x$ was lost when the bracket was opened.")), (f"${lin(-m, c - b)}$", "outside", (f"${c}$ тооноос $f(x)$-ийг хасжээ. Оролт нь ${c} - x$ байх ёстой.", f"$f(x)$ was subtracted from ${c}$. The input should be ${c} - x$."))],
             (f"$f({c} - x) = {m}({c} - x) {sg(b)} = {lin(-m, m*c)} {sg(b)} = {lin(-m, k)}$.",) * 2, (f"$x$-ийн оронд $({c} - x)$ гэж хаалттай бичээрэй.", f"Write $({c} - x)$, with brackets, in place of $x$."), [f"Eq(expand({m}*({c}-x)+({b})), {-m}*x+({k}))"])


@B.kind("compare", 2, [(3, 5, 2, 4), (-2, 9, 1, 6), (5, 4, 3, 4)])
def _(m, b, p, q):
    f = lambda x: m * x + b
    s = f(p) + f(q)
    return P(f"$f(x) = {lin(m, b)}$. $f({p}) + f({q})$ нийлбэр $f({p+q})$ утгаас хэдээр их вэ?", f"$f(x) = {lin(m, b)}$. By how much is the sum $f({p}) + f({q})$ greater than $f({p+q})$?", n(b),
             [(n(0), "additive", (f"${p} + {q} = {p+q}$ боловч $f({p}) + f({q})$ ба $f({p+q})$ тэнцүү биш. ${b}$ гишүүн хоёр удаа нэмэгдэнэ.", f"${p} + {q} = {p+q}$, but $f({p}) + f({q})$ and $f({p+q})$ are not equal. The term ${b}$ is added twice.")), (n(2 * b), "arith", (f"$f({p+q})$ утгад ч ${b}$ нэг удаа орно.", f"The value $f({p+q})$ also contains ${b}$ once.")), (n(s), "halfway", ("Энэ нь нийлбэр өөрөө. Зөрүүг нь олно.", "That is the sum itself. Find the difference."))],
             (f"$f({p}) + f({q}) = {par(f(p))} + {par(f(q))} = {s}$, $f({p+q}) = {f(p+q)}$. Зөрүү ${s} - {par(f(p+q))} = {b}$: ${b}$ гишүүн нийлбэрт хоёр, $f({p+q})$ утгад нэг удаа орсон.", f"$f({p}) + f({q}) = {par(f(p))} + {par(f(q))} = {s}$ and $f({p+q}) = {f(p+q)}$. The difference is ${s} - {par(f(p+q))} = {b}$: the term ${b}$ is in the sum twice and in $f({p+q})$ once."),
             ("Гурван утгыг тус бүрд нь бодоорой.", "Work out the three values one by one."), [f"Eq(({m}*{p}+{b})+({m}*{q}+{b})-({m}*{p+q}+{b}), {b})"])


@B.kind("modelling", 2, [(8000, 15000), (12000, 20000), (6500, 18000)])
def _(p, f):
    return P(f"$n$ цамцан дээр зураг хэвлэх үнэ $C(n) = {p}n + {f}$ төгрөг. $C(n + 1) - C(n)$ ялгаврыг олоорой.", f"Printing a picture on $n$ T-shirts costs $C(n) = {p}n + {f}$ tugriks. Find the difference $C(n + 1) - C(n)$.", tug(p),
             [(tug(p + f), "constant-kept", (f"Энэ нь $C(1)$. ${f}$ гишүүн хасахад арилна.", f"That is $C(1)$. The term ${f}$ cancels in the subtraction.")), (tug(f), "constant-kept", ("Энэ нь цамцны тооноос хамаарахгүй хэсэг.", "That is the part that does not depend on the number of T-shirts.")), ((f"${p}n + {p}$ төгрөг", f"${p}n + {p}$ tugriks"), "forgot-subtract", ("$C(n)$-ийн $n$-тэй гишүүнийг хасаагүй байна.", "The term of $C(n)$ with $n$ was not subtracted."))],
             (f"$C(n + 1) = {p}(n + 1) + {f} = {p}n + {p} + {f}$. $C(n)$-ийг хасахад ${p}$ үлдэнэ. Энэ нь дараагийн нэг цамцны нэмэлт үнэ.", f"$C(n + 1) = {p}(n + 1) + {f} = {p}n + {p} + {f}$. Subtracting $C(n)$ leaves ${p}$. It is the extra cost of one more T-shirt."),
             ("$n$-ийн оронд $(n + 1)$ гэж бичээд $C(n)$-ийг хасаарай.", "Write $(n + 1)$ in place of $n$, then subtract $C(n)$."), [f"Eq(expand({p}*(n+1)+{f}-({p}*n+{f})), {p})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Эхний мөрөө бичих", "Write the first line"),
         ("Зөвхөн эхний мөрийг бичнэ. Цааш нь бодох шаардлагагүй.", "Write only the first line. Nothing has to be solved."),
         ("Өгүүлбэр, график, орлуулгыг функцийн тэмдэглэгээнд хөрвүүлэх.", "Turn a sentence, a graph fact or a substitution into function notation."),
         ("Аль нь оролт, аль нь гаралт болохыг эхлээд тодорхойлно.", "Decide first what is the input and what is the output."))


C6 = [(3, "$x = 3$ үед $f$-ийн график $g$-ийн графикаас дээгүүр байрлана.", "At $x = 3$ the graph of $f$ is above the graph of $g$.", "f(3) > g(3)", [("f(3) < g(3)", "flip", ("Дээгүүр байгаа график их утгатай.", "The higher graph has the greater value.")), ("3 > g(3)", "swap-io", ("$3$ нь оролт. $f$-ийн утга нь $f(3)$.", "$3$ is the input. The value of $f$ is $f(3)$.")), ("f(3) > 0", "misread", ("Энэ нь $x$ тэнхлэгээс дээгүүр гэсэн үг.", "That says the graph is above the $x$-axis."))], "Дээгүүр байрлах нь гаралт их гэсэн үг.", "Being higher means having the greater output."),
      (-1, "$x = -1$ үед $f$ ба $g$ функцийн графикууд огтлолцоно.", "At $x = -1$ the graphs of $f$ and $g$ meet.", "f(-1) = g(-1)", [("f(-1) = 0", "misread", ("Энэ нь $x$ тэнхлэгтэй огтлолцоно гэсэн үг.", "That says the graph meets the $x$-axis.")), ("f(-1) = -1", "swap-io", ("$-1$ нь оролт. Гаралт нь хэд болохыг хэлээгүй.", "$-1$ is the input. The output is not given.")), ("f(-1) > g(-1)", "misread", ("Огтлолцох цэг дээр хоёр функцийн утга ижил.", "At a common point the two functions have the same value."))], "Огтлолцох цэг дээр нэг оролтод хоёр функцийн гаралт ижил.", "At a common point the two functions have the same output for the same input."),
      (4, "$x = 4$ үед $f$-ийн график $x$ тэнхлэгээс доогуур байрлана.", "At $x = 4$ the graph of $f$ is below the $x$-axis.", "f(4) < 0", [("f(4) > 0", "flip", ("Тэнхлэгээс доогуур цэгийн $y$ сөрөг.", "A point below the axis has a negative $y$.")), ("f(0) < 4", "swap-io", ("Оролт нь $4$, гаралт нь $0$-ээс бага.", "The input is $4$ and the output is less than $0$.")), ("f(4) = 0", "misread", ("Энэ нь график $x$ тэнхлэг дээр байна гэсэн үг.", "That says the graph is on the $x$-axis."))], "$x$ тэнхлэгээс доогуур бол гаралт сөрөг.", "Below the $x$-axis the output is negative.")]


@C.kind("stripped-drill", 1, [0, 1, 2])
def _(i):
    x, m, e, a, w, wm, we = C6[i]
    # one numerical example that satisfies the key
    ch = [["5 > 2"], ["Eq(2*(-1)+5, -(-1)+2)"], ["4 - 9 < 0"]][i]
    return P(f"{m} Үүнийг функцийн тэмдэглэгээ ба $<$, $>$, $=$ тэмдгийн тохирохыг ашиглан бичээрэй.", f"{e} Write this in function notation with one of the signs $<$, $>$, $=$.", f"${a}$", [(f"${t}$", g, y) for t, g, y in w],
             (f"{wm} Тиймээс ${a}$.", f"{we} So ${a}$."), ("Графикийн өндөр нь функцийн утга.", "The height of a graph is the value of the function."), ch)


@C.kind("stripped-drill", 1, [(5, "дахь", 2, "дахь", 12, "+"), (6, "дахь", 3, "дахь", 2, "*"), (7, "дахь", 4, "дэх", 15, "-")])
def _(a, sa, b, sb, k, op):
    tm = {"+": f"${k}$ см-ээр их", "-": f"${k}$ см-ээр бага", "*": f"${k}$ дахин их"}[op]
    te = {"+": f"${k}$ cm more than", "-": f"${k}$ cm less than", "*": f"${k}$ times"}[op]
    r = {"+": f"f({b}) + {k}", "-": f"f({b}) - {k}", "*": f"{k}f({b})"}[op]
    inn = {"+": f"f({b} + {k})", "-": f"f({b} - {k})", "*": f"f({k} \\cdot {b})"}[op]
    back = {"+": f"f({a}) + {k}", "-": f"f({a}) - {k}", "*": f"{k}f({a})"}[op]
    num = {"+": f"{b} + {k}", "-": f"{b} - {k}", "*": f"{k} \\cdot {b}"}[op]
    d = {"+": (30 + k, 30), "-": (30 - k, 30), "*": (30 * k, 30)}[op]
    return P(f"$f(n)$ нь голын усны $n$ дэх өдрийн гүн (см). ${a}$ {sa} өдрийн гүн ${b}$ {sb} өдрийнхөөс {tm} байв. Үүнийг $f$ ашиглан тэнцэтгэлээр бичээрэй.", f"$f(n)$ is the depth of a river (cm) on day $n$. The depth on day ${a}$ was {te} the depth on day ${b}$. Write this as an equation with $f$.",
             f"$f({a}) = {r}$", [(f"$f({a}) = {inn}$", "outside", ("Гүнд хийх үйлдлийг өдрийн дугаарт хийжээ.", "The change belongs to the depth, not to the number of the day.")), (f"$f({b}) = {back}$", "swap", ("Хоёр өдрийн байрыг сольжээ.", "The two days were swapped.")), (f"$f({a}) = {num}$", "swap-io", (f"${b}$ нь өдрийн дугаар. Тэр өдрийн гүн нь $f({b})$.", f"${b}$ is the number of a day. The depth on that day is $f({b})$."))],
             (f"${a}$ {sa} өдрийн гүн $f({a})$, ${b}$ {sb} өдрийнх $f({b})$. Иймд $f({a}) = {r}$.", f"The depth on day ${a}$ is $f({a})$ and on day ${b}$ it is $f({b})$. So $f({a}) = {r}$."), ("Өдрийн дугаар хаалтан дотор, гүн нь функцийн утга.", "The number of the day goes in the bracket. The depth is the value of the function."),
             [f"Eq({d[1]}{'*' if op == '*' else op}{k}, {d[0]})"])


@C.kind("stripped-drill", 2, [(-2, 5, 4, "+"), (3, -8, 2, "*"), (4, 1, 6, "-")])
def _(m, b, k, op):
    f = rev(m, b)
    r = {"+": f"x + {k}", "-": f"x - {k}", "*": f"{k}x"}[op]
    tm = {"+": f"{W(k, 'ins')} их", "-": f"{W(k, 'ins')} бага", "*": f"${k}$ дахин их"}[op]
    te = {"+": f"${k}$ more than", "-": f"${k}$ less than", "*": f"${k}$ times"}[op]
    o = {"+": f"{f} + {k} = x", "-": f"{f} - {k} = x", "*": f"{k}({f}) = x"}[op]
    alt = f"{f} = x + {k}" if op == "*" else f"{f} = {k}x"
    x = {"+": Q(k - b, m - 1), "-": Q(-k - b, m - 1), "*": Q(-b, m - k)}[op]
    return P(f"$f(x) = {f}$. Гаралт нь оролтоосоо {tm} байх $x$-ийг олох тэгшитгэлийг $f$ үсэггүй бичээрэй.", f"$f(x) = {f}$. The output is {te} the input. Write the equation for $x$ without the letter $f$.", f"${f} = {r}$",
             [(f"${o}$", "swap", ("Үйлдлийг оролтод биш, гаралтад хийжээ.", "The change was made to the output instead of the input.")), (f"${f} = {k}$", "partial-answer", (f"${k}$ гэдэг нь гаралт өөрөө биш. Гаралтыг $x$-тэй жишсэн.", f"${k}$ is not the output itself. The output is compared with $x$.")), (f"${alt}$", "operation", ("Нэмэх, хасах, үржүүлэх үйлдлийн аль нь хэрэгтэйг дахин уншаарай.", "Read again which operation is needed."))],
             (f"Гаралт ${f}$, оролт $x$. Иймд ${f} = {r}$.", f"The output is ${f}$ and the input is $x$. So ${f} = {r}$."), ("Гаралтын оронд томьёог нь, оролтын оронд $x$ бичээрэй.", "Write the rule for the output and $x$ for the input."),
             [f"Eq({m}*({S(x)})+({b}), {'%d*(%s)' % (k, S(x)) if op == '*' else '(%s)%s%d' % (S(x), op, k)})"])


@C.kind("stripped-drill", 2, [(-3, -1, "a"), (5, 2, "t"), (-4, 3, "m")])
def _(b, d, v):
    i = f"{v} {sg(d)}"
    s, k = ("-" if b < 0 else "+"), abs(b)
    return P(f"$f(x) = {qd(1, b, 0)}$. $f({i})$-ийн илэрхийллийг бичээрэй. Хаалтыг задлахгүй.", f"$f(x) = {qd(1, b, 0)}$. Write the expression for $f({i})$. Do not expand the brackets.", f"$({i})^2 {s} {k}({i})$",
             [(f"$({i})^2 {s} {k}{v}$", "part-substituted", ("Хоёр дахь $x$-ийн оронд бүтэн оролтыг тавиагүй байна.", "The whole input was not used for the second $x$.")), (f"${v}^2 {sg(d)} {s} {k}({i})$", "part-substituted", ("Квадрат зэрэг бүтэн оролтод хамаарна.", "The whole input has to be squared.")), (f"${v}^2 {s} {k}{v} {sg(d)}$", "outside", (f"Энэ нь $f({v}) {sg(d)}$.", f"That is $f({v}) {sg(d)}$."))],
             (f"$x$ бүрийн оронд $({i})$ тавина: $({i})^2 {s} {k}({i})$.", f"Put $({i})$ in place of every $x$: $({i})^2 {s} {k}({i})$."), ("$x$ хэдэн удаа орсныг тоолоорой.", "Count how many times $x$ appears."), [f"Eq(expand((x**2+({b})*x).subs(x, y+({d}))), expand((y+({d}))**2+({b})*(y+({d}))))"])


@C.kind("stripped-drill", 2, [(3, -2, 15), (-5, 3, 13), (2, -4, -14)])
def _(c, p, y):
    e = lambda k: f"${lin(k, c, 'a')} = {y}$"
    a = Q(y - c, p * p)
    return P(f"$f(x) = ax^2 {sg(c)}$ функцийн график ${pt(p, y)}$ цэгийг дайрна. $a$-г олох тэгшитгэлийг хаалтгүй бичээрэй.", f"The graph of $f(x) = ax^2 {sg(c)}$ passes through ${pt(p, y)}$. Write the equation for $a$, without brackets.", e(p * p),
             [(e(p), "not-squared", ("$x$-ийг квадрат зэрэгт дэвшүүлээгүй байна.", "The $x$ was not squared.")), (e(2 * p), "doubled", ("Квадрат зэрэг нь $2$-оор үржүүлэх биш.", "Squaring is not multiplying by $2$.")), (f"${lin(y*y, c, 'a')} = {p}$", "swap-io", ("Цэгийн эхний тоо нь $x$, хоёр дахь нь $y$.", "The first number of the point is $x$ and the second is $y$."))],
             (f"$f({p}) = {y}$ байна: $a \\cdot {par(p)}^2 {sg(c)} = {y}$, өөрөөр хэлбэл {e(p*p)}.", f"The point says $f({p}) = {y}$: $a \\cdot {par(p)}^2 {sg(c)} = {y}$, that is {e(p*p)}."), (f"Цэгээс $f({p})$ хэд болохыг уншаарай.", f"Read the value of $f({p})$ from the point."), [f"Eq({S(a)}*({p})**2+({c}), {y})", f"Eq(({p})**2, {p*p})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Гаралтаас оролт руу", "From the output back to the input"),
         ("Гаралт мэдэгдэж байвал тэгшитгэл эсвэл тэнцэтгэл биш зохиож $x$-ийг олно.", "When the output is known, write an equation or inequality and find $x$."),
         ("Өгөгдсөн гаралттай бүх оролтыг олох.", "Find every input that gives a stated output."),
         ("$f(x)$-ийн оронд томьёог нь бичээд бодно.", "Replace $f(x)$ by its rule and solve."))


@D.kind("direct", 1, [(3, -5, 4, 4), (-2, 9, 3, 5), (5, 4, 7, -3)])
def _(m, b, c, v):
    x = Q(c * v - b, m)
    fr = F(rev(m, b), c)
    return P(f"$f(x) = {fr}$. $f(x) = {v}$ байх $x$-ийг олоорой.", f"$f(x) = {fr}$. Find the $x$ with $f(x) = {v}$.", f"$x = {rat(x)}$",
             [(f"$x = {rat(Q(m*v+b, c))}$", "swap-io", (f"Энэ нь $f({v})$. ${v}$ нь оролт биш, гаралт.", f"That is $f({v})$. ${v}$ is the output, not the input.")), (f"$x = {rat(Q(v-b, m))}$", "denominator-ignored", (f"${c}$ хуваарийг тооцоогүй байна.", f"The denominator ${c}$ was ignored.")), (f"$x = {rat(Q(c*v+b, m))}$", "sign")],
             (f"${rev(m, b)} = {c*v}$, ${lin(m, 0)} = {c*v-b}$, $x = {rat(x)}$.",) * 2, (f"Хоёр талыг {W(c, 'ins')} үржүүлээрэй.", f"Multiply both sides by ${c}$."), [f"Eq(({m}*({S(x)})+({b}))/{c}, {v})"])


@D.kind("reverse", 1, [(5, -12), (-3, 8), (4, 9)])
def _(m, b):
    x = Q(-b, m - 1)
    f = rev(m, b)
    return P(f"$f(x) = {f}$ функцийн ямар оролт өөрийнхөө гаралттай тэнцүү вэ?", f"Which input of $f(x) = {f}$ is equal to its own output?", f"$x = {rat(x)}$",
             [(f"$x = {rat(Q(-b, m))}$", "zero", ("Энэ нь гаралт $0$ байх $x$.", "That is the $x$ whose output is $0$.")), (f"$x = {rat(-x)}$", "sign"), (f"$x = {b}$", "zero", (f"${b}$ нь $x = 0$ үеийн гаралт.", f"${b}$ is the output at $x = 0$."))],
             (f"${f} = x$, ${lin(m-1, 0)} = {-b}$, $x = {rat(x)}$. Шалгавал $f({rat(x)}) = {rat(x)}$.", f"${f} = x$, ${lin(m-1, 0)} = {-b}$, $x = {rat(x)}$. Check: $f({rat(x)}) = {rat(x)}$."), ("$f(x) = x$ гэсэн тэгшитгэл бичээрэй.", "Write the equation $f(x) = x$."), [f"Eq({m}*({S(x)})+({b}), {S(x)})"])


@D.kind("reverse", 2, [(3, 20), (4, -15), (-3, 8)])
def _(m, v):
    b = Q(v, m + 1)
    return P(f"$f(x) = {lin(m, 0)} + b$ ба $f(b) = {v}$. $b$-г олоорой.", f"$f(x) = {lin(m, 0)} + b$ and $f(b) = {v}$. Find $b$.", f"$b = {rat(b)}$",
             [(f"$b = {rat(Q(v, m))}$", "forgot-constant", ("Нэмж байгаа $b$-г орхижээ.", "The $b$ that is added was left out.")), (f"$b = {v - m}$", "one-put-in", ("Оролт нь $1$ биш, $b$.", "The input is $b$, not $1$.")), (f"$b = {v}$", "zero", ("Оролт нь $0$ биш, $b$.", "The input is $b$, not $0$."))],
             (f"$f(b) = {lin(m, 0, 'b')} + b = {lin(m+1, 0, 'b')}$. ${lin(m+1, 0, 'b')} = {v}$, $b = {rat(b)}$.",) * 2, ("$x$-ийн оронд $b$ бичээрэй.", "Write $b$ in place of $x$."), [f"Eq({m}*({S(b)})+({S(b)}), {v})"])


@D.kind("multi-step", 2, [(-3, 7, ">", -5), (-2, -1, "\\le", 9), (-4, 10, "\\ge", 2)])
def _(m, b, s, v):
    x = Q(v - b, m)
    fl = {">": "<", "<": ">", "\\le": "\\ge", "\\ge": "\\le"}
    ot = {">": "\\ge", "<": "\\le", "\\le": "<", "\\ge": ">"}
    y = {">": ">", "<": "<", "\\le": "<=", "\\ge": ">="}
    tm = {">": "их", "\\le": "ихгүй", "\\ge": "багагүй"}[s]
    te = {">": "greater than", "\\le": "at most", "\\ge": "at least"}[s]
    f = rev(m, b)
    t = fl[s]
    return P(f"$f(x) = {f}$ функцийн гаралт {W(v, 'abl')} {tm} байх бүх $x$-ийг тэнцэтгэл бишээр бичээрэй.", f"Write, as an inequality, every $x$ for which the output of $f(x) = {f}$ is {te} ${v}$.", f"$x {t} {rat(x)}$",
             [(f"$x {s} {rat(x)}$", "flip", ("Сөрөг тоонд хуваахад тэнцэтгэл бишийн тэмдэг эсрэг болно.", "Dividing by a negative number turns the inequality round.")), (f"$x {ot[t]} {rat(x)}$", "strict"), (f"$x {t} {rat(-x)}$", "sign")],
             (f"${f} {s} {v}$, ${lin(m, 0)} {s} {v-b}$, $x {t} {rat(x)}$.",) * 2, (f"${f}$ ба ${v}$ хоёрыг тэнцэтгэл бишээр холбоорой.", f"Join ${f}$ and ${v}$ by an inequality."),
             [f"{m}*({S(x + (-1 if '<' in t or 'le' in t else 1))})+({b}) {y[s]} {v}", f"Eq({m}*({S(x)})+({b}), {v})"])


@D.kind("multi-step", 2, [(3, 4, 2, -1, 19), (5, -2, 3, 1, 18), (-2, 7, 4, 1, -11)])
def _(m, b, p, q, v):
    u = Q(v - b, m)
    k = (u - q) / p
    i = lin(p, q, "k")
    return P(f"$f(x) = {rev(m, b)}$. $f({i}) = {v}$ байх $k$-г олоорой.", f"$f(x) = {rev(m, b)}$. Find $k$ if $f({i}) = {v}$.", f"$k = {rat(k)}$",
             [(f"$k = {rat(u)}$", "halfway", (f"Энэ нь ${i}$ илэрхийллийн утга.", f"That is the value of ${i}$.")), (f"$k = {rat(p*u+q)}$", "forward", (f"${i}$ илэрхийлэлд орлуулжээ. ${i} = {rat(u)}$ тэгшитгэлийг бодно.", f"The number was put into ${i}$. Solve ${i} = {rat(u)}$ instead.")), (f"$k = {rat(Q(u+q, p))}$", "sign")],
             (f"$f(x) = {v}$ үед $x = {rat(u)}$. Иймд ${i} = {rat(u)}$, $k = {rat(k)}$. Энэ аргаар хаалт задлах шаардлагагүй.", f"$f(x) = {v}$ when $x = {rat(u)}$. So ${i} = {rat(u)}$ and $k = {rat(k)}$. This way no brackets have to be expanded."),
             (f"Эхлээд ямар оролтын гаралт ${v}$ болохыг олоорой.", f"First find the input whose output is ${v}$."), [f"Eq({m}*({p}*({S(k)})+({q}))+({b}), {v})"])


@D.kind("multi-step", 2, [(2, -3, 7), (2, 5, 9), (3, -6, 12)])
def _(a, b, k):
    x, y = sorted((Q(k - b, a), Q(-k - b, a)))
    t = lin(a, b)
    return P(f"$f(x) = |{t}|$. $f(x) = {k}$ байх бүх $x$-ийг олоорой.", f"$f(x) = |{t}|$. Find every $x$ with $f(x) = {k}$.", ls([x, y], "x"),
             [(ls([y], "x"), "one-of-two"), (ls([-y, y], "x"), "mirror", (f"Хоёр дахь шийд нь эхнийхийн эсрэг тоо биш. ${t} = {-k}$ тэгшитгэлийг бодно.", f"The second solution is not the opposite of the first. Solve ${t} = {-k}$.")), (ls([x], "x"), "one-of-two"), (ls([-y, -x], "x"), "sign")],
             (f"${t} = {k}$ үед $x = {rat(y)}$. ${t} = {-k}$ үед $x = {rat(x)}$.", f"${t} = {k}$ gives $x = {rat(y)}$. ${t} = {-k}$ gives $x = {rat(x)}$."), (f"Модулийн доторх илэрхийлэл ${k}$ эсвэл ${-k}$ байж болно.", f"The expression inside the bars can be ${k}$ or ${-k}$."), [f"Eq(Abs({a}*({S(z)})+({b})), {k})" for z in (x, y)])


@D.kind("figure", 3, [([(-5, -3), (-2, 3), (2, -1), (5, 5)], 0), ([(-5, 4), (-1, -4), (3, 4), (5, 0)], 4), ([(-6, 0), (-3, 3), (1, -5), (5, 3)], 4)])
def _(p, a):
    v = ev(p, a)
    s = cross(p, v)
    o = [x for x in s if x != a]
    assert len(o) == 2 and all(x == int(x) for x in s) and v == int(v), (s, v)
    return P(f"$y = f(x)$ функцийн графикаас $f(x) = f({a})$ байх, ${a}$ тооноос өөр бүх $x$-ийг олоорой.", f"From the graph of $y = f(x)$, find every $x$ other than ${a}$ with $f(x) = f({a})$.", ls(o, "x"),
             [(ls([o[0]], "x"), "one-of-two"), (ls(s, "x"), "misread", (f"${a}$ тоог хассан хариу бичих ёстой.", f"The answer should leave out ${a}$.")), (ls([o[1]], "x"), "one-of-two")] + ([] if v in o else [(ls([v], "x"), "swap-io", (f"${v}$ нь $f({a})$, өөрөөр хэлбэл гаралт.", f"${v}$ is $f({a})$, which is an output."))]),
             (f"$f({a}) = {v}$. $y = {v}$ хэвтээ шулуун графикийг $x = {rat(s[0])}$, $x = {rat(s[1])}$, $x = {rat(s[2])}$ үед огтолно.", f"$f({a}) = {v}$. The horizontal line $y = {v}$ meets the graph at $x = {rat(s[0])}$, $x = {rat(s[1])}$ and $x = {rat(s[2])}$."),
             (f"Эхлээд $f({a})$ утгыг уншаад тэр өндөрт хэвтээ шулуун татаарай.", f"Read $f({a})$ first, then go along the horizontal line at that height."), [on(p, x, v) for x in s], fig=plane(paths=[p]))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Тодорхойлогдох муж ба утгын муж", "Domain and range"),
         ("Тодорхойлогдох муж нь боломжтой оролтууд, утгын муж нь гарсан гаралтууд.", "The domain is the set of allowed inputs, the range is the set of outputs that appear."),
         ("Томьёо, график, бодит нөхцөлөөс хоёр мужийг олох.", "Find the domain and range from a rule, a graph or a real situation."),
         ("Хуваарь тэг биш, квадрат язгуур доорх тоо сөрөг биш байх ёстой.", "A denominator must not be zero and a number under a square root must not be negative."))


@E.kind("direct", 1, [("|x - 1|", "Abs(x-1)", (-2, 0, 1, 2, 4)), ("x^2 - 2x", "x**2-2*x", (-1, 0, 1, 2, 3)), ("5 - x^2", "5-x**2", (-3, -1, 0, 1, 3))])
def _(t, s, d):
    import sympy as sp
    v = [int(sp.sympify(s).subs("x", x)) for x in d]
    r = sorted(set(v))
    return P(f"$f(x) = {t}$ функцийн тодорхойлогдох муж {st(d)}. Утгын мужийг $\\{{\\ \\}}$ хаалттай олонлогоор бичээрэй.", f"The function $f(x) = {t}$ has domain {st(d)}. Write its range as a set in brackets $\\{{\\ \\}}$.", st(r),
             [(st(v), "repeat-listed", ("Олонлогт тоо бүрийг нэг л удаа бичнэ.", "In a set each number is written only once.")), (st(r[1:]), "missing", (f"${r[0]}$ гэсэн гаралт орхигджээ.", f"The output ${r[0]}$ is missing.")), (st(r[:-1]), "missing", (f"${r[-1]}$ гэсэн гаралт орхигджээ.", f"The output ${r[-1]}$ is missing."))],
             (f"Гаралтууд дарааллаараа ${',\\ '.join(map(str, v))}$. Давтагдсаныг нэг удаа бичвэл {st(r)}.", f"The outputs in order are ${',\\ '.join(map(str, v))}$. Writing repeated ones once gives {st(r)}."), ("Оролт бүрийг орлуулж гаралтыг нь олоорой.", "Put in each input and find its output."), [f"Eq(({s}).subs(x, {a}), {b})" for a, b in zip(d, v)])


@E.kind("direct", 2, [(5, 2, -6), (1, -3, 12), (7, 4, 8)])
def _(c, a, b):
    x = Q(-b, a)
    s, o, ne = (">", "<", "\\ge") if a > 0 else ("<", ">", "\\le")
    t = rev(a, b)
    return P(f"$f(x) = {F(c, '\\sqrt{' + t + '}')}$ функцийн тодорхойлогдох мужийг тэнцэтгэл бишээр бичээрэй.", f"Write the domain of $f(x) = {F(c, '\\sqrt{' + t + '}')}$ as an inequality.", f"$x {s} {rat(x)}$",
             [(f"$x {ne} {rat(x)}$", "strict", ("Энэ тоон дээр язгуур $0$ болж, хуваарь тэг болно.", "At this number the root is $0$, so the denominator is zero.")), (f"$x \\ne {rat(x)}$", "partial-answer", ("Хуваарь тэг биш байхаас гадна язгуур доорх тоо сөрөг байж болохгүй.", "Besides a non-zero denominator, the number under the root must not be negative.")), (f"$x {o} {rat(x)}$", "flip")],
             (f"Язгуур хуваарьт байгаа тул ${t} > 0$. Эндээс $x {s} {rat(x)}$.", f"The root is in the denominator, so ${t} > 0$. This gives $x {s} {rat(x)}$."), ("Язгуур доорх тоо сөрөг байж болох уу? Тэг байж болох уу?", "Can the number under the root be negative? Can it be zero?"), [f"Eq({a}*({S(x)})+({b}), 0)", f"{a}*({S(x + (1 if a > 0 else -1))})+({b}) > 0"])


@E.kind("figure", 2, [([[(-5, -2), (-3, 3), (-1, 1)], [(1, -1), (3, -4), (5, 2)]], [(-1, 1), (5, 2)], (-1, 0, 5)), ([[(-5, 4), (-4, 1), (-2, -3)], [(0, 2), (3, 4), (5, -1)]], [(-5, 4), (0, 2)], (-5, -1, 0)), ([[(-5, 1), (-2, 4), (1, -2)], [(3, 0), (4, 3), (5, 1)]], [(3, 0), (5, 1)], (2, 3, 5))])
def _(ps_, op, miss):
    ends = [p[0] for p in ps_] + [p[-1] for p in ps_]
    gap = [x for x in range(-5, 6) if ps_[0][-1][0] < x < ps_[1][0][0]]
    ox = sorted(p[0] for p in op)
    assert sorted(gap + ox) == list(miss)
    near = sorted(gap + [x for x in ox if x in (ps_[0][-1][0], ps_[1][0][0])])
    return P("$f$ функцийн график хоёр хэсгээс тогтоно. Хөндий тойргоор тэмдэглэсэн цэг графикт орохгүй. $-5 \\le x \\le 5$ завсрын ямар бүхэл $x$-үүд тодорхойлогдох мужид орохгүй вэ? Бүгдийг бичээрэй.", "The graph of $f$ has two pieces. A point drawn as an open circle is not on the graph. Which integers $x$ with $-5 \\le x \\le 5$ are not in the domain? Write all of them.",
             ls(miss), [(ls(gap), "partial-answer", ("Тойргоор тэмдэглэсэн цэгүүдийн $x$-ийг орхижээ.", "The $x$ of the open circles was left out.")), (ls(near), "partial-answer", ("Графикийн захын цэгүүдийг бас хараарай. Нэг тойрог орхигджээ.", "Look at the outer ends as well. One open circle was missed.")), (ls(ox), "partial-answer", ("Хоёр хэсгийн хоорондох зайд график байхгүй.", "There is no graph in the gap between the pieces."))],
             (f"Тойргууд $x = {ox[0]}$ ба $x = {ox[1]}$ дээр байна. Хоёр хэсгийн хоорондох $x = {gap[0]}$ дээр ч график байхгүй.", f"The open circles are at $x = {ox[0]}$ and $x = {ox[1]}$. There is also no graph at $x = {gap[0]}$, between the two pieces."),
             ("Бүхэл $x$ бүрийн дээгүүр босоо шулуун төсөөлөөрэй.", "Imagine a vertical line at each integer $x$."), [f"Eq({len(miss)}, {len(gap)}+{len(ox)})", f"{ps_[0][-1][0]} < {gap[0]}", f"{gap[0]} < {ps_[1][0][0]}"],
             fig=plane(paths=ps_, open=op, points=[p for p in ends if p not in op]))


@E.kind("reverse", 2, [(6, 3), (20, 5), (-15, -3)])
def _(c, r):
    k = Q(-c, r)
    return P(f"$f(x) = \\sqrt{{kx {sg(c)}}}$ функцийн тодорхойлогдох муж $x \\le {r}$. $k$-г олоорой.", f"The domain of $f(x) = \\sqrt{{kx {sg(c)}}}$ is $x \\le {r}$. Find $k$.", f"$k = {rat(k)}$",
             [(f"$k = {rat(-k)}$", "sign", (f"$x = {r}$ үед $kx {sg(c)}$ тэг болох эсэхийг шалгаарай.", f"Check whether $kx {sg(c)}$ is zero at $x = {r}$.")), (f"$k = {rat(-c*r)}$", "operation", (f"$kx = {-c}$ тэгшитгэлд $x$-ийн утгад хуваана, үржүүлэхгүй.", f"In $kx = {-c}$ you divide by the value of $x$, you do not multiply.")), (f"$k = {rat(Q(-r, c))}$", "swap", ("Хуваах үйлдлийн дарааллыг сольжээ.", "The division was done the wrong way round."))],
             (f"Мужийн захад язгуур доорх илэрхийлэл тэг: ${lin(r, 0, 'k')} {sg(c)} = 0$, $k = {rat(k)}$. $k < 0$ тул ${lin(k, c)} \\ge 0$ нь $x \\le {r}$ болно.", f"At the end of the domain the expression under the root is zero: ${lin(r, 0, 'k')} {sg(c)} = 0$, so $k = {rat(k)}$. Since $k < 0$, ${lin(k, c)} \\ge 0$ gives $x \\le {r}$."),
             (f"$x = {r}$ үед язгуур доорх илэрхийлэл хэд байх ёстой вэ?", f"What must the expression under the root be at $x = {r}$?"), [f"Eq({S(k)}*({r})+({c}), 0)", f"{S(k)}*({r - 1})+({c}) > 0"])


@E.kind("reverse", 3, [(-2, 5, -3, 9), (-3, 4, -5, 16), (-4, 1, -11, 21)])
def _(m, b, lo, hi):
    a, c = Q(hi - b, m), Q(lo - b, m)
    f = rev(m, b)
    return P(f"$f(x) = {f}$ функцийн утгын муж ${lo} \\le y \\le {hi}$. Тодорхойлогдох мужийг давхар тэнцэтгэл бишээр бичээрэй.", f"The range of $f(x) = {f}$ is ${lo} \\le y \\le {hi}$. Write its domain as a double inequality.", I(a, c),
             [(I(m * hi + b, m * lo + b), "swap-io", ("Гаралтуудыг оролт болгон орлуулжээ. $f(x)$ нь эдгээр тоотой тэнцэх $x$-ийг олно.", "The outputs were put in as inputs. Find the $x$ for which $f(x)$ equals these numbers.")), (I(-c, -a), "sign"), (I(a, c, s="<"), "strict")],
             (f"$f(x) = {hi}$ үед $x = {rat(a)}$, $f(x) = {lo}$ үед $x = {rat(c)}$. $x$ ихсэхэд $f(x)$ багасах тул {I(a, c)}.", f"$f(x) = {hi}$ at $x = {rat(a)}$ and $f(x) = {lo}$ at $x = {rat(c)}$. As $x$ grows, $f(x)$ gets smaller, so {I(a, c)}."),
             (f"${lo} \\le {f} \\le {hi}$ давхар тэнцэтгэл бишийг бодоорой.", f"Solve the double inequality ${lo} \\le {f} \\le {hi}$."), [f"Eq({m}*({S(a)})+({b}), {hi})", f"Eq({m}*({S(c)})+({b}), {lo})", f"{S(a)} < {S(c)}"])


@E.kind("multi-step", 3, [(5, 2, 5), (2, 1, 6), (8, -4, 3)])
def _(a, b, c):
    s = [x for x in range(-a, c) if x != b]
    v, nat = len(s), len([x for x in s if x > 0])
    fr = F(f"\\sqrt{{x + {a}}}", f"x {sg(-b)}")
    return P(f"$f(x) = {fr}$ функцийн тодорхойлогдох мужид {W(c, 'abl')} бага хэдэн бүхэл тоо орох вэ?", f"How many integers less than ${c}$ are in the domain of $f(x) = {fr}$?", n(v),
             [(n(v + 1), "forgot-restriction", (f"$x = {b}$ үед хуваарь тэг болно.", f"At $x = {b}$ the denominator is zero.")), (n(v - 1), "strict", (f"$x = {-a}$ мужид орно: $\\sqrt{{0}} = 0$.", f"$x = {-a}$ is in the domain: $\\sqrt{{0}} = 0$.")), (n(nat), "misread", ("Зөвхөн эерэг тоог тоолжээ. $0$ ба сөрөг тоо ч бүхэл тоо.", "Only positive numbers were counted. $0$ and negative numbers are integers too."))],
             (f"$x \\ge {-a}$ ба $x \\ne {b}$. {W(-a, 'abl')} ${c-1}$ хүртэл ${v+1}$ бүхэл тоо бий. ${b}$ тоог хасвал ${v}$.", f"$x \\ge {-a}$ and $x \\ne {b}$. From ${-a}$ to ${c-1}$ there are ${v+1}$ integers. Leaving out ${b}$ gives ${v}$."),
             ("Хоёр нөхцөл бий: язгуур доорх тоо ба хуваарь.", "There are two conditions: the number under the root and the denominator."), [f"Eq({c}-1-({-a})+1-1, {v})", f"{-a} < {b}", f"{b} < {c}"])


@E.kind("modelling", 3, [(20,), (24,), (36,)])
def _(p):
    h, q = p // 2, p // 4
    fig = geo_fig({"A": (0, 0), "B": (3.4, 0), "C": (1.7, 2.7)}, [seg("A", "B"), seg("A", "C", "x"), seg("C", "B", "x")], height=150)
    return P(f"Адил хажуут гурвалжны периметр ${p}$ см, адил хоёр талын урт тус бүр $x$ см. Суурийн урт $b(x) = {p} - 2x$. Гурвалжин оршин байх бүх $x$-ийг давхар тэнцэтгэл бишээр бичээрэй.", f"An isosceles triangle has perimeter ${p}$ cm and two equal sides of $x$ cm. Its base is $b(x) = {p} - 2x$. Write, as a double inequality, every $x$ for which the triangle exists.",
             I(q, h, s="<"), [(I(0, h, s="<"), "partial-answer", ("Хоёр адил талын нийлбэр сууриас урт байх ёстой.", "The two equal sides together must be longer than the base.")), (I(q, h), "strict", ("Захын утгуудад гурвалжин хэрчим болж хавтгайрна.", "At the end values the triangle collapses into a segment.")), (f"$x > {q}$", "partial-answer", ("Суурийн урт эерэг байх ёстой.", "The base must have a positive length."))],
             (f"Суурь эерэг: ${p} - 2x > 0$, $x < {h}$. Гурвалжны тэнцэтгэл биш: $2x > {p} - 2x$, $x > {q}$.", f"The base is positive: ${p} - 2x > 0$, so $x < {h}$. The triangle inequality: $2x > {p} - 2x$, so $x > {q}$."),
             ("Суурь ямар байх ёстой вэ? Хоёр талын нийлбэрийг гурав дахь талтай жишээрэй.", "What must be true of the base? Compare the sum of two sides with the third."), [f"Eq({p}-2*{h}, 0)", f"Eq(2*{q}, {p}-2*{q})"], fig=fig)


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("График юу өгүүлж байна вэ?", "What does the graph say?"),
          ("Эхлээд хоёр тэнхлэгийн нэр, нэгжийг уншина.", "Read the names and units of both axes first."),
          ("Графикийн өсөлт, бууралт, тэгш хэсгийг бодит утгаар нь тайлбарлах.", "Explain the rising, falling and flat pieces of a graph in real terms."),
          ("График нь замыг биш, хэмжигдэхүүний утгыг харуулна.", "A graph shows the value of a quantity, not a path."))


@F_.kind("figure", 1, [([(-5, 1), (-2, 5), (1, -3), (5, 2)], (-2, 1, 5)), ([(-6, -2), (-3, 4), (0, -4), (4, 3)], (-6, 0, 4)), ([(-4, 0), (-1, -5), (2, 4), (6, -1)], (-1, 2, 6))])
def _(p, xs):
    v = [ev(p, x) for x in xs]
    a, w, ch = chain(xs, v)
    lst = ", ".join(f"$f({x})$" for x in xs)
    val = ", ".join(f"$f({x}) = {t}$" for x, t in zip(xs, v))
    return P(f"Графикийг ашиглан {lst} утгуудыг багаас нь эхлэн $<$ тэмдгээр холбож бичээрэй. Тоог нь биш, $f({xs[0]})$ гэх мэт тэмдэглэгээг нь бичээрэй.", f"Use the graph to write the values {lst} in order from the smallest, joined by the sign $<$. Write $f({xs[0]})$ and so on, not the numbers.", a, w,
             (f"{val}. Эндээс {a}.", f"{val}. So {a}."), ("Функцийн утга бол графикийн өндөр.", "The value of the function is the height of the graph."), [on(p, x, t) for x, t in zip(xs, v)] + ch, fig=plane(paths=[p]))


@F_.kind("figure", 2, [([(0, 180), (4, 60), (7, 60), (13, 0)],), ([(0, 240), (8, 160), (10, 160), (14, 0)],), ([(0, 200), (4, 80), (7, 80), (11, 0)],)])
def _(p):
    d1, t1, d2, t2 = p[0][1] - p[1][1], p[1][0], p[2][1], p[3][0] - p[2][0]
    r1, r2 = Q(d1, t1), Q(d2, t2)
    v = abs(r1 - r2)
    L = lambda x: (f"${rat(x)}$ л/мин", f"${rat(x)}$ L/min")
    return P("График савны усны хэмжээг харуулна. Ус хоёр удаа, өөр өөр хурдаар гоожжээ. Хоёр удаагийн гоожих хурд минутад хэдэн литрээр ялгаатай вэ?", "The graph shows the amount of water in a tank. The water drained twice, at different rates. By how many litres per minute do the two rates differ?", L(v),
             [(L(abs(d1 - d2)), "ignored-time", ("Гоожсон усны хэмжээг жишжээ. Тус бүрийг хугацаанд нь хуваана.", "The amounts of water were compared. Divide each by its time.")), (L(max(r1, r2)), "halfway", ("Энэ нь нэг удаагийн хурд. Нөгөөг нь хасна.", "That is one of the rates. Subtract the other.")), (L(r1 + r2), "operation", ("Хоёр хурдыг нэмжээ. Ялгавар нь хэрэгтэй.", "The rates were added. The difference is needed."))],
             (f"Эхний удаа ${d1} : {t1} = {r1}$, дараагийн удаа ${d2} : {t2} = {r2}$ л/мин. Ялгавар нь ${v}$ л/мин.", f"The first time ${d1} : {t1} = {r1}$, the second time ${d2} : {t2} = {r2}$ L/min. The difference is ${v}$ L/min."),
             ("Буурч байгаа хэсэг бүрд хэдэн литр, хэдэн минутад гоожсоныг уншаарай.", "For each falling piece read how many litres drained and in how many minutes."), [f"Eq(Abs(Rational({d1},{t1})-Rational({d2},{t2})), {S(v)})"],
             fig=dfig(("Хугацаа (мин)", "Time (min)"), ("Ус (л)", "Water (L)"), (0, 14), (0, 240), 1, 20, paths=[p]))


@F_.kind("open", 2, [((-4, 3), (1, -2), (5, 6), 2), ((-3, 5), (2, -1), (6, 3), 4), ((-5, 2), (0, -3), (4, 7), -4)])
def _(a, b, c, k):
    v = (b[1] <= k <= a[1]) + (b[1] < k <= c[1])
    less = ("Шийд орхигджээ. Буурах, өсөх хэсэг бүрийн утгыг шалгаарай.", "A solution was missed. Check the values on the falling and the rising piece.")
    more = ("Хэсэг бүрийн хамгийн их, хамгийн бага утгыг дахин жишээрэй. Ийм олон удаа энэ утгыг авахгүй.", "Compare the greatest and least value of each piece again. The value is not taken this often.")
    parts = lambda: ((f"${a[0]} \\le x \\le {b[0]}$ дээр утга {W(a[1], 'abl')} ${b[1]}$ хүртэл буурна, ${b[0]} \\le x \\le {c[0]}$ дээр {W(b[1], 'abl')} ${c[1]}$ хүртэл өснө. $f(x) = {k}$ тэгшитгэлийн шийдийн тоо: ${v}$."),
                     (f"On ${a[0]} \\le x \\le {b[0]}$ the value falls from ${a[1]}$ to ${b[1]}$, and on ${b[0]} \\le x \\le {c[0]}$ it rises from ${b[1]}$ to ${c[1]}$. The number of solutions of $f(x) = {k}$ is ${v}$."))
    ev_ = {2: [f"{b[1]} < {k}", f"{k} < {a[1]}", f"{k} < {c[1]}"], 1: [f"{c[1]} < {k}", f"{k} < {a[1]}", f"{b[1]} < {k}"], 0: [f"{k} < {b[1]}"]}[v]
    return P(f"$f$ функцийн график ${a[0]} \\le x \\le {c[0]}$ дээр тасралтгүй муруй. $f({a[0]}) = {a[1]}$, $f({b[0]}) = {b[1]}$, $f({c[0]}) = {c[1]}$. Функц эхлээд $x = {b[0]}$ хүртэл буурч, дараа нь өснө. $f(x) = {k}$ тэгшитгэл хэдэн шийдтэй вэ?", f"The graph of $f$ for ${a[0]} \\le x \\le {c[0]}$ is one unbroken curve. $f({a[0]}) = {a[1]}$, $f({b[0]}) = {b[1]}$, $f({c[0]}) = {c[1]}$. The function falls until $x = {b[0]}$ and then rises. How many solutions does $f(x) = {k}$ have?",
             n(v), [(n(w), "count", less if w < v else more) for w in (1, 2, 0, 3) if w != v], parts(), ("Гурван цэгийг тэмдэглээд графикийг тоймлон зураарай.", "Mark the three points and sketch the graph."), ev_)


RUN = [([(0, 0), (2, 0), (5, 6), (8, 6), (10, 10)], [4, 6, 10], 0, 8), ([(0, 0), (2, 4), (6, 4), (10, 12)], [4, 8, 10], 1, 6), ([(0, 0), (1, 0), (3, 4), (5, 4), (10, 14)], [2, 4, 6], 0, 4)]


@F_.kind("figure", 2, [0, 1, 2])
def _(i):
    b, t, who, v = RUN[i]
    f = lambda x: ev(b, x)
    tot = [sum(1 for h in range(20) if (f(Q(2 * h + 1, 4)) > Q(2 * h + 1, 4)) == bool(w)) for w in (0, 1)]
    assert Q(tot[who], 2) == v
    w, o = ("AB"[who], "BA"[who])
    M = lambda x: (f"${x}$ минут", f"${x}$ minutes")
    lab = {0: (7, 6), 1: (3, 4), 2: (4, 4)}[i]
    iv = {0: [(0, 4), (6, 10)], 1: [(0, 4), (8, 10)], 2: [(0, 2), (4, 6)]}[i]
    first = iv[0][1] - iv[0][0]
    sm = [y - x for x, y in iv]
    lb = [(9, 9, "A"), (*lab, "B")] if i != 2 else [(8, 8, "A"), (7, 8, "B")]
    return P(f"$A$, $B$ хоёр гүйгч уралджээ. График гарааны дохионоос хойш тэдний туулсан замыг харуулна. Эхний $10$ минутад ${w}$ гүйгч нийт хэдэн минут түрүүлж явсан бэ?", f"Two runners, $A$ and $B$, ran a race. The graph shows how far each had run since the starting signal. For how many of the first $10$ minutes in all was ${w}$ ahead?", M(v),
             [(M(10 - v), "swap", (f"Энэ нь ${o}$ гүйгчийн түрүүлсэн хугацаа.", f"That is how long ${o}$ was ahead.")), (M(first), "partial-answer", (f"${w}$ гүйгч хожим нь дахин түрүүлсэн.", f"${w}$ went ahead again later.")), (M(10), "misread", ("Хоёр график хэд хэдэн удаа огтлолцсоныг хараарай.", "Notice that the graphs cross several times.")), (M(iv[1][0]), "misread", (f"Энэ нь ${w}$ гүйгч дахин түрүүлж эхэлсэн мөч.", f"That is the moment when ${w}$ went ahead again."))],
             (f"${w}$ гүйгчийн график ${iv[0][0]} < t < {iv[0][1]}$ ба ${iv[1][0]} < t < {iv[1][1]}$ үед дээгүүр байна: ${sm[0]} + {sm[1]} = {v}$ минут.", f"The graph of ${w}$ is higher for ${iv[0][0]} < t < {iv[0][1]}$ and ${iv[1][0]} < t < {iv[1][1]}$: ${sm[0]} + {sm[1]} = {v}$ minutes."),
             ("Огтлолцох цэгүүдийн хооронд аль график дээгүүр байгааг хараарай.", "Look at which graph is higher between the meeting points."), [f"Eq({sm[0]}+{sm[1]}, {v})"] + [on(b, x, x) for y in iv for x in y if not (i == 1 and x == 10)],
             fig=dfig(("Хугацаа $t$ (мин)".replace("$", ""), "Time t (min)"), ("Зам (зуун метр)", "Distance (hundred metres)"), (0, 10), (0, 14), 1, 2, paths=[[(0, 0), (10, 10)], b], points=lb))


@F_.kind("figure", 3, [([(0, 2, 12), (2, 5, 18)],), ([(0, 3, 16), (3, 4, 0), (4, 6, 10)],), ([(0, 1, 20), (1, 4, 14)],)])
def _(s):
    v = sum((b - a) * h for a, b, h in s)
    T = s[-1][1]
    K = lambda x: (f"${rat(x)}$ км", f"${rat(x)}$ km")
    m = Q(sum(h for *_, h in s), len(s)) * T
    ex = " + ".join(f"{h} \\cdot {b-a}" for a, b, h in s)
    return P("График дугуйчны хурдыг харуулна. Тэр нийт хэдэн километр явсан бэ?", "The graph shows the speed of a cyclist. How many kilometres did the cyclist ride in all?", K(v),
             [(K(s[-1][2]), "height-read", ("Графикийн сүүлийн өндрийг уншжээ. Энд босоо тэнхлэг хурдыг заана.", "That is the final height of the graph. The vertical axis is speed here.")), (K(sum(h for *_, h in s)), "ignored-time", ("Хурднуудыг нэмжээ. Хурд бүрийг хугацаагаар нь үржүүлнэ.", "The speeds were added. Multiply each speed by its time.")), (K(m), "average", ("Хурднуудын энгийн дунджийг авчээ. Хэсгүүд өөр өөр хугацаа үргэлжилсэн.", "A plain average of the speeds was used, but the pieces last for different times."))],
             (f"Хурд тогтмол хэсэг бүрд зам нь хурд ба хугацааны үржвэр: ${ex} = {v}$ км.", f"While the speed is constant, the distance is speed times time: ${ex} = {v}$ km."), ("Хэвтээ хэсэг бүр хэдэн цаг үргэлжилснийг уншаарай.", "Read how many hours each flat piece lasts."), [f"Eq({'+'.join(f'{h}*{b-a}' for a, b, h in s)}, {v})"],
             fig=dfig(("Хугацаа (цаг)", "Time (hours)"), ("Хурд (км/цаг)", "Speed (km/h)"), (0, 6), (0, 20), 1, 2, paths=[[(a, h), (b, h)] for a, b, h in s]))


@F_.kind("figure", 3, [([(0, 0), (6, 6), (8, 12)],), ([(0, 0), (8, 4), (12, 12)],), ([(0, 0), (6, 6), (10, 16)],)])
def _(p):
    (_, _), (t1, h1), (t2, h2) = p
    s1, s2 = Q(h1, t1), Q(h2 - h1, t2 - t1)
    v = s2 / s1
    z = n
    return P("Сав хоёр цилиндрээс тогтоно: доод хэсэг нь өргөн, дээд хэсэг нь нарийн. Усыг тогтмол хурдаар юүлж, усны түвшний өндрийг графикаар харуулав. Доод хэсгийн суурийн талбай дээд хэсгийнхээс хэд дахин их вэ?", "A vase is made of two cylinders: a wide one below and a narrow one above. Water is poured in at a constant rate, and the graph shows the height of the water. How many times as large is the base area of the lower part as that of the upper part?", z(v),
             [(z(1 / v), "swap", ("Нарийн хэсэгт усны түвшин хурдан өснө. Харьцааг эсрэгээр авчээ.", "The water level rises faster in the narrow part. The ratio is upside down.")), (z(Q(h2 - h1, h1)), "ignored-time", ("Хоёр хэсгийн өндрийг жишжээ. Дүүргэх хугацаа нь өөр байсан.", "The heights of the two parts were compared, but the filling times differ.")), (z(Q(h2, h1)), "ignored-time", ("Нийт өндрийг доод хэсгийн өндөрт хуваажээ. Өсөх хурдуудыг жишнэ.", "The total height was divided by the height of the lower part. Compare the speeds of rising."))],
             (f"Түвшин доод хэсэгт минутад ${rat(s1)}$ см, дээд хэсэгт ${rat(s2)}$ см өснө. Минутад орох ус ижил тул суурийн талбай ба түвшний өсөх хурд урвуу пропорциональ: ${rat(s2)} : {rat(s1)} = {rat(v)}$.", f"The level rises ${rat(s1)}$ cm per minute in the lower part and ${rat(s2)}$ cm in the upper part. The same water enters each minute, so the base area and the speed of rising are inversely proportional: ${rat(s2)} : {rat(s1)} = {rat(v)}$."),
             ("Минутад орох ус ижил. Хэсэг бүрд түвшин минутад хэдэн см өсөх вэ?", "The same water enters each minute. How many cm per minute does the level rise in each part?"), [f"Eq(Rational({h2-h1},{t2-t1})/Rational({h1},{t1}), {S(v)})"],
             fig=dfig(("Хугацаа (мин)", "Time (min)"), ("Усны өндөр (см)", "Water height (cm)"), (0, 12), (0, 16), 1, 1 if h1 % 2 else 2, paths=[p]))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолт бүрд нэг алдаа бий. Алдааг олоод зөв хариуг бичээрэй.", "Each solution has one mistake. Find it and write the right answer."),
         ("Функцийн тухай түгээмэл алдааг таньж засах.", "Recognise and correct common mistakes about functions."),
         ("Хариуг анхны нөхцөлд орлуулж шалгана.", "Check the answer against the original facts."))


@G.kind("find-the-mistake", 1, [(4, -1, 2, BOLD), (-2, 5, 3, SARAA), (3, 2, -4, NOMIN)])
def _(m, b, d, nm):
    i = f"x {sg(d)}"
    f = lin(m, b)
    return P(f"$f(x) = {f}$. {nm[0]} $f({i}) = {lin(m, b+d)}$ гэж бичжээ. $f({i})$-ийн зөв илэрхийллийг хялбарчилж бичээрэй.", f"$f(x) = {f}$. {nm[1]} wrote $f({i}) = {lin(m, b+d)}$. Write the right expression for $f({i})$, simplified.", f"${lin(m, m*d+b)}$",
             [(f"${lin(m, b+d)}$", "outside", (f"Энэ нь $f(x) {sg(d)}$. Өөрчлөлт хаалтан дотор хийгдэх ёстой.", f"That is $f(x) {sg(d)}$. The change belongs inside the bracket.")), (f"${lin(m, m*d)}$", "forgot-constant", ("Сул гишүүнийг орхижээ.", "The constant term was left out.")), (f"${lin(m, b-m*d)}$", "sign")],
             (f"Алдаа: {W(d, 'acc')} гаралтад нэмжээ. Зөв нь $f({i}) = {m}({i}) {sg(b)} = {lin(m, m*d+b)}$.", f"The mistake: ${d}$ was added to the output. Rightly $f({i}) = {m}({i}) {sg(b)} = {lin(m, m*d+b)}$."), (f"$x$-ийн оронд $({i})$ бичээд хаалтыг задлаарай.", f"Write $({i})$ in place of $x$ and expand."), [f"Eq(expand({m}*(x+({d}))+({b})), {m}*x+({m*d+b}))"])


@G.kind("find-the-mistake", 1, [(-4, 21, 5, TEMUULEN), (3, 12, 3, NOMIN), (10, 74, 8, BOLD)])
def _(c, v, r, nm):
    return P(f"$f(x) = x^2 {sg(c)}$. {nm[0]} $f(x) = {v}$ тэгшитгэлийн шийдийг зөвхөн $x = {r}$ гэж бичжээ. Орхисон шийдийг нь олоорой.", f"$f(x) = x^2 {sg(c)}$. {nm[1]} solved $f(x) = {v}$ and wrote only $x = {r}$. Find the solution that is missing.", f"$x = {-r}$",
             [(f"$x = {r}$", "student", ("Энэ шийд бичигдсэн байгаа.", "That solution is already written.")), ("$x = 0$", "example", (f"$f(0) = {c}$ тул энэ шийд болохгүй.", f"$f(0) = {c}$, so this is not a solution.")), (f"$x = {v}$", "swap-io", (f"${v}$ нь гаралт. Түүнийг өгөх оролтыг олно.", f"${v}$ is the output. Find the input that gives it."))],
             (f"$x^2 = {r*r}$ тэгшитгэл $x = {r}$, $x = {-r}$ гэсэн хоёр шийдтэй, учир нь $({-r})^2 = {r*r}$.", f"$x^2 = {r*r}$ has two solutions, $x = {r}$ and $x = {-r}$, because $({-r})^2 = {r*r}$."), (f"Квадрат нь ${r*r}$ байх бүх тоог бодоорой.", f"Think of every number whose square is ${r*r}$."), [f"Eq(({-r})**2+({c}), {v})"])


@G.kind("find-the-mistake", 2, [(-3, SARAA), (5, BOLD), (-7, TEMUULEN)])
def _(b, nm):
    return P(f"$f(x) = {qd(1, b, 0)}$. {nm[0]} $f(-x) = {qd(-1, -b, 0)}$ гэж бичжээ. $f(-x)$-ийн зөв илэрхийллийг бичээрэй.", f"$f(x) = {qd(1, b, 0)}$. {nm[1]} wrote $f(-x) = {qd(-1, -b, 0)}$. Write the right expression for $f(-x)$.", f"${qd(1, -b, 0)}$",
             [(f"${qd(-1, -b, 0)}$", "outside", ("Энэ нь $-f(x)$: бүх гаралтын тэмдгийг сольжээ.", "That is $-f(x)$: the sign of the whole output was changed.")), (f"${qd(1, b, 0)}$", "sign", ("$x$-ийн нэгдүгээр зэргийн гишүүний тэмдэг өөрчлөгдөнө.", "The sign of the term with $x$ to the first power changes.")), (f"${qd(-1, b, 0)}$", "sign", ("$(-x)^2 = x^2$ тул квадратын тэмдэг хэвээр үлдэнэ.", "$(-x)^2 = x^2$, so the sign of the square stays."))],
             (f"$f(-x) = (-x)^2 {'-' if b < 0 else '+'} {abs(b)}(-x) = {qd(1, -b, 0)}$.",) * 2, ("$(-x)^2$ хэд вэ?", "What is $(-x)^2$?"), [f"Eq(expand((-x)**2+({b})*(-x)), x**2+({-b})*x)"])


@G.kind("find-the-mistake", 2, [(4, 3, BOLD), (7, -2, NOMIN), (5, 6, SARAA)])
def _(k, a, nm):
    t = F(lin(k, -k * a), lin(1, -a))
    no = ("тодорхойлогдохгүй", "undefined")
    return P(f"$f(x) = {t}$. {nm[0]} томьёог ${k}$ болгож хялбарчлаад $f({a}) = {k}$ гэв. $f({a})$ утгыг зөв олоорой. Утга байхгүй бол «тодорхойлогдохгүй» гэж бичээрэй.", f"$f(x) = {t}$. {nm[1]} simplified the rule to ${k}$ and said $f({a}) = {k}$. Find $f({a})$ correctly. If there is no value, write “undefined”.", no,
             [(n(k), "cancelled", (f"Хялбарчлал зөвхөн $x \\ne {a}$ үед хүчинтэй.", f"The simplification holds only for $x \\ne {a}$.")), (n(0), "zero-over-zero", ("Хүртвэр тэг байсан ч тэг хуваарьт хувааж болохгүй.", "Even with a zero numerator, division by zero is not allowed.")), (n(1), "zero-over-zero", ("$0$-ийг $0$-д хуваахад $1$ гарахгүй. Тэгд хуваах үйлдэл байхгүй.", "Dividing $0$ by $0$ does not give $1$. There is no division by zero."))],
             (f"$x = {a}$ үед хуваарь ${a} {sg(-a)} = 0$. Тэгд хуваах боломжгүй тул $f({a})$ тодорхойлогдохгүй. Бусад бүх $x$-д $f(x) = {k}$.", f"At $x = {a}$ the denominator is ${a} {sg(-a)} = 0$. Division by zero is impossible, so $f({a})$ is undefined. For every other $x$, $f(x) = {k}$."), (f"{W(a, 'acc')} анхны томьёонд орлуулаарай.", f"Put ${a}$ into the original rule."), [f"Eq({a}-({a}), 0)", f"Eq(({k}*({a+1})-({k*a}))/(({a+1})-({a})), {k})"])


@G.kind("find-the-mistake", 2, [(-3, 2, 0, NOMIN), (-2, 5, -3, TEMUULEN), (-4, 1, 2, BOLD)])
def _(p, q, k, nm):
    a, b = p * p + k, q * q + k
    lo, hi = min(a, b), max(a, b)
    t = f"x^2 {sg(k)}" if k else "x^2"
    return P(f"$f(x) = {t}$, ${p} \\le x \\le {q}$. {nm[0]} хоёр захын утгыг бодоод утгын мужийг ${lo} \\le y \\le {hi}$ гэж бичжээ. Утгын мужийг зөв бичээрэй.", f"$f(x) = {t}$ for ${p} \\le x \\le {q}$. {nm[1]} worked out the two end values and wrote the range as ${lo} \\le y \\le {hi}$. Write the range correctly.", I(k, hi, "y"),
             [(I(lo, hi, "y"), "ends-only", ("$x = 0$ дээр утга үүнээс бага.", "At $x = 0$ the value is smaller than this.")), (I(k, lo, "y"), "ends-only", ("Нөгөө захын илүү их утгыг орхижээ.", "The greater value at the other end was left out.")), (f"$y \\ge {k}$", "forgot-restriction", ("$x$-ийн завсар хязгаартай тул гаралт хязгааргүй өсөхгүй.", "The interval of $x$ is limited, so the output does not grow for ever."))],
             (f"$x^2$-ийн хамгийн бага утга $x = 0$ дээр гарна, $0$ нь энэ завсарт орно: $f(0) = {k}$. $f({p}) = {a}$, $f({q}) = {b}$. Иймд {I(k, hi, 'y')}.", f"$x^2$ is least at $x = 0$, and $0$ is in this interval: $f(0) = {k}$. $f({p}) = {a}$ and $f({q}) = {b}$. So {I(k, hi, 'y')}."), ("Завсрын дотор $x^2$ хамгийн багадаа хэд болох вэ?", "How small can $x^2$ be inside the interval?"),
             [f"Eq(Max(({p})**2, ({q})**2)+({k}), {hi})", f"{p} < 0", f"{q} > 0"])


@G.kind("find-the-mistake", 2, [([(-5, 3), (-2, -2), (3, 4), (5, 1)], SARAA), ([(-5, 1), (-3, -4), (1, 2), (5, -2)], BOLD), ([(-4, 5), (0, -3), (4, 3), (6, -1)], NOMIN)])
def _(p, nm):
    (a, y1), (b, y2) = p[1], p[2]
    J = lambda u, v: I(u, v, s="<")
    return P(f"{nm[0]} $f$ функцийн өсөх завсрыг {J(y1, y2)} гэж уншжээ. Зөв завсрыг $a < x < b$ хэлбэрээр бичээрэй.", f"{nm[1]} read the interval in which $f$ increases as {J(y1, y2)}. Write the right interval in the form $a < x < b$.", J(a, b),
             [(J(y1, y2), "axis-swap", ("Энэ хоёр тоо $y$ тэнхлэгийнх. Завсрыг $x$-ээр бичнэ.", "Those two numbers are from the $y$-axis. The interval is about $x$.")), (J(b, p[3][0]), "flip", ("Энэ завсарт функц буурна.", "In this interval the function decreases.")), (J(p[0][0], a), "flip", ("Энэ завсарт функц буурна.", "In this interval the function decreases."))],
             (f"График $x = {a}$ үеэс $x = {b}$ хүртэл өгсөнө: {J(a, b)}. Алдаа нь $y$ тэнхлэгээс уншсан явдал.", f"The graph rises from $x = {a}$ to $x = {b}$: {J(a, b)}. The mistake was reading from the $y$-axis."), ("Графикийг зүүнээс баруун тийш уншаарай.", "Read the graph from left to right."), [f"{y1} < {y2}", f"{p[0][1]} > {y1}", f"{y2} > {p[3][1]}"], fig=plane(paths=[p]))


@G.kind("find-the-mistake", 3, [([(0, 0), (2, 12), (3, 12), (5, 36), (9, 44)], 2, BOLD), ([(0, 0), (1, 16), (3, 24), (5, 24), (8, 48)], 0, TEMUULEN), ([(0, 0), (3, 12), (4, 12), (6, 40), (8, 48)], 2, SARAA)])
def _(p, i, nm):
    sp_ = [Q(d - b, c - a) for (a, b), (c, d) in zip(p, p[1:])]
    assert max(sp_) == sp_[i] and sp_.count(max(sp_)) == 1
    J = lambda k: I(p[k][0], p[k + 1][0], "t", "<")
    fl = sp_.index(0)
    ot = [k for k in range(4) if k not in (i, 3, fl)][0]
    return P(f"График дугуйчны туулсан замыг харуулна. {nm[0]} «график {J(3)} үед хамгийн өндөр байгаа тул тэр үед хамгийн хурдан явсан» гэв. Дугуйчин үнэндээ хэзээ хамгийн хурдан явсан бэ? Мөн ийм давхар тэнцэтгэл бишээр бичээрэй.", f"The graph shows how far a cyclist has ridden. {nm[1]} says “the graph is highest for {J(3)}, so the cyclist was fastest then”. When was the cyclist really fastest? Write a double inequality of the same form.", J(i),
             [(J(3), "height-read", ("Өндөр нь туулсан замыг заана. Хурдыг налалт нь заана.", "The height shows the distance. The steepness shows the speed.")), (J(fl), "misread", ("Энэ хэсэгт график тэгш: дугуйчин зогссон байна.", "The graph is flat here: the cyclist is not moving.")), (J(ot), "misread", ("Энэ хэсэгт илүү эгц хэсгээс удаан явсан. Нэг цагт явсан замыг жишээрэй.", "Here the cyclist is slower than on the steepest piece. Compare the distance covered in one hour."))],
             (f"Хурднууд дарааллаараа ${',\\ '.join(rat(x) for x in sp_)}$ км/цаг. Хамгийн их нь {J(i)} үед.", f"The speeds in order are ${',\\ '.join(rat(x) for x in sp_)}$ km/h. The greatest is for {J(i)}."), ("Хэсэг бүрд нэг цагт хэдэн километр явсныг олоорой.", "Find how many kilometres are covered in one hour on each piece."), [f"Eq(Max({','.join(S(x) for x in sp_)}), Rational({p[i+1][1]-p[i][1]},{p[i+1][0]-p[i][0]}))"],
             fig=dfig(("Хугацаа t (цаг)", "Time t (hours)"), ("Зам (км)", "Distance (km)"), (0, 9), (0, 48), 1, 4, paths=[p]))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Problems with several steps"),
         ("Нэг алхмын гаралт дараагийн алхмын оролт болно.", "The output of one step becomes the input of the next."),
         ("Функцийн хэд хэдэн чадварыг нэг бодлогод холбох.", "Join several function skills in one problem."),
         ("Юуг олох ёстойгоо бичээд эцсээс нь ухарч бодно.", "Write down what is wanted and work backwards from it."))


@H.kind("reverse", 1, [((4, 1, 5, 3, 2), 1), ((3, 5, 2, 1, 4), 5), ((2, 4, 5, 3, 1), 2)])
def _(ys, v):
    f = dict(zip(range(1, 6), ys))
    inv = {b: a for a, b in f.items()}
    m = inv[v]
    x = inv[m]
    t = table(["$x$", *(n(i) for i in range(1, 6))], [["$f(x)$", *map(n, ys)]])
    return P(f"Хүснэгтэд $f$ функцийг өгчээ. $f(f(x)) = {v}$ байх $x$-ийг олоорой.{t}", f"The table gives the function $f$. Find the $x$ with $f(f(x)) = {v}$.{t}", f"$x = {x}$",
             [(f"$x = {m}$", "halfway", (f"Энэ нь $f(x) = {v}$ байх $x$. Нэг алхам дутуу.", f"That is the $x$ with $f(x) = {v}$. One step is missing.")), (f"$x = {f[f[v]]}$", "forward", (f"Энэ нь $f(f({v}))$. ${v}$ нь оролт биш, эцсийн гаралт.", f"That is $f(f({v}))$. ${v}$ is the final output, not the input.")), (f"$x = {f[v]}$", "forward", (f"Энэ нь $f({v})$.", f"That is $f({v})$."))],
             (f"$f({m}) = {v}$ тул дотор талын утга ${m}$. $f({x}) = {m}$ тул $x = {x}$.", f"$f({m}) = {v}$, so the inner value is ${m}$. $f({x}) = {m}$, so $x = {x}$."), (f"Хүснэгтийн доод мөрөөс ${v}$ тоог олоод ухарч яваарай.", f"Find ${v}$ in the lower row and work backwards."), [f"Eq({f[f[x]]}, {v})", f"Eq({[f[f[i]] for i in f].count(v)}, 1)"])


@H.kind("reverse", 2, [(5, 2, 17, -3), (-4, 3, 14, -5), (10, 2, 2, -4)])
def _(c, p, v, q):
    a = Q(v - c, p * p)
    r = a * q * q + c
    l_ = Q(v - c, p) * q + c
    return P(f"$f(x) = ax^2 + c$, $f(0) = {c}$, $f({p}) = {v}$. $f({q})$ утгыг олоорой.", f"$f(x) = ax^2 + c$, $f(0) = {c}$ and $f({p}) = {v}$. Find $f({q})$.", n(r),
             [(n(l_), "not-squared", ("$x$-ийг квадрат зэрэгт дэвшүүлээгүй байна.", "The $x$ was not squared.")), (n(a * q * q), "forgot-constant", ("$c$ гишүүнийг орхижээ.", "The term $c$ was left out.")), (n(-a * q * q + c), "sign", (f"$({q})^2 = {q*q}$, эерэг тоо.", f"$({q})^2 = {q*q}$, a positive number."))],
             (f"$f(0) = c = {c}$. $f({p}) = {p*p}a {sg(c)} = {v}$, $a = {rat(a)}$. $f({q}) = {rat(a)} \\cdot {q*q} {sg(c)} = {rat(r)}$.", f"$f(0) = c = {c}$. $f({p}) = {p*p}a {sg(c)} = {v}$, so $a = {rat(a)}$. $f({q}) = {rat(a)} \\cdot {q*q} {sg(c)} = {rat(r)}$."), ("$f(0)$ нь $c$-г шууд өгнө.", "$f(0)$ gives $c$ at once."), [f"Eq({S(a)}*({p})**2+({c}), {v})", f"Eq({S(a)}*({q})**2+({c}), {S(r)})"])


@H.kind("figure", 2, [({1: 9, 2: 4, 4: 6, 6: 1}, {2: 3, 3: 8, 4: 2, 6: 5}), ({0: 5, 1: -2, 3: 7, 5: 4}, {1: 6, 2: 9, 3: -1, 5: 3}), ({-2: 1, 0: 8, 1: 3, 4: 5}, {-2: 6, 1: 7, 3: 9, 4: 2})])
def _(f, g):
    s = {x: f[x] + g[x] for x in f if x in g}
    v = max(s.values())
    col = max(a + b for a, b in zip(f.values(), g.values()))
    t = lambda h, d: table(["$x$", *map(n, d)], [[f"${h}(x)$", *map(n, d.values())]])
    TT = t("f", f).rstrip() + t("g", g)
    al = [k for k in s.values() if k != v]
    lst = ", ".join(f"$x = {x}$ үед ${par(f[x])} + {par(g[x])} = {k}$" for x, k in s.items())
    lse = ", ".join(f"at $x = {x}$, ${par(f[x])} + {par(g[x])} = {k}$" for x, k in s.items())
    return P(f"$f$ ба $g$ функцийг хүснэгтээр өгчээ. $h(x) = f(x) + g(x)$ функцийн хамгийн их утгыг олоорой.{TT}", f"The functions $f$ and $g$ are given by tables. Find the greatest value of $h(x) = f(x) + g(x)$.{TT}", n(v),
             [(n(max(f.values()) + max(g.values())), "different-inputs", ("Хоёр функцийн хамгийн их утга өөр өөр $x$ дээр гарсан. Ижил $x$ дээрх утгуудыг нэмнэ.", "The two greatest values are at different $x$. Add values at the same $x$.")), (n(col), "different-inputs", ("Хүснэгтийн баганыг байрлалаар нь нэмжээ. Хоёр хүснэгтийн $x$ ижил биш.", "The columns were added by their position, but the two tables have different $x$.")), (n(al[0]), "misread", ("Өөр нэг $x$ дээр нийлбэр үүнээс их.", "At another $x$ the sum is greater."))],
             (f"$h$ нь $f$ ба $g$ хоёулаа тодорхойлогдсон $x$ дээр л утгатай: {lst}. Хамгийн их нь ${v}$.", f"$h$ has a value only where both $f$ and $g$ are defined: {lse}. The greatest is ${v}$."), ("Аль $x$ хоёр хүснэгтэд хоёуланд нь байна вэ?", "Which $x$ are in both tables?"), [f"Eq(Max({','.join(f'({f[x]})+({g[x]})' for x in s)}), {v})"])


def tiles(k=3):
    m = k + 2
    q = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d)]
    return plane(x=(-1, m + 1), y=(-1, m + 1), bare=True, regions=[q(0, 0, m, 1), q(0, m - 1, m, m), q(0, 1, 1, m - 1), q(m - 1, 1, m, m - 1)],
                 paths=[[(0, 0), (m, 0), (m, m), (0, m), (0, 0)], [(1, 1), (m - 1, 1), (m - 1, m - 1), (1, m - 1), (1, 1)]])


@H.kind("figure", 3, [(44,), (36,), (28,)])
def _(g):
    k = (g - 4) // 4
    T = lambda v: (f"${v}$ хавтан", f"${v}$ tiles")
    return P(f"Цагаан хавтангаар $n \\times n$ квадрат шал хийж, гадуур нь нэг эгнээ саарал хавтан тойруулав. Зурагт $n = 3$ тохиолдлыг үзүүлжээ. Саарал хавтан ${g}$ бол цагаан хавтан хэд вэ?", f"A square floor of $n \\times n$ white tiles has one row of grey tiles all round it. The picture shows $n = 3$. If ${g}$ grey tiles were used, how many white tiles are there?", T(k * k),
             [(T((g // 4)**2), "corners", ("Булангийн $4$ саарал хавтанг тооцоогүй байна.", "The $4$ grey corner tiles were not counted.")), (T((k + 2)**2), "misread", ("Энэ нь саарал хавтантай нийлсэн бүх хавтангийн тоо.", "That is the number of all the tiles, grey ones included.")), (T(k), "halfway", ("Энэ нь $n$. Цагаан хавтангийн тоо $n^2$.", "That is $n$. The number of white tiles is $n^2$."))],
             (f"Саарал хавтангийн тоо $g(n) = 4n + 4$. $4n + 4 = {g}$, $n = {k}$. Цагаан хавтан ${k}^2 = {k*k}$.", f"The number of grey tiles is $g(n) = 4n + 4$. $4n + 4 = {g}$ gives $n = {k}$. White tiles: ${k}^2 = {k*k}$."), ("Саарал хавтангийн тоог $n$-ээр илэрхийлээрэй. Дөрвөн буланг мартаж болохгүй.", "Write the number of grey tiles in terms of $n$. Remember the four corners."), [f"Eq(({k}+2)**2-{k}**2, {g})"], fig=tiles())


@H.kind("modelling", 3, [(60, 8, 90, 12), (50, 6, 70, 20), (72, 9, 85, 18)])
def _(v0, r, s, left):
    t = Q(v0 - left, r)
    K = lambda x: (f"${x}$ км", f"${x}$ km")
    d = int(t * s)
    return P(f"Машин $t$ цагт $s(t) = {s}t$ км явах ба саванд нь $V(t) = {v0} - {r}t$ л бензин үлдэнэ. Саванд ${left}$ л бензин үлдэхэд машин хэдэн км явсан байх вэ?", f"In $t$ hours a car travels $s(t) = {s}t$ km, and $V(t) = {v0} - {r}t$ litres of petrol are left in the tank. How many km has the car travelled when ${left}$ litres are left?", K(d),
             [(K(int(t)), "halfway", ("Энэ нь цаг. Замыг $s(t)$ функцээр олно.", "That is the number of hours. Use $s(t)$ for the distance.")), (K(s * left), "swap-io", (f"${left}$ л бол $V$ функцийн гаралт. Түүнийг $s$ функцийн оролт болгож болохгүй.", f"${left}$ litres is an output of $V$. It cannot be the input of $s$.")), (K(s * (v0 - left)), "units-mixed", (f"Зарцуулсан ${v0-left}$ литрийг цаг гэж үзжээ. Түүнийг эхлээд {W(r, 'dat')} хуваана.", f"The ${v0-left}$ litres used were taken for hours. First divide them by ${r}$."))],
             (f"${v0} - {r}t = {left}$, $t = {t}$. $s({t}) = {s} \\cdot {t} = {d}$ км.", f"${v0} - {r}t = {left}$, $t = {t}$. $s({t}) = {s} \\cdot {t} = {d}$ km."), ("Хоёр функцийг холбож байгаа хэмжигдэхүүн нь хугацаа.", "Time is the quantity that links the two functions."), [f"Eq({v0}-{r}*{t}, {left})", f"Eq({s}*{t}, {d})"])


@H.kind("figure", 3, [(12, 8, 3), (20, 6, 4), (21, 10, 5)])
def _(a, h, k):
    x = Q(2 * a, k + 1)
    assert 0 < x <= a
    sc = 5.4 / a
    X = 0.36 * 5.4
    hh = min(max(h * sc, 2.2), 3.4)
    fig = geo_fig({"A": (0, 0), "B": (5.4, 0), "C": (5.4, hh), "D": (0, hh), "P": (X, 0)}, [seg("A", "P", "x"), seg("P", "B"), seg("B", "C", str(h)), seg("C", "D", str(a)), seg("D", "A"), seg("D", "P")], show=("A", "B", "C", "D", "P"), height=180)
    C_ = lambda v: (f"${rat(v)}$ см", f"${rat(v)}$ cm")
    return P(f"$ABCD$ тэгш өнцөгтийн талууд ${a}$ см, ${h}$ см. $P$ цэг $AB$ тал дээр оршино, $AP = x$ см. Тэгш өнцөгтийн үлдсэн хэсгийн талбай $ADP$ гурвалжны талбайгаас ${k}$ дахин их бол $x$-ийг олоорой.", f"The rectangle $ABCD$ has sides ${a}$ cm and ${h}$ cm. The point $P$ is on the side $AB$ and $AP = x$ cm. The area of the rest of the rectangle is ${k}$ times the area of the triangle $ADP$. Find $x$.", C_(x),
             [(C_(Q(a, k + 1)), "half-forgotten", ("Гурвалжны талбайн $\\frac{1}{2}$ үржүүлэгчийг мартжээ.", "The factor $\\frac{1}{2}$ in the area of the triangle was forgotten.")), (C_(Q(2 * a, k)), "part-whole", (f"Үлдсэн хэсэг биш, бүх тэгш өнцөгт ${k}$ дахин их гэж үзжээ.", f"The whole rectangle was taken to be ${k}$ times the triangle, not the rest of it.")), (C_(Q(a, k)), "part-whole", (f"Талыг шууд {W(k, 'dat')} хуваажээ. Талбайнуудын хамаарлыг бичнэ.", f"The side was simply divided by ${k}$. Write a relation between the areas."))],
             (f"Гурвалжны талбай $S(x) = \\frac{{1}}{{2}} \\cdot {h} \\cdot x = {h//2}x$, тэгш өнцөгтийнх ${a*h}$. ${a*h} - {h//2}x = {k} \\cdot {h//2}x$, ${h//2*(k+1)}x = {a*h}$, $x = {rat(x)}$.", f"The triangle has area $S(x) = \\frac{{1}}{{2}} \\cdot {h} \\cdot x = {h//2}x$ and the rectangle ${a*h}$. ${a*h} - {h//2}x = {k} \\cdot {h//2}x$, ${h//2*(k+1)}x = {a*h}$, $x = {rat(x)}$."),
             ("Гурвалжны талбайг $x$-ийн функц болгон бичээрэй.", "Write the area of the triangle as a function of $x$."), [f"Eq({a}*{h}-{h}*({S(x)})/2, {k}*{h}*({S(x)})/2)"], fig=fig)


@H.kind("multi-step", 3, [(1, 2, -1, 8), (2, 1, -1, 13), (3, -5, -2, 15)])
def _(m, b, r, c):
    x = Q(c - b, m - r)
    y = m * x + b
    return P(f"$f(x) = {lin(m, b)}$, $g(x) = {rev(r, c)}$. $x$ бүрд $f(x)$ ба $g(x)$ хоёрын ихийг нь $h(x)$ гэе. Хоёул тэнцүү бол тэр утгыг нь авна. $h(x)$-ийн хамгийн бага утгыг олоорой.", f"$f(x) = {lin(m, b)}$ and $g(x) = {rev(r, c)}$. For each $x$, $h(x)$ is the greater of $f(x)$ and $g(x)$, or their common value if they are equal. Find the least value of $h(x)$.", n(y),
             [(n(x), "input-for-output", ("Энэ нь хамгийн бага утга гарах $x$. Утгыг нь олно.", "That is the $x$ where the least value occurs. The value itself is needed.")), (n(c), "example", (f"Энэ нь $h(0)$. Өөр $x$ дээр $h(x)$ үүнээс бага.", f"That is $h(0)$. At other $x$ the value of $h(x)$ is smaller.")), (n(2 * y), "operation", ("Хоёр утгыг нэмжээ. $h(x)$ нь зөвхөн нэг утга.", "The two values were added. $h(x)$ is just one of them."))],
             (f"$f$ өснө, $g$ буурна. $f(x) = g(x)$ үед $x = {rat(x)}$, утга нь ${rat(y)}$. Зүүн талд $g(x) > {rat(y)}$, баруун талд $f(x) > {rat(y)}$. Иймд хамгийн бага утга ${rat(y)}$.", f"$f$ increases and $g$ decreases. $f(x) = g(x)$ at $x = {rat(x)}$, where the value is ${rat(y)}$. To the left $g(x) > {rat(y)}$ and to the right $f(x) > {rat(y)}$. So the least value is ${rat(y)}$."),
             ("Хоёр графикийг тоймлон зураад дээд талынхыг нь дагаж яваарай.", "Sketch both graphs and follow the higher one."), [f"Eq({m}*({S(x)})+({b}), {S(y)})", f"Eq({r}*({S(x)})+({c}), {S(y)})", f"{r}*({S(x-1)})+({c}) > {S(y)}", f"{m}*({S(x+1)})+({b}) > {S(y)}"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Функцийн өгсөн чанарыг ашиглаж шинэ дүгнэлт гаргана.", "Use the given property of a function to find something new."),
         ("Функцийн чанараас шинэ дүгнэлт гаргах.", "Draw new conclusions from a property of a function."),
         ("Тохиромжтой оролт авах эсвэл илэрхийллийг өөр хэлбэрт бичих нь тусална.", "A convenient input or another form of the expression helps."))


@X.kind("multi-step", 4, [(1, 4), (2, 6), (3, 8)])
def _(c, m):
    v = c * m + m * (m - 1) // 2
    s = [c]
    for i in range(1, m):
        s.append(s[-1] + c + i)
    return P(f"Бүх натурал $a$, $b$-д $f(a + b) = f(a) + f(b) + ab$, мөн $f(1) = {c}$. $f({m})$ утгыг олоорой.", f"For all natural numbers $a$ and $b$, $f(a + b) = f(a) + f(b) + ab$, and $f(1) = {c}$. Find $f({m})$.", n(v),
             [(n(c * m), "additive", ("$ab$ гишүүнийг орхижээ.", "The term $ab$ was left out.")), (n(s[-2]), "one-step-off", (f"Энэ нь $f({m-1})$. Нэг алхам дутуу.", f"That is $f({m-1})$. One step is missing.")), (n(v + 1), "arith", (f"Сүүлийн алхамд $a = {m-1}$, $b = 1$ тул $ab = {m-1}$. Нэгээр илүү нэмжээ.", f"At the last step $a = {m-1}$ and $b = 1$, so $ab = {m-1}$. One too many was added.")), (n(v - c), "arith", ("$f(1)$-ийг нэг удаа дутуу нэмжээ.", "$f(1)$ was added one time too few."))],
             (f"$b = 1$ гэвэл $f(a + 1) = f(a) + {c} + a$. Дараалан бодвол ${',\\ '.join(f'f({i+1}) = {y}' for i, y in enumerate(s))}$.", f"With $b = 1$, $f(a + 1) = f(a) + {c} + a$. Step by step ${',\\ '.join(f'f({i+1}) = {y}' for i, y in enumerate(s))}$."), ("$a = b = 1$ гэж авахад $f(2)$ гарна.", "Take $a = b = 1$ to get $f(2)$."), [f"Eq({c}*{m}+{m}*{m-1}/2, {v})"])


@X.kind("multi-step", 4, [(10, 8), (12, 6), (8, 10)])
def _(c, s):
    k = c - 1
    v = Q(k * s, 2)
    return P(f"Бүх $x$-д $f(x) + f({c} - x) = {s}$. $f(1) + f(2) + f(3) + \\ldots + f({k})$ нийлбэрийг олоорой.", f"For every $x$, $f(x) + f({c} - x) = {s}$. Find the sum $f(1) + f(2) + f(3) + \\ldots + f({k})$.", n(v),
             [(n(k * s), "doubled", ("Хос бүрийг хоёр удаа тоолжээ.", "Each pair was counted twice.")), (n(v - Q(s, 2)), "middle", (f"Дундах $f({c//2})$ гишүүн хосгүй үлдсэнийг нэмээгүй байна.", f"The middle term $f({c//2})$ has no partner and was not added.")), (n(v + Q(s, 2)), "middle", (f"Дундах $f({c//2})$ нь ${s}$ биш, ${s//2}$.", f"The middle term $f({c//2})$ is ${s//2}$, not ${s}$."))],
             (f"$f(1) + f({k}) = {s}$, $f(2) + f({k-1}) = {s}$ гэх мэт ${c//2-1}$ хос бий. $x = {c//2}$ үед $2f({c//2}) = {s}$, $f({c//2}) = {s//2}$. Нийлбэр ${c//2-1} \\cdot {s} + {s//2} = {rat(v)}$.", f"$f(1) + f({k}) = {s}$, $f(2) + f({k-1}) = {s}$ and so on: ${c//2-1}$ pairs. At $x = {c//2}$ we get $2f({c//2}) = {s}$, so $f({c//2}) = {s//2}$. The sum is ${c//2-1} \\cdot {s} + {s//2} = {rat(v)}$."),
             ("Эхний ба сүүлийн гишүүнийг хослуулаарай.", "Pair the first term with the last."), [f"Eq({c//2-1}*{s}+Rational({s},2), {S(v)})", f"Eq(1+{k}, {c})"])


@X.kind("multi-step", 4, [(1, 2, -1, 1, 5), (0, 3, -4, 1, 8), (1, 5, 1, 2, -8)])
def _(inc, p, q, r, s):
    a = Q(s - q, p - r)
    L, R_ = lin(p, q, "a"), lin(r, s, "a")
    t, o = ("<", ">") if inc else (">", "<")
    return P(f"$f$ нь бүх тоон дээр тодорхойлогдсон {'өсөх' if inc else 'буурах'} функц. $f({L}) < f({R_})$ байх бүх $a$-г тэнцэтгэл бишээр бичээрэй.", f"The function $f$ is defined for all numbers and is {'increasing' if inc else 'decreasing'}. Write, as an inequality, every $a$ for which $f({L}) < f({R_})$.", f"$a {t} {rat(a)}$",
             [(f"$a {o} {rat(a)}$", "flip", ("Өсөх функцийн их оролтод их гаралт, буурах функцийн их оролтод бага гаралт харгалзана.", "For an increasing function a greater input has a greater output. For a decreasing one it has a smaller output.")), (f"$a {'\\le' if inc else '\\ge'} {rat(a)}$", "strict", ("Энэ утганд хоёр оролт тэнцүү тул гаралтууд нь ч тэнцүү.", "At this value the two inputs are equal, so the outputs are equal too.")), (f"$a {t} {rat(Q(s + q, p - r))}$", "sign")],
             (f"$f$ {'өсөх' if inc else 'буурах'} функц тул $f({L}) < f({R_})$ үед ${L} {t} {R_}$. Эндээс $a {t} {rat(a)}$.", f"Since $f$ is {'increasing' if inc else 'decreasing'}, $f({L}) < f({R_})$ means ${L} {t} {R_}$. So $a {t} {rat(a)}$."), ("Гаралтуудын тэнцэтгэл бишээс оролтуудын тэнцэтгэл биш рүү шилжээрэй.", "Go from the inequality of the outputs to one of the inputs."), [f"Eq({p}*({S(a)})+({q}), {r}*({S(a)})+({s}))", f"{p}*({S(a - 1 if inc else a + 1)})+({q}) {t} {r}*({S(a - 1 if inc else a + 1)})+({s})"])


@X.kind("multi-step", 5, [(10, 2), (5, 3), (14, 2)])
def _(p, q):
    N = p + q
    ds = [d for d in range(1, N + 1) if N % d == 0]
    v = 2 * len(ds)
    fr = F(f"x + {p}", f"x - {q}")
    return P(f"$f(x) = {fr}$. Хэдэн бүхэл $x$-ийн хувьд $f(x)$ бүхэл тоо байх вэ?", f"$f(x) = {fr}$. For how many integers $x$ is $f(x)$ an integer?", n(v),
             [(n(len(ds)), "negative-forgotten", ("Хуваарь сөрөг байж болохыг орхижээ.", "The denominator may be negative too.")), (n(v - 2), "one-forgotten", ("Хоёр утга орхигджээ. Хуваагч бүрийг эерэг, сөрөг тэмдэгтэй нь тоолоорой.", "Two values are missing. Count each divisor with both signs.")), (n(v - 1), "one-forgotten", ("Нэг утга орхигджээ. Эерэг, сөрөг хуваагчид ижил тоотой.", "One value is missing. There are as many negative divisors as positive ones."))],
             (f"$x + {p} = (x - {q}) + {N}$ тул $f(x) = 1 + \\frac{{{N}}}{{x - {q}}}$. $x - {q}$ нь {W(N, 'gen')} хуваагч байх ёстой. Эерэг ${len(ds)}$, сөрөг ${len(ds)}$, нийт ${v}$ утга.", f"$x + {p} = (x - {q}) + {N}$, so $f(x) = 1 + \\frac{{{N}}}{{x - {q}}}$. $x - {q}$ must be a divisor of ${N}$. There are ${len(ds)}$ positive and ${len(ds)}$ negative ones, ${v}$ in all."),
             (f"Хүртвэрийг $(x - {q})$ ба тооны нийлбэр болгож бичээрэй.", f"Write the numerator as $(x - {q})$ plus a number."), [f"Eq(simplify((x+{p})/(x-{q}) - 1 - {N}/(x-{q})), 0)", f"Eq(2*divisor_count({N}), {v})"])


PARTS = [A, B, C, D, E, F_, G, H, X]
