# -*- coding: utf-8 -*-
"""Grade 12 · Applications of derivatives.

Skill: turn a derivative into a fact about the graph (a tangent line, where the
function rises or falls, where it peaks, how it bends) and use that fact to draw,
to count roots and to find the best size, price or speed.
What goes wrong: f(a) used as the slope; f' = 0 taken for an extremum without
looking at the sign change; the ends of a closed interval forgotten; f'' = 0
taken for an inflection; the graph of f' read as if it were f; the x of the
best point given when its value was asked.
Can do it: write one function from a story, prove its greatest or least value,
and find a parameter from what the graph must do.
The rules of differentiation themselves and motion belong to the unit before.
"""
import math

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, big, circle, curve, dec, geo_fig, lin, par, plane, polygon, pt, rat, seg, table

UNIT, PREFIX = "applications-of-derivatives", "g12-ad"
TITLE = ("Уламжлалын хэрэглээ", "Applications of Derivatives")
BLURB = ("Шүргэгч шулуун, өсөх ба буурах завсар, максимум ба минимум, хотгор ба гүдгэр, графикийг тоймлон зурах, хамгийн их, бага утгын бодлого.",
         "Tangent lines, rising and falling, maxima and minima, concavity, curve sketching, and optimization problems.")
MASTERY = {
    "skill": ("Уламжлалын тэмдэг ба утгаар функцийн графикийг судалж, шүргэгч, экстремум, хамгийн их ба бага утгыг олно.",
              "Study the graph of a function through the sign and value of its derivatives, and find tangents, extrema and greatest or least values."),
    "mistakes": [
        ("Шүргэгчийн налалтын оронд $f(a)$ утгыг авах.", "Using the value $f(a)$ as the slope of the tangent."),
        ("$f'(x) = 0$ бол заавал экстремум гэж үзэх.", "Taking every solution of $f'(x) = 0$ for an extremum."),
        ("Битүү завсрын үзүүрийн утгыг шалгахгүй орхих.", "Not checking the ends of a closed interval."),
        ("$f''(x) = 0$ бол заавал нугаралтын цэг гэж үзэх.", "Taking every solution of $f''(x) = 0$ for an inflection point."),
        ("$f'$-ийн графикийг $f$-ийн график мэт унших.", "Reading the graph of $f'$ as if it were the graph of $f$."),
    ],
    "canDo": ("Өгүүлбэрээс нэг хувьсагчтай функц зохиож хамгийн их, бага утгыг нь баталгаатай олж, графикийн шинжээс параметрийг тодорхойлно.",
              "Build a function of one variable from a story, find its greatest or least value with proof, and determine a parameter from what the graph must do."),
}
WHY.update({
    "value-slope": ("$f(a)$ нь цэгийн $y$ координат. Налалт нь $f'(a)$.", "$f(a)$ is the $y$ coordinate of the point. The slope is $f'(a)$."),
    "sign": ("Нэг тэмдэг алдагджээ. Хариугаа буцааж орлуулж шалгаарай.", "A sign was lost. Put your answer back and check."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "opposite": ("Энэ бол уламжлалын тэмдэг нь эсрэг байх хэсэг. Завсраас нэг тоо авч шалгаарай.", "That is where the derivative has the opposite sign. Test one number from the interval."),
    "one-only": ("Хоёр хариутай. Нэгийг нь орхижээ.", "There are two answers. One is missing."),
    "x-not-value": ("Энэ бол $x$-ийн утга. Бодлого функцийн утгыг асуусан.", "That is the value of $x$. The question asks for the value of the function."),
    "max-min": ("Максимум ба минимумыг сольжээ. $f'$ нэмэхээс хасах болвол максимум.", "The maximum and the minimum are swapped. When $f'$ goes from plus to minus, it is a maximum."),
    "no-change": ("Энэ цэгийн хоёр талд уламжлал ижил тэмдэгтэй тул экстремум биш.", "The derivative has the same sign on both sides of this point, so it is not an extremum."),
    "ends": ("Битүү завсрын хоёр үзүүрийн утгыг бас жишнэ.", "The values at both ends of the closed interval must be compared too."),
    "order": ("Уламжлалын тэмдгийг дахин хараарай: нэмэх бол өснө, хасах бол буурна.", "Look at the sign of the derivative again: plus means rising, minus means falling."),
    "not-rooted": ("Сүүлийн алхамд язгуур аваагүй байна.", "The root was not taken in the last step."),
    "example": ("Нэг хоёр энгийн функц дээр шалгаарай.", "Test it on one or two simple functions."),
    "strict": ("Захын утгад хоёр шийд давхцаж, ялгаатай хоёр шийд л үлдэнэ.", "At an end value two solutions merge and only two different ones are left."),
})

x = sp.Symbol("x")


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
    return sum((Q(a) * x ** (len(c) - 1 - i) for i, a in enumerate(c)), sp.Integer(0))


def dc(c):
    """Coefficients of the derivative."""
    return [Q(a) * (len(c) - 1 - i) for i, a in enumerate(c[:-1])]


def at(c, a):
    return Q(pe(c).subs(x, a))


def n(v):
    return f"${rat(v)}$"


def y_(m, b):
    return f"$y = {lin(m, b)}$"


def fc(c):
    e = [float(a) for a in c]

    def f(t):
        s = 0.0
        for a in e:
            s = s * t + a
        return s
    return f


def I(a, b, v="x"):
    return f"${rat(a)} < {v} < {rat(b)}$"


def xs(*v):
    return "$" + ",\\ ".join(f"x = {rat(t)}" for t in v) + "$"


def dst(c):
    """The derivative as text for a check."""
    return f"diff({pe(c)}, x)"


def tg(k):
    return f"${big(k)}$ төгрөг", f"${big(k)}$ tugriks"


def fac(p, q):
    """(x - p)(x - q)."""
    one = lambda t: "x" if t == 0 else f"({lin(1, -t)})"
    return one(p) + one(q) if p == 0 else one(q) + one(p) if q == 0 else one(p) + one(q)


def pm(v):
    return "+" if v >= 0 else "-"


def cf(v, t):
    """A coefficient before a letter: cf(1, 'c') -> c."""
    return ("" if v == 1 else "-" if v == -1 else rat(v)) + t


def ab_(u, v, a="a", b="b"):
    return f"${a} = {rat(u)},\\ {b} = {rat(v)}$"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Шүргэгч шулуун", "Tangent lines"),
         ("Цэгийг функцээс, налалтыг уламжлалаас олно.", "The point comes from the function, the slope from its derivative."),
         ("Шүргэгчийн тэгшитгэл бичих, шүргэгчээр ойролцоолох, шүргэлтийн нөхцөлөөс үл мэдэгдэгчийг олох.", "Write a tangent, estimate with it, and find an unknown from a condition of tangency."),
         ("$y = f(a) + f'(a)(x - a)$.", "$y = f(a) + f'(a)(x - a)$."))


@A.kind("direct", 1, [([1, 0, -4, 1], 2), ([-1, 0, 6, 0], -1), ([1, -3, 0, 2], 3)])
def _(c, a):
    f, m = at(c, a), at(dc(c), a)
    return P(f"$y = {pol(c)}$ муруйд $x = {a}$ абсцисстай цэгт татсан шүргэгч шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.",
             f"Write the equation of the tangent to $y = {pol(c)}$ at the point where $x = {a}$, in the form $y = mx + b$.",
             y_(m, f - m * a), [(y_(f, f - f * a), "value-slope"),
                                (y_(m, f), "arith", (f"${rat(f)}$ нь шүргэлтийн цэгийн $y$, харин $x = 0$ үеийн утга биш.", f"${rat(f)}$ is the $y$ of the point of tangency, not the value at $x = 0$.")),
                                (y_(m, f + m * a), "sign")],
             (f"$f({a}) = {rat(f)}$, $f'(x) = {pol(dc(c))}$, $f'({a}) = {rat(m)}$. $y = {rat(f)} + {rat(m)}({lin(1, -a)}) = {lin(m, f-m*a)}$.",) * 2,
             ("Эхлээд цэгийн $y$-ийг, дараа нь налалтыг олоорой.", "Find the $y$ of the point first, then the slope."),
             [f"Eq({dst(c)}.subs(x, {a}), {S(m)})", f"Eq(({pe(c)}).subs(x, {a}), {S(m)}*({a}) + {S(f-m*a)})"])


@A.kind("reverse", 2, [([1, -6, 0, 1], 15, -1, 5), ([1, 3, 0, -4], 9, -3, 1), ([2, -3, 0, 5], 12, -1, 2)])
def _(c, k, p, q):
    z = sorted(int(r) for r in sp.solve(pe(dc(c)), x))
    return P(f"$y = {pol(c)}$ муруйд татсан шүргэгч $y = {k}x + 7$ шулуунтай параллель байх бүх $x$-ийг олоорой.",
             f"Find every $x$ at which the tangent to $y = {pol(c)}$ is parallel to the line $y = {k}x + 7$.",
             xs(p, q), [(xs(q), "one-only"), (xs(*z), "arith", (f"Эдгээр $x$-д налалт $0$ байна. Налалт ${k}$ байх ёстой.", f"At these $x$ the slope is $0$. It must be ${k}$.")), (xs(-q, -p), "sign")],
             (f"$y' = {pol(dc(c))} = {k}$. Эндээс $x = {p}$ эсвэл $x = {q}$.", f"$y' = {pol(dc(c))} = {k}$, so $x = {p}$ or $x = {q}$."),
             ("Параллель шулуунууд ижил налалттай.", "Parallel lines have equal slopes."),
             [f"Eq(expand({dst(c)} - {k} - {3*c[0]}*(x-({p}))*(x-({q}))), 0)"] + [f"Ne(({pe(c)}).subs(x, {t}), {k}*({t})+7)" for t in (p, q)])


@A.kind("figure", 2, [([Q(1, 2), -1, Q(-1, 2)], 3), ([Q(1, 4), 0, 1], 2), ([Q(-1, 4), 1, 2], -2)])
def _(c, a):
    f, m = at(c, a), at(dc(c), a)
    r = f + a * m
    assert f.q == m.q == 1
    b2 = a - 1 if a > 0 else a + 1
    return P(f"Зурагт $y = f(x)$ муруй ба түүний $x = {a}$ үеийн шүргэгч байна. $g(x) = x \\cdot f(x)$ бол $g'({a})$ утгыг олоорой.",
             f"The figure shows the curve $y = f(x)$ and its tangent at $x = {a}$. If $g(x) = x \\cdot f(x)$, find $g'({a})$.",
             n(r), [(n(m), "arith", (f"Энэ нь $f'({a})$. Үржвэрийн уламжлал хоёр нэмэгдэхүүнтэй.", f"That is $f'({a})$. The derivative of a product has two terms.")),
                    (n(f), "arith", (f"Энэ нь $f({a})$. Хоёр дахь нэмэгдэхүүн ${a} \\cdot f'({a})$ дутуу байна.", f"That is $f({a})$. The second term ${a} \\cdot f'({a})$ is missing.")),
                    (n(a * m), "arith", (f"$x$-ийн уламжлал $1$ тул $f({a})$ бас нэмэгдэнэ.", f"The derivative of $x$ is $1$, so $f({a})$ is added too.")),
                    (n(f + m), "arith", (f"$f'({a})$ утгыг $x = {a}$ утгаар үржүүлээгүй байна.", f"$f'({a})$ was not multiplied by $x = {a}$."))],
             (f"Зургаас $f({a}) = {rat(f)}$, шүргэгчийн налалт $f'({a}) = {rat(m)}$. $g'(x) = f(x) + x \\cdot f'(x)$, $g'({a}) = {rat(f)} + {par(a)} \\cdot {par(m)} = {rat(r)}$.",
              f"From the figure $f({a}) = {rat(f)}$ and the slope of the tangent is $f'({a}) = {rat(m)}$. $g'(x) = f(x) + x \\cdot f'(x)$, so $g'({a}) = {rat(f)} + {par(a)} \\cdot {par(m)} = {rat(r)}$."),
             ("Цэгийн координат ба шүргэгчийн налалтыг зургаас уншаад үржвэрийн дүрэм хэрэглээрэй.", "Read the point and the slope of the tangent from the figure, then use the product rule."),
             [f"Eq(diff(x*({pe(c)}), x).subs(x, {a}), {S(r)})"],
             fig=plane(paths=curve(fc(c), (-6, 6), (-6, 6)), lines=[(m, f - m * a, None, True)], points=[(a, float(f)), (b2, float(f + m * (b2 - a)))]))


@A.kind("reverse", 2, [(4, -2, 5), (2, 6, 1), (-1, 3, -2)])
def _(m, b, c):
    t = Q(m - b, 2)
    f, k = at([1, b, c], t), c - t * t
    return P(f"$y = {lin(m, 0)} + k$ шулуун $y = {pol([1, b, c])}$ параболыг шүргэнэ. $k$-г олоорой.", f"The line $y = {lin(m, 0)} + k$ is tangent to the parabola $y = {pol([1, b, c])}$. Find $k$.",
             n(k), [(n(f), "arith", ("Энэ нь шүргэлтийн цэгийн $y$. Одоо цэгийг шулууны тэгшитгэлд орлуулна.", "That is the $y$ of the point of tangency. Now put the point into the equation of the line.")),
                    (n(c), "arith", ("Энэ нь параболын сул гишүүн. Шүргэлтийн цэг $x = 0$ дээр биш.", "That is the constant of the parabola. The point of tangency is not at $x = 0$.")),
                    (n(c + t * t), "sign")],
             (f"$2x {pm(b)} {abs(b)} = {m}$, $x = {rat(t)}$. Цэг ${pt(t, f)}$. ${rat(f)} = {rat(m*t)} + k$, $k = {rat(k)}$.", f"$2x {pm(b)} {abs(b)} = {m}$, so $x = {rat(t)}$ and the point is ${pt(t, f)}$. ${rat(f)} = {rat(m*t)} + k$, so $k = {rat(k)}$."),
             ("Параболын уламжлал шулууны налалттай хаана тэнцэх вэ?", "Where does the derivative of the parabola equal the slope of the line?"),
             [f"Eq(discriminant({pe([1, b, c])} - ({m})*x - ({S(k)}), x), 0)"])


@A.kind("multi-step", 2, [([1, -2, 1], 2), ([-1, 3, 4], 3), ([1, -12, 35], 4)])
def _(c, a):
    f, m = at(c, a), at(dc(c), a)
    L = lambda s: y_(s, f - s * a)
    return P(f"Шулуун $y = {pol(c)}$ муруйн $x = {a}$ абсцисстай цэгийг дайрах ба энэ цэгт татсан шүргэгчид перпендикуляр. Шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.",
             f"A line passes through the point of $y = {pol(c)}$ where $x = {a}$ and is perpendicular to the tangent there. Write its equation in the form $y = mx + b$.",
             L(-1 / m), [(L(m), "arith", ("Энэ нь шүргэгч өөрөө. Перпендикуляр шулууныг асуусан.", "That is the tangent itself. The perpendicular line was asked for.")),
                         (L(1 / m), "sign", ("Перпендикуляр шулуунуудын налалтын үржвэр $-1$ байна.", "The slopes of perpendicular lines multiply to $-1$.")),
                         (L(-m), "arith", ("Налалтын тэмдгийг сольсон ч урвууг нь аваагүй байна.", "The sign of the slope was changed but its reciprocal was not taken."))],
             (f"Цэг ${pt(a, f)}$, шүргэгчийн налалт ${rat(m)}$. Перпендикуляр шулууны налалт ${rat(-1/m)}$: $y = {lin(-1/m, f+a/m)}$.", f"The point is ${pt(a, f)}$ and the tangent has slope ${rat(m)}$. The perpendicular has slope ${rat(-1/m)}$: $y = {lin(-1/m, f+a/m)}$."),
             ("Эхлээд шүргэгчийн налалтыг олоорой.", "Find the slope of the tangent first."),
             [f"Eq({dst(c)}.subs(x, {a})*{S(-1/m)}, -1)", f"Eq({S(-1/m)}*{a}+{S(f+a/m)}, ({pe(c)}).subs(x, {a}))"])


@A.kind("compare", 2, [("\\sqrt{x}", "sqrt(x)", 100, "102", "\\sqrt{102}"), ("\\frac{1}{x}", "1/x", 2, "2.1", "\\frac{1}{2.1}"), ("x^3", "x**3", 5, "5.02", "5.02^3")])
def _(f, s, a, b, t):
    e = sp.sympify(s)
    f0, m, d = Q(e.subs(x, a)), Q(sp.diff(e, x).subs(x, a)), Q(b) - a
    v = f0 + m * d
    D_ = lambda q: f"${dec(q)}$"
    return P(f"$y = {f}$ муруйн $x = {a}$ цэг дээрх шүргэгчийг ашиглан ${t}$ тооны ойролцоо утгыг олоорой. Аравтын бутархайгаар бичээрэй.",
             f"Use the tangent to $y = {f}$ at $x = {a}$ to estimate ${t}$. Write a decimal.",
             D_(v), [(D_(f0 + d), "arith", ("$x$-ийн өөрчлөлтийг налалтаар үржүүлээгүй байна.", "The change in $x$ was not multiplied by the slope.")), (D_(f0 - m * d), "sign", ("Өөрчлөлтийг эсрэг тэмдэгтэй нэмжээ.", "The change was added with the wrong sign.")),
                     (D_(f0 + m), "arith", (f"$x$-ийн өөрчлөлт $1$ биш, ${dec(d)}$.", f"The change in $x$ is not $1$ but ${dec(d)}$."))],
             (f"$f({a}) = {rat(f0)}$, $f'({a}) = {rat(m)}$. ${t} \\approx {dec(f0)} {pm(m)} {dec(abs(m))} \\cdot {dec(d)} = {dec(v)}$.",) * 2,
             (f"$f({a}) + f'({a}) \\cdot ({b} - {a})$ илэрхийллийг бодоорой.", f"Work out $f({a}) + f'({a}) \\cdot ({b} - {a})$."),
             [f"Eq(({s}).subs(x, {a}) + diff({s}, x).subs(x, {a})*({S(d)}), {S(v)})", f"Abs(({s}).subs(x, {S(Q(b))}) - {S(v)}) < {S(abs(m*d))}/10"])


@A.kind("multi-step", 3, [(4, 2), (6, 3), (8, 1)])
def _(k, a):
    y0 = Q(k, a)
    m = f"diff({k}/x, x).subs(x, {a})"
    return P(f"$y = {F(k, 'x')}$ муруйд $x = {a}$ абсцисстай цэгт шүргэгч татав. Энэ шүргэгч ба хоёр координатын тэнхлэгээр хашигдсан гурвалжны талбайг олоорой.",
             f"A tangent is drawn to $y = {F(k, 'x')}$ at the point where $x = {a}$. Find the area of the triangle between this tangent and the two coordinate axes.",
             n(2 * k), [(n(4 * k), "arith", ("Гурвалжны талбайд хагаслахаа мартжээ.", "The half in the area of a triangle was forgotten.")),
                        (n(k), "arith", ("Энэ нь шүргэлтийн цэгийн хоёр координатын үржвэр. Шүргэгч тэнхлэгүүдийг хаана огтлохыг олоорой.", "That is the product of the two coordinates of the point of tangency. Find where the tangent meets the axes.")),
                        (n(Q(k, 2)), "arith", ("Гурвалжны катетууд шүргэлтийн цэгийн координатаас хоёр дахин урт.", "The legs are twice as long as the coordinates of the point of tangency."))],
             (f"Цэг ${pt(a, y0)}$, $y' = -{F(k, 'x^2')}$, налалт ${rat(Q(-k, a*a))}$. Шүргэгч тэнхлэгүүдийг $x = {2*a}$ ба $y = {rat(2*y0)}$ дээр огтолно. Талбай $\\frac{{1}}{{2}} \\cdot {2*a} \\cdot {rat(2*y0)} = {2*k}$.",
              f"The point is ${pt(a, y0)}$, $y' = -{F(k, 'x^2')}$ and the slope is ${rat(Q(-k, a*a))}$. The tangent meets the axes at $x = {2*a}$ and $y = {rat(2*y0)}$. The area is $\\frac{{1}}{{2}} \\cdot {2*a} \\cdot {rat(2*y0)} = {2*k}$."),
             ("Шүргэгчийн тэгшитгэлд $x = 0$ ба $y = 0$ гэж орлуулаарай.", "Put $x = 0$ and $y = 0$ into the equation of the tangent."),
             [f"Eq(({S(y0)} - {a}*{m})*({a} - {S(y0)}/{m})/2, {2*k})"])


@A.kind("reverse", 3, [(1, -3), (2, -5), (-1, -8)])
def _(p, q):
    r = int(sp.sqrt(p * p - q))
    lo, hi = p - r, p + r
    qd = f"a^2 {pm(-p)} {2*abs(p)}a - {-q}"
    return P(f"${pt(p, q)}$ цэгийг дайрсан хоёр шулуун $y = x^2$ параболыг шүргэнэ. Хоёр шүргэлтийн цэгийн $x$ координатыг олоорой.",
             f"Two lines through the point ${pt(p, q)}$ are tangent to the parabola $y = x^2$. Find the $x$ coordinates of the two points of tangency.",
             xs(lo, hi), [(xs(hi), "one-only"), (xs(-hi, -lo), "sign"), (xs(-r, r), "arith", ("Эдгээр нь өгсөн цэгийн $x$-ээс аль аль тийш хэмжсэн зай. Цэгийн $x$-ийг нэмэх үлджээ.", "Those are the distances from the $x$ of the given point. That $x$ still has to be added."))],
             (f"$x = a$ үеийн шүргэгч: $y = 2ax - a^2$. Цэгийг орлуулбал ${q} = {cf(2*p, 'a')} - a^2$, ${qd} = 0$, $a = {lo}$ эсвэл $a = {hi}$.",
              f"The tangent at $x = a$ is $y = 2ax - a^2$. Putting the point in gives ${q} = {cf(2*p, 'a')} - a^2$, ${qd} = 0$, so $a = {lo}$ or $a = {hi}$."),
             ("$x = a$ цэг дээрх шүргэгчийг $a$-гаар бичээд өгсөн цэгийг орлуулаарай.", "Write the tangent at $x = a$ in terms of $a$ and put the given point into it."),
             [f"Eq(2*({t})*({p}) - ({t})**2, {q})" for t in (lo, hi)])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Өсөх ба буурах завсар", "Rising and falling"),
         ("Уламжлалын тэмдгийг завсар бүрт шалгана.", "Check the sign of the derivative on each interval."),
         ("$f'$-ийн тэмдгээр $f$ хаана өсөх, хаана буурахыг олох, параметрийг тодорхойлох.", "Use the sign of $f'$ to find where $f$ rises and falls, and to fix a parameter."),
         ("$f'(x) > 0$ бол өснө, $f'(x) < 0$ бол буурна.", "$f'(x) > 0$ means rising, $f'(x) < 0$ means falling."))


@B.kind("direct", 1, [([1, -3, -9, 2], -1, 3, 0), ([-1, 0, 12, -1], -2, 2, 1), ([2, 3, -12, 0], -2, 1, 0)])
def _(c, p, q, up):
    w = [("буурах", "decreasing", "буурна"), ("өсөх", "increasing", "өснө")][up]
    return P(f"$f(x) = {pol(c)}$ функц {w[0]} завсрыг олоорой. Давхар тэнцэтгэл бишээр, $<$ тэмдгээр бичээрэй.", f"Find the interval on which $f(x) = {pol(c)}$ is {w[1]}. Write it as a double inequality with $<$.",
             I(p, q), [(f"$x < {p},\\ x > {q}$", "opposite"), (I(0, q), "arith", ("Завсрын зөвхөн нэг хэсгийг бичжээ. Хоёр сэжигтэй цэгийн хооронд $f'$ тэмдгээ солихгүй.", "That is only a part of the interval. Between the two critical points $f'$ keeps its sign.")), (f"$x < {q}$", "arith", (f"$x = {p}$ дээр уламжлал бас тэг болж тэмдгээ солино.", f"At $x = {p}$ the derivative is zero too and changes sign."))],
             (f"$f'(x) = {pol(dc(c))} = 0$ бол $x = {p}$, $x = {q}$. $f'(0) = {rat(at(dc(c), 0))}$ тул хооронд нь функц {w[2]}.", f"$f'(x) = {pol(dc(c))} = 0$ at $x = {p}$ and $x = {q}$. $f'(0) = {rat(at(dc(c), 0))}$, so between them the function is {w[1]}."),
             ("$f'(x) = 0$ тэгшитгэлийг бодоод завсар бүрээс нэг тоо шалгаарай.", "Solve $f'(x) = 0$ and test one number from each interval."),
             [f"Eq({dst(c)}.subs(x, {p}), 0)", f"Eq({dst(c)}.subs(x, {q}), 0)", f"{dst(c)}.subs(x, 0) {'>' if up else '<'} 0"])


@B.kind("figure", 2, [((1, 4, 6), "+--+", (2, 4, 6)), ((-3, 0, 4), "-++-", (-2, 0, 3)), ((-1, 2, 5), "-+--", (2, 4, 6))])
def _(b, s, p):
    heads = [f"$x < {b[0]}$", f"${b[0]} < x < {b[1]}$", f"${b[1]} < x < {b[2]}$", f"$x > {b[2]}$"]
    t = table(["$x$", *heads], [["$f'(x)$", *[f"${q}$" for q in s]]])
    on = {s[j] for j in range(4) if (b[j - 1] if j else -99) < p[2] and (b[j] if j < 3 else 99) > p[0]}
    down = on == {"-"}
    o = p[::-1] if down else p
    ch = lambda q: "$" + " < ".join(f"f({v})" for v in q) + "$"
    fb = ("Функц энэ хэсэгт зөвхөн нэг зүгт явна. $f' = 0$ болох ганц цэг үүнийг өөрчлөхгүй.", "The function keeps going one way here. A single point with $f' = 0$ does not change that.")
    return P(f"Тасралтгүй $f$ функцийн уламжлалын тэмдгийг хүснэгтэд өгчээ. $x = {b[0]}$, $x = {b[1]}$, $x = {b[2]}$ үед $f'(x) = 0$. $f({p[0]})$, $f({p[1]})$, $f({p[2]})$ утгыг багаас нь их рүү $<$ тэмдгээр жагсаагаарай.{t}",
             f"The table gives the sign of the derivative of a continuous function $f$. At $x = {b[0]}$, $x = {b[1]}$ and $x = {b[2]}$ we have $f'(x) = 0$. Put $f({p[0]})$, $f({p[1]})$, $f({p[2]})$ in order from least to greatest with $<$.{t}",
             ch(o), [(ch(o[::-1]), "order"), (ch((o[1], o[0], o[2])), "arith", fb), (ch((o[0], o[2], o[1])), "arith", fb)],
             (f"${p[0]} < x < {p[2]}$ үед $f'$ хаана ч {'эерэг' if down else 'сөрөг'} биш тул функц {'буурна' if down else 'өснө'}: {ch(o)}.",
              f"For ${p[0]} < x < {p[2]}$ the derivative is never {'positive' if down else 'negative'}, so the function {'falls' if down else 'rises'}: {ch(o)}."),
             ("Гурван цэгийн хооронд функц өсөж байна уу, буурч байна уу?", "Does the function rise or fall between the three points?"),
             [f"Eq({len(on)}, 1)"])


FG = [([Q(1, 8), 0, Q(-3, 2), 0], "x < -2,\\ 0 < x < 2", ["-2 < x < 2", "-2 < x < 0,\\ x > 2", "x < -2,\\ x > 2"], [-3, 1], [-1, 3], [(-2, 2), (2, -2)]),
      ([Q(-1, 3), 2, 0], "x < 0,\\ x > 3", ["x > 3", "0 < x < 3", "x < 3"], [-1, 4], [1, 2], [(3, 3)]),
      ([Q(2, 9), Q(-5, 3), Q(8, 3), Q(7, 9)], "x < 0,\\ 1 < x < 4", ["1 < x < 4", "0 < x < 1,\\ x > 4", "x < 1,\\ x > 4"], [-1, 2], [Q(1, 2), 5], [(1, 2), (4, -1)])]


@B.kind("figure", 3, [0, 1, 2])
def _(i):
    c, r, w, yes, no, ext = FG[i]
    fb = [("Энэ нь $f'(x) < 0$ байх хэсэг. $x$-ийн тэмдгийг бас тооцно.", "That is where $f'(x) < 0$. The sign of $x$ counts too."),
          ("Энд $x$ ба $f'(x)$ ижил тэмдэгтэй тул үржвэр эерэг.", "Here $x$ and $f'(x)$ have the same sign, so the product is positive."),
          ("Энэ нь $f'(x) > 0$ байх хэсэг.", "That is where $f'(x) > 0$.")]
    return P(f"Зурагт $y = f(x)$ функцийн график экстремум {'цэгүүдийн' if len(ext) > 1 else 'цэгийн'} хамт байна. Зургийн хүрээнээс гадуур өөр экстремум байхгүй. $x \\cdot f'(x) < 0$ байх бүх $x$-ийг тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graph of $y = f(x)$ with its extremum {'points' if len(ext) > 1 else 'point'}. There are no other extrema outside the picture. Write all $x$ for which $x \\cdot f'(x) < 0$, using inequalities.",
             f"${r}$", [(f"${q}$", "opposite", fb[j]) for j, q in enumerate(w)],
             (f"$x < 0$ үед функц өсөх ёстой, $x > 0$ үед буурах ёстой. Графикаас ${r}$.", f"For $x < 0$ the function must rise, and for $x > 0$ it must fall. From the graph: ${r}$."),
             ("$x$ сөрөг ба эерэг байх хоёр тохиолдлыг тусад нь авч үзээрэй.", "Look at negative $x$ and positive $x$ separately."),
             [f"({S(v)})*{dst(c)}.subs(x, {S(v)}) < 0" for v in yes] + [f"({S(v)})*{dst(c)}.subs(x, {S(v)}) > 0" for v in no] + [f"Eq({dst(c)}.subs(x, {e[0]}), 0)" for e in ext],
             fig=plane(paths=curve(fc(c), (-6, 6), (-6, 6)), points=ext))


@B.kind("direct", 2, [("x + \\frac{9}{x}", "x+9/x", 3, 9, "1 - \\frac{9}{x^2}"), ("4x + \\frac{1}{x}", "4*x+1/x", Q(1, 2), Q(1, 4), "4 - \\frac{1}{x^2}"), ("x^2 + \\frac{16}{x}", "x**2+16/x", 2, 8, "2x - \\frac{16}{x^2}")])
def _(f, s, r, r2, d):
    return P(f"$x > 0$ үед $f(x) = {f}$ функц буурах завсрыг олоорой. Давхар тэнцэтгэл бишээр, $<$ тэмдгээр бичээрэй.", f"For $x > 0$, find the interval on which $f(x) = {f}$ is decreasing. Write it as a double inequality with $<$.",
             I(0, r), [(f"$x > {rat(r)}$", "opposite"), (I(0, r2), "not-rooted"), (I(-r, r), "arith", ("$x > 0$ нөхцөлийг мартжээ.", "The condition $x > 0$ was forgotten."))],
             (f"$f'(x) = {d} = 0$ бол $x = {rat(r)}$. {I(0, r)} үед $f'(x) < 0$.", f"$f'(x) = {d} = 0$ at $x = {rat(r)}$. For {I(0, r)}, $f'(x) < 0$."),
             ("$\\frac{1}{x} = x^{-1}$ гэж бичээд дифференциалчлаарай.", "Write $\\frac{1}{x} = x^{-1}$ and differentiate."),
             [f"Eq(diff({s}, x).subs(x, {S(r)}), 0)", f"diff({s}, x).subs(x, {S(Q(r)/2)}) < 0", f"diff({s}, x).subs(x, {S(2*Q(r))}) > 0"])


@B.kind("reverse", 2, [(-1, 3), (-4, 2), (1, 5)])
def _(p, q):
    a, b = Q(-3 * (p + q), 2), 3 * p * q
    return P(f"$f(x) = x^3 + ax^2 + bx$ функц зөвхөн ${p} < x < {q}$ завсарт буурна. $a$ ба $b$-г олоорой.", f"The function $f(x) = x^3 + ax^2 + bx$ is decreasing only on ${p} < x < {q}$. Find $a$ and $b$.",
             ab_(a, b), [(ab_(-a, b), "sign"), (ab_(-(p + q), p * q), "arith", ("$f'(x)$-ийн ахлах коэффициент $1$ биш, $3$.", "The leading coefficient of $f'(x)$ is $3$, not $1$.")), (ab_(2 * a, b), "arith", ("$ax^2$-ийн уламжлал $2ax$. $2$-т хуваагаагүй байна.", "The derivative of $ax^2$ is $2ax$. The division by $2$ is missing."))],
             (f"$f'(x) = 3x^2 + 2ax + b$ нь $x = {p}$ ба $x = {q}$ үед тэг: $f'(x) = 3{fac(p, q)} = {pol([3, -3*(p+q), 3*p*q])}$. $2a = {-3*(p+q)}$, $b = {b}$.", f"$f'(x) = 3x^2 + 2ax + b$ is zero at $x = {p}$ and $x = {q}$: $f'(x) = 3{fac(p, q)} = {pol([3, -3*(p+q), 3*p*q])}$. So $2a = {-3*(p+q)}$ and $b = {b}$."),
             ("Завсрын хоёр үзүүрт $f'$ ямар утгатай байх вэ?", "What is $f'$ at the two ends of the interval?"),
             [f"Eq(diff(x**3+({S(a)})*x**2+({b})*x, x).subs(x, {t}), 0)" for t in (p, q)])


@B.kind("reverse", 3, [6, -3, 9])
def _(p):
    k = p * p // 3
    return P(f"$f(x) = {pol([1, p, 0, 0])} + kx$ функц бүх тоон шулуун дээр өсдөг байх $k$-гийн хамгийн бага утгыг олоорой.", f"Find the least value of $k$ for which $f(x) = {pol([1, p, 0, 0])} + kx$ is increasing on the whole number line.",
             n(k), [(n(p * p), "arith", ("Дискриминантад $3$-ыг орхижээ. $D = 4p^2 - 12k$ хэлбэртэй, энд $p$ нь $x^2$-ийн коэффициент.", "The $3$ was left out of the discriminant. It has the form $D = 4p^2 - 12k$, where $p$ is the coefficient of $x^2$.")),
                    (n(-k), "sign"),
                    (n(0), "arith", ("$k = 0$ үед $f'(x)$ хоёр ялгаатай язгууртай тул функц нэг завсарт буурна.", "With $k = 0$, $f'(x)$ has two different roots, so the function falls somewhere."))],
             (f"$f'(x) = {pol([3, 2*p, 0])} + k \\ge 0$ бүх $x$-д биелэхийн тулд $D = {4*p*p} - 12k \\le 0$, $k \\ge {k}$. $k = {k}$ үед $f'$ ганц цэгт тэг болох ч функц өссөөр байна.", f"$f'(x) = {pol([3, 2*p, 0])} + k \\ge 0$ for all $x$ needs $D = {4*p*p} - 12k \\le 0$, so $k \\ge {k}$. At $k = {k}$ the derivative is zero at one point only and the function still increases."),
             ("$f'(x)$ гэсэн квадрат гурван гишүүнт хэзээ ч сөрөг биш байх нөхцөлийг бичээрэй.", "Write the condition for the quadratic $f'(x)$ never to be negative."),
             [f"Eq(discriminant(diff(x**3+({p})*x**2+{k}*x, x), x), 0)", f"discriminant(diff(x**3+({p})*x**2+{k-1}*x, x), x) > 0"])


@B.kind("recall", 3, [("", "1", Q(1, 6), "\\frac{1}{2}"), ("\\sqrt{2}", "sqrt(2)", Q(1, 4), "\\frac{\\sqrt{2}}{2}"), ("\\sqrt{3}", "sqrt(3)", Q(1, 3), "\\frac{\\sqrt{3}}{2}")])
def _(t, s, a, half):
    L = lambda q: "0" if q == 0 else "\\pi" if q == 1 else F("\\pi" if q.p == 1 else f"{q.p}\\pi", q.q)
    J = lambda p, q: f"${L(Q(p))} < x < {L(Q(q))}$"
    f = f"{t}x + 2\\cos x"
    return P(f"$0 \\le x \\le \\pi$ үед $f(x) = {f}$ функц буурах завсрыг олоорой. Давхар тэнцэтгэл бишээр, $<$ тэмдгээр, өнцгийг радианаар бичээрэй.", f"For $0 \\le x \\le \\pi$, find the interval on which $f(x) = {f}$ is decreasing. Write a double inequality with $<$ and the angles in radians.",
             J(a, 1 - a), [(J(0, a), "opposite"), (J(a, 1), "arith", (f"$\\sin x = {half}$ тэгшитгэл энэ хэсэгт хоёр шийдтэй.", f"$\\sin x = {half}$ has two solutions here.")), (J(Q(1, 2), 1), "arith", ("Энд $\\cos x < 0$. Гэвч $f'(x)$-д косинус биш, синус орно.", "Here $\\cos x < 0$. But $f'(x)$ contains the sine, not the cosine."))],
             (f"$f'(x) = {t or 1} - 2\\sin x < 0$ бол $\\sin x > {half}$. $0 \\le x \\le \\pi$ үед {J(a, 1-a)}.", f"$f'(x) = {t or 1} - 2\\sin x < 0$ means $\\sin x > {half}$. For $0 \\le x \\le \\pi$ this is {J(a, 1-a)}."),
             ("$\\cos x$-ийн уламжлал $-\\sin x$.", "The derivative of $\\cos x$ is $-\\sin x$."),
             [f"Eq({s} - 2*sin({S(a)}*pi), 0)", f"Eq({s} - 2*sin({S(1-a)}*pi), 0)", f"{s} - 2*sin(pi/2) < 0"])


SAY = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}
ASN = [("$f$ ба $g$ функц хоёулаа өсдөг бол $f(x) \\cdot g(x)$ үржвэр мөн өснө.", "If $f$ and $g$ are both increasing, then the product $f(x) \\cdot g(x)$ is increasing too.", "s",
        ("$x$ ба $x^3$ хоёр өсдөг ч үржвэр нь $x^4$, энэ нь $x < 0$ үед буурна. Харин $\\sqrt{x}$ ба $x$-ийн үржвэр өснө.", "$x$ and $x^3$ both increase, but their product $x^4$ falls for $x < 0$. For $\\sqrt{x}$ and $x$ the product does rise."), ["diff(x*x**3, x).subs(x, -1) < 0", "diff(x*sqrt(x), x).subs(x, 1) > 0"],
        ("зөвхөн $f(x) = g(x)$ бол", "only if $f(x) = g(x)$"), ("$f(x) = g(x) = x$ үед $x^2$ гарах боловч тэр нь $x < 0$ үед буурна.", "With $f(x) = g(x) = x$ the product is $x^2$, which falls for $x < 0$.")),
       ("Бүх $x$-д $f'(x) > 0$, $g'(x) > 0$ бол $f(x) + g(x)$ нийлбэр өснө.", "If $f'(x) > 0$ and $g'(x) > 0$ for all $x$, then the sum $f(x) + g(x)$ is increasing.", "a",
        ("$(f + g)' = f' + g'$. Хоёр эерэг тооны нийлбэр эерэг.", "$(f + g)' = f' + g'$, and the sum of two positive numbers is positive."), ["diff(x**3+x+2*x, x).subs(x, 0) > 0"],
        ("зөвхөн $x > 0$ үед", "only for $x > 0$"), ("$x$-ийн тэмдэг хамаагүй. Хоёр уламжлалын нийлбэрийг бичээрэй.", "The sign of $x$ does not matter. Write the sum of the two derivatives.")),
       ("Бүх $x$-д $f'(x) > 0$ бол $g(x) = 5 - f(x)$ функц өснө.", "If $f'(x) > 0$ for all $x$, then $g(x) = 5 - f(x)$ is increasing.", "n",
        ("$g'(x) = -f'(x) < 0$ тул $g$ ямагт буурна.", "$g'(x) = -f'(x) < 0$, so $g$ always decreases."), ["diff(5 - (x**3+x), x).subs(x, 1) < 0"],
        ("зөвхөн $f(x) < 5$ бол", "only if $f(x) < 5$"), ("$f(x)$-ийн утга биш, уламжлалын тэмдэг шийднэ.", "The sign of the derivative decides, not the value of $f(x)$."))]


def asn(row, hint):
    mn, en, r, why, chk, w, wfb = row
    fb = {"a": ("Дүгнэлт биелэхгүй байх жишээ хайгаарай.", "Look for an example where it fails."), "s": ("Нэг хоёр жишээ хангалтгүй. Дүгнэлтийн ард ямар ерөнхий шалтгаан байгааг уламжлалаар тайлбарлаарай.", "One or two examples are not enough. Use derivatives to find the general reason."), "n": ("Дүгнэлт биелэх нэг жишээ хайгаарай.", "Look for one example where it holds.")}
    return P(f"Дүгнэлт: «{mn}» Энэ ямар үед үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгээр хариулаарай.",
             f"Claim: “{en}” When is this true? Answer with one of the words “always”, “sometimes”, “never”.",
             SAY[r], [(SAY[k], "example", fb[k]) for k in "asn" if k != r] + [(w, "example", wfb)], why, hint, chk)


@B.kind("explain", 3, [0, 1, 2])
def _(i):
    return asn(ASN[i], ("Уламжлалыг нь бичээд тэмдгийг шалгаарай.", "Write the derivative and check its sign."))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Максимум ба минимум", "Maxima and minima"),
         ("Сэжигтэй цэг нь $f'(x) = 0$ байх цэг. Тэмдэг солигдож байна уу гэдгийг шалгана.", "A critical point is where $f'(x) = 0$. Check whether the sign changes there."),
         ("Сэжигтэй цэгийг ангилах, битүү завсар дээрх хамгийн их ба бага утгыг олох.", "Classify critical points and find the greatest and least values on a closed interval."),
         ("Нэмэхээс хасах бол максимум, хасахаас нэмэх бол минимум.", "Plus to minus is a maximum, minus to plus is a minimum."))


@C.kind("direct", 1, [([1, -3, -9, 4], -1, 3), ([-1, 6, 0, -10], 4, 0), ([2, -9, 12, 1], 1, 2)])
def _(c, a, b):
    fa, fb = at(c, a), at(c, b)
    return P(f"$f(x) = {pol(c)}$ функцийн локал максимумын утгыг олоорой.", f"Find the value of the local maximum of $f(x) = {pol(c)}$.",
             n(fa), [(n(a), "x-not-value"), (n(fb), "max-min"), (n(0), "arith", ("Энэ нь $f'$-ийн утга. $x$-ийг $f$ өөрт нь орлуулна.", "That is the value of $f'$. Put $x$ into $f$ itself."))],
             (f"$f'(x) = {pol(dc(c))} = 0$ бол $x = {min(a, b)}$, $x = {max(a, b)}$. $x = {a}$ дээр $f'$ нэмэхээс хасах болно. $f({a}) = {rat(fa)}$.", f"$f'(x) = {pol(dc(c))} = 0$ at $x = {min(a, b)}$ and $x = {max(a, b)}$. At $x = {a}$ the derivative changes from plus to minus. $f({a}) = {rat(fa)}$."),
             ("$f'(x) = 0$ тэгшитгэлийг бодоод тэмдгийн хүснэгт хийгээрэй.", "Solve $f'(x) = 0$ and make a sign chart."),
             [f"Eq({dst(c)}.subs(x, {a}), 0)", f"diff({pe(c)}, x, 2).subs(x, {a}) < 0", f"Eq(({pe(c)}).subs(x, {a}), {S(fa)})"])


@C.kind("stripped-drill", 2, [("(x + 3)(x - 1)^2(x - 4)", "(x+3)*(x-1)**2*(x-4)", 4, -3, 1), ("x^2(x + 2)(x - 5)", "x**2*(x+2)*(x-5)", 5, -2, 0), ("(2 - x)(x + 4)^2(x - 7)", "(2-x)*(x+4)**2*(x-7)", 2, 7, -4)])
def _(f, s, r, w, d):
    return P(f"$f'(x) = {f}$. $f$ функц локал минимумтай байх $x$-ийг олоорой.", f"$f'(x) = {f}$. Find the $x$ at which $f$ has a local minimum.",
             xs(r), [(xs(w), "max-min"), (xs(d), "no-change"), (xs(*sorted((r, d))), "no-change", (f"$x = {d}$ дээр $f'$ тэг болох ч тэмдгээ солихгүй.", f"At $x = {d}$ the derivative is zero but does not change sign."))],
             (f"$x = {d}$ дээр квадрат үржигдэхүүн тэг болох тул тэмдэг солигдохгүй. $x = {w}$ дээр нэмэхээс хасах, $x = {r}$ дээр хасахаас нэмэх болно.", f"At $x = {d}$ the squared factor is zero, so the sign does not change. At $x = {w}$ it goes from plus to minus and at $x = {r}$ from minus to plus."),
             ("Гурван сэжигтэй цэг бүрийн хоёр талд $f'$-ийн тэмдгийг олоорой.", "Find the sign of $f'$ on both sides of each of the three critical points."),
             [f"({s}).subs(x, {S(r - Q(1, 2))}) < 0", f"({s}).subs(x, {S(r + Q(1, 2))}) > 0", f"({s}).subs(x, {S(w - Q(1, 2))}) > 0", f"({s}).subs(x, {S(d - Q(1, 2))})*({s}).subs(x, {S(d + Q(1, 2))}) > 0"])


GP = [([Q(-1, 3), Q(4, 3), Q(5, 3)], 5, [(2, "top"), (0, "a"), (6, "b")], [(1, 1), (Q(11, 2), -1)],
       ("$0 < x < 5$ үед $f'(x) > 0$, $5 < x < 6$ үед $f'(x) < 0$. $f$ эхлээд өсөж, дараа нь буурна.", "$f'(x) > 0$ for $0 < x < 5$ and $f'(x) < 0$ for $5 < x < 6$. So $f$ first rises and then falls.")),
      ([Q(1, 3), -2, 0], 0, [(6, "b"), (3, "low"), (1, "c")], [(1, -1), (3, -1), (5, -1)],
       ("$0 < x < 6$ үед $f'(x) < 0$ тул $f$ бүх завсарт буурна. Хамгийн их утга зүүн үзүүрт байна.", "$f'(x) < 0$ for $0 < x < 6$, so $f$ falls all the way. The greatest value is at the left end.")),
      ([Q(-1, 3), 2, 1], 6, [(3, "top"), (0, "a"), (5, "c")], [(1, 1), (3, 1), (6, 1)],
       ("$0 < x < 6$ үед $f'(x) > 0$ тул $f$ бүх завсарт өснө. Хамгийн их утга баруун үзүүрт байна.", "$f'(x) > 0$ for $0 < x < 6$, so $f$ rises all the way. The greatest value is at the right end."))]


@C.kind("figure", 2, [0, 1, 2])
def _(i):
    c, r, w, sg_, why = GP[i]
    fb = {"top": ("$f'$-ийн графикийн оройг авчээ. Бодлого $f$-ийн тухай асуусан.", "That is the top of the graph of $f'$. The question is about $f$."),
          "low": ("$f'$-ийн графикийн доод цэгийг авчээ. Бодлого $f$-ийн тухай асуусан.", "That is the lowest point of the graph of $f'$. The question is about $f$."),
          "a": ("Энэ үзүүрийн дараа $f'$ эерэг тул $f$ өснө.", "After this end $f'$ is positive, so $f$ rises."),
          "b": ("Энэ үзүүрийн өмнө $f'$ сөрөг тул $f$ буурч байна.", "Before this end $f'$ is negative, so $f$ is falling."),
          "c": ("Энэ цэгт $f'$ тэмдгээ солихгүй.", "$f'$ does not change sign at this point.")}
    return P("Зурагт $y = f'(x)$ уламжлалын график байна. $f(x)$ функц $0 \\le x \\le 6$ завсарт хамгийн их утгаа $x$-ийн ямар утганд авах вэ?", "The figure shows the graph of the derivative $y = f'(x)$. At which $x$ does the function $f(x)$ take its greatest value on $0 \\le x \\le 6$?",
             xs(r), [(xs(v), "max-min", fb[k]) for v, k in w], why,
             ("$f'$-ийн график $x$ тэнхлэгийн дээр байвал $f$ өснө.", "Where the graph of $f'$ is above the $x$-axis, $f$ rises."),
             [f"({pe(c)}).subs(x, {S(v)}) {'>' if s > 0 else '<'} 0" for v, s in sg_],
             fig=plane(x=(-1, 7), y=(-4, 5), paths=curve(fc(c), (0, 6), (-4, 5)), points=[(0, float(at(c, 0))), (6, float(at(c, 6)))]))


@C.kind("explain", 2, [("(x - 1)^n", "(x-1)**4", 1, 10, 0), ("-(x + 2)^n", "-(x+2)**4", -2, 12, 1), ("(x - 3)^n", "(x-3)**4", 3, 20, 0)])
def _(f, s, a, N, mx):
    w = [("минимум", "minimum"), ("максимум", "maximum")][mx]
    e = N // 2
    return P(f"$n$ нь $2$-оос ${N}$ хүртэлх натурал тоо. $f(x) = {f}$ функц $x = {a}$ дээр локал {w[0]}тай байх $n$ хэд байгаа вэ?", f"$n$ is a whole number from $2$ to ${N}$. For how many values of $n$ does $f(x) = {f}$ have a local {w[1]} at $x = {a}$?",
             n(e), [(n(N - 1), "no-change", (f"$x = {a}$ дээр $f'$ бүх $n$-д тэг болно. Гэвч $n$ сондгой үед тэмдэг солигдохгүй.", f"At $x = {a}$ the derivative is zero for every $n$. But for odd $n$ its sign does not change.")), (n(e - 1), "arith", (f"${N}$ нь өөрөө тэгш тоо. Түүнийг ч тоолно.", f"${N}$ is even itself. It counts too.")), (n(1), "arith", ("Зөвхөн парабол биш. $n = 4$ тохиолдлыг шалгаарай.", "It is not only the parabola. Try $n = 4$."))],
             (f"$x = {a}$ дээр $f'$ тэг. $f'$-д хаалт $n - 1$ зэрэгтэй орох тул $n - 1$ сондгой, өөрөөр хэлбэл $n$ тэгш үед л тэмдэг солигдоно. $2$-оос ${N}$ хүртэл ${e}$ тэгш тоо байна.", f"$f'$ is zero at $x = {a}$. In $f'$ the bracket has power $n - 1$, so the sign changes only when $n - 1$ is odd, that is, when $n$ is even. There are ${e}$ even numbers from $2$ to ${N}$."),
             ("$n = 2$ ба $n = 3$ тохиолдлыг жишээрэй.", "Compare $n = 2$ with $n = 3$."),
             [f"Eq({len([q for q in range(2, N+1) if q % 2 == 0])}, {e})", f"diff({s}, x).subs(x, {a+1}) {'<' if mx else '>'} 0", f"diff({s}, x).subs(x, {a-1}) {'>' if mx else '<'} 0"])


@C.kind("multi-step", 2, [([1, -6, 9, 0], 2, 5), ([1, 0, -12, 0], -3, 3), ([2, -3, -12, 5], 0, 3)])
def _(c, a, b):
    cr = sorted(int(t) for t in sp.solve(pe(dc(c)), x))
    ins = [t for t in cr if a < t < b]
    V = [at(c, t) for t in [a, *ins, b]]
    J = lambda p, q: f"${rat(p)} \\le y \\le {rat(q)}$"
    al = sorted(at(c, t) for t in cr)
    en = sorted((V[0], V[-1]))
    tx = [", ".join(f"$x = {t}$" for t in ins), ", ".join(f"$y({t}) = {rat(at(c, t))}$" for t in [a, *ins, b])]
    vals = ", ".join(f"({pe(c)}).subs(x, {t})" for t in [a, *ins, b])
    return P(f"$y = {pol(c)}$ функц ${a} \\le x \\le {b}$ завсарт авах утгын мужийг давхар тэнцэтгэл бишээр бичээрэй.", f"Write the range of $y = {pol(c)}$ on the interval ${a} \\le x \\le {b}$ as a double inequality.",
             J(min(V), max(V)), [(J(*al), "ends", ("Зөвхөн $f'(x) = 0$ байх цэгүүдийг авчээ. Завсарт орох эсэхийг нь шалгаж, хоёр үзүүрийн утгыг нэмж жишнэ.", "Only the solutions of $f'(x) = 0$ were used. Check that they lie in the interval, and compare the values at the two ends too.")),
                                 (J(*en), "ends", ("Зөвхөн хоёр үзүүрийг шалгажээ. Дотор нь сэжигтэй цэг байна.", "Only the two ends were checked. There is a critical point inside.")), (J(a, b), "x-not-value", ("Энэ бол $x$-ийн завсар.", "That is the interval of $x$.")),
                                 (J(al[0], en[1]), "ends", ("Жиших утгуудын нэгийг орхижээ. Хоёр үзүүр ба завсар дахь бүх сэжигтэй цэгийг шалгаарай.", "One of the values to compare is missing. Check both ends and every critical point inside."))],
             (f"$y' = {pol(dc(c))}$. Завсар дахь сэжигтэй цэг: {tx[0]}. Утгууд: {tx[1]}.", f"$y' = {pol(dc(c))}$. Critical points inside: {tx[0]}. Values: {tx[1]}."),
             ("Завсар дотор байгаа сэжигтэй цэг ба хоёр үзүүрийн утгыг жишээрэй.", "Compare the values at the critical points inside and at both ends."),
             [f"Eq(Min({vals}), {S(min(V))})", f"Eq(Max({vals}), {S(max(V))})"] + [f"Eq({dst(c)}.subs(x, {t}), 0)" for t in ins])


@C.kind("reverse", 2, [(2, -1, 0), (4, -20, 0), (-2, 7, 1)])
def _(p, q, mx):
    a = Q(-3 * p, 2)
    b = q - p ** 3 - a * p * p
    w = [("минимумын", "minimum"), ("максимумын", "maximum")][mx]
    e1, e2 = f"f'({p}) = {3*p*p} {pm(p)} {2*abs(p)}a = 0", f"f({p}) = {p**3} {pm(a)} {rat(abs(a*p*p))} + b = {q}"
    return P(f"$f(x) = x^3 + ax^2 + b$ функцийн локал {w[0]} цэг нь ${pt(p, q)}$. $a$ ба $b$-г олоорой.", f"The function $f(x) = x^3 + ax^2 + b$ has its local {w[1]} at the point ${pt(p, q)}$. Find $a$ and $b$.",
             ab_(a, b), [(ab_(-a, q - p ** 3 + a * p * p), "sign", ("$f'(x) = 0$ нөхцөлөөс $a$-г олоход тэмдэг алджээ.", "A sign was lost when finding $a$ from $f'(x) = 0$.")), (ab_(a, q), "arith", (f"$b = f(0)$. Харин ${q}$ бол $f({p})$.", f"$b$ is $f(0)$, while ${q}$ is $f({p})$.")), (ab_(a, -b), "sign")],
             (f"${e1}$, $a = {rat(a)}$. ${e2}$, $b = {rat(b)}$.", f"${e1}$, so $a = {rat(a)}$. ${e2}$, so $b = {rat(b)}$."),
             ("Хоёр нөхцөл байна: цэг график дээр орших, тэр цэгт $f' = 0$ байх.", "There are two conditions: the point is on the graph, and $f' = 0$ there."),
             [f"Eq(diff(x**3+({S(a)})*x**2, x).subs(x, {p}), 0)", f"Eq(({p})**3+({S(a)})*({p})**2+({S(b)}), {q})", f"diff(x**3+({S(a)})*x**2, x, 2).subs(x, {p}) {'<' if mx else '>'} 0"])


NOTBOTH = ("Синус ба косинус нэгэн зэрэг $1$ болохгүй.", "The sine and the cosine are not both $1$ at the same time.")
ENDV = ("Энэ нь завсрын үзүүр дээрх утга. Дотор нь илүү их утга бий.", "That is the value at an end. There is a greater one inside.")
TR = [("2\\sin x + \\cos 2x", "2*sin(x)+cos(2*x)", "2\\cos x - 2\\sin 2x = 2\\cos x(1 - 2\\sin x)", "pi/6", "\\frac{\\pi}{6}", "\\frac{3}{2}", "3/2", "1", "3"),
      ("2\\cos x + \\sin 2x", "2*cos(x)+sin(2*x)", "-2\\sin x + 2\\cos 2x = -2(2\\sin x - 1)(\\sin x + 1)", "pi/6", "\\frac{\\pi}{6}", "\\frac{3\\sqrt{3}}{2}", "3*sqrt(3)/2", "2", "3"),
      ("\\sqrt{3}\\sin x + \\cos x", "sqrt(3)*sin(x)+cos(x)", "\\sqrt{3}\\cos x - \\sin x", "pi/3", "\\frac{\\pi}{3}", "2", "2", "\\sqrt{3}", "\\sqrt{3} + 1")]


@C.kind("recall", 3, [0, 1, 2])
def _(i):
    f, s, d, a, al, r, rs, e, t = TR[i]
    both = NOTBOTH if i != 0 else ("Хоёр нэмэгдэхүүн хамгийн их утгаа нэгэн зэрэг авахгүй.", "The two terms do not reach their greatest values at the same time.")
    return P(f"$f(x) = {f}$ функцийн $0 \\le x \\le \\frac{{\\pi}}{{2}}$ завсар дээрх хамгийн их утгыг олоорой. Яг утгыг бичээрэй.", f"Find the greatest value of $f(x) = {f}$ on $0 \\le x \\le \\frac{{\\pi}}{{2}}$. Give the exact value.",
             f"${r}$", [(f"${e}$", "ends", ENDV), (f"${t}$", "arith", both), (f"${al}$", "x-not-value")],
             (f"$f'(x) = {d} = 0$ бол завсар дотор $x = {al}$. $f\\left({al}\\right) = {r}$. Энэ нь хоёр үзүүрийн утгаас их.", f"$f'(x) = {d} = 0$ inside the interval at $x = {al}$. $f\\left({al}\\right) = {r}$, which is greater than the values at both ends."),
             ("Уламжлалыг тэгтэй тэнцүүлээд нэг тригонометр функцээр илэрхийлээрэй.", "Set the derivative to zero and write it with one trigonometric function."),
             [f"Eq(simplify(diff({s}, x).subs(x, {a})), 0)", f"Eq(simplify(({s}).subs(x, {a})), {rs})", f"({s}).subs(x, 0) < {rs}", f"({s}).subs(x, pi/2) < {rs}"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хотгор, гүдгэр, нугаралтын цэг", "Concavity and inflection"),
         ("$f''(x) > 0$ бол хотгор ($\\cup$), $f''(x) < 0$ бол гүдгэр ($\\cap$).", "$f''(x) > 0$ is concave up ($\\cup$), $f''(x) < 0$ is concave down ($\\cap$)."),
         ("II эрэмбийн уламжлалаар графикийн тахийлтыг судлах, экстремумыг ангилах.", "Use the second derivative to study how a graph bends and to classify extrema."),
         ("Нугаралтын цэгт $f''$ тэмдгээ солино.", "At an inflection point $f''$ changes sign."))


@D.kind("direct", 1, [(1, -6, 0, 5), (-1, 3, 4, 0), (2, 12, 0, -7)])
def _(*c):
    c = list(c)
    a = -Q(c[1], 3 * c[0])
    f = at(c, a)
    d2 = dc(dc(c))
    T = lambda u, v: f"${pt(u, v)}$"
    return P(f"$y = {pol(c)}$ муруйн нугаралтын цэгийн координатыг олоорой.", f"Find the coordinates of the inflection point of $y = {pol(c)}$.",
             T(a, f), [(T(a, 0), "arith", ("$y$-ийн оронд $y''$-ийн утгыг бичжээ. $x$-ийг функц өөрт нь орлуулна.", "The value of $y''$ was written for $y$. Put $x$ into the function itself.")), (T(-a, at(c, -a)), "sign"), (T(a, at(dc(c), a)), "arith", ("$x$-ийг $y'$-д орлуулжээ. Функц өөрт нь орлуулах ёстой.", "$x$ was put into $y'$ instead of the function itself."))],
             (f"$y' = {pol(dc(c))}$, $y'' = {pol(d2)}$. $x = {rat(a)}$ дээр $y''$ тэмдгээ солино. $y({rat(a)}) = {rat(f)}$.", f"$y' = {pol(dc(c))}$, $y'' = {pol(d2)}$. At $x = {rat(a)}$ the sign of $y''$ changes. $y({rat(a)}) = {rat(f)}$."),
             ("Хоёр удаа дифференциалчилж, $y''$ хаана тэмдгээ солихыг олоорой.", "Differentiate twice and find where $y''$ changes sign."),
             [f"Eq(diff({pe(c)}, x, 2).subs(x, {S(a)}), 0)", f"Ne(diff({pe(c)}, x, 3), 0)", f"Eq(({pe(c)}).subs(x, {S(a)}), {S(f)})"])


@D.kind("figure", 2, [([-2, 1, 4, 6], [0, 3, 0, -1], [5, -1, -2, -3], 1, 4), ([-1, 2, 3, 5], [0, -3, -2, 0], [-4, 0, 1, 2], 0, 5), ([-3, 0, 2, 6], [4, 0, -5, 0], [-6, -2, 0, 3], 1, 0)])
def _(X_, d1, d2, mx, r):
    w = [("минимум", "minimum"), ("максимум", "maximum")][mx]
    t = table(["$x$", *map(n, X_)], [["$f'(x)$", *map(n, d1)], ["$f''(x)$", *map(n, d2)]])

    def fb(v):
        if d1[X_.index(v)] == 0:
            return "max-min", ("Энд $f'(x) = 0$ боловч $f''$-ийн тэмдэг эсрэг байна.", "Here $f'(x) = 0$, but $f''$ has the opposite sign.")
        return "arith", ("Энд $f'(x) \\ne 0$ тул экстремум байхгүй.", "Here $f'(x) \\ne 0$, so there is no extremum.")
    j = X_.index(r)
    return P(f"Хүснэгтэд $f$ функцийн I ба II эрэмбийн уламжлалын утгыг өгчээ. Хүснэгт дэх $x$-ийн ямар утганд $f$ локал {w[0]}тай вэ?{t}", f"The table gives values of the first and second derivatives of $f$. At what $x$ in the table does $f$ have a local {w[1]}?{t}",
             xs(r), [(xs(v), *fb(v)) for v in X_ if v != r],
             (f"$f'({r}) = 0$, $f''({r}) = {d2[j]} {'<' if mx else '>'} 0$ тул $x = {r}$ дээр локал {w[0]}.", f"$f'({r}) = 0$ and $f''({r}) = {d2[j]} {'<' if mx else '>'} 0$, so there is a local {w[1]} at $x = {r}$."),
             ("Эхлээд $f'(x) = 0$ байх баганыг олоорой.", "First find the columns with $f'(x) = 0$."),
             [f"Eq({d1[j]}, 0)", f"{d2[j]} {'<' if mx else '>'} 0", f"Eq({len([i for i in range(4) if d1[i] == 0 and (d2[i] < 0) == bool(mx)])}, 1)"])


SH = [([Q(1, 8), 0, Q(-3, 2), 0], {"A": -4, "B": -1, "C": 1, "D": 4}, ">", "<", "A"),
      ([Q(-1, 8), 0, Q(3, 2), 0], {"A": 1, "B": -4, "C": 4, "D": -1}, "<", ">", "B"),
      ([Q(1, 8), Q(-3, 8), Q(-9, 8), Q(11, 8)], {"A": 5, "B": 2, "C": 0, "D": -2}, "<", "<", "C")]


@D.kind("figure", 2, [0, 1, 2])
def _(i):
    c, p, s1, s2, r = SH[i]
    d1, d2 = pe(dc(c)), pe(dc(dc(c)))
    good = lambda L: ((d1.subs(x, p[L]) > 0) == (s1 == ">"), (d2.subs(x, p[L]) > 0) == (s2 == ">"))
    assert [L for L in p if all(good(L))] == [r] and all(d1.subs(x, v) != 0 and d2.subs(x, v) != 0 for v in p.values())

    def fb(L):
        a, b = good(L)
        return ("Тахийлт нь тохирох ч өсөх, буурах нь эсрэг байна.", "The bend is right, but rising and falling are the wrong way round.") if b else ("Өсөх, буурах нь тохирох ч тахийлт нь эсрэг байна.", "Rising and falling are right, but it bends the other way.") if a else ("Хоёр нөхцөл хоёулаа биелэхгүй байна.", "Neither condition holds here.")
    return P(f"Зурагт $y = f(x)$ график ба дөрвөн цэг байна. $f'(x) {s1} 0$ ба $f''(x) {s2} 0$ хоёулаа биелэх цэгийн үсгийг бичээрэй.", f"The figure shows the graph of $y = f(x)$ and four points. Write the letter of the point where both $f'(x) {s1} 0$ and $f''(x) {s2} 0$.",
             f"${r}$", [(f"${L}$", "arith", fb(L)) for L in p if L != r],
             (f"$f' {s1} 0$ бол график {'өснө' if s1 == '>' else 'буурна'}, $f'' {s2} 0$ бол {'хотгор' if s2 == '>' else 'гүдгэр'}. Хоёулаа биелэх цэг ${r}$.", f"$f' {s1} 0$ means {'rising' if s1 == '>' else 'falling'} and $f'' {s2} 0$ means concave {'up' if s2 == '>' else 'down'}. Both hold at ${r}$."),
             ("Цэг бүрт график өсөж байна уу, аль тийш тахийж байна вэ?", "At each point: does the graph rise or fall, and which way does it bend?"),
             [f"{dst(c)}.subs(x, {p[r]}) {s1} 0", f"diff({pe(c)}, x, 2).subs(x, {p[r]}) {s2} 0"],
             fig=plane(paths=curve(fc(c), (-6, 6), (-6, 6)), points=[(v, float(at(c, v)), L) for L, v in p.items()]))


@D.kind("direct", 2, [([1, 0, -6, 0, 0], -1, 1), ([1, -4, 0, 5, 0], 0, 2), ([1, 4, -18, 0, 0], -3, 1)])
def _(c, p, q):
    d2 = dc(dc(c))
    return P(f"$f(x) = {pol(c)}$ функцийн график гүдгэр ($\\cap$) байх завсрыг давхар тэнцэтгэл бишээр, $<$ тэмдгээр бичээрэй.", f"Find the interval on which the graph of $f(x) = {pol(c)}$ is concave down ($\\cap$). Write a double inequality with $<$.",
             I(p, q), [(f"$x < {p},\\ x > {q}$", "opposite", ("Энд $f''(x) > 0$ тул график хотгор.", "Here $f''(x) > 0$, so the graph is concave up.")), (f"$x > {p}$", "arith", (f"$x = {q}$ дээр $f''$ бас тэмдгээ солино.", f"$f''$ changes sign at $x = {q}$ too.")), (f"$x < {q}$", "arith", (f"$x = {p}$ дээр $f''$ бас тэмдгээ солино.", f"$f''$ changes sign at $x = {p}$ too."))],
             (f"$f''(x) = {pol(d2)} = 12{fac(p, q)}$. ${p} < x < {q}$ үед сөрөг.", f"$f''(x) = {pol(d2)} = 12{fac(p, q)}$. It is negative for ${p} < x < {q}$."),
             ("$f''(x) < 0$ тэнцэтгэл бишийг бодоорой.", "Solve $f''(x) < 0$."),
             [f"Eq(expand(diff({pe(c)}, x, 2) - 12*(x-({p}))*(x-({q}))), 0)"])


@D.kind("compare", 3, [(1, 1, 2, 3, "1.2"), (-1, 4, 5, 2, "4.1"), (1, 3, 7, -4, "2.9")])
def _(s, a, f, m, b):
    d = Q(b) - a
    v = f + m * d
    r = lambda t, u: f"$f({b}) {'>' if t > 0 else '<'} {dec(Q(u))}$"
    w = ("хотгор", "дээр", "up", "above") if s > 0 else ("гүдгэр", "доор", "down", "below")
    ds = f"({dec(d)})" if d < 0 else dec(d)
    return P(f"Бүх $x$-д $f''(x) {'>' if s > 0 else '<'} 0$. Мөн $f({a}) = {f}$, $f'({a}) = {m}$. $x = {a}$ цэг дээрх шүргэгчийн $x = {b}$ үеийн утгыг олоод, $f({b})$-г түүнтэй тэнцэтгэл бишээр жишээрэй.".replace(f"$f({b})$-г түүнтэй", f"$f({b})$ утгыг түүнтэй"), f"For every $x$, $f''(x) {'>' if s > 0 else '<'} 0$. Also $f({a}) = {f}$ and $f'({a}) = {m}$. Take the tangent at $x = {a}$, find its value at $x = {b}$, and compare $f({b})$ with that number by an inequality.",
             r(s, v), [(r(-s, v), "opposite", (f"{w[0].capitalize()} график шүргэгчийнхээ {w[1]} оршино.", f"A graph that is concave {w[2]} lies {w[3]} its tangents.")),
                       (r(s, f), "arith", (f"${f}$ бол $x = {a}$ үеийн утга. Бодлого шүргэгчийн $x = {b}$ үеийн утгатай жиших гэсэн.", f"${f}$ is the value at $x = {a}$. The task is to compare with the tangent's value at $x = {b}$.")), (r(s, f + m), "arith", (f"Шүргэгчийн $x = {b}$ үеийн утга ${f+m}$ биш. $x$-ийн өөрчлөлт $1$ биш, ${dec(d)}$.", f"The tangent's value at $x = {b}$ is not ${f+m}$. The change in $x$ is not $1$ but ${dec(d)}$."))],
             (f"Шүргэгч дээр ${f} + {par(m)} \\cdot {ds} = {dec(v)}$. График {w[0]} тул шүргэгчийн {w[1]} байна.", f"On the tangent the value is ${f} + {par(m)} \\cdot {ds} = {dec(v)}$. The graph is concave {w[2]}, so it lies {w[3]} the tangent."),
             (f"$y = {'' if s > 0 else '-'}x^2$ ба түүний аль нэг шүргэгчийг төсөөлөөрэй.", f"Picture $y = {'' if s > 0 else '-'}x^2$ and one of its tangents."),
             [f"Eq({f}+({m})*({S(d)}), {S(v)})", f"({s}*(x-{a})**2+({m})*(x-{a})+{f}).subs(x, {S(Q(b))}) {'>' if s > 0 else '<'} {S(v)}"])


@D.kind("reverse", 3, [([1, -3, -9, 2], -1, 3), ([1, -3, 0, 5], 0, 2), ([1, 3, -9, -2], -3, 1)])
def _(c, p, q):
    A_, B_ = at(c, p), at(c, q)
    m, k = Q(p + q, 2), (A_ + B_) / 2
    assert at(c, m) == k
    T = lambda u, v: f"${pt(u, v)}$"
    return P(f"$f(x) = x^3 + ax^2 + bx + c$ функцийн локал максимумын цэг ${pt(p, A_)}$, локал минимумын цэг ${pt(q, B_)}$. Нугаралтын цэгийн координатыг олоорой.", f"The function $f(x) = x^3 + ax^2 + bx + c$ has its local maximum at ${pt(p, A_)}$ and its local minimum at ${pt(q, B_)}$. Find the coordinates of its inflection point.",
             T(m, k), [(T(m, 0), "arith", ("Нугаралтын цэг $x$ тэнхлэг дээр байх албагүй.", "The inflection point need not lie on the $x$-axis.")), (T(m, B_), "arith", ("$x$ зөв. Харин $y$ нь минимумын утга биш.", "The $x$ is right, but $y$ is not the value of the minimum.")), (T(Q(q - p, 2), (A_ - B_) / 2), "sign", ("Координатуудыг хасаж хагасалжээ. Дундаж олохдоо нэмнэ.", "The coordinates were subtracted before halving. For the middle they are added."))],
             (f"$f'$ парабол ${p}$ ба ${q}$ дээр тэг тул $f''$ яг голд нь, $x = {rat(m)}$ дээр тэг. $f'(x) = 3{fac(p, q)}$ тул $f(x) = {pol(c)}$, $f({rat(m)}) = {rat(k)}$. Энэ нь хоёр экстремум цэгийн дундаж цэг.",
              f"$f'$ is a parabola with zeros ${p}$ and ${q}$, so $f''$ is zero exactly in the middle, at $x = {rat(m)}$. $f'(x) = 3{fac(p, q)}$ gives $f(x) = {pol(c)}$ and $f({rat(m)}) = {rat(k)}$. It is the midpoint of the two extremum points."),
             ("$f'$ нь парабол. $f''$ параболын оройд тэг болно.", "$f'$ is a parabola, and $f''$ is zero at its vertex."),
             [f"Eq(diff({pe(c)}, x, 2).subs(x, {S(m)}), 0)", f"Eq(({pe(c)}).subs(x, {S(m)}), {S(k)})", f"Eq({dst(c)}.subs(x, {p}), 0)", f"Eq({dst(c)}.subs(x, {q}), 0)"])


@D.kind("modelling", 2, [(12, 0), (30, 0), (18, 5)])
def _(b, c):
    t = b // 3
    f = f"{b}t^2 {f'+ {c}t ' if c else ''}- t^3"
    hi = 2 * t
    late = ("Энэ үед хүний тоо хамгийн их, харин нэмэгдэх хурд хамгийн их биш.", "The number of people is greatest then, but not its rate of growth.") if not c else ("Энэ нь судалж буй хугацааны төгсгөл. Нэмэгдэх хурд энд хамгийн их биш.", "That is the end of the period. The rate of growth is not greatest there.")
    e = f"{b}*x**2+{c}*x-x**3"
    return P(f"Сургуулийн шинэ сайтад бүртгүүлсэн хүний тоо $t$ хоногийн дараа $N(t) = {f}$ байв ($0 \\le t \\le {hi}$). Хэдэн хоногийн дараа хүний тоо хамгийн хурдан нэмэгдэж байсан бэ?", f"The number of people registered on a school's new site after $t$ days was $N(t) = {f}$ for $0 \\le t \\le {hi}$. After how many days was the number growing fastest?",
             n(t), [(n(hi), "arith", late), (n(2 * t * b - 3 * t * t + c), "arith", ("Энэ нь хамгийн их хурд. Бодлого хэдэн хоногийн дараа гэж асуусан.", "That is the greatest rate. The question asks after how many days.")), (n(b), "arith", ("$t^3$-ийн II эрэмбийн уламжлал $6t$.", "The second derivative of $t^3$ is $6t$."))],
             (f"Нэмэгдэх хурд $N'(t) = {pol([-3, 2*b, c], 't')}$. $N''(t) = {2*b} - 6t = 0$, $t = {t}$. Үүнээс өмнө $N'' > 0$, дараа нь $N'' < 0$ тул хурд энд хамгийн их.", f"The rate is $N'(t) = {pol([-3, 2*b, c], 't')}$. $N''(t) = {2*b} - 6t = 0$ at $t = {t}$. Before it $N'' > 0$ and after it $N'' < 0$, so the rate is greatest there."),
             ("$N(t)$-ийн биш, $N'(t)$-ийн хамгийн их утгыг хайна.", "Look for the greatest value of $N'(t)$, not of $N(t)$."),
             [f"Eq(diff({e}, x, 2).subs(x, {t}), 0)", f"diff({e}, x).subs(x, {t}) > diff({e}, x).subs(x, {hi})", f"diff({e}, x).subs(x, {t}) > diff({e}, x).subs(x, 0)"])


@D.kind("reverse", 3, [(6, 4), (24, 8), (Q(3, 2), 2)])
def _(c, a):
    c = Q(c)
    return P(f"$f(x) = x^4 + ax^3 + {rat(c)}x^2$. Бүх $x$-д $f''(x) \\ge 0$ байх $a$-гийн хамгийн их утгыг олоорой.", f"$f(x) = x^4 + ax^3 + {rat(c)}x^2$. Find the greatest $a$ for which $f''(x) \\ge 0$ for every $x$.",
             n(a), [(n(a * a), "not-rooted"), (n(Q(a, 2)), "arith", ("Дискриминантын томьёон дахь $4$ гэсэн үржигдэхүүнийг орхижээ.", "The factor $4$ in the discriminant was left out.")), (n(-a), "sign", ("Энэ нь боломжтой хамгийн бага утга.", "That is the least possible value."))],
             (f"$f''(x) = 12x^2 + 6ax + {rat(2*c)}$. $D = 36a^2 - {rat(96*c)} \\le 0$, $a^2 \\le {a*a}$, ${-a} \\le a \\le {a}$. Хамгийн их нь ${a}$.", f"$f''(x) = 12x^2 + 6ax + {rat(2*c)}$. $D = 36a^2 - {rat(96*c)} \\le 0$, $a^2 \\le {a*a}$, ${-a} \\le a \\le {a}$. The greatest is ${a}$."),
             ("$f''(x)$ бол квадрат гурван гишүүнт. Дискриминантын нөхцөлийг бичээрэй.", "$f''(x)$ is a quadratic. Write the condition on its discriminant."),
             [f"Eq(discriminant(diff(x**4+{a}*x**3+{S(c)}*x**2, x, 2), x), 0)", f"discriminant(diff(x**4+{a+1}*x**3+{S(c)}*x**2, x, 2), x) > 0"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Графикийг тоймлон зурах ба унших", "Sketching and reading curves"),
         ("Экстремум, үзүүрийн төлөв, огтлолцох цэгийг нэг зурагт нэгтгэнэ.", "Bring extrema, end behaviour and intercepts together in one picture."),
         ("Уламжлалаар графикийн дүр төрхийг тогтоож, шийдийн тоо ба хамгийн бага утгыг олох.", "Use derivatives to find the shape of a graph, count solutions and find least values."),
         ("Эхлээд экстремумын утгыг олж, тойм зураг зурна.", "Find the extreme values first and make a rough sketch."))

CRIT = ("Энэ функцийн сэжигтэй цэгүүд өөр газар байна. $y' = 0$ гэж шалгаарай.", "The critical points of that function are elsewhere. Check with $y' = 0$.")
CONST = ("Сул гишүүн нь график $y$ тэнхлэгийг огтлох утга.", "The constant is where the graph meets the $y$-axis.")


@E.kind("figure", 2, [([1, -3, 0, 2], [([1, 3, 0, 2], CRIT), ([1, -3, 0, -2], CONST), ([1, -3, 0, 0], CONST)], [(0, 2), (2, -2)]), ([1, 0, -3, 1], [([1, 0, 3, 1], ("Энэ функц экстремумгүй: $y' = 3x^2 + 3 > 0$.", "That function has no extremum: $y' = 3x^2 + 3 > 0$.")), ([1, 0, -1, 1], CRIT), ([1, 0, -3, 0], CONST)], [(-1, 3), (1, -1)]), ([1, 3, 0, -1], [([1, -3, 0, -1], CRIT), ([1, 3, 0, 1], CONST), ([1, 3, 0, 3], CONST)], [(-2, 3), (0, -1)])])
def _(c, w, e):
    return P("Зурагт $y = x^3 + ax^2 + bx + c$ функцийн график ба түүний хоёр экстремум цэг байна. Функцийн томьёог бичээрэй.", "The figure shows the graph of $y = x^3 + ax^2 + bx + c$ and its two extremum points. Write the formula of the function.",
             f"$y = {pol(c)}$", [(f"$y = {pol(q)}$", "arith", fb) for q, fb in w],
             (f"$y' = 3x^2 + 2ax + b$ нь $x = {e[0][0]}$ ба $x = {e[1][0]}$ үед тэг: $a = {c[1]}$, $b = {c[2]}$. График $y$ тэнхлэгийг ${c[3]}$ дээр огтолно: $c = {c[3]}$.", f"$y' = 3x^2 + 2ax + b$ is zero at $x = {e[0][0]}$ and $x = {e[1][0]}$: $a = {c[1]}$, $b = {c[2]}$. The graph meets the $y$-axis at ${c[3]}$: $c = {c[3]}$."),
             ("Экстремум цэгүүдийн $x$ нь $y' = 0$ тэгшитгэлийн шийд.", "The $x$ of the extremum points solve $y' = 0$."),
             [f"Eq({dst(c)}.subs(x, {p}), 0)" for p, _q in e] + [f"Eq(({pe(c)}).subs(x, {p}), {q})" for p, q in e],
             fig=plane(x=(-4, 4), y=(-4, 4), paths=curve(fc(c), (-4, 4), (-4, 4)), points=e))


@E.kind("figure", 2, [(-1, 3, 5, -2, 3), (0, 4, 6, 1, 1), (-2, 1, 4, 0, 2)])
def _(p, q, a, b, r):
    t = table(["$x$", f"$x < {p}$", f"${p}$", f"${p} < x < {q}$", f"${q}$", f"$x > {q}$"], [["$f'(x)$", "$+$", "$0$", "$-$", "$0$", "$+$"], ["$f(x)$", "$\\nearrow$", f"${a}$", "$\\searrow$", f"${b}$", "$\\nearrow$"]])
    fb = {0: ("$x \\to -\\infty$ үед $f(x) \\to -\\infty$, харин максимумын утга эерэг. Дор хаяж нэг шийд бий.", "$f(x) \\to -\\infty$ as $x \\to -\\infty$ and the maximum is positive, so there is at least one solution."),
          1: ("Максимумын дараах хэсгийг шалгаарай. Тэнд график $x$ тэнхлэгт дахин хүрнэ.", "Check the part after the maximum. There the graph reaches the $x$-axis again."),
          2: ("Минимумын утгын тэмдгийг хараарай.", "Look at the sign of the minimum value."), 3: ("Минимумын утга сөрөг биш тул график тэнхлэгийг гурван удаа огтолж чадахгүй.", "The minimum value is not negative, so the graph cannot cross the axis three times.")}
    why = {3: (f"Максимум ${a} > 0$, минимум ${b} < 0$. График тэгийг эхний өсөлтөд нэг удаа, бууралтад нэг удаа, сүүлийн өсөлтөд нэг удаа дайрна.", f"The maximum is ${a} > 0$ and the minimum ${b} < 0$. The graph passes zero once in the first rise, once in the fall and once in the last rise."),
           1: (f"График тэгийг эхний өсөлтөд нэг удаа дайрна. Дараа нь минимум ${b} > 0$ тул дахин хүрэхгүй.", f"The graph passes zero once in the first rise. After that the minimum is ${b} > 0$, so it never comes back to zero."),
           2: (f"График тэгийг эхний өсөлтөд нэг удаа дайрна. Минимумын утга ${b}$ тул $x = {q}$ дээр тэнхлэгт хүрээд буцаж өснө.", f"The graph passes zero once in the first rise. The minimum value is ${b}$, so at $x = {q}$ it touches the axis and rises again.")}[r]
    e = sp.expand(Q(2 * (a - b), (q - p) ** 3) * (x ** 3 - Q(3 * (p + q), 2) * x ** 2 + 3 * p * q * x))
    e = e + a - e.subs(x, p)  # a real cubic with this very table
    return P(f"Тасралтгүй $f$ функцийн хүснэгт өгчээ. $x \\to -\\infty$ үед $f(x) \\to -\\infty$, $x \\to \\infty$ үед $f(x) \\to \\infty$. $f(x) = 0$ тэгшитгэл хэдэн ялгаатай шийдтэй вэ?{t}", f"A table is given for a continuous function $f$. As $x \\to -\\infty$, $f(x) \\to -\\infty$, and as $x \\to \\infty$, $f(x) \\to \\infty$. How many different solutions does $f(x) = 0$ have?{t}",
             n(r), [(n(v), "arith", fb[v]) for v in (2, 1, 3, 0) if v != r],
             why, ("Хүснэгтийн дагуу тойм график зураад $x$ тэнхлэгтэй огтлолцохыг тоолоорой.", "Make a rough sketch from the table and count where it meets the $x$-axis."),
             [f"Eq({len(set(sp.Poly(e, x).real_roots()))}, {r})", f"Eq(({e}).subs(x, {q}), {b})", f"Eq(diff({e}, x).subs(x, {p}), 0)"])


TW = [([Q(1, 4), 0, -3, 0], 0, [(0, "o"), (3, "s"), (-4, "e")], (-2, "A"), (3, "B")),
      ([Q(1, 4), 0, -3], 4, [(1, "o"), (-2, "s"), (Q(1, 2), "m")], (-4, "B"), (2, "A")),
      ([Q(-1, 4), Q(3, 4), Q(9, 4), Q(-7, 4)], 1, [(1, "o"), (-3, "s"), (5, "e")], (3, "A"), (-1, "B"))]


@E.kind("figure", 3, [0, 1, 2])
def _(i):
    c, a, w, (xf, fl), (xg, gl) = TW[i]
    v = at(dc(c), a)
    assert at(c, a) == w[0][0] and v.q == 1
    f, g = fc(c), fc(dc(c))
    fb = {"o": ("Энэ утгыг $f$-ийн графикаас уншжээ. Нөгөө муруй нь $f'$.", "That was read from the graph of $f$. The other curve is $f'$."), "s": ("Тэмдэг эсрэг байна. Энэ $x$-д $f$ өсөж байна уу, буурч байна уу?", "The sign is wrong. Does $f$ rise or fall at this $x$?"),
          "e": ("Энэ нь $f$-ийн экстремумын утга. $f'$-ийн графикаас уншина.", "That is an extreme value of $f$. Read the graph of $f'$ instead."), "m": ("Энэ нь $f'$ шулууны налалт. Түүний утгыг асуусан.", "That is the slope of the line $f'$. Its value was asked for.")}
    return P(f"$A$ ба $B$ графикийн нэг нь $y = f(x)$, нөгөө нь $y = f'(x)$. Аль нь аль болохыг тогтоогоод $f'({a})$ утгыг зургаас уншаарай.", f"One of the graphs $A$ and $B$ is $y = f(x)$ and the other is $y = f'(x)$. Decide which is which and read $f'({a})$ from the figure.",
             n(v), [(n(q), "arith", fb[k]) for q, k in w],
             (f"${fl}$ графикийн экстремум цэгүүдэд ${gl}$ график $x$ тэнхлэгийг огтолно. Тиймээс ${fl}$ нь $f$, ${gl}$ нь $f'$. $f'({a}) = {rat(v)}$.", f"Where ${fl}$ has an extremum, ${gl}$ crosses the $x$-axis. So ${fl}$ is $f$ and ${gl}$ is $f'$. $f'({a}) = {rat(v)}$."),
             ("Нэг графикийн экстремум байгаа $x$-д нөгөө нь тэг байх ёстой.", "Where one graph has an extremum, the other must be zero."),
             [f"Eq({dst(c)}.subs(x, {a}), {S(v)})"],
             fig=plane(paths=curve(f, (-6, 6), (-6, 6)) + curve(g, (-6, 6), (-6, 6)), points=[(xf, round(f(xf), 4), fl), (xg, round(g(xg), 4), gl)]))


EXX = ("Эдгээр нь экстремум цэгийн $x$-ээс гарсан тоо. Экстремумын утгыг хэрэглэнэ.", "Those numbers come from the $x$ of the extrema. Use the extreme values.")
EXK = ("$k$ аль хэдийн тусдаа байна. Тэмдгийг нь солих хэрэггүй.", "$k$ already stands alone, so no sign has to be changed.")
EXS = ("$k$-г нөгөө талд гаргахдаа тэмдгийг дахин шалгаарай.", "Check the signs again when $k$ is moved to the other side.")


@E.kind("reverse", 3, [("x^3 - 12x + k = 0", [1, 0, -12, 0], -1, [("-16 \\le k \\le 16", None), ("-2 < k < 2", EXX), ("0 < k < 16", ("$k$ сөрөг ч байж болно. Хоёр экстремумын аль алиныг нь хэрэглэнэ.", "$k$ may be negative too. Both extreme values are needed."))], (-2, 2)),
                       ("x^3 - 3x^2 + k = 0", [1, -3, 0, 0], -1, [("0 \\le k \\le 4", None), ("0 < k < 2", EXX), ("-4 < k < 0", EXS)], (0, 2)),
                       ("x^3 + 3x^2 - 9x = k", [1, 3, -9, 0], 1, [("-5 \\le k \\le 27", None), ("-3 < k < 1", EXX), ("-27 < k < 5", EXK)], (-3, 1))])
def _(eq, c, s, w, cr):
    M, m = at(c, cr[0]), at(c, cr[1])
    lo, hi = (m, M) if s > 0 else (-M, -m)
    r = f"{rat(lo)} < k < {rat(hi)}"
    cond = f"{rat(m)} < {'k' if s > 0 else '-k'} < {rat(M)}"
    tail = ("", "") if s > 0 else (f" Эндээс ${r}$.", f" So ${r}$.")
    g = f"{pe(c)} {'+' if s < 0 else '-'} "
    return P(f"${eq}$ тэгшитгэл гурван ялгаатай бодит шийдтэй байх $k$-гийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"Write all values of $k$ for which ${eq}$ has three different real solutions, as a double inequality.",
             f"${r}$", [(f"${q}$", "strict") if fb is None else (f"${q}$", "arith", fb) for q, fb in w],
             (f"$g(x) = {pol(c)}$ функцийн локал максимум $g({cr[0]}) = {rat(M)}$, локал минимум $g({cr[1]}) = {rat(m)}$. Хэвтээ шулуун графикийг гурван цэгт огтлох нөхцөл: ${cond}$.{tail[0]}", f"$g(x) = {pol(c)}$ has local maximum $g({cr[0]}) = {rat(M)}$ and local minimum $g({cr[1]}) = {rat(m)}$. A horizontal line meets the graph three times when ${cond}$.{tail[1]}"),
             ("$k$-г нэг талд гаргаад, хэвтээ шулуун графикийг хэдэн удаа огтлохыг хараарай.", "Move $k$ to one side and see how often a horizontal line meets the graph.") if s < 0 else ("$y = k$ хэвтээ шулуун зүүн талын функцийн графикийг хэдэн удаа огтлохыг хараарай.", "See how often the horizontal line $y = k$ meets the graph of the left side."),
             [f"discriminant({g}({S((lo+hi)/2)}), x) > 0", f"Eq(discriminant({g}({S(lo)}), x), 0)", f"Eq(discriminant({g}({S(hi)}), x), 0)"])


@E.kind("multi-step", 3, [([1, 0, 3], -1, 2), ([1, 0, 5], 2, 3), ([1, -3, 3], -2, 1)])
def _(c, p, r):
    """(x^2 + ...)/(x + p): the extrema lie r away from the pole."""
    e = f"({pe(c)})/(x+({p}))"
    a, b = -p + r, -p - r
    va, vb = Q(at(c, a), a + p), Q(at(c, b), b + p)
    d = va - vb
    nu = [int(t) for t in sp.Poly(sp.expand(sp.diff(pe(c), x) * (x + p) - pe(c)), x).all_coeffs()]
    df = F(pol(nu), f"({lin(1, p)})^2")
    return P(f"$f(x) = {F(pol(c), lin(1, p))}$ функц нэг локал максимум, нэг локал минимумтай. Локал минимумын утга локал максимумын утгаас хэдээр их вэ?", f"The function $f(x) = {F(pol(c), lin(1, p))}$ has one local maximum and one local minimum. By how much is the local minimum value greater than the local maximum value?",
             n(d), [(n(a - b), "x-not-value", ("Энэ нь хоёр экстремум цэгийн $x$-ийн ялгавар.", "That is the difference of the two $x$ values.")), (n(va + vb), "sign", ("Утгуудыг хасахын оронд нэмжээ.", "The values were added instead of subtracted.")), (n(va), "arith", ("Энэ нь зөвхөн локал минимумын утга.", "That is only the local minimum value.")), (n(-d), "sign", ("Хасах дарааллыг сольжээ. Энэ функцийн минимумын утга максимумынхаас их.", "The order of subtraction is reversed. For this function the minimum value is greater than the maximum value."))],
             (f"$f'(x) = {df} = 0$ бол $x = {b}$, $x = {a}$. Локал максимум $f({b}) = {rat(vb)}$, локал минимум $f({a}) = {rat(va)}$. Ялгавар ${rat(d)}$. График босоо асимптотоор хоёр салаа болсон тул ийм зүйл боломжтой.", f"$f'(x) = {df} = 0$ at $x = {b}$ and $x = {a}$. Local maximum $f({b}) = {rat(vb)}$, local minimum $f({a}) = {rat(va)}$. The difference is ${rat(d)}$. This can happen because a vertical asymptote splits the graph into two branches."),
             ("Ногдворын дүрмээр $f'$-ийг олоод хоёр сэжигтэй цэгийн утгыг бодоорой.", "Find $f'$ with the quotient rule and work out both values."),
             [f"Eq(simplify(diff({e}, x).subs(x, {a})), 0)", f"Eq(simplify(diff({e}, x).subs(x, {b})), 0)", f"diff({e}, x, 2).subs(x, {a}) > 0", f"diff({e}, x, 2).subs(x, {b}) < 0", f"Eq(({e}).subs(x, {a})-({e}).subs(x, {b}), {S(d)})"])


@E.kind("compare", 2, [("x^2 + \\frac{16}{x}", "x**2+16/x", 2, 8, "2x - \\frac{16}{x^2}"), ("x + \\frac{25}{x}", "x+25/x", 5, 5, "1 - \\frac{25}{x^2}"), ("x^3 + \\frac{48}{x}", "x**3+48/x", 2, 24, "3x^2 - \\frac{48}{x^2}")])
def _(f, s, a, part, df):
    e = sp.sympify(s)
    v, o = Q(e.subs(x, a)), Q(e.subs(x, 1))
    return P(f"Бүх $x > 0$ үед ${f} \\ge k$ тэнцэтгэл биш биелэх $k$-гийн хамгийн их утгыг олоорой.", f"Find the greatest $k$ for which ${f} \\ge k$ holds for every $x > 0$.",
             n(v), [(n(a), "x-not-value", ("Энэ нь хамгийн бага утга гарах $x$. Утгыг нь олоорой.", "That is the $x$ of the least value. Find the value itself.")), (n(o), "arith", (f"Энэ нь $x = 1$ үеийн утга. $x = {a}$ үед функц үүнээс бага.", f"That is the value at $x = 1$. At $x = {a}$ the function is smaller.")), (n(part), "arith", ("Зөвхөн хоёр дахь нэмэгдэхүүнийг бодсон байна.", "Only the second term was worked out.")), (n(Q(e.subs(x, 2 * a))), "arith", (f"Энэ нь $x = {2*a}$ үеийн утга. $x = {a}$ үед функц үүнээс бага.", f"That is the value at $x = {2*a}$. At $x = {a}$ the function is smaller."))],
             (f"Зүүн талын функцийн уламжлал ${df}$ нь $x = {a}$ дээр тэг болж, хасахаас нэмэх болно. Хамгийн бага утга ${rat(v-part)} + {part} = {rat(v)}$ тул $k \\le {rat(v)}$.", f"The derivative of the left side, ${df}$, is zero at $x = {a}$ and changes from minus to plus. The least value is ${rat(v-part)} + {part} = {rat(v)}$, so $k \\le {rat(v)}$."),
             ("Зүүн талын хамгийн бага утгыг олоорой.", "Find the least value of the left side."),
             [f"Eq(diff({s}, x).subs(x, {a}), 0)", f"diff({s}, x, 2).subs(x, {a}) > 0", f"Eq(({s}).subs(x, {a}), {S(v)})"] + ([f"Eq({part}, ({s}).subs(x, {a}) - {a}**{len(sp.Poly(e*x, x).all_coeffs())-2})"]))


@E.kind("multi-step", 3, [(1, 2), (4, 3), (9, 0)])
def _(c, k):
    r = int(sp.sqrt(c))
    ar = r * c * c
    co = [1, 0, -2 * c, 0, k]
    return P(f"$y = {pol(co)}$ функцийн гурван экстремум цэгийг холбоход гурвалжин үүснэ. Түүний талбайг олоорой.", f"The three extremum points of $y = {pol(co)}$ are joined to make a triangle. Find its area.",
             n(ar), [(n(2 * ar), "arith", ("Гурвалжны талбайд хагаслахаа мартжээ.", "The half in the area of a triangle was forgotten.")), (n(Q(ar, 2)), "arith", (f"Суурь нь хоёр минимумын хоорондох зай: ${2*r}$.", f"The base is the distance between the two minima: ${2*r}$.")), (n(c * c + 2 * r), "arith", ("Суурь ба өндрийг нэмжээ.", "The base and the height were added."))],
             (f"$y' = 4x^3 - {4*c}x = 4x(x^2 - {c})$: $x = 0$, $x = \\pm {r}$. Цэгүүд ${pt(0, k)}$, ${pt(-r, k-c*c)}$, ${pt(r, k-c*c)}$. Суурь ${2*r}$, өндөр ${c*c}$, талбай ${ar}$.", f"$y' = 4x^3 - {4*c}x = 4x(x^2 - {c})$: $x = 0$, $x = \\pm {r}$. The points are ${pt(0, k)}$, ${pt(-r, k-c*c)}$, ${pt(r, k-c*c)}$. Base ${2*r}$, height ${c*c}$, area ${ar}$."),
             ("Гурван цэгийн координатыг олоод тойм зураг зураарай.", "Find the coordinates of the three points and make a sketch."),
             [f"Eq({dst(co)}.subs(x, {r}), 0)", f"Eq({2*r}*(({pe(co)}).subs(x, 0)-({pe(co)}).subs(x, {r}))/2, {ar})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Хамгийн их, бага утгын бодлого", "Optimization"),
          ("Нөхцөлөөс нэг хэмжээг нөгөөгөөр нь илэрхийлж, нэг хувьсагчтай функц бичнэ.", "Use the condition to remove one variable and write a function of the other."),
          ("Өгүүлбэрээс функц зохиож, хамгийн их эсвэл бага утгыг уламжлалаар олох.", "Build a function from a story and find its greatest or least value with the derivative."),
          ("Функц, уламжлал, сэжигтэй цэг, шалгалт, асуултын хариу.", "Function, derivative, critical point, check, then the answer to the question."))


def yard(k):
    p = {"a": (0, 0), "b": (6, 0), "u": (-0.8, 3), "v": (6.8, 3), "u2": (-0.8, 3.3), "v2": (6.8, 3.3)}
    o = [polygon("u", "v", "v2", "u2"), seg("a", "b"), seg("u", "v"), seg("u2", "v2"), seg("u", "u2"), seg("v", "v2")]
    for i in range(k):
        t = 6 * i / (k - 1)
        p[f"p{i}"], p[f"q{i}"] = (t, 0), (t, 3)
        o.append(seg(f"p{i}", f"q{i}", "x" if i == k - 1 else None))
    return geo_fig(p, o)


@F_.kind("stripped-drill", 1, [(60, 2), (90, 3), (120, 4)])
def _(L, k):
    A_ = lambda t: f"$A = x({t})$"
    parts = {2: ("", ""), 3: (" Дотор нь нэг хашлагаар хоёр хэсэгт хуваана.", " One inner fence divides it into two parts."), 4: (" Дотор нь хоёр хашлагаар гурван хэсэгт хуваана.", " Two inner fences divide it into three parts.")}[k]
    return P(f"Байшингийн ханыг нэг тал болгон тэгш өнцөгт хашаа барина. Ханын талд хашлага хэрэггүй.{parts[0]} Нийт ${L}$ м хашлага бий. Зурагт заасан $x$-ээр нийт талбай $A$-г үржвэр хэлбэрээр илэрхийлээрэй. Цааш бодох шаардлагагүй.",
             f"A rectangular yard is built against the wall of a house, so the wall side needs no fence.{parts[1]} There are ${L}$ m of fence in all. Write the whole area $A$ in terms of the $x$ in the figure, as a product. Do not go further.",
             A_(f"{L} - {k}x"), [(A_(f"{L} - x"), "arith", (f"$x$ урттай хашлага нэг биш, ${k}$ ширхэг.", f"There is not one fence of length $x$ but ${k}$ of them.")), (A_(f"{L//2} - x"), "arith", ("Дөрвөн тал бүгд хашлагатай гэж үзжээ. Нэг тал нь хана.", "This takes all four sides as fence. One side is the wall.") if k == 2 else ("Дөрвөн тал бүгд хашлагатай гэж үзэж, дотор талын хашлагыг орхижээ. Нэг тал нь хана.", f"This takes all four sides as fence and leaves out the inner {'fence' if k == 3 else 'fences'}. One side is the wall.")), (A_(f"{L} - {k+1}x"), "arith", ("$x$ урттай хашлагын тоог нэгээр илүү тоолжээ.", "One fence of length $x$ too many was counted."))],
             (f"$x$ урттай ${k}$ хашлагад ${k}x$ м орно. Ханатай параллель тал ${L} - {k}x$ м. $A = x({L} - {k}x)$.", f"The ${k}$ fences of length $x$ take ${k}x$ m. The side along the wall is ${L} - {k}x$ m long. $A = x({L} - {k}x)$."),
             ("Зургаас $x$ урттай хашлагыг тоолоорой.", "Count the fences of length $x$ in the figure."), [f"Eq({k}*5 + ({L} - {k}*x).subs(x, 5), {L})"], fig=yard(k))


@F_.kind("modelling", 2, [(30, 10, 200), (20, 10, 600), (50, 10, 108)])
def _(p, q, s):
    a = int(sp.sqrt(Q(2 * q * s, p + q)))
    b = s // a
    c = (p + q) * a + 2 * q * b
    M = lambda t: tg(int(t) * 1000)
    e = f"{p}*x+{q}*x+2*{q}*{s}/x"
    C_ = f"C = {p+q}x + {F(big(2*q*s), 'x')}"
    dC = f"C' = {p+q} - {F(big(2*q*s), 'x^2')} = 0"
    return P(f"${s}$ м² талбайтай тэгш өнцөгт газрыг хашна. Гудамж талын хашлагын метр нь ${big(p*1000)}$ төгрөг, бусад гурван талынх ${big(q*1000)}$ төгрөг. Хашлагын зардал хамгийн багадаа хэдэн төгрөг болох вэ?",
             f"A rectangular plot with an area of ${s}$ m² is to be fenced. A metre of fence costs ${big(p*1000)}$ tugriks on the street side and ${big(q*1000)}$ tugriks on the other three sides. What is the least possible cost of the fence?",
             M(c), [(M((p + q) * a), "arith", ("Гудамжинд перпендикуляр хоёр талын зардлыг нэмээгүй байна.", "The cost of the two sides perpendicular to the street was not added.")), (M((p + q) * b + 2 * q * a), "arith", ("Гудамж талын урт ба нөгөө талын уртыг сольжээ.", "The street side and the other length are swapped.")), (M(2 * q * (a + b)), "arith", ("Гудамж талын хашлага илүү үнэтэй гэдгийг тооцоогүй байна.", "The higher price of the street side was not used."))],
             (f"Гудамж талын урт $x$ м, нөгөө нь ${F(s, 'x')}$ м. Зардал (мянган төгрөг): ${C_}$. ${dC}$, $x = {a}$. $C = {(p+q)*a} + {2*q*b} = {c}$.",
              f"Let the street side be $x$ m, so the other side is ${F(s, 'x')}$ m. The cost in thousands of tugriks is ${C_}$. ${dC}$ at $x = {a}$. $C = {(p+q)*a} + {2*q*b} = {c}$."),
             ("Гудамж талын уртыг $x$ гэж аваад нөгөө талыг талбайгаар илэрхийлээрэй.", "Call the street side $x$ and use the area to write the other side."),
             [f"Eq(diff({e}, x).subs(x, {a}), 0)", f"diff({e}, x, 2).subs(x, {a}) > 0", f"Eq(({e}).subs(x, {a}), {c})"])


@F_.kind("figure", 2, [(12, 2, 3, 4, 14, 2), (27, 3, 2, 6, 30, 5), (48, 4, 6, 8, 50, 10)])
def _(k, a, s, X_, top, st):
    h, b = k - a * a, k - s * s
    return P(f"Тэгш өнцөгтийн нэг орой координатын эх дээр, хоёр тал нь тэнхлэгүүд дээр, эсрэг орой нь $y = {k} - x^2$ муруйн $x > 0$, $y > 0$ хэсэг дээр байна. Зурагт нэг боломжит байрлалыг үзүүлэв. Ийм тэгш өнцөгтийн хамгийн их талбайг олоорой.",
             f"A rectangle has one corner at the origin, two sides along the axes, and the opposite corner on the part of $y = {k} - x^2$ where $x > 0$, $y > 0$. The figure shows one possible position. Find the greatest area of such a rectangle.",
             n(a * h), [(n(a), "x-not-value"), (n(h), "arith", ("Энэ нь зөвхөн өндөр нь. Талбай нь өргөн ба өндрийн үржвэр.", "That is only the height. The area is width times height.")), (n(2 * a * h), "arith", ("Тэгш өнцөгт зөвхөн $y$ тэнхлэгийн баруун талд байна.", "The rectangle lies only to the right of the $y$-axis."))],
             (f"$A = x({k} - x^2) = {k}x - x^3$. $A' = {k} - 3x^2 = 0$, $x = {a}$. $A = {a} \\cdot {h} = {a*h}$.",) * 2,
             ("Эсрэг оройн координатыг $x$-ээр бичээрэй.", "Write the coordinates of the opposite corner in terms of $x$."),
             [f"Eq(diff(x*({k}-x**2), x).subs(x, {a}), 0)", f"diff(x*({k}-x**2), x, 2).subs(x, {a}) < 0", f"Eq({a}*({k}-{a}**2), {a*h})"],
             fig=plane(x=(0, X_), y=(0, top), data=True, yStep=st, paths=curve(lambda t: k - t * t, (0, X_), (0, top)), regions=[[(0, 0), (s, 0), (s, b), (0, b)]]))


def sheet(w, h):
    H_, L, c = w * 6 / h, 6.0, 0.8
    p, o = {"A": (0, 0), "B": (L, 0), "C": (L, H_), "D": (0, H_)}, []
    for i, (cx, cy, sx, sy) in enumerate([(0, 0, 1, 1), (L, 0, -1, 1), (L, H_, -1, -1), (0, H_, 1, -1)]):
        p.update({f"p{i}": (cx, cy), f"q{i}": (cx + sx * c, cy), f"r{i}": (cx + sx * c, cy + sy * c), f"s{i}": (cx, cy + sy * c)})
        o.append(polygon(f"p{i}", f"q{i}", f"r{i}", f"s{i}"))
    return geo_fig(p, [*o, seg("A", "B", f"{h}"), seg("B", "C", f"{w}"), seg("C", "D"), seg("D", "A"), *[seg(f"{e}{i}", f"r{i}", "x" if (e, i) == ("q", 3) else None) for i in range(4) for e in "sq"]])


@F_.kind("figure", 3, [(12, 12, 2), (10, 16, 2), (14, 30, 3)])
def _(w, h, a):
    V = a * (w - 2 * a) * (h - 2 * a)
    U = lambda t: (f"${big(t)}$ см³", f"${big(t)}$ cm³")
    e = f"x*({w}-2*x)*({h}-2*x)"
    de = sp.expand(sp.diff(sp.sympify(e), x))
    o = Q([t for t in sp.solve(de, x) if t != a][0])
    d = pol([int(t) for t in sp.Poly(de, x).all_coeffs()])
    return P(f"${w}$ см, ${h}$ см талтай цаасны булан бүрээс ижил квадрат хайчилж аваад ирмэгийг нь дээш нугалж, таггүй хайрцаг хийв. Хайрцгийн хамгийн их эзэлхүүнийг олоорой.", f"Equal squares are cut from the corners of a sheet ${w}$ cm by ${h}$ cm, and the edges are folded up to make a box with no lid. Find the greatest volume of the box.",
             U(V), [(U(a), "x-not-value", ("Энэ нь хайчлах квадратын тал. Эзэлхүүнийг олоорой.", "That is the side of the cut square. Find the volume.")), (U((w - 2 * a) * (h - 2 * a)), "arith", ("Энэ нь суурийн талбай. Өндрөөр нь үржүүлнэ.", "That is the area of the base. Multiply by the height.")), (U(a * (w - a) * (h - a)), "arith", ("Тал бүрээс хоёр квадрат хасагдана.", "Two squares come off each side."))],
             (f"$V = x({w} - 2x)({h} - 2x)$. $V' = {d} = 0$ бол $x = {a}$ эсвэл $x = {rat(o)}$. $0 < x < {w//2}$ байх ёстой тул $x = {a}$. $V = {a} \\cdot {w-2*a} \\cdot {h-2*a} = {V}$.", f"$V = x({w} - 2x)({h} - 2x)$. $V' = {d} = 0$ at $x = {a}$ or $x = {rat(o)}$. We need $0 < x < {w//2}$, so $x = {a}$. $V = {a} \\cdot {w-2*a} \\cdot {h-2*a} = {V}$."),
             ("Хайчлах квадратын талыг $x$ гэж аваад хайрцгийн гурван хэмжээсийг бичээрэй.", "Call the side of the cut square $x$ and write the three sizes of the box."),
             [f"Eq(diff({e}, x).subs(x, {a}), 0)", f"diff({e}, x, 2).subs(x, {a}) < 0", f"Eq(({e}).subs(x, {a}), {V})", f"{S(o)} >= {S(Q(w, 2))}"], fig=sheet(w, h))


@F_.kind("multi-step", 3, [3, 2, 4])
def _(r):
    V = 2 * r ** 3
    U = lambda t: (f"${rat(Q(t))}$ см", f"${rat(Q(t))}$ cm")
    S_ = f"S = 2\\pi r^2 + 2\\pi rh = 2\\pi r^2 + {F(f'{2*V}' + chr(92) + 'pi', 'r')}"
    dS = f"S' = 4\\pi r - {F(f'{2*V}' + chr(92) + 'pi', 'r^2')} = 0"
    e = f"2*pi*x**2+2*pi*x*({V}/x**2)"
    return P(f"Тагтай цилиндр лаазны эзэлхүүн ${V}\\pi$ см³ байх ёстой. Хамгийн бага материал орох лаазны өндрийг олоорой.", f"A closed cylindrical can must have a volume of ${V}\\pi$ cm³. Find the height of the can that uses the least material.",
             U(2 * r), [(U(r), "arith", ("Энэ нь суурийн радиус. Өндрийг асуусан.", "That is the radius of the base. The height was asked for.")), (U(Q(V, r)), "arith", ("Эзэлхүүнийг радиусын квадратад хуваах ёстой.", "The volume must be divided by the square of the radius.")), (U(r ** 3 if r != 2 else 16), "not-rooted", ("Энэ нь радиусын кубээс гарсан тоо. Куб язгуур аваад өндрийг олоорой.", "That comes from the cube of the radius. Take the cube root and then find the height."))],
             (f"$h = {F(V, 'r^2')}$. ${S_}$. ${dS}$, $r^3 = {r**3}$, $r = {r}$, $h = {2*r}$.",) * 2,
             ("Өндрийг эзэлхүүнээр илэрхийлж, бүтэн гадаргуугийн талбайг зөвхөн $r$-ээр бичээрэй.", "Use the volume to remove $h$, and write the total surface area in terms of $r$ only."),
             [f"Eq(diff({e}, x).subs(x, {r}), 0)", f"diff({e}, x, 2).subs(x, {r}) > 0", f"Eq(Rational({V}, {r}**2), {2*r})"])


@F_.kind("figure", 3, [(1, "4.5", 4, 2), (2, "9", 8, 4), (4, "3", 1, 2)])
def _(c, a, u, v):
    f = f"\\sqrt{{{cf(c, 'x')}}}"
    g = f"({a},\\ 0)"
    T = lambda p, q: f"${pt(p, q)}$"
    A_ = Q(a)
    X_, Y_ = (6, 4) if A_ < 6 else (10, 6)
    return P(f"$y = {f}$ муруй дээрх, ${g}$ цэгт хамгийн ойр орших цэгийн координатыг олоорой.", f"Find the coordinates of the point of $y = {f}$ that is closest to the point ${g}$.",
             T(u, v), [(T(v, u), "arith", ("Хоёр координатыг сольжээ.", "The two coordinates are swapped.")), (T(u, v * v), "not-rooted", ("$y$-ийг олохдоо язгуур аваагүй байна.", "The root was not taken when finding $y$.")), (T(0, 0), "ends", (f"Энэ цэг хүртэлх зай ${a}$. Үүнээс ойр цэг бий.", f"The distance to this point is ${a}$. There are closer points."))],
             (f"Зайн квадрат $D = (x - {a})^2 + {cf(c, 'x')}$. $D' = 2(x - {a}) + {c} = 0$, $x = {u}$, $y = {v}$. $D'' = 2 > 0$ тул минимум.", f"The square of the distance is $D = (x - {a})^2 + {cf(c, 'x')}$. $D' = 2(x - {a}) + {c} = 0$, so $x = {u}$, $y = {v}$. $D'' = 2 > 0$, so it is a minimum."),
             ("Зай хамгийн бага бол зайн квадрат нь ч хамгийн бага.", "When the distance is least, so is its square."),
             [f"Eq(diff((x-{S(A_)})**2+{c}*x, x).subs(x, {u}), 0)", f"Eq(sqrt({c}*{u}), {v})"],
             fig=plane(x=(0, X_), y=(0, Y_), data=True, paths=curve(lambda t: (c * t) ** .5, (0, X_), (0, Y_)), points=[(float(A_), 0)]))


@F_.kind("modelling", 3, [(60, 100), (50, 200), (70, 150)])
def _(v, km):
    b = 4 * v * v
    B_ = big(b)
    U = lambda t: (f"${t}$ км/ц", f"${t}$ km/h")
    C_ = f"C = {F(km, 'v')}({B_} + 4v^2) = {km}\\left({F(B_, 'v')} + 4v\\right)"
    return P(f"Ачааны машин ${km}$ км замыг тогтмол $v$ км/ц хурдтай туулна. Цаг тутамд жолоочид ${B_}$ төгрөг, шатахуунд $4v^2$ төгрөг зарцуулна. Нийт зардал хамгийн бага байх $v$ хурдыг олоорой.", f"A truck covers ${km}$ km at a constant speed of $v$ km/h. Every hour the driver costs ${B_}$ tugriks and the fuel $4v^2$ tugriks. Find the speed $v$ that makes the total cost least.",
             U(v), [(U(big(v * v)), "not-rooted"), (U(2 * v), "arith", ("Шатахууны зардлын $4$ гэсэн коэффициентийг орхижээ.", "The coefficient $4$ of the fuel cost was left out.")), (U(4 * v), "arith", ("Энэ нь хамгийн ашигтай хурдтай явахад $1$ км замд ногдох шатахууны зардал, хурд биш.", "That is the fuel cost for $1$ km at the best speed, not a speed."))],
             (f"Хугацаа ${F(km, 'v')}$ цаг. ${C_}$. $C' = 0$ бол ${F(B_, 'v^2')} = 4$, $v^2 = {big(v*v)}$, $v = {v}$.", f"The time is ${F(km, 'v')}$ hours. ${C_}$. $C' = 0$ gives ${F(B_, 'v^2')} = 4$, $v^2 = {big(v*v)}$, $v = {v}$."),
             ("Явах хугацааг $v$-ээр илэрхийлээд нэг цагийн зардлаар үржүүлээрэй.", "Write the travel time in terms of $v$ and multiply by the cost of one hour."),
             [f"Eq(diff({km}/x*({b}+4*x**2), x).subs(x, {v}), 0)", f"diff({km}/x*({b}+4*x**2), x, 2).subs(x, {v}) > 0"])


@F_.kind("multi-step", 3, [(40, 8), (60, 12), (80, 15)])
def _(L, m):
    r = m * (L - 2 * m)
    U = lambda t: (f"${t}$ м²", f"${t}$ m²")
    q = rat(Q(L, 4))
    return P(f"Байшингийн хананд тулгаж тэгш өнцөгт цэцэрлэг хашна. Ханын талд хашлага хэрэггүй, нийт ${L}$ м хашлага бий. Ойрхон зам байгаа тул хананд перпендикуляр тал ${m}$ метрээс урт байж болохгүй. Цэцэрлэгийн хамгийн их талбай хэд вэ?",
             f"A rectangular garden is fenced off against the wall of a house. The wall side needs no fence and there are ${L}$ m of fence in all. Because of a road nearby, the side perpendicular to the wall may not be longer than ${m}$ m. What is the greatest possible area of the garden?",
             U(r), [(U(L * L // 8), "ends", (f"Үүнд хананд перпендикуляр тал ${q}$ м байх хэрэгтэй. Гэвч ${m}$ метрээс урт байж болохгүй.", f"For this the side perpendicular to the wall must be ${q}$ m, but it may not be longer than ${m}$ m.")), (U(m * (L - m)), "arith", ("Хананд перпендикуляр хоёр тал байгаа.", "There are two sides perpendicular to the wall.")), (U(m * m), "arith", ("Квадрат байх албагүй. Үлдсэн хашлагыг ханатай параллель талд ашиглана.", "It need not be a square. The rest of the fence goes along the wall."))],
             (f"Хананд перпендикуляр талыг $x$ м гэвэл $A = x({L} - 2x)$, $0 < x \\le {m}$. $A' = {L} - 4x$ нь $x < {q}$ үед эерэг тул $A$ энэ завсарт зөвхөн өснө. Хамгийн их утга үзүүрт: $x = {m}$, $A = {m} \\cdot {L-2*m} = {r}$.", f"Let the side perpendicular to the wall be $x$ m. Then $A = x({L} - 2x)$ with $0 < x \\le {m}$. $A' = {L} - 4x$ is positive for $x < {q}$, so on this interval $A$ only rises. The greatest value is at the end: $x = {m}$, $A = {m} \\cdot {L-2*m} = {r}$."),
             ("Сэжигтэй цэг зөвшөөрөгдөх завсарт орж байна уу?", "Is the critical point inside the allowed interval?"),
             [f"diff(x*({L}-2*x), x).subs(x, {m}) > 0", f"Eq((x*({L}-2*x)).subs(x, {m}), {r})", f"{S(Q(L, 4))} > {m}"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олох", "Find the mistake"),
         ("Бодолтын алдааг олж, асуусан зөв хариуг бичнэ.", "Find what went wrong and give the correct answer asked for."),
         ("Уламжлалын хэрэглээний түгээмэл алдааг таньж засах.", "Recognise and correct common mistakes with derivatives."),
         ("$f' = 0$ ба $f'' = 0$ нь зөвхөн сэжиг. Тэмдгийн солигдол батална.", "$f' = 0$ and $f'' = 0$ only raise a suspicion. A change of sign confirms it."))


@G.kind("find-the-mistake", 1, [([1, 0, 0], 3, ("Номин", "Nomin")), ([1, 0, -4], -1, ("Тэмүүлэн", "Temuulen")), ([-1, 0, 6], 1, ("Анужин", "Anujin"))])
def _(c, a, nm):
    f, m = at(c, a), at(dc(c), a)
    tl = f"({lin(1, -a)}) {pm(f)} {rat(abs(f))}"
    bad = f"y = {pol(dc(c))}{tl}"
    ok = f"y = {rat(m)}{tl} = {lin(m, f-m*a)}"
    return P(f"{nm[0]} $y = {pol(c)}$ муруйд $x = {a}$ абсцисстай цэгт татсан шүргэгчийг ${bad}$ гэж бичжээ. Энэ нь шулуун биш. Зөв тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"{nm[1]} wrote the tangent to $y = {pol(c)}$ at the point where $x = {a}$ as ${bad}$. That is not a straight line. Write the correct equation in the form $y = mx + b$.",
             y_(m, f - m * a), [(y_(-m, f + m * a), "sign", ("Налалтын тэмдэг буруу байна. Уламжлалд $x$-ийг дахин орлуулаарай.", "The sign of the slope is wrong. Put $x$ into the derivative again.")), (y_(m, f), "arith", ("Хаалтыг задлахдаа тогтмол гишүүнийг орхижээ.", "The constant from the bracket was left out.")), (y_(m, f + m * a), "sign")],
             (f"$y' = {pol(dc(c))}$. Энд $x = {a}$ гэж орлуулах ёстой байсан: налалт ${rat(m)}$. ${ok}$.", f"$y' = {pol(dc(c))}$. Here $x = {a}$ should have been put in: the slope is ${rat(m)}$. ${ok}$."),
             ("Шүргэгчийн налалт бол тоо, хувьсагчтай илэрхийлэл биш.", "The slope of a tangent is a number, not an expression with a variable."),
             [f"Eq({dst(c)}.subs(x, {a}), {S(m)})", f"Eq(({pe(c)}).subs(x, {a}), {S(m)}*({a})+({S(f-m*a)}))"])


SG = [("(x + 1)(x - 2)^2", "(x+1)*(x-2)**2", -1, 2, "-++", 3), ("x^2(x - 3)", "x**2*(x-3)", 0, 3, "--+", 1), ("(4 - x)(x + 2)^2", "(4-x)*(x+2)**2", -2, 4, "++-", 2)]


@G.kind("figure", 2, [0, 1, 2])
def _(i):
    f, s, p, q, good, r = SG[i]
    pr = [Q(p - 1), Q(p + q, 2), Q(q + 1)]
    e = sp.sympify(s)
    assert "".join("+" if e.subs(x, v) > 0 else "-" for v in pr) == good
    bad = [("-" if g == "+" else "+") if j == r - 1 else g for j, g in enumerate(good)]
    t = lambda k: table([("Багана", "Column")[k], "$1$", "$2$", "$3$"], [["$x$", f"$x < {p}$", f"${p} < x < {q}$", f"$x > {q}$"], ["$f'(x)$", *[f"${c}$" for c in bad]]])
    v, fv = rat(pr[r - 1]), rat(Q(e.subs(x, pr[r - 1])))
    return P(f"$f'(x) = {f}$ уламжлалын тэмдгийн хүснэгтийн нэг тэмдэг буруу байна. Буруу баганын дугаарыг бичээрэй.{t(0)}", f"In this sign chart for $f'(x) = {f}$ one sign is wrong. Write the number of the wrong column.{t(1)}",
             n(r), [(n(j), "arith", ("Энэ баганын тэмдэг зөв. Завсраас нэг тоо авч орлуулаарай.", "The sign in this column is right. Put in one number from the interval.")) for j in (1, 2, 3) if j != r] + [(n(0), "arith", ("Нэг алдаа байгаа. Багана бүрээс нэг тоо шалгаарай.", "There is one mistake. Test a number from each column."))],
             (f"Буруу баганаас $x = {v}$ гэж авбал $f'({v}) = {fv}$ тул тэмдэг ${good[r-1]}$ байх ёстой. Квадрат үржигдэхүүн тэмдэг сольдоггүй. Хариу: ${r}$.", f"Take $x = {v}$ from the wrong column: $f'({v}) = {fv}$, so the sign should be ${good[r-1]}$. A squared factor never changes the sign. Answer: ${r}$."),
             ("Квадрат үржигдэхүүн тэмдэгт нөлөөлөх үү?", "Does the squared factor affect the sign?"),
             [f"({s}).subs(x, {S(v_)}) {'>' if g_ == '+' else '<'} 0" for v_, g_ in zip(pr, good)])


@G.kind("find-the-mistake", 2, [([1, -4, 0, 0, 0], (0, 3), 1, "4x^2(x - 3)", "4*x**2*(x-3)"), ([1, -6, 12, 0], (2,), 0, "3(x - 2)^2", "3*(x-2)**2"), ([3, 0, -20, 0, 0, 1], (-2, 0, 2), 2, "15x^2(x - 2)(x + 2)", "15*x**2*(x-2)*(x+2)")])
def _(c, z, r, d, ds):
    k = len(z)
    e = pe(dc(c))
    lst = ", ".join(f"$x = {t}$" for t in z)
    good = [t for t in z if e.subs(x, t - Q(1, 2)) * e.subs(x, t + Q(1, 2)) < 0]
    why = (f"$f'(x) = {d} \\ge 0$. $x = 2$ дээр тэмдэг солигдохгүй тул экстремум байхгүй.", f"$f'(x) = {d} \\ge 0$. The sign does not change at $x = 2$, so there is no extremum.") if r == 0 else (f"$f'(x) = {d}$. $x = 0$ дээр квадрат үржигдэхүүн тэг болох тул тэмдэг солигдохгүй. Тэмдэг ${r}$ удаа солигдоно.", f"$f'(x) = {d}$. At $x = 0$ the squared factor is zero, so the sign does not change. The sign changes ${r}$ {'time' if r == 1 else 'times'}.")
    return P(f"Сүхээ $f(x) = {pol(c)}$ функцийн хувьд $f'(x) = 0$ тэгшитгэлийг бодож {lst} гэж олоод «${k}$ экстремум цэгтэй» гэж дүгнэжээ. Энэ буруу. Функц үнэндээ хэдэн экстремум цэгтэй вэ?", f"For $f(x) = {pol(c)}$ Sukhee solved $f'(x) = 0$, found {lst} and concluded “it has ${k}$ extremum {'point' if k == 1 else 'points'}”. That is wrong. How many extremum points does the function really have?",
             n(r), [(n(k), "no-change", ("Сэжигтэй цэгийн тоо энэ. Тэмдэг солигдож байгааг нь л тоолно.", "That is the number of critical points. Count only those where the sign changes.")), (n(k + 1), "arith", ("Экстремум цэг сэжигтэй цэгээс олон байж чадахгүй.", "There cannot be more extrema than critical points.")), *[(n(v), "arith", ("Сэжигтэй цэг бүрийн хоёр талд $f'$-ийн тэмдгийг шалгаарай.", "Check the sign of $f'$ on both sides of each critical point.")) for v in (0, 1, 3, 4) if v not in (r, k, k + 1)]],
             why, ("$f'(x)$-ийг үржигдэхүүн болгон задлаарай.", "Factor $f'(x)$."),
             [f"Eq({len(good)}, {r})", f"Eq(expand({dst(c)} - {ds}), 0)"])


@G.kind("find-the-mistake", 3, [([1, -5, 0, 0, 0, 0], 0, 3, "20x^2(x - 3)", "20*x**2*(x-3)"), ([1, 0, -10, 20, 0, 0], 1, -2, "20(x - 1)^2(x + 2)", "20*(x-1)**2*(x+2)"), ([1, 5, 0, 0, 0, 2], 0, -3, "20x^2(x + 3)", "20*x**2*(x+3)")])
def _(c, w, g, d, ds):
    lo, hi = min(w, g), max(w, g)
    return P(f"$f(x) = {pol(c)}$ функцийн $f''(x) = {d}$. Болор $f''(x) = 0$ тэгшитгэлээс $x = {lo}$, $x = {hi}$ гэж олоод хоёулаа нугаралтын цэг гэжээ. Гэвч нэг нь нугаралтын цэг биш. Тэр $x$-ийг бичээрэй.", f"For $f(x) = {pol(c)}$ we have $f''(x) = {d}$. From $f''(x) = 0$ Bolor found $x = {lo}$ and $x = {hi}$ and called both of them inflection points. But one of them is not an inflection point. Write that $x$.",
             xs(w), [(xs(g), "opposite", ("Энд $f''$ тэмдгээ солих тул энэ нь жинхэнэ нугаралтын цэг.", "$f''$ changes sign here, so this is a real inflection point.")), (xs(lo, hi), "arith", ("Нэг нь жинхэнэ нугаралтын цэг. $f''$-ийн тэмдгийг хоёр талд нь шалгаарай.", "One of them is a real inflection point. Check the sign of $f''$ on both sides.")), (xs(-g), "sign")],
             (f"$x = {w}$ цэгийн хоёр талд квадрат үржигдэхүүн эерэг тул $f''$ тэмдгээ солихгүй. $x = {g}$ дээр тэмдэг солигдоно.", f"On both sides of $x = {w}$ the squared factor is positive, so $f''$ does not change sign. At $x = {g}$ it does."),
             ("Нугаралтын цэгт $f''$ тэг болохоос гадна тэмдгээ солих ёстой.", "At an inflection point $f''$ must not only be zero but also change sign."),
             [f"Eq(expand(diff({pe(c)}, x, 2) - {ds}), 0)", f"({ds}).subs(x, {S(w-Q(1, 2))})*({ds}).subs(x, {S(w+Q(1, 2))}) > 0", f"({ds}).subs(x, {S(g-Q(1, 2))})*({ds}).subs(x, {S(g+Q(1, 2))}) < 0"])


@G.kind("find-the-mistake", 3, [(4, 0), (9, 2), (16, -1)])
def _(d, p):
    r = int(sp.sqrt(d))
    lo, hi = p - r, p + r
    ds = f"1 - {F(d, 'x^2' if p == 0 else f'({lin(1, -p)})^2')}"
    s = f"x+{d}/(x-({p}))"
    end = ("Энэ тоо завсарт өөрөө ороогүй байна.", "That number is not in the interval.")
    return P(f"Ариунаа $f(x) = x + {F(d, lin(1, -p))}$ функцийн $f'(x) = 0$ тэгшитгэлээс $x = {lo}$, $x = {hi}$ гэж олоод «$f$ нь ${lo} < x < {hi}$ завсрын бүх цэгт буурна» гэж бичжээ. Энэ завсраас нэг тоог хасах ёстой. Тэр тоог олоорой.", f"For $f(x) = x + {F(d, lin(1, -p))}$ Ariunaa solved $f'(x) = 0$, found $x = {lo}$ and $x = {hi}$, and wrote “$f$ decreases at every point of ${lo} < x < {hi}$”. One number must be taken out of this interval. Find it.",
             n(p), [(n(lo), "arith", end), (n(hi), "arith", end), (n(p + 1), "arith", ("Энэ $x$-д функц тодорхойлогдсон, $f'(x) < 0$.", "The function exists at this $x$ and $f'(x) < 0$."))],
             (f"$x = {p}$ үед хуваарь тэг тул $f$ тодорхойлогдоогүй. Функц ${lo} < x < {p}$ ба ${p} < x < {hi}$ завсар тус бүрт буурна: $f'(x) = {ds} < 0$.", f"At $x = {p}$ the denominator is zero and $f$ does not exist. It decreases on each of ${lo} < x < {p}$ and ${p} < x < {hi}$: $f'(x) = {ds} < 0$."),
             ("Функцийн тодорхойлогдох мужийг эхлээд олоорой.", "Find the domain of the function first."),
             [f"Eq(diff({s}, x).subs(x, {lo}), 0)", f"Eq(diff({s}, x).subs(x, {hi}), 0)", f"Eq(limit(1/({s}), x, {p}), 0)", f"diff({s}, x).subs(x, {S(p+Q(1, 2))}) < 0"])


ASN2 = [("$f''(a) = 0$ бол $x = a$ нь нугаралтын цэг.", "If $f''(a) = 0$, then $x = a$ is an inflection point.", "s",
         ("$x^3$-д $x = 0$ нь нугаралтын цэг. Харин $x^4$-д $f''(0) = 0$ боловч график хоёр талдаа хотгор.", "For $x^3$, $x = 0$ is an inflection point. For $x^4$, $f''(0) = 0$ but the graph is concave up on both sides."), ["Eq(diff(x**4, x, 2).subs(x, 0), 0)", "diff(x**4, x, 2).subs(x, -1) > 0", "diff(x**3, x, 2).subs(x, -1) < 0", "diff(x**3, x, 2).subs(x, 1) > 0"],
         ("зөвхөн $f'(a) = 0$ бол", "only if $f'(a) = 0$"), ("$x^4$-д $f'(0) = 0$ ч нугаралтын цэг байхгүй.", "For $x^4$ we have $f'(0) = 0$ too, and still no inflection.")),
        ("Гуравдугаар зэргийн олон гишүүнтийн график яг нэг нугаралтын цэгтэй.", "The graph of a polynomial of degree three has exactly one inflection point.", "a",
         ("$f(x) = ax^3 + bx^2 + cx + d$, $a \\ne 0$ үед $f''(x) = 6ax + 2b$ нь шугаман функц. Яг нэг удаа тэг болж, тэмдгээ солино.", "For $f(x) = ax^3 + bx^2 + cx + d$ with $a \\ne 0$, $f''(x) = 6ax + 2b$ is linear. It is zero exactly once and changes sign there."), ["Eq(diff(2*x**3-x**2+5*x, x, 3), 12)", "Eq(degree(diff(2*x**3-x**2+5*x, x, 2), x), 1)"],
         ("зөвхөн хоёр экстремумтай бол", "only if it has two extrema"), ("$x^3$ экстремумгүй ч нугаралтын цэгтэй.", "$x^3$ has no extrema and still has an inflection point.")),
        ("Бүх $x$-д $f''(x) > 0$ бол $f$ локал максимумтай.", "If $f''(x) > 0$ for every $x$, then $f$ has a local maximum.", "n",
         ("$f'$ өсдөг тул тэмдгээ ихдээ нэг удаа, хасахаас нэмэх рүү солино. Энэ нь минимум өгнө.", "$f'$ is increasing, so it can change sign at most once, from minus to plus. That gives a minimum."), ["diff(x**2, x, 2) > 0", "diff(x**2, x).subs(x, -1) < 0", "diff(x**2, x).subs(x, 1) > 0"],
         ("зөвхөн $f'(x) = 0$ шийдтэй бол", "only if $f'(x) = 0$ has a solution"), ("Тэр шийд дээр $f'' > 0$ тул минимум байна.", "At that solution $f'' > 0$, so it is a minimum."))]


@G.kind("explain", 3, [0, 1, 2])
def _(i):
    return asn(ASN2[i], ("$x^2$, $x^3$, $x^4$ функц дээр шалгаарай.", "Test it on $x^2$, $x^3$ and $x^4$."))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Multi-step problems"),
         ("Хэд хэдэн санааг дараалан хэрэглэнэ.", "Use several ideas one after another."),
         ("Шүргэгч, экстремум, геометрийн нөхцөлийг нэг бодлогод хослуулах.", "Combine tangents, extrema and geometry in one problem."),
         ("Мэдэгдэж байгаа нөхцөл бүрийг нэг тэгшитгэл болгож бичнэ.", "Turn each given condition into one equation."))


@H.kind("reverse", 3, [(1, 1), (-1, 2), (2, 1)])
def _(a, s):
    """y = s x^2 + bx and y = k - x^2 touch at x = a."""
    b = -2 * a - 2 * s * a
    k = s * a * a + b * a + a * a
    e1, e2 = f"{2*s*a} + b = {-2*a}", f"{s*a*a} {pm(b*a)} {abs(b*a)} = k - {a*a}"
    return P(f"$y = {cf(s, 'x^2')} + bx$ ба $y = k - x^2$ параболууд $x = {a}$ абсцисстай ерөнхий цэгтэй бөгөөд тэр цэгт ерөнхий шүргэгчтэй. $b$ ба $k$-г олоорой.", f"The parabolas $y = {cf(s, 'x^2')} + bx$ and $y = k - x^2$ meet at the point where $x = {a}$ and have the same tangent there. Find $b$ and $k$.",
             ab_(b, k, "b", "k"), [(ab_(-b, s * a * a - b * a + a * a, "b", "k"), "sign", ("Налалтуудыг тэнцүүлэхэд нэг тэмдэг алджээ.", "A sign was lost when the slopes were set equal.")), (ab_(b, -k, "b", "k"), "sign"), (ab_(b, s * a * a + b * a, "b", "k"), "arith", ("$b$ зөв. $k$-г олохдоо $k - x^2$-ийн $x^2$ гишүүнийг тооцоогүй байна.", "$b$ is right. The $x^2$ in $k - x^2$ was not used when finding $k$."))],
             (f"Налалт тэнцүү: ${e1}$, $b = {b}$. Утга тэнцүү: ${e2}$, $k = {k}$.", f"Equal slopes: ${e1}$, so $b = {b}$. Equal values: ${e2}$, so $k = {k}$."),
             (f"$x = {a}$ үед хоёр функцийн утга ч, уламжлал ч тэнцүү.", f"At $x = {a}$ both the values and the derivatives are equal."),
             [f"Eq(diff({s}*x**2+({b})*x, x).subs(x, {a}), diff({k}-x**2, x).subs(x, {a}))", f"Eq({s}*({a})**2+({b})*({a}), {k}-({a})**2)"])


@H.kind("multi-step", 3, [(16, 2), (2, 1), (-54, -3)])
def _(k, a):
    m = 3 * a * a
    e = f"a^3 {pm(k)} {abs(k)} = m \\cdot a = 3a^3"
    return P(f"$y = mx$ шулуун $y = {pol([1, 0, 0, k])}$ муруйг шүргэнэ. $m$-ийг олоорой.", f"The line $y = mx$ is tangent to the curve $y = {pol([1, 0, 0, k])}$. Find $m$.",
             n(m), [(n(a), "x-not-value", ("Энэ нь шүргэлтийн цэгийн $x$. Налалтыг асуусан.", "That is the $x$ of the point of tangency. The slope was asked for.")), (n(k), "arith", ("Энэ нь муруйн сул гишүүн. Шулуун координатын эхийг дайрдаг гэдгийг ашиглаарай.", "That is the constant of the curve. Use the fact that the line passes through the origin.")), (n(-m), "sign"), (n(a * a), "arith", ("$x^3$-ийн уламжлал $3x^2$.", "The derivative of $x^3$ is $3x^2$."))],
             (f"Шүргэлтийн цэг $x = a$: $3a^2 = m$, ${e}$. $2a^3 = {k}$, $a = {a}$, $m = {m}$.", f"At the point of tangency $x = a$: $3a^2 = m$ and ${e}$. So $2a^3 = {k}$, $a = {a}$, $m = {m}$."),
             ("Шүргэлтийн цэгийг $x = a$ гэж тэмдэглээд налалт ба утгыг тэнцүүлээрэй.", "Call the point of tangency $x = a$ and set slopes and values equal."),
             [f"Eq(diff(x**3+({k}), x).subs(x, {a}), {m})", f"Eq(({a})**3+({k}), {m}*({a}))"])


@H.kind("recall", 3, [(-2, 16, 1), (1, -4, 2), (-3, 27, Q(1, 2))])
def _(p, v, a):
    a = Q(a)
    c = -3 * a * p * p
    assert a * p ** 3 + c * p == v
    f = lambda u, w: f"$f(x) = {pol([u, 0, w, 0])}$"
    w = [("минимумын", "minimum"), ("максимумын", "maximum")][v > 0]
    e1, e2 = f"f'({p}) = {cf(3*p*p, 'a')} + c = 0", f"f({p}) = {cf(p**3, 'a')} {pm(p)} {cf(abs(p), 'c')} = {v}"
    return P(f"$f(x) = ax^3 + bx^2 + cx + d$ нь сондгой функц бөгөөд локал {w[0]} цэг нь ${pt(p, v)}$. $f(x)$-ийн томьёог бичээрэй.", f"$f(x) = ax^3 + bx^2 + cx + d$ is an odd function with a local {w[1]} at ${pt(p, v)}$. Write the formula of $f(x)$.",
             f(a, c), [(f(-a, -c), "sign", (f"Энэ функц ${pt(p, v)}$ цэгийг дайрахгүй.", f"This function does not pass through ${pt(p, v)}$.")), (f(a, -c), "sign", ("$f'(x) = 0$ нөхцөлийг дахин шалгаарай.", "Check the condition $f'(x) = 0$ again.")), (f(2 * a, 2 * c), "arith", (f"$f'({p}) = 0$ биелэх ч $f({p})$ хоёр дахин их гарна.", f"$f'({p}) = 0$ holds, but $f({p})$ comes out twice as large."))],
             (f"Сондгой функц тул $b = d = 0$. ${e1}$, ${e2}$. Эндээс $a = {rat(a)}$, $c = {rat(c)}$.", f"The function is odd, so $b = d = 0$. ${e1}$ and ${e2}$. So $a = {rat(a)}$, $c = {rat(c)}$."),
             ("Сондгой олон гишүүнтэд ямар зэргүүд үлдэх вэ?", "Which powers are left in an odd polynomial?"),
             [f"Eq(diff({pe([a, 0, c, 0])}, x).subs(x, {p}), 0)", f"Eq(({pe([a, 0, c, 0])}).subs(x, {p}), {v})", f"diff({pe([a, 0, c, 0])}, x, 2).subs(x, {p}) {'<' if v > 0 else '>'} 0"])


@H.kind("multi-step", 3, [(1, -6, 5, 3), (1, 3, -2, 0), (2, -6, 0, 7)])
def _(*c):
    c = list(c)
    a = -Q(c[1], 3 * c[0])
    m, f = at(dc(c), a), at(c, a)
    return P(f"$y = {pol(c)}$ муруйн бүх шүргэгч дотроос хамгийн бага налалттайг нь олж, тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"Among all the tangents to $y = {pol(c)}$, find the one with the least slope. Write its equation in the form $y = mx + b$.",
             y_(m, f - m * a), [(y_(m, f), "arith", (f"Налалт зөв. Харин шулуун ${pt(a, f)}$ цэгийг дайрах ёстой.", f"The slope is right, but the line must pass through ${pt(a, f)}$.")), (y_(m, f + m * a), "sign"), (y_(0, f), "arith", ("Налалт $0$ биш. $y'$-ийн хамгийн бага утгыг олоорой.", "The slope is not $0$. Find the least value of $y'$."))],
             (f"Налалт $y' = {pol(dc(c))}$. Түүний уламжлал $y'' = {pol(dc(dc(c)))} = 0$ бол $x = {rat(a)}$. Хамгийн бага налалт ${rat(m)}$, цэг ${pt(a, f)}$: $y = {lin(m, f-m*a)}$.", f"The slope is $y' = {pol(dc(c))}$. Its derivative $y'' = {pol(dc(dc(c)))} = 0$ at $x = {rat(a)}$. The least slope is ${rat(m)}$ and the point is ${pt(a, f)}$: $y = {lin(m, f-m*a)}$."),
             ("Налалт өөрөө $x$-ийн функц. Түүний хамгийн бага утгыг олоорой.", "The slope is itself a function of $x$. Find its least value."),
             [f"Eq(diff({pe(c)}, x, 2).subs(x, {S(a)}), 0)", f"diff({pe(c)}, x, 3) > 0", f"Eq(({pe(c)}).subs(x, {S(a)}), {S(m)}*{S(a)}+({S(f-m*a)}))"])


def cone(R, h_):
    p = {"A": (-3, 0), "B": (3, 0), "T": (0, 4.6), "O": (0, 0), "U": (-3.6, 0), "V": (-3.6, 4.6), "U1": (-3.8, 0), "U2": (-3.4, 0), "V1": (-3.8, 4.6), "V2": (-3.4, 4.6), "a": (-1.5, 0), "b": (1.5, 0), "c": (1.5, 2.3), "d": (-1.5, 2.3)}
    return geo_fig(p, [polygon("a", "b", "c", "d"), seg("A", "O"), seg("O", "B", str(R)), seg("B", "T"), seg("A", "T"), seg("O", "T"), seg("U", "V", str(h_)), seg("U1", "U2"), seg("V1", "V2"), seg("a", "d"), seg("d", "c"), seg("b", "c")], height=190)


@H.kind("figure", 3, [(6, 9), (3, 6), (9, 12)])
def _(R, h_):
    r, h = 2 * R // 3, h_ // 3
    V, k = r * r * h, Q(h_, R)
    U = lambda t: (f"${rat(Q(t))}\\pi$ см³", f"${rat(Q(t))}\\pi$ cm³")
    e = f"x**2*({h_}-{S(k)}*x)"
    v1 = f"h = {h_} - {cf(k, 'r')}"
    v2 = f"V = \\pi r^2 h = \\pi\\left({h_}r^2 - {cf(k, 'r^3')}\\right)"
    return P(f"Суурийн радиус нь ${R}$ см, өндөр нь ${h_}$ см конус дотор цилиндр багтаажээ. Зурагт тэнхлэгийг нь дайрсан огтлолыг үзүүлэв. Цилиндрийн хамгийн их эзэлхүүнийг $\\pi$-ээр илэрхийлээрэй.", f"A cylinder is placed inside a cone with base radius ${R}$ cm and height ${h_}$ cm. The figure shows a section through the axis. Find the greatest volume of the cylinder in terms of $\\pi$.",
             U(V), [(U(r * r * h_), "arith", ("Цилиндрийн өндөр конусынхоос бага.", "The cylinder is shorter than the cone.")), (U(Q(V, 3)), "arith", ("Цилиндрийн эзэлхүүнд $\\frac{1}{3}$ үржигдэхүүн байхгүй.", "The volume of a cylinder has no factor $\\frac{1}{3}$.")), (U(Q(R * R * h_, 8)), "arith", ("Радиусыг конусынхын хагастай тэнцүү гэж авчээ. Уламжлалаар олоорой.", "The radius was taken as half of the cone's. Find it with the derivative."))],
             (f"Төсөөтэй гурвалжнаас ${v1}$. ${v2}$. $V' = 0$ бол $r = {r}$, $h = {h}$, $V = {V}\\pi$.", f"By similar triangles ${v1}$. ${v2}$. $V' = 0$ at $r = {r}$, so $h = {h}$ and $V = {V}\\pi$."),
             ("Цилиндрийн өндөр ба радиусыг төсөөтэй гурвалжнаар холбоорой.", "Connect the height and the radius of the cylinder by similar triangles."),
             [f"Eq(diff({e}, x).subs(x, {r}), 0)", f"diff({e}, x, 2).subs(x, {r}) < 0", f"Eq(({e}).subs(x, {r}), {V})"], fig=cone(R, h_))


@H.kind("figure", 3, [(4, 30, 50, 20), (6, 40, 50, 20), (12, 25, 65, 30)])
def _(d, u, v, L):
    a = int(Q(d * u, int(sp.sqrt(v * v - u * u))))
    hyp = int(sp.sqrt(a * a + d * d))
    assert hyp * hyp == a * a + d * d and v * a == u * hyp and a < L
    U = lambda t: (f"${t}$ км", f"${t}$ km")
    p = {"O": (0, 0), "B": (6, 0), "A": (0, 2.4), "C": (2, 0), "l": (-0.6, 0), "r": (6.6, 0)}
    T = f"sqrt(x**2+{d**2})/{u}+({L}-x)/{v}"
    rt = f"\\sqrt{{x^2 + {d*d}}}"
    T1 = f"T = {F(rt, u)} + {F(f'{L} - x', v)}"
    T2 = f"T' = {F('x', f'{u}{rt}')} - {F(1, v)} = 0"
    return P(f"Машин талд, шулуун замаас ${d}$ км зайтай $A$ цэгт байна. $B$ сум зам дээр, замын $A$-д хамгийн ойр $O$ цэгээс ${L}$ км зайтай. Машин талаар ${u}$ км/ц, замаар ${v}$ км/ц хурдтай явна. $B$-д хамгийн түргэн хүрэхийн тулд $O$-оос хэдэн км зайтай $C$ цэгт замд орох вэ?",
             f"A car is on the steppe at the point $A$, ${d}$ km from a straight road. The village $B$ is on the road, ${L}$ km from $O$, the point of the road nearest to $A$. The car goes ${u}$ km/h on the steppe and ${v}$ km/h on the road. To reach $B$ soonest, how many kilometres from $O$ should it join the road at $C$?",
             U(a), [(U(0), "ends", ("Замд хамгийн дөтөөр гарах нь хамгийн түргэн биш.", "Taking the shortest way to the road is not the quickest.")), (U(L), "ends", ("Талаар шууд явах нь дөт боловч удаан.", "Going straight across the steppe is shorter but slower.")), (U(hyp), "arith", ("Энэ нь талаар явах $AC$ зай. $OC$-г асуусан.", "That is the distance $AC$ on the steppe. $OC$ was asked for."))],
             (f"$OC = x$ бол ${T1}$. ${T2}$, ${v}x = {u}{rt}$, $x = {a}$.", f"With $OC = x$, ${T1}$. ${T2}$, ${v}x = {u}{rt}$, $x = {a}$."),
             ("$OC = x$ гэж аваад хоёр хэсгийн хугацааг нэмээрэй.", "Let $OC = x$ and add the times of the two parts."),
             [f"Eq(simplify(diff({T}, x).subs(x, {a})), 0)", f"diff({T}, x).subs(x, {a}-1) < 0", f"diff({T}, x).subs(x, {a}+1) > 0"],
             fig=geo_fig(p, [seg("l", "r"), seg("O", "A", str(d)), seg("A", "C"), seg("C", "B")], show=("A", "B", "C", "O")))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Санаагаа өөрөө олох бодлого.", "Problems where you have to find the idea."),
         ("Уламжлалыг шинэ нөхцөлд хэрэглэх.", "Use derivatives in a new situation."),
         ("Юуг $x$ гэж тэмдэглэхээ эхлээд шийдээрэй.", "Decide first what to call $x$."))


@X.kind("multi-step", 4, [(50, 7), (75, 9), (40, 6)])
def _(k, r):
    v = lambda m: Q(m, m * m + k)
    lo = int(sp.floor(sp.sqrt(k)))
    o = lo if r == lo + 1 else lo + 1
    assert all(v(r) > v(m) for m in range(1, 200) if m != r)
    f, df = F("x", f"x^2 + {k}"), F(f"{k} - x^2", f"(x^2 + {k})^2")
    t1, t2 = f"a_{{{lo}}} = {rat(v(lo))}", f"a_{{{lo+1}}} = {rat(v(lo+1))}"
    return P(f"$a_n = {F('n', f'n^2 + {k}')}$ дарааллын хамгийн их гишүүний дугаар $n$-ийг олоорой.", f"Find the number $n$ of the greatest term of the sequence $a_n = {F('n', f'n^2 + {k}')}$.",
             n(r), [(n(o), "arith", (f"$n = {lo}$ ба $n = {lo+1}$ хоёр гишүүнийг хоёуланг нь бодож жишээрэй.", f"Work out both terms, $n = {lo}$ and $n = {lo+1}$, and compare.")), (n(k), "not-rooted"), (n(1), "arith", ("Дараалал эхэндээ өснө. Хоёр дахь гишүүнийг бодоод жишээрэй.", "The sequence rises at first. Work out the second term and compare."))],
             (f"$f(x) = {f}$, $f'(x) = {df}$ нь $x = \\sqrt{{{k}}}$ дээр нэмэхээс хасах болно. ${lo} < \\sqrt{{{k}}} < {lo+1}$ тул ${t1}$ ба ${t2}$ хоёрыг жишнэ. Их нь $n = {r}$ үеийнх.", f"$f(x) = {f}$ has $f'(x) = {df}$, which changes from plus to minus at $x = \\sqrt{{{k}}}$. Since ${lo} < \\sqrt{{{k}}} < {lo+1}$, compare ${t1}$ and ${t2}$. The greater one is at $n = {r}$."),
             ("$n$-ийн оронд бодит $x$ авч уламжлалыг ашиглаарай.", "Replace $n$ by a real $x$ and use the derivative."),
             [f"Eq(simplify(diff(x/(x**2+{k}), x).subs(x, sqrt({k}))), 0)", f"{S(v(r))} > {S(v(o))}", f"{lo} < sqrt({k})", f"sqrt({k}) < {lo+1}"])


@X.kind("multi-step", 5, [(3, 1), (12, 2), (27, 3)])
def _(k, a):
    r = Q((a * a + k) ** 2, 4 * a)
    A_ = f"(x**2+{k})**2/(4*x)"
    s = f"S(a) = {F(f'(a^2 + {k})^2', '4a')}"
    ds = f"S'(a) = {F(f'(a^2 + {k})(3a^2 - {k})', '4a^2')} = 0"
    ix = F(f"a^2 + {k}", "2a")
    return P(f"$y = {k} - x^2$ параболын $x > 0$, $y > 0$ хэсэгт татсан шүргэгч координатын хоёр тэнхлэгтэй хамт гурвалжин үүсгэнэ. Ийм гурвалжны хамгийн бага талбайг олоорой.", f"A tangent to the part of the parabola $y = {k} - x^2$ where $x > 0$, $y > 0$ makes a triangle with the two coordinate axes. Find the least possible area of this triangle.",
             n(r), [(n(2 * r), "arith", ("Гурвалжны талбайд хагаслахаа мартжээ.", "The half in the area of a triangle was forgotten.")), (n(a), "x-not-value", ("Энэ нь шүргэлтийн цэгийн $x$. Талбайг олоорой.", "That is the $x$ of the point of tangency. Find the area.")), (n(2 * a ** 3), "arith", ("Энэ нь муруйн доор багтах тэгш өнцөгтийн хамгийн их талбай.", "That is the greatest area of a rectangle under the curve."))],
             (f"$x = a$ үеийн шүргэгч: $y = -2ax + a^2 + {k}$. Тэнхлэгүүдийг $y = a^2 + {k}$, $x = {ix}$ дээр огтолно. ${s}$, ${ds}$, $a = {a}$. Талбай ${rat(r)}$.", f"The tangent at $x = a$ is $y = -2ax + a^2 + {k}$. It meets the axes at $y = a^2 + {k}$ and $x = {ix}$. ${s}$, ${ds}$ at $a = {a}$. The area is ${rat(r)}$."),
             ("Шүргэлтийн цэгийн $x$-ийг $a$ гэж аваад талбайг $a$-гаар илэрхийлээрэй.", "Call the $x$ of the point of tangency $a$ and write the area in terms of $a$."),
             [f"Eq(simplify(diff({A_}, x).subs(x, {a})), 0)", f"diff({A_}, x, 2).subs(x, {a}) > 0", f"Eq(({A_}).subs(x, {a}), {S(r)})"])


@X.kind("reverse", 5, [(1, 3, 5), (3, 4, 4), (-1, 5, 6)])
def _(a, c, k):
    r = a * (-2) ** k
    m = "x^3 - 3a^2x + 2a^3 = (x - a)^2(x + 2a) = 0"
    return P(f"$y = x^3 - {c}x$ муруйд $x = {a}$ абсцисстай цэгт татсан шүргэгч муруйг дахин $P_1$ цэгт огтолно. $P_1$ цэгт татсан шүргэгч муруйг дахин $P_2$ цэгт огтолно, энэ мэтээр үргэлжилнэ. $P_{k}$ цэгийн $x$ координатыг олоорой.", f"The tangent to $y = x^3 - {c}x$ at the point where $x = {a}$ meets the curve again at $P_1$. The tangent at $P_1$ meets the curve again at $P_2$, and so on. Find the $x$ coordinate of $P_{k}$.",
             n(r), [(n(-r), "sign", ("Алхам бүрт $x$-ийн тэмдэг солигдоно. Тэмдгийг дахин тоолоорой.", "The sign of $x$ changes at each step. Count the signs again.")), (n(a * (-2) ** (k - 1)), "arith", ("Энэ нь өмнөх цэгийнх. $P_1$ өөрөө нэг алхам.", "That belongs to the point before. $P_1$ is already one step.")), (n(-2 * a * k), "arith", ("Алхам бүрт $x$-ийг $-2$ тоогоор үржүүлнэ. Нэмэхгүй.", "Each step multiplies $x$ by $-2$. Nothing is added.")), (n(a * (-2) ** (k + 1)), "arith", ("Нэг алхам илүү хийжээ.", "One step too many was made."))],
             (f"$x = a$ үеийн шүргэгч ба муруй ${m}$ үед огтлолцоно. Шинэ цэгт $x = -2a$. Алхам бүр $x$-ийг $-2$ тоогоор үржүүлнэ: ${a} \\cdot (-2)^{k} = {r}$.", f"The tangent at $x = a$ meets the curve where ${m}$, so the new point has $x = -2a$. Each step multiplies $x$ by $-2$: ${a} \\cdot (-2)^{k} = {r}$."),
             ("Шүргэгч ба муруйн тэгшитгэлийг тэнцүүлээд $x = a$ нь давхар шийд гэдгийг ашиглаарай.", "Set the tangent equal to the curve and use that $x = a$ is a double solution."),
             [f"Eq({a}*(-2)**{k}, {r})", f"Eq(expand((x**3-{c}*x) - (({a})**3-{c}*({a})+(3*({a})**2-{c})*(x-({a}))) - (x-({a}))**2*(x+2*({a}))), 0)"])


def ball():
    w = 3 * math.sqrt(1 - 1 / 25)
    p = {"O": (0, 0), "T": (0, 3), "A": (-w, -0.6), "B": (w, -0.6), "R": (3 * math.cos(math.radians(35)), 3 * math.sin(math.radians(35)))}
    return geo_fig(p, [circle("O", 3), seg("A", "B"), seg("A", "T"), seg("B", "T"), seg("O", "R", "R")], show=("O",), height=190)


@X.kind("figure", 5, [3, 6, 9])
def _(R):
    V = Q(32 * R ** 3, 81)
    pi_ = lambda t: F(f"{t.p}\\pi", t.q) if t.q != 1 else f"{t.p}\\pi"
    U = lambda t: (f"${pi_(Q(t))}$ см³", f"${pi_(Q(t))}$ cm³")
    e = f"({R}**2-x**2)*({R}+x)/3"
    th = F("\\pi", 3)
    s1 = f"V = {th}({R*R} - x^2)({R} + x)"
    s2 = f"V' = {th}({R} + x)({R} - 3x) = 0"
    return P(f"$R = {R}$ см радиустай бөмбөрцөгт конус багтаажээ: конусын орой ба суурийн тойрог бөмбөрцгийн гадаргуу дээр оршино. Зурагт тэнхлэгийг нь дайрсан огтлол байна. Конусын хамгийн их эзэлхүүнийг $\\pi$-ээр илэрхийлээрэй.", f"A cone is placed in a sphere of radius $R = {R}$ cm so that its top and the circle of its base lie on the sphere. The figure shows a section through the axis. Find the greatest volume of the cone in terms of $\\pi$.",
             U(V), [(U(3 * V), "arith", ("Конусын эзэлхүүний $\\frac{1}{3}$ үржигдэхүүнийг мартжээ.", "The factor $\\frac{1}{3}$ in the volume of a cone was forgotten.")), (U(Q(R ** 3, 3)), "arith", ("Суурь нь бөмбөрцгийн төвийг дайрна гэж үзжээ. Суурийг доошлуулбал эзэлхүүн өснө.", "This puts the base through the centre. Moving the base lower makes the volume larger.")), (U(Q(3 * R ** 3, 8)), "arith", ("Төвөөс суурь хүртэлх зайг $\\frac{R}{2}$ гэж авчээ. Уламжлалаар олоорой.", "The distance from the centre to the base was taken as $\\frac{R}{2}$. Find it with the derivative."))],
             (f"Төвөөс суурь хүртэлх зай $x$ бол $r^2 = {R*R} - x^2$, өндөр ${R} + x$. ${s1}$. ${s2}$, $x = {R//3}$. $V = {pi_(V)}$.", f"If the base is $x$ from the centre, then $r^2 = {R*R} - x^2$ and the height is ${R} + x$. ${s1}$. ${s2}$ at $x = {R//3}$. $V = {pi_(V)}$."),
             ("Төвөөс суурь хүртэлх зайг $x$ гэж аваад Пифагорын теорем хэрэглээрэй.", "Let $x$ be the distance from the centre to the base and use the Pythagorean theorem."),
             [f"Eq(diff({e}, x).subs(x, {R//3}), 0)", f"diff({e}, x, 2).subs(x, {R//3}) < 0", f"Eq(({e}).subs(x, {R//3}), {S(V)})"], fig=ball())


PARTS = [A, B, C, D, E, F_, G, H, X]
