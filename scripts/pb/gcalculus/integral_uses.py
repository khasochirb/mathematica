# -*- coding: utf-8 -*-
"""Calculus · Applications of integrals.

Skill: read an integral as something that adds up: the area between two graphs,
the change that a rate produces, the average level of a function; and join it
with limits, derivatives and the shape of a graph.
What goes wrong: bottom minus top, or no split where the graphs cross; walls
taken from the x-axis instead of the crossings; |integral of v| given as the
distance; the start value forgotten; the integral given as the average, or the
two end values averaged.
Can do it: get the answer from a picture, a table or a symmetry when no formula
is needed, work back from an area or an average to an unknown constant, and
carry one function through limit, derivative and integral.
"""
import math

import mpmath
import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, big, circle, curve, geo_fig, lin, note, par, plane, polygon, pt, rat, seg, sg, table
from graph_kit import between, gf, two

UNIT, PREFIX = "applications-of-integrals", "cal-iu"
TITLE = ("Интегралын хэрэглээ", "Applications of Integrals")
BLURB = ("Муруйнуудын хоорондох талбай, шилжилт ба нийт туулсан зам, хурднаас хуримтлал руу, функцийн дундаж утга, мөн бүх хэрэгслийг нэг функцэд хослуулах бодлого.",
         "Area between curves, displacement and total distance, from a rate to an amount, the average value of a function, and problems that join every tool on one function.")
MASTERY = {
    "skill": ("Муруйнуудын хоорондох талбай, шилжилт, туулсан зам, цэвэр өөрчлөлт, дундаж утгыг интегралаар олж, утгыг нь тайлбарлана.",
              "Use integrals to find the area between curves, displacement, distance, net change and average value, and say what the numbers mean."),
    "mistakes": [
        ("Доод муруйгаас дээд муруйг хасах, эсвэл графикууд огтлолцох цэгт завсрыг хуваахаа мартах.", "Subtracting top from bottom, or not splitting where the graphs cross."),
        ("Хязгаарыг муруйнуудын огтлолцлоос биш, $x$ тэнхлэгтэй огтлолцох цэгээс авах.", "Taking the limits from the $x$-intercepts instead of the crossings of the two curves."),
        ("Нийт туулсан замын оронд шилжилтийг өгөх.", "Giving the displacement when the total distance is asked for."),
        ("Хуримтлалд эхний утгыг нэмэхээ мартах.", "Forgetting to add the starting value to the net change."),
        ("Дундаж утгыг олохдоо завсрын уртад хуваахаа мартах, эсвэл хоёр захын утгын дунджийг авах.", "Not dividing by the length of the interval, or averaging the two end values."),
    ],
    "canDo": ("Томьёогүй үед зураг, хүснэгт, тэгш хэмээс хариуг олж, талбай эсвэл дунджаас үл мэдэгдэх тогтмолыг буцааж олж, хязгаар, уламжлал, интегралыг нэг бодлогод холбоно.",
              "Get the answer from a picture, a table or a symmetry when there is no formula, work back from an area or an average to an unknown constant, and join limits, derivatives and integrals in one problem."),
}
WHY.update({
    "signed": ("Эсрэг тэмдэгтэй хэсгүүд хоорондоо хорогджээ. Тэмдэг солигдох цэгт хувааж, хэсгүүдийг эерэгээр нэмнэ.", "Pieces of opposite sign cancelled. Split where the sign changes and add the sizes."),
    "one-piece": ("Энэ нь зөвхөн нэг хэсгийн талбай.", "That is the area of one piece only."),
    "top-bottom": ("Хасах дараалал эсрэг байна. Дээд муруйгаас доод муруйг хасна.", "The order is reversed. Subtract the bottom from the top."),
    "integral-only": ("Энэ нь интеграл өөрөө. Дундаж утгыг олохын тулд завсрын уртад хуваана.", "That is the integral itself. For the average, divide by the length of the interval."),
    "ends": ("Зөвхөн хоёр захын утгын дунджийг авчээ. Функц хооронд нь бусад утгыг ч авна.", "Only the two end values were averaged. The function takes other values in between."),
    "displacement": ("Энэ нь шилжилт. Туулсан замд ухарсан хэсэг эерэгээр нэмэгдэнэ.", "That is the displacement. In the distance, the part travelled backwards is added."),
    "no-start": ("Энэ нь зөвхөн өөрчлөлт. Эхний утгыг нэмээгүй байна.", "That is only the change. The starting value was not added."),
    "moment": ("Энэ нь хугацаа. Бодлого хэмжээг асуусан.", "That is the time. The question asks for the amount."),
})

x, t = sp.symbols("x t")
xp = sp.Symbol("x", positive=True)


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def pol(c, v="x"):
    k0, out = len(c) - 1, ""
    for i, a in enumerate(c):
        a, k = Q(a), k0 - i
        if a == 0:
            continue
        s = "" if k == 0 else v if k == 1 else f"{v}^{k}"
        body = rat(abs(a)) if not s else s if abs(a) == 1 else rat(abs(a)) + s
        out += (f" {'-' if a < 0 else '+'} " if out else "-" if a < 0 else "") + body
    return out or "0"


def pe(c, v=x):
    return sum((Q(a) * v ** (len(c) - 1 - i) for i, a in enumerate(c)), sp.Integer(0))


def ic(c):
    return [Q(a) / (len(c) - i) for i, a in enumerate(c)] + [Q(0)]


def I(e, a, b, v="x"):
    """integrate(...) as text for a check."""
    return f"integrate({e}, ({v}, {a}, {b}))"


def same(value, *parts):
    """The key checked a second way: the sum of |integral| over parts = [(f, a, b), …], by numerical quadrature."""
    s = sum(abs(mpmath.quad(f, [a, (a + b) / 2, b])) for f, a, b in ((f, mpmath.mpf(sp.N(a, 20)), mpmath.mpf(sp.N(b, 20))) for f, a, b in parts))
    assert abs(s - mpmath.mpf(sp.N(value, 20))) < 1e-6, (value, s)


def fc(c):
    return lambda u: sum(float(Q(a)) * float(u) ** (len(c) - 1 - i) for i, a in enumerate(c))


def broken(p):
    """The broken line through the points p."""
    def f(u):
        for (a, b), (c, d) in zip(p, p[1:]):
            if a <= u <= c:
                return b + (d - b) * (u - a) / (c - a)
        return None
    return f


def area_(p):
    """Exact signed integral of the broken line."""
    return sum((Q(c - a) * (Q(b) + Q(d)) / 2 for (a, b), (c, d) in zip(p, p[1:])), Q(0))


def smooth(p):
    """A smooth graph with a turning point at every point of p."""
    def f(u):
        for (a, b), (c, d) in zip(p, p[1:]):
            if a <= u <= c:
                return b + (d - b) * (1 - math.cos(math.pi * (u - a) / (c - a))) / 2
        return None
    return f


def fp(p):
    return [(float(a), float(b)) for a, b in p]


def sketch(curves, shades, notes, lo, hi, y, axis=True, height=185):
    """Two or more graphs with shaded pieces and names, no numbers: curves = [(f, colour)], shades = [(f, g, a, b)],
    notes = [(x, y, text)]. 10 units wide, 5 high."""
    X, Y = lambda u: (u - lo) / (hi - lo) * 10, lambda v: (v - y[0]) / (y[1] - y[0]) * 5
    p, o = {}, []
    for j, (f, g, a, b) in enumerate(shades):
        ids = []
        for i, (u, v) in enumerate(between(f, g, a, b, 30)):
            p[f"s{j}_{i}"] = (X(u), Y(v))
            ids.append(f"s{j}_{i}")
        o.append(polygon(*ids, fill=True))
    for j, (f, col) in enumerate(curves):
        ids = []
        for i in range(121):
            u = lo + (hi - lo) * i / 120
            p[f"c{j}_{i}"] = (X(u), Y(f(u)))
            ids.append(f"c{j}_{i}")
        o.append(polygon(*ids, *ids[-2:0:-1], color=col))
    if axis:
        p["x0"], p["x1"], p["xn"] = (-.2, Y(0)), (10.4, Y(0)), (10.75, Y(0))
        o += [seg("x0", "x1"), note("xn", "x")]
    for j, (u, v, s) in enumerate(notes):
        p[f"n{j}"] = (X(u), Y(v))
        o.append(note(f"n{j}", s))
    return geo_fig(p, o, height=height)


OB = ("улбар шар", "цэнхэр"), ("orange", "blue")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хоёр графикийн хоорондох дүрс", "The region between two graphs"),
         ("$x$ бүрт босоо зурвасын өндөр нь дээд муруй хасах доод муруй.", "At each $x$ the vertical strip is as high as the top curve minus the bottom curve."),
         ("Дээд муруйгаас доод муруйг хасаж, хоёр графикийн хоорондох талбайг олох.", "Subtract the bottom curve from the top one to find the area between two graphs."),
         ("$[a; b]$ дээр $f \\ge g$ бол талбай нь $\\int_a^b (f(x) - g(x))\\,dx$.", "If $f \\ge g$ on $[a, b]$, the area is $\\int_a^b (f(x) - g(x))\\,dx$."))

G6 = (-6, 6)
WAVES = [lambda u: 1.4 * math.sin(1.1 * u) - 1.5 + u / 6, lambda u: 1.8 * math.cos(.9 * u) + u / 8, lambda u: 1.3 * math.sin(.8 * u + 1) - 3 - u / 10]


@A.kind("figure", 1, [(0, 3, -2, 4), (1, 2, -4, 3), (2, 5, -3, 1)])
def _(i, k, a, b):
    f = WAVES[i]
    r = k * (b - a)
    g = lambda u: f(u) + k
    same(r, (lambda u: g(u) - f(u), a, b))
    assert max(g(u / 10) for u in range(-60, 61)) < 6 and min(f(u / 10) for u in range(-60, 61)) > -6
    return P(f"Зурагт цэнхэр график нь улбар шар графикийг ${k}$ нэгж дээш шилжүүлсэн график. ${a} \\le x \\le {b}$ үед хоёр графикийн хооронд байгаа, будсан дүрсийн талбайг олоорой.",
             f"In the figure the blue graph is the orange graph moved up by ${k}$ units. Find the area of the shaded region between the two graphs for ${a} \\le x \\le {b}$.",
             n(r), [(n(k), "one-piece", ("Энэ нь нэг зурвасын өндөр. Талбайг олохын тулд өргөнөөр үржүүлнэ.", "That is the height of one strip. Multiply by the width to get the area.")),
                    (n(b - a), "one-piece", ("Энэ нь дүрсийн өргөн. Зурвасын өндрөөр үржүүлнэ.", "That is the width of the region. Multiply by the height of a strip.")),
                    (n(k * (b - a + 1)), "arith", ("Нэгж хэрчмийг биш, босоо шугамыг тоолсноос өргөн нь нэгээр илүү гарчээ.", "The grid lines were counted, not the spaces between them, so the width is one too many."))],
             (f"Зурвас бүрийн өндөр ${k}$, өргөн нь ${b} - {par(a)} = {b-a}$. Талбай ${k} \\cdot {b-a} = {r}$.", f"Every strip has height ${k}$ and the width is ${b} - {par(a)} = {b-a}$. The area is ${k} \\cdot {b-a} = {r}$."),
             ("Янз бүрийн $x$ дээр босоо зурвасын өндөр хэрхэн өөрчлөгдөж байна вэ?", "How does the height of a vertical strip change from one $x$ to another?"),
             [f"Eq({I(k, a, b)}, {r})"], fig=plane(x=G6, y=G6, **two(curve(f, G6, G6), curve(g, G6, G6)), regions=[between(g, f, a, b)]))


@A.kind("direct", 1, [(1, 4, 14, 5, 2), (0, 5, 20, 12, 1), (-2, 2, 9, 6, 3)])
def _(a, b, p, q, c):
    w = b - a
    r = p - q + c * w
    J = lambda f: f"\\int_{{{a}}}^{{{b}}} {f}(x)\\,dx"
    return P(f"${a} \\le x \\le {b}$ үед $f(x) \\ge g(x)$ бөгөөд ${J('f')} = {p}$, ${J('g')} = {q}$. Энэ завсарт $y = f(x)$ ба $y = g(x) - {c}$ графикийн хоорондох талбайг олоорой.",
             f"For ${a} \\le x \\le {b}$ we have $f(x) \\ge g(x)$, ${J('f')} = {p}$ and ${J('g')} = {q}$. Find the area between the graphs of $y = f(x)$ and $y = g(x) - {c}$ on this interval.",
             n(r), [(n(p - q), "arith", (f"Доод график ${c}$ нэгж доошилсныг тооцоогүй байна.", f"The lower graph moved down by ${c}$. That was left out.")),
                    (n(p - q + c), "arith", (f"Зурвас бүр ${c}$-оор өндөрсөнө. Нэмэгдэх талбай нь ${c}$ биш, ${c} \\cdot {w}$.".replace(f"${c}$-оор өндөрсөнө", f"{W(c, 'ins')} өндөрсөнө"), f"Every strip grows by ${c}$. The extra area is ${c} \\cdot {w}$, not ${c}$.")),
                    (n(p - q - c * w), "sign", ("Доод график доошлоход хоёр графикийн хоорондох зай ихэснэ, багасахгүй.", "When the lower graph moves down the gap grows. It does not shrink."))],
             (f"Зурвасын өндөр $f(x) - g(x) + {c}$. Талбай ${p} - {q} + {c} \\cdot {w} = {r}$.", f"The strip has height $f(x) - g(x) + {c}$. The area is ${p} - {q} + {c} \\cdot {w} = {r}$."),
             ("Эхлээд зурвасын шинэ өндрийг бичээрэй.", "First write the new height of a strip."), [f"Eq({p} - {q} + {I(c, a, b)}, {r})"])


@A.kind("stripped-drill", 2, [([1, -2, 0], [-1, 4, 0]), ([1, 1, -3], [0, 1, 1]), ([3, 0, -1], [2, 3, -1])])
def _(lo, hi):
    d = [Q(p) - Q(q) for p, q in zip(hi, lo)]
    up = lambda c: pol(c).lstrip()
    lost = [Q(hi[0]) - lo[0], *[Q(p) + Q(q) for p, q in zip(hi[1:], lo[1:])]]
    r = sorted(sp.solve(pe(d), x))
    assert len(r) == 2 and pe(d).subs(x, (r[0] + r[1]) / 2) > 0
    asc = lambda c: " ".join(pol(c).split())
    return P(f"$y = {pol(lo)}$ ба $y = {pol(hi)}$ муруйнууд битүү дүрс хашина. Энэ дүрсийн $x$ дээрх босоо зурвасын өндрийг $x$-ээр илэрхийлж, хялбарчлаарай. Интегралыг бодох хэрэггүй.",
             f"The curves $y = {pol(lo)}$ and $y = {pol(hi)}$ enclose a region. Write the height of the vertical strip of this region at $x$ in terms of $x$ and simplify. Do not integrate.",
             f"${asc(d)}$", [(f"${asc([-v for v in d])}$", "top-bottom"),
                             (f"${asc(lost)}$", "arith", ("Хасах тэмдэг хаалтын зөвхөн эхний гишүүнд үйлчилжээ.", "The minus sign acted on the first term of the bracket only.")),
                             (f"${asc([Q(p) + Q(q) for p, q in zip(lo, hi)])}$", "arith", ("Хоёр функцийг нэмжээ. Өндөр нь ялгавар.", "The two functions were added. The height is a difference."))],
             (f"Муруйнууд $x = {rat(r[0])}$ ба $x = {rat(r[1])}$ үед огтлолцоно. Энэ хооронд $y = {pol(hi)}$ муруй дээд талд байрлана. Өндөр нь ${pol(hi)} - ({pol(lo)}) = {asc(d)}$.",
              f"The curves meet at $x = {rat(r[0])}$ and $x = {rat(r[1])}$. Between them $y = {pol(hi)}$ is on top. The height is ${pol(hi)} - ({pol(lo)}) = {asc(d)}$."),
             ("Огтлолцлын хоёр цэгийн хооронд нэг $x$ авч, аль муруй дээд талд байгааг шалгаарай.", "Take one $x$ between the two crossings and check which curve is on top."),
             [f"Eq(expand(({pe(hi)}) - ({pe(lo)}) - ({pe(d)})), 0)", f"({pe(d)}).subs(x, {(r[0]+r[1])/2}) > 0"])


@A.kind("recall", 2, [("3f(x) - 4", "3g(x) - 4", 7, 21, [(7, "unch"), (17, "shift"), (63, "sq")], "y"), ("-2f(x)", "-2g(x)", 5, 10, [(-10, "neg"), (5, "unch"), (20, "sq")], "m"), ("f(2x)", "g(2x)", 12, 6, [(24, "wide"), (12, "unch"), (3, "sq")], "x")])
def _(f, g, s, r, wr, mode):
    FB = {"unch": ("Графикууд өөрчлөгдсөн. Зурвасын өндөр эсвэл өргөн хэвээр үлдээгүй.", "The graphs have changed. Either the heights or the widths of the strips are different now."),
          "shift": ("Хоёр график хамт шилжихэд хоорондох зай өөрчлөгдөхгүй. $4$-ийг хасахгүй.", "When both graphs move together the gap does not change. The $4$ is not subtracted."),
          "sq": ("Дүрс зөвхөн нэг чиглэлд өөрчлөгдсөн. Үржүүлэгчийг хоёр удаа хэрэглэжээ.", "The region changes in one direction only. The factor was used twice."),
          "neg": ("Талбай сөрөг байж болохгүй. Графикууд тэнхлэгийн нөгөө талд гарч, дээд доод нь солигдоно.", "An area cannot be negative. The graphs turn over, so top and bottom swap."),
          "wide": ("$f(2x)$ график $x$ тэнхлэгийн дагуу $2$ дахин нарийсна, өргөсөхгүй.", "The graph of $f(2x)$ is squeezed to half its width. It does not become wider.")}
    ex = {"y": (f"Зурвасын өндөр $3f(x) - 4 - (3g(x) - 4) = 3(f(x) - g(x))$ болж $3$ дахин ихэснэ. Талбай $3 \\cdot {s} = {r}$.", f"The height of a strip becomes $3f(x) - 4 - (3g(x) - 4) = 3(f(x) - g(x))$, $3$ times as much. The area is $3 \\cdot {s} = {r}$."),
          "m": (f"Графикууд тэнхлэгийн нөгөө талд гарч, зурвасын өндөр $2$ дахин ихэснэ. Талбай $2 \\cdot {s} = {r}$.", f"The graphs turn over the axis and every strip becomes $2$ times as high. The area is $2 \\cdot {s} = {r}$."),
          "x": (f"Зурвасуудын өндөр хэвээр, харин дүрсийн өргөн $2$ дахин багасна. Талбай ${s} \\div 2 = {r}$.", f"The strips keep their heights but the region is only half as wide. The area is ${s} \\div 2 = {r}$.")}[mode]
    chk = {"y": f"Eq(3*{s}, {r})", "m": f"Eq(Abs(-2)*{s}, {r})", "x": f"Eq(Rational({s}, 2), {r})"}[mode]
    # a test pair: f = 6u - u^2, g = 0 scaled so that the area is s
    k = Q(s, 36)
    ff = lambda u: float(k) * (6 * u - u * u)
    same(r, {"y": (lambda u: 3 * ff(u), 0, 6), "m": (lambda u: -2 * ff(u), 0, 6), "x": (lambda u: ff(2 * u), 0, 3)}[mode])
    return P(f"$y = f(x)$ ба $y = g(x)$ графикуудаар хашигдсан дүрсийн талбай ${s}$. $y = {f}$ ба $y = {g}$ графикуудаар хашигдсан дүрсийн талбайг олоорой.",
             f"The region enclosed by the graphs of $y = f(x)$ and $y = g(x)$ has area ${s}$. Find the area of the region enclosed by the graphs of $y = {f}$ and $y = {g}$.",
             n(r), [(n(v), "arith", FB[k_]) for v, k_ in wr], ex,
             ("Зурвасын өндөр, өргөн хоёрын аль нь, хэд дахин өөрчлөгдсөн бэ?", "Does the height or the width of a strip change, and by what factor?"), [chk])


@A.kind("figure", 2, [(4, 3, 2), (6, 2, 5), (3, 5, -1)])
def _(s1, s3, tot):
    s2 = s1 + s3 - tot
    assert s2 > 0
    ar = [s1, s2, s3]
    ws = [math.sqrt(v) for v in ar]  # widths like the roots of the areas: the three humps then join smoothly
    xs = [1.0]
    for w in ws:
        xs.append(xs[-1] + w)
    end = xs[-1] + .8

    def gap(u):
        for i, (a, b) in enumerate(zip(xs, xs[1:])):
            if a <= u <= b:
                return (-1) ** i * ar[i] * math.pi / (2 * ws[i]) * math.sin(math.pi * (u - a) / ws[i])
        a, s = (xs[0], 1) if u < xs[0] else (xs[-1], -1)
        return s * math.pi ** 2 / 2 * (u - a) * .6
    g = lambda u: 5.2 + .25 * u
    f = lambda u: g(u) + gap(u)
    for v, a, b in zip(ar, xs, xs[1:]):
        same(v, (gap, a, b))
    hi = max(f(xs[0] + i * (xs[-1] - xs[0]) / 200) for i in range(201)) + .8
    nt = [(u, -.75, k) for u, k in zip(xs, "abcd")] + [((a + b) / 2, g((a + b) / 2) + (-1) ** i * .42 * abs(gap((a + b) / 2)), k) for i, (a, b, k) in enumerate(zip(xs, xs[1:], ("S₁", "S₂", "S₃")))]
    pic = sketch([(f, "accent"), (g, "blue")], [(f, g, a, b) for a, b in zip(xs, xs[1:])], nt, .4, end, (-1.2, hi))
    J = "\\int_a^d (f(x) - g(x))\\,dx"
    return P(f"Зурагт улбар шар нь $y = f(x)$, цэнхэр нь $y = g(x)$ график. Графикууд $x$ нь $a$, $b$, $c$, $d$ байх цэгүүдэд огтлолцож, $S_1$, $S_2$, $S_3$ талбайтай гурван дүрс хашина. $S_1 = {s1}$, $S_3 = {s3}$, ${J} = {tot}$ бол $S_2$-ыг олоорой.",
             f"In the figure the graph of $y = f(x)$ is orange and that of $y = g(x)$ is blue. They meet where $x$ is $a$, $b$, $c$, $d$ and enclose three regions with areas $S_1$, $S_2$, $S_3$. Given $S_1 = {s1}$, $S_3 = {s3}$ and ${J} = {tot}$, find $S_2$.",
             n(s2), [(n(-s2), "signed", ("$S_2$ бол талбай, тиймээс эерэг. Интегралд л хасах тэмдэгтэй орно.", "$S_2$ is an area, so it is positive. Only in the integral does it count with a minus.")),
                     (n(s1 + s3 + tot), "sign", ("$S_1 + S_3$ нийлбэрээс интегралын утгыг хасах ёстой, нэмэхгүй.", "The value of the integral is subtracted from $S_1 + S_3$, not added.")),
                     (n(s1 + s3), "arith", ("Интегралын өгсөн утгыг ашиглаагүй байна.", "The given value of the integral was not used."))],
             (f"$b < x < c$ үед $f < g$ тул тэнд интеграл нь $-S_2$. ${s1} - S_2 + {s3} = {tot}$, $S_2 = {s2}$.", f"For $b < x < c$ we have $f < g$, so there the integral is $-S_2$. ${s1} - S_2 + {s3} = {tot}$, $S_2 = {s2}$."),
             ("Гурван дүрсийн аль нь интегралд сөрөг тэмдэгтэй орох вэ?", "In the integral, does each of the three regions count with a plus or a minus?"), [f"Eq({s1} - {s2} + {s3}, {tot})"], fig=pic)


@A.kind("figure", 2, [(4, 1), (2, 1), (6, -1)])
def _(p, s):
    c = [s, -s * p, 0]
    r = Q(p ** 3, 3)
    f = fc(c)
    same(r, (lambda u: 2 * f(u), 0, p))
    X, Y = ((-2, 6), (-6, 6)) if p < 6 else ((-2, 8), (-2, 10))
    return P(f"Зурагт $y = {pol(c)}$ параболыг үзүүлжээ. Түүнийг $x$ тэнхлэгийн хувьд тэгш хэмээр хувиргав. Анхны ба шинэ параболоор хашигдсан дүрсийн талбайг олоорой.",
             f"The figure shows the parabola $y = {pol(c)}$. It is reflected in the $x$-axis. Find the area of the region enclosed by the old and the new parabola.",
             n(r), [(n(r / 2), "one-piece", ("Энэ нь тэнхлэгийн зөвхөн нэг талын хэсэг. Нөгөө талд яг ийм талбай бий.", "That is the part on one side of the axis only. There is just as much on the other side.")),
                    (n(0), "signed", ("Хоёр функцийг нэмбэл тэг гарна. Дээдээс доодыг хасах ёстой.", "Adding the two functions gives zero. Subtract the bottom from the top.")),
                    (n(Q(p ** 3, 2)), "arith", ("Энэ нь дүрсийг багтаасан тэгш өнцөгтийн талбай.", "That is the area of the rectangle around the region."))],
             (f"Тэнхлэгийн нэг талд $\\int_0^{{{p}}} ({pol([-1, p, 0])})\\,dx = {rat(r/2)}$. Тэгш хэмээр хоёр дахин: ${rat(r)}$.", f"On one side of the axis $\\int_0^{{{p}}} ({pol([-1, p, 0])})\\,dx = {rat(r/2)}$. By symmetry the whole is twice that: ${rat(r)}$."),
             ("$x$ тэнхлэг дүрсийг тэнцүү хоёр хэсэгт хуваана.", "The $x$-axis cuts the region into two equal parts."), [f"Eq(2*{I(f'{p}*x - x**2', 0, p)}, {S(r)})"], fig=plane(x=X, y=Y, paths=curve(f, X, Y)))


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Хязгаар ба хуваалт", "Walls and splits"),
         ("Дүрсийн хана нь графикуудын огтлолцол. Дээд муруй солигдох цэгт хуваана.", "The walls of a region are the crossings of the graphs. Split where the top changes."),
         ("Дүрсийн хязгаарыг огтлолцлоос олж, шаардлагатай бол хэсэгчлэн хувааж талбайг олох.", "Find the walls of a region from the crossings, split it where needed, and find its area."),
         ("$f(x) = g(x)$ тэгшитгэл ханыг, завсар дахь нэг туршилтын цэг дээд муруйг заана.", "The equation $f(x) = g(x)$ gives the walls and one test point between them shows which graph is on top."))


@B.kind("multi-step", 2, [(1, 2), (2, 4), (3, 4)])
def _(k, m):
    p1 = Q(k ** 3, 6)
    sig = Q(m ** 3, 3) - Q(k * m * m, 2)
    p2 = sig + p1
    r = p1 + p2
    same(r, (lambda u: k * u - u * u, 0, k), (lambda u: u * u - k * u, k, m))
    l = lin(k, 0)
    return P(f"$0 \\le x \\le {m}$ үед $y = x^2$ ба $y = {l}$ графикийн хооронд байгаа нийт талбайг олоорой.", f"Find the total area between the graphs of $y = x^2$ and $y = {l}$ for $0 \\le x \\le {m}$.",
             n(r), [(n(abs(sig)), "signed", (f"Графикууд $x = {k}$ үед байраа солино. Хоёр хэсгийн интеграл хоорондоо хорогджээ.", f"The graphs swap places at $x = {k}$. The integrals of the two parts cancelled each other.")), (n(p1), "one-piece", (f"Энэ нь зөвхөн $x = {k}$ хүртэлх хэсэг.", f"That is only the part up to $x = {k}$.")), (n(p2), "one-piece", (f"Энэ нь зөвхөн $x = {k}$ цэгээс хойшхи хэсэг.", f"That is only the part after $x = {k}$."))],
             (f"$x^2 = {l}$ тул $x = 0$, $x = {k}$. $\\int_0^{{{k}}} ({l} - x^2)\\,dx = {rat(p1)}$, $\\int_{{{k}}}^{{{m}}} (x^2 - {l})\\,dx = {rat(p2)}$. Нийт ${rat(r)}$.",
              f"$x^2 = {l}$ gives $x = 0$, $x = {k}$. $\\int_0^{{{k}}} ({l} - x^2)\\,dx = {rat(p1)}$, $\\int_{{{k}}}^{{{m}}} (x^2 - {l})\\,dx = {rat(p2)}$. In all ${rat(r)}$."),
             ("Графикууд өгсөн завсрын дотор огтлолцох эсэхийг шалгаарай.", "Check whether the graphs cross inside the given interval."),
             [f"Eq({I(f'{k}*x - x**2', 0, k)} + {I(f'x**2 - {k}*x', k, m)}, {S(r)})"])


@B.kind("figure", 3, [(6, 1), (12, 2), (20, 3)])
def _(c, _i):
    r = {6: 2, 12: 3, 20: 4}[c]
    half = Q(c * r) - Q(r ** 3, 3) - Q(r * r, 2)
    a = 2 * half
    same(a, (lambda u: c - u * u - abs(u), -r, 0), (lambda u: c - u * u - abs(u), 0, r))
    X, Y, st = ((-6, 6), (-4, 8), {}) if c == 6 else ((-6, 6), (-3, 12), dict(yStep=3)) if c == 12 else ((-6, 6), (-5, 20), dict(yStep=5))
    f, g = (lambda u: c - u * u), abs
    return P(f"Зурагт $y = {c} - x^2$ парабол улбар шар, $y = |x|$ график цэнхэр өнгөтэй. Тэдгээрээр хашигдсан дүрсийн талбайг олоорой.", f"In the figure the parabola $y = {c} - x^2$ is orange and the graph of $y = |x|$ is blue. Find the area of the region they enclose.",
             n(a), [(n(half), "one-piece", ("Энэ нь $y$ тэнхлэгийн зөвхөн баруун талын хэсэг.", "That is only the part to the right of the $y$-axis.")),
                    (n(Q(2 * c * r) - Q(2 * r ** 3, 3)), "arith", ("Параболын доорх бүх талбайгаас $y = |x|$ графикийн доорхыг хасаагүй байна.", "The area under $y = |x|$ was not taken away from the area under the parabola.")),
                    (n(Q(r * r)), "arith", ("Энэ нь $y = |x|$ графикийн доорх хоёр гурвалжны талбай.", "That is the area of the two triangles under $y = |x|$."))],
             (f"$x \\ge 0$ үед ${c} - x^2 = x$, эндээс $x = {r}$. Баруун хагас нь $\\int_0^{{{r}}} ({c} - x^2 - x)\\,dx = {rat(half)}$. Тэгш хэмээр нийт ${rat(a)}$.", f"For $x \\ge 0$, ${c} - x^2 = x$ gives $x = {r}$. The right half is $\\int_0^{{{r}}} ({c} - x^2 - x)\\,dx = {rat(half)}$. By symmetry the whole is ${rat(a)}$."),
             ("Хоёр график хоёулаа $y$ тэнхлэгийн хувьд тэгш хэмтэй.", "Both graphs are symmetric about the $y$-axis."), [f"Eq(2*{I(f'{c} - x**2 - x', 0, r)}, {S(a)})", f"Eq({c} - {r}**2, {r})"],
             fig=plane(x=X, y=Y, **two(curve(f, X, Y), curve(g, X, Y, 120)), **st))


@B.kind("figure", 3, [(4, 1, 4), (9, 1, 9), (4, 1, 16)])
def _(p, q, k):
    u, v = int(sp.sqrt(Q(k, p))), int(sp.sqrt(Q(k, q)))
    b = int(sp.sqrt(Q(p, q)))
    e = Q(p - q, 1) * u * u / 2
    f2 = Q(q) * (v * v - u * u) / 2
    assert e == f2
    r = k * sp.log(b)
    same(r, (lambda s: (p - q) * s, 0, u), (lambda s: k / s - q * s, u, v))
    X, Y = (0, 6), (0, 10)
    reg = [(0, 0), *[(round(u + (v - u) * i / 40, 4), round(k / (u + (v - u) * i / 40), 4)) for i in range(41)]]
    return P(f"Зурагт $x > 0$ үеийн $y = \\frac{{{k}}}{{x}}$ муруй ба $y = {lin(p, 0)}$, $y = {lin(q, 0)}$ шулуунууд дүрс хашжээ. Будсан талбайг олоорой. Хариуг $a\\ln {b}$ хэлбэрээр бичээрэй, энд $a$ нь бүхэл тоо.",
             f"In the figure the curve $y = \\frac{{{k}}}{{x}}$ for $x > 0$ and the lines $y = {lin(p, 0)}$, $y = {lin(q, 0)}$ enclose a region. Find the shaded area. Write the answer in the form $a\\ln {b}$, where $a$ is a whole number.",
             f"${k}\\ln {b}$", [(f"${2*k}\\ln {b}$", "arith", (f"$\\ln {v} - \\ln {u} = \\ln {b}$, харин $\\ln {b*b}$ биш.", f"$\\ln {v} - \\ln {u} = \\ln {b}$, not $\\ln {b*b}$.")),
                                (f"${k}\\ln {b} - {rat(e)}$", "one-piece", (f"Энэ нь зөвхөн $x = {u}$ цэгээс баруун тийшхи хэсэг.", f"That is only the part to the right of $x = {u}$.")),
                                (f"${k}\\ln {b} + {rat(e)}$", "arith", (f"$x = {u}$ цэгээс баруун тийш $y = {lin(q, 0)}$ шулууны доорх талбайг хасаагүй байна.", f"To the right of $x = {u}$ the area under the line $y = {lin(q, 0)}$ was not taken away."))],
             (f"Муруй шулуунуудыг $x = {u}$ ба $x = {v}$ үед огтолно. $\\int_0^{{{u}}} {lin(p-q, 0)}\\,dx = {rat(e)}$, $\\int_{{{u}}}^{{{v}}} \\left(\\frac{{{k}}}{{x}} - {lin(q, 0)}\\right)dx = {k}\\ln {b} - {rat(f2)}$. Нийлбэр нь ${k}\\ln {b}$.",
              f"The curve meets the lines at $x = {u}$ and $x = {v}$. $\\int_0^{{{u}}} {lin(p-q, 0)}\\,dx = {rat(e)}$, $\\int_{{{u}}}^{{{v}}} \\left(\\frac{{{k}}}{{x}} - {lin(q, 0)}\\right)dx = {k}\\ln {b} - {rat(f2)}$. The sum is ${k}\\ln {b}$."),
             ("Дүрсийн дээд хил нь нэг цэг дээр шулуунаас муруй болж солигдоно.", "At one point the upper edge changes from a line to the curve."),
             [f"Eq(simplify({I(f'{p-q}*x', 0, u)} + {k}*log({v}) - {k}*log({u}) - {I(f'{q}*x', u, v)} - {k}*log({b})), 0)"],
             fig=plane(x=X, y=Y, lines=[(p, 0), (q, 0)], paths=curve(lambda s: k / s if s else None, X, Y, 160), blue=[0], regions=[reg]))


@B.kind("reverse", 3, [(0, 2, 8, [2, 4, 6]), (1, 9, 27, [9, 3, 81]), (2, 3, 9, [3, 27, 6])])
def _(i, m, r, wr):
    e = [("y = x^2", "y = kx"), ("y = x^2", "y = k"), ("y = kx^2", "y = x")][i]
    ar = [lambda k: Q(k) ** 3 / 6, lambda k: Q(4, 3) * sp.sqrt(k) ** 3, lambda k: 1 / (6 * Q(k) ** 2)][i]
    q = sp.simplify(ar(m) / ar(1))
    assert q in (r, Q(1, r))
    same(ar(m), [(lambda u: m * u - u * u, 0, m), (lambda u: m - u * u, -sp.sqrt(m), sp.sqrt(m)), (lambda u: u - m * u * u, 0, Q(1, m))][i])
    dn = i == 2
    w = [("өргөн нь $k$, хамгийн их өндөр нь $\\frac{k^2}{4}$", "width $k$ and greatest height $\\frac{k^2}{4}$"), ("өргөн нь $2\\sqrt{k}$, хамгийн их өндөр нь $k$", "width $2\\sqrt{k}$ and greatest height $k$"), ("өргөн нь $\\frac{1}{k}$, хамгийн их өндөр нь $\\frac{1}{4k}$", "width $\\frac{1}{k}$ and greatest height $\\frac{1}{4k}$")][i]
    form = ["\\frac{k^3}{6}", "\\frac{4}{3}k\\sqrt{k}", "\\frac{1}{6k^2}"][i]
    fb = [[("Талбай $k$-тай шууд пропорциональ биш. $k = 1$ ба $k = 2$ үед талбайг олж жишээрэй.", "The area is not proportional to $k$. Work it out for $k = 1$ and $k = 2$."), ("Энэ нь зөвхөн өндрийн өөрчлөлт. Өргөн нь ч ихэснэ.", "That is the change of the height only. The width grows as well."), ("$2 \\cdot 3$ биш, $2^3$ гарна. Талбай $k^3$-тай пропорциональ.", "It is $2^3$, not $2 \\cdot 3$. The area is proportional to $k^3$.")],
          [("Энэ нь зөвхөн өндрийн өөрчлөлт. Өргөн нь ч ихэснэ.", "That is the change of the height only. The width grows as well."), ("Энэ нь зөвхөн өргөний өөрчлөлт. Өндөр нь ч ихэснэ.", "That is the change of the width only. The height grows as well."), ("Өргөн $9$ биш, $\\sqrt{9} = 3$ дахин ихэснэ.", "The width grows $\\sqrt{9} = 3$ times, not $9$ times.")],
          [("Энэ нь зөвхөн өргөний өөрчлөлт. Өндөр нь ч багасна.", "That is the change of the width only. The height gets smaller as well."), ("Талбай $\\frac{1}{k^3}$-тэй биш, $\\frac{1}{k^2}$-тэй пропорциональ.", "The area is proportional to $\\frac{1}{k^2}$, not to $\\frac{1}{k^3}$."), ("$3 \\cdot 2$ биш, $3^2$ гарна.", "It is $3^2$, not $3 \\cdot 2$.")]][i]
    return P(f"$k > 0$ бөгөөд $S$ нь ${e[0]}$ ба ${e[1]}$ графикуудаар хашигдсан дүрсийн талбай. $k$-г ${m}$ дахин ихэсгэвэл $S$ хэд дахин {'багасах' if dn else 'ихсэх'} вэ?", f"Here $k > 0$ and $S$ is the area enclosed by the graphs of ${e[0]}$ and ${e[1]}$. If $k$ is made ${m}$ times as large, how many times {'smaller' if dn else 'larger'} does $S$ become?",
             n(r), [(n(v), "arith", b) for v, b in zip(wr, fb)],
             (f"$S = {form}$. Дүрсийн {w[0]}. $k$-г ${m}$ дахин ихэсгэхэд $S$ нь ${r}$ дахин {'багасна' if dn else 'ихэснэ'}.", f"$S = {form}$. The region has {w[1]}. Making $k$ ${m}$ times as large makes $S$ ${r}$ times {'smaller' if dn else 'larger'}."),
             ("$S$-ийг $k$-гаар илэрхийлээрэй.", "Write $S$ in terms of $k$."), [f"Eq({q if not dn else 1/q}, {r})", [f"Eq({I('2*x - x**2', 0, 2)}/{I('x - x**2', 0, 1)}, 8)", f"Eq({I('9 - x**2', -3, 3)}/{I('1 - x**2', -1, 1)}, 27)", f"Eq({I('x - x**2', 0, 1)}/{I('x - 3*x**2', 0, 'Rational(1,3)')}, 9)"][i]])


@B.kind("modelling", 2, [(20, (30, 50, 60, 40, 20), (0, 10, 25, 15, 0)), (10, (24, 40, 46, 38, 22), (0, 12, 18, 10, 0)), (50, (80, 120, 150, 110, 60), (0, 0, 40, 30, 0))])
def _(d, o, s):
    assert all(a > b for a, b in zip(o, s))
    so, si = sum(o), sum(s)
    r = d * (so - si)
    T = lambda a, b, c: table([a, *[f"${i}$" for i in range(1, 6)]], [[b, *map(n, o)], [c, *map(n, s)]])
    return P(f"Аралтай нуурыг ${d}$ м өргөнтэй $5$ зэрэгцээ зурваст хуваав. Зурвас бүрийн дундуур нуур ба арлын уртыг хэмжсэн дүн хүснэгтэд байна (м). Зурвас бүрийг тэгш өнцөгт гэж үзээд усны гадаргын талбайг м²-ээр олоорой.{T('Зурвас', 'Нуур', 'Арал')}",
             f"A lake with an island is cut into $5$ parallel strips, each ${d}$ m wide. The table gives, in metres, the lengths of the lake and of the island along the middle of each strip. Treat every strip as a rectangle and estimate the area of the water surface in m².{T('Strip', 'Lake', 'Island')}",
             f"${big(r)}$", [(f"${big(d*so)}$", "arith", ("Арлын талбайг хасаагүй байна.", "The island was not taken away.")), (n(so - si), "arith", ("Зурвасын өргөнөөр үржүүлээгүй байна.", "This was not multiplied by the width of a strip.")), (f"${big(d*(so+si))}$", "sign", ("Арлын талбайг нэмжээ. Тэнд ус байхгүй.", "The island was added. There is no water there."))],
             (f"Усны зурвасуудын уртын нийлбэр ${so} - {si} = {so-si}$. Талбай ${d} \\cdot {so-si} = {big(r)}$ м².", f"The water strips have lengths that add to ${so} - {si} = {so-si}$. The area is ${d} \\cdot {so-si} = {big(r)}$ m²."),
             ("Зурвас бүрт усны урт нь нуурынхаас арлынхыг хассан ялгавар.", "In each strip the length of water is the lake minus the island."), [f"Eq({d}*({'+'.join(f'({a}-{b})' for a, b in zip(o, s))}), {r})"])


@B.kind("figure", 3, [([Q(1, 4), 0, 2], [0, Q(1, 2), 0], 4, 6, 10), ([Q(-1, 3), 0, 8], [Q(1, 9), 0, 0], 3, 4, 8), ([Q(1, 4), 0, 0], [0, Q(-1, 2), 7], 2, 4, 8)])
def _(f, g, a, hi, ym):
    ff, gg = fc(f), fc(g)
    u, v = ff(a), gg(a)
    r = abs(Q(u).limit_denominator(100) - Q(v).limit_denominator(100))
    assert all((ff(hi * i / 50) - gg(hi * i / 50)) * (u - v) > 0 for i in range(51))
    u, v = Q(u).limit_denominator(100), Q(v).limit_denominator(100)
    A_ = lambda s: mpmath.quad(lambda w: abs(ff(w) - gg(w)), [0, s])
    assert abs((A_(a + 1e-3) - A_(a - 1e-3)) / 2e-3 - r) < 1e-4
    X, Y = (0, hi), (0, ym)
    top = "улбар шар" if u > v else "цэнхэр"
    tope = "orange" if u > v else "blue"
    return P(f"Зурагт улбар шар нь $y = f(x)$, цэнхэр нь $y = g(x)$ график. $A(x)$ нь $0$-ээс $x$ хүртэлх завсарт хоёр графикийн хоорондох талбай. $A'({a})$-ийг зургаас олоорой.",
             f"In the figure the graph of $y = f(x)$ is orange and that of $y = g(x)$ is blue. $A(x)$ is the area between the two graphs from $0$ to $x$. Find $A'({a})$ from the figure.",
             n(r), [(n(max(u, v)), "arith", ("Энэ нь дээд графикийн утга. Доод графикийнхыг хасах ёстой.", "That is the value of the upper graph. Subtract the lower one.")), (n(u + v), "arith", ("Хоёр утгыг нэмжээ. Зурвасын өндөр нь ялгавар.", "The two values were added. The strip is as high as their difference.")), (n(min(u, v)), "arith", ("Энэ нь доод графикийн утга.", "That is the value of the lower graph.")), (n(r * a), "arith", ("Энэ нь нэг тэгш өнцөгтийн талбай. Уламжлал нь зөвхөн зурвасын өндөр.", "That is the area of a rectangle. The derivative is only the height of the strip."))],
             (f"$A(x)$ нь зурвасын өндрийн хурдаар өсдөг. $x = {a}$ үед {top} график дээд талд байрлана: $A'({a}) = {rat(max(u, v))} - {rat(min(u, v))} = {rat(r)}$.", f"$A(x)$ grows at a rate equal to the height of the strip. At $x = {a}$ the {tope} graph is on top: $A'({a}) = {rat(max(u, v))} - {rat(min(u, v))} = {rat(r)}$."),
             ("$x$ бага зэрэг ихсэхэд талбайд ямар өндөртэй зурвас нэмэгдэх вэ?", "When $x$ grows a little, how high is the strip that is added to the area?"),
             [f"Eq(Abs(({pe(f)}).subs(x, {a}) - ({pe(g)}).subs(x, {a})), {S(r)})"], fig=plane(x=X, y=Y, **two(curve(ff, X, Y), curve(gg, X, Y)), points=[(a, float(u)), (a, float(v))]))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Шилжилт ба нийт туулсан зам", "Displacement and total distance"),
         ("$t$ секундээр, зам метрээр, хурд м/с-ээр хэмжигдэнэ.", "Time $t$ is in seconds, distance in metres and velocity in m/s."),
         ("Хурднаас шилжилт ба туулсан замыг олж, аль нь асуугдсаныг ялгах.", "Find displacement and total distance from a velocity, and tell which one is asked for."),
         ("$\\int_a^b v\\,dt$ нь шилжилт, $\\int_a^b |v|\\,dt$ нь нийт туулсан зам.", "$\\int_a^b v\\,dt$ is the displacement and $\\int_a^b |v|\\,dt$ the total distance."))


@C.kind("stripped-drill", 1, [(0, 2, 5, (1, -1, 1)), (1, 3, 5, (-1, 1, -1)), (2, 2, 5, (1, 1, -1))])
def _(i, a, b, r):
    v = [lambda u: .55 * (u - 2) * (u - 5), lambda u: -.7 * (u - 3) * (u - 5), lambda u: -.22 * (u - 2) ** 2 * (u - 5)][i]
    for k, (p, q) in zip(r, [(0, a), (a, b), (b, 7)]):
        assert all(k * v(p + (q - p) * j / 20) > 0 for j in range(1, 20))
    J = lambda p, q: f"\\int_{{{p}}}^{{{q}}} v\\,dt"
    T = lambda s: "$(" + ",\\ ".join(map(str, s)) + ")$"
    X, Y = (0, 7), (-6, 6)
    neg = tuple(-k for k in r)
    third = (1, -1, 1) if i == 2 else (1, 1, -1)
    return P(f"Зурагт цэгийн $v(t)$ хурдны графикийг үзүүлжээ. $0 \\le t \\le 7$ үеийн нийт туулсан замыг $p\\cdot{J(0, a)} + q\\cdot{J(a, b)} + r\\cdot{J(b, 7)}$ гэж бичнэ. $p$, $q$, $r$ нь $1$ эсвэл $-1$. $(p,\\ q,\\ r)$-ийг олоорой.",
             f"The figure shows the velocity $v(t)$ of a point. The total distance travelled for $0 \\le t \\le 7$ is written as $p\\cdot{J(0, a)} + q\\cdot{J(a, b)} + r\\cdot{J(b, 7)}$, where $p$, $q$, $r$ are $1$ or $-1$. Find $(p,\\ q,\\ r)$.",
             T(r), [(T((1, 1, 1)), "displacement", ("Ингэвэл шилжилт гарна. Хурд сөрөг байх хэсгийн интеграл $-1$-ээр үржигдэнэ.", "That gives the displacement. An integral over a part with negative velocity needs the factor $-1$.")),
                    (T(neg), "sign", ("Ингэвэл сөрөг тоо гарна. Тэмдгүүд бүгд эсрэг байна.", "That gives a negative number. Every sign is reversed.")),
                    (T(third), "signed", ("Хэсэг бүрт график тэнхлэгийн аль талд байгааг дахин хараарай.", "Look again at each part: is the graph above or below the axis?"))],
             ("График тэнхлэгийн дээр байх хэсэгт интеграл эерэг тул $1$-ээр, доор байх хэсэгт сөрөг тул $-1$-ээр үржүүлнэ" + (". $t = 2$ үед хурд тэг болох ч тэмдгээ солихгүй" if i == 2 else "") + f": {T(r)}.",
              "Where the graph is above the axis the integral is positive and gets $1$. Where it is below, the integral is negative and gets $-1$" + (". At $t = 2$ the velocity is zero but does not change sign" if i == 2 else "") + f": {T(r)}."),
             ("Хэсэг бүрийн үржвэр эерэг гарах ёстой.", "Each of the three products must come out positive."),
             [f"{k}*({['(t-2)*(t-5)', '-(t-3)*(t-5)', '-(t-2)**2*(t-5)'][i]}).subs(t, {m}) > 0" for k, m in zip(r, (Q(a, 2), Q(a + b, 2), 6))], fig=plane(x=X, y=Y, paths=curve(v, X, Y), xLabel="t", yLabel="v"))


@C.kind("figure", 2, [([(0, 1), (2, 5), (5, -2), (8, 3)],), ([(0, 4), (3, -3), (5, 0), (8, -4)],), ([(0, -2), (1, 3), (4, -5), (8, 2)],)])
def _(p):
    d = [abs(b[1] - a[1]) for a, b in zip(p, p[1:])]
    r, disp, ran = sum(d), p[-1][1] - p[0][1], max(q[1] for q in p) - min(q[1] for q in p)
    f = smooth(p)
    N = 4000
    assert abs(sum(abs(f(8 * (i + 1) / N) - f(8 * i / N)) for i in range(N)) - r) < 1e-3
    X, Y = (0, 8), (-6, 6)
    return P("Зурагт шулуунаар хөдлөх цэгийн координат $s(t)$-ийн графикийг үзүүлжээ. $v(t)$ нь түүний хурд бол $\\int_0^8 |v(t)|\\,dt$ хэдтэй тэнцүү вэ?", "The figure shows the graph of the coordinate $s(t)$ of a point moving along a line. Its velocity is $v(t)$. Find $\\int_0^8 |v(t)|\\,dt$.",
             n(r), [(n(disp), "displacement", (f"Энэ нь $s(8) - s(0)$, өөрөөр хэлбэл $\\int_0^8 v(t)\\,dt$. Модультай интеграл нийт туулсан замыг өгнө.", f"That is $s(8) - s(0)$, which is $\\int_0^8 v(t)\\,dt$. With the modulus the integral gives the total distance.")),
                    (n(ran), "arith", ("Энэ нь хамгийн их ба хамгийн бага координатын зөрүү. Цэг хэд хэдэн удаа буцсан.", "That is the difference between the greatest and the least coordinate. The point turned round more than once.")),
                    (n(r - d[-1]), "one-piece", ("Сүүлчийн хэсгийн замыг орхижээ.", "The last leg was left out.")), (n(r - d[0]), "one-piece", ("Эхний хэсгийн замыг орхижээ.", "The first leg was left out."))],
             (f"Интеграл нь нийт туулсан зам. Эргэх цэгүүдийн хооронд ${' + '.join(map(str, d))} = {r}$.", f"The integral is the total distance. Between the turning points it is ${' + '.join(map(str, d))} = {r}$."),
             ("Энэ интеграл хөдөлгөөний ямар хэмжигдэхүүн бэ? Түүнийг $s(t)$-ийн графикаас шууд унших боломжтой.", "What quantity of the motion is this integral? It can be read straight from the graph of $s(t)$."),
             [f"Eq({'+'.join(f'Abs({b[1]}-({a[1]}))' for a, b in zip(p, p[1:]))}, {r})"], fig=plane(x=X, y=Y, paths=curve(f, X, Y, 160), points=[(float(a), float(b)) for a, b in p], xLabel="t", yLabel="s"))


@C.kind("reverse", 2, [(4, 20, 10), (-6, 14, 8), (5, 11, 6)])
def _(d, l, T):
    b = Q(l - d, 2)
    fw = Q(l + d, 2)
    assert b > 0 and fw > 0
    return P(f"Цэг шулуунаар заримдаа урагш, заримдаа ухарч хөдлөв. $v(t)$ нь түүний хурд бөгөөд $\\int_0^{{{T}}} v(t)\\,dt = {d}$, $\\int_0^{{{T}}} |v(t)|\\,dt = {l}$. Цэг нийт хэдэн метр ухарсан бэ?",
             f"A point moves along a line, sometimes forwards and sometimes backwards. Its velocity is $v(t)$, with $\\int_0^{{{T}}} v(t)\\,dt = {d}$ and $\\int_0^{{{T}}} |v(t)|\\,dt = {l}$. How many metres did it move backwards in all?",
             n(b), [(n(fw), "sign", ("Энэ нь урагш явсан зам.", "That is the distance travelled forwards.")), (n(l - d), "arith", ("Энэ нь ухарсан замаас хоёр дахин их. $2$-т хуваах ёстой.", "That is twice the distance travelled backwards. Divide by $2$.")), (n(abs(d)), "displacement", ("Энэ нь эхлэл ба төгсгөлийн хоорондох зай.", "That is the distance between the start and the end.")), (n(l), "arith", ("Энэ нь нийт туулсан зам.", "That is the total distance."))],
             (f"Урагш $a$, хойш $b$ метр явсан гэе. $a - b = {d}$, $a + b = {l}$. Хасвал $2b = {l-d}$, $b = {b}$.", f"Let it go $a$ metres forwards and $b$ metres backwards. $a - b = {d}$, $a + b = {l}$. Subtracting gives $2b = {l-d}$, $b = {b}$."),
             ("Урагш ба хойш явсан замыг үсгээр тэмдэглээд хоёр интегралыг илэрхийлээрэй.", "Use letters for the distances forwards and backwards, and write both integrals with them."), [f"Eq({fw} - {b}, {d})", f"Eq({fw} + {b}, {l})"])


@C.kind("multi-step", 2, [([-3, 6, 0], 3), ([3, -12, 0], 5), ([3, -18, 0], 8)])
def _(c, T):
    s = pe(ic(c), t)
    z = Q(-c[1], c[0])
    far, end = abs(s.subs(t, z)), abs(s.subs(t, T))
    assert 0 < z < T and far > end
    tot = far + abs(s.subs(t, T) - s.subs(t, z))
    assert abs(max(abs(float(s.subs(t, Q(T * i, 200)))) for i in range(201)) - float(far)) < .02 * float(far)
    same(tot, (fc(c), 0, z), (fc(c), z, T))
    return P(f"Цэг шулуунаар $v(t) = {pol(c, 't')}$ м/с хурдтай хөдөлнө. $0 \\le t \\le {T}$ хугацаанд цэг эхэлсэн газраасаа хамгийн ихдээ хэдэн метр холдсон бэ?", f"A point moves along a line with velocity $v(t) = {pol(c, 't')}$ m/s. What is the greatest distance, in metres, between the point and its starting place for $0 \\le t \\le {T}$?",
             n(far), [(n(end), "arith", (f"Энэ нь $t = {T}$ үеийн зай. Цэг түүнээс өмнө буцаж эргэсэн.", f"That is the distance at $t = {T}$. The point had turned back before that.")), (n(tot), "arith", ("Энэ нь нийт туулсан зам. Цэг буцахдаа эхэлсэн газартаа ойртсон.", "That is the total distance. On the way back the point came nearer to its start.")), (n(z), "moment", ("Энэ нь хамгийн хол байх хугацаа. Зайг нь олоорой.", "That is the time when it is farthest away. Find the distance."))],
             (f"$v = 0$ үед $t = {rat(z)}$. $\\int_0^{{{rat(z)}}} v\\,dt = {rat(s.subs(t, z))}$, харин $\\int_0^{{{T}}} v\\,dt = {rat(s.subs(t, T))}$. Хамгийн хол зай ${rat(far)}$ м.", f"$v = 0$ at $t = {rat(z)}$. $\\int_0^{{{rat(z)}}} v\\,dt = {rat(s.subs(t, z))}$, while $\\int_0^{{{T}}} v\\,dt = {rat(s.subs(t, T))}$. The greatest distance is ${rat(far)}$ m."),
             ("Цэг буцаж эргэх үеийн ба хугацааны төгсгөл дэх байрлалыг жишээрэй.", "Compare the position when it turns back with the position at the end."), [f"Eq(Abs({I(pe(c, t), 0, z, 't')}), {far})", f"{far} > Abs({I(pe(c, t), 0, T, 't')})"])


@C.kind("modelling", 3, [(1, 4, 10), (2, 10, 30), (3, 12, 32)])
def _(a, v, d):
    T = Q(v, a)
    g = Q(v * v, 2 * a)
    r = d - g
    assert r > 0 and T.q == 1 and g.q == 1
    gap = lambda u: d + a * u * u / 2 - v * u
    assert abs(min(gap(i / 100) for i in range(3000)) - float(r)) < 1e-6
    va = lin(a, 0, "t")
    eq = f"${va} = {v}$, $t = {T}$" if a > 1 else f"$t = {v}$"
    return P(f"Зогсож байсан $A$ машин хөдлөх агшинд $B$ машин түүнээс ${d}$ м хойно байв. Тэд нэг зүгт шулуунаар явж, $t$ секундийн дараа $A$-гийн хурд ${va}$ м/с, $B$-гийн хурд тогтмол ${v}$ м/с байна. Хоёр машины хоорондох хамгийн бага зай хэдэн метр вэ?",
             f"At the moment when car $A$ starts from rest, car $B$ is ${d}$ m behind it. They drive the same way along a straight road. After $t$ seconds the velocity of $A$ is ${va}$ m/s and that of $B$ is a constant ${v}$ m/s. What is the least distance between the cars, in metres?",
             n(r), [(n(T), "moment", ("Энэ нь хамгийн ойртох хугацаа. Зайг асуусан.", "That is the time when they are closest. The distance is asked for.")), (n(g), "no-start", (f"$B$ ийм хэмжээгээр ойртоно. Эхний ${d}$ м зайнаас үүнийг хасна.", f"This is how much $B$ gains. Take it away from the ${d}$ m at the start.")), (n(d + g), "sign", ("Зай ихсээгүй, багассан. $B$ илүү хурдан байх хугацаанд ойртоно.", "The gap got smaller, not larger. $B$ gains while it is the faster one.")), (n(d), "arith", ("Эхлээд $B$ илүү хурдан тул зай багасна.", "At first $B$ is faster, so the distance gets smaller."))],
             (f"Хурд тэнцэх үед хамгийн ойр: {eq}. Тэр хүртэл $B$ $\\int_0^{{{T}}} ({v} - {va})\\,dt = {g}$ м ойртоно. ${d} - {g} = {r}$ м.", f"They are closest when the velocities are equal: {eq}. Until then $B$ gains $\\int_0^{{{T}}} ({v} - {va})\\,dt = {g}$ m. ${d} - {g} = {r}$ m."),
             ("Хоёр машины хоорондох зай ямар үед багасахаа болих вэ?", "When does the distance between the cars stop getting smaller?"), [f"Eq({d} - {I(f'{v} - {a}*t', 0, T, 't')}, {r})", f"Eq({a}*{T}, {v})"])


@C.kind("figure", 3, [(0, [(0, 4), (4, 0), (8, 0)], -6, 2), (1, [(0, 0), (2, 4), (8, 4)], -12, 4), (2, [(0, 2), (3, 2), (5, 6), (8, 6)], -20, 6)])
def _(i, p, v0, r):
    f = broken(p)
    ar = Q(0)
    q = [(a, b) for a, b in p if a < r] + [(r, Q(f(r)).limit_denominator(9))]
    assert area_(q) == -v0
    same(-v0, *[(f, a[0], b[0]) for a, b in zip(q, q[1:])])
    wr = [[(Q(3, 2), "Хурдатгалыг тогтмол $4$ гэж үзжээ. Тэр буурч байна.", "The acceleration was taken as a constant $4$. It is getting smaller."), (4, "Энд хурдатгал тэг болно, хурд биш.", "Here the acceleration is zero, not the velocity."), (6, "Энэ нь эхний хурдны абсолют утга, хугацаа биш.", "That is the size of the starting velocity, not a time.")],
          [(3, "Хурдатгалыг эхнээс нь тогтмол $4$ гэж үзжээ.", "The acceleration was taken as $4$ from the very start."), (2, "Энэ үед хурдатгал тогтмол болно. Хурд сөрөг хэвээр байна.", "Here the acceleration becomes constant. The velocity is still negative."), (5, "Эхний $2$ секундийн талбайг хоёр дахин бага авчээ. Тэнд хэдэн нүд байгааг тоолоорой.", "Only half of the area of the first $2$ seconds was used. Count the squares there.")],
          [(10, "Хурдатгалыг үргэлж $2$ гэж үзжээ.", "The acceleration was taken as $2$ all the time."), (5, "Энэ үед хурдатгал тогтмол болно. Хурд сөрөг хэвээр байна.", "Here the acceleration becomes constant. The velocity is still negative."), (3, "Энэ үед хурдатгал өсөж эхэлнэ. Хурд сөрөг хэвээр байна.", "Here the acceleration begins to grow. The velocity is still negative.")]][i]
    if i == 1:
        wr[2] = (12, "Энэ нь эхний хурдны абсолют утга, хугацаа биш.", "That is the size of the starting velocity, not a time.")
    ex = [("$4t - \\frac{t^2}{2} = 6$, эхний шийд нь $t = 2$", "$4t - \\frac{t^2}{2} = 6$, and the first solution is $t = 2$"), ("Эхний $2$ секундэд талбай $4$, цаашид секунд бүр $4$ нэмэгдэнэ: $4 + 4(t - 2) = 12$, $t = 4$", "The area of the first $2$ seconds is $4$ and each later second adds $4$: $4 + 4(t - 2) = 12$, $t = 4$"), ("Эхний $5$ секундийн талбай $6 + 8 = 14$, цаашид секунд бүр $6$ нэмэгдэнэ: $14 + 6(t - 5) = 20$, $t = 6$", "The area of the first $5$ seconds is $6 + 8 = 14$ and each later second adds $6$: $14 + 6(t - 5) = 20$, $t = 6$")][i]
    X, Y = (0, 8), (0, 8)
    return P(f"Зурагт шулуунаар хөдлөх цэгийн $a(t)$ хурдатгалын (м/с²) графикийг үзүүлжээ. $t = 0$ үед цэгийн хурд ${v0}$ м/с. Цэг хэдэн секундийн дараа чиглэлээ солих вэ?", f"The figure shows the acceleration $a(t)$, in m/s², of a point moving along a line. At $t = 0$ its velocity is ${v0}$ m/s. After how many seconds does the point change direction?",
             n(r), [(n(v), "arith", (m, e)) for v, m, e in wr],
             (f"Хурд ${v0}$ м/с утгаас тэг болтол өсөх тул графикийн доорх талбай ${-v0}$ болох ёстой. {ex[0]}.", f"The velocity must grow from ${v0}$ to zero, so the area under the graph must reach ${-v0}$. {ex[1]}."),
             ("Чиглэл солигдоход $v = 0$. Хурд хэдээр өссөн байх ёстой вэ?", "When the direction changes, $v = 0$. By how much must the velocity have grown?"),
             ["Eq(4*2 - Rational(2**2, 2), 6)", "Eq(4 + 4*(4 - 2), 12)", "Eq(6 + 8 + 6*(6 - 5), 20)"][i:i + 1], fig=plane(x=X, y=Y, paths=[fp(p)], points=[tuple(map(float, k)) for k in p], xLabel="t", yLabel="a"))


@C.kind("modelling", 2, [(1, 2, 40), (1, 3, 60), (Q(1, 2), 2, 30)])
def _(a, v, h):
    up = Q(v) / a
    T = Q(h, v) + up
    assert T > 2 * up
    p = [(0, 0), (up, v), (T - up, v), (T, 0)]
    assert area_(p) == h
    k = 10 / float(T)
    P_ = {"O": (0, 0), "A": (float(up) * k, 2.6), "B": (float(T - up) * k, 2.6), "D": (10, 0), "x": (11, 0), "y": (0, 3.6), "l": (0, 2.6), "nx": (11.4, 0), "ny": (0, 4), "nl": (-.6, 2.6)}
    ob = [polygon("O", "A", "B", "D", fill=True), seg("O", "x"), seg("O", "y"), seg("l", "A", dashed=True), seg("O", "A", color="accent"), seg("A", "B", color="accent"), seg("B", "D", color="accent"), note("nx", "t"), note("ny", "v"), note("nl", v)]
    ad = "0.5" if a != 1 else "1"
    return P(f"Лифт тайван байдлаас ${ad}$ м/с² хурдатгалтай хөдөлж, хурд нь ${v}$ м/с-д хүрээд жигд явж, эцэст нь мөн ${ad}$ м/с²-аар удааширч зогсов. Зурагт түүний хурдны графикийг үзүүлжээ. Лифт ${h}$ м өгссөн бол хэдэн секунд явсан бэ?",
             f"A lift starts from rest with acceleration ${ad}$ m/s², reaches ${v}$ m/s, moves at that speed for a while and then slows down, also at ${ad}$ m/s², until it stops. The figure shows the graph of its velocity. The lift went up ${h}$ m. How many seconds did the trip take?",
             n(T), [(n(Q(h, v)), "arith", ("Лифтийг эхнээс нь дуустал дээд хурдтай явсан гэж үзжээ.", "This takes the lift to move at its top speed the whole time.")), (n(Q(h, v) + 2 * up), "arith", ("Хурдсах ба удаашрах үед ч лифт зарим замыг туулна.", "The lift also covers some of the way while it speeds up and slows down.")), (n(Q(2 * h, v)), "arith", ("Дундаж хурдыг дээд хурдны хагас гэж үзжээ. Лифт ихэнх хугацаанд дээд хурдтай явсан.", "This takes the average speed to be half the top speed. The lift moves at top speed most of the time.")), (n(Q(h, v) - up), "sign", ("Хурдсах хугацааг нэмэх ёстой, хасахгүй.", "The time for speeding up is added, not subtracted."))],
             (f"Хурдсахад ${v} \\div {ad} = {rat(up)}$ с, удаашрахад мөн адил. Нийт хугацаа $T$ бол трапецын талбай $\\frac{{T + (T - {rat(2*up)})}}{{2}} \\cdot {v} = {h}$, $T = {rat(T)}$.", f"Speeding up takes ${v} \\div {ad} = {rat(up)}$ s, and slowing down the same. If the whole time is $T$, the area of the trapezoid is $\\frac{{T + (T - {rat(2*up)})}}{{2}} \\cdot {v} = {h}$, so $T = {rat(T)}$."),
             ("Графикийн доорх трапецын талбай юутай тэнцүү вэ?", "What does the area of the trapezoid under the graph equal?"), [f"Eq(({S(T)} + {S(T - 2*up)})/2*{v}, {h})"], fig=geo_fig(P_, ob, height=150))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Өөрчлөлтийн хурднаас хэмжээ рүү", "From a rate to an amount"),
         ("Өөрчлөлтийн хурдны интеграл нь цэвэр өөрчлөлт. Эхний хэмжээг тусад нь нэмнэ.", "The integral of a rate is the net change. The amount at the start is added separately."),
         ("Урсгал, өсөлт, чадал, нягт зэрэг хурдыг интегралчилж хэмжээг олох.", "Integrate a rate such as a flow, a growth, a power or a density to find an amount."),
         ("$F(b) = F(a) + \\int_a^b F'(t)\\,dt$.", "$F(b) = F(a) + \\int_a^b F'(t)\\,dt$."))


@D.kind("figure", 2, [(8, -1, 0, 1, 10, 8, 10), (6, 0, 2, 1, 15, 8, 10), (10, -1, 1, Q(1, 2), 20, 8, 10)])
def _(p, m, q, k, v0, xm, ym):
    T = Q(p - q) / (k - m)
    net = Q(p - q) * T / 2
    fin = Q(p) * T + Q(m) * T * T / 2
    r = v0 + net
    f, g = (lambda u: p + m * u), (lambda u: q + float(k) * u)
    same(net, (lambda u: f(u) - g(u), 0, T))
    assert T.q == 1 and net.q == 1
    X, Y = (0, xm), (0, ym)
    return P(f"Саванд ${v0}$ л ус байв. Зурагт улбар шар нь ус орох, цэнхэр нь ус гарах хурдны (л/мин) график, $t$ минутаар. $0 \\le t \\le {xm}$ хугацаанд саванд хамгийн ихдээ хэдэн литр ус байсан бэ?", f"A tank held ${v0}$ L of water. In the figure the orange graph is the rate at which water flows in and the blue graph the rate at which it flows out, in L/min, with $t$ in minutes. What is the greatest amount of water in the tank for $0 \\le t \\le {xm}$, in litres?",
             n(r), [(n(net), "no-start", (f"Энэ нь зөвхөн нэмэгдсэн ус. Эхний ${v0}$ литрийг нэмнэ.", f"That is only the water gained. Add the ${v0}$ litres from the start.")), (n(v0 + fin), "arith", ("Гарсан усыг хасаагүй байна.", "The water that flowed out was not taken away.")), (n(T), "moment", ("Энэ нь ус хамгийн их байх хугацаа. Хэмжээг нь олоорой.", "That is the time when there is most water. Find the amount."))],
             (f"Орох хурд гарах хурдаас их байх хугацаанд ус нэмэгдэнэ: $t = {T}$ хүртэл. Графикуудын хоорондох гурвалжны талбай $\\frac{{1}}{{2}} \\cdot {p-q} \\cdot {T} = {net}$. ${v0} + {net} = {r}$ л.", f"The water rises while more flows in than out, until $t = {T}$. The triangle between the graphs has area $\\frac{{1}}{{2}} \\cdot {p-q} \\cdot {T} = {net}$. ${v0} + {net} = {r}$ L."),
             ("Усны хэмжээ ямар үед өсөхөө больж, буурч эхлэх вэ?", "When does the amount of water stop growing and begin to fall?"), [f"Eq({v0} + {I(f'({p}+({m})*t)-({q}+{S(k)}*t)', 0, T, 't')}, {r})"],
             fig=plane(x=X, y=Y, **two(curve(f, X, Y), curve(g, X, Y)), xLabel="t", yLabel="v"))


@D.kind("explain", 2, [(10, (9, 7, 4, 2), "d"), (5, (3, 6, 8, 12), "i"), (20, (15, 12, 8, 5), "d")])
def _(h, v, kind):
    left, right = h * sum(v[:-1]), h * sum(v[1:])
    low, high = min(left, right), max(left, right)
    c = "буурч" if kind == "d" else "өсөж"
    ce = "falling" if kind == "d" else "rising"
    T = lambda a, b: table([a, *[f"${h*i}$" for i in range(4)]], [[b, *map(n, v)]])
    low4 = v[1:] if kind == "d" else v[:-1]
    side = ("төгсгөлийн", "end") if kind == "d" else ("эхний", "start")
    return P(f"Хоолойгоор урсах усны хурд үргэлж {c} байв. Хүснэгтэд ${h}$ минут тутмын хэмжилтийг өгчээ. ${3*h}$ минутад хамгийн багадаа хэдэн литр ус урссан гэдэгт итгэлтэй байж болох вэ?{T('Хугацаа, мин', 'Хурд, л/мин')}",
             f"The rate of flow of water in a pipe was {ce} all the time. The table gives a measurement every ${h}$ minutes. At least how many litres certainly flowed through in ${3*h}$ minutes?{T('Time, min', 'Rate, L/min')}",
             n(low), [(n(high), "arith", ("Энэ нь урсаж болох хамгийн их хэмжээ. Үнэндээ үүнээс бага ус урссан.", "That is the most that could have flowed. In fact less did.")), (n(Q(low + high, 2)), "arith", ("Энэ нь ойролцоо дүн. Үүнээс бага ус урссан байж болно.", "That is an estimate. Less than this may have flowed.")), (n(Q(low, h)), "arith", (f"Хэсэг бүр ${h}$ минут үргэлжилнэ. Хугацаагаар үржүүлээгүй байна.", f"Every part lasts ${h}$ minutes. This was not multiplied by the time."))],
             (f"Хурд {c} байсан тул хэсэг бүрт хамгийн бага хурд нь хэсгийн {side[0]} хэмжилт. ${h} \\cdot ({' + '.join(map(str, low4))}) = {low}$ л.", f"The rate was {ce}, so in each part the least rate is the one at its {side[1]}. ${h} \\cdot ({' + '.join(map(str, low4))}) = {low}$ L."),
             (f"${h}$ минутын хэсэг бүрт хурд ямар тооноос доош буугаагүй вэ?", f"In each part of ${h}$ minutes, what number did the rate never go below?"), [f"Eq({h}*({'+'.join(map(str, low4))}), {low})", f"{low} < {high}"])


@D.kind("figure", 3, [(8, 3, 4, 6), (9, 8, 9, 6), (8, 15, 16, 8)])
def _(T, a, b, y0):
    q = sp.sqrt(1 - Q(a, b))
    r = T * (1 - q)
    fr = F(a, b)
    f = lambda u: y0 * (1 - u / T)
    whole = Q(y0 * T, 2)
    same(whole * Q(a, b), (f, 0, r))
    X, Y = (0, T + 1), (0, y0 + 1)
    return P(f"Савны ёроолын цоргоор ус гоожих хурд (л/мин) $t$ минутын дараа зурагт үзүүлсний дагуу буурч, $t = {T}$ үед сав хоосорно. Савны усны ${fr}$ хэсэг хэдэн минутын дараа гарсан байх вэ?", f"Water runs out through a tap at the bottom of a tank. The figure shows the rate of flow in L/min after $t$ minutes, and at $t = {T}$ the tank is empty. After how many minutes has ${fr}$ of the water run out?",
             n(r), [(n(Q(a, b) * T), "arith", ("Ус жигд гоожоогүй. Эхэндээ илүү хурдан гардаг.", "The water does not run out evenly. It is faster at the beginning.")), (n(T * (1 - Q(a, b))), "arith", (f"Үлдсэн $\\frac{{1}}{{{b}}}$ хэсгийг бүх хугацаагаар үржүүлжээ. Төсөөтэй гурвалжны талбайн харьцаа нь талуудын харьцааны квадрат.", f"The part left, $\\frac{{1}}{{{b}}}$, was multiplied by the whole time. For similar triangles the ratio of areas is the square of the ratio of sides.")), (n(T), "arith", ("Энэ үед бүх ус гарсан байна.", "By then all the water has run out."))],
             (f"Үлдсэн ус нь баруун талын жижиг гурвалжны талбай, бүх усны $\\frac{{1}}{{{b}}}$ хэсэг. Төсөөтэй тул суурь нь бүх суурийн ${rat(q)}$ хэсэг: ${rat(q)} \\cdot {T} = {rat(q*T)}$. Хугацаа ${T} - {rat(q*T)} = {rat(r)}$ мин.", f"The water that is left is the area of the small triangle on the right, $\\frac{{1}}{{{b}}}$ of all the water. The triangles are similar, so its base is ${rat(q)}$ of the whole base: ${rat(q)} \\cdot {T} = {rat(q*T)}$. The time is ${T} - {rat(q*T)} = {rat(r)}$ min."),
             ("Графикийн доорх аль гурвалжин үлдсэн усыг илэрхийлэх вэ?", "What triangle under the graph stands for the water that is left?"), [f"Eq({I(f'{y0}*(1-t/{T})', 0, r, 't')}/{I(f'{y0}*(1-t/{T})', 0, T, 't')}, Rational({a},{b}))"],
             fig=plane(x=X, y=Y, paths=[[(0, y0), (T, 0)]], points=[(0, y0), (T, 0)], xLabel="t", yLabel="v"))


@D.kind("modelling", 3, [(2, 6, 4), (3, 9, 6), (1, 20, 14)])
def _(b, L, r):
    M = L * L + b * L
    assert 2 * (r * r + b * r) == M
    same(Q(M, 2), (lambda u: 2 * u + b, 0, r))
    return P(f"${L}$ см урт металл савааны зүүн үзүүрээс $x$ см зайд $1$ см уртад ногдох масс нь $2x + {b}$ грамм. Савааг тэнцүү масстай хоёр хэсэгт хуваахын тулд зүүн үзүүрээс хэдэн см зайд хөндлөн хөрөөдөх вэ?", f"A metal rod is ${L}$ cm long. At a distance of $x$ cm from its left end its mass per $1$ cm of length is $2x + {b}$ grams. How many cm from the left end must it be sawn across to give two pieces of equal mass?",
             n(r), [(n(Q(L, 2)), "arith", ("Саваа баруун тийшээ хүндэрдэг. Дунд цэг дээр хуваавал баруун хэсэг илүү хүнд.", "The rod is heavier towards the right. Cut in the middle, the right piece weighs more.")), (n(M), "arith", ("Энэ нь бүх савааны масс (грамм).", "That is the mass of the whole rod in grams.")), (n(Q(M, 2)), "arith", ("Энэ нь нэг хэсгийн масс. Зайг олохын тулд тэгшитгэл бодно.", "That is the mass of one piece. Solve an equation to find the distance."))],
             (f"Бүх масс $\\int_0^{{{L}}} (2x + {b})\\,dx = {M}$ г. Хуваах зай $c$ бол $c^2 {sg(b)}c = {M//2}$, эндээс $c = {r}$ см.".replace("+ 1c", "+ c"), f"The whole mass is $\\int_0^{{{L}}} (2x + {b})\\,dx = {M}$ g. If the cut is at the distance $c$, then $c^2 {sg(b)}c = {M//2}$, so $c = {r}$ cm.".replace("+ 1c", "+ c")),
             ("Зүүн хэсгийн масс нь нягтын интеграл.", "The mass of the left piece is an integral of the mass per cm."), [f"Eq(2*{I(f'2*x+{b}', 0, r)}, {I(f'2*x+{b}', 0, L)})"])


@D.kind("modelling", 3, [(300, 20, 5, 700), (150, 25, 2, 350), (500, 40, 10, 1300)])
def _(n0, k, m, tar):
    b = Q(tar - n0, k * m) + 1
    a1, a2, a3 = Q(tar, k * m), Q(tar - n0, k * m), Q(tar - n0, k) + 1
    same(tar - n0, (lambda u: k * mpmath.e ** (u / m), 0, m * sp.log(b)))
    A_ = lambda v: f"${m}\\ln {rat(v) if v.q == 1 else chr(92) + 'frac{%d}{%d}' % (v.p, v.q)}$"
    e = f"e^{{\\frac{{t}}{{{m}}}}}"
    return P(f"Туршилтын эхэнд саванд ${n0}$ бактери байв. $t$ цагийн дараа бактерийн тоо цагт ${k}{e}$ хурдаар өснө. Хэдэн цагийн дараа бактерийн тоо ${tar}$ болох вэ? Яг хариуг $a\\ln b$ хэлбэрээр бичээрэй.", f"There were ${n0}$ bacteria in a dish at the start of an experiment. After $t$ hours their number grows at a rate of ${k}{e}$ per hour. After how many hours are there ${tar}$ bacteria? Give the exact answer in the form $a\\ln b$.",
             A_(b), [(A_(a1), "no-start", (f"Эх функцийг шууд ${tar}$-тай тэнцүүлжээ. $t = 0$ үед ${n0}$ гарах ёстой.".replace(f"${tar}$-тай", f"${tar}$ гэсэн тоотой"), f"The antiderivative was set equal to ${tar}$ at once. At $t = 0$ it has to give ${n0}$.")), (A_(a2), "arith", (f"$t = 0$ үед $e^0 = 1$, $0$ биш. Доод хязгаарын утгыг хасаарай.", "At $t = 0$ we have $e^0 = 1$, not $0$. Subtract the value at the lower limit.")), (A_(a3), "arith", (f"${e}$ функцийн эх функц ${m}{e}$. Үржүүлэгч ${m}$-г орхижээ.".replace(f"${m}$-г орхижээ", f"${m}$ орхигджээ"), f"An antiderivative of ${e}$ is ${m}{e}$. The factor ${m}$ is missing."))],
             (f"${n0} + \\int_0^T {k}{e}\\,dt = {n0} + {k*m}\\left(e^{{\\frac{{T}}{{{m}}}}} - 1\\right) = {tar}$. $e^{{\\frac{{T}}{{{m}}}}} = {b}$, $T = {m}\\ln {b}$.",) * 2,
             ("Эхний тоон дээр хурдны интегралыг нэмээд тэгшитгэл бичээрэй.", "Add the integral of the rate to the number at the start and write an equation."), [f"Eq({n0} + {k*m}*({b} - 1), {tar})", f"Eq(diff({k*m}*exp(t/{m}), t), {k}*exp(t/{m}))"])


@D.kind("modelling", 2, [(5, 12), (4, 6), (6, 4)])
def _(a, T):
    c = {12: Q(2), 6: Q(1), 4: Q(1, 2)}[T]
    r = 12 * a * c
    ans = f"$\\frac{{{r}}}{{\\pi}}$"
    same(r / sp.pi, (lambda u: a * mpmath.sin(mpmath.pi * u / 12), 0, T))
    cs = {12: "-1", 6: "0", 4: "\\frac{1}{2}"}[T]
    return P(f"Нар мандсанаас хойш $t$ цагийн дараа нарны зайн чадал $P(t) = {a}\\sin\\frac{{\\pi t}}{{12}}$ киловатт байна ($0 \\le t \\le 12$, өнцөг радианаар). Чадлын интеграл нь эрчим хүч бөгөөд киловатт-цагаар хэмжигдэнэ. Эхний ${T}$ цагт хэдэн киловатт-цаг эрчим хүч гарах вэ? $\\pi$-г хариунд үлдээгээрэй.",
             f"$t$ hours after sunrise the power of a solar panel is $P(t) = {a}\\sin\\frac{{\\pi t}}{{12}}$ kilowatts ($0 \\le t \\le 12$, angle in radians). The integral of power is energy, in kilowatt-hours. How many kilowatt-hours does the panel give in the first ${T}$ hours? Leave $\\pi$ in the answer.",
             ans, [(n(a * c), "arith", ("Дотоод функцийн $\\frac{\\pi}{12}$ коэффициентэд хуваагаагүй байна.", "This was not divided by the inner coefficient $\\frac{\\pi}{12}$.")), (n(a * T), "arith", (f"Чадал үргэлж ${a}$ кВт байгаагүй. Энэ нь зөвхөн дээд утга.", f"The power is not ${a}$ kW all the time. That is only its greatest value.")), ("$" + sp.latex(Q(a * c, 12) * sp.pi) + "$", "arith", ("$\\frac{\\pi}{12}$-д хуваахын оронд үржүүлжээ.", "This was multiplied by $\\frac{\\pi}{12}$ instead of divided."))],
             (f"$\\int_0^{{{T}}} {a}\\sin\\frac{{\\pi t}}{{12}}\\,dt = \\left[-\\frac{{{12*a}}}{{\\pi}}\\cos\\frac{{\\pi t}}{{12}}\\right]_0^{{{T}}} = \\frac{{{12*a}}}{{\\pi}}\\left(1 - {par(-1) if T == 12 else cs}\\right) = \\frac{{{r}}}{{\\pi}}$.",) * 2,
             ("$u = \\frac{\\pi t}{12}$ гэж орлуулаарай.", "Substitute $u = \\frac{\\pi t}{12}$."), [f"Eq({I(f'{a}*sin(pi*t/12)', 0, T, 't')}, {r}/pi)"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Функцийн дундаж утга", "The average value of a function"),
         ("Дундаж утга нь муруйн доорх мужтай ижил талбайтай тэгш өнцөгтийн өндөр.", "The average value is the height of the rectangle with the same area as the region under the graph."),
         ("Функцийн дундаж утгыг график, интеграл, тэгш хэмээс олж, буцааж ашиглах.", "Find the average value of a function from a graph, an integral or a symmetry, and use it in reverse."),
         ("$[a; b]$ дээрх дундаж утга нь $\\frac{1}{b - a}\\int_a^b f(x)\\,dx$.", "The average value on $[a, b]$ is $\\frac{1}{b - a}\\int_a^b f(x)\\,dx$."))


@E.kind("figure", 1, [([(0, 4), (4, 4), (6, 0), (8, -4)],), ([(0, -3), (3, 3), (6, 3)],), ([(-4, 0), (-2, 4), (2, 0), (4, -2), (6, -2)],)])
def _(p):
    a, b = p[0][0], p[-1][0]
    J = area_(p)
    f = broken(p)
    N = 6000
    ab = sum(abs(f(a + (b - a) * (i + .5) / N)) for i in range(N)) * (b - a) / N
    ab = Q(round(ab * 4), 4)
    assert abs(sum(f(a + (b - a) * (i + .5) / N) for i in range(N)) * (b - a) / N - float(J)) < 1e-3
    r = J / (b - a)
    X, Y = ((0, 8), (-6, 6)) if a == 0 else ((-6, 6), (-6, 6))
    return P(f"Зурагт $y = f(x)$ функцийн графикийг үзүүлжээ. ${a} \\le x \\le {b}$ дээрх $f$-ийн дундаж утгыг олоорой.", f"The figure shows the graph of $y = f(x)$. Find the average value of $f$ for ${a} \\le x \\le {b}$.",
             n(r), [(n(J), "integral-only"), (n(ab / (b - a)), "signed", ("Тэнхлэгийн доорх хэсгийг эерэгээр авчээ. Дундаж утгад тэр хэсэг сөрөг орно.", "The part below the axis was counted as positive. In the average it counts as negative.")), (n(Q(p[0][1] + p[-1][1], 2)), "ends")],
             (f"$\\int_{{{a}}}^{{{b}}} f(x)\\,dx = {rat(J)}$. Завсрын урт ${b-a}$. Дундаж утга ${rat(r)}$.", f"$\\int_{{{a}}}^{{{b}}} f(x)\\,dx = {rat(J)}$. The length of the interval is ${b-a}$. The average value is ${rat(r)}$."),
             ("Гурвалжин, трапец, тэгш өнцөгтийн талбайг тэмдэгтэй нь нэмээрэй.", "Add the areas of the triangles, trapezoids and rectangles with their signs."),
             [f"Eq(({'+'.join(f'Rational({(d[0]-c[0])*(c[1]+d[1])}, 2)' for c, d in zip(p, p[1:]))})/{b-a}, {S(r)})"], fig=plane(x=X, y=Y, paths=[fp(p)], points=[tuple(map(float, k)) for k in p]))


@E.kind("multi-step", 2, [(0, 2, 8, 5, 1), (1, 4, 10, 7, -2), (-3, 1, 7, 6, 1)])
def _(a, b, c, m1, m2):
    J = m1 * (b - a) + m2 * (c - b)
    r = Q(J, c - a)
    T = lambda h, k: table([h, f"${a} \\le x \\le {b}$", f"${b} \\le x \\le {c}$"], [[k, n(m1), n(m2)]])
    return P(f"Хүснэгтэд $f$ функцийн хоёр завсар дээрх дундаж утгыг өгчээ. ${a} \\le x \\le {c}$ дээрх дундаж утгыг олоорой.{T('Завсар', 'Дундаж утга')}", f"The table gives the average value of $f$ on two intervals. Find its average value for ${a} \\le x \\le {c}$.{T('Interval', 'Average value')}",
             n(r), [(n(Q(m1 + m2, 2)), "ends", ("Завсрууд өөр урттай тул хоёр дунджийг шууд дундажлаж болохгүй.", "The intervals have different lengths, so the two averages cannot simply be averaged.")), (n(J), "integral-only"), (n(m1 + m2), "arith", ("Дундаж утгуудыг нэмдэггүй. Интегралуудыг нэмнэ.", "Averages are not added. Integrals are."))],
             (f"Интегралууд ${m1} \\cdot {b-a} = {m1*(b-a)}$ ба ${par(m2)} \\cdot {c-b} = {m2*(c-b)}$. Нийлбэр нь ${J}$, урт нь ${c-a}$. Дундаж ${rat(r)}$.", f"The integrals are ${m1} \\cdot {b-a} = {m1*(b-a)}$ and ${par(m2)} \\cdot {c-b} = {m2*(c-b)}$. Their sum is ${J}$ and the length is ${c-a}$. The average is ${rat(r)}$."),
             ("Дундаж утгаас завсар бүр дээрх интегралыг олоорой.", "From each average find the integral on that interval."), [f"Eq((({m1})*{b-a} + ({m2})*{c-b})/Integer({c-a}), {S(r)})"])


@E.kind("reverse", 2, [(-2, 6, 3, -2), (4, 24, 4, -6), (-6, 10, 5, -2)])
def _(b, M, k, o):
    assert k * k + Q(b * k, 2) == M and o * o + Q(b * o, 2) == M
    same(M * k, (fc([3, b, 0]), 0, k)) if b > 0 else None
    eq = pol([1, Q(b, 2), 0], "k")
    return P(f"$k > 0$. $f(x) = {pol([3, b, 0])}$ функцийн $0 \\le x \\le k$ дээрх дундаж утга ${M}$ бол $k$-г олоорой.", f"Here $k > 0$. The average value of $f(x) = {pol([3, b, 0])}$ for $0 \\le x \\le k$ is ${M}$. Find $k$.",
             n(k), [(n(o), "arith", ("$k > 0$ нөхцөлд энэ шийд тохирохгүй.", "This solution does not fit the condition $k > 0$.")), (n(-o), "sign", ("Квадрат тэгшитгэлийн язгуурын тэмдгийг андуурчээ. Буцааж орлуулж шалгаарай.", "The sign of a root of the quadratic is mixed up. Put it back to check.")), (n(M), "arith", ("Энэ нь дундаж утга, $k$ биш.", "That is the average value, not $k$."))],
             (f"$\\frac{{1}}{{k}}\\int_0^k ({pol([3, b, 0])})\\,dx = \\frac{{{pol([1, Q(b, 2), 0, 0], 'k')}}}{{k}} = {eq}$. ${eq} = {M}$, $k > 0$ тул $k = {k}$.", f"$\\frac{{1}}{{k}}\\int_0^k ({pol([3, b, 0])})\\,dx = \\frac{{{pol([1, Q(b, 2), 0, 0], 'k')}}}{{k}} = {eq}$. ${eq} = {M}$ and $k > 0$, so $k = {k}$."),
             ("Дундаж утгыг $k$-гаар илэрхийлээрэй.", "Write the average value in terms of $k$."), [f"Eq({I(f'3*x**2+({b})*x', 0, k)}/{k}, {M})"])


@E.kind("multi-step", 3, [([-1, 6, 0], 0, 6, 3, 1), ([1, -12, 40], 0, 12, 6, 2), ([3, 0, 0], -3, 3, 0, 1)])
def _(c, a, b, h, m):
    J = pe(ic(c)).subs(x, b) - pe(ic(c)).subs(x, a)
    av = Q(J, b - a)
    q = m * sp.sqrt(3)
    assert sp.expand(pe(c).subs(x, h + q) - av) == 0 and sp.expand(pe(c).subs(x, h - q) - av) == 0 and a < h - q and h + q < b
    rt = "\\sqrt{3}" if m == 1 else f"{m}\\sqrt{{3}}"
    A_ = lambda s: f"$x = {h or ''}{' ' if h else ''}{s}{' ' if h else ''}{rt}$"
    both = f"$x = {f'{h} - ' if h else '-'}{rt},\\ x = {f'{h} + ' if h else ''}{rt}$"
    one = f"$x = {f'{h} + ' if h else ''}{rt}$"
    return P(f"$f(x) = {pol(c)}$ функц ${a} \\le x \\le {b}$ завсарт өөрийн дундаж утгатай тэнцэх бүх $x$-ийг олоорой.", f"Find every $x$ in ${a} \\le x \\le {b}$ at which $f(x) = {pol(c)}$ is equal to its average value on this interval.",
             both, [(one, "one-piece", ("Хоёр шийд хоёулаа завсарт багтана. Нэгийг нь орхижээ.", "Both solutions lie in the interval. One is missing.")), (n(av), "arith", ("Энэ нь дундаж утга өөрөө. $f(x)$ үүнтэй тэнцэх $x$-ийг олно.", "That is the average value itself. Find the $x$ where $f(x)$ equals it.")), (f"$x = {h}$", "arith", ("Завсрын дунд цэг дээр функц дундаж утгаа авах албагүй. Утгыг нь шалгаарай.", "The function need not take its average value at the middle of the interval. Check its value there."))],
             (f"Дундаж утга $\\frac{{1}}{{{b-a}}} \\cdot {rat(J)} = {rat(av)}$. ${pol(c)} = {rat(av)}$ тэгшитгэлээс {both}.", f"The average value is $\\frac{{1}}{{{b-a}}} \\cdot {rat(J)} = {rat(av)}$. The equation ${pol(c)} = {rat(av)}$ gives {both}."),
             ("Эхлээд дундаж утгыг олоод $f(x)$-тэй тэнцүүлээрэй.", "First find the average value, then set $f(x)$ equal to it."),
             [f"Eq({I(pe(c), a, b)}/{b-a}, {S(av)})", f"Eq(expand(({pe(c)}).subs(x, {h}+{q})), {S(av)})", f"Eq(expand(({pe(c)}).subs(x, {h}-{q})), {S(av)})"])


@E.kind("figure", 2, [((1, -2), (5, 6), 1.6), ((-2, 5), (4, 2), -1.9), ((-3, -4), (3, 0), 2.1)])
def _(p, q, amp):
    w, d = q[0] - p[0], q[1] - p[1]
    r = Q(d, w)
    f = lambda u: p[1] + float(r) * (u - p[0]) + amp * math.sin(2 * math.pi * (u - p[0]) / w)
    assert abs(mpmath.quad(lambda u: mpmath.diff(lambda z: p[1] + float(r) * (z - p[0]) + amp * mpmath.sin(2 * mpmath.pi * (z - p[0]) / w), u), [p[0], q[0]]) / w - float(r)) < 1e-6
    return P(f"Зурагт $y = f(x)$ графикийг үзүүлжээ. $f'(x)$ уламжлалын ${p[0]} \\le x \\le {q[0]}$ дээрх дундаж утгыг олоорой.", f"The figure shows the graph of $y = f(x)$. Find the average value of the derivative $f'(x)$ for ${p[0]} \\le x \\le {q[0]}$.",
             n(r), [(n(d), "integral-only", ("Энэ нь $f'$-ийн интеграл. Завсрын уртад хуваана.", "That is the integral of $f'$. Divide by the length of the interval.")), (n(Q(p[1] + q[1], 2)), "ends", ("Энэ нь $f$-ийн хоёр захын утгын дундаж. Бодлого $f'$-ийн дунджийг асуусан.", "That is the average of two values of $f$. The question is about $f'$.")), (n(1 / r), "arith", ("Харьцааг урвуугаар нь авчээ. $y$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваана.", "The ratio is upside down. Divide the change in $y$ by the change in $x$.")), (n(-r), "sign", ("Өөрчлөлтийн тэмдгийг алджээ.", "The sign of the change was lost."))],
             (f"$\\frac{{1}}{{{w}}}\\int_{{{p[0]}}}^{{{q[0]}}} f'(x)\\,dx = \\frac{{f({q[0]}) - f({p[0]})}}{{{w}}} = \\frac{{{q[1]} - {par(p[1])}}}{{{w}}} = {rat(r)}$.",) * 2,
             ("Уламжлалын интеграл нь функцийн цэвэр өөрчлөлт.", "The integral of a derivative is the net change of the function."), [f"Eq(Rational({q[1]}-({p[1]}), {q[0]}-({p[0]})), {S(r)})"],
             fig=plane(x=G6, y=G6, paths=curve(f, (max(-6, p[0] - .6), min(6, q[0] + .6)), G6, 120), points=[p, q]))


@E.kind("figure", 1, [(2, 3, 1, 0, 0, 2), (-1, 2, 1, Q(1, 2), Q(1, 2), Q(5, 2)), (3, 2, 2, 0, 0, 2)])
def _(m, a, w, ph, lo, hi):
    f = lambda u: m + a * math.sin(w * (u - float(ph) * math.pi))
    assert abs(mpmath.quad(f, [float(lo) * mpmath.pi, float(lo + hi) / 2 * mpmath.pi, float(hi) * mpmath.pi]) / (float(hi - lo) * mpmath.pi) - m) < 1e-9
    y = (min(0, m - a) - (1 if m - a <= 0 else 0), m + a + 1)
    pp = lambda q: "0" if q == 0 else ("" if q.p == 1 else str(q.p)) + "\\pi" if q.q == 1 else f"\\frac{{{'' if q.p == 1 else q.p}\\pi}}{{{q.q}}}"
    L, H = pp(Q(lo)), pp(Q(hi))
    return P(f"Зурагт синусоид хэлбэрийн $y = f(x)$ графикийг үзүүлжээ. ${L} \\le x \\le {H}$ дээрх $f$-ийн дундаж утгыг зургаас олоорой.", f"The figure shows a sine-shaped graph $y = f(x)$. Find the average value of $f$ for ${L} \\le x \\le {H}$ from the figure.",
             n(m), [(n(m + a), "arith", ("Энэ нь хамгийн их утга. Функц ихэнхдээ үүнээс бага.", "That is the greatest value. Most of the time the function is below it.")), (n(0), "arith", ("Долгион $x$ тэнхлэгийн хувьд биш, өөр хэвтээ шулууны хувьд хэлбэлзэж байна.", "The wave does not swing about the $x$-axis but about another horizontal line.")), (n(a), "arith", ("Энэ нь амплитуд. Дундаж утга нь дундаж шугамын түвшин.", "That is the amplitude. The average is the level of the midline.")), (n(m - a), "arith", ("Энэ нь хамгийн бага утга.", "That is the least value."))],
             (f"Завсарт бүтэн долгион багтана. $y = {m}$ дундаж шугамаас дээш ба доош орших хэсгүүд тэнцүү тул дундаж утга ${m}$.", f"The interval holds whole waves. The parts above and below the midline $y = {m}$ are equal, so the average value is ${m}$."),
             ("Долгионы оройнууд хөндийг яг дүүргэх түвшинг олоорой.", "Find the level at which the tops of the wave would just fill its hollows."), [f"Eq({I(f'{m}+{a}*sin({w}*x-{w}*{S(ph)}*pi)', f'{S(lo)}*pi', f'{S(hi)}*pi')}/({S(Q(hi)-Q(lo))}*pi), {m})"],
             fig=gf([f], 0, 3, Q(1, 2), y))


@E.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    A_, So, N = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")
    st = [("“$f$-ийн дундаж утга $\\frac{f(a) + f(b)}{2}$ тоотой тэнцүү.”", "“The average value of $f$ is equal to $\\frac{f(a) + f(b)}{2}$.”"),
          ("“Дундаж утгатайгаа тэнцүү утгыг $f$ завсрын ямар нэг цэгт авна.”", "“At some point of the interval $f$ takes a value equal to its average value.”"),
          ("“$f$-ийн дундаж утга нь $f$-ийн хамгийн их утгаас их.”", "“The average value of $f$ is greater than the greatest value of $f$.”")][i]
    ans = [So, A_, N][i]
    fb = {A_: [("$f(x) = x^2$ функцийг $0 \\le x \\le 3$ дээр шалгаарай: дундаж утга $3$, харин захуудын дундаж $4.5$.", "Test $f(x) = x^2$ for $0 \\le x \\le 3$: the average value is $3$ but the ends average to $4.5$."), None, ("Муруйн доорх талбай хамгийн их утгатай ижил өндөртэй тэгш өнцөгтөөс хэтрэхгүй.", "The area under the graph is never more than the rectangle as high as the greatest value.")][i],
          So: [None, ("Тасралтгүй график дундаж түвшнийг алгасаж чадахгүй. Ийм цэггүй жишээ байхгүй.", "A continuous graph cannot jump over the average level. There is no example without such a point."), ("Ийм жишээ олох боломжгүй. Талбайг хамгийн өндөр тэгш өнцөгттэй жишээрэй.", "No such example exists. Compare the area with the tallest rectangle.")][i],
          N: [("Шугаман функц дээр шалгаарай. Тэнд энэ нь биелнэ.", "Test a linear function. There it is true."), ("$f(x) = x$ функцийг $0 \\le x \\le 2$ дээр шалгаарай. Дундаж утга $1$, $f(1) = 1$.", "Test $f(x) = x$ for $0 \\le x \\le 2$. The average value is $1$ and $f(1) = 1$."), None][i]}
    third = [("зөвхөн тогтмол функцэд", "only for a constant function"), ("зөвхөн шугаман функцэд", "only for a linear function"), ("зөвхөн сөрөг функцэд", "only for a negative function")][i]
    tf = [("Тогтмол биш шугаман функцэд ч энэ биелнэ.", "It is true for linear functions that are not constant as well."), ("Шугаман биш функцэд ч биелнэ. $x^2$ дээр шалгаарай.", "It is true for other functions as well. Test $x^2$."), ("Сөрөг функцэд ч дундаж утга хамгийн их утгаас хэтрэхгүй.", "For a negative function, too, the average is not above the greatest value.")][i]
    ex = [("Шугаман функцэд үнэн, харин $f(x) = x^2$, $0 \\le x \\le 3$ үед худал: дундаж утга $3$, захуудын дундаж $4.5$.", "It is true for linear functions but false for $f(x) = x^2$, $0 \\le x \\le 3$: the average value is $3$ and the ends average to $4.5$."),
          ("Дундаж утга хамгийн бага ба хамгийн их утгын хооронд байна. Тасралтгүй функц тэр хоёрын хоорондох бүх утгыг авна.", "The average lies between the least and the greatest value, and a continuous function takes every value between them."),
          ("$f(x) \\le M$ бол $\\int_a^b f(x)\\,dx \\le M(b - a)$ тул дундаж утга $M$-ээс хэтрэхгүй.", "If $f(x) \\le M$, then $\\int_a^b f(x)\\,dx \\le M(b - a)$, so the average is at most $M$.")][i]
    return P(f"$f$ нь $a \\le x \\le b$ завсарт тасралтгүй функц ($a < b$). {st[0]} Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.",
             f"$f$ is a continuous function for $a \\le x \\le b$, where $a < b$. {st[1]} How often is this statement true? Answer always, sometimes or never.",
             ans, [(w, "wrong-reason", fb[w]) for w in (A_, So, N) if w != ans] + [(third, "wrong-reason", tf)], ex,
             ("Нэг хоёр энгийн функц дээр шалгаарай.", "Test it on one or two simple functions."),
             [[f"Eq({I('x**2', 0, 3)}/3, 3)", f"Eq({I('2*x', 0, 3)}/3, 3)"], [f"Eq({I('x**2', 0, 3)}/3, sqrt(3)**2)"], [f"{I('x**2', 0, 3)}/3 < 9"]][i])


# ---------------------------------------------------------------- F
Fp = Part("F", 3, ("Тэгш хэм ба геометр ашиглах", "Using symmetry and geometry"),
          ("Интегралчлахаасаа өмнө дүрсийн хэлбэрийг ажиглана.", "Look at the shape of the region before you integrate."),
          ("Тэгш хэм, тойрог, шилжүүлэлт ашиглан талбай ба дунджийг хялбар олох.", "Use symmetry, circles and shifts to find areas and averages with little calculation."),
          ("Тэгш хэмтэй дүрсийн нэг хэсгийг олоод үржүүлнэ. Дугуйн хэсгийн талбайг томьёогоор олно.", "Find one part of a symmetric region and multiply. For parts of a circle use the area formula."))


@Fp.kind("figure", 2, [(2, 2, 2, 1, 3), (1, 3, 3, Q(1, 6), 7), (-1, -2, 4, Q(1, 8), 12)])
def _(h, k, w, c, d):
    f = lambda u: k + float(c) * ((u - h) ** 3 - d * (u - h))
    a, b = h - w, h + w
    r = 2 * w * k
    assert abs(mpmath.quad(f, [a, b]) - r) < 1e-9
    assert abs(f(h + 1.3) + f(h - 1.3) - 2 * k) < 1e-9
    ea, eb = [round(f(u), 6) for u in (a, b)]
    assert ea == int(ea) and eb == int(eb)
    return P(f"Зурагт $y = f(x)$ графикийг ${a} \\le x \\le {b}$ үед үзүүлжээ. График $P{pt(h, k)}$ цэгийн хувьд тэгш хэмтэй. $\\int_{{{a}}}^{{{b}}} f(x)\\,dx$-ийг олоорой.", f"The figure shows the graph of $y = f(x)$ for ${a} \\le x \\le {b}$. The graph is symmetric about the point $P{pt(h, k)}$. Find $\\int_{{{a}}}^{{{b}}} f(x)\\,dx$.",
             n(r), [(n(k), "integral-only", ("Энэ нь дундаж утга. Интеграл болгохын тулд завсрын уртаар үржүүлнэ.", "That is the average value. Multiply by the length of the interval to get the integral.")), (n(0), "signed", ("$P$ цэг $x$ тэнхлэг дээр байсан бол тэг гарах байсан.", "It would be zero if $P$ were on the $x$-axis.")), (n(w * k), "one-piece", ("Завсрын зөвхөн хагас уртыг авчээ.", "Only half of the length of the interval was used."))],
             (f"$y = {k}$ шулуунаас дээш ба доош орших хэсгүүд тэнцүү. Иймд интеграл нь ${par(k)} \\cdot {2*w} = {r}$.", f"The parts above and below the line $y = {k}$ are equal. So the integral is ${par(k)} \\cdot {2*w} = {r}$."),
             ("$P$ цэгээр хэвтээ шулуун татаж, түүнээс дээш ба доош орших хэсгүүдийг жишээрэй.", "Draw a horizontal line through $P$ and compare the parts above and below it."), [f"Eq({I(f'{k}+{S(c)}*((x-({h}))**3-{d}*(x-({h})))', a, b)}, {r})"],
             fig=plane(x=G6, y=G6, paths=curve(f, (a, b), G6), points=[(h, k, "P"), (a, int(ea)), (b, int(eb))]))


@Fp.kind("figure", 2, [(4,), (2,), (6,)])
def _(d):
    h = d // 2
    r = Q(d ** 3, 12)
    f, g = (lambda u: u * u), (lambda u: (u - d) ** 2)
    same(r, (f, 0, h), (g, h, d))
    X, Y = ((-2, 6), (0, 8)) if d < 6 else ((-2, 8), (0, 10))
    return P(f"Зурагт $y = x^2$ (улбар шар) ба $y = (x - {d})^2$ (цэнхэр) параболуудыг үзүүлжээ. Параболууд ба $x$ тэнхлэгээр хашигдсан, будсан дүрсийн талбайг олоорой.", f"The figure shows the parabolas $y = x^2$ (orange) and $y = (x - {d})^2$ (blue). Find the area of the shaded region bounded by the two parabolas and the $x$-axis.",
             n(r), [(n(r / 2), "one-piece", ("Энэ нь дүрсийн зөвхөн нэг тал.", "That is only one half of the region.")), (n(Q(d ** 3, 3)), "arith", (f"$y = x^2$-ийг $x = {d}$ хүртэл интегралчилжээ. Дээд хил нь $x = {h}$ үед солигдоно.", f"$y = x^2$ was integrated as far as $x = {d}$. The upper edge changes at $x = {h}$.")), (n(Q(d ** 3, 8)), "arith", ("Энэ нь ижил оройтой гурвалжны талбай. Параболууд гурвалжны хажуугаас доогуур явна.", "That is the area of the triangle with the same corners. The parabolas run below its sides."))],
             (f"Параболууд $x = {h}$ үед огтлолцоно. Дүрс $x = {h}$ шулууны хувьд тэгш хэмтэй: $2\\int_0^{{{h}}} x^2\\,dx = 2 \\cdot {rat(r/2)} = {rat(r)}$.", f"The parabolas meet at $x = {h}$. The region is symmetric about the line $x = {h}$: $2\\int_0^{{{h}}} x^2\\,dx = 2 \\cdot {rat(r/2)} = {rat(r)}$."),
             ("Дүрсийг тэнцүү хоёр хэсэгт хуваах босоо шулууныг олоорой.", "Find the vertical line that cuts the region into two equal parts."), [f"Eq({I('x**2', 0, h)} + {I(f'(x-{d})**2', h, d)}, {S(r)})"],
             fig=plane(x=X, y=Y, **two(curve(f, X, Y, 120), curve(g, X, Y, 120)), regions=[between(lambda u: min(f(u), g(u)), lambda u: 0, 0, d)]))


@Fp.kind("figure", 2, [(2,), (4,), (6,)])
def _(R_):
    a, b = Q(R_ * R_, 4), Q(R_ * R_, 2)
    co = lambda v: "\\pi" if v == 1 else f"{rat(v)}\\pi"
    r = a * sp.pi - b
    f, g = (lambda u: math.sqrt(max(0, R_ * R_ - u * u)) if u <= R_ else None), (lambda u: R_ - u)
    same(r, (lambda u: mpmath.sqrt(R_ * R_ - u * u) - (R_ - u), 0, R_))
    X = (0, R_ + 2)
    e = f"\\sqrt{{{R_*R_} - x^2}}"
    return P(f"Зурагт $y = {e}$ муруй ($0 \\le x \\le {R_}$, улбар шар) ба $y = {R_} - x$ шулуун (цэнхэр) дүрс хашжээ. Будсан талбайг олоорой. $\\pi$-г хариунд үлдээгээрэй.", f"In the figure the curve $y = {e}$ ($0 \\le x \\le {R_}$, orange) and the line $y = {R_} - x$ (blue) enclose a region. Find the shaded area. Leave $\\pi$ in the answer.",
             f"${co(a)} - {rat(b)}$", [(f"${co(a)}$", "arith", ("Энэ нь дөрөвний нэг дугуйн талбай. Шулууны доорх гурвалжныг хасаарай.", "That is the whole quarter disc. Take away the triangle under the line.")), (f"${co(2*a)} - {rat(b)}$", "arith", ("Хагас дугуйн талбайг авчээ. $x \\ge 0$ үед зөвхөн дөрөвний нэг нь байна.", "The area of a half disc was used. For $x \\ge 0$ there is only a quarter.")), (f"${co(a)} - {rat(2*b)}$", "arith", ("Гурвалжны биш, квадратын талбайг хасжээ.", "The area of a square was subtracted, not of a triangle."))],
             (f"$y = {e}$ нь ${R_}$ радиустай тойргийн дөрөвний нэг нум. Дөрөвний нэг дугуйн талбай $\\frac{{\\pi \\cdot {R_}^2}}{{4}} = {co(a)}$. Гурвалжны талбай $\\frac{{{R_} \\cdot {R_}}}{{2}} = {rat(b)}$. Ялгавар ${co(a)} - {rat(b)}$.", f"$y = {e}$ is a quarter of the circle of radius ${R_}$: area $\\frac{{\\pi \\cdot {R_}^2}}{{4}} = {co(a)}$. The triangle has area $\\frac{{{R_} \\cdot {R_}}}{{2}} = {rat(b)}$. The difference is ${co(a)} - {rat(b)}$."),
             ("Энэ муруй ямар дүрсийн нэг хэсэг вэ?", "This curve is part of a well known shape. What is it?"), [f"Eq(simplify({I(f'sqrt({R_*R_}-x**2)', 0, R_)} - {I(f'{R_}-x', 0, R_)} - ({r})), 0)"],
             fig=plane(x=X, y=X, **two([[(round(R_ * math.sin(math.pi / 2 * i / 60), 4), round(R_ * math.cos(math.pi / 2 * i / 60), 4)) for i in range(61)]], [[(0, R_), (R_, 0)]]), regions=[[(round(R_ * math.sin(math.pi / 2 * i / 60), 4), round(R_ * math.cos(math.pi / 2 * i / 60), 4)) for i in range(61)]]))


@Fp.kind("modelling", 2, [(30,), (15,), (60,)])
def _(a):
    r = Q(a * a, 3)
    f, g = (lambda u: math.sqrt(a * max(u, 0))), (lambda u: u * u / a)
    same(r, (lambda u: mpmath.sqrt(a * u) - u * u / a, 0, a))
    X = (0, a)
    st = a // 3
    e1, e2 = f"y = \\sqrt{{{a}x}}", f"y = \\frac{{x^2}}{{{a}}}"
    s1 = [[(round(a * (i / 80) ** 2, 4), round(a * i / 80, 4)) for i in range(81)]]
    return P(f"Талын урт нь ${a}$ см квадрат хавтан дээр навч зурав. Навчны дээд ирмэг нь ${e1}$ (улбар шар), доод ирмэг нь ${e2}$ (цэнхэр) муруй, $x$ ба $y$ сантиметрээр. Навчны талбайг см²-ээр олоорой.", f"A leaf is drawn on a square tile with side ${a}$ cm. Its upper edge is the curve ${e1}$ (orange) and its lower edge ${e2}$ (blue), with $x$ and $y$ in centimetres. Find the area of the leaf in cm².",
             f"${big(r)}$", [(f"${big(2*r)}$", "arith", ("Энэ нь дээд муруйн доорх бүх талбай. Доод муруйн доорхыг хасаагүй байна.", "That is the whole area under the upper curve. The part under the lower one was not taken away.")), (f"${rat(r/2)}$", "one-piece", ("Энэ нь хавтангийн диагналиар хуваасан навчны зөвхөн нэг тал.", "That is one half of the leaf, cut along the diagonal of the tile.")), (f"${rat(Q(a*a, 2))}$" if a % 2 else f"${big(a*a//2)}$", "arith", ("Энэ нь хавтангийн яг хагас. Навч түүнээс бага.", "That is exactly half of the tile. The leaf is smaller."))],
             (f"$\\int_0^{{{a}}} \\sqrt{{{a}x}}\\,dx = {rat(2*r)}$, $\\int_0^{{{a}}} \\frac{{x^2}}{{{a}}}\\,dx = {rat(r)}$. Навчны талбай ${rat(2*r)} - {rat(r)} = {rat(r)}$ см², хавтангийн гуравны нэг.", f"$\\int_0^{{{a}}} \\sqrt{{{a}x}}\\,dx = {rat(2*r)}$, $\\int_0^{{{a}}} \\frac{{x^2}}{{{a}}}\\,dx = {rat(r)}$. The leaf has area ${rat(2*r)} - {rat(r)} = {rat(r)}$ cm², a third of the tile."),
             ("Дээд муруй $y = x$ шулууны хувьд доод муруйтай тэгш хэмтэй. Квадрат ямар хэсгүүдэд хуваагдсаныг хараарай.", "The upper curve is the mirror image of the lower one in the line $y = x$. See how the square is divided."), [f"Eq(simplify({a}**2 - 2*{I(f'x**2/{a}', 0, a)}), {r})"],
             fig=plane(x=X, y=X, xStep=st, yStep=st, **two(s1, curve(g, X, X)), regions=[s1[0] + [(round(a - a * i / 60, 4), round(g(a - a * i / 60), 4)) for i in range(61)]]))


@Fp.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    tf, tg_, ff, gg, hi, cut, r, first, sig, noin, es, H, C_ = [
        ("\\sin x", "\\sin 2x", math.sin, lambda u: math.sin(2 * u), 1, Q(1, 3), "\\frac{5}{2}", "\\frac{1}{4}", "2", "4", ("sin(x)", "sin(2*x)"), "\\pi", "\\frac{\\pi}{3}"),
        ("\\cos x", "\\sin 2x", math.cos, lambda u: math.sin(2 * u), Q(1, 2), Q(1, 6), "\\frac{1}{2}", "\\frac{1}{4}", "0", "1", ("cos(x)", "sin(2*x)"), "\\frac{\\pi}{2}", "\\frac{\\pi}{6}"),
        ("\\cos x", "\\cos 2x", math.cos, lambda u: math.cos(2 * u), 1, Q(2, 3), "\\frac{3\\sqrt{3}}{2}", "\\frac{3\\sqrt{3}}{4}", "0", "2\\sqrt{3}", ("cos(x)", "cos(2*x)"), "\\pi", "\\frac{2\\pi}{3}")][i]
    val = [Q(5, 2), Q(1, 2), 3 * sp.sqrt(3) / 2][i]
    p1 = [Q(1, 4), Q(1, 4), 3 * sp.sqrt(3) / 4][i]
    MP = {"sin(x)": mpmath.sin, "cos(x)": mpmath.cos, "sin(2*x)": lambda u: mpmath.sin(2 * u), "cos(2*x)": lambda u: mpmath.cos(2 * u)}
    d = lambda u: MP[es[0]](u) - MP[es[1]](u)
    same(val, (d, 0, cut * sp.pi), (d, cut * sp.pi, hi * sp.pi))
    same(p1, (d, 0, cut * sp.pi))
    second = ["\\frac{9}{4}", "\\frac{1}{4}", "\\frac{3\\sqrt{3}}{4}"][i]
    return P(f"Зурагт $y = {tf}$ (улбар шар) ба $y = {tg_}$ (цэнхэр) графикийг үзүүлжээ. $0 \\le x \\le {H}$ үед тэдгээрийн хоорондох нийт талбайг олоорой. Өнцгийг радианаар авч, хариуг яг утгаар нь бичээрэй.", f"The figure shows the graphs of $y = {tf}$ (orange) and $y = {tg_}$ (blue). Find the total area between them for $0 \\le x \\le {H}$. Angles are in radians. Give the exact value.",
             f"${r}$", [(f"${sig}$", "signed"), (f"${first}$", "one-piece", (f"Энэ нь зөвхөн $x = {C_}$ хүртэлх хэсэг.", f"That is only the part up to $x = {C_}$.")), (f"${noin}$", "arith", (f"${tg_}$-ийн эх функцэд $\\frac{{1}}{{2}}$ үржүүлэгчийг орхижээ.", f"The factor $\\frac{{1}}{{2}}$ is missing in the antiderivative of ${tg_}$."))],
             (f"Графикууд завсар дотор $x = {C_}$ үед огтлолцоно. Түүнээс зүүн талын талбай ${first}$, баруун талынх ${second}$. Нийт ${r}$.", f"Inside the interval the graphs cross at $x = {C_}$. The area to the left of it is ${first}$ and to the right ${second}$. In all ${r}$."),
             ("Огтлолцох $x$-ийг давхар өнцгийн томьёогоор олоод хоёр хэсэгт хуваагаарай.", "Find where they cross with the double-angle formula and split there."),
             [f"Eq(simplify(Abs({I(es[0]+'-'+es[1], 0, f'{S(cut)}*pi')}) + Abs({I(es[0]+'-'+es[1], f'{S(cut)}*pi', f'{S(Q(hi))}*pi')}) - ({val})), 0)"],
             fig=gf([ff, gg], 0, hi, Q(1, 6), (-1, 1), blue=(1,), every=2 if i != 1 else 1))


@Fp.kind("figure", 3, [(4,), (6,), (10,)])
def _(R_):
    r = Q(R_, 2)
    same(r * sp.pi, (lambda u: mpmath.sqrt(R_ * R_ - u * u) * 2 / (2 * R_), -R_, 0), (lambda u: mpmath.sqrt(R_ * R_ - u * u) * 2 / (2 * R_), 0, R_))
    p, o = {"O": (0, 0), "L": (-4, 0), "M": (4, 0)}, [circle("O", 4), seg("L", "M", dashed=True)]
    for i in range(1, 12):
        u = -4 + 8 * i / 12
        v = math.sqrt(16 - u * u)
        p[f"a{i}"], p[f"b{i}"] = (u, -v), (u, v)
        o.append(seg(f"a{i}", f"b{i}", color="blue"))
    return P(f"${R_}$ радиустай дугуйн хэвтээ диаметрийн цэг бүрээр босоо хөвч татав. Зурагт хэдхэн хөвчийг үзүүлжээ. Төвийг $0$ гэж авч, диаметрийн $x$ цэгээр ($-{R_} \\le x \\le {R_}$) өнгөрөх хөвчийн уртыг $L(x)$ гэе. $L$ функцийн дундаж утгыг олоорой. $\\pi$-г хариунд үлдээгээрэй.",
             f"A vertical chord is drawn through every point of the horizontal diameter of a disc of radius ${R_}$. The figure shows a few of them. Take the centre as $0$. The chord through the point $x$ of the diameter ($-{R_} \\le x \\le {R_}$) has length $L(x)$. Find the average value of $L$. Leave $\\pi$ in the answer.",
             f"${rat(r)}\\pi$", [(n(R_), "ends", ("Хамгийн богино ба хамгийн урт хөвчийн дунджийг авчээ. Урт хөвч илүү олон.", "This averages the shortest and the longest chord. There are more long chords than short ones.")), (f"${R_*R_}\\pi$", "integral-only", ("Энэ нь дугуйн талбай, өөрөөр хэлбэл $L$-ийн интеграл. Диаметрийн уртад хуваана.", "That is the area of the disc, which is the integral of $L$. Divide by the length of the diameter.")), (f"${R_}\\pi$", "arith", ("Радиуст хуваажээ. Завсрын урт нь диаметр.", "This was divided by the radius. The length of the interval is the diameter."))],
             (f"$L$-ийн интеграл нь дугуйн талбай $\\pi \\cdot {R_}^2 = {R_*R_}\\pi$. Завсрын урт ${2*R_}$. Дундаж утга $\\frac{{{R_*R_}\\pi}}{{{2*R_}}} = {rat(r)}\\pi$.", f"The integral of $L$ is the area of the disc, $\\pi \\cdot {R_}^2 = {R_*R_}\\pi$. The length of the interval is ${2*R_}$. The average value is $\\frac{{{R_*R_}\\pi}}{{{2*R_}}} = {rat(r)}\\pi$."),
             ("Бүх хөвчийн уртын интеграл ямар дүрсийн талбай вэ?", "The integral of the lengths of all the chords is the area of what shape?"), [f"Eq(simplify({I(f'2*sqrt({R_*R_}-x**2)', -R_, R_)}/{2*R_} - {S(r)}*pi), 0)"], fig=geo_fig(p, o, height=170))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олох", "Find the mistake"),
         ("Бодолтын алдааг олж, асуусан зөв хариуг бичнэ.", "Find what went wrong and write the correct answer that is asked for."),
         ("Талбай, туулсан зам, дундаж утгын бодолтын түгээмэл алдааг олж засах.", "Find and correct the usual mistakes with area, distance and average value."),
         ("Тэмдэг солигдох цэг, эхний утга, завсрын урт гурвыг эхэлж шалгаарай.", "Check three things first: where the sign changes, the starting value, and the length of the interval."))


@G.kind("find-the-mistake", 1, [([2, 1], 2, 7, 5), ([6, -4], 1, 3, 4), ([-2, 10], 3, 20, 6)])
def _(c, a, s0, b):
    s = pe(ic(c), t)
    at = lambda u: s.subs(t, u)
    bad, ch = at(b), at(b) - at(a)
    r = s0 + ch
    assert abs(mpmath.quad(fc(c), [a, b]) + s0 - r) < 1e-9
    return P(f"Цэг $v(t) = {pol(c, 't')}$ м/с хурдтай шулуунаар хөдөлнө. $t = {a}$ үед координат нь ${s0}$ м. Тэмүүлэн $t = {b}$ үеийн координатыг $\\int_0^{{{b}}} v(t)\\,dt = {rat(bad)}$ м гэж олжээ. Энэ буруу. Зөв координатыг метрээр олоорой.", f"A point moves along a line with velocity $v(t) = {pol(c, 't')}$ m/s. At $t = {a}$ its coordinate is ${s0}$ m. Temuulen found its coordinate at $t = {b}$ as $\\int_0^{{{b}}} v(t)\\,dt = {rat(bad)}$ m. This is wrong. Find the correct coordinate in metres.",
             n(r), [(n(bad), "no-start", ("Энэ нь Тэмүүлэний хариу. Координат $t = 0$ үед тэг байсан гэж үзсэн байна.", "That is Temuulen's answer. It supposes that the coordinate was zero at $t = 0$.")), (n(ch), "no-start", (f"Энэ нь $t = {a}$ үеэс хойшхи шилжилт. ${s0}$ м координатыг нэмнэ.", f"That is the displacement since $t = {a}$. Add the coordinate ${s0}$ m.")), (n(s0 + bad), "arith", (f"Интегралыг $0$-ээс авчээ. Координат $t = {a}$ үед мэдэгдэж байгаа тул тэндээс эхэлнэ.", f"The integral starts from $0$. The coordinate is known at $t = {a}$, so start there."))],
             (f"$s({b}) = s({a}) + \\int_{{{a}}}^{{{b}}} v(t)\\,dt = {s0} {sg(ch)} = {rat(r)}$ м.", f"$s({b}) = s({a}) + \\int_{{{a}}}^{{{b}}} v(t)\\,dt = {s0} {sg(ch)} = {rat(r)}$ m."),
             (f"Координат мэдэгдэж байгаа агшнаас эхэлж шилжилтийг олоорой.", "Start the displacement from the moment at which the coordinate is known."), [f"Eq({s0} + {I(pe(c, t), a, b, 't')}, {r})"])


@G.kind("find-the-mistake", 1, [([-2, 8], 6), ([-4, 12], 5), ([3, 0, -27], 4)])
def _(c, T):
    s = pe(ic(c), t)
    z = [q for q in sp.solve(pe(c, t), t) if q > 0][0]
    d1, d2 = s.subs(t, z), s.subs(t, T) - s.subs(t, z)
    disp, r = d1 + d2, abs(d1) + abs(d2)
    same(r, (fc(c), 0, z), (fc(c), z, T))
    return P(f"Цэг шулуунаар $v(t) = {pol(c, 't')}$ м/с хурдтай хөдөлнө. Номин $0 \\le t \\le {T}$ хугацааны нийт туулсан замыг $\\left|\\int_0^{{{T}}} v(t)\\,dt\\right| = {abs(disp)}$ м гэжээ. Энэ буруу. Зөв хариуг метрээр олоорой.", f"A point moves along a line with velocity $v(t) = {pol(c, 't')}$ m/s. Nomin gives the total distance for $0 \\le t \\le {T}$ as $\\left|\\int_0^{{{T}}} v(t)\\,dt\\right| = {abs(disp)}$ m. This is wrong. Find the correct distance in metres.",
             n(r), [(n(abs(disp)), "displacement", ("Модулийг интегралын гадна тавьжээ. Хэсгүүд аль хэдийн хорогдсон байна.", "The modulus is outside the integral. By then the parts have already cancelled.")), (n(abs(d1)), "one-piece", (f"Энэ нь зөвхөн $t = {z}$ хүртэл туулсан зам.", f"That is only the distance up to $t = {z}$.")), (n(abs(d2)), "one-piece", (f"Энэ нь зөвхөн $t = {z}$ үеэс хойш туулсан зам.", f"That is only the distance after $t = {z}$."))],
             (f"$t = {z}$ үед цэг эргэнэ. $\\int_0^{{{z}}} v\\,dt = {d1}$, $\\int_{{{z}}}^{{{T}}} v\\,dt = {d2}$. Нийт ${abs(d1)} + {abs(d2)} = {r}$ м.", f"At $t = {z}$ the point turns round. $\\int_0^{{{z}}} v\\,dt = {d1}$, $\\int_{{{z}}}^{{{T}}} v\\,dt = {d2}$. In all ${abs(d1)} + {abs(d2)} = {r}$ m."),
             ("$v(t) = 0$ байх агшинд хуваагаарай.", "Split at the moment when $v(t) = 0$."), [f"Eq(Abs({I(pe(c, t), 0, z, 't')}) + Abs({I(pe(c, t), z, T, 't')}), {r})", f"Eq(Abs({I(pe(c, t), 0, T, 't')}), {abs(disp)})"])


@G.kind("find-the-mistake", 2, [("3x^2", 3 * x ** 2, 0, 4, "16", "24", "64", "12"), ("\\sqrt{x}", sp.sqrt(x), 0, 9, "2", "\\frac{3}{2}", "18", "\\frac{3\\sqrt{2}}{2}"), ("3x^2 - 6x", 3 * x ** 2 - 6 * x, 1, 5, "13", "21", "52", "9")])
def _(tx, e, a, b, r, en, J, mid):
    assert abs(mpmath.quad(lambda u: sp.N(e.subs(x, u)), [a, b]) / (b - a) - int(r)) < 1e-6
    ea, eb = e.subs(x, a), e.subs(x, b)
    return P(f"Болд $f(x) = {tx}$ функцийн ${a} \\le x \\le {b}$ дээрх дундаж утгыг $\\frac{{f({a}) + f({b})}}{{2}} = {en}$ гэж олжээ. Энэ буруу. Зөв дундаж утгыг олоорой.", f"Bold found the average value of $f(x) = {tx}$ for ${a} \\le x \\le {b}$ as $\\frac{{f({a}) + f({b})}}{{2}} = {en}$. This is wrong. Find the correct average value.",
             f"${r}$", [(f"${en}$", "ends"), (f"${J}$", "integral-only"), (f"${mid}$", "arith", ("Энэ нь завсрын дунд цэг дээрх утга. Шугаман биш функцэд энэ нь дундаж утга биш.", "That is the value at the middle of the interval. For a function that is not linear it is not the average."))],
             (f"$\\frac{{1}}{{{b-a}}}\\int_{{{a}}}^{{{b}}} {tx if '-' not in tx else f'({tx})'}\\,dx = \\frac{{1}}{{{b-a}}} \\cdot {J} = {r}$.",) * 2,
             ("Функц хоёр захын хооронд ямар утга авахыг интеграл тооцоолно.", "It is the integral that takes in the values between the two ends."), [f"Eq({I(e, a, b)}/{b-a}, {r})", f"Eq(({ea}+{eb})/2, {S(Q(ea+eb)/2)})"])


@G.kind("find-the-mistake", 2, [([1, -1, 0, 0], [2, 0], (-1, 0, 2)), ([1, 0, -3, 0], [2, 0, 0], (-1, 0, 3)), ([1, 0, -8, 0], [2, 0, 0], (-2, 0, 4))])
def _(c, l, rt):
    d = sp.expand(pe(c) - pe(l))
    assert sorted(sp.solve(d, x)) == list(rt)
    A1, A2 = [sp.integrate(d, (x, p, q)) for p, q in zip(rt, rt[1:])]
    r, bad = abs(A1) + abs(A2), abs(A1 + A2)
    D_ = [Q(sp.Poly(d, x).coeff_monomial(x ** k)) for k in (3, 2, 1, 0)]
    same(r, (fc(D_), rt[0], rt[1]), (fc(D_), rt[1], rt[2]))
    J = lambda p, q: f"\\int_{{{p}}}^{{{q}}} ({pol(D_)})\\,dx"
    return P(f"$y = {pol(c)}$ ба $y = {pol(l)}$ графикууд $x$ нь ${rt[0]}$, ${rt[1]}$, ${rt[2]}$ байхад огтлолцоно. Анужин хашигдсан нийт талбайг $\\left|{J(rt[0], rt[2])}\\right| = {rat(bad)}$ гэж олжээ. Энэ буруу. Зөв талбайг олоорой.",
             f"The graphs of $y = {pol(c)}$ and $y = {pol(l)}$ meet where $x$ is ${rt[0]}$, ${rt[1]}$, ${rt[2]}$. Anujin found the total enclosed area as $\\left|{J(rt[0], rt[2])}\\right| = {rat(bad)}$. This is wrong. Find the correct area.",
             n(r), [(n(bad), "signed"), (n(abs(A2)), "one-piece", ("Энэ нь зөвхөн $x > 0$ талын дүрс.", "That is only the region on the side $x > 0$.")), (n(abs(A1)), "one-piece", ("Энэ нь зөвхөн $x < 0$ талын дүрс.", "That is only the region on the side $x < 0$."))],
             (f"$x = 0$ үед дээд муруй солигдоно. ${J(rt[0], 0)} = {rat(A1)}$, ${J(0, rt[2])} = {rat(A2)}$. Талбай ${rat(abs(A1))} + {rat(abs(A2))} = {rat(r)}$.", f"At $x = 0$ the top curve changes. ${J(rt[0], 0)} = {rat(A1)}$, ${J(0, rt[2])} = {rat(A2)}$. The area is ${rat(abs(A1))} + {rat(abs(A2))} = {rat(r)}$."),
             ("Гурван огтлолцол хоёр дүрс үүсгэнэ. Дүрс бүрийг тусад нь интегралчлаарай.", "Three crossings make two regions. Integrate each one on its own."), [f"Eq(Abs({I(d, rt[0], 0)}) + Abs({I(d, 0, rt[2])}), {S(r)})", f"Eq(Abs({I(d, rt[0], rt[2])}), {S(bad)})"])


@G.kind("find-the-mistake", 2, [
    ("y = x^2", "y = x + 6", ["x = -2,\\ x = 3", "\\int_{-2}^{3} (x^2 - x - 6)\\,dx", "\\left[\\frac{x^3}{3} - \\frac{x^2}{2} - 6x\\right]_{-2}^{3}", "-\\frac{125}{6}"], 2, "\\frac{125}{6}"),
    ("y = x^2", "y = 4x - 3", ["x = 1,\\ x = 3", "\\int_{1}^{3} (4x - 3 - x^2)\\,dx", "\\left[4x^2 - 3x - \\frac{x^3}{3}\\right]_{1}^{3}", "\\frac{52}{3}"], 3, "\\frac{4}{3}"),
    ("y = x^2 - 4", "y = 2x - 1", ["x = -2,\\ x = 2", "\\int_{-2}^{2} (2x + 3 - x^2)\\,dx", "\\left[x^2 + 3x - \\frac{x^3}{3}\\right]_{-2}^{2}", "\\frac{20}{3}"], 1, "\\frac{32}{3}")])
def _(f, g, L, r, good):
    T = lambda a, b, nm: table([a, b], [[f"${i+1}$", nm[i] + f"${L[i]}$"] for i in range(4)])
    hm = ("Хязгаар: ", "Талбай: ", "Эх функц: ", "Хариу: ")
    he = ("Limits: ", "Area: ", "Antiderivative: ", "Answer: ")
    ex = {1: ("Дүрсийг хоёр муруй хашина. $x^2 - 4 = 2x - 1$ тэгшитгэлээс $x = -1$, $x = 3$. Сурагч параболын $x$ тэнхлэгтэй огтлолцох цэгийг авчээ", "The two graphs bound the region: $x^2 - 4 = 2x - 1$ gives $x = -1$, $x = 3$. The pupil took the $x$-intercepts of the parabola"),
          2: ("$-2 < x < 3$ үед $y = x + 6$ шулуун дээд талд байрлана. Сурагч доод муруйгаас дээдийг хасчээ", "For $-2 < x < 3$ the line $y = x + 6$ is on top. The pupil subtracted the top from the bottom"),
          3: ("$4x$-ийн эх функц $2x^2$, харин $4x^2$ биш", "An antiderivative of $4x$ is $2x^2$, not $4x^2$")}[r]
    fb = lambda i: ("Энэ мөр өмнөх мөрөөсөө зөв гарсан. Алдаа түүнээс өмнө байна.", "This line follows correctly from the line before it. The mistake comes earlier.") if i > r else ("Энэ мөрөнд алдаа алга. Цааш шалгаарай.", "There is no mistake in this line. Check further on.")
    chk = {1: ["Eq((-1)**2 - 4, 2*(-1) - 1)", "Eq(3**2 - 4, 2*3 - 1)", "Ne((-2)**2 - 4, 2*(-2) - 1)", f"Eq({I('2*x+3-x**2', -1, 3)}, Rational(32,3))", f"Eq({I('2*x+3-x**2', -2, 2)}, Rational(20,3))"],
           2: ["Eq((-2)**2, -2 + 6)", "Eq(3**2, 3 + 6)", "0 + 6 > 0", f"Eq({I('x+6-x**2', -2, 3)}, Rational(125,6))"],
           3: ["Eq(1, 4*1 - 3)", "Eq(3**2, 4*3 - 3)", "Ne(diff(4*x**2, x).subs(x, 1), 4*1)", f"Eq({I('4*x-3-x**2', 1, 3)}, Rational(4,3))", "Eq((4*9-9-9)-(4-3-Rational(1,3)), Rational(52,3))"]}[r]
    return P(f"Сурагч ${f}$ ба ${g}$ графикуудаар хашигдсан дүрсийн талбайг олсон бодолтыг хүснэгтэд өгчээ. Алдаа анх гарсан мөрийн дугаарыг бичээрэй.{T('Мөр', 'Бодолт', hm)}", f"The table shows how a pupil worked out the area enclosed by the graphs of ${f}$ and ${g}$. Write the number of the first line that has a mistake.{T('Line', 'Working', he)}",
             n(r), [(n(i), "arith", fb(i)) for i in (1, 2, 3, 4) if i != r], (f"{ex[0]}. Зөв талбай ${good}$.", f"{ex[1]}. The correct area is ${good}$."),
             ("Эхний мөрийг өгсөн хоёр графиктай, дараагийн мөр бүрийг өмнөх мөртэй нь тулгаж шалгаарай.", "Check line $1$ against the two given graphs, then each later line against the one before it."), chk)


@G.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    A_, So, N = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")
    st = [("$f$ ба $g$ нь $a \\le x \\le b$ үед тасралтгүй ($a < b$). “Хэрэв $\\int_a^b (f(x) - g(x))\\,dx = 0$ бол энэ завсарт хоёр график давхцана.”", "$f$ and $g$ are continuous for $a \\le x \\le b$, where $a < b$. “If $\\int_a^b (f(x) - g(x))\\,dx = 0$, then the two graphs coincide on this interval.”"),
          ("$v(t)$ нь цэгийн тасралтгүй хурд, $a < b$. “$\\left|\\int_a^b v(t)\\,dt\\right|$ нь $\\int_a^b |v(t)|\\,dt$-ээс ихгүй.”", "$v(t)$ is the continuous velocity of a point, where $a < b$. “$\\left|\\int_a^b v(t)\\,dt\\right|$ is not greater than $\\int_a^b |v(t)|\\,dt$.”"),
          ("$a \\le t \\le b$ үед цэгийн тасралтгүй хурд $v(t) < 0$, $a < b$. “Энэ хугацаанд шилжилт ба нийт туулсан зам тэнцүү.”", "For $a \\le t \\le b$, where $a < b$, the continuous velocity of a point is $v(t) < 0$. “In this time the displacement and the total distance are equal.”")][i]
    ans = [So, A_, N][i]
    fb = {A_: [("$f(x) = x$, $g(x) = 0$ функцийг $-1 \\le x \\le 1$ дээр шалгаарай.", "Test $f(x) = x$ and $g(x) = 0$ for $-1 \\le x \\le 1$."), None, ("Шилжилт сөрөг, туулсан зам эерэг байна.", "The displacement is negative and the distance positive.")][i],
          So: [None, ("Урагш ба хойш явсан зам хорогдвол шилжилт багасна, хэзээ ч ихсэхгүй.", "When forward and backward parts cancel, the displacement gets smaller, never larger."), ("Тэмдгийг нь жишээрэй. Сөрөг тоо эерэг тоотой тэнцэхгүй.", "Compare their signs. A negative number cannot equal a positive one.")][i],
          N: [("$f$ ба $g$ ижил функц байж болно. Тэгвэл графикууд давхцана.", "$f$ and $g$ may be the same function. Then the graphs do coincide."), ("Цэг зөвхөн урагш явбал хоёр тоо тэнцүү. Тэгэхэд өгүүлбэр үнэн.", "If the point only goes forward the two numbers are equal, and the statement is true."), None][i]}
    third = [("зөвхөн шугаман функцүүдэд", "only for linear functions"), ("зөвхөн $v(t) > 0$ үед", "only when $v(t) > 0$"), ("зөвхөн хурд тогтмол үед", "only when the velocity is constant")][i]
    tf = [("Шугаман функцүүд ч огтлолцож болно, тэгвэл давхцахгүй.", "Linear functions can cross, and then they do not coincide."), ("Цэг ухрах үед ч энэ үнэн. Модулийн утгуудыг жишээрэй.", "It is true when the point goes backwards as well. Compare the two sizes."), ("Тогтмол сөрөг хурдтай үед ч шилжилт сөрөг гарна.", "With a constant negative velocity the displacement is still negative.")][i]
    ex = [("$f = g$ бол давхцана. Харин $f(x) = x$, $g(x) = 0$, $-1 \\le x \\le 1$ үед интеграл $0$ ч графикууд давхцахгүй. Тэнцүү хоёр хэсэг хорогдсон.", "If $f = g$ they coincide. But for $f(x) = x$, $g(x) = 0$, $-1 \\le x \\le 1$ the integral is $0$ and the graphs do not coincide: two equal pieces cancel."),
          ("Шилжилтийн абсолют утга эхлэл ба төгсгөлийн хоорондох зай. Туулсан зам түүнээс богино байж чадахгүй.", "The size of the displacement is the distance between start and end. The distance travelled cannot be shorter than that."),
          ("Шилжилт $\\int_a^b v\\,dt < 0$, туулсан зам $\\int_a^b |v|\\,dt > 0$. Хоёр тоо эсрэг тэмдэгтэй.", "The displacement is $\\int_a^b v\\,dt < 0$ and the distance $\\int_a^b |v|\\,dt > 0$. They have opposite signs.")][i]
    return P(f"{st[0]} Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", f"{st[1]} How often is this statement true? Answer always, sometimes or never.",
             ans, [(w, "wrong-reason", fb[w]) for w in (A_, So, N) if w != ans] + [(third, "wrong-reason", tf)], ex,
             ("Нэг тодорхой жишээ авч хоёр талыг нь бодоорой.", "Take one definite example and work out both sides."),
             [[f"Eq({I('x', -1, 1)}, 0)"], [f"Abs({I('x', -1, 2)}) <= {I('Abs(x)', -1, 2)}"], [f"{I('-3', 0, 2)} < 0", f"{I('3', 0, 2)} > 0"]][i])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Нэг функц, бүх хэрэгсэл", "One function, every tool"),
         ("Байршлыг уламжлал, хэмжээг интеграл олно. Хариунуудаа хооронд нь тулгаарай.", "The derivative finds where, the integral finds how much. Check the answers against each other."),
         ("Хязгаар, уламжлал, интегралыг нэг бодлогод холбож ашиглах.", "Join limits, derivatives and integrals in one problem."),
         ("Хязгаар, $f'$, $f''$, ноорог, интеграл: нэгийнх нь хариу дараагийнхаа өгөгдөл болно.", "Limits, $f'$, $f''$, a sketch, an integral: the answer of one step is the data of the next."))


@H.kind("multi-step", 2, [(3,), (8,), (15,)])
def _(c):
    a = 1 - int(sp.sqrt(1 + c))
    b = 1 + int(sp.sqrt(1 + c))
    w = b - a
    r = Q(w ** 3, 6)
    d = [-1, 2, c]
    same(r, (fc(d), a, b))
    Fb = pe(ic(d)).subs(x, b)
    return P(f"$f(x) = x^2 - {c}$ функц ба түүний уламжлал $f'(x)$-ийн графикуудаар хашигдсан дүрсийн талбайг олоорой.", f"Find the area enclosed by the graphs of $f(x) = x^2 - {c}$ and of its derivative $f'(x)$.",
             n(r), [(n(-r), "top-bottom"), (n(Fb), "one-piece", (f"Зөвхөн $x = {b}$ үеийн утгыг авчээ. $x = {a}$ үеийн утгыг хасаагүй байна.", f"Only the value at $x = {b}$ was used. The value at $x = {a}$ was not subtracted.")), (n(Q(w * w, 4)), "arith", ("Энэ нь хамгийн өндөр зурвасын өндөр, талбай биш.", "That is the height of the tallest strip, not the area."))],
             (f"$f'(x) = 2x$. $x^2 - {c} = 2x$ тул $x = {a}$, $x = {b}$. Энэ хооронд $f'$-ийн график дээд талд байрлана: $\\int_{{{a}}}^{{{b}}} (2x - x^2 + {c})\\,dx = {rat(r)}$.", f"$f'(x) = 2x$. $x^2 - {c} = 2x$ gives $x = {a}$, $x = {b}$. Between them $f'$ is on top: $\\int_{{{a}}}^{{{b}}} (2x - x^2 + {c})\\,dx = {rat(r)}$."),
             ("Эхлээд уламжлалыг олоод хоёр графикийн огтлолцлыг олоорой.", "First find the derivative, then where the two graphs meet."), [f"Eq({I(f'diff(x**2-{c}, x) - (x**2-{c})', a, b)}, {S(r)})"])


@H.kind("multi-step", 2, [(1, 3, -3), (2, 3, -2), (Q(1, 2), 4, -2)])
def _(a, p, m):
    a = Q(a)
    h = a * p * p
    k = h - m * p
    z = Q(k, -m)
    s1, s2 = a * p ** 3 / 3, h * (z - p) / 2
    r = s1 + s2
    same(r, (lambda u: float(a) * u * u, 0, p), (lambda u: float(k) + m * u, p, z))
    q = pol([a, 0, 0])
    sys_ = f"$x \\le {p}$ үед $f(x) = {q}$, $x > {p}$ үед $f(x) = k - {-m}x$"
    return P(f"{sys_}. $f$ функц $x = {p}$ цэг дээр тасралтгүй. $f$-ийн график ба $x$ тэнхлэгээр хашигдсан дүрсийн талбайг олоорой.", f"$f(x) = {q}$ for $x \\le {p}$ and $f(x) = k - {-m}x$ for $x > {p}$. The function $f$ is continuous at $x = {p}$. Find the area enclosed by the graph of $f$ and the $x$-axis.",
             n(r), [(n(s1), "one-piece", (f"Энэ нь зөвхөн $x \\le {p}$ талын хэсэг.", f"That is only the part with $x \\le {p}$.")), (n(s2), "one-piece", (f"Энэ нь зөвхөн $x > {p}$ талын гурвалжин.", f"That is only the triangle with $x > {p}$.")), (n(3 * s1 + s2), "no-divide", ("Параболын доорх талбайг интегралчлахдаа $3$-т хуваагаагүй байна.", "The area under the parabola was not divided by $3$ when integrating."))],
             (f"Тасралтгүй тул $k - {-m*p} = {rat(h)}$, $k = {rat(k)}$. Шулуун тэнхлэгийг $x = {rat(z)}$ үед огтолно. $\\int_0^{{{p}}} {q}\\,dx = {rat(s1)}$, гурвалжны талбай $\\frac{{1}}{{2}} \\cdot {rat(z-p)} \\cdot {rat(h)} = {rat(s2)}$. Нийт ${rat(r)}$.", f"Continuity gives $k - {-m*p} = {rat(h)}$, $k = {rat(k)}$. The line meets the axis at $x = {rat(z)}$. $\\int_0^{{{p}}} {q}\\,dx = {rat(s1)}$ and the triangle has area $\\frac{{1}}{{2}} \\cdot {rat(z-p)} \\cdot {rat(h)} = {rat(s2)}$. In all ${rat(r)}$."),
             (f"$x = {p}$ үед хоёр хэсэг ижил утга авах нөхцөлөөс $k$-г олоорой.", f"Find $k$ from the condition that both parts have the same value at $x = {p}$."), [f"Eq({S(k)} - {-m}*{p}, {S(a)}*{p}**2)", f"Eq({I(f'{S(a)}*x**2', 0, p)} + {I(f'{S(k)}-{-m}*x', p, S(z))}, {S(r)})"])


@H.kind("multi-step", 3, [(4, 2), (6, 3), (12, 4)])
def _(k, m):
    r = k // 2
    same(r * sp.log(2), (lambda u: k * u / (u * u + m * m), 0, m))
    f = sp.Lambda(x, k * x / (x ** 2 + m * m))
    assert sp.diff(f(x), x).subs(x, m) == 0 and max(float(f(Q(i, 10))) for i in range(200)) <= float(f(m)) + 1e-12
    e = f"\\frac{{{k}x}}{{x^2 + {m*m}}}"
    return P(f"$f(x) = {e}$, $x \\ge 0$ функц $x = a$ үед хамгийн их утгаа авна. $\\int_0^a f(x)\\,dx$-ийг $p\\ln q$ хэлбэрээр олоорой, энд $p$ нь бүхэл, $q$ нь анхны тоо.", f"The function $f(x) = {e}$, $x \\ge 0$, has its greatest value at $x = a$. Find $\\int_0^a f(x)\\,dx$ in the form $p\\ln q$, where $p$ is a whole number and $q$ is prime.",
             f"${r}\\ln 2$", [(f"${k}\\ln 2$", "arith", ("$u = x^2 + \\ldots$ орлуулгад $x\\,dx = \\frac{1}{2}\\,du$. Хагасыг орхижээ.", "With $u = x^2 + \\ldots$ we have $x\\,dx = \\frac{1}{2}\\,du$. The half is missing.")), (f"${r}\\ln {2*m*m}$", "one-piece", ("Зөвхөн дээд хязгаарын утгыг авчээ. $x = 0$ үед логарифм тэг биш.", "Only the value at the upper limit was used. At $x = 0$ the logarithm is not zero.")), (n(Q(k, 2 * m)), "arith", ("Энэ нь функцийн хамгийн их утга. Интегралыг асуусан.", "That is the greatest value of the function. The integral is asked for."))],
             (f"$f'(x) = \\frac{{{k}({m*m} - x^2)}}{{(x^2 + {m*m})^2}} = 0$, $a = {m}$. $\\int_0^{{{m}}} {e}\\,dx = {r}\\left(\\ln {2*m*m} - \\ln {m*m}\\right) = {r}\\ln 2$.",) * 2,
             ("$a$-г ногдворын дүрмээр олоод, дараа нь хуваарийг $u$ гэж орлуулаарай.", "Find $a$ with the quotient rule, then substitute $u$ for the denominator."), [f"Eq(diff({k}*x/(x**2+{m*m}), x).subs(x, {m}), 0)", f"Eq(simplify({r}*log({2*m*m}) - {r}*log({m*m}) - {r}*log(2)), 0)", f"Eq(simplify(diff({r}*log(x**2+{m*m}), x) - {k}*x/(x**2+{m*m})), 0)"])


@H.kind("recall", 3, [("\\sqrt{x^2 + 16}", sp.sqrt(x ** 2 + 16), 3, 1, 5, "\\frac{3}{5}"), ("\\frac{12}{x^2 + 2}", 12 / (x ** 2 + 2), 2, 2, 4, "-\\frac{4}{3}"), ("\\sqrt{x^3 + 1}", sp.sqrt(x ** 3 + 1), 2, 3, 9, "2")])
def _(tx, e, a, m, r, der):
    f = sp.lambdify(x, e, "mpmath")
    assert abs(mpmath.quad(f, [a, a + m * mpmath.mpf(10) ** -6]) * 10 ** 6 - r) < 1e-4
    val = e.subs(x, a)
    h = "h" if m == 1 else f"{m}h"
    third = (n(0), "arith", ("Интеграл тэг рүү тэмүүлэх ч түүнийг $h$ бас тэг рүү тэмүүлэх тоонд хувааж байна.", "The integral goes to zero, but it is divided by $h$, which goes to zero too."))
    L = f"\\lim_{{h \\to 0}} \\frac{{1}}{{h}}\\int_{{{a}}}^{{{a} + {h}}} {tx}\\,dx"
    w = [third, (f"${der}$", "arith", ("Энэ нь интегралын доорх функцийн уламжлал. Энд функцийн өөрийнх нь утга гарна.", "That is the derivative of the function under the integral. What comes out here is a value of the function itself."))]
    w.append((n(val), "arith", (f"Завсрын урт нь $h$ биш, ${h}$.", f"The length of the interval is ${h}$, not $h$.")) if m > 1 else (n(val - e.subs(x, 0)), "arith", ("$x = 0$ үеийн утгыг хасах шаардлагагүй. Дундаж утга ямар тоо руу тэмүүлэхийг хараарай.", "There is no need to subtract the value at $x = 0$. See what number the average value goes to.")))
    ex = (f"Маш богино завсарт $f(x) = {tx}$ бараг өөрчлөгдөхгүй. Дундаж утга нь $f({a}) = {rat(val)}$ руу тэмүүлнэ", f"On a very short interval $f(x) = {tx}$ hardly changes. Its average value goes to $f({a}) = {rat(val)}$")
    if m > 1:
        ex = (ex[0] + f". Завсрын урт ${h}$ тул хязгаар ${m} \\cdot {rat(val)} = {r}$", ex[1] + f". The interval has length ${h}$, so the limit is ${m} \\cdot {rat(val)} = {r}$")
    return P(f"${L}$ хязгаарыг олоорой.", f"Find ${L}$.", n(r), w, (ex[0] + ".", ex[1] + "."),
             ("Эх функцийг олох хэрэггүй. Богино завсар дээрх дундаж утгыг бодоорой.", "No antiderivative is needed. Think of the average value on a short interval."), [f"Eq({m}*({e}).subs(x, {a}), {r})"])


@H.kind("reverse", 3, [(3,), (4,), (6,)])
def _(p):
    r = Q(p ** 4, 12)
    same(r, (lambda u: u * (u - p) ** 2, 0, p))
    mx = Q(4 * p ** 3, 27)
    a, b = -2 * p, p * p
    return P(f"$y = x^3 + ax^2 + bx$ функцийн график $x$ тэнхлэгийг $x = {p}$ цэгт шүргэнэ. График ба $x$ тэнхлэгээр хашигдсан дүрсийн талбайг олоорой.", f"The graph of $y = x^3 + ax^2 + bx$ touches the $x$-axis at $x = {p}$. Find the area enclosed by the graph and the $x$-axis.",
             n(r), [(n(Q(p ** 3, 6)), "arith", (f"$x = {p}$ нь давхар язгуур. $(x - {p})$ үржигдэхүүн квадрат зэрэгтэй орно.", f"$x = {p}$ is a double root. The factor $(x - {p})$ is squared.")), (n(Q(p ** 4, 4)), "arith", (f"Зөвхөн $x^3$-ийн интегралыг олжээ. Бусад хоёр гишүүн үлдсэн.", "Only the integral of $x^3$ was found. The other two terms are left out.")), (n(mx), "arith", ("Энэ нь локал максимумын утга, талбай биш.", "That is the local maximum value, not the area."))],
             (f"Тэнхлэгийг шүргэх тул $y = x(x - {p})^2 = {pol([1, a, b, 0])}$. $\\int_0^{{{p}}} ({pol([1, a, b, 0])})\\,dx = {rat(r)}$.", f"It touches the axis, so $y = x(x - {p})^2 = {pol([1, a, b, 0])}$. $\\int_0^{{{p}}} ({pol([1, a, b, 0])})\\,dx = {rat(r)}$."),
             ("Шүргэх цэгт олон гишүүнт давхар язгууртай. Нөгөө язгуур нь $x = 0$.", "At a point of touching the polynomial has a double root. The other root is $x = 0$."), [f"Eq(expand(x*(x-{p})**2), {pe([1, a, b, 0])})", f"Eq({I(pe([1, a, b, 0]), 0, p)}, {S(r)})"])


@H.kind("multi-step", 3, [([1, -1, 0, 0], 1), ([1, 0, 0, 0], 1), ([1, 0, -3, 0], 2)])
def _(c, a):
    f = pe(c)
    m = sp.diff(f, x).subs(x, a)
    l = [m, f.subs(x, a) - m * a]
    d = sp.expand(f - pe(l))
    o = [q for q in sp.solve(d, x) if q != a][0]
    w = a - o
    r = Q(w ** 4, 12)
    assert sp.expand(d - (x - a) ** 2 * (x - o)) == 0
    D_ = [Q(sp.Poly(d, x).coeff_monomial(x ** k)) for k in (3, 2, 1, 0)]
    same(r, (fc(D_), o, a))
    part = abs(sp.integrate(d, (x, 0, a)))
    return P(f"$y = {pol(c)}$ муруйд $x = {a}$ цэгт татсан шүргэгч муруйг дахин нэг цэгт огтолно. Муруй ба энэ шүргэгчээр хашигдсан дүрсийн талбайг олоорой.", f"The tangent to the curve $y = {pol(c)}$ at $x = {a}$ meets the curve at one more point. Find the area enclosed by the curve and this tangent.",
             n(r), [(n(part), "one-piece", ("$x = 0$ цэгээс эхэлжээ. Дүрс нөгөө огтлолцлын цэгээс эхэлнэ.", "This starts at $x = 0$. The region starts at the other crossing.")), (n(-r), "top-bottom"), (n(Q(w ** 3, 6)), "arith", ("Шүргэлтийн цэг давхар язгуур болохыг тооцоогүй байна.", "The point of tangency is a double root. That was not taken into account.")), (n(sp.integrate(sp.expand(f + pe(l)), (x, o, a))), "arith", ("Хоёр функцийг нэмжээ. Өндөр нь ялгавар.", "The two functions were added. The height is a difference."))],
             (f"Шүргэгч $y = {lin(*l)}$. ${pol(c)} = {par(0) if l == [0, 0] else lin(*l)}$ тэгшитгэлээс $x = {a}$ ба $x = {o}$. $\\int_{{{o}}}^{{{a}}} ({pol(D_)})\\,dx = {rat(r)}$.", f"The tangent is $y = {lin(*l)}$. The equation ${pol(c)} = {par(0) if l == [0, 0] else lin(*l)}$ gives $x = {a}$ and $x = {o}$. $\\int_{{{o}}}^{{{a}}} ({pol(D_)})\\,dx = {rat(r)}$."),
             (f"Шүргэлтийн цэгт тэгшитгэл давхар язгууртай тул $(x {sg(-a)})^2$ үржигдэхүүн гарна.", f"At the point of tangency the equation has a double root, so $(x {sg(-a)})^2$ is a factor."), [f"Eq({I(d, o, a)}, {S(r)})", f"Eq(({d}).subs(x, {o}), 0)"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Эдгээр бодлого хэд хэдэн санаа зэрэг шаардана.", "These problems need several ideas at once."),
         ("Тэгш хэм, уламжлал, интегралыг хослуулсан хүнд бодлогыг бодох.", "Solve hard problems that combine symmetry, derivatives and integrals."),
         ("Юу мэдэгдэж байгааг тэгшитгэлээр бичээд дифференциалчлах уу, интегралчлах уу гэдгийг шийдээрэй.", "Write what is known as an equation, then decide whether to differentiate or to integrate."))


@X.kind("reverse", 3, [("b^2 + 3", lambda b: b ** 2 + 3, 2), ("2b^2 + b", lambda b: 2 * b ** 2 + b, 2), ("4\\sqrt{b}", lambda b: 4 * sp.sqrt(b), 9)])
def _(tx, av, a):
    J = xp * av(xp)
    f = sp.simplify(sp.diff(J, xp))
    r = f.subs(xp, a)
    fl = sp.lambdify(xp, f, "mpmath")
    for b in (1, 2.5, 9):
        assert abs(mpmath.quad(fl, [0, b]) / b - av(sp.Float(b))) < 1e-5
    FT, JT = {2: None, 9: None}, None
    JT, FT = {"b^2 + 3": ("b^3 + 3b", "3x^2 + 3"), "2b^2 + b": ("2b^3 + b^2", "6x^2 + 2x"), "4\\sqrt{b}": ("4b\\sqrt{b}", "6\\sqrt{x}")}[tx]
    d = sp.diff(av(xp), xp).subs(xp, a)
    return P(f"$f$ нь $x \\ge 0$ үед тасралтгүй функц. $b > 0$ бүрийн хувьд $0 \\le x \\le b$ дээрх $f$-ийн дундаж утга ${tx}$. $f({a})$-ийг олоорой.", f"$f$ is a continuous function for $x \\ge 0$. For every $b > 0$ the average value of $f$ for $0 \\le x \\le b$ is ${tx}$. Find $f({a})$.",
             n(r), [(n(av(sp.Integer(a))), "ends", (f"Энэ нь $0 \\le x \\le {a}$ дээрх дундаж утга, $x = {a}$ цэг дээрх утга биш.", f"That is the average value for $0 \\le x \\le {a}$, not the value at $x = {a}$.")), (n(d), "arith", ("Дундаж утгыг шууд дифференциалчилжээ. Эхлээд $b$-ээр үржүүлж интеграл болгоно.", "The average was differentiated directly. First multiply by $b$ to get the integral.")), (n(J.subs(xp, a)), "integral-only", (f"Энэ нь $\\int_0^{{{a}}} f(x)\\,dx$. Үүнийг дифференциалчлах ёстой.", f"That is $\\int_0^{{{a}}} f(x)\\,dx$. It still has to be differentiated."))],
             (f"$\\int_0^b f(x)\\,dx = b\\left({tx}\\right) = {JT}$. $b$-ээр дифференциалчилбал $f(x) = {FT}$, $f({a}) = {rat(r)}$.", f"$\\int_0^b f(x)\\,dx = b\\left({tx}\\right) = {JT}$. Differentiating with respect to $b$ gives $f(x) = {FT}$, so $f({a}) = {rat(r)}$."),
             ("$\\int_0^b f(x)\\,dx$-ийг $b$-ээр илэрхийлээрэй.", "Write $\\int_0^b f(x)\\,dx$ in terms of $b$."), [f"Eq(simplify(diff({str(J).replace('x', 'x')}, x).subs(x, {a})), {r})"])


@X.kind("multi-step", 3, [([1, -6, 9, 1], 2), ([1, -3, 0, -2], 1), ([1, 3, 0, -4], -1)])
def _(c, h):
    f = pe(c)
    r = f.subs(x, h)
    cr = sorted(sp.solve(sp.diff(f, x), x))
    M, m = f.subs(x, cr[0]), f.subs(x, cr[1])
    rt = sorted(sp.solve(f - r, x), key=lambda q: float(q))
    ff = fc(c)
    A1, A2 = [abs(mpmath.quad(lambda u: ff(u) - float(r), [float(p), float(q)])) for p, q in zip(rt, rt[1:])]
    assert len(rt) == 3 and abs(A1 - A2) < 1e-9
    return P(f"$y = c$ шулуун $y = {pol(c)}$ муруйтай хамт тэнцүү талбайтай хоёр дүрс хашина. $c$-г олоорой.", f"The line $y = c$ and the curve $y = {pol(c)}$ enclose two regions of equal area. Find $c$.",
             n(r), [(n(M), "arith", ("Энэ нь локал максимумын утга. Ийм шулуун зөвхөн нэг дүрс хашина.", "That is the local maximum value. Such a line encloses one region only.")), (n(m), "arith", ("Энэ нь локал минимумын утга. Ийм шулуун зөвхөн нэг дүрс хашина.", "That is the local minimum value. Such a line encloses one region only.")), (n(h), "arith", ("Энэ нь нугаралтын цэгийн $x$. Бодлого $y$-ийн утгыг асуусан.", "That is the $x$ of the inflection point. The question asks for a value of $y$.")), (n(c[3]), "arith", ("Энэ нь $x = 0$ үеийн утга.", "That is the value at $x = 0$."))],
             (f"Куб муруй нугаралтын цэгийнхээ хувьд тэгш хэмтэй. $y'' = {pol([6*c[0], 2*c[1]])} = 0$, $x = {h}$. Энэ цэгээр өнгөрөх хэвтээ шулуун тэнцүү хоёр дүрс хашина: $c = {rat(r)}$.", f"A cubic curve is symmetric about its inflection point. $y'' = {pol([6*c[0], 2*c[1]])} = 0$ at $x = {h}$. The horizontal line through that point encloses two equal regions: $c = {rat(r)}$."),
             ("Куб функцийн график аль цэгийнхээ хувьд тэгш хэмтэй вэ?", "About what point is the graph of a cubic function symmetric?"), [f"Eq(diff({f}, x, 2).subs(x, {h}), 0)", f"Eq(({f}).subs(x, {h}), {r})", f"Eq(integrate(expand(({f}).subs(x, x+{h}) - ({r})), (x, -sqrt(3), sqrt(3))), 0)"])


@X.kind("multi-step", 3, [(4, Q(1, 2)), (6, Q(1, 3)), (5, Q(3, 5))])
def _(m, q):
    k = 2 / (1 - q * q) - 1
    T = m * (1 + q)
    disp, dist = 2 * m * T - T * T, 2 * m * m - 2 * m * T + T * T
    assert dist / disp == k and T.q == 1
    same(dist, (lambda u: 2 * (m - u), 0, m), (lambda u: 2 * (m - u), m, T))
    v = f"{2*m} - 2t"
    return P(f"Цэг $t = 0$ агшнаас эхлэн шулуунаар $v(t) = {v}$ м/с хурдтай хөдөлнө. $t = T$ хүртэлх нийт туулсан зам нь мөн хугацааны шилжилтээс ${rat(k)}$ дахин их бол $T$-г олоорой.", f"A point starts at $t = 0$ and moves along a line with velocity $v(t) = {v}$ m/s. Up to the moment $t = T$ the total distance it travelled is ${rat(k)}$ times its displacement. Find $T$.",
             n(T), [(n(m), "arith", (f"$t = {m}$ үед цэг дөнгөж эргэнэ. Тэр хүртэл зам ба шилжилт тэнцүү.", f"At $t = {m}$ the point is just turning round. Until then distance and displacement are equal.")), (n(m * (1 - q)), "arith", (f"Энэ үед цэг хараахан эргээгүй тул зам ба шилжилт тэнцүү. $T > {m}$ шийдийг авна.", f"By then the point has not turned yet, so distance and displacement are equal. Take the solution with $T > {m}$.")), (n(2 * m), "arith", ("Энэ үед цэг эхэлсэн газартаа ирж, шилжилт $0$ болно.", "At this moment the point is back at its start and the displacement is $0$."))],
             (f"$T > {m}$ байна. Шилжилт ${2*m}T - T^2$, зам ${m*m} + (T - {m})^2$. ${m*m} + (T - {m})^2 = {rat(k)}({2*m}T - T^2)$ тэгшитгэлээс $(T - {m})^2 = {rat((m*q)**2)}$, $T = {T}$.", f"Here $T > {m}$. The displacement is ${2*m}T - T^2$ and the distance ${m*m} + (T - {m})^2$. The equation ${m*m} + (T - {m})^2 = {rat(k)}({2*m}T - T^2)$ gives $(T - {m})^2 = {rat((m*q)**2)}$, $T = {T}$."),
             ("Цэг эргэсний дараа зам ба шилжилтийг $T$-ээр илэрхийлээрэй.", "Write the distance and the displacement in terms of $T$ for a time after the turn."), [f"Eq({I(f'{2*m}-2*t', 0, m, 't')} - {I(f'{2*m}-2*t', m, T, 't')}, {S(k)}*{I(f'{2*m}-2*t', 0, T, 't')})", f"{T} > {m}"])


@X.kind("figure", 3, [("\\frac{x^2}{4}", lambda u: u * u / 4, x ** 2 / 4, 6, 4, 9), ("2\\sqrt{x}", lambda u: 2 * math.sqrt(u), 2 * sp.sqrt(x), 8, 3, 6), ("\\frac{x^3}{8} + 1", lambda u: u ** 3 / 8 + 1, x ** 3 / 8 + 1, 4, 4, 9)])
def _(tx, f, e, m, c0, ym):
    r = Q(e.subs(x, Q(m, 2)))
    Sx = lambda c: sum(abs(f(m * (i + .5) / 2000) - c) for i in range(2000)) * m / 2000
    assert all(Sx(float(r)) < Sx(float(r) + dl) for dl in (-.5, -.1, .1, .5))
    av = sp.simplify(sp.integrate(e, (x, 0, m)) / m)
    mid = sp.simplify((e.subs(x, 0) + e.subs(x, m)) / 2)
    tr = lambda v: rat(v) if v.is_Rational else sp.latex(v)
    lo, hi = 0.0, float(m)
    for _i in range(60):
        g = (lo + hi) / 2
        lo, hi = (g, hi) if f(g) < c0 else (lo, g)
    s = lo
    X_, Y = (0, m + 1), (0, ym + 1)
    return P(f"$f(x) = {tx}$, $0 \\le x \\le {m}$ функцийн график ба $y = c$ шулууны хооронд хоёр дүрс үүснэ. Зурагт нэг боломжит байрлалыг үзүүлжээ (график улбар шар, шулуун цэнхэр). Хоёр талбайн нийлбэр хамгийн бага байх $c$-г олоорой.", f"Two regions lie between the graph of $f(x) = {tx}$, $0 \\le x \\le {m}$, and the line $y = c$. The figure shows one possible position (graph orange, line blue). Find the $c$ for which the sum of the two areas is least.",
             n(r), [(f"${tr(mid)}$", "ends", ("Хамгийн их ба хамгийн бага утгын дунджийг авчээ. Энэ нь нийлбэрийг хамгийн бага болгохгүй.", "This is half way between the least and the greatest value. It does not make the sum least.")), (f"${tr(av)}$", "arith", ("Энэ нь дундаж утга: хоёр талбай тэнцүү болно. Гэвч нийлбэр нь хамгийн бага биш.", "That is the average value: it makes the two areas equal, but not their sum least.")), (n(Q(m, 2)), "arith", ("Энэ нь огтлолцлын $x$. Бодлого $c$-г асуусан.", "That is the $x$ of the crossing. The question asks for $c$.")), (n(c0), "arith", ("Энэ нь зурагт үзүүлсэн нэг боломжит байрлал.", "That is only the position shown in the figure."))],
             (f"Огтлолцол $x = s$ байг. Шулууныг бага зэрэг дээшлүүлэхэд зүүн талбай $s$ өргөнөөр нэмэгдэж, баруун талбай ${m} - s$ өргөнөөр багасна. $s = {m} - s$ үед нийлбэр хамгийн бага: $s = {rat(Q(m, 2))}$, $c = f({rat(Q(m, 2))}) = {rat(r)}$.", f"Let the crossing be at $x = s$. When the line moves up a little, the left area grows along a width $s$ and the right one shrinks along a width ${m} - s$. The sum is least when $s = {m} - s$: $s = {rat(Q(m, 2))}$, $c = f({rat(Q(m, 2))}) = {rat(r)}$."),
             ("Шулууныг маш бага дээшлүүлбэл хоёр талбай тус бүр хэдээр өөрчлөгдөх вэ?", "If the line moves up a very little, by how much does each of the two areas change?"), [f"Eq(({e}).subs(x, {S(Q(m, 2))}), {S(r)})", f"Eq(Rational({m}, 2), {m} - Rational({m}, 2))"],
             fig=plane(x=X_, y=Y, **two([[(round(m * (i / 60) ** 2, 4), round(f(m * (i / 60) ** 2), 4)) for i in range(61)]], [[(0, c0), (m, c0)]]), verticals=[dict(x=m, dashed=True)], regions=[between(lambda u: c0, f, 0, s), between(f, lambda u: c0, s, m)]))


@X.kind("multi-step", 3, [(1, 3, 0), (2, -5, 1), (3, 4, -1)])
def _(p, m, b):
    c = [1, 0, -2 * p * p, m, p ** 4 + b]
    r = Q(16 * p ** 5, 15)
    same(r, (lambda u: (u * u - p * p) ** 2, -p, 0), (lambda u: (u * u - p * p) ** 2, 0, p))
    assert sp.expand(pe(c) - (m * x + b) - (x ** 2 - p * p) ** 2) == 0
    qq = f"x^2 - {p*p}"
    return P(f"Нэг шулуун $y = {pol(c)}$ муруйг хоёр цэгт шүргэнэ. Муруй ба энэ шулуунаар хашигдсан дүрсийн талбайг олоорой.", f"One line touches the curve $y = {pol(c)}$ at two points. Find the area enclosed by the curve and this line.",
             n(r), [(n(r / 2), "one-piece", ("Энэ нь дүрсийн зөвхөн нэг тал.", "That is only one half of the region.")), (n(Q(4 * p ** 3, 3)), "arith", (f"Ялгавар нь $({qq})^2$. Квадратыг нь орхижээ.", f"The difference is $({qq})^2$. The square was left out.")), (n(Q(2 * p ** 5, 5) + 2 * p ** 5), "arith", (f"$({qq})^2$-ийг задлахад дундах гишүүн гарна. Түүнийг орхижээ.", f"Expanding $({qq})^2$ gives a middle term. It was left out."))],
             (f"${pol(c)} = ({qq})^2 {'+' if m > 0 else '-'} {abs(m)}x{' ' + sg(b) if b else ''}$ тул шулуун нь $y = {lin(m, b)}$, шүргэлтийн цэгүүд $x = \\pm {p}$. $\\int_{{-{p}}}^{{{p}}} ({qq})^2\\,dx = {rat(r)}$.", f"${pol(c)} = ({qq})^2 {'+' if m > 0 else '-'} {abs(m)}x{' ' + sg(b) if b else ''}$, so the line is $y = {lin(m, b)}$ and it touches at $x = \\pm {p}$. $\\int_{{-{p}}}^{{{p}}} ({qq})^2\\,dx = {rat(r)}$."),
             ("Муруй хасах шулуун хоёр давхар язгууртай тул бүтэн квадрат болно.", "Curve minus line has two double roots, so it is a perfect square."), [f"Eq(expand(({pe(c)}) - ({m}*x+({b}))), expand((x**2-{p*p})**2))", f"Eq({I(f'(x**2-{p*p})**2', -p, p)}, {S(r)})"])


PARTS = [A, B, C, D, E, Fp, G, H, X]
