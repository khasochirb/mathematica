# -*- coding: utf-8 -*-
"""Calculus · Integrals.

Skill: go from a derivative back to the family of functions it belongs to, read
a definite integral as a signed area and as a limit of sums of rectangles, use
symmetry and the properties before any calculation, link f with its area
function through the fundamental theorem, and undo the chain rule by
substitution.
What goes wrong: C taken to be F(0) when it is not; the width of a rectangle
forgotten; the integral taken for a positive area; the height of f read where
the area is needed; old limits kept after a substitution; ln x used for
negative x.
Can do it: answer from a graph or a table with no formula at all, recognise a
sum or a limit that is an integral, and find the unknown constants backwards.
Areas between two graphs, motion and average value belong to the next unit.
"""
import math

import mpmath
import numpy as np
import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, curve, dec, geo_fig, lin, note, plane, polygon, pt, rat, seg, sg, table
from graph_kit import bars, between, gf, pieces, two

UNIT, PREFIX = "integrals", "cal-in"
TITLE = ("Интеграл", "Integrals")
BLURB = ("Эх функцийн бүл, тэгш өнцөгтүүдийн нийлбэр, тэмдэгтэй талбай, тэгш хэм ба чанарууд, талбайн функц, Анализын үндсэн теорем, орлуулгын арга.",
         "Families of antiderivatives, sums of rectangles, signed area, symmetry and properties, the area function, the fundamental theorem, and substitution.")
MASTERY = {
    "skill": ("Интегралыг эх функц, тэмдэгтэй талбай, нийлбэрийн хязгаар гэсэн гурван талаас нь ойлгож, график, хүснэгт, томьёогоор олно.",
              "Understand an integral as an antiderivative, a signed area and a limit of sums, and find it from a graph, a table or a formula."),
    "mistakes": [
        ("$C$ тогтмолыг бодолгүйгээр $F(0)$-тэй тэнцүү гэж авах.", "Taking the constant $C$ to be $F(0)$ without working it out."),
        ("Тэгш өнцөгтүүдийн өндрийг нэмээд өргөнөөр нь үржүүлэхээ мартах.", "Adding the heights of the rectangles and forgetting to multiply by the width."),
        ("Тэнхлэгийн доорх хэсгийг эерэг гэж тоолох.", "Counting a part below the axis as positive."),
        ("$\\int_a^x f(t)\\,dt$ функцийн утгыг асуухад $f(x)$-ийн өндрийг хариулах.", "Giving the height $f(x)$ when the value of $\\int_a^x f(t)\\,dt$ is asked for."),
        ("Орлуулга хийсний дараа $x$-ийн хязгаарыг хэвээр үлдээх.", "Keeping the limits for $x$ after a substitution."),
    ],
    "canDo": ("Томьёогүй функцийн интегралыг зураг, хүснэгт, тэгш хэмээр олж, интеграл болох нийлбэр ба хязгаарыг таньж, үл мэдэгдэх тогтмолыг буцааж олно.",
              "Find the integral of a function without a formula from a picture, a table or symmetry, recognise sums and limits that are integrals, and work back to unknown constants."),
}
WHY.update({
    "no-c": ("$C$ тогтмолыг өгсөн нөхцөлөөс олоогүй байна.", "The constant $C$ was not found from the given condition."),
    "sign": ("Нэг тэмдэг алдагджээ. Тооцоогоо дахин шалгаарай.", "A sign was lost. Check your working again."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "no-width": ("Энэ нь зөвхөн өндрүүдийн нийлбэр. Өргөнөөр нь үржүүлээгүй байна.", "That is only the sum of the heights. The widths were left out."),
    "other-end": ("Тэгш өнцөгтийн өндрийг нөгөө үзүүр дээр нь авчээ.", "The heights were taken at the other end of the rectangles."),
    "signed": ("Тэнхлэгийн доорх хэсэг хасах тэмдэгтэй тоологдоно.", "A part below the axis counts as negative."),
    "height": ("Энэ нь $f$-ийн утга буюу графикийн өндөр. Харин талбай хэрэгтэй.", "That is a value of $f$, the height of the graph. The area is needed."),
    "reversed": ("Хасах дараалал эсрэг байна: дээд хязгаарын утгаас доод хязгаарын утгыг хасна.", "The subtraction is the wrong way round: the value at the upper limit comes first."),
    "top-only": ("Доод хязгаарын утгыг хасаагүй байна.", "The value at the lower limit was not subtracted."),
    "example": ("Хэд хэдэн энгийн функц дээр шалгаарай.", "Test it on a few simple functions."),
    "undecided": ("Өгсөн нөхцөлөөс дүгнэж болно. Гурван үгийн нэг нь тохирно.", "The given facts are enough to decide. One of the three words fits."),
    "order": ("Талбайн тэмдэг ба хэмжээг зургаас дахин хараарай.", "Look again at the signs and sizes of the areas in the figure."),
})

x = sp.Symbol("x")
ALW, SOM, NEV = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")
UND = (("тодорхойлох боломжгүй", "it cannot be decided"), "undecided")


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def pol(c, v="x"):
    k0, out = len(c) - 1, ""
    for i, a in enumerate(c):
        a, k = Q(a), k0 - i
        if a == 0:
            continue
        t = "" if k == 0 else v if k == 1 else f"{v}^{k}"
        body = rat(abs(a)) if not t else t if abs(a) == 1 else rat(abs(a)) + t
        out += (f" {'-' if a < 0 else '+'} " if out else "-" if a < 0 else "") + body
    return out or "0"


def pe(c):
    return sum((Q(a) * x ** (len(c) - 1 - i) for i, a in enumerate(c)), sp.Integer(0))


def fc(c):
    e = [float(a) for a in c]
    return lambda t: float(np.polyval(e, float(t)))


def IN(a, b, e, v="x"):
    return f"\\int_{{{a}}}^{{{b}}} {e}\\,d{v}"


def num(f, a, b, val, tol=1e-9):
    """The second way: the integral worked out numerically from f itself."""
    got = mpmath.quad(f, [float(a), (float(a) + float(b)) / 2, float(b)])
    assert abs(got - float(val)) < tol, (a, b, got, val)


def at_line(p, t):
    """The broken line through the points p at t."""
    for (a, u), (b, v) in zip(p, p[1:]):
        if a <= t <= b:
            return Q(u) + Q(v - u) * (Q(t) - a) / (b - a)
    raise AssertionError(t)


def cuts(p, lo, hi):
    return sorted({Q(lo), Q(hi), *[Q(a) for a, _ in p if lo < a < hi]})


def area(p, lo, hi):
    """Exact integral of the broken line p from lo to hi."""
    q = cuts(p, lo, hi)
    return sum(((b - a) * (at_line(p, a) + at_line(p, b)) / 2 for a, b in zip(q, q[1:])), Q(0))


def chk_line(p, lo, hi):
    """The same integral for sympy, piece by piece."""
    q, out = cuts(p, lo, hi), []
    for a, b in zip(q, q[1:]):
        u, v = at_line(p, a), at_line(p, b)
        out.append(f"integrate({S(u)}+{S((v - u) / (b - a))}*(x-{S(a)}), (x, {S(a)}, {S(b)}))")
    return "+".join(out) or "0"


def path(p):
    return [[(float(a), float(b)) for a, b in p]]


def dots(p):
    return [(float(a), float(b)) for a, b in p]


def chain(*q):
    return "$" + " < ".join(q) + "$"


def plus(*v):
    """Numbers written as one sum: 3 + (-2) is printed 3 - 2."""
    return " ".join([rat(v[0]), *[sg(a) for a in v[1:]]])


def br(v):
    return rat(v) if Q(v) >= 0 else f"({rat(v)})"


def cap(t):
    return t if t[0] == "$" else t[0].upper() + t[1:]


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Эх функцийн бүл", "Families of antiderivatives"),
         ("$F' = f$ бол $F$ нь $f$-ийн эх функц. Хариугаа дифференциалчилж шалгана.", "If $F' = f$, then $F$ is an antiderivative of $f$. Check an answer by differentiating it."),
         ("Эх функцийн бүлийг олж, өгсөн нөхцөл ба графикаас бүлийн нэг функцийг тодорхойлох.", "Find a family of antiderivatives and pick out one member from a condition or a graph."),
         ("$F$-ийн графикийн налалт нь $f$-ийн утга. $C$ графикийг дээш доош шилжүүлнэ.", "The slope of the graph of $F$ is the value of $f$. The constant $C$ moves the graph up or down."))


@A.kind("direct", 1, [(3, 3), (-2, -2), (1, 4)])
def _(p, q):
    b, c = p + q, p * q
    f = F(f"(x {sg(p)})^2" if p == q else f"(x {sg(p)})(x {sg(q)})", "x")
    w = lambda t: f"${t} + C$"
    r = f"\\frac{{x^2}}{{2}} {sg(b)}x + {c}\\ln x"
    return P(f"$x > 0$ үед $\\int {f}\\,dx$ интегралыг бодоорой.", f"For $x > 0$, find $\\int {f}\\,dx$.", w(r),
             [(w(f"\\frac{{x^2}}{{2}} {sg(b)}x - \\frac{{{c}}}{{x^2}}"), "log", (f"$\\frac{{{c}}}{{x}}$ гишүүнийг интегралчлахын оронд дифференциалчилжээ.", f"The term $\\frac{{{c}}}{{x}}$ was differentiated instead of integrated.")),
              (w(f"\\frac{{x^2}}{{2}} + {c}\\ln x"), "middle", (f"Хаалт нээхэд ${b}x$ гишүүн гарна. Түүнийг $x$-д хуваахад ${b}$ үлдэнэ.", f"Expanding gives a term ${b}x$. Divided by $x$ it leaves ${b}$.")),
              (w(f"x^2 {sg(b)}x + {c}\\ln x"), "no-divide", ("$x$-ийн эх функц $\\frac{x^2}{2}$ байна. Шинэ илтгэгчид хуваагаагүй байна.", "An antiderivative of $x$ is $\\frac{x^2}{2}$. The division by the new exponent is missing."))],
             (f"${f} = x {sg(b)} + \\frac{{{c}}}{{x}}$. Гишүүн бүрийг интегралчилбал ${r} + C$.", f"${f} = x {sg(b)} + \\frac{{{c}}}{{x}}$. Integrating each term gives ${r} + C$."),
             ("Эхлээд хаалт нээж, гишүүн бүрийг $x$-д хуваагаарай.", "First expand, then divide each term by $x$."),
             [f"Eq(simplify(diff(x**2/2 + ({b})*x + {c}*log(x), x) - (x+({p}))*(x+({q}))/x), 0)"])


@A.kind("figure", 1, [(-1, 3, 1, 5), (-2, 2, -1, -4), (-4, 0, 1, 3)])
def _(p, q, s, top):
    m = Q(s, 8)  # F' = 6m(x - p)(x - q)
    e = sp.expand(m * (2 * x ** 3 - 3 * (p + q) * x ** 2 + 6 * p * q * x))
    e = sp.expand(e + top - e.subs(x, p))
    f, sym = sp.lambdify(x, e), "<" if s > 0 else ">"
    lo, hi = sorted((int(e.subs(x, q)), int(e.subs(x, p))))
    d = sp.diff(e, x)
    assert all((d.subs(x, p + Q(i, 10) * (q - p)) < 0) == (s > 0) for i in range(1, 10)) and d.subs(x, p) == d.subs(x, q) == 0
    mid = Q(p + q, 2)
    way = ("буурдаг", "falls") if s > 0 else ("өсдөг", "rises")
    return P(f"Зурагт $y = F(x)$ функцийн график байна. $F$ нь $f$-ийн эх функц. $x$-ийн ямар утгуудад $f(x) {sym} 0$ вэ? Хариуг $a < x < b$ хэлбэрээр бичээрэй.", f"The figure shows the graph of $y = F(x)$, where $F$ is an antiderivative of $f$. For what values of $x$ is $f(x) {sym} 0$? Write the answer in the form $a < x < b$.",
             f"${p} < x < {q}$",
             [(f"$x < {p},\\ x > {q}$", "sign", ("Энэ хоёр хэсэгт $F$-ийн налалт эсрэг тэмдэгтэй байна.", "On these two parts the slope of $F$ has the opposite sign.")),
              (f"${lo} < x < {hi}$", "axis", ("Энэ нь $y$ тэнхлэгийн утгууд. $x$ тэнхлэгээс уншина.", "Those are values on the $y$-axis. Read along the $x$-axis.")),
              (f"$x < {rat(mid)}$", "second", ("График аль тийш тахийсныг харжээ. $f$-ийн тэмдэг $F$ өсөх, буурахаас хамаарна.", "That looks at how the graph bends. The sign of $f$ depends on whether $F$ rises or falls."))],
             (f"$f(x) = F'(x)$ нь $F$-ийн налалт. $F$-ийн график $x = {p}$ ба $x = {q}$ хоёрын хооронд {way[0]}, тиймээс тэнд $f(x) {sym} 0$.", f"$f(x) = F'(x)$ is the slope of $F$. The graph of $F$ {way[1]} between $x = {p}$ and $x = {q}$, so $f(x) {sym} 0$ there."),
             ("$f(x)$ нь $F$-ийн графикийн юу вэ?", "What does $f(x)$ say about the graph of $F$?"),
             [f"Eq(diff({e}, x).subs(x, {p}), 0)", f"Eq(diff({e}, x).subs(x, {q}), 0)", f"diff({e}, x).subs(x, {S(mid)}) {sym} 0"],
             fig=plane(paths=curve(f, (-6, 6), (-6, 6))))


@A.kind("figure", 2, [([(2, 1), (3, -2), (3, 3)], 4), ([(3, -1), (2, 4), (3, -2)], 1), ([(4, 2), (2, -3), (2, 1)], -5)])
def _(st, c):
    e, parts, rings, t = [], [], [], 0
    for w, h in st:
        parts.append((lambda _t, h=h: h, t, t + w))
        rings += ([(t, h)] if t else []) + ([(t + w, h)] if t + w < 8 else [])
        e.append(w * h)
        t += w
    assert t == 8
    r = c + sum(e)
    return P(f"Зурагт $y = f(x)$ функцийн график байна. $F$ функц $0 \\le x \\le 8$ завсарт тасралтгүй бөгөөд $f$-ийн график тасрах хоёр цэгээс бусад газарт $F'(x) = f(x)$. $F(0) = {c}$ бол $F(8)$ утгыг олоорой.", f"The figure shows the graph of $y = f(x)$. The function $F$ is continuous for $0 \\le x \\le 8$, and $F'(x) = f(x)$ except at the two points where the graph of $f$ jumps. Given that $F(0) = {c}$, find $F(8)$.",
             n(r), [(n(r - c), "no-c", (f"Энэ нь $F$-ийн өөрчлөлт. $F(0) = {c}$ утгыг нэмээгүй байна.", f"That is the change of $F$. The starting value $F(0) = {c}$ was not added.")),
                    (n(c + sum(map(abs, e))), "signed", ("$f(x) < 0$ байхад $F$ буурна.", "Where $f(x) < 0$, the function $F$ falls.")),
                    (n(c + e[-1]), "last-only", ("Зөвхөн сүүлийн хэсгийн налалтыг тооцжээ.", "Only the slope on the last part was used."))],
             (f"$F$-ийн налалт эхний хэсэгт ${st[0][1]}$, дараа нь ${st[1][1]}$, эцэст нь ${st[2][1]}$. $F(8) = {plus(c, *e)} = {r}$.", f"The slope of $F$ is ${st[0][1]}$ on the first part, then ${st[1][1]}$, and ${st[2][1]}$ at the end. $F(8) = {plus(c, *e)} = {r}$."),
             ("Хэсэг бүрт $F$-ийн график ямар налалттай хэрчим байх вэ?", "On each part the graph of $F$ is a segment. What is its slope?"),
             [f"Eq({c} + " + " + ".join(f"({w})*({h})" for w, h in st) + f", {r})"],
             fig=plane(x=(0, 9), y=(-4, 5), paths=pieces(parts, (-4, 5)), open=rings))


@A.kind("multi-step", 2, [(2, 0, 4, -1), (2, 3, 1, 5), (-2, 4, 6, 3)])
def _(a, b, m, k):
    x0 = Q(m - b, a)
    y0 = m * x0 + k
    G = lambda t: Q(a, 2) * t * t + b * t
    c = y0 - G(x0)
    w = lambda t: f"$F(x) = {pol([Q(a, 2), b, t])}$"
    assert sp.discriminant(sp.expand(Q(a, 2) * x ** 2 + b * x + c - m * x - k), x) == 0  # touches once
    return P(f"$y = {lin(m, k)}$ шулуун $f(x) = {lin(a, b)}$ функцийн нэг эх функц $F(x)$-ийн графикийг шүргэнэ. $F(x)$-ийг олоорой.", f"The line $y = {lin(m, k)}$ is tangent to the graph of an antiderivative $F(x)$ of $f(x) = {lin(a, b)}$. Find $F(x)$.",
             w(c), [(w(k), "line-constant", (f"Шулууны тэгшитгэлийн сул гишүүн ${k}$ тоог $C$ гэж авчээ.", f"The constant ${k}$ of the line was taken for $C$.")),
                    (w(y0), "point-constant", (f"${rat(y0)}$ нь шүргэлтийн цэгийн $y$ координат. $C$ биш.", f"${rat(y0)}$ is the $y$-coordinate of the point of contact, not $C$.")),
                    (w(0), "no-c"), (w(-c), "sign")],
             (f"Шүргэлтийн цэгт $F'(x) = f(x) = {m}$, эндээс $x = {rat(x0)}$, $y = {rat(y0)}$. $F(x) = {pol([Q(a, 2), b, 0])} + C$, $F({rat(x0)}) = {rat(G(x0))} + C = {rat(y0)}$, $C = {rat(c)}$.", f"At the point of contact $F'(x) = f(x) = {m}$, so $x = {rat(x0)}$ and $y = {rat(y0)}$. $F(x) = {pol([Q(a, 2), b, 0])} + C$, $F({rat(x0)}) = {rat(G(x0))} + C = {rat(y0)}$, so $C = {rat(c)}$."),
             ("Шүргэлтийн цэгт $f(x)$ нь шулууны налалттай тэнцүү.", "At the point of contact $f(x)$ equals the slope of the line."),
             [f"Eq({a}*({S(x0)})+({b}), {m})", f"Eq(({pe([Q(a, 2), b, c])}).subs(x, {S(x0)}), {m}*({S(x0)})+({k}))"])


@A.kind("reverse", 2, [(3, 5), (2, -1), (-4, 1)])
def _(p, q):
    b = q - p
    pr = lambda t: f"$({p},\\ {t})$"
    return P(f"$F(x) = (ax + b)e^x$ нь $f(x) = ({lin(p, q)})e^x$ функцийн эх функц. $(a,\\ b)$ хосыг олоорой.", f"$F(x) = (ax + b)e^x$ is an antiderivative of $f(x) = ({lin(p, q)})e^x$. Find the pair $(a,\\ b)$.",
             pr(b), [(pr(q), "copied", ("$F$ ба $f$ ижил хүчин зүйлтэй гэж үзжээ. $F$-ийг дифференциалчилж шалгаарай.", "$F$ and $f$ were given the same factor. Differentiate $F$ to check.")),
                     (pr(p + q), "added", ("Энд $f$-ийг дифференциалчилжээ. Харин $F' = f$ байх ёстой.", "This differentiates $f$. It should be $F' = f$.")),
                     (pr(p - q), "sign", (f"$a + b = {q}$ тэгшитгэлээс $b$-г олохдоо тэмдэг алджээ.", f"A sign was lost when finding $b$ from $a + b = {q}$."))],
             (f"$F'(x) = ae^x + (ax + b)e^x = (ax + a + b)e^x$. Эндээс $a = {p}$, $a + b = {q}$, $b = {b}$.", f"$F'(x) = ae^x + (ax + b)e^x = (ax + a + b)e^x$. So $a = {p}$, $a + b = {q}$ and $b = {b}$."),
             ("$F$-ийг үржвэрийн дүрмээр дифференциалчлаарай.", "Differentiate $F$ with the product rule."),
             [f"Eq(simplify(diff(({p}*x+({b}))*exp(x), x) - ({p}*x+({q}))*exp(x)), 0)"])


@A.kind("multi-step", 3, [(6, 1, 2, 1, 3), (4, 2, 1, 0, 4), (-6, 1, 4, 1, 2)])
def _(k, x0, u, v, x1):
    a, b = Q(k, x0), Q(k, x1)
    c, d = u + a, v - a
    r1, r2 = c - b, d + b
    r = r1 - r2
    slip = (u - a + b) - (v + a - b)
    fr = ("-" if k < 0 else "") + F(abs(k), "x^2")
    an = lambda s: ("-" if k > 0 else "") + F(abs(k), "x") + f" {sg(s)}"
    return P(f"$F$ функц $x \\ne 0$ үед тодорхойлогдсон, $F'(x) = {fr}$. $F({x0}) = {u}$, $F({-x0}) = {v}$ бол $F({x1}) - F({-x1})$ ялгаврыг олоорой.", f"The function $F$ is defined for $x \\ne 0$ and $F'(x) = {fr}$. Given $F({x0}) = {u}$ and $F({-x0}) = {v}$, find $F({x1}) - F({-x1})$.",
             n(r), [(n(-2 * b), "one-constant", ("Хоёр талд нэг ижил $C$ авчээ. График $x = 0$ дээр тасарсан тул тал бүрт өөр тогтмол байж болно.", "The same $C$ was used on both sides. The graph is broken at $x = 0$, so each side may have its own constant.")),
                    (n(r1 + r2), "sum", ("Ялгаврын оронд нийлбэрийг олжээ.", "That is the sum, not the difference.")),
                    (n(slip), "sign", ("$\\frac{1}{x^2}$ функцийн эх функц $-\\frac{1}{x}$ байна. Тэмдгийг алджээ.", "An antiderivative of $\\frac{1}{x^2}$ is $-\\frac{1}{x}$. The sign was lost."))],
             (f"$x > 0$ үед $F(x) = {an(c)}$, харин $x < 0$ үед $F(x) = {an(d)}$. $F({x1}) = {rat(r1)}$, $F({-x1}) = {rat(r2)}$. Ялгавар ${rat(r)}$.", f"For $x > 0$, $F(x) = {an(c)}$, but for $x < 0$, $F(x) = {an(d)}$. $F({x1}) = {rat(r1)}$ and $F({-x1}) = {rat(r2)}$. The difference is ${rat(r)}$."),
             ("$x > 0$ ба $x < 0$ хэсэгт $C$-г тус тусад нь олоорой.", "Find $C$ separately for $x > 0$ and for $x < 0$."),
             [f"Eq(({u} + integrate({k}/x**2, (x, {x0}, {x1}))) - ({v} + integrate({k}/x**2, (x, {-x0}, {-x1}))), {S(r)})"])


@A.kind("multi-step", 3, [([3, 0, -12], -2, 2), ([6, -12, 0], 0, 2), ([1, 0, -9], -3, 3)])
def _(c, p, q):
    G = [Q(c[0], 3), Q(c[1], 2), c[2], 0]
    g = lambda t: Q(pe(G).subs(x, t))
    lo, hi = -g(p), -g(q)
    assert lo < hi and all(v.q == 1 for v in (lo, hi))
    r = int(hi - lo) - 1
    roots = lambda k: len({round(float(z.real), 4) for z in np.roots([float(v) for v in G[:3]] + [float(k)]) if abs(z.imag) < 1e-5})
    assert sum(roots(k) == 3 for k in range(-60, 61)) == r
    val = lambda t: f"C {sg(g(t))}" if g(t) else "C"
    return P(f"$f(x) = {pol(c)}$ функцийн эх функц $F$-ийн хувьд $F(0) = C$, $C$ бүхэл тоо. $F(x) = 0$ тэгшитгэл гурван өөр шийдтэй байх $C$-ийн хэдэн утга байх вэ?", f"$F$ is an antiderivative of $f(x) = {pol(c)}$ with $F(0) = C$, where $C$ is an integer. For how many values of $C$ does the equation $F(x) = 0$ have three different solutions?",
             n(r), [(n(r + 2), "ends", ("Захын хоёр утгад график тэнхлэгийг шүргэж, зөвхөн хоёр шийд гарна.", "At the two end values the graph touches the axis and there are only two solutions.")),
                    (n(r + 1), "count", ("Захын хоёр тоог хоёуланг нь хасна. Нэгээр илүү тоолжээ.", "Both end numbers must be left out. This is one too many.")),
                    (("төгсгөлгүй олон", "infinitely many"), "all-c", ("$C$ хэт их эсвэл хэт бага бол график тэнхлэгийг ганц удаа огтолно.", "If $C$ is very large or very small, the graph crosses the axis only once."))],
             (f"$F(x) = {pol(G)} + C$. $f(x) = 0$ бол $x = {p},\\ x = {q}$. $F({p}) = {val(p)}$ эерэг, $F({q}) = {val(q)}$ сөрөг байх ёстой: ${lo} < C < {hi}$. Ийм бүхэл тоо ${r}$ бий.", f"$F(x) = {pol(G)} + C$. $f(x) = 0$ gives $x = {p},\\ x = {q}$. We need $F({p}) = {val(p)}$ positive and $F({q}) = {val(q)}$ negative: ${lo} < C < {hi}$. There are ${r}$ such integers."),
             ("$F$-ийн локал максимум эерэг, локал минимум сөрөг байх ёстой.", "The local maximum of $F$ must be positive and the local minimum negative."),
             [f"Eq(diff({pe(G)}, x).subs(x, {p}), 0)", f"Eq(diff({pe(G)}, x).subs(x, {q}), 0)", f"Eq(({pe(G)}).subs(x, {p}) - ({pe(G)}).subs(x, {q}) - 1, {r})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тэгш өнцөгтүүдийн нийлбэр", "Sums of rectangles"),
         ("Нийлбэр бүрт өргөн ба өндрийг ялгаж уншина. Тэгш өнцөгт олшрох тусам нийлбэр интеграл руу ойртоно.", "In every sum tell the widths from the heights. With more and more rectangles the sum approaches the integral."),
         ("Риманы нийлбэрийг график, хүснэгтээс олж, интегралыг доод, дээд талаас нь хязгаарлаж, нийлбэрийг интеграл гэж таних.", "Find Riemann sums from graphs and tables, trap an integral between two sums, and recognise a sum as an integral."),
         ("$[a; b]$ завсрын $n$ тэнцүү хэсэг бүрийн өргөн $\\Delta x = \\frac{b - a}{n}$. Өндөр бүрийг өргөнөөр нь үржүүлж нэмнэ.", "Each of $n$ equal parts from $a$ to $b$ has width $\\Delta x = \\frac{b - a}{n}$. Multiply each height by its width and add."))


@B.kind("stripped-drill", 1, [(2, 5, 6, 0), (-1, 3, 8, 0), (1, 4, 12, 1)])
def _(a, b, k, right):
    h = Q(b - a, k)
    r, e2 = (a + h, a + 2 * h) if right else (b - h, b - 2 * h)
    D = lambda v: f"${dec(v)}$"
    side, most = (("баруун", "right"), ("хамгийн бага", "least")) if right else (("зүүн", "left"), ("хамгийн их", "greatest"))
    e = a if right else b
    s = "+" if right else "-"
    return P(f"${IN(a, b, 'f(x)')}$ интегралыг өргөн нь тэнцүү ${k}$ тэгш өнцөгтөөр ойролцоолж, өндрийг {side[0]} үзүүрт нь авна. Өндөр авах {most[0]} $x$ хэд вэ? Аравтын бутархайгаар бичээрэй.", f"The integral ${IN(a, b, 'f(x)')}$ is estimated with ${k}$ rectangles of equal width and {side[1]} endpoints. What is the {most[1]} $x$ at which a height is taken? Write it as a decimal.",
             D(r), [(D(Q(e)), "other-end", (f"$x = {e}$ нь завсрын зах, гэхдээ {side[0]} үзүүр биш.", f"$x = {e}$ is an end of the interval, but it is not a {side[1]} endpoint.")),
                    (D(e2), "count", ("Нэг алхам илүү явжээ.", "That is one step too far.")),
                    (D(Q(e + (1 if right else -1))), "width", (f"Тэгш өнцөгтийн өргөн $1$ биш, $\\Delta x = {dec(h)}$.", f"The width of a rectangle is not $1$ but $\\Delta x = {dec(h)}$.")),
                    (D(Q(b if right else a)), "first", ("Энэ нь завсрын нөгөө зах.", "That is the other end of the interval."))],
             (f"$\\Delta x = \\frac{{{b} - {br(a)}}}{{{k}}} = {dec(h)}$. {'Эхний тэгш өнцөгтийн баруун' if right else 'Сүүлийн тэгш өнцөгтийн зүүн'} үзүүр $x = {e} {s} {dec(h)} = {dec(r)}$.", f"$\\Delta x = \\frac{{{b} - {br(a)}}}{{{k}}} = {dec(h)}$. The {'right endpoint of the first' if right else 'left endpoint of the last'} rectangle is $x = {e} {s} {dec(h)} = {dec(r)}$."),
             ("Эхлээд нэг тэгш өнцөгтийн өргөнийг олоорой.", "First find the width of one rectangle."),
             [f"Eq({a} + {1 if right else k - 1}*Rational({b - a},{k}), {S(r)})"])


@B.kind("figure", 1, [([(0, 1), (1, 3), (2, 4), (3, 4), (4, 2)], 1, 1), ([(0, 5), (2, 6), (4, 4), (6, 1)], 2, 0), ([(1, 3), (3, 5), (5, 4)], 2, .5)])
def _(p, w, at):
    co = np.polyfit([a for a, _ in p], [b for _, b in p], len(p) - 1)
    f = lambda t: float(np.polyval(co, t))
    k, end = (4, 4) if w == 1 else (3, 6)
    hs = [round(f((i + at) * w), 6) for i in range(k)]
    assert all(h == int(h) for h in hs) and all(0 < f(end * i / 60) < 7 for i in range(61))
    hs = [int(h) for h in hs]
    r = w * sum(hs)
    o = [(n(sum(hs)), "no-width")] if w > 1 else []
    if at != .5:
        o.append((n(w * sum(round(f((i + 1 - at) * w)) for i in range(k))), "other-end"))
    else:
        o.append((n(k * sum(hs)), "count", (f"Өргөнийг ${k}$ гэж уншжээ. Энэ нь тэгш өнцөгтийн тоо.", f"The width was read as ${k}$. That is the number of rectangles.")))
    o.append((n(max(hs) * k * w), "tallest", ("Бүх тэгш өнцөгтийг хамгийн өндөртэй нь адил гэж тооцжээ.", "Every rectangle was given the height of the tallest one.")))
    if w == 1:
        o.append((n(r + p[0][1]), "count", ("Таван өндөр нэмжээ. Зурагт дөрвөн тэгш өнцөгт байна.", "Five heights were added. There are four rectangles in the figure.")))
    X, Y = (0, end + 1), (0, 7)
    cal = f"{w} \\cdot ({' + '.join(map(str, hs))}) = {r}"
    return P("Зурагт $y = f(x)$ функцийн график ба Риманы нийлбэрийн тэгш өнцөгтүүдийг дүрсэлжээ. Энэ нийлбэрийн утгыг олоорой.", "The figure shows the graph of $y = f(x)$ and the rectangles of a Riemann sum. Find the value of this sum.",
             n(r), o, (f"Өргөн ${w}$, өндрүүд {', '.join(n(h) for h in hs)}. Нийлбэр ${cal}$.", f"The width is ${w}$ and the heights are {', '.join(n(h) for h in hs)}. The sum is ${cal}$."),
             ("Тэгш өнцөгт бүрийн дээд талын $y$-ийг уншаарай.", "Read the $y$ of the top side of each rectangle."),
             ["Eq(" + " + ".join(f"{w}*{h}" for h in hs) + f", {r})"], fig=plane(x=X, y=Y, **bars(f, 0, end, k, X, Y, at=at)))


@B.kind("reverse", 2, [(30, 42, "I"), (50, 34, "I"), (18, 32, "R")])
def _(L, R_, ask):
    m = (L + R_) // 2
    i = "$I = \\int_{a}^{b} f(x)\\,dx$"
    if ask == "I":
        st = (f"$f$ шугаман функц. $a \\le x \\le b$ завсарт өргөн нь тэнцүү, ижил тооны тэгш өнцөгт авахад зүүн үзүүрийн нийлбэр ${L}$, баруун үзүүрийн нийлбэр ${R_}$ гарав. {i} интегралын яг утгыг олоорой.", f"$f$ is a linear function. For $a \\le x \\le b$, with the same number of rectangles of equal width, the left endpoint sum is ${L}$ and the right endpoint sum is ${R_}$. Find the exact value of {i}.")
        r, o = m, [(n(L + R_), "not-halved", ("Хоёр нийлбэрийг нэмээд $2$-т хуваагаагүй байна.", "The two sums were added but not halved.")), (n(max(L, R_)), "one-sum", ("Энэ нийлбэр интегралаас их. График дээгүүр гарсан хэсгийг хасаагүй байна.", "This sum is larger than the integral. The parts above the graph were not removed.")), (n(abs(R_ - L)), "difference", ("Энэ нь хоёр нийлбэрийн ялгавар.", "That is the difference of the two sums."))]
    else:
        st = (f"$f$ шугаман функц, {i} интегралын яг утга ${m}$. $a \\le x \\le b$ завсарт өргөн нь тэнцүү тэгш өнцөгт авахад зүүн үзүүрийн нийлбэр ${L}$ гарав. Мөн тооны тэгш өнцөгттэй баруун үзүүрийн нийлбэрийг олоорой.", f"$f$ is a linear function and the exact value of {i} is ${m}$. For $a \\le x \\le b$, with rectangles of equal width, the left endpoint sum is ${L}$. Find the right endpoint sum with the same number of rectangles.")
        r, o = R_, [(n(m), "same", ("Энэ нь интегралын утга. Баруун үзүүрийн нийлбэр түүнээс ялгаатай.", "That is the integral. The right endpoint sum is different.")), (n(m - L), "gap", ("Энэ нь интеграл ба зүүн үзүүрийн нийлбэрийн зөрүү.", "That is only the gap between the integral and the left sum.")), (n(Q(L + m, 2)), "mean", ("Энэ хоёр тооны дундаж биш. Интеграл өөрөө хоёр нийлбэрийн дундаж.", "It is not the mean of these two numbers. The integral itself is the mean of the two sums."))]
    up = L < R_
    return P(*st, n(r), o,
             (f"График шулуун тул зурвас бүрт зүүн үзүүрийн тэгш өнцөгтөөс {'дутсан' if up else 'илүү гарсан'} гурвалжин баруун үзүүрийнхээс {'илүү гарсан' if up else 'дутсан'} гурвалжинтай тэнцүү. Иймд ${m} = \\frac{{{L} + {R_}}}{{2}}$.", f"The graph is a straight line, so on each strip the triangle {'missed' if up else 'added'} by the left endpoint rectangle equals the triangle {'added' if up else 'missed'} by the right endpoint one. So ${m} = \\frac{{{L} + {R_}}}{{2}}$."),
             ("Нэг зурвас дээр шулуун, зүүн ба баруун тэгш өнцөгтийг зураарай.", "Draw the line and both rectangles over one strip."),
             [f"Eq(2*{m}, {L} + {R_})", f"Eq(integrate({L} + {R_ - L}*x, (x, 0, 1)), {m})"])


@B.kind("compare", 2, [((0, 2, 4, 6), (1, 4, 5, 9), 1), ((0, 3, 6, 9), (10, 7, 3, 2), 0), ((1, 3, 5, 7), (-4, -1, 2, 6), 1)])
def _(xs, v, up):
    h = xs[1] - xs[0]
    lows, highs = (v[:-1], v[1:]) if up else (v[1:], v[:-1])
    lo, hi = h * sum(lows), h * sum(highs)
    a, b = xs[0], xs[-1]
    C = lambda p, q: f"${p} < I < {q}$"
    s = lambda u: f"{h} \\cdot ({plus(*u)})"
    tb = table(["$x$", *map(n, xs)], [["$f(x)$", *map(n, v)]])
    w = ("өсөх", "increasing") if up else ("буурах", "decreasing")
    ends = (("зүүн", "left"), ("баруун", "right")) if up else (("баруун", "right"), ("зүүн", "left"))
    return P(f"$f$ бол тасралтгүй, {w[0]} функц. $I = {IN(a, b, 'f(x)')}$ интегралыг хүснэгтийн утгуудаар доод, дээд талаас нь аль болох нарийн хязгаарлаж, $p < I < q$ хэлбэрээр бичээрэй.{tb}", f"The continuous function $f$ is {w[1]}. Use the values in the table to trap $I = {IN(a, b, 'f(x)')}$ as narrowly as possible, and write the result in the form $p < I < q$.{tb}",
             C(lo, hi), [(C(min(v) * (b - a), max(v) * (b - a)), "crude", ("Энэ нь үнэн боловч хэт өргөн. Гурван зурвас тус бүр дээр хязгаарлаарай.", "This is true but too wide. Trap the integral on each of the three strips.")),
                         (C(sum(lows), sum(highs)), "no-width"),
                         (C(lo, h * sum(v)), "count", ("Дээд хязгаарт гурван зурваст дөрвөн өндөр авчээ.", "For the upper bound four heights were used for three strips."))],
             (f"Функц {w[0]} тул {ends[0][0]} үзүүрийн нийлбэр бага: ${s(lows)} = {lo}$, {ends[1][0]} үзүүрийн нийлбэр их: ${s(highs)} = {hi}$.", f"The function is {w[1]}, so the {ends[0][1]} endpoint sum is too small: ${s(lows)} = {lo}$, and the {ends[1][1]} endpoint sum is too large: ${s(highs)} = {hi}$."),
             ("Зурвас бүрт хамгийн бага ба хамгийн их өндрийг авна.", "On each strip take the least and the greatest height."),
             [f"Eq({h}*({'+'.join(f'({u})' for u in lows)}), {lo})", f"Eq({h}*({'+'.join(f'({u})' for u in highs)}), {hi})"])


@B.kind("multi-step", 2, [(8, 40, (4, 6, 9, 11)), (4, 22, (3, 5, 8, 10)), (12, 36, (2, 5, 3, 4))])
def _(b, L, v):
    w = Q(b, 4)
    r = Q(L, 2) + w / 2 * sum(v)
    xs = [w / 2 + i * w for i in range(4)]
    tb = table(["$x$", *[f"${dec(t)}$" for t in xs]], [["$f(x)$", *map(n, v)]])
    s = " + ".join(map(str, v))
    cal = f"{rat(w / 2)} \\cdot ({s}) = {rat(w / 2 * sum(v))}"
    return P(f"$0 \\le x \\le {b}$ завсарт өргөн нь тэнцүү $4$ тэгш өнцөгттэй зүүн үзүүрийн нийлбэр ${L}$ байв. Зурвас бүрийг таллаж $8$ тэгш өнцөгт болгоно. Хүснэгт ашиглан шинэ зүүн үзүүрийн нийлбэрийг олоорой.{tb}", f"For $0 \\le x \\le {b}$ the left endpoint sum with $4$ rectangles of equal width was ${L}$. Each strip is now cut in half, which gives $8$ rectangles. Use the table to find the new left endpoint sum.{tb}",
             n(r), [(n(L + w * sum(v)), "old-width", ("Хуучин өргөнөөр тооцжээ. Одоо бүх тэгш өнцөгт хоёр дахин нарийн.", "The old width was used. Now every rectangle is half as wide.")),
                    (n(w * sum(v)), "new-only", ("Зөвхөн шинэ өндрүүдийг, хуучин өргөнөөр авчээ.", "Only the new heights were used, with the old width.")),
                    (n(L + w / 2 * sum(v)), "half", ("Хуучин өндрүүдийн тэгш өнцөгт ч хоёр дахин нарийссан.", "The rectangles of the old heights are now half as wide too."))],
             (f"Хуучин өндрүүд хагас өргөнтэй болж ${rat(Q(L, 2))}$ өгнө. Шинэ өндрүүд ${cal}$ өгнө. Нийт ${rat(r)}$.", f"The old heights now have half the width and give ${rat(Q(L, 2))}$. The new heights give ${cal}$. In all ${rat(r)}$."),
             ("Хуучин дөрвөн өндөр шинэ нийлбэрт хэвээр орно. Өргөн нь яасан бэ?", "The four old heights are still in the new sum. What has happened to their width?"),
             [f"Eq({S(w / 2)}*({S(L / w)} + {'+'.join(map(str, v))}), {S(r)})"])


@B.kind("modelling", 2, [((0, 2, 5, 9, 12), (0, 1, 2, Q(3, 2), 0), 0), ((0, 3, 4, 8, 10), (0, 2, 3, 1, 0), 1), ((0, 1, 4, 6, 8), (0, 1, Q(5, 2), 2, 0), 0)])
def _(xs, d, right):
    ws = [b - a for a, b in zip(xs, xs[1:])]
    L, R_ = (sum((w * h for w, h in zip(ws, u)), Q(0)) for u in (d[:-1], d[1:]))
    r, o = (R_, L) if right else (L, R_)
    u = d[1:] if right else d[:-1]
    U = lambda v: (f"${dec(v)}$ м²", f"${dec(v)}$ m²")
    side = ("баруун", "right") if right else ("зүүн", "left")
    t = lambda a, b: table([a, *map(n, xs)], [[b, *[f"${dec(v)}$" for v in d]]])
    cal = " + ".join(f"{w} \\cdot {dec(h)}" for w, h in zip(ws, u)) + f" = {dec(r)}"
    return P(f"Голын зүүн эргээс баруун эрэг хүртэл шулуун татсан олсны дагуу усны гүнийг хэмжив. Хэмжилтийн хөрш хоёр цэгийн хоорондох гүнийг {side[0]} захынх нь гүнтэй тэнцүү гэж үзэж, голын хөндлөн огтлолын талбайг ойролцоолоорой.{t('Зай, м', 'Гүн, м')}", f"The depth of a river was measured along a rope stretched straight from the left bank to the right bank. Between two neighbouring points of measurement take the depth to be the depth at the {side[1]} one, and estimate the area of the cross-section of the river.{t('Distance, m', 'Depth, m')}",
             U(r), [(U(o), "other-end"), (U(Q(xs[-1], 4) * sum(d)), "equal-width", ("Хэсгүүдийн өргөнийг тэнцүү гэж үзжээ. Зайнуудын ялгаврыг хараарай.", "The parts were taken to be equally wide. Look at the differences of the distances.")), (U(sum(d)), "no-width")],
             (f"Өргөнүүд: {', '.join(n(w) for w in ws)}. Талбай ${cal}$ м².", f"The widths are {', '.join(n(w) for w in ws)}. The area is ${cal}$ m²."),
             ("Хэмжилтийн цэгүүдийн хоорондох зай ижил биш.", "The points of measurement are not equally spaced."),
             ["Eq(" + " + ".join(f"{w}*{S(h)}" for w, h in zip(ws, u)) + f", {S(r)})"])


@B.kind("reverse", 3, [(3, 2, 0), (4, 5, 1), (1, 3, 2)])
def _(a, w, i):
    inn = f"{a} + \\frac{{{w}k}}{{n}}"
    term, f, g = [(f"\\left({inn}\\right)^2", "x^2", lambda t: t ** 2), (f"\\sqrt{{{inn}}}", "\\sqrt{x}", lambda t: t ** .5), (f"\\frac{{1}}{{{inn}}}", "\\frac{1}{x}", lambda t: 1 / t)][i]
    b = a + w
    N = 4000
    num(g, a, b, sum(w / N * g(a + w * (k - .5) / N) for k in range(1, N + 1)), 1e-5)
    pr = lambda p, q: f"$({p},\\ {q})$"
    s = f"\\displaystyle \\frac{{{w}}}{{n}}\\sum_{{k=1}}^{{n}} {term}"
    return P(f"${s}$ нь $\\displaystyle\\int_a^b {f}\\,dx$ интегралын өргөн нь тэнцүү $n$ тэгш өнцөгттэй баруун үзүүрийн нийлбэр. $(a,\\ b)$ хосыг олоорой.", f"${s}$ is the right endpoint sum for the integral $\\displaystyle\\int_a^b {f}\\,dx$ with $n$ rectangles of equal width. Find the pair $(a,\\ b)$.",
             pr(a, b), [(pr(a, w), "width-as-end", (f"${w}$ нь завсрын урт. Төгсгөлийн цэг биш.", f"${w}$ is the length of the interval, not its end point.")), (pr(0, w), "shift", (f"Интеграл доорх функц ${f}$ тул утгыг $x = {inn}$ цэгүүдэд авна. Эдгээр цэг тэгээс эхлэхгүй.", f"The integrand is ${f}$, so the values are taken at $x = {inn}$. These points do not start from zero.")), (pr(0, 1), "unit", ("$\\frac{k}{n}$ нь $0$ ба $1$ хоёрын хооронд өөрчлөгдөнө. Харин $x$ өөр завсарт байна.", "$\\frac{k}{n}$ runs between $0$ and $1$, but $x$ runs over another interval."))],
             (f"Өргөн $\\Delta x = \\frac{{{w}}}{{n}}$ тул $b - a = {w}$. Цэгүүд $x_k = {inn}$ тул $a = {a}$, $k = n$ үед $b = {a} + {w} = {b}$.", f"The width is $\\Delta x = \\frac{{{w}}}{{n}}$, so $b - a = {w}$. The points are $x_k = {inn}$, so $a = {a}$, and $k = n$ gives $b = {a} + {w} = {b}$."),
             ("$\\Delta x$ ба $x_k = a + k\\Delta x$ хоёрыг нийлбэрээс таниарай.", "Find $\\Delta x$ and $x_k = a + k\\Delta x$ in the sum."),
             [f"Eq({a} + {w}, {b})", f"Eq(limit({w}/n*Sum(({a} + {w}*k/n)**2, (k, 1, n)).doit(), n, oo), integrate(x**2, (x, {a}, {b})))"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Тэмдэгтэй талбайг унших", "Reading signed area"),
         ("Эхлээд зураг ба тэгш хэмийг хараарай. Энэ хэсэгт эх функц бараг хэрэггүй.", "Look at the picture and the symmetry first. Antiderivatives are hardly needed in this part."),
         ("Интегралыг дүрсийн тэмдэгтэй талбай, тэгш хэм, тэнцэтгэл бишээр олох.", "Find an integral from the signed area of figures, from symmetry and from bounds."),
         ("Тэнхлэгийн дээрх талбай нэмэх, доорх талбай хасах тэмдэгтэй.", "Area above the axis counts as plus, area below it as minus."))


@C.kind("figure", 2, [([(-6, 0), (-3, 3), (0, 0)], (3, 0, 3, -1), -6, 6), ([(1, 0), (3, -4), (6, 0)], (-2, 0, 3, 1), -5, 6), ([(2, 1), (6, -3)], (0, 1, 2, 1), -2, 6)])
def _(q, circ, a, b):
    h, k, r, s = circ
    half = Q(s * r * r, 2)  # times pi
    semi = [(h - r * math.cos(math.pi * i / 40), k + s * r * math.sin(math.pi * i / 40)) for i in range(41)]
    num(lambda t: k + s * mpmath.sqrt(max(0, r * r - (t - h) ** 2)), h - r, h + r, 2 * r * k + math.pi * float(half), 1e-3)
    tri = area(q, q[0][0], q[-1][0])
    flat = tri + 2 * r * k
    T = lambda c, p: f"${rat(c)} {'-' if p < 0 else '+'} {rat(abs(p))}\\pi$" if c else f"${rat(p)}\\pi$"
    if k:
        o = [(T(9, half), "signed"), (T(-4, half), "missing", ("Хагас дугуйн доорх тэгш өнцөгтийг тооцоогүй байна.", "The rectangle under the semicircle was left out.")), (T(0, 2 * half), "circle", ("Бүтэн дугуйн талбай авчээ. Энд хагас нь байна.", "The area of a whole circle was used. Here there is half of it."))]
        c1 = "4 \\cdot 1 + \\frac{1}{2} \\cdot \\pi \\cdot 2^2 = 4 + 2\\pi"
        c2 = "4 + 2\\pi + \\frac{1}{2} - \\frac{9}{2} = 2\\pi"
        why = (f"Хагас дугуй тэгш өнцөгт дээр байрлана: ${c1}$. Дараа нь тэнхлэгийн дээр $\\frac{{1}}{{2}}$, доор $\\frac{{9}}{{2}}$ талбайтай гурвалжин бий: ${c2}$.", f"The semicircle stands on a rectangle: ${c1}$. Then come triangles of area $\\frac{{1}}{{2}}$ above the axis and $\\frac{{9}}{{2}}$ below it: ${c2}$.")
    else:
        o = [(T(abs(flat), abs(half)), "signed"), (T(flat, 2 * half), "circle", ("Бүтэн дугуйн талбай авчээ. Энд хагас нь байна.", "The area of a whole circle was used. Here there is half of it.")), (T(2 * flat, half), "triangle", ("Гурвалжны талбайг $2$-т хуваагаагүй байна.", "The area of the triangle was not halved."))]
        up, dn = ("тэнхлэгийн дээр", "above the axis"), ("тэнхлэгийн доор", "below the axis")
        t1, t2 = (up, dn) if tri > 0 else (dn, up)
        c1 = f"\\frac{{1}}{{2}} \\cdot {q[-1][0] - q[0][0]} \\cdot {abs(q[1][1])} = {abs(tri)}"
        c2 = f"\\frac{{1}}{{2}} \\cdot \\pi \\cdot {r}^2 = {rat(abs(half))}\\pi"
        why = (f"Гурвалжин {t1[0]}: ${c1}$. Хагас дугуй {t2[0]}: ${c2}$. Интеграл {T(flat, half)}.", f"The triangle is {t1[1]}: ${c1}$. The semicircle is {t2[1]}: ${c2}$. The integral is {T(flat, half)}.")
    return P(f"Зурагт $y = f(x)$ функцийн график хагас тойрог ба хэрчмээс тогтоно. ${IN(a, b, 'f(x)')}$ интегралыг $\\pi$-ээр илэрхийлээрэй.", f"In the figure the graph of $y = f(x)$ is made of a semicircle and {'a line segment' if len(q) == 2 else 'line segments'}. Express ${IN(a, b, 'f(x)')}$ in terms of $\\pi$.",
             T(flat, half), o, why, ("Мужийг танил дүрсүүдэд хувааж, тэмдгийг нь тогтоогоорой.", "Split the region into familiar shapes and decide the sign of each."),
             [f"Eq({chk_line(q, q[0][0], q[-1][0])} + {2 * r * k}, {S(flat)})", f"Eq({s}*integrate(sqrt({r}**2-x**2), (x, {-r}, {r})), {S(half)}*pi)"],
             fig=plane(x=(-8, 8), y=(-8, 8), paths=[[(round(u, 4), round(v, 4)) for u, v in semi]] + path(q)))


@C.kind("figure", 2, [(1, 2, 6, 4, [("A", 0, 2), ("B", 0, 6), ("C", 2, 6)]), (-1, 4, 6, 4, [("A", 0, 4), ("B", 4, 6), ("C", 0, 6)]), (1, 5, 7, 6, [("A", 0, 7), ("B", 5, 0), ("C", 5, 7)])])
def _(s, p, q, k, L):
    e = sp.expand(Q(s, k) * x * (x - p) * (x - q))
    val = {l: sp.integrate(e, (x, a, b)) for l, a, b in L}
    lim = {l: (a, b) for l, a, b in L}
    o = sorted(val, key=val.get)
    h1, h2 = sp.integrate(e, (x, 0, p)), sp.integrate(e, (x, p, q))
    assert max(abs(h1), abs(h2)) > 3 * min(abs(h1), abs(h2))  # the picture must settle it
    al = [chain(*c) for c in ([o[0], o[2], o[1]], [o[1], o[0], o[2]], [o[2], o[1], o[0]])]
    ints = ", ".join(f"${l} = {IN(a, b, 'f(x)')}$" for l, a, b in L)
    side = lambda v: ("дээр", "above") if v > 0 else ("доор", "below")
    s1, s2 = side(h1), side(h2)
    bigger = ("эхний", "first") if abs(h1) > abs(h2) else ("хоёр дахь", "second")
    signs = ", ".join(f"${l} {'>' if val[l] > 0 else '<'} 0$" for l, _, _ in L)
    J = lambda l: f"integrate({e}, (x, {lim[l][0]}, {lim[l][1]}))"
    return P(f"Зурагт $y = f(x)$ функцийн график байна. {ints} гурвыг багаас нь их рүү нь $<$ тэмдгээр жагсааж, $A$, $B$, $C$ үсгээр бичээрэй.", f"The figure shows the graph of $y = f(x)$. Put {ints} in order from least to greatest with $<$, using the letters $A$, $B$, $C$.",
             chain(*o), [(a, "order") for a in al],
             (f"$0$ ба ${p}$ хоёрын хоорондох муж тэнхлэгийн {s1[0]}, ${p}$ ба ${q}$ хоёрын хоорондох муж {s2[0]}, {bigger[0]} муж нь хавьгүй том. Иймд {signs}, эндээс {chain(*o)}.", f"The region between $0$ and ${p}$ is {s1[1]} the axis, the one between ${p}$ and ${q}$ is {s2[1]} it, and the {bigger[1]} region is much larger. So {signs}, which gives {chain(*o)}."),
             ("Интеграл бүрийн тэмдгийг эхлээд тогтоогоорой. Хязгаарын дарааллыг бас анзаараарай.", "Settle the sign of each integral first. Notice the order of the limits too."),
             [f"{J(u)} < {J(v)}" for u, v in zip(o, o[1:])],
             fig=plane(x=(0, 8), y=(-5, 6), yStep=1, paths=curve(sp.lambdify(x, e), (0, 8), (-5, 6))))


@C.kind("figure", 2, [([(0, 0), (2, 4), (6, 4), (8, 0)], 2, 1), ([(0, -3), (5, 2), (7, 0)], 1, 0), ([(0, 1), (2, 1), (6, -3), (8, -1)], -1, 1)])
def _(p, k, big):
    L = p[-1][0]
    fit = max if big else min
    q = []  # the new broken line: p cut where it meets y = k
    for (a, u), (b, v) in zip(p, p[1:]):
        q.append((a, fit(u, k)))
        if (u - k) * (v - k) < 0:
            c = a + Q(k - u) * (b - a) / (v - u)
            assert c == int(c), c  # the crossing is on a grid line
            q.append((int(c), k))
    q.append((L, fit(p[-1][1], k)))
    r, I = area(q, 0, L), area(p, 0, L)
    N = 800
    assert abs(sum(fit(float(at_line(p, Q(2 * i + 1, 2 * N) * L)), k) for i in range(N)) * L / N - float(r)) < 1e-3
    w = ("их", "larger") if big else ("бага", "smaller")
    side = ("доош", "below") if big else ("дээш", "above")
    flat = []
    for (a, u), (b, v) in zip(q, q[1:]):
        if u == v == k:
            flat = flat[:-1] + [(flat[-1][0], b)] if flat and flat[-1][1] == a else flat + [(a, b)]
    cut = (", ".join(f"${a} \\le x \\le {b}$" for a, b in flat), " and ".join(f"${a} \\le x \\le {b}$" for a, b in flat))
    parts = plus(*[area(q, a, b) for (a, _), (b, _) in zip(q, q[1:])])
    return P(f"Зурагт $y = f(x)$ функцийн график байна. $x$ бүрт $h(x)$ нь $f(x)$ ба ${rat(k)}$ гэсэн хоёр тооны {w[0]} нь. ${IN(0, L, 'h(x)')}$ интегралыг олоорой.", f"The figure shows the graph of $y = f(x)$. For every $x$, $h(x)$ is the {w[1]} of the two numbers $f(x)$ and ${rat(k)}$. Find ${IN(0, L, 'h(x)')}$.",
             n(r), [(n(I), "unchanged", ("Энэ нь $f$-ийн интеграл. $h$-ийн графикийг эхлээд зураарай.", "That is the integral of $f$. Draw the graph of $h$ first.")),
                    (n(I + k * L - r), "other-one", (f"Хоёр тооны {'бага' if big else 'их'} нь авагджээ. $h(x)$ бол {w[0]} нь.", f"The {'smaller' if big else 'larger'} of the two numbers was taken. $h(x)$ is the {w[1]} one.")),
                    (n(k * L), "constant", (f"$h(x)$ бүх завсарт ${rat(k)}$ биш. Зарим хэсэгт $h(x) = f(x)$.", f"$h(x)$ is not ${rat(k)}$ all the way. On some parts $h(x) = f(x)$.")),
                    (n(r - k * L), "line-as-axis", (f"Талбайг $x$ тэнхлэгээс биш, $y = {rat(k)}$ шулуунаас хэмжжээ.", f"The area was measured from the line $y = {rat(k)}$, not from the $x$-axis."))],
             (f"$f$-ийн график $y = {rat(k)}$ шулуунаас {side[0]} орох хэсэгт ({cut[0]}) $h(x) = {rat(k)}$, бусад хэсэгт $h(x) = f(x)$. $h$-ийн графикийн хэрчим бүрийн тэмдэгтэй талбайг нэмнэ: ${parts} = {rat(r)}$.", f"Where the graph of $f$ is {side[1]} the line $y = {rat(k)}$ ({cut[1]}), $h(x) = {rat(k)}$, and elsewhere $h(x) = f(x)$. Add the signed areas under the pieces of the graph of $h$: ${parts} = {rat(r)}$."),
             (f"$y = {rat(k)}$ шулууныг зураад, $f$-ийн графикийн аль хэсэг солигдохыг хараарай.", f"Draw the line $y = {rat(k)}$ and see what parts of the graph of $f$ are replaced."),
             [f"Eq({chk_line(q, 0, L)}, {S(r)})"], fig=plane(x=(0, 9), y=(-5, 5), paths=path(p), points=dots(p)))


@C.kind("multi-step", 2, [(2, "x", "x", 3), (4, "2x^3", "2*x**3", -1), (3, "\\sin x", "sin(x)", 2)])
def _(r, od, os_, b):
    v = Q(b * r * r, 2)
    g = sp.lambdify(x, sp.sympify(os_), "mpmath")
    num(lambda t: (g(t) + b) * mpmath.sqrt(abs(r * r - t * t)), -r, r, float(v) * math.pi, 1e-3)
    p = lambda t: f"${rat(t)}\\pi$"
    ro = f"\\sqrt{{{r * r} - x^2}}"
    I = IN(-r, r, f"({od} {sg(b)}){ro}")
    c = f"{IN(-r, r, ro)} = \\frac{{1}}{{2}} \\cdot \\pi \\cdot {r}^2 = {rat(Q(r * r, 2))}\\pi"
    return P(f"${I}$ интегралын яг утгыг олоорой.", f"Find the exact value of ${I}$.",
             p(v), [(p(2 * v), "circle", ("Бүтэн дугуйн талбай авчээ. Язгуур нь зөвхөн хагас тойрог өгнө.", "The area of a whole circle was used. The root gives only a semicircle.")),
                    (n(0), "odd", (f"Зөвхөн ${od} \\cdot {ro}$ хэсэг сондгой. Нөгөө хэсэг нь үлдэнэ.", f"Only the part ${od} \\cdot {ro}$ is odd. The other part stays.")),
                    (p(-v), "sign")],
             (f"${od} \\cdot {ro}$ сондгой функц тул түүний интеграл $0$. ${c}$ нь хагас дугуйн талбай. Иймд хариу ${b} \\cdot {rat(Q(r * r, 2))}\\pi = {rat(v)}\\pi$.", f"${od} \\cdot {ro}$ is an odd function, so its integral is $0$. The area of a semicircle is ${c}$. So the answer is ${b} \\cdot {rat(Q(r * r, 2))}\\pi = {rat(v)}\\pi$."),
             ("Хаалт нээж хоёр интегралд салгаарай. Нэг нь сондгой функц.", "Open the bracket and split it into two integrals. One has an odd integrand."),
             [f"Eq(integrate({b}*sqrt({r * r}-x**2), (x, {-r}, {r})), {S(v)}*pi)", f"Eq(simplify(({os_}).subs(x, -x) + {os_}), 0)"])


@C.kind("multi-step", 3, [(0, 3, 1, 2), (0, 4, 6, -1), (1, 3, 3, 4)])
def _(a, b, u, m):
    L = b - a
    r = u * L + Q(m * L * L, 2)
    ex, sgn = (("хамгийн их", "greatest"), "\\le") if m > 0 else (("хамгийн бага", "least"), "\\ge")
    end = u + m * L
    line = lin(m, u - m * a)
    J = IN(a, b, f"({line})")
    return P(f"$f(x)$ функцийн хувьд $f({a}) = {u}$, мөн $x$ бүрт $f'(x) {sgn} {m}$. ${IN(a, b, 'f(x)')}$ интегралын авч болох {ex[0]} утгыг олоорой.", f"For a function $f(x)$ it is known that $f({a}) = {u}$ and that $f'(x) {sgn} {m}$ for every $x$. Find the {ex[1]} possible value of ${IN(a, b, 'f(x)')}$.",
             n(r), [(n(end * L), "end-height", (f"$x = {b}$ үеийн захын утга ${end}$ тоог бүх завсарт авчээ. Функц $x = {a}$ үед ${u}$ байсан.", f"The extreme value ${end}$ at $x = {b}$ was used on the whole interval. At $x = {a}$ the function is ${u}$.")),
                    (n(u * L), "start-height", (f"$f$-ийг тогтмол ${u}$ гэж үзжээ. Функц өөрчлөгдөж болно.", f"$f$ was taken to be constant, ${u}$. It may change.")),
                    (n(Q(m * L * L, 2)), "no-c", (f"Эхний утга ${u}$ тоог тооцоогүй байна.", f"The starting value ${u}$ was left out."))],
             (f"$x \\ge {a}$ үед $f(x) {sgn} {line}$. Иймд захын утга ${J} = {rat(r)}$. $f(x) = {line}$ үед яг ийм утга гарна.", f"For $x \\ge {a}$, $f(x) {sgn} {line}$. So the extreme value is ${J} = {rat(r)}$. The function $f(x) = {line}$ really gives it."),
             (f"$f$ хамгийн хурдан {'өсөхөд' if m > 0 else 'буурахад'} график нь ямар шулуун болох вэ?", f"If $f$ {'rises' if m > 0 else 'falls'} as fast as it can, what line is its graph?"),
             [f"Eq(integrate({u}+({m})*(x-{a}), (x, {a}, {b})), {S(r)})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Тэгш хэм ба чанарууд", "Symmetry and properties"),
         ("Тэгш, сондгой, үетэй функцийн интегралын нэг хэсгээс бүхлийг нь олно.", "For even, odd and periodic functions one part of the integral gives the whole."),
         ("Интегралын чанар ба функцийн тэгш хэмээр томьёогүй интеграл олох.", "Find integrals without a formula from their properties and the symmetry of the function."),
         ("Тэгш $f$: $\\int_{-a}^{a} f(x)\\,dx = 2\\int_{0}^{a} f(x)\\,dx$. Сондгой $f$: $\\int_{-a}^{a} f(x)\\,dx = 0$.", "Even $f$: $\\int_{-a}^{a} f(x)\\,dx = 2\\int_{0}^{a} f(x)\\,dx$. Odd $f$: $\\int_{-a}^{a} f(x)\\,dx = 0$."))

J_ = lambda ab: IN(ab[0], ab[1], "f(x)")


@D.kind("reverse", 1, [
    ((-2, 5), 11, (0, 5), 8, (2, 5), 5, f"${J_((-2, 0))} = 11 - 8 = 3$, ${J_((0, 2))} = 3$, ${J_((2, 5))} = 8 - 3 = 5$", 1),
    ((-4, 1), 13, (0, 1), 3, (1, 4), 7, f"${J_((-4, 0))} = 13 - 3 = 10$, ${J_((0, 4))} = 10$, ${J_((1, 4))} = 10 - 3 = 7$", 1),
    ((-2, 6), 17, (2, 6), 9, (0, 6), 13, f"${J_((-2, 2))} = 17 - 9 = 8$, ${J_((0, 2))} = 4$, ${J_((0, 6))} = 4 + 9 = 13$", 2)])
def _(g1, v1, g2, v2, ask, r, work, k):
    # a function a + b*x**2 with these two integrals gives the same third one
    u, v = sp.symbols("u v")
    H = lambda ab: u * (ab[1] - ab[0]) + v * Q(ab[1] ** 3 - ab[0] ** 3, 3)
    sol = sp.solve([H(g1) - v1, H(g2) - v2], [u, v])
    assert H(ask).subs(sol) == r
    d = v1 - v2
    fb = ("Энэ нь хоёр өгсөн интегралын ялгавар. Асуусан завсрын интеграл биш.", "That is the difference of the two given integrals. The question has another interval.")
    return P(f"$f$ тэгш функц, ${J_(g1)} = {v1}$, ${J_(g2)} = {v2}$ бол ${J_(ask)}$ интегралыг олоорой.", f"$f$ is an even function, ${J_(g1)} = {v1}$ and ${J_(g2)} = {v2}$. Find ${J_(ask)}$.",
             n(r), [(n(d), "difference", fb), (n(v1 + v2), "added", ("Хоёр интегралыг нэмжээ. Завсрууд нь давхцаж байна.", "The two integrals were added, but their intervals overlap.")), (n(v1), "same", (f"Энэ нь ${J_(g1)}$. Асуусан завсар өөр.", f"That is ${J_(g1)}$. The question has another interval.")), (n(v2), "same", (f"Энэ нь ${J_(g2)}$. Асуусан завсар өөр.", f"That is ${J_(g2)}$. The question has another interval."))],
             (f"$f$ тэгш тул тэгийн хоёр талын тэгш хэмтэй хэсгүүдийн интеграл тэнцүү: {work}.", f"$f$ is even, so the integrals over mirror-image parts are equal: {work}."),
             ("Графикийг $y$ тэнхлэгийн хувьд тэгш хэмтэй гэж бодоод, тэнцүү хоёр хэсгийг олоорой.", "Think of the mirror image in the $y$-axis and find two equal parts."),
             [f"Eq({r}, {'%d - (%d - %d)' % (v2, v1, v2) if g2 == (0, 5) else '(%d - %d) - %d' % (v1, v2, v2) if g2 == (0, 1) else 'Rational(%d - %d, 2) + %d' % (v1, v2, v2)})"])


@D.kind("figure", 2, [([(0, 0), (2, 4), (6, 0)], -2, 6), ([(0, 0), (1, -2), (3, 2), (6, 2)], -6, 1), ([(0, 0), (2, -4), (4, 2), (6, 4)], -4, 6)])
def _(p, a, b):
    lo, hi = sorted((abs(a), abs(b)))
    flip = abs(a) > abs(b)
    full, small, mid = area(p, 0, hi), area(p, 0, lo), area(p, lo, hi)
    r = -mid if flip else mid
    f = lambda t: float(at_line(p, Q(t).limit_denominator(10 ** 6)) if t >= 0 else -at_line(p, Q(-t).limit_denominator(10 ** 6)))
    N = 400 * (b - a)
    assert abs(sum(f(a + (i + .5) / 400) for i in range(N)) / 400 - float(r)) < 1e-3
    rest = (-hi, -lo) if flip else (lo, hi)
    m = f"{J_((lo, hi))} = {rat(mid)}"
    return P(f"$f$ сондгой функц. Зурагт түүний графикийн $0 \\le x \\le 6$ хэсгийг зуржээ. ${J_((a, b))}$ интегралыг олоорой.", f"$f$ is an odd function. The figure shows the part of its graph for $0 \\le x \\le 6$. Find ${J_((a, b))}$.",
             n(r), [(n(full + small), "as-even", ("Функцийг тэгш гэж үзжээ. Сондгой функцийн зүүн талын хэсэг эсрэг тэмдэгтэй.", "The function was treated as even. For an odd function the left part has the opposite sign.")),
                    (n(-r), "sign"), (n(full), "right-only", (f"Энэ нь ${J_((0, hi))}$. Асуусан завсар өөр.", f"That is ${J_((0, hi))}$. The interval in the question is different.")),
                    (n(small), "small", (f"Энэ нь ${J_((0, lo))}$.", f"That is ${J_((0, lo))}$.")), (n(at_line(p, hi)), "height")],
             (f"$f$ сондгой тул ${J_((-lo, lo))} = 0$. Үлдсэн нь ${J_(rest)}$. " + (f"Зургаас ${m}$, сондгой тул тэмдэг нь эсрэг болно: ${rat(r)}$." if flip else f"Зургаас ${m}$."), f"$f$ is odd, so ${J_((-lo, lo))} = 0$. What is left is ${J_(rest)}$. " + (f"From the figure ${m}$, and since $f$ is odd the sign changes: ${rat(r)}$." if flip else f"From the figure ${m}$.")),
             ("Тэгийн хоёр талд тэнцүү зайд орших хэсгүүд хорогдоно.", "Parts at equal distances on the two sides of zero cancel."),
             [f"Eq({'-' if flip else ''}({chk_line(p, lo, hi)}), {S(r)})"], fig=plane(x=(0, 7), y=(-5, 5), paths=path(p), points=dots(p)))


@D.kind("figure", 2, [([(0, 2), (2, 2), (3, -2), (4, 2)], 0, 22), ([(0, 0), (2, 4), (6, 0)], 2, 26), ([(0, -2), (2, 2), (4, 2), (5, -2)], 5, 29)])
def _(p, a, b):
    T = p[-1][0]
    assert p[0][1] == p[-1][1]
    I = area(p, 0, T)
    H = lambda u: (u // T) * I + area(p, 0, u % T)
    r = H(b) - H(a)
    k, rest = (b - a) // T, (b - a) % T
    ex = area(p, 0, rest)
    f = lambda t: float(at_line(p, Q(int(round(t * 1000)) % (1000 * T), 1000)))
    assert abs(sum(f(a + (i + .5) / 100) for i in range(100 * (b - a))) / 100 - float(r)) < 1e-3
    o = [(n(k * I), "whole-only", (f"Зөвхөн ${k}$ бүтэн үеийг тоолжээ. Үлдсэн хэсэг орхигдсон.", f"Only the ${k}$ whole periods were counted. The rest was left out.")), (n((k + 1) * I), "count", (f"Үеийн тоог илүү авчээ. Завсрын урт ${b - a}$, нэг үе ${T}$.", f"Too many periods were counted. The interval has length ${b - a}$ and one period is ${T}$.")),
         (n(I), "one-period", ("Энэ нь зөвхөн нэг үеийн интеграл.", "That is the integral over one period only.")), (n(H(b)), "from-zero", (f"Завсар $0$ цэгээс биш, $x = {a}$ цэгээс эхэлнэ.", f"The interval starts at $x = {a}$, not at $0$."))]
    size = [abs(f((i + .5) / 100)) / 100 for i in range(100 * T)]
    o.append((n(k * round(sum(size)) + round(sum(size[:100 * rest]))), "signed"))
    one = (f"Нэг үеийн интеграл ${J_((0, T))} = {rat(I)}$.", f"Over one period ${J_((0, T))} = {rat(I)}$.")
    if rest:
        st = f"{k} \\cdot {rat(I)} + {rat(ex)} = {rat(r)}"
        w = (f"{one[0]} Завсрын урт ${b - a} = {k} \\cdot {T} + {rest}$, үлдсэн хэсэг үеийн эхнээс эхэлнэ: ${J_((0, rest))} = {rat(ex)}$. Нийт ${st}$.", f"{one[1]} The interval has length ${b - a} = {k} \\cdot {T} + {rest}$, and the rest starts at the beginning of a period: ${J_((0, rest))} = {rat(ex)}$. In all ${st}$.")
    else:
        w = (f"{one[0]} Завсрын урт ${b - a} = {k} \\cdot {T}$ тул яг ${k}$ үе багтана. Үеийг хаанаас эхэлж авах нь хамаагүй: ${k} \\cdot {rat(I)} = {rat(r)}$.", f"{one[1]} The interval has length ${b - a} = {k} \\cdot {T}$, exactly ${k}$ periods. It does not matter where a period starts: ${k} \\cdot {rat(I)} = {rat(r)}$.")
    return P(f"$x$ бүрт $f(x + {T}) = f(x)$. Зурагт $f$-ийн графикийн $0 \\le x \\le {T}$ хэсгийг зуржээ. ${J_((a, b))}$ интегралыг олоорой.", f"For every $x$, $f(x + {T}) = f(x)$. The figure shows the graph of $f$ for $0 \\le x \\le {T}$. Find ${J_((a, b))}$.",
             n(r), o, w, ("Завсарт хэдэн бүтэн үе багтах вэ?", "How many whole periods fit into the interval?"),
             [f"Eq({k}*({chk_line(p, 0, T)}) + {chk_line(p, 0, rest) if rest else 0}, {S(r)})"], fig=plane(x=(0, 7), y=(-3, 5), paths=path(p), points=dots(p)))


@D.kind("figure", 2, [(5, 3, Q(1, 2)), (1, 4, 1), (6, -2, 2)])
def _(a, b, L):
    L = Q(L)
    v = Q(a + b, 2) * L
    num(lambda t: a * mpmath.sin(t) ** 2 + b * mpmath.cos(t) ** 2, 0, float(L) * math.pi, float(v) * math.pi)

    def p(t):
        t = Q(t)
        top = ("" if abs(t.p) == 1 else str(abs(t.p))) + "\\pi"
        return ("-" if t < 0 else "") + (top if t.q == 1 else F(top, t.q))
    ca = "" if a == 1 else a
    e = f"({ca}\\sin^2 x {sg(b)}\\cos^2 x)"
    half = p(L / 2)
    return P(f"Зурагт $y = \\sin^2 x$ (улбар шар) ба $y = \\cos^2 x$ (цэнхэр) функцийн графикийг зуржээ. Зургийн тэгш хэмийг ашиглан ${IN(0, p(L), e)}$ интегралын яг утгыг олоорой.", f"The figure shows the graphs of $y = \\sin^2 x$ (orange) and $y = \\cos^2 x$ (blue). Use the symmetry of the figure to find the exact value of ${IN(0, p(L), e)}$.",
             f"${p(v)}$", [(f"${p(2 * v)}$", "not-halved", ("Хоёр талбайн нийлбэрийг талбай тус бүрийн оронд авчээ.", "The sum of the two areas was used for each of them.")), (f"${p(Q(a - b, 2) * L)}$", "sign", ("Коэффициентүүдийг тэмдэгтэй нь нэмнэ. Энд хасжээ.", "Add the coefficients with their signs. Here they were subtracted.")), (n(a + b), "length", ("Завсрын уртыг тооцоогүй байна.", "The length of the interval was left out.")), (f"${p(Q(a) * L / 2)}$", "one-term", ("Зөвхөн эхний гишүүнийг тооцжээ.", "Only the first term was counted."))],
             (f"Нэг график нь нөгөөгийнхөө тэгш хэмтэй эсвэл шилжүүлсэн хуулбар тул доорх талбай нь тэнцүү. $\\sin^2 x + \\cos^2 x = 1$ тул хоёр талбайн нийлбэр ${p(L)}$, тус бүр нь ${half}$. Интеграл $({a} {sg(b)}) \\cdot {half} = {p(v)}$.", f"One graph is a mirror image or a shifted copy of the other, so the areas under them are equal. As $\\sin^2 x + \\cos^2 x = 1$, the two areas add up to ${p(L)}$ and each is ${half}$. The integral is $({a} {sg(b)}) \\cdot {half} = {p(v)}$."),
             ("Хоёр графикийн доорх талбайг жишээд, нийлбэрийг нь олоорой.", "Compare the areas under the two graphs and find their sum."),
             [f"Eq(simplify(integrate({a}*sin(x)**2 + ({b})*cos(x)**2, (x, 0, {S(L)}*pi)) - {S(v)}*pi), 0)"],
             fig=gf([lambda t: math.sin(t) ** 2, lambda t: math.cos(t) ** 2], 0, L, L / 4, (0, 1), blue=(1,), h=3.2, height=150))


@D.kind("multi-step", 3, [(2, 10, 2), (-1, 4, 2), (3, 2, 3)])
def _(d, i1, r):
    b = Q(3 * (i1 - 2 * d), 2)
    v = 2 * b * Q(r ** 3, 3) + 2 * d * r
    K = lambda l: IN(-l, l, "p(x)")
    return P(f"$p(x) = ax^3 + bx^2 + cx + d$ олон гишүүнтийн хувьд $p(0) = {d}$, ${K(1)} = {i1}$. ${K(r)}$ интегралыг олоорой.", f"For the polynomial $p(x) = ax^3 + bx^2 + cx + d$ it is known that $p(0) = {d}$ and ${K(1)} = {i1}$. Find ${K(r)}$.",
             n(v), [(n(i1 * r), "proportional", (f"Завсар ${r}$ дахин уртсахад интеграл ${r}$ дахин ихэснэ гэж үзжээ. Энэ нь ерөнхийдөө үнэн биш.", f"The integral was multiplied by ${r}$ because the interval is ${r}$ times as long. That is not true in general.")),
                    (n(v - 2 * d * r), "constant", ("$d$ гишүүний интегралыг орхижээ.", "The integral of the term $d$ was left out.")),
                    (n(v / 2), "half", ("Зөвхөн $x \\ge 0$ талыг тооцжээ.", "Only the side $x \\ge 0$ was counted."))],
             (f"$ax^3$ ба $cx$ сондгой тул хорогдоно. $d = {d}$, $\\frac{{2b}}{{3}} + 2d = {i1}$, эндээс $b = {rat(b)}$. ${K(r)} = {IN(-r, r, f'({rat(b)}x^2 {sg(d)})')} = {rat(v)}$.", f"$ax^3$ and $cx$ are odd, so they cancel. $d = {d}$ and $\\frac{{2b}}{{3}} + 2d = {i1}$, so $b = {rat(b)}$. ${K(r)} = {IN(-r, r, f'({rat(b)}x^2 {sg(d)})')} = {rat(v)}$."),
             ("Дөрвөн гишүүнээс хоёр нь л интегралд нөлөөлнө. Тэдгээрийг олоорой.", "Only two of the four terms affect the integral. Find them."),
             [f"Eq(integrate(a*x**3 + ({S(b)})*x**2 + c*x + ({d}), (x, -1, 1)), {i1})", f"Eq(integrate(a*x**3 + ({S(b)})*x**2 + c*x + ({d}), (x, -{r}, {r})), {S(v)})"])


@D.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    st, cl, ans, why = [
        (("тасралтгүй тэгш функц", "a continuous even function"), ("$F$ сондгой функц", "$F$ is an odd function"), SOM,
         ("$f(x) = 3x^2$ бол $F(x) = x^3$ сондгой, харин $F(x) = x^3 + 1$ сондгой биш. $F(0) = 0$ байх үед л сондгой болно.", "For $f(x) = 3x^2$, $F(x) = x^3$ is odd, but $F(x) = x^3 + 1$ is not. It is odd only when $F(0) = 0$.")),
        (("тасралтгүй сондгой функц", "a continuous odd function"), ("$F$ тэгш функц", "$F$ is an even function"), ALW,
         ("$f$ сондгой тул $\\int_{-x}^{x} f(t)\\,dt = 0$, өөрөөр хэлбэл $F(x) = F(-x)$. $C$ нэмэхэд тэгш чанар хэвээр үлдэнэ.", "As $f$ is odd, $\\int_{-x}^{x} f(t)\\,dt = 0$, that is, $F(x) = F(-x)$. Adding $C$ keeps the function even.")),
        (("$x$-ийн бүх бодит утгад тодорхойлогдсон, утга нь үргэлж эерэг функц", "a function defined for every real $x$ whose values are all positive"), ("$F$ функц локал максимумтай", "$F$ has a local maximum"), NEV,
         ("$F'(x) = f(x) > 0$ тул $F$ үргэлж өснө. Ийм функцэд локал максимум байхгүй.", "$F'(x) = f(x) > 0$, so $F$ is always increasing. Such a function has no local maximum."))][i]
    return P(f"$f$ бол {st[0]}, $F$ нь $f$-ийн эх функц. «{cl[0]}» гэсэн дүгнэлт хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгсийн нэгээр хариулаарай.", f"$f$ is {st[1]} and $F$ is an antiderivative of $f$. How often is this true: “{cl[1]}”? Answer with one of the words “always”, “sometimes”, “never”.",
             ans, [(w, "example") for w in (ALW, SOM, NEV) if w != ans] + [UND], why,
             ("Нэг энгийн $f$ авч, $C$-ийн хэд хэдэн утгад $F$-ийг бичээд үзээрэй.", "Take a simple $f$ and write $F$ for several values of $C$."), None)


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Талбайн функц ба үндсэн теорем", "The area function and the fundamental theorem"),
          ("$g(x) = \\int_a^x f(t)\\,dt$ бол $g$-ийн утга нь талбай, $g$-ийн налалт нь $f(x)$.", "If $g(x) = \\int_a^x f(t)\\,dt$, the value of $g$ is an area and the slope of $g$ is $f(x)$."),
          ("Талбайн функцийн утга, уламжлал, шүргэгч, тэгийг $f$-ийн график ба хүснэгтээс олох.", "Find values, derivatives, tangents and zeros of an area function from a graph or a table of $f$."),
          ("$F' = f$ бол $\\int_a^b f(x)\\,dx = F(b) - F(a)$. Мөн $\\left(\\int_a^x f(t)\\,dt\\right)' = f(x)$.", "If $F' = f$, then $\\int_a^b f(x)\\,dx = F(b) - F(a)$. Also $\\left(\\int_a^x f(t)\\,dt\\right)' = f(x)$."))

G_x = lambda u="x": IN(0, u, "f(t)", "t")


@E_.kind("figure", 1, [((0, 5, 3, 10), 1, 3, 3, -1), ((0, -2, 4, 1), 2, 3, 1, 5), ((0, 7, 6, 2), 1, 2, -2, 3)])
def _(G, i, j, p, q):
    xs = (0, 2, 4, 6)
    a, b, d = xs[i], xs[j], G[j] - G[i]
    r = p * d + q * (b - a)
    e = f"({'' if p == 1 else p}f(x) {sg(q)})"
    tb = table(["$x$", *map(n, xs)], [["$g(x)$", *map(n, G)]])
    dd = f"{IN(a, b, 'f(x)')} = g({b}) - g({a}) = {G[j]} - {br(G[i])} = {d}"
    cal = f"{'' if p == 1 else f'{p} {chr(92)}cdot '}{br(d) if p != 1 else d} {'-' if q < 0 else '+'} {abs(q)} \\cdot ({b} - {a}) = {r}"
    return P(f"$g(x) = {G_x()}$ функцийн зарим утгыг хүснэгтээр өгөв. ${IN(a, b, e)}$ интегралыг олоорой.{tb}", f"The table gives some values of $g(x) = {G_x()}$. Find ${IN(a, b, e)}$.{tb}",
             n(r), [(n(p * d + q), "constant", (f"${q}$ тоог интегралчлаагүй байна. Түүнийг завсрын уртаар үржүүлнэ.", f"The constant ${q}$ was not integrated. It is multiplied by the length of the interval.")),
                    (n(p * G[j] + q * (b - a)), "top-only"),
                    (n(p * (G[i] + G[j]) + q * (b - a)), "plus", ("Хүснэгтийн хоёр утгыг нэмжээ. Хасах хэрэгтэй.", "The two values from the table were added. They should be subtracted.")),
                    (n(p * d), "constant", ("Тогтмол гишүүнийг орхижээ.", "The constant term was left out."))],
             (f"${dd}$. Иймд ${cal}$.", f"${dd}$. So the answer is ${cal}$."),
             ("$f$-ийн интегралыг $g$-ийн хоёр утгаар илэрхийлээрэй.", "Write the integral of $f$ with two values of $g$."), [f"Eq({p}*(({G[j]})-({G[i]})) + ({q})*({b}-{a}), {r})"])


@E_.kind("figure", 2, [([(0, 2), (2, 2), (6, 6)], 4), ([(0, 4), (8, -4)], 6), ([(0, -1), (2, 1), (8, 1)], 5)])
def _(p, a):
    m, v = at_line(p, a), area(p, 0, a)
    w = lambda s, t: f"$y = {lin(s, t)}$"
    r = v - m * a
    g = f"g'({a}) = f({a}) = {rat(m)}"
    gv = f"g({a}) = {G_x(a)} = {rat(v)}"
    eq = f"y = {'' if m == 1 else rat(m)}(x - {a}) + {rat(v)}"
    return P(f"Зурагт $y = f(x)$ функцийн график байна. $g(x) = {G_x()}$ функцийн графикт $x = {a}$ абсцисстай цэгт татсан шүргэгчийн тэгшитгэлийг $y = kx + b$ хэлбэрээр бичээрэй.", f"The figure shows the graph of $y = f(x)$. Write the equation of the tangent to the graph of $g(x) = {G_x()}$ at the point where $x = {a}$. Use the form $y = kx + b$.",
             w(m, r), [(w(m, m - m * a), "height", (f"Шүргэлтийн цэгийн $y$ координатыг $f({a})$ гэж авчээ. Энэ нь $g({a})$ буюу талбай байх ёстой.", f"The $y$-coordinate of the point was taken to be $f({a})$. It should be $g({a})$, an area.")),
                       (w(m, v), "intercept", (f"$g({a}) = {rat(v)}$ нь $x = {a}$ үеийн утга. $b$ биш.", f"$g({a}) = {rat(v)}$ is the value at $x = {a}$, not $b$.")),
                       (w(v, m - v * a), "swapped", ("Талбай ба өндрийг сольжээ. Налалт нь $f$-ийн утга.", "The area and the height were swapped. The slope is the value of $f$."))],
             (f"Налалт ${g}$. Цэгийн $y$ координат ${gv}$. ${eq}$, эндээс {w(m, r)}.", f"The slope is ${g}$. The $y$-coordinate of the point is ${gv}$. ${eq}$, so {w(m, r)}."),
             ("Налалтыг графикийн өндрөөс, цэгийг талбайгаас олоорой.", "Get the slope from the height of the graph and the point from the area."),
             [f"Eq({chk_line(p, 0, a)}, {S(v)})", f"Eq({S(m)}*{a} + ({S(r)}), {S(v)})"], fig=plane(x=(0, 8), y=(-1, 7) if p[1][1] == 2 else (-5, 5), paths=path(p), points=dots(p)))


@E_.kind("figure", 2, [("x^2", 2, 4, 4, (1, 2, 4), (5, 3, 6)), ("x^3", 2, 8, 12, (2, 8, 12), (5, -1, 4)), ("5x - 1", 1, 4, 5, (1, 4, 5), (2, 3, 7))])
def _(u, a, ua, du, xs, v):
    f = dict(zip(xs, v))
    r = f[ua] * du
    us = u.replace("^", "**").replace("5x", "5*x")
    tb = table(["$x$", *map(n, xs)], [["$f(x)$", *map(n, v)]])
    c1 = f"g'(x) = f({u}) \\cdot ({u})'"
    c2 = f"g'({a}) = f({ua}) \\cdot {du} = {f[ua]} \\cdot {du} = {r}"
    return P(f"$f$ тасралтгүй функц, $g(x) = {G_x(u)}$. Хүснэгт ашиглан $g'({a})$ утгыг олоорой.{tb}", f"$f$ is a continuous function and $g(x) = {G_x(u)}$. Use the table to find $g'({a})$.{tb}",
             n(r), [(n(f[a]), "limit-ignored", (f"Энэ нь $f({a})$. Дээд хязгаарт $x$ биш, ${u}$ байна.", f"That is $f({a})$. The upper limit is ${u}$, not $x$.")), (n(f[ua]), "no-inner", (f"Энэ нь $f({ua})$. Дээд хязгаарын уламжлалаар үржүүлээгүй байна.", f"That is $f({ua})$. It was not multiplied by the derivative of the upper limit.")),
                    (n(f[a] * du), "outer-point", (f"$f$-ийн утгыг $x = {a}$ үед авчээ. Дээд хязгаар ${ua}$ болсон.", f"The value of $f$ was taken at $x = {a}$. The upper limit has become ${ua}$."))],
             (f"$F$ нь $f$-ийн эх функц бол $g(x) = F({u}) - F(0)$. Давхар функцийн дүрмээр ${c1}$, ${c2}$.", f"If $F$ is an antiderivative of $f$, then $g(x) = F({u}) - F(0)$. By the chain rule ${c1}$, so ${c2}$."),
             ("$g$-г $F$ эх функцээр бичээд давхар функцийн дүрэм хэрэглээрэй.", "Write $g$ with an antiderivative $F$ and use the chain rule."),
             [f"Eq(diff({us}, x).subs(x, {a}) * ({f[ua]}), {r})", f"Eq(({us}).subs(x, {a}), {ua})"])


@E_.kind("multi-step", 3, [(0, 3, 5, 4), (1, 2, -3, 7), (0, 4, 6, -1)])
def _(a, c, I, v):
    r = I + c * v
    u0, u1 = sp.symbols("u0 u1")  # a straight line f with f(c) = v and the given integral
    s = sp.solve([u0 + u1 * c - v, sp.integrate(u0 + u1 * x, (x, a, c)) - I], [u0, u1])
    f = f"({S(s[u0])}+({S(s[u1])})*x)"
    g = lambda z: z * mpmath.quad(lambda t: s[u0] + s[u1] * t, [a, z])
    assert abs(mpmath.diff(g, c) - r) < 1e-6
    A = IN(a, "x", "f(t)", "t")
    return P(f"$f$ тасралтгүй функц, $g(x) = {IN(a, 'x', 'x f(t)', 't')}$. $f({c}) = {v}$, ${IN(a, c, 'f(t)', 't')} = {I}$ бол $g'({c})$ утгыг олоорой.", f"The function $f$ is continuous and $g(x) = {IN(a, 'x', 'x f(t)', 't')}$. Given $f({c}) = {v}$ and ${IN(a, c, 'f(t)', 't')} = {I}$, find $g'({c})$.",
             n(r), [(n(c * v), "x-as-t", ("$t$-ийн оронд $x$ тавиад зогсжээ. Интеграл доорх $x$ үржигдэхүүн ч мөн өөрчлөгдөнө.", "Only $t$ was replaced by $x$. The factor $x$ under the integral changes too.")),
                    (n(v), "no-factor", ("Интеграл доорх $x$ үржигдэхүүнийг орхижээ.", "The factor $x$ under the integral was left out.")),
                    (n(I + v), "product", (f"Үржвэрийн уламжлалын хоёр дахь нэмэгдэхүүнд $x = {c}$ үржигдэхүүн дутуу байна.", f"The second term of the product rule needs the factor $x = {c}$.")),
                    (n(c * I), "value", (f"Энэ нь $g({c})$. Уламжлалыг асуусан.", f"That is $g({c})$. The derivative is asked for."))],
             (f"$t$-ээр интегралчлахад $x$ тогтмол тул $g(x) = x{A}$. Үржвэрийн уламжлал: $g'(x) = {A} + x f(x)$. Иймд $g'({c}) = {I} + {c} \\cdot {br(v)} = {r}$.", f"We integrate with respect to $t$, so $x$ is a constant there and $g(x) = x{A}$. By the product rule $g'(x) = {A} + x f(x)$. So $g'({c}) = {I} + {c} \\cdot {br(v)} = {r}$."),
             ("$t$-ээр интегралчлахад $x$ тогтмол тоо. Түүнийг интегралын өмнө гаргаарай.", "While we integrate with respect to $t$, $x$ is a constant. Take it out in front of the integral."),
             [f"Eq(diff(x*(integrate({f}, x) - integrate({f}, x).subs(x, {a})), x).subs(x, {c}), {r})", f"Eq({f}.subs(x, {c}), {v})", f"Eq(integrate({f}, (x, {a}, {c})), {I})"])


@E_.kind("figure", 3, [([(0, 4), (3, -2), (4, 0), (5, 2), (6, 0), (8, -4)],), ([(0, -2), (2, 2), (4, -2), (5, 0), (6, 1), (8, -1)],), ([(0, 1), (2, -1), (3, -1), (5, 1), (7, 1), (8, 0)],)])
def _(p):
    zs, fz = set(), set()  # zeros of the area function and of f on 0 < x <= 8, exactly
    for (a, u), (b, v) in zip(p, p[1:]):
        s = Q(v - u, b - a)
        zs |= {z for z in sp.solve(area(p, 0, a) + u * (x - a) + s * (x - a) ** 2 / 2, x) if z.is_real and a <= z <= b and z > 0}
        fz |= {z for z in sp.solve(u + s * (x - a), x) if a <= z <= b and z > 0}
    zs, fz = sorted(zs), sorted(fz)
    G, near, N = 0.0, 0, 1600
    prev = None
    for i in range(N):  # the same count by adding thin strips
        G += float(at_line(p, Q(2 * i + 1, 2 * N) * 8)) * 8 / N
        now = 0 if abs(G) < 1e-4 else 1 if G > 0 else -1
        near += now == 0 and prev != 0 or (prev is not None and now * prev < 0)
        prev = now
    r = len(zs)
    assert near == r, (near, zs)
    marks = sorted({*fz, Q(8)})
    vals = ", ".join(f"$g({rat(c)}) = {rat(area(p, 0, c))}$" for c in marks)
    zl = ", ".join("$x = " + sp.latex(z) + "$" for z in zs)
    return P(f"Зурагт $y = f(x)$ функцийн график байна. $0 < x \\le 8$ үед ${G_x()} = 0$ тэгшитгэл хэдэн шийдтэй вэ?", f"The figure shows the graph of $y = f(x)$. How many solutions does the equation ${G_x()} = 0$ have for $0 < x \\le 8$?",
             n(r), [(n(len(fz)), "zeros-of-f", ("Энэ нь $f(x) = 0$ тэгшитгэлийн шийдийн тоо. Харин интеграл нь талбай.", "That is the number of solutions of $f(x) = 0$. But the integral is an area.")), (n(0), "none", ("Дээрх ба доорх талбай тэнцэх мөчийг хайгаарай.", "Look for the moments when the areas above and below are equal.")), (n(r + 1), "count", ("$x = 0$ шийдийг бас тоолжээ. Завсарт $x > 0$ гэж байгаа.", "The solution $x = 0$ was counted too, but the interval has $x > 0$.")), (n(6), "count", ("Шийдийг хэт олон тоолжээ.", "Too many solutions were counted."))],
             (f"$g(x) = {G_x()}$ гэвэл $g(0) = 0$, {vals}. Эдгээр цэгийн хооронд $g$ зөвхөн өснө эсвэл зөвхөн буурна. $g(x) = 0$ байх нь: {zl}.", f"Let $g(x) = {G_x()}$. Then $g(0) = 0$, {vals}. Between these points $g$ only rises or only falls. $g(x) = 0$ at {zl}."),
             ("$f$ тэмдгээ солих цэг бүрт талбайн функцийн утгыг олоорой.", "Find the value of the area function at each point where $f$ changes sign."),
             [f"Eq({chk_line(p, 0, z)}, 0)" for z in zs if z.is_rational], fig=plane(x=(0, 9), y=(-5, 5), paths=path(p), points=dots(p)))


@E_.kind("multi-step", 3, [(1, 12, "2p + q", [("p + 2q", "power", ("$12 = 2^2 \\cdot 3$. Анхны үржигдэхүүн бүр хэдэн удаа орж байгааг шалгаарай.", "$12 = 2^2 \\cdot 3$. Check how many times each prime factor occurs.")), ("p + q", "power", ("Энэ нь $x = 6$ хүртэлх талбай.", "That is the area up to $x = 6$.")), ("2pq", "product", ("Үржвэрийн логарифм нь логарифмуудын нийлбэр. Талбайнууд үржихгүй, нэмэгдэнэ.", "The logarithm of a product is a sum of logarithms. The areas are added, not multiplied."))], 2, 1),
                             (2, 9, "2q - p", [("2q + p", "sign", ("$1 \\le x \\le 2$ хэсгийн талбайг хасах ёстой.", "The area for $1 \\le x \\le 2$ must be subtracted.")), ("2q", "lower", ("Энэ нь $x = 1$ шулуунаас эхэлсэн талбай.", "That is the area starting from the line $x = 1$.")), ("q - p", "power", ("Энэ нь $x = 3$ хүртэлх талбай.", "That is the area up to $x = 3$."))], -1, 2),
                             (8, 9, "2q - 3p", [("2q + 3p", "sign", ("$1 \\le x \\le 8$ хэсгийн талбайг хасах ёстой.", "The area for $1 \\le x \\le 8$ must be subtracted.")), ("2q", "lower", ("Энэ нь $x = 1$ шулуунаас эхэлсэн талбай.", "That is the area starting from the line $x = 1$.")), ("3q - 2p", "power", ("$8 = 2^3$, $9 = 3^2$. Илтгэгчүүдийг сольжээ.", "$8 = 2^3$ and $9 = 3^2$. The exponents were swapped."))], -3, 2)])
def _(a, b, r, w, i, j):
    assert Q(b, a) == Q(2) ** i * Q(3) ** j
    fa = {1: "", 2: "", 8: "$8 = 2^3$, ", 9: "$9 = 3^2$", 12: "$12 = 2^2 \\cdot 3$"}
    lnb = f"\\ln {b}" + (f" - \\ln {a}" if a > 1 else "")
    I = f"{IN(a, b, F(1, 'x'))} = {lnb}"
    return P(f"$y = \\frac{{1}}{{x}}$ муруй ба $x$ тэнхлэгийн хоорондох талбай $x = 1$ ба $x = 2$ шулууны хооронд $p$, $x = 1$ ба $x = 3$ шулууны хооронд $q$. $x = {a}$ ба $x = {b}$ шулууны хоорондох талбайг $p$, $q$-ээр илэрхийлээрэй.", f"The area between the curve $y = \\frac{{1}}{{x}}$ and the $x$-axis is $p$ between the lines $x = 1$ and $x = 2$, and $q$ between the lines $x = 1$ and $x = 3$. Express the area between the lines $x = {a}$ and $x = {b}$ in terms of $p$ and $q$.",
             f"${r}$", [(f"${t}$", *u) for t, *u in w], (f"$p = \\ln 2$, $q = \\ln 3$. ${I}$. {fa[a]}{fa[b]} тул талбай ${r}$.", f"$p = \\ln 2$ and $q = \\ln 3$. ${I}$. As {fa[a]}{fa[b]}, the area is ${r}$."),
             ("$p$ ба $q$ ямар логарифм вэ?", "What logarithms are $p$ and $q$?"),
             [f"Eq(simplify(expand_log(log({b}) - log({a}) - ({i}*log(2) + {j}*log(3)), force=True)), 0)"])


# ---------------------------------------------------------------- F
Sb = Part("F", 2, ("Орлуулгын арга", "Substitution"),
          ("$u$-гээр орлуулахад $du$ ба хязгаарууд хамт солигдоно.", "When $u$ is substituted, $du$ and the limits change with it."),
          ("Орлуулгыг таньж, хязгаарыг сольж, томьёогүй функцийн интегралд ч хэрэглэх.", "Recognise a substitution, change the limits, and use it even when the function has no formula."),
          ("$u = g(x)$ бол $\\int_a^b f(g(x))g'(x)\\,dx = \\int_{g(a)}^{g(b)} f(u)\\,du$.", "If $u = g(x)$, then $\\int_a^b f(g(x))g'(x)\\,dx = \\int_{g(a)}^{g(b)} f(u)\\,du$."))


@Sb.kind("stripped-drill", 1, [("\\cos(x^3)", "\\sin(x^3)", "cos(x**3)", "sin(x**3)", "3*x**2", ["x^2", "\\frac{1}{3x^2}", "3x"], ""),
                               ("e^{\\sqrt{x}}", "4e^{\\sqrt{x}}", "exp(sqrt(x))", "4*exp(sqrt(x))", "2/sqrt(x)", ["\\frac{1}{2\\sqrt{x}}", "2\\sqrt{x}", "4"], "$x > 0$. "),
                               ("(x^2 + 1)^5", "(x^2 + 1)^6", "(x**2+1)**5", "(x**2+1)**6", "12*x", ["2x", "6", "6x"], "")])
def _(f, G, fs, gs, r, w, pre):
    key = {"3*x**2": "3x^2", "2/sqrt(x)": "\\frac{2}{\\sqrt{x}}", "12*x": "12x"}[r]
    fb = {"x^2": ("copied", "$3$ коэффициентийг орхижээ. $x^3$ функцийн уламжлал $3x^2$.", "The factor $3$ is missing. The derivative of $x^3$ is $3x^2$."),
          "\\frac{1}{3x^2}": ("reversed-factor", "Дотоод функцийн уламжлалаар үржүүлэх ёстой, хуваах биш.", "Multiply by the derivative of the inner function, do not divide."),
          "3x": ("power", "$x^3$ функцийн уламжлал $3x^2$ байна.", "The derivative of $x^3$ is $3x^2$."),
          "\\frac{1}{2\\sqrt{x}}": ("factor", "Баруун талын $4$ коэффициентийг орхижээ.", "The factor $4$ on the right was left out."),
          "2\\sqrt{x}": ("power", "$\\sqrt{x}$ функцийн уламжлал $\\frac{1}{2\\sqrt{x}}$ байна.", "The derivative of $\\sqrt{x}$ is $\\frac{1}{2\\sqrt{x}}$."),
          "4": ("no-inner", "Дотоод функцийн уламжлал орхигджээ.", "The derivative of the inner function was left out."),
          "2x": ("factor", "Зэргийн $6$ коэффициентийг орхижээ.", "The factor $6$ from the power was left out."),
          "6": ("no-inner", "Дотоод функцийн уламжлал орхигджээ.", "The derivative of the inner function was left out."),
          "6x": ("half", "$x^2 + 1$ функцийн уламжлал $2x$, $x$ биш.", "The derivative of $x^2 + 1$ is $2x$, not $x$.")}
    work = {"3x^2": "3x^2 \\cos(x^3)", "\\frac{2}{\\sqrt{x}}": "4e^{\\sqrt{x}} \\cdot \\frac{1}{2\\sqrt{x}} = \\frac{2}{\\sqrt{x}} \\cdot e^{\\sqrt{x}}", "12x": "6(x^2 + 1)^5 \\cdot 2x = 12x(x^2 + 1)^5"}[key]
    return P(f"{pre}$\\int g(x) \\cdot {f}\\,dx = {G} + C$ бол $g(x)$ функцийг олоорой.", f"{pre}Given $\\int g(x) \\cdot {f}\\,dx = {G} + C$, find $g(x)$.",
             f"${key}$", [(f"${t}$", fb[t][0], fb[t][1:]) for t in w],
             (f"Баруун талыг дифференциалчилбал интеграл доорх функц гарна: $\\left({G}\\right)' = {work}$. Иймд $g(x) = {key}$.", f"Differentiating the right side gives the integrand: $\\left({G}\\right)' = {work}$. So $g(x) = {key}$."),
             ("Интегралчлах хэрэггүй. Баруун талыг дифференциалчлаарай.", "There is nothing to integrate. Differentiate the right side."),
             [f"Eq(simplify((diff({gs}, x) - ({r})*{fs}).subs(x, 2)), 0)", f"Eq(simplify((diff({gs}, x) - ({r})*{fs}).subs(x, 3)), 0)"])


@Sb.kind("figure", 2, [(0, (0, 1, 2), (1, 5, 4), (2, 3, -4)), (1, (1, 2, 3), (2, 7, 10), (4, 6, 1)), (2, (0, 1, 2), (0, 2, 3), (3, 1, 2))])
def _(i, xs, v, d):
    a, b, p, q = xs[0], xs[-1], v[0], v[-1]
    e, inn, chk = [("f'(x) \\cdot (f(x))^2", "u^2", "x**2"), ("\\frac{f'(x)}{f(x)}", "\\frac{1}{u}", "1/x"), ("f'(x) \\cdot e^{f(x)}", "e^u", "exp(x)")][i]
    old = ("$x$-ийн хязгаарыг $u$-д хэрэглэжээ. Хязгаарыг $f$-ийн утгаар солино.", "The limits for $x$ were used for $u$. The limits change to values of $f$.")
    r, o, last = [("21", [("63", "no-divide", ("$u^2$ функцийн эх функц $\\frac{u^3}{3}$. $3$-т хуваагаагүй байна.", "An antiderivative of $u^2$ is $\\frac{u^3}{3}$. The division by $3$ is missing.")), ("\\frac{8}{3}", "old-limits", old), ("15", "power", ("$f^2$-ийн утгуудын ялгаврыг авчээ. $f^3$ хэрэгтэй.", "That is the difference of the values of $f^2$. The cube is needed."))], "\\frac{4^3 - 1^3}{3} = 21"),
                  ("\\ln 5", [("\\ln 8", "log", ("$\\ln 10 - \\ln 2$ нь ялгаврын биш, ногдворын логарифм.", "$\\ln 10 - \\ln 2$ is the logarithm of the quotient, not of the difference.")), ("\\ln 3", "old-limits", old), ("8", "no-log", ("Энэ нь $f(3) - f(1)$. $\\frac{1}{u}$ функцийн эх функц $\\ln u$.", "That is $f(3) - f(1)$. An antiderivative of $\\frac{1}{u}$ is $\\ln u$."))], "\\ln 10 - \\ln 2 = \\ln 5"),
                  ("e^3 - 1", [("e^3", "top-only", None), ("e^2 - 1", "old-limits", old), ("3", "no-exp", ("Энэ нь $f(2) - f(0)$. $e^u$ хүчин зүйлийг орхижээ.", "That is $f(2) - f(0)$. The factor $e^u$ was left out."))], "e^3 - e^0 = e^3 - 1")][i]
    tb = table(["$x$", *map(n, xs)], [["$f(x)$", *map(n, v)], ["$f'(x)$", *map(n, d)]])
    pos = (f" ${a} \\le x \\le {b}$ үед $f(x) > 0$.", f" For ${a} \\le x \\le {b}$, $f(x) > 0$.") if i == 1 else ("", "")
    return P(f"$f'$ тасралтгүй функц.{pos[0]} Хүснэгт ашиглан ${IN(a, b, e)}$ интегралыг олоорой.{tb}", f"The function $f'$ is continuous.{pos[1]} Use the table to find ${IN(a, b, e)}$.{tb}",
             f"${r}$", [(f"${t}$", g, *([m] if m else [])) for t, g, m in o],
             (f"$u = f(x)$, $du = f'(x)\\,dx$. $x = {a}$ үед $u = {p}$, $x = {b}$ үед $u = {q}$. ${IN(p, q, inn, 'u')} = {last}$.", f"Let $u = f(x)$, $du = f'(x)\\,dx$. At $x = {a}$, $u = {p}$ and at $x = {b}$, $u = {q}$. ${IN(p, q, inn, 'u')} = {last}$."),
             ("$u = f(x)$ гэж орлуулаад шинэ хязгаарыг хүснэгтээс уншаарай.", "Substitute $u = f(x)$ and read the new limits from the table."),
             [f"Eq(simplify(integrate({chk}, (x, {p}, {q})) - ({['21', 'log(5)', 'exp(3) - 1'][i]})), 0)"])


@Sb.kind("figure", 2, [(Q(2), 14, 6, 0), (Q(1, 2), 8, 3, 0), (Q(3), 18, 6, 1)])
def _(k, A_, b, cub):
    f = (lambda t: 12 * A_ / b ** 4 * t * t * (b - t)) if cub else (lambda t: 6 * A_ / b ** 3 * t * (b - t))
    g = lambda t: f(float(k) * t) if 0 <= float(k) * t <= b + 1e-9 else None
    e = b / k
    num(f, 0, b, A_)
    num(g, 0, e, A_ / k)
    ks = lin(k, 0) if k > 1 else "\\frac{x}{2}"
    r = A_ / k
    d = "\\frac{1}{%s}" % k if k > 1 else "2"
    X, Y = (0, 7), (0, 7)
    how = ("нарийсна", "narrower") if k > 1 else ("өргөснө", "wider")
    m = k if k > 1 else 1 / k
    return P(f"Зурагт $y = f(x)$ (улбар шар) ба $y = f({ks})$ (цэнхэр) функцийн графикийг зуржээ. Будсан мужийн талбай ${A_}$ бол ${IN(0, rat(e), f'f({ks})')}$ интегралыг олоорой.", f"The figure shows the graphs of $y = f(x)$ (orange) and $y = f({ks})$ (blue). The area of the shaded region is ${A_}$. Find ${IN(0, rat(e), f'f({ks})')}$.",
             n(r), [(n(A_), "same", ("Хоёр муж ижил өндөртэй боловч өргөн нь өөр.", "The two regions have the same height but different widths.")), (n(A_ * k), "wrong-way", ("Эсрэг үйлдэл хийжээ. Хоёр мужийн аль нь том болохыг зургаас хараарай.", "The opposite operation was done. See from the figure which region is larger.")), (n(A_ / k / k), "twice", ("Зөвхөн өргөн нь өөрчлөгдсөн. Өндөр хэвээр.", "Only the width has changed. The height is the same."))],
             (f"$u = {ks}$ гэвэл $dx = {d}\\,du$, хязгаар нь $0$ ба ${b}$ болно. ${IN(0, rat(e), f'f({ks})')} = {d} {chr(92)}cdot {A_} = {rat(r)}$. Зурагт муж хэвтээ чиглэлд ${m}$ дахин {how[0]}.", f"With $u = {ks}$, $dx = {d}\\,du$ and the limits become $0$ and ${b}$. ${IN(0, rat(e), f'f({ks})')} = {d} {chr(92)}cdot {A_} = {rat(r)}$. In the figure the region becomes ${m}$ times {how[1]}."),
             (f"$u = {ks}$ гэж орлуулаарай. Эсвэл хоёр мужийн өргөнийг жишээрэй.", f"Substitute $u = {ks}$, or compare the widths of the two regions."),
             [f"Eq({A_}/({S(k)}), {S(r)})"], fig=plane(x=X, y=Y, **two(curve(lambda t: f(t) if t <= b else None, (0, b), Y), curve(g, (0, float(e)), Y)), regions=[between(f, lambda t: 0, 0, b)]))


@Sb.kind("reverse", 2, [(1, "(2x - 6)e^{x^2 - 6x}", [1, -6, 0], "e^u", "(2*x-6)*exp(x**2-6*x)"), (-2, "(2x - 2)\\sqrt{x^2 - 2x + 10}", [1, -2, 10], "\\sqrt{u}", "(2*x-2)*sqrt(x**2-2*x+10)"), (2, "\\frac{2x - 7}{x^2 - 7x + 15}", [1, -7, 15], "\\frac{1}{u}", "(2*x-7)/(x**2-7*x+15)")])
def _(a, e, u, h, es):
    s = -u[1]
    b = s - a
    uu, ua = pol(u), int(pe(u).subs(x, a))
    assert pe(u).subs(x, b) == ua and b != a
    num(sp.lambdify(x, sp.sympify(es), "mpmath"), a, b, 0, 1e-8)
    return P(f"$b \\ne {a}$ ба ${IN(a, 'b', e)} = 0$ бол $b$ тоог олоорой.", f"Given $b \\ne {a}$ and ${IN(a, 'b', e)} = 0$, find $b$.",
             n(b), [(n(Q(s, 2)), "zero-of-f", ("Энэ цэгт интеграл доорх функц тэг болно. Харин интеграл тэг биш.", "At this point the integrand is zero, but the integral is not.")), (n(s), "sum", (f"Энэ нь хоёр хязгаарын нийлбэр ${s}$. Доод хязгаар ${br(a)}$ хасагдаагүй байна.", f"That is the sum of the two limits, ${s}$. The number ${br(a)}$ was not subtracted.")), (n(s + a), "sign", ("Хоёр хязгаарын нийлбэрээс доод хязгаарыг хасахдаа тэмдэг алджээ.", "A sign was lost when taking the lower limit from the sum of the limits."))],
             (f"$u = {uu}$ гэвэл $du = ({pol([2, u[1]])})\\,dx$. Интеграл доорх ${h}$ эерэг тул интеграл зөвхөн $u$-ийн хоёр хязгаар тэнцүү үед тэг болно. $x = {a}$ үед $u = {ua}$. ${uu} = {ua}$ тэгшитгэлийн нөгөө язгуур $b = {b}$.", f"Let $u = {uu}$, $du = ({pol([2, u[1]])})\\,dx$. As ${h}$ is positive, the integral is zero only when the two limits for $u$ are equal. At $x = {a}$, $u = {ua}$. The other root of ${uu} = {ua}$ is $b = {b}$."),
             ("Орлуулаад $u$-ийн хоёр хязгаар хэзээ тэнцэхийг бодоорой.", "Substitute, and ask when the two limits for $u$ are equal."),
             [f"Eq(({pe(u)}).subs(x, {b}), ({pe(u)}).subs(x, {a}))", f"Ne({b}, {a})"])


@Sb.kind("multi-step", 3, [("t", "0", "\\frac{\\pi}{3}", "0", "pi/3", "\\ln 2", "log(2)", ["\\frac{1}{2}\\ln 2", "-\\ln 2", "\\ln 3"], "\\ln 1 - \\ln\\frac{1}{2}"),
                           ("c", "\\frac{\\pi}{6}", "\\frac{\\pi}{3}", "pi/6", "pi/3", "\\frac{1}{2}\\ln 3", "log(3)/2", ["\\ln 3", "-\\frac{1}{2}\\ln 3", "\\frac{1}{2}\\ln 2"], "\\ln\\frac{\\sqrt{3}}{2} - \\ln\\frac{1}{2}"),
                           ("t", "\\frac{\\pi}{4}", "\\frac{\\pi}{3}", "pi/4", "pi/3", "\\frac{1}{2}\\ln 2", "log(2)/2", ["\\ln 2", "-\\frac{1}{2}\\ln 2", "\\frac{1}{2}\\ln 3"], "\\ln\\frac{\\sqrt{2}}{2} - \\ln\\frac{1}{2}")])
def _(w, a, b, as_, bs, r, rs, o, last):
    m, e = (("\\text{tg}\\,x", "\\text{tan}\\,x"), "tan(x)") if w == "t" else (("\\text{ctg}\\,x", "\\text{cot}\\,x"), "cot(x)")
    num(getattr(mpmath, e[:3]), sp.sympify(as_).evalf(), sp.sympify(bs).evalf(), sp.sympify(rs).evalf())
    fr, u, du, an = (("\\frac{\\sin x}{\\cos x}", "\\cos x", "-\\sin x\\,dx", "-\\ln|\\cos x|") if w == "t" else ("\\frac{\\cos x}{\\sin x}", "\\sin x", "\\cos x\\,dx", "\\ln|\\sin x|"))
    val = ("Синус, косинусын утгыг эсвэл логарифмын чанарыг дахин шалгаарай.", "Check the values of sine and cosine, or the rule for logarithms, again.")
    return P(f"${IN(a, b, m[0])}$ интегралын яг утгыг $k\\ln m$ хэлбэрээр бичээрэй. Энд $m$ анхны тоо.", f"Write the exact value of ${IN(a, b, m[1])}$ in the form $k\\ln m$, where $m$ is a prime number.",
             f"${r}$", [(f"${o[0]}$", "values", val), (f"${o[1]}$", "sign", ("Энэ завсарт функц эерэг тул интеграл сөрөг байж болохгүй.", "The function is positive on this interval, so the integral cannot be negative.")), (f"${o[2]}$", "values", val)],
             (f"${m[0]} = {fr}$. $u = {u}$, $du = {du}$ гэвэл эх функц нь ${an}$. Утга нь ${last} = {r}$.", f"${m[1]} = {fr}$. With $u = {u}$, $du = {du}$, an antiderivative is ${an}$. The value is ${last} = {r}$."),
             ("Функцийг синус ба косинусын ногдвор болгож бичээрэй.", "Write the function as a quotient of sine and cosine."),
             [f"Eq(simplify(expand_log(integrate({e}, (x, {as_}, {bs})) - {rs}, force=True)), 0)"])


@Sb.kind("reverse", 3, [(1, "\\frac{(\\ln x)^2}{x}", "9", 3, "u^2", "\\frac{(\\ln k)^3}{3}", ["e^{27}", "3", "e^9"], "log(x)**2/x", "9"), (1, "\\frac{\\ln x}{x}", "8", 4, "u", "\\frac{(\\ln k)^2}{2}", ["e^{16}", "4", "e^8"], "log(x)/x", "8"), ("e", "\\frac{1}{x\\ln x}", "\\ln 5", 5, "\\frac{1}{u}", "\\ln(\\ln k)", ["e^6", "5", "5e"], "1/(x*log(x))", "log(5)")])
def _(a, e, v, r, inn, res, o, es, vs):
    g = sp.lambdify(x, sp.sympify(es), "mpmath")
    lo = math.e if a == "e" else 1
    num(lambda t: g(mpmath.exp(t)) * mpmath.exp(t), math.log(lo), r, float(sp.sympify(vs)))
    fb = {0: ("root", "Сүүлийн алхмыг дахин шалгаарай: $\\ln k$-г олоод дараа нь $k$ руу шилжинэ.", "Check the last step again: find $\\ln k$ first, then $k$."), 1: ("no-exp", f"Энэ нь $\\ln k$-ийн утга. $k$ биш.", "That is the value of $\\ln k$, not of $k$."), 2: ("guess", "Энэ $k$-д интеграл өгсөн утгатай тэнцэхгүй. Тооцоогоо шалгаарай.", "For this $k$ the integral is not equal to the given value. Check the working.")}
    u0 = 1 if a == "e" else 0
    return P(f"$k > {a}$ ба ${IN(a, 'k', e)} = {v}$ бол $k$ тоог олоорой.", f"Given $k > {a}$ and ${IN(a, 'k', e)} = {v}$, find $k$.",
             f"$e^{r}$", [(f"${t}$", *[fb[i][0], fb[i][1:]]) for i, t in enumerate(o)],
             (f"$u = \\ln x$, $du = \\frac{{1}}{{x}}\\,dx$ гэвэл ${IN(u0, chr(92) + 'ln k', inn, 'u')} = {res} = {v}$. Эндээс $\\ln k = {r}$, $k = e^{r}$.", f"With $u = \\ln x$, $du = \\frac{{1}}{{x}}\\,dx$ we get ${IN(u0, chr(92) + 'ln k', inn, 'u')} = {res} = {v}$. So $\\ln k = {r}$ and $k = e^{r}$."),
             ("$\\ln x$ функцийн уламжлал интеграл доор байна.", "The derivative of $\\ln x$ is under the integral."),
             [f"Eq(simplify(integrate({['x**2', 'x', '1/x'][r - 3]}, (x, {u0}, {r})) - {vs}), 0)"])


@Sb.kind("multi-step", 3, [
    ("6\\sin x\\cos x", "3\\sin^2 x + C", "-3\\cos^2 x + D", "D - C", "3", ["0", "-3", "6"], "3\\sin^2 x + C = 3(1 - \\cos^2 x) + C = -3\\cos^2 x + 3 + C", "D = C + 3", ["Eq(simplify(3*sin(x)**2 - (-3*cos(x)**2 + 3)), 0)", "Eq(simplify(diff(3*sin(x)**2, x) - 6*sin(x)*cos(x)), 0)"], ""),
    ("2(x + 4)", "(x + 4)^2 + C", "x^2 + 8x + D", "D - C", "16", ["0", "-16", "4"], "(x + 4)^2 + C = x^2 + 8x + 16 + C", "D = C + 16", ["Eq(expand((x+4)**2 - (x**2+8*x+16)), 0)"], ""),
    ("\\frac{1}{x}", "\\ln x + C", "\\ln(5x) + D", "C - D", "\\ln 5", ["0", "-\\ln 5", "5"], "\\ln(5x) + D = \\ln x + \\ln 5 + D", "C = \\ln 5 + D", ["Eq(simplify(expand_log(log(5*x) - log(x) - log(5), force=True)), 0)"], "$x > 0$. ")])
def _(e, f1, f2, ask, r, o, w, last, chk, pre):
    return P(f"{pre}$\\int {e}\\,dx$ интегралыг нэг сурагч ${f1}$, нөгөө нь ${f2}$ гэж олжээ. Хоёулаа зөв. Хоёр хариу нэг ижил функц байхын тулд ${ask}$ ялгавар хэд байх ёстой вэ?", f"{pre}One pupil finds $\\int {e}\\,dx$ as ${f1}$ and another as ${f2}$. Both are right. What must the difference ${ask}$ be if the two answers are the same function?",
             f"${r}$", [(f"${o[0]}$", "same-c", ("Тогтмолууд тэнцүү бол хоёр функцийн утга ижил биш болно. Нэг $x$ дээр шалгаарай.", "If the constants are equal, the two functions have different values. Test one $x$.")), (f"${o[1]}$", "sign", ("Ялгаврын дарааллыг анзаараарай.", "Watch the order of the difference.")), (f"${o[2]}$", "arith")],
             (f"${w}$. Эндээс ${last}$, иймд ${ask} = {r}$.", f"${w}$. So ${last}$, that is, ${ask} = {r}$."),
             ("Нэг хариуг нөгөөгийнх нь хэлбэрт хувиргаарай.", "Rewrite one answer in the form of the other."), chk)


# ---------------------------------------------------------------- G
Er = Part("G", 2, ("Алдааг олох", "Find the mistake"),
          ("Бодолтод нэг алдаа бий. Түүнийг олж, зөв утгыг тооцоолно.", "Each solution has one mistake. Find it and work out the right value."),
          ("Интегралын бодолтын алхам бүрийг шалгаж, буруу дүгнэлтийг засах.", "Check each step of an integral and put a wrong conclusion right."),
          ("Мөр бүрийг өмнөх мөртэй нь жишнэ. Эх функцийг дифференциалчилж шалгана.", "Compare every line with the one before it. Check an antiderivative by differentiating."))


@Er.kind("find-the-mistake", 1, [
    (IN(0, 2, "x(x^2 + 1)^3"), ["$u = x^2 + 1$, $x\\,dx = \\frac{1}{2}\\,du$", "$\\frac{1}{2}\\int_{0}^{2} u^3\\,du$", "$\\frac{1}{8}\\left(2^4 - 0^4\\right)$", "$2$"], 2, "x*(x**2+1)**3", 0, 2, "78", ("$u$-д шилжсэн ч хязгаар $x$-ийнх хэвээр үлджээ. $x = 0$ үед $u = 1$, $x = 2$ үед $u = 5$ тул хязгаар $1$ ба $5$ байх ёстой.", "The integral is in $u$, but the limits still belong to $x$. At $x = 0$, $u = 1$ and at $x = 2$, $u = 5$, so the limits should be $1$ and $5$.")),
    (IN(0, 1, "x^2(x^3 + 2)^2"), ["$u = x^3 + 2$, $x^2\\,dx = 3\\,du$", "$3\\int_{2}^{3} u^2\\,du$", "$3^3 - 2^3$", "$19$"], 1, "x**2*(x**3+2)**2", 0, 1, "19/9", ("$du = 3x^2\\,dx$ тул $x^2\\,dx = \\frac{1}{3}\\,du$ байх ёстой.", "$du = 3x^2\\,dx$, so it should be $x^2\\,dx = \\frac{1}{3}\\,du$.")),
    (IN(0, 4, "\\frac{1}{\\sqrt{2x + 1}}"), ["$u = 2x + 1$, $dx = \\frac{1}{2}\\,du$", "$\\frac{1}{2}\\int_{1}^{9} \\frac{1}{\\sqrt{u}}\\,du$", "$\\frac{1}{2}\\left(\\frac{1}{2}\\sqrt{9} - \\frac{1}{2}\\sqrt{1}\\right)$", "$\\frac{1}{2}$"], 3, "1/sqrt(2*x+1)", 0, 4, "2", ("$\\frac{1}{\\sqrt{u}}$ функцийн эх функц $2\\sqrt{u}$ байна, $\\frac{1}{2}\\sqrt{u}$ биш.", "An antiderivative of $\\frac{1}{\\sqrt{u}}$ is $2\\sqrt{u}$, not $\\frac{1}{2}\\sqrt{u}$."))])
def _(I, L, k, es, a, b, v, why):
    num(sp.lambdify(x, sp.sympify(es), "mpmath"), a, b, sp.Rational(v))
    t = lambda h: table(h, [[n(i + 1), s] for i, s in enumerate(L)])
    vv = rat(sp.Rational(v))
    return P(f"Сурагч ${I}$ интегралыг хүснэгт дэх дөрвөн мөрөөр боджээ. Алдаа анх гарсан мөрийн дугаарыг бичээрэй.{t(['Мөр', 'Бичсэн зүйл'])}", f"A pupil worked out ${I}$ in the four lines of the table. Write the number of the line where the mistake is first made.{t(['Line', 'What was written'])}",
             n(k), [(n(j), "later" if j > k else "earlier", ("Энэ мөр өмнөх мөрөөсөө зөв гарсан. Алдаа түүнээс өмнө гарчээ.", "This line follows correctly from the one before. The mistake comes earlier.") if j > k else ("Энэ мөр зөв. Алдаа дараа нь гарчээ.", "This line is right. The mistake comes later.")) for j in range(1, 5) if j != k],
             (f"${k}$-р мөр буруу. {why[0]} Зөв хариу ${vv}$.", f"Line ${k}$ is wrong. {why[1]} The right answer is ${vv}$."),
             ("Мөр бүрийг өмнөх мөрөөс нь өөрөө гаргаж үзээрэй.", "Work out each line yourself from the line before."),
             [f"Eq(simplify(integrate({es}, (x, {a}, {b})) - Rational({sp.Rational(v).p},{sp.Rational(v).q})), 0)"])


@Er.kind("figure", 2, [(-6, -2), (-4, -1), (-5, -1)])
def _(a, b):
    m = Q(a, b)
    f = lambda t: 1 / t
    num(f, a, b, -math.log(m))
    X, Y = (-7, 1), (-3, 1)
    return P(f"Сурагч «$\\frac{{1}}{{x}}$ функцийн эх функц $\\ln x$, харин сөрөг тооны логарифм байхгүй. Иймд ${IN(a, b, F(1, 'x'))}$ интеграл ч байхгүй» гэжээ. Гэвч зурагт муж нь тодорхой байна. Интегралын зөв утгыг олоорой.", f"A pupil says: “An antiderivative of $\\frac{{1}}{{x}}$ is $\\ln x$, and a negative number has no logarithm. So the integral ${IN(a, b, F(1, 'x'))}$ does not exist either.” But the region in the figure is clear. Find the right value of the integral.",
             f"$-\\ln {m}$", [(f"$\\ln {m}$", "signed"), (f"$-\\ln {b - a}$", "log", ("Логарифмын ялгавар нь ялгаврын логарифм биш.", "A difference of logarithms is not the logarithm of the difference.")), (f"$\\ln {abs(a * b) if abs(a * b) != m else m + 1}$", "arith")],
             (f"$x < 0$ үед $\\frac{{1}}{{x}}$ функцийн эх функц $\\ln|x|$. $\\ln|{b}| - \\ln|{a}| = \\ln {abs(b)} - \\ln {abs(a)} = -\\ln {m}$. Муж тэнхлэгийн доор тул утга сөрөг.", f"For $x < 0$ an antiderivative of $\\frac{{1}}{{x}}$ is $\\ln|x|$. $\\ln|{b}| - \\ln|{a}| = \\ln {abs(b)} - \\ln {abs(a)} = -\\ln {m}$. The region is below the axis, so the value is negative."),
             ("$x < 0$ үед $\\ln(-x)$ функцийг дифференциалчилж үзээрэй.", "Differentiate $\\ln(-x)$ for $x < 0$."),
             [f"Eq(simplify(expand_log(integrate(1/x, (x, {a}, {b})) + log({m}), force=True)), 0)"],
             fig=plane(x=X, y=Y, paths=curve(lambda t: f(t) if t < -1e-6 else None, X, Y), regions=[between(f, lambda t: 0, a, b)]))


@Er.kind("find-the-mistake", 2, [(2, 1, 0, 1), (3, 1, 0, 1), (2, -1, 0, 2)])
def _(k, c, a, b):
    e = f"(x^{k} {sg(c)})"
    d = f"{k}x^{k - 1}" if k > 2 else "2x"
    v = Q(b ** (2 * k + 1), 2 * k + 1) + Q(2 * c * b ** (k + 1), k + 1) + b
    ex = f"x^{2 * k} {'+' if c > 0 else '-'} 2x^{k} + 1"
    an = f"\\frac{{x^{2 * k + 1}}}{{{2 * k + 1}}} {'+' if c > 0 else '-'} {F(f'2x^{k + 1}', k + 1)}" + " + x"
    if k == 3:
        an = "\\frac{x^7}{7} + \\frac{x^4}{2} + x"
    return P(f"Сурагч $\\int {e}^2\\,dx = \\frac{{{e}^3}}{{3 \\cdot {d}}} + C$ гэж бичжээ. Энэ буруу. ${IN(a, b, e + '^2')}$ интегралын зөв утгыг бутархайгаар бичээрэй.", f"A pupil writes $\\int {e}^2\\,dx = \\frac{{{e}^3}}{{3 \\cdot {d}}} + C$. This is wrong. Write the right value of ${IN(a, b, e + '^2')}$ as a fraction.",
             n(v), [(n(Q((b ** k + c) ** 3 - c ** 3, 3)), "no-inner", ("Дотоод функцийн уламжлал интеграл доор байхгүй тул шууд зэргийн дүрэм хэрэглэж болохгүй.", "The derivative of the inner function is not under the integral, so the power rule cannot be used directly.")), (n(v - Q(2 * c * b ** (k + 1), k + 1)), "middle", ("Хаалт нээхдээ дундах гишүүнийг орхижээ.", "The middle term was lost when expanding.")), (n(v - Q(c * b ** (k + 1), k + 1)), "middle", ("Дундах гишүүний $2$ коэффициентийг орхижээ.", "The factor $2$ of the middle term was left out."))],
             (f"${d}$ нь $x$-ээс хамаарна, тиймээс түүнд хувааж болохгүй. Хаалт нээвэл ${e}^2 = {ex}$, эх функц нь ${an}$, интеграл ${rat(v)}$.", f"${d}$ depends on $x$, so we may not divide by it. Expanding gives ${e}^2 = {ex}$, an antiderivative is ${an}$, and the integral is ${rat(v)}$."),
             ("Хаалт нээгээд гишүүн бүрийг интегралчлаарай.", "Expand, then integrate each term."),
             [f"Eq(integrate((x**{k}+({c}))**2, (x, {a}, {b})), {S(v)})"])


@Er.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    N = lambda f, k, at: sum(f(4 / k * (j + at)) for j in range(k)) * 4 / k
    fs = [(lambda t: 9 - t, 28), (lambda t: (t - 4) ** 2, 64 / 3), (lambda t: math.exp(-t), 1 - math.exp(-4))]
    if i == 0:
        assert all(N(f, k, 1) < v for f, v in fs for k in (1, 3, 8))
    if i == 1:
        assert N(lambda t: t * t, 4, 0) < 64 / 3 < N(lambda t: (t - 4) ** 2, 4, 0)
    if i == 2:
        assert all(N(f, 8, 0) > N(f, 4, 0) for f in (lambda t: t, lambda t: t ** 3, lambda t: math.sqrt(t)))
    st, cl, ans, why = [
        (("буурах", "decreasing"), ("баруун үзүүрийн нийлбэр интегралаас бага", "the right endpoint sum is less than the integral"), ALW, ("Буурах функцийн зурвас бүрийн хамгийн бага утга баруун үзүүрт нь байна. Тэгш өнцөгт бүр графикийн доор багтана.", "On each strip a decreasing function has its least value at the right endpoint. Every rectangle fits under the graph.")),
        (("график нь хотгор,", "concave up"), ("зүүн үзүүрийн нийлбэр интегралаас бага", "the left endpoint sum is less than the integral"), SOM, ("$f(x) = x^2$ үед үнэн. Харин $f(x) = (x - 4)^2$ үед функц буурдаг тул зүүн үзүүрийн нийлбэр интегралаас их. Функц өсөх үү, буурах уу гэдэг нь чухал.", "It is true for $f(x) = x^2$. But $f(x) = (x - 4)^2$ is decreasing here, so its left endpoint sum is greater than the integral. What matters is whether the function rises or falls.")),
        (("өсөх", "increasing"), ("$8$ тэгш өнцөгттэй зүүн үзүүрийн нийлбэр $4$ тэгш өнцөгттэйгээс бага", "the left endpoint sum with $8$ rectangles is less than the one with $4$"), NEV, ("Зурвасыг таллахад зүүн хагаст өндөр хэвээр, баруун хагаст өндөр ихэснэ. Нийлбэр нэмэгдэнэ.", "When a strip is halved, the height stays the same on its left half and grows on its right half. The sum becomes larger."))][i]
    return P(f"$0 \\le x \\le 4$ завсарт $f$ бол {st[0]} тасралтгүй функц. «{cap(cl[0])}» гэсэн дүгнэлт хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгсийн нэгээр хариулаарай.", f"For $0 \\le x \\le 4$ the function $f$ is continuous and {st[1]}. How often is this true: “{cap(cl[1])}”? Answer with one of the words “always”, “sometimes”, “never”.",
             ans, [(w, "example") for w in (ALW, SOM, NEV) if w != ans] + [UND], why,
             ("Нэг зурвас дээр график ба тэгш өнцөгтийг зураарай.", "Draw the graph and the rectangle on one strip."),
             ["Lt(Sum(9 - k, (k, 1, 4)).doit(), integrate(9 - x, (x, 0, 4)))" if i == 0 else "Lt(Sum(k**2, (k, 0, 3)).doit(), integrate(x**2, (x, 0, 4)))" if i == 1 else "Gt(Rational(1,2)*Sum(k/2, (k, 0, 7)).doit(), Sum(k, (k, 0, 3)).doit())"])


@Er.kind("find-the-mistake", 2, [("e^x", "e^x", "exp(x)", 5, "\\ln 3", "log(3)", 7, 1), ("2\\sin x", "-2\\cos x", "-2*cos(x)", 3, "\\pi", "pi", 7, -2), ("4e^{2x}", "2e^{2x}", "2*exp(2*x)", 1, "\\ln 3", "log(3)", 17, 2)])
def _(d, G, gs, f0, t, ts, r, g0):
    bad = r + g0
    c = f0 - g0
    gt = r - c
    return P(f"$f'(x) = {d}$, $f(0) = {f0}$. Сурагч $f(x) = {G} {sg(f0)}$ гэж бичээд $f({t}) = {bad}$ гэж олжээ. $f({t})$-ийн зөв утгыг олоорой.", f"It is given that $f'(x) = {d}$ and $f(0) = {f0}$. A pupil writes $f(x) = {G} {sg(f0)}$ and finds $f({t}) = {bad}$. Find the right value of $f({t})$.",
             n(r), [(n(bad), "no-c", (f"Сурагчийн алдааг давтжээ. Сурагчийн функцэд $x = 0$ тавихад ${f0}$ гарахгүй.", f"This repeats the pupil's mistake. Put $x = 0$ into the pupil's function: it does not give ${f0}$.")), (n(gt), "c-zero", ("$C$ тогтмолыг огт нэмээгүй байна.", "The constant $C$ was not added at all.")), (n(gt - c), "sign"), (n(bad + 1), "arith")],
             (f"$f(x) = {G} + C$. $x = 0$ үед ${rat(g0)} + C = {f0}$, эндээс $C = {c}$. $f({t}) = {rat(gt)} {sg(c)} = {r}$. $C$ ба $f(0)$ хоёр өөр тоо.", f"$f(x) = {G} + C$. At $x = 0$, ${rat(g0)} + C = {f0}$, so $C = {c}$. $f({t}) = {rat(gt)} {sg(c)} = {r}$. Here $C$ and $f(0)$ are different numbers."),
             ("Сурагчийн функцэд $x = 0$ тавьж шалгаарай.", "Test the pupil's function at $x = 0$."),
             [f"Eq(({gs}).subs(x, 0), {g0})", f"Eq(simplify(({gs}).subs(x, {ts}) + ({c})), {r})", f"Eq(simplify({f0} + integrate(diff({gs}, x), (x, 0, {ts}))), {r})"])


@Er.kind("figure", 3, [([(0, 1), (2, 3), (7, -2), (8, -1)], -1, (2, 7), (5, 8)), ([(0, -2), (1, -3), (6, 2), (8, 1)], 1, (1, 6), (4, 8)), ([(0, 2), (1, 4), (3, 0), (4, -2), (6, 0), (8, 4)], -1, (1, 4), (3, 6))])
def _(p, s, bad, r):
    ts = [Q(i, 4) for i in range(1, 32)]
    assert all((at_line(p, t) * s > 0) == (r[0] < t < r[1]) for t in ts)
    q = lambda u: f"${u[0]} < x < {u[1]}$"
    w = ("буурна", "decreasing", "буурдаг", "falls", "<", "доор", "below", "буурах", "буурч") if s < 0 else ("өснө", "increasing", "өсдөг", "rises", ">", "дээр", "above", "өсөх", "өсөж")
    return P(f"Зурагт $y = f(x)$ функцийн график байна. $0 < x < 8$ үед $g(x) = {G_x()}$. Сурагч «$g$ функц {q(bad)} завсарт {w[0]}» гэжээ. Энэ буруу. $g$ хаана {w[7]} вэ? Хариуг $a < x < b$ хэлбэрээр бичээрэй.", f"The figure shows the graph of $y = f(x)$. For $0 < x < 8$ let $g(x) = {G_x()}$. A pupil says: “$g$ is {w[1]} for {q(bad)}.” This is wrong. Where is $g$ {w[1]}? Write the answer in the form $a < x < b$.",
             q(r), [(q(bad), "f-not-g", (f"Энэ завсарт $f$ {w[2]}. $g$-ийн өсөх, буурах нь $f$-ийн тэмдгээс хамаарна.", f"On this interval $f$ {w[3]}. Whether $g$ rises or falls depends on the sign of $f$.")), (q((0, r[0])), "sign", ("Энэ завсарт $f$ эсрэг тэмдэгтэй байна.", "On this interval $f$ has the opposite sign.")), (q((r[0], bad[1])), "part", ("Энэ завсарт дүгнэлт үнэн, гэхдээ завсар үүгээр дуусахгүй.", "The statement is true here, but the interval does not end there.")) ],
             (f"$g'(x) = f(x)$. $f(x) {w[4]} 0$ буюу график тэнхлэгийн {w[5]} байх үед $g$ {w[0]}: {q(r)}. Сурагч $f$ өөрөө хаана {w[8]} байгааг харжээ.", f"$g'(x) = f(x)$. $g$ is {w[1]} where $f(x) {w[4]} 0$, that is, where the graph is {w[6]} the axis: {q(r)}. The pupil looked at where $f$ itself {w[3]}."),
             ("$g'(x)$ юутай тэнцүү вэ?", "What is $g'(x)$ equal to?"),
             [f"Eq({chk_line(p, 0, r[0])}, {S(area(p, 0, r[0]))})", *([f"Eq({S(at_line(p, r[0]))}, 0)"])], fig=plane(x=(0, 9), y=(-5, 5), paths=path(p), points=dots(p)))


# ---------------------------------------------------------------- H
Lk = Part("H", 3, ("Санаануудыг холбох", "Linking the ideas"),
          ("График, уламжлал, интегралыг нэг бодлогод нийлүүлнэ.", "Graphs, derivatives and integrals meet in one problem."),
          ("Интегралыг график, уламжлал, тэгшитгэл, бодит хэмжигдэхүүнтэй холбох.", "Connect the integral with graphs, derivatives, equations and real quantities."),
          ("Юуг өгсөн, юуг олохыг ялгаж, талбай, налалт, утга гурвын алийг хэрэглэхээ шийднэ.", "Separate what is given from what is wanted, and decide whether you need an area, a slope or a value."))


@Lk.kind("figure", 2, [([Q(1, 4), 0, -3, 0], 0, 4, 1, (-6, 10)), ([Q(1, 2), -2, -1], 2, 6, 0, (-6, 6)), ([Q(-1, 4), 0, 3, 1], 2, 4, 0, (-10, 8))])
def _(G, a, b, second, Y):
    k = len(G) - 1
    g = [Q(c) * (k - i) for i, c in enumerate(G[:-1])]
    V, v = (lambda t: Q(pe(G).subs(x, t))), (lambda t: Q(pe(g).subs(x, t)))
    r = V(b) - V(a)
    num(fc(g), a, b, r)
    X = (-2, 7) if k == 2 else (-4, 5)
    cs = [curve(fc(G), X, Y), curve(fc(g), X, Y)]
    col = [("улбар шар", "orange"), ("цэнхэр", "blue")]
    cF, cf = col[second], col[1 - second]
    why = [("$x = 2$ үед цэнхэр графикийн локал минимум байгаа бөгөөд тэнд улбар шар график $x$ тэнхлэгийг огтолно", "At $x = 2$ the blue graph has a local minimum, and the orange graph crosses the $x$-axis there"),
           ("$x = 2$ үед улбар шар графикийн локал минимум байгаа бөгөөд тэнд цэнхэр график $x$ тэнхлэгийг огтолно", "At $x = 2$ the orange graph has a local minimum, and the blue graph crosses the $x$-axis there"),
           ("$x = 2$ үед улбар шар графикийн локал максимум байгаа бөгөөд тэнд цэнхэр график $x$ тэнхлэгийг огтолно", "At $x = 2$ the orange graph has a local maximum, and the blue graph crosses the $x$-axis there")][0 if second else 1 if k == 2 else 2]
    assert v(2) == 0
    cal = f"F({b}) - F({a}) = {rat(V(b))} - {br(V(a))} = {rat(r)}"
    return P(f"Зурагт $f$ функц ба түүний нэг эх функц $F$-ийн графикийг улбар шар, цэнхэр өнгөөр зуржээ. Аль нь аль график болохыг тогтоогоод ${J_((a, b))}$ интегралыг олоорой.", f"The figure shows, in orange and blue, the graphs of a function $f$ and of one of its antiderivatives $F$. Decide which graph belongs to each and find ${J_((a, b))}$.",
             n(r), [(n(v(b) - v(a)), "swapped", ("Хоёр графикийг сольжээ. Нэг график экстремумтай байх цэгт нөгөө нь тэг болно.", "The two graphs were mixed up. Where one graph has an extreme point, the other is zero.")), (n(-r), "reversed"), (n(V(b)), "top-only"), (n(v(b)), "height"), (n(V(b) + V(a)), "arith")],
             (f"{why[0]}. Иймд {cF[0]} нь $F$, {cf[0]} нь $f$. ${cal}$.", f"{why[1]}. So the {cF[1]} graph is $F$ and the {cf[1]} graph is $f$. ${cal}$."),
             ("Нэг графикийн локал экстремумын цэгт нөгөө график ямар утгатай вэ?", "What is the value of one graph where the other has a local extreme point?"),
             [f"Eq(integrate({pe(g)}, (x, {a}, {b})), {S(r)})"], fig=plane(x=X, y=Y, **({"yStep": 2} if k == 3 else {}), **two(*(cs[::-1] if second else cs))))


@Lk.kind("multi-step", 3, [(3, 1), (5, 1), (6, 2)])
def _(T, k):
    r, s2 = Q(T * (1 + k), T + k), Q(T + k, 1 + k)
    e = f"\\frac{{{k}}}{{e^x + {k}}}"
    num(lambda t: k / (mpmath.exp(t) + k), 0, math.log(T), math.log(r))
    l = lambda v: f"\\ln {rat(v)}" if Q(v).q == 1 else f"\\ln\\frac{{{Q(v).p}}}{{{Q(v).q}}}"
    I = IN(0, f"\\ln {T}", e)
    return P(f"${I}$ интегралын яг утгыг нэг логарифм хэлбэрээр бичээрэй.", f"Write the exact value of ${I}$ as a single logarithm.",
             f"${l(r)}$", [(f"${l(s2)}$", "part", (f"Энэ нь $\\frac{{e^x}}{{e^x + {k}}}$ функцийн интеграл. Үүнийг $\\ln {T}$-ээс хасна.", f"That is the integral of $\\frac{{e^x}}{{e^x + {k}}}$. It must be subtracted from $\\ln {T}$.")), (f"${l(T * s2)}$", "sign"), (f"$\\ln {T}$", "part", ("Зөвхөн $1$-ийн интегралыг авчээ.", "Only the integral of $1$ was taken."))],
             (f"${e} = 1 - \\frac{{e^x}}{{e^x + {k}}}$. Эх функц нь $x - \\ln(e^x + {k})$. Утга нь $\\ln {T} - (\\ln {T + k} - \\ln {1 + k}) = {l(r)}$.", f"${e} = 1 - \\frac{{e^x}}{{e^x + {k}}}$. An antiderivative is $x - \\ln(e^x + {k})$. The value is $\\ln {T} - (\\ln {T + k} - \\ln {1 + k}) = {l(r)}$."),
             (f"Хүртвэрт $e^x$ нэмээд хасаарай: ${k} = (e^x + {k}) - e^x$.", f"Add and subtract $e^x$ in the numerator: ${k} = (e^x + {k}) - e^x$."),
             [f"Eq(simplify(diff(x - log(exp(x)+{k}), x) - {k}/(exp(x)+{k})), 0)", f"Eq({T}*Rational({1 + k},{T + k}), {S(r)})"])


@Lk.kind("reverse", 3, [(3, 2), (2, -1), (-1, 4)])
def _(a, b):
    f0, c = a + b, b - a
    I = f"{lin(a, c, 'e')}" if a > 0 else f"{c} - e"
    A1 = "" if a == 1 else "-" if a == -1 else a
    num(lambda t: a * mpmath.exp(t) + b, 0, 1, a * math.e + c)
    q = lambda u, v: f"$({u},\\ {v})$"
    return P(f"$f(x) = ae^x + b$ функцийн хувьд $f(0) = {f0}$, ${IN(0, 1, 'f(x)')} = {I}$. $(a,\\ b)$ хосыг олоорой.", f"For the function $f(x) = ae^x + b$ it is known that $f(0) = {f0}$ and ${IN(0, 1, 'f(x)')} = {I}$. Find the pair $(a,\\ b)$.",
             q(a, b), [(q(a, c), "constant", ("Доод хязгаарын $ae^0 = a$ утгыг хасаагүй байна.", "The value $ae^0 = a$ at the lower limit was not subtracted.")), (q(a, f0), "no-c", ("$f(0) = a + b$ болохоос $b$ биш.", "$f(0)$ is $a + b$, not $b$.")), (q(b, a), "swapped", ("Хосын дарааллыг сольжээ.", "The order of the pair was swapped."))],
             (f"$a + b = {f0}$. ${IN(0, 1, '(ae^x + b)')} = a(e - 1) + b = {I}$. $b = {f0} - a$ гэж орлуулбал $a(e - 2) = {lin(a, -2 * a, 'e') if a > 0 else '2 - e'}$, эндээс $a = {a}$, $b = {b}$.", f"$a + b = {f0}$. ${IN(0, 1, '(ae^x + b)')} = a(e - 1) + b = {I}$. Putting $b = {f0} - a$ gives $a(e - 2) = {lin(a, -2 * a, 'e') if a > 0 else '2 - e'}$, so $a = {a}$ and $b = {b}$."),
             ("Хоёр нөхцөлөөс $a$, $b$-ийн хоёр тэгшитгэл гарна.", "The two conditions give two equations for $a$ and $b$."),
             [f"Eq(simplify(integrate(({a})*exp(x)+({b}), (x, 0, 1)) - (({a})*E + ({c}))), 0)", f"Eq({a}+({b}), {f0})"])


@Lk.kind("figure", 2, [("x^3", Q(3), 3), ("\\sqrt{x}", Q(1, 2), 2), ("x^4", Q(4), 4)])
def _(e, m, r):
    w, h = 6.0, 4.2
    f = lambda t: h * (t / w) ** float(m)
    num(f, 0, w, w * h / (float(m) + 1), 1e-6)
    pts = {"O": (0, 0), "A": (w, 0), "P": (w, h), "B": (0, h), "X": (w + 1, 0), "Y": (0, h + .9)}
    ids = []
    for i in range(1, 40):
        t = w * (i / 40) ** (2 if m < 1 else 1)
        pts[f"c{i}"] = (t, f(t))
        ids.append(f"c{i}")
    fig = geo_fig(pts, [polygon("O", *ids, "P", "A", fill=True), seg("O", "X"), seg("O", "Y"), seg("B", "P"), seg("A", "P")], show=("O", "A", "P", "B"))
    under = Q(1) / (m + 1)
    big, small = max(under, 1 - under), min(under, 1 - under)
    assert big / small == r
    ae = {"x^3": ("\\frac{a^4}{4}", "a \\cdot a^3 = a^4", "\\frac{3a^4}{4}"), "x^4": ("\\frac{a^5}{5}", "a \\cdot a^4 = a^5", "\\frac{4a^5}{5}"), "\\sqrt{x}": ("\\frac{2}{3}a\\sqrt{a}", "a \\cdot \\sqrt{a} = a\\sqrt{a}", "\\frac{1}{3}a\\sqrt{a}")}[e]
    return P(f"$P$ бол $y = {e}$ муруйн $x > 0$ хэсэг дээрх цэг. Зурагт $OAPB$ тэгш өнцөгтийн $A$ орой $x$ тэнхлэг, $B$ орой $y$ тэнхлэг дээр оршино. Муруй тэгш өнцөгтийг хоёр хэсэгт хуваана. Том хэсгийн талбай бага хэсгийнхээс хэд дахин их вэ?", f"The point $P$ is on the curve $y = {e}$ where $x > 0$. In the figure the vertex $A$ of the rectangle $OAPB$ is on the $x$-axis and $B$ is on the $y$-axis. The curve cuts the rectangle into two parts. How many times as large as the smaller part is the larger one?",
             n(r), [(n(r + 1), "whole", ("Бүтэн тэгш өнцөгтийг бага хэсэгтэй жишжээ.", "The whole rectangle was compared with the smaller part.")), (n(1 / Q(r)), "reversed-ratio", ("Харьцааг урвуугаар нь авчээ.", "The ratio was taken the other way round.")), (n(Q(r + 1, r)), "whole", ("Бүтэн тэгш өнцөгтийг том хэсэгтэй жишжээ.", "The whole rectangle was compared with the larger part."))],
             (f"$P$ цэгт $x = a$ гэе. Муруйн доорх хэсэг ${IN(0, 'a', e)} = {ae[0]}$, тэгш өнцөгт ${ae[1]}$, нөгөө хэсэг ${ae[2]}$. Том нь бага хэсгээс ${r}$ дахин их, $a$-аас хамаарахгүй.", f"At $P$ let $x = a$. The part under the curve is ${IN(0, 'a', e)} = {ae[0]}$, the rectangle is ${ae[1]}$, and the other part is ${ae[2]}$. The larger part is ${r}$ times the smaller one, whatever $a$ is."),
             ("$P$ цэгт $x = a$ гэж тэмдэглээд хоёр талбайг олоорой.", "Let $x = a$ at the point $P$ and find both areas."),
             [f"Eq({'(1-' if m > 1 else ''}integrate(x**{S(m)}, (x, 0, 1)){')' if m > 1 else ''}, {S(big)})", f"Eq({S(big)}, {r}*{S(small)})"], fig=fig)


@Lk.kind("figure", 3, [(1, 4, 5, 3, Q(2, 5), "f(x) + x f'(x)", "x f(x)", lambda t: t, (0, 6), (0, 8)),
                       (1, 3, 4, -3, Q(4, 5), "\\frac{x f'(x) - f(x)}{x^2}", "\\frac{f(x)}{x}", lambda t: 1 / Q(t), (0, 6), (-6, 6)),
                       (-1, 2, 3, 2, Q(1), "2x f(x) + x^2 f'(x)", "x^2 f(x)", lambda t: t * t, (-4, 4), (-2, 8))])
def _(a, b, u, v, m, e, G, w, X, Y):
    f = u + Q(v - u, b - a) * (x - a) + m * (x - a) * (x - b)
    F0 = {"x f(x)": x * f, "\\frac{f(x)}{x}": f / x, "x^2 f(x)": x ** 2 * f}[G]
    df = sp.diff(f, x)
    body = {"x f(x)": f + x * df, "\\frac{f(x)}{x}": (x * df - f) / x ** 2, "x^2 f(x)": 2 * x * f + x ** 2 * df}[G]
    top, low = w(b) * v, w(a) * u
    r = top - low
    num(sp.lambdify(x, body, "mpmath"), a, b, r)
    rule = ("Ногдворын", "quotient") if "frac" in G else ("Үржвэрийн", "product")
    ends = {"x f(x)": lambda t, y: f"{t} \\cdot {br(y)}", "\\frac{f(x)}{x}": lambda t, y: f"\\frac{{{y}}}{{{t}}}", "x^2 f(x)": lambda t, y: f"{br(t)}^2 \\cdot {br(y)}"}[G]
    return P(f"Зурагт дифференциалчлагддаг $f$ функцийн график байна. ${IN(a, b, e if e[0] == chr(92) else '(' + e + ')')}$ интегралыг олоорой.", f"The figure shows the graph of a differentiable function $f$. Find ${IN(a, b, e if e[0] == chr(92) else '(' + e + ')')}$.",
             n(r), [(n(v - u), "f-only", (f"Энэ нь $f({b}) - f({a})$, өөрөөр хэлбэл зөвхөн $f'(x)$-ийн интеграл.", f"That is $f({b}) - f({a})$, the integral of $f'(x)$ alone.")),
                    (n(top), "top-only"), (n(-r), "reversed")],
             (f"{rule[0]} уламжлалын дүрмээр $\\left({G}\\right)' = {e}$. Тэгэхээр эх функц нь ${G}$. Зургаас $f({a}) = {u}$, $f({b}) = {v}$. Интеграл ${ends(b, v)} - {ends(a, u)} = {rat(r)}$.", f"By the {rule[1]} rule $\\left({G}\\right)' = {e}$. So ${G}$ is an antiderivative. From the figure $f({a}) = {u}$ and $f({b}) = {v}$. The integral is ${ends(b, v)} - {ends(a, u)} = {rat(r)}$."),
             ("Интеграл доорх илэрхийлэл ямар үржвэр эсвэл ногдворын уламжлал вэ?", "The integrand is the derivative of a product or a quotient. What is it?"),
             [f"Eq(simplify(diff({F0}, x) - ({body})), 0)", f"Eq(({F0}).subs(x, {b}) - ({F0}).subs(x, {a}), {S(r)})"],
             fig=plane(x=X, y=Y, paths=curve(lambda t: float(f.subs(x, t)), X, Y), points=[(a, u), (b, v)]))


@Lk.kind("modelling", 2, [([(0, 40), (4, 40), (6, 0), (8, -40)], 6, 1450), ([(0, 0), (4, 60), (6, 0), (10, -60)], 6, 1320), ([(0, 20), (6, 20), (8, 0), (10, -40), (12, -40)], 8, 1600)])
def _(p, c, end):
    L = p[-1][0]
    up, down = area(p, 0, c), -area(p, c, L)
    r = end + down
    H = lambda t: end - area(p, t, L)
    assert all(H(Q(i * L, 60)) <= r for i in range(60)) and H(c) == r
    U = lambda v: (f"${rat(v)}$ м", f"${rat(v)}$ m")
    return P(f"Дугуйн замын эхнээс $x$ км зайд замын өндрийн өөрчлөлтийн хурд $f(x)$ м/км байна. Өгсөхөд $f(x) > 0$, уруудахад $f(x) < 0$. $y = f(x)$ функцийн графикийг зурагт үзүүлэв. ${L}$ км урт энэ зам далайн түвшнээс дээш ${end}$ м өндөрт дуусна. Замын хамгийн өндөр цэг далайн түвшнээс дээш хэдэн метрт байх вэ?", f"At $x$ km from the start of a cycling route its height changes at a rate of $f(x)$ m per km. Uphill $f(x) > 0$ and downhill $f(x) < 0$. The figure shows the graph of $y = f(x)$. The route is ${L}$ km long and finishes ${end}$ m above sea level. How many metres above sea level is its highest point?",
             U(r), [(U(end + up), "climb", (f"Өгссөн өндөр ${rat(up)}$ м-ийг төгсгөлийн өндөр дээр нэмжээ. Тэр өндрийг замын эхнээс тоолно.", f"The climb of ${rat(up)}$ m was added to the height of the finish. The climb is counted from the start.")),
                    (U(end - down), "direction", ("Төгсгөл нь хамгийн өндөр цэгээс доор байна. Буцаж тоолоход уруудсан өндрийг нэмнэ.", "The finish is below the highest point. Going back, the descent is added.")),
                    (U(end + up - down), "whole", ("Бүх замын өөрчлөлтийг нэмжээ. Зөвхөн оргилоос төгсгөл хүртэлх хэсэг хэрэгтэй.", "The change over the whole route was added. Only the part from the top to the finish is needed."))],
             (f"$x = {c}$ хүртэл зам өгсөж, цааш уруудна. Тиймээс хамгийн өндөр цэг $x = {c}$ дээр байна. ${IN(c, L, 'f(x)')} = {rat(-down)}$ тул оргилоос төгсгөл хүртэл ${rat(down)}$ м уруудсан. Өндөр нь ${end} + {rat(down)} = {rat(r)}$ м.", f"The route climbs up to $x = {c}$ and goes down after that, so the highest point is at $x = {c}$. ${IN(c, L, 'f(x)')} = {rat(-down)}$, so the route drops ${rat(down)}$ m from the top to the finish. The height is ${end} + {rat(down)} = {rat(r)}$ m."),
             ("Зам хаана өгсөхөө больж уруудаж эхлэх вэ? Тэндээс төгсгөл хүртэл өндөр хэдээр буурсан бэ?", "Where does the route stop climbing and start going down? How far does it drop from there to the finish?"),
             [f"Eq({end} - ({chk_line(p, c, L)}), {S(r)})", f"Gt({chk_line(p, 0, c)}, 0)"], fig=tuple(plane(x=(0, L), y=(-60, 60), data=True, xStep=2, yStep=20, xLabel=xl, yLabel=yl, paths=path(p), points=dots(p)) for xl, yl in (("x, км", "f(x), м/км"), ("x, km", "f(x), m/km"))))


# ---------------------------------------------------------------- Challenge
Ch = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Шууд интегралчлахын өмнө бүтцийг нь хараарай.", "Look at the structure before you try to integrate."),
          ("Тэгш хэм, нийлбэрийн хязгаар, тэнцэтгэл бишийг хослуулж хэцүү интегралыг богино аргаар бодох.", "Combine symmetry, limits of sums and bounds to solve hard integrals in a short way."),
          ("$u = a + b - x$ орлуулга завсрыг урвуулна: $\\int_a^b f(x)\\,dx = \\int_a^b f(a + b - x)\\,dx$.", "The substitution $u = a + b - x$ turns the interval round: $\\int_a^b f(x)\\,dx = \\int_a^b f(a + b - x)\\,dx$."))


@Ch.kind("multi-step", 3, [(1, 5, "\\sqrt{x}", "\\sqrt{6 - x}", mpmath.sqrt), (2, 7, "\\ln x", "\\ln(9 - x)", mpmath.log), (1, 4, "e^x", "e^{5 - x}", mpmath.exp)])
def _(a, b, f, g, fn):
    s, r = a + b, Q(b - a, 2)
    num(lambda t: fn(t) / (fn(t) + fn(s - t)), a, b, r)
    I = IN(a, b, f"\\frac{{{f}}}{{{f} + {g}}}")
    I2 = IN(a, b, f"\\frac{{{g}}}{{{f} + {g}}}")
    return P(f"${I}$ интегралыг олоорой.", f"Find ${I}$.",
             n(r), [(n(b - a), "not-halved", ("Энэ нь тэнцүү хоёр интегралын нийлбэр.", "That is the sum of two equal integrals.")), (n(Q(s, 2)), "middle", ("Энэ нь завсрын голын цэг. Интегралын утга биш.", "That is the middle of the interval, not the integral.")), (n(Q(1, 2)), "height", ("Энэ нь завсрын голын цэг дэх функцийн утга. Завсрын уртыг тооцоогүй байна.", "That is the value of the function in the middle. The length of the interval was left out."))],
             (f"$u = {s} - x$ гэвэл завсар хэвээр үлдэж, интеграл $I = {I2}$ болно. Хоёр хэлбэрийг нэмбэл $2I = {IN(a, b, '1')} = {b - a}$, эндээс $I = {rat(r)}$.", f"With $u = {s} - x$ the interval stays the same and the integral becomes $I = {I2}$. Adding the two forms gives $2I = {IN(a, b, '1')} = {b - a}$, so $I = {rat(r)}$."),
             (f"$x$-ийн оронд ${s} - x$ тавьбал хүртвэр ба хуваарьт юу өөрчлөгдөх вэ?", f"What changes in the numerator and in the denominator if $x$ is replaced by ${s} - x$?"),
             [f"Eq({a}+{b}, {s})", f"Eq(2*{S(r)}, integrate(1, (x, {a}, {b})))"])


@Ch.kind("multi-step", 3, [("\\frac{k}{n^2 + k^2}", "\\frac{\\frac{k}{n}}{1 + \\left(\\frac{k}{n}\\right)^2}", "\\frac{x}{1 + x^2}", "x/(1+x**2)", "\\frac{1}{2}\\ln 2", "log(2)/2", "\\ln 2", "\\frac{1}{2}", lambda k, n_: k / (n_ ** 2 + k ** 2)),
                           ("\\frac{k^2}{n^3 + k^3}", "\\frac{\\left(\\frac{k}{n}\\right)^2}{1 + \\left(\\frac{k}{n}\\right)^3}", "\\frac{x^2}{1 + x^3}", "x**2/(1+x**3)", "\\frac{1}{3}\\ln 2", "log(2)/3", "\\ln 2", "\\frac{1}{2}", lambda k, n_: k ** 2 / (n_ ** 3 + k ** 3)),
                           ("\\frac{1}{\\sqrt{n^2 + 3nk}}", "\\frac{1}{\\sqrt{1 + 3 \\cdot \\frac{k}{n}}}", "\\frac{1}{\\sqrt{1 + 3x}}", "1/sqrt(1+3*x)", "\\frac{2}{3}", "Rational(2,3)", "2", "\\frac{1}{2}", lambda k, n_: 1 / math.sqrt(n_ ** 2 + 3 * n_ * k))])
def _(t, u, f, fs, r, rs, w1, w2, term):
    N = 20000
    assert abs(sum(term(k, N) for k in range(1, N + 1)) - float(sp.sympify(rs))) < 1e-4
    sm = lambda e: f"\\displaystyle\\lim_{{n \\to \\infty}} \\sum_{{k=1}}^{{n}} {e}"
    return P(f"${sm(t)}$ хязгаарыг олоорой.", f"Find the limit ${sm(t)}$.",
             f"${r}$", [("$0$", "zero", ("Гишүүн бүр тэг рүү тэмүүлэх боловч гишүүний тоо ихэссээр байна.", "Each term tends to zero, but the number of terms keeps growing.")), (f"${w1}$", "no-inner", ("Орлуулгад $du$-ийн тогтмол үржигдэхүүнийг орхижээ.", "The constant factor from $du$ in the substitution was left out.")), (f"${w2}$", "last-term", ("Энэ нь $x = 1$ үеийн интеграл доорх функцийн утга.", "That is the value of the integrand at $x = 1$."))],
             (f"Гишүүн бүрийг $\\frac{{1}}{{n}} \\cdot {u}$ гэж бичнэ. Энэ нь $\\Delta x = \\frac{{1}}{{n}}$, $x_k = \\frac{{k}}{{n}}$ байх баруун үзүүрийн нийлбэр. Хязгаар нь ${IN(0, 1, f)} = {r}$.", f"Write each term as $\\frac{{1}}{{n}} \\cdot {u}$. This is a right endpoint sum with $\\Delta x = \\frac{{1}}{{n}}$, $x_k = \\frac{{k}}{{n}}$. The limit is ${IN(0, 1, f)} = {r}$."),
             ("Гишүүн бүрээс $\\frac{1}{n}$-ийг гаргаад, үлдсэнийг $\\frac{k}{n}$-ээр илэрхийлээрэй.", "Take $\\frac{1}{n}$ out of each term and write the rest in terms of $\\frac{k}{n}$."),
             [f"Eq(simplify(integrate({fs}, (x, 0, 1)) - {rs}), 0)"])


@Ch.kind("figure", 3, [((0, 2, 4), (1, 5, 3)), ((0, 3, 6), (4, 1, 4)), ((-2, 0, 2), (3, 1, 5))])
def _(xs, ys):
    f = sp.interpolate(list(zip(xs, ys)), x)
    a, b = xs[0], xs[-1]
    r = sp.integrate(f, (x, a, b))
    g = sp.lambdify(x, f)
    c = [Q(v) for v in sp.Poly(f, x).all_coeffs()]
    assert len(c) == 3 and all(0 < g(a + (b - a) * i / 50) < 6 for i in range(51))
    h, L = xs[1] - a, b - a
    X, Y = ((-3, 3) if a < 0 else (0, b + 1)), (0, 6)
    A1 = {(0, 2, 4): "1$, $4a + 2b + 1 = 5$, $16a + 4b + 1 = 3", (0, 3, 6): "4$, $9a + 3b + 4 = 1$, $36a + 6b + 4 = 4", (-2, 0, 2): "1$, $4a - 2b + 1 = 3$, $4a + 2b + 1 = 5"}[xs]
    return P("Зурагт $y = ax^2 + bx + c$ параболын тэмдэглэсэн гурван цэг бүхэл координаттай. Будсан мужийн талбайг олоорой.", "In the figure the three marked points of the parabola $y = ax^2 + bx + c$ have whole-number coordinates. Find the area of the shaded region.",
             n(r), [(n(Q(h, 2) * (ys[0] + 2 * ys[1] + ys[2])), "chords", ("Цэгүүдийг хэрчмээр холбожээ. График муруй тул талбай өөр.", "The points were joined by line segments. The graph is curved, so the area is different.")), (n(Q(L, 2) * (ys[0] + ys[2])), "chords", ("Дундах цэгийг тооцоогүй байна.", "The middle point was left out.")), (n(L * ys[1]), "rectangle", ("Өндрийг бүх завсарт дундах цэгийнхтэй адил гэж авчээ.", "The height was taken to be that of the middle point everywhere."))],
             (f"Цэгүүдээс $c = {A1}$. Эндээс $y = {pol(c)}$. Талбай ${IN(a, b, f'({pol(c)})')} = {rat(r)}$.", f"The points give $c = {A1}$. So $y = {pol(c)}$. The area is ${IN(a, b, f'({pol(c)})')} = {rat(r)}$."),
             ("Гурван цэгийн координатаас $a$, $b$, $c$-г олоорой.", "Find $a$, $b$ and $c$ from the coordinates of the three points."),
             [f"Eq(integrate({f}, (x, {a}, {b})), {S(r)})", f"Eq(Rational({h},3)*({ys[0]} + 4*{ys[1]} + {ys[2]}), {S(r)})"],
             fig=plane(x=X, y=Y, paths=curve(lambda t: float(g(t)), X, Y), regions=[between(g, lambda t: 0, a, b)], points=[(float(u), float(v)) for u, v in zip(xs, ys)]))


@Ch.kind("multi-step", 3, [(1, 2, 3, 5), (2, 3, 1, 4), (1, -2, 5, 4)])
def _(T, q, I, k):
    t = [I * q ** i for i in range(k)]
    r = sum(t)
    ff = "" if q == 1 else f"{q}"
    e = "x + 1" if T == 1 else f"x + {T}"
    p = lambda a, b: IN(a, b, "f(x)")
    return P(f"$f$ тасралтгүй функц, $x$ бүрт $f({e}) = {ff}f(x)$, мөн ${p(0, T)} = {I}$. ${p(0, k * T)}$ интегралыг олоорой.", f"$f$ is a continuous function, $f({e}) = {ff}f(x)$ for every $x$, and ${p(0, T)} = {I}$. Find ${p(0, k * T)}$.",
             n(r), [(n(k * I), "periodic", (f"$f$-ийг үетэй функц мэт авчээ. Алхам бүрт утга ${q}$-аар үржигдэнэ." if q == 3 else f"$f$-ийг үетэй функц мэт авчээ. Алхам бүрт утга өөрчлөгдөнө.", f"$f$ was treated as periodic. At every step the values are multiplied by ${q}$." if q == 3 else "$f$ was treated as periodic. The values change at every step.")), (n(t[-1]), "last-only", ("Энэ нь зөвхөн сүүлийн хэсгийн интеграл.", "That is the integral over the last part only.")), (n(I * q ** k), "count", ("Энэ нь завсрын дараах хэсгийн интеграл. Нийлбэр хэрэгтэй.", "That is the integral over the part after the interval. A sum is needed."))],
             (f"$u = x - {T}$ гэж орлуулбал дараагийн хэсгийн интеграл өмнөхөөс ${br(q)}$ дахин их буюу ${q}$-оор үржигдсэн байна. Нийлбэр ${plus(*t)} = {r}$." if False else f"$u = x - {T}$ гэж орлуулбал хэсэг бүрийн интеграл өмнөх хэсгийнхийг ${q}$ тоогоор үржүүлсэнтэй тэнцүү. Нийлбэр ${plus(*t)} = {r}$.", f"The substitution $u = x - {T}$ shows that the integral over each part is the one before it times ${q}$. The sum is ${plus(*t)} = {r}$."),
             (f"${p(T, 2 * T)}$ интегралыг эхлээд олоорой.", f"First find ${p(T, 2 * T)}$."),
             [f"Eq(Sum({I}*({q})**k, (k, 0, {k - 1})).doit(), {r})"])


@Ch.kind("multi-step", 3, [(5, 10), (10, 20), (4, 12)])
def _(m, k):
    a, b = m * m, k * k
    r = 2 * (k - m) - 1
    s = sum(1 / math.sqrt(i) for i in range(a + 1, b + 1))
    assert math.floor(s) == r and 2 * (math.sqrt(b + 1) - math.sqrt(a + 1)) > r
    st = f"S = \\frac{{1}}{{\\sqrt{{{a + 1}}}}} + \\frac{{1}}{{\\sqrt{{{a + 2}}}}} + \\ldots + \\frac{{1}}{{\\sqrt{{{b}}}}}"
    f = "\\frac{1}{\\sqrt{x}}"
    lo = f"2\\sqrt{{{b + 1}}} - 2\\sqrt{{{a + 1}}}"
    assert (r + 0) < 2 * k - 2 * math.sqrt(a + 1) + 1e-9
    return P(f"${st}$ гэе. $S$-ээс хэтрэхгүй хамгийн их бүхэл тоог олоорой.", f"Let ${st}$. Find the greatest integer that is not greater than $S$.",
             n(r), [(n(r + 1), "upper", ("$S$ энэ тооноос бага.", "That is an upper bound for $S$. $S$ is less than it.")), (n(k - m), "factor", ("$\\frac{1}{\\sqrt{x}}$ функцийн эх функц $2\\sqrt{x}$ байна. $2$ коэффициентийг орхижээ.", "An antiderivative of $\\frac{1}{\\sqrt{x}}$ is $2\\sqrt{x}$. The factor $2$ was left out.")), (n(r - 1), "crude", ("Доод талын үнэлгээ хэт бүдүүлэг байна. Интегралаар илүү нарийн үнэлээрэй.", "The bounds are too wide. Use an integral for a closer lower bound."))],
             (f"${f}$ буурах функц тул $S$ нь баруун үзүүрийн нийлбэр: $S < {IN(a, b, f)} = {r + 1}$. Нөгөө талаас $S > {IN(a + 1, b + 1, f)} = {lo} > {r}$. Иймд хариу ${r}$.", f"${f}$ is decreasing, so $S$ is a right endpoint sum: $S < {IN(a, b, f)} = {r + 1}$. On the other side $S > {IN(a + 1, b + 1, f)} = {lo} > {r}$. So the answer is ${r}$."),
             (f"$S$-ийг ${f}$ функцийн графикийн доорх өргөн нь $1$ тэгш өнцөгтүүдийн нийлбэр гэж хараарай.", f"See $S$ as a sum of rectangles of width $1$ for the graph of ${f}$."),
             [f"Eq(integrate(1/sqrt(x), (x, {a}, {b})), {r + 1})", f"2*sqrt({b + 1}) - 2*sqrt({a + 1}) > {r}"])


PARTS = [A, B, C, D, E_, Sb, Er, Lk, Ch]
