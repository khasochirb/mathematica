# -*- coding: utf-8 -*-
"""Precalculus · Polynomial functions.

Skill: read a polynomial through its ends, its zeros with their multiplicities
and its remainders, and pass freely between formula, graph, table and story.
What goes wrong: the biggest coefficient taken for the leading one, a zero read
with the wrong sign, a touch taken for a crossing, an isolated or excluded zero
lost in an inequality, f(c) taken with the wrong c, a model used where it no
longer means anything.
Can do it: from a picture or a table tell how many solutions an equation has
and how that number changes with a parameter, find a touching line or a
greatest value from a double zero, and explain each step.
"""
import math

import numpy as np

from bank_kit import WHY, P, Part, Q, S, W, curve, dec, geo_fig, note, par, plane, polygon, pt, rat, seg, sg, table

UNIT, PREFIX = "polynomial-functions", "pcl-po"
TITLE = ("Олон гишүүнт функц", "Polynomial Functions")
BLURB = ("Үзүүрийн төлөв, язгуур ба үржигдэхүүн, давхрын тоо, олон гишүүнтийн тэмдэг, хуваалт ба Безугийн теорем, графикаас шийдийн тоог олох.",
         "End behavior, zeros and factors, multiplicity, the sign of a polynomial, division and the remainder theorem, and counting solutions from a graph.")
MASTERY = {
    "skill": ("Олон гишүүнтийг томьёо, график, хүснэгт, өгүүлбэрээр уншиж, язгуур, давхрын тоо, үлдэгдлийг нь ашиглан бодлого бодно.",
              "Read a polynomial as a formula, a graph, a table or a story, and solve problems with its zeros, multiplicities and remainders."),
    "mistakes": [
        ("Хамгийн том коэффициенттэй гишүүнийг тэргүүлэх гишүүн гэж бодох.", "Taking the term with the biggest coefficient for the leading term."),
        ("$x + 2$ үржигдэхүүнээс $2$ язгуур гэж унших.", "Reading the zero $2$ from the factor $x + 2$."),
        ("График тэнхлэгийг шүргэх цэг дээр тэмдэг солигдоно гэж бодох.", "Thinking that the sign changes where the graph only touches the axis."),
        ("Тэнцэтгэл бишийг тэмдэг нь тодорхойгүй илэрхийлэлд хуваах.", "Dividing an inequality by an expression whose sign is not known."),
        ("$x + c$-д хуваахад гарах үлдэгдлийг $f(c)$ гэж бодох.", "Taking $f(c)$ for the remainder on division by $x + c$."),
    ],
    "canDo": ("Графикаас тэгшитгэлийн шийдийн тоо параметрээс хэрхэн хамаарахыг хэлж, шүргэх цэгийг давхар язгуураар олж, загварын утгыг тайлбарлана.",
              "Tell from a graph how the number of solutions depends on a parameter, find a touching point with a double zero, and explain what a model means."),
}
WHY.update({
    "zero-sign": ("Язгуурын тэмдгийг сольжээ. Үржигдэхүүнийг тэг болгодог $x$-ийг олоорой.", "The signs of the zeros are changed. Find the $x$ that makes each factor zero."),
    "lead": ("Тэргүүлэх коэффициентийг орхижээ.", "The leading coefficient was left out."),
    "lead-sign": ("Тэргүүлэх коэффициентийн тэмдэг буруу байна. Үзүүрүүдийг хараарай.", "The sign of the leading coefficient is wrong. Look at the ends."),
    "swap": ("Шүргэх язгуур ба огтлох язгуурыг сольжээ.", "The zero where the graph touches and the zero where it crosses are swapped."),
    "missed": ("Зарим хариуг орхижээ.", "Part of the answer is missing."),
    "complement": ("Энд функц эсрэг тэмдэгтэй байна. Завсар бүрээс нэг тоо шалгаарай.", "Here the function has the opposite sign. Test one number in every interval."),
    "strict": ("Захын утга дээр юу болохыг шалгаарай.", "Check what happens at the end value itself."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "sign": ("Нэг тэмдгийг алджээ.", "A sign was lost."),
    "const": ("Энэ нь сул гишүүн, өөрөөр хэлбэл $f(0)$.", "That is the constant term, which is $f(0)$."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def at_(f, t, case):
    """$f(t)$ with the ending of the number t, which is read last."""
    return f"${f}({rat(t)})$-{W(abs(int(t)), case).rsplit('-', 1)[1]}"


def en_(t, case):
    """Only the ending of the number t, for an expression whose last number is t."""
    return W(abs(int(t)), case).rsplit("-", 1)[1]


def ev(cs, t):
    """The value of the polynomial with coefficients cs, highest power first."""
    v = 0
    for c in cs:
        v = v * t + c
    return v


def poly(cs, x="x"):
    out, d = "", len(cs) - 1
    for i, c in enumerate(cs):
        c, p = Q(c), d - i
        if c == 0:
            continue
        t = "" if p == 0 else x if p == 1 else f"{x}^{p}"
        m = rat(abs(c)) if (abs(c) != 1 or p == 0) else ""
        out += (("-" if c < 0 else "") if not out else (" - " if c < 0 else " + ")) + m + t
    return out or "0"


def X(cs):
    d = len(cs) - 1
    return "+".join(f"({S(c)})*x**{d - i}" for i, c in enumerate(cs))


def lead_(m):
    """A signed coefficient before a letter: lead_(-1) -> '-', lead_(3) -> '+ 3'."""
    return ("- " if m < 0 else "+ ") + ("" if abs(m) == 1 else rat(abs(Q(m))))


def zz(zs):
    return [z if isinstance(z, tuple) else (z, 1) for z in zs]


def fs(zs, a=1):
    """a(x - r)(x - s)^2 as printed."""
    a = Q(a)
    t = "" if a == 1 else "-" if a == -1 else rat(a)
    for r, m in sorted(zz(zs), key=lambda q: q[0] != 0):
        t += ("x" if r == 0 else f"(x {sg(-Q(r))})") + (f"^{m}" if m > 1 else "")
    return t


def FX(zs, a=1):
    return f"({S(a)})" + "".join(f"*(x-({S(r)}))**{m}" for r, m in zz(zs))


def fv(zs, a, t):
    v = Q(a)
    for r, m in zz(zs):
        v *= (Q(t) - r) ** m
    return v


def cf(zs, a=1):
    """Coefficients from the zeros."""
    c = [Q(a)]
    for r, m in zz(zs):
        for _ in range(m):
            c = [u - r * v for u, v in zip([*c, Q(0)], [Q(0), *c])]
    return c


def same(a, b):
    return f"Eq(expand(({a})-({b})), 0)"


def val(cs, t, y):
    return f"Eq(({X(cs)}).subs(x, {S(t)}), {S(y)})"


def xs(*z):
    return "$" + ",\\ ".join(f"x = {rat(v)}" for v in z) + "$"


def nums(*z):
    return "$" + ",\\ ".join(rat(v) for v in z) + "$"


def iv(*parts, v="x"):
    """Solutions as text: (lo, hi) open, (lo, hi, 1) closed, a number for one point; None is infinity."""
    t = []
    for p in parts:
        if not isinstance(p, tuple):
            t.append(f"${v} = {rat(p)}$")
            continue
        lo, hi, e = p[0], p[1], len(p) > 2
        l, g = ("\\le", "\\ge") if e else ("<", ">")
        t.append(f"${v} {l} {rat(hi)}$" if lo is None else f"${v} {g} {rat(lo)}$" if hi is None else f"${rat(lo)} {l} {v} {l} {rat(hi)}$")
    return (" эсвэл ".join(t), " or ".join(t))


def inside(parts, t):
    for p in parts:
        if not isinstance(p, tuple):
            if t == p:
                return True
            continue
        lo, hi, e = p[0], p[1], len(p) > 2
        if (lo is None or t > lo or (e and t == lo)) and (hi is None or t < hi or (e and t == hi)):
            return True
    return False


OPS = {">": lambda v: v > 0, "<": lambda v: v < 0, "\\ge": lambda v: v >= 0, "\\le": lambda v: v <= 0}


def solves(f, op, parts):
    """Second check: the intervals hold exactly the t with f(t) op 0, on a fine grid of exact numbers."""
    for i in range(-120, 121):
        t = Q(i, 8)
        assert OPS[op](f(t)) == inside(parts, t), (op, parts, t, f(t))


def gr(cs, x=(-6, 6), y=(-6, 6), more=(), pts=(), upto=None, **kw):
    """The graph of a polynomial, always from its formula."""
    c = [float(v) for v in cs]
    f = lambda t: ev(c, t)
    path = curve(f, (x[0], x[1] if upto is None else upto), y, 120)
    one = len(path)
    for m in more:
        path += curve(lambda t, m=[float(v) for v in m]: ev(m, t), x, y, 120)
    if len(path) > one:
        kw["blue"] = list(range(one, len(path)))  # the second graph
    P_ = [(float(p[0]), float(p[1]), *p[2:]) for p in pts]
    return plane(x=x, y=y, paths=path, **({"points": P_} if P_ else {}), **kw)


def lattice(cs, *ts):
    """The points to be read are on the grid."""
    for t in ts:
        v = Q(ev([Q(c) for c in cs], Q(t)))
        assert v.q == 1 and Q(t).q == 1, (cs, t, v)


def turning(cs, *pts):
    """The turning points are exactly pts."""
    d = [float(c) * (len(cs) - 1 - i) for i, c in enumerate(cs[:-1])]
    r = sorted(z.real for z in np.roots(d) if abs(z.imag) < 1e-7)
    assert len(r) == len(pts) and all(abs(a - p[0]) < 1e-6 for a, p in zip(r, sorted(pts))), (cs, r)
    for p in pts:
        assert ev([Q(c) for c in cs], Q(p[0])) == p[1], (cs, p)


def count(cs, k=0):
    """How many different real solutions f(x) = k has, from the exact polynomial."""
    import sympy as sp
    t = sp.Symbol("t")
    return sp.count_roots(sp.Poly(sp.sqf_part(sp.Poly([Q(c) for c in cs], t) - Q(k)), t))


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Зэрэгт функц ба үзүүрийн төлөв", "Power functions and end behavior"),
         ("Координатын эхээс хол газар зөвхөн тэргүүлэх гишүүн чухал.", "Far from the origin only the leading term matters."),
         ("Тэргүүлэх гишүүнээр графикийн үзүүрийг, графикийн үзүүрээр олон гишүүнтийн шинжийг тодорхойлох.", "Read the ends of a graph from the leading term, and facts about the polynomial from the ends."),
         ("Зэрэг тэгш бол хоёр үзүүр нэг зүг, сондгой бол эсрэг зүг рүү заана. Тэргүүлэх коэффициентийн тэмдэг баруун үзүүрийг шийднэ.", "With an even degree both ends point the same way, with an odd degree opposite ways. The sign of the leading coefficient decides the right end."))


@A.kind("figure", 1, [((2, 3, 6), 2, Q(4, 5)), ((2, 3, 7), 7, Q(11, 10)), ((2, 4, 9), 4, Q(17, 20))])
def _(ps, a, at):
    Y = lambda p: f"$y = x^{p}$" if p > 1 else "$y = x$"
    o = [p for p in ps if p != a]
    left = at < 1
    vs = sorted(ps, key=lambda p: at ** p, reverse=True)
    why = lambda p: (f"$x = {rat(at)}$ орчимд $y = x^{p}$ муруй $A$ цэгээс {'дээгүүр' if at**p > at**a else 'доогуур'} өнгөрнө.", f"Near $x = {rat(at)}$ the curve $y = x^{p}$ passes {'above' if at**p > at**a else 'below'} the point $A$.")
    G = (0, 1.5)
    return P(f"Зурагт $x \\ge 0$ үеийн ${',\\ '.join(f'y = x^{p}' for p in ps)}$ гурван функцийн графикийг зуржээ. $A$ цэгийг дайрах муруйн тэгшитгэлийг бичээрэй.", f"The figure shows the graphs of the three functions ${',\\ '.join(f'y = x^{p}' for p in ps)}$ for $x \\ge 0$. Write the equation of the curve that passes through the point $A$.",
             Y(a), [(Y(o[0]), "order", why(o[0])), (Y(o[1]), "order", why(o[1])), (Y(1), "line", ("$y = x$ бол шулуун шугам. Зураг дээр шулуун байхгүй.", "$y = x$ is a straight line. There is no straight line in the figure."))],
             ((f"$0 < x < 1$ үед тоог олон дахин үржүүлэх тусам багасна: ${' > '.join(f'x^{p}' for p in vs)}$. " if left else f"$x > 1$ үед тоог олон дахин үржүүлэх тусам ихэснэ: ${' > '.join(f'x^{p}' for p in vs)}$. ") + f"Иймд $A$ нь {Y(a)} дээр байна.",
              (f"For $0 < x < 1$ every extra factor makes the number smaller: ${' > '.join(f'x^{p}' for p in vs)}$. " if left else f"For $x > 1$ every extra factor makes the number larger: ${' > '.join(f'x^{p}' for p in vs)}$. ") + f"So $A$ is on {Y(a)}."),
             ("$x = \\frac{1}{2}$ ба $x = 2$ үед зэргүүдийг жишээрэй. $1$-ийн хоёр талд дараалал нь эсрэг.", "Compare the powers at $x = \\frac{1}{2}$ and at $x = 2$. The order is opposite on the two sides of $1$."),
             [f"{S(at)}**{u} > {S(at)}**{v}" for u, v in zip(vs, vs[1:])],
             fig=plane(x=G, y=(0, 2), xStep=0.5, yStep=0.5, paths=[q for p in ps for q in curve(lambda t, p=p: t ** p, G, (0, 2), 90)], points=[(float(at), float(at ** a), "A")]))


@A.kind("figure", 2, [(1, 1, [(-3, -3), (0, 2), (3, -2)]), (-1, 1, [(-2, 3), (1, 4), (3, -2)]), (-1, -1, [(-2, 3), (0, 1), (3, 2)])])
def _(l, r, d):
    s = [l] + [1 if y > 0 else -1 for _, y in d] + [r]
    c = sum(a != b for a, b in zip(s, s[1:]))
    ins = sum(a != b for a, b in zip(s[1:-1], s[2:-1]))
    end = lambda s, k: [(s * (4 + 1.4 * i / 12), k * (1.5 + 4.5 * (i / 12) ** 1.6)) for i in range(13)]
    signs = ",\\ ".join("+" if v > 0 else "-" for v in s)
    # a real polynomial with these signs and exactly c zeros exists: the product over the gaps where the sign changes
    xs_ = [-5] + [p[0] for p in d] + [5]
    z = [(a + b) / 2 for a, b, u, v in zip(xs_, xs_[1:], s, s[1:]) if u != v]
    g = lambda t: r * math.prod(t - q for q in z)
    assert all((g(t) > 0) == (v > 0) for t, v in zip(xs_, s)) and len(z) == c
    return P("Олон гишүүнтийн графикийн дунд хэсгийг картаар халхалжээ. Зурагт хоёр үзүүр ба халхлагдсан хэсгийн гурван цэг харагдаж байна. График $x$ тэнхлэгийг дор хаяж хэдэн удаа огтлох вэ?", "A card covers the middle of the graph of a polynomial. The figure shows the two ends and three points of the covered part. At least how many times does the graph cross the $x$-axis?",
             n(c), [(n(c + 1), "too-many", ("Тэмдэг тийм олон удаа солигдоогүй. Огтлолцол нэмж байж болох ч заавал биш.", "The sign does not change that often. More crossings are possible, but not certain.")), (n(ins), "ends", ("Зөвхөн гурван цэгийн хоорондох тэмдгийг тоолжээ. Хоёр үзүүрийг бас тооцно.", "Only the signs between the three points were counted. The two ends count too.")), (n(c - 1), "missed", ("Нэг тэмдэг солигдлыг орхижээ.", "One change of sign was missed.")), (n(c + 2), "too-many", ("Заавал байх огтлолцлыг л тоолно.", "Count only the crossings that must be there."))],
             (f"Зүүнээс баруун тийш тэмдэг нь ${signs}$. Тэмдэг ${c}$ удаа солигдсон тул график дор хаяж ${c}$ удаа огтолно.", f"From left to right the signs are ${signs}$. The sign changes ${c}$ times, so the graph crosses at least ${c}$ times."),
             ("Олон гишүүнтийн график тасрахгүй. Дээрээс доош очихдоо тэнхлэгийг заавал огтолно.", "The graph of a polynomial has no breaks. To get from above to below it must cross the axis."), [f"Eq({'+'.join(f'Abs({a}-({b}))/2' for a, b in zip(s, s[1:]))}, {c})"],
             fig=plane(x=(-6, 6), y=(-6, 6), paths=[end(-1, l), end(1, r)], regions=[[(-4, -6), (4, -6), (4, 6), (-4, 6)]], points=d))


@A.kind("reverse", 2, [(2, 1, 3, Q(1)), (1, 5, 4, Q(2)), (5, 2, 5, Q(1, 2))])
def _(a, b, m, p):
    x0 = Q(b, a) * 100 / p
    cs = [a, b] + [0] * (m - 1)
    pc = f"{dec(p)}\\%"
    V = lambda v: f"$x = {rat(v)}$"
    t1, t2 = poly([a] + [0] * m), poly([b] + [0] * (m - 1))
    return P(f"$f(x) = {poly(cs)}$. Ямар $x > 0$ үед хоёр дахь гишүүн нь тэргүүлэх гишүүний яг ${pc}$-тай тэнцүү байх вэ?", f"$f(x) = {poly(cs)}$. For what $x > 0$ is the second term exactly ${pc}$ of the leading term?",
             V(x0), [(V(Q(a, b) * 100 / p), "upside-down", ("Коэффициентүүдийн харьцааг эсрэгээр авчээ. Хоёр дахь гишүүний коэффициентийг тэргүүлэх коэффициентэд хуваана.", "The ratio of the coefficients is upside down. Divide the coefficient of the second term by the leading coefficient.")), (V(100 / p), "coefficient-ignored", ("Коэффициентүүдийг тооцоогүй байна.", "The coefficients were left out.")), (V(Q(b, a) / p), "percent", (f"Хувийг бутархай болгоогүй байна. ${pc}$ нь ${rat(p / 100)}$.", f"The percent was not changed to a fraction. ${pc}$ is ${rat(p / 100)}$."))],
             (f"$\\frac{{{t2}}}{{{t1}}} = \\frac{{{b}}}{{{'' if a == 1 else a}x}} = {rat(p / 100)}$, эндээс $x = {rat(x0)}$. Үүнээс цааш бага зэргийн гишүүний хувь улам бага болно.", f"$\\frac{{{t2}}}{{{t1}}} = \\frac{{{b}}}{{{'' if a == 1 else a}x}} = {rat(p / 100)}$, so $x = {rat(x0)}$. Farther out the share of the lower term is even smaller."),
             ("Хоёр гишүүний харьцааг бичиж хялбарчлаарай.", "Write the ratio of the two terms and simplify it."), [f"Eq(({b}*{S(x0)}**{m-1})/({a}*{S(x0)}**{m}), {S(p/100)})"])


@A.kind("figure", 2, [([Q(1, 4), 0, -3, 2], "-x^2", 1, -1), ([-Q(1, 2), Q(3, 2), 0, -2], "3 - x^2", 1, -1), ([-Q(1, 4), 0, 2, 0, 1], "-x^3", -1, 1)])
def _(cs, inner, way, goes):
    """way: x goes to way*inf; goes: the inner expression goes to goes*inf."""
    I = lambda s: "\\infty" if s > 0 else "-\\infty"
    g = {"-x^2": lambda t: -t * t, "3 - x^2": lambda t: 3 - t * t, "-x^3": lambda t: -t ** 3}[inner]
    a = 1 if ev(cs, g(Q(way * 1000))) > 0 else -1
    assert (g(way * 1000) > 0) == (goes > 0) and a == (1 if cs[0] > 0 else -1) * (goes if len(cs) % 2 == 0 else 1)
    side = ("баруун", "right") if goes > 0 else ("зүүн", "left")
    other = ("зүүн", "left") if goes > 0 else ("баруун", "right")
    oth = ev(cs, Q(-goes * 1000)) > 0
    trap = (f"$f$-ийн {other[0]} үзүүрийг харжээ. ${inner}$ нь ${I(goes)}$ рүү явна.", f"That is the {other[1]} end of $f$. But ${inner}$ goes to ${I(goes)}$.") if oth != (a > 0) else (f"$f$-ийн хоёр үзүүр хоёулаа ${I(a)}$ рүү явна.", f"Both ends of $f$ go to ${I(a)}$.")
    return P(f"Зурагт $y = f(x)$ олон гишүүнтийн графикийг өгөв. Бүх эргэлтийн цэг нь харагдаж байгаа. $x \\to {I(way)}$ үед $f({inner})$ юу руу тэмүүлэх вэ? $\\infty$ эсвэл $-\\infty$ гэж бичээрэй.", f"The figure shows the graph of a polynomial $y = f(x)$ with all its turning points. What does $f({inner})$ go to as $x \\to {I(way)}$? Write $\\infty$ or $-\\infty$.",
             f"${I(a)}$", [(f"${I(-a)}$", "wrong-end", trap), (n(cs[-1]), "const", ("Энэ нь $f(0)$. Дотоод илэрхийлэл $0$ рүү биш, хязгааргүй рүү явна.", "That is $f(0)$. The inner expression does not go to $0$ but without end.")), (n(0), "const", ("Олон гишүүнтийн график үзүүр рүүгээ $x$ тэнхлэгт ойртдоггүй.", "The graph of a polynomial does not settle on the $x$-axis at its ends."))],
             (f"$x \\to {I(way)}$ үед ${inner} \\to {I(goes)}$. Иймд $f$-ийн графикийн {side[0]} үзүүрийг харна. Тэр нь {'дээш' if a > 0 else 'доош'} заасан тул утга ${I(a)}$ рүү явна.", f"As $x \\to {I(way)}$, ${inner} \\to {I(goes)}$. So look at the {side[1]} end of the graph of $f$. It points {'up' if a > 0 else 'down'}, so the values go to ${I(a)}$."),
             (f"Эхлээд ${inner}$ хаашаа явахыг олж, дараа нь графикийн тэр үзүүрийг хараарай.", f"First find where ${inner}$ goes, then look at that end of the graph."), [f"({X(cs)}).subs(x, ({inner.replace('^', '**')}).subs(x, {way*1000})) {'>' if a > 0 else '<'} 0"], fig=gr(cs))


@A.kind("figure", 3, [([2, 0, -1, 1],), ([1, -4, 0, 3],), ([-1, 5, 0, 2],)])
def _(cs):
    v = [ev(cs, t) for t in range(6)]
    d1 = [b - a for a, b in zip(v[:5], v[1:5])]
    d2 = [b - a for a, b in zip(d1, d1[1:])]
    d3 = [b - a for a, b in zip(d2, d2[1:])]
    assert d3[0] == d3[1] == 6 * cs[0] and v[5] == v[4] + d1[3] + d2[2] + d3[0]
    T = table(["$x$", *(n(t) for t in range(5))], [["$f(x)$", *(n(t) for t in v[:5])]])
    J = lambda q: ",\\ ".join(map(str, q))
    return P(f"$f(x)$ нь гуравдугаар зэргийн олон гишүүнт. Дараалсан утгуудын ялгаврыг авч, гарсан тоонуудын ялгаврыг дахин авна. Гурав дахь удаад бүх ялгавар тэнцүү гардаг. $f(5)$-ыг олоорой.{T}", f"$f(x)$ is a polynomial of degree three. Take the differences of consecutive values, then the differences of those numbers, and so on. The third time all the differences are equal. Find $f(5)$.{T}",
             n(v[5]), [(n(v[4] + d1[3]), "first-difference", ("Сүүлийн нэгдүгээр ялгаврыг дахин нэмжээ. Нэгдүгээр ялгавар өөрөө өөрчлөгдөж байгаа.", "The last first difference was used again. But the first differences keep changing.")), (n(v[4] + d1[3] + d2[2]), "second-difference", ("Хоёрдугаар ялгаврыг тогтмол гэж үзжээ. Гуравдугаар ялгавар л тогтмол.", "The second difference was taken as constant. Only the third one is.")), (n(cs[0] * 125), "lead-only", ("Зөвхөн тэргүүлэх гишүүний утга. $x = 5$ үед бусад гишүүн ч нөлөөлнө.", "That is only the leading term. At $x = 5$ the other terms still count."))],
             (f"Нэгдүгээр ялгавар ${J(d1)}$, хоёрдугаар ялгавар ${J(d2)}$, гуравдугаар ялгавар ${J(d3)}$. Буцааж нэмбэл ${d2[2]} {sg(d3[0])} = {d2[2]+d3[0]}$, ${d1[3]} {sg(d2[2]+d3[0])} = {d1[3]+d2[2]+d3[0]}$, ${v[4]} {sg(d1[3]+d2[2]+d3[0])} = {v[5]}$.", f"First differences ${J(d1)}$, second ${J(d2)}$, third ${J(d3)}$. Adding back: ${d2[2]} {sg(d3[0])} = {d2[2]+d3[0]}$, ${d1[3]} {sg(d2[2]+d3[0])} = {d1[3]+d2[2]+d3[0]}$, ${v[4]} {sg(d1[3]+d2[2]+d3[0])} = {v[5]}$."),
             ("Ялгавруудыг гурван мөр болгон бичээд, дараагийн тоог доороос нь дээш нөхөөрэй.", "Write the differences in three rows, then fill in the next numbers from the bottom up."), [val(cs, 5, v[5]), *[val(cs, t, v[t]) for t in range(5)]])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Язгуур ба үржигдэхүүн", "Zeros and factors"),
         ("$c$ язгуур бүрт $x - c$ үржигдэхүүн харгалзана.", "Every zero $c$ belongs to a factor $x - c$."),
         ("Графикаас, хүснэгтээс, тэгш хэмээс язгуурыг олж, үржигдэхүүнтэй холбох.", "Find zeros from a graph, a table or a symmetry, and connect them with factors."),
         ("$f(c) = 0$ бол $f(x)$ нь $x - c$-д хуваагдана. Язгуурууд дээр нэмээд нэг цэг байвал тэргүүлэх коэффициент олдоно.", "If $f(c) = 0$, then $f(x)$ is divisible by $x - c$. The zeros and one more point give the leading coefficient."))


@B.kind("figure", 1, [([-1, 3], 1, 2, 2), ([-2, 2], -1, 1, -1), ([0, 4], 1, -1, -1)])
def _(z, a, m, r):
    f, g = cf(z, a), [m, -m * r]
    zs = sorted([*z, r])
    L = Q(a * m)
    gl = poly(g) if m == 1 else f"{poly(g)} = {fs([r], m)}"
    H = lambda zs, l: f"$h(x) = {fs(zs, l)}$"
    add = [f[0], f[1] + g[0], f[2] + g[1]]
    lattice(f, *z, 0), lattice(g, r, 0)
    noL = H(zs, 1) if L != 1 else H(zs, 2)
    return P("Зурагт $y = f(x)$ парабол ба $y = g(x)$ шулууныг зуржээ. $h(x) = f(x) \\cdot g(x)$ функцийн томьёог үржигдэхүүнд задалсан хэлбэрээр бичээрэй.", "The figure shows the parabola $y = f(x)$ and the straight line $y = g(x)$. Write the formula of $h(x) = f(x) \\cdot g(x)$ in factored form.",
             H(zs, L), [(noL, "lead", ("Парабол ба шулууны тэргүүлэх коэффициентийг тооцоогүй байна.", "The leading coefficients of the parabola and the line were not used.")), (H(sorted(-v for v in zs), L), "zero-sign"), (f"$h(x) = {poly(add)}$", "added", ("Функцүүдийг нэмжээ. Энд үржвэр хэрэгтэй.", "The functions were added. The product is needed."))],
             (f"Парабол: $f(x) = {fs(z, a)}$. Шулуун: $g(x) = {gl}$. Үржүүлбэл $h(x) = {fs(zs, L)}$.", f"The parabola: $f(x) = {fs(z, a)}$. The line: $g(x) = {gl}$. Multiplying gives $h(x) = {fs(zs, L)}$."),
             ("Хоёр графикийн язгуурыг уншаад, $y$ тэнхлэгтэй огтлолцох цэгээр коэффициентийг нь олоорой.", "Read the zeros of both graphs, then find each coefficient from the $y$-intercept."), [same(f"({X(f)})*({X(g)})", FX(zs, L)), f"Eq(({X(f)}).subs(x, 0), {S(f[2])})"], fig=gr(f, more=[g]))


@B.kind("figure", 2, [(2, 4, 1, Q(1, 12)), (-1, 4, 2, Q(1, 12)), (1, 4, 2, -Q(1, 12))])
def _(s, u, v, a):
    z = [s - u, s - v, s + v, s + u]
    cs = cf(z, a)
    assert all(ev(cs, s - Q(k, 3)) == ev(cs, s + Q(k, 3)) for k in range(12))
    lattice(cs, s - u, s - v)
    slip = sorted({s - u, s - v, 2 * s - v, 2 * s - u})
    return P(f"Дөрөвдүгээр зэргийн олон гишүүнтийн график $x = {s}$ шулууны хувьд тэгш хэмтэй. Зурагт графикийн зөвхөн $x \\le {s}$ байх хэсгийг зуржээ. Бүх язгуурыг өсөх дарааллаар бичээрэй.", f"The graph of a polynomial of degree four is symmetric about the line $x = {s}$. The figure shows only the part with $x \\le {s}$. Write all the zeros in increasing order.",
             xs(*z), [(xs(z[0], z[1]), "missed", ("Зөвхөн зурагт харагдаж байгаа язгуурууд. Графикийн баруун хагаст ч язгуур бий.", "Those are only the zeros in the figure. The right half of the graph has zeros too.")), (xs(*sorted([z[0], z[1], -z[0], -z[1]])), "wrong-axis", (f"$y$ тэнхлэгийн хувьд тэгш хэмээр авчээ. Тэгш хэмийн тэнхлэг нь $x = {s}$.", f"The zeros were reflected in the $y$-axis. The line of symmetry is $x = {s}$.")), (xs(*slip), "not-mirrored", ("Язгуурыг шилжүүлжээ. Харин язгуураас тэгш хэмийн тэнхлэг хүртэлх зайг тэнхлэгийн нөгөө талд тавина.", "The zeros were shifted. Instead, put the distance from each zero to the line of symmetry on the other side of it."))],
             (f"Зургаас $x = {z[0]}$ ба $x = {z[1]}$. Эдгээр нь тэгш хэмийн тэнхлэгээс ${u}$ ба ${v}$ нэгж зайтай. Нөгөө талд нь $x = {z[2]}$ ба $x = {z[3]}$ байна.", f"The figure shows $x = {z[0]}$ and $x = {z[1]}$. They are ${u}$ and ${v}$ units from the line of symmetry. On the other side are $x = {z[2]}$ and $x = {z[3]}$."),
             ("Язгуур бүрээс тэгш хэмийн тэнхлэг хүртэлх зайг тоолоорой.", "Count the distance from each zero to the line of symmetry."), [f"Eq(({z[0]}+{z[3]})/2, {s})", f"Eq(({z[1]}+{z[2]})/2, {s})", *[val(cs, t, 0) for t in z]], fig=gr(cs, upto=s))


@B.kind("figure", 2, [([1, 0, 0, -3], 1, 1), ([1, 0, 1, -5], 1, 2), ([-1, 0, 4, 2], 2, 0)])
def _(cs, lo, k):
    t = [lo + Q(i, 4) for i in range(5)]
    v = [ev(cs, q) for q in t]
    R = lambda q: dec(Q((1 if q >= 0 else -1) * int(abs(q) * 100 + Q(1, 2)), 100))  # a half is rounded away from zero, as in school
    assert v[k] * v[k + 1] < 0 and count(cs) and sum(bool(a * b < 0) for a, b in zip(v, v[1:])) == 1
    I = lambda a, b: f"${dec(a)} < x < {dec(b)}$"
    j = k + 1
    s = lambda q: ">" if q > 0 else "<"
    return P(f"$f(x) = {poly(cs)}$ функц $x = {lo}$ ба $x = {lo+1}$ хоёрын хооронд ганц язгууртай. Хүснэгтэд ойролцоо утгуудыг өгөв. Язгуур орших хамгийн богино завсрыг хүснэгтээс олж, давхар тэнцэтгэл бишээр бичээрэй.{table(['$x$', *(f'${dec(q)}$' for q in t)], [['$f(x)$', *(f'${R(q)}$' for q in v)]])}", f"The function $f(x) = {poly(cs)}$ has exactly one zero between $x = {lo}$ and $x = {lo+1}$. The table gives rounded values. Find the shortest interval in the table that contains the zero and write it as a double inequality.{table(['$x$', *(f'${dec(q)}$' for q in t)], [['$f(x)$', *(f'${R(q)}$' for q in v)]])}",
             I(t[k], t[j]), [(I(t[k], t[k + 2]), "not-shortest", ("Язгуур энд байгаа нь үнэн, гэхдээ хүснэгтээс илүү богино завсар олдоно.", "The zero is in here, but the table gives a shorter interval.")), (I(t[0], t[4]), "not-shortest", ("Энэ нь бүтэн завсар. Тэмдэг яг хаана солигдохыг хараарай.", "That is the whole interval. See where exactly the sign changes.")), (I(t[j], t[k + 2]), "same-sign", ("Энэ завсрын хоёр захад утга ижил тэмдэгтэй.", "At both ends of this interval the value has the same sign."))],
             (f"$f({dec(t[k])}) {s(v[k])} 0$, $f({dec(t[j])}) {s(v[j])} 0$. График тасрахгүй тул тэдгээрийн хооронд тэнхлэгийг огтолно.", f"$f({dec(t[k])}) {s(v[k])} 0$ and $f({dec(t[j])}) {s(v[j])} 0$. The graph has no breaks, so it crosses the axis between them."),
             ("Утгын тэмдэг хаана солигдож байна вэ?", "Where does the sign of the values change?"), [f"({X(cs)}).subs(x, {S(t[k])}) {s(v[k])} 0", f"({X(cs)}).subs(x, {S(t[j])}) {s(v[j])} 0"])


@B.kind("explain", 2, [(3, 1, 4, 2, 5), (3, 1, 4, -2, 5), (4, 0, 3, -1, -6)])
def _(d, p, q, u, v):
    odd = u * v < 0
    ok = [k for k in range(d + 1) if (k % 2 == 1) == odd]
    allk = list(range(d + 1))
    par_ = ("сондгой", "odd") if odd else ("тэгш", "even")
    one = 1 if odd else 0
    # every number in ok really occurs: k simple zeros inside, the rest left of p or a factor without zeros
    for k in ok:
        left = d - k
        g = lambda t: math.prod(t - (p + (q - p) * (i + 1) / (k + 1)) for i in range(k)) * ((t - p + 1) if left % 2 else 1) * ((t * t + 1) if left >= 2 else 1) * ((t * t + 1) if left >= 4 else 1)
        assert (g(p) * g(q) > 0) == (u * v > 0)
    return P(f"$f(x)$ олон гишүүнтийн зэрэг ${d}$, $f({p}) = {u}$, $f({q}) = {v}$. $x = {p}$ ба $x = {q}$ хоёрын хооронд хэдэн язгуур байж болох вэ? Давхрын тоогоор нь тоолж, боломжтой бүх тоог бичээрэй.", f"The polynomial $f(x)$ has degree ${d}$, $f({p}) = {u}$ and $f({q}) = {v}$. How many zeros can it have between $x = {p}$ and $x = {q}$, counted with multiplicity? Write all the possible numbers.",
             nums(*ok), [(nums(*allk), "parity", (f"Зарим нь боломжгүй. Захын хоёр утга {'эсрэг' if odd else 'ижил'} тэмдэгтэй.", f"Some of these are impossible. The two end values have {'opposite signs' if odd else 'the same sign'}.")), (nums(*[k for k in allk if k not in ok]), "parity", (f"Тэмдэг {'сондгой' if odd else 'тэгш'} удаа солигдох ёстой.", f"The sign must change an {'odd' if odd else 'even'} number of times.")), (nums(one), "only-one", (f"Энэ бол боломжтой боловч цорын ганц биш. График хооронд нь дээш доош эргэж болно.", "That is possible, but not the only one. The graph can turn up and down in between."))],
             (f"$f({p})$ ба $f({q})$ {'эсрэг' if odd else 'ижил'} тэмдэгтэй. Язгуур бүрийг давхрын тоогоор нь тоолбол тоо нь {par_[0]} байна. Зэрэг ${d}$ тул хариу {nums(*ok)}.", f"$f({p})$ and $f({q})$ have {'opposite signs' if odd else 'the same sign'}. Counted with multiplicity, the number of zeros between them is {par_[1]}. The degree is ${d}$, so the answer is {nums(*ok)}."),
             ("Хоёр захын утгын тэмдгийг жишиж, график тэнхлэгийг хэдэн удаа давж болохыг зураарай.", "Compare the signs of the two end values and sketch how often the graph can pass the axis."), [f"{u}*({v}) {'<' if odd else '>'} 0", f"{max(ok)} <= {d}", *[f"Eq(Mod({k}, 2), {1 if odd else 0})" for k in ok]])


@B.kind("explain", 2, [([-1, 2, 3], [(6, "order"), (1, "all"), (2, "few")]), ([-2, (1, 2)], [(3, "twin"), (1, "nosq"), (6, "order")]), ([-2, (1, 2), 4], [(6, "twin"), (3, "nosq"), (12, "order")])])
def _(z, wr):
    flat_ = [r for r, m in zz(z) for _ in range(m)]
    pairs = sorted({tuple(sorted((flat_[i], flat_[j]))) for i in range(len(flat_)) for j in range(i)})
    c = len(pairs)
    show = lambda p: fs([(p[0], 2)]) if p[0] == p[1] else fs(p)
    fb = {"order": ("Үржигдэхүүний дарааллыг сольсон хосыг дахин тоолжээ.", "Pairs with the factors in another order were counted again."),
          "all": ("Квадрат олон гишүүнтийг хоёр шугаман үржигдэхүүнээр үүсгэнэ. Хэд хэдэн хос бий.", "A quadratic is made of two of the linear factors. There are several pairs."),
          "few": ("Нэг хосыг орхижээ.", "One pair was left out."),
          "twin": ("Хоёр $(x - 1)$ үржигдэхүүнийг ялгаатай гэж тоолжээ. Тэдгээр нь ижил олон гишүүнт өгнө.", "The two factors $(x - 1)$ were counted as different. They give the same polynomial."),
          "nosq": ("$(x - 1)^2$-ыг орхижээ.", "$(x - 1)^2$ was left out.")}
    return P(f"$f(x) = {fs(z)}$. Тэргүүлэх коэффициент нь $1$ байх хоёрдугаар зэргийн хэдэн өөр олон гишүүнтэд $f(x)$ үлдэгдэлгүй хуваагдах вэ?", f"$f(x) = {fs(z)}$. By how many different quadratic polynomials with leading coefficient $1$ is $f(x)$ divisible with no remainder?",
             n(c), [(n(v), "pairs-" + t, fb[t]) for v, t in wr],
             (f"Хуваагч нь $f(x)$-ийн хоёр шугаман үржигдэхүүний үржвэр: ${',\\ '.join(map(show, pairs))}$. Нийт ${c}$.", f"The divisor is the product of two of the linear factors of $f(x)$: ${',\\ '.join(map(show, pairs))}$. That makes ${c}$."),
             ("Квадрат хуваагчийн язгуурууд $f(x)$-ийн язгуурууд байх ёстой.", "The zeros of a quadratic divisor must be zeros of $f(x)$."), [*[f"Eq(rem({FX(z)}, {FX(p)}, x), 0)" for p in pairs], f"Eq({'+'.join('1' for _ in pairs)}, {c})"])


@B.kind("multi-step", 3, [([1, 0, -3, 0], (-2, 2), "x^2 - 4", [1, 0, -4]), ([1, 0, 2, 0], (-1, 1), "x^2 - 1", [1, 0, -1]), ([1, 0, -2, 0], (1, 2), "x^2 - 3x + 2", [1, -3, 2])])
def _(cs, r, q, qc):
    p = [(t, ev(cs, t)) for t in r]
    PP = lambda a: "$" + ",\\ ".join(pt(*v) for v in a) + "$"
    slip = [(t, -t ** 3 + cs[2] * t) for t in r]
    return P(f"$k$ ямар ч тоо байсан $y = {poly(cs)} + k({q})$ функцийн график үргэлж ижил хоёр цэгийг дайрна. Тэр хоёр цэгийн координатыг олоорой.", f"Whatever the number $k$ is, the graph of $y = {poly(cs)} + k({q})$ passes through the same two points. Find the coordinates of these two points.",
             PP(p), [(PP([(t, 0) for t in r]), "rest-dropped", (f"Энд $k$-тай гишүүн тэг болно. Гэхдээ ${poly(cs)}$ хэсэг үлдэнэ.", f"The part with $k$ is zero there, but ${poly(cs)}$ is still left.")), (PP(p[1:]), "missed", ("Хоёр цэг асуусан. $k$-ийн үржигдэхүүн хоёр язгууртай.", "Two points were asked for. The factor next to $k$ has two zeros.")), (PP(slip), "arith", ("$x^3$-ийн тэмдгийг алджээ.", "The sign of $x^3$ was lost."))],
             (f"Утга $k$-гаас хамаарахгүй байхын тулд ${q} = 0$ байна: $x = {r[0]}$ эсвэл $x = {r[1]}$. Тэгвэл $y = {poly(cs)}$-ээс $y = {p[0][1]}$ ба $y = {p[1][1]}$.", f"The value does not depend on $k$ when ${q} = 0$: $x = {r[0]}$ or $x = {r[1]}$. Then $y = {poly(cs)}$ gives $y = {p[0][1]}$ and $y = {p[1][1]}$."),
             ("Ямар $x$-д $k$-ийн нөлөө алга болох вэ?", "For which $x$ does $k$ have no effect?"), [*[f"Eq(({X(qc)}).subs(x, {t}), 0)" for t in r], *[val(cs, *v) for v in p]])


@B.kind("compare", 3, [([2, -3, -11, 6], [-2, Q(1, 2), 3]), ([3, -10, -9, 4], [-1, Q(1, 3), 4]), ([2, 9, -6, -5], [-5, Q(-1, 2), 1])])
def _(cs, z):
    g = cs[::-1]
    a = sorted(1 / Q(r) for r in z)
    assert all(ev(cs, r) == 0 for r in z) and all(ev(g, r) == 0 for r in a)
    return P(f"$f(x) = {poly(cs)}$ функцийн язгуурууд нь ${',\\ '.join(rat(r) for r in z)}$. Коэффициентүүдийг эсрэг дарааллаар бичээд $g(x) = {poly(g)}$ гаргав. $g(x)$-ийн бүх язгуурыг олоорой.", f"The zeros of $f(x) = {poly(cs)}$ are ${',\\ '.join(rat(r) for r in z)}$. Writing the coefficients in reverse order gives $g(x) = {poly(g)}$. Find all the zeros of $g(x)$.",
             xs(*a), [(xs(*sorted(-Q(r) for r in z)), "negated", ("Тэмдгийг нь эсрэгээр авбал $f(-x)$-ийн язгуур гарна.", "Changing the signs gives the zeros of $f(-x)$.")), (xs(*sorted(-r for r in a)), "sign", ("Урвуу тоо зөв, харин тэмдэг нь хэвээр үлдэнэ.", "The reciprocals are right, but the signs stay the same.")), (xs(*z), "unchanged", ("Коэффициентүүд өөр байранд орсон тул язгуур өөрчлөгдөнө. Нэгийг нь орлуулж шалгаарай.", "The coefficients moved to other places, so the zeros change. Put one in and check."))],
             (f"$x \\ne 0$ үед $x^3 \\cdot f\\left(\\frac{{1}}{{x}}\\right) = {poly(g)} = g(x)$. Иймд $f(c) = 0$ бол $g\\left(\\frac{{1}}{{c}}\\right) = 0$. Язгуурууд нь {xs(*a)}.", f"For $x \\ne 0$ we have $x^3 \\cdot f\\left(\\frac{{1}}{{x}}\\right) = {poly(g)} = g(x)$. So $f(c) = 0$ gives $g\\left(\\frac{{1}}{{c}}\\right) = 0$. The zeros are {xs(*a)}."),
             ("$f\\left(\\frac{1}{x}\\right)$-ийг $x^3$-аар үржүүлбэл юу гарах вэ?", "What do you get when you multiply $f\\left(\\frac{1}{x}\\right)$ by $x^3$?"), [*[val(g, r, 0) for r in a], f"Eq(expand(x**3*({X(cs)}).subs(x, 1/x) - ({X(g)})), 0)"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Давхрын тоо ба графикийн хэлбэр", "Multiplicity and the shape of the graph"),
         ("Давхрын тоо сондгой бол график тэнхлэгийг огтолно, тэгш бол шүргэнэ.", "With an odd multiplicity the graph crosses the axis, with an even one it touches."),
         ("Давхрын тоогоор графикийн хэлбэрийг, графикийн хэлбэрээр давхрын тоог тодорхойлох.", "Tell the shape of the graph from the multiplicities, and the multiplicities from the shape."),
         ("$c$ нь $m$ давхрын тоотой язгуур бол $f(x) = (x - c)^m \\cdot q(x)$, $q(c) \\ne 0$. $x = c$ орчимд график $y = q(c)(x - c)^m$-тэй бараг давхцана.", "If $c$ is a zero of multiplicity $m$, then $f(x) = (x - c)^m \\cdot q(x)$ with $q(c) \\ne 0$. Near $x = c$ the graph almost coincides with $y = q(c)(x - c)^m$."))


@C.kind("figure", 1, [(-Q(1, 2), [-1, (2, 2)], [(-1, 2), 2]), (Q(1, 2), [(0, 2), 3], [0, (3, 2)]), (Q(1, 2), [(-1, 2), 2], [-2, (1, 2)])])
def _(a, true, drew):
    Y = lambda z, a=a: f"$y = {fs(z, a)}$"
    cs = cf(drew, a)
    tp = 1 if ev(cs, 0) == 0 else 0  # a lattice point that is not a zero
    lattice(cs, *[r for r, _ in zz(drew)], tp)
    t = next(r for r, m in zz(drew) if m == 2)
    c = next(r for r, m in zz(drew) if m == 1)
    return P(f"Анужин {Y(true)} функцийн графикийг зурах гэж байгаад алдаа гаргав. Зурагт түүний зурсан муруйг өгөв. Тэргүүлэх коэффициент нь зөв. Зурсан муруйн тэгшитгэлийг үржигдэхүүнд задалсан хэлбэрээр бичээрэй.", f"Anujin wanted to draw the graph of {Y(true)} but made a mistake. The figure shows the curve she drew. Its leading coefficient is right. Write the equation of the curve she drew in factored form.",
             Y(drew), [(Y(true), "not-the-figure", ("Энэ нь зурах ёстой байсан функц. Зургийн язгуур бүрийг шалгаарай.", "That is the function she wanted to draw. Check every zero in the figure.")), (Y([r for r, _ in zz(drew)]), "touch-once", ("График нэг язгуур дээр тэнхлэгийг шүргэж байна. Тэр үржигдэхүүн квадрат зэрэгтэй.", "The graph touches the axis at one zero. That factor is squared.")), (Y(drew, -a), "lead-sign")],
             (f"Зурагт график $x = {t}$ дээр шүргэж, $x = {c}$ дээр огтолж байна. Иймд {Y(drew)}. Шалгавал $x = {tp}$ үед $y = {rat(ev(cs, tp))}$.", f"In the figure the graph touches at $x = {t}$ and crosses at $x = {c}$. So it is {Y(drew)}. Check: at $x = {tp}$ it gives $y = {rat(ev(cs, tp))}$."),
             ("Зураг дээр график аль язгуур дээр шүргэж, аль дээр нь огтолж байгааг хараарай.", "Look in the figure where the graph touches the axis and where it crosses it."), [same(X(cs), FX(drew, a)), f"Ne({S(ev(cs, 7))}, {S(fv(true, a, 7))})"], fig=gr(cs))


@C.kind("explain", 2, [
    ("Сондгой зэрэгтэй олон гишүүнт бүр сондгой давхрын тоотой бодит язгууртай.", "Every polynomial of odd degree has a real zero of odd multiplicity.", 0,
     "Сондгой зэрэгтэй бол үзүүрүүд эсрэг зүгт. График заавал хаа нэгтээ тэнхлэгийг огтолно, тэр язгуурын давхрын тоо сондгой.", "With an odd degree the ends point opposite ways. The graph must cross the axis somewhere, and that zero has an odd multiplicity.", ["Eq(Mod(2 + 4 + 2, 2), 0)", "Eq(Mod(5, 2), 1)"]),
    ("Тавдугаар зэргийн олон гишүүнтийн график $x$ тэнхлэгийг гурван цэгт шүргэнэ.", "The graph of a polynomial of degree five touches the $x$-axis at three points.", 2,
     "Шүргэх цэг бүрийн давхрын тоо дор хаяж $2$. Гурван цэгт дор хаяж $2 + 2 + 2 = 6$ болох тул зэрэг $5$-аас хэтэрнэ.", "Each touch needs a multiplicity of at least $2$. Three touches need at least $2 + 2 + 2 = 6$, which is more than the degree $5$.", ["2 + 2 + 2 > 5"]),
    ("$f(x)$, $g(x)$ олон гишүүнтийн графикууд $x$ тэнхлэгийг $x = 1$ дээр шүргэдэг бол $y = f(x) + g(x)$ функцийн график ч тэнхлэгийг $x = 1$ дээр шүргэнэ.", "If the graphs of the polynomials $f(x)$ and $g(x)$ touch the $x$-axis at $x = 1$, then the graph of $y = f(x) + g(x)$ also touches it at $x = 1$.", 1,
     "$(x - 1)^2 + (x - 1)^2 = 2(x - 1)^2$ шүргэнэ. Харин $(x - 1)^2 + (x - 1)^2(x - 2) = (x - 1)^3$ огтолно.", "$(x - 1)^2 + (x - 1)^2 = 2(x - 1)^2$ touches. But $(x - 1)^2 + (x - 1)^2(x - 2) = (x - 1)^3$ crosses.", ["Eq(expand((x-1)**2+(x-1)**2*(x-2)-(x-1)**3), 0)"])])
def _(mn, en, k, wm, we, ch):
    O = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    fb = [("Тохирохгүй жишээ хайж үзээрэй.", "Look for an example that does not fit."),
          ("Биелэх ба биелэхгүй жишээ хоёулаа үнэхээр олдох уу? Шалтгааныг нь бодоорой.", "Is there really an example of each kind? Think about the reason."),
          ("Энгийн жишээ авч шалгаарай. Биелэх тохиолдол бий.", "Try a simple example. There is a case where it holds.")]
    return P(f"“{mn}” Энэ өгүүлбэр хэр олонтаа үнэн бэ? Үргэлж, заримдаа, хэзээ ч үгүй гэсэн гурван хариултын нэгийг бичээрэй.", f"“{en}” How often is this true? Answer always, sometimes or never.",
             O[k], [*[(O[j], "claim", fb[j]) for j in range(3) if j != k], (("зөвхөн тэгш зэрэгтэй үед", "only when the degree is even"), "claim", ("Зэргийн тэгш, сондгой энд хариуг шийдэхгүй. Өгүүлбэрийг дахин уншаарай.", "Whether the degree is even does not settle it here. Read the statement again."))],
             (wm, we), ("Тодорхой жишээ авч, язгууруудынх нь давхрын тоог бодоорой.", "Take concrete examples and think about the multiplicities of their zeros."), ch)


@C.kind("direct", 2, [([(2, 2), -1], 1, 0), ([(-1, 2), 4], 1, 0), ([0, (3, 2)], 2, 1)])
def _(z, a, i):
    c = zz(z)[i][0]
    r = zz(z)[1 - i][0]
    k = Q(a) * (c - r)
    other = fs([r], a)
    near = c + Q(1, 100)
    assert abs(float(fv(z, a, near) / (k * (near - c) ** 2)) - 1) < .02
    M = lambda v: f"$k = {rat(v)}$"
    sq = fs([(c, 2)])
    return P(f"$f(x) = {fs(z, a)}$ функцийн график $x = {c}$ цэгийн ойролцоо $y = k{sq}$ параболтой бараг давхцана. $k$-г олоорой.", f"Near $x = {c}$ the graph of $f(x) = {fs(z, a)}$ almost coincides with the parabola $y = k{sq}$. Find $k$.",
             M(k), [(M(a), "lead", ("Энэ нь зөвхөн тэргүүлэх коэффициент. Нөгөө үржигдэхүүн ч энд тодорхой утгатай.", "That is only the leading coefficient. The other factor also has a value there.")), (M(-k), "sign"), (M(r), "other-zero", ("Энэ нь нөгөө язгуур. Нөгөө үржигдэхүүний утгыг олно.", "That is the other zero. Find the value of the other factor."))],
             (f"$x = {c}$ орчимд ${other}$ бараг өөрчлөгдөхгүй. $x = {c}$ үед түүний утга ${rat(k)}$. Иймд $f(x) \\approx {rat(k)}{sq}$, $k = {rat(k)}$.", f"Near $x = {c}$ the part ${other}$ hardly changes. At $x = {c}$ its value is ${rat(k)}$. So $f(x) \\approx {rat(k)}{sq}$ and $k = {rat(k)}$."),
             (f"${sq}$-аас бусад үржигдэхүүний утгыг $x = {c}$ үед бодоорой.", f"Work out the rest of the product, without ${sq}$, at $x = {c}$."), [f"Eq(cancel(({FX(z, a)})/(x-({c}))**2).subs(x, {c}), {S(k)})"])


@C.kind("reverse", 2, [("(x - k)(x - 2k)(x + 6)", (1, 2), -6), ("(x - k)(x - 3k)(x - 6)", (1, 3), 6), ("(x + k)(x - 2k)(x - 4)", (-1, 2), 4)])
def _(t, mm, r):
    (m1, m2), py = mm, t.replace("2k", "2*k").replace("3k", "3*k").replace(")(", ")*(")
    ks = sorted({Q(0), Q(r, m1), Q(r, m2)})
    for k in [Q(i, 2) for i in range(-30, 31)]:
        z = [m1 * k, m2 * k, r]
        assert (len(set(z)) < 3) == (k in ks) and (k not in ks or len(set(z)) == 2)
    K = lambda *v: "$" + ",\\ ".join(f"k = {rat(q)}" for q in v) + "$"
    m = lambda c: ("" if c == 1 else "-" if c == -1 else str(c)) + "k"
    eq = [f"{m(m1)} = {m(m2)}", f"{m(m1)} = {r}", f"{m(m2)} = {r}"]
    one = lambda i, w: f"${eq[i]}$" if eq[i] == f"k = {rat(v[i])}" else f"${eq[i]}$ {w} $k = {rat(v[i])}$"
    v = [Q(0), Q(r, m1), Q(r, m2)]
    return P(f"$y = {t}$ функцийн график $x$ тэнхлэгийг хаа нэгтээ шүргэх бүх $k$-г олоорой.", f"Find every $k$ for which the graph of $y = {t}$ touches the $x$-axis somewhere.",
             K(*ks), [(K(*[k for k in ks if k]), "missed", ("$k = 0$ үеийг бас шалгаарай. Тэр үед хоёр үржигдэхүүн ижил болно.", "Check $k = 0$ too. Then two factors become the same.")), (K(*sorted(-k for k in ks)), "zero-sign", ("Тэмдгийг сольжээ. $k$-г буцааж орлуулж шалгаарай.", "The signs are changed. Put $k$ back in and check.")), (K(0), "missed", (f"$x = {r}$ язгуур нөгөө хоёр язгуурын аль нэгтэй нь давхцаж бас болно.", f"The zero $x = {r}$ can also coincide with one of the other two."))],
             (f"Шүргэхийн тулд хоёр язгуур давхцах ёстой. Гурван тохиолдол бий: {one(0, 'бол')}; {one(1, 'бол')}; {one(2, 'бол')}.", f"To touch the axis two zeros must coincide. There are three cases: {one(0, 'gives')}; {one(1, 'gives')}; {one(2, 'gives')}."),
             ("Гурван язгуурыг $k$-гаар бичээд, хоёр нь тэнцүү байх бүх тохиолдлыг авч үзээрэй.", "Write the three zeros with $k$ and look at every case in which two of them are equal."), [f"Eq(discriminant(({py}).subs(k, {S(k)}), x), 0)" for k in ks])


@C.kind("figure", 3, [([1, 0, -3, 0], (-1, 2), (1, -2), -1), ([1, -3, 0, 0], (0, 0), (2, -4), 1), ([-1, 3, 0, -1], (2, 3), (0, -1), -1)])
def _(cs, hi, lo, way):
    t, y = hi if way < 0 else lo
    g = [*cs[:-1], cs[-1] - y]
    turning(cs, hi, lo)
    a = cs[0]
    o = next(v for v in range(-9, 10) if v != t and ev(g, v) == 0)
    Y = lambda z, a=a: f"$y = {fs(z, a)}$"
    z = sorted([(t, 2), (o, 1)])
    d = abs(y)
    which = ("дээд", "upper", "доош", "down") if way < 0 else ("доод", "lower", "дээш", "up")
    return P(f"Зурагт $y = {poly(cs)}$ функцийн графикийг эргэлтийн цэгүүдтэй нь өгөв. {which[0].capitalize()} эргэлтийн цэгээрээ $x$ тэнхлэгийг шүргэх хүртэл графикийг {which[2]} зөөв. Шинэ функцийн тэгшитгэлийг үржигдэхүүнд задалсан хэлбэрээр бичээрэй.", f"The figure shows the graph of $y = {poly(cs)}$ with its turning points. The graph is moved {which[3]} until it touches the $x$-axis with its {which[1]} turning point. Write the equation of the new function in factored form.",
             Y(z), [(Y(sorted([(t, 1), (o, 2)])), "swap"), (Y(sorted([(-t, 2), (-o, 1)])), "zero-sign"), (Y(z, -a), "lead-sign", ("Зөөхөд тэргүүлэх коэффициент өөрчлөгдөхгүй.", "Moving the graph does not change the leading coefficient."))],
             (f"График ${d}$ нэгж {which[2]} зөөгдсөн: $y = {poly(g)}$. $x = {t}$ нь $2$ давхрын тоотой язгуур тул ${fs([(t, 2)])}$ үржигдэхүүн гарна. Нөгөө язгуурыг олбол {Y(z)}.", f"The graph moves ${d}$ {'unit' if d == 1 else 'units'} {which[3]}: $y = {poly(g)}$. Here $x = {t}$ is a zero of multiplicity $2$, so ${fs([(t, 2)])}$ is a factor. Finding the other zero gives {Y(z)}."),
             ("Шүргэх цэгийн $x$-ийг уншаад, тэр язгуурын давхрын тоог бодоорой.", "Read the $x$ of the touching point and think about its multiplicity."), [same(f"({X(cs)})-({y})", FX(z, a))], fig=gr(cs, pts=[hi, lo]))


@C.kind("figure", 3, [([-2, 1, 2], Q(1, 2), [(4, "all"), (3, "f"), (6, "deg")]), ([-3, 0, 3], Q(1, 4), [(2, "zero"), (1, "one"), (6, "deg")]), ([-1, 2, 4], -Q(1, 2), [(6, "all"), (3, "f"), (1, "one")])])
def _(z, a, wr):
    cs = cf(z, a)
    m = {}
    for r in z:
        for v in (r, -r):
            m[v] = m.get(v, 0) + 1
    t = [v for v in sorted(m) if m[v] % 2 == 0]
    c = [v for v in sorted(m) if m[v] % 2]
    lattice(cs, *z)
    fb = {"all": ("Энэ нь $x$ тэнхлэгтэй нийлэх бүх цэгийн тоо. Огтлох цэгийг тоолохгүй.", "That is the number of all common points with the $x$-axis. Do not count the points where it crosses."),
          "f": ("Энэ нь $f(x)$-ийн язгуурын тоо.", "That is the number of zeros of $f(x)$."),
          "deg": ("Энэ нь үржвэрийн зэрэг.", "That is the degree of the product."),
          "zero": ("$x = 0$-ийг орхижээ. Энэ нь $f(x)$ ба $f(-x)$ хоёуланд нь язгуур.", "$x = 0$ was left out. It is a zero of both $f(x)$ and $f(-x)$."),
          "one": ("Язгуур бүр $f(x)$, $f(-x)$ хоёуланд нь байгаа эсэхийг шалгаарай.", "Check for each zero whether it belongs to both $f(x)$ and $f(-x)$.")}
    tail = ((f"Хоёр удаа орох нь {xs(*t)}." + (f" Нэг удаа орох {xs(*c)} дээр огтолно." if c else ""), f"The zeros that occur twice are {xs(*t)}." + (f" At {xs(*c)}, which occur once, it crosses." if c else ""))
            if t else ("Давтагдах язгуур алга тул график хаана ч шүргэхгүй, зөвхөн огтолно.", "No zero occurs twice, so the graph touches nowhere and only crosses."))
    J = lambda q: nums(*q)
    return P("Зурагт гуравдугаар зэргийн $y = f(x)$ олон гишүүнтийн графикийг өгөв. $y = f(x) \\cdot f(-x)$ функцийн график $x$ тэнхлэгийг хэдэн цэгт шүргэх вэ? Огтлох цэгийг тоолохгүй.", "The figure shows the graph of a polynomial $y = f(x)$ of degree three. At how many points does the graph of $y = f(x) \\cdot f(-x)$ touch the $x$-axis? Do not count the points where it crosses.",
             n(len(t)), [(n(v), "touch-count-" + k, fb[k]) for v, k in wr],
             (f"$f(x)$-ийн язгуурууд {J(z)}, $f(-x)$-ийнх {J(sorted(-v for v in z))}. {tail[0]}", f"The zeros of $f(x)$ are {J(z)}, those of $f(-x)$ are {J(sorted(-v for v in z))}. {tail[1]}"),
             ("$f(-x)$-ийн график нь $f(x)$-ийнхтэй $y$ тэнхлэгийн хувьд тэгш хэмтэй. Хоёр жагсаалтад давтагдах язгуурыг хайгаарай.", "The graph of $f(-x)$ is the mirror image of $f(x)$ in the $y$-axis. Look for zeros that are in both lists."),
             [f"Eq({len(t)}, {sum(1 for v in m if m[v] == 2)})", same(f"({X(cs)})*({X([-cs[0], cs[1], -cs[2], cs[3]])})", FX([(r, k) for r, k in m.items()], -a * a))], fig=gr(cs))


@C.kind("multi-step", 3, [(1, 4, 8, 3, 1), (-2, 1, 12, 2, 1), (-1, 2, -4, 3, -1)])
def _(p, q, y0, t, s):
    a = Q(y0, p * p * q * q)
    v = fv([(p, 2), (q, 2)], a, t)
    lin2 = Q(y0, p * q) * (t - p) * (t - q)
    a3 = Q(y0, -p ** 3 * -q)
    v3 = a3 * (t - p) ** 3 * (t - q)
    assert a * s > 0
    op = "\\ge" if s > 0 else "\\le"
    return P(f"$P(x)$ нь дөрөвдүгээр зэргийн олон гишүүнт. Бүх $x$-д $P(x) {op} 0$, мөн $P({p}) = P({q}) = 0$, $P(0) = {y0}$. {at_('P', t, 'acc')} олоорой.", f"$P(x)$ is a polynomial of degree four. $P(x) {op} 0$ for every $x$, and $P({p}) = P({q}) = 0$, $P(0) = {y0}$. Find $P({t})$.",
             n(v), [(n(Q(fv([(p, 2), (q, 2)], 1, t))), "lead", ("Тэргүүлэх коэффициентийг $P(0)$-ээр тогтоогоогүй байна.", "The leading coefficient was not fixed with $P(0)$.")), (n(lin2), "touch-once", ("Хоёр язгуурыг нэг нэг удаа тоолжээ. Тэгвэл зэрэг $2$ болж, тэмдэг солигдоно.", "Each zero was counted only once. Then the degree is $2$ and the sign changes.")), (n(v3), "parity", ("Давхрын тоог $3$ ба $1$ гэж авчээ. Тэгвэл график тэнхлэгийг огтолж, тэмдэг солигдоно.", "The multiplicities were taken as $3$ and $1$. Then the graph crosses the axis and the sign changes."))],
             (f"Тэмдэг солигдохгүй тул хоёр язгуурын давхрын тоо тэгш: $P(x) = a{fs([(p, 2), (q, 2)])}$. $P(0) = {p*p*q*q}a = {y0}$, $a = {rat(a)}$. $P({t}) = {rat(a)} \\cdot {(t-p)**2} \\cdot {(t-q)**2} = {rat(v)}$.", f"The sign never changes, so both zeros have an even multiplicity: $P(x) = a{fs([(p, 2), (q, 2)])}$. $P(0) = {p*p*q*q}a = {y0}$, $a = {rat(a)}$. $P({t}) = {rat(a)} \\cdot {(t-p)**2} \\cdot {(t-q)**2} = {rat(v)}$."),
             ("Тэмдэг нь хэзээ ч солигдохгүй функцийн график язгуур дээрээ яах вэ?", "What does the graph do at a zero if the sign never changes?"), [f"Eq(({FX([(p, 2), (q, 2)], a)}).subs(x, 0), {y0})", f"Eq(({FX([(p, 2), (q, 2)], a)}).subs(x, {t}), {S(v)})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Олон гишүүнтийн тэмдэг", "The sign of a polynomial"),
         ("Язгуурууд тоон шулууныг завсруудад хуваана. Завсар дотор тэмдэг өөрчлөгдөхгүй.", "The zeros cut the number line into intervals. Inside an interval the sign does not change."),
         ("Язгуур ба давхрын тоогоор олон гишүүнтийн тэмдгийг тогтоож, тэнцэтгэл биш бодох.", "Find the sign of a polynomial from its zeros and multiplicities, and solve inequalities."),
         ("Нэг завсрын тэмдгийг мэдвэл бусад нь мөрдөгдөнө: сондгой давхрын тоотой язгуур дээр тэмдэг солигдоно, тэгш дээр хэвээр үлдэнэ.", "One known sign gives all the others: at a zero of odd multiplicity the sign changes, at an even one it stays."))


@D.kind("stripped-drill", 1, [
    ([(-4, 3), (1, 2), (5, 1)], -7, ">", [(None, -4), (5, None)], [(None, -4), (1, 5)], [(None, -4, 1), (5, None, 1)]),
    ([(-2, 1), (1, 1), (3, 2)], 5, "<", [(None, -2), (1, 3), (3, None)], [(None, -2), (1, 3)], [(None, -2), (1, None)]),
    ([(-3, 2), (-1, 3), (2, 2)], -4, ">", [(None, -3), (-3, -1)], [(-3, -1), (2, None)], [(None, -1)])])
def _(z, y0, op, ans, alt, end):
    a = Q(y0) / fv(z, 1, 0)
    f = lambda t: fv(z, a, t)
    solves(f, op, ans)
    comp = {-4: [(-4, 1), (1, 5)], -2: [(-2, 1)], -3: [(-1, 2), (2, None)]}[z[0][0]]
    solves(f, "<" if op == ">" else ">", comp)
    T = table(["Язгуур", *(n(r) for r, _ in z)], [["Давхрын тоо", *(n(m) for _, m in z)]]), table(["Zero", *(n(r) for r, _ in z)], [["Multiplicity", *(n(m) for _, m in z)]])
    J = lambda k: [r for r, m in z if m % 2 == k]
    e = ("Энд тэнцүү байх тохиолдол ордоггүй. Язгуур дээр утга нь тэг тул шийд болохгүй.", "The inequality is strict. At a zero the value is zero, so it is not a solution.")
    return P(f"Хүснэгтэд $f(x)$ олон гишүүнтийн бүх язгуурыг өгөв. $f(0) = {y0}$ гэдэг нь мэдэгдэж байгаа. $f(x) {op} 0$ байх бүх $x$-ийг тэнцэтгэл бишээр бичээрэй.{T[0]}", f"The table gives all the zeros of the polynomial $f(x)$. It is known that $f(0) = {y0}$. Write all $x$ with $f(x) {op} 0$ as inequalities.{T[1]}",
             iv(*ans), [(iv(*comp), "complement"), (iv(*alt), "alternating", ("Тэмдэг язгуур бүр дээр солигдоно гэж үзжээ. Тэгш давхрын тоотой язгуур дээр тэмдэг хэвээр үлдэнэ.", "The sign was changed at every zero. At a zero of even multiplicity it stays the same.")), (iv(*end), "strict", e)],
             (f"$f(0) = {y0} {'<' if y0 < 0 else '>'} 0$. Тэмдэг зөвхөн {xs(*J(1))} дээр солигдоно, {xs(*J(0))} дээр хэвээр үлдэнэ. Эндээс {iv(*ans)[0]}.", f"$f(0) = {y0} {'<' if y0 < 0 else '>'} 0$. The sign changes only at {xs(*J(1))} and stays the same at {xs(*J(0))}. So {iv(*ans)[1]}."),
             ("$x = 0$ байгаа завсраас эхлээд хоёр тийш явж, язгуур бүр дээр давхрын тоог хараарай.", "Start from the interval with $x = 0$ and go both ways, looking at the multiplicity of each zero."), [f"Eq(({FX(z, a)}).subs(x, 0), {y0})", *[f"({FX(z, a)}).subs(x, {S(t)}) {op} 0" for t in ([z[0][0] - 1] if ans[0][0] is None else []) + ([z[-1][0] + 1] if ans[-1][1] is None else [])]])


@D.kind("find-the-mistake", 2, [
    ("x^5", "x^3", "<", "x^3", "x^2 < 1", [(-1, 1)], [(None, -1), (0, 1)], [(0, 1)], [1, 0, -1, 0, 0, 0]),
    ("x^4", "x^3", ">", "x^3", "x > 1", [(1, None)], [(None, 0), (1, None)], [(None, 0)], [1, -1, 0, 0, 0]),
    ("x^3", "9x", ">", "x", "x^2 > 9", [(None, -3), (3, None)], [(-3, 0), (3, None)], [(3, None)], [1, 0, -9, 0])])
def _(l, r, op, d, st, bad, ans, part, cs):
    f = lambda t: ev(cs, t)
    solves(f, op, ans)
    comp = {"x^5": [(-1, 0), (1, None)], "x^4": [(0, 1)], "x^3": [(None, -3), (0, 3)]}[l]
    solves(f, "<" if op == ">" else ">", comp)
    fac = {"x^5": "x^3(x - 1)(x + 1)", "x^4": "x^3(x - 1)", "x^3": "x(x - 3)(x + 3)"}[l]
    fx = f"{l} - {r}"
    same_ = iv(*bad)[1] == f"${st}$"  # the divided form is already the answer
    got = ("", "") if same_ else (f"${st}$ гаргаад, ", f"got ${st}$ and ")
    return P(f"Тэмүүлэн ${l} {op} {r}$ тэнцэтгэл бишийн хоёр талыг ${d}$-д хувааж{',' if same_ else ''} {got[0]}{iv(*bad)[0]} гэж хариулав. Энэ буруу. Зөв хариуг бичээрэй.", f"Temuulen divided both sides of ${l} {op} {r}$ by ${d}${' and' if same_ else ','} {got[1]}answered {iv(*bad)[1]}. That is wrong. Write the right answer.",
             iv(*ans), [(iv(*bad), "divided-unknown-sign", (f"Энэ нь Тэмүүлэний хариу. ${d}$ сөрөг байж болох тул тэнцэтгэл бишийг түүнд шууд хувааж болохгүй.", f"That is Temuulen's answer. ${d}$ can be negative, so the inequality cannot simply be divided by it.")), (iv(*comp), "complement"), (iv(*part), "missed", ("Шийдийн нэг хэсэг л байна. Тэгээс бага ба их $x$-ийг хоёуланг нь шалгаарай.", "That is only a part of the solution. Check both negative and positive $x$."))],
             (f"Бүгдийг нэг талд гаргана: ${fx} {op} 0$, ${fac} {op} 0$. Завсар бүрийн тэмдгийг шалгавал {iv(*ans)[0]}.", f"Bring everything to one side: ${fx} {op} 0$, ${fac} {op} 0$. Checking the sign in every interval gives {iv(*ans)[1]}."),
             ("Хуваахын оронд бүх гишүүнийг зүүн талд гаргаж, үржигдэхүүнд задлаарай.", "Instead of dividing, bring all terms to the left side and factor."), [same(X(cs), fx.replace("^", "**").replace("9x", "9*x")), same(X(cs), fac.replace("^", "**").replace("(", "*(", 1).replace(")(", ")*("))])


@D.kind("figure", 3, [
    ([-3, -1, 2], Q(1, 2), "-x", ">", lambda t: -t, [(None, -2), (1, 3)], [((-3, -1), (2, None)), ((-2, 1), (3, None)), ((None, -3), (-1, 2))]),
    ([-1, 1, 4], Q(1, 2), "x + 2", "<", lambda t: t + 2, [(None, -3), (-1, 2)], [((None, -1), (1, 4)), ((-3, -1), (2, None)), ((None, 1), (3, 6))]),
    ([-4, 0, 2], -Q(1, 4), "2x", ">", lambda t: 2 * t, [(None, -2), (0, 1)], [((None, -4), (0, 2)), ((-2, 0), (1, None)), ((None, -8), (0, 4))])])
def _(z, a, inner, op, g, ans, wr):
    cs = cf(z, a)
    solves(lambda t: ev(cs, g(t)), op, ans)
    solves(lambda t: ev(cs, t), op, wr[0])
    solves(lambda t: ev(cs, g(t)), "<" if op == ">" else ">", wr[1])
    lattice(cs, *z)
    un = ("$y$ тэнхлэгийн хувьд тэгш хэмээр", "reflected in the $y$-axis") if inner == "-x" else ("$2$ нэгж зүүн тийш", "moved $2$ units to the left") if inner == "x + 2" else ("$2$ дахин нарийссан", "$2$ times narrower")
    last = {"-x": (f"Энэ нь $-f(x) > 0$ тэнцэтгэл бишийн шийд. Хасах тэмдэг хаалтан дотор байна.", "That solves $-f(x) > 0$. The minus sign is inside the bracket."),
            "x + 2": ("Баруун тийш зөөжээ. $x + 2$ нь хуучин тоо болох тул $x$ нь $2$-оор бага.", "The graph was moved to the right. $x + 2$ is the old number, so $x$ is smaller by $2$."),
            "2x": ("$2$-оор үржүүлжээ. $2x$ нь хуучин тоо болох тул $x$ нь $2$ дахин бага.", "The numbers were multiplied by $2$. $2x$ is the old number, so $x$ is half of it.")}[inner]
    base = iv(*wr[0], v="u")
    return P(f"Зурагт гуравдугаар зэргийн $y = f(x)$ олон гишүүнтийн графикийг өгөв. $f({inner}) {op} 0$ байх бүх $x$-ийг тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graph of a polynomial $y = f(x)$ of degree three. Write all $x$ with $f({inner}) {op} 0$ as inequalities.",
             iv(*ans), [(iv(*wr[0]), "not-transformed", (f"Энэ нь $f(x) {op} 0$ тэнцэтгэл бишийн шийд.", f"That is the solution of $f(x) {op} 0$.")), (iv(*wr[1]), "complement"), (iv(*wr[2]), "wrong-transform", last)],
             (f"Зургаас $f(u) {op} 0$ бол {base[0]}. $u = {inner}$ гэж орлуулбал {iv(*ans)[0]}.", f"From the figure, $f(u) {op} 0$ for {base[1]}. Putting $u = {inner}$ gives {iv(*ans)[1]}."),
             (f"${inner}$-{'ыг' if inner == 'x + 2' else 'ийг'} $u$ гэж тэмдэглээд, эхлээд $u$-г графикаас олоорой.", f"Call ${inner}$ by the letter $u$ and find $u$ from the graph first."), [f"({X(cs)}).subs(x, ({inner.replace('2x', '2*x')}).subs(x, {S((p[0] + p[1]) / Q(2) if None not in p else (p[1] - 1 if p[0] is None else p[0] + 1))})) {op} 0" for p in ans], fig=gr(cs))


@D.kind("multi-step", 2, [
    ("2", "(x - 1)^2(4 - x)", [-1, 6, -9, 4], [(None, 1), (1, 4)], [((None, 4),), ((None, 4, 1),), ((4, None),)], "(x - 1)^2", 1),
    ("5", "(x + 2)(x - 3)^2", [1, -4, -3, 18], [(-2, 3), (3, None)], [((-2, None),), ((-2, None, 1),), ((None, -2),)], "(x - 3)^2", 3),
    ("3", "9x^2 - x^4", [-1, 0, 9, 0, 0], [(-3, 0), (0, 3)], [((-3, 3),), ((-3, 3, 1),), ((None, -3), (3, None))], "x^2", 0)])
def _(b, t, cs, ans, wr, sq, hole):
    f = lambda v: ev(cs, v)
    solves(f, ">", ans)
    solves(f, "\\ge", wr[1])
    solves(f, "<", wr[2])
    py = t.replace("^", "**").replace("9x", "9*x").replace(")(", ")*(").replace("2(4", "2*(4")
    ex = f"${t} = x^2(9 - x^2)$" if hole == 0 else ""
    return P(f"$y = \\log_{b}\\left({t}\\right)$ функцийн тодорхойлогдох мужийг тэнцэтгэл бишээр бичээрэй.", f"Write the domain of $y = \\log_{b}\\left({t}\\right)$ as inequalities.",
             iv(*ans), [(iv(*wr[0]), "hole-missed", (f"$x = {hole}$ үед логарифм доторх илэрхийлэл $0$ болно. $0$-ээс логарифм авч болохгүй.", f"At $x = {hole}$ the expression inside the logarithm is $0$. There is no logarithm of $0$.")), (iv(*wr[1]), "strict", ("Логарифм доторх илэрхийлэл тэгээс эрс их байх ёстой. Тэг болох $x$ бүрийг хасна.", "The expression inside the logarithm must be greater than zero. Leave out every $x$ that makes it zero.")), (iv(*wr[2]), "complement", ("Энд логарифм доторх илэрхийлэл сөрөг байна.", "There the expression inside the logarithm is negative."))],
             ((f"{ex}. " if ex else "") + f"${t} > 0$ байх ёстой. ${sq}$ сөрөг болохгүй ч $x = {hole}$ үед тэг болно. Нөгөө үржигдэхүүн эерэг байх нөхцөлтэй нэгтгэвэл {iv(*ans)[0]}.", (f"{ex}. " if ex else "") + f"We need ${t} > 0$. ${sq}$ is never negative, but it is zero at $x = {hole}$. Together with the condition that the rest is positive, {iv(*ans)[1]}."),
             ("Логарифм доторх илэрхийллийн тэмдгийг язгууруудынх нь тусламжтай олоорой.", "Find the sign of the expression inside the logarithm with the help of its zeros."), [same(X(cs), py), val(cs, hole, 0), *[f"({X(cs)}).subs(x, {S((p[0] + p[1]) / Q(2) if None not in p else (p[1] - 1 if p[0] is None else p[0] + 1))}) > 0" for p in ans]])


@D.kind("figure", 3, [([-4, 1, 3], Q(1, 6), 1, 1), ([-3, 2], Q(1, 2), -1, 2), ([-3, 0, 3], -Q(1, 3), -1, 3)])
def _(z, a, m, b):
    cs, g = cf(z, a), [m, b]
    r = -Q(b, m)
    lattice(cs, *z), lattice(g, r, 0)
    h = lambda t: ev(cs, t) * ev(g, t)
    R = range(-5, 6)
    c = [t for t in R if h(t) >= 0]
    o = [("strict", len([t for t in R if h(t) > 0]), ("Язгууруудыг орхижээ. Тэнд үржвэр $0$ бөгөөд нөхцөл биелнэ.", "The zeros were left out. There the product is $0$ and the condition holds.")),
         ("complement", len([t for t in R if h(t) <= 0]), ("Энэ нь үржвэр $0$-ээс ихгүй байх бүхэл тооны тоо.", "That counts the integers where the product is at most $0$.")),
         ("one-graph", len([t for t in R if ev(cs, t) >= 0]), ("Зөвхөн муруйг харжээ. Шулууны тэмдэг бас нөлөөлнө.", "Only the curve was used. The sign of the line matters too."))]
    zs = sorted({*z, int(r)})
    L = nums(*c)
    return P("Зурагт $y = f(x)$ муруй ба $y = g(x)$ шулууныг зуржээ. Хоёр функцийн бүх язгуур харагдаж байгаа. $-5 \\le x \\le 5$ байх хэдэн бүхэл $x$-д $f(x) \\cdot g(x) \\ge 0$ байх вэ?", "The figure shows the curve $y = f(x)$ and the straight line $y = g(x)$. All the zeros of both functions can be seen. For how many integers $x$ with $-5 \\le x \\le 5$ is $f(x) \\cdot g(x) \\ge 0$?",
             n(len(c)), [(n(v), t, w) for t, v, w in o],
             (f"Үржвэр ${',\\ '.join(map(str, zs))}$ дээр $0$ болно. Бусад газар хоёр график тэнхлэгийн нэг талд байвал үржвэр эерэг. Тохирох тоонууд: {L}. Нийт ${len(c)}$.", f"The product is $0$ at ${',\\ '.join(map(str, zs))}$. Elsewhere it is positive when both graphs are on the same side of the axis. The integers are {L}, which makes ${len(c)}$."),
             ("Хоёр график $x$ тэнхлэгийн нэг талд байх завсруудыг олоорой. Язгууруудыг тусад нь шалгаарай.", "Find the intervals where both graphs are on the same side of the $x$-axis. Check the zeros separately."), [f"({X(cs)}).subs(x, {t})*({m}*({t})+({b})) {'>=' if t in c else '<'} 0" for t in R], fig=gr(cs, more=[g]))


@D.kind("reverse", 3, [
    ("\\le", [-2, (1, 3, 1)], [(-2, 2), 1, 3], 0, 6), ("\\ge", [(-1, 2, 1), 4], [-1, 2, (4, 2)], 0, 8), ("\\le", [0, (2, 5, 1)], [(0, 2), 2, 5], 1, 8)])
def _(op, sol, z, at, y):
    a = Q(y) / fv(z, 1, at)
    f = lambda t: fv(z, a, t)
    solves(f, op, sol)
    FF = lambda z, a: f"$f(x) = {fs(z, a)}$"
    iso = next(r for r, m in zz(z) if m == 2)
    ends = [r for r, m in zz(z) if m == 1]
    sw = [(r, 2 if r == ends[0] else 1) for r, _ in zz(z)]
    sa = Q(y) / fv(sw, 1, at)
    return P(f"$f(x)$ нь дөрөвдүгээр зэргийн олон гишүүнт. $f(x) {op} 0$ тэнцэтгэл бишийн бүх шийд нь {iv(*sol)[0]}. Мөн $f({at}) = {y}$. $f(x)$-ийг үржигдэхүүнд задалсан хэлбэрээр бичээрэй.", f"$f(x)$ is a polynomial of degree four. All the solutions of $f(x) {op} 0$ are {iv(*sol)[1]}. Also $f({at}) = {y}$. Write $f(x)$ in factored form.",
             FF(z, a), [(FF(sw, sa), "swap", (f"$x = {iso}$ дангаараа шийд болж байгаа тул график тэнд шүргэнэ.", f"$x = {iso}$ is a solution on its own, so the graph touches there.")), (FF(z, 1 if a != 1 else 2), "lead", (f"$f({at}) = {y}$ нөхцөл биелэхгүй байна.", f"The condition $f({at}) = {y}$ does not hold.")), (FF(sorted([(-r, m) for r, m in zz(z)]), a), "zero-sign"), (FF([(r, 1) for r, _ in zz(z)], a), "touch-once", ("Энэ нь гуравдугаар зэргийнх. Шүргэх язгуурыг хоёр удаа тоолно.", "This has degree three. The zero where it touches counts twice."))],
             (f"$x = {iso}$ бол завсарт ороогүй ганц цэг тул график тэнд шүргэнэ, давхрын тоо $2$. {xs(*ends)} дээр огтолно. $f(x) = a{fs(z)}$, $f({at}) = {rat(fv(z, 1, at))}a = {y}$, $a = {rat(a)}$.", f"$x = {iso}$ is a single point outside the interval, so the graph touches there and the multiplicity is $2$. It crosses at {xs(*ends)}. $f(x) = a{fs(z)}$, $f({at}) = {rat(fv(z, 1, at))}a = {y}$, $a = {rat(a)}$."),
             ("Шийдийн дотор ганцаараа байгаа тоо графикийн ямар цэгийг илэрхийлэх вэ?", "What point of the graph does the single number in the solution stand for?"), [f"Eq(({FX(z, a)}).subs(x, {at}), {y})", *[f"Eq(({FX(z, a)}).subs(x, {r}), 0)" for r, _ in zz(z)], f"Eq({sum(m for _, m in zz(z))}, 4)"])


@D.kind("reverse", 3, [
    ("(x - 3)(x + 2)(x - k)", [3, -2], 3, ">", "pos", (0, -2, -3)), ("(x + 4)(x - 1)(x - k)", [-4, 1], -4, "<", "neg", (0, 1, 4)), ("(x - 2)^2(x + 1)(x - k)", [(2, 2), -1], -1, ">", "all", (0, 1, 2))])
def _(t, z, k, sgn, dom, wr):
    f = lambda k, x: fv(z, 1, x) * (x - k)
    g = [Q(i, 4) for i in range(-60, 61)]
    ok = {"pos": lambda t: t > 0, "neg": lambda t: t < 0, "all": lambda t: True}[dom]
    good = lambda v: v >= 0 if sgn == ">" else v <= 0
    holds = lambda k: all(good(f(k, t)) for t in g if ok(t))
    assert holds(k) and not any(holds(Q(j, 2)) for j in range(-20, 21) if Q(j, 2) != k)
    ran = {"pos": ("$x > 0$ үед", "$x > 0$"), "neg": ("$x < 0$ үед", "$x < 0$"), "all": ("Ямар ч $x$-д", "any real $x$")}[dom]
    say = ("сөрөг", "negative") if sgn == ">" else ("эерэг", "positive")
    K = lambda v: f"$k = {rat(v)}$"
    opts = []
    for w in wr:
        c = next(t for t in sorted(g, key=lambda q: (q.q, abs(q))) if ok(t) and not good(f(w, t)))
        opts.append((K(w), "test-a-point", (f"$k = {w}$ үед $f({rat(c)}) = {rat(f(w, c))}$ болно. Тэмдэг тохирохгүй.", f"With $k = {w}$ we get $f({rat(c)}) = {rat(f(w, c))}$. The sign is wrong.")))
    return P(f"$f(x) = {t}$. {ran[0]} $f(x)$ хэзээ ч {say[0]} утга авдаггүй. $k$-г олоорой.", f"$f(x) = {t}$. For {ran[1]} the value of $f(x)$ is never {say[1]}. Find $k$.",
             K(k), opts,
             (f"$x = {k}$ дээр $(x {sg(-k)})$ үржигдэхүүн тэмдгээ сольдог. $f(x)$-ийн тэмдэг хэвээр үлдэхийн тулд энэ үржигдэхүүн хоёр удаа орох ёстой, иймд $k = {k}$. Тэгвэл $f(x) = {fs(sorted([*[(r, m) for r, m in zz(z) if r != k], (k, 2)]))}$.", f"At $x = {k}$ the factor $(x {sg(-k)})$ changes its sign. To keep the sign of $f(x)$ this factor must occur twice, so $k = {k}$. Then $f(x) = {fs(sorted([*[(r, m) for r, m in zz(z) if r != k], (k, 2)]))}$."),
             ("Аль үржигдэхүүн энэ мужид тэмдгээ сольж байна вэ? Түүнийг юугаар засах вэ?", "Which factor changes its sign in this range? What can repair that?"), [f"{S(f(k, t))} {'>=' if sgn == '>' else '<='} 0" for t in (Q(1, 2), Q(2), Q(5)) if ok(t)] + [f"{S(f(k, -t))} {'>=' if sgn == '>' else '<='} 0" for t in (Q(1, 2), Q(2), Q(5)) if ok(-t)])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Хуваалт ба Безугийн теорем", "Division and the remainder theorem"),
          ("$f(x)$-ийг $x - c$-д хуваахад үлдэгдэл нь $f(c)$.", "Dividing $f(x)$ by $x - c$ leaves the remainder $f(c)$."),
          ("$f(x) = (x - c) \\cdot q(x) + r$ адилтгалыг томьёо, график, хүснэгттэй холбох.", "Use the identity $f(x) = (x - c) \\cdot q(x) + r$ with formulas, graphs and tables."),
          ("$f(x) = (x - c) \\cdot q(x) + r$ бүх $x$-д үнэн. Тохиромжтой $x$ орлуулбал шаардлагагүй хэсэг алга болно.", "$f(x) = (x - c) \\cdot q(x) + r$ holds for every $x$. A well chosen $x$ makes the unwanted part disappear."))


@E_.kind("direct", 1, [([2, -3, 4, -5], 3), ([1, 2, -6, 1], -2), ([3, -5, -7, 9], 2)])
def _(cs, c):
    a, b, d, e = cs
    nest = f"(({'' if a == 1 else a}x {sg(b)})x {sg(d)})x {sg(e)}"
    r = ev(cs, c)
    s1 = a * c + b
    s2 = s1 * c + d
    return P(f"$f(x) = {nest}$. $f(x)$-ийг $x {sg(-c)}$-{en_(c, 'dat')} хуваахад гарах үлдэгдлийг олоорой.", f"$f(x) = {nest}$. Find the remainder when $f(x)$ is divided by $x {sg(-c)}$.",
             n(r), [(n(ev(cs, -c)), "wrong-c", (f"{at_('f', -c, 'acc')} бодсон байна. $x {sg(-c)} = 0$ байх $x$-ийг авна.", f"That is $f({-c})$. Take the $x$ that makes $x {sg(-c)} = 0$.")), (n(s2), "halfway", ("Сүүлийн үржүүлэх, нэмэх алхмыг хийгээгүй байна.", "The last step, one more multiplication and addition, is missing.")), (n(e), "const")],
             (f"Үлдэгдэл нь $f({c})$. Дотроос нь бодвол ${a} \\cdot {par(c)} {sg(b)} = {s1}$, ${s1} \\cdot {par(c)} {sg(d)} = {s2}$, ${s2} \\cdot {par(c)} {sg(e)} = {r}$. Энэ бол Горнерийн схем.", f"The remainder is $f({c})$. Working from the inside, ${a} \\cdot {par(c)} {sg(b)} = {s1}$, ${s1} \\cdot {par(c)} {sg(d)} = {s2}$, ${s2} \\cdot {par(c)} {sg(e)} = {r}$. This is Horner's scheme."),
             ("Хаалт нээх шаардлагагүй. Хуваагчийг тэг болгох $x$-ийг орлуулж, дотроос нь бодоорой.", "There is no need to open the brackets. Put in the $x$ that makes the divisor zero and work from the inside."), [val(cs, c, r), same(X(cs), f"(({a}*x+({b}))*x+({d}))*x+({e})")])


@E_.kind("reverse", 1, [([2, -3, 1, 5], 3), ([2, 5, -4, 3], -2), ([3, -7, 0, 5], 2)])
def _(cs, c):
    b = [cs[0]]
    for v in cs[1:]:
        b.append(b[-1] * c + v)
    D_ = lambda c: f"$x {sg(-c)}$"
    pr = cs[0] * c
    T = lambda u, l: table([u, *(n(v) for v in cs)], [[l, *(n(v) for v in b)]])
    return P(f"Олон гишүүнтийг нэг шугаман хоёр гишүүнтэд Горнерийн схемээр хуваав. Дээд мөрөнд олон гишүүнтийн коэффициентүүд, доод мөрөнд ногдворын коэффициентүүд ба үлдэгдэл байна. Хуваагчийг $x - c$ эсвэл $x + c$ хэлбэрээр бичээрэй.{T('Дээд мөр', 'Доод мөр')}", f"A polynomial was divided by a linear binomial with Horner's scheme (synthetic division). The top row holds its coefficients, the bottom row the coefficients of the quotient and the remainder. Write the divisor in the form $x - c$ or $x + c$.{T('Top', 'Bottom')}",
             D_(c), [(D_(-c), "wrong-c", ("Тэмдгийг сольжээ. Схемд $c$-г ашиглахад хуваагч нь $x - c$ байна.", "The sign is wrong. When the scheme uses $c$, the divisor is $x - c$.")), (D_(pr), "not-divided", (f"${pr}$ бол $c$ ба ${cs[0]}$-{en_(cs[0], 'gen')} үржвэр. $c$-г олохын тулд хуваана.", f"${pr}$ is the product of $c$ and ${cs[0]}$. Divide to find $c$.")), (D_(b[-1]), "remainder", (f"${b[-1]}$ бол үлдэгдэл. Хуваагчийг асуусан.", f"${b[-1]}$ is the remainder. The question asks for the divisor."))],
             (f"Доод мөрийн хоёр дахь тоо: ${cs[1]} + {cs[0]}c = {b[1]}$, эндээс $c = {c}$. Дараагийнхаар шалгавал ${cs[2]} + {par(b[1])} \\cdot {par(c)} = {b[2]}$. Хуваагч нь {D_(c)}.", f"The second number at the bottom gives ${cs[1]} + {cs[0]}c = {b[1]}$, so $c = {c}$. The next one checks: ${cs[2]} + {par(b[1])} \\cdot {par(c)} = {b[2]}$. The divisor is {D_(c)}."),
             ("Доод мөрийн хоёр дахь тоо яаж гардгийг $c$-гээр бичээрэй.", "Write how the second number of the bottom row comes from $c$."), [f"Eq({cs[i]} + ({b[i-1]})*({c}), {b[i]})" for i in range(1, 4)])


@E_.kind("figure", 2, [(2, 3, [Q(1, 2), -2, -1], 4), (-1, -4, [-Q(1, 2), -1, Q(9, 2)], 1), (3, 5, [1, -4, 2], 0)])
def _(c, r, q, t):
    qt = ev(q, t)
    lattice(q, t)
    v = (t - c) * qt + r
    f = lambda qs: f"(x {sg(-c)}) \\cdot {qs} {sg(r)}"
    return P(f"$f(x) = {f('q(x)')}$. Зурагт $y = q(x)$ ногдворын графикийг өгөв. {at_('f', t, 'acc')} олоорой.", f"$f(x) = {f('q(x)')}$. The figure shows the graph of the quotient $y = q(x)$. Find $f({t})$.",
             n(v), [(n(v - r), "no-remainder", ("Үлдэгдлийг нэмээгүй байна.", "The remainder was not added.")), (n(qt + r), "no-divisor", (f"{at_('q', t, 'acc')} $({t} {sg(-c)})$-{en_(c, 'ins')} үржүүлээгүй байна.", f"$q({t})$ was not multiplied by $({t} {sg(-c)})$.")), (n(r), "remainder", (f"Энэ нь $f({c})$, өөрөөр хэлбэл $x {sg(-c)}$-{en_(c, 'dat')} хуваасан үлдэгдэл.", f"That is $f({c})$, the remainder on division by $x {sg(-c)}$.")), (n(qt), "halfway", (f"Энэ нь $q({t})$.", f"That is $q({t})$."))],
             (f"Графикаас $q({t}) = {rat(qt)}$. $f({t}) = ({t} {sg(-c)}) \\cdot {par(qt)} {sg(r)} = {rat(v)}$.", f"From the graph $q({t}) = {rat(qt)}$. $f({t}) = ({t} {sg(-c)}) \\cdot {par(qt)} {sg(r)} = {rat(v)}$."),
             (f"{at_('q', t, 'acc')} графикаас уншаарай.", f"Read $q({t})$ from the graph."), [f"Eq(((x-({c}))*({X(q)})+({r})).subs(x, {t}), {S(v)})"], fig=gr(q))


@E_.kind("figure", 2, [
    ([1, 0, -3, 1], 3, [(-1, 3), (1, -1)], [(3, "deg"), (1, "one"), (0, "value")]),
    ([Q(1, 4), 0, -2, 0, 3], 3, [(-2, -1), (0, 3), (2, -1)], [(4, "deg"), (1, "one"), (2, "touch")]),
    ([Q(1, 2), -Q(3, 2), 0, 0], 1, [(0, 0), (2, -2)], [(3, "deg"), (0, "value"), (2, "near")])])
def _(cs, r, tp, wr):
    c = count(cs, r)
    turning(cs, *tp)
    fb = {"deg": (f"Энэ нь зэрэг, өөрөөр хэлбэл хамгийн их байж болох тоо. $y = {r}$ шулуун графиктай хэдэн цэгт нийлж байгааг тоолоорой.", f"That is the degree, the largest possible number. Count the points where the line $y = {r}$ meets the graph."),
          "one": (f"$c$ бүрт нэг үлдэгдэл бий, гэхдээ хэд хэдэн $c$ ижил үлдэгдэл өгч болно.", "Each $c$ gives one remainder, but several $c$ can give the same one."),
          "value": (f"$y = {r}$ шулуун графиктай нийлж байна. Дахин хараарай.", f"The line $y = {r}$ does meet the graph. Look again."),
          "touch": (f"$y = {r}$ шулуун графикийг нэг цэгт шүргэж, өөр цэгүүдэд огтолно. Бүгдийг тоолно.", f"The line $y = {r}$ touches the graph at one point and crosses it at others. All of them count."),
          "near": (f"Зургийг дахин хараарай. $y = {r}$ нь дээд эргэлтийн цэгээс дээгүүр өнгөрнө.", f"Look at the figure again. The line $y = {r}$ passes above the upper turning point.")}
    return P(f"Зурагт $y = f(x)$ олон гишүүнтийн графикийг бүх эргэлтийн цэгтэй нь өгөв. $f(x)$-ийг $x - c$-д хуваахад үлдэгдэл нь ${r}$ гардаг хэдэн ялгаатай $c$ тоо байх вэ?", f"The figure shows the graph of a polynomial $y = f(x)$ with all its turning points. For how many different numbers $c$ does dividing $f(x)$ by $x - c$ leave the remainder ${r}$?",
             n(c), [(n(v), "remainder-" + k, fb[k]) for v, k in wr],
             (f"Үлдэгдэл нь $f(c)$. Иймд $f(c) = {r}$ байх $c$-г тоолно. $y = {r}$ шулуун графиктай ${c}$ цэгт нийлнэ.", f"The remainder is $f(c)$. So count the $c$ with $f(c) = {r}$. The line $y = {r}$ meets the graph at ${c}$ {'point' if c == 1 else 'points'}."),
             ("$x - c$-д хуваасан үлдэгдэл графикийн ямар хэмжигдэхүүн бэ?", "What does the remainder on division by $x - c$ mean on the graph?"), [f"Eq(len(Poly({X(cs)}-({r}), x).real_roots(multiple=False)), {c})"], fig=gr(cs, pts=tp))


@E_.kind("direct", 2, [
    ("x^9 + 3x^4 - 4x + 2", "x^2 - 1", "x^2 = 1", [1, 0, 0, 0, 0, 3, 0, 0, -4, 2], [1, 0, -1], (-3, 5), [("2", "f1"), ("-4x + 2", "low"), ("-4x + 6", "odd")]),
    ("x^6 - 2x^5 + x + 4", "x^2 + 1", "x^2 = -1", [1, -2, 0, 0, 0, 1, 4], [1, 0, 1], (-1, 3), [("-x + 5", "wrongsq"), ("x + 4", "low"), ("x + 1", "odd")]),
    ("x^5 + x^4 - 3x", "x^2 - 2", "x^2 = 2", [1, 1, 0, 0, -3, 0], [1, 0, -2], (1, 4), [("-2x + 1", "wrongsq"), ("-3x", "low"), ("-3x + 8", "odd")])])
def _(t, d, sq, cs, ds, r, wr):
    q, rem = np.polydiv([float(v) for v in cs], [float(v) for v in ds])
    assert abs(rem[-2] - r[0]) < 1e-9 and abs(rem[-1] - r[1]) < 1e-9
    v = sq.split("= ")[1]
    L = f"{poly(list(r))}"
    fb = {"f1": ("Энэ нь $f(1)$, өөрөөр хэлбэл $x - 1$-д хуваасан үлдэгдэл.", "That is $f(1)$, the remainder on division by $x - 1$."), "low": ("Дээд зэргийн гишүүд ч үлдэгдэлд хувь нэмэр оруулна.", "The higher terms also give something to the remainder."),
          "odd": ("Сондгой зэргээс нэг $x$ үлдэх ёстой, жишээ нь $x^5 = (x^2)^2 \\cdot x$.", "From an odd power one $x$ must be left, for example $x^5 = (x^2)^2 \\cdot x$."), "wrongsq": (f"$x^2$-ийн оронд буруу тоо тавьжээ. ${d} = 0$ үед ${sq}$.", f"The wrong number was put in place of $x^2$. When ${d} = 0$, we have ${sq}$.")}
    pw = {"1": ("x^9 = (x^2)^4 \\cdot x", "x", "x^4 = (x^2)^2", "1"), "-1": ("x^6 = (x^2)^3", "-1", "x^5 = (x^2)^2 \\cdot x", "x"), "2": ("x^5 = (x^2)^2 \\cdot x", "4x", "x^4 = (x^2)^2", "4")}[v]
    return P(f"$f(x) = {t}$ олон гишүүнтийг ${d}$-{en_(ds[-1], 'dat')} хуваахад гарах үлдэгдлийг $ax + b$ хэлбэрээр бичээрэй.", f"Find the remainder when the polynomial $f(x) = {t}$ is divided by ${d}$. Write it in the form $ax + b$.",
             f"${L}$", [(f"${w}$", "powers-" + k, fb[k]) for w, k in wr],
             (f"${d} = 0$ үед ${sq}$. Тиймээс $x^2$ бүрийн оронд ${v}$ бичиж болно: ${pw[0]}$ нь ${pw[1]}$ болж, ${pw[2]}$ нь ${pw[3]}$ болно. Үлдэгдэл ${L}$.", f"When ${d} = 0$, we have ${sq}$. So every $x^2$ may be replaced by ${v}$: ${pw[0]}$ becomes ${pw[1]}$ and ${pw[2]}$ becomes ${pw[3]}$. The remainder is ${L}$."),
             (f"${d}$ тэг болоход $x^2$ хэдтэй тэнцэх вэ? Дээд зэргүүдийг $x^2$-аар илэрхийлээрэй.", f"What is $x^2$ equal to when ${d}$ is zero? Write the higher powers with $x^2$."), [f"Eq(rem({t.replace('^', '**').replace('3x', '3*x').replace('4x', '4*x').replace('2x', '2*x')}, {d.replace('^', '**')}, x) - ({r[0]}*x+({r[1]})), 0)"])


@E_.kind("compare", 3, [([1, -2, 1, 7], 2), ([1, 1, 0, -5], 2), ([1, 2, 0, 12], -1)])
def _(cs, c):
    r = ev(cs, c)
    a = r + c + 1
    fn = lambda k: ev(cs, k)
    lo = max(c + 1, 1)
    first = next(k for k in range(lo, 200) if fn(k) % (k - c) == r)
    assert first == a
    d = f"x {sg(-c)}"
    dn = f"n {sg(-c)}"
    v2 = r + 1
    fb2 = (f"$n = {v2}$ үед хуваагч ${v2 - c}$ нь {W(r, 'abl')} ихгүй байна. Хуваагч нь $n$ биш, ${dn}$.", f"For $n = {v2}$ the divisor is ${v2 - c}$, not greater than ${r}$. The divisor is ${dn}$, not $n$.") if v2 < a else (f"$n = {v2}$ үед биелнэ, гэхдээ үүнээс бага $n$ бий.", f"It holds for $n = {v2}$, but there is a smaller $n$.")
    return P(f"$f(x) = {poly(cs)}$ олон гишүүнтийг ${d}$-{en_(c, 'dat')} хуваахад үлдэгдэл ${r}$. Харин $f(n)$ тоог ${dn}$ тоонд хуваахад гарах үлдэгдэл ${r}$ байх хамгийн бага натурал $n$-ийг олоорой. Энд ${dn} > 0$.", f"Dividing the polynomial $f(x) = {poly(cs)}$ by ${d}$ leaves the remainder ${r}$. Now divide the number $f(n)$ by the number ${dn}$. Find the smallest natural number $n$ for which this remainder is ${r}$ too. Here ${dn} > 0$.",
             n(a), [(n(a - 1), "divisor-equals", (f"$n = {a-1}$ үед хуваагч нь яг ${r}$ тул үлдэгдэл $0$ болно.", f"For $n = {a-1}$ the divisor is exactly ${r}$, so the remainder is $0$.")), (n(v2), "divisor-missed", fb2), (n(lo), "too-small", (f"$n = {lo}$ үед хуваагч ${lo-c}$. Үлдэгдэл хуваагчаас бага байх ёстой.", f"For $n = {lo}$ the divisor is ${lo-c}$. A remainder must be less than the divisor."))],
             (f"$f(n) = ({dn}) \\cdot q(n) + {r}$. Тоон үлдэгдэл ${r}$ байхын тулд хуваагч үлдэгдлээс их байна: ${dn} > {r}$. Хамгийн бага нь $n = {a}$.", f"$f(n) = ({dn}) \\cdot q(n) + {r}$. For the numbers the remainder is ${r}$ only when the divisor is greater than it: ${dn} > {r}$. The smallest is $n = {a}$."),
             ("Тоонуудыг хуваахад үлдэгдэл хуваагчаас ямагт бага байдаг.", "When numbers are divided, the remainder is always less than the divisor."), [f"Eq(Mod({fn(a)}, {a-c}), {r})", f"Eq(Mod({fn(a-1)}, {a-1-c}), 0)", val(cs, c, r)])


@E_.kind("multi-step", 3, [(2, 5, 7), (-1, 3, -2), (3, -4, 6)])
def _(c, r1, r2):
    L = [r2, r1 - r2 * c]
    d = f"x {sg(-c)}"
    return P(f"$f(x)$ олон гишүүнтийг ${d}$-{en_(c, 'dat')} хуваахад ногдвор $q(x)$, үлдэгдэл ${r1}$ гарав. $q(x)$-ийг дахин ${d}$-{en_(c, 'dat')} хуваахад үлдэгдэл ${r2}$ гарав. $f(x)$-ийг $({d})^2$-д хуваахад гарах үлдэгдлийг $ax + b$ хэлбэрээр бичээрэй.", f"Dividing the polynomial $f(x)$ by ${d}$ gives the quotient $q(x)$ and the remainder ${r1}$. Dividing $q(x)$ by ${d}$ again leaves the remainder ${r2}$. Find the remainder when $f(x)$ is divided by $({d})^2$. Write it in the form $ax + b$.",
             f"${poly(L)}$", [(f"${poly([r1, r2 - r1 * c])}$", "swapped", ("Хоёр үлдэгдлийн үүргийг сольжээ. Хоёр дахь үлдэгдэл нь хуваагчаар үржигдэнэ.", "The two remainders are swapped. It is the second one that is multiplied by the divisor.")), (f"${poly([r2, r1])}$", "not-expanded", ("Хоёр дахь үлдэгдэл $x$-ээр биш, бүтэн хуваагчаар үржигдэнэ.", "The second remainder is multiplied by the whole divisor, not only by $x$.")), (n(r1 + r2), "added", ("Үлдэгдлүүдийг шууд нэмж болохгүй. Адилтгалыг бичээд орлуулаарай.", "The remainders cannot just be added. Write the identities and substitute."))],
             (f"$f(x) = ({d})q(x) {sg(r1)}$ ба $q(x) = ({d})p(x) {sg(r2)}$. Орлуулбал $f(x) = ({d})^2p(x) {'-' if r2 < 0 else '+'} {abs(r2)}({d}) {sg(r1)}$. Үлдэгдэл ${poly(L)}$.", f"$f(x) = ({d})q(x) {sg(r1)}$ and $q(x) = ({d})p(x) {sg(r2)}$. Substituting, $f(x) = ({d})^2p(x) {'-' if r2 < 0 else '+'} {abs(r2)}({d}) {sg(r1)}$. The remainder is ${poly(L)}$."),
             ("Хуваалт бүрийг адилтгал болгон бичээд, $q(x)$-ийг эхнийхэд нь орлуулаарай.", "Write each division as an identity and put $q(x)$ into the first one."), [f"Eq(rem(expand((x-({c}))*((x-({c}))*(x**2+1)+({r2}))+({r1})), (x-({c}))**2, x) - ({X(L)}), 0)"])


# ---------------------------------------------------------------- F
F_ = Part("F", 3, ("Шийдийн тоо ба параметр", "The number of solutions and a parameter"),
          ("Тэгшитгэлийн шийд бол хоёр графикийн ерөнхий цэгийн $x$.", "A solution of an equation is the $x$ of a common point of two graphs."),
          ("Графикаас шийдийн тоог уншиж, параметр өөрчлөгдөхөд тэр тоо хэрхэн өөрчлөгдөхийг олох.", "Read the number of solutions from a graph and find how it changes with a parameter."),
          ("$f(x) = k$ тэгшитгэлийн шийдийн тоо нь $y = f(x)$ график ба $y = k$ шулууны ерөнхий цэгийн тоо. Шулуун эргэлтийн цэгээр өнгөрөхөд энэ тоо өөрчлөгдөнө.", "The number of solutions of $f(x) = k$ is the number of common points of the graph $y = f(x)$ and the line $y = k$. It changes when the line passes a turning point."))


@F_.kind("direct", 1, [
    ([1, 0, 0, 1, -3], "x^4", "3 - x", 2, [(4, "deg"), (1, "half"), (0, "none")]),
    ([1, 0, 2, -5], "x^3", "5 - 2x", 1, [(3, "deg"), (2, "extra"), (0, "none")]),
    ([1, 0, 0, 0, 0, -1, 2], "x^6", "x - 2", 0, [(6, "deg"), (2, "above"), (1, "above")])])
def _(cs, p, l, c, wr):
    assert count(cs) == c
    e = poly(cs)
    fb = {"deg": ("Зэрэг нь шийдийн хамгийн их байж болох тоог л хэлнэ.", "The degree only tells the largest possible number of solutions."),
          "half": ("Шулуун муруйг хоёр талд нь огтолно. Сөрөг $x$-ийг ч шалгаарай.", "The line crosses the curve on both sides. Check negative $x$ too."),
          "none": ("Хоёр графикийг зураарай. Тэд заавал огтлолцоно.", "Sketch the two graphs. They must cross."),
          "extra": ("Нэг график өсөж, нөгөө нь буурч байгаа тул дахин огтлолцохгүй.", "One graph rises and the other falls, so they cannot meet again."),
          "above": ("Шулуун муруйд хүрэхгүй. $0 < x < 2$ үед $y = x - 2$ сөрөг, харин $x^6$ эерэг.", "The line does not reach the curve. For $0 < x < 2$ the line $y = x - 2$ is negative, but $x^6$ is positive.")}
    body = {2: ("Шулуун $y$ тэнхлэгийг $3$ дээр, өөрөөр хэлбэл муруйн дотор талд огтолно. Тиймээс хоёр талд нэг нэг удаа, нийт $2$ удаа огтлолцоно.", "The line meets the $y$-axis at $3$, inside the curve. So it crosses the curve once on each side, $2$ times in all."),
            1: ("$y = x^3$ үргэлж өсөж, $y = 5 - 2x$ үргэлж буурна. Тэд яг $1$ удаа огтлолцоно.", "$y = x^3$ always rises and $y = 5 - 2x$ always falls. They cross exactly once."),
            0: ("$x \\ge 2$ үед $x^6$ нь $x - 2$-оос хамаагүй их, $x < 2$ үед $x - 2$ сөрөг. Ерөнхий цэг алга, шийдийн тоо $0$.", "For $x \\ge 2$, $x^6$ is far greater than $x - 2$, and for $x < 2$ the number $x - 2$ is negative. There is no common point, so the number of solutions is $0$.")}[c]
    return P(f"${e} = 0$ тэгшитгэл хэдэн бодит шийдтэй вэ? Шийдийг олох шаардлагагүй.", f"How many real solutions does the equation ${e} = 0$ have? You need not find them.",
             n(c), [(n(v), "count-" + k, fb[k]) for v, k in wr],
             (f"Тэгшитгэлийг ${p} = {l}$ гэж бичнэ. {body[0]}", f"Write the equation as ${p} = {l}$. {body[1]}"),
             ("Тэгшитгэлийг зэрэгт функц ба шугаман функцийн тэнцэтгэл болгоод, хоёр графикийг ноороглоорой.", "Write the equation as a power function equal to a linear function and sketch both graphs."), [f"Eq(len(Poly({X(cs)}, x).real_roots(multiple=False)), {c})"])


@F_.kind("recall", 2, [
    (5, "2x^5 - x^4 + \\ldots", "2x^5 + 3x^4 + \\ldots", 4, "-4x^4", [(5, "top"), (3, "next"), (10, "added")]),
    (4, "x^4 + 5x^3 - 2x^2 + \\ldots", "x^4 + 5x^3 + x^2 + \\ldots", 2, "-3x^2", [(4, "top"), (3, "top3"), (8, "added")]),
    (3, "x^3 + 2x^2 + \\ldots", "-x^3 + 2x^2 + \\ldots", 3, "2x^3", [(2, "sign3"), (6, "added"), (1, "least")])])
def _(d, f, g, c, lead, wr):
    fb = {"top": ("Тэргүүлэх гишүүнүүд ялгаварт хасагдана.", "The leading terms cancel in the difference."), "added": ("Зэргүүдийг нэмжээ. Ерөнхий цэгийг $f(x) - g(x) = 0$ тэгшитгэлээс олно.", "The degrees were added. The common points come from $f(x) - g(x) = 0$."),
          "next": ("$x^4$-тэй гишүүнүүд өөр коэффициенттэй тул хасагдахгүй.", "The terms with $x^4$ have different coefficients, so they do not cancel."), "top3": ("$x^3$-тай гишүүнүүд ч ижил тул бас хасагдана.", "The terms with $x^3$ are equal too, so they also cancel."),
          "sign3": ("$x^3$-ийн коэффициентүүд $1$ ба $-1$. Тэд ялгаварт хасагдахгүй.", "The coefficients of $x^3$ are $1$ and $-1$. They do not cancel in the difference."), "least": ("Энэ нь заавал байх цэгийн тоо. Хамгийн их тоог асуусан.", "That many are certain. The question asks for the largest number.")}
    k = {5: "x^4", 4: "x^2", 3: "x^2"}[d]
    # the largest number is really reached: a difference with c simple zeros
    A_ = {5: ([2, -1], [2, 3]), 4: ([1, 5, -2], [1, 5, 1]), 3: ([1, 2], [-1, 2])}[d]
    df = [a - b for a, b in zip(*A_)]
    i = next(j for j, v in enumerate(df) if v)
    assert d - i == c
    return P(f"$f(x) = {f}$, $g(x) = {g}$. Олон цэгийн оронд ${k}$-{'ээс' if d == 5 else 'аас'} бага зэргийн гишүүд байгаа, тэдгээр нь ямар ч байж болно. Хоёр график хамгийн ихдээ хэдэн ерөнхий цэгтэй байж болох вэ?", f"$f(x) = {f}$ and $g(x) = {g}$. The dots stand for terms of lower degree than ${k}$, and these can be anything. What is the largest number of common points the two graphs can have?",
             n(c), [(n(v), "common-" + q, fb[q]) for v, q in wr],
             (f"Ерөнхий цэгүүд нь $f(x) - g(x) = 0$ тэгшитгэлийн шийд. Ялгаврын тэргүүлэх гишүүн ${lead}$ тул зэрэг нь ${c}$, шийд нь {W(c, 'abl')} олон байж болохгүй. Доод зэргийн гишүүд ямар ч байж болох тул энэ тоонд хүрнэ.", f"The common points are the solutions of $f(x) - g(x) = 0$. The leading term of the difference is ${lead}$, so its degree is ${c}$ and it has at most ${c}$ zeros. The lower terms can be anything, so this number is reached."),
             ("Хоёр функцийн ялгаврын зэргийг олоорой.", "Find the degree of the difference of the two functions."), [f"Eq(degree(({'+'.join(f'({v})*x**{d-j}' for j, v in enumerate(A_[0]))})-({'+'.join(f'({v})*x**{d-j}' for j, v in enumerate(A_[1]))}), x), {c})"])


@F_.kind("figure", 2, [
    ([-4, -1, 3], [Q(1, 2), -1, -Q(1, 2)], (1, -1), [(4, "vertex"), (6, "twice"), (2, "missed")]),
    ([-1, 2, 5], [-1, 0, 4], (0, 4), [(6, "twice"), (3, "once"), (2, "missed")]),
    ([-3, 0, 1], [1, 4, 5], (-2, 1), [(2, "vertex"), (6, "twice"), (3, "once")])])
def _(z, g, vx, wr):
    cs = cf(z)
    ks = [count(g, r) for r in z]
    c = sum(ks)
    lattice(g, *[vx[0] + d for d in (-1, 0, 1)] if g[0] != Q(1, 2) else [vx[0] + d for d in (-2, 0, 2)])
    assert ev(g, vx[0]) == vx[1] and -g[1] / (2 * Q(g[0])) == vx[0]
    fb = {"vertex": (f"$y = {vx[1]}$ шулуун параболыг оройд нь шүргэнэ. Тэнд нэг л цэг бий.", f"The line $y = {vx[1]}$ touches the parabola at its vertex. That is only one point."),
          "twice": ("Утга бүр хоёр удаа гарна гэж үзжээ. Параболын оройг хараарай.", "Every value was counted twice. Look at the vertex of the parabola."),
          "once": ("Энэ нь $f(x)$-ийн язгуурын тоо. Парабол нэг утгыг хэд хэдэн удаа авч болно.", "That is the number of zeros of $f(x)$. The parabola can take one value more than once."),
          "missed": ("$f(x)$-ийн язгуур бүрт хэвтээ шулуун татаж, огтлолцлыг бүгдийг нь тоолоорой.", "Draw a horizontal line for each zero of $f(x)$ and count all the common points.")}
    li_m = ", ".join(f"$g(x) = {r}$ нь ${k}$" for r, k in zip(z, ks))
    li_e = ", ".join(f"$g(x) = {r}$ has ${k}$" for r, k in zip(z, ks))
    return P(f"$f(x) = {fs(z)}$. Зурагт $y = g(x)$ параболыг өгөв. $f(g(x)) = 0$ тэгшитгэл хэдэн өөр бодит шийдтэй вэ?", f"$f(x) = {fs(z)}$. The figure shows the parabola $y = g(x)$. How many different real solutions does the equation $f(g(x)) = 0$ have?",
             n(c), [(n(v), "composition-" + k, fb[k]) for v, k in wr],
             (f"$g(x)$ нь $f(x)$-ийн язгууртай тэнцүү байх ёстой. Графикаас {li_m} шийдтэй. Нийт ${' + '.join(map(str, ks))} = {c}$.", f"$g(x)$ must be equal to a zero of $f(x)$. From the graph, {li_e} {'solution' if ks[-1] == 1 else 'solutions'}. In all ${' + '.join(map(str, ks))} = {c}$."),
             ("Эхлээд $g(x)$ ямар утга авах ёстойг олоорой.", "First find what values $g(x)$ must take."), [f"Eq(len(Poly(expand(({FX(z)}).subs(x, {X(g)})), x).real_roots(multiple=False)), {c})"], fig=gr(g))


@F_.kind("figure", 2, [
    ([1, 0, -3, 0], (-1, 2), (1, -2), ("хоёр нь эерэг", "two are positive"), -2, 0),
    ([1, 0, -3, -1], (-1, 1), (1, -3), ("хоёр нь сөрөг", "two are negative"), -1, 1),
    ([-Q(1, 4), 0, 3, 1], (2, 5), (-2, -3), ("хоёр нь эерэг", "two are positive"), 1, 5)])
def _(cs, hi, lo, w, a, b):
    y0 = int(cs[-1])
    turning(cs, hi, lo)
    sgn = 1 if "positive" in w[1] else -1
    for k in [Q(i, 4) for i in range(-28, 29)]:
        r = [z.real for z in np.roots([*map(float, cs[:-1]), float(cs[-1] - k)]) if abs(z.imag) < 1e-6]
        good = count(cs, k) == 3 and sum(v * sgn > 1e-6 for v in r) == 2 and not any(abs(v) < 1e-6 for v in r)
        assert good == (a < k < b), (k, r)
    I = lambda a, b, s="<": f"${a} {s} k {s} {b}$"
    oth = (y0, hi[1]) if (a, b) == (lo[1], y0) else (lo[1], y0)
    return P(f"Зурагт $y = f(x)$ куб олон гишүүнтийн графикийг эргэлтийн цэгүүдтэй нь өгөв. $f(x) = k$ тэгшитгэл гурван өөр шийдтэй бөгөөд тэдгээрийн яг {w[0]} байх бүх $k$-г давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graph of a cubic polynomial $y = f(x)$ with its turning points. Find all $k$ for which the equation $f(x) = k$ has three different solutions and exactly {w[1]}. Write a double inequality.",
             I(a, b), [(I(lo[1], hi[1]), "signs-ignored", ("Энд гурван шийд бий, гэхдээ тэмдгийг нь шалгаагүй байна.", "Here there are three solutions, but their signs were not checked.")), (I(*oth), "other-half", ("Энд нөгөө тэмдэгтэй шийд нь хоёр байна.", "Here two of the solutions have the other sign.")), (I(a, b, "\\le"), "strict", (f"$k = {y0}$ үед нэг шийд нь $0$ болж, эргэлтийн цэгийн өндөрт хоёр л шийд гарна.", f"With $k = {y0}$ one solution is $0$, and at the height of a turning point there are only two solutions."))],
             (f"Гурван шийд: ${lo[1]} < k < {hi[1]}$. График $y$ тэнхлэгийг $y = {y0}$ дээр огтолдог тул $k = {y0}$ дээр нэг шийд тэгээр дамжиж тэмдгээ солино. Зургаас шалгавал {I(a, b)}.", f"There are three solutions for ${lo[1]} < k < {hi[1]}$. The graph meets the $y$-axis at $y = {y0}$, so at $k = {y0}$ one solution passes through zero and changes its sign. The figure gives {I(a, b)}."),
             ("Хэвтээ шулууныг дээш доош зөөж, огтлолцлын цэгүүд $y$ тэнхлэгийн аль талд байгааг хараарай.", "Move a horizontal line up and down and watch on which side of the $y$-axis the common points are."), [val(cs, *hi), val(cs, *lo), val(cs, 0, y0), f"Eq(len(Poly({X(cs)}-{S(Q(a + b, 2))}, x).real_roots(multiple=False)), 3)"], fig=gr(cs, pts=[hi, lo]))


@F_.kind("multi-step", 2, [([1, 0, -4, 0], ">", -4), ([-1, 0, 2, 0], "<", 2), ([1, 0, 3, 0], ">", 3)])
def _(cs, s, b):
    for k in range(-9, 10):
        assert (count([cs[0], 0, cs[2] - k, 0]) == 3) == (k > b if s == ">" else k < b)
    K = lambda s, v: f"$k {s} {v}$"
    fl = "<" if s == ">" else ">"
    e = poly(cs)
    sq = f"x^2 = k {sg(-b)}" if cs[0] > 0 else f"x^2 = {b} - k"
    return P(f"Зурагт $y = {e}$ функцийн графикийг өгөв. $y = kx$ шулуун энэ графиктай гурван ерөнхий цэгтэй байх бүх $k$-г тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graph of $y = {e}$. Write as an inequality all $k$ for which the line $y = kx$ has three common points with the graph.",
             K(s, b), [(K(fl, b), "flip", ("Тэнцэтгэл бишийн тэмдэг эсрэг байна. Нэг $k$ авч шалгаарай.", "The inequality points the wrong way. Test one $k$.")), (K("\\ge" if s == ">" else "\\le", b), "strict", (f"$k = {b}$ үед ганц ерөнхий цэг, координатын эх л үлдэнэ.", f"With $k = {b}$ only one common point is left, the origin.")), (K(s, -b), "sign", (f"Тэмдгийг алджээ. $k = {b}$ дээр шийдийн тоо өөрчлөгдөнө.", f"A sign was lost. The number of solutions changes at $k = {b}$."))],
             (f"${e} = kx$. Нэг шийд нь $x = 0$, бусад нь ${sq}$. Хоёр шийд нэмж гарахын тулд баруун тал эерэг байна: {K(s, b)}.", f"${e} = kx$. One solution is $x = 0$, the others come from ${sq}$. For two more solutions the right side must be positive: {K(s, b)}."),
             ("$x = 0$ үргэлж ерөнхий цэг. Үлдсэн хоёр цэгийг $x$-ээр хуваасны дараа олоорой.", "$x = 0$ is always a common point. Find the other two after taking out the factor $x$."), [f"Eq(len(Poly({X(cs)}-({b + (1 if s == '>' else -1)})*x, x).real_roots(multiple=False)), 3)", f"Eq(len(Poly({X(cs)}-({b})*x, x).real_roots(multiple=False)), 1)"], fig=gr(cs))


@F_.kind("compare", 3, [
    (4, [("k < -5", 0), ("k = -5", 2), ("-5 < k < 2", 4), ("k = 2", 3), ("k > 2", 2)], "f(x) \\cdot (f(x) - 2) = 0", (0, 2), "x*(x-2)", (4, 3), [7, 0, -14, 0, 2], [(2, "values"), (8, "deg"), (6, "end")]),
    (4, [("k < 1", 2), ("k = 1", 3), ("1 < k < 6", 4), ("k = 6", 2), ("k > 6", 0)], "(f(x))^2 - 7f(x) + 6 = 0", (1, 6), "x**2-7*x+6", (3, 2), [-5, 0, 10, 0, 1], [(2, "values"), (8, "deg"), (4, "all4")]),
    (3, [("k < -3", 1), ("k = -3", 2), ("-3 < k < 4", 3), ("k = 4", 2), ("k > 4", 1)], "(f(x))^2 = 16", (-4, 4), "x**2-16", (1, 2), [Q(7, 4), 0, -Q(21, 4), Q(1, 2)], [(2, "root"), (6, "deg"), (4, "same")])])
def _(d, tb, eq, r, py, ks, g, wr):
    c = sum(ks)
    fb = {"values": ("Энэ нь $f(x)$-ийн авах утгын тоо. Утга бүрт хэдэн $x$ харгалзахыг хүснэгтээс нэмнэ.", "That is how many values $f(x)$ can take. The table tells how many $x$ belong to each of them."),
          "deg": ("Зэрэг нь хамгийн их байж болох тоог л өгнө. Хүснэгтийг ашиглаарай.", "The degree gives only the largest possible number. Use the table."),
          "end": ("$k = 2$ үеийн тоог буруу уншжээ.", "The number for $k = 2$ was read wrongly."), "all4": (f"Энэ нь $1 < k < 6$ үеийн тоо.", "That is the number for $1 < k < 6$."),
          "root": ("Зөвхөн $f(x) = 4$-ийг авчээ. $f(x) = -4$ бас боломжтой.", "Only $f(x) = 4$ was used. $f(x) = -4$ is possible too."), "same": ("$k = -4$ ба $k = 4$ үед тоо нь адил биш.", "The numbers for $k = -4$ and $k = 4$ are not the same.")}
    # g is one real polynomial with exactly this table
    for a, k in tb:
        w = a.split()
        v = Q(int(w[0]) + int(w[4]), 2) if len(w) == 5 else int(w[2]) + (-1 if w[1] == "<" else 1 if w[1] == ">" else 0)
        assert count(g, v) == k, (a, v, count(g, v), k)
    assert sum(count(g, v) for v in r) == c
    T = table(["$k$", *(f"${a}$" for a, _ in tb)], [["Шийд", *(n(k) for _, k in tb)]]), table(["$k$", *(f"${a}$" for a, _ in tb)], [["Solutions", *(n(k) for _, k in tb)]])
    return P(f"$f(x)$ бол {'дөрөвдүгээр' if d == 4 else 'гуравдугаар'} зэргийн олон гишүүнт. Хүснэгтэд $f(x) = k$ тэгшитгэл хэдэн өөр бодит шийдтэйг харуулав. ${eq}$ тэгшитгэл хэдэн өөр бодит шийдтэй вэ?{T[0]}", f"$f(x)$ is a polynomial of degree {'four' if d == 4 else 'three'}. The table shows how many different real solutions the equation $f(x) = k$ has. How many different real solutions does the equation ${eq}$ have?{T[1]}",
             n(c), [(n(v), "table-" + q, fb[q]) for v, q in wr],
             (f"Тэгшитгэл биелэхийн тулд $f(x) = {r[0]}$ эсвэл $f(x) = {r[1]}$. Хүснэгтээс эхнийх нь ${ks[0]}$, хоёр дахь нь ${ks[1]}$ шийдтэй. Нийт ${ks[0]} + {ks[1]} = {c}$.", f"The equation holds when $f(x) = {r[0]}$ or $f(x) = {r[1]}$. By the table the first has ${ks[0]}$ and the second ${ks[1]}$ {'solution' if ks[1] == 1 else 'solutions'}. In all ${ks[0]} + {ks[1]} = {c}$."),
             ("$f(x)$-ийг нэг үсгээр тэмдэглэж, эхлээд түүний утгыг олоорой.", "Call $f(x)$ by one letter and find its values first."), [f"Eq(({py}).subs(x, {v}), 0)" for v in r] + [f"Eq({'+'.join(f'len(Poly({X(g)}-({v}), x).real_roots(multiple=False))' for v in r)}, {c})"])


@F_.kind("figure", 3, [(Q(1), -2, 1, 3), (Q(1, 4), -4, 2, 3), (Q(1, 2), 8, -2, 6)])
def _(a, b, r, k):
    cs = [a, 0, 0, 0]
    assert 3 * a * r * r == k and 2 * a * r ** 3 == -b
    for j in range(-40, 41):
        assert (count([a, 0, -Q(j, 4), -b]) == 2) == (Q(j, 4) == k)
    K = lambda v: f"$k = {rat(v)}$"
    z = sorted([(r, 2), (-2 * r, 1)])
    c = "" if a == 1 else rat(a)
    ln = f"y = kx {sg(b)}"
    return P(f"Зурагт $y = {c}x^3$ муруй ба $(0,\\ {b})$ цэгийг өгөв. ${ln}$ шулуун энэ цэгийг тойрон эргэнэ. Шулуун муруйтай яг хоёр ерөнхий цэгтэй байх $k$-г олоорой.", f"The figure shows the curve $y = {c}x^3$ and the point $(0,\\ {b})$. The line ${ln}$ turns about this point. Find the $k$ for which the line and the curve have exactly two common points.",
             K(k), [(K(-k), "sign", (f"Ийм налалттай шулуун муруйг нэг л удаа огтолно.", "A line with this slope meets the curve only once.")), (K(r), "touch-x", (f"Энэ нь шүргэх цэгийн $x$. Налалтыг асуусан.", "That is the $x$ of the touching point. The question asks for the slope.")), (K(0), "horizontal", ("Хэвтээ шулуун энэ муруйг нэг л удаа огтолно.", "A horizontal line meets this curve only once."))],
             (f"Яг хоёр ерөнхий цэг бол нэг цэгт нь шүргэнэ гэсэн үг: ${c}x^3 - kx {sg(-b)} = {c}(x - r)^2(x - s)$. $x^2$-тай гишүүн байхгүй тул $s = -2r$. Сул гишүүнээс ${rat(2 * a)}r^3 = {-b}$, $r = {r}$. Тэгвэл $k = {rat(3 * a)}r^2 = {k}$." if a != Q(1, 2) else f"Яг хоёр ерөнхий цэг бол нэг цэгт нь шүргэнэ гэсэн үг: ${c}x^3 - kx {sg(-b)} = {c}(x - r)^2(x - s)$. $x^2$-тай гишүүн байхгүй тул $s = -2r$. Сул гишүүнээс $r^3 = {-b}$, $r = {r}$. Тэгвэл $k = {rat(3 * a)}r^2 = {k}$.",
              f"Exactly two common points means that the line touches the curve at one of them: ${c}x^3 - kx {sg(-b)} = {c}(x - r)^2(x - s)$. There is no term with $x^2$, so $s = -2r$. The constant term gives ${'' if a == Q(1, 2) else rat(2 * a)}r^3 = {-b}$, so $r = {r}$. Then $k = {rat(3 * a)}r^2 = {k}$."),
             ("Шүргэх цэг нь давхар язгуур болно. Гурван язгуурын нийлбэр $x^2$-ийн коэффициентоос тодорхойлогдоно.", "The touching point is a double zero. The coefficient of $x^2$ gives the sum of the three zeros."), [same(f"{X(cs)}-({k})*x-({b})", FX(z, a))], fig=gr(cs, x=(-4, 4), y=(-8, 8) if b < 8 else (-6, 10), pts=[(0, b)], yStep=2))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Олон гишүүнт загвар", "Polynomial models"),
         ("Язгуур, тэмдэг, тодорхойлогдох муж бодит утгатай.", "The zeros, the sign and the domain have a real meaning."),
         ("Бодит байдлыг олон гишүүнтээр дүрсэлж, графикийн шинжийг тайлбарлах.", "Describe a situation with a polynomial and explain what the features of its graph mean."),
         ("Хариугаа олсны дараа бодлогын нөхцөлд буцааж тавьж шалгана. Загвар зөвхөн тодорхой мужид утгатай.", "After finding an answer, put it back into the story. A model makes sense only on a certain domain."))


@G.kind("reverse", 1, [([4, 6, 8], 10, Q(1, 4)), ([4, 6, 10], 8, Q(1, 2)), ([3, 5, 6], 4, Q(1))])
def _(ls, t, k):
    f = lambda v: k * v ** 3
    m = [f(v) for v in ls]
    near = max((v for v in ls if v < t))
    up = min((v for v in ls if v > t), default=None)
    U = lambda v: (f"${rat(v)}$ г", f"${rat(v)}$ g")
    lin_ = f(near) + (f(near) - f(ls[ls.index(near) - 1])) * Q(t - near, near - ls[ls.index(near) - 1]) if up is None else f(near) + (f(up) - f(near)) * Q(t - near, up - near)
    n1, n2 = f(near) * Q(t, near), f(near) * Q(t, near) ** 2
    T = table(["$l$ (см)", *(n(v) for v in ls)], [["$m$ (г)", *(n(v) for v in m)]]), table(["$l$ (cm)", *(n(v) for v in ls)], [["$m$ (g)", *(n(v) for v in m)]])
    a, b = ls[0], ls[1]
    return P(f"Шавраар хэлбэр нь ижил, хэмжээ нь өөр морины дүрсүүд хийжээ. Дүрсийн урт $l$ см, масс $m$ грамм бол $m = k l^n$ байна, $n$ нь натурал тоо. Урт нь ${t}$ см дүрсний массыг олоорой.{T[0]}", f"Clay horses of the same shape but different sizes were made. If a horse is $l$ cm long and has a mass of $m$ grams, then $m = k l^n$, where $n$ is a natural number. Find the mass of a horse ${t}$ cm long.{T[1]}",
             U(f(t)), [(U(lin_), "linear", ("Массыг жигд өсдөг гэж үзжээ. Хүснэгтийн ялгаврууд тэнцүү биш.", "The mass was taken to grow evenly. The differences in the table are not equal.")), (U(n1), "power-one", ("Массыг урттай шууд пропорциональ гэж үзжээ. $n$-ийг хоёр баганаар шалгаарай.", "The mass was taken as proportional to the length. Check $n$ with two columns.")), (U(n2), "power-two", ("$n = 2$ гэж авчээ. Хоёр баганаар шалгаарай.", "That uses $n = 2$. Check it with two columns."))],
             (f"$\\frac{{{rat(f(b))}}}{{{rat(f(a))}}} = {rat(f(b) / f(a))} = \\left({rat(Q(b, a))}\\right)^3$ тул $n = 3$. $k = \\frac{{{rat(f(a))}}}{{{a}^3}} = {rat(k)}$. $m = {'' if k == 1 else rat(k) + ' \\cdot '}{t}^3 = {rat(f(t))}$ г.", f"$\\frac{{{rat(f(b))}}}{{{rat(f(a))}}} = {rat(f(b) / f(a))} = \\left({rat(Q(b, a))}\\right)^3$, so $n = 3$. $k = \\frac{{{rat(f(a))}}}{{{a}^3}} = {rat(k)}$. $m = {'' if k == 1 else rat(k) + ' \\cdot '}{t}^3 = {rat(f(t))}$ g."),
             ("Урт хэд дахин өсөхөд масс хэд дахин өсөж байгааг жишээрэй.", "Compare how many times the length grows with how many times the mass grows."), [*[f"Eq({S(k)}*{v}**3, {S(q)})" for v, q in zip(ls, m)], f"Eq({S(k)}*{t}**3, {S(f(t))})"])


@G.kind("figure", 1, [
    ([(2, 2), 6], Q(1, 5), 1, [(2, "touch"), (0, "none"), (3, "mult")]), ([1, 3, 6], Q(1, 4), 3, [(2, "turn"), (1, "end"), (4, "extra")]), ([0, 2, 5], Q(1, 4), 2, [(3, "start"), (1, "end"), (0, "none")])])
def _(z, a, c, wr):
    cs = cf(z, a)
    cr = [r for r, m in zz(z) if m % 2 and r > 0]
    tc = [r for r, m in zz(z) if m % 2 == 0]
    assert len(cr) == c
    fb = {"touch": ("$t = 2$ үед Болд гүйцсэн ч түрүүлээгүй, график тэнхлэгийг зөвхөн шүргэсэн.", "At $t = 2$ Bold drew level but did not go ahead. The graph only touches the axis."),
          "mult": ("Шүргэх цэгийг хоёр удаа тоолжээ. Тэнд хэн ч гүйцэж түрүүлээгүй.", "The touching point was counted twice. Nobody passed anybody there."), "none": ("График тэнхлэгийг огтолж байна. Тэнд түрүүлж яваа хүн солигдоно.", "The graph crosses the axis. There the leader changes."),
          "turn": ("Энэ нь эргэлтийн цэгийн тоо. Тэнд зай өөрчлөгдөх чиглэлээ солих ч хэн нь ч нөгөөгөө түрүүлэхгүй.", "That is the number of turning points. There the gap starts to change the other way, but nobody overtakes."), "end": ("График тэнхлэгийг нэгээс олон удаа огтолж байна.", "The graph crosses the axis more than once."),
          "extra": ("Огтлолцлын цэгийг дахин тоолоорой.", "Count the crossing points again."), "start": ("$t = 0$ үед тэд зэрэг гарсан. Энэ нь гүйцэж түрүүлэх биш.", "At $t = 0$ they started together. That is not passing.")}
    J = lambda q: ",\\ ".join(f"t = {v}" for v in q)
    tail = ("", "")
    if tc:
        tail = (f" ${J(tc)}$ үед тэмдэг солигдоогүй, зөвхөн гүйцсэн.", f" At ${J(tc)}$ the sign does not change, he only drew level.")
    elif 0 in [r for r, _ in zz(z)]:
        tail = (" $t = 0$ бол гараа.", " $t = 0$ is the start.")
    return P("Болд, Тэмүүлэн хоёр нэг замаар дугуй унаж байна. $t$ минутын дараа Болд Тэмүүлэнгээс $d$ зуун метрээр түрүүлж байсан, $d < 0$ бол хоцорч явсан гэсэн үг. Зурагт $d$-гийн графикийг өгөв. $0 < t < 7$ хугацаанд тэд бие биеэ хэдэн удаа гүйцэж түрүүлсэн бэ?", "Bold and Temuulen are cycling along the same road. After $t$ minutes Bold is $d$ hundred metres ahead of Temuulen, and $d < 0$ means that he is behind. The figure shows the graph of $d$. How many times did one of them overtake the other for $0 < t < 7$?",
             n(c), [(n(v), "overtake-" + k, fb[k]) for v, k in wr],
             (f"Гүйцэж түрүүлэхэд $d$-гийн тэмдэг солигдоно. График тэнхлэгийг ${J(cr)}$ үед огтолсон, нийт ${c}$ удаа.{tail[0]}", f"When one overtakes the other, the sign of $d$ changes. The graph crosses the axis at ${J(cr)}$, which makes ${c}$ in all.{tail[1]}"),
             ("Түрүүлж яваа хүн солигдоход $d$-гийн тэмдэг яах вэ?", "What happens to the sign of $d$ when the leader changes?"), [f"({X(cs)}).subs(x, {S(r - Q(1, 4))})*({X(cs)}).subs(x, {S(r + Q(1, 4))}) {'<' if r in cr else '>'} 0" for r in cr + tc], fig=gr(cs, x=(0, 7), xLabel="t", yLabel="d"))


@G.kind("figure", 2, [(20, 12, 11), (16, 10, 9), (18, 18, 10)])
def _(a, b, t):
    V = lambda x: x * (a - 2 * x) * (b - 2 * x)
    assert V(t) > 0 and t > Q(a, 2) and b <= a
    h = Q(b, 2)
    I = lambda lo, hi, s="<": f"${lo} {s} x {s} {rat(hi)}$"
    c = 3
    p = {"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b), "w": (a / 2, -1.6), "h": (-1.9 - .1 * a, b / 2), "xl": (c + 1.1, b - 1.6)}
    o = [polygon("A", "B", "C", "D")]
    for i, (u, v, sx, sy) in enumerate([(0, 0, 1, 1), (a, 0, -1, 1), (a, b, -1, -1), (0, b, 1, -1)]):
        p |= {f"p{i}": (u + sx * c, v), f"q{i}": (u + sx * c, v + sy * c), f"r{i}": (u, v + sy * c)}
        o += [seg(f"p{i}", f"q{i}", dashed=True), seg(f"q{i}", f"r{i}", dashed=True)]
    fig = tuple(geo_fig(p, [*o, note("w", f"{a} {u}"), note("h", f"{b} {u}"), note("xl", "x")], height=170) for u in ("см", "cm"))
    e = f"x({a} - 2x)({b} - 2x)" if a != b else f"x({a} - 2x)^2"
    A2, B2 = f"${a} - 2x", f"${b} - 2x"
    if a == b:
        need = (f"$x > 0$, {A2} > 0$",) * 2
        neg = (f"ёроолын хоёр тал хоёулаа {A2} = {a - 2 * t}$ болж", f"both sides of the bottom are {A2} = {a - 2 * t}$,")
    else:
        need = (f"$x > 0$, {A2} > 0$, {B2} > 0$", f"$x > 0$, {A2} > 0$ and {B2} > 0$")
        neg = (f"{A2} = {a - 2 * t}$ ба {B2} = {b - 2 * t}$ хоёр", f"both {A2} = {a - 2 * t}$ and {B2} = {b - 2 * t}$ are")
    alt = (I(0, Q(a, 2)), "longer-side", (f"$x = {rat((h + Q(a, 2)) / 2)}$ үед ${b}$ см тал хүрэлцэхгүй.", f"With $x = {rat((h + Q(a, 2)) / 2)}$ the side of ${b}$ cm is not long enough."))
    return P(f"Зурагт өгсөн цаасны дөрвөн булангаас $x$ см талтай квадрат хайчилж аваад, захыг нь нугалж задгай хайрцаг хийнэ. Эзлэхүүн нь $V(x) = {e}$ см³. $V({t}) = {V(t)} > 0$ боловч $x = {t}$ үед хайрцаг хийж болохгүй. Хайрцаг хийж болох бүх $x$-ийг давхар тэнцэтгэл бишээр бичээрэй.", f"Squares with side $x$ cm are cut from the four corners of the sheet in the figure, and the edges are folded up to make an open box. Its volume is $V(x) = {e}$ cm³. $V({t}) = {V(t)} > 0$, but no box can be made with $x = {t}$. Write all $x$ for which a box can be made as a double inequality.",
             I(0, h), [alt, (I(0, b), "one-square", ("Нэг талаас хоёр квадрат хайчилдаг тул $2x$ хасагдана.", "Two squares are cut from each side, so $2x$ is taken away.")), (I(0, h, "\\le"), "strict", (f"$x = 0$ үед өндөргүй, $x = {rat(h)}$ үед ёроолгүй болно.", f"With $x = 0$ there is no height, and with $x = {rat(h)}$ there is no bottom.")), (f"$x > {rat(Q(a, 2))}$", "formula-only", ("Энд томьёо эерэг утга өгөх ч ёроолын талууд сөрөг болно.", "Here the formula is positive, but the sides of the bottom are negative."))],
             (f"Гурван хэмжээс бүгд эерэг байх ёстой: {need[0]}. Бүгд биелэхийн тулд $0 < x < {rat(h)}$. $x = {t}$ үед {neg[0]} сөрөг тул үржвэр нь эерэг гарсан.", f"All three measurements must be positive: {need[1]}. They all hold for $0 < x < {rat(h)}$. With $x = {t}$ {neg[1]} negative, so their product came out positive."),
             ("Хайрцгийн ёроолын хоёр талыг $x$-ээр бичээрэй.", "Write the two sides of the bottom of the box with $x$."), [f"Eq({t}*({a}-2*{t})*({b}-2*{t}), {V(t)})", f"{b}-2*{t} < 0", f"Eq({b}-2*{S(h)}, 0)", f"{a} >= {b}"], fig=fig)


@G.kind("modelling", 2, [([2, 5, 11], 1, 10), ([2, 7, 10], 1, 20), ([1, 3, 10], -1, 16)])
def _(z, s, d):
    a = Q(s, d)
    f = lambda t: fv(z, a, t)
    gaps = [0, *z, 12]
    neg = [(u, v) for u, v in zip(gaps, gaps[1:]) if f(Q(u + v, 2)) < 0]
    c = sum(v - u for u, v in neg)
    assert all(abs(f(Q(i, 4))) <= 14 for i in range(49)) and len(neg) == 2
    e = "".join(f"(t - {r})" for r in z)
    H = lambda v: (f"${v}$ цаг", f"${v}$ hours")
    J = lambda q, w: f" {w} ".join(f"${u} < t < {v}$" for u, v in q)
    L = max(neg, key=lambda p: p[1] - p[0])
    return P(f"Хаврын нэг өдрийн $0$-ээс $12$ цагийн хооронд $t$ цагт агаарын температур $T(t) = {'-' if s < 0 else ''}\\frac{{{e}}}{{{d}}}$ °C байв. Энэ хугацаанд температур нийт хэдэн цагийн турш $0$ °C-аас доош байсан бэ?", f"On a spring day, between $0$ and $12$ o'clock, the air temperature at time $t$ was $T(t) = {'-' if s < 0 else ''}\\frac{{{e}}}{{{d}}}$ °C. For how many hours in all was the temperature below $0$ °C during this time?",
             H(c), [(H(12 - c), "complement", ("Энэ нь температур $0$ °C-аас дээш байсан хугацаа.", "That is how long it was above $0$ °C.")), (H(L[1] - L[0]), "one-interval", ("Хоёр завсар бий. Нэгийг нь орхижээ.", "There are two intervals. One was left out.")), (H(z[-1]), "last-zero", ("Энэ нь сүүлийн удаа $0$ °C болсон цаг. Хугацааны уртыг олно.", "That is the last time when it was $0$ °C. Find how long it was below."))],
             (f"Язгуурууд ${',\\ '.join(map(str, z))}$. Завсар бүрийн тэмдгийг шалгавал {J(neg, 'ба')} үед $T < 0$. Нийт ${' + '.join(str(v - u) for u, v in neg)} = {c}$ цаг.", f"The zeros are ${',\\ '.join(map(str, z))}$. Checking the sign in every interval, $T < 0$ for {J(neg, 'and')}. In all ${' + '.join(str(v - u) for u, v in neg)} = {c}$ hours."),
             ("$0$-ээс $12$ хүртэлх хугацааг завсруудад хувааж, завсар бүрийн тэмдгийг олоорой.", "Cut the time from $0$ to $12$ into intervals and find the sign in each."), [*[f"{S(f(Q(u + v, 2)))} < 0" for u, v in neg], f"Eq({'+'.join(f'({v}-{u})' for u, v in neg)}, {c})"])


@G.kind("modelling", 2, [(6, (2, 5)), (8, (1, 5)), (5, (2, 8))])
def _(r, q):
    b, c = q
    cs = [-1, r - b, r * b - c, r * c]
    f = lambda t: ev(cs, t)
    assert f(r) == 0 and b * b < 4 * c and all(f(t) > 0 for t in range(r)) and count(cs) == 1
    Y = lambda v: (f"${v}$ жил", f"${v}$ years")
    return P(f"Жуулчны бааз нээгдсэнээс хойш $t$ жилийн дараах зочдын тоог $N(t) = {poly(cs, 't')}$ зуун хүн гэж загварчлав. Энэ загвар ёсоор зочдын тоо анх хэдэн жилийн дараа $0$ болох вэ? Түүнээс цааш загварыг ашиглах боломжгүй.", f"The number of guests of a tourist camp $t$ years after it opened is modelled by $N(t) = {poly(cs, 't')}$ hundred people. After how many years does this model first give $0$ guests? From then on the model cannot be used.",
             Y(r), [(Y(r - 1), "still-positive", (f"$N({r-1}) = {f(r-1)} > 0$ тул хараахан $0$ болоогүй.", f"$N({r-1}) = {f(r-1)} > 0$, so it is not yet $0$.")), (Y(r + 1), "already-negative", (f"$N({r+1}) = {f(r+1)} < 0$. Тоо аль хэдийн сөрөг болжээ.", f"$N({r+1}) = {f(r+1)} < 0$. The number is already negative.")), *[(Y(v), "zero-sign", (f"$N({v})$ тэг биш. Олсон тоогоо орлуулж шалгаарай.", f"$N({v})$ is not zero. Put your number back in and check.")) for v in (r + b, c)]],
             (f"${r * c}$-ийн хуваагчдыг шалгавал $N({r}) = 0$. $N(t) = -(t - {r})(t^2 + {'' if b == 1 else b}t + {c})$, квадрат гурван гишүүнт язгуургүй. Иймд ${r}$ жил. Тэргүүлэх гишүүн $-t^3$ тул цаашид утга сөрөг.", f"Testing the divisors of ${r * c}$ gives $N({r}) = 0$. $N(t) = -(t - {r})(t^2 + {'' if b == 1 else b}t + {c})$, and the quadratic has no zeros. So ${r}$ years. The leading term is $-t^3$, so later the values are negative."),
             ("Сул гишүүний натурал хуваагчдыг орлуулж шалгаарай.", "Test the natural divisors of the constant term."), [val(cs, r, 0), same(X(cs), f"-(x-{r})*(x**2+{b}*x+{c})"), f"{b*b-4*c} < 0"])


@G.kind("figure", 3, [(8, 4, 2), (10, 5, 4), (20, 4, 15)])
def _(L, H, t):
    m = Q(3 * L, 2)
    a = Q(H) / (L * L * (m - L))
    cs = [-a, a * m, 0, 0]
    turning(cs, (0, 0), (L, H))
    y = ev(cs, t)
    U = lambda v: (f"${dec(v)}$ м", f"${dec(v)}$ m")
    return P(f"Зурагт налуу замын хажуу талын зургийг өгөв. Зам $(0,\\ 0)$ цэгээс $({L},\\ {H})$ цэг хүртэл $h(x) = ax^2({rat(m)} - x)$ муруйгаар явж, хоёр захдаа хэвтээ замтай гөлгөр нийлнэ. $x$, $h$ хоёр метрээр хэмжигдэнэ. $x = {t}$ үеийн өндрийг аравтын бутархайгаар олоорой.", f"The figure shows a ramp from the side. From $(0,\\ 0)$ to $({L},\\ {H})$ it follows the curve $h(x) = ax^2({rat(m)} - x)$ and joins the level road smoothly at both ends. $x$ and $h$ are in metres. Find the height at $x = {t}$ as a decimal.",
             U(y), [(U(Q(H * t, L)), "straight", ("Замыг шулуун гэж үзжээ. Муруйн томьёог ашиглаарай.", "The ramp was taken as straight. Use the formula of the curve.")), (U(Q(H * t * t, L * L)), "square-only", ("Зөвхөн $x^2$-ийг авч, хаалттай үржигдэхүүнийг орхижээ.", "Only $x^2$ was used and the factor in brackets was left out.")), (U(Q(H * t ** 3, L ** 3)), "cube-only", ("Өндрийг $x^3$-д пропорциональ гэж үзжээ. Томьёог дахин хараарай.", "The height was taken as proportional to $x^3$. Look at the formula again."))],
             (f"$h({L}) = a \\cdot {L*L} \\cdot {rat(m - L)} = {rat(L*L*(m-L))}a = {H}$, $a = {rat(a)}$. $h({t}) = {rat(a)} \\cdot {t*t} \\cdot {rat(m - t)} = {dec(y)}$ м.", f"$h({L}) = a \\cdot {L*L} \\cdot {rat(m - L)} = {rat(L*L*(m-L))}a = {H}$, so $a = {rat(a)}$. $h({t}) = {rat(a)} \\cdot {t*t} \\cdot {rat(m - t)} = {dec(y)}$ m."),
             (f"Эхлээд оройн цэгээр $a$-г олоорой.", "First find $a$ from the top point."), [val(cs, L, H), val(cs, t, y), same(X(cs), f"{S(a)}*x**2*({S(m)}-x)"), same(f"({X(cs)})-({H})", f"-({S(a)})*(x-{L})**2*(x+{S(Q(L, 2))})")],
             fig=plane(x=(0, L), y=(0, H + 1), xStep=max(1, L // 5) if L > 8 else 1, paths=curve(lambda x: float(ev([float(v) for v in cs], x)), (0, L), (0, H + 1)), points=[(0, 0), (L, H)], xLabel="x", yLabel="h"))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Нэг бодлогод хэд хэдэн санаа нийлнэ.", "Several ideas meet in one problem."),
         ("Олон гишүүнтийг илтгэгч функц, геометр, тэгш хэм, хүснэгттэй холбож бодох.", "Join polynomials with exponentials, geometry, symmetry and tables."),
         ("Бодлогыг $f(x) = 0$ хэлбэрт оруулж, нэг язгуурыг олоод үржигдэхүүнд задална. Дараа нь бодлогын нөхцөлөөр шалгана.", "Bring the problem to the form $f(x) = 0$, find one zero and factor. Then check with the conditions of the problem."))


@H.kind("multi-step", 2, [
    ("2^{x^3 - 7x} = \\frac{1}{64}", "2^{-6}", "x^3 - 7x = -6", [-3, 1, 2], "x**3-7*x", "-6"),
    ("\\frac{3^{x^3 - 2x^2}}{3^{5x}} = \\frac{1}{729}", "3^{-6}", "x^3 - 2x^2 - 5x = -6", [-2, 1, 3], "x**3-2*x**2-5*x", "-6"),
    ("2^{x^3 - x^2} = 16^{x - 1}", "2^{4x - 4}", "x^3 - x^2 = 4x - 4", [-2, 1, 2], "x**3-x**2", "4*x-4")])
def _(eq, rhs, pe, z, l, r):
    cs = cf(z)
    return P(f"${eq}$ тэгшитгэлийн бүх бодит шийдийг олоорой.", f"Find all the real solutions of ${eq}$.",
             xs(*z), [(xs(*sorted(-v for v in z)), "zero-sign"), (xs(*z[1:]), "missed", ("Сөрөг шийдийг орхижээ.", "The negative solution is missing.")), (xs(1), "stopped", ("Нэг шийд олоод зогсжээ. Хувааж, квадрат ногдворыг бас бодоорой.", "This stops after one solution. Divide and solve the quadratic quotient too."))],
             (f"Баруун тал ${rhs}$. Суурь тэнцүү тул илтгэгчид тэнцүү: ${pe}$, ${poly(cs)} = 0$. $x = 1$ тохирно, ${fs(sorted(z, key=lambda v: v != 1))} = 0$. {xs(*z)}.", f"The right side is ${rhs}$. The bases are equal, so the exponents are equal: ${pe}$, ${poly(cs)} = 0$. $x = 1$ fits, and ${fs(sorted(z, key=lambda v: v != 1))} = 0$. {xs(*z)}."),
             ("Хоёр талыг ижил суурьтай зэрэг болгоод илтгэгчдийг тэнцүүлээрэй.", "Write both sides as powers of the same base and compare the exponents."), [same(f"({l})-({r})", FX(z)), *[f"Eq(({l}).subs(x, {v}), ({r})*1)" if "x" not in r else f"Eq(({l}).subs(x, {v}), ({r}).subs(x, {v}))" for v in z]])


@H.kind("multi-step", 2, [((3, 4, 5), "S"), ((2, 3, 7), "S"), ((1, 4, 6), "S")])
def _(e, _s):
    cs = cf(e)
    s1, s2, s3 = sum(e), e[0] * e[1] + e[0] * e[2] + e[1] * e[2], e[0] * e[1] * e[2]
    U = lambda v: (f"${v}$ см²", f"${v}$ cm²")
    return P(f"Тэгш өнцөгт параллелепипедийн нэг оройгоос гарсан гурван ирмэгийн урт (см) нь ${poly(cs)} = 0$ тэгшитгэлийн гурван шийд. Гадаргуугийн талбайг олоорой.", f"The lengths of the three edges that meet at one corner of a rectangular box, in cm, are the three solutions of ${poly(cs)} = 0$. Find its surface area.",
             U(2 * s2), [(U(s2), "half", ("Энэ нь гурван өөр талсын талбайн нийлбэр. Талс бүр хоёр байна.", "That is the sum of three different faces. Each face occurs twice.")), (U(s3), "volume", ("Энэ нь эзлэхүүний тоо, гурван ирмэгийн үржвэр.", "That is the number of the volume, the product of the three edges.")), (U(4 * s1), "edges", ("Энэ нь бүх ирмэгийн уртын нийлбэр.", "That is the total length of all the edges."))],
             (f"Ирмэгүүдийг $a$, $b$, $c$ гэвэл $(x - a)(x - b)(x - c) = x^3 - (a + b + c)x^2 + (ab + bc + ca)x - abc$. Иймд $ab + bc + ca = {s2}$, гадаргуу $2 \\cdot {s2} = {2*s2}$ см². (Ирмэгүүд нь ${e[0]},\\ {e[1]},\\ {e[2]}$.)", f"With edges $a$, $b$, $c$ we have $(x - a)(x - b)(x - c) = x^3 - (a + b + c)x^2 + (ab + bc + ca)x - abc$. So $ab + bc + ca = {s2}$ and the surface area is $2 \\cdot {s2} = {2*s2}$ cm². (The edges are ${e[0]},\\ {e[1]},\\ {e[2]}$.)"),
             ("$(x - a)(x - b)(x - c)$ үржвэрийн хаалтыг нээж, $x$-ийн коэффициентийг хараарай.", "Expand $(x - a)(x - b)(x - c)$ and look at the coefficient of $x$."), [*[val(cs, v, 0) for v in e], f"Eq(2*({e[0]}*{e[1]}+{e[0]}*{e[2]}+{e[1]}*{e[2]}), {2*s2})"])


@H.kind("find-the-mistake", 2, [(-4, 2, 1, 1), (-2, -1, -2, -4), (3, 4, -1, 2)])
def _(p, q, at, bad):
    f = lambda t: t ** 3 + p * t + q
    t = [-2, -1, 0, 1, 2]
    v = [f(u) for u in t]
    w = [bad if u == at else y for u, y in zip(t, v)]
    fits = lambda skip: next(((a, b) for a in range(-40, 41) for b in range(-40, 41) if all(u ** 3 + a * u + b == y for u, y in zip(t, w) if u != skip)), None)
    assert [u for u in t if fits(u)] == [at] and fits(at) == (p, q)
    T = lambda h: table(["$x$", *(n(u) for u in t)], [[h, *(n(y) for y in w)]])
    ok = [u for u in (1, 2) if abs(at) != u][0]
    return P(f"$f(x) = x^3 + px + q$ функцийн утгуудыг хүснэгтээр өгсөн боловч яг нэг утга нь буруу. Буруу утгын оронд ямар тоо байх ёстой вэ?{T('$f(x)$')}", f"The table gives values of $f(x) = x^3 + px + q$, but exactly one of them is wrong. What number should stand in its place?{T('$f(x)$')}",
             n(f(at)), [(n(bad), "wrong-kept", ("Энэ бол хүснэгтийн буруу утга өөрөө.", "That is the wrong value itself.")), (n(-f(-at)), "constant-ignored", ("$f(-x) = -f(x)$ гэж үзжээ. Сул гишүүн $q$ байгаа тул энэ биелэхгүй.", "This uses $f(-x) = -f(x)$. That does not hold because of the constant term $q$.")), (n(at ** 3 + q), "term-ignored", ("$px$ гишүүнийг орхижээ.", "The term $px$ was left out.")), (n(f(at) + 1), "arith")],
             (f"$f(x) + f(-x) = 2q$ байх ёстой. $x = {ok}$ үед ${par(f(ok))} + {par(f(-ok))} = {2*q}$, $q = {q}$, $f(0)$-тэй таарна. $x = {abs(at)}$ үед нийлбэр ${w[t.index(abs(at))] + w[t.index(-abs(at))]}$ тул алдаа энд байна. $x = {ok}$-{en_(ok, 'abl')} $p = {p}$. Тэгвэл $f({-at}) = {f(-at)}$ хүснэгттэй таарна, харин $f({at}) = {f(at)}$ байх ёстой.", f"$f(x) + f(-x) = 2q$ must hold. For $x = {ok}$: ${par(f(ok))} + {par(f(-ok))} = {2*q}$, so $q = {q}$, which agrees with $f(0)$. For $x = {abs(at)}$ the sum is ${w[t.index(abs(at))] + w[t.index(-abs(at))]}$, so the mistake is there. From $x = {ok}$ we get $p = {p}$. Then $f({-at}) = {f(-at)}$ agrees with the table, but the other value must be $f({at}) = {f(at)}$."),
             ("$f(x) + f(-x)$ нийлбэрийг тооцоолж, $x = 1$ ба $x = 2$ үед жишээрэй.", "Work out $f(x) + f(-x)$ and compare it for $x = 1$ and $x = 2$."), [f"Eq(({at})**3+({p})*({at})+({q}), {f(at)})", f"Ne({bad}, {f(at)})"])


@H.kind("figure", 3, [([1, -3, 0, 4], (0, 4), (2, 0), -3), ([Q(1, 4), 0, -3, 1], (-2, 5), (2, -3), 8), ([-1, 6, -9, 3], (3, 3), (1, -1), -2)])
def _(cs, hi, lo, t):
    turning(cs, hi, lo)
    c = (Q(hi[0] + lo[0], 2), Q(hi[1] + lo[1], 2))
    u = 2 * c[0] - t
    y, v = ev(cs, t), ev(cs, u)
    assert y + v == 2 * c[1] and abs(t) + abs(u) > 6
    return P(f"Гуравдугаар зэргийн олон гишүүнтийн график нь эргэлтийн цэгүүдээ холбосон хэрчмийн дундаж цэгийн хувьд тэгш хэмтэй. Зурагт ийм $y = f(x)$ функцийн графикийг эргэлтийн цэгүүдтэй нь өгөв. $f({t}) = {rat(y)}$ бол {at_('f', u, 'acc')} олоорой.", f"The graph of a polynomial of degree three is symmetric about the midpoint of the segment that joins its turning points. The figure shows such a graph $y = f(x)$ with its turning points. $f({t}) = {rat(y)}$. Find $f({rat(u)})$.",
             n(v), [(n(-y), "wrong-centre", ("Координатын эхийн хувьд тэгш хэм авчээ. Тэгш хэмийн төвийг зургаас олоорой.", "This uses symmetry about the origin. Find the centre in the figure.")), (n(y), "mirror-line", ("Шулууны хувьд тэгш хэм авчээ. Энд цэгийн хувьд тэгш хэмтэй.", "This uses symmetry about a line. Here the symmetry is about a point.")), (n(c[1] - y), "once", ("Төвийн $y$-ийг хоёр дахин авах ёстой.", "The $y$ of the centre has to be taken twice."))],
             (f"Дундаж цэг нь ${pt(*c)}$. ${t}$ ба ${rat(u)}$ хоёрын дундаж нь ${rat(c[0])}$ тул эдгээр цэг тэгш хэмтэй. $\\frac{{{rat(y)} + f({rat(u)})}}{{2}} = {rat(c[1])}$, $f({rat(u)}) = {rat(v)}$.", f"The midpoint is ${pt(*c)}$. The mean of ${t}$ and ${rat(u)}$ is ${rat(c[0])}$, so these two points are symmetric. $\\frac{{{rat(y)} + f({rat(u)})}}{{2}} = {rat(c[1])}$, so $f({rat(u)}) = {rat(v)}$."),
             (f"Тэгш хэмтэй хоёр цэгийн дундаж нь төв болно. Төвийн координатыг олоорой.", "The centre is the midpoint of two symmetric points. Find its coordinates."), [val(cs, t, y), val(cs, u, v), val(cs, *c)], fig=gr(cs, pts=[hi, lo]))


@H.kind("figure", 3, [(12, 2), (27, 3), (48, 4)])
def _(c, r):
    S_ = 2 * r * (c - r * r)
    assert c == 3 * r * r
    f = lambda t: float(c - t * t)
    e = math.sqrt(c)
    w = 0.72 * e  # a possible rectangle, not the one asked for
    k = 9.0 / c  # heights are scaled so that the drawing has a good shape
    j = 5.0 / e
    p = {"L": (-6, 0), "R": (6, 0), "u": (0, -.6), "t": (0, 10.4), "A": (-w * j, 0), "B": (w * j, 0), "C": (w * j, f(w) * k), "D": (-w * j, f(w) * k), "xn": (6.4, 0), "yn": (0, 10.9), "top": (0.75, 9.5)}
    ids = []
    for i in range(41):
        t = -e * 1.04 + 2.08 * e * i / 40
        p[f"g{i}"] = (t * j, f(t) * k)
        ids.append(f"g{i}")
    fig = geo_fig(p, [polygon("A", "B", "C", "D", fill=True), seg("L", "R"), seg("u", "t"), polygon(*ids, *ids[-2:0:-1], color="accent"), note("xn", "x"), note("yn", "y"), note("top", c)], show=("A", "B", "C", "D"), height=210)
    cs = [1, 0, -c, S_ // 2]
    N = lambda v: n(v)
    return P(f"$y = {c} - x^2$ парабол ба $x$ тэнхлэгийн хооронд $ABCD$ тэгш өнцөгтийг зурагт үзүүлснээр багтаав. $AB$ тал $x$ тэнхлэг дээр байрлана. Тэгш өнцөгтийн талбай ${S_}$ бол $AB$-г олоорой. Зураг масштабгүй.", f"The rectangle $ABCD$ is placed between the parabola $y = {c} - x^2$ and the $x$-axis as in the figure, with $AB$ on the $x$-axis. The area of the rectangle is ${S_}$. Find $AB$. Not to scale.",
             N(2 * r), [(N(r), "half-width", ("Энэ нь $B$ цэгийн $x$. $AB$ нь түүнээс хоёр дахин урт.", "That is the $x$ of the point $B$. $AB$ is twice as long.")), (N(c - r * r), "height", ("Энэ нь тэгш өнцөгтийн өндөр $BC$.", "That is the height $BC$ of the rectangle.")), (N(Q(S_, c)), "top-as-height", ("Параболын оройг тэгш өнцөгтийн өндөр гэж авчээ.", "The top of the parabola was taken as the height of the rectangle."))],
             (f"$B$ цэг $(x,\\ 0)$ бол $AB = 2x$, $BC = {c} - x^2$. $2x({c} - x^2) = {S_}$, эндээс ${poly(cs)} = 0$, $(x - {r})^2(x + {2*r}) = 0$. $x > 0$ тул $x = {r}$, $AB = {2*r}$.", f"Let $B$ be $(x,\\ 0)$. Then $AB = 2x$ and $BC = {c} - x^2$. $2x({c} - x^2) = {S_}$ gives ${poly(cs)} = 0$, $(x - {r})^2(x + {2*r}) = 0$. Since $x > 0$, $x = {r}$ and $AB = {2*r}$."),
             ("$B$ цэгийн $x$-ээр хоёр талыг илэрхийлээрэй.", "Express both sides with the $x$ of the point $B$."), [same(X(cs), f"(x-{r})**2*(x+{2*r})"), f"Eq(2*{r}*({c}-{r}**2), {S_})"], fig=fig)


# ---------------------------------------------------------------- Challenge
CH = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Нэг бүрд нь урьдын санаа шинэ байдлаар ажиллана.", "Each one uses an earlier idea in a new way."),
          ("Давхар язгуур, давхар функц, шүргэгч шулууныг хослуулж бодох.", "Combine double zeros, compositions and touching lines."),
          ("График шулууныг шүргэвэл ялгавар функц тэр цэг дээр давхар язгууртай.", "If a graph touches a line, their difference has a double zero at that point."))


@CH.kind("figure", 4, [
    ([1, -6, 9, 0], (1, 4), (3, 0), [0, 3], [(2, "zeros"), (9, "deg"), (6, "each")]),
    ([1, -3, 0, 4], (0, 4), (2, 0), [-1, 2], [(2, "zeros"), (9, "deg"), (6, "each")]),
    ([-Q(1, 2), Q(3, 2), 0, 0], (2, 2), (0, 0), [0, 3], [(2, "zeros"), (9, "deg"), (6, "each")])])
def _(cs, hi, lo, z, wr):
    turning(cs, hi, lo)
    lattice(cs, *z)
    assert count(cs) == 2 and all(ev(cs, r) == 0 for r in z)
    ks = [count(cs, r) for r in z]
    c = sum(ks)
    fb = {"zeros": ("Энэ нь $f(x) = 0$-ийн шийдийн тоо. $f(x)$ эдгээр тоотой тэнцүү байх $x$-ийг олно.", "That is the number of solutions of $f(x) = 0$. Now find the $x$ for which $f(x)$ equals one of these numbers."),
          "deg": ("Энэ нь $f(f(x))$-ийн зэрэг, хамгийн их байж болох тоо.", "That is the degree of $f(f(x))$, the largest possible number."), "each": ("Хэвтээ шулуун бүр графиктай гурван цэгт нийлэхгүй. Өндөр бүрийг шалгаарай.", "Not every horizontal line meets the graph at three points. Check each height.")}
    return P("Зурагт $y = f(x)$ куб олон гишүүнтийн графикийг эргэлтийн цэгүүдтэй нь өгөв. $f(f(x)) = 0$ тэгшитгэл хэдэн өөр бодит шийдтэй вэ?", "The figure shows the graph of a cubic polynomial $y = f(x)$ with its turning points. How many different real solutions does the equation $f(f(x)) = 0$ have?",
             n(c), [(n(v), "nested-" + k, fb[k]) for v, k in wr],
             (f"$f(x) = 0$-ийн шийд {xs(*z)}. Иймд $f(x) = {z[0]}$ эсвэл $f(x) = {z[1]}$ байна. $y = {z[0]}$ шулуун графиктай ${ks[0]}$, $y = {z[1]}$ шулуун ${ks[1]}$ цэгт нийлнэ. Нийт ${ks[0]} + {ks[1]} = {c}$.", f"The solutions of $f(x) = 0$ are {xs(*z)}. So $f(x) = {z[0]}$ or $f(x) = {z[1]}$. The line $y = {z[0]}$ meets the graph at ${ks[0]}$ and the line $y = {z[1]}$ at ${ks[1]}$ {'point' if ks[1] == 1 else 'points'}. In all ${ks[0]} + {ks[1]} = {c}$."),
             ("Дотор талын $f(x)$-ийг $u$ гэж тэмдэглээд $f(u) = 0$-ийг эхэлж бодоорой.", "Call the inner $f(x)$ by the letter $u$ and solve $f(u) = 0$ first."), [f"Eq(len(Poly(expand(({X(cs)}).subs(x, {X(cs)})), x).real_roots(multiple=False)), {c})"], fig=gr(cs, pts=[hi, lo]))


@CH.kind("multi-step", 5, [(9,), (12,), (6,)])
def _(s):
    b = Q(s, 3)
    r = 2 * b
    k = r * r * b
    V = lambda v: (f"${rat(v)}\\pi$ см³", f"${rat(v)}\\pi$ cm³")
    f = lambda x: x * x * (s - x)
    assert all(f(Q(i, 20)) <= k for i in range(20 * s + 1))
    return P(f"Цилиндрийн суурийн радиус ба өндрийн нийлбэр ${s}$ см. Эзлэхүүн нь хамгийн ихдээ хэдэн см³ байж болох вэ? Хариунд $\\pi$-г үлдээгээрэй.", f"The base radius and the height of a cylinder add up to ${s}$ cm. What is the greatest possible volume in cm³? Leave $\\pi$ in the answer.",
             V(k), [(V(Q(s, 2) ** 3), "equal", ("Радиус ба өндөр тэнцүү үеийн эзлэхүүн. Радиусыг арай ихэсгэж үзээрэй.", "That is the volume when the radius and the height are equal. Try a larger radius.")), (V(b * b * r), "swap", ("Радиус ба өндрийг сольжээ. Радиус эзлэхүүнд квадратаараа нөлөөлнө.", "The radius and the height are swapped. The radius is squared in the volume.")), (V(r), "radius", ("Энэ нь зөвхөн радиусын тоо. Эзлэхүүнийг олно.", "That is only the number of the radius. Find the volume."))],
             (f"$V = \\pi r^2({s} - r)$. $r^2({s} - r) = m$ гэвэл $r^3 - {s}r^2 + m = 0$. Хамгийн их $m$ дээр хоёр эерэг шийд нийлж давхар болно: $(r - p)^2(r + q)$. $r^2$ ба $r$-ийн коэффициентоос $2p - q = {s}$, $p^2 = 2pq$. Эндээс $p = {rat(r)}$, $q = {rat(b)}$, $m = p^2q = {rat(k)}$, $V = {rat(k)}\\pi$ см³.", f"$V = \\pi r^2({s} - r)$. Let $r^2({s} - r) = m$, so $r^3 - {s}r^2 + m = 0$. At the greatest $m$ the two positive solutions meet and become a double one: $(r - p)^2(r + q)$. The coefficients of $r^2$ and $r$ give $2p - q = {s}$ and $p^2 = 2pq$. So $p = {rat(r)}$, $q = {rat(b)}$, $m = p^2q = {rat(k)}$ and $V = {rat(k)}\\pi$ cm³."),
             ("Эзлэхүүнийг тогтоогоод радиусыг нь хайгаарай. Хамгийн их эзлэхүүн дээр хоёр радиус нийлж нэг болно.", "Fix the volume and look for the radius. At the greatest volume two possible radii become one."), [same(f"x**3-{s}*x**2+{S(k)}", f"(x-{S(r)})**2*(x+{S(b)})"), f"Eq({S(r)}**2*({s}-{S(r)}), {S(k)})"])


@CH.kind("reverse", 5, [(8, 3, 5), (2, -1, 4), (6, 2, 1)])
def _(b, m, c):
    h = Q(b, 2)
    k = c - h * h
    e = poly([1, 0, -b, m, c])
    L = lambda m, c: f"$y = {poly([m, c])}$"
    return P(f"Нэг шулуун $y = {e}$ функцийн графикийг хоёр өөр цэгт шүргэнэ. Энэ шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"One straight line touches the graph of $y = {e}$ at two different points. Write the equation of this line in the form $y = mx + b$.",
             L(m, k), [(L(m, c), "one-touch", ("Энэ шулуун графикийг $x = 0$ дээр л шүргэнэ, бусад газар огтолно.", "This line touches the graph only at $x = 0$ and crosses it elsewhere.")), (L(m, -h * h), "constant-lost", ("Функцийн сул гишүүнийг орхижээ.", "The constant term of the function was left out.")), (L(-m, k), "sign", ("Налалтын тэмдэг буруу байна.", "The sign of the slope is wrong."))],
             (f"$x^4 - {b}x^2 = (x^2 - {h})^2 - {h*h}$ тул $y = (x^2 - {h})^2 {lead_(m)}x {sg(k)}$. Шулууныг ${L(m, k)[1:-1]}$ гэвэл ялгавар нь $(x^2 - {h})^2$. Энэ нь $x^2 = {h}$ байх хоёр цэг дээр давхар язгууртай, тиймээс шулуун хоёр цэгт шүргэнэ.", f"$x^4 - {b}x^2 = (x^2 - {h})^2 - {h*h}$, so $y = (x^2 - {h})^2 {lead_(m)}x {sg(k)}$. With the line ${L(m, k)[1:-1]}$ the difference is $(x^2 - {h})^2$. It has a double zero at both points with $x^2 = {h}$, so the line touches the graph twice."),
             (f"$x^4 - {b}x^2$ хэсгээс бүтэн квадрат ялгаарай.", f"Complete the square in the part $x^4 - {b}x^2$."), [same(f"x**4-{b}*x**2+({m})*x+({c})-(({m})*x+({k}))", f"(x**2-{h})**2"), f"{h} > 0"])


@CH.kind("multi-step", 5, [([1, 0, -5, 1], 1), ([1, 0, -2, 4], -2), ([1, 0, 1, -3], Q(3, 2))])
def _(cs, a):
    # the line y = kx + l touches at a: x^3 + px + q - kx - l = (x-a)^2 (x+2a)
    V = lambda v: f"$x = {rat(v)}$"
    b, c = -2 * a, 4 * a
    for t, u in ((a, b), (b, c)):
        w = cf([(t, 2), u])
        assert w[1] == 0
    return P(f"Нэг шулуун $y = {poly(cs)}$ функцийн графикийг $x = {rat(a)}$ үед $A$ цэгт шүргэж, дахин $B$ цэгт огтолно. Өөр нэг шулуун графикийг $B$ цэгт шүргэж, дахин $C$ цэгт огтолно. $C$ цэгийн $x$-ийг олоорой.", f"A straight line touches the graph of $y = {poly(cs)}$ at the point $A$ with $x = {rat(a)}$ and crosses it again at $B$. Another straight line touches the graph at $B$ and crosses it again at $C$. Find the $x$ of the point $C$.",
             V(c), [(V(b), "halfway", ("Энэ нь $B$ цэг. Ижил алхмыг дахин хийнэ.", "That is the point $B$. Do the same step once more.")), (V(-c), "sign", ("Алхам бүрт тэмдэг солигдоно. Хоёр алхмын дараа буцаж ижил болно.", "The sign changes at every step. After two steps it is back.")), (V(-8 * a), "too-far", ("Нэг алхам илүү хийжээ.", "That is one step too many."))],
             (f"$y = kx + l$ шулуун $x = a$ дээр шүргэж, $x = b$ дээр огтолбол ялгавар нь $(x - a)^2(x - b)$. График ба шулууны ялгаварт $x^2$-тай гишүүн байхгүй тул $2a + b = 0$, $b = -2a$. Иймд $B$ дээр $x = {rat(b)}$, $C$ дээр $x = {rat(c)}$.", f"If the line $y = kx + l$ touches at $x = a$ and crosses at $x = b$, the difference is $(x - a)^2(x - b)$. The difference of the graph and the line has no term with $x^2$, so $2a + b = 0$ and $b = -2a$. So $B$ has $x = {rat(b)}$ and $C$ has $x = {rat(c)}$."),
             ("График ба шулууны ялгаврыг үржигдэхүүнд задалж, $x^2$-ийн коэффициентийг хараарай.", "Factor the difference of the graph and the line and look at the coefficient of $x^2$."), [f"Eq(Poly(expand((x-({S(t)}))**2*(x-({S(u)}))), x).coeff_monomial(x**2), 0)" for t, u in ((a, b), (b, c))])


PARTS = [A, B, C, D, E_, F_, G, H, CH]
