# -*- coding: utf-8 -*-
"""Grade 10 · Radicals and rational exponents.

Skill: write a root in simplest form, combine and multiply roots, clear a root
from a denominator, move between roots and rational exponents, and solve an
equation with a root in it, checking every root of the squared equation.
What goes wrong: the square factor comes out without its root, roots of
different numbers are added, only the denominator is multiplied, the wrong
conjugate is used, the exponent p/q is read as a multiplication, both sides
are squared before the root is alone, and an extraneous solution is kept.
Can do it: turns a length, a speed or a scaling story into a root, keeps the
exact value, and rejects the solution that squaring brought in.
"""
import sympy as sp

from bank_kit import F, P, Part, Q, R, W, WHY, ang, cube_fig, curve, dec, geo_fig, lin, plane, polygon, rat, seg, table
from g10.rational import m, px, rect, rq, solved, xs

UNIT, PREFIX = "radicals-and-rational-exponents", "g10-ra"
TITLE = ("Язгуур ба рационал илтгэгч", "Radicals & Rational Exponents")
BLURB = ("Язгуурыг хялбарчлах ба нэгтгэх, хуваарийг иррационалаас чөлөөлөх, рационал илтгэгч, язгуурт тэгшитгэл бодох.",
         "Simplifying and combining radicals, rationalising denominators, rational exponents and radical equations.")
MASTERY = {
    "skill": ("Язгуурыг хамгийн энгийн хэлбэрт бичиж, нэгтгэж, хуваарийг иррационалаас чөлөөлж, рационал илтгэгч хэрэглэж, язгуурт тэгшитгэлийг шийдийг нь шалгаж бодно.",
              "Write roots in simplest form, combine them, rationalise denominators, use rational exponents and solve radical equations with a check."),
    "mistakes": [
        ("Гүйцэд квадрат үржигдэхүүнийг язгуургүй нь биш, өөрийг нь гадагш гаргах.", "Taking the square factor out without taking its root."),
        ("Язгуур доторх тоонуудыг нэмэх.", "Adding the numbers under the roots."),
        ("Хуваарийг үржүүлээд хүртвэрийг орхих.", "Multiplying the denominator but not the numerator."),
        ("$a^{\\frac{p}{q}}$ зэргийг $a \\cdot \\frac{p}{q}$ гэж бодох.", "Reading $a^{\\frac{p}{q}}$ as $a \\cdot \\frac{p}{q}$."),
        ("Язгуурыг тусгаарлахаас өмнө квадрат зэрэгт дэвшүүлэх.", "Squaring before the root is alone."),
        ("Гадны шийдийг хасахгүй үлдээх.", "Keeping an extraneous solution."),
    ],
    "canDo": ("Урт, хурд, хэмжээний өөрчлөлтийн бодлогод язгуур ашиглаж, яг утгыг нь бичээд, гадны шийдийг хасна.",
              "Use roots in length, speed and scaling problems, keep the exact value and reject extraneous solutions."),
}
WHY.update({
    "ra-square-out": ("Гүйцэд квадратыг язгуураас гаргахдаа түүний язгуурыг авна.", "When a perfect square leaves the root, take its square root."),
    "ra-swapped": ("Гадна ба доторх тооны байрыг сольжээ.", "The number outside and the number under the root are swapped."),
    "ra-root-lost": ("Язгуурын тэмдэг алга болжээ.", "The root sign was lost."),
    "ra-index": ("Куб язгуурыг квадрат язгуур болгожээ.", "The cube root turned into a square root."),
    "ra-roots-added": ("Язгуур доторх тоонуудыг нэгтгэж болохгүй. Эхлээд язгуур бүрийг хялбарчилна.", "Numbers under different roots cannot be combined. Simplify each root first."),
    "ra-sign": ("Тэмдгээ дахин шалгаарай.", "Check the sign again."),
    "ra-middle": ("Хаалт үржүүлэхэд гарах дунд гишүүнийг орхижээ.", "The middle terms of the product were left out."),
    "ra-not-squared": ("Язгуурыг арилгахдаа нөгөө талыг квадрат зэрэгт дэвшүүлээгүй байна.", "The other side was not squared when the root was removed."),
    "ra-top-only": ("Хүртвэрийг л үржүүлжээ. Хуваарийг ч мөн үржүүлнэ.", "Only the numerator was multiplied. Multiply the denominator as well."),
    "ra-top-lost": ("Хүртвэр дэх тоог орхижээ.", "The number in the numerator was left out."),
    "ra-times-exp": ("Суурийг илтгэгчээр үржүүлжээ. Илтгэгчийн хуваарь нь язгуурын зэргийг, хүртвэр нь зэргийг заана.", "The base was multiplied by the exponent. The bottom of the exponent is the root, the top is the power."),
    "ra-power-lost": ("Язгуурыг авсан боловч зэрэгт дэвшүүлээгүй байна.", "The root was taken but not raised to the power."),
    "ra-neg-exp": ("Сөрөг илтгэгч нь урвууг заана. Хариу сөрөг тоо болохгүй.", "A negative exponent means the reciprocal. It does not make the answer negative."),
    "ra-neg-lost": ("Илтгэгчийн хасах тэмдгийг тооцоогүй байна.", "The minus of the exponent was not used."),
    "ra-extraneous": ("Энэ нь гадны шийд. Анхны тэгшитгэлд тавихад тэнцэхгүй.", "This is an extraneous solution. It fails in the original equation."),
    "ra-missed": ("Нэг шийд дутуу байна.", "One solution is missing."),
    "ra-halfway": ("Энэ нь завсрын хариу. Бодлогыг төгсгөөрэй.", "This is a halfway result. Finish the problem."),
    "ra-slip": ("Тооцоогоо дахин шалгаарай.", "Check your calculation again."),
    "ra-works-not-least": ("Энэ тоо тохирох боловч хамгийн бага нь биш.", "This number works, but it is not the least one."),
    "ra-order": ("Тоо бүрийн квадратыг олж жишээрэй.", "Square each number and compare."),
    "ra-linear": ("Утгууд ижил зөрөөгөөр өсөхгүй байна.", "The values do not grow by equal steps."),
})


def rt(n, c=1):
    """c times the square root of n, as a textbook prints it."""
    v = sp.Rational(c) * sp.sqrt(n)
    k, r = v.as_coeff_Mul()
    assert k.q == 1 and (r == 1 or r.is_Pow)
    return rat(k) if r == 1 else ("" if k == 1 else "-" if k == -1 else str(k)) + R(r.base)


def two(a, b, n):
    """a + b times the square root of n."""
    t = rt(n, abs(b))
    return f"{a} {'-' if b < 0 else '+'} {t}"


def num(a, b):
    """Two printed numbers are equal."""
    return f"Abs(N(({px(a)}) - ({px(b)}))) < 10**-9"


def tenth(v):
    return dec(Q(int(v * 10 + Q(1, 2)), 10))


def chain(*t):
    return m(" < ".join(t))


def pw(b, p, q=1):
    e = rat(Q(p, q))
    return b if e == "1" else f"{b}^{{{e}}}"


def swaps(v):
    """Three wrong orders of three printed numbers."""
    a, b, c = v
    return [(chain(b, a, c), "ra-order"), (chain(a, c, b), "ra-order"), (chain(c, b, a), "ra-order")]


def rising(v):
    return [f"N({px(a)}) < N({px(b)})" for a, b in zip(v, v[1:])]


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Язгуурыг хялбарчлах", "Simplifying roots"),
         ("Хариуг хамгийн энгийн хэлбэрээр бичнэ. Язгуур дотор гүйцэд квадрат үржигдэхүүн үлдэхгүй.", "Give answers in simplest form: no perfect square factor stays under the root."),
         ("Язгуурыг хамгийн энгийн хэлбэрт бичих, буцааж нэг язгуурт оруулах.", "Write a root in simplest form and put a number back under the root."),
         ("Язгуур доторх тооны хамгийн их гүйцэд квадрат хуваагчийг олно.", "Find the largest perfect square that divides the number under the root."))


@A.kind("direct", 1, [(7, 3), (7, 5), (8, 3)])
def _(k, r):
    n = k * k * r
    v = rt(r, k)
    return P(f"${R(n)}$ язгуурыг хамгийн энгийн хэлбэрээр бичээрэй.", f"Write ${R(n)}$ in simplest form.",
             m(v), [(m(rt(r, k * k)), "ra-square-out"), (m(f"{r}\\sqrt{{{k}}}"), "ra-swapped"), (m(k * r), "ra-root-lost")],
             (f"${R(n)} = \\sqrt{{{k * k} \\cdot {r}}} = {v}$.",) * 2,
             (f"{W(n, 'acc')} хуваадаг хамгийн их гүйцэд квадратыг хайгаарай.", f"Look for the largest perfect square that divides ${n}$."), [num(R(n), v)])


@A.kind("direct", 2, [(2, 5), (4, 3), (3, 3)])
def _(r, k):
    n = k ** 3 * r
    v = f"{k}{R(r, 3)}"
    return P(f"${R(n, 3)}$ язгуурыг хамгийн энгийн хэлбэрээр бичээрэй.", f"Write ${R(n, 3)}$ in simplest form.",
             m(v), [(m(f"{k ** 3}{R(r, 3)}"), "ra-square-out", ("Гүйцэд кубыг язгуураас гаргахдаа түүний куб язгуурыг авна.", "When a perfect cube leaves the root, take its cube root.")), (m(f"{k * k}{R(r, 3)}"), "ra-slip", (f"${R(k ** 3, 3)} = {k}$, ${k * k}$ биш.", f"${R(k ** 3, 3)} = {k}$, not ${k * k}$.")), (m(f"{r}{R(k, 3)}"), "ra-swapped"), (m(f"{k}\\sqrt{{{r}}}"), "ra-index")],
             (f"${R(n, 3)} = {R(f"{k ** 3} \\cdot {r}", 3)} = {v}$.",) * 2,
             (f"{W(n, 'acc')} хуваадаг гүйцэд куб хайгаарай.", f"Look for a perfect cube that divides ${n}$."), [num(R(n, 3), v)])


@A.kind("reverse", 2, [(6, 3), (4, 5), (5, 6)])
def _(a, b):
    n = a * a * b
    return P(f"${a}{R(b)} = \\sqrt{{n}}$ бол $n$-ийг олоорой.", f"Find $n$ if ${a}{R(b)} = \\sqrt{{n}}$.",
             m(n), [(m(a * b), "ra-not-squared", (f"{W(a, 'acc')} язгуур дотор оруулахдаа квадрат зэрэгт дэвшүүлнэ.", f"Square ${a}$ before it goes under the root.")), (m(a * a + b), "ra-slip", ("Язгуур дотор нэмэх биш, үржүүлнэ.", "Multiply under the root, do not add.")), (m((a * b) ** 2), "ra-slip", (f"${b}$ аль хэдийн язгуур дотор байгаа. Түүнийг квадрат зэрэгт дэвшүүлэхгүй.", f"${b}$ is already under the root. Do not square it."))],
             (f"$n = {a}^2 \\cdot {b} = {n}$.",) * 2,
             ("Хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Square both sides."), [num(f"{a}{R(b)}", R(n))])


@A.kind("reverse", 3, [(12, 3), (40, 10), (63, 7)])
def _(k, n):
    s = int(sp.sqrt(k * n))
    fac = " \\cdot ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sp.factorint(k).items())
    return P(f"$\\sqrt{{{k}n}}$ бүхэл тоо байх хамгийн бага натурал тоо $n$-ийг олоорой.", f"Find the least natural number $n$ for which $\\sqrt{{{k}n}}$ is an integer.",
             m(n), [(m(k), "ra-works-not-least"), (m(s), "ra-halfway", (f"Энэ нь $n$ биш, язгуурын утга.", "That is the value of the root, not $n$.")), (m(1), "ra-slip", (f"Энэ үед ${R(k)}$ гарна. Энэ нь бүхэл тоо биш.", f"This gives ${R(k)}$, which is not an integer."))],
             (f"${k} = {fac}$. Анхны тоо бүр тэгш зэрэгтэй болохын тулд ${n}$ дутуу байна. $\\sqrt{{{k} \\cdot {n}}} = {s}$.", f"${k} = {fac}$. For every prime to have an even power, ${n}$ is missing. $\\sqrt{{{k} \\cdot {n}}} = {s}$."),
             (f"{W(k, 'acc')} анхны тоонуудын үржвэрт задлаарай.", f"Write ${k}$ as a product of primes."), [f"Eq(sqrt({k}*{n}), {s})", *[f"Ne(floor(sqrt({k * j}))**2, {k * j})" for j in range(1, n)]])


@A.kind("figure", 2, [(2, 6), (4, 8), (3, 6)])
def _(a, b):
    n = a * a + b * b
    v = rt(n)
    return P("Нүд бүрийн тал $1$ нэгж. $AB$ хэрчмийн уртыг хамгийн энгийн язгуур хэлбэрээр бичээрэй.", "Each square of the grid has side $1$. Write the length of segment $AB$ as a root in simplest form.",
             m(v), [(m(a + b), "ra-slip", ("Энэ нь тор дагаж явсан зам. Хэрчим түүнээс богино.", "That is the path along the grid. The segment is shorter.")), (m(n), "ra-halfway", ("Энэ нь уртын квадрат.", "That is the square of the length.")), (m(rt(b * b - a * a)), "ra-sign", ("Катетуудын квадратыг хасах биш, нэмнэ.", "The squares of the legs are added, not subtracted."))],
             (f"${a}^2 + {b}^2 = {n}$ тул $AB = {R(n)} = {v}$.", f"${a}^2 + {b}^2 = {n}$, so $AB = {R(n)} = {v}$."),
             ("$AB$-г гипотенуз болгосон тэгш өнцөгт гурвалжин зураарай.", "Draw a right triangle with hypotenuse $AB$."), [num(f"\\sqrt{{{a}^2 + {b}^2}}", v)],
             fig=plane(x=(0, b + 2), y=(0, a + 2), bare=True, paths=[[(1, 1), (1 + b, 1 + a)]], points=[(1, 1, "A"), (1 + b, 1 + a, "B")]))


@A.kind("compare", 3, [("5", "3\\sqrt{3}", "2\\sqrt{7}", (25, 27, 28)), ("3\\sqrt{5}", "4\\sqrt{3}", "7", (45, 48, 49)), ("4\\sqrt{3}", "5\\sqrt{2}", "2\\sqrt{13}", (48, 50, 52))])
def _(a, b, c, s):
    v = (a, b, c)
    return P(f"Тооны машингүйгээр ${b}$, ${c}$, ${a}$ тоог багаас нь их рүү нь эрэмбэлж, $<$ тэмдэгтэй гинж болгож бичээрэй.", f"Without a calculator, order ${b}$, ${c}$, ${a}$ from least to greatest. Write a chain with $<$.",
             chain(*v), swaps(v),
             (f"Квадратууд нь ${s[0]}$, ${s[1]}$, ${s[2]}$. Иймд ${a} < {b} < {c}$.", f"In that order the squares are ${s[0]}$, ${s[1]}$, ${s[2]}$. So ${a} < {b} < {c}$."),
             ("Эерэг тооны квадрат их бол тоо нь өөрөө ч их.", "For positive numbers, the greater square belongs to the greater number."), [*rising(v), *[f"Eq(({px(t)})**2, {q})" for t, q in zip(v, s)]])


@A.kind("direct", 3, [(3, 2, 1), (5, 2, 2), (4, 3, 3)])
def _(k, r, j):
    e = f"{k * k * r}x^{2 * j + 1}"
    X = "x" if j == 1 else f"x^{j}"
    v = f"{k}{X}\\sqrt{{{r}x}}"
    return P(f"$x > 0$ үед $\\sqrt{{{e}}}$ язгуурыг хамгийн энгийн хэлбэрээр бичээрэй.", f"Write $\\sqrt{{{e}}}$ in simplest form for $x > 0$.",
             m(v), [(m(f"{k}{X}\\sqrt{{{r}}}"), "ra-slip", ("$x$-ийн зэрэг сондгой. Нэг $x$ язгуур дотор үлдэнэ.", "The power of $x$ is odd. One $x$ stays under the root.")), (m(f"{k * k}{X}\\sqrt{{{r}x}}"), "ra-square-out"), (m(f"{k}x^{2 * j}\\sqrt{{{r}x}}"), "ra-slip", ("Язгуураас гарахад илтгэгч хоёр дахин багасна.", "The exponent is halved when the power leaves the root."))],
             (f"$\\sqrt{{{e}}} = \\sqrt{{{k * k}x^{2 * j} \\cdot {r}x}} = {v}$.",) * 2,
             ("$x$-ийн тэгш зэргийг салгаж аваарай.", "Split off the even power of $x$."), [f"Abs(N((({px(R(e))}) - ({px(v)})).subs(x, {t}))) < 10**-9" for t in (2, 3)])


@A.kind("explain", 3, [(2, 7), (3, 11), (4, 19)])
def _(a, n):
    e = f"\\sqrt{{\\left({a} - {R(n)}\\right)^2}}"
    v = f"{R(n)} - {a}"
    return P(f"${e}$ илэрхийллийг гадна талын язгуургүйгээр бичээрэй.", f"Write ${e}$ without the outer root.",
             m(v), [(m(f"{a} - {R(n)}"), "ra-sign", ("Энэ тоо сөрөг. Квадрат язгуурын утга сөрөг байж болохгүй.", "This number is negative. A square root cannot be negative.")), (m(f"{a} + {R(n)}"), "ra-sign", ("Хаалт дотор нэмэх биш, хасах үйлдэл байна.", "Inside the bracket there is a difference, not a sum.")), (m(R(a * a + n)), "ra-middle", ("Ялгаврын квадрат нь квадратуудын нийлбэртэй тэнцүү биш.", "The square of a difference is not the sum of the squares."))],
             (f"${a} = {R(a * a)} < {R(n)}$ тул хаалт доторх тоо сөрөг. Язгуурын утга түүний модультай тэнцүү: ${v}$.", f"${a} = \\sqrt{{{a * a}}} < {R(n)}$, so the number in the bracket is negative. The root equals its absolute value: ${v}$."),
             (f"${a}$ ба ${R(n)}$ тооны аль нь их вэ?", f"Is ${a}$ or ${R(n)}$ greater?"), [num(e, v), f"{a} < N(sqrt({n}))"])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Язгууртай үйлдэл", "Operations with roots"),
         ("Язгуур бүрийг эхлээд хялбарчилна. Хариуг хамгийн энгийн хэлбэрээр бичнэ.", "Simplify each root first. Give answers in simplest form."),
         ("Ижил язгуурт гишүүдийг нэгтгэх, язгуурыг үржүүлэх, хаалт нээх.", "Combine like radicals, multiply roots and expand brackets."),
         ("Ижил язгуурт гишүүдийн коэффициентийг нэмж хасна, үржихдээ гадна тоо гадна, доторх нь дотор үржинэ.", "Add the coefficients of like radicals. In a product, multiply outside numbers together and inside numbers together."))


@B.kind("direct", 2, [(3, 5, -2, 3), (2, 7, -3, 1), (5, 4, 2, -3)])
def _(r, a, b, c):
    ks = (a, b, c)
    s = lambda i: " - " if ks[i] < 0 else " + "
    e = R(a * a * r) + "".join(s(i) + R(ks[i] ** 2 * r) for i in (1, 2))
    st = rt(r, a) + "".join(s(i) + rt(r, abs(ks[i])) for i in (1, 2))
    t, inner = sum(ks), sum((1 if k > 0 else -1) * k * k for k in ks) * r
    v = rt(r, t)
    return P(f"Хялбарчлаарай: ${e}$", f"Simplify: ${e}$",
             m(v), [(m(rt(inner)), "ra-roots-added"), (m(rt(r, a + abs(b) + abs(c))), "ra-sign"), (m(t), "ra-root-lost")],
             (f"${e} = {st} = {v}$.",) * 2,
             (f"Язгуур бүрийг ${R(r)}$ ашиглан илэрхийлээрэй.", f"Write every root in terms of ${R(r)}$."), [num(e, v), num(R(inner), rt(inner))])


@B.kind("direct", 2, [(2, 6, 5, 3), (4, 6, 3, 2), (3, 15, 2, 5)])
def _(a, p, b, q):
    e = f"{a}{R(p)} \\cdot {b}{R(q)}"
    v = rt(p * q, a * b)
    k = int(sp.sqrt(p * q).as_coeff_Mul()[0])
    r = p * q // k ** 2
    return P(f"Үржүүлж хялбарчлаарай: ${e}$", f"Multiply and simplify: ${e}$",
             m(v), [(m(rt(p * q, a + b)), "ra-slip", ("Язгуурын өмнөх тоонуудыг нэмэх биш, үржүүлнэ.", "Multiply the numbers in front of the roots, do not add them.")), (m(rt(p + q, a * b)), "ra-roots-added", ("Язгуур доторх тоонуудыг нэмэх биш, үржүүлнэ.", "Multiply the numbers under the roots, do not add them.")), (m(rt(r, a * b)), "ra-slip", (f"${R(p * q)}$ язгуурыг хялбарчлахад гарсан ${k}$ үржигдэхүүнийг орхижээ.", f"The factor ${k}$ from ${R(p * q)}$ was left out."))],
             (f"${e} = {a * b}{R(p * q)} = {a * b} \\cdot {rt(p * q)} = {v}$.",) * 2,
             ("Гадна тоонуудыг хооронд нь, доторх тоонуудыг хооронд нь үржүүлээрэй.", "Multiply outside with outside and inside with inside."), [num(e, v)])


@B.kind("direct", 3, [(5, 2, 3), (1, 4, 2), (2, 6, 5)])
def _(p, q, r):
    e = f"({p} + {R(r)})({q} - {R(r)})"
    v = two(p * q - r, q - p, r)
    return P(f"Хаалт нээж хялбарчлаарай: ${e}$", f"Expand and simplify: ${e}$",
             m(v), [(m(p * q - r), "ra-middle"), (m(two(p * q + r, q - p, r)), "ra-sign", (f"Сүүлийн үржвэр $-{r}$ гэж гарна.", f"The last product is $-{r}$.")), (m(two(p * q - r, p - q, r)), "ra-sign")],
             (f"${e} = {p * q} - {rt(r, p)} + {rt(r, q)} - {r} = {v}$.",) * 2,
             ("Нэг хаалтын гишүүн бүрийг нөгөө хаалтын гишүүн бүрээр үржүүлээрэй.", "Multiply every term of one bracket by every term of the other."), [num(e, v)])


@B.kind("direct", 2, [(3, 2), (2, 5), (4, 3)])
def _(a, r):
    e = f"({a} - {R(r)})^2"
    v = two(a * a + r, -2 * a, r)
    return P(f"Хаалт нээж хялбарчлаарай: ${e}$", f"Expand and simplify: ${e}$",
             m(v), [(m(a * a + r), "ra-middle"), (m(two(a * a - r, -2 * a, r)), "ra-sign", (f"$\\left(-{R(r)}\\right)^2 = {r}$, нэмэх тэмдэгтэй.", f"$\\left(-{R(r)}\\right)^2 = {r}$ is positive.")), (m(two(a * a + r, -a, r)), "ra-slip", ("Дунд гишүүн хоёр удаа орно.", "The middle term appears twice."))],
             (f"${e} = {a}^2 - 2 \\cdot {a} \\cdot {R(r)} + {r} = {v}$.",) * 2,
             ("$(a - b)^2 = a^2 - 2ab + b^2$ томьёог хэрэглээрэй.", "Use $(a - b)^2 = a^2 - 2ab + b^2$."), [num(e, v)])


@B.kind("reverse", 3, [(1, 2, 2, 7), (-1, 2, 3, 2), (1, 2, 5, 6)])
def _(s, k, r, t):
    c = t - s * k
    l = f"\\sqrt{{n}} {'+' if s > 0 else '-'} {R(k * k * r)} = {rt(r, t)}"
    n = c * c * r
    w = t * t * r - s * k * k * r
    return P(f"${l}$ бол $n$-ийг олоорой.", f"Find $n$ if ${l}$.",
             m(n), [(m(w), "ra-roots-added", ("Хоёр талыг гишүүнчлэн квадрат зэрэгт дэвшүүлж болохгүй.", "You cannot square a sum or a difference term by term.")), (m(c), "ra-halfway", (f"Энэ нь ${R(r)}$ язгуурын өмнөх коэффициент.", f"That is the coefficient of ${R(r)}$.")), (m(c * r), "ra-not-squared", (f"{W(c, 'acc')} язгуур дотор оруулахдаа квадрат зэрэгт дэвшүүлнэ.", f"Square ${c}$ before it goes under the root."))],
             (f"${R(k * k * r)} = {rt(r, k)}$, иймд $\\sqrt{{n}} = {rt(r, c)}$ ба $n = {c}^2 \\cdot {r} = {n}$.", f"${R(k * k * r)} = {rt(r, k)}$, so $\\sqrt{{n}} = {rt(r, c)}$ and $n = {c}^2 \\cdot {r} = {n}$."),
             (f"${R(k * k * r)}$ язгуурыг хялбарчлаарай.", f"Simplify ${R(k * k * r)}$."), [num(f"{R(n)} + {s * k}{R(r)}".replace("+ -", "- "), rt(r, t))])


@B.kind("figure", 3, [(6, 3), (4, 4), (6, 6)])
def _(b, h):
    n = (b // 2) ** 2 + h * h
    v = two(b, 2, n)
    k, r = sp.sqrt(n).as_coeff_Mul()
    return P("Нүд бүрийн тал $1$ нэгж. Гурвалжны периметрийг хамгийн энгийн язгуур хэлбэрээр бичээрэй.", "Each square of the grid has side $1$. Write the perimeter of the triangle in simplest radical form.",
             m(v), [(m(two(b, 1, n)), "ra-halfway", ("Хажуу талыг нэг л удаа тоолжээ.", "Only one of the equal sides was counted.")), (m(rt(r.base, b + 2 * k)), "ra-roots-added", ("Бүхэл тоо ба язгуур ижил язгуурт гишүүд биш, нэгтгэж болохгүй.", "A whole number and a root are not like terms and cannot be combined.")), (m(b + 2 * h), "ra-slip", ("Хажуу талын оронд өндрийг авчээ.", "The height was used in place of the slanted side."))],
             (f"Хажуу тал бүр $\\sqrt{{{b // 2}^2 + {h}^2}} = {rt(n)}$. Периметр нь ${b} + 2 \\cdot {rt(n)} = {v}$.", f"Each slanted side is $\\sqrt{{{b // 2}^2 + {h}^2}} = {rt(n)}$. The perimeter is ${b} + 2 \\cdot {rt(n)} = {v}$."),
             ("Гурвалжны өндрийг татаж, хажуу талыг Пифагорын теоремоор олоорой.", "Draw the height and find a slanted side with the Pythagorean theorem."), [num(f"{b} + 2 \\cdot {R(n)}", v)],
             fig=plane(x=(0, b + 2), y=(0, h + 2), bare=True, paths=[[(1, 1), (1 + b, 1), (1 + b / 2, 1 + h), (1, 1)]]))


@B.kind("figure", 3, [(50, 18), (75, 27), (80, 20)])
def _(s, t):
    v = f"{rt(s)} + {rt(t)}"
    (i, root), (j, _r) = sp.sqrt(s).as_coeff_Mul(), sp.sqrt(t).as_coeff_Mul()
    k, r = i + j, root.base
    a, b = 8.0 * i / k, 8.0 * j / k
    return P(f"Талбай нь ${s}$ ба ${t}$ байх хоёр квадратыг зэрэгцүүлэн тавьжээ. $AB$ хэрчмийн уртыг олоорой.", f"Two squares with areas ${s}$ and ${t}$ stand side by side. Find the length of segment $AB$.",
             m(rt(r, k)), [(m(rt(s + t)), "ra-roots-added", ("Талбайнуудыг нэмжээ. Эхлээд квадрат бүрийн талыг олно.", "The areas were added. Find the side of each square first.")), (m(rt(r, i - j)), "ra-sign", ("Энэ нь талуудын ялгавар.", "That is the difference of the sides.")), (m(rat(Q(s + t, 4))), "ra-slip", ("Квадратын талыг олохдоо талбайг дөрөвт хуваахгүй, язгуур авна.", "To find the side of a square, take the root of the area, do not divide it by four."))],
             (f"$AB = {R(s)} + {R(t)} = {v} = {rt(r, k)}$.",) * 2,
             ("Квадратын тал нь талбайн квадрат язгуур.", "The side of a square is the square root of its area."), [num(f"{R(s)} + {R(t)}", rt(r, k))],
             fig=geo_fig({"A": (0, 0), "e": (a, 0), "B": (a + b, 0), "c": (a + b, b), "g": (a, b), "h": (a, a), "i": (0, a), "p": (a / 2 - .5, a / 2), "q": (a / 2 + .5, a / 2), "r": (a + b / 2 - .5, b / 2), "s": (a + b / 2 + .5, b / 2)},
                         [seg("A", "B"), seg("B", "c"), seg("c", "g"), seg("e", "h"), seg("h", "i"), seg("i", "A"), seg("p", "q", str(s), bare=True), seg("r", "s", str(t), bare=True)], show=("A", "B"), height=170))


@B.kind("explain", 4, [("\\sqrt{a + b} = \\sqrt{a} + \\sqrt{b}", "a \\ge 0,\\ b \\ge 0", 0), ("\\sqrt{a - b} = \\sqrt{a} - \\sqrt{b}", "a \\ge b \\ge 0", 1), ("\\sqrt{ab} = \\sqrt{a} \\cdot \\sqrt{b}", "a \\ge 0,\\ b \\ge 0", 2)])
def _(e, c, i):
    st = (f"${c}$ байг. ${e}$ гэж Болд бичжээ. Энэ үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү? Заримдаа үнэн бол яг хэзээ үнэн болохыг бичээрэй.", f"Let ${c}$. Bold wrote ${e}$. Is this always, sometimes or never true? If it is sometimes true, say exactly when.")
    when = [("Заримдаа үнэн: зөвхөн $a = 0$ эсвэл $b = 0$ үед", "Sometimes true: only when $a = 0$ or $b = 0$"), ("Заримдаа үнэн: зөвхөн $b = 0$ эсвэл $a = b$ үед", "Sometimes true: only when $b = 0$ or $a = b$")]
    alw = ("Үргэлж үнэн", "Always true")
    nev = ("Хэзээ ч үнэн биш", "Never true")
    sw = ("Энэ тэнцэтгэлийг $a = 9$, $b = 4$ үед шалгаарай.", "Test it with $a = 9$, $b = 4$.")
    zero = ("$b = 0$ үед хоёр тал тэнцүү байна.", "The two sides are equal when $b = 0$.")
    ans = [when[0], when[1], alw][i]
    wrong = [[(alw, "ra-roots-added", sw), (nev, "ra-slip", zero), (("$a = b$ үед л үнэн", "Exactly when $a = b$"), "ra-slip", ("$a = b = 1$ үед шалгаарай.", "Test it with $a = b = 1$."))],
             [(alw, "ra-roots-added", sw), (nev, "ra-slip", zero), (("$b = 0$ үед л үнэн", "Only for $b = 0$"), "ra-missed", ("$a = b$ үед ч хоёр тал тэнцүү, тэг байна.", "When $a = b$ the two sides are also equal: both are zero."))],
             [(nev, "ra-slip", sw), (("$a = b$ үед л үнэн", "Only when $a = b$"), "ra-slip", sw), (("$a = 0$ эсвэл $b = 0$ үед л үнэн", "Only when $a = 0$ or $b = 0$"), "ra-slip", sw)]][i]
    why = [("Хоёр талыг квадрат зэрэгт дэвшүүлбэл $a + b = a + b + 2\\sqrt{ab}$. Иймд $ab = 0$ байх ёстой.", "Squaring both sides gives $a + b = a + b + 2\\sqrt{ab}$. So $ab = 0$ is needed."),
           ("$\\sqrt{a - b} + \\sqrt{b} = \\sqrt{a}$ гэж бичээд квадрат зэрэгт дэвшүүлбэл $2\\sqrt{(a - b)b} = 0$. Иймд $b = 0$ эсвэл $a = b$.", "Write $\\sqrt{a - b} + \\sqrt{b} = \\sqrt{a}$ and square: $2\\sqrt{(a - b)b} = 0$. So $b = 0$ or $a = b$."),
           ("Хоёр тал сөрөг биш, квадрат нь хоёулаа $ab$. Иймд үргэлж тэнцүү.", "Both sides are non-negative and both have the square $ab$. So they are always equal.")][i]
    return P(*st, ans, wrong, why, ("Хоёр талыг квадрат зэрэгт дэвшүүлж жишээрэй.", "Square both sides and compare."), None)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: юугаар үржүүлэх вэ", "Drill: what to multiply by"),
         ("Бутархайг бүү хялбарчил. Зөвхөн асуусан тоог бичээрэй.", "Do not simplify the fraction. Write only the number that is asked for."),
         ("Хуваарийг рационал болгох үржигдэхүүнийг таних.", "Find the factor that makes a denominator rational."),
         ("Нэг язгуурыг гүйцэд квадрат эсвэл куб болгоно, хоёр гишүүнтийг хосмогоор нь үржүүлнэ.", "Turn a single root into a perfect square or cube. Multiply a two-term denominator by its conjugate."))


@C.kind("stripped-drill", 1, [(5, 12, 3, 6), (1, 50, 2, 10), (7, 28, 7, 14)])
def _(a, k, n, s):
    return P(f"${F(a, R(k))}$ бутархайн хүртвэр, хуваарийг $\\sqrt{{n}}$ тоогоор үржүүлээд хуваарийг бүхэл тоо болгоно. Хамгийн бага натурал $n$-ийг олоорой.", f"The numerator and denominator of ${F(a, R(k))}$ are multiplied by $\\sqrt{{n}}$ to make the denominator an integer. Find the least natural number $n$.",
             m(n), [(m(k), "ra-works-not-least"), (m(s), "ra-halfway", ("Энэ нь $n$ биш, үржүүлсний дараах хуваарь.", "That is the new denominator, not $n$.")), (m(4 * n), "ra-works-not-least") if 4 * n != k else (m(9 * n), "ra-works-not-least")],
             (f"${R(k)} = {rt(k)}$, иймд $n = {n}$: ${R(k)} \\cdot {R(n)} = {R(k * n)} = {s}$.", f"${R(k)} = {rt(k)}$, so $n = {n}$: ${R(k)} \\cdot {R(n)} = {R(k * n)} = {s}$."),
             ("Хуваарийн язгуурыг эхлээд хялбарчлаарай.", "Simplify the root in the denominator first."), [f"Eq(sqrt({k}*{n}), {s})", *[f"Ne(floor(sqrt({k * j}))**2, {k * j})" for j in range(1, n)]])


@C.kind("stripped-drill", 1, [("3 + \\sqrt{2}", "3 - \\sqrt{2}", "4", ("3 + \\sqrt{2}", "3 - 2", "-3 - \\sqrt{2}")), ("\\sqrt{7} - 2", "\\sqrt{7} + 2", "3", ("\\sqrt{7} - 2", "7 + 4", "-\\sqrt{7} + 2")), ("5 - \\sqrt{3}", "5 + \\sqrt{3}", "11", ("5 - \\sqrt{3}", "5 + 3", "-5 + \\sqrt{3}"))])
def _(d, v, a, w):
    return P(f"${F(a, d)}$ бутархайн хуваарийн хосмогийг бичээрэй.", f"Write the conjugate of the denominator of ${F(a, d)}$.",
             m(v), [(m(w[0]), "ra-slip", ("Энэ нь хуваарь өөрөө. Түүнийг өөрөөр нь үржүүлэхэд язгуур үлдэнэ.", "That is the denominator itself. Multiplying it by itself leaves a root.")), (m(w[1]), "ra-root-lost"), (m(w[2]), "ra-sign", ("Хоёр гишүүний тэмдгийг хоёуланг нь сольжээ. Зөвхөн дундах тэмдгийг солино.", "Both signs were changed. Change only the sign in the middle."))],
             (f"Дундах тэмдгийг солино: ${v}$.", f"Change the sign in the middle: ${v}$."),
             ("Хосмог нь зөвхөн дундах тэмдгээрээ ялгаатай.", "A conjugate differs only in the middle sign."), [num(f"({d}) \\cdot ({v})", {"4": "7", "3": "3", "11": "22"}[a])])


@C.kind("stripped-drill", 1, [("4 + \\sqrt{6}", "4 - \\sqrt{6}", "16 - 6", 10, (22, -2, 96)), ("\\sqrt{11} - 3", "\\sqrt{11} + 3", "11 - 9", 2, (20, 8, 112)), ("\\sqrt{7} + \\sqrt{2}", "\\sqrt{7} - \\sqrt{2}", "7 - 2", 5, (9, 45, 14))])
def _(a, b, s, v, w):
    e = f"({a})({b})"
    fb = {22: ("Квадратуудыг нэмэх биш, хасна.", "Subtract the squares, do not add them."), -2: ("$4$ тоог квадрат зэрэгт дэвшүүлээгүй байна.", "The number $4$ was not squared."), 96: ("Квадратуудыг үржүүлжээ. Тэдгээрийг хасна.", "The squares were multiplied. Subtract them."),
          20: ("Квадратуудыг нэмэх биш, хасна.", "Subtract the squares, do not add them."), 8: ("$3$ тоог квадрат зэрэгт дэвшүүлээгүй байна.", "The number $3$ was not squared."), 112: ("$\\sqrt{11}$ тооны квадрат нь $11$.", "The square of $\\sqrt{11}$ is $11$."),
          9: ("Квадратуудыг нэмэх биш, хасна.", "Subtract the squares, do not add them."), 45: ("$\\sqrt{7}$ тооны квадрат нь $7$, $\\sqrt{2}$ тооны квадрат нь $2$.", "The square of $\\sqrt{7}$ is $7$ and the square of $\\sqrt{2}$ is $2$."), 14: ("Язгуур доторх тоонуудыг үржүүлжээ. Квадратуудын ялгаврыг олно.", "The numbers under the roots were multiplied. Find the difference of the squares.")}
    return P(f"Үржвэрийг олоорой: ${e}$", f"Find the product: ${e}$",
             m(v), [(m(t), "ra-slip", fb[t]) for t in w],
             (f"$(a + b)(a - b) = a^2 - b^2$ томьёогоор ${e} = {s} = {v}$.", f"By $(a + b)(a - b) = a^2 - b^2$, ${e} = {s} = {v}$."),
             ("Дунд гишүүд хоорондоо устана.", "The middle terms cancel."), [num(e, str(v)), num(s, str(v))])


@C.kind("stripped-drill", 2, [(1, 2), (2, 3), (1, 5)])
def _(a, p):
    k = p * p
    return P(f"${F(a, R(k, 3))}$ бутархайн хуваарийг бүхэл тоо болгохын тулд хүртвэр, хуваарийг ${R('n', 3)}$ тоогоор үржүүлнэ. Хамгийн бага натурал $n$-ийг олоорой.", f"To make the denominator of ${F(a, R(k, 3))}$ an integer, multiply the numerator and denominator by ${R('n', 3)}$. Find the least natural number $n$.",
             m(p), [(m(k), "ra-index", (f"${k} \\cdot {k} = {k * k}$ нь квадрат боловч куб биш.", f"${k} \\cdot {k} = {k * k}$ is a perfect square, not a perfect cube.")), (m(k * k), "ra-works-not-least"), (m(p ** 3), "ra-slip", (f"${k} \\cdot {p ** 3} = {k * p ** 3}$ нь гүйцэд куб биш.", f"${k} \\cdot {p ** 3} = {k * p ** 3}$ is not a perfect cube."))],
             (f"${k} \\cdot {p} = {p ** 3} = {p}^3$, иймд ${R(k, 3)} \\cdot {R(p, 3)} = {p}$.", f"${k} \\cdot {p} = {p ** 3} = {p}^3$, so ${R(k, 3)} \\cdot {R(p, 3)} = {p}$."),
             (f"{W(k, 'acc')} ямар тоогоор үржүүлбэл гүйцэд куб гарах вэ?", f"What times ${k}$ is a perfect cube?"), [f"Eq({k}*{p}, {p}**3)", *[f"Ne(floor(root({k * j}, 3) + Rational(1,1000))**3, {k * j})" for j in range(1, p)]])


@C.kind("reverse", 2, [(5, 11), (7, 2), (11, 25)])
def _(n, c):
    a = int(sp.sqrt(n + c))
    return P(f"$a > 0$ ба $(a + {R(n)})(a - {R(n)}) = {c}$ бол $a$-г олоорой.", f"Find $a$ if $a > 0$ and $(a + {R(n)})(a - {R(n)}) = {c}$.",
             m(a), [(m(a * a), "ra-halfway", ("Энэ нь $a^2$-ын утга.", "That is the value of $a^2$.")), (m(abs(c - n)), "ra-sign", (f"$a^2$-ыг олохдоо ${n}$ нэмнэ.", f"To find $a^2$, add ${n}$.")), (m(-a), "ra-sign", ("$a$ эерэг байх нөхцөлтэй.", "The condition says that $a$ is positive."))],
             (f"$a^2 - {n} = {c}$, $a^2 = {a * a}$, $a = {a}$.",) * 2,
             ("Зүүн талыг квадратуудын ялгавар болгоорой.", "Write the left side as a difference of squares."), [num(f"({a} + {R(n)})({a} - {R(n)})", str(c))])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хуваарийг иррационалаас чөлөөлөх", "Rationalising the denominator"),
         ("Хариуны хуваарьт язгуур үлдээхгүй, бутархайг хураана.", "Leave no root in the denominator and reduce the fraction."),
         ("Нэг ба хоёр гишүүнт хуваарийг иррационалаас чөлөөлөх.", "Rationalise one-term and two-term denominators."),
         ("Хүртвэр, хуваарийг ижил тоогоор үржүүлнэ. Хоёр гишүүнт хуваарьт хосмогийг нь авна.", "Multiply top and bottom by the same number. For two terms use the conjugate."))
RAT = lambda e: (f"Хуваарийг иррационалаас чөлөөлж хялбарчлаарай: ${e}$", f"Rationalise the denominator and simplify: ${e}$")


@D.kind("direct", 1, [(15, 10), (14, 21), (9, 6)])
def _(k, n):
    q = Q(k, n)
    v = F(rt(n, q.p), q.q)
    return P(*RAT(F(k, R(n))),
             m(v), [(m(f"{k}{R(n)}"), "ra-slip", (f"Хуваарьт байсан ${R(n)} \\cdot {R(n)} = {n}$ тоог орхижээ.", f"The denominator ${R(n)} \\cdot {R(n)} = {n}$ was left out.")), (m(F(R(n), n)), "ra-top-lost"), (m(rat(q)), "ra-root-lost")],
             (f"${F(k, R(n))} = {F(f'{k}{R(n)}', n)} = {v}$.",) * 2,
             (f"Хүртвэр, хуваарийг ${R(n)}$ тоогоор үржүүлээрэй.", f"Multiply the top and the bottom by ${R(n)}$."), [num(F(k, R(n)), v)])


@D.kind("direct", 2, [(5, 12, 3, 6), (7, 8, 2, 4), (2, 27, 3, 9)])
def _(a, b, k, d):
    e = f"\\sqrt{{{F(a, b)}}}"
    v = F(R(a * k), d)
    return P(*RAT(e),
             m(v), [(m(F(R(a), d)), "ra-top-lost", (f"Хуваарийг ${R(k)}$ тоогоор үржүүлсэн боловч хүртвэрийг үржүүлээгүй байна.", f"The bottom was multiplied by ${R(k)}$ but the top was not.")), (m(F(R(a * k), b)), "ra-slip", (f"${R(b)} \\cdot {R(k)}$ үржвэр {W(d, 'com')} тэнцүү.", f"${R(b)} \\cdot {R(k)}$ is ${d}$.")), (m(F(a * k, d)), "ra-root-lost")],
             (f"${e} = {F(R(a), R(b))} = {F(R(a) + ' ' + chr(92) + 'cdot ' + R(k), R(b) + ' ' + chr(92) + 'cdot ' + R(k))} = {v}$.",) * 2,
             ("Язгуурыг хүртвэр, хуваарьт нь салгаж бичээрэй.", "Split the root between the top and the bottom."), [num(e, v), f"Eq(sqrt({b}*{k}), {d})"])


@D.kind("direct", 2, [(14, "3 + \\sqrt{2}", "3 - \\sqrt{2}", 7, "6 - 2\\sqrt{2}", ("6 + 2\\sqrt{2}", "42 - 14\\sqrt{2}", "6 - \\sqrt{2}")), (10, "\\sqrt{7} - \\sqrt{2}", "\\sqrt{7} + \\sqrt{2}", 5, "2\\sqrt{7} + 2\\sqrt{2}", ("2\\sqrt{7} - 2\\sqrt{2}", "10\\sqrt{7} + 10\\sqrt{2}", "2\\sqrt{7} + \\sqrt{2}")), (22, "4 - \\sqrt{5}", "4 + \\sqrt{5}", 11, "8 + 2\\sqrt{5}", ("8 - 2\\sqrt{5}", "88 + 22\\sqrt{5}", "8 + \\sqrt{5}"))])
def _(k, d, c, n, v, w):
    return P(*RAT(F(k, d)),
             m(v), [(m(w[0]), "ra-sign", ("Хосмогоор биш, хуваариар нь үржүүлсэн байна.", "The denominator itself was used in place of its conjugate.")), (m(w[1]), "ra-top-only"), (m(w[2]), "ra-slip", ("Хаалтын өмнөх тоо хоёр гишүүнийг хоёуланг нь үржүүлнэ.", "The number in front of the bracket multiplies both terms."))],
             (f"${F(k, d)} = {F(f'{k}({c})', n)} = {k // n}({c}) = {v}$.",) * 2,
             (f"Хосмог нь ${c}$.", f"The conjugate is ${c}$."), [num(F(k, d), v), num(f"({d})({c})", str(n))])


@D.kind("direct", 3, [("\\sqrt{3} + 1", "\\sqrt{3} - 1", "4 + 2\\sqrt{3}", 2, "2 + \\sqrt{3}", ("-1", "4 + 2\\sqrt{3}", "2")), ("\\sqrt{6} + 2", "\\sqrt{6} - 2", "10 + 4\\sqrt{6}", 2, "5 + 2\\sqrt{6}", ("-1", "10 + 4\\sqrt{6}", "5")), ("\\sqrt{7} + \\sqrt{5}", "\\sqrt{7} - \\sqrt{5}", "12 + 2\\sqrt{35}", 2, "6 + \\sqrt{35}", ("-1", "12 + 2\\sqrt{35}", "6"))])
def _(a, b, t, n, v, w):
    e = F(a, b)
    return P(*RAT(e),
             m(v), [(m(w[0]), "ra-slip", ("Нийлбэр ба ялгаврын ижил гишүүдийг хурааж болохгүй.", "Equal terms of a sum and a difference cannot be cancelled.")), (m(w[1]), "ra-halfway", (f"Хуваарь ${n}$ гарна. Түүнд хуваагаагүй байна.", f"The denominator becomes ${n}$. You still have to divide by it.")), (m(w[2]), "ra-middle", ("Хүртвэрийг квадрат зэрэгт дэвшүүлэхэд гарах дунд гишүүнийг орхижээ.", "The middle term of the squared numerator was left out."))],
             (f"${e} = {F(f'({a})^2', n)} = {F(t, n)} = {v}$.",) * 2,
             (f"Хүртвэр, хуваарийг ${a}$ тоогоор үржүүлээрэй.", f"Multiply top and bottom by ${a}$."), [num(e, v), num(f"({a})^2", t), num(f"({a})({b})", str(n))])


@D.kind("multi-step", 3, [(5, 2), (10, 3), (17, 4)])
def _(n, a):
    f, g = F(1, f"{R(n)} - {a}"), F(1, f"{R(n)} + {a}")
    e = f"{f} - {g}"
    return P(f"Тооны машингүйгээр утгыг олоорой: ${e}$", f"Find the value without a calculator: ${e}$",
             m(2 * a), [(m(0), "ra-sign", ("Хоёр бутархайн хуваарь өөр учир тэдгээр тэнцүү биш.", "The denominators differ, so the fractions are not equal.")), (m(rt(n, 2)), "ra-sign", ("Энэ нь хоёр бутархайн нийлбэр. Хасах тэмдэг хаалтын гишүүн бүрд хамаарна.", "That is the sum of the fractions. The minus applies to every term of the bracket.")), (m(a), "ra-slip", (f"Хасахад ${a}$ хоёр удаа нэмэгдэнэ.", f"The number ${a}$ is added twice."))],
             (f"${f} = {R(n)} + {a}$, ${g} = {R(n)} - {a}$. Ялгавар нь $({R(n)} + {a}) - ({R(n)} - {a}) = {2 * a}$.", f"${f} = {R(n)} + {a}$ and ${g} = {R(n)} - {a}$. The difference is $({R(n)} + {a}) - ({R(n)} - {a}) = {2 * a}$."),
             ("Бутархай бүрийг тусад нь иррационалаас чөлөөлөөрэй.", "Rationalise each fraction on its own."), [num(e, str(2 * a)), num(f, f"{R(n)} + {a}")])


@D.kind("figure", 3, [(8, "\\sqrt{5} + 1", "\\sqrt{5} - 1", 4, "2\\sqrt{5} - 2", "√5 + 1", ("2\\sqrt{5} + 2", "8\\sqrt{5} - 8", "\\frac{8\\sqrt{5}}{5} + 8")), (9, "\\sqrt{7} + 2", "\\sqrt{7} - 2", 3, "3\\sqrt{7} - 6", "√7 + 2", ("3\\sqrt{7} + 6", "9\\sqrt{7} - 18", "\\frac{9\\sqrt{7}}{7} + \\frac{9}{2}")), (12, "3 + \\sqrt{3}", "3 - \\sqrt{3}", 6, "6 - 2\\sqrt{3}", "3 + √3", ("6 + 2\\sqrt{3}", "36 - 12\\sqrt{3}", "4 + 4\\sqrt{3}"))])
def _(s, d, c, n, v, lab, w):
    return P(f"Тэгш өнцөгтийн талбай ${s}$, нэг тал нь ${d}$. Нөгөө талыг хуваарьт язгуургүйгээр бичээрэй.", f"A rectangle has area ${s}$ and one side ${d}$. Write the other side with no root in a denominator.",
             m(v), [(m(w[0]), "ra-sign", ("Хүртвэрийг хосмогоор биш, хуваариар нь үржүүлжээ.", "The numerator was multiplied by the denominator itself, not by its conjugate.")), (m(w[1]), "ra-top-only"), (m(w[2]), "ra-slip", ("Нийлбэрт хуваахдаа гишүүн тус бүрд нь салгаж хувааж болохгүй.", "Dividing by a sum is not dividing by each term."))],
             (f"${F(s, d)} = {F(f'{s}({c})', n)} = {v}$.",) * 2,
             ("Талбайг мэдэгдэж байгаа талд нь хуваагаарай.", "Divide the area by the known side."), [num(F(s, d), v), num(f"({d})({v})", str(s))],
             fig=rect("?", lab))


@D.kind("reverse", 4, [(7, 6), (11, 10), (20, 19)])
def _(a, b):
    v = F(1, f"{R(a)} + {R(b)}")
    e = f"{R(a)} - {R(b)}"
    return P(f"${e}$ ялгаврыг хүртвэр нь $1$ байх бутархайгаар бичээрэй. Энэ удаа хуваарьт язгуур үлдэж болно.", f"Write the difference ${e}$ as a fraction with numerator $1$. This time a root may stay in the denominator.",
             m(v), [(m(F(1, e)), "ra-sign", ("Хосмогийг нь биш, ялгаврыг өөрийг нь хуваарьт бичжээ.", "The difference itself was put in the denominator, not its conjugate.")), (m(F(1, R(a + b))), "ra-roots-added", (f"${R(a)} + {R(b)}$ нийлбэр ${R(a + b)}$ язгууртай тэнцүү биш.", f"${R(a)} + {R(b)}$ is not equal to ${R(a + b)}$.")), (m(F(1, a + b)), "ra-root-lost")],
             (f"${e} = {F(f'({e})({R(a)} + {R(b)})', f'{R(a)} + {R(b)}')} = {v}$.",) * 2,
             ("$1$ хуваарьтай бутархай гэж үзээд, хосмогоор нь үржүүлээрэй.", "Think of it as a fraction with denominator $1$ and multiply by the conjugate."), [num(e, v)])


@D.kind("compare", 2, [(10, 2, "1.414", 5, "7.1"), (15, 3, "1.732", 5, "8.7"), (20, 5, "2.236", 4, "8.9")])
def _(k, n, ap, c, val):
    e = F(k, R(n))
    f = Q(ap) * k
    return P(f"${R(n)} \\approx {ap}$. ${e}$ бутархайн ойролцоо утгыг олж, аравны нэг хүртэл тоймлоорой.", f"${R(n)} \\approx {ap}$. Find an approximate value of ${e}$, rounded to the nearest tenth.",
             m(val), [(m(tenth(f)), "ra-top-only", (f"Хуваарьт ${n}$ гарна. Түүнд хуваагаагүй байна.", f"The denominator becomes ${n}$. You still have to divide by it.")), (m(tenth(Q(ap))), "ra-top-lost", (f"Язгуурын өмнө гарах ${c}$ тоог орхижээ.", f"The ${c}$ in front of the root was left out.")), (m(c), "ra-root-lost")],
             (f"${e} = {F(f'{k}{R(n)}', n)} = {c}{R(n)} \\approx {c} \\cdot {ap} \\approx {val}$.",) * 2,
             ("Эхлээд хуваарийг иррационалаас чөлөөлөөрэй.", "Rationalise the denominator first."), [num(e, f"{c}{R(n)}"), *[f"Abs({t} - Rational('{val}')) < Rational(1,20)" for t in (f"{c}*Rational('{ap}')", f"{k}/Rational('{ap}')")]])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Рационал илтгэгч", "Rational exponents"),
          ("Тооны машин хэрэглэхгүй. Илтгэгчийн хуваарь язгуурыг, хүртвэр зэргийг заана.", "No calculator. The bottom of the exponent is the root and the top is the power."),
          ("Рационал илтгэгчтэй зэргийн утгыг олох, язгуурыг зэрэг хэлбэрээр бичих.", "Evaluate powers with rational exponents and write roots as powers."),
          ("Эхлээд язгуур авч, дараа нь зэрэгт дэвшүүлнэ.", "Take the root first and then raise to the power."))


@E_.kind("direct", 1, [(27, 4, 3, 3), (81, 3, 4, 3), (32, 3, 5, 2)])
def _(b, p, q, r):
    e = pw(b, p, q)
    return P(f"${e}$ зэргийн утгыг олоорой.", f"Find the value of ${e}$.",
             m(r ** p), [(m(rat(Q(b * p, q))), "ra-times-exp"), (m(r), "ra-power-lost"), (m(r * p), "ra-slip", (f"Язгуурыг {W(p, 'ins')} үржүүлэх биш, ${p}$ зэрэгт дэвшүүлнэ.", f"Raise the root to the power ${p}$, do not multiply by ${p}$."))],
             (f"${e} = \\left({R(b, q)}\\right)^{p} = {r}^{p} = {r ** p}$.",) * 2,
             (f"${R(b, q)}$ хэд вэ?", f"What is ${R(b, q)}$?"), [f"Eq(Integer({b})**Rational({p},{q}), {r ** p})"])


@E_.kind("direct", 3, [(4, 9, 3, 2, 2, 3), (8, 27, 2, 3, 2, 3), (16, 81, 1, 4, 2, 3)])
def _(a, b, p, q, x, y):
    e = f"\\left({F(a, b)}\\right)^{{-{F(p, q)}}}"
    v, u = Q(y, x) ** p, Q(x, y) ** p
    return P(f"${e}$ зэргийн утгыг бутархайгаар бичээрэй.", f"Write the value of ${e}$ as a fraction.",
             m(rat(v)), [(m(rat(u)), "ra-neg-lost"), (m("-" + rat(u)), "ra-neg-exp"), (m(F(b, a)), "ra-power-lost", (f"Бутархайг урвуулсан боловч ${F(p, q)}$ зэрэгт дэвшүүлээгүй байна.", f"The fraction was turned over but not raised to the power ${F(p, q)}$."))],
             (f"${e} = \\left({F(b, a)}\\right)^{{{F(p, q)}}} = " + (f"\\left({F(y, x)}\\right)^{p} = " if p > 1 else "") + f"{rat(v)}$.",) * 2,
             ("Сөрөг илтгэгчийг арилгахын тулд бутархайг урвуулаарай.", "Turn the fraction over to remove the minus of the exponent."), [f"Eq(Rational({a},{b})**Rational(-{p},{q}), {rq(v)})"])


@E_.kind("direct", 2, [("x\\sqrt{x}", "x \\cdot x^{\\frac{1}{2}}", (3, 2), ((1, 2), (2, 1), (2, 3))), ("x^2 \\cdot \\sqrt[3]{x}", "x^2 \\cdot x^{\\frac{1}{3}}", (7, 3), ((2, 3), (5, 1), (3, 7))), ("\\sqrt{x} \\cdot \\sqrt[3]{x}", "x^{\\frac{1}{2}} \\cdot x^{\\frac{1}{3}}", (5, 6), ((1, 6), (2, 5), (1, 5)))])
def _(e, s, v, w):
    pr = {(1, 2): ("Язгуурын өмнөх $x$ нь $x^1$. Илтгэгчүүдийг нэмнэ.", "The $x$ in front of the root is $x^1$. Add the exponents."), (2, 1): ("$\\sqrt{x}$ нь $x$ биш, $x^{\\frac{1}{2}}$.", "$\\sqrt{x}$ is $x^{\\frac{1}{2}}$, not $x$."),
          (2, 3): ("Илтгэгчүүдийг үржүүлжээ. Үржвэрт илтгэгчүүдийг нэмнэ.", "The exponents were multiplied. In a product they are added.") if "3" in e else ("Илтгэгч урвуугаараа байна. Доорх тоо язгуурын зэргийг заана.", "The exponent is upside down. The bottom number is the root."),
          (5, 1): ("$\\sqrt[3]{x}$ нь $x^3$ биш, $x^{\\frac{1}{3}}$.", "$\\sqrt[3]{x}$ is $x^{\\frac{1}{3}}$, not $x^3$."), (3, 7): ("Илтгэгч урвуугаараа байна. Доорх тоо язгуурын зэргийг заана.", "The exponent is upside down. The bottom number is the root."),
          (1, 6): ("Илтгэгчүүдийг үржүүлжээ. Үржвэрт илтгэгчүүдийг нэмнэ.", "The exponents were multiplied. In a product they are added."), (2, 5): ("Бутархай нэмэхдээ хүртвэр, хуваарийг тусад нь нэмжээ.", "The tops and the bottoms were added separately."), (1, 5): ("Язгуурын зэргүүдийг нэмжээ. Илтгэгчүүдийг ерөнхий хуваарьт шилжүүлж нэмнэ.", "The root numbers were added. Add the exponents with a common denominator.")}
    return P(f"$x > 0$ үед ${e}$ илэрхийллийг $x$-ийн нэг зэрэг болгож бичээрэй.", f"For $x > 0$, write ${e}$ as a single power of $x$.",
             m(pw("x", *v)), [(m(pw("x", *t)), "ra-slip", pr[t]) for t in w],
             (f"${e} = {s} = {pw('x', *v)}$.",) * 2,
             ("Язгуурыг рационал илтгэгчээр бичээрэй.", "Write the root with a rational exponent."), [f"Abs(N((({px(e)}) - x**Rational({v[0]},{v[1]})).subs(x, {t}))) < 10**-9" for t in (2, 3)])


@E_.kind("direct", 3, [((3, 4), (1, 2), (1, 3), (11, 12)), ((2, 3), (5, 6), (1, 4), (5, 4)), ((1, 2), (1, 3), (1, 4), (7, 12))])
def _(a, b, c, v):
    a, b, c, v = Q(*a), Q(*b), Q(*c), Q(*v)
    w = lambda t: pw("x", t.p, t.q)
    e = F(f"{w(a)} \\cdot {w(b)}", w(c))
    return P(f"$x > 0$ үед ${e}$ илэрхийллийг $x$-ийн нэг зэрэг болгож бичээрэй.", f"For $x > 0$, write ${e}$ as a single power of $x$.",
             m(w(v)), [(m(w(a * b / c)), "ra-slip", ("Илтгэгчүүдийг үржүүлж, хуваажээ. Тэдгээрийг нэмж, хасна.", "The exponents were multiplied and divided. They should be added and subtracted.")), (m(w(a + b + c)), "ra-sign", ("Хуваарийн илтгэгчийг нэмэх биш, хасна.", "The exponent in the denominator is subtracted, not added.")), (m(w(a + b)), "ra-halfway", ("Хуваарийг орхижээ.", "The denominator was left out."))],
             (f"${rat(a)} + {rat(b)} - {rat(c)} = {rat(v)}$, иймд ${e} = {w(v)}$.", f"${rat(a)} + {rat(b)} - {rat(c)} = {rat(v)}$, so ${e} = {w(v)}$."),
             ("Үржихэд илтгэгчүүдийг нэмж, хуваахад хасна.", "Add exponents when multiplying and subtract them when dividing."), [f"Eq({rq(a)} + {rq(b)} - {rq(c)}, {rq(v)})"])


@E_.kind("figure", 2, [(8, 2), (27, 3), (64, 4)])
def _(b, r):
    t = table(["$p$", m(F(1, 3)), m(F(2, 3)), "$1$", m(F(4, 3))], [[f"${b}^p$", m(r), "$a$", m(b), "$b$"]])
    f = lambda u, v: f"$a = {rat(u)},\\ b = {rat(v)}$"
    d = Q(b - r, 2)
    return P(f"Хүснэгтэд ${b}^p$ зэргийн утгуудыг бичжээ. $a$, $b$ тоог олоорой.{t}", f"The table shows values of ${b}^p$. Find the numbers $a$ and $b$.{t}",
             f(r ** 2, r ** 4), [(f(r + d, b + d), "ra-linear"), (f(Q(2 * b, 3), Q(4 * b, 3)), "ra-times-exp"), (f(r * 2, r * 4), "ra-slip", ("Илтгэгч хоёр дахин ихсэхэд утга нь квадрат зэрэгт дэвшинэ.", "When the exponent doubles, the value is squared."))],
             (f"${b}^{{{F(1, 3)}}} = {r}$, иймд $a = {r}^2 = {r ** 2}$ ба $b = {r}^4 = {r ** 4}$.", f"${b}^{{{F(1, 3)}}} = {r}$, so $a = {r}^2 = {r ** 2}$ and $b = {r}^4 = {r ** 4}$."),
             ("Илтгэгч $\\frac{1}{3}$-ээр ихсэх бүрд утга ижил тоогоор үржигдэнэ.", "Every step of $\\frac{1}{3}$ in the exponent multiplies the value by the same number."), [f"Eq(Integer({b})**Rational(2,3), {r ** 2})", f"Eq(Integer({b})**Rational(4,3), {r ** 4})"])


@E_.kind("compare", 3, [((49, 1, 2), (4, 3, 2), (27, 2, 3)), ((8, -2, 3), (9, -1, 2), (16, -1, 4)), ((8, 4, 3), (125, 2, 3), (9, 3, 2))])
def _(*v):
    t = [pw(*u) for u in v]
    s = [rat(sp.Integer(b) ** Q(p, q)) for b, p, q in v]
    return P(f"${t[2]}$, ${t[0]}$, ${t[1]}$ тоог багаас нь их рүү нь эрэмбэлж, $<$ тэмдэгтэй гинж болгож бичээрэй.", f"Order ${t[2]}$, ${t[0]}$, ${t[1]}$ from least to greatest. Write a chain with $<$.",
             chain(*t), [(w[0], "ra-order", ("Зэрэг бүрийн утгыг олж жишээрэй.", "Find the value of each power and compare.")) for w in swaps(t)],
             (f"${t[0]} = {s[0]}$, ${t[1]} = {s[1]}$, ${t[2]} = {s[2]}$.",) * 2,
             ("Зэрэг бүрийн утгыг тусад нь олоорой.", "Find the value of each power."), [f"{rq(a)} < {rq(b)}" for a, b in zip([Q(sp.Integer(b) ** Q(p, q)) for b, p, q in v], [Q(sp.Integer(b) ** Q(p, q)) for b, p, q in v][1:])])


@E_.kind("multi-step", 3, [(7, 1, 3, 6), (5, 1, 4, 8), (2, 2, 3, 6)])
def _(b, p, q, n):
    e = p * n // q
    return P(f"$a = {pw(b, p, q)}$ бол $a^{n}$ зэргийн утгыг олоорой.", f"If $a = {pw(b, p, q)}$, find the value of $a^{n}$.",
             m(b ** e), [(m(b * e), "ra-slip", (f"Суурийг ${e}$ зэрэгт дэвшүүлнэ, {W(e, 'ins')} үржүүлэхгүй.", f"Raise the base to the power ${e}$, do not multiply it by ${e}$.")), (m(b ** p if p > 1 else b), "ra-halfway", (f"Энэ нь $a^{q}$ зэргийн утга.", f"That is the value of $a^{q}$.")), (m(b ** (e + 1)), "ra-slip", ("Илтгэгчүүдийн үржвэрийг дахин олоорой.", "Work out the product of the exponents again."))],
             (f"$a^{n} = {b}^{{{F(p, q)} \\cdot {n}}} = {b}^{e} = {b ** e}$.",) * 2,
             ("Зэргийг зэрэгт дэвшүүлэхэд илтгэгчүүд үржигдэнэ.", "Exponents multiply when a power is raised to a power."), [f"Eq((Integer({b})**Rational({p},{q}))**{n}, {b ** e})"])


@E_.kind("reverse", 3, [("\\sqrt{x\\sqrt{x}}", "\\left(x^{\\frac{3}{2}}\\right)^{\\frac{1}{2}}", (3, 4), ((3, 2), (1, 4), (3, 1)), "x\\sqrt{x} = x^{\\frac{3}{2}}"), ("\\sqrt[3]{x\\sqrt{x}}", "\\left(x^{\\frac{3}{2}}\\right)^{\\frac{1}{3}}", (1, 2), ((3, 2), (1, 6), (9, 2)), "x\\sqrt{x} = x^{\\frac{3}{2}}"), ("\\sqrt{x\\sqrt[3]{x}}", "\\left(x^{\\frac{4}{3}}\\right)^{\\frac{1}{2}}", (2, 3), ((4, 3), (1, 6), (8, 3)), "x\\sqrt[3]{x} = x^{\\frac{4}{3}}")])
def _(e, s, v, w, inn):
    third = ("Гадна талын язгуурыг авах биш, зэрэгт дэвшүүлжээ.", "The outer root was turned into a power.")
    return P(f"$x > 0$ үед ${e}$ илэрхийллийг $x$-ийн нэг зэрэг болгож бичээрэй.", f"For $x > 0$, write ${e}$ as a single power of $x$.",
             m(pw("x", *v)), [(m(pw("x", *w[0])), "ra-halfway", ("Зөвхөн дотор талыг бичжээ. Гадна язгуур үлдсэн.", "That is only the inside. The outer root is still to be taken.")), (m(pw("x", *w[1])), "ra-slip", ("Гадна язгуур доторх эхний $x$ үржигдэхүүнийг орхижээ.", "The first factor $x$ under the outer root was left out.")), (m(pw("x", *w[2])), "ra-slip", third)],
             (f"${inn}$, иймд ${e} = {s} = {pw('x', *v)}$.", f"${inn}$, so ${e} = {s} = {pw('x', *v)}$."),
             ("Дотор талаас нь эхлээд бичээрэй.", "Start from the inside."), [f"Abs(N((({px(e)}) - x**Rational({v[0]},{v[1]})).subs(x, {t}))) < 10**-9" for t in (2, 3)])


@E_.kind("modelling", 4, [(27, 9, 3), (8, 4, 2), (125, 25, 5)])
def _(T, r, c):
    return P(f"Гараг нарыг $T = r^{{\\frac{{3}}{{2}}}}$ жилд нэг тойрдог. $r$ нь нарнаас гараг хүртэлх зай, нарнаас Дэлхий хүртэлх зай $1$ нэгж. Нарыг ${T}$ жилд нэг тойрдог гарагийн $r$-ийг олоорой.", f"A planet goes round the Sun in $T = r^{{\\frac{{3}}{{2}}}}$ years. Here $r$ is its distance from the Sun, and the distance of the Earth is $1$ unit. Find $r$ for a planet that goes round the Sun in ${T}$ years.",
             m(r), [(m(c), "ra-power-lost", ("Энэ нь $\\sqrt{r}$ тооны утга.", "That is the value of $\\sqrt{r}$.")), (m(rat(Q(2 * T, 3))), "ra-times-exp", (f"${T}$ тоог $\\frac{{2}}{{3}}$ бутархайгаар үржүүлжээ. Харин түүнийг $\\frac{{2}}{{3}}$ зэрэгт дэвшүүлнэ.", f"${T}$ was multiplied by $\\frac{{2}}{{3}}$. It should be raised to the power $\\frac{{2}}{{3}}$.")), (m(c ** 4), "ra-slip", ("$\\sqrt{r}$ тоог олсны дараа нэг л удаа квадрат зэрэгт дэвшүүлнэ.", "After finding $\\sqrt{r}$, square it only once."))],
             (f"$\\left(\\sqrt{{r}}\\right)^3 = {T}$, $\\sqrt{{r}} = {c}$, $r = {c}^2 = {r}$.",) * 2,
             ("$r^{\\frac{3}{2}} = \\left(\\sqrt{r}\\right)^3$ гэж бичээрэй.", "Write $r^{\\frac{3}{2}} = \\left(\\sqrt{r}\\right)^3$."), [f"Eq(Integer({r})**Rational(3,2), {T})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 3, ("Язгуурт тэгшитгэл", "Radical equations"),
          ("Язгуурыг тусгаарлаад квадрат зэрэгт дэвшүүлнэ. Гарсан тоо бүрийг анхны тэгшитгэлд шалгана.", "Get the root alone, then square. Check every value in the original equation."),
          ("Язгуурт тэгшитгэл бодож, гадны шийдийг хасах.", "Solve radical equations and reject extraneous solutions."),
          ("Тусгаарлах, квадрат зэрэгт дэвшүүлэх, бодох, шалгах.", "Isolate, square, solve, check."))
SOLVE = lambda e: (f"Тэгшитгэлийг бодоорой: ${e}$", f"Solve the equation: ${e}$")
ALL = lambda e: (f"Тэгшитгэлийг бодож, бүх шийдийг бичээрэй: ${e}$", f"Solve the equation and write all its solutions: ${e}$")


@F_.kind("direct", 1, [(3, -5, 4), (2, 7, 5), (5, 1, 6)])
def _(a, b, c):
    v = Q(c * c - b, a)
    return P(*SOLVE(f"\\sqrt{{{lin(a, b)}}} = {c}"),
             xs(v), [(xs(Q(c - b, a)), "ra-not-squared"), (xs(Q(2 * c - b, a)), "ra-slip", (f"${c}^2$ нь ${2 * c}$ биш.", f"${c}^2$ is not ${2 * c}$.")), (xs(c * c - b), "ra-halfway", ("$x$-ийн коэффициентод хуваагаагүй байна.", "You still have to divide by the coefficient of $x$."))],
             (f"${lin(a, b)} = {c * c}$, ${a}x = {c * c - b}$, $x = {v}$.",) * 2,
             ("Хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Square both sides."), [solved(f"\\sqrt{{{lin(a, b)}}}", str(c), v)])


@F_.kind("direct", 2, [(2, 1, 3, 11), (3, -2, -4, 5), (5, 3, -7, 3)])
def _(k, a, n, p):
    s = (p - n) // k
    v = s * s - a
    e = f"{k}\\sqrt{{{lin(1, a)}}} {'+' if n > 0 else '-'} {abs(n)} = {p}"
    return P(*SOLVE(e),
             xs(v), [(xs(s - a), "ra-not-squared"), (xs((p - n) ** 2 - a), "ra-slip", (f"Квадрат зэрэгт дэвшүүлэхээс өмнө {W(k, 'dat')} хуваагаарай.", f"Divide by ${k}$ before squaring.")), (xs(s * s + a), "ra-sign")],
             (f"${k}\\sqrt{{{lin(1, a)}}} = {p - n}$, $\\sqrt{{{lin(1, a)}}} = {s}$, ${lin(1, a)} = {s * s}$, $x = {v}$.",) * 2,
             ("Эхлээд язгуурыг тусгаарлаарай.", "First get the root alone."), [solved(e.split(" = ")[0], str(p), v)])


@F_.kind("direct", 3, [("x + 7", "x - 5", "x^2 - 11x + 18 = 0", 9, 2), ("2x + 15", "x", "x^2 - 2x - 15 = 0", 5, -3), ("x + 5", "x - 1", "x^2 - 3x - 4 = 0", 4, -1)])
def _(a, b, q, v, w):
    e = f"\\sqrt{{{a}}} = {b}"
    val = w + {"x - 5": -5, "x": 0, "x - 1": -1}[b]
    return P(*ALL(e),
             xs(v), [(xs(v, w), "ra-extraneous", (f"$x = {w}$ нь гадны шийд. Энэ үед баруун тал сөрөг.", f"$x = {w}$ is extraneous. It makes the right side negative.")), (xs(w), "ra-extraneous"), (xs(-v, -w), "ra-sign", ("Анхны тэгшитгэлд тавьж шалгаарай.", "Check in the original equation."))],
             (f"Квадрат зэрэгт дэвшүүлбэл ${q}$, эндээс $x = {v}$ эсвэл $x = {w}$. $x = {w}$ үед баруун тал ${val}$ болно, харин язгуур сөрөг байж чадахгүй. Шийд нь $x = {v}$.", f"Squaring gives ${q}$, so $x = {v}$ or $x = {w}$. When $x = {w}$ the right side is ${val}$, but a root cannot be negative. The solution is $x = {v}$."),
             ("Гарсан хоёр тоог анхны тэгшитгэлд шалгаарай.", "Check both numbers in the original equation."), [solved(f"\\sqrt{{{a}}}", b, v), solved(q.split(" = ")[0], "0", v, w)])


@F_.kind("direct", 3, [(5, -6, 2, 3), (7, -12, 3, 4), (6, -5, 1, 5)])
def _(a, b, u, v):
    e = f"\\sqrt{{{lin(a, b)}}} = x"
    q = f"x^2 - {a}x + {-b} = 0"
    return P(*ALL(e),
             xs(u, v), [(xs(v), "ra-missed"), (xs(u), "ra-missed"), (xs(-v, -u), "ra-sign", ("Баруун тал сөрөг байж болохгүй.", "The right side cannot be negative."))],
             (f"${q}$, $x = {u}$ эсвэл $x = {v}$. Шалгавал $\\sqrt{{{u * u}}} = {u}$, $\\sqrt{{{v * v}}} = {v}$. Хоёулаа шийд.", f"${q}$, so $x = {u}$ or $x = {v}$. Check: $\\sqrt{{{u * u}}} = {u}$ and $\\sqrt{{{v * v}}} = {v}$. Both are solutions."),
             ("Квадрат тэгшитгэл гарна. Хоёр шийдийг хоёуланг нь шалгаарай.", "You get a quadratic equation. Check both of its solutions."), [solved(f"\\sqrt{{{lin(a, b)}}}", "x", u, v)])


@F_.kind("direct", 2, [("x - 5", -2, -3, "x - 5 = -8", (9, 13, 3)), ("2x + 1", -3, -14, "2x + 1 = -27", (4, 13, -2)), ("4 - x", -1, 5, "4 - x = -1", (3, -5, 7))])
def _(a, c, v, s, w):
    fb = ("Куб зэрэгт дэвшүүлэхэд тэмдэг хадгалагдана.", "Cubing keeps the sign.")
    first = ("ra-index", ("Квадрат биш, куб зэрэгт дэвшүүлнэ.", "Cube both sides, do not square them."))
    ws = [(xs(w[0]), *first), (xs(w[1]), "ra-sign", fb), (xs(w[2]), "ra-not-squared", ("Нөгөө талыг куб зэрэгт дэвшүүлээгүй байна.", "The other side was not cubed."))]
    if c == -1:
        ws = [(xs(3), "ra-sign", fb), (xs(-5), "ra-sign", ("$x$-ийн өмнөх хасах тэмдгийг анхаараарай.", "Watch the minus in front of $x$.")), (xs(7), "ra-slip", ("$-1$ тооны куб нь $-3$ биш.", "The cube of $-1$ is not $-3$."))]
    return P(*SOLVE(f"\\sqrt[3]{{{a}}} = {c}"),
             xs(v), ws,
             (f"${s}$, $x = {v}$. Куб язгуур сөрөг утгатай байж болно.", f"${s}$, $x = {v}$. A cube root can be negative."),
             ("Хоёр талыг куб зэрэгт дэвшүүлээрэй.", "Cube both sides."), [solved(a, str(c ** 3), v)] if c == -1 else [solved(a, str(c ** 3), v), solved(a, str(c * c), w[0]), solved(a, str(-c ** 3), w[1]), solved(a, str(c), w[2])])


@F_.kind("figure", 3, [("x + 4", (1, 4), 2, 0, 5, 3), ("x + 1", (1, 1), 1, 0, 3, 2), ("2x + 3", (2, 3), 0, -1, 3, 3)])
def _(a, k, h, w, v, y):
    r = lin(1, -h)
    e = f"\\sqrt{{{a}}} = {r}"
    lo = -Q(k[1], k[0])
    f = lambda t: None if t < lo else (k[0] * t + k[1]) ** .5
    start = [(float(lo) + (6 - float(lo)) * (i / 60) ** 2, ((6 - float(lo)) * k[0]) ** .5 * i / 60) for i in range(61)]
    return P(f"${e}$ тэгшитгэлийн хоёр талыг квадрат зэрэгт дэвшүүлэхэд $x = {w}$, $x = {v}$ гарчээ. Зурагт $y = \\sqrt{{{a}}}$ ба $y = {r}$ графикийг зурсан. Анхны тэгшитгэлийн бүх шийдийг бичээрэй.", f"Squaring both sides of ${e}$ gives $x = {w}$ and $x = {v}$. The picture shows the graphs of $y = \\sqrt{{{a}}}$ and $y = {r}$. Write all solutions of the original equation.",
             xs(v), [(xs(w, v), "ra-extraneous", (f"$x = {w}$ үед графикууд огтлолцохгүй байна.", f"The graphs do not meet at $x = {w}$.")), (xs(w), "ra-extraneous", (f"$x = {w}$ үед графикууд огтлолцохгүй байна.", f"The graphs do not meet at $x = {w}$.")), (xs(v - 1), "ra-slip", ("Огтлолцлын цэгийн $x$-ийг дахин уншаарай.", "Read the $x$ of the meeting point again."))],
             (f"Графикууд зөвхөн $({v},\\ {y})$ цэгт огтлолцоно. $x = {w}$ нь гадны шийд.", f"The graphs meet only at $({v},\\ {y})$. So $x = {w}$ is extraneous."),
             ("Тэгшитгэлийн шийд нь хоёр графикийн огтлолцлын $x$.", "A solution is the $x$ of a point where the graphs meet."), [solved(f"\\sqrt{{{a}}}", r, v), solved(a, f"({r})^2", w, v)],
             fig=plane(x=(-5, 6), y=(-5, 5), paths=[start], lines=[(1, -h)]))


@F_.kind("explain", 4, [("\\sqrt{x - 3} + c = 2", "c \\le 2", "\\sqrt{x - 3} = 2 - c", ("c < 2", "c \\ge 2", "c \\ge 3"), "2"), ("c - \\sqrt{x} = 4", "c \\ge 4", "\\sqrt{x} = c - 4", ("c > 4", "c \\le 4", "c \\ge 0"), "4"), ("\\sqrt{x + 1} + 5 = c", "c \\ge 5", "\\sqrt{x + 1} = c - 5", ("c > 5", "c \\le 5", "c \\ge -1"), "5")])
def _(e, v, s, w, b):
    r = s.split(" = ")[1]
    return P(f"$c$-ийн ямар утгуудад ${e}$ тэгшитгэл шийдтэй байх вэ? Хариуг тэнцэтгэл бишээр бичээрэй.", f"For what values of $c$ does ${e}$ have a solution? Answer with an inequality.",
             m(v), [(m(w[0]), "ra-slip", (f"$c = {b}$ үед язгуур тэгтэй тэнцүү. Энэ үед ч шийд бий.", f"When $c = {b}$ the root is zero, and there is still a solution.")), (m(w[1]), "ra-sign", ("Тэмдгийн чиглэл буруу. Нэг утга тавьж шалгаарай.", "The direction is wrong. Test one value.")), (m(w[2]), "ra-slip", ("Энэ нь $x$-ийн нөхцөлөөс авсан тоо. $c$-ийн нөхцөлийг язгуурын утгаас олно.", "That number comes from the condition on $x$. The condition on $c$ comes from the value of the root."))],
             (f"${s}$. Квадрат язгуурын утга сөрөг биш, иймд ${r} \\ge 0$ буюу ${v}$.", f"${s}$. A square root is not negative, so ${r} \\ge 0$, that is, ${v}$."),
             ("Язгуурыг тусгаарлаад, баруун тал ямар утгатай байж болохыг бодоорой.", "Isolate the root and think about the values the other side can take."),
             [f"Eq(solveset({px(r)} >= 0, c, S.Reals), solveset({px(v.split(' ')[0])} {'<=' if 'le' in v else '>='} {b}, c, S.Reals))"])


@F_.kind("reverse", 3, [("+ 4", 4, "x - 2", -2, 6, 2), ("+ 1", 1, "x + 1", 1, 3, 5), ("- 5", -5, "x - 3", -3, 7, 3)])
def _(t, b, r, h, x0, k):
    e = f"\\sqrt{{kx {t}}} = {r}"
    y = x0 + h
    return P(f"$x = {x0}$ нь ${e}$ тэгшитгэлийн шийд. $k$ тоог олоорой.", f"$x = {x0}$ is a solution of ${e}$. Find the number $k$.",
             m(k), [(m(rat(Q(y - b, x0))), "ra-not-squared"), (m(y * y - b), "ra-halfway", (f"Энэ нь ${x0}k$ үржвэрийн утга.", f"That is the value of ${x0}k$.")), (m(rat(Q(y * y + b, x0))), "ra-sign")],
             (f"$\\sqrt{{{x0}k {t}}} = {y}$, ${x0}k {t} = {y * y}$, ${x0}k = {y * y - b}$, $k = {k}$.",) * 2,
             (f"$x$-ийн оронд {W(x0, 'acc')} тавиарай.", f"Put ${x0}$ in place of $x$."), [f"Eq(sqrt({k}*{x0} + {b}), {y})", f"Eq({y}, {x0} + {h})"])


@F_.kind("direct", 3, [("x - 1", 3, 2, 27, 9, 10, (4, 19, 730)), ("2x + 3", 3, 2, 125, 25, 11, (1, 61, 14)), ("x - 5", 3, 4, 8, 16, 21, (7, 13, 9))])
def _(a, p, q, c, s, v, w):
    b = f"({a})"
    e = pw(b, p, q)
    r = round(c ** (1 / p))
    g = {4: ("Куб язгуурыг авсан боловч дахин квадрат зэрэгт дэвшүүлээгүй байна.", "The cube root was taken but not squared."), 19: ("Илтгэгчийг үржүүлэгч гэж үзжээ.", "The exponent was treated as a factor."), 730: ("Куб язгуур аваагүй байна.", "The cube root was not taken."),
         1: ("Куб язгуурыг авсан боловч дахин квадрат зэрэгт дэвшүүлээгүй байна.", "The cube root was taken but not squared."), 61: ("$125$ тооноос язгуур аваагүй байна.", "No root of $125$ was taken."), 14: ("$3$ тоог хасах ёстой.", "The number $3$ has to be subtracted."),
         7: ("Куб язгуурыг авсан боловч дахин зэрэгт дэвшүүлээгүй байна.", "The cube root was taken but not raised to the power."), 13: ("$8$ тооноос язгуур аваагүй байна.", "No root of $8$ was taken."), 9: ("$2$ тоог квадрат биш, $4$ зэрэгт дэвшүүлнэ.", "Raise $2$ to the power $4$, do not square it.")}
    return P(*SOLVE(f"{e} = {c}"),
             xs(v), [(xs(t), "ra-slip", g[t]) for t in w],
             (f"${a} = {pw(c, q, p)} = {r}^{q} = {s}$, $x = {v}$.",) * 2,
             (f"Хоёр талыг ${F(q, p)}$ зэрэгт дэвшүүлээрэй.", f"Raise both sides to the power ${F(q, p)}$."), [f"Eq(Integer({s})**Rational({p},{q}), {c})", solved(a, str(s), v)])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Томьёо ба загвар", "Formulas and models"),
         ("Хариуг яг утгаар нь бичнэ. Язгуур гарвал ойролцоолохгүй.", "Give exact answers. Do not round a root."),
         ("Урт, хурд, хугацаа, хэмжээний өөрчлөлтийн бодлогод язгуур хэрэглэх.", "Use roots in problems about length, speed, time and scaling."),
         ("Томьёонд орлуулж, язгуурыг тусгаарлаж, квадрат зэрэгт дэвшүүлнэ.", "Substitute into the formula, isolate the root and square."))
ms = lambda v: (f"${rat(v)}$ м", f"${rat(v)}$ m")


@G.kind("modelling", 2, [(18, 27), (24, 48), (30, 75)])
def _(v, d):
    return P(f"Машин огцом тоормослоход замд $d$ м мөр үлджээ. Тоормослохын өмнөх хурд нь $v = \\sqrt{{12d}}$ м/с. Хурд ${v}$ м/с байсан бол мөр хэдэн метр вэ?", f"A braking car leaves a mark of $d$ m on the road. Its speed before braking was $v = \\sqrt{{12d}}$ m/s. How many metres long is the mark if the speed was ${v}$ m/s?",
             ms(d), [(ms(Q(v, 12)), "ra-not-squared"), (ms(v * v), "ra-halfway", ("Энэ нь $12d$-ийн утга.", "That is the value of $12d$.")), (ms(Q(2 * v, 12)), "ra-slip", (f"${v}^2$ нь ${2 * v}$ биш.", f"${v}^2$ is not ${2 * v}$."))],
             (f"${v} = \\sqrt{{12d}}$, ${v * v} = 12d$, $d = {d}$ м.", f"${v} = \\sqrt{{12d}}$, ${v * v} = 12d$, $d = {d}$ m."),
             ("Хурдыг орлуулаад хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Substitute the speed and square both sides."), [f"Eq(sqrt(12*{d}), {v})"])


@G.kind("explain", 3, [(3, 9), (4, 16), (10, 100)])
def _(k, n):
    x = lambda t: (f"${t}$ дахин", f"${t}$ times")
    return P(f"Чулуу $h$ метр өндрөөс $t = \\sqrt{{\\frac{{h}}{{5}}}}$ секундэд унадаг. Унах хугацааг ${k}$ дахин уртасгахын тулд өндрийг хэд дахин ихэсгэх вэ?", f"A stone falls from a height of $h$ metres in $t = \\sqrt{{\\frac{{h}}{{5}}}}$ seconds. By what factor must the height be multiplied to make the fall last ${k}$ times as long?",
             x(n), [(x(k), "ra-linear", ("Хугацаа өндөрт шууд пропорционал биш.", "The time is not proportional to the height.")), (x(2 * k), "ra-slip", ("Хоёр дахин авах биш, квадрат зэрэгт дэвшүүлнэ.", "Square the number, do not double it.")), (x(5 * n), "ra-slip", ("$5$ нь хоёр тохиолдолд адил. Харьцаанд орохгүй.", "The $5$ is the same in both cases, so it does not change the ratio."))],
             (f"$h = 5t^2$. $t$ нь ${k}$ дахин ихсэхэд $h$ нь ${k}^2 = {n}$ дахин ихэснэ.", f"$h = 5t^2$. When $t$ is ${k}$ times as large, $h$ is ${k}^2 = {n}$ times as large."),
             ("Томьёоноос $h$-ийг $t$-ээр илэрхийлээрэй.", "Write $h$ in terms of $t$."), [f"Eq(sqrt(Rational({n}*20, 5)), {k}*sqrt(Rational(20,5)))"])


@G.kind("figure", 3, [(1, 2, 3, 5), (2, 4, 6, 10), (1, 2, 4, 6)])
def _(a, b, c, t):
    h = lambda s: 5 * s * s
    T = table(["Өндөр, $h$ (м)", *[m(h(s)) for s in (a, b, c)], "$?$"], [["Хугацаа, $t$ (с)", *[m(s) for s in (a, b, c)], m(t)]])
    TE = table(["Height, $h$ (m)", *[m(h(s)) for s in (a, b, c)], "$?$"], [["Time, $t$ (s)", *[m(s) for s in (a, b, c)], m(t)]])
    lin_ = h(c) + (h(c) - h(b)) * Q(t - c, c - b)
    return P(f"Бөмбөг унах хугацаа $t = \\sqrt{{\\frac{{h}}{{k}}}}$ томьёогоор илэрхийлэгдэнэ. Хүснэгтээс $k$ тоог тодорхойлж, дутуу өндрийг олоорой.{T}", f"The time a ball takes to fall is $t = \\sqrt{{\\frac{{h}}{{k}}}}$. Use the table to work out $k$, then find the missing height.{TE}",
             ms(h(t)), [(ms(lin_), "ra-linear", ("Өндөр ижил зөрөөгөөр өсөхгүй байна.", "The height does not grow by equal steps.")), (ms(5 * t), "ra-not-squared"), (ms(h(b) + h(c)), "ra-linear", ("Хугацааг нэмэхэд өндөр нэмэгдэхгүй.", "Adding the times does not add the heights."))],
             (f"$h = kt^2$. ${h(a)} = k \\cdot {a}^2$ тул $k = 5$. $t = {t}$ үед $h = 5 \\cdot {t}^2 = {h(t)}$ м.", f"$h = kt^2$. From ${h(a)} = k \\cdot {a}^2$ we get $k = 5$. When $t = {t}$, $h = 5 \\cdot {t}^2 = {h(t)}$ m."),
             ("Томьёоны хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Square both sides of the formula."), [f"Eq(sqrt(Rational({h(s)}, 5)), {s})" for s in (a, b, c, t)])


@G.kind("figure", 2, [(6, 4), (6, 2), (4, 2)])
def _(a, b):
    L = lambda t: Q(t * t, 4)
    v = L(a) - L(b)
    lab = (("Урт, L (м)", "Хугацаа, T (с)"), ("Length, L (m)", "Time, T (s)"))
    pts = [(9 * (i / 60) ** 2, 6 * i / 60) for i in range(61)]
    figs = tuple(plane(x=(0, 9), y=(0, 6), paths=[pts], data=True, xStep=1, yStep=1, xLabel=l[0], yLabel=l[1]) for l in lab)
    return P(f"Савлуурын урт $L$ ба нэг савлах хугацаа $T$-ийн хамаарлыг графикт үзүүлэв. ${a}$ секундэд нэг савладаг савлуур ${b}$ секундэд нэг савладгаас хэдэн метрээр урт вэ?", f"The graph shows how the time $T$ of one swing depends on the length $L$ of a pendulum. How many metres longer is a pendulum with a swing of ${a}$ seconds than one with a swing of ${b}$ seconds?",
             ms(v), [(ms(a - b), "ra-linear", ("Энэ нь хугацааны зөрөө. Уртуудыг графикаас уншаарай.", "That is the difference of the times. Read the lengths from the graph.")), (ms(L(a)), "ra-halfway", ("Энэ нь зөвхөн урт савлуурын урт.", "That is only the length of the longer pendulum.")), (ms(L(a) + L(b)), "ra-sign", ("Уртуудыг нэмэх биш, хасна.", "Subtract the lengths, do not add them."))],
             (f"$T = {a}$ үед $L = {L(a)}$, $T = {b}$ үед $L = {L(b)}$. Зөрөө нь ${L(a)} - {L(b)} = {v}$ м.", f"When $T = {a}$, $L = {L(a)}$. When $T = {b}$, $L = {L(b)}$. The difference is ${L(a)} - {L(b)} = {v}$ m."),
             ("Хугацааг босоо тэнхлэгээс олоод, уртыг доороос нь уншаарай.", "Find the time on the vertical axis and read the length below."), [f"Eq(2*sqrt({L(a)}) - 2*sqrt({L(b)}), {a - b})", f"Eq({L(a)} - {L(b)}, {v})"], fig=figs)


@G.kind("reverse", 3, [(3, Q(9, 4)), (5, Q(25, 4)), (7, Q(49, 4))])
def _(t, L):
    return P(f"Савлуурын нэг савлах хугацаа $T = 2\\sqrt{{L}}$ секунд, $L$ нь урт (м). Нэг савлалт яг ${t}$ секунд байх савлуурын уртыг бутархайгаар бичээрэй.", f"One swing of a pendulum takes $T = 2\\sqrt{{L}}$ seconds, where $L$ is its length in metres. Write as a fraction the length that gives a swing of exactly ${t}$ seconds.",
             ms(L), [(ms(Q(t, 2)), "ra-not-squared"), (ms(Q(t * t, 2)), "ra-slip", ("Язгуурын өмнөх $2$ ч мөн квадрат зэрэгт дэвшинэ.", "The $2$ in front of the root is squared too.")), (ms(4 * t * t), "ra-slip", ("Үржүүлэхийн оронд хуваах ёстой.", "Divide, do not multiply."))],
             (f"$\\sqrt{{L}} = {F(t, 2)}$, $L = \\left({F(t, 2)}\\right)^2 = {rat(L)}$ м.", f"$\\sqrt{{L}} = {F(t, 2)}$, $L = \\left({F(t, 2)}\\right)^2 = {rat(L)}$ m."),
             ("Эхлээд язгуурыг тусгаарлаарай.", "First isolate the root."), [f"Eq(2*sqrt({rq(L)}), {t})"])


@G.kind("figure", 4, [(72, 12), (48, 8), (120, 20)])
def _(s, q):
    a = rt(q)
    v = rt(q, q)
    return P(f"Кубын гадаргуугийн талбай ${s}$ см². Эзлэхүүнийг хамгийн энгийн язгуур хэлбэрээр олоорой.", f"The surface area of a cube is ${s}$ cm². Find its volume in simplest radical form.",
             (f"${v}$ см³", f"${v}$ cm³"), [((f"${a}$ см³", f"${a}$ cm³"), "ra-halfway", ("Энэ нь кубын ирмэгийн урт.", "That is the length of an edge.")), ((f"${q}$ см³", f"${q}$ cm³"), "ra-halfway", ("Энэ нь нэг талсын талбай.", "That is the area of one face.")), ((f"${rt(q, 2 * q)}$ см³", f"${rt(q, 2 * q)}$ cm³"), "ra-slip")],
             (f"Нэг талсын талбай ${s} \\div 6 = {q}$. Ирмэг нь ${R(q)} = {a}$. Эзлэхүүн нь ${q} \\cdot {a} = {v}$ см³.", f"One face has area ${s} \\div 6 = {q}$. The edge is ${R(q)} = {a}$. The volume is ${q} \\cdot {a} = {v}$ cm³."),
             ("Куб зургаан тэнцүү талстай.", "A cube has six equal faces."), [num(f"{R(q)}^3", v), f"Eq(6*{q}, {s})"], fig=cube_fig())


@G.kind("figure", 3, [30, 50, 20])
def _(a):
    v = f"{2 * a} - {rt(2, a)}"
    mm = lambda t: (f"${t}$ м", f"${t}$ m")
    return P(f"Квадрат талбайн тал ${a}$ м. $A$ булангаас $C$ булан руу тал дагаж биш, диагоналиар явбал зам хэдэн метрээр богиносох вэ? Яг утгаар нь бичээрэй.", f"A square field has side ${a}$ m. How many metres shorter is it to walk from corner $A$ to corner $C$ along the diagonal than along the sides? Give the exact value.",
             mm(v), [(mm(rt(2, a)), "ra-halfway", ("Энэ нь диагоналийн урт. Хоёр замын зөрөөг асууж байна.", "That is the diagonal. The question asks for the difference of the two paths.")), (mm(f"{4 * a} - {rt(2, a)}"), "ra-slip", ("Хоёр тал л дагаж явна, бүтэн тойрохгүй.", "The path goes along two sides, not all four.")), (mm(a), "ra-roots-added", ("Диагональ нь квадратын талаас урт.", "The diagonal is longer than a side."))],
             (f"Тал дагавал ${a} + {a} = {2 * a}$ м, диагональ нь $\\sqrt{{{a}^2 + {a}^2}} = {rt(2, a)}$ м. Зөрөө нь ${v}$ м.", f"Along the sides it is ${a} + {a} = {2 * a}$ m, and the diagonal is $\\sqrt{{{a}^2 + {a}^2}} = {rt(2, a)}$ m. The difference is ${v}$ m."),
             ("Диагоналийг Пифагорын теоремоор олоорой.", "Find the diagonal with the Pythagorean theorem."), [num(f"{a} + {a} - \\sqrt{{{a}^2 + {a}^2}}", v)],
             fig=geo_fig({"A": (0, 0), "B": (4, 0), "C": (4, 4), "D": (0, 4)}, [seg("A", "B", str(a)), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("A", "C", dashed=True)], show=("A", "C"), height=160))


@G.kind("figure", 3, [(8, 4), (6, 3), (10, 5)])
def _(a, h):
    v = rt(3, h * h)
    return P(f"Зөв гурвалжны тал ${a}$. Талбайг хамгийн энгийн язгуур хэлбэрээр олоорой.", f"An equilateral triangle has side ${a}$. Find its area in simplest radical form.",
             m(v), [(m(rt(3, h)), "ra-halfway", ("Энэ нь гурвалжны өндөр.", "That is the height of the triangle.")), (m(rt(3, 2 * h * h)), "ra-slip", ("Хоёрт хуваахаа мартжээ.", "The product still has to be halved.")), (m(Q(a * a, 2)), "ra-slip", ("Өндөр нь талтай тэнцүү биш.", "The height is not equal to the side."))],
             (f"Өндөр нь $\\sqrt{{{a}^2 - {h}^2}} = {rt(3, h)}$. Талбай нь $\\frac{{1}}{{2}} \\cdot {a} \\cdot {rt(3, h)} = {v}$.", f"The height is $\\sqrt{{{a}^2 - {h}^2}} = {rt(3, h)}$. The area is $\\frac{{1}}{{2}} \\cdot {a} \\cdot {rt(3, h)} = {v}$."),
             ("Өндөр нь суурийг таллана.", "The height cuts the base in half."), [num(f"\\frac{{1}}{{2}} \\cdot {a} \\cdot \\sqrt{{{a}^2 - {h}^2}}", v)],
             fig=geo_fig({"a": (0, 0), "b": (4, 0), "c": (2, 3.464), "h": (2, 0)}, [seg("a", "b"), seg("b", "c", str(a)), seg("c", "a", str(a)), seg("c", "h", dashed=True), ang("h", "b", "c", right=True)], height=160))


@G.kind("figure", 4, [(4, 5, 7), (5, 6, 7), (3, 5, 6)])
def _(a, b, c):
    s = (a + b + c) // 2
    n = s * (s - a) * (s - b) * (s - c)
    v = rt(n)
    k, r = sp.sqrt(n).as_coeff_Mul()
    x = (a * a + c * c - b * b) / (2 * c)
    y = (a * a - x * x) ** .5
    return P(f"Гурвалжны талбайг $S = \\sqrt{{p(p - a)(p - b)(p - c)}}$ томьёогоор олж болно. $p$ нь периметрийн хагас. Талууд нь ${a}$, ${b}$, ${c}$ байх гурвалжны талбайг олоорой.", f"The area of a triangle is $S = \\sqrt{{p(p - a)(p - b)(p - c)}}$, where $p$ is half of the perimeter. Find the area of the triangle with sides ${a}$, ${b}$, ${c}$.",
             m(v), [(m(n), "ra-root-lost", ("Язгуур аваагүй байна.", "The root was not taken.")), (m(rt(r.base, k * k)), "ra-square-out"), (m(rat(Q(a * b, 2))), "ra-slip", ("Энэ гурвалжин тэгш өнцөгт биш.", "This is not a right triangle."))],
             (f"$p = {F(f'{a} + {b} + {c}', 2)} = {s}$. $S = \\sqrt{{{s} \\cdot {s - a} \\cdot {s - b} \\cdot {s - c}}} = {R(n)} = {v}$.",) * 2,
             ("Эхлээд $p$-г олоорой.", "Find $p$ first."), [num(f"\\sqrt{{{s} \\cdot {s - a} \\cdot {s - b} \\cdot {s - c}}}", v), f"Eq(2*{s}, {a}+{b}+{c})"],
             fig=geo_fig({"a": (0, 0), "b": (c, 0), "c": (x, y)}, [seg("a", "b", str(c)), seg("b", "c", str(b)), seg("c", "a", str(a))], height=140))


@G.kind("modelling", 5, [(8, 27, 20, 45, 2, 3), (27, 64, 45, 80, 3, 4), (8, 125, 12, 75, 2, 5)])
def _(V, U, g, v, a, b):
    gr = lambda t: (f"${rat(t)}$ г", f"${rat(t)}$ g")
    e = f"\\left({F(U, V)}\\right)"
    return P(f"Хоёр төсөөтэй сав ${V}$ л ба ${U}$ л багтаамжтай. Гадаргууг ижил зузаантай будахад бага саванд ${g}$ г будаг орсон. Их саванд хэдэн грамм будаг орох вэ?", f"Two similar containers hold ${V}$ L and ${U}$ L. Painting the surface of the smaller one takes ${g}$ g of paint. How many grams does the larger one need for the same thickness?",
             gr(v), [(gr(Q(g * U, V)), "ra-linear", ("Энэ нь эзлэхүүний харьцаа. Будаг гадаргууд ордог.", "That is the ratio of the volumes. Paint covers the surface.")), (gr(Q(g * b, a)), "ra-power-lost", ("Энэ нь уртын харьцаа. Талбайн харьцаа түүний квадрат.", "That is the ratio of the lengths. The ratio of the areas is its square.")), (gr(Q(g * a * a, b * b)), "ra-slip", ("Их саванд бага савнаас илүү будаг орох ёстой.", "The larger container needs more paint than the smaller one."))],
             (f"Уртын харьцаа ${e}^{{{F(1, 3)}}} = {F(b, a)}$, талбайн харьцаа $\\left({F(b, a)}\\right)^2 = {F(b * b, a * a)}$. Будаг ${g} \\cdot {F(b * b, a * a)} = {v}$ г.", f"The ratio of lengths is ${e}^{{{F(1, 3)}}} = {F(b, a)}$ and the ratio of areas is $\\left({F(b, a)}\\right)^2 = {F(b * b, a * a)}$. The paint is ${g} \\cdot {F(b * b, a * a)} = {v}$ g."),
             ("Багтаамжийн харьцаанаас уртын харьцааг, дараа нь талбайн харьцааг олоорой.", "From the ratio of the volumes find the ratio of the lengths, then of the areas."), [f"Eq({g}*Rational({U},{V})**Rational(2,3), {v})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолтыг шалгаарай. Алдаа байвал засаж, асуултад хариулаарай.", "Check the work. If there is a mistake, correct it, and answer the question."),
         ("Язгуур, рационал илтгэгчийн түгээмэл алдааг илрүүлж засах.", "Find and correct common mistakes with roots and exponents."),
         ("Алхам бүрийг квадрат зэрэгт дэвшүүлэх эсвэл тоо орлуулах замаар шалгана.", "Check each step by squaring or by putting in a number."))


@H.kind("find-the-mistake", 2, [(200, 4, 50, 2, 5, 2), (96, 4, 24, 2, 2, 6), (180, 9, 20, 3, 2, 5)])
def _(n, s, r, k, j, t):
    v = rt(n)
    return P(f"Ану ${R(n)} = \\sqrt{{{s} \\cdot {r}}} = {k}{R(r)}$ гэж бичээд, энэ бол хамгийн энгийн хэлбэр гэжээ. Гэвч хялбарчлал дуусаагүй байна. Төгсгөөрэй.", f"Anu wrote ${R(n)} = \\sqrt{{{s} \\cdot {r}}} = {k}{R(r)}$ and called it the simplest form. But the work is not finished. Finish it.",
             m(v), [(m(rt(t, k + j)), "ra-slip", ("Гадна гарсан тоонуудыг үржүүлнэ.", "Multiply the numbers that come out of the root.")) if k + j != k * j else (m(k * j * t), "ra-root-lost"), (m(rt(t, j)), "ra-top-lost", (f"Өмнө гарсан ${k}$ тоог орхижээ.", f"The ${k}$ that was already outside was left out.")), (m(rt(t, k * j * j)), "ra-square-out")],
             (f"${R(r)} = {rt(r)}$, иймд ${k}{R(r)} = {k} \\cdot {rt(r)} = {v}$.", f"${R(r)} = {rt(r)}$, so ${k}{R(r)} = {k} \\cdot {rt(r)} = {v}$."),
             (f"${r}$ тоо өөр гүйцэд квадратад хуваагдах уу?", f"Is ${r}$ divisible by another perfect square?"), [num(R(n), v), num(f"{k}{R(r)}", v)])


@H.kind("find-the-mistake", 3, [3, 4, 5])
def _(a):
    e = f"\\sqrt{{x^2 + {a * a}}} = x + {a}"
    return P(f"Болд ${e}$ гэж хялбарчилжээ. Энэ ерөнхийдөө буруу. Гэвч $x$-ийн нэг утгад тэнцэнэ. Тэр утгыг олоорой.", f"Bold simplified ${e}$. In general this is wrong, but it holds for one value of $x$. Find that value.",
             xs(0), [(xs(a), "ra-middle", ("Энэ утгыг хоёр талд тавьж шалгаарай.", "Put this value into both sides.")), (xs(-a), "ra-sign", ("Энэ үед баруун тал тэг, зүүн тал эерэг.", "Here the right side is zero and the left side is positive.")), (xs(1), "ra-slip", (f"$\\sqrt{{{1 + a * a}}}$ нь ${1 + a}$ биш.", f"$\\sqrt{{{1 + a * a}}}$ is not ${1 + a}$."))],
             (f"Квадрат зэрэгт дэвшүүлбэл $x^2 + {a * a} = x^2 + {2 * a}x + {a * a}$, ${2 * a}x = 0$, $x = 0$. Бусад утгад дунд гишүүн ${2 * a}x$ дутуу.", f"Squaring gives $x^2 + {a * a} = x^2 + {2 * a}x + {a * a}$, ${2 * a}x = 0$, $x = 0$. For other values the middle term ${2 * a}x$ is missing."),
             ("Хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Square both sides."), [solved(f"\\sqrt{{x^2 + {a * a}}}", f"x + {a}", 0)])


@H.kind("find-the-mistake", 3, [(4, 3), (5, 2), (2, 7)])
def _(k, n):
    c = F(rt(n, k), n)
    x = lambda t: (f"${t}$ дахин", f"${t}$ times")
    return P(f"Цэцэг ${F(k, R(n))}$ бутархайн хуваарийг л ${R(n)}$ тоогоор үржүүлээд ${F(k, n)}$ гэж бичжээ. Зөв хариу үүнээс хэд дахин их вэ?", f"Tsetseg multiplied only the denominator of ${F(k, R(n))}$ by ${R(n)}$ and wrote ${F(k, n)}$. How many times as large is the correct value?",
             x(R(n)), [(x(n), "ra-root-lost", (f"Хүртвэрийг ${n}$ биш, ${R(n)}$ тоогоор үржүүлэх ёстой байсан.", f"The numerator should have been multiplied by ${R(n)}$, not by ${n}$.")), (x(rt(n, k)), "ra-slip", ("Энэ нь зөв бутархайн хүртвэр. Хоёр утгыг хооронд нь хуваагаарай.", "That is the numerator of the correct fraction. Divide the two values.")), (x(F(R(n), n)), "ra-slip", ("Хуваалтыг эсрэгээр хийжээ. Зөв хариу нь их.", "The division was done the other way round. The correct value is greater."))],
             (f"Зөв хариу ${F(k, R(n))} = {c}$. ${c} \\div {F(k, n)} = {R(n)}$.", f"The correct value is ${F(k, R(n))} = {c}$. ${c} \\div {F(k, n)} = {R(n)}$."),
             ("Зөв утгыг Цэцэгийн хариунд хуваагаарай.", "Divide the correct value by Tsetseg's answer."), [num(f"{F(k, R(n))} \\cdot \\frac{{{n}}}{{{k}}}", R(n))])


@H.kind("find-the-mistake", 4, [(6, 2, "8 - 4\\sqrt{3}", 4), (5, 3, "8 - 2\\sqrt{15}", 2), (10, 2, "12 - 4\\sqrt{5}", 8)])
def _(a, b, bad, d):
    e = F(1, f"{R(a)} - {R(b)}")
    v = F(f"{R(a)} + {R(b)}", d)
    return P(f"Тэмүүлэн ${e}$ бутархайн хүртвэр, хуваарийг ${R(a)} - {R(b)}$ тоогоор үржүүлэхэд хуваарьт ${bad}$ гарч, язгуур арилсангүй. Хуваарийг зөв аргаар иррационалаас чөлөөлөөрэй.", f"Temuulen multiplied the top and bottom of ${e}$ by ${R(a)} - {R(b)}$. The denominator became ${bad}$, so the root is still there. Rationalise the denominator correctly.",
             m(v), [(m(F(f"{R(a)} - {R(b)}", d)), "ra-sign", ("Хүртвэрийг ч хосмогоор үржүүлнэ.", "The numerator is multiplied by the conjugate too.")), (m(F(f"{R(a)} + {R(b)}", a + b)), "ra-sign", ("Хуваарьт квадратуудын ялгавар гарна, нийлбэр биш.", "The denominator is the difference of the squares, not the sum.")), (m(f"{R(a)} + {R(b)}"), "ra-top-only", ("Хуваарийг орхижээ.", "The denominator was left out."))],
             (f"Хосмог нь ${R(a)} + {R(b)}$. Хуваарь нь ${a} - {b} = {d}$, иймд ${e} = {v}$.", f"The conjugate is ${R(a)} + {R(b)}$. The denominator is ${a} - {b} = {d}$, so ${e} = {v}$."),
             ("Дундах тэмдгийг солиод үржүүлээрэй.", "Change the sign in the middle and multiply."), [num(e, v), num(f"({R(a)} - {R(b)})^2", bad)])


@H.kind("find-the-mistake", 3, [(25, 1, 2, 5), (16, 3, 4, 2), (27, 2, 3, 3)])
def _(b, p, q, r):
    e = f"{b}^{{-{F(p, q)}}}"
    n = r ** p
    return P(f"Батаа ${e} = -{n}$ гэж бичжээ. Энэ буруу. Зөв утгыг бичээрэй.", f"Bataa wrote ${e} = -{n}$. This is wrong. Write the correct value.",
             m(F(1, n)), [(m(n), "ra-neg-lost"), (m("-" + F(1, n)), "ra-neg-exp"), (m("-" + rat(Q(b * p, q))), "ra-times-exp")],
             (f"${e} = {F(1, pw(b, p, q))} = {F(1, n)}$. Сөрөг илтгэгч урвууг заана.", f"${e} = {F(1, pw(b, p, q))} = {F(1, n)}$. A negative exponent means the reciprocal."),
             ("Сөрөг илтгэгч юуг заадгийг санаарай.", "Remember what a negative exponent means."), [f"Eq(Integer({b})**Rational(-{p},{q}), Rational(1,{n}))"])


@H.kind("find-the-mistake", 3, [(3, 5), (2, 7), (1, 4)])
def _(a, c):
    v, w = (c - a) ** 2, c * c - a * a
    e = f"\\sqrt{{x}} + {a} = {c}"
    return P(f"Сараа ${e}$ тэгшитгэлийг $x + {a * a} = {c * c}$ болгож, $x = {w}$ гэж бодсон нь буруу байв. Зөв шийдийг олоорой.", f"Saraa changed ${e}$ into $x + {a * a} = {c * c}$ and got $x = {w}$, which is wrong. Find the correct solution.",
             xs(v), [(xs(c - a), "ra-not-squared"), (xs((c + a) ** 2), "ra-sign", (f"${a}$ тоог нөгөө тал руу шилжүүлэхэд хасна.", f"The ${a}$ is subtracted when it moves to the other side.")), (xs(c * c), "ra-slip", (f"${a}$ тоог орхижээ.", f"The ${a}$ was left out."))],
             (f"Нийлбэрийг гишүүнчлэн квадрат зэрэгт дэвшүүлж болохгүй. Эхлээд $\\sqrt{{x}} = {c - a}$, дараа нь $x = {v}$.", f"A sum cannot be squared term by term. First $\\sqrt{{x}} = {c - a}$, then $x = {v}$."),
             ("Квадрат зэрэгт дэвшүүлэхийн өмнө язгуурыг тусгаарлаарай.", "Isolate the root before squaring."), [solved(f"\\sqrt{{x}} + {a}", str(c), v)])


@H.kind("find-the-mistake", 4, [
    (["\\sqrt{x + 6} = x", "x + 6 = x^2", "x^2 - x - 6 = 0", "(x - 3)(x + 2) = 0", "x = 3,\\ x = -2"], 5, "x = 3", ("$x = -2$ нь гадны шийд: $\\sqrt{4} = 2$, харин баруун тал $-2$.", "$x = -2$ is extraneous: $\\sqrt{4} = 2$, but the right side is $-2$.")),
    (["\\sqrt{2x + 1} + 3 = 8", "\\sqrt{2x + 1} = 5", "2x + 1 = 10", "2x = 9", "x = 4.5"], 3, "x = 12", ("$5^2 = 25$, иймд $2x + 1 = 25$.", "$5^2 = 25$, so $2x + 1 = 25$.")),
    (["\\sqrt{x + 9} = x - 3", "x + 9 = x^2 + 9", "x = x^2", "x(x - 1) = 0", "x = 0,\\ x = 1"], 2, "x = 7", ("$(x - 3)^2 = x^2 - 6x + 9$. Дунд гишүүнийг орхижээ.", "$(x - 3)^2 = x^2 - 6x + 9$. The middle term was left out."))])
def _(L, k, v, why):
    T = lambda h: table(h, [[m(i + 1), m(s)] for i, s in enumerate(L)])
    x0 = v.split(" = ")[1]
    o = [i for i in (2, 3, 4, 5) if i != k]
    ok = ("Энэ алхам өмнөхөөсөө зөв гарч байна.", "This step follows correctly from the one before it.")
    return P(f"Тэгшитгэлийн бодолтод нэг алхам буруу байна. Алдаа эхэлсэн алхмын дугаар ба зөв шийдийг бичээрэй.{T(['Алхам', 'Бодолт'])}", f"One step in this solution is wrong. Write the number of the step where the mistake starts and the correct solution.{T(['Step', 'Work'])}",
             (f"${k}$-р алхам, ${v}$", f"Step ${k}$, ${v}$"), [((f"${i}$-р алхам, ${v}$", f"The mistake is in step ${i}$, ${v}$"), "ra-slip", ok) for i in o],
             (f"{why[0]} Зөв шийд нь ${v}$.", f"{why[1]} The correct solution is ${v}$."),
             ("Мөр бүрийг өмнөх мөрөөс нь гаргаж шалгаарай.", "Check that each line follows from the line before."), [solved(*L[0].split(" = "), x0)])


@H.kind("compare", 3, [(8, 2, 4), (12, 3, 6), (18, 2, 6)])
def _(n, r, d):
    a, b = F(R(n), n), F(R(r), d)
    return P(f"${F(1, R(n))}$ бутархайн хуваарийг иррационалаас чөлөөлөхдөө Ану ${R(n)}$ тоогоор, Болд ${R(r)}$ тоогоор үржүүлжээ. Ану ${a}$, Болд ${b}$ гэж бичсэн. Хэн зөв бодсон бэ? Шалтгааныг бичээрэй.", f"To rationalise ${F(1, R(n))}$, Anu multiplied by ${R(n)}$ and Bold by ${R(r)}$. Anu wrote ${a}$ and Bold wrote ${b}$. Who is right? Say why.",
             (f"Хоёулаа зөв, учир нь ${a} = {b}$", f"Both are right, because ${a} = {b}$"), [(("Зөвхөн Ану зөв", "Only Anu is right"), "ra-slip", (f"${R(n)} \\cdot {R(r)} = {int(sp.sqrt(n * r))}$ нь бүхэл тоо, Болдын арга ч болно.", f"${R(n)} \\cdot {R(r)} = {int(sp.sqrt(n * r))}$ is an integer, so Bold's way works too.")), (("Зөвхөн Болд зөв", "Only Bold is right"), "ra-slip", ("Анугийн бутархайг цааш хялбарчилж болно, гэвч утга нь зөв.", "Anu's fraction can be simplified further, but its value is correct.")), (("Хэн нь ч зөв биш", "Neither of them is right"), "ra-slip", ("Хоёр бутархайн квадратыг олж анхны бутархайтай жишээрэй.", "Square both fractions and compare with the original."))],
             (f"${R(n)} = {rt(n)}$, иймд ${a} = {F(rt(n), n)} = {b}$. Болдын арга цөөн алхамтай.", f"${R(n)} = {rt(n)}$, so ${a} = {F(rt(n), n)} = {b}$. Bold's way takes fewer steps."),
             ("Анугийн хариуг хялбарчлаарай.", "Simplify Anu's answer."), [num(a, b), num(F(1, R(n)), b)])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Тооны машин хэрэглэхгүй. Богино санаа хайгаарай.", "No calculator. Look for a short idea."),
         ("Язгуур, зэргийн чанарыг шинэ нөхцөлд хэрэглэх.", "Use the properties of roots and powers in a new setting."),
         ("Квадрат зэрэгт дэвшүүлэх, хосмог, ижил илтгэгчүүд шилжүүлэх.", "Squaring, conjugates and a common exponent."))


@X.kind("reverse", 5, [(7, 4, 3, 2, 3), (11, 6, 2, 3, 2), (9, 4, 5, 2, 5)])
def _(n, k, r, a, b):
    e = f"\\sqrt{{{n} + {k}{R(r)}}}"
    f = lambda p, q: f"$a = {p},\\ b = {q}$"
    return P(f"${e} = a + \\sqrt{{b}}$ байх натурал тоо $a$, $b$-г олоорой.", f"Find the natural numbers $a$ and $b$ for which ${e} = a + \\sqrt{{b}}$.",
             f(a, b), [(f(a, b + 1), "ra-slip", ("Квадрат зэрэгт дэвшүүлж шалгаарай.", "Square to check.")), (f(n, k * k * r), "ra-roots-added", ("Нийлбэрийн язгуурыг гишүүнчлэн авч болохгүй.", "You cannot take the root of a sum term by term.")), (f(a + 1, b), "ra-slip", ("Квадрат зэрэгт дэвшүүлж шалгаарай.", "Square to check.")), (f(k, r), "ra-slip", (f"$2a$ нь {W(k, 'com')} тэнцүү, $a$ биш.", f"It is $2a$ that equals ${k}$, not $a$."))],
             (f"$\\left(a + \\sqrt{{b}}\\right)^2 = a^2 + b + 2a\\sqrt{{b}}$. $2a = {k}$, $b = {r}$ гэвэл $a = {a}$ ба $a^2 + b = {n}$, тохирч байна.", f"$\\left(a + \\sqrt{{b}}\\right)^2 = a^2 + b + 2a\\sqrt{{b}}$. If $2a = {k}$ and $b = {r}$, then $a = {a}$ and $a^2 + b = {n}$, as needed."),
             ("Хоёр талыг квадрат зэрэгт дэвшүүлээд, язгууртай, язгуургүй хэсгийг тус тусад нь жишээрэй.", "Square both sides and compare the parts with and without a root."), [num(e, f"{a} + {R(b)}")])


@X.kind("multi-step", 5, [24, 99, 48])
def _(n):
    s = int(sp.sqrt(n + 1))
    t = lambda a: F(1, f"{R(a) if a > 1 else 1} + {R(a + 1)}")
    e = f"{t(1)} + {t(2)} + {t(3)} + \\ldots + {t(n)}"
    return P(f"Нийлбэрийг олоорой: ${e}$", f"Find the sum: ${e}$",
             m(s - 1), [(m(s), "ra-slip", ("Эхний гишүүнээс гарах $-1$-ийг орхижээ.", "The $-1$ from the first term was left out.")), (m(F(1, s + 1)), "ra-roots-added", ("Дундах язгуурууд хуваарьт хоорондоо устахгүй.", "Roots in different denominators do not cancel.")), (m(s + 1), "ra-sign")],
             (f"${t(1)} = \\sqrt{{2}} - 1$, ${t(2)} = \\sqrt{{3}} - \\sqrt{{2}}$ гэх мэт. Дунд гишүүд устаж, $\\sqrt{{{n + 1}}} - 1 = {s - 1}$ үлдэнэ.", f"${t(1)} = \\sqrt{{2}} - 1$, ${t(2)} = \\sqrt{{3}} - \\sqrt{{2}}$ and so on. The middle terms cancel and $\\sqrt{{{n + 1}}} - 1 = {s - 1}$ is left."),
             ("Бутархай бүрийн хуваарийг иррационалаас чөлөөлөөрэй.", "Rationalise the denominator of each fraction."), [f"Eq(sqrt({n + 1}) - 1, {s - 1})", num(t(3), f"{R(4)} - {R(3)}")])


@X.kind("reverse", 5, [(6, 3), (12, 4), (20, 5)])
def _(n, v):
    e = f"\\sqrt{{{n} + \\sqrt{{{n} + \\sqrt{{{n} + \\ldots}}}}}}"
    return P(f"$x = {e}$ гэж язгуур төгсгөлгүй үргэлжилнэ. $x$ нь тодорхой тоо гэж үзээд утгыг олоорой.", f"Let $x = {e}$, where the roots go on for ever. Assume that $x$ is a definite number and find it.",
             m(v), [(m(1 - v), "ra-extraneous", ("Язгуурын утга сөрөг байж болохгүй.", "A root cannot be negative.")), (m(n), "ra-slip", (f"$x^2 = {n} + x$ тэгшитгэлд тавьж шалгаарай.", f"Check it in $x^2 = {n} + x$.")), (m(R(n)), "ra-halfway", ("Зөвхөн эхний язгуурыг авчээ. Үргэлжлэлийг тооцоогүй байна.", "Only the first root was used. The rest was ignored."))],
             (f"Гадна язгуур доторх үргэлжлэл нь дахин $x$ болно: $x = \\sqrt{{{n} + x}}$. $x^2 - x - {n} = 0$, $x = {v}$ эсвэл $x = {1 - v}$. $x > 0$ тул $x = {v}$.", f"What is under the outer root repeats $x$: $x = \\sqrt{{{n} + x}}$. $x^2 - x - {n} = 0$, $x = {v}$ or $x = {1 - v}$. Since $x > 0$, $x = {v}$."),
             (f"Гадна язгуур дотор эхний {W(n, 'abl')} хойших хэсэг юутай тэнцүү вэ?", f"What does the part after the first ${n}$ equal?"), [solved("x", f"\\sqrt{{{n} + x}}", v)])


@X.kind("compare", 5, [((7, 6, 7), (2, 2, 8), (3, 3, 9)), ((26, 6, 26), (5, 3, 25), (3, 2, 27)), ((11, 3, 121), (123, 6, 123), (5, 2, 125))])
def _(*u):
    u = sorted(u, key=lambda t: t[2])
    t = [R(a, q) for a, q, _ in u]
    return P(f"Тооны машингүйгээр ${t[2]}$, ${t[0]}$, ${t[1]}$ тоог багаас нь их рүү нь эрэмбэлж, $<$ тэмдэгтэй гинж болгож бичээрэй.", f"Without a calculator, order ${t[2]}$, ${t[0]}$, ${t[1]}$ from least to greatest. Write a chain with $<$.",
             chain(*t), [(w[0], "ra-order", ("Тоо бүрийг $6$ зэрэгт дэвшүүлж жишээрэй.", "Raise each number to the power $6$ and compare.")) for w in swaps(t)],
             (f"Тоо бүрийг $6$ зэрэгт дэвшүүлбэл ${u[0][2]}$, ${u[1][2]}$, ${u[2][2]}$ гарна. Иймд ${' < '.join(t)}$.", f"Raised to the power $6$, they give ${u[0][2]}$, ${u[1][2]}$, ${u[2][2]}$ in this order. So ${' < '.join(t)}$."),
             ("Бүх язгуурыг арилгах нэг зэргийг олоорой.", "Find one power that removes every root."), [*rising(t), *[f"Eq(Integer({a})**Rational(6,{q}), {s})" for a, q, s in u]])


PARTS = [A, B, C, D, E_, F_, G, H, X]
