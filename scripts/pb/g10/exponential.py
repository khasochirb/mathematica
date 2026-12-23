# -*- coding: utf-8 -*-
"""Grade 10 · Exponential functions and growth.

Skill: treat y = a * b^x as a start and a repeated multiplication, in a rule,
a table, a graph and a story: percent change, compound interest, half-life.
What goes wrong: a and b multiplied first, a loss of 30% written as the factor
0.3, percents added instead of multiplied, time used as the number of halvings,
a difference taken for a ratio.
Can do it: from a story, a table or two readings build the model, use it to
look forward and back, and compare it with a linear one. No logarithms: every
exponent is found from exact powers or by trying whole numbers.
"""
from bank_kit import WHY, F, P, Part, Q, S, W, big, curve, plane, pt, rat, sg, table

UNIT, PREFIX = "exponential-functions", "g10-ex"
TITLE = ("Илтгэгч функц ба өсөлт", "Exponential Functions & Growth")
BLURB = ("Өсөлт ба бууралт, хувийн өөрчлөлт, илтгэгч ба шугаман өсөлтийг жиших, нийлмэл хүү, хагас задрал, хүснэгт, график, өгүүлбэрээс загвар зохиох.",
         "Growth and decay, percent change, exponential against linear, compound interest, half-life, and building models from tables, graphs and stories.")
MASTERY = {
    "skill": ("$y = a \\cdot b^x$ функцийг эхний утга ба давтагдах үржүүлэгч гэж ойлгож, томьёо, хүснэгт, график, өгүүлбэр, хувийн өөрчлөлтөд хэрэглэнэ.",
              "Understand $y = a \\cdot b^x$ as a start and a repeated factor, and use it in rules, tables, graphs, stories and percent change."),
    "mistakes": [
        ("Зэрэгт дэвшүүлэхээс өмнө $a$ ба $b$-г үржүүлэх.", "Multiplying $a$ by $b$ before taking the power."),
        ("$30\\%$-иар буурахад үржүүлэгчийг $0.7$ биш $0.3$ гэж авах.", "Using $0.3$ instead of $0.7$ as the factor for a fall of $30\\%$."),
        ("Дараалсан хувийн өөрчлөлтийг нэмэх.", "Adding percent changes that follow one another."),
        ("Хагас задралд хагаслалтын тооны оронд цагийг илтгэгчид бичих.", "Using the time itself, not the number of halvings, as the exponent."),
        ("Хүснэгтээс харьцааны оронд ялгаврыг авах.", "Taking the difference in a table instead of the ratio."),
    ],
    "canDo": ("Өгүүлбэр, хүснэгт эсвэл хоёр хэмжилтээс илтгэгч загвар зохиож, өмнөх ба дараах утгыг олж, шугаман загвартай жишнэ.",
              "Build an exponential model from a story, a table or two readings, use it forwards and backwards, and compare it with a linear one."),
}
WHY.update({
    "base-first": ("Эхлээд зэрэгт дэвшүүлж, дараа нь $a$-аар үржүүлнэ.", "Take the power first, then multiply by $a$."),
    "times-exponent": ("Зэрэг гэдэг нь илтгэгчээр үржүүлэх үйлдэл биш, давтан үржүүлэх үйлдэл.", "A power is repeated multiplication, not multiplication by the exponent."),
    "forgot-start": ("Эхний утгаар үржүүлээгүй байна.", "The starting value was left out."),
    "one-step-off": ("Нэг алхмаар зөрсөн байна. Алхмыг дахин тоолоорой.", "It is out by one step. Count the steps again."),
    "swap-a-b": ("Эхний утга ба үржүүлэгчийг сольжээ.", "The starting value and the factor are swapped."),
    "upside-down": ("Өсөлт ба бууралтыг эсрэгээр авчээ.", "Growth and decay are the wrong way round."),
    "lost-for-kept": ("Энэ нь алдагдах хэсэг. Үржүүлэгч бол үлдэх хэсэг.", "That is the part lost. The factor is the part kept."),
    "percent-place": ("Хувь ба аравтын бутархайг шилжүүлэхдээ аравтын цэгийг буруу тавьжээ.", "The decimal point is in the wrong place."),
    "wrong-way": ("Өсөх ба буурахыг сольжээ.", "Growth and fall are swapped."),
    "added-percents": ("Хувиудыг шууд нэмжээ. Хоёр дахь хувийг өөрчлөгдсөн дүнгээс боддог.", "The percents were added. The second percent is taken of the changed amount."),
    "difference": ("Ялгаврыг авчээ. Илтгэгч функцэд харьцаа тогтмол байдаг.", "That is a difference. In an exponential function it is the ratio that is constant."),
    "linear": ("Тогтмол хэмжээгээр өөрчилсөн байна. Энд алхам бүрд үржүүлнэ.", "The value was changed by a fixed amount. Here every step multiplies."),
    "whole-gap": ("Энэ нь хэд хэдэн алхмын нийт үржүүлэгч. Нэг алхмынхыг олно.", "That is the factor for the whole gap. Find the factor for one step."),
    "divided-gap": ("Нийт үржүүлэгчийг алхмын тоонд хувааж болохгүй. Язгуур авна.", "The total factor is not divided by the number of steps. Take a root."),
    "only-change": ("Энэ нь зөвхөн өөрчлөлт, нийт дүн биш.", "That is only the change, not the total."),
    "simple": ("Энгийн хүүгээр бодсон байна. Нийлмэл хүү өмнөх хүүг оролцуулсан нийт үлдэгдлээс бодогдоно.", "That is simple interest. Compound interest is worked out on the whole balance."),
    "too-few": ("Энэ үед хараахан хүрээгүй байна. Утгыг нь бодож шалгаарай.", "It has not got there yet. Work out the value and check."),
    "too-many": ("Үүнээс өмнө нөхцөл аль хэдийн биелсэн.", "The condition was already met before this."),
    "count-as-time": ("Энэ нь хагаслалтын тоо. Хугацаа биш.", "That is the number of halvings, not the time."),
    "half-once": ("Нэг удаа л хагасалжээ.", "It was halved only once."),
    "wrong-kind": ("Хоёр шалгуурыг хийгээрэй: ялгавар тогтмол уу, харьцаа тогтмол уу?", "Make both tests: is the difference constant, or is the ratio?"),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "example": ("Хэд хэдэн жишээ авч шалгаарай.", "Test it with several examples."),
})


# --- helpers ----------------------------------------------------------------
def ba(b):
    """A base ready for an exponent."""
    b = Q(b)
    return rat(b) if b.q == 1 else f"\\left({rat(b)}\\right)"


def ex(a, b, x="x"):
    """a * b^x; a = 1 is not written."""
    p = f"{ba(b)}^{x if len(str(x)) == 1 else '{' + str(x) + '}'}"
    return p if a == 1 else f"{rat(a)} \\cdot {p}"


def dx(a, b, x="t"):
    """a * b^x with a decimal base."""
    return f"{big(a)} \\cdot {b}^{x}"


def nd(v):
    """A number as a decimal with no trailing zeros."""
    return f"{float(v):.10g}"


def T(v):
    v = Q(v)
    assert v.q == 1, v
    return f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks"


def u(v, mn, en):
    v = v if isinstance(v, str) else nd(v)
    return f"${v}$ {mn}", f"${v}$ {en}"


def pc(v):
    return f"{nd(v)}\\%"


def tab(xs, ys, h="$x$", k="$y$"):
    c = lambda v: v if isinstance(v, str) else f"${rat(v)}$"
    return table([h, *map(c, xs)], [[k, *map(c, ys)]])


def eg(*fs, x=(-4, 4), y=(-1, 8), **kw):
    return plane(x=x, y=y, paths=[p for f in fs for p in curve(f, x, y)], **kw)


def g(a, b):
    return lambda t: float(a) * float(b) ** t


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Илтгэгч функцтэй танилцах", "Meet the exponential function"),
         ("$a$ нь эхний утга, $b$ нь алхам бүрийн үржүүлэгч.", "$a$ is the start and $b$ is the factor for each step."),
         ("$y = a \\cdot b^x$ функцийн утгыг олох, графикаас $a$ ба $b$-г унших.", "Evaluate $y = a \\cdot b^x$ and read $a$ and $b$ from a graph."),
         ("Эхлээд $b^x$, дараа нь $a$-аар үржүүлнэ. $b^0 = 1$, $b^{-n} = \\frac{1}{b^n}$.", "First $b^x$, then multiply by $a$. $b^0 = 1$ and $b^{-n} = \\frac{1}{b^n}$."))


@A.kind("direct", 1, [(12, 2, -2), (54, 3, -2), (40, Q(1, 2), 3)])
def _(a, b, x):
    v = a * Q(b) ** x
    return P(f"$y = {ex(a, b)}$ функцийн $x = {x}$ үеийн утгыг олоорой.", f"Find the value of $y = {ex(a, b)}$ when $x = {x}$.",
             f"${v}$", [(f"${rat(a*Q(b)*x)}$", "times-exponent"), (f"${rat(a/Q(b)**x)}$" if x < 0 else f"${rat(Q(b)**x)}$", "upside-down" if x < 0 else "forgot-start", ("Сөрөг илтгэгч урвуу утгыг заана.", "A negative exponent means the reciprocal.") if x < 0 else WHY["forgot-start"]), (f"${rat(a*Q(b)**(x+1))}$", "one-step-off"), (f"${rat((a*Q(b))**abs(x))}$", "base-first")],
             (f"${ba(b)}^{{{x}}} = {rat(Q(b)**x)}$, ${a} \\cdot {rat(Q(b)**x)} = {v}$.",) * 2, ("Зэргийг эхлээд бодоорой.", "Work out the power first."), [f"Eq({a}*{S(b)}**({x}), {v})"])


@A.kind("figure", 1, [(1, 3), (4, Q(1, 2)), (2, 2)])
def _(a, b):
    p = a * Q(b)
    return P("Графикт $y = a \\cdot b^x$ функцийг өгчээ. Функцийн тэгшитгэлийг бичээрэй.", "The graph shows a function $y = a \\cdot b^x$. Write its equation.",
             f"$y = {ex(a, b)}$", [(f"$y = {ex(b, a)}$", "swap-a-b") if a not in (1, 2) else (f"$y = {ex(a, Q(b)+1)}$", "one-step-off", ("$x = 1$ үеийн утгыг шалгаарай.", "Check the value at $x = 1$.")), (f"$y = {ex(a, 1/Q(b))}$", "upside-down"), (f"$y = {ex(a+1, b)}$", "forgot-start", ("$x = 0$ үед график аль өндөрт байна вэ?", "How high is the graph at $x = 0$?")), (f"$y = {rat(b)}x + {a}$", "linear", ("График шулуун биш.", "The graph is not a straight line."))],
             (f"$x = 0$ үед $y = {a}$, иймд $a = {a}$. $x = 1$ үед $y = {rat(p)}$, иймд $b = {F(p, a)} = {rat(b)}$." if a != 1 else f"$x = 0$ үед $y = {a}$, иймд $a = {a}$. $x = 1$ үед $y = {rat(p)}$, иймд $b = {rat(b)}$.",
              f"When $x = 0$, $y = {a}$, so $a = {a}$. When $x = 1$, $y = {rat(p)}$, so $b = {F(p, a)} = {rat(b)}$." if a != 1 else f"When $x = 0$, $y = {a}$, so $a = {a}$. When $x = 1$, $y = {rat(p)}$, so $b = {rat(b)}$."),
             ("$x = 0$ ба $x = 1$ дээрх цэгүүдийг уншаарай.", "Read the points at $x = 0$ and $x = 1$."), [f"Eq({a}*{S(b)}**0, {a})", f"Eq({a}*{S(b)}**1, {S(p)})"], fig=eg(g(a, b), y=(-1, 9), points=[(0, a), (1, int(p))]))


@A.kind("multi-step", 2, [(3, 2, 1), (5, 2, 2), (18, 3, -2)])
def _(a, b, k):
    v = a * Q(b) ** k
    e = f"{a} \\cdot {b}^{{x {sg(k)}}}"
    return P(f"$y = {e}$ функцийн график $y$ тэнхлэгийг аль цэгт огтлох вэ?", f"At what point does the graph of $y = {e}$ cross the $y$-axis?",
             f"${pt(0, v)}$", [(f"${pt(0, a)}$", "forgot-start", ("$x = 0$ үед илтгэгч тэг болохгүй байна.", "The exponent is not zero when $x = 0$.")), (f"${pt(v, 0)}$", "one-step-off", ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped.")), (f"${pt(0, Q(a*b)**k if k != 1 else a*b*b)}$", "base-first" if k != 1 else "one-step-off"), (f"${pt(0, 1)}$", "forgot-start")],
             (f"$x = 0$: $y = {a} \\cdot {b}^{{{k}}} = {v}$.",) * 2, ("$x = 0$ гэж орлуулаад илтгэгчийг эхлээд бодоорой.", "Put $x = 0$ and work out the exponent first."), [f"Eq({a}*{S(b)}**(0+({k})), {v})"])


@A.kind("reverse", 2, [(3, 2, 5), (2, 3, 4), (80, Q(1, 2), 4)])
def _(a, b, x):
    v = a * Q(b) ** x
    return P(f"${ex(a, b)} = {v}$ байх $x$-ийг олоорой.", f"Find $x$ if ${ex(a, b)} = {v}$.",
             f"${x}$", [(f"${rat(v/a/Q(b))}$", "times-exponent", ("Суурьт хуваахгүй, хэдэн удаа үржүүлснийг тоолно.", "Do not divide by the base. Count how many times it is multiplied.")), (f"${rat(v/a)}$", "forgot-start", ("Энэ нь зэргийн утга. Илтгэгчийг олох үлджээ.", "That is the value of the power. The exponent is still to be found.")), (f"${x+1}$", "one-step-off"), (f"${x-1}$", "one-step-off")],
             (f"{W(a, 'dat')} хуваана: ${ba(b)}^x = {rat(v/a)} = {ba(b)}^{x}$, $x = {x}$.", f"Divide by ${a}$: ${ba(b)}^x = {rat(v/a)} = {ba(b)}^{x}$, so $x = {x}$."),
             (f"Хоёр талыг {W(a, 'dat')} хуваагаад зэргүүдийг бичиж үзээрэй.", f"Divide both sides by ${a}$ and list the powers."), [f"Eq({a}*{S(b)}**{x}, {v})"])


@A.kind("find-the-mistake", 2, [(4, 2, 3), (2, 3, 2), (5, 2, 3)])
def _(a, b, x):
    v, w = a * b ** x, (a * b) ** x
    return P(f"Тэмүүлэн $y = {ex(a, b)}$ функцийн $x = {x}$ үеийн утгыг $y = {a*b}^{x} = {w}$ гэж олжээ. Зөв утгыг олоорой.", f"For $y = {ex(a, b)}$ at $x = {x}$ Temuulen wrote $y = {a*b}^{x} = {w}$. Find the correct value.",
             f"${v}$", [(f"${a*b*x}$", "times-exponent"), (f"${b**x}$", "forgot-start"), (f"${a + b**x}$", "linear", ("Үржүүлэхийн оронд нэмжээ.", "Added instead of multiplying.")), (f"${a*b**(x+1)}$", "one-step-off")],
             (f"Илтгэгч зөвхөн {W(b, 'dat')} хамаарна: ${b}^{x} = {b**x}$, ${a} \\cdot {b**x} = {v}$.", f"The exponent belongs only to ${b}$: ${b}^{x} = {b**x}$ and ${a} \\cdot {b**x} = {v}$."),
             ("Илтгэгч аль тоон дээр байна вэ?", "Which number carries the exponent?"), [f"Eq({a}*{b}**{x}, {v})", f"Ne({v}, {w})"])


@A.kind("explain", 2, [(3, 2, 0), (5, 3, -4), (2, Q(1, 3), -6)])
def _(a, b, k):
    return P(f"${ex(a, b)} = {k}$ тэгшитгэл хэдэн шийдтэй вэ?", f"How many solutions does ${ex(a, b)} = {k}$ have?",
             "$0$", [("$1$", "example", ("Зэргийн утга сөрөг ч, тэг ч болж чадахгүй.", "A power of a positive number is never zero or negative.")), ("$2$", "example", ("Энэ квадрат тэгшитгэл биш. Зэргийн тэмдгийг бодоорой.", "This is not a quadratic equation. Think about the sign of the power.")), (("Төгсгөлгүй олон", "infinitely many"), "example", ("Зүүн тал $x$ бүрд эерэг байна.", "The left side is positive for every $x$."))],
             (f"${ba(b)}^x$ үргэлж эерэг. {W(a, 'ins')} үржүүлсэн ч эерэг хэвээр тул {W(k, 'com')} тэнцэхгүй.", f"${ba(b)}^x$ is always positive. Multiplied by ${a}$ it stays positive, so it never equals ${k}$."),
             ("$x$ эерэг ч, сөрөг ч байсан зэргийн утга ямар тэмдэгтэй байх вэ?", "Whether $x$ is positive or negative, what sign does the power have?"), [f"{a}*{S(b)}**(-9) > 0", f"{a}*{S(b)}**9 > 0", f"{k} <= 0"])


@A.kind("recall", 2, [(4, 2, 2), (27, 3, 3), (16, 2, 4)])
def _(p, b, k):
    return P(f"$x$-ийн бүх утганд ${p}^x = {b}^{{kx}}$ бол $k$-г олоорой.", f"${p}^x = {b}^{{kx}}$ for every $x$. Find $k$.",
             f"${k}$", [(f"${rat(Q(p, b))}$" if Q(p, b) != k else f"${p*b}$", "times-exponent", ("Сууриудыг хуваахгүй, үржүүлэхгүй. Нэгийг нь нөгөөгийн зэрэг болгож бичнэ.", "Do not divide or multiply the bases. Write one as a power of the other.")), (f"${rat(Q(1, k))}$", "upside-down", ("Харьцааг урвуу авчээ.", "It is upside down.")), (f"${p}$", "arith", ("Суурийг биш, илтгэгчийг олно.", "Find the exponent, not the base.")), (f"${k+1}$", "one-step-off")],
             (f"${p} = {b}^{k}$ тул ${p}^x = ({b}^{k})^x = {b}^{{{k}x}}$.", f"${p} = {b}^{k}$, so ${p}^x = ({b}^{k})^x = {b}^{{{k}x}}$."),
             (f"${p}$ тоог суурь нь ${b}$ байх зэрэг болгож бичээрэй.", f"Write ${p}$ as a power of ${b}$."), [f"Eq({b}**{k}, {p})"])


@A.kind("compare", 2, [(2, 5), (2, 6), (3, 4)])
def _(b, x):
    d = b ** x - x ** b
    return P(f"$x = {x}$ үед $y = {b}^x$ функцийн утга $y = x^{b}$ функцийн утгаас хэдээр их вэ?", f"At $x = {x}$, by how much is $y = {b}^x$ greater than $y = x^{b}$?",
             f"${d}$", [("$0$", "swap-a-b", ("Суурь ба илтгэгчийн байрыг солиход утга өөрчлөгдөнө.", "Swapping the base and the exponent changes the value.")), (f"${b**x}$", "only-change", ("Энэ нь зөвхөн эхний функцийн утга.", "That is only the value of the first function.")), (f"${b**x - b*x}$", "times-exponent"), (f"${b**x + x**b}$", "arith", ("Хасахын оронд нэмжээ.", "Added instead of subtracting."))],
             (f"${b}^{x} = {b**x}$, ${x}^{b} = {x**b}$, ${b**x} - {x**b} = {d}$.",) * 2, ("Хувьсагч нэгд нь илтгэгчид, нөгөөд нь суурьт байна.", "In one the variable is the exponent, in the other it is the base."), [f"Eq({b}**{x} - {x}**{b}, {d})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Өсөлт ба бууралт", "Growth and decay"),
         ("Хувийн өөрчлөлт бүр нэг үржүүлэгч болно.", "Every percent change is one factor."),
         ("Хувь ба үржүүлэгчийг хооронд нь шилжүүлэх, өсөлт бууралтыг таних.", "Turn percents into factors and back, and recognise growth and decay."),
         ("$p\\%$ өсвөл $1 + \\frac{p}{100}$, $p\\%$ буурвал $1 - \\frac{p}{100}$ үржүүлэгчтэй.", "A rise of $p\\%$ is the factor $1 + \\frac{p}{100}$ and a fall of $p\\%$ is $1 - \\frac{p}{100}$."))


@B.kind("stripped-drill", 1, [(35, 1), (8, -1), (4, 1)])
def _(p, s):
    v = 1 + Q(s * p, 100)
    n = lambda t: f"${nd(t)}$"
    return P(f"Хэмжигдэхүүн жил бүр ${p}\\%$ {'өсдөг' if s > 0 else 'буурдаг'}. Жилийн үржүүлэгч $b$-г аравтын бутархайгаар бичээрэй.", f"A quantity {'rises' if s > 0 else 'falls'} by ${p}\\%$ every year. Write the yearly factor $b$ as a decimal.",
             n(v), [(n(Q(p, 100)), "only-change" if s > 0 else "lost-for-kept", ("Энэ нь зөвхөн нэмэгдсэн хэсэг. $100\\%$ дээр нэмнэ.", "That is only the increase. Add it to $100\\%$.") if s > 0 else WHY["lost-for-kept"]), (n(1 - Q(s * p, 100)), "wrong-way"), (n(1 + Q(s * p, 10)), "percent-place"), (n(1 + Q(s * p, 1000)), "percent-place")],
             (f"$100\\% {'+' if s > 0 else '-'} {p}\\% = {pc(100*v)} = {nd(v)}$.",) * 2, ("Жилийн эцэст анхныхаасаа хэдэн хувь нь байх вэ?", "What percent of the original is there at the end of the year?"), [f"Eq(1 + Rational({s*p},100), {S(v)})"])


@B.kind("reverse", 1, [(700, "0.94"), (250, "1.07"), (90, "0.6")])
def _(a, b):
    d = (Q(b) - 1) * 100
    up = d > 0
    t = lambda v, q: (f"${pc(abs(v))}$-иар {'өснө' if q else 'буурна'}", f"${pc(abs(v))}$ {'increase' if q else 'decrease'}")
    return P(f"$y = {a} \\cdot {b}^x$ функц алхам бүрд хэдэн хувиар өсөх эсвэл буурах вэ?", f"By what percent does $y = {a} \\cdot {b}^x$ increase or decrease at each step?",
             t(d, up), [(t(d, not up), "wrong-way"), (t(100 * Q(b), up), "lost-for-kept" if not up else "only-change", ("Энэ нь үлдэх хувь. Буурах хувийг олно.", "That is the percent kept, not the percent lost.") if not up else ("Энэ нь нийт хувь. Нэмэгдсэн хувийг олно.", "That is the whole percent. Find the increase.")), (t(d / 10, up), "percent-place")],
             (f"${b} = 1 {'+' if up else '-'} {nd(abs(d)/100)}$, өөрөөр хэлбэл ${pc(abs(d))}$ {'өсөлт' if up else 'бууралт'}.", f"${b} = 1 {'+' if up else '-'} {nd(abs(d)/100)}$, which is a {'rise' if up else 'fall'} of ${pc(abs(d))}$."),
             ("Үржүүлэгчийг $1$-тэй жишээрэй.", "Compare the factor with $1$."), [f"Eq(100*(Rational('{b}') - 1), {S(d)})"])


AT = {Q(2): (2, 4), Q(1, 2): (-2, 4), Q(3): (1, 3), Q(1, 3): (-1, 3), Q(3, 2): (3, 3.375), Q(2, 3): (-3, 3.375)}


@B.kind("figure", 2, [(3, Q(1, 2), Q(3, 2)), (Q(1, 3), 2, Q(2, 3)), (Q(3, 2), 3, Q(2, 3))])
def _(*v):
    v = [Q(t) for t in v]
    o = sorted("abc", key=lambda n: v["abc".index(n)])
    ch = lambda q: "$" + " < ".join(q) + "$"
    rate = ("Нэг алхам баруун тийш явахад график хэд дахин өөрчлөгдөхийг жишээрэй.", "Compare how many times each graph changes in one step to the right.")
    side = ("Буурах графикийн суурь $1$-ээс бага, өсөх графикийнх $1$-ээс их.", "A falling graph has a base below $1$ and a rising one above $1$.")
    up = lambda n: bool(v["abc".index(n)] > 1)
    w = lambda q: (ch(q), "wrong-kind", rate if [up(n) for n in q] == sorted(up(n) for n in q) else side)  # side: a rising graph was put below a falling one
    return P("Зурагт $y = a^x$, $y = b^x$, $y = c^x$ функцийн графикууд өгчээ. График бүрийг суурийнх нь үсгээр тэмдэглэв. $a$, $b$, $c$-г $<$ тэмдгээр өсөх дарааллаар бичээрэй.",
             "The graphs of $y = a^x$, $y = b^x$ and $y = c^x$ are shown, each marked with the letter of its base. Write $a$, $b$, $c$ in increasing order with $<$ signs.",
             ch(o), [(ch(o[::-1]), "upside-down", ("Буурах графикийн суурь $1$-ээс бага.", "A falling graph has a base less than $1$.")), w([o[0], o[2], o[1]]), w([o[1], o[0], o[2]]), w([o[1], o[2], o[0]])],
             ("Буурах графикийн суурь $1$-ээс бага, өсөх графикийнх $1$-ээс их. $x = 1$ үед өндөр нь суурьтайгаа тэнцүү.", "A falling graph has a base below $1$ and a rising one above $1$. At $x = 1$ the height equals the base."),
             ("$x = 1$ үед график бүр ямар өндөрт байна вэ?", "How high is each graph at $x = 1$?"), [f"{S(v['abc'.index(o[0])])} < {S(v['abc'.index(o[1])])}", f"{S(v['abc'.index(o[1])])} < {S(v['abc'.index(o[2])])}"],
             fig=eg(*(g(1, t) for t in v), y=(-1, 6), points=[(*AT[t], n) for t, n in zip(v, "abc")]))


@B.kind("modelling", 2, [(800000, 25, 2), (500000, 20, 3), (1000000, 10, 3)])
def _(a, p, n):
    b = 1 - Q(p, 100)
    v = a * b ** n
    return P(f"Утас {T(a)[0]}ийн үнэтэй. Үнэ нь жил бүр ${p}\\%$ буурдаг. ${n}$ жилийн дараа хэдэн төгрөгийн үнэтэй болох вэ?", f"A phone costs {T(a)[1]}. Its value falls by ${p}\\%$ every year. What is it worth after ${n}$ years?",
             T(v), [(T(a * (1 - n * Q(p, 100))), "linear", ("Хувиудыг нэмжээ. Жил бүр тухайн үеийн үнээс нь бодно.", "The percents were added. Each year the percent is taken of the current value.")), (T(a * Q(p, 100) ** n), "lost-for-kept"), (T(a * b ** (n - 1)), "one-step-off"), (T(a - v), "only-change", ("Энэ нь буурсан дүн.", "That is the amount lost."))],
             (f"Үржүүлэгч ${nd(b)}$. ${big(a)} \\cdot {nd(b)}^{n} = {big(v)}$.", f"The factor is ${nd(b)}$. ${big(a)} \\cdot {nd(b)}^{n} = {big(v)}$."),
             ("Жил бүр үнийн хэдэн хувь нь үлдэх вэ?", "What percent of the value is kept each year?"), [f"Eq({a}*(1 - Rational({p},100))**{n}, {v})"])


@B.kind("compare", 3, [(20,), (10,), (50,)])
def _(p):
    d = Q(p * p, 100)
    t = lambda v, s: ((f"${pc(v)}$-иар {s[0]}", f"${pc(v)}$ {s[1]}"))
    U, L = ("их", "more"), ("бага", "less")
    return P(f"Барааны үнийг ${p}\\%$ нэмээд, дараа нь шинэ үнийг ${p}\\%$ бууруулав. Эцсийн үнэ анхны үнээс хэдэн хувиар их эсвэл бага вэ?", f"A price is raised by ${p}\\%$, and then the new price is cut by ${p}\\%$. By what percent is the final price more or less than the first price?",
             t(d, L), [(("Анхны үнэтэй тэнцүү", "the same as the first price"), "added-percents", ("Бууруулах хувийг өссөн үнээс боддог тул илүү их хасагдана.", "The cut is taken of the higher price, so more comes off.")), (t(d, U), "wrong-way", ("Үржүүлэгчдийн үржвэр $1$-ээс бага байна.", "The product of the factors is less than $1$.")), (t(p, L), "only-change", ("Эхний өсөлтийг тооцоогүй байна.", "The first rise was not used.")), (t(2 * p, U), "added-percents")],
             (f"${nd(1+Q(p,100))} \\cdot {nd(1-Q(p,100))} = {nd(1-d/100)}$. Энэ нь ${pc(100-d)}$ тул ${pc(d)}$ бага.", f"${nd(1+Q(p,100))} \\cdot {nd(1-Q(p,100))} = {nd(1-d/100)}$. That is ${pc(100-d)}$, so ${pc(d)}$ less."),
             ("Хоёр үржүүлэгчийг үржүүлээрэй.", "Multiply the two factors."), [f"Eq((1+Rational({p},100))*(1-Rational({p},100)), 1 - {S(d)}/100)"])


@B.kind("find-the-mistake", 2, [(900, 30), (1200, 15), (500, 40)])
def _(a, p):
    b = 1 - Q(p, 100)
    w = Q(p, 100)
    return P(f"Нуурт ${a}$ загас байв. Загасны тоо жил бүр ${p}\\%$ буурдаг. Анужин $t$ жилийн дараах тоог $y = {dx(a, nd(w))}$ гэж бичжээ. Алдааг засаж тэгшитгэлийг зөв бичээрэй.", f"A lake had ${a}$ fish, and the number falls by ${p}\\%$ every year. For the number after $t$ years Anujin wrote $y = {dx(a, nd(w))}$. Correct her equation.",
             f"$y = {dx(a, nd(b))}$", [(f"$y = {dx(a, nd(1+w))}$", "wrong-way"), (f"$y = {a} - {nd(w*a)}t$", "linear", ("Энэ загварт жил бүр ижил тооны загас хасагдана. Харин хувь нь үлдсэн тооноос бодогдоно.", "This takes away the same number every year. The percent is taken of what is left.")), (f"$y = {a} \\cdot {nd(b)}t$", "times-exponent", ("$t$ илтгэгч дээр байх ёстой.", "$t$ has to be the exponent.")), (f"$y = {a} \\cdot {nd(100-p)}^t$", "percent-place", ("Хувийг $100$-д хуваах үлджээ.", "The percent still has to be divided by $100$."))],
             (f"Анужингийн үржүүлэгч нь хорогдох хэсэг. Үлдэх нь ${pc(100-p)}$, иймд $b = {nd(b)}$.", f"Her factor is the part that is lost. What stays is ${pc(100-p)}$, so $b = {nd(b)}$."),
             ("Нэг жилийн дараа хэдэн загас байх вэ? Хоёр томьёогоор шалгаарай.", "How many fish are there after one year? Test both equations."), [f"Eq({a}*{S(b)}, {a} - {a}*Rational({p},100))"])


@B.kind("figure", 2, [((1000, 800, 640), -20), ((500, 600, 720), 20), ((400, 300, 225), -25)])
def _(ys, p):
    d = ys[1] - ys[0]
    up = p > 0
    t = lambda v, q: (f"${pc(abs(v))}$-иар {'өснө' if q else 'буурна'}", f"${pc(abs(v))}$ {'increase' if q else 'decrease'}")
    return P(f"Хүснэгт илтгэгч функцийг өгчээ. $x$ нэгээр өсөх бүрд $y$ хэдэн хувиар өсөх эсвэл буурах вэ?{tab([0, 1, 2], ys)}", f"The table shows an exponential function. By what percent does $y$ increase or decrease each time $x$ goes up by one?{tab([0, 1, 2], ys)}",
             t(p, up), [(t(100 + p, up), "lost-for-kept" if not up else "only-change", ("Энэ нь дараагийн утга өмнөхийн хэдэн хувь болохыг заана.", "That is what percent the next value is of the one before.")), (t(p, not up), "wrong-way"), (t(Q(100 * abs(ys[2] - ys[0]), ys[0]), up), "one-step-off", ("Энэ нь хоёр алхмын өөрчлөлт.", "That is the change over two steps.")), (t(Q(abs(d), 10), up), "difference")],
             (f"${F(ys[1], ys[0])} = {nd(Q(ys[1], ys[0]))}$, ${F(ys[2], ys[1])} = {nd(Q(ys[2], ys[1]))}$. Өөрчлөлт нь ${pc(abs(p))}$.", f"${F(ys[1], ys[0])} = {nd(Q(ys[1], ys[0]))}$ and ${F(ys[2], ys[1])} = {nd(Q(ys[2], ys[1]))}$. The change is ${pc(abs(p))}$."),
             ("Дараалсан хоёр утгын харьцааг олоорой.", "Find the ratio of two neighbouring values."), [f"Eq(Rational({ys[1]},{ys[0]}), 1 + Rational({p},100))", f"Eq(Rational({ys[2]},{ys[1]}), 1 + Rational({p},100))"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: үржүүлэгч ба алхмын тоо", "Drill: the factor and the number of steps"),
         ("Зөвхөн асуусныг бичнэ. Цаашид бодох шаардлагагүй.", "Write only what is asked. Go no further."),
         ("Загварын эхний утга, үржүүлэгч, алхмын тоог ялгаж унших.", "Pick out the start, the factor and the number of steps."),
         ("Нэг алхам ямар хугацаа вэ? Нэг алхамд хэд дахин өөрчлөгдөх вэ?", "How long is one step? How many times does it change in one step?"))

ST = [("Бичлэгийг эхний өдөр $120$ хүн үзэв. Өдөр бүр үзэгчдийн тоо $3$ дахин нэмэгдэнэ.", "On the first day $120$ people watched a video. The number of viewers is multiplied by $3$ every day.", 120, Q(3)),
      ("Саванд $640$ г давс байв. Угаах бүрд давсны хагас нь үлдэнэ.", "A tank held $640$ g of salt. After every rinse half of the salt is left.", 640, Q(1, 2)),
      ("Ойд $50$ буга байв. Арван жил тутамд тоо нь хоёр дахин нэмэгдэнэ.", "A forest had $50$ deer. Their number doubles every ten years.", 50, Q(2))]


@C.kind("stripped-drill", 1, [0, 1, 2])
def _(i):
    m, n, a, b = ST[i]
    t = lambda p, q: f"$a = {rat(p)},\\ b = {rat(q)}$"
    return P(f"{m} $y = a \\cdot b^x$ загварын $a$ ба $b$-г бичээрэй. $x$ нь алхмын тоо.", f"{n} Write $a$ and $b$ for the model $y = a \\cdot b^x$, where $x$ counts the steps.",
             t(a, b), [(t(b, a), "swap-a-b"), (t(a, 1 / b), "upside-down"), (t(a * b, b), "one-step-off", ("$a$ бол $x = 0$ үеийн утга.", "$a$ is the value at $x = 0$.")), (t(a, b + 1), "arith", ("Үржүүлэгч нь өгүүлбэрт шууд өгөгдсөн.", "The factor is given in the story."))],
             (f"Эхний утга ${a}$, алхам бүрийн үржүүлэгч ${rat(b)}$.", f"The start is ${a}$ and the factor for each step is ${rat(b)}$."),
             ("Аль тоо нэг л удаа, аль нь давтан хэрэглэгдэх вэ?", "Which number is used once and which again and again?"), [f"Eq({a}*{S(b)}**0, {a})", f"Eq({a}*{S(b)}**2/({a}*{S(b)}), {S(b)})"])


@C.kind("stripped-drill", 2, [Q(1, 2), 3, Q(3, 4)])
def _(b):
    b = Q(b)
    r = 1 / b
    e = f"y = {ba(b)}^{{-x}}"
    w = lambda c: f"$y = {ba(c)}^x$"
    return P(f"${e}$ функцийг $y = b^x$ хэлбэрт бичээрэй. $b$ эерэг тоо.", f"Write ${e}$ in the form $y = b^x$ with a positive number $b$.",
             w(r), [(w(b), "upside-down", ("Хасах тэмдэг суурийг урвуу болгоно.", "The minus sign turns the base upside down.")), (f"$y = -{ba(b)}^x$", "upside-down", ("Илтгэгчийн хасах тэмдэг утгыг сөрөг болгодоггүй.", "A minus sign in the exponent does not make the value negative.")), (f"$y = (-{rat(b)})^x$" if b.q == 1 else f"$y = \\left(-{rat(b)}\\right)^x$", "upside-down", ("Суурийн тэмдэг биш, урвуу тоо хэрэгтэй.", "It is the reciprocal of the base that is needed, not its opposite."))],
             (f"${ba(b)}^{{-x}} = \\left({ba(b)}^{{-1}}\\right)^x = {ba(r)}^x$.",) * 2, ("$b^{-1}$ нь $b$-гийн урвуу тоо.", "$b^{-1}$ is the reciprocal of $b$."), [f"Eq({S(b)}**(-2), {S(r)}**2)", f"Eq({S(b)}*{S(r)}, 1)"])


STEP = [("Бактерийн тоо $20$ минут тутамд хоёр дахин нэмэгддэг. $2$ цагт хэдэн удаа хоёр дахин нэмэгдэх вэ?", "The number of bacteria doubles every $20$ minutes. How many times does it double in $2$ hours?", 20, 120, ["$40$", "$10$"]),
        ("Бодисын хэмжээ $5$ хоног тутамд хоёр дахин багасдаг. $30$ хоногт хэдэн удаа хоёр дахин багасах вэ?", "The amount of a substance halves every $5$ days. How many times does it halve in $30$ days?", 5, 30, ["$150$", "$25$"]),
        ("Хотын хүн ам $15$ жил тутамд хоёр дахин нэмэгддэг. $60$ жилд хэдэн удаа хоёр дахин нэмэгдэх вэ?", "The population of a town doubles every $15$ years. How many times does it double in $60$ years?", 15, 60, ["$45$", "$900$"])]


@C.kind("stripped-drill", 1, [0, 1, 2])
def _(i):
    m, n, h, t, w = STEP[i]
    k = t // h
    return P(m, n, f"${k}$", [(w[0], "arith", ("Нийт хугацааг нэг алхмын хугацаанд хуваана.", "Divide the whole time by the time of one step.")), (w[1], "arith", ("Нэгжийг нь шалгаад хуваах үйлдэл хийгээрэй.", "Check the units, then divide.") if i == 0 else ("Хоёр хугацааг хасах биш, хуваана.", "Divide the two times, do not subtract them.") if i == 1 else ("Хоёр хугацааг үржүүлэх биш, хуваана.", "Divide the two times, do not multiply them.")), (f"${2**k}$", "count-as-time", ("Энэ нь хэд дахин өөрчлөгдөхийг заана. Хэдэн удаа гэж асуусан.", "That is the total factor. The question asks how many times it happens.")), (f"${k+1}$", "one-step-off")],
             (f"${t} \\div {h} = {k}$.",) * 2, ("Нэгжийг ижил болгоод хуваагаарай.", "Use the same units and divide.") if i == 0 else ("Нийт хугацааг нэг алхмын хугацаанд хуваагаарай.", "Divide the whole time by the time of one step."), [f"Eq(Rational({t},{h}), {k})"])


@C.kind("stripped-drill", 2, [(2, 5), (3, 4), (Q(1, 2), 3)])
def _(b, n):
    b = Q(b)
    v = b ** n
    sm = f"$b = {rat(b)}$"
    return P(f"Илтгэгч функцийн нэг алхмын үржүүлэгч {sm}. ${n}$ алхмын нийт үржүүлэгчийг олоорой.", f"An exponential function has the factor {sm} for each step. Find the total factor for ${n}$ steps.",
             f"${rat(v)}$", [(f"${rat(b*n)}$", "times-exponent"), (f"${rat(b**(n-1))}$", "one-step-off"), (f"${rat(b**(n+1))}$", "one-step-off"), (f"${rat(b+n)}$", "linear")],
             (f"${ba(b)}^{n} = {rat(v)}$.",) * 2, (f"Үржүүлэгчийг ${n}$ удаа авч үржүүлнэ.", f"Multiply ${n}$ of the factors together."), [f"Eq({S(b)}**{n}, {S(v)})"])


@C.kind("figure", 3, [((0, 2, 4), 3, 2), ((0, 2, 4), 5, 3), ((0, 3, 6), 192, Q(1, 2))])
def _(xs, a, b):
    ys = [a * Q(b) ** x for x in xs]
    k = xs[1]
    r = Q(b) ** k
    return P(f"Хүснэгт $y = a \\cdot b^x$ функцийг өгчээ. $b > 0$ бол $b$-г олоорой.{tab(xs, ys)}", f"The table shows a function $y = a \\cdot b^x$ with $b > 0$. Find $b$.{tab(xs, ys)}",
             f"${rat(b)}$", [(f"${rat(r)}$", "whole-gap"), (f"${rat(r/k)}$" if r / k != b else f"${rat(ys[1]-ys[0])}$", "divided-gap" if r / k != b else "difference"), (f"${rat(1/Q(b))}$", "upside-down"), (f"${a}$", "swap-a-b")],
             (f"$x$ нь {W(k, 'ins')} өсөхөд $y$ нь {W(r, 'ins') if r.q == 1 else f'${rat(r)}$-ээр'} үржигдэнэ: $b^{k} = {rat(r)}$, $b = {rat(b)}$.", f"When $x$ goes up by ${k}$, $y$ is multiplied by ${rat(r)}$: $b^{k} = {rat(r)}$, so $b = {rat(b)}$."),
             ("$x$ хэдээр өсөж байгааг анзаараарай.", "Notice how much $x$ goes up by."), [f"Eq({S(b)}**{k}, {S(r)})", f"Eq(Rational({ys[2]},{ys[1]}), {S(r)})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Илтгэгч ба шугаман", "Exponential against linear"),
         ("Нэг нь нэмнэ, нөгөө нь үржүүлнэ.", "One adds, the other multiplies."),
         ("Илтгэгч ба шугаман өсөлтийг ялгах, жиших.", "Tell exponential growth from linear and compare the two."),
         ("Ялгавар тогтмол бол шугаман, харьцаа тогтмол бол илтгэгч.", "A constant difference means linear, a constant ratio means exponential."))
KD = {"e": ("Илтгэгч", "exponential"), "l": ("Шугаман", "linear"), "n": ("Аль нь ч биш", "neither")}


@D.kind("figure", 1, [((9, 18, 36, 72), "e"), ((9, 18, 27, 36), "l"), ((4, 8, 6, 12), "n")])
def _(ys, k):
    o = [KD[j] for j in KD if j != k]
    r = {"e": ("Харьцаа бүр $2$. Ялгавар тогтмол биш.", "Every ratio is $2$. The differences are not constant."), "l": ("Ялгавар бүр $9$. Харьцаа тогтмол биш.", "Every difference is $9$. The ratios are not constant."), "n": ("Ялгавар нь $4$, $-2$, $6$. Харьцаа ч тогтмол биш.", "The differences are $4$, $-2$, $6$. The ratios are not constant either.")}[k]
    w = [(t, "wrong-kind") for t in o] + [(("Хоёул зэрэг", "both at once"), "wrong-kind", ("Энэ хүснэгтэд ялгавар, харьцаа хоёрын ядаж нэг нь тогтмол биш.", "The difference and the ratio are not both constant."))]
    return P(f"Хүснэгтийн хамаарал шугаман, илтгэгч, аль нь ч биш гурвын аль нь вэ?{tab([0, 1, 2, 3], ys)}", f"Is the relation in the table linear, exponential or neither?{tab([0, 1, 2, 3], ys)}", KD[k], w, r,
             ("Дараалсан утгуудын ялгавар ба харьцааг олоорой.", "Find the differences and the ratios of neighbouring values."),
             {"e": ["Eq(Rational(18,9), 2)", "Eq(Rational(36,18), 2)", "Eq(Rational(72,36), 2)"], "l": ["Eq(18-9, 9)", "Eq(27-18, 9)", "Eq(36-27, 9)"], "n": ["Ne(8-4, 6-8)", "Ne(Rational(8,4), Rational(6,8))"]}[k])


@D.kind("figure", 2, [(2, 2, 0, 1, 2), (2, 1, 1, 0, 1), (3, 2, 1, 0, 1)])
def _(b, m, n, p, q):
    t = lambda *z: ", ".join(f"${pt(*i)}$" for i in z)
    y1, y2 = b ** p, b ** q
    return P(f"$y = {b}^x$ функцийн график ба шулуун аль цэгүүдэд огтлолцож байна вэ? Хоёр цэгийг хоёуланг нь бичээрэй.", f"At which points do the graph of $y = {b}^x$ and the line meet? Write both points.",
             t((p, y1), (q, y2)), [(t((y1, p), (y2, q)), "swap-a-b", ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped.")), (t((p, y1)), "one-step-off", ("Энэ нь зөвхөн нэг цэг.", "That is only one of the points.")), (t((q, y2)), "one-step-off", ("Энэ нь зөвхөн нэг цэг.", "That is only one of the points."))],
             (f"$x = {p}$ үед хоёулаа $y = {y1}$, $x = {q}$ үед хоёулаа $y = {y2}$.", f"When $x = {p}$ both give $y = {y1}$, and when $x = {q}$ both give $y = {y2}$."),
             ("Торны огтлолцол дээр хоёр график хамт дайрах цэгийг хайгаарай.", "Look for the grid corners that lie on both graphs."), [f"Eq({b}**{p}, {m}*{p}+{n})", f"Eq({b}**{q}, {m}*{q}+{n})"], fig=eg(g(1, b), y=(-2, 6), lines=[(m, n)]))


@D.kind("compare", 2, [(2, 8, 6), (2, 15, 7), (3, 20, 4)])
def _(b, m, x):
    return P(f"$x$ натурал тоо. ${b}^x > {m}x$ байх хамгийн бага $x$-ийг олоорой.", f"$x$ is a positive whole number. Find the smallest $x$ for which ${b}^x > {m}x$.",
             f"${x}$", [(f"${x-1}$", "too-few"), (f"${x+1}$", "too-many"), (f"${m}$", "arith", ("Энэ нь шулууны коэффициент.", "That is the coefficient of the line.")), (f"${x-2}$", "too-few")],
             (f"$x = {x-1}$: ${b**(x-1)} < {m*(x-1)}$. $x = {x}$: ${b**x} > {m*x}$.",) * 2, ("Бүхэл утгуудыг дарааллаар нь туршаад хүснэгт зохиогоорой.", "Try whole numbers in turn and make a table."), [f"{b}**{x} > {m}*{x}", *[f"{b}**{i} <= {m}*{i}" for i in range(1, x)]])


@D.kind("modelling", 3, [(8000, 1000, 5), (10000, 1000, 7), (5000, 500, 6)])
def _(a, s, n):
    X, Y = a * n, s * (2 ** n - 1)
    d = abs(X - Y)
    f = X > Y
    N = lambda q: ("нэгдүгээр санал", "the first offer") if q else ("хоёрдугаар санал", "the second offer")
    t = lambda v, q: (f"{T(v)[0]}, {N(q)[0]}", f"{T(v)[1]}, {N(q)[1]}")
    return P(f"Нэгдүгээр санал: өдөр бүр {T(a)[0]}. Хоёрдугаар санал: эхний өдөр {T(s)[0]}, дараа нь өдөр бүр өмнөх өдрийнхөөс хоёр дахин их. ${n}$ өдрийн нийт цалингаар аль санал хэдэн төгрөгөөр илүү вэ?",
             f"First offer: {T(a)[1]} every day. Second offer: {T(s)[1]} on the first day, then twice the previous day's pay each day. Over ${n}$ days in total, which offer pays more, and by how much?",
             t(d, f), [(t(d, not f), "wrong-kind", ("Нийлбэрүүдийг зөв олсон ч буруу жишжээ.", "The totals are right but compared the wrong way.")), (t(abs(a - s * 2 ** (n - 1)), s * 2 ** (n - 1) < a), "only-change", ("Энэ нь зөвхөн сүүлийн өдрийн цалингийн ялгаа.", "That compares only the last day.")), (t(a - s, True), "one-step-off", ("Энэ нь зөвхөн эхний өдрийн ялгаа.", "That compares only the first day.")), (t(abs(X - s * n * 2), X > s * n * 2), "linear")],
             (f"Нэгдүгээр: ${n} \\cdot {big(a)} = {big(X)}$. Хоёрдугаар: ${' + '.join(big(s*2**i) for i in range(n))} = {big(Y)}$. Ялгавар ${big(d)}$.", f"First: ${n} \\cdot {big(a)} = {big(X)}$. Second: ${' + '.join(big(s*2**i) for i in range(n))} = {big(Y)}$. The difference is ${big(d)}$."),
             ("Өдөр бүрийн цалинг бичээд нэмээрэй.", "Write each day's pay and add."), [f"Eq({'+'.join(str(s*2**i) for i in range(n))}, {Y})", f"Eq(Abs({a}*{n} - {Y}), {d})"])


@D.kind("multi-step", 3, [(3, 6, 4), (2, 6, 3), (5, 10, 3)])
def _(a, c, x):
    d, r = c - a, c // a
    L, E_ = a + d * x, a * r ** x
    return P(f"Шугаман функц ба илтгэгч функц хоёулаа ${pt(0, a)}$ ба ${pt(1, c)}$ цэгийг дайрна. $x = {x}$ үед илтгэгч функцийн утга шугаманыхаас хэдээр их вэ?", f"A linear function and an exponential function both pass through ${pt(0, a)}$ and ${pt(1, c)}$. At $x = {x}$, by how much is the exponential value greater?",
             f"${E_-L}$", [(f"${E_}$", "only-change", ("Энэ нь зөвхөн илтгэгч функцийн утга.", "That is only the exponential value.")), ("$0$", "wrong-kind", ("Хоёр функц эхний хоёр цэгт л таарна.", "The two agree only at the first two points.")), (f"${a*r**(x-1) - L if a*r**(x-1) - L > 0 else a*r**(x+1) - L}$", "one-step-off"), (f"${E_+L}$", "arith", ("Хасахын оронд нэмжээ.", "Added instead of subtracting."))],
             (f"Шугаман: ${a} + {d} \\cdot {x} = {L}$. Илтгэгч: ${a} \\cdot {r}^{x} = {E_}$. ${E_} - {L} = {E_-L}$.", f"Linear: ${a} + {d} \\cdot {x} = {L}$. Exponential: ${a} \\cdot {r}^{x} = {E_}$. ${E_} - {L} = {E_-L}$."),
             ("Нэг нь ялгавраар, нөгөө нь харьцаагаар үргэлжилнэ.", "One continues by the difference, the other by the ratio."), [f"Eq({a}*Rational({c},{a})**{x} - ({a} + ({c}-{a})*{x}), {E_-L})"])


@D.kind("reverse", 3, [(2, 6), (3, 3), (2, 8)])
def _(b, n):
    d = b ** (n + 1) - b ** n
    return P(f"$f(x) = {b}^x$. $x$-ийн утга $n$-ээс $n + 1$ болж өсөхөд функцийн утга ${d}$ нэгжээр өсөв. $n$-ийг олоорой.", f"$f(x) = {b}^x$. When $x$ goes up from $n$ to $n + 1$, the value goes up by ${d}$. Find $n$.",
             f"${n}$", [(f"${n+1}$", "one-step-off"), (f"${n-1}$", "one-step-off"), (f"${d//b}$", "times-exponent", ("Суурьт хуваахгүй, зэрэг болгож бичнэ.", "Do not divide by the base. Write it as a power.")), (f"${d}$", "linear", ("Илтгэгч функц алхам бүрд өөр хэмжээгээр өснө.", "An exponential function grows by a different amount at each step."))],
             (f"${b}^{{n+1}} - {b}^n = {b}^n({b} - 1) = {d}$, ${b}^n = {b**n}$, $n = {n}$.",) * 2, (f"${b}^{{n+1}} = {b} \\cdot {b}^n$.",) * 2, [f"Eq({b}**({n}+1) - {b}**{n}, {d})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Нийлмэл хүү", "Compound interest"),
         ("Хүү өмнөх хүүгээ оролцуулсан бүх үлдэгдлээс бодогдоно. Тооны машин ашиглаж болно.", "Interest is worked out on the whole balance, earlier interest included. A calculator may be used."),
         ("$A = P(1 + r)^t$ томьёогоор эцсийн дүн, эхний дүн, хүүг олох.", "Use $A = P(1 + r)^t$ to find the final amount, the first amount or the rate."),
         ("Үлдэгдэл жил бүр $1 + r$ үржүүлэгчээр өснө. Энгийн хүү жил бүр ижил дүн нэмнэ.", "The balance is multiplied by $1 + r$ every year. Simple interest adds the same amount every year."))


@E.kind("modelling", 1, [(1000000, 10, 2), (500000, 20, 2), (2000000, 10, 3)])
def _(p, r, t):
    b = 1 + Q(r, 100)
    v = p * b ** t
    return P(f"Банкинд {T(p)[0]}ийг жилийн ${r}\\%$-ийн нийлмэл хүүтэй хадгалуулав. ${t}$ жилийн дараа нийт хэдэн төгрөг болох вэ?", f"{T(p)[1]} is put in a bank at ${r}\\%$ compound interest a year. What is the total after ${t}$ years?",
             T(v), [(T(p * (1 + t * Q(r, 100))), "simple"), (T(v - p), "only-change", ("Энэ нь зөвхөн хүү. Үндсэн дүнг нэмнэ.", "That is only the interest. Add the first amount.")), (T(p * b), "one-step-off"), (T(p * b ** (t + 1)), "one-step-off")],
             (f"${big(p)} \\cdot {nd(b)}^{t} = {big(v)}$.",) * 2, ("Жилийн үржүүлэгчийг олоорой.", "Find the yearly factor."), [f"Eq({p}*(1+Rational({r},100))**{t}, {v})"])


@E.kind("figure", 2, [(100000, 10), (200000, 20), (400000, 5)])
def _(p, r):
    b = 1 + Q(r, 100)
    i = [p * b ** k * Q(r, 100) for k in range(3)]
    s = [p * b ** k for k in range(3)]
    M = lambda v: f"${big(v)}$"
    h = lambda *z: table(z, [["$1$", M(s[0]), M(i[0])], ["$2$", M(s[1]), M(i[1])], ["$3$", M(s[2]), "$p$"]])
    return P(f"Хүснэгтэд жил бүрийн эхний үлдэгдэл ба тэр жилийн хүүг төгрөгөөр өгчээ. Нийлмэл хүүтэй бол $p$-г олоорой.{h('Жил', 'Эхний үлдэгдэл', 'Хүү')}", f"The table gives, in tugriks, the balance at the start of each year and the interest for that year. The interest is compound. Find $p$.{h('Year', 'Start balance', 'Interest')}",
             T(i[2]), [(T(i[0]), "simple", ("Нийлмэл хүү жил бүр ижил байдаггүй.", "Compound interest is not the same every year.")), (T(2 * i[1] - i[0]), "linear", ("Хүү тогтмол хэмжээгээр биш, тогтмол үржүүлэгчээр өснө.", "The interest does not grow by a fixed amount but by a fixed factor.")), (T(i[1]), "one-step-off"), (T(s[2] + i[2]), "only-change", ("Энэ нь жилийн эцсийн үлдэгдэл.", "That is the balance at the end of the year."))],
             (f"Хүүгийн хувь ${F(big(i[0]), big(s[0]))} = {r}\\%$. $p = {big(s[2])} \\cdot {nd(Q(r, 100))} = {big(i[2])}$.", f"The rate is ${F(big(i[0]), big(s[0]))} = {r}\\%$. $p = {big(s[2])} \\cdot {nd(Q(r, 100))} = {big(i[2])}$."),
             ("Эхний мөрөөс хүүгийн хувийг олоорой.", "Find the rate from the first row."), [f"Eq({s[2]}*Rational({i[0]},{s[0]}), {i[2]})", f"Eq({s[1]}+{i[1]}, {s[2]})"])


@E.kind("compare", 2, [(1000000, 10, 3), (500000, 20, 2), (1000000, 20, 3)])
def _(p, r, t):
    b = 1 + Q(r, 100)
    c, s = p * b ** t, p * (1 + t * Q(r, 100))
    return P(f"{T(p)[0]}ийг ${t}$ жил хадгалуулна. Жилийн ${r}\\%$-ийн нийлмэл хүү нь ${r}\\%$-ийн энгийн хүүгээс хэдэн төгрөгөөр илүү өгөх вэ?", f"{T(p)[1]} is saved for ${t}$ years. How much more does ${r}\\%$ compound interest a year give than ${r}\\%$ simple interest?",
             T(c - s), [(T(c - p), "only-change", ("Энэ нь нийлмэл хүүгийн нийт дүн.", "That is all the compound interest.")), (T(s - p), "simple", ("Энэ нь энгийн хүүгийн нийт дүн.", "That is all the simple interest.")), (T(p * Q(r, 100) ** 2 * (1 if t == 3 else Q(1, 2))), "one-step-off", ("Хүүгийн хүүг бүрэн тооцоогүй байна.", "Not all of the interest on interest was counted.")), (T(p * Q(r, 100)), "one-step-off", ("Энэ нь нэг жилийн хүү.", "That is one year's interest."))],
             (f"Нийлмэл: ${big(c)}$. Энгийн: ${big(s)}$. Ялгавар ${big(c-s)}$.", f"Compound: ${big(c)}$. Simple: ${big(s)}$. The difference is ${big(c-s)}$."),
             ("Хоёр эцсийн дүнг олоод хасаарай.", "Find both final amounts and subtract."), [f"Eq({p}*(1+Rational({r},100))**{t} - {p}*(1+{t}*Rational({r},100)), {c-s})"])


@E.kind("reverse", 3, [(400000, 10), (500000, 20), (800000, 25)])
def _(p, r):
    b = 1 + Q(r, 100)
    v = p * b * b
    q = b * b - 1
    return P(f"{T(p)[0]} нийлмэл хүүгээр $2$ жилийн дараа {T(v)[0]} болжээ. Жилийн хүү хэдэн хувь байсан бэ?", f"With compound interest {T(p)[1]} grew to {T(v)[1]} in $2$ years. What was the yearly rate, as a percent?",
             f"${pc(r)}$", [(f"${pc(q*50)}$", "simple", ("Хоёр жилийн өсөлтийг хоёр хуваажээ. Энэ нь энгийн хүү болно.", "The two-year growth was split in half. That is simple interest.")), (f"${pc(q*100)}$", "whole-gap", ("Энэ нь хоёр жилийн нийт өсөлт.", "That is the growth over both years.")), (f"${pc(100*b)}$", "only-change", ("Энэ нь үржүүлэгч. Нэмэгдсэн хувийг олно.", "That is the factor. Find the increase.")), (f"${pc(Q(r, 10))}$", "percent-place")],
             (f"$(1 + r)^2 = {F(big(v), big(p))} = {nd(b*b)}$, $1 + r = {nd(b)}$, $r = {pc(r)}$.",) * 2, ("Хоёр жилийн нийт үржүүлэгчийг олоод язгуур аваарай.", "Find the factor for both years and take the square root."), [f"Eq({p}*(1+Rational({r},100))**2, {v})"])


@E.kind("reverse", 3, [(500000, 10, 2), (800000, 20, 2), (1000000, 10, 3)])
def _(p, r, t):
    b = 1 + Q(r, 100)
    v = p * b ** t
    k = p * b
    return P(f"Жилийн ${r}\\%$-ийн нийлмэл хүүтэй хадгаламж ${t}$ жилийн дараа {T(v)[0]} болжээ. Анх хэдэн төгрөг хадгалуулсан бэ?", f"Savings at ${r}\\%$ compound interest a year grew to {T(v)[1]} in ${t}$ years. How much was put in at the start?",
             T(p), [(T(int(v * (1 - Q(r, 100)) ** t)), "added-percents", ("Өссөн дүнгээс хувь хасвал анхны дүн гарахгүй. Үржүүлэгчид хуваана.", "Taking the percent off the final amount does not undo the growth. Divide by the factor.")), (T(k), "one-step-off"), (T(v - p), "only-change", ("Энэ нь зөвхөн хүү.", "That is only the interest.")), (T(int(v * (1 - t * Q(r, 100)))), "added-percents")],
             (f"$P \\cdot {nd(b)}^{t} = {big(v)}$, $P = {big(v)} \\div {nd(b**t)} = {big(p)}$.",) * 2, ("Үржүүлэхийн эсрэг үйлдэл юу вэ?", "What undoes multiplication?"), [f"Eq({p}*(1+Rational({r},100))**{t}, {v})"])


@E.kind("find-the-mistake", 2, [(10, 3), (30, 2), (20, 3)])
def _(r, t):
    b = 1 + Q(r, 100)
    v = 100 * (b ** t - 1)
    return P(f"Зээлийн нийлмэл хүү жилийн ${r}\\%$. Оюун «${t}$ жилд өр ${r*t}\\%$ өснө» гэжээ. Үнэндээ хэдэн хувиар өсөх вэ?", f"A loan has ${r}\\%$ compound interest a year. Oyun says, “In ${t}$ years the debt grows by ${r*t}\\%$.” By what percent does it really grow?",
             f"${pc(v)}$", [(f"${pc(100*b**t)}$", "only-change", ("Энэ нь нийт дүн анхныхаа хэдэн хувь болохыг заана. $100\\%$-ийг хасна.", "That is the whole amount as a percent of the first. Subtract $100\\%$.")), (f"${pc(100*(b**(t-1)-1))}$" if t > 2 else f"${pc(r)}$", "one-step-off"), (f"${pc(100*(b**(t+1)-1))}$", "one-step-off")],
             (f"${nd(b)}^{t} = {nd(b**t)}$, өсөлт нь ${pc(v)}$.", f"${nd(b)}^{t} = {nd(b**t)}$, a growth of ${pc(v)}$."),
             (f"${t}$ жилийн нийт үржүүлэгчийг олоорой.", f"Find the total factor for ${t}$ years."), [f"Eq(100*((1+Rational({r},100))**{t} - 1), {S(v)})", f"Ne({S(v)}, {r*t})"])


@E.kind("reverse", 3, [(20, 4), (10, 8), (40, 3)])
def _(r, n):
    b = 1 + Q(r, 100)
    q = lambda k: f"{'=' if (100 * b ** k).q == 1 else '\\approx'} {nd(round(float(b ** k), 2))}"
    return P(f"Мөнгө жил бүр ${r}\\%$-ийн нийлмэл хүүгээр өснө. Хадгалсан дүн хэдэн бүтэн жилийн дараа анх удаа анхны дүнгээс хоёр дахинаас илүү их болох вэ? Тооны машинаар туршаарай.", f"Money grows at ${r}\\%$ compound interest a year. After how many full years is it first more than twice the starting amount? Try values on a calculator.",
             u(n, "жил", "years"), [(u(n - 1, "жил", "years"), "too-few"), (u(n + 1, "жил", "years"), "too-many"), (u(Q(100, r), "жил", "years"), "simple") if Q(100, r).q == 1 else (u(5, "жил", "years"), "too-many"), (u(n + 2, "жил", "years"), "too-many")],
             (f"${nd(b)}^{n-1} {q(n-1)}$, харин ${nd(b)}^{n} {q(n)}$. $2$-оос анх удаа их болох нь ${n}$ жилийн дараа.", f"${nd(b)}^{n-1} {q(n-1)}$ but ${nd(b)}^{n} {q(n)}$. It first passes $2$ after ${n}$ years."),
             ("Жилийн үржүүлэгчийн зэргүүдийг дараалан бодоорой.", "Work out the powers of the yearly factor in turn."), [f"{S(b)}**{n} > 2", f"{S(b)}**{n-1} < 2"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Хагас задрал", "Half-life"),
          ("Илтгэгч нь хэдэн удаа хагасалсныг тоолно.", "The exponent counts the halvings."),
          ("Хагас задралын хугацааг ашиглаж үлдсэн хэмжээ, өнгөрсөн хугацааг олох.", "Use a half-life to find what is left or how much time has passed."),
          ("Хагас задралын хугацаа $h$ бол $t$ хугацаанд $\\frac{t}{h}$ удаа хагасална.", "With half-life $h$, a time $t$ holds $\\frac{t}{h}$ halvings."))


@F_.kind("modelling", 1, [(480, 6, 18), (320, 4, 20), (96, 8, 32)])
def _(a, h, t):
    n = t // h
    v = Q(a, 2 ** n)
    return P(f"Эмийн хагас задралын хугацаа ${h}$ цаг. Биед ${a}$ мг эм орсон бол ${t}$ цагийн дараа хэдэн миллиграмм үлдэх вэ?", f"A medicine has a half-life of ${h}$ hours. If ${a}$ mg enters the body, how many milligrams are left after ${t}$ hours?",
             u(v, "мг", "mg"), [(u(Q(a, 2 * n), "мг", "mg"), "times-exponent", ("Хагаслах бүрд үлдсэнийг хоёр хуваана.", "Each halving divides what is left by two.")), (u(Q(a, 2), "мг", "mg"), "half-once"), (u(a - v, "мг", "mg"), "lost-for-kept", ("Энэ нь задарсан хэмжээ.", "That is the amount that has gone.")), (u(v * 2, "мг", "mg"), "one-step-off")],
             (f"${t} \\div {h} = {n}$ удаа хагасална. ${a} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{n} = {nd(v)}$ мг.", f"It halves ${t} \\div {h} = {n}$ times. ${a} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{n} = {nd(v)}$ mg."),
             ("Хэдэн удаа хагаслахыг эхлээд олоорой.", "First find how many times it halves."), [f"Eq({a}*Rational(1,2)**Rational({t},{h}), {S(v)})"])


@F_.kind("reverse", 2, [(96, 6, 5), (200, 25, 12), (160, 5, 3)])
def _(a, v, h):
    n = 0
    while Q(a, 2 ** n) != v:
        n += 1
    return P(f"Цацраг идэвхт бодисын хагас задралын хугацаа ${h}$ хоног. ${a}$ г бодис хэдэн хоногийн дараа ${v}$ г болох вэ?", f"A radioactive substance has a half-life of ${h}$ days. After how many days are ${v}$ g left from ${a}$ g?",
             u(n * h, "хоног", "days"), [(u(n, "хоног", "days"), "count-as-time"), (u((n + 1) * h, "хоног", "days"), "one-step-off"), (u((n - 1) * h, "хоног", "days"), "one-step-off"), (u(Q(a, v) * h, "хоног", "days"), "times-exponent", ("Хэд дахин багассаныг биш, хэдэн удаа хагасалсныг үржүүлнэ.", "Multiply by the number of halvings, not by the total factor."))],
             (f"${' \\to '.join(nd(Q(a, 2**i)) for i in range(n+1))}$: ${n}$ удаа хагасална. ${n} \\cdot {h} = {n*h}$ хоног.", f"${' \\to '.join(nd(Q(a, 2**i)) for i in range(n+1))}$: ${n}$ halvings. ${n} \\cdot {h} = {n*h}$ days."),
             ("Хагаслах үйлдлийг дараалан бичээд тоолоорой.", "Write the halvings one after another and count them."), [f"Eq({a}*Rational(1,2)**{n}, {v})", f"Eq({n}*{h}, {n*h})"])


@F_.kind("reverse", 3, [(320, 40, 12), (480, 30, 20), (200, 50, 14)])
def _(a, v, t):
    n = {2: 1, 4: 2, 8: 3, 16: 4}[a // v]
    h = Q(t, n)
    return P(f"Бодисын хэмжээ ${t}$ цагт ${a}$ мг байснаа ${v}$ мг болов. Хагас задралын хугацааг олоорой.", f"In ${t}$ hours the amount of a substance fell from ${a}$ mg to ${v}$ mg. Find its half-life.",
             u(h, "цаг", "hours"), [(u(Q(t, 2), "цаг", "hours"), "half-once", ("Өнгөрсөн хугацааг хоёр хуваажээ. Хагаслалтын тоонд хуваана.", "The time was divided by two. Divide it by the number of halvings.")) if n != 2 else (u(t, "цаг", "hours"), "half-once"), (u(n, "цаг", "hours"), "count-as-time"), (u(Q(t * v, a), "цаг", "hours"), "times-exponent", ("Хугацааг хэд дахин багассанд нь биш, хагаслалтын тоонд хуваана.", "Divide the time by the number of halvings, not by the total factor.")), (u(t * n, "цаг", "hours"), "upside-down", ("Хуваахын оронд үржүүлжээ.", "Multiplied instead of dividing."))],
             (f"${F(v, a)} = \\left(\\frac{{1}}{{2}}\\right)^{n}$ тул ${n}$ удаа хагасалсан. ${t} \\div {n} = {h}$ цаг.", f"${F(v, a)} = \\left(\\frac{{1}}{{2}}\\right)^{n}$, so it halved ${n}$ times. ${t} \\div {n} = {h}$ hours."),
             ("Хэдэн удаа хагасалсан бэ?", "How many times did it halve?"), [f"Eq({a}*Rational(1,2)**({t}/{S(h)}), {v})"])


@F_.kind("figure", 2, [(80, 3, 9, 100, 20), (60, 2, 6, 80, 10), (40, 4, 8, 50, 10)])
def _(a, h, T_, top, st):
    fg = tuple(plane(x=(0, T_), y=(0, top), data=True, yStep=st, xLabel=("Хугацаа, цаг", "Time, hours")[i], yLabel=("Хэмжээ, мг", "Amount, mg")[i], paths=curve(g(a, 0.5 ** (1 / h)), (0, T_), (0, top)), points=[(0, a)]) for i in (0, 1))
    return P("Биед байгаа эмийн хэмжээг графикаар харуулав. Эмийн хагас задралын хугацааг олоорой.", "The graph shows how much medicine is in the body. Find its half-life.",
             u(h, "цаг", "hours"), [(u(2 * h, "цаг", "hours"), "one-step-off", ("Энэ хугацаанд дөрөвний нэг нь үлдэнэ.", "By then only a quarter is left.")), (u(Q(a, 2), "цаг", "hours"), "count-as-time", ("Энэ нь үлдсэн хэмжээ, хугацаа биш.", "That is the amount left, not the time.")), (u(T_, "цаг", "hours"), "arith", ("Энэ нь графикийн төгсгөл.", "That is only where the picture ends.") if T_ != 2 * h else WHY["arith"]), (u(Q(h, 2), "цаг", "hours"), "upside-down", ("Энэ үед хагасаас илүү нь үлдсэн байна.", "At that time more than half is left."))],
             (f"Эхний хэмжээ ${a}$ мг. Түүний хагас ${a//2}$ мг нь $t = {h}$ үед байна.", f"The start is ${a}$ mg. Half of it, ${a//2}$ mg, is there at $t = {h}$."),
             ("Эхний хэмжээний хагасыг босоо тэнхлэгээс олоорой.", "Find half of the starting amount on the vertical axis."), [f"Eq({a}*Rational(1,2)**({h}/{h}), {a//2})", f"Eq({a}*Rational(1,2)**(2*{h}/{h}), Rational({a},4))"], fig=fg)


@F_.kind("reverse", 3, [(5, 4, 12), (12, 6, 12), (3, 5, 20)])
def _(v, h, t):
    n = t // h
    a = v * 2 ** n
    return P(f"Эмийн хагас задралын хугацаа ${h}$ цаг. Одоо биед ${v}$ мг эм байна. ${t}$ цагийн өмнө хэдэн миллиграмм байсан бэ?", f"A medicine has a half-life of ${h}$ hours. There are ${v}$ mg in the body now. How many milligrams were there ${t}$ hours ago?",
             u(a, "мг", "mg"), [(u(Q(v, 2 ** n), "мг", "mg"), "upside-down", ("Өмнө нь илүү их байсан. Буцаж явахдаа хоёр дахин ихэсгэнэ.", "There was more before. Going back in time doubles it.")), (u(v * 2 * n, "мг", "mg"), "times-exponent") if n != 2 else (u(v * 2, "мг", "mg"), "half-once", ("Нэг алхам л ухарчээ.", "That goes back only one step.")), (u(v * 2 ** (n + 1), "мг", "mg"), "one-step-off"), (u(v * 2 ** (n - 1), "мг", "mg"), "one-step-off")],
             (f"${n}$ удаа хагасалсан тул буцаагаад ${n}$ удаа хоёр дахин ихэсгэнэ: ${v} \\cdot 2^{n} = {a}$.", f"It halved ${n}$ times, so double back ${n}$ times: ${v} \\cdot 2^{n} = {a}$."),
             ("Цаг хугацаагаар ухрахад хагаслахын эсрэг үйлдэл хийнэ.", "Going back in time undoes the halving."), [f"Eq({a}*Rational(1,2)**Rational({t},{h}), {v})"])


@F_.kind("compare", 3, [(10, 4), (5, 5), (1, 7)])
def _(p, n):
    q = lambda k: pc(Q(100, 2 ** k))
    return P(f"Бодисыг дахин дахин хагаслахад анхны хэмжээний ${p}\\%$-иас бага нь үлдэхийн тулд хамгийн цөөндөө хэдэн удаа хагаслах вэ?", f"A substance is halved again and again. What is the smallest number of halvings after which less than ${p}\\%$ of it is left?",
             f"${n}$", [(f"${n-1}$", "too-few"), (f"${n+1}$", "too-many"), (f"${rat(Q(100, p)/2)}$" if Q(50, p) != n else "$2$", "times-exponent", ("Үлдсэн хэсгийг алхам бүрд дахин бодоорой.", "Work out what is left at every step.")), (f"${n+2}$", "too-many")],
             (f"${n-1}$ удаа: ${q(n-1)}$. ${n}$ удаа: ${q(n)}$.", f"After ${n-1}$: ${q(n-1)}$. After ${n}$: ${q(n)}$."),
             ("$100\\%$-иас эхлээд хагаслаад яваарай.", "Start at $100\\%$ and keep halving."), [f"100*Rational(1,2)**{n} < {p}", f"100*Rational(1,2)**{n-1} >= {p}"])


@F_.kind("multi-step", 4, [(80, 6, 3), (160, 8, 4), (40, 12, 3)])
def _(d, h, n):
    ps = [Q(d, 2 ** i) for i in range(n)]
    v = sum(ps)
    o = {3: ("гурав дахь", "third"), 4: ("дөрөв дэх", "fourth")}[n]
    return P(f"Өвчтөн ${h}$ цаг тутамд ${d}$ мг эм уудаг. Эмийн хагас задралын хугацаа мөн ${h}$ цаг. {o[0].capitalize()} тунг уусны дараа тэр даруй биед хэдэн миллиграмм эм байх вэ?", f"A patient takes ${d}$ mg of a medicine every ${h}$ hours. Its half-life is also ${h}$ hours. How many milligrams are in the body right after the {o[1]} dose?",
             u(v, "мг", "mg"), [(u(n * d, "мг", "mg"), "linear", ("Өмнөх тунгууд энэ хооронд багассаныг тооцоогүй байна.", "The earlier doses have been shrinking meanwhile.")), (u(v - d, "мг", "mg"), "one-step-off", ("Сүүлийн тунг нэмээгүй байна.", "The last dose was not added.")), (u(ps[-1], "мг", "mg"), "only-change", ("Энэ нь зөвхөн эхний тунгаас үлдсэн хэмжээ.", "That is only what is left of the first dose.")), (u(v + ps[-1] / 2, "мг", "mg"), "one-step-off")],
             (f"Сүүлийн тунгаас эхлэн үлдсэн нь ${' + '.join(nd(x) for x in ps)} = {nd(v)}$ мг.", f"From the latest dose back, what is left is ${' + '.join(nd(x) for x in ps)} = {nd(v)}$ mg."),
             ("Тун бүр хэдэн удаа хагасалсныг тус тусад нь бодоорой.", "Work out separately how many times each dose has halved."), [f"Eq({'+'.join(S(x) for x in ps)}, {S(v)})"])


# ---------------------------------------------------------------- G
G_ = Part("G", 2, ("Загвар зохиох", "Building models"),
          ("Эхний утга ба үржүүлэгчийг олоод $y = a \\cdot b^x$ бичнэ.", "Find the start and the factor, then write $y = a \\cdot b^x$."),
          ("Өгүүлбэр, хүснэгт, график, хоёр цэгээс илтгэгч загвар зохиож таамаглал хийх.", "Build an exponential model from a story, a table, a graph or two points, and predict with it."),
          ("$k$ алхмын зайтай хоёр утгын харьцаа $b^k$.", "The ratio of two values $k$ steps apart is $b^k$."))

RU = [("Цуурхлыг $5$ хүн эхлүүлэв. Мэдэх хүний тоо цаг бүр гурав дахин нэмэгдэнэ. $x$ цагийн дараах хүний тоо $y$-ийг олох тэгшитгэл бичээрэй.", "A rumour starts with $5$ people. The number who know it triples every hour. Write an equation for the number $y$ after $x$ hours.", 5, Q(3)),
      ("$2000$ хүнтэй сумын хүн ам жил бүр $4\\%$ өсдөг. $x$ жилийн дараах хүн ам $y$-ийг олох тэгшитгэл бичээрэй.", "A district of $2000$ people grows by $4\\%$ a year. Write an equation for the population $y$ after $x$ years.", 2000, "1.04"),
      ("Саванд $60$ литр ус байв. Ус минут бүр $15\\%$ багасна. $x$ минутын дараах усны хэмжээ $y$-ийг олох тэгшитгэл бичээрэй.", "A tank held $60$ litres of water. The amount falls by $15\\%$ every minute. Write an equation for the amount $y$ after $x$ minutes.", 60, "0.85")]


@G_.kind("modelling", 1, [0, 1, 2])
def _(i):
    m, n, a, b = RU[i]
    e = lambda c, d: f"$y = {c} \\cdot {d}^x$"
    c = Q(b)
    b = nd(c)
    w = [(e(b, a), "swap-a-b"), (e(a, nd(abs(c - 1))), "lost-for-kept" if c < 1 else "only-change", WHY["lost-for-kept"] if c < 1 else ("Үржүүлэгч нь анхны хэсгийг оролцуулна.", "The factor has to include the original part.")), (f"$y = {a} + {nd(abs(c-1)*a) if i else 3}x$" if c > 1 else f"$y = {a} - {nd((1-c)*a)}x$", "linear")]
    return P(m, n, e(a, b), w,
             (f"Эхний утга ${a}$, үржүүлэгч ${b}$.", f"The start is ${a}$ and the factor is ${b}$."), ("$x = 0$ ба $x = 1$ үеийн утгыг бодоорой.", "Think of the values at $x = 0$ and $x = 1$."), [f"Eq({a}*{S(c)}**1, {a} + {a}*({['2', 'Rational(4,100)', 'Rational(-15,100)'][i]}))"])


@G_.kind("figure", 2, [(2, 3, (1, 2, 3)), (5, 2, (2, 3, 4)), (64, Q(1, 2), (1, 2, 3))])
def _(a, b, xs):
    ys = [a * Q(b) ** x for x in xs]
    return P(f"Хүснэгтээс $y = a \\cdot b^x$ функцийн тэгшитгэлийг бичээрэй.{tab(xs, ys)}", f"Write the equation $y = a \\cdot b^x$ for this table.{tab(xs, ys)}",
             f"$y = {ex(a, b)}$", [(f"$y = {ex(ys[0], b)}$", "one-step-off", ("$a$ бол хүснэгтийн эхний тоо биш, $x = 0$ үеийн утга.", "$a$ is the value at $x = 0$, not the first number in the table.")), (f"$y = {ex(a, 1/Q(b))}$", "upside-down"), (f"$y = {ex(b, a)}$", "swap-a-b"), (f"$y = {ex(a, abs(ys[1]-ys[0]))}$", "difference")],
             (f"$b = {F(ys[1], ys[0])} = {rat(b)}$. $x = {xs[0]}$ үед ${ys[0]} = a \\cdot {ba(b)}^{xs[0]}$, $a = {a}$.", f"$b = {F(ys[1], ys[0])} = {rat(b)}$. When $x = {xs[0]}$, ${ys[0]} = a \\cdot {ba(b)}^{xs[0]}$, so $a = {a}$."),
             ("Харьцааг олоод, $x = 0$ хүртэл ухраарай.", "Find the ratio, then step back to $x = 0$."), [f"Eq({a}*{S(b)}**{x}, {y})" for x, y in zip(xs, ys)])


@G_.kind("reverse", 3, [(2, 3, 1, 3), (5, 2, 2, 5), (48, Q(1, 2), 1, 4)])
def _(a, b, p, q):
    b = Q(b)
    y, z = a * b ** p, a * b ** q
    k = q - p
    r = b ** k
    return P(f"$y = a \\cdot b^x$ функцийн график ${pt(p, y)}$ ба ${pt(q, z)}$ цэгийг дайрна. $b > 0$ бол тэгшитгэлийг бичээрэй.", f"The graph of $y = a \\cdot b^x$ passes through ${pt(p, y)}$ and ${pt(q, z)}$, with $b > 0$. Write its equation.",
             f"$y = {ex(a, b)}$", [(f"$y = {ex(y, b)}$", "one-step-off", ("$a$ бол эхний цэгийн $y$ биш, $x = 0$ үеийн утга.", "$a$ is the value at $x = 0$, not the $y$ of the first point.")), (f"$y = {ex(a, r)}$", "whole-gap"), (f"$y = {ex(a, 1/b)}$", "upside-down"), (f"$y = {ex(b, a)}$", "swap-a-b")],
             (f"$b^{k} = {F(z, y)} = {rat(r)}$, $b = {rat(b)}$. ${y} = a \\cdot {ba(b)}^{p}$, $a = {a}$.", f"$b^{k} = {F(z, y)} = {rat(r)}$, $b = {rat(b)}$. ${y} = a \\cdot {ba(b)}^{p}$, $a = {a}$."),
             ("Хоёр цэгийн хооронд хэдэн алхам байна вэ?", "How many steps are there between the points?"), [f"Eq({a}*{S(b)}**{p}, {y})", f"Eq({a}*{S(b)}**{q}, {z})"])


@G_.kind("figure", 3, [(10, 2, 80, 10, 6), (5, 2, 40, 5, 7), (10, 3, 90, 10, 5)])
def _(a, b, top, st, x):
    f = tuple(plane(x=(0, 4), y=(0, top), data=True, yStep=st, xLabel=("Хугацаа, цаг", "Time, hours")[i], yLabel=("Бактери, мянга", "Bacteria, thousands")[i], paths=curve(g(a, b), (0, 4), (0, top)), points=[(k, a * b ** k) for k in range(5) if a * b ** k <= top]) for i in (0, 1))
    v = a * b ** x
    w = lambda n: u(n, "мянга", "thousand")
    return P(f"Бактерийн тоо илтгэгч функцээр өснө. График нь эхний цагуудыг харуулна. ${x}$ цагийн дараа хэдэн мянган бактери байх вэ?", f"The number of bacteria grows exponentially. The graph shows the first hours. How many thousand bacteria are there after ${x}$ hours?",
             w(v), [(w(a + (a * b - a) * x), "linear"), (w(v // b), "one-step-off"), (w(v * b), "one-step-off"), (w(a * b * x), "times-exponent")],
             (f"График $(0,\\ {a})$ ба $(1,\\ {a*b})$ цэгийг дайрна: $y = {ex(a, b)}$. $x = {x}$ үед $y = {v}$.", f"The graph passes through $(0,\\ {a})$ and $(1,\\ {a*b})$: $y = {ex(a, b)}$. When $x = {x}$, $y = {v}$."),
             ("Эхлээд загвараа бичээрэй.", "Write the model first."), [f"Eq({a}*{b}**{x}, {v})"], fig=f)


@G_.kind("explain", 3, [(20, 2), (30, 3), (15, 1)])
def _(n, k):
    fr = F(1, 2 ** k)
    v = n - k
    return P(f"Нуурын замаг өдөр бүр хоёр дахин нэмэгдэж, ${n}$ дахь өдөр нуурыг бүхэлд нь бүрхэв. Хэд дэх өдөр нуурын ${fr}$ хэсэг бүрхэгдсэн байсан бэ?", f"Algae on a lake double every day and cover the whole lake on day ${n}$. On what day was ${fr}$ of the lake covered?",
             f"${v}$", [(f"${rat(Q(n, 2**k))}$", "linear", ("Хугацааг хуваажээ. Замаг жигд биш, хоёр дахин нэмэгддэг.", "The time was divided. The algae double, they do not grow evenly.")), (f"${v-1}$", "one-step-off"), (f"${v+1}$", "one-step-off"), (f"${2**k}$", "count-as-time", ("Энэ нь хэсгийн хуваарь, өдөр биш.", "That is the denominator, not a day."))],
             (f"Нэг өдөр ухрахад талбай хоёр дахин багасна. ${fr}$ хүртэл ${k}$ удаа ухарна: ${n} - {k} = {v}$.", f"Going back one day halves the area. To reach ${fr}$ go back ${k}$: ${n} - {k} = {v}$."),
             (f"${n}$ дахь өдрөөс ухарч бодоорой.", f"Work back from day ${n}$."), [f"Eq(Rational(1,2)**({n}-{v}), Rational(1,{2**k}))"])


@G_.kind("recall", 3, [(5, 2, 4), (3, 2, 4), (2, 3, 4)])
def _(a, b, n):
    z = a * b ** n
    v = a * b ** (n // 2)
    return P(f"Илтгэгч функцийн утга $x = 0$ үед ${a}$, $x = {n}$ үед ${z}$ байна. $x = {n//2}$ үеийн утгыг олоорой.", f"An exponential function has the value ${a}$ at $x = 0$ and ${z}$ at $x = {n}$. Find its value at $x = {n//2}$.",
             f"${v}$", [(f"${rat(Q(a+z, 2))}$", "linear", ("Дунджийг авчээ. Энэ нь шугаман функцэд тохирно.", "That is the average, which fits a linear function.")), (f"${rat(Q(z, 2))}$", "divided-gap", ("Утгыг хагасалж болохгүй. Харьцааг ашиглана.", "Do not halve the value. Use the ratio.")), (f"${rat(Q(z, a))}$", "whole-gap"), (f"${a*b}$", "one-step-off")],
             (f"$b^{n} = {F(z, a)} = {b**n}$, $b^{n//2} = {b**(n//2)}$. ${a} \\cdot {b**(n//2)} = {v}$.",) * 2, ("Хагас замд ижил үржүүлэгч хоёр удаа орно.", "The two halves of the way have the same factor."), [f"Eq({v}**2, {a}*{z})", f"Eq({a}*{b}**{n}, {z})"])


@G_.kind("figure", 4, [(100, 2, 5, 4, 5), (40, 3, 1, 6, 6), (60, 2, 2, 6, 4)])
def _(a, b, c, d, n):
    fA, fB = lambda x: a * b ** x, lambda x: c * d ** x
    return P(f"$A$ бүлгийн гишүүдийн тоо $y = {ex(a, b)}$. $B$ бүлгийн гишүүдийн тоо илтгэгч функцээр өсөхийг хүснэгтээр өгчээ. $x$ бүхэл тоо. $x$-ийн хамгийн бага ямар утганд $B$ бүлгийн гишүүд $A$ бүлгийнхээс олон болох вэ?{tab([0, 1, 2], [fB(i) for i in range(3)], k='$B$')}", f"Group $A$ has $y = {ex(a, b)}$ members. Group $B$ grows exponentially as in the table. $x$ is a whole number. What is the smallest $x$ for which $B$ is larger than $A$?{tab([0, 1, 2], [fB(i) for i in range(3)], k='$B$')}",
             f"${n}$", [(f"${n-1}$", "too-few"), (f"${n+1}$", "too-many"), (f"${rat(Q(a, c))}$", "swap-a-b", ("Энэ нь эхний утгуудын харьцаа. Хоёр функцийн утгыг жишнэ.", "That is the ratio of the starting values. Compare the two functions.")), (f"${n-2}$", "too-few")],
             (f"$B$: $y = {ex(c, d)}$. $x = {n-1}$: $A = {big(fA(n-1))}$, $B = {big(fB(n-1))}$. $x = {n}$: $A = {big(fA(n))}$, $B = {big(fB(n))}$.",) * 2, ("$B$ бүлгийн тэгшитгэлийг бичээд бүхэл утгуудыг туршаарай.", "Write the equation for $B$ and try whole numbers."), [f"{c}*{d}**{n} > {a}*{b}**{n}", *[f"{c}*{d}**{i} <= {a}*{b}**{i}" for i in range(n)]])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Multi-step problems"),
         ("Юу тогтмол үржигдэж байгааг өөрөө олоорой. Тооны машин ашиглаж болно.", "Find for yourself what is being multiplied each time. A calculator may be used."),
         ("Илтгэгч загварыг шинэ нөхцөлд хэрэглэх, дүгнэлтээ шалгах.", "Use an exponential model in new situations and test claims."),
         ("Алхам, үржүүлэгч, эхний утга гурвыг тодорхойлоод эхэлнэ.", "Begin by naming the step, the factor and the start."))


@H.kind("reverse", 3, [(20, 25), (50, 100), (75, 300)])
def _(p, q):
    b = 1 - Q(p, 100)
    return P(f"Барааны үнэ ${p}\\%$ буурав. Анхны үнэдээ эргэж хүрэхийн тулд шинэ үнэ хэдэн хувиар өсөх ёстой вэ?", f"A price fell by ${p}\\%$. By what percent must the new price rise to return to the old one?",
             f"${pc(q)}$", [(f"${pc(p)}$", "added-percents"), (f"${pc(100-p)}$" if 100 - p not in (p, q) else f"${pc(150)}$", "lost-for-kept", ("Буурсны дараах үржүүлэгчийг олж, $1$-ийг түүнд хуваана.", "Find the factor after the fall and divide $1$ by it.")), (f"${pc(100+q)}$", "only-change", ("Энэ нь шинэ үнийн хэдэн хувь болохыг заана. $100\\%$-ийг хасна.", "That is the old price as a percent of the new one. Subtract $100\\%$.")), (f"${pc(2*p)}$", "arith")],
             (f"${nd(b)} \\cdot k = 1$, $k = {nd(1/b)}$, өөрөөр хэлбэл ${pc(q)}$ өсөлт.", f"${nd(b)} \\cdot k = 1$, $k = {nd(1/b)}$, which is a rise of ${pc(q)}$."),
             ("Анхны үнийг $100$ гэж аваад үзээрэй.", "Take the old price as $100$."), [f"Eq((1-Rational({p},100))*(1+Rational({q},100)), 1)"])


@H.kind("modelling", 4, [(100, 20, 10, 30), (84, 20, 5, 20), (92, 28, 15, 30)])
def _(t0, r, h, t):
    n = t // h
    d = t0 - r
    v = r + Q(d, 2 ** n)
    w = lambda q: (f"${nd(q)}^\\circ$C".replace("$C", "\\text{C}$"),) * 2
    return P(f"Аяга цай {w(t0)[0]}, өрөөний агаар {w(r)[0]}. Цай ба агаарын температурын ялгавар ${h}$ минут тутамд хоёр дахин багасна. ${t}$ минутын дараа цай хэдэн градус болох вэ?", f"A cup of tea is at {w(t0)[0]} and the room is at {w(r)[0]}. The difference between them halves every ${h}$ minutes. What is the temperature of the tea after ${t}$ minutes?",
             w(v), [(w(Q(t0, 2 ** n)), "base-first", ("Цайны температур биш, ялгавар нь хагасална.", "It is the difference that halves, not the temperature of the tea.")), (w(Q(d, 2 ** n)), "forgot-start", ("Энэ нь ялгавар. Өрөөний температурыг нэмнэ.", "That is the difference. Add the temperature of the room.")), (w(r + Q(d, 2 ** (n - 1))), "one-step-off"), (w(r + Q(d, 2 ** (n + 1))), "one-step-off")],
             (f"Ялгавар ${t0} - {r} = {d}$. ${n}$ удаа хагасална: ${d} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{n} = {nd(v-r)}$. ${r} + {nd(v-r)} = {nd(v)}$.", f"The difference is ${t0} - {r} = {d}$. It halves ${n}$ times: ${d} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{n} = {nd(v-r)}$. ${r} + {nd(v-r)} = {nd(v)}$."),
             ("Юу хагасалж байгааг анхааралтай уншаарай.", "Read carefully what it is that halves."), [f"Eq({r} + ({t0}-{r})*Rational(1,2)**Rational({t},{h}), {S(v)})"])


@H.kind("modelling", 4, [(160, Q(1, 2)), (270, Q(1, 3)), (160, Q(3, 4))])
def _(h, r):
    a, b = h * r, h * r * r
    v = h + 2 * a + 2 * b
    c = lambda x: u(x, "см", "cm")
    return P(f"Бөмбөгийг ${h}$ см өндрөөс унагав. Бөмбөг газар цохих бүрдээ өмнөх өндрийнхөө ${rat(r)}$ хэсэг хүртэл ойно. Газарт гурав дахь удаагаа хүрэх хүртэл бөмбөг нийт хэдэн сантиметр зам туулах вэ?", f"A ball is dropped from ${h}$ cm. After every hit on the ground it rises to ${rat(r)}$ of the height before. What distance does it cover in all until it touches the ground for the third time?",
             c(v), [(c(h + a + b), "half-once", ("Ойх бүрдээ дээшээ ч, доошоо ч явна.", "Each bounce goes up and comes down.")), (c(2 * (h + a + b)), "arith", ("Эхний өндрөөс зөвхөн доошоо унасан.", "The first height was covered only once, going down.")), (c(h + 2 * a), "one-step-off"), (c(v + 2 * b * r), "one-step-off")],
             (f"Ойх өндрүүд ${a}$ ба ${b}$ см. ${h} + 2 \\cdot {a} + 2 \\cdot {b} = {v}$ см.", f"The bounces reach ${a}$ and ${b}$ cm. ${h} + 2 \\cdot {a} + 2 \\cdot {b} = {v}$ cm."),
             ("Зураг зурж, дээш ба доош явсан замыг тэмдэглээрэй.", "Make a sketch and mark every way up and down."), [f"Eq({h} + 2*{h}*{S(r)} + 2*{h}*{S(r)}**2, {v})"])


@H.kind("modelling", 2, [(7,), (8,), (10,)])
def _(n):
    v = Q(2 ** n, 10)
    m = lambda x: u(x, "мм", "mm")
    return P(f"Цаасны зузаан $0.1$ мм. Цаасыг хүссэн хэмжээгээрээ нугалж болно гэж төсөөлье. Цаасыг хагаслан дахин дахин нугална. ${n}$ удаа нугалахад зузаан нь хэдэн миллиметр болох вэ?", f"A sheet of paper is $0.1$ mm thick. Imagine that it can be folded as many times as we like. It is folded in half again and again. How thick is it, in millimetres, after ${n}$ folds?",
             m(v), [(m(Q(2 * n, 10)), "times-exponent"), (m(v / 2), "one-step-off"), (m(v * 2), "one-step-off"), (m(2 ** n), "forgot-start", ("Энэ нь давхаргын тоо. Нэг цаасны зузаанаар үржүүлнэ.", "That is the number of layers. Multiply by the thickness of one sheet."))],
             (f"Давхаргын тоо $2^{{{n}}} = {2**n}$. $0.1 \\cdot {2**n} = {nd(v)}$ мм.", f"There are $2^{{{n}}} = {2**n}$ layers. $0.1 \\cdot {2**n} = {nd(v)}$ mm."),
             ("Нэг удаа нугалахад давхаргын тоо хэд болох вэ?", "What does one fold do to the number of layers?"), [f"Eq(Rational(1,10)*2**{n}, {S(v)})"])


@H.kind("figure", 3, [2, 3, Q(1, 2)])
def _(b):
    b = Q(b)
    r = 1 / b
    w = lambda c, s="": f"$y = {s}{ba(c)}^x$"
    return P(f"Зурагт $y = {ba(b)}^x$ функцийн график өгчээ. Үүнийг $y$ тэнхлэгийн хувьд тэгш хэмээр хувиргахад гарах функцийг $y = b^x$ хэлбэрээр бичээрэй.", f"The graph of $y = {ba(b)}^x$ is shown. It is reflected in the $y$-axis. Write the function of the image in the form $y = b^x$.",
             w(r), [(w(b, "-"), "upside-down", ("Энэ нь $x$ тэнхлэгийн хувьд тэгш хэмтэй график.", "That is the reflection in the $x$-axis.")), (w(b), "upside-down", ("Энэ нь анхны функц.", "That is the original function.")), (f"$y = x^{rat(b)}$" if b.q == 1 else f"$y = x^{{{rat(b)}}}$", "swap-a-b", ("Суурь ба илтгэгчийг сольжээ.", "The base and the exponent are swapped."))],
             (f"$x$-ийг $-x$-ээр солино: $y = {ba(b)}^{{-x}} = {ba(r)}^x$.", f"Replace $x$ by $-x$: $y = {ba(b)}^{{-x}} = {ba(r)}^x$."),
             (f"График дээрх {'$(1,\\ %s)$' % rat(b) if b.q == 1 else '$(-1,\\ 2)$'} цэг хаана очих вэ?", f"Where does the point {'$(1,\\ %s)$' % rat(b) if b.q == 1 else '$(-1,\\ 2)$'} go?"), [f"Eq({S(b)}**(-3), {S(r)}**3)", f"Eq({S(b)}**2, {S(r)}**(-2))"], fig=eg(g(1, b), y=(-1, 7)))


@H.kind("recall", 3, [(9, 5, 3), (4, 7, 5), (Q(1, 4), 96, 3)])
def _(q, a, x):
    q = Q(q)
    b = q ** Q(1, 2)
    v = a * b ** x
    return P(f"$f(x) = a \\cdot b^x$ функцийн хувьд $b > 0$, $f(0) = {a}$, мөн $x$ бүрд $f(x + 2) = {rat(q)} \\cdot f(x)$. $f({x})$-ыг олоорой.", f"For $f(x) = a \\cdot b^x$ we know $b > 0$, $f(0) = {a}$, and $f(x + 2) = {rat(q)} \\cdot f(x)$ for every $x$. Find $f({x})$.",
             f"${rat(v)}$", [(f"${rat(a*q**x)}$", "whole-gap", ("Өгсөн үржүүлэгч хоёр алхмынх. Нэг алхмынхыг олно.", "The given factor is for two steps. Find the one for one step.")), (f"${rat(a*(q/2)**x)}$", "divided-gap"), (f"${rat(a*b**(x-1))}$", "one-step-off"), (f"${rat(b**x)}$", "forgot-start")],
             (f"$b^2 = {rat(q)}$, $b = {rat(b)}$. $f({x}) = {a} \\cdot {ba(b)}^{x} = {rat(v)}$.",) * 2, ("Хоёр алхам явахад $b^2$ үржигдэнэ.", "Two steps multiply by $b^2$."), [f"Eq({S(b)}**2, {S(q)})", f"Eq({a}*{S(b)}**{x}, {S(v)})"])


CLAIMS = [
    ("$b > 1$ бол $y = b^x$ функц өсөх функц", "If $b > 1$, the function $y = b^x$ is increasing", 0,
     "$1$-ээс их тоогоор үржүүлэх бүрд эерэг утга ихэснэ.", "Multiplying a positive value by a number above $1$ always makes it larger.", ["Rational(101,100)**2 > Rational(101,100)", "Rational(101,100)**0 > Rational(101,100)**(-1)"]),
    ("$x$ бүхэл тоо бол $2^x > 10x$", "If $x$ is an integer, then $2^x > 10x$", 1,
     "$x = 6$ үед $64 > 60$ үнэн, харин $x = 1$ үед $2 > 10$ худал.", "At $x = 6$, $64 > 60$ is true, but at $x = 1$, $2 > 10$ is false.", ["2**6 > 60", "2 < 10"]),
    ("$y = 5 \\cdot b^x$ функцийн график ($b > 0$) координатын эхийг дайрна", "The graph of $y = 5 \\cdot b^x$ with $b > 0$ passes through the origin", 2,
     "$x = 0$ үед $y = 5$ болно, тэг биш.", "When $x = 0$, $y = 5$, not zero.", ["Eq(5*2**0, 5)", "Ne(5*3**0, 0)"]),
]
AST = [("үргэлж үнэн", "always true"), ("заримдаа үнэн", "sometimes true"), ("хэзээ ч үнэн биш", "never true")]


@H.kind("explain", 3, [0, 1, 2])
def _(i):
    m, n, r, wm, we, ch = CLAIMS[i]
    return P(f"«{m}» гэсэн өгүүлбэр үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"Is this always, sometimes or never true? “{n}.”", AST[r],
             [(AST[j], "example") for j in range(3) if j != r] + [(("шалгах боломжгүй", "it cannot be tested"), "example", ("Тодорхой утга орлуулж шалгаж болно.", "It can be tested by substituting values."))],
             (wm, we), ("Хэд хэдэн утга орлуулж үзээрэй.", "Substitute several values."), ch)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Санаагаа өөрөө олох бодлого.", "Problems where you have to find the idea."),
         ("Зэргийн чанар ба илтгэгч загварыг шинэ нөхцөлд хэрэглэх.", "Use powers and exponential models in a new situation."),
         ("Ижил суурь эсвэл ижил илтгэгчтэй болгож бичээд үзээрэй.", "Try writing things with the same base or the same exponent."))


@X.kind("compare", 5, [(2, 30, 3, 20), (3, 30, 2, 50), (3, 30, 5, 20)])
def _(a, m, b, n):
    p, q = a ** (m // 10), b ** (n // 10)
    l, r = (f"{a}^{{{m}}}", f"{b}^{{{n}}}")
    ok, no = (f"${l} < {r}$", f"${r} < {l}$") if p < q else (f"${r} < {l}$", f"${l} < {r}$")
    return P(f"${l}$ ба ${r}$ тоог тооны машингүйгээр жишээрэй. Бага тоог эхэнд нь тавьж $<$ тэмдгээр бичнэ үү.", f"Compare ${l}$ and ${r}$ without a calculator. Write the smaller one first, with a $<$ sign.",
             ok, [(no, "times-exponent", ("Хоёр тоог $10$ илтгэгчтэй болгож жишээрэй.", "Compare them with the exponent $10$.")), (f"${l} = {r}$", "times-exponent", ("Суурь ба илтгэгчийг үржүүлж жишиж болохгүй.", "Multiplying the base by the exponent does not compare powers.") if a * m == b * n else (f"Ижил илтгэгчтэй болгоход суурь нь ${p}$ ба ${q}$, тэнцүү биш.", f"With the same exponent the bases are ${p}$ and ${q}$, which are not equal.")), (f"${max(p, q)}^{{10}} < {min(p, q)}^{{10}}$", "arith", ("Ижил илтгэгчтэй болгосон нь зөв. Харин суурь их бол зэрэг нь их.", "The same exponent is right, but the larger base gives the larger power."))],
             (f"${l} = {p}^{{10}}$, ${r} = {q}^{{10}}$. ${min(p, q)} < {max(p, q)}$.",) * 2, ("Хоёр тоог ижил илтгэгчтэй болгоорой.", "Give both the same exponent."), [f"Eq({a}**{m}, {p}**10)", f"Eq({b}**{n}, {q}**10)", f"{a}**{m} {'<' if p < q else '>'} {b}**{n}"])


@X.kind("modelling", 4, [(2, 5), (3, 4), (2, 7)])
def _(k, n):
    ps = [k ** i for i in range(n + 1)]
    v = sum(ps)
    return P(f"Мэдээг эхлээд нэг хүн мэдэж байв. Мэдээг шинээр мэдсэн хүн бүр дараагийн цагт ${k}$ шинэ хүнд нэг удаа дамжуулна. ${n}$ цагийн дараа нийт хэдэн хүн мэдсэн байх вэ?", f"At first one person knows some news. Everyone who has just heard it tells ${k}$ new people in the next hour, once only. How many people know it in all after ${n}$ hours?",
             f"${v}$", [(f"${k**n}$", "only-change", ("Энэ нь зөвхөн сүүлийн цагт мэдсэн хүмүүс.", "Those are only the people who heard it in the last hour.")), (f"${v-1}$", "forgot-start", ("Анхны хүнийг тоолоогүй байна.", "The first person was not counted.")), (f"${v-k**n}$", "one-step-off"), (f"${1+k*n}$", "linear")],
             (f"${' + '.join(map(str, ps))} = {v}$.",) * 2, ("Цаг бүр хэдэн шинэ хүн мэдэхийг бичээд нэмээрэй.", "Write how many new people hear it each hour, then add."), [f"Eq({'+'.join(map(str, ps))}, {v})", f"Eq(Rational({k}**({n}+1) - 1, {k}-1), {v})"])


@X.kind("reverse", 5, [(320, 2, 80, 4), (160, 3, 40, 6), (160, 1, 20, 2)])
def _(a, h, c, k):
    t = next(t for t in range(1, 99) if Q(t, h).q == 1 and Q(t, k).q == 1 and Q(a, 2 ** (t // h)) == Q(c, 2 ** (t // k)))
    v = Q(a, 2 ** (t // h))
    return P(f"$A$ бодис ${a}$ г, хагас задралын хугацаа нь ${h}$ цаг. $B$ бодис ${c}$ г, хагас задралын хугацаа нь ${k}$ цаг. Хэдэн цагийн дараа хоёр бодис тэнцүү хэмжээтэй үлдэх вэ?", f"There are ${a}$ g of substance $A$ with a half-life of ${h}$ {'hour' if h == 1 else 'hours'} and ${c}$ g of substance $B$ with a half-life of ${k}$ hours. After how many hours are the two amounts equal?",
             u(t, "цаг", "hours"), [(u(t // 2, "цаг", "hours"), "too-few", ("Энэ үед $A$ их хэвээр байна.", "At that time there is still more of $A$.")), (u(t + k, "цаг", "hours"), "too-many", ("Энэ үед $A$ нь $B$-ээс аль хэдийн бага болсон.", "By then there is already less of $A$ than of $B$.")), (u(t // h, "цаг", "hours"), "count-as-time", ("Энэ нь $A$ бодисын хагаслалтын тоо.", "That is the number of halvings of $A$.")) if h > 1 else (u(1, "цаг", "hour"), "too-few"), (u(t + 2 * k, "цаг", "hours"), "too-many")],
             (f"$A$ нь ${t//h}$ удаа, $B$ нь ${t//k}$ удаа хагасална: ${a} \\div {2**(t//h)} = {nd(v)}$, ${c} \\div {2**(t//k)} = {nd(v)}$.", f"$A$ halves ${t//h}$ times and $B$ ${t//k}$ times: ${a} \\div {2**(t//h)} = {nd(v)}$, ${c} \\div {2**(t//k)} = {nd(v)}$."),
             ("Хоёр бодисын хэмжээг ижил хугацаануудад хүснэгтлээрэй.", "Make a table of both amounts at the same times."), [f"Eq({a}*Rational(1,2)**Rational({t},{h}), {c}*Rational(1,2)**Rational({t},{k}))", f"Eq({a}*Rational(1,2)**Rational({t},{h}), {S(v)})"])


@X.kind("recall", 5, [(0,), (1,), (2,)])
def _(i):
    p, q, e, v, w, how = [
        (5, 7, "m + n", 35, ["12", "2", "\\frac{5}{7}"], "b^{m+n} = b^m \\cdot b^n = 5 \\cdot 7 = 35"),
        (6, 4, "2m - n", 9, ["8", "3", "32"], "b^{2m-n} = (b^m)^2 \\div b^n = 36 \\div 4 = 9"),
        (20, 4, "m - 2n", Q(5, 4), ["12", "5", "\\frac{5}{2}"], "b^{m-2n} = b^m \\div (b^n)^2 = 20 \\div 16 = \\frac{5}{4}")][i]
    g1 = ("Илтгэгчийг нэмэхэд утгууд үржигдэж, хасахад хуваагдана.", "Adding exponents multiplies the values and subtracting divides them.")
    gs = {(1, "3"): ("$f(2m)$ нь $2f(m)$ биш, $(f(m))^2$.", "$f(2m)$ is $(f(m))^2$, not $2f(m)$."),
          (2, "5"): ("$2n$-ийн $2$-ыг орхижээ: $f(2n) = (f(n))^2$.", "The $2$ in $2n$ was left out: $f(2n) = (f(n))^2$."),
          (2, "\\frac{5}{2}"): ("$f(2n)$ нь $2f(n)$ биш, $(f(n))^2$.", "$f(2n)$ is $(f(n))^2$, not $2f(n)$.")}
    return P(f"$f(x) = b^x$ функцийн хувьд $f(m) = {p}$, $f(n) = {q}$. $f({e})$ утгыг олоорой.", f"For $f(x) = b^x$ we know $f(m) = {p}$ and $f(n) = {q}$. Find $f({e})$.",
             f"${rat(v)}$", [(f"${z}$", "linear", gs.get((i, z), g1)) for z in w],
             (f"${how}$.",) * 2, ("Зэргийн чанарыг ашиглаж $b^m$ ба $b^n$-ээр илэрхийлээрэй.", "Use the laws of powers to write it with $b^m$ and $b^n$."), [["Eq(5*7, 35)", "Eq(Rational(6**2,4), 9)", "Eq(Rational(20,4**2), Rational(5,4))"][i]])


PARTS = [A, B, C, D, E, F_, G_, H, X]
