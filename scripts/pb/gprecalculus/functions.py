# -*- coding: utf-8 -*-
"""Precalculus · Functions & Their Graphs.

Skill: move between the rule, the graph, the table and the story of one
function: say where it lives (domain, range), how it runs (rising, falling,
local extrema), feed one function to another, undo a function, use symmetry.
What goes wrong: intervals named by y instead of x, a domain read from the
simplified rule, the order of a composition, an inverse taken from the wrong
half, one matching point taken as a proof of symmetry.
Can do it: read from two graphs how a composition behaves, find the solutions
of f(f(x)) = k from a picture, choose the branch of an inverse, and turn a
condition on symmetry or monotonicity into an equation for the unknown.
"""
import itertools

import sympy as sp

from bank_kit import WHY, P, Part, Q, S, W, curve, lin, plane, pt, rat, sg, table
from graph_kit import two

UNIT, PREFIX = "functions-and-their-graphs", "pcl-fn"
TITLE = ("Функц ба түүний график", "Functions & Their Graphs")
BLURB = ("Тодорхойлогдох муж, утгын муж ба графикийн шинж; давхар функц; урвуу функц; тэгш, сондгой функцийн тэгш хэм.",
         "Domain, range, and graph features; composition; inverse functions; even/odd symmetry.")
MASTERY = {
    "skill": ("Функцийн томьёо, график, хүснэгт, бодит утгыг хооронд нь холбож, давхар ба урвуу функц, тэгш хэмийг хэрэглэнэ.",
              "Connect the rule, the graph, the table and the story of a function, and use compositions, inverses and symmetry."),
    "mistakes": [
        ("Өсөх, буурах завсрыг $y$-ийн утгаар бичих.", "Writing an interval of increase or decrease with values of $y$."),
        ("Давхар функцийн тодорхойлогдох мужийг хялбарчилсан томьёоноос олох.", "Finding the domain of a composition from its simplified rule."),
        ("$f(g(x))$-д $f$-ийг эхэлж бодох.", "Using $f$ first in $f(g(x))$."),
        ("Урвуу функцийн язгуурын өмнөх тэмдгийг буруу авах.", "Taking the wrong sign of the root in an inverse."),
        ("Графикийн зөвхөн нэг талыг тоолох.", "Counting on one side of a symmetric graph only."),
    ],
    "canDo": ("Графикаас $f(f(x)) = k$ тэгшитгэлийн шийдийн тоог олж, давхар функцийн тодорхойлогдох мужийг зөв тогтоож, тэгш хэм ба өсөх, буурах чанарыг ашиглан тэнцэтгэл биш бодно.",
              "Find from a graph how many solutions $f(f(x)) = k$ has, give the true domain of a composition, and solve inequalities using symmetry and monotonicity."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "sign": ("Нэг тэмдгийг алджээ.", "A sign was lost."),
    "strict": ("Захын утга орох эсэхийг буруу шийджээ. Захын тоог орлуулж шалгаарай.", "The end values were treated wrongly. Put an end value in and check."),
    "missing-one": ("Бүх хариуг бичээгүй байна.", "Not every answer is listed."),
    "read-y": ("Эдгээр нь $y$-ийн утга. Завсрыг $x$-ээр бичнэ.", "Those are values of $y$. The interval is written with $x$."),
    "swap": ("Координатуудын байрыг сольжээ.", "The coordinates are the wrong way round."),
    "flip": ("Тэнцэтгэл бишийн тэмдэг эсрэг байна.", "The inequality points the wrong way."),
})

LT, LE = ("<", "<"), ("\\le", "\\le")


# --- helpers ----------------------------------------------------------------
def I(a, b, v="x", s=LE):
    return f"${rat(a)} {s[0]} {v} {s[1]} {rat(b)}$"


def n(v):
    return f"${rat(v)}$"


def xs(*v):
    return "$" + ",\\ ".join(f"x = {rat(q)}" for q in sorted(set(map(Q, v)))) + "$"


def e_(v, case):
    """The Mongolian ending of a whole number that ends a longer piece of maths."""
    return W(v, case).split("$")[-1]


def ns(v):
    """Numbers as separate pieces of maths, so that a line can break."""
    return ", ".join(n(q) for q in sorted(set(map(Q, v))))


def p_(x, y):
    return f"${pt(x, y)}$"


def neg(v):
    """A number after a minus sign or a dot."""
    return f"({rat(v)})" if v < 0 else rat(v)


def co(a, t):
    a = Q(a)
    return t if a == 1 else "-" + t if a == -1 else rat(a) + t


def qd(a, b, c, x="x"):
    t = co(a, f"{x}^2")
    if b:
        t += f" {'-' if b < 0 else '+'} {co(abs(Q(b)), x)}"
    return t + (f" {sg(c)}" if c else "")


def ip(pts, x):
    """The broken line through pts at x; None outside."""
    x = Q(x)
    for (a, b), (c, d) in zip(pts, pts[1:]):
        if a <= x <= c:
            return b + Q(d - b) * (x - a) / (c - a)
    return None


def sol(pts, k):
    """Every x where the broken line is at height k."""
    out = set()
    for (a, b), (c, d) in zip(pts, pts[1:]):
        if b == d:
            assert b != k, "a whole piece lies at this height"
            continue
        t = Q(k - b) / (d - b)
        if 0 <= t <= 1:
            out.add(a + t * (c - a))
    return sorted(out)


def ends(pts):
    ys = [b for _, b in pts]
    return min(ys), max(ys)


def gr(*paths, x=(-6, 6), y=(-6, 6), pair=False, **kw):
    """Broken lines on a grid; pair=True draws the second graph in blue."""
    if "points" in kw:
        kw["points"] = [(float(p[0]), float(p[1]), *p[2:]) for p in kw["points"]]
    for p in paths:
        assert all(x[0] <= a <= x[1] and y[0] <= b <= y[1] for a, b in p), p
    ps = [[(float(a), float(b)) for a, b in p] for p in paths]
    return plane(x=x, y=y, **(two(ps[:1], ps[1:]) if pair else {"paths": ps}), **kw)


def wave(p, q, u, v):
    """A smooth cubic with turning points (p, u) and (q, v)."""
    return lambda x: u + (v - u) * ((x - p) / (q - p)) ** 2 * (3 - 2 * (x - p) / (q - p))


def wr(w, t="arith"):
    """[(text, (mn, en)), …] -> wrong options that carry their own sentence."""
    return [(a, t, b) for a, b in w]


def at(expr, v):
    """A sympy text with x replaced by a number."""
    return expr.replace("x", f"({S(v)})")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Тодорхойлогдох ба утгын муж", "Domain and range"),
         ("Язгуур доторх илэрхийлэл сөрөг биш, хуваарь тэгээс ялгаатай байна.", "What stands under a root is not negative, and a denominator is not zero."),
         ("Тодорхойлогдох ба утгын мужийг график, хүснэгт, томьёо, бодит нөхцөлөөс олох.", "Find a domain or a range from a graph, a table, a rule or a real situation."),
         ("Тодорхойлогдох муж: бүх боломжит $x$. Утгын муж: гарч ирэх бүх $y$.", "Domain: every possible $x$. Range: every $y$ that comes out."))


@A.kind("figure", 1, [([(-5, -2), (-2, 1), (1, 3), (5, -1)], 0), ([(-5, -1), (-2, 2), (1, 2), (3, -2), (5, -3)], 1), ([(-5, 3), (-1, -1), (3, -3), (5, 3)], 2)])
def _(p, m):
    a, b = sol(p, 0)
    sgn = -1 if m == 2 else 1
    assert all((sgn * ip(p, Q(k, 10)) >= 0) == (a <= Q(k, 10) <= b) for k in range(-50, 51))
    f = ("h(x) = \\sqrt{g(x)}", "h(x) = \\frac{1}{\\sqrt{g(x)}}", "h(x) = \\sqrt{-g(x)}")[m]
    s, o = (LT, LE) if m == 1 else (LE, LT)
    need = ("g(x) \\ge 0", "g(x) > 0", "g(x) \\le 0")[m]
    lo, hi = ends(p)
    return P(f"Зурагт $y = g(x)$ функцийн график бүхэлдээ өгөгдөв. ${f}$ функцийн тодорхойлогдох мужийг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the whole graph of $y = g(x)$. Write the domain of ${f}$ as a double inequality.",
             I(a, b, s=s), [(I(a, b, s=o), "strict"), (I(-5, 5), "arith", ("Энэ нь $g$-ийн тодорхойлогдох муж. Язгуур доторх илэрхийллийн тэмдгийг шалгаарай.", "That is the domain of $g$. Check the sign of what stands under the root.")), (I(lo, hi), "read-y")],
             (f"${need}$ байх ёстой. График $x$ тэнхлэгтэй $x = {rat(a)}$ ба $x = {rat(b)}$ үед огтлолцоно. Нөхцөл энэ хоёрын хооронд биелнэ: {I(a, b, s=s)}.", f"We need ${need}$. The graph meets the $x$-axis at $x = {rat(a)}$ and $x = {rat(b)}$, and the condition holds between them: {I(a, b, s=s)}."),
             ("Язгуур доторх илэрхийлэл ямар тэмдэгтэй байх ёстой вэ? График $x$ тэнхлэгийн аль талд тийм байна вэ?", "What sign must the expression under the root have? On which side of the $x$-axis is the graph then?"), [f"Eq({S(ip(p, a))}, 0)", f"Eq({S(ip(p, b))}, 0)", f"{S(sgn * ip(p, (a + b) / 2))} > 0"], fig=gr(p))


@A.kind("figure", 2, [([(-5, 3), (-2, -3), (2, 1), (5, -2)], -1), ([(-5, -1), (-1, 3), (1, 1), (5, 5)], 2), ([(-5, 0), (-3, -4), (1, 0), (4, -3), (5, -3)], -2)])
def _(p, k):
    v = sol(p, k)
    assert len(v) == 3 and all(q.q == 1 for q in v)
    z = sol(p, 0)
    den = f"g(x) {sg(-k)}"
    return P(f"Зурагт $y = g(x)$ функцийн график өгөгдөв. $h(x) = \\frac{{1}}{{{den}}}$ функц $-5 \\le x \\le 5$ үеийн ямар $x$-д тодорхойлогдохгүй вэ? Бүгдийг бичээрэй.", f"The figure shows the graph of $y = g(x)$. For which $x$ with $-5 \\le x \\le 5$ is $h(x) = \\frac{{1}}{{{den}}}$ not defined? Write all of them.",
             xs(*v), [(xs(*z), "arith", (f"Энд $g(x) = 0$. Харин хуваарь нь ${den}$.", f"There $g(x) = 0$, but the denominator is ${den}$.")), (xs(*v[:2]), "missing-one"), (xs(*v[1:]), "missing-one")],
             (f"Хуваарь $g(x) = {k}$ үед тэг болно. $y = {k}$ хэвтээ шулуун графикийг {xs(*v)} үед огтолно.", f"The denominator is zero when $g(x) = {k}$. The horizontal line $y = {k}$ meets the graph at {xs(*v)}."),
             ("$g(x)$ ямар утгатай үед хуваарь тэг болох вэ?", "Which value of $g(x)$ makes the denominator zero?"), [f"Eq({S(ip(p, q))}, {k})" for q in v], fig=gr(p))


@A.kind("reverse", 2, [(0, 3, 2, [-4, -3, 0, 2, 5]), (1, 4, -1, [-3, -1, 2, 4, 5]), (2, 2, 3, [-2, -1, 0, 3, 6])])
def _(m, a, b, X):
    f = ("f(x) = \\frac{\\sqrt{x + a}}{x - b}", "f(x) = \\frac{\\sqrt{a - x}}{x - b}", "f(x) = \\frac{1}{(x - b)\\sqrt{x + a}}")[m]
    can = lambda x, u, v: (x + u >= 0, u - x >= 0, x + u > 0)[m] and x != v
    ok = [can(x, a, b) for x in X]
    fits = [(u, v) for u in range(-9, 10) for v in range(-9, 10) if [can(x, u, v) for x in X] == ok]
    assert fits == [(a, b)], fits
    T = [table(["$x$", *(f"${x}$" for x in X)], [[("$f(x)$ утгатай юу?", "Is there a value?")[k], *(("тийм", "yes")[k] if o else ("үгүй", "no")[k] for o in ok)]]).replace("$f(x)$ утгатай", "Утгатай") for k in (0, 1)]
    edge = [("$x = -4$ үед язгуур доторх илэрхийлэл сөрөг, $x = -3$ үед сөрөг биш: $a = 3$.", "At $x = -4$ the number under the root is negative, at $x = -3$ it is not: $a = 3$."),
            ("$x = 5$ үед язгуур доторх илэрхийлэл сөрөг, $x = 4$ үед сөрөг биш: $a = 4$.", "At $x = 5$ the number under the root is negative, at $x = 4$ it is not: $a = 4$."),
            ("Язгуур хуваарьт байгаа тул $x + a > 0$ байх ёстой. $x = -2$ тохирохгүй, $x = -1$ тохирно: $a = 2$.", "The root is in the denominator, so $x + a > 0$ is needed. $x = -2$ fails and $x = -1$ works: $a = 2$.")][m]
    return P(f"${f}$ функцийн $a$, $b$ нь бүхэл тоо. $f(x)$ ямар $x$-д утгатайг хүснэгтээс хараад $(a,\\ b)$ хосыг олоорой.{T[0]}", f"In ${f}$ the numbers $a$ and $b$ are integers. The table shows for which $x$ there is a value $f(x)$. Find the pair $(a,\\ b)$.{T[1]}",
             p_(a, b), wr([(p_(b, a), ("Хоёр тооны үүргийг сольжээ. $a$ язгуурт, $b$ хуваарьт байна.", "The two roles are swapped. $a$ is under the root and $b$ is in the denominator.")), (p_(a, -b), (f"$b = {-b}$ бол хуваарь $x = {-b}$ үед тэг болно.", f"With $b = {-b}$ the denominator is zero at $x = {-b}$.")), (p_(a + 1, b), (f"$a = {a+1}$ бол хүснэгтийн «үгүй» гэсэн захын $x$ дээр ч утгатай болно.", f"With $a = {a+1}$ there would also be a value at the end of the table that says “no”."))]),
             (f"{edge[0]} Нөгөө «үгүй» нь $x = {b}$ дээр байгаа тул $b = {b}$.", f"{edge[1]} The other “no” is at $x = {b}$, so $b = {b}$."),
             ("«Үгүй» гарах хоёр шалтгаан бий: язгуур, эсвэл хуваарь.", "A “no” has two possible reasons: the root or the denominator."), [f"Eq({len(fits)}, 1)", [f"{X[0]}+{a} < 0", f"{a}-{X[4]} < 0", f"Eq({X[0]}+{a}, 0)"][m], [f"{X[1]}+{a} >= 0", f"{a}-{X[3]} >= 0", f"{X[1]}+{a} > 0"][m]])


@A.kind("modelling", 2, [(25, 15, 24), (50, 14, 40), (65, 25, 56)])
def _(L, h1, h2):
    r = lambda h: int((L * L - h * h) ** .5 + .5)
    a, b = r(h2), r(h1)
    assert a * a + h2 * h2 == L * L == b * b + h1 * h1
    return P(f"Цаасан шувууны ${L}$ м утас шулуун сунажээ. Утсыг барьсан гараас шувуу хүртэлх хэвтээ зай $x$ м бол шувуу гараас $h(x) = \\sqrt{{{L*L} - x^2}}$ м өндөрт байна. Энэ өндөр ${h1}$ м-ээс багагүй, ${h2}$ м-ээс ихгүй байх бүх $x$-ийг давхар тэнцэтгэл бишээр бичээрэй.",
             f"A kite is on a straight, tight string ${L}$ m long. When the horizontal distance from the hand to the kite is $x$ m, the kite is $h(x) = \\sqrt{{{L*L} - x^2}}$ m above the hand. Write as a double inequality every $x$ for which this height is at least ${h1}$ m and at most ${h2}$ m.",
             I(a, b), wr([(I(h1, h2), ("Эдгээр нь өндөр. $x$ бол хэвтээ зай.", "Those are the heights. $x$ is the horizontal distance.")), (I(0, L), ("Энд өндрийн хоёр нөхцөлийн алийг нь ч хэрэглээгүй байна.", "Neither condition on the height was used here.")), (I(a, L), (f"Өндөр ${h1}$ м-ээс багагүй гэсэн нөхцөлийг орхижээ.", f"The condition “at least ${h1}$ m” was left out.")), (I(0, b), (f"Өндөр ${h2}$ м-ээс ихгүй гэсэн нөхцөлийг орхижээ.", f"The condition “at most ${h2}$ m” was left out."))]),
             (f"$x$ өсөхөд $h$ буурна. $h = {h2}$ бол $x = \\sqrt{{{L*L} - {h2*h2}}} = {a}$. $h = {h1}$ бол $x = \\sqrt{{{L*L} - {h1*h1}}} = {b}$. Иймд {I(a, b)}.", f"As $x$ grows, $h$ falls. At $h = {h2}$, $x = \\sqrt{{{L*L} - {h2*h2}}} = {a}$. At $h = {h1}$, $x = \\sqrt{{{L*L} - {h1*h1}}} = {b}$. So {I(a, b)}."),
             ("Хамгийн их өндөр $x$-ийн хамгийн бага утгад харгалзана.", "The greatest height belongs to the least $x$."), [f"Eq(sqrt({L}**2-{a}**2), {h2})", f"Eq(sqrt({L}**2-{b}**2), {h1})", f"{a} < {b}"])


@A.kind("figure", 2, [([(-4, -1), (-1, 4), (2, 0), (5, 3)],), ([(-5, 2), (-2, 4), (1, 1), (4, 3)],), ([(-4, 1), (-1, -5), (3, 5), (5, 2)],)])
def _(p):
    lo, hi = ends(p)
    a = max(lo, 0)
    assert a in (0, 1)
    rt = "2" if hi == 4 else f"\\sqrt{{{hi}}}"
    J = lambda u, v: f"${u} \\le y \\le {v}$"
    why = (("$f(x)$-ийн утгууд", "The values of $f(x)$") if a else ("Язгуурт зөвхөн $f(x) \\ge 0$ утгууд орно. Графикаас тэдгээр нь", "Only the values $f(x) \\ge 0$ can go under the root. On the graph they"))
    w = [(J(lo, hi), ("Энэ нь $f$-ийн утгын муж. Язгуур аваагүй байна.", "That is the range of $f$. The root was not taken.")), (J("-" + rt, rt), ("Квадрат язгуур хэзээ ч сөрөг утга өгөхгүй.", "A square root never gives a negative value."))]
    w.append((J(0, rt), ("$f$-ийн хамгийн бага утга тэг биш.", "The least value of $f$ is not zero.")) if a else (J(0, hi), ("Хамгийн их утгаас язгуур аваагүй байна.", "The root of the greatest value was not taken.")))
    return P("Зурагт $y = f(x)$ функцийн график бүхэлдээ өгөгдөв. $g(x) = \\sqrt{f(x)}$ функцийн утгын мужийг $y$-ийн давхар тэнцэтгэл бишээр бичээрэй.", "The figure shows the whole graph of $y = f(x)$. Write the range of $g(x) = \\sqrt{f(x)}$ as a double inequality in $y$.",
             J(a, rt), wr(w), (f"{why[0]} {W(a, 'abl')} ${hi}$ хүртэл байна. Язгуур авахад дараалал хадгалагдана: {J(a, rt)}.", f"{why[1]} run from ${a}$ to ${hi}$. Taking roots keeps the order: {J(a, rt)}."),
             ("$f(x)$-ийн ямар утгуудаас квадрат язгуур авч болох вэ?", "Which values of $f(x)$ have a square root?"), [f"Eq(Max({lo}, 0), {a})", f"Eq(sqrt({hi})**2, {hi})", f"Eq(sqrt({a}), {a})"], fig=gr(p))


@A.kind("figure", 2, [([(-5, 1), (-1, 4), (3, 2)], [(-2, -3), (1, 0), (5, -4)]), ([(-2, 3), (2, -2), (5, 1)], [(-5, -1), (-1, 3), (4, -2)]), ([(-3, 5), (1, 1), (5, 3)], [(-4, 1), (0, -3), (4, 1)])])
def _(p, q):
    lo, hi = max(p[0][0], q[0][0]), min(p[-1][0], q[-1][0])
    allx = list(range(lo, hi + 1))
    bad = [x for x in allx if ip(q, x) == 0]
    v = [x for x in allx if x not in bad]
    assert bad and all(z.q == 1 for z in sol(q, 0))
    w = [(ns(allx), ("$g(x) = 0$ үед хуваах боломжгүй.", "Where $g(x) = 0$ the division is impossible.")),
         (ns(x for x in range(q[0][0], q[-1][0] + 1) if ip(q, x) != 0), ("$f$ энэ бүх $x$-д утгатай юу? $f$-ийн график хаанаас хаа хүртэл байгааг хараарай.", "Does $f$ have a value at all of these? Look where its graph starts and ends.")),
         (ns(x for x in range(p[0][0], p[-1][0] + 1) if x not in bad), ("$g$ энэ бүх $x$-д утгатай юу? $g$-ийн график хаанаас хаа хүртэл байгааг хараарай.", "Does $g$ have a value at all of these? Look where its graph starts and ends."))]
    B_ = ns(bad)
    return P("Зурагт $f$ ба $g$ функцийн график бүхэлдээ өгөгдөв. $h(x) = \\frac{f(x)}{g(x)}$ функцийн тодорхойлогдох мужид орох бүх бүхэл тоог бичээрэй.", "The figure shows the whole graphs of $f$ and $g$. Write every integer in the domain of $h(x) = \\frac{f(x)}{g(x)}$.",
             ns(v), wr(w),
             (f"Хоёр график хоёулаа {I(lo, hi)} үед байна. $g(x) = 0$ байх $x$ хасагдана: {B_}. Үлдэх бүхэл тоо: {ns(v)}.", f"Both graphs exist for {I(lo, hi)}. The $x$ with $g(x) = 0$ must go: {B_}. The integers left are {ns(v)}."),
             ("Хоёр функц хоёулаа утгатай байх ёстой. Дараа нь хуваарийг шалгаарай.", "Both functions must have a value. Then check the denominator."), [f"Eq({S(ip(q, b))}, 0)" for b in bad] + [f"Ne({S(ip(q, b))}, 0)" for b in v], fig=gr(p, q, pair=True, points=[(*p[1], "f"), (*(q[1] if q[1][1] else q[2]), "g")]))


@A.kind("reverse", 3, [(5, 4), (-3, 10), (4, 2)])
def _(p, L):
    r = L // 2
    k = p * p - r * r
    K = lambda v: f"$k = {v}$"
    q = qd(1, -2 * p, 0)
    return P(f"$f(x) = \\sqrt{{{q} + k}}$ функц зөвхөн нэг завсарт тодорхойлогдохгүй, тэр завсрын урт ${L}$ нэгж. $k$-г олоорой.", f"The function $f(x) = \\sqrt{{{q} + k}}$ is undefined on just one interval, and that interval is ${L}$ units long. Find $k$.",
             K(k), wr([(K(p * p - L * L), (f"Шийд бүр тэгш хэмийн тэнхлэгээс ${r}$ нэгж зайтай, ${L}$ биш.", f"Each root is ${r}$ {'unit' if r == 1 else 'units'} from the axis of symmetry, not ${L}$.")), (K(p * p + r * r), ("Ийм үед язгуур доторх илэрхийлэл хэзээ ч сөрөг болохгүй.", "With this $k$ the expression under the root is never negative.")), (K(-r * r), ("Бүтэн квадрат ялгахдаа нэмсэн тоог мартжээ.", "The number added to complete the square was forgotten.")), (K(p * p), ("Энэ үед тодорхойлогдохгүй завсар байхгүй.", "Then no interval is left out."))]),
             (f"Тэр завсар ${q} + k = 0$ тэгшитгэлийн хоёр шийдийн хооронд байна. Тэгш хэмийн тэнхлэг $x = {p}$ тул шийдүүд нь ${p - r}$ ба ${p + r}$. Тэдгээрийн үржвэр $k = {k}$.", f"The interval lies between the two roots of ${q} + k = 0$. The axis of symmetry is $x = {p}$, so the roots are ${p - r}$ and ${p + r}$. Their product is $k = {k}$."),
             ("Тэр завсрын голд параболын тэгш хэмийн тэнхлэг байна.", "The axis of symmetry of the parabola passes through the middle of the interval."), [f"Eq(({p-r})*({p+r}), {k})", f"Eq(({p-r})+({p+r}), {2*p})", f"Eq({p+r}-({p-r}), {L})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("График юу хэлж байна вэ", "What the graph tells"),
         ("Өсөх, буурах завсрыг $x$-ээр, хамгийн их ба бага утгыг $y$-ээр хэлнэ.", "Rising and falling are named with $x$, greatest and least values with $y$."),
         ("Өсөх, буурах завсар, локал максимум ба минимум, өөрчлөлтийн дундаж хурдыг графикаас унших.", "Read increase, decrease, local extrema and average rates of change from a graph."),
         ("$x = a$-аас $x = b$ хүртэлх өөрчлөлтийн дундаж хурд: $\\frac{f(b) - f(a)}{b - a}$.", "Average rate of change from $x = a$ to $x = b$: $\\frac{f(b) - f(a)}{b - a}$."))


@B.kind("figure", 1, [([(-5, -2), (-2, 4), (1, -3), (5, 1)],), ([(-5, 4), (-3, -1), (0, 5), (3, 2), (5, 4)],), ([(-5, 0), (-1, -4), (0, 1), (2, -5), (5, 3)],)])
def _(p):
    up = [(a[0], b[0]) for a, b in zip(p, p[1:]) if b[1] > a[1]]
    v = sum(b - a for a, b in up)
    assert v == sum(bool(ip(p, k + 1) > ip(p, k)) for k in range(-5, 5))
    j = " ба ".join(I(a, b) for a, b in up), " and ".join(I(a, b) for a, b in up)
    return P("Зурагт $y = f(x)$ функцийн график өгөгдөв. $-5$-аас $4$ хүртэлх бүхэл $k$ тоонуудын хэд нь $f(k) < f(k + 1)$ нөхцөлийг хангах вэ?", "The figure shows the graph of $y = f(x)$. For how many integers $k$ from $-5$ to $4$ is $f(k) < f(k + 1)$?",
             n(v), wr([(n(len(up)), ("Энэ нь өсөх завсрын тоо. Тэр завсрууд доторх алхмыг тоолоорой.", "That is the number of rising intervals. Count the steps inside them.")), (n(10 - v), ("Энэ нь $f(k) > f(k + 1)$ байх $k$-ийн тоо.", "That counts the $k$ with $f(k) > f(k + 1)$.")), (n(v + len(up)), ("Өсөх завсар бүрийн баруун захын $k$-г бас тоолжээ. Тэр захаас цааш график өсөхгүй.", "The right end of each rising interval was counted too. The graph does not rise beyond it.")), (n(10), ("Бүх $k$-г тоолжээ.", "That counts every $k$."))]),
             (f"$f(k) < f(k + 1)$ гэдэг нь график $k$-аас $k + 1$ хүртэл өгсөнө гэсэн үг. График {j[0]} үед өсөх тул ийм алхам ${v}$ байна.", f"$f(k) < f(k + 1)$ means that the graph climbs from $k$ to $k + 1$. It rises for {j[1]}, which makes ${v}$ such steps."),
             ("График хаана өгсөж байгааг олоод нэгж урттай алхмуудыг тоолоорой.", "Find where the graph climbs and count steps of length one."), [f"Eq({' + '.join(f'({b}-({a}))' for a, b in up)}, {v})"], fig=gr(p))


@B.kind("find-the-mistake", 2, [([(-5, -3), (-3, 1), (-1, -2), (2, 5), (4, 2), (5, 4)],), ([(-5, 3), (-4, 2), (-1, 5), (1, -3), (3, 0), (5, -4)],), ([(-5, 0), (-3, 5), (-1, 1), (1, 4), (3, -4), (4, -1), (5, -3)],)])
def _(p):
    mx = [b for a, b, c in zip(p, p[1:], p[2:]) if b[1] > a[1] and b[1] > c[1]]
    mn = [b for a, b, c in zip(p, p[1:], p[2:]) if b[1] < a[1] and b[1] < c[1]]
    good = [(m, M) for m in mn for M in mx if m[1] > M[1]]
    assert len(good) == 1
    (m, M), = good
    o = next(q for q in mn if q != m)
    return P("Номин «локал минимум үргэлж локал максимумаас бага» гэв. Зурагт өгөгдсөн графикт энэ нь буруу: нэг локал минимум өөр нэг локал максимумаас их байна. Тэр локал минимумын цэгийн координатыг бичээрэй. Графикийн хоёр төгсгөлийн цэгийг тооцохгүй.",
             "Nomin says “a local minimum is always less than a local maximum”. The graph in the figure shows that this is wrong: one local minimum is greater than some local maximum. Write the coordinates of that local minimum point. The two end points of the graph do not count.",
             p_(*m), [(p_(*o), "arith", ("Энэ локал минимум бүх локал максимумаас бага.", "This local minimum is lower than every local maximum.")), (p_(*M), "arith", ("Энэ бол локал максимум. Түүнээс их локал минимумыг асуусан.", "That is the local maximum. The question asks for the local minimum above it.")), (p_(m[1], m[0]), "swap")],
             (f"{p_(*m)} цэг дээр график буурахаа болиод өснө: локал минимум ${m[1]}$. {p_(*M)} цэг дээр локал максимум ${M[1]}$ байна. ${m[1]} > {M[1]}$.", f"At {p_(*m)} the graph stops falling and starts to rise: a local minimum, ${m[1]}$. At {p_(*M)} there is a local maximum, ${M[1]}$. And ${m[1]} > {M[1]}$."),
             ("Бүх локал минимум ба бүх локал максимумын утгыг жагсааж бичээрэй.", "List the values of all the local minima and all the local maxima."), [f"{m[1]} > {M[1]}", *(f"{o[1]} < {q[1]}" for q in mx)], fig=gr(p))


@B.kind("modelling", 2, [([(0, 1), (3, 4), (6, 0), (8, -3), (10, -1)], 1), ([(0, -1), (2, -4), (7, 0), (9, 3), (10, 2)], 0), ([(0, 2), (2, 1), (4, 3), (8, 0), (9, -3), (10, -3)], 1)])
def _(p, big):
    t, = sol(p, 0)
    lo, hi = min(p, key=lambda q: q[1]), max(p, key=lambda q: q[1])
    assert all((ip(p, Q(k, 4)) > 0) == ((Q(k, 4) < t) == bool(big)) for k in range(41) if Q(k, 4) != t)
    M = lambda v: (f"${rat(v)}$ минут", f"${rat(v)}$ minutes")
    w = ("хамгийн их", "greatest") if big else ("хамгийн бага", "least")
    s1, s2 = (">", "<") if big else ("<", ">")
    u, d = ("нэмэгдэнэ", "rises"), ("багасна", "falls")
    a, b = (u, d) if big else (d, u)
    return P(f"Танк руу ус орж бас гарна. Зурагт $t$ нь минутаар хэмжсэн хугацаа, $r$ нь танк дахь ус хэр хурдан өөрчлөгдөж байгааг харуулна: $r > 0$ үед ус нэмэгдэж, $r < 0$ үед багасна. Эхний $10$ минутад танк хоосроогүй, халиагүй. Энэ хугацаанд эхэлснээс хойш хэдэн минутын дараа танк дахь ус {w[0]} байсан бэ?",
             f"Water flows into a tank and out of it. In the figure $t$ is the time in minutes and $r$ is how fast the amount of water in the tank changes: water is gained while $r > 0$ and lost while $r < 0$. In the first $10$ minutes the tank was never empty and never overflowed. In that time, how many minutes after the start was the amount of water {w[1]}?",
             M(t), wr([(M(hi[0]), ("Энд $r$ хамгийн их, өөрөөр хэлбэл ус хамгийн хурдан нэмэгдэж байна. Усны хэмжээ бол өөр зүйл.", "There $r$ is greatest: the water is gained fastest. The amount of water is something else.")), (M(lo[0]), ("Энд $r$ хамгийн бага, өөрөөр хэлбэл ус хамгийн хурдан багасаж байна. Усны хэмжээ бол өөр зүйл.", "There $r$ is least: the water is lost fastest. The amount of water is something else.")), (M(10), (f"Төгсгөлд ус {'багасаж' if big else 'нэмэгдэж'} байгаа тул өмнөх мөчийг хараарай.", f"At the end the water is {'falling' if big else 'rising'}, so look earlier."))]),
             (f"$t < {t}$ үед $r {s1} 0$ тул ус {a[0]}. $t > {t}$ үед $r {s2} 0$ тул ус {b[0]}. Иймд $t = {t}$ үед ус {w[0]}.", f"For $t < {t}$, $r {s1} 0$ and the water {a[1]}. For $t > {t}$, $r {s2} 0$ and it {b[1]}. So the amount is {w[1]} at $t = {t}$."),
             ("$r$ эерэг байх хугацаанд ус нэмэгдсээр байна. $r$-ийн тэмдэг хаана солигдох вэ?", "The water keeps growing as long as $r$ is positive. Where does the sign of $r$ change?"), [f"Eq({S(ip(p, t))}, 0)", f"{S(ip(p, t - 1))} {s1} 0", f"{S(ip(p, t + 1))} {s2} 0"],
             fig=tuple(gr(p, x=(0, 10), y=(-5, 5), xLabel="t", yLabel=l) for l in ("r (л/мин)", "r (L/min)")))


@B.kind("figure", 3, [([(-4, -2), (-2, -4), (1, -3), (4, 2), (5, 4)], 0, Q(1, 2)), ([(-5, 4), (-3, 5), (0, 2), (2, -3), (5, -4)], 0, Q(-1)), ([(-5, 3), (-3, 1), (-1, -3), (2, -1), (4, 1), (5, 3)], 1, Q(0))])
def _(p, i, m):
    s = p[i]
    line = lambda x: s[1] + m * (x - s[0])
    hits = set()
    for (a, b), (c, d) in zip(p, p[1:]):
        k = Q(d - b, c - a)
        if k != m:
            x = a + (line(a) - b) / (k - m)
            if a <= x <= c and x > s[0]:
                hits.add(x)
    assert len(hits) == 1, hits
    b, = hits
    yb = ip(p, b)
    B_ = lambda v: f"$b = {rat(v)}$"
    rate = lambda q: rat(Q(ip(p, q) - s[1]) / (q - s[0]))
    near = [q[0] for q in reversed(p) if q[0] > s[0] and q[0] != b]
    frac = f"\\frac{{{rat(yb)} - {neg(s[1])}}}{{{rat(b)} - ({s[0]})}} = {rat(m)}"
    return P(f"Зурагт $y = f(x)$ функцийн график бүхэлдээ өгөгдөв. $x = {s[0]}${e_(s[0], 'abl')} $x = b$ хүртэлх өөрчлөлтийн дундаж хурд ${rat(m)}$ ба $b > {s[0]}$. $b$-г олоорой.", f"The figure shows the whole graph of $y = f(x)$. The average rate of change from $x = {s[0]}$ to $x = b$ is ${rat(m)}$, and $b > {s[0]}$. Find $b$.",
             B_(b), [(B_(q), "arith", (f"$x = {q}$ хүртэлх дундаж хурд ${rate(q)}$.", f"Up to $x = {q}$ the average rate is ${rate(q)}$.")) for q in near[:3]],
             (f"{p_(*s)} цэгээс ${rat(m)}$ налалттай шулуун татахад график түүнтэй {p_(b, yb)} цэгт дахин огтлолцоно: ${frac}$. Иймд $b = {rat(b)}$.", f"Draw the line of slope ${rat(m)}$ from {p_(*s)}. It meets the graph again at {p_(b, yb)}: ${frac}$. So $b = {rat(b)}$."),
             ("Дундаж хурд бол графикийн хоёр цэгийг холбосон шулууны налалт.", "An average rate is the slope of the line through two points of the graph."), [f"Eq(({S(yb)}-({s[1]}))/({S(b)}-({s[0]})), {S(m)})"], fig=gr(p, points=[s]))


@B.kind("reverse", 2, [(-1, 4, 0), (2, 6, 0), (-5, 1, 1)])
def _(a, b, m):
    ab = lambda q: f"|x {sg(-q)}|"
    f = f"f(x) = {ab(a)} {'-' if m else '+'} {ab(b)}"
    c = b - a
    J = lambda u, v: I(u, v, s=LT)
    if m:
        st = (f"${f}$ функц зөвхөн нэг завсарт өснө, бусад газар тогтмол байна. Өсөх завсрыг $p < x < q$ хэлбэрээр, $p$, $q$-ийн оронд тоо бичиж хариулаарай.", f"The function ${f}$ increases on one interval only and is constant elsewhere. Write that interval in the form $p < x < q$, with numbers for $p$ and $q$.")
        why = (f"$x < {a}$ үед $f(x) = {-c}$, $x > {b}$ үед $f(x) = {c}$. Хооронд нь $f(x) = {lin(2, -a - b)}$, энэ нь өснө. Иймд {J(a, b)}.", f"For $x < {a}$, $f(x) = {-c}$, and for $x > {b}$, $f(x) = {c}$. In between $f(x) = {lin(2, -a - b)}$, which increases. So {J(a, b)}.")
        ck = [f"Eq(Abs({S(t)}-({a}))-Abs({S(t)}-({b})), {S(2*t-a-b)})" for t in (Q(a) + 1, Q(a + b, 2))] + [f"Eq(Abs({b+3}-({a}))-Abs({b+3}-({b})), {c})"]
    else:
        st = (f"${f}$ функц зөвхөн нэг завсарт тогтмол, бусад газар өсөх эсвэл буурна. Тогтмол байх завсрыг $p < x < q$ хэлбэрээр, $p$, $q$-ийн оронд тоо бичиж хариулаарай.", f"The function ${f}$ is constant on one interval only, and elsewhere it increases or decreases. Write that interval in the form $p < x < q$, with numbers for $p$ and $q$.")
        why = (f"$x$ нь ${a}$ ба ${b}$ хоёрын хооронд байхад тэр хоёр хүртэлх зайн нийлбэр үргэлж ${c}$. Гадна талд нийлбэр өөрчлөгдөнө. Иймд {J(a, b)}.", f"While $x$ is between ${a}$ and ${b}$, its distances to these two numbers always add up to ${c}$. Outside, the sum changes. So {J(a, b)}.")
        ck = [f"Eq(Abs({S(t)}-({a}))+Abs({S(t)}-({b})), {c})" for t in (Q(a), Q(a) + 1, Q(b))] + [f"Abs({b+1}-({a}))+Abs({b+1}-({b})) > {c}"]
    return P(*st, J(a, b), [(J(-b, -a), "sign", ("Абсолют утга доторх илэрхийлэл хаана тэг болохыг дахин шалгаарай.", "Check again where the expression in each absolute value is zero.")), (J(*sorted((a, -b))), "sign", ("Нэг абсолют утгын тэгийг буруу олжээ.", "The zero of one absolute value is wrong.")), (J(*sorted((-a, b))), "sign", ("Нэг абсолют утгын тэгийг буруу олжээ.", "The zero of one absolute value is wrong."))],
             why, ("$|x - a|$ бол $x$-ээс $a$ хүртэлх зай. $x$ хоёр тооны хооронд байвал юу болох вэ?", "$|x - a|$ is the distance from $x$ to $a$. What happens while $x$ is between the two numbers?"), ck)


@B.kind("multi-step", 2, [(1, [3, None, None, 7]), (-1, [9, None, None, 4]), (1, [2, None, 5, None, 10])])
def _(d, v):
    m = 1 if d < 0 else 0 if len(v) == 4 else 2
    lo, hi = min(v[0], v[-1]), max(v[0], v[-1])
    holes = [i for i, t in enumerate(v) if t is None]

    def count(test, vals):
        c = 0
        for pick in itertools.product(vals, repeat=len(holes)):
            w = list(v)
            for i, t in zip(holes, pick):
                w[i] = t
            c += all(test(a, b) for a, b in zip(w, w[1:]))
        return c
    r = count(lambda a, b: (b - a) * d > 0, range(lo, hi + 1))
    weak = count(lambda a, b: (b - a) * d >= 0, range(lo, hi + 1))
    between = hi - lo - 1
    T = table(["$x$", *(f"${i+1}$" for i in range(len(v)))], [["$f(x)$", *("?" if t is None else f"${t}$" for t in v)]])
    w = ("Өсдөг", "increasing") if d > 0 else ("Буурдаг", "decreasing")
    L = [("$f(2) < f(3)$ бөгөөд хоёулаа $4$, $5$, $6$-гийн дотор байна", "$f(2) < f(3)$, and both are among $4$, $5$, $6$"), ("$f(2) > f(3)$ бөгөөд хоёулаа $8$, $7$, $6$, $5$-ын дотор байна", "$f(2) > f(3)$, and both are among $8$, $7$, $6$, $5$"), ("$f(2)$ нь $3$ эсвэл $4$, $f(4)$ нь $6$, $7$, $8$, $9$-ийн нэг байна", "$f(2)$ is $3$ or $4$, and $f(4)$ is one of $6$, $7$, $8$, $9$")][m]
    big = between * (between - 1) if m < 2 else 2 + 4
    return P(f"{w[0]} $f$ функцийн хүснэгт дэх бүх утга бүхэл тоо. Дутуу хоёр утгыг хэдэн янзаар нөхөж болох вэ?{T}", f"The function $f$ is {w[1]}, and all its values in the table are integers. In how many ways can the two missing values be filled in?{T}",
             n(r), wr([(n(weak), (f"Хөрш хоёр утгыг тэнцүү байж болно гэж үзжээ. {w[0]} функцийн утга давтагдахгүй.", f"Neighbouring values were allowed to be equal. A function that is {w[1]} never repeats a value.")), (n(big), ("Хоёр утгыг хоёр дарааллаар нь тоолжээ. Нэг дараалал л тохирно.", "The two values were put in both orders. Only one order fits.") if m < 2 else ("Хоёр утгын боломжийн тоог нэмжээ. Нэг утгын боломж бүрд нөгөөгийн бүх боломж тохирох тул үржүүлнэ.", "The numbers of possibilities were added. They must be multiplied, since each value of one goes with every value of the other.")), (n(between), ("Энэ нь хоёр захын утгын хооронд байгаа бүхэл тоонуудын тоо.", "That is only how many integers lie between the two end values."))] + [(n(between ** 2), ("Хоёр утгыг бие биеэс нь хамааралгүй авчээ. Тэдний дараалал бас чухал.", "The two values were taken independently. Their order matters too."))] * (m < 2)),
             (f"{L[0]}. Нийт ${r}$ янз.", f"{L[1]}. That gives ${r}$ ways."),
             ("Мэдэгдэж байгаа утгуудын хооронд ямар бүхэл тоо байгааг бичээрэй.", "Write down the integers that lie between the known values."), [f"Eq({['binomial(3,2)', 'binomial(4,2)', '2*4'][m]}, {r})"])


@B.kind("compare", 2, [([(-5, 1), (-2, 5), (1, 0), (5, 3)], [(-5, 3), (-2, 4), (1, -4), (5, 1)]), ([(-4, 0), (-1, 3), (2, 5), (5, 0)], [(-4, -5), (-1, 1), (2, 1), (5, 2)]), ([(-5, -1), (-3, 1), (0, 2), (4, 5)], [(-5, 0), (-3, -4), (0, 1), (4, 3)])])
def _(p, q):
    d = {x: ip(p, x) - ip(q, x) for x, _ in p}
    b = max(d, key=d.get)
    assert sorted(d.values())[-2] < d[b]
    X = lambda v: f"$x = {rat(v)}$"
    oth = sorted((x for x in d if x != b), key=lambda x: -ip(p, x))
    return P("Зурагт $f$ ба $g$ функцийн график бүхэлдээ өгөгдөв. $f(x) - g(x)$ ялгавар ямар $x$-д хамгийн их вэ?", "The figure shows the whole graphs of $f$ and $g$. At which $x$ is the difference $f(x) - g(x)$ greatest?",
             X(b), [(X(x), "arith", (f"$x = {x}$ үед ялгавар ${rat(d[x])}$. Үүнээс их ялгавар бий.", f"At $x = {x}$ the difference is ${rat(d[x])}$. There is a greater one.")) for x in oth],
             (f"$x = {b}$ үед $f({b}) - g({b}) = {rat(ip(p, b))} - {neg(ip(q, b))} = {rat(d[b])}$. Хугарах цэгүүдийн хооронд хоёр график хоёулаа шулуун тул ялгавар хугарах цэг эсвэл төгсгөлд хамгийн их болно. Бусад нь үүнээс бага.", f"At $x = {b}$, $f({b}) - g({b}) = {rat(ip(p, b))} - {neg(ip(q, b))} = {rat(d[b])}$. Between the corners both graphs are straight, so the difference is greatest at a corner or an end. All the others are smaller."),
             ("Хоёр графикийн хоорондох босоо зайг хугарах цэг ба төгсгөл бүр дээр тоолоорой.", "Count the vertical gap between the graphs at every corner and at both ends."), [f"{S(d[b])} > {S(d[x])}" for x in oth], fig=gr(p, q, pair=True, points=[(*(p[-1] if p[-1][1] else p[2]), "f"), (*q[-1], "g")]))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Аль функц эхэлж ажиллах вэ", "Which function works first"),
         ("Зөвхөн асуусан зүйлийг бичнэ. Цааш бодох шаардлагагүй.", "Write only what is asked for. Go no further."),
         ("Давхар функцэд юу эхэлж, юу дараа нь хийгдэхийг тогтоох.", "Decide what is done first and what next in a composition."),
         ("$(f \\circ g)(x) = f(g(x))$: $x$-д хамгийн ойр байгаа функц эхэлнэ.", "$(f \\circ g)(x) = f(g(x))$: the function next to $x$ goes first."))


@C.kind("stripped-drill", 1, [(0, "213"), (1, "312"), (2, "231")])
def _(m, ans):
    steps = [[("$3$-ыг нэмэх", "add $3$"), ("квадрат зэрэгт дэвшүүлэх", "square"), ("$2$-т хуваах", "divide by $2$")],
             [("квадрат язгуур авах", "take the square root"), ("$4$-өөр үржүүлэх", "multiply by $4$"), ("$5$-ыг хасах", "subtract $5$")],
             [("$2$-оор үржүүлэх", "multiply by $2$"), ("$1$-ийг нэмэх", "add $1$"), ("куб зэрэгт дэвшүүлэх", "cube")]][m]
    f = [{"213": "\\frac{x^2 + 3}{2}", "123": "\\frac{(x + 3)^2}{2}", "231": "\\frac{x^2}{2} + 3", "132": "\\left(\\frac{x + 3}{2}\\right)^2"},
         {"312": "4\\sqrt{x - 5}", "321": "\\sqrt{4(x - 5)}", "123": "4\\sqrt{x} - 5", "132": "4(\\sqrt{x} - 5)"},
         {"231": "2(x + 1)^3", "123": "(2x + 1)^3", "312": "2x^3 + 1", "213": "(2(x + 1))^3"}][m]
    T = [table([("Дугаар", "Number")[k], ("Үйлдэл", "Operation")[k]], [[f"${i+1}$", s[k]] for i, s in enumerate(steps)]) for k in (0, 1)]
    op = [{"1": "+3", "2": "**2", "3": "/2"}, {"1": "**Rational(1,2)", "2": "*4", "3": "-5"}, {"1": "*2", "2": "+1", "3": "**3"}][m]
    py = [{"213": "(x**2+3)/2", "123": "(x+3)**2/2", "231": "x**2/2+3", "132": "((x+3)/2)**2"},
          {"312": "4*sqrt(x-5)", "321": "sqrt(4*(x-5))", "123": "4*sqrt(x)-5", "132": "4*(sqrt(x)-5)"},
          {"231": "2*(x+1)**3", "123": "(2*x+1)**3", "312": "2*x**3+1", "213": "(2*(x+1))**3"}][m]

    def run(c):
        e = "x"
        for i in c:
            e = f"({e}){op[i]}"
        return e
    if m == 1:  # 1, 3, 2: root, subtract, times 4
        assert run("132") == "(((x)**Rational(1,2))-5)*4"
    for c in f:
        assert sp.simplify(sp.sympify(at(run(c), 9)) - sp.sympify(at(py[c], 9))) == 0, (m, c)
    s = [steps[int(c) - 1] for c in ans]
    does = lambda t: t.replace("авах", "авна").replace("хасах", "хасна").replace("хуваах", "хуваана").replace("нэмэх", "нэмнэ").replace("үүлэх", "үүлнэ")
    return P(f"$x$-ээс эхлэн хүснэгтийн гурван үйлдлийг тус бүр нэг удаа хийж $h(x) = {f[ans]}$-ийг гаргана. Үйлдлүүдийн дугаарыг хийх дарааллаар нь залгуулж, гурван оронтой тоо болгон бичээрэй.{T[0]}", f"To get $h(x) = {f[ans]}$ start from $x$ and do the three operations of the table, each once. Write their numbers in the order they are done, as one three-digit number.{T[1]}",
             f"${ans}$", [(f"${k}$", "order", (f"Энэ дарааллаар ${v}$ гарна.", f"That order gives ${v}$.")) for k, v in f.items() if k != ans],
             (f"Эхлээд {does(s[0][0])}, дараа нь {does(s[1][0])}, эцэст нь {does(s[2][0])}: ${ans}$.", f"First {s[0][1]}, then {s[1][1]}, and last {s[2][1]}: ${ans}$."),
             ("$x = 9$-ийг орлуулбал хамгийн түрүүнд ямар үйлдэл хийх вэ?", "If you put in $x = 9$, what would you do first?"), [f"Eq({at(run(ans), 9)}, {at(py[ans], 9)})"])


@C.kind("modelling", 1, [(0,), (1,), (2,)])
def _(m):
    v = "ntt"[m]
    st = [("$g(n)$ нь $n$ ширхэг барааны үнэ юаниар, $f(y)$ нь $y$ юанийг төгрөгт хөрвүүлсэн дүн. $n$ ширхэг барааны үнийг төгрөгөөр өгөх давхар функцийг $f$, $g$-ээр бичээрэй.", "$g(n)$ is the price of $n$ items in yuan, and $f(y)$ is the value of $y$ yuan in tugriks. With $f$ and $g$ write the composition that gives the price of $n$ items in tugriks."),
          ("$g(t)$ нь хөөрснөөс хойш $t$ минутын дараах агаарын бөмбөлгийн өндөр, $f(h)$ нь $h$ өндөр дэх агаарын температур. $t$ минутын дараах бөмбөлгийн орчны температурыг өгөх давхар функцийг $f$, $g$-ээр бичээрэй.", "$g(t)$ is the height of a balloon $t$ minutes after take-off, and $f(h)$ is the air temperature at height $h$. With $f$ and $g$ write the composition that gives the temperature around the balloon after $t$ minutes."),
          ("Усанд чулуу шидэхэд дугуй долгион тэлнэ. $f(r)$ нь $r$ радиустай дугуйн талбай, $g(t)$ нь $t$ секундийн дараах радиус. $t$ секундийн дараах дугуйн талбайг өгөх давхар функцийг $f$, $g$-ээр бичээрэй.", "A stone thrown into water makes a round ripple that spreads. $f(r)$ is the area of a circle of radius $r$, and $g(t)$ is the radius after $t$ seconds. With $f$ and $g$ write the composition that gives the area of the circle after $t$ seconds.")][m]
    out = [("юаниар илэрхийлсэн үнэ", "a price in yuan"), ("өндөр", "a height"), ("радиус", "a radius")][m]
    inp = [("барааны тоо", "a number of items"), ("хугацаа", "a time"), ("хугацаа", "a time")][m]
    return P(*st, f"$f(g({v}))$", [(f"$g(f({v}))$", "order", (f"$f$-ийн оролт нь {out[0]} байх ёстой, харин ${v}$ бол {inp[0]}.", f"The input of $f$ must be {out[1]}, but ${v}$ is {inp[1]}.")), (f"$f({v}) \\cdot g({v})$", "product", ("Үржвэр биш. $g$-ийн гаралт $f$-ийн оролт болно.", "It is not a product. The output of $g$ becomes the input of $f$.")), (f"$f({v})$", "one-step", (f"${v}$ бол {inp[0]}, түүнийг $f$-д шууд орлуулж болохгүй. $g$-ийн алхам дутуу байна.", f"${v}$ is {inp[1]} and cannot go straight into $f$. The step of $g$ is missing."))],
             (f"$g$-д ${v}$-ийг орлуулахад {out[0]} гарна. Тэр нь $f$-ийн оролт болно: $f(g({v}))$.", f"Put ${v}$ into $g$ and {out[1]} comes out. That is the input of $f$: $f(g({v}))$."),
             (f"${v}$-ийг хоёр функцийн алинд нь шууд орлуулж болох вэ?", f"Into which of the two functions can ${v}$ go directly?"), [f"Eq({[2, 3, 5][m]}*({[7, 4, 6][m]}), {[14, 12, 30][m]})"])


@C.kind("stripped-drill", 2, [(0,), (1,), (2,)])
def _(m):
    f, g, a, w = [("\\sqrt{x - 1}", "\\frac{1}{x + 2}", "\\frac{1}{x + 2} \\ge 1", [("\\frac{1}{x + 2} \\ge 0", "zero"), ("\\frac{1}{x + 2} > 1", "strict"), ("x \\ge 1", "x-only")]),
                  ("\\sqrt{5 - x}", "x^2 - 4x", "x^2 - 4x \\le 5", [("x^2 - 4x \\ge 5", "flip"), ("x^2 - 4x < 5", "strict"), ("x \\le 5", "x-only")]),
                  ("\\frac{1}{\\sqrt{x - 3}}", "2x^2 + 1", "2x^2 + 1 > 3", [("2x^2 + 1 \\ge 3", "strict"), ("2x^2 + 1 > 0", "zero"), ("x > 3", "x-only")])][m]
    c = ("x \\ge 1", "x \\le 5", "x > 3")[m]
    fb = {"zero": ("Язгуур доторх бүтэн илэрхийллийг авч үзээрэй.", "Look at the whole expression under the root."), "strict": WHY["strict"], "flip": WHY["flip"],
          "x-only": ("Энэ нь $f$-д $x$-ийг шууд орлуулах нөхцөл. Энд $f$-д $g(x)$ орно.", "That is the condition for putting $x$ itself into $f$. Here $g(x)$ goes into $f$.")}
    return P(f"$f(x) = {f}$, $g(x) = {g}$. $f(g(x))$ утгатай байхын тулд $g(x)$ ямар нөхцөл хангах ёстой вэ? $g(x)$-ийн оронд томьёог нь тавьж тэнцэтгэл биш бичээрэй. Бодох шаардлагагүй.", f"$f(x) = {f}$ and $g(x) = {g}$. What condition must $g(x)$ satisfy for $f(g(x))$ to exist? Put in the rule of $g(x)$ and write an inequality. Do not solve it.",
             f"${a}$", [(f"${t}$", k, fb[k]) for t, k in w],
             (f"$f$-д зөвхөн ${c}$ байх тоог орлуулж болно. Одоо оролт нь $g(x)$ тул ${a}$.", f"Only numbers with ${c}$ can go into $f$. Now the input is $g(x)$, so ${a}$."),
             ("Эхлээд $f$-д ямар тоо орлуулж болохыг бичээд, $x$-ийн оронд $g(x)$ тавиарай.", "First write which numbers can go into $f$, then put $g(x)$ in place of $x$."), [["Eq(1/(Rational(-3,2)+2), 2)", "2-1 >= 0", "1/(0+2)-1 < 0"], ["5-(3**2-4*3) >= 0", "5-(6**2-4*6) < 0"], ["2*2**2+1-3 > 0", "Eq(2*1**2+1-3, 0)"]][m])


@C.kind("reverse", 2, [([3, 1, None, 2], [5, -2, 0, 7]), ([None, 4, 1, 2], [6, 1, -3, 8]), ([2, None, 4, 3], [-1, 9, 3, 5])])
def _(g, h):
    miss = ({1, 2, 3, 4} - set(g)).pop()
    col = g.index(None) + 1
    v = h[col - 1]
    T = table(["$x$", *(f"${i}$" for i in range(1, 5))], [["$g(x)$", *("?" if t is None else f"${t}$" for t in g)], ["$f(g(x))$", *(f"${t}$" for t in h)]])
    others = [miss] + [i for i in range(1, 5) if i not in (miss, col)]
    return P(f"$x = 1$, $2$, $3$, $4$ үед $g$ функц $1$, $2$, $3$, $4$ утга бүрийг яг нэг удаа авна. Хүснэгтээс $f({miss})${e_(miss, 'acc')} олоорой.{T}", f"For $x = 1$, $2$, $3$, $4$ the function $g$ takes each of the values $1$, $2$, $3$, $4$ exactly once. Use the table to find $f({miss})$.{T}",
             n(v), [(n(h[i - 1]), "arith", (f"Энэ нь $f(g({i})) = f({g[i - 1]})$.", f"That is $f(g({i})) = f({g[i - 1]})$.")) for i in others],
             (f"$g$-ийн мөрөнд ${miss}$ дутуу тул $g({col}) = {miss}$. Иймд $f({miss}) = f(g({col})) = {v}$.", f"The value ${miss}$ is missing from the row of $g$, so $g({col}) = {miss}$. Then $f({miss}) = f(g({col})) = {v}$."),
             ("Эхлээд $g(x)$-ийн мөрийн дутуу тоог олоорой.", "First find the missing number in the row of $g(x)$."), [f"Eq(10-({'+'.join(str(t) for t in g if t)}), {miss})", f"Ne({v}, {h[miss-1]})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Давхар функц", "Compositions"),
         ("Дотоод функцийн гаралт гадаад функцийн оролт болно.", "The output of the inner function is the input of the outer one."),
         ("Давхар функцийн өсөх, буурах завсар, тодорхойлогдох муж, хамгийн их утгыг олох.", "Find where a composition increases, its domain and its greatest value."),
         ("$f \\circ g$-ийн тодорхойлогдох муж: $g(x)$ утгатай, мөн $g(x)$ нь $f$-ийн тодорхойлогдох мужид орно.", "Domain of $f \\circ g$: $g(x)$ exists and lies in the domain of $f$."))


@D.kind("figure", 2, [(-1, 3, 4, -3, 0), (-2, 3, -4, 3, 1), (-3, 1, 5, -1, 2)])
def _(a, b, u, v, m):
    g = wave(a, b, u, v)
    fall = u > v
    f = [("Бүх бодит тоон дээр тодорхойлогдсон $f$ функц буурдаг.", "The function $f$ is defined for all real numbers and is decreasing."), ("Бүх бодит тоон дээр тодорхойлогдсон $f$ функц буурдаг.", "The function $f$ is defined for all real numbers and is decreasing."), ("$f(x) = 5 - x^3$.", "Let $f(x) = 5 - x^3$.")][m]
    ask = ("өсөх", "increases") if fall else ("буурах", "decreases")
    t = [a + (b - a) * i / 20 for i in range(21)]
    ff = lambda z: 5 - z ** 3
    assert all((ff(g(s)) < ff(g(r))) == fall for s, r in zip(t, t[1:]))
    J = lambda p, q: I(p, q, s=LT)
    k = ("буурна", "decreases") if fall else ("өснө", "increases")
    pre = ("$5 - x^3$ буурдаг функц. ", "$5 - x^3$ is a decreasing function. ") if m == 2 else ("", "")
    fb = ("Энэ хэсэгт $g$ эсрэг чиглэлд өөрчлөгдөж байна.", "Here $g$ runs the other way.")
    return P(f"{f[0]} Зурагт $y = g(x)$ функцийн график өгөгдөв. $y = f(g(x))$ функцийн {ask[0]} завсрыг $x$-ийн давхар тэнцэтгэл бишээр бичээрэй. Захын хоёр цэгийг оруулахгүй.", f"{f[1]} The figure shows the graph of $y = g(x)$. Write the interval on which $y = f(g(x))$ {ask[1]} as a double inequality in $x$. Leave out the two end points.",
             J(a, b), [(J(min(u, v), max(u, v)), "read-y"), (J(-6, a), "direction", fb), (J(b, 6), "direction", fb)],
             (f"{pre[0]}$f$ буурдаг тул $g$ {'буурах' if fall else 'өсөх'} үед $f(g(x))$ {'өснө' if fall else 'буурна'}. График дээр {J(a, b)} завсарт $g$ {k[0]}.", f"{pre[1]}Since $f$ is decreasing, $f(g(x))$ {'increases' if fall else 'decreases'} where $g$ {k[1]}. On the graph $g$ {k[1]} for {J(a, b)}."),
             (f"$x$ өсөхөд $g(x)$ багасвал $f(g(x))$ яах вэ? Ихэсвэл яах вэ?", "As $x$ grows, what happens to $f(g(x))$ if $g(x)$ gets smaller? If it gets greater?"), [f"5-({v})**3 {'>' if fall else '<'} 5-({u})**3", f"{a} < {b}"], fig=plane(paths=curve(g, (-6, 6), (-6, 6)), points=[(a, u), (b, v)]))


@D.kind("reverse", 2, [(0, 12, 3, 3), (0, 10, -2, 2), (1, 0, 3, 5)])
def _(m, c, p, M):
    K = lambda v: f"$k = {v}$"
    if not m:
        r = c // M
        k = r * r + p * p
        f = f"f(x) = \\frac{{{c}}}{{\\sqrt{{{qd(1, -2*p, 0)} + k}}}}"
        w = [(K(r * r), ("Бүтэн квадрат ялгахад хасагдсан тоог мартжээ.", "The number taken away when completing the square was forgotten.")), (K(r + p * p), ("Язгуурыг арилгахдаа тоог квадрат зэрэгт дэвшүүлээгүй байна.", "The number was not squared when the root was removed.")), (K(r * r - p * p), ("Нэг тэмдгийг алджээ.", "A sign was lost."))]
        why = (f"Язгуур доторх илэрхийлэл $(x {sg(-p)})^2 + k - {p*p}$, түүний хамгийн бага утга $k - {p*p}$. Хуваарь хамгийн бага үед бутархай хамгийн их: $\\frac{{{c}}}{{\\sqrt{{k - {p*p}}}}} = {M}$. Эндээс $\\sqrt{{k - {p*p}}} = {r}$, $k = {k}$.", f"Under the root we have $(x {sg(-p)})^2 + k - {p*p}$, whose least value is $k - {p*p}$. The fraction is greatest when its denominator is least: $\\frac{{{c}}}{{\\sqrt{{k - {p*p}}}}} = {M}$. So $\\sqrt{{k - {p*p}}} = {r}$ and $k = {k}$.")
        ck = [f"Eq({c}/sqrt(({p})**2-2*({p})*({p})+{k}), {M})", f"Eq(expand((x-({p}))**2+{k}-{p*p}), x**2-2*({p})*x+{k})"]
    else:
        r = M
        k = r * r - p * p
        f = f"f(x) = \\sqrt{{k + {2*p}x - x^2}}"
        w = [(K(r * r), ("Бүтэн квадрат ялгахад нэмэгдсэн тоог мартжээ.", "The number added when completing the square was forgotten.")), (K(r * r + p * p), ("Нэг тэмдгийг алджээ.", "A sign was lost.")), (K(r - p * p), ("Язгуурыг арилгахдаа тоог квадрат зэрэгт дэвшүүлээгүй байна.", "The number was not squared when the root was removed."))]
        why = (f"Язгуур доторх илэрхийлэл $k + {p*p} - (x {sg(-p)})^2$, түүний хамгийн их утга $k + {p*p}$. Эндээс $\\sqrt{{k + {p*p}}} = {r}$, $k = {k}$.", f"Under the root we have $k + {p*p} - (x {sg(-p)})^2$, whose greatest value is $k + {p*p}$. So $\\sqrt{{k + {p*p}}} = {r}$ and $k = {k}$.")
        ck = [f"Eq(sqrt({k}+2*{p}*{p}-{p}**2), {M})", f"Eq(expand({k}+{p*p}-(x-{p})**2), {k}+{2*p}*x-x**2)"]
    return P(f"${f}$ функцийн хамгийн их утга ${M}$. $k$-г олоорой.", f"The greatest value of ${f}$ is ${M}$. Find $k$.",
             K(k), wr(w), why, ("Дотоод квадрат функц оройдоо ямар утгатай байх ёстой вэ?", "What value must the inner quadratic have at its vertex?"), ck)


@D.kind("reverse", 2, [(0, -1, 2, 3), (0, 5, 3, -2), (2, 0, -1, 4)])
def _(b, c, m, t):
    # f(x) = x^2 + b x + c, g(x) = m x + t
    A_, B_, C_ = m * m, 2 * m * t + b * m, t * t + b * t + c
    G = lambda u, v: f"$g(x) = {lin(u, v)}$"
    s = ("эерэг", "positive") if m > 0 else ("сөрөг", "negative")
    f, h = qd(1, b, c), qd(A_, B_, C_)
    if b:
        why = (f"$f(x) = (x + 1)^2 - 1$ тул $(g(x) + 1)^2 = {qd(A_, B_, C_ + 1)} = (x - 5)^2$. Налалт сөрөг тул $g(x) + 1 = 5 - x$, $g(x) = {lin(m, t)}$.", f"$f(x) = (x + 1)^2 - 1$, so $(g(x) + 1)^2 = {qd(A_, B_, C_ + 1)} = (x - 5)^2$. The slope is negative, so $g(x) + 1 = 5 - x$ and $g(x) = {lin(m, t)}$.")
        w = [(G(1, -6), ("Энэ функцээс ижил давхар функц гарах боловч налалт нь эерэг.", "This function gives the same composition, but its slope is positive.")), (G(-1, 5), ("Энэ нь $g(x) + 1$.", "That is $g(x) + 1$.")), (G(-1, 6), ("$1$-ийг хасах ёстой байтал нэмжээ.", "The $1$ should be subtracted, not added."))]
    else:
        why = (f"$(g(x))^2 {sg(c)} = {h}$ тул $(g(x))^2 = {qd(A_, B_, C_ - c)} = ({lin(m, t)})^2$. Налалт эерэг тул $g(x) = {lin(m, t)}$.", f"$(g(x))^2 {sg(c)} = {h}$, so $(g(x))^2 = {qd(A_, B_, C_ - c)} = ({lin(m, t)})^2$. The slope is positive, so $g(x) = {lin(m, t)}$.")
        w = [(G(-m, -t), ("Энэ функцээс ижил давхар функц гарах боловч налалт нь сөрөг.", "This function gives the same composition, but its slope is negative.")), (G(m, -t), ("Квадрат зэрэгт дэвшүүлэхэд $x$-тэй гишүүний тэмдэг таарахгүй.", "When it is squared, the sign of the term with $x$ does not match.")), (G(m * m, t), ("$x^2$-ын коэффициентоос язгуур аваагүй байна.", "The root of the coefficient of $x^2$ was not taken."))]
    return P(f"$f(x) = {f}$ ба $(f \\circ g)(x) = {h}$. $g$ нь {s[0]} налалттай шугаман функц. $g(x)$-ийг олоорой.", f"$f(x) = {f}$ and $(f \\circ g)(x) = {h}$. The function $g$ is linear with a {s[1]} slope. Find $g(x)$.",
             G(m, t), wr(w), why, ("$f(x)$-ийн $x$-ийн оронд $g(x)$ тавиад бүтэн квадрат ялгаарай.", "Put $g(x)$ in place of $x$ in $f(x)$ and look for a perfect square."),
             [f"Eq(expand(({m}*x+({t}))**2+({b})*({m}*x+({t}))+({c})), {A_}*x**2+({B_})*x+({C_}))"])


@D.kind("multi-step", 3, [(4, 1, 0), (3, -2, 0), (3, 5, 1)])
def _(b, a, m):
    e = b * b
    lo, hi = (a, a + e) if not m else (a - e, a)
    ins = f"x {sg(-a)}" if not m else f"{a} - x"
    g = f"\\sqrt{{{ins}}}"
    one = (f"x \\ge {a}", f"x \\le {a}")[m]
    two = (f"x \\le {hi}", f"x \\ge {lo}")[m]
    w = [(I(*sorted((a, b))), ("$f$-ийн нөхцөлийг $x$-д шууд хэрэглэжээ. $f$-д $x$ биш, $g(x)$ орно.", "The condition of $f$ was used on $x$ itself, but $g(x)$, not $x$, goes into $f$.")) if not m else (f"$x \\le {b}$", ("$f$-ийн нөхцөлийг $x$-д шууд хэрэглэжээ. $f$-д $x$ биш, $g(x)$ орно.", "The condition of $f$ was used on $x$ itself, but $g(x)$, not $x$, goes into $f$.")),
         (f"${one}$", ("Энэ нь зөвхөн $g$-ийн нөхцөл. $f$ бас нөхцөл тавина.", "That is only the condition of $g$. There is one from $f$ too.")),
         (I(*((a, a + b) if not m else (a - b, a))), (f"${g} \\le {b}${e_(b, 'gen')} баруун талыг квадрат зэрэгт дэвшүүлээгүй байна.", f"The right side of ${g} \\le {b}$ was not squared."))]
    return P(f"$f(x) = \\sqrt{{{b} - x}}$, $g(x) = {g}$. $(f \\circ g)(x)$ функцийн тодорхойлогдох мужийг давхар тэнцэтгэл бишээр бичээрэй.", f"$f(x) = \\sqrt{{{b} - x}}$ and $g(x) = {g}$. Write the domain of $(f \\circ g)(x)$ as a double inequality.",
             I(lo, hi), wr(w),
             (f"$g$-ээс ${one}$. $f$-ээс ${g} \\le {b}$ буюу ${ins} \\le {e}$, ${two}$. Хоёуланг нь хангах нь {I(lo, hi)}.", f"From $g$: ${one}$. From $f$: ${g} \\le {b}$, so ${ins} \\le {e}$ and ${two}$. Both hold for {I(lo, hi)}."),
             ("Муж хоёр удаа хумигдана: эхлээд $g$, дараа нь $f$ нөхцөл тавина.", "The domain shrinks twice: first because of $g$, then because of $f$."), [f"Eq({b}-sqrt({hi - lo}), 0)", f"{b}-sqrt({e}+1) < 0", f"Eq({hi}-({lo}), {e})"])


@D.kind("modelling", 3, [([(0, 0), (20, 4), (40, 4), (60, 0)], 15, 3, "<"), ([(0, 0), (40, 4), (60, 2)], 21, 3, "<"), ([(0, 1), (20, 3), (40, 1), (60, 1)], 9, -3, ">")])
def _(p, T0, T1, s):
    h0 = (T0 - T1) // 6
    a, b = sol(p, h0)
    v = b - a if s == "<" else 60 - (b - a)
    assert ip(p, (a + b) / 2) > h0 and T0 - 6 * h0 == T1
    M = lambda t: (f"${rat(t)}$ минут", f"${rat(t)}$ minutes")
    w = [(M(60 - v), ("Энэ нь эсрэг нөхцөл биелсэн хугацаа.", "For that long the opposite was true.")), (M(b), (f"Энэ нь температур ${T1}$ °C-тэй хоёр дахь удаагаа тэнцсэн мөч, хугацааны урт биш.", f"That is the moment when the temperature equals ${T1}$ °C for the second time, not a length of time.")), (M(a), (f"Энэ нь температур ${T1}$ °C-тэй анх тэнцсэн мөч.", f"That is the moment when the temperature first equals ${T1}$ °C.")), (M(60), ("Энэ нь нислэгийн бүтэн хугацаа.", "That is the whole flight."))]
    ph = (f"${T1}$ °C-ээс {'доош' if s == '<' else 'дээш'}", f"{'below' if s == '<' else 'above'} ${T1}$ °C")
    rel = ">" if s == "<" else "<"
    part = (f"График $t = {rat(a)}${e_(a, 'abl')} $t = {rat(b)}$ хүртэл $h = {h0}$ шулуунаас дээш байна: ${rat(b)} - {rat(a)} = {rat(v)}$ минут.", f"The graph is above the line $h = {h0}$ from $t = {rat(a)}$ to $t = {rat(b)}$: ${rat(b)} - {rat(a)} = {rat(v)}$ minutes.") if s == "<" else (f"График $t = {rat(a)}$ хүртэл, мөн $t = {rat(b)}${e_(b, 'abl')} хойш $h = {h0}$ шулуунаас доош байна: ${rat(a)} + {rat(60 - b)} = {rat(v)}$ минут.", f"The graph is below the line $h = {h0}$ until $t = {rat(a)}$ and again after $t = {rat(b)}$: ${rat(a)} + {rat(60 - b)} = {rat(v)}$ minutes.")
    return P(f"Зурагт агаарын бөмбөлгийн $60$ минутын нислэгийн өндрийг өгөв. Тэр өдөр $h$ км өндөрт агаарын температур $f(h) = {T0} - 6h$ °C байв. Бөмбөлгийн орчны температур нийт хэдэн минутын турш {ph[0]} байсан бэ?",
             f"The figure shows the height of a balloon during a flight of $60$ minutes. That day the air temperature at a height of $h$ km was $f(h) = {T0} - 6h$ °C. For how many minutes in all was the air around the balloon {ph[1]}?",
             M(v), wr(w), (f"${T0} - 6h {s} {T1}$ бол $h {rel} {h0}$. {part[0]}", f"${T0} - 6h {s} {T1}$ means $h {rel} {h0}$. {part[1]}"),
             ("Температурын нөхцөлийг эхлээд өндрийн нөхцөл болгоорой.", "First turn the condition on the temperature into one on the height."), [f"Eq({T0}-6*{h0}, {T1})", f"Eq({S(ip(p, a))}, {h0})", f"Eq({S(ip(p, b))}, {h0})", f"Eq({f'{b}-{a}' if s == '<' else f'60-({b}-{a})'}, {v})"],
             fig=tuple(gr(p, x=(0, 60), y=(0, 5), xStep=10, data=True, xLabel=u, yLabel=w_) for u, w_ in (("t (мин)", "h (км)"), ("t (min)", "h (km)"))))


@D.kind("find-the-mistake", 2, [(3, 1, 1, 1), (-1, 1, 2, -3), (4, -1, 1, -1)])
def _(a, d, k, c):
    # f = sqrt(d(x - a)), g = k x^2 + c, so g(f(x)) = k d (x - a) + c
    f = f"\\sqrt{{x {sg(-a)}}}" if d > 0 else f"\\sqrt{{{a} - x}}"
    g = qd(k, 0, c)
    m, b = k * d, c - k * d * a
    h = lin(m, b) if d > 0 else f"{b} - x"
    X = lambda s, v: f"$x {s} {rat(v)}$"
    s, o, e = ("<", "\\ge", "\\le") if d > 0 else (">", "\\le", "\\ge")
    return P(f"$f(x) = {f}$ ба $g(x) = {g}$. Болд $g(f(x)) = {h}$ гэж зөв хялбарчлаад, $y = g(f(x))$-ийн графикийг зурагт үзүүлснээр бүтэн шулуунаар зуржээ. Энэ шулууны нэг хэсгийг арилгах ёстой. Тэр хэсгийг $x$-ийн тэнцэтгэл бишээр бичээрэй.",
             f"$f(x) = {f}$ and $g(x) = {g}$. Bold correctly simplified $g(f(x)) = {h}$, and then drew the graph of $y = g(f(x))$ as the whole line in the figure. One part of this line must be erased. Write that part as an inequality in $x$.",
             X(s, a), [(X(e, a), "strict", (f"$x = {a}$ үед $f({a}) = 0$, утга байна.", f"At $x = {a}$, $f({a}) = 0$, so there is a value.")), (X(o, a), "flip", ("Энэ хэсэгт $f(x)$ утгатай, шулуун зөв.", "There $f(x)$ has a value and the line is right.")), (X("<" if d > 0 else ">", Q(-b, m)), "y-sign", ("Энэ нь $y < 0$ байх хэсэг. $y$-ийн тэмдэг биш, $f(x)$ утгатай эсэх чухал.", "That is where $y < 0$. The sign of $y$ does not matter, only whether $f(x)$ exists."))],
             (f"$f(x)$ зөвхөн $x {o} {a}$ үед утгатай. Бусад $x$-д $g(f(x))$ утгагүй тул {X(s, a)} хэсгийг арилгана.", f"$f(x)$ exists only for $x {o} {a}$. For any other $x$ there is no $g(f(x))$, so the part with {X(s, a)} must go."),
             ("Хялбарчилсан томьёо тодорхойлогдох мужийг нуудаг. Дотоод функцээс эхлээрэй.", "The simplified rule hides the domain. Start from the inner function."), [f"Eq(expand({k}*({d}*(x-({a})))+({c})), expand({m}*x+({b})))", f"{d}*({a}-({d})-({a})) < 0"], fig=plane(lines=[(m, b)]))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Урвуу функц", "Inverse functions"),
         ("Урвуу функц оролт, гаралтыг сольдог: $f(a) = b$ бол $f^{-1}(b) = a$.", "An inverse swaps input and output: if $f(a) = b$ then $f^{-1}(b) = a$."),
         ("Урвуу функц оршин байх эсэхийг шийдэж, утга ба графикийг нь анхны функцээс олох.", "Decide whether an inverse exists, and find its values and graph from the original function."),
         ("Хэвтээ шулууны шалгуур: ямар ч хэвтээ шулуун графикийг хоёр удаа огтлохгүй бол урвуу функц оршин байна.", "Horizontal line test: if no horizontal line meets the graph twice, there is an inverse."))


@E.kind("figure", 2, [([(-5, 4), (-1, 0), (2, 3), (5, 0)], [(-5, -4), (-2, -1), (4, 3), (5, 5)], 2), ([(-5, -3), (-2, 3), (1, 0), (5, 4)], [(-4, 5), (-2, 1), (1, -3), (4, -5)], -3), ([(-5, 3), (-1, 5), (2, 1), (5, -2)], [(-5, 1), (-2, -2), (1, -3), (5, -5)], 4)])
def _(p, q, a):
    m = ip(p, a)
    v, = sol(q, m)
    assert v.q == 1 and m.q == 1 and v != m
    d = [x[1] for x in q]
    assert d == sorted(d) or d == sorted(d, reverse=True)
    fv = lambda x: ip(q, x)
    cand = [(m, (f"Энэ нь зөвхөн $f({a})$. Нэг алхам үлджээ.", f"That is only $f({a})$. One more step is left.")), (fv(m), (f"Энэ нь $g({m})$. $g^{{-1}}$-ийг график дээр $y$-ээс $x$ рүү уншина.", f"That is $g({m})$. For $g^{{-1}}$ read the graph from $y$ to $x$.")), (fv(a), (f"Энэ нь $g({a})$. Эхлээд $f({a})${e_(a, 'acc')} уншина.", f"That is $g({a})$. Read $f({a})$ first.")), (a, ("$g^{-1}$ нь $f$-ийг биш, $g$-ийг буцаана.", "$g^{-1}$ undoes $g$, not $f$.")), (-v, ("Цэгийн $x$ координатын тэмдгийг шалгаарай.", "Check the sign of the $x$-coordinate of the point."))]
    w = [(n(x), t) for x, t in cand if x is not None and Q(x).q == 1]
    return P(f"Зурагт $f$ ба $g$ функцийн график өгөгдөв. $g^{{-1}}(f({a}))${e_(a, 'acc')} олоорой.", f"The figure shows the graphs of $f$ and $g$. Find $g^{{-1}}(f({a}))$.",
             n(v), wr(w), (f"$f({a}) = {m}$. $g({v}) = {m}$ тул $g^{{-1}}({m}) = {v}$.", f"$f({a}) = {m}$. Since $g({v}) = {m}$, $g^{{-1}}({m}) = {v}$."),
             ("$g^{-1}$-ийн утгыг $g$-ийн график дээр $y$ тэнхлэгээс эхэлж уншина.", "To read $g^{-1}$ from the graph of $g$, start on the $y$-axis."), [f"Eq({S(ip(p, a))}, {m})", f"Eq({S(ip(q, v))}, {m})"], fig=gr(p, q, pair=True, points=[(*(p[-1] if p[-1][1] else p[0]), "f"), (*q[-1], "g")]))


@E.kind("direct", 2, [(0,), (1,), (2,)])
def _(m):
    f, k, v, w, why, ck = [
        ("2x + 1, & x < 3 \\\\ x^2 - 2, & x \\ge 3", 14, 4, [(Q(13, 2), ("Энэ нь $2x + 1 = 14$-ийн шийд боловч $x < 3$ нөхцөлийг хангахгүй.", "This solves $2x + 1 = 14$, but it does not satisfy $x < 3$.")), (-4, ("$(-4)^2 - 2 = 14$ боловч $x \\ge 3$ нөхцөл биелэхгүй.", "$(-4)^2 - 2 = 14$, but the condition $x \\ge 3$ fails.")), (194, ("Энэ нь $f(14)$.", "That is $f(14)$."))],
         ("Эхний мөрөөс $7$-гоос бага, хоёр дахь мөрөөс $7$ ба түүнээс их утга гарна. $14 > 7$ тул $x^2 - 2 = 14$, $x \\ge 3$. Иймд $x = 4$.", "The first line gives values below $7$, the second gives $7$ and more. Since $14 > 7$, $x^2 - 2 = 14$ with $x \\ge 3$. So $x = 4$."), ["Eq(4**2-2, 14)", "Eq(2*3+1, 3**2-2)"]),
        ("x^3, & x < 2 \\\\ 3x + 2, & x \\ge 2", -8, -2, [(Q(-10, 3), ("Энэ нь $3x + 2 = -8$-ын шийд боловч $x \\ge 2$ нөхцөлийг хангахгүй.", "This solves $3x + 2 = -8$, but it does not satisfy $x \\ge 2$.")), (-512, ("Энэ нь $f(-8)$.", "That is $f(-8)$.")), (2, ("$2^3 = 8$, харин $-8$ хэрэгтэй.", "$2^3 = 8$, but $-8$ is needed."))],
         ("Эхний мөрөөс $8$-аас бага, хоёр дахь мөрөөс $8$ ба түүнээс их утга гарна. $-8 < 8$ тул $x^3 = -8$. Иймд $x = -2$.", "The first line gives values below $8$, the second gives $8$ and more. Since $-8 < 8$, $x^3 = -8$. So $x = -2$."), ["Eq((-2)**3, -8)", "Eq(2**3, 3*2+2)"]),
        ("5 - x, & x \\le 1 \\\\ 4 - \\sqrt{x - 1}, & x > 1", 1, 10, [(4, ("$5 - 4 = 1$ боловч $x \\le 1$ нөхцөл биелэхгүй.", "$5 - 4 = 1$, but the condition $x \\le 1$ fails.")), (9, ("Энэ нь $x - 1$.", "That is $x - 1$.")), (3, ("Энэ нь $\\sqrt{x - 1}$.", "That is $\\sqrt{x - 1}$."))],
         ("Эхний мөрөөс $4$ ба түүнээс их, хоёр дахь мөрөөс $4$-өөс бага утга гарна. $1 < 4$ тул $4 - \\sqrt{x - 1} = 1$, $x - 1 = 9$. Иймд $x = 10$.", "The first line gives $4$ and more, the second gives values below $4$. Since $1 < 4$, $4 - \\sqrt{x - 1} = 1$ and $x - 1 = 9$. So $x = 10$."), ["Eq(4-sqrt(10-1), 1)", "Eq(5-1, 4)"])][m]
    return P(f"$f(x) = \\begin{{cases}} {f} \\end{{cases}}$ функц урвуутай. $f^{{-1}}({k})${e_(k, 'acc')} олоорой.", f"The function $f(x) = \\begin{{cases}} {f} \\end{{cases}}$ has an inverse. Find $f^{{-1}}({k})$.",
             n(v), wr([(n(a), b) for a, b in w]), why, ("Мөр бүрээс ямар утга гарч болохыг эхлээд тогтоогоорой.", "First work out which values each line can give."), ck)


@E.kind("reverse", 3, [("x + a, & x < 2 \\\\ 3x - 1, & x \\ge 2", 2, 1, 5, 1), ("2x + a, & x < 1 \\\\ x^2 + 6, & x \\ge 1", 1, 2, 7, 1), ("a - x, & x < 3 \\\\ 10 - 2x, & x \\ge 3", 3, -1, 4, -1)])
def _(f, c, m, v, d):
    # left piece m x + a for x < c; the right piece starts at the value v
    a = v - m * c
    w = ("их", "greatest") if d > 0 else ("бага", "least")
    L = f"a {sg(m * c)}"
    R = "\\le" if d > 0 else "\\ge"
    A_ = lambda t: f"$a = {t}$"
    return P(f"$f(x) = \\begin{{cases}} {f} \\end{{cases}}$ функц урвуутай байх $a$-ийн хамгийн {w[0]} утгыг олоорой.", f"Find the {w[1]} value of $a$ for which the function $f(x) = \\begin{{cases}} {f} \\end{{cases}}$ has an inverse.",
             A_(a), wr([(A_(v), (f"Энэ нь $f({c})$. Эхний мөрийн утгатай харьцуулах үлджээ.", f"That is $f({c})$. It still has to be compared with the values of the first line.")), (A_(a - d), (f"Захын тохиолдлыг хасчээ. $x < {c}$ тул эхний мөрийн утга {W(v, 'dat')} хүрэхгүй, давхцахгүй.", f"The end case was left out. Since $x < {c}$, the first line never reaches ${v}$, so nothing is repeated.")), (A_(v + m * c), ("Нэг тэмдгийг алджээ.", "A sign was lost."))]),
             (f"Хоёр мөр хоёулаа {'өснө' if d > 0 else 'буурна'}. Хоёр дахь мөрийн хамгийн {'бага' if d > 0 else 'их'} утга $f({c}) = {v}$. Эхний мөрийн бүх утга ${L}$ тооноос {'бага' if d > 0 else 'их'}. Утга давхцахгүй байх нөхцөл ${L} {R} {v}$, эндээс $a {R} {a}$.",
              f"Both lines {'rise' if d > 0 else 'fall'}. The {'least' if d > 0 else 'greatest'} value of the second is $f({c}) = {v}$. All values of the first are {'less' if d > 0 else 'greater'} than ${L}$. No value is repeated when ${L} {R} {v}$, that is $a {R} {a}$."),
             ("Хоёр мөрийн утга давхцвал нэг хэвтээ шулуун графикийг хоёр удаа огтолно.", "If the values of the two lines overlap, some horizontal line meets the graph twice."), [f"Eq({m}*{c}+({a}), {v})", f"({m}*({S(c - Q(1, 100))})+({a}+({d}))-{v})*({d}) > 0", f"({m}*({S(c - Q(1, 100))})+({a})-{v})*({d}) < 0"])


@E.kind("figure", 2, [([(-5, -5), (-1, 1), (2, -2), (5, 4)],), ([(-5, 5), (-2, 0), (1, 3), (4, -5)],), ([(-4, 3), (-1, -3), (5, 0)],)])
def _(p):
    ks = [k for k in range(-6, 7) if len(sol(p, k)) > 1]
    a, b = ks[0], ks[-1]
    c = (f"$y = {a - 1}$ шулуун графикийг хоёр удаа огтлохгүй.", f"The line $y = {a - 1}$ does not meet the graph twice."), (f"$y = {b + 1}$ шулуун графикийг хоёр удаа огтлохгүй.", f"The line $y = {b + 1}$ does not meet the graph twice.")
    ed = ("Захын шулуунуудыг бас шалгаарай. Хугарах цэгийг дайрсан шулуун графикийг өөр газар дахин огтолж болно.", "Check the lines at the ends too. A line through a corner may meet the graph again elsewhere.")
    if len(ks) == 3:
        ed = (f"$y = {a}$ шулуун ч графикийг хоёр удаа огтолно.", f"The line $y = {a}$ meets the graph twice as well.")
    m = ends(p)[0]
    low = all(len(sol(p, Q(m) + Q(a - m) * i / 20)) > 1 for i in range(1, 20)) and m < a  # twice right down to the lowest point
    assert low or len(sol(p, a - Q(1, 20))) < 2
    assert len(sol(p, b + Q(1, 20))) < 2 and all(len(sol(p, a + Q(b - a) * i / 20)) > 1 for i in range(21))
    rng = f"${m if low else a} {'<' if low else chr(92) + 'le'} k \\le {b}$"
    return P("Зурагт $y = f(x)$ функцийн график бүхэлдээ өгөгдөв. $f$ урвуугүй. $y = k$ хэвтээ шулуун графикийг нэгээс олон удаа огтлох бүх бүхэл $k$-г бичээрэй.", "The figure shows the whole graph of $y = f(x)$. The function $f$ has no inverse. Write every integer $k$ for which the horizontal line $y = k$ meets the graph more than once.",
             ns(ks), [(ns(ks[1:-1] if len(ks) > 3 else ks[1:]), "missing-one", ed), (ns([a - 1, *ks]), "arith", c[0]), (ns([*ks, b + 1]), "arith", c[1])],
             (f"{rng} үед $y = k$ шулуун графикийг дор хаяж хоёр удаа огтолно. Бусад $k$-д нэгээс олон огтлолцол байхгүй. Бүхэл $k$: {ns(ks)}.", f"For {rng} the line $y = k$ meets the graph at least twice. For any other $k$ it meets the graph at most once. The integers are {ns(ks)}."),
             ("Хэвтээ шулууныг доороос дээш зөөж, огтлолцох цэгийг тоолоорой.", "Move a horizontal line up from the bottom and count the meeting points."), [f"Eq({len(ks)}, {b}-({a})+1)", f"{len(sol(p, a))} > 1", f"{len(sol(p, b))} > 1", f"{len(sol(p, b + 1))} < 2", f"{len(sol(p, a - 1))} < 2"], fig=gr(p))


@E.kind("reverse", 2, [(-1, -2, 5, 9, 1, 1), (1, -4, 3, -1, 8, 1), (-1, -6, 2, 10, -3, 0)])
def _(d, a, b, fa, fb_, top):
    x, y, ox, oy = (b, fb_, a, fa) if top else (a, fa, b, fb_)
    w = ("өснө", "increasing") if d > 0 else ("буурна", "decreasing")
    q = ("дээд", "highest") if top else ("доод", "lowest")
    e = ("их", "greatest", "бага", "least") if top else ("бага", "least", "их", "greatest")
    fg = ("Энэ цэг $f$-ийн график дээр байна, $f^{-1}$-ийнх дээр биш.", "This point is on the graph of $f$, not of $f^{-1}$.")
    return P(f"$f$ функцийн тодорхойлогдох муж {I(a, b)}. Энэ мужид $f$ {w[0]}, $f({a}) = {fa}$, $f({b}) = {fb_}$. $y = f^{{-1}}(x)$ функцийн графикийн хамгийн {q[0]} цэгийн координатыг бичээрэй.", f"The function $f$ has domain {I(a, b)}. On this domain $f$ is {w[1]}, with $f({a}) = {fa}$ and $f({b}) = {fb_}$. Write the coordinates of the {q[1]} point of the graph of $y = f^{{-1}}(x)$.",
             p_(y, x), wr([(p_(x, y), fg), (p_(oy, ox), (f"$f^{{-1}}({oy}) = {ox}$ бол $f^{{-1}}$-ийн хамгийн {e[2]} утга.", f"$f^{{-1}}({oy}) = {ox}$ is the {e[3]} value of $f^{{-1}}$.")), (p_(ox, oy), fg)]),
             (f"$f^{{-1}}$-ийн гаралт бол $f$-ийн оролт. Хамгийн {e[0]} оролт ${x}$ бөгөөд $f({x}) = {y}$ тул $f^{{-1}}({y}) = {x}$. Цэг нь {p_(y, x)}.", f"The outputs of $f^{{-1}}$ are the inputs of $f$. The {e[1]} input is ${x}$, and $f({x}) = {y}$, so $f^{{-1}}({y}) = {x}$. The point is {p_(y, x)}."),
             ("$f^{-1}$-ийн утгын муж $f$-ийн ямар мужтай тэнцүү вэ?", "Which set belonging to $f$ is the range of $f^{-1}$?"), [f"Eq({'Max' if top else 'Min'}({a}, {b}), {x})", f"({fb_}-({fa}))*({d}) > 0"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Тэгш ба сондгой функц", "Even and odd functions"),
          ("Графикийн нэг тал нөгөө талыг нь тодорхойлно.", "One half of the graph decides the other half."),
          ("Тэгш ба сондгой чанарыг хүснэгт, график, тэгшитгэл, тэнцэтгэл бишид ашиглах.", "Use evenness and oddness with tables, graphs, equations and inequalities."),
          ("Тэгш: $f(-x) = f(x)$. Сондгой: $f(-x) = -f(x)$.", "Even: $f(-x) = f(x)$. Odd: $f(-x) = -f(x)$."))


@F_.kind("direct", 1, [([4, -3, 2, 1], [2, -1, 4, -2], "gf", -2), ([3, -1, 5, 2], [-3, 4, 1, -2], "fg", -2), ([1, 5, -2, 4], [3, 2, -4, 1], "gg", -1)])
def _(f, g, o, a):
    val = {"f": lambda x: f[abs(x) - 1], "g": lambda x: g[abs(x) - 1] * (1 if x > 0 else -1)}

    def txt(h, x):
        if x > 0:
            return f"{h}({x}) = {val[h](x)}"
        return f"{h}({x}) = {'-' if h == 'g' else ''}{h}({-x}) = {val[h](x)}"
    u = val[o[1]](a)
    v = val[o[0]](u)
    e = f"{o[0]}({o[1]}({a}))"
    T = table(["$x$", *(f"${i}$" for i in range(1, 5))], [["$f(x)$", *(f"${t}$" for t in f)], ["$g(x)$", *(f"${t}$" for t in g)]])
    ev = ("Тэгш функц тэмдэг өөрчлөхгүй, сондгой функц өөрчилнө.", "An even function keeps the sign, an odd one changes it.")
    cand = [(-v, ev), (u, (f"Энэ нь дотоод функцийн утга ${o[1]}({a})$. Нэг алхам үлджээ.", f"That is the inner value ${o[1]}({a})$. One more step is left.")), (val[o[0]](a), (f"Энэ нь ${o[0]}({a})$. Дотоод функцээс эхэлнэ.", f"That is ${o[0]}({a})$. Start with the inner function.")), (-u, ("Дотоод функцийн утгын тэмдгийг алдсан, бас нэг алхам үлджээ.", "The sign of the inner value was lost, and one more step is left.")), (a, ("Энэ нь оролт.", "That is the input."))]
    return P(f"$f$ тэгш, $g$ сондгой функц. Хүснэгтээс ${e}${e_(a, 'acc')} олоорой.{T}", f"$f$ is an even function and $g$ is an odd one. Use the table to find ${e}$.{T}",
             n(v), wr([(n(x), t) for x, t in cand]), (f"${txt(o[1], a)}$. ${txt(o[0], u)}$.", f"${txt(o[1], a)}$. ${txt(o[0], u)}$."),
             ("Сөрөг оролтыг тэгш хэмийн тусламжтай эерэг болгоорой.", "Use the symmetry to turn a negative input into a positive one."), [f"Eq({u}, {'-1*' if o[1] == 'g' else ''}({(f if o[1] == 'f' else g)[abs(a) - 1]}))", f"Eq({v}, {'-1*' if o[0] == 'g' and u < 0 else ''}({(g if o[0] == 'g' else f)[abs(u) - 1]}))"])


@F_.kind("figure", 2, [([(0, 0), (2, 3), (4, -3), (6, 3)], 2), ([(0, 0), (1, -3), (4, 3), (6, 2)], -1), ([(0, 0), (2, -4), (5, 2), (6, -2)], 2)])
def _(p, k):
    q = [(-x, -y) for x, y in reversed(p)][:-1] + p
    v = sol(q, k)
    r, l = [x for x in v if x > 0], [x for x in v if x < 0]
    assert len(r) != len(l) and len(r) + len(l) == len(v)
    t = "time" if len(r) == 1 else "times"
    return P(f"$f$ сондгой функц $-6 \\le x \\le 6$ үед тодорхойлогдсон. Зурагт графикийн зөвхөн $x \\ge 0$ байх хэсгийг өгөв. $f(x) = {k}$ тэгшитгэл нийт хэдэн шийдтэй вэ?", f"$f$ is an odd function defined for $-6 \\le x \\le 6$. The figure shows only the part of its graph with $x \\ge 0$. How many solutions does $f(x) = {k}$ have in all?",
             n(len(v)), wr([(n(len(r)), ("Зөвхөн баруун талын шийдийг тоолжээ.", "Only the solutions on the right were counted.")), (n(2 * len(r)), ("Функцийг тэгш гэж үзэж, баруун талын тоог хоёр дахин авчээ.", "The function was treated as even: the number on the right was doubled.")), (n(len(l)), ("Зөвхөн зүүн талын шийдийг тоолжээ.", "Only the solutions on the left were counted.")), (n(len(v) + 1), ("$f(0) = 0$ тул $x = 0$ шийд биш.", "$f(0) = 0$, so $x = 0$ is not a solution."))]),
             (f"Баруун талд $y = {k}$ шулуун графикийг ${len(r)}$ удаа огтолно. Зүүн талын $f(x) = {k}$ шийд баруун талын $f(x) = {-k}$ шийдтэй хос болно, тийм шийд ${len(l)}$. Нийт ${len(r)} + {len(l)} = {len(v)}$.", f"On the right the line $y = {k}$ meets the graph ${len(r)}$ {t}. Each solution of $f(x) = {k}$ on the left is paired with a solution of $f(x) = {-k}$ on the right, and there {'is' if len(l) == 1 else 'are'} ${len(l)}$ of those. In all ${len(r)} + {len(l)} = {len(v)}$."),
             (f"$x < 0$ үед $f(x) = {k}$ бол $f(-x)$ хэдтэй тэнцүү вэ?", f"If $f(x) = {k}$ for some $x < 0$, what is $f(-x)$?"), [f"Eq({len(sol(p, k))}+{len(sol(p, -k))}, {len(v)})"], fig=gr(p))


@F_.kind("multi-step", 3, [(1, "2x - 1", 2, -1, 5, "<"), (1, "x + 2", 1, 2, 6, "\\le"), (-1, "x - 4", 1, -4, 3, ">")])
def _(d, e, m, t, c, s):
    a, b = Q(-c - t, m), Q(c - t, m)
    s1 = "\\le" if s == "\\le" else "<"
    z = (s1, s1)
    w = ("өснө", "increasing") if d > 0 else ("буурна", "decreasing")
    return P(f"$f$ тэгш функц бүх бодит тоон дээр тодорхойлогдсон, $x \\ge 0$ үед {w[0]}. $f({e}) {s} f({c})$ тэнцэтгэл бишийг бодоорой. Хариуг $x$-ийн давхар тэнцэтгэл бишээр бичээрэй.", f"$f$ is an even function defined for all real numbers, and it is {w[1]} for $x \\ge 0$. Solve the inequality $f({e}) {s} f({c})$. Write the answer as a double inequality in $x$.",
             I(a, b, s=z), [(f"$x {s1} {rat(b)}$", "one-side", ("Оролт сөрөг байх тохиолдлыг тооцоогүй байна. Тэнд $f$ эсрэг чиглэлд өөрчлөгдөнө.", "Negative inputs were not considered. There $f$ runs the other way.")), (I(-b, -a, s=z), "sign"), (I(-c, c, s=z), "inner", (f"Энэ нь ${e}${e_(int(e[-1]), 'gen')} авах утга. $x$-ийг олоорой.", f"Those are the values of ${e}$. Find $x$."))],
             (f"Тэгш функцийн утга зөвхөн оролтын абсолют утгаас хамаарна. $x \\ge 0$ үед $f$ {w[0]} тул $|{e}| {s1} {c}$ буюу ${-c} {s1} {e} {s1} {c}$. Эндээс {I(a, b, s=z)}.", f"The value of an even function depends only on the absolute value of the input. Since $f$ is {w[1]} for $x \\ge 0$, $|{e}| {s1} {c}$, that is ${-c} {s1} {e} {s1} {c}$. So {I(a, b, s=z)}."),
             ("$y$ тэнхлэгээс холдох тусам $f$-ийн утга яаж өөрчлөгдөх вэ?", "How does the value of $f$ change as you move away from the $y$-axis?"), [f"Eq({m}*({S(a)})+({t}), {-c})", f"Eq({m}*({S(b)})+({t}), {c})"])


@F_.kind("reverse", 2, [("a - 7", "2a + 1", 2, 0), ("2a - 11", "a + 2", 3, 1), ("a - 12", "a^2", 3, 2)])
def _(l, r, a, m):
    ev = lambda e, v: eval(e.replace("2a", "2*a").replace("^", "**"), {"a": v})
    lo, hi = ev(l, a), ev(r, a)
    assert lo == -hi
    A_ = lambda v: f"$a = {rat(v)}$"
    kd = ("сондгой", "odd") if m == 2 else ("тэгш", "even")
    q = ("3a - 6 = 0", "3a - 9 = 0", "a^2 + a - 12 = 0")[m]
    sm = f"({l}) + ({r}) = 0" if m < 2 else f"({l}) + {r} = 0"
    eq = ("Хоёр захыг тэнцүү гэж үзжээ. Тэд эсрэг тоо байх ёстой.", "The two ends were set equal. They must be opposite numbers.")
    lz = ("Энэ үед зүүн зах тэг болно. Хоёр захыг хамтад нь авч үзээрэй.", "Then the left end is zero. Look at both ends together.")
    w = [[(-8, eq), (7, lz), (6, ("$3a = 6$ болсны дараа $3$-т хуваагаагүй байна.", "After $3a = 6$ the division by $3$ is missing."))],
         [(13, eq), (Q(11, 2), lz), (9, ("$3a = 9$ болсны дараа $3$-т хуваагаагүй байна.", "After $3a = 9$ the division by $3$ is missing."))],
         [(-4, ("Тэгшитгэлийн шийд мөн боловч $a > 0$ нөхцөлийг хангахгүй.", "It solves the equation, but the condition $a > 0$ fails.")), (12, lz), (4, ("Үржигдэхүүнээс шийд гаргахдаа тэмдэг алджээ.", "A sign was lost when the root was read from the factors."))]][m]
    if m == 2:
        st = (f"$f$ сондгой функцийн тодорхойлогдох муж ${l} \\le x \\le {r}$ ба $a > 0$. $a$-г олоорой.", f"The domain of an odd function $f$ is ${l} \\le x \\le {r}$, and $a > 0$. Find $a$.")
    else:
        st = (f"$f$ {kd[0]} функцийн тодорхойлогдох муж ${l} \\le x \\le {r}$. $a$-г олоорой.", f"The domain of an {kd[1]} function $f$ is ${l} \\le x \\le {r}$. Find $a$.")
    return P(*st, A_(a), wr([(A_(v), t) for v, t in w]),
             (f"$x$ мужид орвол $-x$ бас орох ёстой. Иймд хоёр зах эсрэг тоо: ${sm}$, ${q}$, $a = {a}$. Муж нь {I(lo, hi)}.", f"If $x$ is in the domain, so is $-x$. So the two ends are opposite numbers: ${sm}$, ${q}$, $a = {a}$. The domain is {I(lo, hi)}."),
             ("График $y$ тэнхлэгийн хоёр талд ижил хол үргэлжлэх ёстой.", "The graph must reach equally far on both sides of the $y$-axis."), [f"Eq({lo}+({hi}), 0)", f"{lo} < {hi}"])


@F_.kind("multi-step", 3, [("x^3 - 12x", "x**3-12*x", 5, 3, -2, 16), ("27x - x^3", "27*x-x**3", -10, 4, 3, 54), ("\\frac{10x}{x^2 + 1}", "10*x/(x**2+1)", 3, 4, 1, 5)])
def _(f, e, c, r, x0, M):
    g = lambda x: eval(e, {"x": x})
    vals = [g(-r + 2 * r * i / 4000) for i in range(4001)]
    assert abs(max(vals) - M) < 1e-3 and abs(min(vals) + M) < 1e-3
    hi, lo = c + M, c - M
    return P(f"$g(x) = {f} {sg(c)}$ функцийн $-{r} \\le x \\le {r}$ үеийн хамгийн их утга ${hi}$. Тэр завсар дахь хамгийн бага утгыг олоорой.", f"For $-{r} \\le x \\le {r}$ the greatest value of $g(x) = {f} {sg(c)}$ is ${hi}$. Find its least value on the same interval.",
             n(lo), wr([(n(-hi), (f"$g$ сондгой функц биш: ${c}$ гэсэн тогтмол тоо нэмэгдсэн.", f"$g$ is not an odd function: the constant ${c}$ was added.")), (n(-M), (f"Энэ нь ${f}$-ийн хамгийн бага утга. Тогтмол тоог нэмээрэй.", f"That is the least value of ${f}$. Add the constant.")), (n(c), ("Энэ нь $g(0)$.", "That is $g(0)$.")), (n(-M - c), ("Тогтмол тоог эсрэг тэмдэгтэй нэмжээ.", "The constant was added with the wrong sign."))]),
             (f"$f(x) = {f}$ сондгой функц. Түүний хамгийн их утга ${hi} - {neg(c)} = {M}$ тул хамгийн бага утга нь ${-M}$. Иймд $g$-ийн хамгийн бага утга ${-M} {sg(c)} = {lo}$.", f"$f(x) = {f}$ is an odd function. Its greatest value is ${hi} - {neg(c)} = {M}$, so its least value is ${-M}$. The least value of $g$ is ${-M} {sg(c)} = {lo}$."),
             ("Тогтмол тоог хасвал ямар функц үлдэх вэ?", "What kind of function is left without the constant?"), [f"Eq({at(e, x0)}, {M})", f"Eq({at(e, -x0)}+({c}), {lo})"])


@F_.kind("multi-step", 3, [(4, 3, 3), (6, -5, 3), (2, 2, 1)])
def _(b, k, cnt):
    x = sp.Symbol("x", real=True)
    R = [s for s in sp.solve(x**2 - b * x - k, x) if s >= 0]
    L = [s for s in sp.solve(-x**2 - b * x - k, x) if s.is_real and s < 0]
    assert len(R) + len(L) == cnt
    lf = qd(-1, -b, 0)
    txt = {4: ("$x \\ge 0$ талд нэг шийд: $x = 2 + \\sqrt{7}$. $x < 0$ талд хоёр шийд: $x = -3$, $x = -1$.", "On the side $x \\ge 0$ there is one solution: $x = 2 + \\sqrt{7}$. On the side $x < 0$ there are two: $x = -3$, $x = -1$."),
           6: ("$x \\ge 0$ талд хоёр шийд: $x = 1$, $x = 5$. $x < 0$ талд нэг шийд: $x = -3 - \\sqrt{14}$.", "On the side $x \\ge 0$ there are two solutions: $x = 1$, $x = 5$. On the side $x < 0$ there is one: $x = -3 - \\sqrt{14}$."),
           2: ("$x \\ge 0$ талд нэг шийд: $x = 1 + \\sqrt{3}$. $x < 0$ талд шийдгүй.", "On the side $x \\ge 0$ there is one solution: $x = 1 + \\sqrt{3}$. On the side $x < 0$ there is none.")}[b]
    if cnt == 3:
        w = [(len(R), ("Зөвхөн $x \\ge 0$ талыг тооцжээ.", "Only the side $x \\ge 0$ was counted.")), (len(L), ("Зөвхөн $x < 0$ талыг тооцжээ.", "Only the side $x < 0$ was counted.")), (4, ("Тэгшитгэл бүрийн хоёр шийдийг бүгдийг авчээ. Нэг шийд нь өөрийн талдаа байхгүй.", "Both roots of each equation were counted. One of them is not on its own side of zero."))]
    else:
        w = [(2, ("$x^2 - 2x = 2$-ын хоёр шийдийг хоёуланг нь авчээ. Нэг нь сөрөг, энэ томьёо тэнд хүчингүй.", "Both roots of $x^2 - 2x = 2$ were counted. One is negative, where this rule does not hold.")), (0, ("$x \\ge 0$ талын тэгшитгэлийг бодоорой.", "Solve the equation on the side $x \\ge 0$.")), (3, ("$x < 0$ талын тэгшитгэл бодит шийдгүй.", "The equation on the side $x < 0$ has no real solutions."))]
    return P(f"$f$ сондгой функц, $x \\ge 0$ үед $f(x) = x^2 - {b}x$. $f(x) = {k}$ тэгшитгэл нийт хэдэн бодит шийдтэй вэ?", f"$f$ is an odd function, and $f(x) = x^2 - {b}x$ for $x \\ge 0$. How many real solutions does $f(x) = {k}$ have in all?",
             n(cnt), wr([(n(v), t) for v, t in w]), (f"$x < 0$ үед $f(x) = -f(-x) = {lf}$. $x^2 - {b}x = {k}$ ба ${lf} = {k}$ тэгшитгэлийг тус тусын талд нь бодно. {txt[0]}", f"For $x < 0$, $f(x) = -f(-x) = {lf}$. Solve $x^2 - {b}x = {k}$ and ${lf} = {k}$, each on its own side. {txt[1]}"),
             ("Сондгой чанарыг ашиглаж эхлээд $x < 0$ үеийн томьёог гаргаарай.", "Use oddness to find the rule for $x < 0$ first."), [f"Eq({len(R)}+{len(L)}, {cnt})", f"Eq(simplify(({sp.sstr(R[-1])})**2-{b}*({sp.sstr(R[-1])})), {k})"])


@F_.kind("recall", 2, [(0,), (1,), (2,)])
def _(m):
    pts, e, st, v, why, w = [
        (((2, 5), (3, 7)), "f^{-1}(-5) + f(-3)", "-2 + (-7)", -9, ("$f(-2) = -5$ тул $f^{-1}(-5) = -2$. Мөн $f(-3) = -7$.", "$f(-2) = -5$, so $f^{-1}(-5) = -2$. Also $f(-3) = -7$."),
         [(9, ("Сондгой чанараас гарах хасах тэмдгүүдийг мартжээ.", "The minus signs that come from oddness were forgotten.")), (-5, ("$f^{-1}(-5) = 2$ гэж авчээ. $f(2)$ нь $5$, $-5$ биш.", "$f^{-1}(-5)$ was taken as $2$, but $f(2)$ is $5$, not $-5$.")), (5, ("$f(-3) = 7$ гэж авчээ. Сондгой функцэд $f(-3) = -f(3)$.", "$f(-3)$ was taken as $7$. For an odd function $f(-3) = -f(3)$."))]),
        (((-1, 4), (3, -6)), "f^{-1}(6) - f(1)", "-3 - (-4)", 1, ("$f(-3) = 6$ тул $f^{-1}(6) = -3$. Мөн $f(1) = -4$.", "$f(-3) = 6$, so $f^{-1}(6) = -3$. Also $f(1) = -4$."),
         [(-7, ("$f(1) = 4$ гэж авчээ. Сондгой функцэд $f(1) = -f(-1)$.", "$f(1)$ was taken as $4$. For an odd function $f(1) = -f(-1)$.")), (7, ("$f^{-1}(6) = 3$ гэж авчээ. $f(3)$ нь $-6$, $6$ биш.", "$f^{-1}(6)$ was taken as $3$, but $f(3)$ is $-6$, not $6$.")), (-1, ("Сондгой чанараас гарах хасах тэмдгүүдийг мартжээ.", "The minus signs that come from oddness were forgotten."))]),
        (((1, 2), (4, 7)), "f(-4) \\cdot f^{-1}(-2)", "-7 \\cdot (-1)", 7, ("$f(-4) = -7$. Мөн $f(-1) = -2$ тул $f^{-1}(-2) = -1$.", "$f(-4) = -7$. Also $f(-1) = -2$, so $f^{-1}(-2) = -1$."),
         [(-7, ("Нэг хасах тэмдгийг мартжээ. Хоёр үржигдэхүүн хоёулаа сөрөг.", "One minus sign was forgotten. Both factors are negative.")), (14, ("$f^{-1}(-2)$-ын оронд $f(-1)$-ийг авчээ.", "$f(-1)$ was used in place of $f^{-1}(-2)$.")), (Q(7, 2), ("$f^{-1}(-2)$ нь $\\frac{1}{-2}$ биш.", "$f^{-1}(-2)$ is not $\\frac{1}{-2}$."))])][m]
    (a, fa), (b, fb_) = pts
    given = f"$f({a}) = {fa}$, $f({b}) = {fb_}$"
    return P(f"$f$ нь урвуутай сондгой функц бөгөөд {given}. ${e}$ илэрхийллийн утгыг олоорой.", f"$f$ is an odd function that has an inverse, with {given}. Find the value of ${e}$.",
             n(v), wr([(n(q), r) for q, r in w]), (f"{why[0]} Иймд ${st} = {v}$.", f"{why[1]} So ${st} = {v}$."),
             ("Өгөгдсөн хоёр цэгтэй координатын эхийн хувьд тэгш хэмтэй цэгүүдийг бичээрэй.", "Write down the points that match the two given ones under half-turn symmetry about the origin."), [f"Eq({st.replace(chr(92) + 'cdot', '*')}, {v})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олж засах", "Find and fix the mistake"),
         ("Өгсөн бодолт, график, дүгнэлтийг шалгана.", "Test the working, the graph or the claim that is given."),
         ("Функцийн тухай буруу дүгнэлт, буруу алхмыг олж засах.", "Find and correct a wrong claim or a wrong step about functions."),
         ("Нэг эсрэг жишээ дүгнэлтийг няцаана. Нэг таарсан жишээ юу ч батлахгүй.", "One counterexample defeats a claim. One example that fits proves nothing."))


@G.kind("find-the-mistake", 1, [(6, -1, 2), (4, -1, 2), (12, -2, 3)])
def _(k, a, b):
    fa, fb_ = Q(k, a), Q(k, b)
    v = fb_ - fa
    return P(f"$f(x) = \\frac{{{k}}}{{x}}$ функц $x < 0$ үед буурна, $x > 0$ үед бас буурна. Ганаа «${a} < {b}$ тул $f({a}) > f({b})$» гэж дүгнэжээ. Энэ буруу. $f({b}) - f({a})$ ялгаврыг олоорой.", f"$f(x) = \\frac{{{k}}}{{x}}$ is decreasing for $x < 0$ and also decreasing for $x > 0$. Ganaa concludes: “${a} < {b}$, so $f({a}) > f({b})$”. That is wrong. Find the difference $f({b}) - f({a})$.",
             n(v), wr([(n(-v), ("Хасах дарааллыг сольжээ.", "The subtraction was done the wrong way round.")), (n(fb_ + fa), ("Хасахын оронд нэмжээ. Сөрөг тоог хасахад нэмэгдэнэ.", "The values were added. Subtracting a negative number makes the result greater.")), (n(b - a), ("Энэ нь оролтуудын ялгавар.", "That is the difference of the inputs."))]),
             (f"$f({b}) = {rat(fb_)}$, $f({a}) = {rat(fa)}$ тул ялгавар ${rat(fb_)} - ({rat(fa)}) = {rat(v)}$, эерэг. Хоёр цэгийн хооронд $x = 0$ байгаа, тэнд функц тодорхойлогдохгүй. Тиймээс буурах чанарыг $0$-ээр дамжуулан хэрэглэж болохгүй.", f"$f({b}) = {rat(fb_)}$ and $f({a}) = {rat(fa)}$, so the difference is ${rat(fb_)} - ({rat(fa)}) = {rat(v)}$, which is positive. Between the two points lies $x = 0$, where the function is not defined. So “decreasing” cannot be used across $0$."),
             ("Хоёр утгыг тус тусад нь бодоод тэмдгийг нь хараарай.", "Work out the two values separately and look at their signs."), [f"Eq(Rational({k},{b})-Rational({k},{a}), {S(v)})", f"{S(v)} > 0"])


@G.kind("explain", 2, [
    (("$f$ ба $g$ бүх бодит тоон дээр тодорхойлогдсон, хоёулаа буурдаг бол $f(g(x))$ өсдөг.", "If $f$ and $g$ are defined for all real numbers and both are decreasing, then $f(g(x))$ is increasing."), 0,
     ("$x$ өсөхөд $g(x)$ буурна. $f$-ийн оролт багассан тул $f(g(x))$ өснө. Ийм бүх $f$, $g$-д энэ үнэн.", "As $x$ grows, $g(x)$ falls. The input of $f$ gets smaller, so $f(g(x))$ grows. This works for every such $f$ and $g$."),
     ("$x$ өсөхөд эхлээд $g(x)$, дараа нь $f(g(x))$ яаж өөрчлөгдөхийг хараарай.", "As $x$ grows, see what happens first to $g(x)$ and then to $f(g(x))$."), ("$f(x) = 1 - x$, $g(x) = -2x$ дээр шалгаад, дараа нь ерөнхий тохиолдлыг бодоорой.", "Test $f(x) = 1 - x$ and $g(x) = -2x$, then think about the general case.")),
    (("Бүх бодит тоон дээр тодорхойлогдсон сондгой функц урвуутай.", "An odd function defined for all real numbers has an inverse."), 1,
     ("$f(x) = x^3$ урвуутай. $f(x) = x^3 - 4x$ бас сондгой боловч $-2$, $0$, $2$ дээр ижил $0$ утга авах тул урвуугүй.", "$f(x) = x^3$ has an inverse. $f(x) = x^3 - 4x$ is odd too, but it has the same value $0$ at $-2$, $0$, $2$, so it has none."),
     ("Нэгээс олон тэгтэй сондгой функц бодож олоорой.", "Think of an odd function with more than one zero."), ("$x^3$ ба $x^3 - 4x$ хоёрын графикийг харьцуулаарай.", "Compare the graphs of $x^3$ and $x^3 - 4x$.")),
    (("Бүх бодит тоон дээр тодорхойлогдсон тэгш функц урвуутай.", "An even function defined for all real numbers has an inverse."), 2,
     ("Тэгш функцэд $f(1) = f(-1)$. Хоёр өөр оролт нэг гаралттай тул урвуу функц байхгүй.", "For an even function $f(1) = f(-1)$. Two different inputs share one output, so there is no inverse."),
     ("$f(1)$ ба $f(-1)$-ийг харьцуулаарай.", "Compare $f(1)$ and $f(-1)$."), ("Тэгш функц бүрд $f(1)$, $f(-1)$ утгууд ямар байх вэ?", "What are $f(1)$ and $f(-1)$ for every even function?"))])
def _(st, k, why, hint, fb):
    w = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    wrong = [(x, "wrong-word", fb) for i, x in enumerate(w) if i != k] + [(("тогтоох боломжгүй", "impossible to tell"), "cannot-tell", ("Тогтоож болно. Тодорхойлолтыг ашиглаарай.", "It can be decided. Use the definitions."))]
    return P(f"«{st[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? Үргэлж, заримдаа, хэзээ ч үгүй гэсэн гурвын нэгийг бичээрэй.", f"“{st[1]}” How often is this true? Write one of the words always, sometimes, never.",
             w[k], wrong, why, hint, None)


@G.kind("find-the-mistake", 2, [([(-5, -2), (-2, 0), (1, 4), (3, 5)], 2, (4, -1)), ([(-4, 5), (-1, 3), (1, -2), (4, -5)], 1, (-3, -1)), ([(-3, -5), (0, -3), (2, 1), (5, 4)], 0, (-3, -5))])
def _(p, i, bad):
    r = [(b, a) for a, b in p]
    good = r[i]
    assert bad != good
    sk = [bad if j == i else q for j, q in enumerate(r)]
    L = "ABCD"
    a, b = p[i]
    T = table([f"${c}_1$" for c in L], [[p_(*q) for q in sk]])
    w = [(p_(a, b), "swap", (f"Энэ бол $f$-ийн график дээрх ${L[i]}$ цэг. Координатыг нь солиорой.", f"That is the point ${L[i]}$ on the graph of $f$. Swap its coordinates.")), (p_(-b, -a), "sign", ("Координатуудыг сольсон боловч тэмдгийг нь ч өөрчилжээ.", "The coordinates were swapped, but the signs were changed too.")), (p_(-a, b), "mirror", ("Энэ нь $y$ тэнхлэгийн хувьд тэгш хэмтэй цэг. Урвуу функцэд $y = x$ шулууны хувьд тэгш хэм хэрэгтэй.", "That is the reflection in the $y$-axis. An inverse needs the reflection in the line $y = x$."))]
    return P(f"Зурагт $y = f(x)$ функцийн графикийг $A$, $B$, $C$, $D$ цэгүүдтэй нь өгөв. Сурагч $f^{{-1}}$-ийн графикийн харгалзах $A_1$, $B_1$, $C_1$, $D_1$ цэгүүдийг хүснэгтэд бичжээ. Нэг цэг нь буруу. Тэр цэгийн зөв координатыг бичээрэй.{T}",
             f"The figure shows the graph of $y = f(x)$ with the points $A$, $B$, $C$, $D$. A pupil wrote in a table the matching points $A_1$, $B_1$, $C_1$, $D_1$ of the graph of $f^{{-1}}$. One of them is wrong. Write its correct coordinates.{T}",
             p_(*good), w, (f"$f^{{-1}}$-ийн графикт координатууд байраа солино. ${L[i]}{pt(a, b)}$ цэгт ${L[i]}_1{pt(*good)}$ харгалзах ёстой, хүснэгтэд {p_(*bad)} гэжээ.", f"On the graph of $f^{{-1}}$ the coordinates change places. The point ${L[i]}{pt(a, b)}$ must give ${L[i]}_1{pt(*good)}$, but the table has {p_(*bad)}."),
             ("Цэг бүрийн координатыг зургаас уншаад байрыг нь сольж бичээрэй.", "Read each point from the figure and swap its coordinates."), [f"Ne(100*({bad[0]})+({bad[1]}), 100*({good[0]})+({good[1]}))"] + [f"Eq({r[j][0]}, {p[j][1]})" for j in range(4)], fig=gr(p, points=[(*q, c) for q, c in zip(p, L)]))


@G.kind("find-the-mistake", 2, [
    ("\\frac{\\sqrt{x + 3}}{x^2 - 4x - 5}", [("$x + 3 \\ge 0$",) * 2, ("$x \\ge -3$",) * 2, ("$x^2 - 4x - 5 = (x - 5)(x + 1)$",) * 2, ("$x \\ne 5$, $x \\ne 1$",) * 2], 4, ("$x + 1 = 0$ бол $x = -1$. Дөрөв дэх мөр $x \\ne 5$, $x \\ne -1$ байх ёстой.", "$x + 1 = 0$ gives $x = -1$. The fourth line should be $x \\ne 5$, $x \\ne -1$."), ["Eq((-1)**2-4*(-1)-5, 0)", "Ne(1**2-4*1-5, 0)"]),
    ("\\frac{1}{\\sqrt{8 - 2x}}", [("$8 - 2x \\ge 0$",) * 2, ("$-2x \\ge -8$",) * 2, ("$x \\le 4$",) * 2, ("Муж: $x \\le 4$", "Domain: $x \\le 4$")], 1, ("Язгуур хуваарьт байгаа тул доторх илэрхийлэл тэг байж болохгүй: $8 - 2x > 0$.", "The root is in the denominator, so what is under it cannot be zero: $8 - 2x > 0$."), ["Eq(8-2*4, 0)"]),
    ("\\sqrt{x^2 - 2x - 15}", [("$x^2 - 2x - 15 \\ge 0$",) * 2, ("$(x - 5)(x + 3) \\ge 0$",) * 2, ("$x - 5 \\ge 0$ ба $x + 3 \\ge 0$", "$x - 5 \\ge 0$ and $x + 3 \\ge 0$"), ("$x \\ge 5$",) * 2], 3, ("Хоёр үржигдэхүүн хоёулаа сөрөг байж бас болно. Жишээ нь $x = -4$ үед язгуур доторх утга $9$.", "Both factors may also be negative. For example, at $x = -4$ there is $9$ under the root."), ["Eq((-4)**2-2*(-4)-15, 9)", "Eq(expand((x-5)*(x+3)), x**2-2*x-15)"])])
def _(f, L, k, why, ck):
    T = [table([("Мөр", "Line")[j], ("Бодолт", "Working")[j]], [[f"${i+1}$", t[j]] for i, t in enumerate(L)]) for j in (0, 1)]
    after = ("Энэ мөр өмнөх мөрөөсөө зөв гарчээ. Алдаа түүнээс өмнө байна.", "This line follows correctly from the one before. The mistake is earlier.")
    ok = ("Энэ мөрөнд алдаа алга.", "There is no mistake in this line.")
    return P(f"Сурагч $f(x) = {f}$ функцийн тодорхойлогдох мужийг олох гэж дараах бодолтыг бичжээ. Алдаа анх гарсан мөрийн дугаарыг бичээрэй.{T[0]}", f"To find the domain of $f(x) = {f}$ a pupil wrote the working below. Write the number of the first line with a mistake.{T[1]}",
             n(k), wr([(n(i), after if i > k else ok) for i in range(1, 5) if i != k]),
             (f"{why[0]} Алдаа ${k}$ дугаартай мөрөнд гарчээ.", f"{why[1]} The mistake is in line ${k}$."),
             ("Мөр бүрийг өмнөх мөртэй нь харьцуулж, нэг тоо орлуулж шалгаарай.", "Compare each line with the one before and test a number."), ck)


@G.kind("find-the-mistake", 3, [("x^2 - 6x + 10", "x**2-6*x+10", 3, 1, 5), ("x^2 + 4x", "x**2+4*x", -2, -4, 5), ("x^2 - 2x - 1", "x**2-2*x-1", 1, -2, 7)])
def _(f, e, h, k, v):
    r = int((v - k) ** .5 + .5)
    assert r * r == v - k
    ans = h - r
    sq = f"\\sqrt{{x {sg(-k)}}}"
    return P(f"$f(x) = {f}$ функцийг $x \\le {h}$ үед авч үзнэ. Сараа урвууг нь $f^{{-1}}(x) = {h} + {sq}$ гэж бичжээ. Энэ буруу. $f^{{-1}}({v})${e_(v, 'gen')} зөв утгыг олоорой.", f"The function $f(x) = {f}$ is used for $x \\le {h}$. Saraa wrote its inverse as $f^{{-1}}(x) = {h} + {sq}$, which is wrong. Find the correct value of $f^{{-1}}({v})$.",
             n(ans), wr([(n(h + r), (f"Энэ нь Сараагийн томьёогоор гарах утга. Энэ тоо $x \\le {h}$ нөхцөлийг хангахгүй.", f"That is what Saraa's formula gives. It does not satisfy $x \\le {h}$.")), (n(h - r * r), (f"{W(r*r, 'abl')} квадрат язгуур аваагүй байна.", f"The square root of ${r*r}$ was not taken.")), (n(-r), (f"Энэ нь $x {sg(-h)}${e_(abs(h), 'gen')} утга.", f"That is the value of $x {sg(-h)}$."))]),
             (f"$f(x) = (x {sg(-h)})^2 {sg(k)}$. $x \\le {h}$ тул язгуурын өмнө хасах тэмдэг байна: $f^{{-1}}(x) = {h} - {sq}$. Иймд $f^{{-1}}({v}) = {h} - {r} = {ans}$.", f"$f(x) = (x {sg(-h)})^2 {sg(k)}$. Since $x \\le {h}$, the root takes a minus sign: $f^{{-1}}(x) = {h} - {sq}$. So $f^{{-1}}({v}) = {h} - {r} = {ans}$."),
             ("Урвуу функцийн гаралт анхны функцийн тодорхойлогдох мужид орох ёстой.", "The output of the inverse must lie in the domain of the original function."), [f"Eq({at(e, ans)}, {v})", f"{ans} <= {h}", f"Eq({at(e, h)}, {k})"])


@G.kind("find-the-mistake", 2, [("2x", "x + 3", (-3, 1), (-3, 0), "2(x + 3) = 2x(x + 3)", "(x + 3)(x - 1) = 0"), ("x + 6", "x + 4", (-7, -2), (-6, -4), "(x + 4) + 6 = (x + 6)(x + 4)", "x^2 + 9x + 14 = 0"), ("3x", "x - 4", (1, 4), (0, 4), "3(x - 4) = 3x(x - 4)", "(x - 4)(x - 1) = 0")])
def _(f, g, r, z, l1, l2):
    F = lambda x: eval(f.replace("2x", "2*x").replace("3x", "3*x"), {"x": x})
    G1 = lambda x: eval(g, {"x": x})
    assert [t for t in range(-40, 41) if F(G1(t)) == F(t) * G1(t)] == list(r)
    assert all(F(t) * G1(t) == 0 for t in z)
    return P(f"$f(x) = {f}$, $g(x) = {g}$. Анар «$(f \\circ g)(x)$ гэдэг нь $f(x) \\cdot g(x)$ гэсэн үг» гэв. Үнэндээ энэ хоёр ердөө хоёр $x$-д тэнцүү. Тэр хоёр утгыг олоорой.", f"$f(x) = {f}$ and $g(x) = {g}$. Anar says “$(f \\circ g)(x)$ means $f(x) \\cdot g(x)$”. In fact the two are equal for only two values of $x$. Find both.",
             xs(*r), wr([(xs(*(-t for t in r)), ("Шийдүүдийн тэмдгийг сольжээ.", "The signs of the solutions were changed.")), (xs(*z), ("Эдгээр $x$-д $f(x) \\cdot g(x) = 0$. Үржвэрийг давхар функцтэй тэнцүүлэх хэрэгтэй.", "For these $x$, $f(x) \\cdot g(x) = 0$. The product must be set equal to the composition.")), (xs(r[1] if r[1] != 4 else 1), ("Нөгөө шийд нь алга.", "The other solution is missing."))]),
             (f"$(f \\circ g)(x) = f(g(x))$ тул ${l1}$. Эндээс ${l2}$, {xs(*r)}.", f"$(f \\circ g)(x) = f(g(x))$, so ${l1}$. This gives ${l2}$ and {xs(*r)}."),
             ("$f(g(x))$ ба $f(x) \\cdot g(x)$-ийг тус тусад нь бичээд тэнцүүлээрэй.", "Write $f(g(x))$ and $f(x) \\cdot g(x)$ separately, then set them equal."), [f"Eq({F(G1(t))}, {F(t)}*({G1(t)}))" for t in r] + [f"Ne({F(G1(5))}, {F(5) * G1(5)})"])


@G.kind("find-the-mistake", 2, [("x + \\frac{6}{x}", "x+6/x", 2, 3, "x^2 - 5x + 6 = 0"), ("x + \\frac{10}{x}", "x+10/x", 5, 2, "x^2 - 7x + 10 = 0"), ("\\frac{x}{x^2 + 8}", "x/(x**2+8)", 2, 4, "x^2 - 6x + 8 = 0")])
def _(f, e, a, b, eq):
    x = sp.Symbol("x")
    v = sp.sympify(e).subs(x, sp.Integer(a))
    assert sorted(sp.solve(sp.sympify(e) - v, x)) == sorted([a, b])
    X = lambda t: f"$x = {rat(t)}$"
    c = min(a, b), max(a, b)
    return P(f"Тэмүүлэн $x > 0$ үед $f(x) = {f}$ функц харилцан нэг утгатай гэв. Энэ буруу: $f(x) = f({a})$ байх, {W(a, 'abl')} өөр эерэг $x$ бий. Тэр $x$-ийг олоорой.", f"Temuulen says that $f(x) = {f}$ is one-to-one for $x > 0$. That is wrong: there is a positive $x$ other than ${a}$ with $f(x) = f({a})$. Find that $x$.",
             X(b), wr([(X(-a), ("Энэ тоо эерэг биш, утга нь ч эсрэг тэмдэгтэй.", "This number is not positive, and its value has the opposite sign.")), (X(v), (f"Энэ нь $f({a})${e_(a, 'gen')} утга.", f"That is the value of $f({a})$.")), (X(Q(1, a)), (f"{W(a, 'gen')} урвуу тоо энд тохирохгүй. Орлуулж шалгаарай.", f"The reciprocal of ${a}$ does not work here. Put it in and check."))]),
             (f"$f({a}) = {rat(v)}$. ${f} = {rat(v)}$ тэгшитгэлээс ${eq}$, $x = {c[0]}$ эсвэл $x = {c[1]}$. Иймд нөгөө тоо $x = {b}$.", f"$f({a}) = {rat(v)}$. From ${f} = {rat(v)}$ we get ${eq}$, so $x = {c[0]}$ or $x = {c[1]}$. The other number is $x = {b}$."),
             (f"Эхлээд $f({a})${e_(a, 'gen')} утгыг бодоод, $f(x)$-ийг түүнтэй тэнцүүлээрэй.", f"Work out $f({a})$ first and set $f(x)$ equal to it."), [f"Eq({at(e, a)}, {at(e, b)})", f"Ne({at(e, a)}, {at(e, Q(1, a))})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Problems with several steps"),
         ("График, томьёо, бодит утгыг хооронд нь холбож бодно.", "Link the graph, the rule and the real meaning."),
         ("Давхар функц, урвуу функц, графикийн шинжийг нэг бодлогод хослуулан хэрэглэх.", "Combine compositions, inverses and features of graphs in one problem."),
         ("$f(f(x)) = k$: эхлээд $f(u) = k$ байх бүх $u$-г, дараа нь $f(x) = u$ байх бүх $x$-ийг олно.", "$f(f(x)) = k$: first find every $u$ with $f(u) = k$, then every $x$ with $f(x) = u$."))


@H.kind("figure", 3, [([(-5, -4), (-1, 4), (3, -4), (5, 0)], 0), ([(-5, 5), (-2, -1), (-1, 3), (5, -5)], -1), ([(-5, 4), (0, -2), (2, 4), (4, -2), (5, 0)], -2)])
def _(p, k):
    u = sol(p, k)
    c = [len(sol(p, t)) for t in u]
    v = sum(c)
    assert len({x for t in u for x in sol(p, t)}) == v and all(t.q == 1 for t in u)
    each = [(f"$f(x) = {rat(t)}$ нь ${q}$ шийдтэй", f"$f(x) = {rat(t)}$ has ${q}$") for t, q in zip(u, c)]
    sm = " + ".join(map(str, c))
    return P(f"Зурагт $y = f(x)$ функцийн график бүхэлдээ өгөгдөв. $f(f(x)) = {k}$ тэгшитгэл хэдэн шийдтэй вэ?", f"The figure shows the whole graph of $y = f(x)$. How many solutions does $f(f(x)) = {k}$ have?",
             n(v), wr([(n(len(u)), (f"Энэ нь $f(x) = {k}$ тэгшитгэлийн шийдийн тоо.", f"That is how many solutions $f(x) = {k}$ has.")), (n(len(u) ** 2), (f"$u$ бүрд ижил тооны шийд гарна гэж үзжээ. Утга бүрийг тусад нь тоолоорой.", "Every $u$ was given the same number of solutions. Count for each value separately.")), (n(v + 1), ("Нэг огтлолцлыг илүү тоолжээ.", "One meeting point too many was counted.")), (n(v - 1), ("Нэг огтлолцлыг орхижээ.", "One meeting point was missed."))]),
             (f"$f(u) = {k}$ байх $u$: {ns(u)}. {', '.join(e[0] for e in each)}. Нийт ${sm} = {v}$.", f"$f(u) = {k}$ holds for $u$ equal to {ns(u)}. Counting solutions, {', '.join(e[1] for e in each)}. In all ${sm} = {v}$."),
             (f"$f(x) = u$ гэж тэмдэглээд эхлээд $f(u) = {k}${e_(k, 'acc')} бодоорой.", f"Write $f(x) = u$ and solve $f(u) = {k}$ first."), [f"Eq({sm}, {v})"] + [f"Eq({S(ip(p, t))}, {k})" for t in u], fig=gr(p))


@H.kind("figure", 3, [([(-5, 4), (1, 2), (2, 5), (3, 2), (5, 4)],), ([(-4, 4), (-2, 5), (0, 1), (2, 5), (5, 1)],), ([(-4, -3), (-1, 4), (0, 3), (2, 5), (5, -1)],)])
def _(p):
    c = {k: len(sol(p, k)) for k in range(1, 6)}
    v = [k for k in c if c[k] == k]
    assert len(v) == 2 and ends(p)[1] == 5
    no = [k for k in c if k not in v]
    T = lambda j: "; ".join(f"$k = {k}$: ${c[k]}$" for k in c)
    fb = lambda k: (f"$f(x) = {k}$ тэгшитгэлийн шийдийн тоо ${c[k]}$.", f"The number of solutions of $f(x) = {k}$ is ${c[k]}$.")
    return P("Зурагт $y = f(x)$ функцийн график бүхэлдээ өгөгдөв. $f(x) = k$ тэгшитгэл яг $k$ ширхэг шийдтэй байх бүх натурал $k$ тоог бичээрэй.", "The figure shows the whole graph of $y = f(x)$. Write every positive integer $k$ for which the equation $f(x) = k$ has exactly $k$ solutions.",
             ns(v), [(n(v[0]), "missing-one"), (n(v[1]), "missing-one")] + [(ns([v[0], k]), "arith", fb(k)) for k in no],
             (f"$y = k$ шулууны графиктай огтлолцох цэгийн тоо: {T(0)}. Огтлолцлын тоо $k$-тай тэнцэх нь {ns(v)}.", f"The number of points where the line $y = k$ meets the graph: {T(1)}. This number equals $k$ for {ns(v)}."),
             ("$k = 1$-ээс эхлэн хэвтээ шулуун татаж, огтлолцлыг тоолоорой.", "Draw horizontal lines from $k = 1$ upwards and count the meeting points."), [f"Eq({len(sol(p, k))}, {k})" for k in v] + [f"Ne({c[k]}, {k})" for k in no], fig=gr(p))


@H.kind("multi-step", 3, [(-1, 3, 0, "x^2 - x - 3", 1, 3, ">", -2, 3), (1, 5, 2, "x^2 - 4x", 4, 0, "\\le", -1, 5), (-1, -1, 4, "x^2 - 2x - 4", 2, 4, "\\ge", -1, 3)])
def _(d, a, fa, e, b, c, s, lo, hi):
    w = ("өсдөг", "increasing") if d > 0 else ("буурдаг", "decreasing")
    st = s in ("<", ">")
    z, r = (LT, "<") if st else (LE, "\\le")
    assert (d > 0) == (s == "\\le")
    q = qd(1, -b, -c - a)
    F = lambda x: x * x - b * x - c - a
    assert F(lo) == F(hi) == 0
    o1, o2 = (f"$x < {lo}$", f"$x > {hi}$") if st else (f"$x \\le {lo}$", f"$x \\ge {hi}$")
    return P(f"Бүх бодит тоон дээр тодорхойлогдсон $f$ функц {w[0]}, $f({a}) = {fa}$. $f({e}) {s} {fa}$ тэнцэтгэл бишийг бодож, хариуг $x$-ийн давхар тэнцэтгэл бишээр бичээрэй.", f"The function $f$ is defined for all real numbers. It is {w[1]}, and $f({a}) = {fa}$. Solve the inequality $f({e}) {s} {fa}$. Write the answer as a double inequality in $x$.",
             I(lo, hi, s=z), [((f"{o1} эсвэл {o2}", f"{o1} or {o2}"), "flip", (f"Энд ${e}$ нь {W(a, 'abl')} {'их' if st else 'багагүй'}. Эсрэг нь хэрэгтэй.", f"There ${e}$ is {'greater than' if st else 'at least'} ${a}$. The opposite is needed.")), (I(-hi, -lo, s=z), "sign"), (I(lo, hi, s=LE if st else LT), "strict")],
             (f"${fa} = f({a})$ бөгөөд $f$ {w[0]} тул ${e} {r} {a}$. Эндээс ${q} {r} 0$, {I(lo, hi, s=z)}.", f"${fa} = f({a})$ and $f$ is {w[1]}, so ${e} {r} {a}$. That is ${q} {r} 0$, which gives {I(lo, hi, s=z)}."),
             (f"{W(fa, 'acc')} $f$-ийн утга болгож бичээд, хоёр оролтыг харьцуулаарай.", f"Write ${fa}$ as a value of $f$ and compare the two inputs."), [f"Eq({F(lo)}, 0)", f"Eq({F(hi)}, 0)", f"{F(0)} < 0"])


@H.kind("modelling", 3, [([(0, 0), (20, 6), (60, 12)], 3, 3, 0), ([(0, 0), (40, 4), (60, 12)], 2, 4, 0), ([(0, 0), (20, 2), (50, 8), (60, 12)], 1, 4, 2)])
def _(p, r, t, v0):
    V = v0 + r * t
    h, = sol(p, V)
    C_ = lambda q: (f"${rat(q)}$ см", f"${rat(q)}$ cm")
    tr, = sol(p, t)
    s0 = ("Хоосон сав руу", "an empty vessel") if not v0 else (f"${v0}$ л устай сав руу", f"a vessel that already holds ${v0}$ L")
    w = [(C_(Q(60 * V, 12)), ("Түвшинг эзлэхүүнтэй шууд пропорционал гэж үзжээ. График нэг шулуун биш.", "The level was taken as proportional to the volume. The graph is not one straight line."))] + ([(C_(tr), (f"Графикаас $V = {t}$ үеийг уншжээ. ${t}$ бол минут, литр биш.", f"This reads the graph at $V = {t}$, but ${t}$ is the number of minutes, not of litres."))] if not v0 else [(C_(tr), ("Саванд өмнө нь байсан усыг мартжээ.", "The water already in the vessel was forgotten."))]) + [(C_(V), ("Энэ нь усны эзлэхүүн, литрээр.", "That is the volume of the water, in litres.")), (C_(60), ("Энэ нь дүүрэн савны түвшин.", "That is the level when the vessel is full."))]
    calc = f"{r} \\cdot {t} = {V}" if not v0 else f"{v0} + {r} \\cdot {t} = {V}"
    return P(f"Савны доторх усны эзлэхүүн $V$ (л) нь усны түвшин $h$ (см)-ээс зурагт үзүүлснээр хамаарна. {s0[0]} минутад ${r}$ л ус жигд хийв. ${t}$ минутын дараа усны түвшин хэдэн сантиметр болох вэ?", f"The figure shows how the volume of water in a vessel, $V$ (L), depends on the water level $h$ (cm). Water is poured steadily, ${r}$ L a minute, into {s0[1]}. How many centimetres high is the water after ${t}$ minutes?",
             C_(h), wr(w), (f"${t}$ минутын дараа $V = {calc}$ л. График дээр $V = {V}$ үед $h = {rat(h)}$ байна. Энэ бол графикийг $V$-ээс $h$ рүү, урвуу функц болгож уншсан хэрэг.", f"After ${t}$ minutes $V = {calc}$ L. On the graph $V = {V}$ belongs to $h = {rat(h)}$. This reads the graph from $V$ to $h$, as an inverse function."),
             ("Эхлээд саванд хэдэн литр ус байгааг олоод, графикийг $V$ тэнхлэгээс уншаарай.", "First find how many litres are in the vessel, then read the graph from the $V$-axis."), [f"Eq({v0}+{r}*{t}, {V})", f"Eq({S(ip(p, h))}, {V})"],
             fig=tuple(gr(p, x=(0, 60), y=(0, 12), xStep=10, yStep=2, data=True, xLabel=a, yLabel=b) for a, b in (("h (см)", "V (л)"), ("h (cm)", "V (L)"))))


@H.kind("multi-step", 2, [(-4, 9, "x^2", 0), (2, 9, "x^2 - 7", 1), (2, 5, "\\sqrt{x}", 2)])
def _(lo, hi, e, m):
    g = (lambda x: x * x, lambda x: x * x - 7, lambda x: x ** .5 if x >= 0 else 99)[m]
    v = len([x for x in range(-60, 61) if lo - 1e-9 <= g(x) <= hi + 1e-9])
    own = hi - lo + 1
    why = [("$x^2 \\ge 0$ тул $x^2 \\le 9$ нөхцөл л үлдэнэ: $-3 \\le x \\le 3$, бүхэл тоо $7$.", "Since $x^2 \\ge 0$, only $x^2 \\le 9$ matters: $-3 \\le x \\le 3$, which has $7$ integers."), ("Эндээс $9 \\le x^2 \\le 16$. Бүхэл тоо: $-4$, $-3$, $3$, $4$, нийт $4$.", "So $9 \\le x^2 \\le 16$. The integers are $-4$, $-3$, $3$, $4$, in all $4$."), ("Квадрат зэрэгт дэвшүүлбэл $4 \\le x \\le 25$. Бүхэл тооны тоо $25 - 4 + 1 = 22$.", "Squaring gives $4 \\le x \\le 25$. The number of integers is $25 - 4 + 1 = 22$.")][m]
    ownf = (own, ("Энэ нь $f$-ийн өөрийнх нь мужид байгаа бүхэл тоонуудын тоо.", "That counts the integers in the domain of $f$ itself."))
    w = [[(4, ("Сөрөг $x$-ийг орхижээ.", "The negative $x$ were left out.")), (6, ("Тэгийг тоолоогүй байна.", "Zero was not counted.")), ownf], [(2, ("Сөрөг $x$-ийг орхижээ.", "The negative $x$ were left out.")), ownf, (9, ("$x^2 \\ge 9$ нөхцөлийг орхижээ.", "The condition $x^2 \\ge 9$ was left out."))], [ownf, (21, ("Захын нэг тоог тоолоогүй байна.", "One of the end numbers was not counted.")), (26, ("Доод талын нөхцөлийг орхижээ.", "The lower condition was left out."))]][m]
    return P(f"$f$ функцийн тодорхойлогдох муж {I(lo, hi)}. $h(x) = f({e})$ функцийн тодорхойлогдох мужид хэдэн бүхэл тоо байх вэ?", f"The domain of $f$ is {I(lo, hi)}. How many integers are in the domain of $h(x) = f({e})$?",
             n(v), wr([(n(a), b) for a, b in w]), (f"${lo} \\le {e} \\le {hi}$ байх ёстой. {why[0]}", f"We need ${lo} \\le {e} \\le {hi}$. {why[1]}"),
             (f"Одоо $f$-ийн оролт нь ${e}$. Энэ илэрхийлэл өгөгдсөн мужид орох ёстой.", f"The input of $f$ is now ${e}$. This expression must lie in the given domain."), [["Eq(2*3+1, 7)", "3**2 <= 9", "4**2 > 9"], ["Eq(3**2-7, 2)", "Eq(4**2-7, 9)", "2**2-7 < 2", "5**2-7 > 9"], ["Eq(25-4+1, 22)", "Eq(sqrt(4), 2)", "Eq(sqrt(25), 5)"]][m] + [f"Eq({v}, {[7, 4, 22][m]})"])


@H.kind("figure", 3, [([(0, 0), (4, 2), (6, 6)],), ([(0, 0), (1, 4), (5, 6)],), ([(0, 0), (3, 1), (5, 5), (6, 6)],)])
def _(p):
    a, b = p[-1]
    parts = [Q((q[1] + r[1]) * (r[0] - q[0]), 2) for q, r in zip(p, p[1:])]
    s = sum(parts)
    v = sum(Q((q[0] + r[0]) * (r[1] - q[1]), 2) for q, r in zip(p, p[1:]))
    assert v == a * b - s
    A_ = lambda q: (f"${rat(q)}$ нэгж квадрат", f"${rat(q)}$ square units")
    J = " + ".join(map(rat, parts))
    rc = ("квадратын", "square") if a == b else ("тэгш өнцөгтийн", "rectangle")
    return P(f"Зурагт $y = f(x)$ функцийн график бүхэлдээ өгөгдөв. $y = f^{{-1}}(x)$ функцийн график, $x$ тэнхлэг, $x = {b}$ шулуунаар хүрээлэгдсэн дүрсийн талбайг олоорой.", f"The figure shows the whole graph of $y = f(x)$. Find the area of the region bounded by the graph of $y = f^{{-1}}(x)$, the $x$-axis and the line $x = {b}$.",
             A_(v), wr([(A_(s), ("Энэ нь $f$-ийн график ба $x$ тэнхлэгийн хоорондох талбай.", "That is the area between the graph of $f$ and the $x$-axis.")), (A_(a * b), (f"Энэ нь бүтэн {rc[0]} талбай.", f"That is the area of the whole {rc[1]}.")), (A_(Q(a * b, 2)), (f"График диагональ биш тул {rc[0]} талбайг тэнцүү хуваахгүй.", f"The graph is not a diagonal, so it does not halve the {rc[1]}."))]),
             (f"$y = x$ шулууны хувьд тэгш хэмээр хувиргавал энэ дүрс $f$-ийн график, $y$ тэнхлэг, $y = {b}$ шулууны хоорондох дүрстэй давхцана. $f$-ийн график доорх талбай ${J} = {rat(s)}$, бүтэн {rc[0]} талбай ${a} \\cdot {b} = {a*b}$. Иймд ${a*b} - {rat(s)} = {rat(v)}$.", f"Reflection in $y = x$ turns this region into the one between the graph of $f$, the $y$-axis and the line $y = {b}$. The area under the graph of $f$ is ${J} = {rat(s)}$, and the whole {rc[1]} has area ${a} \\cdot {b} = {a*b}$. So the answer is ${a*b} - {rat(s)} = {rat(v)}$."),
             ("$f$ ба $f^{-1}$-ийн график $y = x$ шулууны хувьд тэгш хэмтэй. Тэгш хэмээр хувиргахад талбай өөрчлөгдөхгүй.", "The graphs of $f$ and $f^{-1}$ are symmetric in the line $y = x$, and a reflection does not change an area."), [f"Eq({S(s)}+{S(v)}, {a*b})", f"Eq({'+'.join(S(Q((q[0] + r[0]) * (r[1] - q[1]), 2)) for q, r in zip(p, p[1:]))}, {S(v)})"], fig=gr(p, x=(0, 7), y=(0, 7)))


@H.kind("modelling", 3, [(6, 1, Q(3, 2)), (6, 2, 1), (9, 3, 4)])
def _(m, k, x1):
    # parabola y = m - x^2/k, perimeter P(x) = 4x + 2y = 2m + 2k - (2/k)(x - k)^2, greatest at x = k
    y = lambda x: Q(m) - Q(x) ** 2 / k
    v = 2 * m + 2 * k
    assert y(k) > 0 and y(x1) > 0 and x1 != k
    pw = {1: "x^2", 2: "\\frac{x^2}{2}", 3: "\\frac{x^2}{3}"}[k]
    f = f"y = {m} - {pw}"
    lead = {1: "2", 2: "", 3: "\\frac{2}{3}"}[k]
    c, d = float(x1), float(y(x1))
    P1 = f"4x + 2y = 4x + 2\\left({m} - {pw}\\right) = {v} - {lead}(x - {k})^2"
    X, Y = ((-6, 6), (-2, 7)) if m == 6 else ((-6, 6), (-2, 10))
    return P(f"Тэгш өнцөгтийн доод тал $x$ тэнхлэг дээр, дээд хоёр орой нь зурагт өгсөн ${f}$ парабол дээр байна. Зурагт ийм нэг тэгш өнцөгт бий. Ийм тэгш өнцөгтүүдийн периметрийн хамгийн их утгыг олоорой.", f"The base of a rectangle lies on the $x$-axis, and its two upper corners lie on the parabola ${f}$ in the figure, where one such rectangle is drawn. Find the greatest perimeter such a rectangle can have.",
             n(v), wr([(n(m + k), ("Энэ нь хагас периметр.", "That is half of the perimeter.")), (n(2 * m), ("Энэ тоо $x = 0$ үед гарна, тэнд тэгш өнцөгт байхгүй.", "That number comes from $x = 0$, where there is no rectangle.")), (n(2 * k + 2 * y(k)), ("Өргөнийг $x$ гэж авчээ. Өргөн нь $2x$.", "The width was taken as $x$, but it is $2x$.")), (n(2 * k * y(k)), ("Энэ нь талбай, периметр биш.", "That is the area, not the perimeter."))][:4 if k != 2 else 3] + [(n(4 + 2 * y(1)), ("Энэ нь $x = 1$ үеийн периметр. Үүнээс их утга бий.", "That is the perimeter at $x = 1$. There is a greater one."))] * (k == 2)),
             (f"Баруун дээд орой $(x,\\ y)$ гэвэл өргөн $2x$, өндөр $y$. Периметр ${P1}$. Иймд $x = {k}$ үед хамгийн их утга ${v}$ гарна.", f"Let the upper right corner be $(x,\\ y)$. The width is $2x$ and the height is $y$. The perimeter is ${P1}$. So the greatest value is ${v}$, at $x = {k}$."),
             ("Периметрийг баруун дээд оройн $x$-ээр илэрхийлээд бүтэн квадрат ялгаарай.", "Write the perimeter with the $x$ of the upper right corner and complete the square."), [f"Eq(expand(4*x+2*({m}-x**2/{k})), expand({v}-Rational(2,{k})*(x-{k})**2))", f"{S(y(k))} > 0"],
             fig=plane(x=X, y=Y, paths=curve(lambda t: m - t * t / k, X, Y) + [[(-c, 0), (-c, d), (c, d), (c, 0), (-c, 0)]]))


@H.kind("multi-step", 3, [("x + 4, & x < 0 \\\\ x^2, & x \\ge 0", 1, [-7, -3, 1], 0), ("x + 5, & x < 0 \\\\ 3x + 1, & x \\ge 0", 4, [-6, -4, 0], 1), ("-x, & x < 0 \\\\ x - 3, & x \\ge 0", 2, [-5, 1, 8], 2)])
def _(e, k, v, m):
    fn = [lambda x: x + 4 if x < 0 else x * x, lambda x: x + 5 if x < 0 else 3 * x + 1, lambda x: -x if x < 0 else x - 3][m]
    assert [Q(i, 6) for i in range(-90, 91) if fn(fn(Q(i, 6))) == k] == v
    u = [i for i in range(-30, 31) if fn(i) == k]
    assert len(u) == 2
    by = {t: [x for x in v if fn(x) == t] for t in u}
    ex = " ".join(f"$f(x) = {t}$: {xs(*by[t])}." for t in u)
    ck = [["Eq((-7+4)+4, 1)", "Eq((-3+4)**2, 1)", "Eq((1**2)**2, 1)"], ["Eq((-6+5)+5, 4)", "Eq(3*(-4+5)+1, 4)", "Eq(3*(3*0+1)+1, 4)"], ["Eq(5-3, 2)", "Eq(-(1-3), 2)", "Eq((8-3)-3, 2)"]][m]
    return P(f"$f(x) = \\begin{{cases}} {e} \\end{{cases}}$ бол $f(f(x)) = {k}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Let $f(x) = \\begin{{cases}} {e} \\end{{cases}}$. Find all solutions of $f(f(x)) = {k}$.",
             xs(*v), wr([(xs(*u), (f"Эдгээр нь $f(x) = {k}$ тэгшитгэлийн шийд. Гадаад $f$-ийг л буцаажээ.", f"Those solve $f(x) = {k}$. Only the outer $f$ was undone.")), (xs(*by[u[1]]), (f"$f(x) = {u[0]}$ байх тохиолдлыг орхижээ.", f"The case $f(x) = {u[0]}$ was left out.")), (xs(*by[u[0]]), (f"$f(x) = {u[1]}$ байх тохиолдлыг орхижээ.", f"The case $f(x) = {u[1]}$ was left out."))] + [(xs(-7, -3, -1, 1), ("$x = -1$ нь $x \\ge 0$ нөхцөлийг хангахгүй.", "$x = -1$ does not satisfy $x \\ge 0$."))] * (m == 0)),
             (f"$f(u) = {k}$ бол $u = {u[0]}$ эсвэл $u = {u[1]}$. {ex}", f"$f(u) = {k}$ gives $u = {u[0]}$ or $u = {u[1]}$. {ex}"),
             ("$u = f(x)$ гэж тэмдэглээрэй. Мөр бүрийн нөхцөлийг шалгахаа бүү мартаарай.", "Write $u = f(x)$. Do not forget to check the condition of each line."), ck)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Функцийн чанарыг ашиглаж, томьёо нь мэдэгдэхгүй үед ч бодно.", "Use the properties of a function, even when its rule is not known."),
         ("Давталт, тэгш хэм, хамгийн их ба бага утгын тухай хүнд бодлого бодох.", "Solve hard problems about repetition, symmetry and extreme values."),
         ("Эхний хэдэн утгыг бичиж, зүй тогтлыг ажиглаад, дараа нь тайлбарлана.", "Write the first few values, look for a pattern, then explain it."))


@Z.kind("multi-step", 3, [(2, 1, 3, 2029, 3), (3, 2, 7, 106, 4), (5, 3, 4, 33, 3)])
def _(c, a, v, N, near):
    # odd, and symmetric about x = c: f(x + 2c) = -f(x), period 4c. Model: v sin(pi x/2c) / sin(pi a/2c)
    T = 4 * c
    model = lambda x: v * sp.sin(sp.pi * sp.Rational(x, 2 * c)) / sp.sin(sp.pi * sp.Rational(a, 2 * c))
    f0 = float(model(N))
    R = round(f0)
    assert abs(f0 - R) < 1e-9 and abs(R) == v
    q, rem = divmod(N, T)
    base = rem - 2 * c
    assert 0 < base <= 2 * c and base in (a, 2 * c - a)
    chain = f"f({N}) = f({rem}) = -f({base}) = " + (f"{R}" if base == a else f"-f({a}) = {R}")
    return P(f"$f$ сондгой функц бөгөөд бүх бодит $x$-д $f({c} + x) = f({c} - x)$. $f({a}) = {v}$ бол $f({N})${e_(N, 'acc')} олоорой.", f"$f$ is an odd function, and $f({c} + x) = f({c} - x)$ for every real $x$. If $f({a}) = {v}$, find $f({N})$.",
             n(R), wr([(n(-R), ("Тэмдэг хэдэн удаа солигдохыг дахин тоолоорой.", "Count again how many times the sign changes.")), (n(0), (f"$f({2*c}) = 0$ боловч ${N}$ нь {W(2*c, 'dat')} хуваагдахгүй.", f"$f({2*c}) = 0$, but ${N}$ is not divisible by ${2*c}$.")), (n(Q(v * N, a)), ("$f$-ийг шугаман гэж үзжээ. Шугаман функц өгсөн хоёр дахь нөхцөлийг хангахгүй.", "$f$ was taken as linear. A linear function does not satisfy the second condition."))]),
             (f"$x$-ийн оронд $x + {c}$ тавьбал $f(x + {2*c}) = f(-x) = -f(x)$. Дахин хэрэглэвэл $f(x + {T}) = f(x)$. ${N} = {q} \\cdot {T} + {rem}$ тул ${chain}$.", f"Put $x + {c}$ in place of $x$: $f(x + {2*c}) = f(-x) = -f(x)$. Using this twice, $f(x + {T}) = f(x)$. Since ${N} = {q} \\cdot {T} + {rem}$, ${chain}$."),
             (f"Хоёр нөхцөлийг хослуулж $f(x + {2*c})${e_(2*c, 'acc')} $f(x)$-ээр илэрхийлээрэй.", f"Combine the two conditions to write $f(x + {2*c})$ in terms of $f(x)$."), [f"Eq({N}, {q}*{T}+{rem})", f"Eq({rem}-{2*c}, {base})", f"abs(N({v}*sin(pi*{N}/{2*c})/sin(pi*{a}/{2*c}))-({R})) < 0.000001"])


@Z.kind("multi-step", 3, [(4, -9), (9, 16), (3, -10)])
def _(m, c):
    v = -c // (m - 1)
    assert m * v + c == v
    e, et = lin(m, c), lin(m, c, "t")
    calc = f"{m} \\cdot {neg(v)} {sg(c)} = {v}"
    return P(f"Бүх бодит $x$-д $f(f(x)) = {e}$. $f({v})${e_(v, 'acc')} олоорой.", f"$f(f(x)) = {e}$ for every real $x$. Find $f({v})$.",
             n(v), wr([(n(c), ("Энэ нь $f(f(0))$.", "That is $f(f(0))$.")), (n(m * v), ("Сул гишүүнийг мартжээ, бас энэ нь $f$-ийн биш, давхар функцийн томьёо.", "The constant was forgotten, and that rule belongs to the composition, not to $f$.")), (n(Q(v, 2)), (f"$f(f({v})) = {v}$ гэдгээс $f({v})$ нь {W(v, 'gen')} тал гэж гарахгүй.", f"From $f(f({v})) = {v}$ it does not follow that $f({v})$ is half of ${v}$."))]),
             (f"$t = f({v})$ гэе. $f(t) = f(f({v})) = {calc}$. Иймд $f(f(t)) = f({v}) = t$. Нөгөө талаас $f(f(t)) = {et}$. $t = {et}$ тэгшитгэлээс $t = {v}$.", f"Let $t = f({v})$. Then $f(t) = f(f({v})) = {calc}$. So $f(f(t)) = f({v}) = t$. On the other hand $f(f(t)) = {et}$. From $t = {et}$ we get $t = {v}$."),
             (f"$t = f({v})$ гэж тэмдэглээд $f(f(t))$-г хоёр аргаар бичээрэй.", f"Write $t = f({v})$ and find $f(f(t))$ in two ways."), [f"Eq({m}*({v})+({c}), {v})", f"Eq(solve({m}*x+({c})-x, x)[0], {v})"])


@Z.kind("multi-step", 3, [(2, 10), (-1, 1), (-7, 11)])
def _(a, b):
    d = b - a
    lo, hi, both = {8: ("2\\sqrt{2}", "4", "4\\sqrt{2}"), 2: ("\\sqrt{2}", "2", "2\\sqrt{2}"), 18: ("3\\sqrt{2}", "6", "6\\sqrt{2}")}[d]
    f = f"\\sqrt{{x {sg(-a)}}} + \\sqrt{{{b} - x}}"
    J = lambda u, v: f"${u} \\le y \\le {v}$"
    num = [(d * i / 2000) ** .5 + (d * (2000 - i) / 2000) ** .5 for i in range(2001)]
    assert abs(min(num) - d ** .5) < 1e-6 and abs(max(num) - (2 * d) ** .5) < 1e-6
    py = lambda t: t.replace("\\sqrt{2}", "*sqrt(2)").lstrip("*")
    h = d // 2
    return P(f"$f(x) = {f}$ функцийн утгын мужийг $y$-ийн давхар тэнцэтгэл бишээр бичээрэй. Захын утгуудыг хураангуй язгуур хэлбэрээр эсвэл бүхэл тоогоор өгнө.", f"Write the range of $f(x) = {f}$ as a double inequality in $y$. Give each end value as a simplified root or a whole number.",
             J(lo, hi), wr([(J(0, hi), ("Хоёр язгуур зэрэг тэг болж чадахгүй.", "The two roots cannot be zero at the same time.")), (J(lo, both), ("Хоёр язгуур хамгийн их утгандаа нэг $x$ дээр зэрэг хүрэхгүй.", "The two roots do not reach their greatest values at the same $x$.")), (J(d, 2 * d), ("Энэ нь $y^2$-ын муж. Язгуур авах үлджээ.", "That is the range of $y^2$. The root is still to be taken."))]),
             (f"$y \\ge 0$ ба $y^2 = {d} + 2\\sqrt{{(x {sg(-a)})({b} - x)}}$. Язгуур доторх үржвэр мужийн хоёр захад $0$, дунд нь $x = {(a+b)//2}$ үед хамгийн их, ${h} \\cdot {h} = {h*h}$. Иймд ${d} \\le y^2 \\le {2*d}$, {J(lo, hi)}.", f"$y \\ge 0$ and $y^2 = {d} + 2\\sqrt{{(x {sg(-a)})({b} - x)}}$. The product under the root is $0$ at both ends of the domain and greatest in the middle, at $x = {(a+b)//2}$, where it is ${h} \\cdot {h} = {h*h}$. So ${d} \\le y^2 \\le {2*d}$ and {J(lo, hi)}."),
             ("$y$-ийг квадрат зэрэгт дэвшүүлээд үлдсэн язгуурыг судлаарай.", "Square $y$ and study the root that is left."), [f"Eq(sqrt({d}), {py(lo)})", f"Eq(2*sqrt({h}), {hi})", f"Eq({d}+2*{h}, {2*d})"])


@Z.kind("multi-step", 3, [(Q(1), Q(1, 10)), (Q(1, 2), Q(1, 12)), (Q(2), Q(2, 21))])
def _(s, t):
    i2, o2 = 1 / s ** 2, 1 / t ** 2
    N = o2 - i2
    x = float(s)
    for _i in range(int(N)):
        x = x / (1 + x * x) ** .5
    assert N.q == 1 and abs(x - float(t)) < 1e-9
    second = (n(o2), ("Эхний тооны $\\frac{1}{x^2}$ утгыг хасаагүй байна.", "The value of $\\frac{1}{x^2}$ for the first number was not subtracted.")) if o2.q == 1 else (n(N - 1), ("Сүүлийн орлуулалтыг тоолоогүй байна.", "The last substitution was not counted."))
    return P(f"$f(x) = \\frac{{x}}{{\\sqrt{{1 + x^2}}}}$. ${rat(s)}$ гэсэн тооноос эхэлж, гарсан утга бүрийг $f$-д дахин орлуулна. Нийт хэдэн удаа орлуулахад ${rat(t)}$ гарах вэ?", f"$f(x) = \\frac{{x}}{{\\sqrt{{1 + x^2}}}}$. Start with ${rat(s)}$ and put each result back into $f$. How many substitutions does it take to reach ${rat(t)}$?",
             n(N), wr([second, (n(N + 1) if N + 1 != o2 else n(N - 1), ("Эхний тоог өөрийг нь орлуулалт гэж тоолжээ.", "The starting number itself was counted as a substitution.") if N + 1 != o2 else ("Сүүлийн орлуулалтыг тоолоогүй байна.", "The last substitution was not counted.")), (n(1 / t), ("$\\frac{1}{x}$ биш, $\\frac{1}{x^2}$ нь жигд нэмэгдэнэ.", "It is $\\frac{1}{x^2}$, not $\\frac{1}{x}$, that grows in equal steps."))]),
             (f"$y = f(x)$ бол $\\frac{{1}}{{y^2}} = \\frac{{1 + x^2}}{{x^2}} = \\frac{{1}}{{x^2}} + 1$. Нэг орлуулалтаар $\\frac{{1}}{{x^2}}$ яг $1$-ээр нэмэгдэнэ. Эхэнд ${rat(i2)}$, төгсгөлд ${rat(o2)}$ тул ${rat(o2)} - {rat(i2)} = {rat(N)}$ удаа.", f"If $y = f(x)$, then $\\frac{{1}}{{y^2}} = \\frac{{1 + x^2}}{{x^2}} = \\frac{{1}}{{x^2}} + 1$. One substitution adds exactly $1$ to $\\frac{{1}}{{x^2}}$. It is ${rat(i2)}$ at the start and ${rat(o2)}$ at the end, so ${rat(o2)} - {rat(i2)} = {rat(N)}$ substitutions."),
             ("$\\frac{1}{x^2}$ нэг орлуулалтын дараа яаж өөрчлөгдөх вэ?", "How does $\\frac{1}{x^2}$ change after one substitution?"), [f"Eq(1/({S(t)})**2-1/({S(s)})**2, {S(N)})"])


PARTS = [A, B, C, D, E, F_, G, H, Z]
