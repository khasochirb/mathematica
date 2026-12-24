# -*- coding: utf-8 -*-
"""Grade 11 · Functions and transformations.

Skill: run a function on an expression or on another function, find a domain
and a range, move, stretch and reflect a graph and say it in one formula
y = a f(x - h) + k, and undo a function with its inverse.
What goes wrong: only one x replaced, the order of a composition, the
direction of f(x + 3), k multiplied by a, the two mirrors mixed up,
f^{-1} read as 1/f, a restriction forgotten.
Can do it: from a graph, a table or a story pass to the formula and back,
follow a point through every layer both ways, and explain why a claim about
graphs holds always, sometimes or never.
"""
from bank_kit import WHY, F, P, Part, Q, S, W, big, curve, geo_fig, lin, par, plane, pt, rat, seg, sg, table

UNIT, PREFIX = "functions-and-transformations", "g11-fn"
TITLE = ("Функц ба хувиргалт", "Functions & Transformations")
BLURB = ("Функцийн тэмдэглэгээ ба давхар функц, тодорхойлогдох ба утгын муж, графикийг шилжүүлэх, сунгах, тэгш хэмээр хувиргах, тэгш ба сондгой функц, урвуу функц.",
         "Function notation and composition, domain and range, shifting, stretching and reflecting graphs, even and odd functions, and inverse functions.")
MASTERY = {
    "skill": ("Функцийг илэрхийлэл, график, хүснэгтээр уншиж, графикийг $y = a \\cdot f(x-h) + k$ хэлбэрээр хувиргаж, урвуу функцийг олно.",
              "Read a function as a rule, a graph or a table, transform its graph as $y = a \\cdot f(x-h) + k$, and find its inverse."),
    "mistakes": [
        ("Илэрхийллийг $x$-ийн зөвхөн нэгд нь орлуулах.", "Putting an expression in place of only one $x$."),
        ("$f(x+3)$-ыг баруун тийш шилжилт гэж унших.", "Reading $f(x+3)$ as a shift to the right."),
        ("$a \\cdot f(x) + k$ үед $k$-г бас $a$-гаар үржүүлэх.", "Multiplying $k$ by $a$ as well in $a \\cdot f(x) + k$."),
        ("$-f(x)$ ба $f(-x)$ хоёрын тэгш хэмийн тэнхлэгийг солих.", "Mixing up the mirrors of $-f(x)$ and $f(-x)$."),
        ("$f^{-1}(x)$-ийг $\\frac{1}{f(x)}$ гэж ойлгох.", "Taking $f^{-1}(x)$ for $\\frac{1}{f(x)}$."),
    ],
    "canDo": ("График, хүснэгт, өгүүлбэрээс хувиргалтын томьёог бичиж, цэгийг хоёр тийш нь мөрдөж, графикийн тухай дүгнэлт үргэлж үнэн эсэхийг тайлбарлана.",
              "Write the formula of a transformation from a graph, a table or a story, follow a point both ways, and explain whether a claim about graphs is always true."),
}
WHY.update({
    "order": ("Функцүүдийн дарааллыг сольжээ. Дотор талын функцийг эхэлж бодно.", "The functions were used in the wrong order. The inner one goes first."),
    "one-x": ("$x$ байгаа газар бүрт бүтэн илэрхийллийг орлуулна. Нэгийг нь орхижээ.", "The whole expression goes in for every $x$. One was missed."),
    "halfway": ("Энэ нь дотор талын функцийн утга. Асуусан тоо биш.", "That is the value of the inner function, not the number asked for."),
    "flip": ("Тэнцэтгэл бишийн тэмдэг эсрэг байна. Нэг тоо авч шалгаарай.", "The inequality points the wrong way. Test one number."),
    "strict": ("Хязгаарын утга өөрөө бас орно.", "The end value itself is also included."),
    "inside-sign": ("Хэвтээ шилжилтийн чиглэлийг эсрэгээр авчээ. Доторх илэрхийлэл ямар $x$-д тэг болохыг олоорой.", "The sideways shift went the wrong way. Find the $x$ that makes the inside zero."),
    "outside-sign": ("Босоо шилжилтийн чиглэлийг эсрэгээр авчээ.", "The vertical shift went the wrong way."),
    "in-out": ("Хэвтээ ба босоо шилжилтийг сольжээ.", "The horizontal and the vertical shift are swapped."),
    "scaled-x": ("$f(x)$-ийн гадна байгаа үржүүлэгч зөвхөн $y$-ийг өөрчилнө. $x$ хэвээр үлдэнэ.", "A factor outside $f(x)$ changes only $y$. The $x$ stays."),
    "mirror": ("Тэгш хэмийн тэнхлэгийг сольжээ. $-f(x)$ нь графикийг $x$ тэнхлэгийн, $f(-x)$ нь $y$ тэнхлэгийн хувьд тэгш хэмээр хувиргана.", "The mirrors are mixed up. $-f(x)$ reflects in the $x$-axis and $f(-x)$ in the $y$-axis."),
    "a-sign": ("Үржүүлэгчийн тэмдгийг алджээ.", "The sign of the factor was lost."),
    "forgot-a": ("Үржүүлэгчийг мартжээ.", "The factor was forgotten."),
    "forgot-k": ("Хамгийн сүүлд нэмэх тогтмол тоог мартжээ.", "The constant added at the end was forgotten."),
    "k-scaled": ("Сүүлд нэмэх тоог бас үржүүлжээ. Тэр тоо үржүүлсний дараа нэмэгдэнэ.", "The number added at the end was multiplied too. It is added after multiplying."),
    "reciprocal": ("$f^{-1}$ нь $\\frac{1}{f}$ биш. Энэ нь $f$-ийг буцаадаг функц.", "$f^{-1}$ is not $\\frac{1}{f}$. It is the function that undoes $f$."),
    "forward": ("Тоог $f$-д шууд орлуулжээ. Урвуу функц гаралтаас оролтыг олно.", "That puts the number into $f$ itself. The inverse goes from the output back to the input."),
    "undo-order": ("Буцаахдаа үйлдлүүдийг эсрэг дарааллаар хийнэ.", "To undo, take the steps in the opposite order."),
    "sign": ("Тооцоонд нэг тэмдгийг алджээ.", "A sign was lost in the working."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "one-of-two": ("Хоёр хариутай. Нэгийг нь орхижээ.", "There are two answers. One is missing."),
    "example": ("Хэд хэдэн функцийн график дээр шалгаарай.", "Test it on the graphs of several functions."),
    "wrong-reason": ("Энэ нөхцөл хамаагүй. Өөр төрлийн функц авч шалгаарай.", "That condition does not matter. Try another kind of function."),
    "unchanged": ("График өөрчлөгдсөн болохоор тэгшитгэл нь бас өөрчлөгдөнө.", "The graph has changed, so its equation changes too."),
})


# --- helpers ----------------------------------------------------------------
def co(a, t):
    a = Q(a)
    return t if a == 1 else "-" + t if a == -1 else rat(a) + t


def tail(k):
    return f" {sg(k)}" if k else ""


def xh(h):
    """x - h as printed."""
    return f"x {sg(-Q(h))}" if h else "x"


def af(a, h, k, f="f"):
    """a f(x - h) + k."""
    return co(a, f"{f}({xh(h)})") + tail(k)


def rt(a, h, k):
    """a sqrt(x - h) + k."""
    return co(a, f"\\sqrt{{{xh(h)}}}") + tail(k)


def ab(a, h, k):
    return co(a, f"|{xh(h)}|") + tail(k)


def qd(a, b, c, x="x"):
    t = co(a, f"{x}^2")
    if b:
        t += f" {'-' if b < 0 else '+'} {co(abs(Q(b)), x)}"
    return t + tail(c)


def ip(pts, x):
    """The broken line through pts at x; None outside."""
    for (a, b), (c, d) in zip(pts, pts[1:]):
        if a <= x <= c:
            return b + Q((d - b) * (x - a), c - a)
    return None


def n(v):
    return f"${rat(v)}$"


def end(t, v, case):
    """$t$ with the ending of the whole number v, the last number read in t."""
    return f"${t}$-{W(abs(v), case).rsplit('-', 1)[1]}"


def pts_(*p):
    return ",\\ ".join(pt(*q) for q in p)


def gr(*paths, x=(-6, 6), y=(-6, 6), **kw):
    if "points" in kw:
        kw["points"] = [(float(p[0]), float(p[1]), *p[2:]) for p in kw["points"]]
    return plane(x=x, y=y, paths=[[(float(a), float(b)) for a, b in p] for p in paths], **kw)


def moved(p, a, h, k):
    return [(x + h, a * y + k) for x, y in p]


def side(h):
    """How far and which way, for a horizontal shift."""
    return (f"${abs(h)}$ нэгж {'баруун' if h > 0 else 'зүүн'} тийш", f"${abs(h)}$ {'unit' if abs(h) == 1 else 'units'} {'right' if h > 0 else 'left'}")


def up(k):
    return (f"${abs(k)}$ нэгж {'дээш' if k > 0 else 'доош'}", f"${abs(k)}$ {'unit' if abs(k) == 1 else 'units'} {'up' if k > 0 else 'down'}")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Функцийн тэмдэглэгээ ба давхар функц", "Function notation and composition"),
         ("Оролтыг $x$ бүрийн оронд бүхлээр нь бичнэ. Давхар функцийг дотроос нь бодно.", "Write the whole input in place of every $x$. Work a composition from the inside."),
         ("Илэрхийлэл оролттой утгыг олох, давхар функцийг зохиох ба задлах.", "Evaluate a function at an expression, and build and take apart compositions."),
         ("$f(g(x))$: эхлээд $g(x)$, дараа нь түүнийг $f$-д орлуулна.", "$f(g(x))$: first $g(x)$, then put it into $f$."))


@A.kind("direct", 1, [(2, 1, -3), (3, -4, 2), (-2, 5, 1)])
def _(a, b, c):
    f = lambda p, q: f"$f(g(x)) = {qd(p, 0, q)}$"
    return P(f"$f(x) = {lin(a, b)}$, $g(x) = {qd(1, 0, c)}$ бол $f(g(x))$-ийг олж хялбарчлаарай.", f"$f(x) = {lin(a, b)}$ and $g(x) = {qd(1, 0, c)}$. Find $f(g(x))$ and simplify it.",
             f(a, a * c + b), [(f"$f(g(x)) = {qd(a*a, 2*a*b, b*b+c)}$", "order"), (f(a, b + c), "arith", ("$g(x)$-ийг хаалтад авч бүх гишүүнийг нь үржүүлэх ёстой.", "Put $g(x)$ in brackets and multiply every term of it.")), (f(a, a * c), "arith", ("$f$-ийн сул гишүүнийг мартжээ.", "The constant term of $f$ was forgotten."))],
             (f"$f(g(x)) = {co(a, f'({qd(1, 0, c)})')} {sg(b)} = {qd(a, 0, a*c)} {sg(b)} = {qd(a, 0, a*c+b)}$.",) * 2,
             ("$f$-ийн $x$-ийн оронд $g(x)$-ийг хаалттай нь бичээрэй.", "Write $g(x)$, in brackets, in place of the $x$ in $f$."), [f"Eq(expand({a}*(x**2+({c}))+({b})), {a}*x**2+({a*c+b}))"])


@A.kind("direct", 2, [(3, 1), (-4, 2), (5, -1)])
def _(b, d):
    r = d * d + b * d
    ex = f"x {sg(d)}"
    return P(f"$f(x) = {qd(1, b, 0)}$. $f({ex}) - f(x)$ ялгаврыг хялбарчлаарай.", f"$f(x) = {qd(1, b, 0)}$. Simplify the difference $f({ex}) - f(x)$.",
             f"${lin(2*d, r)}$", [(n(r), "arith", (f"$f({ex})$ нь $f(x) + f({d})$ биш. Квадратыг задлахад дундах гишүүн гарна.", f"$f({ex})$ is not $f(x) + f({d})$. Expanding the square gives a middle term.")), (f"${lin(2*d, d*d)}$", "one-x"), (f"${lin(2*d, d*d - b*d)}$", "sign")],
             (f"$f({ex}) = ({ex})^2 {'-' if b < 0 else '+'} {abs(b)}({ex}) = {qd(1, 2*d+b, r)}$. $f(x)$-ийг хасахад ${lin(2*d, r)}$.", f"$f({ex}) = ({ex})^2 {'-' if b < 0 else '+'} {abs(b)}({ex}) = {qd(1, 2*d+b, r)}$. Subtracting $f(x)$ leaves ${lin(2*d, r)}$."),
             (f"$x$ хоёр газар байгаа. Хоёуланд нь {end(ex, d, 'acc')} орлуулаарай.", f"There are two places with $x$. Put ${ex}$ into both."), [f"Eq(expand((x+({d}))**2+({b})*(x+({d})) - x**2-({b})*x), {2*d}*x+({r}))"])


@A.kind("reverse", 2, [(2, 18), (3, 12), (4, 100)])
def _(m, c):
    r = int(Q(c, m) ** Q(1, 2))
    return P(f"$f(x) = x^2 + {c}$. $f({m}x) = {m}f(x)$ байх бүх $x$-ийг олоорой.", f"$f(x) = x^2 + {c}$. Find every $x$ for which $f({m}x) = {m}f(x)$.",
             f"$x = {-r},\\ x = {r}$", [(f"$x = {r}$", "one-of-two"), (("бүх $x$", "every $x$"), "example", (f"$f({m}x)$ ба ${m}f(x)$ ерөнхийдөө тэнцүү биш. $x = 0$ гэж шалгаарай.", f"$f({m}x)$ and ${m}f(x)$ are not equal in general. Test $x = 0$.")), (f"$x = {-c//m},\\ x = {c//m}$", "arith", ("Квадрат язгуур аваагүй байна.", "The square root was not taken."))],
             (f"${m*m}x^2 + {c} = {m}x^2 + {m*c}$, ${m*m-m}x^2 = {m*c-c}$, $x^2 = {r*r}$, $x = \\pm {r}$.",) * 2,
             (f"$f({m}x)$-д ${m}x$ бүхэлдээ квадрат зэрэгт дэвшинэ.", f"In $f({m}x)$ the whole of ${m}x$ is squared."), [f"Eq(({m}*{r})**2+{c}, {m}*({r}**2+{c}))", f"Eq(({m}*(-{r}))**2+{c}, {m}*((-{r})**2+{c}))"])


FP = [[(-4, -2), (-1, 4), (2, -2), (5, 1)], [(-5, 3), (-2, 0), (0, 4), (4, -4)], [(-4, 4), (0, -4), (3, 2), (5, 0)]]


@A.kind("figure", 3, [(0, [2, -1, 5, -4], 1), (1, [4, -5, 0, 3], -2), (2, [4, 0, -4, 5], -4)])
def _(i, g, v):
    p = FP[i]
    r = [x + 1 for x in range(4) if ip(p, g[x]) == v]
    assert len(r) == 1
    r, u = r[0], g[r[0] - 1]
    third = (n(3), "halfway", (f"$g(3) = {v}$ боловч $f({v}) = {ip(p, v)}$.", f"$g(3) = {v}$, but $f({v}) = {ip(p, v)}$.")) if i == 2 else (n(ip(p, r)), "order", (f"Энэ нь $f({r})$. Бодлого $x$-ийг асуусан.", f"That is $f({r})$. The question asks for $x$."))
    return P(f"$f$ функцийг графикаар, $g$ функцийг хүснэгтээр өгчээ. $f(g(x)) = {v}$ байх $x$-ийг хүснэгтээс олоорой.{table(['$x$', '$1$', '$2$', '$3$', '$4$'], [['$g(x)$', *map(n, g)]])}", f"The function $f$ is given by the graph and $g$ by the table. Find the $x$ in the table for which $f(g(x)) = {v}$.{table(['$x$', '$1$', '$2$', '$3$', '$4$'], [['$g(x)$', *map(n, g)]])}",
             n(r), [(n(u), "halfway"), (n(ip(p, v)), "forward", (f"Энэ нь $f({v})$. Харин ${v}$ нь гаралт, оролт биш.", f"That is $f({v})$. But ${v}$ is the output here, not the input.")), third],
             (f"Графикаас $f({u}) = {v}$. Хүснэгтээс $g({r}) = {u}$. Иймд $f(g({r})) = {v}$.", f"From the graph $f({u}) = {v}$, and from the table $g({r}) = {u}$. So $f(g({r})) = {v}$."),
             ("Хүснэгтийн $g(x)$ бүрийг графикийн $x$ тэнхлэг дээр олоорой.", "Find each $g(x)$ from the table on the $x$-axis of the graph."), [f"Eq({S(ip(p, u))}, {v})", f"Eq({[ip(p, t) for t in g].count(v)}, 1)"], fig=gr(p))


@A.kind("reverse", 2, [("(3x - 1)^5", "x^5", "3x - 1", "3x", "(3*x-1)**5", "t**5"), ("\\sqrt{x^2 + 4}", "\\sqrt{x}", "x^2 + 4", "x^2", "sqrt(x**2+4)", "sqrt(t)"), ("\\frac{5}{2x + 7}", "\\frac{5}{x}", "2x + 7", "2x", "5/(2*x+7)", "5/t")])
def _(h, f, g, part, sh, sf):
    G = lambda t: f"$g(x) = {t}$"
    return P(f"$h(x) = {h}$ функцийг $h(x) = f(g(x))$ гэж задлав. $f(x) = {f}$ бол $g(x)$-ийг олоорой.", f"The function $h(x) = {h}$ is written as $h(x) = f(g(x))$ with $f(x) = {f}$. Find $g(x)$.",
             G(g), [(G(f), "order", ("Энэ нь гадна талын функц.", "That is the outer function.")), (G(part), "halfway", ("Дотор талын илэрхийллийн зөвхөн нэг хэсэг. Тогтмол тоо нь бас дотор байна.", "That is only a part of the inner expression. The constant is inside as well.")), (G(h), "order", ("Энэ нь бүтэн $h$ функц. Түүнийг дахин $f$-д орлуулбал өөр функц гарна.", "That is the whole of $h$. Putting it into $f$ again gives another function."))],
             (f"$f$-ийн $x$-ийн оронд ${g}$ бичихэд ${h}$ гарна.", f"Writing ${g}$ in place of the $x$ in $f$ gives ${h}$."),
             ("$f$-ийн $x$-ийн оронд юу байвал $h$ гарах вэ?", "What must stand in place of the $x$ in $f$ to give $h$?"), [f"Eq(({sf}).subs(t, {g.replace('^', '**').replace('3x', '3*x').replace('2x', '2*x')}), {sh})"])


@A.kind("modelling", 3, [(20, 5000), (10, 8000), (30, 6000)])
def _(p, c):
    k = Q(100 - p, 100)
    kd = f"{float(k):g}"
    T = lambda v: (f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks")
    d = c - k * c
    return P(f"Дэлгүүрт барааны үнэ $x$ төгрөг. Хямдрал ${p}\\%$ тул $f(x) = {kd}x$, харин купон үнээс ${c}$ төгрөг хасах тул $g(x) = x - {c}$. Хоёуланг нь ашиглах боломжтой. $g(f(x))$ үнэ $f(g(x))$ үнээс хэдэн төгрөгөөр бага вэ?", f"An item costs $x$ tugriks. A sale of ${p}\\%$ gives $f(x) = {kd}x$ and a coupon worth ${c}$ tugriks gives $g(x) = x - {c}$. Both may be used. By how many tugriks is the price $g(f(x))$ lower than the price $f(g(x))$?",
             T(d), [(T(c), "order", ("Энэ нь купоны бүтэн дүн. $f(g(x))$ үнэд ч купоны хэсэг нөлөөлсөн.", "That is the whole coupon. It also has an effect in $f(g(x))$.")), (T(k * c), "arith", ("Энэ нь $f(g(x))$ үнэд купоноор хасагдах дүн. Хоёр үнийн ялгаврыг олно.", "That is what the coupon takes off in $f(g(x))$. Find the difference of the two prices.")), (T(0), "order", ("Дараалал солигдоход үнэ өөрчлөгдөнө. Хоёр томьёог задалж жишээрэй.", "The price depends on the order. Expand both formulas and compare."))],
             (f"$g(f(x)) = {kd}x - {c}$, $f(g(x)) = {kd}(x - {c}) = {kd}x - {k*c}$. Ялгавар ${c} - {k*c} = {d}$ төгрөг.", f"$g(f(x)) = {kd}x - {c}$ and $f(g(x)) = {kd}(x - {c}) = {kd}x - {k*c}$. The difference is ${c} - {k*c} = {d}$ tugriks."),
             ("Хоёр давхар функцийг тус тусад нь бичээд хасаарай.", "Write both compositions and subtract."), [f"Eq(expand({S(k)}*(x-{c}) - ({S(k)}*x-{c})), {S(d)})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тодорхойлогдох ба утгын муж", "Domain and range"),
         ("Хуваарь тэг байж болохгүй, квадрат язгуур доор сөрөг тоо байж болохгүй.", "No zero in a denominator and no negative number under a square root."),
         ("Хэд хэдэн хязгаарлалттай функцийн тодорхойлогдох мужийг ба утгын мужийг олох.", "Find the domain of a function with several restrictions, and its range."),
         ("Тодорхойлогдох муж нь боломжтой $x$, утгын муж нь гарч болох $y$.", "The domain is the possible $x$, the range is the $y$ that can come out."))


@B.kind("direct", 1, [("12 - 3x", 4, "12-3*x", 12), ("-2x - 10", -5, "-2*x-10", 10), ("6 - 4x", Q(3, 2), "6-4*x", 6)])
def _(t, b, s, c):
    return P(f"$f(x) = \\sqrt{{{t}}}$ функцийн тодорхойлогдох мужийг тэнцэтгэл бишээр бичээрэй.", f"Write the domain of $f(x) = \\sqrt{{{t}}}$ as an inequality.",
             f"$x \\le {rat(b)}$", [(f"$x \\ge {rat(b)}$", "flip", ("Сөрөг тоонд хуваахад тэнцэтгэл бишийн тэмдэг эсрэг болно.", "Dividing by a negative number turns the inequality round.")), (f"$x < {rat(b)}$", "strict", ("$\\sqrt{0} = 0$ тул язгуур доорх илэрхийлэл тэг байж болно.", "$\\sqrt{0} = 0$, so the expression under the root may be zero.")), (f"$x \\le {rat(-b)}$", "sign"), (f"$x \\le {c}$", "arith")],
             (f"${t} \\ge 0$, эндээс $x \\le {rat(b)}$.", f"${t} \\ge 0$, so $x \\le {rat(b)}$."),
             ("Язгуур доорх илэрхийлэл тэгээс багагүй байх ёстой.", "The expression under the root must be at least zero."), [f"Eq(({s}).subs(x, {S(b)}), 0)", f"({s}).subs(x, {S(b-1)}) > 0"])


@B.kind("multi-step", 2, [(-3, 5), (1, 7), (-6, 4)])
def _(lo, hi):
    c = hi - lo + 1
    f = f"\\sqrt{{{xh(lo)}}} + \\sqrt{{{hi} - x}}"
    return P(f"$f(x) = {f}$ функцийн тодорхойлогдох мужид хэдэн бүхэл тоо байгаа вэ?", f"How many integers are in the domain of $f(x) = {f}$?",
             n(c), [(n(c - 1), "strict", (f"Энэ нь ${lo}$ ба ${hi}$ хоёрын хоорондох зай. Хоёр захын тоог оролцуулан тоолно.", f"That is the distance from ${lo}$ to ${hi}$. Count both end numbers.")), (n(c - 2), "strict", ("Захын хоёр тоог хасжээ. Тэнд нэг язгуур нь тэг болох тул утга бий.", "The two end numbers were left out. There one root is zero, so the value exists.")), (n(c + 1), "arith", ("Нэгээр илүү тоолжээ.", "That is one too many."))],
             (f"${xh(lo)} \\ge 0$ ба ${hi} - x \\ge 0$ хоёр зэрэг биелнэ: ${lo} \\le x \\le {hi}$. Энд ${c}$ бүхэл тоо байна.", f"Both ${xh(lo)} \\ge 0$ and ${hi} - x \\ge 0$ must hold: ${lo} \\le x \\le {hi}$. That is ${c}$ integers."),
             ("Хоёр язгуур хоёулаа утгатай байх $x$-ийг олоорой.", "Find the $x$ for which both roots exist."), [f"Eq({hi} - ({lo}) + 1, {c})", f"({lo}) - ({lo}) >= 0"])


@B.kind("recall", 2, [(1, -2, 5), (0, -3, 4), (2, 1, 6)])
def _(p, m, q):
    f = f"\\frac{{\\sqrt{{{xh(p)}}}}}{{{qd(1, -(m+q), m*q)}}}"
    return P(f"$f(x) = {f}$ функцийн тодорхойлогдох муж нь нэг тооноос бусад бүх $x \\ge {p}$ юм. Тэр нэг тоог олоорой.", f"The domain of $f(x) = {f}$ is every $x \\ge {p}$ except one number. Find that number.",
             n(q), [(n(m), "example", (f"${m} < {p}$ тул энэ тоо язгуурын нөхцөлөөр аль хэдийн хасагдсан.", f"${m} < {p}$, so the condition of the root has already excluded it.")), (n(p), "strict", (f"$x = {p}$ үед хүртвэр $0$, хуваарь тэг биш. Энэ зөвшөөрөгдөнө.", f"At $x = {p}$ the numerator is $0$ and the denominator is not. That is allowed.")), (n(-q), "sign", ("Хаалт ямар $x$-д тэг болохыг шалгаарай.", "Check which $x$ makes the bracket zero."))],
             (f"Хуваарь $({xh(m)})({xh(q)})$ нь $x = {m}$ ба $x = {q}$ үед тэг. $x \\ge {p}$ нөхцөлийг зөвхөн ${q}$ хангана.", f"The denominator $({xh(m)})({xh(q)})$ is zero at $x = {m}$ and $x = {q}$. Only ${q}$ satisfies $x \\ge {p}$."),
             ("Хуваарийг үржигдэхүүн болгон задлаарай.", "Factor the denominator."), [f"Eq(({q})**2-({m+q})*({q})+({m*q}), 0)", f"{q} > {p}", f"{m} < {p}"])


@B.kind("direct", 2, [(-1, -2, 3), (1, 4, -5), (-4, 0, 2)])
def _(a, h, k):
    s, o = ("\\le", "\\ge") if a < 0 else ("\\ge", "\\le")
    y = f"{k} - {'' if a == -1 else -a}\\sqrt{{{xh(h)}}}" if a < 0 else rt(a, h, k)
    return P(f"$y = {y}$ функцийн утгын мужийг тэнцэтгэл бишээр бичээрэй.", f"Write the range of $y = {y}$ as an inequality.",
             f"$y {s} {k}$", [(f"$y {o} {k}$", "flip", ("Язгуур хэзээ ч сөрөг биш. Түүнийг нэмж байна уу, хасаж байна уу гэдгийг хараарай.", "A root is never negative. Look at whether it is added or subtracted.")), (f"$y {'<' if a < 0 else '>'} {k}$", "strict", (f"$x = {h}$ үед $y = {k}$ болно.", f"At $x = {h}$ we get $y = {k}$.")), (f"$y \\ge {h}$", "in-out", ("Энэ тоо тодорхойлогдох мужийнх. Утгын муж нь $y$-ийн утгууд.", "That number belongs to the domain. The range is about $y$."))],
             (f"$\\sqrt{{{xh(h)}}} \\ge 0$ бөгөөд ямар ч эерэг утга авна. Иймд $y {s} {k}$.", f"$\\sqrt{{{xh(h)}}} \\ge 0$ and it can be as large as we like. So $y {s} {k}$."),
             ("Язгуурын хамгийн бага утга хэд вэ?", "What is the least value of the root?"), [f"Eq({k}+({a})*sqrt({h}-({h})), {k})", f"{k}+({a})*sqrt(4) {'<' if a < 0 else '>'} {k}"])


@B.kind("reverse", 3, [(-6, 2), (4, -1), (-8, -3)])
def _(b, m):
    d = b * b // 4
    return P(f"$f(x) = {qd(1, b, 0)} + k$ функцийн утгын муж нь $y \\ge {m}$. $k$-г олоорой.", f"The range of $f(x) = {qd(1, b, 0)} + k$ is $y \\ge {m}$. Find $k$.",
             n(m + d), [(n(m), "arith", ("$k$ нь $x = 0$ үеийн утга, хамгийн бага утга биш.", "$k$ is the value at $x = 0$, not the least value.")), (n(m - d), "sign", ("Оройн $y$-д $k$-гаас тоо хасагддаг тул буцаахдаа нэмнэ.", "The $y$ of the vertex is $k$ minus a number, so going back you add.")), (n(m + b * b), "arith", ("Оройн $x$-ийг олохдоо $2$-т хуваана.", "The $x$ of the vertex needs a division by $2$."))],
             (f"$x = {-b//2}$ үед хамгийн бага: ${d} {sg(b*(-b//2))} + k = k - {d}$. $k - {d} = {m}$, $k = {m+d}$.", f"The least value is at $x = {-b//2}$: ${d} {sg(b*(-b//2))} + k = k - {d}$. So $k - {d} = {m}$ and $k = {m+d}$."),
             ("Параболын оройн $y$-ийг $k$-гаар илэрхийлээрэй.", "Write the $y$ of the vertex in terms of $k$."), [f"Eq(({-b//2})**2+({b})*({-b//2})+({m+d}), {m})"])


def sheet(w, h):
    s, c = 6 / h, 0.75
    H, L = w * s, 6.0
    P_ = {"A": (0, 0), "B": (L, 0), "C": (L, H), "D": (0, H)}
    o = []
    for i, (cx, cy, sx, sy) in enumerate([(0, 0, 1, 1), (L, 0, -1, 1), (L, H, -1, -1), (0, H, 1, -1)]):
        P_.update({f"p{i}": (cx, cy), f"q{i}": (cx + sx * c, cy), f"r{i}": (cx + sx * c, cy + sy * c), f"s{i}": (cx, cy + sy * c)})
        o += [{"kind": "polygon", "points": [f"p{i}", f"q{i}", f"r{i}", f"s{i}"]}]
    P_.update(u=(0, -0.55), v=(L, -0.55), g=(-0.55, 0), t=(-0.55, H))
    return geo_fig(P_, [*o, seg("A", "B", str(h)), seg("B", "C", str(w)), seg("C", "D"), seg("D", "A"), seg("s0", "r0"), seg("q0", "r0"), seg("s3", "r3"), seg("q3", "r3", "x"), seg("q1", "r1"), seg("s1", "r1"), seg("q2", "r2"), seg("s2", "r2")])


@B.kind("modelling", 3, [(20, 30), (16, 24), (18, 40)])
def _(w, h):
    return P(f"${w}$ см, ${h}$ см талтай цаасны булан бүрээс $x$ см талтай квадрат хайчилж аваад ирмэгийг нь дээш нугалж хайрцаг хийнэ. Эзэлхүүн нь $V(x) = x({w} - 2x)({h} - 2x)$. Энэ бодлогод тохирох $x$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"A square of side $x$ cm is cut from each corner of a sheet ${w}$ cm by ${h}$ cm, and the edges are folded up to make a box. Its volume is $V(x) = x({w} - 2x)({h} - 2x)$. Write all the values of $x$ that make sense here as a double inequality.",
             f"$0 < x < {w//2}$", [(f"$0 < x < {h//2}$", "example", ("Урт талыг авчээ. Ийм $x$-д богино талаас юу ч үлдэхгүй байж болно.", "The longer side was used. For some of these $x$ nothing is left of the shorter side.")), (f"$0 < x < {w}$", "arith", ("Нэг талаас хоёр булан хайчилдаг. $2x$-ийг харгалзаагүй байна.", "Two corners are cut from each side, so $2x$ has to fit.")), ("$x > 0$", "example", ("$x$ хэт том байвал хоёр квадрат цаасанд багтахгүй.", "If $x$ is too large, the two squares do not fit on the sheet."))],
             (f"Бүх хэмжээс эерэг: $x > 0$, ${w} - 2x > 0$, ${h} - 2x > 0$. Гурван нөхцөл зэрэг биелэхэд $0 < x < {w//2}$.", f"Every length is positive: $x > 0$, ${w} - 2x > 0$, ${h} - 2x > 0$. All three hold together when $0 < x < {w//2}$."),
             ("Хайрцгийн гурван хэмжээс бүгд эерэг байх ёстой.", "All three sides of the box must be positive."), [f"Eq({w} - 2*{w//2}, 0)", f"{h} - 2*{w//2} > 0", f"{w} - 2*({w//2}-1) > 0"], fig=sheet(w, h))


@B.kind("direct", 4, [(1, 5, 0), (-1, 3, 4), (1, 6, -2)])
def _(s, r, k):
    lo, hi = sorted((k, k + s * r))
    f = f"\\sqrt{{{r*r} - x^2}}"
    y = f"{k} - {f}" if s < 0 else f + tail(k)
    I = lambda a, b, v="y": f"${a} \\le {v} \\le {b}$"
    return P(f"$y = {y}$ функцийн утгын мужийг давхар тэнцэтгэл бишээр бичээрэй.", f"Write the range of $y = {y}$ as a double inequality.",
             I(lo, hi), [(I(k - r, k + r), "sign", ("Квадрат язгуур сөрөг утга авдаггүй.", "A square root never gives a negative value.")), (I(-r, r, "x"), "in-out", ("Энэ нь тодорхойлогдох муж.", "That is the domain.")), (I(*sorted((k, k + s * r * r))), "arith", ("Квадрат язгуур авахаа мартжээ.", "The square root was not taken."))],
             (f"$x = 0$ үед ${f} = {r}$ нь хамгийн их, $x = \\pm {r}$ үед $0$ нь хамгийн бага. Иймд ${lo} \\le y \\le {hi}$.", f"${f} = {r}$ at $x = 0$ is the greatest value, and $0$ at $x = \\pm {r}$ is the least. So ${lo} \\le y \\le {hi}$."),
             ("Язгуур доорх илэрхийлэл хамгийн ихдээ хэд, хамгийн багадаа хэд вэ?", "What are the greatest and the least values under the root?"), [f"Eq(Min({k}+({s})*sqrt({r*r}-0**2), {k}+({s})*sqrt({r*r}-{r}**2)), {lo})", f"Eq(Max({k}+({s})*sqrt({r*r}-0**2), {k}+({s})*sqrt({r*r}-{r}**2)), {hi})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Графикийг шилжүүлэх", "Shifting graphs"),
         ("Хаалтын гадна нэмсэн тоо босоогоор, доторх тоо хэвтээгээр шилжүүлнэ.", "A number added outside moves the graph up or down, inside it moves it sideways."),
         ("$y = f(x-h) + k$ шилжилтийг цэг, график, томьёо, өгүүлбэрт хэрэглэх.", "Use the shift $y = f(x-h) + k$ on points, graphs, formulas and stories."),
         ("$f(x-h)$ нь $h$ нэгж баруун тийш, $f(x) + k$ нь $k$ нэгж дээш.", "$f(x-h)$ moves $h$ right and $f(x) + k$ moves $k$ up."))


@C.kind("stripped-drill", 1, [(3, 4, -5, -2), (-1, 6, 4, 3), (0, -2, -3, 5)])
def _(x, y, h, k):
    p = lambda a, b: f"${pt(a, b)}$"
    return P(f"${pt(x, y)}$ цэг $y = f(x)$ график дээр оршино. $y = {af(1, h, k)}$ график дээр энэ цэг ямар цэгт шилжих вэ?", f"The point ${pt(x, y)}$ is on the graph of $y = f(x)$. Where does it go on the graph of $y = {af(1, h, k)}$?",
             p(x + h, y + k), [(p(x - h, y + k), "inside-sign"), (p(x + h, y - k), "outside-sign"), (p(x + k, y + h), "in-out")],
             (f"{side(h)[0]}, {up(k)[0]}: ${pt(x+h, y+k)}$.", f"{side(h)[1]}, {up(k)[1]}: ${pt(x+h, y+k)}$."),
             (f"$x$-ийн ямар утганд хаалт доторх илэрхийлэл ${x}$ болох вэ?", f"For which $x$ is the bracket equal to ${x}$?"), [f"Eq({x+h} - ({h}), {x})", f"Eq({y} + ({k}), {y+k})"])


@C.kind("figure", 2, [(-3, -2), (2, -1), (-4, 1)])
def _(h, k):
    f = lambda a, b: f"$y = {rt(1, a, b)}$"
    return P("Зурагт $y = \\sqrt{x}$ графикийг шилжүүлж гаргасан муруйг өгчээ. Тэгшитгэлийг нь бичээрэй.", "The curve is the graph of $y = \\sqrt{x}$ after a shift. Write its equation.",
             f(h, k), [(f(-h, k), "inside-sign"), (f(h, -k), "outside-sign"), (f(k, h), "in-out")],
             (f"$y = \\sqrt{{x}}$ муруйн эхлэл ${pt(0, 0)}$ нь ${pt(h, k)}$ цэгт очсон: $y = {rt(1, h, k)}$. Шалгалт: $x = {h+4}$ үед $y = {k+2}$.", f"The starting point ${pt(0, 0)}$ of $y = \\sqrt{{x}}$ has moved to ${pt(h, k)}$: $y = {rt(1, h, k)}$. Check: at $x = {h+4}$, $y = {k+2}$."),
             ("Муруйн эхлэлийн цэг хаана байна вэ?", "Where does the curve start?"), [f"Eq(sqrt({h+4}-({h}))+({k}), {k+2})", f"Eq(sqrt({h}-({h}))+({k}), {k})"],
             fig=plane(paths=curve(lambda t: (max(t - h, 0)) ** .5 + k if t >= h - 1e-9 else None, (h, 6), (-6, 6)), points=[(h, k), (h + 4, k + 2)]))


@C.kind("figure", 2, [([(-4, 1), (-2, 3), (-1, 0)], 4, -3), ([(1, -3), (2, 0), (5, -2)], -5, 2), ([(-5, -3), (-3, -1), (-2, -4)], 3, 4)])
def _(p, h, k):
    q = moved(p, 1, h, k)
    g = lambda a, b: f"$g(x) = {af(1, a, b)}$"
    return P("$g$ функцийн график нь $f$ функцийн графикийг шилжүүлэхэд гарсан. $g(x)$-ийг $f$-ээр илэрхийлж бичээрэй.", "The graph of $g$ is a shift of the graph of $f$. Write $g(x)$ in terms of $f$.",
             g(h, k), [(g(-h, k), "inside-sign"), (g(h, -k), "outside-sign"), (g(k, h), "in-out")],
             (f"$f$-ийн ${pt(*p[1])}$ орой $g$-ийн ${pt(*q[1])}$ оройд очсон: {side(h)[0]}, {up(k)[0]}.", f"The corner ${pt(*p[1])}$ of $f$ goes to ${pt(*q[1])}$ on $g$: {side(h)[1]}, {up(k)[1]}."),
             ("Хоёр графикийн харгалзах нэг хос оройг жишээрэй.", "Compare one pair of matching corners."), [f"Eq({q[1][0]} - ({p[1][0]}), {h})", f"Eq({q[1][1]} - ({p[1][1]}), {k})"], fig=gr(p, q, points=[(*p[1], "f"), (*q[1], "g")]))


@C.kind("find-the-mistake", 3, [(-2, -3, ("Тэмүүлэн", "Temuulen")), (4, 1, ("Номин", "Nomin")), (-5, 2, ("Ананд", "Anand"))])
def _(b, h, nm):
    q = lambda B_, C_: f"$y = {qd(1, B_, C_)}$"
    s = lambda t: f"({xh(t)})^2 {'-' if b < 0 else '+'} {abs(b)}({xh(t)})"
    r = (b - 2 * h, h * h - b * h)
    return P(f"{nm[0]} $y = {qd(1, b, 0)}$ графикийг {side(h)[0]} шилжүүлээд $y = ({xh(h)})^2 {'-' if b < 0 else '+'} {abs(b)}x$ гэж бичжээ. Алдааг засаж, тэгшитгэлийг стандарт хэлбэрээр бичээрэй.", f"{nm[1]} moved the graph of $y = {qd(1, b, 0)}$ by {side(h)[1]} and wrote $y = ({xh(h)})^2 {'-' if b < 0 else '+'} {abs(b)}x$. Correct the mistake and write the equation in standard form.",
             q(*r), [(q(b - 2 * h, h * h), "one-x"), (q(b + 2 * h, h * h + b * h), "inside-sign"), (q(b, h), "in-out", ("Энэ нь босоо шилжилт.", "That is a vertical shift."))],
             (f"$x$ бүрийн оронд ${xh(h)}$ бичнэ: $y = {s(h)} = {qd(1, *r)}$.", f"Every $x$ becomes ${xh(h)}$: $y = {s(h)} = {qd(1, *r)}$."),
             ("Томьёонд $x$ хэдэн газар байна вэ?", "In how many places does $x$ stand?"), [f"Eq(expand((x-({h}))**2+({b})*(x-({h}))), x**2+({r[0]})*x+({r[1]}))"])


@C.kind("modelling", 2, [(3, 2), (2, -4), (-1, 5)])
def _(h, k):
    U = lambda a, b: f"$U(t) = {af(1, a, b, 'T').replace('x', 't')}$"
    return P(f"Өнөөдөр $t$ цагт агаарын температур $T(t)$ градус байв. Маргааш температур яг ийм хэлбэрээр өөрчлөгдөх боловч бүх өөрчлөлт ${abs(h)}$ цагаар {'хожуу' if h > 0 else 'эрт'} болж, үргэлж ${abs(k)}$ градусаар {'дулаан' if k > 0 else 'хүйтэн'} байна. Маргаашийн температур $U(t)$-г $T$-ээр илэрхийлээрэй.", f"Today at $t$ o'clock the air temperature was $T(t)$ degrees. Tomorrow it will change in exactly the same way, but everything will happen ${abs(h)}$ {'hour' if abs(h) == 1 else 'hours'} {'later' if h > 0 else 'earlier'} and it will always be ${abs(k)}$ degrees {'warmer' if k > 0 else 'colder'}. Write tomorrow's temperature $U(t)$ in terms of $T$.",
             U(h, k), [(U(-h, k), "inside-sign", (f"Чиглэлийг шалгаарай. Өнөөдрийн $12$ цагийн байдал маргааш ${12+h}$ цагт давтагдана.", f"Check the direction. What happens today at $12$ happens tomorrow at ${12+h}$.")), (U(h, -k), "outside-sign", ("Дулаан, хүйтнийг сольжээ. Градусын тэмдгийг шалгаарай.", "Warmer and colder are swapped. Check the sign of the degrees.")), (U(k, h), "in-out", ("Цаг ба градусыг сольжээ. Цаг хаалтын дотор орно.", "The hours and the degrees are swapped. The hours go inside the bracket."))],
             (f"Маргааш $t$ цагийн байдал өнөөдрийн ${xh(h).replace('x', 't')}$ цагийнхтай ижил, {'үүн дээр' if k > 0 else 'үүнээс'} ${abs(k)}$ градус {'нэмнэ' if k > 0 else 'хасна'}.", f"Tomorrow at $t$ it is like today at ${xh(h).replace('x', 't')}$, {'plus' if k > 0 else 'minus'} ${abs(k)}$ degrees."),
             ("Маргааш $12$ цагт өнөөдрийн хэдэн цагийн байдал давтагдах вэ?", "What time today is repeated tomorrow at $12$?"), [f"Eq({12+h} - ({h}), 12)"])


@C.kind("compare", 3, [(2, 1, 3), (4, -3, 2), (-3, 5, 4)])
def _(m, b, h):
    d = m * h
    w = ("доош", "down") if m > 0 else ("дээш", "up")
    return P(f"$y = {lin(m, b)}$ шулууныг ${h}$ нэгж баруун тийш шилжүүлэв. Яг ийм шулууныг хэвтээгээр биш, зөвхөн {w[0]} шилжүүлж гаргахын тулд хэдэн нэгж шилжүүлэх вэ?", f"The line $y = {lin(m, b)}$ is moved ${h}$ units to the right. How many units {w[1]}, with no move sideways, would give exactly the same line?",
             n(abs(d)), [(n(h), "in-out", ("Хэвтээ ба босоо зай ерөнхийдөө тэнцүү биш, налалтаас хамаарна.", "The sideways and the vertical distance are not equal in general. It depends on the slope.")), (n(abs(m)), "arith", ("Энэ нь нэг нэгж шилжүүлэхэд харгалзах тоо.", "That matches a shift of one unit only.")), (n(abs(b - d)), "arith", ("Энэ тоо шинэ шулууны сул гишүүнээс гарчээ. Хоёр сул гишүүний ялгаврыг авна.", "That comes from the new constant term. Take the difference of the two constants.")), (n(abs(m) + h), "arith")],
             (f"$y = {m}(x - {h}) {sg(b)} = {lin(m, b-d)}$. Сул гишүүн {W(abs(d), 'ins')} {'багассан' if d > 0 else 'ихэссэн'} тул {w[0]} ${abs(d)}$ нэгж.", f"$y = {m}(x - {h}) {sg(b)} = {lin(m, b-d)}$. The constant term {'fell' if d > 0 else 'rose'} by ${abs(d)}$, so it is ${abs(d)}$ units {w[1]}."),
             ("Шилжүүлсэн шулууны тэгшитгэлийг задалж хялбарчлаарай.", "Write the equation of the moved line and simplify."), [f"Eq(expand({m}*(x-{h})+({b}) - ({m}*x+({b}))), {-d})"])


@C.kind("reverse", 3, [(1, 7, 2), (3, 4, 1), (-2, 5, -1)])
def _(x, y, k):
    d = y - k
    p, q = x - d, x + d
    A2 = lambda a, b: f"$h = {min(a, b)},\\ h = {max(a, b)}$"
    return P(f"$y = |x - h| {sg(k)}$ функцийн график ${pt(x, y)}$ цэгийг дайрна. $h$-ийн бүх утгыг олоорой.", f"The graph of $y = |x - h| {sg(k)}$ passes through ${pt(x, y)}$. Find every value of $h$.",
             A2(p, q), [(f"$h = {q}$", "one-of-two"), (f"$h = {p}$", "one-of-two"), (A2(-p, -q), "inside-sign", ("Тэмдгийг эсрэгээр авчээ. Утгаа $x - h$-д орлуулж шалгаарай.", "The signs are the wrong way round. Test your values in $x - h$.")), (A2(-d, d), "arith", ("Эдгээр нь $x - h$-ийн утгууд. $h$-ийг олох үлдсэн.", "Those are the values of $x - h$. It is still left to find $h$."))],
             (f"$|{x} - h| = {d}$. ${x} - h = {d}$ бол $h = {p}$, ${x} - h = {-d}$ бол $h = {q}$.", f"$|{x} - h| = {d}$. If ${x} - h = {d}$ then $h = {p}$, and if ${x} - h = {-d}$ then $h = {q}$."),
             ("Модулийн доторх илэрхийлэл эерэг ч, сөрөг ч байж болно.", "What is inside the absolute value can be positive or negative."), [f"Eq(Abs({x}-({p}))+({k}), {y})", f"Eq(Abs({x}-({q}))+({k}), {y})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Сунгалт ба тэгш хэм", "Stretches and reflections"),
         ("Гадна талын үржүүлэгч $y$-д, хаалтан доторх хасах тэмдэг $x$-д үйлчилнэ.", "A factor outside acts on $y$, a minus sign inside the bracket acts on $x$."),
         ("$a \\cdot f(x)$, $-f(x)$, $f(-x)$ хувиргалт ба тэгш, сондгой функц.", "The changes $a \\cdot f(x)$, $-f(x)$, $f(-x)$, and even and odd functions."),
         ("Тэгш функц: $f(-x) = f(x)$. Сондгой функц: $f(-x) = -f(x)$.", "Even: $f(-x) = f(x)$. Odd: $f(-x) = -f(x)$."))


@D.kind("direct", 1, [(6, -4, Q(-1, 2)), (-2, 5, 3), (4, 3, -2)])
def _(x, y, a):
    a = Q(a)
    p = lambda u, v: f"${pt(u, v)}$"
    return P(f"${pt(x, y)}$ цэг $y = f(x)$ график дээр оршино. $y = {af(a, 0, 0)}$ график дээр энэ цэг ямар цэгт шилжих вэ?", f"The point ${pt(x, y)}$ is on the graph of $y = f(x)$. Where does it go on the graph of $y = {af(a, 0, 0)}$?",
             p(x, a * y), [(p(a * x, a * y), "scaled-x"), (p(a * x, y), "scaled-x", ("$x$-ийг үржүүлжээ. Үржүүлэгч $f(x)$-ийн гадна байгаа тул $y$-ийг үржүүлнэ.", "$x$ was multiplied. The factor is outside $f(x)$, so it multiplies $y$.")), (p(x, -a * y), "a-sign", ("$y$-ийн тэмдгийг алджээ.", "The sign of $y$ was lost."))],
             (f"$x$ хэвээр, $y$ нь ${rat(a)} \\cdot {par(y)} = {rat(a*y)}$.", f"$x$ stays, and $y$ becomes ${rat(a)} \\cdot {par(y)} = {rat(a*y)}$."),
             ("Оролт өөрчлөгдөх үү, гаралт өөрчлөгдөх үү?", "Does the input change or the output?"), [f"Eq({S(a)}*({y}), {S(a*y)})"])


@D.kind("figure", 2, [([(-5, 1), (-2, 3), (1, -2), (4, 2)], -2), ([(-4, -4), (-1, 4), (2, 0), (5, 2)], Q(-1, 2)), ([(-5, 0), (-3, 4), (0, -1), (3, 2), (5, 1)], -3)])
def _(p, a):
    a = Q(a)
    m, M = min(y for _x, y in p), max(y for _x, y in p)
    return P(f"Зурагт $y = f(x)$ функцийн графикийг өгчээ. $g(x) = {af(a, 0, 0)}$ функцийн хамгийн их утгыг олоорой.", f"The graph shows $y = f(x)$. Find the greatest value of $g(x) = {af(a, 0, 0)}$.",
             n(a * m), [(n(a * M), "a-sign", ("Энэ нь $g$-ийн хамгийн бага утга. Сөрөг тоогоор үржүүлэхэд хамгийн их ба бага нь солигдоно.", "That is the least value of $g$. A negative factor swaps the greatest and the least.")), (n(M), "forgot-a", ("Энэ нь $f$-ийн хамгийн их утга.", "That is the greatest value of $f$.")), (n(m), "forgot-a", ("Энэ нь $f$-ийн хамгийн бага утга. Үржүүлэгчээр үржүүлэх үлдсэн.", "That is the least value of $f$. It still has to be multiplied."))],
             (f"Үржүүлэгч сөрөг тул $g$ хамгийн их утгаа $f$ хамгийн бага үед авна: ${rat(a)} \\cdot ({m}) = {rat(a*m)}$.", f"The factor is negative, so $g$ is greatest where $f$ is least: ${rat(a)} \\cdot ({m}) = {rat(a*m)}$."),
             ("$f$-ийн хамгийн доод цэг $g$ дээр хаана очих вэ?", "Where does the lowest point of $f$ go on $g$?"), [f"Eq(Max({', '.join(S(a*y) for _x, y in p)}), {S(a*m)})"], fig=gr(p))


@D.kind("figure", 2, [([(1, 1), (2, 4), (5, 2)], 0, 1, "f(x + 4)"), ([(-5, 1), (-3, 4), (-1, 2)], 1, 1, "f(x) - 8"), ([(1, 3), (3, 1), (4, 4)], 2, 1, "f(x + 6) - 2")])
def _(p, i, v, sh):
    T = ["f(-x)", "-f(x)", "-f(-x)"]
    q = [((x if i == 1 else -x), (y if i == 0 else -y)) for x, y in p]
    tx = [("$y$ тэнхлэгийн хувьд тэгш хэмээр хувирсан", "a reflection in the $y$-axis"), ("$x$ тэнхлэгийн хувьд тэгш хэмээр хувирсан", "a reflection in the $x$-axis"), ("$x$ ба $y$ тэнхлэг хоёулангийнх нь хувьд дараалан хувирсан", "a reflection in the $x$-axis followed by one in the $y$-axis")][i]
    g = lambda t: f"$g(x) = {t}$"
    fb = {("f(-x)"): ("Энэ нь зөвхөн $y$ тэнхлэгийн хувьд хувиргана.", "That reflects in the $y$-axis only."), "-f(x)": ("Энэ нь зөвхөн $x$ тэнхлэгийн хувьд хувиргана.", "That reflects in the $x$-axis only."), "-f(-x)": ("Энэ нь хоёр тэнхлэгийн хувьд хоёуланд нь хувиргана.", "That reflects in both axes.")}
    return P("$g$ функцийн графикийг $f$ функцийн графикаас зөвхөн тэгш хэмийн хувиргалтаар гаргажээ. $g(x)$-ийг $f$-ээр илэрхийлж бичээрэй.", "The graph of $g$ comes from the graph of $f$ by reflections only. Write $g(x)$ in terms of $f$.",
             g(T[i]), [*((g(t), "mirror", fb[t]) for t in T if t != T[i]), (g(sh), "in-out", ("Нэг орой таарч байгаа ч график толин тусгал болсон тул энэ нь шилжилт биш.", "One corner fits, but the graph is turned over, so this is not a shift."))],
             (f"${pt(*p[1])}$ цэг ${pt(*q[1])}$ цэгт очсон. $f$-ийн график {tx[0]}: $g(x) = {T[i]}$.", f"The point ${pt(*p[1])}$ goes to ${pt(*q[1])}$. This is {tx[1]}: $g(x) = {T[i]}$."),
             ("Нэг оройн $x$ ба $y$-ийн тэмдэг хэрхэн өөрчлөгдсөнийг хараарай.", "See how the signs of $x$ and $y$ change at one corner."), [f"Eq(Abs({p[1][0]}), Abs({q[1][0]}))", f"Eq({'-' if i != 1 else ''}({p[1][0]}), {q[1][0]})", f"Eq({'-' if i != 0 else ''}({p[1][1]}), {q[1][1]})"], fig=gr(p, q, points=[(*p[1], "f"), (*q[1], "g")]))


REFL = [("\\sqrt{x + 4}", "y", "\\sqrt{-x + 4}", [("-\\sqrt{x + 4}", "mirror"), ("\\sqrt{x - 4}", "sign", ("$x$-ийн тэмдэг солигдоно, $4$-ийнх биш.", "The sign of $x$ changes, not that of $4$.")), ("\\sqrt{-x - 4}", "sign", ("Зөвхөн $x$-ийн тэмдэг солигдоно. $4$ хэвээр үлдэнэ.", "Only $x$ changes sign. The $4$ stays."))], "sqrt(x+4)", "sqrt(-x+4)"),
        ("x^2 - 5x", "y", "x^2 + 5x", [("-x^2 + 5x", "mirror"), ("-x^2 - 5x", "mirror", ("Энэ нь хоёр тэнхлэгийн хувьд хоёуланд нь хувиргасан.", "That reflects in both axes.")), ("x^2 - 5x", "unchanged", ("$x^2$ хэвээр үлдэх ч $-5x$ гишүүний тэмдэг солигдоно.", "$x^2$ stays, but the term $-5x$ changes sign."))], "x**2-5*x", "x**2+5*x"),
        ("\\sqrt{x - 3} + 1", "x", "-\\sqrt{x - 3} - 1", [("-\\sqrt{x - 3} + 1", "one-x", ("Бүх гаралтын тэмдэг солигдоно. $1$-ийн тэмдэг солигдоогүй байна.", "The whole output changes sign. The $1$ kept its sign.")), ("\\sqrt{-x - 3} + 1", "mirror"), ("\\sqrt{x - 3} - 1", "a-sign", ("Зөвхөн сул гишүүний тэмдгийг сольжээ.", "Only the constant changed sign."))], "sqrt(x-3)+1", "-sqrt(x-3)-1")]


@D.kind("direct", 3, [0, 1, 2])
def _(i):
    f, ax, r, w, s, t = REFL[i]
    y = lambda q: f"$y = {q}$"
    return P(f"$y = {f}$ графикийг ${ax}$ тэнхлэгийн хувьд тэгш хэмээр хувиргав. Шинэ графикийн тэгшитгэлийг бичээрэй.", f"The graph of $y = {f}$ is reflected in the ${ax}$-axis. Write the equation of the new graph.",
             y(r), [(y(q[0]), *q[1:]) for q in w],
             ((f"$x$-ийн оронд $-x$ бичнэ: $y = {r}$.", f"Write $-x$ in place of $x$: $y = {r}$.") if ax == "y" else (f"Бүх гаралтыг $-1$-ээр үржүүлнэ: $y = -({f}) = {r}$.", f"Multiply the whole output by $-1$: $y = -({f}) = {r}$.")),
             ((f"$y$ тэнхлэгийн хувьд хувиргахад цэгийн $x$-ийн тэмдэг солигдоно.", "A reflection in the $y$-axis changes the sign of $x$.") if ax == "y" else ("$x$ тэнхлэгийн хувьд хувиргахад цэгийн $y$-ийн тэмдэг солигдоно.", "A reflection in the $x$-axis changes the sign of $y$.")),
             [f"Eq(expand(({s}).subs(x, -x)), {t})" if ax == "y" else f"Eq(expand(-({s})), {t})"])


@D.kind("reverse", 3, [("x^3 + (a - 2)x^2 - 5x + (b + 1)", 1, 2, -1, "x**3+(a-2)*x**2-5*x+(b+1)"), ("x^4 + (a + 3)x^3 + 2x^2 + (b - 4)x", 0, -3, 4, "x**4+(a+3)*x**3+2*x**2+(b-4)*x"), ("2x^5 + (a - 6)x^4 + x + (b + 3)", 1, 6, -3, "2*x**5+(a-6)*x**4+x+(b+3)")])
def _(f, odd, a, b, s):
    A2 = lambda p, q: f"$a = {p},\\ b = {q}$"
    return P(f"$f(x) = {f}$ нь {'сондгой' if odd else 'тэгш'} функц. $a$ ба $b$-г олоорой.", f"$f(x) = {f}$ is an {'odd' if odd else 'even'} function. Find $a$ and $b$.",
             A2(a, b), [(A2(-a, -b), "sign", ("Коэффициентыг тэгтэй тэнцүүлэхэд тэмдгийг алджээ.", "A sign was lost when the coefficients were set equal to zero.")), (A2(b, a), "order", ("$a$ ба $b$-г сольжээ.", "$a$ and $b$ are swapped.")), (A2(0, 0), "arith", ("$a$ ба $b$ биш, хаалтан доторх коэффициент бүхлээрээ тэг байх ёстой.", "It is the whole coefficient in the bracket that must be zero, not $a$ and $b$."))],
             ((f"Сондгой функцэд $x$-ийн тэгш зэрэгтэй гишүүн ба сул гишүүн байхгүй. Хоёр хаалт хоёулаа тэг: $a = {a}$, $b = {b}$.", f"An odd function has no even powers of $x$ and no constant term. Both brackets are zero: $a = {a}$, $b = {b}$.") if odd else (f"Тэгш функцэд $x$-ийн сондгой зэрэгтэй гишүүн байхгүй. Хоёр хаалт хоёулаа тэг: $a = {a}$, $b = {b}$.", f"An even function has no odd powers of $x$. Both brackets are zero: $a = {a}$, $b = {b}$.")),
             ("$f(-x)$-ийг бичээд $f(x)$-тэй жишээрэй.", "Write $f(-x)$ and compare it with $f(x)$."), [f"Eq(expand(({s}).subs([(a, {a}), (b, {b})]) {'+' if odd else '-'} ({s}).subs([(a, {a}), (b, {b}), (x, -x)])), 0)"])


@D.kind("figure", 3, [([(-3, 0), (-1, 3), (1, 0)], -2, 4), ([(-4, 0), (-1, 4), (2, 0)], Q(1, 2), 3), ([(0, 0), (1, 2), (5, 0)], 3, -5)])
def _(p, a, h):
    a = Q(a)
    s = Q((p[2][0] - p[0][0]) * p[1][1], 2)
    r = abs(a) * s
    return P(f"Зурагт $y = f(x)$ функцийн графикийг өгчээ. $f$-ийн график ба $x$ тэнхлэгийн хоорондох гурвалжны талбай ${s}$. $y = {af(a, h, 0)}$ функцийн график ба $x$ тэнхлэгийн хоорондох гурвалжны талбайг олоорой.", f"The graph shows $y = f(x)$. The triangle between the graph of $f$ and the $x$-axis has area ${s}$. Find the area of the triangle between the graph of $y = {af(a, h, 0)}$ and the $x$-axis.",
             n(r), [(n(s), "forgot-a", ("Шилжилт талбайг өөрчлөхгүй, харин өндөр өөрчлөгдсөн.", "The shift does not change the area, but the height has changed.")), (n(s * a * a), "scaled-x", ("Зөвхөн өндөр өөрчлөгдөнө. Суурь хэвээр үлдэнэ.", "Only the height changes. The base stays the same.")), (n(-r), "sign", ("Талбай сөрөг байж болохгүй.", "An area cannot be negative.")) if a < 0 else (n(s / a), "arith", ("Үржүүлэхийн оронд хуваажээ.", "Divided instead of multiplied.")), (n(s + abs(a)), "arith")],
             (f"Суурь хэвээр ${p[2][0]-p[0][0]}$, өндөр нь ${rat(abs(a)*p[1][1])}$ болно. Талбай ${rat(abs(a))} \\cdot {s} = {rat(r)}$.", f"The base is still ${p[2][0]-p[0][0]}$ and the height becomes ${rat(abs(a)*p[1][1])}$. The area is ${rat(abs(a))} \\cdot {s} = {rat(r)}$."),
             ("Суурь, өндөр хоёрын аль нь өөрчлөгдөх вэ?", "Which changes, the base or the height?"), [f"Eq(Rational({p[2][0]-p[0][0]}*{p[1][1]}, 2), {s})", f"Eq(Rational({p[2][0]-p[0][0]}, 2)*{S(abs(a)*p[1][1])}, {S(r)})"], fig=gr(p))


@D.kind("figure", 3, [(1, [(0, 0), (1, 3), (3, 1), (5, 2)], 3, 1), (0, [(0, -2), (2, 2), (4, 1), (5, -1)], 4, 2), (1, [(0, 0), (2, -4), (5, 2)], 5, 2)])
def _(odd, p, a, b):
    fa, fb = ip(p, a), ip(p, b)
    r = (-fa if odd else fa) + fb
    alt = (fa if odd else -fa) + fb
    return P(f"$f$ нь {'сондгой' if odd else 'тэгш'} функц. Зурагт графикийн зөвхөн $x \\ge 0$ хэсгийг өгчээ. $f({-a}) + f({b})$ нийлбэрийг олоорой.", f"$f$ is an {'odd' if odd else 'even'} function. Only the part of its graph with $x \\ge 0$ is shown. Find the sum $f({-a}) + f({b})$.",
             n(r), [(n(alt), "mirror", ("Тэгш ба сондгой функцийг андуурчээ. Тэгш функц $y$ тэнхлэгийн хувьд, сондгой функц координатын эхийн хувьд тэгш хэмтэй.", "Even and odd are mixed up. An even graph is symmetric about the $y$-axis, an odd one about the origin.")), (n(-r), "sign"), (n(-fa if odd else fa), "halfway", (f"Энэ нь зөвхөн $f({-a})$.", f"That is only $f({-a})$.")), (n(fb), "halfway", (f"Энэ нь зөвхөн $f({b})$.", f"That is only $f({b})$."))],
             (f"$f({-a}) = {'-' if odd else ''}f({a}) = {-fa if odd else fa}$, $f({b}) = {fb}$. Нийлбэр ${r}$.", f"$f({-a}) = {'-' if odd else ''}f({a}) = {-fa if odd else fa}$ and $f({b}) = {fb}$. The sum is ${r}$."),
             (f"{end(f'f({a})', a, 'acc')} графикаас уншаад {end(f'f({-a})', a, 'dat')} шилжээрэй.", f"Read $f({a})$ from the graph and pass to $f({-a})$."), [f"Eq({'-' if odd else ''}({S(fa)}) + ({S(fb)}), {S(r)})"], fig=gr(p))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Дараалсан хувиргалт", "Combining transformations"),
         ("$y = a \\cdot f(x-h) + k$: эхлээд дотор, дараа нь үржүүлэгч, хамгийн сүүлд $k$.", "$y = a \\cdot f(x-h) + k$: first the inside, then the factor, and $k$ last."),
         ("Бүтэн хувиргалтыг цэг, график, хүснэгтээр хоёр тийш нь мөрдөх.", "Follow a full transformation both ways with points, graphs and tables."),
         ("$(x,\\ y)$ цэг $(x + h,\\ ay + k)$ болно. Буцаахдаа эсрэг дарааллаар.", "The point $(x,\\ y)$ becomes $(x + h,\\ ay + k)$. To go back, reverse the order."))


@E.kind("stripped-drill", 2, [(2, 3), (3, -4), (-1, 5)])
def _(a, k):
    g = lambda p, q: f"$y = {af(p, 0, q)}$"
    op = ("$x$ тэнхлэгийн хувьд тэгш хэмээр хувиргав", "reflected in the $x$-axis") if a == -1 else (f"босоо чиглэлд ${a}$ дахин сунгав", f"stretched vertically ${a}$ times")
    return P(f"$y = f(x)$ графикийг эхлээд {up(k)[0]} шилжүүлж, дараа нь {op[0]}. Гарсан графикийн тэгшитгэлийг хаалтгүйгээр, $y = a \\cdot f(x) + c$ хэлбэрээр бичээрэй.", f"The graph of $y = f(x)$ is first moved {up(k)[1]} and then {op[1]}. Write the equation of the result as $y = a \\cdot f(x) + c$, without extra brackets.",
             g(a, a * k), [(g(a, k), "k-scaled", ("Дарааллыг сольжээ. Энд шилжилтийг эхэлж хийсэн тул тэр нь бас өөрчлөгдөнө.", "The order is wrong. The shift came first here, so it changes too.")), (g(1, a * k), "forgot-a", ("$f(x)$ өөрөө бас үржигдэнэ.", "$f(x)$ itself is multiplied as well.")), (f"$y = {af(a, -k, 0)}$", "in-out")],
             (f"Шилжүүлсний дараа $f(x) {sg(k)}$ болно. Дараа нь бүгдийг үржүүлнэ: ${co(a, f'(f(x) {sg(k)})')} = {af(a, 0, a*k)}$.", f"After the shift we have $f(x) {sg(k)}$. Then all of it is multiplied: ${co(a, f'(f(x) {sg(k)})')} = {af(a, 0, a*k)}$."),
             ("Нэг цэгийг, жишээлбэл $(0,\\ 1)$-ийг хоёр алхмаар мөрдөөрэй.", "Follow one point, say $(0,\\ 1)$, through both steps."), [f"Eq(expand({a}*(y+({k}))), {a}*y+({a*k}))"])


@E.kind("figure", 2, [(2, -1, -3, 1), (-2, 1, 5, 1), (Q(1, 2), -2, -1, 2)])
def _(a, h, k, d):
    a = Q(a)
    y = lambda *t: f"$y = {ab(*t)}$"
    q = a * d + k
    return P("Зурагт $y = a|x - h| + k$ функцийн графикийг өгчээ. Тэгшитгэлийг нь бичээрэй.", "The graph shows a function $y = a|x - h| + k$. Write its equation.",
             y(a, h, k), [(y(a, -h, k), "inside-sign"), (y(-a, h, k), "a-sign", ("$a$-гийн тэмдэг буруу. График дээшээ харсан уу, доошоо харсан уу?", "The sign of $a$ is wrong. Does the graph open up or down?")), (y(1 if a > 0 else -1, h, k), "forgot-a", ("Налалтыг шалгаарай. Оройноос $1$ нэгж баруун тийш явахад $y$ хэдээр өөрчлөгдөх вэ?", "Check the slope. By how much does $y$ change one unit to the right of the corner?"))],
             (f"Орой ${pt(h, k)}$. График ${pt(h+d, q)}$ цэгийг дайрна: ${rat(q)} = a \\cdot {d} {sg(k)}$, $a = {rat(a)}$.", f"The corner is ${pt(h, k)}$. The graph passes through ${pt(h+d, q)}$: ${rat(q)} = a \\cdot {d} {sg(k)}$, so $a = {rat(a)}$."),
             ("Оройноос $h$ ба $k$-г, нөгөө цэгээс $a$-г олоорой.", "The corner gives $h$ and $k$, the other point gives $a$."), [f"Eq({S(a)}*Abs({h+d}-({h}))+({k}), {S(q)})"], fig=plane(paths=curve(lambda t: float(a) * abs(t - h) + k, (-6, 6), (-6, 6), n=120), points=[(h, k), (float(h + d), float(q))]))


@E.kind("reverse", 3, [(1, 4, 2, 3, 1), (4, -1, -3, -2, 5), (-3, 6, Q(1, 2), 1, -4)])
def _(x, y, a, h, k):
    a = Q(a)
    X, Y = x + h, a * y + k
    p = lambda u, v: f"${pt(u, v)}$"
    return P(f"${pt(X, Y)}$ цэг $y = {af(a, h, k)}$ график дээр оршино. Энэ цэг $y = f(x)$ графикийн ямар цэгээс гарсан бэ?", f"The point ${pt(X, Y)}$ is on the graph of $y = {af(a, h, k)}$. Which point of the graph of $y = f(x)$ did it come from?",
             p(x, y), [(p(X + h, a * Y + k), "forward", ("Хувиргалтыг дахин нэг удаа хийжээ. Буцаах ёстой.", "The transformation was applied once more. It has to be undone.")), (p(X + h, y), "inside-sign"), (p(x, Y / a - k), "undo-order", ("Эхлээд сүүлд нэмсэн тоог, дараа нь үржүүлэгчийг буцаана.", "Undo the number added last first, then the factor."))],
             (f"$x$: ${X} {sg(-h)} = {x}$. $y$: ${rat(Y)} = {rat(a)}y {sg(k)}$, $y = {y}$.", f"$x$: ${X} {sg(-h)} = {x}$. $y$: ${rat(Y)} = {rat(a)}y {sg(k)}$, $y = {y}$."),
             ("$f$-д ямар тоо орсныг эхлээд олоорой.", "First find what number went into $f$."), [f"Eq({X}-({h}), {x})", f"Eq({S(a)}*({y})+({k}), {S(Y)})"])


@E.kind("figure", 3, [([(-5, -1), (-2, 2), (0, -2), (4, 2)], -2, -3, 1, -5), ([(-4, 3), (-1, -3), (1, 1), (5, -1)], 3, 2, -4, 3), ([(-5, 2), (-3, -2), (1, 2), (4, -1)], 2, -1, 3, -4)])
def _(p, a, h, k, x):
    u = x - h
    f = ip(p, u)
    r = a * f + k
    w = [(n(a * ip(p, x) + k), "forgot-a", (f"{end(f'f({x})', x, 'acc')} уншжээ. Хаалтан дотор {end(f'x = {x}', x, 'acc')} орлуулна.", f"$f({x})$ was read. First put $x = {x}$ into the bracket.")), (n(a * (f + k)), "k-scaled"), (n(a * f), "forgot-k")]
    if ip(p, x + h) is not None:
        w.insert(1, (n(a * ip(p, x + h) + k), "inside-sign"))
    return P(f"Зурагт $y = f(x)$ функцийн графикийг өгчээ. $g(x) = {af(a, h, k)}$ бол {end(f'g({x})', x, 'acc')} олоорой.", f"The graph shows $y = f(x)$. If $g(x) = {af(a, h, k)}$, find $g({x})$.",
             n(r), w, (f"$g({x}) = {a}f({u}) {sg(k)}$. Графикаас $f({u}) = {f}$, иймд ${a} \\cdot {par(f)} {sg(k)} = {r}$.", f"$g({x}) = {a}f({u}) {sg(k)}$. From the graph $f({u}) = {f}$, so ${a} \\cdot {par(f)} {sg(k)} = {r}$."),
             (f"$x = {x}$ үед хаалтан дотор хэд гарах вэ?", f"What is inside the bracket when $x = {x}$?"), [f"Eq({x}-({h}), {u})", f"Eq({a}*({S(f)})+({k}), {S(r)})"], fig=gr(p))


@E.kind("figure", 3, [(3, -5, (2, 5, 4)), (-2, 7, (1, 4, -3)), (Q(1, 2), 4, (6, -2, 10))])
def _(a, k, f):
    a = Q(a)
    g = [a * t + k for t in f]
    t = table(["$x$", "$1$", "$2$", "$3$"], [["$f(x)$", *map(n, f)], ["$g(x)$", n(g[0]), n(g[1]), "?"]])
    return P(f"$g(x) = a \\cdot f(x) + k$. Хүснэгтийн дутуу утгыг олоорой.{t}", f"$g(x) = a \\cdot f(x) + k$. Find the missing value in the table.{t}",
             n(g[2]), [(n(f[2] + g[0] - f[0]), "forgot-a", ("Зөвхөн эхний баганын ялгаврыг нэмжээ. Хоёр дахь баганад ийм ялгавар гарахгүй.", "Only the difference from the first column was added. It does not fit the second column.")), (n(a * f[2]), "forgot-k"), (n(a * (f[2] + k)), "k-scaled")],
             (f"Хоёр баганын ялгавраас $a = \\frac{{{g[1]} - {par(g[0])}}}{{{f[1]} - {par(f[0])}}} = {rat(a)}$. ${g[0]} = {rat(a)} \\cdot {par(f[0])} + k$, $k = {k}$. $g(3) = {rat(a)} \\cdot {par(f[2])} {sg(k)} = {g[2]}$.", f"The change between the two columns gives $a = \\frac{{{g[1]} - {par(g[0])}}}{{{f[1]} - {par(f[0])}}} = {rat(a)}$. ${g[0]} = {rat(a)} \\cdot {par(f[0])} + k$, $k = {k}$. $g(3) = {rat(a)} \\cdot {par(f[2])} {sg(k)} = {g[2]}$."),
             ("$g$-ийн өөрчлөлтийг $f$-ийн харгалзах өөрчлөлтөд хуваагаарай.", "Divide the change in $g$ by the matching change in $f$."), [f"Eq({S(a)}*({f[i]})+({k}), {S(g[i])})" for i in range(3)])


@E.kind("reverse", 3, [(-1, 4, -2, 3), (-3, 2, -1, 4), (0, 6, Q(1, 2), -5)])
def _(m, M, a, k):
    a = Q(a)
    I = lambda p, q: f"${rat(p)} \\le y \\le {rat(q)}$"
    J = lambda f: I(*sorted((f(m), f(M))))
    w = [(J(lambda t: a * t), "forgot-k"), (J(lambda t: a * (t + k)), "k-scaled"), (J(lambda t: t + k), "forgot-a")]
    return P(f"$f$ функцийн утгын муж ${m} \\le y \\le {M}$. $y = {af(a, 0, k)}$ функцийн утгын мужийг давхар тэнцэтгэл бишээр бичээрэй.", f"The range of $f$ is ${m} \\le y \\le {M}$. Write the range of $y = {af(a, 0, k)}$ as a double inequality.",
             J(lambda t: a * t + k), w,
             (f"${rat(a)} \\cdot {par(m)} {sg(k)} = {rat(a*m+k)}$ ба ${rat(a)} \\cdot {M} {sg(k)} = {rat(a*M+k)}$. Багыг нь зүүн талд бичнэ.", f"${rat(a)} \\cdot {par(m)} {sg(k)} = {rat(a*m+k)}$ and ${rat(a)} \\cdot {M} {sg(k)} = {rat(a*M+k)}$. The smaller one goes on the left."),
             ("Хоёр захын утга хаана очихыг тооцоолоорой.", "Work out where the two end values go."), [f"Eq(Min({S(a)}*({m})+({k}), {S(a)}*({M})+({k})), {S(min(a*m+k, a*M+k))})", f"Eq(Max({S(a)}*({m})+({k}), {S(a)}*({M})+({k})), {S(max(a*m+k, a*M+k))})"])


@E.kind("find-the-mistake", 3, [(3, 4), (5, 2), (4, 3)])
def _(a, k):
    d = a * k - k
    return P(f"$y = x^2$ графикийг босоо чиглэлд ${a}$ дахин сунгаад, дараа нь ${k}$ нэгж дээш шилжүүлэх ёстой байв. Сараа $y = {a}(x^2 + {k})$ гэж бичжээ. Түүний график зөв графикаас хэдэн нэгж дээр байрлах вэ?", f"The graph of $y = x^2$ had to be stretched vertically ${a}$ times and then moved ${k}$ units up. Saraa wrote $y = {a}(x^2 + {k})$. How many units above the right graph is hers?",
             n(d), [(n(k), "k-scaled", (f"Энэ нь зөв шилжилт. Сараагийн шилжилтээс үүнийг хасна.", "That is the right shift. Subtract it from Saraa's shift.")), (n(a * k), "k-scaled", ("Энэ нь Сараагийн графикийн шилжилт. Зөв шилжилтийг хасна.", "That is the shift in Saraa's graph. Subtract the right one.")), (n(a), "arith", ("Энэ нь сунгалтын үржүүлэгч.", "That is the factor of the stretch."))],
             (f"Зөв нь $y = {a}x^2 + {k}$. Сараагийнх $y = {a}x^2 + {a*k}$. Ялгавар ${a*k} - {k} = {d}$.", f"The right one is $y = {a}x^2 + {k}$ and Saraa's is $y = {a}x^2 + {a*k}$. The difference is ${a*k} - {k} = {d}$."),
             ("Сараагийн томьёоны хаалтыг задлаарай.", "Expand the bracket in Saraa's formula."), [f"Eq(expand({a}*(x**2+{k}) - ({a}*x**2+{k})), {d})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Урвуу функц", "Inverse functions"),
          ("$x$ ба $y$-ийг сольж, $y$-ийн хувьд бодно. $f(a) = b$ бол $f^{-1}(b) = a$.", "Swap $x$ and $y$ and solve for $y$. If $f(a) = b$, then $f^{-1}(b) = a$."),
          ("Урвуу функцийг томьёо, график, утгаар нь олж, тодорхойлогдох мужийг нь заах.", "Find an inverse from a rule, a graph or a value, and state its domain."),
          ("$f$ ба $f^{-1}$-ийн графикууд $y = x$ шулууны хувьд бие биедээ тэгш хэмтэй.", "The graphs of $f$ and $f^{-1}$ are reflections in the line $y = x$."))


@F_.kind("direct", 1, [(2, 1, 3), (5, -2, 4), (-2, 7, 5)])
def _(a, b, c):
    g = lambda t: f"$f^{{-1}}(x) = {t}$"
    t = lin(a, b) if a > 0 else f"{b} - {-a}x"
    A_, s = abs(a), 1 if a > 0 else -1
    r = F(f"{c}x {sg(-b)}", a) if a > 0 else F(f"{b} - {c}x", A_)
    bad = F(f"{c}x {sg(b)}", a) if a > 0 else F(f"{b} + {c}x", A_)
    od = (f"{F(f'{c}x', a)} {sg(-b)}") if a > 0 else f"{b} - {F(f'{c}x', A_)}"
    return P(f"$f(x) = {F(t, c)}$ бол урвуу функц $f^{{-1}}(x)$-ийг олоорой.", f"$f(x) = {F(t, c)}$. Find the inverse function $f^{{-1}}(x)$.",
             g(r), [(g(bad), "sign", ("Гишүүнийг нөгөө талд гаргахад тэмдгийг алджээ.", "A sign was lost when a term was moved to the other side.")), (g(F(c, t)), "reciprocal"), (g(od), "undo-order", ("Сүүлийн хуваах үйлдлийг бүх гишүүнд хийнэ.", "The last division applies to every term."))],
             (f"$x = {F(t.replace('x', 'y'), c)}$, ${c}x = {t.replace('x', 'y')}$, $y = {r}$.",) * 2,
             ("$x$ ба $y$-ийг солиод эхлээд хуваарийг арилгаарай.", "Swap $x$ and $y$, then clear the denominator first."), [f"Eq(expand(({a}*(({c}*x-({b}))/Rational({a}))+({b}))/{c}), x)"])


@F_.kind("reverse", 2, [("x^3 + x + 1", 2, 11), ("x^3 + 2x - 3", 3, 30), ("x^3 + 3x + 5", -1, 1)])
def _(t, r, v):
    s = t.replace("^", "**").replace("2x", "2*x").replace("3x", "3*x")
    import sympy as sp
    fv = int(sp.sympify(s).subs("x", v))
    return P(f"$f(x) = {t}$ функц урвуутай. {end(f'f^{{-1}}({v})', v, 'acc')} олоорой.", f"The function $f(x) = {t}$ has an inverse. Find $f^{{-1}}({v})$.",
             n(r), [(n(Q(1, fv)), "reciprocal"), (n(fv), "forward", (f"Энэ нь $f({v})$. Урвуу функц гаралтаас оролтыг олно.", f"That is $f({v})$. The inverse goes from the output back to the input.")), (n(-r), "sign", (f"{end(f'f({-r})', r, 'acc')} бодож шалгаарай.", f"Work out $f({-r})$ and check."))],
             (f"${t} = {v}$ байх $x$-ийг хайна. $x = {r}$ үед $f({r}) = {v}$, иймд $f^{{-1}}({v}) = {r}$.", f"Look for the $x$ with ${t} = {v}$. At $x = {r}$, $f({r}) = {v}$, so $f^{{-1}}({v}) = {r}$."),
             ("Урвуу функцийн томьёо хэрэггүй. Бага бүхэл тоо орлуулж үзээрэй.", "You do not need a formula for the inverse. Try small integers."), [f"Eq(({s}).subs(x, {r}), {v})"])


@F_.kind("figure", 2, [([(-4, -5), (-2, -1), (2, 1), (4, 5)], 1), ([(-5, 4), (-1, 2), (1, -2), (5, -4)], 2), ([(-4, -3), (-1, 0), (1, 4), (3, 5)], -3)])
def _(p, v):
    r = [x for x, y in p if y == v][0]
    fv = ip(p, v)
    return P(f"Зурагт $y = f(x)$ функцийн графикийг өгчээ. {end(f'f^{{-1}}({v})', v, 'acc')} олоорой.", f"The graph shows $y = f(x)$. Find $f^{{-1}}({v})$.",
             n(r), [(n(fv), "forward", (f"Энэ нь $f({v})$. Энд ${v}$ нь $y$-ийн утга.", f"That is $f({v})$. Here ${v}$ is a value of $y$.")), (n(-r), "sign", ("$x$-ийн тэмдгийг буруу уншжээ.", "The sign of $x$ was misread.")), (n(1 / fv), "reciprocal"), (n(v), "forward", ("Өгсөн тоог давтжээ. Графикаас $x$-ийг уншина.", "That repeats the given number. Read $x$ from the graph."))],
             (f"$f^{{-1}}({v})$ нь $f(x) = {v}$ байх $x$. График ${pt(r, v)}$ цэгийг дайрна, иймд ${r}$.", f"$f^{{-1}}({v})$ is the $x$ with $f(x) = {v}$. The graph passes through ${pt(r, v)}$, so it is ${r}$."),
             ("Өгсөн тоог $y$ тэнхлэг дээр олж эхлээрэй.", "Start by finding the given number on the $y$-axis."), [f"Eq({S(ip(p, r))}, {v})"], fig=gr(p))


@F_.kind("figure", 3, [(2, -4), (-2, 2), (Q(1, 2), 3)])
def _(m, b):
    m = Q(m)
    y = lambda p, q: f"$y = {lin(p, q)}$"
    return P("Зурагт үргэлжилсэн шулуунаар $y = f(x)$ графикийг, тасархай шулуунаар $y = x$-ийг өгчээ. $f$-ийн графикийг $y = x$ шулууны хувьд тэгш хэмээр хувиргахад гарах шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", "The solid line is the graph of $y = f(x)$ and the dashed line is $y = x$. The graph of $f$ is reflected in the line $y = x$. Write the equation of the image in the form $y = mx + b$.",
             y(1 / m, -b / m), [(y(1 / m, b), "arith", ("Налалт зөв, харин $y$ тэнхлэгийг огтлох цэг буруу. Нэг цэгийн координатыг сольж шалгаарай.", "The slope is right but the crossing with the $y$-axis is not. Swap the coordinates of one point and check.")), (y(-m, -b), "mirror", ("Энэ нь $f$-ийн графикийг $x$ тэнхлэгийн хувьд хувиргасан шулуун.", "That is the reflection in the $x$-axis.")), (y(-m, b), "mirror", ("Энэ нь $f$-ийн графикийг $y$ тэнхлэгийн хувьд хувиргасан шулуун.", "That is the reflection in the $y$-axis."))],
             (f"$f$ нь ${pt(0, b)}$ ба ${pt(-b/m, 0)}$ цэгийг дайрна. Координатыг солиход ${pt(b, 0)}$ ба ${pt(0, -b/m)}$. Эдгээрийг дайрах шулуун $y = {lin(1/m, -b/m)}$.", f"$f$ passes through ${pt(0, b)}$ and ${pt(-b/m, 0)}$. Swapping the coordinates gives ${pt(b, 0)}$ and ${pt(0, -b/m)}$. The line through them is $y = {lin(1/m, -b/m)}$."),
             ("Шулуун дээрх хоёр цэгийн координатыг солиорой.", "Swap the coordinates of two points of the line."), [f"Eq(expand({S(1/m)}*({S(m)}*x+({b}))+({S(-b/m)})), x)"], fig=plane(lines=[(m, b), (1, 0, None, True)]))


@F_.kind("reverse", 3, [(2, 1), (-3, 4), (5, -2)])
def _(h, k):
    return P(f"$f(x) = {rt(1, h, k)}$ бол урвуу функц $f^{{-1}}(x)$-ийн тодорхойлогдох мужийг тэнцэтгэл бишээр бичээрэй.", f"$f(x) = {rt(1, h, k)}$. Write the domain of the inverse function $f^{{-1}}(x)$ as an inequality.",
             f"$x \\ge {k}$", [(f"$x \\ge {h}$", "forward", ("Энэ нь $f$-ийн тодорхойлогдох муж.", "That is the domain of $f$ itself.")), (("бүх тоо", "all numbers"), "example", (f"$f^{{-1}}(x) = ({xh(k)})^2 {sg(h)}$ томьёо хэдийгээр бүх тоонд бодогдох ч $f$-ийн гаралт биш тоог оруулж болохгүй.", f"The formula $f^{{-1}}(x) = ({xh(k)})^2 {sg(h)}$ works for every number, but only outputs of $f$ may go in.")), (f"$x \\le {k}$", "flip"), (f"$x \\ge {-k}$", "sign")],
             (f"$f^{{-1}}$-ийн тодорхойлогдох муж нь $f$-ийн утгын муж. $\\sqrt{{{xh(h)}}} \\ge 0$ тул $f(x) \\ge {k}$, иймд $x \\ge {k}$.", f"The domain of $f^{{-1}}$ is the range of $f$. Since $\\sqrt{{{xh(h)}}} \\ge 0$, $f(x) \\ge {k}$, so $x \\ge {k}$."),
             ("$f$-ийн утгын мужийг олоорой.", "Find the range of $f$."), [f"Eq(sqrt({h}-({h}))+({k}), {k})", f"sqrt(({h}+9)-({h}))+({k}) > {k}"])


@F_.kind("modelling", 2, [(2000, 1500), (3000, 2000), (2500, 1800)])
def _(a, b):
    d = lambda t: f"$d = {t}$"
    return P(f"Таксинд суухад ${a}$ төгрөг, дараа нь километр бүрд ${b}$ төгрөг төлнө: $C(d) = {b}d + {a}$. Урвуу функцийг ашиглаж, төлсөн $C$ төгрөгөөр явсан зай $d$-г илэрхийлэх томьёог бичээрэй.", f"A taxi costs ${a}$ tugriks to get in and ${b}$ tugriks for each kilometre: $C(d) = {b}d + {a}$. Use the inverse function to write a formula for the distance $d$ in terms of the $C$ tugriks paid.",
             d(F(f"C - {a}", b)), [(d(f"{F('C', b)} - {a}"), "undo-order"), (d(F(f"C + {a}", b)), "sign", ("Суухад төлсөн хөлсийг нэмэх биш, хасна.", "The starting charge has to be subtracted, not added.")), (d(F(b, f"C - {a}")), "arith", ("Хуваалтыг урвуу хийжээ.", "The division is upside down."))],
             (f"$C - {a} = {b}d$, эндээс $d = {F(f'C - {a}', b)}$. Жишээ нь $C = {a+4*b}$ бол $d = 4$.", f"$C - {a} = {b}d$, so $d = {F(f'C - {a}', b)}$. For example, $C = {a+4*b}$ gives $d = 4$."),
             ("Төлбөрөөс эхлээд юуг хасах вэ?", "What do you take off the payment first?"), [f"Eq(expand(({b}*d+{a}-{a})/{b}), d)", f"Eq(Rational({a+4*b}-{a}, {b}), 4)"])


@F_.kind("recall", 3, [(-6, 2), (4, -1), (-5, 3)])
def _(b, c):
    k = Q(-b, 2)
    return P(f"$f(x) = {qd(1, b, c)}$ функцийг $x \\ge k$ дээр авч үзвэл урвуутай. $k$-гийн хамгийн бага утгыг олоорой.", f"The function $f(x) = {qd(1, b, c)}$ is used only for $x \\ge k$, and there it has an inverse. Find the least possible $k$.",
             n(k), [(n(-k), "sign", ("Оройн $x$-ийн тэмдгийг алджээ.", "The sign of the $x$ of the vertex was lost.")), (n(k * k + b * k + c), "in-out", ("Энэ нь оройн $y$.", "That is the $y$ of the vertex.")), (n(-b), "arith", ("$2$-т хуваахаа мартжээ.", "The division by $2$ was forgotten.")), ("$0$", "example", ("Энэ нь зөвхөн $y = x^2$ функцийн хувьд үнэн. Энд орой өөр газар байна.", "That works for $y = x^2$. Here the vertex is somewhere else."))],
             (f"Оройн $x = {rat(k)}$. Түүнээс баруун тийш функц зөвхөн өсдөг тул гаралт давтагдахгүй. Зүүн талын цэг орвол гаралт давтагдана.", f"The vertex is at $x = {rat(k)}$. To the right of it the function only grows, so no output repeats. With points on the left as well, outputs repeat."),
             ("Парабол хаанаас эхлэн зөвхөн өсөх вэ?", "From where on does the parabola only rise?"), [f"Eq(expand((x+{S(k)})**2+({b})*(x+{S(k)}) - (-x+{S(k)})**2-({b})*(-x+{S(k)})), 0)"])


@F_.kind("multi-step", 4, [(3, -8), (2, 5), (Q(1, 2), 3)])
def _(a, b):
    a = Q(a)
    x = b / (1 - a)
    z = -b / a
    p = lambda u, v: f"${pt(u, v)}$"
    return P(f"$f(x) = {lin(a, b)}$ ба $f^{{-1}}(x)$ функцийн графикууд нэг цэгт огтлолцоно. Тэр цэгийг олоорой.", f"The graphs of $f(x) = {lin(a, b)}$ and $f^{{-1}}(x)$ meet at one point. Find it.",
             p(x, x), [(p(-x, -x), "sign"), (p(z, 0), "arith", ("Энэ нь $f$-ийн график $x$ тэнхлэгийг огтлох цэг.", "That is where the graph of $f$ meets the $x$-axis.")), (p(0, b), "arith", ("Энэ нь $f$-ийн график $y$ тэнхлэгийг огтлох цэг.", "That is where the graph of $f$ meets the $y$-axis."))],
             (f"Огтлолцлын цэг $y = x$ шулуун дээр байна: ${lin(a, b)} = x$, $x = {x}$. Цэг нь ${pt(x, x)}$.", f"The point lies on the line $y = x$: ${lin(a, b)} = x$, so $x = {x}$. The point is ${pt(x, x)}$."),
             ("Хоёр график $y = x$ шулууны хувьд бие биедээ тэгш хэмтэй. Огтлолцол хаана байх вэ?", "The two graphs are reflections in $y = x$. Where must they meet?"), [f"Eq({S(a)}*({x})+({b}), {x})", f"Eq((({x})-({b}))/{S(a)}, {x})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олж, дүгнэлтийг шалгах", "Find the mistake, test the claim"),
         ("Нэг цэг эсвэл нэг жишээ авч шалгана.", "Test with one point or one example."),
         ("Функц, хувиргалт, урвуу функцийн тухай буруу дүгнэлтийг илрүүлж засах.", "Spot and correct wrong statements about functions, transformations and inverses."),
         ("Тодорхой функц, тодорхой тоо орлуулж шалгах нь хамгийн хурдан арга.", "Putting in a definite function and a definite number is the quickest test."))
AST = [("үргэлж үнэн", "always true"), ("заримдаа үнэн", "sometimes true"), ("хэзээ ч үнэн биш", "never true")]
CLAIMS = [
    ("$y = f(x)$ ба $y = f(x) + 2$ графикууд огтлолцоно", "The graphs of $y = f(x)$ and $y = f(x) + 2$ meet", 2,
     "Ижил $x$-д хоёр дахь график үргэлж $2$ нэгжээр өндөр тул ерөнхий цэг байхгүй.", "At the same $x$ the second graph is always $2$ units higher, so there is no common point.",
     ["Eq(solveset(Eq(y, y+2), y), EmptySet)"]),
    ("$y = f(-x)$ ба $y = f(x)$ функцийн утгын муж ижил", "$y = f(-x)$ and $y = f(x)$ have the same range", 0,
     "$y$ тэнхлэгийн хувьд хувиргахад цэг бүрийн $y$ хэвээр үлдэнэ.", "A reflection in the $y$-axis keeps the $y$ of every point.", ["Eq((x**2+3*x).subs(x, -x).subs(x, -2), (x**2+3*x).subs(x, 2))"]),
    ("$y = f(x)$ графикийг $1$ нэгж дээш шилжүүлэхэд $x$ тэнхлэгтэй огтлолцох цэгийн тоо өөрчлөгдөнө", "When the graph of $y = f(x)$ moves $1$ unit up, the number of points on the $x$-axis changes", 1,
     "$y = x^2$ функцийн хувьд тоо $1$-ээс $0$ болно, харин $y = x$ функцийн хувьд $1$ хэвээр үлдэнэ.", "For $y = x^2$ the number goes from $1$ to $0$, but for $y = x$ it stays $1$.", ["0**2-4*1*1 < 0", "Eq((x+1).subs(x, -1), 0)"]),
]


@G.kind("explain", 3, [0, 1, 2])
def _(i):
    m, e, r, wm, we, ch = CLAIMS[i]
    return P(f"«{m}» гэсэн өгүүлбэр үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"Is this always, sometimes or never true? “{e}.”",
             AST[r], [*((AST[j], "example") for j in range(3) if j != r), (("зөвхөн парабол дээр үнэн", "true only for parabolas"), "wrong-reason")],
             (wm, we), ("Парабол ба шулууныг жишээ болгон аваарай.", "Take a parabola and a line as examples."), ch)


@G.kind("find-the-mistake", 2, [(2, 3, 13, ("Номин", "Nomin")), (3, -2, 10, ("Болд", "Bold")), (-4, 6, -6, ("Оюу", "Oyu"))])
def _(a, b, v, nm):
    r, fv = Q(v - b, a), a * v + b
    return P(f"$f(x) = {lin(a, b)}$. {nm[0]} $f^{{-1}}({v}) = {rat(Q(1, fv))}$ гэж бичжээ. Алдааг засаж зөв утгыг олоорой.", f"$f(x) = {lin(a, b)}$. {nm[1]} wrote $f^{{-1}}({v}) = {rat(Q(1, fv))}$. Correct the mistake and find the right value.",
             n(r), [(n(fv), "forward"), (n(Q(v, a) - b), "undo-order"), (n(-fv), "reciprocal", ("$-1$ нь тэмдэг солихыг заахгүй. Энэ нь урвуу функцийн тэмдэглэгээ.", "The $-1$ does not mean a change of sign. It marks the inverse function.")), (n(-r), "sign")],
             (f"{nm[0]} $f^{{-1}}$-ийг $\\frac{{1}}{{f}}$ гэж ойлгожээ. Зөв нь ${lin(a, b)} = {v}$, эндээс $x = {r}$.", f"{nm[1]} took $f^{{-1}}$ for $\\frac{{1}}{{f}}$. In fact ${lin(a, b)} = {v}$, so $x = {r}$."),
             (f"Ямар $x$-д $f(x) = {v}$ байх вэ?", f"For which $x$ is $f(x) = {v}$?"), [f"Eq({a}*({r})+({b}), {v})", f"Eq({a}*({v})+({b}), {fv})"])


@G.kind("find-the-mistake", 3, [("x^2 - 9", -3, 3, "x**2-9"), ("x^2 - 5x", 0, 5, "x**2-5*x"), ("x^2 - 2x - 8", -2, 4, "x**2-2*x-8")])
def _(t, p, q, s):
    return P(f"$f(x) = \\sqrt{{{t}}}$ функцийн тодорхойлогдох мужийг Ганаа $x \\ge {q}$ гэж бичжээ. Тэр зарим утгыг орхисон байна. Орхисон бүх утгыг тэнцэтгэл бишээр бичээрэй.", f"Ganaa wrote $x \\ge {q}$ for the domain of $f(x) = \\sqrt{{{t}}}$. Some values are missing. Write all the missing values as an inequality.",
             f"$x \\le {p}$", [(f"$x \\ge {p}$", "flip", (f"$x = {(p+q)//2 if (p+q)//2 not in (p, q) else 1}$ үед язгуур доор сөрөг тоо гарна.", f"At $x = {(p+q)//2 if (p+q)//2 not in (p, q) else 1}$ the number under the root is negative.")), (f"$x < {p}$", "strict"), (f"${p} \\le x \\le {q}$", "flip", ("Энэ хоёр тооны хооронд язгуур доорх илэрхийлэл сөрөг.", "Between these two numbers the expression under the root is negative."))],
             (f"$y = {t}$ параболын салаа дээшээ харсан, парабол $x = {p}$ ба $x = {q}$ дээр тэг болно. Иймд $x \\le {p}$ ба $x \\ge {q}$ үед ${t} \\ge 0$.", f"The parabola $y = {t}$ opens up and is zero at $x = {p}$ and $x = {q}$. So ${t} \\ge 0$ when $x \\le {p}$ and when $x \\ge {q}$."),
             ("Язгуур доорх параболыг тоймлон зураарай.", "Sketch the parabola under the root."), [f"Eq(({s}).subs(x, {p}), 0)", f"({s}).subs(x, {p-1}) > 0", f"({s}).subs(x, {p+1}) < 0", f"Eq(({s}).subs(x, {q}), 0)"])


@G.kind("compare", 3, [(4, ("Энхээ", "Enkhee")), (-3, ("Бат", "Bat")), (7, ("Мишээл", "Misheel"))])
def _(c, nm):
    return P(f"{nm[0]} $\\sqrt{{({xh(c)})^2}} = {xh(c)}$ гэж хялбарчилжээ. Энэ тэнцэтгэл зөвхөн зарим $x$-д үнэн. Тэр бүх $x$-ийг тэнцэтгэл бишээр бичээрэй.", f"{nm[1]} simplified $\\sqrt{{({xh(c)})^2}} = {xh(c)}$. This is true only for some $x$. Write all such $x$ as an inequality.",
             f"$x \\ge {c}$", [(f"$x \\le {c}$", "flip"), (f"$x > {c}$", "strict", (f"$x = {c}$ үед хоёр тал хоёулаа $0$.", f"At $x = {c}$ both sides are $0$.")), (f"$x \\ge {-c}$", "sign"), (("бүх $x$", "every $x$"), "example", (f"$x = {c-2}$ гэж шалгаарай: зүүн тал $2$, баруун тал $-2$.", f"Test $x = {c-2}$: the left side is $2$ and the right side is $-2$."))],
             (f"Зүүн тал хэзээ ч сөрөг биш. Иймд ${xh(c)} \\ge 0$ байх ёстой, $x \\ge {c}$. Бусад үед зүүн тал {end(f'-({xh(c)})', c, 'com')} тэнцүү.", f"The left side is never negative. So ${xh(c)} \\ge 0$, that is $x \\ge {c}$. Otherwise the left side equals $-({xh(c)})$."),
             ("Квадрат язгуурын утга сөрөг байж болох уу?", "Can a square root be negative?"), [f"Eq(sqrt(({c+2}-({c}))**2), {c+2}-({c}))", f"Ne(sqrt(({c-2}-({c}))**2), {c-2}-({c}))"])


@G.kind("find-the-mistake", 4, [3, -2, 5])
def _(h):
    r = lambda t: f"$y = \\sqrt{{{t}}}$"
    good, bad = f"-x {sg(h)}", f"-x {sg(-h)}"
    return P(f"$y = \\sqrt{{x}}$ графикийг эхлээд $y$ тэнхлэгийн хувьд тэгш хэмээр хувиргаж, дараа нь {side(h)[0]} шилжүүлэв. Болд $y = \\sqrt{{{bad}}}$ гэж бичжээ. Энэ буруу. Зөв тэгшитгэлийг бичээрэй.", f"The graph of $y = \\sqrt{{x}}$ is first reflected in the $y$-axis and then moved {side(h)[1]}. Bold wrote $y = \\sqrt{{{bad}}}$, which is wrong. Write the right equation.",
             r(good), [(r(xh(h)), "mirror", ("Тэгш хэмийн хувиргалтыг мартжээ.", "The reflection was forgotten.")), (f"$y = -\\sqrt{{{xh(h)}}}$", "mirror"), (r(bad), "order", ("Энэ нь Болдын бичсэн томьёо. $x$-ийн оронд бүтэн хаалт орлуулна.", "That is what Bold wrote. The whole bracket goes in place of $x$."))],
             (f"Тэгш хэмийн дараа $y = \\sqrt{{-x}}$. Шилжүүлэхэд $x$-ийн оронд ${xh(h)}$ орно: $y = \\sqrt{{-({xh(h)})}} = \\sqrt{{{good}}}$. Муруй ${pt(h, 0)}$ цэгээс эхэлнэ.", f"After the reflection $y = \\sqrt{{-x}}$. For the shift, $x$ becomes ${xh(h)}$: $y = \\sqrt{{-({xh(h)})}} = \\sqrt{{{good}}}$. The curve starts at ${pt(h, 0)}$."),
             ("Муруйн эхлэлийн цэг хаана очих ёстой вэ?", "Where should the starting point of the curve end up?"), [f"Eq(expand(-(x-({h}))), -x+({h}))", f"Eq(sqrt(-({h})+({h})), 0)", f"Ne(-({h})-({h}), 0)"])


STEP = [("-2\\sqrt{x + 1} + 3", [("$1$ нэгж баруун тийш шилжүүлэх", "move $1$ unit right"), ("босоо чиглэлд $2$ дахин сунгах", "stretch vertically $2$ times"), ("$x$ тэнхлэгийн хувьд тэгш хэмээр хувиргах", "reflect in the $x$-axis"), ("$3$ нэгж дээш шилжүүлэх", "move $3$ units up")], 1,
         ("$x + 1$ нь $x = -1$ үед тэг тул график $1$ нэгж зүүн тийш шилжинэ.", "$x + 1$ is zero at $x = -1$, so the graph moves $1$ unit left."), ["Eq((x+1).subs(x, -1), 0)"]),
        ("-\\frac{1}{2}\\sqrt{x - 4} - 5", [("$4$ нэгж баруун тийш шилжүүлэх", "move $4$ units right"), ("босоо чиглэлд $2$ дахин шахах", "shrink vertically $2$ times"), ("$y$ тэнхлэгийн хувьд тэгш хэмээр хувиргах", "reflect in the $y$-axis"), ("$5$ нэгж доош шилжүүлэх", "move $5$ units down")], 3,
         ("Хасах тэмдэг язгуурын гадна байгаа тул $x$ тэнхлэгийн хувьд хувиргана.", "The minus sign is outside the root, so the reflection is in the $x$-axis."), ["Eq(-sqrt(9)/2, -Rational(3,2))"]),
        ("-3\\sqrt{x + 2} + 6", [("$2$ нэгж зүүн тийш шилжүүлэх", "move $2$ units left"), ("хэвтээ чиглэлд $3$ дахин сунгах", "stretch horizontally $3$ times"), ("$x$ тэнхлэгийн хувьд тэгш хэмээр хувиргах", "reflect in the $x$-axis"), ("$6$ нэгж дээш шилжүүлэх", "move $6$ units up")], 2,
         ("$3$ нь язгуурын гадна байгаа тул графикийг босоо чиглэлд сунгана.", "The $3$ is outside the root, so the stretch is vertical."), ["Eq(3*sqrt(4), 6)"])]
SW = [("Энэ алхам зөв. Язгуур доорх илэрхийлэл ямар $x$-д тэг болохыг шалгаарай.", "This step is right. Check which $x$ makes the expression under the root zero."),
      ("Энэ алхам зөв. Язгуурын гадна байгаа тоо $y$-ийг үржүүлнэ.", "This step is right. The number outside the root multiplies $y$."),
      ("Энэ алхам зөв. Гадна байгаа хасах тэмдэг $y$-ийн тэмдгийг солино.", "This step is right. The minus sign outside changes the sign of $y$."),
      ("Энэ алхам зөв. Сүүлд нэмсэн тоо графикийг босоогоор шилжүүлнэ.", "This step is right. The number added last moves the graph vertically.")]


@G.kind("figure", 3, [0, 1, 2])
def _(i):
    f, st, bad, why, ch = STEP[i]
    t = lambda k: table([("Алхам", "Step")[k], ("Хувиргалт", "Transformation")[k]], [[f"${j+1}$", s[k]] for j, s in enumerate(st)])
    return P(f"$y = \\sqrt{{x}}$ графикаас $y = {f}$ графикийг гаргах дөрвөн алхмыг хүснэгтэд бичжээ. Нэг алхам нь буруу. Буруу алхмын дугаарыг бичээрэй.{t(0)}", f"The table lists four steps that should turn the graph of $y = \\sqrt{{x}}$ into $y = {f}$. One step is wrong. Write its number.{t(1)}",
             f"${bad}$", [(f"${j}$", "example", SW[j - 1]) for j in (1, 2, 3, 4) if j != bad],
             (why[0], why[1]), ("Томьёоны тоо, тэмдэг бүр язгуурын дотор байна уу, гадна байна уу?", "Is each number and sign inside the root or outside it?"), ch)


@G.kind("compare", 3, [(3, ("Тэмүүлэн", "Temuulen")), (5, ("Анужин", "Anujin")), (-1, ("Сүхээ", "Sukhee"))])
def _(c, nm):
    r = Q(1 - c, 2)
    return P(f"$f(x) = x^2$, $g(x) = {lin(1, c)}$. {nm[0]} «$f(g(x)) = g(f(x))$ үргэлж үнэн» гэж хэлжээ. Үнэндээ энэ нь ганц $x$-д биелнэ. Тэр $x$-ийг олоорой.", f"$f(x) = x^2$ and $g(x) = {lin(1, c)}$. {nm[1]} says “$f(g(x)) = g(f(x))$ is always true”. In fact it holds for just one $x$. Find that $x$.",
             n(r), [(n(-r), "sign"), (n(-c), "arith", ("Энэ $x$-д $g(x) = 0$ болно. Хоёр давхар функцийг тэнцүүлээрэй.", "That $x$ makes $g(x) = 0$. Set the two compositions equal instead.")), (n(Q(-c, 2)), "arith", ("$g(f(x))$-ийн сул гишүүнийг орхижээ.", "The constant term of $g(f(x))$ was left out.")), ("$0$", "example", ("$x = 0$-ийг хоёр давхар функцэд орлуулж шалгаарай.", "Put $x = 0$ into both compositions and check."))],
             (f"$({lin(1, c)})^2 = x^2 {sg(c)}$, $x^2 {sg(2*c)}x + {c*c} = x^2 {sg(c)}$, ${2*c}x = {c-c*c}$, $x = {r}$.",) * 2,
             ("Хоёр давхар функцийг бичээд хоорондоо тэнцүүлээрэй.", "Write both compositions and set them equal."), [f"Eq(({r}+({c}))**2, ({r})**2+({c}))", f"Ne(({r+1}+({c}))**2, ({r+1})**2+({c}))"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Multi-step problems"),
         ("Хэд хэдэн санааг дараалан хэрэглэнэ.", "Use several ideas one after another."),
         ("Давхар функц, хувиргалт, урвуу функцийг нэг бодлогод хослуулах.", "Combine composition, transformations and inverses in one problem."),
         ("Мэдэгдэж байгаа зүйлээ функцийн тэмдэглэгээгээр бичиж эхэлнэ.", "Start by writing what you know in function notation."))


@H.kind("reverse", 3, [(2, 3), (3, -2), (5, 1)])
def _(a, b):
    c = a * b + b
    f = lambda p, q: f"$f(x) = {lin(p, q)}$"
    return P(f"$f(x) = ax + b$, $a > 0$ бөгөөд $f(f(x)) = {lin(a*a, c)}$. $f(x)$-ийг олоорой.", f"$f(x) = ax + b$ with $a > 0$, and $f(f(x)) = {lin(a*a, c)}$. Find $f(x)$.",
             f(a, b), [(f(a, c), "arith", (f"$b$-г шууд ${c}$ гэж авчээ. $f(f(x))$-ийн сул гишүүн $ab + b$.", f"$b$ was taken as ${c}$. The constant term of $f(f(x))$ is $ab + b$.")), (f(a, -b), "sign"), (f(Q(a * a, 2), Q(c, 2)), "arith", ("Функцийг хоёр удаа хэрэглэх нь $2$-оор үржүүлэх биш.", "Using a function twice is not multiplying by $2$."))],
             (f"$f(f(x)) = a(ax + b) + b = a^2x + ab + b$. $a^2 = {a*a}$, $a = {a}$. ${a+1}b = {c}$, $b = {b}$.",) * 2,
             ("$a(ax + b) + b$-г задалж коэффициентуудыг жишээрэй.", "Expand $a(ax + b) + b$ and compare the coefficients."), [f"Eq(expand({a}*({a}*x+({b}))+({b})), {a*a}*x+({c}))"])


@H.kind("multi-step", 3, [(4, 2, 6), (-1, 3, 6), (5, 2, 8)])
def _(h, a, k):
    m = k // a
    x = h + m * m
    return P(f"$y = \\sqrt{{x}}$ графикийг {side(h)[0]} шилжүүлж, босоо чиглэлд ${a}$ дахин сунгаад, ${k}$ нэгж доош шилжүүлэв. Шинэ график $x$ тэнхлэгийг $x$-ийн ямар утганд огтлох вэ?", f"The graph of $y = \\sqrt{{x}}$ is moved {side(h)[1]}, stretched vertically ${a}$ times and then moved ${k}$ units down. At which $x$ does the new graph meet the $x$-axis?",
             f"$x = {x}$", [(f"$x = {m*m-h}$", "inside-sign"), (f"$x = {h+m}$", "arith", ("Язгуурыг арилгахдаа квадрат зэрэгт дэвшүүлээгүй байна.", "The equation was not squared to remove the root.")), (f"$x = {h+k*k}$", "forgot-a", ("Сунгалтын үржүүлэгчид хуваагаагүй байна.", "The stretch factor was not divided out.")), (f"$x = {m*m}$", "inside-sign", ("Хэвтээ шилжилтийг мартжээ.", "The sideways shift was forgotten."))],
             (f"$y = {rt(a, h, -k)}$. $y = 0$ үед $\\sqrt{{{xh(h)}}} = {m}$, ${xh(h)} = {m*m}$, $x = {x}$.", f"$y = {rt(a, h, -k)}$. When $y = 0$, $\\sqrt{{{xh(h)}}} = {m}$, ${xh(h)} = {m*m}$, $x = {x}$."),
             ("Эхлээд шинэ графикийн тэгшитгэлийг бичээрэй.", "Write the equation of the new graph first."), [f"Eq({a}*sqrt({x}-({h}))-{k}, 0)"])


@H.kind("figure", 3, [(6, 3, 7), (3, 6, 10), (9, 3, 5)])
def _(s, c, d):
    a = Q(s, c)
    r = a * (d - c)
    top = 10
    return P(f"Гэрлийн туяа ${pt(0, s)}$ цэгээс гарч, $x$ тэнхлэг дээр байрлах тольд ${pt(c, 0)}$ цэгт тусаад ижил өнцгөөр ойв. Туяаны зам $y = a|x - h|$ хэлбэртэй. $x = {d}$ үед туяа ямар өндөрт байх вэ?", f"A ray of light starts at ${pt(0, s)}$, hits a mirror lying on the $x$-axis at ${pt(c, 0)}$ and bounces off at the same angle. Its path has the form $y = a|x - h|$. How high is the ray at $x = {d}$?",
             n(r), [(n(a * d), "inside-sign", ("$h$-ийг хасаагүй байна.", "$h$ was not subtracted.")), (n(-r), "sign", ("Туяа тольноос дээш ойно. Модуль сөрөг биш.", "The ray goes up from the mirror. An absolute value is not negative.")), (n(d - c), "forgot-a"), (n(s + r), "arith")],
             (f"$h = {c}$. ${s} = a \\cdot |0 - {c}|$, $a = {rat(a)}$. $x = {d}$ үед $y = {rat(a)} \\cdot {d-c} = {r}$.", f"$h = {c}$. ${s} = a \\cdot |0 - {c}|$, so $a = {rat(a)}$. At $x = {d}$, $y = {rat(a)} \\cdot {d-c} = {r}$."),
             ("Графикийн орой хаана байна вэ? $a$-г эхлэх цэгээс олоорой.", "Where is the corner of the graph? Use the starting point to find $a$."), [f"Eq({S(a)}*Abs(0-{c}), {s})", f"Eq({S(a)}*Abs({d}-{c}), {S(r)})"], fig=gr([(0, s), (c, 0), (c + Q(3, 2), a * Q(3, 2))], x=(-1, 10), y=(-1, top), points=[(0, s), (c, 0)]))


@H.kind("multi-step", 3, [(3, 8, 1, -2), (-2, 5, -3, 4), (4, -1, 2, 3)])
def _(p, q, h, k):
    P2 = lambda u, v: f"${pt(u, v)}$"
    return P(f"$y = f(x)$ график ${pt(p, q)}$ цэгийг дайрна. Тэгвэл $y = {af(1, h, k, 'f^{-1}')}$ график ямар цэгийг заавал дайрах вэ?", f"The graph of $y = f(x)$ passes through ${pt(p, q)}$. Which point must the graph of $y = {af(1, h, k, 'f^{-1}')}$ pass through?",
             P2(q + h, p + k), [(P2(p + h, q + k), "forward", ("Урвуу функцэд $x$ ба $y$ байраа солино. Үүнийг мартжээ.", "For the inverse $x$ and $y$ change places. That was forgotten.")), (P2(q - h, p + k), "inside-sign"), (P2(q, p), "forgot-k", ("Энэ нь $y = f^{-1}(x)$ дээрх цэг. Шилжилт үлдсэн.", "That is the point on $y = f^{-1}(x)$. The shift is still to be done."))],
             (f"$f^{{-1}}$ дээр ${pt(q, p)}$. Дараа нь {side(h)[0]}, {up(k)[0]}: ${pt(q+h, p+k)}$.", f"On $f^{{-1}}$ it is ${pt(q, p)}$. Then {side(h)[1]}, {up(k)[1]}: ${pt(q+h, p+k)}$."),
             ("Эхлээд $y = f^{-1}(x)$ дээрх цэгийг олоорой.", "First find the point on $y = f^{-1}(x)$."), [f"Eq({q+h}-({h}), {q})", f"Eq({p}+({k}), {p+k})"])


WAVE = [(lambda t: .25 * (t - 2) ** 2, 0, 6, 4), (lambda t: max(t, 0) ** .5, 0, 4, 2), (lambda t: 8 / t, 2, 8, 2)]


@H.kind("figure", 4, [0, 1, 2])
def _(i):
    f, a, b, c = WAVE[i]
    w = b - a
    s = c * w
    top = [lambda t: f(t) + c]
    ends = [(a, round(f(a))), (b, round(f(b)))]
    return P(f"Доод муруй нь $y = f(x)$, дээд муруй нь $y = f(x) + {c}$, ${a} \\le x \\le {b}$. Хоёр муруй ба хоёр босоо хэрчмийн хооронд хашигдсан дүрсийн талбайг олоорой.", f"The lower curve is $y = f(x)$ and the upper one is $y = f(x) + {c}$, for ${a} \\le x \\le {b}$. Find the area of the shape between the two curves and the two vertical segments.",
             n(s), [(n(Q(s, 2)), "arith", ("Энэ нь гурвалжин биш. Хагаслах шаардлагагүй.", "This is not a triangle. No half is needed.")), (n(c + w), "arith", ("Өндөр ба өргөнийг нэмжээ.", "The height and the width were added.")), (n(2 * (c + w)), "arith", ("Энэ нь тэгш өнцөгтийн периметр.", "That is the perimeter of a rectangle."))],
             (f"Босоо зай хаана ч ${c}$. Дүрсийг нарийн босоо зурвасуудад хуваагаад доош буулгавал ${w} \\times {c}$ тэгш өнцөгт гарна. Талбай ${w} \\cdot {c} = {s}$.", f"The vertical distance is ${c}$ everywhere. Cut the shape into thin vertical strips and slide them down: they make a ${w} \\times {c}$ rectangle. The area is ${w} \\cdot {c} = {s}$."),
             ("Нарийн босоо зурвас бүрийн өндөр хэд вэ?", "How tall is every thin vertical strip?"), [f"Eq(integrate({c}, (x, {a}, {b})), {s})"],
             fig=gr(*curve(f, (a, b), (-1, 8)), *curve(lambda t: f(t) + c, (a, b), (-1, 8)), *[[(x, y), (x, y + c)] for x, y in ends], x=(-1, 9), y=(-1, 8), points=[q for x, y in ends for q in ((x, y), (x, y + c))]))


@H.kind("modelling", 4, [(20, 1), (30, 2), (25, 1)])
def _(v, d):
    r = Q(v, 10) + Q(d, 2)
    dc = lambda t: f"{float(t):g}"
    U = lambda t: (f"${dc(t)}$ с", f"${dc(t)}$ s")
    return P(f"Бөмбөгийг дээш шидэхэд $t$ секундийн дараа өндөр нь $h(t) = {v}t - 5t^2$ метр. Хоёр дахь бөмбөгийг ${d}$ секундийн дараа яг адилхан шидэв, өндөр нь $h(t - {d})$. Эхний бөмбөгийг шидсэнээс хойш хэдэн секундийн дараа хоёр бөмбөг агаарт ижил өндөрт байх вэ? Аравтын бутархайгаар бичиж болно.", f"A ball is thrown up and $t$ seconds later its height is $h(t) = {v}t - 5t^2$ metres. A second ball is thrown in the same way ${d}$ {'second' if d == 1 else 'seconds'} later, so its height is $h(t - {d})$. How many seconds after the first throw are the two balls at the same height in the air? A decimal answer is fine.",
             U(r), [(U(Q(v, 10)), "arith", ("Энэ нь эхний бөмбөг хамгийн өндөрт хүрэх хугацаа.", "That is when the first ball is highest.")), (U(Q(v, 10) + d), "arith", ("Энэ нь хоёр дахь бөмбөг хамгийн өндөрт хүрэх хугацаа.", "That is when the second ball is highest.")), (U(Q(v, 5)), "arith", ("Энэ нь эхний бөмбөг газарт унах хугацаа.", "That is when the first ball lands."))],
             (f"Парабол тэгш хэмтэй. Эхнийх $t = {dc(Q(v, 10))}$, хоёр дахь $t = {dc(Q(v, 10)+d)}$ үед оройдоо хүрнэ. Өндөр тэнцүү байх агшин яг дунд нь: $t = {dc(r)}$ с.", f"Each graph is a symmetric parabola. The first ball is highest at $t = {dc(Q(v, 10))}$ and the second at $t = {dc(Q(v, 10)+d)}$. They are level exactly midway: $t = {dc(r)}$ s."),
             (f"$h(t) = h(t - {d})$ тэгшитгэл бичих эсвэл хоёр параболын тэгш хэмийг ашиглаарай.", f"Write $h(t) = h(t - {d})$, or use the symmetry of the two parabolas."), [f"Eq({v}*{S(r)}-5*{S(r)}**2, {v}*({S(r)}-{d})-5*({S(r)}-{d})**2)", f"{S(r)} < {S(Q(v, 5))}"])


HALF = [(0, "x^2 - 4x", "x^2 + 4x", [("-x^2 + 4x", "mirror"), ("-x^2 - 4x", "mirror", ("Энэ нь сондгой функцийн дүрэм.", "That is the rule for an odd function.")), ("x^2 - 4x", "unchanged", ("$x$ сөрөг болоход $-4x$ гишүүний тэмдэг солигдоно.", "For negative $x$ the term $-4x$ changes sign."))], "x**2-4*x", "x**2+4*x"),
        (1, "x^2 - 6x", "-x^2 - 6x", [("x^2 + 6x", "mirror", ("Энэ нь тэгш функцийн дүрэм.", "That is the rule for an even function.")), ("-x^2 + 6x", "sign", ("$x$-ийн оронд $-x$ орлуулаагүй байна.", "$x$ was not replaced by $-x$.")), ("x^2 - 6x", "unchanged", ("Сондгой функцэд $x < 0$ үед өөр дүрэм гарна.", "For an odd function the rule is different when $x < 0$."))], "x**2-6*x", "-x**2-6*x"),
        (0, "\\sqrt{x} + 2", "\\sqrt{-x} + 2", [("-\\sqrt{x} + 2", "mirror", ("$x < 0$ үед $\\sqrt{x}$ утгагүй.", "$\\sqrt{x}$ does not exist for $x < 0$.")), ("-\\sqrt{-x} - 2", "mirror", ("Энэ нь сондгой функцийн дүрэм.", "That is the rule for an odd function.")), ("\\sqrt{x} + 2", "unchanged", ("$x < 0$ үед $\\sqrt{x}$ утгагүй.", "$\\sqrt{x}$ does not exist for $x < 0$."))], "sqrt(x)+2", "sqrt(-x)+2")]


@H.kind("reverse", 4, [0, 1, 2])
def _(i):
    odd, f, r, w, s, t = HALF[i]
    g = lambda q: f"$f(x) = {q}$"
    return P(f"$f$ нь {'сондгой' if odd else 'тэгш'} функц бөгөөд $x \\ge 0$ үед $f(x) = {f}$. $x < 0$ үед $f(x)$-ийн томьёог бичээрэй.", f"$f$ is an {'odd' if odd else 'even'} function, and $f(x) = {f}$ for $x \\ge 0$. Write the formula of $f(x)$ for $x < 0$.",
             g(r), [(g(q[0]), *q[1:]) for q in w],
             ((f"$x < 0$ бол $-x > 0$. $f(x) = -f(-x) = {r}$.", f"If $x < 0$, then $-x > 0$. $f(x) = -f(-x) = {r}$.") if odd else (f"$x < 0$ бол $-x > 0$. $f(x) = f(-x) = {r}$.", f"If $x < 0$, then $-x > 0$. $f(x) = f(-x) = {r}$.")),
             ("$x$ сөрөг бол $-x$ эерэг. Өгсөн томьёонд $-x$-ийг орлуулаарай.", "If $x$ is negative, $-x$ is positive. Put $-x$ into the given formula."), [f"Eq(expand({'-' if odd else ''}({s}).subs(x, -x)), {t})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Санаагаа өөрөө олох бодлого.", "Problems where you have to find the idea."),
         ("Функцийн тэмдэглэгээ, урвуу функц, давхар функцийг шинэ нөхцөлд хэрэглэх.", "Use notation, inverses and composition in a new situation."),
         ("Хэд хэдэн алхам хийгээд юу давтагдахыг ажиглаарай.", "Take a few steps and notice what repeats."))


@X.kind("reverse", 5, [(1, 2, 5), (1, -3, 4), (2, 6, 1)])
def _(p, q, c):
    f = F(f"kx + {c}", f"{co(p, 'x')} {sg(-q)}")
    return P(f"$f(x) = {f}$ функц өөрийн урвуу функцтэй тэнцүү: бүх боломжтой $x$-д $f^{{-1}}(x) = f(x)$. $k$-г олоорой.", f"The function $f(x) = {f}$ is its own inverse: $f^{{-1}}(x) = f(x)$ for every possible $x$. Find $k$.",
             n(q), [(n(-q), "sign"), (n(c), "arith", ("Хүртвэрийн сул гишүүн энд нөлөөлөхгүй.", "The constant in the numerator does not matter here.")), (n(1 if q != 1 else 0), "example", ("Урвуу функцийг $k$-гаар бичиж шалгаарай.", "Write the inverse in terms of $k$ and check.")), (n(-c), "arith")],
             (f"$x = {f.replace('x', 'y')}$ тэгшитгэлээс $y = {F(f'{co(q, chr(120))} + {c}', f'{co(p, chr(120))} - k')}$. Энэ нь $f(x)$-тэй давхцах ёстой тул $k = {q}$.", f"From $x = {f.replace('x', 'y')}$ we get $y = {F(f'{co(q, chr(120))} + {c}', f'{co(p, chr(120))} - k')}$. This must be the same as $f(x)$, so $k = {q}$."),
             ("Урвуу функцийг $k$-тэй нь олоод хоёр томьёог жишээрэй.", "Find the inverse with $k$ in it and compare the two formulas."), [f"Eq(simplify(({q}*(({q}*x+{c})/({p}*x-({q})))+{c})/({p}*(({q}*x+{c})/({p}*x-({q})))-({q}))), x)"])


@X.kind("multi-step", 5, [(2, 3, 6, 2), (3, 4, 12, 3), (2, -5, 9, 1)])
def _(m, a, b, x):
    al, be = Q(a, 1 - m), Q(b, 1 + m)
    r, r2 = al * x + be, -al * x + be
    s, s2 = a * x + b, -a * x + b
    return P(f"Бүх $x$-д $f(x) + {m}f(-x) = {lin(a, b)}$ бол {end(f'f({x})', x, 'acc')} олоорой.", f"For every $x$, $f(x) + {m}f(-x) = {lin(a, b)}$. Find $f({x})$.",
             n(r), [(n(Q(s, 1 + m)), "mirror", ("$f(-x) = f(x)$ гэж үзжээ. Функц тэгш гэж хэлээгүй.", "This takes $f(-x) = f(x)$, but nobody said that $f$ is even.")), (n(r2), "sign", (f"Энэ нь $f({-x})$.", f"That is $f({-x})$.")), (n(s), "arith", (f"Энэ нь бүтэн баруун тал, $f({x}) + {m}f({-x})$.", f"That is the whole right side, $f({x}) + {m}f({-x})$."))],
             (f"$x = {x}$: $f({x}) + {m}f({-x}) = {s}$. $x = {-x}$: $f({-x}) + {m}f({x}) = {s2}$. Хоёр дахийг {W(m, 'ins')} үржүүлж эхнийхийг хасвал ${m*m-1}f({x}) = {m*s2-s}$, $f({x}) = {r}$.", f"$x = {x}$: $f({x}) + {m}f({-x}) = {s}$. $x = {-x}$: $f({-x}) + {m}f({x}) = {s2}$. Multiply the second by ${m}$ and subtract the first: ${m*m-1}f({x}) = {m*s2-s}$, so $f({x}) = {r}$."),
             (f"$x = {x}$ ба {end(f'x = {-x}', x, 'acc')} орлуулж хоёр тэгшитгэл гаргаарай.", f"Put in $x = {x}$ and $x = {-x}$ to get two equations."), [f"Eq({r}+{m}*({r2}), {s})", f"Eq({r2}+{m}*({r}), {s2})"])


@X.kind("multi-step", 5, [(2, 2026), (3, 2027), (-1, 100)])
def _(a, N):
    c = [Q(a)]
    for _i in range(2):
        c.append(1 / (1 - c[-1]))
    assert 1 / (1 - c[2]) == c[0]
    r = N % 3
    names = {1: ("Эхлэх тоо руу бүрэн мөчлөгийн дараа л буцна. Үлдэгдлийг шалгаарай.", "It is back at the start only after whole cycles. Check the remainder.")}
    ot = [i for i in range(3) if i != r]
    return P(f"$f(x) = \\frac{{1}}{{1 - x}}$. ${a}$ тооноос эхлээд гарсан тоог $f$-д дахин дахин оруулна. Нийт ${N}$ удаа хийсний дараа ямар тоо гарах вэ?", f"$f(x) = \\frac{{1}}{{1 - x}}$. Start with ${a}$ and keep putting the result back into $f$. What number comes out after ${N}$ times in all?",
             n(c[r]), [(n(c[i]), "arith", names[1] if i == 0 else ("Мөчлөг $3$ алхамтай. Хуваахад гарах үлдэгдлийг дахин олоорой.", "The cycle has $3$ steps. Work out the remainder again.")) for i in ot] + [(n(Q(1, 1 - N)), "forward", (f"Энэ нь $f({N})$. ${N}$ бол давталтын тоо, оролт биш.", f"That is $f({N})$. But ${N}$ is the number of repeats, not the input."))],
             (f"${a} \\to {rat(c[1])} \\to {rat(c[2])} \\to {a}$: гурван алхам бүрийн дараа давтагдана. ${N} = 3 \\cdot {N//3} + {r}$ тул {'нэг' if r == 1 else 'хоёр'} алхам үлдэнэ: ${rat(c[r])}$.", f"${a} \\to {rat(c[1])} \\to {rat(c[2])} \\to {a}$: it repeats after every three steps. ${N} = 3 \\cdot {N//3} + {r}$, so {'one step is' if r == 1 else 'two steps are'} left: ${rat(c[r])}$."),
             ("Эхний дөрвөн алхмыг хийгээд үзээрэй.", "Take the first four steps."), [f"Eq(1/(1-({S(c[2])})), {S(c[0])})", f"Eq(1/(1-({S(c[0])})), {S(c[1])})", f"Eq(1/(1-({S(c[1])})), {S(c[2])})", f"Eq(Mod({N}, 3), {r})"])


PARTS = [A, B, C, D, E, F_, G, H, X]
