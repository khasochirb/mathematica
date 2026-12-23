# -*- coding: utf-8 -*-
"""Grade 11 · Logarithms.

Skill: read log_b x as the exponent that turns b into x, and use the three laws
to collect, split and compare logarithms, to solve exponential and logarithmic
equations and to read a logarithmic scale.
What goes wrong: a logarithm taken for a division, the base and the value
swapped, a sum split inside the logarithm, a law used on a quotient of two
logarithms, a root kept that makes the inside negative, a difference on a log
scale read as a difference in real life.
Can do it: collect several logarithms into one, solve and check the domain,
give an exact answer such as log_2 5 and place it between whole numbers, and
turn a difference of readings into a ratio. No change-of-base formula and no
natural logarithm: any value that is needed is given.
"""
import math

from bank_kit import WHY, F, P, Part, Q, S, W, ang, big, curve, geo_fig, lin, nline, plane, pt, rat, seg, sg, table

UNIT, PREFIX = "logarithms", "g11-lg"
TITLE = ("Логарифм", "Logarithms")
BLURB = ("Логарифмын утга, логарифмын чанар, илтгэгч ба логарифм тэгшитгэл, логарифм хэмжүүр: децибел, рН, газар хөдлөлт.",
         "Values of logarithms, the log laws, exponential and logarithmic equations, and log scales: decibels, pH and earthquakes.")
MASTERY = {
    "skill": ("$\\log_b x$-ийг $b$ суурийн илтгэгч гэж ойлгож, логарифмын чанар, тэгшитгэл, логарифм хэмжүүрт хэрэглэнэ.",
              "Understand $\\log_b x$ as the exponent of $b$, and use it in the log laws, in equations and on log scales."),
    "mistakes": [
        ("$\\log_2 32$-ыг $32 \\div 2$ гэж бодох.", "Reading $\\log_2 32$ as $32 \\div 2$."),
        ("$\\log_b (x + y)$-ийг $\\log_b x + \\log_b y$ гэж задлах.", "Splitting $\\log_b (x + y)$ into $\\log_b x + \\log_b y$."),
        ("Хоёр логарифмын харьцааг ногдворын логарифмтай андуурах.", "Confusing the quotient of two logarithms with the logarithm of a quotient."),
        ("Логарифмын доторх илэрхийллийг эерэг биш болгодог шийдийг хасахгүй үлдээх.", "Keeping a root that makes the inside of a logarithm zero or negative."),
        ("Логарифм хэмжүүрийн заалтын ялгаврыг харьцаа болгож хувиргахгүй байх.", "Not turning a difference on a log scale into a ratio."),
    ],
    "canDo": ("Хэд хэдэн логарифмыг нэг болгон хурааж тэгшитгэл бодоод шийдээ шалгаж, хариуны яг утгыг $\\log_2 5$ гэх мэтээр бичиж, логарифм хэмжүүрийн заалтаас харьцаа олно.",
              "Collect logarithms to solve an equation, check the roots, write exact answers such as $\\log_2 5$, and turn readings on a log scale into a ratio."),
}
WHY.update({
    "divide": ("Логарифм бол хуваах үйлдэл биш. Суурийг хэддүгээр зэрэгт дэвшүүлэхийг асууж байна.", "A logarithm is not a division. It asks to what power the base is raised."),
    "multiply": ("Логарифм бол үржүүлэх үйлдэл биш. Суурийг хэддүгээр зэрэгт дэвшүүлэхийг асууж байна.", "A logarithm is not a multiplication. It asks to what power the base is raised."),
    "swap-base": ("Суурь ба түүний зэргийн утгыг сольжээ.", "The base and the value of the power are swapped."),
    "sign": ("Илтгэгчийн тэмдгийг шалгаарай.", "Check the sign of the exponent."),
    "off-one": ("Нэгээр зөрсөн байна. Зэргийг бодож шалгаарай.", "It is out by one. Work out the power to check."),
    "split-sum": ("Нийлбэрийн логарифмыг задлах чанар байхгүй. Чанар нь зөвхөн үржвэр, ногдвор, зэрэгт бий.", "No law splits the logarithm of a sum. The laws are for products, quotients and powers."),
    "power-law": ("Логарифмын өмнөх тоо доторх нь илтгэгч болж орно.", "A number in front of a logarithm goes inside as an exponent."),
    "quotient-law": ("Ногдворын чанар нь логарифмуудын ялгаварт хамаарна.", "The quotient law belongs to a difference of logarithms."),
    "product-law": ("Логарифмуудыг нэмэхэд доторх тоонууд үржигдэнэ.", "Adding logarithms multiplies the numbers inside."),
    "domain": ("Энэ утгад логарифмын доторх илэрхийлэл эерэг биш болно.", "This value makes the inside of a logarithm zero or negative."),
    "linear-scale": ("Энэ нь заалтын ялгавар. Логарифм хэмжүүр дээр ялгавар нь харьцаа болно.", "That is the difference of the readings. On a log scale a difference stands for a ratio."),
    "unfinished": ("Энэ бол завсрын үр дүн. Асуусан зүйл хүртэл бодоорой.", "That is a result on the way. Go on to what was asked."),
    "upside-down": ("Харьцааг урвуу авчээ.", "The ratio is upside down."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "example": ("Тодорхой тоо орлуулж шалгаарай.", "Test it with actual numbers."),
    "order": ("Утга тус бүрийг олж, тоон шулуун дээр байрлуулж үзээрэй.", "Find each value and place it on a number line."),
})


# --- helpers ----------------------------------------------------------------
def L(b, x):
    """log_b x; base 10 is written without the base, as in the lessons."""
    return f"\\log {x}" if b == 10 else f"\\log_{{{b}}} {x}"


def ba(b):
    b = Q(b)
    return rat(b) if b.q == 1 else f"\\left({rat(b)}\\right)"


def nd(v):
    return f"{float(v):.10g}"


def u(v, mn, en):
    v = v if isinstance(v, str) else nd(v)
    return f"${v}$ {mn}", f"${v}$ {en}"


def m(v):
    """A number, or LaTeX already written, as an option."""
    return f"${v if isinstance(v, str) else rat(v)}$"


SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def logline(lo, hi, den, pts):
    """A log scale: equal steps, labelled 10^n."""
    f = nline(lo, hi, den, pts)
    for o in f["geo"]["objects"]:
        if o.get("label"):
            o["label"] = "10" + o["label"].replace("−", "-").translate(SUP)
    return f


def lg(b):
    return lambda x: math.log(x) / math.log(float(b)) if x > 0 else None


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Логарифмтай танилцах", "Meet the logarithm"),
         ("$\\log_b x$ бол $b$-г $x$ болгох илтгэгч.", "$\\log_b x$ is the exponent that turns $b$ into $x$."),
         ("Зэрэг ба логарифмын бичлэгийг хооронд нь хөрвүүлэх, илтгэгчийг хүснэгт ба графикаас унших.", "Turn powers into logarithms and back, and read an exponent from a table or a graph."),
         ("$\\log_b x = y$ гэдэг нь $b^y = x$ гэсэн үг.", "$\\log_b x = y$ means $b^y = x$."))


@A.kind("stripped-drill", 1, [(2, "6", "64"), (5, "-2", F(1, 25)), (9, F(1, 2), "3")])
def _(b, y, x):
    e = f"{{{y}}}"
    return P(f"${b}^{e} = {x}$ тэнцэтгэлийг логарифм ашиглан бичээрэй. Суурь нь ${b}$ байна.", f"Write ${b}^{e} = {x}$ as a logarithm with base ${b}$.",
             f"${L(b, x)} = {y}$", [(f"${L(b, f'({y})' if y[0] == '-' else y)} = {x}$", "unfinished", ("Логарифм нь илтгэгчтэй тэнцэнэ. Илтгэгч ба зэргийн утгыг сольжээ.", "The logarithm equals the exponent. The exponent and the value of the power are swapped.")), (f"$\\log_{{{x}}} {b} = {y}$", "swap-base"), (f"$\\log_{{{y}}} {x} = {b}$", "swap-base", ("Логарифмын суурь нь зэргийн суурьтай ижил байх ёстой.", "The base of the logarithm must be the base of the power."))],
             (f"Илтгэгч нь ${y}$, суурь нь ${b}$, зэргийн утга нь ${x}$. Иймд ${L(b, x)} = {y}$.", f"The exponent is ${y}$, the base is ${b}$ and the value of the power is ${x}$. So ${L(b, x)} = {y}$."),
             ("Логарифм юутай тэнцэх вэ? Илтгэгчийг олж хараарай.", "What does the logarithm equal? Look for the exponent."), [f"Eq({b}**Rational('{ {'6': '6', '-2': '-2'}.get(y, '1/2') }'), Rational('{ {'64': '64', '3': '3'}.get(x, '1/25') }'))"])


@A.kind("recall", 1, [(2, 50, 5), (3, 100, 4), (10, 4500, 3)])
def _(b, x, n):
    e = L(b, big(x))
    ten = (" Суурь нь $10$.", " The base is $10$.") if b == 10 else ("", "")
    return P(f"${e}$ нь дараалсан хоёр бүхэл тооны хооронд байна. Тэр хоёрын багыг олоорой.{ten[0]}", f"${e}$ lies between two neighbouring integers. Find the smaller of them.{ten[1]}",
             f"${n}$", [(f"${n+1}$", "off-one", ("Энэ нь хоёр тооны их нь.", "That is the larger of the two.")), (f"${rat(Q(x, b))}$" if x % b == 0 else f"${x//b}$", "divide"), (f"${n-1}$", "off-one")],
             (f"${b}^{n} = {big(b**n)}$, ${b}^{n+1} = {big(b**(n+1))}$. ${big(x)}$ энэ хоёрын хооронд тул логарифм нь ${n}$ ба ${n+1}$-ийн хооронд байна.".replace(f"${n+1}$-ийн", W(n + 1, "gen")), f"${b}^{n} = {big(b**n)}$ and ${b}^{n+1} = {big(b**(n+1))}$. ${big(x)}$ is between them, so the logarithm is between ${n}$ and ${n+1}$."),
             (f"${b}$ суурьтай зэргүүдийг дарааллаар нь бичээрэй.", f"List the powers of ${b}$ in turn."), [f"{b}**{n} < {x}", f"{x} < {b}**({n}+1)"])


@A.kind("figure", 2, [(2 ** .5, 8, 6, 3, (-2, 7), "2"), (.5, 8, -3, 3, (-4, 3), "2"), (3 ** .5, 9, 4, 2, (-2, 5), "3")])
def _(b, v, x, guess, xr, gb):
    return P(f"Зурагт $y = b^x$ функцийн график өгчээ. $\\log_b {v}$ хэдтэй тэнцүү вэ?", f"The graph of $y = b^x$ is shown. What is $\\log_b {v}$ equal to?",
             f"${x}$", [(f"${guess}$", "divide", (f"Суурийг ${gb}$ гэж таамаглажээ. График $(1,\\ {gb})$ цэгийг дайрахгүй байна.", f"The base was taken to be ${gb}$, but the graph does not pass through $(1,\\ {gb})$.")), (f"${x+1}$", "off-one", ("Графикаас утгыг нэг нэгжээр зөрүүтэй уншжээ.", "The graph was read one unit out.")), (f"${v}$", "unfinished", ("Энэ нь өндөр. Харгалзах $x$-ийг олно.", "That is the height. Find the $x$ that goes with it.")), (f"${x-1}$", "off-one", ("Графикаас утгыг нэг нэгжээр зөрүүтэй уншжээ.", "The graph was read one unit out."))],
             (f"$\\log_b {v}$ гэдэг нь $b^x = {v}$ байх $x$. График дээр $y = {v}$ өндөрт $x = {x}$ байна.", f"$\\log_b {v}$ is the $x$ for which $b^x = {v}$. On the graph the height is $y = {v}$ when $x = {x}$."),
             (f"Графикийн өндөр ${v}$ болох цэгийг олоорой.", f"Find the point where the height of the graph is ${v}$."),
             [f"Eq({ {2**.5: 'sqrt(2)', .5: 'Rational(1,2)'}.get(b, 'sqrt(3)') }**({x}), {v})"], fig=plane(x=xr, y=(-1, 10), paths=curve(lambda t: b ** t, xr, (-1, 10))))


@A.kind("explain", 2, [(3, ("-9", "0", F(1, 9), "1"), 2), (2, ("-4", "-" + F(1, 2), "0", "8"), 1), (5, (F(1, 25), "0.2", "-1", "5"), 3)])
def _(b, xs, n):
    lst = ",\\ ".join(xs)
    few = ("Эерэг тоо бүр, бутархай ч гэсэн, логарифмтай.", "Every positive number has a logarithm, fractions too.")
    many = ("Тэг ба сөрөг тооны логарифм байхгүй, учир нь суурийн зэрэг үргэлж эерэг.", "Zero and negative numbers have no logarithm, because a power of the base is always positive.")
    return P(f"${lst}$ тоонуудын хэд нь ${b}$ суурьтай логарифмтай вэ?", f"How many of the numbers ${lst}$ have a logarithm with base ${b}$?",
             f"${n}$", [(f"${k}$", "domain", many if k > n else few) for k in (n + 1, n + 2, n - 1, n - 2) if 0 <= k <= 4],
             (f"${b}^y$ үргэлж эерэг тул зөвхөн эерэг тоо логарифмтай. Эдгээрийн ${n}$ нь эерэг.", f"${b}^y$ is always positive, so only positive numbers have a logarithm. ${n}$ of these are positive."),
             (f"${b}^y$ илэрхийлэл сөрөг эсвэл тэг болж чадах уу?", f"Can ${b}^y$ ever be negative or zero?"),
             [["Eq(3**(-2), Rational(1,9))", "Eq(3**0, 1)"], ["Eq(2**3, 8)"], ["Eq(5**(-2), Rational(1,25))", "Eq(5**(-1), Rational(2,10))", "Eq(5**1, 5)"]][[3, 2, 5].index(b)])


@A.kind("reverse", 2, [0, 1, 2])
def _(i):
    x, y, b, sx = [("81", "4", 3, "81"), (F(1, 8), "-3", 2, "Rational(1,8)"), ("7", F(1, 2), 49, "7")][i]
    w = [[(m(Q(81, 4)), "divide"), ("$9$", "arith", ("$9^2 = 81$. Дөрөвдүгээр зэрэг нь $81$ болох тоог олно.", "$9^2 = 81$. Find the number whose fourth power is $81$.")), ("$324$", "multiply")],
         [("$-2$", "sign", ("Суурь эерэг тоо байх ёстой.", "The base has to be positive.")), (m(F(1, 2)), "upside-down", ("$\\left(\\frac{1}{2}\\right)^{-3} = 8$. Сөрөг илтгэгч урвуу тоо өгнө.", "$\\left(\\frac{1}{2}\\right)^{-3} = 8$. A negative exponent gives the reciprocal.")), ("$8$", "swap-base", ("$8^{-1} = \\frac{1}{8}$. Илтгэгч нь $-3$ байх ёстой.", "$8^{-1} = \\frac{1}{8}$, but the exponent has to be $-3$."))],
         [(m(F(7, 2)), "multiply"), ("$\\sqrt{7}$", "upside-down", (f"Квадрат язгуур нь $7$ болох тоог олно, {W(7, 'gen')} язгуурыг биш.", "Find the number whose square root is $7$, not the square root of $7$.")), ("$14$", "divide")]][i]
    how = [("$b^4 = 81 = 3^4$, иймд $b = 3$.", "$b^4 = 81 = 3^4$, so $b = 3$."), ("$b^{-3} = \\frac{1}{8}$, эндээс $b^3 = 8$, $b = 2$.", "$b^{-3} = \\frac{1}{8}$, so $b^3 = 8$ and $b = 2$."), ("$b^{\\frac{1}{2}} = \\sqrt{b} = 7$, иймд $b = 49$.", "$b^{\\frac{1}{2}} = \\sqrt{b} = 7$, so $b = 49$.")][i]
    return P(f"$\\log_b {x} = {y}$ бол суурь $b$-г олоорой.", f"Find the base $b$ if $\\log_b {x} = {y}$.", f"${b}$", w, how,
             ("Тэнцэтгэлийг зэрэг ашиглан бичээрэй.", "Write it as a power."), [f"Eq({b}**Rational('{ {'4': '4', '-3': '-3'}.get(y, '1/2') }'), {sx})"])


@A.kind("figure", 3, [(3, 2, 5), (2, 4, 7), (5, 2, -1)])
def _(b, p, q):
    x, v = b ** p, Q(b) ** q
    t = table(["$x$", f"${x}$", "$p$"], [["$\\log_b x$", f"${p}$", f"${q}$"]])
    return P(f"Хүснэгтийн бүх логарифм нэг суурьтай. $p$-г олоорой.{t}", f"All the logarithms in the table have the same base. Find $p$.{t}",
             m(v), [(m(Q(x * q, p)), "divide", ("Тоо ба түүний логарифм пропорциональ биш. Эхлээд суурийг олно.", "A number and its logarithm are not proportional. Find the base first.")), (m(Q(b)), "unfinished", ("Энэ нь суурь. $p$-г олох үлджээ.", "That is the base. $p$ is still to be found.")), (m(v * b), "off-one")],
             (f"$b^{p} = {x}$, иймд $b = {b}$. $p = {b}^{{{q}}} = {rat(v)}$.", f"$b^{p} = {x}$, so $b = {b}$. Then $p = {b}^{{{q}}} = {rat(v)}$."),
             ("Эхний баганаас суурийг олоорой.", "Find the base from the first column."), [f"Eq({b}**{p}, {x})", f"Eq({b}**({q}), {S(v)})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Логарифмын утгыг олох", "Evaluating logarithms"),
         ("$\\log_b 1 = 0$, $\\log_b b = 1$. Суурьгүй бичсэн $\\log$ нь $10$ суурьтай. Үүнийг $\\lg$ гэж бас бичдэг.", "$\\log_b 1 = 0$ and $\\log_b b = 1$. When no base is written, $\\log$ has base $10$. It is also written $\\lg$."),
         ("Урвуу тоо, язгуур, арвын зэргийн логарифмыг олох, логарифмуудыг жиших.", "Find logarithms of reciprocals, roots and powers of ten, and compare logarithms."),
         ("Доторх тоог суурийн зэрэг болгож бичнэ. Урвуу тоо бол илтгэгч сөрөг, язгуур бол бутархай.", "Write the number inside as a power of the base. A reciprocal gives a negative exponent and a root a fraction."))


@B.kind("direct", 1, [0, 1, 2])
def _(i):
    zero = ("$\\log_b 1$ нь $1$ биш, $0$.", "$\\log_b 1$ is $0$, not $1$.")
    e, v, how, w, ch = [
        ("\\log_7 1 + \\log_7 7 + \\log_7 49", 3, "0 + 1 + 2 = 3", [("$4$", "arith", zero), ("$2$", "arith", ("$\\log_7 7$ нь $0$ биш, $1$.", "$\\log_7 7$ is $1$, not $0$.")), ("$57$", "arith", ("Доторх тоонуудыг нэмжээ. Логарифм бүрийн утга нь илтгэгч.", "The numbers inside were added. The value of each logarithm is an exponent."))], ["Eq(7**0, 1)", "Eq(7**2, 49)", "Eq(0+1+2, 3)"]),
        ("\\log_3 \\frac{1}{9} - \\log_5 1 + \\log_2 2", -1, "-2 - 0 + 1 = -1", [("$-2$", "arith", zero), ("$3$", "sign", ("$3^{-2} = \\frac{1}{9}$. Эхний логарифм сөрөг.", "$3^{-2} = \\frac{1}{9}$, so the first logarithm is negative.")), (m(F(1, 2)), "sign", ("$3^{-2} = \\frac{1}{9}$ тул эхний логарифм $-2$.", "$3^{-2} = \\frac{1}{9}$, so the first logarithm is $-2$."))], ["Eq(3**(-2), Rational(1,9))", "Eq(-2-0+1, -1)"]),
        ("\\log 1000 + \\log 0.1 - \\log_6 1", 2, "3 + (-1) - 0 = 2", [("$1$", "arith", zero), ("$4$", "sign", ("$10^{-1} = 0.1$. Хоёр дахь логарифм сөрөг.", "$10^{-1} = 0.1$, so the second logarithm is negative.")), ("$3$", "arith", ("$\\log 0.1$ нь $0$ биш, $-1$.", "$\\log 0.1$ is $-1$, not $0$."))], ["Eq(10**3, 1000)", "Eq(10**(-1), Rational(1,10))", "Eq(3-1-0, 2)"])][i]
    return P(f"Утгыг олоорой: ${e}$.", f"Find the value of ${e}$.", f"${v}$", w, (f"${how}$.",) * 2,
             ("Гишүүн бүрийг тусад нь бодоорой.", "Work out each term separately."), ch)


@B.kind("multi-step", 2, [0, 1, 2])
def _(i):
    b, x, v, how, w, ch = [
        ("27", "9", Q(2, 3), "27^y = 9,\\ 3^{3y} = 3^2,\\ y = \\frac{2}{3}", [(m(Q(3, 2)), "upside-down"), (m(Q(1, 3)), "divide"), ("$2$", "unfinished", ("$9 = 3^2$ зөв, гэхдээ суурь нь $3$ биш, $27$.", "$9 = 3^2$ is right, but the base is $27$, not $3$."))], "Eq(27**Rational(2,3), 9)"),
        ("\\frac{1}{2}", "8", Q(-3), "\\left(\\frac{1}{2}\\right)^y = 8,\\ 2^{-y} = 2^3,\\ y = -3", [("$3$", "sign", ("Суурь $1$-ээс бага, доторх тоо $1$-ээс их. Илтгэгч сөрөг.", "The base is less than $1$ and the number inside is greater, so the exponent is negative.")), ("$4$", "multiply"), ("$16$", "divide")], "Eq(Rational(1,2)**(-3), 8)"),
        ("9", F(1, 27), Q(-3, 2), "9^y = \\frac{1}{27},\\ 3^{2y} = 3^{-3},\\ y = -\\frac{3}{2}", [(m(Q(3, 2)), "sign"), (m(Q(-2, 3)), "upside-down"), ("$-3$", "unfinished", ("$\\frac{1}{27} = 3^{-3}$ зөв, гэхдээ суурь нь $3$ биш, $9$.", "$\\frac{1}{27} = 3^{-3}$ is right, but the base is $9$, not $3$."))], "Eq(9**Rational(-3,2), Rational(1,27))")][i]
    c = [3, 2, 3][i]
    return P(f"$\\log_{{{b}}} {x}$ логарифмын утгыг олоорой.", f"Find the value of $\\log_{{{b}}} {x}$.", m(v), w, (f"${how}$.",) * 2,
             (f"Суурь ба доторх тоог хоёуланг нь {W(c, 'gen')} зэрэг болгож бичээрэй.", f"Write both the base and the number inside as powers of ${c}$."), [ch])


@B.kind("find-the-mistake", 2, [(2, 8, 3), (5, 25, 2), (3, 81, 4)])
def _(b, x, n):
    f = F(1, x)
    return P(f"Тэмүүлэн $\\log_{b} {f} = \\frac{{1}}{{{n}}}$ гэж бичжээ. Алдааг нь засаж зөв утгыг олоорой.", f"Temuulen wrote $\\log_{b} {f} = \\frac{{1}}{{{n}}}$. Correct the mistake and find the right value.",
             f"$-{n}$", [(f"${n}$", "sign", (f"${b}^{n} = {x}$. Урвуу тоо гаргахын тулд илтгэгч сөрөг байна.", f"${b}^{n} = {x}$. For the reciprocal the exponent has to be negative.")), (f"$-\\frac{{1}}{{{n}}}$", "upside-down", ("Бутархай илтгэгч язгуур өгнө, урвуу тоо биш.", "A fractional exponent gives a root, not a reciprocal.")), (f"$\\frac{{1}}{{{n}}}$", "upside-down", ("Энэ нь Тэмүүлэнгийн хариу. Бутархай илтгэгч язгуур өгнө.", "That is Temuulen's answer. A fractional exponent gives a root."))],
             (f"${b}^{{-{n}}} = {f}$ тул логарифм нь $-{n}$. Тэмүүлэнгийн илтгэгч урвуу тоо биш, язгуур өгнө.", f"${b}^{{-{n}}} = {f}$, so the logarithm is $-{n}$. Temuulen's exponent gives a root, not a reciprocal."),
             (f"${f}$-ийг ${b}$ суурьтай зэрэг болгож бичээрэй.".replace(f"${f}$-ийг", f"${f}$ тоог"), f"Write ${f}$ as a power of ${b}$."), [f"Eq({b}**(-{n}), Rational(1,{x}))"])


@B.kind("figure", 2, [(2,), (4,), (Q(1, 2),)])
def _(b):
    b = Q(b)
    one = ("$x = 1$ үед логарифм $0$ байна. Энэ нь бүх суурьт үнэн.", "At $x = 1$ the logarithm is $0$, whatever the base.")
    w = {Q(2): [("$8$", "arith", ("$\\log_b 8 = 3$ байна. $\\log_b x = 1$ байх $x$-ийг олно.", "The graph shows $\\log_b 8 = 3$. Find the $x$ with $\\log_b x = 1$.")), ("$1$", "arith", one), (m(F(1, 2)), "sign", ("График өсөж байгаа тул суурь $1$-ээс их.", "The graph rises, so the base is greater than $1$."))],
         Q(4): [("$2$", "arith", ("$x = 2$ үед өндөр $1$ хүрээгүй байна.", "At $x = 2$ the height has not reached $1$.")), ("$1$", "arith", one), (m(F(1, 4)), "sign", ("График өсөж байгаа тул суурь $1$-ээс их.", "The graph rises, so the base is greater than $1$."))],
         Q(1, 2): [("$2$", "sign", ("График буурч байгаа тул суурь $1$-ээс бага.", "The graph falls, so the base is less than $1$.")), ("$1$", "arith", one), ("$-2$", "sign", ("Суурь эерэг тоо байх ёстой.", "The base has to be positive."))]}[b]
    x0, y0 = (2, -1) if b < 1 else (int(b), 1)
    return P("Зурагт $y = \\log_b x$ функцийн график өгчээ. Суурь $b$-г олоорой.", "The graph of $y = \\log_b x$ is shown. Find the base $b$.", m(b), w,
             (f"График ${pt(x0, y0)}$ цэгийг дайрна: $b^{{{y0}}} = {x0}$, $b = {rat(b)}$.", f"The graph passes through ${pt(x0, y0)}$: $b^{{{y0}}} = {x0}$, so $b = {rat(b)}$."),
             ("Торны огтлолцол дээр орших цэгийг уншаад зэрэг ашиглан бичээрэй.", "Read a point on a grid corner and write it as a power."), [f"Eq({S(b)}**({y0}), {x0})"],
             fig=plane(x=(-1, 9), y=(-4, 4), paths=curve(lg(b), (0.05, 9), (-4, 4), 260)))


@B.kind("modelling", 2, [("6.4", 7), ("2.9", 3), ("11.02", 12)])
def _(k, n):
    r = ("$\\log N$ нь $N$-ийн өмнөх арвын зэргийн илтгэгчээс эхэлнэ.", "$\\log N$ starts at the exponent of the power of ten below $N$.")
    return P(f"Натурал тоо $N$-ийн аравтын логарифм $\\log N \\approx {k}$. $N$ хэдэн оронтой тоо вэ?", f"A whole number $N$ has $\\log N \\approx {k}$. How many digits does $N$ have?",
             f"${n}$", [(f"${n-1}$", "off-one", (f"$10^{{{n-1}}}$ тоо өөрөө ${n}$ оронтой.", f"$10^{{{n-1}}}$ itself already has ${n}$ digits.")), (f"${n+1}$", "off-one", (f"$N$ нь $10^{{{n}}}$-ээс бага.".replace(f"$10^{{{n}}}$-ээс", f"$10^{{{n}}}$ тооноос"), f"$N$ is less than $10^{{{n}}}$.")), (f"${nd(float(k)*10)}$", "multiply", ("Логарифмыг $10$-аар үржүүлэхгүй. Арвын зэргийн илтгэгч гэж уншина.", "Do not multiply by $10$. Read it as an exponent of ten."))],
             (f"$10^{{{n-1}}} < N < 10^{{{n}}}$. Ийм тоо ${n}$ оронтой.", f"$10^{{{n-1}}} < N < 10^{{{n}}}$. Such a number has ${n}$ digits."),
             ("$\\log 100 = 2$, харин $100$ хэдэн оронтой вэ?", "$\\log 100 = 2$. How many digits does $100$ have?"), [f"floor(Rational('{k}')) + 1 == {n}", f"{n-1} < Rational('{k}')", f"Rational('{k}') < {n}"])


@B.kind("compare", 2, [0, 1, 2])
def _(i):
    ex, vals, o = [(("\\log_5 1", "\\log_3 \\frac{1}{3}", "\\log_4 2"), ("0", "-1", "\\frac{1}{2}"), "bac"), (("\\log_9 3", "\\log_7 7", "\\log_2 \\frac{1}{4}"), ("\\frac{1}{2}", "1", "-2"), "cab"), (("\\log_3 9", "\\log_{100} 10", "\\log_2 1"), ("2", "\\frac{1}{2}", "0"), "cba")][i]
    ch = lambda q: "$" + " < ".join(q) + "$"
    al = [q for q in ("abc", "acb", "bac", "bca", "cab", "cba") if q not in (o, o[::-1])]
    given = ",\\ ".join(f"{n} = {e}" for n, e in zip("abc", ex))
    return P(f"${given}$. $a$, $b$, $c$-г $<$ тэмдгээр өсөх дарааллаар бичээрэй.", f"${given}$. Write $a$, $b$, $c$ in increasing order with $<$ signs.",
             ch(o), [(ch(o[::-1]), "order", ("Дарааллыг эсрэгээр бичжээ. Хамгийн багаас нь эхэлнэ.", "The order is reversed. Start with the smallest.")), *[(ch(q), "order") for q in al]],
             (f"$a = {vals[0]}$, $b = {vals[1]}$, $c = {vals[2]}$. Иймд {ch(o)}.", f"$a = {vals[0]}$, $b = {vals[1]}$, $c = {vals[2]}$. So {ch(o)}."),
             ("Аль нь сөрөг, аль нь тэг болохыг эхлээд тогтоогоорой.", "Decide first which is negative and which is zero.") if i == 0 else ("Логарифм бүрийн утгыг олоорой.", "Find the value of each logarithm."),
             [["Eq(3**(-1), Rational(1,3))", "Eq(4**Rational(1,2), 2)", "-1 < Rational(1,2)"], ["Eq(9**Rational(1,2), 3)", "Eq(2**(-2), Rational(1,4))"], ["Eq(3**2, 9)", "Eq(100**Rational(1,2), 10)"]][i])


@B.kind("multi-step", 3, [(2, 3, 81, 4, 2), (3, 2, 8, 3, 1), (2, 16, 4, Q(1, 2), -1)])
def _(a, b, x, i, v):
    return P(f"$\\log_{{{a}}} (\\log_{{{b}}} {x})$ илэрхийллийн утгыг олоорой.", f"Find the value of $\\log_{{{a}}} (\\log_{{{b}}} {x})$.",
             f"${v}$", [(m(Q(i)), "unfinished", ("Энэ нь зөвхөн дотор талын логарифм.", "That is only the inner logarithm.")), (m(Q(i) * a), "multiply", (f"Дотор талын утгыг {W(a, 'ins')} үржүүлжээ. Түүний логарифмыг олно.", f"The inner value was multiplied by ${a}$. Take its logarithm.")), (f"${v+1}$", "off-one"), (f"${v-1}$", "off-one")],
             (f"$\\log_{{{b}}} {x} = {rat(i)}$, $\\log_{{{a}}} {rat(i)} = {v}$.",) * 2, ("Дотор талын логарифмаас эхлээрэй.", "Start with the inner logarithm."), [f"Eq({b}**{S(i)}, {x})", f"Eq({a}**({v}), {S(i)})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Дасгал: логарифмын чанар", "Drill: the log laws"),
         ("Нийлбэр нь үржвэр, ялгавар нь ногдвор, өмнөх тоо нь илтгэгч болно.", "A sum becomes a product, a difference a quotient, and a number in front an exponent."),
         ("Логарифмыг хураах ба задлах, чанар хэрэглэж болохгүй тохиолдлыг таних.", "Collect and expand logarithms, and see when a law does not apply."),
         ("$\\log_b xy = \\log_b x + \\log_b y$, $\\log_b \\frac{x}{y} = \\log_b x - \\log_b y$, $\\log_b x^n = n\\log_b x$.",) * 2)


@C.kind("stripped-drill", 1, [0, 1, 2])
def _(i):
    e, r, w, how, ch = [
        ("\\log_3 x + \\log_3 y - \\log_3 z", "\\log_3 \\frac{xy}{z}", [("$\\log_3 (x + y - z)$", "split-sum", ("Нэмэхэд доторх нь үржигдэж, хасахад хуваагдана.", "Adding multiplies what is inside, and subtracting divides it.")), ("$\\log_3 \\frac{x}{yz}$", "quotient-law", ("$\\log_3 y$ нэмэгдэж байгаа тул $y$ хүртвэрт байна.", "$\\log_3 y$ is added, so $y$ belongs in the numerator.")), ("$\\log_3 xyz$", "sign", ("$\\log_3 z$ хасагдаж байгаа тул $z$ хуваарьт байна.", "$\\log_3 z$ is subtracted, so $z$ belongs in the denominator."))], "\\log_3 xy - \\log_3 z = \\log_3 \\frac{xy}{z}", ["Eq(3**(2+3-1), Rational(9*27,3))"]),
        ("2\\log_5 x - 3\\log_5 y", "\\log_5 \\frac{x^2}{y^3}", [("$\\log_5 \\frac{2x}{3y}$", "power-law"), ("$\\log_5 (x^2 - y^3)$", "quotient-law", ("Хасахад доторх нь хуваагдана, хасагдахгүй.", "Subtracting logarithms divides what is inside. It does not subtract it.")), ("$\\log_5 x^2y^3$", "sign", ("Хасах тэмдэг хуваахыг заана.", "The minus sign means a division."))], "\\log_5 x^2 - \\log_5 y^3 = \\log_5 \\frac{x^2}{y^3}", ["Eq(5**(2*3-3*1), Rational(125**2,5**3))"]),
        ("\\frac{1}{2}\\log_2 x + \\log_2 y", "\\log_2 (y\\sqrt{x})", [("$\\log_2 \\frac{xy}{2}$", "power-law"), ("$\\log_2 \\sqrt{xy}$", "power-law", ("$\\frac{1}{2}$ зөвхөн эхний логарифмын өмнө байна.", "The $\\frac{1}{2}$ stands only in front of the first logarithm.")), ("$\\log_2 (\\sqrt{x} + y)$", "split-sum", ("Нэмэхэд доторх нь үржигдэнэ, нэмэгдэхгүй.", "Adding logarithms multiplies what is inside. It does not add it."))], "\\log_2 \\sqrt{x} + \\log_2 y = \\log_2 (y\\sqrt{x})", ["Eq(2**(Rational(1,2)*4+3), 8*sqrt(16))"])][i]
    vs = "$x$, $y$, $z$" if i == 0 else "$x$, $y$"
    return P(f"Нэг логарифм болгон хураагаарай: ${e}$. {vs} эерэг.", f"Collect ${e}$ into one logarithm. {vs.replace('$, $z$', '$ and $z$') if i == 0 else '$x$ and $y$'} are positive.", f"${r}$", w, (f"${how}$.",) * 2,
             ("Өмнөх тоог эхлээд илтгэгч болгож оруулаарай.", "First move the number in front inside as an exponent.") if i else ("Нэмэх нь үржүүлэх, хасах нь хуваах.", "Adding means multiplying, subtracting means dividing."), ch)


@C.kind("stripped-drill", 2, [(2, "\\frac{x^3}{y}", 3, -1), (3, "(y^2\\sqrt{x})", Q(1, 2), 2), (5, "\\frac{1}{xy^4}", -1, -4)])
def _(b, e, p, q):
    p, q = Q(p), Q(q)
    t = lambda a, c: f"$m = {rat(a)},\\ n = {rat(c)}$"
    sgn = ("Хүртвэр дэх хэсэг эерэг, хуваарь дахь хэсэг сөрөг коэффициенттэй.", "A factor in the numerator has a positive coefficient and one in the denominator a negative one.")
    w = {2: [(t(3, 1), "sign", sgn), (t(-1, 3), "arith", ("$x$ ба $y$-ийн илтгэгчийг сольжээ.", "The exponents of $x$ and $y$ are swapped.")), (t(-3, 1), "sign", sgn)],
         3: [(t(2, Q(1, 2)), "arith", ("$x$ ба $y$-ийн илтгэгчийг сольжээ.", "The exponents of $x$ and $y$ are swapped.")), (t(-2, 2), "power-law", ("Язгуур бол $\\frac{1}{2}$ зэрэг.", "A square root is the power $\\frac{1}{2}$.")), (t(2, 2), "power-law", ("Язгуур бол $\\frac{1}{2}$ зэрэг.", "A square root is the power $\\frac{1}{2}$."))],
         5: [(t(1, 4), "sign", sgn), (t(-1, 4), "sign", ("$y^4$ ч мөн хуваарьт байна.", "$y^4$ is in the denominator too.")), (t(-4, -1), "arith", ("$x$ ба $y$-ийн илтгэгчийг сольжээ.", "The exponents of $x$ and $y$ are swapped."))]}[b]
    return P(f"$\\log_{b} {e} = m\\log_{b} x + n\\log_{b} y$ бол $m$ ба $n$-ийг олоорой. $x > 0$, $y > 0$.", f"$\\log_{b} {e} = m\\log_{b} x + n\\log_{b} y$ with $x > 0$ and $y > 0$. Find $m$ and $n$.",
             t(p, q), w, (f"${e.strip('()')} = x^{{{rat(p)}}} \\cdot y^{{{rat(q)}}}$. Илтгэгчүүд өмнө нь гарна: {t(p, q)}.", f"${e.strip('()')} = x^{{{rat(p)}}} \\cdot y^{{{rat(q)}}}$. The exponents come out in front: {t(p, q)}."),
             ("Доторхыг $x$ ба $y$-ийн зэргийн үржвэр болгож бичээрэй.", "Write the inside as a product of powers of $x$ and $y$."), [f"Eq({b}**(4*{S(p)} + 3*{S(q)}), ({b}**4)**{S(p)} * ({b}**3)**{S(q)})", f"Eq(4*{S(p)} + 3*{S(q)}, { {2: 'log(Rational((2**4)**3, 2**3), 2)', 3: 'log((3**3)**2*3**2, 3)', 5: '-(4 + 3*4)'}[b] })"])


@C.kind("reverse", 2, [0, 1, 2])
def _(i):
    e, v, how, w, ch = [
        ("\\log_3 5 + \\log_3 p = \\log_3 40", 8, "5p = 40,\\ p = 8", [("$35$", "product-law"), ("$200$", "product-law", ("$5$ ба $p$ үржигдэж $40$ болно.", "$5$ times $p$ makes $40$.")), ("$45$", "product-law")], "Eq(5*8, 40)"),
        ("\\log_2 60 - \\log_2 p = \\log_2 12", 5, "\\frac{60}{p} = 12,\\ p = 5", [("$48$", "quotient-law", ("Логарифмуудыг хасахад доторх тоонууд хуваагдана.", "Subtracting logarithms divides the numbers inside.")), ("$720$", "quotient-law", (f"{W(60, 'acc')} $p$-д хуваахад $12$ гарна.", "$60$ divided by $p$ makes $12$.")), (m(F(1, 5)), "upside-down")], "Eq(Rational(60,5), 12)"),
        ("2\\log_7 p = \\log_7 36", 6, "p^2 = 36,\\ p = 6", [("$18$", "power-law"), ("$-6$", "domain"), ("$1296$", "power-law", ("$p$-гийн квадрат $36$ болно. $36$-гийн квадратыг авахгүй.", "The square of $p$ is $36$. Do not square $36$."))], "Eq(6**2, 36)")][i]
    return P(f"${e}$ бол $p$-г олоорой.", f"Find $p$ if ${e}$.", f"${v}$", w, (f"${how}$.",) * 2,
             ("Өмнөх $2$ тоог илтгэгч болгож логарифмын дотор оруулаарай.", "Move the $2$ in front inside the logarithm as an exponent.") if i == 2 else ("Зүүн талыг нэг логарифм болгоорой.", "Make the left side one logarithm."), [ch])


@C.kind("find-the-mistake", 2, [(2, 4, 2, 5), (3, 2, 3, 3), (2, 2, 4, 4)])
def _(b, t, n, v):
    x = b ** t
    e = f"\\log_{b} ({' + '.join([str(x)]*n)})"
    split = " + ".join([str(t)] * n)
    return P(f"Билгүүн ${e} = {split} = {n*t}$ гэж бичжээ. Зөв утгыг олоорой.", f"Bilguun wrote ${e} = {split} = {n*t}$. Find the correct value.",
             f"${v}$", [(f"${n*t}$", "split-sum"), (m(Q(x * n, b)), "divide"), (f"${t}$", "unfinished", (f"Энэ нь зөвхөн нэг ${x}$-ийн логарифм.".replace(f"${x}$-ийн", W(x, "gen")), f"That is the logarithm of a single ${x}$.")), (f"${v+1}$", "off-one")],
             (f"Эхлээд хаалтны доторхыг нэмнэ: ${x*n} = {b}^{v}$. Утга нь ${v}$.", f"Add inside the brackets first: ${x*n} = {b}^{v}$. The value is ${v}$."),
             ("Логарифмын чанар үржвэрт хамаарна. Энд нийлбэр байна.", "The law is about a product. Here there is a sum."), [f"Eq({b}**{v}, {x}*{n})", f"Eq({b}**{t}, {x})"])


@C.kind("find-the-mistake", 3, [(2, 64, 4), (2, 256, 16), (3, 729, 9)])
def _(b, x, y):
    i, j = round(math.log(x, b)), round(math.log(y, b))
    v = i // j
    q = f"\\frac{{\\log_{b} {x}}}{{\\log_{b} {y}}}"
    return P(f"Номин ${q} = \\log_{b} \\frac{{{x}}}{{{y}}} = {i-j}$ гэж бодов. Зөв утгыг олоорой.", f"Nomin worked out ${q} = \\log_{b} \\frac{{{x}}}{{{y}}} = {i-j}$. Find the correct value.",
             f"${v}$", [(f"${i-j}$", "quotient-law"), (f"${x//y}$", "divide", ("Доторх тоонуудыг хуваажээ. Логарифмын утгуудыг хуваана.", "The numbers inside were divided. Divide the values of the logarithms.")), (f"${i}$", "unfinished", ("Энэ нь зөвхөн хүртвэрийн утга.", "That is only the numerator."))],
             (f"Хүртвэр ${i}$, хуваарь ${j}$: $\\frac{{{i}}}{{{j}}} = {v}$. Номингийн хэрэглэсэн чанар ялгаварт хамаарна.", f"The numerator is ${i}$ and the denominator is ${j}$: $\\frac{{{i}}}{{{j}}} = {v}$. The law Nomin used is for a difference."),
             ("Хоёр логарифмыг тус тусад нь бодоорой.", "Work out the two logarithms separately."), [f"Eq({b}**{i}, {x})", f"Eq({b}**{j}, {y})", f"Eq(Rational({i},{j}), {v})"])


@C.kind("compare", 3, [(2, 8, 3, 2), (3, 9, 2, 3), (10, 1000, 3, 3)])
def _(b, x, i, n):
    a, c = i ** n, i * n
    return P(f"$A = ({L(b, x)})^{n}$, $B = {L(b, f'({x}^{n})')}$. $A - B$ ялгаврыг олоорой.", f"$A = ({L(b, x)})^{n}$ and $B = {L(b, f'({x}^{n})')}$. Find $A - B$.",
             f"${a-c}$", [("$0$", "power-law", ("Логарифмын зэрэг ба зэргийн логарифм өөр. Тус бүрийг бодоорой.", "A power of a logarithm is not the logarithm of a power. Work out each one.")), (f"${a}$", "unfinished", ("Энэ нь зөвхөн $A$.", "That is only $A$.")), (f"${c-a}$", "sign", ("Хасах дарааллыг сольжээ.", "The subtraction is the wrong way round."))],
             (f"$A = {i}^{n} = {a}$, $B = {n} \\cdot {i} = {c}$, $A - B = {a-c}$.",) * 2, ("Аль нь логарифмаа зэрэгт дэвшүүлж, аль нь доторх тоогоо дэвшүүлж байна вэ?", "Which one raises the logarithm to a power and which one raises the number inside?"), [f"Eq({b}**{i}, {x})", f"Eq({b}**{c}, {x}**{n})", f"Eq({i}**{n} - {c}, {a-c})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Чанар ашиглан бодох", "Computing with the laws"),
         ("Хурааж нэг логарифм болгоно, эсвэл мэдэгдэж буй логарифмууд руу задална.", "Collect into one logarithm, or expand into logarithms you know."),
         ("Логарифмын чанараар утга олох, логарифмыг бусад логарифмаар илэрхийлэх.", "Find values with the log laws and express one logarithm through others."),
         ("Доторх тоог үржигдэхүүнд задлаарай. Хүснэгтийн тоонуудаас үржвэр, ногдвороор гаргана.", "Factor the number inside and build it from the known numbers by multiplying and dividing."))


@D.kind("direct", 1, [0, 1, 2])
def _(i):
    e, v, how, w, ch = [
        ("\\log_6 8 + \\log_6 27", 3, "\\log_6 (8 \\cdot 27) = \\log_6 216 = 3", [("$216$", "unfinished", ("Энэ нь доторх тоо. Логарифмыг нь олно.", "That is the number inside. Find its logarithm.")), ("$36$", "divide"), ("$2$", "off-one"), ("$4$", "off-one")], ["Eq(6**3, 8*27)"]),
        ("\\log_3 162 - \\log_3 2", 4, "\\log_3 \\frac{162}{2} = \\log_3 81 = 4", [("$81$", "unfinished", ("Энэ нь доторх тоо. Логарифмыг нь олно.", "That is the number inside. Find its logarithm.")), ("$27$", "divide"), ("$3$", "off-one"), ("$5$", "off-one")], ["Eq(3**4, Rational(162,2))"]),
        ("2\\log_{12} 3 + \\log_{12} 16", 2, "\\log_{12} (3^2 \\cdot 16) = \\log_{12} 144 = 2", [("$144$", "unfinished", ("Энэ нь доторх тоо. Логарифмыг нь олно.", "That is the number inside. Find its logarithm.")), ("$12$", "divide"), ("$3$", "off-one"), ("$1$", "off-one")], ["Eq(12**2, 3**2*16)"])][i]
    return P(f"Хураагаад утгыг нь олоорой: ${e}$.", f"Collect into one logarithm and find the value: ${e}$.", f"${v}$", w, (f"${how}$.",) * 2, ("Тус тусад нь бодоход бүхэл тоо гарахгүй. Эхлээд нэгтгээрэй.", "Separately they are not whole numbers. Combine them first."), ch)


@D.kind("figure", 2, [0, 1, 2])
def _(i):
    b, segs, whole, x, how, w, ch = [
        ("₂", [("log₂ 12", 3), ("x", 2.2)], "log₂ 96", 3, "x = \\log_2 96 - \\log_2 12 = \\log_2 8 = 3", [("$84$", "quotient-law", ("Доторх тоонуудыг хасжээ. Уртуудыг хасахад тоонууд хуваагдана.", "The numbers inside were subtracted. Subtracting the lengths divides the numbers.")), ("$8$", "unfinished", ("Энэ нь доторх тоо. Урт нь түүний логарифм.", "That is the number inside. The length is its logarithm.")), ("$4$", "off-one")], ["Eq(2**3, Rational(96,12))"]),
        ("₃", [("x", 1.7), ("x", 1.7), ("log₃ 5", 2)], "log₃ 45", 1, "2x = \\log_3 45 - \\log_3 5 = \\log_3 9 = 2,\\ x = 1", [("$2$", "unfinished", ("Энэ нь хоёр $x$-ийн нийлбэр.", "That is two $x$ together.")), ("$9$", "unfinished", ("Энэ нь доторх тоо. Урт нь түүний логарифм, дараа нь хоёрт хуваана.", "That is the number inside. Take its logarithm, then halve it.")), ("$20$", "quotient-law", ("Доторх тоонуудыг хасжээ. Уртуудыг хасахад тоонууд хуваагдана.", "The numbers inside were subtracted. Subtracting the lengths divides the numbers."))], ["Eq(3**(2*1), Rational(45,5))"]),
        ("₅", [("log₅ 3", 1.6), ("log₅ 3", 1.6), ("x", 2)], "log₅ 225", 2, "x = \\log_5 225 - 2\\log_5 3 = \\log_5 \\frac{225}{9} = 2", [("$25$", "unfinished", ("Энэ нь доторх тоо. Урт нь түүний логарифм.", "That is the number inside. The length is its logarithm.")), ("$219$", "quotient-law", ("Доторх тоонуудыг хасжээ. Уртуудыг хасахад тоонууд хуваагдана.", "The numbers inside were subtracted. Subtracting the lengths divides the numbers.")), ("$1$", "off-one")], ["Eq(5**2, Rational(225,3**2))"])][i]
    pts, objs, at = {"a0": (0, 1.3)}, [], 0
    for n, (lb, k) in enumerate(segs):
        at += k
        pts[f"a{n+1}"] = (at, 1.3)
        objs.append(seg(f"a{n}", f"a{n+1}", lb))
    for n in range(len(segs) + 1):
        pts[f"u{n}"], pts[f"d{n}"] = (pts[f"a{n}"][0], 1.45), (pts[f"a{n}"][0], 1.15)
        objs.append(seg(f"u{n}", f"d{n}"))
    pts.update(p=(0, 0), q=(at, 0), pu=(0, .15), pd=(0, -.15), qu=(at, .15), qd=(at, -.15))
    objs += [seg("p", "q", whole), seg("pu", "pd"), seg("qu", "qd")]
    return P("Зураг дээрх дээд ба доод хэрчмийн нийт урт тэнцүү. $x$-ийг олоорой.", "The upper and the lower segment have the same total length. Find $x$.", f"${x}$", w, (f"${how}$.",) * 2,
             ("Доод хэрчмээс мэдэгдэж буй хэсгийг хасаарай.", "Take the known part away from the lower segment."), ch, fig=geo_fig(pts, objs, height=130))


@D.kind("figure", 2, [0, 1, 2])
def _(i):
    x, v, how, w, ch = [
        ("12", "1.079", "2 \\cdot 0.301 + 0.477 = 1.079", [("$0.778$", "arith", ("Энэ нь $\\log 6$. $12 = 2 \\cdot 2 \\cdot 3$.", "That is $\\log 6$. $12 = 2 \\cdot 2 \\cdot 3$.")), ("$1.255$", "arith", ("Энэ нь $\\log 18$. $12 = 2 \\cdot 2 \\cdot 3$.", "That is $\\log 18$. $12 = 2 \\cdot 2 \\cdot 3$.")), ("$0.287$", "product-law", ("Логарифмуудыг үржүүлжээ. Үржвэрийн логарифм нь нийлбэр.", "The logarithms were multiplied. The logarithm of a product is a sum."))], ["Eq(2**2*3, 12)", "Eq(2*Rational('0.301')+Rational('0.477'), Rational('1.079'))"]),
        ("1.5", "0.176", "\\log \\frac{3}{2} = 0.477 - 0.301 = 0.176", [("$0.778$", "sign", ("Энэ нь $\\log 6$. Хуваахад логарифмуудыг хасна.", "That is $\\log 6$. For a division subtract the logarithms.")), ("$1.585$", "quotient-law", ("Логарифмуудыг хуваажээ. Ногдворын логарифм нь ялгавар.", "The logarithms were divided. The logarithm of a quotient is a difference.")), ("$-0.176$", "upside-down")], ["Eq(Rational(3,2), Rational('1.5'))", "Eq(Rational('0.477')-Rational('0.301'), Rational('0.176'))"]),
        ("18", "1.255", "0.301 + 2 \\cdot 0.477 = 1.255", [("$1.079$", "arith", ("Энэ нь $\\log 12$. $18 = 2 \\cdot 3 \\cdot 3$.", "That is $\\log 12$. $18 = 2 \\cdot 3 \\cdot 3$.")), ("$0.778$", "arith", ("Энэ нь $\\log 6$. $18 = 2 \\cdot 3 \\cdot 3$.", "That is $\\log 6$. $18 = 2 \\cdot 3 \\cdot 3$.")), ("$0.653$", "sign", ("Үржвэрийн логарифмд логарифмуудыг нэмнэ, хасахгүй.", "For a product add the logarithms, do not subtract them."))], ["Eq(2*3**2, 18)", "Eq(Rational('0.301')+2*Rational('0.477'), Rational('1.255'))"])][i]
    t = table(["$x$", "$2$", "$3$"], [["$\\log x$", "$0.301$", "$0.477$"]])
    return P(f"Хүснэгтэд аравтын логарифмын ойролцоо утгыг өгчээ. Үүнийг ашиглан $\\log {x}$ утгыг мянганы нэгийн нарийвчлалтай олоорой.{t}", f"The table gives approximate logarithms to base ten. Use it to find $\\log {x}$ to three decimal places.{t}",
             f"${v}$", w, (f"${how}$.",) * 2, (f"${x}$ тоог $2$ ба $3$-ын үржвэр эсвэл ногдвор болгож бичээрэй.", f"Write ${x}$ as a product or a quotient of $2$ and $3$."), ch)


@D.kind("recall", 3, [0, 1, 2])
def _(i):
    b, c, x, r, how, w, ch = [
        (2, 3, "24", "a + 3", "24 = 2^3 \\cdot 3,\\ \\log_2 24 = 3 + a", [("$3a$", "product-law", ("Үржвэрийн логарифм нь нийлбэр, үржвэр биш.", "The logarithm of a product is a sum, not a product.")), ("$a + 8$", "unfinished", ("$8$-ын логарифмыг аваагүй байна: $\\log_2 8 = 3$.", "The logarithm of $8$ was not taken: $\\log_2 8 = 3$.")), ("$8a$", "product-law", ("$24 = 8 \\cdot 3$, гэхдээ үржвэрийн логарифм нь нийлбэр.", "$24 = 8 \\cdot 3$, but the logarithm of a product is a sum."))], ["Eq(2**3*3, 24)"]),
        (3, 2, F(8, 9), "3a - 2", "\\frac{8}{9} = \\frac{2^3}{3^2},\\ \\log_3 \\frac{8}{9} = 3a - 2", [("$a^3 - 2$", "power-law", ("Илтгэгч үржүүлэгч болж гарна: $\\log_3 2^3 = 3a$.", "The exponent comes out as a factor: $\\log_3 2^3 = 3a$.")), ("$3a + 2$", "sign", ("$9$ хуваарьт байгаа тул логарифмыг нь хасна.", "$9$ is in the denominator, so its logarithm is subtracted.")), (m(F("3a", 2)), "quotient-law")], ["Eq(Rational(2**3,3**2), Rational(8,9))"]),
        (5, 2, "1000", "3a + 3", "1000 = 2^3 \\cdot 5^3,\\ \\log_5 1000 = 3a + 3", [("$a + 3$", "power-law", ("$2$ мөн гурван удаа үржигдэнэ: $1000 = 2^3 \\cdot 5^3$.", "$2$ is also taken three times: $1000 = 2^3 \\cdot 5^3$.")), ("$a^3 + 3$", "power-law", ("Илтгэгч үржүүлэгч болж гарна: $\\log_5 2^3 = 3a$.", "The exponent comes out as a factor: $\\log_5 2^3 = 3a$.")), ("$9a$", "product-law", ("Үржвэрийн логарифм нь нийлбэр, үржвэр биш.", "The logarithm of a product is a sum, not a product."))], ["Eq(2**3*5**3, 1000)"])][i]
    return P(f"$\\log_{b} {c} = a$ бол $\\log_{b} {x}$ логарифмыг $a$-аар илэрхийлээрэй.", f"Let $\\log_{b} {c} = a$. Write $\\log_{b} {x}$ in terms of $a$.", f"${r}$", w, (f"${how}$.",) * 2,
             (f"Доторх тоог ${b}$ ба ${c}$ гэсэн тоонуудын зэргээр илэрхийлээрэй.", f"Write the number inside with powers of ${b}$ and ${c}$."), ch)


@D.kind("explain", 3, [(2, "\\log_2 x", 8, 1), (10, "\\log x", 100, -1), (3, "\\log_3 x", 81, 1)])
def _(b, e, k, s):
    d = round(math.log(k, b)) * s
    op = ("нэмэгдвэл", "is multiplied by") if s > 0 else ("багасвал", "is divided by")
    return P(f"Эерэг тоо $x$ нь ${k}$ дахин {op[0]} ${e}$ хэдээр өөрчлөгдөх вэ? Буурсан бол хасах тэмдэгтэй бичээрэй.", f"A positive number $x$ {op[1]} ${k}$. By how much does ${e}$ change? Use a minus sign if it falls.",
             f"${d}$", [(f"${s*k}$", "unfinished", (f"Энэ нь доторх тоо хэд дахин өөрчлөгдсөнийг заана. {W(k, 'gen')} логарифмыг олно.", f"That says by what factor the number inside changes. Find the logarithm of ${k}$.")) if s > 0 else ("$-100$", "unfinished", (f"{W(100, 'gen')} логарифмыг олно.", "Find the logarithm of $100$.")), (f"${-d}$", "sign", ("Өсөх, буурахыг шалгаарай.", "Check whether it rises or falls.")), (m(Q(k, b) * s), "divide"), (f"${d+1}$", "off-one")],
             (f"${L(b, f'{k}x')} = {L(b, 'x')} + {L(b, k)} = {L(b, 'x')} + {d}$." if s > 0 else f"${L(b, F('x', k))} = {L(b, 'x')} - {L(b, k)} = {L(b, 'x')} - {-d}$.",) * 2,
             ("Шинэ тооны логарифмыг чанараар задлаарай.", "Expand the logarithm of the new number."), [f"Eq({b}**({d}), {'Rational(1,%d)' % k if s < 0 else k})"])


@D.kind("modelling", 3, [(2, 40, "0.301", 13), (3, 50, "0.477", 24), (7, 30, "0.845", 26)])
def _(a, n, l, v):
    p = Q(l) * n
    return P(f"$\\log {a} \\approx {l}$. ${a}^{{{n}}}$ тоо хэдэн оронтой вэ?", f"$\\log {a} \\approx {l}$. How many digits does ${a}^{{{n}}}$ have?",
             f"${v}$", [(f"${v-1}$", "off-one", (f"$10^{{{v-1}}}$ тоо өөрөө ${v}$ оронтой.", f"$10^{{{v-1}}}$ itself already has ${v}$ digits.")), (f"${n}$", "unfinished", ("Энэ нь илтгэгч. Суурь нь $10$ биш тул оронгийн тоо өөр байна.", "That is the exponent. The base is not $10$, so the number of digits is different.")), (f"${v+1}$", "off-one", (f"Тоо $10^{{{v}}}$-ээс бага.".replace(f"$10^{{{v}}}$-ээс", f"$10^{{{v}}}$ тооноос"), f"The number is less than $10^{{{v}}}$."))],
             (f"$\\log {a}^{{{n}}} = {n} \\cdot \\log {a} \\approx {nd(p)}$. Тоо $10^{{{v-1}}}$ ба $10^{{{v}}}$-ийн хооронд, иймд ${v}$ оронтой.", f"$\\log {a}^{{{n}}} = {n} \\cdot \\log {a} \\approx {nd(p)}$. The number is between $10^{{{v-1}}}$ and $10^{{{v}}}$, so it has ${v}$ digits."),
             ("Зэргийн чанараар логарифмыг нь олоорой.", "Find its logarithm with the power law."), [f"10**({v}-1) <= {a}**{n}", f"{a}**{n} < 10**{v}"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Илтгэгч тэгшитгэл", "Exponential equations"),
         ("Зэргийг ганцааранг нь үлдээгээд суурийг тааруулна, эсвэл логарифм авна.", "Get the power alone, then match the bases or take a logarithm."),
         ("Илтгэгч тэгшитгэлийг ижил суурь болон логарифмаар бодож, загварт хэрэглэх.", "Solve exponential equations with equal bases or logarithms and use them in models."),
         ("$b^x = c$ бол $x = \\log_b c$. Суурь ижил бол илтгэгчүүд тэнцүү.", "If $b^x = c$ then $x = \\log_b c$. With equal bases the exponents are equal."))


@E.kind("direct", 1, [(3, 2, -1, 14, 5), (2, 3, 4, 18, 7), (4, 7, 3, 15, 3)])
def _(k, b, c, d, v):
    return P(f"${k} \\cdot {b}^x {sg(c)} = {d}$ тэгшитгэлийг бодоорой. Хариуны яг утгыг логарифмаар бичээрэй.", f"Solve ${k} \\cdot {b}^x {sg(c)} = {d}$. Write the exact answer as a logarithm.",
             f"$x = {L(b, v)}$", [(f"$x = {L(v, b)}$", "swap-base"), (f"$x = {rat(Q(v, b))}$", "divide"), (f"$x = {L(b, d - c)}$", "unfinished", (f"Логарифм авахын өмнө {W(k, 'dat')} хуваах үлджээ.", f"Divide by ${k}$ before taking the logarithm.")), (f"$x = {L(b, d)}$", "unfinished", ("Зэргийг ганцааранг нь үлдээгээгүй байна.", "The power is not alone yet."))],
             (f"${k} \\cdot {b}^x = {d-c}$, ${b}^x = {v}$, $x = {L(b, v)}$.",) * 2, (f"Эхлээд ${b}^x$-ийг ганцааранг нь үлдээгээрэй.", f"First get ${b}^x$ on its own."), [f"Eq({k}*{v} + ({c}), {d})"])


@E.kind("recall", 2, [0, 1, 2])
def _(i):
    e, v, how, w, ch = [
        ("4^x = 8^{x - 1}", 3, "2^{2x} = 2^{3x - 3},\\ 2x = 3x - 3,\\ x = 3", [("$1$", "arith", ("$8^{x-1} = 2^{3(x-1)}$. $3$-аар $x$-ийг ч, $1$-ийг ч үржүүлнэ.", "$8^{x-1} = 2^{3(x-1)}$. Multiply both $x$ and $1$ by $3$.")), ("$-3$", "sign", ("Гишүүдийг шилжүүлэх тэмдгээ шалгаарай.", "Check the signs when moving terms.")), ("$2$", "multiply", ("Суурийг илтгэгчээр үржүүлжээ. Хоёр талыг $2$-ын зэрэг болгоно.", "The bases were multiplied by the exponents. Write both sides as powers of $2$."))], ["Eq(4**3, 8**(3-1))"]),
        ("9^{x + 1} = 27^x", 2, "3^{2x + 2} = 3^{3x},\\ 2x + 2 = 3x,\\ x = 2", [("$1$", "arith", ("$9^{x+1} = 3^{2(x+1)}$. $2$-оор $x$-ийг ч, $1$-ийг ч үржүүлнэ.", "$9^{x+1} = 3^{2(x+1)}$. Multiply both $x$ and $1$ by $2$.")), ("$-2$", "sign", ("Гишүүдийг шилжүүлэх тэмдгээ шалгаарай.", "Check the signs when moving terms.")), (m(F(1, 2)), "multiply", ("Суурийг илтгэгчээр үржүүлжээ. Хоёр талыг $3$-ын зэрэг болгоно.", "The bases were multiplied by the exponents. Write both sides as powers of $3$."))], ["Eq(9**(2+1), 27**2)"]),
        ("25^x = \\left(\\frac{1}{5}\\right)^{x - 6}", 2, "5^{2x} = 5^{-x + 6},\\ 2x = 6 - x,\\ x = 2", [("$-2$", "sign", ("Хасах тэмдэг $x - 6$ илэрхийллийг бүхэлд нь үржүүлнэ: $-x + 6$.", "The minus sign multiplies the whole of $x - 6$: $-x + 6$.")), ("$-6$", "sign", ("$\\frac{1}{5} = 5^{-1}$. Хасах тэмдгийг орхижээ.", "$\\frac{1}{5} = 5^{-1}$. The minus sign was left out.")), ("$6$", "sign", ("Гишүүдийг шилжүүлэх тэмдгээ шалгаарай.", "Check the signs when moving terms."))], ["Eq(25**2, Rational(1,5)**(2-6))"])][i]
    c = [2, 3, 5][i]
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", f"${v}$", w, (f"${how}$.",) * 2, (f"Хоёр талыг {W(c, 'gen')} зэрэг болгож бичээрэй.", f"Write both sides as powers of ${c}$."), ch)


@E.kind("figure", 2, [(2, 6), (3, 5), (4, 7)])
def _(b, c):
    return P(f"Зурагт $y = {b}^x$ функцийн график ба $y = {c}$ шулуун өгчээ. Тэдний огтлолцлын цэгийн $x$ координатын яг утгыг логарифмаар бичээрэй.", f"The graph of $y = {b}^x$ and the line $y = {c}$ are shown. Write the exact $x$-coordinate of the point where they meet, as a logarithm.",
             f"${L(b, c)}$", [(f"${L(c, b)}$", "swap-base"), (m(Q(c, b)), "divide"), (f"${b}^{c}$", "swap-base", ("Энэ нь зэргийн утга. $x$ нь илтгэгч.", "That is the value of a power. $x$ is the exponent."))],
             (f"Огтлолцлын цэгт ${b}^x = {c}$, иймд $x = {L(b, c)}$.", f"Where they meet, ${b}^x = {c}$, so $x = {L(b, c)}$."),
             ("Огтлолцлын цэгт хоёр $y$ тэнцүү.", "At the point where they meet the two values of $y$ are equal."), [f"Eq({b}**(log({c})/log({b})), {c})"], fig=plane(x=(-3, 5), y=(-1, 9), paths=curve(lambda t: b ** t, (-3, 5), (-1, 9)), lines=[(0, c, None, True)]))


@E.kind("reverse", 3, [0, 1, 2])
def _(i):
    e, v, how, w, ch = [
        ("2^x \\cdot 5^x = 1000", Q(3), "10^x = 1000,\\ x = 3", [("$100$", "divide"), (m(F(3, 2)), "arith", ("Илтгэгчүүдийг нэмжээ. Суурь өөр, илтгэгч ижил тул сууриудыг үржүүлнэ.", "The exponents were added. The exponents are equal, so multiply the bases.")), ("$2$", "off-one"), ("$4$", "off-one")], ["Eq(2**3*5**3, 1000)"]),
        ("4^x \\cdot 25^x = 10", Q(1, 2), "100^x = 10,\\ x = \\frac{1}{2}", [(m(F(1, 4)), "arith", ("Илтгэгчүүдийг нэмжээ. Суурь өөр, илтгэгч ижил тул сууриудыг үржүүлнэ.", "The exponents were added. The exponents are equal, so multiply the bases.")), ("$2$", "upside-down"), (m(F(1, 10)), "divide")], ["Eq(4**Rational(1,2)*25**Rational(1,2), 10)"]),
        ("\\frac{12^x}{3^x} = 32", Q(5, 2), "4^x = 32,\\ 2^{2x} = 2^5,\\ x = \\frac{5}{2}", [("$8$", "divide"), ("$5$", "unfinished", ("$32 = 2^5$, гэхдээ суурь нь $4$.", "$32 = 2^5$, but the base is $4$.")), (m(F(2, 5)), "upside-down")], ["Eq(4**Rational(5,2), 32)", "Eq(12/3, 4)"])][i]
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", m(v), w, (f"${how}$.",) * 2, ("Илтгэгч ижил үед сууриудыг үржүүлж эсвэл хувааж болно.", "When the exponents are equal, the bases can be multiplied or divided."), ch)


@E.kind("recall", 3, [(2, 6, 8, (2, 4), (1, 2)), (3, 10, 9, (1, 9), (0, 2)), (2, 4, -32, (-4, 8), (None, 3))])
def _(b, p, q, us, xs):
    s = b * b
    e = f"{s}^x - {p} \\cdot {b}^x {sg(q)} = 0"
    quad = f"t^2 - {p}t {sg(q)} = 0"
    t1, t2 = us
    x = lambda *v: "$" + ",\\ ".join(f"x = {k}" for k in v) + "$"
    if xs[0] is None:
        a = x(3)
        w = [(x(-2, 3), "domain", ("$2^x = -4$ шийдгүй. Зэргийн утга үргэлж эерэг.", "$2^x = -4$ has no solution. A power is always positive.")), (x(-4, 8), "unfinished", ("Эдгээр нь $2^x$-ийн утга. $x$-ийг олох үлджээ.", "Those are values of $2^x$. $x$ is still to be found.")), (x(8), "unfinished", ("Энэ нь $2^x$-ийн утга. $x$-ийг олох үлджээ.", "That is the value of $2^x$. $x$ is still to be found."))]
        how = (f"$t = 2^x$: ${quad}$, $t = -4$ эсвэл $t = 8$. $2^x = -4$ шийдгүй, $2^x = 8$ үед $x = 3$.", f"Let $t = 2^x$: ${quad}$, so $t = -4$ or $t = 8$. $2^x = -4$ has no solution, and $2^x = 8$ gives $x = 3$.")
    else:
        a = x(*xs)
        w = [(x(t1, t2), "unfinished", (f"Эдгээр нь ${b}^x$-ийн утга. $x$-ийг олох үлджээ.", f"Those are values of ${b}^x$. $x$ is still to be found.")), (x(xs[1]), "unfinished", ("Нөгөө шийдийг орхижээ.", "The other solution is missing.")), (x(xs[0]), "unfinished", ("Нөгөө шийдийг орхижээ.", "The other solution is missing."))]
        how = (f"$t = {b}^x$: ${quad}$, $t = {t1}$ эсвэл $t = {t2}$. Эндээс $x = {xs[0]}$ эсвэл $x = {xs[1]}$.", f"Let $t = {b}^x$: ${quad}$, so $t = {t1}$ or $t = {t2}$. Then $x = {xs[0]}$ or $x = {xs[1]}$.")
    return P(f"${e}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all the solutions of ${e}$.", a, w, how,
             (f"${s}^x = ({b}^x)^2$ гэдгийг ашиглаж $t = {b}^x$ гэж тэмдэглээрэй.", f"Use ${s}^x = ({b}^x)^2$ and put $t = {b}^x$."), [f"Eq({s}**{k} - {p}*{b}**{k} + ({q}), 0)" for k in xs if k is not None] + [f"Eq({t1}*{t2}, {q})", f"Eq({t1}+{t2}, {p})"])


@E.kind("modelling", 3, [(300, 12000, 2, "хоёр", "doubles", 3, 5, "2.3"), (50, 4500, 3, "гурав", "triples", 2, 10, "2.1"), (200, 4800, 2, "хоёр", "doubles", 3, 3, "1.6")])
def _(a, z, b, wm, we, k, r, l):
    q = z // a
    v = k + Q(l)
    return P(f"Шилэн саванд ${a}$ бактери байв. Тоо нь цаг бүр {wm} дахин нэмэгдэнэ. Хэдэн цагийн дараа ${big(z)}$ болох вэ? ${L(b, r)} \\approx {l}$ гэж аваад хариуг аравны нэгийн нарийвчлалтай бичээрэй.", f"A jar holds ${a}$ bacteria. The number {we} every hour. After how many hours does it reach ${big(z)}$? Take ${L(b, r)} \\approx {l}$ and give one decimal place.",
             f"${nd(v)}$", [(f"${l}$", "unfinished", (f"Энэ нь зөвхөн ${L(b, r)}$. ${b**k}$ гэсэн үржигдэхүүн үлджээ.", f"That is only ${L(b, r)}$. The factor ${b**k}$ is left out.")), (f"${nd(k*Q(l))}$", "product-law", ("Логарифмуудыг үржүүлжээ. Үржвэрийн логарифм нь нийлбэр.", "The logarithms were multiplied. The logarithm of a product is a sum.")), (m(Q(q, b)), "divide", ("Тоо тогтмол хэмжээгээр биш, тогтмол харьцаагаар өсөж байна. Тиймээс хуваахгүй, логарифм авна.", "It grows by a factor, not by a fixed amount, so take a logarithm instead of dividing."))],
             (f"${b}^t = {F(big(z), a)} = {q}$, $t = {L(b, q)} = {L(b, b**k)} + {L(b, r)} \\approx {k} + {l} = {nd(v)}$.",) * 2, (f"${b}^t$ хэдтэй тэнцүү болохыг олоод логарифмыг нь задлаарай.", f"Find what ${b}^t$ equals and expand its logarithm."), [f"Eq(Rational({z},{a}), {b}**{k}*{r})", f"Abs({b}**Rational('{nd(v)}') - {q}) < {q}*Rational(1,10)"])


@E.kind("modelling", 3, [(10, 2, "0.041", "0.301", 8, "хоёр", "twice"), (20, 3, "0.079", "0.477", 7, "гурав", "three times"), (5, 2, "0.021", "0.301", 15, "хоёр", "twice")])
def _(p, k, l1, l2, n, wm, we):
    b = nd(1 + Q(p, 100))
    q = float(Q(l2) / Q(l1))
    lin_ = 100 * (k - 1) // p
    return P(f"Хадгаламж жил бүр ${p}\\%$-ийн нийлмэл хүүгээр өснө. Эхний дүнгээсээ {wm} дахинаас илүү болоход хамгийн багадаа хэдэн бүтэн жил хэрэгтэй вэ? $\\log {b} \\approx {l1}$, $\\log {k} \\approx {l2}$.", f"Savings grow at ${p}\\%$ compound interest a year. After how many full years are they first more than {we} the starting amount? $\\log {b} \\approx {l1}$, $\\log {k} \\approx {l2}$.",
             f"${n}$", [(f"${n-1}$", "off-one", (f"${n-1}$ жилийн дараа хараахан хүрээгүй. Дараагийн бүтэн жилийг авна.", f"It is not there yet after ${n-1}$ years. Take the next full year.")), (f"${lin_}$", "divide", ("Энгийн хүүгээр бодсон байна. Нийлмэл хүү илтгэгч тэгшитгэл өгнө.", "That is simple interest. Compound interest gives an exponential equation.")), (f"${n+1}$", "off-one", ("Нөхцөл үүнээс өмнөх жилд аль хэдийн биелсэн.", "The condition was already met a year before."))],
             (f"${b}^t = {k}$. Хоёр талын логарифмыг авна: $t \\cdot \\log {b} = \\log {k}$, $t \\approx \\frac{{{l2}}}{{{l1}}} \\approx {q:.2f}$. Иймд ${n}$ жил.", f"${b}^t = {k}$. Take logarithms: $t \\cdot \\log {b} = \\log {k}$, $t \\approx \\frac{{{l2}}}{{{l1}}} \\approx {q:.2f}$. So ${n}$ years."),
             (f"${b}^t = {k}$ тэгшитгэлийн хоёр талын аравтын логарифмыг аваарай.", f"Take the logarithm of both sides of ${b}^t = {k}$."), [f"Rational('{b}')**{n} > {k}", f"Rational('{b}')**({n}-1) < {k}"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Логарифм тэгшитгэл", "Logarithmic equations"),
          ("Бодсоныхоо дараа логарифм бүрийн доторх илэрхийлэл эерэг эсэхийг шалгаарай.", "After solving, check that the inside of every logarithm is positive."),
          ("Логарифм тэгшитгэлийг зэрэг ашиглан бодож, илүү шийдийг хасах.", "Solve logarithmic equations through powers and reject false roots."),
          ("$\\log_b A = y$ бол $A = b^y$. $\\log_b A = \\log_b B$ бол $A = B > 0$.", "If $\\log_b A = y$ then $A = b^y$. If $\\log_b A = \\log_b B$ then $A = B > 0$."))


@F_.kind("direct", 1, [(2, 3, 1, 1, 5), (3, 2, -5, -4, 8), (4, 5, 3, 7, 11)])
def _(k, b, p, q, r):
    y = (r - q) // k
    v = b ** y - p
    return P(f"${k}{L(b, f'({lin(1, p)})')} {sg(q)} = {r}$ тэгшитгэлийг бодоорой.", f"Solve ${k}{L(b, f'({lin(1, p)})')} {sg(q)} = {r}$.",
             f"${v}$", [(f"${y - p}$", "unfinished", (f"Логарифмын утга ${y}$ бол доторх нь ${b}^{y}$ болно.", f"If the logarithm is ${y}$, the inside is ${b}^{y}$.")), (f"${b**y}$", "unfinished", (f"Энэ нь ${lin(1, p)}$ илэрхийллийн утга.", f"That is the value of ${lin(1, p)}$.")), (f"${b**(r-q) - p}$", "unfinished", (f"Эхлээд {W(k, 'dat')} хуваана.", f"Divide by ${k}$ first."))],
             (f"${L(b, f'({lin(1, p)})')} = {y}$, ${lin(1, p)} = {b}^{y} = {b**y}$, $x = {v}$.",) * 2, ("Эхлээд логарифмыг ганцааранг нь үлдээгээрэй.", "First get the logarithm on its own."), [f"Eq({k}*{y} + ({q}), {r})", f"Eq({b}**{y}, {v} + ({p}))"])


@F_.kind("recall", 2, [0, 1, 2])
def _(i):
    e, r, w, how = [
        ("\\log_5 (2x - 6)", "x > 3", [("$x \\ge 3$", "domain", ("$x = 3$ үед доторх нь тэг болно. Тэгийн логарифм байхгүй.", "At $x = 3$ the inside is zero, and zero has no logarithm.")), ("$x < 3$", "sign", ("Нэг утга орлуулж шалгаарай, жишээ нь $x = 0$.", "Test a value, for example $x = 0$.")), ("$x \\ne 3$", "domain", ("Доторх нь тэг биш байх нь хангалтгүй, эерэг байх ёстой.", "It is not enough for the inside to be non-zero. It has to be positive."))], "2x - 6 > 0,\\ x > 3"),
        ("\\log_2 (10 - 5x)", "x < 2", [("$x > 2$", "sign", ("Сөрөг тоонд хуваахад тэнцэтгэл бишийн тэмдэг эсрэг болно.", "Dividing by a negative number turns the inequality round.")), ("$x \\le 2$", "domain", ("$x = 2$ үед доторх нь тэг болно. Тэгийн логарифм байхгүй.", "At $x = 2$ the inside is zero, and zero has no logarithm.")), ("$x < -2$", "sign", ("$10 - 5x > 0$ тэнцэтгэл бишийг дахин бодоорой.", "Solve $10 - 5x > 0$ again."))], "10 - 5x > 0,\\ x < 2"),
        ("\\log_3 (x - 1) + \\log_3 (7 - x)", "1 < x < 7", [("$x > 1$", "domain", ("Хоёр дахь логарифм ч тодорхойлогдох ёстой.", "The second logarithm has to exist too.")), ("$x < 7$", "domain", ("Эхний логарифм ч тодорхойлогдох ёстой.", "The first logarithm has to exist too.")), ("$1 \\le x \\le 7$", "domain", ("Захын утгуудад нэг логарифмын доторх нь тэг болно.", "At each end the inside of one logarithm is zero."))], "x - 1 > 0,\\ 7 - x > 0,\\ 1 < x < 7")][i]
    ch = [["2*4-6 > 0", "Eq(2*3-6, 0)"], ["10-5*1 > 0", "Eq(10-5*2, 0)"], ["(4-1)*(7-4) > 0", "Eq((1-1)*(7-1), 0)", "Eq((7-1)*(7-7), 0)"]][i]
    return P(f"$x$-ийн ямар утганд ${e}$ илэрхийлэл утгатай байх вэ? Хариуг тэнцэтгэл бишээр бичээрэй.", f"For what values of $x$ does ${e}$ exist? Write the answer as an inequality.", f"${r}$", w, (f"${how}$.",) * 2,
             ("Логарифмын доторх илэрхийлэл ямар тэмдэгтэй байх ёстой вэ?", "What sign must the inside of a logarithm have?"), ch)


@F_.kind("find-the-mistake", 2, [(3, 1, 4, 2), (2, 5, 3, 3), (5, 10, 3, 2)])
def _(b, c, a, y):
    x = Q(c - b ** y, a)
    e = f"\\log_{b} ({c} - {a}x) = {y}"
    return P(f"Наран ${e}$ тэгшитгэлээс $x = {x}$ гэж олоод «$x$ сөрөг тул шийд биш» гэж хасжээ. Тэгшитгэлийн шийдийг бичээрэй. Шийдгүй бол «шийдгүй» гэж бичээрэй.", f"Naran solved ${e}$, found $x = {x}$ and rejected it: “$x$ is negative, so it is not a solution.” Write the solution of the equation, or “no solution” if there is none.",
             f"$x = {x}$", [(("шийдгүй", "no solution"), "domain", ("$x$ биш, логарифмын доторх илэрхийлэл эерэг байх ёстой.", "It is the inside of the logarithm that has to be positive, not $x$.")), (f"$x = {-x}$", "sign", ("Тэмдгийг солиход тэгшитгэл биелэхгүй. Орлуулж шалгаарай.", "Changing the sign breaks the equation. Substitute to check.")), (f"$x = {rat(Q(c - y, a))}$", "unfinished", (f"Доторх нь ${y}$ биш, ${b}^{y}$ болно.", f"The inside equals ${b}^{y}$, not ${y}$."))],
             (f"$x = {x}$ үед доторх нь ${c} - {a} \\cdot ({x}) = {b**y} > 0$, $\\log_{b} {b**y} = {y}$. Шийд нь $x = {x}$.", f"At $x = {x}$ the inside is ${c} - {a} \\cdot ({x}) = {b**y} > 0$ and $\\log_{b} {b**y} = {y}$. The solution is $x = {x}$."),
             ("Олсон утгыг анхны тэгшитгэлд орлуулаарай.", "Put the value back into the original equation."), [f"Eq({c} - {a}*({x}), {b}**{y})"])


@F_.kind("multi-step", 2, [(2, 1, 6, 3, -2), (5, 4, 12, 6, -2), (10, 3, 10, 5, -2)])
def _(b, p, q, v, z):
    rhs = lin(p, 0) if p == 1 else f"({p}x)"
    t = lambda *a: "$" + ",\\ ".join(f"x = {k}" for k in a) + "$"
    return P(f"${L(b, f'(x^2 - {q})')} = {L(b, rhs)}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all the solutions of ${L(b, f'(x^2 - {q})')} = {L(b, rhs)}$.",
             t(v), [(t(z, v), "domain", (f"$x = {z}$ үед логарифмын доторх нь сөрөг болно.", f"At $x = {z}$ the inside of a logarithm is negative.")), (t(z), "domain", (f"$x = {z}$ үед логарифмын доторх нь сөрөг болно.", f"At $x = {z}$ the inside of a logarithm is negative.")), (t(-v), "sign", ("Квадрат тэгшитгэлийн язгуурын тэмдгийг шалгаарай.", "Check the signs of the roots of the quadratic equation."))],
             (f"$x^2 - {q} = {lin(p, 0)}$, $x = {v}$ эсвэл $x = {z}$. $x = {z}$ үед доторх нь ${p*z} < 0$ тул хасна. $x = {v}$.", f"$x^2 - {q} = {lin(p, 0)}$, so $x = {v}$ or $x = {z}$. At $x = {z}$ the inside is ${p*z} < 0$, so reject it. $x = {v}$."),
             ("Суурь ижил тул доторхыг тэнцүүлээд, дараа нь шалгаарай.", "The bases are equal, so equate the insides, then check."), [f"Eq({v}**2 - {q}, {p}*{v})", f"{p}*{v} > 0", f"Eq(({z})**2 - {q}, {p}*({z}))", f"{p}*({z}) < 0"])


@F_.kind("figure", 2, [(2, 3, 2), (3, 4, 3), (2, 6, 4)])
def _(b, c, x):
    y = c - x
    return P(f"Зурагт $y = \\log_{b} x$ функцийн график ба $y = {c} - x$ шулуун өгчээ. $\\log_{b} x = {c} - x$ тэгшитгэлийн шийдийг графикаас олоод шалгаарай.", f"The graph of $y = \\log_{b} x$ and the line $y = {c} - x$ are shown. Use them to solve $\\log_{b} x = {c} - x$, and check your answer.",
             f"$x = {x}$", [(f"$x = {y}$", "unfinished", ("Энэ нь огтлолцлын цэгийн $y$ координат.", "That is the $y$-coordinate of the point where they meet.")), ("$x = 1$", "arith", ("Энэ нь зөвхөн логарифмын график $x$ тэнхлэгийг огтлох цэг.", "That is only where the logarithm crosses the $x$-axis.")), (f"$x = {c}$", "arith", ("Энэ нь зөвхөн шулуун $x$ тэнхлэгийг огтлох цэг.", "That is only where the line crosses the $x$-axis."))] if y != 1 else
             [("$x = 1$", "unfinished", ("$x = 1$ үед логарифм $0$ боловч шулуун дээр $y$ тэг биш.", "At $x = 1$ the logarithm is $0$, but the line is not.")), (f"$x = {c}$", "arith", ("Энэ нь зөвхөн шулуун $x$ тэнхлэгийг огтлох цэг.", "That is only where the line crosses the $x$-axis.")), (f"$x = {c + 1}$", "arith", ("Тэгшитгэлд орлуулж шалгаарай. Баруун тал сөрөг, зүүн тал эерэг байна.", "Substitute it. The right side is negative and the left side is positive."))],
             (f"Огтлолцлын цэг ${pt(x, y)}$. Шалгавал $\\log_{b} {x} = {y}$, ${c} - {x} = {y}$.", f"They meet at ${pt(x, y)}$. Check: $\\log_{b} {x} = {y}$ and ${c} - {x} = {y}$."),
             ("Шийд нь огтлолцлын цэгийн $x$ координат.", "The solution is the $x$-coordinate of the point where they meet."), [f"Eq({b}**{y}, {x})", f"Eq({c} - {x}, {y})"],
             fig=plane(x=(-1, 9), y=(-3, 5), paths=curve(lg(b), (0.03, 9), (-3, 5), 300), lines=[(-1, c)]))


@F_.kind("multi-step", 3, [(2, 0, -2, 3), (6, 0, -5, 2), (3, 4, -2, 3)])
def _(b, p, q, y):
    s, c = p + q, p * q - b ** y  # x^2 + s x + c = 0
    d = math.isqrt(s * s - 4 * c)
    v, z = (-s + d) // 2, (-s - d) // 2
    pp = L(b, "x") if p == 0 else L(b, f"({lin(1, p)})")
    t = lambda *a: "$" + ",\\ ".join(f"x = {rat(k)}" for k in a) + "$"
    ins = lin(1, q)
    prod = f"x({ins})" if p == 0 else f"({lin(1, p)})({ins})"
    quad = f"x^2 {'-' if s < 0 else '+'} {'' if abs(s) == 1 else abs(s)}x {sg(c)} = 0"
    return P(f"${pp} + {L(b, f'({ins})')} = {y}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all the solutions of ${pp} + {L(b, f'({ins})')} = {y}$.",
             t(v), [(t(z, v), "domain", (f"$x = {z}$ үед логарифмын доторх нь сөрөг болно.", f"At $x = {z}$ the inside of a logarithm is negative.")), (t(z), "domain", (f"$x = {z}$ үед логарифмын доторх нь сөрөг болно.", f"At $x = {z}$ the inside of a logarithm is negative.")), (t(Q(b ** y - s, 2)), "product-law", ("Доторх илэрхийллүүдийг нэмжээ. Логарифмуудыг нэмэхэд доторх нь үржигдэнэ.", "The insides were added. Adding logarithms multiplies them."))],
             (f"${prod} = {b}^{y} = {b**y}$, ${quad}$, $x = {v}$ эсвэл $x = {z}$. $x = {z}$ үед ${ins} = {z+q} < 0$ тул хасна. $x = {v}$.", f"${prod} = {b}^{y} = {b**y}$, ${quad}$, so $x = {v}$ or $x = {z}$. At $x = {z}$, ${ins} = {z+q} < 0$, so reject it. $x = {v}$."),
             ("Хурааж нэг логарифм болгоод, эцэст нь шалгаарай.", "Collect into one logarithm, and check at the end."), [f"Eq(({v}+({p}))*({v}+({q})), {b}**{y})", f"{v}+({q}) > 0", f"{v}+({p}) > 0", f"Eq(({z}+({p}))*({z}+({q})), {b}**{y})", f"{z}+({q}) < 0"])


@F_.kind("reverse", 3, [(6, 4, 2), (2, 2, 4), (10, 5, 2)])
def _(b, x, y):
    n = b ** y
    a = n // x - x
    return P(f"$x = {x}$ нь ${L(b, 'x')} + {L(b, '(x + a)')} = {y}$ тэгшитгэлийн шийд бол $a$-г олоорой.", f"$x = {x}$ is a solution of ${L(b, 'x')} + {L(b, '(x + a)')} = {y}$. Find $a$.",
             f"${a}$", [(f"${n//x}$", "unfinished", ("Энэ нь $x + a$ илэрхийллийн утга.", "That is the value of $x + a$.")), (f"${n-2*x}$", "product-law"), (m(Q(b * y, x) - x), "multiply", (f"${b}^{y}$-ийн оронд ${b} \\cdot {y}$ авчээ.", f"${b} \\cdot {y}$ was used instead of ${b}^{y}$."))],
             (f"${x}({x} + a) = {b}^{y} = {n}$, ${x} + a = {n//x}$, $a = {a}$.",) * 2, (f"Зүүн талыг хураагаад $x = {x}$ орлуулаарай.", f"Collect the left side and put in $x = {x}$."), [f"Eq({x}*({x}+{a}), {b}**{y})", f"{x}+{a} > 0"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Логарифм хэмжүүр", "Log scales"),
         ("Заалтын ялгавар нь бодит харьцаа болно.", "A difference of readings stands for a ratio in real life."),
         ("Децибел, рН, магнитуд ба логарифм хуваарийг унших, харьцаа олох.", "Read decibels, pH, magnitudes and log axes, and find ratios."),
         ("$10$ суурьтай хуваарь дээр $d$ алхам нь $10^d$ дахин гэсэн үг.", "On a scale with base $10$, $d$ steps mean $10^d$ times."))


@G.kind("figure", 1, [(2, 5), (-1, 3), (Q(3, 2), Q(7, 2))])
def _(a, b):
    a, b = Q(a), Q(b)
    d = int(b - a)
    return P("Зурагт логарифм хуваарьтай шулуун өгчээ. $B$ цэгт харгалзах тоо $A$ цэгт харгалзах тооноос хэд дахин их вэ?", "The number line has a log scale. How many times greater is the number at $B$ than the number at $A$?",
             f"${big(10**d)}$", [(f"${d}$", "linear-scale"), (f"${10*d}$", "multiply", ("Алхам бүр $10$ дахин өсгөнө. Алхмуудыг нэмэхгүй, үржүүлнэ.", "Each step multiplies by $10$. The steps multiply, they do not add.")), (f"${big(10**(d+1))}$", "off-one", ("Хоёр цэгийн хоорондох алхмыг дахин тоолоорой.", "Count the steps between the points again."))],
             (f"$A$-аас $B$ хүртэл ${d}$ алхам. $10^{d} = {big(10**d)}$ дахин их.", f"From $A$ to $B$ is ${d}$ steps. That is $10^{d} = {big(10**d)}$ times."),
             ("Нэг алхам тоог хэд дахин өсгөх вэ?", "By what does one step multiply the number?"), [f"Eq(10**({S(b)} - {S(a)}), {10**d})"], fig=logline(-2 if a < 0 else 0, 4 if a < 0 else 6, 1 if a.q == 1 else 2, [("A", a), ("B", b)]))


@G.kind("compare", 2, [("90", "30", 6, 3), ("40", "20", 2, 2), ("75", "25", 5, 3)])
def _(p, q, d, r):
    t = lambda k: table([("Дуу", "Sound")[k], "$A$", "$B$"], [[("Түвшин, дБ", "Level, dB")[k], f"${p}$", f"${q}$"]])
    return P(f"Дууны түвшин $10$ децибелээр нэмэгдэхэд эрчим $10$ дахин өснө. Сувд хүснэгтийг хараад «$A$ дууны эрчим $B$-гийнхээс ${r}$ дахин их» гэжээ. Үнэндээ хэд дахин их вэ?{t(0)}", f"When a sound level rises by $10$ decibels, the intensity is multiplied by $10$. Suvd looks at the table and says, “Sound $A$ is ${r}$ times as intense as $B$.” How many times is it really?{t(1)}",
             f"${big(10**d)}$", [(f"${r}$", "linear-scale", ("Заалтуудыг хуваажээ. Эхлээд ялгаврыг олно.", "The readings were divided. Find their difference first.")), (f"${int(p)-int(q)}$", "linear-scale"), (f"${10*d}$", "multiply", ("$10$ децибел бүрд эрчим $10$ дахин өснө. Эдгээрийг үржүүлнэ.", "Every $10$ decibels multiplies the intensity by $10$. These factors multiply.")), (f"${big(10**(d-1))}$", "off-one")] if r != d else [(f"${r}$", "linear-scale", ("Заалтуудыг хуваажээ. Эхлээд ялгаврыг олно.", "The readings were divided. Find their difference first.")), ("$20$", "linear-scale"), ("$1000$", "off-one"), ("$10$", "off-one")],
             (f"${p} - {q} = {int(p)-int(q)}$ децибел нь ${d}$ алхам. $10^{d} = {big(10**d)}$.", f"${p} - {q} = {int(p)-int(q)}$ decibels is ${d}$ steps. $10^{d} = {big(10**d)}$."),
             ("Ялгаварт $10$ децибелийн хэдэн алхам багтах вэ?", "How many steps of $10$ decibels are there in the difference?"), [f"Eq(10**Rational({p}-{q},10), {10**d})"])


@G.kind("modelling", 2, [("2.5", 1000, -1), ("6", 100, 1), ("8.1", 10, 1)])
def _(p, k, s):
    d = len(str(k)) - 1
    v = Q(p) - s * d
    mn = ("нэмэгдвэл", "is multiplied by") if s > 0 else ("багасвал", "is divided by")
    return P(f"рН нэгээр буурахад уусмалын хүчиллэг $10$ дахин нэмэгддэг. Уусмалын рН ${p}$ байв. Хүчиллэг нь ${k}$ дахин {mn[0]} рН хэд болох вэ?", f"When the pH falls by one, the acidity of a solution becomes $10$ times as great. A solution has pH ${p}$. What does the pH become if the acidity {mn[1]} ${k}$?",
             f"${nd(v)}$", [(f"${nd(Q(p) + s*d)}$", "sign", ("Чиглэлийг эсрэгээр авчээ. Хүчиллэг их байх тусам рН бага.", "The direction is wrong. The more acid a solution, the lower its pH.")), (f"${nd(Q(p) - s*(d+1))}$", "off-one", ("Нэг алхам илүү хийжээ. Хэдэн удаа $10$ дахин өөрчлөгдсөнийг тоолоорой.", "One step too many. Count how many factors of $10$ there are.")), (f"${nd(Q(p)*k) if s < 0 else nd(Q(p)/k)}$", "linear-scale", ("рН-ийг өөрийг нь үржүүлэхгүй, хуваахгүй. Алхмын тоогоор өөрчилнө.", "Do not multiply or divide the pH itself. Change it by the number of steps."))],
             (f"${k} = 10^{d}$ тул рН {W(d, 'ins')} {'буурна' if s > 0 else 'нэмэгдэнэ'}: ${p} {'-' if s > 0 else '+'} {d} = {nd(v)}$.", f"${k} = 10^{d}$, so the pH {'falls' if s > 0 else 'rises'} by ${d}$: ${p} {'-' if s > 0 else '+'} {d} = {nd(v)}$."),
             (f"${k}$ нь $10$-ын хэддүгээр зэрэг вэ?".replace("$10$-ын", W(10, "gen")), f"Which power of $10$ is ${k}$?"), [f"Eq(10**{d}, {k})", f"Eq(Rational('{p}') - ({s})*{d}, {S(v)})"])


@G.kind("figure", 2, [("1", "10\\,000", 1, 10000, 100, 2), ("2", "50", 2, 50, 10, 1), ("0.01", "100", Q(1, 100), 100, 1, 0)])
def _(sa, sb, a, b, v, e):
    f = geo_fig({"p": (0, 0), "q": (10, 0), "A": (1, 0), "M": (5, 0), "B": (9, 0), "u": (0, .6)}, [seg("p", "q")], show=("A", "M", "B"), height=100)
    return P(f"Логарифм хуваарьтай шулуун дээр $A$ цэгт ${sa}$, $B$ цэгт ${sb}$ харгалзана. $M$ нь $AB$ хэрчмийн дундаж цэг. $M$ цэгт ямар тоо харгалзах вэ?", f"On a number line with a log scale, $A$ stands for ${sa}$ and $B$ for ${sb}$. $M$ is the midpoint of $AB$. What number does $M$ stand for?",
             f"${v}$", [(f"${nd(Q(a + b, 2))}$", "linear-scale", ("Энэ нь ердийн шулуун дээрх дундаж. Логарифм хуваарь дээр тэнцүү зай тэнцүү харьцаа өгнө.", "That is the midpoint on an ordinary line. On a log scale equal distances mean equal ratios.")), (f"${nd(Q(b, 2))}$", "divide", ("Тоог хагасалжээ. Зай хагасалж, харин тоо нь ижил харьцаагаар өөрчлөгдөнө.", "The number was halved. It is the distance that is halved, and the numbers change by equal ratios.")), (f"${e}$", "unfinished", ("Энэ нь дундаж цэгийн логарифм. Тоог нь олно.", "That is the logarithm at the midpoint. Find the number."))],
             (f"$A$-аас $M$, $M$-ээс $B$ хүртэл тоо ижил дахин өснө: $M^2 = {sa} \\cdot {sb} = {big(v*v)}$, $M = {v}$.", f"From $A$ to $M$ and from $M$ to $B$ the number grows by the same factor: $M^2 = {sa} \\cdot {sb} = {big(v*v)}$, so $M = {v}$."),
             ("$\\log M$ нь $\\log A$ ба $\\log B$-гийн дундаж.", "$\\log M$ is the average of $\\log A$ and $\\log B$."), [f"Eq({v}**2, {S(a)}*{b})"], fig=f)


@G.kind("multi-step", 3, [("m", 2, "100"), ("m", 4, "10\\,000"), ("e", 6, None)])
def _(k, d, s):
    e = Q(3 * d, 2)
    given = ("Магнитуд нэгээр нэмэгдэхэд газрын хөдөлгөөн $10$ дахин, ялгарах энерги $10^{1.5}$ дахин өснө.", "When the magnitude of an earthquake rises by one, the ground motion is multiplied by $10$ and the energy by $10^{1.5}$.")
    z = lambda n: f"$10^{{{nd(n)}}}$"
    if k == "m":
        return P(f"{given[0]} Хоёр газар хөдлөлтийн газрын хөдөлгөөн ${s}$ дахин зөрнө. Энерги нь хэд дахин зөрөх вэ? $10^n$ хэлбэрээр бичээрэй.", f"{given[1]} The ground motion of two earthquakes differs by a factor of ${s}$. By what factor does the energy differ? Write it as $10^n$.",
                 z(e), [(z(d), "unfinished", ("Энэ нь газрын хөдөлгөөний харьцаа.", "That is the ratio of the ground motion.")), (z(d + Q(3, 2)), "power-law", ("Илтгэгчийг нэмжээ. Алхам бүр $1.5$-ыг өгөх тул үржүүлнэ.", "The exponents were added. Every step gives $1.5$, so multiply.")), (z(Q(3, 2)), "unfinished", ("Энэ нь зөвхөн нэг алхам.", "That is only one step."))],
                 (f"${s} = 10^{d}$, магнитуд нь {W(d, 'ins')} зөрнө. $(10^{{1.5}})^{d} = 10^{{{nd(e)}}}$.", f"${s} = 10^{d}$, so the magnitudes differ by ${d}$. $(10^{{1.5}})^{d} = 10^{{{nd(e)}}}$."),
                 ("Эхлээд магнитудын ялгаврыг олоорой.", "First find the difference of the magnitudes."), [f"Eq((10**Rational(3,2))**{d}, 10**{S(e)})"])
    return P(f"{given[0]} Хоёр газар хөдлөлтийн энерги $10^{{9}}$ дахин зөрнө. Газрын хөдөлгөөн нь хэд дахин зөрөх вэ? $10^n$ хэлбэрээр бичээрэй.", f"{given[1]} The energy of two earthquakes differs by a factor of $10^{{9}}$. By what factor does the ground motion differ? Write it as $10^n$.",
             z(6), [(z(9), "unfinished", ("Энэ нь энергийн харьцаа.", "That is the ratio of the energies.")), (z(Q(27, 2)), "upside-down", ("$1.5$-аар үржүүлжээ. Энд хуваах хэрэгтэй.".replace("$1.5$-аар", "$1.5$ тоогоор"), "It was multiplied by $1.5$. Here divide.")), (z(Q(15, 2)), "power-law", ("Илтгэгчээс $1.5$-ыг хасжээ. Хэдэн алхам багтахыг олохын тулд хуваана.".replace("$1.5$-ыг", "$1.5$ тоог"), "$1.5$ was subtracted from the exponent. Divide to find how many steps there are."))],
             ("$10^{1.5d} = 10^{9}$, $d = 6$. Газрын хөдөлгөөн $10^{6}$ дахин зөрнө.", "$10^{1.5d} = 10^{9}$, so $d = 6$. The ground motion differs by a factor of $10^{6}$."),
             ("Эхлээд магнитудын ялгаврыг олоорой.", "First find the difference of the magnitudes."), ["Eq((10**Rational(3,2))**6, 10**9)"])


@G.kind("modelling", 3, [(80, 4, 6, "$\\log 2 \\approx 0.3$"), (75, 2, 3, "$\\log 2 \\approx 0.3$"), (60, 50, 17, "$\\log 5 \\approx 0.7$")])
def _(l, n, d, g):
    w = lambda v: u(v, "дБ", "dB")
    how = {4: "10\\log 4 = 20\\log 2 \\approx 6", 2: "10\\log 2 \\approx 3", 50: "10\\log 50 = 10(1 + \\log 5) \\approx 17"}[n]
    return P(f"Дууны эрчим $k$ дахин өсөхөд түвшин нь $10\\log k$ децибелээр нэмэгдэнэ. Нэг машины дуу ${l}$ децибел бол яг ийм ${n}$ машин зэрэг ажиллахад түвшин ойролцоогоор хэдэн децибел болох вэ? {g}.", f"When the intensity of a sound becomes $k$ times as great, its level rises by $10\\log k$ decibels. One machine has a level of ${l}$ decibels. About what is the level when ${n}$ such machines work together? {g}.",
             w(l + d), [(w(l * n), "linear-scale", ("Түвшинг үржүүлжээ. Үржигддэг нь эрчим, түвшин биш.", "The level was multiplied. It is the intensity that is multiplied.")), (w(l + n), "linear-scale", ("Машины тоог нэмжээ. Түвшин $10\\log k$-аар нэмэгдэнэ.", "The number of machines was added. The level rises by $10\\log k$.")), (w(l + Q(d, 10)), "unfinished", ("Логарифмыг $10$-аар үржүүлээгүй байна.", "The logarithm was not multiplied by $10$."))],
             (f"${how}$. ${l} + {d} = {l+d}$ дБ.", f"${how}$. ${l} + {d} = {l+d}$ dB."), ("Эрчим хэд дахин өссөн бэ? Энэ нь $k$.", "How many times as great is the intensity? That is $k$."), [f"Abs(10**Rational({d},10) - {n}) < Rational({n},50)", f"Eq({l}+{d}, {l+d})"])


@G.kind("figure", 3, [(1, 1, 9), (Q(1, 2), 2, 8), (Q(-1, 2), 6, 8)])
def _(k, c, t):
    k = Q(k)
    y = k * t + c
    fig = tuple(plane(x=(0, 6), y=(0, 7), data=True, xStep=1, yStep=1, xLabel=("Хугацаа t, цаг", "Time t, hours")[i], yLabel="log₁₀ N", lines=[(k, c)]) for i in (0, 1))
    return P(f"Бактерийн тоо $N$-ийн аравтын логарифмыг графикаар өгчээ. Өөрчлөлт ижил хэвээр үргэлжилбэл $t = {t}$ үед $N$ хэд байх вэ? $10^n$ хэлбэрээр бичээрэй.", f"The graph shows the logarithm, base ten, of the number of bacteria $N$. If the change goes on in the same way, what is $N$ at $t = {t}$? Write it as $10^n$.",
             f"$10^{{{rat(y)}}}$", [(f"${rat(y)}$", "unfinished", ("Энэ нь $N$-ийн логарифм. $N$ өөрөө арвын зэрэг.", "That is the logarithm of $N$. $N$ itself is a power of ten.")), (f"$10^{{{rat(y+1)}}}$", "off-one", ("Шулуунаас утгыг нэгээр зөрүүтэй олжээ.", "The value from the line is out by one.")), (f"$10^{{{rat(k*t)}}}$", "unfinished", (f"$t = 0$ үеийн логарифм нь $0$ биш, ${c}$.", f"At $t = 0$ the logarithm is ${c}$, not $0$."))],
             (f"Шулуун: $\\log N = {lin(k, c, 't')}$. $t = {t}$ үед $\\log N = {rat(y)}$, $N = 10^{{{rat(y)}}}$.", f"The line is $\\log N = {lin(k, c, 't')}$. At $t = {t}$, $\\log N = {rat(y)}$, so $N = 10^{{{rat(y)}}}$."),
             ("Шулууны тэгшитгэлийг бичиж, $\\log N$-ийг эхлээд олоорой.", "Write the equation of the line and find $\\log N$ first."), [f"Eq({S(k)}*{t} + {c}, {S(y)})"], fig=fig)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Multi-step problems"),
         ("Хэд хэдэн санааг дараалан ашиглана.", "Use several ideas one after another."),
         ("Логарифмыг функц, систем, геометр ба баталгаатай холбох.", "Connect logarithms with functions, systems, geometry and reasoning."),
         ("Логарифм бүр илтгэгч гэдгийг санаарай. Шаардлагатай бол зэрэг рүү буцаж хөрвүүлнэ.", "Remember that every logarithm is an exponent. Go back to powers when needed."))


@H.kind("multi-step", 2, [0, 1, 2])
def _(i):
    p, q, e, v, how, w, ch = [
        ("3", "-2", "\\frac{x^2}{by^3}", 11, "2 \\cdot 3 - 1 - 3 \\cdot (-2) = 11", [("$12$", "arith", ("$\\log_b b = 1$ гэдгийг орхижээ.", "$\\log_b b = 1$ was left out.")), ("$-1$", "sign", ("$y$-ийн логарифм сөрөг тул хасахад нэмэгдэнэ.", "The logarithm of $y$ is negative, so subtracting it adds.")), ("$4$", "power-law", ("Илтгэгчүүдийг үржүүлэгч болгож гаргаагүй байна.", "The exponents were not brought out as factors."))], ["Eq(2*3 - 1 - 3*(-2), 11)", "Eq(Rational((2**3)**2)/(2*Rational(1,4)**3), 2**11)"]),
        ("4", "6", "\\frac{b^2\\sqrt{y}}{x}", 1, "2 + \\frac{1}{2} \\cdot 6 - 4 = 1", [("$-1$", "arith", ("$\\log_b b^2 = 2$ гэдгийг орхижээ.", "$\\log_b b^2 = 2$ was left out.")), ("$9$", "sign", ("$x$ хуваарьт байгаа тул логарифмыг нь хасна.", "$x$ is in the denominator, so its logarithm is subtracted.")), ("$4$", "power-law", ("Язгуур нь логарифмыг хоёр дахин багасгана.", "The square root halves the logarithm."))], ["Eq(2 + Rational(1,2)*6 - 4, 1)", "Eq(2**2*sqrt(2**6)/2**4, 2)"]),
        (F(1, 2), "-3", "\\frac{bx^4}{y}", 6, "1 + 4 \\cdot \\frac{1}{2} - (-3) = 6", [("$5$", "arith", ("$\\log_b b = 1$ гэдгийг орхижээ.", "$\\log_b b = 1$ was left out.")), ("$0$", "sign", ("$y$-ийн логарифм сөрөг тул хасахад нэмэгдэнэ.", "The logarithm of $y$ is negative, so subtracting it adds.")), (m(F(9, 2)), "power-law", ("$x$-ийн илтгэгчийг үржүүлэгч болгож гаргаагүй байна.", "The exponent of $x$ was not brought out as a factor."))], ["Eq(1 + 4*Rational(1,2) - (-3), 6)", "Eq(2*sqrt(2)**4*8, 2**6)"])][i]
    return P(f"$\\log_b x = {p}$, $\\log_b y = {q}$ бол $\\log_b {e}$ утгыг олоорой.", f"$\\log_b x = {p}$ and $\\log_b y = {q}$. Find $\\log_b {e}$.", f"${v}$", w, (f"${how}$.",) * 2, ("Эхлээд бүрэн задлаад, дараа нь утгуудыг орлуулаарай.", "Expand it fully first, then put in the values."), ch)


@H.kind("figure", 2, [(("log₂ 8", 3), ("log₃ 81", 4), 5, "\\log_2 8 = 3", "\\log_3 81 = 4", ["Eq(2**3, 8)", "Eq(3**4, 81)"]), (("log₂ 64", 6), ("log₅ 5⁸", 8), 10, "\\log_2 64 = 6", "\\log_5 5^8 = 8", ["Eq(2**6, 64)"]), (("log₃ 243", 5), ("log₂ 4096", 12), 13, "\\log_3 243 = 5", "\\log_2 4096 = 12", ["Eq(3**5, 243)", "Eq(2**12, 4096)"])])
def _(p, q, c, e1, e2, ch):
    a, b = p[1], q[1]
    k = 5 / b
    f = geo_fig({"A": (0, 0), "B": (5, 0), "C": (0, a * k)}, [seg("A", "B", q[0]), seg("A", "C", p[0]), seg("B", "C"), ang("A", "B", "C", right=True)], height=180)
    return P("Зурагт тэгш өнцөгт гурвалжны хоёр катетын уртыг логарифмаар өгчээ. Гипотенузын уртыг олоорой.", "The legs of a right triangle are given as logarithms in the figure. Find the length of the hypotenuse.",
             f"${c}$", [(f"${a+b}$", "arith", ("Катетуудыг нэмжээ. Пифагорын теоремыг ашиглана.", "The legs were added. Use the Pythagorean theorem.")), (f"${c*c}$", "unfinished", ("Энэ нь гипотенузын квадрат.", "That is the square of the hypotenuse.")), (f"${b}$", "unfinished", ("Энэ нь зөвхөн урт катет.", "That is only the longer leg."))],
             (f"${e1}$, ${e2}$. $\\sqrt{{{a}^2 + {b}^2}} = \\sqrt{{{a*a+b*b}}} = {c}$.",) * 2, ("Эхлээд катет бүрийн утгыг олоорой.", "First find the value of each leg."), ch + [f"Eq({a}**2 + {b}**2, {c}**2)"], fig=f)


@H.kind("reverse", 3, [(12, 32, 2, 5, 8, 4), (12, 27, 3, 3, 9, 3), (25, 100, 10, 2, 20, 5)])
def _(s, n, b, y, p, q):
    t = lambda a, c: f"$x = {rat(a)},\\ y = {rat(c)}$"
    ps = {32: [(16, 2)], 27: [(27, 1)], 100: [(50, 2), (25, 4)]}[n]
    ss = {12: (10, 2) if n == 32 else (8, 4), 25: (15, 10)}[s]
    return P(f"$x > y$ бөгөөд $x + y = {s}$, ${L(b, 'x')} + {L(b, 'y')} = {y}$. $x$ ба $y$-ийг олоорой.", f"$x > y$, $x + y = {s}$ and ${L(b, 'x')} + {L(b, 'y')} = {y}$. Find $x$ and $y$.",
             t(p, q), [(t(*ps[0]), "arith", (f"Үржвэр нь ${n}$ зөв, харин нийлбэр нь ${s}$ биш.", f"The product is ${n}$, but the sum is not ${s}$.")), (t(*ss), "arith", (f"Нийлбэр нь ${s}$ зөв, харин үржвэр нь ${n}$ биш.", f"The sum is ${s}$, but the product is not ${n}$.")), (t(p * 2, q * 2), "arith", ("Хоёр тэгшитгэлд орлуулж шалгаарай.", "Substitute into both equations."))],
             (f"$xy = {b}^{y} = {n}$, $x + y = {s}$. Нийлбэр нь ${s}$, үржвэр нь ${n}$ байх хоёр тоо: ${p}$ ба ${q}$.", f"$xy = {b}^{y} = {n}$ and $x + y = {s}$. The two numbers with sum ${s}$ and product ${n}$ are ${p}$ and ${q}$."),
             ("Хоёр дахь тэгшитгэлээс $xy$ үржвэрийг олоорой.", "Find the product $xy$ from the second equation."), [f"Eq({p}*{q}, {b}**{y})", f"Eq({p}+{q}, {s})"])


@H.kind("recall", 3, [("5 + \\log_3 x", 7, "9a", 9, 63, 16), ("1 + 2\\log_2 x", 10, "4a", 14, 40, 12), ("3 - \\log_5 x", 1, "\\frac{a}{25}", 3, F(1, 25), -1)])
def _(f, p, g, v, w1, w2):
    how = {9: "f(9a) = 5 + \\log_3 a + \\log_3 9 = 7 + 2 = 9", 14: "f(4a) = 1 + 2\\log_2 a + 2\\log_2 4 = 10 + 4 = 14", 3: "f\\left(\\frac{a}{25}\\right) = 3 - \\log_5 a + \\log_5 25 = 1 + 2 = 3"}[v]
    n3 = {9: 14, 14: 20, 3: 2}[v]  # f(a) + f(9), 2f(a), log_5 25 = 1
    fb = {9: ("$f(9)$ утгыг нэмжээ, гэвч $5$ хоёр удаа орохгүй.", "$f(9)$ was added, but the $5$ is not counted twice."), 14: ("$f(a)$-г хоёр дахин ихэсгэжээ. Нэмэгдэх нь $2\\log_2 4$.", "$f(a)$ was doubled. What is added is $2\\log_2 4$."), 3: ("$\\log_5 25$ нь $1$ биш, $2$.", "$\\log_5 25$ is $2$, not $1$.")}[v]
    f2 = {9: ("$9$ тоог шууд нэмжээ. Логарифм нь $2$-оор өснө.", "$9$ was added. The logarithm grows by $2$."), 14: ("$\\log_2 4 = 2$, өмнө нь $2$ гэсэн үржүүлэгч бий.", "$\\log_2 4 = 2$, and there is a factor $2$ in front."), 3: ("Тэмдгийг шалгаарай. Доторх нь багасахад логарифм буурах тул $f$ өснө.", "Check the sign. The logarithm falls, so $f$ rises.")}[v]
    return P(f"$f(x) = {f}$ ба $f(a) = {p}$ бол $f\\left({g}\\right)$ утгыг олоорой.", f"$f(x) = {f}$ and $f(a) = {p}$. Find $f\\left({g}\\right)$.",
             f"${v}$", [(m(w1 if isinstance(w1, str) else Q(w1)), "linear-scale", ("Функцийн утгыг өөрийг нь $25$ тоонд хуваажээ. Доторхыг хуваахад логарифмаас хасагдана.", "The value of the function itself was divided by $25$. Dividing the inside subtracts from the logarithm.") if v == 3 else ("Функцийн утгыг өөрийг нь үржүүлжээ. Доторхыг үржүүлэхэд логарифм дээр нэмэгдэнэ.", "The value of the function itself was multiplied. Multiplying the inside adds to the logarithm.")), (f"${w2}$", "product-law", f2), (f"${n3}$", "arith", fb)],
             (f"${how}$.",) * 2, ("$a$-г олох шаардлагагүй. Үржвэрийн логарифмыг задлаарай.", "There is no need to find $a$. Expand the logarithm of the product.") if v != 3 else ("$a$-г олох шаардлагагүй. Ногдворын логарифмыг задлаарай.", "There is no need to find $a$. Expand the logarithm of the quotient."),
             [{9: "Eq(5 + 2 + 2, 9)", 14: "Eq(1 + 2*Rational(9,2) + 2*2, 14)", 3: "Eq(3 - (2 - 2), 3)"}[v], {9: "Eq(3**2, 9)", 14: "Eq(2**2, 4)", 3: "Eq(5**2, 25)"}[v]])


@H.kind("figure", 3, [(2, 8, 3), (3, 9, 2), (4, 8, Q(3, 2))])
def _(b, x, y):
    s = Q((x - 1) * y, 2)
    y, ys = Q(y), rat(y)
    f = plane(x=(-1, 10), y=(-2, 4), paths=curve(lg(b), (0.03, 10), (-2, 4), 300) + [[(1, 0), (x, float(y)), (x, 0), (1, 0)]], points=[(1, 0, "A"), (x, float(y), "B"), (x, 0, "C")])
    return P(f"$A$ ба $B$ цэг $y = \\log_{b} x$ функцийн график дээр, $A$ ба $C$ цэг $x$ тэнхлэг дээр оршино. $BC$ нь $x$ тэнхлэгт перпендикуляр, $B$ цэгийн $x$ координат ${x}$. $ABC$ гурвалжны талбайг олоорой.", f"$A$ and $B$ are on the graph of $y = \\log_{b} x$, and $A$ and $C$ are on the $x$-axis. $BC$ is perpendicular to the $x$-axis, and the $x$-coordinate of $B$ is ${x}$. Find the area of triangle $ABC$.",
             m(s), [(m(2 * s), "arith", ("Гурвалжны талбайд хагасыг нь авна.", "For a triangle take half.")), (m(Q(x * y, 2)), "arith", ("$A$ цэг координатын эх биш: $\\log_b 1 = 0$ тул $A(1,\\ 0)$.", "$A$ is not the origin: $\\log_b 1 = 0$, so it is $A(1,\\ 0)$.")), (m(Q((x - 1) * x, 2)), "unfinished", ("$BC$-гийн урт $B$ цэгийн $x$ биш, логарифм нь.", "The length of $BC$ is the logarithm, not the $x$ of $B$."))],
             (f"$A(1,\\ 0)$, $AC = {x} - 1 = {x-1}$, $BC = \\log_{b} {x} = {ys}$. Талбай нь $\\frac{{1}}{{2}} \\cdot {x-1} \\cdot {ys} = {rat(s)}$.", f"$A(1,\\ 0)$, $AC = {x} - 1 = {x-1}$, $BC = \\log_{b} {x} = {ys}$. The area is $\\frac{{1}}{{2}} \\cdot {x-1} \\cdot {ys} = {rat(s)}$."),
             ("$A$ ба $B$ цэгийн координатыг логарифмаар олоорой.", "Find the coordinates of $A$ and $B$ from the logarithm."), [f"Eq({b}**{S(y)}, {x})", f"Eq(({x}-1)*{S(y)}/2, {S(s)})"], fig=f)


@H.kind("compare", 3, [0, 1, 2])
def _(i):
    ex, o, how, he, ch = [
        (("\\log_3 8", "\\log_2 5", "2"), "acb", "$8 < 3^2$ тул $a < 2$. $5 > 2^2$ тул $b > 2$.", "$8 < 3^2$, so $a < 2$. $5 > 2^2$, so $b > 2$.", ["8 < 3**2", "5 > 2**2"]),
        (("\\log_2 7", "\\log_3 30", "3"), "acb", "$7 < 2^3$ тул $a < 3$. $30 > 3^3$ тул $b > 3$.", "$7 < 2^3$, so $a < 3$. $30 > 3^3$, so $b > 3$.", ["7 < 2**3", "30 > 3**3"]),
        (("\\log_5 30", "\\log_6 35", "\\log_7 5"), "cba", "$5 < 7$ тул $c < 1$. $6 < 35 < 6^2$ тул $1 < b < 2$. $30 > 5^2$ тул $a > 2$.", "$5 < 7$, so $c < 1$. $6 < 35 < 6^2$, so $1 < b < 2$. $30 > 5^2$, so $a > 2$.", ["5 < 7", "6 < 35", "35 < 6**2", "30 > 5**2"])][i]
    c = lambda q: "$" + " < ".join(q) + "$"
    given = ",\\ ".join(f"{n} = {e}" for n, e in zip("abc", ex))
    al = [q for q in ("bca", "abc", "bac", "acb", "cab") if q not in (o, o[::-1])]
    k = ("$2$", "$3$", "$1$ ба $2$")[i], ("$2$", "$3$", "$1$ and $2$")[i]
    return P(f"${given}$. Тооны машингүйгээр жишээд $a$, $b$, $c$-г $<$ тэмдгээр өсөх дарааллаар бичээрэй.", f"${given}$. Compare them without a calculator and write $a$, $b$, $c$ in increasing order with $<$ signs.",
             c(o), [(c(o[::-1]), "order", ("Дарааллыг эсрэгээр бичжээ. Хамгийн багаас нь эхэлнэ.", "The order is reversed. Start with the smallest.")), *[(c(q), "order", (f"Логарифм бүрийг {k[0]} гэсэн тоотой жишээрэй.", f"Compare each logarithm with {k[1]}.")) for q in al]],
             (f"{how} Иймд {c(o)}.", f"{he} So {c(o)}."), (f"Логарифм бүр {k[0]} гэсэн тооноос их үү, бага уу?", f"Is each logarithm more or less than {k[1]}?"), ch)


CLAIMS = [
    ("$x > 0$, $y > 0$ бол $\\log_2 (xy) = \\log_2 x \\cdot \\log_2 y$", "If $x > 0$ and $y > 0$, then $\\log_2 (xy) = \\log_2 x \\cdot \\log_2 y$", 1,
     "$x = y = 4$ үед $4 = 2 \\cdot 2$ үнэн. $x = y = 2$ үед $2 = 1 \\cdot 1$ худал.", "For $x = y = 4$, $4 = 2 \\cdot 2$ is true. For $x = y = 2$, $2 = 1 \\cdot 1$ is false.", ["Eq(2**4, 4*4)", "Eq(2**2, 2*2)", "Ne(2, 1*1)"]),
    ("$x > 0$ бол $\\log_{0.5} x = -\\log_2 x$", "If $x > 0$, then $\\log_{0.5} x = -\\log_2 x$", 0,
     "$\\log_{0.5} x = y$ бол $0.5^y = 2^{-y} = x$, эндээс $-y = \\log_2 x$.", "If $\\log_{0.5} x = y$, then $0.5^y = 2^{-y} = x$, so $-y = \\log_2 x$.", ["Eq(Rational(1,2)**(-3), 2**3)", "Eq(Rational(1,2)**5, 2**(-5))"]),
    ("$\\log_3 x$ ба $\\log_3 (-x)$ хоёулаа утгатай", "Both $\\log_3 x$ and $\\log_3 (-x)$ exist", 2,
     "$x$ ба $-x$ зэрэг эерэг байж чадахгүй.", "$x$ and $-x$ cannot both be positive.", ["5*(-5) < 0", "Eq(-0, 0)"]),
]
AST = [("үргэлж үнэн", "always true"), ("заримдаа үнэн", "sometimes true"), ("хэзээ ч үнэн биш", "never true")]


@H.kind("explain", 3, [0, 1, 2])
def _(i):
    a, n, r, wm, we, ch = CLAIMS[i]
    return P(f"«{a}» гэсэн өгүүлбэр үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"Is this always, sometimes or never true? “{n}.”", AST[r],
             [(AST[j], "example") for j in range(3) if j != r] + [(("шалгах боломжгүй", "it cannot be tested"), "example", ("Тодорхой утга орлуулж шалгаж болно.", "It can be tested by substituting values."))],
             (wm, we), [("Хоёр тооны логарифм бүхэл байхаар хэд хэдэн хос аваарай.", "Take several pairs whose logarithms are whole numbers."), ("Зүүн талыг $y$ гэж тэмдэглээд зэрэг ашиглан бичээрэй.", "Call the left side $y$ and write it as a power."), ("Логарифмын доторх тоо ямар тэмдэгтэй байх ёстой вэ?", "What sign must the number inside a logarithm have?")][i], ch)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Санаагаа өөрөө олох бодлого.", "Problems where you find the idea yourself."),
         ("Логарифмын чанарыг шинэ нөхцөлд уялдуулан хэрэглэх.", "Combine the log laws in new situations."),
         ("Илтгэгч ба логарифмын аль бичлэг нь илүү тустайг бодоорой.", "Think about which form helps more, the power or the logarithm."))


@X.kind("multi-step", 4, [(2, 3, 4, 64), (5, 2, 3, 9), (3, 4, 2, 16)])
def _(a, b, c, x):
    return P(f"$\\log_{a} (\\log_{b} (\\log_{c} x)) = 0$ тэгшитгэлийг бодоорой.", f"Solve $\\log_{a} (\\log_{b} (\\log_{c} x)) = 0$.",
             f"${x}$", [("$1$", "unfinished", (f"$\\log_{c} 1 = 0$, харин тэгийн логарифм байхгүй.", f"$\\log_{c} 1 = 0$, and zero has no logarithm.")), (f"${c}$", "unfinished", (f"$x = {c}$ үед $\\log_{c} x = 1$, $\\log_{b} 1 = 0$, тэгийн логарифм байхгүй.", f"For $x = {c}$, $\\log_{c} x = 1$ and $\\log_{b} 1 = 0$, but zero has no logarithm.")), (f"${b}$", "unfinished", ("Энэ нь хамгийн доторх логарифмын утга. $x$-ийг олох үлджээ.", "That is the value of the innermost logarithm. $x$ is still to be found.")), (f"${a*b*c}$", "multiply")],
             (f"$\\log_{b} (\\log_{c} x) = {a}^0 = 1$, $\\log_{c} x = {b}^1 = {b}$, $x = {c}^{b} = {x}$.",) * 2, ("Гаднаас нь эхэлж нэг нэгээр нь задлаарай.", "Undo the logarithms one at a time from the outside."), [f"Eq({c}**{b}, {x})", f"Eq({b}**1, {b})", f"Eq({a}**0, 1)"])


@X.kind("reverse", 5, [(2, 16, 2), (3, 81, 2), (10, 10000, 2)])
def _(b, n, k):
    p = b ** k
    z = F(1, p)
    l4 = 4
    return P(f"$x^{{{L(b, 'x')}}} = {big(n)}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all the solutions of $x^{{{L(b, 'x')}}} = {big(n)}$.",
             f"$x = {p},\\ x = {z}$", [(f"$x = {p}$", "unfinished", ("Квадрат тэгшитгэлийн нэг шийдийг орхижээ.", "One root of the quadratic equation is missing.")), (f"$x = {p},\\ x = -{p}$", "domain", ("Сөрөг тооны логарифм байхгүй.", "A negative number has no logarithm.")), (f"$x = {k},\\ x = -{k}$" if b != 2 else "$x = 2,\\ x = -2$", "unfinished", (f"Эдгээр нь ${L(b, 'x')}$ логарифмын утга.", f"Those are the values of ${L(b, 'x')}$."))],
             (f"Хоёр талын логарифмыг авна: $({L(b, 'x')})^2 = {l4}$, ${L(b, 'x')} = \\pm {k}$, $x = {p}$ эсвэл $x = {z}$.", f"Take the logarithm of both sides: $({L(b, 'x')})^2 = {l4}$, ${L(b, 'x')} = \\pm {k}$, so $x = {p}$ or $x = {z}$."),
             (f"Хоёр талын ${b}$ суурьтай логарифмыг аваарай.", f"Take the logarithm with base ${b}$ of both sides."), [f"Eq({b}**{l4}, {n})", f"Eq({p}**{k}, {n})", f"Eq(Rational(1,{p})**(-{k}), {n})"])


@X.kind("multi-step", 5, [(10, 1, 100, 2), (2, 4, 64, 4), (3, 9, 243, 3)])
def _(b, a, z, v):
    t = lambda i: L(b, F(i + 1, i))
    e = f"{t(a)} + {t(a+1)} + {t(a+2)} + \\ldots + {t(z-1)}"
    return P(f"Утгыг олоорой: ${e}$.", f"Find the value of ${e}$.",
             f"${v}$", [(m(Q(z, a)), "unfinished", ("Энэ нь доторх үржвэр. Логарифмыг нь олно.", "That is the product inside. Find its logarithm.")), ("$0$", "arith", ("Хураагдахгүй үлдэх хүртвэр ба хуваарь бий.", "One numerator and one denominator are left after cancelling.")), (f"${v+1}$", "off-one"), (f"${v-1}$", "off-one")],
             (f"Нэг логарифм болгоход хөрш бутархайнууд хураагдана: ${L(b, F(z, a))} = {v}$.", f"As one logarithm the neighbouring fractions cancel: ${L(b, F(z, a))} = {v}$."),
             ("Нийлбэрийг үржвэрийн логарифм болгоод юу хураагдахыг хараарай.", "Turn the sum into the logarithm of a product and see what cancels."), [f"Eq({b}**{v}, Rational({z},{a}))"])


@X.kind("multi-step", 5, [(2, 5, 10, 1), (4, 9, 6, 2), (8, 27, 6, 3)])
def _(p, q, n, v):
    return P(f"${p}^a = {n}$, ${q}^b = {n}$. $\\frac{{1}}{{a}} + \\frac{{1}}{{b}}$ утгыг олоорой.", f"${p}^a = {n}$ and ${q}^b = {n}$. Find $\\frac{{1}}{{a}} + \\frac{{1}}{{b}}$.",
             f"${v}$", [(f"${p*q}$", "unfinished", (f"Энэ нь ${n}$ тооны зэргийн утга. Илтгэгчийг олно.", f"That is the value of a power of ${n}$. Find the exponent.")), (f"${v+1}$", "off-one"), (m(Q(p + q, n)), "divide", ("Сууриудыг нэмжээ. Илтгэгчүүдийг нэмэхэд сууриуд үржигдэнэ.", "The bases were added. Adding exponents multiplies the powers.")), (m(Q(1, v + 1)), "upside-down")],
             (f"${p} = {n}^{{\\frac{{1}}{{a}}}}$, ${q} = {n}^{{\\frac{{1}}{{b}}}}$. Үржүүлбэл ${p*q} = {n}^{{\\frac{{1}}{{a}} + \\frac{{1}}{{b}}}}$. ${p*q} = {n}^{v}$ тул нийлбэр нь ${v}$.", f"${p} = {n}^{{\\frac{{1}}{{a}}}}$ and ${q} = {n}^{{\\frac{{1}}{{b}}}}$. Multiply: ${p*q} = {n}^{{\\frac{{1}}{{a}} + \\frac{{1}}{{b}}}}$. Since ${p*q} = {n}^{v}$, the sum is ${v}$."),
             (f"${p}$ ба ${q}$ тоог ${n}$ суурьтай зэрэг болгож бичээрэй.", f"Write ${p}$ and ${q}$ as powers of ${n}$."), [f"Eq({p}*{q}, {n}**{v})", f"Eq(simplify(expand_log(log({p})/log({n}) + log({q})/log({n}), force=True)), {v})" if (p, q) == (4, 9) else f"Abs(N(log({p})/log({n}) + log({q})/log({n})) - {v}) < Rational(1,10**9)"])


PARTS = [A, B, C, D, E, F_, G, H, X]
