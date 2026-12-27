# -*- coding: utf-8 -*-
"""Integrated Math 3 · Modelling with Functions.

Skill: tell from what stays constant which family fits, build the model from few
facts, judge it by its residuals and say where it stops being true.
What goes wrong: differences are tested on unequal steps, the second difference
is taken for a, a residual gets the wrong sign, a small total is taken for a good
model, a formula is trusted outside its situation.
Can do it: rebuild a formula from differences, ratios, sums and symmetry, measure
a miss in several ways, and find the point where two models part.
"""
from itertools import product
from math import ceil, cos, log2, pi, radians, sin, sqrt

import sympy as sp

from bank_kit import P, Part, Q, S as S_, W, ang, big, circle, curve, dec, geo_fig, lin, plane, pt, rat, seg, sg, table

UNIT, PREFIX = "modelling-with-functions", "im3-mo"
TITLE = ("Функцээр загварчлах", "Modelling with Functions")
BLURB = ("Өгөгдөлд тохирох гэр бүл, цөөн мэдээллээс загвар зохиох, зөрөө, загварын хүчинтэй хязгаар.",
         "Finding the family that fits data, building a model from little information, residuals, and where a model stops working.")
MASTERY = {
    "skill": ("Юу тогтмол байгаагаар нь функцийн гэр бүлийг таньж, загварыг зохиож, зөрөөгөөр нь дүгнэнэ.",
              "Recognise the family from what stays constant, build the model and judge it by its residuals."),
    "mistakes": [
        ("$x$-ийн алхам тэнцүү биш байхад ялгавар, харьцааг шууд харьцуулах.", "Comparing differences or ratios when the steps in $x$ are not equal."),
        ("Хоёрдугаар эрэмбийн ялгаврыг $a$ гэж авах. Алхам $1$ үед тэр нь $2a$.", "Taking the second difference for $a$. For steps of $1$ it is $2a$."),
        ("Зөрөөг таамагласан утгаас бодитыг хасаж олох.", "Finding a residual as predicted minus actual."),
        ("Тэмдэгтэй зөрөөнүүдийн нийлбэр бага бол загвар сайн гэж үзэх.", "Calling a model good because its signed residuals add to little."),
        ("Илтгэгч загварт дундах утгыг арифметик дунджаар олох.", "Finding a middle value of an exponential model with the arithmetic mean."),
        ("Загварыг нөхцөлөөс нь гадуур, хязгааргүй ашиглах.", "Using a model without limits outside its situation."),
    ],
    "canDo": ("Ялгавар, харьцаа, нийлбэр, тэгш хэмээс томьёог сэргээж, алдааг хэд хэдэн аргаар хэмжиж, хоёр загвар хаана салахыг олно.",
              "Rebuild a formula from differences, ratios, sums and symmetry, measure errors in several ways and find where two models part."),
}


# --- helpers ----------------------------------------------------------------
def sx(v):
    if isinstance(v, str):
        return v
    v = sp.sympify(v)
    return rat(v) if v.is_Rational else sp.latex(v).replace(" ", "")


def n(v):
    return f"${sx(v)}$"


def d(v):
    return f"${dec(v)}$"


def w(v, tag, mn, en):
    return (v if isinstance(v, (str, tuple)) else n(v), tag, (mn, en))


def ls(xs):
    return ", ".join(f"${x}$" for x in xs)


def ord_(k):
    """дугаар / дүгээр, by the last word of the number."""
    return "дүгээр" if k % 10 in (1, 4, 9) else "дугаар"


ZERO = [(0, 0, None, True)]  # the level 0 in a figure whose x-axis stands at the bottom


def near(a, b):
    assert abs(float(a) - float(b)) < 1e-6, (float(a), float(b))


def quad(a, b, c, x="x"):
    """ax^2 + bx + c as printed."""
    t = {1: "", -1: "-"}.get(a, rat(a)) + f"{x}^2"
    if b:
        t += f" {'-' if b < 0 else '+'} " + ("" if abs(b) == 1 else rat(abs(Q(b)))) + x
    return t + (f" {sg(c)}" if c else "")


def expo(a, b):
    b = Q(b)
    return f"{rat(a)} \\cdot " + (f"{b.p}^x" if b.q == 1 else f"\\left({rat(b)}\\right)^x")


def rows(items, h1, h2):
    """A numbered table, the (mn, en) pair."""
    return tuple(table((h1[k], h2[k]), [(f"${i + 1}$", t[k] if isinstance(t, tuple) else t) for i, t in enumerate(items)]) for k in (0, 1))


def grid(heads, cols):
    """A table with one row per reading. heads: strings or (mn, en); cols: lists of values."""
    return tuple(table([h[k] if isinstance(h, tuple) else h for h in heads], [[c if isinstance(c, str) else f"${sx(c)}$" for c in r] for r in zip(*cols)]) for k in (0, 1))


NUM = ("Дугаар", "Number")
HOW = ("Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурвын нэгээр хариулаарай.",
       "How often is this true? Answer with one of these three: always, sometimes, never.")
ASN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
RES = ("Зөрөө нь бодит утгаас таамагласныг хассан ялгавар.", "A residual is the actual value minus the predicted one.")


def asn(st, ans, why, hint, wrongs, check):
    """st, why, hint: (mn, en). wrongs: feedback for the two other words."""
    oth = [a for a in ASN if a != ASN[ans]]
    return P(f"{HOW[0]} «{st[0]}»", f"{HOW[1]} “{st[1]}”", ASN[ans],
             [(oth[0], "asn", wrongs[0]), (oth[1], "asn", wrongs[1]),
              (("мэдэх боломжгүй", "cannot be known"), "asn", ("Гурван үгийн нэгээр хариулна. Томьёогоор нь шалгаж болно.", "Answer with one of the three words. It can be checked with formulas."))],
             why, hint, check)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Юу тогтмол үлддэг вэ?", "What stays constant?"),
         ("Тэнцүү алхамд шугаман функцийн ялгавар, илтгэгч функцийн харьцаа, квадрат функцийн хоёрдугаар эрэмбийн ялгавар тогтмол.", "For equal steps the differences of a linear function, the ratios of an exponential function and the second differences of a quadratic function are constant."),
         ("Юу тогтмол байгааг ажиглаж, функцийн гэр бүлийг таньж, утгыг нь олох.", "See what stays constant, recognise the family and find values."),
         ("Эхлээд $x$-ийн алхам тэнцүү эсэхийг шалгана. Дараа нь ялгавар, харьцаа, хоёрдугаар эрэмбийн ялгаврыг харна.", "First check that the steps in $x$ are equal. Then look at differences, ratios and second differences."))


@A.kind("figure", 2, [(1, 1, 3), (1, -2, 5), (-1, 6, 2)])
def _(a, b, c):
    f = lambda x: a * x * x + b * x + c
    D = [f(x + 1) - f(x) for x in range(6)]
    assert D == [2 * a * x + a + b for x in range(6)]
    y = (-2, 12) if a > 0 else (-6, 6)
    return P(f"$f$ квадрат функц, $f(0) = {c}$. Зурагт $x = 0, 1, 2, 3, 4, 5$ үеийн $f(x + 1) - f(x)$ ялгаврыг цэгээр тэмдэглэв. $f(x)$-ийн томьёог $f(x) = ax^2 + bx + c$ хэлбэрээр бичээрэй.",
             f"$f$ is a quadratic function with $f(0) = {c}$. The points in the figure show the difference $f(x + 1) - f(x)$ for $x = 0, 1, 2, 3, 4, 5$. Write the formula of $f(x)$ in the form $f(x) = ax^2 + bx + c$.",
             f"$f(x) = {quad(a, b, c)}$",
             [w(f"$f(x) = {quad(2 * a, b, c)}$", "second-difference-for-a", "Цэгүүд нэг алхамд өөрчлөгдөх хэмжээ нь $a$ биш, $2a$.", "The points change by $2a$, not by $a$, in one step."),
              w(f"$f(x) = {quad(a, a + b, c)}$", "first-difference-for-b", "Эхний ялгавар $f(1) - f(0)$ нь $b$ биш, $a + b$.", "The first difference $f(1) - f(0)$ is $a + b$, not $b$."),
              w(f"$f(x) = {lin(2 * a, a + b)}$", "differences-for-f", "Энэ бол ялгаврын томьёо. $f$ өөрөө квадрат функц.", "That is the formula of the differences. $f$ itself is quadratic.")],
             (f"Ялгаврууд {ls(D)}. Нэг алхамд ${2 * a}$ нэгжээр өөрчлөгдөх тул $2a = {2 * a}$, $a = {a}$. $f(1) - f(0) = a + b = {D[0]}$ тул $b = {b}$. $c = f(0) = {c}$.",
              f"The differences are {ls(D)}. They change by ${2 * a}$ each step, so $2a = {2 * a}$ and $a = {a}$. $f(1) - f(0) = a + b = {D[0]}$, so $b = {b}$. $c = f(0) = {c}$."),
             ("Цэгүүд нэг алхамд хэдээр өөрчлөгдөж байна вэ? Энэ нь хоёрдугаар эрэмбийн ялгавар.", "By how much do the points change in one step? That is the second difference."),
             [f"Eq(({a})*(x+1)**2 + ({b})*(x+1) - ({a})*x**2 - ({b})*x - (2*({a})*x + {D[0]}), 0)".replace("x", "7")],
             fig=plane(x=(0, 6), y=y, xStep=1, yStep=2, data=True, lines=ZERO, points=[(i, v) for i, v in enumerate(D)]))


RAT = {
    "x": ("5x", lambda x: (x + 1) / x), "x2": ("3x^2", lambda x: ((x + 1) / x) ** 2), "x3": ("4x^3", lambda x: ((x + 1) / x) ** 3),
    "inv": ("\\frac{60}{x}", lambda x: x / (x + 1)), "e2": ("7 \\cdot 2^x", lambda x: 2.0), "e3": ("2 \\cdot 3^x", lambda x: 3.0),
}


@A.kind("figure", 2, [(("x", "x2", "e3"), "BCA"), (("inv", "e2", "x2"), "CAB"), (("e3", "x3", "x"), "BAC")])
def _(fs, L):
    # letters: L[i] is the letter of the ratio graph of function i
    top = 8 if "x3" in fs else 4
    gx, gy = (0, 7), (0, top)
    q1 = {L[i]: RAT[f][1](1) for i, f in enumerate(fs)}
    assert len(set(q1.values())) == 3
    real = {"x": lambda x: 5 * x, "x2": lambda x: 3 * x * x, "x3": lambda x: 4 * x ** 3, "inv": lambda x: 60 / x, "e2": lambda x: 7 * 2 ** x, "e3": lambda x: 2 * 3 ** x}
    for f in fs:
        for x in (1, 1.5, 2, 5):
            near(real[f](x + 1) / real[f](x), RAT[f][1](x))
    e = next(i for i, f in enumerate(fs) if f[0] == "e")
    o = [i for i in range(3) if i != e]
    ans = f"$({L[0]},\\ {L[1]},\\ {L[2]})$"
    sw = lambda i, j: "$(" + ",\\ ".join(L[{i: j, j: i}.get(t, t)] for t in range(3)) + ")$"
    paths = [c for f in fs for c in curve(RAT[f][1], (1, 7), gy, 60)]
    return P(f"$y = {RAT[fs[0]][0]}$, $y = {RAT[fs[1]][0]}$, $y = {RAT[fs[2]][0]}$ гурван функц өгөгдөв. Функц бүрд $x + 1$ үеийн утгыг $x$ үеийн утгад хуваасан харьцааг олж, $x \\ge 1$ үед графикийг нь зурав. Зурагт график бүрийн эхлэлийг $A$, $B$, $C$ үсгээр тэмдэглэжээ. Функцүүдийг өгсөн дарааллаар нь харгалзах үсгүүдийг $(P,\\ Q,\\ R)$ хэлбэрээр бичээрэй.",
             f"Take the three functions $y = {RAT[fs[0]][0]}$, $y = {RAT[fs[1]][0]}$ and $y = {RAT[fs[2]][0]}$. For each one the value at $x + 1$ was divided by the value at $x$, and the graph of this ratio was drawn for $x \\ge 1$. In the figure the start of each graph is marked $A$, $B$ or $C$. Write the letters in the order in which the functions are given, in the form $(P,\\ Q,\\ R)$.",
             ans,
             [w(sw(e, o[0]), "exponential-not-constant", "Илтгэгч функцийн харьцаа бүх $x$-д ижил. Хэвтээ графикийг хараарай.", "The ratio of an exponential function is the same for every $x$. Look for the horizontal graph."),
              w(sw(e, o[1]), "exponential-not-constant", "Хэвтээ биш график илтгэгч функцэд харгалзахгүй.", "A graph that is not horizontal cannot belong to the exponential function."),
              w(sw(*o), "check-at-one", "Илтгэгч функц зөв. Үлдсэн хоёрын харьцааг $x = 1$ үед бодоод шалгаарай.", "The exponential function is right. Work out the ratio of the other two at $x = 1$.")],
             (f"$x = 1$ үед харьцаанууд өгсөн дарааллаараа " + ", ".join(f"${rat(Q(RAT[f][1](1)).limit_denominator(100))}$" for f in fs) + f" байна. Үржүүлэгч тоо хураагдах тул харьцаанд нөлөөлөхгүй. Илтгэгч функцийн харьцаа тогтмол, бусдынх $1$ рүү ойртоно. Иймд {ans}.",
              f"At $x = 1$ the ratios are, in the given order, " + ", ".join(f"${rat(Q(RAT[f][1](1)).limit_denominator(100))}$" for f in fs) + f". The number in front cancels and has no effect. The ratio of the exponential function is constant, the others approach $1$. So {ans}."),
             ("$x = 1$ үед функц бүрийн $x = 2$ ба $x = 1$ үеийн утгын харьцааг бодоорой.", "For each function work out the value at $x = 2$ divided by the value at $x = 1$."),
             [f"Eq({Q(RAT[f][1](1)).limit_denominator(100)}, {Q(real[f](2) / real[f](1)).limit_denominator(100)})" for f in fs],
             fig=plane(x=gx, y=gy, paths=paths, points=[(1, v_, k) for k, v_ in sorted(q1.items())]))


@A.kind("multi-step", 2, [(2, 4, 5, 6, 64, Q(5, 2)), (1, 9, 7, 10, 27, Q(3, 2)), (1, 8, 4, 12, 16, Q(4, 3))])
def _(x0, r, y0, s, X, t):
    xs, ys = [x0 * r ** i for i in range(4)], [y0 + s * i for i in range(4)]
    near(x0 * float(r) ** float(t), X)
    ans = y0 + s * t
    i = int(t)
    lo, hi = xs[i], xs[i + 1]
    line = ys[i] + Q(s) * (X - lo) / (hi - lo)
    return P(f"Өгөгдөлд логарифм функц яг таарна: $x$ тогтмол дахин өсөх бүрд $y$ тогтмол хэмжээгээр нэмэгдэнэ. $x = {X}$ үеийн $y$-г олоорой.{table(('$x$', '$y$'), [(n(a), n(b)) for a, b in zip(xs, ys)])}",
             f"A logarithmic function fits the data exactly: each time $x$ is multiplied by the same number, $y$ grows by the same amount. Find $y$ at $x = {X}$.{table(('$x$', '$y$'), [(n(a), n(b)) for a, b in zip(xs, ys)])}",
             n(ans),
             [w(line, "linear-interpolation", f"${lo}$ ба {W(hi, 'gen')} хооронд шулуун татжээ. Энд тэнцүү нэмэгдэл биш, тэнцүү үржүүлэгч чухал.", f"A straight line was used between ${lo}$ and ${hi}$. Here equal factors matter, not equal steps."),
              w(ys[i + 1], "whole-step", f"$x = {X}$ хүрэхэд бүтэн алхам хийгдэхгүй.", f"The step to ${X}$ is not a whole one."),
              w(ys[i] + Q(s, r), "step-divided", f"{W(s, 'acc')} {W(r, 'dat')} хуваажээ. ${r}$ нь үржүүлэгч болохоос тэнцүү хэсгийн тоо биш.", f"${s}$ was divided by ${r}$. But ${r}$ is a factor, not a number of equal parts.")],
             (f"$x$ нь ${r}$ дахин өсөхөд $y$ нь {W(s, 'ins')} нэмэгдэнэ. ${X} = {x0} \\cdot {r}^{{{rat(t)}}}$ тул ${rat(t)}$ алхам хийнэ. $y = {y0} + {rat(t)} \\cdot {s} = {rat(ans)}$.",
              f"When $x$ is multiplied by ${r}$, $y$ grows by ${s}$. ${X} = {x0} \\cdot {r}^{{{rat(t)}}}$, which is ${rat(t)}$ steps. $y = {y0} + {rat(t)} \\cdot {s} = {rat(ans)}$."),
             (f"${X}$-ийг ${x0}$ ба ${r}$-ийн зэргээр бичээрэй. Илтгэгч нь бутархай байж болно.".replace(f"${r}$-ийн", W(r, "gen")).replace(f"${X}$-ийг", W(X, "acc")), f"Write ${X}$ with ${x0}$ and a power of ${r}$. The exponent may be a fraction."),
             [f"Eq({x0}*{r}**Rational({t.p},{t.q}), {X})", f"Eq({y0} + {s}*Rational({t.p},{t.q}), Rational({Q(ans).p},{Q(ans).q}))"])


@A.kind("multi-step", 2, [((2, 3, 4), 2, 3, "SVE"), ((1, 2, 3), 3, 2, "VES"), ((1, 1, 4), 2, 5, "ESV")])
def _(b, k2, k3, order):
    q = lambda t: {"E": 4 * sum(b) * t, "S": 2 * (b[0] * b[1] + b[1] * b[2] + b[0] * b[2]) * t * t, "V": b[0] * b[1] * b[2] * t ** 3}
    one, two_, three = q(1), q(k2), q(k3)
    t = grid((("Хайрцаг", "Box"), "$P$", "$Q$", "$R$"), [["$1$", "$2$"]] + [[one[c], two_[c]] for c in order])
    nm = dict(zip(order, "PQR"))
    return P(f"Гурван тэгш өнцөгт параллелепипед хайрцаг хоорондоо төсөөтэй. $P$, $Q$, $R$ нь бүх ирмэгийн уртын нийлбэр (см), гадаргуугийн талбай (см²), эзлэхүүн (см³) гурав боловч аль нь аль болох нь мэдэгдэхгүй.{t[0]}Гурав дахь хайрцгийн бүх ирмэгийн уртын нийлбэр ${three['E']}$ см. Түүний эзлэхүүнийг олоорой.",
             f"Three rectangular boxes are similar to each other. $P$, $Q$ and $R$ are the total length of the edges (cm), the surface area (cm²) and the volume (cm³), but it is not known which is which.{t[1]}The total length of the edges of the third box is ${three['E']}$ cm. Find its volume.",
             (f"${three['V']}$ см³", f"${three['V']}$ cm³"),
             [w((f"${three['S']}$ см³", f"${three['S']}$ cm³"), "surface-for-volume", f"Энэ бол гурав дахь хайрцгийн гадаргуугийн талбай. ${k2}$ дахин томроход ${k2}^2$ дахин өсөх нь талбай.", f"That is the surface area of the third box. What grows ${k2}^2$ times when the size grows ${k2}$ times is an area."),
              w((f"${one['V'] * k3 ** 2}$ см³", f"${one['V'] * k3 ** 2}$ cm³"), "square-for-cube", f"Эзлэхүүнийг томрох коэффициентын квадратаар үржүүлжээ: ${k3}^2$. Эзлэхүүн уртын кубээр өснө.", f"The volume was multiplied by ${k3}^2$. A volume grows with the cube of the length."),
              w((f"${one['V'] * k3}$ см³", f"${one['V'] * k3}$ cm³"), "linear-for-cube", f"Эзлэхүүнийг {W(k3, 'ins')} л үржүүлжээ.", f"The volume was multiplied by ${k3}$ only.")],
             (f"$2$ дугаар хайрцагт ${nm['E']}$ нь ${k2}$, ${nm['S']}$ нь ${k2 ** 2}$, ${nm['V']}$ нь ${k2 ** 3}$ дахин өссөн. Иймд ${nm['E']}$ нь урт, ${nm['S']}$ нь талбай, ${nm['V']}$ нь эзлэхүүн. Гурав дахь хайрцаг ${three['E']} \\div {one['E']} = {k3}$ дахин том. Эзлэхүүн ${one['V']} \\cdot {k3}^3 = {three['V']}$ см³.",
              f"In box $2$ the quantity ${nm['E']}$ grew ${k2}$ times, ${nm['S']}$ grew ${k2 ** 2}$ times and ${nm['V']}$ grew ${k2 ** 3}$ times. So ${nm['E']}$ is the length, ${nm['S']}$ the area and ${nm['V']}$ the volume. The third box is ${three['E']} \\div {one['E']} = {k3}$ times as large. Its volume is ${one['V']} \\cdot {k3}^3 = {three['V']}$ cm³."),
             ("$P$, $Q$, $R$ тус бүр хэд дахин өссөнийг олоорой. Урт, талбай, эзлэхүүн өөр өөр зэргээр өснө.", "Find how many times each of $P$, $Q$, $R$ grew. Length, area and volume grow with different powers."),
             [f"Eq({b[0] * k3}*{b[1] * k3}*{b[2] * k3}, {three['V']})", f"Eq(4*{sum(b)}*{k3}, {three['E']})"])


@A.kind("reverse", 2, [(2, 5, 4, 10), (3, 1, 2, 8), (1, 20, 12, 12)])
def _(e, y0, y1, X):
    v = [y0, y1]
    while len(v) <= X:
        v.append(2 * v[-1] - v[-2] + 2 * e)
    assert all(Q(v[i - 1] + v[i + 1], 2) - v[i] == e for i in range(1, X))
    g = lambda a: a * X * X + (y1 - y0 - a) * X + y0
    ans = g(e)
    assert ans == v[X]
    return P(f"Бүхэл $x$ бүрд $f(x)$ нь $f(x - 1)$, $f(x + 1)$ хоёрын арифметик дунджаас яг {W(e, 'ins')} бага. $f(0) = {y0}$, $f(1) = {y1}$. $f({X})$ утгыг олоорой.",
             f"For every whole number $x$ the value $f(x)$ is exactly ${e}$ less than the mean of $f(x - 1)$ and $f(x + 1)$. $f(0) = {y0}$ and $f(1) = {y1}$. Find $f({X})$.",
             n(ans),
             [w(y0 + (y1 - y0) * X, "linear", "Утга хөршүүдийнхээ дундажтай тэнцүү байсан бол ингэж бодно.", "This would be right if each value were equal to the mean of its neighbours."),
              w(g(Q(e, 2)), "half-the-second-difference", f"Хоёрдугаар эрэмбийн ялгаврыг ${e}$ гэж авчээ. Хөршүүдийн нийлбэрийг $2f(x)$-тэй харьцуулаарай.", f"The second difference was taken as ${e}$. Compare the sum of the neighbours with $2f(x)$."),
              w(g(2 * e), "second-difference-for-a", f"$a = {2 * e}$ гэж авчээ. ${2 * e}$ бол хоёрдугаар эрэмбийн ялгавар.", f"This takes $a = {2 * e}$. But ${2 * e}$ is the second difference.")],
             (f"$f(x - 1) + f(x + 1) - 2f(x) = {2 * e}$ тул хоёрдугаар эрэмбийн ялгавар тогтмол, функц квадрат, $a = {e}$. $f(1) - f(0) = a + b = {y1 - y0}$ тул $b = {y1 - y0 - e}$. $f(x) = {quad(e, y1 - y0 - e, y0)}$, $f({X}) = {ans}$.",
              f"$f(x - 1) + f(x + 1) - 2f(x) = {2 * e}$, so the second difference is constant, the function is quadratic and $a = {e}$. $f(1) - f(0) = a + b = {y1 - y0}$, so $b = {y1 - y0 - e}$. $f(x) = {quad(e, y1 - y0 - e, y0)}$ and $f({X}) = {ans}$."),
             ("Нөхцөлийг $f(x - 1) + f(x + 1) - 2f(x)$ илэрхийллээр бичээрэй. Энэ нь ямар ялгавар вэ?", "Write the condition with $f(x - 1) + f(x + 1) - 2f(x)$. What kind of difference is this?"),
             [f"Eq({e}*{X}**2 + ({y1 - y0 - e})*{X} + {y0}, {ans})"])


@A.kind("explain", 2, [0, 1, 2])
def _(i):
    u, v, s, t, x, a, b = sp.symbols("u v s t x a b")
    D2 = lambda f: sp.expand(f.subs(x, x + 2) - 2 * f.subs(x, x + 1) + f)
    assert D2((u * x + v) ** 2) == 2 * u ** 2 and D2((u * x + v) * (s * x + t)) == 2 * u * s
    if i == 0:
        return asn(("Хүснэгтэд $x$-ийн алхам тэнцүү, шугаман функцийн утгууд байна. $y$ бүрийг квадрат зэрэгт дэвшүүлбэл шинэ хүснэгтийн хоёрдугаар эрэмбийн ялгавар тогтмол байна.",
                    "A table has equal steps in $x$ and holds values of a linear function. If every $y$ is squared, the second differences of the new table are constant."), 0,
                   ("Шугаман функц $y = px + q$ гэе. Квадрат нь $p^2x^2 + 2pqx + q^2$ буюу зэрэг нь хоёроос хэтрэхгүй олон гишүүнт. Түүний хоёрдугаар эрэмбийн ялгавар ямар ч $p$, $q$-д тогтмол.",
                    "Let the linear function be $y = px + q$. Its square is $p^2x^2 + 2pqx + q^2$, a polynomial of degree at most two. Its second differences are constant for any $p$ and $q$."),
                   ("Шугаман функцийг үсгээр бичээд квадрат зэрэгт дэвшүүлээрэй.", "Write a linear function with letters and square it."),
                   [("Эсрэг жишээ хайвал олдохгүй: ямар ч шугаман функцийн квадрат $x^2$, $x$, тогтмол тоогоор бичигдэнэ.", "No counterexample exists: the square of any linear function is written with $x^2$, $x$ and a constant."),
                    ("$y = x$ дээр шалгаарай. Утгууд нь $x^2$ болно.", "Test $y = x$. The values become $x^2$.")], ["Eq(16 - 2*9 + 4, 9 - 2*4 + 1)"])
    if i == 1:
        return asn(("Тогтмол биш хоёр шугаман функцийг үржүүлэхэд гарсан функцийн дараалсан гишүүдийн ялгавар тэнцүү алхамд тогтмол байна.",
                    "Two linear functions, neither of them constant, are multiplied. For equal steps the first differences of the product are constant."), 2,
                   ("$(px + q)(sx + t)$-д $x^2$-ийн коэффициент $ps$. $p \\ne 0$, $s \\ne 0$ тул тэр тэг биш. Үржвэр квадрат функц, дараалсан гишүүдийн ялгавар нь өөрчлөгдсөөр байна.",
                    "In $(px + q)(sx + t)$ the coefficient of $x^2$ is $ps$. Since $p \\ne 0$ and $s \\ne 0$, it is not zero. The product is quadratic and its first differences keep changing."),
                   ("Үржвэрийн $x^2$-ийн коэффициент тэг байж чадах уу?", "Can the coefficient of $x^2$ in the product be zero?"),
                   [("$x$ ба $x + 1$ хоёрын үржвэр дээр шалгаарай: $0, 2, 6, 12$.", "Test it with the product of $x$ and $x + 1$: $0, 2, 6, 12$."),
                    ("$x^2$-ийн коэффициент хоёр налалтын үржвэр. Налалтууд тэг биш гэж өгсөн.", "The coefficient of $x^2$ is the product of the two slopes, and these are given as not zero.")], ["Ne(2 - 0, 6 - 2)"])
    same = [Q(3 * 2 ** k + 5 * 2 ** k) / (3 * 2 ** (k - 1) + 5 * 2 ** (k - 1)) for k in (1, 2, 3)]
    other = [Q(2 ** k + 3 ** k) / (2 ** (k - 1) + 3 ** (k - 1)) for k in (1, 2, 3)]
    assert len(set(same)) == 1 and len(set(other)) == 3
    return asn(("$y = a \\cdot b^x$ хэлбэрийн, эерэг утгатай хоёр илтгэгч функцийг нэмэхэд гарсан функцийн тэнцүү алхам дахь харьцаа тогтмол байна.",
                "Two exponential functions of the form $y = a \\cdot b^x$ with positive values are added. For equal steps the ratios of the sum are constant."), 1,
               ("Суурь нь ижил бол $a \\cdot b^x + c \\cdot b^x = (a + c) \\cdot b^x$, харьцаа тогтмол. Суурь нь өөр бол тогтмол биш. Жишээлбэл $2^x + 3^x$-ийн утгууд $2$, $5$, $13$, харьцаа нь тэнцүү биш.",
                "With equal bases $a \\cdot b^x + c \\cdot b^x = (a + c) \\cdot b^x$, and the ratio is constant. With different bases it is not. For example $2^x + 3^x$ has the values $2$, $5$, $13$, and the ratios are not equal."),
               ("Суурь нь ижил хоёр функц, суурь нь өөр хоёр функц дээр тус тусад нь шалгаарай.", "Test two functions with the same base, and two with different bases."),
               [("$2^x + 3^x$-ийн эхний гурван утгыг бодоорой.", "Work out the first three values of $2^x + 3^x$."),
                ("Суурь нь ижил хоёр функцийг нэмж үзээрэй.", "Try adding two functions with the same base.")], ["Ne(Rational(5,2), Rational(13,5))"])


@A.kind("find-the-mistake", 2, [(1, 1, 2, 3, 3), (2, -3, 5, 2, -4), (-1, 10, 0, 4, 3)])
def _(a, b, c, p, e):
    t = [a * x * x + b * x + c for x in range(7)]
    bad = t[:]
    bad[p] += e
    d2 = lambda v: [v[i] - 2 * v[i + 1] + v[i + 2] for i in range(5)]
    # exactly one entry can be changed so that all second differences agree
    fits = []
    for i in range(7):
        for v in range(-100, 101):
            u = bad[:i] + [v] + bad[i + 1:]
            if len(set(d2(u))) == 1:
                fits.append((i, v))
    assert fits == [(p, t[p])], fits
    return P(f"Хүснэгтийг квадрат функцээр бөглөсөн боловч $y$-ийн нэг утгыг буруу бичжээ. Тэр утгын оронд ямар тоо байх ёстой вэ?{table(('$x$', '$y$'), [(n(i), n(v)) for i, v in enumerate(bad)])}",
             f"The table was filled in with a quadratic function, but one value of $y$ was written wrongly. What number should stand in its place?{table(('$x$', '$y$'), [(n(i), n(v)) for i, v in enumerate(bad)])}",
             n(t[p]),
             [w(bad[p], "wrong-entry", "Энэ бол буруу бичсэн утга өөрөө.", "That is the wrong value itself."),
              w(Q(t[p - 1] + t[p + 1], 2), "mean-of-neighbours", "Хоёр хөршийнх нь дунджийг авчээ. Ингэвэл тэр хэсэгт функц шугаман болно.", "The mean of the two neighbours was taken. That would make the function linear there."),
              w(bad[p] + e, "wrong-direction", "Засварыг эсрэг зүгт хийжээ. Хоёрдугаар эрэмбийн ялгаврыг дахин шалгаарай.", "The correction went the wrong way. Check the second differences again.")],
             (f"Хоёрдугаар эрэмбийн ялгаврууд {ls(d2(bad))}. Зөв хүснэгтэд бүгд ${2 * a}$ байна. Дараалсан гурван ялгавар эвдэрсэн тул $x = {p}$ үеийн утга буруу. Түүнийг ${t[p]}$ болговол бүх хоёрдугаар эрэмбийн ялгавар ${2 * a}$ болно.",
              f"The second differences are {ls(d2(bad))}. In the right table all of them are ${2 * a}$. The three next to each other that are spoiled show that the value at $x = {p}$ is wrong. With ${t[p]}$ there, all second differences are ${2 * a}$."),
             ("Хоёрдугаар эрэмбийн ялгаврыг бичээрэй. Нэг буруу утга гурван ялгаврыг эвдэнэ, дундах нь хамгийн их эвдэрнэ.", "Write the second differences. One wrong value spoils three of them, and the middle one most."),
             [f"Eq({a}*{p}**2 + ({b})*{p} + {c}, {t[p]})", f"Eq({t[p - 1]} - 2*({t[p]}) + {t[p + 1]}, {2 * a})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Ижил эхэлсэн загварууд", "Models that start out alike"),
         ("Хэд хэдэн гэр бүлийн функц цөөн хэдэн цэгт зэрэг таарч, дараа нь салж болно.", "Functions of several families can fit the same few points and part afterwards."),
         ("Ижил цэгүүдийг дайрах загваруудыг харьцуулж, хаана, хэдээр салахыг олох.", "Compare models through the same points and find where and by how much they part."),
         ("Загвар бүрийн томьёог бичээд, өөр нэг $x$ дээрх утгуудыг харьцуулна.", "Write the formula of each model and compare their values at another $x$."))


@B.kind("reverse", 2, [(13, 12), (10, 8), (25, 20)])
def _(m, g):
    s = [(a, 2 * m - a) for a in range(1, m) if a * (2 * m - a) == g * g]
    assert len(s) == 1
    lo, hi = s[0]
    return P(f"Шугаман загвар ба илтгэгч загвар $x = 0$ үед ижил эерэг утгатай, $x = 6$ үед бас ижил, илүү их утгатай. $x = 3$ үед шугаман загвар ${m}$, илтгэгч загвар ${g}$ гэсэн утга өгнө. $x = 6$ үеийн утгыг олоорой.",
             f"A linear and an exponential model have the same positive value at $x = 0$. At $x = 6$ their values are equal again, and larger. At $x = 3$ the linear model gives ${m}$ and the exponential model gives ${g}$. Find the value at $x = 6$.",
             n(hi),
             [w(lo, "other-end", "Энэ бол $x = 0$ үеийн утга.", "That is the value at $x = 0$."),
              w(2 * m - g, "linear-step", f"${m}$ дээр ${m} - {g}$ ялгаврыг нэмжээ. Дундах хоёр утгын ялгавар нэг загварын алхам биш.", f"The difference ${m} - {g}$ was added to ${m}$. The gap between the two middle values is not a step of one model."),
              w(m + g, "sum-of-means", "Хоёр дундах утгыг нэмжээ. Төгсгөлийн утгуудын нийлбэр ба үржвэрийг тусад нь бичээрэй.", "The two middle values were added. Write the sum and the product of the end values separately.")],
             (f"Захын утгуудыг $p$, $q$ гэе. Шугаман загварт дундах утга арифметик дундаж: $p + q = {2 * m}$. Илтгэгч загварт $p$, ${g}$, $q$ геометр прогресс: $pq = {g * g}$. Эндээс ${lo}$ ба ${hi}$. Их нь $x = 6$ үеийнх: ${hi}$.",
              f"Let the end values be $p$ and $q$. In the linear model the middle value is the arithmetic mean: $p + q = {2 * m}$. In the exponential model $p$, ${g}$, $q$ form a geometric sequence: $pq = {g * g}$. This gives ${lo}$ and ${hi}$. The larger one is at $x = 6$: ${hi}$."),
             ("Дундах утга нь захын хоёр утгатай шугаман загварт яаж, илтгэгч загварт яаж холбогдох вэ?", "How is the middle value tied to the two end values in a linear model, and how in an exponential one?"),
             [f"Eq({lo} + {hi}, 2*{m})", f"Eq({lo}*{hi}, {g}**2)"])


@B.kind("compare", 2, [((1, 6), (2, 12), 4, 46), ((0, 4), (2, 16), 4, 49), ((0, 80), (2, 20), 3, 13)])
def _(p, q, X, act):
    (x1, y1), (x2, y2) = p, q
    m = Q(y2 - y1, x2 - x1)
    L = y1 + m * (X - x1)
    b = Q(y2, y1) if x2 - x1 == 1 else sp.sqrt(Q(y2, y1))
    a = y1 / b ** x1
    EX = a * b ** X
    c2 = Q(y2 - y1, x2 ** 2 - x1 ** 2)
    c0 = y1 - c2 * x1 ** 2
    QU = c2 * X * X + c0
    vals = [L, EX, QU]
    r = [act - v for v in vals]
    i = min(range(3), key=lambda j: abs(r[j]))
    assert sorted(map(abs, r))[1] > abs(r[i])
    ans = r[i]
    fm = [lin(m, y1 - m * x1), expo(a, b), quad(c2, 0, c0)]
    nm = [("шугаман", "linear"), ("илтгэгч", "exponential"), ("квадрат", "quadratic")]
    ot = [j for j in range(3) if j != i]
    return P(f"Гурван загвар ${pt(*p)}$ ба ${pt(*q)}$ хэмжилтэд яг таарна: шугаман, $y = a \\cdot b^x$ хэлбэрийн илтгэгч, $y = ax^2 + c$ хэлбэрийн квадрат. $x = {X}$ үед хэмжихэд $y = {act}$ гарчээ. Энэ гурав дахь хэмжилтэд хамгийн ойр таамагласан загварын зөрөөг тэмдэгтэй нь олоорой. {RES[0]}",
             f"Three models fit the readings ${pt(*p)}$ and ${pt(*q)}$ exactly: a linear one, an exponential one of the form $y = a \\cdot b^x$ and a quadratic one of the form $y = ax^2 + c$. A third reading at $x = {X}$ gave $y = {act}$. Find the residual, with its sign, of the model that came closest to this third reading. {RES[1]}",
             n(ans),
             [w(-ans, "residual-sign", "Тэмдэг эсрэг байна: таамагласан утгаас бодитыг хасжээ.", "The sign is reversed: the actual value was subtracted from the prediction."),
              *[w(r[j], "farther-model", f"Энэ бол {nm[j][0]} загварын зөрөө. Түүнээс ойр таамагласан загвар бий.", f"That is the residual of the {nm[j][1]} model. Another model came closer.") for j in ot]],
             (f"Шугаман: $y = {fm[0]}$, $x = {X}$ үед ${rat(L)}$. Илтгэгч: $y = {fm[1]}$, ${rat(EX)}$. Квадрат: $y = {fm[2]}$, ${rat(QU)}$. ${act}$-д хамгийн ойр нь {nm[i][0]} загвар. Зөрөө ${act} - {rat(vals[i])} = {rat(ans)}$.".replace(f"${act}$-д", W(act, "dat")),
              f"Linear: $y = {fm[0]}$, at $x = {X}$ it gives ${rat(L)}$. Exponential: $y = {fm[1]}$, ${rat(EX)}$. Quadratic: $y = {fm[2]}$, ${rat(QU)}$. The {nm[i][1]} model is closest to ${act}$. Its residual is ${act} - {rat(vals[i])} = {rat(ans)}$."),
             (f"Гурван загварын томьёог олоод, $x = {X}$ үеийн утгыг нь бодоорой.", f"Find the formulas of the three models and their values at $x = {X}$."),
             [f"Eq({act} - ({rat(vals[i])}), {rat(ans)})" if i != 1 else f"Eq({act} - Rational({Q(a).p},{Q(a).q})*Rational({Q(b).p},{Q(b).q})**{X}, {ans})"])


@B.kind("figure", 3, [(2, 8, 48), (3, 12, 108), (1, 9, 18)])
def _(p, q, a):
    m = Q(a, p * q)
    b = m * (p + q)
    line, hyp = lambda x: b - m * x, lambda x: Q(a) / x
    assert all(line(x) == hyp(x) for x in (p, q))
    ans = int(sqrt(p * q))
    gap = lambda x: line(x) - hyp(x)
    assert ans ** 2 == p * q
    assert all(gap(x) < gap(ans) for x in (p + Q(i * (q - p), 200) for i in range(201)) if x != ans)
    top = int(hyp(p))
    gy = {24: (0, 28), 36: (0, 40), 18: (0, 20)}[top]
    return P("$y = \\frac{a}{x}$ загвар ба шугаман загвар хоёулаа зурагт өгсөн $P$, $Q$ цэгүүдийг дайрна. Энэ хоёр цэгийн хооронд, ижил $x$ дээр хоёр загварын утгын ялгавар хамгийн их байх $x$-ийг олоорой.",
             "A model $y = \\frac{a}{x}$ and a linear model both pass through the points $P$ and $Q$ of the figure. Find the $x$ between these two points at which the difference of the two values, taken at the same $x$, is greatest.",
             n(ans),
             [w(Q(p + q, 2), "midpoint", "$P$, $Q$ хоёрын яг дундах $x$-ийг авчээ. $y = \\frac{a}{x}$ график тэнд байгаа босоо шулууны хувьд тэгш хэмтэй биш.", "The $x$ halfway between $P$ and $Q$ was taken. The graph of $y = \\frac{a}{x}$ is not symmetric about the vertical line there."),
              w(gap(ans), "gap-itself", "Энэ бол хамгийн их ялгавар өөрөө. Түүнийг өгөх $x$-ийг асуусан.", "That is the greatest difference itself. The question asks for the $x$ that gives it."),
              w(hyp(ans), "value-of-model", "Энэ бол тэр $x$ дээрх $y = \\frac{a}{x}$ загварын утга.", "That is the value of the model $y = \\frac{a}{x}$ at this $x$.")],
             (f"$P$ цэгээс $a = {a}$, хоёр цэгээс шугаман загвар $y = {lin(-m, b)}$. Ялгавар ${rat(b)} - {rat(m)}x - \\frac{{{a}}}{{x}} = {rat(b)} - {rat(m)}\\left(x + \\frac{{{p * q}}}{{x}}\\right)$. $x + \\frac{{{p * q}}}{{x}} - {2 * ans} = \\frac{{(x - {ans})^2}}{{x}} \\ge 0$ тул хаалт доторх нийлбэр $x = {ans}$ үед хамгийн бага, ялгавар хамгийн их болно.",
              f"The point $P$ gives $a = {a}$, and the two points give the linear model $y = {lin(-m, b)}$. The difference is ${rat(b)} - {rat(m)}x - \\frac{{{a}}}{{x}} = {rat(b)} - {rat(m)}\\left(x + \\frac{{{p * q}}}{{x}}\\right)$. Since $x + \\frac{{{p * q}}}{{x}} - {2 * ans} = \\frac{{(x - {ans})^2}}{{x}} \\ge 0$, the sum in the brackets is least at $x = {ans}$, and there the difference is greatest."),
             ("Ялгаврын томьёог бичээд, $x$ агуулсан хоёр гишүүнээс нийтлэг үржүүлэгч гаргаарай. Үлдсэн нийлбэр хэзээ хамгийн бага вэ?", "Write the formula of the difference and take a common factor out of the two terms with $x$. When is the sum that is left least?"),
             [f"Eq({b} - {m}*{p}, Rational({a},{p}))", f"Eq({b} - {m}*{q}, Rational({a},{q}))", f"Eq({ans}**2, {p * q})"],
             fig=plane(x=(0, q + 2), y=gy, xStep=1 if q < 12 else 2, yStep=2 if top < 24 else 4, data=True, points=[(p, top, "P"), (q, int(hyp(q)), "Q")]))


@B.kind("modelling", 2, [(4, 2, 9), (3, 2, 20), (2, 3, 5)])
def _(a, b, e):
    gap = lambda x: a * b ** x - (a + a * (b - 1) * x)
    first = lambda c: next(x for x in range(1, 30) if gap(x) > c)
    ans, slip = first(2 * e), first(e)
    assert slip < ans and gap(ans - 1) < 2 * e and gap(0) == gap(1) == 0
    ln = lin(a * (b - 1), a)
    return P(f"Нэг хэмжигдэхүүнийг $y = {ln}$ ба $y = {a} \\cdot {b}^x$ загваруудын нэг нь яг илэрхийлдэг. Хэмжүүр ${e}$ нэгж хүртэл алдаж болно. Нэг л удаа хэмжээд аль загвар зөв болохыг заавал мэдэхийн тулд хамгийн бага ямар бүхэл $x \\ge 0$ дээр хэмжих вэ?",
             f"One of the models $y = {ln}$ and $y = {a} \\cdot {b}^x$ describes a quantity exactly. The meter can be wrong by up to ${e}$ units. What is the least whole number $x \\ge 0$ at which a single reading is certain to show the right model?",
             n(ans),
             [w(slip, "one-error-only", f"Энд хоёр загварын ялгавар ${gap(slip)}$. Уншсан тоо хоёр загварын аль алинаас нь {W(e, 'abl')} хэтрэхгүй зайтай байж болно.", f"Here the models differ by ${gap(slip)}$. A reading can still be within ${e}$ of both of them."),
              w(1, "models-agree", "$x = 1$ үед хоёр загвар ижил утга өгнө.", "At $x = 1$ the two models give the same value."),
              w(ans + 1, "one-too-late", "Үүнээс нэгээр бага $x$ дээр ч ялгавар хангалттай их байна.", "The gap is already large enough one step earlier.")],
             (f"Зөв загварыг заавал мэдэхийн тулд хоёр таамаглалын ялгавар $2 \\cdot {e} = {2 * e}$-аас их байх ёстой. Ялгавар $x = {ans - 1}$ үед ${gap(ans - 1)}$, $x = {ans}$ үед ${gap(ans)}$. Иймд $x = {ans}$.".replace(f"= {2 * e}$-аас", f"= {2 * e}$ нэгжээс"),
              f"To be certain, the two predictions must differ by more than $2 \\cdot {e} = {2 * e}$ units. The gap is ${gap(ans - 1)}$ at $x = {ans - 1}$ and ${gap(ans)}$ at $x = {ans}$. So $x = {ans}$."),
             ("Хоёр загварын утга тус бүрийн эргэн тойронд хэмжүүрийн алдааны завсрыг зураарай. Тэдгээр завсар огтлолцохгүй байх ёстой.", "Draw the interval of possible readings around the value of each model. The two intervals must not overlap."),
             [f"{a}*{b}**{ans} - ({a} + {a * (b - 1)}*{ans}) > {2 * e}", f"{a}*{b}**{ans - 1} - ({a} + {a * (b - 1)}*{ans - 1}) < {2 * e}"])


@B.kind("reverse", 3, [(1, 5, 2, 6, 3), (0, 6, 1, 10, -2), (-2, 4, 0, 4, 6)])
def _(p, q, x0, dv, X):
    a = Q(dv, -(x0 - p) * (x0 - q))
    assert a > 0
    val = a * (X - p) * (X - q)
    ans = abs(val)
    # any line added: brute check with a definite parabola and line
    f, g = lambda x: a * (x - p) * (x - q) + 3 * x - 1, lambda x: 3 * x - 1
    assert f(p) == g(p) and f(q) == g(q) and g(x0) - f(x0) == dv and abs(f(X) - g(X)) == ans
    side = ("доогуур", "below") if val < 0 else ("дээгүүр", "above")
    k = Q(abs(X - p), abs(x0 - p))
    fac = lambda z: f"(x {sg(-z)})" if z else "x"
    return P(f"Дээш нээгдсэн парабол ба шулуун $x = {p}$, $x = {q}$ үед огтлолцоно. $x = {x0}$ үед параболын цэг шулуунаас ${dv}$ нэгж доогуур байна. $x = {X}$ үед параболын цэг шулуунаас {side[0]} байна. Хэдэн нэгжээр вэ?",
             f"A parabola that opens up and a line meet at $x = {p}$ and $x = {q}$. At $x = {x0}$ the point of the parabola is ${dv}$ units below the line. At $x = {X}$ the point of the parabola is {side[1]} the line. By how many units?",
             n(ans),
             [w(dv, "constant-gap", "Парабол ба шулууны босоо зай тогтмол биш.", "The vertical gap between a parabola and a line is not constant."),
              w(dv * k, "proportional-gap", f"Зайг $x = {p}$ цэгээс холдсон хэмжээнд пропорционал гэж үзжээ. $x = {q}$ үед зай дахин тэг болно.", f"The gap was taken as proportional to the distance from $x = {p}$. But at $x = {q}$ it is zero again."),
              w(dv * k * k, "square-of-distance", f"Зайг $x = {p}$ цэгээс холдсон хэмжээний квадратаар бодсон байна. Ялгавар функц $x = {q}$ үед ч тэг байх ёстой.", f"The gap was taken with the square of the distance from $x = {p}$. The difference must be zero at $x = {q}$ too.")],
             (f"Параболоос шулууныг хасахад ${p}$ ба ${q}$ гэсэн тэгтэй квадрат функц гарна: $D(x) = a{fac(p)}{fac(q)}$. $D({x0}) = {-dv}$ тул $a = {rat(a)}$. $D({X}) = {rat(val)}$.",
              f"The parabola minus the line is a quadratic function with zeros ${p}$ and ${q}$: $D(x) = a{fac(p)}{fac(q)}$. $D({x0}) = {-dv}$ gives $a = {rat(a)}$. $D({X}) = {rat(val)}$."),
             ("Параболоос шулууныг хассан ялгаврыг $D(x)$ гэе. $D(x)$ ямар төрлийн функц, тэгүүд нь хаана байна вэ?", "Let $D(x)$ be the parabola minus the line. What kind of function is $D(x)$, and where are its zeros?"),
             [f"Eq(Rational({a.p},{a.q})*({x0} - ({p}))*({x0} - {q}), {-dv})", f"Eq(Rational({a.p},{a.q})*({X} - ({p}))*({X} - {q}), {val})"])


@B.kind("modelling", 2, [(500000, 10, 3), (1600000, 5, 3), (2000000, 10, 5)])
def _(S0, i, t):
    g = Q(100 + i, 100)
    two = (g ** 2 - 1) * 100
    q = t // 2
    assert t % 2 == 1 and S0 * g ** (2 * q) == S0 * (1 + two / 100) ** q
    a_, b_ = S0 * g ** t, S0 * g ** (2 * q)
    ans = a_ - b_
    simple, half = S0 * (1 + Q(i * t, 100)) - b_, b_ * two / 200 - ans
    assert all(v.q == 1 and v > 0 for v in (ans, simple, half))
    u = lambda v: f"${big(v)}$ ₮"
    return P(f"$A$ хадгаламж жил бүрийн эцэст ${i}\\%$ хүү, $B$ хадгаламж хоёр жил бүрийн эцэст ${dec(two)}\\%$ хүүг үлдэгдэл дээр нэмдэг. $B$ дутуу хугацаанд хүү бодохгүй. Хоёуланд нь {u(S0)} хийвэл $2$ жилийн дараа үлдэгдэл нь тэнцүү байна. ${t}$ жилийн дараа $A$-гийн үлдэгдэл $B$-гийнхээс хэдэн төгрөгөөр их байх вэ?",
             f"Savings plan $A$ adds ${i}\\%$ interest to the balance at the end of every year, and plan $B$ adds ${dec(two)}\\%$ at the end of every two years. $B$ pays nothing for an unfinished period. If {u(S0)} is put into each, the balances are equal after $2$ years. By how many tugriks is the balance of $A$ larger than that of $B$ after ${t}$ years?",
             u(ans),
             [w(u(simple), "simple-interest", "$A$-гийн хүүг жил бүр эхний дүнгээс бодсон байна. Хүү өссөн үлдэгдлээс бодогдоно.", "The interest of $A$ was taken on the first amount every year. It is taken on the balance, which has grown."),
              w(u(half), "half-interest", "$B$-д дутуу хугацааны хагас хүүг нэмжээ. Нөхцөлөөр $B$ дутуу хугацаанд хүү өгөхгүй.", "Half of the interest was given to $B$ for the unfinished period. By the rules $B$ pays nothing for it."),
              w(u(a_ - S0), "total-interest", f"Энэ бол $A$-гийн ${t}$ жилийн нийт хүү. $B$-гийн үлдэгдэл ч өссөн.", f"That is all the interest of $A$ in ${t}$ years. The balance of $B$ has grown too.")],
             (f"${dec(g)}^2 = {dec(g ** 2)}$ тул тэгш тоотой жилийн эцэст үлдэгдлүүд тэнцүү. ${2 * q}$ жилийн дараа хоёулаа ${big(S0)} \\cdot {dec(g)}^{2 * q} = {big(b_)}$ ₮. Дараагийн жилд $A$-д энэ дүнгийн ${i}\\%$ нэмэгдэж, $B$ өөрчлөгдөхгүй. Ялгавар ${big(b_)} \\cdot {dec(Q(i, 100))} = {big(ans)}$ ₮.",
              f"${dec(g)}^2 = {dec(g ** 2)}$, so the balances are equal after every even number of years. After ${2 * q}$ years both are ${big(S0)} \\cdot {dec(g)}^{2 * q} = {big(b_)}$ ₮. In the next year $A$ gets ${i}\\%$ of this and $B$ does not change. The difference is ${big(b_)} \\cdot {dec(Q(i, 100))} = {big(ans)}$ ₮."),
             (f"${2 * q}$ жилийн дараах үлдэгдлийг олоорой. Дараагийн нэг жилд аль хадгаламжид хүү нэмэгдэх вэ?", f"Find the balance after ${2 * q}$ years. Which plan gets interest in the one year after that?"),
             [f"Eq({S0}*(Rational({g.p},{g.q})**{t} - Rational({g.p},{g.q})**{2 * q}), {ans})", f"Eq(Rational({g.p},{g.q})**2, 1 + Rational({(two / 100).p},{(two / 100).q}))"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Загвар зохиохын өмнөх шийдвэр", "Decisions before modelling"),
         ("Томьёог бодохоос өмнө ямар гэр бүл, хэдэн хэмжилт хэрэгтэй, хаана итгэж болохыг тогтооно.", "Before working out a formula, settle the family, the number of readings needed and where the model can be trusted."),
         ("Хүснэгт, нөхцөлөөс гэр бүл, хэмжилтийн тоо, таамаглалын төрлийг таних.", "Tell the family, the number of readings and the kind of prediction from a table or a description."),
         ("Үл мэдэгдэх тогтмолын тоо, тогтмол үлдэх хэмжигдэхүүн, өгөгдлийн завсрыг хайна.", "Look for the number of unknown constants, for what stays constant and for the interval of the data."))


@C.kind("recall", 2, [("a(x - 3)^2 + c", 2, 3, 2), ("ax^4 + bx^2 + c", 3, 5, 0), ("ax^6 + bx^4 + cx^2 + d", 4, 7, 0)])
def _(f, k, full, ax):
    deg = full - 1
    if ax:
        a = ("Графикийн тэгш хэмийн тэнхлэг нь $x = 3$ шулуун болох нь мэдэгдэж байгаа квадрат функц", "a quadratic function whose axis of symmetry is known to be $x = 3$")
        rg = "x > 3"
    else:
        a = (f"График нь $y$ тэнхлэгийн хувьд тэгш хэмтэй болох нь мэдэгдэж байгаа, зэрэг нь ${deg}$-аас хэтрэхгүй олон гишүүнт функц".replace(f"${deg}$-аас", W(deg, "abl")), f"a polynomial function of degree at most ${deg}$ whose graph is known to be symmetric about the $y$-axis")
        rg = "x > 0"
    x0 = 3 if ax else 0
    M = lambda r: sp.Matrix(r, k, lambda i, j: (Q(i + 1)) ** (2 * j)).rank()
    assert M(k) == k and M(k - 1) == k - 1
    return P(f"{a[0]} өгөгдлийг яг илэрхийлдэг. ${rg}$ байх өөр өөр $x$ дээр хэмжилт хийнэ. Функцийн томьёог бүрэн тогтоохын тулд хамгийн цөөндөө хэдэн хэмжилт хэрэгтэй вэ?",
             f"Some data are described exactly by {a[1]}. Readings are taken at different values of $x$ with ${rg}$. What is the least number of readings that fixes the formula of the function completely?",
             n(k),
             [w(full, "symmetry-ignored", "Ерөнхий олон гишүүнтийн бүх коэффициентыг тоолжээ. Тэгш хэм зарим коэффициентыг тогтоодог.", "All the coefficients of a general polynomial were counted. The symmetry settles some of them."),
              w(k - 1, "one-short", "Нэг тогтмол тодорхойгүй үлдэнэ. Сул гишүүнийг ч бас тоолно.", "One constant stays unknown. The constant term counts too."),
              w(2 * k, "mirror-counted", "Тэгш хэмтэй цэгүүдийг бас тоолжээ. Тэдгээр шинэ мэдээлэл өгөхгүй.", "The mirror points were counted as well. They give no new information.")],
             (f"Тэгш хэмээс томьёо нь $y = {f}$ хэлбэртэй. Үл мэдэгдэх ${k}$ тогтмол байна. Хэмжилт бүр нэг тэгшитгэл өгөх тул ${k}$ хэмжилт хэрэгтэй бөгөөд ${rg}$ үед энэ нь хангалттай.",
              f"Because of the symmetry the formula has the form $y = {f}$. It has ${k}$ unknown constants. Each reading gives one equation, so ${k}$ readings are needed, and for ${rg}$ they are enough."),
             ("Тэгш хэмийг ашиглан томьёог аль болох цөөн үсгээр бичээрэй.", "Use the symmetry to write the formula with as few letters as possible."),
             [f"Eq({full} - {k}, {full - k})"])


AX = {"x^2": lambda x: Q(x) ** 2, "\\sqrt{x}": lambda x: sp.sqrt(x), "\\frac{1}{x}": lambda x: Q(1, x), "2^x": lambda x: Q(2) ** x}


@C.kind("recall", 2, [("x^2", (1, 2, 4, 5), 3, 2), ("\\sqrt{x}", (1, 4, 9, 25), 2, 3), ("\\frac{1}{x}", (1, 2, 4, 8), 16, 1)])
def _(key, xs, a, b):
    ys = [a * AX[key](x) + b for x in xs]

    def straight(g):
        X = [g(x) for x in xs]
        return all(sp.simplify((ys[i] - ys[0]) * (X[1] - X[0]) - (ys[1] - ys[0]) * (X[i] - X[0])) == 0 for i in (2, 3))
    assert [k for k in AX if straight(AX[k])] == [key]
    t = table(("$x$", "$y$"), [(n(x), n(y)) for x, y in zip(xs, ys)])
    X = [AX[key](x) for x in xs]
    fb = {"x^2": ("$x^2$-ийн утгууд ба $y$-ийн ялгаврыг харьцуулаарай. Тогтмол харьцаа гарахгүй.", "Compare the steps of $x^2$ with the steps of $y$. Their ratio is not constant."),
          "\\sqrt{x}": ("$\\sqrt{x}$-ийн алхам ба $y$-ийн алхмын харьцаа тогтмол биш.", "The steps of $\\sqrt{x}$ and the steps of $y$ do not have a constant ratio."),
          "\\frac{1}{x}": ("$\\frac{1}{x}$-ийн алхам ба $y$-ийн алхмын харьцаа тогтмол биш.", "The steps of $\\frac{1}{x}$ and the steps of $y$ do not have a constant ratio."),
          "2^x": ("$2^x$ авбал эхний хоёр алхам дээр л харьцаа нь өөр гарна.", "With $2^x$ the ratio already differs in the first two steps.")}
    return P(f"Хүснэгтийн цэгүүд нэг шулуун дээр оршихгүй. Босоо тэнхлэг дээр $y$-г хэвээр нь, харин хэвтээ тэнхлэг дээр $x$-ийн оронд $x^2$, $\\sqrt{{x}}$, $\\frac{{1}}{{x}}$, $2^x$ дөрвийн нэгийг тэмдэглэвэл бүх цэг нэг шулуун дээр орно. Тэр илэрхийллийг бичээрэй.{t}",
             f"The points of the table do not lie on one line. Keep $y$ on the vertical axis, and on the horizontal axis put one of the four $x^2$, $\\sqrt{{x}}$, $\\frac{{1}}{{x}}$, $2^x$ in place of $x$. For one of them all the points lie on a line. Write it.{t}",
             f"${key}$",
             [w(f"${k}$", "not-straight", *fb[k]) for k in AX if k != key],
             (f"${key}$-ийн утгууд {ls(sx(v) for v in X)}, харин $y$ нь {ls(sx(v) for v in ys)}. $y$-ийн өөрчлөлтийг эдгээр утгын өөрчлөлтөд хуваахад үргэлж ${a}$ гарах тул цэгүүд налалт нь ${a}$ байх шулуун дээр оршино.".replace("^x$-ийн", "^x$-ийн"),
              f"The values of ${key}$ are {ls(sx(v) for v in X)} and $y$ is {ls(sx(v) for v in ys)}. Dividing the change of $y$ by the change of these values always gives ${a}$, so the points lie on a line with slope ${a}$."),
             ("Дөрвөн илэрхийлэл бүрийн утгыг бодож, $y$-ийн өөрчлөлттэй харьцуулаарай.", "Work out the values of each of the four and compare their changes with the changes of $y$."),
             [f"Eq(({ys[2]} - {ys[1]})*({X[1]} - {X[0]}), ({ys[1]} - {ys[0]})*({X[2]} - {X[1]}))"])


@C.kind("recall", 1, [
    (2, 20, 5, 30, [("y", 12), ("y", 45), ("x", 70), ("x", 90)]),
    (3, 15, 4, 20, [("x", 60), ("x", 78), ("y", 2), ("y", 18)]),
    (4, 10, 10, 20, [("y", 15), ("x", 46), ("x", 70), ("y", 25)])])
def _(m, b, lo, hi, qs):
    xs = [v if k == "y" else Q(v - b, m) for k, v in qs]
    out = [i + 1 for i, x in enumerate(xs) if not lo <= x <= hi]
    inn = [i for i in range(1, 5) if i not in out]
    assert 1 <= len(out) <= 3 and all(x >= 0 for x in xs)
    it = [(f"$x = {v}$ үеийн $y$", f"$y$ when $x = {v}$") if k == "y" else (f"$y = {v}$ байх $x$", f"$x$ when $y = {v}$") for k, v in qs]
    t = rows(it, NUM, ("Асуулт", "Question"))
    swap = [i + 1 for i, (k, v) in enumerate(qs) if not lo <= v <= hi]
    return P(f"$x$ минут халаасан усны температур $y$ °C. ${lo}$ минутаас ${hi}$ минутын хооронд хэмжсэн өгөгдөлд $y = {lin(m, b)}$ загвар тохирчээ. Хүснэгтийн асуултуудад загвараар хариулна. Экстраполяци хийх шаардлагатай бүх асуултын дугаарыг бичээрэй.{t[0]}",
             f"The temperature of water heated for $x$ minutes is $y$ °C. The model $y = {lin(m, b)}$ fits data taken between ${lo}$ and ${hi}$ minutes. The questions in the table are answered with the model. Write the numbers of all the questions that need extrapolation.{t[1]}",
             ls(out),
             [w(ls(inn), "interpolation", "Эдгээр асуултад өгөгдлийн завсар дотор хариулна. Энэ бол интерполяци.", "These are answered inside the interval of the data. That is interpolation."),
              w(ls(swap), "y-for-x", f"$y$-ийн утгыг ${lo}$ ба ${hi}$-тай харьцуулжээ. Завсар нь $x$-д хамаарна.".replace(f"${hi}$-тай", W(hi, "com")), f"Values of $y$ were compared with ${lo}$ and ${hi}$. The interval is about $x$."),
              w(ls(sorted(out + inn[:1])), "one-too-many", f"${inn[0]}$ {ord_(inn[0])} асуултын $x$ хэмжсэн завсарт багтана.", f"The $x$ of question ${inn[0]}$ lies inside the measured interval."),
              w(ls(out[:-1]) if len(out) > 1 else ls([1, 2, 3, 4]), "one-missing", "Асуулт бүрийн $x$-ийг олж, хэмжсэн завсартай харьцуулаарай.", "Find the $x$ of every question and compare it with the measured interval.")],
             (f"Асуулт бүрийн $x$: {ls(rat(x) for x in xs)}. ${lo} \\le x \\le {hi}$ завсраас гадуур байгаа нь {ls(out)} дугаартай асуулт.",
              f"The $x$ of the questions: {ls(rat(x) for x in xs)}. Outside ${lo} \\le x \\le {hi}$ are the questions numbered {ls(out)}."),
             ("$y$ өгсөн асуултад эхлээд $x$-ийг олоорой.", "Where $y$ is given, find $x$ first."),
             [f"Eq({m}*Rational({Q(x).p},{Q(x).q}) + {b}, {v})" for (k, v), x in zip(qs, xs) if k == "x"])


@C.kind("recall", 2, [
    ({"A": (2, 5, 10, 17, 26), "B": (1, 3, 4, 8, 9), "C": (13, 10, 7, 4, 1), "D": (16, 24, 36, 54, 81)}, "CAD"),
    ({"A": (81, 54, 36, 24, 16), "B": (20, 19, 16, 11, 4), "C": (3, 6, 10, 13, 15), "D": (4, 9, 14, 19, 24)}, "DBA"),
    ({"A": (1, 2, 6, 24, 120), "B": (5, 10, 20, 40, 80), "C": (2, 8, 14, 20, 26), "D": (0, 5, 8, 9, 8)}, "CDB")])
def _(T, L):
    d1 = lambda v: [b - a for a, b in zip(v, v[1:])]
    lnr = [k for k, v in T.items() if len(set(d1(v))) == 1]
    qd = [k for k, v in T.items() if len(set(d1(d1(v)))) == 1 and k not in lnr]
    ex = [k for k, v in T.items() if all(v[i + 1] * v[0] == v[i] * v[1] for i in range(4)) and v[0]]
    assert lnr + qd + ex == list(L)
    un = next(k for k in T if k not in L)
    t = table(["$x$"] + [f"${k}$" for k in T], [[n(i)] + [n(v[i]) for v in T.values()] for i in range(5)])
    tr = lambda s: "$(" + ",\\ ".join(s) + ")$"
    return P(f"$A$, $B$, $C$, $D$ дөрвөн өгөгдөл байна. Нэгэнд нь шугаман, нэгэнд нь квадрат, нэгэнд нь илтгэгч функц яг таарна, үлдсэнд нь эдгээрийн нэг нь ч таарахгүй. Шугаман, квадрат, илтгэгч гэсэн дарааллаар гурван үсгийг $(P,\\ Q,\\ R)$ хэлбэрээр бичээрэй.{t}",
             f"There are four data sets $A$, $B$, $C$, $D$. A linear function fits one of them exactly, a quadratic one another and an exponential one a third. None of the three fits the one that is left. Write the three letters in the order linear, quadratic, exponential, in the form $(P,\\ Q,\\ R)$.{t}",
             tr(L),
             [w(tr(L[0] + L[2] + L[1]), "fast-means-exponential", "Квадрат ба илтгэгчийг сольжээ. Хурдан өсөх нь биш, харьцаа тогтмол байх нь илтгэгчийг таниулна.", "Quadratic and exponential are swapped. A constant ratio, not fast change, marks an exponential function."),
              w(tr(L[0] + un + L[2]), "none-taken", f"${un}$ өгөгдлийн хоёрдугаар эрэмбийн ялгавар тогтмол биш.", f"The second differences of ${un}$ are not constant."),
              w(tr(L[0] + L[1] + un), "none-taken", f"${un}$ өгөгдлийн харьцаа тогтмол биш.", f"The ratios of ${un}$ are not constant.")],
             (f"${L[0]}$ өгөгдлийн дараалсан гишүүдийн ялгавар, ${L[1]}$ өгөгдлийн хоёрдугаар эрэмбийн ялгавар, ${L[2]}$ өгөгдлийн харьцаа тогтмол. ${un}$ өгөгдөлд аль нь ч тогтмол биш.",
              f"${L[0]}$ has constant first differences, ${L[1]}$ constant second differences and ${L[2]}$ a constant ratio. In ${un}$ none of these is constant."),
             ("Өгөгдөл бүрд эхлээд ялгавар, дараа нь харьцаа, эцэст нь хоёрдугаар эрэмбийн ялгаврыг шалгаарай.", "For each set test the differences, then the ratios, and at last the second differences."),
             [f"Eq({T[L[2]][1]}*{T[L[2]][3]}, {T[L[2]][2]}**2)", f"Eq({T[L[1]][0]} - 2*{T[L[1]][1]} + {T[L[1]][2]}, {T[L[1]][2]} - 2*{T[L[1]][3]} + {T[L[1]][4]})"])


QN = {
    "sq": (("Тал нь $n$ см квадратын талбай", "Area of a square with side $n$ cm"), lambda k: k * k, 1),
    "per": (("Тал нь $n$ см квадратын периметр", "Perimeter of a square with side $n$ cm"), lambda k: 4 * k, 0),
    "cube": (("Ирмэг нь $n$ см кубын эзлэхүүн", "Volume of a cube with edge $n$ cm"), lambda k: k ** 3, 0),
    "cs": (("Ирмэг нь $n$ см кубын гадаргуугийн талбай", "Surface area of a cube with edge $n$ cm"), lambda k: 6 * k * k, 1),
    "ang": (("$n + 2$ талт гүдгэр олон өнцөгтийн дотоод өнцгүүдийн нийлбэр", "Angle sum of a convex polygon with $n + 2$ sides"), lambda k: 180 * k, 0),
    "diag": (("$n + 2$ талт гүдгэр олон өнцөгтийн диагоналийн тоо", "Number of diagonals of a convex polygon with $n + 2$ sides"), lambda k: (k + 2) * (k - 1) // 2, 1),
    "sum": (("Эхний $n$ натурал тооны нийлбэр", "Sum of the first $n$ natural numbers"), lambda k: k * (k + 1) // 2, 1),
    "coin": (("$n$ удаа зоос шидэхэд гарч болох үр дүнгийн тоо", "Number of possible results of $n$ coin tosses"), lambda k: 2 ** k, 0),
    "dep": (("Жил бүр $10\\%$ өсдөг хадгаламжийн $n$ жилийн дараах дүн", "Savings after $n$ years when they grow by $10\\%$ a year"), lambda k: 1000 * Q(11, 10) ** k, 0),
    "circ": (("Радиус нь $n$ см тойргийн урт", "Circumference of a circle with radius $n$ cm"), lambda k: 2 * k, 0),
}


@C.kind("recall", 2, [("per", "sq", "coin", "sum", "cube"), ("cs", "dep", "diag", "ang", "cube"), ("coin", "sum", "circ", "diag", "cs")])
def _(*ks):
    def second(f):
        v = [f(k) for k in range(1, 9)]
        s = {v[i] - 2 * v[i + 1] + v[i + 2] for i in range(6)}
        return len(s) == 1 and s != {0}
    good = [i + 1 for i, k in enumerate(ks) if second(QN[k][1])]
    assert good == [i + 1 for i, k in enumerate(ks) if QN[k][2]]
    bad = [i for i in range(1, 6) if i not in good]
    t = rows([QN[k][0] for k in ks], NUM, ("Хэмжигдэхүүн", "Quantity"))
    lt = [i + 1 for i, k in enumerate(ks) if k in ("per", "ang", "circ")]
    return P(f"$n = 1, 2, 3, \\ldots$ үед хэмжигдэхүүн бүрийн утгыг дараалуулан бичив. Хоёрдугаар эрэмбийн ялгавар нь тогтмол бөгөөд тэг биш байх бүх хэмжигдэхүүний дугаарыг бичээрэй.{t[0]}",
             f"The values of each quantity are written in order for $n = 1, 2, 3, \\ldots$. Write the numbers of all the quantities whose second differences are constant and not zero.{t[1]}",
             ls(good),
             [w(ls(bad), "opposite", "Эдгээрийн хоёрдугаар эрэмбийн ялгавар тэг, эсвэл өөрчлөгдсөөр байдаг.", "The second differences of these are zero or keep changing."),
              w(ls(sorted(good + lt)), "zero-second-difference", f"${lt[0]}$ дугаартай хэмжигдэхүүн шугаман, хоёрдугаар эрэмбийн ялгавар нь тэг.", f"Quantity ${lt[0]}$ is linear, and its second differences are zero."),
              w(ls(good[:-1]), "one-missing", f"${good[-1]}$ дугаартай хэмжигдэхүүний эхний таван утгыг бичиж шалгаарай.", f"Write the first five values of quantity ${good[-1]}$ and check.")],
             ("Хоёрдугаар эрэмбийн ялгавар тогтмол бөгөөд тэг биш бол функц квадрат. " + " ".join(f"${i}$ {ord_(i)} хэмжигдэхүүн: {ls([sx(QN[ks[i - 1]][1](k)) for k in range(1, 5)])}." for i in good) + " Бусад нь квадрат функц биш.",
              "Constant second differences that are not zero mean a quadratic function. " + " ".join(f"Number ${i}$: {ls([sx(QN[ks[i - 1]][1](k)) for k in range(1, 5)])}." for i in good) + " The others are not quadratic."),
             ("Хэмжигдэхүүн бүрийн эхний хэдэн утгыг эсвэл томьёог бичээрэй.", "Write the first few values or the formula of each quantity."),
             [f"Eq({QN[ks[i - 1]][1](1)} - 2*{QN[ks[i - 1]][1](2)} + {QN[ks[i - 1]][1](3)}, {QN[ks[i - 1]][1](2)} - 2*{QN[ks[i - 1]][1](3)} + {QN[ks[i - 1]][1](4)})" for i in good])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Цөөн мэдээллээс загвар зохиох", "Building a model from little information"),
         ("Гэр бүл мэдэгдэж байвал хэдхэн утга, хамгийн их буюу хамгийн бага утга, тэгш хэмээс томьёо сэргээгдэнэ.", "When the family is known, a few values, an extreme value or a symmetry bring back the formula."),
         ("Утга, харьцаа, тэгш хэм, хязгаарын утгаас загварын тогтмолуудыг олох.", "Find the constants of a model from values, ratios, symmetry and end behaviour."),
         ("Мэдээлэл бүрийг тэгшитгэл болгож бичээд, хуваах эсвэл хасах замаар нэг үл мэдэгдэгчийг зайлуулна.", "Turn each fact into an equation and remove one unknown by dividing or subtracting."))


@D.kind("reverse", 2, [(6, 10, 1), (8, -5, 11), (4, 9, 1)])
def _(s, k, c):
    h = Q(s, 2)
    a = Q(c - k) / h ** 2
    f = lambda x: a * (x - h) ** 2 + k
    assert h.q == 1 and f(0) == c and all(f(x) == f(s - x) for x in range(-5, 15))
    e = lambda a_, h_: f"$f(x) = {'' if a_ == 1 else '-' if a_ == -1 else rat(a_)}(x {sg(-h_)})^2 {sg(k)}$"
    ext = ("хамгийн их", "greatest") if a < 0 else ("хамгийн бага", "least")
    return P(f"$f$ загвар квадрат функц. Бүх бодит $x$-д $f(x) = f({s} - x)$ байна. $f(x)$-ийн {ext[0]} утга ${k}$, мөн $f(0) = {c}$. $f(x)$-ийн томьёог оройн хэлбэрээр $f(x) = a(x - h)^2 + k$ гэж бичээрэй.",
             f"The model $f$ is a quadratic function, and $f(x) = f({s} - x)$ for every real $x$. The {ext[1]} value of $f(x)$ is ${k}$, and $f(0) = {c}$. Write the formula of $f(x)$ in vertex form $f(x) = a(x - h)^2 + k$.",
             e(a, h),
             [w(e(Q(c - k) / s ** 2, s), "sum-for-axis", f"Тэгш хэмийн тэнхлэгийг $x = {s}$ гэж авчээ. $x$ ба ${s} - x$ хоёрын дунд ${rat(h)}$ байна.", f"The axis was taken at $x = {s}$. Halfway between $x$ and ${s} - x$ is ${rat(h)}$."),
              w(e(a, -h), "sign-of-h", f"Оройн $x$ координатын тэмдэг эсрэг байна. Энэ парабол $x = {rat(-h)}$ шулууны хувьд тэгш хэмтэй.", f"The sign of the $x$-coordinate of the vertex is wrong. This parabola is symmetric about $x = {rat(-h)}$."),
              w(e(Q(c - k) / h, h), "distance-not-squared", "$a$-г олохдоо $x = 0$ цэгээс тэнхлэг хүртэлх зайг квадрат зэрэгт дэвшүүлээгүй байна.", "When $a$ was found, the distance from $x = 0$ to the axis was not squared.")],
             (f"$x$ ба ${s} - x$ хоёрын дундаж үргэлж ${rat(h)}$ тул тэгш хэмийн тэнхлэг $x = {rat(h)}$, орой нь $({rat(h)},\\ {k})$. $f(0) = a \\cdot {rat(h)}^2 {sg(k)} = {c}$ тэгшитгэлээс $a = {rat(a)}$. Иймд {e(a, h)}.",
              f"The mean of $x$ and ${s} - x$ is always ${rat(h)}$, so the axis of symmetry is $x = {rat(h)}$ and the vertex is $({rat(h)},\\ {k})$. The equation $f(0) = a \\cdot {rat(h)}^2 {sg(k)} = {c}$ gives $a = {rat(a)}$. So {e(a, h)}."),
             (f"$x$ ба ${s} - x$ хоёр ямар тооны хоёр талд ижил зайд байрлах вэ?", f"The numbers $x$ and ${s} - x$ are equally far from one number, on both sides of it. Which number?"),
             [f"Eq(Rational({a.p},{a.q})*{h}**2 + ({k}), {c})", f"Eq({s} - 1 - {h}, {h} - 1)"])


@D.kind("figure", 2, [(30, 1, 4, 5, 50), (40, 2, 5, 15, 90), (35, 2, 6, 10, 70)])
def _(v, t1, t2, ys, top):
    f = lambda t: v * t - 5 * t * t  # 5 is half of the acceleration of free fall, about 10 m/s²
    h1, h2, T = f(t1), f(t2), Q(v, 5)
    ans, mid = f(T / 2), f(Q(t1 + t2, 2))
    assert h1 != h2 and ans > max(h1, h2, mid)
    assert Q(h2, t2) - Q(h1, t1) == -5 * (t2 - t1) and Q(h1, t1) + 5 * t1 == v
    u = lambda x: (f"${dec(x)}$ м", f"${dec(x)}$ m")
    return P("Бөмбөгийг $t = 0$ агшинд газраас эгц дээш шидэв. $h$ (м) өндөр нь $t$ (с) хугацааны квадрат функц. Зурагт бөмбөгийн байрлалыг хоёр агшинд $A$, $B$ цэгээр тэмдэглэжээ. Хамгийн их өндрийг аравтын бутархай эсвэл бүхэл тоогоор олоорой.",
             "A ball is thrown straight up from the ground at $t = 0$. Its height $h$ (m) is a quadratic function of the time $t$ (s). The points $A$ and $B$ in the figure show the ball at two moments. Find the greatest height as a whole number or a decimal.",
             u(ans),
             [w(u(max(h1, h2)), "higher-reading", "Энэ бол тэмдэглэсэн хоёр цэгийн илүү өндөр нь. Бөмбөг өөр агшинд үүнээс дээш гарна.", "That is the height of the higher of the two points. At another moment the ball is above it."),
              w(u(mid), "halfway-in-time", "Оройг $A$, $B$ хоёрын яг дунд гэж үзжээ. Энэ нь хоёр цэг ижил өндөрт байвал л зөв.", "The top was taken halfway between $A$ and $B$. That is right only when the two points are at the same height."),
              w(u(v * T / 2), "constant-speed", "Бөмбөг эхний хурдаараа орой хүртэл явна гэж үзжээ. $t^2$ агуулсан гишүүнийг мартсан байна.", "This lets the ball keep its first speed up to the top. The term with $t^2$ was left out.")],
             (f"$t = 0$ үед $h = 0$ тул $h = at^2 + bt$, $\\frac{{h}}{{t}} = at + b$. $A$ цэгээс $\\frac{{h}}{{t}} = {rat(Q(h1, t1))}$, $B$ цэгээс $\\frac{{h}}{{t}} = {rat(Q(h2, t2))}$. Эндээс $a = -5$, $b = {v}$, $h = 5t({rat(T)} - t)$. Орой нь $t = {dec(T / 2)}$ үед: $5 \\cdot {dec(T / 2)}^2 = {dec(ans)}$ м.",
              f"$h = 0$ at $t = 0$, so $h = at^2 + bt$ and $\\frac{{h}}{{t}} = at + b$. The point $A$ gives $\\frac{{h}}{{t}} = {rat(Q(h1, t1))}$ and $B$ gives $\\frac{{h}}{{t}} = {rat(Q(h2, t2))}$. So $a = -5$, $b = {v}$ and $h = 5t({rat(T)} - t)$. The top is at $t = {dec(T / 2)}$: $5 \\cdot {dec(T / 2)}^2 = {dec(ans)}$ m."),
             ("$t = 0$ үеийн өндөр мэдэгдэж байгаа тул хоёр цэг хоёр тогтмолыг тогтооно. $\\frac{h}{t}$ ямар функц вэ?", "The height at $t = 0$ is known, so two points settle the two constants. What kind of function is $\\frac{h}{t}$?"),
             [f"Eq({v}*{t1} - 5*{t1}**2, {h1})", f"Eq({v}*{t2} - 5*{t2}**2, {h2})", f"Eq(Rational({v}**2, 20), Rational({ans.p},{ans.q}))"],
             fig=plane(x=(0, int(T) + 1), y=(0, top), xStep=1, yStep=ys, data=True, xLabel="t", yLabel="h", points=[(t1, h1, "A"), (t2, h2, "B")]))


@D.kind("figure", 3, [(14, 4, 15, 12, (0, 18)), (14, 8, 18, 6, (0, 20)), (16, 4, 13, 8, (0, 16))])
def _(p, dt, top, lev, gy):
    al = 15 * dt
    c = Q(sp.cos(sp.pi * Q(al, 180)))
    R = Q(top - lev) / (1 - c)
    m = top - R
    ans = m - R
    assert R.q == 1
    f = lambda t: float(m) + float(R) * cos(2 * pi * (t - p) / 24)
    near(f(p), top), near(f(p - dt), lev), near(f(p + dt), lev), near(min(f(t / 10) for t in range(240)), ans)
    u = lambda v: f"${rat(v)}$ °C"
    return P("Нэг газрын агаарын температур $y$ (°C) өдрийн $t$ цагаас хамаарч, $24$ цагийн үетэй синус хэлбэрийн долгионоор өөрчлөгдөнө. Зурагт түүний гурван цэгийг тэмдэглэв. $T$ нь долгионы хамгийн өндөр цэг. Хамгийн бага температурыг олоорой.",
             "The air temperature $y$ (°C) at a place changes with the hour $t$ of the day as a sine wave with a period of $24$ hours. Three of its points are marked in the figure, and $T$ is the highest point of the wave. Find the lowest temperature.",
             u(ans),
             [w(u(m), "midline", "Энэ бол долгионы дундаж түвшин. Хамгийн бага утга түүнээс бас нэг далайцаар доогуур.", "That is the middle level of the wave. The lowest value is one more amplitude below it."),
              w(u(lev), "lower-reading", "Энэ бол $A$, $B$ цэгийн температур. Тэдгээр нь хамгийн нам цэг биш.", "That is the temperature at $A$ and $B$. They are not the lowest points."),
              w(u(top - Q(top - lev, dt) * 12), "straight-fall", "Оройгоос хойш температур $12$ цагийн турш жигд буурна гэж үзжээ. Синус хэлбэрийн долгион жигд буурдаггүй.", "The temperature was taken to fall steadily for $12$ hours after the top. A sine wave does not fall steadily.")],
             (f"$B$ цэг оройгоос ${dt}$ цагийн дараа байна. Энэ нь үеийн $\\frac{{{dt}}}{{24}}$ хэсэг буюу ${al}^\\circ$ өнцөг. Дундаж түвшин $k$, далайц $R$ бол $k + R = {top}$, $k + R\\cos {al}^\\circ = {lev}$, энд $\\cos {al}^\\circ = {rat(c)}$. Хасвал ${rat(1 - c)}R = {top - lev}$, $R = {rat(R)}$, $k = {rat(m)}$. Хамгийн бага температур ${rat(m)} - {rat(R)} = {rat(ans)}$ °C.",
              f"The point $B$ comes ${dt}$ hours after the top. This is $\\frac{{{dt}}}{{24}}$ of the period, an angle of ${al}^\\circ$. With middle level $k$ and amplitude $R$ we have $k + R = {top}$ and $k + R\\cos {al}^\\circ = {lev}$, where $\\cos {al}^\\circ = {rat(c)}$. Subtracting gives ${rat(1 - c)}R = {top - lev}$, so $R = {rat(R)}$ and $k = {rat(m)}$. The lowest temperature is ${rat(m)} - {rat(R)} = {rat(ans)}$ °C."),
             ("Оройгоос $B$ хүртэлх хугацаа үеийн ямар хэсэг вэ? Түүнийг өнцөг болгоод косинусыг нь олоорой.", "What part of the period lies between the top and $B$? Turn it into an angle and find its cosine."),
             [f"Eq({m} + {R}*cos(pi*Rational({al},180)), {lev})", f"Eq({m} + {R}, {top})", f"Eq({m} - {R}, {ans})"],
             fig=plane(x=(0, 24), y=gy, xStep=2, yStep=2, data=True, xLabel="t", yLabel="y", points=[(p - dt, lev, "A"), (p, top, "T"), (p + dt, lev, "B")]))


@D.kind("modelling", 2, [(4000, 400000, 100, 400, 1000), (3000, 300000, 50, 150, 300), (2500, 600000, 200, 300, 600)])
def _(a, b, n1, n2, N):
    u = lambda k: Q(a) + Q(b, k)
    y1, y2, ans = u(n1), u(n2), u(N)
    assert all(v.q == 1 for v in (y1, y2, ans))
    t = lambda v: f"${rat(v)}$ ₮"
    return P(f"Ном хэвлэх нийт зардал нь нэг удаагийн бэлтгэлийн зардал ба ном бүрд ногдох тогтмол зардлаас бүрдэнэ. ${n1}$ ширхэг хэвлэвэл нэг ном {t(y1)}, ${n2}$ ширхэг хэвлэвэл нэг ном {t(y2)} болно. ${N}$ ширхэг хэвлэвэл нэг ном хэдэн төгрөг болох вэ?",
             f"The total cost of printing a book is a one-time set-up cost plus a fixed cost for each copy. With ${n1}$ copies one copy comes to {t(y1)}, with ${n2}$ copies to {t(y2)}. What does one copy come to when ${N}$ copies are printed?",
             t(ans),
             [w(t(Q(b, N)), "share-only", "Энэ бол бэлтгэлийн зардлаас нэг номд ногдох хувь л байна. Ном бүрийн тогтмол зардлыг нэмээрэй.", "That is only the share of the set-up cost in one copy. Add the fixed cost for each copy."),
              w(t(y2 * n2 / N), "inverse-only", "Нийт зардлыг тогтмол гэж үзжээ. Ном бүрд цаас, будгийн зардал нэмэгдэнэ.", "The total cost was taken as constant. Every copy adds its own cost."),
              w(t(a), "set-up-forgotten", "Энэ бол зөвхөн ном бүрд ногдох тогтмол зардал. Бэлтгэлийн зардлын хувийг нэмээрэй.", "That is only the fixed cost for each copy. Add its share of the set-up cost.")],
             (f"$n$ ширхгийн нийт зардал $b + an$. ${n1} \\cdot {rat(y1)} = {big(n1 * y1)}$, ${n2} \\cdot {rat(y2)} = {big(n2 * y2)}$. Нийт зардлын өөрчлөлтийг ширхгийн өөрчлөлтөд хуваахад $a = {a}$, $b = {big(b)}$. Нэг ном ${a} + \\frac{{{big(b)}}}{{{N}}} = {rat(ans)}$ ₮.",
              f"The total cost of $n$ copies is $b + an$. ${n1} \\cdot {rat(y1)} = {big(n1 * y1)}$ and ${n2} \\cdot {rat(y2)} = {big(n2 * y2)}$. Dividing the change in total cost by the change in copies gives $a = {a}$, and $b = {big(b)}$. One copy comes to ${a} + \\frac{{{big(b)}}}{{{N}}} = {rat(ans)}$ ₮."),
             ("Эхлээд хоёр тохиолдлын нийт зардлыг олоорой. Нийт зардал ширхгийн тооноос яаж хамаарах вэ?", "Find the total cost in the two cases first. How does the total depend on the number of copies?"),
             [f"Eq({a} + Rational({b},{n1}), {y1})", f"Eq({a} + Rational({b},{n2}), {y2})", f"Eq({a} + Rational({b},{N}), {ans})"])


@D.kind("reverse", 3, [(9, 4, 5), (16, 4, 6), (25, 9, 8)])
def _(h0, h1, t1):
    p, q = int(sqrt(h0)), int(sqrt(h1))
    T1, T2 = Q(p * t1, p + q), Q(p * t1, p - q)
    for T in (T1, T2):
        a = Q(h0) / T ** 2
        assert a * (t1 - T) ** 2 == h1 and T.q == 1
    return P(f"Цахлай усны гадарга руу доошлон нисэж, ганц агшинд усанд хүрээд буцаж дээшилнэ. $h$ (м) өндөр нь $t$ (с) хугацааны квадрат функц, хамгийн бага утга нь $0$. $t = 0$ үед $h = {h0}$, $t = {t1}$ үед $h = {h1}$. Цахлай усанд хүрэх хоёр боломжит агшинг $(t_1,\\ t_2)$, $t_1 < t_2$ хэлбэрээр бичээрэй.",
             f"A gull swoops down to the water, touches it for a single moment and rises again. Its height $h$ (m) is a quadratic function of the time $t$ (s) with least value $0$. At $t = 0$ we have $h = {h0}$, and at $t = {t1}$ we have $h = {h1}$. Write the two possible moments of touching the water in the form $(t_1,\\ t_2)$ with $t_1 < t_2$.",
             f"${pt(T1, T2)}$",
             [w(f"${pt(T1, 2 * t1 - T1)}$", "mirrored", f"Хоёр дахь агшинг $t = {t1}$-ийн хувьд тэгш хэмтэй гэж авчээ. $t = 0$ үеийн өндөр тэр параболд таарахгүй.".replace(f"$t = {t1}$-ийн", f"$t = {t1}$ агшны"), f"The second moment was taken as the mirror image in $t = {t1}$. That parabola does not give the height at $t = 0$."),
              w(f"${pt(t1 - T1, T1)}$", "time-left", f"$t = {t1}$ хүртэлх үлдсэн хугацааг бас агшин гэж үзжээ.", f"The time left until $t = {t1}$ was taken for a moment as well."),
              w(f"${pt(T2 - t1, T2)}$", "counted-from-t1", f"Нэг агшинг $t = {t1}$-ээс хойш тоолжээ. Хугацааг $t = 0$-ээс тоолно.".replace(f"$t = {t1}$-ээс", f"$t = {t1}$ агшнаас").replace("$t = 0$-ээс", "$t = 0$ агшнаас"), f"One moment was counted from $t = {t1}$. Time is counted from $t = 0$.")],
             (f"$h = a(t - T)^2$, энд $T$ нь усанд хүрэх агшин. Өндрүүдийг хуваагаад язгуур авбал $\\frac{{T}}{{|{t1} - T|}} = \\frac{{{p}}}{{{q}}}$. Хэрэв $T < {t1}$ бол $T = {T1}$, хэрэв $T > {t1}$ бол $T = {T2}$. Хоёулаа боломжтой, гурав дахь хэмжилт л шийднэ.",
              f"$h = a(t - T)^2$, where $T$ is the moment of touching. Dividing the heights and taking roots gives $\\frac{{T}}{{|{t1} - T|}} = \\frac{{{p}}}{{{q}}}$. If $T < {t1}$ then $T = {T1}$, and if $T > {t1}$ then $T = {T2}$. Both are possible, and only a third reading would decide."),
             (f"Оройн хэлбэрийг бичээд, хоёр өндрийг хуваагаарай. $t = {t1}$ үед цахлай усанд хүрчихсэн үү, хараахан хүрээгүй юү?", f"Write the vertex form and divide the two heights. At $t = {t1}$, has the gull already touched the water or not yet?"),
             [f"Eq({h0}*({t1} - {T1})**2, {h1}*{T1}**2)", f"Eq({h0}*({t1} - {T2})**2, {h1}*{T2}**2)"])


@D.kind("reverse", 3, [(20, 64, Q(1, 4), 30), (18, 54, Q(2, 3), 10), (22, -18, Q(1, 3), 30)])
def _(R_, c, q, st):
    v = [R_ + c * q ** i for i in range(4)]
    assert all(x.q == 1 for x in map(Q, v[:3]))
    y0, y1, y2 = v[:3]
    assert Q(y0 * y2 - y1 ** 2, y0 + y2 - 2 * y1) == R_
    u = lambda x: f"${rat(x)}$ °C"
    hot = c > 0
    return P(f"{'Аягатай цайг' if hot else 'Хөргөгчнөөс гаргасан шүүсийг'} өрөөнд орхив. Температурыг ${st}$ минутын зайтай гурван удаа хэмжихэд {u(y0)}, {u(y1)}, {u(y2)} байв. Шингэн ба өрөөний температурын ялгавар илтгэгч функцээр буурна. Өрөөний температур тогтмол бол хэдэн градус вэ?",
             f"{'A cup of tea' if hot else 'A glass of juice from the fridge'} is left in a room. Its temperature, taken three times at intervals of ${st}$ minutes, was {u(y0)}, {u(y1)} and {u(y2)}. The difference between the temperatures of the drink and the room falls exponentially. The room temperature is constant. What is it?",
             u(R_),
             [w(u(2 * y2 - y1), "linear-continuation", "Сүүлийн өөрчлөлтийг дахин нэг удаа давтжээ. Өөрчлөлт алхам бүрд багасна.", "The last change was repeated once more. The change gets smaller at every step."),
              w(u(y2), "last-reading", "Энэ бол сүүлийн хэмжилт. Температур өөрчлөгдсөөр байна.", "That is the last reading. The temperature is still changing."),
              w(u(v[3]), "next-reading", "Энэ бол дараагийн хэмжилтийн утга. Өрөөний температур бол функцийн ойртох утга.", "That is what the next reading would be. The room temperature is the value the function approaches.")],
             (f"Өрөөний температурыг $r$ гэе. ${rat(y0)} - r$, ${rat(y1)} - r$, ${rat(y2)} - r$ геометр прогресс. Дараалсан өөрчлөлтүүд ${rat(y1 - y0)}$, ${rat(y2 - y1)}$ тул харьцаа ${rat(q)}$. ${rat(y1)} - r = {rat(q)}({rat(y0)} - r)$ тэгшитгэлээс $r = {R_}$.",
              f"Let the room temperature be $r$. ${rat(y0)} - r$, ${rat(y1)} - r$, ${rat(y2)} - r$ form a geometric sequence. The changes are ${rat(y1 - y0)}$ and ${rat(y2 - y1)}$, so the ratio is ${rat(q)}$. The equation ${rat(y1)} - r = {rat(q)}({rat(y0)} - r)$ gives $r = {R_}$."),
             ("Дараалсан хоёр өөрчлөлтийн харьцаа нь илтгэгч функцийн үржүүлэгч болно.", "The ratio of the two changes is the factor of the exponential function."),
             [f"Eq(({y1} - {R_})**2, ({y0} - {R_})*({y2} - {R_}))"])


@D.kind("modelling", 2, [(1, Q(1, 10), 10, 20, 30), (Q(3, 2), Q(1, 10), 10, 20, 15), (1, Q(1, 5), 10, 20, 15)])
def _(a, b, v1, v2, V):
    f = lambda v: a * v + b * v * v
    s1, s2, ans = f(v1), f(v2), f(V)
    u = lambda x: (f"${dec(x)}$ м", f"${dec(x)}$ m")
    return P(f"Машин зогсох зам нь хоёр хэсгээс тогтоно: жолооч хариу үйлдэл хийх хүртэлх зам нь $v$ хурдад пропорционал, тоормослох зам нь $v^2$-д пропорционал. Нэг машин нэг зам дээр ${v1}$ м/с хурдтай явж байгаад ${rat(s1)}$ м, ${v2}$ м/с хурдтай явж байгаад ${rat(s2)}$ м явж зогсжээ. ${V}$ м/с хурдтай үед зогсох замыг олоорой.",
             f"The stopping distance of a car has two parts: the distance before the driver reacts is proportional to the speed $v$, and the braking distance is proportional to $v^2$. On one road a car stopped after ${rat(s1)}$ m from ${v1}$ m/s and after ${rat(s2)}$ m from ${v2}$ m/s. Find its stopping distance from ${V}$ m/s.",
             u(ans),
             [w(u(s1 + (s2 - s1) * Q(V - v1, v2 - v1)), "linear-model", "Хоёр хэмжилтээр шулуун татжээ. Замын нэг хэсэг $v^2$-аар өснө.", "A straight line was drawn through the two readings. One part of the distance grows with $v^2$."),
              w(u(s2 * Q(V, v2) ** 2), "square-only", "Бүх замыг $v^2$-д пропорционал гэж үзжээ. Хариу үйлдлийн хэсгийг тусад нь бодно.", "The whole distance was taken as proportional to $v^2$. The part before the reaction is separate."),
              w(u(s2 * Q(V, v2)), "proportional-only", "Бүх замыг $v$ хурдад пропорционал гэж үзжээ.", "The whole distance was taken as proportional to the speed $v$.")],
             (f"$s = av + bv^2$ тул $\\frac{{s}}{{v}} = a + bv$ нь шугаман функц. $\\frac{{s}}{{v}}$ нь ${v1}$ м/с үед ${dec(s1 / v1)}$, ${v2}$ м/с үед ${dec(s2 / v2)}$, иймд ${V}$ м/с үед ${dec(ans / V)}$. $s = {dec(ans / V)} \\cdot {V} = {dec(ans)}$ м.",
              f"$s = av + bv^2$, so $\\frac{{s}}{{v}} = a + bv$ is linear. $\\frac{{s}}{{v}}$ is ${dec(s1 / v1)}$ at ${v1}$ m/s and ${dec(s2 / v2)}$ at ${v2}$ m/s, so it is ${dec(ans / V)}$ at ${V}$ m/s. $s = {dec(ans / V)} \\cdot {V} = {dec(ans)}$ m."),
             ("Замыг хурдад нь хуваавал ямар функц гарах вэ?", "What kind of function do you get when the distance is divided by the speed?"),
             [f"Eq(Rational({Q(a).p},{Q(a).q})*{v1} + Rational({b.p},{b.q})*{v1}**2, {s1})", f"Eq(Rational({Q(a).p},{Q(a).q})*{v2} + Rational({b.p},{b.q})*{v2}**2, {s2})", f"Eq(Rational({Q(a).p},{Q(a).q})*{V} + Rational({b.p},{b.q})*{V}**2, {ans})"])


@D.kind("figure", 2, [("x^2", Q(1, 2), 1, 6, [(0, 1), (6, 4)], (0, 8), (0, 6)), ("\\frac{1}{x}", Q(3, 2), 2, 6, [(2, 5), (4, 8)], (0, 6), (0, 10)), ("\\sqrt{x}", 2, -1, 36, [(1, 1), (4, 7)], (0, 6), (-2, 10))])
def _(key, m, b, x, pts, gx, gy):
    X = AX[key](x)
    ans = m * X + b
    assert all(m * p + b == q for p, q in pts)
    return P(f"Хэмжилтийн үр дүнг тэмдэглэхдээ хэвтээ тэнхлэг дээр $x$-ийг биш, ${key}$-ийн утгыг авчээ. Зурагт гарсан шулууныг үзүүлэв. $x = {x}$ үеийн $y$-г олоорой.",
             f"When the readings were plotted, the values of ${key}$, and not of $x$, were put on the horizontal axis. The figure shows the line that came out. Find $y$ at $x = {x}$.",
             n(ans),
             [w(m * x + b, "axis-as-x", f"Хэвтээ тэнхлэгээс $x$-ийг шууд уншжээ. Тэнд ${key}$ байгаа.", f"The horizontal axis was read as $x$. It shows ${key}$."),
              w(m * X, "intercept-forgotten", f"Шулуун координатын эхийг дайрахгүй. ${rat(b)}$-ийг мартжээ.".replace(f"${rat(b)}$-ийг", "Сул гишүүнийг"), "The line does not pass through the origin. The constant term was left out."),
              w(X / m + b, "slope-upside-down", "Налалтыг эсрэгээр нь авчээ. Налалт бол $y$-ийн өөрчлөлтийг хэвтээ өөрчлөлтөд хуваасан харьцаа.", "The slope is upside down. It is the change of $y$ divided by the horizontal change.")],
             (f"Хэвтээ тэнхлэг дээрх утгыг $u$ гэвэл шулуун $y = {lin(m, b, 'u')}$. $u = {key}$ тул $x = {x}$ үед $u = {rat(X)}$. $y = {rat(ans)}$.",
              f"Let $u$ be the value on the horizontal axis. The line is $y = {lin(m, b, 'u')}$. Since $u = {key}$, at $x = {x}$ we have $u = {rat(X)}$. $y = {rat(ans)}$."),
             ("Хэвтээ тэнхлэгийн хувьсагчийг $u$ гээд шулууны тэгшитгэлийг бичээрэй. Дараа нь $u$-г $x$-ээр солино.", "Call the horizontal variable $u$ and write the equation of the line. Then replace $u$ by its expression in $x$."),
             [f"Eq(Rational({Q(m).p},{Q(m).q})*Rational({Q(X).p},{Q(X).q}) + ({b}), Rational({Q(ans).p},{Q(ans).q}))"],
             fig=plane(x=gx, y=gy, lines=[(m, b)],points=pts, xStep=1, yStep=1 if gy[1] < 8 else 2, data=True, xLabel={"x^2": "x²", "\\frac{1}{x}": "1/x", "\\sqrt{x}": "√x"}[key], yLabel="y"))


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Зөрөө юу хэлэх вэ?", "What residuals tell"),
          ("Зөрөө нь бодит утгаас таамагласныг хассан ялгавар: $r = y - \\hat{y}$. Абсолют утга нь зөрөөний хэмжээ.", "A residual is the actual value minus the predicted one: $r = y - \\hat{y}$. Its absolute value is the size of the miss."),
          ("Зөрөөг унших, хэд хэдэн хэмжүүрээр загваруудыг харьцуулж, засах.", "Read residuals, compare models by several measures and correct them."),
          ("Зөрөөнүүдийг тэмдэгтэй нь бичээд, асуусан хэмжүүрийг тооцоолно: нийлбэр, абсолют утгын нийлбэр, хамгийн их нь.", "Write the residuals with their signs and work out the measure asked for: the sum, the sum of the absolute values or the largest one."))


@E_.kind("figure", 2, [
    ("y = \\frac{x^2}{2}", lambda x: x * x / 2, [(-4, 7), (-2, 4), (0, 1), (2, 1), (4, 8)], (-5, 5), (-1, 9)),
    ("y = 2^x", lambda x: 2.0 ** x, [(0, 3), (1, 1), (2, 5), (3, 6)], (-2, 5), (0, 9)),
    ("y = 2\\sqrt{x}", lambda x: 2 * sqrt(x) if x >= 0 else None, [(0, 1), (1, 2), (4, 1), (9, 9)], (0, 10), (0, 10))])
def _(tx, f, pts, gx, gy):
    r = [round(y - f(x)) for x, y in pts]
    for (x, y), v in zip(pts, r):
        near(y - f(x), v)
    ans = sum(map(abs, r))
    return P(f"Зурагт ${tx}$ загварын график ба хэмжилтийн цэгүүд байна. Бүх хэмжилтийн зөрөөний абсолют утгуудын нийлбэрийг олоорой.",
             f"The figure shows the graph of the model ${tx}$ and the points that were measured. Find the sum of the absolute values of the residuals of all the readings.",
             n(ans),
             [w(sum(r), "signed-sum", "Зөрөөг тэмдэгтэй нь нэмжээ. Эерэг, сөрөг зөрөө бие биеэ хасна.", "The residuals were added with their signs. Positive and negative ones cancel."),
              w(sum(v * v for v in r), "sum-of-squares", "Зөрөөнүүдийн квадратыг нэмжээ. Абсолют утгыг асуусан.", "The squares of the residuals were added. The question asks for absolute values."),
              w(max(map(abs, r)), "largest-only", "Энэ бол хамгийн их ганц зөрөөний хэмжээ.", "That is the size of the largest single residual.")],
             (f"Цэг бүрээс график хүртэлх босоо зайг тэмдэгтэй нь уншвал: {ls(r)}. Абсолют утгуудын нийлбэр ${' + '.join(str(abs(v)) for v in r)} = {ans}$.",
              f"The vertical distances from the graph to the points, with signs, are {ls(r)}. The sum of the absolute values is ${' + '.join(str(abs(v)) for v in r)} = {ans}$."),
             ("Зөрөөг хэвтээ биш, босоо чиглэлд хэмжинэ. График дээрх цэгийн зөрөө тэг.", "Residuals are measured vertically, not horizontally. A point on the graph has residual zero."),
             [f"Eq({'+'.join(f'Abs({v})' for v in r)}, {ans})"],
             fig=plane(x=gx, y=gy, paths=curve(f, gx, gy, 100), points=pts))


@E_.kind("figure", 3, [(-2, 1, 0, 6, 0), (3, -5, -1, -4, -3), (4, 5, -3, 5, 4)])
def _(*r):
    ans = Q(max(r) + min(r), 2)
    best = min((Q(i, 10) for i in range(-100, 101)), key=lambda c: max(abs(v - c) for v in r))
    assert best == ans
    mean, med = Q(sum(r), 5), sorted(r)[2]
    assert len({ans, mean, med, -ans}) == 4
    y = (-4, 8) if max(r) > 5 else (-6, 6)
    return P("Зурагт $y = f(x)$ загварын таван хэмжилт дэх зөрөөг цэгээр тэмдэглэв. Загварыг $y = f(x) + c$ болгож засна. Хамгийн их абсолют утгатай зөрөөг аль болох бага болгох $c$-г олоорой. " + RES[0],
             "The points in the figure show the residuals of the model $y = f(x)$ for five readings. The model is corrected to $y = f(x) + c$. Find the $c$ that makes the largest absolute value of a residual as small as possible. " + RES[1],
             n(ans),
             [w(mean, "mean", "Зөрөөнүүдийн дунджийг авчээ. Тэр нь зөрөөний нийлбэрийг тэг болгоно, харин хамгийн их алдааг хамгийн бага болгохгүй.", "The mean of the residuals was taken. It makes their sum zero but does not make the largest miss least."),
              w(med, "median", "Зөрөөнүүдийн медианыг авчээ. Энд зөвхөн захын хоёр зөрөө шийднэ.", "The median of the residuals was taken. Here only the two extreme residuals decide."),
              w(-ans, "wrong-direction", "Чиглэл эсрэг байна. Загварт $c$-г нэмбэл зөрөө бүрээс $c$ хасагдана.", "The direction is reversed. Adding $c$ to the model subtracts $c$ from every residual.")],
             (f"Шинэ зөрөөнүүд $r - c$. Хамгийн их зөрөө ${max(r)}$, хамгийн бага нь ${min(r)}$. Эдгээр тэгээс ижил хол байх үед хамгийн их алдаа хамгийн бага: $c = \\frac{{{max(r)} {sg(min(r))}}}{{2}} = {rat(ans)}$. Тэгвэл хамгийн их алдаа ${rat(max(r) - ans)}$.",
              f"The new residuals are $r - c$. The greatest residual is ${max(r)}$ and the least ${min(r)}$. The largest miss is least when these two are equally far from zero: $c = \\frac{{{max(r)} {sg(min(r))}}}{{2}} = {rat(ans)}$. The largest miss is then ${rat(max(r) - ans)}$."),
             ("$c$ нэмэхэд бүх зөрөө хамтдаа шилжинэ. Хамгийн дээд, хамгийн доод цэгийг хараарай.", "Adding $c$ moves all the residuals together. Look at the highest and the lowest point."),
             [f"Eq({max(r)} - ({ans}), -(({min(r)}) - ({ans})))"],
             fig=plane(x=(0, 6), y=y, xStep=1, yStep=2, data=True, lines=ZERO, xLabel="x", yLabel="r", points=[(i + 1, v) for i, v in enumerate(r)]))


CX = {"x^2": 1, "\\sqrt{x}": 0, "2^x": 1, "\\log_2 x": 0, "\\frac{8}{x}": 1, "20x - x^2": 0, "x^3": 1, "\\frac{x^2}{4} + 3x": 1}
CF = {"x^2": lambda x: x * x, "\\sqrt{x}": sqrt, "2^x": lambda x: 2.0 ** x, "\\log_2 x": log2, "\\frac{8}{x}": lambda x: 8 / x, "20x - x^2": lambda x: 20 * x - x * x, "x^3": lambda x: x ** 3, "\\frac{x^2}{4} + 3x": lambda x: x * x / 4 + 3 * x}


@E_.kind("explain", 2, [("\\sqrt{x}", "2^x", "20x - x^2", "\\frac{8}{x}"), ("x^2", "\\log_2 x", "\\frac{8}{x}", "\\sqrt{x}"), ("20x - x^2", "x^3", "\\log_2 x", "\\frac{x^2}{4} + 3x")])
def _(*fs):
    good = []
    for i, k in enumerate(fs):
        f = CF[k]
        s = {f(x) - (f(1) + (f(8) - f(1)) * (x - 1) / 7) < -1e-9 for x in range(2, 8)}
        assert len(s) == 1
        if s == {True}:
            good.append(i + 1)
        assert (i + 1 in good) == bool(CX[k])
    bad = [i for i in range(1, 5) if i not in good]
    inc = [i + 1 for i, k in enumerate(fs) if CF[k](8) > CF[k](1)]
    t = rows([f"$y = {k}$" for k in fs], NUM, ("Функц", "Function"))
    return P(f"Дөрвөн функцийн $x = 1, 2, 3, \\ldots, 8$ үеийн цэгүүдийг авч, функц бүрд эхний ба сүүлийн цэгийг дайрсан шулууныг загвар болгов. Дундах зургаан цэгийн зөрөө бүгд сөрөг байх бүх функцийн дугаарыг бичээрэй. {RES[0]}{t[0]}",
             f"The points of four functions at $x = 1, 2, 3, \\ldots, 8$ were taken, and for each function the line through the first and the last point was used as a model. Write the numbers of all the functions for which the residuals of the six points in between are all negative. {RES[1]}{t[1]}",
             ls(good),
             [w(ls(bad), "opposite-bend", "Эдгээр функцийн дундах цэгүүд шулуунаас дээгүүр орших тул зөрөө нь эерэг.", "The points in between lie above the line for these functions, so the residuals are positive."),
              w(ls(inc), "increasing", "Өсөх функцүүдийг бичжээ. Өсөх, буурах нь биш, график аль тийш нугарах нь чухал.", "The increasing functions were listed. What matters is the way the graph bends, not whether it rises."),
              w(ls(good[:1]), "one-missing", f"${good[-1]}$ {ord_(good[-1])} функцийг ч шалгаарай.", f"Check function ${good[-1]}$ as well."),
              w(ls([1, 2, 3, 4]), "all", "Бүх график доош гулзайж нугардаггүй.", "Not all the graphs sag below their chord.")],
             (f"Зөрөө сөрөг гэдэг нь цэг шулуунаас доогуур байна гэсэн үг. Дараалсан гишүүдийн ялгавар нь өсдөг функцийн график захын хоёр цэгийг холбосон хэрчмээс доош гулзайна: {ls(good)}. Бусдынх нь ялгавар буурах тул дундах цэгүүд шулуунаас дээгүүр.",
              f"A negative residual means that the point is below the line. When the first differences grow, the graph sags below the segment that joins its two end points: {ls(good)}. For the others the differences fall and the points in between are above the line."),
             ("Графикийг тоймлон зураад, хоёр захын цэгийг хэрчмээр холбоорой.", "Sketch each graph and join its two end points with a segment."),
             [f"{sp.sstr(sp.nsimplify(CF[fs[g - 1]](4)))} - ({sp.sstr(sp.nsimplify(CF[fs[g - 1]](1)))} + ({sp.sstr(sp.nsimplify(CF[fs[g - 1]](8)))} - ({sp.sstr(sp.nsimplify(CF[fs[g - 1]](1)))}))*Rational(3,7)) < 0" for g in good])


@E_.kind("compare", 3, [((2, -2, 2, -2), (0, 0, -1)), ((3, -3, 3), (0, 1)), ((1, -1, 1, -1, 1, 1), (0, 0, 0, 0, 0))])
def _(A_, Bz):
    sa, qa = sum(map(abs, A_)), sum(v * v for v in A_)
    sb, qb = sum(map(abs, Bz)), sum(v * v for v in Bz)
    ok = [p for p in range(1, 60) if p + sb < sa and p * p + qb > qa]
    assert len(ok) >= 2
    p1 = [p for p in range(1, 60) if p + sb < sa]
    return P(f"$P$ загварын зөрөөнүүд {ls(A_)}, $Q$ загварынх {ls(['p'] + list(Bz))}, энд $p$ эерэг бүхэл тоо. Зөрөөний абсолют утгуудын нийлбэрээр $Q$ илүү, харин квадратуудын нийлбэрээр $P$ илүү байдаг. Ийм бүх $p$-г бичээрэй. Нийлбэр бага бол загвар илүү.",
             f"The residuals of model $P$ are {ls(A_)}, those of model $Q$ are {ls(['p'] + list(Bz))}, where $p$ is a positive whole number. By the sum of the absolute values $Q$ is better, but by the sum of the squares $P$ is better. Write all such $p$. A smaller sum means a better model.",
             ls(ok),
             [w(ls(p1), "first-condition-only", "Зөвхөн абсолют утгуудын нийлбэрийг шалгажээ. Бага $p$-д $Q$ хоёр хэмжүүрээр хоёуланд нь илүү.", "Only the absolute values were tested. For small $p$ model $Q$ is better by both measures."),
              w(ls(ok + [ok[-1] + 1]), "equality-allowed", f"$p = {ok[-1] + 1}$ үед абсолют утгуудын нийлбэр тэнцэнэ, $Q$ илүү биш.", f"For $p = {ok[-1] + 1}$ the sums of the absolute values are equal, so $Q$ is not better."),
              w(ls([ok[0] - 1] + ok), "square-condition", f"$p = {ok[0] - 1}$ үед $P$-ийн квадратуудын нийлбэр бага биш.", f"For $p = {ok[0] - 1}$ the sum of the squares of $P$ is not smaller.")],
             ("Абсолют утгууд: " + (f"$p + {sb} < {sa}$ буюу " if sb else "") + f"$p < {sa - sb}$. Квадратууд: " + (f"$p^2 + {qb} > {qa}$ буюу " if qb else "") + f"$p^2 > {qa - qb}$. Хоёуланг нь хангах бүхэл тоо {ls(ok)}. Квадрат нь ганц том алдааг илүү хүнд үнэлдэг.",
              "Absolute values: " + (f"$p + {sb} < {sa}$, that is " if sb else "") + f"$p < {sa - sb}$. Squares: " + (f"$p^2 + {qb} > {qa}$, that is " if qb else "") + f"$p^2 > {qa - qb}$. The whole numbers that satisfy both are {ls(ok)}. Squares give more weight to one large miss."),
             ("Хоёр хэмжүүр бүрээр нэг тэнцэтгэл биш бичээрэй.", "Write one inequality for each of the two measures."),
             [f"{ok[0]}**2 + {qb} > {qa}", f"{ok[0] - 1}**2 + {qb} <= {qa}", f"{ok[-1]} + {sb} < {sa}", f"{ok[-1] + 1} + {sb} >= {sa}"])


@E_.kind("explain", 2, [0, 1, 2])
def _(i):
    if i == 0:
        # sizes: smaller total, but larger or smaller largest miss
        seen = {(max(a) < max(b)) for a in product(range(4), repeat=3) for b in product(range(4), repeat=3) if sum(a) < sum(b) and max(a) != max(b)}
        assert seen == {True, False}
        return asn(("Нэг өгөгдөлд хоёр загвар тааруулав. Зөрөөний абсолют утгуудын нийлбэр бага загварын хамгийн их алдаа нь ч нөгөөгийнхөөс бага байна.",
                    "Two models are fitted to the same data. The model with the smaller sum of absolute residuals also has the smaller largest miss."), 1,
                   ("Зөрөөний хэмжээ $1, 1, 1$ ба $2, 2, 2$ бол өгүүлбэр биелнэ. Харин $0, 0, 4$ ба $2, 2, 2$ бол нийлбэр нь $4 < 6$ боловч хамгийн их алдаа $4 > 2$.",
                    "With misses of size $1, 1, 1$ and $2, 2, 2$ the statement holds. But with $0, 0, 4$ and $2, 2, 2$ the sums are $4 < 6$ while the largest misses are $4 > 2$."),
                   ("Нэг том алдаатай загварыг олон жижиг алдаатай загвартай харьцуулаарай.", "Compare a model with one large miss with a model that has many small ones."),
                   [("Бусад нь тэг, ганц нь том зөрөөтэй загварыг авч үзээрэй.", "Try a model whose misses are zero except for one large one."), ("Бүх алдаа нь нөгөөгийнхөөсөө бага загвар байж болно.", "A model can have every miss smaller than the other one.")], ["0 + 0 + 4 < 2 + 2 + 2", "4 > 2"])
    if i == 1:
        for y in product((1, 5), (2, 7), (0, 3)):
            pr = (2, 3, 4)
            assert sum(abs(2 * a - 2 * b) for a, b in zip(y, pr)) == 2 * sum(abs(a - b) for a, b in zip(y, pr))
        return asn(("Бүх бодит утга ба бүх таамагласан утгыг $2$ дахин ихэсгэвэл зөрөөний абсолют утгуудын нийлбэр мөн $2$ дахин ихэснэ.",
                    "If all the actual values and all the predictions become $2$ times as large, the sum of the absolute residuals also becomes $2$ times as large."), 0,
                   ("Шинэ зөрөө бүр $2y - 2\\hat{y} = 2(y - \\hat{y})$. Абсолют утга бүр $2$ дахин өсөх тул нийлбэр нь ч $2$ дахин өснө.",
                    "Each new residual is $2y - 2\\hat{y} = 2(y - \\hat{y})$. Every absolute value doubles, so their sum doubles."),
                   ("Нэг хэмжилтийн шинэ зөрөөг хуучнаар нь илэрхийлээрэй.", "Express the new residual of one reading with the old one."),
                   [("$2y - 2\\hat{y}$ илэрхийллээс ерөнхий үржигдэхүүнийг хаалтын өмнө гаргаарай. Утгаас хамаарахгүй.", "Take the common factor out of $2y - 2\\hat{y}$. It does not depend on the values."), ("Бодит утга $5$, таамагласан $3$ гэвэл шинэ зөрөө $10 - 6$.", "With actual value $5$ and prediction $3$ the new residual is $10 - 6$.")], ["Eq(2*7 - 2*4, 2*(7 - 4))"])
    for r in product(range(1, 6), repeat=4):
        assert sum(abs(v - min(r)) for v in r) < sum(r)
    return asn(("Загварын бүх зөрөө эерэг. Таамаглал бүрд хамгийн бага зөрөөг нэмбэл зөрөөний абсолют утгуудын нийлбэр ихэснэ.",
                "All residuals of a model are positive. If the smallest residual is added to every prediction, the sum of the absolute residuals grows."), 2,
               ("Хамгийн бага зөрөөг $s > 0$ гэе. Шинэ зөрөө бүр $s$-ээр буурах боловч сөрөг болохгүй. Иймд хэмжилт бүрд абсолют утга $s$-ээр багасах тул нийлбэр заавал буурна.",
                "Let the smallest residual be $s > 0$. Every new residual is smaller by $s$ but not negative. So each absolute value falls by $s$, and the sum always gets smaller."),
               ("Зөрөөнүүд $2$, $3$, $5$ гэж аваад засварын дараах зөрөөг бичээрэй.", "Take residuals $2$, $3$, $5$ and write them after the correction."),
               [("$2$, $3$, $5$ гэсэн зөрөө $0$, $1$, $3$ болно. Нийлбэрийг харьцуулаарай.", "Residuals of $2$, $3$, $5$ become $0$, $1$, $3$. Compare the sums."), ("Зөрөө бүр буурах боловч нэг нь ч сөрөг болохгүй тул нийлбэр өсөх тохиолдол байхгүй.", "Every residual falls and none becomes negative, so there is no case where the sum grows.")], ["0 + 1 + 3 < 2 + 3 + 5"])


@E_.kind("reverse", 3, [(2, 1, 3, -1, (1, -1, 0, 1, -1)), (-1, 10, -2, 13, (0, 2, -1, -2, 1)), (4, 0, 3, 5, (2, 0, -1, 1, -2))])
def _(m, b, m2, b2, rq):
    xs = range(1, 6)
    y = [m2 * x + b2 + r for x, r in zip(xs, rq)]
    rp = [v - (m * x + b) for x, v in zip(xs, y)]
    dm, db = m2 - m, b2 - b
    assert all(p - q == dm * x + db for x, p, q in zip(xs, rp, rq))
    t = grid(("$x$", ("$P$-ийн зөрөө", "Residual of $P$"), ("$Q$-ийн зөрөө", "Residual of $Q$")), [list(xs), rp, list(rq)])
    e = lambda u, v: f"$y = {lin(u, v)}$"
    return P(f"Нэг өгөгдөлд $P$ ба $Q$ гэсэн хоёр шугаман загвар тааруулжээ. Өгөгдөл өөрөө алга болсон ч зөрөөний хүснэгт үлджээ. $P$ загвар нь $y = {lin(m, b)}$. $Q$ загварын тэгшитгэлийг бичээрэй. {RES[0]}{t[0]}",
             f"Two linear models $P$ and $Q$ were fitted to the same data. The data are lost, but the table of residuals is left. Model $P$ is $y = {lin(m, b)}$. Write the equation of model $Q$. {RES[1]}{t[1]}",
             e(m2, b2),
             [w(e(m - dm, b - db), "residual-sign", "Зөрөөг таамагласнаас бодитыг хассан гэж үзжээ. Бодит утга нь таамагласан дээр зөрөөг нэмсэн нийлбэр.", "Residuals were read as predicted minus actual. The actual value is the prediction plus the residual."),
              w(e(dm, db), "difference-only", "Энэ бол хоёр загварын ялгавар. Түүнийг $P$ загвар дээр нэмнэ.", "That is the difference of the two models. It has to be added to model $P$."),
              w(e(m, b + db), "constant-only", "Зөвхөн сул гишүүнийг зассан байна. Ялгавар $x$-ээс хамаарна.", "Only the constant term was corrected. The difference depends on $x$.")],
             (f"Бодит утга ижил: $P(x) + r_P = Q(x) + r_Q$. Иймд $Q(x) - P(x) = r_P - r_Q$, утгууд нь {ls(p - q for p, q in zip(rp, rq))} буюу ${lin(dm, db)}$. $Q(x) = {lin(m2, b2)}$.",
              f"The actual values are the same: $P(x) + r_P = Q(x) + r_Q$. So $Q(x) - P(x) = r_P - r_Q$, with the values {ls(p - q for p, q in zip(rp, rq))}, that is ${lin(dm, db)}$. $Q(x) = {lin(m2, b2)}$."),
             ("Хоёр загварт бодит утга ижил. Түүнийг таамаглал ба зөрөөгөөр хоёр янзаар бичээрэй.", "The actual value is the same for both models. Write it in two ways, with predictions and residuals."),
             [f"Eq({m * 1 + b} + ({rp[0]}), {m2 + b2} + ({rq[0]}))", f"Eq({m * 5 + b} + ({rp[4]}), {m2 * 5 + b2} + ({rq[4]}))"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Загвар хаана дуусах вэ?", "Where a model ends"),
          ("Загвар зөвхөн нөхцөл нь биелж байх завсарт хүчинтэй. Тэр завсраас гадуур томьёо тоо өгсөөр байсан ч утга учиргүй.", "A model holds only on the interval where its conditions are met. Outside it the formula still gives numbers, but they mean nothing."),
          ("Загварын хүчинтэй завсар, хэлбэр өөрчлөгдөх агшин, хязгаарын утгыг олох.", "Find the interval where a model holds, the moment it changes form and its limiting value."),
          ("Нөхцөл бүрээс тэнцэтгэл биш бичээд, загвар солигдох цэг дээр утгуудыг тулгана.", "Write an inequality from each condition and match the values where the model changes."))


@F_.kind("modelling", 2, [(9, 36), (12, 48), (15, 90)])
def _(r, k):
    V = Q(4, 3) * r ** 3
    T = V / k
    assert T.q == 1
    e = lambda v: f"$0 \\le t \\le {dec(v)}$"
    return P(f"Бөмбөрцөг хэлбэртэй бөмбөлгийг хоосон байхаас нь эхлэн насосоор хийлнэ. Эзлэхүүн нь секунд бүрд ${k}\\pi$ см³-ээр нэмэгдэх тул $V(t) = {k}\\pi t$. Радиус нь ${r}$ см хүрэхэд насосыг унтраана. Загварын тодорхойлогдох мужийг $a \\le t \\le b$ хэлбэрийн тэнцэтгэл бишээр бичээрэй.".replace("см³-ээр", "см³ хэмжээгээр"),
             f"A round balloon is blown up with a pump, starting empty. Its volume grows by ${k}\\pi$ cm³ every second, so $V(t) = {k}\\pi t$. The pump is switched off when the radius reaches ${r}$ cm. Write the domain of the model as an inequality of the form $a \\le t \\le b$.",
             e(T),
             [w(e(Q(4 * r * r, k)), "surface-for-volume", "Бөмбөрцгийн эзлэхүүний оронд гадаргуугийн талбайг авчээ.", "The surface area of the ball was used in place of its volume."),
              w(e(8 * T), "diameter-for-radius", "Радиусын оронд диаметрийг орлуулжээ. Эзлэхүүн $8$ дахин их гарна.", "The diameter was put in place of the radius. That makes the volume $8$ times as large."),
              w(e(Q(r ** 3, k)), "factor-forgotten", "Эзлэхүүний томьёоны $\\frac{4}{3}$ үржүүлэгчийг мартжээ.", "The factor $\\frac{4}{3}$ of the volume formula was left out.")],
             (f"Радиус ${r}$ см үед $V = \\frac{{4}}{{3}}\\pi \\cdot {r}^3 = {rat(V)}\\pi$ см³. ${k}\\pi t = {rat(V)}\\pi$ тэгшитгэлээс $t = {rat(T)}$. Хугацаа сөрөг биш тул $0 \\le t \\le {rat(T)}$.",
              f"At radius ${r}$ cm the volume is $V = \\frac{{4}}{{3}}\\pi \\cdot {r}^3 = {rat(V)}\\pi$ cm³. The equation ${k}\\pi t = {rat(V)}\\pi$ gives $t = {rat(T)}$. Time is not negative, so $0 \\le t \\le {rat(T)}$."),
             ("Насос унтрах агшинд эзлэхүүн хэд байх вэ?", "What is the volume at the moment the pump is switched off?"),
             [f"Eq(Rational(4,3)*{r}**3, {k}*{T})"])


@F_.kind("multi-step", 2, [(3, 2, 4, 10), (2, 3, 3, 8), (5, 2, 5, 9)])
def _(a, b, s, N):
    v = [a]
    for i in range(1, N + 1):
        v.append(v[-1] * b if i <= s else v[-1] + (a * b ** s - a * b ** (s - 1)))
    top, inc = a * b ** s, a * b ** s - a * b ** (s - 1)
    ans = v[N]
    u = lambda x: (f"${big(x)}$ м²", f"${big(x)}$ m²")
    return P(f"Нуурын усан ургамлын эзэлсэн талбай эхэндээ ${a}$ м² байсан бөгөөд эхний ${s}$ долоо хоногт долоо хоног бүр ${b}$ дахин өсөв. Дараа нь эрчээ алдаж, долоо хоног бүр яг ${s}$ {ord_(s)} долоо хоногт нэмэгдсэн хэмжээгээр л нэмэгдэх болов. Эхнээс нь тоолоход ${N}$ долоо хоногийн дараа талбай хэд болох вэ?",
             f"The plants on a lake covered ${a}$ m² at the start, and in the first ${s}$ weeks the area became ${b}$ times as large every week. Then the growth slowed: every week added exactly as much as week number ${s}$ had added. How large is the area ${N}$ weeks after the start?",
             u(ans),
             [w(u(a * b ** N), "exponential-throughout", f"Илтгэгч загварыг ${N}$ долоо хоногт бүхэлд нь ашиглажээ. Тэр загвар ${s}$ долоо хоногийн дараа хүчингүй.", f"The exponential model was used for all ${N}$ weeks. It holds only for the first ${s}$."),
              w(u(top + (N - s) * top), "value-for-increase", "Долоо хоног бүр нэмэгдлийг биш, бүх талбайг нэмжээ.", "The whole area was added every week in place of the increase."),
              w(u(top + (N - s - 1) * inc), "one-week-short", f"Шугаман хэсэг ${N} - {s}$ долоо хоног үргэлжилнэ. Нэг долоо хоног дутуу байна.", f"The linear part lasts ${N} - {s}$ weeks. One week is missing.")],
             (f"${s}$ долоо хоногийн дараа ${a} \\cdot {b}^{s} = {top}$ м², түүний өмнө ${top // b}$ м² байсан тул сүүлийн нэмэгдэл ${inc}$ м². Үлдсэн ${N - s}$ долоо хоногт шугаман өснө: ${top} + {N - s} \\cdot {inc} = {ans}$ м².",
              f"After ${s}$ weeks the area is ${a} \\cdot {b}^{s} = {top}$ m². A week before it was ${top // b}$ m², so the last increase is ${inc}$ m². For the other ${N - s}$ weeks the growth is linear: ${top} + {N - s} \\cdot {inc} = {ans}$ m²."),
             ("Загвар солигдох үеийн талбай ба хамгийн сүүлийн нэмэгдлийг олоорой.", "Find the area at the moment the model changes, and the last increase before it."),
             [f"Eq({a}*{b}**{s} + {N - s}*({a}*{b}**{s} - {a}*{b}**{s - 1}), {ans})"])


@F_.kind("modelling", 3, [(200, 40, 16), (120, 20, 10), (300, 50, 25)])
def _(N, y, g):
    p = Q(g, y * (N - y))
    ans = p * Q(N, 2) ** 2
    assert max(p * k * (N - k) for k in range(N + 1)) == ans and ans.q == 1
    u = lambda v: (f"${rat(v)}$ м²", f"${rat(v)}$ m²")
    return P(f"${N}$ м² талбайтай цөөрмийг ургамал бүрхэж, S хэлбэрийн муруйгаар өснө. Долоо хоногийн нэмэгдэл нь бүрхсэн $y$ талбай ба сул үлдсэн ${N} - y$ талбайн үржвэрт пропорционал. $y = {y}$ үед долоо хоногийн нэмэгдэл ${g}$ м² байв. Долоо хоногийн нэмэгдэл хамгийн ихдээ хэд хүрэх вэ?",
             f"Plants spread over a pond of ${N}$ m², and their growth follows an S-curve. The weekly increase is proportional to the product of the covered area $y$ and the free area ${N} - y$. When $y = {y}$ the weekly increase was ${g}$ m². What is the greatest value the weekly increase reaches?",
             u(ans),
             [w(u(Q(g * N, 2 * y)), "free-area-ignored", "Нэмэгдлийг зөвхөн бүрхсэн талбайд пропорционал гэж үзжээ. Сул талбай багасна.", "The increase was taken as proportional to the covered area only. The free area shrinks."),
              w(u(N // 2), "area-for-increase", "Энэ бол нэмэгдэл хамгийн их байх үеийн бүрхсэн талбай.", "That is the covered area at which the increase is greatest."),
              w(u(g), "same-increase", f"Ийм нэмэгдэл $y = {N - y}$ үед дахин гарна. Хооронд нь үүнээс их байна.", f"This increase comes back at $y = {N - y}$. Between the two it is larger.")],
             (f"Нэмэгдэл $py({N} - y)$ гэвэл ${big(y * (N - y))}p = {g}$, $p = {rat(p)}$. $y({N} - y)$-ийн график тэгүүд нь $0$ ба ${N}$ байх, доош нээгдсэн парабол, орой нь $y = {N // 2}$ үед. Хамгийн их нэмэгдэл ${rat(p)} \\cdot {N // 2}^2 = {rat(ans)}$ м².",
              f"Let the increase be $py({N} - y)$. Then ${big(y * (N - y))}p = {g}$ and $p = {rat(p)}$. The graph of $y({N} - y)$ is a parabola opening down with zeros $0$ and ${N}$ and vertex at $y = {N // 2}$. The greatest increase is ${rat(p)} \\cdot {N // 2}^2 = {rat(ans)}$ m²."),
             ("Нэмэгдэл нь $y$-ийн ямар функц вэ? Тэгүүдийг нь олоод тэгш хэмийг ашиглаарай.", "What kind of function of $y$ is the increase? Find its zeros and use symmetry."),
             [f"Eq(Rational({p.p},{p.q})*{y}*{N - y}, {g})", f"Eq(Rational({p.p},{p.q})*{N // 2}**2, {ans})"])


@F_.kind("reverse", 3, [(1, 3, Q(4, 100), Q(2, 10)), (Q(1, 2), 4, Q(1, 8), Q(1, 2)), (2, 1, Q(2, 100), Q(1, 10))])
def _(a, p, e, dl):
    a = Q(a)
    assert a * dl ** 2 == e
    m, b = 2 * a * p, -a * p * p
    x = sp.symbols("x")
    assert sp.expand(a * x ** 2 - m * x - b - a * (x - p) ** 2) == 0
    iv = lambda l, r: f"${dec(l)} \\le x \\le {dec(r)}$"
    f = quad(a, 0, 0) if a.q == 1 else "\\frac{x^2}{2}"
    return P(f"$y = {f}$ функцийг $x = {p}$ цэгийн ойролцоо илүү хялбар $y = {lin(m, b)}$ шугаман загвараар солив. Загварын зөрөөний абсолют утга ${dec(e)}$-аас хэтрэхгүй байх бүх $x$-ийг тэнцэтгэл бишээр бичээрэй. Аравтын бутархай эсвэл бүхэл тоо хэрэглэнэ.".replace(f"${dec(e)}$-аас хэтрэхгүй", f"${dec(e)}$ тооноос хэтрэхгүй"),
             f"Near $x = {p}$ the function $y = {f}$ is replaced by the simpler linear model $y = {lin(m, b)}$. Write as an inequality all $x$ for which the absolute value of the residual of the model is at most ${dec(e)}$. Use whole numbers or decimals.",
             iv(p - dl, p + dl),
             [w(iv(p - e, p + e) if e != dl else iv(p, p + e), "root-forgotten", "Зөрөө $x$-ийн зайд биш, зайн квадратад пропорционал. Язгуур аваагүй байна.", "The residual goes with the square of the distance from the point of contact. The root was not taken."),
              w(iv(p, p + dl), "one-side", f"$x = {p}$ цэгийн зүүн талд ч зөрөө ижил бага байна.", f"To the left of $x = {p}$ the residual is just as small."),
              w(iv(p - dl / 2, p + dl / 2), "width-for-distance", f"Завсрын нийт уртыг ${dec(dl)}$ гэж авчээ. ${dec(dl)}$ бол дундаас зах хүртэлх зай.", f"The whole length of the interval was taken as ${dec(dl)}$. But ${dec(dl)}$ is the distance from the middle to an end.")],
             (f"Зөрөө ${f} - ({lin(m, b)}) = {'' if a == 1 else rat(a)}(x - {p})^2$. Энэ нь ${dec(e)}$-аас хэтрэхгүй бол $(x - {p})^2 \\le {dec(dl ** 2)}$, $|x - {p}| \\le {dec(dl)}$. Иймд {iv(p - dl, p + dl)}.".replace(f"${dec(e)}$-аас", f"${dec(e)}$ тооноос"),
              f"The residual is ${f} - ({lin(m, b)}) = {'' if a == 1 else rat(a)}(x - {p})^2$. It is at most ${dec(e)}$ when $(x - {p})^2 \\le {dec(dl ** 2)}$, that is $|x - {p}| \\le {dec(dl)}$. So {iv(p - dl, p + dl)}."),
             ("Функцээс шугаман загварыг хасаад бүтэн квадрат ялгаарай.", "Subtract the linear model from the function and look for a perfect square."),
             [f"Eq({S_(a)}*({S_(p + dl)} - {p})**2, {S_(e)})", f"Eq({S_(a)}*7**2 - ({S_(m)}*7 + ({S_(b)})), {S_(a)}*(7 - {p})**2)"])


@F_.kind("modelling", 3, [(1500, 30), (1000, 25), (1800, 40)])
def _(hour, mi):
    ok = [t for t in range(1, 5000) if mi * t <= hour * ceil(Q(t, 60))]
    ans = ok[-1]
    r = Q(hour, mi)
    assert r.q == 1
    k = -(-ans // 60)
    eq = next(j for j in range(1, 100) if r * j <= 60 * (j - 1))
    u = lambda v: (f"${v}$ минут", f"${v}$ minutes")
    return P(f"$A$ зогсоол эхэлсэн цаг бүрд ${hour}$ ₮ авдаг: жишээлбэл $61$ минут зогсвол $2$ цагийн төлбөр төлнө. $B$ зогсоол минут тутамд ${mi}$ ₮ авдаг. Бүхэл минутаар зогсоход $B$ нь $A$-аас үнэтэй биш байх хамгийн урт хугацаа хэдэн минут вэ?",
             f"Car park $A$ takes ${hour}$ ₮ for every hour that has begun: for $61$ minutes, for example, one pays for $2$ hours. Car park $B$ takes ${mi}$ ₮ a minute. Parking is counted in whole minutes. What is the longest time for which $B$ is not dearer than $A$?",
             u(ans),
             [w(u(r), "first-hour-only", "Зөвхөн эхний цагийг шалгажээ. Шинэ цаг эхлэхэд $A$ зогсоолын төлбөр үсэрч, $B$ дахин хямд болно.", "Only the first hour was tested. When a new hour begins, the fee of $A$ jumps and $B$ can be cheaper again."),
              w(u(60 * (eq - 1)), "previous-step", f"${60 * (eq - 1)}$ дэх минутад $A$-д яг ${eq - 1}$ цагийн төлбөр төлнө. Энэ үед $B$ үнэтэй.".replace(f"${60 * (eq - 1)}$ дэх минутад", f"Яг ${60 * (eq - 1)}$ минут зогсвол"), f"For exactly ${60 * (eq - 1)}$ minutes one pays for ${eq - 1}$ hours at $A$. There $B$ is dearer."),
              w(u(ans + 1), "one-too-many", "Нэг минут илүү байна. Энэ үед $B$ аль хэдийн үнэтэй болсон.", "That is one minute too many. There $B$ is already dearer.")],
             (f"Нийт $t$ минут зогссон гэе. $n$ дэх цагт $A$ зогсоолын төлбөр ${hour}n$, $B$ зогсоолынх ${mi}t$. $B$ үнэтэй биш байхын тулд $t \\le {rat(r)}n$. Мөн $n$ дэх цаг $t > 60(n - 1)$ үед эхэлнэ. Хоёулаа биелэхийн тулд ${rat(r)}n > 60(n - 1)$, хамгийн их нь $n = {k}$. Тэгвэл $t = {rat(r)} \\cdot {k} = {ans}$.",
              f"Let the parking time be $t$ minutes. In hour number $n$ the fee at $A$ is ${hour}n$ and at $B$ it is ${mi}t$. $B$ is not dearer when $t \\le {rat(r)}n$. Hour number $n$ begins when $t > 60(n - 1)$. Both can hold only if ${rat(r)}n > 60(n - 1)$, and the greatest one is $n = {k}$. Then $t = {rat(r)} \\cdot {k} = {ans}$."),
             ("Цаг бүрийг тусад нь авч үзээрэй: $n$ дэх цагийн дотор $B$ хэдэн минут хүртэл үнэтэй биш вэ?", "Take the hours one by one: up to how many minutes is $B$ not dearer within hour number $n$?"),
             [f"{mi}*{ans} <= {hour}*{k}", f"{mi}*{ans + 1} > {hour}*ceiling(Rational({ans + 1},60))"])


@F_.kind("compare", 3, [(100, 2, 1), (300, 4, 2), (700, 8, 3)])
def _(p, g, j):
    ex, ru = Q(1, j), Q(70, p)
    assert Q(100 + p, 100) == g == 2 ** j
    ans = ex - ru
    u = lambda v: (f"${rat(v)}$ хоног", f"${rat(v)}$ {'day' if abs(v) <= 1 else 'days'}")
    return P(f"Өдөр бүр $p\\%$ өсдөг хэмжигдэхүүн ойролцоогоор $\\frac{{70}}{{p}}$ хоногт хоёр дахин болно гэсэн дүрэм бага $p$-д сайн ажилладаг. Нэг төрлийн бактерийн тоо өдөр бүр ${p}\\%$ өсдөг, өсөлт нь илтгэгч функц. Энэ дүрэм хоёр дахин болох жинхэнэ хугацаанаас хэдэн хоногоор бага хугацаа өгөх вэ? Бутархайгаар бичээрэй.",
             f"By a rule that works well for small $p$, a quantity growing by $p\\%$ a day doubles in about $\\frac{{70}}{{p}}$ days. The number of some bacteria grows by ${p}\\%$ a day, and the growth is exponential. By how many days is the time from the rule less than the true doubling time? Write a fraction.",
             u(ans),
             [w(u(ru), "rule-value", "Энэ бол дүрмийн өгсөн хугацаа өөрөө.", "That is the time given by the rule itself."),
              w(u(1 / ex - ru if j > 1 else ex + ru), "wrong-true-time", "Жинхэнэ хугацааг буруу тооцжээ. Нэг хоногт хэд дахин өсөхийг $2$-ын зэрэг болгож бичээрэй.", "The true time is wrong. Write the factor for one day as a power of $2$."),
              w(u(ex), "true-time", "Энэ бол жинхэнэ хугацаа. Хоёр хугацааны ялгаврыг асуусан.", "That is the true time. The question asks for the difference of the two times."),
              w(u(-ans), "order-of-subtraction", "Хасах дараалал эсрэг байна.", "The order of the subtraction is reversed.")],
             (f"${p}\\%$ өсөхөд хэмжигдэхүүн $1 + {rat(Q(p, 100))} = {g}$ дахин болно, ${g} = 2^{j}$. Иймд хоёр дахин болох хугацаа ${rat(ex)}$ хоног. Дүрмээр $\\frac{{70}}{{{p}}} = {rat(ru)}$ хоног. Ялгавар ${rat(ex)} - {rat(ru)} = {rat(ans)}$ хоног.",
              f"A growth of ${p}\\%$ means a factor of $1 + {rat(Q(p, 100))} = {g}$, and ${g} = 2^{j}$. So the true doubling time is ${rat(ex)}$ day. The rule gives $\\frac{{70}}{{{p}}} = {rat(ru)}$ day. The difference is ${rat(ex)} - {rat(ru)} = {rat(ans)}$ day."),
             (f"Нэг хоногийн өсөлтийн үржүүлэгчийг олоорой. ${p}\\%$ өсөх нь ${rat(Q(p, 100))}$ дахин болохоос өөр.", f"Find the growth factor for one day. Growing by ${p}\\%$ is not the same as becoming ${rat(Q(p, 100))}$ times as large."),
             [f"Eq({g}**Rational(1,{j}), 2)", f"Eq(Rational(1,{j}) - Rational(70,{p}), Rational({ans.p},{ans.q}))"])


@F_.kind("reverse", 3, [(60, 4, 2, 6), (80, 6, 2, 10), (90, 5, 1, 10)])
def _(a, b, x1, x2):
    f = lambda x: Q(a * x, x + b)
    y1, y2 = f(x1), f(x2)
    assert y1.q == y2.q == 1
    sol = sp.solve([sp.Symbol("a") * x1 - y1 * (x1 + sp.Symbol("b")), sp.Symbol("a") * x2 - y2 * (x2 + sp.Symbol("b"))], dict=True)
    assert list(sol[0].values()) == [a, b]
    u = lambda v: (f"${rat(v)}$ г", f"${rat(v)}$ g")
    return P(f"Аквариумд өдөрт $x$ зуун грамм тэжээл хийхэд загаснууд түүний $y$ граммыг нь иддэг бөгөөд $y = \\frac{{ax}}{{x + b}}$ загвар тохирно. Энд $a > 0$, $b > 0$. $x = {x1}$ үед $y = {rat(y1)}$, $x = {x2}$ үед $y = {rat(y2)}$. Тэжээлийг хэчнээн их өгсөн ч $y$ ямар утгаас хэтрэхгүй вэ? Хамгийн бага ийм утгыг олоорой.",
             f"The fish in a tank are given $x$ hundred grams of food a day and eat $y$ grams of it. The model $y = \\frac{{ax}}{{x + b}}$ fits, where $a > 0$ and $b > 0$. At $x = {x1}$ we have $y = {rat(y1)}$, and at $x = {x2}$ we have $y = {rat(y2)}$. However much food is given, $y$ does not pass a certain value. Find the least such value.",
             u(a),
             [w(u(2 * y2), "double", "Хоёр дахь утгыг хоёр дахин авчээ. Үүнийг батлах зүйл алга.", "The second value was doubled. Nothing in the model supports this."),
              w(u(b), "b-for-a", f"Энэ бол $b$. $x = b$ үед $y$ хязгаарынхаа хагаст хүрнэ.", "That is $b$. At $x = b$ the value of $y$ is half its limit."),
              w(u(y1 + y2), "sum", "Хоёр утгыг нэмжээ. Загварын $a$, $b$ тогтмолыг олоорой.", "The two values were added. Find the constants $a$ and $b$ of the model.")],
             (f"${'' if x1 == 1 else x1}a = {rat(y1)}({x1} + b)$, ${x2}a = {rat(y2)}({x2} + b)$. Эндээс $a = {rat(y1 / x1)}({x1} + b) = {rat(y2 / x2)}({x2} + b)$, $b = {b}$, $a = {a}$. $\\frac{{x}}{{x + {b}}}$ нь $1$-ээс бага бөгөөд $x$ ихсэхэд $1$ рүү ойртох тул $y$ нь ${a}$ рүү ойртоно.",
              f"${'' if x1 == 1 else x1}a = {rat(y1)}({x1} + b)$ and ${x2}a = {rat(y2)}({x2} + b)$. So $a = {rat(y1 / x1)}({x1} + b) = {rat(y2 / x2)}({x2} + b)$, which gives $b = {b}$ and $a = {a}$. $\\frac{{x}}{{x + {b}}}$ is less than $1$ and approaches $1$ as $x$ grows, so $y$ approaches ${a}$."),
             ("Хоёр хэмжилтээс $a$, $b$-г олоорой. $x$ маш их үед $\\frac{x}{x + b}$ ямар тоо руу ойртох вэ?", "Find $a$ and $b$ from the two readings. What number does $\\frac{x}{x + b}$ approach for very large $x$?"),
             [f"Eq(Rational({a * x1},{x1 + b}), {y1})", f"Eq(Rational({a * x2},{x2 + b}), {y2})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Хөдөлгөөн, зай, давтагдах өөрчлөлт", "Motion, distance and repeated change"),
         ("Геометр, хөдөлгөөн, давталтаас гарсан хэмжигдэхүүн ямар гэр бүлд хамаарахыг эхлээд тогтооно.", "For a quantity that comes from geometry, motion or repetition, first settle which family it belongs to."),
         ("Нөхцөлөөс функцийн гэр бүлийг гаргаж, түүгээр утга ба томьёо олох.", "Derive the family from the situation and use it to find values and formulas."),
         ("Хэмжигдэхүүнийг квадрат зэрэгт дэвшүүлэх, хуваах, үеэр нь шилжүүлэх нь танил функц өгөх эсэхийг шалгана.", "Test whether squaring, dividing or shifting by a period turns the quantity into a familiar function."))


@G.kind("modelling", 3, [(30, 25, 40, 5, 24, -18), (25, 17, 39, 4, 15, -20), (60, 50, 80, 20, 48, -36)])
def _(d0, d1, d2, T, h, x0):
    s2 = d0 ** 2 - 2 * d1 ** 2 + d2 ** 2
    st = sp.sqrt(Q(s2, 2))
    assert st.is_Integer and all((x0 + i * st) ** 2 + h * h == dd ** 2 for i, dd in enumerate((d0, d1, d2)))
    v = Q(st, T)
    u = lambda x: (f"${dec(x)}$ м/с", f"${dec(x)}$ m/s")
    return P(f"{'Гүйгч' if v < 6 else 'Дугуйчин'} шулуун замаар тогтмол хурдтай явна. Замаас зайтай ургасан модноос түүн хүртэлх зайг ${T}$ секундийн зайтай гурван удаа хэмжихэд ${d0}$ м, ${d1}$ м, ${d2}$ м байв. Хурдыг нь аравтын бутархай эсвэл бүхэл тоогоор олоорой.",
             f"{'A runner' if v < 6 else 'A cyclist'} moves along a straight road at constant speed. The distance from a tree away from the road was measured three times at intervals of ${T}$ seconds: ${d0}$ m, ${d1}$ m and ${d2}$ m. Find the speed as a whole number or a decimal.",
             u(v),
             [w(u(Q(d2 - d1, T)), "distance-to-tree", "Мод хүртэлх зайн өөрчлөлтийг туулсан зам гэж үзжээ. Мод зам дээр байхгүй.", "The change of the distance to the tree was taken for the distance covered. The tree is not on the road."),
              w(u(2 * v), "two-intervals", f"${2 * st}$ м замыг хоёр завсарт туулна. Хугацааг нэг завсраар авчээ.", f"${2 * st}$ m are covered in two intervals, but the time of one was used."),
              w(u(Q(d0 + d2, 2 * T)), "mean-distance", "Эхний ба сүүлийн зайн дунджийг хугацаанд хуваажээ.", "The mean of the first and the last distance was divided by the time.")],
             (f"Нэг завсарт туулсан замыг $s$ гэе. Мод хүртэлх зайн квадрат нь Пифагорын теоремоор хугацааны квадрат функц, түүний хоёрдугаар эрэмбийн ялгавар $2s^2$. ${d0}^2 - 2 \\cdot {d1}^2 + {d2}^2 = {s2}$ тул $s^2 = {s2 // 2}$, $s = {st}$ м. Хурд ${st} \\div {T} = {dec(v)}$ м/с.",
              f"Let $s$ be the distance covered in one interval. By the Pythagorean theorem the square of the distance to the tree is a quadratic function of time, and its second difference is $2s^2$. ${d0}^2 - 2 \\cdot {d1}^2 + {d2}^2 = {s2}$, so $s^2 = {s2 // 2}$ and $s = {st}$ m. The speed is ${st} \\div {T} = {dec(v)}$ m/s."),
             ("Зай өөрөө биш, зайн квадрат нь хугацааны танил функц болно.", "It is not the distance but its square that is a familiar function of time."),
             [f"Eq({d0}**2 - 2*{d1}**2 + {d2}**2, 2*{st}**2)", f"Eq(({x0})**2 + {h}**2, {d0}**2)", f"Eq(({x0} + 2*{st})**2 + {h}**2, {d2}**2)"])


@G.kind("compare", 2, [((2, 36), (3, 16), 6, 2), ((2, 36), (3, 24), 6, 1), ((4, 30), (9, 20), 36, 0)])
def _(p, q, X, k):
    pw = {0: Q(1, 2), 1: 1, 2: 2}
    c = [sp.nsimplify(p[1] * sp.Integer(p[0]) ** pw[j]) for j in range(3)]
    fit = [j for j in range(3) if sp.simplify(c[j] / sp.Integer(q[0]) ** pw[j] - q[1]) == 0]
    assert fit == [k]
    val = lambda j: sp.nsimplify(q[1] * (Q(q[0], X)) ** pw[j])
    ans = val(k)
    tx = ["\\frac{a}{\\sqrt{x}}", "\\frac{a}{x}", "\\frac{a}{x^2}"]
    return P(f"$y = \\frac{{a}}{{\\sqrt{{x}}}}$, $y = \\frac{{a}}{{x}}$, $y = \\frac{{a}}{{x^2}}$ гурван загварын нэг нь л хоёр хэмжилтэд хоёуланд нь яг таарна: $x = {p[0]}$ үед $y = {p[1]}$, $x = {q[0]}$ үед $y = {q[1]}$. Тэр загвараар $x = {X}$ үеийн $y$-г олоорой.",
             f"Only one of the three models $y = \\frac{{a}}{{\\sqrt{{x}}}}$, $y = \\frac{{a}}{{x}}$, $y = \\frac{{a}}{{x^2}}$ fits both readings exactly: $y = {p[1]}$ at $x = {p[0]}$ and $y = {q[1]}$ at $x = {q[0]}$. Use that model to find $y$ at $x = {X}$.",
             n(ans),
             [*[w(n(val(j)),"wrong-power", f"$y = {tx[j]}$ загварыг ашиглажээ. Энэ нь нэг хэмжилтэд л таарна.", f"The model $y = {tx[j]}$ was used. It fits only one of the readings.") for j in range(3) if j != k],
              w(q[1] + Q(q[1] - p[1], q[0] - p[0]) * (X - q[0]), "straight-line", "Хоёр хэмжилтээр шулуун татжээ. Гурван загварын нэг нь ч шугаман биш.", "A straight line was drawn through the readings. None of the three models is linear.")],
             (f"$x$ нь ${rat(Q(q[0], p[0]))}$ дахин өсөхөд $y$ нь ${rat(Q(p[1], q[1]))}$ дахин багассан. Энэ нь $y = {tx[k]}$ загварт таарна, $a = {sx(c[k])}$. $x = {X}$ үед $y = {sx(ans)}$.",
              f"When $x$ grew ${rat(Q(q[0], p[0]))}$ times, $y$ became ${rat(Q(p[1], q[1]))}$ times smaller. This fits $y = {tx[k]}$ with $a = {sx(c[k])}$. At $x = {X}$ we get $y = {sx(ans)}$."),
             ("Загвар бүрд $a$-г хоёр хэмжилтээс тус тусад нь олоорой. Зөв загварт хоёр удаа ижил $a$ гарна.", "For each model find $a$ from the two readings separately. The right model gives the same $a$ twice."),
             [f"Eq({p[1]}*{p[0]}**({pw[k]}), {q[1]}*{q[0]}**({pw[k]}))", f"Eq({p[1]}*{p[0]}**({pw[k]})/{X}**({pw[k]}), {ans})"])


@G.kind("figure", 3, [((10, 16, 6, 8), 2, 11, (0, 26), 2), ((6, 12, 14, 8), 1, 15, (0, 18), 2), ((22, 18, 12, 20), -1, 12, (0, 24), 2)])
def _(base, m, X, gy, ys):
    val = lambda t: base[(t - 1) % 4] + 4 * m * ((t - 1) // 4)
    pts = [(t, val(t)) for t in range(1, 7)]
    ans = val(X)
    j = (X - 1) % 4 + 1
    c = (X - j) // 4
    # trend + pattern: the pattern part repeats
    assert all(val(t) - m * t == val(t + 4) - m * (t + 4) for t in range(1, 20))
    assert pts[4][1] - pts[0][1] == 4 * m == pts[5][1] - pts[1][1]
    return P(f"Дэлгүүрийн улирлын борлуулалт $y$ (сая ₮) нь шугаман функц ба $4$ улирал тутамд яг давтагдах өөрчлөлтийн нийлбэр. Зурагт эхний $6$ улирлын борлуулалтыг цэгээр тэмдэглэв, $x$ нь улирлын дугаар. ${X}$ {ord_(X)} улирлын борлуулалтыг энэ загвараар олоорой.",
             f"The sales $y$ of a shop in one quarter of a year (millions of ₮) are the sum of a linear function and a change that repeats exactly every $4$ quarters. The points in the figure show the sales of the first $6$ quarters, and $x$ is the number of the quarter. Use this model to find the sales of quarter number ${X}$.",
             (f"${ans}$ сая ₮", f"${ans}$ million ₮"),
             [w((f"${val(j)}$ сая ₮", f"${val(j)}$ million ₮"), "trend-forgotten", "Давтагдах хэсгийг л авч, шугаман өөрчлөлтийг мартжээ.", "Only the repeating part was used. The linear change was left out."),
              w((f"${val(6) + m * (X - 6)}$ сая ₮", f"${val(6) + m * (X - 6)}$ million ₮"), "season-forgotten", f"$6$ дугаар улирлаас шулуунаар үргэлжлүүлжээ. ${X}$ ба $6$ дугаар улирал давталтын өөр байранд байна.", f"The line was continued from quarter $6$. Quarters ${X}$ and $6$ are at different places of the cycle."),
              w((f"${val(j) + m * (X - j) // 2}$ сая ₮", f"${val(j) + m * (X - j) // 2}$ million ₮"), "half-the-trend", "Шугаман өөрчлөлтийн зөвхөн хагасыг нэмжээ. Хэдэн бүтэн давталт өнгөрснийг тоолоорой.", "Only half of the linear change was added. Count how many whole cycles have passed.")],
             (f"$1$ ба $5$ дугаар улирал давталтын нэг байранд тул ялгавар нь ${4 * m}$ зөвхөн шугаман хэсгээс гарна. ${X}$ {ord_(X)} улирал ${j}$ {ord_(j)} улиралтай нэг байранд, хооронд нь ${c}$ давталт бий. ${val(j)} + {c} \\cdot {f'({4 * m})' if m < 0 else 4 * m} = {ans}$ сая ₮.",
              f"Quarters $1$ and $5$ are at the same place of the cycle, so their difference ${4 * m}$ comes from the linear part alone. Quarter ${X}$ is at the same place as quarter ${j}$, with ${c}$ cycles between them. ${val(j)} + {c} \\cdot {f'({4 * m})' if m < 0 else 4 * m} = {ans}$ million ₮."),
             ("Давталтын нэг байранд байгаа хоёр улирлыг харьцуулаарай. Ингэвэл давтагдах хэсэг хасагдана.", "Compare two quarters at the same place of the cycle. Then the repeating part cancels."),
             [f"Eq({val(j)} + {c}*({pts[4][1]} - {pts[0][1]}), {ans})"],
             fig=plane(x=(0, 8), y=gy, xStep=1, yStep=ys, data=True, xLabel="x", yLabel="y", points=pts))


@G.kind("reverse", 3, [(2, Q(3, 2), 4, 9, 16), (6, Q(1, 3), 8, 27, 64), (5, Q(2, 3), 8, 27, 64)])
def _(a, p, x1, x2, X):
    f = lambda x: sp.nsimplify(a * sp.Integer(x) ** p)
    y1, y2, ans = f(x1), f(x2), f(X)
    assert all(v.is_Integer for v in (y1, y2, ans))
    r = Q(y2, y1)
    root = 2 if p.q == 2 else 3
    b1, b2 = round(x1 ** (1 / root)), round(x2 ** (1 / root))
    return P(f"$y = ax^p$ загварт $a$, $p$ эерэг тоо, $p$ бүхэл биш байж болно. $x = {x1}$ үед $y = {y1}$, $x = {x2}$ үед $y = {y2}$. $x = {X}$ үеийн $y$-г олоорой.",
             f"In the model $y = ax^p$ the numbers $a$ and $p$ are positive, and $p$ need not be whole. $y = {y1}$ at $x = {x1}$ and $y = {y2}$ at $x = {x2}$. Find $y$ at $x = {X}$.",
             n(ans),
             [w(Q(y2 * X, x2), "proportional", "$y$-г $x$-д пропорционал гэж үзжээ. Энэ нь $p = 1$ үед л зөв.", "$y$ was taken as proportional to $x$. That is right only for $p = 1$."),
              w(y2 * r, "same-factor", f"$y$-г дахин ${rat(r)}$ дахин өсгөжээ. $x$ энэ удаад өмнөхөөсөө өөр үржүүлэгчээр өссөн.", f"$y$ was multiplied by ${rat(r)}$ once more. This time $x$ grew by a different factor."),
              w(ans / a, "a-forgotten", "$a$ үржүүлэгчийг мартжээ.", "The factor $a$ was left out.")],
             (f"$x$ нь $\\frac{{{x2}}}{{{x1}}} = \\left(\\frac{{{b2}}}{{{b1}}}\\right)^{root}$ дахин өсөхөд $y$ нь ${rat(r)}$ дахин өссөн. Иймд $p = {rat(p)}$, $a = {a}$. $y = {a} \\cdot {X}^{{{rat(p)}}} = {ans}$.",
              f"When $x$ grew $\\frac{{{x2}}}{{{x1}}} = \\left(\\frac{{{b2}}}{{{b1}}}\\right)^{root}$ times, $y$ grew ${rat(r)}$ times. So $p = {rat(p)}$ and $a = {a}$. $y = {a} \\cdot {X}^{{{rat(p)}}} = {ans}$."),
             ("Хоёр тэгшитгэлийг хуваагаарай. Хоёр талын бутархайг нэг суурьтай зэрэг болгож бичнэ.", "Divide the two equations. Write the fractions on both sides as powers of the same base."),
             [f"Eq({a}*{x1}**Rational({p.p},{p.q}), {y1})", f"Eq({a}*{x2}**Rational({p.p},{p.q}), {y2})", f"Eq({a}*{X}**Rational({p.p},{p.q}), {ans})"])


@G.kind("figure", 2, [(15, 24, 60, 21), (6, 10, 120, 14), (16, 21, 60, 19)])
def _(u, v, al, w_):
    assert u * u + v * v - 2 * u * v * sp.cos(sp.pi * Q(al, 180)) == w_ * w_
    for t in (.5, 1, 2.5):
        A_, B_ = (u * t, 0), (v * t * cos(radians(al)), v * t * sin(radians(al)))
        near(sqrt((A_[0] - B_[0]) ** 2 + (A_[1] - B_[1]) ** 2), w_ * t)
    who = ("хоёр дугуйчин", "Two cyclists") if u > 10 else ("алхаж яваа хүн, гүйгч хоёр", "A walker and a runner")
    k = 5 / max(u, v)
    pts = {"O": (0, 0), "A": (u * k, 0), "B": (v * k * cos(radians(al)), v * k * sin(radians(al)))}
    e = lambda s: f"$s = {s}$"
    return P(f"Зурагт $O$ уулзвараас гарсан хоёр шулуун замыг үзүүлэв, тэдгээрийн хоорондох өнцөг ${al}^\\circ$. {who[0].capitalize()} $O$-оос зэрэг гарч, нэг нь $OA$ замаар ${u}$ км/цаг, нөгөө нь $OB$ замаар ${v}$ км/цаг хурдтай явна. $t$ цагийн дараах хоорондын зай $s$ (км)-ийг $t$-ээр илэрхийлсэн томьёог бичээрэй.".replace("$s$ (км)-ийг", "$s$ километрийг"),
             f"The figure shows two straight roads from the crossing $O$ with an angle of ${al}^\\circ$ between them. {who[1]} leave $O$ at the same time, one along $OA$ at ${u}$ km/h, the other along $OB$ at ${v}$ km/h. Write the formula that gives the distance $s$ in kilometres between them after $t$ hours, in terms of $t$.",
             e(f"{w_}t"),
             [w(e(f"{u + v}t"), "opposite-directions", "Хурдуудыг нэмжээ. Энэ нь эсрэг зүгт явахад л зөв.", "The speeds were added. That is right only for opposite directions."),
              w(e(f"{abs(v - u)}t"), "same-direction", "Хурдуудыг хасжээ. Энэ нь нэг зүгт явахад л зөв.", "The speeds were subtracted. That is right only for the same direction."),
              w(e(f"{w_}t^2"), "square-kept", "Косинусын теоремд $s^2$ нь $t^2$-д пропорционал. Язгуур авбал $s$ нь $t$-д пропорционал.", "In the law of cosines $s^2$ is proportional to $t^2$. After taking the root, $s$ is proportional to $t$.")],
             (f"Косинусын теоремоор $s^2 = ({u}t)^2 + ({v}t)^2 - 2 \\cdot {u}t \\cdot {v}t \\cdot \\cos {al}^\\circ = {w_ ** 2}t^2$. $t \\ge 0$ тул $s = {w_}t$. Квадратууд байсан ч загвар шугаман.",
              f"By the law of cosines $s^2 = ({u}t)^2 + ({v}t)^2 - 2 \\cdot {u}t \\cdot {v}t \\cdot \\cos {al}^\\circ = {w_ ** 2}t^2$. Since $t \\ge 0$, $s = {w_}t$. In spite of the squares the model is linear."),
             ("$t$ цагийн дараах хоёр талыг $t$-ээр бичээд косинусын теорем хэрэглээрэй.", "Write the two sides after $t$ hours in terms of $t$ and use the law of cosines."),
             [f"Eq({u}**2 + {v}**2 - 2*{u}*{v}*cos(pi*Rational({al},180)), {w_}**2)"],
             fig=geo_fig(pts, [seg("O", "A"), seg("O", "B"), ang("O", "A", "B", f"{al}°")], show=("O", "A", "B"), height=170))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Загварыг шалгах", "Putting a model to the test"),
         ("Загвар зөвхөн мэдэгдэж байгаа цэгт таарах нь хангалтгүй. Түүнийг өөр цэг, өөр нэгж, өөр нөхцөлд шалгана.", "It is not enough that a model fits the known points. It is tested at other points, in other units and under other conditions."),
         ("Загварын алдааг олж, тэгш хэм, хувь, магадлалтай холбон дүгнэх.", "Find the faults of a model and judge it with symmetry, percentages and probability."),
         ("Загвар ба бодит байдлыг өгөгдөлд ороогүй нэг цэг дээр харьцуулна.", "Compare the model with reality at a point that is not among the data."))


@H.kind("find-the-mistake", 3, [(2, -1, 3, 5), (3, 1, 2, 6), (-1, 8, 4, 5)])
def _(a, b, c, X):
    f = lambda x: a * x * x + b * x + c
    g = lambda x: 2 * a * x * x + (b - a) * x + c
    assert g(0) == f(0) and g(1) == f(1) and g(2) != f(2)
    ans = f(X) - g(X)
    assert ans == -a * X * (X - 1)
    t = table(("$x$", "$y$"), [(n(i), n(f(i))) for i in range(5)])
    return P(f"Хүснэгтэд квадрат функцийн утгууд байна. Сарнай хоёрдугаар эрэмбийн ялгавар ${2 * a}$ гэж зөв олоод, түүнийгээ $x^2$-ийн коэффициент болгов. Дараа нь $x = 0$, $x = 1$ үеийн утгад тааруулж $y = {quad(2 * a, b - a, c)}$ загвар бичжээ. Функцийн $x = {X}$ үеийн жинхэнэ утгад түүний загварын зөрөө хэд вэ? {RES[0]}{t}",
             f"The table holds values of a quadratic function. Sarnai found correctly that the second difference is ${2 * a}$, but used it as the coefficient of $x^2$. Then she matched the values at $x = 0$ and $x = 1$ and wrote the model $y = {quad(2 * a, b - a, c)}$. What is the residual of her model for the true value of the function at $x = {X}$? {RES[1]}{t}",
             n(ans),
             [w(-ans, "residual-sign", "Тэмдэг эсрэг байна. Бодит утгаас таамагласныг хасна.", "The sign is reversed. Subtract the prediction from the actual value."),
              w(f(X), "true-value", f"Энэ бол функцийн $x = {X}$ үеийн жинхэнэ утга.", f"That is the true value of the function at $x = {X}$."),
              w(g(X), "predicted-value", "Энэ бол Сарнайн загварын таамагласан утга.", "That is the value her model predicts.")],
             (f"Алхам $1$ үед хоёрдугаар эрэмбийн ялгавар $2a = {2 * a}$ тул $a = {a}$, жинхэнэ функц $y = {quad(a, b, c)}$. $x = {X}$ үед жинхэнэ утга ${f(X)}$, загварынх ${g(X)}$. Зөрөө ${f(X)} - {f'({g(X)})' if g(X) < 0 else g(X)} = {ans}$.",
              f"For steps of $1$ the second difference is $2a = {2 * a}$, so $a = {a}$ and the true function is $y = {quad(a, b, c)}$. At $x = {X}$ the true value is ${f(X)}$ and the model gives ${g(X)}$. The residual is ${f(X)} - {f'({g(X)})' if g(X) < 0 else g(X)} = {ans}$."),
             ("Эхлээд жинхэнэ функцийн томьёог олоорой. Хоёрдугаар эрэмбийн ялгавар $a$-тай яаж холбогдох вэ?", "Find the formula of the true function first. How is the second difference tied to $a$?"),
             [f"Eq(({a})*{X}**2 + ({b})*{X} + {c} - (({2 * a})*{X}**2 + ({b - a})*{X} + {c}), {ans})", f"Eq({f(0)} - 2*{f(1)} + {f(2)}, {2 * a})"])


@H.kind("explain", 3, [25, 50, 100])
def _(s):
    k = Q(9, 5)
    ans = s * k ** 2
    r = (3, -4) if s == 25 else (5, -5) if s == 50 else (6, -8)
    C0 = (10, 20)
    F0 = lambda c: k * c + 32
    assert sum(v * v for v in r) == s and sum((F0(c + v) - F0(c)) ** 2 for c, v in zip(C0, r)) == ans
    return P(f"Загвар агаарын температурыг °C-аар таамаглана. Зөрөөнүүдийн квадратын нийлбэр ${s}$ байв. Бүх бодит утга ба таамаглалыг $F = 1.8C + 32$ томьёогоор °F рүү шилжүүлэв, энд $C$ нь °C-аар, $F$ нь °F-аар илэрхийлсэн температур. Шинэ зөрөөнүүдийн квадратын нийлбэрийг олоорой.".replace("°C-аар", "°C нэгжээр").replace("°F-аар", "°F нэгжээр"),
             f"A model predicts the air temperature in °C. The sum of the squares of its residuals was ${s}$. All the actual values and all the predictions were changed to °F with the formula $F = 1.8C + 32$, where $C$ is the temperature in °C and $F$ in °F. Find the sum of the squares of the new residuals.",
             d(ans),
             [w(d(s * k), "factor-not-squared", "$1.8$ үржүүлэгчийг нэг л удаа хэрэглэжээ. Зөрөөг квадрат зэрэгт дэвшүүлэхэд үржүүлэгч ч квадрат зэрэгт дэвшинэ.", "This multiplies by $1.8$ only once. When a residual is squared, the factor is squared too."),
              w(d(s * k + 32), "formula-on-the-sum", "Нийлбэрт температурын томьёог шууд хэрэглэжээ. Нийлбэр өөрөө температур биш.", "The temperature formula was used on the sum. The sum is not a temperature."),
              w(d(ans + 32), "shift-kept", "$32$ бодит утга, таамаглал хоёрт хоёуланд нь нэмэгдэх тул зөрөөнд хасагдана.", "The $32$ is added to both the actual value and the prediction, so it cancels in the residual.")],
             (f"Шинэ зөрөө $(1.8y + 32) - (1.8\\hat{{y}} + 32) = 1.8(y - \\hat{{y}})$. $32$ хасагдана. Квадрат бүр $1.8^2 = 3.24$ дахин өсөх тул нийлбэр ${s} \\cdot 3.24 = {dec(ans)}$.",
              f"A new residual is $(1.8y + 32) - (1.8\\hat{{y}} + 32) = 1.8(y - \\hat{{y}})$. The $32$ cancels. Every square becomes $1.8^2 = 3.24$ times as large, so the sum is ${s} \\cdot 3.24 = {dec(ans)}$."),
             ("Нэг хэмжилтийн шинэ зөрөөг хуучин зөрөөгөөр нь илэрхийлээрэй.", "Express the new residual of one reading with its old residual."),
             [f"Eq({s}*Rational(18,10)**2, {S_(ans)})"])


@H.kind("figure", 3, [(12, 180), (10, 120), (6, 90)])
def _(r, al):
    true = sp.simplify(2 * r * sp.sin(sp.pi * Q(al, 360)))
    pred = Q(r * al, 60)
    ans = true - pred
    near(2 * r * sin(radians(30)), r)
    lt = lambda v: {(12, 180): "", (10, 120): "\\sqrt{3}", (6, 90): "\\sqrt{2}"}[(r, al)]
    root = lt(0)
    T = f"{true}" if not root else f"{r}{root}"
    show = (lambda s: f"${ans}$" if s == 1 else f"${-ans}$") if not root else (lambda s: f"${T} - {rat(pred)}$" if s == 1 else f"${rat(pred)} - {T}$")
    c = 50
    pt_ = lambda a: (r * cos(radians(a)), r * sin(radians(a)))
    u = lambda s: (s + " см", s + " cm")
    return P(f"Зурагт радиус нь ${r}$ см тойрог, $\\alpha = \\angle AOB$ төв өнцөг байна. $\\alpha = 60^\\circ$ үед $AB$ хөвч ${r}$ см. Билгүүн $AB$ хөвчийн урт $\\alpha$ өнцөгт пропорционал гэсэн загвар зохиов. $\\alpha = {al}^\\circ$ үед түүний загварын зөрөөг яг утгаар нь олоорой. {RES[0]}",
             f"The figure shows a circle with radius ${r}$ cm and the central angle $\\alpha = \\angle AOB$. For $\\alpha = 60^\\circ$ the chord $AB$ is ${r}$ cm. Bilguun made a model in which the length of the chord $AB$ is proportional to the angle $\\alpha$. Find the exact residual of his model for $\\alpha = {al}^\\circ$. {RES[1]}",
             u(show(1)),
             [w(u(show(-1)), "residual-sign", "Тэмдэг эсрэг байна. Бодит уртаас таамагласныг хасна.", "The sign is reversed. Subtract the prediction from the actual length."),
              w(u(f"${T}$"), "true-length", "Энэ бол хөвчийн жинхэнэ урт.", "That is the true length of the chord."),
              w(u(n(pred)), "predicted-length", "Энэ бол загварын таамагласан урт.", "That is the length the model predicts.")],
             (f"Загвар $\\frac{{{al}}}{{60}} \\cdot {r} = {rat(pred)}$ см гэж таамаглана. Жинхэнэ хөвч $2 \\cdot {r} \\cdot \\sin {al // 2}^\\circ = {T}$ см. Зөрөө {show(1)} см. Хөвчийн урт өнцгөөс синусээр хамаардаг тул шугаман биш.",
              f"The model predicts $\\frac{{{al}}}{{60}} \\cdot {r} = {rat(pred)}$ cm. The true chord is $2 \\cdot {r} \\cdot \\sin {al // 2}^\\circ = {T}$ cm. The residual is {show(1)} cm. The chord depends on the angle through a sine, so it is not linear."),
             ("$O$-оос хөвчид перпендикуляр буулгавал өнцөг хагаслагдана.", "The perpendicular from $O$ to the chord halves the angle."),
             [f"Eq(2*{r}*sin(pi*Rational({al},360)) - {pred}, {sp.sstr(ans)})"],
             fig=geo_fig({"O": (0, 0), "A": pt_(-c + 20), "B": pt_(c + 20)}, [circle("O", r), seg("O", "A"), seg("O", "B"), seg("A", "B"), ang("O", "A", "B", "α")], show=("O", "A", "B"), height=180))


@H.kind("multi-step", 3, [(48, 48, 1, 3, 3), (80, 40, 2, 4, 4), (32, 96, 1, 2, 2)])
def _(a, b, h1, h2, T):
    f = lambda t: a * Q(1, 2) ** (t // h1) + b * Q(1, 2) ** Q(t, h2)
    y0, y1, ans = a + b, f(T), f(2 * T)
    qa, qb = Q(1, 2) ** (T // h1), Q(1, 2) ** (T // h2)
    assert Q(y1).q == 1 and ans == a * qa ** 2 + b * qb ** 2
    u = lambda v: (f"${dec(v)}$ мг", f"${dec(v)}$ mg")
    return P(f"Хагас задралын үе нь ${h1}$ цаг ба ${h2}$ цаг байх хоёр цацраг идэвхт бодисын холимог байна. Эхэндээ нийт масс ${y0}$ мг, ${T}$ цагийн дараа ${y1}$ мг байв. Эхнээс нь тоолоход ${2 * T}$ цагийн дараа хэдэн миллиграмм үлдэх вэ? Бүхэл тоо эсвэл аравтын бутархайгаар бичээрэй.",
             f"A mixture holds two radioactive substances with half-lives of ${h1}$ {'hour' if h1 == 1 else 'hours'} and ${h2}$ hours. Their total mass was ${y0}$ mg at the start and ${y1}$ mg after ${T}$ hours. How many milligrams are left ${2 * T}$ hours after the start? Write a whole number or a decimal.",
             u(ans),
             [w((f"${rat(Q(y1 ** 2, y0))}$ мг", f"${rat(Q(y1 ** 2, y0))}$ mg"), "one-exponential", "Холимгийг нэг илтгэгч функц гэж үзжээ. Хоёр өөр үржүүлэгчтэй нийлбэрийн харьцаа тогтмол биш.", "The mixture was taken as one exponential function. A sum with two different factors has no constant ratio."),
              w(u(y0 * qb ** 2), "slow-only", f"Бүх массыг ${h2}$ цагийн хагас задралтай гэж үзжээ.", f"The whole mass was given a half-life of ${h2}$ hours."),
              w(u(y0 * qa ** 2), "fast-only", f"Бүх массыг ${h1}$ цагийн хагас задралтай гэж үзжээ.", f"The whole mass was given a half-life of ${h1}$ {'hour' if h1 == 1 else 'hours'}.")],
             (f"Эхний массуудыг $a$, $b$ гэе: $a + b = {y0}$, ${rat(qa)}a + {rat(qb)}b = {y1}$. Эндээс $a = {a}$, $b = {b}$. ${2 * T}$ цагийн дараа ${rat(qa ** 2)} \\cdot {a} + {rat(qb ** 2)} \\cdot {b} = {dec(ans)}$ мг.",
              f"Let the masses at the start be $a$ and $b$: $a + b = {y0}$ and ${rat(qa)}a + {rat(qb)}b = {y1}$. This gives $a = {a}$ and $b = {b}$. After ${2 * T}$ hours ${rat(qa ** 2)} \\cdot {a} + {rat(qb ** 2)} \\cdot {b} = {dec(ans)}$ mg are left."),
             (f"${T}$ цагт бодис тус бүр хэд дахин багасах вэ? Эхний массуудыг хоёр үсгээр тэмдэглээрэй.", f"How many times smaller does each substance get in ${T}$ hours? Use two letters for the masses at the start."),
             [f"Eq({a} + {b}, {y0})", f"Eq({a}*{S_(qa)} + {b}*{S_(qb)}, {y1})", f"Eq({a}*{S_(qa)}**2 + {b}*{S_(qb)}**2, {S_(ans)})"])


@H.kind("modelling", 3, [(2, 5, 10, 3, "hi", 2), (3, 4, 6, 2, "lo", -1), (2, 8, 11, 4, "mid", (-1, 2))])
def _(m, b, x, s, side, z):
    pr = m * x + b
    if side == "hi":
        lim, ans = (pr + z * s,), Q(5, 2)
        q = (f"${lim[0]}$ минутаас удаан", f"longer than ${lim[0]}$ minutes")
        wr = [(5, "both-tails", "Хоёр талын сүүлийг хоёуланг нь тоолжээ. Зөвхөн удаан явсан тохиолдол хэрэгтэй.", "Both tails were counted. Only the long trips are wanted."), (95, "inside", "Энэ бол таамаглалын ойролцоох хувь.", "That is the percentage near the prediction."), (16, "one-deviation", "Нэг стандарт хазайлтаар бодсон байна. Энд хоёр.", "This uses one standard deviation. Here there are two.")]
        wh = f"\\frac{{100 - 95}}{{2}} = 2.5"
    elif side == "lo":
        lim, ans = (pr + z * s,), Q(16)
        q = (f"${lim[0]}$ минутаас бага", f"less than ${lim[0]}$ minutes")
        wr = [(32, "both-tails", "Хоёр талын сүүлийг хоёуланг нь тоолжээ. Зөвхөн хурдан явсан тохиолдол хэрэгтэй.", "Both tails were counted. Only the short trips are wanted."), (68, "inside", "Энэ бол таамаглалын ойролцоох хувь.", "That is the percentage near the prediction."), (Q(5, 2), "two-deviations", "Хоёр стандарт хазайлтаар бодсон байна. Энд нэг.", "This uses two standard deviations. Here there is one.")]
        wh = f"\\frac{{100 - 68}}{{2}} = 16"
    else:
        lim, ans = (pr + z[0] * s, pr + z[1] * s), Q(163, 2)
        q = (f"${lim[0]}$ минутаас их, ${lim[1]}$ минутаас бага", f"more than ${lim[0]}$ but less than ${lim[1]}$ minutes")
        wr = [(68, "one-deviation", "Хоёр талдаа нэг стандарт хазайлт гэж үзжээ. Баруун талд хоёр.", "One standard deviation was used on both sides. On the right there are two."), (95, "two-deviations", "Хоёр талдаа хоёр стандарт хазайлт гэж үзжээ. Зүүн талд нэг.", "Two standard deviations were used on both sides. On the left there is one."), (163, "not-halved", "Хоёр хувийг нэмээд хагаслаагүй байна. $100\\%$-аас их гарсан.", "The two percentages were added but not halved. The result is more than $100\\%$.")]
        wh = f"\\frac{{68}}{{2}} + \\frac{{95}}{{2}} = 81.5"
    pc = lambda v: f"${dec(v)}\\%$"
    from statistics import NormalDist
    N = NormalDist(pr, s)
    ex = 1 - N.cdf(lim[0]) if side == "hi" else N.cdf(lim[0]) if side == "lo" else N.cdf(lim[1]) - N.cdf(lim[0])
    assert abs(100 * ex - float(ans)) < .6
    return P(f"$x$ буудлын зайг автобус дунджаар $y = {lin(m, b)}$ минутад туулна гэж загвар таамаглана. Зөрөөнүүд нь дундаж нь $0$, стандарт хазайлт нь ${s}$ минут байх хэвийн тархалттай. ${x}$ буудал явах аяллын ойролцоогоор хэдэн хувь нь {q[0]} үргэлжлэх вэ? Хэвийн тархалтад дунджаас $1$ стандарт хазайлтын дотор $68\\%$, $2$ стандарт хазайлтын дотор $95\\%$ нь оршино.",
             f"A model predicts that a bus takes $y = {lin(m, b)}$ minutes on average for a trip of $x$ stops. The residuals have a normal distribution with mean $0$ and standard deviation ${s}$ minutes. About what percentage of the trips of ${x}$ stops take {q[1]}? In a normal distribution $68\\%$ of the values lie within $1$ and $95\\%$ within $2$ standard deviations of the mean.",
             pc(ans), [w(pc(Q(v)), tg, a, c) for v, tg, a, c in wr],
             (f"${x}$ буудалд таамаглал $y = {pr}$ минут. " + (f"${lim[0]}$ минут нь үүнээс ${abs(z)}$ стандарт хазайлтаар {'их' if z > 0 else 'бага'}. " if side != "mid" else f"${lim[0]}$ минут нь үүнээс $1$ стандарт хазайлтаар бага, ${lim[1]}$ минут нь $2$ стандарт хазайлтаар их. ") + f"Тархалт тэгш хэмтэй тул ${wh}$, өөрөөр хэлбэл {pc(ans)}.",
              f"For ${x}$ stops the prediction is $y = {pr}$ minutes. " + (f"${lim[0]}$ minutes is ${abs(z)}$ standard {'deviation' if abs(z) == 1 else 'deviations'} {'above' if z > 0 else 'below'} it. " if side != "mid" else f"${lim[0]}$ minutes is $1$ standard deviation below it and ${lim[1]}$ minutes $2$ above. ") + f"The distribution is symmetric, so ${wh}$, that is {pc(ans)}."),
             ("Эхлээд загвараар таамагласан хугацааг олоорой. Өгсөн хугацаа түүнээс хэдэн стандарт хазайлтын зайтай вэ?", "Find the predicted time first. How many standard deviations is the given time away from it?"),
             [f"Eq({m}*{x} + {b}, {pr})", *([f"Eq({pr} + ({z})*{s}, {lim[0]})"] if side != "mid" else [f"Eq({pr} - {s}, {lim[0]})", f"Eq({pr} + 2*{s}, {lim[1]})"])])


@H.kind("reverse", 3, [(80, 2, 10, 5, 30, 12), (120, 4, 20, 7, 45, 16), (60, 1, 6, 4, 20, 13)])
def _(N, t0, y0, t1, y1, t2):
    T = Q(t0 + t2, 2)
    X = 2 * T - t1
    ans = N - y1
    assert t1 < T and y1 < N / 2 and X != t2
    tb = grid(("$t$", "$y$"), [[t0, t1, t2], [y0, y1, N - y0]])
    return P(f"Арал дээрх туулайн $t$ сарын дараах тоо $y$ S хэлбэрийн муруйгаар өснө. Муруйн хоёр хэвтээ асимптот $0$ ба ${N}$ өндөрт байх бөгөөд муруй нь ${N // 2}$ өндөрт орших цэгийнхээ хувьд тэгш хэмтэй. Гурван хэмжилтийг хүснэгтэд өгөв. $t = {rat(X)}$ үеийн $y$-г олоорой.{tb[0]}",
             f"The number $y$ of hares on an island grows with the time $t$ in months along an S-curve with the two horizontal asymptotes $0$ and ${N}$. The curve is symmetric under a half-turn about its point at height ${N // 2}$. The table gives three readings. Find $y$ at $t = {rat(X)}$.{tb[1]}",
             n(ans),
             [w(y1, "mirror-for-half-turn", "Босоо шулууны хувьд тэгш хэмтэй гэж үзжээ. Өсөх муруй ижил утгыг дахин авахгүй.", "This uses a mirror symmetry in a vertical line. A rising curve does not take the same value again."),
              w(N // 2, "middle", "Энэ бол тэгш хэмийн төвийн өндөр.", "That is the height of the centre of symmetry."),
              w(Q(y1 * X, t1), "proportional", "$y$-г $t$-д пропорционал гэж үзжээ. S хэлбэрийн муруй шулуун биш.", "$y$ was taken as proportional to $t$. An S-curve is not a line.")],
             (f"${y0} + {N - y0} = {N}$ тул $t = {t0}$ ба $t = {t2}$ үеийн цэгүүд бие биедээ тэгш хэмтэй. Төв нь $t = {rat(T)}$ үед. $t = {rat(X)}$ нь $t = {t1}$ үеийн тэгш хэмтэй хос тул $y = {N} - {y1} = {ans}$.",
              f"${y0} + {N - y0} = {N}$, so the points at $t = {t0}$ and $t = {t2}$ are images of each other. The centre is at $t = {rat(T)}$. $t = {rat(X)}$ is the partner of $t = {t1}$, so $y = {N} - {y1} = {ans}$."),
             ("Аль хоёр хэмжилтийн утга нийлээд дээд асимптотын өндөр болж байна вэ? Тэгш хэмийн төвийн $t$-г олоорой.", "Which two readings add up to the height of the upper asymptote? Find the $t$ of the centre of symmetry."),
             [f"Eq(Rational({t0 + t2},2)*2 - {t1}, {X})", f"Eq({y0} + {N - y0}, {N})", f"Eq({N} - {y1}, {ans})"])


LN = {
    0: (("$x$", "$y$"), [(0, 5), (2, 20), (4, 80), (6, 320)],
        [("Дараалсан утгуудын харьцаа үргэлж $4$.", "The ratio of neighbouring values is always $4$."), ("Иймд илтгэгч функц.", "So the function is exponential."), ("$x = 0$ үед $y = 5$ тул эхний утга $5$.", "At $x = 0$ we have $y = 5$, so the starting value is $5$."), ("$y = 5 \\cdot 4^x$", "$y = 5 \\cdot 4^x$"), ("$x = 3$ үед $y = 320$.", "At $x = 3$ we have $y = 320$.")], 4,
        ("$x$-ийн алхам $2$ тул $b^2 = 4$, $b = 2$. Зөв загвар $y = 5 \\cdot 2^x$. $5$ дугаар мөр энэ алдаанаас үүдсэн.", "The step in $x$ is $2$, so $b^2 = 4$ and $b = 2$. The right model is $y = 5 \\cdot 2^x$. Line $5$ only follows from this mistake."), ["Eq(5*2**4, 80)", "Ne(5*4**2, 20)"]),
    1: (("$x$", "$y$"), [(0, 1), (2, 7), (4, 21), (6, 43)],
        [("Дараалсан гишүүдийн ялгавар $6$, $14$, $22$.", "The first differences are $6$, $14$, $22$."), ("Хоёрдугаар эрэмбийн ялгавар үргэлж $8$, функц квадрат.", "The second differences are always $8$, so the function is quadratic."), ("$x^2$-ийн коэффициент $8 \\div 2 = 4$.", "The coefficient of $x^2$ is $8 \\div 2 = 4$."), ("$x = 0$ үед $y = 1$ тул сул гишүүн $1$.", "At $x = 0$ we have $y = 1$, so the constant term is $1$."), ("$y = 4x^2 - 5x + 1$", "$y = 4x^2 - 5x + 1$")], 3,
        ("Алхам $2$ үед хоёрдугаар эрэмбийн ялгавар $2a$ биш, $2a \\cdot 2^2 = 8a$. Иймд $a = 1$, зөв загвар $y = x^2 + x + 1$. $5$ дугаар мөр энэ алдаанаас үүдсэн.", "For steps of $2$ the second difference is $2a \\cdot 2^2 = 8a$, not $2a$. So $a = 1$ and the right model is $y = x^2 + x + 1$. Line $5$ only follows from this mistake."), ["Eq(4**2 + 4 + 1, 21)", "Eq(6**2 + 6 + 1, 43)"]),
    2: (("$x$", "$y$"), [(1, 60), (2, 30), (3, 20), (4, 15)],
        [("$y$ буурсаар байна.", "The values of $y$ keep falling."), ("Утгуудын харьцаа тогтмол биш тул илтгэгч функц биш.", "The ratios are not constant, so the function is not exponential."), ("$x \\cdot y$ үржвэр үргэлж $60$.", "The product $x \\cdot y$ is always $60$."), ("$y = \\frac{60}{x}$", "$y = \\frac{60}{x}$"), ("$x$ хангалттай их бол $y = 0$ болно.", "For large enough $x$ we get $y = 0$.")], 5,
        ("$\\frac{60}{x}$ нь тэг рүү ойртох боловч тэгтэй хэзээ ч тэнцэхгүй, учир нь хүртвэр нь $60$. Өмнөх мөрүүд бүгд зөв.", "$\\frac{60}{x}$ approaches zero but is never equal to it, because the numerator is $60$. All the lines before it are right."), ["Eq(3*20, 60)", "Eq(4*15, 60)", "Ne(Rational(60, 100000), 0)"]),
}


@H.kind("find-the-mistake", 3, [0, 1, 2])
def _(i):
    hd, data, steps, bad, why, ck = LN[i]
    t1 = table(hd, [(n(a), n(b)) for a, b in data])
    t2 = rows(steps, ("Мөр", "Line"), ("Бодолт", "Working"))
    f = {0: lambda x: 5 * 2 ** x, 1: lambda x: x * x + x + 1, 2: lambda x: Q(60, x)}[i]
    assert all(f(a) == b for a, b in data)
    ot = [k for k in {0: (5, 1, 2), 1: (5, 2, 4), 2: (4, 2, 3)}[i]]
    fb = {(0, 5): ("Энэ мөр өмнөх мөрийн томьёоноос зөв гарсан. Алдаа түүнээс өмнө орсон.", "This line follows correctly from the formula before it. The mistake came earlier."),
          (0, 1): ("$20 \\div 5$, $80 \\div 20$, $320 \\div 80$ бүгд $4$.", "$20 \\div 5$, $80 \\div 20$ and $320 \\div 80$ are all $4$."),
          (0, 2): ("Тэнцүү алхамд харьцаа тогтмол тул энэ зөв.", "The steps are equal and the ratio is constant, so this is right."),
          (1, 5): ("Энэ мөр өмнөх алдаанаас үүдсэн. Анхны алдааг хайна.", "This line follows from an earlier mistake. Look for the first one."),
          (1, 2): ("$14 - 6$ ба $22 - 14$ хоёулаа $8$. Алхам тэнцүү тул дүгнэлт зөв.", "$14 - 6$ and $22 - 14$ are both $8$. The steps are equal, so the conclusion is right."),
          (1, 4): ("$x = 0$ үеийн утга нь сул гишүүн. Энэ зөв.", "The value at $x = 0$ is the constant term. This is right."),
          (2, 4): ("Үржвэр нь $60$ бол энэ томьёо зөв. Хүснэгтийн утгуудыг орлуулж шалгаарай.", "With the product $60$ this formula is right. Test it with the values of the table."),
          (2, 2): ("$30 \\div 60$ ба $20 \\div 30$ тэнцүү биш тул энэ зөв.", "$30 \\div 60$ and $20 \\div 30$ are not equal, so this is right."),
          (2, 3): ("$1 \\cdot 60$, $2 \\cdot 30$, $3 \\cdot 20$, $4 \\cdot 15$ бүгд $60$.", "$1 \\cdot 60$, $2 \\cdot 30$, $3 \\cdot 20$ and $4 \\cdot 15$ are all $60$.")}
    return P(f"Номин хүснэгтийн өгөгдөлд яг таарах функцийг хайж байна.{t1}Түүний бодолт:{t2[0]}Анхны алдаатай мөрийн дугаарыг бичээрэй.",
             f"Nomin looks for the function that fits the data in the table exactly.{t1}This is her working:{t2[1]}Write the number of the first line that has a mistake.",
             n(bad), [w(k, "line", *fb[(i, k)]) for k in ot], why,
             ("Мөр бүрийг хүснэгттэй тулгаж шалгаарай. $x$-ийн алхам болон «үргэлж», «тэнцүү» гэсэн дүгнэлтэд анхаарна.", "Check each line against the table. Watch the step in $x$ and every claim of “always” or “equal”."), ck)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Загварын алдаа, таамаглалын найдвар, нэг өгөгдөлд таарах олон функцийн тухай бодлогууд.", "Problems about the error of a model, the reliability of a prediction and the many functions that fit the same data."),
         ("Загварын хамгийн их алдааг бага болгох, алдаа хэрхэн өсөхийг тооцох.", "Make the largest error of a model least and work out how errors grow."),
         ("Захын тохиолдлуудыг хайна: алдаа хаана хамгийн их, ямар үед тэнцэх вэ?", "Look for the extreme cases: where is the error greatest, and when are errors equal?"))


@Z.kind("figure", 4, [(1, 4), (1, 2), (Q(1, 2), 8)])
def _(a, L):
    a = Q(a)
    m = a * L
    gap = m * Q(L, 2) - a * Q(L, 2) ** 2
    b = -gap / 2
    f = lambda x: a * x * x
    big_ = lambda mm, bb: max(abs(f(Q(L * i, 40)) - mm * Q(L * i, 40) - bb) for i in range(41))
    best = big_(m, b)
    assert best == gap / 2
    for i in range(-6, 7):
        for j in range(-6, 7):
            if (i, j) != (0, 0):
                assert big_(m + Q(i, 10), b + Q(j, 10)) > best
    tx = "x^2" if a == 1 else "\\frac{x^2}{2}"
    e = lambda u, v: f"$y = {lin(u, v)}$"
    top = f(L)
    gy = (0, int(top))
    return P(f"Зурагт $0 \\le x \\le {L}$ завсарт $y = {tx}$ функцийн графикийг үзүүлэв. Энэ завсарт түүнийг $y = mx + b$ шугаман загвараар солино. Зөрөөний абсолют утгын хамгийн их нь аль болох бага байх загварын тэгшитгэлийг бичээрэй.",
             f"The figure shows the graph of $y = {tx}$ for $0 \\le x \\le {L}$. On this interval the function is replaced by a linear model $y = mx + b$. Write the equation of the model for which the greatest absolute value of the residual is as small as possible.",
             e(m, b),
             [w(e(m, 0), "chord", f"Энэ бол хоёр захыг дайрсан шулуун. Түүний бүх алдаа нэг талд байна, хамгийн их нь ${rat(gap)}$. Шулууныг доошлуулбал багасна.", f"That is the line through the two ends. All its misses are on one side and the largest is ${rat(gap)}$. Moving the line down makes it smaller."),
              w(e(m, 2 * b), "touching", f"Энэ шулуун параболтой $x = {rat(Q(L, 2))}$ үед шүргэлцэнэ. Захын алдаа нь ${rat(gap)}$ болно.", f"This line touches the parabola at $x = {rat(Q(L, 2))}$. Its misses at the ends are ${rat(gap)}$."),
              w(e(m / 2, 0), "through-the-middle", f"Энэ шулуун параболыг дундаар нь дайрах боловч $x = {L}$ үед ${rat(top - m / 2 * L)}$-ээр зөрнө.".replace(f"${rat(top - m / 2 * L)}$-ээр зөрнө", f"зөрөө нь ${rat(top - m / 2 * L)}$ болно"), f"This line meets the parabola in the middle, but at $x = {L}$ its miss is ${rat(top - m / 2 * L)}$.")],
             (f"Захын цэгүүдийг дайрсан шулуун $y = {lin(m, 0)}$, параболоос хамгийн ихдээ $x = {rat(Q(L, 2))}$ үед ${rat(gap)}$ нэгж дээгүүр. Шулууныг ${rat(gap / 2)}$ нэгж доошлуулбал $x = 0$, $x = {rat(Q(L, 2))}$, $x = {L}$ үед алдаа ижил ${rat(gap / 2)}$ болно, тэмдэг нь ээлжилнэ. Өөр ямар ч шулуун эдгээр гурван цэгийн ядаж нэг дээр илүү их алдана. Иймд {e(m, b)}.",
              f"The line through the end points is $y = {lin(m, 0)}$. It is highest above the parabola at $x = {rat(Q(L, 2))}$, by ${rat(gap)}$ units. Moved down by ${rat(gap / 2)}$ units, it misses by the same ${rat(gap / 2)}$ at $x = 0$, $x = {rat(Q(L, 2))}$ and $x = {L}$, with alternating signs. Any other line misses by more at one of these three points at least. So {e(m, b)}."),
             ("Эхлээд захын хоёр цэгийг дайрсан шулууны хамгийн их алдааг олоорой. Дараа нь шулууныг параллелиар шилжүүлнэ.", "Find the largest miss of the line through the two end points first. Then move the line parallel to itself."),
             [f"Eq(0 - ({S_(b)}), {S_(gap / 2)})", f"Eq({S_(a)}*{L}**2 - ({S_(m)}*{L} + ({S_(b)})), {S_(gap / 2)})", f"Eq({S_(m)}*{S_(Q(L, 2))} + ({S_(b)}) - {S_(a)}*{S_(Q(L, 2))}**2, {S_(gap / 2)})"],
             fig=plane(x=(0, L), y=gy, xStep=1, yStep={4: 2, 2: 1, 8: 4}[L], data=True, xLabel="x", yLabel="y", paths=curve(lambda t: float(a) * t * t, (0, L), gy, 80)))


@Z.kind("multi-step", 4, [(2, 10), (3, 5), (2, 8)])
def _(b, k):
    x = sp.symbols("x")
    pts = [(i, b ** i) for i in range(k + 1)]
    pol = sp.interpolate(pts, x)
    assert sp.degree(pol, x) == k
    ans = pol.subs(x, k + 1)
    assert ans == b ** (k + 1) - (b - 1) ** (k + 1)
    tri = [[b ** i for i in range(k + 1)]]
    while len(tri[-1]) > 1:
        tri.append([q - p for p, q in zip(tri[-1], tri[-1][1:])])
    last = [r[-1] for r in tri]
    assert sum(last) == ans and last == [(b - 1) ** j * b ** (k - j) for j in range(k + 1)]
    same = ("Ялгаврын мөр бүр $1, 2, 4, \\ldots$ гэж дахин эхэлнэ, учир нь $2^{x + 1} - 2^x = 2^x$.", "Every row of differences begins $1, 2, 4, \\ldots$ again, because $2^{x + 1} - 2^x = 2^x$.") if b == 2 else \
           ("$3^{x + 1} - 3^x = 2 \\cdot 3^x$ тул ялгаврын мөр бүрийн тоонууд өмнөх мөрийн эхний тоонуудаас $2$ дахин их.", "$3^{x + 1} - 3^x = 2 \\cdot 3^x$, so the numbers in every row of differences are $2$ times the first numbers of the row before.")
    return P(f"Зэрэг нь ${k}$ байх $p(x)$ олон гишүүнт $x = 0, 1, 2, \\ldots, {k}$ үед $y = {b}^x$ функцтэй яг ижил утга авдаг. $p({k + 1})$ утгыг олоорой.",
             f"The polynomial $p(x)$ has degree ${k}$, and at $x = 0, 1, 2, \\ldots, {k}$ it has exactly the same values as the function $y = {b}^x$. Find $p({k + 1})$.",
             n(ans),
             [w(b ** (k + 1), "exponential", f"Энэ бол ${b}^{{{k + 1}}}$. Олон гишүүнт өгсөн цэгүүдэд л функцтэй давхцана.", f"That is ${b}^{{{k + 1}}}$. The polynomial agrees with the function only at the given points."),
              w(2 * b ** k - b ** (k - 1), "linear-continuation", "Сүүлийн хоёр цэгээр шулуун татжээ.", "A straight line was drawn through the last two points."),
              w(b ** k + tri[1][-1] + tri[2][-1], "stopped-early", "Хоёрдугаар эрэмбийн ялгаврыг тогтмол гэж үзжээ. Түүнээс дээш эрэмбийн ялгавар бий.", "The second differences were taken as constant. There are differences of higher order.")],
             (f"{same[0]} Утгын мөр ба ялгаврын мөр бүрийн сүүлийн тоо: {ls(last)}. Зэрэг нь ${k}$ байх олон гишүүнтийн ${k}$ {ord_(k)} эрэмбийн ялгавар тогтмол тул хамгийн сүүлийн тоо цааш өөрчлөгдөхгүй. Доороос дээш нэмж явбал бүх тооны нийлбэр гарна: $p({k + 1}) = {ans}$.",
              f"{same[1]} The last numbers of the row of values and of the rows of differences are {ls(last)}. For a polynomial of degree ${k}$ the differences of order ${k}$ are constant, so the very last number goes on unchanged. Adding from the bottom up gives the sum of all these numbers: $p({k + 1}) = {ans}$."),
             (f"Утгуудын ялгавар, дараа нь ялгаврын ялгаврыг бичээрэй. Мөрүүд ямар зүй тогтолтой вэ? Олон гишүүнтийн ${k}$ {ord_(k)} эрэмбийн ялгавар тогтмол.", f"Write the differences of the values, then the differences of those. What pattern do the rows show? The differences of order ${k}$ of the polynomial are constant."),
             [f"Eq({b}**{k + 1} - {b - 1}**{k + 1}, {ans})", f"Eq({'+'.join(map(str, last))}, {ans})"])


@Z.kind("figure", 4, [([(0, 1, 3), (2, 4, 7), (5, 9, 12)], (0, 6)), ([(1, 2, 5), (3, 5, 9), (6, 9, 12)], (0, 7)), ([(0, 9, 12), (3, 4, 7), (6, 0, 3)], (0, 7))])
def _(bars, gx):
    X = 10
    fit = [(m, b) for m in range(-30, 31) for b in range(-60, 61) if all(lo <= m * x + b <= hi for x, lo, hi in bars)]
    assert 2 <= len(fit) <= 3
    v = [m * X + b for m, b in fit]
    ans = max(v)
    M, B_ = max(fit, key=lambda t: t[0] * X + t[1])
    up = M * (X - bars[0][0]) + bars[0][2]
    paths = []
    for x, lo, hi in bars:
        paths += [[(x, lo), (x, hi)], [(x - .15, lo), (x + .15, lo)], [(x - .15, hi), (x + .15, hi)]]
    return P(f"Гурван хэмжилтийн үр дүн яг мэдэгдэхгүй тул зурагт босоо хэрчмээр үзүүлэв: жинхэнэ утга хэрчим дээр, захын цэгийг оруулаад, хаана ч байж болно. $y = mx + b$ загварт $m$, $b$ бүхэл тоо, шулуун гурван хэрчмийг бүгдийг огтолно. Ийм загварууд $x = {X}$ үед өгөх хамгийн их таамаглалыг олоорой.",
             f"Three results are not known exactly, so the figure shows them as vertical segments: the true value can be anywhere on the segment, end points included. In the model $y = mx + b$ the numbers $m$ and $b$ are whole, and the line meets all three segments. Find the greatest prediction that such a model gives at $x = {X}$.",
             n(ans),
             [w(min(v), "least-prediction", "Энэ ч бас боломжтой загварын таамаглал боловч хамгийн их нь биш.", "This comes from a possible model too, but it is not the greatest."),
              w(up, "misses-a-segment", "Ийм шулуун эхний хэрчмийн дээд цэгийг дайрах боловч өөр нэг хэрчмийг огтлохгүй.", "Such a line passes through the top of the first segment but misses another one."),
              w(bars[2][2], "last-segment", "Энэ бол гурав дахь хэрчмийн дээд цэгийн өндөр. Шулууныг $x = 10$ хүртэл үргэлжлүүлнэ.", "That is the height of the top of the third segment. Continue the line to $x = 10$.")],
             (f"Гурван хэрчмийг огтлох бүхэл коэффициенттэй шулуунууд: " + ", ".join(f"$y = {lin(m, b)}$" for m, b in fit) + f". $x = {X}$ үед эдгээр нь {ls(v)} утга өгнө. Хамгийн их нь ${ans}$.",
              f"The lines with whole coefficients that meet all three segments are " + ", ".join(f"$y = {lin(m, b)}$" for m, b in fit) + f". At $x = {X}$ they give {ls(v)}. The greatest is ${ans}$."),
             ("Эхний ба гурав дахь хэрчмээс налалтын боломжит утгуудыг олоод, налалт бүрд $b$-г шалгаарай.", "Use the first and the third segment to find the possible slopes, and test $b$ for each slope."),
             [f"Eq({M}*{X} + ({B_}), {ans})", *[f"And({lo} <= {M * x + B_}, {M * x + B_} <= {hi})" for x, lo, hi in bars]],
             fig=plane(x=(-1, gx[1]), y=(0, 13), xStep=1, yStep=1, data=True, xLabel="x", yLabel="y", paths=paths))


@Z.kind("modelling", 4, [(2, 6, Q(1, 2), 20), (0, 5, Q(1, 5), 20), (10, 20, 1, 60)])
def _(x1, x2, e, X):
    e = Q(e)
    ans = max(abs(s1 * e + (s2 - s1) * e * Q(X - x1, x2 - x1)) for s1, s2 in product((-1, 0, 1), repeat=2))
    assert ans == e * Q(2 * X - x1 - x2, x2 - x1)
    u = lambda v: (f"${dec(v)}$ °C", f"${dec(v)}$ °C")
    sl = 2 * e / (x2 - x1)
    return P(f"Зуухны температур хугацаанаас яг шугаман хамаарна. Температурыг ${x1}$ ба ${x2}$ дахь минутад хэмжив. Термометр хоёр удаа хоёуланд нь дээш эсвэл доош ${dec(e)}$ °C хүртэл алдсан байж болно. Хоёр хэмжилтийн цэгийг дайрсан шулуунаар ${X}$ дахь минутын температурыг таамаглана. Энэ таамаглал хамгийн ихдээ хэдэн °C алдах боломжтой вэ?",
             f"The temperature of an oven depends exactly linearly on time. It was measured at minute ${x1}$ and at minute ${x2}$. Both times the thermometer may have been wrong by up to ${dec(e)}$ °C, up or down. The line through the two measured points is used to predict the temperature at minute ${X}$. By how many °C can this prediction be wrong at most?",
             u(ans),
             [w(u(e), "same-error", "Хоёр алдааг ижил тэмдэгтэй гэж үзжээ. Тэмдэг нь эсрэг бол шулуун эргэнэ.", "The two errors were taken with the same sign. With opposite signs the line turns."),
              w(u(sl * (X - x2)), "first-error-lost", f"Налалтын алдааг ${x2}$ дахь минутаас хойш тоолсон боловч тэр үеийн хэмжилтийн алдааг нэмээгүй байна.", f"The error of the slope was counted from minute ${x2}$, but the error of that reading itself was not added."),
              w(u(2 * e * Q(X - x1, x2 - x1)), "sign-of-first", f"Налалтын алдааг ${x1}$ дэх минутаас тоолжээ. Тэр үеийн хэмжилт эсрэг тийш алдсан тул түүнийг хасна.".replace("дэх минутаас", "дахь минутаас"), f"The error of the slope was counted from minute ${x1}$. The reading there was wrong the other way, and this must be subtracted.")],
             (f"Хамгийн муу тохиолдолд хоёр алдаа эсрэг тэмдэгтэй: ${x1}$ дахь минутад $-{dec(e)}$, ${x2}$ дахь минутад $+{dec(e)}$. Алдаа өөрөө шугаман өснө: минутад ${rat(sl)}$ °C. ${X}$ дахь минутад ${dec(e)} + {rat(sl)} \\cdot {X - x2} = {dec(ans)}$ °C.",
              f"In the worst case the two errors have opposite signs: $-{dec(e)}$ at minute ${x1}$ and $+{dec(e)}$ at minute ${x2}$. The error itself grows linearly, by ${rat(sl)}$ °C a minute. At minute ${X}$ it is ${dec(e)} + {rat(sl)} \\cdot {X - x2} = {dec(ans)}$ °C."),
             ("Хоёр хэмжилтийн алдааны тэмдэг ижил, эсрэг байх тохиолдлыг зурж үзээрэй. Таамаглалын алдаа ч хугацааны шугаман функц.", "Sketch the cases where the two errors have equal and opposite signs. The error of the prediction is itself a linear function of time."),
             [f"Eq({S_(e)} + 2*{S_(e)}/{x2 - x1}*{X - x2}, {S_(ans)})"])


PARTS = [A, B, C, D, E_, F_, G, H, Z]
