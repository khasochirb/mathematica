# -*- coding: utf-8 -*-
"""Integrated Math 3 · Function Families & Inverses.

Skill: move, stretch and reflect the graph of any family, use even and odd
symmetry, put one function into another and undo a function, in figures, tables
and stories.
What goes wrong: an inside change is read the way it is written, a stretch and a
shift are swapped, one matching pair is taken as proof of symmetry, f(g(x)) is
worked from the left, f^-1 is read as 1/f, steps are undone in the same order.
Can do it: say what a change keeps and what it moves, compose and undo functions
without a formula, count and test with small cases, and join them with lengths,
angles, areas, sequences and data.
"""
from collections import deque
from itertools import permutations, product
from math import atan2, cbrt, cos, degrees, floor, hypot, log2, pi, radians, sin, sqrt, tan

import sympy as sp

from bank_kit import F, P, Part, Q, W, ang, arc, boxplots, circle, curve, geo_fig, lin, nline, note, plane, polygon, pt, rat, seg, sg, table
from graph_kit import ellipse, two

UNIT, PREFIX = "function-families-and-inverses", "im3-fa"
TITLE = ("Функцийн гэр бүл ба урвуу функц", "Function Families & Inverses")
BLURB = ("Бүх гэр бүлийн графикийн хувиргалт, тэгш ба сондгой функц, давхар функц, урвуу функц.",
         "Transforming the graphs of every family, even and odd functions, composition, and inverse functions.")
MASTERY = {
    "skill": ("Функцийн графикийг хувиргаж, тэгш хэмийг нь ашиглаж, функцүүдийг давхарлаж, урвууг нь олно.",
              "Transform graphs, use their symmetry, compose functions and find inverses."),
    "mistakes": [
        ("Хаалт доторх шилжилтийг тэмдгээр нь шууд унших.", "Reading a shift inside the brackets by its sign."),
        ("Сунгалт, шилжилтийн дарааллыг солих.", "Swapping the order of a stretch and a shift."),
        ("Нэг хос утга таарсан учраас функцийг тэгш эсвэл сондгой гэж дүгнэх.", "Calling a function even or odd because one pair of values matches."),
        ("$f(g(x))$-ийг $f$-ээс эхэлж бодох, эсвэл үржвэр гэж унших.", "Working $f(g(x))$ from $f$, or reading it as a product."),
        ("$f^{-1}(x)$-ийг $\\frac{1}{f(x)}$ гэж унших.", "Reading $f^{-1}(x)$ as $\\frac{1}{f(x)}$."),
        ("Алхмуудыг буцаахдаа дарааллыг нь эргүүлэхээ мартах.", "Undoing the steps without reversing their order."),
    ],
    "canDo": ("Хувиргалт юуг хадгалж, юуг өөрчлөхийг хэлж, томьёо нь мэдэгдэхгүй функцийг ч давхарлаж, буцааж, урт, өнцөг, талбай, дараалал, өгөгдөлтэй холбоно.",
              "Say what a change keeps and what it moves, compose and undo functions even without a formula, and join them with lengths, angles, areas, sequences and data."),
}


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${sx(v)}$"


def sx(v):
    if isinstance(v, str):
        return v
    v = sp.sympify(v)
    return rat(v) if v.is_Rational else sp.latex(v).replace(" ", "")


def w(v, tag, mn, en):
    return (v if isinstance(v, (str, tuple)) else n(v), tag, (mn, en))


def ls(xs):
    return ", ".join(f"${x}$" for x in xs)


def near(a, b):
    assert abs(float(a) - float(b)) < 1e-6, (float(a), float(b))


def mv(h, x="x"):
    """x moved h to the right: x - h."""
    return x if h == 0 else f"{x} {sg(-h)}"


def end(k):
    return "" if k == 0 else f" {sg(k)}"


def cf(a, t):
    """a times t as printed."""
    return {1: t, -1: "-" + t}.get(a, f"{rat(a)}{t}")


def rows(items, h1, h2):
    return tuple(table((h1[k], h2[k]), [(f"${i + 1}$", t[k] if isinstance(t, tuple) else t) for i, t in enumerate(items)]) for k in (0, 1))


NUM = ("Дугаар", "Number")


def sf(v, case):
    """Only the Mongolian ending of the last number of an expression."""
    return W(abs(int(v)), case).split("-")[-1]


def sketch(x, y, curves=(), pts=None, objs=(), show="", texts=(), height=200):
    """Axes without a grid, drawn to scale. curves: (f, lo, hi, colour). texts: (x, y, text)."""
    p, o = dict(pts or {}), []
    if x:
        p |= {"x0": (x[0], 0), "x1": (x[1], 0), "y0": (0, y[0]), "y1": (0, y[1])}
        t = max(x[1] - x[0], y[1] - y[0]) * .06
        o += [seg("x0", "x1"), seg("y0", "y1")]
        texts = [(x[1] + t, 0, "x"), (0, y[1] + t, "y"), *texts]
    for j, (f, a, b, col) in enumerate(curves):
        ids = []
        for i in range(41):
            u = a + (b - a) * i / 40
            p[f"c{j}_{i}"] = (u, f(u))
            ids.append(f"c{j}_{i}")
        o.append(polygon(*ids, *ids[-2:0:-1], color=col))
    o += list(objs)
    for j, (a, b, s) in enumerate(texts):
        p[f"t{j}"] = (a, b)
        o.append(note(f"t{j}", s))
    return geo_fig(p, o, show=list(show), height=height)


def line_through(a, b):
    m = Q(b[1] - a[1], b[0] - a[0])
    return m, a[1] - m * a[0]


BL = "blue"
OR = "accent"
ASN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
HOW = ("Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурвын нэгээр хариулаарай.",
       "How often is this true? Answer with one of these three: always, sometimes, never.")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Бүх гэр бүлийн график шилжинэ", "Every family can be shifted"),
         ("$f(x - h) + k$ графикийг баруун тийш $h$, дээш $k$ нэгж шилжүүлнэ. Сөрөг тоо эсрэг зүг рүү шилжүүлнэ.", "$f(x - h) + k$ moves the graph $h$ units right and $k$ units up. Negative numbers move it the other way."),
         ("Шилжилтийг зай, хугацаа, нийлбэр, тэгшитгэлтэй холбож, томьёог нь бичих.", "Tie shifts to distance, time, sums and equations, and write the formula."),
         ("Нэг тод цэгийг мөрдөнө: булан, эхлэл, асимптотуудын огтлолцол.", "Follow one clear point: a corner, a start, the meeting point of the asymptotes."))

GX = GY = (-8, 8)


@A.kind("figure", 1, [((4, 3), 10), ((-3, 4), 10), ((4, -3), 15)])
def _(p, t):
    d = int(hypot(*p))
    h, k = Q(p[0] * t, d), Q(p[1] * t, d)
    f = lambda h, k: f"y = |{mv(h)}|{end(k)}"
    assert h * h + k * k == t * t
    r = 7.9 / max(abs(p[0]), abs(p[1]))
    return P(f"Зурагт $y = |x|$ функцийн график (улбар шар) эргэхгүйгээр шилжинэ. Булан нь $O$ цэгээс $OP$ цацрагаар (цэнхэр) секунд бүрд $1$ нэгж зам туулна. ${t}$ секундийн дараах графикийн тэгшитгэлийг бичээрэй.",
             f"In the figure the graph of $y = |x|$ (orange) moves without turning. Its corner goes from $O$ along the ray $OP$ (blue) and covers $1$ unit every second. Write the equation of the graph after ${t}$ seconds.",
             f"${f(h, k)}$",
             [w(f"${f(-h, k)}$", "inside-sign", f"Баруун, зүүн зүг солигджээ. Булан дээр абсолют утгын тэмдгийн доторх илэрхийлэл тэг болох ёстой, энд $x = {rat(h)}$.", f"Left and right are swapped. At the corner the expression inside must be zero, and that is at $x = {rat(h)}$."),
              w(f"${f(p[0], p[1])}$", "stops-at-p", f"Булан $P$ цэгт ${d}$ секундийн дараа очно. Хугацаа ${t}$ секунд.", f"The corner reaches $P$ after ${d}$ seconds. The time is ${t}$ seconds."),
              w(f"${f(p[0] * t, p[1] * t)}$", "coordinates-for-length", f"$P$-ийн координатыг ${t}$-аар үржүүлжээ. $OP = {d}$ нэгж замыг нэг секундэд туулна гэж үзсэнтэй адил.", f"The coordinates of $P$ were multiplied by ${t}$, as if the corner covered all ${d}$ units of $OP$ in one second.")],
             (f"$OP = {d}$ тул ${t}$ секундэд булан $O$-оос ${t}$ нэгж холдож, $P$ цэгээс ${rat(Q(t, d))}$ дахин хол очно. Булан ${pt(h, k)}$ цэг дээр байна. Иймд ${f(h, k)}$.",
              f"$OP = {d}$, so in ${t}$ seconds the corner goes ${t}$ units from $O$, which is ${rat(Q(t, d))}$ times as far as $P$. The corner is at ${pt(h, k)}$, so ${f(h, k)}$."),
             ("$OP$ хэрчмийн уртыг Пифагорын теоремоор олоод, булан хаана хүрснийг тогтоогоорой.", "Find the length $OP$ with the Pythagorean theorem and then the point the corner has reached."),
             [f"Eq(({h})**2 + ({k})**2, {t}**2)", f"Eq({h}*{p[1]}, {k}*{p[0]})"],
             fig=plane(x=GX, y=GY, points=[(0, 0, "O"), (*p, "P")], **two(curve(abs, GX, GY), [[(0, 0), (round(p[0] * r, 3), round(p[1] * r, 3))]])))


FAM = {
    "abs": (lambda t: f"|{t}|", abs),
    "root": (lambda t: f"\\sqrt{{{t}}}", lambda u: sqrt(u) if u >= 0 else None),
    "sq": (lambda t: f"-({t})^2" if " " in t else f"-{t}^2", lambda u: -u * u),
}


@A.kind("figure", 2, [("abs", 5, 2, 3, -1), ("root", -4, -2, -1, 1), ("sq", 1, 4, -2, 1)])
def _(fam, h, k, p, q):
    tx, fn = FAM[fam]
    f = lambda h, k, v="u", y="v": f"{y} = {tx(mv(h, v))}{end(k)}"
    G = lambda x: None if fn(x - h) is None else fn(x - h) + k
    x0 = h + 1
    assert G(x0) == q + fn((x0 - p) - (h - p)) + (k - q)
    c = curve(G, (-6, 8), (-6, 8), 112)
    return P(f"Зурагт ${f(h, k, 'x', 'y')}$ функцийн графикийг өгчээ. Цэнхэр тасархай шулуунууд нь $N$ цэгт эхтэй шинэ тэнхлэгүүд: $u$ тэнхлэг баруун тийш, $v$ тэнхлэг дээш чиглэнэ. Нэгж нь хэвээр. Энэ графикийн тэгшитгэлийг шинэ координатаар, $v$-г $u$-ээр илэрхийлж бичээрэй.",
             f"The figure shows the graph of ${f(h, k, 'x', 'y')}$. The blue dashed lines are new axes with their origin at $N$: the $u$-axis points right and the $v$-axis points up. The unit stays the same. Write the equation of this graph in the new coordinates, with $v$ in terms of $u$.",
             f"${f(h - p, k - q)}$",
             [w(f"${f(h + p, k + q)}$", "axes-moved-like-graph", "Графикийг $N$ рүү шилжүүлсэн мэт бодсон байна. Энд график хөдлөөгүй, тэнхлэгүүд шилжсэн.", "This treats the graph as if it had moved with $N$. Here the graph stays and the axes move."),
              w(f"${f(h - p, k + q)}$", "vertical-sign", "Босоо чиглэлийн тоо буруу. Графикийн нэг цэг $N$-ээс хэдэн нэгж дээр эсвэл доор байгааг тоолоорой.", "The vertical number is wrong. Count how far a point of the graph is above or below $N$."),
              w(f"${f(p - h, k - q)}$", "inside-sign", "Хэвтээ чиглэлийн тэмдэг эсрэг байна.", "The horizontal sign is reversed.")],
             (f"$N{pt(p, q)}$ тул $x = u {sg(p)}$, $y = v {sg(q)}$. Графикийн ${pt(h, k)}$ цэг шинэ координатаар ${pt(h - p, k - q)}$ болно. Иймд ${f(h - p, k - q)}$.",
              f"$N{pt(p, q)}$, so $x = u {sg(p)}$ and $y = v {sg(q)}$. The point ${pt(h, k)}$ of the graph has the new coordinates ${pt(h - p, k - q)}$. So ${f(h - p, k - q)}$."),
             ("Графикийн онцгой цэг $N$-ээс хэдэн нэгж баруун эсвэл зүүн, дээр эсвэл доор байна вэ?", "How many units right or left of $N$, and above or below it, is the special point of the graph?"),
             [f"Eq({h - p} + {p}, {h})", f"Eq({k - q} + {q}, {k})"],
             fig=plane(x=(-6, 8), y=(-6, 8), points=[(p, q, "N")], paths=c + [[(p, y), (p, y + .5)] for y in range(-6, 8)] + [[(x, q), (x + .5, q)] for x in range(-6, 8)], blue=list(range(len(c), len(c) + 28))))


@A.kind("figure", 2, [((4, 8), 16, True), ((4, 4), 16, False), ((9, 6), 36, True)])
def _(p, X, high):
    a, b, c = Q(p[1]) / sp.sqrt(p[0]), Q(p[1], p[0]), Q(p[1], p[0] ** 2)
    v = {"root": a * sp.sqrt(X), "line": b * X, "sq": c * X * X}
    assert a * sp.sqrt(1) > b > c
    key, opp = ("root", "sq") if high else ("sq", "root")
    ans = v[key]
    gx, gy = ((0, 8), (0, p[1] + 2)) if p[0] == 4 else ((0, 12), (0, 12))
    pa = sum([curve(lambda x, g=g: float(g(x)), gx, gy) for g in (lambda x: float(a) * sqrt(x), lambda x: float(b) * x, lambda x: float(c) * x * x)], [])
    nm = {"root": f"y = {cf(a, chr(92) + 'sqrt{x}')}", "sq": f"y = {cf(c, 'x^2')}"}
    wh = ("дээр", "highest") if high else ("доор", "lowest")
    return P(f"Зурагт $y = a\\sqrt{{x}}$, $y = bx$, $y = cx^2$ гурван функцийн графикийг нэрийг нь бичилгүй зуржээ. Гурвуулаа $P$ цэгийг дайрна. $0 < x < {p[0]}$ үед хамгийн {wh[0]} байгаа графикийн функц $x = {X}$ үед ямар утгатай вэ?",
             f"The figure shows the graphs of $y = a\\sqrt{{x}}$, $y = bx$ and $y = cx^2$ without their names. All three pass through $P$. Take the function whose graph is the {wh[1]} for $0 < x < {p[0]}$. What is its value at $x = {X}$?",
             n(ans),
             [w(v["line"], "line", "Энэ бол $y = bx$ шулууны утга.", "That is the value of the line $y = bx$."),
              w(v[opp], "order-after-p", "$P$-ийн баруун талын дарааллыг ашиглажээ. $P$-ийн зүүн талд дараалал эсрэгээр байна.", "This uses the order to the right of $P$. To the left of $P$ the order is the other way round."),
              w(p[1], "value-at-p", "Энэ бол $P$ цэгийн $y$ координат.", "That is the $y$-coordinate of $P$.")],
             ((f"$0 < x < {p[0]}$ үед хамгийн дээр $y = a\\sqrt{{x}}$ график байна." if high else f"$0 < x < {p[0]}$ үед хамгийн доор $y = cx^2$ график байна.") + f" $P{pt(*p)}$ цэгийг орлуулбал ${nm[key]}$. $x = {X}$ үед $y = {rat(ans)}$.",
              (f"For $0 < x < {p[0]}$ the graph of $y = a\\sqrt{{x}}$ is the highest." if high else f"For $0 < x < {p[0]}$ the graph of $y = cx^2$ is the lowest.") + f" Substituting $P{pt(*p)}$ gives ${nm[key]}$. At $x = {X}$ we get $y = {rat(ans)}$."),
             ("Аль график шулуун, аль нь дээш, аль нь хажуу тийш нугарч байгааг хараарай. Дараа нь $P$-ээс коэффициентийг олоорой.", "See which graph is straight and how the other two bend. Then use $P$ to find the coefficient."),
             [f"Eq({'sqrt(' + str(X) + ')*' + str(p[1]) + '/sqrt(' + str(p[0]) + ')' if high else f'Rational({p[1]},{p[0] ** 2})*{X}**2'}, {ans})"],
             fig=plane(x=gx, y=gy, paths=pa, points=[(*p, "P")]))


@A.kind("multi-step", 2, [(10, 40, 3, 2), (8, 50, -2, -3), (12, 30, 5, 4)])
def _(N, s, h, k):
    ans = s + N * k
    vals = [3 * i - 7 for i in range(1, N)]
    vals.append(s - sum(vals))
    f = dict(zip(range(1, N + 1), vals))
    assert sum(f[x - h] + k for x in range(1 + h, N + h + 1)) == ans
    return P(f"$f(1) + f(2) + \\ldots + f({N}) = {s}$ ба $g(x) = f({mv(h)}){end(k)}$. $g({1 + h}) + g({2 + h}) + \\ldots + g({N + h})$ нийлбэрийг олоорой.",
             f"$f(1) + f(2) + \\ldots + f({N}) = {s}$ and $g(x) = f({mv(h)}){end(k)}$. Find the sum $g({1 + h}) + g({2 + h}) + \\ldots + g({N + h})$.",
             n(ans),
             [w(s + k, "shift-once", f"${rat(k)}$ нь ганц нэмэгдэхүүнд биш, нийлбэрийн бүх нэмэгдэхүүнд нэмэгдэнэ.", f"${rat(k)}$ is added to every term of the sum, not only once."),
              w(s, "outside-forgotten", "Гаднах тоо бүх утгыг өөрчилдөг. Түүнийг тооцоогүй байна.", "The number outside changes every value. It has been left out."),
              w(s + (N - 1) * k, "off-by-one", f"Нийлбэрт ${N - 1}$ биш, ${N}$ нэмэгдэхүүн бий.", f"The sum has ${N}$ terms, not ${N - 1}$.")],
             (f"$g({1 + h}) = f(1){end(k)}$, $g({2 + h}) = f(2){end(k)}$ гэх мэтээр $f$-ийн яг тэр ${N}$ утга гарч ирнэ. Утга бүрд ${rat(k)}$ нэмэгдсэн тул нийлбэр ${s} + {N} \\cdot {'(' + str(k) + ')' if k < 0 else k} = {ans}$.",
              f"$g({1 + h}) = f(1){end(k)}$, $g({2 + h}) = f(2){end(k)}$ and so on, so the same ${N}$ values of $f$ appear. ${rat(k)}$ is added to each, and the sum is ${s} + {N} \\cdot {'(' + str(k) + ')' if k < 0 else k} = {ans}$."),
             (f"$g({1 + h})$-ийг $f$-ээр бичээрэй. Хамгийн сүүлийн нэмэгдэхүүнийг ч бас бичээрэй.", f"Write $g({1 + h})$ in terms of $f$. Do the same with the last term."),
             [f"Eq({s} + {N}*({k}), {ans})"])


@A.kind("multi-step", 2, [(2, 3), (-3, 2), (4, -1)])
def _(h, k):
    b = 1 - h * k
    x = sp.symbols("x")
    assert sp.simplify((k * x + b) / (x - h) - (k + 1 / (x - h))) == 0
    top = lin(k, b) if k > 0 else f"{b} - x"
    return P(f"$y = {F(top, mv(h))}$ функцийн график нь $y = {F(1, 'x')}$ функцийн графикийг баруун тийш $h$, дээш $k$ нэгж шилжүүлэхэд гарна. Зүүн эсвэл доош шилжвэл тоо нь сөрөг. $(h,\\ k)$ хосыг олоорой.",
             f"The graph of $y = {F(top, mv(h))}$ comes from the graph of $y = {F(1, 'x')}$ by a shift of $h$ units right and $k$ units up. The number is negative for a shift left or down. Find the pair $(h,\\ k)$.",
             f"${pt(h, k)}$",
             [w(f"${pt(-h, k)}$", "inside-sign", f"График $x = {h}$ шулууныг огтлохгүй, учир нь тэнд хуваарь тэг. $h$-ийн тэмдгийг шалгаарай.", f"The graph does not meet the line $x = {h}$, because the denominator is zero there. Check the sign of $h$."),
              w(f"${pt(k, h)}$", "swapped", "$h$ ба $k$ байраа сольжээ. $h$-ийг хуваариас нь уншина.", "$h$ and $k$ are swapped. $h$ is read from the denominator."),
              w(f"${pt(h, b)}$", "constant-of-top", f"${b}$ бол хүртвэрийн сул гишүүн. Хуваалтын бүхэл хэсгийг олоорой.", f"${b}$ is the constant term of the numerator. Find the whole part of the division.")],
             (f"Хүртвэрийг хуваарьтай нь холбоно: ${top} = {cf(Q(k), f'({mv(h)})')} + 1$. Иймд $y = {rat(k)} + {F(1, mv(h))}$, өөрөөр хэлбэл $h = {h}$, $k = {k}$.",
              f"Write the numerator with the denominator: ${top} = {cf(Q(k), f'({mv(h)})')} + 1$. So $y = {rat(k)} + {F(1, mv(h))}$, that is $h = {h}$ and $k = {k}$."),
             ("Хүртвэрийг хуваарьт хувааж, ногдвор ба үлдэгдлийг олоорой.", "Divide the numerator by the denominator and find the quotient and the remainder."),
             [f"Eq({k}*(7 - ({h})) + 1, {k}*7 + ({b}))"])


@A.kind("figure", 3, [(9, 1, 24, 4), (5, 1, 8, 1), (40, 4, 48, 8)])
def _(h, d, top, st):
    u = Q(h + d * d, 2 * d)  # sqrt x
    x = u * u
    assert u.q == 1 and u - d == sp.sqrt(x - h) and x > top
    gy = (0, 8 if h == 40 else 6)
    return P(f"Зурагт $y = \\sqrt{{x}}$ функцийн график (улбар шар) ба түүнийг баруун тийш ${h}$ нэгж шилжүүлсэн график (цэнхэр) байна. Ижил өндөрт тэдгээрийн хэвтээ зай үргэлж ${h}$, харин босоо зай нь баруун тийшээ багасна. Ямар $x$-д босоо зай яг ${d}$ нэгж болох вэ?",
             f"The figure shows the graph of $y = \\sqrt{{x}}$ (orange) and the same graph moved ${h}$ units right (blue). At equal heights the horizontal gap is always ${h}$, but the vertical gap shrinks to the right. At which $x$ is the vertical gap exactly ${d}$ {'unit' if d == 1 else 'units'}?",
             n(x),
             [w(u, "root-for-x", f"Энэ бол $\\sqrt{{x}}$. Асуусан нь $x$.", "That is $\\sqrt{x}$. The question asks for $x$."),
              w(h + d * d, "height-for-gap", f"Энд цэнхэр графикийн өндөр ${d}$ байна. Асуусан нь хоёр өндрийн ялгавар.", f"Here the height of the blue graph is ${d}$. The question asks for the difference of the two heights."),
              w((u - d) ** 2, "wrong-graph", f"Энэ бол $x - {h}$. Цэнхэр графикийн язгуур доорх тоо.", f"That is $x - {h}$, the number under the root of the blue graph.")],
             (f"$\\sqrt{{x}} - \\sqrt{{x - {h}}} = {d}$. $\\sqrt{{x - {h}}} = \\sqrt{{x}} - {d}$ гээд квадрат зэрэгт дэвшүүлбэл $x - {h} = x - {2 * d}\\sqrt{{x}} + {d * d}$. Эндээс $\\sqrt{{x}} = {u}$, $x = {x}$. Шалгалт: ${u} - \\sqrt{{{x - h}}} = {u} - {u - d} = {d}$.",
              f"$\\sqrt{{x}} - \\sqrt{{x - {h}}} = {d}$. Squaring $\\sqrt{{x - {h}}} = \\sqrt{{x}} - {d}$ gives $x - {h} = x - {2 * d}\\sqrt{{x}} + {d * d}$. So $\\sqrt{{x}} = {u}$ and $x = {x}$. Check: ${u} - \\sqrt{{{x - h}}} = {u} - {u - d} = {d}$."),
             ("Цэнхэр графикийн тэгшитгэлийг бичээд, хоёр өндрийн ялгаврыг өгсөн босоо зайтай тэнцүүлээрэй.", "Write the equation of the blue graph and set the difference of the two heights equal to the given vertical gap."),
             [f"Eq(sqrt({x}) - sqrt({x} - {h}), {d})"],
             fig=plane(x=(0, top), y=gy, xStep=st, yStep=4 if h == 40 else 2 if h == 9 else 1, **two(curve(lambda t: sqrt(t), (0, top), gy, 160), curve(lambda t: sqrt(t - h) if t >= h else None, (h, top), gy, 80))))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Сунгалт, шахалт, тэгш хэм", "Stretching, squeezing and reflecting"),
         ("$a \\cdot f(x)$ өндрийг $a$ дахин өөрчилнө. $f(bx)$, $b > 1$, графикийг $y$ тэнхлэг рүү $b$ дахин шахна.", "$a \\cdot f(x)$ multiplies the heights by $a$. $f(bx)$ with $b > 1$ squeezes the graph $b$ times towards the $y$-axis."),
         ("Сунгалт, тэгш хэмийн хувиргалт юуг хадгалж, юуг өөрчлөхийг өнцөг, урт, шулуунаар хэлэх.", "Say what a stretch or a reflection keeps and what it changes, with angles, lengths and lines."),
         ("Гадна талын үржүүлэгч $y$-г, доторх нь $x$-ийг өөрчилнө. Дараа нь зурагтай тулгана.", "A factor outside changes $y$, a factor inside changes $x$. Then compare with the figure."))

PROP = [(("тодорхойлогдох муж", "domain"), "-6 \\le x \\le 6"), (("утгын муж", "range"), "-2 \\le y \\le 5"), (("$f(x) = 0$ тэгшитгэлийн цорын ганц шийд", "the only solution of $f(x) = 0$"), "x = 4"),
        (("хамгийн өндөр цэгийн $x$ координат", "$x$-coordinate of the highest point"), "x = 2"), (("$x = 0$ үеийн утга", "value at $x = 0$"), "y = 3")]


@B.kind("compare", 1, [(3, 1, 0), (1, 1, 4), (1, 2, 0)])
def _(a, b, k):
    # (domain, range, zero, x of the highest point, value at 0) of a f(bx) + k; f = 0 only at 4, so f(x) + 4 has its zeros where f = -4: nowhere
    new = [(Q(-6, b), Q(6, b)), (a * -2 + k, a * 5 + k), Q(4, b) if k == 0 else None, Q(2, b), a * 3 + k]
    old = [(-6, 6), (-2, 5), 4, 2, 3]
    good = [i + 1 for i in range(5) if new[i] == old[i]]
    bad = [i + 1 for i in range(5) if new[i] != old[i]]
    g = f"y = {cf(a, 'f(' + cf(b, 'x') + ')')}{end(k)}"
    t = tuple(table((NUM[j], ("Чанар", "Property")[j], ("$f$-д", "For $f$")[j]), [(f"${i + 1}$", p[0][j], f"${p[1]}$") for i, p in enumerate(PROP)]) for j in (0, 1))
    why = {3: ("Гаднах $3$ зөвхөн өндрийг үржүүлнэ. $x$-тэй холбоотой $1$, $3$, $4$ дүгээр чанар хэвээр: $3 \\cdot 0 = 0$ тул тэг ч байрандаа үлдэнэ. Утгын муж $-6 \\le y \\le 15$, $x = 0$ үеийн утга $9$ болно.",
               "The $3$ outside multiplies the heights only. Properties $1$, $3$ and $4$ are about $x$ and stay: $3 \\cdot 0 = 0$, so the zero stays too. The range becomes $-6 \\le y \\le 15$ and the value at $x = 0$ becomes $9$."),
           1: ("График $4$ нэгж дээш шилжинэ. Тодорхойлогдох муж ба хамгийн өндөр цэгийн $x$ хэвээр. Утгын муж $2 \\le y \\le 9$ болж, тэг алга болно. $x = 0$ үеийн утга $7$.",
               "The graph moves $4$ units up. The domain and the $x$ of the highest point stay. The range becomes $2 \\le y \\le 9$, so the zero disappears. The value at $x = 0$ is $7$."),
           2: ("Доторх $2$ графикийг $y$ тэнхлэг рүү $2$ дахин шахна. Өндрүүд хэвээр тул утгын муж ба $x = 0$ үеийн утга өөрчлөгдөхгүй. Тодорхойлогдох муж $-3 \\le x \\le 3$, тэг $x = 2$, хамгийн өндөр цэг $x = 1$ болно.",
               "The $2$ inside squeezes the graph $2$ times towards the $y$-axis. The heights stay, so the range and the value at $x = 0$ do not change. The domain becomes $-3 \\le x \\le 3$, the zero $x = 2$, the highest point $x = 1$.")}[3 if a == 3 else b]
    return P(f"Хүснэгтэд $f$ функцийн таван чанарыг өгчээ. $y = f(x)$ графикийг ${g}$ график болгон хувиргав. Өөрчлөгдөөгүй үлдэх бүх чанарын дугаарыг бичээрэй.{t[0]}",
             f"The table gives five properties of a function $f$. The graph of $y = f(x)$ is changed into the graph of ${g}$. Write the numbers of all the properties that stay the same.{t[1]}",
             ls(good), [w(ls(bad), "opposite", "Эдгээр нь өөрчлөгдөх чанарууд.", "These are the properties that change."),
                        w(ls(sorted(good + bad[:1])), "one-too-many", f"${bad[0]}$ дүгээр чанарыг шалгаарай: тэр өөрчлөгдөнө.", f"Check property ${bad[0]}$: it changes."),
                        w(ls(good[:-1]), "one-missing", f"${good[-1]}$ дүгээр чанар ч бас хэвээр үлдэнэ.", f"Property ${good[-1]}$ stays the same too.")],
             why, ("Энэ хувиргалт цэгийн $x$-ийг өөрчлөх үү, $y$-г өөрчлөх үү?", "Does this change act on the $x$ or on the $y$ of a point?"),
             [f"Eq({a}*5 + {k}, {new[1][1]})", f"Eq({len(good)} + {len(bad)}, 5)"])


@B.kind("figure", 2, [(60, 1), (120, 1), (60, -1)])
def _(t, s):
    a = s / sp.tan(sp.pi * Q(t, 360))
    half = t // 2
    r = sp.sqrt(3)
    other = s * (r / 3 if t == 60 else r)
    L = 5.0
    e = (L * sin(radians(half)), s * L * cos(radians(half)))
    near(e[1] / e[0], float(a))
    pts = {"O": (0, 0), "A": (-e[0], e[1]), "B": e}
    y = (-1.5, 6) if s > 0 else (-6, 1.5)
    lx = lambda v: "\\sqrt{3}" if v == r else "-\\sqrt{3}" if v == -r else ("-" if v < 0 else "") + "\\frac{\\sqrt{3}}{3}"
    return P(f"Зурагт $y = a|x|$ функцийн графикийн булан дахь өнцөг ${t}^\\circ$ байна. Хоёр тэнхлэгийн нэгж тэнцүү. $a$-г олоорой. Хуваарьт язгуур үлдээхгүй.",
             f"In the figure the angle at the corner of the graph of $y = a|x|$ is ${t}^\\circ$. The units on the two axes are equal. Find $a$. Leave no root in the denominator.",
             f"${lx(a)}$",
             [w(f"${lx(other)}$", "ratio-upside-down", "Катетуудын харьцааг эсрэгээр авчээ. $a$ бол өндрийг хэвтээ зайд хуваасан харьцаа.", "The ratio of the legs is upside down. $a$ is the height divided by the horizontal distance."),
              w(f"${lx(-a)}$", "opening", "Тэмдгийг нь графикийн нээгдсэн зүгээр шалгаарай.", "Check the sign with the direction in which the graph opens."),
              w(f"${'-' if s < 0 else ''}\\frac{{\\sqrt{{3}}}}{{2}}$", "hypotenuse", "Катетыг гипотенузад хуваажээ. Хоёр катетын харьцаа хэрэгтэй.", "A leg was divided by the hypotenuse. The ratio of the two legs is needed.")],
             (f"$y$ тэнхлэг булангийн өнцгийг хагаслах тул график $y$ тэнхлэгтэй ${half}^\\circ$ өнцөг үүсгэнэ. $30^\\circ$, $60^\\circ$ өнцөгтэй тэгш өнцөгт гурвалжны катетуудын харьцаа $1 : \\sqrt{{3}}$. Өндрийг хэвтээ зайд хуваавал ${lx(abs(a))}$" + (". График дээш нээгдсэн тул" if s > 0 else ". График доош нээгдсэн тул") + f" $a = {lx(a)}$.",
              f"The $y$-axis halves the angle at the corner, so the graph makes ${half}^\\circ$ with the $y$-axis. In a right triangle with angles $30^\\circ$ and $60^\\circ$ the legs are as $1 : \\sqrt{{3}}$. Height divided by horizontal distance is ${lx(abs(a))}$" + (". The graph opens up, so" if s > 0 else ". The graph opens down, so") + f" $a = {lx(a)}$."),
             ("Графикийн нэг цэгээс $y$ тэнхлэгт перпендикуляр буулгаж, тэгш өнцөгт гурвалжин үүсгээрэй.", "Draw a perpendicular from a point of the graph to the $y$-axis to get a right triangle."),
             [f"Eq(tan(pi*Rational({90 - half},180))*{s}, {a})"],
             fig=sketch((-5, 5), y, pts=pts, objs=[seg("O", "A", color=OR), seg("O", "B", color=OR), ang("O", "A", "B")], texts=[(1.05 if t == 60 else 1.2, s * (3.6 if t == 60 else 1.5), f"{t}°")], height=190))


@B.kind("figure", 2, [(3, 4), (8, 6), (5, 12)])
def _(p, q):
    s = int(hypot(p, q))
    assert s * s == p * p + q * q
    big_ = max(p, q)
    gx, gy = (-p - 2, p + 2), (-2, q + 2)
    gx = (gx[0] - gx[0] % 2 * 1, gx[1] + gx[1] % 2)
    return P("Зурагт $y = f(x)$ функцийн график өгөгдөв. Энэ график ба $y = -f(x)$ функцийн график хамтдаа битүү дөрвөн өнцөгт үүсгэнэ. Тэр дөрвөн өнцөгтийн периметрийг олоорой.",
             "The figure shows the graph of $y = f(x)$. This graph and the graph of $y = -f(x)$ together enclose a quadrilateral. Find its perimeter.",
             n(4 * s), [w(2 * p * q, "area", "Энэ бол дөрвөн өнцөгтийн талбай.", "That is the area of the quadrilateral."),
                        w(2 * s + 2 * p, "triangle", "Энэ бол дээд гурвалжны периметр. $x$ тэнхлэг дээрх хэрчим дөрвөн өнцөгтийн тал биш, диагональ.", "That is the perimeter of the upper triangle. The segment on the $x$-axis is a diagonal, not a side."),
                        w(4 * (p + q), "legs", "Талыг катетуудын нийлбэр гэж үзжээ. Тал нь гипотенуз.", "This takes a side to be the sum of the legs. The side is the hypotenuse.")],
             (f"$y = -f(x)$ нь $x$ тэнхлэгийн хувьд толин дүрс тул хоёр график ромбо үүсгэнэ. Түүний диагоналиуд ${2 * p}$ ба ${2 * q}$. Тал нь $\\sqrt{{{p}^2 + {q}^2}} = {s}$, периметр $4 \\cdot {s} = {4 * s}$.",
              f"$y = -f(x)$ is the mirror image in the $x$-axis, so the two graphs form a rhombus. Its diagonals are ${2 * p}$ and ${2 * q}$. A side is $\\sqrt{{{p}^2 + {q}^2}} = {s}$ and the perimeter is $4 \\cdot {s} = {4 * s}$."),
             ("Толин дүрсийг нь нэмж зураарай. Дөрвөн тал нь тэнцүү юу?", "Add the mirror image. Are the four sides equal?"),
             [f"Eq(4*sqrt({p}**2 + {q}**2), {4 * s})"],
             fig=plane(x=gx, y=gy, **({'xStep': 2, 'yStep': 2} if p == 8 else {}), paths=[[(-p, 0), (0, q), (p, 0)]]))


POW = {"x^2": Q(2), "x^3": Q(3), "\\sqrt{x}": Q(1, 2), "\\frac{1}{x}": Q(-1)}


@B.kind("reverse", 2, [(4, 2), (2, 8), (3, 9)])
def _(p, q):
    hit = [k for k, e in POW.items() if sp.Integer(p) ** e == q]
    assert len(hit) == 1
    ok = hit[0]
    rest = [k for k in ("x^2", "x^3", "\\sqrt{x}", "\\frac{1}{x}") if k != ok]
    val = {k: sp.Integer(p) ** e for k, e in POW.items()}
    return P(f"$f(x)$ нь $x^2$, $x^3$, $\\sqrt{{x}}$, $\\frac{{1}}{{x}}$ дөрвийн нэг. $y = f(x)$ графикийг $y$ тэнхлэг рүү ${p}$ дахин шахахад гарсан график, босоо чиглэлд ${q}$ дахин сунгахад гарсан графиктай давхцав. $f(x)$-ийг бичээрэй.",
             f"$f(x)$ is one of the four $x^2$, $x^3$, $\\sqrt{{x}}$, $\\frac{{1}}{{x}}$. Squeezing the graph of $y = f(x)$ towards the $y$-axis ${p}$ times gives the same graph as stretching it ${q}$ times vertically. Write $f(x)$.",
             f"$f(x) = {ok}$",
             [w(f"$f(x) = {k}$", "other-family", f"Энэ гэр бүлд ${p}$ дахин шахах нь утгыг ${sp.latex(val[k])}$ дахин өөрчилнө.", f"In this family squeezing ${p}$ times multiplies the values by ${sp.latex(val[k])}$.") for k in rest],
             (f"Шахсан график $y = f({p}x)$, сунгасан нь $y = {q}f(x)$. $x = 1$ үед $f(1) = 1$ тул $f({p}) = {q}$ байх ёстой. Дөрвөөс зөвхөн $f(x) = {ok}$ үүнийг хангана, тэнцэл бусад $x$-д ч биелнэ.",
              f"The squeezed graph is $y = f({p}x)$ and the stretched one is $y = {q}f(x)$. At $x = 1$ we have $f(1) = 1$, so $f({p}) = {q}$. Of the four only $f(x) = {ok}$ does this, and the equality holds for the other $x$ too."),
             (f"$f({p}x) = {q}f(x)$ тэнцэтгэлд $x = 1$-ийг орлуулаарай.", f"Put $x = 1$ into $f({p}x) = {q}f(x)$."),
             [f"Eq({p}**Rational({POW[ok].p},{POW[ok].q}), {q})"])


@B.kind("figure", 3, [((1, 2), (4, 4), 3, 5, -.35), ((2, 1), (4, 3), 2, -4, -.8), ((-1, 4), (3, 2), -3, 2, .3)])
def _(p, q, a, h, c):
    m, b = line_through(p, q)
    T = -b / m
    p2, q2 = (p[0] + h, a * p[1]), (q[0] + h, a * q[1])
    m2, b2 = line_through(p2, q2)
    ans = -b2 / m2
    assert T.q == 1 and ans == T + h
    f = lambda x: float(m) * x + float(b) + c * (x - p[0]) * (x - q[0])
    g = f"y = {a}f({mv(h)})"
    lo, hi = min(p[0], q[0]) - 1, max(p[0], q[0]) + 1
    return P(f"Зурагт $y = f(x)$ функцийн график дээр $A$, $B$ цэгийг тэмдэглэв. Графикийг ${g}$ график болгон хувиргахад эдгээр цэг $A_1$, $B_1$ болно. $A_1B_1$ шулуун $x$ тэнхлэгийг ямар $x$-д огтлох вэ?",
             f"In the figure the points $A$ and $B$ are marked on the graph of $y = f(x)$. When the graph is changed into the graph of ${g}$, they become $A_1$ and $B_1$. At which $x$ does the line $A_1B_1$ cross the $x$-axis?",
             n(ans),
             [w(T, "shift-forgotten", f"Энэ бол $AB$ шулууны огтлолцол. Хэвтээ шилжилтийг тооцоогүй байна.", "That is where the line $AB$ crosses. The horizontal shift has been left out."),
              w(T - h, "inside-sign", "Хэвтээ шилжилтийг эсрэг зүг рүү хийжээ.", "The horizontal shift was made the wrong way."),
              w(a * T + h, "stretch-on-x", f"${a}$ үржүүлэгч $x$-д биш, $y$-д үйлчилнэ. Өндөр нь тэг цэг тэг хэвээр үлдэнэ.", f"The factor ${a}$ acts on $y$, not on $x$. A point with height zero keeps it.")],
             (f"$A{pt(*p)}$, $B{pt(*q)}$. $AB$ шулуун $x$ тэнхлэгийг $x = {rat(T)}$ үед огтолно. Хувиргалт шулууныг ч мөн адил шилжүүлнэ: ${a}$-{sf(a, 'ins')} үржүүлэхэд тэг өндөр тэг хэвээр, харин $x$-д ${rat(h)}$ нэмэгдэнэ. Иймд $x = {rat(ans)}$.",
              f"$A{pt(*p)}$, $B{pt(*q)}$. The line $AB$ crosses the $x$-axis at $x = {rat(T)}$. The change moves this line in the same way: multiplying by ${a}$ keeps a zero height at zero, and ${rat(h)}$ is added to $x$. So $x = {rat(ans)}$."),
             ("Эхлээд $AB$ шулууны $x$ тэнхлэгтэй огтлолцох цэгийг олоод, тэр цэгийг хувиргаарай.", "First find where the line $AB$ crosses the $x$-axis, then transform that point."),
             [f"Eq(({p2[1]})*({q2[0]} - ({ans})), ({q2[1]})*({p2[0]} - ({ans})))"],
             fig=plane(x=(-6, 6), y=(-6, 6), points=[(*p, "A"), (*q, "B")], paths=curve(f, (lo, hi), (-6, 6))))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: аль нь эхэлж, аль нь дараа нь вэ", "Drill: what comes first"),
         ("Зөвхөн асуусан зүйлийг бичнэ. $f(g(x))$-д эхлээд $g$ ажиллана. $f^{-1}$ нь $f$-ийг буцаана.", "Write only what is asked. In $f(g(x))$ the function $g$ works first. $f^{-1}$ undoes $f$."),
         ("Үйлдлийн дараалал, түүнийг солих, буцаахыг тусад нь дасгалжуулах.", "Practise only the order of the steps, swapping them and undoing them."),
         ("Нэг тоо эсвэл нэг цэгийг алхам алхмаар дамжуулж үзнэ.", "Follow one number or one point through the steps."))

WAYS = [
    # arrows, from, to, right, wrong (value, tag, mn, en), why
    ([("A", "B", "f"), ("A", "C", "g")], "B", "C", "g(f^{-1}(x))",
     [("f^{-1}(g(x))", "read-from-left", "Энд эхлээд $g$ ажиллана. Гэтэл $x$ нь $B$ олонлогоос, $g$ нь $A$-гаас эхэлдэг.", "Here $g$ works first. But $x$ is in $B$, and $g$ starts from $A$."),
      ("g(f(x))", "inverse-forgotten", "$f$ нь $A$-гаас $B$ рүү явдаг. Бидэнд буцах зам хэрэгтэй.", "$f$ goes from $A$ to $B$. We need the way back."),
      ("f(g^{-1}(x))", "opposite-way", "Энэ нь $C$-ээс $B$ рүү хүргэнэ.", "This leads from $C$ to $B$.")],
     ("$B$-ээс $A$ руу $f^{-1}$, $A$-гаас $C$ рүү $g$ хүргэнэ. Эхэлж ажиллах нь дотор талд бичигдэнэ: $g(f^{-1}(x))$.", "$f^{-1}$ leads from $B$ to $A$, and $g$ from $A$ to $C$. The one that works first is written inside: $g(f^{-1}(x))$.")),
    ([("A", "B", "f"), ("C", "B", "g")], "A", "C", "g^{-1}(f(x))",
     [("f(g^{-1}(x))", "read-from-left", "Энд эхлээд $g^{-1}$ ажиллана. Гэтэл $g^{-1}$ нь $B$-ээс эхэлдэг, $x$ нь $A$-д байна.", "Here $g^{-1}$ works first. But it starts from $B$, and $x$ is in $A$."),
      ("g(f(x))", "inverse-forgotten", "$g$ нь $C$-ээс $B$ рүү явдаг. Бидэнд буцах зам хэрэгтэй.", "$g$ goes from $C$ to $B$. We need the way back."),
      ("f^{-1}(g(x))", "opposite-way", "Энэ нь $C$-ээс $A$ руу хүргэнэ.", "This leads from $C$ to $A$.")],
     ("$A$-гаас $B$ рүү $f$, $B$-ээс $C$ рүү $g^{-1}$ хүргэнэ. Эхэлж ажиллах нь дотор талд бичигдэнэ: $g^{-1}(f(x))$.", "$f$ leads from $A$ to $B$, and $g^{-1}$ from $B$ to $C$. The one that works first is written inside: $g^{-1}(f(x))$.")),
    ([("B", "A", "f"), ("C", "A", "g")], "C", "B", "f^{-1}(g(x))",
     [("g(f^{-1}(x))", "read-from-left", "Энд эхлээд $f^{-1}$ ажиллана. Гэтэл $f^{-1}$ нь $A$-гаас эхэлдэг, $x$ нь $C$-д байна.", "Here $f^{-1}$ works first. But it starts from $A$, and $x$ is in $C$."),
      ("f(g(x))", "inverse-forgotten", "$f$ нь $B$-ээс $A$ руу явдаг. Бидэнд буцах зам хэрэгтэй.", "$f$ goes from $B$ to $A$. We need the way back."),
      ("g^{-1}(f(x))", "opposite-way", "Энэ нь $B$-ээс $C$ рүү хүргэнэ.", "This leads from $B$ to $C$.")],
     ("$C$-ээс $A$ руу $g$, $A$-гаас $B$ рүү $f^{-1}$ хүргэнэ. Эхэлж ажиллах нь дотор талд бичигдэнэ: $f^{-1}(g(x))$.", "$g$ leads from $C$ to $A$, and $f^{-1}$ from $A$ to $B$. The one that works first is written inside: $f^{-1}(g(x))$.")),
]


@C.kind("figure", 1, [(0,), (1,), (2,)])
def _(i):
    arr, a, b, ok, wr, why = WAYS[i]
    at = {"A": (0, 0), "B": (3, 4), "C": (6, 0)}
    # check the way with two concrete one-to-one functions: 2x + 1 and x^3 seen as maps between copies of the number line
    f, g = (lambda x: 2 * x + 1), (lambda x: x ** 3)
    pos = {"A": 1.7}
    for s, t, nm in arr * 2:
        fn, inv = (f, lambda y: (y - 1) / 2) if nm == "f" else (g, cbrt)
        if s in pos and t not in pos:
            pos[t] = fn(pos[s])
        elif t in pos and s not in pos:
            pos[s] = inv(pos[t])
    env = {"f": f, "g": g, "F": lambda y: (y - 1) / 2, "G": cbrt, "x": pos[a]}
    ev = lambda e: eval(e.replace("f^{-1}", "F").replace("g^{-1}", "G"), env)
    near(ev(ok), pos[b])
    assert all(abs(ev(o[0]) - pos[b]) > .01 for o in wr)
    pts, objs = {}, []
    for s, t, nm in arr:
        (x1, y1), (x2, y2) = at[s], at[t]
        d = hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        q = {"s": (x1 + ux * .75, y1 + uy * .75), "e": (x2 - ux * .75, y2 - uy * .75)}
        q["l"] = (q["e"][0] - ux * .5 - uy * .24, q["e"][1] - uy * .5 + ux * .24)
        q["r"] = (q["e"][0] - ux * .5 + uy * .24, q["e"][1] - uy * .5 - ux * .24)
        side = -1 if x1 + x2 < 6 else 1
        nx, ny = (abs(uy) * side, abs(ux)) if uy else (0, 1)
        q["m"] = ((x1 + x2) / 2 + nx * .5, (y1 + y2) / 2 + ny * .5)
        pts |= {nm + k: v for k, v in q.items()}
        objs += [seg(nm + "s", nm + "e"), seg(nm + "e", nm + "l"), seg(nm + "e", nm + "r"), note(nm + "m", nm)]
    for c, v in at.items():
        pts[c + "_"] = v
        objs += [circle(c + "_", .7), note(c + "_", c)]
    return P(f"Зурагт $A$, $B$, $C$ нь тоон олонлогууд, сум бүр нь урвуутай функц. ${a}$ олонлогийн $x$ тоог харгалзах ${b}$ олонлогийн тоо руу хүргэх давхар функцийг $f$, $g$, $f^{{-1}}$, $g^{{-1}}$ ашиглан бичээрэй.",
             f"In the figure $A$, $B$ and $C$ are sets of numbers, and each arrow is a function that has an inverse. Write the composition that takes a number $x$ of the set ${a}$ to the matching number of the set ${b}$. Use $f$, $g$, $f^{{-1}}$ and $g^{{-1}}$.",
             f"${ok}$", [w(f"${v}$", tg, m, e) for v, tg, m, e in wr], why,
             ("Сумны эсрэг явах бол урвуу функц хэрэглэнэ. Эхний алхам дотор талд бичигдэнэ.", "Going against an arrow takes the inverse function. The first step is written inside."),
             [["Eq((7 - 1)/2*2 + 1, 7)", "Eq(cbrt(3**3), 3)", "Eq((2*4 + 1 - 1)/2, 4)"][i]], fig=geo_fig(pts, objs, height=170))


STEP = {"R": ("баруун тийш $4$ нэгж шилжүүлэх", "shift $4$ units right", lambda t: (t[0], t[1] + 4, t[2], t[3])),
        "U": ("дээш $3$ нэгж шилжүүлэх", "shift $3$ units up", lambda t: (t[0], t[1], t[2], t[3] + 3)),
        "S": ("босоо чиглэлд $2$ дахин сунгах", "stretch $2$ times vertically", lambda t: (t[0], t[1], 2 * t[2], 2 * t[3])),
        "Y": ("$y$ тэнхлэгийн хувьд тэгш хэмтэй хувиргах", "reflect in the $y$-axis", lambda t: (-t[0], -t[1], t[2], t[3])),
        "X": ("$x$ тэнхлэгийн хувьд тэгш хэмтэй хувиргах", "reflect in the $x$-axis", lambda t: (t[0], t[1], -t[2], -t[3]))}


@C.kind("figure", 2, [("RUS",), ("RUSY",), ("RSX",)])
def _(ks):
    res = set()
    for o in permutations(ks):
        t = (1, 0, 1, 0)  # x' = px + q, y' = ry + s
        for s in o:
            t = STEP[s][2](t)
        res.add(t)
    c = len(res)
    assert c == {"RUS": 2, "RUSY": 4, "RSX": 1}[ks]
    al = len(list(permutations(ks)))
    t = rows([STEP[k][:2] for k in ks], NUM, ("Хувиргалт", "Transformation"))
    why = {"RUS": ("Шилжилт $1$ нь зөвхөн $x$-ийг, $2$ ба $3$ нь зөвхөн $y$-г өөрчилнө. Тиймээс $1$-ийг хаана ч хийж болно. $2$ ба $3$-ын дараалал чухал: $2f(x - 4) + 3$ эсвэл $2f(x - 4) + 6$. Нийт $2$ график.",
                   "Step $1$ changes only $x$, steps $2$ and $3$ only $y$, so step $1$ may come anywhere. The order of $2$ and $3$ matters: $2f(x - 4) + 3$ or $2f(x - 4) + 6$. That makes $2$ graphs."),
           "RUSY": ("$1$, $4$ нь $x$-ийг, $2$, $3$ нь $y$-г өөрчилнө. $1$ ба $4$-ийн дараалал $2$ өөр үр дүн, $2$ ба $3$-ын дараалал бас $2$ өөр үр дүн өгнө. Нийт $2 \\cdot 2 = 4$ график.",
                    "Steps $1$ and $4$ change $x$, steps $2$ and $3$ change $y$. The order of $1$ and $4$ gives $2$ results, and so does the order of $2$ and $3$. That makes $2 \\cdot 2 = 4$ graphs."),
           "RSX": ("$1$ нь $x$-ийг, $2$, $3$ нь $y$-г өөрчилнө. $2$ ба $3$ нь $2$ ба $-1$-ээр үржүүлэх тул дараалал нь нөлөөгүй. Ямар ч дарааллаар $-2f(x - 4)$ гарна. Ганц график.",
                   "Step $1$ changes $x$, steps $2$ and $3$ change $y$. Steps $2$ and $3$ multiply by $2$ and by $-1$, so their order does not matter. Every order gives $-2f(x - 4)$: one graph.")}[ks]
    return P(f"$y = f(x)$ графикт хүснэгтийн бүх хувиргалтыг нэг нэг удаа хийнэ. Дарааллыг дураараа сольж болно. $f$ ямар ч функц байж болох ерөнхий тохиолдолд хэдэн өөр график гарах вэ?{t[0]}",
             f"Each transformation of the table is done once to the graph of $y = f(x)$, in any order. For a general function $f$, how many different graphs can come out?{t[1]}",
             n(c), [w(al, "every-order", "Энэ бол боломжит дарааллын тоо. Олон дараалал ижил график өгнө.", "That is the number of orders. Many orders give the same graph."),
                    w(3, "guess-by-steps", "Хос хувиргалт бүрийн дарааллыг солиход үр дүн өөрчлөгдөх эсэхийг шалгаарай.", "Check for each pair of steps whether swapping them changes the result."),
                    w({2: 1, 4: 2, 1: 2}[c], "wrong-pairs", "Нэг хэмжигдэхүүнд үйлчлэх хувиргалтуудын дарааллыг дахин шалгаарай: нэмэх ба үржүүлэхийн дараалал нөлөөлдөг, үржүүлэх ба үржүүлэхийнх нөлөөлдөггүй.", "Check again the order of steps that act on the same coordinate: adding and multiplying cannot be swapped, two multiplications can.")],
             why, ("Аль хувиргалт $x$-д, аль нь $y$-д үйлчилдэг вэ?", "Which steps act on $x$ and which on $y$?"),
             [f"Eq({c}, {'2' if ks == 'RUS' else '2*2' if ks == 'RUSY' else '1'})"])


COM = {"2x": ["x + 3", "5x", "-x", "x^2"], "x + 3": ["x - 7", "2x", "-x", "x + 1"], "-x": ["x^3", "x + 2", "|x|", "5x"]}


@C.kind("compare", 2, [("2x",), ("x + 3",), ("-x",)])
def _(f):
    X = sp.symbols("x", real=True)
    ps = lambda t: sp.sympify(t.replace("|x|", "Abs(x)").replace("^", "**").replace("2x", "2*x").replace("5x", "5*x"), locals={"x": X})
    F_ = ps(f)
    good, bad = [], []
    for i, g in enumerate(COM[f]):
        G = ps(g)
        (good if sp.simplify(F_.subs(X, G) - G.subs(X, F_)) == 0 else bad).append(i + 1)
    assert good == {"2x": [2, 3], "x + 3": [1, 4], "-x": [1, 4]}[f]
    t = rows([f"$g(x) = {g}$" for g in COM[f]], NUM, ("Функц", "Function"))
    why = {"2x": ("Хоёр үржүүлэлтийн дарааллыг сольж болно: $2 \\cdot 5x = 5 \\cdot 2x$, $2 \\cdot (-x) = -2x$. Харин $2(x + 3) \\ne 2x + 3$, $2x^2 \\ne (2x)^2$.", "Two multiplications can be swapped: $2 \\cdot 5x = 5 \\cdot 2x$ and $2 \\cdot (-x) = -2x$. But $2(x + 3) \\ne 2x + 3$ and $2x^2 \\ne (2x)^2$."),
           "x + 3": ("Хоёр нэмэлтийн дарааллыг сольж болно: $3$ нэмээд $7$ хасах, $7$ хасаад $3$ нэмэх нь адил. Харин $2x + 3 \\ne 2(x + 3)$, $-x + 3 \\ne -(x + 3)$.", "Two additions can be swapped: adding $3$ and then taking away $7$ is the same as the other way round. But $2x + 3 \\ne 2(x + 3)$ and $-x + 3 \\ne -(x + 3)$."),
           "-x": ("$-g(x) = g(-x)$ байх ёстой, өөрөөр хэлбэл $g$ сондгой функц байна. $x^3$ ба $5x$ сондгой. $x + 2$ аль нь ч биш, $|x|$ тэгш.", "We need $-g(x) = g(-x)$, so $g$ must be odd. $x^3$ and $5x$ are odd. $x + 2$ is neither and $|x|$ is even.")}[f]
    return P(f"$f(x) = {f}$. Хүснэгтэд $g$ функцүүдийг өгчээ. Бүх бодит $x$-ийн хувьд $f(g(x)) = g(f(x))$ байх бүх функцийн дугаарыг бичээрэй.{t[0]}",
             f"$f(x) = {f}$. The table gives functions $g$. Write the numbers of all those for which $f(g(x)) = g(f(x))$ for every real $x$.{t[1]}",
             ls(good), [w(ls(bad), "opposite", "Эдгээр функц ба $f$-ийн дарааллыг сольж болохгүй. $x = -1$ дээр шалгаарай." if f != "2x" else "Эдгээр функц ба $f$-ийн дарааллыг сольж болохгүй. $x = 1$ дээр шалгаарай.", "These functions cannot be swapped with $f$. Test them at $x = -1$." if f != "2x" else "These functions cannot be swapped with $f$. Test them at $x = 1$."),
                        w(ls(sorted(good + bad[:1])), "one-too-many", f"${bad[0]}$ дугаартай функцийн хоёр давхар функцийг бичиж харьцуулаарай.", f"Write out both compositions for function ${bad[0]}$ and compare them."),
                        w(ls(good[:1]), "one-missing", f"${good[1]}$ дугаартай функц ч бас нөхцөлийг хангана.", f"Function ${good[1]}$ does it too.")],
             why, ("Мөр бүрд хоёр давхар функцийг бичээд, ижил илэрхийлэл гарах эсэхийг хараарай.", "For each row write both compositions and see whether they give the same expression."),
             [f"Eq({len(good)} + {len(bad)}, 4)", f"Eq({'2*(5*7) - 5*(2*7)' if f == '2x' else '(7 - 7) + 3 - ((7 + 3) - 7)' if f != '-x' else '-(7**3) - (-7)**3'}, 0)"])


@C.kind("reverse", 2, [(2, 3, 6), (3, -1, -6), (-1, 4, 5)])
def _(a, h, k):
    A_, H, K = Q(1, a), -h, -Q(k, a)
    tx = lambda a, h, k, l="f": f"{cf(Q(a), f'{l}({mv(h)})')}{end(k)}"
    y = sp.symbols("y")
    assert sp.simplify(a * (A_ * y + K) + k - y) == 0
    fr = lambda v: tx(*v, "g")
    return P(f"$g(x) = {tx(a, h, k)}$. $f(x)$-ийг $g$-ээр илэрхийлж, $a \\cdot g(x - h) + k$ хэлбэрээр бичээрэй. $a$, $h$, $k$-ийн оронд тоо байна.",
             f"$g(x) = {tx(a, h, k)}$. Write $f(x)$ in terms of $g$, in the form $a \\cdot g(x - h) + k$ with numbers for $a$, $h$ and $k$.",
             f"$f(x) = {fr((A_, H, K))}$",
             [w(f"$f(x) = {fr((A_, H, -k))}$", "order-not-reversed", f"Сул гишүүнийг ч бас {W(a, 'dat')} хуваана.", f"The constant term has to be divided by ${rat(a)}$ too.") if a != -1 else
              w(f"$f(x) = {fr((A_, H, -k))}$", "order-not-reversed", "$5$-ыг хассаны дараа тэмдгийг бүх илэрхийлэлд солино.", "After taking away $5$ the sign of the whole expression changes."),
              w(f"$f(x) = {fr((A_, h, K))}$", "inside-not-undone", "Хэвтээ шилжилтийг буцаахад эсрэг зүг рүү шилжүүлнэ.", "To undo the horizontal shift, move the other way."),
              w(f"$f(x) = {fr((Q(a) if a != -1 else Q(1), H, K if a != -1 else -Q(k)))}$", "factor-not-undone", "Босоо үржүүлэгчийг буцаахад хуваана." if a != -1 else "Хасах тэмдгийг буцаахад дахин хасах тэмдэг хэрэгтэй.", "To undo a vertical factor, divide by it." if a != -1 else "To undo the minus sign, a minus sign is needed again.")],
             (f"$x$-ийн оронд ${mv(-h)}$ тавибал $g({mv(-h)}) = {tx(a, 0, k)}$. Эндээс ${cf(Q(a), 'f(x)')} = g({mv(-h)}){end(-k)}$, $f(x) = {fr((A_, H, K))}$.",
              f"Put ${mv(-h)}$ for $x$: $g({mv(-h)}) = {tx(a, 0, k)}$. So ${cf(Q(a), 'f(x)')} = g({mv(-h)}){end(-k)}$ and $f(x) = {fr((A_, H, K))}$."),
             ("$g$-ийн хийсэн алхмуудыг эсрэг дарааллаар буцаагаарай.", "Undo the steps of $g$ in the opposite order."),
             [f"Eq({a}*(Rational(1,{a})*11 + {S_(K)}) + ({k}), 11)"])


def S_(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


@C.kind("figure", 2, [("ff",), ("fff",), ("fg",)])
def _(w_):
    f = lambda x: 2.9 * sqrt(x + .3)
    g = lambda x: 7.4 - .05 * x * x
    a0 = .6
    fs = [{"f": f, "g": g}[c] for c in w_]
    pts, objs, xy = {"A": (a0, 0)}, [], a0
    prev, j = "A", 0
    for i, h in enumerate(fs):
        y = h(xy)
        last = i == len(fs) - 1
        q = "P" if last else f"q{j}"
        pts[q] = (xy, y)
        objs.append(seg(prev, q, dashed=True))
        if not last:
            pts[f"d{j}"] = (y, y)
            objs.append(seg(q, f"d{j}", dashed=True))
            prev, xy = f"d{j}", y
        j += 1
    near(pts["P"][1], g(f(a0)) if w_ == "fg" else f(f(a0)) if w_ == "ff" else f(f(f(a0))))
    pts |= {"l0": (0, 0), "l1": (8.2, 8.2)}
    objs.insert(0, seg("l0", "l1"))
    cs = [(f, 0, 8.4, OR)] + ([(g, 0, 8.4, BL)] if "g" in w_ else [])
    nest = lambda s: "a" if not s else f"{s[-1]}({nest(s[:-1])})"
    ok = nest(w_)
    extra = (", $y = g(x)$ функцийн график (цэнхэр)", " and $y = g(x)$ (blue)") if "g" in w_ else ("", "")
    wr = {"ff": [("f(a)", "one-step-short", "Энэ бол зам муруйд анх хүрсэн цэгийн өндөр.", "That is the height of the first point on the curve."), ("2f(a)", "twice-for-composed", "Хоёр удаа хэрэглэх нь утгыг $2$-оор үржүүлэх биш.", "Using $f$ twice is not multiplying its value by $2$."), ("f(f(f(a)))", "one-step-long", "Зам муруйд хоёр удаа л хүрсэн.", "The path meets the curve only twice.")],
          "fff": [("f(f(a))", "one-step-short", "Энэ бол зам муруйд хоёр дахь удаагаа хүрсэн цэгийн өндөр.", "That is the height of the second point on the curve."), ("3f(a)", "thrice-for-composed", "Гурван удаа хэрэглэх нь утгыг $3$-аар үржүүлэх биш.", "Using $f$ three times is not multiplying its value by $3$."), ("f(a)", "one-step-short", "Энэ бол зам муруйд анх хүрсэн цэгийн өндөр.", "That is the height of the first point on the curve.")],
          "fg": [("f(g(a))", "read-from-left", "Зам эхлээд $f$-ийн графикт хүрсэн. Эхний функц дотор талд бичигдэнэ.", "The path meets the graph of $f$ first. The first function is written inside."), ("g(a)", "first-step-lost", "$P$ цэгийн $x$ координат $a$ биш, $f(a)$.", "The $x$-coordinate of $P$ is $f(a)$, not $a$."), ("f(a) \\cdot g(a)", "product", "Давхар функц үржвэр биш.", "A composition is not a product.")]}[w_]
    why = {"ff": ("Эхний босоо хэсэг $f(a)$ өндөрт хүрнэ. $y = x$ шулуун руу хэвтээ явахад энэ тоо $x$ координат болно. Дахин муруй руу босоо явбал өндөр $f(f(a))$.", "The first vertical part reaches the height $f(a)$. Going across to the line $y = x$ turns this number into an $x$-coordinate. Going to the curve again gives the height $f(f(a))$."),
           "fff": ("Хэвтээ хэсэг бүр өндрийг шинэ $x$ координат болгоно. Муруйд хүрэх өндрүүд дарааллаараа $f(a)$, $f(f(a))$, $f(f(f(a)))$.", "Each horizontal part turns a height into a new $x$-coordinate. The heights on the curve are $f(a)$, $f(f(a))$, $f(f(f(a)))$ in turn."),
           "fg": ("Эхний босоо хэсэг $f(a)$ өндөрт хүрнэ. $y = x$ шулуунд хүрэхэд энэ тоо $x$ координат болно. Дараа нь $g$-ийн график руу очих тул өндөр нь $g(f(a))$.", "The first vertical part reaches the height $f(a)$. At the line $y = x$ this number becomes an $x$-coordinate. Then the path goes to the graph of $g$, so the height is $g(f(a))$.")}[w_]
    return P(f"Зурагт $y = f(x)$ функцийн график (улбар шар){extra[0]} болон $y = x$ шулуун байна. Тасархай зам $A(a,\\ 0)$ цэгээс эхэлж, босоо болон хэвтээ явсаар $P$ цэгт төгсөнө. $P$ цэгийн $y$ координатыг $a$-аар илэрхийлж бичээрэй.",
             f"The figure shows the graph of $y = f(x)$ (orange){extra[1]} and the line $y = x$. The dashed path starts at $A(a,\\ 0)$, goes up or down and across, and ends at $P$. Write the $y$-coordinate of $P$ in terms of $a$.",
             f"${ok}$", [w(f"${v}$", t, m, e) for v, t, m, e in wr], why,
             ("$y = x$ шулуун дээр хоёр координат тэнцүү. Зам тэнд хүрэхэд $x$ координат нь хэд вэ?", "On the line $y = x$ the two coordinates are equal. What is the $x$-coordinate when the path gets there?"),
             [f"Eq({len(w_)} - 1, {sum(1 for k in pts if k[0] == 'd')})"],
             fig=sketch((-.6, 8.8), (-.6, 8.8), cs, pts, objs, show="AP", height=230))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Тэгш ба сондгой функц", "Even and odd functions"),
         ("Тэгш бол $f(-x) = f(x)$: $y$ тэнхлэгийн хувьд толин тэгш хэм. Сондгой бол $f(-x) = -f(x)$: координатын эхийг тойрсон хагас эргэлт.", "Even means $f(-x) = f(x)$: a mirror image in the $y$-axis. Odd means $f(-x) = -f(x)$: a half-turn about the origin."),
         ("Тэгш хэмээр графикийн нөгөө тал, урт, нийлбэр, функцийн тоог олох.", "Use symmetry to find the other half of a graph, lengths, sums and the number of functions."),
         ("$x$ ба $-x$ дээрх утгыг хамтад нь харна.", "Look at the values at $x$ and at $-x$ together."))

ODD = [(["|x + 3| + |x - 3|", "|x + 3| - |x - 3|", "2^x - 2^{-x}", "(x + 1)^2"], "odd"),
       (["x \\cdot |x|", "2^x + 2^{-x}", "x^3 + 1", "|x + 2| + |x - 2|"], "even"),
       (["\\frac{x}{x^2 + 1}", "\\sqrt{x^2 + 4}", "2^x", "x \\cdot |x|"], "odd")]


@D.kind("compare", 1, [(0,), (1,), (2,)])
def _(i):
    ex, want = ODD[i]
    py = [("abs(x+3)+abs(x-3)", "abs(x+3)-abs(x-3)", "2**x-2**-x", "(x+1)**2"), ("x*abs(x)", "2**x+2**-x", "x**3+1", "abs(x+2)+abs(x-2)"), ("x/(x*x+1)", "sqrt(x*x+4)", "2**x", "x*abs(x)")][i]
    sgn = 1 if want == "even" else -1
    T = [.3, 1.1, 2.5, 4.0, 5.7]
    is_ = lambda e, s: all(abs(eval(e, {"x": -t, "sqrt": sqrt}) - s * eval(e, {"x": t, "sqrt": sqrt})) < 1e-9 for t in T)
    good = [j + 1 for j, e in enumerate(py) if is_(e, sgn)]
    oth = [j + 1 for j, e in enumerate(py) if is_(e, -sgn)]
    bad = [j for j in range(1, 5) if j not in good]
    assert len(good) == 2 and oth
    nm = {"odd": ("сондгой", "odd"), "even": ("тэгш", "even")}
    ot = nm["even" if want == "odd" else "odd"]
    t = rows([f"$y = {e}$" for e in ex], NUM, ("Функц", "Function"))
    why = [("$x$-ийг $-x$-ээр солиход $|x + 3|$ ба $|x - 3|$ байраа солино. Иймд нийлбэр нь тэгш, ялгавар нь сондгой. $2^{-x} - 2^x = -(2^x - 2^{-x})$ тул гурав дахь нь сондгой. $(x + 1)^2$ нь $x = 1$, $-1$ үед $4$, $0$ тул аль нь ч биш.",
            "Changing $x$ to $-x$ swaps $|x + 3|$ and $|x - 3|$, so their sum is even and their difference is odd. $2^{-x} - 2^x = -(2^x - 2^{-x})$, so the third is odd. $(x + 1)^2$ is $4$ and $0$ at $x = 1$ and $-1$, so it is neither."),
           ("$x$-ийг $-x$-ээр солиход $2^x$ ба $2^{-x}$, мөн $|x + 2|$ ба $|x - 2|$ байраа солих тул нийлбэрүүд тэгш. $x \\cdot |x|$ тэмдгээ солино, сондгой. $x^3 + 1$ нь $x = 1$, $-1$ үед $2$, $0$ тул аль нь ч биш.",
            "Changing $x$ to $-x$ swaps $2^x$ and $2^{-x}$, and also $|x + 2|$ and $|x - 2|$, so the sums are even. $x \\cdot |x|$ changes its sign and is odd. $x^3 + 1$ is $2$ and $0$ at $x = 1$ and $-1$, so it is neither."),
           ("$\\frac{x}{x^2 + 1}$-д хүртвэр тэмдгээ сольж, хуваарь хэвээр үлдэнэ: сондгой. $x \\cdot |x|$ мөн адил. $\\sqrt{x^2 + 4}$ тэгш. $2^x$ нь $x = 1$, $-1$ үед $2$, $\\frac{1}{2}$ тул аль нь ч биш.",
            "In $\\frac{x}{x^2 + 1}$ the numerator changes its sign and the denominator stays: odd. $x \\cdot |x|$ works the same way. $\\sqrt{x^2 + 4}$ is even. $2^x$ is $2$ and $\\frac{1}{2}$ at $x = 1$ and $-1$, so it is neither.")][i]
    return P(f"Хүснэгтийн бүх {nm[want][0]} функцийн дугаарыг бичээрэй.{t[0]}", f"Write the numbers of all the {nm[want][1]} functions in the table.{t[1]}",
             ls(good), [w(ls(bad), "opposite", f"Эдгээр нь {nm[want][0]} биш функцүүд.", f"These are the functions that are not {nm[want][1]}."),
                        w(ls(sorted(good + oth[:1])), "even-odd-mixed", f"${oth[0]}$ дугаартай функц {ot[0]}.", f"Function ${oth[0]}$ is {ot[1]}."),
                        w(ls(good[1:]), "one-missing", f"${good[0]}$ дугаартай функцэд ч $-x$-ийг орлуулж үзээрэй.", f"Put $-x$ into function ${good[0]}$ as well.")],
             why, ("$x$ бүрийн оронд $-x$ бичээд, анхны илэрхийлэлтэй харьцуулаарай.", "Write $-x$ for every $x$ and compare with the original expression."),
             [f"Eq({len(good)} + {len(bad)}, 4)", ["Eq(Abs(-5+3) - Abs(-5-3), -(Abs(5+3) - Abs(5-3)))", "Eq(Abs(-5+2) + Abs(-5-2), Abs(5+2) + Abs(5-2))", "Eq(-5*Abs(-5), -(5*Abs(5)))"][i]])


@D.kind("figure", 2, [(5, 26), (6, 20), (8, 34)])
def _(a, L):
    r = L // 2
    y = int(sqrt(r * r - a * a))
    assert y * y + a * a == r * r
    s = 4.0 / max(a, y)
    f = lambda x: s * y * (.55 * (x / s / a) ** 3 + .45 * (x / s / a))
    return P(f"$f$ нь сондгой функц. Зурагт түүний график дээрх $A$ цэгийн $x$ координат ${a}$, $B$ цэгийнх $-{a}$, $AB = {L}$ байна. $f({a})$ утгыг олоорой.",
             f"$f$ is an odd function. In the figure the point $A$ of its graph has $x$-coordinate ${a}$, the point $B$ has $-{a}$, and $AB = {L}$. Find the value $f({a})$.",
             n(y), [w(2 * y, "whole-difference", f"Энэ бол $A$, $B$ цэгийн өндрийн ялгавар $f({a}) - f(-{a})$. $f({a})$ түүний хагас.", f"That is the difference in height $f({a}) - f(-{a})$. $f({a})$ is half of it."),
                    w(r - a, "subtracted", "Гипотенузаас катетыг шууд хасжээ. Пифагорын теоремд квадратуудыг хасна.", "The leg was taken from the hypotenuse directly. The Pythagorean theorem uses squares."),
                    w(r, "hypotenuse", "Энэ бол $OA$ хэрчмийн урт.", "That is the length of $OA$.")],
             (f"Сондгой функцийн графикийг $O$ цэгийг тойруулан хагас эргүүлэхэд $A$ нь $B$ дээр буух тул $O$ нь $AB$-ийн дундаж цэг, $OA = {r}$. $A$ цэг $x$ тэнхлэгээс дээш байгаа тул $f({a}) > 0$. Тэгш өнцөгт гурвалжнаас $f({a}) = \\sqrt{{{r}^2 - {a}^2}} = {y}$.",
              f"The graph of an odd function falls on itself in a half-turn about $O$, which takes $A$ to $B$. So $O$ is the midpoint of $AB$ and $OA = {r}$. $A$ is above the $x$-axis, so $f({a}) > 0$. The right triangle gives $f({a}) = \\sqrt{{{r}^2 - {a}^2}} = {y}$."),
             ("$AB$ хэрчмийн дундаж цэг хаана байна вэ?", "Where is the midpoint of $AB$?"),
             [f"Eq(4*({a}**2 + {y}**2), {L}**2)"],
             fig=sketch((-5, 5), (-4.8, 4.8), [(f, -s * a * 1.08, s * a * 1.08, OR)], {"A": (s * a, s * y), "B": (-s * a, -s * y), "O": (0, 0)}, [seg("A", "B", dashed=True)], show="ABO", height=210))


MIR = [("$AB = 3$, $BC = 4$", 2, 5, "D", 5,
        [(7, "distance-ac", "Энэ бол $AC$ хэрчмийн урт. $x$ координатыг $A$-аас биш, $y$ тэнхлэгээс тоолно.", "That is the length of $AC$. An $x$-coordinate is counted from the $y$-axis, not from $A$."), (2, "point-c", "Энэ бол $C$ цэгийн $x$ координат.", "That is the $x$-coordinate of $C$."), (3, "distance-cd", "Энэ бол $CD$ хэрчмийн урт.", "That is the length of $CD$.")],
        "$CD = AB = 3$ тул $AD = 3 + 4 + 3 = 10$. $D$ цэг $y$ тэнхлэгээс баруун тийш $AD$-ийн хагасын зайд байна: $x = 5$.", "$CD = AB = 3$, so $AD = 3 + 4 + 3 = 10$. $D$ lies half of $AD$ to the right of the $y$-axis: $x = 5$."),
       ("$AD = 14$, $AB = 4$", 3, 7, "C", 3,
        [(6, "distance-bc", "Энэ бол $BC$ хэрчмийн урт. $y$ тэнхлэг түүнийг хагаслана.", "That is the length of $BC$. The $y$-axis halves it."), (7, "point-d", "Энэ бол $D$ цэгийн $x$ координат.", "That is the $x$-coordinate of $D$."), (10, "one-end", "$AD$-ээс зөвхөн $AB$-г хасжээ. Энэ бол $BD$ хэрчмийн урт.", "Only $AB$ was taken from $AD$. That is the length of $BD$.")],
        "$CD = AB = 4$ тул $BC = 14 - 4 - 4 = 6$. $C$ цэг $y$ тэнхлэгээс баруун тийш $BC$-ийн хагасын зайд байна: $x = 3$.", "$CD = AB = 4$, so $BC = 14 - 4 - 4 = 6$. $C$ lies half of $BC$ to the right of the $y$-axis: $x = 3$."),
       ("$AC = 13$, $CD = 3$", 5, 8, "A", -8,
        [(8, "sign", "$A$ цэг $y$ тэнхлэгийн зүүн талд байна.", "$A$ is on the left of the $y$-axis."), ("$-6.5$", "half-of-ac", "$AC$-г хагаслажээ. $y$ тэнхлэг $AC$-г биш, $AD$-г хагаслана.", "$AC$ was halved. The $y$-axis halves $AD$, not $AC$."), (-5, "point-b", "Энэ бол $B$ цэгийн $x$ координат.", "That is the $x$-coordinate of $B$.")],
        "$AD = 13 + 3 = 16$. $A$ цэг $y$ тэнхлэгээс зүүн тийш $AD$-ийн хагасын зайд байна: $x = -8$.", "$AD = 13 + 3 = 16$. $A$ lies half of $AD$ to the left of the $y$-axis: $x = -8$.")]


@D.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    giv, c, d, let, ans, wr, sm, se = MIR[i]
    r = 4.0 * c / d
    K = 1.5 / max(16 * r * r, ((16 - r * r) / 2) ** 2)
    f = lambda u: 2 + K * (u * u - 16) * (u * u - r * r)
    assert ans == {"A": -d, "C": c, "D": d}[let]
    return P(f"$f$ нь тэгш функц. Зурагт $y = k$ хэвтээ шулуун $f$-ийн графикийг зүүнээс баруун тийш $A$, $B$, $C$, $D$ гэсэн яг дөрвөн цэгт огтолно. {giv}. ${let}$ цэгийн $x$ координатыг олоорой.",
             f"$f$ is an even function. In the figure the horizontal line $y = k$ meets the graph of $f$ at exactly four points $A$, $B$, $C$, $D$, from left to right. {giv}. Find the $x$-coordinate of ${let}$.",
             n(ans), [w(*q) for q in wr],
             ("Тэгш функцийн график $y$ тэнхлэгийн хувьд тэгш хэмтэй, $y = k$ шулуун хэвтээ. Иймд $A$ ба $D$, $B$ ба $C$ цэг $y$ тэнхлэгийн хувьд тэгш хэмтэй. " + sm,
              "The graph of an even function is symmetric in the $y$-axis and the line $y = k$ is horizontal. So $A$ and $D$ are mirror images in the $y$-axis, and so are $B$ and $C$. " + se),
             ("$A$ цэгийн толин дүрс аль цэг вэ? $B$ цэгийнх аль нь вэ?", "Which point is the mirror image of $A$? And of $B$?"),
             [f"Eq({[f'(3 + 4 + 3)/2', '(14 - 4 - 4)/2', '-(13 + 3)/2'][i]}, {ans})", f"Eq({d - c} + {2 * c} + {d - c}, {2 * d})"],
             fig=sketch((-5, 5), (-.5, 4.6), [(f, -4.3, 4.3, OR)], {"A": (-4, 2), "B": (-r, 2), "C": (r, 2), "D": (4, 2), "k0": (-5, 2), "k1": (5, 2)}, [seg("k0", "k1", dashed=True)], show="ABCD", texts=[(5.8, 2, "y = k")], height=200))


PAR = [(["$f(x) + g(x)$", "$f(x) \\cdot g(x)$", "$f(g(x))$", "$g(f(x))$"], "even"),
       (["$f(f(x))$", "$g(g(x))$", "$f(x) \\cdot g(x)$", "$|f(x)|$"], "odd"),
       (["$x \\cdot g(x)$", "$x \\cdot f(x)$", "$f(x) + 5$", "$g(x) + 5$"], "even")]


@D.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    ex, want = PAR[i]
    fs = [lambda x: x ** 3 - 2 * x, lambda x: x, lambda x: 2 ** x - 2 ** -x]
    gs = [lambda x: x * x + 1, lambda x: abs(x) - 3, lambda x: 2 ** x + 2 ** -x + x ** 4]
    E_ = [[lambda f, g, x: f(x) + g(x), lambda f, g, x: f(x) * g(x), lambda f, g, x: f(g(x)), lambda f, g, x: g(f(x))],
          [lambda f, g, x: f(f(x)), lambda f, g, x: g(g(x)), lambda f, g, x: f(x) * g(x), lambda f, g, x: abs(f(x))],
          [lambda f, g, x: x * g(x), lambda f, g, x: x * f(x), lambda f, g, x: f(x) + 5, lambda f, g, x: g(x) + 5]][i]
    s = 1 if want == "even" else -1
    good = [j + 1 for j, e in enumerate(E_) if all(abs(e(f, g, -t) - s * e(f, g, t)) < 1e-6 * (1 + abs(e(f, g, t))) for f in fs for g in gs for t in (.4, 1.3))]
    bad = [j for j in range(1, 5) if j not in good]
    assert good == [[3, 4], [1, 3], [2, 4]][i]
    nm = {"odd": ("сондгой", "odd"), "even": ("тэгш", "even")}[want]
    t = rows(ex, NUM, ("Функц", "Function"))
    why = [("$f(g(-x)) = f(g(x))$, учир нь $g$ эсрэг оролтод тэнцүү гаралт өгнө. $g(f(-x)) = g(-f(x)) = g(f(x))$. Иймд $3$, $4$ тэгш. Үржвэр тэмдгээ солих тул сондгой, нийлбэрийн нэг хэсэг тэмдгээ солиод нөгөө нь солихгүй.",
            "$f(g(-x)) = f(g(x))$, because $g$ gives equal outputs for opposite inputs. $g(f(-x)) = g(-f(x)) = g(f(x))$. So $3$ and $4$ are even. The product changes its sign and is odd. In the sum one part changes its sign and the other does not."),
           ("$f(f(-x)) = f(-f(x)) = -f(f(x))$, мөн $f(-x) \\cdot g(-x) = -f(x) \\cdot g(x)$. Иймд $1$, $3$ сондгой. $g(g(x))$ ба $|f(x)|$ нь тэгш.",
            "$f(f(-x)) = f(-f(x)) = -f(f(x))$ and $f(-x) \\cdot g(-x) = -f(x) \\cdot g(x)$. So $1$ and $3$ are odd. $g(g(x))$ and $|f(x)|$ are even."),
           ("$-x \\cdot f(-x) = x \\cdot f(x)$: хоёр хасах тэмдэг үржиж нэмэх болно. $g(-x) + 5 = g(x) + 5$. Иймд $2$, $4$ тэгш. $x \\cdot g(x)$ нь сондгой, $f(x) + 5$-д зөвхөн нэг гишүүн тэмдгээ солино.",
            "$-x \\cdot f(-x) = x \\cdot f(x)$: the two minus signs give a plus. $g(-x) + 5 = g(x) + 5$. So $2$ and $4$ are even. $x \\cdot g(x)$ is odd, and in $f(x) + 5$ only one term changes its sign.")][i]
    return P(f"$f$ нь сондгой, $g$ нь тэгш функц. Хоёулаа бүх бодит тоон дээр тодорхойлогдсон. Ямар ч ийм $f$, $g$-ийн хувьд {nm[0]} байх бүх функцийн дугаарыг бичээрэй.{t[0]}",
             f"$f$ is an odd function and $g$ is an even one, both defined for all real numbers. Write the numbers of all functions of the table that are {nm[1]} for every such $f$ and $g$.{t[1]}",
             ls(good), [w(ls(bad), "opposite", "$x$-ийн оронд $-x$ тавиад, тэмдэг хэдэн удаа солигдохыг тоолоорой.", "Put $-x$ for $x$ and count how many times the sign changes."),
                        w(ls(sorted(good + bad[:1])), "one-too-many", f"${bad[0]}$ дугаартай функцийг $f(x) = x$, $g(x) = x^2$ гэж авч шалгаарай.", f"Test function ${bad[0]}$ with $f(x) = x$ and $g(x) = x^2$."),
                        w(ls(good[:1]), "one-missing", f"${good[1]}$ дугаартай функц ч бас {nm[0]}.", f"Function ${good[1]}$ is {nm[1]} too.")],
             why, ("$x$-ийн оронд $-x$ бичээд, $f(-x) = -f(x)$, $g(-x) = g(x)$-ийг ашиглаарай.", "Write $-x$ for $x$ and use $f(-x) = -f(x)$ and $g(-x) = g(x)$."),
             [f"Eq({len(good)} + {len(bad)}, 4)", ["Eq((-2)*(-2)**2, -(2*2**2))", "Eq((-2)**3*(-2)**2, -(2**3*2**2))", "Eq((-2)*(-2)**3, 2*2**3)"][i]])


@D.kind("multi-step", 2, [(-3, 5, 4, 7, 5, -2), (-6, 4, 5, 3, 6, 8), (-2, 4, 3, -6, 4, 1)])
def _(lo, hi, p, u, q, v):
    left = [x for x in range(lo, hi + 1) if -x not in range(lo, hi + 1)]
    assert sorted(abs(x) for x in left) == [p, q]
    s = 1 if left[0] > 0 else -1
    ans = s * (u + v)
    r = min(-lo, hi)
    vals = {0: 0, p: u, q: v}
    for x in range(1, 9):
        vals.setdefault(x, x * x - 5)
        vals[-x] = -vals[x]
    assert sum(vals[x] for x in range(lo, hi + 1)) == ans
    rest = f"f({p}) + f({q})" if s > 0 else f"f(-{q}) + f(-{p})"
    return P(f"$f$ нь бүх бодит тоон дээр тодорхойлогдсон сондгой функц, $f({p}) = {u}$, $f({q}) = {v}$. $f({lo}) + f({lo + 1}) + \\ldots + f({hi})$ нийлбэрт бүх бүхэл оролт дарааллаараа орно. Нийлбэрийг олоорой.",
             f"$f$ is an odd function defined for all real numbers, with $f({p}) = {u}$ and $f({q}) = {v}$. The sum $f({lo}) + f({lo + 1}) + \\ldots + f({hi})$ takes all whole inputs in order. Find the sum.",
             n(ans), [w(-ans, "sign", f"Үлдэх хоёр нэмэгдэхүүн ${rest}$. Тэмдгийг нь шалгаарай.", f"The two terms that are left are ${rest}$. Check their signs."),
                      w(s * u, "one-term-lost", "Хоёр нэмэгдэхүүн хосгүй үлдэнэ. Нэгийг нь орхигдуулжээ.", "Two terms are left without a partner. One of them is missing."),
                      w(0, "all-cancel", "Завсар $0$-ийн хувьд тэгш хэмтэй биш тул бүх нэмэгдэхүүн хасагдахгүй.", "The range of inputs is not symmetric about $0$, so not all terms cancel."),
                      w(s * v, "one-term-lost", "Хоёр нэмэгдэхүүн хосгүй үлдэнэ. Нэгийг нь орхигдуулжээ.", "Two terms are left without a partner. One of them is missing.")],
             (f"Сондгой функцэд $f(-x) + f(x) = 0$ ба $f(0) = 0$. $f(-{r})$-ээс $f({r})$ хүртэлх нэмэгдэхүүнүүд хосоороо хасагдана. Үлдэх нь ${rest} = {ans}$.",
              f"For an odd function $f(-x) + f(x) = 0$ and $f(0) = 0$. The terms from $f(-{r})$ to $f({r})$ cancel in pairs. What is left is ${rest} = {ans}$."),
             ("Эсрэг тоон оролттой нэмэгдэхүүнүүдийг хослуулаарай.", "Pair the terms with opposite inputs."), [f"Eq({s}*(({u}) + ({v})), {ans})"])


@D.kind("multi-step", 3, [(2, "1,\\ 2,\\ 3", (1, 2, 3), 1), (2, "-1,\\ 0,\\ 1", (-1, 0, 1), -1), (1, "1,\\ 2,\\ 3,\\ 4", (1, 2, 3, 4), 1)])
def _(r, st, V, s):
    dom = list(range(-r, r + 1))
    c = 0
    for t in product(V, repeat=len(dom)):
        f = dict(zip(dom, t))
        c += all(f[-x] == s * f[x] for x in dom)
    k = len(V)
    assert c == (k ** (r + 1) if s > 0 else k ** r)
    D_ = ",\\ ".join(map(str, dom))
    nm = ("тэгш", "even") if s > 0 else ("сондгой", "odd")
    how = (f"$0$ болон эерэг оролтуудын утгыг чөлөөтэй авна. Энэ нь ${r + 1}$ оролт, тус бүрд ${k}$ боломж. Сөрөг оролтын утга үүгээр тодорхойлогдоно: ${k}^{r + 1} = {c}$.", f"The values at $0$ and at the positive inputs are free. That is ${r + 1}$ inputs with ${k}$ possible values each. The values at the negative inputs follow: ${k}^{r + 1} = {c}$.") if s > 0 else \
          (f"$f(0) = -f(0)$ тул $f(0) = 0$. Эерэг ${r}$ оролтын утгыг чөлөөтэй авна, тус бүрд ${k}$ боломж. Сөрөг оролтын утга эсрэг тоо болно: ${k}^{r} = {c}$.", f"$f(0) = -f(0)$, so $f(0) = 0$. The values at the ${r}$ positive inputs are free, with ${k}$ possible values each. At the negative inputs we get the opposite numbers: ${k}^{r} = {c}$.")
    return P(f"Функцийн тодорхойлогдох муж $\\{{{D_}\\}}$, бүх утга нь $\\{{{st}\\}}$ олонлогт оршино. Ийм хэдэн {nm[0]} функц байх вэ? Бүх утгыг заавал авах албагүй.",
             f"A function has the domain $\\{{{D_}\\}}$ and all its values lie in the set $\\{{{st}\\}}$. How many such functions are {nm[1]}? Not every value has to be used.",
             n(c), [w(k ** len(dom), "all-functions", "Энэ бол бүх функцийн тоо. Тэгш хэмийн нөхцөлийг тооцоогүй байна.", "That is the number of all functions. The symmetry has not been used."),
                    w(k ** r if s > 0 else k ** (r + 1), "zero-input", "$0$ оролтын утгыг чөлөөтэй авч болно. Түүнийг орхигдуулжээ." if s > 0 else "Сондгой функцэд $f(0) = 0$ байх ёстой. $0$ оролтод сонголт байхгүй.", "The value at the input $0$ is free. It has been left out." if s > 0 else "For an odd function $f(0)$ must be $0$. There is no freedom at the input $0$."),
                    w(k * (r + 1) if s > 0 else k * r, "added", "Боломжуудыг нэмжээ. Бие даасан боломжуудын тоог үржүүлнэ.", "The possibilities were added. Independent possibilities are multiplied."),
                    w(len(dom) * k, "added", "Оролт, гаралтын тоог үржүүлжээ. Оролт бүрийн боломжийг өөр хооронд нь үржүүлнэ.", "The numbers of inputs and outputs were multiplied. Multiply the possibilities of the inputs with each other.")],
             how, ("Аль оролтуудын утгыг чөлөөтэй авч болох вэ? Бусад нь юугаар тодорхойлогдох вэ?", "At which inputs is the value free? What fixes the others?"),
             [f"Eq({k}**{r + 1 if s > 0 else r}, {c})"])


@D.kind("figure", 3, [(4, 8), (4, 27), (2, 5)])
def _(p, c):
    x = sp.integer_nthroot(c, p - 1)[0]
    assert Q(x ** p, c) == x
    s = 4.0 / x
    f = lambda u: s * (abs(u) / s) ** p / c
    return P(f"Зурагт $f(x) = {F('x^' + str(p), c)}$ тэгш функцийн график дээр $A$, $B$ цэг $y$ тэнхлэгийн хувьд тэгш хэмтэй оршино. $\\angle AOB = 90^\\circ$, $O$ нь координатын эх. $AB$ хэрчмийн уртыг олоорой.",
             f"In the figure the points $A$ and $B$ of the graph of the even function $f(x) = {F('x^' + str(p), c)}$ are mirror images in the $y$-axis. $\\angle AOB = 90^\\circ$, where $O$ is the origin. Find the length of $AB$.",
             n(2 * x), [w(x, "half", "Энэ бол $B$ цэгийн $x$ координат. $AB$ түүнээс $2$ дахин урт.", "That is the $x$-coordinate of $B$. $AB$ is twice as long."),
                        w(f"${x if x > 1 else ''}\\sqrt{{2}}$", "side-ob", "Энэ бол $OB$ хэрчмийн урт.", "That is the length of $OB$."),
                        w(2 * c, "power-not-undone", f"$x^{p - 1} = {c}$ тэгшитгэлээс куб язгуур гаргаагүй байна." if p > 2 else "$x$-ийн утгыг дахин шалгаарай.", f"No cube root was taken in $x^{p - 1} = {c}$." if p > 2 else "Check the value of $x$ again."),
                        w(x * x, "area", "Энэ бол $AOB$ гурвалжны талбай.", "That is the area of triangle $AOB$.")],
             (f"$y$ тэнхлэг $\\angle AOB$-г хагаслах тул $OB$ нь $y$ тэнхлэгтэй $45^\\circ$ өнцөг үүсгэнэ. Иймд $B$ цэгт $y = x$: ${F('x^' + str(p), c)} = x$" + (f", $x^{p - 1} = {c}$" if p > 2 else "") + f", $x = {x}$. $AB = 2 \\cdot {x} = {2 * x}$.",
              f"The $y$-axis halves $\\angle AOB$, so $OB$ makes $45^\\circ$ with the $y$-axis. So $y = x$ at $B$: ${F('x^' + str(p), c)} = x$" + (f", $x^{p - 1} = {c}$" if p > 2 else "") + f", $x = {x}$. $AB = 2 \\cdot {x} = {2 * x}$."),
             ("Тэгш хэмээс болж $OB$ шулуун $x$ тэнхлэгтэй ямар өнцөг үүсгэх вэ?", "Because of the symmetry, what angle does $OB$ make with the $x$-axis?"),
             [f"Eq(Rational({x}**{p},{c}), {x})"],
             fig=sketch((-5, 5), (-.7, 5), [(f, -4.15, 4.15, OR)], {"O": (0, 0), "A": (-4, 4), "B": (4, 4)}, [seg("O", "A"), seg("O", "B"), seg("A", "B", dashed=True), ang("O", "A", "B", right=True)], show="AOB", height=190))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Давхар функц", "Compositions"),
         ("$(f \\circ g)(x) = f(g(x))$: эхлээд $g$, дараа нь $f$. Дотоод функцийн гаралт гадаад функцийн оролт болно.", "$(f \\circ g)(x) = f(g(x))$: first $g$, then $f$. The output of the inner function is the input of the outer one."),
         ("Хэмжигдэхүүн, мөнгө, дүрс, хувиргалтыг давхар функцээр холбох.", "Join measures, money, figures and moves by composition."),
         ("Завсрын хэмжигдэхүүнийг нэрлээд, дараагийн функцэд бүтнээр нь орлуулна.", "Name the quantity in the middle and put all of it into the next function."))


@E.kind("multi-step", 1, [(0,), (1,), (2,)])
def _(i):
    mn, en, ans, wr, wm, we, ck = [
        ("$P(S)$ нь $S$ талбайтай квадратын периметр. Талыг нь дундын хэмжигдэхүүн болгон ашиглаж, $P(S)$-ийг $S$-ээр илэрхийлээрэй.", "$P(S)$ is the perimeter of a square with area $S$. Use the side as the step in between and write $P(S)$ in terms of $S$.",
         "P(S) = 4\\sqrt{S}",
         [("P(S) = 4S", "root-lost", "$S$ бол тал биш, талбай. Эхлээд талыг олно.", "$S$ is the area, not the side. Find the side first."), ("P(S) = 2\\sqrt{S}", "two-sides", "Квадрат дөрвөн талтай.", "A square has four sides."), ("P(S) = 4S^2", "squared-for-root", "Тал нь талбайн квадрат биш, квадрат язгуур.", "The side is the square root of the area, not its square.")],
         "Талыг $a$ гэвэл $a = \\sqrt{S}$, периметр $4a$. Орлуулбал $P(S) = 4\\sqrt{S}$. Шалгалт: $P(9) = 12$.", "Let the side be $a$. Then $a = \\sqrt{S}$ and the perimeter is $4a$. So $P(S) = 4\\sqrt{S}$. Check: $P(9) = 12$.", "Eq(4*sqrt(9), 4*3)"),
        ("$P(d)$ нь $d$ диагональтай квадратын периметр. Талыг нь дундын хэмжигдэхүүн болгон ашиглаж, $P(d)$-г $d$-ээр илэрхийлээрэй. Хуваарьт язгуур үлдээхгүй.", "$P(d)$ is the perimeter of a square with diagonal $d$. Use the side as the step in between and write $P(d)$ in terms of $d$. Leave no root in the denominator.",
         "P(d) = 2\\sqrt{2}d",
         [("P(d) = 4\\sqrt{2}d", "side-diagonal-swapped", "Тал диагоналиас богино. $\\sqrt{2}$-оор үржүүлэх биш, хуваана.", "The side is shorter than the diagonal. Divide by $\\sqrt{2}$, do not multiply."), ("P(d) = 4d", "diagonal-as-side", "$d$ бол тал биш, диагональ.", "$d$ is the diagonal, not the side."), ("P(d) = \\frac{\\sqrt{2}}{2}d", "stopped-early", "Энэ бол нэг тал. Периметр $4$ талын нийлбэр.", "That is one side. The perimeter is the sum of $4$ sides.")],
         "Талыг $a$ гэвэл $d = a\\sqrt{2}$, $a = \\frac{\\sqrt{2}}{2}d$. Периметр $4a$ тул $P(d) = 2\\sqrt{2}d$.", "Let the side be $a$. Then $d = a\\sqrt{2}$ and $a = \\frac{\\sqrt{2}}{2}d$. The perimeter is $4a$, so $P(d) = 2\\sqrt{2}d$.", "Eq(2*sqrt(2)*(5*sqrt(2)), 4*5)"),
        ("$C(S)$ нь $S$ талбайтай дугуйг хүрээлсэн тойргийн урт. Радиусыг дундын хэмжигдэхүүн болгон ашиглаж, $C(S)$-ийг $S$ ба $\\pi$-ээр илэрхийлээрэй. Хуваарьт язгуур үлдээхгүй.", "$C(S)$ is the circumference of a circle with area $S$. Use the radius as the step in between and write $C(S)$ in terms of $S$ and $\\pi$. Leave no root in the denominator.",
         "C(S) = 2\\sqrt{\\pi S}",
         [("C(S) = 2\\pi S", "root-lost", "$S$ бол радиус биш, талбай. Эхлээд радиусыг олно.", "$S$ is the area, not the radius. Find the radius first."), ("C(S) = 2\\pi\\sqrt{S}", "pi-lost", "$S = \\pi r^2$ тул радиус олохдоо $\\pi$-д хуваана.", "$S = \\pi r^2$, so divide by $\\pi$ when finding the radius."), ("C(S) = \\sqrt{\\pi S}", "half", "Тойргийн урт $2\\pi r$. $2$ орхигджээ.", "The circumference is $2\\pi r$. The $2$ is missing.")],
         "Радиус $r = \\sqrt{\\frac{S}{\\pi}}$, тойргийн урт $2\\pi r$. Орлуулбал $C(S) = 2\\pi\\sqrt{\\frac{S}{\\pi}} = 2\\sqrt{\\pi S}$. Шалгалт: $S = 9\\pi$ бол $r = 3$, $C = 6\\pi$.", "The radius is $r = \\sqrt{\\frac{S}{\\pi}}$ and the circumference is $2\\pi r$. So $C(S) = 2\\pi\\sqrt{\\frac{S}{\\pi}} = 2\\sqrt{\\pi S}$. Check: for $S = 9\\pi$ we have $r = 3$ and $C = 6\\pi$.", "Eq(2*sqrt(pi*9*pi), 2*pi*3)")][i]
    return P(mn, en, f"${ans}$", [w(f"${a}$", b, c, d) for a, b, c, d in wr], (wm, we),
             ("Дундын хэмжигдэхүүнийг өгсөн үсгээр бичээд, дараагийн томьёонд орлуулаарай.", "Write the quantity in between in terms of the given letter and put it into the next formula."), [ck])


@E.kind("modelling", 2, [(500, 475), (480, 432), (450, 441)])
def _(a, b):
    p = 100 - Q(100 * b, a)
    assert p.q == 1
    return P(f"Нэг арилжааны цэгт $f(x) = {F('x', a)}$ дүрмээр төгрөгийг юань болгож, $g(y) = {b}y$ дүрмээр юанийг төгрөг болгоно. Нэг хүн $x$ төгрөгөө юань болгоод, шууд бүгдийг нь буцааж төгрөг болгов. $g(f(x))$ нь $x$-ээс хэдэн хувиар бага вэ?",
             f"An exchange office turns tugriks into yuan by the rule $f(x) = {F('x', a)}$ and yuan into tugriks by the rule $g(y) = {b}y$. A person changes $x$ tugriks into yuan and at once changes all of it back. By how many per cent is $g(f(x))$ less than $x$?",
             f"${p}\\%$",
             [w(f"${100 - p}\\%$", "what-is-left", "Энэ бол үлдсэн хувь. Асуусан нь хасагдсан хувь.", "That is the part that is left. The question asks for the part that is lost."),
              w(f"${a - b}\\%$", "difference-as-percent", f"Ханшийн зөрүү ${a - b}$ төгрөгийг хувь гэж бичжээ. Түүнийг ${a}$-тай харьцуулна.", f"The difference of the rates, ${a - b}$ tugriks, was written as per cent. Compare it with ${a}$."),
              w("$0\\%$", "taken-as-inverse", f"$g$ нь $f$-ийн урвуу функц биш. Урвуу нь ${a}y$ байх байсан.", f"$g$ is not the inverse of $f$. The inverse would be ${a}y$.")],
             (f"$g(f(x)) = {b} \\cdot {F('x', a)} = {F(b, a)}x = {dec_(Q(b, a))}x$. Мөнгөний ${100 - p}\\%$ нь үлдэх тул $100\\% - {100 - p}\\% = {p}\\%$ бага.",
              f"$g(f(x)) = {b} \\cdot {F('x', a)} = {F(b, a)}x = {dec_(Q(b, a))}x$. So ${100 - p}\\%$ of the money is left, which is $100\\% - {100 - p}\\% = {p}\\%$ less."),
             ("Давхар функцийг $x$-ийн үржигдэхүүнтэй нь бичээрэй.", "Write the composition as a number times $x$."), [f"Eq(100 - Rational(100*{b},{a}), {p})"])


def dec_(v):
    return f"{float(v):g}"


@E.kind("figure", 2, [(2, 1, -1, 3), (2, -2, 1, 3), (-2, 1, 1, -3)])
def _(a, b, c, d):
    u, v = a * d + b, c * b + d
    gap = abs(u - v)
    assert gap
    f, g = (lambda x: a * x + b), (lambda x: c * x + d)
    G6 = (-6, 6)
    return P("Зурагт $f$ (улбар шар) ба $g$ (цэнхэр) шугаман функцийн графикийг өгчээ. $y = f(g(x))$ ба $y = g(f(x))$ функцийн графикууд параллель шулуунууд болно. Тэдгээрийн босоо зай хэд вэ?",
             "The figure shows the graphs of the linear functions $f$ (orange) and $g$ (blue). The graphs of $y = f(g(x))$ and $y = g(f(x))$ are parallel lines. What is the vertical distance between them?",
             n(gap), [w(abs(b - d), "intercepts", "Энэ бол $f$ ба $g$-ийн сул гишүүдийн ялгавар. Давхар функцүүдийн сул гишүүдийг олоорой.", "That is the difference of the constant terms of $f$ and $g$. Find those of the two compositions."),
                      w(0, "same", "Дараалал солиход өөр функц гарна. Хоёуланг нь бичиж харьцуулаарай.", "Changing the order gives a different function. Write both and compare."),
                      w(abs(u), "one-constant", "Энэ нь зөвхөн $f(g(x))$-ийн сул гишүүнтэй холбоотой. Хоёр сул гишүүний ялгавар хэрэгтэй.", "This comes from the constant term of $f(g(x))$ alone. The difference of the two constant terms is needed."),
                      w(abs(u) + abs(v), "added", "Сул гишүүдийн тэмдгийг анхаарч, ялгаврыг нь авна.", "Watch the signs of the constant terms and take their difference.")],
             (f"Зургаас $f(x) = {lin(a, b)}$, $g(x) = {lin(c, d)}$. $f(g(x)) = {lin(a * c, u)}$, $g(f(x)) = {lin(a * c, v)}$. Налалт нь тэнцүү, босоо зай нь сул гишүүдийн зөрүү ${gap}$.",
              f"From the figure $f(x) = {lin(a, b)}$ and $g(x) = {lin(c, d)}$. $f(g(x)) = {lin(a * c, u)}$ and $g(f(x)) = {lin(a * c, v)}$. The slopes are equal, and the vertical distance is the difference of the constant terms, ${gap}$."),
             ("Хоёр функцийн томьёог графикаас уншаад, хоёр давхар функцийг бичээрэй. Эсвэл $x = 0$ үеийн утгыг олоорой.", "Read both formulas from the graphs and write the two compositions. Or find their values at $x = 0$."),
             [f"Eq(Abs(({a})*({d}) + ({b}) - (({c})*({b}) + ({d}))), {gap})"], fig=plane(x=G6, y=G6, **two(curve(f, G6, G6), curve(g, G6, G6))))


@E.kind("figure", 2, [(3, 5), (4, 1), (-2, 1)])
def _(p, q):
    s = 2 * (q - p)
    ln = lambda k: f"x {sg(k)}"
    r = lambda c: f"{2 * c} - x"
    t = 1.5
    near(2 * q - (2 * p - t), t + s)
    way = ("баруун", "right") if s > 0 else ("зүүн", "left")
    lo = min(p, q) - 2
    return P(f"Зурагт тоон шулуун дээр $M$, $N$ цэгийг өгчээ. $f$ функц $x$ тоо бүрийг $M$ цэгийн хувьд, $g$ функц $N$ цэгийн хувьд тэгш хэмтэй тоо руу илгээнэ. $(g \\circ f)(x)$-ийг олж хялбарчлаарай.",
             f"The figure shows the points $M$ and $N$ on a number line. The function $f$ sends every number $x$ to its mirror image in $M$, and $g$ sends it to its mirror image in $N$. Find $(g \\circ f)(x)$ and simplify it.",
             f"${ln(s)}$",
             [w(f"${ln(-s)}$", "wrong-order", "Энэ бол $(f \\circ g)(x)$. $(g \\circ f)(x)$-д $f$ эхэлж ажиллана.", "That is $(f \\circ g)(x)$. In $(g \\circ f)(x)$ the function $f$ works first."),
              w(f"${ln(q - p)}$", "single-distance", "$M$ ба $N$ хоорондох зайг нэг удаа авчээ. Томьёог орлуулж шалгаарай.", "The distance between $M$ and $N$ was used once. Check by substituting the formulas."),
              w(f"${2 * (p + q)} - x$", "sign-of-x", "Хоёр удаа хувиргахад $x$-ийн тэмдэг хоёр удаа солигдож, эерэг болно.", "Two reflections change the sign of $x$ twice, so it is positive again.")],
             (f"$M$ нь ${p}$, $N$ нь ${q}$. Цэг ба дүрсийн дундаж нь толины цэг тул $f(x) = {r(p)}$, $g(x) = {r(q)}$. $g(f(x)) = {2 * q} - ({r(p)}) = {ln(s)}$. Хоёр хувиргалт нийлээд {way[0]} тийш ${abs(s)}$ нэгж шилжилт болно.",
              f"$M$ is ${p}$ and $N$ is ${q}$. The mirror point is midway between a number and its image, so $f(x) = {r(p)}$ and $g(x) = {r(q)}$. $g(f(x)) = {2 * q} - ({r(p)}) = {ln(s)}$. Two reflections together are a shift of ${abs(s)}$ units to the {way[1]}."),
             ("$x$ ба $f(x)$-ийн дундаж нь $M$ цэгийн тоо. Эндээс $f(x)$-ийг бичээрэй.", "The number at $M$ is the mean of $x$ and $f(x)$. Use this to write $f(x)$."),
             [f"Eq(2*({q}) - (2*({p}) - 7), 7 + ({s}))"], fig=nline(lo, lo + 8 if max(p, q) + 2 <= lo + 8 else max(p, q) + 2, 1, [("M", p), ("N", q)]))


@E.kind("figure", 3, [(16, 1, 8), (12, 3, 4), (16, 2, 6)])
def _(R0, r1, k):
    assert Q(R0, r1) == 2 ** (k // 2) and k % 2 == 0
    R_ = 4.0
    pts, objs = {"O": (0, 0)}, []
    r = R_
    for j in range(3):
        objs.append(circle("O", r))
        if j < 2:
            h = r / sqrt(2)
            c = [(-h, -h), (h, -h), (h, h), (-h, h)]
            for i, v in enumerate(c):
                pts[f"s{j}{i}"] = v
            objs += [seg(f"s{j}{i}", f"s{j}{(i + 1) % 4}") for i in range(4)]
            r = h
    return P(f"${R0}$ см радиустай тойрогт квадрат, квадратад тойрог, тэр тойрогт дахин квадрат багтаах мэтээр үргэлжлүүлнэ. Зурагт эхний хоёр квадратыг харуулав. Тойргийн радиус ${r1}$ см болох хүртэл нийт хэдэн квадрат зурах вэ?",
             f"A square is drawn inside a circle with radius ${R0}$ cm, a circle inside the square, again a square inside that circle, and so on, always touching. The figure shows the first two squares. How many squares are drawn until the radius of a circle is ${r1}$ cm?",
             n(k), [w(k // 2, "halved-each-time", "Нэг алхамд радиус $2$ дахин биш, $\\sqrt{2}$ дахин багасна.", "In one step the radius becomes $\\sqrt{2}$ times smaller, not $2$ times."),
                    w(2 * k, "circles-too", "Энэ тоонд тойргууд ч орсон байна. Зөвхөн квадратуудыг тоолно.", "This counts the new circles too. Count the squares only."),
                    w(k + 1, "off-by-one", "Энэ бол эхнийхийг оруулсан тойргуудын тоо.", "That is the number of circles with the first one included.")],
             (f"$r$ радиустай тойрогт багтсан квадратын тал $f(r) = r\\sqrt{{2}}$, $a$ талтай квадратад багтсан тойргийн радиус $g(a) = {F('a', 2)}$. Нэг квадратын дараа радиус $g(f(r)) = \\frac{{r}}{{\\sqrt{{2}}}}$, хоёр квадратын дараа ${F('r', 2)}$ болно. ${R0} : {r1} = {R0 // r1} = 2^{k // 2}$ тул $2 \\cdot {k // 2} = {k}$ квадрат.",
              f"The square inside a circle of radius $r$ has side $f(r) = r\\sqrt{{2}}$, and the circle inside a square of side $a$ has radius $g(a) = {F('a', 2)}$. After one square the radius is $g(f(r)) = \\frac{{r}}{{\\sqrt{{2}}}}$ and after two squares ${F('r', 2)}$. ${R0} : {r1} = {R0 // r1} = 2^{k // 2}$, so $2 \\cdot {k // 2} = {k}$ squares are needed."),
             ("Нэг тойргоос дараагийн тойрог руу шилжих давхар функцийг бичээрэй. Хоёр алхмын дараа юу болох вэ?", "Write the composition that leads from one circle to the next. What happens after two steps?"),
             [f"Eq({R0}/sqrt(2)**{k}, {r1})"], fig=geo_fig(pts, objs, height=190))


@E.kind("reverse", 3, [(3, 4, 5), (2, 3, 4), (4, -6, 3)])
def _(a, d, c):
    b = Q((c - 1) * d, a - 1)
    assert b.q == 1 and a * b + d == c * d + b
    x0 = Q(-d, a - 1)
    return P(f"$f(x) = {lin(a, d)}$ ба $g(x) = {c}x + b$. Бүх $x$-ийн хувьд $f(g(x)) = g(f(x))$ байх $b$-г олоорой.",
             f"$f(x) = {lin(a, d)}$ and $g(x) = {c}x + b$. Find $b$ for which $f(g(x)) = g(f(x))$ for every $x$.",
             n(b), [w(d, "same-constant", f"$b = {d}$ үед сул гишүүд ${a * d + d}$ ба ${c * d + d}$ болж, тэнцэхгүй.", f"With $b = {d}$ the constant terms are ${a * d + d}$ and ${c * d + d}$, which are not equal."),
                    w(c * d, "b-lost", f"$g(f(x))$-ийн сул гишүүнд $b$ өөрөө бас нэмэгдэнэ: ${c * d} + b$, харин $f(g(x))$-д $b$ нь {W(a, 'ins')} үржигдэнэ.", f"In $g(f(x))$ the number $b$ itself is added too: ${c * d} + b$. In $f(g(x))$ it is multiplied by ${a}$."),
                    w(-b, "sign", "Тэгшитгэлийн гишүүдийг шилжүүлэхдээ тэмдгийг алджээ.", "A sign was lost when the terms were moved across."),
                    w(d + c - a, "slopes-difference", "Сул гишүүдийг бичээд тэнцүүлээрэй.", "Write the two constant terms and set them equal.")],
             (f"$f(g(x)) = {a * c}x + {a}b {sg(d)}$, $g(f(x)) = {a * c}x {sg(c * d)} + b$. Тэнцүүлбэл ${a}b {sg(d)} = {c * d} + b$, {'' if a == 2 else f'${a - 1}b = {(c - 1) * d}$, '}$b = {rat(b)}$." + (f" Энэ үед хоёр функц хоёулаа $x = {rat(x0)}$-{sf(x0, 'acc')} хэвээр үлдээнэ." if x0.q == 1 else ""),
              f"$f(g(x)) = {a * c}x + {a}b {sg(d)}$ and $g(f(x)) = {a * c}x {sg(c * d)} + b$. Then ${a}b {sg(d)} = {c * d} + b${'' if a == 2 else f', ${a - 1}b = {(c - 1) * d}$'} and $b = {rat(b)}$." + (f" Now both functions leave $x = {rat(x0)}$ where it is." if x0.q == 1 else "")),
             ("Хоёр давхар функцийг бичээд, сул гишүүдийг нь тэнцүүлээрэй.", "Write both compositions and make their constant terms equal."),
             [f"Eq({a}*({b}) + ({d}), {c}*({d}) + ({b}))"])


@E.kind("multi-step", 3, [(4, 7), (8, 13), (16, 21)])
def _(a, b):
    seen, q, ans = {(1, 0)}, deque([((1, 0), 0)]), None
    while q:
        (u, v), s = q.popleft()
        if (u, v) == (a, b):
            ans = s
            break
        for t in ((u, v + 1), (2 * u, 2 * v)):
            if t[0] <= a and t[1] <= b and t not in seen:
                seen.add(t)
                q.append((t, s + 1))
    k = int(log2(a))
    hi, rem = b // a, b % a
    plus = hi + bin(rem).count("1")
    assert ans == k + plus
    # the steps, greedily: how many +1 before each doubling
    ds = [hi] + [int(c) for c in format(rem, f"0{k}b")]
    u, v, chain, cm = 1, 0, ["x"], []
    for i, d_ in enumerate(ds):
        if d_:
            v += d_
            chain.append(f"{'' if u == 1 else u}x + {v}")
        if i < k:
            u, v = 2 * u, 2 * v
            chain.append(f"{u}x + {v}" if v else f"{u}x")
    assert (u, v) == (a, b) and len(chain) == ans + 1
    ar = "$, $".join(chain)
    return P(f"$f(x) = x + 1$, $g(x) = 2x$. $x$-ээс эхэлж, $f$ ба $g$-г дурын дарааллаар хэдэн ч удаа хэрэглэж болно. ${a}x + {b}$-{sf(b, 'acc')} гаргахын тулд нийт хамгийн багадаа хэдэн удаа хэрэглэх вэ?",
             f"$f(x) = x + 1$ and $g(x) = 2x$. Start from $x$ and use $f$ and $g$ as many times as you like, in any order. What is the least total number of uses that gives ${a}x + {b}$?",
             n(ans), [w(k + b, "all-ones-last", f"Эхлээд бүх үржүүлэлтийг хийгээд, дараа нь $1$-ийг ${b}$ удаа нэмжээ. $1$-ийг эрт нэмбэл $g$ түүнийг томруулна.", f"This doubles first and then uses $f$ again and again, ${b}$ times. A $1$ added early is made larger by $g$."),
                      w(plus, "doublings-lost", "Энэ бол зөвхөн $f$-ийн тоо. $g$-г ч тоолно.", "That counts only $f$. The uses of $g$ count too."),
                      w(ans + 1, "not-least", "Үүнээс нэгээр цөөн удаа хэрэглэж болно. Томоос нь буцаж бодоорой.", "One use fewer is enough. Work backwards from the result."),
                      w(k, "ones-lost", "Энэ бол зөвхөн $g$-ийн тоо.", "That counts only $g$.")],
             (f"${a} = 2^{k}$ тул $g$-г ${k}$ удаа хэрэглэнэ. Нэмсэн $1$ бүр дараагийн үржүүлэлтүүдээр томорно. Хамгийн цөөн алхам: ${ar}$. Энд $g$-г ${k}$ удаа, $f$-ийг ${plus}$ удаа хэрэглэсэн, нийт ${ans}$.",
              f"${a} = 2^{k}$, so $g$ is used ${k}$ times. Every $1$ that is added grows with the doublings after it. The shortest way is ${ar}$. Here $g$ is used ${k}$ times and $f$ is used ${plus}$ times, ${ans}$ in all."),
             ("Буцаж бодоорой: сул гишүүн сондгой бол сүүлийн алхам юу байсан бэ?", "Work backwards: if the constant term is odd, what was the last step?"), [f"Eq({k} + {plus}, {ans})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Урвуу функц", "Inverse functions"),
          ("$f(a) = b$ бол $f^{-1}(b) = a$. Урвуу функц байхын тулд өөр оролтууд өөр гаралт өгөх ёстой.", "If $f(a) = b$, then $f^{-1}(b) = a$. For an inverse, different inputs must give different outputs."),
          ("Урвуу функцийг томьёогүйгээр ч хэрэглэж, өнцөг, талбай, эзэлхүүнтэй холбох.", "Use inverse functions even without a formula, with angles, areas and volumes."),
          ("Оролт, гаралтын үүргийг солино. График дээр $(a, b)$ цэг $(b, a)$ болно.", "Swap the roles of input and output. On the graph $(a, b)$ becomes $(b, a)$."))


@F_.kind("figure", 1, [([(-5, -2), (-3, 4), (-1, 1), (1, 3), (2, 5), (5, -3)],), ([(-5, 4), (-3, 1), (-2, -4), (2, 3), (5, 0)],), ([(-5, 0), (-4, 3), (-2, -3), (0, -1), (1, 5), (3, 1), (5, 4)],)])
def _(V):
    s = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(V, V[1:])]
    turn = [V[i + 1] for i in range(len(s) - 1) if s[i] * s[i + 1] < 0]
    k = len(turn) + 1
    xs = ",\\ ".join(str(t[0]) for t in turn)
    zeros = sum(1 for a, b in zip(V, V[1:]) if a[1] * b[1] < 0)
    return P("Зурагт $f$ функцийн бүтэн график байна. Тодорхойлогдох мужийг дараалсан завсруудад хуваана. Завсар бүр дээр $f$ урвуутай байх ёстой. Хамгийн багадаа хэдэн завсар хэрэгтэй вэ? Зэргэлдээ завсрууд нэг төгсгөлтэй байж болно.",
             "The figure shows the whole graph of a function $f$. Its domain is cut into intervals, one after another, so that $f$ has an inverse on each of them. What is the least number of intervals needed? Neighbouring intervals may share an end point.",
             n(k), [w(k - 1, "cuts-for-pieces", "Энэ бол хуваах цэгийн тоо. Завсрын тоо нэгээр олон.", "That is the number of cuts. There is one more interval than cuts."),
                    w(len(s), "every-corner", "График илүү эгц эсвэл илүү налуу болсон ч чиглэл нь хэвээр бол хуваах хэрэггүй.", "No cut is needed where the graph only gets steeper or flatter and keeps its direction."),
                    w(k + 1 if k + 1 != len(s) else k + 2, "one-too-many", "Өсөхөөс буурахад, эсвэл буурахаас өсөхөд шилжих цэг бүр дээр л хуваана.", "Cut only where the graph changes from rising to falling or from falling to rising.")],
             (f"График зөвхөн өсөх, эсвэл зөвхөн буурах завсар дээр $f$ урвуутай. График $x = {xs}$ үед чиглэлээ солино. Энэ ${k - 1}$ цэгээр хуваахад ${k}$ завсар гарна.",
              f"$f$ has an inverse on an interval where the graph only rises or only falls. The graph changes direction at $x = {xs}$. These ${k - 1}$ points cut the domain into ${k}$ intervals."),
             ("Хэвтээ шулуун графикийн нэг хэсгийг хоёр удаа огтлох ёсгүй.", "No horizontal line may cross one piece of the graph twice."), [f"Eq({len(turn)} + 1, {k})"],
             fig=plane(x=(-6, 6), y=(-6, 6), paths=[V]))


@F_.kind("reverse", 2, [(35, 10), (54, 12), (90, 15)])
def _(d, N):
    assert [k for k in range(3, 99) if k * (k - 3) == 2 * d] == [N]
    dv = [k for k in range(3, 40) if k * (k - 1) == 2 * d]
    return P(f"$n$ талт гүдгэр олон өнцөгтийн диагоналийн тоог $f(n)$ гэе. $f^{{-1}}({d})$ утгыг олоорой.",
             f"Let $f(n)$ be the number of diagonals of a convex polygon with $n$ sides. Find the value $f^{{-1}}({d})$.",
             n(N), [w(3 - N, "outside-domain", "Энэ нь тэгшитгэлийн нөгөө шийд. Талын тоо $3$-аас багагүй натурал тоо байна.", "That is the other solution of the equation. The number of sides is a natural number that is at least $3$."),
                    w(d * (d - 3) // 2, "f-for-inverse", f"Энэ бол $f({d})$. Энд ${d}$ нь оролт биш, гаралт.", f"That is $f({d})$. Here ${d}$ is an output, not an input."),
                    w(f"\\frac{{1}}{{{d * (d - 3) // 2}}}".join("$$"), "reciprocal", f"$f^{{-1}}$ бол $\\frac{{1}}{{f}}$ биш.", "$f^{-1}$ is not $\\frac{1}{f}$.")],
             (f"$n$ орой бүрээс $n - 3$ диагональ гарч, диагональ бүр хоёр удаа тоологдоно: $f(n) = {F('n(n - 3)', 2)}$. $f^{{-1}}({d})$ нь ${d}$ диагональтай олон өнцөгтийн талын тоо: $n(n - 3) = {2 * d}$, ${N} \\cdot {N - 3} = {2 * d}$ тул $n = {N}$.",
              f"Each of the $n$ vertices has $n - 3$ diagonals, and each diagonal is counted twice: $f(n) = {F('n(n - 3)', 2)}$. $f^{{-1}}({d})$ is the number of sides of a polygon with ${d}$ diagonals: $n(n - 3) = {2 * d}$ and ${N} \\cdot {N - 3} = {2 * d}$, so $n = {N}$."),
             (f"$f^{{-1}}({d})$ гэдэг нь ${d}$ диагональтай олон өнцөгтийн юу вэ?", f"What does $f^{{-1}}({d})$ tell about a polygon with ${d}$ diagonals?"),
             [f"Eq(Rational({N}*({N} - 3),2), {d})"])


WAY = [("аялагч", "hiker", 8, 12, Q(4, 5), 5), ("дугуйчин", "cyclist", 36, 60, Q(3, 2), 16), ("завьчин", "rower", 4, 14, Q(5, 2), 4)]


@F_.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    m, e, a, b, t, v = WAY[i]
    D_ = lambda q: f"{float(q):g}"
    assert Q(b - a) / t == v
    u = lambda q: (f"${q}$ км/ц", f"${q}$ km/h")
    return P(f"Нэг {m} гарснаасаа хойш $t$ цагт $f(t)$ км зам туулсан. Замын $A$ цэг гарааны цэгээс ${a}$ км, $B$ цэг ${b}$ км зайд байна. $f^{{-1}}({b}) - f^{{-1}}({a}) = {D_(t)}$. {m.capitalize()} $A$-аас $B$ хүртэл ямар дундаж хурдтай явсан бэ?",
             f"A {e} covers $f(t)$ km in the first $t$ hours of a trip. Along the route the point $A$ is ${a}$ km and the point $B$ is ${b}$ km from the start. $f^{{-1}}({b}) - f^{{-1}}({a}) = {D_(t)}$. What is the average speed of the {e} from $A$ to $B$?",
             u(v), [w(u(D_((b - a) * t)), "multiplied", "Замыг хугацаагаар үржүүлжээ. Хурд олохдоо хуваана.", "The distance was multiplied by the time. For a speed, divide."),
                    w(u(D_(t / (b - a))), "upside-down", "Хугацааг замд хуваажээ. Энэ бол $1$ км-т зарцуулсан цаг.", "The time was divided by the distance. That is the number of hours for $1$ km."),
                    w(u(D_(b / t)), "whole-way", f"$A$-аас $B$ хүртэлх зам ${b}$ км биш, ${b} - {a} = {b - a}$ км.", f"The way from $A$ to $B$ is not ${b}$ km but ${b} - {a} = {b - a}$ km.")],
             (f"$f$ хугацаанаас замыг олдог тул $f^{{-1}}$ замаас хугацааг олно. $f^{{-1}}({a})$ нь $A$-д, $f^{{-1}}({b})$ нь $B$-д хүрэх хугацаа. Иймд $A$-аас $B$ хүртэл ${D_(t)}$ цаг явсан. Зам нь ${b} - {a} = {b - a}$ км, дундаж хурд ${b - a} \\div {D_(t)} = {v}$ км/ц.",
              f"$f$ turns time into distance, so $f^{{-1}}$ turns distance into time. $f^{{-1}}({a})$ is the time taken to reach $A$ and $f^{{-1}}({b})$ the time taken to reach $B$. So the way from $A$ to $B$ takes ${D_(t)}$ hours. It is ${b} - {a} = {b - a}$ km long, and the average speed is ${b - a} \\div {D_(t)} = {v}$ km/h."),
             (f"$f^{{-1}}({b})$ нь ямар хэмжигдэхүүн вэ: зам уу, хугацаа юу?", f"What quantity is $f^{{-1}}({b})$: a distance or a time?"),
             [f"Eq(({b} - {a})/Rational({t.p},{t.q}), {v})"])


INV = [("f(x - 3) + 2", "f^{-1}(x - 2) + 3", [("f^{-1}(x - 3) + 2", "nothing-swapped"), ("f^{-1}(x + 2) - 3", "both-signs"), ("f^{-1}(x + 3) - 2", "undone-in-place")], lambda f: (lambda x: f(x - 3) + 2), lambda F1: (lambda x: F1(x - 2) + 3), "y - 2 = f(x - 3)", "x - 3 = f^{-1}(y - 2)"),
       ("f(x + 4) - 1", "f^{-1}(x + 1) - 4", [("f^{-1}(x + 4) - 1", "nothing-swapped"), ("f^{-1}(x - 1) + 4", "both-signs"), ("f^{-1}(x - 4) + 1", "undone-in-place")], lambda f: (lambda x: f(x + 4) - 1), lambda F1: (lambda x: F1(x + 1) - 4), "y + 1 = f(x + 4)", "x + 4 = f^{-1}(y + 1)"),
       ("2f(x) - 6", "f^{-1}\\left(\\frac{x + 6}{2}\\right)", [("2f^{-1}(x) - 6", "nothing-swapped"), ("f^{-1}(2x - 6)", "both-signs"), ("\\frac{1}{2}f^{-1}(x) + 3", "undone-in-place")], lambda f: (lambda x: 2 * f(x) - 6), lambda F1: (lambda x: F1((x + 6) / 2)), "\\frac{y + 6}{2} = f(x)", "x = f^{-1}\\left(\\frac{y + 6}{2}\\right)")]
FBI = {"nothing-swapped": ("$f$-ийг $f^{-1}$-ээр солиод л орхижээ. Урвуулахад хэвтээ, босоо чиглэл байраа солино.", "Only $f$ was replaced by $f^{-1}$. Taking the inverse swaps horizontal and vertical."),
       "both-signs": ("Өөрчлөлтүүд эсрэг чиглэлд орсон байна. $f(x) = x$ гэж авч шалгаарай.", "The changes go the wrong way. Test with $f(x) = x$."),
       "undone-in-place": ("Алхмыг буцаасан боловч доторх, гаднах байрыг нь солиогүй байна. $f(x) = 2x + 1$ гэж авч шалгаарай.", "The steps were undone, but the inside and the outside were not swapped. Test with $f(x) = 2x + 1$.")}


@F_.kind("multi-step", 3, [(0,), (1,), (2,)])
def _(i):
    g, ok, wr, G, GI, l1, l2 = INV[i]
    for f, F1 in ((lambda x: x ** 3, cbrt), (lambda x: 2 * x + 1, lambda y: (y - 1) / 2)):
        near(GI(F1)(G(f)(.7)), .7)
    return P(f"$f$ функц $f^{{-1}}$ урвуутай, $g(x) = {g}$. $g^{{-1}}(x)$-ийг $f^{{-1}}$-ээр илэрхийлээрэй.",
             f"The function $f$ has the inverse $f^{{-1}}$, and $g(x) = {g}$. Write $g^{{-1}}(x)$ in terms of $f^{{-1}}$.",
             f"$g^{{-1}}(x) = {ok}$", [w(f"$g^{{-1}}(x) = {v}$", t, *FBI[t]) for v, t in wr],
             (f"$y = {g}$ тэнцэтгэлийг $x$-ийн хувьд бодно: ${l1}$, ${l2}$. Үсгүүдийг солибол $g^{{-1}}(x) = {ok}$. " + ("Босоо шилжилт хэвтээ болж, хэвтээ шилжилт босоо болжээ." if i < 2 else "Гадна байсан үржүүлэгч ба нэмэгдэхүүн дотор нь орлоо."),
              f"Solve $y = {g}$ for $x$: ${l1}$, ${l2}$. Swapping the letters gives $g^{{-1}}(x) = {ok}$. " + ("The vertical shift has become horizontal and the horizontal one vertical." if i < 2 else "The factor and the number outside have moved inside.")),
             (f"$y = {g}$ гэж бичээд, эхлээд $f(\\ldots)$-г тусгаарлаарай.", f"Write $y = {g}$ and first get $f(\\ldots)$ alone."),
             [["Eq((7 - 3)**3 + 2 - 2, (7 - 3)**3)", "Eq((7 + 4)**3 - 1 + 1, (7 + 4)**3)", "Eq((2*7**3 - 6 + 6)/2, 7**3)"][i]])


@F_.kind("figure", 3, [(4, 10, 6), (5, 12, 7), (3, 8, 5)])
def _(a, S, b):
    assert Q(b * b - a * a, 2) == S
    s = 5.0 / b
    f = lambda x: s * (1 + (b - 1) * (x / s / a) ** 2)
    g = lambda x: s * a * sqrt(max(0, x / s - 1) / (b - 1))
    return P(f"Зурагт $y = f(x)$ (улбар шар) ба $y = f^{{-1}}(x)$ (цэнхэр) функцийн графикийг өгчээ. $f$-ийн график дээрх $A({a},\\ b)$ цэгийг $y = x$ шулууны хувьд тэгш хэмтэй хувиргахад $B$ цэг гарна. $b > {a}$, $OAB$ гурвалжны талбай ${S}$. $b$-г олоорой.",
             f"The figure shows the graphs of $y = f(x)$ (orange) and $y = f^{{-1}}(x)$ (blue). The point $A({a},\\ b)$ of the graph of $f$ is reflected in the line $y = x$, which gives $B$. $b > {a}$, and the area of triangle $OAB$ is ${S}$. Find $b$.",
             n(b), [w(Q(2 * S, a), "as-right-triangle", f"$OAB$-г ${a}$ ба $b$ катеттай тэгш өнцөгт гурвалжин гэж үзжээ.", f"This takes $OAB$ for a right triangle with legs ${a}$ and $b$."),
                    w(b * b, "root-lost", "Энэ бол $b^2$.", "That is $b^2$."),
                    w(b - a, "difference", f"Энэ бол $b - {a}$.", f"That is $b - {a}$.")],
             (f"$B(b,\\ {a})$. $OAB$ гурвалжныг $b$ талтай квадратад багтааж, булангийн гурван гурвалжныг хасна: $b^2 - {F(f'{a}b', 2)} - {F(f'{a}b', 2)} - {F(f'(b - {a})^2', 2)} = {F(f'b^2 - {a * a}', 2)}$. Энэ нь ${S}$ тул $b^2 = {2 * S + a * a}$, $b = {b}$.",
              f"$B(b,\\ {a})$. Put the triangle $OAB$ into a square with side $b$ and take away the three corner triangles: $b^2 - {F(f'{a}b', 2)} - {F(f'{a}b', 2)} - {F(f'(b - {a})^2', 2)} = {F(f'b^2 - {a * a}', 2)}$. This is ${S}$, so $b^2 = {2 * S + a * a}$ and $b = {b}$."),
             ("$B$ цэгийн координатыг бичээрэй. Гурвалжныг квадратад багтаагаад илүү хэсгийг хасаарай.", "Write the coordinates of $B$. Put the triangle into a square and take away the extra parts."),
             [f"Eq({b}**2 - 2*Rational({a}*{b},2) - Rational(({b} - {a})**2,2), {S})"],
             fig=sketch((-.4, 6.2), (-.4, 6.2), [(f, 0, s * a * 1.08, OR), (g, s, 6.1, BL)], {"O": (0, 0), "A": (s * a, s * b), "B": (s * b, s * a)}, [polygon("O", "A", "B")], show="OAB", height=220))


@F_.kind("figure", 2, [(70,), (55,), (25,)])
def _(t):
    ans = abs(90 - 2 * t)
    b = -2.0 if t > 45 else 1.4
    x0 = -b / tan(radians(t))
    f = lambda x: tan(radians(t)) * x + b
    lo, hi = max(-5, x0 - (1.3 if t > 45 else 1.2)), x0 + 5.5 * cos(radians(t))
    pts = {"q": (x0, 0), "p1": (lo, f(lo)), "p2": (hi, f(hi)), "xx": (x0 + 2, 0)}
    d = t - (90 - t)
    assert abs(d) == ans and ans < 90
    return P(f"Зурагт $y = f(x)$ шугаман функцийн график $x$ тэнхлэгийн эерэг чиглэлтэй ${t}^\\circ$ өнцөг үүсгэнэ. Хоёр тэнхлэгийн нэгж тэнцүү. $y = f(x)$ ба $y = f^{{-1}}(x)$ графикуудын хоорондох хурц өнцөг хэдэн градус вэ?",
             f"In the figure the graph of the linear function $y = f(x)$ makes an angle of ${t}^\\circ$ with the positive direction of the $x$-axis. The units on the two axes are equal. How many degrees is the acute angle between the graphs of $y = f(x)$ and $y = f^{{-1}}(x)$?",
             n(ans), [w(90 - t, "other-line", "Энэ бол $f^{-1}$-ийн график $x$ тэнхлэгтэй үүсгэх өнцөг.", "That is the angle of the graph of $f^{-1}$ with the $x$-axis."),
                      w(abs(t - 45), "half", "Энэ бол $f$-ийн график ба $y = x$ шулууны хоорондох өнцөг. Нөгөө график нөгөө талд нь мөн ийм өнцөг үүсгэнэ.", "That is the angle between the graph of $f$ and the line $y = x$. The other graph makes the same angle on the other side."),
                      w(90, "perpendicular", "Урвуу функцийн график анхны графикт перпендикуляр байх албагүй.", "The graph of the inverse need not be perpendicular to the first graph."), w(180 - t, "supplement", "Энэ бол хамар өнцөг.", "That is the supplementary angle.")],
             (f"$y = x$ шулуун $x$ тэнхлэгтэй $45^\\circ$ үүсгэнэ. Түүний хувьд толин дүрс авахад $x$ ба $y$ тэнхлэг байраа солих тул $f^{{-1}}$-ийн график $x$ тэнхлэгтэй $90^\\circ - {t}^\\circ = {90 - t}^\\circ$ үүсгэнэ. Хоорондох өнцөг ${max(t, 90 - t)}^\\circ - {min(t, 90 - t)}^\\circ = {ans}^\\circ$.",
              f"The mirror line $y = x$ makes $45^\\circ$ with the $x$-axis. Reflecting in it swaps the $x$-axis and the $y$-axis, so the graph of $f^{{-1}}$ makes $90^\\circ - {t}^\\circ = {90 - t}^\\circ$ with the $x$-axis. The angle between the graphs is ${max(t, 90 - t)}^\\circ - {min(t, 90 - t)}^\\circ = {ans}^\\circ$."),
             ("$f^{-1}$-ийн графикийг $y = x$ шулууны хувьд толин дүрс болгож зураарай. Тэр $x$ тэнхлэгтэй ямар өнцөг үүсгэх вэ?", "Draw the graph of $f^{-1}$ as the mirror image in $y = x$. What angle does it make with the $x$-axis?"),
             [f"Eq(Abs({t} - (90 - {t})), {ans})"],
             fig=sketch((-4.2, 4.2), (-3.2, 4), (), pts, [seg("p1", "p2", color=OR), ang("q", "xx", "p2", f"{t}°" if t > 45 else None)], texts=() if t > 45 else [(x0 + 2.15, .45, f"{t}°")], height=200))


@F_.kind("figure", 3, [(27, 6, 8), (125, 10, 6), (64, 6, 9)])
def _(V, h, H):
    r = sp.integer_nthroot(V, 3)[0]
    a = Q(h, int(r))
    ans = (Q(H) / a) ** 3
    assert ans == Q(V) * Q(H, h) ** 3
    rad = sqrt(3 * V / (pi * h))
    assert 1 < rad < 6
    top, wl = 5.0, 3.0
    pts = {"S": (0, 0), "A": (-2.6, top), "B": (2.6, top), "T": (0, top), "W": (0, wl), "C": (-2.6 * wl / top, wl), "D": (2.6 * wl / top, wl), "m": (.55, wl * .55)}
    return P(f"Зурагт орой нь доош харсан конус хэлбэртэй аягыг өгчээ. $V$ см³ ус хийхэд усны гүн $f(V)$ см болно. $f({V}) = {h}$. $f^{{-1}}({H})$ утгыг олоорой.",
             f"The figure shows a cup in the shape of a cone with its tip down. When $V$ cm³ of water is poured in, the water is $f(V)$ cm deep. $f({V}) = {h}$. Find the value $f^{{-1}}({H})$.",
             n(ans), [w(Q(V * H, h), "linear", "Эзэлхүүн гүнд шууд пропорционал биш. Гүн өсөхөд усны гадаргуу ч томорно.", "The volume is not proportional to the depth. As the water rises its surface grows too."),
                      w(Q(V * H * H, h * h), "square", "Уртын харьцааг квадрат зэрэгт дэвшүүлжээ. Эзэлхүүнд куб зэрэг хэрэгтэй.", "The ratio of the lengths was squared. For volumes it has to be cubed."),
                      w(f"$\\frac{{1}}{{{H}}}$", "reciprocal", "$f^{-1}$ бол урвуу тоо биш, урвуу функц.", "$f^{-1}$ is the inverse function, not a reciprocal."), w(H ** 3, "ratio-lost", "Уртын харьцааг ашиглаагүй байна.", "The ratio of the lengths has not been used.")],
             (f"$f^{{-1}}({H})$ нь гүн ${H}$ см байх усны эзэлхүүн. ${H}$ см ба ${h}$ см гүн усны конусууд төстэй, харьцаа ${rat(Q(H, h))}$. Эзэлхүүний харьцаа түүний куб: $f^{{-1}}({H}) = {V} \\cdot \\left({rat(Q(H, h))}\\right)^3 = {rat(ans)}$.",
              f"$f^{{-1}}({H})$ is the volume of water that is ${H}$ cm deep. The cones of water with depths ${H}$ cm and ${h}$ cm are similar, with ratio ${rat(Q(H, h))}$. Volumes have the cube of this ratio: $f^{{-1}}({H}) = {V} \\cdot \\left({rat(Q(H, h))}\\right)^3 = {rat(ans)}$."),
             (f"$f^{{-1}}({H})$-д ${H}$ нь гүн үү, эзэлхүүн үү?", f"In $f^{{-1}}({H})$, is ${H}$ a depth or a volume?"),
             [f"Eq({V}*Rational({H},{h})**3, {ans})"],
             fig=geo_fig(pts, [circle("T", 2.6, ry=.6), seg("S", "A"), seg("S", "B"), arc("W", 2.6 * wl / top, 180, 360, ry=.36, color=BL), arc("W", 2.6 * wl / top, 0, 180, ry=.36, dashed=True, color=BL), seg("S", "W", dashed=True, color=BL)], height=190))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олж, дүгнэлтийг шалгах", "Find the mistake, test the claim"),
         ("Дүгнэлт бүрийг нэг тоо, нэг цэг эсвэл эсрэг жишээгээр шалгана.", "Test every claim with a number, a point or a counterexample."),
         ("Тэгш хэм, давхар функц, урвуу функцийн түгээмэл алдааг олж засах.", "Find and correct the common mistakes about symmetry, composition and inverses."),
         ("Ганц таарсан утга баталгаа биш. Ганц таараагүй утга хангалттай эсрэг жишээ.", "One matching value proves nothing. One that fails is enough to refute a claim."))


@G.kind("find-the-mistake", 2, [(3, 8, -1, 0), (-2, -6, 1, 3), (5, 9, 7, 0)])
def _(k, u, v, bad):
    # g = f + k with f odd; g(-3) = u, g(-1) = v
    V = [(-3, u), (-1, v), (0, bad), (1, 2 * k - v), (3, 2 * k - u)]
    assert bad != k and len({v, u, 2 * k - v, 2 * k - u}) == 4
    t = [table(("$x$", "$g(x)$"), [(f"${a}$", f"${b}$") for a, b in V])] * 2
    s = 2 * k
    b_ = lambda x: f"({x})" if x < 0 else str(x)
    return P(f"$f$ нь сондгой функц, $g(x) = f(x) + c$. Хүснэгтэд $g$-ийн утгуудыг өгсөн боловч яг нэг утга буруу. Түүний оронд байх ёстой зөв утгыг бичээрэй.{t[0]}",
             f"$f$ is an odd function and $g(x) = f(x) + c$. The table gives values of $g$, but exactly one of them is wrong. Write the correct value that belongs in its place.{t[1]}",
             n(k), [w(s, "sum-of-pair", f"Энэ бол $g(x) + g(-x) = 2c$. $g(0) = c$ байна.", f"That is $g(x) + g(-x) = 2c$. But $g(0) = c$."),
                    w(0 if bad != 0 else -k, "odd-forgets-shift", "$f(0) = 0$, гэхдээ хүснэгт $f$-ийг биш, $g$-г өгсөн." if bad != 0 else "$c$-ийн тэмдгийг дахин шалгаарай: $g(x) + g(-x) = 2c$.", "$f(0) = 0$, but the table is about $g$, not $f$." if bad != 0 else "Check the sign of $c$ again: $g(x) + g(-x) = 2c$."),
                    w(bad, "value-of-table", "Энэ бол хүснэгтийн буруу утга.", "That is the wrong value of the table.")],
             (f"$f(-x) = -f(x)$ тул $g(x) + g(-x) = 2c$. ${2 * k - v} + {b_(v)} = {s}$, ${2 * k - u} + {b_(u)} = {s}$: хоёр хос хоёулаа таарч, $c = {k}$ гарна. $f(0) = 0$ тул $g(0)$ нь ${k}$ байх ёстой. Хүснэгтэд түүний оронд ${bad}$ гэжээ.",
              f"$f(-x) = -f(x)$, so $g(x) + g(-x) = 2c$. ${2 * k - v} + {b_(v)} = {s}$ and ${2 * k - u} + {b_(u)} = {s}$: both pairs agree and give $c = {k}$. $f(0) = 0$, so $g(0)$ must be ${k}$. The table has ${bad}$ there."),
             ("Эсрэг тоон оролттой хос утгуудыг нэмээрэй.", "Add the values at opposite inputs."), [f"Eq(({u}) + ({2 * k - u}), 2*({k}))", f"Eq(({v}) + ({2 * k - v}), 2*({k}))"])


@G.kind("find-the-mistake", 2, [(2, -1, 3, 2), (3, 4, -2, 3), (5, 2, 1, 5)])
def _(p, q, r, bad):
    ry = f"{'' if abs(r) == 1 else abs(r)}y"
    sr, nr = ("+", "-") if r > 0 else ("-", "+")
    top = lin(p, q)
    L = [f"y(x {sg(r)}) = {top}", f"xy {sr} {ry} = {top}", f"xy - {p}x = {q} {nr} {ry}", f"x(y - {p}) = {q} {nr} {ry}", f"x = {F(f'{q} {nr} {ry}', f'y - {p}')}"]
    ch = [lambda x, y: y * (x + r) - p * x - q, lambda x, y: x * y + r * y - p * x - q, lambda x, y: x * y - p * x - q + r * y, lambda x, y: x * (y - p) - q + r * y, lambda x, y: x - (q - r * y) / (y - p)]
    if bad == 2:
        L[1:] = [f"xy {sg(r)} = {top}", f"xy - {p}x = {q} {sg(-r)}", f"x(y - {p}) = {q - r}", f"x = {F(q - r, f'y - {p}')}"]
        ch[1] = lambda x, y: x * y + r - p * x - q
        fx = ("Хаалт нээхэд $y$-г хоёр гишүүнд хоёуланд нь үржүүлнэ.", "When the brackets are opened, $y$ multiplies both terms.")
        rt = f"xy {sr} {ry} = {top}"
    elif bad == 3:
        L[2:] = [f"xy + {p}x = {q} {nr} {ry}", f"x(y + {p}) = {q} {nr} {ry}", f"x = {F(f'{q} {nr} {ry}', f'y + {p}')}"]
        ch[2] = lambda x, y: x * y + p * x - q + r * y
        fx = (f"${p}x$ гишүүнийг нөгөө тал руу шилжүүлэхэд тэмдэг нь солигдоно.", f"The term ${p}x$ changes its sign when it is moved to the other side.")
        rt = f"xy - {p}x = {q} {nr} {ry}"
    else:
        rt = L[4]
        L[4] = f"x = {q} {nr} {ry} - (y - {p})"
        ch[4] = lambda x, y: x - (q - r * y - (y - p))
        fx = (f"$x$ нь $(y - {p})$-ээр үржигдсэн тул хасахгүй, хуваана.", f"$x$ is multiplied by $(y - {p})$, so divide by it, do not subtract it.")
    x0 = 2.7
    y0 = (p * x0 + q) / (x0 + r)
    st = [abs(c(x0, y0)) < 1e-9 for c in ch]
    assert all(st[:bad - 1]) and not st[bad - 1]
    t = rows([f"${e}$" for e in L], ("Мөр", "Line"), ("Бодолт", "Working"))
    num = {1: "Эхний", 2: "Хоёр дахь", 3: "Гурав дахь", 4: "Дөрөв дэх", 5: "Тав дахь"}
    ot = [j for j in (3, 4, 5, 2, 1) if j != bad]
    lab = lambda j: (f"${j}$ дүгээр мөр өмнөх мөрөөсөө зөв гарсан.", f"Line ${j}$ follows correctly from the line before it.") if j > 1 else ("Энэ бол $y = f(x)$-ийг хуваариар нь үржүүлсэн зөв мөр.", "This is $y = f(x)$ multiplied by the denominator, which is right.")
    return P(f"$f(x) = {F(top, 'x ' + sg(r))}$ функцийн урвууг олохын тулд сурагч $y = f(x)$-ийг $x$-ийн хувьд бодов. Алдаатай эхний мөрийн дугаарыг бичээрэй.{t[0]}",
             f"To find the inverse of $f(x) = {F(top, 'x ' + sg(r))}$ a pupil solved $y = f(x)$ for $x$. Write the number of the first wrong line.{t[1]}",
             n(bad), [w(j, "later-or-earlier-line", *lab(j)) for j in ot[:4]],
             (f"{num[bad]} мөр буруу. {fx[0]} Зөв нь ${rt}$.", f"The {['', 'first', 'second', 'third', 'fourth', 'fifth'][bad]} line is wrong. {fx[1]} It should be ${rt}$."),
             ("Мөр бүрийг өмнөхтэй нь харьцуулаарай. Нэг тоо, жишээ нь $x = 1$, орлуулж шалгаж болно.", "Compare each line with the one before it. You can test with a number, for example $x = 1$."),
             [f"Eq({bad}, {st.index(False) + 1})"])


@G.kind("find-the-mistake", 3, [(2, -1), (3, 2), (4, -3)])
def _(a, b):
    x = sp.symbols("x")
    sol = sorted(sp.solve(sp.Eq((x - b) * (a * x + b), a), x))
    assert len(sol) == 2 and all(s.is_rational for s in sol)
    A_, B_, C_ = a, b - a * b, -b * b - a
    s1 = f"x = {rat(sol[0])},\\ x = {rat(sol[1])}"
    q = f"{a}x^2 {'+' if B_ > 0 else '-'} {'' if abs(B_) == 1 else abs(B_)}x {sg(C_)} = 0"
    return P(f"$f(x) = {lin(a, b)}$. Сарнай $f^{{-1}}(x)$ гэдэг нь $\\frac{{1}}{{f(x)}}$ гэж бодсон нь буруу. Гэвч энэ хоёр зарим $x$-д тэнцүү утгатай. Ийм бүх $x$-ийг олоорой.",
             f"$f(x) = {lin(a, b)}$. Sarnai thinks that $f^{{-1}}(x)$ means $\\frac{{1}}{{f(x)}}$, which is wrong. Still, the two have equal values for some $x$. Find all such $x$.",
             f"${s1}$",
             [w(f"$x = {rat(-sol[1])},\\ x = {rat(-sol[0])}$", "signs", "Тэмдгүүд эсрэг байна. Хариугаа хоёр томьёонд орлуулж шалгаарай.", "The signs are reversed. Put your answers into both formulas."),
              w(f"$x = {rat(sol[0] if sol[1] in (1, -1) else sol[1])}$", "one-solution", "Квадрат тэгшитгэл хоёр шийдтэй. Нөгөөг нь орхигдуулжээ.", "The quadratic equation has two solutions. One is missing."),
              w("$x = -1,\\ x = 1$" if a != 2 else "$x = -1,\\ x = \\frac{3}{2}$", "own-reciprocal", "Эдгээр тоог хоёр томьёонд орлуулж үзээрэй: утгууд тэнцүү гарахгүй нь бий.", "Put these numbers into both formulas: they do not both give equal values."),
              w(f"$x = {rat(Q(-b, a))}$", "zero-of-f", "Энд $f(x) = 0$ тул $\\frac{1}{f(x)}$ утгагүй.", "Here $f(x) = 0$, so $\\frac{1}{f(x)}$ has no value.")],
             (f"$f^{{-1}}(x) = {F(f'x {sg(-b)}', a)}$, $\\frac{{1}}{{f(x)}} = {F(1, lin(a, b))}$. Тэнцүүлбэл $(x {sg(-b)})({lin(a, b)}) = {a}$, ${q}$. Шийдүүд нь $x = {rat(sol[0])}$, $x = {rat(sol[1])}$.",
              f"$f^{{-1}}(x) = {F(f'x {sg(-b)}', a)}$ and $\\frac{{1}}{{f(x)}} = {F(1, lin(a, b))}$. Setting them equal gives $(x {sg(-b)})({lin(a, b)}) = {a}$, that is ${q}$. The solutions are $x = {rat(sol[0])}$ and $x = {rat(sol[1])}$."),
             ("Зөв урвуу функцийг олоод, $\\frac{1}{f(x)}$-тэй тэнцүүлээрэй.", "Find the correct inverse and set it equal to $\\frac{1}{f(x)}$."),
             [f"Eq({A_}*{S_(s)}**2 + ({B_})*{S_(s)} + ({C_}), 0)" for s in sol] + [f"Eq(({S_(s)} - ({b}))/{a}, 1/({a}*{S_(s)} + ({b})))" for s in sol])


@G.kind("find-the-mistake", 2, [(3, 2, "x^3 - 2x^2", "x - 2", "x^2"), (3, -3, "x^3 + 3x^2", "x + 3", "x^2"), (4, 5, "x^4 - 5x^3", "x - 5", "x^3")])
def _(d, h, top, bot, red):
    x = sp.symbols("x")
    T, B_ = (sp.sympify(t.replace("^", "**").replace("2x", "2*x").replace("3x", "3*x").replace("5x", "5*x")) for t in (top, bot))
    assert sp.cancel(T / B_) == x ** (d - 1) and B_.subs(x, h) == 0
    nm = ("тэгш", "even") if d == 3 else ("сондгой", "odd")
    v = abs(h) ** (d - 1) * (1 if d == 3 else -1)
    return P(f"$f(x) = {F(top, bot)}$. Болд үүнийг ${red}$ болгож хялбарчлаад, $f$-ийг {nm[0]} функц гэжээ. Энэ нь буруу. $f$-ийн тодорхойлогдох мужаас дахин нэг $x$-ийг хасвал функц үнэхээр {nm[0]} болно. Тэр $x$-ийг олоорой.",
             f"$f(x) = {F(top, bot)}$. Bold simplified this to ${red}$ and called $f$ an {nm[1]} function. That is wrong. If one more $x$ is taken out of the domain of $f$, the function really becomes {nm[1]}. Find that $x$.",
             n(-h), [w(h, "already-out", f"$x = {h}$ үед хуваарь тэг тул тэр цэг мужид аль хэдийн байхгүй.", f"At $x = {h}$ the denominator is zero, so this point is not in the domain anyway."),
                     w(0, "zero", "$0$-ийн эсрэг тоо нь өөрөө тул тэр цэг саад болохгүй.", "$0$ is its own opposite, so this point does no harm."),
                     w(h ** 2, "value-for-input", "Энэ бол оролт биш. Мужид хосгүй үлдсэн $x$-ийг хайгаарай.", "That is not the input. Look for the $x$ whose partner is missing from the domain.")],
             (f"$f({h})$ тодорхойлогдохгүй, харин $f({-h}) = {v}$. Тэгш хэм биелэхийн тулд $x$ мужид байвал $-x$ ч бас мужид байх ёстой. Иймд $x = {-h}$-{sf(h, 'acc')} хасна.",
              f"$f({h})$ is not defined, but $f({-h}) = {v}$. For the symmetry, whenever $x$ is in the domain, $-x$ must be in it too. So $x = {-h}$ has to be taken out."),
             ("$f$ ямар $x$-д тодорхойлогдохгүй вэ? Тэр тооны эсрэг тоон дээр яах вэ?", "For which $x$ is $f$ not defined? What happens at the opposite number?"),
             [f"Eq({bot.replace('x', f'({h})')}, 0)", f"Eq(({top.replace('x', f'*({-h})').lstrip('*').replace('^', '**').replace('+ *', '+ ').replace('- *', '- ')})/({bot.replace('x', f'({-h})')}), {v})"])


CL = [(0, "$f$ функц бүх бодит тоон дээр өсдөг бол $f^{-1}$ ч тодорхойлогдох муж дээрээ өснө.", "If $f$ is increasing on all real numbers, then $f^{-1}$ is increasing on its domain.",
       "Өсдөг функц урвуутай. $y = x$ шулууны хувьд тэгш хэмтэй хувиргахад зүүнээс баруун тийш өгсдөг график өгссөн хэвээр үлдэнэ.", "An increasing function has an inverse. Reflecting in the line $y = x$ keeps a graph that rises from left to right rising.",
       {1: ("Өсдөг хэд хэдэн графикийг $y = x$ шулууны хувьд тэгш хэмтэй хувиргаж үзээрэй.", "Reflect a few rising graphs in the line $y = x$."), 2: ("$f(x) = 2x$ ба $f^{-1}(x) = \\frac{x}{2}$ хоёулаа өсдөг.", "$f(x) = 2x$ and $f^{-1}(x) = \\frac{x}{2}$ are both increasing.")}),
      (1, "$f$ ба $f^{-1}$ функцийн графикуудын бүх ерөнхий цэг $y = x$ шулуун дээр оршино.", "All common points of the graphs of $f$ and $f^{-1}$ lie on the line $y = x$.",
       "$f(x) = x^3$ үед ерөнхий цэгүүд бүгд $y = x$ дээр байна. Харин $f(x) = \\frac{1}{x}$ өөрийнхөө урвуу тул $(2,\\ \\frac{1}{2})$ мэтийн бүх цэг нь ерөнхий.", "For $f(x) = x^3$ all common points are on $y = x$. But $f(x) = \\frac{1}{x}$ is its own inverse, so all its points are common, for example $(2,\\ \\frac{1}{2})$.",
       {0: ("$f(x) = \\frac{1}{x}$ функцийг шалгаарай. Түүний урвуу нь юу вэ?", "Test $f(x) = \\frac{1}{x}$. What is its inverse?"), 2: ("$f(x) = 2x$-ийн хувьд ерөнхий цэг нь зөвхөн $(0,\\ 0)$.", "For $f(x) = 2x$ the only common point is $(0,\\ 0)$.")}),
      (2, "Бүх бодит тоон дээр тодорхойлогдсон тэгш функц урвуутай байна.", "An even function that is defined for all real numbers has an inverse.",
       "Тэгш функцэд $f(1) = f(-1)$ тул хоёр өөр оролт ижил гаралттай. Энэ гаралтаас буцах ганц хариу байхгүй.", "For an even function $f(1) = f(-1)$, so two different inputs have the same output. There is no single way back from it.",
       {0: ("$f(x) = x^2$ функцийг хэвээ шулуунаар шалгаарай.".replace("хэвээ ", "хэвтээ "), "Test $f(x) = x^2$ with a horizontal line."), 1: ("$x^2$ нь $x \\ge 0$ үед урвуутай, гэхдээ тэр үед тэгш функц биш болно.", "$x^2$ has an inverse for $x \\ge 0$, but then it is no longer an even function.")})]


@G.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    r, mn, en, ym, ye, fb = CL[i]
    return P(f"«{mn}» {HOW[0]}", f"“{en}” {HOW[1]}", ASN[r],
             [(ASN[k], "claim", fb[k]) for k in range(3) if k != r] + [(("энэ мэдээллээр шийдэж болохгүй", "cannot be decided"), "claim", ("Гурван үгийн нэгээр хариулна. Хэд хэдэн жишээ шалгаарай.", "Answer with one of the three words. Test a few examples."))],
             (ym, ye), ("Хялбар хэдэн функц авч, графикийг нь төсөөлөөрэй.", "Take a few simple functions and picture their graphs."), None)


@G.kind("figure", 3, [("ccw",), ("cw",), ("half",)])
def _(h):
    V = [(-5, -4), (-2, 1), (4, 3)]
    mp = {"ccw": lambda p: (-p[1], p[0]), "cw": lambda p: (p[1], -p[0]), "half": lambda p: (-p[0], -p[1])}[h]
    M = {"x = 0": lambda p: (-p[0], p[1]), "y = 0": lambda p: (p[0], -p[1]), "y = x": lambda p: (p[1], p[0]), "y = -x": lambda p: (-p[1], -p[0])}
    inv = {(y, x) for x, y in V}
    hit = [k for k, m in M.items() if {m(mp(p)) for p in V} == inv]
    ok = {"ccw": "x = 0", "cw": "y = 0", "half": "y = -x"}[h]
    assert hit == [ok]
    W_ = [mp(p) for p in V]
    a, b = V[2]
    fb = {"x = 0": ("Энэ шулуунд цэнхэр графикийн $x$ координатын тэмдэг солигдоно.", "This line changes the sign of the $x$-coordinates of the blue graph."), "y = 0": ("Энэ шулуунд цэнхэр графикийн $y$ координатын тэмдэг солигдоно.", "This line changes the sign of the $y$-coordinates of the blue graph."),
          "y = x": ("Энэ шулуун $f$-ийн графикийг $f^{-1}$-ийнх болгоно. Гэтэл цэнхэр график $f$-ийнх биш.", "This line turns the graph of $f$ into that of $f^{-1}$. But the blue graph is not the graph of $f$."), "y = -x": ("Энэ шулуунд координатууд байраа сольж, хоёулаа тэмдгээ солино.", "This line swaps the coordinates and changes both signs.")}
    return P("Зурагт улбар шар нь $y = f(x)$ функцийн график. Болд $y = f^{-1}(x)$-ийн графикийг зурах гээд цэнхэр графикийг зурсан нь буруу. Цэнхэр графикийг нэг шулууны хувьд тэгш хэмтэй хувиргавал зөв график гарна. Тэр шулууны тэгшитгэлийг бичээрэй.",
             "In the figure the orange graph is $y = f(x)$. Bold wanted to draw the graph of $y = f^{-1}(x)$ and drew the blue one, which is wrong. A reflection of the blue graph in one line gives the right graph. Write the equation of that line.",
             f"${ok}$", [w(f"${k}$", "wrong-mirror", *fb[k]) for k in M if k != ok],
             (f"$f$-ийн ${pt(a, b)}$ цэг $f^{{-1}}$-д ${pt(b, a)}$ болох ёстой. Болдын графикт түүнд ${pt(*mp((a, b)))}$ цэг харгалзана. " + {"ccw": "Зөвхөн $x$-ийн тэмдэг өөр тул $y$ тэнхлэг, өөрөөр хэлбэл $x = 0$ шулууны хувьд хувиргана.", "cw": "Зөвхөн $y$-ийн тэмдэг өөр тул $x$ тэнхлэг, өөрөөр хэлбэл $y = 0$ шулууны хувьд хувиргана.", "half": "Координатууд байраа сольж, тэмдгээ сольсон тул $y = -x$ шулууны хувьд хувиргана."}[h],
              f"The point ${pt(a, b)}$ of $f$ must become ${pt(b, a)}$ for $f^{{-1}}$. In Bold’s graph it is the point ${pt(*mp((a, b)))}$. " + {"ccw": "Only the sign of $x$ differs, so reflect in the $y$-axis, the line $x = 0$.", "cw": "Only the sign of $y$ differs, so reflect in the $x$-axis, the line $y = 0$.", "half": "The coordinates are swapped and their signs changed, so reflect in the line $y = -x$."}[h]),
             ("$f$-ийн нэг төгсгөлийн цэг $f^{-1}$-ийн графикт хаана байх ёстой вэ? Цэнхэр графикт тэр хаана байна вэ?", "Where must an end point of $f$ go on the graph of $f^{-1}$? Where is it on the blue graph?"),
             [f"Eq({a} - {b}, 1)", {"ccw": f"Eq(-({mp((a, b))[0]}), {b})", "cw": f"Eq(-({mp((a, b))[1]}), {a})", "half": f"Eq(-({mp((a, b))[0]}), {a})"}[h]],
             fig=plane(x=(-6, 6), y=(-6, 6), **two([V], [W_])))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Функцийн хувиргалт, давхар функц, урвуу функц бусад бүлэгтэй уулзана.", "Transformations, compositions and inverses meet the other strands of the course."),
         ("Функцийн санааг өгөгдөл, дараалал, геометр, магадлалтай холбож бодох.", "Join ideas about functions with data, sequences, geometry and probability."),
         ("Юу оролт, юу гаралт болохыг эхлээд тодорхойлно.", "Decide first what the input is and what the output is."))


@H.kind("modelling", 2, [(Q(9, 10), 4), (Q(18, 5), 10), (Q(27, 5), 20)])
def _(p, q):
    a = p / Q(9, 5)
    b = q - 32 * a
    d = lambda v: dec_(v)
    ln = lambda a, b, x: f"{'' if a == 1 else d(a)}{x} {'-' if b < 0 else '+'} {d(abs(b))}"
    ok = f"N = {ln(a, b, 'F')}"
    return P(f"Нэг тоглоомд зориулж шинэ температурын хэмжүүр зохиожээ. Цельсийн $C$ градус шинэ хэмжүүрээр $N = {ln(p, q, 'C')}$, Фаренгейтээр $F = 1.8C + 32$ болно. $N$-ийг $F$-ээр илэрхийлж, $N = aF + b$ хэлбэрээр бичээрэй.",
             f"A game uses an invented temperature scale. $C$ degrees Celsius are $N = {ln(p, q, 'C')}$ on the new scale and $F = 1.8C + 32$ in degrees Fahrenheit. Write $N$ in terms of $F$, in the form $N = aF + b$.",
             f"${ok}$",
             [w(f"$N = {ln(a, q, 'F')}$", "32-forgotten", f"$F$-ээс $C$ рүү шилжихэд эхлээд $32$-ыг хасна. $F = 32$ үед $N = {q}$ байх ёстой.", f"On the way from $F$ to $C$ take away $32$ first. At $F = 32$ we must get $N = {q}$."),
              w(f"$N = {ln(p * Q(9, 5), p * 32 + q, 'F')}$", "no-inverse", "$C$-ийн оронд $1.8F + 32$ тавьжээ. Энд урвуу функц хэрэгтэй.", "$1.8F + 32$ was put in place of $C$. Here the inverse function is needed."),
              w(f"$N = {ln(a, q - 32, 'F')}$", "32-not-scaled", f"$32$ нь ${d(a)}$-аар үржигдэнэ.".replace("-аар үржигдэнэ", " дахин авагдана"), f"The $32$ has to be multiplied by ${d(a)}$ as well.")],
             (f"Урвуу функц: $C = {F('F - 32', '1.8')}$. Орлуулбал $N = {d(p)} \\cdot {F('F - 32', '1.8')} + {q} = {'' if a == 1 else d(a)}(F - 32) + {q} = {ln(a, b, 'F')}$. Шалгалт: $C = 0$ үед $F = 32$, $N = {q}$.",
              f"The inverse is $C = {F('F - 32', '1.8')}$. Substituting gives $N = {d(p)} \\cdot {F('F - 32', '1.8')} + {q} = {'' if a == 1 else d(a)}(F - 32) + {q} = {ln(a, b, 'F')}$. Check: at $C = 0$ we have $F = 32$ and $N = {q}$."),
             ("Эхлээд $C$-г $F$-ээр илэрхийлээрэй.", "First write $C$ in terms of $F$."), [f"Eq({S_(a)}*(Rational(9,5)*15 + 32) + {S_(b)}, {S_(p)}*15 + {q})"])


@H.kind("figure", 3, [(120, (40, 60, 70, 80, 90), "q3"), (180, (40, 45, 50, 60, 80), "iqr"), (210, (50, 60, 70, 80, 90), "med")])
def _(d, B_, ask):
    lo, q1, me, q3, hi = B_
    rnd = {"q3": Q(d, q1), "iqr": Q(d, q1) - Q(d, q3), "med": Q(d, me)}[ask]
    # eleven cars with these five numbers
    v = [lo, lo + 1, q1, q1 + 1, q1 + 2, me, me + 1, me + 2, q3, q3 + 1, hi]
    t = sorted(Q(d, x) for x in v)
    assert v == sorted(v) and {"q3": t[8], "iqr": t[8] - t[2], "med": t[5]}[ask] == rnd
    nm = {"q3": ("дээд квартил", "upper quartile"), "iqr": ("квартил хоорондын далайц", "interquartile range"), "med": ("медиан", "median")}[ask]
    h = lambda x: (f"${rat(x)}$ цаг", f"${rat(x)}$ h")
    wr = {"q3": [w(h(Q(d, q3)), "order-kept", "Хурд өсөхөд хугацаа буурна. Хурдны дээд квартилд хугацааны доод квартил харгалзана.", "When the speed grows the time falls. The upper quartile of the speeds gives the lower quartile of the times."), w(h(Q(d, lo)), "greatest", "Энэ бол хамгийн их хугацаа.", "That is the greatest time."), w(h(Q(d, me)), "median", "Энэ бол хугацааны медиан.", "That is the median of the times.")],
          "iqr": [w(h(Q(d, q3 - q1)), "range-into-formula", "Квартил хоорондын далайцыг хурд мэт орлуулжээ. Квартил тус бүрийг хувиргана.", "The interquartile range was used like a speed. Each quartile has to be changed on its own."), w(h(Q(d, lo) - Q(d, hi)), "whole-range", "Энэ бол хамгийн их, хамгийн бага хугацааны ялгавар.", "That is the difference of the greatest and the least time."), w(h(Q(d, q1)), "one-quartile", "Энэ бол хугацааны дээд квартил.", "That is the upper quartile of the times.")],
          "med": [w(h(Q(d, q1)), "quartile", "Энэ бол хугацааны дээд квартил.", "That is the upper quartile of the times."), w(h(Q(d, hi)), "least", "Энэ бол хамгийн бага хугацаа.", "That is the least time."), w(h(Q(d, lo)), "greatest", "Энэ бол хамгийн их хугацаа.", "That is the greatest time.")]}[ask]
    why = {"q3": (f"$t = {F(d, 'v')}$ буурдаг функц тул дараалал эсрэгээр эргэнэ. Хугацааны дээд квартил хурдны доод квартил ${q1}$ км/ц-д харгалзана: ${F(d, q1)} = {rat(rnd)}$ цаг.", f"$t = {F(d, 'v')}$ is a decreasing function, so the order is turned round. The upper quartile of the times belongs to the lower quartile of the speeds, ${q1}$ km/h: ${F(d, q1)} = {rat(rnd)}$ h."),
           "iqr": (f"$t = {F(d, 'v')}$ буурдаг функц тул дараалал эсрэгээр эргэнэ. Дээд квартил ${F(d, q1)} = {rat(Q(d, q1))}$ цаг, доод квартил ${F(d, q3)} = {rat(Q(d, q3))}$ цаг. Квартил хоорондын далайц ${rat(Q(d, q1))} - {rat(Q(d, q3))} = {rat(rnd)}$ цаг.", f"$t = {F(d, 'v')}$ is a decreasing function, so the order is turned round. The upper quartile is ${F(d, q1)} = {rat(Q(d, q1))}$ h and the lower one ${F(d, q3)} = {rat(Q(d, q3))}$ h. The interquartile range is ${rat(Q(d, q1))} - {rat(Q(d, q3))} = {rat(rnd)}$ h."),
           "med": (f"$t = {F(d, 'v')}$ буурдаг функц тул дараалал эсрэгээр эргэнэ. Дундах машин дундаа үлдэнэ: ${F(d, me)} = {rat(rnd)}$ цаг.", f"$t = {F(d, 'v')}$ is a decreasing function, so the order is turned round. The car in the middle stays in the middle: ${F(d, me)} = {rat(rnd)}$ h.")}[ask]
    return P(f"$11$ машин ${d}$ км замыг тус бүр тогтмол хурдтай туулав. Зурагт машинуудын хурдны хайрцган диаграммыг өгчээ. Машин бүрийн хугацаа $t = {F(d, 'v')}$ цаг. Хугацаануудын {nm[0]} хэд вэ?",
             f"$11$ cars drove the same road of ${d}$ km, each at its own steady speed. The figure shows the box plot of their speeds. The time of a car is $t = {F(d, 'v')}$ hours. What is the {nm[1]} of the times?",
             h(rnd), wr, why,
             ("Хамгийн хурдан машины хугацаа хамгийн бага байна. Машинуудыг хугацаагаар нь жагсаавал дараалал яаж өөрчлөгдөх вэ?", "The fastest car has the least time. How does the order change when the cars are sorted by time?"),
             [f"Eq({ {'q3': f'Rational({d},{q1})', 'iqr': f'Rational({d},{q1}) - Rational({d},{q3})', 'med': f'Rational({d},{me})'}[ask] }, {rnd})"],
             fig=boxplots([(None, *B_)], (30, 100), 5 if q1 == 45 else 10, ("Хурд, км/ц", "Speed, km/h")))


@H.kind("figure", 3, [((1, 1), (4, 3), 2, 4), ((-4, -2), (0, 1), 5, 1), ((-1, 4), (3, 2), -2, -4)])
def _(A_, B_, h, k):
    u, v = B_[0] - A_[0], B_[1] - A_[1]
    S = abs(u * k - v * h)
    P4 = [A_, B_, (B_[0] + h, B_[1] + k), (A_[0] + h, A_[1] + k)]
    assert abs(sum(P4[i][0] * P4[(i + 1) % 4][1] - P4[(i + 1) % 4][0] * P4[i][1] for i in range(4))) == 2 * S
    W0, H0 = [max(p[i] for p in P4) - min(p[i] for p in P4) for i in (0, 1)]
    out = W0 * H0 - S
    g = f"y = f({mv(h)}){end(k)}"
    return P(f"Зурагт $y = f(x)$ функцийн бүтэн график болох $AB$ хэрчмийг өгчээ. График шулуун замаар, эргэхгүйгээр шилжиж ${g}$ функцийн график болов. Хэрчмийн туулж өнгөрсөн дүрсийн талбайг олоорой.",
             f"The figure shows the segment $AB$, the whole graph of $y = f(x)$. It moves in a straight way, without turning, and becomes the graph of ${g}$. Find the area of the region that the segment sweeps over.",
             n(S), [w(abs(u * k), "vertical-only", "Зөвхөн босоо шилжилтийг тооцжээ. Хэвтээ шилжилт ч талбайг өөрчилнө.", "Only the vertical shift was counted. The horizontal shift changes the area too."),
                    w(Q(S, 2), "triangle", "Энэ бол параллелограммын хагас буюу гурвалжны талбай.", "That is half of the parallelogram, a triangle."),
                    w(abs(u * k) + abs(v * h) if abs(u * k) + abs(v * h) != S else abs(abs(u * k) - abs(v * h)), "sign", "Шилжилт хэрчмийн чиглэлтэй хэрхэн харьцаж байгааг зургаас шалгаарай.", "Check in a drawing how the shift lies compared with the segment."),
                    w(W0 * H0, "box", "Энэ бол дүрсийг багтаасан тэгш өнцөгтийн талбай. Булангийн илүү хэсгүүдийг хасна.", "That is the rectangle around the region. Take away the extra corners.")],
             (f"$A$, $B$ цэг ${pt(*P4[3])}$, ${pt(*P4[2])}$ цэгт очно. Туулсан дүрс нь параллелограмм. Түүнийг багтаасан ${W0} \\times {H0}$ тэгш өнцөгтийн талбай ${W0 * H0}$, булангийн илүү хэсгүүдийн нийлбэр ${out}$. Талбай ${W0 * H0} - {out} = {S}$.",
              f"$A$ and $B$ go to ${pt(*P4[3])}$ and ${pt(*P4[2])}$. The region is a parallelogram. The ${W0} \\times {H0}$ rectangle around it has area ${W0 * H0}$, and the extra corner parts have area ${out}$ in all. The area is ${W0 * H0} - {out} = {S}$."),
             ("Хэрчмийн анхны ба эцсийн байрлалыг зурж, дөрвөн төгсгөлийг холбоорой.", "Draw the first and the last position of the segment and join the four end points."),
             [f"Eq(Abs({u}*({k}) - ({v})*({h})), {S})", f"Eq({W0 * H0} - {out}, {S})"],
             fig=plane(x=(-6, 6), y=(-6, 6), paths=[[A_, B_]], points=[(*A_, "A"), (*B_, "B")]))


@H.kind("multi-step", 3, [(10, 100, 100), (10, 100, 1000), (100, 1000, 3000)])
def _(a, b, N):
    rd = lambda n_, s: (n_ + s // 2) // s * s
    L = [i for i in range(1, N + 1) if rd(rd(i, a), b) != rd(i, b)]
    c = len(L)
    f0, f1 = L[0], L[a // 2 - 1]
    blocks = c // (a // 2)
    assert f1 - f0 == a // 2 - 1
    nm = {10: ("аравт", "ten"), 100: ("зуут", "hundred"), 1000: ("мянгат", "thousand")}
    ex = f0 + 1
    return P(f"$f(n)$ нь $n$ натурал тоог {nm[a][0]} хүртэл, $g(n)$ нь {nm[b][0]} хүртэл тоймлоно. Яг голд байгаа тоог их тал руу нь тоймлоно. $1$-ээс ${N}$ хүртэлх хэдэн натурал $n$ тооны хувьд $g(f(n)) \\ne g(n)$ байх вэ?",
             f"$f(n)$ rounds a natural number $n$ to the nearest {nm[a][1]} and $g(n)$ rounds it to the nearest {nm[b][1]}. A number exactly in the middle is rounded up. For how many natural numbers $n$ from $1$ to ${N}$ is $g(f(n)) \\ne g(n)$?",
             n(c), [w(a // 2 if blocks > 1 else 1, "first-block-only" if blocks > 1 else "one-example", f"Энэ нь зөвхөн эхний ${b}$ тооны доторх. Ийм бүлэг нийт ${blocks}$ бий." if blocks > 1 else "Ганц жишээ олоод зогсжээ. Хажуугийн тоонуудыг ч шалгаарай.", f"That covers only the first ${b}$ numbers. There are ${blocks}$ such groups." if blocks > 1 else "One example is not all. Check the numbers next to it too."),
                    w(0, "same", f"$n = {ex}$-{sf(ex, 'acc')} шалгаарай: $f({ex}) = {rd(ex, a)}$.", f"Test $n = {ex}$: $f({ex}) = {rd(ex, a)}$."),
                    w(c + blocks, "middle-included", f"$n = {f1 + 1}$ үед хоёр арга хоёулаа ${b}$ өгнө. Энэ төрлийн тоог хасна.", f"For $n = {f1 + 1}$ both ways give ${b}$. Numbers like this do not count."),
                    w(2 * c, "both-sides", "Голын тооноос дээш байгаа тоонуудад хоёр арга ижил үр дүн өгнө.", "For numbers above the middle both ways give the same result.")],
             (f"$n = {f0}$-ээс ${f1}$ хүртэл $f(n) = {f1 + 1}$, дараа нь $g({f1 + 1}) = {b}$. Харин шууд тоймловол $g(n) = 0$. Энэ нь ${a // 2}$ тоо.".replace(f"$n = {f0}$-ээс", f"$n$ нь {W(f0, 'abl')}") + (f" ${b}$ тоо тутамд ийм ${a // 2}$ тоо байх ба ${N} : {b} = {blocks}$ тул ${blocks} \\cdot {a // 2} = {c}$." if blocks > 1 else " Бусад $n$-д хоёр арга ижил үр дүн өгнө."),
              f"For $n$ from ${f0}$ to ${f1}$ we get $f(n) = {f1 + 1}$ and then $g({f1 + 1}) = {b}$. Rounding at once gives $g(n) = 0$. These are ${a // 2}$ numbers." + (f" Every ${b}$ numbers contain ${a // 2}$ of this kind, and ${N} : {b} = {blocks}$, so ${blocks} \\cdot {a // 2} = {c}$." if blocks > 1 else " For all other $n$ both ways agree.")),
             (f"{nm[b][0].capitalize()} хүртэл тоймлоход зааг болох тооны ойролцоох тоонуудыг шалгаарай.", f"Test numbers close to the border where rounding to the nearest {nm[b][1]} changes."),
             [f"Eq({blocks}*{a // 2}, {c})"])


@H.kind("multi-step", 2, [(3, 5, 9, 2), (2, 7, 8, 3), (2, 48, Q(1, 4), -2)])
def _(b, a1, r, d):
    assert Q(b) ** d == r
    seq = [Q(a1) * Q(r) ** i for i in range(3)]
    s = ",\\ ".join(rat(x) for x in seq)
    lg = f"\\log_{b}"
    return P(f"$f(x) = {b}^x$. ${s},\\ \\ldots$ геометр прогрессийн гишүүн бүрд $f^{{-1}}$ функцийг хэрэглэхэд арифметик прогресс гарна. Түүний ялгаврыг олоорой.",
             f"$f(x) = {b}^x$. When $f^{{-1}}$ is applied to every term of the geometric sequence ${s},\\ \\ldots$, the results form an arithmetic sequence. Find its common difference.",
             n(d), [w(r, "ratio", "Энэ бол геометр прогрессийн харьцаа. Түүнд ч $f^{-1}$-ийг хэрэглэнэ.", "That is the ratio of the geometric sequence. $f^{-1}$ has to be applied to it."),
                    w(seq[1] - seq[0], "difference-of-terms", "Энэ бол анхны прогрессийн хоёр гишүүний ялгавар.", "That is the difference of two terms of the first sequence."),
                    w(-d, "sign", "Прогресс өсөж байна уу, буурч байна уу?", "Is the sequence increasing or decreasing?")],
             (f"$f^{{-1}}(x) = {lg} x$. Зэргэлдээ гишүүдийн харьцаа ${rat(r)}$. Логарифмуудын ялгавар нь харьцааны логарифм: ${lg} {rat(seq[1])} - {lg} {rat(seq[0])} = {lg} {rat(r)} = {d}$.",
              f"$f^{{-1}}(x) = {lg} x$. The ratio of neighbouring terms is ${rat(r)}$. A difference of logarithms is the logarithm of the ratio: ${lg} {rat(seq[1])} - {lg} {rat(seq[0])} = {lg} {rat(r)} = {d}$."),
             ("$f^{-1}$ нь ямар функц вэ? Үржих нь юу болж хувирах вэ?", "What function is $f^{-1}$? What does it turn multiplication into?"), [f"Eq({b}**({d}), {r})"])


@H.kind("figure", 3, [(18, 6), (8, 4), (50, 10)])
def _(R2, c):
    r = sqrt(R2)
    near(c / sqrt(2), r)
    t = c / 2
    near(t * t + (t - c) ** 2, R2)
    s2 = f"{int(sqrt(R2 / 2))}\\sqrt{{2}}"
    g = int(r) + 3
    gx = (-g - g % 2, g + g % 2)
    ell = ellipse(0, 0, r, r)
    V = curve(abs, gx, gx)
    return P(f"Зурагт $x^2 + y^2 = {R2}$ тойрог ба $y = |x|$ функцийн график (улбар шар) байна. Графикийг доош шилжүүлж, тойрог түүний дотор багтаж, хоёр талд нь шүргэдэг болгов. Графикийг хэдэн нэгж доошлуулсан бэ?",
             f"The figure shows the circle $x^2 + y^2 = {R2}$ and the graph of $y = |x|$ (orange). The graph is moved down until the circle lies inside it and touches both of its sides. How many units down is the graph moved?",
             n(c), [w(f"${s2}$", "radius", "Энэ бол радиус. Графикийн булан тойргоос доор байна.", "That is the radius. The corner of the graph is below the circle."),
                    w(R2, "r-squared", "Энэ бол $r^2$.", "That is $r^2$."),
                    w(c // 2, "touching-height", "Энэ бол шүргэлтийн цэгийн $x$ координат.", "That is the $x$-coordinate of a point where they touch."),
                    w(f"${2 * int(sqrt(R2 / 2))}\\sqrt{{2}}$", "diameter", "Энэ бол диаметр.", "That is the diameter.")],
             (f"Радиус $r = {s2}$. $c$ нэгж доошлуулбал булан $(0,\\ -c)$ цэгт очно. Тал бүр $y$ тэнхлэгтэй $45^\\circ$ үүсгэх тул төв, булан, шүргэлтийн цэг тэгш өнцөгт адил хажуут гурвалжин үүсгэнэ. Түүний катет $r$, гипотенуз $c$: $c = r\\sqrt{{2}} = {c}$.",
              f"The radius is $r = {s2}$. Moved $c$ units down, the corner is at $(0,\\ -c)$. Each side makes $45^\\circ$ with the $y$-axis, so the centre, the corner and a touching point form an isosceles right triangle with leg $r$ and hypotenuse $c$: $c = r\\sqrt{{2}} = {c}$."),
             ("Шүргэлтийн цэгт татсан радиус графикийн талд перпендикуляр. Ямар гурвалжин үүсэх вэ?", "The radius to a touching point is perpendicular to the side of the graph. Which triangle appears?"),
             [f"Eq(Rational({c},2)**2 + (Rational({c},2) - {c})**2, {R2})"],
             fig=plane(x=gx, y=gx, xStep=2, yStep=2, **two(V, ell)))


@H.kind("multi-step", 3, [(3,), (2,), (4,)])
def _(k):
    al = list(product(range(k), repeat=k))
    one = sum(1 for t in al if len(set(t)) == k)
    p = Q(one, len(al))
    st = ",\\ ".join(str(i) for i in range(1, k + 1))
    fac = " \\cdot ".join(str(i) for i in range(k, 0, -1))
    return P(f"$f$ функцийн тодорхойлогдох муж $\\{{{st}\\}}$. Оролт бүрийн гаралтыг $\\{{{st}\\}}$ олонлогоос санамсаргүйгээр, бие биеэс нь хамааруулахгүйгээр авна. $f$ урвуутай байх магадлалыг олоорой. Бутархайгаар бичээрэй.",
             f"A function $f$ has the domain $\\{{{st}\\}}$. The output for each input is picked at random from the set $\\{{{st}\\}}$, independently of the others. Find the probability that $f$ has an inverse. Write it as a fraction.",
             n(p), [w(Q(1, len(al)), "one-function", "Урвуутай функц ганц биш. Хэд байгааг тоолоорой.", "There is more than one function with an inverse. Count them."),
                    w(Q(1, one) if Q(1, one) != p else Q(1, 3), "only-permutations", "Хуваарьт бүх функцийн тоо байх ёстой." if Q(1, one) != p else "Бүх функц хэд байгааг тоолоорой.", "The denominator must be the number of all functions." if Q(1, one) != p else "Count how many functions there are in all."),
                    w(1 - p if 1 - p != p else Q(3, 4), "opposite-event", "Энэ бол $f$ урвуугүй байх магадлал." if 1 - p != p else "Гаралтууд ялгаатай байх тохиолдлыг дахин тоолоорой.", "That is the probability that $f$ has no inverse." if 1 - p != p else "Count again the cases with different outputs."),
                    w(Q(1, k), "one-input", "Энэ бол нэг оролт тодорхой нэг гаралттай байх магадлал.", "That is the probability that one input gets one given output.")],
             (f"Нийт ${k}^{k} = {len(al)}$ функц ижил боломжтой. $f$ урвуутай байхын тулд бүх гаралт өөр байна: ${fac} = {one}$ ийм функц. Магадлал ${F(one, len(al))} = {rat(p)}$.",
              f"There are ${k}^{k} = {len(al)}$ equally likely functions. For an inverse all outputs must be different, which happens for ${fac} = {one}$ functions. The probability is ${F(one, len(al))} = {rat(p)}$."),
             ("Урвуутай байхын тулд гаралтууд ямар байх ёстой вэ? Ийм функц хэд байх вэ?", "What must be true of the outputs for an inverse to exist? How many such functions are there?"),
             [f"Eq(Rational({one},{len(al)}), {p})", f"Eq({k}**{k}, {len(al)})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Жижиг тохиолдлоос эхэлж, зураг зурж, тэгш хэмийг хайгаарай.", "Start with a small case, make a drawing and look for symmetry."),
         ("Урвуу функц, тэгш хэмийн санааг шинэ нөхцөлд хэрэглэх.", "Use inverses and symmetry in new situations."),
         ("Оролт, гаралтын аль талаас нь тоолох нь хялбар болохыг эхлээд бодно.", "First decide whether it is easier to count by inputs or by outputs."))

ORB = {"\\sqrt{x}": lambda x: sqrt(x) if x >= 0 else None, "|x|": abs, "\\frac{1}{x}": lambda x: 1 / x if x else None}


@X.kind("multi-step", 3, [("\\sqrt{x}",), ("|x|",), ("\\frac{1}{x}",)])
def _(e):
    f = ORB[e]
    # sample points that are carried around: a set of points stands for a curve
    base = frozenset((round(x, 6), round(f(x), 6)) for x in (-4, -2.25, -1, -.25, .25, 1, 2.25, 4) if f(x) is not None)
    if e == "\\frac{1}{x}":
        base = frozenset(base | {(b, a) for a, b in base})
    mir = [lambda p: (p[0], -p[1]), lambda p: (-p[0], p[1]), lambda p: (p[1], p[0])]
    seen, q = {base}, [base]
    while q:
        c = q.pop()
        for m in mir:
            z = frozenset((round(a, 6), round(b, 6)) for a, b in map(m, c))
            if z not in seen:
                seen.add(z)
                q.append(z)
    N = len(seen)
    assert N == {"\\sqrt{x}": 8, "|x|": 4, "\\frac{1}{x}": 2}[e]
    why = {"\\sqrt{x}": ("Хоёр тэнхлэгийн хувьд хувиргахад $4$ муруй гарна: нэг мөчид нэг. $y = x$ шулуун тус бүрд нэг шинэ муруй нэмнэ, учир нь $y = x^2$, $x \\ge 0$ нь $y = \\sqrt{x}$-ээс өөр. Нийт $4 \\cdot 2 = 8$.", "Reflections in the two axes give $4$ curves, one in each quadrant. The line $y = x$ adds one new curve for each, because $y = x^2$ with $x \\ge 0$ differs from $y = \\sqrt{x}$. That makes $4 \\cdot 2 = 8$."),
           "|x|": ("$y$ тэнхлэгийн хувьд график өөртөө буух тул шинэ муруй өгөхгүй. $x$ тэнхлэгийн хувьд доошоо нээгдсэн V, $y = x$ шулууны хувьд хажуу тийш нээгдсэн V гарна. Дээш, доош, баруун, зүүн гэсэн $4$.".replace(" V,", " график,").replace(" V ", " график "), "The $y$-axis gives nothing new, because the graph falls on itself. The $x$-axis gives a graph that opens down, and the line $y = x$ graphs that open sideways. Up, down, right and left make $4$."),
           "\\frac{1}{x}": ("$y = \\frac{1}{x}$ нь $y = x$ шулууны хувьд өөртөө бууна. $x$ ба $y$ тэнхлэгийн хувьд хувиргахад хоёуланд нь $y = -\\frac{1}{x}$ гарна. Энэ ч $y = x$-ийн хувьд өөртөө бууна. Нийт $2$.", "$y = \\frac{1}{x}$ falls on itself in the line $y = x$. Both the $x$-axis and the $y$-axis give $y = -\\frac{1}{x}$, which also falls on itself in $y = x$. That makes $2$.")}[e]
    fb = {8: [w(4, "axes-only", "Энэ бол зөвхөн хоёр тэнхлэгээр гарах муруйнууд. $y = x$-ийг ч ашиглаарай.", "Those are the curves from the two axes alone. Use $y = x$ as well."), w(6, "some-missing", "Мөч бүрд хэдэн муруй гарч байгааг тоолоорой.", "Count the curves in each quadrant."), w(3, "three-mirrors", "Хувиргалтуудыг дараалан хийж болно.", "The reflections may be done one after another.")],
          4: [w(8, "all-different", "Зарим хувиргалтад график өөртөө бууж, шинэ муруй гарахгүй.", "In some reflections the graph falls on itself and gives nothing new."), w(2, "axes-only", "Энэ бол зөвхөн хоёр тэнхлэгээр гарах муруйнууд.", "Those are the curves from the two axes alone."), w(3, "one-missing", "Хажуу тийш нээгдсэн графикийг $y$ тэнхлэгийн хувьд дахин хувиргаарай.", "Reflect the graph that opens sideways once more, in the $y$-axis.")],
          2: [w(4, "axes-different", "$x$ тэнхлэг ба $y$ тэнхлэг энд ижил муруй өгнө.", "Here the $x$-axis and the $y$-axis give the same curve."), w(8, "all-different", "Зарим хувиргалтад график өөртөө бууж, шинэ муруй гарахгүй.", "In some reflections the graph falls on itself and gives nothing new."), w(1, "original-only", "$x$ тэнхлэгийн хувьд хувиргаад үзээрэй.", "Try the reflection in the $x$-axis.")]}[N]
    return P(f"$y = {e}$ функцийн графикийг $x$ тэнхлэг, $y$ тэнхлэг, $y = x$ шулууны хувьд дурын дарааллаар, хэдэн ч удаа тэгш хэмтэй хувиргаж болно. Анхны графикийг оруулаад нийт хэдэн өөр муруй гарч болох вэ? Гарсан муруй функцийн график байх албагүй.",
             f"The graph of $y = {e}$ may be reflected in the $x$-axis, the $y$-axis and the line $y = x$, in any order and as many times as you like. How many different curves can be made in all, the first graph included? The curves need not be graphs of functions.",
             n(N), fb, why, ("Гарсан муруй бүрийг гурван шулууны хувьд дахин хувиргаж, шинэ зүйл гарахаа болих хүртэл үргэлжлүүлээрэй.", "Reflect every new curve in all three mirrors again until nothing new appears."),
             [f"Eq({len(seen)}, {'4*2' if N == 8 else '2*2' if N == 4 else '2*1'})"])


@X.kind("multi-step", 3, [([2, 1, 4, 5, 3],), ([4, 5, 7, 6, 3, 1, 2],), ([3, 4, 5, 2, 6, 1],)])
def _(f):
    N = len(f)
    id_ = list(range(1, N + 1))
    inv = [f.index(i) + 1 for i in id_]
    cur, k = f, 1
    while cur != inv:
        cur = [f[c - 1] for c in cur]
        k += 1
    cyc, left = [], set(id_)
    while left:
        a = min(left)
        c = [a]
        while f[c[-1] - 1] != a:
            c.append(f[c[-1] - 1])
        left -= set(c)
        cyc.append(c)
    cyc = [c for c in cyc if len(c) > 1]
    o = sp.ilcm(*[len(c) for c in cyc])
    assert k == o - 1
    ar = "$, $".join(" \\to ".join(map(str, c + c[:1])) for c in cyc)
    ln = ", ".join(f"${len(c)}$" for c in cyc)
    t = [table(("$x$", "$f(x)$"), [(f"${a}$", f"${b}$") for a, b in zip(id_, f)])] * 2
    return P(f"$f$ функцийг хүснэгтээр өгөв. $f$-ийг дараалан хамгийн багадаа хэдэн удаа хэрэглэвэл хүснэгтийн бүх $x$-д $f^{{-1}}(x)$ гарах вэ?{t[0]}",
             f"The table gives a function $f$. What is the least number of times $f$ must be applied in a row to give $f^{{-1}}(x)$ for every $x$ of the table?{t[1]}",
             n(k), [w(o, "back-to-start", f"${o}$ удаа хэрэглэхэд $x$ өөрөө гарна. Урвуу функц түүнээс нэг алхмын өмнө байна.", f"Applying $f$ ${o}$ times gives $x$ itself. The inverse comes one step before that."),
                    w(max(len(c) for c in cyc) - 1 if max(len(c) for c in cyc) - 1 != k else N, "one-loop", "Зөвхөн нэг циклийг тооцжээ. Бүх $x$-д биелэх ёстой." if max(len(c) for c in cyc) - 1 != k else "Энэ бол оролтын тоо.", "Only one loop was looked at. It must work for every $x$." if max(len(c) for c in cyc) - 1 != k else "That is the number of inputs."),
                    w(1, "self-inverse", "$f$ өөрөө өөрийнхөө урвуу биш. $x = 3$ дээр шалгаарай." if len(f) < 6 else "$f$ өөрөө өөрийнхөө урвуу биш. $x = 1$ дээр шалгаарай.", "$f$ is not its own inverse. Test it at $x = 3$." if len(f) < 6 else "$f$ is not its own inverse. Test it at $x = 1$.")],
             (f"$f$-ийг дахин дахин хэрэглэхэд тоо бүр эргэж байрандаа ирнэ. Ийм битүү дарааллыг цикл гэе: ${ar}$. Циклүүдийн урт {ln}. Бүх тоо анх удаа зэрэг байрандаа ирэх нь ${o}$ алхмын дараа (хамгийн бага ерөнхий хуваагдагч). Түүнээс нэг алхмын өмнө, ${k}$ удаагийн дараа $f^{{-1}}(x)$ гарна.",
              f"When $f$ is applied again and again, every number comes back to its place. Call such a closed chain a loop: ${ar}$. The loops have lengths {ln}. All numbers are back in place together for the first time after ${o}$ steps, the least common multiple. One step before that, after ${k}$ uses, we have $f^{{-1}}(x)$."),
             ("Нэг тооноос эхэлж $f$-ийг дахин дахин хэрэглээд хэзээ буцаж ирэхийг хараарай.", "Start from one number, apply $f$ again and again and see when it comes back."), [f"Eq(ilcm({','.join(str(len(c)) for c in cyc)}) - 1, {k})"])


LAT = [("\\sqrt{x}", 24, lambda y: y * y, "x = y^2", lambda x: x ** .5), ("\\log_{2} x", 31, lambda y: 2 ** y, "x = 2^y", lambda x: log2(x)), ("\\sqrt[3]{x}", 63, lambda y: y ** 3, "x = y^3", lambda x: cbrt(x))]


@X.kind("multi-step", 3, [(0,), (1,), (2,)])
def _(i):
    e, N, g, inv, f = LAT[i]
    S = sum(1 for x in range(1, N + 1) for y in range(1, 40) if g(y) <= x)
    R_ = []
    y = 1
    while g(y) <= N:
        R_.append(N - g(y) + 1)
        y += 1
    assert sum(R_) == S == sum(floor(f(x) + 1e-9) for x in range(1, N + 1))
    add = " + ".join(map(str, R_))
    on = len(R_)
    return P(f"$y = {e}$ функцийн график дээр эсвэл түүнээс доор оршдог, $1 \\le x \\le {N}$, $y \\ge 1$ байх бүхэл координаттай хэдэн цэг байх вэ?",
             f"How many points with whole coordinates lie on or below the graph of $y = {e}$ and have $1 \\le x \\le {N}$ and $y \\ge 1$?",
             n(S), [w(S - on, "border-left-out", "График дээрх цэгүүдийг хасчихжээ. Тэдгээрийг ч тоолно.", "The points on the graph itself were left out. They count too."),
                    w(sum(N - g(j + 1) for j in range(on)) + 1 if on == 1 else S + N, "row-zero", "$y = 0$ мөрийг ч тоолжээ. $y \\ge 1$ байх ёстой.", "The row $y = 0$ was counted too. We need $y \\ge 1$."),
                    w(N * on, "whole-rectangle", "Энэ бол бүтэн тэгш өнцөгт доторх цэгийн тоо.", "That is the number of points in the whole rectangle.")],
             (f"Мөр мөрөөр тоолно. Урвуу функц ${inv}$ нь $y$ өндөр дэх мөрийн эхний $x$-ийг өгнө, сүүлийнх нь ${N}$. $y = 1$-ээс ${on}$ хүртэлх мөрүүдэд ${add} = {S}$ цэг байна.".replace(f"$y = 1$-ээс ${on}$ хүртэлх мөрүүдэд", f"$1$-ээс ${on}$ хүртэлх $y$ бүрийн мөрийг нэмбэл").replace(f"= {S}$ цэг байна.", f"= {S}$."),
              f"Count row by row. The inverse function ${inv}$ gives the first $x$ of the row at height $y$, and the last one is ${N}$. The rows for $y$ from $1$ to ${on}$ add up to ${add} = {S}$."),
             ("$x$ бүрээр биш, $y$ бүрээр тоолоорой. Нэг мөр ямар $x$-ээс эхлэх вэ?", "Count by $y$, not by $x$. At which $x$ does a row begin?"), [f"Eq({add}, {S})"])


@X.kind("figure", 3, [(2, 4), (3, 2), (4, 3)])
def _(p, q):
    # f(x) - x = (x - p)^2 + q
    b, c = 1 - 2 * p, p * p + q
    v = Q(2 * p - 1, 2)
    assert p >= v
    f = lambda x: x * x + b * x + c
    assert min(f(v + Q(i, 50)) - v - Q(i, 50) for i in range(400)) == q
    fx = f"x^2 - {-b}x + {c}"
    top = float(p) + 2.6
    ym = float(f(top - .8))
    fn = float
    s = 6.0 / ym
    F0 = lambda x: s * fn(f(x / s))
    FI = lambda x: s * (float(v) + sqrt(max(0, x / s - float(f(v)))))
    a = p + 1.5
    xs = s * (top - .8)
    return P(f"$f(x) = {fx}$, $x \\ge {rat(v)}$. Зурагт $f$-ийн график (улбар шар) дээр $A$ цэг, $f^{{-1}}$-ийн график (цэнхэр) дээр түүнтэй $y = x$ шулууны хувьд тэгш хэмтэй $B$ цэг байна. $A$ цэг график дагуу хөдлөхөд $AB$ хэрчмийн хамгийн бага урт хэд вэ?",
             f"$f(x) = {fx}$ for $x \\ge {rat(v)}$. In the figure $A$ is a point of the graph of $f$ (orange) and $B$ is its mirror image in the line $y = x$, on the graph of $f^{{-1}}$ (blue). $A$ moves along its graph. What is the least length of $AB$?",
             f"${q}\\sqrt{{2}}$",
             [w(q, "horizontal-gap", "Энэ бол $f(x) - x$-ийн хамгийн бага утга. $AB$ налуу хэрчим.", "That is the least value of $f(x) - x$. $AB$ is a slanted segment."),
              w(f"$\\frac{{{q}\\sqrt{{2}}}}{{2}}$" if q % 2 else f"${'' if q == 2 else q // 2}\\sqrt{{2}}$", "half", "Энэ бол $A$ цэгээс $y = x$ шулуун хүртэлх зай.", "That is the distance from $A$ to the line $y = x$."),
              w(f"${rat(f(v) - v)}\\sqrt{{2}}$" if rat(f(v) - v) != str(q) else "$0$", "vertex-of-f", "$f$-ийн хамгийн бага утгын цэгийг авчээ. $f(x) - x$ ялгаврын хамгийн бага утга хэрэгтэй.", "This uses the lowest point of $f$. What is needed is the least value of the difference $f(x) - x$.")],
             (f"$A(x,\\ f(x))$, $B(f(x),\\ x)$ тул $AB = \\sqrt{{2}} \\cdot |f(x) - x|$. $f(x) - x = x^2 - {2 * p}x + {c} = (x - {p})^2 + {q}$. Хамгийн бага утга нь $x = {p}$ үед ${q}$ бөгөөд ${p} \\ge {rat(v)}$. Иймд $AB$ хамгийн багадаа ${q}\\sqrt{{2}}$.",
              f"$A(x,\\ f(x))$ and $B(f(x),\\ x)$, so $AB = \\sqrt{{2}} \\cdot |f(x) - x|$. $f(x) - x = x^2 - {2 * p}x + {c} = (x - {p})^2 + {q}$. The least value is ${q}$, at $x = {p}$, and ${p} \\ge {rat(v)}$. So the least length of $AB$ is ${q}\\sqrt{{2}}$."),
             ("$A$ цэгийн $x$ координатаар $B$-г бичээд, $AB$-ийн уртыг илэрхийлээрэй.", "Write $B$ with the $x$-coordinate of $A$ and express the length of $AB$."),
             [f"Eq({p}**2 + ({b})*{p} + {c} - {p}, {q})"],
             fig=sketch((-.3, 6.4), (-.3, 6.4), [(F0, s * float(v), xs, OR), (FI, s * float(f(v)), 6.0, BL)], {"d0": (0, 0), "d1": (6, 6), "A": (s * a, F0(s * a)), "B": (F0(s * a), s * a)}, [seg("d0", "d1", dashed=True), seg("A", "B")], show="AB", height=230))


@X.kind("multi-step", 3, [(10,), (9,), (15,)])
def _(M):
    good = [a for a in range(1, M) if len({a * k % M for k in range(M)}) == M]
    c = len(good)
    pf = sp.primefactors(M)
    bad = next(a for a in range(2, M) if a not in good)
    k0 = M // sp.igcd(bad, M)
    gl = "$, $".join(map(str, good))
    ps = " эсвэл ".join(f"{p}" for p in pf)
    dv = (" эсвэл ".join(W(p, "dat") for p in pf), " or ".join(f"${p}$" for p in pf))
    return P(f"$f(n)$ нь $a \\cdot n$ тоог ${M}$-д хуваахад гарах үлдэгдэл, $f$-ийн тодорхойлогдох муж $0,\\ 1,\\ 2,\\ \\ldots,\\ {M - 1}$. $1$-ээс ${M - 1}$ хүртэлх хэдэн бүхэл $a$ тооны хувьд $f$ урвуутай байх вэ?".replace(f"${M}$-д хуваахад", f"{W(M, 'dat')} хуваахад"),
             f"$f(n)$ is the remainder when $a \\cdot n$ is divided by ${M}$, and the domain of $f$ is $0,\\ 1,\\ 2,\\ \\ldots,\\ {M - 1}$. For how many whole numbers $a$ from $1$ to ${M - 1}$ does $f$ have an inverse?",
             n(c), [w(M - 1, "every-a", f"$a = {bad}$-{sf(bad, 'acc')} шалгаарай: $f(0) = f({k0}) = 0$.", f"Test $a = {bad}$: $f(0) = f({k0}) = 0$."),
                    w(c - 1, "one-forgotten", "$a = 1$ үед $f(n) = n$ бөгөөд энэ функц урвуутай.", "For $a = 1$ we get $f(n) = n$, and this function has an inverse."),
                    w(M - 1 - c, "opposite", "Энэ бол $f$ урвуугүй байх $a$-ийн тоо.", "That is the number of $a$ for which $f$ has no inverse."),
                    w(len(list(sp.primerange(2, M))), "primes", "Анхны тоо байх нь шаардлагатай ч биш, хангалттай ч биш.", "Being prime is neither needed nor enough."), w(M // 2 + 1, "odd-only", "Хэд хэдэн $a$-г шалгаарай.", "Test several values of $a$.")],
             (f"$f$ урвуутай байхын тулд ${M}$ оролт ${M}$ өөр үлдэгдэл өгнө. $a$ ба ${M}$ нь $1$-ээс их ерөнхий хуваагчтай бол үлдэгдэл давтагдана. Жишээ нь $a = {bad}$ үед $f(0) = f({k0}) = 0$. Ерөнхий хуваагчгүй нь ${gl}$. Нийт ${c}$.",
              f"For an inverse the ${M}$ inputs must give ${M}$ different remainders. If $a$ and ${M}$ have a common divisor greater than $1$, remainders repeat: for $a = {bad}$ we get $f(0) = f({k0}) = 0$. The numbers without one are ${gl}$. That makes ${c}$."),
             ("Хэдэн $a$-г шалгаж, үлдэгдлүүд давтагдах эсэхийг хараарай. Ямар $a$-д давтагдаж байна вэ?", "Try a few values of $a$ and see whether remainders repeat. For which $a$ do they?"), [f"Eq(totient({M}), {c})"])


PARTS = [A, B, C, D, E, F_, G, H, X]
