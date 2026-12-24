# -*- coding: utf-8 -*-
"""Grade 12 · Integrals.

Skill: undo a derivative, read a definite integral as a signed area, find it with
the fundamental theorem, and use it for areas, motion and anything that adds up.
What goes wrong: the constant C lost or found from the wrong condition; the inner
coefficient of (ax + b) forgotten; F(a) added instead of subtracted; the integral
taken for the area when the graph goes below the axis; displacement taken for the
distance travelled.
Can do it: choose between a picture, a property and an antiderivative, set up an
area with its limits, and find an unknown limit or coefficient.
No logarithms, exponentials, integration by parts or general substitution here.
"""
import sympy as sp

from bank_kit import WHY, F, P, Part, Q, R, S, big, curve, dec, lin, par, plane, pt, rat, table

UNIT, PREFIX = "integrals", "g12-in"
TITLE = ("Интеграл", "Integrals")
BLURB = ("Эх функц, Риманы нийлбэр, тэмдэгтэй талбай, Анализын үндсэн теорем, муруйн хоорондох талбай, хөдөлгөөн ба хуримтлал.",
         "Antiderivatives, Riemann sums, signed area, the fundamental theorem, area between curves, motion and accumulation.")
MASTERY = {
    "skill": ("Эх функц ба тодорхой интегралыг олж, талбай, шилжилт, туулсан зам, хуримтлалыг бодно.",
              "Find antiderivatives and definite integrals, and use them for area, displacement, distance and accumulation."),
    "mistakes": [
        ("Эх функцийн $C$ тогтмолыг мартах эсвэл нөхцөлөөс буруу олох.", "Forgetting the constant $C$ or finding it wrongly from the condition."),
        ("$(ax + b)^n$-ийг интегралчлахдаа $a$-д хуваахаа мартах.", "Forgetting to divide by $a$ when integrating $(ax + b)^n$."),
        ("$F(b) - F(a)$ ялгаварт $F(a)$-ийн тэмдгийг алдах.", "Losing the sign of $F(a)$ in $F(b) - F(a)$."),
        ("Тэнхлэгийн доорх хэсэгтэй үед интегралыг талбай гэж үзэх.", "Taking the integral for the area when part of the graph is below the axis."),
        ("Шилжилтийг нийт туулсан замтай андуурах.", "Mixing up displacement and total distance."),
    ],
    "canDo": ("Зураг, чанар, эх функц гурваас тохирохыг ашиглаж, талбайн интегралыг хязгаартай нь бичиж, үл мэдэгдэх хязгаар ба коэффициентийг олно.",
              "Choose between a picture, a property and an antiderivative, set up an area with its limits, and find an unknown limit or coefficient."),
}
WHY.update({
    "no-divide": ("Зэргийг нэмсэн ч шинэ зэрэгт хуваагаагүй байна. Хариугаа дифференциалчилж шалгаарай.", "The power was raised, but the division by the new power is missing. Differentiate your answer to check."),
    "derivative": ("Интегралчлахын оронд дифференциалчилжээ.", "This is the derivative, not the antiderivative."),
    "no-c": ("$C$ тогтмолыг нөхцөлөөс олоогүй байна.", "The constant $C$ was not found from the condition."),
    "inner": ("Хариугаа дифференциалчлаарай. Дотоод функцийн коэффициент илүү гарна.", "Differentiate your answer. The coefficient of the inner function comes out as an extra factor."),
    "plus": ("$F(b)$-ээс $F(a)$-г хасна. Энд нэмжээ.", "$F(a)$ is subtracted from $F(b)$. Here it was added."),
    "sign": ("Нэг тэмдэг алдагджээ. Тооцоогоо дахин шалгаарай.", "A sign was lost. Check your working again."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "top-only": ("Зөвхөн дээд хязгаарын утгыг авчээ. $F(a)$-г хасаагүй байна.", "Only the value at the upper limit was used. $F(a)$ was not subtracted."),
    "reversed": ("Хязгаарын дараалал эсрэг байна: $F(b) - F(a)$.", "The limits are in the wrong order. It is $F(b) - F(a)$."),
    "integrand": ("Интегралын доорх функцэд хязгаарыг шууд орлуулжээ. Эхлээд эх функцийг олно.", "The limits were put straight into the integrand. Find the antiderivative first."),
    "signed": ("Тэнхлэгийн доорх хэсгийн интеграл сөрөг. Тэмдгийг нь тооцоорой.", "The integral of a part below the axis is negative. Take the sign into account."),
    "area-below": ("Тэнхлэгийн доорх хэсгийн талбайг хасжээ. Талбай үргэлж эерэг тул нэмнэ.", "The area below the axis was subtracted. Area is always positive, so it is added."),
    "half": ("Нэг хэсгийн талбайг л олжээ.", "Only one part of the area was found."),
    "example": ("Нэг хоёр энгийн функц дээр шалгаарай.", "Test it on one or two simple functions."),
})

x = sp.Symbol("x")


# --- helpers ----------------------------------------------------------------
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


def dc(c):
    return [Q(a) * (len(c) - 1 - i) for i, a in enumerate(c[:-1])]


def ic(c, k=0):
    """Coefficients of the antiderivative with constant k."""
    return [Q(a) / (len(c) - i) for i, a in enumerate(c)] + [Q(k)]


def at(c, a):
    return Q(pe(c).subs(x, a))


def DI(c, a, b):
    return at(ic(c), b) - at(ic(c), a)


def n(v):
    return f"${rat(v)}$"


def fc(c):
    e = [float(a) for a in c]

    def f(t):
        s = 0.0
        for a in e:
            s = s * t + a
        return s
    return f


def _b(e):
    """Brackets round a sum, but not round a product, a power or a modulus."""
    d, bars = 0, e.count("|")
    for i, ch in enumerate(e):
        d += (ch in "({") - (ch in ")}")
        if d == 0 and not bars and e[i:i + 3] in (" + ", " - "):
            return f"({e})"
    return e


def IN(a, b, e, v="x"):
    """The definite integral of e (brackets round a sum) as TeX."""
    e = _b(e)
    return f"\\int_{{{a}}}^{{{b}}} {e}\\,d{v}"


def UN(e, v="x"):
    e = _b(e)
    return f"\\int {e}\\,d{v}"


def ci(e, a, b):
    """integrate(...) as text for a check."""
    return f"integrate({e}, (x, {a}, {b}))"


def rg(f, g, a, b, k=30):
    """The polygon between two graphs on [a, b]."""
    t = [float(a) + (float(b) - float(a)) * i / k for i in range(k + 1)]
    return [(round(u, 3), round(f(u), 3)) for u in t] + [(round(u, 3), round(g(u), 3)) for u in reversed(t)]


def zero(_t):
    return 0.0


def poly_int(p, lo=None, hi=None):
    """Exact integral of a broken line through the points p."""
    return sum((Q(b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(p, p[1:]) if (lo is None or a[0] >= lo) and (hi is None or b[0] <= hi)), Q(0))


def chk_line(p):
    """The same integral for sympy to do piece by piece."""
    out = []
    for (a, u), (b, v) in zip(p, p[1:]):
        out.append(ci(f"{S(Q(u))}+{S(Q(v - u, b - a))}*(x-{a})", a, b))
    return "+".join(out)


def unit(t, mn, en):
    return f"${t}$ {mn}", f"${t}$ {en}"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Эх функц", "Antiderivatives"),
         ("Хариугаа дифференциалчилж шалгана.", "Check your answer by differentiating it."),
         ("Олон гишүүнт ба зэрэгт функцийн эх функцийг олох, нөхцөлөөс $C$-г тодорхойлох.", "Find antiderivatives of polynomials and powers, and find $C$ from a condition."),
         ("$\\int x^n\\,dx = \\frac{x^{n + 1}}{n + 1} + C$, $n \\ne -1$.", "$\\int x^n\\,dx = \\frac{x^{n + 1}}{n + 1} + C$, $n \\ne -1$."))


@A.kind("direct", 1, [(6, -4, 5), (3, 8, -1), (12, -2, -7)])
def _(*c):
    c = list(c)
    w = lambda q: f"${pol(q)} + C$"
    F0 = ic(c)
    return P(f"${UN(pol(c))}$ интегралыг бодоорой.", f"Find ${UN(pol(c))}$.", w(F0),
             [(w(c + [0]), "no-divide"), (w(dc(c)), "derivative"), (w([Q(c[0], 2), c[1], c[2], 0]), "arith", ("Хуучин зэрэгт нь хуваажээ. Шинэ зэрэгт хуваана.", "The division was by the old power. Divide by the new one."))],
             (f"${UN(pol(c))} = {pol(F0)} + C$. Шалгавал уламжлал нь ${pol(c)}$.", f"${UN(pol(c))} = {pol(F0)} + C$. Check: its derivative is ${pol(c)}$."),
             ("Гишүүн бүрийн зэргийг нэгээр нэмээд шинэ зэрэгт нь хуваагаарай.", "Raise each power by one and divide by the new power."),
             [f"Eq(expand(diff({pe(F0)}, x) - ({pe(c)})), 0)"])


@A.kind("direct", 2, [("\\frac{6}{x^3}", "6/x**3", "-\\frac{3}{x^2}", "-3/x**2", ["\\frac{3}{x^2}", "-\\frac{3}{2x^4}", "-\\frac{18}{x^4}"], "6x^{-3}"),
                      ("3\\sqrt{x}", "3*sqrt(x)", "2x\\sqrt{x}", "2*x*sqrt(x)", ["\\frac{9}{2}x\\sqrt{x}", "3x\\sqrt{x}", "\\frac{3}{2\\sqrt{x}}"], "3x^{\\frac{1}{2}}"),
                      ("\\frac{4}{\\sqrt{x}}", "4/sqrt(x)", "8\\sqrt{x}", "8*sqrt(x)", ["2\\sqrt{x}", "4\\sqrt{x}", "-\\frac{2}{x\\sqrt{x}}"], "4x^{-\\frac{1}{2}}")])
def _(f, s, r, rs, w, p):
    neg = "x^3" in f
    fb = [("Шинэ зэрэг $-2$ тул сөрөг тоонд хуваана.", "The new power is $-2$, so the division is by a negative number."), ("Зэргийг нэгээр нэмнэ: $-3 + 1 = -2$.", "The power goes up by one: $-3 + 1 = -2$."), None] if neg else \
        [("Шинэ зэрэгт хуваахын оронд үржүүлжээ.", "This multiplies by the new power instead of dividing."), ("Зэргийг нэмсэн ч шинэ бутархай зэрэгт хуваагаагүй байна.", "The power was raised, but the division by the new fractional power is missing."), None]
    e = r + " + C" if neg else {"2x\\sqrt{x}": "2x^{\\frac{3}{2}} + C = ", "8\\sqrt{x}": "8x^{\\frac{1}{2}} + C = "}[r] + r + " + C"
    return P(f"$x > 0$ үед ${UN(f)}$ интегралыг бодоорой.", f"For $x > 0$, find ${UN(f)}$.", f"${r} + C$",
             [(f"${q} + C$", "derivative") if b is None else (f"${q} + C$", "arith", b) for q, b in zip(w, fb)],
             (f"${f} = {p}$. Зэргийг нэгээр нэмж, шинэ зэрэгт хуваавал ${e}$.", f"${f} = {p}$. Raise the power by one and divide by the new power: ${e}$."),
             ("Эхлээд $x$-ийн зэрэг хэлбэрт бичээрэй.", "First write it as a power of $x$."),
             [f"Eq(simplify(diff({rs}, x) - {s}).subs(x, {t}), 0)" for t in (4, 9)])


@A.kind("reverse", 1, [(1, 0, -3, 5), (2, -1, 0, 4), (1, -5, 7, -2)])
def _(*c):
    c = list(c)
    c = c[:3] + [c[3], 0]
    w = lambda q: f"$f(x) = {pol(q)}$"
    return P(f"$\\int f(x)\\,dx = {pol(c)} + C$ бол $f(x)$-ийг олоорой.", f"Given that $\\int f(x)\\,dx = {pol(c)} + C$, find $f(x)$.", w(dc(c)),
             [(w(ic(c)), "arith", ("Дахин интегралчилжээ. $f$ бол өгсөн функцийн уламжлал.", "It was integrated once more. $f$ is the derivative of the given function.")), (w(c), "arith", ("Энэ нь эх функц өөрөө.", "That is the antiderivative itself.")), (w(dc(c)[:-1] + [0]), "arith", ("Шугаман гишүүний уламжлалыг орхижээ.", "The derivative of the linear term was left out."))],
             (f"$f(x) = \\left({pol(c)} + C\\right)' = {pol(dc(c))}$.",) * 2, ("Эх функцийн уламжлал юутай тэнцүү вэ?", "What is the derivative of an antiderivative?"),
             [f"Eq(expand(diff({pe(c)}, x) - ({pe(dc(c))})), 0)"])


@A.kind("multi-step", 2, [([6, -2, 0], 2, 9), ([3, 0, -4], -1, 5), ([4, 0, 0, 3], 1, -2)])
def _(c, a, v):
    k = v - at(ic(c), a)
    w = lambda t: f"$F(x) = {pol(ic(c, t))}$"
    return P(f"$F'(x) = {pol(c)}$, $F({a}) = {v}$ бол $F(x)$-ийг олоорой.", f"Given $F'(x) = {pol(c)}$ and $F({a}) = {v}$, find $F(x)$.", w(k),
             [(w(v), "arith", (f"$C$-г шууд ${v}$ гэж авчээ. $x = {a}$-г орлуулж олно.".replace(f"$x = {a}$-г орлуулж", f"$x = {a}$ гэж орлуулж"), f"$C$ was taken to be ${v}$. Put in $x = {a}$ to find it.")), (w(0), "no-c"), (w(-k), "sign", ("$C$-г олохдоо тэмдэг алджээ.", "A sign was lost when finding $C$."))],
             (f"$F(x) = {pol(ic(c))} + C$. $F({a}) = {rat(at(ic(c), a))} + C = {v}$, $C = {rat(k)}$.", f"$F(x) = {pol(ic(c))} + C$. $F({a}) = {rat(at(ic(c), a))} + C = {v}$, so $C = {rat(k)}$."),
             ("Эхлээд $C$-тэй ерөнхий хэлбэрийг олоорой.", "First find the general form with $C$."),
             [f"Eq(expand(diff({pe(ic(c, k))}, x) - ({pe(c)})), 0)", f"Eq(({pe(ic(c, k))}).subs(x, {a}), {v})"])


@A.kind("multi-step", 3, [([12, -2], 3, 1, 9), ([6, 4], -2, 2, 9), ([-6, 10], 1, -1, 6)])
def _(c, d0, a, v):
    f1 = ic(c, d0)
    k = v - at(ic(f1), a)
    w = lambda q, t: f"$f(x) = {pol(ic(q, t))}$"
    f0 = ic(c, 0)
    return P(f"$f''(x) = {pol(c)}$, $f'(0) = {d0}$, $f({a}) = {v}$ бол $f(x)$-ийг олоорой.", f"Given $f''(x) = {pol(c)}$, $f'(0) = {d0}$ and $f({a}) = {v}$, find $f(x)$.", w(f1, k),
             [(w(f0, v - at(ic(f0), a)), "arith", ("$f'(0)$ нөхцөлийг ашиглаагүй байна.", "The condition on $f'(0)$ was not used.")), (w(f1, v), "arith", (f"Сүүлийн тогтмолыг $x = {a}$ гэж орлуулж олно.", f"The last constant comes from putting in $x = {a}$.")), (w(f1, 0), "no-c")],
             (f"$f'(x) = {pol(f1)}$. $f(x) = {pol(ic(f1))} + C$, $f({a}) = {rat(at(ic(f1), a))} + C = {v}$, $C = {rat(k)}$.", f"$f'(x) = {pol(f1)}$. $f(x) = {pol(ic(f1))} + C$ and $f({a}) = {rat(at(ic(f1), a))} + C = {v}$, so $C = {rat(k)}$."),
             ("Хоёр удаа интегралчилж, алхам бүрт тогтмолыг олоорой.", "Integrate twice and find the constant at each step."),
             [f"Eq(expand(diff({pe(ic(f1, k))}, x, 2) - ({pe(c)})), 0)", f"Eq(diff({pe(ic(f1, k))}, x).subs(x, 0), {d0})", f"Eq(({pe(ic(f1, k))}).subs(x, {a}), {v})"])


@A.kind("compare", 2, [(1, 5, 2, 4, 11), (0, -3, 4, 2, 6), (2, 7, 10, 5, -1)])
def _(a, u, v, b, t):
    d = v - u
    r = t + d
    g = f"G({b}) - F({b}) = G({a}) - F({a}) = {v} - {par(u)} = {d}"
    return P(f"$F$ ба $G$ нь нэг функцийн хоёр эх функц. $F({a}) = {u}$, $G({a}) = {v}$, $F({b}) = {t}$ бол $G({b})$-г олоорой.".replace(f"$G({b})$-г", f"$G({b})$ утгыг"), f"$F$ and $G$ are two antiderivatives of the same function. If $F({a}) = {u}$, $G({a}) = {v}$ and $F({b}) = {t}$, find $G({b})$.",
             n(r), [(n(t - d), "sign", ("Ялгаврыг эсрэг тийш нь авчээ.", "The difference was taken the wrong way round.")), (n(t), "arith", ("Хоёр эх функц тогтмол тоогоор ялгаатай байж болно.", "Two antiderivatives may differ by a constant.")), (n(d), "arith", ("Энэ нь зөвхөн хоёр эх функцийн ялгавар.", "That is only the difference of the two antiderivatives."))],
             (f"Нэг функцийн хоёр эх функц тогтмолоор ялгаатай: ${g}$. $G({b}) = {t} {'+' if d > 0 else '-'} {abs(d)} = {r}$.", f"Two antiderivatives of one function differ by a constant: ${g}$. $G({b}) = {t} {'+' if d > 0 else '-'} {abs(d)} = {r}$."),
             ("$G(x) - F(x)$ ялгавар $x$-ээс хамаарах уу?", "Does the difference $G(x) - F(x)$ depend on $x$?"), [f"Eq({r} - ({t}), {v} - ({u}))"])


@A.kind("reverse", 3, [(2, -6, 4), (2, 8, -5), (6, -12, 1)])
def _(a, b, m):
    t = Q(-b, a)
    k = m - at([Q(a, 2), b, 0], t)
    w = n(k)
    return P(f"$f(x) = {pol([a, b])}$ функцийн нэг эх функц $F(x)$-ийн хамгийн бага утга ${m}$. $F(0)$ утгыг олоорой.", f"One antiderivative $F(x)$ of $f(x) = {pol([a, b])}$ has least value ${m}$. Find $F(0)$.", w,
             [(n(m), "arith", (f"${m}$ нь $x = {rat(t)}$ үеийн утга, $x = 0$ үеийн утга биш.", f"${m}$ is the value at $x = {rat(t)}$, not at $x = 0$.")), (n(2 * m - k), "sign"), (n(t), "arith", ("Энэ нь хамгийн бага утга гарах $x$.", "That is the $x$ of the least value."))],
             (f"$F(x) = {pol([Q(a, 2), b, 0])} + C$. $f(x) = 0$ бол $x = {rat(t)}$. $F({rat(t)}) = {rat(m-k)} + C = {m}$, $C = {rat(k)}$, $F(0) = C$.", f"$F(x) = {pol([Q(a, 2), b, 0])} + C$. $f(x) = 0$ at $x = {rat(t)}$. $F({rat(t)}) = {rat(m-k)} + C = {m}$, so $C = {rat(k)}$ and $F(0) = C$."),
             ("$F$ хамгийн бага утгаа $F'(x) = f(x) = 0$ байх цэгт авна.", "$F$ is least where $F'(x) = f(x) = 0$."),
             [f"Eq(diff({pe([Q(a, 2), b, k])}, x).subs(x, {S(t)}), 0)", f"Eq(({pe([Q(a, 2), b, k])}).subs(x, {S(t)}), {m})"])


@A.kind("figure", 2, [(2, -2, 3), (-1, 4, -2), (1, 3, 5)])
def _(m, b, k):
    r = [Q(m, 2), b, k]
    w = lambda q: f"$F(x) = {pol(q)}$"
    p2 = {2: 2, -1: 2, 1: -2}[m]
    return P(f"Зурагт $y = f(x)$ функцийн график байна. $F$ нь $f$-ийн эх функц, $F(0) = {k}$. $F(x)$-ийн томьёог бичээрэй.", f"The figure shows the graph of $y = f(x)$. $F$ is an antiderivative of $f$ and $F(0) = {k}$. Write the formula of $F(x)$.",
             w(r), [(w([m, b, k]), "no-divide"), (w([m, b + k]), "arith", ("Энэ нь графикийг зөөсөн шулуун. Эхлээд $f$-ийг интегралчилна.", "That only shifts the line. Integrate $f$ first.")), (w([Q(m, 2), b, 0]), "no-c")],
             (f"Графикаас $f(x) = {lin(m, b)}$. $F(x) = {pol(r[:2] + [0])} + C$, $F(0) = C = {k}$.", f"From the graph $f(x) = {lin(m, b)}$. $F(x) = {pol(r[:2] + [0])} + C$ and $F(0) = C = {k}$."),
             ("Эхлээд шулууны тэгшитгэлийг уншаарай.", "Read the equation of the line first."),
             [f"Eq(expand(diff({pe(r)}, x) - ({m}*x+({b}))), 0)", f"Eq(({pe(r)}).subs(x, 0), {k})"],
             fig=plane(x=(-5, 5), y=(-5, 5), lines=[(m, b)], points=[(0, b), (p2, m * p2 + b)]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Риманы нийлбэр", "Riemann sums"),
         ("Талбайг ижил өргөнтэй зурвасаар ойролцоолно.", "An area is estimated with strips of equal width."),
         ("Зүүн ба баруун үзүүрийн нийлбэрийг бодох, алдааг үнэлэх, хязгаарт шилжих.", "Work out left and right sums, judge the error and pass to the limit."),
         ("Зурвасын талбай нь өргөн ба өндрийн үржвэр.", "The area of a strip is its width times its height."))


@B.kind("stripped-drill", 1, [([1, 0, 1], 0, 4, 4, 0), ([-1, 0, 10], 0, 3, 3, 1), ([1, 0, 0], 1, 3, 4, 0)])
def _(c, a, b, k, right):
    h = Q(b - a, k)
    v = [at(c, a + i * h) for i in range(k + 1)]
    L, R_ = h * sum(v[:-1]), h * sum(v[1:])
    r, o = (R_, L) if right else (L, R_)
    u = v[1:] if right else v[:-1]
    w = ("баруун", "right") if right else ("зүүн", "left")
    s = " + ".join(rat(t) for t in u)
    ex = f"\\left({s}\\right)" if h != 1 else s
    cal = f"{rat(h)} \\cdot {ex} = {rat(r)}" if h != 1 else f"{ex} = {rat(r)}"
    return P(f"${a} \\le x \\le {b}$ завсрыг ${k}$ тэнцүү хэсэгт хуваав. $f(x) = {pol(c)}$ функцийн Риманы нийлбэрийг {w[0]} үзүүрээр бодоорой.", f"The interval ${a} \\le x \\le {b}$ is divided into ${k}$ equal parts. Work out the Riemann sum of $f(x) = {pol(c)}$ with {w[1]} endpoints.",
             n(r), [(n(o), "arith", ("Нөгөө талын үзүүрийг ашиглажээ.", "The other endpoints were used.")), (n(h * sum(v)), "arith", ("Нэг зурвас илүү тоолжээ.", "One strip too many was counted.")), (n(DI(c, a, b)), "arith", ("Энэ нь талбайн яг утга. Зурвасуудын нийлбэрийг асуусан.", "That is the exact area. The sum of the strips was asked for."))] + ([(n(sum(u)), "arith", ("Зурвасын өргөнөөр үржүүлээгүй байна.", "The width of a strip was left out."))] if h != 1 else []),
             (f"Өргөн ${rat(h)}$. Өндрүүд: {', '.join(n(t) for t in u)}. Нийлбэр ${cal}$.", f"The width is ${rat(h)}$. The heights are {', '.join(n(t) for t in u)}. The sum is ${cal}$."),
             (f"Зурвас бүрийн өндрийг {w[0]} үзүүр дээрх функцийн утгаар авна.", f"The height of each strip is the value of the function at its {w[1]} end."),
             [f"Eq({S(h)}*({'+'.join(f'({pe(c)}).subs(x, {S(a + i * h)})' for i in (range(1, k+1) if right else range(k)))}), {S(r)})"])


@B.kind("modelling", 2, [(5, (12, 15, 18, 16, 10), 0), (10, (8, 14, 17, 11, 6), 1), (4, (30, 25, 21, 18, 12), 0)])
def _(h, v, right):
    L, R_ = h * sum(v[:-1]), h * sum(v[1:])
    r, o = (R_, L) if right else (L, R_)
    u = v[1:] if right else v[:-1]
    w = ("баруун", "right") if right else ("зүүн", "left")
    T = [h * i for i in range(5)]
    U = lambda t: unit(t, "л", "L")
    t = lambda a, b: table([a, *map(n, T)], [[b, *map(n, v)]])
    return P(f"Саванд ус урсан орох хурдыг ${h}$ минут тутам хэмжив. Эхний ${4*h}$ минутад орсон усны хэмжээг {w[0]} үзүүрийн нийлбэрээр ойролцоолоорой.{t('Хугацаа, мин', 'Хурд, л/мин')}", f"The rate at which water flows into a tank was measured every ${h}$ minutes. Estimate the amount of water that came in during the first ${4*h}$ minutes with a {w[1]} endpoint sum.{t('Time, min', 'Rate, L/min')}",
             U(r), [(U(o), "arith", ("Нөгөө талын үзүүрийг ашиглажээ.", "The other endpoints were used.")), (U(h * sum(v)), "arith", ("Дөрвөн зурваст таван утга ашиглажээ.", "Five values were used for four strips.")), (U(sum(u)), "arith", (f"${h}$ минутаар үржүүлээгүй байна.", f"The sum was not multiplied by ${h}$ minutes."))],
             (f"${h} \\cdot ({' + '.join(map(str, u))}) = {r}$ л.", f"${h} \\cdot ({' + '.join(map(str, u))}) = {r}$ L."),
             ("Нэг хэсэгт орсон ус нь хурд ба хугацааны үржвэр.", "The water in one part of the time is rate times time."), [f"Eq({h}*({'+'.join(map(str, u))}), {r})"])


@B.kind("figure", 2, [([Q(1, 4), 0, 1], 0), ([Q(-1, 4), 0, 10], 1), ([Q(1, 4), 0, 0], 1)])
def _(c, right):
    v = [at(c, t) for t in (0, 2, 4, 6)]
    u = v[1:] if right else v[:-1]
    r, o = 2 * sum(u), 2 * sum(v[:-1] if right else v[1:])
    w = ("баруун", "right") if right else ("зүүн", "left")
    f = fc(c)
    top = 12 if max(v) > 9 else 10
    path = [(0, 0)]
    for i, q in enumerate(u):
        path += [(2 * i, float(q)), (2 * i + 2, float(q)), (2 * i + 2, 0)]
    low = sum(u) * 2 < DI(c, 0, 6)
    ex = DI(c, 0, 6)
    return P("Зурагт муруйн доорх талбайг $0 \\le x \\le 6$ үед гурван зурвасаар ойролцоолжээ. Зурвасуудын нийт талбай муруйн доорх яг талбайгаас хэдээр ялгаатай вэ? Муруйн тэгшитгэл " + f"$y = {pol(c)}$.", f"In the figure the area under the curve for $0 \\le x \\le 6$ is estimated with three strips. By how much does the total area of the strips differ from the exact area under the curve? The equation of the curve is $y = {pol(c)}$.",
             n(abs(r - ex)), [(n(r), "arith", ("Энэ нь зурвасуудын талбай. Яг талбайтай жишээрэй.", "That is the area of the strips. Compare it with the exact area.")), (n(ex), "arith", ("Энэ нь яг талбай. Зурвасуудын талбайтай жишээрэй.", "That is the exact area. Compare it with the strips.")), (n(abs(o - ex)), "arith", ("Зурвасууд нөгөө талын үзүүрийг ашигласан байна. Зургийг дахин хараарай.", "The strips use the other endpoints. Look at the figure again."))],
             (f"Зурвасууд: $2 \\cdot ({' + '.join(rat(q) for q in u)}) = {rat(r)}$. Яг талбай ${IN(0, 6, pol(c))} = {rat(ex)}$. Ялгаа ${rat(abs(r-ex))}$.", f"Strips: $2 \\cdot ({' + '.join(rat(q) for q in u)}) = {rat(r)}$. Exact area ${IN(0, 6, pol(c))} = {rat(ex)}$. The difference is ${rat(abs(r-ex))}$."),
             ("Зурвас бүрийн өргөн $2$. Өндрийг зургаас уншаарай.", "Each strip is $2$ wide. Read the heights from the figure."),
             [f"Eq(Abs({S(r)} - {ci(pe(c), 0, 6)}), {S(abs(r-ex))})"],
             fig=plane(x=(0, 7), y=(0, top), data=True, yStep=2 if top > 10 else 1, paths=curve(f, (0, 7), (0, top)) + [path], regions=[[(2 * i, 0), (2 * i, float(q)), (2 * i + 2, float(q)), (2 * i + 2, 0)] for i, q in enumerate(u) if q]))


@B.kind("compare", 2, [("x^3 + 1", 0, 2, 1), ("\\frac{6}{x}", 1, 3, 0), ("20 - x^2", 0, 4, 0)])
def _(f, a, b, up):
    ch = lambda *q: "$" + " < ".join(q) + "$"
    r = ch("L", "S", "R") if up else ch("R", "S", "L")
    o = ch("R", "S", "L") if up else ch("L", "S", "R")
    w = [("буурдаг", "decreasing", "багасгаж", "too small"), ("өсдөг", "increasing", "ихэсгэж", "too large")][up]
    sm = {"x^3 + 1": "x**3+1", "\\frac{6}{x}": "6/x", "20 - x^2": "20-x**2"}[f]
    h = Q(b - a, 4)
    L = f"{S(h)}*({'+'.join(f'({sm}).subs(x, {S(a+i*h)})' for i in range(4))})"
    R_ = f"{S(h)}*({'+'.join(f'({sm}).subs(x, {S(a+i*h)})' for i in range(1, 5))})"
    fb = ("$S$ нь яг талбай. Нэг нийлбэр түүнээс их, нөгөө нь бага.", "$S$ is the exact area. One sum is greater than it and the other smaller.")
    return P(f"$y = {f}$ муруйн доорх ${a} \\le x \\le {b}$ үеийн талбайг $S$, дөрвөн зурвастай зүүн үзүүрийн нийлбэрийг $L$, баруун үзүүрийнхийг $R$ гэе. $L$, $R$, $S$-ийг багаас нь их рүү $<$ тэмдгээр жагсаагаарай.".replace("$L$, $R$, $S$-ийг", "$L$, $R$, $S$ гурвыг"), f"Let $S$ be the area under $y = {f}$ for ${a} \\le x \\le {b}$, $L$ the left endpoint sum with four strips and $R$ the right endpoint sum. Put $L$, $R$, $S$ in order from least to greatest with $<$.",
             r, [(o, "sign", (f"Энэ завсарт функц {w[0]}.", f"The function is {w[1]} on this interval.")), (ch("L", "R", "S") if up else ch("R", "L", "S"), "arith", fb), (ch("S", "L", "R") if up else ch("S", "R", "L"), "arith", fb)],
             (f"Функц {w[0]} тул зурвас бүрт {'зүүн үзүүрийн утга хамгийн бага, баруун үзүүрийнх хамгийн их' if up else 'баруун үзүүрийн утга хамгийн бага, зүүн үзүүрийнх хамгийн их'}: {r}.", f"The function is {w[1]}, so in every strip the {'left' if up else 'right'} end gives the least value and the {'right' if up else 'left'} end the greatest: {r}."),
             ("Функц энэ завсарт өсөх үү, буурах уу?", "Does the function rise or fall on this interval?"),
             [f"{L} {'<' if up else '>'} {R_}"] + ([] if "frac" in f else [f"{L} {'<' if up else '>'} {ci(sm, a, b)}", f"{R_} {'>' if up else '<'} {ci(sm, a, b)}"]))


@B.kind("reverse", 3, [(2, 14, 6, "0.5"), (1, 9, 5, "0.2"), (3, 8, 4, "0.1")])
def _(u, v, L, e):
    d = (v - u) * L
    r = int(Q(d) / Q(e))
    return P(f"Өсдөг $f$ функцийн хувьд $f(0) = {u}$, $f({L}) = {v}$. $0 \\le x \\le {L}$ завсрыг $n$ тэнцүү хэсэгт хуваахад баруун ба зүүн үзүүрийн нийлбэрийн ялгавар ${e}$-ээс ихгүй байх хамгийн бага $n$-ийг олоорой.".replace(f"ялгавар ${e}$-ээс ихгүй байх", f"ялгавар $d$ нь $d \\le {e}$ нөхцөлийг хангах"), f"An increasing function $f$ has $f(0) = {u}$ and $f({L}) = {v}$. The interval $0 \\le x \\le {L}$ is divided into $n$ equal parts. Find the least $n$ for which the difference $d$ between the right and left endpoint sums satisfies $d \\le {e}$.",
             n(r), [(n(int(Q(L) / Q(e))), "arith", ("$f$-ийн өөрчлөлтийг тооцоогүй байна.", "The change in $f$ was not used.")), (n(int(Q(v - u) / Q(e))), "arith", ("Завсрын уртыг тооцоогүй байна.", "The length of the interval was not used.")), (n(int(Q(v * L) / Q(e))), "arith", (f"$f(0) = {u}$-г хасаагүй байна.".replace(f"$f(0) = {u}$-г", f"$f(0) = {u}$ утгыг"), f"$f(0) = {u}$ was not subtracted."))],
             (f"Дунд гишүүд хасагдаж, зөвхөн захын хоёр зурвас үлдэнэ: $d = \\frac{{{L}}}{{n}}({v} - {u}) = \\frac{{{d}}}{{n}} \\le {e}$, $n \\ge {r}$.", f"The middle terms cancel and only the two end strips remain: $d = \\frac{{{L}}}{{n}}({v} - {u}) = \\frac{{{d}}}{{n}} \\le {e}$, so $n \\ge {r}$."),
             ("Хоёр нийлбэрт ямар өндрүүд давхардах вэ?", "Which heights appear in both sums?"), [f"Eq(Rational({d}, {r}), {S(Q(e))})", f"Rational({d}, {r-1}) > {S(Q(e))}"])


@B.kind("multi-step", 3, [2, 3, 1])
def _(b):
    r = Q(b ** 3, 3)
    c = "" if b == 1 else f"{b**3}"
    s = F(f"{c}(n + 1)(2n + 1)", "6n^2")
    return P(f"$y = x^2$ муруйн доорх $0 \\le x \\le {b}$ үеийн талбайг $n$ тэнцүү зурвасаар ойролцооллоо. Баруун үзүүрийн нийлбэр $R_n = {s}$. $n \\to \\infty$ үеийн хязгаараар талбайн яг утгыг олоорой.", f"The area under $y = x^2$ for $0 \\le x \\le {b}$ is estimated with $n$ equal strips. The right endpoint sum is $R_n = {s}$. Find the exact area as the limit when $n \\to \\infty$.",
             n(r), [(n(r / 2), "arith", ("$2n$ дэх $2$ гэсэн коэффициентийг орхижээ.", "The coefficient $2$ in $2n$ was left out.")), (n(Q(b ** 3)), "arith", ("$n^2$-ын коэффициентүүдийн харьцааг дахин бодоорой: хүртвэрт $2$, хуваарьт $6$ бий.", "Work out the ratio of the $n^2$ coefficients again: there is a $2$ on top and a $6$ below.")), (n(0), "arith", ("Хүртвэр ба хуваарийн зэрэг тэнцүү тул хязгаар тэг биш.", "The top and the bottom have the same degree, so the limit is not zero.")), (n(2 * r), "arith", ("$6$-д хуваасан тооцоогоо шалгаарай.", "Check the division by $6$."))],
             (f"$R_n = {rat(Q(b**3, 6))} \\cdot \\left(1 + \\frac{{1}}{{n}}\\right)\\left(2 + \\frac{{1}}{{n}}\\right) \\to {rat(Q(b**3, 6))} \\cdot 2 = {rat(r)}$.",) * 2,
             ("Хүртвэр ба хуваарийг $n^2$-д хуваагаарай.", "Divide the top and the bottom by $n^2$."), [f"Eq(limit({b**3}*(x+1)*(2*x+1)/(6*x**2), x, oo), {S(r)})", f"Eq({ci('x**2', 0, b)}, {S(r)})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Тэмдэгтэй талбай ба чанарууд", "Signed area and properties"),
         ("$x$ тэнхлэгийн дээрх хэсэг нэмэх, доорх хэсэг хасах тэмдэгтэй.", "Parts above the $x$-axis count as plus, parts below as minus."),
         ("Тодорхой интегралыг зураг, геометр, чанараар нь эх функцгүйгээр олох.", "Find a definite integral from a picture, from geometry or from its properties, without an antiderivative."),
         ("$\\int_a^c f(x)\\,dx = \\int_a^b f(x)\\,dx + \\int_b^c f(x)\\,dx$.", "$\\int_a^c f(x)\\,dx = \\int_a^b f(x)\\,dx + \\int_b^c f(x)\\,dx$."))

LN = [[(0, 0), (2, 4), (4, 0), (6, -2), (8, 0)], [(0, 3), (2, 3), (4, 0), (6, -3), (8, 0)], [(0, -2), (2, -2), (4, 0), (7, 3), (8, 3)]]


@C.kind("figure", 1, [0, 1, 2])
def _(i):
    p = LN[i]
    u, v = poly_int(p, hi=4), poly_int(p, lo=4)
    r = u + v
    return P(f"Зурагт $y = f(x)$ функцийн график байна. ${IN(0, 8, 'f(x)')}$ утгыг олоорой.", f"The figure shows the graph of $y = f(x)$. Find ${IN(0, 8, 'f(x)')}$.",
             n(r), [(n(abs(u) + abs(v)), "signed"), (n(-r), "sign", ("Тэнхлэгийн дээрх хэсэг эерэг байна.", "The part above the axis is positive.")), (n(max(u, v)), "arith", ("Зөвхөн тэнхлэгийн дээрх хэсгийг тооцжээ.", "Only the part above the axis was counted."))],
             (f"$0 \\le x \\le 4$ үед ${rat(u)}$, $4 \\le x \\le 8$ үед ${rat(v)}$. Нийлбэр ${rat(r)}$.", f"For $0 \\le x \\le 4$ it is ${rat(u)}$, for $4 \\le x \\le 8$ it is ${rat(v)}$. The sum is ${rat(r)}$."),
             ("Гурвалжин ба трапецуудад хувааж, доорх хэсгийг хасаарай.", "Split it into triangles and trapeziums, and subtract what is below."),
             [f"Eq({chk_line(p)}, {S(r)})"], fig=plane(x=(0, 9), y=(-4, 5), paths=[p]))


@C.kind("reverse", 2, [(0, 3, 5, 12, 4, 2, -1), (1, 4, 6, 10, -3, 3, 2), (-2, 1, 7, 5, 9, 4, 3)])
def _(a, b, c, whole, tail, k, m):
    part = whole - tail
    r = k * part + m * (b - a)
    e = f"{k}f(x) {'+' if m > 0 else '-'} {abs(m)}"
    return P(f"${IN(a, c, 'f(x)')} = {whole}$, ${IN(b, c, 'f(x)')} = {tail}$ бол ${IN(a, b, e)}$ интегралыг олоорой.", f"Given ${IN(a, c, 'f(x)')} = {whole}$ and ${IN(b, c, 'f(x)')} = {tail}$, find ${IN(a, b, e)}$.",
             n(r), [(n(k * part + m), "arith", (f"${abs(m)}$ тогтмолын интеграл нь завсрын урттай үржигдэнэ.", f"The integral of the constant ${abs(m)}$ is multiplied by the length of the interval.")), (n(k * (whole + tail) + m * (b - a)), "sign", ("Хэсгийн интегралыг нийтээс хасна. Нэмжээ.", "The part must be subtracted from the whole. It was added.")), (n(part), "arith", ("Энэ нь зөвхөн $f(x)$-ийн интеграл.", "That is the integral of $f(x)$ alone."))],
             (f"${IN(a, b, 'f(x)')} = {whole} - {par(tail)} = {part}$. ${k} \\cdot {par(part)} {'+' if m > 0 else '-'} {abs(m)} \\cdot {b-a} = {r}$.",) * 2,
             ("Эхлээд $f(x)$-ийн интегралыг хэрэгтэй завсарт олоорой.", "First find the integral of $f(x)$ over the interval you need."), [f"Eq({k}*({whole}-({tail})) + ({m})*({b}-({a})), {r})"])


@C.kind("recall", 2, [("\\sqrt{9 - x^2}", -3, 3, "\\frac{9\\pi}{2}", "9*pi/2", ["9\\pi", "\\frac{9\\pi}{4}", "3\\pi"], 3, "хагас", "half", "sqrt(9-x**2)"), ("\\sqrt{16 - x^2}", 0, 4, "4\\pi", "4*pi", ["8\\pi", "16\\pi", "2\\pi"], 4, "дөрөвний нэг", "a quarter", "sqrt(16-x**2)"), ("\\sqrt{100 - x^2}", -10, 0, "25\\pi", "25*pi", ["50\\pi", "100\\pi", "5\\pi"], 10, "дөрөвний нэг", "a quarter", "sqrt(100-x**2)")])
def _(f, a, b, r, rs, w, rad, mn, en, s):
    whole, other = (w[0], w[1]) if rad == 3 else (w[1], w[0])
    return P(f"${IN(a, b, f)}$ интегралыг геометрийн утгаар нь олоорой.", f"Find ${IN(a, b, f)}$ from its geometric meaning.",
             f"${r}$", [(f"${whole}$", "arith", ("Энэ нь бүтэн дугуйн талбай.", "That is the area of the whole disc.")), (f"${other}$", "arith", ("Завсарт дугуйн ямар хэсэг оногдохыг зураад хараарай.", "Sketch it to see what part of the disc lies over the interval.")), (f"${w[2]}$", "arith", ("Энэ нь нумын урт. Дугуйн талбайн $\\pi r^2$ томьёог ашиглаарай.", "That is the length of the arc. Use the area of a disc, $\\pi r^2$."))],
             (f"$y = {f}$ нь ${rad}$ радиустай тойргийн дээд хэсэг. Энэ завсарт дугуйн {mn} хэсэг байна: ${r}$.", f"$y = {f}$ is the upper part of a circle of radius ${rad}$. Over this interval lies {en} of the disc: ${r}$."),
             (f"$y = {f}$ гэж аваад хоёр талыг квадрат зэрэгт дэвшүүлээрэй. Ямар муруй гарах вэ?", f"Write $y = {f}$ and square both sides. What curve do you get?"), [f"Eq({rs}, pi*{rad}**2*Rational({b-a}, {4*rad}))"])


@C.kind("reverse", 3, [(1, 4, 8, 5, 9, 2), (0, 3, 5, 12, 4, -3), (-2, 2, 7, 6, 10, 1)])
def _(a, b, c, up, dn, k):
    r = up - dn + k * (c - a)
    e = f"f(x) {'+' if k > 0 else '-'} {abs(k)}"
    return P(f"$y = f(x)$ график $x$ тэнхлэгийг $x = {a}$, $x = {b}$, $x = {c}$ дээр огтолно. $x$ тэнхлэг ба графикийн хоорондох талбай ${a} < x < {b}$ үед тэнхлэгийн дээр ${up}$, ${b} < x < {c}$ үед доор ${dn}$. ${IN(a, c, e)}$ интегралыг олоорой.", f"The graph of $y = f(x)$ meets the $x$-axis at $x = {a}$, $x = {b}$ and $x = {c}$. The area between the $x$-axis and the graph is ${up}$ above the axis for ${a} < x < {b}$ and ${dn}$ below it for ${b} < x < {c}$. Find ${IN(a, c, e)}$.",
             n(r), [(n(up + dn + k * (c - a)), "signed"), (n(up - dn), "arith", ("Тогтмолын интегралыг орхижээ.", "The integral of the constant was left out.")), (n(up - dn + k), "arith", ("Тогтмолыг завсрын уртаар үржүүлээгүй байна.", "The constant was not multiplied by the length of the interval."))],
             (f"${IN(a, c, 'f(x)')} = {up} - {dn} = {up-dn}$. Тогтмолын интеграл ${k} \\cdot {c-a} = {k*(c-a)}$. Нийлбэр ${r}$.", f"${IN(a, c, 'f(x)')} = {up} - {dn} = {up-dn}$. The integral of the constant is ${k} \\cdot {c-a} = {k*(c-a)}$. The sum is ${r}$."),
             ("Доорх хэсгийн талбай интегралд ямар тэмдэгтэй орох вэ?", "With what sign does the area below enter the integral?"), [f"Eq({up} - {dn} + ({k})*({c}-({a})), {r})"])


@C.kind("recall", 2, [(2, "x^5 - 4x^3 + 3", "x**5-4*x**3+3", "3", 12), (1, "7x^9 - x + 6x^2", "7*x**9-x+6*x**2", "6x^2", 4), (3, "\\sin x + x^2", "sin(x)+x**2", "x^2", 18)])
def _(a, f, s, ev, r):
    e = f
    half = Q(r, 2)
    odd = {2: "x^5 - 4x^3", 1: "7x^9 - x", 3: "\\sin x"}[a]
    return P(f"${IN(-a, a, e)}$ интегралыг тэгш, сондгой функцийн чанар ашиглан олоорой.", f"Find ${IN(-a, a, e)}$ using the properties of even and odd functions.",
             n(r), [(n(half), "arith", ("Зөвхөн $x > 0$ хэсгийг авчээ. Тэгш функцийн хоёр хэсэг тэнцүү.", "Only the part with $x > 0$ was taken. An even function has two equal halves.")), (n(0), "arith", ("Функц бүхэлдээ сондгой биш. Тэгш хэсэг нь үлдэнэ.", "The function is not odd as a whole. Its even part remains.")), (n(-r), "sign")],
             (f"${odd}$ хэсэг сондгой тул интеграл нь $0$. Үлдсэн нь ${IN(-a, a, ev)} = {r}$.", f"The part ${odd}$ is odd, so its integral is $0$. What remains is ${IN(-a, a, ev)} = {r}$."),
             ("Гишүүдийг тэгш ба сондгой гэж ялгаарай.", "Sort the terms into even and odd ones."), [f"Eq({ci(s, -a, a)}, {r})"])


OD = [(0, "1", "x^2", "\\sqrt{x}", "x", ("P", "R", "Q"), "$0 < x < 1$ үед $x^2 < x < \\sqrt{x}$", "For $0 < x < 1$ we have $x^2 < x < \\sqrt{x}$", ("x**2", "x", "sqrt(x)"), 1),
      (1, "2", "x^3", "\\sqrt{x}", "x^2", ("Q", "R", "P"), "$1 < x < 2$ үед $\\sqrt{x} < x^2 < x^3$", "For $1 < x < 2$ we have $\\sqrt{x} < x^2 < x^3$", ("sqrt(x)", "x**2", "x**3"), 2),
      (0, "\\frac{\\pi}{4}", "\\cos x", "", "\\sin x", ("R", "P", "Q"), "$0 < x < \\frac{\\pi}{4}$ үед $\\sin x < \\cos x < 1$", "For $0 < x < \\frac{\\pi}{4}$ we have $\\sin x < \\cos x < 1$", ("sin(x)", "cos(x)", "1"), "pi/4")]


@C.kind("compare", 2, [0, 1, 2])
def _(i):
    a, b, p, q, r, o, mn, en, s, bs = OD[i]
    ch = lambda t: "$" + " < ".join(t) + "$"
    J = lambda e: f"\\int_{{{a}}}^{{{b}}} {e}{chr(92) + ',' if e else ''}dx"
    if i == 2:
        J = lambda e: f"\\int_{{0}}^{{\\frac{{\\pi}}{{4}}}} {e + chr(92) + ',' if e else ''}dx"
    ns = [f"{ci(t, a, bs)}" for t in s]
    fb = ("Завсарт нэг $x$ авч гурван функцийн утгыг жишээрэй.", "Take one $x$ from the interval and compare the three functions there.")
    return P(f"$P = {J(p)}$, $Q = {J(q)}$, $R = {J(r)}$. Интегралуудыг бодолгүйгээр $P$, $Q$, $R$ гурвыг багаас нь их рүү $<$ тэмдгээр жагсаагаарай.", f"$P = {J(p)}$, $Q = {J(q)}$, $R = {J(r)}$. Without working out the integrals, put $P$, $Q$, $R$ in order from least to greatest with $<$.",
             ch(o), [(ch(o[::-1]), "sign", ("Дараалал яг эсрэг байна.", "The order is exactly reversed.")), (ch((o[1], o[0], o[2])), "arith", fb), (ch((o[0], o[2], o[1])), "arith", fb)],
             (f"{mn}. Их функцийн интеграл нь мөн их: {ch(o)}.", f"{en}. The greater function has the greater integral: {ch(o)}."),
             ("Завсрын бүх цэгт утга нь их байгаа функцийн интеграл нь мөн их.", "On the same interval, the greater function has the greater integral."), [f"{ns[0]} < {ns[1]}", f"{ns[1]} < {ns[2]}"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Анализын үндсэн теорем", "The fundamental theorem"),
         ("Эх функцийн хоёр үзүүрийн утгын ялгавар.", "The difference of the antiderivative at the two ends."),
         ("Тодорхой интегралыг эх функцээр бодож, хуримтлалын функцийг судлах.", "Evaluate definite integrals with an antiderivative and study accumulation functions."),
         ("$\\int_a^b f(x)\\,dx = F(b) - F(a)$, $\\left(\\int_a^x f(t)\\,dt\\right)' = f(x)$.", "$\\int_a^b f(x)\\,dx = F(b) - F(a)$, $\\left(\\int_a^x f(t)\\,dt\\right)' = f(x)$."))


@D.kind("direct", 1, [([3, -2, 0], 2, 3), ([6, 0, -5], -1, 2), ([4, 0, -6, 1], 1, 2)])
def _(c, a, b):
    u, v = at(ic(c), b), at(ic(c), a)
    return P(f"${IN(a, b, pol(c))}$ интегралыг бодоорой.", f"Work out ${IN(a, b, pol(c))}$.",
             n(u - v), [(n(u + v), "plus"), (n(at(c, b) - at(c, a)), "integrand"), (n(u), "top-only"), (n(v - u), "reversed")],
             (f"$F(x) = {pol(ic(c))}$. $F({b}) - F({a}) = {rat(u)} - {par(v)} = {rat(u-v)}$.",) * 2, ("Эх функцийг олоод хоёр хязгаарыг орлуулаарай.", "Find the antiderivative and put in both limits."), [f"Eq({ci(pe(c), a, b)}, {S(u-v)})"])


@D.kind("reverse", 2, [(3, 10, 2), (-2, 15, 5), (1, 12, 3)])
def _(b, v, k):
    o = -(k + b)
    return P(f"$k > 0$ бөгөөд ${IN(0, 'k', pol([2, b]))} = {v}$ бол $k$-г олоорой.", f"Given $k > 0$ and ${IN(0, 'k', pol([2, b]))} = {v}$, find $k$.",
             n(k), [(n(o), "arith", ("Квадрат тэгшитгэлийн энэ шийд $k > 0$ нөхцөлийг хангахгүй.", "This solution of the quadratic does not satisfy $k > 0$.")), (n(-o), "sign", ("Үржигдэхүүн болгон задлахад тэмдэг алджээ.", "A sign was lost in the factoring.")), (n(Q(v - b, 2)), "integrand", ("Интегралчлаагүй, функцийн утгыг тэнцүүлжээ.", "The function itself was set equal to the number, without integrating."))],
             (f"$k^2 {'+' if b > 0 else '-'} {abs(b) if abs(b) != 1 else ''}k = {v}$, $(k - {k})(k + {-o}) = 0$, $k > 0$ тул $k = {k}$.", f"$k^2 {'+' if b > 0 else '-'} {abs(b) if abs(b) != 1 else ''}k = {v}$, $(k - {k})(k + {-o}) = 0$, and $k > 0$ gives $k = {k}$."),
             ("Интегралыг $k$-гаар илэрхийлж тэгшитгэл зохиогоорой.", "Write the integral in terms of $k$ and make an equation."), [f"Eq({ci(f'2*x+({b})', 0, k)}, {v})", f"Eq({o}**2+({b})*({o}), {v})" if o >= 0 else f"Eq(({o})**2+({b})*({o}), {v})"])


@D.kind("recall", 2, [([1, 0, -2, 0], 1, 3), ([1, -4, 0], 2, 5), ([2, 0, 0, -9], 0, 2)])
def _(c, a, b):
    f, I_ = at(c, b), DI(c, a, b)
    return P(f"$A(x) = {IN(a, 'x', pol(c, 't'), 't')}$ бол $A'({b})$ утгыг олоорой.", f"If $A(x) = {IN(a, 'x', pol(c, 't'), 't')}$, find $A'({b})$.",
             n(f), [(n(I_), "arith", (f"Энэ нь $A({b})$. Уламжлалыг асуусан.", f"That is $A({b})$. The derivative was asked for.")), (n(f - at(c, a)), "arith", ("Доод хязгаар дахь утгыг хасах шаардлагагүй. Доод хязгаар тогтмол.", "The value at the lower limit is not subtracted. The lower limit is constant.")), (n(at(dc(c), b)), "derivative", ("Интегралын доорх функцийг дифференциалчилжээ.", "The integrand itself was differentiated."))],
             (f"$A'(x) = {pol(c)}$ тул $A'({b}) = {rat(f)}$.", f"$A'(x) = {pol(c)}$, so $A'({b}) = {rat(f)}$."), ("Интегралыг бодох шаардлагагүй.", "There is no need to work out the integral."),
             [f"Eq(diff({ci(pe(c).subs(x, sp.Symbol('t')), a, 'x').replace('(x, ', '(t, ')}, x).subs(x, {b}), {S(f)})"])


AC = [[(0, 3), (2, 3), (4, 0), (6, -2), (8, 0)], [(0, -2), (2, 0), (5, 3), (8, 0)], [(0, 2), (2, 0), (4, -2), (5, 0), (7, 4), (8, 4)]]


@D.kind("figure", 3, [0, 1, 2])
def _(i):
    p = AC[i]
    end = poly_int(p)
    first = poly_int(p, hi=4) if i == 0 else poly_int(p, hi=2)
    r = max(first, end)
    pos = {0: first, 1: end - first, 2: poly_int(p, lo=5)}[i]
    top = max(q[1] for q in p)
    w = {0: [(end, ("Энэ нь $g(8)$. $f$ сөрөг болсноос хойш $g$ буурдаг.", "That is $g(8)$. After $f$ becomes negative, $g$ falls.")), (first - (end - first), ("Доорх хэсгийн талбайг нэмжээ.", "The area below the axis was added.")), (4, ("Энэ нь хамгийн их утга гарах $x$.", "That is the $x$ of the greatest value."))],
         1: [(pos, ("Эхний сөрөг хэсгийг тооцоогүй байна.", "The first, negative part was not counted.")), (pos - first, ("Доорх хэсгийн талбайг нэмжээ.", "The area below the axis was added.")), (8, ("Энэ нь хамгийн их утга гарах $x$.", "That is the $x$ of the greatest value."))],
         2: [(first, ("Энэ нь $g(2)$. $x = 8$ үеийн утгатай жишээрэй.", "That is $g(2)$. Compare it with the value at $x = 8$.")), (pos, ("Өмнөх хэсгүүдийг тооцоогүй байна.", "The parts before it were not counted.")), (first + 3 + pos, ("Доорх хэсгийн талбайг нэмжээ.", "The area below the axis was added."))]}[i]
    why = [("$g' = f$. $0 < x < 4$ үед $g$ өсөж, дараа нь буурна. $g(4) = 6 + 3 = 9$.", "$g' = f$. $g$ rises for $0 < x < 4$ and then falls. $g(4) = 6 + 3 = 9$."),
           ("$g' = f$. $g$ эхлээд буурч, $x > 2$ үед өснө. $g(0) = 0$, $g(8) = -2 + 9 = 7$.", "$g' = f$. $g$ first falls and rises for $x > 2$. $g(0) = 0$, $g(8) = -2 + 9 = 7$."),
           ("$g' = f$. $g(2) = 2$. $2 < x < 5$ үед $g$ буурч, дараа нь өснө: $g(8) = 2 - 3 + 8 = 7$.", "$g' = f$. $g(2) = 2$. $g$ falls for $2 < x < 5$ and then rises: $g(8) = 2 - 3 + 8 = 7$.")][i]
    assert r == {0: 9, 1: 7, 2: 7}[i] and top <= 5
    return P(f"Зурагт $y = f(x)$ функцийн график байна. $g(x) = {IN(0, 'x', 'f(t)', 't')}$ функцийн $0 \\le x \\le 8$ завсар дээрх хамгийн их утгыг олоорой.", f"The figure shows the graph of $y = f(x)$. Find the greatest value of $g(x) = {IN(0, 'x', 'f(t)', 't')}$ on $0 \\le x \\le 8$.",
             n(r), [(n(v), "arith", fb) for v, fb in w], why, ("$g$ хаана өсөж, хаана буурах вэ? $g' = f$.", "Where does $g$ rise and where does it fall? $g' = f$."),
             [f"Eq({chk_line(p[:3]) if i == 0 else chk_line(p)}, {S(r)})", f"{S(r)} >= {S(end)}", f"{S(r)} >= {S(first)}"], fig=plane(x=(0, 9), y=(-4, 5), paths=[p]))


@D.kind("figure", 2, [((0, 1, 2, 4), (3, 5, 4, 10), (2, 1, -1, 6), 1, 4), ((-1, 0, 2, 3), (7, 4, -2, 1), (-3, -4, 0, 5), -1, 2), ((0, 2, 3, 5), (-6, 1, 8, 2), (4, 5, 3, -7), 2, 5)])
def _(X_, f, d, a, b):
    u, v = f[X_.index(b)], f[X_.index(a)]
    du, dv = d[X_.index(b)], d[X_.index(a)]
    e = b * b - a * a
    r = u - v + e
    t = table(["$x$", *map(n, X_)], [["$f(x)$", *map(n, f)], ["$f'(x)$", *map(n, d)]])
    e_ = "f'(x) + 2x"
    return P(f"Хүснэгтэд дифференциалчлагдах $f$ функц ба түүний уламжлалын зарим утгыг өгчээ. ${IN(a, b, e_)}$ интегралыг олоорой.{t}", f"The table gives some values of a differentiable function $f$ and its derivative. Find ${IN(a, b, e_)}$.{t}",
             n(r), [(n(du - dv + e), "integrand", ("$f'$-ийн утгуудыг хасжээ. $f'$-ийн эх функц нь $f$.", "The values of $f'$ were subtracted. The antiderivative of $f'$ is $f$.")), (n(u - v), "arith", ("$2x$-ийн интегралыг орхижээ.", "The integral of $2x$ was left out.")), (n(v - u + e), "reversed"), (n(u + v + e), "plus")],
             (f"${IN(a, b, chr(39).join(['f', '(x)']))} = f({b}) - f({a}) = {u} - {par(v)} = {u-v}$. ${IN(a, b, '2x')} = {b*b} - {a*a} = {e}$. Нийлбэр ${r}$.", f"${IN(a, b, chr(39).join(['f', '(x)']))} = f({b}) - f({a}) = {u} - {par(v)} = {u-v}$. ${IN(a, b, '2x')} = {b*b} - {a*a} = {e}$. The sum is ${r}$."),
             ("$f'(x)$-ийн эх функц юу вэ?", "What is an antiderivative of $f'(x)$?"), [f"Eq({u}-({v}) + {ci('2*x', a, b)}, {r})"])


@D.kind("multi-step", 3, [(5, 2), (6, 4), (8, 3)])
def _(b, a):
    r = Q(a * a + (b - a) ** 2, 2)
    s = Q(b * b, 2) - a * b
    return P(f"${IN(0, b, f'|x - {a}|')}$ интегралыг бодоорой.", f"Work out ${IN(0, b, f'|x - {a}|')}$.",
             n(r), [(n(s), "signed", (f"Модулийг тооцоогүй байна. $x < {a}$ үед $|x - {a}| = {a} - x$.", f"The absolute value was ignored. For $x < {a}$, $|x - {a}| = {a} - x$.")), (n(Q((b - a) ** 2, 2)), "half", (f"$0 < x < {a}$ хэсгийг орхижээ.", f"The part $0 < x < {a}$ was left out.")), (n(2 * r), "arith", ("Гурвалжны талбайд хагаслахаа мартжээ.", "The half in the area of a triangle was forgotten."))],
             (f"${IN(0, a, f'{a} - x')} + {IN(a, b, f'x - {a}')} = {rat(Q(a*a, 2))} + {rat(Q((b-a)**2, 2))} = {rat(r)}$.",) * 2, (f"Завсрыг $x = {a}$ дээр хувааж, модулийг тайлаарай.", f"Split the interval at $x = {a}$ and remove the absolute value."),
             [f"Eq({ci(f'{a}-x', 0, a)} + {ci(f'x-{a}', a, b)}, {S(r)})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Хувиргаад интегралчлах", "Rewrite, then integrate"),
         ("Үржвэр ба ногдворыг эхлээд хувиргана. $(ax + b)$ байвал $a$-д хуваана.", "Rewrite products and quotients first. With $(ax + b)$ inside, divide by $a$."),
         ("Интегралын доорх илэрхийллийг хувиргах, шугаман дотоод функцтэй интеграл, синус ба косинусын интеграл.", "Rewrite the integrand, integrate with a linear inside function, and integrate sine and cosine."),
         ("$\\int (ax + b)^n\\,dx = \\frac{(ax + b)^{n + 1}}{a(n + 1)} + C$, $n \\ne -1$.", "$\\int (ax + b)^n\\,dx = \\frac{(ax + b)^{n + 1}}{a(n + 1)} + C$, $n \\ne -1$."))


@E.kind("direct", 1, [("x(3x - 4)", "x*(3*x-4)", [3, -4, 0], "\\frac{x^2}{2}\\left(\\frac{3x^2}{2} - 4x\\right)"), ("(x + 3)^2 - 9", "(x+3)**2-9", [1, 6, 0], None), ("\\frac{x^4 + 6x^3}{x^2}", "(x**4+6*x**3)/x**2", [1, 6, 0], "\\frac{\\frac{x^5}{5} + \\frac{3x^4}{2}}{\\frac{x^3}{3}}")])
def _(f, s, c, bad):
    F0 = ic(c)
    w = lambda q: f"${pol(q)} + C$"
    dom = ("$x > 0$ үед ", "For $x > 0$, find ") if "frac" in f else ("", "Find ")
    e = f
    fb = ("Үржвэрийн интеграл нь интегралуудын үржвэр биш.", "The integral of a product is not the product of the integrals.") if "frac" not in f else ("Ногдворын интеграл нь интегралуудын ногдвор биш.", "The integral of a quotient is not the quotient of the integrals.")
    return P(f"{dom[0]}${UN(e)}$ интегралыг бодоорой.", f"{dom[1]}${UN(e)}$.", w(F0),
             [(w(c + [0]), "no-divide"), (w(dc(c)), "derivative"), (f"${bad} + C$", "arith", fb) if bad else (w([Q(1, 3), 0, 0, 0]), "arith", ("Хаалтын квадратыг задлахад дунд гишүүн гарна.", "Expanding the square gives a middle term."))],
             (f"${f} = {pol(c)}$. Интеграл нь ${pol(F0)} + C$.", f"${f} = {pol(c)}$. The integral is ${pol(F0)} + C$."), ("Эхлээд олон гишүүнт болгож хялбарчлаарай.", "First simplify it to a polynomial."),
             [f"Eq(expand(simplify({s}) - ({pe(c)})), 0)", f"Eq(expand(diff({pe(F0)}, x) - ({pe(c)})), 0)"])


@E.kind("direct", 2, [(2, 1, 4), (3, -2, 5), (5, 4, 3)])
def _(a, b, m):
    i = f"({lin(a, b)})"
    w = lambda t, d: f"${F(f'{i}^{t}', d)} + C$"
    return P(f"${UN(f'{i}^{m}')}$ интегралыг бодоорой.", f"Find ${UN(f'{i}^{m}')}$.", w(m + 1, a * (m + 1)),
             [(w(m + 1, m + 1), "inner"), (f"${F(f'{a}{i}^{m+1}', m+1)} + C$", "inner", (f"${a}$ тоогоор хуваахын оронд үржүүлжээ.", f"This multiplies by ${a}$ instead of dividing by it.")), (f"${a*m}{i}^{m-1} + C$", "derivative"), (w(m + 1, a * m), "no-divide", ("Хуучин зэрэгт хуваажээ. Шинэ зэрэгт хуваана.", "The division was by the old power. Divide by the new one."))],
             (f"Зэрэг ${m} + 1 = {m+1}$, дотоод коэффициент ${a}$: ${F(f'{i}^{m+1}', f'{a} {chr(92)}cdot {m+1}')} + C = {F(f'{i}^{m+1}', a*(m+1))} + C$.", f"The power is ${m} + 1 = {m+1}$ and the inside coefficient is ${a}$: ${F(f'{i}^{m+1}', f'{a} {chr(92)}cdot {m+1}')} + C = {F(f'{i}^{m+1}', a*(m+1))} + C$."),
             ("Хариугаа гинжин дүрмээр дифференциалчлахад илүү үржигдэхүүн гарах уу?", "Does the chain rule give an extra factor when you check your answer?"),
             [f"Eq(expand(diff(({a}*x+({b}))**{m+1}/{a*(m+1)}, x) - ({a}*x+({b}))**{m}), 0)"])


@E.kind("reverse", 2, [(5, 2, 18, 3), (3, -1, 20, 5), (4, 7, -10, -2)])
def _(m, b, M, k):
    i = f"(kx {'+' if b > 0 else '-'} {abs(b)})"
    r = ("-" if M < 0 else "") + F(f"{i}^{m+1}", abs(M))
    return P(f"${UN(f'{i}^{m}')} = {r} + C$ бол $k$-г олоорой.", f"Given ${UN(f'{i}^{m}')} = {r} + C$, find $k$.",
             n(k), [(n(M), "arith", (f"Хуваарь нь $k$ ба шинэ зэрэг ${m+1}$ хоёрын үржвэр.", f"The denominator is the product of $k$ and the new power ${m+1}$.")), (n(Q(M, m)), "arith", (f"Шинэ зэрэг ${m}$ биш, ${m+1}$.", f"The new power is not ${m}$ but ${m+1}$.")), (n(-k), "sign"), (n(M - (m + 1)), "arith", ("Хуваарьт $k$ ба шинэ зэргийг нэмэхгүй, үржүүлнэ.", "In the denominator $k$ and the new power are multiplied, not added."))],
             (f"Хуваарь $k \\cdot {m+1} = {M}$, $k = {k}$.", f"The denominator is $k \\cdot {m+1} = {M}$, so $k = {k}$."), ("Баруун талыг дифференциалчлаарай.", "Differentiate the right side."),
             [f"Eq(expand(diff(({k}*x+({b}))**{m+1}/({M}), x) - ({k}*x+({b}))**{m}), 0)"])


@E.kind("direct", 2, [("\\cos 3x", "cos(3*x)", "\\frac{\\pi}{6}", "pi/6", "\\frac{1}{3}", "1/3", ["1", "3", "-\\frac{1}{3}"], "\\frac{1}{3}\\sin 3x", 0), ("\\sin 2x", "sin(2*x)", "\\frac{\\pi}{4}", "pi/4", "\\frac{1}{2}", "1/2", ["1", "2", "-\\frac{1}{2}"], "-\\frac{1}{2}\\cos 2x", 1), ("\\sin \\frac{x}{2}", "sin(x/2)", "\\pi", "pi", "2", "2", ["\\frac{1}{2}", "1", "-2"], "-2\\cos \\frac{x}{2}", 1)])
def _(f, s, b, bs, r, rs, w, FF, sn):
    half = "frac{x}{2}" in f
    k = {"\\cos 3x": "3", "\\sin 2x": "2"}.get(f, "\\frac{1}{2}")
    fb = {w[0]: ("inner", ("Дотоод коэффициентэд хуваахаа мартжээ.", "The division by the inside coefficient was forgotten.")) if not half else ("inner", (f"${k}$ тоонд хуваахын оронд үржүүлжээ.", f"This multiplies by ${k}$ instead of dividing by it.")),
          w[1]: ("inner", ("Дотоод коэффициентэд хуваахаа мартжээ.", "The division by the inside coefficient was forgotten.")) if half else ("inner", (f"${k}$ тоонд хуваахын оронд үржүүлжээ.", f"This multiplies by ${k}$ instead of dividing by it.")),
          w[2]: ("sign", ("Синус ба косинусын эх функцийн тэмдгийг шалгаарай.", "Check the sign in the antiderivatives of sine and cosine."))}
    return P(f"$\\int_{{0}}^{{{b}}} {f}\\,dx$ интегралыг бодоорой. Өнцөг радианаар өгөгдсөн.", f"Work out $\\int_{{0}}^{{{b}}} {f}\\,dx$. The angle is in radians.",
             f"${r}$", [(f"${q}$", *fb[q]) for q in w], (f"$F(x) = {FF}$. $F\\left({b}\\right) - F(0) = {r}$.",) * 2, ("Эх функцээ дифференциалчилж коэффициентийг шалгаарай.", "Differentiate your antiderivative to check the coefficient."),
             [f"Eq(integrate({s}, (x, 0, {bs})), {rs})".replace(", 1/3)", ", Rational(1,3))").replace(", 1/2)", ", Rational(1,2))")])


@E.kind("multi-step", 3, [(2, 1, 0, 4), (3, 1, 0, 5), (1, 3, 1, 6)])
def _(a, b, p, q):
    u, v = int(sp.sqrt(a * p + b)), int(sp.sqrt(a * q + b))
    r = Q(2 * (v ** 3 - u ** 3), 3 * a)
    g = lin(a, b)
    return P(f"${IN(p, q, f'{chr(92)}sqrt{{{g}}}')}$ интегралыг бодоорой.", f"Work out ${IN(p, q, f'{chr(92)}sqrt{{{g}}}')}$.",
             n(r), [(n(r * a) if a != 1 else n(r * Q(3, 2)), "inner", ("Дотоод коэффициентэд хуваахаа мартжээ.", "The division by the inside coefficient was forgotten.")) if a != 1 else (n(r * Q(3, 2)), "no-divide"), (n(Q(2 * v ** 3, 3 * a)), "top-only"), (n(v - u), "integrand"), (n(Q(v ** 3 - u ** 3, a)) if a != 1 else n(Q(3, 2) * r * Q(3, 2)), "arith", ("$\\frac{3}{2}$ тоонд хуваахыг дахин бодоорой.", "Check the division by $\\frac{3}{2}$ again."))],
             (f"$F(x) = {rat(Q(2, 3*a))}({g})^{{\\frac{{3}}{{2}}}}$. $F({q}) - F({p}) = {rat(Q(2, 3*a))} \\cdot ({v**3} - {u**3}) = {rat(r)}$.",) * 2, ("Язгуурыг $\\frac{1}{2}$ зэрэг болгон бичээрэй.", "Write the root as the power $\\frac{1}{2}$."),
             [f"Eq({S(Q(2, 3*a))}*(({a}*{q}+{b})**Rational(3,2) - ({a}*{p}+{b})**Rational(3,2)), {S(r)})", f"Eq(simplify(diff({S(Q(2, 3*a))}*({a}*x+{b})**Rational(3,2), x) - sqrt({a}*x+{b})), 0)"])


@E.kind("recall", 3, [("\\sin^2 x", "sin(x)**2", "\\pi", "pi", "\\frac{\\pi}{2}", "pi/2", ["\\pi", "0", "2"], -1), ("\\cos^2 x", "cos(x)**2", "\\frac{\\pi}{2}", "pi/2", "\\frac{\\pi}{4}", "pi/4", ["\\frac{\\pi}{2}", "\\frac{1}{3}", "1"], 1), ("\\sin^2 x", "sin(x)**2", "\\frac{\\pi}{4}", "pi/4", "\\frac{\\pi}{8} - \\frac{1}{4}", "pi/8-1/4", ["\\frac{\\pi}{8} + \\frac{1}{4}", "\\frac{\\pi}{8} - \\frac{1}{2}", "\\frac{\\pi}{4} - \\frac{1}{2}"], -1)])
def _(f, s, b, bs, r, rs, w, sg_):
    gen = ("Зэргийг бууруулах томьёоны коэффициент ба тэмдгийг дахин шалгаарай.", "Check the coefficients and the sign in the power-reducing formula again.")
    fbs = {"0": ("Квадрат илэрхийлэл сөрөг биш бөгөөд бараг үргэлж эерэг тул интеграл тэг болохгүй.", "The square is never negative and almost always positive, so the integral is not zero."), "2": ("Энэ нь $\\sin x$-ийн интеграл. Квадратыг нь тооцоогүй байна.", "That is the integral of $\\sin x$. The square was ignored."), "1": ("Энэ нь $\\cos x$-ийн интеграл. Квадратыг нь тооцоогүй байна.", "That is the integral of $\\cos x$. The square was ignored."), "\\frac{1}{3}": ("$\\cos^2 x$-ийг $x^2$ мэт интегралчилж болохгүй.", "$\\cos^2 x$ cannot be integrated like $x^2$.")}
    id_ = f"{f} = \\frac{{1 {'-' if sg_ < 0 else '+'} \\cos 2x}}{{2}}"
    FF = f"\\frac{{x}}{{2}} {'-' if sg_ < 0 else '+'} \\frac{{\\sin 2x}}{{4}}"
    return P(f"$\\int_{{0}}^{{{b}}} {f}\\,dx$ интегралыг бодоорой. Яг утгыг бичээрэй.", f"Work out $\\int_{{0}}^{{{b}}} {f}\\,dx$. Give the exact value.",
             f"${r}$", [(f"${q}$", "arith", fbs.get(q, gen)) for q in w], (f"${id_}$ тул $F(x) = {FF}$. Хязгааруудыг орлуулбал ${r}$.", f"${id_}$, so $F(x) = {FF}$. Putting in the limits gives ${r}$."),
             ("Давхар өнцгийн косинусын томьёогоор квадратыг арилгаарай.", "Remove the square with the double-angle formula for cosine."), [f"Eq(simplify(integrate({s}, (x, 0, {bs})) - ({rs.replace('1/4', 'Rational(1,4)')})), 0)"])


@E.kind("reverse", 3, [(1, 1, Q(3, 4), 3), (2, 1, Q(2, 5), 2), (1, 2, Q(3, 10), 3)])
def _(a, b, v, k):
    g = lin(a, b)
    den = f"({g})^2"
    left = f"{F(1, a*b)} - {F(1, f'{a}({lin(a, b, chr(107))})' if a != 1 else lin(a, b, 'k'))}" if a * b != 1 else f"1 - {F(1, lin(a, b, 'k'))}"
    inv = Q(1, a * b) - v
    return P(f"$k > 0$ бөгөөд ${IN(0, 'k', F(1, den))} = {rat(v)}$ бол $k$-г олоорой.", f"Given $k > 0$ and ${IN(0, 'k', F(1, den))} = {rat(v)}$, find $k$.",
             n(k), [(n(a * k + b), "arith", (f"Энэ нь ${lin(a, b, 'k')}$ илэрхийллийн утга.", f"That is the value of ${lin(a, b, 'k')}$.")), (n(k + 1), "arith"), (n(Q(1, k)), "arith", ("Урвуу тоог нь бичжээ.", "That is the reciprocal.")), (n(2 * k), "arith")],
             (f"$F(x) = -{F(1, g if a == 1 else f'{a}({g})')}$. ${left} = {rat(v)}$, эндээс ${lin(a, b, 'k')} = {a*k+b}$, $k = {k}$.", f"$F(x) = -{F(1, g if a == 1 else f'{a}({g})')}$. ${left} = {rat(v)}$, so ${lin(a, b, 'k')} = {a*k+b}$ and $k = {k}$."),
             (f"$\\frac{{1}}{{u^2}} = u^{{-2}}$ гэж бичээд эх функцийг олоорой.", f"Write $\\frac{{1}}{{u^2}} = u^{{-2}}$ and find the antiderivative."),
             [f"Eq({S(Q(1, a*b))} - Rational(1, {a*(a*k+b)}), {S(v)})", f"Eq(simplify(diff(-1/({a}*({a}*x+{b})), x) - 1/({a}*x+{b})**2), 0)"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Талбай, хөдөлгөөн, хуримтлал", "Area, motion and accumulation"),
          ("Талбайд дээд функцээс доод функцийг хасна. Туулсан замд хурдны тэмдгийг тооцно.", "For area, subtract the lower function from the upper. For distance, watch the sign of the velocity."),
          ("Муруйгаар хашигдсан дүрсийн талбай, шилжилт, туулсан зам, хуримтлалыг олох.", "Find areas bounded by curves, displacement, distance and accumulated amounts."),
          ("$S = \\int_a^b (y_1 - y_2)\\,dx$, $y_1 \\ge y_2$.", "$S = \\int_a^b (y_1 - y_2)\\,dx$, $y_1 \\ge y_2$."))


@F_.kind("direct", 1, [([-1, 6, 0], 0, 6), ([-1, 2, 3], -1, 3), ([1, -3, 0], 0, 3)])
def _(c, p, q):
    v = DI(c, p, q)
    r = abs(v)
    vx = Q(p + q, 2)
    h = abs(at(c, vx))
    neg = v < 0
    e = f"{IN(p, q, pol(c))} = {rat(v)}"
    return P(f"$y = {pol(c)}$ парабол ба $x$ тэнхлэгээр хашигдсан дүрсийн талбайг олоорой.", f"Find the area of the region between the parabola $y = {pol(c)}$ and the $x$-axis.",
             n(r), [(n(-r), "sign", ("Талбай сөрөг байж болохгүй.", "An area cannot be negative.")), (n(h * (q - p) / 2), "arith", ("Дүрсийг гурвалжин гэж үзжээ. Парабол үүнээс том талбай хашна.", "The region was taken for a triangle. The parabola encloses more.")), (n(h * (q - p)), "arith", ("Дүрсийг багтаасан тэгш өнцөгтийн талбайг олжээ.", "That is the area of the rectangle around the region.")), (n(r / 2), "half")],
             (f"Парабол тэнхлэгийг $x = {p}$, $x = {q}$ дээр огтолно. ${e}$." + (f" Дүрс тэнхлэгийн доор тул талбай ${rat(r)}$." if neg else ""), f"The parabola meets the axis at $x = {p}$ and $x = {q}$. ${e}$." + (f" The region is below the axis, so the area is ${rat(r)}$." if neg else "")),
             ("Эхлээд параболын $x$ тэнхлэгтэй огтлолцох цэгүүдийг олоорой.", "First find where the parabola meets the $x$-axis."), [f"Eq(({pe(c)}).subs(x, {p}), 0)", f"Eq(({pe(c)}).subs(x, {q}), 0)", f"Eq(Abs({ci(pe(c), p, q)}), {S(r)})"])


@F_.kind("figure", 2, [([1, 0, 0], [1, 2], -1, 2, 0), ([1, 0, -3], [2, 0], -1, 3, 0), ([-1, 3, 1], [1, 1], 0, 2, 1)])
def _(c, l, p, q, up):
    U_, D_ = (c, [0] + l) if up else ([0] + l, c)
    d = [Q(a) - b for a, b in zip(U_, D_)]
    r = DI(d, p, q)
    only = DI(U_, p, q)
    low = DI(D_, p, q)
    J = IN(p, q, pol(d))
    yr = (-4, 7)
    return P(f"Зурагт $y = {pol(c)}$ парабол ба $y = {pol(l)}$ шулуун байна. Будсан дүрсийн талбайг олоорой.", f"The figure shows the parabola $y = {pol(c)}$ and the line $y = {pol(l)}$. Find the area of the shaded region.",
             n(r), [(n(only), "arith", ("Зөвхөн дээд функцийг интегралчилжээ. Доод функцийг хасна.", "Only the upper function was integrated. Subtract the lower one.")), (n(only + low), "plus", ("Хоёр интегралыг нэмжээ. Дээдээс доодыг хасна.", "The two integrals were added. Subtract the lower from the upper.")), (n(-r), "sign", ("Талбай сөрөг байж болохгүй. Дээд функцээс доодыг хасна.", "An area cannot be negative. Subtract the lower function from the upper.")), (n(2 * r), "arith"), (n(r / 2), "arith")],
             (f"Огтлолцол: $x = {p}$, $x = {q}$. $S = {J} = {rat(r)}$.", f"They meet at $x = {p}$ and $x = {q}$. $S = {J} = {rat(r)}$."), ("Огтлолцох цэгүүдийн $x$ нь интегралын хязгаар болно.", "The $x$ of the points of intersection are the limits."),
             [f"Eq({ci(pe(d), p, q)}, {S(r)})", f"Eq(({pe(d)}).subs(x, {p}), 0)", f"Eq(({pe(d)}).subs(x, {q}), 0)"],
             fig=plane(x=(-5, 5), y=yr, lines=[tuple(l)], paths=curve(fc(c), (-5, 5), yr), regions=[rg(fc(U_), fc(D_), p, q)], points=[(p, float(at(c, p))), (q, float(at(c, q)))]))


@F_.kind("figure", 2, [2, 1, 3])
def _(a):
    c = [1, 0, -a * a, 0] if a != 3 else [Q(1, 3), 0, -3, 0]
    h = abs(DI(c, 0, a))
    r = 2 * h
    X_, Y_ = {1: ((-2, 2), (-2, 2)), 2: ((-4, 4), (-4, 4)), 3: ((-5, 5), (-5, 5))}[a]
    return P(f"$y = {pol(c)}$ муруй ба $x$ тэнхлэгээр хашигдсан хоёр хэсгийн нийт талбайг олоорой.", f"Find the total area of the two regions between the curve $y = {pol(c)}$ and the $x$-axis.",
             n(r), [(n(0), "area-below", ("Энэ нь интеграл. Хоёр хэсгийн тэмдэг эсрэг тул нийлбэр нь тэг болжээ.", "That is the integral. The two parts have opposite signs and cancel.")), (n(h), "half"), (n(2 * r), "arith", ("Нэг хэсгийн талбайг хоёр дахин бус, дөрөв дахин авчээ.", "The area of one part was taken four times instead of twice.")), (n(-r), "sign", ("Талбай сөрөг байж болохгүй.", "An area cannot be negative."))],
             (f"Огтлолцох цэгүүд: $x = {-a}$, $x = 0$, $x = {a}$. ${IN(-a, 0, pol(c))} = {rat(h)}$, ${IN(0, a, pol(c))} = {rat(-h)}$. Талбай ${rat(h)} + {rat(h)} = {rat(r)}$.", f"It meets the axis at $x = {-a}$, $x = 0$, $x = {a}$. ${IN(-a, 0, pol(c))} = {rat(h)}$ and ${IN(0, a, pol(c))} = {rat(-h)}$. The area is ${rat(h)} + {rat(h)} = {rat(r)}$."),
             ("Хоёр хэсгийн интегралыг тусад нь бодоорой.", "Work out the integral of each part separately."), [f"Eq({ci(pe(c), -a, 0)} - {ci(pe(c), 0, a)}, {S(r)})"],
             fig=plane(x=X_, y=Y_, paths=curve(fc(c), X_, Y_), regions=[rg(fc(c), zero, -a, 0), rg(fc(c), zero, 0, a)]))


@F_.kind("reverse", 3, [(36, 9), (Q(32, 3), 4), (Q(4, 3), 1)])
def _(v, c):
    k = int(sp.sqrt(c))
    return P(f"$y = x^2$ парабол ба $y = c$ шулуунаар хашигдсан дүрсийн талбай ${rat(v)}$. $c$-г олоорой.", f"The region between the parabola $y = x^2$ and the line $y = c$ has area ${rat(v)}$. Find $c$.",
             n(c), [(n(k) if k != 1 else n(2), "arith", ("Энэ нь огтлолцох цэгийн $x$. $c = x^2$.", "That is the $x$ of the point of intersection. $c = x^2$.") if k != 1 else ("Энэ нь дүрсийн өргөн.", "That is the width of the region.")), (n(k ** 3) if k != 1 else n(Q(1, 4)), "arith", ("Кубээс $\\sqrt{c}$-г олоод дараа нь квадрат зэрэгт дэвшүүлнэ.", "Find $\\sqrt{c}$ from its cube and then square it.") if k != 1 else ("$\\frac{4}{3}$ тоонд хуваахыг дахин бодоорой.", "Check the division by $\\frac{4}{3}$ again.")), (n(2 * c) if k != 1 else n(4), "arith"), (n(v), "arith", ("Энэ нь талбай өөрөө.", "That is the area itself."))],
             (f"$\\int_{{-\\sqrt{{c}}}}^{{\\sqrt{{c}}}} (c - x^2)\\,dx = \\frac{{4}}{{3}}c\\sqrt{{c}} = {rat(v)}$, $c\\sqrt{{c}} = {k**3}$, $c = {c}$.", f"$\\int_{{-\\sqrt{{c}}}}^{{\\sqrt{{c}}}} (c - x^2)\\,dx = \\frac{{4}}{{3}}c\\sqrt{{c}} = {rat(v)}$, so $c\\sqrt{{c}} = {k**3}$ and $c = {c}$."),
             ("Шулуун параболыг $x = \\pm\\sqrt{c}$ дээр огтолно.", "The line meets the parabola at $x = \\pm\\sqrt{c}$."), [f"Eq({ci(f'{c}-x**2', -k, k)}, {S(v)})"])


@F_.kind("figure", 3, [("x^2", lambda t: t * t, "x**2", 6, 2, 4, (7, 7)), ("\\sqrt{x}", lambda t: max(t, 0) ** .5, "sqrt(x)", 6, 4, 2, (7, 6)), ("x^2", lambda t: t * t, "x**2", 12, 3, 9, (14, 14))])
def _(f, g, s, k, a, h, xy):
    u = Q(a ** 3, 3) if "sqrt" not in f else Q(2, 3) * 8
    t = Q(h * h, 2)
    r = u + t
    big_ = xy[0] > 10
    return P(f"$y = {f}$ муруй, $y = {k} - x$ шулуун ба $x$ тэнхлэгээр хашигдсан дүрсийг зурагт будав. Талбайг нь олоорой.", f"The figure shows, shaded, the region bounded by the curve $y = {f}$, the line $y = {k} - x$ and the $x$-axis. Find its area.",
             n(r), [(n(u), "half", ("Шулууны доорх гурвалжныг нэмээгүй байна.", "The triangle under the line was not added.")), (n(t), "half", ("Муруйн доорх хэсгийг нэмээгүй байна.", "The part under the curve was not added.")), (n(Q(k * k, 2) - u), "arith", ("Шулуун ба тэнхлэгүүдийн том гурвалжнаас муруйн доорх талбайг хасжээ. Энэ нь өөр дүрс.", "The area under the curve was taken from the big triangle of the line and the axes. That is not the region asked for.")), (n(abs(t - u)), "arith", ("Хоёр хэсгийг хасжээ. Нэмэх ёстой.", "The two parts were subtracted. They should be added."))],
             (f"Огтлолцол ${pt(a, h)}$. ${IN(0, a, f)} = {rat(u)}$, гурвалжны талбай $\\frac{{1}}{{2}} \\cdot {h} \\cdot {h} = {rat(t)}$. Нийт ${rat(r)}$.", f"They meet at ${pt(a, h)}$. ${IN(0, a, f)} = {rat(u)}$ and the triangle has area $\\frac{{1}}{{2}} \\cdot {h} \\cdot {h} = {rat(t)}$. Together ${rat(r)}$."),
             ("Дээд хил хаана муруйгаас шулуун болж солигдох вэ?", "Where does the upper boundary change from the curve to the line?"),
             [f"Eq({ci(s, 0, a)} + {ci(f'{k}-x', a, k)}, {S(r)})", f"Eq(({s}).subs(x, {a}), {k}-{a})"],
             fig=plane(x=(0, xy[0]), y=(0, xy[1]), data=True, xStep=2 if big_ else 1, yStep=2 if big_ else 1, paths=curve(g, (0, xy[0]), (0, xy[1])) + [[(max(0, k - xy[1]), min(k, xy[1])), (k, 0)]], regions=[rg(g, zero, 0, a) + [], [(a, 0), (a, h), (k, 0)]]))


@F_.kind("compare", 2, [([-2, 6], 5, 3), ([3, 0, -12], 3, 2), ([1, -4, 0], 6, 4)])
def _(c, T, z):
    u, v = DI(c, 0, z), DI(c, z, T)
    r, d = abs(u) + abs(v), u + v
    U = lambda t: unit(rat(t), "м", "m")
    J = lambda t: f"${rat(t)}$"
    return P(f"Цэг шулуунаар $v(t) = {pol(c, 't')}$ м/с хурдтай хөдөлнө. Эхний ${T}$ секундэд нийт хэдэн метр зам туулсан бэ?", f"A point moves along a line with velocity $v(t) = {pol(c, 't')}$ m/s. How many metres does it travel in all in the first ${T}$ seconds?",
             U(r), [(U(d), "area-below", ("Энэ нь шилжилт. Буцаж явсан замыг хасаж биш, нэмж тооцно.", "That is the displacement. The way back is added, not subtracted.")), (U(abs(u)), "half", (f"Зөвхөн $t = {z}$ хүртэлх замыг олжээ.".replace(f"$t = {z}$ хүртэлх", f"$0 \\le t \\le {z}$ үеийн"), f"Only the distance for $0 \\le t \\le {z}$ was found.")), (U(abs(v)), "half", (f"Зөвхөн ${z} \\le t \\le {T}$ үеийн замыг олжээ.", f"Only the distance for ${z} \\le t \\le {T}$ was found.")), (U(2 * r), "arith")],
             (f"$t = {z}$ үед чиглэл солигдоно. $0 \\le t \\le {z}$ үед шилжилт {J(u)}, ${z} \\le t \\le {T}$ үед {J(v)}. Зам ${rat(abs(u))} + {rat(abs(v))} = {rat(r)}$ м.", f"The direction changes at $t = {z}$. The displacement is {J(u)} for $0 \\le t \\le {z}$ and {J(v)} for ${z} \\le t \\le {T}$. The distance is ${rat(abs(u))} + {rat(abs(v))} = {rat(r)}$ m."),
             ("Хурд хэзээ тэг болж, тэмдгээ солих вэ?", "When is the velocity zero, changing its sign?"), [f"Eq(Abs({ci(pe(c), 0, z)}) + Abs({ci(pe(c), z, T)}), {S(r)})", f"Eq(({pe(c)}).subs(x, {z}), 0)"])


VG = [([(0, 4), (8, 4)], [(0, 0), (4, 6), (8, 6)]), ([(0, 2), (8, 6)], [(0, 5), (8, 5)]), ([(0, 6), (4, 6), (8, 2)], [(0, 4), (2, 6), (8, 6)])]


@F_.kind("figure", 2, [0, 1, 2])
def _(i):
    a, b = VG[i]
    u, v = poly_int(a), poly_int(b)
    r = v - u
    U = lambda t: unit(rat(t), "м", "m")
    pa = [(2, 4), (7, 5.5), (6, 4)][i]
    pb = [(2, 3), (2, 5), (1, 5)][i]
    e = b[-1][1] - a[-1][1]
    assert r > 0
    return P("$t = 0$ үед $A$, $B$ дугуйчин нэг цэг дээр байв. Тэд нэг зүгт явна. Зурагт тэдний хурдны графикийг өгчээ. $t$ нь хугацаа (секунд), $v$ нь хурд (м/с). $t = 8$ үед $B$ хэдэн метрээр түрүүлж байх вэ?", "At $t = 0$ cyclists $A$ and $B$ are at the same point. They ride in the same direction. The figure shows the graphs of their velocities. Here $t$ is the time in seconds and $v$ the velocity in m/s. By how many metres is $B$ ahead at $t = 8$?",
             U(r), [(U(e) if e > 0 and e != r else U(8 * r), "arith", ("Эцсийн хурдуудыг хасжээ. Зам нь графикийн доорх талбай.", "The final velocities were subtracted. The distance is the area under the graph.") if e > 0 and e != r else ("Талбайг бодохдоо $8$-аар илүү үржүүлжээ.".replace("$8$-аар", "$8$ тоогоор"), "The area was multiplied by $8$ once too often.")), (U(v), "arith", ("Энэ нь $B$-ийн туулсан зам. $A$-гийнхыг хасаарай.", "That is the distance of $B$. Subtract the distance of $A$.")), (U(u), "arith", ("Энэ нь $A$-гийн туулсан зам.", "That is the distance of $A$.")), (U(u + v), "plus", ("Хоёр замыг нэмжээ. Нэг зүгт яваа тул хасна.", "The two distances were added. They go the same way, so subtract."))],
             (f"$A$-гийн зам ${rat(u)}$ м, $B$-гийн зам ${rat(v)}$ м. Ялгавар ${rat(r)}$ м.".replace("$B$-гийн", "$B$-ийн"), f"$A$ travels ${rat(u)}$ m and $B$ travels ${rat(v)}$ m. The difference is ${rat(r)}$ m."),
             ("Хурдны графикийн доорх талбай юуг илэрхийлэх вэ?", "What does the area under a velocity graph mean?"), [f"Eq({chk_line(b)} - ({chk_line(a)}), {S(r)})"],
             fig=plane(x=(0, 9), y=(0, 8), xLabel="t", yLabel="v", paths=[a, b], points=[(*pa, "A"), (*pb, "B")]))


@F_.kind("modelling", 2, [(50, 30, 2, 10), (100, 40, 4, 8), (80, 25, 2, 10)])
def _(V, p, q, T):
    a = p * T - Q(q * T * T, 2)
    r = V + a
    U = lambda t: unit(rat(t), "л", "L")
    assert p - q * T > 0
    f = f"{p} - {q}t"
    return P(f"Саванд ${V}$ л ус байв. Цорго нээснээс хойш $t$ минутын дараа ус минутад $r(t) = {f}$ литр хурдтай орно. ${T}$ минутын дараа саванд хэдэн литр устай байх вэ?", f"A tank held ${V}$ L of water. $t$ minutes after a tap is opened, water comes in at a rate of $r(t) = {f}$ litres per minute. How many litres are in the tank after ${T}$ minutes?",
             U(r), [(U(a), "no-c", ("Анх байсан усыг нэмээгүй байна.", "The water that was there at the start was not added.")), (U(V + (p - q * T) * T), "integrand", (f"Сүүлийн хурдыг ${T}$ минутаар үржүүлжээ. Хурд өөрчлөгдсөөр байсан.", f"The final rate was multiplied by ${T}$ minutes. But the rate kept changing.")), (U(V + p * T - q * T * T), "arith", ("$t$-ийн эх функцэд $2$-т хуваахаа мартжээ.", "The division by $2$ in the antiderivative of $t$ was forgotten.")), (U(V + p * T), "arith", ("Хурд буурч байгааг тооцоогүй байна.", "The fall in the rate was not used."))],
             (f"${IN(0, T, f, 't')} = {p*T} - {rat(Q(q*T*T, 2))} = {rat(a)}$. ${V} + {rat(a)} = {rat(r)}$ л.", f"${IN(0, T, f, 't')} = {p*T} - {rat(Q(q*T*T, 2))} = {rat(a)}$. ${V} + {rat(a)} = {rat(r)}$ L."),
             ("Хурдны интеграл нь орсон усны хэмжээг өгнө.", "The integral of the rate gives the amount that came in."), [f"Eq({V} + {ci(f'{p}-{q}*x', 0, T)}, {S(r)})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олох", "Find the mistake"),
         ("Бодолтын алдааг олж, асуусан зөв хариуг бичнэ.", "Find what went wrong and give the correct answer asked for."),
         ("Интегралын түгээмэл алдааг таньж засах.", "Recognise and correct common mistakes with integrals."),
         ("Эх функцийг дифференциалчилж, хариуны тэмдгийг зургаар шалгана.", "Differentiate the antiderivative and check the sign with a picture."))


@G.kind("find-the-mistake", 2, [([1, 0, -4], 3, 2, ("Номин", "Nomin")), ([-2, 2], 3, 1, ("Тэмүүлэн", "Temuulen")), ([3, 0, -12], 3, 2, ("Ананд", "Anand"))])
def _(c, b, z, nm):
    v, u, w = DI(c, 0, b), DI(c, 0, z), DI(c, z, b)
    r = abs(u) + abs(w)
    assert v != r
    return P(f"$y = {pol(c)}$ график, $x$ тэнхлэг, $x = 0$ ба $x = {b}$ шулуунуудаар хашигдсан дүрсийн талбайг {nm[0]} ${IN(0, b, pol(c))} = {rat(v)}$ гэж бодсон нь буруу. Зөв талбайг олоорой.", f"{nm[1]} worked out the area between the graph of $y = {pol(c)}$, the $x$-axis and the lines $x = 0$ and $x = {b}$ as ${IN(0, b, pol(c))} = {rat(v)}$. This is wrong. Find the correct area.",
             n(r), [(n(abs(v)) if v != 0 else n(2 * r), "area-below", ("Зөвхөн тэмдгийг нь сольжээ. Тэнхлэгийн дээрх ба доорх хэсгийг тусад нь бодно.", "Only the sign was changed. The parts above and below the axis must be worked out separately.") if v != 0 else ("Хэсгүүдийн талбайг хоёр дахин авчээ.", "The parts were counted twice.")), (n(abs(u)), "half"), (n(abs(w)), "half")],
             (f"График тэнхлэгийг $x = {z}$ дээр огтолно. ${IN(0, z, pol(c))} = {rat(u)}$, ${IN(z, b, pol(c))} = {rat(w)}$. Талбай ${rat(abs(u))} + {rat(abs(w))} = {rat(r)}$.", f"The graph crosses the axis at $x = {z}$. ${IN(0, z, pol(c))} = {rat(u)}$ and ${IN(z, b, pol(c))} = {rat(w)}$. The area is ${rat(abs(u))} + {rat(abs(w))} = {rat(r)}$."),
             ("Энэ завсарт график тэнхлэгийг огтлох уу?", "Does the graph cross the axis on this interval?"), [f"Eq(Abs({ci(pe(c), 0, z)}) + Abs({ci(pe(c), z, b)}), {S(r)})", f"Eq({ci(pe(c), 0, b)}, {S(v)})", f"Eq(({pe(c)}).subs(x, {z}), 0)"])


@G.kind("find-the-mistake", 2, [(3, 1, 2, 0, 1, ("Анужин", "Anujin")), (2, -1, 3, 1, 2, ("Сүхээ", "Sukhee")), (4, -3, 2, 0, 1, ("Болор", "Bolor"))])
def _(a, b, m, p, q, nm):
    i = f"({lin(a, b)})"
    u, v = Q((a * q + b) ** (m + 1)), Q((a * p + b) ** (m + 1))
    bad = (u - v) / (m + 1)
    r = bad / a
    return P(f"{nm[0]} ${IN(p, q, f'{i}^{m}')}$ интегралыг бодохдоо эх функцийг $F(x) = {F(f'{i}^{m+1}', m+1)}$ гэж авч ${rat(bad)}$ гэсэн хариу гаргажээ. Зөв хариуг олоорой.", f"To work out ${IN(p, q, f'{i}^{m}')}$ {nm[1]} used the antiderivative $F(x) = {F(f'{i}^{m+1}', m+1)}$ and got ${rat(bad)}$. Find the correct answer.",
             n(r), [(n(bad * a), "inner", (f"${a}$ тоогоор үржүүлжээ. Хуваах ёстой.", f"This multiplies by ${a}$. It should be a division.")), (n(u / (a * (m + 1))), "top-only") if v != 0 else (n(-r), "sign"), (n(Q((a * q + b) ** m - (a * p + b) ** m)), "integrand"), (n((u + v) / (a * (m + 1))), "plus"), (n(-r), "sign")],
             (f"$F'(x) = {a}{i}^{m}$ болж, ${a}$ дахин их гарна. Эх функц нь ${F(f'{i}^{m+1}', a*(m+1))}$, хариу ${rat(bad)}$-ийг ${a}$-д хуваасан ${rat(r)}$.".replace(f"хариу ${rat(bad)}$-ийг ${a}$-д хуваасан ${rat(r)}$", f"хариу $\\frac{{1}}{{{a}}} \\cdot {par(bad)} = {rat(r)}$"), f"$F'(x) = {a}{i}^{m}$, which is ${a}$ times too large. The antiderivative is ${F(f'{i}^{m+1}', a*(m+1))}$ and the answer is $\\frac{{1}}{{{a}}} \\cdot {par(bad)} = {rat(r)}$."),
             ("$F(x)$-ийг гинжин дүрмээр дифференциалчилж үзээрэй.", "Differentiate $F(x)$ with the chain rule."), [f"Eq({ci(f'({a}*x+({b}))**{m}', p, q)}, {S(r)})"])


@G.kind("find-the-mistake", 2, [("x", "(x^2 + 1)", "\\frac{x^2}{2}", "\\left(\\frac{x^3}{3} + x\\right)", [1, 0, 1, 0]), ("2x", "(x - 3)", "x^2", "\\left(\\frac{x^2}{2} - 3x\\right)", [2, -6, 0]), ("x^2", "(4x + 3)", "\\frac{x^3}{3}", "(2x^2 + 3x)", [4, 3, 0, 0])])
def _(p, q, P_, Q_, c):
    w = lambda e: f"${pol(e)} + C$"
    F0 = ic(c)
    return P(f"Номин ${UN(f'{p}{q}')} = {P_} \\cdot {Q_} + C$ гэж бичсэн нь буруу. Зөв хариуг олон гишүүнтээр бичээрэй.", f"Nomin wrote ${UN(f'{p}{q}')} = {P_} \\cdot {Q_} + C$. This is wrong. Write the correct answer as a polynomial.",
             w(F0), [(w(c + [0]), "no-divide"), (w(dc(c)), "derivative"), (w([F0[0]] + [0] * (len(F0) - 1)), "half", ("Зөвхөн эхний гишүүнийг интегралчилжээ.", "Only the first term was integrated.")), (w([F0[0]] + [-t for t in F0[1:]]), "sign")],
             (f"Үржвэрийн интеграл интегралуудын үржвэртэй тэнцдэггүй. Эхлээд хаалтыг задална: ${p}{q} = {pol(c)}$. Интеграл нь ${pol(F0)} + C$.", f"The integral of a product is not the product of the integrals. Expand first: ${p}{q} = {pol(c)}$. The integral is ${pol(F0)} + C$."),
             ("Эхлээд хаалтыг задлаарай.", "Expand the brackets first."), [f"Eq(expand(diff({pe(F0)}, x) - ({pe(c)})), 0)"])


@G.kind("find-the-mistake", 2, [([3, 0, 0], -2, 1), ([4, 0, 0, 2], -1, 2), ([2, -3], -3, -1)])
def _(c, a, b):
    u, v = at(ic(c), b), at(ic(c), a)
    bad, r = u + v, u - v
    return P(f"Тэмүүлэн ${IN(a, b, pol(c))}$ интегралыг бодохдоо эх функц $F(x) = {pol(ic(c))}$-ийг зөв олсон ч ${rat(bad)}$ гэсэн буруу хариу гаргажээ. Зөв хариуг олоорой.".replace(f"$F(x) = {pol(ic(c))}$-ийг зөв олсон ч", f"$F(x) = {pol(ic(c))}$ гэж зөв олсон ч"), f"To work out ${IN(a, b, pol(c))}$ Temuulen found the antiderivative $F(x) = {pol(ic(c))}$ correctly but got the wrong answer ${rat(bad)}$. Find the correct answer.",
             n(r), [(n(-r), "reversed"), (n(u), "top-only"), (n(at(c, b) - at(c, a)), "integrand"), (n(-bad), "sign")],
             (f"$F({b}) = {rat(u)}$, $F({a}) = {rat(v)}$. $F({b}) - F({a}) = {rat(u)} - {par(v)} = {rat(r)}$. Буруу хариунд $F({a})$-г нэмсэн байна.".replace(f"$F({a})$-г нэмсэн", f"$F({a})$ утгыг нэмсэн"), f"$F({b}) = {rat(u)}$, $F({a}) = {rat(v)}$. $F({b}) - F({a}) = {rat(u)} - {par(v)} = {rat(r)}$. In the wrong answer $F({a})$ was added."),
             ("$F(b)$ ба $F(a)$-г тусад нь бодоод хасаарай.".replace("$F(b)$ ба $F(a)$-г", "$F(b)$ ба $F(a)$ хоёрыг"), "Work out $F(b)$ and $F(a)$ separately and subtract."), [f"Eq({ci(pe(c), a, b)}, {S(r)})"])


@G.kind("find-the-mistake", 3, [("\\frac{1}{x^2}", "-\\frac{1}{x}", 0, -1, 1, "-2", "1/x**2", "-1/x"), ("\\frac{1}{(x - 2)^2}", "-\\frac{1}{x - 2}", 2, 1, 4, "-\\frac{3}{2}", "1/(x-2)**2", "-1/(x-2)"), ("\\frac{8}{(x + 1)^2}", "-\\frac{8}{x + 1}", -1, -3, 1, "-8", "8/(x+1)**2", "-8/(x+1)")])
def _(f, FF, z, a, b, bad, s, Fs):
    return P(f"Анужин $F(x) = {FF}$ эх функцээр ${IN(a, b, f)} = {bad}$ гэж гаргажээ. Гэвч интегралын доорх функц эерэг тул хариу сөрөг байх боломжгүй. ${a} \\le x \\le {b}$ завсрын ямар $x$-ээс болж энэ аргыг хэрэглэж болохгүй вэ?", f"With the antiderivative $F(x) = {FF}$ Anujin got ${IN(a, b, f)} = {bad}$. But the integrand is positive, so the answer cannot be negative. Because of what $x$ in ${a} \\le x \\le {b}$ can this method not be used?",
             f"$x = {z}$", [(f"$x = {a}$", "arith", ("Энэ $x$-д функц тодорхойлогдсон.", "The function exists at this $x$.")), (f"$x = {b}$", "arith", ("Энэ $x$-д функц тодорхойлогдсон.", "The function exists at this $x$.")), ("$x = %s$" % {0: "\\frac{1}{2}", 2: "3", -1: "0"}[z], "arith", ("Хуваарь хэзээ тэг болохыг бодоорой.", "Work out when the denominator is zero."))],
             (f"$x = {z}$ үед хуваарь тэг болж, функц тодорхойлогдохгүй. Функц завсар дээр тасралтгүй биш тул $F(b) - F(a)$ томьёо хүчингүй.", f"At $x = {z}$ the denominator is zero and the function does not exist. It is not continuous on the interval, so the formula $F(b) - F(a)$ does not apply."),
             ("Интегралын доорх функц завсрын бүх цэгт тодорхойлогдсон уу?", "Does the integrand exist at every point of the interval?"),
             [f"Eq(1/limit({s}, x, {z}), 0)", f"Eq(({Fs}).subs(x, {b}) - ({Fs}).subs(x, {a}), {'Rational(-3,2)' if 'frac' in bad else bad})", f"{a} < {z}", f"{z} < {b}"])


SAY = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}
IV = "\\int_{a}^{b} f(x)\\,dx"
ASN = [(f"$a < b$ бөгөөд ${IV} > 0$ бол завсрын бүх цэгт $f(x) > 0$.", f"If $a < b$ and ${IV} > 0$, then $f(x) > 0$ at every point of the interval.", "s",
        ("$\\int_{1}^{2} x\\,dx > 0$ ба $\\int_{-1}^{2} x\\,dx > 0$. Эхний завсарт $x > 0$, харин хоёр дахь завсарт $x$ сөрөг утга ч авна.", "$\\int_{1}^{2} x\\,dx > 0$ and $\\int_{-1}^{2} x\\,dx > 0$. On the first interval $x > 0$, but on the second $x$ can also be negative."), ["integrate(x, (x, -1, 2)) > 0", "integrate(x, (x, 1, 2)) > 0"],
        ("зөвхөн $a > 0$ бол", "only if $a > 0$"), ("Хязгаарын тэмдэг биш, функцийн тэмдэг чухал.", "What matters is the sign of the function, not of the limits.")),
       (f"$f$ функцийн дурын хоёр эх функц $F$ ба $G$-ийн хувьд $F(b) - F(a) = G(b) - G(a)$.", "For any two antiderivatives $F$ and $G$ of $f$, $F(b) - F(a) = G(b) - G(a)$.", "a",
        ("$G(x) = F(x) + C$ тул $C$ хасагдана: $G(b) - G(a) = F(b) + C - F(a) - C$.", "$G(x) = F(x) + C$, so $C$ cancels: $G(b) - G(a) = F(b) + C - F(a) - C$."), ["Eq((x**2+5).subs(x, 3) - (x**2+5).subs(x, 1), 9 - 1)"],
        ("зөвхөн $C = 0$ бол", "only if $C = 0$"), ("Хасахад $C$ ямар ч утгатай байсан арилна.", "Whatever $C$ is, it cancels in the subtraction.")),
       (f"$a < b$ бөгөөд завсрын бүх цэгт $f(x) < 0$ бол ${IV} > 0$.", f"If $a < b$ and $f(x) < 0$ at every point of the interval, then ${IV} > 0$.", "n",
        ("График бүхэлдээ тэнхлэгийн доор тул интеграл сөрөг.", "The whole graph is below the axis, so the integral is negative."), ["integrate(-x**2-1, (x, -1, 2)) < 0"],
        ("зөвхөн $b > 0$ бол", "only if $b > 0$"), ("Хязгаарын тэмдэг биш, функцийн тэмдэг чухал.", "What matters is the sign of the function, not of the limits."))]


@G.kind("explain", 3, [0, 1, 2])
def _(i):
    mn, en, r, why, chk, w, wfb = ASN[i]
    fb = {"a": ("Дүгнэлт биелэхгүй байх жишээ хайгаарай.", "Look for an example where it fails."), "s": ("Нэг хоёр жишээ хангалтгүй. Ерөнхий шалтгааныг нь хайгаарай.", "One or two examples are not enough. Look for the general reason."), "n": ("Дүгнэлт биелэх нэг жишээ хайгаарай.", "Look for one example where it holds.")}
    return P(f"$f$ бол тасралтгүй функц. Дүгнэлт: «{mn}» Энэ ямар үед үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгээр хариулаарай.",
             f"$f$ is a continuous function. Claim: “{en}” When is this true? Answer with one of the words “always”, “sometimes”, “never”.",
             SAY[r], [(SAY[k], "example", fb[k]) for k in "asn" if k != r] + [(w, "example", wfb)], why,
             ("$F$ ба $G$ хоорондоо юугаар ялгаатай вэ?", "How do $F$ and $G$ differ?") if r == "a" else ("Энгийн функцийн график зураад шалгаарай.", "Sketch the graph of a simple function and check."), chk)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Multi-step problems"),
         ("Хэд хэдэн санааг дараалан хэрэглэнэ.", "Use several ideas one after another."),
         ("Интегралыг уламжлал, шүргэгч, хөдөлгөөн, бодит бодлоготой хослуулах.", "Combine integrals with derivatives, tangents, motion and real situations."),
         ("Юуг юугаар интегралчлахаа эхлээд бичнэ.", "Write first what is integrated and over what."))


@H.kind("multi-step", 3, [(12, -6, 4, 2, 3), (-4, 6, 5, 1, 2), (2, 12, -3, 0, 2)])
def _(p, q, v0, s0, T):
    a = [q, p]
    v = ic(a, v0)
    s = ic(v, s0)
    r = at(s, T)
    U = lambda t: unit(rat(t), "м", "m")
    return P(f"Шулуунаар хөдлөх цэгийн хурдатгал $a(t) = {pol([q, p], 't') if q > 0 else f'{p} - {-q}t'}$ м/с². $t = 0$ үед хурд нь ${v0}$ м/с, координат нь ${s0}$ м байв. $t = {T}$ секундэд координат нь хэд вэ?", f"A point moves along a line with acceleration $a(t) = {pol([q, p], 't') if q > 0 else f'{p} - {-q}t'}$ m/s². At $t = 0$ its velocity is ${v0}$ m/s and its coordinate is ${s0}$ m. What is its coordinate at $t = {T}$ seconds?",
             U(r), [(U(r - s0) if s0 else U(at(v, T)), "no-c", ("Анхны координатыг нэмээгүй байна.", "The starting coordinate was not added.") if s0 else ("Энэ нь хурд. Дахин нэг удаа интегралчилна.", "That is the velocity. Integrate once more.")), (U(r - v0 * T), "no-c", ("Анхны хурдыг орхижээ.", "The starting velocity was left out.")), (U(at(v, T)) if s0 else U(-r), "arith" if s0 else "sign", ("Энэ нь хурд. Дахин нэг удаа интегралчилна.", "That is the velocity. Integrate once more.") if s0 else ("Тэмдгээ дахин шалгаарай.", "Check the signs again.")), (U(r + v0 * T), "arith", ("Анхны хурдны гишүүнийг хоёр удаа тооцжээ.", "The term with the starting velocity was counted twice."))],
             (f"$v(t) = {pol(v, 't')}$, $s(t) = {pol(s, 't')}$, $s({T}) = {rat(r)}$.",) * 2, ("Хурдатгалаас хурдыг, хурднаас координатыг олоорой.", "Go from acceleration to velocity, then from velocity to coordinate."),
             [f"Eq(expand(diff({pe(s)}, x, 2) - ({pe(a)})), 0)", f"Eq(diff({pe(s)}, x).subs(x, 0), {v0})", f"Eq(({pe(s)}).subs(x, 0), {s0})", f"Eq(({pe(s)}).subs(x, {T}), {S(r)})"])


@H.kind("modelling", 3, [(12, 3, 8), (10, 2, 10), (15, 5, 6)])
def _(c, k, T):
    r = c * T
    U = lambda t: unit(rat(Q(t)), "м", "m")
    assert k * T == 2 * c
    return P(f"Зогсож байсан мотоцикл хөдлөх агшинд түүний хажуугаар ачааны машин өнгөрөв. Ачааны машин тогтмол ${c}$ м/с хурдтай, мотоциклийн хурд $v(t) = {k}t$ м/с. Мотоцикл хөдөлсөн газраасаа хэдэн метрийн зайд ачааны машиныг гүйцэх вэ?", f"A motorcycle starts from rest just as a truck passes it. The truck goes at a constant ${c}$ m/s and the velocity of the motorcycle is $v(t) = {k}t$ m/s. How many metres from its starting place does the motorcycle catch up with the truck?",
             U(r), [(U(T), "arith", ("Энэ нь хугацаа. Зайг асуусан.", "That is the time. The distance was asked for.")), (U(Q(c * c, k)), "arith", ("Хурд нь тэнцэх агшныг авчээ. Гүйцэх үед зам нь тэнцүү байна.", "This uses the moment of equal speeds. When it catches up, the distances are equal.")), (U(2 * r), "arith", ("Мотоциклийн замд $2$-т хуваахаа мартжээ.", "The division by $2$ in the distance of the motorcycle was forgotten."))],
             (f"${IN(0, 'T', f'{k}t', 't')} = {F(k, 2)}T^2 = {c}T$, $T = {T}$. Зай ${c} \\cdot {T} = {r}$ м.".replace(f"{F(k, 2)}T^2", f"{'' if k == 2 else rat(Q(k, 2))}T^2"), f"${IN(0, 'T', f'{k}t', 't')} = {'' if k == 2 else rat(Q(k, 2))}T^2 = {c}T$, so $T = {T}$. The distance is ${c} \\cdot {T} = {r}$ m."),
             ("Гүйцэх үед хоёр замын урт тэнцэнэ.", "When it catches up, the two distances are equal."), [f"Eq({ci(f'{k}*x', 0, T)}, {c}*{T})", f"Eq({c}*{T}, {r})"])


@H.kind("reverse", 3, [(5, 40, 20), (4, 50, 20), (6, 75, 30)])
def _(a, d, v):
    U = lambda t: unit(rat(Q(t)), "м/с", "m/s")
    return P(f"Тоормослосон машины хурдатгал тогтмол $-{a}$ м/с² байв. Тоормослосноос хойш ${d}$ м яваад зогсжээ. Тоормослох агшинд хурд нь хэдэн м/с байсан бэ?", f"A braking car had a constant acceleration of $-{a}$ m/s². It stopped after ${d}$ m. How many m/s was its speed at the moment it began to brake?",
             U(v), [(U(v * v), "arith", ("Энэ нь хурдны квадрат. Язгуур авна.", "That is the square of the speed. Take the root.")), (U(Q(v, a)), "arith", ("Энэ нь зогсох хүртэлх хугацаа.", "That is the time it took to stop.")), (U(a * d), "arith", ("Хурдатгал ба замыг шууд үржүүлжээ.", "The acceleration and the distance were simply multiplied."))],
             (f"$v(t) = v_0 - {a}t = 0$ бол $t = {F('v_0', a)}$. Зам ${IN(0, F('v_0', a), f'v_0 - {a}t', 't')} = {F('v_0^2', 2*a)} = {d}$, $v_0^2 = {v*v}$, $v_0 = {v}$.", f"$v(t) = v_0 - {a}t = 0$ at $t = {F('v_0', a)}$. The distance is ${IN(0, F('v_0', a), f'v_0 - {a}t', 't')} = {F('v_0^2', 2*a)} = {d}$, so $v_0^2 = {v*v}$ and $v_0 = {v}$."),
             ("Анхны хурдыг $v_0$ гэж аваад зогсох хугацааг олоорой.", "Call the starting speed $v_0$ and find the stopping time."), [f"Eq({ci(f'{v}-{a}*x', 0, S(Q(v, a)))}, {d})"])


@H.kind("recall", 3, [("\\frac{\\pi}{4}", "pi/4", "\\frac{5\\pi}{4}", "5*pi/4", "2\\sqrt{2}", "2*sqrt(2)", ["\\sqrt{2}", "0", "-2\\sqrt{2}"], 1), ("0", "0", "\\frac{\\pi}{4}", "pi/4", "\\sqrt{2} - 1", "sqrt(2)-1", ["\\sqrt{2} + 1", "\\sqrt{2}", "1 - \\sqrt{2}"], -1), ("\\frac{\\pi}{4}", "pi/4", "\\pi", "pi", "1 + \\sqrt{2}", "1+sqrt(2)", ["1", "\\sqrt{2} - 1", "-1 - \\sqrt{2}"], 1)])
def _(a, as_, b, bs, r, rs, w, up):
    e = ("\\sin x - \\cos x", "-\\cos x - \\sin x", "sin(x)-cos(x)") if up > 0 else ("\\cos x - \\sin x", "\\sin x + \\cos x", "cos(x)-sin(x)")
    neg = ("Талбай сөрөг байж болохгүй. Завсарт аль функц нь дээр байгааг шалгаарай.", "An area cannot be negative. Check which function is on top.")
    low = ("Доод хязгаарын утгыг хасахыг дахин шалгаарай.", "Check the subtraction of the value at the lower limit again.")
    return P(f"$y = \\sin x$, $y = \\cos x$ муруйнууд ба $x = {a}$, $x = {b}$ шулуунуудаар хашигдсан дүрсийн талбайг олоорой. Яг утгыг бичээрэй.", f"Find the area between the curves $y = \\sin x$ and $y = \\cos x$ from $x = {a}$ to $x = {b}$. Give the exact value.",
             f"${r}$", [(f"${q}$", "sign", neg) if q.startswith("-") or q == "1 - \\sqrt{2}" else (f"${q}$", "arith", low) for q in w],
             (f"Энэ завсарт {'синус' if up > 0 else 'косинус'} нь дээр байна. $F(x) = {e[1]}$, $F\\left({b}\\right) - F\\left({a}\\right) = {r}$.", f"Here the {'sine' if up > 0 else 'cosine'} is on top. $F(x) = {e[1]}$, $F\\left({b}\\right) - F\\left({a}\\right) = {r}$."),
             (f"Завсраас нэг $x$ авч $\\sin x$ ба $\\cos x$-ийг жишээрэй.".replace("$\\cos x$-ийг", "$\\cos x$ хоёрыг"), "Take one $x$ from the interval and compare $\\sin x$ with $\\cos x$."), [f"Eq(simplify(integrate({e[2]}, (x, {as_}, {bs})) - ({rs})), 0)"])


@H.kind("figure", 3, [(6, 4, 50), (8, 6, 40), (4, 3, 60)])
def _(W_, h, pr):
    w = W_ // 2
    S_ = Q(2, 3) * W_ * h
    M = lambda t: unit(big(int(t) * 1000), "төгрөг", "tugriks")
    k = Q(h, w * w)
    f = lambda t: h - float(k) * t * t
    eq = f"y = {h} - {rat(k) if k != 1 else ''}x^2"
    return P(f"Параболын нум хэлбэртэй хаалганы өргөн газар дээрээ ${W_}$ м, өндөр нь дундаа ${h}$ м. Зурагт хаалгыг координатын хавтгайд үзүүлэв. Хаалгыг бүтэн хаах модон хавтангийн $1$ м² нь ${big(pr*1000)}$ төгрөг бол хавтан нийт хэдэн төгрөг болох вэ?", f"A gate has the shape of a parabolic arch, ${W_}$ m wide at the ground and ${h}$ m high in the middle. The figure shows it on a coordinate plane. The whole gate is to be closed with wooden boards that cost ${big(pr*1000)}$ tugriks for $1$ m². How many tugriks do the boards cost in all?",
             M(S_ * pr), [(M(W_ * h * pr), "arith", ("Хаалгыг тэгш өнцөгт гэж үзжээ.", "The gate was taken for a rectangle.")), (M(Q(W_ * h * pr, 2)), "arith", ("Хаалгыг гурвалжин гэж үзжээ.", "The gate was taken for a triangle.")), (M(S_ * pr / 2), "half", ("Хаалганы зөвхөн баруун хагасыг тооцжээ.", "Only the right half of the gate was counted."))],
             (f"${eq}$. Талбай ${IN(-w, w, eq[4:])} = {rat(S_)}$ м². ${rat(S_)} \\cdot {big(pr*1000)} = {big(int(S_*pr*1000))}$ төгрөг.", f"${eq}$. The area is ${IN(-w, w, eq[4:])} = {rat(S_)}$ m². ${rat(S_)} \\cdot {big(pr*1000)} = {big(int(S_*pr*1000))}$ tugriks."),
             (f"Параболын тэгшитгэлийг $y = {h} - kx^2$ хэлбэрээр хайгаарай.", f"Look for the parabola in the form $y = {h} - kx^2$."), [f"Eq({ci(f'{h}-{S(k)}*x**2', -w, w)}, {S(S_)})", f"Eq({h}-{S(k)}*{w}**2, 0)"],
             fig=plane(x=(-5, 5), y=(-1, 7), paths=curve(f, (-w, w), (0, 7)), regions=[rg(f, zero, -w, w)]))


@H.kind("multi-step", 3, [(8, 2, 3), (10, 4, 3), (12, 2, 5)])
def _(p, w, k):
    f = lambda t: t * (p - t)
    r = DI([-1, p, 0], k, k + w)
    g = f"g'(k) = f(k + {w}) - f(k)"
    return P(f"$g(k) = {IN('k', f'k + {w}', f'{p}x - x^2')}$ функц $k$-ийн ямар утганд хамгийн их утгаа авах вэ?", f"For what $k$ does $g(k) = {IN('k', f'k + {w}', f'{p}x - x^2')}$ take its greatest value?",
             n(k), [(n(Q(p, 2)), "arith", ("Энэ нь параболын оройн $x$. Завсрын эхлэл биш, дунд нь энд байх ёстой.", "That is the $x$ of the vertex. The middle of the interval should be there, not its start.")), (n(k + w), "arith", ("Энэ нь дээд хязгаар $k + %d$.".replace("%d", str(w)), f"That is the upper limit $k + {w}$.")), (n(p - w), "arith", ("Сүүлийн алхамд $2$-т хуваагаагүй байна.", "The division by $2$ in the last step is missing.")), (n(r), "arith")],
             (f"$f(x) = {p}x - x^2$ гэвэл ${g} = 0$. ${p}(k + {w}) - (k + {w})^2 = {p}k - k^2$, $k = {k}$. Завсрын дунд параболын оройтой давхцаж байна.", f"With $f(x) = {p}x - x^2$ we need ${g} = 0$. ${p}(k + {w}) - (k + {w})^2 = {p}k - k^2$, so $k = {k}$. The middle of the interval is at the vertex of the parabola."),
             ("$g'(k)$-г үндсэн теоремоор олоорой, эсвэл параболын тэгш хэмийг ашиглаарай.".replace("$g'(k)$-г үндсэн теоремоор олоорой", "Үндсэн теоремоор $g'(k)$ уламжлалыг олоорой"), "Find $g'(k)$ with the fundamental theorem, or use the symmetry of the parabola."),
             [f"Eq(({p}*x-x**2).subs(x, {k+w}), ({p}*x-x**2).subs(x, {k}))", f"{ci(f'{p}*x-x**2', k, k+w)} > {ci(f'{p}*x-x**2', k+1, k+1+w)}", f"{ci(f'{p}*x-x**2', k, k+w)} > {ci(f'{p}*x-x**2', k-1, k-1+w)}"])


@H.kind("figure", 3, [(Q(1, 2), 4, 8, 1), (1, 2, 4, 1), (Q(1, 3), 3, 3, 1)])
def _(k, a, y0, _z):
    k = Q(k)
    c = [k, 0, 0]
    m = 2 * k * a
    u, t = DI(c, 0, a), Q(y0 * a, 4)
    r = u - t
    X_, Y_ = {8: ((-1, 6), (-1, 9)), 4: ((-2, 4), (-1, 6)), 3: ((-2, 5), (-1, 6))}[y0]
    f = fc(c)
    top = [(a, y0)]
    reg = [(round(i * a / 30, 3), round(f(i * a / 30), 3)) for i in range(31)] + [(a / 2, 0)]
    return P(f"$y = {pol(c)}$ парабол, түүний $x = {a}$ цэг дээрх шүргэгч ба $x$ тэнхлэгээр хашигдсан дүрсийг зурагт будав. Талбайг нь олоорой.", f"The figure shows, shaded, the region bounded by the parabola $y = {pol(c)}$, its tangent at $x = {a}$ and the $x$-axis. Find its area.",
             n(r), [(n(u), "half", ("Энэ нь муруйн доорх бүх талбай. Шүргэгчийн доорх гурвалжныг хасаарай.", "That is the whole area under the curve. Subtract the triangle under the tangent.")), (n(t), "arith", ("Энэ нь шүргэгчийн доорх гурвалжны талбай.", "That is the area of the triangle under the tangent.")), (n(u + t), "plus", ("Гурвалжныг нэмжээ. Хасах ёстой.", "The triangle was added. It should be subtracted."))],
             (f"Шүргэгч $y = {lin(m, y0-m*a)}$ тэнхлэгийг $x = {rat(Q(a, 2))}$ дээр огтолно. ${IN(0, a, pol(c))} = {rat(u)}$, гурвалжны талбай ${rat(t)}$. Ялгавар ${rat(r)}$.", f"The tangent $y = {lin(m, y0-m*a)}$ meets the axis at $x = {rat(Q(a, 2))}$. ${IN(0, a, pol(c))} = {rat(u)}$ and the triangle has area ${rat(t)}$. The difference is ${rat(r)}$."),
             ("Шүргэгч $x$ тэнхлэгийг хаана огтлохыг олоорой.", "Find where the tangent meets the $x$-axis."),
             [f"Eq({ci(pe(c), 0, a)} - {ci(f'{S(m)}*x+({S(y0-m*a)})', S(Q(a, 2)), a)}, {S(r)})", f"Eq(diff({pe(c)}, x).subs(x, {a}), {S(m)})", f"Eq({S(m)}*{S(Q(a, 2))}+({S(y0-m*a)}), 0)"],
             fig=plane(x=X_, y=Y_, paths=curve(f, X_, Y_), lines=[(m, y0 - m * a)], points=top, regions=[reg]))


@H.kind("reverse", 3, [(3, -1), (2, 1), (-1, 5)])
def _(a, b):
    u, v = 2 * a + 2 * b, 8 * a + 4 * b
    r = lambda p, q: f"$f(x) = {lin(p, q)}$"
    return P(f"$f(x) = ax + b$ функцийн хувьд ${IN(0, 2, 'f(x)')} = {u}$, ${IN(0, 4, 'f(x)')} = {v}$. $f(x)$-ийн томьёог олоорой.", f"For $f(x) = ax + b$, ${IN(0, 2, 'f(x)')} = {u}$ and ${IN(0, 4, 'f(x)')} = {v}$. Find the formula of $f(x)$.",
             r(a, b), [(r(b, a), "arith", ("$a$ ба $b$-г сольжээ.", "$a$ and $b$ are swapped.")), (r(a, u), "arith", (f"${u}$ нь интегралын утга, $f(0)$ биш.", f"${u}$ is the value of the integral, not $f(0)$.")), (r(2 * a, b), "no-divide", ("$ax$-ийн эх функц $\\frac{a}{2}x^2$. $2$-т хуваасныг тооцоорой.", "The antiderivative of $ax$ is $\\frac{a}{2}x^2$. Take the division by $2$ into account.")), (r(-a, b), "sign")],
             (f"$2a + 2b = {u}$, $8a + 4b = {v}$. Эхнийхийг $2$ дахин аваад хасвал $4a = {v-2*u}$, $a = {a}$, $b = {b}$.", f"$2a + 2b = {u}$ and $8a + 4b = {v}$. Subtracting $2$ times the first gives $4a = {v-2*u}$, so $a = {a}$, $b = {b}$."),
             ("Хоёр интегралыг $a$, $b$-ээр илэрхийлээрэй.", "Write both integrals in terms of $a$ and $b$."), [f"Eq({ci(f'{a}*x+({b})', 0, 2)}, {u})", f"Eq({ci(f'{a}*x+({b})', 0, 4)}, {v})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Санаагаа өөрөө олох бодлого.", "Problems where you have to find the idea."),
         ("Интегралыг шинэ нөхцөлд хэрэглэх.", "Use integrals in a new situation."),
         ("Тодорхой интеграл бол тоо гэдгийг санаарай.", "Remember that a definite integral is a number."))


@X.kind("multi-step", 4, [(6, -1, 1), (9, -2, 1), (12, 3, -2)])
def _(p, q, I_):
    assert Q(p, 3) + q * I_ == I_
    w = lambda k: f"$f(x) = {pol([p, 0, k])}$"
    t = f"{'+' if q > 0 else '-'} {abs(q) if abs(q) != 1 else ''}"
    J = IN(0, 1, "f(t)", "t")
    return P(f"$f(x) = {p}x^2 {t}{J}$ нөхцөлийг хангах $f(x)$ функцийг олоорой.", f"Find the function $f(x)$ that satisfies $f(x) = {p}x^2 {t}{J}$.",
             w(q * I_), [(w(q * Q(p, 3)), "arith", ("Интегралд зөвхөн эхний гишүүнийг тооцжээ. Тогтмол нь өөрөө ч $f$-д орно.", "Only the first term was used in the integral. The constant is part of $f$ too.")), (w(I_) if I_ != q * I_ else w(0), "arith", ("Интегралын утгыг олсон ч түүний өмнөх коэффициентийг тооцоогүй байна.", "The value of the integral was found, but not multiplied by the coefficient in front of it.")), (w(0), "no-c", ("Интеграл тэг биш.", "The integral is not zero."))],
             (f"${J} = m$ гэе. $f(x) = {p}x^2 {t}m$ тул $m = {p//3} {t}m$, $m = {I_}$. $f(x) = {pol([p, 0, q*I_])}$.", f"Let ${J} = m$. Then $f(x) = {p}x^2 {t}m$, so $m = {p//3} {t}m$ and $m = {I_}$. $f(x) = {pol([p, 0, q*I_])}$."),
             ("Тодорхой интеграл бол тоо. Түүнийг $m$ гэж тэмдэглээрэй.", "The definite integral is a number. Call it $m$."), [f"Eq({ci(f'{p}*x**2+({q*I_})', 0, 1)}, {I_})", f"Eq(({q})*({I_}), {q*I_})"])


@X.kind("reverse", 4, [(1, 4, 2), (2, 2, 3), (-1, -3, 1)])
def _(c, k, b):
    """int_c^x f = x^3 + ax - k', zero at x = c."""
    a = Q(k - c ** 3, c)
    assert a.q == 1
    f = [3, 0, a]
    r = at(f, b)
    e = f"x^3 + ax {'-' if k > 0 else '+'} {abs(k)}"
    return P(f"$f$ тасралтгүй функц бөгөөд бүх $x$-д ${IN(c, 'x', 'f(t)', 't')} = {e}$. $f({b})$ утгыг олоорой.", f"$f$ is continuous and ${IN(c, 'x', 'f(t)', 't')} = {e}$ for all $x$. Find $f({b})$.",
             n(r), [(n(3 * b * b), "arith", ("$a$-г олоогүй байна. $x$-ийн ямар утганд интеграл тэг болох вэ?", "$a$ was not found. For what $x$ is the integral zero?")), (n(Q(b ** 3 + a * b - k)), "arith", ("Энэ нь интегралын утга. $f$ нь түүний уламжлал.", "That is the value of the integral. $f$ is its derivative.")), (n(3 * b * b - a), "sign", ("$a$-гийн тэмдгийг дахин шалгаарай.", "Check the sign of $a$ again."))],
             (f"$x = {c}$ үед хоёр хязгаар тэнцэж, интеграл $0$: ${c**3} {'+' if c > 0 else '-'} {'' if abs(c) == 1 else abs(c)}a {'-' if k > 0 else '+'} {abs(k)} = 0$, $a = {rat(a)}$. $f(x) = {pol(f)}$, $f({b}) = {rat(r)}$.", f"At $x = {c}$ the two limits are equal and the integral is $0$: ${c**3} {'+' if c > 0 else '-'} {'' if abs(c) == 1 else abs(c)}a {'-' if k > 0 else '+'} {abs(k)} = 0$, so $a = {rat(a)}$. $f(x) = {pol(f)}$ and $f({b}) = {rat(r)}$."),
             (f"$x = {c}$ гэж орлуулж үзээрэй.", f"Try putting in $x = {c}$."), [f"Eq(expand({ci(pe(f).subs(x, sp.Symbol('t')), c, 'x').replace('(x, ', '(t, ')} - (x**3+({a})*x-({k}))), 0)", f"Eq(({pe(f)}).subs(x, {b}), {S(r)})"])


@X.kind("multi-step", 5, [(1, -3), (0, -9), (2, -5)])
def _(p, q):
    d = int(sp.sqrt(p * p - q))
    lo, hi = p - d, p + d
    r = Q((hi - lo) ** 3, 12)
    l1, l2 = lin(2 * lo, -lo * lo), lin(2 * hi, -hi * hi)
    whole = Q((hi - lo) ** 3, 6)
    return P(f"${pt(p, q)}$ цэгээс $y = x^2$ параболд хоёр шүргэгч татав. Парабол ба хоёр шүргэгчээр хашигдсан дүрсийн талбайг олоорой.", f"Two tangents are drawn to the parabola $y = x^2$ from the point ${pt(p, q)}$. Find the area of the region bounded by the parabola and the two tangents.",
             n(r), [(n(whole), "arith", ("Энэ нь парабол ба шүргэлтийн цэгүүдийг холбосон хөвчийн хоорондох талбай.", "That is the area between the parabola and the chord joining the points of tangency.")), (n(r / 2), "half", (f"$x = {p}$ шулууны зөвхөн нэг талыг тооцжээ.", f"Only one side of the line $x = {p}$ was counted.")), (n(whole + r), "arith", ("Энэ нь шүргэлтийн цэгүүд ба өгсөн цэгээс үүссэн гурвалжны талбай.", "That is the area of the triangle formed by the given point and the points of tangency."))],
             (f"Шүргэлтийн цэгүүд $x = {lo}$, $x = {hi}$, шүргэгчид $y = {l1}$, $y = {l2}$. $S = \\int_{{{lo}}}^{{{p}}} ({lin(1, -lo)})^2\\,dx + \\int_{{{p}}}^{{{hi}}} ({lin(1, -hi)})^2\\,dx = {rat(r/2)} + {rat(r/2)} = {rat(r)}$.", f"The points of tangency are at $x = {lo}$ and $x = {hi}$, and the tangents are $y = {l1}$ and $y = {l2}$. $S = \\int_{{{lo}}}^{{{p}}} ({lin(1, -lo)})^2\\,dx + \\int_{{{p}}}^{{{hi}}} ({lin(1, -hi)})^2\\,dx = {rat(r/2)} + {rat(r/2)} = {rat(r)}$."),
             ("Парабол ба $x = a$ дээрх шүргэгчийн ялгавар $(x - a)^2$ байна.", "The parabola minus its tangent at $x = a$ is $(x - a)^2$."),
             [f"Eq({ci(f'(x-({lo}))**2', lo, p)} + {ci(f'(x-({hi}))**2', p, hi)}, {S(r)})", f"Eq(2*({lo})*({p})-({lo})**2, {q})", f"Eq(2*({hi})*({p})-({hi})**2, {q})"])


@X.kind("recall", 5, [("1^2 + 2^2 + \\ldots + n^2", "n^3", "x^2", "\\left(\\frac{k}{n}\\right)^2", Q(1, 3), "x*(x+1)*(2*x+1)/6/x**3", Q(1, 6)), ("1^3 + 2^3 + \\ldots + n^3", "n^4", "x^3", "\\left(\\frac{k}{n}\\right)^3", Q(1, 4), "(x*(x+1)/2)**2/x**4", Q(1, 3)), ("\\sqrt{1} + \\sqrt{2} + \\ldots + \\sqrt{n}", "n\\sqrt{n}", "\\sqrt{x}", "\\sqrt{\\frac{k}{n}}", Q(2, 3), None, Q(3, 2))])
def _(t, d, f, g, r, chk, w):
    s = {"x^2": "x**2", "x^3": "x**3"}.get(f, "sqrt(x)")
    return P(f"Дараах хязгаарыг $0 \\le x \\le 1$ завсар дээрх интеграл гэж үзэж олоорой: $\\lim_{{n \\to \\infty}} \\frac{{{t}}}{{{d}}}$.", f"Find this limit by treating it as an integral over $0 \\le x \\le 1$: $\\lim_{{n \\to \\infty}} \\frac{{{t}}}{{{d}}}$.",
             n(r), [(n(0), "arith", ("Хүртвэрт нэмэгдэхүүний тоо бас өснө. Хязгаар тэг биш.", "The number of terms on top grows too. The limit is not zero.")), (n(1), "arith", ("Хүртвэрийн нэмэгдэхүүн бүр сүүлийнхтэйгээ тэнцүү биш.", "The terms on top are not all equal to the last one.")), (n(w), "no-divide", ("Зэрэгт функцийн интегралын коэффициентийг дахин шалгаарай.", "Check the coefficient in the integral of the power again."))],
             (f"$\\frac{{1}}{{n}}$ өргөнтэй зурвасуудын $k$ дугаарынх нь өндөр ${g}$ тул энэ нь баруун үзүүрийн нийлбэр. Хязгаар ${IN(0, 1, f)} = {rat(r)}$.", f"The strip with number $k$ has width $\\frac{{1}}{{n}}$ and height ${g}$, so this is a right endpoint sum. The limit is ${IN(0, 1, f)} = {rat(r)}$."),
             ("$\\frac{1}{n}$ үржигдэхүүнийг гаргаж, үлдсэнийг нь зурвасын өндөр гэж хараарай.", "Take out the factor $\\frac{1}{n}$ and read the rest as the heights of strips."), [f"Eq({ci(s, 0, 1)}, {S(r)})"] + ([f"Eq(limit({chk}, x, oo), {S(r)})"] if chk else []))


PARTS = [A, B, C, D, E, F_, G, H, X]
