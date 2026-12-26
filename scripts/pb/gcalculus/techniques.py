# -*- coding: utf-8 -*-
"""Calculus · Differentiation techniques.

Skill: take the derivative of a product, a quotient and a composite function,
alone and together, once or twice, also when a function is known only by a
graph, a table or a property.
What goes wrong: f'g' for a product, the order and the square in the quotient
rule, the inner derivative left out, the outer derivative taken at x instead
of at g(x), (fg)'' without its middle term, f'' read as (f')^2.
Can do it: see the outermost structure first, find the one number that is
missing, read the answer from a picture without a formula, and recognise a
product, quotient or composite hidden in a limit, a model or a sum.
"""
import math

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, big, box_fig, curve, geo_fig, lin, note, plane, polygon, pt, rat, sg, table
from graph_kit import gf, two

UNIT, PREFIX = "differentiation-techniques", "cal-te"
TITLE = ("Уламжлал олох аргууд", "Differentiation Techniques")
BLURB = ("Үржвэр, ногдвор, давхар функцийн дүрэм, тэдгээрийг хослуулах арга, II эрэмбийн уламжлал. Томьёогүй функцийн уламжлалыг график ба хүснэгтээс олох.",
         "The product, quotient and chain rules, how to combine them, and second derivatives. Derivatives of functions that are known only from a graph or a table.")
MASTERY = {
    "skill": ("Үржвэр, ногдвор, давхар функцийн дүрмийг тус тусад нь болон хослуулан хэрэглэж, томьёо, график, хүснэгт, чанараар өгсөн функцийн I ба II эрэмбийн уламжлалыг олно.",
              "Use the product, quotient and chain rules alone and together to find first and second derivatives of functions given by a formula, a graph, a table or a property."),
    "mistakes": [
        ("Үржвэрийн уламжлалыг $f'g'$ гэж бичих.", "Writing $f'g'$ for the derivative of a product."),
        ("Ногдворын дүрмийн хүртвэрийн дарааллыг солих, хуваарийг квадрат зэрэгт дэвшүүлэхээ мартах.", "Reversing the numerator of the quotient rule or forgetting to square the denominator."),
        ("Дотоод функцийн уламжлалаар үржүүлэхээ мартах.", "Leaving out the derivative of the inner function."),
        ("Гадаад функцийн уламжлалыг $g(x)$ дээр биш, $x$ дээр унших.", "Reading the outer derivative at $x$ and not at $g(x)$."),
        ("$(fg)''$ уламжлалын $2f'g'$ гишүүнийг орхих.", "Leaving out the term $2f'g'$ of $(fg)''$."),
    ],
    "canDo": ("Гаднах бүтцийг эхэлж таньж, шаардлагатай ганц утгыг график, хүснэгтээс олж, үл мэдэгдэх тогтмолыг уламжлалаас сэргээж, хязгаар ба загварт нуугдсан дүрмийг хэрэглэнэ.",
              "See the outer structure first, find the one value needed in a graph or a table, recover unknown constants from a derivative, and use a rule hidden in a limit or a model."),
}
WHY.update({
    "split-product": ("$(fg)'$ нь $f'g'$ биш. Үржигдэхүүн бүрийн уламжлалыг ээлжлэн авч нэмнэ.", "$(fg)'$ is not $f'g'$. Each factor takes its turn and the terms are added."),
    "half-product": ("Үржвэрийн дүрмийн нэг нэмэгдэхүүн дутуу байна.", "One of the terms of the product rule is missing."),
    "quotient-order": ("Хүртвэрийн дараалал эсрэг байна: $f'g - fg'$.", "The numerator is in the wrong order. It is $f'g - fg'$."),
    "no-square": ("Хуваарийг квадрат зэрэгт дэвшүүлэхээ мартжээ.", "The denominator was not squared."),
    "no-inner": ("Дотоод функцийн уламжлалаар үржүүлэхээ мартжээ.", "The derivative of the inner function was left out."),
    "wrong-place": ("Гадаад функцийн уламжлалыг $x$ дээр биш, дотоод функцийн утга дээр авна.", "The outer derivative is taken at the value of the inner function, not at $x$."),
    "sign": ("Тооцоонд нэг тэмдгийг алджээ.", "A sign was lost in the working."),
    "missing": ("Хариу дутуу байна. Тэг болж болох үржигдэхүүн бүрийг шалгаарай.", "An answer is missing. Check every factor that can be zero."),
    "misread": ("Графикийг буруу уншжээ. Дахин хараарай.", "The graph was misread. Look again."),
    "value": ("Энэ нь функцийн утга, уламжлал биш.", "That is a value of the function, not a derivative."),
    "slope-only": ("Энэ нь зөвхөн графикийн налалт. Дүрмийн бусад хэсэг дутуу байна.", "That is only the slope of the graph. The rest of the rule is missing."),
    "structure": ("Томьёогоор утга бодоход хамгийн сүүлд ямар үйлдэл хийхийг хараарай.", "Look at the operation that is done last when a value is worked out."),
    "swapped": ("Хоёр тоог сольжээ.", "The two numbers are swapped."),
    "claim": ("Тодорхой функц авч шалгаарай.", "Test it with a definite function."),
})
x = sp.Symbol("x")
G6 = (-6, 6)


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def E_(t, v, case):
    """$t$ with the ending of the whole number read last in it: E_("f'(3)", 3, "acc")."""
    return f"${t}$-{W(abs(v), case).rsplit('-', 1)[1]}"


def pol(c, v="x"):
    """Coefficients, highest first, as a textbook prints them."""
    d, out = len(c) - 1, ""
    for i, a in enumerate(c):
        a, k = Q(a), d - i
        if a == 0:
            continue
        b = "" if k == 0 else v if k == 1 else f"{v}^{k}"
        m = rat(abs(a)) if k == 0 or abs(a) != 1 else ""
        out += (("-" if a < 0 else "") if not out else (" - " if a < 0 else " + ")) + m + b
    return out or "0"


def xm(a, v="x"):
    """x - a as printed."""
    return f"{v} {sg(-Q(a))}" if a else v


def br(v):
    """A number after a multiplication sign: in brackets when it is negative."""
    return f"({rat(v)})" if Q(v) < 0 else rat(v)


def xs(*v):
    return "$" + ",\\ ".join(f"x = {a if isinstance(a, str) else rat(a)}" for a in v) + "$"


def pit(q):
    """q times pi."""
    q = Q(q)
    t = ("" if q.p == 1 else str(q.p)) + "\\pi"
    return t if q.q == 1 else F(t, q.q)


def through(rows):
    """A polynomial with the given values: {x: (f, f') or (f, f', f'')}. Every table is checked on a real function."""
    k = sum(map(len, rows.values()))
    c = sp.symbols(f"c0:{k}")
    p = sum(a * x**i for i, a in enumerate(c))
    s = sp.solve([sp.diff(p, x, j).subs(x, a) - Q(v) for a, vs in rows.items() for j, v in enumerate(vs)], c)
    return sp.expand(p.subs(s))


def dv(e, a, k=1):
    """The k-th derivative of e at x = a, worked out by sympy from the function itself."""
    return sp.nsimplify(sp.diff(e, x, k).subs(x, a))


def eq(e, a, v, k=1):
    """A check: the k-th derivative of the expression e at a is v."""
    return f"Eq(diff({e}, x, {k}).subs(x, {S(a)}), {S(v)})"


def ip(p, t):
    """A broken line at t."""
    return next(Q(b) + Q(d - b, c - a) * (Q(t) - a) for (a, b), (c, d) in zip(p, p[1:]) if a <= t <= c)


def sl(p, t):
    """Its slope at t, which may not be a corner."""
    return next(Q(d - b, c - a) for (a, b), (c, d) in zip(p, p[1:]) if a < t < c)


def fl(p):
    return [[(float(a), float(b)) for a, b in p]]


def num(e):
    """A sympy expression as a plain function for drawing."""
    return lambda t: float(e.subs(x, t))


def tang(m, a, v):
    """The dashed tangent of slope m through (a, v)."""
    return (float(m), float(Q(v) - Q(m) * Q(a)), None, True)


def sq(v):
    """A number as the base of a power: in brackets when it is negative or a fraction."""
    v = Q(v)
    return rat(v) if v > 0 and v.denominator == 1 else f"\\left({rat(v)}\\right)"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Үржвэрийн дүрэм", "The product rule"),
         ("Үржигдэхүүн бүр ээлжлэн өөрчлөгдөж, гарсан гишүүд нэмэгдэнэ.", "Each factor takes its turn to change, and the terms are added."),
         ("Үржвэрийн уламжлалыг томьёо, зураг, графикаас олж, дутуу тоог сэргээх.", "Find the derivative of a product from a formula, a picture or a graph, and recover a missing number."),
         ("$(fg)' = f'g + fg'$. Гурван үржигдэхүүнтэй бол гурван гишүүн гарна.", "$(fg)' = f'g + fg'$. Three factors give three terms."))


def strips_fig(f, g, df, dg, d=0.42):
    a, b = float(f), float(g)
    u, v = df * d, dg * d
    p = {"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b), "E": (a + u, 0), "F": (a + u, b), "G": (a + u, b + v), "H": (a, b + v), "I": (0, b + v),
         "m1": (a + u + .95, b / 2), "m2": (a / 2, b + v + .42), "m3": (a + u + 1.05, b + v + .3), "n1": (a / 2, -.45), "n2": (-.65, b / 2)}
    return geo_fig(p, [polygon("B", "E", "F", "C", fill=True), polygon("D", "C", "H", "I", fill=True), polygon("A", "B", "C", "D"), polygon("C", "F", "G", "H", color="blue"),
                       note("m1", f"{df*g}Δx"), note("m2", f"{f*dg}Δx"), note("m3", f"{df*dg}(Δx)²"), note("n1", "f(x)"), note("n2", "g(x)")], height=190)


@A.kind("figure", 1, [(5, 4, 3, 2), (6, 3, 2, 4), (7, 4, 2, 3)])
def _(f, g, df, dg):
    a, b, c = df * g, f * dg, df * dg
    return P("Тэгш өнцөгтийн талууд $f(x)$ ба $g(x)$. $x$-ийг $\\Delta x$-ээр ихэсгэхэд талбайд нэмэгдсэн гурван хэсгийн талбайг зурагт бичжээ. Тэгш өнцөгтийн талбайн уламжлал $(f(x)g(x))'$ энэ $x$ дээр хэдтэй тэнцүү вэ?", "The sides of a rectangle are $f(x)$ and $g(x)$. When $x$ grows by $\\Delta x$, three pieces are added to the area. Their areas are written in the figure. What is the derivative $(f(x)g(x))'$ of the area at this $x$?",
             n(a + b), [(n(a + b + c), "half-product", ("Булангийн хэсэг $(\\Delta x)^2$-тай пропорционал. $\\Delta x$-д хуваагаад $\\Delta x \\to 0$ гэвэл тэр хэсэг алга болно.", "The corner is proportional to $(\\Delta x)^2$. After dividing by $\\Delta x$ it vanishes as $\\Delta x \\to 0$.")), (n(c), "split-product", ("Энэ нь зөвхөн булангийн хэсэг, өөрөөр хэлбэл $f'g'$. Тэр нь хязгаарт алга болно.", "That is only the corner, $f'g'$. It vanishes in the limit.")), (n(a), "half-product"), (n(b), "half-product")],
             (f"${a}\\Delta x + {b}\\Delta x + {c}(\\Delta x)^2$ талбайг $\\Delta x$-д хуваахад ${a} + {b} + {c}\\Delta x$. $\\Delta x \\to 0$ үед ${a} + {b} = {a+b}$.", f"${a}\\Delta x + {b}\\Delta x + {c}(\\Delta x)^2$ divided by $\\Delta x$ is ${a} + {b} + {c}\\Delta x$. As $\\Delta x \\to 0$ this gives ${a} + {b} = {a+b}$."),
             ("Нэмэгдсэн талбайг $\\Delta x$-д хуваагаад $\\Delta x \\to 0$ гэж аваарай.", "Divide the added area by $\\Delta x$ and let $\\Delta x \\to 0$."),
             [eq(f"({f}+{df}*x)*({g}+{dg}*x)", 0, a + b)], fig=strips_fig(f, g, df, dg))


@A.kind("reverse", 2, [("g'", (2, 5, 3, -1), (4, 3, -2, 4)), ("f'", (4, 1, -2, 3), (3, -2, 5, 4)), ("g", (2, -1, 4, 6), (6, 5, -3, 2))])
def _(miss, r1, r2):
    pr = lambda r: r[2] * r[1] + r[0] * r[3]
    i = {"g": 1, "f'": 2, "g'": 3}[miss]
    f, g, df, dg = map(Q, r2)
    v, p2 = Q(r2[i]), Q(pr(r2))
    assert dv(through({1: (r1[0], r1[2]), 2: (f, df)}) * through({1: (r1[1], r1[3]), 2: (g, dg)}), 2) == p2
    k, rest, eqn = {"f'": (g, f * dg, f"f'(2) \\cdot {br(g)} {sg(f*dg)} = {rat(p2)}"),
                    "g'": (f, df * g, f"{rat(df*g)} + {br(f)} \\cdot g'(2) = {rat(p2)}"),
                    "g": (df, f * dg, f"{rat(df)}g(2) {sg(f*dg)} = {rat(p2)}")}[miss]  # k*? + rest = p2
    assert k * v + rest == p2
    row = [*map(n, r2)]
    row[i] = "?"
    t = table(["$x$", "$f(x)$", "$g(x)$", "$f'(x)$", "$g'(x)$", "$p'(x)$"], [["$1$", *map(n, r1), n(pr(r1))], ["$2$", *row, n(p2)]])
    return P(f"$p(x) = f(x)g(x)$. Хүснэгтийн дутуу тоог олоорой.{t}", f"$p(x) = f(x)g(x)$. Find the missing number in the table.{t}",
             n(v), [(n(p2 / k), "half-product"), (n((p2 + rest) / k), "sign", ("Мэдэгдэж буй гишүүнийг нөгөө тал руу шилжүүлэхэд тэмдэг нь солигдоно.", "The known term changes its sign when it goes to the other side.")), (n(-v), "sign")],
             (f"$p' = f'g + fg'$ тул ${eqn}$. Эндээс дутуу тоо ${rat(v)}$.", f"Since $p' = f'g + fg'$, ${eqn}$. The missing number is ${rat(v)}$."),
             ("$x = 2$ мөрөнд үржвэрийн дүрмийг тэгшитгэл болгож бичээрэй.", "Write the product rule as an equation for the row $x = 2$."), [f"Eq({S(k)}*({S(v)}) + ({S(rest)}), {S(p2)})", f"Eq({r1[2]*r1[1]} + {r1[0]*r1[3]}, {pr(r1)})"])


@A.kind("reverse", 2, [(5, 7), (-1, 2), (4, -3)])
def _(p, q):
    a = p - 2
    b = q - a
    T = lambda u, v: f"$({u},\\ {v})$"
    return P(f"$f(x) = (x^2 + ax + b)e^x$ функцийн уламжлал $f'(x) = ({pol([1, p, q])})e^x$. $(a,\\ b)$ хосыг олоорой.", f"The derivative of $f(x) = (x^2 + ax + b)e^x$ is $f'(x) = ({pol([1, p, q])})e^x$. Find the pair $(a,\\ b)$.",
             T(a, b), [(T(p, q), "half-product", ("Хаалтын уламжлалаас гарах $2x + a$ гишүүнийг тооцоогүй байна.", "The part $2x + a$, from the derivative of the bracket, was not counted.")), (T(a, q), "half-product", ("Сул гишүүнд $a$ бас нэмэгддэг: $a + b$.", "The constant term also receives $a$: it is $a + b$.")), (T(p + 2, q + p + 2), "sign", ("Коэффициентийг буцааж олохдоо хасахын оронд нэмжээ.", "Going back, numbers were added where they must be subtracted."))],
             (f"$f'(x) = (2x + a)e^x + (x^2 + ax + b)e^x = (x^2 + (a + 2)x + a + b)e^x$. $a + 2 = {p}$, $a + b = {q}$ тул $a = {a}$, $b = {b}$.", f"$f'(x) = (2x + a)e^x + (x^2 + ax + b)e^x = (x^2 + (a + 2)x + a + b)e^x$. From $a + 2 = {p}$, $a + b = {q}$ we get $a = {a}$, $b = {b}$."),
             ("Уламжлалыг олоод $e^x$-ийг хаалтын гадна гаргаж, коэффициентүүдийг тэнцүүлээрэй.", "Differentiate, take $e^x$ out as a factor and compare the coefficients."), [f"Eq(simplify(diff((x**2+({a})*x+({b}))*exp(x), x) - (x**2+({p})*x+({q}))*exp(x)), 0)"])


def _find(seed, want):
    """Two waves c + a sin(w x + s) and four whole x of which exactly one makes fg rise, in the way want = (f > 0, f' > 0, g > 0, g' > 0).
    At each of the four x the terms f'g and fg' have the same sign, and no height or slope is close to zero."""
    import itertools
    import random
    r = random.Random(seed)

    def at(w, t):
        c, a, u, s = w
        return c + a * math.sin(u * t + s), a * u * math.cos(u * t + s)
    while True:
        F_, G_ = [(round(r.uniform(-1, 1), 1), round(r.uniform(3, 4), 1), round(r.uniform(.5, .95), 2), round(r.uniform(0, 6.2), 1)) for _ in "fg"]
        good = {}
        for t in range(-5, 6):
            (f, df), (g, dg) = at(F_, t), at(G_, t)
            if min(abs(f), abs(g)) >= 0.9 and min(abs(df), abs(dg)) >= 0.75 and f * dg * df * g > 0:
                good[t] = (df * g > 0, (f > 0, df > 0, g > 0, dg > 0))
        for t in [t for t in good if good[t] == (True, want)]:
            for m in itertools.combinations([u for u in good if not good[u][0]], 3):
                X = sorted([t, *m])
                if min(b - a for a, b in zip(X, X[1:])) >= 2 and len({good[u][1] for u in m}) >= 2:
                    return F_, G_, X, t


@A.kind("figure", 3, [(1, (False, False, False, False)), (5, (False, True, True, False)), (9, (True, False, False, True))])
def _(seed, want):
    F_, G_, X, r = _find(seed, want)
    f, g = [(lambda t, w=w: w[0] + w[1] * math.sin(w[2] * t + w[3])) for w in (F_, G_)]
    d = lambda h, t: (h(t + 1e-4) - h(t - 1e-4)) / 2e-4
    pw = [round(1e4 * d(lambda u: f(u) * g(u), t)) for t in X]
    assert [t for t, v in zip(X, pw) if v > 0] == [r]
    s = {t: (f(t) > 0, d(f, t) > 0, g(t) > 0, d(g, t) > 0) for t in X}
    SM, UM, SE, UE = ("сөрөг", "эерэг"), ("буурч", "өсөж"), ("negative", "positive"), ("falling", "rising")
    say = lambda t: (f"$x = {t}$ үед $f$ нь {SM[s[t][0]]} бөгөөд {UM[s[t][1]]}, $g$ нь {SM[s[t][2]]} бөгөөд {UM[s[t][3]]} байна.",
                     f"At $x = {t}$ the function $f$ is {SE[s[t][0]]} and {UE[s[t][1]]}, and $g$ is {SE[s[t][2]]} and {UE[s[t][3]]}.")
    L = "$, $".join(map(str, X))
    return P(f"Зурагт $f$ (улбар шар) ба $g$ (цэнхэр) функцийн графикийг өгчээ. $p(x) = f(x)g(x)$. ${L}$ тоонуудын зөвхөн нэг нь $p'(x) > 0$ нөхцөлийг хангана. Тэр $x$-ийг олоорой.", f"The figure shows the graphs of $f$ (orange) and $g$ (blue), and $p(x) = f(x)g(x)$. Only one of the numbers ${L}$ satisfies $p'(x) > 0$. Find that $x$.",
             f"$x = {r}$", [(f"$x = {t}$", "misread", (say(t)[0] + " $f'g$ ба $fg'$ хоёулаа сөрөг.", say(t)[1] + " Both $f'g$ and $fg'$ are negative.")) for t in X if t != r],
             (say(r)[0] + f" $f'g > 0$, $fg' > 0$ тул $p'({r}) > 0$. Бусад гурван утганд хоёр гишүүн хоёулаа сөрөг.", say(r)[1] + f" So $f'g > 0$, $fg' > 0$ and $p'({r}) > 0$. At the other three numbers both terms are negative."),
             ("$p' = f'g + fg'$. Өндөр ба налалтын тэмдгийг л хараарай, тоо хэрэггүй.", "$p' = f'g + fg'$. Look only at the signs of the heights and slopes. No numbers are needed."),
             [f"Eq(Max{tuple(pw)}, {pw[X.index(r)]})", f"{sorted(pw)[-2]} < 0", f"{max(pw)} > 0"], fig=plane(x=G6, y=G6, **two(curve(f, G6, G6), curve(g, G6, G6))))


@A.kind("find-the-mistake", 3, [(4, ("Тэмүүлэн", "Temuulen")), (-2, ("Номин", "Nomin")), (7, ("Ананд", "Anand"))])
def _(b, nm):
    r = Q(2 - 2 * b, 3)
    z = Q(-2 * b, 3)
    s = lambda *v: xs(*sorted(v))
    return P(f"$f(x) = x^2$, $g(x) = {lin(1, b)}$. {nm[0]} $(fg)' = f'g'$ гэсэн буруу дүрэм хэрэглэв. Гэтэл $x$-ийн зарим утганд түүний хариу зөв гарчээ. Тийм бүх $x$-ийг олоорой.", f"$f(x) = x^2$, $g(x) = {lin(1, b)}$. {nm[1]} used the wrong rule $(fg)' = f'g'$. Still, for some values of $x$ the result was correct. Find all such $x$.",
             s(0, r), [(s(r), "missing", ("$x$-д хуваахад $x = 0$ шийд алдагдсан.", "Dividing by $x$ lost the solution $x = 0$.")), (s(0, z), "value", ("Эдгээр нь зөв уламжлал тэг болох $x$. Хоёр хариуг хооронд нь тэнцүүлнэ.", "Those make the correct derivative zero. Set the two results equal to each other.")), (s(0, -r), "sign")],
             (f"Буруу дүрмээр $f'g' = 2x$. Зөв уламжлал $(x^3 {sg(b)}x^2)' = 3x^2 {sg(2*b)}x$. Тэнцүүлбэл $3x^2 {sg(2*b-2)}x = 0$, эндээс $x = 0$ эсвэл $x = {rat(r)}$.", f"The wrong rule gives $f'g' = 2x$. The correct derivative is $(x^3 {sg(b)}x^2)' = 3x^2 {sg(2*b)}x$. Setting them equal gives $3x^2 {sg(2*b-2)}x = 0$, so $x = 0$ or $x = {rat(r)}$."),
             ("Зөв уламжлал ба буруу хариуг тэнцүүлж тэгшитгэл зохиогоорой.", "Write an equation: the correct derivative equals the wrong result."), [f"Eq(solveset(diff(x**2*(x+({b})), x) - 2*x, x), FiniteSet(0, {S(r)}))"])


@A.kind("modelling", 3, [(50, 20, 30, 2), (30, 10, 20, 1), (40, 40, 30, 1)])
def _(a, b, c, r):
    v = -(a * b + b * c + c * a) * r
    assert dv((a - r * x) * (b - r * x) * (c - r * x), 0) == v
    N = lambda t: f"${big(t)}$"
    return P(f"Зурагт тэгш өнцөгт параллелепипед хэлбэртэй мөсийг дүрсэлжээ. Мөс хайлахад урт, өргөн, өндөр нь тус бүрдээ цагт ${r}$ см-ээр багасна. Энэ агшинд эзлэхүүн нь ямар хурдтай өөрчлөгдөж байгааг см³/цаг нэгжээр олоорой. Багасаж байвал хасах тэмдэгтэй бичээрэй.", f"The figure shows a rectangular block of ice. As it melts, its length, width and height each get smaller by ${r}$ cm per hour. Find the rate of change of its volume at this moment, in cm³ per hour. Write a negative number for a decrease.",
             N(v), [(N(-r**3), "split-product", ("Гурван уламжлалыг хооронд нь үржүүлжээ. Ээлж бүрт зөвхөн нэг хэмжээс өөрчлөгдөнө.", "The three derivatives were multiplied together. Only one side changes in each turn.")), (N(-a * b * c * r), "value", ("Эзлэхүүнийг хурдаар үржүүлжээ. Уламжлал гурван гишүүний нийлбэр байна.", "The volume was multiplied by the rate. The derivative is a sum of three terms.")), (N(2 * v), "half-product", ("Нүүр бүрийг хоёр удаа тооцжээ. Уламжлалд үржвэр бүр нэг л удаа орно.", "Every face was counted twice. Each product appears only once in the derivative.")), (N(-v), "sign")],
             (f"$V = abc$ тул $V' = a'bc + ab'c + abc'$. Гурван уламжлал бүгд $-{r}$: $V' = -{r} \\cdot ({b*c} + {a*c} + {a*b}) = {big(v)}$.", f"From $V = abc$, $V' = a'bc + ab'c + abc'$. All three derivatives are $-{r}$: $V' = -{r} \\cdot ({b*c} + {a*c} + {a*b}) = {big(v)}$."),
             ("Гурван үржигдэхүүний үржвэрийн уламжлал гурван гишүүнтэй.", "The derivative of a product of three factors has three terms."), [eq(f"({a}-{r}*x)*({b}-{r}*x)*({c}-{r}*x)", 0, v)],
             fig=tuple(box_fig(a, b, c, labels=(f"{a} {u}", f"{b} {u}", f"{c} {u}")) for u in ("см", "cm")))


# a factor u with u(a) = 0; g is a parabola with vertex (h, k) through the marked point (a, v)
ZF = [("x^2 - 9", x**2 - 9, 3, -2, (1, 2)), ("x^2 - 4x", x**2 - 4 * x, 4, 3, (0, -3)), ("x^3 + 8", x**3 + 8, -2, 2, (1, -2))]


@A.kind("figure", 2, [0, 1, 2])
def _(i):
    ut, u, a, v, (h, k) = ZF[i]
    g = k + Q(v - k, (a - h) ** 2) * (x - h) ** 2
    du = dv(u, a)
    r = du * v
    assert u.subs(x, a) == 0 and g.subs(x, a) == v and dv(u * g, a) == r
    return P(f"Зурагт $g$ функцийн графикийг өгчээ. $f(x) = ({ut})g(x)$ бол {E_(f"f'({a})", a, 'acc')} олоорой.", f"The figure shows the graph of $g$. If $f(x) = ({ut})g(x)$, find $f'({a})$.",
             n(r), [(n(v), "half-product", (f"Энэ нь $g({a})$. Түүнийг нэгдүгээр үржигдэхүүний уламжлалаар үржүүлнэ.", f"That is $g({a})$. It has to be multiplied by the derivative of the first factor.")), (n(du), "half-product", (f"Энэ нь зөвхөн нэгдүгээр үржигдэхүүний уламжлал. Түүнийг $g({a})$ утгаар үржүүлнэ.", f"That is only the derivative of the first factor. It has to be multiplied by $g({a})$.")), (n(0), "value", (f"Энэ нь $f({a})$, функцийн утга. Уламжлал нь тэг биш.", f"That is $f({a})$, the value of the function. The derivative is not zero.")), (n(-r), "sign")],
             (f"$f'(x) = ({ut})'g(x) + ({ut})g'(x)$. $x = {a}$ үед хоёр дахь гишүүн тэг тул $f'({a}) = {rat(du)} \\cdot {br(v)} = {rat(r)}$.", f"$f'(x) = ({ut})'g(x) + ({ut})g'(x)$. At $x = {a}$ the second term is zero, so $f'({a}) = {rat(du)} \\cdot {br(v)} = {rat(r)}$."),
             (f"$x = {a}$ үед ${ut}$ хэдтэй тэнцүү вэ? $g'({a})$ хэрэгтэй юу?", f"What is ${ut}$ at $x = {a}$? Is $g'({a})$ needed?"), [eq(f"({u})*({g})", a, r)],
             fig=plane(x=G6, y=G6, paths=curve(num(g), G6, G6), points=[(a, v)]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Ногдворын дүрэм", "The quotient rule"),
         ("Хүртвэрийн дарааллыг анхаараарай. Хуваарийн квадрат үргэлж эерэг.", "Mind the order in the numerator. The square of the denominator is always positive."),
         ("Ногдворын уламжлалыг олж, тэмдгийг нь хүртвэрээс уншиж, утгыг нь тайлбарлах.", "Find the derivative of a quotient, read its sign from the numerator, and say what it means."),
         ("$\\left(\\frac{f}{g}\\right)' = \\frac{f'g - fg'}{g^2}$. Тэмдгийг нь хүртвэр шийднэ.", "$\\left(\\frac{f}{g}\\right)' = \\frac{f'g - fg'}{g^2}$. The numerator decides the sign."))


@B.kind("reverse", 1, [(3, 5, 2), (2, 9, 1), (-1, 2, 3)])
def _(a, b, d):
    k = b - a * d
    D = f"({lin(1, d)})^2"
    m = "-" if a == -1 else str(a)
    work = f"$f'(x) = {F(f'{m}({lin(1, d)}) - ({lin(a, b)})', D)} = {F(rat(a*d-b), D)}$"
    return P(f"$f(x) = {F(lin(a, b), lin(1, d))}$ ба $g(x) = {F('k', lin(1, d))}$ функцүүдийн уламжлал бүх $x \\ne {-d}$ дээр тэнцүү. $k$-г олоорой.", f"The functions $f(x) = {F(lin(a, b), lin(1, d))}$ and $g(x) = {F('k', lin(1, d))}$ have equal derivatives for every $x \\ne {-d}$. Find $k$.",
             n(k), [(n(-k), "quotient-order"), (n(b), "half-product", ("$f$-ийн хүртвэр дэх $x$-тэй гишүүн ч уламжлалд нөлөөлнө.", "The term with $x$ in the numerator of $f$ also affects the derivative.")), (n(-a * d - b), "sign", ("Хасах тэмдгийн араас хаалт нээхэд хаалтын доторх тогтмол гишүүний тэмдэг бас солигдоно.", "When the bracket after the minus sign is expanded, the constant term changes its sign too.")), (n(a), "half-product", ("Энэ нь зөвхөн $f$-ийн хүртвэрийн уламжлал.", "That is only the derivative of the numerator of $f$."))],
             (f"{work}, $g'(x) = {F('-k', D)}$. Иймд $-k = {a*d-b}$, $k = {k}$.", f"{work}, $g'(x) = {F('-k', D)}$. So $-k = {a*d-b}$, $k = {k}$."),
             ("Хоёр уламжлалын хуваарь ижил. Хүртвэрүүдийг нь жишээрэй.", "The two derivatives have the same denominator. Compare the numerators."), [f"Eq(simplify(diff(({a}*x+({b}))/(x+({d})) - ({k})/(x+({d})), x)), 0)"])


@B.kind("find-the-mistake", 2, [(12, 3, ("Номин", "Nomin")), (-15, -3, ("Тэнүүн", "Tenuun")), (4, 8, ("Сувд", "Suvd"))])
def _(w, r, nm):
    g = Q(w, r)
    return P(f"$h(x) = \\frac{{f(x)}}{{g(x)}}$. {nm[0]} $h'(2)$ утгыг ногдворын дүрмээр бодохдоо ганц алдаа гаргав: хуваарийг квадрат зэрэгт дэвшүүлэхээ мартжээ. Түүнд ${w}$ гарсан ч зөв нь $h'(2) = {r}$. $g(2)$ хэдтэй тэнцүү вэ?", f"$h(x) = \\frac{{f(x)}}{{g(x)}}$. {nm[1]} worked out $h'(2)$ with the quotient rule and made only one mistake, forgetting to square the denominator. The result was ${w}$, but in fact $h'(2) = {r}$. What is $g(2)$?",
             n(g), [(n(1 / g), "swapped", ("Харьцааг урвуу авчээ.", "The ratio is upside down.")), (n(w - r), "no-square", ("Хоёр хариуг хасах биш, хуваана.", "The two results must be divided, not subtracted.")), (n(g * g), "no-square", ("Энэ нь $g(2)$ утгын квадрат.", "That is the square of $g(2)$.")), (n(w * r), "no-square", ("Хоёр хариуг үржүүлэх биш, хуваана.", "The two results must be divided, not multiplied."))],
             (f"Дүрмийн хүртвэрийг $N$ гэвэл $\\frac{{N}}{{g(2)}} = {w}$, $\\frac{{N}}{{(g(2))^2}} = {r}$. Эхнийхийг нь хоёр дахьд нь хуваахад $g(2) = {rat(g)}$.", f"Let $N$ be the numerator of the rule. Then $\\frac{{N}}{{g(2)}} = {w}$, $\\frac{{N}}{{(g(2))^2}} = {r}$. Dividing the first by the second gives $g(2) = {rat(g)}$."),
             ("Буруу ба зөв хариуг ижил хүртвэртэй хоёр бутархай болгож бичээрэй.", "Write the wrong and the right result as two fractions with the same numerator."), [f"Eq(solveset({w}*x - {r}*x**2, x), FiniteSet(0, {S(g)}))"])


@B.kind("multi-step", 2, [(3, 1), (5, 2), (8, -1)])
def _(c, d):
    e = (x**2 + c) / (x - d)
    r1, r2 = sorted(int(t) for t in sp.solve(x**2 - 2 * d * x - c, x))
    good = [t for t in range(r1, r2 + 1) if t != d and dv(e, t) < 0]
    assert all(dv(e, t) >= 0 for t in range(-12, 13) if t != d and t not in good)
    q = pol([1, -2 * d, -c])
    D = f"({xm(d)})^2"
    work = f"$f'(x) = {F(f'2x({xm(d)}) - ({pol([1, 0, c])})', D)} = {F(q, D)}$"
    return P(f"$f(x) = {F(pol([1, 0, c]), xm(d))}$. $f'(x) < 0$ байх бүх бүхэл $x$-ийг олоорой.", f"$f(x) = {F(pol([1, 0, c]), xm(d))}$. Find all integers $x$ for which $f'(x) < 0$.",
             xs(*good), [(xs(*sorted([*good, d])), "missing", (f"$x = {d}$ үед хуваарь тэг тул функц ч, уламжлал ч байхгүй.", f"At $x = {d}$ the denominator is zero, so there is no function value and no derivative.")), (xs(r1, *good, r2), "sign", ("Захын хоёр тоон дээр уламжлал яг тэг. Тэг нь сөрөг биш.", "At the two end numbers the derivative is exactly zero, which is not negative.")), (xs(*[t for t in good if t > d]), "missing", ("Энэ нь хуваарийг тэг болгох тооны баруун талын хэсэг. Зүүн талд нь ч бий.", "That is only the part to the right of the zero of the denominator. There is a part to the left too."))],
             (f"{work}. Хуваарь эерэг. ${q} < 0$ нь ${r1} < x < {r2}$ үед биелнэ. Эндээс хуваарийг тэг болгодог $x = {d}$ утгыг хасна.", f"{work}. The denominator is positive, and ${q} < 0$ holds for ${r1} < x < {r2}$. Leave out $x = {d}$, which makes the denominator zero."),
             ("Уламжлалын тэмдгийг хүртвэр шийднэ. Дараа нь тодорхойлогдох мужийг шалгаарай.", "The numerator decides the sign. Then check the domain."), [f"Eq(expand(2*x*(x-({d}))-(x**2+{c})), x**2-({2*d})*x-{c})", *[f"diff((x**2+{c})/(x-({d})), x).subs(x, {t}) < 0" for t in good], *[f"Eq(diff((x**2+{c})/(x-({d})), x).subs(x, {t}), 0)" for t in (r1, r2)]])


@B.kind("modelling", 2, [
    (1200000, 8000, 200, ("Тосгонд $8000$ хүн амьдардаг бөгөөд хүн ам жилд $200$-аар өсөж байна. Одоо өдөрт $1\\,200\\,000$ литр ус нийлүүлдэг. Нэг хүнд ногдох ус энэ агшинд өөрчлөгдөхгүй байхын тулд өдрийн нийлүүлэлтийг жилд хэдэн литрээр өсгөх вэ?",
                         "A town has $8000$ people and the number is growing by $200$ a year. The water supply is now $1\\,200\\,000$ litres a day. By how many litres a year must the daily supply grow so that the water per person is not changing at this moment?")),
    (4800, 800, 20, ("Сургуульд $800$ сурагч сурдаг бөгөөд тоо нь жилд $20$-иор нэмэгдэж байна. Номын санд $4800$ ном бий. Нэг сурагчид ногдох номын тоо энэ агшинд өөрчлөгдөхгүй байхын тулд номын тоог жилд хэдээр нэмэх вэ?",
                     "A school has $800$ pupils and the number is growing by $20$ a year. Its library has $4800$ books. By how many books a year must the library grow so that the number of books per pupil is not changing at this moment?")),
    (60000, 12000, 300, ("Хороололд $12\\,000$ хүн амьдардаг бөгөөд хүн ам жилд $300$-аар өсөж байна. Ногоон байгууламжийн талбай $60\\,000$ м². Нэг хүнд ногдох ногоон талбай энэ агшинд өөрчлөгдөхгүй байхын тулд түүнийг жилд хэдэн м²-аар нэмэх вэ?",
                         "A district has $12\\,000$ people and the number is growing by $300$ a year. It has $60\\,000$ m² of green space. By how many m² a year must the green space grow so that the green space per person is not changing at this moment?"))])
def _(f, g, dg, st):
    r = f * dg // g
    N = lambda v: f"${big(v)}$"
    assert dv((f + r * x) / (g + dg * x), 0) == 0 and r * g == f * dg
    fr = F(big(f) + ' \\cdot ' + str(dg), big(g))
    return P(*st, N(r), [(N(dg), "swapped", ("Хоёр хэмжигдэхүүн ижил тоогоор биш, өөрийнхөө хэмжээнд пропорционал өсөх ёстой.", "The two quantities must not grow by the same number. Each must grow in proportion to its size.")), (N(f // g), "value", ("Энэ нь одоо нэг хүнд ногдож буй хэмжээ.", "That is the present amount for one person.")), (N(f // dg), "swapped", ("Нийт хэмжээг жилийн өсөлтөд нь биш, хүний тоонд хуваана.", "Divide the total by the number of people, not by their yearly growth."))],
             (f"Нийт хэмжээг $f$, хүний тоог $g$ гэе. $\\frac{{f}}{{g}}$ харьцааны уламжлал тэг байх ёстой: $f'g - fg' = 0$. $f' = \\frac{{fg'}}{{g}} = {fr} = {big(r)}$.", f"Let $f$ be the total and $g$ the number of people. The derivative of $\\frac{{f}}{{g}}$ must be zero: $f'g - fg' = 0$. So $f' = \\frac{{fg'}}{{g}} = {fr} = {big(r)}$."),
             ("Нийт хэмжээг $f$, хүний тоог $g$ гэвэл $\\frac{f}{g}$ харьцааны уламжлал хэзээ тэг болох вэ?", "Let $f$ be the total and $g$ the number of people. When is the derivative of $\\frac{f}{g}$ zero?"), [f"Eq(diff(({f}+{r}*x)/({g}+{dg}*x), x).subs(x, 0), 0)"])


# f(x) = x(h + k(x - x0)^2): f(x)/x is flat only at x0
RAY = [(4, Q(3, 2), Q(-1, 10), (2, 4, 5.3, 7), "B"), (3, Q(1, 2), Q(1, 8), (1, 3, 4.6, 5.5), "B"), (5, Q(6, 5), Q(-1, 20), (1.6, 3.2, 5, 7.4), "C")]


@B.kind("figure", 3, [0, 1, 2])
def _(i):
    x0, h, k, X, L = RAY[i]
    f = x * (h + k * (x - x0) ** 2)
    fn = num(f)
    q = sp.diff(sp.expand(f / x), x)
    assert sp.solve(q, x) == [x0] and X["ABCD".index(L)] == x0
    assert all(abs(float(q.subs(x, t))) > 0.05 for t in X if t != x0) and all(0 < fn(t) < 8 for t in X)
    return P("Зурагт $f$ функцийн график ба $A$, $B$, $C$, $D$ цэгүүдийг өгчээ. $h(x) = \\frac{f(x)}{x}$ функцийн уламжлал энэ дөрвөн цэгийн зөвхөн нэгнийх нь $x$ дээр тэг болно. Тэр цэгийн үсгийг бичээрэй.", "The figure shows the graph of $f$ with the points $A$, $B$, $C$, $D$. The derivative of $h(x) = \\frac{f(x)}{x}$ is zero at the $x$ of only one of these four points. Write the letter of that point.",
             f"${L}$", [(f"${c}$", "misread", (f"Координатын эхээс ${c}$ цэг хүртэл шулуун татаарай. Тэр шулуун графикийг шүргэхгүй, огтолно.", f"Draw the line from the origin to ${c}$. It cuts the graph there and does not touch it.")) for c in "ABCD" if c != L],
             (f"$h'(x) = \\frac{{xf'(x) - f(x)}}{{x^2}}$ тэг бол $f'(x) = \\frac{{f(x)}}{{x}}$. Баруун тал нь координатын эх ба графикийн цэгийг холбосон шулууны налалт. Иймд шүргэгч нь координатын эхийг дайрах цэгийг хайна. Тийм цэг нь ${L}$.", f"If $h'(x) = \\frac{{xf'(x) - f(x)}}{{x^2}}$ is zero, then $f'(x) = \\frac{{f(x)}}{{x}}$. The right side is the slope of the line from the origin to the point of the graph. So we look for the point where the tangent passes through the origin. That point is ${L}$."),
             ("$h'(x) = 0$ нөхцөлөөс $f'(x)$-ийг илэрхийлж, геометр утгыг нь олоорой.", "From $h'(x) = 0$ express $f'(x)$ and find what it means in the picture."), [f"Eq(solveset(diff({h}+({S(k)})*(x-{x0})**2, x), x), FiniteSet({x0}))", f"Eq(simplify(diff({f}, x).subs(x, {x0}) - ({f}).subs(x, {x0})/{x0}), 0)"],
             fig=plane(x=(0, 8), y=(0, 8), paths=curve(fn, (0, 8), (0, 8)), points=[(t, fn(t), c) for c, t in zip("ABCD", X)]))


# f is a straight line, g a parabola with the dashed tangent; they cross at P(a, v)
CR = [(2, 4, 1, -1, Q(-1, 4), (4, 2)), (-1, -2, -1, 2, Q(1, 3), (1, 2)), (3, 5, 2, Q(1, 2), Q(-1, 4), (-1, 3))]


@B.kind("figure", 3, [0, 1, 2])
def _(i):
    a, v, mf, mg, c, p2 = CR[i]
    f = v + mf * (x - a)
    g = v + mg * (x - a) + c * (x - a) ** 2
    assert v + mg * (p2[0] - a) == p2[1]
    r = dv(f / g, a)
    assert r == Q(mf - mg) / v
    work = f"h'({a}) = {F(f'{mf} \\cdot {br(v)} - {br(v)} \\cdot {br(mg)}', f'{br(v)}^2')} = {rat(r)}"
    return P(f"Зурагт $f$ шулуун (улбар шар) ба $g$ муруй (цэнхэр) $P$ цэгт огтлолцжээ. Тасархай шулуун нь $g$ муруйн $P$ цэг дээрх шүргэгч. $h(x) = \\frac{{f(x)}}{{g(x)}}$ бол {E_(f"h'({a})", a, 'acc')} олоорой.", f"In the figure the line $f$ (orange) and the curve $g$ (blue) cross at the point $P$. The dashed line is the tangent to $g$ at $P$. If $h(x) = \\frac{{f(x)}}{{g(x)}}$, find $h'({a})$.",
             n(r), [(n(-r), "quotient-order"), (n(mf - mg), "no-square", ("Налалтуудын ялгаврыг функцийн утганд хуваагаагүй байна.", "The difference of the slopes was not divided by the value of the function.")), (n(Q(mf) / mg), "split-product", ("Ногдворын уламжлал $\\frac{f'}{g'}$ биш.", "The derivative of a quotient is not $\\frac{f'}{g'}$.")), (n(1), "value", (f"Энэ нь $h({a})$, функцийн утга.", f"That is $h({a})$, the value of the function."))],
             (f"$f({a}) = g({a}) = {v}$, $f'({a}) = {mf}$, $g'({a}) = {rat(mg)}$. ${work}$.",) * 2,
             ("Огтлолцлын цэг дээр хоёр функцийн утга ямар байх вэ?", "What can you say about the two values at the crossing point?"), [eq(f"({f})/({g})", a, r)],
             fig=plane(x=G6, y=G6, **two(curve(num(f), G6, G6), curve(num(g), G6, G6)), lines=[tang(mg, a, v)], points=[(a, v, "P"), p2, next((a + d, v + mf * d) for d in (-2, 2) if abs(v + mf * d) <= 6)]))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Давхар функцийн дүрэм", "The chain rule"),
         ("Гадаад функцийн уламжлалыг дотоод функцийн утга дээр авч, дотоод функцийн уламжлалаар үржүүлнэ.", "Take the outer derivative at the value of the inner function, then multiply by the inner derivative."),
         ("Давхар функцийн уламжлалыг томьёо, график, хүснэгт, өгүүлбэрээс олох.", "Find the derivative of a composite function from a formula, a graph, a table or a story."),
         ("$(f(g(x)))' = f'(g(x)) \\cdot g'(x)$.", "$(f(g(x)))' = f'(g(x)) \\cdot g'(x)$."))

INNER = ("Энэ нь дотоод функц өөрөө. Түүний уламжлал хэрэгтэй.", "That is the inner function itself. Its derivative is needed.")


@C.kind("stripped-drill", 1, [
    ("\\sqrt{x^2 + 6x}", "\\frac{1}{2\\sqrt{x^2 + 6x}}", "2x + 6", "sqrt(x**2+6*x)", "1/(2*sqrt(x**2+6*x))", "2*x+6",
     [("x^2 + 6x", INNER), ("2x", ("$6x$ гишүүний уламжлалыг мартжээ.", "The derivative of the term $6x$ was forgotten.")), ("x + 3", ("$\\frac{1}{2}$ үржигдэхүүн өмнөх бутархайд аль хэдийн байгаа.", "The factor $\\frac{1}{2}$ is already in the fraction in front."))]),
    ("\\ln(\\sin x)", "\\frac{1}{\\sin x}", "\\cos x", "log(sin(x))", "1/sin(x)", "cos(x)",
     [("\\sin x", INNER), ("-\\cos x", ("$(\\sin x)' = \\cos x$, хасах тэмдэггүй.", "$(\\sin x)' = \\cos x$, with no minus sign.")), ("\\frac{\\cos x}{\\sin x}", ("Логарифмын уламжлал өмнөх бутархайд аль хэдийн орсон.", "The derivative of the logarithm is already in the fraction in front."))]),
    ("e^{\\cos 3x}", "e^{\\cos 3x}", "-3\\sin 3x", "exp(cos(3*x))", "exp(cos(3*x))", "-3*sin(3*x)",
     [("\\cos 3x", INNER), ("-\\sin 3x", ("Косинусын дотор бас $3x$ байгаа. Түүний уламжлал дутуу.", "There is still $3x$ inside the cosine. Its derivative is missing.")), ("3\\sin 3x", ("$(\\cos x)' = -\\sin x$. Хасах тэмдгийг мартжээ.", "$(\\cos x)' = -\\sin x$. The minus sign was forgotten."))])])
def _(f, o, r, sf, so, sr, w):
    return P(f"$\\left({f}\\right)' = {o} \\cdot \\square$. $\\square$ тэмдгийн оронд байх илэрхийллийг бичээрэй.", f"$\\left({f}\\right)' = {o} \\cdot \\square$. Write the expression that belongs in the place of $\\square$.",
             f"${r}$", [(f"${t}$", "no-inner", fb) for t, fb in w],
             (f"Гадаад функцийн уламжлалыг бичсэн байна. Дотоод функцийн уламжлал үлдсэн: ${r}$.", f"The outer derivative is already written. What is left is the derivative of the inner function: ${r}$."),
             ("Гадаад функц нь ямар функц вэ? Дотор нь юу байна вэ?", "What is the outer function? What is inside it?"), [f"Eq(simplify(diff({sf}, x) - ({so})*({sr})), 0)"])


DIVE = [([(0, 0), (2, 20), (6, 20), (10, 0)], 8), ([(0, 0), (4, 20), (7, 20), (10, 5)], 2), ([(0, 0), (4, 25), (8, 15), (10, 0)], 6)]


@C.kind("modelling", 1, [0, 1, 2])
def _(i):
    p, t = DIVE[i]
    m, d = sl(p, t), ip(p, t)
    r = 10 * m
    a, b = next((a, b) for a, b in zip(p, p[1:]) if a[0] < t < b[0])
    fr = F(f'{b[1]} - {a[1]}', f'{b[0]} - {a[0]}')
    return P(f"Зурагт шумбагчийн гүн ($d$, метр) хугацаанаас ($t$, минут) хэрхэн хамаарсныг дүрсэлжээ. Гүн $1$ м-ээр нэмэгдэхэд усны даралт ойролцоогоор $10$ кПа-аар нэмэгддэг. $t = {t}$ үед шумбагчид үйлчлэх даралт минутад хэдэн кПа-аар өөрчлөгдөж байна вэ? Багасаж байвал хасах тэмдэгтэй бичээрэй.", f"The figure shows a diver's depth ($d$, in metres) against time ($t$, in minutes). Water pressure rises by about $10$ kPa for each extra $1$ m of depth. At $t = {t}$, by how many kPa per minute is the pressure on the diver changing? Write a negative number if it is falling.",
             n(r), [(n(m), "no-inner", ("Энэ нь гүний өөрчлөлтийн хурд, минутад метрээр. Метр бүрт ногдох даралтаар үржүүлнэ.", "That is the rate of the depth, in metres per minute. Multiply it by the pressure per metre.")), (n(10 * d), "value", ("Энэ нь тухайн гүн дэх усны даралт, өөрчлөлтийн хурд биш.", "That is the water pressure at this depth, not its rate of change.")), (n(-r), "sign", ("График өсөж байна уу, буурч байна уу?", "Is the graph rising or falling there?"))],
             (f"$t = {t}$ үед гүний өөрчлөлтийн хурд ${fr} = {rat(m)}$ м/мин. Хурдууд үржигдэнэ: $10 \\cdot {br(m)} = {rat(r)}$.", f"At $t = {t}$ the rate of change of the depth is ${fr} = {rat(m)}$ m/min. The rates multiply: $10 \\cdot {br(m)} = {rat(r)}$."),
             ("Гүний өөрчлөлтийн хурдыг графикаас уншаарай.", "Read the rate of change of the depth from the graph."), [f"Eq(10*Rational({b[1]-a[1]},{b[0]-a[0]}), {S(r)})"],
             fig=plane(x=(0, 10), y=(0, 30), xStep=2 if i == 0 else 1, yStep=5, paths=fl(p), points=p, xLabel="t", yLabel="d", data=True))


SELF = [([(-5, 5), (-1, -3), (3, 1), (5, -5)], 4), ([(-4, -2), (0, 4), (4, 2), (6, -4)], 5), ([(-5, -4), (-3, 2), (1, -2), (4, 4)], 2)]


@C.kind("figure", 2, [0, 1, 2])
def _(i):
    p, a = SELF[i]
    u = ip(p, a)
    m1, m2 = sl(p, a), sl(p, u)
    r = m1 * m2
    e = Q(1, 1000)
    assert (ip(p, ip(p, a + e)) - ip(p, ip(p, a - e))) / (2 * e) == r
    return P(f"Зурагт $f$ функцийн графикийг өгчээ. $h(x) = f(f(x))$ бол {E_(f"h'({a})", a, 'acc')} олоорой.", f"The figure shows the graph of $f$. If $h(x) = f(f(x))$, find $h'({a})$.",
             n(r), [(n(m1 * m1), "wrong-place", (f"Гадаад функцийн налалтыг $x = {a}$ дээр биш, $x = f({a})$ дээр уншина.", f"The outer slope is read at $x = f({a})$, not at $x = {a}$.")), (n(m1), "slope-only", ("Энэ нь зөвхөн дотоод функцийн налалт. Гадаад функцийн налалт дутуу.", "That is only the inner slope. The outer slope is missing.")), (n(m2), "no-inner"), (n(m1 + m2), "half-product", ("Хоёр налалтыг нэмэх биш, үржүүлнэ.", "The two slopes are multiplied, not added."))],
             (f"$f({a}) = {rat(u)}$. $h'({a}) = f'({rat(u)}) \\cdot f'({a}) = {rat(m2)} \\cdot {br(m1)} = {rat(r)}$.",) * 2,
             (f"Эхлээд $f({a})$ утгыг олоорой. Гадаад функцийн налалтыг тэр цэгт уншина.", f"First find $f({a})$. The outer slope is read there."), [f"Eq({S(m1)}*{S(m2)}, {S(r)})", f"Eq({S(ip(p, a + e))} - {S(u)}, {S(m1)}/1000)"], fig=plane(x=G6, y=G6, paths=fl(p), points=p))


INV = [(1, 3, Q(2), (0, 1)), (-1, 1, Q(1, 3), (2, 2)), (3, -2, Q(-3, 2), (1, 1))]


@C.kind("figure", 3, [0, 1, 2])
def _(i):
    a, v, m, p2 = INV[i]
    f = v + m * (x - a) + m / 4 * (x - a) ** 2 + m / 20 * (x - a) ** 3
    assert sp.discriminant(sp.diff(f, x) / m, x) < 0 and v + m * (p2[0] - a) == p2[1]  # monotone, so g exists
    e = 1e-5
    t = [float(sp.nsolve(f - (v + k * e), x, a)) for k in (1, -1)]
    assert abs((t[0] - t[1]) / (2 * e) - float(1 / m)) < 1e-6
    r = 1 / m
    return P(f"Зурагт $f$ функцийн график ба түүний $P$ цэг дээрх шүргэгчийг (тасархай) өгчээ. $g$ нь $f$ функцийн урвуу функц, өөрөөр хэлбэл $g(f(x)) = x$. {E_(f"g'({v})", v, 'acc')} олоорой.", f"The figure shows the graph of $f$ and its tangent at the point $P$ (dashed). The function $g$ is the inverse of $f$, so $g(f(x)) = x$. Find $g'({v})$.",
             n(r), [(n(m), "slope-only", (f"Энэ нь $f'({a})$. $f'({a})$ ба $g'({v})$ хоёрын үржвэр $1$ байх ёстой.", f"That is $f'({a})$. The product of $f'({a})$ and $g'({v})$ must be $1$.")), (n(-r), "sign", ("Налалтын урвуу тоог авахад тэмдэг солигдохгүй.", "Taking the reciprocal of a slope does not change its sign.")), (n(a), "value", (f"Энэ нь $g({v})$, функцийн утга.", f"That is $g({v})$, a value of the function."))],
             (f"$g(f(x)) = x$ адилтгалын хоёр талаас уламжлал авбал $g'(f(x)) \\cdot f'(x) = 1$. $f({a}) = {v}$, $f'({a}) = {rat(m)}$ тул $g'({v}) = {rat(r)}$.", f"Differentiating both sides of $g(f(x)) = x$ gives $g'(f(x)) \\cdot f'(x) = 1$. Since $f({a}) = {v}$, $f'({a}) = {rat(m)}$, we get $g'({v}) = {rat(r)}$."),
             ("$g(f(x)) = x$ адилтгалын хоёр талаас уламжлал аваарай.", "Differentiate both sides of $g(f(x)) = x$."), [f"Eq({S(r)}*{S(m)}, 1)", eq(str(f), a, m)],
             fig=plane(x=G6, y=G6, paths=curve(num(f), G6, G6), lines=[tang(m, a, v)], points=[(a, v, "P"), p2]))


@C.kind("reverse", 2, [(1, [9, 12, 4, 2], 12, 3, 2), (1, [5, -4, -8, 1], -8, 2, 3), (2, [7, 3, 4, 1], 4, 4, 3)])
def _(x0, d, v, k, trap):
    pr = [(j + 1) * d[j] for j in range(4)]
    assert [j + 1 for j in range(4) if pr[j] == v] == [k] and d[trap - 1] == v
    t = table(["$x$", *[n(x0 * (j + 1)) for j in range(4)]], [["$f'(x)$", *map(n, d)]])
    rest = [j for j in (1, 2, 3, 4) if j not in (k, trap)]
    fb = lambda j: (f"$k = {j}$ үед $h'({x0}) = {j} \\cdot {br(d[j-1])} = {pr[j-1]}$.", f"For $k = {j}$, $h'({x0}) = {j} \\cdot {br(d[j-1])} = {pr[j-1]}$.")
    ks = f"kf'({'' if x0 == 1 else x0}k)"
    pl = "$, $".join(map(str, pr))
    return P(f"$h(x) = f(kx)$, энд $k$ нь $1$, $2$, $3$, $4$ тоонуудын нэг. $h'({x0}) = {v}$ бол хүснэгтийг ашиглан $k$-г олоорой.{t}", f"$h(x) = f(kx)$, where $k$ is one of the numbers $1$, $2$, $3$, $4$. If $h'({x0}) = {v}$, use the table to find $k$.{t}",
             n(k), [(n(trap), "no-inner", (f"$k = {trap}$ үед $f'$ уламжлалын утга ${v}$ боловч $k$-аар үржүүлэхэд $h'({x0}) = {pr[trap-1]}$ болно.", f"For $k = {trap}$ the value of $f'$ is ${v}$, but after multiplying by $k$ we get $h'({x0}) = {pr[trap-1]}$.")), *[(n(j), "wrong-place", fb(j)) for j in rest]],
             (f"$h'(x) = kf'(kx)$ тул $h'({x0}) = {ks}$. $k$-ийн дөрвөн утганд дарааллаар нь ${pl}$ гарна. Иймд $k = {k}$.", f"$h'(x) = kf'(kx)$, so $h'({x0}) = {ks}$. The four values of $k$ give ${pl}$ in this order. So $k = {k}$."),
             ("$h'(x)$-ийг $f'$-ээр илэрхийлээд $k$-ийн дөрвөн утгыг шалгаарай.", "Write $h'(x)$ in terms of $f'$ and test the four values of $k$."), [f"Eq({k}*({d[k-1]}), {v})", *[f"Ne({j}*({d[j-1]}), {v})" for j in (1, 2, 3, 4) if j != k]])


SQ = [(1, 4, Q(8, 9), 3), (-2, 4, Q(1, 6), 4), (-3, 1, Q(3, 8), 3)]


@C.kind("figure", 3, [0, 1, 2])
def _(i):
    p, q, c, top = SQ[i]
    f = sp.integrate(sp.expand(c * (x - p) * (x - q)), x)
    f = sp.expand(f - f.subs(x, p) + top)
    assert f.subs(x, q) == int(f.subs(x, q)) and abs(f.subs(x, q)) <= 6
    roots = sorted(set(sp.solveset(sp.diff(f.subs(x, x**2), x), x, sp.S.Reals)))
    pos = [int(math.isqrt(t)) for t in (p, q) if t > 0]
    assert roots == sorted({0, *pos, *[-t for t in pos]}), roots
    last = (f"$x^2 = {p}$ эсвэл $x^2 = {q}$.", f"$x^2 = {p}$ or $x^2 = {q}$.") if p > 0 else (f"$x^2 = {q}$. $x^2 = {p}$ боломжгүй.", f"$x^2 = {q}$. The case $x^2 = {p}$ is impossible.")
    return P("Зурагт $f$ функцийн графикийг өгчээ. Зурагт үзэгдэх хэсгээс гадна $f'(x) \\ne 0$. $h(x) = f(x^2)$ бол $h'(x) = 0$ тэгшитгэлийн бүх шийдийг олоорой.", "The figure shows the graph of $f$. Outside the part shown, $f'(x) \\ne 0$. If $h(x) = f(x^2)$, find all solutions of $h'(x) = 0$.",
             xs(*roots), [(xs(*[t for t in roots if t != 0]), "missing", ("$h'(x) = f'(x^2) \\cdot 2x$. Хоёр дахь үржигдэхүүн ч тэг болж чадна.", "$h'(x) = f'(x^2) \\cdot 2x$. The second factor can be zero too.")), (xs(p, q), "wrong-place", ("Эдгээр нь $f'(x) = 0$ байх утгууд. $h$ функцэд $f$-ийн дотор $x$ биш, $x^2$ байгаа.", "Those are the solutions of $f'(x) = 0$. In $h$ the function $f$ is taken at $x^2$, not at $x$.")), (xs(*[t for t in roots if t >= 0]), "missing", ("$x^2$ эерэг тоотой тэнцүү байхад сөрөг шийд ч бий.", "When $x^2$ equals a positive number there is a negative solution too."))],
             (f"$h'(x) = f'(x^2) \\cdot 2x$. Графикаас $f'({p}) = 0$, $f'({q}) = 0$. Иймд $x = 0$ эсвэл {last[0]}", f"$h'(x) = f'(x^2) \\cdot 2x$. From the graph, $f'({p}) = 0$, $f'({q}) = 0$. So $x = 0$ or {last[1]}"),
             ("$h'(x)$-ийг үржвэр болгож бичээрэй. Үржигдэхүүн бүр хэзээ тэг болох вэ?", "Write $h'(x)$ as a product. When is each factor zero?"), [f"Eq(solveset(diff(({f}).subs(x, x**2), x), x, S.Reals), FiniteSet({', '.join(map(str, roots))}))"],
             fig=plane(x=G6, y=G6, paths=curve(num(f), G6, G6)))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Давхар функц ба үндсэн функцүүд", "Composites of the basic functions"),
         ("$\\sin$, $\\cos$, $e^x$, $\\ln x$, $\\sqrt{x}$ функцийн дотор өөр функц орсон үе.", "Another function stands inside $\\sin$, $\\cos$, $e^x$, $\\ln x$ or $\\sqrt{x}$."),
         ("Үндсэн функцийг давхар функцийн дүрэмтэй хослуулж, гарсан чанарыг ашиглах.", "Combine the basic functions with the chain rule and use the results."),
         ("$(e^u)' = e^u u'$, $(\\ln u)' = \\frac{u'}{u}$, $(\\sqrt{u})' = \\frac{u'}{2\\sqrt{u}}$, энд $u$ нь $x$-ээс хамаарсан функц.", "$(e^u)' = e^u u'$, $(\\ln u)' = \\frac{u'}{u}$, $(\\sqrt{u})' = \\frac{u'}{2\\sqrt{u}}$, where $u$ is a function of $x$."))


@D.kind("reverse", 1, [(4, "sin", 3), (6, "cos", 2), (5, "sin", 1)])
def _(a, fn, b):
    bx = "x" if b == 1 else f"{b}x"
    k = Q(-a, 2) if fn == "sin" else Q(a, 2)
    s = "" if fn == "sin" else "-"
    work = f"$f'(x) = {s}{2*a*b}\\sin {bx}\\cos {bx} = {s}{a*b}\\sin {2*b}x$, $g'(x) = -{2*b}k\\sin {2*b}x$"
    return P(f"$f(x) = {a}\\{fn}^2 {bx}$ ба $g(x) = k\\cos {2*b}x$ функцүүдийн уламжлал бүх $x$-д тэнцүү. $k$-г олоорой.", f"The functions $f(x) = {a}\\{fn}^2 {bx}$ and $g(x) = k\\cos {2*b}x$ have equal derivatives for every $x$. Find $k$.",
             n(k), [(n(-k), "sign"), (n(2 * k), "no-inner", ("$2\\sin u\\cos u = \\sin 2u$ томьёоны $2$ гэсэн үржигдэхүүнийг анхаараарай.", "Mind the factor $2$ in $2\\sin u\\cos u = \\sin 2u$.")), (n(2 * a if fn == "cos" else a), "value", ("Коэффициентүүд шууд тэнцдэггүй. Хоёр уламжлалыг бичээрэй.", "The coefficients are not simply equal. Write both derivatives."))],
             (f"{work}. $-{2*b}k = {s}{a*b}$, эндээс $k = {rat(k)}$.", f"{work}. So $-{2*b}k = {s}{a*b}$, and $k = {rat(k)}$."),
             ("$f'(x)$-ийг давхар өнцгийн томьёогоор хялбарчлаарай.", "Simplify $f'(x)$ with the double angle formula."), [f"Eq(simplify(diff({a}*{fn}({b}*x)**2 - {S(k)}*cos({2*b}*x), x)), 0)"])


EXPT = [(1, 2, Q(1), (3, 4)), (-1, 3, Q(-1), (2, 0)), (2, 4, Q(3), (1, 1))]


@D.kind("figure", 2, [0, 1, 2])
def _(i):
    a, v, m, p2 = EXPT[i]
    k = m / v
    f = lambda t: v * math.exp(float(k) * (t - a))
    assert abs((f(a + 1e-5) - f(a - 1e-5)) / 2e-5 - float(m)) < 1e-6 and v + m * (p2[0] - a) == p2[1]
    return P("Зурагт $f(x) = Ae^{kx}$ функцийн график ба $P$ цэг дээрх шүргэгчийг (тасархай) өгчээ. $k$-г олоорой.", "The figure shows the graph of $f(x) = Ae^{kx}$ and its tangent at the point $P$ (dashed). Find $k$.",
             n(k), [(n(m), "slope-only", ("Энэ нь шүргэгчийн налалт. $k$-г олохын тулд налалтыг $P$ цэгийн өндөрт хуваана.", "That is the slope of the tangent. To find $k$, divide it by the height of $P$.")), (n(1 / k), "swapped", ("Харьцааг урвуу авчээ. Налалтыг өндөрт хуваана.", "The ratio is upside down. Divide the slope by the height.")), (n(-k), "sign", ("График өсөж байна уу, буурч байна уу?", "Is the graph rising or falling?")), (n(v), "value", ("Энэ нь $P$ цэгийн өндөр.", "That is the height of $P$."))],
             (f"$f'(x) = kAe^{{kx}} = kf(x)$. Зургаас $f({a}) = {v}$, $f'({a}) = {rat(m)}$. Иймд $k = {rat(k)}$.", f"$f'(x) = kAe^{{kx}} = kf(x)$. From the figure $f({a}) = {v}$, $f'({a}) = {rat(m)}$. So $k = {rat(k)}$."),
             ("$f'(x)$-ийг $f(x)$-ээр илэрхийлээрэй. $A$-г олох шаардлагагүй.", "Express $f'(x)$ in terms of $f(x)$. There is no need to find $A$."), [f"Eq({S(k)}*{v}, {S(m)})", f"Eq(simplify(diff({v}*exp({S(k)}*(x-({a}))), x).subs(x, {a})), {S(m)})"],
             fig=plane(x=G6, y=G6, paths=curve(f, G6, G6), lines=[tang(m, a, v)], points=[(a, v, "P"), p2]))


@D.kind("compare", 2, [(2, Q(9), 18), (1, Q(16), -32), (3, Q(1, 4), 1)])
def _(x0, v, d):
    r = sp.sqrt(v)
    a, b, c = Q(d) / (2 * r), Q(d) / v, -Q(d) / v**2
    o = "".join(t[1] for t in sorted([(a, "a"), (b, "b"), (c, "c")]))
    assert len({a, b, c}) == 3
    ch = lambda q: "$" + " < ".join(q) + "$"
    al = (f"$\\left(\\sqrt{{f}}\\right)' = \\frac{{f'}}{{2\\sqrt{{f}}}}$, $(\\ln f)' = \\frac{{f'}}{{f}}$, $\\left(\\frac{{1}}{{f}}\\right)' = -\\frac{{f'}}{{f^2}}$. Утгуудыг дахин бодоорой.", f"$\\left(\\sqrt{{f}}\\right)' = \\frac{{f'}}{{2\\sqrt{{f}}}}$, $(\\ln f)' = \\frac{{f'}}{{f}}$, $\\left(\\frac{{1}}{{f}}\\right)' = -\\frac{{f'}}{{f^2}}$. Work out the values again.")
    work = f"$a = \\frac{{f'}}{{2\\sqrt{{f}}}} = {rat(a)}$, $b = \\frac{{f'}}{{f}} = {rat(b)}$, $c = -\\frac{{f'}}{{f^2}} = {rat(c)}$"
    return P(f"$f(x) > 0$, $f({x0}) = {rat(v)}$, $f'({x0}) = {d}$. $\\sqrt{{f(x)}}$, $\\ln f(x)$, $\\frac{{1}}{{f(x)}}$ функцүүдийн $x = {x0}$ дээрх уламжлалыг дарааллаар нь $a$, $b$, $c$ гэе. $a$, $b$, $c$-г $<$ тэмдгээр багаас их рүү эрэмбэлж бичээрэй.", f"$f(x) > 0$, $f({x0}) = {rat(v)}$, $f'({x0}) = {d}$. Let $a$, $b$, $c$ be the derivatives of $\\sqrt{{f(x)}}$, $\\ln f(x)$, $\\frac{{1}}{{f(x)}}$ at $x = {x0}$, in this order. Write $a$, $b$, $c$ from least to greatest with $<$ signs.",
             ch(o), [(ch(o[::-1]), "sign", ("Дараалал бүхэлдээ эсрэг байна.", "The whole order is reversed.")), (ch(o[1] + o[0] + o[2]), "sign", al), (ch(o[0] + o[2] + o[1]), "sign", al)],
             (f"{work}. Иймд {ch(o)}.", f"{work}. So {ch(o)}."),
             ("Гурван функц бүрд гадаад функцийг нь таниад давхар функцийн дүрмийг хэрэглээрэй.", "In each of the three find the outer function and use the chain rule."), [eq(f"sqrt({S(v)}+({d})*x)", 0, a), eq(f"log({S(v)}+({d})*x)", 0, b), eq(f"1/({S(v)}+({d})*x)", 0, c)])


@D.kind("modelling", 2, [
    ("0.04", "0.06", 1, ("$t$ жилийн дараа малчны хонины тоо $f(t)$, нэг хонины үнэ $g(t)$ төгрөг. $f'(t) = 0.04f(t)$, $g'(t) = 0.06g(t)$. Бүх хонины нийт үнэ $V(t) = f(t)g(t)$ бол $V'(t) = kV(t)$ байна. $k$-г аравтын бутархайгаар бичээрэй.",
                           "After $t$ years a herder has $f(t)$ sheep and the price of one sheep is $g(t)$ tugriks. $f'(t) = 0.04f(t)$, $g'(t) = 0.06g(t)$. For the total value $V(t) = f(t)g(t)$ we have $V'(t) = kV(t)$. Write $k$ as a decimal.")),
    ("0.05", "-0.02", 1, ("$t$ сарын дараа тасалбарын үнэ $f(t)$ төгрөг, зарагдах тасалбарын тоо $g(t)$. $f'(t) = 0.05f(t)$, $g'(t) = -0.02g(t)$. Орлого $V(t) = f(t)g(t)$ бол $V'(t) = kV(t)$ байна. $k$-г аравтын бутархайгаар бичээрэй.",
                            "After $t$ months a ticket costs $f(t)$ tugriks and $g(t)$ tickets are sold. $f'(t) = 0.05f(t)$, $g'(t) = -0.02g(t)$. For the income $V(t) = f(t)g(t)$ we have $V'(t) = kV(t)$. Write $k$ as a decimal.")),
    ("0.07", "0.02", -1, ("$t$ жилийн дараа хотын нийт орлого $f(t)$ төгрөг, хүн ам $g(t)$. $f'(t) = 0.07f(t)$, $g'(t) = 0.02g(t)$. Нэг хүнд ногдох орлого $V(t) = \\frac{f(t)}{g(t)}$ бол $V'(t) = kV(t)$ байна. $k$-г аравтын бутархайгаар бичээрэй.",
                            "After $t$ years the total income of a town is $f(t)$ tugriks and its population is $g(t)$. $f'(t) = 0.07f(t)$, $g'(t) = 0.02g(t)$. For the income per person $V(t) = \\frac{f(t)}{g(t)}$ we have $V'(t) = kV(t)$. Write $k$ as a decimal."))])
def _(p, q, s, st):
    a, b = Q(p), Q(q)
    k = a + s * b
    d = lambda v: f"${float(v):g}$"
    ab = f"{float(a):g} {'+' if s * b > 0 else '-'} {float(abs(b)):g}"
    why = "$V' = f'g + fg'$" if s > 0 else "$V' = \\frac{f'g - fg'}{g^2}$"
    mid = f"$V' = ({ab})fg$" if s > 0 else f"$V' = ({ab})\\frac{{f}}{{g}}$"
    return P(*st, d(k), [(d(a * b), "split-product", ("Хоёр коэффициентийг үржүүлжээ. Дүрмийг бүтнээр нь бичиж үзээрэй.", "The two coefficients were multiplied. Write out the whole rule.")), (d(a - s * b), "sign", ("Дүрмийн гишүүдийн тэмдгийг шалгаарай.", "Check the signs of the terms in the rule.")), (d(a), "half-product", ("$g$ бас өөрчлөгдөж байгааг тооцоогүй байна.", "The change of $g$ was left out."))],
             (f"{why}. $f'$ ба $g'$-ийг орлуулбал {mid}, иймд $k = {ab} = {float(k):g}$.", f"{why}. Putting in $f'$ and $g'$ gives {mid}, so $k = {ab} = {float(k):g}$."),
             ("$V'(t)$-г дүрмээр бичээд $f'$, $g'$-ийн оронд өгсөн илэрхийллийг тавиарай.", "Write $V'(t)$ with the rule and put in the given expressions for $f'$ and $g'$."), [f"Eq(simplify(diff(exp({S(a)}*x)*exp({S(b)}*x)**({s}), x)/(exp({S(a)}*x)*exp({S(b)}*x)**({s}))), {S(k)})"])


@D.kind("recall", 3, [("\\sin x", "\\cos x", [Q(1, 2), Q(3, 2)], [1], "sin(x)", ("Энэ утганд дотоод функц өөрөө тэг. Уламжлал нь тэг болох утга хэрэгтэй.", "There the inner function itself is zero. Its derivative has to be zero.")),
                      ("\\cos 2x", "-2\\sin 2x", [Q(1, 2), Q(1), Q(3, 2)], [Q(1, 4), Q(3, 4), Q(5, 4), Q(7, 4)], "cos(2*x)", ("Эдгээр утганд дотоод функц өөрөө тэг. Уламжлал нь тэг болох утга хэрэгтэй.", "There the inner function itself is zero. Its derivative has to be zero.")),
                      ("x - 2\\sin x", "1 - 2\\cos x", [Q(1, 3), Q(5, 3)], [Q(1, 6), Q(5, 6)], "x-2*sin(x)", ("Эдгээр нь $\\sin x = \\frac{1}{2}$ тэгшитгэлийн шийд. Энд $\\cos x$ хэрэгтэй.", "Those are the solutions of $\\sin x = \\frac{1}{2}$. Here $\\cos x$ is needed."))])
def _(u, du, r, w, s, fb):
    e = sp.sympify(s)
    d = sp.lambdify(x, sp.diff(e, x), "math")
    flips = sum(1 for i in range(9999) if d(2 * math.pi * (i + .4) / 10000) * d(2 * math.pi * (i + 1.4) / 10000) < 0)
    assert flips == len(r)
    X_ = lambda q: xs(*map(pit, q))
    pd = du if du == "\\cos x" else f"({du})"
    return P(f"Бүх $x$-д $f'(x) > 0$. $h(x) = f({u})$ бол $0 < x < 2\\pi$ завсарт $h'(x) = 0$ тэгшитгэлийн бүх шийдийг радианаар олоорой.", f"$f'(x) > 0$ for every $x$. If $h(x) = f({u})$, find all solutions of $h'(x) = 0$ on the interval $0 < x < 2\\pi$, in radians.",
             X_(r), [(X_(w), "value", fb), (X_(r[:1]), "missing", ("Завсарт өөр шийд бий. Бүтэн эргэлтийг шалгаарай.", "There are more solutions on the interval. Check the whole turn.")), (("шийдгүй", "no solution"), "missing", ("$f'$ хэзээ ч тэг болохгүй ч дотоод функцийн уламжлал тэг болж чадна.", "$f'$ is never zero, but the derivative of the inner function can be."))],
             (f"$h'(x) = f'({u}) \\cdot {pd}$. Эхний үржигдэхүүн үргэлж эерэг тул ${du} = 0$. Шийд: {X_(r)}.", f"$h'(x) = f'({u}) \\cdot {pd}$. The first factor is always positive, so ${du} = 0$. The solutions are {X_(r)}."),
             ("$h'(x)$-ийг хоёр үржигдэхүүний үржвэр болгож бичээрэй. Тэг болж чадах нь зөвхөн нэг нь.", "Write $h'(x)$ as a product of two factors. Only one of them can be zero."), [f"Eq(simplify(diff({s}, x).subs(x, {S(t)}*pi)), 0)" for t in r] + [f"Eq({flips}, {len(r)})"])


# half of a graph with centre of symmetry M(c, d): f = d + s u + e u^3 with u = x - c
HALF = [((1, 1), (-1, 4), Q(-1), (1, 2)), ((2, -1), (-1, 1), Q(-2), (0, -1)), ((1, -1), (-2, -3), Q(1), (0, -1))]


@D.kind("figure", 3, [0, 1, 2])
def _(i):
    (c, d), (a, v), m, p2 = HALF[i]
    k = c - a
    s_, e_ = sp.symbols("s e")
    so = sp.solve([-s_ * k - e_ * k**3 - (v - d), s_ + 3 * e_ * k * k - m], [s_, e_])
    f = d + so[s_] * (x - c) + so[e_] * (x - c) ** 3
    b, fb = 2 * c - a, 2 * d - v
    assert f.subs(x, b) == fb and dv(f, b) == m and f.subs(x, a) == v and v + m * (p2[0] - a) == p2[1] and sp.expand(f + f.subs(x, 2 * c - x) - 2 * d) == 0
    r = fb + b * m
    assert dv(x * f, b) == r
    work = f"$h'({b}) = f({b}) + {b}f'({b}) = {fb} + {b} \\cdot {br(m)} = {rat(r)}$"
    return P(f"$f$ функцийн график $M$ цэгийн хувьд тэгш хэмтэй. Зурагт графикийн зөвхөн $x \\le {c}$ хэсэг ба $A$ цэг дээрх шүргэгчийг (тасархай) өгчээ. $h(x) = xf(x)$ бол {E_(f"h'({b})", b, 'acc')} олоорой.", f"The graph of $f$ is symmetric about the point $M$. The figure shows only the part with $x \\le {c}$, and the tangent at the point $A$ (dashed). If $h(x) = xf(x)$, find $h'({b})$.",
             n(r), [(n(fb - b * m), "sign", ("Төвийн тэгш хэмтэй графикийн харгалзах цэгүүдэд налалт ижил. Тэмдэг солигдохгүй.", "At matching points of a graph with a centre of symmetry the slopes are equal. The sign does not change.")), (n(b * m), "half-product", ("$x$-ийн уламжлалаас гарах $f(x)$ гишүүнийг мартжээ.", "The term $f(x)$, which comes from the derivative of $x$, was forgotten.")), (n(v + a * m), "wrong-place", (f"Энэ нь $h'({a})$. $A$ цэгтэй тэгш хэмтэй цэгийг ашиглана.", f"That is $h'({a})$. Use the point symmetric to $A$.")), (n(m), "slope-only")],
             (f"$M{pt(c, d)}$ цэгийн хувьд $A{pt(a, v)}$ цэгтэй тэгш хэмтэй цэг нь ${pt(b, fb)}$. Тэнд налалт ижил: $f'({b}) = {rat(m)}$. {work}.", f"The point symmetric to $A{pt(a, v)}$ about $M{pt(c, d)}$ is ${pt(b, fb)}$. The slope there is the same: $f'({b}) = {rat(m)}$. {work}."),
             (f"Графикийн $x = {b}$ дээрх цэг $M$ цэгийн хувьд зурсан хэсгийн ямар цэгтэй тэгш хэмтэй вэ?", f"The point of the graph at $x = {b}$ is symmetric about $M$ to a point of the drawn part. Find it."), [eq(f"x*({f})", b, r)],
             fig=plane(x=G6, y=G6, paths=curve(num(f), (-6, c), G6), lines=[tang(m, a, v)], points=[(c, d, "M"), (a, v, "A"), p2]))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Дүрмүүдийг хослуулах", "Combining the rules"),
         ("Хамгийн гадна талын бүтцийг эхэлж нэрлээд дотогш орно.", "Name the outermost structure first, then work inwards."),
         ("Нэг функцэд хэд хэдэн дүрмийг зөв дарааллаар хэрэглэх.", "Use several rules on one function in the right order."),
         ("Утга бодоход хамгийн сүүлд хийх үйлдэл эхний дүрмийг заана.", "The operation done last when you compute a value tells you the first rule."))


@E.kind("stripped-drill", 1, [("e^{x\\sin x}", 2, "exp(x*sin(x))", "exp(x*sin(x))*(sin(x)+x*cos(x))"), ("x^2\\cos(3x + 1)", 0, "x**2*cos(3*x+1)", "2*x*cos(3*x+1)-3*x**2*sin(3*x+1)"), ("\\frac{\\ln(x^2 + 1)}{x^3}", 1, "log(x**2+1)/x**3", "(2*x/(x**2+1)*x**3-3*x**2*log(x**2+1))/x**6")])
def _(f, i, s, d):
    w = [("үржвэр", "product"), ("ногдвор", "quotient"), ("давхар функц", "chain"), ("нийлбэр", "sum")]
    last = [("Утга бодоход хамгийн сүүлд хоёр илэрхийллийг үржүүлнэ. Косинусын дотор талд дараа нь өөр дүрэм хэрэглэнэ.", "When a value is worked out, two expressions are multiplied last. The inside of the cosine needs another rule later."),
            ("Утга бодоход хамгийн сүүлд хуваана. Логарифмын дотор талд дараа нь өөр дүрэм хэрэглэнэ.", "When a value is worked out, the division comes last. The inside of the logarithm needs another rule later."),
            ("Утга бодоход хамгийн сүүлд $e$-г зэрэгт дэвшүүлнэ. Илтгэгчид байгаа үржвэрт дараа нь өөр дүрэм хэрэглэнэ.", "When a value is worked out, the power of $e$ comes last. The product in the exponent needs another rule later.")][i]
    return P(f"$y = {f}$ функцийн уламжлалыг олоход хамгийн гадна талд, эхэлж хэрэглэх дүрмийн нэрийг бичээрэй: үржвэр, ногдвор, давхар функц, нийлбэр. Уламжлалыг олох шаардлагагүй.", f"Name the rule that comes first, on the outside, when $y = {f}$ is differentiated: product, quotient, chain or sum. Do not find the derivative.",
             w[i], [(t, "structure") for j, t in enumerate(w) if j != i],
             last, ("$x$-ийн оронд тоо тавиад бодож үзээрэй. Хамгийн сүүлд ямар үйлдэл хийх вэ?", "Imagine putting in a number for $x$. What operation do you do last?"), [f"Eq(simplify(diff({s}, x) - ({d})), 0)"])


TB = [("f(x^2)g(x)", 2, {2: (1, 3, 5, -2), 4: (6, 7, -1, 4)}, "4f'(4)g(2) + f(4)g'(2)", "4 \\cdot (-1) \\cdot 3 + 6 \\cdot (-2)", [(-15, "no-inner"), (48, "wrong-place"), (-12, "half-product")]),
      ("xf(g(x))", 3, {1: (-2, 6, 3, -1), 3: (5, 1, 2, 4)}, "f(1) + 3f'(1)g'(3)", "-2 + 3 \\cdot 3 \\cdot 4", [(7, "no-inner"), (22, "wrong-place"), (36, "half-product")]),
      ("\\frac{g(x)}{f(2x)}", 1, {1: (4, 6, 7, -2), 2: (2, 1, -3, 8)}, "\\frac{g'(1)f(2) - g(1) \\cdot 2f'(2)}{(f(2))^2}", "\\frac{-2 \\cdot 2 - 6 \\cdot 2 \\cdot (-3)}{2^2}", [(Q(7, 2), "no-inner"), (-8, "quotient-order", ("Хүртвэрийн дараалал эсрэг байна. Эхлээд дээд талын функцийн уламжлалыг авна.", "The numerator is in the wrong order. The derivative of the top function comes first.")), (16, "no-square")])]


@E.kind("multi-step", 2, [0, 1, 2])
def _(i):
    h, a, T, s1, s2, wr = TB[i]
    f, g = through({k: (v[0], v[2]) for k, v in T.items()}), through({k: (v[1], v[3]) for k, v in T.items()})
    e = [lambda: f.subs(x, x**2) * g, lambda: x * f.subs(x, g), lambda: g / f.subs(x, 2 * x)][i]()
    r = dv(e, a)
    t = table(["$x$", "$f(x)$", "$g(x)$", "$f'(x)$", "$g'(x)$"], [[n(k), *map(n, v)] for k, v in T.items()])
    return P(f"$h(x) = {h}$. Хүснэгтийг ашиглан {E_(f"h'({a})", a, 'acc')} олоорой.{t}", f"$h(x) = {h}$. Use the table to find $h'({a})$.{t}",
             n(r), [(n(w[0]), *w[1:]) for w in wr],
             (f"$h'({a}) = {s1} = {s2} = {rat(r)}$.",) * 2,
             ("Гаднах бүтэц нь юу вэ? Дараа нь дотоод функцийн уламжлалыг мартаж болохгүй.", "What is the outer structure? Then do not forget the derivative of the inner function."), [eq(str(e), a, r)])


@E.kind("reverse", 3, [(1, 5, 2, 8), (-3, 3, 1, 9), (0, 7, 5, 7)])
def _(p, q, r, s):
    m = Q(s * (r - p), q - p)
    k = s - m
    m, k = int(m), int(k)
    assert Q(s * (r - p), q - p) == m and sp.diff((x - p) ** m * (x - q) ** k, x).subs(x, r) == 0
    X_ = "x" if p == 0 else f"({xm(p)})"
    T = lambda u, v: f"$({u},\\ {v})$"
    c = lambda v, l: ("" if abs(v) == 1 else rat(abs(v))) + l
    e2 = f"-{c(r - q, 'm')} + {c(r - p, 'n')} = 0"
    bad = ("Нийлбэр нь таарсан ч уламжлал тэг болохгүй. Утгаа шалгаарай.", "The sum is right, but the derivative is not zero. Check your values.")
    work = f"$y' = {X_}^{{m-1}}({xm(q)})^{{n-1}}(m({xm(q)}) + n{X_})$"
    return P(f"$y = {X_}^m({xm(q)})^n$, энд $m$, $n$ нь $1$-ээс их натурал тоо ба $m + n = {s}$. $x = {r}$ үед $y' = 0$ бол $(m,\\ n)$ хосыг олоорой.", f"$y = {X_}^m({xm(q)})^n$, where $m$ and $n$ are whole numbers greater than $1$ and $m + n = {s}$. If $y' = 0$ at $x = {r}$, find the pair $(m,\\ n)$.".replace("$m$ and $n$", "$m$, $n$"),
             T(m, k), [(T(k, m), "swapped"), *[(T(m + j, k - j), "sign", bad) for j in (1, -1, 2, -2) if m + j > 1 and k - j > 1 and m + j != k][:2]],
             (f"{work}. $x = {r}$ үед сүүлийн хаалт тэг байна: ${e2}$. $m + n = {s}$ тул $m = {m}$, $n = {k}$.", f"{work}. At $x = {r}$ the last bracket is zero: ${e2}$. Since $m + n = {s}$, we get $m = {m}$, $n = {k}$."),
             ("Уламжлалыг үржигдэхүүн болгон задлаарай. Аль үржигдэхүүн тэг болж чадах вэ?", "Factor the derivative. Which factor can be zero?"), [f"Eq(diff((x-({p}))**{m}*(x-({q}))**{k}, x).subs(x, {r}), 0)", f"Eq({m}+{k}, {s})"])


SOL = [("x^2(3x - 1)^4", ["(x^2)'(3x - 1)^4 + x^2\\left((3x - 1)^4\\right)'", "2x(3x - 1)^4 + 4x^2(3x - 1)^3", "2x(3x - 1)^3(3x - 1 + 2x)", "2x(3x - 1)^3(5x - 1)"], 2,
        "x**2*(3*x-1)**4", ["2*x*(3*x-1)**4+x**2*diff((3*x-1)**4,x)", "2*x*(3*x-1)**4+4*x**2*(3*x-1)**3", "2*x*(3*x-1)**3*(3*x-1+2*x)", "2*x*(3*x-1)**3*(5*x-1)"],
        ("$\\left((3x - 1)^4\\right)' = 4(3x - 1)^3 \\cdot 3$. $2$-р мөрөнд дотоод функцийн уламжлал $3$ дутуу.", "$\\left((3x - 1)^4\\right)' = 4(3x - 1)^3 \\cdot 3$. In line $2$ the inner derivative $3$ is missing.")),
       ("\\cos^2 5x", ["2\\cos 5x \\cdot (\\cos 5x)'", "2\\cos 5x \\cdot (-\\sin 5x) \\cdot 5", "-10\\sin 5x\\cos 5x", "-10\\sin 10x"], 4,
        "cos(5*x)**2", ["2*cos(5*x)*diff(cos(5*x),x)", "2*cos(5*x)*(-sin(5*x))*5", "-10*sin(5*x)*cos(5*x)", "-10*sin(10*x)"],
        ("$2\\sin 5x\\cos 5x = \\sin 10x$ тул $4$-р мөрөнд $-5\\sin 10x$ байх ёстой.", "$2\\sin 5x\\cos 5x = \\sin 10x$, so line $4$ should be $-5\\sin 10x$.")),
       ("\\frac{x}{\\sqrt{x^2 + 1}}", ["\\frac{\\sqrt{x^2 + 1} + x(\\sqrt{x^2 + 1})'}{x^2 + 1}", "\\frac{\\sqrt{x^2 + 1} + \\frac{x^2}{\\sqrt{x^2 + 1}}}{x^2 + 1}", "\\frac{x^2 + 1 + x^2}{(x^2 + 1)\\sqrt{x^2 + 1}}", "\\frac{2x^2 + 1}{(x^2 + 1)\\sqrt{x^2 + 1}}"], 1,
        "x/sqrt(x**2+1)", ["(sqrt(x**2+1)+x*diff(sqrt(x**2+1),x))/(x**2+1)", "(sqrt(x**2+1)+x**2/sqrt(x**2+1))/(x**2+1)", "(x**2+1+x**2)/((x**2+1)*sqrt(x**2+1))", "(2*x**2+1)/((x**2+1)*sqrt(x**2+1))"],
        ("Ногдворын дүрмийн хүртвэр $f'g - fg'$. $1$-р мөрөнд хасахын оронд нэмжээ.", "The numerator of the quotient rule is $f'g - fg'$. Line $1$ adds where it should subtract."))]


@E.kind("find-the-mistake", 2, [0, 1, 2])
def _(i):
    f, L, bad, s, SL, why = SOL[i]
    ok = [sp.simplify(sp.sympify(t).doit() - sp.diff(sp.sympify(s), x)) == 0 for t in SL]
    assert ok.index(False) == bad - 1
    # after the slip the pupil goes on correctly
    assert all(sp.simplify(sp.sympify(a).doit() - sp.sympify(b).doit()) == 0 for a, b in zip(SL[bad - 1:], SL[bad:]))
    t = lambda h: table(h, [[f"${j + 1}$", f"$y' = {q}$"] for j, q in enumerate(L)])
    fb = lambda j: ("Энэ мөр зөв. Алдаа дараа нь гарсан.", "This line is correct. The mistake comes later.") if j < bad else ("Энэ мөр өмнөх мөрөөс зөв гарсан. Анхны алдаа өмнө нь байна.", "This line follows correctly from the one before it. The first mistake is earlier.")
    return P(f"Сурагч $y = {f}$ функцийн уламжлалыг олжээ. Анхны алдаа гарсан мөрийн дугаарыг бичээрэй.{t(['Мөр', 'Бодолт'])}", f"A pupil found the derivative of $y = {f}$. Write the number of the line where the first mistake appears.{t(['Line', 'Working'])}",
             f"${bad}$", [(f"${j}$", "structure", fb(j)) for j in (1, 2, 3, 4) if j != bad],
             why, ("Мөр бүрийг өмнөх мөртэй нь, эхний мөрийг дүрэмтэй нь жишээрэй.", "Compare each line with the one before it, and the first line with the rule."), [*[f"Eq(simplify(diff({s}, x) - ({t_})), 0)" for t_ in SL[:bad - 1]], f"Ne(simplify((diff({s}, x) - ({SL[bad-1]})).subs(x, Rational(1,3)+1)), 0)"])


@E.kind("multi-step", 3, [(3, "+ x^2", "x^2", x**2, 6), (2, "- 5x", "5x", -5 * x, -5), (-1, "+ x^3", "x^3", x**3, 3)])
def _(c, t, u, e, r):
    k = 2 * c
    for f in (sp.exp(x / 3) + x**2 + 2, x**3 - x + 7):  # any f will do
        assert sp.simplify(sp.diff(f * f.subs(x, k - x) + e, x).subs(x, c) - r) == 0
    ar = f"{k} - x"
    work = f"$p'(x) = f'(x)f({ar}) - f(x)f'({ar}) {t[0]} ({u})'$"
    return P(f"$f$ функц бүх $x$-д уламжлалтай, өөр юу ч мэдэгдэхгүй. $p(x) = f(x)f({ar}) {t}$ бол {E_(f"p'({c})", c, 'acc')} олоорой.", f"The function $f$ has a derivative for every $x$, and nothing else is known about it. If $p(x) = f(x)f({ar}) {t}$, find $p'({c})$.",
             n(r), [(("мэдээлэл хүрэлцэхгүй", "not enough information"), "claim", ("Дүрмийг бичээд үзээрэй. Мэдэгдэхгүй гишүүд хоорондоо хураагдана.", "Write out the rule. The unknown terms cancel each other.")), (n(0), "half-product", ("Сүүлийн гишүүний уламжлалыг мартжээ.", "The derivative of the last term was forgotten.")), (n(e.subs(x, c)), "value", ("Энэ нь сүүлийн гишүүний утга, уламжлал нь биш.", "That is the value of the last term, not its derivative.")), (n(-r), "sign")],
             (f"$(f({ar}))' = -f'({ar})$ тул {work}. $x = {c}$ үед ${ar} = {c}$ учир эхний хоёр гишүүн хураагдаж, $p'({c}) = {r}$.", f"Since $(f({ar}))' = -f'({ar})$, {work}. At $x = {c}$ we have ${ar} = {c}$, so the first two terms cancel and $p'({c}) = {r}$."),
             (f"$x = {c}$ үед ${ar}$ хэдтэй тэнцүү вэ?", f"What is ${ar}$ at $x = {c}$?"), [f"Eq(diff((x**3-x+7)*((({k}-x)**3)-({k}-x)+7) + ({e}), x).subs(x, {c}), {r})", f"Eq(simplify(diff(exp(x)*({k}-x+9)*exp({k}-x)*(x+9) + ({e}), x).subs(x, {c})), {r})"])


# the graph of f' is k + c(x - h)^2; it is read at a^2, and f(a^2) = v is given
FD = [("xf(x^2)", 2, 3, (1, Q(7, 2), Q(-1, 2))), ("xf(x^2)", -1, 5, (-1, 5, Q(-1, 2))), ("\\frac{f(x^2)}{x}", 2, 2, (2, -2, 1))]


@E.kind("figure", 3, [0, 1, 2])
def _(i):
    ht, a, v, (h, k, c) = FD[i]
    d = sp.expand(k + c * (x - h) ** 2)
    u = a * a
    m = d.subs(x, u)
    f = sp.integrate(d, x)
    f = f - f.subs(x, u) + v
    fr = i == 2
    e = f.subs(x, x**2) / x if fr else x * f.subs(x, x**2)
    r = dv(e, a)
    assert r == (Q(2 * u * m - v) / u if fr else v + 2 * u * m)
    if fr:
        st = ("h'(x) = \\frac{2x^2f'(x^2) - f(x^2)}{x^2}", f"h'({a}) = {F(f'{2*u} \\cdot {br(m)} - {v}', u)} = {rat(r)}")
        wr = [(n(-r), "quotient-order", ("Хүртвэрийн дараалал эсрэг байна.", "The numerator is in the wrong order.")), (n(Q(a * m - v) / u), "no-inner"), (n(2 * u * m - v), "no-square")]
    else:
        st = ("h'(x) = f(x^2) + 2x^2f'(x^2)", f"h'({a}) = {v} + {2*u} \\cdot {br(m)} = {rat(r)}")
        wr = [(n(v + 2 * u * d.subs(x, a)), "wrong-place"), (n(v + a * m), "no-inner"), (n(2 * u * m), "half-product")]
    dots = [(t, int(d.subs(x, t))) for t in range(-5, 6) if d.subs(x, t).q == 1 and abs(d.subs(x, t)) <= 5]
    assert u in [t for t, _y in dots]
    return P(f"Зурагт $f$ биш, харин $f'$ функцийн графикийг өгчээ. $f({u}) = {v}$, $h(x) = {ht}$ бол {E_(f"h'({a})", a, 'acc')} олоорой.", f"The figure shows the graph of $f'$, not of $f$. If $f({u}) = {v}$, $h(x) = {ht}$, find $h'({a})$.",
             n(r), wr,
             (f"${st[0]}$. Графикаас $f'({u}) = {rat(m)}$. ${st[1]}$.", f"${st[0]}$. From the graph $f'({u}) = {rat(m)}$. ${st[1]}$."),
             (f"$x = {a}$ үед дотоод функцийн утга хэд вэ? $f'$-ийн графикийг тэнд уншина.", f"What is the value of the inner function at $x = {a}$? Read the graph of $f'$ there."), [eq(str(sp.expand(e)), a, r)],
             fig=plane(x=G6, y=G6, paths=curve(num(d), G6, G6), points=dots))


ZS = [(Q(1, 8) * (x + 4) * (x - 1) * (x - 4), 3, 2, 0), (Q(1, 6) * (x + 3) ** 2 * (x - 3), 2, 2, 1), (Q(1, 25) * (x + 5) * (x + 2) * (x - 2) * (x - 5), 4, 3, 0)]


@E.kind("figure", 3, [0, 1, 2])
def _(i):
    f, z, t, b = ZS[i]
    Z, T = set(sp.solve(f, x)), set(sp.Poly(sp.diff(f, x), x).real_roots())
    assert (len(Z), len(T), len(Z & T)) == (z, t, b) and all(abs(sp.N(f.subs(x, r))) < 5.7 for r in T)
    r = z + t - b
    g = num(sp.diff(f * f, x))
    if b == 0:
        v = [g(-6 + i / 50 + .0037) for i in range(600)]
        assert sum(1 for p, q in zip(v, v[1:]) if p * q < 0) == r
    ex = (f"Нэг цэгт $f(x) = 0$ ба $f'(x) = 0$ зэрэг биелэх тул түүнийг нэг удаа тоолно: ${z} + {t} - {b} = {r}$.", f"At one point $f(x) = 0$ and $f'(x) = 0$ both hold, and it is counted once: ${z} + {t} - {b} = {r}$.") if b else (f"Нийт ${z} + {t} = {r}$.", f"Together ${z} + {t} = {r}$.")
    only = lambda s: (f"Энэ нь зөвхөн ${s}$ байх цэгийн тоо. $p'(x) = 2f(x)f'(x)$ уламжлалд өөр үржигдэхүүн ч бий.", f"That is only the number of points with ${s}$. There is another factor in $p'(x) = 2f(x)f'(x)$.")
    wr = [(n(z + t), "missing", ("Хоёр нөхцөл зэрэг биелэх цэгийг хоёр удаа тоолжээ.", "The point where both conditions hold was counted twice.")), (n(t), "missing", only("f'(x) = 0")), (n(b), "misread", ("Энэ нь хоёр нөхцөл зэрэг биелэх цэгийн тоо. Аль нэг нь биелэхэд хангалттай.", "That is the number of points where both conditions hold. One of them is enough."))] if b else \
         [(n(t), "missing", only("f'(x) = 0")), (n(z), "missing", only("f(x) = 0")), (n(r - 1), "misread", ("Нэг цэг дутуу тоолжээ.", "One point was missed."))]
    return P("Зурагт $f$ функцийн графикийг өгчээ. Зурагт үзэгдэх хэсгээс гадна $f(x)$ ба $f'(x)$ тэг болохгүй. $p(x) = (f(x))^2$ бол $p'(x) = 0$ тэгшитгэл хэдэн ялгаатай шийдтэй вэ?", "The figure shows the graph of $f$. Outside the part shown, $f(x)$ and $f'(x)$ are never zero. If $p(x) = (f(x))^2$, how many different solutions does $p'(x) = 0$ have?",
             n(r), wr,
             (f"$p'(x) = 2f(x)f'(x)$. График $x$ тэнхлэгтэй ${z}$ цэгт огтлолцох юм уу шүргэлцэнэ, ${t}$ цэгт шүргэгч нь хэвтээ. {ex[0]}", f"$p'(x) = 2f(x)f'(x)$. The graph meets the $x$-axis at ${z}$ points and has a horizontal tangent at ${t}$ points. {ex[1]}"),
             ("$p'(x)$-ийг үржвэр болгож бичээд үржигдэхүүн бүр хэзээ тэг болохыг графикаас хараарай.", "Write $p'(x)$ as a product and see from the graph when each factor is zero."), [f"Eq(Poly(diff(({f})**2, x), x).sqf_part().degree(), {r})", f"Eq({z}+{t}-{b}, {r})"], fig=plane(x=G6, y=G6, paths=curve(num(f), G6, G6)))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("II эрэмбийн уламжлал", "The second derivative"),
          ("$f''$ нь $f'$-ийн уламжлал. Дүрмүүдийг дахин нэг удаа хэрэглэнэ.", "$f''$ is the derivative of $f'$. The rules are used once more."),
          ("II эрэмбийн уламжлалыг томьёо, график, хүснэгтээс олж, хөдөлгөөнд хэрэглэх.", "Find second derivatives from formulas, graphs and tables, and use them for motion."),
          ("$f'' = (f')'$. $s(t)$ байрлал бол $s''(t)$ хурдатгал.", "$f'' = (f')'$. If $s(t)$ is position, then $s''(t)$ is acceleration."))

F1 = [([(-6, -4), (-2, 4), (4, -2)], -5), ([(-4, 3), (0, -5), (4, 1)], 2), ([(-5, -1), (1, 5), (4, -4)], 3)]


@F_.kind("figure", 1, [0, 1, 2])
def _(i):
    p, a = F1[i]
    v, m = ip(p, a), sl(p, a)
    r = v + a * m
    e = Q(1, 1000)
    assert ((a + e) * ip(p, a + e) - (a - e) * ip(p, a - e)) / (2 * e) == r
    work = f"$h'({a}) = {rat(v)} + {br(a)} \\cdot {br(m)} = {rat(r)}$"
    return P(f"Зурагт $f'$ функцийн графикийг өгчээ. $h(x) = xf'(x)$ бол {E_(f"h'({a})", a, 'acc')} олоорой.", f"The figure shows the graph of $f'$. If $h(x) = xf'(x)$, find $h'({a})$.",
             n(r), [(n(m), "split-product", (f"Энэ нь $f''({a})$. Үржвэрийн уламжлал хоёр гишүүнтэй.", f"That is $f''({a})$. The derivative of a product has two terms.")), (n(a * m), "half-product", ("$x$-ийн уламжлалаас гарах $f'(x)$ гишүүнийг мартжээ.", "The term $f'(x)$, which comes from the derivative of $x$, was forgotten.")), (n(a * v), "value", (f"Энэ нь $h({a})$, функцийн утга.", f"That is $h({a})$, the value of the function.")), (n(v), "half-product")],
             (f"$h'(x) = f'(x) + xf''(x)$. Графикийн өндөр $f'({a}) = {rat(v)}$, налалт $f''({a}) = {rat(m)}$. {work}.", f"$h'(x) = f'(x) + xf''(x)$. The height of the graph is $f'({a}) = {rat(v)}$ and its slope is $f''({a}) = {rat(m)}$. {work}."),
             ("$f'$-ийн графикийн өндөр ба налалт юуг заах вэ?", "What do the height and the slope of the graph of $f'$ tell you?"), [f"Eq({S(v)} + ({a})*{S(m)}, {S(r)})", f"Eq({S(ip(p, a + e))} - {S(v)}, {S(m)}/1000)"], fig=plane(x=G6, y=G6, paths=fl(p), points=p))


@F_.kind("multi-step", 2, [(3, 5, 7), (-1, -4, 2), (2, Q(1, 2), -3)])
def _(a, v, dg):
    c = 4 if v == Q(1, 2) else 1
    ft = "(2x - 4)^2" if c == 4 else f"({xm(a)})^2"
    r = 2 * c * v
    assert dv(c * (x - a) ** 2 * (v + dg * (x - a) + 3 * (x - a) ** 2), a, 2) == r
    work = f"$f'' = u''g + 2u'g' + ug''$"
    return P(f"$f(x) = {ft}g(x)$, $g({a}) = {rat(v)}$, $g'({a}) = {dg}$. {E_(f"f''({a})", a, 'acc')} олоорой.", f"$f(x) = {ft}g(x)$, $g({a}) = {rat(v)}$, $g'({a}) = {dg}$. Find $f''({a})$.",
             n(r), [(n(0), "value", (f"$f({a})$ ба $f'({a})$ тэг боловч II эрэмбийн уламжлалд тэг биш гишүүн үлдэнэ.", f"$f({a})$ and $f'({a})$ are zero, but the second derivative keeps a term that is not zero.")), (n(r * dg), "half-product", (f"$x = {a}$ үед $g'$ орсон гишүүн тэг болно.", f"At $x = {a}$ the term with $g'$ is zero.")), (n(Q(r) / 2), "no-inner", ("Квадратаас хоёр удаа уламжлал авахад гарах $2$ үржигдэхүүнийг мартжээ.", "The factor $2$, which appears when a square is differentiated twice, was forgotten."))],
             (f"$u = {ft}$ гэвэл {work}. $x = {a}$ үед $u = 0$, $u' = 0$, $u'' = {2*c}$. Иймд $f''({a}) = {2*c} \\cdot {br(v)} = {rat(r)}$.", f"Let $u = {ft}$. Then {work}. At $x = {a}$, $u = 0$, $u' = 0$, $u'' = {2*c}$. So $f''({a}) = {2*c} \\cdot {br(v)} = {rat(r)}$."),
             (f"Уламжлалыг хоёр удаа аваад $x = {a}$ үед тэг болох гишүүдийг хасаарай.", f"Differentiate twice and drop the terms that are zero at $x = {a}$."), [f"Eq(diff({c}*(x-({a}))**2*({S(v)}+({dg})*(x-({a}))+3*(x-({a}))**2), x, 2).subs(x, {a}), {S(r)})"])


@F_.kind("find-the-mistake", 2, [((2, 3, 4, -1, 5, 1), ("Тэнүүн", "Tenuun")), ((-1, 4, 3, 2, 2, 5), ("Сувд", "Suvd")), ((3, -2, -3, 1, 4, 2), ("Билгүүн", "Bilguun"))])
def _(q, nm):
    f, g, df, dg, d2f, d2g = q
    r = d2f * g + 2 * df * dg + f * d2g
    b = d2f * g + f * d2g
    assert dv(through({1: (f, df, d2f)}) * through({1: (g, dg, d2g)}), 1, 2) == r
    t = table(["$f(1)$", "$g(1)$", "$f'(1)$", "$g'(1)$", "$f''(1)$", "$g''(1)$"], [list(map(n, q))])
    return P(f"$p(x) = f(x)g(x)$. {nm[0]} $p'' = f''g + fg''$ гэж бодоод $p''(1) = {b}$ гэж гаргасан нь буруу. Хүснэгтийг ашиглан $p''(1)$ утгыг зөв олоорой.{t}", f"$p(x) = f(x)g(x)$. {nm[1]} used $p'' = f''g + fg''$ and got $p''(1) = {b}$, which is wrong. Use the table to find the correct value of $p''(1)$.{t}",
             n(r), [(n(b + df * dg), "half-product", ("$f'g'$ гишүүн хоёр удаа гарна.", "The term $f'g'$ appears twice.")), (n(d2f * d2g), "split-product", ("II эрэмбийн уламжлалуудыг шууд үржүүлж болохгүй.", "The second derivatives cannot simply be multiplied.")), (n(b - 2 * df * dg), "sign"), (n(2 * df * dg), "half-product")],
             (f"$p' = f'g + fg'$. Дахин уламжлал авбал $p'' = f''g + 2f'g' + fg''$. $p''(1) = {d2f*g} {sg(2*df*dg)} {sg(f*d2g)} = {r}$.", f"$p' = f'g + fg'$. Differentiating again, $p'' = f''g + 2f'g' + fg''$. $p''(1) = {d2f*g} {sg(2*df*dg)} {sg(f*d2g)} = {r}$."),
             ("$p' = f'g + fg'$ нийлбэрийн гишүүн бүрт үржвэрийн дүрмийг дахин хэрэглээрэй.", "Use the product rule again on each term of $p' = f'g + fg'$."), [f"Eq(diff(({f}+({df})*x+({S(Q(d2f, 2))})*x**2)*({g}+({dg})*x+({S(Q(d2g, 2))})*x**2), x, 2).subs(x, 0), {r})"])


@F_.kind("direct", 2, [("x\\sin x", "y'' + y", "2\\cos x", ["0", "\\cos x", "-2\\cos x"], "x*sin(x)", 1, "2*cos(x)", "y' = \\sin x + x\\cos x", "y'' = 2\\cos x - x\\sin x"),
                         ("x\\cos x", "y'' + y", "-2\\sin x", ["0", "-\\sin x", "2\\sin x"], "x*cos(x)", 1, "-2*sin(x)", "y' = \\cos x - x\\sin x", "y'' = -2\\sin x - x\\cos x"),
                         ("x\\sin 2x", "y'' + 4y", "4\\cos 2x", ["0", "2\\cos 2x", "-4\\cos 2x"], "x*sin(2*x)", 4, "4*cos(2*x)", "y' = \\sin 2x + 2x\\cos 2x", "y'' = 4\\cos 2x - 4x\\sin 2x")])
def _(f, e, r, w, s, k, sr, d1, d2):
    return P(f"$y = {f}$ бол ${e}$ илэрхийллийг хялбарчлаарай.", f"If $y = {f}$, simplify ${e}$.",
             f"${r}$", [(f"${w[0]}$", "split-product", ("$x$ үржигдэхүүний уламжлалыг тооцоогүй байна.", "The derivative of the factor $x$ was not counted.")), (f"${w[1]}$", "half-product", ("Энэ гишүүн хоёр удаа гарна: $y'$-ийн хоёр гишүүн бүрээс нэг нэг.", "This term appears twice, once from each of the two terms of $y'$.")), (f"${w[2]}$", "sign")],
             (f"${d1}$, ${d2}$. Иймд ${e} = {r}$.", f"${d1}$, ${d2}$. So ${e} = {r}$."),
             ("$y'$ ба $y''$-ийг үржвэрийн дүрмээр олоод орлуулаарай.", "Find $y'$ and $y''$ with the product rule, then substitute."), [f"Eq(simplify(diff({s}, x, 2) + {k}*{s} - ({sr})), 0)"])


F7 = [("2x", 2, 1, [(-4, 2), (0, 3), (2, -1), (5, 2)]), ("-3x", -3, 1, [(-5, -2), (-3, 2), (1, 4), (3, -1), (5, 1)]), ("\\frac{x}{2}", Q(1, 2), 4, [(-3, -2), (0, 1), (2, 3), (4, -2)])]


@F_.kind("figure", 2, [0, 1, 2])
def _(i):
    h, k, a, p = F7[i]
    f = (lambda q, t: f"{q}\\left({t}\\right)") if "frac" in h else (lambda q, t: f"{q}({t})")
    u = k * a
    v = Q(dict(p)[u])
    r = k * k * v
    poly = through({u: (0, 0, v)})
    assert sp.diff(poly.subs(x, k * x), x, 2).subs(x, a) == r
    work = "$h'(x) = " + rat(k) + f("f'", h) + "$, $h''(x) = " + rat(k * k) + f("f''", h) + "$"
    return P(f"Зурагт $f''$ функцийн графикийг өгчээ. $h(x) = {f('f', h)}$ бол {E_(f"h''({a})", a, 'acc')} олоорой.", f"The figure shows the graph of $f''$. If $h(x) = {f('f', h)}$, find $h''({a})$.",
             n(r), [(n(k * v), "no-inner", ("Дотоод функцийн уламжлал хоёр удаа үржигдэнэ, нэг удаа биш.", "The inner derivative multiplies twice, not once.")), (n(v), "no-inner"), (n(k * k * ip(p, a)), "wrong-place", (f"$f''$-ийн графикийг $x = {a}$ дээр биш, дотоод функцийн утга дээр уншина.", f"Read the graph of $f''$ at the value of the inner function, not at $x = {a}$.")), (n(-r), "sign")],
             (f"{work}. Графикаас $f''({rat(u)}) = {rat(v)}$. $h''({a}) = {rat(k*k)} \\cdot {br(v)} = {rat(r)}$.", f"{work}. From the graph $f''({rat(u)}) = {rat(v)}$. $h''({a}) = {rat(k*k)} \\cdot {br(v)} = {rat(r)}$."),
             ("Давхар функцийн дүрмийг хоёр удаа дараалан хэрэглээрэй.", "Use the chain rule twice in a row."), [f"Eq(diff(({poly}).subs(x, {S(k)}*x), x, 2).subs(x, {a}), {S(r)})"], fig=plane(x=G6, y=G6, paths=fl(p), points=p))


@F_.kind("figure", 3, [(3, 2, 2, Q(1, 4), 2), (4, 4, -1, Q(1, 8), 1), (5, 3, 3, Q(1, 6), Q(4, 3))])
def _(A_, w, s, step, hi):
    r = -w * w * s
    per = pit(Q(2, w))
    t0 = math.asin(s / A_) / w
    f = lambda t: A_ * math.sin(w * t)
    # the string is 9.8/w^2 metres long, so the swing really is small
    assert abs((f(t0 + 1e-4) - 2 * f(t0) + f(t0 - 1e-4)) / 1e-8 - r) < 1e-3 and .5 < 9.8 / w**2 < 2.6 and A_ < 10 * 9.8 / w**2
    return P(f"Утаснаас дүүжилсэн ачаа тэнцвэрийн байрлалынхаа хоёр талд бага зэрэг савлаж байна. Түүний байрлал $s(t) = A\\sin \\omega t$ см, $\\omega > 0$. Зурагт графикийг нь өгчээ, $t$ нь секунд. Ачаа $s = {s}$ см байрлалд байх агшны хурдатгалыг см/с² нэгжээр, тэмдэгтэй нь олоорой.", f"A load hanging on a string swings a little to both sides of its rest position. Its position is $s(t) = A\\sin \\omega t$ cm, where $\\omega > 0$. The figure shows the graph, with $t$ in seconds. Find the acceleration at the moment when the load is at $s = {s}$ cm. Answer in cm/s², with the sign.",
             n(r), [(n(-w * s), "no-inner", ("$\\omega$ нь хоёр удаа үржигдэнэ: уламжлал авах бүрд нэг удаа.", "$\\omega$ multiplies twice, once for each derivative.")), (n(-r), "sign", ("$(\\sin u)'' = -\\sin u$. Хасах тэмдэг алдагджээ.", "$(\\sin u)'' = -\\sin u$. The minus sign was lost.")), (n(-w * w * A_), "wrong-place", (f"Энэ нь ачаа $s = {A_}$ см байх үеийн хурдатгал.", f"That is the acceleration when the load is at $s = {A_}$ cm."))],
             (f"$s'' = -A\\omega^2\\sin \\omega t = -\\omega^2 s$. Графикаас үе ${per}$ тул $\\omega = {w}$. $s'' = -{w*w} \\cdot {br(s)} = {r}$.", f"$s'' = -A\\omega^2\\sin \\omega t = -\\omega^2 s$. On the graph the period is ${per}$, so $\\omega = {w}$. $s'' = -{w*w} \\cdot {br(s)} = {r}$."),
             ("$s''$-ийг $s$-ээр илэрхийлээрэй. $t$-г олох шаардлагагүй.", "Express $s''$ in terms of $s$. There is no need to find $t$."), [f"Eq(simplify(diff({A_}*sin({w}*x), x, 2) + {w*w}*{A_}*sin({w}*x)), 0)", f"Eq(-{w}**2*({s}), {r})"],
             fig=gf([f], 0, hi, step, (-A_, A_), names=("t", "s"), every=2))


# the zero, the slope there, the bend and the second grid point of the tangent
SQP = [(1, Q(-2), Q(2, 5), (-1, 4)), (-2, Q(3), Q(-1, 2), (-1, 3)), (3, Q(1, 2), Q(1, 6), (5, 1))]


@F_.kind("figure", 3, [0, 1, 2])
def _(i):
    a, m, c, p2 = SQP[i]
    f = m * (x - a) + c * (x - a) ** 2
    assert m * (p2[0] - a) == p2[1] and dv(f, a, 2) != 0
    r = 2 * m * m
    q, h = num(f**2), 1e-3
    assert abs((q(a + h) - 2 * q(a) + q(a - h)) / h**2 - float(r)) < 1e-3
    rule = "p'(x) = 2f(x)f'(x)$, $p''(x) = 2(f'(x))^2 + 2f(x)f''(x)"
    return P(f"Зурагт $f$ функцийн график $x$ тэнхлэгийг $P$ цэгт огтолжээ. Тасархай шулуун нь графикийн $P$ цэг дээрх шүргэгч. $p(x) = (f(x))^2$ бол {E_(f"p''({a})", a, 'acc')} олоорой.", f"In the figure the graph of $f$ crosses the $x$-axis at the point $P$. The dashed line is the tangent to the graph at $P$. If $p(x) = (f(x))^2$, find $p''({a})$.",
             n(r), [(n(0), "value", (f"$f({a}) = 0$ боловч $p''$-ийн нэг гишүүнд $f$ үржигдэхүүн байхгүй.", f"$f({a}) = 0$, but one term of $p''$ does not contain the factor $f$.")), (n(2 * m), "no-inner", ("$2f(x)f'(x)$ үржвэрээс уламжлал авахад $f'(x)$ өөрөөрөө үржигдэж, квадрат нь гарна.", "When $2f(x)f'(x)$ is differentiated, $f'(x)$ is multiplied by itself and gives a square.")), (n(m * m), "half-product", ("Квадратын уламжлалаас гарах $2$ үржигдэхүүнийг мартжээ.", "The factor $2$ from the derivative of the square was forgotten."))],
             (f"${rule}$. Графикаас $f({a}) = 0$, $f'({a}) = {rat(m)}$. Хоёр дахь гишүүн тэг тул $f''({a})$ хэрэггүй: $p''({a}) = 2 \\cdot {sq(m)}^2 = {rat(r)}$.", f"${rule}$. From the graph $f({a}) = 0$, $f'({a}) = {rat(m)}$. The second term is zero, so $f''({a})$ is not needed: $p''({a}) = 2 \\cdot {sq(m)}^2 = {rat(r)}$."),
             (f"$p'(x)$-ээс дахин уламжлал аваарай. $x = {a}$ үед $f''$ орсон гишүүн хэдтэй тэнцүү вэ?", f"Differentiate $p'(x)$ once more. What is the term with $f''$ at $x = {a}$?"), [eq(str(f**2), a, r, 2)],
             fig=plane(x=G6, y=G6, paths=curve(num(f), G6, G6), lines=[tang(m, a, 0)], points=[(a, 0, "P"), p2]))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Утга, загвар, дүгнэлт", "Meaning, models and claims"),
         ("Уламжлалын тоо юуг хэлж байгааг, ямар мэдээлэл хэрэгтэйг бодоорой.", "Think about what the number means and what information it needs."),
         ("Дүрмүүдийг бодит загварт хэрэглэж, өгүүлбэр үнэн эсэхийг шалгах.", "Use the rules in real models and test whether claims are true."),
         ("$\\frac{dy}{dx}$ нь $y$-ийн нэгжийг $x$-ийн нэгжид хуваасан нэгжтэй.", "$\\frac{dy}{dx}$ has the unit of $y$ divided by the unit of $x$."))


@G.kind("explain", 1, [
    ("f(g(x))", "$g(3) = 5$, $g'(3) = 2$", 3, 5, "f'(5) \\cdot g'(3)", "Eq(diff((x**3).subs(x, 5+2*(x-3)), x).subs(x, 3), 3*5**2*2)",
     [(3, None), (2, ("$2$ нь $g'(3)$. Дотор талд $g(3)$ утга байх ёстой.", "The number $2$ is $g'(3)$. The value $g(3)$ must stand inside.")), (10, ("$10$ нь $5 \\cdot 2$. Дотор талд $g(3)$ утга өөрөө байх ёстой.", "The number $10$ is $5 \\cdot 2$. The value $g(3)$ itself must stand inside."))]),
    ("xf(x^2)", "$f(9) = 4$", 3, 9, "f(9) + 3 \\cdot f'(9) \\cdot 6", "Eq(diff(x*(x**2)**3, x).subs(x, 3), 9**3+3*3*9**2*6)",
     [(3, None), (6, ("$6$ нь $x = 3$ үеийн $x^2$-ын уламжлал. Дотор талд $x^2$-ын утга байх ёстой.", "The number $6$ is the derivative of $x^2$ at $x = 3$. The value of $x^2$ must stand inside.")), (4, ("$4$ нь $f(9)$. Дотор талд $x^2$-ын утга байх ёстой.", "The number $4$ is $f(9)$. The value of $x^2$ must stand inside."))]),
    ("f(f(x))", "$f(2) = 7$, $f'(2) = 4$", 2, 7, "f'(7) \\cdot f'(2)", "Eq(diff((x**3).subs(x, 7+4*(x-2)), x).subs(x, 2), 3*7**2*4)",
     [(4, ("$4$ нь $f'(2)$. Дотор талд $f(2)$ утга байх ёстой.", "The number $4$ is $f'(2)$. The value $f(2)$ must stand inside.")), (14, ("$14$ нь $2 \\cdot 7$. Дотор талд $f(2)$ утга өөрөө байх ёстой.", "The number $14$ is $2 \\cdot 7$. The value $f(2)$ itself must stand inside.")), (2, ("$f'(2)$ утга өгөгдсөн. Дутуу утга өөр цэг дээр байна.", "The value $f'(2)$ is given. The missing one is at another point."))])])
def _(h, k, a, u, r, chk, w):
    return P(f"$h(x) = {h}$, {k}. {E_(f"h'({a})", a, 'acc')} олоход зөвхөн $f'(a)$ утга дутуу байна. $a$-г олоорой.", f"$h(x) = {h}$, {k}. To find $h'({a})$, only the value of $f'(a)$ is missing. Find $a$.",
             n(u), [(n(t), "wrong-place", *([fb] if fb else [])) for t, fb in w],
             (f"$h'({a}) = {r}$. $f'({u})$ мэдэгдэхгүй тул $a = {u}$.", f"$h'({a}) = {r}$. Here $f'({u})$ is not known, so $a = {u}$."),
             (f"{E_(f"h'({a})", a, 'acc')} дүрмээр бичээд мэдэгдэхгүй утгыг хараарай.", f"Write $h'({a})$ with the rules and look for the unknown value."), [chk])


@G.kind("modelling", 2, [("20 + 60e^{-0.1t}", 20, 60, Q(-1, 10), 50, ("Аягатай цайны", "a cup of tea")), ("18 + 72e^{-0.05t}", 18, 72, Q(-1, 20), 58, ("Халуун шөлний", "a bowl of hot soup")), ("22 - 18e^{-0.1t}", 22, -18, Q(-1, 10), 12, ("Хөргөгчнөөс гаргасан ундааны", "a drink taken from the fridge"))])
def _(T, r0, c, k, v, nm):
    r = k * (v - r0)
    t0 = math.log((v - r0) / c) / float(k)
    f = lambda t: r0 + c * math.exp(float(k) * t)
    assert t0 > 0 and abs(f(t0) - v) < 1e-9 and abs((f(t0 + 1e-4) - f(t0 - 1e-4)) / 2e-4 - float(r)) < 1e-6
    kd = f"{float(k):g}"
    N = lambda t: f"${float(t):g}$"
    work = f"$T'(t) = {kd} \\cdot {br(c)}e^{{{kd}t}} = {kd}(T(t) - {r0})$"
    return P(f"{nm[0]} температур $t$ минутын дараа $T(t) = {T}$ градус байна. Температур ${v}$ градус болох агшинд минутад хэдэн градусаар өөрчлөгдөж байна вэ? Буурч байвал хасах тэмдэгтэй бичээрэй.", f"The temperature of {nm[1]} after $t$ minutes is $T(t) = {T}$ degrees. By how many degrees per minute is it changing at the moment when it is ${v}$ degrees? Write a negative number if it is falling.",
             N(r), [(N(k * v), "value", (f"$T'(t)$ нь $T(t)$-д биш, $T(t) - {r0}$ ялгаварт пропорционал.", f"$T'(t)$ is proportional to the difference $T(t) - {r0}$, not to $T(t)$.")), (N(-r), "sign", ("Хугацаа өнгөрөхөд температур өсөх үү, буурах уу?", "Does the temperature rise or fall as time goes on?")), (N(k * c), "wrong-place", ("Энэ нь эхний агшин $t = 0$ дэх хурд.", "That is the rate at the start, $t = 0$."))],
             (f"{work}. $T = {v}$ үед $T' = {kd} \\cdot {br(v-r0)} = {rat(r)}$.", f"{work}. When $T = {v}$, $T' = {kd} \\cdot {br(v-r0)} = {rat(r)}$."),
             ("$T'(t)$-г $T(t)$-ээр илэрхийлээрэй. Хугацааг олох шаардлагагүй.", "Express $T'(t)$ in terms of $T(t)$. There is no need to find the time."), [f"Eq(simplify(diff({r0}+({c})*exp({S(k)}*x), x) - {S(k)}*({c})*exp({S(k)}*x)), 0)", f"Eq({S(k)}*({v}-{r0}), {S(r)})"])


@G.kind("modelling", 3, [(40, 90000, 70000, ("$x$ ширхэг дээл оёх", "of sewing $x$ deels")), (50, 24000, 30000, ("$x$ ширхэг модон хайрцаг хийх", "of making $x$ wooden boxes")), (100, 8000, 6500, ("$x$ ширхэг ном хэвлэх", "of printing $x$ books"))])
def _(q, av, mc, nm):
    r = Q(mc - av, q)
    N = lambda v: f"${big(v)}$"
    assert dv((av * q + mc * (x - q)) / x, q) == r and r.q == 1
    work = f"$A' = \\frac{{C'(x)x - C(x)}}{{x^2}} = \\frac{{C'(x) - A(x)}}{{x}}$. $A'({q}) = {F(f'{big(mc)} - {big(av)}', q)} = {big(r)}$"
    mean = ("Дараагийн ширхгийн зардал дунджаас бага тул дундаж зардал буурч байна.", "The next one costs less than the average, so the average is falling.") if r < 0 else ("Дараагийн ширхгийн зардал дунджаас их тул дундаж зардал өсөж байна.", "The next one costs more than the average, so the average is rising.")
    return P(f"{nm[0]} нийт зардал $C(x)$ төгрөг, нэг ширхгийн дундаж зардал $A(x) = \\frac{{C(x)}}{{x}}$. $A({q}) = {big(av)}$, $C'({q}) = {big(mc)}$ бол {E_(f"A'({q})", q, 'acc')} олоорой. Зөвхөн тоог тэмдэгтэй нь бичээрэй.", f"The total cost {nm[1]} is $C(x)$ tugriks, and the average cost of one is $A(x) = \\frac{{C(x)}}{{x}}$. If $A({q}) = {big(av)}$, $C'({q}) = {big(mc)}$, find $A'({q})$. Write only the number, with its sign.",
             N(r), [(N(mc - av), "no-square", (f"Энэ нь $C'({q}) - A({q})$. $x$-д хуваах үлдсэн.", f"That is $C'({q}) - A({q})$. It still has to be divided by $x$.")), (N(-r), "sign", ("Хүртвэрийн дараалал эсрэг байна: $C'(x)x - C(x)$.", "The numerator is in the wrong order. It is $C'(x)x - C(x)$.")), (N(mc), "split-product", ("$A'$ нь $C'$ биш. Хуваарь $x$ бас өөрчлөгдөнө.", "$A'$ is not $C'$. The denominator $x$ changes too."))],
             (f"{work}. {mean[0]}", f"{work}. {mean[1]}"),
             ("Ногдворын дүрмийг бичээд $\\frac{C(x)}{x}$ илэрхийллийн оронд $A(x)$ тавиарай.", "Write the quotient rule and put $A(x)$ in place of $\\frac{C(x)}{x}$."), [f"Eq(diff(({av*q}+{mc}*(x-{q}))/x, x).subs(x, {q}), {S(r)})"])


VS = [((0, 4), (40, 12), 20, ("дугуйн", "a bicycle"), (0, 60), 10, (0, 14), 2), ((0, 18), (60, 6), 30, ("тоормосолж буй машины", "a braking car"), (0, 60), 10, (0, 20), 2), ((0, 2), (10, 7), 4, ("чарганы", "a sledge"), (0, 12), 2, (0, 8), 1)]


@G.kind("figure", 3, [0, 1, 2])
def _(i):
    p, q, s, nm, X_, xst, Y_, yst = VS[i]
    m = Q(q[1] - p[1], q[0] - p[0])
    v = p[1] + m * s
    r = v * m
    # s(t) with s' = v(s), started at the moment in question
    f = lambda t: (float(v) * math.exp(float(m) * t) - p[1]) / float(m)
    assert abs(f(0) - s) < 1e-9 and abs((f(1e-3) - 2 * f(0) + f(-1e-3)) / 1e-6 - float(r)) < 1e-3
    d = lambda w: f"{float(w):g}"
    b = lambda w: f"({d(w)})" if w < 0 else d(w)
    work = "$\\frac{dv}{dt} = \\frac{dv}{ds} \\cdot \\frac{ds}{dt} = \\frac{dv}{ds} \\cdot v$"
    return P(f"Зурагт {nm[0]} хурд ($v$, м/с) туулсан замаас ($s$, м) хэрхэн хамаарсныг дүрсэлжээ. $s = {s}$ м үеийн хурдатгалыг м/с² нэгжээр, тэмдэгтэй нь олоорой.", f"The figure shows how the velocity ($v$, in m/s) of {nm[1]} depends on the distance travelled ($s$, in m). Find its acceleration at $s = {s}$ m, in m/s², with the sign.",
             f"${d(r)}$", [(f"${d(m)}$", "slope-only", ("Хэвтээ тэнхлэг нь хугацаа биш, зам. Налалт нь $\\frac{dv}{ds}$, хурдатгал нь $\\frac{dv}{dt}$.", "The horizontal axis is distance, not time. The slope is $\\frac{dv}{ds}$, but the acceleration is $\\frac{dv}{dt}$.")), (f"${d(v)}$", "value", ("Энэ нь хурд, хурдатгал биш.", "That is the velocity, not the acceleration.")), (f"${d(-r)}$", "sign", ("График өсөж байна уу, буурч байна уу?", "Is the graph rising or falling?"))],
             (f"{work}. Графикаас $\\frac{{dv}}{{ds}} = {d(m)}$, $v = {d(v)}$. Хурдатгал ${d(m)} \\cdot {d(v)} = {d(r)}$.", f"{work}. From the graph $\\frac{{dv}}{{ds}} = {d(m)}$, $v = {d(v)}$. The acceleration is ${d(m)} \\cdot {d(v)} = {d(r)}$."),
             ("$v$ нь $s$-ээс, $s$ нь $t$-ээс хамаарна. Давхар функцийн дүрмийг бичээрэй.", "$v$ depends on $s$, and $s$ depends on $t$. Write the chain rule."), [f"Eq({S(m)}*({p[1]}+{S(m)}*{s}), {S(r)})"],
             fig=plane(x=X_, y=Y_, xStep=xst, yStep=yst, paths=fl([p, q]), points=[p, q], xLabel="s", yLabel="v", data=True))


CL = [("$f$, $g$ функцүүд бүх $x$-д уламжлалтай, $p(x) = f(x)g(x)$.", "$f$, $g$ have derivatives for every $x$, and $p(x) = f(x)g(x)$.", "$p'(2) = 0$ бол $f'(2) = 0$ эсвэл $g'(2) = 0$", "If $p'(2) = 0$, then $f'(2) = 0$ or $g'(2) = 0$.", 1,
       ("$f(x) = g(x) = 1$ үед үнэн. $f(x) = x$, $g(x) = 4 - x$ үед $p'(2) = 0$ боловч $f'(2) = 1$, $g'(2) = -1$ тул худал.", "For $f(x) = g(x) = 1$ it is true. For $f(x) = x$, $g(x) = 4 - x$ we have $p'(2) = 0$ but $f'(2) = 1$, $g'(2) = -1$, so it is false."), ["Eq(diff(x*(4-x), x).subs(x, 2), 0)", "Eq(diff(x, x), 1)", "Eq(diff(4-x, x), -1)"],
       {0: ("Нөхцөл биелдэг ч дүгнэлт биелэхгүй жишээ бий. $f(x) = x$ гэж аваад үзээрэй.", "There is an example where the condition holds and the conclusion fails. Try $f(x) = x$."), 2: ("Дүгнэлт биелэх жишээ бий. Тогтмол функц авч үзээрэй.", "There is an example where the conclusion holds. Try constant functions.")}),
      ("Бүх $x$-д $f$ функц уламжлалтай, $f(x) > 0$, ба $q(x) = \\frac{1}{f(x)}$.", "For every $x$, $f$ has a derivative and $f(x) > 0$, and $q(x) = \\frac{1}{f(x)}$.", "$f'(3) = 0$ бол $q'(3) = 0$", "If $f'(3) = 0$, then $q'(3) = 0$.", 0,
       ("$q' = -\\frac{f'}{f^2}$. $f'(3) = 0$, $f(3) \\ne 0$ тул $q'(3) = 0$ байх нь гарцаагүй.", "$q' = -\\frac{f'}{f^2}$. Since $f'(3) = 0$, $f(3) \\ne 0$, $q'(3) = 0$ in every case."), ["Eq(diff(1/(x**2-6*x+13), x).subs(x, 3), 0)", "Eq(diff(1/(5+(x-3)**4*exp(x)), x).subs(x, 3), 0)"],
       {1: ("Биелэхгүй жишээ олох гэж үзээрэй. $q'$-ийн томьёог бичээрэй.", "Try to find an example where it fails. Write the formula for $q'$."), 2: ("Нэг жишээ аваад үзээрэй, дүгнэлт биелнэ.", "Take one example. The conclusion holds.")}),
      ("$f$ функц бүх $x$-д уламжлалтай, $p(x) = (f(x))^2$.", "$f$ has a derivative for every $x$, and $p(x) = (f(x))^2$.", "$f(1) < 0$, $f'(1) > 0$ бол $p'(1) > 0$", "If $f(1) < 0$, $f'(1) > 0$, then $p'(1) > 0$.", 2,
       ("$p'(1) = 2f(1)f'(1)$. Сөрөг ба эерэг тооны үржвэр сөрөг тул $p'(1) < 0$.", "$p'(1) = 2f(1)f'(1)$. A negative number times a positive one is negative, so $p'(1) < 0$."), ["diff((3*x-5)**2, x).subs(x, 1) < 0", "diff((x**3-4)**2, x).subs(x, 1) < 0"],
       {0: ("$2f(1)f'(1)$ үржвэрийн тэмдгийг шалгаарай.", "Check the sign of the product $2f(1)f'(1)$."), 1: ("$2f(1)f'(1)$ үржвэрийн тэмдэг энэ нөхцөлд өөрчлөгдөж чадах уу?", "Can the sign of the product $2f(1)f'(1)$ vary under these conditions?")})]


@G.kind("explain", 2, [0, 1, 2])
def _(i):
    c0, c1, s0, s1, j, why, ch, fb = CL[i]
    w = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    return P(f"{c0} «{s0}» гэсэн өгүүлбэр хэр олонтаа үнэн бэ? Нэг хариуг бичээрэй: үргэлж, заримдаа, хэзээ ч үгүй.", f"{c1} How often is this statement true? “{s1}” Write one answer: always, sometimes, never.",
             w[j], [*[(w[k], "claim", fb[k]) for k in range(3) if k != j], (("зөвхөн $f$ тогтмол функц байх үед", "only when $f$ is a constant function"), "claim", ("Тогтмол биш функц авч шалгаарай.", "Test a function that is not constant."))],
             why, ("Дүрмийг бичээд үржигдэхүүн бүрийг шалгаарай.", "Write the rule and look at each factor."), ch)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Нуугдсан уламжлал ба холимог бодлого", "Hidden derivatives and mixed problems"),
         ("Хязгаар, график, тэгшитгэл дотор ямар дүрэм нуугдаж байгааг таниарай.", "Recognise the rule that is hidden in a limit, a graph or an equation."),
         ("Хэд хэдэн санааг холбож, үл мэдэгдэх тогтмол, хязгаар, харьцааг олох.", "Join several ideas to find unknown constants, limits and ratios."),
         ("$\\lim\\limits_{x \\to a} \\frac{F(x) - F(a)}{x - a} = F'(a)$, энд $F$ нь үржвэр, ногдвор, давхар функц байж болно.", "$\\lim\\limits_{x \\to a} \\frac{F(x) - F(a)}{x - a} = F'(a)$, where $F$ may be a product, a quotient or a composite."))

LT = [("f(x)g(x) - 12", 2, {1: (5, 2, -1, 3), 2: (3, 4, 2, -5)}, "f'(2)g(2) + f(2)g'(2)", "2 \\cdot 4 + 3 \\cdot (-5)", [(-10, "split-product"), (8, "half-product"), (23, "sign")], "$f(x)g(x)$ үржвэрийн", "the product $f(x)g(x)$", 12),
      ("\\frac{f(x)}{g(x)} - 3", 1, {1: (6, 2, 5, -1), 4: (3, 7, 2, 8)}, "\\frac{f'(1)g(1) - f(1)g'(1)}{(g(1))^2}", "\\frac{5 \\cdot 2 - 6 \\cdot (-1)}{2^2}", [(-4, "quotient-order"), (8, "no-square"), (-5, "split-product", ("Ногдворын уламжлал $\\frac{f'}{g'}$ биш.", "The derivative of a quotient is not $\\frac{f'}{g'}$."))], "$\\frac{f(x)}{g(x)}$ ногдворын", "the quotient $\\frac{f(x)}{g(x)}$", 3),
      ("f(g(x)) - 5", 3, {2: (5, 1, -4, 6), 3: (7, 2, 8, -3)}, "f'(2) \\cdot g'(3)", "-4 \\cdot (-3)", [(-24, "wrong-place"), (-4, "no-inner"), (-7, "half-product", ("Хоёр уламжлалыг нэмэх биш, үржүүлнэ.", "The two derivatives are multiplied, not added."))], "$f(g(x))$ давхар функцийн", "the composite function $f(g(x))$", 5)]


@H.kind("multi-step", 2, [0, 1, 2])
def _(i):
    t_, a, T, s1, s2, wr, mn, en, v0 = LT[i]
    f, g = through({k: (v[0], v[2]) for k, v in T.items()}), through({k: (v[1], v[3]) for k, v in T.items()})
    e = [lambda: f * g, lambda: f / g, lambda: f.subs(x, g)][i]()
    assert e.subs(x, a) == v0
    r = dv(e, a)
    t = table(["$x$", "$f(x)$", "$g(x)$", "$f'(x)$", "$g'(x)$"], [[n(k), *map(n, v)] for k, v in T.items()])
    lm = f"$\\lim\\limits_{{x \\to {a}}} \\frac{{{t_}}}{{x - {a}}}$"
    return P(f"Хүснэгтийг ашиглан {lm} хязгаарыг олоорой.{t}", f"Use the table to find {lm}.{t}",
             n(r), [(n(w[0]), *w[1:]) for w in wr],
             (f"$x = {a}$ үед {mn} утга яг ${v0}$. Иймд энэ хязгаар нь {mn} уламжлал: ${s1} = {s2} = {rat(r)}$.", f"At $x = {a}$ the value of {en} is exactly ${v0}$. So the limit is the derivative of {en}: ${s1} = {s2} = {rat(r)}$."),
             (f"Хүртвэрт хасаж буй ${v0}$ хаанаас гарсан бэ? $x = {a}$ гэж тавиад үзээрэй.", f"Where does the ${v0}$ that is subtracted come from? Put in $x = {a}$."), [f"Eq(limit(simplify(({e}-{v0})/(x-{a})), x, {a}), {S(r)})"])


@H.kind("recall", 2, [("\\frac{e^{2h}(1 + h)^3 - 1}{h}", "e^{2x}(1 + x)^3", "exp(2*x)*(1+x)**3", 5, "2 + 3", [6, 2, 0]),
                        ("\\frac{(2 + h)^3(1 + h)^2 - 8}{h}", "(2 + x)^3(1 + x)^2", "(2+x)**3*(1+x)**2", 28, "12 \\cdot 1 + 8 \\cdot 2", [24, 12, 0]),
                        ("\\frac{e^{h}\\sqrt{4 + h} - 2}{h}", "e^x\\sqrt{4 + x}", "exp(x)*sqrt(4+x)", Q(9, 4), "2 + \\frac{1}{4}", [Q(1, 4), 2, 0])])
def _(l, f, s, r, st, w):
    e = sp.lambdify(x, sp.sympify(s), "math")
    assert abs((e(1e-5) - e(-1e-5)) / 2e-5 - float(r)) < 1e-6
    return P(f"$\\lim\\limits_{{h \\to 0}} {l}$ хязгаарыг олоорой.", f"Find $\\lim\\limits_{{h \\to 0}} {l}$.",
             n(r), [(n(w[0]), "split-product"), (n(w[1]), "half-product"), (n(w[2]), "value", ("Хүртвэр, хуваарь хоёулаа $0$ рүү тэмүүлнэ. Тэдгээрийн харьцаа $0$ рүү тэмүүлэх албагүй.", "The numerator and the denominator both tend to $0$. Their ratio does not have to."))],
             (f"$F(x) = {f}$ гэвэл хүртвэр нь $F(h) - F(0)$. Иймд хязгаар нь $F'(0)$. Үржвэрийн дүрмээр $F'(0) = {st} = {rat(r)}$.", f"Let $F(x) = {f}$. The numerator is $F(h) - F(0)$, so the limit is $F'(0)$. By the product rule $F'(0) = {st} = {rat(r)}$."),
             ("Энэ нь ямар нэг функцийн $x = 0$ дээрх уламжлалын тодорхойлолт. Тэр функцийг олоорой.", "This is the definition of a derivative at $x = 0$. Find the function."), [f"Eq(diff({s}, x).subs(x, 0), {S(r)})"])


AE = [(-4, 3, (3, 0)), (3, -2, (2, 0)), (Q(-3, 2), 2, (2, 3))]


@H.kind("figure", 2, [0, 1, 2])
def _(i):
    a, b, p2 = AE[i]
    m = Q(a + b)
    f = lambda t: (float(a) * t + b) * math.exp(t)
    assert abs((f(1e-5) - f(-1e-5)) / 2e-5 - float(m)) < 1e-6 and m * p2[0] + b == p2[1]
    T = lambda u, v: f"$({rat(u)},\\ {rat(v)})$"
    return P("Зурагт $f(x) = (ax + b)e^x$ функцийн график ба түүний $y$ тэнхлэгтэй огтлолцох цэг дээрх шүргэгчийг (тасархай) өгчээ. $(a,\\ b)$ хосыг олоорой.", "The figure shows the graph of $f(x) = (ax + b)e^x$ and its tangent at the point where the graph crosses the $y$-axis (dashed). Find the pair $(a,\\ b)$.",
             T(a, b), [(T(m, b), "half-product", ("Шүргэгчийн налалт $a$ биш, $a + b$.", "The slope of the tangent is $a + b$, not $a$.")), (T(m + b, b), "sign", ("$a + b$ налалтаас $b$-г хасах ёстой.", "The number $b$ must be subtracted from the slope $a + b$.")), (T(b, a), "swapped")],
             (f"$f(0) = b = {b}$. $f'(x) = ae^x + (ax + b)e^x$ тул $f'(0) = a + b$. Шүргэгчийн налалт ${rat(m)}$ тул $a = {rat(m)} - {br(b)} = {rat(a)}$.", f"$f(0) = b = {b}$. $f'(x) = ae^x + (ax + b)e^x$, so $f'(0) = a + b$. The slope of the tangent is ${rat(m)}$, so $a = {rat(m)} - {br(b)} = {rat(a)}$."),
             ("$f(0)$ ба $f'(0)$ утгыг $a$, $b$-ээр илэрхийлээд графиктай жишээрэй.", "Write $f(0)$ and $f'(0)$ in terms of $a$, $b$ and compare with the graph."), [f"Eq(diff(({S(a)}*x+({b}))*exp(x), x).subs(x, 0), {S(m)})", f"Eq({S(m)}*{p2[0]}+({b}), {p2[1]})"],
             fig=plane(x=G6, y=G6, paths=curve(f, G6, G6, 240), lines=[tang(m, 0, b)], points=[(0, b), p2]))


@H.kind("reverse", 2, [("x^3e^{-x}", "x**3*exp(-x)", (0, Q(3, 2)), "(3x^2 - x^3)e^{-x}", "3x^2 - x^3 = x^3", "3*x**2-2*x**3", (0, 3)), ("x^2e^{3x}", "x**2*exp(3*x)", (-1, 0), "(2x + 3x^2)e^{3x}", "2x + 3x^2 = x^2", "2*x+2*x**2", (Q(-2, 3), 0)), ("(x^2 - 8)e^{2x}", "(x**2-8)*exp(2*x)", (-4, 2), "(2x^2 + 2x - 16)e^{2x}", "2x^2 + 2x - 16 = x^2 - 8", "x**2+2*x-8", None)])
def _(f, s, r, d, e, p, z):
    es = s[s.index("exp"):]
    w = [(xs(*z), "value", ("Эдгээр нь $f'(x) = 0$ тэгшитгэлийн шийд. $f'(x)$-ийг тэгтэй биш, $f(x)$-тэй тэнцүүлнэ.", "Those are the solutions of $f'(x) = 0$. Set $f'(x)$ equal to $f(x)$, not to zero."))] if z else []
    return P(f"$f(x) = {f}$. $f'(x) = f(x)$ тэгшитгэлийн бүх шийдийг олоорой.", f"$f(x) = {f}$. Find all solutions of $f'(x) = f(x)$.",
             xs(*r), [*w, (xs(r[1] or r[0]), "missing", ("Нэг шийд дутуу байна. Тэг болж болох илэрхийлэлд хувааж болохгүй.", "One solution is missing. Do not divide by an expression that can be zero.") if 0 in r else ("Квадрат тэгшитгэлийн нэг язгуурыг орхижээ.", "One root of the quadratic equation was left out.")), (xs(*sorted(-Q(t) for t in r)), "sign", ("Тэмдгийг эсрэгээр авчээ. Утгаа тэгшитгэлд орлуулж шалгаарай.", "The signs are the wrong way round. Put your values into the equation.")), (("шийдгүй", "no solution"), "claim", ("$e$-ийн зэрэг тэг болохгүй ч нөгөө үржигдэхүүн тэгшитгэл өгнө.", "The power of $e$ is never zero, but the other factor gives an equation."))],
             (f"$f'(x) = {d}$. $e$-ийн зэрэг тэг болохгүй тул түүнд хуваана: ${e}$. Эндээс {xs(*r)}.", f"$f'(x) = {d}$. The power of $e$ is never zero, so divide by it: ${e}$. This gives {xs(*r)}."),
             ("Хоёр талд ижил $e$-ийн зэрэг гарна. Үлдсэн олон гишүүнт тэгшитгэлийг бодоорой.", "Both sides contain the same power of $e$. Solve the polynomial equation that is left."), [f"Eq(simplify(diff({s}, x) - {s} - ({p})*{es}), 0)", f"Eq(solveset({p}, x), FiniteSet({', '.join(S(t) for t in r)}))"])


@H.kind("direct", 3, [(3, 4, 5), (5, 12, 13), (8, 6, 10)])
def _(a, t, r):
    R_ = f"\\sqrt{{x^2 + {a*a}}}"
    f = f"\\ln\\left(x + {R_}\\right)"
    assert a * a + t * t == r * r
    d1 = f"\\frac{{1 + \\frac{{x}}{{{R_}}}}}{{x + {R_}}}"
    return P(f"$f(x) = {f}$. $f'(x)$-ийг хялбарчлаад {E_(f"f'({t})", t, 'acc')} олоорой.", f"$f(x) = {f}$. Simplify $f'(x)$ and find $f'({t})$.",
             n(Q(1, r)), [(n(Q(1, t + r)), "no-inner"), (n(Q(2 * r + 1, 2 * r * (t + r))), "no-inner", (f"Язгуур доорх $x^2 + {a*a}$ илэрхийллийн уламжлалаар үржүүлээгүй байна.", f"The derivative of $x^2 + {a*a}$ under the root was left out.")), (n(Q(t, r)), "half-product", (f"Энэ нь зөвхөн ${R_}$ язгуурын уламжлал.", f"That is only the derivative of the root ${R_}$."))],
             (f"$f'(x) = {d1}$. Хүртвэр нь $\\frac{{x + {R_}}}{{{R_}}}$ тул $x + {R_}$ хураагдаж, $f'(x) = \\frac{{1}}{{{R_}}}$. $f'({t}) = {F(1, r)}$.", f"$f'(x) = {d1}$. The numerator is $\\frac{{x + {R_}}}{{{R_}}}$, so $x + {R_}$ cancels and $f'(x) = \\frac{{1}}{{{R_}}}$. $f'({t}) = {F(1, r)}$."),
             ("Логарифмын дотор талын уламжлалыг нэг бутархай болгож бичээрэй.", "Write the derivative of the inside of the logarithm as one fraction."), [f"Eq(simplify(diff(log(x+sqrt(x**2+{a*a})), x).subs(x, {t})), Rational(1,{r}))"])


LM = ("Хаалт доторх $x$-ийн өмнөх хасах тэмдгийг мартжээ.", "The minus sign in front of $x$ inside a bracket was forgotten.")
LD = ("Хуваарийн логарифм хасагдана, нэмэгдэхгүй.", "The logarithm of the denominator is subtracted, not added.")


@H.kind("multi-step", 3, [("\\frac{(x + 1)^5(2 - x)^3}{(x + 4)^2}", "(x+1)**5*(2-x)**3/(x+4)**2", 3, "5 - \\frac{3}{2} - \\frac{2}{4}", "\\frac{5}{x + 1} - \\frac{3}{2 - x} - \\frac{2}{x + 4}", [(6, LM), (4, LD), (5, ("Зөвхөн эхний үржигдэхүүнийг тооцжээ.", "Only the first factor was counted."))]),
                            ("\\frac{(x + 3)^6(1 - 2x)^2}{(x + 5)^{10}}", "(x+3)**6*(1-2*x)**2/(x+5)**10", -4, "2 - 4 - 2", "\\frac{6}{x + 3} - \\frac{4}{1 - 2x} - \\frac{10}{x + 5}", [(4, LM), (0, LD), (-2, ("$1 - 2x$ хаалтын уламжлалыг $-1$ гэж авчээ.", "The derivative of the bracket $1 - 2x$ was taken as $-1$."))]),
                            ("\\frac{(x + 1)^3(4 - x)^2}{(3x + 2)^4}", "(x+1)**3*(4-x)**2/(3*x+2)**4", Q(-7, 2), "3 - \\frac{2}{4} - \\frac{12}{2}", "\\frac{3}{x + 1} - \\frac{2}{4 - x} - \\frac{12}{3x + 2}", [(Q(-5, 2), LM), (Q(17, 2), LD), (Q(1, 2), ("$3x + 2$ хаалтын уламжлал $3$-ыг мартжээ.", "The derivative $3$ of the bracket $3x + 2$ was forgotten."))])])
def _(f, s, r, t, d, w):
    e = sp.sympify(s)
    assert sp.simplify(sp.diff(e, x) / e).subs(x, 0) == r and e.subs(x, 0) > 0
    return P(f"$f(x) = {f}$. $\\frac{{f'(0)}}{{f(0)}}$ харьцааг олоорой. Хаалтуудыг нээх шаардлагагүй.", f"$f(x) = {f}$. Find the ratio $\\frac{{f'(0)}}{{f(0)}}$. There is no need to expand.",
             n(r), [(n(v), "sign", fb) for v, fb in w],
             (f"$x = 0$ цэгийн ойролцоо $(\\ln f(x))' = \\frac{{f'(x)}}{{f(x)}}$. Логарифмын чанараар энэ нь ${d}$. $x = 0$ үед ${t} = {rat(r)}$.", f"Near $x = 0$, $(\\ln f(x))' = \\frac{{f'(x)}}{{f(x)}}$. By the laws of logarithms this is ${d}$. At $x = 0$ it is ${t} = {rat(r)}$."),
             ("$\\ln f(x)$ функцийн уламжлал юу вэ? Логарифмын чанарыг ашиглаарай.", "What is the derivative of $\\ln f(x)$? Use the laws of logarithms."), [f"Eq(simplify(diff({s}, x).subs(x, 0)/({s}).subs(x, 0)), {S(r)})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Дүрмүүдийг мэдэхээс гадна санаа хэрэгтэй бодлогууд.", "Problems that need an idea as well as the rules."),
         ("Үржвэр, ногдвор, давхар функцийн дүрмийг шинэ нөхцөлд хэрэглэх.", "Use the product, quotient and chain rules in new situations."),
         ("Уламжлал нь тэг, өмнөхтэйгөө адил эсвэл хураагдах функцийг хайгаарай.", "Look for a function whose derivative is zero, repeats or cancels."))


@X.kind("multi-step", 4, [("x^x", "x\\ln x", "\\ln x + 1", "4 + 4\\ln 2", ["4", "4 + 2\\ln 2", "4\\ln 2"], "exp(x*log(x))", "4+4*log(2)"), ("x^{x^2}", "x^2\\ln x", "2x\\ln x + x", "32 + 64\\ln 2", ["32", "32 + 32\\ln 2", "64\\ln 2"], "exp(x**2*log(x))", "32+64*log(2)"), ("x^{3 - x}", "(3 - x)\\ln x", "-\\ln x + \\frac{3 - x}{x}", "1 - 2\\ln 2", ["1", "1 + 2\\ln 2", "-2\\ln 2"], "exp((3-x)*log(x))", "1-2*log(2)")])
def _(f, u, du, r, w, s, sr):
    e = sp.lambdify(x, sp.sympify(s), "math")
    assert abs((e(2 + 1e-6) - e(2 - 1e-6)) / 2e-6 - float(sp.sympify(sr))) < 1e-5
    return P(f"$x > 0$ үед $f(x) = {f}$. $f'(2)$-ын яг утгыг олоорой. Хариунд $\\ln 2$ үлдэнэ.", f"$f(x) = {f}$ for $x > 0$. Find the exact value of $f'(2)$. Leave $\\ln 2$ in the answer.",
             f"${r}$", [(f"${w[0]}$", "half-product", ("Илтгэгч нь бас хувьсагч тул зэрэгт функцийн дүрэм дангаараа хүрэлцэхгүй.", "The exponent varies too, so the power rule alone is not enough.")), (f"${w[1]}$", "sign", ("$\\ln 2$-ын өмнөх коэффициентийг шалгаарай.", "Check the coefficient of $\\ln 2$.")), (f"${w[2]}$", "half-product", ("$\\ln x$ үржигдэхүүний уламжлалаас гарах гишүүнийг мартжээ.", "The term from the derivative of the factor $\\ln x$ was forgotten."))],
             (f"${f} = e^{{{u}}}$. $f'(x) = {f}\\left({du}\\right)$. $f'(2) = {r}$.",) * 2,
             ("$x = e^{\\ln x}$ тул функцийг $e$-ийн зэрэг болгож бичээрэй.", "Since $x = e^{\\ln x}$, write the function as a power of $e$."), [f"Eq(simplify(diff({s}, x).subs(x, 2) - ({sr})), 0)"])


@X.kind("multi-step", 5, [([1, 0, -3, 1], 2), ([1, 0, -7, 4], 3), ([1, -6, 9, -2], -1)])
def _(c, t):
    e = sum(a * x ** (3 - i) for i, a in enumerate(c))
    assert sp.discriminant(e, x) > 0  # three different real zeros
    p, d = e.subs(x, t), sp.diff(e, x).subs(x, t)
    s = -1 if t < 0 else 1
    r = Q(s * d, p)
    assert abs(sum(1 / (s * (t - float(sp.re(z)))) for z in sp.Poly(e, x).nroots()) - float(r)) < 1e-9
    su = " + ".join(F(1, f"{t} - {z}" if s > 0 else f"{-t} + {z}") for z in "abc")
    end = (f"Иймд нийлбэр ${rat(r)}$.", f"So the sum is ${rat(r)}$.") if s > 0 else (f"$\\frac{{1}}{{-1 - a}} = -\\frac{{1}}{{1 + a}}$ тул нийлбэр ${rat(r)}$.", f"Since $\\frac{{1}}{{-1 - a}} = -\\frac{{1}}{{1 + a}}$, the sum is ${rat(r)}$.")
    work = "$\\frac{P'(x)}{P(x)} = \\frac{1}{x - a} + \\frac{1}{x - b} + \\frac{1}{x - c}$"
    return P(f"$P(x) = {pol(c)}$ олон гишүүнтийн гурван бодит язгуур $a$, $b$, $c$. ${su}$ нийлбэрийг олоорой.", f"The three real zeros of $P(x) = {pol(c)}$ are $a$, $b$, $c$. Find the sum ${su}$.",
             n(r), [(n(-r), "sign"), (n(1 / r), "swapped", ("Харьцааг урвуу авчээ.", "The ratio is upside down.")), (n(d), "value", (f"Энэ нь $P'({t})$. Үүнийг $P({t})$ утгад хуваах үлдсэн.", f"That is $P'({t})$. It still has to be divided by $P({t})$.") if s > 0 else (f"Энэ нь $P'({t})$. Үүнийг $P({t})$ утгад хувааж, гарсан тооны тэмдгийг солих үлдсэн.", f"That is $P'({t})$. It still has to be divided by $P({t})$, and then the sign must be changed.")), (n(p), "value", (f"Энэ нь $P({t})$, хайж буй нийлбэр биш.", f"That is $P({t})$, not the sum."))],
             (f"$P(x) = (x - a)(x - b)(x - c)$. Үржвэрийн дүрмээр {work}. $x = {t}$ үед $P'({t}) = {d}$, $P({t}) = {p}$. {end[0]}", f"$P(x) = (x - a)(x - b)(x - c)$. By the product rule {work}. At $x = {t}$, $P'({t}) = {d}$, $P({t}) = {p}$. {end[1]}"),
             ("Язгууруудыг олох хэрэггүй. $(x - a)(x - b)(x - c)$ үржвэрийн уламжлалыг $P(x)$-д хувааж үзээрэй.", "There is no need to find the zeros. Divide the derivative of $(x - a)(x - b)(x - c)$ by $P(x)$."), [f"Eq({s}*diff({e}, x).subs(x, {t})/({e}).subs(x, {t}), {S(r)})"])


@X.kind("multi-step", 4, [("x^2 - x", x**2 - x, 2, 5, [3], "3^5"), ("x^2 - 2x", x**2 - 2 * x, 3, 4, [4], "4^4"), ("x^2 - 3", x**2 - 3, 1, 6, [2, -4], "(2 \\cdot (-4))^3")])
def _(f, e, a, N, m, p):
    v, r = a, 1
    for _k in range(N):
        r *= int(sp.diff(e, x).subs(x, v))
        v = int(e.subs(x, v))
    assert v == a

    def it(t):
        for _k in range(N):
            t = e.subs(x, t)
        return t
    h = Q(1, 10**9)
    assert abs((it(a + h) - it(a - h)) / (2 * h) - r) < Q(1, 100)
    N_ = lambda t: f"${big(t)}$"
    cyc = len(m) == 2
    st = "f(" * N + "x" + ")" * N
    why = (f"$f(1) = -2$, $f(-2) = 1$ тул утгууд $1$ ба $-2$ хоёрын хооронд ээлжилнэ. $f'(1) = 2$, $f'(-2) = -4$. ${N}$ үржигдэхүүний үржвэр ${p} = {big(r)}$.", f"$f(1) = -2$, $f(-2) = 1$, so the values alternate between $1$ and $-2$. $f'(1) = 2$, $f'(-2) = -4$. The product of the ${N}$ factors is ${p} = {big(r)}$.") if cyc else \
        (f"$f({a}) = {a}$ тул дотоод бүх утга ${a}$ хэвээр. Давхарга бүр $f'({a}) = {m[0]}$ үржигдэхүүн өгнө: $h'({a}) = {p} = {big(r)}$.", f"$f({a}) = {a}$, so every inner value stays ${a}$. Each layer gives the factor $f'({a}) = {m[0]}$: $h'({a}) = {p} = {big(r)}$.")
    return P(f"$f(x) = {f}$, $h(x) = {st}$, энд $f$-ийг ${N}$ удаа дараалан хэрэглэсэн. {E_(f"h'({a})", a, 'acc')} олоорой.", f"$f(x) = {f}$, $h(x) = {st}$, where $f$ is used ${N}$ times in a row. Find $h'({a})$.",
             N_(r), [(N_(sum((m * N)[:N])), "half-product", ("Давхарга бүрийн уламжлал нэмэгдэхгүй, үржигдэнэ.", "The derivatives of the layers are multiplied, not added.")), (N_(m[0]), "no-inner", (f"Энэ нь $f'({a})$, зөвхөн нэг давхаргын уламжлал.", f"That is $f'({a})$, the derivative of a single layer.")), (N_(m[0] ** N if cyc else m[0] ** (N - 1)), "wrong-place", ("Бүх давхаргад $f'(1)$ авчээ. $f(1) = -2$ тул налалтыг ээлжлэн $1$ ба $-2$ дээр авна.", "The slope $f'(1)$ was used in every layer. Since $f(1) = -2$, the slope is taken at $1$ and at $-2$ in turn.") if cyc else ("Нэг давхарга дутуу тоолжээ.", "One layer is missing."))],
             why, (f"Хаалтуудыг нээх хэрэггүй. $f({a})$, $f(f({a}))$ утгыг олоорой.", f"Do not expand. Find $f({a})$, $f(f({a}))$."), [f"Eq({'*'.join(f'({t})' for t in (m * N)[:N])}, {r})", f"Eq(({e}).subs(x, ({e}).subs(x, {a})), {a})"])


@X.kind("multi-step", 5, [("f'(x) = g(x)", "g'(x) = -f(x)", 3, 4, "(f(5))^2 + (g(5))^2", "f^2 + g^2", 25, "2fg + 2g \\cdot (-f)", ("3*cos(x)+4*sin(x)", "4*cos(x)-3*sin(x)", 1, 1, 1, -1),
                              [(7, ("Квадратуудыг мартжээ.", "The squares were forgotten.")), (49, ("Нийлбэрийн квадрат биш, квадратуудын нийлбэр байна.", "It is a sum of squares, not the square of a sum.")), (5, ("Энэ нь хайж буй утгын квадрат язгуур.", "That is the square root of the value asked for."))]),
                            ("f'(x) = g(x)", "g'(x) = f(x)", 5, 3, "(f(4))^2 - (g(4))^2", "f^2 - g^2", 16, "2fg - 2gf", ("5*cosh(x)+3*sinh(x)", "5*sinh(x)+3*cosh(x)", 1, -1, 1, 1),
                             [(2, ("Квадратуудыг мартжээ.", "The squares were forgotten.")), (4, ("Энэ нь хайж буй утгын квадрат язгуур.", "That is the square root of the value asked for.")), (34, ("Квадратуудыг нэмэх биш, хасна.", "The squares are subtracted, not added."))]),
                            ("f'(x) = 2g(x)", "g'(x) = -3f(x)", 2, 1, "3(f(7))^2 + 2(g(7))^2", "3f^2 + 2g^2", 14, "6f \\cdot 2g + 4g \\cdot (-3f)", ("2*cos(sqrt(6)*x)+2*sin(sqrt(6)*x)/sqrt(6)", "cos(sqrt(6)*x)-6*sin(sqrt(6)*x)/sqrt(6)", 3, 2, 2, -3),
                             [(8, ("Квадратуудыг мартжээ.", "The squares were forgotten.")), (5, ("Коэффициентүүдийг мартжээ.", "The coefficients were forgotten.")), (11, ("Коэффициентүүдийн байрыг сольжээ.", "The coefficients are swapped."))])])
def _(e1, e2, a, b, ask, u, r, d, c, w):
    f, g = sp.sympify(c[0]), sp.sympify(c[1])
    assert sp.simplify(sp.diff(f, x) - c[4] * g) == 0 and sp.simplify(sp.diff(g, x) - c[5] * f) == 0 and f.subs(x, 0) == a and g.subs(x, 0) == b
    assert all(abs(sp.N((c[2] * f**2 + c[3] * g**2).subs(x, sp.Integer(t)), 40) - r) < 1e-9 for t in (4, 5, 7))
    return P(f"Бүх $x$-д ${e1}$, ${e2}$. $f(0) = {a}$, $g(0) = {b}$ бол ${ask}$ утгыг олоорой.", f"For every $x$, ${e1}$, ${e2}$. If $f(0) = {a}$, $g(0) = {b}$, find the value of ${ask}$.",
             n(r), [(n(v), "value", fb) for v, fb in w],
             (f"$u = {u}$ гэвэл $u' = {d} = 0$. Уламжлал нь үргэлж тэг тул $u$ тогтмол. Утга нь $x = 0$ үеийнхтэй адил: ${r}$.", f"Let $u = {u}$. Then $u' = {d} = 0$. The derivative is always zero, so $u$ is constant. Its value is the same as at $x = 0$: ${r}$."),
             (f"$u = {u}$ функцийн уламжлалыг олоорой.", f"Find the derivative of $u = {u}$."), [f"Eq({c[2]}*{a}**2 + ({c[3]})*{b}**2, {r})", f"Eq({2*c[2]*c[4]} + ({2*c[3]*c[5]}), 0)"])


@X.kind("multi-step", 5, [(2, 10, "1 + 2 \\cdot 2 + 3 \\cdot 2^2 + \\ldots + 10 \\cdot 2^9"), (3, 8, "1 + 2 \\cdot 3 + 3 \\cdot 3^2 + \\ldots + 8 \\cdot 3^7"), (Q(1, 2), 6, "1 + \\frac{2}{2} + \\frac{3}{2^2} + \\frac{4}{2^3} + \\frac{5}{2^4} + \\frac{6}{2^5}")])
def _(q, N, t):
    q = Q(q)
    r = sum(k * q ** (k - 1) for k in range(1, N + 1))
    e = (x ** (N + 1) - 1) / (x - 1)
    assert sp.diff(e, x).subs(x, q) == r
    V = lambda v: f"${big(v)}$" if Q(v).q == 1 else n(v)
    fr = f"\\frac{{{N+1}x^{{{N}}}(x - 1) - (x^{{{N+1}}} - 1)}}{{(x - 1)^2}}"
    fo = f"$1 + x + x^2 + \\ldots + x^{{{N}}} = \\frac{{x^{{{N+1}}} - 1}}{{x - 1}}$"
    ls = f"$1 + 2x + 3x^2 + \\ldots + {N}x^{{{N-1}}}$"
    return P(f"{fo} томьёоноос уламжлал авах замаар ${t}$ нийлбэрийг олоорой.", f"Use the derivative of {fo} to find the sum ${t}$.",
             V(r), [(V(e.subs(x, q)), "value", ("Энэ нь өгсөн томьёоны утга. Коэффициенттэй нийлбэр нь уламжлалаас гарна.", "That is the value of the given formula. The sum with coefficients comes from its derivative.")), (V(r - N * q ** (N - 1)), "missing", ("Сүүлийн нэмэгдэхүүнийг орхижээ.", "The last term was left out.")), (V(Q(N + 1) * q**N), "split-product", ("Хүртвэр ба хуваарийн уламжлалыг шууд хуваажээ. Ногдворын дүрмийг хэрэглээрэй.", "The derivatives of the numerator and the denominator were simply divided. Use the quotient rule."))],
             (f"Зүүн талын уламжлал {ls}, баруун талынх ${fr}$. $x = {rat(q)}$ гэж орлуулахад {V(r)}.", f"The derivative of the left side is {ls} and of the right side ${fr}$. Putting in $x = {rat(q)}$ gives {V(r)}."),
             ("Томьёоны зүүн талаас уламжлал аваад нийлбэртэй жишээрэй. $x$-ийн оронд ямар тоо тавих вэ?", "Differentiate the left side of the formula and compare with the sum. What number must $x$ be?"), [f"Eq(diff((x**{N+1}-1)/(x-1), x).subs(x, {S(q)}), {S(r)})", f"Eq(Sum(k*({S(q)})**(k-1), (k, 1, {N})).doit(), {S(r)})"])


PARTS = [A, B, C, D, E, F_, G, H, X]
