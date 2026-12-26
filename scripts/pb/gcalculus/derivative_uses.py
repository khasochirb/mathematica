# -*- coding: utf-8 -*-
"""Calculus · Applications of derivatives.

Skill: turn the value and the sign of f' and f'' into facts about a graph (a
tangent, a normal, where it rises, where it peaks, how it bends, how often it
meets a line) and use them to find the best size, speed or place.
What goes wrong: the graph of f' read as if it were f; a zero of f' taken for an
extreme point, or a corner forgotten; f'' = 0 taken for an inflection or for
"no extremum"; the sign of the normal's slope; a break in the graph overlooked
when roots or extreme points are counted.
Can do it: pass between f, f' and f'' from a picture, a table or a list of
properties, find a parameter from the number of solutions, and build and
settle a function of one variable from a story.
"""
import math

import sympy as sp

from bank_kit import WHY, P, Part, Q, S, ang, arc, circle, curve, dec, geo_fig, lin, note, par, plane, polygon, pt, rat, seg, sg, table
from graph_kit import two

UNIT, PREFIX = "applications-of-derivatives", "cal-du"
TITLE = ("Уламжлалын хэрэглээ", "Applications of Derivatives")
BLURB = ("Шүргэгч ба нормал шулуун, функцийн өсөлт ба бууралт, сэжигтэй цэг ба экстремум, хотгор ба гүдгэр, функц ба түүний уламжлалуудын графикийг хамтад нь унших, шийдийн тоо, хамгийн их, бага утгын бодлого.",
         "Tangent and normal lines, rise and fall, critical and extreme points, concavity, reading a function and its derivatives together, the number of solutions, and optimization.")
MASTERY = {
    "skill": ("$f'$ ба $f''$-ийн утга, тэмдгээр функцийн графикийг тайлбарлаж, шийдийн тоо, параметр, хамгийн их ба бага утгыг олно.",
              "Explain a graph through the value and the sign of $f'$ and $f''$, and find the number of solutions, parameters and greatest or least values."),
    "mistakes": [
        ("$f'$-ийн графикийг $f$-ийн график мэт унших.", "Reading the graph of $f'$ as if it were the graph of $f$."),
        ("$f'(x) = 0$ бүрийг экстремум гэж үзэх, эсвэл $f'$ оршин байхгүй цэгийг орхих.", "Taking every zero of $f'$ for an extremum, or leaving out the points where $f'$ does not exist."),
        ("$f''(c) = 0$ бол экстремум байхгүй гэж дүгнэх.", "Concluding from $f''(c) = 0$ that there is no extremum."),
        ("Нормалын налалтыг олохдоо тэмдгийг нь солихоо мартах.", "Forgetting to change the sign when finding the slope of a normal."),
        ("График тасардаг үед шийд, экстремумыг хэсэг бүр дээр тусад нь тоолохгүй байх.", "Not counting solutions and extreme points separately on each piece of a broken graph."),
    ],
    "canDo": ("График, хүснэгт, шинж чанараар өгсөн функцийн $f$, $f'$, $f''$-ийг хооронд нь холбож, өгүүлбэрээс нэг хувьсагчтай функц зохион хамгийн сайн утгыг баталгаатай олно.",
              "Link $f$, $f'$ and $f''$ for a function given by a graph, a table or its properties, and build a function of one variable from a story and prove its best value."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "sign": ("Нэг тэмдэг алдагджээ. Хариугаа буцааж орлуулж шалгаарай.", "A sign was lost. Put your answer back and check."),
    "opposite": ("Энэ бол уламжлал нь эсрэг тэмдэгтэй байх хэсэг. Завсраас нэг цэг авч шалгаарай.", "That is where the derivative has the opposite sign. Test one point of the interval."),
    "missing": ("Нэг хариуг орхижээ.", "One of the answers is missing."),
    "touch": ("Уламжлал тэг болсон ч тэмдгээ солиогүй цэгийг тоолжээ.", "This counts a point where the derivative is zero but does not change sign."),
    "x-not-value": ("Энэ бол $x$-ийн утга. Бодлого функцийн утгыг асуусан.", "That is the value of $x$. The question asks for the value of the function."),
    "max-min": ("Максимум ба минимумыг сольжээ. $f'$-ийн тэмдэг хэрхэн солигдохыг дахин хараарай.", "The maximum and the minimum are swapped. Look again at how the sign of $f'$ changes."),
    "example": ("Нэг хоёр энгийн функц дээр шалгаарай.", "Test it on one or two simple functions."),
    "read-as-f": ("$f'$-ийн графикийг $f$-ийн график мэт уншжээ.", "The graph of $f'$ was read as if it were the graph of $f$."),
    "half": ("Хоёр захын нөхцөлийн зөвхөн нэгийг авчээ.", "Only one of the two end conditions was used."),
})
X = sp.Symbol("x")
KIND = {"max": ("максимум", "maximum"), "min": ("минимум", "minimum")}


# --- helpers ----------------------------------------------------------------
def pol(c, v="x"):
    """Coefficients, highest power first, as a textbook prints them."""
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
    return sum((Q(a) * X ** (len(c) - 1 - i) for i, a in enumerate(c)), sp.Integer(0))


def ss(e):
    """An expression in x as a check string, its fractions kept exact."""
    return "(" + sp.sstr(sp.sympify(e), sympy_integers=True) + ")"


def L(m, b):
    return f"$y = {lin(m, b)}$"


def xs(*v):
    """x = a, x = b in one answer."""
    return "$" + ",\\ ".join(f"x = {rat(a)}" for a in v) + "$"


def I(a, b, v="x", s="<"):
    return f"${rat(a)} {s} {v} {s} {rat(b)}$"


def n(v):
    return f"${rat(v)}$"


def pr(a, b):
    return f"$({rat(a)},\\ {rat(b)})$"


def xm(a):
    """x - a as a factor: x alone when a is zero, otherwise in brackets."""
    return "x" if a == 0 else f"(x {sg(-Q(a))})"


def fig(f, x=(-6, 6), y=(-6, 6), dom=None, **kw):
    return plane(x=x, y=y, paths=curve(f, dom or x, y), **kw)


def lam(e):
    return sp.lambdify(X, e, "math")


def crosses(f, a, b, N=20011):
    """How many times f changes sign between a and b, on a grid that misses the round numbers."""
    v = [f(a + (b - a) * (i + .37) / N) for i in range(N)]
    return sum(1 for p, q in zip(v, v[1:]) if p * q < 0)


def odd_roots(e):
    """How many real zeros of a polynomial change its sign."""
    return sum(1 for _, m in sp.Poly(sp.expand(e), X).real_roots(multiple=False) if m % 2)


def spline(k):
    """A graph through knots (x, y, slope on the left, slope on the right), smooth between them."""
    def f(t):
        for (a, u, _, s), (b, v, r, _) in zip(k, k[1:]):
            if a <= t <= b:
                h = b - a
                z = (t - a) / h
                return u * (2*z**3 - 3*z**2 + 1) + h*s*(z**3 - 2*z**2 + z) + v * (3*z**2 - 2*z**3) + h*r*(z**3 - z**2)
        return None
    return f


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Шүргэгч ба нормал шулуун", "Tangent and normal lines"),
         ("Шүргэгч нь $(a,\\ f(a))$ цэгийг дайрна, налалт нь $f'(a)$. Нормал нь тэр цэг дээр шүргэгчид перпендикуляр.", "The tangent passes through $(a,\\ f(a))$ with slope $f'(a)$. The normal is perpendicular to it at that point."),
         ("Шүргэгч, нормалыг хүснэгт, график, шинж чанараас олж утгыг нь тайлбарлах.", "Find tangents and normals from tables, graphs and properties, and say what they mean."),
         ("Шүргэгч: $y - f(a) = f'(a)(x - a)$. Нормалын налалт: $-\\frac{1}{f'(a)}$.", "Tangent: $y - f(a) = f'(a)(x - a)$. Slope of the normal: $-\\frac{1}{f'(a)}$."))


@A.kind("figure", 1, [((3, 8, 6, 5), (2, 3, 2, 4), 3), ((5, 4, 9, 8), (-1, 2, 1, 3), 2), ((2, -6, 7, -8), (3, 1, 2, -2), 4)])
def _(f, d, r):
    assert [a for a in range(1, 5) if f[a - 1] == a * d[a - 1]] == [r]
    t = table(["$x$", "$1$", "$2$", "$3$", "$4$"], [["$f(x)$", *map(n, f)], ["$f'(x)$", *map(n, d)]])
    oth = [a for a in range(1, 5) if a != r]
    y0 = {a: f[a - 1] - a * d[a - 1] for a in oth}
    return P(f"Хүснэгтийн дөрвөн цэгт $y = f(x)$ функцийн графикт шүргэгч татжээ. Тэдгээрийн яг нэг нь координатын эхийг дайрна. Тэр шүргэлтийн цэгийн $x$-ийг олоорой.{t}", f"Tangents are drawn to the graph of $y = f(x)$ at the four points of the table. Exactly one of them passes through the origin. Find the $x$ of that point of tangency.{t}",
             n(r), [(n(a), "arith", (f"$x = {a}$ үед шүргэгч $y$ тэнхлэгийг ${y0[a]}$ өндөрт огтолно.", f"The tangent at $x = {a}$ meets the $y$-axis at height ${y0[a]}$.")) for a in oth],
             (f"$x = a$ дээрх шүргэгч координатын эхийг дайрах нөхцөл: $f(a) = a \\cdot f'(a)$. $x = {r}$ үед ${f[r-1]} = {r} \\cdot {par(d[r-1])}$. Бусад гурван цэгт энэ тэнцэтгэл биелэхгүй.", f"The tangent at $x = a$ passes through the origin when $f(a) = a \\cdot f'(a)$. At $x = {r}$, ${f[r-1]} = {r} \\cdot {par(d[r-1])}$. The other three points do not satisfy this."),
             ("Координатын эх ба шүргэлтийн цэгийг холбосон шулууны налалт ямар байх ёстой вэ?", "What must be the slope of the line from the origin to the point of tangency?"),
             [f"Eq({f[r-1]}, {r}*({d[r-1]}))"] + [f"Ne({f[a-1]}, {a}*({d[a-1]}))" for a in oth])


@A.kind("figure", 2, [(1, 2, 2, "x^2", X**2), (-2, 3, 1, "x^3", X**3), (2, -3, 2, "\\frac{4}{x}", 4/X)])
def _(m, b, a, t, e):
    d, v, y = sp.diff(e, X).subs(X, a), e.subs(X, a), m*a + b
    M, B = m + d, y + v - (m + d)*a
    return P(f"Зурагт $y = f(x)$ функцийн графикт $A$ цэгт татсан шүргэгчийг үзүүлжээ. Функцийн графикийг зураагүй. $g(x) = f(x) + {t}$ функцийн графикт $x = {a}$ абсцисстай цэгт татсан шүргэгчийн тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"The figure shows the tangent to the graph of $y = f(x)$ at the point $A$. The graph itself is not drawn. Write the equation of the tangent to the graph of $g(x) = f(x) + {t}$ at the point where $x = {a}$, in the form $y = mx + b$.",
             L(M, B), [(L(m, y + v - m*a), "arith", (f"Налалт бас өөрчлөгдөнө. ${t}$ гишүүний уламжлалыг нэмээгүй байна.", f"The slope changes too. The derivative of ${t}$ was not added.")),
                       (L(M, y - M*a), "arith", (f"$A$ цэг $g$-ийн график дээр биш. $g({a})$ утгыг бодоорой.", f"$A$ is not on the graph of $g$. Work out $g({a})$.")),
                       (L(d, v - d*a), "arith", (f"Энэ бол зөвхөн $y = {t}$ муруйн шүргэгч.", f"That is the tangent to $y = {t}$ alone."))],
             (f"Зургаас $f({a}) = {y}$, $f'({a}) = {m}$. Иймд $g({a}) = {y} {sg(v)} = {rat(y+v)}$, $g'({a}) = {m} {sg(d)} = {rat(M)}$. Шүргэгч: $y = {lin(M, B)}$.", f"From the figure $f({a}) = {y}$ and $f'({a}) = {m}$. So $g({a}) = {y} {sg(v)} = {rat(y+v)}$ and $g'({a}) = {m} {sg(d)} = {rat(M)}$. The tangent is $y = {lin(M, B)}$."),
             (f"Зургаас $f({a})$ ба $f'({a})$ хоёуланг уншиж болно.", f"Both $f({a})$ and $f'({a})$ can be read from the figure."),
             [f"Eq({y}+({S(v)}), {S(M)}*{a}+({S(B)}))", f"Eq({m}+diff({ss(e)}, x).subs(x, {a}), {S(M)})"],
             fig=plane(lines=[(m, b)], points=[(a, y, "A")]))


@A.kind("reverse", 2, [("even", 3, 2, -1), ("odd", 2, 5, -4), ("even", -1, -3, 2)])
def _(k, a, m, b):
    ev = k == "even"
    t = "f(-x) = f(x)" if ev else "f(-x) = -f(x)"
    M, B = (-m, b) if ev else (m, -b)
    f0 = m*a + b
    f1 = f0 if ev else -f0
    # a function that really has this symmetry and this tangent
    if ev:
        e = sp.expand(Q(m, 2*a)*X**2 + f0 - Q(m*a, 2))
    else:
        p = Q(m*a - f0, 2*a**3)
        e = sp.expand(p*X**3 + (Q(f0, a) - p*a*a)*X)
    assert e.subs(X, a) == f0 and sp.diff(e, X).subs(X, a) == m
    side = ("$y$ тэнхлэгийн хувьд", "symmetric about the $y$-axis") if ev else ("координатын эхийн хувьд", "symmetric about the origin")
    return P(f"Бүх $x$-д ${t}$. $y = f(x)$ функцийн графикт $x = {a}$ абсцисстай цэгт татсан шүргэгч нь $y = {lin(m, b)}$. $x = {-a}$ абсцисстай цэгт татсан шүргэгчийн тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"For every $x$, ${t}$. The tangent to the graph of $y = f(x)$ at $x = {a}$ is $y = {lin(m, b)}$. Write the equation of the tangent at $x = {-a}$ in the form $y = mx + b$.",
             L(M, B), [(L(m, -b) if ev else L(-m, b), "sign", (f"Өөр тэгш хэм хэрэглэжээ. Энэ график {side[0]} тэгш хэмтэй.", f"Another symmetry was used. This graph is {side[1]}.")), (L(m, b), "example", ("Энэ бол өгөгдсөн шүргэгч өөрөө. Нөгөө цэгт татсан шүргэгчийг асуусан.", "That is the given tangent itself. The tangent at the other point is asked for.")), (L(-m, -b), "sign", ("Налалт ба сул гишүүн хоёулангийнх нь тэмдгийг сольжээ. Нэг нь хэвээр үлдэнэ.", "Both the slope and the constant changed sign. One of them stays."))],
             (f"График {side[0]} тэгш хэмтэй тул хоёр шүргэгч бас тийм тэгш хэмтэй. $f({-a}) = {f1}$, $f'({-a}) = {M}$, иймд $y = {lin(M, B)}$.", f"The graph is {side[1]}, and so are the two tangents to each other. $f({-a}) = {f1}$ and $f'({-a}) = {M}$, so $y = {lin(M, B)}$."),
             ("График ямар тэгш хэмтэй вэ? Хоёр шүргэгч ч мөн тийм тэгш хэмтэй байна.", "What symmetry has the graph? The two tangents have the same symmetry."),
             [f"Eq({M}*({-a})+({B}), {f1})", f"Eq(diff({ss(e)}, x).subs(x, {-a}), {M})", f"Eq({ss(e)}.subs(x, {-a}), {f1})"])


@A.kind("reverse", 3, [("x^2", "k\\ln x", X**2, sp.log(X), Q(-1, 2), "2x", "\\frac{k}{x}", "2k"), ("x^3", "\\frac{k}{x}", X**3, 1/X, Q(1, 3), "3x^2", "\\left(-\\frac{k}{x^2}\\right)", "-3k"), ("e^{2x}", "ke^{-2x}", sp.exp(2*X), sp.exp(-2*X), Q(1, 4), "2e^{2x}", "\\left(-2ke^{-2x}\\right)", "-4k")])
def _(f, g, ef, eg, k, df, dg, pk):
    assert sp.simplify(sp.diff(ef, X)*sp.diff(k*eg, X)) == -1
    return P(f"$x > 0$ байх бүх $x$-ийн хувьд $y = {f}$ ба $y = {g}$ муруйн ижил $x$ абсцисстай цэгүүдэд татсан хоёр шүргэгч перпендикуляр. $k$-г олоорой.", f"For every $x$ with $x > 0$ the tangents to the curves $y = {f}$ and $y = {g}$ at the two points with that $x$ are perpendicular. Find $k$.",
             n(k), [(n(-k), "sign", ("Перпендикуляр шулуунуудын налалтын үржвэр $-1$, харин $1$ биш.", "The slopes of perpendicular lines multiply to $-1$, not to $1$.")), (n(1/k), "arith", ("$k$-г олохдоо хуваах үйлдлийг эсрэгээр хийжээ.", "The division for $k$ was done the wrong way round.")), (n(-1/k), "arith", ("$-1$-ийг $k$-ийн коэффициентэд хуваах ёстой.", "Divide $-1$ by the coefficient of $k$."))],
             (f"Налалтуудын үржвэр: ${df} \\cdot {dg} = {pk}$. $x$ хураагдана. ${pk} = -1$, эндээс $k = {rat(k)}$.", f"The product of the slopes is ${df} \\cdot {dg} = {pk}$. The $x$ cancels. ${pk} = -1$, so $k = {rat(k)}$."),
             ("Перпендикуляр хоёр шулууны налалтын үржвэр хэд вэ?", "What is the product of the slopes of two perpendicular lines?"),
             [f"Eq(simplify(diff({ss(ef)}, x)*diff(({S(k)})*{ss(eg)}, x)), -1)"])


@A.kind("modelling", 2, [(2, 30, 14), (1, 40, 10), (3, 24, 10)])
def _(c, T, a):
    v, d = c*(T-a)**2, 2*c*(T-a)
    r = Q(v, d)
    assert r.q == 1
    M = lambda q: (f"${rat(q)}$ минут", f"${rat(q)}$ minutes")
    cc = "" if c == 1 else c
    return P(f"Савны ёроолын цоргоор ус гоожно. $t$ минутын дараа саванд $V(t) = {cc}({T} - t)^2$ литр ус үлдэнэ, $0 \\le t \\le {T}$. Хэрэв $t = {a}$ үеэс хойш ус тэр агшны хурдаараа жигд гоожсон бол сав түүнээс хойш хэдэн минутын дараа хоосрох байсан бэ?", f"Water runs out of a tap at the bottom of a tank. After $t$ minutes $V(t) = {cc}({T} - t)^2$ litres are left, $0 \\le t \\le {T}$. If from $t = {a}$ on the water had kept running at the rate of that moment, after how many more minutes would the tank have been empty?",
             M(r), [(M(T - a), "example", ("Энэ бол бодит хугацаа. Бодит урсгал улам удааширдаг, харин энд хурд тогтмол гэж үзнэ.", "That is the real time. The real flow slows down, but here the rate is kept constant.")), (M(a + r), "arith", ("Энэ бол эхнээс нь тоолсон хугацаа. Тэр агшнаас хойшхийг асуусан.", "That is counted from the start. The time after that moment is asked for.")), (M(Q(c*T*T, d)), "arith", (f"Эхний усны хэмжээг биш, $V({a})$ утгыг хуваана.", f"Divide $V({a})$, not the amount at the start."))],
             (f"$V({a}) = {v}$, $V'(t) = -{2*c}({T} - t)$ тул $V'({a}) = -{d}$ л/мин. Тогтмол хурдтай бол ${v} : {d} = {r}$ минут. График дээр энэ бол шүргэгч $t$ тэнхлэгийг огтлох хүртэлх зай.", f"$V({a}) = {v}$ and $V'(t) = -{2*c}({T} - t)$, so $V'({a}) = -{d}$ L/min. At a constant rate this takes ${v} : {d} = {r}$ minutes. On the graph it is the distance to where the tangent meets the $t$-axis."),
             ("Тэр агшинд хэдэн литр ус байсан, минутад хэдэн литрээр багасаж байсан бэ?", "How many litres were there at that moment, and by how many litres a minute were they falling?"),
             [f"Eq(-{ss(c*(T-X)**2)}.subs(x, {a})/diff({ss(c*(T-X)**2)}, x).subs(x, {a}), {r})"])


@A.kind("reverse", 3, [(12, 9), (10, 8), (9, 6)])
def _(a, c):
    k = Q(a, a - c)
    assert k.q == 1 and k > 1
    slip = (f"$\\frac{{{a}}}{{n}} = {a} - {c}$ байх ёстой. Энэ $n$-ийг орлуулж шалгаарай.", f"We need $\\frac{{{a}}}{{n}} = {a} - {c}$. Put this $n$ in and check.")
    return P(f"$n$ натурал тоо. $y = x^n$ функцийн графикт $x = {a}$ абсцисстай цэгт татсан шүргэгч $x$ тэнхлэгийг $x = {c}$ цэгт огтолно. $n$-ийг олоорой.", f"Let $n$ be a natural number. The tangent to the graph of $y = x^n$ at $x = {a}$ meets the $x$-axis at $x = {c}$. Find $n$.",
             n(k), [(n(v), "arith", slip) for v in (a - c, k - 1, k + 1, k + 2) if v != k],
             (f"Шүргэгч: $y - {a}^n = n \\cdot {a}^{{n-1}}(x - {a})$. $y = 0$ үед $x = {a} - \\frac{{{a}}}{{n}}$. Иймд $\\frac{{{a}}}{{n}} = {a} - {c} = {a-c}$, $n = {k}$.", f"The tangent is $y - {a}^n = n \\cdot {a}^{{n-1}}(x - {a})$. At $y = 0$, $x = {a} - \\frac{{{a}}}{{n}}$. So $\\frac{{{a}}}{{n}} = {a} - {c} = {a-c}$ and $n = {k}$."),
             (f"Шүргэгчийн тэгшитгэлд $y = 0$ гэж орлуулаад ${a}^{{n-1}}$ тоонд хураагаарай.", f"Put $y = 0$ into the equation of the tangent and divide by ${a}^{{n-1}}$."),
             [f"Eq({a} - Rational({a}**{k}, {k}*{a}**({k}-1)), {c})"])


@A.kind("figure", 3, [((X**3 - 12*X)/16 + 2, "-\\frac{1}{2}x + 1", 2, Q(-1, 2), 3, (-4, Q(9, 2))), (X**2/2 - 1, "-x + 4", 1, -1, 2, (-Q(7, 2), Q(7, 2))), (-(X**3 - 12*X)/8 - 1, "\\frac{1}{3}x - 2", -3, Q(1, 3), 2, (-Q(9, 2), Q(9, 2)))])
def _(e, line, s, m, r, dom):
    num = lambda v: len({t for t in sp.Poly(e - v, X).real_roots() if dom[0] < t < dom[1]})
    w = num(m)
    assert num(s) == r and w != r
    pool = [(n(w), "sign", (f"$f'(x) = {rat(m)}$ байх цэгүүдийг тоолжээ. ${rat(m)}$ нь нормалын налалт.", f"This counts the points with $f'(x) = {rat(m)}$. But ${rat(m)}$ is the slope of the normal."))]
    pool += [(n(j), "arith", (f"График $y = {s}$ шулуунтай хэдэн удаа уулзахыг дахин тоолоорой.", f"Count again how often the graph meets the line $y = {s}$.")) for j in (0, 4, 5) if j not in (r, w)]
    return P(f"Зурагт $y = f'(x)$ функцийн графикийг бүтнээр нь өгөв. $y = f(x)$ функцийн графикийн хэдэн цэгт татсан нормал $y = {line}$ шулуунтай параллел вэ?", f"The figure shows the whole graph of $y = f'(x)$. At how many points of the graph of $y = f(x)$ is the normal parallel to the line $y = {line}$?",
             n(r), pool, (f"Нормалын налалт ${rat(m)}$ бол шүргэгчийн налалт ${s}$. $f'(x) = {s}$ байх $x$ зураг дээр ${r}$ байна.", f"If the normal has slope ${rat(m)}$, the tangent has slope ${s}$. The figure shows ${r}$ values of $x$ with $f'(x) = {s}$."),
             ("Нормалын налалтаас шүргэгчийн налалтыг олоод графикаас хайгаарай.", "Find the slope of the tangent from the slope of the normal, then look for it on the graph."),
             [f"Eq({S(m)}*({s}), -1)", f"Eq(Poly({ss(sp.expand(e-s))}, x).count_roots({S(dom[0])}, {S(dom[1])}), {r})"],
             fig=fig(lam(e), dom=tuple(map(float, dom))))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Функцийн өсөлт ба бууралт", "Rise and fall"),
         ("$f' > 0$ байх завсарт $f$ өснө, $f' < 0$ байх завсарт буурна.", "Where $f' > 0$ the function rises, and where $f' < 0$ it falls."),
         ("Өсөх, буурах завсрыг $f'$-ийн тэмдгээр олж, утгуудыг жиших.", "Find where a function rises and falls from the sign of $f'$, and compare values."),
         ("Давхар функцийн уламжлал: $(g(f(x)))' = g'(f(x)) \\cdot f'(x)$. Үржигдэхүүн бүрийн тэмдгийг хараарай.", "For a composition $(g(f(x)))' = g'(f(x)) \\cdot f'(x)$. Look at the sign of each factor."))


@B.kind("direct", 1, [("f(x + 3) - 2", 1, 4, -2, 1, 4, 7), ("f(x - 2) + 5", -3, 2, -1, 4, -5, 0), ("f(2x)", -6, 4, -3, 2, -12, 8)])
def _(t, p, q, a, b, c, d):
    e = X**3/3 - Q(p+q, 2)*X**2 + p*q*X
    g = sp.expand({1: e.subs(X, X+3) - 2, -3: e.subs(X, X-2) + 5, -6: e.subs(X, 2*X)}[p])
    assert set(sp.solve(sp.diff(g, X), X)) == {a, b}
    ins, two_ = t[2:t.index(")")], t == "f(2x)"
    return P(f"$f(x)$ функц ${p} < x < {q}$ завсарт буурч, түүнээс гадна өснө. $g(x) = {t}$ функц буурах завсрыг давхар тэнцэтгэл бишээр бичээрэй.", f"The function $f(x)$ falls on ${p} < x < {q}$ and rises outside it. Write the interval on which $g(x) = {t}$ falls as a double inequality.",
             I(a, b), [(I(c, d), "sign", (f"Эсрэг үйлдэл хийжээ. ${p} < x < {q}$ завсарт ${ins}$ илэрхийлэл өөрөө орох ёстой.", f"The opposite operation was used. It is ${ins}$ that must lie in the interval ${p} < x < {q}$.")), (I(p, q), "example", (f"Энэ бол $f$-ийн буурах завсар. $g$-д $f$-ийн оролт нь ${ins}$.", f"That is where $f$ falls. In $g$ the input of $f$ is ${ins}$.")), (I(a - 1, b + 1), "arith")],
             (f"$f$ буурахын тулд түүний оролт ${p} < {ins} < {q}$ байна. Эндээс ${rat(a)} < x < {rat(b)}$." + ("" if two_ else " Гадна талын тогтмол тоо өсөлт, бууралтад нөлөөлөхгүй."), f"For $f$ to fall its input must satisfy ${p} < {ins} < {q}$, so ${rat(a)} < x < {rat(b)}$." + ("" if two_ else " The constant added outside does not change rise and fall.")),
             ("$f$-ийн оролт ямар завсарт байвал $f$ буурах вэ?", "In what interval must the input of $f$ lie for $f$ to fall?"),
             [f"diff({ss(g)}, x).subs(x, {S(Q(a+b, 2))}) < 0", f"Eq(diff({ss(g)}, x).subs(x, {a}), 0)", f"Eq(diff({ss(g)}, x).subs(x, {b}), 0)"])


@B.kind("figure", 2, [("\\frac{1}{f(x)}", "inc", (X**3 - 12*X)/8 + 3, (-4, 4), -2, 2, (1, 5), "-\\frac{f'(x)}{(f(x))^2}", lambda u: 1/u),
                      ("e^{-f(x)}", "dec", -((X-1)**3 - 12*(X-1))/8 + 3, (-3, 5), -1, 3, (1, 5), "-e^{-f(x)} \\cdot f'(x)", lambda u: sp.exp(-u)),
                      ("\\ln f(x)", "dec", ((X+1)**3 - 12*(X+1))/8 + 4, (-5, 3), -3, 1, (2, 6), "\\frac{f'(x)}{f(x)}", sp.log)])
def _(g, w, e, dom, a, b, yy, dg, G):
    f = lam(e)
    assert {f(a), f(b)} == set(map(float, yy)) and min(f(dom[0] + (dom[1]-dom[0])*i/200) for i in range(201)) > 0
    seq = [lam(G(e))(a + (b-a)*i/50) for i in range(51)]
    assert all((q > p) == (w == "inc") for p, q in zip(seq, seq[1:]))
    W1 = ("өсөх", "rises", "өснө") if w == "inc" else ("буурах", "falls", "буурна")
    fr = ("буурах", "falls") if f(a) > f(b) else ("өсөх", "rises")
    return P(f"Зурагт $y = f(x)$ функцийн графикийг бүтнээр нь өгөв. $g(x) = {g}$ функц {W1[0]} завсрыг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the whole graph of $y = f(x)$. Write the interval on which $g(x) = {g}$ {W1[1]} as a double inequality.",
             I(a, b), [(f"${dom[0]} < x < {a}$, ${b} < x < {dom[1]}$", "opposite", ("Гадна талын функц өсөлт, бууралтыг эсрэгээр нь болгох уу, хэвээр үлдээх үү гэдгийг хараарай.", "Check whether the outer function reverses rise and fall or keeps them.")), (I(*yy), "example", ("Эдгээр тоо $y$ тэнхлэгийнх. Завсрыг $x$ тэнхлэг дээр уншина.", "Those numbers are on the $y$-axis. The interval is read on the $x$-axis.")), (I(*dom), "example", ("Энэ бол тодорхойлогдох муж бүтнээрээ. Тэнд $f'$-ийн тэмдэг хоёр удаа солигдоно.", "That is the whole domain. The sign of $f'$ changes twice there."))],
             (f"$g'(x) = {dg}$. Үүний тэмдгийг $f'(x)$ шийднэ. $g$ нь $f$ {fr[0]} завсарт, өөрөөр хэлбэл ${a} < x < {b}$ үед {W1[2]}.", f"$g'(x) = {dg}$, and its sign is decided by $f'(x)$. So $g$ {W1[1]} where $f$ {fr[1]}, that is for ${a} < x < {b}$."),
             ("$g'(x)$-ийг давхар функцийн дүрмээр бичээд тэмдгийг нь хараарай.", "Write $g'(x)$ with the chain rule and look at its sign."),
             [f"diff({ss(G(e))}, x).subs(x, {S(Q(a+b, 2))}) {'>' if w == 'inc' else '<'} 0", f"Eq(diff({ss(sp.expand(e))}, x).subs(x, {a}), 0)", f"Eq(diff({ss(sp.expand(e))}, x).subs(x, {b}), 0)"],
             fig=fig(f, x=(-6, 6), y=(-1, 8), dom=dom))


@B.kind("figure", 2, [(6/(X+1), (1, 2, 5), 1), (-6/(X+1), (1, 2, 5), -1), ((X-3)**2/2, (1, 3, 5), 1)])
def _(e, p, s):
    c = lambda o: "$" + " < ".join(f"f({t})" for t in o) + "$"
    right, zero = (p if s > 0 else p[::-1]), p[1] == 3
    if zero:
        wr = [("$f(3) < f(1) = f(5)$", "read-as-f"), (c((3, 1, 5)), "arith", ("$x = 3$ дээр $f' = 0$ боловч хоёр талд нь $f' > 0$. Тэнд минимум байхгүй.", "At $x = 3$ we have $f' = 0$, but $f' > 0$ on both sides. There is no minimum there.")), (c((5, 3, 1)), "sign", ("Ийм дараалал $f' < 0$ үед гарна. Зурагт $f'$ сөрөг байгаа эсэхийг шалгаарай.", "This order would need $f' < 0$. Check whether $f'$ is negative in the figure."))]
    else:
        same = ("$f'$-ийн тэмдэг зурагт нэг ч удаа солигдохгүй байгааг хараарай.", "Notice that the sign of $f'$ never changes in the figure.")
        wr = [(c(right[::-1]), "read-as-f"), (c((p[1], p[0], p[2])), "arith", same), (c((p[0], p[2], p[1])), "arith", same)]
    F_ = sp.integrate(e, X)
    v = [float(F_.subs(X, t)) for t in right]
    assert v[0] < v[1] < v[2]
    mn = f"График {'$x = 3$ цэгээс бусад газар ' if zero else ''}$x$ тэнхлэгээс {'дээш' if s > 0 else 'доош'} оршино, өөрөөр хэлбэл $f'(x) {'>' if s > 0 else '<'} 0$. Тиймээс $f$ {'өснө' if s > 0 else 'буурна'}: {c(right)}."
    en = f"The graph lies {'above' if s > 0 else 'below'} the $x$-axis{' except at $x = 3$' if zero else ''}, so $f'(x) {'>' if s > 0 else '<'} 0$. Therefore $f$ {'rises' if s > 0 else 'falls'}: {c(right)}."
    return P(f"Зурагт $f$ функцийн биш, түүний уламжлал $y = f'(x)$-ийн график байна. $f({p[0]})$, $f({p[1]})$, $f({p[2]})$ утгуудыг багаас нь их рүү $<$ тэмдгээр холбож бичээрэй.", f"The figure shows the graph of the derivative $y = f'(x)$, not of $f$. Write $f({p[0]})$, $f({p[1]})$, $f({p[2]})$ from least to greatest, joined by $<$.",
             c(right), wr, (mn, en), ("$f'$-ийн өндөр биш, тэмдэг нь $f$-ийн өсөлт, бууралтыг шийднэ.", "The sign of $f'$, not its height, decides whether $f$ rises."),
             [f"{ss(F_)}.subs(x, {a}) < {ss(F_)}.subs(x, {b})" for a, b in zip(right, right[1:])],
             fig=fig(lam(e), x=(-1, 7), y=(-7, 7), dom=(0, 6.5)))


@B.kind("compare", 3, [(("2", "3", "5"), (5, 2, 3), ("$4 < 5$ тул $f(5) < f(4) = f(2)$. $3 < 4$ тул $f(3) > f(4) = f(2)$.", "As $4 < 5$, $f(5) < f(4) = f(2)$. As $3 < 4$, $f(3) > f(4) = f(2)$.")),
                       (("2", "e", "6"), (6, 2, sp.E), ("$4 < 6$ тул $f(6) < f(4) = f(2)$. $f(e)$ хамгийн их утга.", "As $4 < 6$, $f(6) < f(4) = f(2)$. The greatest value is $f(e)$.")),
                       (("\\sqrt{2}", "3", "4"), (sp.sqrt(2), 4, 3), ("$\\sqrt{2} < 2 < e$ тул $f(\\sqrt{2}) < f(2) = f(4)$. $e < 3 < 4$ тул $f(3) > f(4)$.", "As $\\sqrt{2} < 2 < e$, $f(\\sqrt{2}) < f(2) = f(4)$. As $e < 3 < 4$, $f(3) > f(4)$."))])
def _(t, o, why):
    nm = lambda v: "\\sqrt{2}" if v == sp.sqrt(2) else "e" if v == sp.E else str(v)
    c = lambda q: "$" + " < ".join(f"f({nm(v)})" for v in q) + "$"
    g = lambda v: float(sp.log(v)/v)
    assert g(o[0]) < g(o[1]) < g(o[2])
    st = sorted(o, key=float)
    return P(f"$f(x) = \\frac{{\\ln x}}{{x}}$, $x > 0$. $f(2) = f(4)$ болохыг ашиглаад $f({t[0]})$, $f({t[1]})$, $f({t[2]})$ утгуудыг багаас нь их рүү $<$ тэмдгээр холбож бичээрэй. $e \\approx 2.72$.", f"Let $f(x) = \\frac{{\\ln x}}{{x}}$, $x > 0$. Use the fact that $f(2) = f(4)$ to write $f({t[0]})$, $f({t[1]})$, $f({t[2]})$ from least to greatest, joined by $<$. Here $e \\approx 2.72$.",
             c(o), [(c(st), "example", ("$f$ бүх $x > 0$ дээр өсдөггүй. $f'(x) = 0$ байх цэгийг олоорой.", "$f$ does not rise for every $x > 0$. Find where $f'(x) = 0$.")), (c(st[::-1]), "example", ("$f$ бүх $x > 0$ дээр буурдаггүй. $f'(x) = 0$ байх цэгийг олоорой.", "$f$ does not fall for every $x > 0$. Find where $f'(x) = 0$.")), (c((o[1], o[0], o[2])), "arith", ("$f(2) = f(4)$ гэдгийг ашиглаад $e$-ийн нэг талд байгаа утгуудыг жишээрэй.", "Use $f(2) = f(4)$ to compare values on the same side of $e$.")), (c(o[::-1]), "sign", ("Тэнцэтгэл бишийн чиглэлийг эсрэгээр авчээ.", "The inequalities point the wrong way."))],
             (f"$f'(x) = \\frac{{1 - \\ln x}}{{x^2}}$ тул $f$ нь $0 < x < e$ үед өсөж, $x > e$ үед буурна. {why[0]} Иймд {c(o)}.", f"$f'(x) = \\frac{{1 - \\ln x}}{{x^2}}$, so $f$ rises for $0 < x < e$ and falls for $x > e$. {why[1]} So {c(o)}."),
             ("Эхлээд $f'(x)$-ийн тэмдгийг олоорой. $f(2)$ утгыг $f(4)$ утгаар сольж болно.", "Find the sign of $f'(x)$ first. You may use $f(4)$ in place of $f(2)$."),
             [f"log({a})/({a}) < log({b})/({b})" for a, b in zip(o, o[1:])] + ["Eq(expand_log(log(4)/4, force=True), log(2)/2)"])


@B.kind("modelling", 2, [(10, 40, 3, 5, 16), (20, 90, 2, 4, 12), (5, 100, -6, -2, 15)])
def _(a, v, lo, hi, b):
    d = b - a
    rng = lambda u, w: "${} \\le V({}) \\le {}$".format(*(lambda s: (s[0], b, s[1]))(sorted((u, w))))
    p, q = sorted((v + lo*d, v + hi*d))
    m = abs(d)
    back = d < 0
    return P(f"Саванд $t$ минут болоход $V(t)$ литр ус байв. $V({a}) = {v}$ бөгөөд ажиглалтын бүх хугацаанд ${lo} \\le V'(t) \\le {hi}$ л/мин байсан. $V({b})$-ийн авч болох бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"At $t$ minutes a tank held $V(t)$ litres of water. $V({a}) = {v}$, and ${lo} \\le V'(t) \\le {hi}$ L/min during the whole time of observation. Write all possible values of $V({b})$ as a double inequality.",
             rng(p, q), [(rng(v - lo*d, v - hi*d), "sign", ("Ус нэмэгдсэн үү, багассан уу, хугацаа урагш уу, хойш уу гэдгийг дахин хараарай.", "Look again at whether the water grew or fell, and whether time runs forwards or backwards.")), (rng(v + lo, v + hi), "arith", ("Өөрчлөлтийг ганц минутаар тооцжээ.", "Only one minute of change was used.")), (rng(lo*b, hi*b), "arith", (f"$V({a}) = {v}$ гэсэн мэдээллийг ашиглаагүй байна.", f"The fact $V({a}) = {v}$ was not used."))],
             (f"Хоёр агшны хооронд ${m}$ минут өнгөрнө. Энэ хугацаанд усны хэмжээний өөрчлөлт ${m} \\cdot {par(lo)} = {m*lo}$ ба ${m} \\cdot {par(hi)} = {m*hi}$ литрийн хооронд байна. " + ("Эрт агшны утгыг олохын тулд хасна: " if back else f"Үүнийг $V({a}) = {v}$ дээр нэмбэл ") + f"{rng(p, q)}.", f"There are ${m}$ minutes between the two moments. In this time the amount changes by between ${m} \\cdot {par(lo)} = {m*lo}$ and ${m} \\cdot {par(hi)} = {m*hi}$ litres. " + ("For the earlier moment we subtract: " if back else f"Adding this to $V({a}) = {v}$ gives ") + f"{rng(p, q)}."),
             ("Хурд бүх хугацаанд хамгийн бага, эсвэл хамгийн их байсан хоёр тохиолдлыг бодоорой.", "Work out the two extreme cases: the least and the greatest rate all the time."),
             [f"Eq(Min({v}+({lo})*({d}), {v}+({hi})*({d})), {p})", f"Eq(Max({v}+({lo})*({d}), {v}+({hi})*({d})), {q})"])


@B.kind("reverse", 3, [(1, 4), (2, 2), (-1, 6)])
def _(m, l):
    k = 3*(Q(m)**2 - Q(l, 2)**2)
    a, b = m - Q(l, 2), m + Q(l, 2)
    f = f"{pol([1, -3*m, 0, 0])} + kx"
    assert a.q == b.q == 1
    return P(f"$f(x) = {f}$ функц буурах завсрын урт яг ${l}$ нэгж. $k$-г олоорой.", f"The interval on which $f(x) = {f}$ falls is exactly ${l}$ units long. Find $k$.",
             n(k), [(n(3*(Q(m)**2 - l**2)), "arith", (f"Завсрын дундаас хоёр тийш ${l}$ нэгж авчээ. Бүтэн урт нь ${l}$ учир тал бүрт хагас нь ногдоно.", f"This takes ${l}$ units on each side of the middle. The whole length is ${l}$, so each side gets half.")), (n(a*b), "arith", ("$f'(x) = 0$ тэгшитгэлийн язгууруудын үржвэр $\\frac{k}{3}$, $k$ биш.", "The product of the roots of $f'(x) = 0$ is $\\frac{k}{3}$, not $k$.")), (n(-k), "sign"), (n(k + 3), "arith")],
             (f"$f'(x) = {pol([3, -6*m, 0])} + k$. Энэ параболын тэгш хэмийн тэнхлэг $x = {m}$ тул $f$-ийн буурах завсар ${rat(a)} < x < {rat(b)}$. Язгууруудын үржвэр: $\\frac{{k}}{{3}} = {rat(a*b)}$, $k = {rat(k)}$.", f"$f'(x) = {pol([3, -6*m, 0])} + k$. This parabola has the axis $x = {m}$, so $f$ falls on ${rat(a)} < x < {rat(b)}$. The product of the roots is $\\frac{{k}}{{3}} = {rat(a*b)}$, so $k = {rat(k)}$."),
             ("$f'(x)$ параболын тэгш хэмийн тэнхлэг $k$-гаас хамаарахгүй.", "The axis of the parabola $f'(x)$ does not depend on $k$."),
             [f"Eq(solveset(3*x**2-6*({m})*x+({S(k)}) < 0, x, S.Reals), Interval.open({a}, {b}))", f"Eq({b}-({a}), {l})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Сэжигтэй цэг ба экстремум", "Critical points and extrema"),
         ("Сэжигтэй цэг: тодорхойлогдох мужийн $f'(x) = 0$ эсвэл $f'$ оршин байхгүй цэг. Локал максимум, минимумын цэгийг экстремум цэг гэнэ.", "A critical point is a point of the domain where $f'(x) = 0$ or $f'$ does not exist. A local maximum or minimum point is an extreme point."),
         ("Сэжигтэй цэгийг бүгдийг нь олж, алинд нь экстремум байгааг тогтоох.", "Find all critical points and decide at which of them there is an extremum."),
         ("$f$ тасралтгүй бол $f'$ тэмдгээ солих сэжигтэй цэг дээр экстремум байна.", "If $f$ is continuous, there is an extremum at a critical point where $f'$ changes sign."))


@C.kind("figure", 1, [([(-5, -2, 0, 2), (-3, 4, 4, -2), (0, 1, 0, 0), (3, -3, 0, 0), (5, 0, 2, 0)], 3, 2), ([(-5.5, 1, 0, -3), (-4, -3, 0, 0), (-1, 0, 0, 0), (2, 1, .15, 4), (4, 4, 0, 0), (5.5, 1, -3, 0)], 4, 2), ([(-5, 3, 0, -1), (-2, -3, -3, 3), (1, 2, 0, 0), (4, -1, 0, 0), (5.5, 2, 3, 0)], 3, 3)])
def _(k, c, e):
    f = spline(k)
    a0, b0 = k[0][0], k[-1][0]
    # recount from the drawn graph: the slopes on both sides of every knot
    cc = ee = corner = 0
    for x0, *_ in k[1:-1]:
        l, r = (f(x0) - f(x0 - 1e-5))/1e-5, (f(x0 + 1e-5) - f(x0))/1e-5
        corner += abs(l - r) > .1
        cc += abs(l - r) > .1 or abs(l) < .01
        ee += (f(x0) - f(x0 - .2))*(f(x0 + .2) - f(x0)) < 0
    N = 4000
    s = [f(min(b0, a0 + (b0-a0)*(i+1)/N)) - f(a0 + (b0-a0)*i/N) for i in range(N)]
    assert (cc, ee, corner) == (c, e, 1) and sum(1 for p, q in zip(s, s[1:]) if p*q < 0) == e
    one = ("Хугарлын цэг дээр $f'$ оршин байхгүй тул тэр бас сэжигтэй цэг.", "At a corner $f'$ does not exist, so it is a critical point too.")
    if e == c:
        wr = [(pr(c - 1, e - 1), "missing", one), (pr(c, c - 1), "missing", ("Хугарлын цэг дээр график бууралтаас өсөлт рүү шилжиж байна. Тэр нь минимум.", "At the corner the graph turns from falling to rising. That is a minimum.")), (pr(c + 2, c), "arith", ("Графикийн хоёр үзүүрийг тоолохгүй.", "The two ends of the graph are not counted."))]
    else:
        wr = [(pr(c, c), "touch", ("Сэжигтэй цэг бүр экстремум биш. Хоёр талд нь график нэг чиглэлтэй байвал экстремум байхгүй.", "Not every critical point is an extremum. If the graph goes the same way on both sides, there is none.")), (pr(e, e), "missing", ("Зөвхөн экстремум цэгүүдийг тоолжээ. Сэжигтэй цэг түүнээс олон байж болно.", "Only the extreme points were counted. There may be more critical points.")), (pr(c - 1, e), "missing", ("Нэг сэжигтэй цэгийг орхижээ. Хугарлын цэг ба хэвтээ хэсгийг хараарай.", "One critical point is missing. Look at the corner and at the flat places.")), (pr(c + 2, e), "arith", ("Графикийн хоёр үзүүрийг тоолохгүй.", "The two ends of the graph are not counted."))]
    return P("Зурагт $y = f(x)$ функцийн график байна. Графикийн хоёр үзүүрийг тооцохгүй. $f$ хэдэн сэжигтэй цэгтэй, тэдгээрийн хэд нь экстремум цэг вэ? (сэжигтэй цэгийн тоо, экстремум цэгийн тоо) гэсэн хосоор бичээрэй.", "The figure shows the graph of $y = f(x)$. Do not count the two ends of the graph. How many critical points does $f$ have, and how many of them are extreme points? Write the pair (number of critical points, number of extreme points).",
             pr(c, e), wr, (f"Хэвтээ шүргэгчтэй цэг ${c - 1}$, хугарлын цэг $1$, нийт ${c}$ сэжигтэй цэг. График чиглэлээ сольдог нь ${e}$.", f"There are ${c - 1}$ points with a horizontal tangent and $1$ corner, so ${c}$ critical points. The graph turns at ${e}$ of them."),
             ("Хаана шүргэгч хэвтээ байна вэ? $f'$ бүх цэг дээр оршин байгаа юу?", "Where is the tangent horizontal? Does $f'$ exist at every point?"),
             [f"Eq({c - 1} + 1, {c})", f"{e} <= {c}"], fig=fig(f, dom=(a0, b0), y=(-5, 5)))


@C.kind("direct", 2, [(-1, 3), (0, 4), (-4, 2)])
def _(p, q):
    m = Q(p+q, 2)
    t, d = pol([1, -(p+q), p*q]), pol([2, -(p+q)])
    return P(f"$f(x) = |{t}|$ функцийн бүх сэжигтэй цэгийн $x$-ийг олоорой.", f"Find the $x$ of every critical point of $f(x) = |{t}|$.",
             xs(p, m, q), [(xs(m), "missing", ("$f'$ оршин байхгүй цэгүүдийг орхижээ. График хаана хугарах вэ?", "The points where $f'$ does not exist are missing. Where does the graph have corners?")), (xs(p, q), "missing", ("Хэвтээ шүргэгчтэй цэгийг орхижээ.", "The point with a horizontal tangent is missing.")), (xs(-q, -m, -p), "sign")],
             (f"${t} = {xm(p)}{xm(q)}$. $x = {p}$, $x = {q}$ дээр график хугарах тул $f'$ оршин байхгүй. Бусад газар $f'(x) = \\pm({d})$, энэ нь $x = {rat(m)}$ үед тэг.", f"${t} = {xm(p)}{xm(q)}$. At $x = {p}$, $x = {q}$ the graph has corners, so $f'$ does not exist. Elsewhere $f'(x) = \\pm({d})$, which is zero at $x = {rat(m)}$."),
             ("Абсолют утгын доторх илэрхийлэл хаана тэг болохыг, хаана түүний уламжлал тэг болохыг олоорой.", "Find where the expression inside the absolute value is zero, and where its derivative is zero."),
             [f"Eq(({v})**2-({p+q})*({v})+({p*q}), 0)" for v in (p, q)] + [f"Eq(diff(x**2-({p+q})*x+({p*q}), x).subs(x, {S(m)}), 0)", f"Ne(2*({p})-({p+q}), 0)"])


SELF = ("Энэ бол $f$-ийн цэг. $y$-ийг шинэ функцээр бодно.", "That is the point of $f$. Work out $y$ with the new function.")


@C.kind("reverse", 2, [("$f(x) > 0$", 3, 4, "max", "\\frac{12}{f(x)}", 3, 3, "min", "-\\frac{12f'(x)}{(f(x))^2}",
                        [((3, 4), SELF), ((3, 48), ("Үржүүлэх биш, хуваана.", "Divide, do not multiply.")), ((3, -3), ("Эерэг тоог эерэг тоонд хуваахад сөрөг гарахгүй.", "A positive number divided by a positive one is not negative."))]),
                       ("$f(x) < 0$", -2, -5, "min", "(f(x))^2", -2, 25, "max", "2f(x) \\cdot f'(x)",
                        [((-2, -25), ("Сөрөг тооны квадрат эерэг.", "The square of a negative number is positive.")), ((-2, -5), SELF), ((4, 25), ("Зөвхөн $y$ квадрат зэрэгт дэвшинэ. $x$ хэвээр үлдэнэ.", "Only the $y$ is squared. The $x$ stays."))]),
                       (None, 1, 6, "max", "5 - 2f(x + 4)", -3, -7, "min", "-2f'(x + 4)",
                        [((5, -7), ("$x + 4 = 1$ байх $x$-ийг олоорой.", "Find the $x$ with $x + 4 = 1$.")), ((-3, 17), ("$-2$-оор үржүүлэхэд тэмдгийг алджээ.", "The sign was lost when multiplying by $-2$.")), ((1, -7), ("$x$ бас шилжинэ: $x + 4 = 1$.", "The $x$ moves too: $x + 4 = 1$."))])])
def _(cond, a, v, k, g, a2, v2, k2, dg, wr):
    base = v - (X-a)**2 if k == "max" else v + (X-a)**2
    comp = {3: 12/base, -2: base**2, 1: 5 - 2*base.subs(X, X+4)}[a]
    c1 = (f"Энэ цэгийн орчимд {cond}. ", f"Near this point {cond}. ") if cond else ("", "")
    return P(f"$y = f(x)$ функцийн график ${pt(a, v)}$ цэгт локал {KIND[k][0]}той. {c1[0]}Иймд $y = {g}$ функцийн график нэг локал {KIND[k2][0]}ын цэгтэй болно. Тэр цэгийн координатыг бичээрэй.", f"The graph of $y = f(x)$ has a local {KIND[k][1]} at the point ${pt(a, v)}$. {c1[1]}So the graph of $y = {g}$ has a local {KIND[k2][1]} point. Write the coordinates of that point.",
             pr(a2, v2), [(pr(*w), "arith", fb) for w, fb in wr],
             (f"Уламжлал нь ${dg}$, энэ нь $x = {a2}$ дээр тэг бөгөөд тэмдгээ солино. Тэнд $y = {v2}$.", f"The derivative is ${dg}$. It is zero at $x = {a2}$ and changes sign there. At that point $y = {v2}$."),
             ("Шинэ функцийн уламжлал аль $x$ дээр тэг болохыг олоорой.", "Find the $x$ at which the derivative of the new function is zero."),
             [f"Eq({ss(comp)}.subs(x, {a2}), {v2})", f"Eq(diff({ss(comp)}, x).subs(x, {a2}), 0)", f"diff({ss(comp)}, x, 2).subs(x, {a2}) {'>' if k2 == 'min' else '<'} 0"])


@C.kind("figure", 2, [("q", ((2, 1, 3, 1), (4, 2, 1, 3), (6, 3, 4, 2), (3, 2, -3, 2)), 3), ("p", ((3, 2, 2, 1), (4, 1, 4, -1), (2, 5, 1, 3), (6, 2, 3, 1)), 2), ("q", ((5, 2, 1, 3), (3, 4, 3, -4), (1, 3, 2, 1), (8, 4, 2, 1)), 4)])
def _(k, r, a):
    qu = k == "q"
    z = lambda w, s: w[2]*w[1] + s*w[0]*w[3]
    s = -1 if qu else 1
    assert [i+1 for i, w in enumerate(r) if z(w, s) == 0] == [a]
    h = "\\frac{f(x)}{g(x)}" if qu else "f(x) \\cdot g(x)"
    sn = "-" if qu else "+"
    f1, g1, d1, e1 = r[a-1]
    oth = [i+1 for i in range(4) if i+1 != a]

    def fb(i):
        v = z(r[i-1], s)
        if z(r[i-1], -s) == 0:
            return ("Энд үржвэрийн уламжлал тэг болно, харин бодлогод ногдвор байна.", "Here the derivative of the product is zero, but the question has a quotient.") if qu else ("Энд ногдворын уламжлал тэг болно, харин бодлогод үржвэр байна.", "Here the derivative of the quotient is zero, but the question has a product.")
        return (f"$x = {i}$ үед $h'$-ийн хүртвэр ${v}$, тэг биш." if qu else f"$h'({i}) = {v}$, тэг биш.", f"At $x = {i}$ the numerator of $h'$ is ${v}$, not zero." if qu else f"$h'({i}) = {v}$, not zero.")
    t = table(["$x$", "$f(x)$", "$g(x)$", "$f'(x)$", "$g'(x)$"], [[n(i+1), *map(n, q)] for i, q in enumerate(r)])
    return P(f"$h(x) = {h}$. Хүснэгтийн яг нэг $x$ нь $h$-ийн сэжигтэй цэг юм. Тэр $x$-ийг олоорой.{t}", f"Let $h(x) = {h}$. Exactly one $x$ in the table is a critical point of $h$. Find that $x$.{t}",
             n(a), [(n(i), "arith", fb(i)) for i in oth],
             (f"$h'(x) = 0$ байхын тулд $f'(x)g(x) {sn} f(x)g'(x) = 0$ байна. $x = {a}$ үед ${d1} \\cdot {g1} {sn} {f1} \\cdot {par(e1)} = 0$.", f"For $h'(x) = 0$ we need $f'(x)g(x) {sn} f(x)g'(x) = 0$. At $x = {a}$, ${d1} \\cdot {g1} {sn} {f1} \\cdot {par(e1)} = 0$."),
             ("$h'(x)$-ийг $f$, $g$, $f'$, $g'$-ээр бичээд тэгтэй тэнцүүлээрэй.", "Write $h'(x)$ in terms of $f$, $g$, $f'$, $g'$ and set it equal to zero."),
             [f"Eq({d1}*{g1} {sn} {f1}*({e1}), 0)"] + [f"Ne({r[i-1][2]}*{r[i-1][1]} {sn} {r[i-1][0]}*({r[i-1][3]}), 0)" for i in oth])


@C.kind("figure", 3, [(((X-1)**3 - 12*(X-1))/8 + 1, (-1, 3), (-3, 0, 3)), (-((X+1)**3 - 12*(X+1))/8, (-3, 1), (-1, 0, 1)), ((X+2)**2/4 - 3, (-2,), (0,))])
def _(e, own, r):
    f, d = lam(e), lam(sp.diff(e, X))
    g = lambda t: f(abs(t))
    assert tuple(t for t in range(-5, 6) if (g(t) - g(t - .05))*(g(t + .05) - g(t)) < 0) == r
    assert set(sp.solve(sp.diff(e, X), X)) == set(own)
    up = d(0) > 0
    self_ = (xs(*own), "example", ("Энэ бол $f$-ийн экстремум цэг. $g$-ийн график $y$ тэнхлэгийн хувьд тэгш хэмтэй байх ёстой.", "That belongs to $f$. The graph of $g$ must be symmetric about the $y$-axis."))
    if len(r) > 1:
        a = r[-1]
        wr = [self_, (xs(-a, a), "missing", ("$x = 0$ цэгийн хоёр талыг хараарай. $g$ тэнд чиглэлээ сольж байна.", "Look at both sides of $x = 0$. There $g$ changes direction.")), (xs(a), "missing", ("$g(-x) = g(x)$. График $y$ тэнхлэгийн хувьд тэгш хэмтэй.", "$g(-x) = g(x)$. The graph is symmetric about the $y$-axis."))]
        why = (f"$x \\ge 0$ үед $g(x) = f(x)$, экстремум нь $x = {a}$. Зүүн тал нь түүний толин дүрс тул $x = -{a}$ бас экстремум.", f"For $x \\ge 0$, $g(x) = f(x)$, with an extremum at $x = {a}$. The left side is its mirror image, so $x = -{a}$ is an extremum too.")
    else:
        wr = [self_, (xs(-2, 2), "example", ("$x > 0$ үед $g(x) = f(x)$, тэнд $f$ зөвхөн өснө.", "For $x > 0$, $g(x) = f(x)$, and there $f$ only rises.")), (xs(-2, 0, 2), "example", ("$f$-ийн $x < 0$ хэсэг $g$-ийн графикт орохгүй.", "The part of $f$ with $x < 0$ does not appear in the graph of $g$."))]
        why = ("$x > 0$ үед $g(x) = f(x)$ бөгөөд $f$ зөвхөн өснө. Зүүн тал нь түүний толин дүрс.", "For $x > 0$, $g(x) = f(x)$, and $f$ only rises there. The left side is its mirror image.")
    return P("Зурагт $y = f(x)$ функцийн график байна. Зургаас гадуур $f$ экстремумгүй. $g(x) = f(|x|)$ функцийн бүх экстремум цэгийн $x$-ийг олоорой.", "The figure shows the graph of $y = f(x)$. Outside the figure $f$ has no extrema. Find the $x$ of every extreme point of $g(x) = f(|x|)$.",
             xs(*r), wr, (f"{why[0]} $x = 0$ дээр $g$ {'буурахаа больж өсөх' if up else 'өсөхөө больж буурах'} тул тэнд ч экстремум байна.", f"{why[1]} At $x = 0$, $g$ stops {'falling and starts rising' if up else 'rising and starts falling'}, so there is an extremum there as well."),
             ("$g$-ийн графикийг хоёр хэсгээр зураарай: $x \\ge 0$ ба $x < 0$.", "Draw the graph of $g$ in two parts: $x \\ge 0$ and $x < 0$."),
             [f"diff({ss(e)}, x).subs(x, 0) {'>' if up else '<'} 0"] + [f"Eq(diff({ss(e)}, x).subs(x, {t}), 0)" for t in r if t > 0],
             fig=fig(f))


@C.kind("figure", 3, [(0, 0, 1), (-1, 1, -1), (-2, 1, 1)])
def _(h, k, s):
    e = sp.expand(s*((X-h)**3 - 12*(X-h))/8 + k)
    f = lam(e)
    lo, a, d1, b = h - 4, h - 2, h + 2, h + 4
    v = e.subs(X, a)
    assert e.subs(X, b) == v
    w = ("хамгийн их", "greatest") if s > 0 else ("хамгийн бага", "least")
    best = max if s > 0 else min
    good = [t/20 for t in range(int(lo*20) + 1, int((b+1)*20)) if abs(best(f(lo + (t/20-lo)*i/400) for i in range(401)) - float(v)) < 1e-3]
    assert abs(good[0] - a) < .1 and abs(good[-1] - b) < .06
    J = lambda p, q: I(p, q, "a", "\\le")
    return P(f"Зурагт $y = f(x)$ функцийн график байна. ${lo} \\le x \\le a$ завсарт $f$-ийн {w[0]} утга ${rat(v)}$. $a$-ийн авч болох бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graph of $y = f(x)$. On ${lo} \\le x \\le a$ the {w[1]} value of $f$ is ${rat(v)}$. Write all possible values of $a$ as a double inequality.",
             J(a, b), [(J(a, d1), "example", (f"$a > {d1}$ болмогц {w[0]} утга шууд өөрчлөгдөхгүй.", f"The {w[1]} value does not change as soon as $a > {d1}$.")), (J(lo, b), "example", (f"$a < {a}$ бол график ${rat(v)}$ өндөрт хараахан хүрээгүй.", f"If $a < {a}$, the graph has not yet reached the height ${rat(v)}$.")), (J(d1, b), "missing", (f"$a = {a}$ байхад {w[0]} утга аль хэдийн ${rat(v)}$ болсон байна.", f"The {w[1]} value is already ${rat(v)}$ when $a = {a}$."))],
             (f"График ${rat(v)}$ өндөрт анх $x = {a}$ дээр, дахин $x = {b}$ дээр хүрнэ. Тэдгээрийн хооронд энэ өндрөөс {'дээш' if s > 0 else 'доош'} гарахгүй. $a > {b}$ бол {w[0]} утга өөр болно. Иймд {J(a, b)}.", f"The graph reaches the height ${rat(v)}$ first at $x = {a}$ and again at $x = {b}$. In between it does not go {'above' if s > 0 else 'below'} that height. For $a > {b}$ the {w[1]} value is different. So {J(a, b)}."),
             (f"$a$-г баруун тийш гүйлгэхэд {w[0]} утга хэзээ өөрчлөгдөхийг ажиглаарай.", f"Slide $a$ to the right and watch when the {w[1]} value changes."),
             [f"Eq({ss(e)}.subs(x, {a}), {S(v)})", f"Eq({ss(e)}.subs(x, {b}), {S(v)})", f"Eq(diff({ss(e)}, x).subs(x, {a}), 0)"],
             fig=fig(f, x=(-8, 6), y=(-4, 6), dom=(lo - .8, b + .8)))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хотгор, гүдгэр, нугаралт", "Concavity and inflection"),
         ("$f'' > 0$ бол график хотгор, $f'' < 0$ бол гүдгэр. $f''$ тэмдгээ солих цэг бол нугаралтын цэг.", "Where $f'' > 0$ the graph is concave up, where $f'' < 0$ concave down. An inflection point is where $f''$ changes sign."),
         ("II эрэмбийн уламжлалын тэмдэг ба утгыг тайлбарлах.", "Explain the sign and the value of the second derivative."),
         ("$f'$ нь $f$ ямар хурдтай өөрчлөгдөхийг, $f''$ нь тэр хурд өөрөө өсөж байна уу, буурч байна уу гэдгийг хэлнэ.", "$f'$ says how fast $f$ changes, and $f''$ says whether that rate itself grows or falls."))


@D.kind("modelling", 1, [("P", ("$t$ дэх өдөр гурилын үнэ $P(t)$ төгрөг байв. $0 \\le t \\le 10$ үед үнэ өссөөр байсан боловч өсөх хурд нь улам багассан.", "On day $t$ the price of flour was $P(t)$ tugriks. For $0 \\le t \\le 10$ it kept rising, but more and more slowly."), ("P'(1)", "P'(9)"), 1, -1, "sqrt(x+1)"),
                         ("V", ("Савнаас ус гоожиж, $t$ минутын дараа $V(t)$ литр үлдэв. $0 \\le t \\le 10$ үед ус улам удаан гоожсон.", "Water was leaking from a tank, and $V(t)$ litres were left after $t$ minutes. For $0 \\le t \\le 10$ it leaked more and more slowly."), ("V'(1)", "V'(9)"), -1, 1, "exp(-x)"),
                         ("N", ("Бичлэгийг $t$ өдрийн дотор нийт $N(t)$ хүн үзэв. $0 \\le t \\le 10$ үед шинэ үзэгч улам хурдан нэмэгдсэн.", "In $t$ days $N(t)$ people in all had watched a video. For $0 \\le t \\le 10$ new viewers came faster and faster."), ("N'(1)", "N'(9)"), 1, 1, "exp(x)")])
def _(f, s, d, up, bend, ex):
    lo, hi = ("a", "b") if bend > 0 else ("b", "a")
    c = lambda *q: "$" + " < ".join(q) + "$"
    sg1, sg2 = ">" if up > 0 else "<", ">" if bend > 0 else "<"
    rate = ("Хурд цаг хугацаанд хэрхэн өөрчлөгдсөнийг дахин хараарай.", "Look again at how the rate changed with time.")
    size = ("Хэмжигдэхүүн өөрөө өсөж байсан уу, буурч байсан уу гэдгийг дахин уншаарай.", "Read again whether the quantity itself was rising or falling.")
    w = [c("0", hi, lo), c(lo, hi, "0"), c(hi, lo, "0")] if up > 0 else [c(hi, lo, "0"), c("0", lo, hi), c("0", hi, lo)]
    v1 = ("өссөн", "rose") if up > 0 else ("буурсан", "fell")
    v2 = ("өссөн", "grew") if bend > 0 else ("буурсан", "fell")
    more = (" Сөрөг тоо тэг рүү ойртоход өснө.", " A negative number grows when it moves towards zero.") if up < 0 else ("", "")
    o = c("0", lo, hi) if up > 0 else c(lo, hi, "0")
    return P(f"{s[0]} $a = {d[0]}$, $b = {d[1]}$ гэе. $a$, $b$, $0$ гурван тоог багаас нь их рүү $<$ тэмдгээр холбож бичээрэй.", f"{s[1]} Let $a = {d[0]}$, $b = {d[1]}$. Write the three numbers $a$, $b$, $0$ from least to greatest, joined by $<$.",
             o, [(w[0], "sign", rate), (w[1], "sign", size), (w[2], "sign", ("Хэмжигдэхүүн хэрхэн өөрчлөгдсөнийг ч, түүний хурд хэрхэн өөрчлөгдсөнийг ч дахин бодоорой.", "Think again both about how the quantity changed and about how its rate changed."))],
             (f"Хэмжигдэхүүн {v1[0]} тул ${f}'(t) {sg1} 0$. ${f}'(t)$ өөрөө {v2[0]}, өөрөөр хэлбэл ${f}''(t) {sg2} 0$.{more[0]} Иймд {o}.", f"The quantity {v1[1]}, so ${f}'(t) {sg1} 0$. ${f}'(t)$ itself {v2[1]}, that is ${f}''(t) {sg2} 0$.{more[1]} So {o}."),
             ("Эхлээд уламжлалын тэмдгийг, дараа нь уламжлал өөрөө өсөж байна уу, буурч байна уу гэдгийг тогтоогоорой.", "First settle the sign of the derivative, then whether the derivative itself grows or falls."),
             [f"diff({ex}, x).subs(x, 1) {sg1} 0", f"diff({ex}, x).subs(x, {1 if bend > 0 else 9}) < diff({ex}, x).subs(x, {9 if bend > 0 else 1})"])


@D.kind("figure", 1, [((X+4)*(X-1)**2*(X-4)/24, (-4, 4), 1), ((X+3)**2*(X-2)/6, (2,), -3), (-(X+4)*(X+1)*(X-3)**2/20, (-4, -1), 3)])
def _(e, r, t):
    f = lam(e)
    assert all(f(v - .01)*f(v + .01) < 0 for v in r) and f(t - .01)*f(t + .01) > 0 and odd_roots(e) == len(r)
    wr = [(xs(*sorted((*r, t))), "touch", (f"$x = {t}$ дээр $f''$ тэг болсон ч тэмдгээ солиогүй. Тахийлт эргээгүй.", f"At $x = {t}$, $f''$ is zero but keeps its sign, so the concavity does not change.")), (xs(t), "touch", (f"$x = {t}$ дээр $f''$ тэмдгээ солиогүй. График тэнхлэгийг огтолж гарах цэгийг олоорой.", f"At $x = {t}$, $f''$ keeps its sign. Look for where the graph crosses the axis."))]
    wr += [(xs(r[0]), "missing")] if len(r) == 2 else [(xs(0), "example", ("$y$ тэнхлэгтэй огтлолцох цэг хамаагүй.", "Where the graph meets the $y$-axis does not matter."))]
    mn, en = ", ".join(f"$x = {v}$" for v in r), " and ".join(f"$x = {v}$" for v in r)
    return P("Зурагт II эрэмбийн уламжлал $y = f''(x)$-ийн график байна. Зургаас гадуур $f''(x)$ тэг болохгүй. $f$-ийн бүх нугаралтын цэгийн $x$-ийг олоорой.", "The figure shows the graph of the second derivative $y = f''(x)$. Outside the figure $f''(x)$ is never zero. Find the $x$ of every inflection point of $f$.",
             xs(*r), wr, (f"$f''$-ийн график $x$ тэнхлэгийг {mn} дээр огтолж тэмдгээ солино. $x = {t}$ дээр зөвхөн шүргэх тул тэнд нугаралт байхгүй.", f"The graph of $f''$ crosses the $x$-axis and changes sign at {en}. At $x = {t}$ it only touches the axis, so there is no inflection."),
             ("Тэг болох нь хангалтгүй. $f''$ тэмдгээ солих ёстой.", "Being zero is not enough. $f''$ must change sign."),
             [f"{ss(e)}.subs(x, {S(v - Q(1, 10))})*{ss(e)}.subs(x, {S(v + Q(1, 10))}) < 0" for v in r] + [f"{ss(e)}.subs(x, {S(t - Q(1, 10))})*{ss(e)}.subs(x, {S(t + Q(1, 10))}) > 0"],
             fig=fig(f))


@D.kind("compare", 2, [(">", 1, 2, 5, 10, 3), ("<", 0, 1, 6, 10, 2), (">", -2, 7, 4, 1, 2)])
def _(s, a, u, b, v, m):
    ch = Q(u) + Q(v-u, b-a)*(m-a)
    assert ch.q == 1
    up = s == ">"
    r = ch - 1 if up else ch + 1
    w = ("хамгийн их", "greatest") if up else ("хамгийн бага", "least")
    pos = ("доор", "below") if up else ("дээр", "above")
    return P(f"Бүх $x$-д $f''(x) {s} 0$. $f({a}) = {u}$, $f({b}) = {v}$ бөгөөд $f({m})$ бүхэл тоо. $f({m})$-ийн авч болох {w[0]} утга хэд вэ?", f"For every $x$, $f''(x) {s} 0$. Also $f({a}) = {u}$, $f({b}) = {v}$, and $f({m})$ is an integer. What is the {w[1]} possible value of $f({m})$?",
             n(r), [(n(ch), "example", (f"Энэ бол хөвчийн өндөр. $f''(x) {s} 0$ үед график хөвчийн {pos[0]} байна.", f"That is the height of the chord. When $f''(x) {s} 0$, the graph is {pos[1]} the chord, not on it.")), (n(ch + 1 if up else ch - 1), "sign", ("График хөвчийн нөгөө талд байна. Тоймлон зурж үзээрэй.", "The graph is on the other side of the chord. Make a sketch.")), (n(min(u, v) if up else max(u, v)), "example", ("Энэ бол нэг үзүүрийн утга. Хоёр цэгийг холбосон хөвчийг ашиглаарай.", "That is the value at one end. Use the chord that joins the two points.")), (n(r - 1 if up else r + 1), "arith")],
             (f"$({a},\\ {u})$ ба $({b},\\ {v})$ цэгийг холбосон хөвч $x = {m}$ дээр ${ch}$ өндөртэй. График {'хотгор' if up else 'гүдгэр'} тул хөвчийн {pos[0]} байна: $f({m}) {'<' if up else '>'} {ch}$. Иймд бүхэл утгын {w[0]} нь ${r}$.", f"The chord through $({a},\\ {u})$ and $({b},\\ {v})$ has height ${ch}$ at $x = {m}$. The graph is concave {'up' if up else 'down'}, so it lies {pos[1]} the chord: $f({m}) {'<' if up else '>'} {ch}$. The {w[1]} integer value is ${r}$."),
             ("Хоёр цэгийг холбосон хөвч зураад график түүний аль талд байхыг бодоорой.", "Draw the chord through the two points. On which side of it is the graph?"),
             [f"Eq({u}+Rational({v-u},{b-a})*({m-a}), {ch})", f"Rational({r}-({u}),{m-a}) {'<' if up else '>'} Rational({v}-({r}),{b-m})"])


def vase(top, y0, w0, c):
    """A vase in section, half width w0 + c(y - y0)^2, with a ruler beside it."""
    w = lambda y: w0 + c*(y - y0)**2
    N, g = 40, "#9aa2af"
    p = {}
    for i in range(N + 1):
        y = top*i/N
        p[f"l{i}"], p[f"r{i}"] = (-w(y), y), (w(y), y)
    o = [seg(f"{s}{i}", f"{s}{i+1}") for s in "lr" for i in range(N)] + [seg("l0", "r0")]
    m = max(w(top*i/N) for i in range(N + 1)) + 1.2
    p["s0"], p["s1"] = (m, 0), (m, top)
    o.append(seg("s0", "s1", color=g))
    for y in range(0, top + 1, 2):
        p[f"t{y}"], p[f"u{y}"], p[f"n{y}"] = (m, y), (m + .35, y), (m + 1.2, y)
        o += [seg(f"t{y}", f"u{y}", color=g), note(f"n{y}", str(y))]
    return geo_fig(p, o, height=200)


@D.kind("figure", 3, [(12, 4, Q(7, 5), Q(11, 200), 1), (12, 8, Q(7, 5), Q(1, 20), 1), (10, 4, Q(21, 5), Q(-7, 100), -1)])
def _(top, y0, w0, c, s):
    w = lambda y: float(w0 + c*(y - y0)**2)
    assert min(w(top*i/100) for i in range(101)) > .8
    # the level rises at the rate 1/area
    rate = [1/w(top*i/600)**2 for i in range(601)]
    i0 = rate.index(max(rate) if s > 0 else min(rate))
    assert abs(top*i0/600 - y0) < .02
    C_ = lambda v: (f"${rat(v)}$ см", f"${rat(v)}$ cm")
    ar = f"1/({w0}+({c})*(x-{y0})**2)**2"
    narrow = s > 0
    return P("Зурагт дугуй ваарын босоо зүсэлт ба сантиметрийн шугам байна. Хоосон ваар руу ус жигд хурдаар хийнэ. $t$ секундын дараа усны түвшин $h(t)$ см болно. Усны түвшин хэдэн см байх агшинд $h(t)$-ийн график нугаралтын цэгтэй вэ?", "The figure shows a round vase cut upright through the middle, beside a ruler in centimetres. Water is poured into the empty vase at a steady rate. After $t$ seconds the water is $h(t)$ cm deep. How deep is the water, in cm, at the inflection point of the graph of $h(t)$?",
             C_(y0), [(C_(Q(top, 2)), "example", ("Ваарын өндрийн хагас хамаагүй. Ваарын өргөнийг хараарай.", "Half the height of the vase does not matter. Look at its width.")), (C_(top), "example", ("Энэ бол ваарын ам. Түвшин ямар хурдтай дээшлэхийг бодоорой.", "That is the mouth of the vase. Think about how fast the level rises.")), (C_(top - y0), "arith", ("Өндрийг ёроолоос нь хэмжинэ.", "Measure the depth from the bottom."))],
             (f"Ваар нарийн газартаа ус түргэн дээшилнэ. ${y0}$ см өндөрт ваар хамгийн {'нарийн' if narrow else 'өргөн'} тул $h'(t)$ тэнд хамгийн {'их' if narrow else 'бага'}. $h'$ {'өсөхөө больж буурч' if narrow else 'буурахаа больж өсөж'} эхэлнэ, өөрөөр хэлбэл $h''$ тэмдгээ солино.", f"Where the vase is narrow the water rises quickly. At ${y0}$ cm the vase is {'narrowest' if narrow else 'widest'}, so $h'(t)$ is {'greatest' if narrow else 'least'} there. $h'$ stops {'growing and begins to fall' if narrow else 'falling and begins to grow'}, so $h''$ changes sign."),
             ("$h'(t)$ бол усны түвшин дээшлэх хурд. Энэ хурд хаана өсөхөө эсвэл буурахаа болих вэ?", "$h'(t)$ is the speed at which the level rises. Where does this speed stop growing or stop falling?"),
             [f"Eq(diff({ar}, x).subs(x, {y0}), 0)", f"diff({ar}, x, 2).subs(x, {y0}) {'<' if narrow else '>'} 0"], fig=vase(top, y0, float(w0), float(c)))


ZERO1 = lambda a: (f"Сэжигтэй цэг дээр $f'({a}) = 0$ гэдгийг ашиглаарай.", f"Use $f'({a}) = 0$ at the critical point.")


@D.kind("multi-step", 3, [("6 - x \\cdot f(x)", 2, 3, -3, "-f(x) - x \\cdot f'(x)", "-3 - 2 \\cdot 0", "6 - x*u", "-u - x*0",
                           [(3, ("Тэмдгийг алджээ. $-x \\cdot f(x)$-ийн уламжлал $-f(x)$ гишүүнтэй.", "A sign was lost. The derivative of $-x \\cdot f(x)$ contains $-f(x)$.")), (-9, ZERO1(2)), (0, ("$f'$ тэг болох нь $f''$ бас тэг гэсэн үг биш.", "$f'$ being zero does not make $f''$ zero."))]),
                          ("x^2 + f(x) - 10", 3, 1, 6, "2x + f'(x)", "6 + 0", "x**2 + u - 10", "2*x + 0",
                           [(7, ("$f(x)$-ийн уламжлал $f'(x)$. $f(3)$ биш, $f'(3)$ нэмэгдэнэ.", "The derivative of $f(x)$ is $f'(x)$. Add $f'(3)$, not $f(3)$.")), (2, ("$x^2$-ын уламжлал $2x$. $x$-ийн утгыг орлуулаагүй байна.", "The derivative of $x^2$ is $2x$. The value of $x$ was not put in.")), (0, ("$f'$ тэг болох нь $f''$ бас тэг гэсэн үг биш.", "$f'$ being zero does not make $f''$ zero."))]),
                          ("(x + 1) \\cdot f(x) - 8", 1, 4, 4, "f(x) + (x + 1) \\cdot f'(x)", "4 + 2 \\cdot 0", "(x+1)*u - 8", "u + (x+1)*0",
                           [(12, ("$f'(1) = 0$ тул хоёр дахь нэмэгдэхүүн тэг болно.", "As $f'(1) = 0$, the second term is zero.")), (0, ("Үржвэрийн уламжлал хоёр нэмэгдэхүүнтэй. Нэг нь тэг биш.", "The derivative of a product has two terms. One of them is not zero.")), (8, ("Энэ бол тогтмол тоо. Уламжлал авахад тэг болно.", "That is the constant. It becomes zero when you differentiate."))])])
def _(r, a, fa, d, dd, num, s1, s2, wr):
    k = KIND["max" if d < 0 else "min"]
    return P(f"Бүх $x$-д $f'(x) = {r}$. $x = {a}$ нь $f$-ийн сэжигтэй цэг, тэнд $f' = 0$. $f''({a})$-ийн утгыг олоорой.", f"For every $x$, $f'(x) = {r}$. The point $x = {a}$ is a critical point of $f$, where $f' = 0$. Find the value of $f''({a})$.",
             n(d), [(n(w), "arith", fb) for w, fb in wr],
             (f"$f'({a}) = 0$ тул $f({a}) = {fa}$. Өгөгдсөн тэнцэтгэлийн хоёр талын уламжлалыг авбал $f''(x) = {dd}$. $f''({a}) = {num} = {d}$. {'Сөрөг' if d < 0 else 'Эерэг'} тул энэ цэг дээр локал {k[0]} байна.", f"$f'({a}) = 0$ gives $f({a}) = {fa}$. Differentiating both sides, $f''(x) = {dd}$. So $f''({a}) = {num} = {d}$. It is {'negative' if d < 0 else 'positive'}, so there is a local {k[1]} at this point."),
             (f"Эхлээд $f'({a}) = 0$ гэдгээс $f({a})$ утгыг олоорой.", f"First use $f'({a}) = 0$ to find the value $f({a})$."),
             [f"Eq(({s1}).subs({{x: {a}, u: {fa}}}), 0)", f"Eq(({s2}).subs({{x: {a}, u: {fa}}}), {d})"])


@D.kind("modelling", 3, [(6, 2, "6te^{-\\frac{t}{2}}", "3e^{-\\frac{t}{2}}(2 - t)", "\\frac{3}{2}e^{-\\frac{t}{2}}(t - 4)"), (9, 3, "9te^{-\\frac{t}{3}}", "3e^{-\\frac{t}{3}}(3 - t)", "e^{-\\frac{t}{3}}(t - 6)"), (5, 1, "5te^{-t}", "5e^{-t}(1 - t)", "5e^{-t}(t - 2)")])
def _(A_, T, c, d1, d2):
    e = A_*X*sp.exp(-X/T)
    r = 2*T
    g = lam(sp.diff(e, X))
    assert sp.simplify(sp.diff(e, X, 2) - {2: Q(3, 2), 3: 1, 1: 5}[T]*sp.exp(-X/T)*(X - r)) == 0
    assert abs(min((i/100 for i in range(3001)), key=g) - r) < .02
    H_ = lambda v: (f"${rat(v)}$ цаг", f"${rat(v)}$ hours" if v != 1 else "$1$ hour")
    return P(f"Эм уусны дараа $t$ цаг болоход цусан дахь эмийн концентрац $C(t) = {c}$ мг/л гэж загварчилжээ. Эм уугаад хэдэн цагийн дараа концентрац хамгийн хурдан буурах вэ?", f"A model says that $t$ hours after a medicine is taken its concentration in the blood is $C(t) = {c}$ mg/L. How many hours after taking it does the concentration fall fastest?",
             H_(r), [(H_(T), "example", ("Энэ агшинд концентрац хамгийн их, өөрчлөлтийн хурд нь тэг байна.", "At that moment the concentration is greatest and its rate of change is zero.")), (H_(3*T), "arith", ("$C''(t) = 0$ тэгшитгэлийг дахин бодоорой.", "Solve $C''(t) = 0$ again.")), (H_(Q(T, 2)), "arith", ("Энэ үед концентрац өссөөр байна.", "At that moment the concentration is still rising."))],
             (f"$C'(t) = {d1}$ хамгийн бага байх агшныг олно. $C''(t) = {d2}$ нь $t = {r}$ үед тэг болж, хасахаас нэмэх рүү шилжинэ. Иймд тэнд $C'$ хамгийн бага, концентрац хамгийн хурдан буурна.", f"We need the moment when $C'(t) = {d1}$ is least. $C''(t) = {d2}$ is zero at $t = {r}$ and goes from minus to plus. So $C'$ is least there and the concentration falls fastest."),
             ("Хамгийн хурдан буурна гэдэг нь $C'(t)$ хамгийн бага гэсэн үг.", "Falling fastest means that $C'(t)$ is least."),
             [f"Eq(simplify(diff({ss(e)}, x, 2).subs(x, {r})), 0)", f"diff({ss(e)}, x).subs(x, {r}) < 0", f"diff({ss(e)}, x, 3).subs(x, {r}) > 0"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Функц ба уламжлалынх нь графикийг хамтад нь унших", "Reading a function through its derivative"),
          ("Аль функцийн график өгөгдсөнийг эхлээд хараарай: $f$ үү, $f'$ үү?", "First see whose graph is given: that of $f$ or that of $f'$."),
          ("$f'$-ийн график, хүснэгтээс $f$-ийн тухай дүгнэлт гаргах.", "Draw conclusions about $f$ from the graph or a table of $f'$."),
          ("$f'$ тэмдгээ солих газар $f$ экстремумтай. $f'$ өөрөө экстремумтай газар $f$ нугаралтын цэгтэй.", "Where $f'$ changes sign, $f$ has an extremum. Where $f'$ itself has an extremum, $f$ has an inflection point."))


@E_.kind("figure", 1, [(4 - X**2/2, 2, 1), (X**2/2 - 3, 2, 4), (3 - X**2/4, -2, 1)])
def _(e, a, v):
    m, s = e.subs(X, a), sp.diff(e, X).subs(X, a)
    b = v - m*a
    br = "-" if m == -1 else str(m)
    return P(f"Зурагт $y = f'(x)$ функцийн график байна. $f({a}) = {v}$ бол $y = f(x)$ функцийн графикт $x = {a}$ абсцисстай цэгт татсан шүргэгчийн тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"The figure shows the graph of $y = f'(x)$, and $f({a}) = {v}$. Write the equation of the tangent to the graph of $y = f(x)$ at $x = {a}$ in the form $y = mx + b$.",
             L(m, b), [(L(s, v - s*a), "read-as-f", ("Зурсан графикийн налалтыг авчээ. Тэр нь $f''$. Харин $f'$-ийн утга нь тэр графикийн өндөр юм.", "This uses the slope of the drawn graph, which is $f''$. The value of $f'$ is the height of that graph.")), (L(s, m - s*a), "read-as-f", ("Энэ бол зурсан графикт өөрт нь татсан шүргэгч. $f$-ийн графикт татсан шүргэгчийг асуусан.", "That is the tangent to the drawn graph itself. The tangent to the graph of $f$ is asked for.")), (L(m, v), "arith", (f"Шүргэгч $({a},\\ {v})$ цэгийг дайрна, $(0,\\ {v})$ цэгийг биш.", f"The tangent passes through $({a},\\ {v})$, not through $(0,\\ {v})$."))],
             (f"Графикаас $f'({a}) = {m}$. Шүргэгч: $y - {v} = {br}(x {sg(-a)})$, өөрөөр хэлбэл $y = {lin(m, b)}$.", f"From the graph $f'({a}) = {m}$. The tangent is $y - {v} = {br}(x {sg(-a)})$, that is $y = {lin(m, b)}$."),
             ("Налалтыг зургаас, цэгийг өгүүлбэрээс авна.", "Take the slope from the figure and the point from the text."),
             [f"Eq({ss(e)}.subs(x, {a}), {m})", f"Eq({m}*({a})+({b}), {v})"], fig=fig(lam(e)))


@E_.kind("figure", 2, [(X - 1, (X+3)*(X-1)*(X-4)/8, "max", 1, (-3, 4)), (1 - X/2, -(X+4)*(X+2)*(X-2)/8, "min", -2, (-4, 2)), (X/2 + 1, -(X+2)*(X-4)/4, "max", 4, (-2,))])
def _(g, d, k, r, oth):
    f, fd = sp.expand(g + d), lam(d)
    up = lambda t: fd(t - .01) > 0 > fd(t + .01)
    assert up(r) == (k == "max") and all(up(t) != up(r) for t in oth)
    ok, K = "max" if k == "min" else "min", KIND[k]
    wr = [(xs(t), "max-min", (f"$x = {t}$ дээр $f'$ ба $g'$-ийн зөрүү эсрэгээр тэмдгээ солино. Тэнд $h$ локал {KIND[ok][0]}той.", f"At $x = {t}$ the difference of $f'$ and $g'$ changes sign the other way. There $h$ has a local {KIND[ok][1]}.")) for t in oth]
    zg = sp.solve(g, X)[0]
    wr += [(xs(zg if zg != r else 0), "read-as-f", ("Графикууд хоорондоо хаана огтлолцох нь чухал, тэнхлэгийг хаана огтлох нь биш.", "What matters is where the graphs cross each other, not where they cross an axis.")), *[(xs(t), "arith", ("Хоёр графикийн огтлолцлын цэгийг дахин уншаарай.", "Read the crossing point of the two graphs again.")) for t in (r + 1, r - 1)]]
    G = (-6, 6)
    a, b = (("дээр", "above"), ("доор", "below")) if k == "max" else (("доор", "below"), ("дээр", "above"))
    return P(f"Зурагт $y = f'(x)$ (улбар шар) ба $y = g'(x)$ (цэнхэр) функцүүдийн график байна. Графикууд зургаас гадуур огтлолцохгүй. $h(x) = f(x) - g(x)$ функц локал {K[0]}той байх $x$-ийг олоорой.", f"The figure shows the graphs of $y = f'(x)$ (orange) and $y = g'(x)$ (blue). The graphs do not cross outside the figure. Find the $x$ at which $h(x) = f(x) - g(x)$ has a local {K[1]}.",
             xs(r), wr, (f"$h'(x) = f'(x) - g'(x)$. $x = {r}$ цэгийн зүүн талд улбар шар график цэнхрийн {a[0]}, баруун талд нь {b[0]} байна. $h'$ {'нэмэхээс хасах' if k == 'max' else 'хасахаас нэмэх'} болох тул $h$ тэнд локал {K[0]}той.", f"$h'(x) = f'(x) - g'(x)$. Left of $x = {r}$ the orange graph is {a[1]} the blue one, right of it {b[1]}. So $h'$ goes from {'plus to minus' if k == 'max' else 'minus to plus'} and $h$ has a local {K[1]} there."),
             ("$h'(x)$ хаана тэг болж, хоёр талд нь ямар тэмдэгтэй вэ?", "Where is $h'(x)$ zero, and what sign has it on each side?"),
             [f"Eq({ss(f)}.subs(x, {r}), {ss(g)}.subs(x, {r}))", f"{ss(sp.expand(d))}.subs(x, {S(r - Q(1, 10))}) {'>' if k == 'max' else '<'} 0", f"{ss(sp.expand(d))}.subs(x, {S(r + Q(1, 10))}) {'<' if k == 'max' else '>'} 0"],
             fig=plane(**two(curve(lam(f), G, G), curve(lam(g), G, G))))


@E_.kind("figure", 2, [((X+3)*(X-1)**2/4, 1, 2, 2), ((X+4)*X*(X-3)/6, 3, 2, 3), ((X**2-4)**2/8, 0, 3, 2)])
def _(e, a, b, z):
    assert crosses(lam(e), -5, 5) == a and crosses(lam(sp.diff(e, X)), -5, 5) == b
    turn = ("$f'$-ийн график хэдэн удаа эргэж байгааг дахин тоолоорой.", "Count again how often the graph of $f'$ turns.")
    wr = [(pr(b, a), "read-as-f", ("Хоёр тоог сольжээ. $f'$ эргэх цэг бол $f$-ийн нугаралт.", "The two numbers are swapped. Where $f'$ turns, $f$ has an inflection."))]
    if z != a:
        wr.append((pr(z, b), "touch", ("$f'$ тэнхлэгийг зөвхөн шүргэсэн цэгийг экстремум гэж тоолжээ.", "A point where $f'$ only touches the axis was counted as an extremum.")))
    wr += [(pr(a, b - 1), "missing", turn), (pr(a, b + 1), "arith", turn)]
    return P("Зурагт $y = f'(x)$ функцийн график байна. Зурагт харагдаж байгаа хэсэгт $f$ хэдэн экстремум цэгтэй, хэдэн нугаралтын цэгтэй вэ? (экстремум цэгийн тоо, нугаралтын цэгийн тоо) гэсэн хосоор бичээрэй.", "The figure shows the graph of $y = f'(x)$. On the part shown in the figure, how many extreme points and how many inflection points does $f$ have? Write the pair (number of extreme points, number of inflection points).",
             pr(a, b), wr, (f"$f'$ тэмдгээ солих цэгийн тоо ${a}$, энэ нь $f$-ийн экстремум цэгийн тоо. $f'$-ийн график ${b}$ удаа эргэнэ. Тэнд $f''$ тэмдгээ солих тул $f$-ийн нугаралтын цэг ${b}$.", f"The number of sign changes of $f'$ is ${a}$, and this is the number of extreme points of $f$. The graph of $f'$ turns ${b}$ times. There $f''$ changes sign, so $f$ has ${b}$ inflection points."),
             ("Нэг тоонд $f'$-ийн тэмдэг, нөгөөд нь $f'$-ийн өсөлт, бууралт хэрэгтэй.", "One number needs the sign of $f'$, the other its rise and fall."),
             [f"Eq(Poly({ss(sp.expand(sp.diff(e, X)))}, x).count_roots(-5, 5), {b})", f"Eq({a}, {odd_roots(e)})"], fig=fig(lam(e)))


@E_.kind("figure", 2, [((6, 1, -2, -1, 3, 5), 2), ((-3, 2, 4, -1, -5, 1), 3), ((5, 2, 1, 3, -2, -4), 1)])
def _(v, r):
    ch = [i for i in range(5) if v[i]*v[i+1] < 0]
    assert len(ch) == r
    again = ("Хөрш хоёр утга эсрэг тэмдэгтэй байх завсруудыг нэг бүрчлэн тоолоорой.", "Count one by one the steps where two neighbouring values have opposite signs.")
    neg = sum(1 for q in v if q < 0)
    pool = [(n(neg), "arith", ("Энэ бол $f'$-ийн сөрөг утгын тоо. Тэмдэг хэдэн удаа солигдсоныг тоолно.", "That is how many values of $f'$ are negative. Count how often the sign changes."))] if neg != r else []
    pool += [(n(j), "arith", again) for j in (0, 1, 2, 3, 4) if j not in (r, neg)]
    t = table(["$x$", *map(n, range(6))], [["$f'(x)$", *map(n, v)]])
    lst = ", ".join(f"${i} < x < {i+1}$" for i in ch)
    return P(f"$f'$ тасралтгүй функц бөгөөд зарим утгыг нь хүснэгтэд өгөв. $0 < x < 5$ завсарт $f$ хамгийн цөөндөө хэдэн экстремум цэгтэй байх вэ?{t}", f"The function $f'$ is continuous, and the table gives some of its values. What is the least number of extreme points that $f$ can have on $0 < x < 5$?{t}",
             n(r), pool, (f"$f'$ тасралтгүй тул тэмдэг нь солигдох завсар бүрт тэгийг дайрна: {lst}. Ийм завсар бүрт дор хаяж нэг экстремум байх тул хамгийн цөөндөө ${r}$.", f"As $f'$ is continuous, it passes through zero wherever its sign changes: {lst}. Each such interval holds at least one extremum, so the least number is ${r}$."),
             ("Тасралтгүй функц эерэг утгаас сөрөг утга руу очихдоо юуг дайрах вэ?", "What must a continuous function pass on its way from a positive to a negative value?"),
             [f"Eq({'+'.join(f'Piecewise((1, {a}*({b}) < 0), (0, True))' for a, b in zip(v, v[1:]))}, {r})"])


@E_.kind("figure", 3, [(X*(X-2)*(X-5)/3, "max", (-2, 2),
                        [(xs(2), "missing", ("$f$ тэгш функц. $x < 0$ талыг бас хараарай.", "$f$ is even. Look at the side $x < 0$ too.")), (xs(-5, 0, 5), "max-min"), (xs(-2, 0, 2), "example", ("$0$-ийн баруун талд $f' > 0$, зүүн талд нь $f' < 0$. Тэнд минимум байна.", "Right of $0$ we have $f' > 0$, and left of it $f' < 0$. There is a minimum there."))],
                        ("$x > 0$ үед $f'$ зөвхөн $x = 2$ дээр нэмэхээс хасах болно. $f$-ийн график $y$ тэнхлэгийн хувьд тэгш хэмтэй тул $x = -2$ дээр мөн максимум байна. $x = 0$ дээр $f'$ хасахаас нэмэх болох тул минимум.", "For $x > 0$, $f'$ goes from plus to minus only at $x = 2$. The graph of $f$ is symmetric about the $y$-axis, so $x = -2$ is a maximum too. At $x = 0$, $f'$ goes from minus to plus: a minimum.")),
                       (-X*(X-3)*Q(3, 4), "min", (0,),
                        [(xs(-3, 3), "max-min"), (xs(3), "max-min"), (xs(-3, 0, 3), "example", ("Сэжигтэй цэг бүрийг бичжээ. $x = 3$ дээр $f'$ нэмэхээс хасах болж байна.", "All the critical points were written. At $x = 3$, $f'$ goes from plus to minus."))],
                        ("$0$-ийн баруун талд $f' > 0$ тул $f$ өснө. Тэгш хэмээр зүүн талд нь $f$ буурна. Иймд $x = 0$ дээр локал минимум. $x = 3$ ба $x = -3$ дээр максимум байна.", "Right of $0$, $f' > 0$, so $f$ rises. By symmetry $f$ falls on the left of $0$. So there is a local minimum at $x = 0$. At $x = 3$ and $x = -3$ there are maxima.")),
                       (-X*(X-1)*(X-4)/2, "max", (-4, 0, 4),
                        [(xs(4), "missing", ("$f$ тэгш функц. $x < 0$ талыг ба $x = 0$ цэгийг бас хараарай.", "$f$ is even. Look at the side $x < 0$ and at the point $x = 0$ too.")), (xs(-1, 1), "max-min"), (xs(-4, 4), "missing", ("$0$-ийн баруун талд $f' < 0$. Тэгш хэмээр зүүн талд нь $f' > 0$.", "Right of $0$ we have $f' < 0$. By symmetry $f' > 0$ on the left."))],
                        ("$x > 0$ үед $f'$ зөвхөн $x = 4$ дээр нэмэхээс хасах болно, тэгш хэмээр $x = -4$ бас максимум. $0$-ийн баруун талд $f' < 0$, зүүн талд нь $f' > 0$ тул $x = 0$ дээр ч максимум байна.", "For $x > 0$, $f'$ goes from plus to minus only at $x = 4$, and by symmetry $x = -4$ is a maximum too. Right of $0$ we have $f' < 0$ and left of it $f' > 0$, so $x = 0$ is a maximum as well."))])
def _(e, k, r, wr, why):
    F1 = lam(sp.integrate(e, X))
    ev = lambda t: F1(abs(t))
    hit = lambda a, b, c: b > a and b > c if k == "max" else b < a and b < c
    assert tuple(t for t in range(-5, 6) if hit(ev(t - .05), ev(t), ev(t + .05))) == r
    K, more, less = KIND[k], ">" if k == "max" else "<", "<" if k == "max" else ">"
    return P(f"$f$ тэгш функц, өөрөөр хэлбэл $f(-x) = f(x)$. Зурагт $y = f'(x)$ функцийн графикийн зөвхөн $x \\ge 0$ хэсэг байна. Зургаас гадуур $f'$ тэг болохгүй. $f$ функц локал {K[0]}той байх бүх $x$-ийг олоорой.", f"The function $f$ is even: $f(-x) = f(x)$. The figure shows the graph of $y = f'(x)$ only for $x \\ge 0$. Beyond the figure $f'$ is not zero. Find every $x$ at which $f$ has a local {K[1]}.",
             xs(*r), wr, (f"$f'(-x) = -f'(x)$. {why[0]}", f"$f'(-x) = -f'(x)$. {why[1]}"),
             ("Тэгш функцийн уламжлал сондгой функц. Зүүн талын $f'$-ийн тэмдгийг бодоорой.", "The derivative of an even function is odd. Work out the sign of $f'$ on the left."),
             [f"{ss(e)}.subs(x, {S(t - Q(1, 10))}) {more} 0" for t in r if t > 0] + [f"{ss(e)}.subs(x, {S(t + Q(1, 10))}) {less} 0" for t in r if t >= 0],
             fig=fig(lam(e), dom=(0, 6)))


@E_.kind("figure", 3, [(1, -1, 3, 1, 3, "min"), (1, -3, 1, -2, -3, "max"), (-1, -3, 1, 4, -3, "min")])
def _(s, p, q, d, a, k):
    e = sp.expand(s*(X-p)*(X-q))
    f = sp.expand(sp.integrate(e, X) + d)
    r, other = f.subs(X, a), f.subs(X, p if a == q else q)
    v = Q(p+q, 2)
    co, cf, K = sp.Poly(e, X).all_coeffs(), pol(sp.Poly(f, X).all_coeffs()), KIND[k]
    assert (sp.diff(e, X).subs(X, a) > 0) == (k == "min")
    return P(f"$f$ нь гуравдугаар зэргийн олон гишүүнт, $f(0) = {d}$. Зурагт $y = f'(x)$ функцийн график, түүний орой $A$-ийн хамт байна. $f$-ийн локал {K[0]}ын утгыг олоорой.", f"$f$ is a polynomial of the third degree with $f(0) = {d}$. The figure shows the graph of $y = f'(x)$ with its vertex $A$. Find the value of the local {K[1]} of $f$.",
             n(r), [(n(r - d), "arith", (f"$f(0) = {d}$ гэдгийг орхижээ.", f"The condition $f(0) = {d}$ was left out.")), (n(a), "x-not-value"), (n(other), "max-min"), (n(e.subs(X, v)), "read-as-f", ("Энэ бол $A$ цэгийн өндөр, $f'$-ийн утга. $f$-ийн утгыг асуусан.", "That is the height of $A$, a value of $f'$. A value of $f$ is asked for."))],
             (f"Графикаас $f'(x) = {pol(co)}$. $f(x) = ax^3 + bx^2 + cx {sg(d)}$ гэвэл $f'(x) = 3ax^2 + 2bx + c$. Коэффициентүүдийг тэнцүүлбэл $f(x) = {cf}$. $x = {a}$ дээр $f'$ {'хасахаас нэмэх' if k == 'min' else 'нэмэхээс хасах'} болно: $f({a}) = {r}$.", f"From the graph $f'(x) = {pol(co)}$. If $f(x) = ax^3 + bx^2 + cx {sg(d)}$, then $f'(x) = 3ax^2 + 2bx + c$. Matching coefficients gives $f(x) = {cf}$. At $x = {a}$ the derivative goes from {'minus to plus' if k == 'min' else 'plus to minus'}: $f({a}) = {r}$."),
             ("$f'$-ийн томьёог графикаас бичээд $3ax^2 + 2bx + c$-тэй тэнцүүлээрэй.", "Write the formula of $f'$ from the graph and compare it with $3ax^2 + 2bx + c$."),
             [f"Eq({ss(f)}.subs(x, {a}), {r})", f"Eq(expand(diff({ss(f)}, x) - ({s})*(x-({p}))*(x-({q}))), 0)", f"Eq({ss(f)}.subs(x, 0), {d})"],
             fig=fig(lam(e), points=[(float(v), float(e.subs(X, v)), "A")]))


# ---------------------------------------------------------------- F
Fp = Part("F", 3, ("Графикийн хэлбэр ба шийдийн тоо", "The shape of a graph and the number of solutions"),
          ("$f(x) = k$ тэгшитгэлийн шийдийн тоо нь $y = k$ шулуун графиктай хэдэн удаа уулзахтай тэнцүү.", "The number of solutions of $f(x) = k$ is how often the line $y = k$ meets the graph."),
          ("Экстремум, үзүүрийн төлөв, тасралтаас шийдийн тоо ба параметрийг олох.", "Find the number of solutions and parameters from extrema, end behaviour and breaks."),
          ("Экстремумын утгууд ба хязгаарууд нь шийдийн тоо өөрчлөгдөх $k$-г өгнө. Дан өсөх эсвэл дан буурах хэсэг бүрт хамгийн ихдээ нэг шийд байна.", "The extreme values and the limits give the $k$ at which the number of solutions changes. On each stretch where $f$ only rises or only falls there is at most one solution."))


@Fp.kind("figure", 1, [((X**3 - 12*X)/4, (-4, 4), 3, 7, [(9, ("$k = 4$ ба $k = -4$ үед шулуун графиктай ердөө хоёр цэгт уулзана.", "For $k = 4$ and $k = -4$ the line meets the graph at only two points.")), (8, ("Нэг захын утгыг илүү тоолжээ.", "One end value was counted by mistake.")), (6, ("$k = 0$-ийг орхисон эсэхээ шалгаарай.", "Check whether $k = 0$ was left out."))]),
                       ((X**4 - 8*X**2)/4 + 1, (-3, 3), 4, 3, [(5, ("$k = 1$ үед гурван, $k = -3$ үед хоёр цэгт уулзана. Эдгээрийг тоолохгүй.", "For $k = 1$ there are three common points and for $k = -3$ two. These are not counted.")), (4, ("Нэг захын утгыг илүү тоолжээ.", "One end value was counted by mistake.")), (2, ("Нэг бүхэл тоог орхижээ.", "One integer was left out."))]),
                       ((X**3 - 12*X)/4, (0, 4), 2, 4, [(3, ("$k = 0$ үед ч хоёр цэгт уулзана. Үзүүр нь графикт орно.", "For $k = 0$ there are two common points as well. The end point belongs to the graph.")), (5, ("$k = -4$ үед шулуун графикт ердөө нэг цэгт хүрнэ.", "For $k = -4$ the line meets the graph at only one point.")), (8, ("$k > 0$ үед ердөө нэг цэгт уулзана.", "For $k > 0$ there is only one common point."))])])
def _(e, dom, m, r, wr):
    cnt = lambda k: len([t for t in set(sp.Poly(sp.expand(e - k), X).real_roots()) if dom[0] <= t <= dom[1]])
    ok = [k for k in range(-9, 10) if cnt(k) == m]
    assert len(ok) == r, ok
    lst = ", ".join(f"${k}$" for k in ok)
    word = {2: ("хоёр", "two"), 3: ("гурван", "three"), 4: ("дөрвөн", "four")}[m]
    return P(f"Зурагт ${dom[0]} \\le x \\le {dom[1]}$ үед тодорхойлогдсон $y = f(x)$ функцийн график бүтнээрээ байна. Хэдэн бүхэл тоо $k$-д $f(x) = k$ тэгшитгэл яг {word[0]} ялгаатай шийдтэй вэ?", f"The figure shows the whole graph of a function $y = f(x)$ defined for ${dom[0]} \\le x \\le {dom[1]}$. For how many integers $k$ does $f(x) = k$ have exactly {word[1]} different solutions?",
             n(r), [(n(a), "arith", b) for a, b in wr],
             (f"$y = k$ хэвтээ шулууныг дээш, доош гүйлгэнэ. Графиктай яг {word[0]} цэгт уулзах бүхэл $k$: {lst}. Нийт ${r}$.", f"Slide the horizontal line $y = k$ up and down. The integers $k$ for which it meets the graph at exactly {word[1]} points: {lst}. That is ${r}$ in all."),
             ("Экстремум ба үзүүрүүдийн өндөрт огтлолцлын тоо өөрчлөгдөнө. Тэр өндрүүдийг тусад нь шалгаарай.", "The number of common points changes at the heights of the extrema and the ends. Check those heights separately."),
             [f"Eq(Poly({ss(sp.expand(e - k))}, x).count_roots({dom[0]}, {dom[1]}), {m})" for k in ok],
             fig=fig(lam(e), y=(-6, 6), dom=dom))


@Fp.kind("figure", 2, [((X+4)*(X+1)*(X-3)/6, 3, 0), ((X+2)**2*(X-3)/6, 1, 1), ((X+3)*(X-1)**2*(X-4)/12, 2, 1)])
def _(e, c, t):
    assert odd_roots(e) == c
    r = c + 1
    # some function with this derivative really has r zeros, and none has more
    F0 = sp.integrate(e, X)
    best = max(crosses(lam(F0 + k), -14, 14, 3000) for k in [-8 + i*.05 for i in range(400)])
    assert best == r, (best, r)
    pool = [(n(c), "read-as-f", ("Энэ бол $f$-ийн экстремум цэгийн тоо. Дан өсөх, дан буурах хэсгийн тоо түүнээс нэгээр олон.", "That is the number of extreme points of $f$. The number of stretches is one more than that."))]
    if t:
        pool.append((n(r + 1), "touch", ("$f'$ тэнхлэгийг шүргээд буцах цэг дээр $f$ чиглэлээ солихгүй.", "Where $f'$ only touches the axis, $f$ does not turn.")))
    pool += [(n(j), "arith", ("$f$ хэдэн хэсэгт дан өсөх эсвэл дан буурахыг тоолоорой.", "Count on how many stretches $f$ only rises or only falls.")) for j in (5, 6, 0) if j not in (r, c)]
    ch = f"${c}$ times" if c > 1 else "only once"
    return P("Зурагт $y = f'(x)$ функцийн график байна. Зургаас гадуур $f'$ тэг болохгүй. $f(x) = 0$ тэгшитгэл хамгийн олондоо хэдэн ялгаатай шийдтэй байж болох вэ?", "The figure shows the graph of $y = f'(x)$. Outside the figure $f'$ is not zero. What is the greatest number of different solutions that $f(x) = 0$ can have?",
             n(r), pool, (f"$f'$-ийн тэмдэг {f'${c}$ удаа' if c > 1 else 'ганц удаа'} солигдох тул тоон шулуун $f$ дан өсөх эсвэл дан буурах ${r}$ хэсэгт хуваагдана. Хэсэг бүрт хамгийн ихдээ нэг шийд байх тул нийт ${r}$ хүртэл шийдтэй байж болно.", f"$f'$ changes sign {ch}, so there are ${r}$ stretches on which $f$ only rises or only falls. Each holds at most one solution, so there can be up to ${r}$."),
             ("$f$ дан өсөх хэсэгт $f(x) = 0$ хэдэн шийдтэй байж болох вэ?", "How many solutions can $f(x) = 0$ have on a stretch where $f$ only rises?"),
             [f"Eq({odd_roots(e)} + 1, {r})"] + [f"Eq({ss(sp.expand(e))}.subs(x, {q}), 0)" for q, _m in sp.Poly(sp.expand(e), X).real_roots(multiple=False)], fig=fig(lam(e)))


@Fp.kind("reverse", 2, [("x^3 - 12x + k", 12, 1, 16, 2), ("x^3 - 3x + k", 3, -1, 2, 1), ("x^3 - 27x + k", 27, 1, 54, 3)])
def _(t, c, s, v, a):
    up = s > 0
    lo, hi = (0, v) if up else (-v, 0)
    for k in (lo + Q(1, 3), hi - Q(1, 3), Q(lo+hi, 2)):
        rr = sp.Poly(X**3 - c*X + k, X).real_roots()
        assert len(rr) == 3 and sum(1 for z in rr if z > 0) == (2 if up else 1)
    w = ("нэг сөрөг, хоёр ялгаатай эерэг", "one negative and two different positive") if up else ("нэг эерэг, хоёр ялгаатай сөрөг", "one positive and two different negative")
    c1 = f"$f(0) = k > 0$, $f({a}) = k - {v} < 0$" if up else f"$f(0) = k < 0$, $f(-{a}) = k + {v} > 0$"
    return P(f"${t} = 0$ тэгшитгэл {w[0]} шийдтэй байх $k$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"Write all values of $k$ for which ${t} = 0$ has {w[1]} solutions, as a double inequality.",
             I(lo, hi, "k"), [(I(-v, v, "k"), "half", ("Энэ бол гурван ялгаатай шийд байх нөхцөл. Шийдүүдийн тэмдгийг харгалзаагүй байна.", "That is the condition for three different solutions. The signs of the solutions were not used.")), (I(-hi, -lo, "k"), "sign", ("$x = 0$ үеийн утгын тэмдгийг дахин шалгаарай.", "Check the sign of the value at $x = 0$ again.")), (f"$k {'>' if up else '<'} 0$", "half", ("$k$-ийн нөгөө хязгаар бас бий. Экстремумын утгыг ашиглаарай.", "There is a bound for $k$ on the other side too. Use the extreme value."))],
             (f"$f(x) = {t}$ функцийн экстремум $x = \\pm {a}$ дээр: $f(-{a}) = k + {v}$, $f({a}) = k - {v}$. Хоёр {'эерэг' if up else 'сөрөг'} шийд байхын тулд {c1.replace(', ', ' ба ')} байна. Иймд ${lo} < k < {hi}$.", f"The extrema of $f(x) = {t}$ are at $x = \\pm {a}$: $f(-{a}) = k + {v}$, $f({a}) = k - {v}$. For two {'positive' if up else 'negative'} solutions we need {c1.replace(', ', ' and ')}. So ${lo} < k < {hi}$."),
             ("Экстремумын утгаас гадна $x = 0$ үеийн утгыг ашиглаарай.", "Besides the extreme values, use the value at $x = 0$."),
             [f"Eq(({a})**3-{c}*{a}, {-v})", f"Eq(3*({a})**2, {c})", f"Eq(Poly(x**3-{c}*x+({S(Q(lo+hi, 2))}), x).count_roots(0, oo), {2 if up else 1})", f"Eq(Poly(x**3-{c}*x+({S(Q(lo+hi, 2))}), x).count_roots(), 3)"])


@Fp.kind("reverse", 3, [("xe^{-x}", X*sp.exp(-X), 2, 1, "\\frac{1}{e}", 1/sp.E, "e^{-x}(1 - x)"), ("x^2e^{-x}", X**2*sp.exp(-X), 3, 2, "\\frac{4}{e^2}", 4/sp.E**2, "xe^{-x}(2 - x)"), ("xe^{-\\frac{x}{3}}", X*sp.exp(-X/3), 2, 3, "\\frac{3}{e}", 3/sp.E, "\\frac{1}{3}e^{-\\frac{x}{3}}(3 - x)")])
def _(t, e, N, a, vt, v, d):
    v_ = float(v)
    for q, same in ((.02, 1), (.5, 1), (.98, 1), (-.5, 0), (1.02, 0)):
        assert (crosses(lam(e - q*v_), -3, 60, 60000) == N) == bool(same)
    W1 = {2: ("хоёр", "two"), 3: ("гурван", "three")}[N]
    A3 = lambda p, q: f"${p} < k < {q}$"
    low = ("$x < 0$ үед $f(x) < 0$ бөгөөд $x \\to -\\infty$ үед $f(x) \\to -\\infty$.", "For $x < 0$ we have $f(x) < 0$, and $f(x) \\to -\\infty$ as $x \\to -\\infty$.") if N == 2 else ("$x = 0$ дээр локал минимум $0$, $x \\to -\\infty$ үед $f(x) \\to \\infty$.", "At $x = 0$ there is a local minimum $0$, and $f(x) \\to \\infty$ as $x \\to -\\infty$.")
    return P(f"$f(x) = {t}$. $x \\to \\infty$ үед $f(x) \\to 0$ гэдгийг ашиглаж болно. $f(x) = k$ тэгшитгэл яг {W1[0]} ялгаатай шийдтэй байх $k$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй. $e$-г хариундаа үлдээгээрэй.", f"Let $f(x) = {t}$. You may use that $f(x) \\to 0$ as $x \\to \\infty$. Write all values of $k$ for which $f(x) = k$ has exactly {W1[1]} different solutions, as a double inequality. Leave $e$ in your answer.",
             A3(0, vt), [(f"$k < {vt}$", "half", ("$k \\le 0$ үед ийм олон шийд байхгүй. График баруун талдаа $x$ тэнхлэгээс дээш үлдэнэ.", "For $k \\le 0$ there are not that many solutions. On the right the graph stays above the $x$-axis.")), (A3(0, a), "x-not-value", ("Экстремум цэгийн $x$-ийг авчээ. Тэнд функцийн утгыг бодоорой.", "This is the $x$ of the extreme point. Work out the value of the function there.")), (f"$k > {vt}$", "opposite", ("$k$ локал максимумын утгаас их бол шулуун графикийн баруун хэсгийн дээгүүр өнгөрнө.", "If $k$ is above the local maximum, the line passes over the right part of the graph."))],
             (f"$f'(x) = {d}$. $x = {a}$ дээр локал максимум, утга нь ${vt}$. {low[0]} $x \\to \\infty$ үед график $x$ тэнхлэг рүү дээрээс нь ойртоно. Иймд {A3(0, vt)} үед яг {W1[0]} шийдтэй.", f"$f'(x) = {d}$. There is a local maximum at $x = {a}$ with value ${vt}$. {low[1]} As $x \\to \\infty$ the graph comes down to the $x$-axis from above. So there are exactly {W1[1]} solutions for {A3(0, vt)}."),
             ("Локал максимумын утгыг олоод графикийг тоймлон зураарай.", "Find the value of the local maximum and sketch the graph."),
             [f"Eq(diff({ss(e)}, x).subs(x, {a}), 0)", f"Eq(simplify({ss(e)}.subs(x, {a}) - {ss(v)}), 0)", f"Eq(limit({ss(e)}, x, oo), 0)"])


BREAK = lambda mn, en: (f"$f' > 0$ боловч график {mn} тасарна. Хэсэг бүрийг тусад нь тоолно.", f"$f' > 0$, but the graph is broken {en}. Count each piece separately.")
ENDS = ("Хэсэг бүрийн хоёр захад $f(x)$ аль тийш явахыг хараарай.", "Look at where $f(x)$ goes at both ends of each piece.")


@Fp.kind("multi-step", 4, [("x - \\frac{1}{x} - \\frac{1}{x - 4}", 7, X - 1/X - 1/(X-4), [(-40, 0), (0, 4), (4, 40)], ("$x \\ne 0$ ба $x \\ne 4$", "$x \\ne 0$ and $x \\ne 4$"), "1 + \\frac{1}{x^2} + \\frac{1}{(x - 4)^2}",
                            [(1, BREAK("$x = 0$ ба $x = 4$ дээр", "at $x = 0$ and $x = 4$")), (0, ENDS), (2, ("Нэг хэсгийг орхижээ. График хэдэн газар тасарч байна вэ?", "One piece is missing. In how many places is the graph broken?"))]),
                           ("2x + \\sin x", 30, 2*X + sp.sin(X), [(-40, 40)], None, "2 + \\cos x",
                            [(0, ("$x$ ихсэхэд $f(x)$ хязгааргүй өснө, тиймээс шийд бий.", "$f(x)$ grows without bound with $x$, so there is a solution.")), (2, ("$f'(x) = 0$ байх цэг бий юу? $\\cos x$-ийн хамгийн бага утгыг хараарай.", "Is there a point with $f'(x) = 0$? Look at the least value of $\\cos x$.")), (3, ("$\\sin x$ савлах боловч $f$ нэг ч удаа буурахгүй.", "$\\sin x$ goes up and down, but $f$ never falls."))]),
                           ("\\ln x - \\frac{1}{x - 3}", 2, sp.log(X) - 1/(X-3), [(0, 3), (3, 60)], ("$x > 0$ ба $x \\ne 3$", "$x > 0$ and $x \\ne 3$"), "\\frac{1}{x} + \\frac{1}{(x - 3)^2}",
                            [(1, BREAK("$x = 3$ дээр", "at $x = 3$")), (0, ENDS), (3, ("$x < 0$ үед $\\ln x$ тодорхойлогдохгүй тул тэнд график байхгүй.", "$\\ln x$ is not defined for $x < 0$, so there is no graph there."))])])
def _(t, k, e, iv, dom, d, wr):
    f, fd, r = lam(e - k), lam(sp.diff(e, X)), len(iv)
    for a, b in iv:
        assert crosses(f, a + 1e-6, b - 1e-6, 40000) == 1 and all(fd(a + (b-a)*(i+.5)/2000) > 0 for i in range(2000))
    if dom:
        w = {3: ("гурван", "three"), 2: ("хоёр", "two")}[r]
        why = (f"$f'(x) = {d} > 0$. Тодорхойлогдох муж: {dom[0]}, тиймээс график {w[0]} хэсэгтэй. Хэсэг бүрт $f$ хязгааргүй бага утгаас хязгааргүй их утга хүртэл өсөх тул ${k}$ утгыг яг нэг удаа авна. Нийт ${r}$ шийд.", f"$f'(x) = {d} > 0$. The domain is {dom[1]}, so the graph has {w[1]} pieces. On each piece $f$ rises from values as low as we like to values as high as we like, so it takes the value ${k}$ exactly once. That makes ${r}$ solutions.")
    else:
        why = (f"$\\cos x \\ge -1$ тул $f'(x) = {d} \\ge 1$. $f$ бүх тоон шулуун дээр өснө. Тасралтгүй бөгөөд хязгааргүй бага, хязгааргүй их утга авах тул ${k}$ утгыг яг нэг удаа авна.", f"As $\\cos x \\ge -1$, $f'(x) = {d} \\ge 1$. So $f$ rises on the whole number line. It is continuous and takes values as low and as high as we like, so it takes the value ${k}$ exactly once.")
    pts = {3: [("-1/100", -40), ("1/100", "399/100"), ("401/100", 40)], 1: [(0, 40)], 2: [("1/100", "299/100"), ("301/100", 60)]}[r]
    g = ss(e - k)
    # opposite signs at the two ends of a piece, and a derivative with no zero, give exactly one solution there
    chk = [f"({g}.subs(x, {S(Q(p))})*{g}.subs(x, {S(Q(q))})).evalf() < 0" for p, q in pts]
    return P(f"$f(x) = {t}$. $f'(x)$-ийн тэмдгийг ашиглаад $f(x) = {k}$ тэгшитгэл хэдэн бодит шийдтэйг олоорой. Шийдийг өөрийг нь олох шаардлагагүй.", f"Let $f(x) = {t}$. Use the sign of $f'(x)$ to find how many real solutions $f(x) = {k}$ has. You do not need to find the solutions.",
             n(r), [(n(a), "arith", b) for a, b in wr], why,
             ("Өсөх функц нэг утгыг хоёр удаа авахгүй. Гэхдээ энэ нь график тасраагүй хэсэгт л үнэн.", "A rising function does not take a value twice. But this holds only on a stretch where the graph is not broken."), chk)


@Fp.kind("reverse", 4, [("x^2", "k\\ln x", "x > 1", "2e", X**2, sp.log(X), 2*sp.E, sp.sqrt(sp.E), "2x = \\frac{k}{x}", "k = 2x^2", "x^2 = 2x^2\\ln x", "x = \\sqrt{e}",
                         [("e", ("Налалтуудыг тэнцүүлэхэд гарах $2$ гэсэн үржигдэхүүнийг орхижээ.", "The factor $2$ from setting the slopes equal was left out.")), ("e^2", ("$\\ln x = \\frac{1}{2}$ болохыг шалгаарай. $x = \\sqrt{e}$ гарна.", "Check that $\\ln x = \\frac{1}{2}$, which gives $x = \\sqrt{e}$.")), ("\\frac{e}{2}", ("$2$-оор үржүүлэхийн оронд хуваажээ.", "It was divided by $2$ instead of multiplied."))]),
                        ("x^3", "k\\ln x", "x > 1", "3e", X**3, sp.log(X), 3*sp.E, sp.exp(Q(1, 3)), "3x^2 = \\frac{k}{x}", "k = 3x^3", "x^3 = 3x^3\\ln x", "x = \\sqrt[3]{e}",
                         [("e", ("Налалтуудыг тэнцүүлэхэд гарах $3$ гэсэн үржигдэхүүнийг орхижээ.", "The factor $3$ from setting the slopes equal was left out.")), ("e^3", ("$\\ln x = \\frac{1}{3}$ болохыг шалгаарай. $x = \\sqrt[3]{e}$ гарна.", "Check that $\\ln x = \\frac{1}{3}$, which gives $x = \\sqrt[3]{e}$.")), ("\\frac{e}{3}", ("$3$-аар үржүүлэхийн оронд хуваажээ.", "It was divided by $3$ instead of multiplied."))]),
                        ("e^x", "kx^2", "x > 0", "\\frac{e^2}{4}", sp.exp(X), X**2, sp.E**2/4, sp.Integer(2), "e^x = 2kx", "k = \\frac{e^x}{2x}", "e^x = \\frac{xe^x}{2}", "x = 2",
                         [("e", ("$k = e$ үед хоёр муруй хоёр цэгт огтлолцоно, шүргэлцэхгүй.", "For $k = e$ the two curves cross at two points and do not touch.")), ("e^2", ("$x = 2$ дээр $e^2 = 4k$ байна. $4$-т хуваагаагүй байна.", "At $x = 2$ we have $e^2 = 4k$. The division by $4$ is missing.")), ("\\frac{e^2}{2}", ("$k$-г олохдоо $2x$-д хуваана, $x$-д биш.", "To find $k$ divide by $2x$, not by $x$."))])])
def _(f, g, dom, kt, ef, eg, k, x0, q1, q2, q3, q4, wr):
    assert sp.simplify(ef.subs(X, x0) - k*eg.subs(X, x0)) == 0 and sp.simplify((sp.diff(ef, X) - k*sp.diff(eg, X)).subs(X, x0)) == 0
    for m, c in ((.9, 0), (1.1, 2)):
        assert crosses(lam(ef - float(k)*m*eg), 1.0001 if "1" in dom else .02, 12, 40000) == c
    A4 = lambda t: f"$k = {t}$"
    return P(f"$k > 0$. ${dom}$ үед $y = {f}$ ба $y = {g}$ муруй яг нэг ерөнхий цэгтэй бөгөөд тэр цэгт ерөнхий шүргэгчтэй. $k$-г олоорой. $e$-г хариундаа үлдээгээрэй.", f"Let $k > 0$. For ${dom}$ the curves $y = {f}$ and $y = {g}$ have exactly one common point, and they have the same tangent there. Find $k$. Leave $e$ in your answer.",
             A4(kt), [(A4(a), "arith", b) for a, b in wr],
             (f"Ерөнхий цэг дээр налалтууд тэнцүү: ${q1}$, эндээс ${q2}$. Өндрүүд ч тэнцүү: ${q3}$, эндээс ${q4}$. Иймд $k = {kt}$.", f"At the common point the slopes are equal: ${q1}$, so ${q2}$. The heights are equal too: ${q3}$, so ${q4}$. Hence $k = {kt}$."),
             ("Ерөнхий цэгийн $x$ дээр хоёр функцийн утга ч, уламжлал ч тэнцүү.", "At the common point both the values and the derivatives of the two functions are equal."),
             [f"Eq(simplify({ss(ef)}.subs(x, {ss(x0)}) - {ss(k)}*{ss(eg)}.subs(x, {ss(x0)})), 0)", f"Eq(simplify(diff({ss(ef)}, x).subs(x, {ss(x0)}) - {ss(k)}*diff({ss(eg)}, x).subs(x, {ss(x0)})), 0)"])


# ---------------------------------------------------------------- G
G_ = Part("G", 3, ("Хамгийн их, бага утгын бодлого", "Optimization"),
          ("Хэмжигдэхүүнийг нэг хувьсагчаар илэрхийлж, хувьсагчийн завсрыг бичээд уламжлал авна.", "Write the quantity with one variable, note the interval of that variable, then differentiate."),
          ("Өгүүлбэр, зургаас функц зохиож хамгийн их эсвэл бага утгыг олох.", "Build a function from a story or a picture and find its greatest or least value."),
          ("Нэмэлт нөхцөлөөр илүү хувьсагчийг зайлуулна. Ганц сэжигтэй цэг дээр $f'$ тэмдгээ хэрхэн солихыг шалгана.", "Use the extra condition to remove a variable. At the only critical point check how $f'$ changes sign."))


def rect_diag(d):
    p = {"A": (0, 0), "B": (4, 0), "C": (4, 2.6), "D": (0, 2.6)}
    return tuple(geo_fig(p, [polygon("A", "B", "C", "D"), seg("A", "C", f"{d} {u}"), seg("A", "B", "x")], height=150) for u in ("см", "cm"))


@G_.kind("figure", 1, [(10, "P", "2x + 2\\sqrt{100 - x^2}", ("периметр $P$", "perimeter $P$"),
                        [("x + \\sqrt{100 - x^2}", ("Периметрт тал бүр хоёр удаа орно.", "Each side comes twice in the perimeter.")), ("2x + 2(10 - x)", ("Нөгөө талыг $10 - x$ гэж авчээ. $10$ бол диагональ, Пифагорын теорем хэрэгтэй.", "The other side was taken as $10 - x$. But $10$ is the diagonal, so Pythagoras is needed.")), ("2x + 2\\sqrt{100 + x^2}", ("Диагональ бол гипотенуз. Катетыг олохдоо квадратуудыг хасна.", "The diagonal is the hypotenuse. To find a leg, subtract the squares."))]),
                       (13, "S", "x\\sqrt{169 - x^2}", ("талбай $S$", "area $S$"),
                        [("\\frac{x\\sqrt{169 - x^2}}{2}", ("Энэ бол диагоналийн нэг талын гурвалжны талбай.", "That is the area of the triangle on one side of the diagonal.")), ("x(13 - x)", ("Нөгөө талыг $13 - x$ гэж авчээ. $13$ бол диагональ, Пифагорын теорем хэрэгтэй.", "The other side was taken as $13 - x$. But $13$ is the diagonal, so Pythagoras is needed.")), ("x\\sqrt{169 + x^2}", ("Диагональ бол гипотенуз. Катетыг олохдоо квадратуудыг хасна.", "The diagonal is the hypotenuse. To find a leg, subtract the squares."))]),
                       (6, "Q", "x^2(36 - x^2)", ("талбайн квадрат $Q$", "square $Q$ of the area"),
                        [("x(36 - x^2)", ("Талбайг бүтнээр нь квадрат зэрэгт дэвшүүлнэ, тиймээс $x$ бас квадрат болно.", "The whole area is squared, so $x$ is squared too.")), ("x^2(6 - x)^2", ("Нөгөө талыг $6 - x$ гэж авчээ. $6$ бол диагональ, Пифагорын теорем хэрэгтэй.", "The other side was taken as $6 - x$. But $6$ is the diagonal, so Pythagoras is needed.")), ("x^2(36 + x^2)", ("Диагональ бол гипотенуз. Катетыг олохдоо квадратуудыг хасна.", "The diagonal is the hypotenuse. To find a leg, subtract the squares."))])])
def _(d, v, r, w, wr):
    o = f"\\sqrt{{{d*d} - x^2}}"
    fin = {"P": f"$P = 2(x + {o}) = {r}$", "S": f"$S = x \\cdot {o}$", "Q": f"$Q = (x \\cdot {o})^2 = {r}$"}[v]
    chk = {"P": "Eq(2*3+2*sqrt(100-9), 6+2*sqrt(91))", "S": "Eq(5*sqrt(169-25), 60)", "Q": "Eq((3*sqrt(36-9))**2, 9*(36-9))"}[v]
    return P(f"Тэгш өнцөгтийн диагональ ${d}$ см, нэг тал нь $x$ см. {w[0][0].upper() + w[0][1:]}-г зөвхөн $x$-ээр илэрхийлсэн функц болгон бичээрэй. Уламжлал авах шаардлагагүй.", f"The diagonal of a rectangle is ${d}$ cm and one side is $x$ cm. Write the {w[1]} as a function of $x$ only. You do not need to differentiate.",
             f"${v} = {r}$", [(f"${v} = {a}$", "arith", b) for a, b in wr],
             (f"Пифагорын теоремоор нөгөө тал нь ${o}$. Иймд {fin}, энд $0 < x < {d}$.", f"By Pythagoras the other side is ${o}$. So {fin}, where $0 < x < {d}$."),
             ("Нөгөө талыг диагональ ба $x$-ээр илэрхийлээрэй.", "Write the other side in terms of the diagonal and $x$."),
             [chk], fig=rect_diag(d))


@G_.kind("reverse", 2, [(48, 4), (12, 2), (27, 3)])
def _(v, t):
    k = 2*t**3
    e = X**2 + Q(k)/X
    assert e.subs(X, t) == v
    return P(f"$k > 0$. $x > 0$ үед $f(x) = x^2 + \\frac{{k}}{{x}}$ функцийн хамгийн бага утга ${v}$. $k$-г олоорой.", f"Let $k > 0$. For $x > 0$ the least value of $f(x) = x^2 + \\frac{{k}}{{x}}$ is ${v}$. Find $k$.",
             n(k), [(n(t), "x-not-value", (f"Энэ бол хамгийн бага утга авах $x$. $k = 2x^3$ гэдгийг ашиглаарай.", f"That is the $x$ of the least value. Use $k = 2x^3$.")), (n(t**3), "arith", ("$f'(x) = 0$ тэгшитгэлээс $2x^3 = k$ гарна. $2$-ыг орхижээ.", "$f'(x) = 0$ gives $2x^3 = k$. The factor $2$ was left out.")), (n(v - 1), "example", ("$x = 1$-ийг орлуулжээ. Хамгийн бага утгыг $x = 1$ дээр авах албагүй.", "This puts in $x = 1$. The least value need not be at $x = 1$."))],
             (f"$f'(x) = 2x - \\frac{{k}}{{x^2}} = 0$ үед $k = 2x^3$. Энэ цэг дээр $f'$ хасахаас нэмэх болох тул утга нь хамгийн бага: $x^2 + 2x^2 = 3x^2 = {v}$. $x = {t}$, $k = {k}$.", f"$f'(x) = 2x - \\frac{{k}}{{x^2}} = 0$ when $k = 2x^3$. There $f'$ goes from minus to plus, so the value is the least: $x^2 + 2x^2 = 3x^2 = {v}$. So $x = {t}$ and $k = {k}$."),
             ("$f'(x) = 0$-ээс $k$-г $x$-ээр илэрхийлээд хамгийн бага утгад орлуулаарай.", "From $f'(x) = 0$ write $k$ in terms of $x$, then put it into the least value."),
             [f"Eq(diff(x**2+{k}/x, x).subs(x, {t}), 0)", f"Eq({t}**2+Rational({k},{t}), {v})", f"diff(x**2+{k}/x, x, 2).subs(x, {t}) > 0"])


@G_.kind("figure", 3, [(4, 2, Q(1, 3)), (5, 3, Q(1, 3)), (3, 3, Q(3, 4))])
def _(a, m, c):
    e = sp.expand(X*(c*(X-a)**2 + m))
    f = lam(e)
    assert all(f(i*.01) < f(i*.01 + .01) for i in range(800))
    top = 24
    kw = dict(x=(0, 8), y=(0, top), xStep=1, yStep=3, paths=curve(f, (0, 8), (0, top)), data=True)
    fg = tuple(plane(xLabel=q, yLabel=w, **kw) for q, w in (("x, тонн", "C, сая ₮"), ("x, tonnes", "C, million ₮")))
    T = lambda v: (f"${v}$ тонн", f"${v}$ tonnes" if v != 1 else "$1$ tonne")
    return P("Зурагт үйлдвэр өдөрт $x$ тонн бүтээгдэхүүн гаргахад гарах зардал $C(x)$-ийн график байна (сая төгрөг). Өдөрт хэдэн тонн үйлдвэрлэвэл нэг тонн бүтээгдэхүүнд ногдох зардал $\\frac{C(x)}{x}$ хамгийн бага байх вэ? Хариу бүхэл тоо.", "The figure shows the cost $C(x)$, in millions of tugriks, of making $x$ tonnes of a product in a day. How many tonnes a day should be made so that the cost per tonne, $\\frac{C(x)}{x}$, is least? The answer is a whole number.",
             T(a), [(T(1), "example", ("Нийт зардал бага ч түүнийг цөөн тоннд хуваана. Хэд хэдэн цэг дээр $\\frac{C(x)}{x}$-ийг бодоорой.", "The total is small, but it is shared by few tonnes. Work out $\\frac{C(x)}{x}$ at several points.")), (T(a - 1), "arith", ("Эхийг графикийн цэгтэй холбосон шулууны налалтыг дахин хараарай. Илүү бага налалт бий.", "Look again at the slope of the line from the origin to the graph. A smaller slope exists.")), (T(8), "example", ("Хамгийн их үйлдвэрлэхэд нэг тонны зардал дахин өсдөг.", "At the largest output the cost per tonne has risen again."))],
             (f"$\\frac{{C(x)}}{{x}}$ нь координатын эхийг графикийн $(x,\\ C(x))$ цэгтэй холбосон шулууны налалт. Энэ налалт шулуун графикийг шүргэх үед хамгийн бага болно. Тэр цэг $({a},\\ {a*m})$, налалт нь ${m}$.", f"$\\frac{{C(x)}}{{x}}$ is the slope of the line from the origin to the point $(x,\\ C(x))$ of the graph. This slope is least when the line is a tangent to the graph. That point is $({a},\\ {a*m})$, with slope ${m}$."),
             ("Координатын эхээс графикийн цэг рүү шулуун татаад налалтыг нь ажиглаарай.", "Draw a line from the origin to a point of the graph and watch its slope."),
             [f"Eq(diff({ss(sp.expand(e/X))}, x).subs(x, {a}), 0)", f"diff({ss(sp.expand(e/X))}, x, 2) > 0", f"Eq({ss(e)}.subs(x, {a}), {a*m})"], fig=fg)


@G_.kind("figure", 3, [(20,), (12,), (24,)])
def _(p):
    r, a = p // 4, (p // 4)**2
    M = lambda v: (f"${v}$ м²", f"${v}$ m²")
    f = geo_fig({"O": (0, 0), "A": (3, 0), "B": (3*math.cos(math.radians(75)), 3*math.sin(math.radians(75)))},
                [arc("O", 3, 0, 75, sector=True), seg("O", "A", "r")], height=160)
    return P(f"Хашааг тойргийн сектор хэлбэртэй барина. Хоёр радиус ба нумын нийт урт ${p}$ м. Хашааны талбай хамгийн ихдээ хэдэн квадрат метр байх вэ?", f"An enclosure has the shape of a sector of a circle. Its two radii and its arc are ${p}$ m long in all. What is the greatest possible area of the enclosure, in square metres?",
             M(a), [(M(2*a), "arith", ("Секторын талбайн томьёоны $\\frac{1}{2}$-ийг орхижээ.", "The factor $\\frac{1}{2}$ in the area of a sector was left out.")), (M(r), "x-not-value", ("Энэ бол радиус. Талбайг асуусан.", "That is the radius. The area is asked for.")), (M(2*r), "arith", ("Энэ бол нумын урт. Талбайг асуусан.", "That is the length of the arc. The area is asked for."))],
             (f"Нумын урт $l = {p} - 2r$. Талбай $S = \\frac{{1}}{{2}}rl = {p//2}r - r^2$. $S'(r) = {p//2} - 2r = 0$ үед $r = {r}$. $S'$ нэмэхээс хасах болох тул энэ нь хамгийн их утга: $S = {a}$ м².", f"The arc has length $l = {p} - 2r$. The area is $S = \\frac{{1}}{{2}}rl = {p//2}r - r^2$. $S'(r) = {p//2} - 2r = 0$ at $r = {r}$. $S'$ goes from plus to minus, so this is the greatest value: $S = {a}$ m²."),
             ("Секторын талбай $\\frac{1}{2}rl$, энд $l$ нь нумын урт.", "The area of a sector is $\\frac{1}{2}rl$, where $l$ is the length of the arc."),
             [f"Eq(diff(x*({p}-2*x)/2, x).subs(x, {r}), 0)", f"Eq({r}*({p}-2*{r})/2, {a})", f"{p}-2*{r} < 2*pi*{r}"], fig=f)


@G_.kind("figure", 3, [(8, 12, 2), (27, 12, 3), (8, 15, 2)])
def _(k, d, c):
    r = Q(c*d, c+1)
    assert r.q == 1
    M = lambda v: (f"${rat(v)}$ м", f"${rat(v)}$ m")
    p = {"A": (0, 0), "B": (12, 0), "a": (0, 2.6), "b": (12, 2.6), "X": (6.2, 0), "h1": (0, 3.3), "h2": (12, 3.3), "u": (0, -1.1), "w": (12, -1.1)}
    f = tuple(geo_fig(p, [seg("A", "B"), seg("A", "a"), seg("B", "b"), circle("a", .35, fill=True), circle("b", .35, fill=True), seg("u", "w", f"{d} {u}", dashed=True)], show=("A", "B"), height=150) for u in ("м", "m"))
    return P(f"Шулуун замын $A$ ба $B$ цэгт гэрэл асчээ. Хоорондын зай ${d}$ м. $A$ дахь гэрэл $B$ дахиас ${k}$ дахин хүчтэй. Замын цэг дэх гэрэлтүүлэг гэрлийн хүчинд шууд, гэрэл хүртэлх зайн квадратад урвуу пропорциональ. $A$ ба $B$-ийн хоорондох хамгийн харанхуй цэг $A$-аас хэдэн метрт байх вэ? Гэрлийн өндрийг тооцохгүй.", f"Lights are on at the points $A$ and $B$ of a straight road, ${d}$ m apart. The light at $A$ is ${k}$ times as strong as the one at $B$. The brightness at a point of the road is directly proportional to the strength of the light and inversely proportional to the square of the distance to it. How many metres from $A$ is the darkest point between $A$ and $B$? Ignore the height of the lights.",
             M(r), [(M(d - r), "example", ("Энэ зай $B$-ээс хэмжсэн. $A$-аас асуусан.", "This is the distance from $B$. The distance from $A$ is asked for.")), (M(Q(d*k, k+1)), "arith", (f"Зайнуудыг ${k} : 1$ гэж хуваажээ. $f'(x) = 0$ тэгшитгэлд зайн куб орно.", f"The distances were split as ${k} : 1$. In $f'(x) = 0$ the cubes of the distances appear.")), (M(Q(d, 2)), "example", ("Гэрлүүд ижил хүчтэй бол дунд цэг харанхуй байна. Энд хүч нь өөр.", "The middle is darkest when the lights are equally strong. Here they are not."))],
             (f"$x$ нь $A$ хүртэлх зай бол гэрэлтүүлэг $f(x) = \\frac{{{k}}}{{x^2}} + \\frac{{1}}{{({d} - x)^2}}$-д пропорциональ. $f'(x) = -\\frac{{{2*k}}}{{x^3}} + \\frac{{2}}{{({d} - x)^3}} = 0$ үед $\\frac{{x}}{{{d} - x}} = {c}$, $x = {rat(r)}$. Тэнд $f'$ хасахаас нэмэх болно.", f"If $x$ is the distance to $A$, the brightness is proportional to $f(x) = \\frac{{{k}}}{{x^2}} + \\frac{{1}}{{({d} - x)^2}}$. $f'(x) = -\\frac{{{2*k}}}{{x^3}} + \\frac{{2}}{{({d} - x)^3}} = 0$ gives $\\frac{{x}}{{{d} - x}} = {c}$, so $x = {rat(r)}$. There $f'$ goes from minus to plus."),
             ("Гэрэлтүүлгийг хоёр бутархайн нийлбэр болгож $x$-ээр бичээрэй.", "Write the brightness as a sum of two fractions in $x$."),
             [f"Eq(diff({k}/x**2+1/({d}-x)**2, x).subs(x, {rat(r)}), 0)", f"diff({k}/x**2+1/({d}-x)**2, x, 2).subs(x, {rat(r)}) > 0"], fig=f)


@G_.kind("modelling", 3, [(6000, 4, 9), (4000, 2, 8), (9000, 5, 20)])
def _(V, a, T):
    r = math.isqrt(a*T)
    assert r*r == a*T and a < r < T
    e = V*X/((X+a)*(X+T))
    g = lam(e)
    assert max(range(1, 4000), key=lambda i: g(i/50)) == 50*r
    dn = lam(sp.diff(e, X))
    assert dn(a) > 0 > dn(T)
    M = lambda v: (f"${v}$ минут", f"${v}$ minutes")
    v, s = f"{V}t", f"{a+T}t"
    return P(f"Ус зөөдөг машин худгаас савандаа ус авна. Дүүргэж эхэлснээс $t$ минутын дараа саванд $V(t) = \\frac{{{v}}}{{t + {a}}}$ литр ус орсон байна. Зам ба ус буулгах ажилд нэг удаад ${T}$ минут ордог, энэ нь усны хэмжээнээс хамаарахгүй. Нэг эргэлтийн хугацаа нь дүүргэх $t$ минут, дээр нь энэ ${T}$ минут. Нэг эргэлтийн нэг минутад дунджаар ногдох ус хамгийн их байхын тулд хэдэн минут дүүргэх вэ?", f"A truck takes water from a well. After $t$ minutes of filling its tank holds $V(t) = \\frac{{{v}}}{{t + {a}}}$ litres. The drive and the unloading take ${T}$ minutes in every round, however much water there is. One round lasts the $t$ minutes of filling and these ${T}$ minutes. How many minutes should the filling last so that the average amount of water per minute of the round is greatest?",
             M(r), [(M(a), "arith", (f"$t = {a}$ үед $R'(t) > 0$, дундаж өссөөр байна. Арай удаан дүүргэх нь ашигтай.", f"At $t = {a}$, $R'(t) > 0$ and the average is still rising. It pays to fill for longer.")), (M(T), "arith", (f"$t = {T}$ үед $R'(t) < 0$, дундаж аль хэдийн буурч байна. Арай богино дүүргэх нь ашигтай.", f"At $t = {T}$, $R'(t) < 0$ and the average is already falling. It pays to fill for a shorter time.")), (M(a*T), "arith", (f"Энэ бол $t^2$-ын утга. Квадрат язгуур гаргаарай.", f"That is the value of $t^2$. Take the square root."))],
             (f"Нэг минутад ногдох ус $R(t) = \\frac{{V(t)}}{{t + {T}}} = \\frac{{{v}}}{{t^2 + {s} + {a*T}}}$. $R'(t) = \\frac{{{V}({a*T} - t^2)}}{{(t^2 + {s} + {a*T})^2}}$. $t > 0$ үед $R'$ зөвхөн $t = {r}$ дээр тэг болж, нэмэхээс хасах болно. Иймд тэнд дундаж хамгийн их.", f"The amount per minute is $R(t) = \\frac{{V(t)}}{{t + {T}}} = \\frac{{{v}}}{{t^2 + {s} + {a*T}}}$. $R'(t) = \\frac{{{V}({a*T} - t^2)}}{{(t^2 + {s} + {a*T})^2}}$. For $t > 0$, $R'$ is zero only at $t = {r}$, where it goes from plus to minus. So the average is greatest there."),
             (f"$V(t)$-г нэг эргэлтийн бүтэн хугацаа $t + {T}$-д хуваагаарай.", f"Divide $V(t)$ by the full time of a round, $t + {T}$."),
             [f"Eq(diff({ss(e)}, x).subs(x, {r}), 0)", f"{ss(e)}.subs(x, {r}) > {ss(e)}.subs(x, {r - 1})", f"{ss(e)}.subs(x, {r}) > {ss(e)}.subs(x, {r + 1})", f"Eq(simplify(diff({ss(e)}, x) - {V}*({a*T}-x**2)/(x**2+{a+T}*x+{a*T})**2), 0)"])


@G_.kind("figure", 4, [(6, 3, 3, Q(7, 20)), (3, Q(7, 2), 1, Q(11, 20)), (6, Q(1, 2), 4, Q(9, 20))])
def _(a, h, y, q):
    # q: the roof of the drawing, as a part of the rafter: any roof but the best one
    assert 2*y*y + 2*h*y == a*a and y < a and q != Q(y, a)
    S_ = lambda t: float(2*h + t)*math.sqrt(a*a - t*t)
    assert max(range(0, 1000*a), key=lambda i: S_(i/1000)) == 1000*y
    M = lambda v: (f"${dec(v)}$ м", f"${dec(v)}$ m")
    w, z, H_ = math.sqrt(1 - float(q)**2), float(q), float(Q(h, a))
    p = {"A": (-w, 0), "B": (w, 0), "C": (w, H_), "D": (-w, H_), "E": (0, H_ + z), "F": (0, H_), "n": (-.12, H_ + z*.42)}
    f = tuple(geo_fig(p, [seg("A", "B"), seg("B", "C", f"{dec(h)} {u}"), seg("A", "D"), seg("D", "E", f"{a} {u}"), seg("E", "C"), seg("D", "C", dashed=True), seg("E", "F"), note("n", "y"), ang("F", "C", "E", right=True)], height=190) for u in ("м", "m"))
    b, c, k = rat(2*h), dec(y + h), a*a
    h2, two_h = dec(h), rat(2*h) if Q(2*h) != 1 else ""
    return P(f"Зурагт агуулахын урд талыг харуулав. Босоо хоёр хана тус бүр ${h2}$ м, дээврийн налуу хоёр тал тус бүр ${a}$ м. Дээврийн өндөр $y$-ийг өөрчлөхөд агуулахын өргөн бас өөрчлөгдөнө. Урд талын нийт талбай хамгийн их байхын тулд $y$ хэдэн метр байх вэ?", f"The figure shows the front of a barn. Each of the two upright walls is ${h2}$ m and each of the two sloping sides of the roof is ${a}$ m. When the height $y$ of the roof is changed, the width of the barn changes too. How many metres should $y$ be so that the whole area of the front is greatest?",
             M(y), [((f"${dec(Q(a, 2))}\\sqrt{{2}}$ м", f"${dec(Q(a, 2))}\\sqrt{{2}}$ m"), "half", ("Энэ өндөрт зөвхөн дээврийн гурвалжны талбай хамгийн их болно. Доод тэгш өнцөгт ч өөрчлөгдөнө.", "At this height only the triangle of the roof has its greatest area. The rectangle below changes as well.")), (M(y + h), "example", ("Энэ бол хана ба дээврийн нийт өндөр. Зөвхөн дээврийн өндөр $y$-ийг асуусан.", "That is the height of the wall and the roof together. Only the height $y$ of the roof is asked for.")), (M(0), "example", ("Дээвэр хэвтээ бол өргөн хамгийн их, харин дээврийн гурвалжин алга болно. $y$-ийг бага зэрэг өсгөхөд нийт талбай нэмэгдэнэ.", "With a flat roof the width is greatest, but the triangle disappears. Raising $y$ a little makes the whole area larger."))],
             (f"Өргөний хагас $\\sqrt{{{k} - y^2}}$. Талбай $S(y) = 2 \\cdot {h2}\\sqrt{{{k} - y^2}} + y\\sqrt{{{k} - y^2}} = ({b} + y)\\sqrt{{{k} - y^2}}$. $S'(y) = \\frac{{{k} - {two_h}y - 2y^2}}{{\\sqrt{{{k} - y^2}}}} = \\frac{{-2(y - {rat(y)})(y + {c})}}{{\\sqrt{{{k} - y^2}}}}$. $y = {rat(y)}$ үед $S'$ нэмэхээс хасах болох тул талбай хамгийн их.", f"Half of the width is $\\sqrt{{{k} - y^2}}$. The area is $S(y) = 2 \\cdot {h2}\\sqrt{{{k} - y^2}} + y\\sqrt{{{k} - y^2}} = ({b} + y)\\sqrt{{{k} - y^2}}$. $S'(y) = \\frac{{{k} - {two_h}y - 2y^2}}{{\\sqrt{{{k} - y^2}}}} = \\frac{{-2(y - {rat(y)})(y + {c})}}{{\\sqrt{{{k} - y^2}}}}$. At $y = {rat(y)}$, $S'$ goes from plus to minus, so the area is greatest."),
             ("Өргөний хагасыг Пифагорын теоремоор $y$-ээр илэрхийлээд, талбайг тэгш өнцөгт ба гурвалжны нийлбэрээр бичээрэй.", "Use the Pythagorean theorem to write half of the width with $y$. The area is a rectangle and a triangle together."),
             [f"Eq(diff(({S(2*h)}+x)*sqrt({k}-x**2), x).subs(x, {y}), 0)", f"diff(({S(2*h)}+x)*sqrt({k}-x**2), x, 2).subs(x, {y}) < 0", f"Eq(expand(-2*(x-{y})*(x+{S(y + h)})), {k}-{S(2*h)}*x-2*x**2)", f"({S(2*h)}+{y})*sqrt({k}-{y}**2) > {S(2*h)}*{a}"], fig=f)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдаа олох ба нэгтгэсэн бодлого", "Mistakes and combined problems"),
         ("Буруу дүгнэлт ихэвчлэн нэг нөхцөлийг алгассанаас гардаг.", "A wrong conclusion usually comes from one skipped condition."),
         ("Дүгнэлтийг жишээгээр шалгаж, олон ойлголтыг нэг бодлогод нэгтгэх.", "Test a conclusion on an example and use several ideas in one problem."),
         ("Дүрэм хэрэглэхийн өмнө нөхцөлийг нь шалгана: $f'$ тэг биш үү, цэг тодорхойлогдох мужид орох уу, тэмдэг солигдох уу?", "Before using a rule check its conditions: is $f'$ not zero, is the point in the domain, does the sign change?"))


@H.kind("find-the-mistake", 2, [((1, -6, 11), 3, ("Билгүүн", "Bilguun")), ((-1, -4, 1), -2, ("Энхжин", "Enkhjin")), ((1, 0, -3, 4), 1, ("Тамир", "Tamir"))])
def _(c, a, nm):
    v = pe(c).subs(X, a)
    assert sp.diff(pe(c), X).subs(X, a) == 0
    return P(f"{nm[0]} $f(x) = {pol(c)}$ функцийн графикт $x = {a}$ абсцисстай цэгт татсан нормалыг олохоор $-\\frac{{1}}{{f'({a})}}$ налалтыг бодов. Тэгээд «$f'({a}) = 0$, тэгд хуваахгүй. Энэ цэгт нормал байхгүй» гэж бичжээ. Дүгнэлт нь буруу. Нормалын зөв тэгшитгэлийг бичээрэй.", f"To find the normal to the graph of $f(x) = {pol(c)}$ at $x = {a}$, {nm[1]} worked out the slope $-\\frac{{1}}{{f'({a})}}$ and wrote: “$f'({a}) = 0$, and we cannot divide by zero. There is no normal at this point.” The conclusion is wrong. Write the correct equation of the normal.",
             xs(a), [(f"$y = {v}$", "example", ("Энэ бол шүргэгч. Нормал түүнд перпендикуляр.", "That is the tangent. The normal is perpendicular to it.")), (xs(v), "arith", ("Цэгийн $y$ координатыг авчээ. Босоо шулууны бүх цэгийн $x$ ижил.", "This uses the $y$-coordinate of the point. All points of a vertical line have the same $x$.")), (f"$y = {a}$", "arith", ("Энэ бол хэвтээ шулуун. Хэвтээ шүргэгчид перпендикуляр шулуун босоо.", "That is a horizontal line. A line perpendicular to a horizontal tangent is vertical."))],
             (f"$f'({a}) = 0$ тул шүргэгч хэвтээ: $y = {v}$. Түүнд перпендикуляр шулуун босоо. Босоо шулуунд налалт байхгүй ч шулуун өөрөө бий: $x = {a}$.", f"$f'({a}) = 0$, so the tangent is horizontal: $y = {v}$. The line perpendicular to it is vertical. A vertical line has no slope, but the line itself exists: $x = {a}$."),
             ("Шүргэгч ямар байрлалтай вэ? Түүнд перпендикуляр шулууныг зурж үзээрэй.", "How does the tangent lie? Sketch a line perpendicular to it."),
             [f"Eq(diff({ss(pe(c))}, x).subs(x, {a}), 0)", f"Eq({ss(pe(c))}.subs(x, {a}), {v})"])


@H.kind("figure", 2, [(0, 1, 2, 3, ("Наран", "Naran")), (-1, 1, -3, -2, ("Мишээл", "Misheel")), (1, -1, 3, 2, ("Тэнүүн", "Tenuun"))])
def _(h, s, bad, z, nm):
    good = 2*h - bad
    f = sp.expand(s*((X-h)**3 - 12*(X-h))/6)
    g = s*(X-good)*(X-z)/3
    d = sp.diff(f, X)
    assert d.subs(X, bad) == d.subs(X, good) == g.subs(X, good) == 0 != g.subs(X, bad)
    v = g.subs(X, bad)
    GX = (-6, 6)
    return P(f"Зурагт $y = f(x)$ функцийн график улбар шараар байна. {nm[0]} $y = f'(x)$-ийн графикийг цэнхрээр ойролцоолон зурсан гэв. Гэвч $f$-ийн нэг экстремум цэг дээр цэнхэр график $f'$-ийн график байж чадахгүй. Тэр цэгийн $x$-ийг олоорой.", f"In the figure the graph of $y = f(x)$ is drawn in orange. {nm[1]} says that the blue graph is a sketch of $y = f'(x)$. But at one extreme point of $f$ the blue graph cannot be the graph of $f'$. Find the $x$ of that point.",
             xs(bad), [(xs(good), "example", (f"$x = {good}$ дээр цэнхэр график тэнхлэгийг огтолж байна. $f'$ яг тэгэх ёстой.", f"At $x = {good}$ the blue graph crosses the axis, just as $f'$ should.")), (xs(z), "example", ("Энэ бол цэнхэр графикийн тэг, $f$-ийн экстремум цэг биш.", "That is a zero of the blue graph, not an extreme point of $f$.")), (xs(h), "example", (f"$x = {h}$ бол $f$-ийн экстремум цэг биш.", f"$x = {h}$ is not an extreme point of $f$."))],
             (f"$f$-ийн экстремум цэгүүд $x = {min(good, bad)}$ ба $x = {max(good, bad)}$. Тэдгээр дээр $f' = 0$ байх ёстой. $x = {bad}$ дээр цэнхэр график тэнхлэгээс {'дээш' if v > 0 else 'доош'} байгаа тул алдаа тэнд байна.", f"The extreme points of $f$ are $x = {min(good, bad)}$ and $x = {max(good, bad)}$. There $f' = 0$ must hold. At $x = {bad}$ the blue graph is {'above' if v > 0 else 'below'} the axis, so the mistake is there."),
             ("Экстремум цэг дээр $f'$ ямар утгатай байх ёстой вэ?", "What value must $f'$ have at an extreme point?"),
             [f"Eq(diff({ss(f)}, x).subs(x, {bad}), 0)", f"Ne({ss(g)}.subs(x, {bad}), 0)", f"Eq({ss(g)}.subs(x, {good}), 0)"],
             fig=plane(**two(curve(lam(f), GX, GX), curve(lam(g), GX, GX))))


@H.kind("find-the-mistake", 2, [("(x - 2)^4", (X-2)**4, 2, "min", "4(x - 2)^3", 0, ("Сарнай", "Sarnai")), ("5 - (x + 1)^4", 5 - (X+1)**4, -1, "max", "-4(x + 1)^3", 5, ("Дөлгөөн", "Dulguun")), ("(x + 3)^6 - 2", (X+3)**6 - 2, -3, "min", "6(x + 3)^5", -2, ("Мөнхсоёл", "Munkhsoyol"))])
def _(t, e, a, k, d, v, nm):
    assert sp.expand(sp.diff(e, X, 2)).subs(X, a) == 0
    o = "max" if k == "min" else "min"
    K = KIND[k]
    return P(f"{nm[0]} $f(x) = {t}$ функцийг судалж «$f'({a}) = 0$ ба $f''({a}) = 0$ тул $x = {a}$ дээр экстремум байхгүй» гэж дүгнэжээ. Энэ дүгнэлт буруу. $f$ тэр цэг дээр юутай вэ? Нэг үгээр бичээрэй: максимум, минимум эсвэл нугаралт.", f"{nm[1]} studied $f(x) = {t}$ and concluded: “As $f'({a}) = 0$ and $f''({a}) = 0$, there is no extremum at $x = {a}$.” This conclusion is wrong. What does $f$ have at that point? Write one word: maximum, minimum or inflection.",
             K, [(KIND[o], "max-min"), (("нугаралт", "inflection"), "example", (f"$f''$ нь $x = {a}$-ийн хоёр талд ижил тэмдэгтэй тул тахийлт эргэхгүй.", f"$f''$ has the same sign on both sides of $x = {a}$, so the concavity does not change.")), (("юу ч байхгүй", "nothing"), "example", ("II эрэмбийн уламжлалын шалгуур хариу өгөөгүй нь экстремум байхгүй гэсэн үг биш.", "The second derivative test gives no answer here. That does not mean there is no extremum."))],
             (f"$f''({a}) = 0$ үед II эрэмбийн уламжлалын шалгуур юу ч хэлэхгүй. $f'(x) = {d}$ нь $x = {a}$ дээр {'хасахаас нэмэх' if k == 'min' else 'нэмэхээс хасах'} болох тул тэнд локал {K[0]} байна, утга нь ${v}$.", f"When $f''({a}) = 0$, the second derivative test says nothing. $f'(x) = {d}$ goes from {'minus to plus' if k == 'min' else 'plus to minus'} at $x = {a}$, so there is a local {K[1]} there, with value ${v}$."),
             (f"$x = {a}$-ийн хоёр талд $f'$-ийн тэмдгийг шалгаарай.", f"Check the sign of $f'$ on both sides of $x = {a}$."),
             [f"Eq(diff({ss(e)}, x, 2).subs(x, {a}), 0)"] + [f"{ss(e)}.subs(x, {S(a + w)}) {'>' if k == 'min' else '<'} {v}" for w in (Q(-1, 2), Q(1, 2))])


@H.kind("find-the-mistake", 3, [("x^2 + \\frac{16}{x^2}", X**2 + 16/X**2, "2x - \\frac{32}{x^3}", ("-", 0, "+", None, "-", 0, "+"), (-2, 0, 2), 2, 3, ("Хулан", "Khulan"), (1, 4)),
                                ("2x + \\frac{1}{x^2}", 2*X + 1/X**2, "2 - \\frac{2}{x^3}", ("+", None, "-", 0, "+"), (0, 1), 1, 2, ("Төгөлдөр", "Tuguldur"), (0, 3)),
                                ("3 + \\frac{1}{x^2}", 3 + 1/X**2, "-\\frac{2}{x^3}", ("+", None, "-"), (0,), 0, 1, ("Ариунаа", "Ariunaa"), (2, 3))])
def _(t, e, d, sg_, pts, r, said, nm, oth):
    fd = lam(sp.diff(e, X))
    edge = [pts[0] - 1, *[Q(a+b, 2) for a, b in zip(pts, pts[1:])], pts[-1] + 1]
    assert ["+" if fd(float(q)) > 0 else "-" for q in edge] == [q for q in sg_ if q in ("+", "-")]
    head, row = ["$x$"], ["$f'(x)$"]
    for i, q in enumerate(sg_):
        j = i // 2
        if i % 2:
            head.append(n(pts[j]))
            row.append("$0$" if q == 0 else "")
        else:
            head.append(f"$x < {pts[0]}$" if i == 0 else f"$x > {pts[-1]}$" if i == len(sg_) - 1 else f"${pts[j-1]} < x < {pts[j]}$")
            row.append(f"${q}$")
    ex = xs(*[p for p in pts if p != 0]) if r else ""
    return P(f"$f(x) = {t}$ функцийн уламжлал $f'(x) = {d}$. {nm[0]} дараах тэмдгийн хүснэгтийг зөв зохиогоод «$f'$-ийн тэмдэг ${said}$ удаа солигдсон тул $f$ нь ${said}$ экстремум цэгтэй» гэж бичжээ. Дүгнэлт нь буруу. $f$ үнэндээ хэдэн экстремум цэгтэй вэ?{table(head, [row])}", f"The derivative of $f(x) = {t}$ is $f'(x) = {d}$. {nm[1]} made the sign table below correctly and wrote: “The sign of $f'$ changes at ${said}$ {'place' if said == 1 else 'places'}, so the number of extreme points of $f$ is ${said}$.” The conclusion is wrong. How many extreme points does $f$ really have?{table(head, [row])}",
             n(r), [(n(said), "example", ("Энэ бол алдаатай дүгнэлт өөрөө. $x = 0$ дээр $f$ тодорхойлогдох уу?", "That is the wrong conclusion itself. Is $f$ defined at $x = 0$?"))] + [(n(q), "arith", ("$f$ тодорхойлогдсон бөгөөд $f'$ тэмдгээ сольсон цэг бүрийг нэг удаа тоолоорой.", "Count once each point where $f$ is defined and $f'$ changes sign.")) for q in oth],
             (f"$x = 0$ нь $f$-ийн тодорхойлогдох мужид орохгүй. Тэнд график тасарна, тиймээс тэмдэг солигдсон ч экстремум байхгүй. {'Экстремум цэг: ' + ex + '. ' if r else ''}Экстремум цэгийн тоо ${r}$.", f"$x = 0$ is not in the domain of $f$. The graph is broken there, so there is no extremum even though the sign changes. {'Extreme points: ' + ex + '. ' if r else ''}The number of extreme points is ${r}$."),
             ("Хүснэгтийн цэг бүр $f$-ийн тодорхойлогдох мужид орох эсэхийг шалгаарай.", "Check whether each point of the table is in the domain of $f$."),
             [f"Eq(limit({ss(e)}, x, 0), oo)"] + [f"Eq(diff({ss(e)}, x).subs(x, {p}), 0)" for p in pts if p != 0])


FREQ = {"A": ("үргэлж", "always"), "S": ("заримдаа", "sometimes"), "N": ("хэзээ ч үгүй", "never")}


@H.kind("explain", 3, [("A", ("«$f'(a) = 0$ ба $f''(a) \\ne 0$ бол $f$ нь $x = a$ дээр экстремумтай.»", "“If $f'(a) = 0$ and $f''(a) \\ne 0$, then $f$ has an extremum at $x = a$.”"),
                        {"S": ("Экстремумгүй жишээ олох боломжгүй. $f''(a)$ эерэг, сөрөг байх хоёр тохиолдлыг бодоорой.", "You cannot find an example without an extremum. Think of the two cases, $f''(a)$ positive and $f''(a)$ negative."), "N": ("$f(x) = x^2$, $a = 0$ дээр шалгаарай. Тэнд минимум байна.", "Test $f(x) = x^2$ with $a = 0$. There is a minimum there.")},
                        ("зөвхөн $f''(a) > 0$ үед", "only when $f''(a) > 0$"), ("$f''(a) < 0$ үед ч экстремум байна, тэр нь максимум.", "For $f''(a) < 0$ there is an extremum too: a maximum."),
                        ("$f''(a) > 0$ бол $f'$ нь $x = a$ дээр өсөж, хасахаас нэмэх болно: минимум. $f''(a) < 0$ бол $f'$ буурч, нэмэхээс хасах болно: максимум. Өөр тохиолдол байхгүй тул үргэлж үнэн.", "If $f''(a) > 0$, $f'$ rises through $x = a$ from minus to plus: a minimum. If $f''(a) < 0$, $f'$ falls from plus to minus: a maximum. There is no other case, so it is always true."),
                        ["Eq(diff(x**2, x).subs(x, 0), 0)", "diff(x**2, x, 2) > 0"]),
                       ("S", ("«Бүх $x$-д $f''(x) > 0$ бол $f$ локал минимумтай.»", "“If $f''(x) > 0$ for every $x$, then $f$ has a local minimum.”"),
                        {"A": ("$f(x) = e^x$ функцийг шалгаарай. Түүний уламжлал хэзээ ч тэг болохгүй.", "Test $f(x) = e^x$. Its derivative is never zero."), "N": ("$f(x) = x^2$ функцийг шалгаарай.", "Test $f(x) = x^2$.")},
                        ("зөвхөн параболын үед", "only for parabolas"), ("$f(x) = x^4 + x^2$ парабол биш ч локал минимумтай.", "$f(x) = x^4 + x^2$ is not a parabola, but it has a local minimum."),
                        ("$f(x) = x^2$ нь $x = 0$ дээр локал минимумтай. Харин $f(x) = e^x$-д $f''(x) = e^x > 0$ боловч $f'(x) = e^x$ хэзээ ч тэг болохгүй тул минимумгүй. Иймд заримдаа үнэн.", "$f(x) = x^2$ has a local minimum at $x = 0$. But for $f(x) = e^x$ we have $f''(x) = e^x > 0$, while $f'(x) = e^x$ is never zero, so it has no minimum. It is sometimes true."),
                        ["diff(exp(x), x, 2).subs(x, 0) > 0", "Eq(diff(x**4+x**2, x).subs(x, 0), 0)", "diff(x**4+x**2, x, 2).subs(x, 0) > 0"]),
                       ("N", ("«Бүх $x$-д $f''(x) > 0$ бөгөөд $f$ хоёр экстремум цэгтэй.»", "“$f''(x) > 0$ for every $x$, and $f$ has two extreme points.”"),
                        {"A": ("$f(x) = x^2$ функцийг шалгаарай. Ердөө нэг экстремум цэгтэй.", "Test $f(x) = x^2$. It has only one extreme point."), "S": ("Ийм жишээ олох боломжгүй. $f'$ өсөх функц хэдэн удаа тэг болж чадах вэ?", "No such example exists. How often can the rising function $f'$ be zero?")},
                        ("зөвхөн олон гишүүнтийн үед", "only for polynomials"), ("Олон гишүүнтэд ч $f'' > 0$ бол $f'$ өсөх тул хоёр удаа тэг болохгүй.", "For a polynomial, too, $f'' > 0$ makes $f'$ rise, so it cannot be zero twice."),
                        ("$f''(x) > 0$ тул $f'$ бүх тоон шулуун дээр өснө. Өсөх функц хамгийн ихдээ нэг удаа тэг болно. Иймд хоёр экстремум цэг хэзээ ч байхгүй.", "As $f''(x) > 0$, $f'$ rises on the whole number line. A rising function is zero at most once. So there are never two extreme points."),
                        ["Eq(Poly(diff(x**2, x), x).count_roots(), 1)", "Eq(Poly(diff(x**4+x**2, x), x).count_roots(), 1)"])])
def _(r, st, fb, third, tf, why, chk):
    return P(f"$f$ нь бүх тоон шулуун дээр хоёр удаа дифференциалчлагдах, $f''$ нь тасралтгүй функц. {st[0]} Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", f"$f$ can be differentiated twice on the whole number line and $f''$ is continuous. {st[1]} How often is this statement true? Answer always, sometimes or never.",
             FREQ[r], [(FREQ[q], "example", t) for q, t in fb.items()] + [(third, "example", tf)], why,
             ("Өгүүлбэр биелэх, биелэхгүй жишээг тус тусад нь хайгаарай.", "Look for one example where the statement holds and one where it fails."), chk)


@H.kind("figure", 4, [(2, 4), (-2, -8), (3, 3)])
def _(p, q):
    u = Q(q, 2*p)
    m, b = 2*u, -u**2
    e = (X-p)**2 + q
    y2 = f"(x {sg(-p)})^2 {sg(q)}"
    GX, GY = (-6, 6), (-9, 9) if q < 0 else (-3, 9)
    return P(f"Зурагт $y = x^2$ (улбар шар) ба $y = {y2}$ (цэнхэр) параболууд байна. Хоёуланг нь шүргэх шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"The figure shows the parabolas $y = x^2$ (orange) and $y = {y2}$ (blue). Write the equation of the line that is a tangent to both of them, in the form $y = mx + b$.",
             L(m, b), [(L(m, 0), "arith", ("Энэ шулуун шүргэгчтэй ижил налалттай боловч параболыг хоёр цэгт огтолно. $b$-г дахин олоорой.", "This line has the right slope but cuts the parabola at two points. Find $b$ again.")), (L(m, -b), "sign", ("$y = x^2$-ын $x = u$ дэх шүргэгч $y = 2ux - u^2$. Тэмдгээ шалгаарай.", "The tangent to $y = x^2$ at $x = u$ is $y = 2ux - u^2$. Check the sign.")), (L(2*m, -(2*u)**2), "arith", ("Энэ шулуун зөвхөн $y = x^2$-ыг шүргэнэ. Нөгөө параболтай хэдэн ерөнхий цэгтэйг шалгаарай.", "This line is a tangent to $y = x^2$ only. Check how many points it shares with the other parabola."))],
             (f"$y = x^2$-ын $x = u$ дэх шүргэгч: $y = 2ux - u^2$. Хоёр дахь параболын налалт $2(x {sg(-p)}) = 2u$ байх цэг нь $x = u {sg(p)}$, тэнд $y = u^2 {sg(q)}$. Энэ цэг шүргэгч дээр байх ёстой: $u^2 {sg(q)} = 2u(u {sg(p)}) - u^2$. Эндээс ${2*p}u = {q}$, $u = {rat(u)}$, шүргэгч нь $y = {lin(m, b)}$.", f"The tangent to $y = x^2$ at $x = u$ is $y = 2ux - u^2$. The second parabola has slope $2(x {sg(-p)}) = 2u$ at $x = u {sg(p)}$, where $y = u^2 {sg(q)}$. This point must lie on the tangent: $u^2 {sg(q)} = 2u(u {sg(p)}) - u^2$. So ${2*p}u = {q}$, $u = {rat(u)}$, and the tangent is $y = {lin(m, b)}$."),
             ("$y = x^2$-ын $x = u$ дэх шүргэгчийг бичээд хоёр дахь параболыг мөн шүргэх нөхцөлийг тавиарай.", "Write the tangent to $y = x^2$ at $x = u$ and require it to touch the second parabola too."),
             [f"Eq(discriminant(x**2-({S(m)})*x-({S(b)}), x), 0)", f"Eq(discriminant(expand({ss(e)}-({S(m)})*x-({S(b)})), x), 0)", f"Ne(discriminant(expand({ss(e)}-({S(2*m)})*x+({S((2*u)**2)})), x), 0)"],
             fig=plane(x=GX, y=GY, **two(curve(lambda t: t*t, GX, GY), curve(lam(e), GX, GY))))


@H.kind("multi-step", 3, [((1, -6, 9), 1, 3), ((1, 3, -9), -3, 1), ((1, -9, 15), 1, 5)])
def _(c, a, b):
    e = pe((*c, 0))
    A1, B1 = e.subs(X, a), e.subs(X, b)
    k = -Q(A1 + B1, 2)
    assert sp.diff(e, X).subs(X, a) == sp.diff(e, X).subs(X, b) == 0
    t = pol((*c, 0)) + " + k"
    v = lambda q: f"k {sg(q)}" if q else "k"
    return P(f"$f(x) = {t}$ функцийн локал максимумын утга ба локал минимумын утга эсрэг тоонууд. $k$-г олоорой.", f"The local maximum value and the local minimum value of $f(x) = {t}$ are opposite numbers. Find $k$.",
             n(k), [(n(-A1), "half", ("Энэ $k$-д локал максимумын утга тэг болно. Хоёр утгын нийлбэр тэг байх ёстой.", "With this $k$ the local maximum value is zero. The sum of the two values must be zero.")), (n(-B1), "half", ("Энэ $k$-д локал минимумын утга тэг болно. Хоёр утгын нийлбэр тэг байх ёстой.", "With this $k$ the local minimum value is zero. The sum of the two values must be zero.")), (n(-k), "sign")],
             (f"$f'(x) = 3{xm(a)}{xm(b)}$. $x = {a}$ дээр локал максимум: $f({a}) = {v(A1)}$. $x = {b}$ дээр локал минимум: $f({b}) = {v(B1)}$. Нийлбэр нь $2k {sg(A1 + B1)} = 0$ тул $k = {k}$.", f"$f'(x) = 3{xm(a)}{xm(b)}$. At $x = {a}$ there is a local maximum: $f({a}) = {v(A1)}$. At $x = {b}$ there is a local minimum: $f({b}) = {v(B1)}$. Their sum is $2k {sg(A1 + B1)} = 0$, so $k = {k}$."),
             ("Эсрэг тоонуудын нийлбэр тэг.", "Opposite numbers add to zero."),
             [f"Eq({ss(e)}.subs(x, {a}) + {ss(e)}.subs(x, {b}) + 2*({k}), 0)", f"Eq(diff({ss(e)}, x).subs(x, {a}), 0)", f"Eq(diff({ss(e)}, x).subs(x, {b}), 0)"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Бэлэн алгоритм хангалтгүй. Эхлээд бодлогын бүтцийг хараарай.", "A ready procedure is not enough. Look at the structure of the problem first."),
         ("Уламжлалыг тэгшитгэл, геометр, хамгийн бага хазайлттай хослуулах.", "Combine derivatives with equations, geometry and smallest deviation."),
         ("Тоймлон зурж, хариуг тодорхойлох гол утгуудыг олно.", "Sketch, and find the key values that decide the answer."))


@Z.kind("reverse", 4, [((1, 0, -1), 2, 3), ((1, -2, 0), 3, -1), ((1, -2, -3), -1, 4)])
def _(q, m, b):
    e = sp.expand(pe(q)**2 + m*X + b)
    r = sorted(sp.solve(pe(q), X))
    co = sp.Poly(e, X).all_coeffs()
    return P(f"$y = {pol(co)}$ муруйг хоёр өөр цэгт шүргэдэг шулуун ганц бий. Түүний тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"There is exactly one line that is a tangent to the curve $y = {pol(co)}$ at two different points. Write its equation in the form $y = mx + b$.",
             L(m, b), [(L(co[3], co[4]), "arith", ("Энэ бол зөвхөн $x = 0$ дэх шүргэгч. Нэг шулуун хоёр цэгт шүргэх ёстой.", "This is only the tangent at $x = 0$. One line must touch at two points.")) if (co[3], co[4]) != (m, b) else (L(m, b + 1), "arith", ("Муруйгаас шулууныг хасахад бүтэн квадрат гарах эсэхийг шалгаарай.", "Subtract the line from the curve and check that a perfect square is left.")), (L(-m, b), "sign"), (L(m, b - 1), "arith", ("Муруйгаас шулууныг хасахад бүтэн квадрат гарах эсэхийг шалгаарай.", "Subtract the line from the curve and check that a perfect square is left.")), (L(m, -b), "sign")],
             (f"Шулуун хоёр цэгт шүргэдэг бол зөрүү нь хоёр давхар язгууртай, өөрөөр хэлбэл бүтэн квадрат. ${pol(co)} = ({pol(q)})^2 {('+ ' if m > 0 else '- ')}{'' if abs(m) == 1 else abs(m)}x {sg(b)}$. Зөрүү $x = {rat(r[0])}$ ба $x = {rat(r[1])}$ дээр тэмдгээ солихгүйгээр тэг болох тул шүргэгч нь $y = {lin(m, b)}$.", f"If a line touches at two points, the difference has two double roots, so it is a perfect square. ${pol(co)} = ({pol(q)})^2 {('+ ' if m > 0 else '- ')}{'' if abs(m) == 1 else abs(m)}x {sg(b)}$. The difference is zero at $x = {rat(r[0])}$ and $x = {rat(r[1])}$ without changing sign, so the tangent is $y = {lin(m, b)}$."),
             ("Муруй ба шүргэгчийн зөрүү $(x^2 + px + q)^2$ хэлбэртэй байх ёстой.", "The curve minus the tangent must have the form $(x^2 + px + q)^2$."),
             [f"Eq(expand({ss(e)}-({m}*x+({b}))-({ss(pe(q))})**2), 0)"] + [f"Eq(diff({ss(e)}, x).subs(x, {S(t)}), {m})" for t in r])


@Z.kind("multi-step", 4, [((1, 0, -12, 0), (0, 3), 8, [(-8, "sign"), (16, "half", ("Энэ $k$-д хамгийн бага утга тэг, харин хамгийн их утга $16$ болно. Хоёр талд тэнцүү хуваарилаарай.", "With this $k$ the least value is zero but the greatest is $16$. Share it equally on both sides.")), (Q(9, 2), "missing", ("Зөвхөн завсрын хоёр захын утгыг авчээ. Дотор нь сэжигтэй цэг бий.", "Only the values at the ends were used. There is a critical point inside."))]),
                          ((1, 0, -3, 0), (-1, 3), -8, [(8, "sign"), (-10, "missing", ("Зөвхөн завсрын хоёр захын утгыг авчээ. Дотор нь сэжигтэй цэг бий.", "Only the values at the ends were used. There is a critical point inside.")), (-18, "half", ("Энэ $k$-д хамгийн их утга тэг, харин хамгийн бага утга $-20$ болно. Хоёр талд тэнцүү хуваарилаарай.", "With this $k$ the greatest value is zero but the least is $-20$. Share it equally on both sides."))]),
                          ((2, -9, 12, 0), (0, 3), Q(-9, 2), [(Q(9, 2), "sign"), (-9, "half", ("Энэ $k$-д хамгийн их утга тэг, харин хамгийн бага утга $-9$ болно. Хоёр талд тэнцүү хуваарилаарай.", "With this $k$ the greatest value is zero but the least is $-9$. Share it equally on both sides.")), (-5, "missing", ("Зөвхөн локал максимумын утгыг авчээ. Завсрын хоёр захын утгыг шалгаарай.", "Only the local maximum value was used. Check the values at the two ends of the interval."))])])
def _(c, iv, k, wr):
    e = pe(c)
    pts = sorted({*iv, *[t for t in sp.solve(sp.diff(e, X), X) if iv[0] <= t <= iv[1]]})
    vs = [e.subs(X, t) for t in pts]
    M_, m_ = max(vs), min(vs)
    assert k == -Q(M_ + m_, 2)
    lst = ", ".join(f"$g({t}) = {v}$" for t, v in zip(pts, vs))
    return P(f"$g(x) = {pol(c)}$, ${iv[0]} \\le x \\le {iv[1]}$. $|g(x) + k|$-ийн энэ завсар дахь хамгийн их утга аль болох бага байхаар $k$-г олоорой.", f"Let $g(x) = {pol(c)}$ for ${iv[0]} \\le x \\le {iv[1]}$. Find $k$ so that the greatest value of $|g(x) + k|$ on this interval is as small as possible.",
             n(k), [(n(w[0]), *w[1:]) for w in wr],
             (f"Сэжигтэй цэг ба захуудын утга: {lst}. $g$-ийн утгууд ${m_}$-аас ${M_}$ хүртэл. Графикийг $k$-гаар шилжүүлэхэд дээд, доод зах тэгээс тэнцүү зайтай байвал абсолют утгын хамгийн их нь хамгийн бага болно: ${M_ if M_ else 0} + k = -({m_} + k)$, $k = {rat(k)}$.", f"Values at the critical points and the ends: {lst}. So $g$ goes from ${m_}$ to ${M_}$. Shifting the graph by $k$, the greatest absolute value is smallest when the top and the bottom are equally far from zero: ${M_ if M_ else 0} + k = -({m_} + k)$, so $k = {rat(k)}$."),
             ("$g$-ийн хамгийн их ба хамгийн бага утгыг олоод $k$ нэмэхэд юу болохыг бодоорой.", "Find the greatest and the least value of $g$, then think what adding $k$ does."),
             [f"Eq({ss(e)}.subs(x, {pts[vs.index(M_)]}) + ({S(k)}), -({ss(e)}.subs(x, {pts[vs.index(m_)]}) + ({S(k)})))"] + [f"And({ss(e)}.subs(x, {t}) <= {M_}, {ss(e)}.subs(x, {t}) >= {m_})" for t in pts])


@Z.kind("reverse", 4, [(2,), (-3,), (4,)])
def _(a):
    v = a**3
    lo, hi = sorted((0, v))
    for k, c in ((Q(lo+hi, 2), 3), (lo - 1, 1), (hi + 1, 1)):
        assert len(sp.Poly(2*X**3 - 3*a*X**2 + k, X).real_roots()) == c
    d = f"6t^2 {sg(-6*a)}t"
    return P(f"$({a},\\ k)$ цэгийг дайрсан, $y = x^3$ муруйг шүргэх яг гурван ялгаатай шулуун татаж болох $k$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"Write all values of $k$ for which exactly three different lines through the point $({a},\\ k)$ are tangents to the curve $y = x^3$, as a double inequality.",
             I(lo, hi, "k"), [(I(-hi, -lo, "k"), "sign", ("$2t^3$ ба $k$-ийн тэмдгийг дахин шалгаарай.", "Check the signs of $2t^3$ and $k$ again.")), (I(-abs(v), abs(v), "k"), "example", (f"$k = {-1 if v > 0 else 1}$ үед ердөө нэг ийм шүргэгч бий. Хоёр захыг тус тусад нь шалгаарай.", f"For $k = {-1 if v > 0 else 1}$ there is only one such tangent. Check each end separately.")), (f"$k {'<' if v > 0 else '>'} {v}$", "half", ("$k$-ийн нөгөө хязгаар бас бий.", "There is a bound for $k$ on the other side too."))],
             (f"$x = t$ дэх шүргэгч $y = 3t^2x - 2t^3$. $({a},\\ k)$ цэгийг дайрвал $k = {3*a}t^2 - 2t^3$. $h(t) = 2t^3 {sg(-3*a)}t^2 + k$ гурван ялгаатай тэгтэй байх ёстой. $h'(t) = {d}$ тул экстремумын утгууд $h(0) = k$ ба $h({a}) = k {sg(-v)}$. Эсрэг тэмдэгтэй байхын тулд ${lo} < k < {hi}$.", f"The tangent at $x = t$ is $y = 3t^2x - 2t^3$. It passes through $({a},\\ k)$ when $k = {3*a}t^2 - 2t^3$. So $h(t) = 2t^3 {sg(-3*a)}t^2 + k$ must have three different zeros. $h'(t) = {d}$, and the extreme values are $h(0) = k$ and $h({a}) = k {sg(-v)}$. They have opposite signs for ${lo} < k < {hi}$."),
             ("Шүргэлтийн цэгийн абсциссыг $t$ гэж тэмдэглээд $t$-ийн тэгшитгэл зохиогоорой. Гурван шүргэгч нь гурван өөр $t$.", "Let $t$ be the $x$ of the point of contact and form an equation in $t$. Three tangents mean three different $t$."),
             [f"Eq({3*a}*({a})**2-2*({a})**3, {v})", f"Eq(Poly(2*x**3-3*({a})*x**2+({S(Q(lo+hi, 2))}), x).count_roots(), 3)", f"Eq(Poly(2*x**3-3*({a})*x**2+({hi + 1}), x).count_roots(), 1)", f"Eq(Poly(2*x**3-3*({a})*x**2+({lo - 1}), x).count_roots(), 1)"])


@Z.kind("figure", 4, [(1, 8, 2, "5\\sqrt{5}", 5*sp.sqrt(5), 2*sp.sqrt(65)), (8, 27, Q(3, 2), "13\\sqrt{13}", 13*sp.sqrt(13), 2*sp.sqrt(793)), (2, 16, 2, "10\\sqrt{5}", 10*sp.sqrt(5), 4*sp.sqrt(65))])
def _(p, q, m, t, v, w):
    x1, y1 = p + Q(q)/m, q + p*m
    assert m**3 == Q(q, p) and sp.simplify(sp.sqrt(x1**2 + y1**2) - v) == 0
    # another, not the shortest, segment is drawn
    s = m*Q(3, 4)
    X1, Y1 = float(p + q/s), float(q + p*s)
    pts = {"O": (0, 0), "A": (X1, 0), "B": (0, Y1), "P": (p, q), "x": (X1*1.2, 0), "y": (0, Y1*1.15), "xt": (X1*1.27, 0), "yt": (0, Y1*1.22)}
    f = geo_fig(pts, [seg("O", "x"), seg("O", "y"), note("xt", "x"), note("yt", "y"), seg("A", "B", color="#e8590c")], show=("A", "B", "P"), height=200)
    N_ = lambda e: f"${sp.latex(e).replace(' ', '')}$"
    return P(f"$P({p},\\ {q})$ цэгийг дайрсан шулуун координатын эерэг хагас тэнхлэгүүдийг $A$ ба $B$ цэгт огтолно. $AB$ хэрчмийн урт хамгийн багадаа хэд байх вэ?", f"A line through the point $P({p},\\ {q})$ meets the positive halves of the coordinate axes at $A$ and $B$. What is the least possible length of the segment $AB$?",
             f"${t}$", [(N_((p + q)*sp.sqrt(2)), "example", ("Энэ бол тэнхлэгүүдтэй $45^\\circ$ өнцөг үүсгэх шулууны хэрчим. Түүнээс богино нь бий.", "That is the segment on the line at $45^\\circ$ to the axes. There is a shorter one.")), (N_(w), "example", ("Энэ нь $P$ хэрчмийн дунд цэг байх тохиолдол. Түүнээс богино нь бий.", "That is the case where $P$ is the midpoint of the segment. There is a shorter one.")), (n(y1), "x-not-value", ("Энэ бол координатын эхээс $B$ хүртэлх зай. $AB$ хэрчмийн уртыг асуусан.", "That is the distance from the origin to $B$. The length of $AB$ is asked for."))],
             (f"Шулууны налалтыг $-m$ гэвэл $m > 0$. $A$ цэгийн $x$ нь ${p} + \\frac{{{q}}}{{m}}$, $B$ цэгийн $y$ нь ${q} + {'' if p == 1 else p}m$. $L(m) = AB^2 = ({p} + \\frac{{{q}}}{{m}})^2 + ({q} + {'' if p == 1 else p}m)^2$. $L'(m) = 2({q} + {'' if p == 1 else p}m)({p} - \\frac{{{q}}}{{m^3}}) = 0$ үед $m^3 = {rat(Q(q, p))}$, $m = {rat(m)}$. Тэнд $L'$ хасахаас нэмэх болно. $AB = \\sqrt{{{rat(x1)}^2 + {rat(y1)}^2}} = {t}$.", f"Let the slope of the line be $-m$, where $m > 0$. The $x$ of $A$ is ${p} + \\frac{{{q}}}{{m}}$ and the $y$ of $B$ is ${q} + {'' if p == 1 else p}m$. $L(m) = AB^2 = ({p} + \\frac{{{q}}}{{m}})^2 + ({q} + {'' if p == 1 else p}m)^2$. $L'(m) = 2({q} + {'' if p == 1 else p}m)({p} - \\frac{{{q}}}{{m^3}}) = 0$ when $m^3 = {rat(Q(q, p))}$, $m = {rat(m)}$. There $L'$ goes from minus to plus. $AB = \\sqrt{{{rat(x1)}^2 + {rat(y1)}^2}} = {t}$."),
             ("Шулууны налалтыг хувьсагч болгоод $AB^2$-ыг бичээрэй.", "Take the slope of the line as the variable and write $AB^2$."),
             [f"Eq(diff(({p}+{q}/x)**2+({q}+{p}*x)**2, x).subs(x, {S(Q(m))}), 0)", f"diff(({p}+{q}/x)**2+({q}+{p}*x)**2, x, 2).subs(x, {S(Q(m))}) > 0", f"Eq(simplify(sqrt(({p}+{q}/x)**2+({q}+{p}*x)**2).subs(x, {S(Q(m))}) - {v}), 0)"], fig=f)


PARTS = [A, B, C, D, E_, Fp, G_, H, Z]
