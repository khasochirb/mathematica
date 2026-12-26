# -*- coding: utf-8 -*-
"""Precalculus · Rational functions.

Skill: read a rational function from its formula, graph, table or story: where it
breaks, on which side it climbs, where a point is missing, what line it follows
far away, where it is positive, and how many solutions f(x) = k has.
What goes wrong: zeros of the numerator called asymptotes, every zero of the
denominator called an asymptote, signs assumed to alternate, the horizontal
asymptote treated as a wall, the slant asymptote read from the leading terms
only, the height of a hole taken from the uncancelled formula.
Can do it: goes from clues to numbers and back, counts solutions from a picture
with asymptotes and holes in mind, and finds the one wrong clue in an analysis.
"""
import math

import sympy as sp

from bank_kit import F, P, Part, Q, S, W, curve, plane, pt, rat, table
from graph_kit import branches
from graph_kit import rational as rgraph
from graph_kit import two

UNIT, PREFIX = "rational-functions", "pcl-ra"
TITLE = ("Рационал функц", "Rational Functions")
BLURB = ("Босоо, хэвтээ, налуу асимптот ба цоорхой, асимптотын хоёр тал, бүрэн график, тэмдэг ба тэнцэтгэл биш, шийдийн тоо, рационал загвар.",
         "Vertical, horizontal and slant asymptotes, holes, the two sides of an asymptote, full graphs, signs and inequalities, numbers of solutions, and rational models.")
MASTERY = {
    "skill": ("Рационал функцийг томьёо, график, хүснэгт, өгүүлбэрээс уншиж, асимптот, цоорхой, тэмдэг, шийдийн тоог олно.",
              "Read a rational function from a formula, a graph, a table or a story, and find its asymptotes, holes, signs and numbers of solutions."),
    "mistakes": [
        ("Хүртвэрийн тэгийг босоо асимптот гэж үзэх.", "Calling a zero of the numerator a vertical asymptote."),
        ("Хураагдсан үржигдэхүүнийг мартаж, цоорхойг орхих.", "Forgetting a cancelled factor and losing the hole."),
        ("Тэмдэг асимптот бүр дээр заавал солигдоно гэж бодох.", "Believing that the sign must change at every asymptote."),
        ("Хэвтээ асимптотыг график хэзээ ч огтолдоггүй гэж бодох.", "Believing that a graph never crosses its horizontal asymptote."),
        ("Налуу асимптотыг зөвхөн тэргүүлэх гишүүдээс бичих.", "Writing the slant asymptote from the leading terms only."),
    ],
    "canDo": ("Өгсөн шинж чанараас функцийн үл мэдэгдэх тоог олж, графикаас тэнцэтгэл биш бодож, $f(x) = k$ тэгшитгэлийн шийдийн тоог цоорхойг тооцон тодорхойлно.",
              "Find the unknown numbers of a function from its features, solve inequalities from graphs, and count the solutions of $f(x) = k$ with holes taken into account."),
}
x = sp.symbols("x")


# --- helpers ----------------------------------------------------------------
def po(*c, v="x"):
    """A polynomial from its coefficients, highest power first."""
    out, k = "", len(c) - 1
    for i, a in enumerate(c):
        a, p = Q(a), k - i
        if a == 0:
            continue
        t = "" if p == 0 else v if p == 1 else f"{v}^{p}"
        b = rat(abs(a)) if abs(a) != 1 or not t else ""
        out += ((" - " if a < 0 else " + ") if out else ("-" if a < 0 else "")) + b + t
    return out or "0"


def pv(*c):
    """The same polynomial in sympy."""
    return sum(Q(a) * x ** (len(c) - 1 - i) for i, a in enumerate(c))


def xm(r):
    return po(1, -Q(r))


def fa(r):
    """The factor (x - r) as printed; a bare x for r = 0."""
    return "x" if r == 0 else f"({xm(r)})"


def fr(a, b):
    return F(po(*a), po(*b))


def n(v):
    return f"${rat(v)}$"


def xs(*v, name="x"):
    """x = 1, x = 2 in increasing order."""
    return "$" + ",\\ ".join(f"{name} = {rat(a)}" for a in sorted(map(Q, v))) + "$"


def ye(*c):
    return f"$y = {po(*c)}$"


def dot(a, b):
    """a times b with brackets only round a negative second number."""
    return f"{a} \\cdot {f'({b})' if str(b).startswith('-') else b}"


def un(*parts):
    """Inequalities joined with «or»."""
    return tuple(o.join(f"${p}$" for p in parts) for o in (" эсвэл ", " or "))


def w(text, tag, mn, en):
    return (text, tag, (mn, en))


def fn(e):
    """A quick real function of a sympy expression; None where it is undefined."""
    g = sp.lambdify(x, e, "math")

    def f(t):
        try:
            return float(g(t))
        except ZeroDivisionError:
            return None
    return f


def holds(e, rel, truth):
    """Check on many points that `e rel 0` is true exactly where truth(t) is."""
    f = fn(e)
    for i in range(481):
        t = -30 + i / 8 + 1 / 32
        v = f(t)
        assert v is not None and (v < 0 if rel == "<" else v > 0) == truth(t), (e, rel, t, v)


AW = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}


def often(r, cl, why, fb, hint, chk):
    """How often is a claim true? fb: feedback for the two wrong words."""
    third = w(("зөвхөн $x > 0$ үед", "only for $x > 0$"), "claim", "Өгүүлбэр бүхэл графикийн тухай, нэг талын $x$-ийн тухай биш.", "The claim is about the whole graph, not about the $x$ on one side.")
    return P(f"«{cl[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.",
             f"“{cl[1]}” How often is this true? Write one of the answers “always”, “sometimes”, “never”.",
             AW[r], [(AW[k], "claim", fb[k]) for k in fb] + [third], why, hint, chk)


G6, G8 = (-6, 6), (-8, 8)

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Тодорхойлогдох муж ба босоо асимптот", "Domain and vertical asymptotes"),
         ("Хуваарийг тэг болгодог $x$ мужид орохгүй. Тэнд хүртвэр тэг биш бол босоо асимптот байна.", "An $x$ that makes the denominator zero is not in the domain. If the numerator is not zero there, it gives a vertical asymptote."),
         ("Хуваарийн график, хувиргалт, нөхцөлөөс босоо асимптотыг олох.", "Find vertical asymptotes from the graph of the denominator, from a transformation or from conditions."),
         ("Эхлээд хуваарь хаана тэг болохыг, дараа нь тэнд хүртвэр хэд болохыг олоорой.", "First find where the denominator is zero, then what the numerator is there."))


@A.kind("figure", 1, [((-3, 1), 1, -5), ((-2, 1, 4), Q(1, 2), 5), ((0, 4), -1, -3)])
def _(r, a, z):
    q = a * sp.prod([x - t for t in r])
    deg = {2: ("хоёрдугаар", "second"), 3: ("гуравдугаар", "third")}[len(r)]
    assert z not in r and sp.degree(q, x) == len(r)
    f = F(xm(z), "q(x)")
    return P(f"Зурагт {deg[0]} зэргийн $q(x)$ олон гишүүнтийн графикийг харуулав. $f(x) = {f}$ функцийн графикийн бүх босоо асимптотын тэгшитгэлийг бичээрэй.",
             f"The figure shows the graph of the polynomial $q(x)$ of the {deg[1]} degree. Write the equations of all vertical asymptotes of the graph of $f(x) = {f}$.",
             xs(*r), [w(xs(z), "numerator-zero", "Энэ нь хүртвэрийн тэг. Тэнд бутархай $0$-тэй тэнцүү.", "That is the zero of the numerator. There the fraction equals $0$."),
                      w(xs(*r, z), "numerator-zero", "Хүртвэрийн тэгийг бас нэмжээ. Асимптот зөвхөн хуваариас гарна.", "The zero of the numerator was added too. Asymptotes come only from the denominator."),
                      w(xs(*[-t for t in r]), "sign", "Тэмдгийг эсрэгээр уншжээ. График $x$ тэнхлэгтэй огтлолцох цэгийг дахин хараарай.", "The signs are the wrong way round. Look again at where the graph meets the $x$-axis.")],
             (f"График $x$ тэнхлэгтэй {xs(*r)} үед огтлолцоно, тэнд $q(x) = 0$. Хүртвэр ${xm(z)}$ тэнд тэг биш.", f"The graph meets the $x$-axis at {xs(*r)}, so $q(x) = 0$ there. The numerator ${xm(z)}$ is not zero at these points."),
             ("$q(x) = 0$ байх цэгүүд графикийн хаана байгаа вэ?", "Where on the graph is $q(x) = 0$?"), [f"Eq(({q}).subs(x, {t}), 0)" for t in r] + [f"Ne({t - z}, 0)" for t in r], fig=plane(paths=curve(fn(q), G6, G6)))


@A.kind("figure", 2, [(-4, 2, "2x - 4", 2, -4, (4, 0)), (-3, 3, "\\frac{x}{3} + 1", Q(1, 3), 1, (6,)), (-4, 5, "2 - 3x", -3, 2, (-8, 0))])
def _(p, q, ins, m, b, top):
    a = [(Q(t) - b) / m for t in (p, q)]
    st = lambda l: xs(*l)
    y = f"f\\left({ins}\\right)" if "frac" in ins else f"f({ins})"
    return P(f"Зурагт $f$ функцийн графикийг харуулж, босоо асимптотуудыг нь тасархай шугамаар зуржээ. $y = {y}$ функцийн графикийн бүх босоо асимптотын тэгшитгэлийг бичээрэй.",
             f"The figure shows the graph of $f$ with its vertical asymptotes dashed. Write the equations of all vertical asymptotes of the graph of $y = {y}$.",
             st(a), [w(st([m * t + b for t in (p, q)]), "forward", f"Асимптотын $x$-ийг ${ins}$ илэрхийлэлд орлуулжээ. Харин ${ins}$ өөрөө тэр тоотой тэнцэх ёстой.", f"The $x$ of an asymptote was put into ${ins}$. Instead, ${ins}$ itself must equal that number."),
                     w(st((p, q)), "unchanged", "Энэ нь $f$-ийн өөрийнх нь асимптотууд. Хаалтан доторх илэрхийлэл өөрчлөгдсөн.", "Those are the asymptotes of $f$ itself. The expression in the brackets has changed."),
                     w(st([-t for t in a]), "sign", "Тэгшитгэл бодоход тэмдэг солигджээ.", "A sign was lost when solving the equations.")],
             (f"$f$ функцийн асимптот {xs(p, q)}. Иймд ${ins} = {p}$ ба ${ins} = {q}$ тэгшитгэлийг бодож {st(a)} гэж олно.", f"The asymptotes of $f$ are {xs(p, q)}. So solve ${ins} = {p}$ and ${ins} = {q}$, which gives {st(a)}."),
             ("Хаалтан доторх илэрхийлэл ямар тоотой тэнцэхэд $f$ тодорхойлогдохгүй вэ?", "For which values of the expression in the brackets is $f$ undefined?"),
             [f"Eq({S(m)}*({S(v)}) + ({b}), {t})" for t, v in zip((p, q), a)], fig=rgraph(list(top), [int(c) for c in sp.Poly((x - p) * (x - q), x).all_coeffs()], G6, G6))


@A.kind("reverse", 2, [(-6, 4, 3), (2, 8, 7), (-10, 6, 1)])
def _(b, d, t):
    h, k = Q(b, 2), Q(b, 2) ** 2 - Q(d, 2) ** 2
    r = [-h - Q(d, 2), -h + Q(d, 2)]
    f = F(t, po(1, b, 0) + " + k")
    return P(f"$f(x) = {f}$ функцийн график хоёр босоо асимптоттой бөгөөд тэдгээрийн хоорондох зай ${d}$. $k$-г олоорой.",
             f"The graph of $f(x) = {f}$ has two vertical asymptotes, and the distance between them is ${d}$. Find $k$.",
             n(k), [w(n(h * h - d * d), "half", "Асимптот бүр дундаас бүтэн зайд биш, зайн хагаст байрлана.", "Each asymptote lies half of the distance from the middle, not the whole distance."),
                    w(n(h * h), "one-root", "Энэ үед хуваарь бүтэн квадрат болж, зөвхөн нэг асимптот үлдэнэ.", "Then the denominator is a perfect square and only one asymptote is left."),
                    w(n(h * h + Q(d, 2) ** 2), "no-root", "Энэ үед хуваарь тэг болохгүй тул асимптот огт байхгүй.", "Then the denominator is never zero, so there is no asymptote at all.")],
             (f"Хуваарийн хоёр тэгийн дундах цэг $x = {rat(-h)}$ тул тэгүүд нь ${rat(r[0])}$ ба ${rat(r[1])}$. $k$ нь тэдгээрийн үржвэр тул $k = {rat(k)}$.", f"The middle of the two zeros of the denominator is $x = {rat(-h)}$, so the zeros are ${rat(r[0])}$ and ${rat(r[1])}$. Their product is $k = {rat(k)}$."),
             ("Хоёр асимптот хуваарийн параболын тэгш хэмийн тэнхлэгээс ижил зайд байна.", "The two asymptotes are equally far from the axis of the parabola in the denominator."),
             [f"Eq({S(r[1])} - ({S(r[0])}), {d})", *[f"Eq(({S(v)})**2 + ({b})*({S(v)}) + ({S(k)}), 0)" for v in r]])


@A.kind("multi-step", 2, [(5, 1, 2, 3), (1, 2, -6, -1), (4, 3, 6, 0)])
def _(t, b, c, p):
    z = p - Q(c, b)
    inner = f"{b} {'-' if c < 0 else '+'} {F(abs(c), xm(p))}"
    f = F(t, inner)
    sol = (f"${xm(p)} = {rat(-Q(c, b))}$, " if p else "") + f"$x = {rat(z)}$"
    return P(f"$f(x) = {f}$ функцийн тодорхойлогдох мужид орохгүй бүх тоог $x = \\ldots$ хэлбэрээр бичээрэй.",
             f"Write all numbers that are not in the domain of $f(x) = {f}$, in the form $x = \\ldots$.",
             xs(p, z), [w(xs(p), "one-missing", f"Зөвхөн дотор талын бутархайг шалгажээ. ${inner}$ илэрхийлэл бас тэг байж болохгүй.", f"Only the inner fraction was checked. The expression ${inner}$ must not be zero either."),
                        w(xs(z), "one-missing", "Том хуваарийг л шалгажээ. Дотор талын бутархайн хуваарь бас тэг байж болохгүй.", "Only the large denominator was checked. The denominator of the inner fraction must not be zero either."),
                        w(xs(p, p + Q(c, b)), "sign", "Хоёр дахь тоог олохдоо тэмдэг алджээ. Олсон тоогоо том хуваарьт орлуулж шалгаарай.", "A sign was lost in the second number. Put it into the large denominator to test it.")],
             (f"Дотор талын хуваарь: $x \\ne {p}$. Том хуваарь: ${inner} = 0$ үед {sol}. Энэ хоёр тоо мужид орохгүй.", f"Inner denominator: $x \\ne {p}$. Large denominator: ${inner} = 0$ gives {sol}. Both numbers are excluded."),
             ("Энд хоёр хуваарь байна. Хоёуланг нь шалгаарай.", "There are two denominators here. Check both."), [f"Eq({b} + ({c})/(({S(z)}) - ({p})), 0)", f"Ne({S(z)}, {p})"])


@A.kind("explain", 2, [
    ("a", ("Хүртвэр нь $1$, хуваарь нь гуравдугаар зэргийн олон гишүүнт бол функцийн график босоо асимптоттой.", "If the numerator is $1$ and the denominator is a polynomial of the third degree, the graph of the function has a vertical asymptote."),
     ("Гуравдугаар зэргийн олон гишүүнт бүр ядаж нэг бодит тэгтэй: нэг үзүүр нь дээш, нөгөө нь доош явна. Хүртвэр $1$ тул юу ч хураагдахгүй.", "Every polynomial of the third degree has at least one real zero, because one end goes up and the other goes down. The numerator is $1$, so nothing cancels."),
     {"s": ("Гуравдугаар зэргийн олон гишүүнтийн график $x$ тэнхлэгтэй огтлолцохгүй байж чадах уу?", "Can the graph of a polynomial of the third degree miss the $x$-axis?"), "n": ("$\\frac{1}{x^3}$ функцийг шалгаарай.", "Try $\\frac{1}{x^3}$.")},
     ("Гуравдугаар зэргийн олон гишүүнтийн графикийн хоёр үзүүрийг төсөөлөөрэй.", "Picture the two ends of the graph of a polynomial of the third degree."), ["Eq(limit(x**3 + 5*x**2 - 7, x, oo), oo)", "Eq(limit(x**3 + 5*x**2 - 7, x, -oo), -oo)"]),
    ("n", ("Хуваарь нь квадрат олон гишүүнт болох рационал функцийн график яг гурван босоо асимптоттой.", "The graph of a rational function whose denominator is a quadratic polynomial has exactly three vertical asymptotes."),
     ("Квадрат олон гишүүнт хамгийн ихдээ хоёр бодит тэгтэй тул босоо асимптот хоёроос олон байж чадахгүй.", "A quadratic polynomial has at most two real zeros, so there cannot be more than two vertical asymptotes."),
     {"s": ("Квадрат олон гишүүнт хамгийн ихдээ хэдэн тэгтэй вэ?", "How many zeros can a quadratic polynomial have at most?"), "a": ("$\\frac{1}{x^2 - 1}$ функцийн асимптотыг тоолоорой.", "Count the asymptotes of $\\frac{1}{x^2 - 1}$.")},
     ("Босоо асимптот бүр хуваарийн нэг тэгээс гарна.", "Each vertical asymptote comes from a zero of the denominator."), ["Eq(degree(x**2 - 1, x), 2)", "3 > degree(x**2 - 1, x)"]),
    ("s", ("Хуваарь нь яг хоёр өөр тэгтэй рационал функцийн график яг хоёр босоо асимптоттой.", "The graph of a rational function whose denominator has exactly two different zeros has exactly two vertical asymptotes."),
     ("$\\frac{1}{x^2 - 1}$ үед үнэн. Харин $\\frac{x - 1}{x^2 - 1}$ үед нэг үржигдэхүүн хураагдаж, зөвхөн нэг асимптот үлдэнэ.", "It is true for $\\frac{1}{x^2 - 1}$. But in $\\frac{x - 1}{x^2 - 1}$ a factor cancels and only one asymptote is left."),
     {"a": ("$\\frac{x - 1}{x^2 - 1}$ функцийн асимптотыг тоолоорой.", "Count the asymptotes of $\\frac{x - 1}{x^2 - 1}$."), "n": ("$\\frac{1}{x^2 - 1}$ функцийн асимптотыг тоолоорой.", "Count the asymptotes of $\\frac{1}{x^2 - 1}$.")},
     ("Хүртвэр нь хуваарьтай ерөнхий үржигдэхүүнтэй бол юу болох вэ?", "What happens if the numerator shares a factor with the denominator?"), ["Eq(limit((x - 1)/(x**2 - 1), x, 1), Rational(1, 2))", "Eq(limit(1/(x**2 - 1), x, 1, '+'), oo)"])])
def _(*a):
    return often(*a)


@A.kind("figure", 3, [((1, 0, -3, 0), -1, 1), ((Q(1, 8), 0, Q(-3, 2), 1), -2, 2), ((-1, 3, 0, -3), 0, 2)])
def _(c, u, v):
    p = pv(*c)
    ku, kv = p.subs(x, u), p.subs(x, v)
    for k in (ku, kv):  # exactly two different zeros at the two heights
        assert len(sp.roots(sp.Poly(p - k, x))) == 2
    mid = Q(ku + kv, 2)
    assert len(sp.Poly(p - mid, x).real_roots()) == 3
    K = lambda k: f"$k = {rat(k)}$"
    both = xs(ku, kv, name="k")
    return P("Зурагт гуравдугаар зэргийн $p(x)$ олон гишүүнтийн графикийг харуулж, эргэлтийн хоёр цэгийг тэмдэглэжээ. $y = \\frac{1}{p(x) - k}$ функцийн график яг хоёр босоо асимптоттой байх $k$-ийн бүх утгыг олоорой.",
             "The figure shows the graph of the polynomial $p(x)$ of the third degree with its two turning points marked. Find every $k$ for which the graph of $y = \\frac{1}{p(x) - k}$ has exactly two vertical asymptotes.",
             both, [w(K(mid), "between", f"$y = {rat(mid)}$ шулуун графиктай гурван цэгт огтлолцох тул гурван асимптот гарна.", f"The line $y = {rat(mid)}$ meets the graph at three points, so there are three asymptotes."),
                    w(K(max(ku, kv)), "one-missing", "Нэг эргэлтийн цэгийг л авчээ. Нөгөө эргэлтийн цэгийн өндрийг бас шалгаарай.", "Only one turning point was used. Check the height of the other one too."),
                    w(K(max(ku, kv) + 1), "one-zero", "Ийм өндөрт хэвтээ шулуун графиктай нэг л цэгт огтлолцоно.", "At this height a horizontal line meets the graph only once.")],
             (f"Асимптот $p(x) = k$ байх цэг бүрд гарна. $y = k$ шулуун графиктай яг хоёр ерөнхий цэгтэй байхын тулд эргэлтийн цэгийг дайрна: {both}.", f"There is an asymptote wherever $p(x) = k$. The line $y = k$ has exactly two points in common with the graph only when it passes through a turning point: {both}."),
             ("$y = k$ хэвтээ шулууныг дээш, доош хөдөлгөж, графиктай хэдэн цэгт огтлолцохыг тоолоорой.", "Move a horizontal line $y = k$ up and down and count where it meets the graph."),
             [f"Eq(discriminant({p} - ({S(k)}), x), 0)" for k in (ku, kv)], fig=plane(paths=curve(fn(p), G6, G6), points=[(u, float(ku)), (v, float(kv))]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Дасгал: асимптотын хоёр тал", "Drill: the two sides of an asymptote"),
         ("График зурах шаардлагагүй. Асимптотын яг хажууд үржигдэхүүн бүрийн тэмдгийг олоорой.", "There is no need to draw the graph. Find the sign of each factor right beside the asymptote."),
         ("Босоо асимптотын зүүн ба баруун талд функц ямар тэмдэгтэй болохыг тогтоох.", "Decide the sign of a function on the left and on the right of a vertical asymptote."),
         ("Хураасны дараах хуваарийн тэгш зэрэг хоёр талд ижил, сондгой зэрэг эсрэг тэмдэг өгнө.", "After cancelling, an even power in the denominator gives the same sign on both sides and an odd power gives opposite signs."))


@B.kind("direct", 1, [("\\frac{x - 5}{(x + 1)^2(x - 3)}", "(x-5)/((x+1)**2*(x-3))", -1, [(3, "o"), (5, "z"), (1, "s")]),
                      ("\\frac{(x + 4)(x - 1)}{(x - 1)^2(x + 3)^2}", "(x+4)*(x-1)/((x-1)**2*(x+3)**2)", -3, [(1, "c"), (-4, "z"), (3, "s")]),
                      ("\\frac{x(x - 2)}{(x - 2)^3(x + 4)^3}", "x*(x-2)/((x-2)**3*(x+4)**3)", 2, [(-4, "o"), (0, "z"), (-2, "s")])])
def _(t, s, r, wr):
    fb = {"o": ("Энэ асимптотын хуваарьт үлдсэн зэрэг сондгой тул хоёр талын тэмдэг эсрэг.", "The power left in the denominator is odd here, so the two sides have opposite signs."),
          "c": ("Нэг үржигдэхүүн хураагдсаны дараа энд нэгдүгээр зэрэг үлдэнэ. Хоёр талын тэмдэг эсрэг.", "After one factor cancels, a first power is left here. The two sides have opposite signs."),
          "z": ("Энд хүртвэр тэг болно. Энэ нь асимптот биш.", "The numerator is zero here. This is not an asymptote."),
          "s": ("Тэмдэг алджээ. Хаалт ямар $x$ үед тэг болохыг шалгаарай.", "A sign was lost. Check which $x$ makes the bracket zero.")}
    f = fn(sp.sympify(s))
    assert f(r - .001) * f(r + .001) > 0
    for v, k in wr:
        assert k not in "oc" or f(v - .001) * f(v + .001) < 0
    return P(f"$f(x) = {t}$ функцийн график хоёр босоо асимптоттой. Зөвхөн нэгнийх нь хоёр талд график нэг зүгт явна: хоёулаа дээш эсвэл хоёулаа доош. Тэр асимптотын тэгшитгэлийг бичээрэй.",
             f"The graph of $f(x) = {t}$ has two vertical asymptotes. Beside only one of them the graph goes the same way on both sides: both up or both down. Write the equation of that asymptote.",
             xs(r), [(xs(v), "parity", fb[k]) for v, k in wr],
             (f"Хураасны дараа хуваарьт ${fa(r)}$ үржигдэхүүн тэгш, нөгөө нь сондгой зэрэгтэй үлдэнэ. Тэгш зэрэг $x = {r}$-ийн хоёр талд тэмдгээ солихгүй.", f"After cancelling, the factor ${fa(r)}$ is left in the denominator with an even power and the other factor with an odd power. The even power does not change its sign at $x = {r}$."),
             ("Хураах боломжтой бол эхлээд хураагаад, хуваарийн зэргүүдийг хараарай.", "Cancel first if you can, then look at the powers in the denominator."),
             [f"Eq(limit({s}, x, {r}, '-'), limit({s}, x, {r}, '+'))", f"Eq(Abs(limit({s}, x, {r}, '+')), oo)"])


@B.kind("reverse", 2, [((-2, 1, 4), 1), ((-3, 0, 5), -3), ((-1, 2, 6), 6)])
def _(t, r):
    ex = lambda r_: (lambda p, q: (x - p) / ((x - q) * (x - r_) ** 2))(*[v for v in t if v != r_])
    pts = [t[0] - 1, Q(t[0] + t[1], 2), Q(t[1] + t[2], 2), t[2] + 1]
    row = lambda e: ["$+$" if e.subs(x, v) > 0 else "$-$" for v in pts]
    e = ex(r)
    sg_ = row(e)
    p, q = [v for v in t if v != r]
    for r2 in t:  # the same table must not fit another r
        assert (row(ex(r2)) == sg_) == (r2 == r)
    hd = [f"$x < {t[0]}$", f"${t[0]} < x < {t[1]}$", f"${t[1]} < x < {t[2]}$", f"$x > {t[2]}$"]
    T = lambda a, b: table([a, *hd], [[b, *sg_]])
    f = "\\frac{x - p}{(x - q)(x - r)^2}"
    return P(f"$f(x) = {f}$ томьёоны $p$, $q$, $r$ нь ${t[0]}$, ${t[1]}$, ${t[2]}$ тоонууд, гэхдээ дараалал нь мэдэгдэхгүй. Хүснэгтэд $f$-ийн тэмдгийг өгөв. $r$-ийг олоорой.{T('завсар', 'тэмдэг')}",
             f"In $f(x) = {f}$ the letters $p$, $q$, $r$ stand for the numbers ${t[0]}$, ${t[1]}$, ${t[2]}$ in an unknown order. The table shows the sign of $f$. Find $r$.{T('interval', 'sign')}",
             n(r), [*[w(n(v), "sign-changes", f"$x = {v}$ дээр тэмдэг солигдож байна. Квадрат үржигдэхүүн тэмдгийг сольдоггүй.", f"The sign changes at $x = {v}$. A squared factor does not change the sign.") for v in (p, q)],
                    w(n(-r), "sign", "Энэ тоо өгсөн гурван тооны дунд алга. Тэмдгээ шалгаарай.", "This is not one of the three given numbers. Check its sign.")],
             (f"$x = {r}$-ийн хоёр талд тэмдэг ижил, бусад хоёр тоо дээр солигдоно. Тэмдэг солигдоогүй газар квадрат үржигдэхүүн байна: $r = {r}$.", f"The sign is the same on both sides of $x = {r}$ and changes at the other two numbers. The squared factor is where the sign does not change: $r = {r}$."),
             ("$(x - r)^2$ үржигдэхүүн $x = r$-ийг давахад тэмдгээ солих уу?", "Does the factor $(x - r)^2$ change its sign as $x$ passes $r$?"),
             [f"({e}).subs(x, {r} - Rational(1,100))*({e}).subs(x, {r} + Rational(1,100)) > 0", f"({e}).subs(x, {q} - Rational(1,100))*({e}).subs(x, {q} + Rational(1,100)) < 0"])


@B.kind("compare", 2, [("\\frac{5}{3 - x}", "5/(3-x)", 3, ("3.01", "3.1", "2.9", "2.99")), ("\\frac{2}{x + 1}", "2/(x+1)", -1, ("-1.01", "-1.1", "-0.9", "-0.99")), ("-\\frac{4}{(x - 2)^2}", "-4/(x-2)**2", 2, ("1.99", "1.9", "2.2", "2.5"))])
def _(t, s, a, o):
    ch = lambda l: "$" + " < ".join(f"f({v})" for v in l) + "$"
    val = [sp.sympify(s).subs(x, Q(v)) for v in o]
    assert val == sorted(val) and len(set(val)) == 4
    byx = sorted(o, key=float)
    lst = ", ".join(f"$f({v})$" for v in byx)
    sign = [w(ch([o[2], o[3], o[0], o[1]]), "sign", "Эерэг утгуудыг сөрөг утгуудаас өмнө бичжээ. Сөрөг тоо эерэг тооноос бага.", "The positive values were written before the negative ones. A negative number is less than a positive one.")] if val[0] < 0 < val[3] else []
    return P(f"$f(x) = {t}$. {lst} тоонуудыг багаас нь их рүү эрэмбэлж, $<$ тэмдгээр холбож бичээрэй.", f"$f(x) = {t}$. Put the numbers {lst} in order from least to greatest, joined by $<$.",
             ch(o), [w(ch(byx), "x-order", "Энэ нь $x$-ийн өөрийнх нь дараалал. Функцийн утгуудыг жишнэ.", "That is the order of the $x$ themselves. Compare the values of the function."),
                     w(ch([o[1], o[0], o[3], o[2]]), "size", f"Тэмдэг ба хэмжээг хамтад нь авч үзээрэй. $x = {a}$ асимптотод илүү ойр цэгт утгын модул илүү их.", f"Take the sign and the size together. A point nearer to the asymptote $x = {a}$ has a value of greater size."),
                     w(ch(o[::-1]), "reversed", "Энэ нь ихээс нь бага руу эрэмбэлсэн дараалал.", "This is the order from greatest to least."), *sign],
             ("Утгууд энэ дарааллаараа: " + ", ".join(n(v) for v in val) + ".", "In this order the values are " + ", ".join(n(v) for v in val) + "."),
             ("Асимптот хүртэлх зай бага байх тусам утгын модул их. Тэмдгийг тусад нь олоорой.", "The nearer a point is to the asymptote, the greater the size of the value. Find the sign separately."),
             [f"({s}).subs(x, {S(Q(u))}) < ({s}).subs(x, {S(Q(v))})" for u, v in zip(o, o[1:])])


@B.kind("reverse", 2, [
    ("\\frac{x + k}{x - 2}", ("$x$ нь $2$-т баруун талаас нь ойртоход график дээш хязгааргүй явна.", "As $x$ comes close to $2$ from the right, the graph goes up without bound."), "k > -2", "k < -2", "k \\ge -2", "k > 2", "Баруун талд $x - 2$ эерэг тул хүртвэр эерэг байх ёстой: $2 + k > 0$.", "On the right $x - 2$ is positive, so the numerator must be positive: $2 + k > 0$.", "limit((x + ({k}))/(x - 2), x, 2, '+')", (0, -3), "oo"),
    ("\\frac{kx + 6}{x + 3}", ("$x$ нь $-3$-т зүүн талаас нь ойртоход график дээш хязгааргүй явна.", "As $x$ comes close to $-3$ from the left, the graph goes up without bound."), "k > 2", "k < 2", "k \\ge 2", "k > -2", "Зүүн талд $x + 3$ сөрөг тул хүртвэр сөрөг байх ёстой: $-3k + 6 < 0$.", "On the left $x + 3$ is negative, so the numerator must be negative: $-3k + 6 < 0$.", "limit((({k})*x + 6)/(x + 3), x, -3, '-')", (3, 1), "oo"),
    ("\\frac{k - x}{(x - 4)^2}", ("$x$ нь $4$-т хоёр талаас нь ойртоход график хоёр талд нь доош хязгааргүй явна.", "As $x$ comes close to $4$, the graph goes down without bound on both sides."), "k < 4", "k > 4", "k \\le 4", "k < -4", "$(x - 4)^2$ хоёр талдаа эерэг тул хүртвэр сөрөг байх ёстой: $k - 4 < 0$.", "$(x - 4)^2$ is positive on both sides, so the numerator must be negative: $k - 4 < 0$.", "limit((({k}) - x)/(x - 4)**2, x, 4, '+')", (3, 5), "-oo")])
def _(t, st, a, flip, eq, neg, why, why2, lim, ks, inf):
    m = lambda s: f"${s}$"
    return P(f"$f(x) = {t}$. {st[0]} $k$-ийн бүх боломжит утгыг тэнцэтгэл бишээр бичээрэй.", f"$f(x) = {t}$. {st[1]} Write all possible values of $k$ as an inequality.",
             m(a), [w(m(flip), "flip", "Тэнцэтгэл бишийн тэмдэг эсрэг байна. Нэг $k$ авч, асимптотын хажууд тэмдгийг шалгаарай.", "The inequality points the wrong way. Take one such $k$ and check the sign beside the asymptote."),
                    w(m(eq), "boundary", "Захын тоо үед хүртвэр, хуваарь ерөнхий үржигдэхүүнтэй болж, график ийм төлөвтэй байхаа болино.", "At the end number the numerator and the denominator share a factor, and the graph no longer behaves this way."),
                    w(m(neg), "sign", "Тэнцэтгэл бишийг бодохдоо тооны тэмдгийг алджээ.", "The sign of the number was lost while solving the inequality.")],
             (f"{why} Эндээс ${a}$.", f"{why2} So ${a}$."), ("Асимптотын хажууд хуваарь ямар тэмдэгтэй вэ?", "What is the sign of the denominator beside the asymptote?"),
             [f"Eq({lim.format(k=ks[0])}, {inf})", f"Ne({lim.format(k=ks[1])}, {inf})"])


@B.kind("find-the-mistake", 2, [
    ("\\frac{(x + 1)(4 - x)}{(x - 8)(x - 6)}", ("$x = 6$ асимптотын яг баруун талд", "just to the right of the asymptote $x = 6$"), ("x + 1", "4 - x", "x - 8", "x - 6"), Q(601, 100), 2, ("Сараа", "Saraa")),
    ("\\frac{x^2(x - 1)}{(3 - x)(x + 2)}", ("$x = -2$ асимптотын яг зүүн талд", "just to the left of the asymptote $x = -2$"), ("x^2", "x - 1", "3 - x", "x + 2"), Q(-201, 100), 3, ("Болд", "Bold")),
    ("\\frac{(x - 5)(x + 3)}{(x - 1)^3(2 - x)}", ("$x = 1$ асимптотын яг баруун талд", "just to the right of the asymptote $x = 1$"), ("x - 5", "x + 3", "(x - 1)^3", "2 - x"), Q(101, 100), 1, ("Энхжин", "Enkhjin"))])
def _(t, side, fs, v, bad, nm):
    ev = [sp.sympify(f.replace("^", "**")).subs(x, v) for f in fs]
    rows = [[f"${i + 1}$", f"${f}$", "$+$" if (e > 0) != (i + 1 == bad) else "$-$"] for i, (f, e) in enumerate(zip(fs, ev))]
    T = lambda a, b, c: table([a, b, c], rows)
    pn = lambda i: ("эерэг", "positive") if ev[i] > 0 else ("сөрөг", "negative")
    nv = f"$x = {float(v):g}$"
    return P(f"$f(x) = {t}$. {nm[0]} {side[0]} үржигдэхүүн бүрийн тэмдгийг хүснэгтэд бичжээ. Яг нэг мөр буруу. Тэр мөрийн дугаарыг бичээрэй.{T('мөр', 'үржигдэхүүн', 'тэмдэг')}",
             f"$f(x) = {t}$. In the table {nm[1]} wrote the sign of each factor {side[1]}. Exactly one row is wrong. Write its number.{T('row', 'factor', 'sign')}",
             n(bad), [w(n(i + 1), "right-row", f"Энэ мөр зөв: {nv} үед ${fs[i]}$ {pn(i)[0]}.", f"This row is right: at {nv} the factor ${fs[i]}$ is {pn(i)[1]}.") for i in range(4) if i + 1 != bad],
             (f"{nv} гэж авбал ${fs[bad - 1]}$ {pn(bad - 1)[0]}. Иймд ${bad}$ дугаартай мөр буруу.", f"Take {nv}: the factor ${fs[bad - 1]}$ is {pn(bad - 1)[1]}. So row ${bad}$ is wrong."),
             ("Асимптотын хажуугийн нэг тоог үржигдэхүүн бүрд орлуулаарай.", "Put one number from beside the asymptote into each factor."),
             [f"({f.replace('^', '**')}).subs(x, {S(v)}) {'>' if e > 0 else '<'} 0" for f, e in zip(fs, ev)])


@B.kind("reverse", 2, [(5, 2, 8), (-1, 3, 9), (2, 10, 10000)])
def _(p, m, g):
    e = round(math.log(g) / math.log(m))
    assert m ** e == g
    f = F("a", fa(p) + "^n")
    G_ = f"{g:,}".replace(",", "\\,") if g >= 10000 else str(g)
    return P(f"$f(x) = {f}$, $a \\ne 0$, $n$ нь натурал тоо. $x$ ба ${p}$ хоёрын зайг ${m}$ дахин багасгахад $f(x)$-ийн модул ${G_}$ дахин ихэсдэг. $n$-ийг олоорой.",
             f"$f(x) = {f}$, where $a \\ne 0$ and $n$ is a natural number. When the distance between $x$ and ${p}$ becomes ${m}$ times smaller, the absolute value of $f(x)$ becomes ${G_}$ times greater. Find $n$.",
             n(e), [w(n(Q(g, m)), "divided", f"Хувааж болохгүй. Зай ${m}$ дахин багасахад хуваарь ${m}^n$ дахин багасна.", f"Do not divide. When the distance is ${m}$ times smaller, the denominator is ${m}^n$ times smaller."),
                    w(n(e + 1), "one-off", f"Зэргийг нэгээр илүү авчээ. ${m}^n$-ийг бодож шалгаарай.", f"The power is one too large. Work out ${m}^n$ to check."),
                    w(n(g), "whole", f"${G_}$ нь $n$ биш, ${m}^n$-ийн утга.", f"${G_}$ is the value of ${m}^n$, not $n$."),
                    w(n(e - 1), "one-off", f"Зэргийг нэгээр дутуу авчээ. ${m}^n$-ийг бодож шалгаарай.", f"The power is one too small. Work out ${m}^n$ to check.")],
             (f"Хуваарийн модул ${m}^n$ дахин багасах тул бутархай ${m}^n$ дахин ихэснэ. ${m}^n = {G_}$, $n = {e}$.", f"The absolute value of the denominator becomes ${m}^n$ times smaller, so the fraction becomes ${m}^n$ times greater. ${m}^n = {G_}$, so $n = {e}$."),
             ("Хуваарийн модул нь зайн $n$ зэрэг.", "The absolute value of the denominator is the distance to the power $n$."), [f"Eq({m}**{e}, {g})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Цоорхой", "Holes"),
         ("Бүрэн хураагдсан үржигдэхүүн цоорхой үүсгэнэ. Өндрийг нь хураангуй функцээс олно.", "A factor that cancels completely leaves a hole. Its height comes from the reduced function."),
         ("Цоорхойн координатыг олж, цоорхойг нөхцөлөөс нь таних.", "Find the coordinates of a hole and recognise a hole from its conditions."),
         ("Хүртвэр, хуваарийг задалж хураагаад, хасагдсан $x$-ийг хураангуй функцэд орлуулна.", "Factor and cancel, then put the excluded $x$ into the reduced function."))


@C.kind("figure", 1, [((1, 0, -3), 2, 0), ((-1, 0, 4), -3, 1), ((1, -2, -3), 3, 2)])
def _(c, h, t):
    r = pv(*c)
    v, a = r.subs(x, t), r.subs(x, t) * (t - h)
    f = F("P(x)", xm(h))
    return P(f"Зурагт $f(x) = {f}$ функцийн графикийг харуулав. $P(x)$ нь олон гишүүнт. $P({t})$-ийг олоорой.", f"The figure shows the graph of $f(x) = {f}$, where $P(x)$ is a polynomial. Find $P({t})$.",
             n(a), [w(n(v), "f-not-P", f"Энэ нь $f({t})$. $P({t})$-ийг олохын тулд хуваарийн утгаар үржүүлнэ.", f"That is $f({t})$. To get $P({t})$, multiply by the value of the denominator."),
                    w(n(-a), "sign", f"$x = {t}$ үед ${xm(h)}$ илэрхийллийн тэмдгийг шалгаарай.", f"Check the sign of ${xm(h)}$ at $x = {t}$."),
                    w(n(0), "zero-elsewhere", f"$P(x)$ цоорхойтой цэгт, өөрөөр хэлбэл $x = {h}$ үед тэг болно. $x = {t}$ үед график $x$ тэнхлэг дээр биш.", f"$P(x)$ is zero at the hole, that is at $x = {h}$. At $x = {t}$ the graph is not on the $x$-axis."),
                    w(n(v + t - h), "added", "Нэмсэн байна. Бутархайн утгыг хуваарийн утгаар үржүүлнэ.", "They were added. Multiply the value of the fraction by the value of the denominator.")],
             (f"Графикаас $f({t}) = {rat(v)}$. $P(x) = ({xm(h)}) \\cdot f(x)$ тул $P({t}) = {dot(t - h, v)} = {rat(a)}$.", f"From the graph $f({t}) = {rat(v)}$. Since $P(x) = ({xm(h)}) \\cdot f(x)$, we get $P({t}) = {dot(t - h, v)} = {rat(a)}$."),
             ("$P(x)$-ийг $f(x)$-ээр илэрхийлээрэй.", "Write $P(x)$ in terms of $f(x)$."), [f"Eq(({r}).subs(x, {t})*({t} - ({h})), {a})", f"Eq(expand(({r})*(x - ({h}))).subs(x, {h}), 0)"],
             fig=plane(paths=curve(fn(r), G6, G6), open=[(h, float(r.subs(x, h)))]))


@C.kind("multi-step", 2, [((4, 3, 3), (-2, 1)), ((3, -2, 4), (-3, 5)), ((-12, 7, 5), (-1, 4))])
def _(l, h):
    m, b, d = l
    p, q = h
    qd = sp.Poly((x - p) * (x - q), x).all_coeffs()
    run, rise = q - p, abs(Q(m * (q - p), d))
    ds = sp.sqrt(run ** 2 + rise ** 2)
    assert ds.is_integer and rise.q == 1
    f = F(f"({po(m, b)})({po(*qd)})", po(*[d * c for c in qd]))
    y = [Q(m * v + b, d) for v in h]
    red = F(po(m, b), d)
    root = f"\\sqrt{{{run}^2 + {rise}^2}} = {ds}"
    return P(f"$f(x) = {f}$ функцийн график нь хоёр цэг нь дутуу шулуун. Тэр хоёр цоорхойн хоорондох зайг олоорой.", f"The graph of $f(x) = {f}$ is a straight line with two points missing. Find the distance between the two holes.",
             n(ds), [w(n(run), "one-direction", "Энэ нь зөвхөн $x$ координатуудын зөрүү. Цоорхойнууд өөр өөр өндөрт байна.", "That is only the difference in $x$. The holes are at different heights."),
                     w(n(rise), "one-direction", "Энэ нь зөвхөн $y$ координатуудын зөрүү.", "That is only the difference in $y$."),
                     w(n(run + rise), "added", "Хоёр зөрүүг нэмжээ. Зайг Пифагорын теоремоор олно.", "The two differences were added. Use the Pythagorean theorem for the distance.")],
             (f"${po(*qd)} = {fa(p)}{fa(q)}$, хураангуй функц $y = {red}$. Цоорхойнууд ${pt(p, y[0])}$ ба ${pt(q, y[1])}$. Зай: ${root}$.", f"${po(*qd)} = {fa(p)}{fa(q)}$ and the reduced function is $y = {red}$. The holes are ${pt(p, y[0])}$ and ${pt(q, y[1])}$. The distance is ${root}$."),
             ("Хуваариас ерөнхий тоон үржигдэхүүнийг гаргаад, юу хураагдахыг хараарай.", "Take the common number out of the denominator and see what cancels."), [f"Eq(sqrt(({q} - ({p}))**2 + ({S(y[1])} - ({S(y[0])}))**2), {ds})"])


@C.kind("multi-step", 2, [(1, 3, -3), (2, -1, 4), (4, 2, 0)])
def _(a, p, q):
    c = a * (p - q)
    den = sp.Poly((x - p) * (x - q), x).all_coeffs()
    y = Q(a, p - q)
    e = f"{F(a, xm(p))} {'-' if c > 0 else '+'} {F(abs(c), po(*den))}"
    assert sp.simplify(Q(a) / (x - p) - c / ((x - p) * (x - q)) - Q(a) / (x - q)) == 0
    H_ = lambda i, j: f"${pt(i, j)}$"
    top, bot, red = po(a, -a * q - c), fa(p) + fa(q) if q else "x" + fa(p), F(a, xm(q))
    return P(f"$f(x) = {e}$ функцийн график нэг цоорхойтой. Цоорхойн координатыг олоорой.", f"The graph of $f(x) = {e}$ has one hole. Find the coordinates of the hole.",
             H_(p, y), [w(H_(p, 0), "height-zero", "Цоорхойн өндөр тэг биш. $x$-ийг хураангуй функцэд орлуулна.", "The height of the hole is not zero. Put $x$ into the reduced function."),
                        w(H_(q, -y), "wrong-point", f"$x = {q}$ үед хураасны дараа ч хуваарь тэг. Тэнд босоо асимптот байна.", f"At $x = {q}$ the denominator is zero even after cancelling. There is a vertical asymptote there."),
                        w(H_(p, -y), "sign", "Өндрийн тэмдгийг шалгаарай.", "Check the sign of the height.")],
             (f"Нэг бутархай болгоход ${F(top, bot)}$. Хураахад ${red}$ үлдэнэ. $x = {p}$ үед өндөр нь ${rat(y)}$.", f"As one fraction this is ${F(top, bot)}$. After cancelling, ${red}$ is left. At $x = {p}$ its height is ${rat(y)}$."),
             ("Хоёр бутархайг эхлээд нэг бутархай болгоорой.", "First write the two fractions as one."), [f"Eq(limit({a}/(x - ({p})) - ({c})/((x - ({p}))*(x - ({q}))), x, {p}), {S(y)})"])


@C.kind("reverse", 2, [((1, 0, -4, 0),), ((1, 1, -6, 0),), ((1, -1, -9, 9),)])
def _(c):
    r = sorted(int(v) for v in sp.roots(sp.Poly(pv(*c), x)))
    assert len(r) == 3
    K = lambda *v: xs(*v, name="k")
    fac = "".join(sorted((fa(v) for v in r), key=lambda s: s != "x"))
    miss = lambda m, *v: w(K(*v), "missing-one", f"$k = {m}$ утгыг орхижээ. Энэ үед ч хүртвэр тэг болно.", f"The value $k = {m}$ is missing. The numerator is zero for it as well.")
    f = F(po(*c), "x - k")
    return P(f"$f(x) = {f}$ функцийн график босоо асимптотгүй байх $k$-ийн бүх утгыг олоорой.", f"Find all values of $k$ for which the graph of $f(x) = {f}$ has no vertical asymptote.",
             K(*r), [miss(r[1], r[0], r[2]), miss(r[0], r[1], r[2]), miss(r[2], r[0], r[1])],
             (f"$x - k$ хураагдахын тулд хүртвэр $x = k$ үед тэг байна. ${po(*c)} = {fac}$. Иймд {K(*r)}.", f"For $x - k$ to cancel, the numerator must be zero at $x = k$. ${po(*c)} = {fac}$. So {K(*r)}."),
             ("Асимптотын оронд цоорхой гарах ёстой.", "There must be a hole in place of the asymptote."), [f"Eq(({pv(*c)}).subs(x, {v}), 0)" for v in r])


@C.kind("recall", 3, [
    (4, 3, ("График $x = 4$ үед цоорхойтой байх", "the graph has a hole at $x = 4$"), lambda m, k: m >= k,
     [(3, "$m = n$ үед бас цоорхой гарна: үржигдэхүүн бүрэн хураагдана.", "There is a hole for $m = n$ too, because the factor cancels completely."), (9, "Энэ нь бүх хосын тоо. $m < n$ бол хуваарьт үржигдэхүүн үлдэж, асимптот гарна.", "That is the number of all pairs. If $m < n$, a factor is left in the denominator and gives an asymptote."), (5, "Нэг хосыг орхижээ. $m = n$ байх гурван хос, $m > n$ байх гурван хос бий.", "One pair is missing. There are three pairs with $m = n$ and three with $m > n$.")],
     ("$m \\ge n$ үед үржигдэхүүн бүрэн хураагдана", "The factor cancels completely when $m \\ge n$")),
    (-1, 4, ("График $x = -1$ үед цоорхойтой, цоорхой нь $x$ тэнхлэг дээр биш байх", "the graph has a hole at $x = -1$ and the hole is not on the $x$-axis"), lambda m, k: m == k,
     [(10, "$m > n$ үед цоорхойн өндөр $0$ болж, цоорхой $x$ тэнхлэг дээр байна.", "When $m > n$ the height of the hole is $0$, so it lies on the $x$-axis."), (6, "Энэ нь $m > n$ байх хосын тоо. Тэр үед цоорхой $x$ тэнхлэг дээр байна.", "That is the number of pairs with $m > n$. Then the hole lies on the $x$-axis."), (16, "Энэ нь бүх хосын тоо.", "That is the number of all pairs.")],
     ("$m = n$ үед бутархай $1$-тэй тэнцүү, цоорхойн өндөр $1$. $m > n$ үед өндөр нь $0$", "When $m = n$ the fraction equals $1$ and the hole has the height $1$. When $m > n$ the height is $0$")),
    (2, 4, ("$x = 2$-ын хоёр талд график дээш хязгааргүй явах", "the graph goes up without bound on both sides of $x = 2$"), lambda m, k: k > m and (k - m) % 2 == 0,
     [(6, "Энэ нь $n > m$ байх бүх хос. Хуваарьт сондгой зэрэг үлдвэл хоёр талын нэг нь доош явна.", "That counts all pairs with $n > m$. If an odd power is left in the denominator, one side goes down."), (8, "$n - m$ ялгавар тэгш байх нь хангалтгүй. $n > m$ байх ёстой.", "It is not enough that $n - m$ is even. It must also be positive."), (1, "Нэгээс олон хос бий. $n - m = 2$ байх бүх хосыг бичээрэй.", "There is more than one pair. List all pairs with $n - m = 2$.")],
     ("Хуваарьт эерэг тэгш зэрэг үлдэх ёстой, өөрөөр хэлбэл $n - m = 2$", "A positive even power must be left in the denominator, that is $n - m = 2$"))])
def _(p, N, cond, ok, wr, why):
    pairs = [(m, k) for m in range(1, N + 1) for k in range(1, N + 1) if ok(m, k)]
    st = ",\\ ".join(map(str, range(1, N + 1)))
    for m in range(1, N + 1):  # the condition again, from values beside the point
        for k in range(1, N + 1):
            l, r = (t ** m / t ** k for t in (-1e-3, 1e-3))
            assert {4: max(abs(l), abs(r)) < 1.1, -1: min(abs(l), abs(r)) > .9 and max(abs(l), abs(r)) < 1.1, 2: l > 100 and r > 100}[p] == ok(m, k), (p, m, k)
    lst = "$, $".join(f"({m},\\ {k})" for m, k in pairs)
    f = F(fa(p) + "^m", fa(p) + "^n")
    return P(f"$f(x) = {f}$, энд $m$, $n$ тус бүр ${st}$ тоонуудын нэг, тэнцүү байж болно. {cond[0]} $(m,\\ n)$ хос хэдэн ширхэг байх вэ?",
             f"$f(x) = {f}$, where each of $m$, $n$ is one of the numbers ${st}$ and they may be equal. For how many pairs $(m,\\ n)$ is it true that {cond[1]}?",
             n(len(pairs)), [w(n(v), "count", a, b) for v, a, b in wr],
             (f"{why[0]}. Ийм хосууд: ${lst}$. Нийт ${len(pairs)}$.", f"{why[1]}. The pairs are ${lst}$, which makes ${len(pairs)}$."),
             ("$m$ их, $m$ ба $n$ тэнцүү, $n$ их байх гурван тохиолдолд юу үлдэхийг авч үзээрэй.", "Look at what is left when $m$ is greater, when they are equal, and when $n$ is greater."),
             [f"Eq({len(pairs)}, {'+'.join(str(sum(1 for m, k in pairs if k == j)) for j in range(1, N + 1))})"])


@C.kind("figure", 3, [("x^2", (1, 0, 0), 1, 3, G6, (-2, 10)), ("x^2 - 3x", (1, -3, 0), 3, -1, G6, (-4, 8)), ("x^3", (1, 0, 0, 0), 2, -2, G6, (-10, 10))])
def _(t, c, a, u, X, Y):
    p = pv(*c)
    b, red = p.subs(x, a), sp.cancel((p - p.subs(x, a)) / (x - a))
    h, s = red.subs(x, a), red.subs(x, u)
    H_ = lambda i, j: f"${pt(i, j)}$"
    path, chord = curve(fn(p), X, Y), curve(lambda v: float(b + s * (v - a)), X, Y)
    assert s != h  # the drawn chord does not show the answer
    co = sp.Poly(red, x).all_coeffs()
    slope = F(po(*sp.Poly(p - b, x).all_coeffs()), xm(a))
    return P(f"Зурагт $y = {t}$ муруй, түүн дээрх тогтмол $A{pt(a, b)}$ цэг ба муруйгаар хөдөлж болох $P$ цэгийг харуулав. $P$ цэгийн абсцисс $x$, $x \\ne {a}$ үед $AP$ шулууны налалтыг $f(x)$ гэе. $f$ функцийн график нэг цоорхойтой. Цоорхойн координатыг олоорой.",
             f"The figure shows the curve $y = {t}$, the fixed point $A{pt(a, b)}$ on it and a point $P$ that can move along the curve. The horizontal coordinate of $P$ is $x$, and for $x \\ne {a}$ let $f(x)$ be the slope of the line $AP$. The graph of $f$ has one hole. Find its coordinates.",
             H_(a, h), [w(H_(a, b), "point-A", "Энэ нь $A$ цэг өөрөө. Цоорхой $f$-ийн график дээр байх тул өндөр нь налалт байна.", "That is the point $A$ itself. The hole is on the graph of $f$, so its height is a slope."),
                        w(H_(a, 0), "zero-over-zero", "$\\frac{0}{0}$ гэдэг нь $0$ биш. Эхлээд хураагаарай.", "$\\frac{0}{0}$ is not $0$. Cancel first."),
                        w(H_(0, red.subs(x, 0)), "wrong-x", f"$f$ функц $x = 0$ үед утгатай. Мужид орохгүй тоо нь ${a}$.", f"The function $f$ has a value at $x = 0$. The number not in its domain is ${a}$."),
                        w(H_(a, -h), "sign", "Налалтын тэмдгийг шалгаарай.", "Check the sign of the slope.")],
             (f"$f(x) = {slope} = {po(*co)}$, $x \\ne {a}$. Хураангуй функцийн $x = {a}$ үеийн утга ${rat(h)}$.", f"$f(x) = {slope} = {po(*co)}$, $x \\ne {a}$. The reduced function has the value ${rat(h)}$ at $x = {a}$."),
             ("$A$ ба $P$ цэгийн координатаар налалтын томьёог бичээд хураагаарай.", "Write the slope from the coordinates of $A$ and $P$, then cancel."), [f"Eq(limit((({p}) - ({b}))/(x - ({a})), x, {a}), {h})"],
             fig=plane(x=X, y=Y, **two(path, chord), points=[(a, float(b), "A"), (u, float(p.subs(x, u)), "P")]))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хэвтээ асимптот ба үзүүрийн төлөв", "Horizontal asymptotes and end behavior"),
         ("Хэвтээ асимптот графикийн зөвхөн хоёр үзүүрийн төлөвийг заана. Дунд хэсэгт график түүнийг огтолж болно.", "A horizontal asymptote rules only the two ends. In the middle the graph may cross it."),
         ("Хэвтээ асимптотыг хүснэгт, цэг, нөхцөлөөс олж, графикийг түүнтэй жиших.", "Find a horizontal asymptote from a table, from points or from conditions, and compare the graph with it."),
         ("Зэрэг тэнцүү бол тэргүүлэх коэффициентүүдийн харьцаа, хуваарийн зэрэг их бол $y = 0$.", "Equal degrees: the ratio of the leading coefficients. Greater degree below: $y = 0$."))


@D.kind("reverse", 1, [("ax^2 + 7x", (7, 0), (2, 0, 1), 6), ("ax^2 - 5", (0, -5), (4, 3, 0), -2), ("ax + 1", (1,), (5, -2), 12)])
def _(top, tail, den, a):
    e = lambda k: pv(k, *tail) / pv(*den)
    pts = (10, 100, 1000)
    r2 = lambda v: f"{math.copysign(math.floor(abs(float(v)) * 100 + .5) / 100, float(v)):.2f}"
    row = lambda k: [r2(e(k).subs(x, t)) for t in pts]
    vals = row(a)
    assert all(row(k) != vals for k in range(a - 9, a + 10) if k != a)
    d, L = den[0], Q(a, den[0])
    T = table(["$x$", *[f"${t}$" for t in pts]], [["$f(x)$", *[f"${v}$" for v in vals]]])
    f = F(top, po(*den))
    return P(f"$f(x) = {f}$, $a$ нь бүхэл тоо. Хүснэгтэд $f(x)$-ийн утгыг зууны орон хүртэл тоймлон өгөв. $a$-г олоорой.{T}", f"$f(x) = {f}$, where $a$ is an integer. The table gives values of $f(x)$ rounded to two decimal places. Find $a$.{T}",
             n(a), [w(n(L), "ratio", f"Энэ нь утгууд ойртож буй тоо, өөрөөр хэлбэл $\\frac{{a}}{{{d}}}$.", f"That is the number the values come close to, which is $\\frac{{a}}{{{d}}}$."),
                    w(n(-a), "sign", "Тэмдгийг хүснэгтийн утгатай тулгаарай.", "Compare the sign with the values in the table."),
                    w(n(L / d), "divided", f"Ойртож буй тоог {W(d, 'dat')} хуваажээ. Харин үржүүлэх ёстой.", f"The number the values approach was divided by ${d}$. It must be multiplied.")],
             (f"$x$ их болоход $f(x)$ нь $\\frac{{a}}{{{d}}}$ тоонд ойртоно. Хүснэгтээс энэ тоо ${vals[-1]}$ орчим. $a$ бүхэл тул $a = {a}$.", f"For large $x$ the values approach $\\frac{{a}}{{{d}}}$. The table shows that this is about ${vals[-1]}$. Since $a$ is an integer, $a = {a}$."),
             ("$x$ маш их үед тэргүүлэх гишүүд л чухал.", "For very large $x$ only the leading terms matter."), [f"Eq(limit({e(a)}, x, oo)*{d}, {a})", f"Abs(({e(a)}).subs(x, 1000) - ({vals[-1]})) < 0.0051"])


@D.kind("direct", 2, [(3, -2, "2f(x - 5) + g(x)", 4, [(-6, "Хаалтан доторх $5$ графикийг хажуу тийш шилжүүлнэ. Өндөрт нөлөөлөхгүй.", "The $5$ in the brackets moves the graph sideways. It does not change the height."), (1, "$f$-ийн өмнөх $2$ үржүүлэгчийг мартжээ.", "The factor $2$ in front of $f$ was forgotten."), (8, "$g$-ийн асимптотын тэмдгийг алджээ.", "The sign of the asymptote of $g$ was lost.")], "2 \\cdot 3 - 2", "2*3 - 2"),
                      (-1, 4, "f(x) \\cdot g(3x) + 1", -3, [(4, "Асимптотуудыг нэмсэн байна. Функцүүд үржиж байгаа.", "The asymptotes were added. The functions are multiplied."), (-11, "Хаалтан доторх $3$ графикийг хажуу тийш шахна. Өндөрт нөлөөлөхгүй.", "The $3$ in the brackets squeezes the graph sideways. It does not change the height."), (-4, "Сүүлд нэмэх $1$-ийг мартжээ.", "The $1$ added at the end was forgotten.")], "-1 \\cdot 4 + 1", "-1*4 + 1"),
                      (6, -3, "\\frac{f(-x)}{g(x)} + 2", 0, [(4, "Тэмдгийг алджээ. $6$-г $-3$-т хуваана.", "A sign was lost. Divide $6$ by $-3$."), (5, "Асимптотуудыг хуваах ёстой, нэмэх биш.", "The heights must be divided, not added."), (-2, "Сүүлд нэмэх $2$-ыг мартжээ.", "The $2$ added at the end was forgotten.")], "\\frac{6}{-3} + 2", "6/(-3) + 2")])
def _(a, b, h, L, wr, work, chk):
    return P(f"$f$ ба $g$ рационал функцийн график харгалзан $y = {a}$ ба $y = {b}$ хэвтээ асимптоттой. $h(x) = {h}$ функцийн графикийн хэвтээ асимптотын тэгшитгэлийг бичээрэй.", f"The graphs of the rational functions $f$ and $g$ have the horizontal asymptotes $y = {a}$ and $y = {b}$ respectively. Write the equation of the horizontal asymptote of the graph of $h(x) = {h}$.",
             ye(L), [w(ye(v), "combination", p, q) for v, p, q in wr],
             (f"$x$ хязгааргүй өсөхөд $f$ нь ${a}$, $g$ нь ${b}$ тоонд ойртоно. Иймд $h(x)$ нь ${work} = {L}$ тоонд ойртоно.", f"As $x$ grows without bound, $f$ approaches ${a}$ and $g$ approaches ${b}$. So $h(x)$ approaches ${work} = {L}$."),
             ("$x$ маш их үед $f$ ба $g$-ийн оронд ойртож буй тоог нь тавиарай.", "For very large $x$ replace $f$ and $g$ by the numbers they approach."), [f"Eq({chk}, {L})"])


@D.kind("multi-step", 2, [((3, 7), (1, 2), 3, True, "x > -2"), ((2, 1, -6), (1, 0, 1), 2, True, "x > 8"), ((1, -2, 10), (1, 0, 4), 1, False, "x > 3")])
def _(t, d, L, above, ans):
    b = int(ans.split()[-1])
    e = sp.together(pv(*t) / pv(*d) - L)
    rem = [c for c in sp.Poly(sp.expand(pv(*t) - L * pv(*d)), x).all_coeffs()]
    holds(e, ">" if above else "<", lambda s: s > b)
    m = lambda s: f"${s}$"
    ab, ab2 = ("дээгүүр", "above") if above else ("доогуур", "below")
    df = F(po(*rem), po(*d))
    return P(f"$f(x) = {fr(t, d)}$ функцийн график $x$-ийн ямар утганд хэвтээ асимптотынхоо {ab} байрлах вэ? Тэнцэтгэл бишээр бичээрэй.", f"For which $x$ does the graph of $f(x) = {fr(t, d)}$ lie {ab2} its horizontal asymptote? Write an inequality.",
             m(ans), [w(m(f"x < {b}"), "flip", "Эсрэг талыг нь авчээ. Нэг тоо орлуулж шалгаарай.", "That is the other side. Test one number."),
                      w(m(f"x \\ge {b}"), "boundary", f"$x = {b}$ үед график асимптотын {ab} байхгүй: функц утгагүй эсвэл асимптоттойгоо огтлолцоно.", f"At $x = {b}$ the graph is not {ab2} the asymptote: the function is undefined or meets it."),
                      w(m(f"x > {L}"), "height-as-x", f"${L}$ нь асимптотын өндөр, өөрөөр хэлбэл $y$-ийн утга. $x$-ийг олох ёстой.", f"${L}$ is the height of the asymptote, a value of $y$. The question is about $x$.")],
             (f"Асимптот $y = {L}$. $f(x) - {L} = {df}$ ялгавар {'эерэг' if above else 'сөрөг'} байх ёстой. Эндээс ${ans}$.", f"The asymptote is $y = {L}$. The difference $f(x) - {L} = {df}$ must be {'positive' if above else 'negative'}. This gives ${ans}$."),
             ("$f(x)$-ээс асимптотын өндрийг хасаж, ялгаврын тэмдгийг судлаарай.", "Subtract the height of the asymptote from $f(x)$ and study the sign of the difference."),
             [f"Eq(limit({pv(*t) / pv(*d)}, x, oo), {L})", f"({e}).subs(x, {b + 1}) {'>' if above else '<'} 0", f"({e}).subs(x, {b - 1}) {'<' if above else '>'} 0"])


@D.kind("reverse", 3, [("\\frac{2x^2 + ax + 5}{x^2 + 3x + 4}", "(2*x**2+a*x+5)/(x**2+3*x+4)", 6, (3, -6, 0), "2", "(a - 6)x - 3"), ("\\frac{3x^2 + ax - 2}{x^2 - 2x + 5}", "(3*x**2+a*x-2)/(x**2-2*x+5)", -6, (-2, 6, 0), "3", "(a + 6)x - 17"), ("\\frac{ax^2 + 8x + 1}{2x^2 + 4x + 3}", "(a*x**2+8*x+1)/(2*x**2+4*x+3)", 4, (8, 2, 0), "\\frac{a}{2}", "(8 - 2a)x + 1 - \\frac{3a}{2}")])
def _(t, s, a, wr, L, rem):
    f = lambda v: sp.sympify(s).subs(sp.Symbol("a"), v)
    lim = lambda v: sp.limit(f(v), x, sp.oo)
    meet = lambda v: sp.solve(sp.numer(sp.together(f(v) - lim(v))), x)
    assert meet(a) == [] and all(len(meet(v)) == 1 for v in wr) and sp.discriminant(sp.denom(sp.together(f(a))), x) < 0
    return P(f"$f(x) = {t}$ функцийн график хэвтээ асимптоттойгоо огт огтлолцдоггүй. $a$-г олоорой.", f"The graph of $f(x) = {t}$ never meets its horizontal asymptote. Find $a$.",
             n(a), [w(n(v), "meets", f"$a = {v}$ бол график асимптоттойгоо $x = {rat(meet(v)[0])}$ үед огтлолцоно.", f"For $a = {v}$ the graph meets its asymptote at $x = {rat(meet(v)[0])}$.") for v in wr],
             (f"Асимптот $y = {L}$. $f(x) = {L}$ тэгшитгэлийн хоёр талыг хуваариар үржүүлж, гишүүдийг нэг талд цуглуулбал ${rem} = 0$. Энэ шийдгүй байхын тулд $x$-ийн коэффициент тэг: $a = {a}$.", f"The asymptote is $y = {L}$. Multiplying $f(x) = {L}$ by the denominator and collecting terms on one side gives ${rem} = 0$. This has no solution only if the coefficient of $x$ is zero: $a = {a}$."),
             ("$f(x)$-ийг асимптотын өндөртэй тэнцүүлэхэд ямар тэгшитгэл гарах вэ?", "What equation do you get if $f(x)$ equals the height of the asymptote?"),
             [f"Eq(simplify(({f(a)} - ({S(lim(a))}))*({sp.expand(sp.sympify(s).as_numer_denom()[1])})), {sp.simplify((f(a) - lim(a)) * sp.sympify(s).as_numer_denom()[1])})", *[f"Eq(({f(v)}).subs(x, {S(meet(v)[0])}), {S(lim(v))})" for v in wr]])


@D.kind("figure", 2, [(3, -1, (3, 2)), (2, 4, (2, 0)), (4, -2, (2, 1))])
def _(c, y0, p):
    b = y0 * c
    a = Q(p[1] * (p[0] ** 2 + c) - b, p[0] ** 2)
    e = (a * x ** 2 + b) / (x ** 2 + c)
    f = F("ax^2 + b", po(1, 0, c))
    eq = F(f"{p[0] ** 2}a {'-' if b < 0 else '+'} {abs(b)}", p[0] ** 2 + c)
    return P(f"Зурагт $f(x) = {f}$ функцийн графикийг харуулж, хоёр цэгийг тэмдэглэжээ. Графикийн хэвтээ асимптотын тэгшитгэлийг бичээрэй.", f"The figure shows the graph of $f(x) = {f}$ with two points marked. Write the equation of its horizontal asymptote.",
             ye(a), [w(ye(p[1]), "point-height", "Энэ нь тэмдэглэсэн цэгийн өндөр. График түүнээс цааш үргэлжилнэ.", "That is the height of a marked point. The graph goes on beyond it."),
                     w(ye(y0), "intercept", "Энэ нь $y$ тэнхлэгтэй огтлолцох цэгийн өндөр, хоёр үзүүрийн биш.", "That is the height on the $y$-axis, not at the two ends."),
                     w(ye(b), "wrong-letter", "Энэ нь $b$-ийн утга. Хэвтээ асимптотыг $a$ тодорхойлно.", "That is the value of $b$. The horizontal asymptote is decided by $a$.")],
             (f"$f(0) = \\frac{{b}}{{{c}}} = {y0}$ тул $b = {b}$. ${pt(*p)}$ цэгээс ${eq} = {p[1]}$, $a = {rat(a)}$. Зэрэг тэнцүү тул асимптот $y = {rat(a)}$.", f"$f(0) = \\frac{{b}}{{{c}}} = {y0}$ gives $b = {b}$. The point ${pt(*p)}$ gives ${eq} = {p[1]}$, so $a = {rat(a)}$. The degrees are equal, so the asymptote is $y = {rat(a)}$."),
             ("Зургаар таамаглах хэрэггүй. Хоёр цэгээс $a$, $b$-г олоорой.", "Do not guess from the picture. Find $a$ and $b$ from the two points."),
             [f"Eq(({e}).subs(x, 0), {y0})", f"Eq(({e}).subs(x, {p[0]}), {p[1]})", f"Eq(limit({e}, x, oo), {a})"], fig=plane(paths=curve(fn(e), G6, G6), points=[(0, y0), p]))


@D.kind("recall", 3, [("f(x) + f(-x) = 6", 3, 6, "L + L = 6", "3 + x/(x**2+1)", "f + g - 6"), ("f(x) + f(-x) = \\frac{10x^2}{x^2 + 4}", 5, 10, "L + L = 10", "(5*x**2 + x)/(x**2+4)", "f + g - 10*x**2/(x**2+4)"), ("f(x) - 3f(-x) = \\frac{4x - 8x^2}{x^2 + 1}", 4, -8, "L - 3L = -8", "(4*x**2 + x)/(x**2+1)", "f - 3*g - (4*x - 8*x**2)/(x**2+1)")])
def _(rel, L, R_, work, ex, res):
    f = sp.sympify(ex)  # one such function exists, and it has the asymptote y = L at both ends
    fs, gs = sp.symbols("f g")
    assert sp.simplify(sp.sympify(res, locals={"f": fs, "g": gs}).subs({fs: f, gs: f.subs(x, -x)}, simultaneous=True)) == 0
    return P(f"$f$ рационал функцийн график хэвтээ асимптоттой. $x$-ийн бүх утганд ${rel}$. $f$-ийн графикийн хэвтээ асимптотын тэгшитгэлийг бичээрэй.", f"The graph of the rational function $f$ has a horizontal asymptote, and ${rel}$ for all $x$. Write the equation of the horizontal asymptote of the graph of $f$.",
             ye(L), [w(ye(R_), "right-side", "Энэ нь тэнцэтгэлийн баруун тал ойртож буй тоо. Тэнцэтгэлийн зүүн талд $f$ хоёр удаа орсон.", "That is what the right side of the equality approaches. On its left side $f$ appears twice."),
                     w(ye(0), "cancel", "$f(-x)$-ийг $-f(x)$-тэй тэнцүү гэж үзжээ. Рационал функц хоёр үзүүртээ нэг асимптоттой.", "This takes $f(-x)$ for $-f(x)$. A rational function has the same asymptote at both ends."),
                     w(ye(-L), "sign", "Тэмдэг алджээ. Олсон тоогоо өгсөн тэнцэтгэлд орлуулж шалгаарай.", "A sign was lost. Test your number in the given equality.")],
             (f"Асимптот $y = L$ байг. Рационал функц хоёр үзүүртээ нэг асимптоттой тул $x$ хязгааргүй өсөхөд $f(x)$ ба $f(-x)$ хоёулаа $L$-д ойртоно. ${work}$, $L = {L}$.", f"Let the asymptote be $y = L$. A rational function has the same asymptote at both ends, so $f(x)$ and $f(-x)$ both approach $L$ as $x$ grows without bound. ${work}$, so $L = {L}$."),
             ("$x$ маш их үед $f(-x)$ ямар тоонд ойртох вэ?", "Which number does $f(-x)$ approach when $x$ is very large?"), [f"Eq(limit({ex}, x, oo), {L})", f"Eq(limit({ex}, x, -oo), {L})"])


@D.kind("explain", 2, [
    ("s", ("Хэвтээ асимптоттой рационал функцийн график тэр асимптоттойгоо огтлолцоно.", "The graph of a rational function with a horizontal asymptote meets that asymptote."),
     ("$\\frac{x}{x^2 + 1}$ функцийн график $y = 0$ асимптоттойгоо координатын эхэд огтлолцоно. $\\frac{1}{x}$ функцийнх огтлолцохгүй.", "The graph of $\\frac{x}{x^2 + 1}$ meets its asymptote $y = 0$ at the origin. The graph of $\\frac{1}{x}$ does not."),
     {"a": ("$\\frac{1}{x}$ функцийг шалгаарай.", "Try $\\frac{1}{x}$."), "n": ("$\\frac{x}{x^2 + 1}$ функцийг шалгаарай.", "Try $\\frac{x}{x^2 + 1}$.")},
     ("Нэг жишээнд огтлолцож, нөгөөд нь огтлолцохгүй байж болох уу?", "Can it happen in one example and not in another?"), ["Eq((x/(x**2 + 1)).subs(x, 0), 0)", "Eq(limit(x/(x**2 + 1), x, oo), 0)", "Ne(numer(1/x), 0)"]),
    ("n", ("Нэг рационал функцийн график хэвтээ асимптоттой, бас налуу асимптоттой байна.", "The graph of one rational function has both a horizontal and a slant asymptote."),
     ("Хэвтээ асимптоттой үед хүртвэрийн зэрэг хуваарийнхаас ихгүй, налуу асимптоттой үед яг нэгээр их. Хоёулаа зэрэг биелэхгүй.", "With a horizontal asymptote the degree of the numerator is not greater than that of the denominator, and with a slant one it is greater by exactly one. Both cannot hold."),
     {"a": ("$\\frac{1}{x}$ функц налуу асимптоттой юу?", "Does $\\frac{1}{x}$ have a slant asymptote?"), "s": ("Хоёр төрлийн асимптотын зэргийн нөхцөлийг зэрэгцүүлж бичээрэй.", "Write the degree conditions of the two kinds of asymptote side by side.")},
     ("Хүртвэр, хуваарийн зэргийг жишээрэй.", "Compare the degrees of the numerator and the denominator."), ["Eq(limit((x**2 + 1)/x, x, oo), oo)", "Eq(limit((x + 1)/x, x, oo), 1)"]),
    ("a", ("Хуваарийн зэрэг нь хүртвэрийн зэргээс их рационал функцийн график $y = 0$ хэвтээ асимптоттой.", "The graph of a rational function whose denominator has a greater degree than its numerator has the horizontal asymptote $y = 0$."),
     ("$x$ хязгааргүй өсөхөд хуваарь илүү хурдан өсөх тул бутархай $0$-д ойртоно.", "As $x$ grows without bound the denominator grows faster, so the fraction approaches $0$."),
     {"s": ("Сул гишүүд хоёр үзүүрт нөлөөлөх үү? $x$ маш их үеийг бодоорой.", "Do the other terms matter at the two ends? Think of very large $x$."), "n": ("$\\frac{1}{x}$ функцийг шалгаарай.", "Try $\\frac{1}{x}$.")},
     ("$x = 1000$ үед хүртвэр, хуваарийн хэмжээг жишээрэй.", "Compare the sizes of the numerator and the denominator at $x = 1000$."), ["Eq(limit((9*x + 5)/(x**2 - 7), x, oo), 0)", "Eq(limit((9*x + 5)/(x**2 - 7), x, -oo), 0)"])])
def _(*a):
    return often(*a)


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Налуу асимптот", "Slant asymptotes"),
          ("Хүртвэрийн зэрэг хуваарийнхаас яг нэгээр их бол хуваалтын ногдвор налуу асимптот болно.", "If the degree of the numerator is greater by exactly one, the quotient of the division is the slant asymptote."),
          ("Налуу асимптотыг олж, график, талбай, огтлолцлын бодлогод хэрэглэх.", "Find a slant asymptote and use it with graphs, areas and common points."),
          ("Хүртвэрийг хуваарьт хуваагаад $f(x) = mx + b + \\frac{r}{q}$ хэлбэрт бичнэ. Энд $r$ нь үлдэгдэл, $q$ нь хуваарь, асимптот нь $y = mx + b$.", "Divide and write $f(x) = mx + b + \\frac{r}{q}$, where $r$ is the remainder and $q$ the denominator. The asymptote is $y = mx + b$."))


@E_.kind("reverse", 1, [(2, 3, 1), (-1, 4, -2), (Q(1, 2), -1, 5)])
def _(m, b, c):
    vals = [m * t + b + Q(c, t) for t in (10, 100, 1000)]
    d = lambda v: f"{float(v):.6f}".rstrip("0").rstrip(".")
    assert all(Q(d(v)) == v for v in vals)
    T = table(["$x$", "$10$", "$100$", "$1000$"], [["$f(x)$", *[f"${d(v)}$" for v in vals]]])
    base = ", ".join(n(v - Q(c, t)) for v, t in zip(vals, (10, 100, 1000)))
    return P(f"$f(x) = mx + b + \\frac{{c}}{{x}}$, $m$, $b$, $c$ нь тогтмол тоо. Хүснэгтийг ашиглан графикийн налуу асимптотын тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.{T}", f"$f(x) = mx + b + \\frac{{c}}{{x}}$, where $m$, $b$, $c$ are constants. Use the table to write the equation of the slant asymptote in the form $y = mx + b$.{T}",
             ye(m, b), [w(ye(m, 0), "constant-lost", "Налалт зөв, харин тогтмол гишүүнийг орхижээ.", "The slope is right, but the constant is missing."),
                        w(ye(m, -b), "sign", "Тогтмол гишүүний тэмдгийг хүснэгтээр шалгаарай.", "Check the sign of the constant with the table."),
                        w(ye(m, b + c), "remainder-in", "$\\frac{c}{x}$ гишүүн $x$ өсөхөд алга болно. $c$-г тогтмол гишүүнд нэмэхгүй.", "The term $\\frac{c}{x}$ fades as $x$ grows. Do not add $c$ to the constant.")],
             (f"$x$-ийн утга $10$ дахин өсөхөд $\\frac{{c}}{{x}}$ хэсэг $10$ дахин багасна. Түүнийг хасахад {base} үлдэнэ. Эдгээр утга $y = {po(m, b)}$ шулуун дээр байна.", f"When $x$ becomes $10$ times greater, the part $\\frac{{c}}{{x}}$ becomes $10$ times smaller. Without it the values are {base}. They lie on the line $y = {po(m, b)}$."),
             ("Утга бүрээс $\\frac{c}{x}$ гэсэн багасаж буй жижиг хэсгийг ялгаарай.", "In each value find the small part $\\frac{c}{x}$ that is fading away."),
             [f"Eq({S(m)}*{t} + ({b}) + Rational({c}, {t}), {S(v)})" for t, v in zip((10, 100, 1000), vals)])


@E_.kind("direct", 2, [
    ("$f$-ийн график $y = 2x + 1$, $g$-ийн график $y = -2x + 5$ налуу асимптоттой.", "The graph of $f$ has the slant asymptote $y = 2x + 1$ and the graph of $g$ has $y = -2x + 5$.", "f(x) + g(x)", (0, 6), [((4, 6), "Налалтын тэмдгийг мартжээ: $2 - 2 = 0$.", "The sign of a slope was forgotten: $2 - 2 = 0$."), ((0, 0), "Зөвхөн $x$-тэй гишүүд хасагдана. Тогтмол гишүүд үлдэнэ.", "Only the terms with $x$ cancel. The constants stay."), ((0, -4), "Тогтмол гишүүдийг хасжээ. Функцүүд нэмэгдэж байна.", "The constants were subtracted. The functions are added.")], "(2x + 1) + (-2x + 5)", "(2*x+1) + (-2*x+5)"),
    ("$f$-ийн график $y = 3x - 2$ налуу асимптоттой, $g$-ийн график $y = 4$ хэвтээ асимптоттой.", "The graph of $f$ has the slant asymptote $y = 3x - 2$ and the graph of $g$ has the horizontal asymptote $y = 4$.", "f(x) - 2g(x)", (3, -10), [((3, -6), "$g$-ийн өмнөх $2$ үржүүлэгчийг мартжээ.", "The factor $2$ in front of $g$ was forgotten."), ((3, 6), "$2g(x)$-ийг хасах ёстой, нэмэх биш.", "$2g(x)$ must be subtracted, not added."), ((-5, -2), "Тогтмол тоог $x$-ийн коэффициентээс хасжээ.", "The constant was taken from the coefficient of $x$.")], "3x - 2 - 2 \\cdot 4", "3*x - 2 - 2*4"),
    ("$f$-ийн график $y = x + 6$ налуу асимптоттой.", "The graph of $f$ has the slant asymptote $y = x + 6$.", "f(2x) - 3", (2, 3), [((1, 3), "Хаалтанд $2x$ байгаа тул $x$-ийн оронд $2x$ бичнэ.", "The input is $2x$, so write $2x$ in place of $x$."), ((2, 9), "$f(2x)$ нь $2f(x)$ биш. $6$ хоёр дахин ихсэхгүй.", "$f(2x)$ is not $2f(x)$. The $6$ is not doubled."), ((2, 6), "Сүүлд хасах $3$-ыг мартжээ.", "The $3$ subtracted at the end was forgotten.")], "2x + 6 - 3", "2*x + 6 - 3")])
def _(mn, en, h, a, wr, work, chk):
    return P(f"{mn} $h(x) = {h}$ функцийн график хоёр үзүүртээ ямар шулуунд ойртох вэ? Тэгшитгэлийг нь $y$-ээр эхлүүлж бичээрэй.", f"{en} What line does the graph of $h(x) = {h}$ approach at both ends? Write its equation, starting with $y$.",
             ye(*a), [w(ye(*v), "combination", p, q) for v, p, q in wr],
             (f"Хоёр үзүүрт функц бүрийн оронд асимптотыг нь тавьж болно: $y = {work} = {po(*a)}$.", f"Far away each function can be replaced by its asymptote: $y = {work} = {po(*a)}$."),
             ("Хоёр үзүүрт функц ба түүний асимптотын ялгавар $0$-д ойртоно.", "Far away the difference between a function and its asymptote approaches $0$."), [f"Eq(expand({chk}), {pv(*a)})"])


@E_.kind("multi-step", 3, [((1, 1), (1, 0, 1), (2, -2)), ((2, -1), (1, 0, 2), (1, 3)), ((1, -3), (1, 1, 1), (-1, 4))])
def _(l, d, r):
    top = sp.Poly(sp.expand(pv(*l) * pv(*d) + pv(*r)), x).all_coeffs()
    h = -Q(r[1], r[0])
    y = pv(*l).subs(x, h)
    H_ = lambda a, b: f"${pt(a, b)}$"
    assert sp.discriminant(pv(*d), x) < 0
    dv = f"f(x) = {po(*l)} + {fr(r, d)}"
    return P(f"$f(x) = {fr(top, d)}$ функцийн график налуу асимптоттойгоо нэг цэгт огтлолцоно. Тэр цэгийн координатыг олоорой.", f"The graph of $f(x) = {fr(top, d)}$ meets its slant asymptote at one point. Find the coordinates of that point.",
             H_(h, y), [w(H_(h, 0), "height", "$x$ координат зөв. Өндрийг асимптотын тэгшитгэлээс олно, тэр нь $0$ биш.", "The $x$-coordinate is right. Find the height from the equation of the asymptote. It is not $0$."),
                        w(H_(y, h), "swapped", "Координатуудын байр солигджээ.", "The coordinates are in the wrong order."),
                        w(H_(-h, pv(*l).subs(x, -h)), "sign", "Үлдэгдлийг тэгтэй тэнцүүлж бодохдоо тэмдэг алджээ.", "A sign was lost when the remainder was set equal to zero.")],
             (f"Хуваавал ${dv}$. Асимптоттой огтлолцох цэгт үлдэгдэл тэг: ${po(*r)} = 0$, $x = {rat(h)}$. Өндөр нь $y = {rat(y)}$.", f"Division gives ${dv}$. The graph meets the asymptote where the remainder is zero: ${po(*r)} = 0$, $x = {rat(h)}$. The height is $y = {rat(y)}$."),
             ("Хуваалтын үлдэгдэл хаана тэг болохыг олоорой.", "Find where the remainder of the division is zero."), [f"Eq((({pv(*top)})/({pv(*d)})).subs(x, {S(h)}), ({pv(*l)}).subs(x, {S(h)}))", f"Eq(expand(({pv(*l)})*({pv(*d)}) + ({pv(*r)}) - ({pv(*top)})), 0)"])


@E_.kind("multi-step", 3, [((1, 4), (1, -2), 3), ((2, -6), (1, 1), 10), ((Q(1, 2), -2), (2, 4), 5)])
def _(l, d, r):
    top = sp.Poly(sp.expand(pv(*l) * pv(*d) + r), x).all_coeffs()
    v, z = -Q(d[1], d[0]), -Q(l[1]) / Q(l[0])
    hv = pv(*l).subs(x, v)
    base, area = abs(v - z), abs(v - z) * abs(hv) / 2
    assert pv(*top).subs(x, v) != 0
    yax = abs(z) * abs(Q(l[1])) / 2
    work = f"\\frac{{1}}{{2}} \\cdot {rat(base)} \\cdot {rat(abs(hv))} = {rat(area)}"
    return P(f"$f(x) = {fr(top, d)}$ функцийн графикийн босоо асимптот, налуу асимптот ба $x$ тэнхлэгээр хүрээлэгдсэн гурвалжны талбайг олоорой.", f"Find the area of the triangle bounded by the vertical asymptote and the slant asymptote of the graph of $f(x) = {fr(top, d)}$ and the $x$-axis.",
             n(area), [w(n(2 * area), "half-lost", "Гурвалжны талбай суурь ба өндрийн үржвэрийн хагас байна.", "The area of a triangle is half of the base times the height."),
                       w(n(base), "base-only", "Энэ нь зөвхөн $x$ тэнхлэг дээрх талын урт.", "That is only the length of the side on the $x$-axis."),
                       w(n(yax), "wrong-line", "Энэ нь налуу асимптотын координатын хоёр тэнхлэгтэй үүсгэх гурвалжин. Нэг тал нь босоо асимптот дээр байх ёстой.", "That triangle is made by the slant asymptote and the two axes. One side must lie on the vertical asymptote.")],
             (f"Босоо асимптот $x = {rat(v)}$, налуу асимптот $y = {po(*l)}$. Налуу асимптот $x$ тэнхлэгтэй $x = {rat(z)}$, босоо асимптоттой $y = {rat(hv)}$ үед огтлолцоно. Талбай: ${work}$.", f"The vertical asymptote is $x = {rat(v)}$ and the slant asymptote is $y = {po(*l)}$. The slant asymptote meets the $x$-axis at $x = {rat(z)}$ and the vertical asymptote at $y = {rat(hv)}$. The area is ${work}$."),
             ("Гурван шулууны огтлолцох гурван цэгийг олоорой.", "Find the three points where the three lines meet."),
             [f"Eq(limit(({pv(*top)})/({pv(*d)}) - ({pv(*l)}), x, oo), 0)", f"Eq(Abs({S(v)} - ({S(z)}))*Abs({S(hv)})/2, {S(area)})"])


@E_.kind("figure", 2, [((1, 1), 2, (0, 3)), ((1, 2), -1, (1, 5)), ((-1, 1), 1, (2, 3))])
def _(l, v, p):
    r = (p[1] - pv(*l).subs(x, p[0])) * (p[0] - v)
    a, b, c = (int(k) for k in sp.Poly(sp.expand(pv(*l) * (x - v) + r), x).all_coeffs())
    top, c0 = pv(a, b, c), c - r
    A_ = lambda i, j: f"$b = {i},\\ c = {j}$"
    form = F(f"{'-' if a < 0 else ''}x^2 + bx + c", xm(v))
    dv = f"f(x) = {po(*l)} + \\frac{{r}}{{{xm(v)}}}"
    return P(f"Зурагт $f(x) = {form}$ функцийн график, түүний хоёр асимптотыг харуулж, нэг цэгийг тэмдэглэжээ. $b$, $c$-г олоорой.", f"The figure shows the graph of $f(x) = {form}$ with its two asymptotes and one marked point. Find $b$ and $c$.",
             A_(b, c), [w(A_(b, c0), "no-remainder", "Шулууны тэгшитгэлийг хуваариар үржүүлээд зогсжээ. Үлдэгдлийг тэмдэглэсэн цэгээс олно.", "The line was multiplied by the denominator and nothing was added. Find the remainder from the marked point."),
                        w(A_(b, c0 - r), "sign", "Үлдэгдлийн тэмдэг буруу байна. Тэмдэглэсэн цэгийг орлуулж шалгаарай.", "The sign of the remainder is wrong. Test the marked point."),
                        w(A_(-b, c), "sign-b", "$b$-ийн тэмдгийг алджээ. Налуу асимптотыг шалгаарай.", "The sign of $b$ was lost. Check the slant asymptote.")],
             (f"Асимптотууд $x = {v}$ ба $y = {po(*l)}$ тул ${dv}$. ${pt(*p)}$ цэгээс $r = {r}$. Нэг бутархай болгоход хүртвэр нь ${po(a, b, c)}$.", f"The asymptotes are $x = {v}$ and $y = {po(*l)}$, so ${dv}$. The point ${pt(*p)}$ gives $r = {r}$. As one fraction the numerator is ${po(a, b, c)}$."),
             ("Хоёр асимптотыг уншаад, $f(x)$-ийг шулуун ба жижиг бутархайн нийлбэрээр бичээрэй.", "Read the two asymptotes and write $f(x)$ as a line plus a small fraction."),
             [f"Eq((({top})/(x - ({v}))).subs(x, {p[0]}), {p[1]})", f"Eq(limit(({top})/(x - ({v})) - ({pv(*l)}), x, oo), 0)"], fig=rgraph([a, b, c], [1, -v], G6, G6, slant=l, points=[p]))


@E_.kind("find-the-mistake", 2, [((2, 3, 0), 1, ("Тэмүүлэн", "Temuulen")), ((1, -4, 7), -2, ("Номин", "Nomin")), ((3, 1, 0), 2, ("Ананд", "Anand"))])
def _(t, p, nm):
    m, b, c = t
    k = b + m * p
    f, lead = fr(t, (1, -p)), f"{F(po(m, 0, 0), 'x')} = {po(m, 0)}"
    dv = f"f(x) = {po(m, k)} + {F(c + k * p, xm(p))}"
    return P(f"{nm[0]} $f(x) = {f}$ функцийн налуу асимптотыг олохдоо зөвхөн тэргүүлэх гишүүдийг үлдээж, ${lead}$ тул асимптот нь $y = {po(m, 0)}$ гэжээ. Энэ буруу. Налуу асимптотын зөв тэгшитгэлийг бичээрэй.",
             f"To find the slant asymptote of $f(x) = {f}$, {nm[1]} kept only the leading terms, wrote ${lead}$ and said that the asymptote is $y = {po(m, 0)}$. This is wrong. Write the correct equation of the slant asymptote.",
             ye(m, k), [w(ye(m, 0), "leading-only", "Энэ бол алдаатай хариу өөрөө. $x$ өсөхөд $f(x)$ ба энэ шулууны ялгавар $0$-д ойртохгүй.", "That is the wrong answer itself. As $x$ grows, the difference between $f(x)$ and this line does not approach $0$."),
                        w(ye(m, b), "copied", "Хүртвэрийн дундах коэффициентийг шууд авчээ. Хуваалтыг бүтнээр нь хийх ёстой.", "The middle coefficient of the numerator was copied. The division must be done in full."),
                        w(ye(m, b - m * p), "sign", f"Хуваахдаа тэмдэг алджээ. Хуваарь $x = {p}$ үед тэг болно.", f"A sign was lost in the division. The denominator is zero at $x = {p}$.")],
             (f"Хуваавал ${dv}$. $x$ хязгааргүй өсөхөд сүүлийн бутархай $0$-д ойртох тул асимптот нь $y = {po(m, k)}$.", f"Division gives ${dv}$. As $x$ grows without bound the last fraction approaches $0$, so the asymptote is $y = {po(m, k)}$."),
             ("Хуваалтын ногдворт тогтмол гишүүн бас гарна.", "The quotient of the division also has a constant term."), [f"Eq(limit(({pv(*t)})/(x - ({p})) - ({pv(m, k)}), x, oo), 0)"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Бүрэн график", "The full graph"),
          ("Огтлолцлын цэг, асимптот, цоорхой, тэмдгийг нэгтгээрэй. Зурагт тасархай шугам нь асимптот.", "Put intercepts, asymptotes, holes and signs together. In the figures dashed lines are asymptotes."),
          ("Томьёо ба графикийн аль нэгээс нөгөөг нь сэргээж, буруу зургийг илрүүлэх.", "Go from a formula to its graph and back, and find what is wrong in a sketch."),
          ("$x$ тэнхлэгтэй огтлолцох цэг хүртвэрээс, босоо асимптот хуваариас, хоёр үзүүр зэргээс гарна.", "Points on the $x$-axis come from the numerator, vertical asymptotes from the denominator, and the two ends from the degrees."))


@F_.kind("figure", 3, [(12, 1, -2, 3, (1, 2, 1)), (3, 0, -3, 2, (2, 1, 1)), (16, -1, -4, 2, (1, 1, 2))])
def _(a, z, p, q, e):
    f = a * (x - z) ** e[0] / ((x - p) ** e[1] * (x - q) ** e[2])
    g = fn(f)
    for v, k in zip((z, p, q), e):
        assert (g(v - .01) * g(v + .01) < 0) == (k == 1)
    A_ = lambda i, j, h: f"$k = {i},\\ m = {j},\\ n = {h}$"
    form = F(f"a{fa(z)}^k", f"{fa(p)}^m{fa(q)}^n")
    ask = [(f"$x = {z}$ үед график $x$ тэнхлэгийг огтолж байна уу, шүргээд буцаж байна уу?", f"Does the graph cross the $x$-axis at $x = {z}$, or only touch it?"),
           *[(f"$x = {v}$ асимптотын хоёр талд график нэг зүгт явж байна уу?", f"Does the graph go the same way on both sides of $x = {v}$?") for v in (p, q)]]
    wr = [w(A_(*[3 - v if i == j else v for j, v in enumerate(e)]), "parity", *ask[i]) for i in range(3)]
    way = lambda s: ("нэг зүгт", "the same way") if s == 2 else ("эсрэг зүгт", "opposite ways")
    tch = ("тэнхлэгийг шүргээд буцна", "touches the axis and turns back") if e[0] == 2 else ("тэнхлэгийг огтолно", "crosses the axis")
    return P(f"Зурагт $f(x) = {form}$ функцийн графикийг харуулав. $a \\ne 0$ бөгөөд $k$, $m$, $n$ тус бүр $1$ эсвэл $2$. $k$, $m$, $n$-ийг олоорой.",
             f"The figure shows the graph of $f(x) = {form}$, where $a \\ne 0$ and each of $k$, $m$, $n$ is $1$ or $2$. Find $k$, $m$ and $n$.",
             A_(*e), wr, (f"$x = {z}$ үед график {tch[0]}: $k = {e[0]}$. $x = {p}$-ийн хоёр талд график {way(e[1])[0]} явна: $m = {e[1]}$. $x = {q}$-ийн хоёр талд {way(e[2])[0]} явна: $n = {e[2]}$.", f"At $x = {z}$ the graph {tch[1]}: $k = {e[0]}$. On the two sides of $x = {p}$ it goes {way(e[1])[1]}: $m = {e[1]}$. On the two sides of $x = {q}$ it goes {way(e[2])[1]}: $n = {e[2]}$."),
             ("Тэгш зэрэг тэмдгийг солихгүй, сондгой зэрэг солино.", "An even power keeps the sign and an odd power changes it."),
             [f"({f}).subs(x, {v} - Rational(1,100))*({f}).subs(x, {v} + Rational(1,100)) {'>' if s == 2 else '<'} 0" for v, s in zip((z, p, q), e)],
             fig=plane(paths=branches(g, [p, q], G6, G6), verticals=[dict(x=v, dashed=True) for v in (p, q)]))


@F_.kind("figure", 2, [
    ((((2, -4), (1, -1), "Энэ функц $x = 2$ үед тэг болно. Графикийн огтлолцлын цэгийг хараарай.", "This function is zero at $x = 2$. Look at where the graph meets the $x$-axis."), ((2, 4), (1, 1), "Энэ функцийн босоо асимптот $x = -1$.", "The vertical asymptote of this function is $x = -1$."), ((2, 4), (1, -1), "", ""), ((1, 2), (1, -1), "Энэ функцийн хэвтээ асимптот $y = 1$.", "The horizontal asymptote of this function is $y = 1$.")), 3),
    ((((4,), (1, 0, -4), "", ""), ((4,), (1, 0, 4), "Энэ функцийн хуваарь тэг болохгүй тул босоо асимптот байхгүй.", "The denominator of this function is never zero, so it has no vertical asymptote."), ((-4,), (1, 0, -4), "Энэ функцийн утга $x = 0$ үед эерэг.", "This function is positive at $x = 0$."), ((4, 0), (1, 0, -4), "Энэ функцийн график координатын эхийг дайрна.", "The graph of this function passes through the origin.")), 1),
    ((((1, 0, -4), (1, 0, -1), "Энэ функцийн босоо асимптотууд $x = -1$ ба $x = 1$.", "The vertical asymptotes of this function are $x = -1$ and $x = 1$."), ((1, 0, -1), (1, 0, 4), "Энэ функц босоо асимптотгүй.", "This function has no vertical asymptote."), ((1, 0, 1), (1, 0, -4), "Энэ функц хэзээ ч тэг болохгүй, график нь $x$ тэнхлэгтэй огтлолцохгүй.", "This function is never zero, so its graph does not meet the $x$-axis."), ((1, 0, -1), (1, 0, -4), "", "")), 4)])
def _(fs, r):
    def feat(t, d):
        e = pv(*t) / pv(*d)
        real = lambda c: tuple(sorted(v for v in sp.solve(pv(*c), x) if v.is_real)) if len(c) > 1 else ()
        return real(t), real(d), sp.limit(e, x, sp.oo), e.subs(x, 0)
    t, d = fs[r - 1][:2]
    zeros, va, L, y0 = feat(t, d)
    assert all(feat(*u[:2]) != feat(t, d) for i, u in enumerate(fs) if i + 1 != r)
    T = lambda a, b: table([a, b], [[f"${i + 1}$", f"$y = {fr(u[0], u[1])}$"] for i, u in enumerate(fs)])
    zt = (f"$x$ тэнхлэгтэй {xs(*zeros)} үед огтлолцоно.", f"The graph meets the $x$-axis at {xs(*zeros)}.") if zeros else ("$x$ тэнхлэгтэй огтлолцохгүй.", "The graph does not meet the $x$-axis.")
    return P(f"Зурагт хүснэгтийн нэг функцийн графикийг харуулав. Тэр функцийн дугаарыг бичээрэй.{T('дугаар', 'функц')}", f"The figure shows the graph of one function from the table. Write the number of that function.{T('number', 'function')}",
             n(r), [w(n(i + 1), "feature", u[2], u[3]) for i, u in enumerate(fs) if i + 1 != r],
             (f"Босоо асимптот: {xs(*va)}. Хэвтээ асимптот: $y = {rat(L)}$. {zt[0]} $f(0) = {rat(y0)}$. Энэ бүхэн ${r}$ дугаартай функцэд таарна.", f"Vertical asymptotes: {xs(*va)}. Horizontal asymptote: $y = {rat(L)}$. {zt[1]} $f(0) = {rat(y0)}$. All of this fits function number ${r}$."),
             ("Графикаас асимптот ба огтлолцлын цэгийг уншаад, мөр бүртэй тулгаарай.", "Read the asymptotes and the intercepts, then test each row."), [f"Eq(({pv(*t)}/({pv(*d)})).subs(x, 0), {S(y0)})", f"Eq(limit(({pv(*t)})/({pv(*d)}), x, oo), {S(L)})"],
             fig=rgraph(list(t), list(d), G6, G6, slant=(0, L)))


@F_.kind("figure", 2, [((2, -4), (1, 1), G6), ((4, 4), (1, -2), G8), ((-3, 9), (1, 1), G8)])
def _(t, d, g):
    z, v, L = -Q(t[1], t[0]), -Q(d[1]), Q(t[0], d[0])
    A_ = lambda a, b: f"$x = {rat(a)},\\ y = {rat(b)}$"
    return P("Зурагт $f$ рационал функцийн график ба асимптотуудыг харуулав. $y = \\frac{1}{f(x)}$ функцийн графикийн босоо ба хэвтээ асимптотын тэгшитгэлийг бичээрэй.", "The figure shows the graph of the rational function $f$ and its asymptotes. Write the equations of the vertical and the horizontal asymptote of the graph of $y = \\frac{1}{f(x)}$.",
             A_(z, 1 / L), [w(A_(v, L), "of-f", "Энэ нь $f$-ийн өөрийнх нь асимптотууд.", "Those are the asymptotes of $f$ itself."),
                            w(A_(v, 1 / L), "vertical-of-f", "Хэвтээ асимптот зөв. Харин $\\frac{1}{f(x)}$ нь $f(x) = 0$ байх газар босоо асимптоттой.", "The horizontal asymptote is right. But $\\frac{1}{f(x)}$ has a vertical asymptote where $f(x) = 0$."),
                            w(A_(z, L), "height-kept", "Босоо асимптот зөв. Харин хэвтээ асимптотын өндрийг бас урвуулах ёстой.", "The vertical asymptote is right. But the height of the horizontal one must also be turned into its reciprocal.")],
             (f"$x = {rat(z)}$ үед $f(x) = 0$ тул тэнд босоо асимптот гарна. $f(x)$ хоёр үзүүртээ ${rat(L)}$ тоонд ойртох тул $\\frac{{1}}{{f(x)}}$ нь ${rat(1 / L)}$ тоонд ойртоно.", f"$f(x) = 0$ at $x = {rat(z)}$, so there is a vertical asymptote there. At both ends $f(x)$ approaches ${rat(L)}$, so $\\frac{{1}}{{f(x)}}$ approaches ${rat(1 / L)}$."),
             ("$\\frac{1}{f(x)}$-ийн хуваарь хаана тэг болох вэ?", "Where is the denominator of $\\frac{1}{f(x)}$ equal to zero?"), [f"Eq(({pv(*t)}).subs(x, {S(z)}), 0)", f"Eq(limit(({pv(*d)})/({pv(*t)}), x, oo), {S(1 / L)})"],
             fig=rgraph(list(t), list(d), g, g, slant=(0, L)))


@F_.kind("multi-step", 3, [(2, 8, 3), (1, 5, 6), (1, -11, 12)])
def _(s, p, y0):
    c = -y0 * s * s
    b = Q(-s * s - c, p)
    z = sorted(sp.solve(x ** 2 + b * x + c, x))
    assert b.q == 1 and all(v.is_integer and abs(v) != s for v in z)
    f = (x ** 2 + b * x + c) / (x ** 2 - s * s)
    form = F("x^2 + bx + c", po(1, 0, -s * s))
    e1, e2 = f"f(0) = {F('c', -s * s)} = {y0}", f"x^2 + bx - {-c} = {po(1, 0, -s * s)}"
    return P(f"$f(x) = {form}$ функцийн график $y$ тэнхлэгийг ${pt(0, y0)}$ цэгт, хэвтээ асимптотоо $x = {p}$ үед огтолно. График $x$ тэнхлэгтэй $x$-ийн ямар утгуудад огтлолцох вэ? Хариуг $x = \\ldots$ хэлбэрээр бичээрэй.",
             f"The graph of $f(x) = {form}$ meets the $y$-axis at ${pt(0, y0)}$ and crosses its horizontal asymptote at $x = {p}$. For which values of $x$ does the graph meet the $x$-axis? Write them in the form $x = \\ldots$.",
             xs(*z), [w(xs(*[-v for v in z]), "sign-b", "$b$-ийн тэмдэг буруу байна. Асимптотоо огтлох нөхцөлийг дахин бодоорой.", "The sign of $b$ is wrong. Work out again the condition for crossing the asymptote."),
                      w(xs(-s, s), "denominator", "Энэ хоёр тоо хуваарийг тэг болгоно. Тэнд босоо асимптот байна.", "These two numbers make the denominator zero. There are vertical asymptotes there."),
                      w(xs(p), "asymptote-crossing", "Энэ цэгт график $x$ тэнхлэгтэй биш, $y = 1$ шулуунтай огтлолцоно.", "At this point the graph meets the line $y = 1$, not the $x$-axis.")],
             (f"${e1}$ тул $c = {c}$. Асимптот $y = 1$, иймд $x = {p}$ үед ${e2}$ биелнэ. Эндээс $b = {rat(b)}$. ${po(1, b, c)} = 0$ тэгшитгэлийн шийд {xs(*z)}.", f"${e1}$ gives $c = {c}$. The asymptote is $y = 1$, so ${e2}$ holds at $x = {p}$. This gives $b = {rat(b)}$. The solutions of ${po(1, b, c)} = 0$ are {xs(*z)}."),
             ("$f(0)$ нь $c$-г, асимптотоо огтлох цэг нь $b$-г өгнө.", "$f(0)$ gives $c$, and the point on the asymptote gives $b$."),
             [f"Eq(({f}).subs(x, 0), {y0})", f"Eq(({f}).subs(x, {p}), 1)", *[f"Eq(({f}).subs(x, {v}), 0)" for v in z]])


@F_.kind("find-the-mistake", 2, [((3, -3), (1, 2), (1, -1), (1, 2), "y = 3", "y = 1", "x = -2", "y = -3", ("Тулга", "Tulga")), ((2, 4), (1, 1), (2, 4), (1, -1), "x = -1", "x = 1", "y = 2", "x = -2", ("Марал", "Maral")), ((-1, 3), (1, 1), (1, -3), (1, 1), "y = -1", "y = 1", "x = -1", "y = 3", ("Билгүүн", "Bilguun"))])
def _(t, d, st, sd, a, drawn, ok, third, nm):
    m = lambda s: f"${s}$"
    hor = a.startswith("y")
    assert sp.solve(pv(*t), x) == sp.solve(pv(*st), x) and (Q(t[0], d[0]) != Q(st[0], sd[0])) == hor and (d != sd) == (not hor)
    val = a.split("= ")[1]
    return P(f"{nm[0]} $f(x) = {fr(t, d)}$ функцийн графикийг зурагт үзүүлсэн шиг зурж, асимптотуудыг тасархай шугамаар тэмдэглэжээ. $x$ тэнхлэгтэй огтлолцох цэг зөв, харин нэг асимптот буруу. Буруу зурсан асимптотын зөв тэгшитгэлийг бичээрэй.",
             f"{nm[1]} drew the graph of $f(x) = {fr(t, d)}$ as in the figure, with the asymptotes dashed. The point on the $x$-axis is right, but one asymptote is wrong. Write the correct equation of that asymptote.",
             m(a), [w(m(drawn), "as-drawn", "Энэ бол зурагт буруу зурсан асимптот өөрөө.", "That is the wrong asymptote exactly as drawn."),
                    w(m(ok), "right-one", "Энэ асимптот зөв зурагдсан. Нөгөөг нь шалгаарай.", "This asymptote is drawn correctly. Check the other one."),
                    w(m(third), "wrong-value", "Энэ тоо буруу. Босоо асимптот хуваарийн тэгээс, хэвтээ асимптот тэргүүлэх коэффициентүүдийн харьцаанаас гарна.", "This number is not right. The vertical asymptote comes from the zero of the denominator and the horizontal one from the ratio of the leading coefficients.")],
             ((f"Хүртвэр, хуваарийн зэрэг тэнцүү. Тэргүүлэх коэффициентүүдийн харьцаа ${val}$ тул хэвтээ асимптот ${a}$.", f"The degrees are equal. The ratio of the leading coefficients is ${val}$, so the horizontal asymptote is ${a}$.") if hor else
              (f"Хуваарь ${po(*d)}$ нь ${a}$ үед тэг болно. Иймд босоо асимптот ${a}$.", f"The denominator ${po(*d)}$ is zero at ${a}$. So the vertical asymptote is ${a}$.")),
             ("Томьёоноос хоёр асимптотыг олоод, зурагтай тулгаарай.", "Find both asymptotes from the formula and compare them with the figure."),
             [f"Eq(limit(({pv(*t)})/({pv(*d)}), x, oo), {val})" if hor else f"Eq(({pv(*d)}).subs(x, {val}), 0)"], fig=rgraph(list(st), list(sd), G6, G6, slant=(0, Q(st[0], sd[0]))))


@F_.kind("figure", 2, [((2, 2), (1, -3)), ((-1, -3), (2, -2)), ((3, -3), (-1, -1))])
def _(g, h):
    v, L, z = -Q(h[1], h[0]), Q(g[0], h[0]), -Q(g[1], g[0])
    A_ = lambda a, b: f"$x = {rat(a)},\\ y = {rat(b)}$"
    return P("Зурагт $g$ ба $h$ шугаман функцийн графикийг харуулав. $f(x) = \\frac{g(x)}{h(x)}$ функцийн графикийн босоо ба хэвтээ асимптотын тэгшитгэлийг бичээрэй.", "The figure shows the graphs of the linear functions $g$ and $h$. Write the equations of the vertical and the horizontal asymptote of the graph of $f(x) = \\frac{g(x)}{h(x)}$.",
             A_(v, L), [w(A_(z, L), "zero-of-g", "Босоо асимптот $g(x) = 0$ биш, $h(x) = 0$ байх газар гарна.", "The vertical asymptote is where $h(x) = 0$, not where $g(x) = 0$."),
                        w(A_(v, 1 / L), "upside-down", "Налалтуудын харьцааг урвуу авчээ. $g$ нь хүртвэрт байна.", "The ratio of the slopes is upside down. $g$ is in the numerator."),
                        w(A_(v, Q(g[1], h[1])), "intercepts", "$y$ тэнхлэгтэй огтлолцох өндрүүдийг хуваажээ. Тэр нь $f(0)$ болохоос хоёр үзүүрийн өндөр биш.", "The heights on the $y$-axis were divided. That gives $f(0)$, not the height at the two ends.")],
             (f"$x = {rat(v)}$ үед $h(x) = 0$, $g(x) \\ne 0$. $g$-ийн налалт ${rat(g[0])}$, $h$-ийн налалт ${rat(h[0])}$ тул хэвтээ асимптот $y = {rat(L)}$.", f"At $x = {rat(v)}$ we have $h(x) = 0$, $g(x) \\ne 0$. The slope of $g$ is ${rat(g[0])}$ and the slope of $h$ is ${rat(h[0])}$, so the horizontal asymptote is $y = {rat(L)}$."),
             ("$x$ маш их үед $\\frac{g(x)}{h(x)}$ нь налалтуудын харьцаанд ойртоно.", "For very large $x$ the fraction $\\frac{g(x)}{h(x)}$ approaches the ratio of the slopes."), [f"Eq(({pv(*h)}).subs(x, {S(v)}), 0)", f"Eq(limit(({pv(*g)})/({pv(*h)}), x, oo), {S(L)})", f"Ne(({pv(*g)}).subs(x, {S(v)}), 0)"],
             fig=plane(lines=[(*g, "g"), (*h, "h")]))


@F_.kind("reverse", 3, [((-2, 3), 1, "dduu", 2, (x + 5) * x * (x ** 2 + 1) / ((x + 2) ** 2 * (x - 3) ** 2)), ((-1, 4), -2, "uuud", 1, -2 * (x + 5) * (x ** 2 + 1) / ((x + 1) ** 2 * (x - 4))), ((-3, 2), 3, "dudd", 3, 3 * (x + 6) * x * (x - 5) / ((x + 3) * (x - 2) ** 2))])
def _(v, L, s, k, ex):
    f = fn(ex)
    p, q = v
    near = [f(p - 1e-4), f(p + 1e-4), f(q - 1e-4), f(q + 1e-4)]
    # the example has exactly the described behaviour and exactly k zeros
    assert all((a > 0) == (c == "u") and abs(a) > 100 for a, c in zip(near, s)) and sp.limit(ex, x, sp.oo) == L
    assert len(sp.real_roots(sp.Poly(sp.numer(sp.together(ex)), x))) == k
    sL = "u" if L > 0 else "d"
    ends = [(sL, s[0]), (s[1], s[2]), (s[3], sL)]
    assert sum(a != b for a, b in ends) == k
    W_ = {"u": ("дээш", "up"), "d": ("доош", "down")}
    T = lambda i: table([("тал", "side")[i], *[f"$x = {c}$, {(('зүүн', 'left'), ('баруун', 'right'))[j][i]}" for c in v for j in (0, 1)]], [[("график", "graph")[i], *[W_[c][i] for c in s]]])
    piece = [(f"$x < {p}$", ends[0]), (f"${p} < x < {q}$", ends[1]), (f"$x > {q}$", ends[2])]
    must = ", ".join(a for a, e in piece if e[0] != e[1])
    return P(f"$f$ рационал функцийн график зөвхөн $x = {p}$ ба $x = {q}$ босоо асимптоттой, хэвтээ асимптот нь $y = {L}$, цоорхойгүй. Хүснэгтэд асимптот бүрийн хоёр талд график хаашаа хязгааргүй явахыг бичив. График $x$ тэнхлэгтэй хамгийн багадаа хэдэн ерөнхий цэгтэй вэ?{T(0)}",
             f"The graph of the rational function $f$ has only the vertical asymptotes $x = {p}$ and $x = {q}$, the horizontal asymptote $y = {L}$ and no holes. The table shows which way the graph goes without bound on each side of the asymptotes. What is the least possible number of points where the graph meets the $x$-axis?{T(1)}",
             n(k), [w(n(k - 1), "one-less", "Нэг салааг орхижээ. Салаа бүрийн хоёр захын тэмдгийг жишээрэй.", "One branch was missed. Compare the signs at the two ends of every branch."),
                    w(n(k + 1), "one-more", "Нэгээр илүү тоолжээ. Салааны хоёр зах нэг тэмдэгтэй бол тэнхлэгтэй заавал огтлолцохгүй.", "That is one too many. A branch whose two ends have the same sign need not meet the axis."),
                    w(n(k + 2), "too-many", "Хэт олон байна. Тэмдэг асимптотыг давахад солигдвол тэнд график $x$ тэнхлэгтэй огтлолцохгүй.", "That is too many. Where the sign changes across an asymptote, the graph does not meet the $x$-axis.")],
             (f"Салааны хоёр зах эсрэг тэмдэгтэй бол тэр салаа $x$ тэнхлэгийг заавал огтолно. Ийм салаа байх завсар: {must}. Иймд хамгийн багадаа ${k}$.", f"A branch must cross the $x$-axis if its two ends have opposite signs. This happens on {must}. So the least number is ${k}$."),
             (f"График гурван салаатай. Хоёр үзүүрт $f$-ийн утга ${L}$ тоонд ойртоно.", f"The graph has three branches. Far away the values of $f$ approach ${L}$."), [f"Eq(limit({ex}, x, {p}, '-'), {'oo' if s[0] == 'u' else '-oo'})", f"Eq(limit({ex}, x, {q}, '+'), {'oo' if s[3] == 'u' else '-oo'})", f"Eq(limit({ex}, x, oo), {L})"])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Тэмдэг, тэнцэтгэл биш, шийдийн тоо", "Signs, inequalities and numbers of solutions"),
         ("Огтлолцлын цэг ба босоо асимптот тоон шулууныг завсруудад хуваана. Хэд хэдэн хэсэгтэй хариуг «эсвэл» гэж холбож бичнэ.", "Intercepts and vertical asymptotes cut the number line into intervals. Join the parts of an answer with “or”."),
         ("Рационал тэнцэтгэл бишийг график, хүснэгтээр бодож, шийдийн тоог олох.", "Solve rational inequalities from graphs and tables, and count solutions."),
         ("Завсар бүрд нэг тоо шалгана. Хуваарийг тэг болгодог тоо шийдэд хэзээ ч орохгүй.", "Test one number in each interval. A number that makes the denominator zero is never a solution."))


@G.kind("figure", 2, [
    ((1, 2, -3), (-2, 4), ">", ("x < -3", "1 < x < 2"), [(("-3 < x < 1", "x > 2"), "flip"), (("x < -3", "x > 1"), "only-p"), (("x < -3",), "part")], lambda t: t < -3 or 1 < t < 2),
    ((-1, 0, 4), (1, 4), "\\ge", ("x < -4", "-2 \\le x \\le 2"), [(("-4 < x \\le -2", "x \\ge 2"), "flip"), (("-2 \\le x \\le 2",), "only-p"), (("x \\le -4", "-2 \\le x \\le 2"), "zero-below")], lambda t: t < -4 or -2 < t < 2),
    ((1, -3, 0), (-1, -1), "\\le", ("-1 < x \\le 0", "x \\ge 3"), [(("x < -1", "0 \\le x \\le 3"), "flip"), (("0 \\le x \\le 3",), "only-p"), (("-1 \\le x \\le 0", "x \\ge 3"), "zero-below")], lambda t: -1 < t < 0 or t > 3)])
def _(p, q, s, ans, wr, truth):
    rel = ">" if s in (">", "\\ge") else "<"
    holds(pv(*p) / pv(*q), rel, truth)
    z, r = sorted(sp.solve(pv(*p), x)), sp.solve(pv(*q), x)[0]
    fb = {"flip": ("Энэ завсруудад харьцаа эсрэг тэмдэгтэй байна.", "On these intervals the quotient has the opposite sign."),
          "only-p": ("Зөвхөн $p(x)$-ийн тэмдгийг харжээ. $q(x)$-ийн тэмдэг ч нөлөөлнө.", "Only the sign of $p(x)$ was used. The sign of $q(x)$ matters as well."),
          "part": ("Шийд өөр завсартай. $p(x)$ ба $q(x)$ хоёулаа сөрөг байвал харьцаа ямар тэмдэгтэй вэ?", "There is another interval. What is the sign of the quotient when both $p(x)$ and $q(x)$ are negative?"),
          "zero-below": ("$q(x) = 0$ байх тоо шийдэд орохгүй. Тэнд хуваарь тэг.", "The number with $q(x) = 0$ is not a solution. The denominator is zero there.")}
    if s == ">":
        fb["part"] = ("Шийд өөр завсартай. $p(x)$ ба $q(x)$ ижил тэмдэгтэй байх бүх завсрыг олоорой.", "There is another interval. Find every interval where $p(x)$ and $q(x)$ have the same sign.")
    exp = f"\\frac{{p(x)}}{{q(x)}} {s} 0"
    want = ("ижил", "the same sign") if rel == ">" else ("эсрэг", "opposite signs")
    aa = un(*ans)
    zero = ("", "") if s == ">" else (" $p(x) = 0$ байх тоонууд бас шийд болно.", " The numbers with $p(x) = 0$ are solutions too.")
    cut = sorted([*z, r])
    return P(f"Зурагт $y = p(x)$ парабол, $y = q(x)$ шулууныг харуулав. ${exp}$ тэнцэтгэл бишийг бодоорой.", f"The figure shows the parabola $y = p(x)$ and the line $y = q(x)$. Solve the inequality ${exp}$.",
             aa, [(un(*v), t, fb[t]) for v, t in wr],
             (f"$p(x) = 0$ нь {xs(*z)} үед, $q(x) = 0$ нь {xs(r)} үед. $p(x)$ ба $q(x)$ {want[0]} тэмдэгтэй байх завсрыг авна.{zero[0]} Хариу: {aa[0]}.", f"$p(x) = 0$ at {xs(*z)} and $q(x) = 0$ at {xs(r)}. Take the intervals where $p(x)$ and $q(x)$ have {want[1]}.{zero[1]} The answer is {aa[1]}."),
             ("График $x$ тэнхлэгээс дээгүүр байвал утга эерэг, доогуур байвал сөрөг.", "A graph above the $x$-axis means a positive value, below it a negative one."),
             [f"(({pv(*p)})/({pv(*q)})).subs(x, {S(t)}) {'>' if truth(float(t)) == (rel == '>') else '<'} 0" for t in (-10, *[Q(a + b, 2) for a, b in zip(cut, cut[1:])], 10)],
             fig=plane(paths=curve(fn(pv(*p)), G6, G6), lines=[(*q, "q")]))


@G.kind("figure", 2, [
    ((2, -4), (1, 1), ("x < -1", "x > 0"), [(("x > 0",), "Зүүн салаа бүхэлдээ $y = -4$ шулуунаас дээгүүр байгааг орхижээ.", "The whole left branch lies above $y = -4$ and was missed."), (("-1 < x < 0",), "Энэ завсарт утга $f(0)$-ээс бага.", "On this interval the values are less than $f(0)$."), (("x > -1",), "Асимптотын яг баруун талд график доош явж, утга нь $f(0)$-ээс бага байна.", "Just to the right of the asymptote the graph goes down and the values are less than $f(0)$.")], lambda t: t < -1 or t > 0),
    ((-1, -2), (1, -2), ("0 < x < 2",), [(("x < 0", "x > 2"), "Энэ завсруудад утга $f(0)$-ээс бага.", "On these intervals the values are less than $f(0)$."), (("x < 2",), "$x < 0$ үед график $f(0)$-ийн өндрөөс доогуур байна.", "For $x < 0$ the graph lies below the height $f(0)$."), (("x > 0",), "Асимптотын баруун талын салаа $f(0)$-ийн өндрөөс доогуур байна.", "The branch to the right of the asymptote lies below the height $f(0)$.")], lambda t: 0 < t < 2),
    ((8,), (1, 0, -4), ("x < -2", "x > 2"), [(("x > 2",), "График $y$ тэнхлэгийн хувьд тэгш хэмтэй. Зүүн салааг орхижээ.", "The graph is symmetric about the $y$-axis. The left branch was missed."), (("-2 < x < 2",), "Дунд салаа $f(0)$-ийн өндрөөс дээш гарахгүй.", "The middle branch never rises above the height $f(0)$."), (("x < 0", "x > 0"), "Дунд салаанд $x \\ne 0$ үед утга $f(0)$-ээс бага.", "On the middle branch the values for $x \\ne 0$ are less than $f(0)$.")], lambda t: abs(t) > 2)])
def _(t, d, ans, wr, truth):
    f = pv(*t) / pv(*d)
    y0 = f.subs(x, 0)
    e = sp.together(f - y0)
    holds(e, ">", truth)
    assert y0.is_integer
    aa = un(*ans)
    va = sorted(sp.solve(pv(*d), x))
    return P("Зурагт $f$ рационал функцийн график ба асимптотуудыг харуулав. $f(x) > f(0)$ тэнцэтгэл бишийг бодоорой.", "The figure shows the graph of the rational function $f$ and its asymptotes. Solve the inequality $f(x) > f(0)$.",
             aa, [w(un(*v), "branch", a, b) for v, a, b in wr],
             (f"Графикаас $f(0) = {y0}$. Графикийн $y = {y0}$ шулуунаас дээгүүр байгаа хэсгийг авна. {xs(*va)} үед функц утгагүй. Хариу: {aa[0]}.", f"From the graph $f(0) = {y0}$. Take the parts of the graph above the line $y = {y0}$. The function is undefined at {xs(*va)}. The answer is {aa[1]}."),
             ("$f(0)$-ийн өндөрт хэвтээ шулуун төсөөлөөд, салаа бүрийг түүнтэй жишээрэй.", "Imagine a horizontal line at the height $f(0)$ and compare each branch with it."),
             [f"({e}).subs(x, {S(v)}) {'>' if truth(v) else '<'} 0" for v in (Q(-3), Q(-3, 2), Q(-1, 2), Q(1, 2), Q(3, 2), Q(3))], fig=rgraph(list(t), list(d), G6, G6, slant=(0, sp.limit(f, x, sp.oo))))


@G.kind("figure", 3, [((1, 0, -3), 1), ((-1, 4, 0), 3), ((1, 2, 0), 1)])
def _(c, h):
    p = pv(*c)
    vx = -Q(c[1], 2 * c[0])
    k1, k2 = p.subs(x, vx), p.subs(x, h)
    cnt = lambda k: len({v for v in sp.solve(p - k, x) if v.is_real and v != h})
    assert vx.q == 1 and cnt(0) == 2 and [k for k in range(-8, 9) if cnt(k) == 1] == sorted((k1, k2))
    K = lambda *v: xs(*v, name="k")
    return P("$f$ рационал функцийн график нь зурагт үзүүлсэн, нэг цэг нь дутуу парабол. $f(x) = k$ тэгшитгэл яг нэг шийдтэй байх $k$-ийн бүх утгыг олоорой.", "The graph of the rational function $f$ is the parabola in the figure with one point missing. Find all values of $k$ for which the equation $f(x) = k$ has exactly one solution.",
             K(k1, k2), [w(K(k1), "hole-missed", "Цоорхойг мартжээ. Цоорхойн өндөрт хэвтээ шулуун графиктай хоёр биш, нэг цэгт огтлолцоно.", "The hole was forgotten. At the height of the hole a horizontal line meets the graph once, not twice."),
                         w(K(k2), "vertex-missed", "Параболын оройг мартжээ. Тэр өндөрт бас ганц шийд гарна.", "The vertex was forgotten. There is one solution at that height too."),
                         w(K(0), "two-solutions", "$y = 0$ шулуун, өөрөөр хэлбэл $x$ тэнхлэг графиктай хоёр цэгт огтлолцоно.", "The line $y = 0$, that is the $x$-axis, meets the graph at two points.")],
             (f"$y = k$ шулуун параболын оройг $k = {rat(k1)}$ үед дайрна. $k = {rat(k2)}$ үед шулуун цоорхойгоор дайрах тул хоёр цэгийн нэг нь алга. $k$-ийн бусад утганд шийдийн тоо $0$ эсвэл $2$.", f"The line $y = k$ passes through the vertex for $k = {rat(k1)}$. For $k = {rat(k2)}$ it passes through the hole, so one of the two points is missing. For other $k$ the number of solutions is $0$ or $2$."),
             ("Хэвтээ шулууныг дээш, доош хөдөлгөөрэй. Цоорхойн өндөрт юу болох вэ?", "Move a horizontal line up and down. What happens at the height of the hole?"),
             [f"Eq(discriminant({p} - ({S(k1)}), x), 0)", f"Eq(({p}).subs(x, {h}), {k2})"], fig=plane(paths=curve(fn(p), G6, G6), open=[(h, float(k2))]))


@G.kind("multi-step", 3, [((1, 2), 2), ((1, 6), 3), ((2, 10), -2)])
def _(l, h):
    m, b = l
    top = sp.Poly(sp.expand(pv(*l) * (x - h)), x).all_coeffs()
    y = pv(*l).subs(x, h)
    k = Q(y, h)
    K = lambda *v: xs(*v, name="k")
    assert k != m and k.q == 1
    for j in range(-40, 41):  # the common points for every k in steps of 1/4
        kk = Q(j, 4)
        pts = [] if kk == m else [v for v in sp.solve(pv(*l) - kk * x, x) if v != h]
        assert (pts == []) == (kk in (m, k))
    f = fr(top, (1, -h))
    hy = f"{y} = {h}k"
    return P(f"$f(x) = {f}$ функцийн график ба $y = kx$ шулуун нэг ч ерөнхий цэггүй байх $k$-ийн бүх утгыг олоорой.", f"Find all values of $k$ for which the graph of $f(x) = {f}$ and the line $y = kx$ have no point in common.",
             K(m, k), [w(K(m), "hole-missed", "Зөвхөн параллел үеийг авчээ. Шулуун цоорхойгоор дайрвал бас ерөнхий цэггүй.", "Only the parallel case was used. A line through the hole has no common point either."),
                       w(K(k), "parallel-missed", "Зөвхөн цоорхойгоор дайрах үеийг авчээ. Параллел шулуун бас ерөнхий цэггүй.", "Only the line through the hole was used. A parallel line has no common point either."),
                       w(K(m, y), "height-as-slope", f"Цоорхойн өндөр ${y}$ нь налалт биш. Координатын эх ба цоорхойг дайрсан шулууны налалтыг олоорой.", f"The height ${y}$ of the hole is not a slope. Find the slope of the line through the origin and the hole.")],
             (f"$f(x) = {po(m, b)}$, $x \\ne {h}$, цоорхой нь ${pt(h, y)}$. $k = {m}$ үед шулуунууд параллел. Бусад үед нэг цэгт огтлолцоно. Тэр цэг цоорхой байхын тулд ${hy}$, $k = {rat(k)}$.", f"$f(x) = {po(m, b)}$, $x \\ne {h}$, with the hole ${pt(h, y)}$. For $k = {m}$ the lines are parallel. Otherwise they meet at one point. That point is the hole if ${hy}$, so $k = {rat(k)}$."),
             ("Хураангуй функцийн график ямар шугам вэ? Аль цэг нь дутуу вэ?", "What line is the graph of the reduced function? Which point is missing?"), [f"Eq(({pv(*l)}).subs(x, {h}), {k}*({h}))", f"Eq(expand({pv(*l)} - {m}*x), {b})"])


@G.kind("figure", 3, [
    ("even", (x ** 2 - 16) / (x ** 2 - 4), 2, "<", ("-4 < x < -2", "2 < x < 4"), [("2 < x < 4",), ("-2 < x < 2",), ("x < -4", "x > 4")], lambda t: 2 < abs(t) < 4),
    ("odd", 4 * x / (x ** 2 - 9), 3, "<", ("x < -3", "0 < x < 3"), [("0 < x < 3",), ("-3 < x < 3",), ("-3 < x < 0", "x > 3")], lambda t: t < -3 or 0 < t < 3),
    ("odd", (x ** 3 - 16 * x) / (4 * (x ** 2 - 4)), 2, ">", ("-4 < x < -2", "0 < x < 2", "x > 4"), [("0 < x < 2", "x > 4"), ("x < -4", "-2 < x < 2", "x > 4"), ("x < -4", "-2 < x < 0", "2 < x < 4")], lambda t: -4 < t < -2 or 0 < t < 2 or t > 4)])
def _(par_, f, pole, s, ans, wr, truth):
    holds(f, s, truth)
    even = par_ == "even"
    assert sp.simplify(f.subs(x, -x) - (f if even else -f)) == 0
    nm = ("тэгш", "even") if even else ("сондгой", "odd")
    aa = un(*ans)
    fb = [w(un(*wr[0]), "right-half", "Зөвхөн зурсан хэсгийг авчээ. $x < 0$ хэсгийг тэгш хэмээр нөхөөрэй.", "Only the drawn part was used. Complete the part $x < 0$ by symmetry."),
          w(un(*wr[1]), "wrong-part", f"Зурагт $0 < x < {pole}$ үед график $x$ тэнхлэгээс дээгүүр байна.", f"In the figure the graph is above the $x$-axis for $0 < x < {pole}$.") if even else
          w(un(*wr[1]), "wrong-symmetry", "Функцийг тэгш гэж үзжээ. Сондгой функцийн утга $x$ ба $-x$ үед эсрэг тэмдэгтэй.", "The function was treated as even. The values of an odd function at $x$ and $-x$ have opposite signs."),
          w(un(*wr[2]), "flip", "Эсрэг тэмдэгтэй завсруудыг авчээ. Нэг цэгийг шалгаарай.", "These are the intervals with the other sign. Test one point.")]
    sym = (("$f(-x) = f(x)$ тул $x$ ба $-x$ үед тэмдэг ижил.", "Since $f(-x) = f(x)$, the sign is the same at $x$ and $-x$.") if even else ("$f(-x) = -f(x)$ тул $x$ ба $-x$ үед тэмдэг эсрэг.", "Since $f(-x) = -f(x)$, the signs at $x$ and $-x$ are opposite."))
    return P(f"$f$ нь {nm[0]} рационал функц. Зурагт графикийн $x \\ge 0$ байх хэсгийг харуулав. $f(x) {s} 0$ тэнцэтгэл бишийг $x$-ийн сөрөг утгыг оролцуулан бодоорой.", f"$f$ is an {nm[1]} rational function. The figure shows the part of its graph with $x \\ge 0$. Solve the inequality $f(x) {s} 0$, negative values of $x$ included.",
             aa, fb, (f"Зургаас $x > 0$ үеийн тэмдгийг уншина. {sym[0]} Хариу: {aa[0]}.", f"Read the signs for $x > 0$ from the figure. {sym[1]} The answer is {aa[1]}."),
             ("Тэгш ба сондгой функцийн график ямар тэгш хэмтэй вэ?", "What symmetry do the graphs of even and odd functions have?"),
             [f"({f}).subs(x, {S(v)}) {'>' if truth(v) == (s == '>') else '<'} 0" for v in (Q(-5), Q(-7, 2), Q(-5, 2), Q(-1), Q(1), Q(5, 2), Q(7, 2), Q(5))], fig=plane(paths=branches(fn(f), [pole], (0, 6), G6), verticals=[dict(x=pole, dashed=True)]))


@G.kind("multi-step", 3, [(3, 7, -2, "\\le"), (2, -5, 3, "\\le"), (-1, 5, -6, "<")])
def _(h, z, v, s):
    top = sp.Poly((x - h) * (x - z), x).all_coeffs()
    bot = sp.Poly((x - h) * (x - v), x).all_coeffs()
    f = pv(*top) / pv(*bot)
    ok = [t for t in range(-60, 61) if t not in (h, v) and (f.subs(x, t) < 0 or (f.subs(x, t) == 0 and s == "\\le"))]
    k = len(ok)
    lo, hi = min(v, z), max(v, z)
    itv = f"{lo} < x {s} {hi}" if v < z else f"{lo} {s} x < {hi}"
    fac = F(fa(h) + fa(z), fa(h) + fa(v))
    return P(f"${fr(top, bot)} {s} 0$ тэнцэтгэл биш хэдэн бүхэл тоон шийдтэй вэ?", f"How many integer solutions does the inequality ${fr(top, bot)} {s} 0$ have?",
             n(k), [w(n(k + 1), "hole-counted", f"$x = {h}$ тоог бас тоолжээ. Энэ тоо анхны бутархайн хуваарийг тэг болгоно.", f"The number $x = {h}$ was counted too. It makes the original denominator zero."),
                    w(n(k + 2), "both-counted", f"Хуваарийг тэг болгодог ${h}$ ба ${v}$ хоёр тоог хоёуланг нь тоолжээ.", f"Both numbers that make the denominator zero, ${h}$ and ${v}$, were counted."),
                    w(n(k - 1), "one-less", "Нэг шийдийг орхижээ. Бүхэл тоонуудыг нэг бүрчлэн бичээрэй.", "One solution was left out. List the integers one by one.")],
             (f"${fac}$ бутархайг хураахад ${F(xm(z), xm(v))} {s} 0$, эндээс ${itv}$. $x = {h}$ мужид орохгүй. Үлдсэн бүхэл тоо ${k}$.", f"Cancelling in ${fac}$ gives ${F(xm(z), xm(v))} {s} 0$, so ${itv}$. The number $x = {h}$ is not in the domain. This leaves ${k}$ integers."),
             ("Хураахаасаа өмнө мужаас хасагдах тоонуудыг бичээрэй.", "Write down the excluded numbers before you cancel."), [f"Eq({len([t for t in range(lo, hi + 1) if t != h])} - {1 if s != '<' else 2}, {k})", f"({f}).subs(x, {ok[0]}) <= 0", f"({f}).subs(x, {ok[-1]}) <= 0", f"Eq(({pv(*bot)}).subs(x, {h}), 0)"])


@G.kind("find-the-mistake", 3, [
    ("\\frac{x + 3}{(x - 1)^2(x - 4)}", (x + 3) / ((x - 1) ** 2 * (x - 4)), (-3, 1, 4), "<", ("-3 < x < 1", "1 < x < 4"), [("x < -3", "1 < x < 4"), ("-3 < x < 4",), ("x < -3", "x > 4")], ("Анужин", "Anujin"), 1),
    ("\\frac{(x - 2)^2}{(x + 1)(x - 5)}", (x - 2) ** 2 / ((x + 1) * (x - 5)), (-1, 2, 5), "<", ("-1 < x < 2", "2 < x < 5"), [("x < -1", "2 < x < 5"), ("-1 < x < 5",), ("x < -1", "x > 5")], ("Тэнүүн", "Tenuun"), 2),
    ("\\frac{x + 4}{x(x - 3)^2}", (x + 4) / (x * (x - 3) ** 2), (-4, 0, 3), ">", ("x < -4", "0 < x < 3", "x > 3"), [("-4 < x < 0", "x > 3"), ("x < -4", "x > 0"), ("-4 < x < 0",)], ("Оргил", "Orgil"), 3)])
def _(t, f, v, s, ans, wr, nm, dq):
    pts = [v[0] - 1, Q(v[0] + v[1], 2), Q(v[1] + v[2], 2), v[2] + 1]
    true = [f.subs(x, p) > 0 for p in pts]
    pupil = [False, True, False, True]
    assert true[-1] and pupil != true
    hd = [f"$x < {v[0]}$", f"${v[0]} < x < {v[1]}$", f"${v[1]} < x < {v[2]}$", f"$x > {v[2]}$"]
    T = lambda a, b: table([a, *hd], [[b, *["$+$" if q else "$-$" for q in pupil]]])
    iv = list(zip((-99, *v), (*v, 99)))
    holds(f, s, lambda q: any(a < q < b for (a, b), g in zip(iv, true) if g == (s == ">")))
    aa = un(*ans)
    sgn = ", ".join("$+$" if q else "$-$" for q in true)
    at = ("$f(x) = 0$", "$f(x) = 0$") if dq == 2 else ("$f$ утгагүй", "$f$ is undefined")
    return P(f"$f(x) = {t}$. {nm[0]} хамгийн баруун завсрын тэмдгийг зөв олоод, зүүн тийш завсар бүрд тэмдгийг ээлжлүүлэн сольж хүснэгт бөглөжээ. Хүснэгт буруу болсон. $f(x) {s} 0$ тэнцэтгэл бишийг зөв бодоорой.{T('завсар', 'тэмдэг')}",
             f"$f(x) = {t}$. {nm[1]} found the sign on the interval at the far right correctly and then changed the sign at every step to the left. The table came out wrong. Solve the inequality $f(x) {s} 0$ correctly.{T('interval', 'sign')}",
             aa, [w(un(*wr[0]), "alternating", "Энэ нь буруу хүснэгтээс гарсан хариу. Квадрат үржигдэхүүн дээр тэмдэг солигдохгүй.", "That comes from the wrong table. The sign does not change at a squared factor."),
                  w(un(*wr[1]), "point-included", f"$x = {dq}$ тоог бас оруулжээ. Тэнд {at[0]} тул шийд биш.", f"This contains $x = {dq}$. It is not a solution, because there {at[1]}."),
                  w(un(*wr[2]), "other-sign", "Энд $f$ эсрэг тэмдэгтэй. Нэг тоо орлуулж шалгаарай.", "Here $f$ has the opposite sign. Test one number.")],
             (f"Квадрат үржигдэхүүн $x = {dq}$ дээр тэмдгээ солихгүй. Зөв тэмдгүүд зүүнээс баруун тийш: {sgn}. Хариу: {aa[0]}.", f"The squared factor does not change its sign at $x = {dq}$. The correct signs from left to right are {sgn}. The answer is {aa[1]}."),
             ("Завсар бүрээс нэг тоо авч тэмдгийг тусад нь шалгаарай.", "Take one number from each interval and check each sign separately."), [f"({f}).subs(x, {S(p)}) {'>' if q else '<'} 0" for p, q in zip(pts, true)])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Загвар ба алдаа", "Models and mistakes"),
         ("Асимптот, огтлолцлын цэг, хамгийн бага утга нь бодит байдалд юуг илтгэхийг бодоорой.", "Think about what an asymptote, an intercept or a least value means in the story."),
         ("Рационал загварын графикийн шинжийг бодит нөхцөлтэй холбож, шинжилгээний алдааг олох.", "Connect the features of a rational model with a real situation, and find a mistake in an analysis."),
         ("Эхлээд тогтмол тоонуудыг олоод, дараа нь асуултад хэрэгтэй утгыг бодно.", "Find the constants first, then work out the value that is asked for."))


@H.kind("modelling", 2, [(16, 2, 3, 5), (100, 5, 2, 12), (36, 3, 2, 7)])
def _(b, t, c, X):
    a, u, pk = Q(c * (t * t + b), t), Q(b, t), sp.sqrt(b)
    e = a * x / (x ** 2 + b)
    assert e.subs(x, u) == c and u > X and a.q == 1 and u != t and all(e.subs(x, Q(i, 4)) <= 5 for i in range(200))
    hr = lambda v: (f"${rat(v)}$ цаг", f"${rat(v)}$ hours")
    f = F("at", f"t^2 + {b}")
    eq = f"{rat(a)}t = {c}(t^2 + {b})"
    return P(f"Эм уугаад $t$ цагийн дараа цусан дахь эмийн агууламж $C(t) = {f}$ мг/л байна. Зурагт эхний ${X}$ цагийн графикийг харуулав. $t = {t}$ үеийн агууламж дахин яг давтагдах хүртэл эм уусан мөчөөс хойш нийт хэдэн цаг өнгөрөх вэ?",
             f"The concentration of a medicine in the blood $t$ hours after it is taken is $C(t) = {f}$ mg/L. The figure shows the graph for the first ${X}$ hours. How many hours after the medicine was taken is the concentration again exactly the same as at $t = {t}$?",
             hr(u), [w(hr(2 * pk - t), "symmetric", "График оргилынхоо хоёр талд тэгш хэмтэй биш. Агууламж өссөнөөсөө удаан буурна.", "The graph is not symmetric about its highest point. The concentration falls more slowly than it rose."),
                     w(hr(b), "constant", "Энэ нь томьёоны тогтмол тоо. $C(t)$-г мэдэгдэж буй утгатай тэнцүүлж бодоорой.", "That is the constant in the formula. Set $C(t)$ equal to the known value and solve."),
                     w(hr(pk), "peak", "Энэ үед агууламж хамгийн их байна.", "That is when the concentration is greatest.")],
             (f"Зургаас $C({t}) = {c}$ тул $a = {rat(a)}$. ${eq}$ тэгшитгэл $t = {t}$ ба $t = {rat(u)}$ гэсэн хоёр шийдтэй.", f"From the figure $C({t}) = {c}$, so $a = {rat(a)}$. The equation ${eq}$ has the two solutions $t = {t}$ and $t = {rat(u)}$."),
             (f"$t = {t}$ үеийн утгыг графикаас уншаад, $C(t)$-г түүнтэй тэнцүүлээрэй.", f"Read the value at $t = {t}$ from the graph and set $C(t)$ equal to it."), [f"Eq(({e}).subs(x, {t}), ({e}).subs(x, {S(u)}))", f"Eq(({e}).subs(x, {t}), {c})"],
             fig=plane(x=(0, X), y=(0, 5), paths=curve(fn(e), (0, X), (0, 5)), points=[(t, c)], xLabel="t", yLabel="C"))


@H.kind("modelling", 2, [(50, 75), (50, 80), (50, 90)])
def _(p, q):
    f = lambda t: Q(t, 100 - t)
    r = (f(q) - f(p)) / f(p)
    km = lambda v: ("" if v == 1 else rat(v)) + "k"
    c = "\\frac{kp}{100 - p}"
    return P(f"Үйлдвэр утаан дахь тоосныхоо $p$ хувийг шүүх зардлыг $C(p) = {c}$ загвараар тооцдог, $k > 0$. Шүүлтийг ${p}\\%$-иас ${q}\\%$-д хүргэх нэмэлт зардал нь $0\\%$-иас ${p}\\%$-д хүргэх зардлаас хэд дахин их вэ?",
             f"A factory uses the model $C(p) = {c}$, $k > 0$, for the cost of removing $p$ percent of the dust from its smoke. How many times as great as the cost of going from $0\\%$ to ${p}\\%$ is the extra cost of going from ${p}\\%$ to ${q}\\%$?",
             n(r), [w(n(f(q) / f(p)), "total", f"Энэ нь ${q}\\%$-д хүргэх нийт зардлын харьцаа. Эхний ${p}\\%$-ийн зардлыг хасах ёстой.", f"That compares the whole cost of reaching ${q}\\%$. The cost of the first ${p}\\%$ must be subtracted."),
                    w(n(Q(q, p)), "percent-ratio", "Зардал хувьтай шууд пропорционал биш. Хуваарь мөн өөрчлөгдөнө.", "The cost is not proportional to the percentage. The denominator changes as well."),
                    w(n(Q(q - p, p)), "percent-ratio", "Хувийн нэмэгдлүүдийг жишсэн байна. Зардлуудыг жишнэ.", "This compares the increases in percent. Compare the costs.")],
             (f"$C({p}) = {km(f(p))}$, $C({q}) = {km(f(q))}$. Нэмэлт зардал ${km(f(q))} - {km(f(p))} = {km(f(q) - f(p))}$, өөрөөр хэлбэл ${rat(r)}$ дахин их.", f"$C({p}) = {km(f(p))}$ and $C({q}) = {km(f(q))}$. The extra cost is ${km(f(q))} - {km(f(p))} = {km(f(q) - f(p))}$, which is ${rat(r)}$ times as much."),
             ("Хоёр зардлыг $k$-ээр илэрхийлээрэй.", "Write the two costs in terms of $k$."), [f"Eq((Rational({q}, {100 - q}) - Rational({p}, {100 - p}))/Rational({p}, {100 - p}), {r})"])


@H.kind("figure", 2, [(72, 6), (50, 5), (98, 7)])
def _(area, m):
    L = lambda t: 2 * t + area / t
    v = Q(area, m)
    assert 2 * m * m == area and all(L(t / 100) >= L(m) for t in range(50, 3000))
    M_ = lambda k: (f"${rat(k)}$ м", f"${rat(k)}$ m")
    X, Y = (0, 14), (0, 60)
    f = f"L(x) = 2x + \\frac{{{area}}}{{x}}"
    fig = tuple(plane(x=X, y=Y, data=True, xStep=1, yStep=10, paths=curve(L, (0.5, 14), Y, 160), points=[(m, L(m))], xLabel=a, yLabel=b) for a, b in (("x, м", "L, м"), ("x, m", "L, m")))
    return P(f"Урт ханын дагуу ${area}$ м² талбайтай тэгш өнцөгт ногооны талбай гаргаж, гурван талыг нь хашаална. Ханад перпендикуляр тал нь $x$ м бол хашааны урт ${f}$ м. Зурагт $L$-ийн график, түүний хамгийн доод цэгийг харуулав. Хашаа хамгийн богино байхад ханатай параллел талын урт хэдэн метр вэ?",
             f"A rectangular vegetable plot of area ${area}$ m² lies along a long wall and is fenced on the other three sides. If the side perpendicular to the wall is $x$ m, the length of the fence is ${f}$ m. The figure shows the graph of $L$ and its lowest point. How many metres long is the side parallel to the wall when the fence is shortest?",
             M_(v), [w(M_(m), "other-side", "Энэ нь ханад перпендикуляр талын урт.", "That is the side perpendicular to the wall."),
                     w(M_(2 * m + v), "whole-fence", "Энэ нь хашааны нийт урт, өөрөөр хэлбэл доод цэгийн өндөр.", "That is the whole fence, the height of the lowest point."),
                     w(M_(m + v), "one-subtracted", "Хашааны нийт уртаас перпендикуляр талыг нэг удаа л хасжээ. Ийм тал хоёр байна.", "The perpendicular side was subtracted from the fence only once. There are two such sides.")],
             (f"Хамгийн доод цэгт $x = {m}$. Ханатай параллел тал $\\frac{{{area}}}{{{m}}} = {rat(v)}$ м.", f"At the lowest point $x = {m}$. The side parallel to the wall is $\\frac{{{area}}}{{{m}}} = {rat(v)}$ m."),
             ("Хамгийн доод цэгийн $x$ координат ямар талын урт вэ?", "Which side does the $x$-coordinate of the lowest point give?"), [f"Eq({m}*{v}, {area})", f"2*{m} + Rational({area}, {m}) < 2*({m} + 1) + Rational({area}, {m + 1})", f"2*{m} + Rational({area}, {m}) < 2*({m} - 1) + Rational({area}, {m - 1})"], fig=fig)


@H.kind("modelling", 3, [(10, 20, 500, 10), (6, 30, 420, 12), (15, 50, 800, 10)])
def _(c, n0, L, t):
    b = n0 * c
    r, z1 = Q(L * t + b, t + c), Q(L * t, t + c)
    assert r.q == z1.q == 1 and n0 < r < L
    fish = lambda v: (f"${rat(v)}$ загас", f"${rat(v)}$ fish")
    f = f"N(t) = \\frac{{at + b}}{{t + {c}}}"
    return P(f"Цөөрөмд ${n0}$ загас тавив. $t$ сарын дараах загасны тоог ${f}$ загвараар тооцно. Хугацаа хязгааргүй өсөхөд загасны тоо ${L}$-д ойртоно. ${t}$ сарын дараа цөөрөмд хэдэн загас байх вэ?",
             f"A pond is stocked with ${n0}$ fish. The number of fish after $t$ months is modelled by ${f}$. As time goes on without bound, the number approaches ${L}$. How many fish are in the pond after ${t}$ months?",
             fish(r), [w(fish(z1), "start-lost", "Эхний загасны тоог тооцоогүй байна. $b$ нь тэг биш.", "The starting number was left out. $b$ is not zero."),
                       w(fish(L), "long-run", f"Энэ нь маш урт хугацааны дараа ойртох тоо. ${t}$ сарын дараа түүнээс цөөн.", f"That is the number approached after a very long time. After ${t}$ months there are fewer."),
                       w(fish(L - n0), "difference", "Энэ нь ойртох тоо ба эхний тооны зөрүү. Загварт $t$-г орлуулах хэрэгтэй.", "That is the difference between the long-run number and the start. Put $t$ into the model.")],
             (f"$N(0) = \\frac{{b}}{{{c}}} = {n0}$ тул $b = {b}$. Ойртох тоо нь $a = {L}$. $N({t}) = \\frac{{{L} \\cdot {t} + {b}}}{{{t + c}}} = {rat(r)}$.", f"$N(0) = \\frac{{b}}{{{c}}} = {n0}$ gives $b = {b}$. The number approached is $a = {L}$. $N({t}) = \\frac{{{L} \\cdot {t} + {b}}}{{{t + c}}} = {rat(r)}$."),
             ("Эхний тоо $b$-г, хэвтээ асимптот $a$-г өгнө.", "The starting number gives $b$ and the horizontal asymptote gives $a$."), [f"Eq(limit(({L}*x + {b})/(x + {c}), x, oo), {L})", f"Eq(Rational({b}, {c}), {n0})", f"Eq(Rational({L}*{t} + {b}, {t} + {c}), {r})"])


@H.kind("find-the-mistake", 3, [
    ("\\frac{x^2 - x - 6}{x^2 - 9}", "\\frac{(x - 3)(x + 2)}{(x - 3)(x + 3)}", ["$(3,\\ \\frac{5}{6})$", "$(-2,\\ 0)$", "$x = -3$", "$y = \\frac{2}{3}$"], 5, ("хэвтээ асимптот $y = 1$", "the horizontal asymptote is $y = 1$"), (x ** 2 - x - 6) / (x ** 2 - 9), 3, -2, -3, ("Солонго", "Solongo")),
    ("\\frac{2x^2 - 8}{x^2 + x - 6}", "\\frac{2(x - 2)(x + 2)}{(x - 2)(x + 3)}", ["$(2,\\ 0)$", "$(-2,\\ 0)$", "$x = -3$", "$y = 2$"], 2, ("хураангуй функцээс цоорхойн өндөр $\\frac{8}{5}$", "the reduced function gives the height $\\frac{8}{5}$ for the hole"), (2 * x ** 2 - 8) / (x ** 2 + x - 6), 2, -2, -3, ("Мөнхөө", "Munkhuu")),
    ("\\frac{x^2 - 4x}{x^2 - 16}", "\\frac{x(x - 4)}{(x - 4)(x + 4)}", ["$(4,\\ \\frac{1}{2})$", "$(0,\\ 0),\\ (4,\\ 0)$", "$x = -4$", "$y = 1$"], 3, ("$x = 4$ мужид орохгүй тул $x$ тэнхлэгтэй огтлолцох цэг зөвхөн $(0,\\ 0)$", "$x = 4$ is not in the domain, so the only point on the $x$-axis is $(0,\\ 0)$"), (x ** 2 - 4 * x) / (x ** 2 - 16), 4, 0, -4, ("Баяр", "Bayar"))])
def _(t, fac, v, bad, why, f, hx, zr, va, nm):
    N = (("задалсан хэлбэр", "цоорхой", "$x$ тэнхлэгтэй огтлолцох цэг", "босоо асимптот", "хэвтээ асимптот"), ("factored form", "hole", "points on the $x$-axis", "vertical asymptote", "horizontal asymptote"))
    T = lambda i: table([("мөр", "row")[i], ("шинж", "feature")[i], ("хариу", "result")[i]], [[f"${j + 1}$", N[i][j], r] for j, r in enumerate([f"${fac}$", *v])])
    ok = {1: ("Задалсан хэлбэр зөв. Хаалт нээж шалгаарай.", "The factored form is right. Expand the brackets to check."),
          2: ("Цоорхой зөв. Хасагдсан $x$-ийг хураангуй функцэд орлуулж шалгаарай.", "The hole is right. Put the excluded $x$ into the reduced function to check."),
          3: ("Энэ мөр зөв. Хураасны дараах хүртвэрийн тэгийг шалгаарай.", "This row is right. Check the zero of the numerator after cancelling."),
          4: ("Босоо асимптот зөв. Хураасны дараах хуваарийн тэгийг шалгаарай.", "The vertical asymptote is right. Check the zero of the denominator after cancelling."),
          5: ("Хэвтээ асимптот зөв. Тэргүүлэх коэффициентүүдийг хараарай.", "The horizontal asymptote is right. Look at the leading coefficients.")}
    hy, L, red = sp.limit(f, x, hx), sp.limit(f, x, sp.oo), sp.cancel(f)
    assert red.subs(x, zr) == 0 and sp.denom(red).subs(x, va) == 0 and sp.denom(red).subs(x, hx) != 0
    truth = [f"${pt(hx, hy)}$", f"${pt(zr, 0)}$", f"$x = {va}$", f"$y = {rat(L)}$"]
    assert [i + 2 for i in range(4) if truth[i] != v[i]] == [bad]  # exactly one row is wrong
    return P(f"{nm[0]} $f(x) = {t}$ функцийг шинжилж, хүснэгт бөглөжээ. Яг нэг мөр буруу. Тэр мөрийн дугаарыг бичээрэй.{T(0)}", f"{nm[1]} analysed the function $f(x) = {t}$ and filled in the table. Exactly one row is wrong. Write its number.{T(1)}",
             n(bad), [w(n(i), "right-row", *ok[i]) for i in (5, 4, 3, 2, 1) if i != bad],
             (f"${bad}$ дугаартай мөр буруу: {why[0]}. Бусад мөр зөв.", f"Row ${bad}$ is wrong: {why[1]}. The other rows are right."),
             ("Мөр бүрийг задалсан хэлбэрээс дахин бодоорой.", "Work out each row again from the factored form."), [f"Eq(limit({f}, x, {hx}), {S(hy)})", f"Eq(limit({f}, x, oo), {S(L)})", f"Eq(Abs(limit({f}, x, {va}, '+')), oo)", f"Eq(({f}).subs(x, {zr}), 0)"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү бодлого. Шууд бодохоосоо өмнө графикийг төсөөлөөрэй.", "Hard problems. Picture the graph before you start calculating."),
         ("Асимптот, цоорхой, шийдийн тооны санааг хослуулсан бодлогыг бодох.", "Solve problems that combine asymptotes, holes and numbers of solutions."),
         ("Салаа бүр хаанаас хаашаа явахыг, аль цэг дутуу болохыг эхлээд тогтооно.", "First find where each branch comes from and goes to, and which points are missing."))


@Z.kind("multi-step", 4, [((2, 1), (1, -3)), ((3, -2), (1, 1)), ((-1, 1), (1, 4))])
def _(t, d):
    f = pv(*t) / pv(*d)
    p, L = -Q(d[1]), Q(t[0])
    ff = sp.cancel(sp.together(f.subs(x, f)))
    y = L  # f(x) grows without bound near p, and there f(f(x)) approaches L
    assert ff.subs(x, p) == y and sp.denom(ff).subs(x, p) != 0
    v, hh = sp.solve(sp.denom(ff), x)[0], sp.limit(ff, x, sp.oo)
    A_ = lambda a, b: f"${pt(a, b)}$"
    co, cb = (sp.Poly(k(ff), x).all_coeffs() for k in (sp.numer, sp.denom))
    if cb[0] < 0:
        co, cb = [-k for k in co], [-k for k in cb]
    return P(f"$f(x) = {fr(t, d)}$, $h(x) = f(f(x))$. $h$ функцийн график нэг цоорхойтой. Цоорхойн координатыг олоорой.", f"$f(x) = {fr(t, d)}$ and $h(x) = f(f(x))$. The graph of $h$ has one hole. Find the coordinates of the hole.",
             A_(p, y), [w(A_(y, p), "swapped", "Координатуудын байр солигджээ.", "The coordinates are in the wrong order."),
                        w(A_(v, hh), "asymptotes", "Энэ нь $h$-ийн хоёр асимптотын огтлолцох цэг. Цоорхой биш.", "That is where the two asymptotes of $h$ meet. It is not the hole."),
                        w(A_(p, 0), "height-zero", "$x$ координат зөв. $f(x)$ хязгааргүй болоход $f(f(x))$ ямар тоонд ойртохыг бодоорой.", "The $x$-coordinate is right. Think about what $f(f(x))$ approaches when $f(x)$ grows without bound.")],
             (f"$x = {rat(p)}$ үед дотор талын $f(x)$ утгагүй тул $h$ ч утгагүй. Хялбарчилбал $h(x) = {fr(co, cb)}$. $x = {rat(p)}$ үед энэ илэрхийллийн утга ${rat(y)}$. Иймд цоорхой нь ${pt(p, y)}$.", f"At $x = {rat(p)}$ the inner $f(x)$ is undefined, so $h$ is undefined too. Simplifying gives $h(x) = {fr(co, cb)}$. At $x = {rat(p)}$ this expression has the value ${rat(y)}$. So the hole is ${pt(p, y)}$."),
             ("$h$-ийн мужаас хасагдах тоог дотор талын $f$-ээс эхэлж хайгаарай.", "Look for the excluded numbers of $h$, starting with the inner $f$."), [f"Eq(limit(simplify({f.subs(x, f)}), x, {S(p)}), {S(y)})"])


@Z.kind("recall", 4, [(10, "0", 9), (8, "1", 8), (6, "x", 7)])
def _(N, rhs, k):
    s = lambda t: sum(1 / (t - i) for i in range(1, N + 1)) - {"0": 0, "1": 1, "x": t}[rhs]
    v = [s(i / 200 + 1 / 777) for i in range(-60 * 200, 60 * 200)]
    # the left side minus the right side falls on every branch, so each solution is one change from + to -
    assert sum(a > 0 > b for a, b in zip(v, v[1:])) == k
    e = "\\frac{1}{x - 1} + \\frac{1}{x - 2} + \\ldots + \\frac{1}{x - %d}" % N
    outs = {"0": (f"$x > {N}$ үед нийлбэр эерэг, $x < 1$ үед сөрөг тул тэнд шийд байхгүй.", f"For $x > {N}$ the sum is positive and for $x < 1$ it is negative, so there are no solutions there."),
            "1": (f"$x > {N}$ үед нийлбэр маш их утгаас $0$ хүртэл буурах тул $1$ гэсэн утгыг нэг удаа авна. $x < 1$ үед нийлбэр сөрөг.", f"For $x > {N}$ the sum falls from very large values towards $0$, so it takes the value $1$ once. For $x < 1$ the sum is negative."),
            "x": (f"$x > {N}$ ба $x < 1$ хэсэгт график $y = x$ шулуунтай тус бүр нэг удаа огтлолцоно, учир нь нийлбэр буурахад $x$ өснө.", f"For $x > {N}$ and for $x < 1$ the graph meets the line $y = x$ once each, because the sum falls while $x$ rises.")}[rhs]
    tot = f"${k}$" if rhs == "0" else f"${N - 1} + {k - N + 1} = {k}$"
    extra = {"0": "", "1": " + 1", "x": " + 2"}[rhs]
    one = ("$x$ өсөж, нийлбэр хязгааргүй их утгаас хязгааргүй бага утга руу буурах", "$x$ rises while the sum falls from unlimited height to unlimited depth") if rhs == "x" else ("нийлбэр хязгааргүй их утгаас хязгааргүй бага утга руу буурах", "the sum falls from unlimited height to unlimited depth")
    return P(f"Дараах тэгшитгэл хэдэн бодит шийдтэй вэ? $${e} = {rhs}$$", f"How many real solutions does this equation have? $${e} = {rhs}$$",
             n(k), [w(n(k - 1), "one-less", "Нэг салааг орхижээ. Салаа бүрийг дахин нэг бүрчлэн шалгаарай.", "One branch was missed. Check the branches again one by one."),
                    w(n(k + 1), "one-more", "Нэгээр илүү тоолжээ. Захын салаануудад тэгшитгэл биелэх эсэхийг шалгаарай.", "That is one too many. Check whether the equation can hold on the outer branches."),
                    w(n(1), "only-one", "Нэгээс олон салаанд шийд бий. Зэргэлдээ хоёр асимптотын хоорондох хэсгийг судлаарай.", "More than one branch has a solution. Study the part between two neighbouring asymptotes.")],
             (f"Зэргэлдээ хоёр асимптотын хооронд {one[0]} тул яг нэг шийд гарна. Ийм завсар ${N - 1}$. {outs[0]} Нийт {tot}.", f"Between two neighbouring asymptotes {one[1]}, which gives exactly one solution. There are ${N - 1}$ such intervals. {outs[1]} Altogether {tot}."),
             ("Бутархайнуудыг нэмэх шаардлагагүй. Зэргэлдээ хоёр асимптотын хооронд график хаанаас хаашаа явахыг төсөөлөөрэй.", "There is no need to add the fractions. Picture where the graph goes between two neighbouring asymptotes."), [f"Eq({N} - 1{extra}, {k})"])


@Z.kind("figure", 4, [((3, 3), (1, -2), 9, Q(3, 2), (0, 14)), ((2, 18), (1, 1), 16, Q(16, 7), (-2, 14)), ((1, 24), (1, -1), 25, Q(5, 2), (0, 16))])
def _(t, d, r, u, X):
    h, L, q = -Q(d[1]), Q(t[0]), sp.sqrt(r)
    assert sp.simplify(pv(*t) / pv(*d) - L - Q(r) / (x - h)) == 0 and u != q
    assert all(s / 50 + r / (s / 50) >= 2 * q - 1e-9 for s in range(1, 5000))
    f = fn(pv(*t) / pv(*d))
    px, py = float(h + u), float(L + Q(r) / u)
    dv = f"y = {L} + {F(r, xm(h))}"
    sq = f"u + \\frac{{{r}}}{{u}} = {2 * q} + \\frac{{(u - {q})^2}}{{u}} \\ge {2 * q}"
    return P(f"Зурагт $y = {fr(t, d)}$ функцийн графикийн $x > {h}$ хэсэг, хоёр асимптот ба энэ хэсэг дээр хөдөлж болох $P$ цэгийг харуулав. $P$ цэгээс хоёр асимптот хүртэлх зайн нийлбэрийн хамгийн бага утгыг олоорой.",
             f"The figure shows the part $x > {h}$ of the graph of $y = {fr(t, d)}$, its two asymptotes and a point $P$ that can move along this part. Find the least possible sum of the distances from $P$ to the two asymptotes.",
             n(2 * q), [w(n(r), "product", "Энэ нь хоёр зайн үржвэр. Үржвэр тогтмол, харин нийлбэр өөрчлөгдөнө.", "That is the product of the two distances. The product is constant, but the sum changes."),
                        w(n(q), "one-distance", "Энэ нь зөвхөн нэг асимптот хүртэлх зай.", "That is the distance to only one asymptote."),
                        w(n(r + 1), "end-case", "Нэг зай $1$ байхад ийм нийлбэр гарна. Хоёр зайг ойртуулбал нийлбэр багасна.", "This is the sum when one distance is $1$. The sum gets smaller when the two distances are closer to each other.")],
             (f"${dv}$. Зайнууд $u = {xm(h)}$ ба $\\frac{{{r}}}{{u}}$. ${sq}$, тэнцэх нь $u = {q}$ үед.", f"${dv}$. The distances are $u = {xm(h)}$ and $\\frac{{{r}}}{{u}}$. ${sq}$, with equality for $u = {q}$."),
             ("Нэг зайг $u$ гэж тэмдэглээд, нөгөөг нь $u$-ээр илэрхийлээрэй.", "Call one distance $u$ and write the other in terms of $u$."), [f"Eq(simplify(x + {r}/x - {2 * q} - (x - {q})**2/x), 0)", f"Eq({q} + Rational({r}, {q}), {2 * q})"],
             fig=plane(x=X, y=X, xStep=2, yStep=2, **two(curve(f, (float(h) + .05, X[1]), X, 160), [[(px, py), (float(h), py)], [(px, py), (px, float(L))]]), verticals=[dict(x=float(h), dashed=True)], lines=[(0, L, None, True)], points=[(px, py, "P")]))


@Z.kind("reverse", 4, [(2, 2, (1, 5), 2, -1, 4), (1, -1, (-2, 4), 3, 2, 3), (3, 4, (-1, 2), 4, 1, -2)])
def _(s, L, z, k, g, q):
    f = L + k * (x - z[0]) * (x - z[1]) / (x * (x ** 2 - s * s))
    y, r = f.subs(x, g), f.subs(x, q)
    top = sp.numer(sp.together(f))
    assert sp.degree(top, x) == 3 and all(top.subs(x, v) != 0 for v in (0, s, -s)) and y.is_integer
    va, ha = xs(-s, 0, s), xs(*z)
    df = f"f(x) = {L} + {F('k' + fa(z[0]) + fa(z[1]), 'x(' + po(1, 0, -s * s) + ')')}"
    return P(f"$f$ рационал функцийн хүртвэр, хуваарь хоёулаа гуравдугаар зэргийн олон гишүүнт. График нь {va} босоо асимптот, $y = {L}$ хэвтээ асимптоттой. Хэвтээ асимптоттойгоо зөвхөн {ha} үед огтлолцоно. $f({g}) = {rat(y)}$ бол $f({q})$-ийг олоорой.",
             f"The numerator and the denominator of the rational function $f$ are both polynomials of the third degree. The graph has the vertical asymptotes {va} and the horizontal asymptote $y = {L}$. It meets the horizontal asymptote only at {ha}. If $f({g}) = {rat(y)}$, find $f({q})$.",
             n(r), [w(n(r - L), "asymptote-lost", "Асимптотоос хазайх хэсгийг л олжээ. Асимптотын өндрийг нэмэх ёстой.", "That is only the part away from the asymptote. The height of the asymptote must be added."),
                    w(n(2 * L - r), "sign", "Асимптотоос хазайх хэсгийн тэмдгийг алджээ.", "The sign of the part away from the asymptote was lost."),
                    w(n(L + (r - L) / k), "factor-lost", f"Тогтмол үржүүлэгчийг $1$ гэж авчээ. Түүнийг $f({g})$-ээс олно.", f"The constant factor was taken as $1$. Find it from $f({g})$.")],
             (f"$f(x)$ ба асимптотын ялгавар {ha} үед тэг тул ${df}$. $f({g}) = {rat(y)}$ тул $k = {k}$. Эндээс $f({q}) = {rat(r)}$.", f"The difference between $f(x)$ and the asymptote is zero at {ha}, so ${df}$. From $f({g}) = {rat(y)}$ we get $k = {k}$. So $f({q}) = {rat(r)}$."),
             ("$f(x)$-ээс асимптотын өндрийг хасахад гарах бутархайн хүртвэр хаана тэг болох вэ?", "Subtract the height of the asymptote from $f(x)$. Where is the numerator of the result zero?"), [f"Eq(({f}).subs(x, {g}), {S(y)})", f"Eq(({f}).subs(x, {q}), {S(r)})", f"Eq(limit({f}, x, oo), {L})"])


@Z.kind("multi-step", 4, [
    ("\\frac{x^2 - 4}{|x| - 2}", "|x| + 2", ("k < 2", "k = 4"), [(("k < 2",), "Цоорхойг мартжээ. Цоорхойн өндөрт шийд байхгүй болно.", "The holes were forgotten. At their height there is no solution."), (("k = 4",), "$|x|$ хэзээ ч сөрөг биш тул функцийн утга доороосоо хязгаартай.", "$|x|$ is never negative, so the function has a least value."), (("k \\le 2", "k = 4"), "$k = 2$ үед $x = 0$ шийд бий.", "For $k = 2$ there is the solution $x = 0$.")], ("$x = -2$ ба $x = 2$ үед цоорхойтой, хоёулаа $4$ өндөрт. $|x| + 2$-ын утга $2$-оос багагүй", "There are holes at $x = -2$ and $x = 2$, both at the height $4$. The values of $|x| + 2$ are never less than $2$"), lambda a: (a * a - 4, abs(a) - 2), "(x**2 - 4)/(Abs(x) - 2) - Abs(x) - 2"),
    ("\\frac{x^2 - 9}{|x| + 3}", "|x| - 3", ("k < -3",), [(("k < -3", "k = 0"), "Хуваарь хэзээ ч тэг болохгүй тул цоорхой байхгүй. $k = 0$ үед $x = -3$ ба $x = 3$ шийд бий.", "The denominator is never zero, so there are no holes. For $k = 0$ the solutions are $x = -3$ and $x = 3$."), (("k \\le -3",), "$k = -3$ үед $x = 0$ шийд бий.", "For $k = -3$ there is the solution $x = 0$."), (("k > -3",), "Энэ нь эсрэг тал. $k > -3$ үед хоёр шийд гарна.", "That is the other side. For $k > -3$ there are two solutions.")], ("Хуваарь үргэлж эерэг тул цоорхой байхгүй. $|x| - 3$-ын утга $-3$-аас багагүй", "The denominator is always positive, so there are no holes. The values of $|x| - 3$ are never less than $-3$"), lambda a: (a * a - 9, abs(a) + 3), "(x**2 - 9)/(Abs(x) + 3) - Abs(x) + 3"),
    ("\\frac{9 - x^2}{|x| - 3}", "-|x| - 3", ("k > -3", "k = -6"), [(("k > -3",), "Цоорхойг мартжээ. Цоорхойн өндөрт шийд байхгүй болно.", "The holes were forgotten. At their height there is no solution."), (("k < -3",), "Энэ нь эсрэг тал. $k = -4$ үед $x = -1$ ба $x = 1$ шийд бий.", "That is the other side. For $k = -4$ the solutions are $x = -1$ and $x = 1$."), (("k \\ge -3", "k = -6"), "$k = -3$ үед $x = 0$ шийд бий.", "For $k = -3$ there is the solution $x = 0$.")], ("$x = -3$ ба $x = 3$ үед цоорхойтой, хоёулаа $-6$ өндөрт. $-|x| - 3$-ын утга $-3$-аас ихгүй", "There are holes at $x = -3$ and $x = 3$, both at the height $-6$. The values of $-|x| - 3$ are never greater than $-3$"), lambda a: (9 - a * a, abs(a) - 3), "(9 - x**2)/(Abs(x) - 3) + Abs(x) + 3")])
def _(t, red, ans, wr, why, nd, ex):
    vals = {Q(a, b) for a, b in (nd(Q(i, 4)) for i in range(-80, 81)) if b != 0}
    for k in (Q(i, 4) for i in range(-40, 41)):  # k is not a value of f exactly when the answer says so
        said = any({"<": k < Q(p.split()[-1]), ">": k > Q(p.split()[-1]), "=": k == Q(p.split()[-1])}[p.split()[1]] for p in ans)
        assert (k not in vals) == said, (t, k)
    aa = un(*ans)
    return P(f"$f(x) = {t}$. $f(x) = k$ тэгшитгэл нэг ч шийдгүй байх $k$-ийн бүх утгыг бичээрэй.", f"$f(x) = {t}$. Write all values of $k$ for which the equation $f(x) = k$ has no solution.",
             aa, [w(un(*v), "values", a, b) for v, a, b in wr],
             (f"$x^2 = |x|^2$ тул хураахад ${red}$ болно. {why[0]}. Хариу: {aa[0]}.", f"Since $x^2 = |x|^2$, the fraction reduces to ${red}$. {why[1]}. The answer is {aa[1]}."),
             ("$x^2$-ийг $|x|^2$ гэж бичээд хүртвэрийг задлаарай.", "Write $x^2$ as $|x|^2$ and factor the numerator."), [f"Eq(simplify(({ex}).subs(x, {v})), 0)" for v in (-5, 1, 7)])


PARTS = [A, B, C, D, E_, F_, G, H, Z]
