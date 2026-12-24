# -*- coding: utf-8 -*-
"""Grade 11 · Complex numbers.

Skill: work with i and a + bi as with ordinary algebra, use the conjugate for
moduli and division, solve every real quadratic, and see each number as a point
that addition moves and multiplication by i turns.
What goes wrong: sqrt(-4)sqrt(-9) taken for +6; i^2 left as +1; the middle terms
of a product lost; "-7i" named as the imaginary part; top and bottom both
conjugated; "no solution" for a negative discriminant; only the real part
divided by 2a.
Can do it: divide, solve and build quadratics with complex roots, and explain a
product with i as a quarter turn. No polar form and no roots of unity: Grade 12.
"""
import sympy as sp

from bank_kit import WHY, P, Part, Q, R, W, curve, plane, rat, sg, table
from mn_numerals import suffix  # bank_kit puts scripts/i18n on the path

UNIT, PREFIX = "complex-numbers", "g11-cx"
TITLE = ("Комплекс тоо", "Complex Numbers")
BLURB = ("Хуурмаг нэгж $i$ ба түүний зэрэг, $a + bi$ тоон дээрх үйлдэл, хосмог ба модул, хуваах, комплекс язгууртай квадрат тэгшитгэл, комплекс хавтгай.",
         "The imaginary unit $i$ and its powers, arithmetic with $a + bi$, conjugate and modulus, division, quadratics with complex roots, and the complex plane.")
MASTERY = {
    "skill": ("Комплекс тоог нэмж, хасаж, үржүүлж, хувааж, квадрат тэгшитгэлийн комплекс язгуурыг олж, тоо бүрийг комплекс хавтгайн цэг гэж ойлгоно.",
              "Add, subtract, multiply and divide complex numbers, find the complex roots of quadratics, and see each number as a point of the complex plane."),
    "mistakes": [
        ("$i^2$-ийг $-1$ биш $1$ гэж авах.", "Taking $i^2$ as $1$, not $-1$."),
        ("Сөрөг тоонуудын язгуурыг $i$ гаргахаас өмнө нэг язгуур дор үржүүлэх.", "Multiplying roots of negative numbers under one root before taking out $i$."),
        ("$3 - 7i$ тооны хуурмаг хэсгийг $-7$ биш $-7i$ гэж нэрлэх.", "Calling $-7i$, not $-7$, the imaginary part of $3 - 7i$."),
        ("Хуваахдаа хүртвэрийг ч хосмогоор нь солих.", "Replacing the numerator by its conjugate too when dividing."),
        ("$D < 0$ үед тэгшитгэл огт шийдгүй гэж үзэх.", "Saying that an equation with $D < 0$ has no solutions at all."),
    ],
    "canDo": ("Комплекс тоог хувааж, комплекс язгуураар нь квадрат тэгшитгэл байгуулж, $i$-ээр үржүүлэх нь дөрөвний нэг эргэлт гэдгийг хэрэглэнэ.",
              "Divide complex numbers, build a quadratic from its complex roots, and use multiplication by $i$ as a quarter turn."),
}
WHY.update({
    "i2-plus": ("$i^2 = 1$ гэж авчээ. $i^2 = -1$.", "$i^2$ was taken as $1$. It is $-1$."),
    "lost-i": ("$i$-г орхижээ.", "The $i$ was left out."),
    "middle": ("Дунд гишүүдийг орхижээ. Хаалт бүрийн гишүүн бүрийг хооронд нь үржүүлнэ.", "The middle terms are missing. Every term of one bracket multiplies every term of the other."),
    "minus-both": ("Хасах тэмдэг хаалтын хоёр гишүүнд хоёуланд нь үйлчилнэ.", "The minus sign acts on both terms of the bracket."),
    "conj": ("Хуурмаг хэсгийн тэмдэг эсрэг байна.", "The sign of the imaginary part is wrong."),
    "not-divided": ("Хуваах алхмыг орхижээ.", "The division was left out."),
    "not-rooted": ("Язгуур авахаа мартжээ.", "The square root was forgotten."),
    "both-conj": ("Хүртвэрийг хосмогоор нь солихгүй. Хүртвэр, хуваарийг хоёуланг нь хуваарийн хосмогоор үржүүлнэ.", "The numerator is not replaced by its conjugate. Top and bottom are both multiplied by the conjugate of the denominator."),
    "sign": ("Тэмдэг буруу байна.", "The sign is wrong."),
    "swap": ("Бодит ба хуурмаг хэсгийн байрыг сольжээ.", "The real and imaginary parts are swapped."),
    "test-it": ("Орлуулж шалгаарай. Тэнцэхгүй байна.", "Substitute it and check. It does not fit."),
    "real-roots": ("$D < 0$ үед язгуур нь бодит тоо биш. $i$-г орхижээ.", "When $D < 0$ the roots are not real. The $i$ is missing."),
    "cycle": ("Илтгэгчийг $4$-т хуваасан үлдэгдлийг дахин олоорой.", "Find again the remainder when the exponent is divided by $4$."),
})


# --- helpers ----------------------------------------------------------------
def co(a, b):
    """a + bi as a textbook prints it, without dollars."""
    a, b = Q(a), Q(b)
    t = "" if b == 0 else "i" if abs(b) == 1 else rat(abs(b)) + "i"
    if b == 0:
        return rat(a)
    if a == 0:
        return ("-" if b < 0 else "") + t
    return f"{rat(a)} {'-' if b < 0 else '+'} {t}"


def C(z):
    return f"${co(*z)}$"


def pm(a, b, x="x"):
    """x = a ± bi."""
    a, b = Q(a), abs(Q(b))
    t = "i" if b == 1 else rat(b) + "i"
    return f"{x} = " + (f"{rat(a)} " if a else "") + f"\\pm {t}"


def mul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def div(z, w):
    n = w[0] ** 2 + w[1] ** 2
    a, b = mul(z, (w[0], -w[1]))
    return (Q(a, n), Q(b, n))


def ex(z):
    """The number as a sympy string."""
    return f"({sp.sstr(Q(z[0]))} + ({sp.sstr(Q(z[1]))})*I)"


def eq(a, b):
    return f"Eq(expand({a}), expand({b}))"


def root(n):
    """sqrt(n) in simplest form."""
    return sp.latex(sp.sqrt(n)).replace(" \\sqrt", "\\sqrt")


def quad(p, q, a=1, x="x"):
    """ax^2 + px + q without '= 0'."""
    t = ("" if a == 1 else rat(a)) + f"{x}^2"
    if p:
        t += f" {'-' if p < 0 else '+'} {'' if abs(p) == 1 else abs(p)}{x}"
    return t + f" {sg(q)}"


def grid(pts=(), paths=(), x=(-6, 6), y=(-6, 6), **kw):
    return plane(x=x, y=y, points=list(pts), **({"paths": list(paths)} if paths else {}), **kw)


FORM = ("Хариуг $a + bi$ хэлбэрээр бичээрэй.", "Write the answer in the form $a + bi$.")
UNITS = {0: "1", 1: "i", 2: "-1", 3: "-i"}


# ---------------------------------------------------------------- A
A = Part("A", 1, ("i ба түүний зэрэг", "The number i and its powers"),
         ("$i^2 = -1$. Тооны машин хэрэггүй.", "$i^2 = -1$. No calculator is needed."),
         ("Сөрөг тооны язгуурыг $i$-ээр илэрхийлэх, $i$-гийн зэргийн дөрвөн алхамт мөчлөгийг ашиглах.", "Write roots of negative numbers with $i$ and use the four-step cycle of its powers."),
         ("Эхлээд $\\sqrt{-n} = i\\sqrt{n}$ гэж бичээрэй. Зэргийн илтгэгчийг $4$-т хуваасан үлдэгдлийг олоорой.", "First write $\\sqrt{-n} = i\\sqrt{n}$. For a power find the remainder of the exponent when divided by $4$."))


@A.kind("stripped-drill", 1, [(4, 3), (5, 3), (7, 2)])
def _(k, r):
    n = k * k * r
    return P(f"$\\sqrt{{-{n}}}$ тоог $i$ ашиглан хамгийн хураангуй язгуур хэлбэрээр бичээрэй.", f"Write $\\sqrt{{-{n}}}$ with $i$ and the simplest possible root.",
             f"${k}i\\sqrt{{{r}}}$", [(f"$-{k}\\sqrt{{{r}}}$", "lost-i", ("Хасах тэмдэг язгуураас шууд гарахгүй. $\\sqrt{-1} = i$.", "The minus sign does not simply come out of the root. $\\sqrt{-1} = i$.")), (f"${k*k}i\\sqrt{{{r}}}$", "not-rooted", (f"{W(k*k, 'acc')} язгуураас гаргахдаа язгуур авахаа мартжээ.", f"${k*k}$ was taken out without taking its root.")), (f"${k}\\sqrt{{{r}}}$", "lost-i")],
             (f"$\\sqrt{{-{n}}} = i\\sqrt{{{n}}} = i\\sqrt{{{k*k} \\cdot {r}}} = {k}i\\sqrt{{{r}}}$.",) * 2,
             (f"${n}$ нь ямар бүтэн квадратад хуваагдах вэ?", f"What perfect square divides ${n}$?"), [f"Eq(({k}*I*sqrt({r}))**2, -{n})"])


@A.kind("find-the-mistake", 2, [(4, 25), (9, 16), (3, 12)])
def _(m, n):
    v = int(sp.sqrt(m * n))
    e = f"\\sqrt{{-{m}}} \\cdot \\sqrt{{-{n}}}"
    return P(f"Бат ${e} = \\sqrt{{{m*n}}} = {v}$ гэж бодов. Зөв утгыг нь олоорой.", f"Bat worked out ${e} = \\sqrt{{{m*n}}} = {v}$. Find the correct value.",
             f"$-{v}$", [(f"${v}$", "i2-plus", ("$\\sqrt{a}\\sqrt{b} = \\sqrt{ab}$ дүрэм хоёр сөрөг тоонд хүчингүй.", "The rule $\\sqrt{a}\\sqrt{b} = \\sqrt{ab}$ fails for two negative numbers.")), (f"${v}i$", "i2-plus", ("$i$ хоёр удаа үржигдэж $i^2 = -1$ болно.", "The $i$ appears twice, and $i^2 = -1$.")), (f"$-{m*n}$", "not-rooted")],
             (f"${e} = i\\sqrt{{{m}}} \\cdot i\\sqrt{{{n}}} = i^2\\sqrt{{{m*n}}} = -{v}$.",) * 2,
             ("Үржүүлэхээсээ өмнө язгуур бүрээс $i$-г гаргаарай.", "Take $i$ out of each root before you multiply."), [f"Eq(simplify(sqrt(-{m})*sqrt(-{n})), -{v})"])


@A.kind("direct", 1, [(75,), (122,), (2001,)])
def _(n):
    q, r = divmod(n, 4)
    return P(f"$i^{{{n}}}$-ийг хялбарчлаарай.", f"Simplify $i^{{{n}}}$.", f"${UNITS[r]}$",
             [(f"${UNITS[(r + 2) % 4]}$", "sign"), (f"${UNITS[(r + 1) % 4]}$", "cycle"), (f"${UNITS[(r + 3) % 4]}$", "cycle")],
             (f"${n} = 4 \\cdot {q} + {r}$ тул $i^{{{n}}} = " + (f"i^{r} = " if r > 1 else "") + f"{UNITS[r]}$.", f"${n} = 4 \\cdot {q} + {r}$, so $i^{{{n}}} = " + (f"i^{r} = " if r > 1 else "") + f"{UNITS[r]}$."),
             ("$i^4 = 1$ тул зэргүүд дөрөв дөрвөөр давтагдана.", "$i^4 = 1$, so the powers repeat every four steps."), [f"Eq(I**{n}, {UNITS[r].replace('i', 'I')})"])


@A.kind("multi-step", 2, [(50, (-1, 1), "i^{49} + i^{50} = i - 1"), (75, (-1, 0), "i^{73} + i^{74} + i^{75} = i - 1 - i = -1"), (101, (0, 1), "i^{101} = i")])
def _(n, v, how):
    opts = [((0, 0), ("Дөрвөн гишүүний бүлэг бүр $0$ болно, гэхдээ хэдэн гишүүн илүү үлдэнэ.", "Each group of four gives $0$, but some terms are left over.")),
            ((1, 0), ("Илүү үлдсэн гишүүдийг дахин нэмээрэй.", "Add the left-over terms again.")), ((0, -1), ("Илүү үлдсэн гишүүдийг дахин нэмээрэй.", "Add the left-over terms again."))]
    return P(f"$i + i^2 + i^3 + \\ldots + i^{{{n}}}$ нийлбэрийг олоорой.", f"Find the sum $i + i^2 + i^3 + \\ldots + i^{{{n}}}$.", C(v),
             [(C(z), "cycle", f) for z, f in opts],
             (f"$i + i^2 + i^3 + i^4 = i - 1 - i + 1 = 0$. Дөрвөөр бүлэглэхэд ${how}$ үлдэнэ.", f"$i + i^2 + i^3 + i^4 = i - 1 - i + 1 = 0$. After grouping in fours, ${how}$ is left."),
             ("Дараалсан дөрвөн зэргийн нийлбэр хэд вэ?", "What do four powers in a row add up to?"), [eq(f"Sum(I**Symbol('k'), (Symbol('k'), 1, {n % 4 or 4})).doit()", ex(v)), "Eq(I + I**2 + I**3 + I**4, 0)"])


@A.kind("reverse", 2, [(50, 2), (70, 1), (90, 3)])
def _(N, r):
    c = (N - r) // 4 + 1
    last = r + 4 * (c - 1)
    return P(f"$1$-ээс ${N}$ хүртэлх натурал $n$ тоонуудын хэд нь $i^n = {UNITS[r]}$ тэнцэтгэлийг хангах вэ?", f"How many of the whole numbers $n$ from $1$ to ${N}$ satisfy $i^n = {UNITS[r]}$?".replace("$n$ ", "$n$ "),
             f"${c}$", [(f"${c-1}$", "arith", (f"$({last} - {r}) \\div 4$ нь алхмын тоо. Тоонуудын тоо нэгээр их.", f"$({last} - {r}) \\div 4$ counts the steps. There is one more number than steps.")), (f"${2*c}$", "cycle", ("Дараалсан дөрвөн илтгэгчийн зөвхөн нэг нь тохирно.", "Only one exponent in every four fits.")), (f"${c+1}$", "arith", (f"Дараагийн тохирох тоо ${last+4}$ нь {W(N, 'abl')} их.", f"The next number that fits, ${last+4}$, is greater than ${N}$."))],
             (f"Тохирох тоонууд: ${r},\\ {r+4},\\ {r+8},\\ \\ldots,\\ {last}$. Тоо нь $({last} - {r}) \\div 4 + 1 = {c}$.", f"The numbers that fit: ${r},\\ {r+4},\\ {r+8},\\ \\ldots,\\ {last}$. There are $({last} - {r}) \\div 4 + 1 = {c}$."),
             ("Тохирох эхний тоог олоорой. Дараагийнх нь хэдээр их вэ?", "Find the first number that fits. How much greater is the next one?"), [f"Eq(I**{last}, {UNITS[r].replace('i', 'I')})", f"{last + 4} > {N}", f"Eq({r} + 4*({c} - 1), {last})"])


@A.kind("reverse", 1, [("4x^2 + 25 = 0", "\\frac{5}{2}i", ["\\frac{5}{2}", "\\frac{25}{4}i", "\\frac{2}{5}i"], "x^2 = -\\frac{25}{4}", "4*(5*I/2)**2 + 25"),
                       ("x^2 + 18 = 0", "3i\\sqrt{2}", ["3\\sqrt{2}", "18i", "2i\\sqrt{3}"], "x^2 = -18", "(3*I*sqrt(2))**2 + 18"),
                       ("9x^2 + 16 = 0", "\\frac{4}{3}i", ["\\frac{4}{3}", "\\frac{16}{9}i", "\\frac{3}{4}i"], "x^2 = -\\frac{16}{9}", "9*(4*I/3)**2 + 16")])
def _(e, v, w, how, c):
    return P(f"${e}$ тэгшитгэлийн бүх комплекс шийдийг олоорой.", f"Find all complex solutions of ${e}$.", f"$x = \\pm {v}$",
             [(f"$x = \\pm {w[0]}$", "lost-i"), (f"$x = \\pm {w[1]}$", "not-rooted"), (f"$x = \\pm {w[2]}$", "test-it")],
             (f"${how}$, иймд $x = \\pm {v}$.", f"${how}$, so $x = \\pm {v}$."),
             ("$x^2$-ийг тусгаарлаад хоёр талаас язгуур аваарай.", "Get $x^2$ alone and take the root of both sides."), [f"Eq(expand({c}), 0)"])


@A.kind("figure", 2, [((1, 0), (0, 2), 7), ((3, 0), (0, 1), 30), ((2, 0), (0, -1), 20)])
def _(a, q, n):
    seq = [a]
    while len(seq) < n + 1:
        seq.append(mul(seq[-1], q))
    v = seq[n - 1]
    t = table(["$n$", *[f"${k}$" for k in range(1, 5)]], [["$b_n$", *[C(z) for z in seq[:4]]]])
    neg = lambda z: (-z[0], -z[1])
    qs = f"({co(*q)})" if q != (0, 1) else "i"
    pre = "" if a == (1, 0) else f"{a[0]} \\cdot "
    return P(f"Хүснэгтэд геометр прогрессийн эхний дөрвөн гишүүнийг өгчээ. $b_{{{n}}}$ гишүүнийг олоорой.{t}", f"The table gives the first four terms of a geometric sequence. Find the term $b_{{{n}}}$.{t}", C(v),
             [(C(neg(v)), "sign"), (C(seq[n]), "arith", ("$b_n = b_1 \\cdot q^{n-1}$. Илтгэгч нэгээр их байна.", "$b_n = b_1 \\cdot q^{n-1}$. The exponent used is one too big.")), (C(seq[n - 2]), "arith", ("$b_n = b_1 \\cdot q^{n-1}$. Илтгэгч нэгээр бага байна.", "$b_n = b_1 \\cdot q^{n-1}$. The exponent used is one too small."))],
             (f"Прогрессын хуваарь $q = {co(*q)}$. $b_{{{n}}} = {pre}{qs}^{{{n-1}}} = {co(*v)}$.", f"The common ratio is $q = {co(*q)}$. $b_{{{n}}} = {pre}{qs}^{{{n-1}}} = {co(*v)}$."),
             ("Хоёр дахь гишүүнийг эхнийхэд нь хувааж $q$-г олоорой.", "Divide the second term by the first to find $q$."), [eq(f"{ex(a)}*{ex(q)}**{n-1}", ex(v))])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Бодит ба хуурмаг хэсэг", "Real and imaginary parts"),
         ("$a + bi$ тооны бодит хэсэг $a$, хуурмаг хэсэг $b$. Хоёул бодит тоо.", "In $a + bi$ the real part is $a$ and the imaginary part is $b$. Both are real numbers."),
         ("Хэсгүүдийг таних, нэмэх, хасах, тэнцүү хоёр комплекс тооны хэсгүүдийг тэнцүүлэх.", "Name the parts, add and subtract, and match the parts of equal complex numbers."),
         ("Бодит хэсгүүдийг тусад нь, хуурмаг хэсгүүдийг тусад нь тооцоолоорой.", "Work out the real parts and the imaginary parts separately."))


@B.kind("direct", 1, [("2(3 - 4i) - 5", (1, -8), "6 - 8i - 5"), ("7 - 3(2 - i)", (1, 3), "7 - 6 + 3i"), ("5i - 2(1 + 4i)", (-2, -3), "5i - 2 - 8i")])
def _(e, v, how):
    return P(f"$z = {e}$ тооны хуурмаг хэсгийг олоорой.", f"Find the imaginary part of $z = {e}$.", f"${v[1]}$",
             [(f"${v[1]}i$", "imag-i", ("Хуурмаг хэсэг нь $i$-гийн коэффициент, өөрөөр хэлбэл бодит тоо.", "The imaginary part is the coefficient of $i$, which is a real number.")), (f"${v[0]}$", "swap", ("Энэ нь бодит хэсэг.", "That is the real part.")), (f"${-v[1]}$", "sign")],
             (f"$z = {how} = {co(*v)}$. Хуурмаг хэсэг нь ${v[1]}$.", f"$z = {how} = {co(*v)}$. The imaginary part is ${v[1]}$."),
             ("Эхлээд $a + bi$ хэлбэрт оруулаарай.", "First write it in the form $a + bi$."), [eq(e.replace("i", "*I").replace("2(", "2*(").replace("3(", "3*(").replace(" *I", " I"), ex(v))])


@B.kind("stripped-drill", 1, [(3, (2, -1), 2, (1, -4)), (2, (1, 5), 3, (2, 1)), (4, (-1, 2), 5, (1, -1))])
def _(m, z, n, w):
    a, b, c, d = m * z[0], m * z[1], n * w[0], n * w[1]
    v = (a - c, b - d)
    return P(f"${m}({co(*z)}) - {n}({co(*w)})$ илэрхийллийг хялбарчлаарай.", f"Simplify ${m}({co(*z)}) - {n}({co(*w)})$.", C(v),
             [(C((a - c, b + d)), "minus-both"), (C((a - w[0], b - w[1])), "arith", (f"Хоёр дахь хаалтыг {W(n, 'ins')} үржүүлээгүй байна.", f"The second bracket was not multiplied by ${n}$.")), (C((a + c, b + d)), "sign", ("Хасахын оронд нэмжээ.", "The brackets were added, not subtracted."))],
             (f"${co(a, b)} {'-' if c > 0 else '+'} {abs(c)} {'-' if d > 0 else '+'} {abs(d)}i = {co(*v)}$.",) * 2,
             ("Хаалтуудыг задлаад ижил төрлийн гишүүдийг нийлүүлээрэй.", "Multiply out and collect like terms."), [eq(f"{m}*{ex(z)} - {n}*{ex(w)}", ex(v))])


@B.kind("reverse", 1, [(2, (3, 1), (1, 4)), (3, (2, -1), (-4, 2)), (4, (-1, 2), (3, -1))])
def _(k, z, w):
    r = (k * z[0] - w[0], k * z[1] - w[1])
    s = (k * z[0], k * z[1])
    bad = (Q(r[0] - w[0], k), Q(r[1] - w[1], k))
    return P(f"${k}z - ({co(*w)}) = {co(*r)}$ байх $z$ комплекс тоог олоорой.", f"Find the complex number $z$ for which ${k}z - ({co(*w)}) = {co(*r)}$.", C(z),
             [(C(s), "not-divided", (f"Энэ нь ${k}z$-ийн утга.", f"That is the value of ${k}z$.")), (C(bad), "sign", ("Хаалтыг нөгөө тал руу шилжүүлэхэд тэмдэг нь солигдоно.", "When the bracket moves to the other side its sign changes.")), (C((z[0], s[1])), "not-divided", ("Зөвхөн бодит хэсгийг хуваажээ. Хуурмаг хэсгийг ч хуваана.", "Only the real part was divided. The imaginary part is divided too."))],
             (f"${k}z = ({co(*r)}) + ({co(*w)}) = {co(*s)}$, $z = {co(*z)}$.",) * 2,
             (f"Эхлээд ${k}z$-ийг олоорой.", f"Find ${k}z$ first."), [eq(f"{k}*{ex(z)} - {ex(w)}", ex(r))])


@B.kind("multi-step", 2, [((2, 1), (1, -1), 2, 3, "2x + y = 7", "x - y = -1"), ((1, 2), (3, -1), 4, -1, "x + 3y = 1", "2x - y = 9"), ((3, -1), (-2, 1), 5, 4, "3x - 2y = 7", "-x + y = -1")])
def _(p, q, x, y, e1, e2):
    r = (p[0] * x + q[0] * y, p[1] * x + q[1] * y)
    s = lambda a, b: f"$({a},\\ {b})$"
    return P(f"$x$ ба $y$ нь бодит тоо, $x({co(*p)}) + y({co(*q)}) = {co(*r)}$. $(x,\\ y)$ хосыг олоорой.", f"$x$ and $y$ are real numbers and $x({co(*p)}) + y({co(*q)}) = {co(*r)}$. Find the pair $(x,\\ y)$.",
             s(x, y), [(s(y, x), "swap", ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped.")), (s(*r), "test-it", ("Энэ нь баруун талын хоёр хэсэг. Тэгшитгэл бүрийг бодох үлджээ.", "Those are the two parts of the right side. The equations still have to be solved.")), (s(x, -y), "test-it"), (s(-x, y), "test-it")],
             (f"Бодит хэсэг: ${e1}$. Хуурмаг хэсэг: ${e2}$. Эндээс $x = {x}$, $y = {y}$.", f"Real parts: ${e1}$. Imaginary parts: ${e2}$. So $x = {x}$ and $y = {y}$."),
             ("Бодит хэсгүүдийг тэнцүүлэхэд нэг, хуурмаг хэсгүүдийг тэнцүүлэхэд нөгөө тэгшитгэл гарна.", "Matching the real parts gives one equation, and matching the imaginary parts gives another."), [eq(f"{x}*{ex(p)} + ({y})*{ex(q)}", ex(r))])


@B.kind("find-the-mistake", 1, [((5, 2), (3, -4)), ((1, -3), (4, -5)), ((6, 1), (2, -7))])
def _(z, w):
    v = (z[0] - w[0], z[1] - w[1])
    bad = (z[0] - w[0], z[1] + w[1])
    return P(f"Номин $({co(*z)}) - ({co(*w)}) = {co(*bad)}$ гэж бичжээ. Ялгаврыг зөв олоорой.", f"Nomin wrote $({co(*z)}) - ({co(*w)}) = {co(*bad)}$. Find the correct difference.", C(v),
             [(C(bad), "minus-both"), (C((z[0] + w[0], z[1] + w[1])), "sign", ("Энэ нь нийлбэр.", "That is the sum.")), (C((-v[0], -v[1])), "sign", ("Хасах дарааллыг сольжээ.", "The order of the subtraction is reversed."))],
             (f"${co(*z)} - {w[0]} + {-w[1]}i = {co(*v)}$. Сөрөг хуурмаг хэсгийг хасахад нэмэгдэнэ.", f"${co(*z)} - {w[0]} + {-w[1]}i = {co(*v)}$. Subtracting a negative imaginary part adds it."),
             ("Хаалтыг нээхэд хоёр дахь гишүүний тэмдэг юу болох вэ?", "What happens to the sign of the second term when the bracket is opened?"), [eq(f"{ex(z)} - {ex(w)}", ex(v))])


SQ1 = ((2, 7, 6), (9, 5, 1), (4, 3, 8))
SQ2 = ((4, 9, 2), (3, 5, 7), (8, 1, 6))


@B.kind("figure", 3, [(3, 6, (0, 1), (0, 0)), (6, 4, (2, 0), (2, 2)), (4, 7, (1, 2), (1, 0))])
def _(s, t, z, gone):
    M = [[(SQ1[r][c] - s, SQ2[r][c] - t) for c in range(3)] for r in range(3)]
    T = (15 - 3 * s, 15 - 3 * t)
    v = M[z[0]][z[1]]
    cell = lambda r, c: "$z$" if (r, c) == z else "" if (r, c) == gone else C(M[r][c])
    tb = table(["$A$", "$B$", "$C$"], [[cell(r, c) for c in range(3)] for r in range(3)])
    o = [M[r][z[1]] for r in range(3) if r != z[0]]
    su = (o[0][0] + o[1][0], o[0][1] + o[1][1])
    full = next(r for r in range(3) if r != z[0])
    rs = " + ".join(f"({co(*q)})" for q in M[full])
    cs = " + ".join(f"({co(*q)})" for q in o)
    return P(f"Шидэт квадратын мөр, багана, диагональ бүрийн нийлбэр тэнцүү. $z$-ийг олоорой.{tb}", f"In this magic square every row, column and diagonal has the same sum. Find $z$.{tb}", C(v),
             [(C(su), "arith", ("Энэ нь баганын үлдсэн хоёр тооны нийлбэр. Үүнийг нийт нийлбэрээс хасна.", "That is the sum of the other two numbers in the column. Subtract it from the common sum.")), (C(T), "arith", ("Энэ нь нэг мөрийн нийлбэр.", "That is the sum of a whole row.")), (C((v[0], -v[1])), "conj"), (C((-v[0], -v[1])), "sign")],
             (f"Бүтэн мөрийн нийлбэр: ${rs} = {co(*T)}$. $z$ байгаа баганаас: $z = ({co(*T)}) - ({co(*su)}) = {co(*v)}$.", f"The sum of a full row: ${rs} = {co(*T)}$. From the column of $z$: $z = ({co(*T)}) - ({co(*su)}) = {co(*v)}$."),
             ("Бүх тоо нь мэдэгдэж байгаа мөр хаана байна вэ?", "Where is a row in which every number is known?"), [eq(rs.replace("i", "*I").replace(" *I", " I").replace("(*I", "(I").replace("-*I", "-I"), ex(T)), eq(f"{ex(su)} + {ex(v)}", ex(T))])


@B.kind("explain", 3, [("(k^2 - 9) + (k - 3)i", -3, 3, 9, "k^2 - 9"), ("(k^2 - 5k + 6) + (k - 2)i", 3, 2, 6, "k^2 - 5k + 6"), ("(k^2 - 4) + (k + 2)i", 2, -2, 4, "k^2 - 4")])
def _(e, v, bad, far, re_):
    lo, hi = sorted((v, bad))
    sub = lambda t: re_.replace("5k", "5*k").replace("^", "**").replace("k", f"({t})")
    return P(f"$k$ бодит тоо. ${e}$ тооны бодит хэсэг $0$, харин хуурмаг хэсэг нь $0$ биш. $k$-г олоорой.", f"$k$ is a real number. The real part of ${e}$ is $0$, but its imaginary part is not $0$. Find $k$.",
             f"${v}$", [(f"${lo},\\ {hi}$", "test-it", (f"$k = {bad}$ үед хуурмаг хэсэг ч $0$ болно.", f"When $k = {bad}$ the imaginary part is $0$ too.")), (f"${bad}$", "test-it", (f"$k = {bad}$ үед хуурмаг хэсэг ч $0$ болно.", f"When $k = {bad}$ the imaginary part is $0$ too.")), (f"${far}$", "test-it", ("Орлуулж шалгаарай: бодит хэсэг $0$ болохгүй.", "Substitute it: the real part is not $0$."))],
             (f"${re_} = 0$ тэгшитгэлийн шийд нь ${lo}$ ба ${hi}$. $k = {bad}$ үед хуурмаг хэсэг $0$ тул энэ утгыг хасна. $k = {v}$.", f"The solutions of ${re_} = 0$ are ${lo}$ and ${hi}$. When $k = {bad}$ the imaginary part is $0$, so that value is dropped. $k = {v}$."),
             ("Бодит хэсгийг $0$-тэй тэнцүүлээд, гарсан утга бүрийг хуурмаг хэсэгт шалгаарай.", "Set the real part equal to $0$, then test each value in the imaginary part."), [f"Eq({sub(v)}, 0)", f"Eq({sub(bad)}, 0)", f"Ne({sub(far)}, 0)"])


# ---------------------------------------------------------------- C
CC = Part("C", 2, ("Үржүүлэх", "Multiplication"),
          ("Хаалтыг ердийн алгебр шиг задлаад $i^2$-ийг $-1$-ээр солино.", "Expand the brackets as in ordinary algebra and replace $i^2$ by $-1$."),
          ("Комплекс тоог үржүүлэх, квадрат ба өндөр зэрэгт дэвшүүлэх, үржвэрээс буцаж бодох.", "Multiply complex numbers, take squares and higher powers, and work back from a product."),
          ("Дөрвөн үржвэрийг бүгдийг нь бичээд, дараа нь $i^2 = -1$ гэж орлуулаарай.", "Write all four products, then use $i^2 = -1$."))


@CC.kind("stripped-drill", 1, [((3, 2), (1, -4)), ((2, -5), (4, 1)), ((-1, 3), (2, 5))])
def _(z, w):
    a, b, c, d = *z, *w
    v = mul(z, w)
    return P(f"$({co(*z)})({co(*w)})$ үржвэрийг $a + bi$ хэлбэрээр олоорой.", f"Find the product $({co(*z)})({co(*w)})$ in the form $a + bi$.", C(v),
             [(C((a * c + b * d, a * d + b * c)), "i2-plus"), (f"${v[0]}$", "middle"), (C((v[0], a * d - b * c)), "sign", ("Дунд хоёр гишүүнийг хасахгүй, нэмнэ.", "The two middle terms are added, not subtracted.")), (C((a * c, b * d)), "middle")],
             (f"${a*c} {sg(a*d)}i {sg(b*c)}i {sg(b*d)}i^2 = {co(*v)}$.",) * 2,
             ("Дөрвөн үржвэр гарах ёстой.", "There should be four products."), [eq(f"{ex(z)}*{ex(w)}", ex(v))])


@CC.kind("find-the-mistake", 2, [((3, 2),), ((1, -4),), ((5, 1),)])
def _(z):
    a, b = z
    v = mul(z, z)
    bi = co(0, abs(b))
    s = f"({bi})^2" if abs(b) != 1 else "i^2"
    return P(f"Тэмүүлэн $({co(*z)})^2 = {a}^2 + {s} = {v[0]}$ гэж бодов. Квадратыг зөв бодоод $a + bi$ хэлбэрээр бичээрэй.", f"Temuulen worked out $({co(*z)})^2 = {a}^2 + {s} = {v[0]}$. Find the correct square in the form $a + bi$.", C(v),
             [(f"${v[0]}$", "middle", ("Дунд гишүүн $2 \\cdot a \\cdot bi$ дутуу байна.", "The middle term $2 \\cdot a \\cdot bi$ is missing.")), (C((a * a + b * b, 2 * a * b)), "i2-plus"), (C((v[0], a * b)), "middle", ("Дунд гишүүнийг $2$-оор үржүүлэхээ мартжээ.", "The middle term was not doubled.")), (C((v[0], -2 * a * b)), "conj")],
             (f"$({co(*z)})^2 = {a*a} {sg(2*a*b)}i + {s} = {co(*v)}$.",) * 2,
             ("$(p + q)^2$ томьёо хэдэн гишүүнтэй вэ?", "How many terms does the formula for $(p + q)^2$ have?"), [eq(f"{ex(z)}**2", ex(v))])


def pi_(b, power=False):
    """bi as a factor: brackets only when it is negative or a power is taken of it."""
    t = co(0, b)
    return f"({t})" if b < 0 or power else t


@CC.kind("figure", 2, [((3, 2), (2, -3)), ((1, -3), (4, 2)), ((4, 1), (-2, 3))])
def _(z, w):
    a, b, c, d = *z, *w
    v = mul(z, w)
    t = table(["$\\cdot$", f"${a}$", f"${co(0, b)}$"], [["$?$", f"${a*c}$", f"${co(0, b*c)}$"], ["$?$", f"${co(0, a*d)}$", "$?$"]])
    return P(f"Хүснэгтээр хоёр комплекс тоог үржүүлж байна. Нэг үржигдэхүүн нь ${co(*z)}$. Дутуу нүднүүдийг нөхөж, үржвэрийг $a + bi$ хэлбэрээр бичээрэй.{t}", f"The table multiplies two complex numbers. One factor is ${co(*z)}$. Fill in the missing cells and write the product in the form $a + bi$.{t}", C(v),
             [(C((a * c, a * d + b * c)), "arith", ("Сүүлийн нүдний үржвэрийг нэмээгүй байна.", "The product in the last cell was not added.")), (C((a * c + b * d, a * d + b * c)), "i2-plus"), (C(w), "arith", ("Энэ нь хоёр дахь үржигдэхүүн. Үржвэрийг асуусан.", "That is the second factor. The product was asked for."))],
             (f"Нөгөө үржигдэхүүн нь ${co(*w)}$. Сүүлийн нүд: ${pi_(b)} \\cdot {pi_(d)} = {-b*d}$. Нийлбэр: ${co(*v)}$.", f"The other factor is ${co(*w)}$. The last cell: ${pi_(b)} \\cdot {pi_(d)} = {-b*d}$. The sum: ${co(*v)}$."),
             (f"Мөр бүрийн эхэнд юу байх вэ? {W(a, 'com')} баганыг ашиглаарай.", f"What stands at the start of each row? Use the column of ${a}$."), [eq(f"{ex(z)}*{ex(w)}", ex(v))])


@CC.kind("reverse", 2, [(3, (2, -1)), (4, (3, 2)), (5, (-2, 1))])
def _(a, w):
    c, d = w
    k = Q(-a * d, c)
    im = f"{'' if c == 1 else '-' if c == -1 else c}k {sg(a*d)}"
    return P(f"$({a} + ki)({co(*w)})$ үржвэр бодит тоо байх бодит $k$-г олоорой.", f"Find the real number $k$ for which the product $({a} + ki)({co(*w)})$ is a real number.", f"${rat(k)}$",
             [(f"${rat(-k)}$", "sign"), (f"${rat(Q(a*c, d))}$", "swap", ("Энэ утганд бодит хэсэг $0$ болно. Хуурмаг хэсэг $0$ байх ёстой.", "This value makes the real part $0$. It is the imaginary part that must be $0$.")), (f"${rat(1/k)}$", "test-it", ("Харьцааг урвуу авчээ.", "The ratio is upside down."))],
             (f"Үржвэрийн хуурмаг хэсэг: ${im} = 0$, иймд $k = {rat(k)}$.", f"The imaginary part of the product: ${im} = 0$, so $k = {rat(k)}$."),
             ("Бодит тооны хуурмаг хэсэг хэд вэ?", "What is the imaginary part of a real number?"), [f"Eq(im(expand(({a} + ({k})*I)*{ex(w)})), 0)"])


@CC.kind("multi-step", 3, [("+", 10, (0, 32), 0, "(2i)^5 = 32i^5 = 32i"), ("-", 8, (16, 0), 2, "(-2i)^4 = 16i^4 = 16"), ("+", 12, (-64, 0), 2, "(2i)^6 = 64i^6 = -64")])
def _(s, n, v, bad, how):
    q = f"(1 {s} i)"
    sq = "2i" if s == "+" else "-2i"
    return P(f"${q}^{{{n}}}$-ийг хялбарчлаарай. Эхлээд ${q}^2$-ийг бодож болно.", f"Simplify ${q}^{{{n}}}$. You may start with ${q}^2$.", C(v),
             [(f"${bad}$", "arith", ("Нийлбэрийг гишүүн бүрээр нь зэрэгт дэвшүүлж болохгүй.", "A power of a sum is not the sum of the powers.")), (C((-v[0], -v[1])), "sign", ("$i$-гийн зэргийг дахин шалгаарай.", "Check the power of $i$ again.")), (C((v[1], v[0])), "cycle", ("$i$-гийн зэргийг дахин шалгаарай.", "Check the power of $i$ again."))],
             (f"${q}^2 = {sq}$. ${q}^{{{n}}} = {how}$.",) * 2,
             (f"${q}^{{{n}}}$ нь ${q}^2$-ийн хэд дэх зэрэг вэ?", f"What power of ${q}^2$ is ${q}^{{{n}}}$?"), [eq(f"(1 {s} I)**{n}", ex(v))])


@CC.kind("compare", 2, [((2, 3), 7), ((1, 2), 9), ((-3, 1), 5)])
def _(z, c):
    a, b = z
    v = -b * b + c - a * a
    e = quad(-2 * a, c)
    l = f"(x {sg(-a)})^2"
    return P(f"$x = {co(*z)}$ үед ${e}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${e}$ when $x = {co(*z)}$.", f"${v}$",
             [(f"${b*b + c - a*a}$", "i2-plus"), (f"${-b*b + c}$", "arith", (f"${l}$ хэлбэрт оруулахад {W(a*a, 'acc')} хасах ёстой.", f"When ${l}$ is formed, ${a*a}$ has to be subtracted.")), (C((v, 2 * a * b)), "arith", ("Хуурмаг гишүүд бие биеэ устгана. Дахин шалгаарай.", "The imaginary terms cancel. Check them again."))],
             (f"${e} = {l} {sg(c - a*a)}$. $x {sg(-a)} = {co(0, b)}$ тул утга нь ${'i' if b == 1 else pi_(b, True)}^2 {sg(c - a*a)} = {v}$.", f"${e} = {l} {sg(c - a*a)}$. Since $x {sg(-a)} = {co(0, b)}$, the value is ${'i' if b == 1 else pi_(b, True)}^2 {sg(c - a*a)} = {v}$."),
             ("Шууд орлуулж болно. Бүтэн квадрат ялгавал илүү хурдан.", "Direct substitution works. Completing the square is faster."), [eq(f"{ex(z)}**2 - {2*a}*{ex(z)} + {c}", str(v))])


@CC.kind("reverse", 3, [((2, 1),), ((2, 3),), ((4, -1),)])
def _(z):
    v = mul(z, z)
    a, b = z
    return P(f"$z^2 = {co(*v)}$, $z$-ийн бодит хэсэг эерэг бүхэл, хуурмаг хэсэг бүхэл тоо. $z$-ийг олоорой.", f"$z^2 = {co(*v)}$. The real part of $z$ is a positive whole number and its imaginary part is an integer. Find $z$.", C(z),
             [(C((abs(b), a if b > 0 else -a)), "swap", ("Энэ тооны квадратын бодит хэсэг эсрэг тэмдэгтэй гарна.", "The square of this number has a real part of the opposite sign.")), (C((a, -b)), "conj", ("Энэ тооны квадратын хуурмаг хэсэг эсрэг тэмдэгтэй гарна.", "The square of this number has an imaginary part of the opposite sign.")), (C((-a, -b)), "sign", ("Квадрат нь таарна, гэхдээ бодит хэсэг нь сөрөг байна.", "Its square fits, but its real part is negative."))],
             (f"$z = a + bi$ гэвэл $a^2 - b^2 = {v[0]}$ ба $2ab = {v[1]}$. $a > 0$ бүхэл шийд нь $a = {a}$, $b = {b}$.", f"With $z = a + bi$, $a^2 - b^2 = {v[0]}$ and $2ab = {v[1]}$. The whole solution with $a > 0$ is $a = {a}$, $b = {b}$."),
             (f"$z = a + bi$ гэвэл $ab = {v[1] // 2}$ байна. Ийм бүхэл тоон хосуудыг шалгаарай.", f"Let $z = a + bi$. Then $ab = {v[1] // 2}$. Test the integer pairs that fit."), [eq(f"{ex(z)}**2", ex(v))])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хосмог ба модул", "Conjugate and modulus"),
         ("$\\bar z = a - bi$ нь $z = a + bi$-гийн хосмог, $|z| = \\sqrt{a^2 + b^2}$ нь модул.", "$\\bar z = a - bi$ is the conjugate of $z = a + bi$, and $|z| = \\sqrt{a^2 + b^2}$ is its modulus."),
         ("Модул олох, хосмог агуулсан тэгшитгэл бодох, $z\\bar z = |z|^2$-ийг ашиглах.", "Find moduli, solve equations with conjugates, and use $z\\bar z = |z|^2$."),
         ("$z = a + bi$ гэж бичээд бодит ба хуурмаг хэсгийг тус тусад нь тооцоолоорой.", "Write $z = a + bi$ and work with the two parts separately."))


@D.kind("figure", 1, [((-3, 4),), ((5, -2),), ((-4, -2),)])
def _(z):
    a, b = z
    n = a * a + b * b
    return P("Комплекс хавтгайд $z$ тоог $A$ цэгээр дүрсэлжээ. $|z|$-ийг олоорой.", "On the complex plane the number $z$ is shown by the point $A$. Find $|z|$.", f"${root(n)}$",
             [(f"${abs(a) + abs(b)}$", "arith", ("Энэ нь тор дагуу явах зам. Модул нь эх цэгээс шууд зай.", "That is the way along the grid. The modulus is the straight distance from the origin.")), (f"${n}$", "not-rooted"), (f"${root(abs(a*a - b*b))}$", "sign", ("Квадратуудыг хасахгүй, нэмнэ.", "The squares are added, not subtracted."))],
             (f"$z = {co(*z)}$, $|z| = \\sqrt{{{a*a} + {b*b}}} = {root(n)}$.",) * 2,
             ("Эх цэгээс $A$ хүртэлх зайг Пифагорын теоремоор олоорой.", "Find the distance from the origin to $A$ with Pythagoras."), [f"Eq(Abs({ex(z)}), sqrt({n}))"], fig=grid([(a, b, "A")]))


@D.kind("find-the-mistake", 1, [((4, -3),), ((5, -4),), ((5, -3),)])
def _(z):
    a, b = z[0], -z[1]
    bad = root(a * a - b * b)
    return P(f"Дулмаа $|{co(*z)}| = \\sqrt{{{a}^2 - {b}^2}} = {bad}$ гэж бодов. Модулыг зөв олоорой.", f"Dulmaa worked out $|{co(*z)}| = \\sqrt{{{a}^2 - {b}^2}} = {bad}$. Find the correct modulus.", f"${root(a*a + b*b)}$",
             [(f"${bad}$", "sign", ("Модулын томьёонд квадратуудыг нэмнэ.", "The formula for the modulus adds the squares.")), (f"${a*a + b*b}$", "not-rooted"), (f"${a + b}$", "arith", ("Нийлбэрийн язгуур нь язгууруудын нийлбэр биш.", "The root of a sum is not the sum of the roots."))],
             (f"Хуурмаг хэсэг ${-b}$, түүний квадрат ${b*b}$. $|z| = \\sqrt{{{a*a} + {b*b}}} = {root(a*a + b*b)}$.", f"The imaginary part is ${-b}$ and its square is ${b*b}$. $|z| = \\sqrt{{{a*a} + {b*b}}} = {root(a*a + b*b)}$."),
             ("Сөрөг тооны квадрат ямар тэмдэгтэй вэ?", "What sign does the square of a negative number have?"), [f"Eq(Abs({ex(z)}), sqrt({a*a + b*b}))"])


@D.kind("reverse", 2, [(0, 4, 5), (1, 12, 13), (-2, 8, 10)])
def _(p, q, r):
    s = int(sp.sqrt(r * r - q * q))
    lo, hi = p - s, p + s
    re_ = "k" if p == 0 else f"(k {sg(-p)})"
    l = lambda a, b: f"${a},\\ {b}$"
    return P(f"$|{re_} + {q}i| = {r}$ байх бүх бодит $k$-г олоорой.", f"Find all real numbers $k$ for which $|{re_} + {q}i| = {r}$.", l(lo, hi),
             [(f"${hi}$", "sign", ("Квадрат нь адил хоёр тоо бий. Нөгөөг нь ч бичээрэй.", "Two numbers have the same square. Write the other one too.")), (l(p - (r - q), p + r - q), "arith", ("Модулаас шууд хасахгүй. Квадратуудыг нь хасаад язгуур авна.", "Do not subtract from the modulus itself. Subtract the squares and take the root.")), (l(p - s * s, p + s * s), "not-rooted"), (l(-hi - 1, -lo - 1), "test-it")],
             (f"${re_}^2 + {q*q} = {r*r}$, ${re_}^2 = {s*s}$, иймд $k = {lo}$ эсвэл $k = {hi}$.", f"${re_}^2 + {q*q} = {r*r}$, ${re_}^2 = {s*s}$, so $k = {lo}$ or $k = {hi}$."),
             ("Модулын томьёог бичээд хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Write the formula for the modulus and square both sides."), [f"Eq(Abs({lo - p} + {q}*I), {r})", f"Eq(Abs({hi - p} + {q}*I), {r})"])


@D.kind("multi-step", 2, [(2, 1, (3, -4)), (1, 2, (4, 3)), (3, -1, (5, 2))])
def _(p, q, z):
    a, b = z
    r = ((p + q) * a, (p - q) * b)
    n = lambda k: "" if k == 1 else str(k)
    e = f"{n(p)}z {'+' if q > 0 else '-'} {n(abs(q))}\\bar z"
    l = f"{p+q}a = {r[0]}"
    m_ = f"{'-' if p - q == -1 else p - q if p - q != 1 else ''}b = {r[1]}"
    return P(f"${e} = {co(*r)}$ байх $z$ комплекс тоог олоорой.", f"Find the complex number $z$ for which ${e} = {co(*r)}$.", C(z),
             [(C((a, Q(r[1], p + q))), "conj", ("$\\bar z$-ийг $z$ гэж авчээ. Хосмогийн хуурмаг хэсэг эсрэг тэмдэгтэй.", "$\\bar z$ was treated as $z$. The imaginary part of the conjugate has the opposite sign.")), (C((a, -b)), "conj", ("Энэ нь $\\bar z$. Асуусан нь $z$.", "That is $\\bar z$. The question asks for $z$.")), (C(r), "arith", ("Энэ нь зөвхөн баруун тал.", "That is only the right side."))],
             (f"$z = a + bi$ гэвэл ${l}$ ба ${m_}$. $a = {a}$, $b = {b}$.", f"With $z = a + bi$, ${l}$ and ${m_}$. $a = {a}$, $b = {b}$."),
             ("$z = a + bi$, $\\bar z = a - bi$ гэж орлуулаарай.", "Substitute $z = a + bi$ and $\\bar z = a - bi$."), [eq(f"{p}*{ex(z)} + ({q})*{ex((a, -b))}", ex(r))])


@D.kind("reverse", 2, [(25, 3, -4), (34, -5, 3), (40, 2, -6)])
def _(n, a, b):
    mn, en = ("сөрөг", "negative") if b < 0 else ("эерэг", "positive")
    s = 1 if b > 0 else -1
    return P(f"$z \\cdot \\bar z = {n}$, $z$-ийн бодит хэсэг ${a}$, хуурмаг хэсэг нь {mn}. $z$-ийг олоорой.", f"$z \\cdot \\bar z = {n}$, the real part of $z$ is ${a}$ and its imaginary part is {en}. Find $z$.", C((a, b)),
             [(C((a, -b)), "conj"), (C((a, b * b * s)), "not-rooted"), (C((a, s * (n - a))), "arith", ("Бодит хэсгийг биш, квадратыг нь хасна.", "Subtract the square of the real part, not the part itself."))],
             (f"$a^2 + b^2 = {n}$, $b^2 = {n} - {a*a} = {b*b}$. Хуурмаг хэсэг {mn} тул $b = {b}$.", f"$a^2 + b^2 = {n}$, $b^2 = {n} - {a*a} = {b*b}$. The imaginary part is {en}, so $b = {b}$."),
             ("$z = a + bi$ бол $z \\cdot \\bar z$ үржвэр $a$, $b$-ээр хэрхэн илэрхийлэгдэх вэ?", "If $z = a + bi$, how is the product $z \\cdot \\bar z$ written with $a$ and $b$?"), [eq(f"{ex((a, b))}*{ex((a, -b))}", str(n))])


@D.kind("figure", 1, [([(1, 7), (6, 4), (5, -5), (-7, -1)], 1), ([(3, -4), (0, -5), (4, 2), (-4, 3)], 2), ([(8, -1), (-4, 7), (1, 8), (6, 5)], 3)])
def _(zs, k):
    N = [a * a + b * b for a, b in zs]
    L = "ABCD"
    same = next(n for i, n in enumerate(N) if i != k)
    t = table([f"${c}$" for c in L], [[C(z) for z in zs]])
    return P(f"Дөрвөн тооны гурвынх нь модул тэнцүү. Модул нь өөр байгаа тооны үсгийг бичээрэй.{t}", f"Three of the four numbers have the same modulus. Write the letter of the number whose modulus is different.{t}", f"${L[k]}$",
             [(f"${L[i]}$", "arith", (f"Энэ тооны $a^2 + b^2$ нь ${same}$. Өөр хоёр тоонд мөн ийм гарна.", f"For this number $a^2 + b^2$ is ${same}$. Two of the others give the same.")) for i in range(4) if i != k],
             (f"$a^2 + b^2$-ийн утгууд дарааллаараа: ${N[0]},\\ {N[1]},\\ {N[2]},\\ {N[3]}$. Өөр нь ${L[k]}$.", f"The values of $a^2 + b^2$ in order: ${N[0]},\\ {N[1]},\\ {N[2]},\\ {N[3]}$. The different one is ${L[k]}$."),
             ("Язгуур авах шаардлагагүй. $a^2 + b^2$-ийг жишээрэй.", "There is no need to take roots. Compare $a^2 + b^2$."), [f"Eq(Abs({ex(z)})**2, {n})" for z, n in zip(zs, N)] + [f"Ne({N[k]}, {same})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Хуваах", "Division"),
         ("Хүртвэр, хуваарийг хоёуланг нь хуваарийн хосмогоор үржүүлнэ.", "Multiply top and bottom by the conjugate of the denominator."),
         ("Комплекс тоог хуваах, хуваалтын алдааг олох, хуваалтыг тэгшитгэл ба хэлхээнд ашиглах.", "Divide complex numbers, find mistakes in a division, and use division in equations and circuits."),
         ("Хуваарийг бодит тоо болгоод бодит ба хуурмаг хэсгийг хоёуланг нь хуваагаарай.", "Make the denominator real, then divide both the real and the imaginary part by it."))


@E.kind("stripped-drill", 1, [((1, -2), (3, 1)), ((-2, 3), (1, 2)), ((4, 1), (2, -3))])
def _(v, w):
    z = mul(v, w)
    n = w[0] ** 2 + w[1] ** 2
    t = (v[0] * n, v[1] * n)
    wb = (w[0], -w[1])
    return P(f"$\\frac{{{co(*z)}}}{{{co(*w)}}}$-ийг $a + bi$ хэлбэрээр бичээрэй.", f"Write $\\frac{{{co(*z)}}}{{{co(*w)}}}$ in the form $a + bi$.", C(v),
             [(C((Q(z[0], w[0]), Q(z[1], w[1]))), "arith", ("Бодит хэсгийг бодитод, хуурмагийг хуурмагт тусад нь хувааж болохгүй.", "The real parts and the imaginary parts cannot be divided separately.")), (C(t), "not-divided", (f"Энэ нь зөвхөн хүртвэр. {W(n, 'dat')} хуваах үлджээ.", f"That is only the numerator. It still has to be divided by ${n}$.")), (C((v[0], -v[1])), "conj")],
             (f"$\\frac{{({co(*z)})({co(*wb)})}}{{{w[0]**2} + {w[1]**2}}} = \\frac{{{co(*t)}}}{{{n}}} = {co(*v)}$.",) * 2,
             (f"Хуваарийн хосмог нь ${co(*wb)}$.", f"The conjugate of the denominator is ${co(*wb)}$."), [eq(f"{ex(v)}*{ex(w)}", ex(z))])


@E.kind("direct", 1, [((4, 6), 2), ((5, -10), 5), ((9, 3), -3)])
def _(z, m):
    v = div(z, (0, m))
    return P(f"$\\frac{{{co(*z)}}}{{{co(0, m)}}}$-ийг $a + bi$ хэлбэрээр бичээрэй.", f"Write $\\frac{{{co(*z)}}}{{{co(0, m)}}}$ in the form $a + bi$.", C(v),
             [(C((-v[0], -v[1])), "sign", ("$\\frac{1}{i} = -i$, $i$ биш.", "$\\frac{1}{i} = -i$, not $i$.")), (C((Q(z[0], m), Q(z[1], m))), "lost-i", ("Хуваарийн $i$-г тооцоогүй байна.", "The $i$ in the denominator was ignored.")), (C((v[0], -v[1])), "conj")],
             (f"Хүртвэр, хуваарийг $i$-ээр үржүүлнэ: $\\frac{{{co(-z[1], z[0])}}}{{{-m}}} = {co(*v)}$.", f"Multiply top and bottom by $i$: $\\frac{{{co(-z[1], z[0])}}}{{{-m}}} = {co(*v)}$."),
             ("Хуваарийг бодит болгоход $i$-ээр үржүүлэхэд хангалттай.", "To make the denominator real it is enough to multiply by $i$."), [eq(f"{ex(v)}*({m}*I)", ex(z))])


@E.kind("find-the-mistake", 2, [((3, 1), (2, -1)), ((2, 3), (1, 1)), ((1, -1), (3, 2))])
def _(v, w):
    z = mul(v, w)
    n = w[0] ** 2 + w[1] ** 2
    zb, wb = (z[0], -z[1]), (w[0], -w[1])
    bad = mul(zb, wb)
    return P(f"Билгүүн $\\frac{{{co(*z)}}}{{{co(*w)}}} = \\frac{{({co(*zb)})({co(*wb)})}}{{{n}}}$ гэж эхэлжээ. Алдааг засаад зөв хариуг $a + bi$ хэлбэрээр бичээрэй.", f"Bilguun began with $\\frac{{{co(*z)}}}{{{co(*w)}}} = \\frac{{({co(*zb)})({co(*wb)})}}{{{n}}}$. Correct the mistake and write the right answer in the form $a + bi$.", C(v),
             [(C((Q(bad[0], n), Q(bad[1], n))), "both-conj"), (C((v[0], -v[1])), "conj"), (C((v[0] * n, v[1] * n)), "not-divided", (f"Энэ нь зөвхөн хүртвэр. {W(n, 'dat')} хуваах үлджээ.", f"That is only the numerator. It still has to be divided by ${n}$."))],
             (f"Хүртвэр ${co(*z)}$ хэвээр үлдэнэ: $\\frac{{({co(*z)})({co(*wb)})}}{{{n}}} = \\frac{{{co(v[0]*n, v[1]*n)}}}{{{n}}} = {co(*v)}$.", f"The numerator ${co(*z)}$ stays as it is: $\\frac{{({co(*z)})({co(*wb)})}}{{{n}}} = \\frac{{{co(v[0]*n, v[1]*n)}}}{{{n}}} = {co(*v)}$."),
             ("Бутархайн утга өөрчлөгдөхгүйн тулд хүртвэр, хуваарийг яг ижил тоогоор үржүүлнэ.", "To keep the value of a fraction, multiply top and bottom by exactly the same number."), [eq(f"{ex(v)}*{ex(w)}", ex(z))])


@E.kind("reverse", 3, [("k + 3i", "1 + i", "1 - i", 3, "(k + 3) + (3 - k)i", "3 - k", (-3, 0, -1)), ("k + 2i", "3 - i", "3 + i", -6, "(3k - 2) + (k + 6)i", "k + 6", (6, "\\frac{2}{3}", 2)), ("6 + ki", "2 + i", "2 - i", 3, "(12 + k) + (2k - 6)i", "2k - 6", (-12, -3, 6))])
def _(t, b, bb, k, e, im, w):
    s = lambda x: x.replace("ki", "k*I").replace("3i", "3*I").replace("2i", "2*I").replace("i", "I").replace("k", f"({k})").replace("(3k", "(3*k")
    return P(f"$\\frac{{{t}}}{{{b}}}$ бодит тоо байх бодит $k$-г олоорой.", f"Find the real number $k$ for which $\\frac{{{t}}}{{{b}}}$ is a real number.", f"${k}$",
             [(f"${x}$", "test-it", ("Орлуулж хуваагаарай. Хуурмаг хэсэг $0$ болохгүй.", "Substitute it and divide. The imaginary part is not $0$.")) for x in w],
             (f"$({t})({bb}) = {e}$. ${im} = 0$ тул $k = {k}$.", f"$({t})({bb}) = {e}$. Since ${im} = 0$, $k = {k}$."),
             ("Хуваарийн хосмогоор үржүүлээд хүртвэрийн хуурмаг хэсгийг олоорой.", "Multiply by the conjugate of the denominator and find the imaginary part of the numerator."), [f"Eq(im(expand(({s(t)})*({s(bb)}))), 0)"] + [f"Ne(im(expand(({s(t).replace(f'({k})', '(' + (str(x) if isinstance(x, int) else '2/3') + ')')})*({s(bb)}))), 0)" for x in w])


@E.kind("figure", 2, [("\\frac{5 + i}{1 - i}", ["\\frac{(5 + i)(1 + i)}{(1 - i)(1 + i)}", "\\frac{5 + 5i + i + i^2}{1 - i^2}", "\\frac{6 + 6i}{2}", "3 + 3i"], 3, ("$5 + 5i + i + i^2 = 4 + 6i$", "$5 + 5i + i + i^2 = 4 + 6i$"), (5, 1), (1, -1), (2, 3)),
                      ("\\frac{4 + 7i}{2 + i}", ["\\frac{(4 + 7i)(2 - i)}{(2 + i)(2 - i)}", "\\frac{8 - 4i + 14i - 7i^2}{4 - 1}", "\\frac{15 + 10i}{3}", "5 + \\frac{10}{3}i"], 2, ("$(2 + i)(2 - i) = 4 - i^2 = 5$", "$(2 + i)(2 - i) = 4 - i^2 = 5$"), (4, 7), (2, 1), (3, 2)),
                      ("\\frac{3 - i}{1 + 2i}", ["\\frac{(3 - i)(1 - 2i)}{(1 + 2i)(1 - 2i)}", "\\frac{3 - 6i - i + 2i^2}{1 - 4i^2}", "\\frac{1 - 7i}{5}", "\\frac{1}{5} - 7i"], 4, ("$\\frac{1 - 7i}{5} = \\frac{1}{5} - \\frac{7}{5}i$", "$\\frac{1 - 7i}{5} = \\frac{1}{5} - \\frac{7}{5}i$"), (3, -1), (1, 2), (Q(1, 5), Q(-7, 5)))])
def _(e, st, k, fix, z, w, v):
    t = lambda a, b: table([a, b], [[f"${i}$", f"${s}$"] for i, s in enumerate(st, 1)])
    return P(f"Хүснэгтэд ${e}$ хуваалтыг дөрвөн алхмаар гүйцэтгэжээ. Эхний алдаа хэддүгээр алхамд гарсан бэ? Дугаарыг нь бичээрэй.{t('Алхам', 'Бичсэн нь')}", f"The table shows ${e}$ divided in four steps. In what step is the first mistake? Write its number.{t('Step', 'Written')}", f"${k}$",
             [(f"${i}$", "arith", ("Энэ алхам өмнөх бичлэгээсээ зөв гарсан.", "This step follows correctly from what stands before it.")) for i in range(1, 5) if i != k],
             (f"Зөв нь: {fix[0]}. Алдаа ${k}$ дугаартай алхамд байна.", f"Correct: {fix[1]}. The mistake is in step ${k}$."),
             ("Алхам бүрийг зөвхөн өмнөхтэй нь харьцуулаарай.", "Compare each step only with the one before it."), [eq(f"{ex(v)}*{ex(w)}", ex(z))])


@E.kind("multi-step", 3, [("+", 99, 3, "i^{99} = i^3 = -i"), ("+", 50, 2, "i^{50} = i^2 = -1"), ("-", 101, 3, "(-i)^{101} = -i^{101} = -i")])
def _(s, n, r, how):
    o = "-" if s == "+" else "+"
    q = "i" if s == "+" else "-i"
    f = f"\\frac{{1 {s} i}}{{1 {o} i}}"
    return P(f"$\\left({f}\\right)^{{{n}}}$-ийг хялбарчлаарай.", f"Simplify $\\left({f}\\right)^{{{n}}}$.", f"${UNITS[r]}$",
             [(f"${UNITS[(r + 2) % 4]}$", "sign"), (f"${UNITS[(r + 1) % 4]}$", "cycle"), (f"${UNITS[(r + 3) % 4]}$", "cycle")],
             (f"${f} = \\frac{{(1 {s} i)^2}}{{2}} = {q}$. ${how}$.",) * 2,
             ("Зэрэгт дэвшүүлэхээс өмнө хаалтан доторх хуваалтыг хийгээрэй.", "Do the division inside the bracket before the power."), [f"Eq(simplify(((1 {s} I)/(1 {o} I)) - ({q.replace('i', 'I')})), 0)", f"Eq(({q.replace('i', 'I')})**{n}, {UNITS[r].replace('i', 'I')})"])


@E.kind("modelling", 2, [((5, 5), (3, -1)), ((2, 1), (3, 4)), ((3, -1), (2, 5))])
def _(I, Z):
    U = mul(I, Z)
    n = Z[0] ** 2 + Z[1] ** 2
    bad = mul(U, Z)
    return P(f"Инженерүүд хувьсах гүйдлийн хэлхээг комплекс тоогоор тооцдог: $U = I \\cdot Z$. Хүчдэл $U = {co(*U)}$ вольт, комплекс эсэргүүцэл $Z = {co(*Z)}$ ом. $I$ гүйдлийг ампераар, $a + bi$ хэлбэрээр олоорой.", f"Engineers describe an alternating current circuit with complex numbers: $U = I \\cdot Z$. The voltage is $U = {co(*U)}$ volts and the impedance is $Z = {co(*Z)}$ ohms. Find the current $I$ in amperes in the form $a + bi$.", C(I),
             [(C(bad), "arith", ("$U$-г $Z$-ээр үржүүлжээ. Хуваах ёстой.", "$U$ was multiplied by $Z$. It has to be divided.")), (C((I[0] * n, I[1] * n)), "not-divided", (f"Энэ нь зөвхөн хүртвэр. Хуваарь нь ${n}$.", f"That is only the numerator. The denominator is ${n}$.")), (C((I[0], -I[1])), "conj")],
             (f"$I = \\frac{{U}}{{Z}} = \\frac{{({co(*U)})({co(Z[0], -Z[1])})}}{{{n}}} = {co(*I)}$.",) * 2,
             ("Томьёоноос $I$-г илэрхийлээрэй.", "Solve the formula for $I$."), [eq(f"{ex(I)}*{ex(Z)}", ex(U))])


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Квадрат тэгшитгэл", "Quadratic equations"),
          ("$D < 0$ үед бодит коэффициенттэй тэгшитгэл хосмог хоёр язгууртай.", "When $D < 0$ an equation with real coefficients has two conjugate roots."),
          ("Комплекс язгуурыг олох, язгуураар нь тэгшитгэл байгуулах, график ба параметртэй холбох.", "Find complex roots, build an equation from its roots, and connect roots with graphs and parameters."),
          ("$\\sqrt{D}$-г $i$-ээр бичээд хоёр гишүүнийг хоёуланг нь $2a$-д хуваагаарай.", "Write $\\sqrt{D}$ with $i$ and divide both terms by $2a$."))


@FF.kind("direct", 1, [((3, 2),), ((-2, 5),), ((4, 1),)])
def _(z):
    a, b = z
    p, q = -2 * a, a * a + b * b
    return P(f"${quad(p, q)} = 0$ тэгшитгэлийн комплекс язгууруудыг олоорой.", f"Find the complex roots of ${quad(p, q)} = 0$.", f"${pm(a, b)}$",
             [(f"$x = {a-b},\\ {a+b}$", "real-roots"), (f"${pm(2*a, 2*b)}$", "not-divided", ("$2$-т хуваахаа мартжээ.", "The division by $2$ was forgotten.")), (f"${pm(-a, b)}$", "sign", ("Томьёонд $-b$ байна. Бодит хэсгийн тэмдэг эсрэг гарчээ.", "The formula has $-b$. The real part has the wrong sign."))],
             (f"$D = {p*p} - {4*q} = {p*p - 4*q}$. $x = \\frac{{{-p} \\pm {2*b}i}}{{2}} = {pm(a, b)[4:]}$.",) * 2,
             ("Дискриминантыг олоод сөрөг тооны язгуурыг $i$-ээр бичээрэй.", "Find the discriminant and write the root of the negative number with $i$."), [eq(f"{ex(z)}**2 + ({p})*{ex(z)} + {q}", "0")])


@FF.kind("find-the-mistake", 2, [(2, -2, 5), (5, -4, 1), (2, 6, 5)])
def _(a, p, q):
    D_ = p * p - 4 * a * q
    s = int(sp.sqrt(-D_))
    re_, im_ = Q(-p, 2 * a), Q(s, 2 * a)
    return P(f"Сараа ${quad(p, q, a)} = 0$ тэгшитгэлийг бодоод ${pm(re_, s)}$ гэж бичжээ. Дискриминант нь зөв, гэхдээ хариу нь буруу. Язгууруудыг зөв олоорой.", f"Saraa solved ${quad(p, q, a)} = 0$ and wrote ${pm(re_, s)}$. Her discriminant is right, but the answer is wrong. Find the correct roots.", f"${pm(re_, im_)}$",
             [(f"${pm(re_, s)}$", "not-divided", (f"Зөвхөн бодит хэсгийг {W(2*a, 'dat')} хуваажээ.", f"Only the real part was divided by ${2*a}$.")), (f"${pm(2*re_, 2*im_)}$", "arith", ("$2a$-д биш, $a$-д хуваажээ.", "The division was by $a$, not by $2a$.")), (f"${pm(-re_, im_)}$", "sign", ("Бодит хэсгийн тэмдэг эсрэг байна.", "The real part has the wrong sign."))],
             (f"$x = \\frac{{{-p} \\pm {s}i}}{{{2*a}}} = {pm(re_, im_)[4:]}$. Хоёр гишүүн хоёулаа хуваагдана.", f"$x = \\frac{{{-p} \\pm {s}i}}{{{2*a}}} = {pm(re_, im_)[4:]}$. Both terms are divided."),
             ("Томьёоны бутархайн зураас хүртвэрийн аль хэсгийг хамрах вэ?", "How much of the numerator does the fraction bar in the formula cover?"), [eq(f"{a}*{ex((re_, im_))}**2 + ({p})*{ex((re_, im_))} + {q}", "0")])


@FF.kind("reverse", 2, [((1, -3),), ((-4, 1),), ((5, 2),)])
def _(z):
    a, b = z
    p, q = -2 * a, a * a + b * b
    s = lambda x, y: f"$({x},\\ {y})$"
    return P(f"$p$, $q$ бодит тоо, $x^2 + px + q = 0$ тэгшитгэлийн нэг язгуур нь ${co(*z)}$. $(p,\\ q)$ хосыг олоорой.", f"$p$ and $q$ are real numbers, and one root of $x^2 + px + q = 0$ is ${co(*z)}$. Find the pair $(p,\\ q)$.", s(p, q),
             [(s(-p, q), "sign", ("$p$ нь язгууруудын нийлбэрийн эсрэг тоо.", "$p$ is the opposite of the sum of the roots.")), (s(p, a * a - b * b), "i2-plus", ("Хосмог хоёр тооны үржвэр $a^2 + b^2$.", "The product of two conjugates is $a^2 + b^2$.")), (s(-a, q), "arith", ("Язгууруудын нийлбэр $a$ биш, $2a$.", "The sum of the roots is $2a$, not $a$."))],
             (f"Нөгөө язгуур ${co(a, -b)}$. Нийлбэр ${2*a}$, үржвэр ${a*a} + {b*b} = {q}$. $p = {p}$, $q = {q}$.", f"The other root is ${co(a, -b)}$. The sum is ${2*a}$ and the product is ${a*a} + {b*b} = {q}$. $p = {p}$, $q = {q}$."),
             ("Коэффициентүүд бодит бол нөгөө язгуур нь ямар байх вэ?", "If the coefficients are real, what is the other root?"), [eq(f"{ex(z)}**2 + ({p})*{ex(z)} + {q}", "0")])


@FF.kind("reverse", 2, [(1, 9), (1, 25), (4, 1)])
def _(a, c):
    m_ = int(2 * sp.sqrt(a * c))
    e = f"{'' if a == 1 else a}x^2 + kx + {c} = 0"
    return P(f"$k$ бодит тоо. ${e}$ тэгшитгэл бодит язгуургүй байх $k$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"$k$ is a real number. Write all values of $k$ for which ${e}$ has no real roots, as a double inequality.", f"$-{m_} < k < {m_}$",
             [(f"$k < {m_}$", "sign", (f"$k < -{m_}$ үед ч $D > 0$ болно.", f"When $k < -{m_}$, $D > 0$ as well.")), (f"$-{m_} \\le k \\le {m_}$", "arith", (f"$k = {m_}$ үед $D = 0$, нэг бодит язгуур гарна.", f"When $k = {m_}$, $D = 0$ and there is one real root.")), (f"$-{m_*m_} < k < {m_*m_}$", "not-rooted")],
             (f"$D = k^2 - {4*a*c} < 0$, $k^2 < {m_*m_}$, иймд $-{m_} < k < {m_}$.", f"$D = k^2 - {4*a*c} < 0$, $k^2 < {m_*m_}$, so $-{m_} < k < {m_}$."),
             ("Дискриминант ямар тэмдэгтэй байх ёстой вэ?", "What sign must the discriminant have?"), [f"Eq({m_}**2 - 4*{a}*{c}, 0)", f"0 - 4*{a}*{c} < 0", f"({m_} + 1)**2 - 4*{a}*{c} > 0"])


@FF.kind("figure", 3, [(2, 1), (-1, 4), (1, 3)])
def _(h, v):
    s = sp.sqrt(v)
    im_ = "i" if v == 1 else f"{s}i" if s.is_Integer else f"i\\sqrt{{{v}}}"
    lo = f"${h - s},\\ {h + s}$" if s.is_Integer else f"$x = {h} \\pm \\sqrt{{{v}}}$"
    p, q = -2 * h, h * h + v
    fg = grid([(h, v)], curve(lambda x: (x - h) ** 2 + v, (h - 4, h + 4), (-1, 9)), x=(h - 5, h + 5) if h > 0 else (-6, 4), y=(-1, 9))
    return P("Зурагт $y = x^2 + px + q$ функцийн график, түүний оройг тэмдэглэжээ. $x^2 + px + q = 0$ тэгшитгэлийн комплекс язгууруудыг олоорой.", "The figure shows the graph of $y = x^2 + px + q$ with its vertex marked. Find the complex roots of $x^2 + px + q = 0$.", f"$x = {h} \\pm {im_}$",
             [(lo.replace("$", "$x = ", 1) if s.is_Integer else lo, "real-roots", ("График $x$ тэнхлэгийг огтлохгүй тул язгуур нь бодит биш. $i$ дутуу байна.", "The graph does not meet the $x$-axis, so the roots are not real. The $i$ is missing.")), (f"$x = {-h} \\pm {im_}$", "sign", ("Оройн $x$ координатыг тэмдэгтэй нь дахин уншаарай.", "Read the $x$ coordinate of the vertex again with its sign.")), (f"$x = {h} \\pm {v}i$" if v != 1 else f"$x = {v} \\pm {h}i$", "not-rooted" if v != 1 else "swap", ("Язгуур авахаа мартжээ.", "The square root was forgotten.") if v != 1 else ("Оройн хоёр координатыг сольжээ.", "The two coordinates of the vertex are swapped."))],
             (f"Орой $({h},\\ {v})$ тул $x^2 + px + q = (x {sg(-h)})^2 + {v}$. $(x {sg(-h)})^2 = -{v}$, $x = {h} \\pm {im_}$.", f"The vertex is $({h},\\ {v})$, so $x^2 + px + q = (x {sg(-h)})^2 + {v}$. $(x {sg(-h)})^2 = -{v}$, $x = {h} \\pm {im_}$."),
             ("Функцийг оройн хэлбэрт бичээрэй.", "Write the function in vertex form."), [f"Eq(expand(({h} + I*sqrt({v}))**2 + ({p})*({h} + I*sqrt({v})) + {q}), 0)"], fig=fg)


@FF.kind("compare", 2, [(-4, 13), (-2, 10), (6, 10)])
def _(p, q):
    s = -p
    v = s * s - 2 * q
    return P(f"${quad(p, q)} = 0$ тэгшитгэлийн комплекс язгуурууд нь $z$ ба $w$. $z^2 + w^2$-ийг олоорой.", f"The complex roots of ${quad(p, q)} = 0$ are $z$ and $w$. Find $z^2 + w^2$.", f"${v}$",
             [(f"${s*s}$", "middle", ("Энэ нь $(z + w)^2$. $2zw$-г хасна.", "That is $(z + w)^2$. Subtract $2zw$.")), (f"${s*s - q}$", "arith", ("$zw$-г нэг биш, хоёр удаа хасна.", "$zw$ is subtracted twice, not once.")), (f"${s*s + 2*q}$", "sign", ("$2zw$-г нэмэхгүй, хасна.", "$2zw$ is subtracted, not added."))],
             (f"$z + w = {s}$, $zw = {q}$. $z^2 + w^2 = (z + w)^2 - 2zw = {s*s} - {2*q} = {v}$.",) * 2,
             ("Язгууруудын нийлбэр, үржвэр хоёрыг ашиглавал тэгшитгэлийг бодох шаардлагагүй.", "With the sum and the product of the roots you do not have to solve the equation."), [f"Eq(expand(({sp.sstr(Q(s, 2))} + I*sqrt({sp.sstr(q - Q(s*s, 4))}))**2 + ({sp.sstr(Q(s, 2))} - I*sqrt({sp.sstr(q - Q(s*s, 4))}))**2), {v})"])


@FF.kind("multi-step", 3, [(1, (2, 3)), (2, (1, 1)), (-1, (3, 1))])
def _(r, z):
    a, b = z
    p, q = -2 * a, a * a + b * b
    x = sp.Symbol("x")
    e = sp.latex(sp.expand((x - r) * (x**2 + p * x + q))).replace("x^{3}", "x^3").replace("x^{2}", "x^2").replace(" x", "x").replace("+x", "+ x")
    return P(f"${e} = 0$ тэгшитгэлийн нэг язгуур нь ${r}$. Үлдсэн хоёр язгуурыг олоорой.", f"One root of ${e} = 0$ is ${r}$. Find the other two roots.", f"${pm(a, b)}$",
             [(f"${pm(-a, b)}$", "sign", ("Бодит хэсгийн тэмдэг эсрэг байна.", "The real part has the wrong sign.")), (f"${pm(2*a, 2*b)}$", "not-divided", ("$2$-т хуваахаа мартжээ.", "The division by $2$ was forgotten.")), (f"$x = {a-b},\\ {a+b}$", "real-roots")],
             (f"$(x {sg(-r)})$-{suffix(abs(r), 'dat')} хуваахад ${quad(p, q)}$ гарна. $D = {p*p - 4*q}$, ${pm(a, b)}$.", f"Dividing by $(x {sg(-r)})$ gives ${quad(p, q)}$. $D = {p*p - 4*q}$, ${pm(a, b)}$."),
             (f"Олон гишүүнтийг $(x {sg(-r)})$-{suffix(abs(r), 'dat')} хуваагаарай.", f"Divide the polynomial by $(x {sg(-r)})$."), [f"Eq(expand(({ex(z)} - ({r}))*({ex(z)}**2 + ({p})*{ex(z)} + {q})), 0)", f"Eq({sp.sstr(sp.expand((x - r) * (x**2 + p * x + q))).replace('x', '(' + str(r) + ')')}, 0)"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Комплекс хавтгай", "The complex plane"),
         ("$a + bi$ тоог $(a,\\ b)$ цэгээр дүрсэлнэ. Хэвтээ нь бодит, босоо нь хуурмаг тэнхлэг.", "The number $a + bi$ is the point $(a,\\ b)$. The horizontal axis is real and the vertical axis is imaginary."),
         ("Цэгээс тоог унших, нэмэхийг шилжүүлэлт, $i$-ээр үржүүлэхийг дөрөвний нэг эргэлт гэж харах.", "Read numbers from points, and see addition as a shift and multiplication by $i$ as a quarter turn."),
         ("Цэгийн координатыг эхлээд комплекс тоо болгож бичээрэй.", "First write the coordinates of each point as a complex number."))


@G.kind("figure", 1, [((2, 1), (-1, 3)), ((3, -2), (1, 2)), ((-2, -1), (2, -3))])
def _(z, w):
    v = mul(z, w)
    bad = mul(z[::-1], w[::-1])
    return P("$A$, $B$ цэгүүд комплекс хавтгайд харгалзан $z$, $w$ тоог дүрсэлнэ. $z \\cdot w$-г $a + bi$ хэлбэрээр олоорой.", "On the complex plane the points $A$ and $B$ show the numbers $z$ and $w$ in that order. Find $z \\cdot w$ in the form $a + bi$.", C(v),
             [(C(bad), "swap", ("Цэгийн эхний координат нь бодит хэсэг.", "The first coordinate of a point is the real part.")), (C((z[0] * w[0], z[1] * w[1])), "middle", ("Координатуудыг тус тусад нь үржүүлж болохгүй.", "The coordinates cannot be multiplied separately.")), (C((z[0] + w[0], z[1] + w[1])), "arith", ("Энэ нь нийлбэр.", "That is the sum."))],
             (f"$z = {co(*z)}$, $w = {co(*w)}$. $zw = {co(*v)}$.",) * 2,
             ("Цэг бүрийн бодит ба хуурмаг хэсгийг уншаарай.", "Read the real and the imaginary part of each point."), [eq(f"{ex(z)}*{ex(w)}", ex(v))], fig=grid([(*z, "A"), (*w, "B")], x=(-5, 5), y=(-5, 5)))


@G.kind("figure", 2, [((4, 1), (2, 4)), ((-1, 3), (3, 2)), ((3, -2), (1, -5))])
def _(a, b):
    v = (b[0] - a[0], b[1] - a[1])
    return P("$O$ нь эх цэг, $OABC$ нь параллелограмм. Зурагт түүний $OA$, $AB$ талыг зуржээ. $C$ оройд харгалзах комплекс тоог $a + bi$ хэлбэрээр олоорой.", "$O$ is the origin and $OABC$ is a parallelogram. The figure shows its sides $OA$ and $AB$. Find the complex number at the vertex $C$, in the form $a + bi$.", C(v),
             [(C((a[0] + b[0], a[1] + b[1])), "sign", ("$C$ нь $A$ ба $B$-гийн нийлбэр биш. $B$ нь $A$ ба $C$-гийн нийлбэр.", "$C$ is not the sum of $A$ and $B$. $B$ is the sum of $A$ and $C$.")), (C((-v[0], -v[1])), "sign", ("Хасах дарааллыг сольжээ.", "The order of the subtraction is reversed.")), (C(v[::-1]), "swap")],
             (f"$A$: ${co(*a)}$, $B$: ${co(*b)}$. $OC$ нь $AB$-тэй тэнцүү бөгөөд параллель: $({co(*b)}) - ({co(*a)}) = {co(*v)}$.", f"$A$: ${co(*a)}$, $B$: ${co(*b)}$. $OC$ is equal and parallel to $AB$: $({co(*b)}) - ({co(*a)}) = {co(*v)}$."),
             ("$A$-аас $B$ хүртэл хэвтээ, босоо чиглэлд хэдэн нүд шилжих вэ?", "How many squares across and up is it from $A$ to $B$?"), [eq(f"{ex(a)} + {ex(v)}", ex(b))], fig=grid([(0, 0, "O"), (*a, "A"), (*b, "B")], [[(0, 0), a, b]]))


@G.kind("direct", 2, [((4, 1), 1), ((2, 5), -1), ((-3, 2), 1)])
def _(z, d):
    v = mul(z, (0, d))
    mn, en = ("эсрэг", "anticlockwise") if d > 0 else ("дагуу", "clockwise")
    u = "i" if d > 0 else "-i"
    return P(f"${co(*z)}$ тоонд харгалзах цэгийг эх цэгийг тойруулан цагийн зүүний {mn} $90^\\circ$ эргүүлэв. Очсон цэгт харгалзах комплекс тоог $a + bi$ хэлбэрээр олоорой.", f"The point of ${co(*z)}$ is turned $90^\\circ$ {en} about the origin. Find the complex number at the point it reaches, in the form $a + bi$.", C(v),
             [(C((-v[0], -v[1])), "sign", ("Эсрэг зүгт эргүүлжээ.", "It was turned the other way.")), (C((-z[0], -z[1])), "arith", ("Энэ нь $180^\\circ$-ын эргэлт.", "That is a turn of $180^\\circ$.")), (C((z[0], -z[1])), "conj", ("Энэ нь $x$ тэнхлэгийн хувьд тэгш хэм, эргэлт биш.", "That is a reflection in the $x$-axis, not a turn."))],
             (f"Ийм эргэлт нь ${u}$-ээр үржүүлсэнтэй адил: ${u}({co(*z)}) = {co(*v)}$.", f"This turn is multiplication by ${u}$: ${u}({co(*z)}) = {co(*v)}$."),
             ("$i$-ээр үржүүлэхэд $1$ цэг хаашаа шилжих вэ?", "Where does the point $1$ go when it is multiplied by $i$?"), [eq(f"{ex(z)}*({d}*I)", ex(v))])


@G.kind("figure", 3, [((2, 1), (0, 2)), ((1, -2), (0, 3)), ((3, 1), (1, 1))])
def _(a, m_):
    b = mul(a, m_)
    inv = div(a, b)
    n = a[0] ** 2 + a[1] ** 2
    return P("Комплекс хавтгайд $A$, $B$ цэгийг өгчээ. $A$ цэгийн тоог $w$-ээр үржүүлэхэд $B$ цэгийн тоо гарна. $w$-г олоод хамгийн хялбар хэлбэрээр бичээрэй.", "The points $A$ and $B$ are given on the complex plane. Multiplying the number at $A$ by $w$ gives the number at $B$. Find $w$ in its simplest form.", C(m_),
             [(C((b[0] - a[0], b[1] - a[1])), "arith", ("Энэ нь ялгавар. $w$-г хуваалтаар олно.", "That is the difference. $w$ is found by division.")), (C(inv), "swap", ("Хуваах дарааллыг сольжээ. $B$-гийн тоог $A$-гийнхад хуваана.", "The order of the division is reversed. Divide the number at $B$ by the one at $A$.")), (C((m_[0], -m_[1])), "conj")],
             (f"$w = \\frac{{{co(*b)}}}{{{co(*a)}}} = \\frac{{({co(*b)})({co(a[0], -a[1])})}}{{{n}}} = {co(*m_)}$.",) * 2,
             ("Хоёр тоог зургаас уншаад тэгшитгэл бичээрэй.", "Read the two numbers from the figure and write an equation."), [eq(f"{ex(a)}*{ex(m_)}", ex(b))], fig=grid([(*a, "A"), (*b, "B")]))


@G.kind("explain", 3, [("5", 25, 12, "$\\pm 5$, $\\pm 5i$ дөрвөн тоо, $3$ ба $4$-ийг агуулсан найман тоо", "the four numbers $\\pm 5$, $\\pm 5i$ and the eight numbers with $3$ and $4$", (3, 4), [(4, "Зөвхөн тэнхлэг дээрхийг тоолжээ.", "Only the ones on the axes were counted."), (8, "Тэнхлэг дээрх тоонуудыг орхижээ.", "The numbers on the axes were left out."), (3, "Тэмдгүүдийг бүрэн тооцоогүй байна. Жишээ нь $3 + 4i$, $-3 + 4i$ хоёр өөр тоо.", "Not every choice of signs is counted. For example, $3 + 4i$ and $-3 + 4i$ are different numbers.")]),
                       ("\\sqrt{10}", 10, 8, "$1$ ба $3$-ыг хоёр дарааллаар, бүх тэмдэгтэй нь: $2 \\cdot 4$ тоо", "$1$ and $3$ in both orders with every choice of signs: $2 \\cdot 4$ numbers", (1, 3), [(4, "$1$ ба $3$-ын байрыг сольж болохыг мартжээ.", "It was forgotten that $1$ and $3$ can be swapped."), (2, "Тэмдгүүдийг тооцоогүй байна.", "The signs were not considered."), (12, "Тэнхлэг дээр ийм тоо байхгүй.", "There are no such numbers on the axes.")]),
                       ("2\\sqrt{2}", 8, 4, "$2$ ба $2$ тоог бүх тэмдэгтэй нь: $4$ тоо", "$2$ and $2$ with every choice of signs: $4$ numbers", (2, 2), [(8, "$2$ ба $2$-ын байрыг солиход шинэ тоо гарахгүй.", "Swapping $2$ and $2$ gives nothing new."), (1, "Тэмдгүүдийг тооцоогүй байна.", "The signs were not considered."), (2, "Хоёр хэсгийн тэмдэг тус тусдаа өөрчлөгдөж болно.", "The signs of the two parts can change independently.")])])
def _(r, n, v, how, howe, ab, w):
    return P(f"$a$, $b$ бүхэл тоо бөгөөд $|a + bi| = {r}$ байх хэдэн $a + bi$ тоо байдаг вэ?", f"How many numbers $a + bi$ with integers $a$ and $b$ satisfy $|a + bi| = {r}$?", f"${v}$",
             [(f"${x}$", "arith", (f, g)) for x, f, g in w],
             (f"$a^2 + b^2 = {n}$. Тохирох нь: {how}. Нийт ${v}$.", f"$a^2 + b^2 = {n}$. These fit: {howe}. In all ${v}$."),
             (f"Хоёр бүхэл тооны квадратын нийлбэр {W(n, 'nom') if False else f'${n}$'} болох бүх аргыг олоорой.", f"Find every way to write ${n}$ as a sum of two squares of integers."), [f"Eq({ab[0]}**2 + {ab[1]}**2, {n})", f"Eq({sum(1 for i in range(-6, 7) for j in range(-6, 7) if i*i + j*j == n)}, {v})"])


@G.kind("multi-step", 3, [((3, 1),), ((2, -1),), ((-1, 4),)])
def _(a):
    c = mul(a, (0, 1))
    b = (a[0] + c[0], a[1] + c[1])
    return P(f"$O$ эх цэг, $OABC$ квадратын оройнуудыг цагийн зүүний эсрэг дарааллаар нэрлэжээ. $A$ оройд ${co(*a)}$ тоо харгалзана. $B$ оройд харгалзах комплекс тоог $a + bi$ хэлбэрээр олоорой.", f"$O$ is the origin, and the vertices of the square $OABC$ are named anticlockwise. The number at $A$ is ${co(*a)}$. Find the complex number at $B$, in the form $a + bi$.", C(b),
             [(C(c), "arith", ("Энэ нь $C$ оройн тоо.", "That is the number at $C$.")), (C((a[0] - c[0], a[1] - c[1])), "sign", ("Квадратыг нөгөө талд нь зуржээ.", "The square was drawn on the other side.")), (C((2 * a[0], 2 * a[1])), "arith", ("$OB$ нь $OA$-гийн үргэлжлэл биш, диагональ.", "$OB$ is a diagonal, not a continuation of $OA$."))],
             (f"$C$: $i({co(*a)}) = {co(*c)}$. $B$: $({co(*a)}) + ({co(*c)}) = {co(*b)}$.",) * 2,
             ("$OA$-г $90^\\circ$ эргүүлбэл $OC$ болно.", "Turning $OA$ by $90^\\circ$ gives $OC$."), [eq(f"{ex(a)}*(1 + I)", ex(b))])


@G.kind("multi-step", 2, [((3, 2),), ((-5, 1),), ((4, -3),)])
def _(z):
    a, b = abs(z[0]), abs(z[1])
    v = 4 * a * b
    return P(f"$z = {co(*z)}$. $z$, $\\bar z$, $-z$, $-\\bar z$ цэгүүд тэгш өнцөгтийн орой болно. Энэ тэгш өнцөгтийн талбайг олоорой.", f"$z = {co(*z)}$. The points $z$, $\\bar z$, $-z$ and $-\\bar z$ are the vertices of a rectangle. Find its area.", f"${v}$",
             [(f"${a*b}$", "arith", ("Энэ нь зөвхөн нэг мөчид байгаа хэсгийн талбай.", "That is the area of the part in one quadrant only.")), (f"${2*a*b}$", "arith", ("Хоёр тал хоёулаа координатаас хоёр дахин урт.", "Both sides are twice as long as the coordinates.")), (f"${4*(a+b)}$", "arith", ("Энэ нь периметр.", "That is the perimeter."))],
             (f"Талууд нь $2 \\cdot {a} = {2*a}$ ба $2 \\cdot {b} = {2*b}$. Талбай ${2*a} \\cdot {2*b} = {v}$.", f"The sides are $2 \\cdot {a} = {2*a}$ and $2 \\cdot {b} = {2*b}$. The area is ${2*a} \\cdot {2*b} = {v}$."),
             ("Дөрвөн цэгийг зураад талуудынх нь уртыг олоорой.", "Draw the four points and find the lengths of the sides."), [f"Eq(Abs({ex(z)} + {ex((z[0], -z[1]))})*Abs({ex(z)} - {ex((z[0], -z[1]))}), {v})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Алгебр, хавтгай, тэгшитгэлийг хослуулна.", "Algebra, the plane and equations work together here."),
         ("Комплекс тооны хэд хэдэн санааг нэг бодлогод холбох.", "Connect several ideas about complex numbers in one problem."),
         ("Алгебраар эхлэх үү, зургаар эхлэх үү гэдгээ эхлээд бодоорой.", "Decide first whether to start with algebra or with a picture."))

TRUTH = {"a": ("үргэлж үнэн", "always true"), "s": ("заримдаа үнэн", "sometimes true"), "n": ("хэзээ ч үнэн биш", "never true")}


@H.kind("explain", 2, [("$z + \\bar z$ нь бодит тоо", "$z + \\bar z$ is a real number", "a"), ("$z^2$ нь бодит тоо", "$z^2$ is a real number", "s"), ("$z \\cdot \\bar z$ нь сөрөг тоо", "$z \\cdot \\bar z$ is a negative number", "n")])
def _(mn, en, k):
    why = {"a": ("$(a + bi) + (a - bi) = 2a$, энэ нь ямагт бодит.", "$(a + bi) + (a - bi) = 2a$, which is always real."),
           "s": ("$i^2 = -1$ бодит, харин $(1 + i)^2 = 2i$ бодит биш.", "$i^2 = -1$ is real, but $(1 + i)^2 = 2i$ is not."),
           "n": ("$z \\cdot \\bar z = a^2 + b^2$, квадратуудын нийлбэр сөрөг байж чадахгүй.", "$z \\cdot \\bar z = a^2 + b^2$, and a sum of squares cannot be negative.")}[k]
    ck = {"a": ["Eq(im(expand((3 + 5*I) + (3 - 5*I))), 0)"], "s": ["Eq(I**2, -1)", "Eq(expand((1 + I)**2), 2*I)"], "n": ["Eq(expand((3 + 5*I)*(3 - 5*I)), 34)"]}[k]
    fb = {"a": ("Тохирохгүй $z$ олдох уу? $1$, $i$, $1 + i$ дээр шалгаарай.", "Is there a $z$ that fails? Test $1$, $i$ and $1 + i$."), "s": ("$z = a + bi$ гэж бичээд ерөнхийд нь тооцоолоорой.", "Write $z = a + bi$ and work it out in general."), "n": ("Тохирох $z$ олдох уу? $1$, $i$, $1 + i$ дээр шалгаарай.", "Is there a $z$ that fits? Test $1$, $i$ and $1 + i$.")}
    return P(f"$z$ нь дурын комплекс тоо. «{mn}» гэсэн өгүүлбэр үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"$z$ is any complex number. Is the sentence “{en}” always true, sometimes true or never true?", TRUTH[k],
             [(TRUTH[j], "test-it", fb[j]) for j in "asn" if j != k] + [(("зөвхөн $z = 0$ үед үнэн", "only true when $z = 0$"), "test-it", ("$z = 0$ үед $z \\cdot \\bar z = 0$. $0$ нь сөрөг тоо биш.", "When $z = 0$, $z \\cdot \\bar z = 0$, and $0$ is not a negative number.") if k == "n" else ("$z = 0$-ээс өөр тоон дээр ч шалгаарай.", "Test numbers other than $z = 0$ too."))],
             why, ("$z = a + bi$ гэж орлуулаарай.", "Substitute $z = a + bi$."), ck)


@H.kind("reverse", 3, [(-2, "5", 25), (6, "\\sqrt{13}", 13), (-4, "3", 9)])
def _(p, r, k):
    e = f"x^2 {'-' if p < 0 else '+'} {abs(p)}x + k = 0"
    return P(f"$k$ бодит тоо. ${e}$ тэгшитгэл бодит язгуургүй, комплекс язгуур бүрийнх нь модул ${r}$. $k$-г олоорой.", f"$k$ is a real number. The equation ${e}$ has no real roots, and each of its complex roots has modulus ${r}$. Find $k$.", f"${k}$",
             [(f"${r}$", "not-rooted", ("$k$ нь модул өөрөө биш, модулын квадрат.", "$k$ is the square of the modulus, not the modulus itself.")), (f"${-k}$", "sign", ("Хосмог хоёр тооны үржвэр сөрөг байж чадахгүй.", "The product of two conjugates cannot be negative.")), (f"${k - Q(p*p, 4)}$", "arith", ("Энэ нь зөвхөн хуурмаг хэсгийн квадрат.", "That is only the square of the imaginary part."))],
             (f"Язгуурууд нь хосмог тул үржвэр нь $z \\cdot \\bar z = |z|^2 = {k}$. Үржвэр нь $k$-тай тэнцүү.", f"The roots are conjugates, so their product is $z \\cdot \\bar z = |z|^2 = {k}$. The product is equal to $k$."),
             ("Язгууруудын үржвэр тэгшитгэлийн аль коэффициенттэй тэнцүү вэ?", "What coefficient of the equation is the product of the roots?"), [f"{p*p} - 4*{k} < 0", f"Eq(Abs({sp.sstr(Q(-p, 2))} + I*sqrt({k} - {sp.sstr(Q(p*p, 4))})), sqrt({k}))"])


@H.kind("reverse", 2, [(3, -7, 4), (2, 0, 2), (5, 16, 3)])
def _(a, r, k):
    return P(f"$({a} + ki)^2$ тооны бодит хэсэг ${r}$ байх бүх бодит $k$-г олоорой.", f"Find all real numbers $k$ for which the real part of $({a} + ki)^2$ is ${r}$.", f"$k = \\pm {k}$",
             [(f"$k = {k}$", "sign", ("Квадрат нь адил хоёр тоо бий. Нөгөөг нь ч бичээрэй.", "Two numbers have the same square. Write the other one too.")), (f"$k = \\pm {k*k}$", "not-rooted"), (f"$k = \\pm {a*a}$", "test-it"), (f"$k = \\pm {a*a + k*k}$", "test-it")],
             (f"Бодит хэсэг нь ${a*a} - k^2 = {r}$, $k^2 = {k*k}$, иймд $k = \\pm {k}$.", f"The real part is ${a*a} - k^2 = {r}$, $k^2 = {k*k}$, so $k = \\pm {k}$."),
             ("Квадратыг задлаад $i$-гүй гишүүдийг ялгаарай.", "Expand the square and pick out the terms without $i$."), [f"Eq(re(expand(({a} + {k}*I)**2)), {r})", f"Eq(re(expand(({a} - {k}*I)**2)), {r})"])


@H.kind("figure", 2, [((3, 1), 35), ((-2, 1), 50), ((1, 4), 81)])
def _(z, n):
    q, r = divmod(n, 4)
    u = [(1, 0), (0, 1), (-1, 0), (0, -1)][r]
    v = mul(z, u)
    o = [mul(z, t) for t in ((1, 0), (0, 1), (-1, 0), (0, -1))]
    return P(f"Дэлгэц дээрх цэг $A$-аас эхэлж хөдөлнө. Алхам бүрд цэгийн комплекс тоог $i$-ээр үржүүлж, гарсан тооны цэг рүү шилжинэ. ${n}$ алхмын дараа цэг ямар комплекс тоон дээр байх вэ? {FORM[0]}", f"A dot on a screen starts at $A$. In every step its complex number is multiplied by $i$ and the dot moves to the result. At what complex number is the dot after ${n}$ steps? {FORM[1]}", C(v),
             [(C(x), "cycle", ("Дөрвөн алхам тутамд цэг эхэлсэн байрандаа буцаж ирнэ. Үлдэх алхмын тоог дахин олоорой.", "Every four steps the dot is back at the start. Find again how many steps are left.")) for x in o if x != v],
             (f"$i^4 = 1$, ${n} = 4 \\cdot {q} + {r}$. $i^{{{n}}} = {co(*u)}$, $A$ нь ${co(*z)}$ тул хариу ${co(*v)}$.", f"$i^4 = 1$, ${n} = 4 \\cdot {q} + {r}$. $i^{{{n}}} = {co(*u)}$ and $A$ is ${co(*z)}$, so the answer is ${co(*v)}$."),
             ("Дөрвөн алхмын дараа цэг хаана байх вэ?", "Where is the dot after four steps?"), [eq(f"{ex(z)}*I**{n}", ex(v))], fig=grid([(*z, "A")], x=(-5, 5), y=(-5, 5)))


@H.kind("figure", 3, [(((1, 1), (4, 1), (1, 3)), (0, 2), 3), (((-2, -1), (2, -1), (0, 2)), (0, 3), 6), (((-3, -2), (2, -2), (2, 2)), (0, -2), 10)])
def _(T, m_, a):
    k = abs(m_[1])
    v = a * k * k
    return P(f"Зурагт $ABC$ гурвалжинг комплекс хавтгайд өгчээ. Орой бүрийн комплекс тоог ${co(*m_)}$-ээр үржүүлэхэд шинэ гурвалжин гарна. Шинэ гурвалжны талбайг олоорой.", f"The figure shows triangle $ABC$ on the complex plane. The number at every vertex is multiplied by ${co(*m_)}$, which gives a new triangle. Find the area of the new triangle.", f"${v}$",
             [(f"${a}$", "arith", ("Энэ нь анхны гурвалжны талбай. Үржүүлэхэд хэмжээ нь ч өөрчлөгдөнө.", "That is the area of the first triangle. The multiplication changes the size too.")), (f"${a*k}$", "arith", (f"Талууд ${k}$ дахин уртасна. Талбай үүнээс олон дахин өснө.", f"The sides become ${k}$ times as long. The area grows by more than that.")), (f"${2*v}$", "arith", ("Гурвалжны талбайн $\\frac{1}{2}$-ийг мартжээ.", "The $\\frac{1}{2}$ in the area of a triangle was forgotten."))],
             (f"Анхны талбай ${a}$. ${co(*m_)}$-ээр үржүүлэхэд гурвалжин $90^\\circ$ эргэж, талууд ${k}$ дахин уртасна. Талбай $k^2 = {k*k}$ дахин өснө: ${a} \\cdot {k*k} = {v}$.".replace("$k^2 = ", f"${k}^2 = "), f"The first area is ${a}$. Multiplying by ${co(*m_)}$ turns the triangle by $90^\\circ$ and makes its sides ${k}$ times as long. The area grows ${k}^2 = {k*k}$ times: ${a} \\cdot {k*k} = {v}$."),
             ("Үржүүлэхэд талуудын урт хэрхэн өөрчлөгдөх вэ?", "What does the multiplication do to the lengths of the sides?"), [f"Eq(Abs(im(expand((({T[1][0]-T[0][0]}) - ({T[1][1]-T[0][1]})*I)*(({T[2][0]-T[0][0]}) + ({T[2][1]-T[0][1]})*I))))/2, {a})", f"Eq({a}*Abs({m_[1]}*I)**2, {v})"],
             fig=grid([(*T[0], "A"), (*T[1], "B"), (*T[2], "C")], [[*T, T[0]]], x=(-5, 5), y=(-5, 5)))


@H.kind("figure", 3, [(1, 100), (-1, 50), (1, 75)])
def _(s, n):
    seq = [(0, 0)]
    for _ in range(6):
        q = mul(seq[-1], seq[-1])
        seq.append((q[0], q[1] + s))
    v = seq[2] if n % 2 == 0 else seq[3]
    c = co(0, s)
    t = table(["$n$", "$0$", "$1$", "$2$"], [["$z_n$", *[C(z) for z in seq[:3]]]])
    return P(f"$z_0 = 0$ бөгөөд дараагийн гишүүн бүрийг $z_{{n+1}} = z_n^2 {'+' if s > 0 else '-'} i$ дүрмээр олно. Хүснэгтэд эхний гурвыг өгчээ. $z_{{{n}}}$ гишүүнийг олоорой.{t}", f"$z_0 = 0$ and every next term comes from the rule $z_{{n+1}} = z_n^2 {'+' if s > 0 else '-'} i$. The table gives the first three. Find $z_{{{n}}}$.{t}", C(v),
             [(C(seq[3] if n % 2 == 0 else seq[2]), "cycle", ("Тэгш, сондгой дугаартай гишүүдийг сольжээ.", "The terms with even and odd numbers are swapped.")), ("$0$", "cycle", ("$0$ зөвхөн эхэнд гарна, дараа нь давтагдахгүй.", "$0$ appears only at the start and does not come back.")), (C(seq[1]), "cycle", ("Энэ утга зөвхөн $z_1$ дээр гарна. Давталт $z_2$-оос эхэлнэ.", "This value is only $z_1$. The repetition starts at $z_2$."))],
             (f"$z_3 = {co(*seq[3])}$, $z_4 = {co(*seq[4])} = z_2$. $z_2$-оос хойш хоёр утга ээлжилнэ. ${n}$ {'тэгш' if n % 2 == 0 else 'сондгой'} тул $z_{{{n}}} = {co(*v)}$.", f"$z_3 = {co(*seq[3])}$ and $z_4 = {co(*seq[4])} = z_2$. From $z_2$ on two values take turns. ${n}$ is {'even' if n % 2 == 0 else 'odd'}, so $z_{{{n}}} = {co(*v)}$."),
             ("$z_3$, $z_4$, $z_5$-ыг бодоод давталтыг олоорой.", "Work out $z_3$, $z_4$ and $z_5$ and look for a repetition."), [eq(f"{ex(seq[2])}**2 + ({s})*I", ex(seq[3])), eq(f"{ex(seq[3])}**2 + ({s})*I", ex(seq[2]))])


@H.kind("compare", 3, [((3, 4), 5), ((4, -3), 5), ((5, 12), 13)])
def _(z, r):
    a, b = Q(z[0], r), Q(z[1], r)
    v = 2 * a
    return P(f"$z = {co(a, b)}$ бол $z + \\frac{{1}}{{z}}$-ийг олоорой.", f"If $z = {co(a, b)}$, find $z + \\frac{{1}}{{z}}$.", f"${rat(v)}$",
             [(C((0, 2 * b)), "sign", ("Энэ нь $z - \\frac{1}{z}$.", "That is $z - \\frac{1}{z}$.")), (C((a + 1 / a, b + 1 / b)), "arith", ("Хэсэг тус бүрийг урвуулж болохгүй. $\\frac{1}{z}$-ийг хосмогоор нь олно.", "The parts cannot be inverted separately. Find $\\frac{1}{z}$ with the conjugate.")), (C((2 * a, 2 * b)), "conj", ("$\\frac{1}{z}$ нь $z$-тэй биш, $\\bar z$-тэй тэнцүү.", "$\\frac{1}{z}$ is equal to $\\bar z$, not to $z$."))],
             (f"$|z|^2 = {rat(a*a)} + {rat(b*b)} = 1$, иймд $\\frac{{1}}{{z}} = \\frac{{\\bar z}}{{|z|^2}} = \\bar z$. $z + \\bar z = 2 \\cdot {rat(a)} = {rat(v)}$.", f"$|z|^2 = {rat(a*a)} + {rat(b*b)} = 1$, so $\\frac{{1}}{{z}} = \\frac{{\\bar z}}{{|z|^2}} = \\bar z$. $z + \\bar z = 2 \\cdot {rat(a)} = {rat(v)}$."),
             ("Эхлээд $|z|$-ийг олоорой.", "Find $|z|$ first."), [eq(f"{ex((a, b))}*({sp.sstr(v)} - {ex((a, b))})", "1")])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Бодохоосоо өмнө бүтцийг нь хайгаарай.", "Look for the structure before you calculate."),
         ("Комплекс тооны олон санааг шинэ нөхцөлд хослуулах.", "Combine many ideas about complex numbers in a new situation."),
         ("Жижиг тохиолдлыг эхлээд туршаад, дараа нь ерөнхий бүтцийг олоорой.", "Try a small case first, then find the general structure."))


@X.kind("multi-step", 4, [(20,), (40,), (100,)])
def _(n):
    v = (n // 2, -n // 2)
    return P(f"$i + 2i^2 + 3i^3 + 4i^4 + \\ldots + {n}i^{{{n}}}$ нийлбэрийг $a + bi$ хэлбэрээр олоорой.", f"Find the sum $i + 2i^2 + 3i^3 + 4i^4 + \\ldots + {n}i^{{{n}}}$ in the form $a + bi$.", C(v),
             [("$0$", "arith", ("Коэффициентүүд өсдөг тул дөрвөн гишүүний бүлэг $0$ болохгүй.", "The coefficients grow, so a group of four does not give $0$.")), (C((2, -2)), "arith", ("Энэ нь зөвхөн эхний дөрвөн гишүүний нийлбэр.", "That is the sum of the first four terms only.")), (C((v[0], -v[1])), "conj")],
             (f"$i - 2 - 3i + 4 = 2 - 2i$. Дараагийн дөрвөн гишүүний бүлэг бүр мөн $2 - 2i$ өгнө. Бүлгийн тоо ${n} \\div 4 = {n//4}$, нийлбэр ${n//4}(2 - 2i) = {co(*v)}$.", f"$i - 2 - 3i + 4 = 2 - 2i$. Each next group of four also gives $2 - 2i$. There are ${n} \\div 4 = {n//4}$ groups, so the sum is ${n//4}(2 - 2i) = {co(*v)}$."),
             ("Гишүүдийг дөрөв дөрвөөр нь бүлэглээрэй.", "Group the terms in fours."), ["Eq(expand((4*k+1)*I - (4*k+2) - (4*k+3)*I + (4*k+4)), 2 - 2*I)", eq(f"{n//4}*(2 - 2*I)", ex(v))])


@X.kind("reverse", 5, [(2,), (4,), (6,)])
def _(k):
    h = k // 2
    c = "" if h == 1 else h
    t = lambda a, b: f"$z = {a} \\pm {b}$"
    return P(f"$z^2 = {k}\\bar z$ тэгшитгэлийн бодит биш бүх шийдийг олоорой.", f"Find all solutions of $z^2 = {k}\\bar z$ that are not real.", t(-h, f"{c}i\\sqrt{{3}}"),
             [(t(h, f"{c}i\\sqrt{{3}}"), "sign", ("$2ab = -" + str(k) + "b$ тэгшитгэлээс $a$ сөрөг гарна.", "The equation $2ab = -" + str(k) + "b$ makes $a$ negative.")), (t(-h, f"{c}\\sqrt{{3}}"), "lost-i"), (t(-h, f"{3*h*h}i"), "not-rooted")],
             (f"$z = a + bi$, $b \\ne 0$. Хуурмаг хэсэг: $2ab = -{k}b$, $a = -{h}$. Бодит хэсэг: $a^2 - b^2 = {k}a$, $b^2 = {3*h*h}$.", f"$z = a + bi$ with $b \\ne 0$. Imaginary parts: $2ab = -{k}b$, $a = -{h}$. Real parts: $a^2 - b^2 = {k}a$, $b^2 = {3*h*h}$."),
             ("$z = a + bi$ гэж орлуулаад хоёр хэсгийг тэнцүүлээрэй. $b \\ne 0$.", "Substitute $z = a + bi$ and match the two parts. $b \\ne 0$."), [f"Eq(expand((-{h} + {h}*I*sqrt(3))**2 - {k}*(-{h} - {h}*I*sqrt(3))), 0)"])


@X.kind("multi-step", 5, [((3, 4), 8), ((8, 6), 18), ((5, 12), 18)])
def _(z, s):
    a, b = z
    r = s - a
    return P(f"$z + |z| = {s} + {b}i$ байх $z$ комплекс тоог $a + bi$ хэлбэрээр олоорой.", f"Find the complex number $z$ for which $z + |z| = {s} + {b}i$. {FORM[1]}", C(z),
             [(C((s, b)), "arith", ("$|z|$-ийг тооцоогүй байна.", "$|z|$ was ignored.")), (C((r, b)), "arith", (f"Энд бодит хэсэгт ${r}$ буюу модулыг бичжээ.", f"Here the modulus, ${r}$, was written as the real part.")), (C((-a, b)), "sign", ("Бодит хэсгийн тэмдэг эсрэг байна.", "The real part has the wrong sign."))],
             (f"$|z|$ бодит тул $b = {b}$ ба $\\sqrt{{a^2 + {b*b}}} = {s} - a$. Квадрат зэрэгт дэвшүүлбэл ${b*b} = {s*s} - {2*s}a$, $a = {a}$.", f"$|z|$ is real, so $b = {b}$ and $\\sqrt{{a^2 + {b*b}}} = {s} - a$. Squaring gives ${b*b} = {s*s} - {2*s}a$, $a = {a}$."),
             ("$|z|$ бодит тоо тул хуурмаг хэсэг нь шууд мэдэгдэнэ.", "$|z|$ is a real number, so the imaginary part is known at once."), [f"Eq({ex(z)} + Abs({ex(z)}), {s} + {b}*I)"])


PARTS = [A, B, CC, D, E, FF, G, H, X]
