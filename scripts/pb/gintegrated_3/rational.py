# -*- coding: utf-8 -*-
"""Integrated Math 3 · Rational and radical functions.

Skill: read a quotient of polynomials and a square root through what they
forbid (a zero denominator, a negative radicand, a negative value of a root),
compute with them, and solve equations in which a step can add a false root.
What goes wrong: every zero of the denominator is called an asymptote, terms
are cancelled instead of factors, a restriction disappears with the cancelled
factor, a candidate is not checked in the original equation, or a true root is
thrown away only because it is negative.
Can do it: write a rational or radical model of a figure, a table or a story,
solve it, reject what does not fit, and say what the holes, the asymptotes and
the end of the domain mean in the situation.
"""
from math import gcd, sqrt

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, W, big, box_fig, curve, cylinder_fig, dec, geo_fig, note, plane, polygon, pt, rat, seg, table
from graph_kit import branches

UNIT, PREFIX = "rational-and-radical-functions", "im3-ra"
TITLE = ("Рационал ба язгуурт функц", "Rational & Radical Functions")
BLURB = ("Цоорхой ба асимптот, рационал илэрхийллийн үйлдэл, рационал ба язгуурт тэгшитгэл, анхны тэгшитгэлийг хангахгүй гадны шийд, тэдгээрийн загвар.",
         "Holes and asymptotes, operations on rational expressions, rational and radical equations with their extraneous roots, and models that lead to them.")
MASTERY = {
    "skill": ("Рационал ба язгуурт илэрхийллийн хориотой утгыг олж, түүгээр график, тэгшитгэл, загварыг тайлбарлана.",
              "Find what a rational or radical expression forbids and use it to explain graphs, equations and models."),
    "mistakes": [
        ("Хуваарийн тэг бүрийг босоо асимптот гэж үзэх.", "Calling every zero of the denominator a vertical asymptote."),
        ("Үржигдэхүүний оронд гишүүнийг хураах.", "Cancelling terms instead of factors."),
        ("Үржигдэхүүн хураагдахад түүний хориотой утгыг мартах.", "Forgetting the restriction when a factor cancels."),
        ("Гарсан шийдийг анхны тэгшитгэлд шалгахгүй орхих.", "Not checking a candidate in the original equation."),
        ("Сөрөг шийдийг зөвхөн сөрөг гэдгээр нь хаях.", "Rejecting a root only because it is negative."),
        ("Хугацаа, дундаж өртөг зэрэг харьцааг шууд нэмэх, дундажлах.", "Adding or averaging ratios such as times and average costs directly."),
    ],
    "canDo": ("Зураг, хүснэгт, өгүүлбэрээс рационал эсвэл язгуурт тэгшитгэл зохиож бодоод, анхны нөхцөлд тохирохгүй шийдийг хасаж, хариуг тайлбарлана.",
              "Set up a rational or radical equation from a figure, a table or a story, solve it, reject what does not fit the original condition and interpret the answer."),
}
WHY.update({
    "other-row": ("Мөр бүрийг тус тусад нь шалгаарай.", "Check every row on its own."),
    "example": ("Хэд хэдэн жишээ авч шалгаарай.", "Test a few examples."),
})

X = sp.Symbol("x")


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def w(v, tag, mn, en):
    return (v if isinstance(v, (str, tuple)) else n(v), tag, (mn, en))


def unit(v, mn, en):
    """A value with its unit in both languages."""
    v = v if isinstance(v, str) else rat(v)
    return (f"${v}$ {mn}", f"${v}$ {en}")


def S_(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def pz(*c, v="x"):
    """A polynomial from its coefficients, highest power first."""
    out, deg = "", len(c) - 1
    for i, a in enumerate(c):
        a, p = Q(a), deg - i
        if a == 0:
            continue
        m = "" if p == 0 else v if p == 1 else f"{v}^{p}"
        t = rat(abs(a)) if p == 0 or abs(a) != 1 else ""
        out += (("-" if a < 0 else "") if not out else (" - " if a < 0 else " + ")) + t + m
    return out or "0"


def fc(r, v="x"):
    """The factor with the root r: x - 2, and x itself for 0."""
    return pz(1, -Q(r), v=v)


def bf(r):
    return "x" if r == 0 else f"({fc(r)})"


def same(a, b):
    assert sp.simplify(sp.sympify(a) - sp.sympify(b)) == 0, (a, b)


SOME, ALL_, NONE_ = ("заримдаа", "sometimes"), ("үргэлж", "always"), ("хэзээ ч үгүй", "never")
THREE = (" Хариуг «үргэлж», «заримдаа», «хэзээ ч үгүй» гурвын нэгээр бичээрэй.", " Answer with one of the words “always”, “sometimes”, “never”.")
ONE_WORD = ("Гурван үгийн нэгээр хариулна.", "Answer with one of the three words.")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хуваарьт нь хувьсагчтай бутархай", "A fraction with a variable below"),
         ("Хуваарь тэг болох утгыг эхэлж тэмдэглээрэй.", "First note where the denominator is zero."),
         ("Рационал функцийн утга, хориотой утгыг хүснэгт, график, зургаас олох.", "Find values and excluded values of a rational function from tables, graphs and figures."),
         ("Хуваарь тэг бол утга байхгүй. Хуваарь тэг биш, хүртвэр тэг бол утга нь $0$.", "If the denominator is zero there is no value. If only the numerator is zero the value is $0$."))


@A.kind("recall", 1, [([(-2, 0, 2), (-1, 3, 0), (0, 4, 1), (1, 0, 0), (2, 5, -5), (3, -2, 4)],),
                      ([(1, 6, 3), (2, 0, 5), (3, 0, -1), (4, 0, 0), (5, 7, 1), (6, 0, 2)],),
                      ([(-3, 0, 0), (-2, 1, 0), (-1, 0, 4), (0, 2, 2), (1, 5, 0), (2, 0, -3)],)])
def _(rows):
    z = sum(1 for _, p, q in rows if p == 0 and q != 0)
    e = sum(1 for _, p, q in rows if q == 0)
    b = sum(1 for _, p, q in rows if p == 0 and q == 0)
    T = table(["$x$", "$p(x)$", "$q(x)$"], [[n(a) for a in r] for r in rows])
    return P(f"Хүснэгтэд $p$ ба $q$ функцийн утгыг өгөв. $f(x) = {F('p(x)', 'q(x)')}$ байг.{T}Хүснэгтийн хэдэн $x$-ийн хувьд $f(x) = 0$ байх, хэдэн $x$-ийн хувьд $f(x)$ утгагүй байх вэ? Энэ хоёр тоог дарааллаар нь хос болгон бичээрэй.",
             f"The table gives values of the functions $p$ and $q$. Let $f(x) = {F('p(x)', 'q(x)')}$.{T}For how many $x$ in the table is $f(x) = 0$, and for how many $x$ does $f(x)$ have no value? Write the two numbers as a pair in this order.",
             f"$({z},\\ {e})$",
             [w(f"$({z + b},\\ {e})$", "zero-over-zero", "Хүртвэр, хуваарь хоёулаа тэг бол бутархай утгагүй, тэг биш.", "When both the top and the bottom are zero the fraction has no value; it is not zero."),
              w(f"$({z + b},\\ {e - b})$", "zero-over-zero", f"${F(0, 0)}$ нь тэг биш, утгагүй.", f"${F(0, 0)}$ is not zero, it has no value."),
              w(f"$({z},\\ {e - b})$", "zero-over-zero", "Хүртвэр, хуваарь хоёулаа тэг болсон мөрийг орхижээ. Тэнд ч утга байхгүй.", "The row where both are zero was left out. There is no value there either."),
              w(f"$({e},\\ {z})$", "order", "Хос дахь тоонуудын байр солигджээ.", "The numbers of the pair are in the wrong order.")],
             (f"$q(x) = 0$ байх мөрийн тоо ${e}$, тэнд $f(x)$ утгагүй. Үлдсэн мөрүүдээс $p(x) = 0$ байх мөрийн тоо ${z}$, тэнд $f(x) = 0$.",
              f"The number of rows with $q(x) = 0$ is ${e}$, and $f(x)$ has no value there. Among the other rows the number with $p(x) = 0$ is ${z}$, and there $f(x) = 0$."),
             ("Эхлээд $q(x)$ баганыг, дараа нь $p(x)$ баганыг шалгаарай.", "Check the $q(x)$ column first, then the $p(x)$ column."),
             [f"Eq({z} + {b}, {[r[1] for r in rows].count(0)})", f"Eq({e}, {[r[2] for r in rows].count(0)})"])


@A.kind("compare", 1, [(1, 4, 2), (-3, 1, 4), (2, 3, 1)])
def _(c, d, good):
    # every row equals x + c, one of them for every x
    ex = F(pz(1, c, d, c * d), f"x^2 + {d}")
    o = [F(pz(1, 0, -c * c), pz(1, -c)), F(pz(1, c, 0), "x"), F(pz(1, 2 * c, c * c), pz(1, c))]
    rows = [[n(i), f"${ex if i == good else o.pop(0)}$"] for i in range(1, 5)]
    t = pz(1, c)
    return P(f"Хүснэгтийн дөрвөн илэрхийлэл бүгд хялбарчлахад ${t}$ болно.{table(['Дугаар', 'Илэрхийлэл'], rows)}Тэдгээрийн нэг нь бүх бодит $x$-ийн хувьд ${t}$ илэрхийлэлтэй тэнцүү. Түүний дугаарыг бичээрэй.",
             f"All four expressions in the table simplify to ${t}$.{table(['Number', 'Expression'], rows)}One of them equals ${t}$ for every real $x$. Write its number.",
             n(good), [(n(i), "other-row", ("Энэ мөрийн хуваарь тэг болох $x$ байгаа.", "The denominator of this row is zero for some $x$.")) for i in range(1, 5) if i != good],
             (f"$x^2 + {d}$ хэзээ ч тэг болохгүй тул ${good}$ дугаартай илэрхийлэлд хориотой утга алга: ${ex} = {t}$. Бусад гурвынх нь хуваарь нэг $x$ дээр тэг болно.",
              f"$x^2 + {d}$ is never zero, so expression number ${good}$ has no excluded value: ${ex} = {t}$. In the other three the denominator is zero for one $x$."),
             ("Хуваарь бүр тэг болж чадах уу?", "Can each denominator be zero?"),
             [f"Eq(simplify((x**3 + ({c})*x**2 + {d}*x + ({c * d}))/(x**2 + {d}) - x - ({c})), 0)", f"{d} > 0"])


@A.kind("figure", 1, [(5, 10, 20), (4, 10, 20), (5, 10, 25)])
def _(a, b, c):
    y = [100 // v for v in (a, b, c)]
    assert all(100 % v == 0 for v in (a, b, c))
    s1, s2 = y[0] - y[1], y[1] - y[2]
    f = lambda t: 100 / t if t > 0 else None
    fig = tuple(plane(x=(0, 30), y=(0, 30), xStep=5 if a == 5 else 2, yStep=5 if c != 25 else 2, xLabel=("км/л", "km/L")[k], yLabel=("л", "L")[k], paths=curve(f, (3, 30), (0, 30)),
                      points=[(a, y[0], "A"), (b, y[1], "B"), (c, y[2], "C")]) for k in (0, 1))
    L = lambda v: unit(v, "литр", "litres")
    return P(f"Машин $1$ литр түлшээр $x$ км явдаг бол $100$ км замд $y = {F(100, 'x')}$ литр түлш зарцуулна. Зурагт энэ функцийн график ба гурван машиныг харуулав. Нэг айл $A$ машинаа $B$ машинаар, нөгөө айл $B$ машинаа $C$ машинаар сольжээ. Эхний айл $100$ км тутамд нөгөө айлаас хэдэн литр түлш илүү хэмнэх вэ?",
             f"A car that goes $x$ km on $1$ litre of fuel uses $y = {F(100, 'x')}$ litres for $100$ km. The figure shows the graph of this function and three cars. One family changes car $A$ for car $B$, another changes car $B$ for car $C$. How many litres more does the first family save on every $100$ km than the second?",
             L(s1 - s2),
             [w(L(s1), "one-part-only", "Энэ бол зөвхөн эхний айлын хэмнэлт.", "This is only what the first family saves."),
              w(L(s2), "one-part-only", "Энэ бол зөвхөн хоёр дахь айлын хэмнэлт.", "This is only what the second family saves."),
              w(L(s1 + s2), "added", "Хоёр хэмнэлтийг нэмжээ.", "This adds the two savings."),
              w(L(y[0]), "wrong-quantity", "Энэ бол $A$ машины зарцуулах түлш.", "This is the fuel used by car $A$.")],
             (f"$100$ км замд $A$ машин ${y[0]}$ л, $B$ машин ${y[1]}$ л, $C$ машин ${y[2]}$ л зарцуулна. Хэмнэлт нь ${y[0]} - {y[1]} = {s1}$ л ба ${y[1]} - {y[2]} = {s2}$ л. Зөрүү нь ${s1} - {s2} = {s1 - s2}$ л.",
              f"For $100$ km car $A$ uses ${y[0]}$ L, car $B$ ${y[1]}$ L and car $C$ ${y[2]}$ L. The savings are ${y[0]} - {y[1]} = {s1}$ L and ${y[1]} - {y[2]} = {s2}$ L. The difference is ${s1} - {s2} = {s1 - s2}$ L."),
             ("Хэмнэсэн түлшийг босоо тэнхлэгээс уншина.", "The fuel saved is read on the vertical axis."),
             [f"Eq((Rational(100,{a}) - Rational(100,{b})) - (Rational(100,{b}) - Rational(100,{c})), {s1 - s2})"], fig=fig)


@A.kind("modelling", 2, [(6, 4, 8), (5, 3, 2), (9, 4, 8)])
def _(H, d, s):
    x = Q(H * s, d + s)
    assert x.q == 1 and 0 < x < H
    h = float(x)
    k = 9.0 / (d + s)
    pts = {"A": (0, 0), "L": (0, H * k), "B": (d * k, 0), "T": (d * k, h * k), "E": ((d + s) * k, 0),
           "h_": (-0.75, H * k / 2), "x_": (d * k + 0.4, h * k / 2), "d_": (d * k / 2, -0.5), "s_": ((d + s / 2) * k, -0.5)}
    assert abs(H * s - h * (d + s)) < 1e-9  # L, T and E are on one line
    fig = tuple(geo_fig(pts, [seg("A", "L"), seg("B", "T"), seg("A", "E"), seg("L", "E", dashed=True), note("h_", f"{H} {u}"), note("x_", "x"), note("d_", f"{d} {u}"), note("s_", f"{s} {u}")], show=["L"], height=190) for u in ("м", "m"))
    for f_ in fig:
        for p in f_["geo"]["points"]:
            if p["id"] == "L":
                p["label"] = " "
    M = lambda v: unit(v, "м", "m")
    lt = F(f"{d}x", f"{H} - x")
    return P(f"Зурагт ${H}$ м өндөр гэрэлтүүлгийн шон, түүнээс ${d}$ м зайд босгосон $x$ м өндөр баганыг харуулав. Баганын сүүдэр ${s}$ м урт байх $x$-ийг олоорой.",
             f"The figure shows a lamp post ${H}$ m high and a pole $x$ m high standing ${d}$ m from it. Find the $x$ for which the pole's shadow is ${s}$ m long.",
             M(x),
             [w(M(Q(H * d, d + s)), "wrong-triangle", "Энэ бол гэрэл баганын оройгоос хэдэн метр дээр байгааг заана.", "This is how many metres the lamp is above the top of the pole."),
              w(M(Q(H * s, d)), "part-for-whole", f"Том гурвалжны суурь ${d}$ м биш, ${d} + {s} = {d + s}$ м.", f"The base of the large triangle is not ${d}$ m but ${d} + {s} = {d + s}$ m."),
              w(M(Q(H * d, s)), "inverted-ratio", "Харьцааны хоёр суурийн байр солигдсон, том гурвалжны суурийг ч буруу авчээ.", "The two bases of the ratio are swapped, and the base of the large triangle is wrong too."),
              w(M(abs(H - s)), "difference", "Төстэй гурвалжинд талуудын зөрүү биш, харьцаа тэнцүү.", "In similar triangles the ratios of the sides are equal, not the differences.")],
             (f"Сүүдрийн уртыг $s$ гэвэл төстэй гурвалжнаас ${F('x', H)} = {F('s', f's + {d}')}$, эндээс $s = {lt}$. ${lt} = {s}$ бол ${d}x = {H * s} - {s}x$, ${d + s}x = {H * s}$, $x = {x}$.",
              f"Let the shadow be $s$ long. The similar triangles give ${F('x', H)} = {F('s', f's + {d}')}$, so $s = {lt}$. If ${lt} = {s}$, then ${d}x = {H * s} - {s}x$, ${d + s}x = {H * s}$ and $x = {x}$."),
             ("Зурагт хоёр төстэй гурвалжин бий.", "There are two similar triangles in the figure."),
             [f"Eq(Rational({d}*{x}, {H} - {x}), {s})"], fig=fig)


@A.kind("direct", 2, [(3, 2, 1, 999), (5, 2, -1, 1001), (4, -1, 2, 98)])
def _(a, b, c, x):
    # (ax + b)/(x + c) = a + (b - ac)/(x + c)
    r, D = b - a * c, x + c
    s = dec(Q(a * x + b, D))
    sg_ = "-" if r < 0 else "+"
    return P(f"$f(x) = {F(pz(a, b), pz(1, c))}$ байг. Тооны машингүйгээр $f({x})$ утгыг аравтын бутархайгаар бичээрэй.",
             f"Let $f(x) = {F(pz(a, b), pz(1, c))}$. Without a calculator, write $f({x})$ as a decimal.",
             f"${s}$",
             [w(f"${a}$", "asymptote-as-value", f"$y = {a}$ бол хэвтээ асимптот. Функцийн утга түүнд ойрхон боловч тэнцүү биш.", f"$y = {a}$ is the horizontal asymptote. The value is close to it but not equal to it."),
              w(f"${dec(a - Q(r, D))}$", "wrong-side", f"Утга ${a}$ тооны нөгөө талд байна. Үлдэгдлийн тэмдгийг шалгаарай.", f"The value is on the other side of ${a}$. Check the sign of the remainder."),
              w(f"${dec(a + Q(b, D))}$", "no-remainder", f"Хүртвэрийн ${b}$ тоог шууд үлдэгдэл гэж авчээ. Эхлээд ${a}({pz(1, c)})$ хэсгийг ялгана.", f"This takes the ${b}$ of the numerator for the remainder. First split off ${a}({pz(1, c)})$."),
              w(f"${dec(a + Q(r, 10 * D))}$", "place-value", "Аравтын орон нэгээр зөржээ.", "This is off by one decimal place.")],
             (f"${pz(a, b)} = {a}({pz(1, c)}) {sg_} {abs(r)}$ тул $f(x) = {a} {sg_} {F(abs(r), pz(1, c))}$. $f({x}) = {a} {sg_} {F(abs(r), D)} = {s}$.",
              f"${pz(a, b)} = {a}({pz(1, c)}) {sg_} {abs(r)}$, so $f(x) = {a} {sg_} {F(abs(r), pz(1, c))}$. Then $f({x}) = {a} {sg_} {F(abs(r), D)} = {s}$."),
             ("Хүртвэрийг хуваарийн тоон үржвэр ба үлдэгдлийн нийлбэр болгон бичээрэй.", "Write the numerator as a number times the denominator plus a remainder."),
             [f"Eq(Rational({a * x + b}, {D}), Rational('{s}'))"])


@A.kind("figure", 2, [(2, 3, 12), (3, 2, 30), (4, 1, 28)])
def _(p, q, x):
    a, b, r = p * q, p * p * q, Q(x, p)
    G = (0, 8)
    f, g = (lambda t: a / t if t > 0 else None), (lambda t: b / t ** 2 if t > 0 else None)
    c1, c2 = curve(f, (0.3, 8), G), curve(g, (0.3, 8), G)
    T = lambda v: unit(v, "дахин", "times")
    return P(f"Зурагт $y = {F('a', 'x')}$ (улбар шар) ба $y = {F('b', 'x^2')}$ (цэнхэр) функцийн графикийг $x > 0$ үед харуулав. $x = {x}$ үед улбар шар график цэнхэр графикаас хэд дахин өндөр байх вэ?",
             f"The figure shows the graphs of $y = {F('a', 'x')}$ (orange) and $y = {F('b', 'x^2')}$ (blue) for $x > 0$. How many times as high as the blue graph is the orange graph at $x = {x}$?",
             T(r),
             [w(T(x), "ignored-constants", f"$a$ ба $b$ тэнцүү биш. График $x = {p}$ үед огтлолцсоныг ашиглаарай.", f"$a$ and $b$ are not equal. Use the fact that the graphs meet at $x = {p}$."),
              w(T(Q(x, q)), "swapped-coordinates", "Огтлолцлын цэгийн $y$ координатаар хуваажээ.", "This divides by the $y$-coordinate of the meeting point."),
              w(T(x * p), "inverted-ratio", "$b : a$ харьцаагаар хуваахын оронд үржүүлжээ.", "This multiplies by the ratio $b : a$ instead of dividing."),
              w(T(x - p), "difference", "Хэд дахин гэдгийг хасах үйлдлээр олохгүй.", "“How many times” is not found by subtracting.")],
             (f"Харьцаа нь ${F('a', 'x')} \\div {F('b', 'x^2')} = {F('ax', 'b')}$, өөрөөр хэлбэл $x$-тэй шууд пропорционал. $x = {p}$ үед харьцаа $1$ тул $x = {x}$ үед ${x} \\div {p} = {r}$.",
              f"The ratio is ${F('a', 'x')} \\div {F('b', 'x^2')} = {F('ax', 'b')}$, which is proportional to $x$. At $x = {p}$ it is $1$, so at $x = {x}$ it is ${x} \\div {p} = {r}$."),
             ("Хоёр функцийн харьцааг бичиж хялбарчлаарай. Огтлолцсон цэгт харьцаа хэд вэ?", "Write the ratio of the two functions and simplify it. What is it where the graphs meet?"),
             [f"Eq(Rational({a},{x})/Rational({b},{x}**2), {r})", f"Eq(Rational({a},{p}), Rational({b},{p}**2))"],
             fig=plane(x=G, y=G, paths=c1 + c2, blue=list(range(len(c1), len(c1) + len(c2))), points=[(p, q)]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Дасгал: цоорхой ба асимптот", "Drill: holes and asymptotes"),
         ("Үржигдэхүүнд задалж, хураасны дараа дүгнэлт хийнэ.", "Factor and cancel before you conclude."),
         ("Цоорхой, босоо асимптот, хэвтээ асимптотыг томьёо, хүснэгт, графикаас ялгах.", "Tell holes, vertical asymptotes and horizontal asymptotes apart from a formula, a table or a graph."),
         ("Хуваарийн үржигдэхүүн бүрэн хураагдвал цоорхой, хуваарьт үлдвэл босоо асимптот гарна. Хол зайд зөвхөн тэргүүлэх гишүүд чухал.",
          "A factor cancelled completely from the denominator gives a hole, one that stays below gives a vertical asymptote. Far away only the leading terms matter."))


@B.kind("reverse", 1, [((-2, 1), (-2, 1, 3, 4)), ((-3, 2), (-3, -1, 2, 5, 6)), ((4,), (1, 4, 5, 7))])
def _(top, S0):
    pairs = [(a, b) for a in S0 for b in S0 if a < b]
    k = len([p for p in pairs if len([r for r in p if r not in top]) == 1])
    two = len([p for p in pairs if not set(p) & set(top)])
    al, r_ = len(pairs), len(S0) - len(top)
    num = "".join(f"({fc(r)})" for r in reversed(top)) if len(top) > 1 else fc(top[0])
    lst = ",\\ ".join(map(str, S0))
    ff = F(num, "(x - a)(x - b)")
    slip = ("Хосуудыг бүгдийг нь жагсаагаад дахин тоолоорой.", "List all the pairs and count again.")
    return P(f"$f(x) = {ff}$ байг. $a$, $b$ тоог ${lst}$ тоонуудаас авна, $a < b$. Графикт яг нэг босоо асимптот байх хэдэн $(a,\\ b)$ хос байх вэ?",
             f"Let $f(x) = {ff}$. The numbers $a$ and $b$ are taken from ${lst}$, with $a < b$. For how many pairs $(a,\\ b)$ does the graph have exactly one vertical asymptote?",
             n(k), [w(al, "all-pairs", "Энэ бол $a < b$ байх бүх хосын тоо.", "This is the number of all pairs with $a < b$."),
                    w(two, "two-asymptotes", "Энэ бол хуваарьт юу ч хураагдахгүй хосын тоо. Тэнд хоёр босоо асимптот гарна.", "This is the number of pairs for which nothing cancels. They give two vertical asymptotes."),
                    w(2 * k, "ordered-twice", "Хос бүрийг хоёр удаа тоолжээ. $a < b$ байх ёстой.", "This counts each pair twice. Remember that $a < b$."),
                    w(k + 1, "miscounted", *slip), w(k + 2, "miscounted", *slip)],
             (f"Хуваарийн яг нэг үржигдэхүүн хураагдах ёстой: хосын нэг тоо хүртвэрийн тэгүүдээс (${len(top)}$ боломж), нөгөө нь үлдсэн тоонуудаас (${r_}$ боломж). Иймд ${len(top)} \\cdot {r_} = {k}$ хос байна.",
              f"Exactly one factor of the denominator must cancel: one number of the pair is a zero of the numerator (${len(top)}$ possible), the other is one of the remaining numbers (${r_}$ possible). So there are ${len(top)} \\cdot {r_} = {k}$ pairs."),
             ("Хуваарийн ямар үржигдэхүүн хураагдвал асимптот алга болох вэ?", "Which factor of the denominator must cancel to lose an asymptote?"),
             [f"Eq({len(top)}*{r_}, {k})", f"Eq({al}, binomial({len(S0)}, 2))"])


@B.kind("figure", 2, [(2, 1, -1), (-1, 2, 3), (3, -1, 1)])
def _(a, p, z):
    G = (-8, 8)
    f = lambda t: a * (t - z) / (t - p)
    y = a * (p - z)
    g = pz(a, -a * z)
    return P(f"Зурагт $f(x) = {F('ax + b', fc(p))}$ функцийн график, түүний асимптотуудыг харуулав. $g(x) = ({fc(p)}) \\cdot f(x)$ функцийн график нэг цоорхойтой. Цоорхойн координатыг олоорой.",
             f"The figure shows the graph of $f(x) = {F('ax + b', fc(p))}$ and its asymptotes. The graph of $g(x) = ({fc(p)}) \\cdot f(x)$ has one hole. Find the coordinates of the hole.",
             f"${pt(p, y)}$",
             [w(f"${pt(p, a)}$", "asymptote-as-height", f"$y = {a}$ бол $f$ функцийн хэвтээ асимптот, цоорхойн өндөр биш.", f"$y = {a}$ is the horizontal asymptote of $f$, not the height of the hole."),
              w(f"${pt(z, 0)}$", "zero-not-hole", "Энэ бол $f$ функцийн график $x$ тэнхлэгийг огтлох цэг.", "This is where the graph of $f$ crosses the $x$-axis."),
              w(f"${pt(p, 0)}$", "zero-factor", f"$x = {p}$ үед $g$ тодорхойлогдоогүй. Өндрийг хураасан хэлбэрээс олно.", f"$g$ is not defined at $x = {p}$. The height comes from the simplified form."),
              w(f"${pt(p, -y)}$", "sign-slip", "Орлуулах үеийн тэмдгийг шалгаарай.", "Check the sign when you substitute.")],
             (f"Хэвтээ асимптот $y = {a}$ тул $a = {a}$. График $x$ тэнхлэгийг $x = {z}$ дээр огтолдог тул хүртвэр нь ${g}$. $x \\ne {p}$ үед $g(x) = {g}$. Энэ илэрхийлэл $x = {p}$ үед ${y}$ болно. Цоорхой ${pt(p, y)}$.",
              f"The horizontal asymptote is $y = {a}$, so $a = {a}$. The graph crosses the $x$-axis at $x = {z}$, so the numerator is ${g}$. For $x \\ne {p}$ we have $g(x) = {g}$. At $x = {p}$ this expression is ${y}$. The hole is ${pt(p, y)}$."),
             ("$f$ функцийн хүртвэрийг зургаас сэргээгээрэй.", "Recover the numerator of $f$ from the figure."),
             [f"Eq({a}*({p} - ({z})), {y})", f"Eq(limit((x - ({p}))*({a}*(x - ({z}))/(x - ({p}))), x, {p}), {y})"],
             fig=plane(x=G, y=G, paths=branches(f, [p], G, G), verticals=[dict(x=p, dashed=True)], lines=[(0, a, None, True)]))


@B.kind("recall", 2, [(0,), (1,), (2,)])
def _(i):
    iv = F(1, "f(x)")
    st = [("$f$ ба $g$ рационал функцийн график хоёулаа $x = 2$ босоо асимптоттой бол $y = f(x) + g(x)$ функцийн график ч $x = 2$ босоо асимптоттой.",
           "If the graphs of the rational functions $f$ and $g$ both have the vertical asymptote $x = 2$, then the graph of $y = f(x) + g(x)$ also has the vertical asymptote $x = 2$."),
          (f"$f$ рационал функцийн график $x = 2$ босоо асимптоттой бол $y = {iv}$ функцийн график ч $x = 2$ босоо асимптоттой.",
           f"If the graph of the rational function $f$ has the vertical asymptote $x = 2$, then the graph of $y = {iv}$ also has the vertical asymptote $x = 2$."),
          ("$f$ рационал функцийн график $x = 2$ босоо асимптоттой, $p(x)$ нь олон гишүүнт бол $y = f(x) + p(x)$ функцийн график ч $x = 2$ босоо асимптоттой.",
           "If the graph of the rational function $f$ has the vertical asymptote $x = 2$ and $p(x)$ is a polynomial, then the graph of $y = f(x) + p(x)$ also has the vertical asymptote $x = 2$.")][i]
    ans = (SOME, NONE_, ALL_)[i]
    s1, s2 = f"{F(1, 'x - 2')} + {F(3, 'x - 2')} = {F(4, 'x - 2')}", f"{F('x + 1', 'x - 2')} + {F(-3, 'x - 2')} = 1"
    why = [(f"${s1}$ үед асимптот хэвээр. Харин ${s2}$ үед асимптот алга болж, зөвхөн $x = 2$ дээр цоорхой үлдэнэ.",
            f"With ${s1}$ the asymptote stays. With ${s2}$ it disappears and only a hole at $x = 2$ is left."),
           (f"$x$ нь $2$-т ойртоход $f(x)$-ийн абсолют утга хязгааргүй өсөх тул ${iv}$ нь $0$ рүү ойртоно. Тэнд асимптот байхгүй.",
            f"As $x$ comes close to $2$ the absolute value of $f(x)$ grows without bound, so ${iv}$ comes close to $0$. There is no asymptote there."),
           ("$x$ нь $2$-т ойртоход $p(x)$ нь $p(2)$ тоо руу ойртоно. Абсолют утга нь хязгааргүй өсөж байгаа утгад ийм тоо нэмэхэд өсөлт зогсохгүй.",
            "As $x$ comes close to $2$, $p(x)$ comes close to the number $p(2)$. Adding this to values that grow without bound does not stop the growth.")][i]
    e0 = F(1, "x - 2")
    fb = [{ALL_: ("Хуваариуд нь ижил, нийлбэрт нь хураагдах хоёр бутархай олоорой.", "Find two fractions with the same denominator whose sum cancels."),
           NONE_: (f"$f(x) = g(x) = {e0}$ авч шалгаарай.", f"Test it with $f(x) = g(x) = {e0}$.")},
          {ALL_: (f"$f(x) = {e0}$ бол ${iv} = x - 2$ болно. Энэ шулуунд асимптот алга.", f"If $f(x) = {e0}$, then ${iv} = x - 2$. This line has no asymptote."),
           SOME: ("Үнэн байх жишээ хайж үзээрэй. Асимптотын ойролцоо урвуу утга үргэлж тэг рүү ойртоно.", "Look for an example where it is true. Near the asymptote the reciprocal always comes close to zero.")},
          {SOME: ("Асимптотыг алга болгох олон гишүүнт хайж үзээрэй. Тийм олон гишүүнт байхгүй.", "Look for a polynomial that removes the asymptote. There is none."),
           NONE_: (f"$f(x) = {e0}$, $p(x) = x$ авч шалгаарай.", f"Test it with $f(x) = {e0}$ and $p(x) = x$.")}][i]
    chk = [["Eq(simplify((x + 1)/(x - 2) - 3/(x - 2)), 1)"], ["Eq(limit(1/((x + 5)/(x - 2)), x, 2), 0)"], ["Eq(limit(1/(1/(x - 2) + x**2 - 7*x), x, 2), 0)"]][i]
    return P(f"«{st[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ?" + THREE[0], f"“{st[1]}” How often is this statement true?" + THREE[1],
             ans, [(v, "example", fb[v]) for v in (ALL_, SOME, NONE_) if v != ans] + [(("зөвхөн $x = 2$ үед", "only at $x = 2$"), "example", ONE_WORD)],
             why, ("Хуваарь нь $x = 2$ үед тэг болох энгийн жишээ аваарай.", "Take simple examples whose denominator is zero at $x = 2$."), chk)


@B.kind("reverse", 2, [(1, 0, 0), (0, 3, 1), (2, 0, 2)])
def _(t, c, i):
    # top = (x - a)(x + t a + c), so the hole is (a, (1 + t) a + c)
    top = ["x^2 - a^2", "x^2 + 3x - ax - 3a", "x^2 + ax - 2a^2"][i]
    fac = ["(x - a)(x + a)", "(x - a)(x + 3)", "(x - a)(x + 2a)"][i]
    a_ = sp.Symbol("a")
    raw = [X ** 2 - a_ ** 2, X ** 2 + 3 * X - a_ * X - 3 * a_, X ** 2 + a_ * X - 2 * a_ ** 2][i]
    assert sp.expand((X - a_) * (X + t * a_ + c) - raw) == 0
    red = ["x + a", "x + 3", "x + 2a"][i]
    ans = pz(1 + t, c)
    num = lambda v: str(raw.subs(a_, v))
    chk = lambda v: ("Гарсан тэгшитгэлээ $a = %d$ үеийн цоорхойгоор шалгаарай." % v, "Test your equation with the hole for $a = %d$." % v)
    return P(f"$f(x) = {F(top, 'x - a')}$ функцийн график $a$ тоо бүрийн хувьд нэг цоорхойтой. $a$ өөрчлөгдөхөд эдгээр цоорхой нэг шулуун дээр байрлана. Энэ шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.",
             f"For every number $a$ the graph of $f(x) = {F(top, 'x - a')}$ has one hole. As $a$ changes, the holes lie on one line. Write the equation of this line in the form $y = mx + b$.",
             f"$y = {ans}$",
             [w(f"$y = {['x', '3', 'x'][i]}$", "wrong-height", f"Цоорхойн өндрийг ${red}$ илэрхийлэлд $x = a$ гэж орлуулж олно.", f"The height of the hole comes from ${red}$ with $x = a$."),
              w(f"$y = {['2x + 1', '2x + 3', '2x'][i]}$", "substitution", *chk(1)),
              w(f"$y = {['0', 'x - 3', 'x + 2'][i]}$", "substitution", *chk(2)),
              w(f"$y = {['-2x', '3x', '-3x'][i]}$", "substitution", *chk(5))],
             (f"${top} = {fac}$ тул $x \\ne a$ үед $f(x) = {red}$. Цоорхойн $x$ координат $a$, $y$ координат ${pz(1 + t, c, v='a')}$. Иймд цоорхой бүр $y = {ans}$ шулуун дээр байна.",
              f"${top} = {fac}$, so $f(x) = {red}$ for $x \\ne a$. The hole has $x$-coordinate $a$ and $y$-coordinate ${pz(1 + t, c, v='a')}$. So every hole lies on the line $y = {ans}$."),
             ("Цоорхойн хоёр координатыг $a$-аар илэрхийлээрэй.", "Express both coordinates of the hole in terms of $a$."),
             [f"Eq(limit(({num(5)})/(x - 5), x, 5), {1 + t}*5 + {c})", f"Eq(limit(({num(7)})/(x - 7), x, 7), {1 + t}*7 + {c})"])


@B.kind("figure", 2, [(5, 3, "bottom"), (2, 3, "top"), (6, 4, "grow")])
def _(given, ans, mode):
    eq_ = ("Зэргүүд тэнцүү бол утга $0$ рүү ойртохгүй.", "If the degrees were equal the values would not come close to $0$.")
    if mode == "bottom":  # denominator of degree 5, values fall 100 times
        f, vals = (lambda t: Q(500 * t ** 3 + t, t ** 5 + 7)), ["0.05", "0.0005", "0.000005"]
        q = ("Хуваарь нь $5$-р зэргийн олон гишүүнт. Хүртвэр нь хэддүгээр зэргийн олон гишүүнт вэ?", "The denominator is a polynomial of degree $5$. What is the degree of the numerator?")
        why = ("$x$ нь $10$ дахин ихсэхэд $f(x)$ ойролцоогоор $100 = 10^2$ дахин багасаж байна. Иймд хуваарийн зэрэг хүртвэрийн зэргээс $2$-оор их, хүртвэрийн зэрэг $5 - 2 = 3$.",
               "When $x$ becomes $10$ times larger, $f(x)$ becomes about $100 = 10^2$ times smaller. So the degree of the denominator is $2$ more than that of the numerator, which is $5 - 2 = 3$.")
        wr = [(7, "Зэргийн зөрүүг нэмжээ. Утга багасаж байгаа тул хуваарийн зэрэг их.", "This adds the difference. The values fall, so the denominator has the larger degree."),
              (2, "Энэ бол хоёр зэргийн зөрүү.", "This is the difference of the two degrees."), (5, *eq_)]
    elif mode == "top":  # numerator of degree 2, values fall 10 times
        f, vals = (lambda t: Q(60 * t ** 2 + 1, t ** 3 + 4)), ["0.6", "0.06", "0.006"]
        q = ("Хүртвэр нь $2$-р зэргийн олон гишүүнт. Хуваарь нь хэддүгээр зэргийн олон гишүүнт вэ?", "The numerator is a polynomial of degree $2$. What is the degree of the denominator?")
        why = ("$x$ нь $10$ дахин ихсэхэд $f(x)$ ойролцоогоор $10$ дахин багасаж байна. Иймд хуваарийн зэрэг хүртвэрийн зэргээс $1$-ээр их, $2 + 1 = 3$.",
               "When $x$ becomes $10$ times larger, $f(x)$ becomes about $10$ times smaller. So the degree of the denominator is $1$ more than that of the numerator: $2 + 1 = 3$.")
        wr = [(1, "Утга багасаж байгаа тул хуваарийн зэрэг хүртвэрийнхээс их.", "The values fall, so the denominator has the larger degree."),
              (2, *eq_), (12, "$10$ дахин гэдэг нь зэргийн зөрүү биш, $10^1$.", "The $10$ is not the difference of the degrees; it is $10^1$.")]
    else:
        f, vals = (lambda t: Q(3 * t ** 6 + t, 100 * t ** 4 + 9)), ["300", "30000", "3000000"]
        q = ("Хүртвэр нь $6$-р зэргийн олон гишүүнт. Хуваарь нь хэддүгээр зэргийн олон гишүүнт вэ?", "The numerator is a polynomial of degree $6$. What is the degree of the denominator?")
        why = ("$x$ нь $10$ дахин ихсэхэд $f(x)$ ойролцоогоор $100 = 10^2$ дахин ихсэж байна. Иймд хүртвэрийн зэрэг хуваарийн зэргээс $2$-оор их, хуваарийн зэрэг $6 - 2 = 4$.",
               "When $x$ becomes $10$ times larger, $f(x)$ becomes about $100 = 10^2$ times larger. So the degree of the numerator is $2$ more than that of the denominator, which is $6 - 2 = 4$.")
        wr = [(8, "Утга өсөж байгаа тул хүртвэрийн зэрэг их.", "The values grow, so the numerator has the larger degree."), (2, "Энэ бол хоёр зэргийн зөрүү.", "This is the difference of the two degrees."),
              (6, "Зэргүүд тэнцүү бол утга хязгааргүй өсөхгүй.", "If the degrees were equal the values would not grow without bound.")]
    for t, v in zip((100, 1000, 10000), vals):
        assert abs(f(t) / Q(v) - 1) < Q(1, 100)
    rows = [[f"${big(t)}$", f"${big(int(v)) if v.isdigit() else v}$"] for t, v in zip((100, 1000, 10000), vals)]
    T = table(["$x$", "$f(x)$"], rows)
    return P(f"$f$ рационал функцийн ойролцоо утгуудыг хүснэгтэд өгөв.{T}Цааш $x$ өсөхөд энэ зүй тогтол хадгалагдана. {q[0]}",
             f"The table gives approximate values of a rational function $f$.{T}The pattern goes on as $x$ grows. {q[1]}",
             n(ans), [w(v, "degree-race", a, b) for v, a, b in wr], why,
             ("$x$ нь $10$ дахин ихсэхэд $x^2$ хэд дахин, $x^3$ хэд дахин ихсэх вэ?", "How many times larger do $x^2$ and $x^3$ become when $x$ becomes $10$ times larger?"),
             [f"Eq({given} {'+ 1' if mode == 'top' else '- 2'}, {ans})", f"Eq(Rational('{vals[0]}')/Rational('{vals[1]}'), {dict(top='10', bottom='100', grow='Rational(1,100)')[mode]})"])


@B.kind("compare", 2, [(2, ("x^2 + 1", "x - 2", "x + 5", "x")), (-3, ("x^2 - 9", "x + 3", "x - 1", "x^2 + 2x")), (4, ("x^2 + 16", "x - 4", "(x - 4)^2", "x^2 - 16"))])
def _(p, ms):
    # multiplying top and bottom of 1/(x - p) by m makes a hole at every real zero of m other than p
    py = [m.replace("^", "**").replace("2x", "2*x") for m in ms]
    real = [set(sp.real_roots(sp.Poly(sp.sympify(m), X))) for m in py]
    k = sum(1 for z in real if z - {p})
    for m, z in zip(py, real):
        g = sp.sympify(m)
        whole, low = sp.Poly(sp.expand(g * (X - p)), X), sp.Poly(sp.expand(g), X)
        holes = [v for v in sp.real_roots(whole) if sp.limit(low.as_expr() / whole.as_expr(), X, v).is_finite]
        assert set(holes) == z - {p}
    never = sum(1 for z in real if not z)
    pole = sum(1 for z in real if z == {p})
    e0 = F(1, fc(p))
    T = table(["Дугаар", "Илэрхийлэл"], [[n(i + 1), f"${m}$"] for i, m in enumerate(ms)]), table(["Number", "Expression"], [[n(i + 1), f"${m}$"] for i, m in enumerate(ms)])
    at = (f"${fc(p)}$ илэрхийллээр үржүүлэхэд хуваарийн тэг $x = {p}$ хэвээр, хүртвэрийнхээс олон удаа орно. Тэнд цоорхой биш, асимптот байна.",
          f"Multiplying by ${fc(p)}$ keeps the zero $x = {p}$ in the denominator more times than in the numerator. There is an asymptote there, not a hole.")
    sq = (f"$x^2 + {p * p if p == 4 else 1}$ хэзээ ч тэг болохгүй тул цоорхой үүсгэхгүй. {at[0]}", f"$x^2 + {p * p if p == 4 else 1}$ is never zero, so it makes no hole. {at[1]}")
    wr = [w(k + pole, "asymptote-for-hole", *at)] + ([w(4, "every-factor", *sq)] if never else [])
    wr += [w(0, "domain-ignored", "Бутархайн утга өөрчлөгдөхгүй ч шинэ хуваарь тэг болох $x$ дээр шинэ функц утгагүй.", "The value of the fraction does not change, but the new function has no value where the new denominator is zero.")]
    wr += [w(2, "missed-one" if k > 2 else "asymptote-for-hole", "$x^2 - 9$ нь $x = 3$ үед ч тэг болно. Тэнд цоорхой үүснэ.", "$x^2 - 9$ is zero at $x = 3$ as well. That makes a hole.") if p == -3 else
           w(2, "asymptote-for-hole", "$x - 4$ ба $(x - 4)^2$ хоёулаа зөвхөн $x = 4$ үед тэг болно. Тэнд асимптот байна.", "Both $x - 4$ and $(x - 4)^2$ are zero only at $x = 4$. There is an asymptote there.")] if k != 2 else \
          [w(1, "missed-one", "$x$ илэрхийлэл ч $x = 0$ үед тэг болно. Тэнд цоорхой үүснэ.", "The expression $x$ is zero too, at $x = 0$. That makes a hole.")]
    lst = [(m, sorted(z - {p})) for m, z in zip(ms, real) if z - {p}]
    where = (", ".join(f"${m}$ нь " + " ба ".join(f"$x = {v}$" for v in z) + " үед" for m, z in lst), "; ".join(f"${m}$ is zero at " + " and ".join(f"$x = {v}$" for v in z) for m, z in lst))
    rest = (f"Үлдсэн илэрхийллүүд зөвхөн $x = {p}$ үед тэг болох эсвэл огт тэг болохгүй тул цоорхой үүсгэхгүй.", f"The other expressions are zero only at $x = {p}$ or are never zero, so they make no hole.") if never else \
           (f"${fc(p)}$ нь зөвхөн $x = {p}$ үед тэг болно, тэнд асимптот хэвээр.", f"${fc(p)}$ is zero only at $x = {p}$, where the asymptote stays.")
    first = [f"{sp.sympify(m).subs(X, z[0])}" for m, z in zip([q for q, z in zip(py, real) if z - {p}], [z for _, z in lst])]
    assert all(v == "0" for v in first)
    return P(f"Бат $f(x) = {e0}$ бутархайн хүртвэр, хуваарийг хүснэгтийн илэрхийлэл тус бүрээр үржүүлж, дөрвөн шинэ функц гаргав.{T[0]}Шинэ функцүүдийн хэдийнх нь график цоорхойтой вэ?",
             f"Bat multiplied the numerator and the denominator of $f(x) = {e0}$ by each expression in the table and got four new functions.{T[1]}How many of the new functions have a hole in their graph?",
             n(k), wr,
             (f"Үржүүлэгч нь $x = {p}$ биш тоон дээр тэг болбол тэр үржигдэхүүн хураагдаж, график цоорхойтой болно. Энд {where[0]} тэг болно. {rest[0]} Хариу: ${k}$.",
              f"If the multiplier is zero at a number other than $x = {p}$, that factor cancels and leaves a hole. Here {where[1]}. {rest[1]} The answer is ${k}$."),
             ("Илэрхийлэл бүр ямар $x$ дээр тэг болох вэ? Тэнд шинэ хуваарь ч тэг болно.", "Where is each expression zero? The new denominator is zero there too."),
             [f"Eq(({m.replace('x', f'({z[0]})')})*({z[0]} - ({p})), 0)" for m, z in zip([q for q, zz in zip(py, real) if zz - {p}], [z for _, z in lst])] + [f"Eq({len(lst)}, {k})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Рационал функцийн график", "Graphs of rational functions"),
         ("Босоо асимптотын хоёр талыг тусад нь судлаарай.", "Study the two sides of a vertical asymptote separately."),
         ("Графикаас функцийг сэргээх, график ямар утга авч чадахыг тайлбарлах.", "Recover a function from its graph and explain the values it can take."),
         ("Цоорхой, асимптот, тэнхлэгтэй огтлолцох цэг гурвыг эхэлж олно. Хол зайд график хэвтээ асимптот руу ойртоно.", "First find the holes, the asymptotes and the points on the axes. Far away the graph comes close to the horizontal asymptote."))


@C.kind("recall", 1, [((-2,), 1, (-2, 1, 4)), ((3,), 4, (3, 0)), ((5, -1), 2, (5, -1, 6))])
def _(top, s, bot):
    # a break at every real zero of the denominator; x^2 + s has none
    k = len(set(bot))
    num = "".join(f"({fc(r)})" for r in top) if len(top) > 1 else fc(top[0])
    order = sorted(bot, key=lambda r: r != 0)
    den = "".join(bf(r) for r in order) + f"(x^2 + {s})"
    surv = len([r for r in bot if r not in top])
    rs = ",\\ ".join(f"x = {r}" for r in sorted(bot))
    p = sp.Integer(1)
    for r in bot:
        p *= X - r
    assert len(sp.Poly(p * (X ** 2 + s), X).real_roots()) == k
    never = (f"$x^2 + {s}$ тэг болохгүй тул тасралт нэмэхгүй.", f"$x^2 + {s}$ is never zero, so it adds no breaks.")
    return P(f"$f(x) = {F(num, den)}$ функцийн график цоорхой ба босоо асимптот бүр дээр тасарна. График хэдэн тусдаа хэсгээс тогтох вэ?",
             f"The graph of $f(x) = {F(num, den)}$ breaks at every hole and every vertical asymptote. Of how many separate pieces does the graph consist?",
             n(k + 1), [w(surv + 1, "holes-ignored", "Цоорхойг тооцоогүй байна. Цоорхой ч графикийг тасална." if surv + 1 != k else f"Цоорхойг тооцоогүй, эсвэл хэсгийн оронд тасралтыг тоолжээ. ${k}$ тасралт графикийг ${k + 1}$ хэсэгт хуваана.",
                          "This leaves out the holes. A hole also breaks the graph." if surv + 1 != k else f"This leaves out the holes, or it counts the breaks and not the pieces. ${k}$ breaks cut the graph into ${k + 1}$ pieces."),
                        w(k, "breaks-for-pieces", "Энэ бол тасралтын тоо. Хэсгийн тоо түүнээс нэгээр их.", "This is the number of breaks. There is one more piece than breaks."),
                        w(k + 3, "square-never-zero", *never), w(k + 2, "square-never-zero", *never)],
             (f"Хуваарь ${rs}$ үед тэг болно, $x^2 + {s}$ хэзээ ч тэг болохгүй. Иймд ${k}$ тасралт байна. Тэдгээр нь графикийг ${k + 1}$ хэсэгт хуваана.",
              f"The denominator is zero at ${rs}$, and $x^2 + {s}$ is never zero. So there are ${k}$ breaks, and they cut the graph into ${k + 1}$ pieces."),
             ("Хуваарь хэдэн бодит $x$ дээр тэг болох вэ?", "For how many real $x$ is the denominator zero?"),
             [f"Eq({len(bot)} + 1, {k + 1})", f"0**2 + {s} > 0"])


@C.kind("figure", 2, [(2, 3, 6), (3, 2, 6), (1, 4, 5)])
def _(p, q, x0):
    b0 = Q(q * x0, x0 - p)
    top = max(6, int(b0) + 1)
    ans = F(f"{q}x", fc(p))
    return P(f"Зурагт $A{pt(p, q)}$ цэг, $x$ тэнхлэг дээр хөдөлдөг $P(x,\\ 0)$ цэгийг харуулав, $x > {p}$. $PA$ шулуун $y$ тэнхлэгийг $B(0,\\ b)$ цэгт огтолно. $b$-г $x$-ээр илэрхийлж, нэг бутархай болгон бичээрэй.",
             f"The figure shows the point $A{pt(p, q)}$ and a point $P(x,\\ 0)$ that moves along the $x$-axis, with $x > {p}$. The line $PA$ meets the $y$-axis at $B(0,\\ b)$. Write $b$ in terms of $x$ as one fraction.",
             f"$b = {ans}$",
             [w(f"$b = {F(q, fc(p))}$", "slope-for-height", "Энэ бол шулууны налалтын абсолют утга. Түүнийг $x$-ээр үржүүлж өндрийг олно.", "This is the absolute value of the slope of the line. Multiply it by $x$ to get the height."),
              w(f"$b = {F(f'{q}({fc(p)})', 'x')}$", "inverted-ratio", "Төстэй гурвалжны харьцааг урвуугаар нь бичжээ.", "The ratio of the similar triangles is upside down."),
              w(f"$b = {F(f'{q}x', f'x + {p}')}$", "sign-slip", f"$A$ цэгээс $x$ тэнхлэгт буулгасан перпендикулярын суурь $P$ цэгээс $x - {p}$ зайд байна.", f"The foot of the perpendicular from $A$ to the $x$-axis is $x - {p}$ away from $P$.")],
             (f"Төстэй тэгш өнцөгт гурвалжнуудаас ${F('b', 'x')} = {F(q, fc(p))}$. Иймд $b = {ans}$. $P$ цэг $x = {p}$ байрлал руу ойртоход $PA$ шулуун босоо шулуун руу ойртож, $B$ хязгааргүй дээшилнэ.",
              f"The similar right triangles give ${F('b', 'x')} = {F(q, fc(p))}$, so $b = {ans}$. As $P$ comes close to $x = {p}$ the line $PA$ comes close to a vertical line and $B$ rises without bound."),
             ("$P$ оройтой хоёр тэгш өнцөгт гурвалжныг харьцуулаарай.", "Compare the two right triangles with vertex $P$."),
             [f"Eq(Rational({q}*{x0}, {x0} - {p}), {S_(b0)})", f"Eq(simplify({q}/({p} - x)*(0 - x) - {q}*x/(x - {p})), 0)"],
             fig=plane(x=(-1, 8), y=(-1, top), lines=[(float(-b0 / x0), float(b0))], points=[(p, q, "A"), (x0, 0, "P"), (0, float(b0), "B")]))


@C.kind("figure", 2, [(1, -2, 1), (-1, 3, -1), (2, 0, 2)])
def _(a, z, p):
    # f = a(x - z)/(x - p); set c has z < p with the zero at the origin
    G = (-8, 8)
    f = lambda t: a * (t - z) / (t - p)
    if a > 0:
        assert z < p
        ans = (f"$x \\le {z}$ эсвэл $x > {p}$", f"$x \\le {z}$ or $x > {p}$")
        w1 = (f"$x \\le {z}$ эсвэл $x \\ge {p}$", f"$x \\le {z}$ or $x \\ge {p}$")
        w2 = f"${z} \\le x < {p}$"
        part = (f"$x \\le {z}$ ба $x > {p}$ үед", f"for $x \\le {z}$ and for $x > {p}$")
    else:
        assert p < z
        ans, w1, w2 = f"${p} < x \\le {z}$", f"${p} \\le x \\le {z}$", (f"$x < {p}$ эсвэл $x \\ge {z}$", f"$x < {p}$ or $x \\ge {z}$")
        part = (f"${p} < x \\le {z}$ үед", f"for ${p} < x \\le {z}$")
    for t in [Q(i, 4) for i in range(-60, 60)]:
        if t != p:
            assert (a * (t - z) / (t - p) >= 0) == ((t <= z or t > p) if a > 0 else (p < t <= z))
    chk = [f"{S_(a * (t - z) / (t - p))} {'>' if a * (t - z) / (t - p) > 0 else '<'} 0" for t in (Q(z + p, 2), Q(max(z, p) + 1), Q(min(z, p) - 1))]
    return P("Зурагт $f$ рационал функцийн график, түүний хоёр асимптотыг харуулав. $y = \\sqrt{f(x)}$ функцийн тодорхойлогдох мужийг тэнцэтгэл бишээр бичээрэй.",
             "The figure shows the graph of a rational function $f$ and its two asymptotes. Write the domain of $y = \\sqrt{f(x)}$ with inequalities.",
             ans, [w(w1, "asymptote-included", f"$x = {p}$ үед $f$ өөрөө тодорхойлогдоогүй.", f"$f$ itself is not defined at $x = {p}$."),
                   w(w2, "wrong-sign", "Энэ хэсэгт нэг цэгээс бусад үед $f(x)$ сөрөг. Язгуурын доорх илэрхийлэл сөрөг биш байх ёстой.", "Here $f(x)$ is negative except at one point. The expression under the root must not be negative."),
                   w(f"$x > {p}$", "one-branch", f"Зөвхөн $x = {p}$ босоо асимптотыг ашиглажээ. График $x$ тэнхлэгийг хаана огтлохыг ч харгалзана.", f"This uses only the vertical asymptote $x = {p}$. Where the graph crosses the $x$-axis matters too."),
                   w(f"$x \\ne {p}$", "root-ignored", "Энэ бол $f$ функцийн тодорхойлогдох муж. Язгуур нэмэлт нөхцөл шаардана.", "This is the domain of $f$. The root needs one more condition.")],
             (f"Язгуур $f(x) \\ge 0$ үед утгатай. График $x$ тэнхлэгийг $x = {z}$ дээр огтолж, $x = {p}$ дээр босоо асимптоттой. График $x$ тэнхлэг дээр эсвэл түүнээс дээш {part[0]} байна.",
              f"The root has a value when $f(x) \\ge 0$. The graph crosses the $x$-axis at $x = {z}$ and has the vertical asymptote $x = {p}$. It lies on or above the $x$-axis {part[1]}."),
             ("График $x$ тэнхлэгээс доош орсон хэсгийг хаяарай.", "Leave out the part where the graph is below the $x$-axis."),
             chk, fig=plane(x=G, y=G, paths=branches(f, [p], G, G), verticals=[dict(x=p, dashed=True)], lines=[(0, a, None, True)]))


@C.kind("figure", 2, [(1, -2, 4, 2, 34), (-1, 1, 1, 5, 65), (2, 3, 4, 0, -9)])
def _(h, k, px, py, T):
    a = (py - k) * (px - h) ** 2
    r2 = Q(a, T - k)
    r = sp.sqrt(r2)
    assert r.is_Rational and abs(T) > 8
    x1, x2 = h - r, h + r
    G = (-8, 8)
    f = lambda t: a / (t - h) ** 2 + k
    ks = f" {'-' if k < 0 else '+'} {abs(k)}"
    full = ("-" if a < 0 else "") + F(abs(a), f"({fc(h)})^2") + ks
    return P(f"Зурагт $f(x) = {F('a', '(x - h)^2')} + c$ функцийн график, түүний асимптотууд, график дээрх нэг цэгийг харуулав. $f(x) = {T}$ тэгшитгэлийн бүх шийдийг олоорой.",
             f"The figure shows the graph of $f(x) = {F('a', '(x - h)^2')} + c$, its asymptotes and one point of the graph. Find all solutions of the equation $f(x) = {T}$.",
             f"$x = {rat(x1)},\\ x = {rat(x2)}$",
             [w(f"$x = {rat(x2)}$", "lost-root", "Квадрат язгуур гаргахад хоёр утга гарна. График босоо асимптотоороо тэгш хэмтэй.", "Taking the square root gives two values. The graph is symmetric about its vertical asymptote."),
              w(f"$x = {rat(-r)},\\ x = {rat(r)}$", "shift-forgotten", f"Босоо асимптот $x = {h}$ гэдгийг тооцоогүй байна.", f"This forgets that the vertical asymptote is $x = {h}$."),
              w(f"$x = {rat(-x2)},\\ x = {rat(-x1)}$", "sign-slip", f"$({fc(h)})^2$ доторх тэмдгийг шалгаарай. Асимптот нь $x = {h}$.", f"Check the sign inside $({fc(h)})^2$. The asymptote is $x = {h}$.")],
             (f"Асимптотууд нь $x = {h}$ ба $y = {k}$ тул $h = {h}$, $c = {k}$. ${pt(px, py)}$ цэгийг орлуулбал ${F('a', (px - h) ** 2)}{ks} = {py}$, $a = {a}$. ${full} = {T}$ гэдгээс $({fc(h)})^2 = {rat(r2)}$ тул $x = {rat(x1)}$ эсвэл $x = {rat(x2)}$.",
              f"The asymptotes are $x = {h}$ and $y = {k}$, so $h = {h}$ and $c = {k}$. The point ${pt(px, py)}$ gives ${F('a', (px - h) ** 2)}{ks} = {py}$, so $a = {a}$. From ${full} = {T}$ we get $({fc(h)})^2 = {rat(r2)}$, so $x = {rat(x1)}$ or $x = {rat(x2)}$."),
             ("Эхлээд $h$, $c$ тоог асимптотоос, дараа нь $a$ тоог цэгээс олоорой.", "First find $h$ and $c$ from the asymptotes, then $a$ from the point."),
             [f"Eq({a}/({S_(x1)} - ({h}))**2 + ({k}), {T})", f"Eq({a}/({S_(x2)} - ({h}))**2 + ({k}), {T})", f"Eq(Rational({a}, {(px - h) ** 2}) + ({k}), {py})"],
             fig=plane(x=G, y=G, paths=branches(f, [h], G, G), verticals=[dict(x=h, dashed=True)], lines=[(0, k, None, True)], points=[(px, py)]))


@C.kind("compare", 3, [(2, 3, 2, -9), (3, 1, 2, -7), (1, 0, 3, -10)])
def _(a, b, c, d):
    seq = {i: Q(a * i + b, c * i + d) for i in range(1, 400)}
    lo, hi = min(seq.values()), max(seq.values())
    m = next(i for i in seq if c * i + d > 0)
    assert seq[m - 1] == lo and seq[m] == hi and a * d - b * c < 0
    pole, lead = Q(-d, c), Q(a, c)
    f, g = F(pz(a, b, v="n"), pz(c, d, v="n")), F(pz(a, b), pz(c, d))
    return P(f"$n$ натурал тоо, $a_n = {f}$ байг. Энэ дарааллын хамгийн бага ба хамгийн их гишүүний утгыг олж, хамгийн багыг нь эхэнд тавьсан хос болгон бичээрэй.",
             f"Let $a_n = {f}$ for the natural numbers $n$. Find the values of the least and the greatest term of this sequence and write them as a pair with the least one first.",
             f"${pt(lo, hi)}$",
             [w(f"${pt(lead, hi)}$", "asymptote-as-least", f"${rat(lead)}$ нь хэвтээ асимптотын өндөр. Босоо асимптотын зүүн талд үүнээс бага гишүүд бий.", f"${rat(lead)}$ is the height of the horizontal asymptote. To the left of the vertical asymptote there are smaller terms."),
              w(f"${pt(lo, seq[1])}$", "first-term", "$a_1$ хамгийн их биш. Хуваарь эерэг болох эхний гишүүнийг шалгаарай.", "$a_1$ is not the greatest. Check the first term with a positive denominator."),
              w(f"${pt(seq[1], hi)}$", "first-term", "$a_1$ хамгийн бага биш. Хуваарь сөрөг байх сүүлчийн гишүүнийг шалгаарай.", "$a_1$ is not the least. Check the last term with a negative denominator."),
              w(f"${pt(m - 1, m)}$", "index-for-term", "Энэ хоёр нь гишүүдийн дугаар, утга биш.", "These are the numbers of the terms, not their values.")],
             (f"$f(x) = {g}$ функцийн босоо асимптот $x = {rat(pole)}$, хэвтээ асимптот $y = {rat(lead)}$. Асимптотын хоёр тал дахь хэсэг бүрт функц буурна. Тиймээс хамгийн бага гишүүн асимптотын яг зүүн талд, $a_{m - 1} = {rat(lo)}$. Хамгийн их нь яг баруун талд, $a_{m} = {rat(hi)}$.",
              f"The function $f(x) = {g}$ has the vertical asymptote $x = {rat(pole)}$ and the horizontal asymptote $y = {rat(lead)}$. It falls on each side of the vertical asymptote. So the least term is just to the left of it, $a_{m - 1} = {rat(lo)}$. The greatest is just to the right, $a_{m} = {rat(hi)}$."),
             ("Босоо асимптот ямар хоёр натурал тооны хооронд байна вэ?", "Between which two natural numbers is the vertical asymptote?"),
             [f"Eq(Rational({a * (m - 1) + b}, {c * (m - 1) + d}), {S_(lo)})", f"Eq(Rational({a * m + b}, {c * m + d}), {S_(hi)})", f"{a}*({d}) - {b}*{c} < 0"])


@C.kind("multi-step", 3, [(6, 13), (8, 16), (4, 7)])
def _(k, r2):
    d = r2 - 2 * k
    ans = 4 if d > 0 else 2 if d == 0 else 0
    t = sp.Symbol("t")  # second way: t = x^2 solves t^2 - r2 t + k^2 = 0
    assert sum(2 for r in set(sp.roots(t ** 2 - r2 * t + k * k, t)) if r.is_real and r > 0) == ans
    G = (-8, 8)
    f_ = lambda v: k / v if abs(v) > 1e-9 else None
    if d > 0:
        case = (f"Мөн $(x + y)^2 = {r2 + 2 * k}$. $x - y$ хоёр утга, $x + y$ хоёр утга авах тул $4$ цэг гарна.", f"Also $(x + y)^2 = {r2 + 2 * k}$. Both $x - y$ and $x + y$ have two values, which gives $4$ points.")
    elif d == 0:
        case = (f"Эндээс $x = y$, $x^2 = {k}$ болж, $2$ цэг гарна.", f"So $x = y$ and $x^2 = {k}$, which gives $2$ points.")
    else:
        case = ("Квадрат сөрөг байж чадахгүй тул ерөнхий цэг байхгүй.", "A square cannot be negative, so there are no common points.")
    odd = ("Хоёр муруй эхийн цэгийн хувьд тэгш хэмтэй тул ерөнхий цэгийн тоо тэгш байна.", "Both curves are symmetric about the origin, so the number of common points is even.")
    wr = {4: ("Тойрог салаа бүрийг хоёр цэгт огтлох уу? $(x - y)^2$-ийг тооцоолж шалгаарай.", "Does the circle cut each branch in two points? Test it by working out $(x - y)^2$."),
          2: ("Тойрог салаа бүрийг нэг цэгт шүргэх үү? $(x - y)^2$-ийг тооцоолж шалгаарай.", "Does the circle touch each branch at one point? Test it by working out $(x - y)^2$."),
          0: ("Тойрог графикт хүрэх үү? $(x - y)^2$-ийг тооцоолж шалгаарай.", "Does the circle reach the graph? Test it by working out $(x - y)^2$."), 1: odd, 3: odd}
    return P(f"Зурагт $y = {F(k, 'x')}$ функцийн графикийг харуулав. Энэ график $x^2 + y^2 = {r2}$ тойрогтой хэдэн ерөнхий цэгтэй вэ?",
             f"The figure shows the graph of $y = {F(k, 'x')}$. How many points does it have in common with the circle $x^2 + y^2 = {r2}$?",
             n(ans), [(n(v), "picture-only", wr[v]) for v in (4, 2, 0, 1, 3) if v != ans],
             (f"График дээр $xy = {k}$. Иймд ерөнхий цэгт $(x - y)^2 = x^2 + y^2 - 2xy = {r2} - {2 * k} = {d}$. " + case[0],
              f"On the graph $xy = {k}$. So at a common point $(x - y)^2 = x^2 + y^2 - 2xy = {r2} - {2 * k} = {d}$. " + case[1]),
             ("Ерөнхий цэгт $xy$ хэд вэ? $(x - y)^2$ илэрхийллийн хаалтыг нээж бичээрэй.", "What is $xy$ at a common point? Expand $(x - y)^2$."),
             [f"Eq({r2} - 2*{k}, {d})", f"{r2 * r2 - 4 * k * k} {'> 0' if d > 0 else '>= 0' if d == 0 else '< 0'}"],
             fig=plane(x=G, y=G, paths=branches(f_, [0], G, G)))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Рационал илэрхийллийн үйлдэл", "Operations on rational expressions"),
         ("Эхлээд үржигдэхүүнд задалж, дараа нь хураана.", "Factor first, then cancel."),
         ("Рационал илэрхийллийг нэмэх, хасах, үржүүлэх, хуваах, хялбарчлах, буцааж сэргээх.", "Add, subtract, multiply, divide and simplify rational expressions, and work back from a result."),
         ("Зөвхөн нийтлэг үржигдэхүүнийг хураана, гишүүнийг хураахгүй. Хуваахдаа урвуу бутархайгаар үржүүлнэ.", "Cancel common factors only, never terms. To divide, multiply by the reciprocal."))


@D.kind("compare", 1, [(0,), (1,), (2,)])
def _(i):
    a, b, c, d, py, val = [("x + 5", "x + 2", "3", "x + 2", "-", 1), ("2x + 6", "x - 1", "x + 3", "3x - 3", "/", 6), ("x + 4", "x - 1", "5x - 5", "x + 4", "*", 5)][i]
    e = lambda s: s.replace("2x", "2*x").replace("3x", "3*x").replace("5x", "5*x")
    f, g = (sp.sympify(f"({e(p)})/({e(q)})") for p, q in ((a, b), (c, d)))
    res = {"+": f + g, "-": f - g, "*": f * g, "/": f / g}
    assert {k: sp.simplify(v) for k, v in res.items() if sp.simplify(v).is_number} == {py: val}
    line = [f"A - B = {F('x + 5 - 3', 'x + 2')} = 1", f"A \\div B = {F('2(x + 3)', 'x - 1')} \\cdot {F('3(x - 1)', 'x + 3')} = 6", f"A \\cdot B = {F('x + 4', 'x - 1')} \\cdot {F('5(x - 1)', 'x + 4')} = 5"][i]
    wr = [[(4, f"$A + B = {F('x + 8', 'x + 2')}$ бутархайд $x$ гишүүнийг хураажээ. Зөвхөн үржигдэхүүнийг хураана.", f"The term $x$ was cancelled in $A + B = {F('x + 8', 'x + 2')}$. Only factors cancel."),
           (0, "Ялгавар тэг биш, $A$ ба $B$ тэнцүү биш.", "The difference is not zero, since $A$ and $B$ are not equal."), (3, "Энэ бол $B$ бутархайн хүртвэр.", "This is the numerator of $B$.")],
          [(Q(1, 6), "$B \\div A$ ногдворыг олжээ.", "This is the quotient $B \\div A$."), (Q(2, 3), "$B$ бутархайн хуваарийн $3$ үржигдэхүүн эргүүлсний дараа хүртвэрт очно.", "The factor $3$ from the denominator of $B$ goes to the top when $B$ is turned upside down."),
           (2, "$3x - 3 = 3(x - 1)$ доторх $3$ үржигдэхүүн үлдэнэ.", "The factor $3$ in $3x - 3 = 3(x - 1)$ stays.")],
          [(1, "$5x - 5 = 5(x - 1)$ доторх $5$ үржигдэхүүн үлдэнэ.", "The factor $5$ in $5x - 5 = 5(x - 1)$ stays."), (Q(1, 5), "Үржвэрийг урвуугаар нь бичжээ.", "This is the reciprocal of the product."),
           (-4, "$A$ бутархайд $x$ гишүүнийг хураажээ. Зөвхөн үржигдэхүүнийг хураана.", "The term $x$ was cancelled in $A$. Only factors cancel.")]][i]
    return P(f"$A = {F(a, b)}$, $B = {F(c, d)}$ байг. $A + B$, $A - B$, $A \\cdot B$, $A \\div B$ дөрвийн нэг нь зөвшөөрөгдөх бүх $x$-ийн хувьд ижил утгатай. Тэр утгыг олоорой.",
             f"Let $A = {F(a, b)}$ and $B = {F(c, d)}$. One of $A + B$, $A - B$, $A \\cdot B$, $A \\div B$ has the same value for every allowed $x$. Find that value.",
             n(val), [w(v, "wrong-operation", m, en) for v, m, en in wr],
             (f"${line}$. Бусад гурван үйлдлийн үр дүн $x$-ээс хамаарна.", f"${line}$. The results of the other three operations depend on $x$."),
             ("Үр дүнд нь $x$ огт үлдэхгүй үйлдлийг хайгаарай.", "Look for the operation that leaves no $x$ in the result."),
             [f"Eq(simplify((({e(a)})/({e(b)})) {py} (({e(c)})/({e(d)}))), {val})"])


@D.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    terms = ("terms-cancelled", "$x$-ийг хураажээ. $x$ нь хүртвэрийн бүх гишүүний үржигдэхүүн биш.", "$x$ was cancelled, but it is not a factor of every term of the numerator.")
    if i == 0:
        top, bot = "2x + 20", "5x"
        wr = [("\\frac{x + 20}{5x}", "one-base", "Хайрцаг хоёр суурьтай.", "The box has two bases."), ("\\frac{2x + 5}{5x}", "one-face", "Дөрвөн хажуу талын нэгийг нь л тооцжээ.", "This counts only one of the four side faces."), ("\\frac{22}{5}", *terms), ("\\frac{5x}{2x + 20}", "inverted-ratio", "Харьцааг урвуугаар нь бичжээ.", "The ratio is upside down.")]
        fig = box_fig(3, 3, 5, ("x", "x", "5"))
        what = ("$5$ см өндөр, квадрат суурьтай хайрцгийг", "a box $5$ cm high with a square base")
        dim, line = ("суурийн тал $x$ см", "the side of the base is $x$ cm"), ("S = 2x^2 + 4 \\cdot 5x", "V = 5x^2")
        S, V = 2 * X ** 2 + 4 * 5 * X, 5 * X ** 2
    elif i == 1:
        top, bot = "x + 4", "2x"
        wr = [("\\frac{x + 8}{4x}", "one-base", "Цилиндр хоёр суурьтай.", "The cylinder has two bases."), ("\\frac{1}{2}", "side-forgotten", "Хажуу гадаргуугийн $2\\pi x \\cdot 4$ хэсгийг нэмээгүй байна.", "The side surface $2\\pi x \\cdot 4$ was left out."), ("\\frac{5}{2}", *terms), ("\\frac{2x}{x + 4}", "inverted-ratio", "Харьцааг урвуугаар нь бичжээ.", "The ratio is upside down.")]
        fig = cylinder_fig(2.4, 4, ("x", "4"))
        for p_ in fig["geo"]["points"]:
            if p_["id"] == "T":
                p_["label"] = " "  # the centre is not named in the statement
        what = ("$4$ см өндөр цилиндрийг", "a cylinder $4$ cm high")
        dim, line = ("суурийн радиус $x$ см", "the radius of the base is $x$ cm"), ("S = 2\\pi x^2 + 2\\pi x \\cdot 4", "V = 4\\pi x^2")
        S, V = 2 * sp.pi * X ** 2 + 8 * sp.pi * X, 4 * sp.pi * X ** 2
    else:
        top, bot = "2x + 9", "3x"
        wr = [("\\frac{2x + 9}{6x}", "one-of-each-face", "Тал бүр хоёр байдаг. Гурван талын талбайг л нэмжээ.", "Every face comes twice. This adds only three faces."), ("\\frac{x + 9}{3x}", "one-base", "Хайрцаг $x$ ба $2x$ талтай хоёр суурьтай.", "The box has two bases with sides $x$ and $2x$."), ("\\frac{11}{3}", *terms), ("\\frac{3x}{2x + 9}", "inverted-ratio", "Харьцааг урвуугаар нь бичжээ.", "The ratio is upside down.")]
        fig = box_fig(4, 2, 3, ("2x", "x", "3"))
        what = ("$3$ см өндөр хайрцгийг", "a box $3$ cm high")
        dim, line = ("суурийн талууд $x$ см ба $2x$ см", "the sides of the base are $x$ cm and $2x$ cm"), ("S = 4x^2 + 2 \\cdot 3x + 2 \\cdot 6x", "V = 6x^2")
        S, V = 2 * (2 * X * X + 3 * X + 6 * X), 6 * X ** 2
    a_ = [(2 * X + 20) / (5 * X), (X + 4) / (2 * X), (2 * X + 9) / (3 * X)][i]
    r = F("S", "V")
    return P(f"Зурагт {what[0]} харуулав, {dim[0]}. $S$ нь бүтэн гадаргуугийн талбай, $V$ нь эзлэхүүн. ${r}$ харьцаа их байх тусам бие хурдан хөрнө. Энэ харьцааг $x$-ээр илэрхийлж хялбарчлаарай.",
             f"The figure shows {what[1]}, where {dim[1]}. $S$ is the total surface area and $V$ is the volume. The greater the ratio ${r}$ is, the faster the solid cools. Write this ratio in terms of $x$ and simplify it.",
             f"${F(top, bot)}$", [w(f"${v}$", t, m, en) for v, t, m, en in wr],
             (f"${line[0]}$, ${line[1]}$. Хүртвэр, хуваарийг нийтлэг үржигдэхүүнд нь хураавал ${r} = {F(top, bot)}$.",
              f"${line[0]}$ and ${line[1]}$. Cancelling the common factors gives ${r} = {F(top, bot)}$."),
             ("Гадаргуугийн бүх хэсгийг жагсааж нэмээрэй.", "List all the parts of the surface and add them."),
             [f"Eq(simplify(({S})/({V}) - ({a_})), 0)"], fig=fig)


@D.kind("stripped-drill", 1, [(1, (2, -2), 1, (0, -2), -2), (2, (3, -3), 1, (2, 3), 3), (3, (1, -1), 1, (-1, -3), -1)])
def _(a, r, b, s, c):
    q = lambda t: pz(1, -(t[0] + t[1]), t[0] * t[1])
    f = lambda t: bf(t[0]) + bf(t[1])
    o1, o2 = [v for v in r if v != c][0], [v for v in s if v != c][0]
    num = sp.expand(a * (X - o2) + b * (X - o1))
    assert all(num.subs(X, v) != 0 for v in set(r) | set(s))  # nothing else cancels
    ns = pz(num.coeff(X, 1), num.coeff(X, 0))
    sm = f"{F(a, q(r))} + {F(b, q(s))}"
    only = lambda v: (f"${fc(v)}$ зөвхөн нэг хуваарьт байна.", f"${fc(v)}$ is in only one of the denominators.")
    return P(f"Туяа ${sm}$ нийлбэрийг олохдоо хамгийн бага ерөнхий хуваарийн оронд хоёр хуваарийн үржвэрийг авчээ. Гарсан бутархай цаашид хураагдана. Түүний хүртвэр, хуваарийн нийтлэг үржигдэхүүнийг бичээрэй.",
             f"To add ${sm}$ Tuya used the product of the two denominators instead of the least common denominator. The fraction she got can still be reduced. Write the common factor of its numerator and denominator.",
             f"${fc(c)}$",
             [w(f"${fc(o1)}$", "not-common", *only(o1)), w(f"${fc(o2)}$", "not-common", *only(o2)),
              w(f"${fc(-c)}$" if -c not in (o1, o2) else "$x^2$", "sign-slip" if -c not in (o1, o2) else "not-common",
                "Үржигдэхүүнд задалсан тэмдгээ шалгаарай." if -c not in (o1, o2) else "$x^2$ бол хуваарийн гишүүн, үржигдэхүүн биш.", "Check the signs in your factoring." if -c not in (o1, o2) else "$x^2$ is a term of the denominators, not a factor."),
              w("$x^2$", "not-common", "$x^2$ бол хуваарийн гишүүн, үржигдэхүүн биш.", "$x^2$ is a term of the denominators, not a factor."), w(f"${fc(10)}$", "guess", "Хоёр хуваарийг үржигдэхүүнд задлаарай.", "Factor both denominators.")],
             (f"${q(r)} = {f(r)}$, ${q(s)} = {f(s)}$. Үржвэрт ${bf(c)}$ хоёр удаа орсон, хангалттай нь нэг удаа. Илүү ${bf(c)}$ хүртвэрт ч байгаа тул хураагдана: хүртвэр нь ${bf(c)}({ns})$.",
              f"${q(r)} = {f(r)}$ and ${q(s)} = {f(s)}$. The product contains ${bf(c)}$ twice, but once is enough. The extra ${bf(c)}$ is also in the numerator, which is ${bf(c)}({ns})$, so it cancels."),
             ("Хоёр хуваарийг үржигдэхүүнд задалж, ижил үржигдэхүүнийг хайгаарай.", "Factor both denominators and look for the factor they share."),
             [f"Eq(rem({a}*({sp.expand((X - s[0]) * (X - s[1]))}) + {b}*({sp.expand((X - r[0]) * (X - r[1]))}), x - ({c}), x), 0)"])


@D.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    B_, W_, A_, ans, wr = [
        (F("x + 1", "x"), F("x + 1", "x - 2"), F("x", "x - 2"), F("x^2", "(x + 1)(x - 2)"), [F("x", "x - 2"), F("x", "x - 2") + " \\cdot x", F("(x + 1)^2", "x(x - 2)")]),
        (F("x - 3", "x + 2"), F("(x - 3)^2", "x + 2"), "x - 3", "x + 2", ["x - 3", F("1", "x + 2"), F("(x - 3)^3", "(x + 2)^2")]),
        (F("x", "x - 4"), F("x(x + 1)", "(x - 4)^2"), F("x + 1", "x - 4"), F("x + 1", "x"), [F("x + 1", "x - 4"), F("x", "x + 1"), F("x^2(x + 1)", "(x - 4)^3")])][i]
    if i == 0:
        wr[1] = F("(x + 1)(x - 2)", "x^2")
    e = [("(x + 1)/x", "(x + 1)/(x - 2)", "x**2/((x + 1)*(x - 2))"), ("(x - 3)/(x + 2)", "(x - 3)**2/(x + 2)", "x + 2"), ("x/(x - 4)", "x*(x + 1)/(x - 4)**2", "(x + 1)/x")][i]
    same(f"({e[1]})/({e[0]})**2", e[2])
    form = (" Хариуг хялбарчилж, хуваарийг үржигдэхүүн хэлбэрээр үлдээгээрэй.", " Simplify the answer and leave the denominator factored.") if i == 0 else (" Хариуг хялбарчлаарай.", " Simplify the answer.")
    return P(f"Бат нэг илэрхийллийг ${B_}$ бутархайд хуваах ёстой байтал үржүүлчихээд ${W_}$ гэсэн хариу гаргажээ. Зөв хариуг олоорой.{form[0]}",
             f"Bat had to divide an expression by ${B_}$, but he multiplied by it and got ${W_}$. Find the correct answer.{form[1]}",
             f"${ans}$",
             [w(f"${wr[0]}$", "one-step-short", "Энэ бол анхны илэрхийлэл. Түүнийг одоо хуваах үлдсэн.", "This is the original expression. It still has to be divided."),
              w(f"${wr[1]}$", "inverted-ratio", "Энэ бол зөв хариуны урвуу бутархай.", "This is the reciprocal of the correct answer."),
              w(f"${wr[2]}$", "multiplied-again", "Дахин үржүүлжээ. Батын үйлдлийг буцаахын тулд хуваана.", "This multiplies once more. To undo Bat's step, divide.")],
             (f"Анхны илэрхийлэл: ${W_} \\div {B_} = {A_}$. Зөв хариу: ${A_} \\div {B_} = {ans}$.".replace("$x - 3 \\div", "$(x - 3) \\div"), f"The original expression: ${W_} \\div {B_} = {A_}$. The correct answer: ${A_} \\div {B_} = {ans}$.".replace("$x - 3 \\div", "$(x - 3) \\div")),
             ("Эхлээд анхны илэрхийллийг сэргээгээрэй.", "First recover the original expression."),
             [f"Eq(simplify(({e[1]})/({e[0]})/({e[0]}) - ({e[2]})), 0)"])


@D.kind("multi-step", 2, [(0,), (1,), (2,)])
def _(i):
    # A and the midpoint M are known; B = 2M - A
    A_, M_, B_, sub, wr, py = [
        (F(1, "x - 1"), F("x", "x^2 - 1"), F(1, "x + 1"), (F("2x", "x^2 - 1"), F("x + 1", "x^2 - 1"), F("x - 1", "x^2 - 1")),
         [F(-1, "x^2 - 1"), F("3x + 1", "x^2 - 1"), F("2x + 1", "2(x^2 - 1)"), F(1, "x - 1")],
         ("1/(x - 1)", "x/(x**2 - 1)", "1/(x + 1)", ["-1/(x**2 - 1)", "(3*x + 1)/(x**2 - 1)", "(2*x + 1)/(2*(x**2 - 1))", "1/(x - 1)"])),
        (F(3, "x"), F("2x + 3", "x^2 + 2x"), F(1, "x + 2"), (F("4x + 6", "x^2 + 2x"), F("3(x + 2)", "x^2 + 2x"), F("x", "x^2 + 2x")),
         [F("-x - 3", "x^2 + 2x"), F("7x + 12", "x^2 + 2x"), F("5x + 9", "2(x^2 + 2x)"), F("x + 12", "x^2 + 2x")],
         ("3/x", "(2*x + 3)/(x**2 + 2*x)", "1/(x + 2)", ["(-x - 3)/(x**2 + 2*x)", "(7*x + 12)/(x**2 + 2*x)", "(5*x + 9)/(2*(x**2 + 2*x))", "(x + 12)/(x**2 + 2*x)"])),
        (F(1, "x - 4"), F("2x - 4", "x^2 - 16"), F(3, "x + 4"), (F("4x - 8", "x^2 - 16"), F("x + 4", "x^2 - 16"), F("3x - 12", "x^2 - 16")),
         [F("x - 8", "x^2 - 16"), F("5x - 4", "x^2 - 16"), F("3x", "2(x^2 - 16)"), F("3x - 4", "x^2 - 16")],
         ("1/(x - 4)", "(2*x - 4)/(x**2 - 16)", "3/(x + 4)", ["(x - 8)/(x**2 - 16)", "(5*x - 4)/(x**2 - 16)", "3*x/(2*(x**2 - 16))", "(3*x - 4)/(x**2 - 16)"]))][i]
    a, m, b = (sp.sympify(v) for v in py[:3])
    den = sp.fraction(sp.together(m))[1]
    lost = 2 * m - (sp.cancel(a * den) - 2 * sp.cancel(a * den).subs(X, 0)) / den  # the minus sign reaches the first term only
    same(a + b, 2 * m)
    for u, v in zip(py[3], (m - a, 2 * m + a, (a + m) / 2, lost)):
        same(u, v)
        assert sp.simplify(sp.sympify(u) - b) != 0
    return P(f"Тоон шулуун дээрх $AB$ хэрчмийн дундаж цэг нь $M$. $A$ цэгийн координат ${A_}$, $M$ цэгийн координат ${M_}$. $B$ цэгийн координатыг олж хялбарчлаарай.",
             f"$M$ is the midpoint of the segment $AB$ on the number line. The coordinate of $A$ is ${A_}$ and the coordinate of $M$ is ${M_}$. Find the coordinate of $B$ and simplify it.",
             f"${B_}$",
             [w(f"${wr[0]}$", "one-step-short", "Энэ бол $M$ ба $A$ цэгийн координатын ялгавар. Түүнийг $M$ цэгийн координат дээр нэмнэ.", "This is the coordinate of $M$ minus the coordinate of $A$. It still has to be added to the coordinate of $M$."),
              w(f"${wr[1]}$", "sign-slip", "$A$ цэгийн координатыг хасахын оронд нэмжээ.", "The coordinate of $A$ was added instead of subtracted."),
              w(f"${wr[2]}$", "midpoint-of-am", "Энэ бол $AM$ хэрчмийн дундаж цэгийн координат. $M$ нь $AB$ хэрчмийн дундаж цэг.", "This is the coordinate of the midpoint of $AM$. $M$ is the midpoint of $AB$."),
              w(f"${wr[3]}$", "minus-lost", "Хасах тэмдэг хасагдах бутархайн хүртвэрийн бүх гишүүнд хамаарна.", "The minus sign applies to every term of the numerator that is subtracted.")],
             (f"$M$ нь дундаж цэг тул $A$, $B$ цэгийн координатын нийлбэр $M$ цэгийн координатыг хоёр дахин авсантай тэнцүү. Иймд $B$ цэгийн координат $2 \\cdot {M_} - {A_} = {sub[0]} - {sub[1]} = {sub[2]} = {B_}$.",
              f"$M$ is the midpoint, so the coordinates of $A$ and $B$ add up to twice the coordinate of $M$. The coordinate of $B$ is $2 \\cdot {M_} - {A_} = {sub[0]} - {sub[1]} = {sub[2]} = {B_}$."),
             ("Дундаж цэгийн координат нь хоёр төгсгөлийн цэгийн координатын дундаж.", "The coordinate of the midpoint is the mean of the coordinates of the two ends."),
             [f"Eq(simplify(({py[0]} + {py[2]})/2 - {py[1]}), 0)"])


@D.kind("multi-step", 3, [(1, 9, 2, 60), (1, 15, 4, 60), (2, 9, 2, 50)])
def _(a, b, c, M):
    d = b - a * c
    good = [i for i in range(1, M + 1) if gcd(a * i + b, i + c) > 1]
    assert sp.isprime(d) and good == [i for i in range(1, M + 1) if (i + c) % d == 0]
    k = len(good)
    fr = F(pz(a, b, v="n"), pz(1, c, v="n"))
    lst = ",\\ ".join(map(str, good[:3])) + ",\\ \\ldots,\\ " + str(good[-1])
    cnt = (f"$n + {c}$ илэрхийлэл {W(d, 'dat')} хуваагдах $n$ тоонуудыг жагсааж дахин тоолоорой.", f"List the $n$ for which $n + {c}$ is divisible by ${d}$ and count again.")
    return P(f"$1$-ээс ${M}$ хүртэлх натурал $n$ тоонуудын хэдийнх нь хувьд ${fr}$ бутархай хураагдах вэ?",
             f"For how many natural numbers $n$ from $1$ to ${M}$ can the fraction ${fr}$ be reduced?",
             n(k), [w(0, "algebra-only", "Илэрхийлэл өөрөө хураагдахгүй ч зарим $n$-ийн хувьд хүртвэр, хуваарь нь ерөнхий хуваагчтай тоо болно.", "The expression itself does not cancel, but for some $n$ the top and the bottom are numbers with a common divisor."),
                    w(k + 1, "miscounted", *cnt), w(k - 1, "miscounted", *cnt),
                    w(M // 2, "every-second", f"Хоёр тоо тутмын нэгийг тоолжээ. Ерөнхий хуваагч $2$ биш, {W(d, 'gen')} хуваагч байх ёстой.", f"This counts every second number. The common divisor must divide ${d}$, so it is not $2$.")],
             (f"${fr} = {a} + {F(d, pz(1, c, v='n'))}$. Хүртвэр, хуваарийн ерөнхий хуваагч ${d}$ тоог хуваана, ${d}$ нь анхны тоо. Иймд $n + {c}$ илэрхийлэл {W(d, 'dat')} хуваагдах үед л бутархай хураагдана: $n = {lst}$. Нийт ${k}$ тоо.",
              f"${fr} = {a} + {F(d, pz(1, c, v='n'))}$. A common divisor of the top and the bottom also divides ${d}$, which is prime. So the fraction can be reduced exactly when $n + {c}$ is divisible by ${d}$: $n = {lst}$. That is ${k}$ numbers."),
             ("Бутархайн бүхэл хэсгийг ялгаад, үлдсэн бутархайг ажиглаарай.", "Split off the whole part and look at the fraction that is left."),
             [f"Eq({good[0]} + {d}*({k} - 1), {good[-1]})", f"{good[-1]} + {d} > {M}", f"Eq(gcd({a * good[0] + b}, {good[0] + c}), {d})"])


# ---------------------------------------------------------------- E
Ep = Part("E", 2, ("Рационал тэгшитгэл", "Rational equations"),
          ("Хориотой утгыг эхэлж бичээд, гарсан нэр дэвшигч бүрийг анхны тэгшитгэлд шалгаарай.", "Write the excluded values first and check every candidate in the original equation."),
          ("Рационал тэгшитгэл зохиож бодох, хориотой утгатай давхцсан шийдийг хасах.", "Set up and solve rational equations and reject candidates that are excluded values."),
          ("Хоёр талыг хамгийн бага ерөнхий хуваариар үржүүлнэ. Хуваарийг тэг болгосон нэр дэвшигч нь тодорхойлогдох мужаас гадуурх шийд.", "Multiply both sides by the least common denominator. A candidate that makes a denominator zero is an extraneous solution."))


@Ep.kind("recall", 1, [((2, 5), [((2,), (0,)), ((2, -2), (5,)), ((-5,), (1,)), ((5, -5), (-2,))], 2),
                       ((-1, 4), [((1,), (4,)), ((-4,), (0,)), ((1, -1), (3,)), ((4,), (1, -1))], 4),
                       ((-3, 0), [((0, 3), (-3,)), ((3,), (0,)), ((-3,), (1, -1)), ((2, -2), (3,))], 1)])
def _(rt, rows, good):
    r, s = rt
    quad = pz(1, -(r + s), r * s)
    den = lambda t: fc(t[0]) if len(t) == 1 else pz(1, -(t[0] + t[1]), t[0] * t[1])
    left = [len([v for v in rt if v not in a and v not in b]) for a, b in rows]
    assert [i + 1 for i, v in enumerate(left) if v == 0] == [good], left
    T = [[n(i + 1), f"${den(a)}$", f"${den(b)}$"] for i, (a, b) in enumerate(rows)]
    fb = (f"Энэ мөрөнд хуваарийг тэг болгохгүй шийд үлдэнэ. ${r}$ ба ${s}$ тоог хоёуланг нь шалгаарай.", f"In this row a root that makes no denominator zero is left. Check both ${r}$ and ${s}$.")
    return P(f"Дөрвөн рационал тэгшитгэлийн хуваарийг арилгахад бүгд ${quad} = 0$ болсон. Хүснэгтэд тэгшитгэл бүрийн хоёр хуваарийг өгөв.{table(['Дугаар', 'Хуваарь', 'Хуваарь'], T)}Нэг тэгшитгэл нь шийдгүй. Түүний дугаарыг бичээрэй.",
             f"When the denominators were cleared, four rational equations all became ${quad} = 0$. The table gives the two denominators of each equation.{table(['Number', 'Denominator', 'Denominator'], T)}One of the equations has no solution. Write its number.",
             n(good), [(n(i), "other-row", fb) for i in range(1, 5) if i != good],
             (f"${quad} = 0$ тэгшитгэлийн шийд $x = {r}$ ба $x = {s}$. ${good}$ дугаартай тэгшитгэлд энэ хоёр утга хоёулаа аль нэг хуваарийг тэг болгоно. Бусад тэгшитгэлд ядаж нэг шийд үлдэнэ.",
              f"The roots of ${quad} = 0$ are $x = {r}$ and $x = {s}$. In equation number ${good}$ each of them makes one of the denominators zero. In the others at least one root is left."),
             ("Эхлээд квадрат тэгшитгэлийг бодоорой.", "Solve the quadratic equation first."),
             [f"Eq(({v})**2 - ({r + s})*({v}) + ({r * s}), 0)" for v in rt] + [f"Eq({left[good - 1]}, 0)"])


@Ep.kind("reverse", 2, [(2, 5), (4, 9), (-3, 8)])
def _(a, b):
    x = -(a + b)
    assert Q(a + x, b + x) == Q(b, a) and b + x != 0
    rc = rat(Q(b, a))
    eq0 = F(f"{a} + x", f"{b} + x")
    if a > 0:
        st = (f"${F(a, b)}$ бутархайн хүртвэр ба хуваарьт ижил $x$ тоог нэмэхэд түүний урвуу бутархай ${rc}$ гарчээ. $x$-ийг олоорой.",
              f"The same number $x$ is added to the numerator and to the denominator of ${F(a, b)}$. The result is its reciprocal ${rc}$. Find $x$.")
        st2 = f"${a}({a} + x) = {b}({b} + x)$, ${b - a}x = {a * a} - {b * b}$"
    else:
        st = (f"Бутархайн хүртвэр ${a}$, хуваарь ${b}$. Хүртвэр ба хуваарьт ижил $x$ тоог нэмэхэд энэ бутархайн урвуу бутархай ${rc}$ гарчээ. $x$-ийг олоорой.",
              f"A fraction has the numerator ${a}$ and the denominator ${b}$. The same number $x$ is added to both. The result is the reciprocal of the fraction, ${rc}$. Find $x$.")
        st2 = f"${-a}({a} + x) = -{b}({b} + x)$, ${b - a}x = {a * a} - {b * b}$"
    return P(st[0], st[1],
             n(x), [w(-x, "sign-slip", "Тэмдгээ шалгаарай. Гарсан тоогоо хүртвэр, хуваарьт нэмж үзээрэй.", "Check the sign. Add your number to the top and the bottom and see."),
                    w(b - a, "numerator-only", "Энэ тоо зөвхөн хүртвэрийг анхны хуваарьтай тэнцүү болгоно. Хуваарьт ч мөн нэмнэ.", "This number only makes the numerator equal to the old denominator. It is added to the denominator too."),
                    w(a - b, "denominator-only", "Энэ тоо зөвхөн хуваарийг анхны хүртвэртэй тэнцүү болгоно. Хүртвэрт ч мөн нэмнэ.", "This number only makes the denominator equal to the old numerator. It is added to the numerator too.")],
             (f"${eq0} = {rc}$. Хуваарийг арилгавал {st2}. Иймд $x = {x}$. Шалгалт: ${F(a + x, b + x)} = {rc}$.",
              f"${eq0} = {rc}$. Clearing the denominators gives {st2}. So $x = {x}$. Check: ${F(a + x, b + x)} = {rc}$."),
             ("Тэгшитгэл зохиогоорой. $x$ нь дурын тэмдэгтэй байж болно.", "Set up an equation. $x$ may have either sign."),
             [f"Eq(Rational({a} + ({x}), {b} + ({x})), Rational({b}, {a}))"])


@Ep.kind("recall", 2, [(0,), (1,), (2,)])
def _(i):
    M, l_, r_, py, bad = [(10, F(6, "x^2 - 9"), f"{F(1, 'x - 3')} - {F(1, 'x + 3')}", ("6/(x**2 - 9)", "1/(x - 3) - 1/(x + 3)"), (-3, 3)),
                          (8, f"{F(1, 'x')} - {F(1, 'x + 1')}", F(1, "x^2 + x"), ("1/x - 1/(x + 1)", "1/(x**2 + x)"), (-1, 0)),
                          (12, F("x^2 - 4", "x + 2"), "x - 2", ("(x**2 - 4)/(x + 2)", "x - 2"), (-2,))][i]
    al = 2 * M + 1
    k = al - len(bad)
    assert k == sum(1 for v in range(-M, M + 1) if v not in bad and sp.sympify(py[0]).subs(X, v) == sp.sympify(py[1]).subs(X, v))
    bs = ",\\ ".join(f"x = {b}" for b in bad)
    return P(f"$-{M} \\le x \\le {M}$ байх хэдэн бүхэл $x$ тоо ${l_} = {r_}$ тэгшитгэлийн шийд болох вэ?",
             f"How many integers $x$ with $-{M} \\le x \\le {M}$ are solutions of the equation ${l_} = {r_}$?",
             n(k), [w(al, "restriction-forgotten", "Хуваарийг тэг болгох утгыг хасаагүй байна.", "The values that make a denominator zero were not removed."),
                    w(0, "zero-equals-zero", "$x$ хураагдаж үнэн тэнцэл үлдвэл шийд олон, шийдгүй биш.", "If $x$ cancels and a true equality is left there are many solutions, not none."),
                    w(2 * M - len(bad), "count-slip", f"$-{M} \\le x \\le {M}$ байх бүхэл тоо ${al}$ ширхэг, учир нь $0$ бас орно.", f"There are ${al}$ integers with $-{M} \\le x \\le {M}$, because $0$ is one of them.")],
             (f"Хялбарчилбал хоёр тал ижил илэрхийлэл болох тул зөвшөөрөгдөх $x$ бүр шийд. Хориотой утга нь ${bs}$. Нийт ${al}$ бүхэл тооноос хориотой утгыг хасахад ${k}$ үлдэнэ.",
              f"After simplifying, the two sides are the same expression, so every allowed $x$ is a solution. The excluded value{'s are' if len(bad) > 1 else ' is'} ${bs}$. Taking {'them' if len(bad) > 1 else 'it'} away from the ${al}$ integers leaves ${k}$."),
             ("Хоёр талыг тус тусад нь хялбарчлаад харьцуулаарай.", "Simplify the two sides separately and compare them."),
             [f"Eq(simplify({py[0]} - ({py[1]})), 0)", f"Eq(2*{M} + 1 - {len(bad)}, {k})"])


@Ep.kind("figure", 2, [(6, 4), (10, 6), (12, 4)])
def _(a, s):
    b = Q(a * s, a - s)
    assert b.q == 1 and Q(1, s) == Q(1, a) + 1 / b
    b = int(b)
    k = 9.0 / max(a, b)
    pts = {"C": (0, 0), "A": (0, a * k), "B": (b * k, 0), "D": (s * k, 0), "E": (s * k, s * k), "F": (0, s * k), "a_": (-0.7, a * k / 2), "s_": (s * k / 2, s * k / 2)}
    f = geo_fig(pts, [polygon("C", "B", "A"), polygon("C", "D", "E", "F", fill=True), note("a_", a), note("s_", s)], show=["A", "B", "C"], height=190)
    cm = lambda v: unit(v, "см", "cm")
    return P(f"Зурагт $ABC$ тэгш өнцөгт гурвалжны дотор квадратыг харуулав. Квадратын хоёр тал катетууд дээр, нэг орой гипотенуз дээр байна. $AC = {a}$ см, квадратын тал ${s}$ см. $BC$ катетын уртыг олоорой.",
             f"The figure shows a square inside the right triangle $ABC$. Two of its sides lie on the legs and one vertex lies on the hypotenuse. $AC = {a}$ cm and the side of the square is ${s}$ cm. Find the length of the leg $BC$.",
             cm(b),
             [w(cm(Q(s * s, a - s)), "part-for-whole", "Энэ бол $BC$ катетын квадратаас гадна үлдсэн хэсэг.", "This is the part of $BC$ outside the square."),
              w(cm(Q(a * s, a + s)), "sign-slip", f"$A$ оройтой жижиг гурвалжны босоо тал нь ${a} - {s}$, ${a} + {s}$ биш.", f"The upright side of the small triangle at $A$ is ${a} - {s}$, not ${a} + {s}$."),
              w(cm(s + a - s if s + a - s != b else s + 1), "equal-legs", "Хоёр катетыг тэнцүү гэж үзжээ. Харьцаагаар тэгшитгэл зохионо.", "This takes the two legs to be equal. Use a ratio to set up the equation."),
              w(cm(2 * a), "guess", "Гурвалжнуудын төстэйг ашиглаарай.", "Use the similar triangles.")],
             (f"$BC = x$ гэе. $B$ оройтой жижиг гурвалжин бүтэн гурвалжинтай төстэй тул ${F(f'x - {s}', 'x')} = {F(s, a)}$. Эндээс ${a}(x - {s}) = {s}x$, ${a - s}x = {a * s}$, $x = {b}$.",
              f"Let $BC = x$. The small triangle at $B$ is similar to the whole one, so ${F(f'x - {s}', 'x')} = {F(s, a)}$. Then ${a}(x - {s}) = {s}x$, ${a - s}x = {a * s}$ and $x = {b}$."),
             ("$B$ оройтой жижиг гурвалжин бүтэн гурвалжинтай төстэй.", "The small triangle with vertex $B$ is similar to the whole triangle."),
             [f"Eq(Rational({b} - {s}, {b}), Rational({s}, {a}))", f"Eq(Rational(1,{s}), Rational(1,{a}) + Rational(1,{b}))"], fig=f)


@Ep.kind("multi-step", 3, [(4, 3, 2, -3), (-3, 4, 6, 1), (12, 5, 3, -10)])
def _(c, m, x, bad):
    e = pz(1, c)
    assert Q(1, x) + Q(1, x + c) == Q(2, m) and x + c > 0
    # 2x^2 + (2c - 2m) x - mc = 0
    pol = sp.Poly(2 * X ** 2 + (2 * c - 2 * m) * X - m * c, X)
    co = [v / sp.gcd_list(pol.all_coeffs()) for v in pol.all_coeffs()]
    assert set(sp.roots(pol)) == {x, bad}, sp.roots(pol)
    assert bad < 0 or bad + c < 0
    return P(f"${F(1, 'x')}$, ${F(1, m)}$, ${F(1, e)}$ гурван эерэг тоо энэ дарааллаараа арифметик прогресс үүсгэнэ. $x$-ийг олоорой.",
             f"The three positive numbers ${F(1, 'x')}$, ${F(1, m)}$, ${F(1, e)}$ form an arithmetic sequence in this order. Find $x$.",
             n(x), [w(bad, "condition-ignored", f"$x = {bad}$ үед тоонуудын нэг нь сөрөг болно.", f"With $x = {bad}$ one of the numbers is negative."),
                    w(Q(2 * m - c, 2), "denominators-in-sequence", f"$x$, ${m}$, ${e}$ гурвыг арифметик прогресс гэж үзжээ. Прогресс үүсгэх нь тэдгээрийн урвуу тоо.", f"This takes $x$, ${m}$, ${e}$ to be the arithmetic sequence. It is their reciprocals that form it."),
                    w(m, "all-equal", "Энэ үед эхний хоёр тоо тэнцүү, гурав дахь нь өөр болно.", "Then the first two numbers are equal and the third is different."),
                    w(x + c, "wrong-quantity", f"Энэ бол ${e}$ илэрхийллийн утга.", f"This is the value of ${e}$.")],
             (f"Дунд гишүүнийг хоёр дахин авбал захын хоёрын нийлбэр гарна: ${F(1, 'x')} + {F(1, e)} = {rat(Q(2, m))}$. Хуваарийг арилгаж эмхэтгэвэл ${pz(*co)} = 0$, $x = {x}$ эсвэл $x = {bad}$. Гурван тоо бүгд эерэг байх нь зөвхөн $x = {x}$ үед.",
              f"Twice the middle term is the sum of the outer two: ${F(1, 'x')} + {F(1, e)} = {rat(Q(2, m))}$. Clearing the denominators gives ${pz(*co)} = 0$, so $x = {x}$ or $x = {bad}$. All three numbers are positive only for $x = {x}$."),
             ("Арифметик прогрессийн дунд гишүүн захын хоёр гишүүний дундажтай тэнцүү.", "The middle term of an arithmetic sequence is the mean of the outer two."),
             [f"Eq(Rational(1,{x}) + Rational(1,{x + c}), Rational(2,{m}))", f"Eq(2*({bad})**2 + ({2 * c - 2 * m})*({bad}) - ({m * c}), 0)"])


@Ep.kind("modelling", 3, [(4, 1, 3, 6), (2, 2, 5, 4), (6, 3, 8, 10)])
def _(b, p, q, k):
    assert Q(k * (k - 1), (k + b) * (k + b - 1)) == Q(p, q)
    pol = sp.Poly(q * X * (X - 1) - p * (X + b) * (X + b - 1), X)
    other = [r for r in sp.roots(pol) if r != k][0]
    assert other < 0
    co = [c / sp.gcd_list(pol.all_coeffs()) for c in pol.all_coeffs()]
    eqn = f"{F('n', f'n + {b}')} \\cdot {F('n - 1', f'n + {b - 1}')} = {F(p, q)}"
    one = f"{F('n', f'n + {b}')} = {F(p, q)}"
    return P(f"Уутанд $n$ улаан, ${b}$ цэнхэр бөмбөг бий. Санамсаргүйгээр хоёр бөмбөгийг буцааж хийлгүй дараалан авна. Хоёулаа улаан байх магадлал ${F(p, q)}$. $n$-ийг олоорой.",
             f"A bag holds $n$ red and ${b}$ blue balls. Two balls are taken at random one after the other without putting the first back. The probability that both are red is ${F(p, q)}$. Find $n$.",
             n(k), [w(Q(b * p, q - p), "one-draw", f"Энэ нь ${one}$ тэгшитгэлээс гарна. Тэр нь зөвхөн нэг бөмбөг авах магадлал.", f"This comes from ${one}$, which is the probability for one ball only."),
                    w(k + b, "wrong-quantity", "Энэ бол уутан дахь бүх бөмбөгийн тоо.", "This is the number of all the balls in the bag."),
                    w(k - 1, "second-draw", "Энэ бол эхний улаан бөмбөг гарсны дараа үлдэх улаан бөмбөгийн тоо.", "This is the number of red balls left after the first red one."),
                    w(other, "root-not-rejected", "Бөмбөгийн тоо натурал тоо байна.", "The number of balls is a natural number.")],
             (f"${eqn}$. Хуваарийг арилгаж эмхэтгэвэл ${pz(*co, v='n')} = 0$. Шийд нь $n = {k}$ ба $n = {rat(other)}$. Бөмбөгийн тоо натурал тул $n = {k}$.",
              f"${eqn}$. Clearing the denominators gives ${pz(*co, v='n')} = 0$. Its roots are $n = {k}$ and $n = {rat(other)}$. The number of balls is natural, so $n = {k}$."),
             ("Эхний улаан бөмбөг гарсны дараа уутанд хэдэн улаан, нийт хэдэн бөмбөг үлдэх вэ?", "After the first red ball, how many red balls and how many balls in all are left?"),
             [f"Eq(Rational({k}*{k - 1}, {k + b}*{k + b - 1}), Rational({p},{q}))"])


# ---------------------------------------------------------------- F
Fp = Part("F", 2, ("Харьцаа, дундаж, хурдны загвар", "Models with ratios, averages and speeds"),
          ("Хуваарьт юу бичихээ эхэлж тогтоогоорой.", "Decide first what goes into the denominator."),
          ("Бодит нөхцөлийг рационал функцээр загварчилж, тэгшитгэл бодоод хариуг тайлбарлах.", "Model a situation with a rational function, solve an equation and interpret the answer."),
          ("Дундаж өртөг нь нийт өртгийг тоонд, хугацаа нь замыг хурданд хуваасантай тэнцүү.", "An average cost is the total cost divided by the number, a time is the distance divided by the speed."))


@Fp.kind("figure", 2, [(20, 12, 3), (30, 18, 2), (26, 14, 4)])
def _(L, B_, r):
    x = Q(r * B_ - L, 2 * r - 2)
    assert x.q == 1 and 0 < 2 * x < B_ and L - 2 * x == r * (B_ - 2 * x)
    x = int(x)
    k = 9.0 / L
    pts = {"a": (0, 0), "b": (L * k, 0), "c": (L * k, B_ * k), "d": (0, B_ * k), "e": (x * k, x * k), "f": ((L - x) * k, x * k), "g": ((L - x) * k, (B_ - x) * k), "h": (x * k, (B_ - x) * k),
           "m": (0, B_ * k / 2), "n": (x * k, B_ * k / 2), "x_": (x * k / 2, B_ * k / 2 + 0.4), "L_": (L * k / 2, -0.45), "B_": (L * k + 0.55, B_ * k / 2)}
    f = geo_fig(pts, [polygon("a", "b", "c", "d", fill=True), polygon("e", "f", "g", "h", fill="paper"), seg("m", "n"), note("x_", "x"), note("L_", L), note("B_", B_)], height=180)
    cm = lambda v: unit(v, "см", "cm")
    eq0 = F(f"{L} - 2x", f"{B_} - 2x")
    return P(f"Зурагт ${L}$ см урт, ${B_}$ см өргөн картоноор хийсэн хүрээг харуулав. Хүрээний өргөн бүх талдаа ижил, $x$ см. Доторх нүхний урт нь өргөнөөсөө ${r}$ дахин их бол $x$-ийг олоорой.",
             f"The figure shows a frame made from a card ${L}$ cm long and ${B_}$ cm wide. The frame has the same width, $x$ cm, on all sides. The opening inside is ${r}$ times as long as it is wide. Find $x$.",
             cm(x),
             [w(cm(2 * x), "one-side-only", "Хүрээг зөвхөн нэг талаас нь хасжээ. Хоёр талаас $x$ см хасагдана.", "The frame was subtracted on one side only. It takes $x$ cm from both sides."),
              w(cm(L - 2 * x), "wrong-quantity", "Энэ бол нүхний урт.", "This is the length of the opening."),
              w(cm(Q(L, r)), "ratio-of-outside", "Картоны уртыг харьцаанд хуваажээ. Харьцаа нүхэнд хамаарна.", "This divides the length of the card by the ratio. The ratio belongs to the opening."),
              w(cm(L - B_), "difference", "Урт, өргөний зөрүүг авчээ. Харьцаагаар тэгшитгэл зохионо.", "This is the difference of length and width. The equation comes from the ratio.")],
             (f"${eq0} = {r}$, $0 < x < {rat(Q(B_, 2))}$. ${L} - 2x = {r * B_} - {2 * r}x$, ${2 * r - 2}x = {r * B_ - L}$, $x = {x}$. Нүх нь ${L - 2 * x}$ см урт, ${B_ - 2 * x}$ см өргөн.",
              f"${eq0} = {r}$ with $0 < x < {rat(Q(B_, 2))}$. Then ${L} - 2x = {r * B_} - {2 * r}x$, ${2 * r - 2}x = {r * B_ - L}$ and $x = {x}$. The opening is ${L - 2 * x}$ cm long and ${B_ - 2 * x}$ cm wide."),
             ("Нүхний урт, өргөнийг $x$-ээр илэрхийлээрэй.", "Express the length and the width of the opening in terms of $x$."),
             [f"Eq(Rational({L} - 2*{x}, {B_} - 2*{x}), {r})"], fig=f)


@Fp.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    a, b = sp.symbols("u v", positive=True)
    swap = lambda e: sp.simplify(e - e.subs({a: b, b: a}, simultaneous=True)) == 0
    if i == 0:
        fs = [F("u + v", 2), F("uv", "u + v"), F("2uv", "u + v"), F("u^2", "v")]
        ex = [(a + b) / 2, a * b / (a + b), 2 * a * b / (a + b), a ** 2 / b]
        good = 3
        mn = ("Машин нэг замаар $u$ км/ц хурдтай очиж, $v$ км/ц хурдтай буцжээ. Дундаж хурдны томьёо гурван шалгуурыг хангах ёстой.",
              "$u = v$ үед $u$ гарна", "$u$, $v$ хоёрын байрыг солиход өөрчлөгдөхгүй", "$u$ тэг рүү ойртоход тэг рүү ойртоно")
        en = ("A car goes along a road at $u$ km/h and comes back at $v$ km/h. A formula for its average speed must pass three tests.",
              "for $u = v$ it gives $u$", "it does not change when $u$ and $v$ are swapped", "it comes close to zero when $u$ comes close to zero")
        test = lambda e: [sp.simplify(e.subs(b, a) - a) == 0, swap(e), sp.limit(e, a, 0) == 0]
        why = (f"$u = v$ үед ${fs[1]}$ нь ${F('u', 2)}$ болно, энэ нь буруу. $u$ тэг рүү ойртоход ${fs[0]}$ нь ${F('v', 2)}$ руу ойртоно. ${fs[3]}$ нь байр солиход өөрчлөгдөнө. ${fs[2]}$ гурван шалгуурыг бүгдийг хангана.",
               f"For $u = v$ the formula ${fs[1]}$ gives ${F('u', 2)}$, which is wrong. ${fs[0]}$ comes close to ${F('v', 2)}$ when $u$ comes close to zero. ${fs[3]}$ changes when the letters are swapped. ${fs[2]}$ passes all three tests.")
    elif i == 1:
        fs = [F("uv", "u + v"), F("u + v", 4), F("u^2", "2v"), F("u + v", "uv")]
        ex = [a * b / (a + b), (a + b) / 4, a ** 2 / (2 * b), (a + b) / (a * b)]
        good = 1
        mn = ("Нэг хоолой савыг $u$ цагт, нөгөө нь $v$ цагт дүүргэнэ. Хамтдаа дүүргэх хугацааны томьёо гурван шалгуурыг хангах ёстой.",
              f"$u = v$ үед ${F('u', 2)}$ гарна", "$u$, $v$ хоёрын байрыг солиход өөрчлөгдөхгүй", "$v$ хязгааргүй өсөхөд $u$ руу ойртоно")
        en = ("One pipe fills a tank in $u$ hours and another in $v$ hours. A formula for the time they need together must pass three tests.",
              f"for $u = v$ it gives ${F('u', 2)}$", "it does not change when $u$ and $v$ are swapped", "it comes close to $u$ when $v$ grows without bound")
        test = lambda e: [sp.simplify(e.subs(b, a) - a / 2) == 0, swap(e), sp.limit(e, b, sp.oo) == a]
        why = (f"$v$ өсөхөд ${fs[1]}$ хязгааргүй өснө. ${fs[2]}$ нь байр солиход өөрчлөгдөнө. $u = v$ үед ${fs[3]}$ нь ${F(2, 'u')}$ болно, энэ нь буруу. ${fs[0]}$ гурван шалгуурыг бүгдийг хангана.",
               f"${fs[1]}$ grows without bound when $v$ grows. ${fs[2]}$ changes when the letters are swapped. For $u = v$ the formula ${fs[3]}$ gives ${F(2, 'u')}$, which is wrong. ${fs[0]}$ passes all three tests.")
    else:
        fs = ["v - u", F("v^2 + u^2", "v"), F("v^2", "v + u"), F("v^2 - u^2", "v")]
        ex = [b - a, (b ** 2 + a ** 2) / b, b ** 2 / (b + a), (b ** 2 - a ** 2) / b]
        good = 4
        mn = ("Завь гол уруудаж очоод буцаж иржээ. Завины тогтоол усан дахь хурд $v$ км/ц, урсгалын хурд $u$ км/ц. Бүх замын дундаж хурдны томьёо гурван шалгуурыг хангах ёстой.",
              "$u = 0$ үед $v$ гарна", "$u = v$ үед $0$ гарна", "урсгалын чиглэл солигдож, $u$-ийн оронд $-u$ бичихэд өөрчлөгдөхгүй")
        en = ("A boat goes down a river and comes back. Its speed in still water is $v$ km/h and the speed of the current is $u$ km/h. A formula for the average speed of the whole trip must pass three tests.",
              "for $u = 0$ it gives $v$", "for $u = v$ it gives $0$", "it does not change when the current turns round and $-u$ is written for $u$")
        test = lambda e: [sp.simplify(e.subs(a, 0) - b) == 0, sp.simplify(e.subs(a, b)) == 0, sp.simplify(e - e.subs(a, -a)) == 0]
        why = (f"Урсгалын чиглэл солигдоход $v - u$ нь $v + u$ болж өөрчлөгдөнө. ${fs[1]}$ ба ${fs[2]}$ нь $u = v$ үед $0$ болохгүй. ${fs[3]}$ гурван шалгуурыг бүгдийг хангана.",
               f"$v - u$ changes to $v + u$ when the current turns round. ${fs[1]}$ and ${fs[2]}$ are not $0$ for $u = v$. ${fs[3]}$ passes all three tests.")
        same(2 / (1 / (b + a) + 1 / (b - a)), ex[3])  # the true average speed
    res = [test(e) for e in ex]
    assert [all(r) for r in res] == [j + 1 == good for j in range(4)], res
    rows = [[n(j + 1), f"${f}$"] for j, f in enumerate(fs)]
    lst = lambda t: f" $1$) {t[1]}; $2$) {t[2]}; $3$) {t[3]}."
    wrong = []
    for j in range(4):
        if j + 1 != good:
            f_ = res[j].index(False) + 1
            wrong.append((n(j + 1), "test-failed", (f"Энэ томьёо ${f_}$ дугаартай шалгуурыг хангахгүй.", f"This formula fails test number ${f_}$.")))
    return P(f"{mn[0]}{lst(mn)}{table(['Дугаар', 'Томьёо'], rows)}Гурван шалгуурыг бүгдийг нь хангах томьёоны дугаарыг бичээрэй.",
             f"{en[0]}{lst(en)}{table(['Number', 'Formula'], rows)}Write the number of the formula that passes all three tests.",
             n(good), wrong, why, ("Томьёо бүрийг шалгуур бүрээр шалгаарай. Нэгийг нь хангахгүй бол хасна.", "Put every formula through every test. One failure is enough to drop it."),
             [["Eq(Rational(2*30*60, 30 + 60), 2*60/(Rational(60,30) + Rational(60,60)))", "Eq(1/(Rational(1,3) + Rational(1,6)), Rational(3*6, 3 + 6))", "Eq(2/(Rational(1,10 + 5) + Rational(1,10 - 5)), Rational(10**2 - 5**2, 10))"][i]])


@Fp.kind("compare", 2, [(3,), (2,), (5,)])
def _(k):
    r = 1 / (1 - Q(1, k * k))
    v = sp.Symbol("v")
    same((1 / (v + v / k) + 1 / (v - v / k)) / (2 / v), r)
    T = lambda x: unit(x, "дахин", "times")
    up = f"{k - 1}u" if k > 2 else "u"
    river = f"{F('s', f'{k + 1}u')} + {F('s', up)} = {F(f'{2 * k}s', f'{k * k - 1}u')}"
    ratio = f"{F(f'{2 * k}s', f'{k * k - 1}u')} \\div {F('2s', f'{k}u')} = {rat(r)}"
    lake = f"{F('2s', f'{k}u')}"
    return P(f"Моторт завь гол уруудаж нэг тосгонд очоод, шууд буцаж иржээ. Урсгалын хурд нь завины тогтоол усан дахь хурдны ${F(1, k)}$ хэсэг. Энэ аялал урсгалгүй нуурт ижил зайд очоод буцахаас хэд дахин удаан үргэлжлэх вэ? Хариуг бутархайгаар бичээрэй.",
             f"A motor boat goes down a river to a village and comes straight back. The speed of the current is ${F(1, k)}$ of the speed of the boat in still water. How many times as long does the trip take as a trip of the same length there and back on a lake without a current? Write a fraction.",
             T(r),
             [w(T(1), "effects-cancel", "Урсгал өгсөж явах нь уруудахаас удаан үргэлжилнэ. Алдсан хугацаа хожсоноосоо их.", "Going up the river lasts longer than going down. More time is lost than gained."),
              w(T(1 / r), "inverted-ratio", "Харьцааг урвуугаар нь бичжээ. Голын аялал удаан үргэлжилнэ.", "The ratio is upside down. The river trip takes longer."),
              w(T(1 + Q(1, k)), "one-way-only", "Энэ бол уруудах хурд тогтоол усан дахь хурднаас хэд дахин их болохыг заана.", "This tells how many times as great the speed down the river is as the speed in still water."),
              w(T(1 / (1 - Q(1, k))), "one-way-only", "Энэ бол зөвхөн өгсөж явах хэсгийн харьцаа.", "This is the ratio for the way up the river only.")],
             (f"Урсгалын хурдыг $u$, нэг талын зайг $s$ гэвэл завины хурд ${k}u$. Голд ${river}$ цаг, нуурт ${lake}$ цаг явна. Харьцаа нь ${ratio}$.",
              f"Let the current be $u$ and one way $s$, so the boat's own speed is ${k}u$. The river trip takes ${river}$ hours and the lake trip ${lake}$ hours. The ratio is ${ratio}$."),
             ("Урсгалын хурдыг $u$ гэж тэмдэглээд хоёр чиглэлийн хугацааг тус тусад нь бичээрэй.", "Call the speed of the current $u$ and write the two times separately."),
             [f"Eq((Rational(1,{k + 1}) + Rational(1,{k - 1}))/Rational(2,{k}), {S_(r)})"])


@Fp.kind("modelling", 3, [(1, 4), (2, 6), (1, 5)])
def _(r, x):
    # one rinse with x litres leaves r/(r + x) of the soap
    k = Q(r + x, r)
    y = r * (k * k - 1)
    assert k.q == 1 and Q(r, r + x) ** 2 == Q(r, r + y) and y != 4 * x
    y, d = int(y), int(y) - 2 * x
    L = lambda v: unit(v, "литр", "litres")
    two = f"\\left({F(r, r + x)}\\right)^2 = {F(1, k * k)}"
    one = f"{F(r, f'{r} + y')} = {F(1, k * k)}"
    return P(f"Мушгисан алчуурт ${r}$ литр савантай ус үлддэг. Алчуурыг цэвэр усанд зайлахад саван бүх усанд жигд тархана, дараа нь алчуурыг дахин мушгина. Ингэж ${x}$ литр цэвэр усаар нэг удаа, дахиад ${x}$ литр цэвэр усаар нэг удаа зайлжээ. Ганц удаа зайлж яг ийм бага саван үлдээхэд энэ хоёр удаад нийт хэрэглэснээс хэдэн литр илүү цэвэр ус хэрэгтэй вэ?",
             f"A wrung-out towel holds ${r}$ litre{"" if r == 1 else "s"} of soapy water. When it is rinsed in clean water, the soap spreads evenly through all the water, and then the towel is wrung out again. It was rinsed like this once with ${x}$ litres of clean water and once more with ${x}$ litres of clean water. How many more litres of clean water than in these two rinses together would a single rinse need to leave just as little soap?",
             L(d),
             [w(L(y), "wrong-quantity", "Энэ бол ганц удаа зайлахад хэрэгтэй бүх ус. Хоёр удаа зайлахад хэрэглэсэн усыг хасна.", "This is all the water a single rinse needs. Subtract the water used in the two rinses."),
              w(L(2 * x), "wrong-quantity", "Энэ бол хоёр удаа зайлахад хэрэглэсэн бүх ус.", "This is all the water used in the two rinses."),
              w(L(y - x), "one-part-only", f"Хоёр удаагийн зөвхөн нэгийнх нь ${x}$ литрийг хасжээ.", f"This subtracts the ${x}$ litres of only one of the two rinses."),
              w(L(0), "amounts-added", "Хоёр удаа зайлах нь нэг дор ийм ус хэрэглэхээс илүү сайн.", "Two rinses work better than one rinse with the same water.")],
             (f"$y$ литр цэвэр усаар зайлахад савангийн ${F(r, f'{r} + y')}$ хэсэг үлдэнэ. Хоёр удаа зайлсны дараа ${two}$ хэсэг үлдсэн. Ганц удаад ${one}$ байх ёстой, эндээс ${r} + y = {r + y}$, $y = {y}$. Хоёр удаад ${x} + {x} = {2 * x}$ литр ус хэрэглэсэн. Зөрүү нь ${y} - {2 * x} = {d}$ литр.",
              f"A rinse with $y$ litres of clean water leaves ${F(r, f'{r} + y')}$ of the soap. After the two rinses ${two}$ of it was left. For a single rinse we need ${one}$, so ${r} + y = {r + y}$ and $y = {y}$. The two rinses used ${x} + {x} = {2 * x}$ litres. The difference is ${y} - {2 * x} = {d}$ litres."),
             ("Нэг удаа зайлсны дараа савангийн ямар хэсэг алчуурт үлдэх вэ?", "What part of the soap stays in the towel after one rinse?"),
             [f"Eq(Rational({r},{r + x})**2, Rational({r},{r + y}))", f"Eq({y} - 2*{x}, {d})"])


@Fp.kind("figure", 2, [(5, 25, 4, 20), (10, 50, 18, 50), (5, 25, 16, 34)])
def _(d, q, c, top):
    # total cost x^2/q + c in thousand tugriks for x = d, 2d, 3d, 4d notebooks
    xs, end = (d, 2 * d, 3 * d, 4 * d), (45 if d == 10 else 22)
    ys = [Q(t * t, q) + c for t in xs]
    assert all(y.q == 1 for y in ys)
    ys = [int(y) for y in ys]
    av = [Q(1000 * y, t) for y, t in zip(ys, xs)]
    m = min(av)
    i = av.index(m)
    assert m.q == 1 and av.count(m) == 1
    m = int(m)
    L = "ABCD"
    fig = tuple(plane(x=(0, end), y=(0, top), xStep=5, yStep=2 if top == 50 else 1, xLabel=("тоо", "books")[k], yLabel=("мян. ₮", "1000 ₮")[k],
                      paths=curve(lambda t: t * t / q + c, (0, end), (0, top)), points=[(t, y, l) for t, y, l in zip(xs, ys, L)]) for k in (0, 1))
    tr = ", ".join(f"${l}$: ${F(big(1000 * y), t)} {'=' if v.q == 1 else chr(92) + 'approx'} {big(round(v))}$" for l, y, t, v in zip(L, ys, xs, av))
    U = lambda v: unit(big(v), "төгрөг", "tugriks")
    wr = [w(U(1000 * ys[0]), "total-for-average", "Энэ бол $A$ цэгийн нийт өртөг. Дэвтрийн тоонд хуваана.", "This is the total cost at $A$. Divide it by the number of notebooks."),
          w(U(av[0]), "first-point", "Энэ бол $A$ цэгийн дундаж өртөг. Нийт өртөг хамгийн бага байх нь дундаж өртөг хамгийн бага гэсэн үг биш.", "This is the average cost at $A$. The least total cost does not mean the least average cost."),
          w(U(1000 * ys[i]), "total-for-average", f"Энэ бол ${L[i]}$ цэгийн нийт өртөг. Дэвтрийн тоонд хуваана.", f"This is the total cost at ${L[i]}$. Divide it by the number of notebooks.")]
    return P("Зурагт цехэд $x$ ширхэг дэвтэр хийх нийт өртгийг мянган төгрөгөөр харуулав. $A$, $B$, $C$, $D$ цэгт нэг дэвтрийн дундаж өртгийг харьцуулаарай. Эдгээр дунджийн хамгийн бага нь хэдэн төгрөг вэ?",
             "The figure shows the total cost, in thousands of tugriks, of making $x$ notebooks in a workshop. Compare the average cost of one notebook at the points $A$, $B$, $C$, $D$. How many tugriks is the least of these averages?",
             U(m), wr,
             (f"Нийт өртгийг дэвтрийн тоонд хуваавал {tr}. Хамгийн бага нь ${L[i]}$ цэгт, ${big(m)}$ төгрөг.",
              f"Dividing the total cost by the number of notebooks gives {tr}. The least is at ${L[i]}$, ${big(m)}$ tugriks."),
             ("Цэг бүрийн хоёр координатыг уншаад дундаж өртгийг тооцоолоорой.", "Read both coordinates of every point and work out the average cost."),
             [f"Eq(Min({', '.join(S_(v) for v in av)}), {m})", f"Eq(Rational({xs[i]}**2, {q}) + {c}, {ys[i]})"], fig=fig)


@Fp.kind("multi-step", 3, [(20, 1, 50, 4), (30, 2, 66, 5), (17, 1, 31, 3)])
def _(a, da, b, db):
    # (a - m)/(k + 1) = da, (b - m)/(k + 1) = db
    k1 = Q(b - a, db - da)
    m, k = a - da * k1, k1 - 1
    assert k.q == 1 and m.q == 1 and k > 0
    e1, e2 = f"{F(f'nm + {a}', 'n + 1')} = m + {da}", f"{F(f'nm + {b}', 'n + 1')} = m + {db}"
    return P(f"Хэдэн тооны дундаж $m$ байв. Эдгээр тоон дээр {W(a, 'acc')} нэмж бичвэл дундаж нь $m$-ээс {W(da, 'ins')} их, харин {W(a, 'gen')} оронд {W(b, 'acc')} нэмж бичвэл $m$-ээс {W(db, 'ins')} их болно. Анх хэдэн тоо байсан бэ?",
             f"Some numbers have the mean $m$. If ${a}$ is written after them, the new mean is ${da}$ greater than $m$. If ${b}$ is written instead of ${a}$, the new mean is ${db}$ greater than $m$. How many numbers were there at first?",
             n(k), [w(k1, "wrong-quantity", "Энэ бол нэг тоо нэмж бичсэний дараах тооны ширхэг.", "This is how many numbers there are after one is added."),
                    w(m, "wrong-quantity", "Энэ бол анхны дундаж $m$.", "This is the first mean $m$."),
                    w(b - a, "wrong-difference", "Энэ бол нэмж бичсэн хоёр тооны зөрүү.", "This is the difference of the two numbers that were added."),
                    w(k - 1, "off-by-one", "Нэмж бичсэний дараах тооны ширхэгээс нэгийг л хасна.", "Only one is taken away from the number of numbers after the addition.")],
             (f"Анх $n$ тоо байсан гэвэл ${e1}$ ба ${e2}$. Хоёр тэгшитгэлийг хасвал ${F(b - a, 'n + 1')} = {db - da}$, $n + 1 = {k1}$, $n = {k}$.",
              f"Let there be $n$ numbers at first. Then ${e1}$ and ${e2}$. Subtracting the equations gives ${F(b - a, 'n + 1')} = {db - da}$, so $n + 1 = {k1}$ and $n = {k}$."),
             ("Хоёр шинэ дунджийг $n$, $m$ үсгээр бичээд ялгаврыг нь аваарай.", "Write both new means with $n$ and $m$ and take their difference."),
             [f"Eq(Rational({k}*{m} + {a}, {k} + 1), {m} + {da})", f"Eq(Rational({k}*{m} + {b}, {k} + 1), {m} + {db})"])


# ---------------------------------------------------------------- G
G_ = Part("G", 2, ("Квадрат язгуурт функц", "Square-root functions"),
          ("Язгуурын доорх илэрхийлэл ч, язгуурын утга ч сөрөг биш.", "Neither the expression under the root nor the value of the root is negative."),
          ("Квадрат язгуурт функцийн тодорхойлогдох муж, утга, графикийг зай, талбайтай холбох.", "Connect the domain, the values and the graph of a square-root function with distances and areas."),
          ("Язгуурын доорх илэрхийллийг сөрөг биш гэж тэнцэтгэл биш бичнэ. $y = \\sqrt{u}$ бол $y \\ge 0$, $y^2 = u$. Энд $u$ нь язгуурын доорх илэрхийлэл.",
           "Write an inequality saying that the expression under the root is not negative. If $y = \\sqrt{u}$, then $y \\ge 0$ and $y^2 = u$. Here $u$ is the expression under the root."))


@G_.kind("reverse", 1, [((2, 3), (10, 5), 9), ((1, 2), (5, 4), 10), ((0, 6), (4, 4), 1)])
def _(p, q, T):
    a = Q(q[1] ** 2 - p[1] ** 2, q[0] - p[0])
    b = p[1] ** 2 - a * p[0]
    x = (T * T - b) / a
    assert x.q == 1 and a.q == 1
    line = Q(T - p[1]) / Q(q[1] - p[1], q[0] - p[0]) + p[0]
    Tb = table(["$x$", "$f(x)$"], [[n(p[0]), n(p[1])], [n(q[0]), n(q[1])]])
    return P(f"$f(x) = \\sqrt{{ax + b}}$ функцийн хоёр утгыг хүснэгтэд өгөв.{Tb}$f(x) = {T}$ байх $x$-ийг олоорой.",
             f"The table gives two values of the function $f(x) = \\sqrt{{ax + b}}$.{Tb}Find the $x$ for which $f(x) = {T}$.",
             n(x), [w(line, "linear-values", "$f(x)$ утгуудыг шугаман өөрчлөгдөнө гэж үзжээ. Шугаман нь $(f(x))^2$.", "This takes the values of $f(x)$ to change linearly. It is $(f(x))^2$ that is linear."),
                    w((T - b) / a, "not-squared", f"$ax + b$ нь {W(T, 'com')} биш, {W(T * T, 'com')} тэнцүү." if T > 1 else "$b$ тоог шалгаарай: $f(0)$ утгыг квадрат зэрэгт дэвшүүлнэ.", f"$ax + b$ equals ${T * T}$, not ${T}$." if T > 1 else "Check $b$: the value $f(0)$ has to be squared."),
                    w(T * T if T > 1 else -x, "one-step-short" if T > 1 else "sign-slip", f"Энэ бол $ax + b$ илэрхийллийн утга, $x$ биш." if T > 1 else "$x$ ихсэхэд утга багасаж байгаа тул $a$ сөрөг.", "This is the value of $ax + b$, not $x$." if T > 1 else "The values fall as $x$ grows, so $a$ is negative."),
                    w(x + 1, "arithmetic", "Гарсан тоогоо функцэд орлуулж шалгаарай.", "Substitute your number into the function and check."), w(x + p[0] + 1, "arithmetic", "Гарсан тоогоо функцэд орлуулж шалгаарай.", "Substitute your number into the function and check.")],
             (f"$(f(x))^2 = ax + b$ нь шугаман. $x = {p[0]}$ үед ${p[1] ** 2}$, $x = {q[0]}$ үед ${q[1] ** 2}$ тул $a = {F(f'{q[1] ** 2} - {p[1] ** 2}', f'{q[0]} - {p[0]}')} = {a}$, $b = {b}$. ${pz(a, b)} = {T * T}$ гэдгээс $x = {x}$.",
              f"$(f(x))^2 = ax + b$ is linear. It is ${p[1] ** 2}$ at $x = {p[0]}$ and ${q[1] ** 2}$ at $x = {q[0]}$, so $a = {F(f'{q[1] ** 2} - {p[1] ** 2}', f'{q[0]} - {p[0]}')} = {a}$ and $b = {b}$. From ${pz(a, b)} = {T * T}$ we get $x = {x}$."),
             ("Утгуудыг квадрат зэрэгт дэвшүүлбэл ямар функц гарах вэ?", "What kind of function do you get when you square the values?"),
             [f"Eq(sqrt({a}*{x} + ({b})), {T})", f"Eq(sqrt({a}*{p[0]} + ({b})), {p[1]})", f"Eq(sqrt({a}*{q[0]} + ({b})), {q[1]})"])


@G_.kind("figure", 2, [(27,), (45,), (101,)])
def _(wd):
    k = (wd + 1) // 2
    assert k * k - (k - 1) ** 2 == wd
    steps = [[(i * i, i), ((i + 1) ** 2, i), ((i + 1) ** 2, i + 1)] for i in range(4)]
    c1 = curve(sqrt, (0, 16), (0, 5), 160)
    return P(f"Зурагт $y = \\sqrt{{x}}$ функцийн график (улбар шар), түүний доорх шатыг (цэнхэр) харуулав. Гишгүүр бүрийн өндөр $1$. Эхний гишгүүрийн өргөн $1$, хоёр дахийнх $3$. Шатыг цааш үргэлжлүүлбэл хэд дэх гишгүүрийн өргөн ${wd}$ байх вэ?",
             f"The figure shows the graph of $y = \\sqrt{{x}}$ (orange) and a staircase below it (blue). Each step is $1$ high. The first step is $1$ wide and the second is $3$ wide. If the staircase goes on, what is the number of the step that is ${wd}$ wide?",
             n(k), [w(k - 1, "off-by-one", "$n$ дэх гишгүүрийн өргөн $2n + 1$ биш, $2n - 1$.", "The width of step number $n$ is not $2n + 1$ but $2n - 1$."),
                    w(wd, "width-for-number", "Гишгүүр бүр өмнөхөөсөө $1$-ээр биш, $2$-оор өргөн.", "Each step is wider than the one before by $2$, not by $1$."),
                    w(k * k, "wrong-quantity", "Энэ бол тухайн гишгүүрийн баруун захын $x$ координат.", "This is the $x$-coordinate of the right end of that step."),
                    w(k + 1, "off-by-one", "Эхний гишгүүрийн дугаар $1$, өргөн нь $1$ гэдгээр шалгаарай.", "Test it with step number $1$, which is $1$ wide.")],
             (f"$n$ дэх гишгүүр $y = n - 1$ ба $y = n$ өндрийн хооронд байна. Түүний хоёр захын $x$ координат $(n - 1)^2$ ба $n^2$ тул өргөн нь $n^2 - (n - 1)^2 = 2n - 1$. $2n - 1 = {wd}$ гэдгээс $n = {k}$.",
              f"Step number $n$ lies between the heights $y = n - 1$ and $y = n$. Its ends have the $x$-coordinates $(n - 1)^2$ and $n^2$, so the width is $n^2 - (n - 1)^2 = 2n - 1$. From $2n - 1 = {wd}$ we get $n = {k}$."),
             ("Гишгүүрийн хоёр захын $x$ координатыг өндрөөр нь илэрхийлээрэй.", "Express the $x$-coordinates of the two ends of a step in terms of its height."),
             [f"Eq({k}**2 - ({k} - 1)**2, {wd})"],
             fig=plane(x=(0, 16), y=(0, 5), paths=c1 + steps, blue=list(range(len(c1), len(c1) + 4))))


@G_.kind("multi-step", 2, [(10,), (7,), (15,)])
def _(k):
    good = [i for i in range(1, 4 * k * k) if (2 * k - 1) ** 2 <= 4 * i < (2 * k + 1) ** 2]
    N, lo, hi = len(good), good[0], good[-1]
    assert N == 2 * k and all(round(sqrt(i)) == k for i in good)
    a, b = dec(Q(2 * k - 1, 2)), dec(Q(2 * k + 1, 2))
    a2, b2 = dec(Q(2 * k - 1, 2) ** 2), dec(Q(2 * k + 1, 2) ** 2)
    return P(f"$n$ натурал тоо. $\\sqrt{{n}}$ тоог нэгжийн орон хүртэл тоймлоход ${k}$ гарах хэдэн $n$ байх вэ?",
             f"$n$ is a natural number. For how many $n$ does $\\sqrt{{n}}$ give ${k}$ when it is rounded to the nearest whole number?",
             n(N), [w(2 * k + 1, "whole-interval", f"$\\sqrt{{n}}$ тооны бүхэл хэсэг ${k}$ байх $n$ тоонуудыг тоолжээ. Тоймлоход ${a} \\le \\sqrt{{n}} < {b}$ үед ${k}$ гарна.",
                      f"This counts the $n$ for which the whole part of $\\sqrt{{n}}$ is ${k}$. Rounding gives ${k}$ when ${a} \\le \\sqrt{{n}} < {b}$."),
                    w(N - 1, "off-by-one", f"${lo}$ ба ${hi}$ хоёулаа тоологдоно.", f"Both ${lo}$ and ${hi}$ are counted."),
                    w(1, "exact-only", f"$\\sqrt{{n}}$ яг ${k}$ байх албагүй, тоймлоход ${k}$ гарахад хангалттай.", f"$\\sqrt{{n}}$ need not be exactly ${k}$; it only has to round to ${k}$."),
                    w(k, "one-side-only", f"${k * k}$ тооны зөвхөн нэг талыг тоолжээ.", f"This counts only one side of ${k * k}$.")],
             (f"${a} \\le \\sqrt{{n}} < {b}$ байх ёстой. Квадрат зэрэгт дэвшүүлбэл ${a2} \\le n < {b2}$, өөрөөр хэлбэл ${lo} \\le n \\le {hi}$. Нийт ${hi} - {lo} + 1 = {N}$ тоо.",
              f"We need ${a} \\le \\sqrt{{n}} < {b}$. Squaring gives ${a2} \\le n < {b2}$, that is ${lo} \\le n \\le {hi}$. There are ${hi} - {lo} + 1 = {N}$ such numbers."),
             (f"$\\sqrt{{n}}$ ямар хоёр тооны хооронд байвал тоймлоход ${k}$ гарах вэ?", f"Between which two numbers must $\\sqrt{{n}}$ lie to round to ${k}$?"),
             [f"{lo} - 1 < {S_(Q((2 * k - 1) ** 2, 4))}", f"{S_(Q((2 * k + 1) ** 2, 4))} < {hi} + 1", f"Eq({hi} - {lo} + 1, {N})"])


@G_.kind("multi-step", 2, [(5, 1, 0), (3, -2, 0), (3, 2, 1)])
def _(a, b, out):
    inner = f"\\sqrt{{{fc(b)}}}"
    end = a * a + b
    one = ("one-condition", "Зөвхөн дотоод язгуурыг тооцжээ. Гадна язгуурын доорх илэрхийлэл ч сөрөг биш байх ёстой.", "Only the inner root was used. The expression under the outer root must not be negative either.")
    if out == 0:
        f, ans = f"\\sqrt{{{a} - {inner}}}", f"${b} \\le x \\le {end}$"
        wr = [w(f"$x \\ge {b}$", *one),
              w(f"$x \\le {end}$", "one-condition", "Зөвхөн гадна язгуурыг тооцжээ. Дотоод язгуурын доорх илэрхийлэл ч сөрөг биш байх ёстой.", "Only the outer root was used. The expression under the inner root must not be negative either."),
              w(f"${b} \\le x \\le {a + b}$", "not-squared", f"${inner} \\le {a}$ гэдгээс ${fc(b)} \\le {a * a}$ гарна, ${a}$ биш.", f"From ${inner} \\le {a}$ we get ${fc(b)} \\le {a * a}$, not ${a}$.")]
        why = (f"Дотоод язгуурт ${fc(b)} \\ge 0$, эндээс $x \\ge {b}$. Гадна язгуурт ${inner} \\le {a}$, эндээс ${fc(b)} \\le {a * a}$, $x \\le {end}$. Хамтад нь ${b} \\le x \\le {end}$.",
               f"The inner root needs ${fc(b)} \\ge 0$, so $x \\ge {b}$. The outer root needs ${inner} \\le {a}$, so ${fc(b)} \\le {a * a}$ and $x \\le {end}$. Together ${b} \\le x \\le {end}$.")
        chk = [f"Eq({a} - sqrt({end} - ({b})), 0)", f"{a} - sqrt({end} + 1 - ({b})) < 0"]
    else:
        f, ans = f"\\sqrt{{{inner} - {a}}}", f"$x \\ge {end}$"
        wr = [w(f"$x \\ge {b}$", *one),
              w(f"${b} \\le x \\le {end}$", "wrong-direction", f"${inner} \\ge {a}$ байх ёстой, бага биш.", f"We need ${inner} \\ge {a}$, not smaller."),
              w(f"$x \\ge {a + b}$", "not-squared", f"${inner} \\ge {a}$ гэдгээс ${fc(b)} \\ge {a * a}$ гарна, ${a}$ биш.", f"From ${inner} \\ge {a}$ we get ${fc(b)} \\ge {a * a}$, not ${a}$.")]
        why = (f"Гадна язгуурт ${inner} \\ge {a}$, эндээс ${fc(b)} \\ge {a * a}$, $x \\ge {end}$. Ийм $x$ дотоод язгуурын $x \\ge {b}$ нөхцөлийг ч хангана.",
               f"The outer root needs ${inner} \\ge {a}$, so ${fc(b)} \\ge {a * a}$ and $x \\ge {end}$. Such an $x$ also satisfies the condition $x \\ge {b}$ of the inner root.")
        chk = [f"Eq(sqrt({end} - ({b})) - {a}, 0)", f"{end} > {b}", f"sqrt({end} - 1 - ({b})) - {a} < 0"]
    return P(f"$y = {f}$ функцийн тодорхойлогдох мужийг тэнцэтгэл бишээр бичээрэй.", f"Write the domain of $y = {f}$ as an inequality.",
             ans, wr, why, ("Хоёр язгуур тус бүр өөрийн нөхцөлтэй.", "Each of the two roots has its own condition."), chk)


@G_.kind("multi-step", 3, [(3, 2), (1, 3), (-2, 3)])
def _(h, t):
    x0, y0 = h + t * t, h + t
    bad = x0 - (1 - t) ** 2
    s, p = h + bad, h * bad
    assert y0 * y0 - x0 == p and 2 * y0 - 1 == s and y0 - bad == 1 - t < 0
    lft = f"{y0} - h = \\sqrt{{{x0} - h}}"
    both = f"$h = {min(h, bad)},\\ h = {max(h, bad)}$"
    return P(f"$y = \\sqrt{{x - h}} + h$ функцийн графикийн эхлэх цэг $y = x$ шулуун дээр байна. График ${pt(x0, y0)}$ цэгийг дайрна. $h$-ийг олоорой.",
             f"The starting point of the graph of $y = \\sqrt{{x - h}} + h$ lies on the line $y = x$. The graph passes through the point ${pt(x0, y0)}$. Find $h$.",
             f"$h = {h}$",
             [w(f"$h = {bad}$", "extraneous", f"$h = {bad}$ үед ${y0} - h = {y0 - bad}$ сөрөг болно. Язгуур сөрөг тоотой тэнцэхгүй.", f"With $h = {bad}$ we have ${y0} - h = {y0 - bad}$, a negative number. A root is never equal to a negative number."),
              w(both, "not-checked", "Хоёр нэр дэвшигчийг анхны тэгшитгэлд шалгаарай.", "Check both candidates in the original equation."),
              w(f"$h = {x0 - y0 if x0 - y0 != bad else y0}$", "point-misused", "Гарсан тоогоо тэгшитгэлд орлуулж, график өгсөн цэгийг дайрах эсэхийг шалгаарай.", "Put your number into the equation and check whether the graph passes through the given point."),
              w(f"$h = {x0}$", "point-misused", "Энэ үед график өгсөн цэгээс баруун тийш эхэлнэ.", "Then the graph would start with the $x$-coordinate of the given point.")],
             (f"Цэгийг орлуулбал ${lft}$. Квадрат зэрэгт дэвшүүлж эмхэтгэвэл ${pz(1, -s, p, v='h')} = 0$, $h = {h}$ эсвэл $h = {bad}$. $h = {bad}$ үед зүүн тал ${y0 - bad}$, баруун тал ${t - 1}$ тул тохирохгүй. $h = {h}$.",
              f"Substituting the point gives ${lft}$. Squaring and collecting gives ${pz(1, -s, p, v='h')} = 0$, so $h = {h}$ or $h = {bad}$. For $h = {bad}$ the left side is ${y0 - bad}$ and the right side ${t - 1}$, so it does not fit. $h = {h}$."),
             ("Цэгийн координатыг орлуулаад язгуурыг нэг талд нь үлдээгээрэй.", "Substitute the coordinates of the point and keep the root alone on one side."),
             [f"Eq(sqrt({x0} - ({h})) + ({h}), {y0})", f"Ne(sqrt({x0} - ({bad})) + ({bad}), {y0})"])


@G_.kind("multi-step", 3, [(0, 4), (-2, 3), (5, 5)])
def _(h, r):
    inside = {0: f"{r * r} - x^2", -2: f"{r * r} - (x + 2)^2", 5: "10x - x^2"}[h]
    py = inside.replace("^", "**").replace("10x", "10*x")
    ar = Q(r * r, 2)
    pi_ = lambda v: f"{rat(v)}\\pi" if Q(v).q == 1 else f"\\frac{{{Q(v).p}\\pi}}{{{Q(v).q}}}"
    s = pi_(ar)
    circ = f"{'x^2' if h == 0 else f'({fc(h)})^2'} + y^2 = {r * r}"
    more = ("", "") if h != 5 else (" Учир нь $10x - x^2 = 25 - (x - 5)^2$.", " This is because $10x - x^2 = 25 - (x - 5)^2$.")
    return P(f"$y = \\sqrt{{{inside}}}$ функцийн график ба $x$ тэнхлэгээр хүрээлэгдсэн дүрсийн талбайг олоорой. Хариунд $\\pi$ үсгийг үлдээгээрэй.",
             f"Find the area of the region bounded by the graph of $y = \\sqrt{{{inside}}}$ and the $x$-axis. Leave $\\pi$ in the answer.",
             f"${s}$",
             [w(f"${r * r}\\pi$", "whole-circle", "Язгуурын утга сөрөг биш тул график тойргийн зөвхөн дээд хагас.", "A root is never negative, so the graph is only the upper half of the circle."),
              w(f"${r}\\pi$", "length-for-area", "Энэ бол хагас тойргийн нумын урт.", "This is the length of the half circle."),
              w(f"${pi_(Q(r * r, 4))}$" if r != 4 else f"${pi_(Q(r ** 4, 2))}$", "quarter" if r != 4 else "radius-squared-twice", "Дүрс дугуйн дөрөвний нэг биш, хагас." if r != 4 else f"${r * r}$ бол радиусын квадрат, радиус биш.", "The region is half a disc, not a quarter." if r != 4 else f"${r * r}$ is the square of the radius, not the radius.")],
             (f"$y \\ge 0$ ба ${circ}$. График нь ${r}$ радиустай тойргийн дээд хагас.{more[0]} Талбай нь ${F(1, 2)} \\cdot \\pi \\cdot {r}^2 = {s}$.",
              f"$y \\ge 0$ and ${circ}$. The graph is the upper half of a circle of radius ${r}$.{more[1]} The area is ${F(1, 2)} \\cdot \\pi \\cdot {r}^2 = {s}$."),
             ("Хоёр талыг квадрат зэрэгт дэвшүүлээд ямар муруй гарахыг хараарай.", "Square both sides and see what curve you get."),
             [f"Eq(simplify({r * r} - (x - ({h}))**2 - ({py})), 0)", f"Eq(pi*{r}**2/2, {S_(ar)}*pi)"])


@G_.kind("figure", 3, [(1, Q(9, 2)), (2, 9), (4, 6)])
def _(k, a):
    a = Q(a)
    x = a - Q(k, 2)
    y = sp.sqrt(k * x)
    assert y.is_Integer and x.q == 1
    d2 = lambda t: (t - a) ** 2 + k * t
    assert all(d2(Q(i, 8)) >= d2(x) for i in range(0, 200))
    m2 = a * a - x * x
    top, Y = (12 if a > 6 else 10), (-1, 7)
    f = lambda t: sqrt(k * t) if t >= 0 else None
    in_ = "x" if k == 1 else f"{k}x"
    as_ = dec(a)
    P0 = {1: (9, 3), 2: (2, 2), 4: (1, 2)}[k]
    side = {1: ("Энэ цэг график дээр байгаа ч түүнээс ойр цэг бий.", "This point is on the graph, but there is a nearer one.")}[1]
    sq = f"(x - {as_})^2 + {in_}"
    ex = f"x^2 - {rat(2 * a - k)}x + {dec(a * a)}"
    cs = f"(x - {x})^2 + {dec(m2)}"
    return P(f"Зурагт $y = \\sqrt{{{in_}}}$ функцийн график, $A({as_},\\ 0)$ цэг, график дээр хөдөлдөг $P$ цэгийг харуулав. $AP$ зай хамгийн бага байх $P$ цэгийн координатыг олоорой.",
             f"The figure shows the graph of $y = \\sqrt{{{in_}}}$, the point $A({as_},\\ 0)$ and a point $P$ that moves along the graph. Find the coordinates of $P$ for which the distance $AP$ is least.",
             f"${pt(x, y)}$",
             [w(f"${pt(a, 0)}$".replace(rat(a), as_), "not-on-graph", "Энэ бол $A$ цэг өөрөө. $P$ цэг график дээр байна.", "This is the point $A$ itself. $P$ lies on the graph."),
              w("$(0,\\ 0)$", "start-point", "Графикийн эхлэх цэг хамгийн ойр биш. Хэд хэдэн цэгийн зайг харьцуулаарай.", "The starting point of the graph is not the nearest one. Compare a few distances."),
              w(f"${pt(*P0)}$", "guess", *side), w(f"${pt(y, x)}$" if x != y else "$(9,\\ 6)$", "swapped-coordinates" if x != y else "guess", *(("Координатуудын байр солигджээ.", "The coordinates are swapped.") if x != y else side))],
             (f"$P(x,\\ \\sqrt{{{in_}}})$ бол $AP^2 = {sq}$ $= {ex}$ $= {cs}$. Хамгийн бага утга $x = {x}$ үед гарна. Тэнд $y = {y}$.",
              f"With $P(x,\\ \\sqrt{{{in_}}})$ we have $AP^2 = {sq}$ $= {ex}$ $= {cs}$. The least value is at $x = {x}$, where $y = {y}$."),
             ("$AP$ хамгийн бага бол $AP^2$ ч хамгийн бага. $AP^2$ илэрхийллийг $x$-ээр бичээрэй.", "When $AP$ is least, $AP^2$ is least too. Write $AP^2$ in terms of $x$."),
             [f"Eq(expand((x - {S_(a)})**2 + {k}*x - (x - {x})**2 - {S_(m2)}), 0)", f"Eq(sqrt({k}*{x}), {y})"],
             fig=plane(x=(-1, top), y=Y, paths=curve(f, (0, top), Y, 160), points=[(float(a), 0, "A"), (*P0, "P")]))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Язгуурт тэгшитгэл", "Radical equations"),
         ("Квадрат зэрэгт дэвшүүлсний дараа нэр дэвшигч бүрийг анхны тэгшитгэлд шалгаарай.", "After squaring, check every candidate in the original equation."),
         ("Язгуурт тэгшитгэл зохиож бодох, анхны тэгшитгэлийг хангахгүй гадны шийдийг таних.", "Set up and solve radical equations and recognise extraneous solutions."),
         ("Язгуурыг нэг талд ганцааранг нь үлдээгээд хоёр талыг квадрат зэрэгт дэвшүүлнэ. Язгуур сөрөг тоотой тэнцэхгүй.", "Leave the root alone on one side and square both sides. A root is never equal to a negative number."))
NO = ("Шийдгүй", "No solution")


@H.kind("find-the-mistake", 2, [(6, -1, 0, -3, 2), (10, -3, 0, -5, 2), (13, -1, 1, -3, 4)])
def _(c, b, r, good, bad):
    # sqrt(c + b x) = r - x
    left, right = f"\\sqrt{{{c} - {'' if b == -1 else -b}x}}", "-x" if r == 0 else f"{r} - x"
    for v in (good, bad):
        assert c + b * v == (r - v) ** 2
    assert r - good > 0 > r - bad
    return P(f"Дорж ${left} = {right}$ тэгшитгэлийн хоёр талыг квадрат зэрэгт дэвшүүлээд $x = {good}$ ба $x = {bad}$ гэж олжээ. Тэгээд «сөрөг тоо язгуурт тэгшитгэлийн шийд болохгүй» гээд зөвхөн $x = {bad}$ гэж хариулжээ. Энэ буруу. Зөв хариуг бичээрэй.",
             f"Dorj squared both sides of ${left} = {right}$ and found $x = {good}$ and $x = {bad}$. Then he said “a negative number cannot solve a radical equation” and answered only $x = {bad}$. This is wrong. Write the correct answer.",
             f"$x = {good}$",
             [w(f"$x = {bad}$", "negative-rejected", f"$x = {bad}$ үед зүүн тал ${bad - r}$, баруун тал ${r - bad}$.", f"At $x = {bad}$ the left side is ${bad - r}$ and the right side is ${r - bad}$."),
              w(f"$x = {good},\\ x = {bad}$", "not-checked", f"$x = {bad}$ үед баруун тал сөрөг болох тул энэ шийд биш.", f"At $x = {bad}$ the right side is negative, so it is not a solution."),
              w(NO, "all-rejected", f"$x = {good}$ утгыг анхны тэгшитгэлд орлуулж шалгаарай.", f"Check $x = {good}$ in the original equation.")],
             (f"Сөрөг байж болохгүй нь $x$ биш, язгуурын доорх илэрхийлэл ба язгуурын утга. $x = {good}$: зүүн тал $\\sqrt{{{c + b * good}}} = {r - good}$, баруун тал ${r - good}$, тэнцүү. $x = {bad}$: зүүн тал $\\sqrt{{{c + b * bad}}} = {bad - r}$, баруун тал ${r - bad}$, тэнцүү биш.",
              f"It is not $x$ that must not be negative, but the expression under the root and the value of the root. $x = {good}$: the left side is $\\sqrt{{{c + b * good}}} = {r - good}$ and the right side ${r - good}$, equal. $x = {bad}$: the left side is $\\sqrt{{{c + b * bad}}} = {bad - r}$ and the right side ${r - bad}$, not equal."),
             ("Хоёр тоог хоёуланг нь анхны тэгшитгэлд орлуулаарай.", "Substitute both numbers into the original equation."),
             [f"Eq(sqrt({c} + ({b})*({good})), {r} - ({good}))", f"Ne(sqrt({c} + ({b})*{bad}), {r} - {bad})"])


@H.kind("figure", 1, [(1, 6), (2, 3), (3, 18)])
def _(a, b):
    bad, good = (int(v) for v in sorted(sp.roots(X ** 2 - a * X - b, X)))
    G = (-7, 7)
    path = [[(round((t * t - b) / a, 4), t) for t in [round(-7 + i * 0.1, 2) for i in range(141)] if (t * t - b) / a <= 7]]
    in_ = pz(a, b)
    x0 = Q(-b, a)
    return P(f"Зурагт $y^2 = {in_}$ муруй ба $y = x$ шулууныг харуулав. Тэдгээр хоёр цэгт огтлолцоно. Нэг цэгийн $x$ координат $\\sqrt{{{in_}}} = x$ тэгшитгэлийн шийд болохгүй. Тэр цэгийн координатыг бичээрэй.",
             f"The figure shows the curve $y^2 = {in_}$ and the line $y = x$. They meet at two points. The $x$-coordinate of one of these points is not a solution of the equation $\\sqrt{{{in_}}} = x$. Write the coordinates of that point.",
             f"${pt(bad, bad)}$",
             [w(f"${pt(good, good)}$", "wrong-half", f"Энэ цэг дээр $y = {good}$ эерэг тул $\\sqrt{{{in_}}} = x$ биелнэ.", f"At this point $y = {good}$ is positive, so $\\sqrt{{{in_}}} = x$ holds."),
              w(f"${pt(bad, -bad)}$", "not-on-line", "Энэ цэг $y = x$ шулуун дээр байхгүй.", "This point is not on the line $y = x$."),
              w(f"${pt(x0, 0)}$", "wrong-point", "Энэ бол муруй $x$ тэнхлэгийг огтлох цэг.", "This is where the curve crosses the $x$-axis.")],
             (f"$y = \\sqrt{{{in_}}}$ нь муруйн зөвхөн $y \\ge 0$ хэсэг. ${pt(bad, bad)}$ цэг доод хэсэгт байна: $x = {bad}$ үед $\\sqrt{{{in_}}} = {-bad}$, ${bad}$ биш. Энэ бол квадрат зэрэгт дэвшүүлэхэд нэмэгддэг гадны шийд.",
              f"$y = \\sqrt{{{in_}}}$ is only the part of the curve with $y \\ge 0$. The point ${pt(bad, bad)}$ is on the lower part: at $x = {bad}$ we have $\\sqrt{{{in_}}} = {-bad}$, not ${bad}$. This is the extraneous solution that squaring adds."),
             (f"$y = \\sqrt{{{in_}}}$ функцийн график муруйн ямар хэсэг вэ?", f"Which part of the curve is the graph of $y = \\sqrt{{{in_}}}$?"),
             [f"Eq(({bad})**2, {a}*({bad}) + {b})", f"Ne(sqrt({a}*({bad}) + {b}), {bad})", f"Eq(sqrt({a}*{good} + {b}), {good})"],
             fig=plane(x=G, y=G, paths=path, lines=[(1, 0)]))


@H.kind("figure", 2, [(5, 12, 13), (8, 15, 17), (7, 24, 25)])
def _(a, x, c):
    assert a * a + x * x == c * c
    T, r = a + x + c, x + c
    k = 9.0 / x
    pts = {"C": (0, 0), "A": (0, a * k), "P": (x * k, 0), "a_": (-0.5, a * k / 2)}
    f = geo_fig(pts, [seg("C", "A"), seg("C", "P"), seg("A", "P"), {"kind": "angle", "at": "C", "from": "P", "to": "A", "right": True}, note("a_", a)], show=["A", "C", "P"], height=150)
    cm = lambda v: unit(v, "см", "cm")
    R_ = f"\\sqrt{{x^2 + {a * a}}}"
    return P(f"Зурагт ${T}$ см урт битүү утсаар $A$, $C$, $P$ гурван хадаасыг тойруулан чанга татсан байна. $\\angle C = 90^\\circ$, $AC = {a}$ см. $CP = x$ см гэж тэмдэглээд язгуурт тэгшитгэл зохиож, $CP$ уртыг олоорой.",
             f"In the figure a closed loop of string ${T}$ cm long is pulled tight round the three nails $A$, $C$, $P$. $\\angle C = 90^\\circ$ and $AC = {a}$ cm. Let $CP = x$ cm, set up a radical equation and find the length $CP$.",
             cm(x),
             [w(cm(c), "wrong-side", "Энэ бол $AP$ гипотенузын урт.", "This is the length of the hypotenuse $AP$."),
              w(cm(Q(r, 2)), "equal-sides", "$CP$ ба $AP$ хоёрыг тэнцүү гэж үзжээ. Гипотенуз урт байна.", "This takes $CP$ and $AP$ to be equal. The hypotenuse is longer."),
              w(cm(r), "wrong-quantity", "Энэ бол $CP$ ба $AP$ хоёрын нийлбэр.", "This is the sum of $CP$ and $AP$.")],
             (f"$AP = {R_}$ тул ${a} + x + {R_} = {T}$, ${R_} = {r} - x$. Квадрат зэрэгт дэвшүүлбэл $x^2 + {a * a} = {r * r} - {2 * r}x + x^2$, ${2 * r}x = {r * r - a * a}$, $x = {x}$. Энэ үед ${r} - {x} = {c} > 0$ тул тохирно.",
              f"$AP = {R_}$, so ${a} + x + {R_} = {T}$ and ${R_} = {r} - x$. Squaring gives $x^2 + {a * a} = {r * r} - {2 * r}x + x^2$, ${2 * r}x = {r * r - a * a}$ and $x = {x}$. Then ${r} - {x} = {c} > 0$, so it fits."),
             ("Утасны урт нь гурвалжны периметр. Язгуурыг нэг талд үлдээгээрэй.", "The length of the string is the perimeter of the triangle. Keep the root alone on one side."),
             [f"Eq({a} + {x} + sqrt({x}**2 + {a}**2), {T})"], fig=f)


@H.kind("multi-step", 2, [(12, 3, 4), (16, 4, 9), (24, 3, 1)])
def _(c, m, x):
    r = int(sqrt(x))
    s = 2 * m
    assert r * r == x and r + sqrt(x + c) == s
    return P(f"$\\sqrt{{x}}$, ${m}$, $\\sqrt{{x + {c}}}$ тоонууд энэ дарааллаараа арифметик прогресс үүсгэнэ. $x$-ийг олоорой.",
             f"The numbers $\\sqrt{{x}}$, ${m}$, $\\sqrt{{x + {c}}}$ form an arithmetic sequence in this order. Find $x$.",
             n(x), [w(Q(s * s - c, 2), "root-of-sum", "Хоёр язгуурын нийлбэрийг квадрат зэрэгт дэвшүүлэхдээ хоёр дахин авсан үржвэрийг орхижээ.", "When the sum of the two roots was squared, twice their product was left out."),
                    w(m * m, "all-equal", f"Энэ үед $\\sqrt{{x}} = {m}$, гурав дахь тоо нь {W(m, 'abl')} их болно.", f"Then $\\sqrt{{x}} = {m}$ and the third number is greater than ${m}$."),
                    w(x + c, "wrong-quantity", "Энэ бол гурав дахь язгуурын доорх тоо.", "This is the number under the third root."),
                    w(Q(s - c, 2), "roots-ignored", "Язгуурыг орхижээ. Прогресс үүсгэх нь язгуурууд.", "The roots were left out. It is the roots that form the sequence.")],
             (f"$\\sqrt{{x}} + \\sqrt{{x + {c}}} = {s}$, эндээс $\\sqrt{{x + {c}}} = {s} - \\sqrt{{x}}$. Квадрат зэрэгт дэвшүүлбэл $x + {c} = {s * s} - {2 * s}\\sqrt{{x}} + x$, $\\sqrt{{x}} = {r}$, $x = {x}$. Шалгалт: ${r}$, ${m}$, ${s - r}$.",
              f"$\\sqrt{{x}} + \\sqrt{{x + {c}}} = {s}$, so $\\sqrt{{x + {c}}} = {s} - \\sqrt{{x}}$. Squaring gives $x + {c} = {s * s} - {2 * s}\\sqrt{{x}} + x$, $\\sqrt{{x}} = {r}$ and $x = {x}$. Check: ${r}$, ${m}$, ${s - r}$."),
             ("Захын хоёр тооны нийлбэр дунд тоог хоёр дахин авсантай тэнцүү.", "The sum of the outer numbers is twice the middle one."),
             [f"Eq(sqrt({x}) + sqrt({x + c}), 2*{m})"])


@H.kind("recall", 2, [(0,), (1,), (2,)])
def _(i):
    st, ans, why, fb = [
        (("$x = a$ нь $\\sqrt{A(x)} = B(x)$ тэгшитгэлийн шийд бол $A(x) = (B(x))^2$ тэгшитгэлийн ч шийд болно.", "If $x = a$ is a solution of $\\sqrt{A(x)} = B(x)$, it is also a solution of $A(x) = (B(x))^2$."), ALL_,
         ("Хоёр тоо тэнцүү бол квадратууд нь ч тэнцүү. Квадрат зэрэгт дэвшүүлэхэд шийд алдагдахгүй, харин нэмэгдэж болно.", "If two numbers are equal, their squares are equal. Squaring never loses a solution, though it may add one."),
         {SOME: ("Хоёр тоо тэнцүү атлаа квадратууд нь ялгаатай байх жишээ байхгүй.", "There is no example of two equal numbers with different squares."), NONE_: ("$\\sqrt{x} = 3$ тэгшитгэлээр шалгаарай.", "Test it with $\\sqrt{x} = 3$.")}),
        (("$x = a$ нь $A(x) = (B(x))^2$ тэгшитгэлийн шийд бол $\\sqrt{A(x)} = B(x)$ тэгшитгэлийн ч шийд болно.", "If $x = a$ is a solution of $A(x) = (B(x))^2$, it is also a solution of $\\sqrt{A(x)} = B(x)$."), SOME,
         ("$x + 2 = x^2$ тэгшитгэлийн шийд $2$ ба $-1$. $\\sqrt{x + 2} = x$ тэгшитгэлийг $x = 2$ хангана, $x = -1$ хангахгүй.", "The solutions of $x + 2 = x^2$ are $2$ and $-1$. The equation $\\sqrt{x + 2} = x$ holds for $x = 2$ but not for $x = -1$."),
         {ALL_: ("$B(a)$ сөрөг байвал юу болохыг шалгаарай.", "Check what happens when $B(a)$ is negative."), NONE_: ("$B(a)$ эерэг байвал юу болохыг шалгаарай.", "Check what happens when $B(a)$ is positive.")}),
        (("$c$ сөрөг тоо бол $\\sqrt{A(x)} = c$ тэгшитгэл шийдтэй.", "If $c$ is a negative number, the equation $\\sqrt{A(x)} = c$ has a solution."), NONE_,
         ("Квадрат язгуурын утга сөрөг биш тул сөрөг тоотой хэзээ ч тэнцэхгүй.", "The value of a square root is not negative, so it is never equal to a negative number."),
         {ALL_: ("$\\sqrt{x} = -2$ тэгшитгэлийг шалгаарай.", "Test $\\sqrt{x} = -2$."), SOME: ("Ийм тэгшитгэлийг шийдтэй болгох $A(x)$ олдох уу? Язгуурын утга сөрөг биш.", "Is there an $A(x)$ that gives such an equation a solution? A root is not negative.")})][i]
    return P(f"«{st[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ?" + THREE[0], f"“{st[1]}” How often is this statement true?" + THREE[1],
             ans, [(v, "one-way-step", fb[v]) for v in (ALL_, SOME, NONE_) if v != ans] + [(("зөвхөн $x = 0$ үед", "only for $x = 0$"), "one-way-step", ONE_WORD)],
             why, [("Хоёр тоо тэнцүү бол квадратын тухай юу хэлж болох вэ?", "What can you say about the squares of two equal numbers?"), ("Квадратууд нь тэнцүү хоёр тоо өөрсдөө тэнцүү байх албатай юу?", "Must two numbers with equal squares be equal themselves?"), ("Квадрат язгуур ямар утга авч чадах вэ?", "What values can a square root have?")][i],
             [["Eq(sqrt(9), 3)", "Eq(9, 3**2)"], ["Eq(-1 + 2, (-1)**2)", "Ne(sqrt(-1 + 2), -1)", "Eq(sqrt(2 + 2), 2)"], ["sqrt(4) > 0", "Ne(sqrt(4), -2)"]][i])


@H.kind("multi-step", 2, [("x - 3", "3 - x", "x^2 - 9", 3, -3), ("2x + 10", "-x - 5", "x^2 + 7x + 10", -5, -2), ("x - 4", "8 - 2x", "x^2 - 3x - 4", 4, -1)])
def _(u, v, rhs, a, o):
    py = lambda s: s.replace("^", "**").replace("2x", "2*x").replace("3x", "3*x").replace("7x", "7*x")
    ev = lambda s, t: sp.sympify(py(s)).subs(X, t)
    assert ev(u, a) == ev(v, a) == ev(rhs, a) == ev(rhs, o) == 0 and min(ev(u, o), ev(v, o)) < 0
    neg = (f"$x = {o}$ үед нэг язгуурын доорх илэрхийлэл сөрөг болно.", f"At $x = {o}$ the expression under one of the roots is negative.")
    at = lambda s: py(s).replace("x", f"({a})")
    return P(f"$\\sqrt{{{u}}} + \\sqrt{{{v}}}$ $=$ ${rhs}$ тэгшитгэлийг бодоорой.", f"Solve the equation $\\sqrt{{{u}}} + \\sqrt{{{v}}}$ $=$ ${rhs}$.",
             f"$x = {a}$",
             [w(f"$x = {o}$", "domain-ignored", *neg), w(f"$x = {min(a, o)},\\ x = {max(a, o)}$", "domain-ignored", *neg),
              w(NO, "empty-domain", "Тодорхойлогдох мужид нэг тоо байгаа. Түүнийг шалгаарай.", "There is one number in the domain. Check it.")],
             (f"${u} \\ge 0$ гэдгээс $x \\ge {a}$, ${v} \\ge 0$ гэдгээс $x \\le {a}$. Иймд зөвхөн $x = {a}$ боломжтой. Энэ үед хоёр тал хоёулаа $0$ тул $x = {a}$ шийд мөн.",
              f"From ${u} \\ge 0$ we get $x \\ge {a}$ and from ${v} \\ge 0$ we get $x \\le {a}$. So only $x = {a}$ is possible. Both sides are $0$ there, so $x = {a}$ is the solution."),
             ("Квадрат зэрэгт дэвшүүлэхээсээ өмнө тодорхойлогдох мужийг олоорой.", "Find the domain before you square anything."),
             [f"Eq(sqrt({at(u)}) + sqrt({at(v)}), {at(rhs)})"])


@H.kind("multi-step", 3, [(5, 3, 4), (10, 6, 8), (13, 5, 12)])
def _(c, u, v):
    # equal sides c, area u*v: half the base is u or v
    assert u * u + v * v == c * c and u < v
    T, q = u * v, c * c
    assert sp.solveset(X ** 4 - q * X ** 2 + T * T, X, sp.Interval.open(0, c)) == {u, v}
    cm = lambda *t: (", ".join(f"${k}$ см" for k in t), ", ".join(f"${k}$ cm" for k in t))
    R_ = f"\\sqrt{{{q} - x^2}}"
    lost = ("Өөр нэг ийм гурвалжин бий. Квадрат зэрэгт дэвшүүлсний дараах $x^2$-ийн хоёр утгыг хоёуланг нь шалгаарай.", "There is one more such triangle. Check both values of $x^2$ that you get after squaring.")
    return P(f"Адил хажуут гурвалжны тэнцүү талууд ${c}$ см, талбай ${T}$ см². Суурийн боломжит бүх уртыг олоорой.",
             f"The equal sides of an isosceles triangle are ${c}$ cm long and its area is ${T}$ cm². Find all possible lengths of the base.",
             cm(2 * u, 2 * v),
             [w(cm(u, v), "half-base", "Эдгээр нь суурийн хагас. Хоёр дахин авна.", "These are the halves of the base. Double them."),
              w(cm(2 * u), "lost-root", *lost), w(cm(2 * v), "lost-root", *lost),
              w(cm(u * u, v * v), "square-for-length", "Эдгээр нь суурийн хагасын квадрат. Язгуур аваад хоёр дахин авна.", "These are the squares of half the base. Take the root and then double it.")],
             (f"Суурийн хагасыг $x$ см гэвэл өндөр нь ${R_}$ см, талбай нь $x{R_} = {T}$. Квадрат зэрэгт дэвшүүлбэл $x^2({q} - x^2) = {big(T * T)}$, $x^4 - {q}x^2 + {big(T * T)} = 0$, эндээс $x^2 = {u * u}$ эсвэл $x^2 = {v * v}$. $x > 0$ тул $x = {u}$ эсвэл $x = {v}$, хоёулаа анхны тэгшитгэлийг хангана. Суурь ${2 * u}$ см эсвэл ${2 * v}$ см.",
              f"Let half the base be $x$ cm. The height is ${R_}$ cm and the area gives $x{R_} = {T}$. Squaring gives $x^2({q} - x^2) = {big(T * T)}$, that is $x^4 - {q}x^2 + {big(T * T)} = 0$, so $x^2 = {u * u}$ or $x^2 = {v * v}$. Since $x > 0$, $x = {u}$ or $x = {v}$, and both satisfy the first equation. The base is ${2 * u}$ cm or ${2 * v}$ cm."),
             ("Суурийн хагасыг $x$ гэж тэмдэглээд өндрийг Пифагорын теоремоор бичээрэй.", "Call half the base $x$ and write the height with the Pythagorean theorem."),
             [f"Eq({k}*sqrt({q} - {k}**2), {T})" for k in (u, v)])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг холбох бодлогууд.", "Problems that join several ideas."),
         ("Рационал ба язгуурт функцийг тэгш хэм, зай, зүй тогтолтой холбож бодох.", "Solve problems that join rational and radical functions with symmetry, distance and patterns."),
         ("Жижиг тохиолдлоор эхэлнэ. Хамгийн бага утгыг зураг эсвэл бүтэн квадратаар хайна.", "Start with small cases. Look for a least value with a figure or a complete square."))


@Z.kind("figure", 4, [(-4, 3), (-1, 2), (-3, 2)])
def _(b, c):
    m = 2 * c + b
    f = lambda t: t * t + b * t + c * c
    assert all(f(Q(i, 10)) / Q(i, 10) >= m for i in range(1, 200)) and Q(f(c), c) == m and b * b < 4 * c * c
    p0 = {-4: 5, -1: 3, -3: 4}[b]
    bx = "" if b == -1 else -b
    s1 = f"x + {F(c * c, 'x')} - {-b}"
    s2 = F(f"(x - {c})^2", "x")
    return P(f"Зурагт $y = {pz(1, b, c * c)}$ параболын $x > 0$ хэсгээр хөдөлдөг $P$ цэг ба $OP$ шулууныг харуулав. $O$ нь эхийн цэг. $OP$ шулууны налалтын хамгийн бага утгыг олоорой.",
             f"The figure shows a point $P$ that moves along the part $x > 0$ of the parabola $y = {pz(1, b, c * c)}$ and the line $OP$. $O$ is the origin. Find the least possible slope of the line $OP$.",
             n(m), [w((c * c - Q(b * b, 4)) / Q(-b, 2), "vertex", "Энэ бол $P$ нь параболын орой байх үеийн налалт. Өөр цэгт үүнээс бага гарна.", "This is the slope when $P$ is the vertex of the parabola. At another point it is less."),
                    w(2 * c, "constant-forgotten", f"$x + {F(c * c, 'x')}$ хэсгийн хамгийн бага утга энэ. Үүнээс ${-b}$ хасна.", f"This is the least value of $x + {F(c * c, 'x')}$. Subtract ${-b}$ from it."),
                    w(Q(f(p0), p0), "figure-only", "Энэ бол зурагт харуулсан байрлалын налалт. $P$ хөдөлнө.", "This is the slope in the position shown. $P$ can move."),
                    w(c * c, "intercept", "Энэ бол парабол $y$ тэнхлэгийг огтлох өндөр.", "This is the height at which the parabola meets the $y$-axis.")],
             (f"Налалт нь ${F('y', 'x')} = {s1}$. $x > 0$ үед $x + {F(c * c, 'x')} - {2 * c} = {s2} \\ge 0$ тул $x + {F(c * c, 'x')} \\ge {2 * c}$. Иймд налалтын хамгийн бага утга ${2 * c} - {-b} = {m}$, энэ нь $x = {c}$ үед гарна.",
              f"The slope is ${F('y', 'x')} = {s1}$. For $x > 0$ we have $x + {F(c * c, 'x')} - {2 * c} = {s2} \\ge 0$, so $x + {F(c * c, 'x')} \\ge {2 * c}$. So the least slope is ${2 * c} - {-b} = {m}$, at $x = {c}$."),
             (f"Налалтыг $x$-ээр бичээд ${F('y', 'x')}$ бутархайг гишүүнчлэн хуваагаарай.", f"Write the slope ${F('y', 'x')}$ in terms of $x$ and divide term by term."),
             [f"Eq(Rational({f(c)},{c}), {m})", f"Eq(simplify((x**2 + ({b})*x + {c * c})/x - ({m}) - (x - {c})**2/x), 0)"],
             fig=plane(x=(-2, 8), y=(-1, 16), lines=[(Q(f(p0), p0), 0)], paths=curve(f, (-2, 8), (-1, 16)), points=[(0, 0, "O"), (p0, f(p0), "P")]))


@Z.kind("figure", 4, [(2, 4, 8), (1, 4, 12), (3, 5, 15)])
def _(p, q, d):
    m = sp.sqrt(d * d + (p + q) ** 2)
    assert m.is_Integer
    f = lambda t: sqrt(t * t + p * p) + sqrt((t - d) ** 2 + q * q)
    x0 = Q(d * p, p + q)
    assert abs(f(float(x0)) - int(m)) < 1e-9 and all(f(i / 20) >= int(m) - 1e-9 for i in range(-100, 400))
    px = {8: 5, 12: 6, 15: 9}[d]
    ab = sp.latex(sp.sqrt(d * d + (q - p) ** 2))
    end = f"{p} + {sp.latex(sp.sqrt(d * d + q * q))}"
    fx = f"$f(x) = \\sqrt{{x^2 + {p * p}}}$ $+ \\sqrt{{(x - {d})^2 + {q * q}}}$"
    fig = plane(x=(-1, d + 1), y=(-1, 7), paths=[[(0, p), (px, 0), (d, q)]], points=[(0, p, "A"), (d, q, "B"), (px, 0, "P")])
    last = f"\\sqrt{{{d}^2 + ({p} + {q})^2}} = \\sqrt{{{d * d + (p + q) ** 2}}} = {m}"
    return P(f"Зурагт $A{pt(0, p)}$, $B{pt(d, q)}$ цэг ба $x$ тэнхлэг дээр хөдөлдөг $P(x,\\ 0)$ цэгийг харуулав. Зургийг ашиглан {fx} функцийн хамгийн бага утгыг олоорой.",
             f"The figure shows the points $A{pt(0, p)}$ and $B{pt(d, q)}$ and a point $P(x,\\ 0)$ that moves along the $x$-axis. Use the figure to find the least value of the function {fx}.",
             n(m), [w(f"${ab}$", "straight-distance", "Энэ бол $AB$ хэрчмийн урт. $P$ цэг $x$ тэнхлэг дээр байх ёстой тул нийлбэр үүнээс их.", "This is the length of $AB$. $P$ must lie on the $x$-axis, so the sum is greater."),
                    w(p + q, "roots-separately", "Хоёр язгуурыг тус тусад нь хамгийн бага болгожээ. Нэг $x$ дээр хоёулаа хамгийн бага болохгүй.", "This makes each root least on its own. They are not both least for the same $x$."),
                    w(f"${end}$", "end-point", "Энэ бол $x = 0$ үеийн утга.", "This is the value at $x = 0$.")],
             (f"$f(x) = AP + PB$. $A$ цэгийг $x$ тэнхлэгийн хувьд тэгш хэмтэй буулгавал $C{pt(0, -p)}$, $AP = CP$. $CP + PB$ нийлбэр $CB$ хэрчмээс богино байж чадахгүй: ${last}$.",
              f"$f(x) = AP + PB$. Reflect $A$ in the $x$-axis to $C{pt(0, -p)}$, so that $AP = CP$. The sum $CP + PB$ cannot be shorter than the segment $CB$: ${last}$."),
             ("Язгуур бүр хоёр цэгийн хоорондын зай. $A$ цэгийг $x$ тэнхлэгийн хувьд тэгш хэмтэй буулгаж үзээрэй.", "Each root is a distance between two points. Try reflecting $A$ in the $x$-axis."),
             [f"Eq(sqrt({S_(x0)}**2 + {p * p}) + sqrt(({S_(x0)} - {d})**2 + {q * q}), {m})", f"Eq(sqrt({d}**2 + {p + q}**2), {m})"], fig=fig)


@Z.kind("multi-step", 4, [(2,), (4,), (6,)])
def _(a):
    c = a * a // 4
    t = sp.Symbol("t")  # t = sqrt(x) >= 0 solves t^2 - a t + c = 0
    for v in [Q(i, 4) for i in range(-12, 4 * c + 8)]:
        k = len([r for r in set(sp.roots(t ** 2 - a * t + v, t)) if r.is_real and r >= 0])
        assert (k == 2) == (0 <= v < c), (a, v, k)
    G, Y = ((-2, 8), (-2, 8)) if a == 2 else ((-2, 10), (-2, 14)) if a == 4 else ((-2, 10), (-2, 16))
    f = lambda u: a * sqrt(u) if u >= 0 else None
    return P(f"Зурагт $y = {a}\\sqrt{{x}}$ функцийн графикийг харуулав. $y = x + c$ шулуун энэ графиктай яг хоёр ерөнхий цэгтэй байх $c$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.",
             f"The figure shows the graph of $y = {a}\\sqrt{{x}}$. Write all values of $c$ for which the line $y = x + c$ has exactly two points in common with this graph, as a double inequality.",
             f"$0 \\le c < {c}$",
             [w(f"$c < {c}$", "extraneous-ignored", "$c < 0$ үед нэг шийд нь гадны шийд. График эхийн цэгээс эхэлдэг.", "For $c < 0$ one of the roots is extraneous. The graph starts at the origin."),
              w(f"$0 < c < {c}$", "end-missed", f"$c = 0$ үед $(0,\\ 0)$ ба ${pt(a * a, a * a)}$ хоёр ерөнхий цэг байна.", f"For $c = 0$ there are the two common points $(0,\\ 0)$ and ${pt(a * a, a * a)}$."),
              w(f"$0 \\le c \\le {c}$", "tangent-included", f"$c = {c}$ үед шулуун графиктай нэг л ерөнхий цэгтэй.", f"For $c = {c}$ the line has only one point in common with the graph.")],
             (f"$t = \\sqrt{{x}}$, $t \\ge 0$ гэвэл $t^2 - {a}t + c = 0$. Хоёр ялгаатай шийдтэй байхын тулд ${a * a} - 4c > 0$, $c < {c}$. Шийдүүдийн нийлбэр ${a}$, үржвэр $c$ тул $c \\ge 0$ үед л хоёулаа сөрөг биш. Иймд $0 \\le c < {c}$.",
              f"With $t = \\sqrt{{x}}$, $t \\ge 0$, we get $t^2 - {a}t + c = 0$. Two different roots need ${a * a} - 4c > 0$, so $c < {c}$. The roots have the sum ${a}$ and the product $c$, so both are non-negative only when $c \\ge 0$. So $0 \\le c < {c}$."),
             ("Шулууныг дээш доош зөөж үзээрэй. Ямар байрлалд ерөнхий цэгийн тоо өөрчлөгдөх вэ?", "Move the line up and down. At which positions does the number of common points change?"),
             [f"Eq({a}**2 - 4*{c}, 0)", f"Eq({a}*sqrt({a * a}), {a * a})", f"Eq({a}*sqrt({S_(Q(a * a, 4))}), {S_(Q(a * a, 4))} + {c})"],
             fig=plane(x=G, y=Y, paths=curve(f, (0, G[1]), Y, 160)))


@Z.kind("multi-step", 4, [(0, 6), (1, 10), (2, 8)])
def _(i, N):
    t = sp.Symbol("t")
    rule, e = [(f"1 + {F(1, 't')}", 1 + 1 / t), (F("t", "1 + t"), t / (1 + t)), (F(1, "2 - t"), 1 / (2 - t))][i]
    if i == 0:
        fb = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        # after k steps: (F(k+1) x + F(k))/(F(k) x + F(k-1))
        num, den = (lambda k: pz(fb[k + 1], fb[k])), (lambda k: pz(fb[k], fb[k - 1]))
        ex = lambda k: (fb[k + 1] * X + fb[k]) / (fb[k] * X + fb[k - 1])
        pat = ("Алхам бүрт хуучин хүртвэр шинэ хуваарь болж, шинэ хүртвэр нь хуучин хүртвэр ба хуваарийн нийлбэр болно.", "At every step the old numerator becomes the new denominator, and the new numerator is the sum of the old numerator and denominator.")
    elif i == 1:
        num, den = (lambda k: "x"), (lambda k: f"1 + {k}x" if k > 1 else "1 + x")
        ex = lambda k: X / (1 + k * X)
        pat = ("Алхам бүрт хуваарьт $x$ нэмэгдэнэ.", "Every step adds $x$ to the denominator.")
    else:
        num = lambda k: "1" if k == 1 else f"{k} - {'' if k == 2 else k - 1}x"
        den = lambda k: f"{k + 1} - {'' if k == 1 else k}x"
        ex = lambda k: (k - (k - 1) * X) / (k + 1 - k * X)
        pat = ("Алхам бүрт хуучин хуваарь шинэ хүртвэр болж, хуваарийн хоёр тоо тус бүр нэгээр өснө.", "At every step the old denominator becomes the new numerator, and both numbers in the denominator grow by one.")
    v = X
    for k in range(1, N + 1):
        v = sp.cancel(e.subs(t, v))
        same(ex(k), v)
    s3 = ", ".join(f"${F(num(k), den(k))}$" for k in (1, 2, 3))
    ans = F(num(N), den(N))
    prev = str(e).replace("t", "((" + str(ex(N - 1)) + "))")
    return P(f"Эхлээд $x$ гэж бичнэ. Алхам бүрт сүүлд гарсан $t$ илэрхийллийг ${rule}$ илэрхийллээр сольж хялбарчилна. ${N}$ алхмын дараа гарах илэрхийллийг нэг бутархай болгон бичээрэй.",
             f"Start with $x$. At every step the last result $t$ is replaced by ${rule}$ and simplified. Write the expression after ${N}$ steps as one fraction.",
             f"${ans}$",
             [w(f"${F(num(N - 1), den(N - 1))}$", "off-by-one", "Нэг алхам дутуу байна.", "This is one step short."), w(f"${F(num(N + 1), den(N + 1))}$", "off-by-one", "Нэг алхам илүү хийжээ.", "This is one step too many."),
              w(f"${F(den(N), num(N))}$", "inverted-ratio", "Хүртвэр, хуваарийн байр солигджээ.", "The numerator and the denominator are swapped.")],
             (f"Эхний гурван алхмын үр дүн: {s3}. {pat[0]} Энэ зүй тогтлоор ${N}$ алхмын дараа ${ans}$ гарна.",
              f"The first three results: {s3}. {pat[1]} With this pattern the result after ${N}$ steps is ${ans}$."),
             ("Эхний гурван алхмыг хийгээд коэффициентүүдийг ажиглаарай.", "Do the first three steps and watch the coefficients."),
             [f"Eq(simplify({ex(N)} - ({prev})), 0)"])


@Z.kind("multi-step", 4, [(6,), (8,), (12,)])
def _(r):
    N = r * r
    ds = [d for d in range(1, N + 1) if N % d == 0]
    k = len(ds)
    s = sum(Q(d, d + r) for d in ds)
    assert s == Q(k, 2) and k % 2
    h = F(N, "d")
    fh = f"f\\left({h}\\right)"
    return P(f"$f(x) = {F('x', f'x + {r}')}$ байг. $d$ нь ${N}$ тооны натурал хуваагч. ${N}$ тооны бүх натурал хуваагчийн хувьд $f(d)$ утгыг олж нэмэхэд нийлбэр хэд гарах вэ?",
             f"Let $f(x) = {F('x', f'x + {r}')}$, and let $d$ be a natural divisor of ${N}$. The values $f(d)$ are added for all natural divisors of ${N}$. What is the sum?",
             n(s), [w(k, "pair-is-one", "Энэ бол хуваагчдын тоо. Нэг хуваагч биш, хос хуваагч $1$ өгнө.", "This is the number of divisors. It is a pair of divisors, not a single one, that gives $1$."),
                    w(Q(k - 1, 2), "middle-forgotten", f"$d = {r}$ хуваагч өөртэйгөө хослоно. Түүний $f({r}) = {F(1, 2)}$ утгыг орхижээ.", f"The divisor $d = {r}$ is paired with itself. Its value $f({r}) = {F(1, 2)}$ was left out."),
                    w(Q(k + 1, 2), "middle-counted-as-pair", f"$d = {r}$ хуваагчийг бүтэн хос гэж тоолжээ. $f({r}) = {F(1, 2)}$.", f"The divisor $d = {r}$ was counted as a full pair. $f({r}) = {F(1, 2)}$.")],
             (f"$d$ хуваагч бол ${h}$ ч хуваагч. ${fh} = {F(N, f'{N} + {r}d')} = {F(r, f'{r} + d')}$ тул $f(d) + {fh} = 1$. ${N}$ тоо ${k}$ хуваагчтай. Тэдгээр нь ${(k - 1) // 2}$ хос ба $d = {r}$ болно. Нийлбэр ${(k - 1) // 2} + {F(1, 2)} = {rat(s)}$.",
              f"If $d$ is a divisor, so is ${h}$. Since ${fh} = {F(N, f'{N} + {r}d')} = {F(r, f'{r} + d')}$, we have $f(d) + {fh} = 1$. The number ${N}$ has ${k}$ divisors: ${(k - 1) // 2}$ pairs and $d = {r}$. The sum is ${(k - 1) // 2} + {F(1, 2)} = {rat(s)}$."),
             (f"$d$ ба ${h}$ хуваагчийг хослуулж, хоёр утгыг нь нэмээрэй.", f"Pair the divisors $d$ and ${h}$ and add the two values."),
             [f"Eq({' + '.join(f'Rational({d},{d + r})' for d in ds)}, {S_(s)})"])


PARTS = [A, B, C, D, Ep, Fp, G_, H, Z]
