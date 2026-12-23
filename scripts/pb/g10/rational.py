# -*- coding: utf-8 -*-
"""Grade 10 · Rational expressions and equations.

Skill: treat a fraction with x in it like a number fraction (factor, cancel,
multiply, divide, add, subtract), clear the denominators of an equation, and
keep track of the values of x that are not allowed.
What goes wrong: a term is cancelled instead of a factor, denominators are
added, the minus reaches only the first term of the second numerator, the
wrong fraction is turned over, an excluded value is given as a solution, and
times are added where rates should be.
Can do it: turns a work, speed or mixture story into a rational equation,
solves it, and rejects the root that the equation or the story does not allow.
"""
import re

from bank_kit import F, P, Part, Q, W, WHY, curve, geo_fig, lin, plane, polygon, rat, seg, table

UNIT, PREFIX = "rational-expressions", "g10-re"
TITLE = ("Рационал илэрхийлэл ба тэгшитгэл", "Rational Expressions & Equations")
BLURB = ("Хориотой утга олох, рационал илэрхийллийг хялбарчлах, үржүүлэх, хуваах, нэмэх, хасах, рационал тэгшитгэл бодох, ажил ба хурдны бодлого.",
         "Excluded values, simplifying, multiplying, dividing, adding and subtracting rational expressions, rational equations, and work and rate problems.")
MASTERY = {
    "skill": ("Рационал илэрхийллийг үржигдэхүүн болгон задалж хялбарчлан, дөрвөн үйлдэл хийж, рационал тэгшитгэлийг хориотой утгыг нь шалгаж бодно.",
              "Factor and simplify rational expressions, use the four operations on them, and solve rational equations while checking the excluded values."),
    "mistakes": [
        ("Үржигдэхүүний оронд нийлбэрийн гишүүнийг хураах.", "Cancelling a term of a sum instead of a factor."),
        ("Бутархай нэмэхдээ хуваариудыг нь нэмэх.", "Adding the denominators when adding fractions."),
        ("Хасахдаа хоёр дахь хүртвэрийг хаалтад хийхгүй байх.", "Subtracting without a bracket around the second numerator."),
        ("Хуваахдаа эхний бутархайг урвуулах.", "Turning over the first fraction in a division."),
        ("Хориотой утгыг тэгшитгэлийн шийд гэж бичих.", "Giving an excluded value as a solution."),
        ("Хамтын ажилд хурдыг биш, хугацааг нэмэх.", "Adding times instead of rates in shared work."),
    ],
    "canDo": ("Ажил, хурд, уусмалын бодлогод рационал тэгшитгэл зохиож бодоод, нөхцөлд таарахгүй шийдийг хасна.",
              "Turn a work, speed or mixture story into a rational equation, solve it and reject the root that does not fit."),
}
WHY.update({
    "excluded-from-top": ("Хүртвэр тэг байж болно. Хориотой утгыг хуваариас олно.", "The numerator may be zero. Excluded values come from the denominator."),
    "missed-value": ("Нэг утга дутуу байна.", "One value is missing."),
    "root-sign": ("Тэмдэг буруу байна. Хариугаа анхны бодлогод тавьж шалгаарай.", "The sign is wrong. Test your answer in the original problem."),
    "cancelled-terms": ("Нийлбэрийн гишүүнийг хураажээ. Зөвхөн үржигдэхүүнийг хураана.", "A term of a sum was cancelled. Only factors can be cancelled."),
    "opposite-lost": ("$a - b$ ба $b - a$ эсрэг тэмдэгтэй. Хураахад $-1$ үлдэнэ.", "$a - b$ and $b - a$ have opposite signs. Cancelling them leaves $-1$."),
    "upside-down": ("Хүртвэр, хуваарийг сольжээ.", "The numerator and denominator are swapped."),
    "lcd-not-least": ("Энэ нь ерөнхий хуваарь боловч хамгийн бага нь биш.", "This is a common denominator, but not the least one."),
    "lcd-too-small": ("Энэ нь хуваарь бүрд хуваагдахгүй байна.", "This is not divisible by every denominator."),
    "denominators-added": ("Хуваариудыг нэмжээ. Эхлээд ерөнхий хуваарьт шилжүүлнэ.", "The denominators were added. First write both over a common denominator."),
    "numerator-not-scaled": ("Ерөнхий хуваарьт шилжүүлэхдээ хүртвэрийг үржүүлээгүй байна.", "The numerators were not multiplied when the denominator changed."),
    "bracket-lost": ("Хасах тэмдэг хоёр дахь хүртвэрийн гишүүн бүрд хамаарна.", "The minus applies to every term of the second numerator."),
    "not-turned-over": ("Хуваахын оронд шууд үржүүлжээ. Хуваагчийг урвуулах хэрэгтэй.", "The fractions were multiplied. The divisor has to be turned over first."),
    "turned-first": ("Эхний бутархайг урвуулжээ. Хуваагчийг, өөрөөр хэлбэл хоёр дахийг урвуулна.", "The first fraction was turned over. Turn over the divisor, the second one."),
    "kept-excluded": ("Энэ утгад хуваарь тэг болно, иймд шийд биш.", "This value makes a denominator zero, so it is not a solution."),
    "times-added": ("Хугацааг нэмэх, хасах биш, нэг цагт хийх хэсгийг нэмж, хасна.", "Work with the part done in one hour, not with the times themselves."),
    "times-averaged": ("Дундаж авсан байна. Хамт ажиллахад хамгийн хурдан нь дангаараа дуусгахаас ч түргэн дуусна.", "This is an average. Together the work ends sooner than the fastest one alone."),
    "halfway-answer": ("Энэ нь завсрын хариу. Асуултыг дахин уншаарай.", "This is a halfway result. Read the question again."),
    "slip": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "swapped-letters": ("Хоёр тооны байрыг сольжээ.", "The two numbers are swapped."),
    "factor-left-out": ("Нэг үржигдэхүүнийг орхижээ.", "One factor was left out."),
})


# --- maths on the page -> sympy, so that a check reads what the pupil reads ---
def px(t):
    """LaTeX of an expression -> a sympy string: fractions, roots, powers, implied products."""
    t = t.strip("$").replace("\\left", "").replace("\\right", "").replace("\\cdot", "*").replace("\\div", "/").replace("\\ ", " ")
    pos = 0

    def group():
        nonlocal pos
        assert t[pos] == "{", t[pos:]
        depth, start = 0, pos + 1
        while True:
            depth += {"{": 1, "}": -1}.get(t[pos], 0)
            pos += 1
            if depth == 0:
                return px(t[start:pos - 1])
    out = []

    def put(s, value=True):
        if value and out and re.search(r"[\w)]$", out[-1]):
            out.append("*")
        out.append(s)
    while pos < len(t):
        c = t[pos]
        if t.startswith("\\frac", pos):
            pos += 5
            a = group()
            put(f"(({a})/({group()}))")
        elif t.startswith("\\sqrt", pos):
            pos += 5
            n = "2"
            if t[pos] == "[":
                n, pos = t[pos + 1:t.index("]", pos)], t.index("]", pos) + 1
            put(f"root({group()}, {n})")
        elif c == "^":
            pos += 1
            if t[pos] == "{":
                e = group()
            else:
                e, pos = t[pos], pos + 1
            out.append(f"**({e})")
        elif c == "(":
            put("(")
            pos += 1
        elif c.isdigit():
            m = re.match(r"\d+(?:\.\d+)?", t[pos:]).group(0)
            put(m)
            pos += len(m)
        elif c.isalpha():
            put(c)
            pos += 1
        elif c == " ":
            pos += 1
        else:
            assert c in "+-*/)", (c, t)
            out.append(c)
            pos += 1
    return "".join(out)


def same(a, b):
    """a and b, both as printed, are the same expression."""
    return f"Eq(simplify(({px(a)}) - ({px(b)})), 0)"


def at(e, v, r, x="x"):
    """The printed expression e has the value r at x = v."""
    return f"Eq(({px(e)}).subs({x}, {rq(v)}), {rq(r)})"


def rq(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def solved(l, r, *vals, x="x"):
    """The printed equation l = r has exactly these solutions (solve drops the excluded ones)."""
    return f"Eq(FiniteSet(*solve(({px(l)}) - ({px(r)}), {x})), FiniteSet({', '.join(rq(v) for v in vals)}))"


def excluded(den, *vals):
    return f"Eq(FiniteSet(*solve({px(den)}, x)), FiniteSet({', '.join(rq(v) for v in vals)}))"


# --- writing ---------------------------------------------------------------
def m(t):
    return f"${t}$"


def quad(b, c):
    """x^2 + bx + c."""
    t = "x^2"
    if b:
        t += (" + " if b > 0 else " - ") + ("" if abs(b) == 1 else str(abs(b))) + "x"
    return t + (f" {'+' if c > 0 else '-'} {abs(c)}" if c else "")


def fx(a):
    """The factor that is zero at x = a."""
    return "x" if a == 0 else f"({lin(1, -a)})"


def prod(p, q):
    return quad(-(p + q), p * q)


def xs(*v):
    return "$" + ",\\ ".join(f"x = {rat(a)}" for a in v) + "$"


def pole(k, a, b=0):
    return lambda t: None if abs(t - a) < 1e-9 else float(k) / (t - a) + float(b)


def hours(v):
    return (f"${rat(v)}$ цаг", f"${rat(v)}$ hours")


def kmh(v):
    return (f"${rat(v)}$ км/ц", f"${rat(v)}$ km/h")


def rect(left, bottom):
    left, bottom = left.replace("-", "−"), bottom.replace("-", "−")
    return geo_fig({"a": (0, 0), "b": (7, 0), "c": (7, 4), "d": (0, 4)}, [seg("a", "b", bottom), seg("b", "c"), seg("c", "d"), seg("d", "a", left)], height=130)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Утга ба хориотой утга", "Values and excluded values"),
         ("Хуваарийг тэг болгодог утга хориотой. Хүртвэр тэг байж болно.", "A value that makes the denominator zero is excluded. The numerator may be zero."),
         ("Рационал илэрхийллийн утга, хориотой утгыг олох.", "Find values and excluded values of a rational expression."),
         ("Хуваарийг үржигдэхүүн болгон задалж, үржигдэхүүн бүрийг тэгтэй тэнцүүлнэ.", "Factor the denominator and set each factor equal to zero."))


@A.kind("direct", 1, [(-3, 1, 1, -3), (2, 1, -1, -2), (5, 2, 4, -5)])
def _(p, a, q, c):
    n, d = quad(0, p), lin(a, q)
    N, D = c * c + p, a * c + q
    v = Q(N, D)
    return P(f"$x = {c}$ үед ${F(n, d)}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${F(n, d)}$ when $x = {c}$.",
             m(rat(v)), [(m(rat(Q(-c * c + p, D))), "square-of-negative", (f"$({c})^2$ эерэг тоо.", f"$({c})^2$ is positive.")), (m(rat(Q(D, N))), "upside-down"), (m(rat(Q(N, -a * c + q))), "root-sign", (f"Хуваарьт $x = {c}$ биш, эсрэг тоог нь орлуулжээ.", f"The opposite of ${c}$ was put into the denominator."))],
             (f"Хүртвэр $({c})^2 {'+' if p > 0 else '-'} {abs(p)} = {N}$, хуваарь ${D}$. Утга нь ${F(N, D).replace('{-', '{-')} = {rat(v)}$.", f"The numerator is $({c})^2 {'+' if p > 0 else '-'} {abs(p)} = {N}$ and the denominator is ${D}$. The value is ${F(N, D)} = {rat(v)}$."),
             ("Хүртвэр, хуваарийг тус тусад нь бодоорой.", "Work out the numerator and the denominator separately."), [at(F(n, d), c, v)])


@A.kind("direct", 1, [(4, 2, -6), (-7, 3, 12), (-2, 5, -4)])
def _(p, a, b):
    e, v = F(lin(1, p), lin(a, b)), Q(-b, a)
    return P(f"${e}$ илэрхийллийн хориотой утгыг олоорой.", f"Find the excluded value of ${e}$.",
             xs(v), [(xs(-p), "excluded-from-top"), (xs(-v), "root-sign"), (xs(-b), "halfway-answer", ("$x$-ийн коэффициентод хуваах үлджээ.", "It still has to be divided by the coefficient of $x$."))],
             (f"Хуваарийг тэгтэй тэнцүүлнэ: ${lin(a, b)} = 0$, $x = {rat(v)}$.", f"Set the denominator equal to zero: ${lin(a, b)} = 0$, $x = {rat(v)}$."),
             ("Аль хэсэг нь тэг байж болохгүй вэ?", "Which part may not be zero?"), [excluded(lin(a, b), v)])


@A.kind("multi-step", 2, [(2, -5, 1), (0, 6, -3), (-3, -4, 8)])
def _(r, s, p):
    d = prod(r, s)
    return P(f"${F(lin(1, p), d)}$ илэрхийллийн бүх хориотой утгыг олоорой.", f"Find every excluded value of ${F(lin(1, p), d)}$.",
             xs(r, s), [(xs(-r, -s), "root-sign"), (xs(s), "missed-value"), (xs(r, s, -p), "excluded-from-top")],
             (f"${d} = {fx(r)}{fx(s)}$. Үржвэр $x = {r}$ ба $x = {s}$ үед тэг болно.", f"${d} = {fx(r)}{fx(s)}$. The product is zero when $x = {r}$ and when $x = {s}$."),
             ("Хуваарийг үржигдэхүүн болгон задлаарай.", "Factor the denominator."), [excluded(d, r, s), same(d, fx(r) + fx(s))])


@A.kind("explain", 2, [("7", 9), ("x", 4), ("x - 1", 25)])
def _(n, c):
    r = int(c ** 0.5)
    return P(f"${F(n, quad(0, c))}$ илэрхийлэл хориотой утгатай юу? Шалтгааныг бичээрэй.", f"Does ${F(n, quad(0, c))}$ have an excluded value? Give a reason.",
             (f"Үгүй, ${quad(0, c)}$ үргэлж эерэг.", f"No, ${quad(0, c)}$ is always positive."),
             [((f"Тийм, $x = {r}$ ба $x = -{r}$.", f"Yes, $x = {r}$ and $x = -{r}$."), "root-sign", (f"$x = {r}$ үед хуваарь ${2 * c}$ болно, тэг биш.", f"When $x = {r}$ the denominator is ${2 * c}$, not zero.")),
              ((f"$x = -{c}$ хориотой.", f"$x = -{c}$ is excluded."), "root-sign", (f"$x = -{c}$ үед $x^2$ эерэг, хуваарь тэг болохгүй.", f"When $x = -{c}$, $x^2$ is positive and the denominator is not zero.")),
              (("$x = 0$ хориотой.", "$x = 0$ is excluded."), "excluded-from-top", (f"$x = 0$ үед хуваарь ${c}$ болно, тэг биш.", f"When $x = 0$ the denominator is ${c}$, not zero."))],
             (f"$x^2 \\ge 0$ тул ${quad(0, c)} \\ge {c}$. Хуваарь хэзээ ч тэг болохгүй.", f"$x^2 \\ge 0$, so ${quad(0, c)} \\ge {c}$. The denominator is never zero."),
             ("$x^2$ хамгийн багадаа хэд байх вэ?", "What is the smallest that $x^2$ can be?"), [f"{-4 * c} < 0", f"Eq((x**2 + {c}).subs(x, 0), {c})"])


@A.kind("reverse", 3, [(2, -5), (-1, -6), (3, 7)])
def _(r, s):
    b, c = -(r + s), r * s
    d = "x^2 + bx + c"
    return P(f"${F(1, d)}$ илэрхийллийн хориотой утгууд нь ${r}$ ба ${s}$. $b$, $c$-г олоорой.", f"The excluded values of ${F(1, d)}$ are ${r}$ and ${s}$. Find $b$ and $c$.",
             f"$b = {b},\\ c = {c}$", [(f"$b = {-b},\\ c = {c}$", "root-sign"), (f"$b = {b},\\ c = {-c}$", "root-sign"), (f"$b = {-r - s - 2 * min(r, s)},\\ c = {c}$", "slip"), (f"$b = {-b},\\ c = {-c}$", "root-sign")],
             (f"Хуваарь нь ${fx(r)}{fx(s)} = {prod(r, s)}$ байх ёстой.", f"The denominator must be ${fx(r)}{fx(s)} = {prod(r, s)}$."),
             ("Хориотой утга бүрээс нэг үржигдэхүүн бичээрэй.", "Write one factor for each excluded value."), [excluded(prod(r, s), r, s), f"Eq({b}, {-r - s})"])


@A.kind("compare", 3, [(3, -3), (-4, 2), (0, 5)])
def _(bad, ok):
    n, d = prod(bad, ok), lin(1, -bad)
    return P(f"$x$-ийн ямар утгад ${F(n, d)}$ илэрхийллийн утга $0$ байх вэ?", f"For which $x$ is the value of ${F(n, d)}$ equal to $0$?",
             xs(ok), [(xs(bad), "kept-excluded"), (xs(ok, bad), "kept-excluded", (f"$x = {bad}$ үед хуваарь тэг болно.", f"When $x = {bad}$ the denominator is zero.")), (xs(-ok), "root-sign"), (xs(0), "halfway-answer", ("Асуултад $x$ биш, илэрхийллийн утга тэг байхыг асуусан.", "The question asks when the value is zero, not for $x$ equal to zero."))],
             (f"Хүртвэр ${n} = 0$ үед $x = {ok}$ эсвэл $x = {bad}$. Харин $x = {bad}$ хориотой, иймд зөвхөн $x = {ok}$.", f"The numerator ${n} = 0$ when $x = {ok}$ or $x = {bad}$. But $x = {bad}$ is excluded, so only $x = {ok}$ works."),
             ("Хүртвэр тэг, хуваарь тэг биш байх ёстой.", "The numerator must be zero and the denominator must not."), [at(F(n, d), ok, 0), excluded(d, bad), excluded(n, bad, ok)])


@A.kind("figure", 3, [(4, 2, 4), (6, -1, 2), (-4, 1, 3)])
def _(k, a, x0):
    y0 = Q(k, x0 - a)
    e = F(k, "x - a") if k > 0 else "-" + F(-k, "x - a")
    return P(f"$y = {e}$ функцийн графикийг зурж, нэг цэгийг тэмдэглэжээ. $a$-г олоорой.", f"The graph of $y = {e}$ is drawn with one point marked. Find $a$.",
             m(a), [(m(-a), "root-sign"), (m(x0), "halfway-answer", ("Энэ нь тэмдэглэсэн цэгийн $x$.", "That is the $x$ of the marked point.")), (m(rat(y0)), "swapped-letters", ("Энэ нь тэмдэглэсэн цэгийн $y$.", "That is the $y$ of the marked point.")), (m(x0 + abs(k)), "slip")],
             (f"$x = {x0}$ үед $y = {rat(y0)}$, иймд ${x0} - a = {x0 - a}$, $a = {a}$. График $x = {a}$ шулуунтай огтлолцохгүй, учир нь энэ утга хориотой.", f"When $x = {x0}$, $y = {rat(y0)}$, so ${x0} - a = {x0 - a}$ and $a = {a}$. The graph never meets the line $x = {a}$, because that value is excluded."),
             ("Тэмдэглэсэн цэгийн координатыг томьёонд орлуулаарай.", "Put the coordinates of the marked point into the formula."), [f"Eq(Rational({k}, {x0} - ({a})), {y0})"],
             fig=plane(x=(-7, 7), y=(-7, 7), paths=curve(pole(k, a), (-7, 7), (-7, 7), 140), points=[(x0, int(y0))]))


@A.kind("figure", 3, [(6, 2, (0, 1, 2, 3, 5)), (12, -3, (-5, -3, -1, 0, 1)), (-8, 1, (-1, 0, 1, 3, 5))])
def _(k, a, X):
    def tab(none):
        return table(["$x$", *[m(v) for v in X]], [["$y$", *[none if v == a else m(rat(Q(k, v - a))) for v in X]]])
    return P(f"$y = {F('k', 'x - a')}$ функцийн хүснэгт өгөгдөв. $k$, $a$-г олоорой.{tab('байхгүй')}", f"The table is for $y = {F('k', 'x - a')}$. Find $k$ and $a$.{tab('none')}",
             f"$k = {k},\\ a = {a}$", [(f"$k = {k},\\ a = {-a}$", "root-sign"), (f"$k = {-k},\\ a = {a}$", "root-sign"), (f"$k = {-k},\\ a = {-a}$", "root-sign")],
             (f"$x = {a}$ үед утга байхгүй, иймд $a = {a}$. $x = {X[-1]}$ үед $y = {rat(Q(k, X[-1] - a))}$, эндээс $k = {k}$.", f"There is no value when $x = {a}$, so $a = {a}$. When $x = {X[-1]}$, $y = {rat(Q(k, X[-1] - a))}$, which gives $k = {k}$."),
             ("Утга байхгүй баганаас эхлээрэй.", "Start with the column that has no value."), [f"Eq(Rational({k}, {v} - ({a})), {rq(Q(k, v - a))})" for v in X if v != a])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Рационал илэрхийллийг хялбарчлах", "Simplifying"),
         ("Хүртвэр, хуваарийг задалж, зөвхөн нийтлэг үржигдэхүүнийг хураана.", "Factor the top and the bottom and cancel common factors only."),
         ("Нийтлэг үржигдэхүүнийг хурааж, илэрхийллийг хялбарчлах.", "Cancel common factors to simplify."),
         ("Эхлээд үржигдэхүүн болгон задалж, дараа нь хураана.", "Factor first, then cancel."))


@B.kind("direct", 1, [(3, 4, 9, "x"), (5, -2, 15, "x^2"), (4, 7, 8, "x")])
def _(a, b, c, t):
    e, k = F(lin(a, a * b), f"{c}{t}"), c // a
    r = F(lin(1, b), f"{k}{t}")
    return P(f"Хялбарчлаарай: ${e}$", f"Simplify ${e}$.",
             m(r), [(m(F(lin(1, a * b), f"{k}{t}")), "distribute-first-term-only", ("Нийтлэг үржигдэхүүнийг гишүүн бүрээс гаргана.", "The common factor comes out of every term.")), (m(rat(Q(1 + b, k))), "cancelled-terms"), (m(F(lin(1, -b), f"{k}{t}")), "root-sign", ("Хүртвэрийн тэмдэг өөрчлөгдөх ёсгүй.", "The sign in the numerator should not change.")), (m(F(lin(1, b), k)), "cancelled-terms")],
             (f"${e} = {F(f'{a}({lin(1, b)})', f'{c}{t}')} = {r}$.",) * 2,
             ("Хүртвэрээс нийтлэг тоог хаалтын өмнө гаргаарай.", "Take the common number out of the numerator."), [same(e, r)])


@B.kind("direct", 2, [(3, -2, -4), (7, 4, -4), (0, 6, 5)])
def _(p, q, r):
    n, d = prod(p, r), prod(q, r)
    e, v = F(n, d), F(lin(1, -p), lin(1, -q))
    return P(f"Хялбарчлаарай: ${e}$", f"Simplify ${e}$.",
             m(v), [(m(F(lin(1, p) if p else lin(1, 0), lin(1, q))), "root-sign"), (m(F(lin(1, -q), lin(1, -p))), "upside-down"), (m(F(lin(1, -r), lin(1, -q))), "factor-left-out", ("Өөр үржигдэхүүнийг хураажээ.", "A different factor was cancelled.")), (m(F(lin(1, -p), lin(1, -r))), "factor-left-out", ("Өөр үржигдэхүүнийг хураажээ.", "A different factor was cancelled."))],
             (f"${e} = {F(fx(p) + fx(r), fx(q) + fx(r))} = {v}$.",) * 2,
             ("Хүртвэр, хуваарийг тус тусад нь задлаарай.", "Factor the numerator and the denominator separately."), [same(e, v), same(n, fx(p) + fx(r)), same(d, fx(q) + fx(r))])


@B.kind("compare", 3, [("49 - x^2", "x - 7", "-x - 7", "\\frac{(7 - x)(7 + x)}{x - 7}", ("x + 7", "x - 7", "7 - x")),
                       ("x^2 - 5x", "5 - x", "-x", "\\frac{x(x - 5)}{5 - x}", ("x", "x - 1", "-5x")),
                       ("12 - 4x", "x^2 - 9", "-\\frac{4}{x + 3}", "\\frac{4(3 - x)}{(x - 3)(x + 3)}", ("\\frac{4}{x + 3}", "\\frac{4}{x - 3}", "-\\frac{4}{x - 3}"))])
def _(n, d, v, mid, bad):
    e = F(n, d)
    return P(f"Хялбарчлаарай: ${e}$", f"Simplify ${e}$.",
             m(v), [(m(bad[0]), "opposite-lost"), (m(bad[1]), "slip", ("Хураасны дараа үлдсэн үржигдэхүүн буруу байна.", "The factor left after cancelling is wrong.")), (m(bad[2]), "slip", ("Хураасны дараа үлдсэн үржигдэхүүн буруу байна.", "The factor left after cancelling is wrong."))],
             (f"${e} = {mid} = {v}$. Хүртвэр, хуваарийн хоёр хаалт зөвхөн тэмдгээрээ ялгаатай тул хураахад $-1$ үлдэнэ.", f"${e} = {mid} = {v}$. The two brackets differ only in sign, so cancelling them leaves $-1$."),
             ("$3 - 8$ ба $8 - 3$-ыг харьцуулаарай.", "Compare $3 - 8$ and $8 - 3$."), [same(e, v), same(e, mid)])


@B.kind("reverse", 3, [(-2, 1, -4), (5, -3, 2), (0, 4, -1)])
def _(p, q, r):
    l, d = F(lin(1, -p), lin(1, -q)), prod(q, r)
    v = fx(p) + fx(r)
    return P(f"${l} = {F('N', d)}$ байх $N$-ийг үржигдэхүүн болгон задалсан хэлбэрээр бичээрэй.", f"Find $N$ in factored form if ${l} = {F('N', d)}$.",
             m(v), [(m(fx(p) + fx(q)), "factor-left-out", ("Буруу үржигдэхүүнээр үржүүлжээ. Шинэ хуваарьт юу нэмэгдсэнийг хараарай.", "The wrong factor was used. See what is new in the second denominator.")), (m(lin(1, -r)), "factor-left-out"), (m(fx(p) + fx(-r)), "root-sign"), (m(lin(1, -p)), "numerator-not-scaled")],
             (f"${d} = {fx(q)}{fx(r)}$. Хуваарь ${fx(r)}$ дахин өссөн тул хүртвэрийг ч мөн адил үржүүлнэ: $N = {v}$.", f"${d} = {fx(q)}{fx(r)}$. The denominator was multiplied by ${fx(r)}$, so the numerator is too: $N = {v}$."),
             ("Шинэ хуваарийг задлаад хуучинтай нь жишээрэй.", "Factor the new denominator and compare it with the old one."), [same(l, F(v, d))])


@B.kind("figure", 3, [(3, 5), (2, 7), (-1, 6)])
def _(w, l):
    s, a = lin(1, w), quad(w + l, w * l)
    return P(f"Тэгш өнцөгтийн талбай ${a}$ см², нэг тал нь ${s}$ см. Периметрийг $x$-ээр илэрхийлж хялбарчлаарай.", f"A rectangle has area ${a}$ cm² and one side ${s}$ cm. Write its perimeter in terms of $x$ and simplify.",
             (f"${lin(4, 2 * (w + l))}$ см", f"${lin(4, 2 * (w + l))}$ cm"),
             [((f"${lin(2, w + l)}$ см", f"${lin(2, w + l)}$ cm"), "halfway-answer", ("Энэ нь хоёр талын нийлбэр, периметрийн хагас.", "That is the sum of two sides, half of the perimeter.")),
              ((f"${lin(1, l)}$ см", f"${lin(1, l)}$ cm"), "halfway-answer", ("Энэ нь нөгөө талын урт.", "That is the length of the other side.")),
              ((f"${lin(4, w + l)}$ см", f"${lin(4, w + l)}$ cm"), "distribute-first-term-only", ("Сул гишүүнийг ч $2$-оор үржүүлнэ.", "The constant has to be doubled too."))],
             (f"Нөгөө тал: ${F(a, s)} = {lin(1, l)}$. Периметр: $2({s}) + 2({lin(1, l)}) = {lin(4, 2 * (w + l))}$.", f"The other side is ${F(a, s)} = {lin(1, l)}$. The perimeter is $2({s}) + 2({lin(1, l)}) = {lin(4, 2 * (w + l))}$."),
             ("Нөгөө талыг талбайгаас олоорой.", "Find the other side from the area."), [same(F(a, s), lin(1, l)), same(f"2({s}) + 2({F(a, s)})", lin(4, 2 * (w + l)))],
             fig=rect(s, "?"))


@B.kind("figure", 4, [(1, 2), (-2, 3), (2, -3)])
def _(a, s):
    d, b, c = lin(1, -a), s - a, -a * s
    e = F("x^2 + bx + c", d)
    return P(f"$y = {e}$ функцийн график бол нэг цэг нь дутуу шулуун. $b$, $c$-г олоорой.", f"The graph of $y = {e}$ is a straight line with one point missing. Find $b$ and $c$.",
             f"$b = {b},\\ c = {c}$", [(f"$b = {-b},\\ c = {-c}$", "root-sign"), (f"$b = 1,\\ c = {s}$", "halfway-answer", ("Энэ нь шулууны тэгшитгэлийн тоонууд.", "Those are the numbers in the equation of the line.")), (f"$b = {b},\\ c = {-c}$", "root-sign"), (f"$b = {-b},\\ c = {c}$", "root-sign")],
             (f"Шулуун нь $y = {lin(1, s)}$, $x = {a}$ үед цэг дутуу. Иймд хүртвэр нь $({lin(1, s)})({d}) = {quad(b, c)}$.", f"The line is $y = {lin(1, s)}$ and the point at $x = {a}$ is missing. So the numerator is $({lin(1, s)})({d}) = {quad(b, c)}$."),
             ("Хураасны дараа ямар шулуун үлдсэнийг графикаас уншаарай.", "Read from the graph the line that is left after cancelling."), [same(F(quad(b, c), d), lin(1, s))],
             fig=plane(x=(-6, 6), y=(-6, 6), lines=[(1, s)], open=[(a, a + s)]))


@B.kind("multi-step", 2, [("x^2 - 9", "x + 3", "x - 3", 1003, 1006), ("x^2 - 25", "x - 5", "x + 5", 995, 990), ("x^2 + 2x - 8", "x - 2", "x + 4", 96, 94)])
def _(n, d, v, x, w):
    e, val = F(n, d), 1000 if x > 500 else 100
    return P(f"Тооны машингүйгээр $x = {x}$ үед ${e}$ илэрхийллийн утгыг олоорой.", f"Without a calculator, find the value of ${e}$ when $x = {x}$.",
             m(val), [(m(w), "root-sign", (f"Хураасны дараа ${v}$ үлдэнэ. Энэ нь ${d}$ илэрхийллийн утга.", f"After cancelling, ${v}$ is left. This is the value of ${d}$.")), (m(x), "halfway-answer", (f"Энэ нь зөвхөн $x$. ${v}$ илэрхийллийг бодоорой.", f"That is only $x$. Work out ${v}$.")), (m(val + 1), "slip"), (m(val * 10), "slip")],
             (f"${e} = {v}$. $x = {x}$ үед утга нь ${val}$.", f"${e} = {v}$. When $x = {x}$ the value is ${val}$."),
             ("Орлуулахаасаа өмнө хялбарчлаарай.", "Simplify before you substitute."), [same(e, v), at(e, x, val), at(d, x, w)])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: ерөнхий хуваарь", "Drill: the common denominator"),
         ("Нэмэх, хасах үйлдлийг бүү хий. Зөвхөн асуусан алхмыг бичээрэй.", "Do not add or subtract. Write only the step that is asked for."),
         ("Хамгийн бага ерөнхий хуваарь ба дутуу үржигдэхүүнийг олох.", "Find the least common denominator and the missing factor."),
         ("Үржигдэхүүн бүрийг хамгийн их зэргээр нь авна.", "Take every factor with its highest power."))
LCD = lambda a, b: (f"${a}$ ба ${b}$ бутархайн хамгийн бага ерөнхий хуваарийг бичээрэй.", f"Write the least common denominator of ${a}$ and ${b}$.")


@C.kind("stripped-drill", 1, [("6x", "4x^2", "12x^2", ("24x^3", "2x", "12x")), ("10x^3", "15x", "30x^3", ("150x^4", "5x", "30x")), ("9xy", "6y^2", "18xy^2", ("54xy^3", "3y", "18xy"))])
def _(a, b, v, bad):
    return P(*LCD(F(7, a), F(1, b)), m(v), [(m(bad[0]), "lcd-not-least"), (m(bad[1]), "lcd-too-small", ("Энэ нь хамгийн их ерөнхий хуваагч.", "That is the greatest common factor.")), (m(bad[2]), "lcd-too-small")],
             (f"${v} = {a} \\cdot {px_q(v, a)} = {b} \\cdot {px_q(v, b)}$. Үүнээс бага ерөнхий хуваарь байхгүй.", f"${v} = {a} \\cdot {px_q(v, a)} = {b} \\cdot {px_q(v, b)}$. No smaller common denominator exists."),
             ("Тоог тусад нь, үсгийг тусад нь авч үзээрэй.", "Look at the numbers and the letters separately."), [f"Eq(lcm({px(a)}, {px(b)}), {px(v)})"])


def px_q(v, a):
    """v / a for two monomials, as LaTeX."""
    import sympy as sp
    t = sp.latex(sp.simplify(sp.sympify(f"({px(v)})/({px(a)})")))
    return t.replace(" ", "")


@C.kind("stripped-drill", 3, [(-2, 2, -3), (5, -5, 1), (0, 4, -4)])
def _(r, p, q):
    a, b = prod(r, p), prod(r, q)
    v = fx(r) + fx(p) + fx(q)
    s = [t.replace("хуваарийг бичээрэй", "хуваарийг үржигдэхүүн болгон задалсан хэлбэрээр бичээрэй") for t in LCD(F(1, a), F(4, b))]
    return P(s[0], s[1] + " Leave it factored.", m(v), [(m((fx(r) + "^2") + fx(p) + fx(q)), "lcd-not-least"), (m(fx(p) + fx(q)), "factor-left-out"), (m(fx(r) + fx(p)), "lcd-too-small")],
             (f"${a} = {fx(r)}{fx(p)}$, ${b} = {fx(r)}{fx(q)}$. Нийтлэг ${fx(r)}$-ийг нэг л удаа авна: ${v}$.", f"${a} = {fx(r)}{fx(p)}$ and ${b} = {fx(r)}{fx(q)}$. The common factor ${fx(r)}$ is taken once: ${v}$."),
             ("Хуваарь бүрийг эхлээд задлаарай.", "Factor each denominator first."), [f"Eq(expand(lcm({px(a)}, {px(b)}) - ({px(v)})), 0)"])


@C.kind("stripped-drill", 2, [("2", 5), ("x", 3), ("-7", 1)])
def _(n, a):
    e, d = F(n, f"{a} - x"), f"x - {a}"
    neg = n[1:] if n[0] == "-" else "-" + F(n, d)
    v = F(neg, d) if n[0] == "-" else neg
    same_ = "-" + F(7, d) if n == "-7" else F(n, d)
    return P(f"${e}$ бутархайг хуваарь нь ${d}$ байхаар дахин бичээрэй.", f"Rewrite ${e}$ so that its denominator is ${d}$.",
             m(v), [(m(same_), "opposite-lost", (f"${a} - x$ ба ${d}$ эсрэг тэмдэгтэй, иймд бутархайн тэмдэг солигдоно.", f"${a} - x$ and ${d}$ have opposite signs, so the sign of the fraction changes.")), (m(F(f"{d}", n if n[0] != "-" else n[1:])), "upside-down"), (m(("-" if n[0] != "-" else "") + F(n.strip("-"), f"x + {a}")), "root-sign", (f"Хуваарь нь ${d}$ байх ёстой.", f"The denominator has to be ${d}$."))],
             (f"${a} - x = -({d})$, иймд бутархайн тэмдэг солигдоно: ${e} = {v}$.", f"${a} - x = -({d})$, so the sign of the fraction changes: ${e} = {v}$."),
             (f"${a} - x$-ээс $-1$-ийг хаалтын өмнө гаргаарай.", f"Take $-1$ out of ${a} - x$."), [same(e, v)])


@C.kind("stripped-drill", 3, [("2x", "6x^2(x + 1)", "3x(x + 1)", ("3x", "3(x + 1)", "4x(x + 1)")), ("x - 3", "x^2 - 9", "x + 3", ("x - 3", "x", "3")), ("5(x + 2)", "10x(x + 2)", "2x", ("2", "x", "2x(x + 2)"))])
def _(a, b, v, bad):
    return P(f"${F(7, a)}$ бутархайг ${b}$ хуваарьтай болгохын тулд хүртвэр, хуваарийг юугаар үржүүлэх вэ?", f"By what must the top and bottom of ${F(7, a)}$ be multiplied to get the denominator ${b}$?",
             m(v), [(m(bad[0]), "factor-left-out", (f"Ингэж үржүүлбэл ${b}$ гарахгүй.", f"This does not give ${b}$.")), (m(bad[1]), "factor-left-out", (f"Ингэж үржүүлбэл ${b}$ гарахгүй.", f"This does not give ${b}$.")), (m(bad[2]), "slip", (f"Ингэж үржүүлбэл ${b}$ гарахгүй.", f"This does not give ${b}$."))],
             (f"${b if '(' in b else '(' + b + ')'} \\div {a if len(a) < 3 else '(' + a + ')'} = {v}$.",) * 2,
             ("Шинэ хуваарийг хуучинд нь хуваагаарай.", "Divide the new denominator by the old one."), [f"Eq(simplify(({px(b)})/({px(a)}) - ({px(v)})), 0)"])


@C.kind("reverse", 3, [(4, 12, (3, 6, 12)), (6, 18, (9, 18)), (10, 20, (4, 20))])
def _(a, l, ns):
    bad = {12: ("3,\\ 12", "4,\\ 6,\\ 12", "3"), 18: ("3,\\ 9", "9", "3,\\ 9,\\ 18"), 20: ("2,\\ 4", "4", "2,\\ 4,\\ 20")}[l]
    return P(f"${F(1, f'{a}x')}$ ба ${F(1, 'nx^2')}$ бутархайн хамгийн бага ерөнхий хуваарь ${l}x^2$. $n$ натурал тооны бүх боломжит утгыг бичээрэй.", f"The least common denominator of ${F(1, f'{a}x')}$ and ${F(1, 'nx^2')}$ is ${l}x^2$. List every possible natural number $n$.",
             "$" + ",\\ ".join(map(str, ns)) + "$", [(m(b), "missed-value", (f"${a}$ ба $n$-ийн хамгийн бага ерөнхий хуваагдагч ${l}$ байх бүх $n$-ийг дахин шалгаарай.", f"Check again for every $n$ whose least common multiple with ${a}$ is ${l}$.")) for b in bad],
             (f"$n$ нь {W(l, 'gen')} хуваагч. Мөн ${a}$ ба $n$-ийн хамгийн бага ерөнхий хуваагдагч яг ${l}$ байна.", f"$n$ divides ${l}$, and its least common multiple with ${a}$ is exactly ${l}$."),
             (f"{W(l, 'gen')} хуваагчдыг бичиж, нэг бүрчлэн шалгаарай.", f"List the divisors of ${l}$ and test each one."), [f"Eq(lcm({a}, {n}), {l})" if n in ns else f"Ne(lcm({a}, {n}), {l})" for n in range(1, l + 1) if l % n == 0])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Үржүүлэх, хуваах", "Multiplying and dividing"),
         ("Үржүүлэхээсээ өмнө задалж хураана. Хуваахдаа хуваагчийг урвуулж үржүүлнэ.", "Factor and cancel before multiplying. To divide, multiply by the divisor turned over."),
         ("Рационал илэрхийллийг үржүүлэх, хуваах, хориотой утгыг нь заах.", "Multiply and divide rational expressions and name the excluded values."),
         ("Задална, хураана, үржүүлнэ.", "Factor, cancel, multiply."))


@D.kind("direct", 2, [("\\frac{x^2 - 16}{6x}", "\\frac{9x^2}{x + 4}", "\\frac{3x(x - 4)}{2}", "\\frac{(x - 4)(x + 4) \\cdot 9x^2}{6x(x + 4)}", ("\\frac{3x(x + 4)}{2}", "\\frac{3(x - 4)}{2}", "\\frac{2x(x - 4)}{3}")),
                      ("\\frac{x^2 - 1}{5x}", "\\frac{10}{x - 1}", "\\frac{2(x + 1)}{x}", "\\frac{(x - 1)(x + 1) \\cdot 10}{5x(x - 1)}", ("\\frac{2(x - 1)}{x}", "2(x + 1)", "\\frac{x + 1}{2x}")),
                      ("\\frac{x^2 + 5x}{8}", "\\frac{12}{x + 5}", "\\frac{3x}{2}", "\\frac{x(x + 5) \\cdot 12}{8(x + 5)}", ("\\frac{3(x + 5)}{2}", "\\frac{3}{2}", "\\frac{2x}{3}"))])
def _(a, b, v, mid, bad):
    e = f"{a} \\cdot {b}"
    return P(f"Үржвэрийг хялбарчлаарай: ${e}$", f"Multiply and simplify: ${e}$",
             m(v), [(m(bad[0]), "factor-left-out", ("Хураагдах үржигдэхүүн үлдэж, үлдэх нь хураагджээ.", "The factor that cancels was kept and the other one was removed.")), (m(bad[1]), "factor-left-out"), (m(bad[2]), "slip", ("Тоог буруу хураажээ.", "The numbers were cancelled wrongly."))],
             (f"${e} = {mid} = {v}$.",) * 2,
             ("Үржүүлэхээсээ өмнө задлаарай.", "Factor before you multiply."), [same(e, v), same(e, mid)])


@D.kind("direct", 2, [("\\frac{x^2 - 25}{x^2}", "\\frac{x - 5}{3x}", "\\frac{3(x + 5)}{x}", "\\frac{(x - 5)(x + 5)}{x^2} \\cdot \\frac{3x}{x - 5}"),
                      ("\\frac{x + 3}{4}", "\\frac{x^2 - 9}{8x}", "\\frac{2x}{x - 3}", "\\frac{x + 3}{4} \\cdot \\frac{8x}{(x - 3)(x + 3)}"),
                      ("\\frac{x^2 + 2x}{6}", "(x + 2)", "\\frac{x}{6}", "\\frac{x(x + 2)}{6} \\cdot \\frac{1}{x + 2}")])
def _(a, b, v, mid):
    e = f"{a} \\div {b}"
    inv = {"\\frac{3(x + 5)}{x}": "\\frac{x}{3(x + 5)}", "\\frac{2x}{x - 3}": "\\frac{x - 3}{2x}", "\\frac{x}{6}": "\\frac{6}{x}"}[v]
    mul = {"\\frac{3(x + 5)}{x}": "\\frac{(x - 5)^2(x + 5)}{3x^3}", "\\frac{2x}{x - 3}": "\\frac{(x + 3)^2(x - 3)}{32x}", "\\frac{x}{6}": "\\frac{x(x + 2)^2}{6}"}[v]
    fl = {"\\frac{3(x + 5)}{x}": "\\frac{3(x - 5)}{x}", "\\frac{2x}{x - 3}": "\\frac{2x}{x + 3}", "\\frac{x}{6}": "\\frac{x + 2}{6}"}[v]
    return P(f"Хувааж хялбарчлаарай: ${e}$", f"Divide and simplify: ${e}$",
             m(v), [(m(inv), "turned-first"), (m(mul), "not-turned-over"), (m(fl), "factor-left-out", ("Хураагдах үржигдэхүүн үлдэж, үлдэх нь хураагджээ.", "The factor that cancels was kept and the other one was removed."))],
             (f"${e} = {mid} = {v}$.",) * 2,
             ("Хоёр дахийг нь урвуулаад үржүүлнэ.", "Turn over the second one and multiply."), [same(e, v), same(e, mid), same(mul, a + " \\cdot " + b)])


@D.kind("explain", 3, [(2, -1, 5, -4), (0, 3, -6, 1), (-7, 2, 4, 0)])
def _(b, a, c, d):
    e = f"{F(lin(1, -a), lin(1, -b))} \\div {F(lin(1, -c), lin(1, -d))}"
    return P(f"${e}$ илэрхийллийн бүх хориотой утгыг олоорой.", f"Find every excluded value of ${e}$.",
             xs(*sorted((b, c, d))), [(xs(*sorted((b, d))), "missed-value", (f"$x = {c}$ үед хуваагч өөрөө тэг болно. Тэгд хувааж болохгүй.", f"When $x = {c}$ the divisor itself is zero, and we cannot divide by zero.")), (xs(*sorted((b, c))), "missed-value", ("Анхны хоёр дахь бутархайн хуваарийг мартжээ.", "The original denominator of the second fraction was forgotten.")), (xs(*sorted((a, b, c, d))), "excluded-from-top", ("Эхний бутархайн хүртвэр тэг байж болно.", "The numerator of the first fraction may be zero."))],
             (f"Хоёр хуваарь $x = {b}$, $x = {d}$ үед тэг болно. Хуваагч $x = {c}$ үед тэг болох тул энэ утга ч хориотой.", f"The two denominators are zero at $x = {b}$ and $x = {d}$. The divisor is zero at $x = {c}$, so that value is excluded too."),
             ("Урвуулахын өмнөх ба дараах бүх хуваарийг шалгаарай.", "Check every denominator, before and after turning over."), [excluded(f"({lin(1, -b)})({lin(1, -c)})({lin(1, -d)})", b, c, d), f"Eq(({px(lin(1, -c))}).subs(x, {c}), 0)"])


@D.kind("reverse", 3, [("\\frac{x}{x + 3}", "\\frac{x^2}{x^2 - 9}", "\\frac{x}{x - 3}", ("\\frac{x - 3}{x}", "\\frac{x}{x + 3}", "\\frac{1}{x - 3}")),
                       ("\\frac{x - 2}{5}", "\\frac{x^2 - 4}{10}", "\\frac{x + 2}{2}", ("\\frac{2}{x + 2}", "\\frac{x - 2}{2}", "2(x + 2)")),
                       ("\\frac{x + 1}{x}", "\\frac{3}{x^2}", "\\frac{3}{x(x + 1)}", ("\\frac{x(x + 1)}{3}", "\\frac{3(x + 1)}{x^3}", "\\frac{3}{x + 1}"))])
def _(a, r, v, bad):
    return P(f"${a} \\cdot A = {r}$ байх $A$ илэрхийллийг олж хялбарчлаарай.", f"Find the expression $A$ in simplest form if ${a} \\cdot A = {r}$.",
             m(v), [(m(bad[0]), "upside-down"), (m(bad[1]), "slip", (f"Хариугаа ${a}$ бутархайгаар үржүүлж шалгаарай.", f"Check by multiplying your answer by ${a}$.")), (m(bad[2]), "factor-left-out", (f"Хариугаа ${a}$ бутархайгаар үржүүлж шалгаарай.", f"Check by multiplying your answer by ${a}$."))],
             (f"$A = {r} \\div {a} = {v}$.",) * 2,
             ("Үржвэрийг мэдэгдэж буй үржигдэхүүнд хуваана.", "Divide the product by the factor you know."), [same(f"{a} \\cdot {v}", r)])


@D.kind("multi-step", 3, [("\\frac{x + 2}{6}", "\\frac{x^2 - 4}{9}", "\\frac{3}{2(x - 2)}", ("\\frac{2(x - 2)}{3}", "\\frac{3}{2(x + 2)}", "\\frac{2}{3(x - 2)}")),
                          ("\\frac{x}{x - 5}", "\\frac{x^2}{2x - 10}", "\\frac{2}{x}", ("\\frac{x}{2}", "\\frac{1}{2x}", "2x")),
                          ("\\frac{x^2 - 1}{4}", "\\frac{x + 1}{12}", "3(x - 1)", ("\\frac{1}{3(x - 1)}", "3(x + 1)", "\\frac{x - 1}{3}"))])
def _(a, b, v, bad):
    e = "\\frac{%s}{%s}" % (a, b)
    return P(f"Давхар бутархайг хялбарчлаарай: $${e}$$", f"Simplify the fraction within a fraction: $${e}$$",
             m(v), [(m(bad[0]), "upside-down"), (m(bad[1]), "slip", ("Хураах үйлдлээ дахин шалгаарай.", "Check the cancelling again.")), (m(bad[2]), "slip", ("Хураах үйлдлээ дахин шалгаарай.", "Check the cancelling again."))],
             (f"Том зураас нь хуваах үйлдэл: ${a} \\div {b} = {v}$.", f"The long bar means division: ${a} \\div {b} = {v}$."),
             ("Дээд бутархайг доод бутархайд хуваана.", "Divide the upper fraction by the lower one."), [same(e, v)])


@D.kind("figure", 3, [("4x", "x + 3", "x^2 - 9", "2x", "x - 3", ("2(x - 3)", "x + 3", "\\frac{x - 3}{2}")), ("6x", "x - 1", "x^2 - x", "3", "x^2", ("2x^2", "2x", "\\frac{x^2}{2}")), ("x^2 - 4", "x", "4x", "x - 2", "2(x + 2)", ("4(x + 2)", "2(x - 2)", "x + 2"))])
def _(a, b, c, d, v, bad):
    l1, l2 = F(a, b), F(c, d)
    plain = lambda n, k: (n if re.fullmatch(r"\w+", n) else f"({n})").replace("^2", "²").replace("-", "−") + "/" + (k if len(k) == 1 else f"({k})").replace("-", "−")
    return P(f"Тэгш өнцөгт гурвалжны катетууд нь ${l1}$ ба ${l2}$. Талбайг олж хялбарчлаарай.", f"The legs of a right triangle are ${l1}$ and ${l2}$. Find its area in simplest form.",
             m(v), [(m(bad[0]), "half-of-product", ("Энэ нь катетуудын үржвэр. Гурвалжны талбай үүний хагас.", "That is the product of the legs. The area is half of it.")), (m(bad[1]), "slip", ("Хураах үйлдлээ дахин шалгаарай.", "Check the cancelling again.")), (m(bad[2]), "slip", ("Хураах үйлдлээ дахин шалгаарай.", "Check the cancelling again."))],
             (f"$S = \\frac{{1}}{{2}} \\cdot {l1} \\cdot {l2} = {v}$.",) * 2,
             ("Гурвалжны талбай катетуудын үржвэрийн хагастай тэнцүү.", "The area is half the product of the legs."), [same(f"\\frac{{1}}{{2}} \\cdot {l1} \\cdot {l2}", v), same(f"{l1} \\cdot {l2}", bad[0])],
             fig=geo_fig({"a": (0, 0), "b": (6, 0), "c": (0, 4)}, [seg("a", "b", plain(a, b)), seg("b", "c"), seg("c", "a", plain(c, d)), {"kind": "angle", "at": "a", "from": "b", "to": "c", "right": True}], height=140))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Нэмэх, хасах", "Adding and subtracting"),
         ("Нэг бутархай болгож, хялбарчилна. Хуваарийг задалсан хэлбэрээр үлдээнэ.", "Write one fraction and simplify it. Leave the denominator factored."),
         ("Рационал илэрхийллийг ерөнхий хуваарьт шилжүүлж нэмэх, хасах.", "Add and subtract rational expressions over a common denominator."),
         ("Ерөнхий хуваарь олж, хүртвэрүүдийг үржүүлээд, хаалттай нэгтгэнэ.", "Find the common denominator, scale the numerators, combine them with brackets."))
ONE = lambda e: (f"Нэг бутархай болгож хялбарчлаарай: ${e}$. Хуваарийг задалсан хэлбэрээр үлдээгээрэй.", f"Write as one fraction in simplest form: ${e}$. Leave the denominator factored.")


@E.kind("direct", 2, [((5, 1), (3, 5), 2), ((4, 3), (1, -6), -3), ((7, -2), (2, 18), 4)])
def _(p, q, a):
    d = lin(1, -a)
    e, v = f"{F(lin(*p), d)} - {F(lin(*q), d)}", p[0] - q[0]
    lost = F(lin(v, p[1] + q[1]), d)
    return P(f"Хасаж хялбарчлаарай: ${e}$", f"Subtract and simplify: ${e}$",
             m(v), [(m(lost), "bracket-lost"), (m(F(v, d)), "cancelled-terms"), (m(-v), "root-sign")],
             (f"$\\frac{{({lin(*p)}) - ({lin(*q)})}}{{{d}}} = {F(lin(v, p[1] - q[1]), d)} = {v}$.",) * 2,
             ("Хоёр дахь хүртвэрийг хаалтад хийгээрэй.", "Put the second numerator in brackets."), [same(e, str(v))])


@E.kind("direct", 2, [("\\frac{3}{2x} + \\frac{5}{x^2}", "\\frac{3x + 10}{2x^2}", "\\frac{3x}{2x^2} + \\frac{10}{2x^2}", ("\\frac{8}{x^2 + 2x}", "\\frac{8}{2x^2}", "\\frac{3x + 5}{2x^2}")),
                      ("\\frac{1}{4x} - \\frac{1}{6x}", "\\frac{1}{12x}", "\\frac{3}{12x} - \\frac{2}{12x}", ("-\\frac{1}{2x}", "\\frac{5}{12x}", "\\frac{1}{2x}")),
                      ("\\frac{5}{3x} - \\frac{2}{x^2}", "\\frac{5x - 6}{3x^2}", "\\frac{5x}{3x^2} - \\frac{6}{3x^2}", ("\\frac{3}{3x - x^2}", "\\frac{3}{3x^2}", "\\frac{5x - 2}{3x^2}"))])
def _(e, v, mid, bad):
    minus4 = "4x" in e
    return P(f"Нэг бутархай болгож хялбарчлаарай: ${e}$", f"Write as one fraction in simplest form: ${e}$",
             m(v), [(m(bad[0]), "denominators-added", ("Хуваариудыг хооронд нь нэмж, хасаж болохгүй.", "Denominators are never added or subtracted.")), (m(bad[1]), "slip" if minus4 else "numerator-not-scaled", ("Хасахын оронд нэмжээ.", "Added instead of subtracting.") if minus4 else WHY["numerator-not-scaled"]), (m(bad[2]), "slip" if minus4 else "numerator-not-scaled", ("Хасах ба хураах үйлдлээ шалгаарай.", "Check the subtraction.") if minus4 else ("Хоёр дахь хүртвэрийг үржүүлээгүй байна.", "The second numerator was not multiplied."))],
             (f"${e} = {mid} = {v}$.",) * 2,
             ("Хамгийн бага ерөнхий хуваарийг олоорой.", "Find the least common denominator."), [same(e, v), same(e, mid)])


@E.kind("direct", 3, [(4, -1, -3, 2), (2, 3, 5, -2), (5, 0, -4, -2)])
def _(p, a, q, b):
    s = "+" if q > 0 else "-"
    e = f"{F(p, lin(1, -a))} {s} {F(abs(q), lin(1, -b))}"
    den = fx(a) + fx(b)
    n = lin(p + q, -p * b - q * a)
    v = F(n, den)
    return P(*ONE(e), m(v), [(m(F(p + q, den)), "numerator-not-scaled"), (m(F(lin(p + q, p * b + q * a) if p * b + q * a != -p * b - q * a else lin(p + q, 1), den)), "root-sign", ("Хаалт нээхэд тэмдэг алдагджээ.", "A sign was lost when opening the brackets.")), (m(F(p + q, lin(2, -a - b))), "denominators-added")],
             (f"${e} = \\frac{{{p}({lin(1, -b)}) {s} {abs(q)}{'(' + lin(1, -a) + ')' if a else 'x'}}}{{{den}}} = {v}$.",) * 2,
             ("Хүртвэр бүрийг нөгөө бутархайн хуваариар үржүүлнэ.", "Multiply each numerator by the denominator of the other fraction."), [same(e, v)])


@E.kind("multi-step", 3, [(1, -3, 6), (1, 5, -10), (2, 1, -4)])
def _(p, a, c):
    # p/(x-a) + c/(x^2-a^2) with p*(x+a)+c = p(x-a)
    d2 = quad(0, -a * a)
    s = "+" if c > 0 else "-"
    e = f"{F(p, lin(1, -a))} {s} {F(abs(c), d2)}"
    v = F(p, lin(1, a))
    return P(f"Нэг бутархай болгож, хураах боломжтой бол хураагаарай: ${e}$", f"Write as one fraction and cancel if you can: ${e}$",
             m(v), [(m(F(p, lin(1, -a))), "factor-left-out", ("Хураагдах үржигдэхүүн үлдэж, үлдэх нь хураагджээ.", "The factor that cancels was kept and the other one was removed.")), (m(F(p + c, d2)), "numerator-not-scaled"), (m(("-" if p + c < 0 else "") + F(abs(p + c), quad(1, -a - a * a))), "denominators-added")],
             (f"${d2} = {fx(a)}{fx(-a)}$. ${F(f'{p if p > 1 else str()}({lin(1, a)}) {s} {abs(c)}', fx(a) + fx(-a))} = {F(lin(p, p * a + c) if p == 1 else f'{p}({lin(1, -a)})', fx(a) + fx(-a))} = {v}$.",) * 2,
             (f"${d2}$ хуваарийг задлаарай.", f"Factor ${d2}$."), [same(e, v), same(d2, fx(a) + fx(-a))])


@E.kind("figure", 3, [(1, 9), (2, 8), (3, 7)])
def _(k, X):
    e = f"{F(1, 'x')} - {F(1, f'x + {k}')}"
    g = lambda x: Q(k, x * (x + k))
    v = F(k, f"x(x + {k})")
    t = table(["$x$", *[m(i) for i in (1, 2, 3)], m(X)], [["$y$", *[m(rat(g(i))) for i in (1, 2, 3)], "$a$"]])
    a = lambda f, u: f"$y = {f},\\ a = {rat(u)}$"
    return P(f"Хүснэгтэд $y = {e}$ функцийн утгуудыг бичжээ. $y$-ийг нэг бутархайгаар бичээд, $a$-г олоорой.{t}", f"The table shows values of $y = {e}$. Write $y$ as one fraction and find $a$.{t}",
             a(v, g(X)), [(a(F(1, f"x(x + {k})") if k > 1 else F(2, "x(x + 1)"), Q(1 if k > 1 else 2, X * (X + k))), "slip", ("Хүртвэр буруу. $x = 1$ үед шалгаарай.", "The numerator is wrong. Test it with $x = 1$.")), (a(F(f"2x + {k}", f"x(x + {k})"), Q(2 * X + k, X * (X + k))), "slip", ("Хасахын оронд нэмжээ.", "Added instead of subtracting.")), (a("-" + v, -g(X)), "root-sign", ("Тэмдэг буруу. Хүснэгтийн утгууд эерэг.", "The sign is wrong. The values in the table are positive."))],
             (f"${e} = {F(f'(x + {k}) - x', f'x(x + {k})')} = {v}$. $x = {X}$ үед $a = {rat(g(X))}$.", f"${e} = {F(f'(x + {k}) - x', f'x(x + {k})')} = {v}$. When $x = {X}$, $a = {rat(g(X))}$."),
             ("Эхлээд томьёог хялбарчилж, хүснэгтээр шалгаарай.", "Simplify the formula first and test it on the table."), [same(e, v), at(e, X, g(X)), at(e, 2, g(2))])


@E.kind("reverse", 3, [(3, 1, 2, -2), (4, -3, -1, 2), (2, 5, 6, -1)])
def _(p, a, q, b):
    n = lin(p + q, -p * b - q * a)
    l = f"{F(p, lin(1, -a))} + {F('B', lin(1, -b))}"
    r = F(n, fx(a) + fx(b))
    return P(f"$x$-ийн зөвшөөрөгдөх бүх утгад ${l} = {r}$. $B$ тоог олоорой.", f"For every allowed $x$, ${l} = {r}$. Find the number $B$.",
             m(q), [(m(p + q), "halfway-answer", ("Энэ нь баруун талын $x$-ийн коэффициент, $B$ биш.", "That is the coefficient of $x$ on the right, not $B$.")), (m(-q), "root-sign"), (m(p + q + p), "slip", ("Хасахын оронд нэмжээ.", "Added instead of subtracting.")), (m(-p * b - q * a), "halfway-answer", ("Энэ нь баруун талын сул гишүүн.", "That is the constant on the right."))],
             (f"Зүүн талын хүртвэр: ${p}({lin(1, -b)}) + B({lin(1, -a)})$. $x$-ийн коэффициентийг жишвэл ${p} + B = {p + q}$, $B = {q}$.", f"The numerator on the left is ${p}({lin(1, -b)}) + B({lin(1, -a)})$. Comparing the coefficients of $x$: ${p} + B = {p + q}$, so $B = {q}$."),
             ("Зүүн талыг нэг бутархай болгож, хүртвэрүүдийг жишээрэй.", "Write the left side as one fraction and compare the numerators."), [same(l.replace("B", f"({q})"), r)])


@E.kind("figure", 2, [("3", "x", "5", "2x", "\\frac{11}{x}", ("\\frac{11}{2x}", "\\frac{16}{3x}", "\\frac{8}{x}")), ("5", "3x", "1", "x", "\\frac{16}{3x}", ("\\frac{8}{3x}", "\\frac{3}{x}", "\\frac{4}{x}")), ("1", "4x", "2", "x", "\\frac{9}{2x}", ("\\frac{9}{4x}", "\\frac{6}{5x}", "\\frac{3}{2x}"))])
def _(a, b, c, d, v, bad):
    l1, l2 = F(a, b), F(c, d)
    return P(f"Тэгш өнцөгтийн талууд нь ${l1}$ ба ${l2}$. Периметрийг нэг бутархайгаар бичиж хялбарчлаарай.", f"The sides of a rectangle are ${l1}$ and ${l2}$. Write its perimeter as one fraction in simplest form.",
             m(v), [(m(bad[0]), "halfway-answer", ("Энэ нь хоёр талын нийлбэр, периметрийн хагас.", "That is the sum of two sides, half of the perimeter.")), (m(bad[1]), "denominators-added"), (m(bad[2]), "numerator-not-scaled")],
             (f"$2 \\cdot \\left({l1} + {l2}\\right) = 2 \\cdot {bad[0]} = {v}$.",) * 2,
             ("Эхлээд хоёр талын нийлбэрийг олоорой.", "First add the two different sides."), [same(f"2 \\cdot \\left({l1} + {l2}\\right)", v), same(f"{l1} + {l2}", bad[0])],
             fig=rect(f"{c}/{d if len(d) == 1 else '(' + d + ')'}", f"{a}/{b if len(b) == 1 else '(' + b + ')'}"))


@E.kind("compare", 4, [("\\frac{x}{x + 1}", "\\frac{x - 1}{x}", "\\frac{1}{x(x + 1)}", ("\\frac{2x^2 - 1}{x(x + 1)}", "-\\frac{1}{x(x + 1)}", "1")),
                       ("\\frac{x + 1}{x + 2}", "\\frac{x}{x + 1}", "\\frac{1}{(x + 1)(x + 2)}", ("\\frac{2x^2 + 4x + 1}{(x + 1)(x + 2)}", "\\frac{4x + 1}{(x + 1)(x + 2)}", "1")),
                       ("\\frac{x + 3}{x}", "\\frac{x + 4}{x + 1}", "\\frac{3}{x(x + 1)}", ("\\frac{2x^2 + 8x + 3}{x(x + 1)}", "\\frac{8x + 3}{x(x + 1)}", "1"))])
def _(a, b, v, bad):
    return P(f"$x > 0$ үед ${a}$ илэрхийллийн утга ${b}$ илэрхийллийн утгаас хэдээр их вэ? Нэг бутархайгаар хариулаарай.", f"For $x > 0$, by how much is ${a}$ greater than ${b}$? Answer with one fraction.",
             m(v), [(m(bad[0]), "slip", ("Хасахын оронд нэмжээ.", "Added instead of subtracting.")), (m(bad[1]), "bracket-lost", ("Хаалт нээхдээ тэмдэг алдсан байна. Хасах тэмдэг гишүүн бүрд хамаарна.", "Signs were lost when opening the brackets. The minus applies to every term.")), (m(bad[2]), "slip", ("$x = 1$-ийг орлуулж шалгаарай. Ялгавар $1$ биш.", "Test it with $x = 1$. The difference is not $1$."))],
             (f"${a} - {b} = {v}$. $x > 0$ үед энэ ялгавар эерэг.", f"${a} - {b} = {v}$. This difference is positive for $x > 0$."),
             ("Их бутархайгаас багыг нь хасна.", "Subtract the smaller fraction from the larger."), [same(f"{a} - {b}", v), same(f"{a} + {b}", bad[0])])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Рационал тэгшитгэл", "Rational equations"),
          ("Хоёр талыг ерөнхий хуваариар үржүүлж бодоод, хориотой утгыг хасна.", "Multiply both sides by the common denominator, solve, and reject excluded values."),
          ("Рационал тэгшитгэл бодож, шийдийг хориотой утгатай тулгах.", "Solve rational equations and check against the excluded values."),
          ("Хуваариас чөлөөлж бодоод, шийд бүрийг анхны тэгшитгэлд шалгана.", "Clear the denominators, solve, and test each answer in the original equation."))
SOLVE = lambda l, r: (f"${l} = {r}$ тэгшитгэлийг бодоорой.", f"Solve ${l} = {r}$.")


@F_.kind("direct", 1, [(7, -3, 4, 3), (6, 2, 4, 4), (2, 5, 5, -1)])
def _(p, a, q, b):
    v = Q(p * b - q * a, p - q)
    l, r = F(p, lin(1, -a)), F(q, lin(1, -b))
    w = Q(b - a, p - q)
    return P(*SOLVE(l, r), xs(v), [(xs(-v), "root-sign"), (xs(w), "distribute-first-term-only", ("Хаалтын өмнөх тоогоор хоёр гишүүнийг хоёуланг нь үржүүлнэ.", "The number in front of a bracket multiplies both terms.")), (xs(v + 1), "slip"), (xs(b), "kept-excluded")],
             (f"${p}({lin(1, -b)}) = {q}({lin(1, -a)})$, ${lin(p, -p * b)} = {lin(q, -q * a)}$, $x = {rat(v)}$.",) * 2,
             ("Хөндлөн үржүүлээрэй.", "Cross-multiply."), [solved(l, r, v)])


@F_.kind("direct", 2, [(6, 5, 2, 3), (-8, 2, 4, -2), (10, 7, 2, 5)])
def _(c, s, u, v):
    l = f"x {'+' if c > 0 else '-'} {F(abs(c), 'x')}"
    return P(*SOLVE(l, s), xs(u, v), [(xs(-u, -v), "root-sign"), (xs(u), "missed-value"), (xs(s - c), "slip", ("$x$-ээр үржүүлэхэд гишүүн бүрийг үржүүлнэ.", "When multiplying by $x$, multiply every term."))],
             (f"$x$-ээр үржүүлнэ: ${quad(-s, c)} = 0$, ${fx(u)}{fx(v)} = 0$. Хоёр шийд хоёулаа тэг биш тул тохирно.", f"Multiply by $x$: ${quad(-s, c)} = 0$, ${fx(u)}{fx(v)} = 0$. Neither solution is zero, so both are allowed."),
             ("Гишүүн бүрийг $x$-ээр үржүүлээрэй.", "Multiply every term by $x$."), [solved(l, str(s), u, v)])


@F_.kind("explain", 3, [(2, 4, 3), (3, -2, 5), (1, 5, -2)])
def _(p, a, k):
    d = lin(1, -a)
    l = F(lin(p, 0), d)
    c = p * a
    r = f"{F(c, d) if c > 0 else '-' + F(-c, d)} {'+' if k > 0 else '-'} {abs(k)}"
    return P(f"${l} = {r}$ тэгшитгэлийг бодоорой. Шийд байхгүй бол «шийдгүй» гэж бичээрэй.", f"Solve ${l} = {r}$. If there is none, write “no solution”.",
             ("Шийдгүй", "No solution"), [(xs(a), "kept-excluded"), (xs(-a), "slip", (f"$x = {-a}$ тэгшитгэлийг хангахгүй. Олсон утгаа орлуулж шалгаарай.", f"$x = {-a}$ does not satisfy the equation. Put your value in and check.")), (xs(a, 0), "kept-excluded", (f"$x = {a}$ үед хуваарь тэг болно, $x = 0$ тэгшитгэлийг хангахгүй.", f"$x = {a}$ makes the denominator zero and $x = 0$ does not satisfy the equation."))],
             (f"Хоёр талыг ${d}$ хуваариар үржүүлбэл ${lin(p, 0)} = {c} {'+' if k > 0 else '-'} {abs(k)}({d})$, эндээс $x = {a}$. Энэ утгад хуваарь тэг болох тул тэгшитгэл шийдгүй.", f"Multiplying both sides by ${d}$ gives ${lin(p, 0)} = {c} {'+' if k > 0 else '-'} {abs(k)}({d})$, so $x = {a}$. That value makes the denominator zero, so there is no solution."),
             ("Олсон утгаа хуваарьт орлуулж үзээрэй.", "Put the value you find into the denominator."), [f"Eq(solve({p}*x - {c} - ({k})*(x - ({a})), x)[0], {a})", f"Eq(({px(d)}).subs(x, {a}), 0)"])


@F_.kind("multi-step", 3, [(3, -2), (-1, 5), (4, 2)])
def _(bad, ok):
    d = lin(1, -bad)
    n = lin(bad + ok, -bad * ok)
    l, r = F("x^2", d), F(n, d)
    return P(*SOLVE(l, r), xs(ok), [(xs(bad, ok), "kept-excluded", (f"$x = {bad}$ үед хуваарь тэг болно.", f"When $x = {bad}$ the denominator is zero.")), (xs(bad), "kept-excluded"), (xs(-ok), "root-sign")],
             (f"Хуваарь ижил тул $x^2 = {n}$, ${fx(bad)}{fx(ok)} = 0$. $x = {bad}$ хориотой, иймд $x = {ok}$.", f"The denominators are equal, so $x^2 = {n}$ and ${fx(bad)}{fx(ok)} = 0$. $x = {bad}$ is excluded, so $x = {ok}$."),
             ("Хоёр шийд гарна. Хоёуланг нь шалгаарай.", "Two values come out. Test both."), [solved(l, r, ok), at("x^2 - (%s)" % n, bad, 0)])


@F_.kind("reverse", 4, [(3, 2, 1), (2, -5, 4), (5, 3, -1)])
def _(p, a, k):
    d = lin(1, -a)
    l, r = F(lin(p, 0), d), f"{F('k', d)} {'+' if k > 0 else '-'} {abs(k)}"
    v = p * a
    return P(f"$k$-ийн ямар утгад ${l} = {r}$ тэгшитгэл шийдгүй вэ?", f"For which $k$ does ${l} = {r}$ have no solution?",
             m(v), [(m(a), "halfway-answer", ("Энэ нь $x$-ийн хориотой утга, $k$ биш.", "That is the excluded value of $x$, not $k$.")), (m(-v), "root-sign"), (m(k * a if k * a not in (a, v, -v) else v + k), "slip", ("Хориотой утгыг хуваариас чөлөөлсөн тэгшитгэлд орлуулж шалгаарай.", "Put the excluded value into the equation without denominators and check."))],
             (f"Хуваариас чөлөөлбөл ${lin(p, 0)} = k {'+' if k > 0 else '-'} {'' if abs(k) == 1 else abs(k)}({d})$. Цорын ганц шийд нь хориотой $x = {a}$ байвал тэгшитгэл шийдгүй. Эндээс $k = {v}$.", f"Without denominators, ${lin(p, 0)} = k {'+' if k > 0 else '-'} {'' if abs(k) == 1 else abs(k)}({d})$. There is no solution when its only root is the excluded value $x = {a}$. This gives $k = {v}$."),
             ("Гарах шийд хориотой утгатай давхцах ёстой.", "The root must coincide with the excluded value."), [f"Eq(solve({p}*x - {v} - ({k})*(x - ({a})), x)[0], {a})"])


@F_.kind("reverse", 2, [(1, 6, 3, 5), (-2, 8, 4, 4), (3, 10, 5, 7)])
def _(a, c, x, s):
    k = (s - c // x) * (x - a)
    l = f"{F('k', lin(1, -a))} + {F(c, 'x')}"
    return P(f"$x = {x}$ нь ${l} = {s}$ тэгшитгэлийн шийд. $k$-г олоорой.", f"$x = {x}$ is a solution of ${l} = {s}$. Find $k$.",
             m(k), [(m(s - c // x), "halfway-answer", (f"Энэ нь ${F('k', x - a)}$ бутархайн утга. $k$-г олох үлджээ.", f"That is the value of ${F('k', x - a)}$. $k$ is still to be found.")), (m(s * (x - a)), "slip", (f"${F(c, x)}$ бутархайг хасаагүй байна.", f"${F(c, x)}$ was not subtracted.")), (m((s + c // x) * (x - a)), "root-sign", ("Хасахын оронд нэмжээ.", "Added instead of subtracting."))],
             (f"$x = {x}$ утгыг орлуулна: ${F('k', x - a)} + {c // x} = {s}$, ${F('k', x - a)} = {s - c // x}$, $k = {k}$.", f"Substitute $x = {x}$: ${F('k', x - a)} + {c // x} = {s}$, ${F('k', x - a)} = {s - c // x}$, $k = {k}$."),
             ("Шийдийг тэгшитгэлд орлуулаарай.", "Substitute the solution into the equation."), [at(l.replace("k", str(k)), x, s)])


@F_.kind("figure", 2, [(6, 1, 2, -3), (4, -3, 4, -1), (8, 2, 2, -4)])
def _(k, b, u, v):
    l, r = F(k, "x"), lin(1, b)
    return P(f"$y = {l}$ ба $y = {r}$ функцийн графикийг ашиглан ${l} = {r}$ тэгшитгэлийг бодоорой.", f"Use the graphs of $y = {l}$ and $y = {r}$ to solve ${l} = {r}$.",
             xs(u, v), [(xs(u), "missed-value", ("Графикууд хоёр цэгт огтлолцож байна.", "The graphs meet at two points.")), (xs(-u, -v), "root-sign"), (xs(Q(k, u), Q(k, v)) if {Q(k, u), Q(k, v)} != {-u, -v} else xs(v), *(("swapped-letters", ("Энэ нь огтлолцлын цэгүүдийн $y$. Шийд нь $x$.", "Those are the $y$ values of the meeting points. The solutions are the $x$ values.")) if {Q(k, u), Q(k, v)} != {-u, -v} else ("missed-value",)))],
             (f"Графикууд $x = {u}$ ба $x = {v}$ үед огтлолцоно. Шалгавал ${F(k, u)} = {u + b}$ ба ${F(k, v)} = {v + b}$.", f"The graphs meet at $x = {u}$ and $x = {v}$. Check: ${F(k, u)} = {u + b}$ and ${F(k, v)} = {v + b}$."),
             ("Огтлолцлын цэгүүдийн $x$ координатыг уншаарай.", "Read the $x$ coordinates of the meeting points."), [solved(l, r, u, v)],
             fig=plane(x=(-8, 8), y=(-8, 8), paths=curve(pole(k, 0), (-8, 8), (-8, 8), 160), lines=[(1, b)]))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Ажил, хурд, уусмалын бодлого", "Work, speed and mixture problems"),
         ("Нэг цагт хийх хэсгийг олж, тэгшитгэл зохионо. Хариуг нэгжтэй нь бичнэ.", "Find the part done in one hour and write an equation. Answer with units."),
         ("Бодит байдлыг рационал тэгшитгэлээр дүрслэх.", "Model a real situation with a rational equation."),
         ("Ажлыг бүтэн нэг гэж авна. Хурд, хэсгүүдийг нэмнэ, хугацааг нэмэхгүй.", "Call the whole job one. Add rates, never times."))


@G.kind("modelling", 2, [(6, 10, 15), (4, 6, 12), (10, 12, 15)])
def _(a, b, c):
    t = 1 / (Q(1, a) + Q(1, b) + Q(1, c))
    return P(f"Гурван хоолой хоосон усан санг дангаараа тус тус ${a}$, ${b}$, ${c}$ цагт дүүргэнэ. Гурвууланг нь зэрэг нээвэл сан хэдэн цагт дүүрэх вэ?", f"Three pipes fill an empty pool alone in ${a}$, ${b}$ and ${c}$ hours. How long do they take if all three are open?",
             hours(t), [(hours(a + b + c), "times-added"), (hours(Q(a + b + c, 3)), "times-averaged"), (hours(1 / (Q(1, a) + Q(1, b))), "factor-left-out", ("Гурав дахь хоолойг тооцоогүй байна.", "The third pipe was left out."))],
             (f"Нэг цагт сангийн ${F(1, a)} + {F(1, b)} + {F(1, c)} = {rat(1 / t)}$ хэсэг дүүрнэ. Иймд $t = {t}$ цаг.", f"In one hour ${F(1, a)} + {F(1, b)} + {F(1, c)} = {rat(1 / t)}$ of the pool fills. So $t = {t}$ hours."),
             ("Хоолой бүр нэг цагт сангийн ямар хэсгийг дүүргэх вэ?", "What part of the pool does each pipe fill in one hour?"), [f"Eq(1/(Rational(1,{a}) + Rational(1,{b}) + Rational(1,{c})), {rq(t)})"])


@G.kind("reverse", 2, [(4, 12), (6, 15), (8, 24)])
def _(t, a):
    b = 1 / (Q(1, t) - Q(1, a))
    return P(f"Дулмаа, Сараа хоёр хамтдаа хашааг ${t}$ цагт будна. Дулмаа ганцаараа ${a}$ цагт будна. Сараа ганцаараа хэдэн цагт будах вэ?", f"Dulmaa and Saraa paint a fence together in ${t}$ hours. Dulmaa alone needs ${a}$ hours. How long does Saraa need alone?",
             hours(b), [(hours(a - t), "times-added"), (hours(1 / (Q(1, t) + Q(1, a))), "slip", ("Дулмаагийн хийх хэсгийг хасахын оронд нэмжээ.", "Dulmaa's part was added instead of subtracted.")), (hours(a + t), "times-added")],
             tuple(f"{w} ${F(1, t)} = {F(1, a)} + {F(1, 'x')}$, ${F(1, 'x')} = {F(1, t)} - {F(1, a)} = {rat(1 / b)}$, $x = {b}$." for w in ("Сараа ганцаараа $x$ цагт будна гэвэл", "Let Saraa need $x$ hours alone. Then")),
             ("Хамтын нэг цагийн ажлаас Дулмаагийнхыг хасаарай.", "Subtract Dulmaa's hourly part from the joint one."), [f"Eq(Rational(1,{a}) + 1/{rq(b)}, Rational(1,{t}))"])


@G.kind("modelling", 3, [(4, 6), (6, 10), (3, 12)])
def _(a, b):
    t = 1 / (Q(1, a) - Q(1, b))
    return P(f"Нэг хоолой савыг ${a}$ цагт дүүргэнэ, нөгөө нь дүүрэн савыг ${b}$ цагт хоослоно. Хоосон савны хоёр хоолойг зэрэг нээвэл хэдэн цагт дүүрэх вэ?", f"One pipe fills a tank in ${a}$ hours. Another empties a full tank in ${b}$ hours. Both are opened on an empty tank. How long until it is full?",
             hours(t), [(hours(1 / (Q(1, a) + Q(1, b))), "slip", ("Хоослох хоолойн хэсгийг нэмжээ. Хасах хэрэгтэй.", "The emptying pipe was added. It has to be subtracted.")), (hours(b - a), "times-added"), (hours(a + b), "times-added")],
             (f"Нэг цагт савны ${F(1, a)} - {F(1, b)} = {rat(1 / t)}$ хэсэг дүүрнэ, иймд $t = {t}$ цаг.", f"In one hour ${F(1, a)} - {F(1, b)} = {rat(1 / t)}$ of the tank fills, so $t = {t}$ hours."),
             ("Нэг цагт орж, гарах усны ялгаврыг олоорой.", "Find the difference between what comes in and what goes out in one hour."), [f"Eq(1/(Rational(1,{a}) - Rational(1,{b})), {rq(t)})"])


@G.kind("multi-step", 4, [(20, 30, 5), (12, 6, 3), (9, 18, 3)])
def _(a, b, h):
    left, r = 1 - Q(h, a), Q(1, a) + Q(1, b)
    t = left / r
    return P(f"Нэг ажлыг Бат ганцаараа ${a}$ цагт, Болд ганцаараа ${b}$ цагт хийдэг. Бат ${h}$ цаг ганцаараа ажилласны дараа Болд нэгджээ. Цааш хэдэн цаг хамт ажиллаж дуусгах вэ?", f"Bat does a job alone in ${a}$ hours and Bold in ${b}$ hours. Bat works alone for ${h}$ hours, then Bold joins. How many more hours do they need together?",
             hours(t), [(hours(t + h), "halfway-answer", ("Энэ нь ажлын эхнээс дуустал нийт хугацаа. Асуулт хамт ажилласан хугацааг асуусан.", "That is the time from start to finish. The question asks for the time together.")), (hours(1 / r), "slip", ("Бат эхний цагуудад хийсэн ажлыг тооцоогүй байна.", "The work Bat had already done was left out.")), (hours(1 / r - h) if 1 / r - h not in (0, t) and 1 / r > h else hours(1 / r + h), "times-added")],
             (f"Бат ажлын ${rat(Q(h, a))}$ хэсгийг хийсэн, ${rat(left)}$ хэсэг үлдсэн. Хамтдаа нэг цагт ${F(1, a)} + {F(1, b)} = {rat(r)}$ хэсгийг хийнэ: ${rat(left)} \\div {rat(r)} = {t}$.", f"Bat has done ${rat(Q(h, a))}$ of the job and ${rat(left)}$ is left. Together they do ${F(1, a)} + {F(1, b)} = {rat(r)}$ in an hour: ${rat(left)} \\div {rat(r)} = {t}$."),
             ("Болд нэгдэхэд ажлын ямар хэсэг үлдсэн бэ?", "What part of the job is left when Bold joins?"), [f"Eq(Rational({h},{a}) + {rq(t)}*(Rational(1,{a}) + Rational(1,{b})), 1)"])


@G.kind("figure", 2, [(60, 5, 15, 10), (40, 4, 6, 10), (100, 5, 15, 10)])
def _(cap, a, b, X):
    t = Q(cap, a + b)
    step = 5 if cap == 40 else 10
    fig = tuple(plane(x=(0, X), y=(0, cap), data=True, xStep=1, yStep=step, xLabel=("цаг", "hours")[k], yLabel=("литр", "litres")[k], lines=[(a, 0, "A"), (b, 0, "B")]) for k in (0, 1))
    return P(f"$A$, $B$ хоолойгоор орох усны хэмжээ хугацаанаас хэрхэн хамаарахыг графикт харуулжээ. ${cap}$ литрийн савыг хоёр хоолойгоор зэрэг дүүргэвэл хэдэн цаг болох вэ?", f"The graph shows how many litres pipes $A$ and $B$ each give over time. How long do both together take to fill a ${cap}$ litre tank?",
             hours(t), [(hours(Q(cap, b)), "factor-left-out", ("Зөвхөн $B$ хоолойг тооцжээ.", "Only pipe $B$ was used.")), (hours(Q(cap, a)), "factor-left-out", ("Зөвхөн $A$ хоолойг тооцжээ.", "Only pipe $A$ was used.")), (hours(Q(cap, b - a)), "slip", ("Хурдуудыг нэмэхийн оронд хасжээ.", "The rates were subtracted instead of added."))],
             (f"$A$ хоолой цагт ${a}$ литр, $B$ хоолой цагт ${b}$ литр өгнө. Хамтдаа цагт ${a + b}$ литр: ${F(cap, a + b)} = {t}$ цаг.", f"$A$ gives ${a}$ litres an hour and $B$ gives ${b}$. Together that is ${a + b}$ litres an hour: ${F(cap, a + b)} = {t}$ hours."),
             ("Хоолой бүр нэг цагт хэдэн литр өгөхийг графикаас уншаарай.", "Read from the graph how much each pipe gives in one hour."), [f"Eq({rq(t)}*({a} + {b}), {cap})"], fig=fig)


@G.kind("modelling", 3, [(12, 45, 27), (20, 36, 24), (10, 36, 24)])
def _(u, d1, d2):
    c = Q(u * (d1 - d2), d1 + d2)
    mn = table([" ", "урсгал дагуу", "урсгал сөрж"], [["зам (км)", m(d1), m(d2)]])
    en = table([" ", "downstream", "upstream"], [["distance (km)", m(d1), m(d2)]])
    return P(f"Тогтуун усанд завь ${u}$ км/ц хурдтай. Хүснэгтийн хоёр замд ижил хугацаа зарцуулжээ. Голын урсгалын хурдыг олоорой.{mn}", f"A boat goes ${u}$ km/h in still water. The two trips in the table took the same time. Find the speed of the current.{en}",
             kmh(c), [(kmh(u + c), "halfway-answer", ("Энэ нь урсгал дагуу явах хурд.", "That is the speed downstream.")), (kmh(Q(d1 - d2, 2)), "slip", ("Замын зөрүү хурдны зөрүү биш.", "The difference of the distances is not a difference of speeds.")), (kmh(u - c), "halfway-answer", ("Энэ нь урсгал сөрж явах хурд.", "That is the speed upstream.")), (kmh(d1 - d2), "slip", ("Замын зөрүү хурд биш.", "The difference of the distances is not a speed."))],
             (f"Урсгалын хурдыг $x$ гэвэл ${F(d1, f'{u} + x')} = {F(d2, f'{u} - x')}$, ${d1}({u} - x) = {d2}({u} + x)$, $x = {c}$.", f"Let $x$ be the speed of the current: ${F(d1, f'{u} + x')} = {F(d2, f'{u} - x')}$, ${d1}({u} - x) = {d2}({u} + x)$, $x = {c}$."),
             ("Урсгал дагуу хурд нэмэгдэж, сөрөхөд хасагдана.", "The current adds to the speed one way and takes away from it the other way."), [solved(F(d1, f"{u} + x"), F(d2, f"{u} - x"), c)])


@G.kind("compare", 3, [(60, 40), (30, 20), (90, 45)])
def _(a, b):
    v = Q(2 * a * b, a + b)
    return P(f"Машин хоёр хотын хооронд очихдоо ${a}$ км/ц, буцахдаа ${b}$ км/ц хурдтай явжээ. Бүх замын дундаж хурдыг олоорой.", f"A car drives from one town to another at ${a}$ km/h and returns at ${b}$ km/h. Find the average speed for the whole trip.",
             kmh(v), [(kmh(Q(a + b, 2)), "times-averaged", ("Хоёр хурдны дундаж биш. Удаан хурдтай явсан хугацаа нь илүү урт.", "It is not the mean of the two speeds. More time is spent at the slower one.")), (kmh(b), "halfway-answer", ("Энэ нь зөвхөн буцах замын хурд.", "That is only the speed of the return trip.")), (kmh(v / 2), "factor-left-out", ("Замыг хоёр удаа туулсныг тооцоогүй байна.", "The road was driven twice, not once."))],
             (f"Хотын хоорондох зай $d$ бол нийт зам $2d$, хугацаа ${F('d', a)} + {F('d', b)}$. Дундаж хурд: $2d \\div \\left({F('d', a)} + {F('d', b)}\\right) = {v}$. $d$ хураагдана.", f"If the distance is $d$, the whole trip is $2d$ and takes ${F('d', a)} + {F('d', b)}$ hours. The average speed is $2d \\div \\left({F('d', a)} + {F('d', b)}\\right) = {v}$. The $d$ cancels."),
             ("Зайг $d$ гэж тэмдэглээд, нийт замыг нийт хугацаанд хуваагаарай.", "Call the distance $d$ and divide the whole distance by the whole time."), [f"Eq(simplify(2*d/(d/{a} + d/{b})), {rq(v)})"])


@G.kind("modelling", 4, [(120, 20, 1, 40), (180, 15, 2, 30), (240, 20, 1, 60)])
def _(d, k, h, v):
    head = lambda a, b, c: [" ", a, b, c]
    mn = table(head("зам (км)", "хурд (км/ц)", "хугацаа (ц)"), [["автобус", m(d), "$v$", m(F(d, "v"))], ["машин", m(d), f"$v + {k}$", m(F(d, f"v + {k}"))]])
    en = table(head("distance (km)", "speed (km/h)", "time (h)"), [["bus", m(d), "$v$", m(F(d, "v"))], ["car", m(d), f"$v + {k}$", m(F(d, f"v + {k}"))]])
    return P(f"Автобус, машин хоёр ижил зам туулжээ. Машин ${h}$ цагаар бага хугацаа зарцуулсан. Автобусны хурдыг олоорой.{mn}", f"A bus and a car drove the same road. The car took ${h}$ hours less than the bus. Find the speed of the bus.{en}".replace("$1$ hours", "$1$ hour"),
             kmh(v), [(kmh(v + k), "halfway-answer", ("Энэ нь машины хурд.", "That is the speed of the car.")), (kmh(-(v + k)), "kept-excluded", ("Хурд сөрөг байж болохгүй.", "A speed cannot be negative.")), (kmh(Q(d, h) if Q(d, h) != v + k else d - k), "slip", ("Хугацааны зөрүүг бүтэн хугацаа гэж авчээ.", "The difference of the times was taken for a whole time."))],
             (f"${F(d, 'v')} - {F(d, f'v + {k}')} = {h}$. Хуваариас чөлөөлбөл $v^2 + {k}v - {d * k // h} = 0$, $v = {v}$ эсвэл $v = {-(v + k)}$. Хурд эерэг тул $v = {v}$.", f"${F(d, 'v')} - {F(d, f'v + {k}')} = {h}$. Without denominators, $v^2 + {k}v - {d * k // h} = 0$, so $v = {v}$ or $v = {-(v + k)}$. A speed is positive, so $v = {v}$."),
             ("Автобусны хугацаанаас машиных нь хэдээр бага вэ?", "How much less is the car's time than the bus's time?"), [solved(f"{F(d, 'v')} - {F(d, f'v + {k}')}", str(h), v, -(v + k), x="v")])


@G.kind("figure", 3, [(12, 2, (2, 6)), (8, 1, (2, 8)), (6, 3, (2, 6))])
def _(a, b, X):
    y = [Q(a, x) + b for x in X]
    e = f"{F('a', 'x')} + b"
    fig = tuple(plane(x=(0, 10), y=(0, 10), data=True, xStep=1, yStep=1, xLabel=("дэвтрийн тоо", "notebooks")[k], yLabel=("мянган төгрөг", "thousand tugriks")[k], paths=curve(pole(a, 0, b), (0.5, 10), (0, 10), 120), points=[(x, int(v)) for x, v in zip(X, y)]) for k in (0, 1))
    return P(f"Дэвтэр хэвлэхэд бэлтгэл зардал $a$ мянган төгрөг, дэвтэр тутмын зардал $b$ мянган төгрөг. $x$ дэвтэр хэвлэхэд нэг дэвтэр дунджаар $y = {e}$ мянган төгрөг болно. $a$, $b$-г графикаас олоорой.", f"Setting up a print run costs $a$ thousand tugriks and the paper for one notebook $b$ thousand. For $x$ notebooks the average cost of one is $y = {e}$ thousand. Use the graph to find $a$ and $b$.",
             f"$a = {a},\\ b = {b}$", [(f"$a = {a + b},\\ b = 0$", "slip", ("Энэ томьёо зөвхөн $x = 1$ үед таарна.", "This formula is right only for $x = 1$.")), (f"$a = {a},\\ b = {int(y[1])}$", "halfway-answer", ("Энэ $b$ нь тэмдэглэсэн цэгийн $y$. $\\frac{a}{x}$ хэсгийг хасаагүй байна.", "This $b$ is the $y$ of a marked point. The part $\\frac{a}{x}$ was not taken away.")), (f"$a = {int(X[0] * y[0])},\\ b = 0$", "slip", ("Энэ томьёо зөвхөн эхний цэгт таарна.", "This formula fits only the first point.")), (f"$a = {2 * a},\\ b = {b}$", "slip", ("Хоёр цэгийг томьёондоо орлуулж шалгаарай.", "Test your formula on both points."))],
             (f"Хоёр цэгийг орлуулна: $\\frac{{a}}{{{X[0]}}} + b = {y[0]}$, $\\frac{{a}}{{{X[1]}}} + b = {y[1]}$. Хасаад $a = {a}$, дараа нь $b = {b}$ гарна.", f"Use the two points: $\\frac{{a}}{{{X[0]}}} + b = {y[0]}$ and $\\frac{{a}}{{{X[1]}}} + b = {y[1]}$. Subtracting gives $a = {a}$, and then $b = {b}$."),
             ("Тэмдэглэсэн хоёр цэгээс хоёр тэгшитгэл бичээрэй.", "Write two equations from the two marked points."), [f"Eq(Rational({a},{x}) + {b}, {rq(v)})" for x, v in zip(X, y)], fig=fig)


@G.kind("modelling", 3, [(200, 10, 20, 25), (300, 10, 25, 60), (400, 5, 24, 100)])
def _(w, p, q, x):
    s = w * p // 100
    g = lambda v: (f"${rat(v)}$ г", f"${rat(v)}$ g")
    return P(f"${p}\\%$ давстай ${w}$ г уусмалд хэдэн грамм давс нэмбэл ${q}\\%$ давстай болох вэ?", f"How many grams of salt must be added to ${w}$ g of a ${p}\\%$ salt solution to make a ${q}\\%$ solution?",
             g(x), [(g(Q(w * (q - p), 100)), "slip", ("Давс нэмэхэд уусмалын нийт масс ч өснө.", "Adding salt makes the whole solution heavier too.")), (g(Q(w * q, 100)), "slip", ("Давсыг хуучин уусмалын массаас тооцжээ. Нийт масс өөрчлөгдсөн.", "The percentage was taken of the old mass. The total has changed.")), (g(s), "halfway-answer", ("Энэ нь анх байсан давс.", "That is the salt at the start.")), (g(s + x), "halfway-answer", ("Энэ нь шинэ уусмал дахь бүх давс.", "That is all the salt in the new solution."))],
             (f"Анх ${s}$ г давс байсан. ${F(f'{s} + x', f'{w} + x')} = {F(q, 100)}$ тэгшитгэлээс $x = {x}$.", f"There were ${s}$ g of salt at first. From ${F(f'{s} + x', f'{w} + x')} = {F(q, 100)}$ we get $x = {x}$."),
             ("Давсны масс, уусмалын масс хоёулаа $x$-ээр нэмэгдэнэ.", "Both the salt and the whole solution grow by $x$."), [solved(F(f"{s} + x", f"{w} + x"), F(q, 100), x), f"Eq({s}*100, {w}*{p})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолт бүрд нэг алдаа бий. Алдааг олж, асуултад хариулна.", "Each solution has one mistake. Find it and answer the question."),
         ("Хураах, нэмэх, хуваах, тэгшитгэл бодоход гардаг алдааг засах.", "Correct mistakes in cancelling, adding, dividing and solving."),
         ("Тоо орлуулж шалгахад алдаа хурдан илэрнэ.", "Putting in a number shows a mistake quickly."))


@H.kind("find-the-mistake", 3, [("Тулга", "Tulga", 5), ("Мишээл", "Misheel", 3), ("Энхжин", "Enkhjin", 9)])
def _(mn, en, a):
    e, v = F(f"x + {a}", a), Q(a, a - 1)
    return P(f"{mn} ${a}$ гэсэн тоог хураагаад ${e} = x$ гэж бичжээ. Энэ тэнцэтгэл $x$-ийн цорын ганц утгад үнэн. Тэр утгыг олоорой.", f"{en} cancelled the number ${a}$ and wrote ${e} = x$. This is true for only one value of $x$. Find it.",
             xs(v), [(xs(0), "slip", ("$x = 0$ үед зүүн тал $1$, баруун тал $0$ байна.", "When $x = 0$ the left side is $1$ and the right side is $0$.")), (xs(a), "slip", (f"$x = {a}$ үед зүүн тал $2$, баруун тал ${a}$ байна.", f"When $x = {a}$ the left side is $2$ and the right side is ${a}$.")), (xs(Q(a, a + 1)), "root-sign", ("Гишүүнийг нөгөө талд шилжүүлэхэд тэмдэг нь солигдоно.", "A term changes its sign when it moves to the other side."))],
             (f"$x + {a} = {a}x$, $x = {rat(v)}$. Бусад утгад худал, учир нь хүртвэрийн ${a}$ бол үржигдэхүүн биш, гишүүн.", f"$x + {a} = {a}x$, so $x = {rat(v)}$. For any other value it is false, because the ${a}$ on top is a term, not a factor."),
             (f"${e} = x$-ийг тэгшитгэл гэж үзээд бодоорой.", f"Treat ${e} = x$ as an equation and solve it."), [solved(e, "x", v)])


@H.kind("find-the-mistake", 2, [("Номин", "Nomin", 1, 1, 3), ("Тэмүүлэн", "Temuulen", 2, 1, 5), ("Анар", "Anar", 4, 3, 2)])
def _(mn, en, p, q, c):
    e = f"{F(p, 'x')} + {F(q, c)}"
    w, v = F(p + q, f"x + {c}"), F(lin(q, p * c), f"{c}x")
    return P(f"{mn} ${e} = {w}$ гэж нэмжээ. Зөв нийлбэрийг нэг бутархайгаар бичээрэй.", f"{en} added ${e} = {w}$. Write the correct sum as one fraction.",
             m(v), [(m(F(p + q, f"{c}x")), "numerator-not-scaled"), (m(F(lin(p, q * c) if lin(p, q * c) != lin(q, p * c) else f"x + {c + 1}", f"{c}x")), "slip", *([("Хүртвэрүүдийг буруу үржигдэхүүнээр үржүүлжээ.", "The numerators were multiplied by the wrong factors.")] if lin(p, q * c) != lin(q, p * c) else [])), (m(F(lin(q, p * c), f"x + {c}")), "denominators-added")],
             (f"Хуваарийг нэмэхгүй. ${e} = {F(p * c, f'{c}x')} + {F(lin(q, 0), f'{c}x')} = {v}$.", f"Denominators are not added. ${e} = {F(p * c, f'{c}x')} + {F(lin(q, 0), f'{c}x')} = {v}$."),
             (f"Ерөнхий хуваарь нь ${c}x$.", f"The common denominator is ${c}x$."), [same(e, v), f"Ne((({px(e)}) - ({px(w)})).subs(x, 1), 0)"])


@H.kind("find-the-mistake", 2, [("Оргил", "Orgil", (6, 0), (2, 7), 3), ("Хулан", "Khulan", (5, 2), (4, -1), -4), ("Тэнгис", "Tengis", (9, -4), (4, 3), 2)])
def _(mn, en, p, q, a):
    d = lin(1, -a)
    k = p[0] - q[0]
    e = f"{F(lin(*p), d)} - {F(lin(*q), d)}"
    wrong, v = F(lin(k, p[1] + q[1]), d), F(lin(k, p[1] - q[1]), d)
    return P(f"{mn} ${e} = {wrong}$ гэж хасжээ. Зөв хариуг бичээрэй.", f"{en} subtracted ${e} = {wrong}$. Write the correct answer.",
             m(v), [(m(wrong), "bracket-lost"), (m(F(lin(p[0] + q[0], p[1] - q[1]), d)), "slip", ("$x$-тэй гишүүнүүдийг хасах ёстой.", "The terms with $x$ have to be subtracted.")), (m(F(lin(k, q[1] - p[1] + 1), d)), "slip"), (m(lin(k, p[1] - q[1])), "factor-left-out", ("Хуваарь алга болжээ. Ижил хуваарь хэвээр үлдэнэ.", "The denominator disappeared. An equal denominator stays."))],
             (f"${lin(*p)} - ({lin(*q)}) = {lin(k, p[1] - q[1])}$, иймд хариу нь ${v}$. Хасах тэмдэг ${rat(q[1])}$ гишүүнд ч хамаарна.", f"${lin(*p)} - ({lin(*q)}) = {lin(k, p[1] - q[1])}$, so the answer is ${v}$. The minus applies to the term ${rat(q[1])}$ too."),
             ("Хоёр дахь хүртвэрийг хаалттай бичээд хаалтыг нээгээрэй.", "Write the second numerator in brackets, then open them."), [same(e, v)])


@H.kind("find-the-mistake", 2, [("Билгүүн", "Bilguun", "\\frac{x + 4}{3}", "\\frac{x + 4}{12}", "4", "\\frac{1}{4}", "\\frac{(x + 4)^2}{36}", "3"), ("Солонго", "Solongo", "\\frac{x}{x - 2}", "\\frac{5}{x - 2}", "\\frac{x}{5}", "\\frac{5}{x}", "\\frac{5x}{(x - 2)^2}", "5x"), ("Гантулга", "Gantulga", "\\frac{6}{x^2}", "\\frac{2}{x}", "\\frac{3}{x}", "\\frac{x}{3}", "\\frac{12}{x^3}", "3x")])
def _(mn, en, a, b, v, w, mul, o):
    return P(f"{mn} ${a} \\div {b} = {w}$ гэж бодсон нь буруу. Ногдворыг зөв олоорой.", f"{en} got ${a} \\div {b} = {w}$, which is wrong. Find the correct quotient.",
             m(v), [(m(w), "turned-first"), (m(mul), "not-turned-over"), (m(o), "slip", ("Хураах үйлдлээ дахин шалгаарай.", "Check the cancelling again."))],
             (f"Хуваагчийг, өөрөөр хэлбэл хоёр дахь бутархайг урвуулна: ${a} \\cdot {F(*re.fullmatch(r'.frac{(.*)}{(.*)}', b).groups()[::-1])} = {v}$. {mn} эхнийхийг нь урвуулжээ.", f"The divisor, the second fraction, is turned over: ${a} \\cdot {F(*re.fullmatch(r'.frac{(.*)}{(.*)}', b).groups()[::-1])} = {v}$. {en} turned over the first one."),
             ("Аль бутархайг урвуулах ёстой вэ?", "Which fraction should be turned over?"), [same(f"{a} \\div {b}", v), same(f"{b} \\div {a}", w)])


@H.kind("find-the-mistake", 3, [("Дорж", "Dorj", 8, 3, 7), ("Болор", "Bolor", 12, 2, 5), ("Отгон", "Otgon", 9, -1, 2)])
def _(mn, en, p, q, r):
    v = Q(p, r - q)
    l = f"{F(p, 'x')} {'+' if q > 0 else '-'} {abs(q)}"
    w = r - q - p
    return P(f"{mn} ${l} = {r}$ тэгшитгэлийн хоёр талыг $x$-ээр үржүүлээд ${p} {'+' if q > 0 else '-'} {abs(q)} = {r}x$ гэж бичжээ. Алдааг засаж, тэгшитгэлийг бодоорой.", f"{en} multiplied both sides of ${l} = {r}$ by $x$ and wrote ${p} {'+' if q > 0 else '-'} {abs(q)} = {r}x$. Correct the mistake and solve the equation.",
             xs(v), [(xs(Q(p + q, r)), "distribute-first-term-only", (f"${abs(q)}$ гишүүнийг $x$-ээр үржүүлээгүй байна.", f"The term ${abs(q)}$ was not multiplied by $x$.")), (xs(-v), "root-sign"), (xs(Q(p, r + q)), "root-sign", ("Гишүүнийг нөгөө талд шилжүүлэхэд тэмдэг нь солигдоно.", "A term changes its sign when it moves to the other side."))],
             (f"Гишүүн бүрийг үржүүлнэ: ${p} {'+' if q > 0 else '-'} {'' if abs(q) == 1 else abs(q)}x = {r}x$, $x = {rat(v)}$.", f"Every term is multiplied: ${p} {'+' if q > 0 else '-'} {'' if abs(q) == 1 else abs(q)}x = {r}x$, $x = {rat(v)}$."),
             ("Зүүн талын хоёр гишүүнийг хоёуланг нь үржүүлсэн үү?", "Were both terms on the left multiplied?"), [solved(l, str(r), v)])


@H.kind("figure", 3, [("Ононбат", "Ononbat", 2, 2), ("Ану", "Anu", 3, -1), ("Заяа", "Zaya", -1, -3)])
def _(mn, en, a, s):
    e = F(quad(s - a, -a * s), lin(1, -a))
    p = lambda x, y: f"$({x},\\ {y})$"
    return P(f"{mn} $y = {e}$ функцийн графикийг тасралтгүй шулуунаар зуржээ. Энэ шулуунаас нэг цэгийг хасах ёстой. Тэр цэгийн координатыг олоорой.", f"{en} drew the graph of $y = {e}$ as an unbroken line. One point of this line must be removed. Find its coordinates.",
             p(a, a + s), [(p(a, 0), "halfway-answer", ("$x$ зөв. $y$-ийг хялбарчилсан томьёогоор олоорой.", "The $x$ is right. Find the $y$ from the simplified formula.")), (p(a + s, a), "swapped-letters", ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped.")), (p(-a, s - a), "root-sign"), (p(0, s), "slip", ("$x = 0$ үед хуваарь тэг биш.", "When $x = 0$ the denominator is not zero."))],
             (f"${e} = {lin(1, s)}$, гэхдээ $x = {a}$ хориотой хэвээр. $x = {a}$ үед шулуун дээр $y = {a + s}$, иймд $({a},\\ {a + s})$ цэг хасагдана.", f"${e} = {lin(1, s)}$, but $x = {a}$ is still excluded. On the line $y = {a + s}$ when $x = {a}$, so the point $({a},\\ {a + s})$ is removed."),
             ("Анхны хуваарь хэдийд тэг болох вэ?", "When is the original denominator zero?"), [same(e, lin(1, s)), excluded(lin(1, -a), a), at(lin(1, s), a, a + s)],
             fig=plane(x=(-6, 6), y=(-6, 6), lines=[(1, s)]))


@H.kind("find-the-mistake", 3, [("Бадрал", "Badral", 6, 1), ("Нандин", "Nandin", 10, 3), ("Ариун", "Ariun", 4, -5)])
def _(mn, en, k, a):
    l = F(f"{k}x", lin(1, a))
    v = k - a
    return P(f"{mn} ${l} = x$ тэгшитгэлийн хоёр талыг $x$-д хуваагаад зөвхөн $x = {v}$ гэж олжээ. Бүх шийдийг бичээрэй.", f"{en} divided both sides of ${l} = x$ by $x$ and found only $x = {v}$. Write all the solutions.",
             xs(0, v), [(xs(0, -a), "kept-excluded", (f"$x = {-a}$ үед хуваарь тэг болно.", f"When $x = {-a}$ the denominator is zero.")), (xs(0), "missed-value", (f"$x = {v}$ ч шийд мөн.", f"$x = {v}$ is a solution too.")), (xs(0, -v), "root-sign")],
             (f"${k}x = x({lin(1, a)})$, $x({k} - ({lin(1, a)})) = 0$, эндээс $x = 0$ эсвэл $x = {v}$. $x$-д хуваахад $x = 0$ шийд алдагдсан.", f"${k}x = x({lin(1, a)})$, $x({k} - ({lin(1, a)})) = 0$, so $x = 0$ or $x = {v}$. Dividing by $x$ lost the solution $x = 0$."),
             ("$x$-д хуваахад $x$ хэд байж болохгүй вэ?", "What may $x$ not be when you divide by it?"), [solved(l, "x", 0, v)])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү бодлого. Эхлээд зүй тогтлыг нь хайгаарай.", "Harder problems. Look for the pattern first."),
         ("Рационал илэрхийллийн санааг шинэ нөхцөлд хэрэглэх.", "Use the ideas of the unit in an unfamiliar setting."),
         ("Илэрхийллийг өөр хэлбэрт шилжүүлбэл олон гишүүн хураагдана.", "Rewriting the expression makes many terms cancel."))


@X.kind("multi-step", 4, [9, 19, 49])
def _(n):
    s = f"{F(1, '1 \\cdot 2')} + {F(1, '2 \\cdot 3')} + {F(1, '3 \\cdot 4')} + \\ldots + {F(1, f'{n} \\cdot {n + 1}')}"
    return P(f"${F(1, 'n(n + 1)')} = {F(1, 'n')} - {F(1, 'n + 1')}$ гэдгийг ашиглан нийлбэрийг олоорой: $${s}$$", f"Use ${F(1, 'n(n + 1)')} = {F(1, 'n')} - {F(1, 'n + 1')}$ to find the sum: $${s}$$",
             m(F(n, n + 1)), [(m(F(1, n + 1)), "halfway-answer", ("Энэ нь $1$-ээс хасагдах хэсэг.", "That is the part taken away from $1$.")), (m(F(n + 1, n + 2)), "slip", ("Нэг гишүүн илүү тоолжээ.", "One term too many was counted.")), (m(F(n - 1, n)), "slip", ("Сүүлийн гишүүнийг орхижээ.", "The last term was left out."))],
             (f"Дундын бүх гишүүн хураагдана: $1 - {F(1, n + 1)} = {F(n, n + 1)}$.", f"All the middle terms cancel: $1 - {F(1, n + 1)} = {F(n, n + 1)}$."),
             ("Эхний гурван гишүүнийг ялгавар болгон бичээрэй.", "Write the first three terms as differences."), [f"Eq(Sum(1/(k*(k + 1)), (k, 1, {n})).doit(), Rational({n},{n + 1}))"])


@X.kind("multi-step", 4, [5, 3, 7])
def _(s):
    return P(f"$x + {F(1, 'x')} = {s}$ бол $x^2 + {F(1, 'x^2')}$-ийн утгыг олоорой.", f"If $x + {F(1, 'x')} = {s}$, find the value of $x^2 + {F(1, 'x^2')}$.",
             m(s * s - 2), [(m(s * s), "factor-left-out", ("Нийлбэрийн квадратын дунд гишүүнийг орхижээ.", "The middle term of the square was left out.")), (m(s * s + 2), "root-sign", ("Дунд гишүүнийг нэмэх биш, хасна.", "The middle term is subtracted, not added.")), (m(2 * s), "slip", ("Квадрат зэрэгт дэвшүүлэхийн оронд хоёр дахин авчээ.", "Doubled instead of squaring."))],
             (f"$\\left(x + {F(1, 'x')}\\right)^2 = x^2 + 2 + {F(1, 'x^2')} = {s * s}$, иймд хариу нь ${s * s} - 2 = {s * s - 2}$.", f"$\\left(x + {F(1, 'x')}\\right)^2 = x^2 + 2 + {F(1, 'x^2')} = {s * s}$, so the answer is ${s * s} - 2 = {s * s - 2}$."),
             ("Өгсөн тэнцэтгэлийн хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Square both sides of the given equation."), [f"Eq(simplify((x**2 + 1/x**2).subs(x, ({s} + sqrt({s * s - 4}))/2)), {s * s - 2})"])


@X.kind("modelling", 5, [(12, 15, 20), (10, 12, 15), (24, 30, 40)])
def _(a, b, c):
    s = Q(1, a) + Q(1, b) + Q(1, c)
    t = 2 / s
    return P(f"Нэг ажлыг Ану, Болд хоёр хамтдаа ${a}$ цагт, Болд, Цэцэг хоёр ${b}$ цагт, Ану, Цэцэг хоёр ${c}$ цагт хийдэг. Гурвуулаа хамт хийвэл хэдэн цаг болох вэ?", f"Anu and Bold do a job together in ${a}$ hours, Bold and Tsetseg in ${b}$ hours, Anu and Tsetseg in ${c}$ hours. How long do all three take together?",
             hours(t), [(hours(1 / s), "factor-left-out", ("Хүн бүрийг хоёр удаа тоолсон байна.", "Each person was counted twice.")), (hours(Q(a + b + c, 3)), "times-averaged"), (hours(t / 4), "slip", ("Хоёрт хуваах үйлдлийг буруу талд хийжээ.", "The division by two was done on the wrong side."))],
             (f"${F(1, a)} + {F(1, b)} + {F(1, c)} = {rat(s)}$ гэхэд хүн бүр хоёр удаа тоологдсон. Гурвуулаа нэг цагт ${rat(s / 2)}$ хэсгийг хийнэ, иймд $t = {t}$ цаг.", f"In ${F(1, a)} + {F(1, b)} + {F(1, c)} = {rat(s)}$ each person is counted twice. All three do ${rat(s / 2)}$ of the job in an hour, so $t = {t}$ hours."),
             ("Гурван хосын нэг цагт хийх хэсгийг нэмээрэй. Хүн бүр хэдэн удаа орсон бэ?", "Add the hourly parts of the three pairs. How many times is each person counted?"), [f"Eq(2/(Rational(1,{a}) + Rational(1,{b}) + Rational(1,{c})), {rq(t)})"])


@X.kind("explain", 5, [(7, 1), (1, -3), (9, -3)])
def _(p, q):
    r = p - q
    e = F(lin(1, p), lin(1, q))
    n = 2 * sum(1 for d in range(1, abs(r) + 1) if r % d == 0)
    return P(f"$x$-ийн хэдэн бүхэл утгад ${e}$ илэрхийллийн утга бүхэл тоо байх вэ?", f"For how many integers $x$ is the value of ${e}$ an integer?",
             m(n), [(m(n // 2), "missed-value", ("Сөрөг хуваагчдыг орхижээ.", "The negative divisors were left out.")), (m(n - 1), "missed-value"), (m(r), "slip", (f"Энэ нь хүртвэр, хуваарийн ялгавар. Түүний хуваагчдыг тоолно.", f"That is the difference of the top and the bottom. Count its divisors.")), (m(n + 1), "slip")],
             (f"${e} = 1 + {F(r, lin(1, q))}$. ${lin(1, q)}$ нь ${r}$-ийн эерэг эсвэл сөрөг хуваагч байх ёстой. Ийм ${n}$ тоо бий.".replace(f"${r}$-ийн", W(r, "gen")), f"${e} = 1 + {F(r, lin(1, q))}$. So ${lin(1, q)}$ must be a positive or negative divisor of ${r}$. There are ${n}$ of them."),
             (f"Илэрхийллийг $1 + {F('k', lin(1, q))}$ хэлбэрт бичээрэй.", f"Write the expression as $1 + {F('k', lin(1, q))}$."), [same(e, f"1 + {F(r, lin(1, q))}"), f"Eq(2*divisor_count({r}), {n})"])


PARTS = [A, B, C, D, E, F_, G, H, X]
