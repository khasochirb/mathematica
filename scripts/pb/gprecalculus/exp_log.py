# -*- coding: utf-8 -*-
"""Precalculus · Exponentials and logarithms.

Skill: move freely between a·b^x and log_b x as a formula, a graph, a table and
a story; build a model with compounding or with e, undo it with a logarithm,
and solve exponential and logarithmic equations with a check of the domain.
What goes wrong: the yearly rate used for every short period, half the time
taken for half the change, the outside of a composition checked and the inside
forgotten, a logarithm divided away together with a root, a solution kept that
the first equation does not allow.
Can do it: link two families in one problem (a parabola in an exponent, a
quadratic in a logarithm, a line cutting the graph), read what the formula
hides from a graph, and say how the number of solutions changes with a
parameter. No calculator: every approximate value that is needed is given.
"""
import math

from sympy import Integer, sqrt

from bank_kit import F, P, Part, Q, S, W, big, curve, dec, geo_fig, lin, note, plane, polygon, pt, rat, seg, sg, table
from graph_kit import two

UNIT, PREFIX = "exponentials-and-logarithms", "pcl-el"
TITLE = ("Илтгэгч ба логарифм", "Exponentials & Logarithms")
BLURB = ("Өсөлт ба бууралтыг график, хүснэгт, өгүүлбэрээс унших, нийлмэл хүү ба $e$ тоо, урвуу функц болох логарифм, логарифмын чанар, илтгэгч ба логарифм тэгшитгэл.",
         "Growth and decay read from graphs, tables and stories, compound interest and $e$, logarithms as inverses, the log laws, and exponential and logarithmic equations.")
MASTERY = {
    "skill": ("$a \\cdot b^x$ ба $\\log_b x$-ийг томьёо, график, хүснэгт, өгүүлбэрээр уншиж, нэгийг нөгөөгөөр нь буцааж, тэгшитгэл бодно.",
              "Read $a \\cdot b^x$ and $\\log_b x$ as formulas, graphs, tables and stories, undo one with the other, and solve equations."),
    "mistakes": [
        ("Жилийн хүүг хуваалгүйгээр сар бүр эсвэл улирал бүр хэрэглэх.", "Using the whole yearly rate for every month or quarter."),
        ("Хагас хугацаанд өөрчлөлтийн хагас нь болно гэж бодох.", "Thinking that half the time gives half the change."),
        ("Давхар логарифмын зөвхөн хамгийн дотор талын нөхцөлийг шалгах.", "Checking only the innermost condition of a nested logarithm."),
        ("Тэгшитгэлийн хоёр талыг $x$-тэй илэрхийлэлд хувааж шийд алдах.", "Losing a solution by dividing both sides by an expression with $x$."),
        ("Анхны тэгшитгэлийн тодорхойлогдох мужаас гадуурх шийдийг үлдээх.", "Keeping an extraneous solution outside the domain of the first equation."),
    ],
    "canDo": ("Парабол, шулуун, логарифм, илтгэгч функц хамт орсон бодлогыг график ба томьёогоор бодож, шийдийн тоо параметрээс яаж хамаарахыг тогтооно.",
              "Solve problems that combine parabolas, lines, logarithms and exponentials by graph and by formula, and say how the number of solutions depends on a parameter."),
}


# --- helpers ----------------------------------------------------------------
def L(b, x):
    """log_b x; base 10 is written without the base, as in the lessons."""
    return f"\\log {x}" if b == 10 else f"\\log_{{{rat(b)}}} {x}"


def ba(b):
    b = Q(b)
    return rat(b) if b.q == 1 else f"\\left({rat(b)}\\right)"


def m(v):
    """A number, or LaTeX already written, as an option."""
    return f"${v if isinstance(v, str) else rat(v)}$"


def B_(v):
    return f"${big(v)}$"


def o(v, tag, mn, en):
    """A wrong option with its own feedback; a pair is a worded option."""
    return (v if isinstance(v, tuple) else m(v), tag, (mn, en))


def pw(b):
    return lambda x: float(b) ** x


def lg(b):
    return lambda x: math.log(x) / math.log(float(b)) if x > 1e-9 else None


def near(a, b, e=1e-9):
    return abs(float(a) - float(b)) < e


def crossings(f, lo, hi, n=20011):
    """Where f changes sign on [lo, hi]: a numerical count that proves "exactly two solutions"."""
    out, last = [], None
    for i in range(n + 1):
        x = lo + (hi - lo) * i / n
        v = f(x)
        if v is None:
            last = None
            continue
        if last and last[1] * v < 0:
            u, w = last[0], x
            for _ in range(60):
                c = (u + w) / 2
                u, w = (c, w) if f(c) * last[1] > 0 else (u, c)
            out.append((u + w) / 2)
        if v != 0:
            last = (x, v)
        else:
            nxt = f(x + (hi - lo) / n / 7)
            if nxt is not None:
                if last and last[1] * nxt < 0:
                    out.append(x)
                last = (x, nxt)
    return out


def sketch(curves, objs, pts, x, y, show, height=170):
    """Curves with axes but no grid and no numbers. curves: [(f, "accent"|"blue")], points in graph units."""
    p = {"xa": (x[0], 0), "xb": (x[1], 0), "ya": (0, y[0]), "yb": (0, y[1]), "nx": (x[1] + 0.03 * (x[1] - x[0]), 0), "ny": (0, y[1] + 0.06 * (y[1] - y[0])), **pts}
    out = [seg("xa", "xb"), seg("ya", "yb"), note("nx", "x"), note("ny", "y")]
    for j, (f, col) in enumerate(curves):
        for r, run in enumerate(curve(f, x, y, 160)):
            ids = [f"c{j}_{r}_{i}" for i in range(len(run))]
            p.update(zip(ids, run))
            out.append(polygon(*ids, *ids[-2:0:-1], color=col))
    return geo_fig(p, out + list(objs), show=show, height=height)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Өсөлт ба бууралтыг унших", "Reading growth and decay"),
         ("$f(x) = a \\cdot b^x$: $a$ нь эхний утга, $b$ нь алхам тутмын үржүүлэгч.", "$f(x) = a \\cdot b^x$: $a$ is the initial value and $b$ is the factor for each step."),
         ("Илтгэгч функцийн эхний утга, үржүүлэгч, асимптотыг хүснэгт, графикаас олж ашиглах.", "Find the initial value, the factor and the asymptote of an exponential function in tables and graphs, and use them."),
         ("Ижил урттай алхам бүрд утга ижил тоогоор үржигдэнэ.", "Over steps of the same length the value is always multiplied by the same number."))


@A.kind("figure", 1, [(5, 3), (16, Q(3, 2)), (10, 4)])
def _(a, b):
    d = [a * (b - 1) * b ** i for i in range(3)]
    assert all(Q(t).q == 1 for t in d)
    T = [table([h, "$1$", "$2$", "$3$"], [[g, *map(m, d)]]) for h, g in ((("Цаг"), ("Өсөлт")), ("Hour", "Increase"))]
    return P(f"Нянгийн тоо илтгэгч функцээр өсөж байна. Хүснэгтэд эхний гурван цаг тус бүрд хэдэн мянгаар өссөнийг бичив. Эхэндээ хэдэн мянган нян байсан бэ?{T[0]}", f"The number of bacteria grows exponentially. The table shows by how many thousand it grew in each of the first three hours. How many thousand bacteria were there at the start?{T[1]}",
             m(a), [o(d[0], "difference-for-value", "Энэ нь эхний цагийн өсөлт. Эхэнд байсан тоо биш.", "That is the increase in the first hour, not the number at the start."),
                    o(a * b, "one-step", "Энэ нь нэг цагийн дараах тоо. Нэг алхам буцаарай.", "That is the number after one hour. Go one step back."),
                    o(sum(d), "difference-for-value", "Энэ нь гурван цагийн нийт өсөлт.", "That is the total increase over the three hours.")],
             (f"Өсөлт цаг бүр ${rat(b)}$ дахин ихэсдэг тул тоо өөрөө ч цаг бүр ${rat(b)}$ дахин ихэснэ. Эхний тоо $a$ бол $a \\cdot {rat(b)} - a = {rat(d[0])}$, эндээс $a = {a}$.", f"Each increase is ${rat(b)}$ times the one before, so the number itself becomes ${rat(b)}$ times as large every hour. If it starts at $a$, then $a \\cdot {rat(b)} - a = {rat(d[0])}$, so $a = {a}$."),
             ("Хөрш хоёр өсөлтийн харьцаа юуг хэлж байна вэ?", "What does the ratio of two neighbouring increases tell you?"),
             [f"Eq({a}*{S(b)}-{a}, {S(d[0])})", f"Eq({a}*{S(b)}**2-{a}*{S(b)}, {S(d[1])})", f"Eq({a}*{S(b)}**3-{a}*{S(b)}**2, {S(d[2])})"])


@A.kind("figure", 2, [(1, 2, 8, 3, 20), (2, 3, 6, 1, 15), (4, Q(3, 2), 9, 2, 30)])
def _(a, b, c, top, N):
    k = a * c
    X, Y = (-1, 5), (0, 10)
    f, g = (lambda x: float(a) * float(b) ** x), (lambda x: float(c) * float(b) ** -x)
    P1 = [(i, a * b ** i) for i in range(top + 1)]
    P2 = [(i, c / Q(b) ** i) for i in range(top + 1)]
    assert all(Q(v).q == 1 and v <= 9 for _, v in P1 + P2)
    pts = sorted({(float(u), float(v)) for u, v in P1 + P2})
    pts = [(*p, "f") if p == (0.0, float(a)) else (*p, "g") if p == (0.0, float(c)) else p for p in pts]
    return P(f"Зурагт өсдөг $f$ ба буурдаг $g$ илтгэгч функцийн графикийг өгчээ. $f({N}) \\cdot g({N})$ үржвэрийг олоорой.", f"The figure shows the graphs of two exponential functions: $f$ increases and $g$ decreases. Find the product $f({N}) \\cdot g({N})$.",
             m(k), [o(a + c, "add-for-multiply", "$x = 0$ үеийн хоёр утгыг нэмжээ. Үржүүлэх ёстой.", "The two values at $x = 0$ were added. They have to be multiplied."),
                    o(k * N, "times-steps", f"Үржвэр $x$-ээс хамаарч нэмэгдэхгүй. Хэд хэдэн цэг дээр шалгаарай.", "The product does not grow with $x$. Test it at several points."),
                    o(1, "factor-forgotten", "Зэргүүд хураагдах боловч эхний утгууд үлдэнэ.", "The powers cancel, but the initial values stay.")],
             (f"$f(x) = {'' if a == 1 else str(a) + ' ' + chr(92) + 'cdot '}{ba(b)}^x$, $g(x) = {c} \\cdot {ba(1/Q(b))}^x$. Суурийн үржвэр $1$ тул $f(x) \\cdot g(x) = {a} \\cdot {c} = {k}$ бүх $x$-д үнэн.", f"$f(x) = {'' if a == 1 else str(a) + ' ' + chr(92) + 'cdot '}{ba(b)}^x$ and $g(x) = {c} \\cdot {ba(1/Q(b))}^x$. The product of the bases is $1$, so $f(x) \\cdot g(x) = {a} \\cdot {c} = {k}$ for every $x$."),
             ("Тэмдэглэсэн цэгүүд дээр $f(x) \\cdot g(x)$-ийг бодоод зүй тогтлыг нь хараарай.", "Work out $f(x) \\cdot g(x)$ at the marked points and look for a pattern."),
             [f"Eq({a}*{S(b)}**{N}*{c}*({S(1/Q(b))})**{N}, {k})", f"Eq({a}*{S(b)}*{c}*{S(1/Q(b))}, {k})"],
             fig=plane(x=X, y=Y, points=pts, **two(curve(f, X, Y), curve(g, X, Y))))


@A.kind("figure", 2, [(2, 2, 3), (16, Q(1, 2), -4), (4, 3, -5)])
def _(a, b, c):
    v = [a * b ** i + c for i in range(4)]
    d = [v[i + 1] - v[i] for i in range(3)]
    T = table(["$x$", *(f"${i}$" for i in range(4))], [["$f(x)$", *map(m, v)]])
    E_ = lambda t: f"$y = {rat(t)}$"
    return P(f"Хүснэгтэд $f(x) = a \\cdot b^x + c$ функцийн утгуудыг өгчээ. График нь ямар хэвтээ асимптоттой вэ? Тэгшитгэлийг нь бичээрэй.{T}", f"The table gives values of a function $f(x) = a \\cdot b^x + c$. Write the equation of the horizontal asymptote of its graph.{T}",
             E_(c), [(E_(0), "shift-forgotten", ("$c$-г тооцоогүй байна. Утгууд тогтмол тоогоор үржигдэхгүй байгааг анзаараарай.", "The $c$ was left out. Notice that the values are not multiplied by a constant.")),
                     (E_(v[0]), "intercept", ("Энэ нь $x = 0$ үеийн утга. График $y$ тэнхлэгийг тэнд огтолно.", "That is the value at $x = 0$, where the graph crosses the $y$-axis.")),
                     (E_(a), "wrong-letter", ("Энэ нь $a$. Асимптотыг $c$ тодорхойлно.", "That is $a$. The asymptote is given by $c$."))],
             (f"Дараалсан ялгаврууд ${rat(d[0])}$, ${rat(d[1])}$, ${rat(d[2])}$ тул $b = {rat(b)}$. Эхний ялгавар $a(b - 1) = {rat(d[0])}$, эндээс $a = {rat(a)}$. $f(0) = a + c = {rat(v[0])}$ тул $c = {rat(c)}$.", f"The differences are ${rat(d[0])}$, ${rat(d[1])}$, ${rat(d[2])}$, so $b = {rat(b)}$. The first difference is $a(b - 1) = {rat(d[0])}$, so $a = {rat(a)}$. From $f(0) = a + c = {rat(v[0])}$ we get $c = {rat(c)}$."),
             ("Хөрш утгуудыг хасаарай. $c$ хасагдаж алга болно.", "Subtract neighbouring values. The $c$ cancels."),
             [f"Eq({S(a)}*{S(b)}**{i}+({S(c)}), {S(v[i])})" for i in range(4)] + [f"Eq({S(v[0])}-({S(d[0])})/({S(d[1])}/({S(d[0])})-1), {S(c)})"])


@A.kind("conceptual", 2, [(8, 2, 3), (9, 3, 2), (2, 4, Q(1, 2))])
def _(k, t, x):
    return P(f"$f(x) = a \\cdot b^x$ функцийн $a$-г ${k}$ дахин багасгаж, $b$-г ${t}$ дахин ихэсгэв ($a > 0$, $b > 0$). Шинэ график хуучин графикийг ямар $x$-д огтлох вэ?", f"In $f(x) = a \\cdot b^x$ the number $a$ is made ${k}$ times smaller and $b$ is made ${t}$ times larger ($a > 0$, $b > 0$). At which $x$ does the new graph meet the old one?",
             m(x), [o(0, "intercept", f"$x = 0$ үед шинэ утга хуучнаасаа ${k}$ дахин бага. Тэнд огтлолцохгүй.", f"At $x = 0$ the new value is ${k}$ times smaller than the old one, so they do not meet there."),
                    o(-x, "sign", f"Энэ $x$-д ${t}^x$ нэгээс бага тул шинэ график хуучнаасаа доогуур хэвээр байна.", f"For this $x$, ${t}^x$ is less than one, so the new graph is still below the old one."),
                    o(k, "power-for-exponent", f"${t}$-ийн зэрэг ${k}$ болох ёстой. Асуусан нь илтгэгч.".replace(f"${t}$-ийн", W(t, "gen")), f"The power of ${t}$ has to be ${k}$. The question asks for the exponent.")],
             (f"$\\frac{{a}}{{{k}}} \\cdot ({t}b)^x = a \\cdot b^x$ тэгшитгэлийн хоёр талыг $a \\cdot b^x$-д хуваавал ${t}^x = {k}$, $x = {rat(x)}$. Энэ нь $a$, $b$-ээс хамаарахгүй.", f"Dividing $\\frac{{a}}{{{k}}} \\cdot ({t}b)^x = a \\cdot b^x$ by $a \\cdot b^x$ gives ${t}^x = {k}$, so $x = {rat(x)}$, whatever $a$ and $b$ are."),
             ("Шинэ томьёог бичээд хуучинтай нь тэнцүүлж, $a$ ба $b^x$-ийг хураагаарай.", "Write the new formula, set it equal to the old one, and cancel $a$ and $b^x$."),
             [f"Eq(Rational(7,{k})*(5*{t})**({S(x)}), 7*5**({S(x)}))"])


@A.kind("figure", 3, [(2, 3, 8), (3, 2, 5), (Q(1, 2), 3, 5)])
def _(b, shown, N):
    tot = sum(Q(b) ** i for i in range(N))
    X, Y = (-1, 4), (0, 6 if b == 2 else 5)
    reg = [[(i, 0), (i + 1, 0), (i + 1, float(b) ** i), (i, float(b) ** i)] for i in range(shown)]
    kw = {} if b > 1 else {"yStep": 0.5}
    if b < 1:
        X, Y = (-1, 3), (0, 2)
    path = [[(float(u), float(v)) for u, v in r + r[:1]] for r in reg]
    y = f"{ba(b)}^x"
    return P(f"Зурагт $y = {y}$ графикийн дагуу $1$ нэгж өргөнтэй тэгш өнцөгтүүд зуржээ. Тэгш өнцөгт бүрийн зүүн дээд орой график дээр байна. Ингэж $x = 0$-ээс $x = {N}$ хүртэл зурвал бүх тэгш өнцөгтийн нийт талбай хэд вэ?", f"In the figure, rectangles of width $1$ are drawn along the graph of $y = {y}$. The upper left corner of each one is on the graph. If this is continued from $x = 0$ to $x = {N}$, what is the total area of all the rectangles?",
             m(tot), [o(tot + Q(b) ** N, "off-by-one", f"Нэг тэгш өнцөгт илүү тоолжээ. $x = {N}$ дээр шинэ тэгш өнцөгт эхлэхгүй.", f"One rectangle too many. No new rectangle starts at $x = {N}$."),
                      o(tot - 1, "off-by-one", "Эхний тэгш өнцөгтийг мартжээ. Түүний өндөр $1$.", "The first rectangle was left out. Its height is $1$."),
                      o(Q(b) ** N, "last-for-sum", f"Энэ нь графикийн $x = {N}$ үеийн өндөр. Талбайнуудын нийлбэр биш.", f"That is the height of the graph at $x = {N}$, not the sum of the areas.")],
             (f"Өндрүүд нь $1,\\ {rat(b)},\\ {rat(Q(b)**2)},\\ \\ldots,\\ {rat(Q(b)**(N-1))}$, өргөн бүр $1$. Нийлбэр нь $\\frac{{1 - {ba(b)}^{{{N}}}}}{{1 - {rat(b)}}} = {rat(tot)}$.", f"The heights are $1,\\ {rat(b)},\\ {rat(Q(b)**2)},\\ \\ldots,\\ {rat(Q(b)**(N-1))}$ and every width is $1$. The sum is $\\frac{{1 - {ba(b)}^{{{N}}}}}{{1 - {rat(b)}}} = {rat(tot)}$."),
             (f"Нийт ${N}$ тэгш өнцөгт бий. Талбайнууд нь ямар прогресс үүсгэх вэ?", f"There are ${N}$ rectangles. What kind of progression do their areas form?"),
             [f"Eq({'+'.join(f'{S(b)}**{i}' for i in range(N))}, {S(tot)})"],
             fig=plane(x=X, y=Y, regions=[[(float(u), float(v)) for u, v in r] for r in reg], blue=list(range(len(path), len(path) + 1)), paths=path + curve(pw(b), X, Y), **kw))


@A.kind("figure", 3, [(80, 20, 12, 3, 20), (40, 5, 15, 2, 5), (100, 25, 10, 3, 25)])
def _(M, lo, T, cyc, ys):
    k = int(math.log2(M / lo) + 1e-9)
    assert lo * 2 ** k == M
    h = Q(T, k)
    X, Y = (0, T * cyc), (0, M)
    run = []
    for c in range(cyc):
        run += [(round(c * T + T * i / 30, 4), round(M * 2 ** (-(T * i / 30) / float(h)), 4)) for i in range(31)]
    fig = tuple(plane(x=X, y=Y, data=True, xStep={12: 6, 15: 5, 10: 5}[T], yStep=ys, xLabel=("t, цаг", "t, hours")[i], yLabel=("эм, мг", "medicine, mg")[i], paths=[run]) for i in (0, 1))
    U = lambda v: (f"{m(v)} цаг", f"{m(v)} hours")
    return P("Өвчтөн тодорхой цаг тутамд ижил тунгаар эм уудаг. Зурагт $t$ цагийн үед биед нь байгаа эмийн хэмжээг үзүүлэв. Эмийн хагас задралын хугацааг олоорой.", "A patient takes the same dose of a medicine at regular times. The figure shows how much medicine is in the body after $t$ hours. Find the half-life of the medicine.",
             U(h), [o(U(T), "period", "Энэ нь хоёр тунгийн хоорондох хугацаа.", "That is the time between two doses."),
                    o(U(Q(T, M // lo)), "times-exponent", f"Эм ${M//lo}$ дахин багассан нь ${M//lo}$ удаа хоёр дахин багассан гэсэн үг биш.", f"Falling to one part in ${M//lo}$ does not mean halving ${M//lo}$ times."),
                    o(U(k), "count-as-time", "Энэ нь хоёр тунгийн хооронд хэдэн удаа хоёр дахин багассаныг хэлнэ. Хугацаа биш.", "That is how many times it halves between two doses, not a time.")],
             (f"${T}$ цагт ${M}$ мг-аас ${lo}$ мг болж буурна. ${M} \\div {lo} = 2^{{{k}}}$ тул ${k}$ удаа хоёр дахин багассан. ${T} \\div {k} = {rat(h)}$ цаг.", f"In ${T}$ hours the amount falls from ${M}$ mg to ${lo}$ mg. As ${M} \\div {lo} = 2^{{{k}}}$, it halves ${k}$ times. ${T} \\div {k} = {rat(h)}$ hours."),
             ("Нэг тунгаас дараагийн тун хүртэл хэмжээ нь хэдээс хэд болж буурсан бэ?", "From what amount to what amount does it fall between one dose and the next?"),
             [f"Eq({M}*Rational(1,2)**(Rational({T})/{S(h)}), {lo})"], fig=fig)


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Нийлмэл хүү ба e тоо", "Compound interest and the number e"),
         ("Жилийн $r$ хүүг жилд $n$ удаа нийлмэлжүүлэхэд үе бүрд $\\frac{r}{n}$ хүү бодогдоно.", "When a yearly rate $r$ is compounded $n$ times a year, each period uses $\\frac{r}{n}$."),
         ("Нийлмэл хүүг жил, үе, тасралтгүй загвараар бодож, өсөлтүүдийг харьцуулах.", "Work with yearly, periodic and continuous compounding, and compare growths."),
         ("$A = P\\left(1 + \\frac{r}{n}\\right)^{nt}$, тасралтгүй бол $A = Pe^{rt}$. Энд $P$ нь эхний мөнгө, $t$ нь жилийн тоо, $r$ нь аравтын бутархайгаар бичсэн хүү.", "$A = P\\left(1 + \\frac{r}{n}\\right)^{nt}$, and $A = Pe^{rt}$ when compounding is continuous. Here $P$ is the first amount, $t$ the number of years and $r$ the rate as a decimal."))

PC = lambda v: f"${dec(v)}\\%$"


@B.kind("reverse", 1, [(10, 32), (5, 26), (25, 40)])
def _(p, tot):
    q = (1 + Q(tot, 100)) / (1 + Q(p, 100))
    r = (q - 1) * 100
    assert r.q == 1
    return P(f"Дэлгүүрийн орлого эхний жил ${p}\\%$-иар, хоёр дахь жил өөр хувиар өсөж, хоёр жилд нийт ${tot}\\%$-иар өсчээ. Хоёр дахь жил хэдэн хувиар өссөн бэ?", f"The income of a shop grew by ${p}\\%$ in the first year and by some other percent in the second. Over the two years it grew by ${tot}\\%$ in all. By what percent did it grow in the second year?",
             PC(r), [(PC(tot - p), "subtract-percents", ("Хувиудыг хасжээ. Хоёр дахь жилийн хувь анхны орлогоос биш, нэг жилийн дараах орлогоос бодогдоно.", "The percents were subtracted. The second percent is taken of the income after one year, not of the first income.")),
                     (PC(tot), "whole-for-part", ("Энэ нь хоёр жилийн нийт өсөлт.", "That is the growth over both years.")),
                     (PC(Q(tot, 2)), "average", ("Нийт өсөлтийг $2$-т хуваажээ. Өсөлт нэмэгдэхгүй, үржигдэнэ.", "The total was divided by $2$. Growth multiplies, it does not add."))],
             (f"${dec(1+Q(p,100))} \\cdot b = {dec(1+Q(tot,100))}$, эндээс $b = {dec(q)}$. Хоёр дахь жил ${rat(r)}\\%$-иар өссөн.", f"${dec(1+Q(p,100))} \\cdot b = {dec(1+Q(tot,100))}$, so $b = {dec(q)}$. In the second year it grew by ${rat(r)}\\%$."),
             ("Жил бүрийн үржүүлэгчийг бичээрэй. Хоёр үржүүлэгчийн үржвэр юутай тэнцэх вэ?", "Write the factor of each year. What is the product of the two factors?"),
             [f"Eq((1+Rational({p},100))*(1+{S(r)}/100), 1+Rational({tot},100))"])


@B.kind("figure", 2, [(1000000, 1320000, 50000, 55000), (600000, 693000, 60000, 63000), (800000, 1100000, 40000, 44000)])
def _(s0, s1, c0, c1):
    n0, n1 = Q(s0, c0), Q(s1, c1)
    r = (n1 / n0 - 1) * 100
    assert n0.q == n1.q == r.q == 1
    g = (Q(s1, s0) - 1) * 100
    pr = (Q(c1, c0) - 1) * 100
    T = [table(h, [[a, B_(s0), B_(s1)], [b, B_(c0), B_(c1)]]) for h, a, b in ((["Төгрөгөөр", "Эхэнд", "Одоо"], "Хадгаламж", "Нэг шуудай гурил"), (["In tugriks", "At first", "Now"], "Savings", "One sack of flour"))]
    return P(f"Хүснэгтэд хадгаламж ба гурилын үнийн өсөлтийг үзүүлэв. Энэ хадгаламжаар одоо анхныхаас хэдэн хувиар олон шуудай гурил авч болох вэ?{T[0]}", f"The table shows how some savings and the price of flour have grown. By what percent more sacks of flour can the savings buy now than at first?{T[1]}",
             PC(r), [(PC(g), "inflation-ignored", ("Энэ нь хадгаламжийн өсөлт. Гурил бас үнэтэй болсон.", "That is the growth of the savings. Flour has become dearer too.")),
                     (PC(g - pr), "subtract-percents", ("Хоёр хувийг хасжээ. Үржүүлэгчүүдийг хуваах хэрэгтэй.", "The two percents were subtracted. The factors have to be divided.")),
                     (PC(n1 - n0), "number-for-percent", ("Энэ нь хэдэн шуудайгаар олон болохыг хэлнэ. Хувь биш.", "That is how many more sacks, not the percent."))],
             (f"Эхэнд ${n0}$ шуудай, одоо ${n1}$ шуудай. ${n1} \\div {n0} = {dec(n1/n0)}$ тул ${rat(r)}\\%$-иар олон.", f"At first ${n0}$ sacks, now ${n1}$ sacks. ${n1} \\div {n0} = {dec(n1/n0)}$, so ${rat(r)}\\%$ more."),
             ("Эхэнд, одоо хэдэн шуудай авч болохыг олоорой.", "Find how many sacks the savings buy at first and now."),
             [f"Eq(Rational({s1},{c1})/Rational({s0},{c0}), 1+{S(r)}/100)"])


@B.kind("reverse", 3, [(1000000, 2500), (1000000, 3600), (2000000, 3200)])
def _(p, d):
    r = 200 * sqrt(Q(d, p))
    assert r.is_integer
    r = int(r)
    return P(f"Хоёр банкинд тус бүр ${big(p)}$ төгрөг нэг жил хадгалуулав. Хоёулаа жилийн $r\\%$ хүүтэй. Нэг нь хүүг жилд нэг удаа, нөгөө нь хагас жил тутам нийлмэлжүүлдэг. Жилийн эцэст хоёр дахь банкинд ${d}$ төгрөгөөр илүү болжээ. $r$-г олоорой.", f"${big(p)}$ tugriks is put in each of two banks for one year. Both pay $r\\%$ a year. One compounds once a year and the other every half year. At the end of the year there are ${d}$ tugriks more in the second bank. Find $r$.",
             m(r), [o(Q(r, 2), "half-year-rate", "Энэ нь хагас жилийн хүү. Жилийн хүүг асуусан.", "That is the rate for half a year. The yearly rate is asked for."),
                    o(Q(d * 100, p), "extra-for-rate", f"${d}$ төгрөг нь нийт хүү биш, зөвхөн хоёр банкны ялгаа.", f"The ${d}$ tugriks is only the difference between the banks, not all the interest."),
                    o(2 * r, "doubled-twice", "Хагас жилийн хүүг $2$-оор нэг л удаа үржүүлнэ.", "The half-year rate is doubled only once.")],
             (f"Хагас жилийн хүү $h$ бол $(1 + h)^2 - (1 + 2h) = h^2$. ${big(p)} \\cdot h^2 = {d}$, $h = {dec(Q(r,200))}$. Жилийн хүү ${r}\\%$.", f"With half-year rate $h$ the difference of the factors is $(1 + h)^2 - (1 + 2h) = h^2$. Then ${big(p)} \\cdot h^2 = {d}$, $h = {dec(Q(r,200))}$, and the yearly rate is ${r}\\%$."),
             ("Илүү гарсан мөнгө нь эхний хагас жилийн хүүгээс дахин бодогдсон хүү.", "The extra money is the interest earned on the interest of the first half year."),
             [f"Eq({p}*((1+Rational({r},200))**2-(1+Rational({r},100))), {d})"])


@B.kind("figure", 2, [(8, "1.083287", {1: 1080000, 2: 1081600, 4: 1084322, 12: 1083000}, 4), (12, "1.127497", {1: 1120000, 2: 1123600, 4: 1125509, 12: 1128625}, 12), (6, "1.061837", {1: 1060000, 2: 1059800, 4: 1061364, 12: 1061678}, 2)])
def _(r, e, v, bad):
    assert near(math.exp(r / 100), float(e), 6e-7)
    true = {n: 1e6 * (1 + r / 100 / n) ** n for n in v}
    for n in v:
        assert (abs(true[n] - v[n]) <= 0.51) == (n != bad), (n, true[n])
    simple, cap = 1000000 + r * 10000, int(round(float(e) * 1e6))
    # one row and one row only breaks the order simple <= ... < cap
    order = lambda d: list(d.values()) == sorted(d.values()) and min(d.values()) >= simple and max(d.values()) < cap
    assert [n for n in v if order({k: t for k, t in v.items() if k != n})] == [bad]
    T = [table([h, "$1$", "$2$", "$4$", "$12$"], [[g, *map(B_, v.values())]]) for h, g in (("$n$", "Дүн"), ("$n$", "Amount"))]
    if bad == 2:
        w = (f"$n = 2$ үеийн дүн $n = 1$ үеийнхээс бага байна. Олон удаа нийлмэлжүүлэхэд дүн буурахгүй.", "The amount for $n = 2$ is less than the one for $n = 1$. Compounding more often never gives less.")
    else:
        w = (f"$n = {bad}$ үеийн дүн ${big(cap)}$-аас их байна. Тасралтгүй нийлмэлжүүлсэн дүнгээс хэтэрч болохгүй.".replace(f"${big(cap)}$-аас их", "тасралтгүй үеийн дүнгээс их").replace("Тасралтгүй нийлмэлжүүлсэн дүнгээс хэтэрч болохгүй.", f"Энэ нь боломжгүй: дээд хязгаар нь ${big(cap)}$."), f"The amount for $n = {bad}$ is more than continuous compounding gives. That is impossible: the ceiling is ${big(cap)}$.")
    g = ("Энэ дүн нэг удаа бодсон хүүгийн дүнгээс багагүй, тасралтгүй үеийн дүнгээс бага. Бусад дүнг дарааллаар нь жишээрэй.", "This amount is not less than with one compounding and it is below the continuous one. Compare the other amounts in order.")
    return P(f"${big(1000000)}$ төгрөгийг жилийн ${r}\\%$ хүүтэй нэг жил хадгалуулна. Тасралтгүй нийлмэлжүүлбэл ${big(cap)}$ төгрөг болно. Хүснэгтэд жилд $n$ удаа нийлмэлжүүлсэн дүнг бичсэн боловч нэг дүн нь буруу. Тэр дүн ямар $n$-ийнх вэ?{T[0]}", f"${big(1000000)}$ tugriks is saved for one year at ${r}\\%$ a year. With continuous compounding it becomes ${big(cap)}$ tugriks. The table gives the amount when interest is compounded $n$ times a year, but one amount is wrong. For what $n$ is it?{T[1]}",
             m(bad), [(m(n), "fits-between", g) for n in v if n != bad],
             (f"$n$ ихсэх тусам дүн өсөх боловч тасралтгүй үеийн дүнд хүрэхгүй. {w[0]}", f"As $n$ grows the amount grows, but it stays below the continuous one. {w[1]}"),
             ("Нарийн тооцоо хэрэггүй. Дүнгүүд ямар дарааллаар байрлаж, ямар тооноос хэтрэхгүй байх ёстой вэ?", "No long calculation is needed. In what order must the amounts lie, and what can they not pass?"),
             [f"Abs(1000000*(1+Rational({r},{100*bad}))**{bad} - {v[bad]}) > 100"] + [f"Abs(1000000*(1+Rational({r},{100*n}))**{n} - {v[n]}) < 1" for n in v if n != bad])


@B.kind("figure", 2, [("\\left(1 + \\frac{1}{n}\\right)^{3n}", 3, "(1+1/n)**(3*n)", 0), ("\\left(1 + \\frac{1}{2n}\\right)^{n}", Q(1, 2), "(1+1/(2*n))**n", 1), ("\\left(1 + \\frac{2}{n}\\right)^{n}", 2, "(1+2/n)**n", 2)])
def _(t, k, s, i):
    T = table(["$n$", "$1$", "$10$", "$100$", "$1000$"], [["$\\left(1 + \\frac{1}{n}\\right)^n$", "$2$", "$2.594$", "$2.705$", "$2.717$"]])
    for n, v in ((1, 2), (10, 2.594), (100, 2.705), (1000, 2.717)):
        assert abs((1 + 1 / n) ** n - v) < 5.1e-4
    ek = lambda q: "e" if q == 1 else f"e^{{{rat(q)}}}"
    why = ["$\\left(\\left(1 + \\frac{1}{n}\\right)^{n}\\right)^3$", "$\\left(\\left(1 + \\frac{1}{2n}\\right)^{2n}\\right)^{\\frac{1}{2}}$", "$\\left(\\left(1 + \\frac{1}{n/2}\\right)^{n/2}\\right)^2$"][i]
    return P(f"$n$ өсөх тусам $\\left(1 + \\frac{{1}}{{n}}\\right)^n$ нь $e$ тоо руу ойртдог. $n$ хязгааргүй өсөхөд ${t}$ ямар тоо руу ойртох вэ? $e$-ээр илэрхийлээрэй.{T}", f"As $n$ grows, $\\left(1 + \\frac{{1}}{{n}}\\right)^n$ gets closer and closer to $e$. What number does ${t}$ get closer and closer to as $n$ grows without end? Write it with $e$.{T}",
             m(ek(k)), [o("e", "same-limit", "Энэ илэрхийлэл хүснэгтийнхээс өөр. Хаалтын доторх ба илтгэгчийг тулгаарай.", "This expression is not the one in the table. Compare the bracket and the exponent."),
                        o("1", "inside-only", "Хаалтын доторх нь $1$ рүү ойртох боловч илтгэгч хязгааргүй өснө.", "The bracket gets close to $1$, but the exponent grows without end."),
                        o({3: "3e", Q(1, 2): "\\frac{e}{2}", 2: "2e"}[k], "multiply-for-power", "Илтгэгч дэх үржүүлэгч $e$-г үржүүлэхгүй, зэрэгт дэвшүүлнэ.", "A factor in the exponent does not multiply $e$, it makes a power of $e$.")],
             (f"${t}$ илэрхийллийг {why} гэж бичнэ. Гадна хаалтын доторх нь $e$ рүү ойртох тул хариу ${ek(k)}$.", f"Write ${t}$ as {why}. What stands inside the outer brackets gets close to $e$, so the answer is ${ek(k)}$."),
             ("Хаалтын доторх $1 + \\frac{1}{m}$ хэлбэртэй болбол илтгэгчид яг $m$ хэрэгтэй.", "If the bracket is $1 + \\frac{1}{m}$, the exponent that gives $e$ is exactly $m$."),
             [f"Eq(limit({s}, n, oo), exp({S(k)}))"])


@B.kind("figure", 3, [(6, Q(1, 3), 2, 12, 2), (10, Q(2), 8, 20, 5), (8, Q(1, 2), 4, 16, 4)])
def _(T, k, goal, xm, xs):
    d = int(math.log2(goal))
    t = d * T / k
    X, Y = (0, xm), (0, 4)
    r = math.log(2) / T
    assert near(math.exp(r * float(k) * float(t)), goal)
    fig = tuple(plane(x=X, y=Y, data=True, xStep=xs, yStep=1, xLabel=("t, жил", "t, years")[i], yLabel=("A, сая төгрөг", "A, million tugriks")[i], points=[(0, 1), (T, 2)], paths=curve(lambda x: math.exp(r * x), X, Y)) for i in (0, 1))
    kr = "2r" if k == 2 else f"\\frac{{r}}{{{(1/k).p}}}"
    U = lambda v: (f"{m(v)} жил", f"{m(v)} years")
    return P(f"Зурагт $1$ сая төгрөг жилийн $r$ хүүтэй, тасралтгүй нийлмэлжиж өсөхийг үзүүлэв. Хүү нь ${kr}$ байсан бол $1$ сая төгрөг хэдэн жилд ${goal}$ сая төгрөг болох вэ?", f"The figure shows how $1$ million tugriks grows at a yearly rate $r$ with continuous compounding. If the rate were ${kr}$, in how many years would $1$ million tugriks become ${goal}$ million?",
             U(t), [o(U(d * T * k), "inverse-proportion", "Хүү ба хугацааны хамаарлыг эсрэгээр авчээ. Хүү их бол хугацаа богино.", "The link between rate and time was turned round. A higher rate takes less time."),
                    o(U(d * T), "rate-unchanged", "Энэ нь хүү $r$ хэвээр байх үеийн хугацаа.", "That is the time when the rate stays $r$."),
                    o(U(goal * T / k), "times-exponent", f"Мөнгө ${goal}$ дахин өсөх нь хоёр дахин нэмэгдэх хугацааг ${W(goal, 'ins').split('-')[0].strip('$')}$ дахин авах гэсэн үг биш.", f"Growing to ${goal}$ times as much does not take ${goal}$ times the doubling time.")],
             (f"Графикаас: $r$ хүүтэй бол ${T}$ жилд $2$ дахин өснө. $A = e^{{rt}}$ тул хүү ${kr}$ болоход хоёр дахин өсөх хугацаа ${rat(T/k)}$ жил. ${goal} = 2^{{{d}}}$ тул нийт ${rat(t)}$ жил.", f"From the graph, at rate $r$ the money doubles in ${T}$ years. As $A = e^{{rt}}$, at rate ${kr}$ it doubles in ${rat(T/k)}$ years. Since ${goal} = 2^{{{d}}}$, it takes ${rat(t)}$ years in all."),
             ("Графикаас хоёр дахин өсөх хугацааг уншаарай. $e^{rt}$-д $r$ ба $t$-ийн үржвэр л чухал.", "Read the doubling time from the graph. In $e^{rt}$ only the product of $r$ and $t$ matters."),
             [f"Eq(simplify(exp(log(2)/{T}*{S(k)}*{S(t)})), {goal})"], fig=fig)


@B.kind("modelling", 3, [(2100000, 10, 1210000), (2200000, 20, 1440000), (2050000, 5, 1102500)])
def _(D, r, x):
    q = 1 + Q(r, 100)
    assert (D * q - x) * q == x
    U = lambda v: (f"{B_(v)} төгрөг", f"{B_(v)} tugriks")
    return P(f"Дорж ${big(D)}$ төгрөг зээлэв. Жил бүрийн эцэст үлдсэн өр дээр ${r}\\%$ хүү нэмэгдэнэ. Тэр эхний ба хоёр дахь жилийн эцэст, хүү нэмэгдсэний дараа ижил хэмжээний мөнгө төлөөд өргүй болов. Нэг удаад хэдэн төгрөг төлсөн бэ?", f"Dorj borrowed ${big(D)}$ tugriks. At the end of each year ${r}\\%$ interest is added to what he still owes. At the end of the first year and again of the second, after the interest was added, he paid the same amount, and then he owed nothing. How much did he pay each time?",
             U(x), [o(U(Q(D, 2)), "interest-ignored", "Хүүг огт тооцоогүй байна.", "The interest was left out."),
                    o(U(D * q / 2), "one-year-only", "Хүүг зөвхөн нэг жил тооцжээ. Хоёр дахь жил үлдсэн өр дээр дахин хүү нэмэгдэнэ.", "Interest was counted for one year only. In the second year it is added again to the rest of the debt."),
                    o(U(D * q ** 2), "no-first-payment", "Энэ нь хоёр жил юу ч төлөөгүй үеийн өр.", "That is the debt if nothing is paid for two years.")],
             (f"Нэг удаагийн төлбөр $x$ бол $({big(D)} \\cdot {dec(q)} - x) \\cdot {dec(q)} - x = 0$. Эндээс ${dec(1+q)}x = {big(D*q*q)}$, $x = {big(x)}$.", f"With payment $x$ we get $({big(D)} \\cdot {dec(q)} - x) \\cdot {dec(q)} - x = 0$. So ${dec(1+q)}x = {big(D*q*q)}$ and $x = {big(x)}$."),
             ("Төлбөрийг $x$ гэж тэмдэглээд өрийг жил жилээр нь бичээрэй.", "Call the payment $x$ and write the debt year by year."),
             [f"Eq(({D}*{S(q)}-{x})*{S(q)}-{x}, 0)"], )


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Логарифм, илтгэгчийн урвуу", "Logarithms as inverses"),
         ("$\\log_b y = x$ гэдэг нь $b^x = y$ гэсэн үг. $\\ln$ нь $e$ суурьтай, суурьгүй бичсэн $\\log$ нь $10$ суурьтай.", "$\\log_b y = x$ means $b^x = y$. $\\ln$ has base $e$, and $\\log$ without a base has base $10$."),
         ("Илтгэгч ба логарифм функцийг урвуу функц гэж томьёо, хүснэгт, графикт ашиглах.", "Use exponential and logarithmic functions as inverses in formulas, tables and graphs."),
         ("$b^{\\log_b x} = x$. Логарифмын доторх илэрхийлэл үргэлж эерэг байна.", "$b^{\\log_b x} = x$. The inside of a logarithm is always positive."))


@C.kind("direct", 1, [("5e^{t\\ln 3}", 5, 3, 4, "5*exp(4*log(3))"), ("48e^{-t\\ln 2}", 48, Q(1, 2), 4, "48*exp(-4*log(2))"), ("7e^{2t\\ln 3}", 7, 9, 2, "7*exp(4*log(3))")])
def _(t, a, b, x, s):
    v = a * Q(b) ** x
    return P(f"$N(t) = {t}$ бол $N({x})$ утгыг олоорой.", f"Let $N(t) = {t}$. Find the value of $N({x})$.",
             m(v), [o(a * b * x, "times-exponent", "$e^{t\\ln b}$ нь $b^t$, харин $b \\cdot t$ биш.", "$e^{t\\ln b}$ is $b^t$, not $b \\cdot t$."),
                    o(Q(b) ** x, "factor-forgotten", "Өмнөх үржүүлэгчийг мартжээ.", "The factor in front was forgotten."),
                    o((a * b) ** x, "factor-in-power", "Зэрэгт зөвхөн суурь дэвшинэ. Өмнөх үржүүлэгч дэвшихгүй.", "Only the base is raised to the power, not the factor in front.")],
             (f"$e^{{\\ln c}} = c$ тул $N(t) = {a} \\cdot {ba(b)}^t$. $N({x}) = {a} \\cdot {ba(b)}^{x} = {rat(v)}$.", f"Since $e^{{\\ln c}} = c$, $N(t) = {a} \\cdot {ba(b)}^t$. So $N({x}) = {a} \\cdot {ba(b)}^{x} = {rat(v)}$."),
             ("Зэргийг $\\left(e^{\\ln c}\\right)^t$ хэлбэрт оруулаарай.", "Bring the power to the form $\\left(e^{\\ln c}\\right)^t$."), [f"Eq(simplify({s}), {S(v)})"])


@C.kind("figure", 2, [(2, 2, 3, [1, 2, 4, 8], 64, 16), (3, -3, 10, [1, 3, 9, 27], 243, 81), (2, 4, -3, [2, 4, 8, 16], Q(1, 2), 1)])
def _(b, p, q, xs, X, mid):
    f = lambda x: p * Integer(round(math.log(float(x)) / math.log(b))) + q
    e = int(f(X) - q) // p
    ys = [f(x) for x in xs]
    T = table(["$x$", *map(m, xs)], [["$y$", *map(m, ys)]])
    i = -1 if X > 1 else 0
    (x1, y1), (x2, y2) = ((xs[-2], ys[-2]), (xs[-1], ys[-1])) if X > 1 else ((xs[0], ys[0]), (xs[1], ys[1]))
    slope = Q(int(y2 - y1), x2 - x1)
    Xt = rat(X) if Q(X).q == 1 else f"\\left({rat(X)}\\right)"
    linv = int(y2) + slope * (X - x2)
    return P(f"Хүснэгтэд $y = p \\cdot \\log_{{{b}}} x + q$ функцийн утгуудыг өгчээ. $x = {rat(X)}$ үеийн $y$-ийг олоорой.{T}", f"The table gives values of a function $y = p \\cdot \\log_{{{b}}} x + q$. Find $y$ when $x = {rat(X)}$.{T}",
             m(f(X)), [o(f(mid), "stopped-early", f"Энэ нь $x = {mid}$ үеийн утга. Цааш үргэлжлүүлээрэй.", f"That is the value at $x = {mid}$. Go on."),
                       o(linv, "linear", "Шулуун шугамаар үргэлжлүүлжээ. $x$ ижил тоогоор үржигдэхэд $y$ ижил тоогоор өөрчлөгддөг.", "The table was continued along a straight line. Here $y$ changes by the same amount each time $x$ is multiplied by the same number."),
                       o(e, "log-only", f"Энэ нь зөвхөн $\\log_{{{b}}} {Xt}$. $p$ ба $q$-г тооцоогүй байна.", f"That is only $\\log_{{{b}}} {Xt}$. The $p$ and $q$ were left out.")],
             (f"$x$ нь ${b}$ дахин ихсэх бүрд $y$ нь ${abs(p)}$-аар {'ихэсдэг' if p > 0 else 'багасдаг'}: $p = {p}$, $q = {q}$. $\\log_{{{b}}} {Xt} = {e}$ тул $y = {p} \\cdot {'(' + str(e) + ')' if e < 0 else e} {sg(q)} = {f(X)}$.".replace(f"${abs(p)}$-аар", W(abs(p), "ins")), f"Each time $x$ becomes ${b}$ times as large, $y$ goes {'up' if p > 0 else 'down'} by ${abs(p)}$: $p = {p}$, $q = {q}$. As $\\log_{{{b}}} {Xt} = {e}$, $y = {p} \\cdot {'(' + str(e) + ')' if e < 0 else e} {sg(q)} = {f(X)}$."),
             (f"$x$-ийг ${b}$ дахин ихэсгэх бүрд $y$ хэдээр өөрчлөгдөж байна вэ?", f"By how much does $y$ change each time $x$ becomes ${b}$ times as large?"),
             [f"Eq(simplify({p}*log({S(X)})/log({b})+({q})), {f(X)})"] + [f"Eq(simplify({p}*log({x})/log({b})+({q})), {y})" for x, y in zip(xs, ys)])


@C.kind("figure", 3, [(100, 2, 3, 6400, 800), (50, 3, 4, 36450, 4050), (800, Q(1, 2), 2, 50, 400)])
def _(a, b, h, u, v):
    st = lambda n: int(round(math.log(n / a) / math.log(float(b))))
    assert a * Q(b) ** st(u) == u and a * Q(b) ** st(v) == v
    k = st(u) - st(v)
    N = [a * Q(b) ** i for i in range(3)]
    T = table(["$t$", "$0$", f"${h}$", f"${2*h}$"], [["$N(t)$", *map(m, N)]])
    ratio = max(Q(u, v), Q(v, u))
    U = lambda q: (f"{m(q)} цаг", f"{m(q)} hours")
    return P(f"Бодисын хэмжээ $N(t)$ (г) илтгэгч функцээр өөрчлөгдөнө. Энд $t$ нь цагаар хэмжсэн хугацаа. $T$ нь $N$-ийн урвуу функц. $T({big(u)}) - T({big(v)})$ ялгаврыг олоорой.{T}", f"The amount $N(t)$ of a substance, in grams, changes exponentially with the time $t$ in hours. $T$ is the inverse of $N$. Find the difference $T({big(u)}) - T({big(v)})$.{T}",
             U(k * h), [o(U(k), "count-as-time", "Энэ нь алхмын тоо. Нэг алхам хэдэн цаг үргэлжлэхийг хүснэгтээс хараарай.", "That is the number of steps. See in the table how many hours one step lasts."),
                        o(U(ratio * h), "times-exponent", f"Хэмжээ ${ratio}$ дахин өөрчлөгдөх нь ${ratio}$ алхам биш.", f"A change by a factor of ${ratio}$ does not take ${ratio}$ steps."),
                        o(U(st(u) * h), "first-only", f"Энэ нь $T({big(u)})$. $T({big(v)})$-г хасаагүй байна.", f"That is $T({big(u)})$. $T({big(v)})$ was not subtracted.")],
             (f"$T$ нь тухайн хэмжээнд хүрэх хугацааг хэлнэ. ${h}$ цаг бүрд хэмжээ {'$2$ дахин багасна' if b < 1 else f'${b}$ дахин ихэснэ'}. ${big(v)}$ г-аас ${big(u)}$ г болоход ${k}$ алхам, өөрөөр хэлбэл ${k*h}$ цаг.", f"$T$ gives the time at which an amount is reached. Every ${h}$ hours the amount becomes {'$2$ times smaller' if b < 1 else f'${b}$ times larger'}. From ${big(v)}$ g to ${big(u)}$ g it takes ${k}$ steps, that is ${k*h}$ hours."),
             ("$T$-ийн оролт нь хэмжээ, гаралт нь хугацаа. Хоёр хэмжээний харьцааг олоорой.", "The input of $T$ is an amount and its output is a time. Find the ratio of the two amounts."),
             [f"Eq(simplify({h}*log(Rational({u},{v}))/log({S(b)})), {k*h})"])


@C.kind("multi-step", 3, [
    ("\\log_2 (\\log_3 (\\log_5 x))", "x > 5", 5, None, [lambda x: math.log(x, 5), lambda x: math.log(x, 3), lambda x: math.log(x, 2)],
     [("x > 0", "innermost-only", "Зөвхөн хамгийн дотор талын логарифмын нөхцөлийг шалгажээ.", "Only the condition of the innermost logarithm was checked."), ("x > 1", "one-layer-missed", "$x > 1$ үед $\\log_5 x$ эерэг. Гэхдээ $\\log_3 (\\log_5 x)$ бас эерэг байх ёстой.", "For $x > 1$, $\\log_5 x$ is positive. But $\\log_3 (\\log_5 x)$ has to be positive too."), ("x > 125", "one-for-zero", "$\\log_3 (\\log_5 x)$ нь $1$-ээс биш, $0$-ээс их байхад хангалттай.", "It is enough for $\\log_3 (\\log_5 x)$ to be greater than $0$, not $1$.")],
     "$\\log_3 (\\log_5 x) > 0$, иймд $\\log_5 x > 1$, $x > 5$.", "$\\log_3 (\\log_5 x) > 0$, so $\\log_5 x > 1$ and $x > 5$."),
    ("\\log_3 (\\log_2 (x - 6))", "x > 7", 7, None, [lambda x: math.log(x - 6, 2), lambda x: math.log(x, 3)],
     [("x > 0", "inside-ignored", "Логарифмын дотор $x$ биш, $x - 6$ байна.", "Inside the logarithm there is $x - 6$, not $x$."), ("x > 6", "innermost-only", "Зөвхөн дотор талын логарифмын нөхцөлийг шалгажээ.", "Only the condition of the inner logarithm was checked."), ("x > 8", "one-for-zero", "$\\log_2 (x - 6)$ нь $1$-ээс биш, $0$-ээс их байхад хангалттай.", "It is enough for $\\log_2 (x - 6)$ to be greater than $0$, not $1$.")],
     "$\\log_2 (x - 6) > 0$, иймд $x - 6 > 1$, $x > 7$.", "$\\log_2 (x - 6) > 0$, so $x - 6 > 1$ and $x > 7$."),
    ("\\log_5 \\left(\\log_{\\frac{1}{3}} x\\right)", "0 < x < 1", 0, 1, [lambda x: math.log(x) / math.log(1 / 3), lambda x: math.log(x, 5)],
     [("x > 0", "innermost-only", "Зөвхөн дотор талын логарифмын нөхцөлийг шалгажээ.", "Only the condition of the inner logarithm was checked."), ("x > 1", "small-base", "Суурь $1$-ээс бага тул $x > 1$ үед дотор талын логарифм сөрөг.", "The base is less than $1$, so for $x > 1$ the inner logarithm is negative."), ("0 < x < \\frac{1}{3}", "one-for-zero", "Дотор талын логарифм $1$-ээс биш, $0$-ээс их байхад хангалттай.", "It is enough for the inner logarithm to be greater than $0$, not $1$.")],
     "$\\log_{\\frac{1}{3}} x > 0$. Суурь $1$-ээс бага тул $0 < x < 1$.", "$\\log_{\\frac{1}{3}} x > 0$. The base is less than $1$, so $0 < x < 1$.")])
def _(f, ans, lo, hi, fs, wrong, w1, w2):
    def ok(x):
        for g in fs:
            try:
                x = g(x)
            except ValueError:
                return False
        return True
    for i in range(1, 400):
        x = i / 20 + 0.013
        assert ok(x) == (x > lo and (hi is None or x < hi)), (f, x)
    return P(f"$y = {f}$ функцийн тодорхойлогдох мужийг тэнцэтгэл бишээр бичээрэй.", f"Write the domain of $y = {f}$ as an inequality.",
             m(ans), [o(*w) for w in wrong], (w1, w2), ("Гаднаас нь эхлээрэй. Гадна талын логарифмын доторх нь ямар байх ёстой вэ?", "Start from the outside. What must stand inside the outer logarithm?"),
             [["Eq(log(log(5)/log(5))/log(3), 0)", "log(log(6)/log(5))/log(3) > 0"], ["Eq(log(7-6)/log(2), 0)", "log(8-6)/log(2) > 0"], ["Eq(log(1)/log(Rational(1,3)), 0)", "log(Rational(1,2))/log(Rational(1,3)) > 0"]][[5, 7, 0].index(lo)])


@C.kind("figure", 3, [(Q(2), "\\sqrt{2}", "4", "\\frac{1}{2}", "2**Rational(1,2)"), (Q(1, 2), "\\frac{1}{4}", "\\frac{\\sqrt{2}}{2}", "2", "Rational(1,4)"), (Q(5), "\\sqrt[5]{5}", "3125", "\\frac{1}{5}", "5**Rational(1,5)")])
def _(p, b, pp, inv, s):
    bv = float(p) ** (1 / float(p))
    X = {2: (-1, 5), 5: (-1, 7)}.get(p, (-1, 2))
    Y = X
    st = {} if p > 1 else {"xStep": 0.5, "yStep": 0.5}
    return P("Зурагт $y = b^x$ ба $y = \\log_b x$ функцийн графикийг өгчээ. $P$ нь тэдний нэг ерөнхий цэг. $b$-ийн яг утгыг олоорой.", "The figure shows the graphs of $y = b^x$ and $y = \\log_b x$. $P$ is a point that lies on both. Find the exact value of $b$.",
             m(b), [o(p, "coordinate-for-base", "Энэ нь $P$ цэгийн координат. Суурь биш.", "That is a coordinate of $P$, not the base."),
                    o(pp, "power-for-root", f"$b^{{{rat(p)}}} = {rat(p)}$ гэсэн нөхцөлийг орлуулж шалгаарай. Энэ утга хангахгүй.", f"Check the condition $b^{{{rat(p)}}} = {rat(p)}$. This value does not satisfy it."),
                    o(inv, "reciprocal", "Урвуу тоо авчээ. Урвуу функц ба урвуу тоо өөр ойлголт.", "The reciprocal was taken. An inverse function and a reciprocal are different things.")],
             (f"$P$ цэг нь $\\left({rat(p)},\\ {rat(p)}\\right)$ тул $b^{{{rat(p)}}} = {rat(p)}$. Эндээс $b = {b}$.", f"$P$ is the point $\\left({rat(p)},\\ {rat(p)}\\right)$, so $b^{{{rat(p)}}} = {rat(p)}$. Hence $b = {b}$."),
             ("$P$ цэгийн координатыг уншаад $y = b^x$-д орлуулаарай.", "Read the coordinates of $P$ and put them into $y = b^x$."),
             [f"Eq(({s})**({S(p)}), {S(p)})"], fig=plane(x=X, y=Y, points=[(float(p), float(p), "P")], **two(curve(pw(bv), X, Y, 200), curve(lg(bv), X, Y, 400)), **st))


@C.kind("figure", 2, [(2, 4, "A", 5, 25, 10, "\\sqrt{5}"), (2, 8, "A", 3, 27, 9, "\\sqrt[3]{3}"), (3, 27, "B", 8, 2, Q(8, 3), "512")])
def _(b1, b2, giv, x, r, lin_, back):
    k = int(round(math.log(b2) / math.log(b1)))
    ask = "B" if giv == "A" else "A"
    h = 1.6
    xa, xb = 2 ** h, 2 ** (h * 2)
    fig = sketch([(lg(2), "accent"), (lg(4), "blue")], [seg("l0", "l1", dashed=True)], {"A": (xa, h), "B": (xb, h), "l0": (0, h), "l1": (12.5, h)}, (-1.2, 13), (-1.2, 2.4), ("A", "B"))
    for q in fig["geo"]["points"]:  # stretch the height so that the two curves stand apart
        q["y"] = round(q["y"] * 2.1, 4)
    d = (f"$A$ цэг $y = \\log_{{{b1}}} x$ график дээр, $B$ цэг $y = \\log_{{{b2}}} x$ график дээр", f"$A$ is on the graph of $y = \\log_{{{b1}}} x$ and $B$ on the graph of $y = \\log_{{{b2}}} x$")
    big_ = giv == "A"
    return P(f"Зурагт хэвтээ шулуун хоёр графикийг огтолно: {d[0]} байна. ${giv}$ цэгийн $x$ координат ${x}$ бол ${ask}$ цэгийн $x$ координатыг олоорой. Зураг масштабгүй.", f"In the figure a horizontal line cuts two graphs: {d[1]}. The $x$-coordinate of ${giv}$ is ${x}$. Find the $x$-coordinate of ${ask}$. Not to scale.",
             m(r), [o(lin_, "multiply-for-power", f"${b2} = {b1}^{{{k}}}$ бол $x$ координатыг ${k}$-д үржүүлэх эсвэл хуваах биш, харин зэрэг эсвэл язгуур авах хэрэгтэй.".replace(f"${k}$-д", W(k, "ins")), f"${b2} = {b1}^{{{k}}}$ calls for a power or a root of the $x$-coordinate, not for multiplying or dividing by ${k}$."),
                    o(back, "reversed", "Аль координат нь нөгөөгийнхөө зэрэг болохыг солижээ. Зурагт $B$ нь $A$-аас баруун талд байна.", "It was turned round which coordinate is a power of the other. In the figure $B$ lies to the right of $A$."),
                    o(x, "same-point", "Хоёр цэгийн өндөр ижил, харин $x$ координат нь өөр.", "The two points have the same height, but not the same $x$-coordinate.")],
             (f"Хоёр цэгийн өндөр $h$ ижил: $x_A = {b1}^h$, $x_B = {b2}^h = \\left({b1}^h\\right)^{{{k}}} = x_A^{{{k}}}$. {f'$x_B = {x}^{{{k}}} = {r}$' if big_ else f'$x_A^{{{k}}} = {x}$, $x_A = {r}$'}.", f"Both points have the same height $h$: $x_A = {b1}^h$ and $x_B = {b2}^h = \\left({b1}^h\\right)^{{{k}}} = x_A^{{{k}}}$. {f'$x_B = {x}^{{{k}}} = {r}$' if big_ else f'$x_A^{{{k}}} = {x}$, $x_A = {r}$'}."),
             ("Нийтлэг өндрийг $h$ гэж тэмдэглээд хоёр координатыг зэргээр бичээрэй.", "Call the common height $h$ and write both coordinates as powers."),
             [f"Eq(simplify(log({x})/log({b1 if big_ else b2}) - log({r})/log({b2 if big_ else b1})), 0)"], fig=fig)


@C.kind("figure", 2, [(Q(1, 2), 2, 2), (-2, 5, 3), (Q(1, 3), 2, 5)])
def _(k, c, b):
    x1, z = (1 - c) / Q(k), -c / Q(k)
    xb = (b - c) / Q(k)
    assert k * x1 + c == 1
    G = (-6, 6)
    return P(f"Зурагт $y = g(x)$ шулууныг өгчээ. $y = \\log_{{{b}}} g(x)$ функцийн график $x$ тэнхлэгийг ямар $x$-д огтлох вэ?", f"The figure shows the line $y = g(x)$. At which $x$ does the graph of $y = \\log_{{{b}}} g(x)$ cross the $x$-axis?",
             m(x1), [o(z, "asymptote", "Энэ $x$-д $g(x) = 0$ тул логарифм тодорхойлогдохгүй. Тэнд босоо асимптот байна.", "Here $g(x) = 0$, so the logarithm is not defined. There is a vertical asymptote there."),
                     o(xb, "log-one", "Энэ $x$-д логарифм $0$ биш, $1$ гарна.", "For this $x$ the logarithm is $1$, not $0$."),
                     o(c, "y-intercept", "Энэ нь $g(0)$, шулуун $y$ тэнхлэгийг огтлох өндөр.", "That is $g(0)$, the height at which the line crosses the $y$-axis.")],
             (f"$\\log_{{{b}}} g(x) = 0$ байхын тулд $g(x) = 1$ байна. Шулуун ийм өндөрт $x = {rat(x1)}$ үед хүрнэ.", f"$\\log_{{{b}}} g(x) = 0$ means $g(x) = 1$. The line has this height at $x = {rat(x1)}$."),
             ("Ямар тооны логарифм тэгтэй тэнцүү вэ? Тэр өндрийг шулуун дээр олоорой.", "Which number has logarithm zero? Find that height on the line."),
             [f"Eq(log({S(k)}*({S(x1)})+{c}), 0)"], fig=plane(lines=[(k, c)]))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Дасгал: логарифмыг хувиргах", "Drill: rewriting logarithms"),
         ("Нэг суурьт шилжүүлж, чанар бүрийг алхам алхмаар хэрэглэнэ.", "Move to one base and use the laws one step at a time."),
         ("Суурийг өөрчлөх, логарифмын чанарыг хоёр тийш нь хэрэглэх.", "Change the base and use the log laws in both directions."),
         ("$\\log_b MN = \\log_b M + \\log_b N$, $\\log_b \\frac{M}{N} = \\log_b M - \\log_b N$, $\\log_b M^p = p\\log_b M$.", "$\\log_b MN = \\log_b M + \\log_b N$, $\\log_b \\frac{M}{N} = \\log_b M - \\log_b N$, $\\log_b M^p = p\\log_b M$."))


@D.kind("direct", 1, [(12, 3, "b^3"), (5, Q(1, 2), "\\sqrt{b}"), (6, -2, "\\frac{1}{b^2}")])
def _(n, k, base):
    v = Q(n) / k
    for b in (2.0, 0.7, 5.0):
        assert near(math.log(b ** n) / math.log(b ** float(k)), v)
    assert len({v, Q(n) * k, Q(n), Q(n) - k}) == 4
    return P(f"$\\log_b N = {n}$ бол $\\log_{{{base}}} N$ логарифмын утгыг олоорой.", f"Let $\\log_b N = {n}$. Find the value of $\\log_{{{base}}} N$.",
             m(v), [o(n * k, "multiply-for-divide", "Логарифмыг суурийн илтгэгчээр үржүүлжээ. $N$-ийг шинэ суурийн зэрэг болгож бичээд шалгаарай.", "The logarithm was multiplied by the exponent of the base. Write $N$ as a power of the new base and check."),
                    o(n, "bases-differ", "Суурь өөрчлөгдсөн тул логарифмын утга ч өөрчлөгдөнө.", "The base has changed, so the value of the logarithm changes too."),
                    o(n - Q(k), "subtract-exponents", "Илтгэгчүүдийг хасжээ. Зэргийг зэрэгт дэвшүүлэхэд илтгэгчүүд үржигддэг.", "The exponents were subtracted. When a power is raised to a power, the exponents are multiplied.")],
             (f"$N = b^{{{n}}} = \\left({base}\\right)^{{{rat(v)}}}$ тул $\\log_{{{base}}} N = {rat(v)}$.", f"$N = b^{{{n}}} = \\left({base}\\right)^{{{rat(v)}}}$, so $\\log_{{{base}}} N = {rat(v)}$."),
             (f"$N$-ийг эхлээд $b$-ийн зэргээр, дараа нь ${base}$ илэрхийллийн зэргээр бичээрэй.", f"Write $N$ first as a power of $b$ and then as a power of ${base}$."), [f"Eq(({S(Q(k))})*({S(v)}), {n})"])


@D.kind("conceptual", 1, [(2, 3), (3, 2), (10, 2)])
def _(b, n):
    v = b ** (n + 1) - b ** n
    lb = L(b, "N")
    ten = (" Энд $\\log$ нь $10$ суурьтай.", " Here $\\log$ has base $10$.") if b == 10 else ("", "")
    return P(f"${n} \\le {lb} < {n+1}$ байх хэдэн бүхэл $N$ тоо байдаг вэ?{ten[0]}", f"How many whole numbers $N$ satisfy ${n} \\le {lb} < {n+1}$?{ten[1]}",
             m(v), [o(b ** (n + 1), "lower-end-forgotten", f"Доод хязгаар мартагджээ. $N$ нь хамгийн багадаа ${b**n}$.", f"The lower end was forgotten. $N$ is at least ${b**n}$."),
                    o(v + 1, "off-by-one", f"$N = {b**(n+1)}$ үед логарифм яг ${n+1}$ болно. Энэ нь орохгүй.", f"For $N = {b**(n+1)}$ the logarithm is exactly ${n+1}$, which is not allowed."),
                    o(v - 1, "off-by-one", f"$N = {b**n}$ үед логарифм яг ${n}$ болно. Энэ нь орно.", f"For $N = {b**n}$ the logarithm is exactly ${n}$, which is allowed.")],
             (f"${b}^{{{n}}} \\le N < {b}^{{{n+1}}}$, өөрөөр хэлбэл ${b**n} \\le N < {b**(n+1)}$. Ийм ${b**(n+1)} - {b**n} = {v}$ тоо бий.", f"${b}^{{{n}}} \\le N < {b}^{{{n+1}}}$, that is ${b**n} \\le N < {b**(n+1)}$. There are ${b**(n+1)} - {b**n} = {v}$ such numbers."),
             ("Логарифмгүй, зэргээр бичээрэй.", "Write it with powers, without a logarithm."), [f"Eq({b}**{n+1}-{b}**{n}, {v})", f"Eq({b}**{n}, {b**n})"])


@D.kind("multi-step", 2, [(2, 5, 40, "200"), (3, 7, 63, "441"), (5, 50, 2, "100")])
def _(b, x, y, prod):
    v = Q(y, x)
    e = int(round(math.log(float(v)) / math.log(b)))
    assert Q(b) ** e == v and x * y == int(prod)
    t = f"\\log_{{\\frac{{1}}{{{b}}}}} {x} + \\log_{{{b}}} {y}"
    return P(f"${t}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${t}$.",
             m(e), [o(-e, "sign", "Ялгаврын дарааллыг солижээ. Аль логарифм хасагдахыг шалгаарай.", "The subtraction was done the wrong way round. Check which logarithm is subtracted."),
                    o(f"\\log_{{{b}}} {prod}", "different-bases", "Суурь нь өөр хоёр логарифмыг шууд нэмжээ. Эхлээд нэг суурьт шилжүүлнэ.", "Two logarithms with different bases were added directly. First bring them to one base."),
                    o(v, "inside-for-log", "Энэ нь логарифмын доторх тоо. Логарифмыг нь бодоорой.", "That is the number inside the logarithm. Now take its logarithm.")],
             (f"$\\log_{{\\frac{{1}}{{{b}}}}} {x} = -\\log_{{{b}}} {x}$ тул илэрхийлэл нь $\\log_{{{b}}} {F(y, x)} = \\log_{{{b}}} {rat(v) if v.q == 1 else rat(v)} = {e}$.", f"Since $\\log_{{\\frac{{1}}{{{b}}}}} {x} = -\\log_{{{b}}} {x}$, the expression is $\\log_{{{b}}} {F(y, x)} = \\log_{{{b}}} {rat(v)} = {e}$."),
             (f"$\\frac{{1}}{{{b}}} = {b}^{{-1}}$ гэдгийг ашиглаад эхний логарифмыг ${b}$ суурьт шилжүүлээрэй.", f"Use $\\frac{{1}}{{{b}}} = {b}^{{-1}}$ to bring the first logarithm to base ${b}$."),
             [f"Abs(log({x})/log(Rational(1,{b}))+log({y})/log({b})-({e})) < Rational(1,10**9)", f"Eq({y}, {x}*{S(Q(b)**e)})"])


@D.kind("reverse", 3, [(6, 12, 3, "2p - q", (2, -1), [("q - p", "2"), ("p - q", "\\frac{1}{2}"), ("p + q", "72")]),
                       (6, 24, 9, "3p - q", (3, -1), [("q - p", "4"), ("2p - q", "\\frac{3}{2}"), ("p + q", "144")]),
                       (12, 18, 2, "\\frac{2p - q}{3}", (Q(2, 3), Q(-1, 3)), [("2p - q", "8"), ("q - p", "\\frac{3}{2}"), ("p + q", "216")])])
def _(u, v, w, ans, co, wrong):
    why = {3: f"$3 = \\frac{{6^2}}{{12}}$ тул $\\log_b 3 = 2p - q$.", 9: f"$9 = \\frac{{6^3}}{{24}}$ тул $\\log_b 9 = 3p - q$.", 2: "$\\frac{12^2}{18} = 8 = 2^3$ тул $3\\log_b 2 = 2p - q$, $\\log_b 2 = \\frac{2p - q}{3}$."}[w]
    en = {3: "$3 = \\frac{6^2}{12}$, so $\\log_b 3 = 2p - q$.", 9: "$9 = \\frac{6^3}{24}$, so $\\log_b 9 = 3p - q$.", 2: "$\\frac{12^2}{18} = 8 = 2^3$, so $3\\log_b 2 = 2p - q$ and $\\log_b 2 = \\frac{2p - q}{3}$."}[w]
    return P(f"$\\log_b {u} = p$, $\\log_b {v} = q$ бол $\\log_b {w}$-ийг $p$, $q$-ээр илэрхийлээрэй.".replace(f"$\\log_b {w}$-ийг", f"$\\log_b {w}$ логарифмыг"), f"Let $\\log_b {u} = p$ and $\\log_b {v} = q$. Write $\\log_b {w}$ in terms of $p$ and $q$.",
             m(ans), [o(t, "wrong-combination", f"Энэ нь $\\log_b {x}$-тэй тэнцүү.".replace(f"$\\log_b {x}$-тэй", f"$\\log_b {x}$ логарифмтай"), f"That equals $\\log_b {x}$.") for t, x in wrong],
             (why, en), (f"${8 if w == 2 else w}$ тоог ${u}$ ба ${v}$ тооны зэргүүдийг үржүүлж, хуваах замаар гаргаарай.", f"Get ${8 if w == 2 else w}$ from powers of ${u}$ and ${v}$ by multiplying and dividing."),
             [f"Eq({u}**({S(co[0]*3)})*{v}**({S(co[1]*3)}), {w}**3)"])


@D.kind("figure", 2, [("1.08", 10, "0.0334", [("1.80", "0.2553"), ("2.00", "0.3010"), ("2.16", "0.3345"), ("2.32", "0.3655")], 2, "10.8"), ("1.12", 6, "0.0492", [("1.72", "0.2355"), ("1.82", "0.2601"), ("1.97", "0.2945"), ("2.12", "0.3263")], 2, "6.72"), ("1.05", 20, "0.0212", [("2.00", "0.3010"), ("2.50", "0.3979"), ("2.65", "0.4232"), ("2.80", "0.4472")], 2, "21")])
def _(q, n, l, tb, i, pr):
    assert abs(math.log10(float(q)) - float(l)) < 5.1e-5 and all(abs(math.log10(float(a)) - float(b)) < 5.1e-5 for a, b in tb)
    s = Q(l) * n
    d = [abs(Q(b) - s) for _, b in tb]
    assert d.index(min(d)) == i and abs(float(q) ** n - float(tb[i][0])) < 0.006
    ans = tb[i][0]
    simp = f"{1 + n * (float(q) - 1):.2f}"
    assert simp in [a for a, _ in tb]
    T = table(["$x$", *(f"${a}$" for a, _ in tb)], [["$\\log x$", *(f"${b}$" for _, b in tb)]])
    return P(f"Тооцоолуургүй үед зэргийг логарифмын хүснэгтээр олдог байжээ. $\\log {q} \\approx {l}$. ${q}^{{{n}}}$ тооны ойролцоо утгыг хүснэгтээс олоорой.{T}", f"Before calculators, powers were found with a table of logarithms. $\\log {q} \\approx {l}$. Use the table to find the approximate value of ${q}^{{{n}}}$.{T}",
             m(ans), [o(simp, "simple-interest", "Хувиудыг нэмжээ. Зэрэг бол давтан үржүүлэх үйлдэл.", "The percents were added. A power is repeated multiplication."),
                      o(pr, "multiply-for-power", "Суурийг илтгэгчээр үржүүлжээ.", "The base was multiplied by the exponent."),
                      o(dec(s), "log-for-number", "Энэ нь хариуны логарифм. Хүснэгтээс тоог нь олоорой.", "That is the logarithm of the answer. Find the number itself in the table.")],
             (f"$\\log {q}^{{{n}}} = {n} \\cdot \\log {q} \\approx {dec(s)}$. Хүснэгтэд үүнд хамгийн ойр логарифм ${tb[i][1]}$, харгалзах тоо нь ${ans}$.", f"$\\log {q}^{{{n}}} = {n} \\cdot \\log {q} \\approx {dec(s)}$. The closest logarithm in the table is ${tb[i][1]}$, and its number is ${ans}$."),
             ("Эхлээд зэргийн логарифмыг олоорой.", "First find the logarithm of the power."), [f"Abs({n}*Rational('{l}') - Rational('{tb[i][1]}')) < Rational(1,900)", f"Abs(Rational('{q}')**{n} - Rational('{ans}')) < Rational(1,100)"])


@D.kind("multi-step", 2, [(2, "8 \\cdot 4^x", 2, 3, 8, 4), (3, "\\frac{9^x}{3}", 2, -1, Q(1, 3), 9), (2, "4 \\cdot \\left(\\frac{1}{2}\\right)^x", -1, 2, 4, Q(1, 2))])
def _(b, g, k, c, C0, B0):
    return P(f"$f(x) = \\log_{{{b}}} x$, $g(x) = {g}$. $f(g(x))$ илэрхийллийг $kx + m$ хэлбэрээр, логарифмгүй бичээрэй.", f"Let $f(x) = \\log_{{{b}}} x$ and $g(x) = {g}$. Write $f(g(x))$ without logarithms, in the form $kx + m$.",
             m(lin(k, c)), [o(lin(k * c, 0), "logs-multiplied", "Үржвэрийн логарифм нь логарифмуудын нийлбэр. Үржвэр биш.", "The logarithm of a product is the sum of the logarithms, not their product."),
                            o(lin(k, C0), "log-forgotten", "$x$-гүй үржүүлэгчээс логарифм аваагүй байна.", "The logarithm of the factor without $x$ was not taken."),
                            o(lin(B0, c), "log-forgotten", "$x$-ийн өмнө суурийг өөрийг нь бичжээ. Түүний логарифмыг бичнэ.", "The base itself was written in front of $x$. Its logarithm belongs there.")],
             (f"$\\log_{{{b}}} \\left({g}\\right) = {lin(k, c)}$, учир нь $\\log_{{{b}}} {ba(B0)} = {k}$, $\\log_{{{b}}} {ba(C0)} = {c}$.", f"$\\log_{{{b}}} \\left({g}\\right) = {lin(k, c)}$, because $\\log_{{{b}}} {ba(B0)} = {k}$ and $\\log_{{{b}}} {ba(C0)} = {c}$."),
             ("Үржвэрийн чанарыг, дараа нь зэргийн чанарыг хэрэглээрэй.", "Use the product law and then the power law."),
             [f"Eq({S(C0)}*{S(B0)}**{x}, {b}**({k*x+c}))" for x in (0, 1, 3)])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Илтгэгч тэгшитгэл", "Exponential equations"),
         ("Боломжтой бол нэг суурьт шилжүүлнэ. Шийдийн тоог графикаас харна.", "Match the bases when you can. Read the number of solutions from the graph."),
         ("Илтгэгч тэгшитгэл, системийг бодож, шийдийн тоог графикаар тогтоох.", "Solve exponential equations and systems, and use graphs to find how many solutions there are."),
         ("$b > 0$, $b \\ne 1$ үед $b^m = b^n$ бол $m = n$.", "If $b > 0$, $b \\ne 1$ and $b^m = b^n$, then $m = n$."))


@E.kind("multi-step", 1, [
    ("2^x = 5", "8^{x - 1}", "\\frac{125}{8}", "125", "\\frac{5}{8}", "117", "\\frac{(2^x)^3}{8} = \\frac{5^3}{8}", "Eq(Rational(5**3,8), Rational(125,8))", ("$8^{x-1}$ бол $8^x$-ээс $8$-ыг хассан тоо биш, $8$-д хуваасан тоо.", "$8^{x-1}$ is $8^x$ divided by $8$, not $8^x$ minus $8$."), "exp(3*log(5)-log(8))"),
    ("3^x = 2", "9^{x + 1}", "36", "4", "18", "13", "(3^x)^2 \\cdot 9 = 2^2 \\cdot 9", None, ("$9^{x+1}$ бол $9^x$ дээр $9$-ийг нэмсэн тоо биш, $9$-өөр үржүүлсэн тоо.", "$9^{x+1}$ is $9^x$ times $9$, not $9^x$ plus $9$."), "exp(2*log(2)+log(9))"),
    ("4^x = 9", "2^{x + 3}", "24", "3", "72", "11", "\\sqrt{4^x} \\cdot 8 = 3 \\cdot 8", None, ("$2^{x+3}$ бол $2^x$ дээр $8$-ыг нэмсэн тоо биш, $8$-аар үржүүлсэн тоо.", "$2^{x+3}$ is $2^x$ times $8$, not $2^x$ plus $8$."), "exp(log(9)/2+log(8))")])
def _(given, ask, r, noshift, nopow, add, why, _c, addw, chk):
    v = {"\\frac{125}{8}": Q(125, 8)}.get(r) or Q(r)
    return P(f"${given}$ бол ${ask}$ илэрхийллийн утгыг олоорой. $x$-ийг олох шаардлагагүй.", f"It is known that ${given}$. Find the value of ${ask}$. There is no need to find $x$.",
             m(r), [o(noshift, "shift-forgotten", "Илтгэгч дэх нэмэгдсэн эсвэл хасагдсан тоог тооцоогүй байна.", "The number added to or taken from the exponent was left out."),
                    o(nopow, "power-not-applied", "Суурь өөр болохыг анзаараагүй байна. Өгсөн утгыг зэрэгт дэвшүүлэх эсвэл язгуур авах хэрэгтэй.", "The bases are different. The given value has to be raised to a power, or its root taken."),
                    o(add, "add-for-multiply", *addw)],
             (f"${ask} = {why} = {r}$.",) * 2, ("Асуусан зэргийг өгсөн зэргээр илэрхийлээрэй.", "Write the power you need through the power you know."), [f"Eq(simplify({chk}), {S(v)})"])


@E.kind("figure", 3, [(2, 0, 1, 1), (2, 0, 2, 0), (Q(1, 2), -3, -1, -2)])
def _(b, sh, s, r):
    f = lambda x: float(b) ** x + sh
    cnt = lambda c: len(crossings(lambda x: f(x) - s * x - c, -30, 30, 40009))
    assert [cnt(r - 2), cnt(r - 1), cnt(r), cnt(r + 1), cnt(r + 2)] == [0, 0, 2, 2, 2], (b, sh, s, [cnt(r + i) for i in (-2, -1, 0, 1, 2)])
    X, Y = ((-4, 4), (-2, 6)) if sh == 0 else ((-4, 4), (-4, 4))
    y = f"{ba(b)}^x{f' {sg(sh)}' if sh else ''}"
    ln = {1: "x", 2: "2x", -1: "-x"}[s]
    a, c = {(2, 1): (0, 1), (2, 2): (1, 2), (Q(1, 2), -1): (-1, 0)}[(b, s)]
    assert f(a) == s * a + r and f(c) == s * c + r
    low = {1: "$y = x$", 0: "$y = 2x - 1$", -2: "$y = -x - 3$"}[r]
    return P(f"Зурагт $y = {y}$ функцийн графикийг өгчээ. ${y} = {ln} + c$ тэгшитгэл яг хоёр шийдтэй байх хамгийн бага бүхэл $c$ тоог олоорой.", f"The figure shows the graph of $y = {y}$. Find the least integer $c$ for which the equation ${y} = {ln} + c$ has exactly two solutions.",
             m(r), [o(r - 1, "line-misses", f"Энэ үед {low} шулуун графикаас доогуур өнгөрөх тул шийд байхгүй.", f"Then the line {low} passes below the graph and there is no solution."),
                    o(r + 1, "not-least", "Энэ $c$-д хоёр шийд бий, гэхдээ түүнээс бага бүхэл $c$ бас тохирно.", "This $c$ gives two solutions, but a smaller integer $c$ works too."),
                    o(r + 2, "not-least", "Энэ $c$-д хоёр шийд бий, гэхдээ түүнээс бага бүхэл $c$ бас тохирно.", "This $c$ gives two solutions, but a smaller integer $c$ works too.")],
             (f"$y = {ln} + c$ шулууныг доороос дээш зөөнө. $c = {r}$ үед шулуун графикийг $x = {a}$ ба $x = {c}$ үед огтолно. $c = {r-1}$ үед {low} шулуун график руу хүрэхгүй.", f"Move the line $y = {ln} + c$ upwards from below. For $c = {r}$ it cuts the graph at $x = {a}$ and $x = {c}$. For $c = {r-1}$ the line {low} does not reach the graph."),
             (f"Зураг дээр $y = {ln}$ шулуунтай параллел шулуунуудыг төсөөлж, огтлолцлын цэгийг тоолоорой.", f"Imagine lines parallel to $y = {ln}$ on the figure and count the points where they meet the graph."),
             [f"Eq({S(b)}**({t})+({sh}), {s}*({t})+({r}))" for t in (a, c)], fig=plane(x=X, y=Y, paths=curve(f, X, Y)))


@E.kind("figure", 2, [(2, "x^2", lambda x: x * x, "x**2", 4, 2, (-3, 3), (0, 9), 3), (3, "9x", lambda x: 9 * x, "9*x", 3, 0, (-4, 2), (0, 9), 2), (2, "6x + 2", lambda x: 6 * x + 2, "6*x+2", 5, 0, (-3, 4), (-4, 16), 4)])
def _(b, g, gf_, gs, r, vis, X, Y, edge):
    f = pw(b)
    roots = crossings(lambda x: f(x) - gf_(x), -10, 30, 40009)
    assert len([x for x in roots if x > X[1]]) == 1 and near([x for x in roots if x > X[1]][0], r, 1e-6)
    ev = lambda x: (rat(Q(b) ** x), rat(Q(gf_(x))))
    win = {2: X, 3: (-4, 4)}[b] if edge < 4 else (-8, 8)
    kw = {"xStep": 2, "yStep": 4} if edge == 4 else {}
    part = (win[0], edge)
    fig = plane(x=win, y=Y, **two(curve(f, part, Y), curve(gf_, part, Y)), **kw)
    no = lambda x: (f"$x = {x}$ үед хоёр тал тэнцэхгүй: ${ev(x)[0]}$ ба ${ev(x)[1]}$.", f"At $x = {x}$ the two sides are not equal: ${ev(x)[0]}$ and ${ev(x)[1]}$.")
    return P(f"Зурагт $y = {b}^x$ ба $y = {g}$ графикуудын $x \\le {edge}$ үеийн хэсгийг өгчээ. ${b}^x = {g}$ тэгшитгэл $x > {edge}$ үед бас нэг шийдтэй. Түүнийг олоорой.", f"The figure shows the graphs of $y = {b}^x$ and $y = {g}$ for $x \\le {edge}$. The equation ${b}^x = {g}$ has one more solution with $x > {edge}$. Find it.",
             m(r), [(m(r + 1), "not-checked", no(r + 1)), (m(r + 2), "not-checked", no(r + 2)), o(Q(b) ** r, "y-for-x", "Энэ нь огтлолцлын цэгийн $y$ координат.", "That is the $y$-coordinate of the common point.")],
             (f"$x = {r}$ үед ${b}^{{{r}}} = {ev(r)[0]}$ бөгөөд $y = {g}$ функцийн утга ч ${ev(r)[1]}$. Илтгэгч функц эцэст нь илүү хурдан өсдөг тул энэ цэгээс цааш дахин огтлолцохгүй.", f"At $x = {r}$, ${b}^{{{r}}} = {ev(r)[0]}$ and the value of $y = {g}$ is ${ev(r)[1]}$ too. In the end the exponential grows faster, so beyond this point they never meet again."),
             (f"$x = {edge}$-ээс хойших бүхэл тоонуудыг хоёр томьёонд орлуулж жишээрэй.".replace(f"$x = {edge}$-ээс", W(edge, "abl")), f"Put the integers after ${edge}$ into both formulas and compare."),
             [f"Eq({b}**{r}, ({gs}).subs(x, {r}))"], fig=fig)


@E.kind("multi-step", 3, [(3, 1), (2, -1), (4, 2)])
def _(x, y):
    p, q = Q(2) ** x * Q(3) ** y, Q(2) ** y * Q(3) ** x
    s, d = x + y, x - y
    A_ = lambda a, b: f"${pt(a, b)}$"
    return P(f"$2^x \\cdot 3^y = {rat(p)}$, $2^y \\cdot 3^x = {rat(q)}$ системийг бодоорой. Хариуг $(x,\\ y)$ хосоор бичээрэй.", f"Solve the system $2^x \\cdot 3^y = {rat(p)}$, $2^y \\cdot 3^x = {rat(q)}$. Write the answer as a pair $(x,\\ y)$.",
             A_(x, y), [(A_(y, x), "swapped", ("$x$ ба $y$ байраа сольжээ. Эхний тэгшитгэлд орлуулж шалгаарай.", "The $x$ and $y$ are swapped. Test them in the first equation.")),
                        (A_(s, d), "unfinished", ("Энэ нь $x + y$ ба $x - y$-ийн утга.", "Those are the values of $x + y$ and $x - y$.")),
                        (A_(x + 1, y - 1), "one-equation", ("Нийлбэр нь зөв боловч эхний тэгшитгэл биелэхгүй.", "The sum is right, but the first equation does not hold."))],
             (f"Үржүүлбэл $6^{{x + y}} = {rat(p*q)}$, $x + y = {s}$. Хоёр дахийг эхнийхэд хуваавал $\\left(\\frac{{3}}{{2}}\\right)^{{x - y}} = {rat(q/p)}$, $x - y = {d}$. Эндээс $x = {x}$, $y = {y}$.", f"Multiplying gives $6^{{x + y}} = {rat(p*q)}$, so $x + y = {s}$. Dividing the second by the first gives $\\left(\\frac{{3}}{{2}}\\right)^{{x - y}} = {rat(q/p)}$, so $x - y = {d}$. Hence $x = {x}$, $y = {y}$."),
             ("Хоёр тэгшитгэлийг үржүүлээд, дараа нь хуваагаад үзээрэй.", "Multiply the two equations, and then divide them."),
             [f"Eq(2**({x})*Rational(3)**({y}), {S(p)})", f"Eq(Rational(2)**({y})*3**({x}), {S(q)})"])


@E.kind("multi-step", 3, [("(\\sqrt{5} + 2)^x = 9 + 4\\sqrt{5}", 2, "$(\\sqrt{5} + 2)^2 = 5 + 4\\sqrt{5} + 4 = 9 + 4\\sqrt{5}$", "Eq(expand((sqrt(5)+2)**2), 9+4*sqrt(5))"),
                      ("(2 + \\sqrt{3})^x = 7 - 4\\sqrt{3}", -2, "$\\frac{1}{2 + \\sqrt{3}} = 2 - \\sqrt{3}$, $(2 - \\sqrt{3})^2 = 7 - 4\\sqrt{3}$", "Eq(expand((2+sqrt(3))**2*(7-4*sqrt(3))), 1)"),
                      ("(3 + 2\\sqrt{2})^x = \\sqrt{2} - 1", Q(-1, 2), "$3 + 2\\sqrt{2} = (\\sqrt{2} + 1)^2$, $\\frac{1}{\\sqrt{2} + 1} = \\sqrt{2} - 1$", "Eq(expand((3+2*sqrt(2))*(sqrt(2)-1)**2), 1)")])
def _(eq, r, why, chk):
    r = Q(r)
    return P(f"Тэгшитгэлийг бодоорой: ${eq}$.", f"Solve ${eq}$.",
             m(r), [o(-r, "sign", "Илтгэгчийн тэмдгийг шалгаарай. Баруун тал $1$-ээс их үү, бага уу?", "Check the sign of the exponent. Is the right side greater or less than $1$?"),
                    o(1 / r, "square-reversed", "Аль тоо нь квадрат, аль нь язгуур болохыг солижээ.", "It was turned round which number is the square and which the root."),
                    o(-1 / r, "square-reversed", "Илтгэгчийн тэмдэг, квадрат ба язгуурын аль нь болохыг хоёуланг нь шалгаарай.", "Check both the sign of the exponent and which number is the square.")],
             (f"{why}. Иймд $x = {rat(r)}$.", f"{why}. So $x = {rat(r)}$."),
             ("Нэг тооны квадратыг задлаад нөгөө тоотой жишээрэй. Хосмог тооны үржвэрийг бас санаарай.", "Square one of the numbers and compare it with the other. Remember also the product of conjugates."), [chk])


@E.kind("multi-step", 3, [
    ("x - 2", "x^2 - 9", [-3, 1, 3], [("-3,\\ 3", "exponent-only", "Зөвхөн илтгэгч нь $0$ байх тохиолдлыг авчээ.", "Only the case of exponent $0$ was used."), ("1", "minus-one-only", "Зөвхөн суурь нь $-1$ байх тохиолдлыг авчээ.", "Only the case of base $-1$ was used."), ("1,\\ 3", "one-missed", "Илтгэгч $0$ болох өөр нэг $x$ бий.", "There is another $x$ with exponent $0$.")]),
    ("x - 4", "x^2 - x - 6", [-2, 3, 5], [("-2,\\ 3", "exponent-only", "Зөвхөн илтгэгч нь $0$ байх тохиолдлыг авчээ.", "Only the case of exponent $0$ was used."), ("5", "base-only", "Зөвхөн суурь нь $1$ байх тохиолдлыг авчээ.", "Only the case of base $1$ was used."), ("3,\\ 5", "one-missed", "Илтгэгч $0$ болох өөр нэг $x$ бий.", "There is another $x$ with exponent $0$.")]),
    ("x + 3", "x^2 - 1", [-2, -1, 1], [("-1,\\ 1", "exponent-only", "Зөвхөн илтгэгч нь $0$ байх тохиолдлыг авчээ.", "Only the case of exponent $0$ was used."), ("-2", "base-only", "Зөвхөн суурь нь $1$ байх тохиолдлыг авчээ.", "Only the case of base $1$ was used."), ("-4,\\ -2,\\ -1,\\ 1", "odd-power", "$x = -4$ үед суурь $-1$, илтгэгч $15$. Сондгой зэрэг нь $-1$ болно.", "At $x = -4$ the base is $-1$ and the exponent is $15$. An odd power gives $-1$.")])])
def _(bs, ex, sol, wrong):
    py = lambda s: s.replace("^", "**")
    ev = lambda s, x: eval(py(s), {"x": x})
    found = [x for x in range(-60, 61) if ev(bs, x) != 0 and Q(ev(bs, x)) ** (ev(ex, x) if abs(ev(bs, x)) != 1 else ev(ex, x) % 2 + 2 * (ev(ex, x) != 0)) == 1]
    assert found == sol, found
    z = [x for x in sol if ev(ex, x) == 0]
    one = [x for x in sol if ev(bs, x) == 1 and x not in z] or [x for x in sol if ev(bs, x) == 1]
    neg = [x for x in sol if ev(bs, x) == -1 and x not in z]
    mone = [x for x in range(-60, 61) if ev(bs, x) == -1][0]
    j = lambda v: ",\\ ".join(map(str, v))
    tail = (f"Суурь $-1$: $x = {mone}$, илтгэгч ${ev(ex, mone)}$, тэгш тул тохирно.", f"Base $-1$: $x = {mone}$, exponent ${ev(ex, mone)}$, which is even, so it works.") if neg else \
        ((f"Суурь $-1$: $x = {mone}$, илтгэгч $0$, үүнийг аль хэдийн олсон.", f"Base $-1$: $x = {mone}$, exponent $0$, already found.") if ev(ex, mone) == 0 else (f"Суурь $-1$: $x = {mone}$, илтгэгч ${ev(ex, mone)}$, сондгой тул тохирохгүй.", f"Base $-1$: $x = {mone}$, exponent ${ev(ex, mone)}$, which is odd, so it fails."))
    return P(f"$({bs})^{{{ex}}} = 1$ тэгшитгэлийн бүх бүхэл шийдийг олоорой.", f"Find all integer solutions of $({bs})^{{{ex}}} = 1$.",
             f"${j(sol)}$", [o(*w) for w in wrong],
             (f"Илтгэгч $0$: $x = {j(z)}$, суурь нь тэг биш. Суурь $1$: $x = {j(one)}$. {tail[0]}", f"Exponent $0$: $x = {j(z)}$, where the base is not zero. Base $1$: $x = {j(one)}$. {tail[1]}"),
             ("Зэрэг $1$-тэй тэнцүү байх гурван тохиолдол бий. Суурь сөрөг байвал яах вэ?", "A power can equal $1$ in three different ways. What if the base is negative?"),
             [f"Eq(({py(bs)}).subs(x, {v})**(({py(ex)}).subs(x, {v})), 1)" for v in sol])


# ---------------------------------------------------------------- F
Fp = Part("F", 2, ("Логарифм тэгшитгэл", "Logarithmic equations"),
          ("Шийд бүрийг анхны тэгшитгэлд шалгана. Логарифмын суурь эерэг бөгөөд $1$ биш байна.", "Test every solution in the first equation. The base of a logarithm is positive and not $1$."),
          ("Логарифм тэгшитгэл, систем, тэнцэтгэл бишийг тодорхойлогдох мужтай нь бодох.", "Solve logarithmic equations, systems and inequalities together with their domain."),
          ("$\\log_b y = x$-ийг $b^x = y$ гэж бичээд бодно, дараа нь доторх илэрхийлэл эерэг эсэхийг шалгана.", "Write $\\log_b y = x$ as $b^x = y$, solve, and then check that the inside is positive."))


@Fp.kind("direct", 1, [("e^{2\\ln x}", "x + 12", "x^2", 4, "-3", "-3,\\ 4", "12", "2x = x + 12", "Eq(simplify(exp(2*log(4))), 4+12)"),
                       ("e^{3\\ln x}", "9x", "x^3", 3, "-3", "-3,\\ 0,\\ 3", "0", "3x = 9x", "Eq(simplify(exp(3*log(3))), 9*3)"),
                       ("4^{\\log_2 x}", "3x + 10", "x^2", 5, "-2", "-2,\\ 5", "-10", "2x = 3x + 10", "Eq(simplify(4**(log(5)/log(2))), 3*5+10)")])
def _(l, r, p, s, neg, allr, lin_, wl, chk):
    return P(f"Тэгшитгэлийг бодоорой: ${l} = {r}$.", f"Solve ${l} = {r}$.",
             m(s), [o(neg, "outside-domain", "Логарифмын дотор сөрөг тоо байж болохгүй.", "A negative number cannot stand inside a logarithm."),
                    o(allr, "outside-domain", "Анхны тэгшитгэлд $x > 0$ байх ёстой. Илүү шийдийг хасаарай.", "The first equation needs $x > 0$. Leave out what does not fit."),
                    o(lin_, "multiply-for-power", f"Энэ нь ${wl}$ тэгшитгэлийн шийд. Логарифмын өмнөх тоо $x$-ийн илтгэгч болно, үржүүлэгч биш.", f"That solves ${wl}$. The number with the logarithm becomes an exponent of $x$, not a factor.")],
             (f"$x > 0$ үед ${l} = {p}$. ${p} = {r}$ тэгшитгэлийн эерэг шийд нь $x = {s}$.", f"For $x > 0$, ${l} = {p}$. The positive solution of ${p} = {r}$ is $x = {s}$."),
             ("Зүүн талыг $x$-ийн зэрэг болгож хялбарчлаарай. $x$ ямар тоо байж болох вэ?", "Simplify the left side to a power of $x$. What numbers may $x$ be?"), [chk])


@Fp.kind("conceptual", 2, [("x + 6", 1, 6, 3, -2), ("5x - 4", 5, -4, 4, 1), ("x + \\frac{3}{4}", 1, Q(3, 4), Q(3, 2), Q(-1, 2))])
def _(t, p, q, r, bad):
    assert r * r == p * r + q and Q(bad) ** 2 == p * Q(bad) + q
    li = Q(q) / (2 - p)
    lo, hi = sorted((Q(r), Q(bad)))
    why = ("Энэ тоо логарифмын суурь болж чадахгүй. Суурь эерэг бөгөөд $1$ биш байна.", "This number cannot be the base of a logarithm. A base is positive and not $1$.")
    return P(f"Тэгшитгэлийг бодоорой: $\\log_x \\left({t}\\right) = 2$.", f"Solve $\\log_x \\left({t}\\right) = 2$.",
             m(r), [(m(bad), "bad-base", why), o(f"{rat(lo)},\\ {rat(hi)}", "bad-base", "Квадрат тэгшитгэлийн хоёр шийдийн нэг нь логарифмын суурь болж чадахгүй.", "One of the two roots of the quadratic cannot be the base of a logarithm."),
                    o(li, "times-exponent", f"Энэ нь ${t} = 2x$ тэгшитгэлийн шийд. Логарифм бол илтгэгч тул $x^2$ байх ёстой.", f"That solves ${t} = 2x$. A logarithm is an exponent, so $x^2$ is needed.")],
             (f"${t} = x^2$, эндээс $x = {rat(lo)}$ эсвэл $x = {rat(hi)}$. Суурь $x > 0$, $x \\ne 1$ байх ёстой тул $x = {rat(r)}$.", f"${t} = x^2$, so $x = {rat(lo)}$ or $x = {rat(hi)}$. The base must satisfy $x > 0$ and $x \\ne 1$, so $x = {rat(r)}$."),
             ("Илтгэгч хэлбэрт шилжүүлээд, $x$ нь суурь болохыг санаарай.", "Go over to a power, and remember that $x$ is the base."),
             [f"Eq({S(r)}**2, {p}*{S(r)}+({S(q)}))", f"{S(r)} > 0", f"Ne({S(r)}, 1)"])


@Fp.kind("figure", 2, [(2, Q(2, 3), Q(-2, 3), 1, 4, "\\frac{2x - 2}{3}"), (2, Q(1, 3), Q(1, 3), 2, 8, "\\frac{x + 1}{3}"), (3, Q(1, 4), Q(-1, 4), 1, 9, "\\frac{x - 1}{4}")])
def _(b, s, k, u, v, t):
    f, g = lg(b), (lambda x: float(s) * x + float(k))
    c = [x for x in crossings(lambda x: f(x) - g(x) if x > 0.001 else None, 0.01, 60, 60013)]
    assert len(c) == 2 and near(c[0], u, 1e-5) and near(c[1], v, 1e-5) and f((u + v) / 2) > g((u + v) / 2)
    X, Y = (0, 10), (-3, 4)
    h = (int(g(u) + .5), int(g(v) + .5))
    I = lambda a, z: f"${a} < x < {z}$"
    return P(f"Зурагт $y = \\log_{{{b}}} x$ муруй ба $y = {t}$ шулууныг өгчээ. $\\log_{{{b}}} x > {t}$ тэнцэтгэл бишийг зургаас бодож, шийдийг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the curve $y = \\log_{{{b}}} x$ and the line $y = {t}$. Use it to solve $\\log_{{{b}}} x > {t}$ and write the solution as a double inequality.",
             I(u, v), [(I(*h), "y-for-x", ("Огтлолцлын цэгүүдийн $y$ координатыг авчээ. Шийд нь $x$-ийн утгууд.", "The $y$-coordinates of the common points were used. The solution is about $x$.")),
                       (m(f"x > {u}"), "one-end", (f"$x$ нь ${W(v, 'abl')[1:]} их болоход шулуун муруйгаас дээр гарна.".replace(f"${W(v, 'abl')[1:]}", W(v, 'abl')), f"When $x$ is greater than ${v}$, the line is above the curve again.")),
                       (m(f"x > {v}"), "other-side", ("Энд шулуун муруйгаас дээр байна.", "There the line is above the curve."))],
             (f"Хоёр график $x = {u}$ ба $x = {v}$ үед огтлолцоно. Энэ хоёр цэгийн хооронд муруй шулуунаас дээр байна: ${u} < x < {v}$.", f"The graphs meet at $x = {u}$ and $x = {v}$. Between them the curve is above the line: ${u} < x < {v}$."),
             ("Муруй шулуунаас дээр байгаа хэсгийг олоод, түүний $x$-ийг уншаарай.", "Find the part where the curve is above the line and read its $x$."),
             [f"Eq(simplify(log({z})/log({b})-({S(s)}*{z}+({S(k)}))), 0)" for z in (u, v)] + [f"log({S(Q(u+v,2))})/log({b}) > {S(s)}*{S(Q(u+v,2))}+({S(k)})"], fig=plane(x=X, y=Y, **two(curve(f, X, Y, 300), curve(g, X, Y))))


def _ip(p, x):
    for (a, b), (c, d) in zip(p, p[1:]):
        if a <= x <= c:
            return b + Q(d - b, c - a) * (x - a)


@Fp.kind("figure", 3, [(2, 1, [(-5, -2), (-2, 4), (3, -1), (5, 3)]), (3, 1, [(-4, -4), (-1, 5), (2, -4), (4, 4)]), (2, 2, [(-5, 6), (0, -4), (3, 5)])])
def _(b, k, p):
    cap = b ** k
    xs = range(p[0][0], p[-1][0] + 1)
    g = {x: _ip(p, x) for x in xs}
    pick = lambda t: "$" + "$, $".join(str(x) for x in xs if t(g[x])) + "$"
    ans = pick(lambda v: 0 < v <= cap)
    return P(f"Зурагт $y = g(x)$ функцийн графикийг бүтнээр нь өгчээ. $\\log_{{{b}}} g(x) \\le {k}$ байх бүх бүхэл $x$ тоог бичээрэй.", f"The figure shows the whole graph of $y = g(x)$. Write all integers $x$ for which $\\log_{{{b}}} g(x) \\le {k}$.",
             ans, [(pick(lambda v: v <= cap), "domain-forgotten", ("$g(x)$ эерэг биш байх $x$ орсон байна. Тэнд логарифм тодорхойлогдохгүй.", "Some $x$ with $g(x)$ zero or negative were included. There the logarithm is not defined.")),
                   (pick(lambda v: 0 <= v <= cap), "zero-allowed", ("$g(x) = 0$ байх $x$ орсон байна. Тэгийн логарифм байхгүй.", "An $x$ with $g(x) = 0$ was included. Zero has no logarithm.")),
                   (pick(lambda v: v >= cap), "flip", (f"Тэнцэтгэл бишийн чиглэлийг эсрэгээр авчээ. Суурь ${b} > 1$ тул чиглэл хэвээр байна.", f"The inequality was turned round. The base ${b} > 1$ keeps its direction."))],
             (f"$0 < g(x) \\le {cap}$ байх ёстой. Графикаас ийм бүхэл $x$ тоонууд: {ans}.", f"We need $0 < g(x) \\le {cap}$. From the graph, the integers $x$ are {ans}."),
             ("$g(x)$ ямар хоёр тооны хооронд байх ёстойг эхлээд бичээрэй.", "First write between which two numbers $g(x)$ must lie."),
             [f"Eq({b}**{k}, {cap})"] + [f"log({S(v)})/log({b}) <= {k}" for v in g.values() if 0 < v <= cap and v != cap] + [f"{S(v)} > {cap}" for v in g.values() if v > cap],
             fig=plane(paths=[[(float(u), float(v)) for u, v in p]]))


@Fp.kind("multi-step", 3, [(3, 4, 1), (2, 5, 3), (5, -2, -4)])
def _(b, s, c):
    assert s * s - 4 * c > 0
    e = f"(\\log_{{{b}}} x)^2 {'-' if s > 0 else '+'} {abs(s)}\\log_{{{b}}} x {sg(c)} = 0"
    v = Q(b) ** s
    return P(f"${e}$ тэгшитгэл хоёр шийдтэй. Тэдгээрийн үржвэрийг олоорой.", f"The equation ${e}$ has two solutions. Find their product.",
             m(v), [o(s, "sum-of-logs", "Энэ нь хоёр шийдийн логарифмуудын нийлбэр.", "That is the sum of the logarithms of the two solutions."),
                    o(c, "product-of-logs", "Энэ нь логарифмуудын үржвэр. Шийдүүдийн үржвэр биш.", "That is the product of the logarithms, not of the solutions."),
                    o(Q(b) ** c, "product-of-logs", "Логарифмуудын үржвэрийг авчээ. $x_1x_2$-ийн логарифм нь логарифмуудын нийлбэр.", "The product of the logarithms was used. The logarithm of $x_1x_2$ is the sum of the logarithms.")],
             (f"$t = \\log_{{{b}}} x$ гэвэл Виетийн теоремоор $t_1 + t_2 = {s}$. $\\log_{{{b}}} (x_1x_2) = \\log_{{{b}}} x_1 + \\log_{{{b}}} x_2 = {s}$ тул $x_1x_2 = {b}^{{{s}}} = {rat(v)}$.", f"With $t = \\log_{{{b}}} x$, Vieta's formulas give $t_1 + t_2 = {s}$. Then $\\log_{{{b}}} (x_1x_2) = \\log_{{{b}}} x_1 + \\log_{{{b}}} x_2 = {s}$, so $x_1x_2 = {b}^{{{s}}} = {rat(v)}$."),
             (f"Шийдүүдийг олох хэрэггүй. $\\log_{{{b}}} (x_1x_2)$ юутай тэнцэх вэ?", f"There is no need to find the solutions. What does $\\log_{{{b}}} (x_1x_2)$ equal?"),
             [f"Eq(simplify({b}**(({s}+sqrt({s*s-4*c}))/2)*{b}**(({s}-sqrt({s*s-4*c}))/2)), {S(v)})"])


@Fp.kind("multi-step", 2, [("2", "x + y = 12", 3, 9, (4, 8), (2, 10), "x^2 + x = 12", "x"), ("3", "y - x = 24", 3, 27, (12, 36), (8, 32), "x^3 - x = 24", "x"), ("\\frac{1}{2}", "x - y = 12", 16, 4, (24, 12), (18, 6), "y^2 - y = 12", "y")])
def _(e, eq, x, y, li, half, red, v):
    A_ = lambda p: f"${pt(*p)}$"
    ev = {"2": 2, "3": 3, "\\frac{1}{2}": Q(1, 2)}[e]
    ch = lambda p: eval(eq.split(" = ")[0], {"x": p[0], "y": p[1]}) == int(eq.split(" = ")[1])
    assert ch((x, y)) and ch(li) and ch(half) and Q(x) ** ev == y and li[1] == li[0] * ev
    sub = {"2": "y = x^2", "3": "y = x^3", "\\frac{1}{2}": "x = y^2"}[e]
    return P(f"$\\log_x y = {e}$, ${eq}$ системийг бодоорой. Хариуг $(x,\\ y)$ хосоор бичээрэй.", f"Solve the system $\\log_x y = {e}$, ${eq}$. Write the answer as a pair $(x,\\ y)$.",
             A_((x, y)), [(A_((y, x)), "swapped", ("Логарифмын суурь ба доторх тоог сольжээ.", "The base of the logarithm and the number inside are swapped.")),
                          (A_(li), "times-exponent", (f"$y$-ийг $x$-ийн ${e}$ дахин гэж үзжээ. Логарифм бол илтгэгч.".replace(f"$y$-ийг $x$-ийн ${e}$ дахин гэж үзжээ", f"$y = {e if e in '23' else e}x$ гэж үзжээ"), f"This uses $y = {e}x$. A logarithm is an exponent, not a factor.")),
                          (A_(half), "one-equation", ("Хоёр дахь тэгшитгэл биелнэ, харин эхнийх биелэхгүй.", "The second equation holds, but the first does not."))],
             (f"${sub}$ тул ${red}$. Суурь эерэг байх ёстой тул ${v} = {x if v == 'x' else y}$. Хариу ${pt(x, y)}$.", f"${sub}$, so ${red}$. The base must be positive, so ${v} = {x if v == 'x' else y}$. The answer is ${pt(x, y)}$."),
             ("Эхний тэгшитгэлийг зэргээр бичээд хоёр дахид орлуулаарай.", "Write the first equation as a power and put it into the second."),
             [f"Eq(simplify(log({y})/log({x})), {S(ev)})", f"Eq({eq.split(' = ')[0].replace('x', str(x)).replace('y', str(y))}, {eq.split(' = ')[1]})"])


@Fp.kind("conceptual", 3, [(2, 6, 0), (3, 10, 0), (2, 8, 1)])
def _(b, s, mode):
    M = Q(s, 2) ** 2
    e = f"\\log_{{{b}}} x + \\log_{{{b}}} ({s} - x)"
    at_ = f"$x = {s//2}$"
    if mode:
        k = int(round(math.log(M) / math.log(b)))
        rhs, ans = "k", f"k < {k}"
        w = [o(f"0 < k < {k}", "log-can-be-negative", "$k$ энд логарифмын утга тул сөрөг ч байж болно.", "Here $k$ is the value of a logarithm, so it can be negative too."),
             o(f"k \\le {k}", "tangent-case", f"$k = {k}$ үед зөвхөн нэг шийд {at_} гарна.", f"For $k = {k}$ there is only one solution, {at_}."),
             o(f"k < {M}", "inside-for-log", f"${M}$ бол доторх үржвэрийн хамгийн их утга. Логарифмыг нь аваарай.", f"${M}$ is the greatest value of the product inside. Take its logarithm.")]
        why = (f"$x({s} - x) = {b}^k$. $0 < x < {s}$ үед зүүн тал $0$-ээс их бөгөөд хамгийн их утга нь {at_} үед ${M}$. Хоёр шийд ${b}^k < {M}$, өөрөөр хэлбэл $k < {k}$ үед гарна.", f"$x({s} - x) = {b}^k$. For $0 < x < {s}$ the left side is positive and its greatest value is ${M}$, at {at_}. There are two solutions when ${b}^k < {M}$, that is $k < {k}$.")
        tests = [(-3, 2), (k - 1, 2), (k, 1), (k + 1, 0)]
        val = lambda c: float(b) ** c
        how = ("тэнцэтгэл бишээр", "as an inequality")
        chk = [f"Eq({b}**{k}, {M})", f"Eq({s}**2-4*{M}, 0)", f"{s}**2-4*{b}**{k-1} > 0"]
    else:
        rhs, ans = f"\\log_{{{b}}} k", f"0 < k < {M}"
        w = [o(f"k < {M}", "log-domain", "$k \\le 0$ үед баруун талын логарифм тодорхойлогдохгүй.", "For $k \\le 0$ the logarithm on the right is not defined."),
             o(f"0 < k \\le {M}", "tangent-case", f"$k = {M}$ үед зөвхөн нэг шийд {at_} гарна.", f"For $k = {M}$ there is only one solution, {at_}."),
             o(f"k > {M}", "flip", f"$x({s} - x)$ үржвэр ${M}$-аас их болж чадахгүй.".replace(f"${M}$-аас", W(M, "abl")), f"The product $x({s} - x)$ can never be greater than ${M}$.")]
        why = (f"$x({s} - x) = k$. $0 < x < {s}$ үед зүүн тал $0$-ээс их бөгөөд хамгийн их утга нь {at_} үед ${M}$. $0 < k < {M}$ үед хоёр шийд, $k = {M}$ үед нэг шийд гарна.", f"$x({s} - x) = k$. For $0 < x < {s}$ the left side is positive and its greatest value is ${M}$, at {at_}. There are two solutions for $0 < k < {M}$ and one for $k = {M}$.")
        val = float
        tests = [(0.5, 2), (M - 1, 2), (M, 1), (M + 1, 0)]
        how = ("давхар тэнцэтгэл бишээр", "as a double inequality")
        chk = [f"Eq({S(Q(s,2))}*({s}-{S(Q(s,2))}), {M})", f"{s}**2-4*{M-1} > 0", f"{s}**2-4*{M+1} < 0"]
    for c, n_ in tests:
        dsc = s * s - 4 * val(c)
        rt = set() if dsc < -1e-9 else {round((s + z * math.sqrt(max(dsc, 0))) / 2, 6) for z in (1, -1)}
        assert len([x for x in rt if 0 < x < s]) == n_
    return P(f"${e} = {rhs}$ тэгшитгэл яг хоёр шийдтэй байх $k$-гийн бүх утгыг {how[0]} бичээрэй.", f"The equation ${e} = {rhs}$ has exactly two solutions. Write all possible values of $k$ {how[1]}.",
             m(ans), w, why, (f"Логарифмгүй болгож, $x({s} - x)$ квадрат функцийн графикийг хэвтээ шулуунаар огтлоорой.", f"Remove the logarithms and cut the graph of the quadratic $x({s} - x)$ with a horizontal line."), chk)


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олж засах", "Find and fix the mistake"),
         ("Сурагчдын бодолтод нэг алдаа бий. Зөв хариуг бичнэ.", "Each pupil made one mistake. Write what is right."),
         ("Илтгэгч ба логарифмын түгээмэл алдааг олж, зөв хариуг гаргах.", "Find common mistakes with exponentials and logarithms and give the right answer."),
         ("Хариуг анхны өгөгдөлд буцааж тавиад шалгаарай.", "Put the answer back into the first statement and check it."))


@G.kind("find-the-mistake", 1, [("x - 5", 5, 2, 3, "x-5"), ("x - 4", 4, 3, 2, "x-4"), ("2x - 1", Q(1, 2), 2, 2, "2*x-1")])
def _(f, r, b, k, py):
    s = b ** k
    return P(f"Билгүүн $({f})\\log_{{{b}}} x = {k}({f})$ тэгшитгэлийн хоёр талыг ${f}$ илэрхийлэлд хувааж, зөвхөн $x = {s}$ гэсэн шийд олжээ. Тэр нэг шийд орхигдуулсан. Орхигдсон шийдийг бичээрэй.", f"To solve $({f})\\log_{{{b}}} x = {k}({f})$, Bilguun divided both sides by ${f}$ and found only $x = {s}$. One solution was lost. Write the lost solution.",
             m(r), [o(1, "log-zero", f"$x = 1$ үед $\\log_{{{b}}} x = 0$, харин баруун тал тэг биш.", f"At $x = 1$, $\\log_{{{b}}} x = 0$, but the right side is not zero."),
                    o(0, "outside-domain", "$x = 0$ үед логарифм тодорхойлогдохгүй.", "At $x = 0$ the logarithm is not defined."),
                    o(-Q(r), "sign", f"${f}$ илэрхийлэл ямар $x$-д тэг болохыг дахин шалгаарай.", f"Check again which $x$ makes ${f}$ zero.")],
             (f"$({f})(\\log_{{{b}}} x - {k}) = 0$. ${f} = 0$ үед $x = {rat(r)}$, энэ нь эерэг тул логарифм тодорхойлогдоно.", f"$({f})(\\log_{{{b}}} x - {k}) = 0$. From ${f} = 0$ we get $x = {rat(r)}$, which is positive, so the logarithm is defined."),
             (f"${f} = 0$ байж болох уу? Тэгд хувааж болохгүй.", f"Can ${f}$ be zero? We may not divide by zero."),
             [f"Eq(({py}).subs(x, {S(r)}), 0)", f"{S(r)} > 0", f"Ne({S(r)}, {s})"])


@G.kind("find-the-mistake", 2, [(500000, 12, 12, 2, "1.12", 24, ("сар бүр", "every month")), (800000, 16, 4, 3, "1.04", 3, ("улирал бүр", "every quarter")), (1000000, 10, 2, 5, "1.10", 10, ("хагас жил тутам", "every half year"))])
def _(p, r, n, t, wb, we, how):
    q = dec(1 + Q(r, 100 * n))
    full = f"{float(1 + Q(r, 100)):.2f}"
    ex = lambda b, e: f"{big(p)} \\cdot {b}^{{{e}}}"
    opts = [(ex(full, n * t), "rate-not-split", ("Жилийн хүүг бүтнээр нь үе бүрд хэрэглэжээ.", "The whole yearly rate was used in every period.")),
            (ex(q, t), "periods-not-counted", ("Үеийн тоог биш, жилийн тоог илтгэгчид бичжээ.", "The number of years was written in the exponent, not the number of periods.")),
            (ex(full, t), "yearly", ("Энэ нь жилд нэг л удаа нийлмэлжүүлсэн дүн.", "That is the amount when interest is compounded only once a year."))]
    assert ex(wb, we) in [z[0] for z in opts]
    return P(f"Хадгаламжийн хүү жилийн ${r}\\%$, {how[0]} нийлмэлждэг. ${big(p)}$ төгрөг ${t}$ жилийн дараа хэд болохыг Анужин ${ex(wb, we)}$ гэж бичжээ. Энэ буруу. Зөв илэрхийллийг бичээрэй. Утгыг нь бодохгүй.", f"Savings earn ${r}\\%$ a year, compounded {how[1]}. For the value of ${big(p)}$ tugriks after ${t}$ years Anujin wrote ${ex(wb, we)}$. This is wrong. Write the correct expression. Do not work it out.",
             m(ex(q, n * t)), [(m(a), b, c) for a, b, c in opts],
             (f"Нэг үеийн хүү ${r}\\% \\div {n} = {dec(Q(r,n))}\\%$, үеийн тоо ${n} \\cdot {t} = {n*t}$. Иймд ${ex(q, n*t)}$.", f"The rate for one period is ${r}\\% \\div {n} = {dec(Q(r,n))}\\%$ and there are ${n} \\cdot {t} = {n*t}$ periods. So ${ex(q, n*t)}$."),
             ("Жилд хэдэн үе байгааг олоод, хүү ба үеийн тоог хоёуланг нь шалгаарай.", "Find how many periods a year has, and check both the rate and the number of periods."),
             [f"Eq(1+Rational({r},{100*n}), Rational('{q}'))", f"Eq({n}*{t}, {n*t})"])


@G.kind("find-the-mistake", 2, [("8 \\cdot \\left(\\frac{1}{2}\\right)^x", lambda x: 8 * Q(1, 2) ** x, [0, 1, 2, 3], 3, 0, (-1, 5), (-1, 9), "8*Rational(1,2)**3", ("График $x$ тэнхлэгт хүрэхгүй. $x$ нэгээр өсөхөд өндөр хоёр дахин багасна", "The graph never reaches the $x$-axis. Each step halves the height")),
                                ("2^x - 3", lambda x: Q(2) ** x - 3, [0, 1, 2, 3], 3, 3, (-2, 5), (-3, 6), "2**3-3", ("Өсөлт алхам бүрд хоёр дахин нэмэгдэнэ: $1$, $2$, $4$", "The rise doubles at every step: $1$, $2$, $4$")),
                                ("\\left(\\frac{1}{2}\\right)^x + 1", lambda x: Q(1, 2) ** x + 1, [-3, -2, -1, 0], 0, 1, (-4, 4), (0, 9), "Rational(1,2)**0+1", ("$\\left(\\frac{1}{2}\\right)^0 = 1$ тул график асимптотоосоо $1$ нэгжээр дээр байна", "Since $\\left(\\frac{1}{2}\\right)^0 = 1$, the graph is $1$ unit above its asymptote there"))])
def _(f, fn, xs, bx, by, X, Y, chk, why):
    pts = [(x, by if x == bx else fn(x)) for x in xs]
    r = fn(bx)
    assert r != by and all(Q(v).q == 1 for _, v in pts)
    A_ = lambda a, b: f"${pt(a, b)}$"
    fp = [(float(a), float(b)) for a, b in pts]
    return P(f"Сурагч $y = {f}$ функцийн графикийг $A$, $B$, $C$, $D$ дөрвөн цэгээр зурагт үзүүлснээр зуржээ. Нэг цэгийн $y$ координат буруу. Тэр цэгийн зөв координатыг бичээрэй.", f"A pupil drew the graph of $y = {f}$ through the four points $A$, $B$, $C$, $D$ in the figure. One point has a wrong $y$-coordinate. Write the correct coordinates of that point.",
             A_(bx, r), [(A_(bx, by), "copied", ("Энэ нь зураг дээрх буруу цэг өөрөө. $x$-ийг томьёонд орлуулаарай.", "That is the wrong point from the figure itself. Put its $x$ into the formula.")),
                         (A_(bx, fn(bx + 1)), "one-step-off", ("Нэг алхам илүү явжээ.", "That goes one step too far.")),
                         (A_(r, bx), "swapped", ("Координатуудын дарааллыг сольжээ.", "The coordinates are in the wrong order."))],
             (f"${'ABCD'[xs.index(bx)]}$ цэг буруу: $x = {bx}$ үед $y = {rat(r)}$. {why[0]}.", f"The point ${'ABCD'[xs.index(bx)]}$ is wrong: at $x = {bx}$, $y = {rat(r)}$. {why[1]}."),
             ("Цэг бүрийн $x$-ийг томьёонд орлуулж шалгаарай.", "Put the $x$ of every point into the formula."), [f"Eq({chk}, {S(r)})"],
             fig=plane(x=X, y=Y, points=[(*p, "ABCD"[i]) for i, p in enumerate(fp)], paths=[fp]))


@G.kind("explain", 2, [
    (("$0 < a < b$, $c > 0$, $c \\ne 1$ бол $\\log_c a < \\log_c b$.", "If $0 < a < b$, $c > 0$ and $c \\ne 1$, then $\\log_c a < \\log_c b$."), 1,
     ("$c = 2$ үед $\\log_2 4 < \\log_2 8$ үнэн. $c = \\frac{1}{2}$ үед $\\log_{\\frac{1}{2}} 4 = -2$, $\\log_{\\frac{1}{2}} 8 = -3$ тул худал.", "With $c = 2$, $\\log_2 4 < \\log_2 8$ is true. With $c = \\frac{1}{2}$, $\\log_{\\frac{1}{2}} 4 = -2$ and $\\log_{\\frac{1}{2}} 8 = -3$, so it is false."),
     ("$1$-ээс их ба бага суурийг хоёуланг нь туршаарай.", "Try a base greater than $1$ and a base less than $1$."), ("$c = 2$ ба $c = \\frac{1}{2}$ үед $a = 4$, $b = 8$ гэж шалгаарай.", "Test $a = 4$, $b = 8$ with $c = 2$ and with $c = \\frac{1}{2}$.")),
    (("$x > 0$ бол $\\log_2 (x + 1) < \\log_2 x$.", "If $x > 0$, then $\\log_2 (x + 1) < \\log_2 x$."), 2,
     ("$x + 1 > x$ бөгөөд $2$ суурьтай логарифм өсдөг функц. Иймд $\\log_2 (x + 1)$ үргэлж их.", "$x + 1 > x$, and the logarithm with base $2$ is an increasing function. So $\\log_2 (x + 1)$ is always the greater one."),
     ("$x + 1$ ба $x$-ийн аль нь их вэ? $y = \\log_2 x$ функц өсөх үү?", "Which is greater, $x + 1$ or $x$? Does $y = \\log_2 x$ increase?"), ("$y = \\log_2 x$ функц өсөх үү, буурах уу гэдгийг бодоорой.", "Think about whether $y = \\log_2 x$ increases or decreases.")),
    (("$a > 1$, $x > 0$ бол $\\log_a x + \\log_a (x + 1) = \\log_a (x^2 + x)$.", "If $a > 1$ and $x > 0$, then $\\log_a x + \\log_a (x + 1) = \\log_a (x^2 + x)$."), 0,
     ("$x > 0$ үед $x$ ба $x + 1$ хоёулаа эерэг тул үржвэрийн чанар хүчинтэй: $x(x + 1) = x^2 + x$.", "For $x > 0$ both $x$ and $x + 1$ are positive, so the product law holds: $x(x + 1) = x^2 + x$."),
     ("Зүүн талд үржвэрийн чанарыг хэрэглээрэй.", "Use the product law on the left side."), ("Логарифмуудыг нэмэхэд доторх нь үржигдэнэ. $x(x + 1)$-ийг задлаарай.".replace("$x(x + 1)$-ийг задлаарай", "$x(x + 1)$ үржвэрийн хаалтыг нээгээрэй"), "Adding logarithms multiplies the insides. Expand $x(x + 1)$."))])
def _(st, k, why, hint, fb):
    w = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    wrong = [(x, "wrong-word", fb) for i, x in enumerate(w) if i != k] + [(("тогтоох боломжгүй", "impossible to tell"), "cannot-tell", ("Тогтоож болно. Тодорхой тоо орлуулж эхлээрэй.", "It can be decided. Begin by trying numbers."))]
    return P(f"«{st[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? Үргэлж, заримдаа, хэзээ ч үгүй гэсэн гурвын нэгийг бичээрэй.", f"“{st[1]}” How often is this true? Write one of the words always, sometimes, never.",
             w[k], wrong, why, hint, None)


@G.kind("find-the-mistake", 3, [(80, 40, 6, 3, 2, 60, "40\\sqrt{2}", 20, 0), (20, 40, 4, 2, 2, 30, "20\\sqrt{2}", 80, 1), (10, 30, 8, 4, 3, 20, "10\\sqrt{3}", 90, 1)])
def _(u, v, T, h, r, avg, ans, twice, up):
    f = lambda t: u * (v / u) ** (t / T)
    X, Y = (0, T + 2), (0, {80: 80, 20: 60, 10: 40}[u])
    lb = [(("t, цаг", "t, hours"), ("эм, мг", "medicine, mg")), (("t, цаг", "t, hours"), ("нян, мянга", "bacteria, thousand"))][up]
    fig = tuple(plane(x=X, y=Y, data=True, xStep=1 if T < 8 else 2, yStep={80: 20, 20: 10, 10: 10}[u], xLabel=lb[0][i], yLabel=lb[1][i], points=[(0, u), (T, v)], paths=curve(f, X, Y)) for i in (0, 1))
    n_ = ("Биед байгаа эмийн хэмжээ (мг)", "The amount of medicine in the body, in mg,") if not up else ("Нянгийн тоо (мянгаар)", "The number of bacteria, in thousands,")
    assert near(f(h), eval(ans.replace("\\sqrt{", "*math.sqrt(").replace("}", ")"))) and near(f(0) * (v / u) ** 2, twice)
    return P(f"{n_[0]} зурагт үзүүлснээр илтгэгч функцээр өөрчлөгдөнө. Наран $t = {h}$ үеийн утгыг ${u}$ ба ${v}$ хоёрын дундаж ${avg}$ гэж хариулжээ. Энэ буруу. Яг утгыг хураангуй язгуур хэлбэрээр бичээрэй.", f"{n_[1]} changes exponentially, as the figure shows. For $t = {h}$ Naran gave ${avg}$, the average of ${u}$ and ${v}$. This is wrong. Write the exact value as a simplified root.",
             m(ans), [o(avg, "linear-half", "Энэ нь шулуун шугамаар өөрчлөгдөх үеийн утга.", "That would be the value if the change went along a straight line."),
                      o(twice, "exponent-upside-down", f"Энэ нь $t = {2*T}$ үеийн утга. Илтгэгч нь ${F(h, T)}$ байх ёстой.", f"That is the value at $t = {2*T}$. The exponent must be ${F(h, T)}$."),
                      o(v, "full-period", f"Энэ нь $t = {T}$ үеийн утга.", f"That is the value at $t = {T}$.")],
             (f"${T}$ цагийн үржүүлэгч ${rat(Q(v, u))}$ тул ${h}$ цагийн үржүүлэгч $\\sqrt{{{rat(Q(v, u))}}}$. ${u} \\cdot \\sqrt{{{rat(Q(v, u))}}} = {ans}$.", f"The factor for ${T}$ hours is ${rat(Q(v, u))}$, so for ${h}$ hours it is $\\sqrt{{{rat(Q(v, u))}}}$. ${u} \\cdot \\sqrt{{{rat(Q(v, u))}}} = {ans}$."),
             (f"${h}$ цагийн үржүүлэгчийг хоёр удаа хэрэглэхэд ${T}$ цагийн үржүүлэгч гарна.", f"Using the factor for ${h}$ hours twice gives the factor for ${T}$ hours."),
             [f"Eq({u}*sqrt(Rational({v},{u})), {ans.replace(chr(92) + 'sqrt{', '*sqrt(').replace('}', ')')})"], fig=fig)


@G.kind("find-the-mistake", 3, [("x^2 - 9", "x + 3", "x - 3", 2, -8, 10, -4, 4, -3), ("x^2 - 16", "x + 4", "x - 4", 3, -12, 9, -5, 5, -4), ("x^2 - 5x", "x", "x - 5", 5, -6, 10, -1, 6, 0)])
def _(l, a, b, bs, lo, hi, top, bot, edge):
    py = lambda s: s.replace("^", "**").replace("5x", "5*x")
    ev = lambda s, x: eval(py(s), {"x": x})
    xs = range(lo, hi + 1)
    left = [x for x in xs if ev(l, x) > 0]
    both = [x for x in left if ev(a, x) > 0 and ev(b, x) > 0]
    only = [x for x in left if x not in both]
    n_ = len(only)
    assert only == list(range(lo, top + 1)) and both == list(range(bot, hi + 1)) and n_ != len(both)
    pa, pb = (f"({a})" if len(a) > 1 else a), f"({b})"
    return P(f"Сарнай $\\log_{{{bs}}} ({l}) = \\log_{{{bs}}} {pa} + \\log_{{{bs}}} {pb}$ нь зүүн тал тодорхойлогдсон бүх $x$-д үнэн гэжээ. Энэ буруу. ${lo} \\le x \\le {hi}$ байх бүхэл $x$-ийн дотроос зүүн тал нь тодорхойлогдсон, баруун тал нь тодорхойлогдоогүй хэдэн тоо байна вэ?", f"Sarnai says that $\\log_{{{bs}}} ({l}) = \\log_{{{bs}}} {pa} + \\log_{{{bs}}} {pb}$ is true for every $x$ for which the left side is defined. This is wrong. Among the integers $x$ with ${lo} \\le x \\le {hi}$, for how many is the left side defined but not the right side?",
             m(n_), [o(len(left), "left-only", "Энэ нь зүүн тал тодорхойлогдох бүх тоо. Заримд нь баруун тал ч тодорхойлогдоно.", "That counts every number for which the left side is defined. For some of them the right side is defined too."),
                     o(len(both), "both-sides", "Энэ нь хоёр тал хоёулаа тодорхойлогдох тоонуудын тоо.", "That is how many numbers have both sides defined."),
                     o(n_ + 1, "edge-counted", f"$x = {edge}$ үед зүүн талын доторх нь $0$ тул логарифм байхгүй.", f"At $x = {edge}$ the inside on the left is $0$, so it has no logarithm.")],
             (f"${l} > 0$ нь $x < {edge}$ эсвэл $x > {-edge if edge else 5}$ үед биелнэ. Баруун талд ${a} > 0$ ба ${b} > 0$ хоёулаа хэрэгтэй тул $x > {-edge if edge else 5}$. Ялгаатай нь ${lo} \\le x \\le {top}$, ийм ${n_}$ бүхэл тоо бий.", f"${l} > 0$ holds for $x < {edge}$ or $x > {-edge if edge else 5}$. The right side needs both ${a} > 0$ and ${b} > 0$, so $x > {-edge if edge else 5}$. The difference is ${lo} \\le x \\le {top}$, which has ${n_}$ integers."),
             ("Хоёр талын тодорхойлогдох мужийг тус тусад нь олоорой.", "Find the domain of each side separately."),
             [f"Eq({top}-({lo})+1, {n_})", f"({py(l)}).subs(x, {top}) > 0", f"({py(b)}).subs(x, {top}) < 0", f"Eq(({py(l)}).subs(x, {edge}), 0)"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Хоёр функц нэг бодлогод", "Two functions in one problem"),
         ("Графикаас уншсан зүйлээ илтгэгч эсвэл логарифмтай холбоно.", "Connect what you read from a graph with an exponential or a logarithm."),
         ("Парабол, шулуун, прогресс, загварыг илтгэгч ба логарифм функцтэй хослуулж бодох.", "Combine parabolas, lines, progressions and models with exponential and logarithmic functions."),
         ("Дотор талын функцийн утгыг эхлээд олж, дараа нь гадна талын функц өсөх үү, буурах уу гэдгийг харна.", "Find the values of the inner function first, then see whether the outer one increases or decreases."))


@H.kind("figure", 2, [(2, -1, 1, 3, 1, "2"), (Q(1, 2), 1, -2, -4, 1, "\\left(\\frac{1}{2}\\right)"), (3, 1, 2, -1, 0, "3")])
def _(b, a, h, k, mx, bs):
    g = lambda x: a * (x - h) ** 2 + k
    v = Q(b) ** k
    vals = [float(b) ** g(h + i / 7) for i in range(-30, 31)]
    assert near(max(vals) if mx else min(vals), v)
    w = ("хамгийн их", "greatest") if mx else ("хамгийн бага", "least")
    inc = b > 1
    return P(f"Зурагт $y = g(x)$ параболыг өгчээ. $f(x) = {bs}^{{g(x)}}$ функцийн {w[0]} утгыг олоорой.", f"The figure shows the parabola $y = g(x)$. Find the {w[1]} value of $f(x) = {bs}^{{g(x)}}$.",
             m(v), [o(k, "inner-value", "Энэ нь $g(x)$ функцийн оройн утга. Түүнийг илтгэгч болгож тавиарай.", "That is the value of $g(x)$ at the vertex. Put it in the exponent."),
                    o(Q(b) ** h, "x-for-y", "Оройн $x$ координатыг илтгэгчид тавьжээ. $g(x)$-ийн утга нь $y$ координат.", "The $x$-coordinate of the vertex was used as the exponent. The value of $g(x)$ is the $y$-coordinate."),
                    o(Q(b) * k, "multiply-for-power", "Суурийг илтгэгчээр үржүүлжээ.", "The base was multiplied by the exponent.")],
             (f"Параболын орой ${pt(h, k)}$ тул $g(x) {'\\le' if a < 0 else '\\ge'} {k}$. ${bs}^t$ нь $t$ өсөхөд {'өснө' if inc else 'буурна'}. Иймд {w[0]} утга нь ${bs}^{{{k}}} = {rat(v)}$.", f"The vertex is ${pt(h, k)}$, so $g(x) {'\\le' if a < 0 else '\\ge'} {k}$. As $t$ grows, ${bs}^t$ {'increases' if inc else 'decreases'}. So the {w[1]} value is ${bs}^{{{k}}} = {rat(v)}$."),
             ("$g(x)$ ямар утгуудыг авч болохыг графикаас уншаарай.", "Read from the graph which values $g(x)$ can take."),
             [f"Eq({S(b)}**({k}), {S(v)})"], fig=plane(paths=curve(g, (-6, 6), (-6, 6)), points=[(h, k)]))


@H.kind("figure", 3, [(2, 1, "y = 10x^2", "y = 2x + 1", "y = x^2", "y = 10 \\cdot 100^x", lambda x: 10 * x ** 2), (-1, 3, "y = \\frac{1000}{x}", "y = -x + 3", "y = \\frac{3}{x}", "y = 1000 \\cdot \\left(\\frac{1}{10}\\right)^x", lambda x: 1000 / x), (Q(1, 2), 1, "y = 10\\sqrt{x}", "y = \\frac{1}{2}x + 1", "y = \\sqrt{x}", "y = 10 \\cdot (\\sqrt{10})^x", lambda x: 10 * math.sqrt(x))])
def _(s, c, ans, w1, w2, w3, fn):
    for x in (0.3, 1, 4, 70):
        assert near(math.log10(fn(x)), float(s) * math.log10(x) + c)
    X, Y = (-1, 5), (-1, 5)
    seg_ = [(x, s * x + c) for x in (0, 2 if s != 2 else 1)]
    return P("Зурагт хоёр тэнхлэг дээр $\\log x$ ба $\\log y$-ийг тэмдэглэж, $x$, $y$-ийн хамаарлыг шулуунаар дүрсэлжээ. $y$-ийг $x$-ээр илэрхийлсэн томьёог логарифмгүй бичээрэй. Энд $\\log$ нь $10$ суурьтай.", "In the figure the axes show $\\log x$ and $\\log y$, and the relation between $x$ and $y$ appears as a line. Write the formula for $y$ in terms of $x$ without logarithms. Here $\\log$ has base $10$.",
             m(ans), [o(w1, "log-axes-ignored", "Тэнхлэг дээр $x$, $y$ биш, тэдгээрийн логарифм байна.", "The axes show the logarithms of $x$ and $y$, not $x$ and $y$."),
                      o(w2, "intercept-as-factor", f"$\\log x = 0$ үед $\\log y = {c}$. Үржүүлэгч нь ${c}$ биш, $10^{{{c}}}$.", f"When $\\log x = 0$, $\\log y = {c}$. The factor is $10^{{{c}}}$, not ${c}$."),
                      o(w3, "exponential-for-power", "Энэ нь хэвтээ тэнхлэг дээр $x$ өөрөө байх үеийн томьёо.", "That would be right if the horizontal axis showed $x$ itself.")],
             (f"Шулуун: $\\log y = {lin(s, c, chr(92) + 'log x')}$. Иймд $y = 10^{{{c}}} \\cdot x^{{{rat(s)}}}$, өөрөөр хэлбэл ${ans}$.", f"The line is $\\log y = {lin(s, c, chr(92) + 'log x')}$. So $y = 10^{{{c}}} \\cdot x^{{{rat(s)}}}$, that is ${ans}$."),
             ("Эхлээд $u = \\log x$, $v = \\log y$ гэж тэмдэглээд шулууны тэгшитгэлийг бичээрэй.", "First call $u = \\log x$, $v = \\log y$ and write the equation of the line."),
             [f"Eq(simplify(10**({c}+({S(s)})*log({x})/log(10)) - 10**{c}*Integer({x})**({S(s)})), 0)" for x in (10, 100)],
             fig=plane(x=X, y=Y, lines=[(s, c)], xLabel="log x", yLabel="log y", points=[(float(a), float(b)) for a, b in seg_]))


@H.kind("figure", 2, [(2, 0, 0, 3, (-1, 5)), (3, 0, 0, 2, (-1, 4)), (2, 1, 3, 2, (0, 9))])
def _(b, sh, x0, n_, G_):
    f = lambda x: b ** (x - sh)
    v = [x0]
    for _i in range(n_ + 1):
        v.append(f(v[-1]))
    path = [(x0, 0 if x0 == 0 else x0)]
    for i in range(1, n_ + 1):
        path += [(v[i - 1], v[i])] + ([(v[i], v[i])] if i < n_ else [])
    ex = f"{b}^{{{lin(1, -sh)}}}" if sh else f"{b}^x"
    pts = [(v[i - 1], v[i], f"A_{i}".replace("_1", "₁").replace("_2", "₂").replace("_3", "₃")) for i in range(1, n_ + 1)]
    last, prev, ans = v[n_], v[n_ - 1], v[n_ + 1]
    c1 = curve(f, G_, G_)
    st0 = f"${pt(x0, x0)}$"
    return P(f"Зурагт $y = {ex}$ ба $y = x$ графикийн хооронд шат зуржээ: {st0} цэгээс эхлээд илтгэгч функцийн график хүртэл босоо, дараа нь $y = x$ шулуун хүртэл хэвтээ явна. Энэ хоёр алхам ээлжилнэ. Илтгэгч функцийн график дээр $A_1$, $A_2$, $\\ldots$ цэгүүд гарна. $A_{n_+1}$ цэгийн $y$ координатыг олоорой.", f"In the figure a staircase is drawn between the graphs of $y = {ex}$ and $y = x$. From {st0} it goes vertically to the exponential graph, then horizontally to the line $y = x$, and these two moves repeat. It meets the exponential graph at $A_1$, $A_2$, $\\ldots$. Find the $y$-coordinate of $A_{n_+1}$.",
             m(ans), [o(last * b, "one-step-of-x", "$x$ нэгээр өссөн гэж үзжээ. Шат бүр $x$-ийг өмнөх өндөртэй нь тэнцүү болгоно.", "This takes $x$ to grow by one. Each stair makes $x$ equal to the last height."),
                      o(last + (last - prev), "same-stairs", "Шатны өндрийг ижил гэж үзжээ. Шат улам өндөр болно.", "The stairs were taken to be equally high. They get higher and higher."),
                      o(last, "x-for-y", f"Энэ нь $A_{n_+1}$ цэгийн $x$ координат.", f"That is the $x$-coordinate of $A_{n_+1}$.")],
             (f"Хэвтээ алхам $x$-ийг өмнөх $y$-тэй тэнцүү болгоно. $A_{n_}$ цэгийн $y = {last}$ тул $A_{n_+1}$ цэгийн $x = {last}$. $y = {b}^{{{last - sh}}} = {ans}$.", f"The horizontal move makes $x$ equal to the last $y$. At $A_{n_}$, $y = {last}$, so at $A_{n_+1}$, $x = {last}$ and $y = {b}^{{{last - sh}}} = {ans}$."),
             ("Хэвтээ алхмын дараа цэг $y = x$ шулуун дээр байна. Тэнд $x$ хэд вэ?", "After a horizontal move the point is on $y = x$. What is $x$ there?"),
             [f"Eq({b}**({v[i]}-{sh}), {v[i+1]})" for i in range(n_ + 1)],
             fig=plane(x=G_, y=G_, points=pts, lines=[(1, 0, None, True)], paths=c1 + [[(float(p), float(q)) for p, q in path]], blue=[len(c1)]))


@H.kind("multi-step", 2, [(3, 4, 15, 10), (2, 3, 18, 9), (5, 2, 24, 8)])
def _(b, a, d, x):
    r2 = -(d * a) // x
    assert x * x == a * (x + d) and r2 * r2 == a * (r2 + d)
    l = lambda t: f"\\log_{{{b}}} {t}"
    return P(f"${l(a)}$, ${l('x')}$, ${l(f'(x + {d})')}$ тоонууд энэ дарааллаараа арифметик прогресс үүсгэнэ. $x$-ийг олоорой.", f"The numbers ${l(a)}$, ${l('x')}$, ${l(f'(x + {d})')}$, in this order, form an arithmetic progression. Find $x$.",
             m(x), [o(r2, "outside-domain", "Энэ утгад $\\log x$ тодорхойлогдохгүй.".replace("\\log x", l("x")), f"For this value ${l('x')}$ is not defined."),
                    o(f"{r2},\\ {x}", "outside-domain", "Хоёр утгын нэгд нь логарифм тодорхойлогдохгүй.", "For one of the two values the logarithm is not defined."),
                    o(a + d, "logs-dropped", f"Логарифмуудыг орхиж, ${a}$, $x$, $x + {d}$ өөрсдийг нь арифметик прогресс гэж үзжээ.", f"The logarithms were dropped and ${a}$, $x$, $x + {d}$ themselves were taken as an arithmetic progression.")],
             (f"$2{l('x')} = {l(a)} + {l(f'(x + {d})')}$, эндээс $x^2 = {a}(x + {d})$. $x = {x}$ эсвэл $x = {r2}$. $x > 0$ тул $x = {x}$.", f"$2{l('x')} = {l(a)} + {l(f'(x + {d})')}$, so $x^2 = {a}(x + {d})$. This gives $x = {x}$ or $x = {r2}$. As $x > 0$, $x = {x}$."),
             ("Арифметик прогрессийн дунд гишүүн хоёр хөршийнхөө дундаж.", "In an arithmetic progression the middle term is the average of its neighbours."),
             [f"Eq(simplify(2*log({x})-log({a})-log({x+d})), 0)"])


@H.kind("modelling", 3, [(25, 200), (20, 300), (10, 120)])
def _(r, h):
    v = Q(h * 100, r)
    assert v.q == 1
    q = 1 + Q(r, 100)
    return P(f"Цөөрмийн загас жил бүр ${r}\\%$-иар өсдөг. Жилийн эцэст өсөлтийн дараа ${h}$ загас барина. Эхэндээ $N$ загастай. Загасны тоо жил ирэх тусам олширч байхын тулд $N$ ямар байх ёстой вэ? Тэнцэтгэл бишээр бичээрэй.", f"The fish in a pond increase by ${r}\\%$ every year. At the end of each year, after this growth, ${h}$ fish are caught. At first there are $N$ fish. For which $N$ does the number of fish rise from year to year? Write an inequality.",
             m(f"N > {v}"), [o(f"N > {h}", "catch-for-stock", f"${h}$ загас бол зөвхөн барих тоо. Ийм цөөн загасны өсөлт барих тоог нөхөхгүй.", f"The ${h}$ fish is only the catch. The growth of so few fish does not make up for it."),
                             o(f"N \\ge {v}", "balance-included", f"$N = {v}$ үед өсөлт ба барих тоо тэнцэж, загасны тоо хэвээрээ байна.", f"For $N = {v}$ the growth equals the catch, and the number stays the same."),
                             o(f"N < {v}", "flip", f"$N < {v}$ үед жилийн өсөлт ${h}$ загаснаас бага тул тоо цөөрнө.", f"For $N < {v}$ the yearly growth is less than ${h}$ fish, so the number falls.")],
             (f"Нэг жилийн дараа ${dec(q)}N - {h}$ болно. ${dec(q)}N - {h} > N$, эндээс ${dec(q-1)}N > {h}$, $N > {v}$. Дараагийн жилүүдэд тоо улам их тул өсөлт үргэлжилнэ.", f"After one year there are ${dec(q)}N - {h}$. From ${dec(q)}N - {h} > N$ we get ${dec(q-1)}N > {h}$, so $N > {v}$. In later years the number is greater still, so it keeps rising."),
             ("Загасны тоо яг хэвээрээ байх $N$-ийг эхлээд олоорой.", "First find the $N$ for which the number of fish does not change."),
             [f"Eq({S(q)}*{v}-{h}, {v})", f"{S(q)}*{v+1}-{h} > {v+1}"])


@H.kind("figure", 3, [(1, -2, -3, -1, 3, (-6, 6), 2), (-1, 2, 3, -1, 3, (-6, 6), 2), (1, 3, -4, -4, 1, (-6, 6), 2)])
def _(a, b, c, p, q, X, bs):
    assert a * p * p + b * p + c == 0 and a * q * q + b * q + c == 0
    qv = lambda x: a * x * x + b * x + c
    f = lambda x: math.log2(qv(x)) if qv(x) > 1e-7 else None
    Y = (-6, 6)
    x2 = "x^2" if a == 1 else "-x^2"
    A_ = lambda u, v: f"${pt(u, v)}$"
    ins = (f"$({lin(1, -p)})({lin(1, -q)})$" if a == 1 else f"$-({lin(1, -p)})({lin(1, -q)})$")
    return P(f"Зурагт $y = \\log_2 ({x2} + bx + c)$ функцийн графикийг хоёр босоо асимптоттой нь өгчээ. $b$ ба $c$-г олоорой. Хариуг $(b,\\ c)$ хосоор бичээрэй.", f"The figure shows the graph of $y = \\log_2 ({x2} + bx + c)$ with its two vertical asymptotes. Find $b$ and $c$. Write the answer as a pair $(b,\\ c)$.",
             A_(b, c), [(A_(-b, c), "sign", ("$b$-ийн тэмдгийг шалгаарай. Хаалтыг нээж үзээрэй.", "Check the sign of $b$ by expanding the brackets.")),
                        (A_(p, q), "asymptotes-for-coefficients", ("Энэ нь асимптотуудын $x$. Тэдгээр нь квадрат гурван гишүүнтийн тэгүүд.", "Those are the $x$ of the asymptotes. They are the zeros of the quadratic.")),
                        (A_(c, b), "swapped", ("$b$ ба $c$-гийн дарааллыг сольжээ.", "The $b$ and $c$ are in the wrong order."))],
             (f"Асимптот дээр логарифмын доторх нь $0$ болно: тэгүүд нь $x = {p}$, $x = {q}$. Иймд доторх илэрхийлэл {ins}, өөрөөр хэлбэл ${x2} {'-' if b < 0 else '+'} {abs(b)}x {sg(c)}$.", f"At an asymptote the inside of the logarithm is $0$: the zeros are $x = {p}$ and $x = {q}$. So the inside is {ins}, that is ${x2} {'-' if b < 0 else '+'} {abs(b)}x {sg(c)}$."),
             ("Логарифмын график хаана босоо асимптоттой байдаг вэ?", "Where does the graph of a logarithm have a vertical asymptote?"),
             [f"Eq({a}*({z})**2+({b})*({z})+({c}), 0)" for z in (p, q)],
             fig=plane(x=X, y=Y, paths=curve(f, X, Y, 480), verticals=[dict(x=z, dashed=True) for z in (p, q)]))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Нэг арга хангалттай биш. Графикаар төсөөлж, томьёогоор шалгаарай.", "One method is not enough. Picture the graph and check with the formula."),
         ("Орлуулга, параметр, тоон чанарыг илтгэгч ба логарифмтай хослуулах.", "Combine substitution, parameters and number properties with exponentials and logarithms."),
         ("Шинэ хувьсагч оруулбал түүний авч болох утгуудыг заавал бичнэ.", "When you bring in a new variable, always write which values it can take."))


@Z.kind("multi-step", 4, [6, 2, 10])
def _(k):
    t = max(Q(2), Q(k, 2))
    v = t * t - 2 - k * t
    assert near(min(4 ** x + 4 ** -x - k * (2 ** x + 2 ** -x) for x in (i / 2000 for i in range(-8000, 8001))), v, 1e-3)
    e = f"4^x + 4^{{-x}} - {k}(2^x + 2^{{-x}})"
    ok = k > 4
    fb = (("$x = 0$ үеийн утга хамгийн бага нь биш.", "The value at $x = 0$ is not the least one.") if ok else ("$2^x + 2^{-x}$ хамгийн багадаа $2$ тул $t = 1$ байж болохгүй.", "$2^x + 2^{-x}$ is at least $2$, so $t = 1$ is impossible."))
    alt = -2 - 2 * k + 4 if ok else -Q(k * k, 4) - 2
    return P(f"${e}$ илэрхийллийн хамгийн бага утгыг олоорой.", f"Find the least value of ${e}$.",
             m(v), [(m(alt), "range-of-t", fb), o(v + 2, "square-of-sum", "$4^x + 4^{-x}$-ийг $t^2$ гэж авчээ. $t^2$-ийн хаалтыг нээхэд $2$ илүү гардаг.", "$4^x + 4^{-x}$ was taken as $t^2$. Expanding $t^2$ gives an extra $2$."),
                    o(v + 4, "square-of-sum", "$4^x + 4^{-x} = t^2 - 2$. Тэмдгийг эсрэгээр авчээ.", "$4^x + 4^{-x} = t^2 - 2$. The sign of the $2$ was turned round.")],
             (f"$t = 2^x + 2^{{-x}}$ гэвэл $t \\ge 2$, $4^x + 4^{{-x}} = t^2 - 2$. $t^2 - {k}t - 2$ параболын орой $t = {rat(Q(k,2))}$. {'Энэ нь $t \\ge 2$ нөхцөлийг хангана' if ok else 'Энэ нь $2$-оос бага тул хамгийн бага утга $t = 2$ үед гарна'}. Хамгийн бага утга ${v}$.", f"With $t = 2^x + 2^{{-x}}$ we have $t \\ge 2$ and $4^x + 4^{{-x}} = t^2 - 2$. The parabola $t^2 - {k}t - 2$ has its vertex at $t = {rat(Q(k,2))}$. {'This satisfies $t \\ge 2$' if ok else 'This is less than $2$, so the least value comes at $t = 2$'}. The least value is ${v}$."),
             ("$t = 2^x + 2^{-x}$ гэж тэмдэглээд $t^2$-ийг бодоорой. $t$ ямар утга авч болох вэ?", "Put $t = 2^x + 2^{-x}$ and work out $t^2$. Which values can $t$ take?"),
             [f"Eq({S(t)}**2-2-{k}*{S(t)}, {v})", f"{S(t)} >= 2"])


@Z.kind("multi-step", 5, [(6, 10, 3), (2, 10, 2), (12, 15, 4)])
def _(c, R_, kt):
    def count(k):
        d = k * k - k - c
        if d < 0:
            return 0
        rt = {k + math.sqrt(d), k - math.sqrt(d)}
        return len([t for t in rt if t > 1e-9])
    good = [k for k in range(-R_, R_ + 1) if count(k) == 1]
    low = [k for k in good if k < 0]
    assert good == list(range(-R_, -c)) + [kt] and count(1 - kt) == 0 and count(-c) == 0
    n_ = len(good)
    return P(f"$4^x - 2k \\cdot 2^x + k + {c} = 0$ тэгшитгэл яг нэг бодит шийдтэй байх бүхэл $k$ тоо $-{R_} \\le k \\le {R_}$ завсарт хэд байх вэ?", f"For how many integers $k$ with $-{R_} \\le k \\le {R_}$ does the equation $4^x - 2k \\cdot 2^x + k + {c} = 0$ have exactly one real solution?",
             m(n_), [o(n_ - 1, "tangent-case", f"$t = 2^x$-ийн хувьд хоёр язгуур давхцах тохиолдлыг мартжээ.", "The case in which the two roots for $t = 2^x$ coincide was forgotten."),
                     o(n_ + 1, "zero-root", f"$k = {-c}$ үед $t = 0$ эсвэл $t < 0$ гарна. $2^x$ эдгээр утгыг авахгүй.", f"For $k = {-c}$ we get $t = 0$ or $t < 0$. $2^x$ never takes these values."),
                     o(1, "discriminant-only", "Зөвхөн язгуурууд давхцах тохиолдлыг авчээ. Нэг язгуур эерэг, нөгөө нь сөрөг байж бас болно.", "Only the case of equal roots was used. One root can also be positive and the other negative.")],
             (f"$t = 2^x > 0$: $t^2 - 2kt + k + {c} = 0$. Яг нэг эерэг язгуур хэрэгтэй. Язгуурууд давхцвал $k^2 - k - {c} = 0$: $k = {kt}$ үед $t = {kt}$ тохирно, $k = {1-kt}$ үед $t$ сөрөг. Язгуурууд өөр тэмдэгтэй бол $k + {c} < 0$, $k < {-c}$: энэ завсарт ийм ${len(low)}$ тоо бий. Нийт ${n_}$.", f"With $t = 2^x > 0$: $t^2 - 2kt + k + {c} = 0$ must have exactly one positive root. Equal roots need $k^2 - k - {c} = 0$: $k = {kt}$ gives $t = {kt}$, which works, and $k = {1-kt}$ gives a negative $t$. Roots of different signs need $k + {c} < 0$, so $k < {-c}$: there are ${len(low)}$ such integers here. In all ${n_}$."),
             ("$t = 2^x$ гэж орлуулаарай. $t$-ийн яг нэг эерэг утга ямар хоёр тохиолдолд гарах вэ?", "Put $t = 2^x$. In which two cases is there exactly one positive value of $t$?"),
             [f"Eq({kt}**2-{kt}-{c}, 0)", f"Eq({-c}-1-(-{R_})+1+1, {n_})"])


@Z.kind("open", 4, [(3, 2), (4, 3), (5, 2)])
def _(p, q):
    M = 1000
    prs = [(n_ ** q, n_ ** p) for n_ in range(2, 1001) if n_ ** p <= M and n_ ** q <= M]
    brute = []
    for a in range(2, M + 1):
        r_ = round(a ** (p / q))
        brute += [(a, b) for b in (r_ - 1, r_, r_ + 1) if 2 <= b <= M and b ** q == a ** p]
    assert brute == prs
    n_ = len(prs)
    only_a = len([i for i in range(2, 1001) if i ** q <= M])
    top = n_ + 1
    return P(f"$a$, $b$ нь $2$-оос $1000$ хүртэлх натурал тоонууд бөгөөд $\\log_a b = {F(p, q)}$. Ийм хэдэн $(a,\\ b)$ хос байдаг вэ?", f"$a$ and $b$ are whole numbers from $2$ to $1000$, and $\\log_a b = {F(p, q)}$. How many such pairs $(a,\\ b)$ are there?",
             m(n_), [o(only_a, "one-bound", f"Зөвхөн $a \\le 1000$ гэдгийг тооцжээ. $b$ ч $1000$-аас ихгүй байх ёстой.", "Only $a \\le 1000$ was used. $b$ must not be greater than $1000$ either."),
                     o(n_ + 1, "base-one", "$n = 1$-ийг бас тоолжээ. Логарифмын суурь $1$ байж болохгүй.", "$n = 1$ was counted too. The base of a logarithm cannot be $1$."),
                     o(1, "first-found", f"$({2**q},\\ {2**p})$ хосоос гадна өөр хос бий.", f"There are more pairs besides $({2**q},\\ {2**p})$.")],
             (f"$b^{{{q}}} = a^{{{p}}}$ тул $a = n^{{{q}}}$, $b = n^{{{p}}}$ хэлбэртэй. $n \\ge 2$ ба $n^{{{p}}} \\le 1000$ байх ёстой. ${top}^{{{p}}} = {big(top**p)}$, ${top+1}^{{{p}}} = {big((top+1)**p)}$ тул $n$ нь $2$-оос ${top}$ хүртэл, нийт ${n_}$ хос.", f"$b^{{{q}}} = a^{{{p}}}$, so $a = n^{{{q}}}$ and $b = n^{{{p}}}$ with $n \\ge 2$ and $n^{{{p}}} \\le 1000$. As ${top}^{{{p}}} = {big(top**p)}$ and ${top+1}^{{{p}}} = {big((top+1)**p)}$, $n$ goes from $2$ to ${top}$: ${n_}$ pairs."),
             ("Илтгэгч хэлбэрт шилжүүлээд, $a$ ямар зэргийн тоо байх ёстойг бодоорой.", "Go over to powers and think what kind of power $a$ has to be."),
             [f"{top}**{p} <= 1000", f"{top+1}**{p} > 1000", f"Eq({top}-2+1, {n_})"])


@Z.kind("figure", 4, [(2, 2, 1, "4", Q(1, 2)), (3, 3, Q(1, 2), "2", Q(3, 2)), (2, 4, Q(2, 3), "2", Q(8, 3))])
def _(b, r, x, _w, xb):
    x = Q(x)
    assert Q(b) ** 0 == 1 and near(float(b) ** float(x) / float(x), float(b) ** float(r * x) / float(r * x))
    fx = lambda t: 0.6 * 3 ** t
    # one shape for all three sets, not to scale: a line through O cuts the graph at t = 0.5 and t = 1.5
    fig = sketch([(fx, "accent")], [seg("O", "e", color="blue")], {"O": (0, 0), "e": (1.85, 1.85 * fx(0.5) * 2), "A": (0.5, fx(0.5)), "B": (1.5, fx(1.5))}, (-1.4, 2.6), (-0.4, 4.2), ("O", "A", "B"), 190)
    e = Q(1, r - 1)
    return P(f"Зурагт $O$ координатын эхийг дайрсан шулуун $y = {b}^x$ графикийг $A$ ба $B$ цэгт огтолно. $B$ цэгийн $x$ координат $A$ цэгийнхээс ${r}$ дахин их. $A$ цэгийн $x$ координатыг олоорой. Зураг масштабгүй.", f"In the figure a line through the origin $O$ cuts the graph of $y = {b}^x$ at $A$ and $B$. The $x$-coordinate of $B$ is ${r}$ times that of $A$. Find the $x$-coordinate of $A$. Not to scale.",
             m(x), [o(r * x, "other-point", "Энэ нь $B$ цэгийн $x$ координат.", "That is the $x$-coordinate of $B$."),
                    o(Q(b) ** (r * x) if (r * x).q == 1 else f"\\sqrt{{{b}}}" if x == Q(1, 2) else f"\\sqrt[3]{{{b**2}}}", "y-for-x", "Энэ нь $x$ координат биш, цэгийн өндөр.", "That is the height of a point, not its $x$-coordinate."),
                    o(-x, "sign", "Тэмдгээ шалгаарай. $x < 0$ үед график ба шулуун ийм байрлалтай огтлолцохгүй.", "Check the sign. For $x < 0$ the line and the graph do not meet in this way.")],
             (f"$A(a,\\ {b}^a)$, $B({r}a,\\ {b}^{{{r}a}})$. $O$-г дайрсан нэг шулуун дээр байх тул $B$-ийн өндөр $A$-гийнхаас бас ${r}$ дахин их: ${b}^{{{r}a}} = {r} \\cdot {b}^a$. Иймд ${b}^{{{r-1 if r > 2 else ''}a}} = {r}$, $a = {rat(x)}$.", f"$A(a,\\ {b}^a)$ and $B({r}a,\\ {b}^{{{r}a}})$. They lie on one line through $O$, so the height of $B$ is also ${r}$ times that of $A$: ${b}^{{{r}a}} = {r} \\cdot {b}^a$. Hence ${b}^{{{r-1 if r > 2 else ''}a}} = {r}$ and $a = {rat(x)}$."),
             ("$O$-г дайрсан шулуун дээр $x$ хэд дахин ихэсвэл $y$ төдий дахин ихэснэ.", "On a line through $O$, when $x$ becomes some number of times as large, so does $y$."),
             [f"Eq({b}**({S(r*x)}), {r}*{b}**({S(x)}))"], fig=fig)


PARTS = [A, B, C, D, E, Fp, G, H, Z]
