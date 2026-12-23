# -*- coding: utf-8 -*-
"""Grade 8 · Exponents and scientific notation.

Skill: use the laws of integer exponents and work with very large and very
small numbers written in scientific notation.
What goes wrong: multiplies the exponents when the powers are multiplied,
takes a negative exponent for a negative number, forgets the coefficient in a
power of a product, leaves 25 x 10^6 as "scientific".
Can do it: compares two real quantities in scientific notation and says how
many times one is the other.
"""
from bank_kit import WHY, F, P, Part, big, rat, table
from sympy import Rational as Q

UNIT, PREFIX = "exponents-and-scientific-notation", "g8-ex"
TITLE = ("Зэрэг ба стандарт бичлэг", "Exponents and Scientific Notation")
BLURB = ("Зэргийн чанарууд, тэг ба сөрөг илтгэгч, стандарт бичлэг, маш их ба маш бага хэмжигдэхүүнийг жиших.",
         "The laws of exponents, zero and negative exponents, scientific notation, and comparing very large and very small quantities.")
MASTERY = {
    "skill": ("Бүхэл илтгэгчтэй зэргийн чанаруудыг хэрэглэж, маш их, маш бага тоотой стандарт бичлэгээр ажиллана.",
              "Use the laws of integer exponents and work with very large and very small numbers in scientific notation."),
    "mistakes": [
        ("Зэргүүдийг үржүүлэхдээ илтгэгчийг үржүүлэх.", "Multiplying the exponents when the powers are multiplied."),
        ("Сөрөг илтгэгчийг сөрөг тоо гэж ойлгох.", "Reading a negative exponent as a negative number."),
        ("Үржвэрийг зэрэг дэвшүүлэхдээ коэффициентыг мартах.", "Forgetting the coefficient when a product is raised to a power."),
        ("Тэг илтгэгчтэй зэргийг $0$ гэж бодох.", "Taking a zero power to be $0$."),
        ("Өөр эрэмбийн тоог шууд нэмэх.", "Adding numbers with different powers of ten directly."),
    ],
    "canDo": ("Хоёр бодит хэмжигдэхүүнийг стандарт бичлэгээр жишиж, нэг нь нөгөөгөөсөө хэд дахин их болохыг хэлнэ.",
              "Compare two real quantities in scientific notation and say how many times larger one is."),
}
WHY.update({
    "mult-exp": ("Илтгэгчүүдийг үржүүлжээ. Ижил суурьтай зэргийг үржүүлэхэд илтгэгчийг нэмнэ.", "The exponents were multiplied. When powers with one base are multiplied, the exponents are added."),
    "add-exp": ("Илтгэгчүүдийг нэмжээ. Зэргийг зэрэг дэвшүүлэхэд илтгэгчийг үржүүлнэ.", "The exponents were added. For a power of a power they are multiplied."),
    "mult-base": ("Суурийг үржүүлж болохгүй, суурь хэвээр үлдэнэ.", "The base stays as it is, it is not multiplied."),
    "div-exp": ("Илтгэгчийг хуваахгүй, хасна.", "The exponents are subtracted, not divided."),
    "neg-number": ("Сөрөг илтгэгч нь сөрөг тоо биш, урвуу тоо.", "A negative exponent means a reciprocal, not a negative number."),
    "zero-power": ("Тэгээс ялгаатай тооны тэг зэрэг $1$-тэй тэнцүү.", "Any number except zero to the power zero is $1$."),
    "forgot-coef": ("Коэффициентыг зэрэг дэвшүүлээгүй байна.", "The coefficient was not raised to the power."),
    "coef-times": ("Коэффициентыг илтгэгчээр үржүүлжээ. Зэрэг дэвшүүлэх хэрэгтэй.", "The coefficient was multiplied by the exponent instead of raised to it."),
    "sign": ("Тэмдгээ шалгаарай.", "Check the sign."),
    "place": ("Таслалыг буруу орноор шилжүүлжээ.", "The point was moved by the wrong number of places."),
    "not-standard": ("Эхний үржигдэхүүн $1$-ээс багагүй, $10$-аас бага байх ёстой.", "The first factor must be at least $1$ and less than $10$."),
    "exp-sign": ("Илтгэгчийн тэмдэг буруу: тоо $1$-ээс их үү, бага уу?", "The sign of the exponent is wrong: is the number more or less than $1$?"),
    "added-coef": ("Коэффициентуудыг нэмжээ, үржүүлэх хэрэгтэй.", "The coefficients were added, they should be multiplied."),
    "diff-powers": ("Аравтын зэргийг ижил болгож байж нэмнэ.", "Make the powers of ten equal before adding."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-reason": ("Энэ шалтгаан буруу.", "This reason is not right."),
    "reversed": ("Харьцааг урвуу авчээ.", "The ratio was taken the wrong way round."),
})


def pw(b, e):
    return str(b) if e == 1 else f"{b}^{{{e}}}" if e < 0 or e > 9 else f"{b}^{e}"


def sci(c, e):
    return f"{c} \\cdot 10^{{{e}}}"


def dec(c, e):
    """The ordinary number for c x 10^e as LaTeX."""
    v = Q(str(c)) * Q(10)**e
    if v.q == 1:
        return big(v.p)
    k = max(0, -e + (len(str(c).split(".")[1]) if "." in str(c) else 0))
    s = str(v.p * (10**k // v.q)).rjust(k + 1, "0")
    return f"{int(s[:-k])}.{s[-k:]}".rstrip("0")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Ижил суурьтай зэргүүд", "Powers with the same base"),
         ("Үржүүлэхэд илтгэгчийг нэмж, хуваахад хасна.", "Add exponents to multiply, subtract to divide."),
         ("Ижил суурьтай зэргийг үржүүлж, хуваах.", "Multiply and divide powers with one base."),
         ("Суурь хэвээр, зөвхөн илтгэгч өөрчлөгдөнө.", "The base stays, only the exponent changes."))


@A.kind("recall", 1, [(3, 4), (2, 6), (5, 3)])
def _(b, e):
    return P(f"${pw(b, e)}$ зэргийг үржвэр хэлбэрээр дэлгэж бичээд утгыг нь олоорой.", f"Write ${pw(b, e)}$ as a product and find its value.", f"${' \\cdot '.join([str(b)]*e)} = {b**e}$",
             [(f"${b} \\cdot {e} = {b*e}$", "wrong-reason", ("Зэрэг гэдэг нь илтгэгчээр үржүүлэх биш, давтан үржүүлэх.", "A power is repeated multiplication, not multiplying by the exponent.")), (f"${' + '.join([str(b)]*e)} = {b*e}$", "wrong-reason", ("Нэмэхгүй, үржүүлнэ.", "Multiply, do not add.")), (f"${' \\cdot '.join([str(e)]*b)} = {e**b}$", "reversed", ("Суурь ба илтгэгчийг сольжээ.", "The base and the exponent are swapped."))],
             (f"${b}$ гэсэн суурийг ${e}$ удаа үржүүлнэ: ${b**e}$.", f"The base ${b}$ is used ${e}$ times: ${b**e}$."), ("Илтгэгч нь үржигдэхүүний тоог хэлнэ.", "The exponent counts the factors."), [f"Eq({b}**{e}, {b**e})"])


@A.kind("direct", 1, [("x", 4, 5), ("a", 7, 2), ("n", 3, 8)])
def _(x, a, b):
    return P(f"Хялбарчлаарай: ${pw(x, a)} \\cdot {pw(x, b)}$", f"Simplify: ${pw(x, a)} \\cdot {pw(x, b)}$", f"${pw(x, a+b)}$",
             [(f"${pw(x, a*b)}$", "mult-exp"), (f"$2{pw(x, a+b)}$", "mult-base"), (f"${pw(x, abs(a-b))}$", "div-exp", ("Хасах нь хуваахад тохирно.", "Subtracting is for division."))],
             (f"${a} + {b} = {a+b}$, иймд ${pw(x, a+b)}$.", f"${a} + {b} = {a+b}$, so ${pw(x, a+b)}$."), ("Нийт хэдэн үржигдэхүүн болох вэ?", "How many factors are there in all?"), [f"Eq({a}+{b}, {a+b})", f"Eq(2**{a}*2**{b}, 2**{a+b})"])


@A.kind("direct", 1, [(7, 9, 6), (5, 8, 5), (2, 12, 7)])
def _(b, m, n):
    return P(f"${F(pw(b, m), pw(b, n))}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${F(pw(b, m), pw(b, n))}$.", f"${b**(m-n)}$",
             [(f"${b*(m-n)}$", "wrong-reason", ("Зэргийг илтгэгчээр үржүүлж бодохгүй.", "A power is not the base times the exponent.")), ("$1$", "wrong-reason", ("Илтгэгчүүд өөр тул бүрэн хураагдахгүй.", "The exponents differ, so it does not cancel completely.")), (f"${b**(m-n)*b}$", "arith"), (f"${m-n}$", "arith")],
             (f"${pw(b, m)} \\div {pw(b, n)} = {pw(b, m-n)} = {b**(m-n)}$.",) * 2, ("Эхлээд нэг зэрэг болгоорой.", "First write it as one power."), [f"Eq({b}**{m}/{b}**{n}, {b**(m-n)})"])


@A.kind("reverse", 2, [("y", 6, 15), ("c", 4, 11), ("m", 9, 14)])
def _(x, a, s):
    return P(f"Дөрвөлжинд ямар илтгэгч тохирох вэ? ${pw(x, a)} \\cdot {x}^{{\\square}} = {pw(x, s)}$", f"Which exponent goes in the box? ${pw(x, a)} \\cdot {x}^{{\\square}} = {pw(x, s)}$", f"${s-a}$",
             [(f"${s+a}$", "add-exp", ("Нэмэх биш, дутуу хэсгийг олно.", "Find the missing part, do not add.")), (f"${rat(Q(s, a))}$", "div-exp"), (f"${s-a-1}$", "arith"), (f"${s}$", "arith")],
             (f"${a} + \\square = {s}$, $\\square = {s-a}$.",) * 2, ("Илтгэгчүүд нэмэгдэнэ.", "The exponents add up."), [f"Eq({a}+{s-a}, {s})"])


@A.kind("multi-step", 2, [("x", 5, 6, 3), ("b", 8, 2, 7), ("k", 4, 9, 5)])
def _(x, a, b, c):
    return P(f"Хялбарчлаарай: ${F(f'{pw(x, a)} \\cdot {pw(x, b)}', pw(x, c))}$", f"Simplify: ${F(f'{pw(x, a)} \\cdot {pw(x, b)}', pw(x, c))}$", f"${pw(x, a+b-c)}$",
             [(f"${pw(x, a*b-c)}$", "mult-exp"), (f"${pw(x, a+b+c)}$", "wrong-reason", ("Хуваахад илтгэгчийг хасна.", "Dividing subtracts the exponent.")), (f"${pw(x, a+b)}$", "arith", ("Хуваарийг орхижээ.", "The bottom was left out."))],
             (f"${a} + {b} - {c} = {a+b-c}$.",) * 2, ("Эхлээд хүртвэрийг нэг зэрэг болгоорой.", "Make the top one power first."), [f"Eq(2**{a}*2**{b}/2**{c}, 2**{a+b-c})"])


@A.kind("multi-step", 2, [(3, "x", 4, 5, 2), (6, "a", 2, 4, 7), (8, "y", 3, 2, 6)])
def _(p, x, a, q, b):
    return P(f"Хялбарчлаарай: ${p}{pw(x, a)} \\cdot {q}{pw(x, b)}$", f"Simplify: ${p}{pw(x, a)} \\cdot {q}{pw(x, b)}$", f"${p*q}{pw(x, a+b)}$",
             [(f"${p+q}{pw(x, a+b)}$", "added-coef"), (f"${p*q}{pw(x, a*b)}$", "mult-exp"), (f"${p+q}{pw(x, a*b)}$", "added-coef")],
             (f"${p} \\cdot {q} = {p*q}$, ${a} + {b} = {a+b}$: ${p*q}{pw(x, a+b)}$.",) * 2, ("Тоонуудыг тусад нь, хувьсагчдыг тусад нь үржүүлнэ.", "Multiply the numbers, then the powers."), [f"Eq({p}*2**{a}*{q}*2**{b}, {p*q}*2**{a+b})"])


@A.kind("compare", 3, [(2, 5), (3, 4), (5, 3)])
def _(b, e):
    return P(f"${pw(b, e)} + {pw(b, e)}$ ба ${pw(b, e)} \\cdot {pw(b, e)}$ хоёрын аль нь их вэ? Хоёуланг нь бодоорой.", f"Which is larger, ${pw(b, e)} + {pw(b, e)}$ or ${pw(b, e)} \\cdot {pw(b, e)}$? Work out both.", (f"үржвэр: ${2*b**e} < {big(b**(2*e))}$", f"the product: ${2*b**e} < {big(b**(2*e))}$"),
             [((f"тэнцүү: ${big(b**(2*e))} = {big(b**(2*e))}$", f"equal: ${big(b**(2*e))} = {big(b**(2*e))}$"), "wrong-reason", ("Нийлбэрт илтгэгчийг нэмж болохгүй.", "Exponents are not added in a sum.")), ((f"нийлбэр: ${2*b**e} > {b**e}$", f"the sum: ${2*b**e} > {b**e}$"), "arith"), ((f"үржвэр: ${2*b**e} < {2*b**e*b}$", f"the product: ${2*b**e} < {2*b**e*b}$"), "arith")],
             (f"${b**e} + {b**e} = {2*b**e}$, харин ${pw(b, e)} \\cdot {pw(b, e)} = {pw(b, 2*e)} = {big(b**(2*e))}$.", f"${b**e} + {b**e} = {2*b**e}$, while ${pw(b, e)} \\cdot {pw(b, e)} = {pw(b, 2*e)} = {big(b**(2*e))}$."), ("Нийлбэр нь нэг зэрэг болж хураагдахгүй.", "A sum does not combine into one power."), [f"Eq(2*{b}**{e}, {2*b**e})", f"Eq({b}**{2*e}, {b**(2*e)})"])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Зэргийн зэрэг", "Powers of powers"),
         ("Зэргийг зэрэг дэвшүүлэхэд илтгэгчийг үржүүлнэ.", "Raising a power to a power multiplies the exponents."),
         ("Зэрэг, үржвэр, ноогдворыг зэрэг дэвшүүлэх.", "Raise a power, a product and a quotient to a power."),
         ("Хаалтан доторх үржигдэхүүн бүр зэрэг дэвшинэ.", "Every factor in the brackets is raised."))


@B.kind("direct", 1, [("x", 3, 5), ("a", 6, 2), ("t", 4, 7)])
def _(x, a, b):
    return P(f"Хялбарчлаарай: $({pw(x, a)})^{b}$", f"Simplify: $({pw(x, a)})^{b}$", f"${pw(x, a*b)}$",
             [(f"${pw(x, a+b)}$", "add-exp"), (f"${b}{pw(x, a)}$", "coef-times", ("Зэрэг дэвшүүлэх нь үржүүлэх биш.", "Raising to a power is not multiplying by it.")), (f"${pw(x, a**b if a**b < 100 else a*b+1)}$", "arith")],
             (f"${a} \\cdot {b} = {a*b}$: ${pw(x, a*b)}$.",) * 2, (f"${pw(x, a)}$ хэдэн удаа үржигдэж байна вэ?", f"How many times is ${pw(x, a)}$ multiplied?"), [f"Eq((2**{a})**{b}, 2**{a*b})"])


@B.kind("direct", 2, [(2, "x", 4, 3), (3, "a", 5, 2), (5, "y", 2, 3)])
def _(c, x, a, n):
    return P(f"Хаалтыг нээгээрэй: $({c}{pw(x, a)})^{n}$", f"Remove the brackets: $({c}{pw(x, a)})^{n}$", f"${c**n}{pw(x, a*n)}$",
             [(f"${c}{pw(x, a*n)}$", "forgot-coef"), (f"${c*n}{pw(x, a*n)}$", "coef-times"), (f"${c**n}{pw(x, a+n)}$", "add-exp")],
             (f"${pw(c, n)} = {c**n}$, $({pw(x, a)})^{n} = {pw(x, a*n)}$.",) * 2, ("Коэффициент бас зэрэг дэвшинэ.", "The coefficient is raised too."), [f"Eq(({c}*2**{a})**{n}, {c**n}*2**{a*n})"])


@B.kind("compare", 2, [(3, 2), (2, 4), (5, 2)])
def _(b, n):
    return P(f"$(-{b})^{n}$ ба $-{b}^{n}$ тэнцүү юу? Хоёр утгыг олоорой.", f"Are $(-{b})^{n}$ and $-{b}^{n}$ equal? Find both values.", (f"үгүй, ${b**n}$ ба ${-b**n}$", f"no, ${b**n}$ and ${-b**n}$"),
             [((f"тийм, хоёулаа ${b**n}$", f"yes, both are ${b**n}$"), "sign", ("Хаалтгүй үед зөвхөн тоо зэрэг дэвшинэ, хасах тэмдэг үлдэнэ.", "Without brackets only the number is raised and the minus stays.")), ((f"тийм, хоёулаа ${-b**n}$", f"yes, both are ${-b**n}$"), "sign"), ((f"үгүй, ${-b**n}$ ба ${b**n}$", f"no, ${-b**n}$ and ${b**n}$"), "reversed", ("Хоёр утгыг сольжээ.", "The two values are swapped."))],
             (f"$(-{b})^{n} = {b**n}$: сөрөг тоо тэгш тооны удаа үржигдэнэ. $-{b}^{n} = -({b}^{n}) = {-b**n}$.", f"$(-{b})^{n} = {b**n}$: a negative number used an even number of times. $-{b}^{n} = -({b}^{n}) = {-b**n}$."), ("Хасах тэмдэг суурьт багтаж байна уу?", "Is the minus part of the base?"), [f"Eq((-{b})**{n}, {b**n})", f"Eq(-{b}**{n}, {-b**n})"])


@B.kind("direct", 2, [(2, 3, 4), (3, 5, 2), (4, 5, 3)])
def _(a, b, n):
    return P(f"$\\left({F(a, b)}\\right)^{n}$ зэргийн утгыг бутархайгаар бичээрэй.", f"Write the value of $\\left({F(a, b)}\\right)^{n}$ as a fraction.", f"${F(a**n, b**n)}$",
             [(f"${F(a**n, b)}$", "forgot-coef", ("Хуваарь бас зэрэг дэвшинэ.", "The bottom is raised too.")), (f"${F(a*n, b*n)}$", "coef-times"), (f"${F(a, b**n)}$", "forgot-coef", ("Хүртвэр бас зэрэг дэвшинэ.", "The top is raised too."))],
             (f"${F(pw(a, n), pw(b, n))} = {F(a**n, b**n)}$.",) * 2, ("Хүртвэр, хуваарийг тус тусад нь зэрэг дэвшүүлнэ.", "Raise the top and the bottom separately."), [f"Eq(Rational({a},{b})**{n}, Rational({a**n},{b**n}))"])


@B.kind("reverse", 2, [(2, 4, 5), (3, 9, 4), (5, 25, 3)])
def _(b, s, n):
    k = 2
    return P(f"${pw(s, n)}$ зэргийг суурь нь ${b}$ байх зэргээр бичээрэй.", f"Write ${pw(s, n)}$ as a power of ${b}$.", f"${pw(b, 2*n)}$",
             [(f"${pw(b, n+2)}$", "add-exp"), (f"${pw(b, n)}$", "forgot-coef", (f"${s}$ өөрөө ${b}$-ийн квадрат." .replace(f"${b}$-ийн квадрат", f"${b}^2$-тай тэнцүү"), f"${s}$ is itself ${b}^2$.")), (f"${pw(b, s)}$", "arith")],
             (f"${s} = {b}^2$, $({b}^2)^{n} = {pw(b, 2*n)}$.",) * 2, (f"${s}$ тоог ${b}$ суурьтай зэргээр бичээрэй.", f"Write ${s}$ as a power of ${b}$ first."), [f"Eq({s}**{n}, {b}**{2*n})"])


@B.kind("reverse", 3, [("x", 4, 20), ("a", 6, 18), ("p", 5, 35)])
def _(x, a, s):
    n = s // a
    return P(f"$({pw(x, a)})^n \\cdot {x}^2 = {pw(x, s+2)}$ тэнцэтгэлээс $n$-ийг олоорой.", f"Find $n$ if $({pw(x, a)})^n \\cdot {x}^2 = {pw(x, s+2)}$.", f"${n}$",
             [(f"${s-a}$", "add-exp"), (f"${rat(Q(s+2, a))}$", "arith", (f"${x}^2$ үржигдэхүүнийг тооцоогүй байна.", f"The factor ${x}^2$ was not taken into account.")), (f"${s}$", "arith"), (f"${n+1}$", "arith")],
             (f"${a}n + 2 = {s+2}$, ${a}n = {s}$, $n = {n}$.",) * 2, ("Зүүн талын илтгэгчийг $n$-ээр бичээрэй.", "Write the exponent on the left in terms of $n$."), [f"Eq({a}*{n}+2, {s+2})"])


@B.kind("multi-step", 3, [("x", "y", 2, 3, 4), ("a", "b", 5, 2, 3), ("m", "n", 3, 4, 2)])
def _(x, y, a, b, n):
    return P(f"Хялбарчлаарай: ${F(f'({pw(x, a)}{pw(y, b)})^{n}', f'{pw(x, a)}{pw(y, b)}')}$", f"Simplify: ${F(f'({pw(x, a)}{pw(y, b)})^{n}', f'{pw(x, a)}{pw(y, b)}')}$", f"${pw(x, a*(n-1))}{pw(y, b*(n-1))}$",
             [(f"${pw(x, a*n)}{pw(y, b*n)}$", "arith", ("Хуваарийг орхижээ.", "The bottom was left out.")), (f"${pw(x, n)}{pw(y, n)}$", "add-exp"), (f"${pw(x, a*(n-1))}{pw(y, b*n)}$", "arith", (f"${y}$-ийн илтгэгчийг хасаагүй байна.", f"The exponent of ${y}$ was not reduced."))],
             (f"Хүртвэр ${pw(x, a*n)}{pw(y, b*n)}$. Хуваахад ${pw(x, a*(n-1))}{pw(y, b*(n-1))}$.", f"The top is ${pw(x, a*n)}{pw(y, b*n)}$. Dividing gives ${pw(x, a*(n-1))}{pw(y, b*(n-1))}$."), ("Эхлээд хаалтыг нээгээрэй.", "Remove the brackets first."), [f"Eq((2**{a}*3**{b})**{n}/(2**{a}*3**{b}), 2**{a*(n-1)}*3**{b*(n-1)})"])


@B.kind("figure", 2, [(4,), (5,), (10,)])
def _(b):
    return P(f"Ирмэг нь ${b}^2$ см кубын эзэлхүүнийг ${b}$ суурьтай зэргээр бичээрэй.", f"A cube has edge ${b}^2$ cm. Write its volume as a power of ${b}$.", (f"${b}^6$ см³", f"${b}^6$ cm³"),
             [((f"${b}^5$ см³", f"${b}^5$ cm³"), "add-exp"), ((f"${b}^4$ см³", f"${b}^4$ cm³"), "arith", ("Энэ нь нэг талын талбай.", "That is the area of one face.")), ((f"${b}^8$ см³", f"${b}^8$ cm³"), "arith")],
             (f"$V = ({b}^2)^3 = {b}^6$ см³.", f"$V = ({b}^2)^3 = {b}^6$ cm³."), ("Кубын эзэлхүүн ирмэгийн куб зэрэгтэй тэнцүү.", "The volume of a cube is the edge cubed."), [f"Eq(({b}**2)**3, {b}**6)"],
             fig={"mode": "geo", "geo": {"width": 200, "height": 150, "points": [{"id": "a", "x": 40, "y": 130, "hidden": True}, {"id": "b", "x": 115, "y": 130, "hidden": True}, {"id": "c", "x": 115, "y": 55, "hidden": True}, {"id": "d", "x": 40, "y": 55, "hidden": True}, {"id": "e", "x": 150, "y": 100, "hidden": True}, {"id": "f", "x": 150, "y": 25, "hidden": True}, {"id": "g", "x": 75, "y": 25, "hidden": True}], "segments": [{"from": "a", "to": "b"}, {"from": "b", "to": "c"}, {"from": "c", "to": "d"}, {"from": "d", "to": "a"}, {"from": "b", "to": "e"}, {"from": "e", "to": "f"}, {"from": "f", "to": "c"}, {"from": "f", "to": "g"}, {"from": "g", "to": "d"}]}})


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Тэг ба сөрөг илтгэгч", "Zero and negative exponents"),
         ("Сөрөг илтгэгч нь урвуу тоог илэрхийлнэ.", "A negative exponent means a reciprocal."),
         ("Тэг ба сөрөг илтгэгчтэй зэргийг бутархайгаар бичих.", "Write zero and negative powers as fractions."),
         ("Илтгэгчийн тэмдгийг солиод зэргийг хуваарьт шилжүүлнэ.", "Change the sign of the exponent and move the power to the bottom."))


@C.kind("direct", 1, [(2, 5), (3, 3), (10, 4)])
def _(b, n):
    return P(f"${b}^{{-{n}}}$ зэргийг бутархайгаар бичээрэй.", f"Write ${b}^{{-{n}}}$ as a fraction.", f"${F(1, big(b**n))}$",
             [(f"$-{big(b**n)}$", "neg-number"), (f"$-{b*n}$", "neg-number"), (f"${F(1, b*n)}$", "coef-times", ("Суурийг илтгэгчээр үржүүлэхгүй.", "The base is not multiplied by the exponent.")), (f"$-{F(1, big(b**n))}$", "neg-number")],
             (f"${b}^{{-{n}}} = {F(1, pw(b, n))} = {F(1, big(b**n))}$.",) * 2, ("Хариу эерэг тоо байна.", "The answer is positive."), [f"Eq({b}**(-{n}), Rational(1,{b**n}))"])


@C.kind("explain", 1, [(7, 3), (4, 5), (9, 2)])
def _(b, n):
    return P(f"${F(pw(b, n), pw(b, n))}$ илэрхийллийг хоёр аргаар бодоод ${b}^0$ ямар тоо болохыг харуулаарай.", f"Work out ${F(pw(b, n), pw(b, n))}$ in two ways to show what ${b}^0$ is.", (f"${b}^0 = 1$", f"${b}^0 = 1$"),
             [(f"${b}^0 = 0$", "zero-power"), (f"${b}^0 = {b}$", "zero-power"), ((f"${b}^0$ тодорхойгүй", f"${b}^0$ is undefined"), "zero-power")],
             (f"Тоог өөрт нь хуваахад $1$. Чанараар ${b}^{{{n} - {n}}} = {b}^0$. Иймд ${b}^0 = 1$.", f"A number divided by itself is $1$. By the law it is ${b}^{{{n} - {n}}} = {b}^0$. So ${b}^0 = 1$."), ("Илтгэгчүүдийг хасвал хэд вэ?", "What do you get when you subtract the exponents?"), [f"Eq({b}**{n}/{b}**{n}, 1)", f"Eq({b}**0, 1)"])


@C.kind("direct", 2, [(2, 3, 2), (3, 4, 1), (2, 5, 3)])
def _(a, b, n):
    v = Q(b, a)**n
    return P(f"$\\left({F(a, b)}\\right)^{{-{n}}}$ зэргийн утгыг олоорой.", f"Find the value of $\\left({F(a, b)}\\right)^{{-{n}}}$.", f"${rat(v)}$",
             [(f"${rat(1/v)}$", "neg-number", ("Урвуу тоог авах үлджээ.", "The reciprocal was not taken.")), (f"${rat(-1/v)}$", "neg-number"), (f"${rat(-v)}$", "neg-number"), (f"${rat(Q(b*n, a*n+1))}$", "arith")],
             (f"$\\left({F(a, b)}\\right)^{{-{n}}} = \\left({F(b, a)}\\right)^{{{n}}} = {rat(v)}$.",) * 2, ("Бутархайг урвуу болгоод илтгэгчийг эерэг болгоорой.", "Turn the fraction over and make the exponent positive."), [f"Eq(Rational({a},{b})**(-{n}), Rational({v.p},{v.q}))"])


@C.kind("reverse", 2, [(1, 8, 2, 3), (1, 81, 3, 4), (1, 125, 5, 3)])
def _(o, v, b, n):
    return P(f"${F(1, v)}$ тоог суурь нь ${b}$ байх зэргээр бичээрэй.", f"Write ${F(1, v)}$ as a power of ${b}$.", f"${b}^{{-{n}}}$",
             [(f"${b}^{n}$", "exp-sign"), (f"$-{b}^{n}$", "neg-number"), (f"${b}^{{-{v}}}$", "arith"), (f"${b}^{{-{n+1}}}$", "arith")],
             (f"${v} = {b}^{n}$, иймд ${F(1, v)} = {b}^{{-{n}}}$.", f"${v} = {b}^{n}$, so ${F(1, v)} = {b}^{{-{n}}}$."), (f"${v}$ тоог ${b}$ суурьтай зэргээр бичээрэй.", f"Write ${v}$ as a power of ${b}$."), [f"Eq({b}**(-{n}), Rational(1,{v}))"])


@C.kind("multi-step", 2, [("x", 3, -8), ("a", -5, 2), ("y", -4, -3)])
def _(x, a, b):
    s = a + b
    return P(f"Эерэг илтгэгчтэй бичээрэй: ${pw(x, a)} \\cdot {pw(x, b)}$", f"Write with a positive exponent: ${pw(x, a)} \\cdot {pw(x, b)}$", f"${F(1, pw(x, -s))}$",
             [(f"${pw(x, -s)}$", "exp-sign"), (f"$-{pw(x, -s)}$", "neg-number"), (f"${F(1, pw(x, abs(a*b)))}$", "mult-exp"), (f"${F(1, pw(x, abs(a)+abs(b)+1))}$", "arith")],
             (f"${a} + ({b}) = {s}$. ${pw(x, s)} = {F(1, pw(x, -s))}$.",) * 2, ("Эхлээд илтгэгчүүдийг нэмээрэй.", "Add the exponents first."), [f"Eq(Integer(2)**({a})*Integer(2)**({b}), Rational(1, 2**{-s}))"])


@C.kind("multi-step", 3, [(6, "x", -2, 3, 4), (10, "a", -5, 2, 1), (12, "n", -3, 4, 5)])
def _(p, x, a, q, b):
    e = a - b
    return P(f"Хялбарчилж, эерэг илтгэгчтэй бичээрэй: ${F(f'{p}{pw(x, a)}', f'{q}{pw(x, b)}')}$", f"Simplify and write with a positive exponent: ${F(f'{p}{pw(x, a)}', f'{q}{pw(x, b)}')}$", f"${F(p//q, pw(x, -e))}$",
             [(f"${p//q}{pw(x, -e)}$", "exp-sign"), (f"${F(p//q, pw(x, abs(a+b)) if a+b not in (0,1) else x)}$", "arith", ("Хуваахад илтгэгчийг хасна.", "Dividing subtracts the exponent.")), (f"${F(p-q, pw(x, -e))}$", "arith", ("Тоонуудыг хасахгүй, хуваана.", "The numbers are divided, not subtracted.")), (f"${F(1, f'{p//q}{pw(x, -e)}')}$", "arith", ("Коэффициент хуваарьт шилжихгүй.", "The coefficient does not move to the bottom."))],
             (f"${p} \\div {q} = {p//q}$, ${a} - {b} = {e}$: ${p//q}{pw(x, e)} = {F(p//q, pw(x, -e))}$.",) * 2, ("Тоо ба хувьсагчийг тусад нь хуваана.", "Divide the numbers and the powers separately."), [f"Eq({p}*Integer(2)**({a})/({q}*2**{b}), Rational({p//q}, 2**{-e}))"])


@C.kind("compare", 2, [(3, 2), (2, 4), (4, 2)])
def _(b, n):
    v = Q(1, b**n)
    items = [(f"{b}^{{-{n}}}", v), (f"-{b}^{n}", Q(-b**n)), (f"{b}^0", Q(1))]
    s = sorted(items, key=lambda t: t[1])
    j = lambda o: "$" + " < ".join(t[0] for t in o) + "$"
    return P("Өсөх дарааллаар бичээрэй: " + ", ".join(f"${t[0]}$" for t in items) + ".", "Write in increasing order: " + ", ".join(f"${t[0]}$" for t in items) + ".", j(s),
             [(j([s[1], s[0], s[2]]), "neg-number"), (j([s[0], s[2], s[1]]), "zero-power"), (j([s[2], s[0], s[1]]), "zero-power")],
             (f"$-{b}^{n} = {-b**n}$, ${b}^{{-{n}}} = {rat(v)}$, ${b}^0 = 1$.",) * 2, ("Тус бүрийн утгыг ол.", "Find the value of each."), [f"{-b**n} < Rational(1,{b**n})", f"Rational(1,{b**n}) < 1"])


@C.kind("reverse", 3, [(2, 6, -1), (3, 2, -2), (5, 1, -2)])
def _(b, m, r):
    n = r - m
    v = Q(b)**r
    return P(f"${pw(b, m)} \\cdot {b}^n = {rat(v)}$ бол $n$-ийг олоорой.", f"If ${pw(b, m)} \\cdot {b}^n = {rat(v)}$, find $n$.", f"${n}$",
             [(f"${-n}$", "exp-sign"), (f"${r}$", "arith", ("Энэ нь баруун талын илтгэгч.", "That is the exponent on the right.")), (f"${r+m}$", "sign"), (f"${n-1}$", "arith")],
             (f"${rat(v)} = {b}^{{{r}}}$, ${m} + n = {r}$, $n = {n}$.",) * 2, ("Баруун талыг ижил суурьтай зэргээр бичээрэй.", "Write the right side as a power of the same base."), [f"Eq(Integer({b})**{m}*Integer({b})**({n}), Rational({v.p},{v.q}))"])


# ---------------------------------------------------------------- D
D = Part("D", 1, ("Дасгал: арвын зэрэг", "Drill: powers of ten"),
         ("Зөвхөн илтгэгч эсвэл таслалын байрыг хэлнэ.", "Give only the exponent or the place of the point."),
         ("Таслал шилжих тоог арвын зэрэгтэй холбох.", "Connect moves of the point with powers of ten."),
         ("Баруун тийш нэг орон шилжих нь $10$-аар үржүүлсэнтэй адил.", "One place to the right is multiplying by $10$."))


@D.kind("stripped-drill", 1, [("4.7", 6), ("8.03", 4), ("9.1", 8)])
def _(c, e):
    v = dec(c, e)
    return P(f"${v} = {c} \\cdot 10^n$. $n$-ийг олоорой.", f"${v} = {c} \\cdot 10^n$. Find $n$.", f"${e}$",
             [(f"${e+1}$", "place"), (f"${e-1}$", "place"), (f"${-e}$", "exp-sign")], (f"Таслал ${e}$ орон шилжинэ.", f"The point moves ${e}$ places."), ("Эхний цифрийн ард хэдэн цифр байна вэ?", "How many digits follow the first one?"), [f"Eq(Rational('{c}')*10**{e}, {v.replace(chr(92)+',', '')})"])


@D.kind("stripped-drill", 1, [("6.2", -5), ("3.45", -3), ("7", -7)])
def _(c, e):
    v = dec(c, e)
    return P(f"${v} = {c} \\cdot 10^n$. $n$-ийг олоорой.", f"${v} = {c} \\cdot 10^n$. Find $n$.", f"${e}$",
             [(f"${-e}$", "exp-sign"), (f"${e+1}$", "place", ("Эхний тэгээс өмнөх таслалаас эхлэн тоолно.", "Count from the point, not from the first zero after it.")), (f"${e-1}$", "place")],
             (f"Тоо $1$-ээс бага тул илтгэгч сөрөг. Таслал ${-e}$ орон шилжинэ, $n = {e}$.", f"The number is less than $1$, so the exponent is negative. The point moves ${-e}$ places, $n = {e}$."), ("Таслал эхний тэгээс ялгаатай цифрийн ард очно.", "The point goes behind the first non-zero digit."), [f"Eq(Rational('{c}')*Rational(1,10**{-e}), Rational('{v}'))"])


@D.kind("stripped-drill", 1, [(5, 3), (8, -2), (-4, 9)])
def _(a, b):
    return P(f"$10^{{{a}}} \\cdot 10^{{{b}}} = 10^n$. $n$-ийг олоорой.", f"$10^{{{a}}} \\cdot 10^{{{b}}} = 10^n$. Find $n$.", f"${a+b}$",
             [(f"${a*b}$", "mult-exp"), (f"${a-b}$", "sign"), (f"${-(a+b)}$", "sign")], (f"${a} + ({b}) = {a+b}$.",) * 2, ("Илтгэгчүүдийг нэмнэ.", "Add the exponents."), [f"Eq({a}+({b}), {a+b})"])


@D.kind("stripped-drill", 2, [(4, 9), (-6, -2), (3, -5)])
def _(a, b):
    return P(f"$\\frac{{10^{{{a}}}}}{{10^{{{b}}}}} = 10^n$. $n$-ийг олоорой.", f"$\\frac{{10^{{{a}}}}}{{10^{{{b}}}}} = 10^n$. Find $n$.", f"${a-b}$",
             [(f"${b-a}$", "reversed"), (f"${a+b}$", "sign"), (f"${a*b}$", "mult-exp")], (f"${a} - ({b}) = {a-b}$.",) * 2, ("Дээрхээс доорхыг хасна.", "Top minus bottom."), [f"Eq({a}-({b}), {a-b})"])


@D.kind("stripped-drill", 2, [(36, "3.6", 5), (240, "2.4", 7), (0.58, "5.8", -3)])
def _(c, d, e):
    k = {36: 1, 240: 2, 0.58: -1}[c]
    return P(f"${sci(c, e)} = {d} \\cdot 10^n$. $n$-ийг олоорой.", f"${sci(c, e)} = {d} \\cdot 10^n$. Find $n$.", f"${e+k}$",
             [(f"${e-k}$", "sign", ("Эхний үржигдэхүүн багасвал илтгэгч өснө.", "When the first factor gets smaller the exponent gets larger.")), (f"${e}$", "arith", ("Эхний үржигдэхүүн өөрчлөгдсөн тул илтгэгч ч өөрчлөгдөнө.", "The first factor changed, so the exponent must change.")), (f"${e+2*k}$", "place")],
             (f"${c} = {d} \\cdot 10^{{{k}}}$, $n = {e} + ({k}) = {e+k}$.",) * 2, ("Эхний үржигдэхүүнийг арвын зэрэгтэй бичээрэй.", "Write the first factor with a power of ten."), [f"Eq(Rational('{c}')*Integer(10)**({e}), Rational('{d}')*Integer(10)**({e+k}))"])


@D.kind("recall", 1, [("23.4 \\cdot 10^5", "2.34 \\cdot 10^6"), ("0.71 \\cdot 10^8", "7.1 \\cdot 10^7"), ("10 \\cdot 10^4", "1 \\cdot 10^5")])
def _(x, y):
    c, e = x.split(" \\cdot 10^")
    return P(f"${x}$ бичлэг стандарт мөн үү? Биш бол засаарай.", f"Is ${x}$ in scientific notation? If not, correct it.", (f"үгүй, ${y}$", f"no, ${y}$"),
             [(("тийм, арвын зэрэгтэй", "yes, it has a power of ten"), "not-standard"), ((f"үгүй, ${y.split(' ')[0]} \\cdot 10^{e}$", f"no, ${y.split(' ')[0]} \\cdot 10^{e}$"), "place", ("Илтгэгч өөрчлөгдөх ёстой.", "The exponent has to change.")), ((f"үгүй, ${y.split(' ')[0]} \\cdot 10^{2*int(e)-int(y[-1])}$", f"no, ${y.split(' ')[0]} \\cdot 10^{2*int(e)-int(y[-1])}$"), "sign")],
             (f"Эхний үржигдэхүүн $1 \\le a < 10$ байх ёстой, ${c}$ тохирохгүй. Зөв нь ${y}$.", f"The first factor must satisfy $1 \\le a < 10$, and ${c}$ does not. Correct: ${y}$."), ("Эхний үржигдэхүүнийг шалгаарай.", "Check the first factor."), [f"Eq(Rational('{c}')*10**{e}, Rational('{y.split(' ')[0]}')*10**{y[-1]})"])


# ---------------------------------------------------------------- E
E = Part("E", 1, ("Стандарт бичлэг", "Scientific notation"),
         ("Стандарт бичлэгт эхний үржигдэхүүн $1$-ээс багагүй, $10$-аас бага.", "In scientific notation the first factor is at least $1$ and less than $10$."),
         ("Тоог стандарт бичлэгт оруулж, буцааж бичих, жиших.", "Write numbers in scientific notation, change back and compare."),
         ("Эхлээд арвын зэргийг жиш, дараа нь эхний үржигдэхүүнийг.", "Compare the powers of ten first, then the first factors."))


@E.kind("direct", 1, [("3.84", 5), ("1.5", 8), ("6.07", 7)])
def _(c, e):
    v = dec(c, e)
    return P(f"${v}$ тоог стандарт бичлэгээр бичээрэй.", f"Write ${v}$ in scientific notation.", f"${sci(c, e)}$",
             [(f"${sci(c, e+1)}$", "place"), (f"${sci(c, -e)}$", "exp-sign"), (f"${sci(rat(Q(c)*10).replace('frac','frac') if (Q(c)*10).q == 1 else str(float(Q(c)*10)), e-1)}$", "not-standard")],
             (f"Таслалыг эхний цифрийн ард тавина: ${c}$. ${e}$ орон шилжсэн тул ${sci(c, e)}$.", f"Put the point after the first digit: ${c}$. It moved ${e}$ places, so ${sci(c, e)}$."), ("Таслал хэдэн орон шилжих вэ?", "How many places does the point move?"), [f"Eq(Rational('{c}')*10**{e}, {v.replace(chr(92)+',', '')})"])


@E.kind("direct", 1, [("4.2", -4), ("9.05", -6), ("1.8", -3)])
def _(c, e):
    v = dec(c, e)
    return P(f"${v}$ тоог стандарт бичлэгээр бичээрэй.", f"Write ${v}$ in scientific notation.", f"${sci(c, e)}$",
             [(f"${sci(c, -e)}$", "exp-sign"), (f"${sci(c, e+1)}$", "place"), (f"${sci(str(float(Q(c)*10)), e-1)}$", "not-standard"), (f"${sci(c, e-1)}$", "place")],
             (f"Таслал ${-e}$ орон баруун тийш шилжинэ: ${sci(c, e)}$.", f"The point moves ${-e}$ places to the right: ${sci(c, e)}$."), ("Тоо $1$-ээс бага тул илтгэгч ямар тэмдэгтэй вэ?", "The number is less than $1$. What sign does the exponent have?"), [f"Eq(Rational('{c}')*Rational(1,10**{-e}), Rational('{v}'))"])


@E.kind("reverse", 1, [("2.6", 7), ("5.09", -5), ("7.3", -2)])
def _(c, e):
    return P(f"${sci(c, e)}$ тоог энгийн бичлэгээр бичээрэй.", f"Write ${sci(c, e)}$ as an ordinary number.", f"${dec(c, e)}$",
             [(f"${dec(c, e+1)}$", "place"), (f"${dec(c, e-1)}$", "place"), (f"${dec(c, -e)}$", "exp-sign")],
             (f"Таслалыг ${abs(e)}$ орон " + ("баруун" if e > 0 else "зүүн") + f" тийш шилжүүлнэ: ${dec(c, e)}$.", f"Move the point ${abs(e)}$ places to the " + ("right" if e > 0 else "left") + f": ${dec(c, e)}$."), ("Илтгэгчийн тэмдэг чиглэлийг хэлнэ.", "The sign of the exponent gives the direction."), [f"Eq(Rational('{c}')*Integer(10)**({e}), Rational('{dec(c, e).replace(chr(92)+',', '')}'))"])


@E.kind("compare", 2, [(("9.8", 6), ("1.2", 7)), (("3.1", -4), ("8.7", -5)), (("6.4", -8), ("6.5", -8))])
def _(a, b):
    va, vb = Q(a[0]) * Q(10)**a[1], Q(b[0]) * Q(10)**b[1]
    s, o = ("<", ">") if va < vb else (">", "<")
    same = a[1] == b[1]
    return P(f"$<$ эсвэл $>$ тэмдэг тавиарай: ${sci(*a)}\\ \\square\\ {sci(*b)}$", f"Put $<$ or $>$ in the box: ${sci(*a)}\\ \\square\\ {sci(*b)}$", f"${s}$",
             [(f"${o}$", "arith", ("Эхлээд арвын зэргийг жишнэ.", "Compare the powers of ten first.")), ("$=$", "arith"), (("жиших боломжгүй", "they cannot be compared"), "wrong-reason")],
             ((f"Арвын зэрэг ижил тул ${a[0]}$ ба ${b[0]}$ хоёрыг жишнэ." if same else f"Арвын зэргийг жишнэ: ${a[1]}$ ба ${b[1]}$. Илтгэгч их нь их тоо."), (f"The powers of ten are equal, so compare ${a[0]}$ and ${b[0]}$." if same else f"Compare the powers of ten: ${a[1]}$ and ${b[1]}$. The larger exponent gives the larger number.")), ("Сөрөг илтгэгчийг жишихдээ болгоомжтой байгаарай.", "Take care when comparing negative exponents."), [f"Rational('{a[0]}')*Integer(10)**({a[1]}) {s} Rational('{b[0]}')*Integer(10)**({b[1]})"])


@E.kind("figure", 2, [(("Дэлхий", "Earth", "1.5", 8), ("Ангараг", "Mars", "2.3", 8), ("Буд", "Mercury", "5.8", 7), 2, 0), (("Бархасбадь", "Jupiter", "1.4", 5), ("Сугар", "Venus", "1.2", 4), ("Нар", "the Sun", "1.4", 6), 1, 2), (("Цусны эс", "Blood cell", "7", -6), ("Вирус", "Virus", "1", -7), ("Үс", "Hair", "8", -5), 1, 2)])
def _(a, b, c, lo, hi):
    L = [a, b, c]
    s = sorted(L, key=lambda t: Q(t[2]) * Q(10)**t[3])
    un = [("Нарнаас зай, км", "Distance from the Sun, km"), ("Диаметр, км", "Diameter, km"), ("Хэмжээ, м", "Size, m")][[8, 5, -6].index(a[3])]
    t = lambda k: table([("Нэр", "Name")[k], un[k]], [[r[k], f"${sci(r[2], r[3])}$"] for r in L])
    j = lambda o, k: ", ".join(r[k] if k == 0 or not r[k].startswith("the") else r[k] for r in o)
    pr = lambda o: (j(o, 0), j(o, 1))
    return P("Хүснэгтийн утгуудыг өсөх дарааллаар байрлуулж, нэрсийг бичээрэй." + t(0), "Put the values in increasing order and write the names." + t(1), pr(s),
             [(pr(s[::-1]), "reversed", ("Дараалал урвуу байна.", "The order is reversed.")), (pr([s[1], s[0], s[2]]), "arith"), (pr([s[0], s[2], s[1]]), "arith")],
             ("Эхлээд арвын илтгэгчээр, тэнцүү бол эхний үржигдэхүүнээр жишнэ: " + ", ".join(f"${sci(r[2], r[3])}$" for r in s) + ".", "Compare by the exponent of ten, then by the first factor: " + ", ".join(f"${sci(r[2], r[3])}$" for r in s) + "."), ("Илтгэгч хамгийн багаас эхлээрэй.", "Start from the smallest exponent."),
             [f"Rational('{x[2]}')*Integer(10)**({x[3]}) < Rational('{y[2]}')*Integer(10)**({y[3]})" for x, y in zip(s, s[1:])])


@E.kind("modelling", 2, [("3.4", 6, "3 400 000"), ("1.56", 6, ""), ("1.7", 6, "")])
def _(c, e, _s):
    m = {"3.4": ("Монгол Улсын хүн ам ойролцоогоор", "The population of Mongolia is about", "3.4"), "1.56": ("Монгол Улсын газар нутаг ойролцоогоор", "The area of Mongolia is about", "1.56"), "1.7": ("Улаанбаатарын хүн ам ойролцоогоор", "The population of Ulaanbaatar is about", "1.7")}[c]
    u = (" км²", " km²") if c == "1.56" else ("", "")
    return P(f"{m[0]} ${c}$ сая{u[0]}. Энэ тоог стандарт бичлэгээр бичээрэй.", f"{m[1]} ${c}$ million{u[1]}. Write this number in scientific notation.", f"${sci(c, 6)}$",
             [(f"${sci(c, 5)}$", "place"), (f"${sci(c, 7)}$", "place"), (f"${sci(c, -6)}$", "exp-sign"), (f"${sci(c, 9)}$", "place", ("Энэ нь тэрбум.", "That would be billions."))],
             (f"Нэг сая $= 10^6$, тиймээс ${sci(c, 6)}$.", f"One million $= 10^6$, so ${sci(c, 6)}$."), ("Нэг сая хэдэн тэгтэй вэ?", "How many zeros does a million have?"), [f"Eq(Rational('{c}')*1000000, Rational('{c}')*10**6)"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Стандарт бичлэгтэй үйлдэл", "Calculating in scientific notation"),
          ("Тоо ба арвын зэргийг тусад нь бодоод, хариуг стандарт бичлэгт оруулна.", "Deal with the numbers and the powers of ten separately, then put the answer in scientific notation."),
          ("Стандарт бичлэгтэй тоог үржүүлэх, хуваах, нэмэх, хасах.", "Multiply, divide, add and subtract in scientific notation."),
          ("Нэмэх, хасахын өмнө арвын зэргийг ижил болгоно.", "Before adding or subtracting, make the powers of ten equal."))


@G_.kind("direct", 1, [("3", 4, "2", 5), ("1.5", 7, "4", -3), ("2.1", -6, "3", 2)])
def _(a, m, b, n):
    c = Q(a) * Q(b)
    cs = str(c.p) if c.q == 1 else str(float(c))
    s = Q(a) + Q(b)
    return P(f"Үржүүлээрэй: $({sci(a, m)}) \\cdot ({sci(b, n)})$", f"Multiply: $({sci(a, m)}) \\cdot ({sci(b, n)})$", f"${sci(cs, m+n)}$",
             [(f"${sci(cs, m*n)}$", "mult-exp"), (f"${sci(str(s.p) if s.q == 1 else str(float(s)), m+n)}$", "added-coef"), (f"${sci(cs, m-n)}$", "sign")],
             (f"${a} \\cdot {b} = {cs}$, ${m} + ({n}) = {m+n}$.",) * 2, ("Хоёр хэсгийг тусад нь үржүүлнэ.", "Multiply the two parts separately."), [f"Eq(Rational('{a}')*Rational('{b}'), Rational('{cs}'))", f"Eq({m}+({n}), {m+n})"])


@G_.kind("multi-step", 2, [(5, 6, 8, 3), (4, 9, 7, -4), (6, -2, 9, -5)])
def _(a, m, b, n):
    c = a * b
    d = str(c // 10) if c % 10 == 0 else f"{c/10}"
    return P(f"Үржүүлж, хариуг стандарт бичлэгээр бичээрэй: $({sci(a, m)}) \\cdot ({sci(b, n)})$", f"Multiply and give the answer in scientific notation: $({sci(a, m)}) \\cdot ({sci(b, n)})$", f"${sci(d, m+n+1)}$",
             [(f"${sci(c, m+n)}$", "not-standard"), (f"${sci(d, m+n)}$", "place", ("Эхний үржигдэхүүнийг багасгахад илтгэгч нэгээр өснө.", "Making the first factor smaller raises the exponent by one.")), (f"${sci(d, m+n-1)}$", "place")],
             (f"${a} \\cdot {b} = {c}$, ${sci(c, m+n)} = {sci(d, m+n+1)}$.",) * 2, ("Эхний үржигдэхүүн $10$-аас бага байна уу?", "Is the first factor less than $10$?"), [f"Eq({a*b}*Integer(10)**({m+n}), Rational('{d}')*Integer(10)**({m+n+1}))"])


@G_.kind("direct", 2, [("8.4", 9, "2", 4), ("9", 3, "4.5", -2), ("7.5", -5, "3", -9)])
def _(a, m, b, n):
    c = Q(a) / Q(b)
    cs = str(c.p) if c.q == 1 else str(float(c))
    return P(f"Хуваагаарай: ${F(sci(a, m), sci(b, n))}$", f"Divide: ${F(sci(a, m), sci(b, n))}$", f"${sci(cs, m-n)}$",
             [(f"${sci(cs, m+n)}$", "sign", ("Хуваахад илтгэгчийг хасна.", "Dividing subtracts the exponent.")), (f"${sci(cs, n-m)}$", "reversed"), (f"${sci(str(float(Q(a)-Q(b))), m-n)}$", "arith", ("Эхний үржигдэхүүнүүдийг хуваана, хасахгүй.", "The first factors are divided, not subtracted."))],
             (f"${a} \\div {b} = {cs}$, ${m} - ({n}) = {m-n}$.",) * 2, ("Сөрөг тоог хасахад нэмэгдэнэ.", "Subtracting a negative adds."), [f"Eq(Rational('{a}')/Rational('{b}'), Rational('{cs}'))", f"Eq({m}-({n}), {m-n})"])


@G_.kind("direct", 1, [("4.3", "2.5", 6), ("7.9", "1.4", -3), ("3.8", "5.1", 11)])
def _(a, b, e):
    c = str(float(Q(a) + Q(b)))
    return P(f"Нэмээрэй: ${sci(a, e)} + {sci(b, e)}$", f"Add: ${sci(a, e)} + {sci(b, e)}$", f"${sci(c, e)}$",
             [(f"${sci(c, 2*e)}$", "mult-exp", ("Нэмэхэд арвын зэрэг өөрчлөгдөхгүй.", "Adding does not change the power of ten.")), (f"${sci(str(round(float(Q(a)*Q(b)), 2)), e)}$", "arith", ("Үржүүлсэн байна, нэмэх хэрэгтэй.", "Multiplied instead of adding.")), (f"${sci(c, e+1)}$", "place")],
             (f"Арвын зэрэг ижил: $({a} + {b}) \\cdot 10^{{{e}}} = {sci(c, e)}$.", f"The powers of ten are equal: $({a} + {b}) \\cdot 10^{{{e}}} = {sci(c, e)}$."), ("Арвын зэргийг хаалтын гадна гаргаарай.", "Take the power of ten out as a common factor."), [f"Eq(Rational('{a}')+Rational('{b}'), Rational('{c}'))"])


@G_.kind("multi-step", 3, [("5.2", 7, "3", 6), ("6.1", 5, "4", 4), ("2.9", 9, "7", 8)])
def _(a, m, b, n):
    c = str(round(float(Q(a) + Q(b) / 10), 2))
    d = str(float(Q(a) + Q(b)))
    return P(f"Нэмээрэй: ${sci(a, m)} + {sci(b, n)}$", f"Add: ${sci(a, m)} + {sci(b, n)}$", f"${sci(c, m)}$",
             [(f"${sci(d, m)}$", "diff-powers"), (f"${sci(d, n)}$", "diff-powers"), (f"${sci(d, m+n)}$", "diff-powers")],
             (f"${sci(b, n)} = {sci('0.' + b, m)}$. ${a} + 0.{b} = {c}$, хариу ${sci(c, m)}$.", f"${sci(b, n)} = {sci('0.' + b, m)}$. ${a} + 0.{b} = {c}$, so ${sci(c, m)}$."), ("Хоёр дахь тоог эхнийхтэй ижил зэрэгтэй болгоорой.", "Give the second number the same power as the first."), [f"Eq(Rational('{a}')*10**{m} + {b}*10**{n}, Rational('{c}')*10**{m})"])


@G_.kind("multi-step", 3, [(3, 4, 2), (2, -5, 3), (4, 6, 2)])
def _(a, e, n):
    c = a**n
    k = 1 if c >= 10 else 0
    d = str(c / 10) if k else str(c)
    return P(f"$({sci(a, e)})^{n}$ илэрхийллийн утгыг стандарт бичлэгээр бичээрэй.", f"Write $({sci(a, e)})^{n}$ in scientific notation.", f"${sci(d, e*n+k)}$",
             [(f"${sci(a, e*n)}$", "forgot-coef"), (f"${sci(d, e+n)}$", "add-exp"), (f"${sci(a*n, e*n)}$", "coef-times"), (f"${sci(c, e*n+2)}$", "place")],
             (f"${pw(a, n)} = {c}$, $(10^{{{e}}})^{n} = 10^{{{e*n}}}$. Хариу ${sci(d, e*n+k)}$.", f"${pw(a, n)} = {c}$ and $(10^{{{e}}})^{n} = 10^{{{e*n}}}$. Answer: ${sci(d, e*n+k)}$."), ("Хоёр үржигдэхүүн хоёулаа зэрэг дэвшинэ.", "Both factors are raised."), [f"Eq(({a}*Integer(10)**({e}))**{n}, Rational('{d}')*Integer(10)**({e*n+k}))"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Аль чанарыг буруу хэрэглэснийг нэрлээд засна.", "Name the law that was misused, then correct it."),
         ("Зэргийн чанаруудыг буруу хэрэглэснийг таних.", "Recognise misused laws of exponents."),
         ("Жижиг тоо орлуулж шалгана.", "Test with small numbers."))


@G.kind("find-the-mistake", 1, [("x", 3, 6), ("a", 5, 4), ("n", 2, 7)])
def _(x, a, b):
    return P(f"Мишээл ${pw(x, a)} \\cdot {pw(x, b)} = {pw(x, a*b)}$ гэж бичив. Ямар алдаа гарсан бэ? Засаарай.", f"Misheel wrote ${pw(x, a)} \\cdot {pw(x, b)} = {pw(x, a*b)}$. What went wrong? Correct it.", (f"илтгэгчийг нэмнэ, ${pw(x, a+b)}$", f"the exponents are added, ${pw(x, a+b)}$"),
             [((f"илтгэгчийг хасна, ${pw(x, abs(a-b))}$", f"the exponents are subtracted, ${pw(x, abs(a-b))}$"), "wrong-reason"), ((f"коэффициент $2$ байх ёстой, $2{pw(x, a*b)}$", f"there should be a coefficient $2$, $2{pw(x, a*b)}$"), "mult-base"), ((f"алдаагүй, ${pw(x, a*b)}$", f"no mistake, ${pw(x, a*b)}$"), "mult-exp")],
             (f"${a}$ үржигдэхүүн дээр ${b}$ үржигдэхүүн нэмэгдэнэ: ${pw(x, a+b)}$.", f"${a}$ factors and ${b}$ more: ${pw(x, a+b)}$."), ("Үржвэрийг дэлгэж бичээд тоолоорой.", "Write the product out and count."), [f"Eq(2**{a}*2**{b}, 2**{a+b})", f"Ne(2**{a+b}, 2**{a*b})"])


@G.kind("find-the-mistake", 1, [(4, 2), (5, 3), (2, 6)])
def _(b, n):
    return P(f"Дөлгөөн «${b}^{{-{n}}}$ нь $-{b**n}$-тэй тэнцүү» гэв.".replace("-тэй тэнцүү", " гэсэн тоо") + " Зөв утгыг олж, алдааг тайлбарлаарай.", f"Dulguun says “${b}^{{-{n}}}$ is the number $-{b**n}$”. Find the right value and explain the mistake.", (f"${F(1, b**n)}$, урвуу тоо", f"${F(1, b**n)}$, a reciprocal"),
             [((f"$-{F(1, b**n)}$, сөрөг бутархай", f"$-{F(1, b**n)}$, a negative fraction"), "neg-number"), ((f"$-{b*n}$, сөрөг үржвэр", f"$-{b*n}$, a negative product"), "neg-number"), ((f"${b**n}$, тэмдэг нөлөөлөхгүй", f"${b**n}$, the sign does not matter"), "exp-sign")],
             (f"Хасах тэмдэг илтгэгчид байна, тоонд биш: ${b}^{{-{n}}} = {F(1, pw(b, n))} = {F(1, b**n)}$.", f"The minus is on the exponent, not on the number: ${b}^{{-{n}}} = {F(1, pw(b, n))} = {F(1, b**n)}$."), ("Сөрөг илтгэгч юуг илэрхийлэх вэ?", "What does a negative exponent mean?"), [f"Eq({b}**(-{n}), Rational(1,{b**n}))"])


@G.kind("find-the-mistake", 2, [(3, "x", 2, 3), (2, "a", 4, 4), (5, "y", 3, 2)])
def _(c, x, a, n):
    return P(f"Ариун $({c}{pw(x, a)})^{n} = {c}{pw(x, a*n)}$ гэж гаргав. Юуг мартсан бэ? Зөв хариуг бичээрэй.", f"Ariun got $({c}{pw(x, a)})^{n} = {c}{pw(x, a*n)}$. What was forgotten? Give the right answer.", f"${c**n}{pw(x, a*n)}$",
             [(f"${c*n}{pw(x, a*n)}$", "coef-times"), (f"${c**n}{pw(x, a+n)}$", "add-exp"), (f"${c}{pw(x, a+n)}$", "forgot-coef")],
             (f"Коэффициент ${c}$ ч бас зэрэг дэвшинэ: ${pw(c, n)} = {c**n}$. Хариу ${c**n}{pw(x, a*n)}$.", f"The coefficient ${c}$ is raised as well: ${pw(c, n)} = {c**n}$. Answer: ${c**n}{pw(x, a*n)}$."), ("Хаалтан дотор хэдэн үржигдэхүүн байна вэ?", "How many factors are inside the brackets?"), [f"Eq(({c}*2**{a})**{n}, {c**n}*2**{a*n})"])


@G.kind("find-the-mistake", 2, [(2, 3), (3, 2), (5, 2)])
def _(b, n):
    v = b**n + b**(n + 1)
    return P(f"Есүй ${pw(b, n)} + {pw(b, n+1)} = {pw(b, 2*n+1)}$ гэж бичив. Зөв нийлбэрийг олоорой. Яагаад илтгэгчийг нэмж болохгүй вэ?", f"Yesui wrote ${pw(b, n)} + {pw(b, n+1)} = {pw(b, 2*n+1)}$. Find the right sum. Why can the exponents not be added?", (f"${v}$, энэ дүрэм зөвхөн үржвэрт", f"${v}$, that law is only for products"),
             [((f"${b**(2*n+1)}$, алдаагүй", f"${b**(2*n+1)}$, there is no mistake"), "wrong-reason"), ((f"${(2*b)**n}$, суурийг нэмнэ", f"${(2*b)**n}$, the bases are added"), "mult-base"), ((f"${2*b**(n+1)}$, их илтгэгчийг авна", f"${2*b**(n+1)}$, the larger exponent is used"), "arith")],
             (f"${b**n} + {b**(n+1)} = {v}$, харин ${pw(b, 2*n+1)} = {b**(2*n+1)}$.", f"${b**n} + {b**(n+1)} = {v}$, while ${pw(b, 2*n+1)} = {b**(2*n+1)}$."), ("Хоёр зэргийн утгыг олоод нэмээрэй.", "Work out both powers and add."), [f"Eq({b}**{n}+{b}**{n+1}, {v})", f"Ne({v}, {b**(2*n+1)})"])


@G.kind("find-the-mistake", 2, [("45", 5, "4.5", 6), ("0.62", 7, "6.2", 6), ("318", 4, "3.18", 6)])
def _(c, e, d, k):
    w = 2 * e - k
    return P(f"Санчир ${sci(c, e)}$ тоог стандарт бичлэгт ${sci(d, w)}$ гэж шилжүүлэв. Шалгаж засаарай.", f"Sanchir changed ${sci(c, e)}$ into scientific notation as ${sci(d, w)}$. Check and correct it.", f"${sci(d, k)}$",
             [(f"${sci(d, e)}$", "place"), (f"${sci(d, w)}$", "sign", ("Илтгэгчийг эсрэг чиглэлд өөрчилжээ.", "The exponent was changed in the wrong direction.")), (f"${sci(d, k+1)}$", "place"), (f"${sci(d, k-1)}$", "place")],
             (f"${c} = {d} \\cdot 10^{{{k-e}}}$. ${e} + ({k-e}) = {k}$.",) * 2, ("Хоёр тоог энгийн бичлэгээр бичээд жишээрэй.", "Write both as ordinary numbers and compare."), [f"Eq(Rational('{c}')*10**{e}, Rational('{d}')*10**{k})"])


@G.kind("find-the-mistake", 3, [("6", 8, "2", 7), ("9", 6, "3", 5), ("5", 9, "4", 8)])
def _(a, m, b, n):
    c = str(float(Q(a) - Q(b) / 10))
    return P(f"Тэргэл ${sci(a, m)} - {sci(b, n)} = {sci(int(a)-int(b), 1)}$ гэж бодов. Зөв хариуг олоорой.", f"Tergel worked out ${sci(a, m)} - {sci(b, n)} = {sci(int(a)-int(b), 1)}$. Find the right answer.", f"${sci(c, m)}$",
             [(f"${sci(int(a)-int(b), m)}$", "diff-powers"), (f"${sci(int(a)-int(b), n)}$", "diff-powers"), (f"${sci(c, n)}$", "place")],
             (f"${sci(b, n)} = {sci('0.' + b, m)}$. ${a} - 0.{b} = {c}$. Арвын зэргийг хасдаггүй.", f"${sci(b, n)} = {sci('0.' + b, m)}$. ${a} - 0.{b} = {c}$. The powers of ten are not subtracted."), ("Хоёр тоог ижил арвын зэрэгтэй болгоорой.", "Give both numbers the same power of ten."), [f"Eq({a}*10**{m} - {b}*10**{n}, Rational('{c}')*10**{m})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Өгүүлбэртэй бодлого", "Word problems"),
         ("Хариуг стандарт бичлэгээр, нэгжтэй нь бичнэ.", "Give answers in scientific notation, with units."),
         ("Маш их, маш бага хэмжигдэхүүнийг жишиж, тооцоолох.", "Compare and calculate with very large and very small quantities."),
         ("«Хэд дахин» гэвэл хуваана.", "“How many times” means divide."))


@H.kind("modelling", 1, [("6", 5, "3", 3), ("8", 6, "2", 4), ("9", 5, "3", 2)])
def _(a, m, b, n):
    c = int(a) // int(b)
    return P(f"Нэг үүрэнд ${sci(a, m)}$ шоргоолж, өөр үүрэнд ${sci(b, n)}$ шоргоолж байв. Эхний үүрэнд хэд дахин олон шоргоолж байна вэ?", f"One nest has ${sci(a, m)}$ ants and another has ${sci(b, n)}$. How many times as many ants are in the first?", f"${big(c*10**(m-n))}$",
             [(f"${sci(c, m+n)}$", "sign", ("Хуваахад илтгэгчийг хасна.", "Dividing subtracts the exponent.")), (f"${c}$", "arith", ("Арвын зэргийг орхижээ.", "The powers of ten were left out.")), (f"${big((int(a)-int(b))*10**(m-n))}$", "arith", ("Хасахгүй, хуваана.", "Divide, do not subtract."))],
             (f"${F(sci(a, m), sci(b, n))} = {sci(c, m-n)} = {big(c*10**(m-n))}$.",) * 2, ("Их тоог бага тоонд хуваана.", "Divide the larger by the smaller."), [f"Eq({a}*10**{m}/({b}*10**{n}), {c*10**(m-n)})"])


@H.kind("modelling", 2, [("1.5", 8, 5, 500), ("6", 7, 3, 200), ("4.5", 9, 5, 15000)])
def _(d, e, v, t):
    t = Q(d) * 10**e / (3 * 10**5)
    return P(f"Гэрэл секундэд $3 \\cdot 10^5$ км явна. ${sci(d, e)}$ км зайг хэдэн секундэд туулах вэ?", f"Light travels $3 \\cdot 10^5$ km a second. How many seconds does it take to cover ${sci(d, e)}$ km?", (f"${big(t)}$ с", f"${big(t)}$ s"),
             [((f"${big(t*10)}$ с", f"${big(t*10)}$ s"), "place"), ((f"${big(t//10) if t >= 100 else 1}$ с", f"${big(t//10) if t >= 100 else 1}$ s"), "place"), ((f"${sci(str(float(Q(d)*3)), e+5)}$ с", f"${sci(str(float(Q(d)*3)), e+5)}$ s"), "wrong-reason", ("Зайг хурдад хуваана, үржүүлэхгүй.", "Divide the distance by the speed, do not multiply."))],
             (f"$({sci(d, e)}) \\div (3 \\cdot 10^5) = {big(t)}$ с.", f"$({sci(d, e)}) \\div (3 \\cdot 10^5) = {big(t)}$ s."), ("Хугацаа зайг хурдад хуваасантай тэнцүү.", "Time is distance divided by speed."), [f"Eq(Rational('{d}')*10**{e}/(3*10**5), {t})"])


@H.kind("modelling", 2, [("5", -2, 3, 6), ("4", -2, 2, 7), ("5", -2, 7, 4)])
def _(g, e, b, n):
    c = int(g) * b
    k = 1 if c >= 10 else 0
    d = str(c // 10) if k and c % 10 == 0 else str(c / 10) if k else str(c)
    t = e + n + k
    return P(f"Нэг дусал усны масс ${sci(g, e)}$ г. ${sci(b, n)}$ дуслын масс хэдэн грамм вэ?", f"One drop of water has mass ${sci(g, e)}$ g. What is the mass of ${sci(b, n)}$ drops, in grams?", (f"${sci(d, t)}$ г", f"${sci(d, t)}$ g"),
             [((f"${sci(d, t+1)}$ г", f"${sci(d, t+1)}$ g"), "place"), ((f"${sci(d, n-e+k)}$ г", f"${sci(d, n-e+k)}$ g"), "sign"), ((f"${sci(int(g)+b, e+n)}$ г", f"${sci(int(g)+b, e+n)}$ g"), "added-coef")],
             (f"${g} \\cdot {b} = {c}$, ${e} + {n} = {e+n}$. Хариу ${sci(d, t)}$ г.", f"${g} \\cdot {b} = {c}$ and ${e} + {n} = {e+n}$. Answer: ${sci(d, t)}$ g."), ("Нэг дуслын массыг дуслын тоогоор үржүүлнэ.", "Multiply the mass of one drop by the number of drops."), [f"Eq({g}*Integer(10)**({e})*{b}*10**{n}, Rational('{d}')*Integer(10)**({t}))"])


@H.kind("modelling", 2, [(3, 5, 4), (2, 6, 3), (5, 3, 6)])
def _(b, n, h):
    v = b * 2**0
    t = pw(2, h)
    return P(f"Саванд ${b}$ нян байв. Цаг бүр тоо нь хоёр дахин өснө. ${h}$ цагийн дараах тоог зэрэг ашиглан бичээд бодоорой.", f"A dish holds ${b}$ bacteria and the number doubles every hour. Write the number after ${h}$ hours using a power and work it out.", f"${b} \\cdot {t} = {b*2**h}$",
             [(f"${b} \\cdot 2 \\cdot {h} = {b*2*h}$", "coef-times", ("Хоёр дахин өсөх нь цаг бүр давтагдана.", "The doubling repeats every hour.")), (f"$({b} \\cdot 2)^{h} = {big((2*b)**h)}$", "forgot-coef", (f"${b}$ зэрэг дэвшихгүй.", f"The ${b}$ is not raised.")), (f"${b} + {t} = {b+2**h}$", "arith", ("Нэмэхгүй, үржүүлнэ.", "Multiply, do not add."))],
             (f"${h}$ удаа хоёроор үржигдэнэ: ${b} \\cdot {t} = {b} \\cdot {2**h} = {b*2**h}$.", f"It is multiplied by two ${h}$ times: ${b} \\cdot {t} = {b} \\cdot {2**h} = {b*2**h}$."), ("Нэг, хоёр, гурван цагийн дараах тоог бичээд зүй тогтлыг хараарай.", "Write the number after one, two and three hours and look for the pattern."), [f"Eq({b}*2**{h}, {b*2**h})"])


@H.kind("multi-step", 3, [("3.4", 6, "1.7", 6), ("5.6", 9, "1.4", 8), ("7.2", 7, "3.6", 6)])
def _(a, m, b, n):
    d = Q(a) * 10**m - Q(b) * 10**n
    s = str(int(d))
    e = len(s) - 1
    c = f"{s[0]}.{s[1:].rstrip('0')}".rstrip(".")
    return P(f"Нэг хотод ${sci(a, m)}$ ширхэг, өөр хотод ${sci(b, n)}$ ширхэг цаасан уут ашигладаг. Ялгавар нь хэд вэ?", f"One city uses ${sci(a, m)}$ paper bags and another ${sci(b, n)}$. What is the difference?", f"${sci(c, e)}$",
             [(f"${sci(str(round(float(Q(a)-Q(b)), 1)), m-n if m > n else 0)}$", "diff-powers", ("Арвын зэргийг хасдаггүй.", "The powers of ten are not subtracted.")), (f"${sci(c, e+1)}$", "place"), (f"${sci(str(round(float(Q(a)+Q(b)), 1)), m)}$", "wrong-reason", ("Нэмсэн байна.", "Added instead of subtracting.")), (f"${sci(c, e-1)}$", "place")],
             (f"${big(Q(a)*10**m)} - {big(Q(b)*10**n)} = {big(d)} = {sci(c, e)}$.",) * 2, ("Хоёр тоог ижил арвын зэрэгтэй бичээрэй.", "Write both with the same power of ten."), [f"Eq(Rational('{a}')*10**{m} - Rational('{b}')*10**{n}, Rational('{c}')*10**{e})"])


@H.kind("open", 3, [("8", -5, "2", -2), ("1", -4, "3", -2), ("2", -4, "8", -2)])
def _(t, e, h, k):
    n = Q(h) * Q(10)**k / (Q(t) * Q(10)**e)
    return P(f"Нэг хуудас цаасны зузаан ${sci(t, e)}$ м. Өндөр нь ${sci(h, k)}$ м болтол хэдэн хуудас овоолох вэ?", f"A sheet of paper is ${sci(t, e)}$ m thick. How many sheets make a pile ${sci(h, k)}$ m high?", f"${big(n)}$",
             [(f"${big(n*10)}$", "place"), (f"${rat(n/10)}$", "place"), (f"${rat(1/n)}$", "reversed")],
             (f"${F(sci(h, k), sci(t, e))} = {big(n)}$.",) * 2, ("Өндрийг нэг хуудасны зузаанд хуваана.", "Divide the height by the thickness of one sheet."), [f"Eq({h}*Integer(10)**({k})/({t}*Integer(10)**({e})), {n})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү бодлого. Тооцоолуургүйгээр бодно.", "Stretch problems. No calculator."),
         ("Зэргийн чанаруудыг хослуулан хэрэглэх.", "Combine the laws of exponents."),
         ("Бүгдийг ижил суурь эсвэл ижил илтгэгчтэй болгоно.", "Make the bases or the exponents equal."))


@X.kind("compare", 5, [(2, 30, 3, 20), (3, 40, 2, 60), (5, 20, 2, 50)])
def _(a, m, b, n):
    from math import gcd
    g = gcd(m, n)
    u, v = a**(m // g), b**(n // g)
    s, o = ("<", ">") if u < v else (">", "<")
    return P(f"Утгыг бодохгүйгээр жишээрэй: ${pw(a, m)}\\ \\square\\ {pw(b, n)}$. Илтгэгчийг ижил болгож үндэслээрэй.", f"Compare without working out the values: ${pw(a, m)}\\ \\square\\ {pw(b, n)}$. Make the exponents equal.", f"${pw(u, g)} {s} {pw(v, g)}$",
             [(f"${pw(u, g)} {o} {pw(v, g)}$", "reversed", ("Жишилт урвуу байна.", "The comparison is the wrong way round.")), (f"${pw(a*(m//g), g)} {'<' if a*(m//g) < b*(n//g) else '>'} {pw(b*(n//g), g)}$", "coef-times"), (f"${pw(u, g)} = {pw(v, g)}$", "arith")],
             (f"${pw(a, m)} = ({pw(a, m//g)})^{{{g}}} = {pw(u, g)}$, ${pw(b, n)} = ({pw(b, n//g)})^{{{g}}} = {pw(v, g)}$.",) * 2, (f"${m}$ ба ${n}$ тоонуудын хамгийн их ерөнхий хуваагчийг ашиглаарай.", f"Use the greatest common factor of ${m}$ and ${n}$."), [f"Eq({a}**{m}, {u}**{g})", f"Eq({b}**{n}, {v}**{g})", f"{u} {s} {v}"])


@X.kind("multi-step", 5, [(2, 10), (3, 6), (5, 4)])
def _(b, n):
    return P(f"${pw(b, n+2)} - {pw(b, n)}$ ялгавар ${pw(b, n)}$ тооноос хэд дахин их вэ?", f"How many times ${pw(b, n)}$ is the difference ${pw(b, n+2)} - {pw(b, n)}$?", f"${b*b-1}$",
             [(f"${b*b}$", "arith", ("Хасах үйлдлийг орхижээ.", "The subtraction was left out.")), (f"${b}^2 + 1$", "sign"), ("$2$", "wrong-reason", ("Илтгэгчийн ялгавар нь тоонуудын харьцаа биш.", "The difference of exponents is not the ratio."))],
             (f"${pw(b, n+2)} = {b*b} \\cdot {pw(b, n)}$. Ялгавар $({b*b} - 1) \\cdot {pw(b, n)} = {b*b-1} \\cdot {pw(b, n)}$.", f"${pw(b, n+2)} = {b*b} \\cdot {pw(b, n)}$. The difference is $({b*b} - 1) \\cdot {pw(b, n)} = {b*b-1} \\cdot {pw(b, n)}$."), (f"${pw(b, n)}$-г хаалтын гадна гаргаарай.".replace("$-г", "$ үржигдэхүүнийг"), f"Take ${pw(b, n)}$ out as a common factor."), [f"Eq({b}**{n+2} - {b}**{n}, {b*b-1}*{b}**{n})"])


@X.kind("reverse", 5, [(4, 8, 2, 2, 3), (9, 27, 3, 2, 3), (8, 16, 2, 3, 4)])
def _(p, q, b, u, v):
    # p^x = q^k with k chosen -> x integer
    k = 2 * u
    x = v * k // u
    return P(f"${p}^x = {q}^{k}$ тэгшитгэлээс $x$-ийг олоорой.", f"Find $x$ if ${p}^x = {q}^{k}$.", f"${x}$",
             [(f"${rat(Q(q*k, p))}$", "coef-times"), (f"${k}$", "wrong-reason", ("Суурь өөр тул илтгэгчүүд тэнцэхгүй.", "The bases differ, so the exponents are not equal.")), (f"${v*k}$", "arith", (f"${u}$-т хуваах үлджээ.".replace("$-т хуваах", "$ гэсэн тоонд хуваах"), f"It still has to be divided by ${u}$.")), (f"${v+k}$", "add-exp")],
             (f"${b}^{{{u}x}} = {b}^{{{v*k}}}$, ${u}x = {v*k}$, $x = {x}$.",) * 2, (f"${p}$ ба ${q}$ хоёуланг ${b}$ суурьтай бичээрэй.", f"Write both ${p}$ and ${q}$ as powers of ${b}$."), [f"Eq({p}**{x}, {q}**{k})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
