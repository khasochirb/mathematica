# -*- coding: utf-8 -*-
"""Algebra 2 · Exponentials and logarithms.

Skill: read and build f(x) = a·b^x + c and its inverse the logarithm, use the
three laws and the change of base, and solve exponential and logarithmic
equations and inequalities with a check of the domain.
What goes wrong: the percent change taken for the factor, a logarithm taken for
a division, a sum split inside a logarithm, a quotient of logarithms taken for a
logarithm of a quotient, t = b^x allowed to be negative, a root outside the
domain kept or a root inside it lost, the sign not turned for a base below 1.
Can do it: see the structure of an equation such as 4^x, 6^x, 9^x or
a^(log x), rewrite everything in one base, and say for which values of a
parameter a solution exists.
"""
import math

from bank_kit import WHY, F, P, Part, Q, S, W, curve, dec, lin, plane, pt, rat, sg, table

UNIT, PREFIX = "exponentials-and-logarithms", "alg2-lg"
TITLE = ("Илтгэгч ба логарифм", "Exponentials & Logarithms")
BLURB = ("Илтгэгч функцийн график, өсөлт ба бууралт, логарифм ба урвуу функц, логарифмын чанар, суурь солих, илтгэгч ба логарифм тэгшитгэл, тэнцэтгэл биш.",
         "Graphs of exponential functions, growth and decay, logarithms as inverses, the log laws, change of base, and exponential and logarithmic equations and inequalities.")
MASTERY = {
    "skill": ("Илтгэгч ба логарифм функцийг бие биеийн урвуу гэж ойлгож, логарифмын чанар, суурь солих томьёогоор тэгшитгэл, тэнцэтгэл биш бодно.",
              "Treat exponential and logarithmic functions as inverses, and use the log laws and the change of base to solve equations and inequalities."),
    "mistakes": [
        ("Хувийн өөрчлөлтийг алхам тутмын үржүүлэгчтэй андуурах.", "Mixing up the percent change with the factor for one step."),
        ("Логарифмын доторх нийлбэрийг задлах.", "Splitting a sum inside a logarithm."),
        ("Хоёр логарифмын харьцааг ногдворын логарифм гэж бодох.", "Taking a quotient of two logarithms for the logarithm of a quotient."),
        ("$t = b^x$ орлуулгад $t$-ийн сөрөг утгыг хасахгүй үлдээх.", "Keeping a negative $t$ after the substitution $t = b^x$."),
        ("Логарифмын тодорхойлогдох мужийг шалгахгүй байх.", "Not checking the domain of a logarithm."),
        ("Суурь $1$-ээс бага үед тэнцэтгэл бишийн тэмдгийг эргүүлэхгүй байх.", "Not turning the inequality sign when the base is less than $1$."),
    ],
    "canDo": ("Тэгшитгэлийн бүтцийг харж нэг суурьт шилжүүлж бодоод, шийдээ тодорхойлогдох мужтай тулгаж, параметрийн ямар утганд шийд байхыг тогтооно.",
              "See the structure of an equation, bring it to one base, check the roots against the domain, and say for which values of a parameter there are solutions."),
}
WHY.update({"arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again.")})


# --- helpers ----------------------------------------------------------------
def L(b, x):
    """log_b x; base 10 is written without the base, as in the lessons."""
    return f"\\log {x}" if b == 10 else f"\\log_{{{rat(b)}}} {x}"


def ten(e):
    """Says what log without a base means, for a statement whose answer depends on it."""
    return (" Энд $\\log$ нь $10$ суурьтай.", " Here $\\log$ has base $10$.") if "\\log " in e else ("", "")


def ba(b):
    b = Q(b)
    return rat(b) if b.q == 1 else f"\\left({rat(b)}\\right)"


def m(v):
    """A number, or LaTeX already written, as an option."""
    return f"${v if isinstance(v, str) else rat(v)}$"


def o(v, tag, mn, en):
    """A wrong option with its own feedback; a pair is a worded option."""
    return (v if isinstance(v, tuple) else m(v), tag, (mn, en))


def xp(c, x="x"):
    """x + c."""
    return lin(1, c, x)


def lg(b):
    return lambda x: math.log(x) / math.log(float(b)) if x > 0 else None


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Илтгэгч функц ба график", "Exponential functions and graphs"),
         ("$f(x) = a \\cdot b^x + c$: $b$ нь алхам тутмын үржүүлэгч, $y = c$ нь хэвтээ асимптот.", "$f(x) = a \\cdot b^x + c$: $b$ is the factor for each step and $y = c$ is the horizontal asymptote."),
         ("Илтгэгч функцийн утгын муж, асимптот, үржүүлэгчийг томьёо, график, хүснэгтээс унших.", "Read the range, the asymptote and the factor of an exponential function from a formula, a graph or a table."),
         ("$x$ нэгээр өсөх бүрд $a \\cdot b^x$ нь $b$-гээр үржигдэнэ.", "Each time $x$ goes up by one, $a \\cdot b^x$ is multiplied by $b$."))


@A.kind("direct", 1, [(5, 3, 10, 13), (4, 2, 20, 25), (9, 5, 6, 8)])
def _(a, b, p, q):
    d = q - p
    return P(f"$f(x) = {a} \\cdot {b}^x$. $f({q})$ нь $f({p})$ утгаас хэд дахин их вэ?", f"$f(x) = {a} \\cdot {b}^x$. How many times as large as $f({p})$ is $f({q})$?",
             m(b ** d), [o(b * d, "multiply-exponent", "Үржүүлэгчийг алхмын тоогоор үржүүлжээ. Давтан үржүүлэхийг зэргээр бичнэ.", "The factor was multiplied by the number of steps. Repeated multiplying is a power."),
                         o(a * b ** d, "factor-kept", f"${a}$ хоёр утгад хоёуланд нь байгаа тул хуваахад хураагдана.", f"The ${a}$ is in both values, so it cancels when you divide."),
                         o(b, "one-step", "Энэ нь зөвхөн нэг алхмын үржүүлэгч.", "That is the factor for one step only.")],
             (f"$\\frac{{{a} \\cdot {b}^{{{q}}}}}{{{a} \\cdot {b}^{{{p}}}}} = {b}^{{{d}}} = {b**d}$.",) * 2,
             ("Хоёр утгын харьцааг бичээд хураагаарай. Том зэргийг бодох хэрэггүй.", "Write the quotient of the two values and cancel. The large powers need not be worked out."),
             [f"Eq(Rational({a}*{b}**{q}, {a}*{b}**{p}), {b**d})"])


@A.kind("direct", 2, [(-3, Q(2), 5), (4, Q(1, 3), -2), (-1, Q(5), -4)])
def _(a, b, c):
    s, t, cl = (">", "<", "\\ge") if a > 0 else ("<", ">", "\\le")
    f = ("-" if a == -1 else f"{a} \\cdot ") + f"{ba(b)}^x {sg(c)}"
    sign = ("эерэг", "positive") if a > 0 else ("сөрөг", "negative")
    return P(f"$f(x) = {f}$ функцийн утгын мужийг $y$-ийн тэнцэтгэл бишээр бичээрэй.", f"Write the range of $f(x) = {f}$ as an inequality for $y$.",
             m(f"y {s} {c}"), [o(f"y {t} {c}", "flip", f"${ba(b)}^x$-ийн өмнөх тоо ${a}$. Энэ нэмэгдэхүүн ямар тэмдэгтэй байхыг шалгаарай.", f"The number in front of ${ba(b)}^x$ is ${a}$. Check the sign of that term."),
                                o(f"y {s} 0", "shift-forgotten", "Сүүлийн тогтмол тоо графикийг босоогоор шилжүүлдэг. Түүнийг мартжээ.", "The constant at the end moves the graph vertically. It was forgotten."),
                                o(f"y {cl} {c}", "asymptote-reached", f"${ba(b)}^x$ хэзээ ч $0$ болохгүй тул функц ${c}$ утгыг авахгүй.", f"${ba(b)}^x$ is never $0$, so the value ${c}$ is not taken.")],
             (f"${ba(b)}^x > 0$ тул эхний нэмэгдэхүүн үргэлж {sign[0]} бөгөөд тэгд хичнээн ч ойртож чадна. Иймд $y {s} {c}$.", f"Since ${ba(b)}^x > 0$, the first term is always {sign[1]} and comes as near to zero as we like. So $y {s} {c}$."),
             (f"${ba(b)}^x$ ямар утгуудыг авах вэ?", f"Which values does ${ba(b)}^x$ take?"), [f"({a})*{S(b)}**3+({c}) {s} {c}", f"({a})*{S(b)}**(-3)+({c}) {s} {c}"])


@A.kind("explain", 2, [(2, 3), (5, 2), (3, -2)])
def _(b, d):
    k = Q(b) ** d
    side = ("зүүн", "left") if d > 0 else ("баруун", "right")
    n = abs(d)
    return P(f"$y = {b}^x$ функцийн графикийг ${n}$ нэгж {side[0]} тийш шилжүүлэв. $y = {b}^x$ функцийн бүх утгыг $k$ тоогоор үржүүлэхэд яг ижил график гарна. $k$-г олоорой.", f"The graph of $y = {b}^x$ is moved ${n}$ units to the {side[1]}. Multiplying all the values of $y = {b}^x$ by a number $k$ gives exactly the same graph. Find $k$.",
             m(k), [o(1 / k, "shift-direction", f"{side[0].capitalize()} тийш шилжүүлэхэд $x$-ийн оронд ${xp(d)}$ орно. Илтгэгчийн тэмдгийг шалгаарай.", f"A move to the {side[1]} puts ${xp(d)}$ in place of $x$. Check the sign of the exponent."),
                    o(b * n, "multiply-exponent", "Суурийг шилжүүлсэн зайгаар үржүүлжээ. Зай нь илтгэгчид орно.", "The base was multiplied by the distance. The distance belongs in the exponent."),
                    o(n, "shift-as-factor", "Энэ нь шилжүүлсэн зай. Түүнийг илтгэгчид бичээрэй.", "That is the distance of the shift. Put it into the exponent.")],
             (f"Шилжүүлсэн функц $y = {b}^{{{xp(d)}}} = {b}^{{{d}}} \\cdot {b}^x$. Иймд $k = {b}^{{{d}}} = {rat(k)}$.", f"The moved function is $y = {b}^{{{xp(d)}}} = {b}^{{{d}}} \\cdot {b}^x$. So $k = {b}^{{{d}}} = {rat(k)}$."),
             ("Шилжүүлсэн функцийн томьёог бичээд, зэргийг хоёр зэргийн үржвэр болгоорой.", "Write the formula of the moved function and split the power into a product of two powers."),
             [f"Eq(Integer({b})**(4+({d})), {S(k)}*{b}**4)"])


@A.kind("figure", 2, [(1, Q(2), -3), (3, Q(1, 2), 1), (-2, Q(2), 6)])
def _(a, b, c):
    f = lambda a_, b_, c_: m("f(x) = " + ("" if a_ == 1 else f"{a_} \\cdot ") + f"{ba(b_)}^x" + (f" {sg(c_)}" if c_ else ""))
    x1 = -1 if b < 1 else 1
    y1 = int(a * b ** x1 + c)
    ps = [(0, a + c), (x1, y1)]
    X, Y = (-5, 6), (-5, 8)
    return P("Зурагт $f(x) = a \\cdot b^x + c$ функцийн график, тасархай шулуунаар түүний хэвтээ асимптотыг өгчээ. $f(x)$-ийн томьёог $a$, $b$, $c$-гийн утгыг орлуулж бичээрэй.", "The graph of $f(x) = a \\cdot b^x + c$ is shown, and the dashed line is its horizontal asymptote. Write the formula for $f(x)$ with the values of $a$, $b$ and $c$.",
             f(a, b, c), [(f(a + c, b, c), "start-not-reduced", (f"$f(0) = {a+c}$ нь $a$ биш, $a + c$.", f"$f(0) = {a+c}$ is $a + c$, not $a$.")),
                          (f(a, b, 0), "shift-forgotten", ("Асимптот нь $y = 0$ биш байна. $c$-г орхижээ.", "The asymptote is not $y = 0$. The $c$ was left out.")),
                          (f(a, b, -c), "sign", ("Асимптотын тэмдгийг буруу авчээ.", "The sign of the asymptote was taken wrongly."))],
             (f"Асимптот $y = {c}$ тул $c = {c}$. $f(0) = a + c = {a+c}$, иймд $a = {a}$. График ${pt(*ps[1])}$ цэгийг дайрах тул $b = {rat(b)}$.", f"The asymptote is $y = {c}$, so $c = {c}$. $f(0) = a + c = {a+c}$, so $a = {a}$. The graph passes through ${pt(*ps[1])}$, so $b = {rat(b)}$."),
             ("Эхлээд асимптотоос $c$-г, дараа нь $x = 0$ үеийн утгаас $a$-г олоорой.", "Find $c$ from the asymptote first, and then $a$ from the value at $x = 0$."),
             [f"Eq({a}+({c}), {a+c})", f"Eq(({a})*{S(b)}**({x1})+({c}), {y1})"],
             fig=plane(x=X, y=Y, lines=[(0, c, None, True)], paths=curve(lambda t: a * float(b) ** t + c, X, Y, 160), points=ps))


@A.kind("multi-step", 2, [(4, Q(1, 2), 64, 3, -6), (3, Q(1, 9), 81, 4, -2), (2, Q(1, 8), 64, 6, -2)])
def _(b, c, y, p, q):
    return P(f"$y = {y}$ шулуун $y = {b}^x$ графикийг $A$ цэгт, $y = {ba(c)}^x$ графикийг $B$ цэгт огтолно. $AB$ хэрчмийн уртыг олоорой.", f"The line $y = {y}$ meets the graph of $y = {b}^x$ at $A$ and the graph of $y = {ba(c)}^x$ at $B$. Find the length of $AB$.",
             m(p - q), [o(abs(p + q), "sign", "Хоёр цэг $y$ тэнхлэгийн хоёр талд байна. Нэг $x$ сөрөг.", "The points are on opposite sides of the $y$-axis. One $x$ is negative."),
                        o(max(p, -q), "unfinished", "Энэ нь зөвхөн нэг цэгээс $y$ тэнхлэг хүртэлх зай.", "That is the distance from only one point to the $y$-axis."),
                        o(p * -q, "arith", "Хоёр зайг үржүүлжээ. Нэг шулуун дээрх зайг нэмнэ.", "The two distances were multiplied. Along one line they are added.")],
             (f"${b}^x = {y}$ үед $x = {p}$, ${ba(c)}^x = {y}$ үед $x = {q}$. $AB = {p} - ({q}) = {p-q}$.", f"${b}^x = {y}$ gives $x = {p}$, and ${ba(c)}^x = {y}$ gives $x = {q}$. $AB = {p} - ({q}) = {p-q}$."),
             ("$A$ ба $B$ цэгийн $x$ координат тус бүрийг олоорой.", "Find the $x$-coordinates of $A$ and $B$ separately."), [f"Eq({b}**{p}, {y})", f"Eq({S(c)}**({q}), {y})", f"Eq({p}-({q}), {p-q})"])


def _fits(ps):
    """Do these points lie on one exponential?"""
    r = {round((y2 / y1) ** (1 / (x2 - x1)), 9) for (x1, y1), (x2, y2) in zip(ps, ps[1:])}
    return len(r) == 1


OLD = lambda v: o(v, "unchanged", "Хүснэгтийн энэ утга бусад гурвын үржүүлэгчтэй таарахгүй байна.", "This value from the table does not fit the factor of the other three.")


@A.kind("find-the-mistake", 3, [
    ((0, 1, 3, 4), (3, 6, 24, 50), 3, 48, 2, 3, [o(42, "additive", "Хоёр утгын ялгаврыг дахин нэмжээ. Илтгэгч функц үржиж өөрчлөгдөнө.", "The difference of two values was added again. An exponential function changes by multiplying."), o(96, "step-count", "$6$-аас $24$ хүртэл нэг биш, хоёр алхам байна.", "From $6$ to $24$ there are two steps, not one."), OLD(50)]),
    ((0, 2, 3, 5), (2, 20, 54, 486), 1, 18, 3, 2, [o(6, "step-count", "$x = 0$-ээс $x = 2$ хүртэл нэг биш, хоёр алхам байна.", "From $x = 0$ to $x = 2$ there are two steps, not one."), o(28, "additive", "Хоёр хөрш утгын дунджийг авчээ. Илтгэгч функц үржиж өөрчлөгдөнө.", "That is the mean of the neighbours. An exponential function changes by multiplying."), OLD(20)]),
    ((0, 1, 3, 4), (70, 40, 10, 5), 0, 80, Q(1, 2), 80, [o(55, "additive", "Алхам бүрд $15$-ыг хасдаг гэж үзжээ. Илтгэгч функц үржиж өөрчлөгдөнө.", "That takes away $15$ at each step. An exponential function changes by multiplying."), o(160, "step-count", "$40$-өөс $10$ хүртэл нэг биш, хоёр алхам байна.", "From $40$ to $10$ there are two steps, not one."), OLD(70)])])
def _(xs, ys, i, r, b, a, w):
    ps = list(zip(xs, ys))
    assert [j for j in range(4) if _fits(ps[:j] + ps[j + 1:])] == [i]  # exactly one entry can be the wrong one
    t = table(["$x$", *[f"${x}$" for x in xs]], [["$y$", *[f"${y}$" for y in ys]]])
    return P(f"Илтгэгч функцийн утгын хүснэгтэд нэг $y$-ийг буруу хуулжээ. Тэр $y$-ийн зөв утгыг олоорой.{t}", f"In this table of an exponential function one $y$ was copied wrongly. Find the right value of that $y$.{t}",
             m(r), w,
             (f"Бусад гурван утгын нэг алхмын үржүүлэгч ${rat(b)}$, өөрөөр хэлбэл $y = {a} \\cdot {ba(b)}^x$. $x = {xs[i]}$ үед $y = {r}$ байх ёстой байтал ${ys[i]}$ гэж бичжээ.", f"The other three values have the factor ${rat(b)}$ for one step, so $y = {a} \\cdot {ba(b)}^x$. At $x = {xs[i]}$ this gives $y = {r}$, but the table says ${ys[i]}$."),
             ("$x$-ийн алхам жигд биш байгааг анзаараарай. Нэг алхмын үржүүлэгчийг олоорой.", "Notice that the steps in $x$ are not equal. Find the factor for one step."),
             [f"Eq({a}*{S(b)}**{x}, {y})" for j, (x, y) in enumerate(ps) if j != i] + [f"Eq({a}*{S(b)}**{xs[i]}, {r})"])


@A.kind("reverse", 3, [("k - 3", "3 < k < 4", "k > 4", "k < 4", "k-3", Q(7, 2)), ("2k - 1", "\\frac{1}{2} < k < 1", "k > 1", "k < 1", "2*k-1", Q(3, 4)), ("5 - k", "4 < k < 5", "k < 4", "k > 4", "5-k", Q(9, 2))])
def _(t, r, grow, half, s, v):
    return P(f"$y = ({t})^x$ нь буурдаг илтгэгч функц. $k$-гийн бүх боломжит утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"$y = ({t})^x$ is a decreasing exponential function. Write all possible values of $k$ as a double inequality.",
             m(r), [o(grow, "flip", "Эдгээр $k$-д суурь $1$-ээс их болж, функц өснө.", "For these $k$ the base is greater than $1$, and the function increases."),
                    o(half, "base-positive", "Суурь $1$-ээс бага байхаас гадна эерэг байх ёстой.", "Besides being less than $1$, the base must be positive."),
                    o("0 < k < 1", "unfinished", "Энэ нөхцөл $k$-д биш, суурьт хамаарна.", "That condition is for the base, not for $k$.")],
             (f"Буурдаг илтгэгч функцийн суурь $0$ ба $1$-ийн хооронд байна: $0 < {t} < 1$. Эндээс ${r}$.", f"The base of a decreasing exponential function is between $0$ and $1$: $0 < {t} < 1$. This gives ${r}$."),
             ("Суурь ямар тоонуудын хооронд байвал функц буурах вэ?", "Between which numbers must the base lie for the function to decrease?"), [f"0 < ({s}).subs(k, {S(v)})", f"({s}).subs(k, {S(v)}) < 1"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Өсөлт ба бууралтын загвар", "Models of growth and decay"),
         ("Хувийн өөрчлөлтийг үржүүлэгч болгоно: $b = 1 + r$.", "Turn the percent change into a factor: $b = 1 + r$."),
         ("Хувь, хоёр дахин нэмэгдэх хугацаа, графикаас загвар байгуулж хариуг тайлбарлах.", "Build a model from a percent, a doubling time or a graph, and interpret it."),
         ("Дараагийн утга бүрийг анхны утгаас биш, өмнөх утгаас нь олно.", "Each value is found from the one before it, not from the first one."))


@B.kind("modelling", 1, [(30, 10), (20, 20), (40, 25)])
def _(a, p):
    b = 1 - Q(p, 100)
    d1, d2, v2 = a * (1 - b), a * b * (1 - b), a * b * b
    u = lambda v: (f"${dec(v)}$ сая төгрөг", f"${dec(v)}$ million tugriks")
    return P(f"Машин одоо ${a}$ сая төгрөгийн үнэтэй. Үнэ нь жил бүр ${p}\\%$-иар буурна. Хоёр дахь жилд үнэ нь хэдэн сая төгрөгөөр буурах вэ?", f"A car is worth ${a}$ million tugriks now. Its value falls by ${p}\\%$ every year. By how many million tugriks does it fall during the second year?",
             u(d2), [(u(d1), "percent-of-first", ("Энэ нь эхний жилийн бууралт. Хоёр дахь жилд хувийг буурсан үнээс бодно.", "That is the fall in the first year. In the second year the percent is taken from the lower value.")),
                     (u(v2), "unfinished", ("Энэ нь хоёр жилийн дараах үнэ. Бодлогод бууралтыг асуусан.", "That is the value after two years. The question asks for the fall.")),
                     (u(d1 + d2), "total-not-step", ("Энэ нь хоёр жилийн нийт бууралт.", "That is the total fall over both years."))],
             (f"Нэг жилийн дараа: ${a} \\cdot {dec(b)} = {dec(a*b)}$. Хоёр дахь жилийн бууралт: ${dec(a*b)} \\cdot {dec(1-b)} = {dec(d2)}$ сая төгрөг.", f"After one year: ${a} \\cdot {dec(b)} = {dec(a*b)}$. The fall in the second year: ${dec(a*b)} \\cdot {dec(1-b)} = {dec(d2)}$ million tugriks."),
             ("Нэг жилийн дараах үнийг эхлээд олоорой.", "First find the value after one year."), [f"Eq({a}*{S(b)}-{a}*{S(b)}**2, {S(d2)})"])


@B.kind("reverse", 2, [(500, 8, 3), (200, 16, 4), (700, 4, 2)])
def _(a, b, k):
    u = lambda v: (f"${dec(v)}$ минут", f"${dec(v)}$ minutes")
    return P(f"Нянгийн тоо $N = {a} \\cdot {b}^t$ томьёогоор өсөж байна. Энд $t$ нь цагаар хэмжсэн хугацаа. Нянгийн тоо хэдэн минут тутамд хоёр дахин нэмэгдэх вэ?", f"The number of bacteria grows as $N = {a} \\cdot {b}^t$, where $t$ is the time in hours. How many minutes does it take the number to double?",
             u(Q(60, k)), [(u(Q(60, b)), "divide", (f"${b}$ дахин өсөх нь ${b}$ удаа хоёр дахин нэмэгдэнэ гэсэн үг биш.", f"Growing ${b}$ times does not mean doubling ${b}$ times.")),
                           (u(k), "unfinished", ("Энэ нь нэг цагт хэдэн удаа хоёр дахин нэмэгдэхийг заана.", "That is how many times the number doubles in one hour.")),
                           (u(60 * k), "upside-down", ("Хуваахын оронд үржүүлжээ. Нэг цагт нэгээс олон удаа хоёр дахин нэмэгдэж байна.", "That multiplies instead of dividing. The number doubles more than once in an hour."))],
             (f"${b} = 2^{{{k}}}$ тул нэг цагт ${k}$ удаа хоёр дахин нэмэгдэнэ. $60 \\div {k} = {60//k}$ минут.", f"${b} = 2^{{{k}}}$, so the number doubles ${k}$ times in an hour. $60 \\div {k} = {60//k}$ minutes."),
             (f"${b}$ тоог $2$-ын зэрэг болгож бичээрэй.", f"Write ${b}$ as a power of $2$."), [f"Eq(2**{k}, {b})", f"Eq(Integer({b})**Rational({60//k}, 60), 2)"])


@B.kind("find-the-mistake", 2, [(36, 20, ("Ариунаа", "Ariunaa")), (19, 10, ("Төгөлдөр", "Tuguldur")), (51, 30, ("Сувд", "Suvd"))])
def _(d, p, nm):
    half, r, left = dec(Q(d, 2)), dec(1 - Q(p, 100)), dec(1 - Q(d, 100))
    return P(f"Утасны үнэ жил бүр ижил хувиар буурч, $2$ жилд нийт ${d}\\%$-иар буурчээ. {nm[0]} «Жилд ${half}\\%$-иар буурсан» гэж бичжээ. Энэ буруу. Жил бүр хэдэн хувиар буурсан бэ?", f"The price of a phone fell by the same percent every year, and in $2$ years it fell by ${d}\\%$ in all. {nm[1]} wrote, “It fell by ${half}\\%$ a year.” This is wrong. By what percent did it fall each year?",
             m(f"{p}\\%"), [o(f"{half}\\%", "percent-halved", "Хоёр дахь жилийн хувийг буурсан үнээс боддог тул нийт хувийг хагаслаж болохгүй.", "The second year's percent is taken from a lower price, so the total percent cannot simply be halved."),
                            o(f"{100-p}\\%", "kept-not-lost", "Энэ нь жил бүр үлдэх хувь.", "That is the percent that is left each year."),
                            o(f"{100-d}\\%", "unfinished", "Энэ нь $2$ жилийн дараа үлдсэн хувь.", "That is the percent left after $2$ years.")],
             (f"Жилийн үржүүлэгч $b$ бол $b^2 = {left}$, $b = {r}$. Жил бүр ${p}\\%$-иар буурсан.", f"If the yearly factor is $b$, then $b^2 = {left}$ and $b = {r}$. It fell by ${p}\\%$ each year."),
             ("$2$ жилийн дараа үнийн хэдэн хувь нь үлдсэн бэ? Тэр нь жилийн үржүүлэгчийн квадрат.", "What percent of the price is left after $2$ years? That is the square of the yearly factor."), [f"Eq((1-Rational({p},100))**2, 1-Rational({d},100))"])


@B.kind("modelling", 2, [(12, 18), (9, 32), (8, 45)])
def _(p, y):
    T = 72 // p
    k = y // T
    return P(f"Ойролцоо дүрэм бий: жилийн $p\\%$-ийн нийлмэл хүүтэй мөнгө $\\frac{{72}}{{p}}$ орчим жилд хоёр дахин нэмэгдэнэ. Энэ дүрмээр жилийн ${p}\\%$-ийн нийлмэл хүүтэй хадгаламж ${y}$ жилд хэд дахин өсөх вэ?", f"There is a rough rule: money at $p\\%$ compound interest a year doubles in about $\\frac{{72}}{{p}}$ years. By this rule, how many times as large do savings at ${p}\\%$ compound interest a year become in ${y}$ years?",
             m(2 ** k), [o(k, "unfinished", "Энэ нь мөнгө хэдэн удаа хоёр дахин нэмэгдэхийг заана.", "That is how many times the money doubles."),
                         o(2 * k, "multiply-exponent", "Удаа бүр $2$-оор үржигдэнэ. $2$-уудыг нэмэхгүй.", "Each doubling multiplies by $2$. The twos are not added."),
                         o(dec(1 + Q(p * y, 100)), "simple-interest", "Энэ нь энгийн хүүгийн үр дүн.", "That is the result with simple interest.")],
             (f"$\\frac{{72}}{{{p}}} = {T}$ жил тутамд хоёр дахин нэмэгдэнэ. Энэ нь ${y} \\div {T} = {k}$ удаа болох тул мөнгө $2^{{{k}}} = {2**k}$ дахин өснө.", f"The money doubles every $\\frac{{72}}{{{p}}} = {T}$ years. That happens ${y} \\div {T} = {k}$ times, so it becomes $2^{{{k}}} = {2**k}$ times as large."),
             (f"${y}$ жилд хэдэн удаа хоёр дахин нэмэгдэх вэ?", f"How many doublings are there in ${y}$ years?"), [f"Eq(Rational({y}*{p}, 72), {k})", f"Eq(2**{k}, {2**k})"])


@B.kind("figure", 3, [(8, 1, 2, 5), (9, 1, 3, 4), (8, 2, 2, 6)])
def _(a0, b0, k, t):
    r = Q(b0 * k ** t) / (Q(a0) / k ** t)
    pa = [(0, a0, "A"), (1, Q(a0, k)), (2, Q(a0, k * k))]
    pb = [(0, b0, "B"), (1, b0 * k), (2, b0 * k * k)]
    X, Y = (0, 5), (0, 10)
    paths = curve(lambda s: a0 / k ** s, X, Y) + curve(lambda s: b0 * k ** s, X, Y)
    fg = lambda xl, yl: plane(x=X, y=Y, paths=paths, points=[(int(p[0]), int(p[1]), *p[2:]) for p in pa + pb], xLabel=xl, yLabel=yl)
    fb = f"{'' if b0 == 1 else f'{b0} \\cdot '}{k}^t"
    return P(f"Зурагт $A$ ба $B$ төрлийн нянгийн тоог мянгаар, $t$ хугацааг цагаар үзүүлэв. Хоёулаа илтгэгч функцээр өөрчлөгддөг. Энэ хэвээр үргэлжилбэл $t = {t}$ үед $B$ нь $A$-аас хэд дахин олон байх вэ?", f"The figure shows the numbers of bacteria of types $A$ and $B$, in thousands, against the time $t$ in hours. Both change exponentially. If this goes on, how many times as many $B$ as $A$ are there at $t = {t}$?",
             m(r), [o(b0 * k ** t, "unfinished", "Энэ нь зөвхөн $B$-ийн тоо, мянгаар.", "That is only the number of $B$, in thousands."),
                    o((k * k) ** t, "start-forgotten", "Хоёр төрлийн эхний тоо ялгаатай байсныг тооцоогүй байна.", "The different starting numbers were not taken into account."),
                    o(1 / r, "upside-down", "Харьцааг урвуу авчээ.", "The ratio is upside down.")],
             (f"$A = {a0} \\cdot \\left(\\frac{{1}}{{{k}}}\\right)^t$, $B = {fb}$. $t = {t}$ үед $A = {rat(Q(a0, k**t))}$, $B = {b0*k**t}$, харьцаа нь ${rat(r)}$.", f"$A = {a0} \\cdot \\left(\\frac{{1}}{{{k}}}\\right)^t$ and $B = {fb}$. At $t = {t}$, $A = {rat(Q(a0, k**t))}$ and $B = {b0*k**t}$, and the ratio is ${rat(r)}$."),
             ("Тэмдэглэсэн цэгүүдээс хоёр функцийн эхний утга ба үржүүлэгчийг уншаарай.", "Read the starting value and the factor of each function from the marked points."), [f"Eq({b0}*{k}**{t}/({a0}*Rational(1,{k})**{t}), {S(r)})"],
             fig=(fg("t", "мянга"), fg("t", "thousands")))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Логарифм ба урвуу функц", "Logarithms and inverses"),
         ("$\\log_b x = y$ гэдэг нь $b^y = x$ гэсэн үг. Зөвхөн эерэг тоо логарифмтай. Суурьгүй бичсэн $\\log$ нь $10$ суурьтай.", "$\\log_b x = y$ means $b^y = x$. Only positive numbers have a logarithm. When no base is written, $\\log$ has base $10$."),
         ("Логарифмыг илтгэгчийн урвуу гэж хэрэглэж, график, тодорхойлогдох муж, урвуу функцийг олох.", "Use the logarithm as the inverse of a power, and find graphs, domains and inverse functions."),
         ("$b^{\\log_b x} = x$ ба $\\log_b b^x = x$. Логарифмын график нь $y = b^x$ графиктай $y = x$ шулууны хувьд тэгш хэмтэй.", "$b^{\\log_b x} = x$ and $\\log_b b^x = x$. The graph of a logarithm is the reflection of $y = b^x$ in the line $y = x$."))

NOPOW = ("Суурийг илтгэгчээр үржүүлжээ. Зэрэгт дэвшүүлнэ.", "The base was multiplied by the exponent. Raise it to the power.")


@C.kind("stripped-drill", 1, [
    (2, "3", "8", "Eq(2**3, 8)", [("6", "multiply-exponent", *NOPOW), ("3", "value-inside", "$3$ нь логарифмын утга, доторх тоо биш.", "The $3$ is the value of the logarithm, not the number inside."), ("9", "swap-base", "Суурь ба илтгэгчийг сольжээ: $3^2$ биш, $2^3$.", "The base and the exponent are swapped: it is $2^3$, not $3^2$.")]),
    (5, "-2", F(1, 25), "Eq(Integer(5)**(-2), Rational(1,25))", [("(-10)", "multiply-exponent", *NOPOW), ("(-2)", "value-inside", "$-2$ нь логарифмын утга. Сөрөг тоо логарифмгүй.", "The $-2$ is the value of the logarithm. A negative number has no logarithm."), ("25", "sign", "Илтгэгч сөрөг тул урвуу тоо гарна.", "The exponent is negative, so the power is a reciprocal.")]),
    (9, F(1, 2), "3", "Eq(9**Rational(1,2), 3)", [(F(9, 2), "multiply-exponent", *NOPOW), (F(1, 2), "value-inside", "Энэ бутархай нь логарифмын утга, доторх тоо биш.", "This fraction is the value of the logarithm, not the number inside."), ("81", "root-exponent", "$81 = 9^2$. Илтгэгч нь $\\frac{1}{2}$ тул язгуур гарна.", "$81 = 9^2$. The exponent is $\\frac{1}{2}$, so the power is a root.")])])
def _(b, y, x, ch, w):
    return P(f"${y}$ тоог ${b}$ суурьтай логарифм болгож бичээрэй.", f"Write the number ${y}$ as a logarithm with base ${b}$.",
             m(L(b, x)), [o(L(b, q[0]), *q[1:]) for q in w],
             (f"${b}^{{{y}}} = {x}$ тул ${L(b, x)} = {y}$.", f"${b}^{{{y}}} = {x}$, so ${L(b, x)} = {y}$."),
             (f"{W(b, 'acc')} ${y}$ зэрэгт дэвшүүлбэл хэд гарах вэ?", f"What do you get when ${b}$ is raised to the power ${y}$?"), [ch])


@C.kind("direct", 2, [
    ("3^{2 + \\log_3 5}", Q(45), "3^2 \\cdot 3^{\\log_3 5} = 9 \\cdot 5 = 45", [(Q(14), "power-of-sum", "Илтгэгч нэмэгдэхэд зэргүүд үржигдэнэ, нэмэгдэхгүй.", "When exponents are added, the powers are multiplied, not added."), (Q(7), "base-cancelled", "$3^2 = 9$. Зөвхөн логарифмтай хэсэг нь $5$ болно.", "$3^2 = 9$. Only the part with the logarithm becomes $5$."), (Q(15), "arith", "$3$-ыг квадрат зэрэгт дэвшүүлээгүй байна.", "The $3$ was not squared.")], "Eq(3**2*5, 45)"),
    ("2^{3 - \\log_2 5}", Q(8, 5), "\\frac{2^3}{2^{\\log_2 5}} = \\frac{8}{5}", [(Q(3), "power-of-sum", "Илтгэгч хасагдахад зэргүүд хуваагдана, хасагдахгүй.", "When exponents are subtracted, the powers are divided, not subtracted."), (Q(-2), "base-cancelled", "$2^3 = 8$. Мөн эерэг тооны зэрэг сөрөг байж болохгүй.", "$2^3 = 8$. Also, a power of a positive number cannot be negative."), (Q(40), "sign", "Илтгэгчийн хасах тэмдэг хуваахыг заана.", "The minus sign in the exponent means a division.")], "Eq(Rational(2**3, 5), Rational(8,5))"),
    ("25^{\\log_5 3}", Q(9), "\\left(5^{\\log_5 3}\\right)^2 = 3^2 = 9", [(Q(3), "base-cancelled", "Суурь нь $5$ биш, $25 = 5^2$.", "The base is $25 = 5^2$, not $5$."), (Q(6), "multiply-exponent", "$3$-ыг $2$-оор үржүүлжээ. Квадрат зэрэгт дэвшүүлнэ.", "The $3$ was doubled. It has to be squared."), (Q(75), "multiply", "Илтгэгчийг үржүүлэгч болгож болохгүй.", "An exponent cannot be used as a factor.")], "Abs(N(25**(log(3)/log(5))) - 9) < 10**(-9)")])
def _(e, v, how, w, ch):
    return P(f"Утгыг олоорой: ${e}$.", f"Find the value of ${e}$.", m(v), [o(*q) for q in w], (f"${e} = {how}$.",) * 2,
             ("$b^{\\log_b x} = x$. Илэрхийллийг ийм хэсэгтэй болгож хувиргаарай.", "$b^{\\log_b x} = x$. Rewrite the expression so that this part appears."), [ch])


@C.kind("figure", 2, [(Q(2), -3, (-4, 7)), (Q(3), 1, (-1, 11)), (Q(1, 2), 2, (-1, 11))])
def _(b, h, X):
    f = lambda b_, t: f"$y = {L(b_, t)}$"
    p2 = (h + 2, -1) if b < 1 else (int(h + b), 1)
    Y = (-4, 4)
    return P("Зурагт $y = \\log_b (x + c)$ функцийн график, тасархай шулуунаар түүний босоо асимптотыг өгчээ. Функцийн тэгшитгэлийг $b$, $c$-гийн утгыг орлуулж бичээрэй.", "The graph of $y = \\log_b (x + c)$ is shown, and the dashed line is its vertical asymptote. Write the equation of the function with the values of $b$ and $c$.",
             f(b, f"({xp(-h)})"), [(f(b, f"({xp(h)})"), "sign", (f"Асимптот дээр логарифмын доторх илэрхийлэл $0$ болно. $x = {h}$ гэж шалгаарай.", f"At the asymptote the inside of the logarithm is $0$. Test $x = {h}$.")),
                                   (f(b, f"x {sg(-h)}"), "shift-outside", ("Энэ нь графикийг босоогоор шилжүүлнэ. Асимптот нь $x = 0$ хэвээр үлдэнэ.", "That moves the graph vertically, and the asymptote stays at $x = 0$.")),
                                   (f(1 / b, f"({xp(-h)})"), "upside-down", (f"Суурь урвуу байна. ${pt(*p2)}$ цэгийг орлуулж шалгаарай.", f"The base is upside down. Put in the point ${pt(*p2)}$ and check."))],
             (f"Асимптот $x = {h}$ тул доторх илэрхийлэл ${xp(-h)}$. График ${pt(*p2)}$ цэгийг дайрна: $b^{{{p2[1]}}} = {p2[0]-h}$, $b = {rat(b)}$.", f"The asymptote is $x = {h}$, so the inside is ${xp(-h)}$. The graph passes through ${pt(*p2)}$: $b^{{{p2[1]}}} = {p2[0]-h}$, so $b = {rat(b)}$."),
             ("Асимптотоос $c$-г, дараа нь тэмдэглэсэн цэгээс $b$-г олоорой.", "Find $c$ from the asymptote and then $b$ from a marked point."), [f"Eq({S(b)}**({p2[1]}), {p2[0]}-({h}))", f"Eq({S(b)}**0, {h+1}-({h}))"],
             fig=plane(x=X, y=Y, verticals=[dict(x=h, dashed=True)], paths=curve(lambda t: lg(b)(t - h), (h + .01, X[1]), Y, 400), points=[(h + 1, 0), p2]))


@C.kind("reverse", 2, [(2, 1, 3), (3, -2, -1), (5, 4, 2)])
def _(b, h, k):
    f = lambda i, t: f"$f^{{-1}}(x) = {L(b, i)} {sg(t)}$"
    ly = L(b, f"({xp(-k, 'y')})")
    lx = L(b, f"({xp(-k)})")
    return P(f"$f(x) = {b}^{{{xp(-h)}}} {sg(k)}$ функцийн урвуу функц $f^{{-1}}(x)$-ийг олоорой.", f"Find the inverse $f^{{-1}}(x)$ of the function $f(x) = {b}^{{{xp(-h)}}} {sg(k)}$.",
             f(f"({xp(-k)})", h), [(f(f"({xp(-h)})", k), "in-out", ("Илтгэгчийн доторх ба гаднах тогтмолыг сольжээ.", "The constants inside and outside the exponent are swapped.")),
                                   (f(f"({xp(k)})", -h), "sign", ("Буцаахдаа тогтмол бүрийн тэмдгийг солино.", "Going back, each constant changes its sign.")),
                                   (f("x", h - k), "split-sum", (f"${lx}$ логарифмыг хоёр хэсэгт задалж болохгүй.", f"${lx}$ cannot be split into two parts."))],
             (f"$y {sg(-k)} = {b}^{{{xp(-h)}}}$, ${xp(-h)} = {ly}$, $x = {ly} {sg(h)}$. $x$ ба $y$-ийг сольж бичнэ.", f"$y {sg(-k)} = {b}^{{{xp(-h)}}}$, ${xp(-h)} = {ly}$, $x = {ly} {sg(h)}$. Then swap $x$ and $y$."),
             ("$y = f(x)$ гэж бичээд $x$-ийг олоорой. Эхлээд зэргийг нэг талд ганцааранг нь үлдээнэ.", "Write $y = f(x)$ and solve for $x$. First leave the power alone on one side."), [f"Eq({b}**(({h}+2)-({h}))+({k}), {b*b+k})", f"Eq({b*b+k}-({k}), {b}**2)"])


@C.kind("recall", 3, [
    (3, "9 - x^2", "9-x**2", -3, 3, "(3 - x)(3 + x)", ("x < 3", "one-of-two", "Доторх илэрхийлэл $x = -4$ үед сөрөг. Хоёр талаас нь хязгаарлана.", "At $x = -4$ the inside is negative. There is a bound on both sides.")),
    (2, "5x - x^2", "5*x-x**2", 0, 5, "x(5 - x)", ("x < 5", "one-of-two", "Доторх илэрхийлэл $x = -1$ үед сөрөг. Хоёр талаас нь хязгаарлана.", "At $x = -1$ the inside is negative. There is a bound on both sides.")),
    (5, "4 + 3x - x^2", "4+3*x-x**2", -1, 4, "(4 - x)(1 + x)", ("-4 < x < 1", "sign", "Язгууруудын тэмдгийг эсрэгээр авчээ. $x = -2$-ыг орлуулж шалгаарай.", "The signs of the roots are reversed. Put in $x = -2$ and check."))])
def _(b, t, s, p, q, fac, w):
    return P(f"$y = {L(b, f'({t})')}$ функцийн тодорхойлогдох мужийг тэнцэтгэл бишээр бичээрэй.", f"Write the domain of the function $y = {L(b, f'({t})')}$ as an inequality.",
             m(f"{p} < x < {q}"), [o(f"{p} \\le x \\le {q}", "strict", "Захын утгуудад доторх илэрхийлэл $0$ болно. Тэгийн логарифм байхгүй.", "At the end values the inside is $0$, and zero has no logarithm."),
                                   o(f"x < {p},\\ x > {q}", "flip", "Эдгээр утганд доторх илэрхийлэл сөрөг байна.", "For these values the inside is negative."), o(*w)],
             (f"${t} > 0$, өөрөөр хэлбэл ${fac} > 0$. Энэ нь ${p} < x < {q}$ үед биелнэ.", f"${t} > 0$, that is ${fac} > 0$. This holds for ${p} < x < {q}$."),
             ("Логарифмын доторх илэрхийлэл эерэг байх ёстой. Түүнийг үржигдэхүүн болгон задлаарай.", "The inside of the logarithm must be positive. Factor it."),
             [f"Eq(({s}).subs(x, {p}), 0)", f"Eq(({s}).subs(x, {q}), 0)", f"({s}).subs(x, {p+1}) > 0", f"({s}).subs(x, {q+1}) < 0", f"({s}).subs(x, {p-1}) < 0"])


@C.kind("figure", 3, [(2, 2), (2, 3), (3, 2)])
def _(b, p):
    q = b ** p
    d = q - p
    r = (-2, q + 1)
    return P(f"Зурагт $y = {b}^x$, $y = {L(b, 'x')}$ графикууд ба тасархай шулуунаар $y = x$-ийг өгчээ. $A{pt(p, q)}$ цэгийг $y = x$ шулууны хувьд тэгш хэмээр хувиргахад $B$ цэг гарна. $AB$ хэрчмийн уртыг хураангуй язгуур хэлбэрээр бичээрэй.", f"The graphs of $y = {b}^x$ and $y = {L(b, 'x')}$ are shown, with the dashed line $y = x$. The point $A{pt(p, q)}$ is reflected in the line $y = x$ to the point $B$. Write the length of $AB$ as a simplified radical.",
             m(f"{d}\\sqrt{{2}}"), [o(d, "unfinished", "Энэ нь зөвхөн $x$ координатуудын ялгавар. $AB$ ташуу хэрчим.", "That is only the difference of the $x$-coordinates. $AB$ is slanted."),
                                    o(2 * d, "added-legs", "Хоёр катетыг нэмжээ. Гипотенузыг Пифагорын теоремоор олно.", "The two legs were added. Use the Pythagorean theorem for the hypotenuse."),
                                    o(f"{p+q}\\sqrt{{2}}", "sign", "Координатуудыг хасах ёстой байтал нэмжээ.", "The coordinates were added instead of subtracted.")],
             (f"$B{pt(q, p)}$ цэг $y = {L(b, 'x')}$ график дээр байна. $AB = \\sqrt{{{d}^2 + {d}^2}} = {d}\\sqrt{{2}}$.", f"The point $B{pt(q, p)}$ is on the graph of $y = {L(b, 'x')}$. $AB = \\sqrt{{{d}^2 + {d}^2}} = {d}\\sqrt{{2}}$."),
             ("$y = x$ шулууны хувьд хувиргахад цэгийн хоёр координат байраа солино.", "Reflecting in $y = x$ swaps the two coordinates."), [f"Eq({b}**{p}, {q})", f"Eq(sqrt(({q}-{p})**2+({p}-{q})**2), {d}*sqrt(2))"],
             fig=plane(x=r, y=r, lines=[(1, 0, None, True)], paths=curve(lambda t: b ** t, r, r, 200) + curve(lg(b), (0.01, q + 1), r, 400), points=[(p, q, "A")]))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Логарифмын чанар", "The laws of logarithms"),
         ("Ижил суурьтай логарифмын нийлбэр нь үржвэрийн, ялгавар нь ногдворын логарифм болно.", "For one base, a sum of logarithms is the logarithm of a product and a difference that of a quotient."),
         ("Логарифмыг задлах, хураах, чанар ямар үед хүчинтэйг тогтоох.", "Expand and collect logarithms, and say when a law may be used."),
         ("$\\log_b MN = \\log_b M + \\log_b N$, $\\log_b \\frac{M}{N} = \\log_b M - \\log_b N$, $\\log_b M^k = k\\log_b M$.",) * 2)
HALF = ("Квадрат язгуурын илтгэгч $2$ биш, $\\frac{1}{2}$.", "The exponent of a square root is $\\frac{1}{2}$, not $2$.")


@D.kind("direct", 1, [
    ("\\log_2 \\frac{8x^3}{\\sqrt{y}}", "3 + 3\\log_2 x - \\frac{1}{2}\\log_2 y", [("8 + 3\\log_2 x - \\frac{1}{2}\\log_2 y", "value-inside", "$\\log_2 8$ нь $8$ биш, $3$.", "$\\log_2 8$ is $3$, not $8$."), ("3 + 3\\log_2 x - 2\\log_2 y", "root-exponent", *HALF), ("3 + 3\\log_2 x + \\frac{1}{2}\\log_2 y", "sign", "$y$ хуваарьт байгаа тул логарифм нь хасагдана.", "The $y$ is in the denominator, so its logarithm is subtracted.")], "\\log_2 8 + \\log_2 x^3 - \\log_2 y^{\\frac{1}{2}}", ["Eq(2**(3+3*2-Rational(1,2)*4), 8*4**3/sqrt(16))"]),
    ("\\log_5 \\frac{x^2\\sqrt{y}}{25}", "2\\log_5 x + \\frac{1}{2}\\log_5 y - 2", [("2\\log_5 x + \\frac{1}{2}\\log_5 y - 25", "value-inside", "$\\log_5 25$ нь $25$ биш, $2$.", "$\\log_5 25$ is $2$, not $25$."), ("2\\log_5 x + 2\\log_5 y - 2", "root-exponent", *HALF), ("2\\log_5 x + \\frac{1}{2}\\log_5 y + 2", "sign", "$25$ хуваарьт байгаа тул логарифм нь хасагдана.", "The $25$ is in the denominator, so its logarithm is subtracted.")], "\\log_5 x^2 + \\log_5 y^{\\frac{1}{2}} - \\log_5 25", ["Eq(5**(2*1+Rational(1,2)*2-2), 5**2*sqrt(25)/25)"]),
    ("\\log_3 \\frac{9}{x^4y}", "2 - 4\\log_3 x - \\log_3 y", [("9 - 4\\log_3 x - \\log_3 y", "value-inside", "$\\log_3 9$ нь $9$ биш, $2$.", "$\\log_3 9$ is $2$, not $9$."), ("2 - 4\\log_3 x + \\log_3 y", "sign", "$y$ мөн хуваарьт байгаа тул логарифм нь хасагдана.", "The $y$ is in the denominator too, so its logarithm is subtracted."), ("2 - 4\\log_3 x - 4\\log_3 y", "power-law", "Илтгэгч $4$ зөвхөн $x$-д хамаарна.", "The exponent $4$ belongs to $x$ only.")], "\\log_3 9 - \\log_3 x^4 - \\log_3 y", ["Eq(Integer(3)**(2-4*1-2), Rational(9, 3**4*9))"])])
def _(e, r, w, how, ch):
    return P(f"$x > 0$, $y > 0$ үед ${e}$ логарифмыг нийлбэр ба ялгавар болгож бүрэн задлаарай.", f"For $x > 0$ and $y > 0$, expand ${e}$ fully into a sum and difference.",
             m(r), [o(*q) for q in w], (f"${how} = {r}$.",) * 2,
             ("Эхлээд ногдворын, дараа нь үржвэрийн, эцэст нь зэргийн чанарыг хэрэглээрэй.", "Use the quotient law first, then the product law and last the power law."), ch)


ADDED = ("product-law", "Доторх тоонуудыг нэмжээ. Логарифм нэмэгдэхэд доторх нь үржигдэнэ.", "The numbers inside were added. Adding logarithms multiplies them.")
FRONT = ("power-law", "Логарифмын өмнөх тоогоор доторхыг үржүүлжээ. Тэр тоо илтгэгч болно.", "The number in front was used as a factor inside. It becomes an exponent.")
INSIDE = ("unfinished", "Энэ нь логарифмын доторх тоо. Түүний логарифмыг олно.", "That is the number inside the logarithm. Find its logarithm.")


@D.kind("direct", 2, [
    ("2\\log_6 2 + \\frac{1}{2}\\log_6 81", 2, "\\log_6 4 + \\log_6 9 = \\log_6 36 = 2", [("\\log_6 13", *ADDED), ("\\log_6 162", *FRONT), ("36", *INSIDE)], ["Eq(2**2*sqrt(81), 6**2)"]),
    ("3\\log 2 + \\log 125", 3, "\\log 8 + \\log 125 = \\log 1000 = 3", [("\\log 133", *ADDED), ("\\log 750", *FRONT), ("1000", *INSIDE)], ["Eq(2**3*125, 10**3)"]),
    ("2\\log_2 6 - \\log_2 9", 2, "\\log_2 36 - \\log_2 9 = \\log_2 4 = 2", [("\\log_2 27", "quotient-law", "Доторх тоонуудыг хасжээ. Логарифм хасагдахад доторх нь хуваагдана.", "The numbers inside were subtracted. Subtracting logarithms divides them."), ("\\log_2 \\frac{4}{3}", *FRONT), ("4", *INSIDE)], ["Eq(Rational(6**2, 9), 2**2)"])])
def _(e, v, how, w, ch):
    return P(f"Утгыг олоорой: ${e}$.{ten(e)[0]}", f"Find the value of ${e}$.{ten(e)[1]}", f"${v}$", [o(*q) for q in w], (f"${how}$.",) * 2,
             ("Логарифмын өмнөх тоо бүрийг доторх тооны илтгэгч болгоорой.", "Turn each number in front into an exponent of the number inside."), ch)


@D.kind("figure", 2, [(2, 3, 12), (3, 5, 15), (5, 4, 8)])
def _(b, d, D_):
    k = D_ // d
    s = 10 / D_
    p = lambda i, x, y, l="": {"id": i, "x": round(x * s, 3), "y": y, "label": l}
    pts = [p("o", 0, 0), p("e", D_ * 1.08, 0), p("c0", 0, -1.1), p("c1", d, -1.1), p("d0", 0, -2.3), p("d1", D_, -2.3)]
    obj = [{"kind": "segment", "from": "o", "to": "e"}]
    for i, (x, l) in enumerate([(0, "1"), (d, str(b)), (D_, "?")]):
        pts += [p(f"t{i}", x, 0.35, l), p(f"u{i}", x, -0.35)]
        obj.append({"kind": "segment", "from": f"t{i}", "to": f"u{i}"})
    fg = lambda cm: {"mode": "geo", "geo": {"points": pts, "hidePoints": ["o", "e", "c0", "c1", "d0", "d1", "u0", "u1", "u2"], "height": 150, "objects": obj + [
        {"kind": "segment", "from": "c0", "to": "c1", "label": f"{d} {cm}", "dashed": True}, {"kind": "segment", "from": "d0", "to": "d1", "label": f"{D_} {cm}", "dashed": True}]}}
    return P(f"Логарифм шугам дээр $x$ тоог $1$-ээс баруун тийш $\\log x$-тэй пропорциональ зайд тэмдэглэдэг. Зурагт ${b}$ тоо $1$-ээс ${d}$ см зайд байна. $1$-ээс ${D_}$ см зайд ямар тоо байх вэ?", f"On a logarithmic ruler the number $x$ is marked to the right of $1$ at a distance proportional to $\\log x$. In the figure ${b}$ is ${d}$ cm from $1$. What number is ${D_}$ cm from $1$?",
             m(b ** k), [o(b * k, "proportional", "Тоог өөрийг нь зайтай пропорциональ гэж үзжээ. Зайтай пропорциональ нь тооны логарифм.", "The number itself was taken to be proportional to the distance. It is the logarithm that is proportional."),
                         o(1 + (b - 1) * k, "additive", "Тэнцүү зай тоог ижил хэмжээгээр нэмэгдүүлдэг гэж үзжээ. Энэ шугам дээр тэнцүү зай тоог ижил тоогоор үржүүлнэ.", "That takes equal distances to add the same amount. On this ruler equal distances multiply by the same number."),
                         o(k, "unfinished", "Энэ нь зай хэд дахин их болохыг заана.", "That is how many times as long the distance is.")],
             (f"Зай ${k}$ дахин их тул $\\log x = {k}\\log {b} = \\log {b}^{{{k}}}$. $x = {b**k}$.", f"The distance is ${k}$ times as long, so $\\log x = {k}\\log {b} = \\log {b}^{{{k}}}$. $x = {b**k}$."),
             (f"Зай хэд дахин ихэссэн бэ? $\\log {b}$ тэр тоогоор үржигдэнэ.", f"How many times as long is the distance? $\\log {b}$ is multiplied by that number."), [f"Eq(Rational({D_},{d}), {k})", f"Eq({b}**{k}, {b**k})"], fig=(fg("см"), fg("cm")))


@D.kind("figure", 2, [(3, 2, 3), (2, 3, 2), (2, -2, 4)])
def _(b, g, x0):
    k = Q(b) ** g
    y0 = round(math.log(x0, b))
    X, Y = (-1, 9), (-4, 6)
    return P(f"Зурагт $P$ цэг $y = {L(b, 'x')}$ график дээр, $Q$ цэг $y = {L(b, '(kx)')}$ график дээр байна. $P$ ба $Q$ нь нэг босоо шулуун дээр оршино. $k$-г олоорой.", f"In the figure the point $P$ is on the graph of $y = {L(b, 'x')}$ and the point $Q$ is on the graph of $y = {L(b, '(kx)')}$. $P$ and $Q$ lie on one vertical line. Find $k$.",
             m(k), [o(1 / k, "sign", "$P$ ба $Q$-ийн алин нь дээр байгааг дахин хараарай.", "Look again at which of $P$ and $Q$ is higher."),
                    o(b * g, "multiply-exponent", "Суурийг өндрийн зөрүүгээр үржүүлжээ. Зөрүү нь илтгэгч болно.", "The base was multiplied by the difference in height. The difference is an exponent."),
                    o(g, "unfinished", f"Энэ нь өндрийн зөрүү, өөрөөр хэлбэл ${L(b, 'k')}$.", f"That is the difference in height, which is ${L(b, 'k')}$.")],
             (f"${L(b, '(kx)')} = {L(b, 'k')} + {L(b, 'x')}$ тул $Q$-ийн өндрөөс $P$-ийн өндрийг хасвал ${L(b, 'k')} = {g}$. $k = {b}^{{{g}}} = {rat(k)}$.", f"${L(b, '(kx)')} = {L(b, 'k')} + {L(b, 'x')}$, so the height of $Q$ minus the height of $P$ is ${L(b, 'k')} = {g}$. $k = {b}^{{{g}}} = {rat(k)}$."),
             ("Үржвэрийн логарифмыг задлаарай. Аль хэсэг нь $x$-ээс хамаарахгүй вэ?", "Expand the logarithm of the product. Which part does not depend on $x$?"), [f"Eq({b}**{y0}, {x0})", f"Eq(Integer({b})**({y0+g}), {S(k)}*{x0})"],
             fig=plane(x=X, y=Y, paths=curve(lg(b), (0.01, 9), Y, 500) + curve(lambda t: lg(b)(float(k) * t), (0.005, 9), Y, 500), points=[(x0, y0, "P"), (x0, y0 + g, "Q")]))


@D.kind("find-the-mistake", 2, [(2, 5, "+", 3, 8, 3, ("Тэмүүжин", "Temuujin")), (3, 7, "+", 2, 9, 2, ("Марал", "Maral")), (5, 30, "-", 5, 25, 2, ("Эрдэнэ", "Erdene"))])
def _(b, p, s, q, z, v, nm):
    plus = s == "+"
    r, r2 = (p * q, Q(p, q)) if plus else (p // q, Q(p * q))
    e = f"{L(b, p)} {s} {L(b, q)}"
    mid = L(b, f"({p} \\cdot {q})") if plus else L(b, F(p, q))
    return P(f"{nm[0]} ${e} = {L(b, z)} = {v}$ гэж бичжээ. Алдааг нь засаж, илэрхийллийг нэг логарифм болгон бичээрэй.", f"{nm[1]} wrote ${e} = {L(b, z)} = {v}$. Correct the mistake and write the expression as a single logarithm.",
             m(L(b, r)), [o(v, "product-law" if plus else "quotient-law", "Энэ нь бодлогод бичсэн буруу хариу. Доторх тоонуудад ямар үйлдэл хийх ёстойг бодоорой.", f"That is {nm[1]}'s wrong answer. Think about what to do with the numbers inside."),
                          o(L(b, F(p, q) if plus else r2), "law-swapped", "Нийлбэр ба ялгаврын чанарыг сольж хэрэглэжээ.", "The laws for a sum and for a difference are swapped."),
                          o(r, "unfinished", "Логарифмын тэмдгийг орхижээ.", "The logarithm sign was dropped.")],
             ((f"Логарифм нэмэгдэхэд доторх нь үржигдэнэ: ${e} = {mid} = {L(b, r)}$.", f"Adding logarithms multiplies the numbers inside: ${e} = {mid} = {L(b, r)}$.") if plus else
              (f"Логарифм хасагдахад доторх нь хуваагдана: ${e} = {mid} = {L(b, r)}$.", f"Subtracting logarithms divides the numbers inside: ${e} = {mid} = {L(b, r)}$.")),
             ("Зэргүүдийг үржүүлэх, хуваахад илтгэгчид нь юу болдгийг санаарай.", "Recall what happens to exponents when powers are multiplied or divided."),
             [f"Eq(Integer({p}){'*' if plus else '/'}{q}, {r})", f"Ne({r}, {z})"])


@D.kind("explain", 3, [
    ("\\log_3 x^2 = 2\\log_3 x", "x > 0", [(("бүх $x$", "every $x$"), "domain", "$x = -3$ үед зүүн тал $2$, баруун тал байхгүй.", "At $x = -3$ the left side is $2$, but the right side does not exist."), ("x \\ge 0", "strict", "$x = 0$ үед логарифм байхгүй.", "At $x = 0$ there is no logarithm."), ("x \\ne 0", "domain", "Сөрөг $x$-д баруун тал байхгүй.", "For negative $x$ the right side does not exist.")], ("Баруун тал зөвхөн $x > 0$ үед оршино. Тэр үед зэргийн чанараар хоёр тал тэнцүү.", "The right side exists only for $x > 0$. There the two sides are equal by the power law."), ["Eq((-3)**2, 3**2)", "Not(-3 > 0)"]),
    ("\\log_2 (x(x - 3)) = \\log_2 x + \\log_2 (x - 3)", "x > 3", [("x < 0,\\ x > 3", "domain", "$x < 0$ үед зүүн тал оршино, харин баруун тал байхгүй.", "For $x < 0$ the left side exists but the right side does not."), ("x > 0", "one-of-two", "$x - 3$ мөн эерэг байх ёстой.", "$x - 3$ has to be positive too."), ("x \\ge 3", "strict", "$x = 3$ үед доторх нь $0$ болно.", "At $x = 3$ the inside is $0$.")], ("Баруун тал $x > 0$ ба $x - 3 > 0$ үед, өөрөөр хэлбэл $x > 3$ үед оршино. Тэр үед үржвэрийн чанараар хоёр тал тэнцүү.", "The right side exists when $x > 0$ and $x - 3 > 0$, that is for $x > 3$. There the two sides are equal by the product law."), ["Eq((-1)*(-1-3), 4)", "4*(4-3) > 0"]),
    ("\\log (x + 2)^2 = 2\\log (x + 2)", "x > -2", [("x \\ne -2", "domain", "$x < -2$ үед зүүн тал оршино, харин баруун тал байхгүй.", "For $x < -2$ the left side exists but the right side does not."), ("x > 0", "arith", "Нөхцөл $x$-д биш, логарифмын доторх $x + 2$ илэрхийлэлд хамаарна.", "The condition is for the inside, $x + 2$, not for $x$."), ("x \\ge -2", "strict", "$x = -2$ үед доторх нь $0$ болно.", "At $x = -2$ the inside is $0$.")], ("Баруун тал зөвхөн $x + 2 > 0$, өөрөөр хэлбэл $x > -2$ үед оршино. Тэр үед зэргийн чанараар хоёр тал тэнцүү.", "The right side exists only for $x + 2 > 0$, that is $x > -2$. There the two sides are equal by the power law."), ["Eq((-12+2)**2, 100)", "-12+2 < 0"])])
def _(e, r, w, how, ch):
    return P(f"${e}$ тэнцэтгэл ямар $x$-д үнэн бэ? Бүх ийм $x$-ийг тэнцэтгэл бишээр бичээрэй.", f"For which $x$ is ${e}$ true? Write all such $x$ as an inequality.",
             m(r), [o(*q) for q in w], how,
             ("Тэнцэтгэлийн хоёр тал хоёулаа орших ёстой. Логарифм бүрийн доторхыг шалгаарай.", "Both sides have to exist. Check the inside of every logarithm."), ch)


@D.kind("recall", 3, [(1, 12, 16, 2, 4), (1, 30, 27, 3, 3), (2, 25, 50, 5, 2)])
def _(a, p, q, b, v):
    c = q // a
    e = f"{'' if a == 1 else a}x^2 - {p}x + {q} = 0"
    w1 = o(L(b, q), "leading-coefficient", "Язгууруудын үржвэрийг олохдоо сул гишүүнийг $x^2$-ийн коэффициентэд хуваана.", "For the product of the roots, divide the constant by the coefficient of $x^2$.") if a > 1 else o(L(b, p), "sum-for-product", "Энэ нь язгууруудын нийлбэрийн логарифм.", "That is the logarithm of the sum of the roots.")
    return P(f"$m$ ба $n$ нь ${e}$ тэгшитгэлийн язгуурууд. ${L(b, 'm')} + {L(b, 'n')}$ илэрхийллийн утгыг олоорой.", f"$m$ and $n$ are the roots of ${e}$. Find the value of ${L(b, 'm')} + {L(b, 'n')}$.",
             f"${v}$", [w1, o(c, "unfinished", "Энэ нь язгууруудын үржвэр. Түүний логарифмыг олно.", "That is the product of the roots. Find its logarithm."), o(-v, "sign", "Язгууруудын үржвэр $1$-ээс их тул логарифм эерэг.", "The product of the roots is greater than $1$, so the logarithm is positive.")],
             (f"${L(b, 'm')} + {L(b, 'n')} = {L(b, '(mn)')}$. Виетийн теоремоор $mn = {c}$. ${L(b, c)} = {v}$.", f"${L(b, 'm')} + {L(b, 'n')} = {L(b, '(mn)')}$. By Vieta's formulas $mn = {c}$. ${L(b, c)} = {v}$."),
             ("Язгууруудыг өөрсдийг нь олох хэрэггүй. Тэдний үржвэр хэд вэ?", "The roots themselves are not needed. What is their product?"), [f"Eq(Rational({q},{a}), {b}**{v})", f"{p}**2-4*{a}*{q} > 0"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Суурь солих", "Change of base"),
          ("$\\log_b x = \\frac{\\log_c x}{\\log_c b}$. Шинэ суурийг бодоход хялбар байхаар авна.", "$\\log_b x = \\frac{\\log_c x}{\\log_c b}$. Take whatever new base is convenient."),
          ("Өөр өөр суурьтай логарифмуудыг нэг суурьт шилжүүлж хялбарчлах.", "Bring logarithms with different bases to one base and simplify."),
          ("$\\frac{1}{\\log_a N} = \\log_N a$ ба $\\log_{b^k} x^k = \\log_b x$ гэдгийг ашиглавал бодолт богиносно.", "$\\frac{1}{\\log_a N} = \\log_N a$ and $\\log_{b^k} x^k = \\log_b x$ make the work shorter."))


@E_.kind("stripped-drill", 1, [(5, 7, 10), (3, 10, 2), (8, 5, 3)])
def _(b, x, c):
    fr = lambda p, q: F(L(c, p), L(c, q))
    return P(f"${L(b, x)}$ логарифмыг ${c}$ суурьтай хоёр логарифмын харьцаа болгож бичээрэй. Утгыг нь бодохгүй.", f"Write ${L(b, x)}$ as a quotient of two logarithms with base ${c}$. Do not find its value.",
             m(fr(x, b)), [o(fr(b, x), "upside-down", "Харьцаа урвуу байна. Хуучин суурь хуваарьт очно.", "The quotient is upside down. The old base goes to the denominator."),
                           o(L(c, F(x, b)), "quotient-law", "Энэ нь ногдворын логарифм. Суурь солиход хоёр логарифмын харьцаа гарна.", "That is the logarithm of a quotient. Changing the base gives a quotient of two logarithms."),
                           o(f"{L(c, x)} - {L(c, b)}", "quotient-law", "Логарифмуудыг хасахгүй, хуваана.", "The logarithms are divided, not subtracted.")],
             (f"${b}^y = {x}$ гэвэл $y \\cdot {L(c, b)} = {L(c, x)}$. Эндээс $y = {fr(x, b)}$.", f"If ${b}^y = {x}$, then $y \\cdot {L(c, b)} = {L(c, x)}$. So $y = {fr(x, b)}$."),
             (f"${b}^y = {x}$ гэж бичээд хоёр талаас ${c}$ суурьтай логарифм аваарай.", f"Write ${b}^y = {x}$ and take logarithms with base ${c}$ on both sides."), [f"Abs(N(Integer({b})**((log({x})/log({c}))/(log({b})/log({c}))) - {x})) < 10**(-9)"])


def _chain(l, d, a):
    return [(d, "divide", f"Доторх тоог суурьт хуваажээ. ${l}$ нь илтгэгчийг асууж байна.", f"The number inside was divided by the base. ${l}$ asks for an exponent."),
            (a, "unfinished", f"${l}$ үлдсэн. Түүний утгыг олно.", f"What is left is ${l}$. Find its value.")]


@E_.kind("direct", 2, [(2, 3, 5, "16", 4, [*_chain("\\log_2 16", 8, 16), (Q(1, 4), "upside-down", "Хураахад $\\log_2 16$ үлдэнэ, урвуу нь биш.", "After cancelling, $\\log_2 16$ is left, not its reciprocal.")]),
                       (3, 7, 10, "27", 3, [*_chain("\\log_3 27", 9, 27), (Q(1, 3), "upside-down", "Хураахад $\\log_3 27$ үлдэнэ, урвуу нь биш.", "After cancelling, $\\log_3 27$ is left, not its reciprocal.")]),
                       (5, 6, 11, F(1, 25), -2, [(2, "sign", "$\\frac{1}{25}$ гарахын тулд илтгэгч сөрөг байна.", "To get $\\frac{1}{25}$ the exponent has to be negative."), *_chain("\\log_5 \\frac{1}{25}", Q(1, 125), Q(1, 25))])])
def _(a, p, q, x, v, w):
    l = lambda b, t: f"\\log_{{{b}}} {t}"
    e = f"{l(a, p)} \\cdot {l(p, q)} \\cdot {l(q, x)}"
    X = "Rational(1,25)" if "frac" in x else x
    how = f"{l(a, p)} \\cdot {F(l(a, q), l(a, p))} \\cdot {F(l(a, x), l(a, q))} = {l(a, x)} = {v}"
    return P(f"Утгыг олоорой: ${e}$.", f"Find the value of ${e}$.", f"${v}$", [o(*t) for t in w],
             (f"${a}$ суурьт шилжүүлбэл ${how}$.", f"In base ${a}$ it is ${how}$."),
             (f"Бүх логарифмыг ${a}$ суурьтай болгоод хураагаарай.", f"Change every logarithm to base ${a}$ and cancel."), [f"Eq(Integer({a})**({v}), {X})"])


@E_.kind("multi-step", 2, [(2, 18, 6, Q(2)), (4, 250, 10, Q(3)), (2, 3, 36, Q(1, 2))])
def _(a, b, N, v):
    r = lambda t: F(1, L(t, N))
    return P(f"Утгыг олоорой: ${r(a)} + {r(b)}$.", f"Find the value of ${r(a)} + {r(b)}$.",
             m(v), [o(1 / v, "upside-down", f"Эцсийн логарифмын суурь нь ${N}$, доторх тоо нь ${a*b}$ байх ёстой.", f"The last logarithm has to have base ${N}$ and the number ${a*b}$ inside."),
                    o(L(N, a + b), "product-law", "Логарифм нэмэгдэхэд доторх тоонууд үржигдэнэ, нэмэгдэхгүй.", "Adding logarithms multiplies the numbers inside. They are not added."),
                    o(a * b, *INSIDE)],
             (f"${r(a)} = {L(N, a)}$, ${r(b)} = {L(N, b)}$. Нийлбэр нь ${L(N, a*b)} = {rat(v)}$.", f"${r(a)} = {L(N, a)}$ and ${r(b)} = {L(N, b)}$. The sum is ${L(N, a*b)} = {rat(v)}$."),
             (f"Нэмэгдэхүүн бүрийг ${N}$ суурьтай логарифм болгож бичээрэй.", f"Write each term as a logarithm with base ${N}$."), [f"Eq(Integer({N})**{S(v)}, {a}*{b})"])


SAME = ("base-ignored", "Суурь өөрчлөгдсөн тул доторх тоо хэвээр үлдэхгүй.", "The base has changed, so the number inside cannot stay the same.")


@E_.kind("reverse", 3, [
    (Q(4), 25, 2, Q(5), "2^2", F(L(2, 25), 2) + " = \\log_2 \\sqrt{25}", 2, [(Q(25, 2), "arith", "$25$ тоог $2$-т хуваажээ. Логарифмыг $2$-т хуваахад доторх тооноос язгуур гарна.", "$25$ was halved. Halving a logarithm takes the root of the number inside."), (Q(625), "upside-down", "Квадрат зэрэгт дэвшүүлжээ. Суурь багасахад доторх тоо ч багасна.", "The number was squared. When the base gets smaller, so does the number inside."), (Q(25), *SAME)]),
    (Q(1, 3), 7, 3, Q(1, 7), "3^{-1}", "-\\log_3 7 = \\log_3 7^{-1}", -1, [(Q(-7), "sign", "Сөрөг тоо логарифмгүй. Хасах тэмдэг илтгэгч болж орно.", "A negative number has no logarithm. The minus sign goes in as an exponent."), (Q(7), *SAME), (Q(7, 3), "arith", "$7$ тоог $3$-т хуваажээ. Суурийг $3$-ын зэрэг болгож бичнэ.", "$7$ was divided by $3$. Write the base as a power of $3$.")]),
    (Q(27), 64, 3, Q(4), "3^3", F(L(3, 64), 3) + " = \\log_3 \\sqrt[3]{64}", 3, [(Q(64, 3), "arith", "$64$ тоог $3$-т хуваажээ. Логарифмыг $3$-т хуваахад доторх тооноос куб язгуур гарна.", "$64$ was divided by $3$. Dividing a logarithm by $3$ takes the cube root of the number inside."), (Q(8), "root-exponent", "Квадрат язгуур авчээ. $27 = 3^3$ тул куб язгуур хэрэгтэй.", "That is the square root. Since $27 = 3^3$, a cube root is needed."), (Q(64), *SAME)])])
def _(B_, n, b, x, pw, how, k, w):
    return P(f"${L(B_, n)} = {L(b, 'x')}$ бол $x$-ийг олоорой.", f"Find $x$ if ${L(B_, n)} = {L(b, 'x')}$.",
             m(x), [o(*q) for q in w],
             (f"${rat(B_)} = {pw}$ тул ${L(B_, n)} = {how}$. Иймд $x = {rat(x)}$.", f"${rat(B_)} = {pw}$, so ${L(B_, n)} = {how}$. So $x = {rat(x)}$."),
             (f"Зүүн талын логарифмыг ${b}$ суурьт шилжүүлээрэй.", f"Change the logarithm on the left to base ${b}$."), [f"Eq(Integer({b})**({k}), {S(B_)})", f"Eq({S(x)}**({k}), {n})"])


@E_.kind("figure", 3, [(2, 3), (3, 2), (2, 4)])
def _(a, r):
    X, Y, x0 = (-1, 8), (-3, 4), 6
    h = math.log(x0, a)
    rel = "RQ = QP" if r == 2 else f"RQ = {r-1} \\cdot QP"
    la = L(a, "x")
    return P(f"Зурагт $y = {la}$ ба $y = \\log_b x$ функцийн графикийг өгчээ. Босоо шулуун $x$ тэнхлэгийг $P$, доод талын $y = \\log_b x$ графикийг $Q$, $y = {la}$ графикийг $R$ цэгт огтолно. ${rel}$ бол $b$-г олоорой.", f"The figure shows the graphs of $y = {la}$ and $y = \\log_b x$. A vertical line meets the $x$-axis at $P$, the lower graph $y = \\log_b x$ at $Q$ and the graph of $y = {la}$ at $R$. Find $b$ if ${rel}$.",
             m(a ** r), [o(a ** (r - 1), "part-for-whole", "$RQ$ ба $QP$-г харьцуулжээ. Графикуудын өндөр нь $RP$ ба $QP$.", "That compares $RQ$ with $QP$. The heights of the graphs are $RP$ and $QP$."),
                         o(a * r, "multiply-exponent", "Суурийг үржүүлжээ. Өндөр хэд дахин их байх нь суурийн илтгэгч болно.", "The base was multiplied. The ratio of the heights is an exponent of the base."),
                         o(f"\\sqrt[{r}]{{{a}}}" if r > 2 else f"\\sqrt{{{a}}}", "upside-down", "Доод графикийн суурь илүү их байх ёстой.", "The lower graph must have the larger base."),
                         o(r, "unfinished", "Энэ нь $RP$ хэрчим $QP$ хэрчмээс хэд дахин урт болохыг заана.", "That is how many times as long as $QP$ the segment $RP$ is.")],
             (f"$RP = {r} \\cdot QP$ тул ${la} = {r}\\log_b x$. Суурь солиход $\\log_b x = {F(la, L(a, 'b'))}$ тул ${L(a, 'b')} = {r}$, $b = {a**r}$.", f"$RP = {r} \\cdot QP$, so ${la} = {r}\\log_b x$. By the change of base $\\log_b x = {F(la, L(a, 'b'))}$, so ${L(a, 'b')} = {r}$ and $b = {a**r}$."),
             (f"$RP$ хэрчим $QP$ хэрчмээс хэд дахин урт вэ? $\\log_b x$ логарифмыг ${a}$ суурьт шилжүүлээрэй.", f"How many times as long as $QP$ is $RP$? Change $\\log_b x$ to base ${a}$."), [f"Eq({r-1}+1, {r})", f"Abs(N(log(6)/log({a}) - {r}*log(6)/log({a**r}))) < 10**(-9)"],
             fig=plane(x=X, y=Y, paths=curve(lg(a), (0.01, 8), Y, 500) + curve(lg(a ** r), (0.001, 8), Y, 500) + [[(x0, 0), (x0, round(h, 4))]], points=[(x0, 0, "P"), (x0, round(h / r, 4), "Q"), (x0, round(h, 4), "R")]))


@E_.kind("recall", 4, [
    ("\\log_{12} 18", "\\frac{1 + 2a}{2 + a}", "\\frac{2 + a}{1 + 2a}", "a - 1", "\\frac{3}{2}", "18 = 2 \\cdot 3^2", "12 = 2^2 \\cdot 3", "1 + 2a", "2 + a", ("2*3**2", 18), ("2**2*3", 12)),
    ("\\log_6 24", "\\frac{3 + a}{1 + a}", "\\frac{1 + a}{3 + a}", "2", "4", "24 = 2^3 \\cdot 3", "6 = 2 \\cdot 3", "3 + a", "1 + a", ("2**3*3", 24), ("2*3", 6)),
    ("\\log_{18} 4", "\\frac{2}{1 + 2a}", "\\frac{1 + 2a}{2}", "1 - 2a", "\\frac{2}{9}", "4 = 2^2", "18 = 2 \\cdot 3^2", "2", "1 + 2a", ("2**2", 4), ("2*3**2", 18))])
def _(e, r, inv, sub, div, fx, fb, tx, tb, cx, cb):
    return P(f"$\\log_2 3 = a$ бол ${e}$ логарифмыг $a$-аар илэрхийлээрэй.", f"Let $\\log_2 3 = a$. Express ${e}$ in terms of $a$.",
             m(r), [o(inv, "upside-down", "Харьцаа урвуу байна. Суурийн логарифм хуваарьт очно.", "The quotient is upside down. The logarithm of the base goes to the denominator."),
                    o(sub, "quotient-law", "Хоёр логарифмыг хасжээ. Суурь солиход хуваана.", "The two logarithms were subtracted. Changing the base divides them."),
                    o(div, "divide", "Доторх тоог суурьт хуваажээ. Логарифм бол хуваах үйлдэл биш.", "The number inside was divided by the base. A logarithm is not a division.")],
             (f"${fx}$, ${fb}$. $2$ суурьт шилжүүлбэл хүртвэр нь ${tx}$, хуваарь нь ${tb}$ болно: ${r}$.", f"${fx}$ and ${fb}$. In base $2$ the numerator is ${tx}$ and the denominator is ${tb}$: ${r}$."),
             ("$2$ суурьт шилжүүлж, хоёр тоог $2$ ба $3$-ын зэргүүдээр илэрхийлээрэй.", "Change to base $2$ and write both numbers with powers of $2$ and $3$."), [f"Eq({c[0]}, {c[1]})" for c in (cx, cb)])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Илтгэгч тэгшитгэл", "Exponential equations"),
          ("Нэг суурьт шилжүүлнэ, эсвэл хоёр талаас логарифм авна.", "Bring both sides to one base, or take logarithms of both sides."),
          ("Ерөнхий үржигдэхүүн, орлуулга, логарифм ашиглан илтгэгч тэгшитгэл бодох.", "Solve exponential equations with a common factor, a substitution or logarithms."),
          ("$b^m = b^n$ бол $m = n$. $b^x$ үргэлж эерэг.", "If $b^m = b^n$, then $m = n$. $b^x$ is always positive."))


@F_.kind("recall", 1, [
    ("4^x = 8\\sqrt{2}", Q(7, 4), "2^{2x} = 2^{3 + \\frac{1}{2}},\\ 2x = \\frac{7}{2},\\ x = \\frac{7}{4}", [(Q(7, 2), "base-ignored", "$4 = 2^2$ тул илтгэгч $2x$ болно.", "Since $4 = 2^2$, the exponent becomes $2x$."), (Q(2), "root-exponent", "$\\sqrt{2}$ тооны илтгэгч $1$ биш, $\\frac{1}{2}$.", "The exponent of $\\sqrt{2}$ is $\\frac{1}{2}$, not $1$."), (Q(3, 4), "multiply-exponent", "Зэргүүдийг үржүүлэхэд илтгэгчийг нэмнэ, үржүүлэхгүй.", "When powers are multiplied, the exponents are added, not multiplied.")], "Eq(4**Rational(7,4), 8*sqrt(2))"),
    ("9^x = \\frac{1}{3\\sqrt{3}}", Q(-3, 4), "3^{2x} = 3^{-\\frac{3}{2}},\\ 2x = -\\frac{3}{2},\\ x = -\\frac{3}{4}", [(Q(3, 4), "sign", "Баруун тал $1$-ээс бага тул илтгэгч сөрөг.", "The right side is less than $1$, so the exponent is negative."), (Q(-3, 2), "base-ignored", "$9 = 3^2$ тул илтгэгч $2x$ болно.", "Since $9 = 3^2$, the exponent becomes $2x$."), (Q(-1, 4), "multiply-exponent", "Зэргүүдийг үржүүлэхэд илтгэгчийг нэмнэ, үржүүлэхгүй: $1 + \\frac{1}{2}$.", "When powers are multiplied, the exponents are added, not multiplied: $1 + \\frac{1}{2}$.")], "Eq(9**Rational(-3,4), 1/(3*sqrt(3)))"),
    ("25^{x + 1} = 5\\sqrt{5}", Q(-1, 4), "5^{2x + 2} = 5^{\\frac{3}{2}},\\ 2x = -\\frac{1}{2},\\ x = -\\frac{1}{4}", [(Q(1, 4), "bracket", "$2$-оор илтгэгчийг бүхэлд нь үржүүлнэ: $2(x + 1) = 2x + 2$.", "The whole exponent is multiplied by $2$: $2(x + 1) = 2x + 2$."), (Q(1, 2), "base-ignored", "$25 = 5^2$ тул илтгэгч $2$ дахин ихэснэ.", "Since $25 = 5^2$, the exponent is doubled."), (Q(3, 4), "unfinished", "Энэ нь $x + 1$-ийн утга. $1$-ийг хасах үлджээ.", "That is the value of $x + 1$. The $1$ is still to be subtracted.")], "Eq(25**(Rational(-1,4)+1), 5*sqrt(5))")])
def _(e, v, how, w, ch):
    return P(f"Тэгшитгэлийг бодоорой: ${e}$.", f"Solve ${e}$.", m(v), [o(*q) for q in w], (f"${how}$.",) * 2,
             ("Язгуурыг бутархай илтгэгчтэй зэрэг болгож, бүгдийг нэг суурьт шилжүүлээрэй.", "Write the root as a power with a fractional exponent and bring everything to one base."), [ch])


@F_.kind("multi-step", 2, [
    ("3^{x + 2} - 3^x = 72", 2, "3^x(9 - 1) = 72,\\ 3^x = 9,\\ x = 2", 9, "3^x", 4, "x + 2", "\\log_3 8", "Eq(3**(2+2)-3**2, 72)"),
    ("2^{x + 3} + 2^x = 144", 4, "2^x(8 + 1) = 144,\\ 2^x = 16,\\ x = 4", 16, "2^x", 7, "x + 3", "\\log_2 18", "Eq(2**(4+3)+2**4, 144)"),
    ("5^{x + 1} - 5^{x - 1} = 600", 3, "5^{x - 1}(25 - 1) = 600,\\ 5^{x - 1} = 25,\\ x = 3", 25, "5^{x - 1}", 2, "x - 1", "\\log_5 120", "Eq(5**(3+1)-5**(3-1), 600)")])
def _(e, v, how, pv, pw, ev, et, lost, ch):
    return P(f"Тэгшитгэлийг бодоорой: ${e}$.", f"Solve ${e}$.", f"${v}$",
             [o(pv, "unfinished", f"Энэ нь ${pw}$ зэргийн утга. $x$-ийг олох үлджээ.", f"That is the value of ${pw}$. $x$ is still to be found."),
              o(ev, "unfinished", f"Энэ нь ${et}$ илтгэгчийн утга.", f"That is the value of the exponent ${et}$."),
              o(lost, "term-dropped", "Хоёр дахь зэргийг орхижээ. Ерөнхий үржигдэхүүнийг хаалтын өмнө гаргаарай.", "The second power was dropped. Take the common factor out of both terms.")],
             (f"${how}$.",) * 2, ("Бага илтгэгчтэй зэргийг хаалтын өмнө гаргаарай.", "Take out the power with the smaller exponent as a common factor."), [ch])


@F_.kind("find-the-mistake", 2, [(3, 9, 9, 1, 2, -1, ("Сараа", "Saraa")), (2, 4, 8, 2, 3, -1, ("Бямбаа", "Byambaa")), (5, 25, 5, 1, 1, -1, ("Нандин", "Nandin"))])
def _(b, sq, t1, t2, x1, x2, nm):
    p, q = t1 - t2, t1 * t2
    e = f"{sq}^x - {p} \\cdot {b}^x - {q} = 0"
    third = o(t1, "unfinished", f"Энэ нь $t$-ийн утга. ${b}^x = {t1}$ тэгшитгэлийг бодоорой.", f"That is the value of $t$. Solve ${b}^x = {t1}$.")
    return P(f"{nm[0]} ${e}$ тэгшитгэлд $t = {b}^x$ гэж орлуулаад $t = {t1}$, $t = {-t2}$ гэж олов. Тэгээд $x = {x1}$, $x = {x2}$ гэж хариулжээ. Хоёрын нэг нь буруу. Анхны тэгшитгэлийн зөв шийдийг бичээрэй.", f"In ${e}$ {nm[1]} put $t = {b}^x$ and found $t = {t1}$ and $t = {-t2}$. The answer given was $x = {x1}$, $x = {x2}$. One of the two is wrong. Write the right solution of the original equation.",
             f"${x1}$", [o(x2, "negative-power", f"Энэ нь $t = {-t2}$ утгаас гарсан. ${b}^x$ үргэлж эерэг тул тийм $t$ байхгүй.", f"That comes from $t = {-t2}$. Since ${b}^x$ is always positive, there is no such $t$."),
                         o(f"{x1},\\ {x2}", "negative-power", f"${b}^x$ сөрөг байж болохгүй тул нэг шийд хасагдана.", f"${b}^x$ cannot be negative, so one of them drops out."), third],
             (f"${b}^x = {t1}$ үед $x = {x1}$. ${b}^x = {-t2}$ тэгшитгэл шийдгүй, учир нь ${b}^x > 0$.", f"${b}^x = {t1}$ gives $x = {x1}$. ${b}^x = {-t2}$ has no solution, because ${b}^x > 0$."),
             (f"${b}^x$ ямар утга авч чадахгүй вэ?", f"Which values can ${b}^x$ never take?"), [f"Eq({sq}**{x1}-{p}*{b}**{x1}-{q}, 0)", f"Ne(Integer({sq})**({x2})-{p}*Integer({b})**({x2})-{q}, 0)"])


@F_.kind("compare", 3, [(2, 3, 2), (3, 5, 3), (2, 3, 4)])
def _(p, q, k):
    e = f"{q**k} \\cdot {p}^x = {p**k} \\cdot {q}^x"
    return P(f"Тэгшитгэлийг бодоорой: ${e}$.", f"Solve ${e}$.", f"${k}$",
             [o(-k, "upside-down", "Хоёр талын харьцаа бие биедээ урвуу гарчээ. Хоёр талд нэг суурь байх ёстой.", "The quotients on the two sides came out as reciprocals. Both sides need the same base."),
              o(1, "arith", f"$x = 1$ үед зүүн тал ${q**k*p}$, баруун тал ${p**k*q}$ болно.", f"At $x = 1$ the left side is ${q**k*p}$ and the right side is ${p**k*q}$."),
              o(F(q, p), "unfinished", "Энэ нь зэргийн суурь, илтгэгч биш.", "That is the base of the power, not the exponent.")],
             (f"Хоёр талыг ${p**k} \\cdot {p}^x$ үржвэрт хуваавал $\\left({F(q, p)}\\right)^{{{k}}} = \\left({F(q, p)}\\right)^x$. $x = {k}$.", f"Dividing both sides by ${p**k} \\cdot {p}^x$ gives $\\left({F(q, p)}\\right)^{{{k}}} = \\left({F(q, p)}\\right)^x$. $x = {k}$."),
             (f"$x$-тэй хоёр зэргийг нэг талд цуглуулаад ${F(q, p)}$ суурьтай зэрэг болгоорой.", f"Collect the two powers with $x$ on one side as a power of ${F(q, p)}$."), [f"Eq({q**k}*{p}**{k}, {p**k}*{q}**{k})", f"Ne({q**k}*{p}, {p**k}*{q})"])


@F_.kind("figure", 3, [(Q(2), 4), (Q(3), 2), (Q(1, 2), 3)])
def _(b, c):
    X, Y = ((-4, 5) if b > 1 else (-5, 4)), (-1, 7)
    e = f"|{ba(b)}^x - {c}|"
    sb = S(b)
    # one x on each side of the zero for k = c/2, only one for k = c + 1
    return P(f"Зурагт $y = {e}$ функцийн графикийг өгчээ. ${e} = k$ тэгшитгэл яг хоёр шийдтэй байх $k$-гийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The graph of $y = {e}$ is shown. The equation ${e} = k$ has exactly two solutions. Write all possible values of $k$ as a double inequality.",
             m(f"0 < k < {c}"), [o(f"k > {c}", "asymptote-side", f"$k > {c}$ үед хэвтээ шулуун графикийг нэг л удаа огтолно.", f"For $k > {c}$ the horizontal line meets the graph only once."),
                                 o("k > 0", "asymptote-side", f"$k$ нь ${c}$ эсвэл түүнээс их үед хэвтээ шулуун графикийг нэг л удаа огтолно.", f"When $k$ is ${c}$ or more, the horizontal line meets the graph only once."),
                                 o(f"0 \\le k \\le {c}", "strict", f"$k = 0$ ба $k = {c}$ үед ганц шийдтэй.", f"For $k = 0$ and for $k = {c}$ there is just one solution.")],
             (f"$y = k$ шулуун графикийг хоёр цэгт огтлох ёстой. Графикийн нэг тал $y = {c}$ асимптот руу доороос ойртох боловч хүрэхгүй. Иймд $0 < k < {c}$.", f"The line $y = k$ has to meet the graph at two points. One side of the graph approaches the asymptote $y = {c}$ from below but never reaches it. So $0 < k < {c}$."),
             ("Хэвтээ шулууныг доороос дээш хөдөлгөж, огтлолцлын цэгийг тоолоорой.", "Move a horizontal line upwards and count the points where it meets the graph."),
             [f"Eq(Abs({sb}**(log({c}-Rational(1,2))/log({sb}))-{c}), Rational(1,2))", f"{c}-Rational(1,2) > 0", f"Eq({c}-{c}, 0)", f"{c}-({c}+1) < 0"], fig=plane(x=X, y=Y, paths=curve(lambda t: abs(float(b) ** t - c), X, Y, 1200)))


@F_.kind("modelling", 3, [(80, 11, 5, "0.8 = \\frac{2^3}{10}", "3 \\cdot 0.301 - 1 = -0.097", "0.097"), (90, 22, 10, "0.9 = \\frac{3^2}{10}", "2 \\cdot 0.477 - 1 = -0.046", "0.046"), (60, 5, 3, "0.6 = \\frac{2 \\cdot 3}{10}", "0.301 + 0.477 - 1 = -0.222", "0.222")])
def _(p, n, flat, f1, f2, val):
    d = dec(Q(p, 100))
    return P(f"Нэг хавтан шил гэрлийн ${p}\\%$-ийг нэвтрүүлнэ. Анхны гэрлийн $10\\%$-иас бага нь нэвтрэхийн тулд ийм шилийг хамгийн цөөндөө хэдийг давхарлах вэ? $\\log 2 \\approx 0.301$, $\\log 3 \\approx 0.477$ гэж аваарай.", f"One sheet of glass lets through ${p}\\%$ of the light. What is the least number of such sheets, one behind another, that let through less than $10\\%$ of the first light? Take $\\log 2 \\approx 0.301$ and $\\log 3 \\approx 0.477$.",
             f"${n}$", [o(n - 1, "off-one", f"${n-1}$ шил $10\\%$-иас илүү гэрэл нэвтрүүлнэ.", f"${n-1}$ sheets still let through more than $10\\%$."),
                        o(flat, "percent-of-first", f"Шил бүр анхны гэрлийн ${100-p}\\%$-ийг барина гэж үзжээ. Шил бүр өөрт нь ирсэн гэрлийн хувийг барьдаг.", f"That takes ${100-p}\\%$ of the first light at every sheet. Each sheet takes its share of the light that reaches it."),
                        o(n + 1, "off-one", f"${n}$ шил хангалттай.", f"${n}$ sheets are enough.")],
             (f"$n$ шилний дараа: ${d}^n < 0.1$, $n\\log {d} < -1$. ${f1}$ тул $\\log {d} \\approx {f2}$. $n > \\frac{{1}}{{{val}}}$ байх хамгийн бага бүхэл тоо ${n}$.", f"After $n$ sheets: ${d}^n < 0.1$, $n\\log {d} < -1$. Since ${f1}$, $\\log {d} \\approx {f2}$. The least whole number with $n > \\frac{{1}}{{{val}}}$ is ${n}$."),
             (f"$n$ шилний дараа гэрлийн ${d}^n$ хэсэг нь үлдэнэ. $\\log {d}$ утгыг $\\log 2$, $\\log 3$-аар илэрхийлээрэй.", f"After $n$ sheets the part ${d}^n$ of the light is left. Express $\\log {d}$ with $\\log 2$ and $\\log 3$."),
             [f"Rational({p},100)**{n} < Rational(1,10)", f"Rational({p},100)**{n-1} > Rational(1,10)", f"Eq(ceiling(1/Rational('{val}')), {n})"])


@F_.kind("multi-step", 4, [
    ("2^{x + 1} = 3^x", "\\log_{\\frac{3}{2}} 2", "\\left(\\frac{3}{2}\\right)^x = 2", [("\\log_{\\frac{2}{3}} 2", "upside-down", "Харьцаа урвуу байна: $2$ нь $\\frac{3^x}{2^x}$ харьцаатай тэнцүү.", "The quotient is upside down: $2$ equals $\\frac{3^x}{2^x}$."), ("\\log_6 2", "multiply", "Сууриудыг үржүүлжээ. Хоёр талыг $2^x$ зэрэгт хуваана.", "The bases were multiplied. Divide both sides by $2^x$."), ("\\log_3 2", "term-dropped", "Зүүн талын $2^x$ үржигдэхүүнийг орхижээ.", "The factor $2^x$ on the left was dropped.")], 2, 1, 3),
    ("5^x = 3^{x + 2}", "\\log_{\\frac{5}{3}} 9", "\\left(\\frac{5}{3}\\right)^x = 9", [("\\log_{\\frac{3}{5}} 9", "upside-down", "Харьцаа урвуу байна: $9$ нь $\\frac{5^x}{3^x}$ харьцаатай тэнцүү.", "The quotient is upside down: $9$ equals $\\frac{5^x}{3^x}$."), ("\\log_{15} 9", "multiply", "Сууриудыг үржүүлжээ. Хоёр талыг $3^x$ зэрэгт хуваана.", "The bases were multiplied. Divide both sides by $3^x$."), ("\\log_{\\frac{5}{3}} 2", "exponent-forgotten", "Баруун талд $2$ биш, $3^2 = 9$ үлдэнэ.", "What stays on the right is $3^2 = 9$, not $2$.")], 3, 2, 5),
    ("7^{x - 1} = 2^x", "\\log_{\\frac{7}{2}} 7", "\\left(\\frac{7}{2}\\right)^x = 7", [("\\log_{\\frac{2}{7}} 7", "upside-down", "Харьцаа урвуу байна: $7$ нь $\\frac{7^x}{2^x}$ харьцаатай тэнцүү.", "The quotient is upside down: $7$ equals $\\frac{7^x}{2^x}$."), ("\\log_{14} 7", "multiply", "Сууриудыг үржүүлжээ. Хоёр талыг $2^x$ зэрэгт хуваана.", "The bases were multiplied. Divide both sides by $2^x$."), ("\\log_5 7", "subtract-bases", "Сууриудыг хасжээ. $\\frac{7^x}{2^x}$ нь $5^x$ биш.", "The bases were subtracted. $\\frac{7^x}{2^x}$ is not $5^x$.")], 7, -1, 2)])
def _(e, r, how, w, a, d, b):
    # a^(x + d) = b^x has the root log_(b/a) a^d
    return P(f"${e}$ тэгшитгэлийг бодож, яг хариуг нэг логарифмаар бичээрэй.", f"Solve ${e}$. Write the exact answer as a single logarithm.",
             m(r), [o(*q) for q in w], (f"$x$-тэй хоёр зэргийг нэг талд цуглуулбал ${how}$. Иймд $x = {r}$.", f"Collecting the two powers with $x$ on one side gives ${how}$. So $x = {r}$."),
             ("Илтгэгч нь нийлбэр эсвэл ялгавар байгаа зэргийг хоёр хэсэгт салгаж, $x$-тэй зэргүүдийн харьцааг аваарай.", "Split the power whose exponent is a sum or difference, and take the quotient of the powers with $x$."),
             [f"Abs(N(({a}**(x+({d})) - {b}**x).subs(x, ({d})*log({a})/(log({b})-log({a}))))) < 10**(-9)"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Логарифм тэгшитгэл", "Logarithmic equations"),
         ("Нэг логарифм болгон хурааж, илтгэгч хэлбэрт шилжүүлээд, шийд бүрийг шалгана.", "Collect into one logarithm, rewrite as a power, and check every root."),
         ("Хураах, орлуулах, суурь солих аргаар логарифм тэгшитгэл бодож, тодорхойлогдох мужийг шалгах.", "Solve logarithmic equations by collecting, substituting and changing the base, and check the domain."),
         ("Анхны тэгшитгэлийн логарифм бүрийн доторх илэрхийлэл эерэг байх ёстой.", "The inside of every logarithm in the original equation has to be positive."))


@G.kind("stripped-drill", 1, [(2, -4, 5), (3, 8, 2), (10, -15, 2)])
def _(b, c, n):
    v = b ** n
    qe = lambda k: f"x^2 {sg(c)}x - {k} = 0"
    eq = f"{L(b, 'x')} + {L(b, f'({xp(c)})')} = {n}"
    return P(f"${eq}$ тэгшитгэлийг логарифмгүй, $x^2 + px + q = 0$ хэлбэрээр бичээрэй. Бодохгүй.{ten(eq)[0]}", f"Write ${eq}$ without logarithms, in the form $x^2 + px + q = 0$. Do not solve it.{ten(eq)[1]}",
             m(qe(v)), [o(f"{lin(2, c - v)} = 0", "product-law", "Доторх илэрхийллүүдийг нэмжээ. Логарифм нэмэгдэхэд доторх нь үржигдэнэ.", "The insides were added. Adding logarithms multiplies them."),
                        o(qe(n), "exponent-forgotten", f"Баруун тал ${n}$ биш, ${b}^{{{n}}}$ болно.", f"The right side becomes ${b}^{{{n}}}$, not ${n}$."),
                        o(qe(n * b), "multiply-exponent", f"${b}^{{{n}}}$ зэргийг үржвэр болгож боджээ.", f"The power ${b}^{{{n}}}$ was worked out as a product.")],
             (f"${L(b, f'(x({xp(c)}))')} = {n}$, $x({xp(c)}) = {b}^{{{n}}} = {v}$. Иймд ${qe(v)}$.", f"${L(b, f'(x({xp(c)}))')} = {n}$, $x({xp(c)}) = {b}^{{{n}}} = {v}$. So ${qe(v)}$."),
             ("Эхлээд нэг логарифм болгон хураагаад, дараа нь илтгэгч хэлбэрээр бичээрэй.", "Collect into one logarithm first and then write it as a power."), [f"Eq({b}**{n}, {v})", f"Eq(expand(x*(x+({c}))-{v}), x**2+({c})*x-{v})"])


def _q0(n, b):
    return ("exponent-forgotten", f"Доторх харьцааг ${n}$ гэж авчээ. Баруун тал ${b}^{n}$ болно.", f"The quotient inside was set equal to ${n}$. The right side becomes ${b}^{n}$.")


SUBT = ("quotient-law", "Доторх илэрхийллүүдийг хасжээ. Логарифм хасагдахад доторх нь хуваагдана.", "The insides were subtracted. Subtracting logarithms divides them.")


@G.kind("direct", 2, [
    ("\\log_3 (x + 7) - \\log_3 (x - 1) = 2", 2, "\\frac{x + 7}{x - 1} = 3^2,\\ x + 7 = 9x - 9,\\ x = 2", [(9, *_q0(2, 3)), (1, "bracket", "$x - 1$-ийг бүхэлд нь $9$-өөр үржүүлнэ.", "The whole of $x - 1$ is multiplied by $9$."), (Q(13, 5), "multiply-exponent", "$3^2$ зэргийг $6$ гэж боджээ.", "$3^2$ was worked out as $6$.")], ["Eq(Rational(2+7, 2-1), 3**2)"]),
    ("\\log_2 (3x + 2) - \\log_2 (x - 1) = 2", 6, "\\frac{3x + 2}{x - 1} = 2^2,\\ 3x + 2 = 4x - 4,\\ x = 6", [(-4, *_q0(2, 2)), (3, "bracket", "$x - 1$-ийг бүхэлд нь $4$-өөр үржүүлнэ.", "The whole of $x - 1$ is multiplied by $4$."), (Q(1, 2), *SUBT)], ["Eq(Rational(3*6+2, 6-1), 2**2)"]),
    ("\\log_5 (4x + 3) - \\log_5 (2x - 9) = 1", 8, "\\frac{4x + 3}{2x - 9} = 5,\\ 4x + 3 = 10x - 45,\\ x = 8", [(-6, *_q0(1, 5)), (2, "bracket", "$2x - 9$-ийг бүхэлд нь $5$-аар үржүүлнэ.", "The whole of $2x - 9$ is multiplied by $5$."), (Q(-7, 2), *SUBT)], ["Eq(Rational(4*8+3, 2*8-9), 5)"])])
def _(e, v, how, w, ch):
    return P(f"Тэгшитгэлийг бодоорой: ${e}$.", f"Solve ${e}$.", f"${v}$", [o(*q) for q in w], (f"${how}$. Доторх хоёр илэрхийлэл хоёулаа эерэг тул шийд хүчинтэй.", f"${how}$. Both insides are positive, so the root is valid."),
             ("Ялгаврыг нэг логарифм болгон хураагаарай.", "Collect the difference into one logarithm."), ch)


@G.kind("recall", 2, [
    ("(\\log_2 x)^2 - 5\\log_2 x + 6 = 0", "t^2 - 5t + 6 = 0", 2, 2, 3, "4", "8", ["Eq(2**2-5*2+6, 0)", "Eq(3**2-5*3+6, 0)", "Eq(2**3, 8)"], [("4,\\ 9", "swap-base", "Суурь ба илтгэгчийг сольжээ: $3^2$ биш, $2^3$.", "The base and the exponent are swapped: it is $2^3$, not $3^2$."), ("4", "one-of-two", "Квадрат тэгшитгэл хоёр язгууртай. Нэгийг нь орхижээ.", "The quadratic has two roots. One is missing.")]),
    ("(\\log_3 x)^2 - \\log_3 x - 2 = 0", "t^2 - t - 2 = 0", 3, 2, -1, "9", F(1, 3), ["Eq(2**2-2-2, 0)", "Eq((-1)**2-(-1)-2, 0)", "Eq(Integer(3)**(-1), Rational(1,3))"], [("9,\\ -3", "sign", "$3^{-1}$ нь $-3$ биш. Сөрөг илтгэгч урвуу тоо өгнө.", "$3^{-1}$ is not $-3$. A negative exponent gives a reciprocal."), ("9", "one-of-two", "$\\log_3 x = -1$ ч бас боломжтой. Логарифмын утга сөрөг байж болно.", "$\\log_3 x = -1$ is possible too. The value of a logarithm may be negative.")]),
    ("(\\log x)^2 - 2\\log x - 3 = 0", "t^2 - 2t - 3 = 0", 10, 3, -1, "1000", "0.1", ["Eq(3**2-2*3-3, 0)", "Eq((-1)**2-2*(-1)-3, 0)", "Eq(Integer(10)**(-1), Rational(1,10))"], [("1000,\\ -10", "sign", "$10^{-1}$ нь $-10$ биш. Сөрөг илтгэгч урвуу тоо өгнө.", "$10^{-1}$ is not $-10$. A negative exponent gives a reciprocal."), ("1000", "one-of-two", "$\\log x = -1$ ч бас боломжтой. Логарифмын утга сөрөг байж болно.", "$\\log x = -1$ is possible too. The value of a logarithm may be negative.")])])
def _(e, te, b, t1, t2, x1, x2, ch, w):
    l = L(b, "x")
    return P(f"${e}$ тэгшитгэлийн бүх шийдийг олоорой.{ten(e)[0]}", f"Find all the solutions of ${e}$.{ten(e)[1]}", m(f"{x1},\\ {x2}"),
             [o(f"{t1},\\ {t2}", "unfinished", f"Энэ нь ${l}$-ийн утгууд. $x$-ийг олох үлджээ.", f"These are the values of ${l}$. $x$ is still to be found."), *[o(*q) for q in w]],
             (f"$t = {l}$ гэвэл ${te}$, $t = {t1}$ эсвэл $t = {t2}$. Эндээс $x = {b}^{{{t1}}} = {x1}$ эсвэл $x = {b}^{{{t2}}} = {x2}$.", f"With $t = {l}$ this is ${te}$, so $t = {t1}$ or $t = {t2}$. Then $x = {b}^{{{t1}}} = {x1}$ or $x = {b}^{{{t2}}} = {x2}$."),
             (f"$t = {l}$ гэж орлуулаарай.", f"Substitute $t = {l}$."), ch)


@G.kind("find-the-mistake", 3, [
    (2, "x^2", "x", 6, 0, 8, ("Дорж", "Dorj"), "-3,\\ 3", "-64,\\ 64"),
    (3, "(x - 1)^2", "(x - 1)", 4, 1, 9, ("Туяа", "Tuya"), "-1,\\ 3", "-80,\\ 82"),
    (5, "(x + 2)^2", "(x + 2)", 2, -2, 5, ("Гантулга", "Gantulga"), "-3,\\ -1", "-27,\\ 23")])
def _(b, sq, ins_, n, h, r, nm, w1, w2):
    p, q = h + r, h - r
    ins = ins_.strip("()")
    l1, l2 = L(b, sq), L(b, ins_)
    return P(f"{nm[0]} ${l1} = {n}$ тэгшитгэлийг $2{l2} = {n}$ гэж хувиргаад зөвхөн $x = {p}$ гэсэн шийд олжээ. Анхны тэгшитгэлийн бүх шийдийг бичээрэй.", f"{nm[1]} turned ${l1} = {n}$ into $2{l2} = {n}$ and found only the solution $x = {p}$. Write all the solutions of the original equation.",
             m(f"{q},\\ {p}"), [o(p, "root-lost", f"${sq}$ илэрхийлэл ${ins}$ сөрөг үед ч эерэг байна. Бас нэг шийд бий.", f"${sq}$ is positive for a negative ${ins}$ too. There is one more solution."),
                                o(w1, "exponent-forgotten", f"${l2} = {n//2}$ гэдгээс ${ins} = {n//2}$ гэж бичиж болохгүй. Логарифмыг зэрэг болгоно.", f"${l2} = {n//2}$ does not give ${ins} = {n//2}$. Turn the logarithm into a power."),
                                o(w2, "square-root-missed", "Квадрат язгуур аваагүй байна.", "The square root was not taken.")],
             (f"${sq} = {b}^{{{n}}} = {r*r}$ тул ${ins} = {r}$ эсвэл ${ins} = {-r}$. Шийд нь $x = {p}$, $x = {q}$. $2{l2}$ гэж бичихэд ${ins} < 0$ тохиолдол хасагдаж, нэг шийд алдагдсан.", f"${sq} = {b}^{{{n}}} = {r*r}$, so ${ins} = {r}$ or ${ins} = {-r}$. The solutions are $x = {p}$ and $x = {q}$. Writing $2{l2}$ shuts out the case ${ins} < 0$, and one root is lost."),
             ("Зэргийн чанар хэрэглэхгүйгээр шууд илтгэгч хэлбэрт шилжүүлээрэй.", "Go straight to the form with a power, without the power law."), [f"Eq(({p}-({h}))**2, {b}**{n})", f"Eq(({q}-({h}))**2, {b}**{n})"])


@G.kind("multi-step", 3, [(2, 2, 6, 4, "8", ("хагас", "half")), (3, 2, 3, 2, "3\\sqrt{3}", ("хагас", "half")), (2, 3, 4, 3, "4", ("гуравны нэг", "a third"))])
def _(b, k, s, t, same, part):
    l1, l2 = L(b, "x"), L(b ** k, "x")
    return P(f"Тэгшитгэлийг бодоорой: ${l1} + {l2} = {s}$.", f"Solve ${l1} + {l2} = {s}$.", m(b ** t),
             [o(same, "base-ignored", f"Хоёр логарифмыг тэнцүү гэж үзжээ. ${l2}$ нь ${l1}$ логарифмын {part[0]} юм.", f"The two logarithms were taken to be equal. ${l2}$ is {part[1]} of ${l1}$."),
              o(t, "unfinished", f"Энэ нь ${l1}$ логарифмын утга. $x$-ийг олох үлджээ.", f"That is the value of ${l1}$. $x$ is still to be found."),
              o(b ** s, "term-dropped", "Хоёр дахь логарифмыг орхижээ.", "The second logarithm was dropped.")],
             (f"${l2} = \\frac{{1}}{{{k}}}{l1}$ тул ${F(k+1, k)}{l1} = {s}$. ${l1} = {t}$, $x = {b**t}$.", f"${l2} = \\frac{{1}}{{{k}}}{l1}$, so ${F(k+1, k)}{l1} = {s}$. ${l1} = {t}$, $x = {b**t}$."),
             (f"${l2}$ логарифмыг ${b}$ суурьт шилжүүлээрэй.", f"Change ${l2}$ to base ${b}$."), [f"Eq(Rational({t},{k})+{t}, {s})", f"Eq({b}**{t}, {b**t})", f"Eq(({b}**{k})**Rational({t},{k}), {b**t})"])


@G.kind("figure", 3, [(2, Q(5), "B", "A"), (3, Q(2, 5), "A", "B"), (2, Q(8, 3), "B", "A")])
def _(b, c, known, ask):
    h = abs(math.log(float(c), b))
    X, Y = (0, 7), (0, 4)
    lo, hi = min(c, 1 / c), max(c, 1 / c)
    assert known == ("B" if c > 1 else "A")
    l = L(b, "x")
    return P(f"Зурагт $y = |{l}|$ функцийн график ба түүнийг $A$, $B$ цэгт огтлох хэвтээ шулууныг өгчээ. ${known}$ цэгийн $x$ координат ${rat(c)}$ бол ${ask}$ цэгийн $x$ координатыг олоорой.", f"The figure shows the graph of $y = |{l}|$ and a horizontal line that meets it at $A$ and $B$. The $x$-coordinate of ${known}$ is ${rat(c)}$. Find the $x$-coordinate of ${ask}$.",
             m(1 / c), [o(2 - c, "linear-symmetry", "График $x = 1$ шулууны хувьд тэгш хэмтэй биш.", "The graph is not symmetric about the line $x = 1$."),
                        o(-c, "sign", "Сөрөг тоо логарифмгүй.", "A negative number has no logarithm."),
                        o(-1 / c, "sign", "Логарифмын утга тэмдгээ солино, харин $x$ эерэг хэвээр байна.", "The value of the logarithm changes its sign, but $x$ stays positive.")],
             (f"Хоёр цэгийн өндөр ижил тул логарифмууд нь эсрэг тэмдэгтэй: ${l} = -{L(b, rat(c))} = {L(b, rat(1/c))}$. $x = {rat(1/c)}$.", f"The points have the same height, so their logarithms are opposite: ${l} = -{L(b, rat(c))} = {L(b, rat(1/c))}$. $x = {rat(1/c)}$."),
             ("Модуль нь тэнцүү хоёр өөр тоо ямар тэмдэгтэй байх вэ?", "What signs do two different numbers with the same absolute value have?"), [f"Eq({S(c)}*{S(1/c)}, 1)", f"{S(lo)} < 1", f"{S(hi)} > 1"],
             fig=plane(x=X, y=Y, lines=[(0, round(h, 4), None, True)], paths=curve(lambda t: abs(math.log(t) / math.log(b)) if t > 0 else None, (0.001, 7), Y, 1500), points=[(round(float(lo), 4), round(h, 4), "A"), (round(float(hi), 4), round(h, 4), "B")]))


@G.kind("multi-step", 3, [
    (2, "\\log_2 x + \\log_2 y = 5", "\\log_2 x - \\log_2 y = 1", 3, 2, "8", "4", "6,\\ 4", "32,\\ 2", ["Eq(3+2, 5)", "Eq(3-2, 1)", "Eq(2**3, 8)", "Eq(2**2, 4)"]),
    (2, "2\\log_2 x + \\log_2 y = 7", "\\log_2 x - \\log_2 y = -1", 2, 3, "4", "8", "4,\\ 6", "128,\\ \\frac{1}{2}", ["Eq(2*2+3, 7)", "Eq(2-3, -1)", "Eq(2**2, 4)", "Eq(2**3, 8)"]),
    (10, "\\log x + 3\\log y = 1", "\\log x - \\log y = -3", -2, 1, "0.01", "10", "-20,\\ 10", "10,\\ 0.001", ["Eq(-2+3*1, 1)", "Eq(-2-1, -3)", "Eq(Integer(10)**(-2), Rational(1,100))"])])
def _(b, e1, e2, u, v, x, y, w1, w2, ch):
    lx, ly = L(b, "x"), L(b, "y")
    how = f"$x = {b}^{{{u}}} = {x}$, $y = {b}^{{{v}}} = {y}$"
    return P(f"Системийг бодоорой: ${e1}$, ${e2}$. Хариуг $(x,\\ y)$ хосоор бичээрэй.{ten(e1)[0]}", f"Solve the system ${e1}$, ${e2}$. Write the answer as an ordered pair $(x,\\ y)$.{ten(e1)[1]}",
             m(f"({x},\\ {y})"), [o(f"({u},\\ {v})", "unfinished", "Энэ нь логарифмуудын утга. $x$, $y$-ийг олох үлджээ.", "These are the values of the logarithms. $x$ and $y$ are still to be found."),
                                  o(f"({w1})", "multiply-exponent", "Суурийг логарифмын утгаар үржүүлжээ. Зэрэгт дэвшүүлнэ.", "The base was multiplied by the value of the logarithm. Raise it to that power."),
                                  o(f"({w2})", "system-not-solved", "Баруун талын тоонуудыг шууд $x$, $y$-ийн логарифм гэж авчээ. Эхлээд системийг бодно.", "The right sides were taken as the logarithms of $x$ and $y$. Solve the system first.")],
             (f"$u = {lx}$, $v = {ly}$ гэвэл шугаман систем гарна: $u = {u}$, $v = {v}$. {how}.", f"With $u = {lx}$ and $v = {ly}$ this is a linear system: $u = {u}$, $v = {v}$. {how}."),
             ("Хоёр логарифмыг шинэ хувьсагчаар тэмдэглэвэл шугаман систем болно.", "Name the two logarithms with new variables, and the system becomes linear."), ch)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Тэнцэтгэл биш ба олон алхамт бодлого", "Inequalities and multi-step problems"),
         ("Суурь $1$-ээс бага бол тэмдэг эргэнэ. Логарифмын доторх илэрхийлэл эерэг байх ёстой.", "If the base is less than $1$, the sign turns. The inside of a logarithm has to be positive."),
         ("Илтгэгч ба логарифм тэнцэтгэл бишийг тодорхойлогдох мужтай нь хамт бодож, алхам бүрийг үндэслэх.", "Solve exponential and logarithmic inequalities together with the domain, and justify every step."),
         ("Хоёр талыг нэг суурьтай болгоод, функц өсөх үү, буурах уу гэдгийг хараад илтгэгч эсвэл доторхыг жишнэ.", "Bring both sides to one base, see whether the function rises or falls, and compare the exponents or the insides."))
TURN = ("sign-not-flipped", "Суурь $1$-ээс бага тул тэмдэг эргэх ёстой.", "The base is less than $1$, so the sign has to turn.")


@H.kind("direct", 2, [
    ("\\left(\\frac{1}{2}\\right)^{3x - 1} \\ge \\frac{1}{32}", "x \\le 2", "\\left(\\frac{1}{2}\\right)^{3x - 1} \\ge \\left(\\frac{1}{2}\\right)^5,\\ 3x - 1 \\le 5,\\ x \\le 2", [("x \\ge 2", *TURN), ("x < 2", "strict", "$x = 2$ үед хоёр тал тэнцүү тул $2$ бас шийд.", "At $x = 2$ the two sides are equal, so $2$ is a solution too."), ("x \\le \\frac{4}{3}", "sign", "$-1$-ийг нөгөө талд шилжүүлэхдээ тэмдгийг нь солиогүй байна.", "The $-1$ was moved to the other side without changing its sign.")], ["Eq(Rational(1,2)**(3*2-1), Rational(1,32))", "Rational(1,2)**(3*1-1) >= Rational(1,32)", "Rational(1,2)**(3*3-1) < Rational(1,32)"]),
    ("\\left(\\frac{1}{3}\\right)^{2x + 1} > \\frac{1}{27}", "x < 1", "\\left(\\frac{1}{3}\\right)^{2x + 1} > \\left(\\frac{1}{3}\\right)^3,\\ 2x + 1 < 3,\\ x < 1", [("x > 1", *TURN), ("x \\le 1", "strict", "$x = 1$ үед хоёр тал тэнцүү, харин зүүн тал их байх ёстой.", "At $x = 1$ the two sides are equal, but the left side has to be greater."), ("x < 2", "sign", "$1$-ийг нөгөө талд шилжүүлэхдээ тэмдгийг нь солиогүй байна.", "The $1$ was moved to the other side without changing its sign.")], ["Eq(Rational(1,3)**(2*1+1), Rational(1,27))", "Rational(1,3)**(2*0+1) > Rational(1,27)"]),
    ("0.2^{x - 4} \\le 25", "x \\ge 2", "\\left(\\frac{1}{5}\\right)^{x - 4} \\le \\left(\\frac{1}{5}\\right)^{-2},\\ x - 4 \\ge -2,\\ x \\ge 2", [("x \\le 2", *TURN), ("x > 2", "strict", "$x = 2$ үед хоёр тал тэнцүү тул $2$ бас шийд.", "At $x = 2$ the two sides are equal, so $2$ is a solution too."), ("x \\ge 6", "exponent-sign", "$0.2^2$ нь $25$ биш. Илтгэгчийн тэмдгийг шалгаарай.", "$0.2^2$ is not $25$. Check the sign of the exponent.")], ["Eq(Rational(1,5)**(2-4), 25)", "Rational(1,5)**(3-4) <= 25", "Rational(1,5)**(1-4) > 25"])])
def _(e, r, how, w, ch):
    return P(f"Тэнцэтгэл бишийг бодоорой: ${e}$.", f"Solve ${e}$.", m(r), [o(*q) for q in w], (f"${how}$. Суурь $1$-ээс бага тул тэмдэг эргэсэн.", f"${how}$. The sign turned because the base is less than $1$."),
             ("Хоёр талыг нэг суурьтай зэрэг болгоорой. Энэ суурьтай функц өсөх үү, буурах уу?", "Write both sides as powers of one base. Does the function with this base increase or decrease?"), ch)


@H.kind("recall", 3, [
    ("\\log_{\\frac{1}{2}} (x - 1) > -2", "1 < x < 5", "0 < x - 1 < 4", "x - 1", [("x < 5", "domain"), ("x > 5", *TURN), ("1 \\le x \\le 5", "strict", "Захын утгууд орохгүй: $x = 1$ үед логарифм байхгүй, $x = 5$ үед хоёр тал тэнцүү.", "The end values do not count: at $x = 1$ there is no logarithm, and at $x = 5$ the two sides are equal.")], ["Eq(Rational(1,2)**(-2), 4)", "Eq(5-1, 4)", "Eq(1-1, 0)"], 1),
    ("\\log_{\\frac{1}{3}} (x + 2) \\ge -1", "-2 < x \\le 1", "0 < x + 2 \\le 3", "x + 2", [("x \\le 1", "domain"), ("x \\ge 1", *TURN), ("-2 \\le x \\le 1", "strict", "$x = -2$ үед доторх нь $0$ болно.", "At $x = -2$ the inside is $0$.")], ["Eq(Rational(1,3)**(-1), 3)", "Eq(1+2, 3)", "Eq(-2+2, 0)"], 1),
    ("\\log_3 (2x - 4) \\le 2", "2 < x \\le \\frac{13}{2}", "0 < 2x - 4 \\le 9", "2x - 4", [("x \\le \\frac{13}{2}", "domain"), ("x \\ge \\frac{13}{2}", "flip", "Суурь $1$-ээс их тул тэмдэг эргэхгүй.", "The base is greater than $1$, so the sign does not turn."), ("2 < x \\le 5", "multiply-exponent", "$3^2$ зэргийг $6$ гэж боджээ.", "$3^2$ was worked out as $6$.")], ["Eq(3**2, 9)", "Eq(2*Rational(13,2)-4, 9)", "Eq(2*2-4, 0)"], 0)])
def _(e, r, mid, ins, w, ch, small):
    a = ("Суурь $1$-ээс бага тул функц буурна", "The base is less than $1$, so the function decreases") if small else ("Суурь $1$-ээс их тул функц өснө", "The base is greater than $1$, so the function increases")
    dom = (f"Доторх ${ins}$ илэрхийлэл эерэг байх нөхцөлийг мартжээ.", f"The condition that the inside ${ins}$ is positive was forgotten.")
    return P(f"${e}$ тэнцэтгэл бишийг бодож, шийдийг давхар тэнцэтгэл бишээр бичээрэй.", f"Solve ${e}$ and write the solution as a double inequality.", m(r), [o(*q) if len(q) > 2 else o(*q, *dom) for q in w],
             (f"{a[0]}: ${mid}$. Иймд ${r}$.", f"{a[1]}: ${mid}$. So ${r}$."),
             ("Баруун талын тоог логарифм болгож бичээд доторхыг жишээрэй. Тодорхойлогдох мужийг бас бодоорой.", "Write the right side as a logarithm and compare the insides. Think of the domain too."), ch)


@H.kind("figure", 3, [
    (Q(2), 6, ">", "3 < x < 6", [("x > 3", "domain", "$x \\ge 6$ үед [B] байхгүй.", "For $x \\ge 6$ there is no [B]."), ("0 < x < 3", "flip", "Эдгээр утганд [A] нь бага байна.", "For these values [A] is the smaller one."), ("x < 3", "flip", "Эдгээр утганд [A] нь бага, эсвэл огт байхгүй.", "For these values [A] is smaller or does not exist.")]),
    (Q(3), 4, "<", "0 < x < 2", [("x < 2", "domain", "$x \\le 0$ үед [A] байхгүй.", "For $x \\le 0$ there is no [A]."), ("2 < x < 4", "flip", "Эдгээр утганд [A] нь их байна.", "For these values [A] is the larger one."), ("x > 2", "flip", "Эдгээр утганд [A] нь их, эсвэл [B] байхгүй.", "For these values [A] is larger or [B] does not exist.")]),
    (Q(1, 2), 8, ">", "0 < x < 4", [("4 < x < 8", "sign-not-flipped", "Суурь $1$-ээс бага тул доторх нь бага байхад логарифм их байна.", "The base is less than $1$, so the smaller inside has the larger logarithm."), ("x < 4", "domain", "$x \\le 0$ үед [A] байхгүй.", "For $x \\le 0$ there is no [A]."), ("x > 4", "sign-not-flipped", "Эдгээр утганд [A] нь бага, эсвэл [B] байхгүй.", "For these values [A] is smaller or [B] does not exist.")])])
def _(b, s, sign, r, w):
    a_, b_ = L(b, "x"), L(b, f"({s} - x)")
    X, Y = (-1, s + 1), (-4, 4)
    fl = lambda t: t.replace("[A]", f"${a_}$").replace("[B]", f"${b_}$")
    mid = s // 2
    ins = ">" if (sign == ">") != (b < 1) else "<"
    lb = float(math.log(float(b)))
    probe = mid + (1 if ins == ">" else -1)
    assert (math.log(probe) / lb > math.log(s - probe) / lb) == (sign == ">")
    return P(f"Зурагт $y = {a_}$ ба $y = {b_}$ функцийн графикийг өгчээ. ${a_} {sign} {b_}$ тэнцэтгэл бишийг бодож, шийдийг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graphs of $y = {a_}$ and $y = {b_}$. Solve ${a_} {sign} {b_}$ and write the solution as a double inequality.",
             m(r), [o(q[0], q[1], fl(q[2]), fl(q[3])) for q in w],
             (f"Хоёр логарифм $0 < x < {s}$ үед оршино. Графикууд $x = {s} - x$, өөрөөр хэлбэл $x = {mid}$ үед огтлолцоно. $x {ins} {s} - x$ байх ёстой тул ${r}$.", f"Both logarithms exist for $0 < x < {s}$. The graphs meet when $x = {s} - x$, that is at $x = {mid}$. We need $x {ins} {s} - x$, so ${r}$."),
             ("Аль график нь аль функцийнх болохыг асимптотоор нь ялгаарай.", "Use the asymptotes to tell which graph belongs to which function."), [f"Eq({mid}, {s}-{mid})", f"{probe} {ins} {s}-{probe}", f"N(log({probe})/log({S(b)})) {sign} N(log({s-probe})/log({S(b)}))"],
             fig=plane(x=X, y=Y, paths=curve(lg(b), (0.005, s + 1), Y, 900) + curve(lambda t: lg(b)(s - t), (-1, s - 0.005), Y, 900)))


@H.kind("find-the-mistake", 3, [
    ("Батаа $\\frac{1}{8} > \\frac{1}{4}$ гэж «баталжээ».", "Bataa “proved” that $\\frac{1}{8} > \\frac{1}{4}$.", ["3 > 2", "3\\log \\frac{1}{2} > 2\\log \\frac{1}{2}", "\\log \\frac{1}{8} > \\log \\frac{1}{4}", "\\frac{1}{8} > \\frac{1}{4}"], 2,
     ("$\\log \\frac{1}{2} < 0$. Сөрөг тоогоор үржүүлэхэд тэмдэг эргэх ёстой.", "$\\log \\frac{1}{2} < 0$. Multiplying by a negative number has to turn the sign."),
     {1: ("Энэ тэнцэтгэл биш үнэн.", "This inequality is true."), 3: ("Энэ алхам зэргийн чанараар өмнөх алхмаас зөв гарсан. Алдаа түүнээс өмнө байна.", "This step follows from the one before by the power law. The mistake is earlier."), 4: ("$\\log$ өсдөг функц тул энэ алхам өмнөх алхмаас зөв гарсан. Алдаа түүнээс өмнө байна.", "$\\log$ is increasing, so this step follows from the one before. The mistake is earlier.")}, ["log(Rational(1,2)) < 0"]),
    ("Оюунаа $\\left(\\frac{1}{2}\\right)^x > 8$ тэнцэтгэл бишийг боджээ.", "Oyunaa solved $\\left(\\frac{1}{2}\\right)^x > 8$.", ["\\log \\left(\\frac{1}{2}\\right)^x > \\log 8", "x\\log \\frac{1}{2} > \\log 8", "x > \\frac{\\log 8}{\\log \\frac{1}{2}}", "x > -3"], 3,
     ("$\\log \\frac{1}{2} < 0$. Сөрөг тоонд хуваахад тэмдэг эргэх ёстой: $x < -3$.", "$\\log \\frac{1}{2} < 0$. Dividing by a negative number has to turn the sign: $x < -3$."),
     {1: ("$\\log$ өсдөг функц тул тэмдэг хэвээр үлдэнэ. Энэ алхам зөв.", "$\\log$ is increasing, so the sign stays. This step is right."), 2: ("Энэ нь зэргийн чанар. Энэ алхам зөв.", "That is the power law. This step is right."), 4: ("Харьцаа нь үнэхээр $-3$. Алдаа түүнээс өмнө байна.", "The quotient really is $-3$. The mistake is earlier.")}, ["log(Rational(1,2)) < 0", "Eq(Rational(1,2)**(-3), 8)", "Rational(1,2)**0 < 8"]),
    ("Ганбат $\\log_5 (x + 4) = \\log_5 x + \\log_5 2$ тэгшитгэлийг боджээ.", "Ganbat solved $\\log_5 (x + 4) = \\log_5 x + \\log_5 2$.", ["\\log_5 (x + 4) = \\log_5 (x + 2)", "x + 4 = x + 2", "4 = 2", ("шийдгүй", "no solution")], 1,
     ("Логарифм нэмэгдэхэд доторх нь үржигдэнэ: $\\log_5 (x + 4) = \\log_5 2x$, эндээс $x = 4$.", "Adding logarithms multiplies the insides: $\\log_5 (x + 4) = \\log_5 2x$, so $x = 4$."),
     {2: ("Тэнцүү логарифмуудын доторх нь тэнцүү. Алдаа түүнээс өмнө байна.", "Equal logarithms have equal insides. The mistake is earlier."), 3: ("Хоёр талаас $x$-ийг хасах нь зөв. Алдаа түүнээс өмнө байна.", "Taking $x$ from both sides is right. The mistake is earlier."), 4: ("$4 = 2$ худал тул энэ дүгнэлт өмнөх алхмаас зөв гарсан. Алдаа түүнээс өмнө байна.", "$4 = 2$ is false, so this conclusion follows. The mistake is earlier.")}, ["Eq(4+4, 4*2)", "Ne(4+4, 4+2)"])])
def _(sm, se, rows, bad, why, fb, ch):
    t = lambda k: table([("Алхам", "Step")[k], ("Бичсэн нь", "Working")[k]], [[f"${i+1}$", r[k] if isinstance(r, tuple) else f"${r}$"] for i, r in enumerate(rows)])
    return P(f"{sm} Анхны алдаа гарсан алхмын дугаарыг бичээрэй.{t(0)}", f"{se} Write the number of the step with the first mistake.{t(1)}",
             f"${bad}$", [o(i, "later-step" if i > bad else "right-step", *fb[i]) for i in (1, 2, 3, 4) if i != bad], why,
             ("Алхам бүр өмнөхөөсөө зөв гарч байгаа эсэхийг нэг нэгээр нь шалгаарай.", "Check one by one whether each step follows from the one before."), ch)


@H.kind("recall", 4, [(3, 18, 4), (2, 16, 6), (5, 10, 2)])
def _(b, s, v):
    h = s // 2
    return P(f"${L(b, 'x')} + {L(b, f'({s} - x)')}$ илэрхийллийн хамгийн их утгыг олоорой.", f"Find the greatest value of ${L(b, 'x')} + {L(b, f'({s} - x)')}$.",
             f"${v}$", [o(h * h, "unfinished", "Энэ нь логарифмын доторх үржвэрийн хамгийн их утга.", "That is the greatest value of the product inside the logarithm."),
                        o(h, "unfinished", "Энэ нь $x$. Бодлогод илэрхийллийн утгыг асуусан.", "That is the $x$. The question asks for the value of the expression."),
                        o(L(b, s), "product-law", "Доторх илэрхийллүүдийг нэмжээ. Логарифм нэмэгдэхэд доторх нь үржигдэнэ.", "The insides were added. Adding logarithms multiplies them.")],
             (f"Илэрхийлэл нь ${L(b, f'(x({s} - x))')}$. $x({s} - x)$ үржвэр $x = {h}$ үед хамгийн их бөгөөд утга нь ${h*h}$. ${L(b, h*h)} = {v}$.", f"The expression is ${L(b, f'(x({s} - x))')}$. The product $x({s} - x)$ is greatest at $x = {h}$, where it is ${h*h}$. ${L(b, h*h)} = {v}$."),
             ("Нэг логарифм болгон хураагаад, доторх квадрат функцийн оройг олоорой.", "Collect into one logarithm and find the vertex of the quadratic inside."), [f"Eq({b}**{v}, {h}*({s}-{h}))", f"({h}+1)*({s}-{h}-1) < {h}*({s}-{h})", f"({h}-1)*({s}-{h}+1) < {h}*({s}-{h})"])


BOTH = ("domain", "Логарифм бүрийн доторх илэрхийлэл эерэг байх ёстойг тооцоогүй байна.", "The inside of each logarithm has to be positive. This was not used.")


@H.kind("multi-step", 4, [
    ("\\log_2 (\\log_3 x) < 1", "1 < x < 9", "0 < \\log_3 x < 2", [("x < 9", *BOTH), ("0 < x < 9", "domain", "$\\log_3 x$ өөрөө бас эерэг байх ёстой.", "$\\log_3 x$ itself has to be positive too."), ("1 < x < 6", "multiply-exponent", "$3^2$ зэргийг $6$ гэж боджээ.", "$3^2$ was worked out as $6$.")], ["Eq(2**1, 2)", "Eq(3**0, 1)", "Eq(3**2, 9)"]),
    ("\\log_{\\frac{1}{2}} (\\log_2 x) > -1", "1 < x < 4", "0 < \\log_2 x < 2", [("x > 4", "sign-not-flipped", "Гадна талын суурь $1$-ээс бага тул тэмдэг эргэх ёстой.", "The outer base is less than $1$, so the sign has to turn."), ("0 < x < 4", "domain", "$\\log_2 x$ өөрөө бас эерэг байх ёстой.", "$\\log_2 x$ itself has to be positive too."), ("x < 4", *BOTH)], ["Eq(Rational(1,2)**(-1), 2)", "Eq(2**0, 1)", "Eq(2**2, 4)"]),
    ("\\log_3 (\\log_2 x) \\le 1", "1 < x \\le 8", "0 < \\log_2 x \\le 3", [("x \\le 8", *BOTH), ("0 < x \\le 8", "domain", "$\\log_2 x$ өөрөө бас эерэг байх ёстой.", "$\\log_2 x$ itself has to be positive too."), ("1 < x \\le 6", "multiply-exponent", "$2^3$ зэргийг $6$ гэж боджээ.", "$2^3$ was worked out as $6$.")], ["Eq(3**1, 3)", "Eq(2**0, 1)", "Eq(2**3, 8)"])])
def _(e, r, mid, w, ch):
    return P(f"${e}$ тэнцэтгэл бишийг бодож, шийдийг давхар тэнцэтгэл бишээр бичээрэй.", f"Solve ${e}$ and write the solution as a double inequality.", m(r), [o(*q) for q in w],
             (f"Гадна талын логарифмаас ${mid}$. Эндээс ${r}$.", f"The outer logarithm gives ${mid}$. So ${r}$."),
             ("Эхлээд дотор талын логарифмыг нэг тоо гэж үзээд бодоорой. Тэр тоо ямар байх ёстой вэ?", "First treat the inner logarithm as one number. What must that number be like?"), ch)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Бүтцийг нь олж харвал бодолт богино.", "The work is short once you see the structure."),
         ("Нэгэн төрлийн илтгэгч тэгшитгэл, параметртэй бодлого, илтгэгчид нь логарифм орсон тэгшитгэлийг бодох.", "Solve homogeneous exponential equations, problems with a parameter, and exponents that contain logarithms."),
         ("Давтагдаж байгаа илэрхийллийг олж шинэ хувьсагчаар тэмдэглэнэ.", "Find the expression that repeats and give it a new name."))


@Z.kind("multi-step", 4, [
    ("3 \\cdot 4^x - 5 \\cdot 6^x + 2 \\cdot 9^x = 0", (3, -5, 2), "9^x", F(2, 3), "3t^2 - 5t + 2 = 0", F(2, 3), 1, 2, 3),
    ("2 \\cdot 4^x - 5 \\cdot 6^x + 3 \\cdot 9^x = 0", (2, -5, 3), "9^x", F(2, 3), "2t^2 - 5t + 3 = 0", F(3, 2), -1, 2, 3),
    ("4 \\cdot 9^x - 13 \\cdot 6^x + 9 \\cdot 4^x = 0", (4, -13, 9), "4^x", F(3, 2), "4t^2 - 13t + 9 = 0", F(9, 4), 2, 3, 2)])
def _(e, c, by, base, te, t2, x2, p, q):
    val = lambda x: f"Eq({c[0]}*Integer({p*p})**({x})+({c[1]})*Integer(6)**({x})+{c[2]}*Integer({q*q})**({x}), 0)"
    return P(f"${e}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all the solutions of ${e}$.", m(f"0,\\ {x2}"),
             [o(f"1,\\ {t2}", "unfinished", "Энэ нь орлуулсан хувьсагчийн утгууд. $x$-ийг олох үлджээ.", "These are the values of the new variable. $x$ is still to be found."),
              o(f"0,\\ {-x2}", "sign", "Хоёр дахь шийдийн тэмдэг буруу. Анхны тэгшитгэлд орлуулж шалгаарай.", "The sign of the second solution is wrong. Put it into the original equation and check."),
              o(x2, "root-lost", "Бас нэг шийд бий. $x = 0$ гэж шалгаарай.", "There is one more solution. Test $x = 0$.")],
             (f"Хоёр талыг ${by}$ зэрэгт хувааж $t = \\left({base}\\right)^x$ гэвэл ${te}$. $t = 1$ үед $x = 0$, $t = {t2}$ үед $x = {x2}$.", f"Divide by ${by}$ and put $t = \\left({base}\\right)^x$: ${te}$. $t = 1$ gives $x = 0$, and $t = {t2}$ gives $x = {x2}$."),
             (f"$4^x$, $6^x$, $9^x$ зэргүүдийг $2^x$ ба $3^x$-ээр илэрхийлээд бүх гишүүнийг ${by}$ зэрэгт хуваагаарай.", f"Write $4^x$, $6^x$, $9^x$ with $2^x$ and $3^x$, and divide every term by ${by}$."), [val(0), val(x2)])


@Z.kind("reverse", 4, [(4, 2, 4, "", 1, 4), (9, 3, 9, "2", 2, 3), (25, 5, 1, "", 1, 2)])
def _(sq, b, c, two, k, r):
    e = f"{sq}^x - {two}a \\cdot {b}^x + {c} = 0"
    te = f"t^2 - {two}at + {c} = 0"
    return P(f"${e}$ тэгшитгэл хоёр өөр бодит шийдтэй байх $a$-гийн бүх утгыг тэнцэтгэл бишээр бичээрэй.", f"The equation ${e}$ has two different real solutions. Write all possible values of $a$ as an inequality.",
             m(f"a > {r}"), [o(f"a < {-r},\\ a > {r}", "negative-power", f"$a < {-r}$ үед $t = {b}^x$ орлуулгын хоёр утга хоёулаа сөрөг гарна. Харин ${b}^x > 0$.", f"For $a < {-r}$ both values of $t = {b}^x$ come out negative, but ${b}^x > 0$."),
                             o(f"a \\ge {r}", "strict", f"$a = {r}$ үед $t = {b}^x$ ганц утгатай тул нэг л шийд гарна.", f"At $a = {r}$ there is only one value of $t = {b}^x$, so only one solution."),
                             o("a > 0", "discriminant", "Дискриминант эерэг байх нөхцөлийг мартжээ.", "The condition that the discriminant is positive was forgotten.")],
             (f"$t = {b}^x > 0$ гэвэл ${te}$. Хоёр өөр язгууртай байхын тулд $a^2 > {r*r}$. Язгууруудын үржвэр ${c}$ эерэг. Хоёулаа эерэг байхын тулд нийлбэр нь ч эерэг, өөрөөр хэлбэл $a > 0$ байна. Иймд $a > {r}$.", f"With $t = {b}^x > 0$ this is ${te}$. For two different roots, $a^2 > {r*r}$. The product ${c}$ of the roots is positive. For both to be positive their sum must be positive as well, that is $a > 0$. So $a > {r}$."),
             (f"$t = {b}^x$ гэж орлуулаарай. $t$-ийн хоёр утга хоёулаа ямар байх ёстой вэ?", f"Put $t = {b}^x$. What must both values of $t$ be like?"), [f"Eq(({k}*{r})**2-4*{c}, 0)", f"({k}*({r}+1))**2-4*{c} > 0", f"{k}*({r}+1) > 0"])


@Z.kind("multi-step", 4, [(3, 2, 3), (5, 2, 2), (2, 3, 3)])
def _(a, b, t):
    l, la = L(b, "x"), L(b, a)
    s = 2 * a ** t
    return P(f"Тэгшитгэлийг бодоорой: ${a}^{{{l}}} + x^{{{la}}} = {s}$.", f"Solve ${a}^{{{l}}} + x^{{{la}}} = {s}$.", f"${b**t}$",
             [o(t, "unfinished", f"Энэ нь ${l}$ логарифмын утга. $x$-ийг олох үлджээ.", f"That is the value of ${l}$. $x$ is still to be found."),
              o(a ** t, "unfinished", "Энэ нь нэг нэмэгдэхүүний утга.", "That is the value of one of the two terms."),
              o(b ** (t + 1), "off-one", f"Энэ $x$-д зүүн тал ${2*a**(t+1)}$ болно.", f"For this $x$ the left side is ${2*a**(t+1)}$.")],
             (f"$x = {b}^{{{l}}}$ тул $x^{{{la}}} = \\left({b}^{{{la}}}\\right)^{{{l}}} = {a}^{{{l}}}$. Иймд $2 \\cdot {a}^{{{l}}} = {s}$, ${l} = {t}$, $x = {b**t}$.", f"Since $x = {b}^{{{l}}}$, $x^{{{la}}} = \\left({b}^{{{la}}}\\right)^{{{l}}} = {a}^{{{l}}}$. So $2 \\cdot {a}^{{{l}}} = {s}$, ${l} = {t}$, $x = {b**t}$."),
             (f"$x = {b}^{{{l}}}$ гэж бичээд хоёр нэмэгдэхүүнийг жишээрэй.", f"Write $x = {b}^{{{l}}}$ and compare the two terms."), [f"Abs(N({a}**{t} + Integer({b**t})**(log({a})/log({b})) - {s})) < 10**(-9)"])


@Z.kind("recall", 5, [(2, 3, 36, Q(1, 2)), (4, 25, 10, Q(2)), (2, 5, 1000, Q(1, 3))])
def _(a, b, c, v):
    zx, zy = "\\frac{z}{x}", "\\frac{z}{y}"
    return P(f"${a}^x = {b}^y = {c}^z$ бөгөөд $x$, $y$, $z$ тоонууд тэгээс ялгаатай. ${zx} + {zy}$ илэрхийллийн утгыг олоорой.", f"${a}^x = {b}^y = {c}^z$, and the numbers $x$, $y$, $z$ are not zero. Find the value of ${zx} + {zy}$.",
             m(v), [o(1 / v, "upside-down", f"Харьцаа урвуу байна. ${a*b}$ тоог ${c}$ суурьтай зэрэг болгож шалгаарай.", f"The ratio is upside down. Write ${a*b}$ as a power of ${c}$ and check."),
                    o(L(c, a + b), "product-law", "Илтгэгчид нэмэгдэхэд зэргүүд үржигдэнэ, нэмэгдэхгүй.", "When exponents are added, the powers are multiplied, not added."),
                    o(1, "example", f"Сүүлийн суурь ${a*b}$ байсан бол $1$ гарах байсан.", f"It would be $1$ if the last base were ${a*b}$.")],
             (f"${a}^x = {c}^z$ тул ${a} = {c}^{{{zx}}}$. Мөн ${b} = {c}^{{{zy}}}$. Үржүүлбэл ${a*b} = {c}^{{{zx} + {zy}}}$, иймд утга нь ${rat(v)}$.", f"From ${a}^x = {c}^z$, ${a} = {c}^{{{zx}}}$. Also ${b} = {c}^{{{zy}}}$. Multiplying, ${a*b} = {c}^{{{zx} + {zy}}}$, so the value is ${rat(v)}$."),
             (f"${a}$ ба ${b}$ тоог хоёуланг нь ${c}$ суурьтай зэрэг болгож бичээрэй.", f"Write both ${a}$ and ${b}$ as powers of ${c}$."), [f"Eq(Integer({c})**{S(v)}, {a*b})"])


@Z.kind("compare", 5, [(2, 31), (3, 26), (2, 15)])
def _(b, N):
    fl = [max(k for k in range(9) if b ** k <= n) for n in range(1, N + 1)]
    r, top = sum(fl), max(fl)
    grp = [(k, fl.count(k)) for k in range(1, top + 1)]
    how = " + ".join(f"{c} \\cdot {k}" for k, c in grp)
    t = lambda x: f"[\\log_{{{b}}} {x}]"
    return P(f"$[a]$ гэж $a$ тооноос хэтрэхгүй хамгийн их бүхэл тоог тэмдэглэнэ. Нийлбэрийг олоорой: ${t(1)} + {t(2)} + {t(3)} + \\ldots + {t(N)}$.", f"$[a]$ stands for the greatest integer that is not greater than $a$. Find the sum ${t(1)} + {t(2)} + {t(3)} + \\ldots + {t(N)}$.",
             f"${r}$", [o(r + N, "off-one", "Нэмэгдэхүүн бүрийг нэгээр их авчээ. Дээш биш, доош бүхэл болгоно.", "Each term was taken one too large. Round down, not up."),
                        o(r - top * fl.count(top), "term-dropped", f"Утга нь ${top}$ байх сүүлийн бүлгийг орхижээ.", f"The last group, where the value is ${top}$, was left out."),
                        o(top * N, "last-for-all", "Бүх нэмэгдэхүүнийг сүүлийнхтэй нь тэнцүү гэж авчээ.", "Every term was taken to be equal to the last one.")],
             (f"${b}^k \\le n < {b}^{{k+1}}$ үед ${t('n')} = k$. Нийлбэр нь ${how} = {r}$.", f"When ${b}^k \\le n < {b}^{{k+1}}$, ${t('n')} = k$. The sum is ${how} = {r}$."),
             ("Утга нь $1$ байх хэдэн нэмэгдэхүүн байна вэ? Утга нь $2$ байх нь хэд вэ?", "How many terms have the value $1$? How many have the value $2$?"), [f"Eq({'+'.join(f'{k}*({b}**{k+1}-{b}**{k})' for k, _c in grp)}, {r})", f"Eq({b}**{top+1}-1, {N})"])


PARTS = [A, B, C, D, E_, F_, G, H, Z]
