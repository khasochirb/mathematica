# -*- coding: utf-8 -*-
"""Grade 7 · Rational number operations.

Skill: add, subtract, multiply and divide signed fractions and decimals, place
them on the number line, and choose the operation a story asks for.
What goes wrong: among negatives the bigger-looking one is called larger, sizes
are added when the signs differ, "two minuses make a plus" is used on a sum,
minus a negative loses its plus, the first fraction is flipped in a division.
Can do it: works a several-step signed calculation in the right order, predicts
the sign first, and says what the result means in the story.
"""
from decimal import Decimal

from bank_kit import big, br, dec, F, nline, P, Part, plane, rat, S, table, W, WHY
from sympy import Rational as Q
from sympy import ilcm

UNIT, PREFIX = "rational-number-operations", "g7-ra"
TITLE = ("Рационал тооны үйлдлүүд", "Rational Number Operations")
BLURB = ("Тэмдэгтэй энгийн болон аравтын бутархайг тоон шулуун дээр байрлуулах, жиших, нэмэх, хасах, үржүүлэх, хуваах, өгүүлбэртэй бодлогод хэрэглэх.",
         "Placing and comparing signed fractions and decimals, adding, subtracting, multiplying and dividing them, and using them in stories.")
MASTERY = {
    "skill": ("Тэмдэгтэй бутархай тоонуудыг жишиж, дөрвөн үйлдлийг зөв дарааллаар хийж, хариуны тэмдгийг урьдчилж хэлнэ.",
              "Compare signed fractions and decimals, carry out the four operations in the right order and predict the sign of the answer."),
    "mistakes": [
        ("Сөрөг тоонуудыг эерэг мэт жиших.", "Comparing negatives as if they were positive."),
        ("Тэмдэг өөр байхад абсолют утгуудыг нэмэх.", "Adding the sizes when the signs are different."),
        ("Үржүүлэхийн тэмдгийн дүрмийг нэмэхэд хэрэглэх.", "Using the sign rule for products on a sum."),
        ("Сөрөг тоог хасахдаа нэмэх болгож өөрчлөхгүй үлдээх.", "Not turning minus a negative into plus."),
        ("Хуваахдаа хуваагчийн оронд хуваагдагчийг урвуулах.", "Flipping the first fraction instead of the divisor."),
    ],
    "canDo": ("Хэд хэдэн үйлдэлтэй, тэмдэгтэй бутархайтай бодлогыг бодож, хариу нь юуг илэрхийлэхийг хэлнэ.",
              "Solve a problem with several operations on signed fractions and say what the result means."),
}
WHY.update({
    "sign-lost": ("Хариуны тэмдэг буруу байна.", "The sign of the answer is wrong."),
    "added-sizes": ("Тэмдэг өөр үед абсолют утгуудыг хасна, нэмэхгүй.", "When the signs differ, subtract the sizes, do not add them."),
    "subtracted-sizes": ("Тэмдэг ижил үед абсолют утгуудыг нэмнэ.", "When the signs are the same, add the sizes."),
    "minus-negative": ("Сөрөг тоог хасах нь эсрэг тоог нь нэмэхтэй адил.", "Subtracting a negative is adding its opposite."),
    "tops-and-bottoms": ("Хүртвэрийг хүртвэртэй, хуваарийг хуваарьтай нэмж болохгүй. Ерөнхий хуваарь олно.", "Tops and bottoms are not added separately. Find a common denominator."),
    "negatives-order": ("Сөрөг тоонуудаас тэгт ойр нь их.", "Among negatives the one nearer zero is larger."),
    "order-reversed": ("Дараалал урвуу байна.", "The order is reversed."),
    "wrong-integer": ("Ойролцоох бүхэл тооноос буруу тоолжээ.", "Counted from the wrong whole number."),
    "wrong-direction": ("Тоон шулуун дээр буруу зүг рүү явжээ.", "Moved the wrong way on the number line."),
    "end-value": ("Захын тоог буруу тоолжээ.", "An end value was counted wrongly."),
    "one-only": ("Зөвхөн нэг хариуг бичжээ, хоёр дахь нь дутуу.", "Only one of the two answers is given."),
    "wrong-operation": ("Үйлдлээ буруу сонгожээ.", "The wrong operation was used."),
    "flip-wrong": ("Зөвхөн хуваагчийг урвуулна.", "Only the divisor is flipped."),
    "not-flipped": ("Хуваагчийг урвуулаагүй байна.", "The divisor was not flipped."),
    "even-count": ("Сөрөг үржигдэхүүний тоог дахин тоолоорой.", "Count the negative factors again."),
    "order-of-operations": ("Үйлдлийн дараалал зөрчигдсөн байна.", "The order of operations was broken."),
    "sizes-only": ("Тэмдгийг орхиж, абсолют утгаар нь бодожээ.", "The signs were dropped and only the sizes were used."),
    "place-value": ("Аравтын орныг буруу тоолжээ.", "The decimal place was miscounted."),
    "missed-term": ("Нэг тоог орхисон байна.", "One of the numbers was left out."),
    "one-step-off": ("Нэг алхмаар зөрсөн байна.", "One step out."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-reason": ("Энэ нь энд гарсан алдаа биш.", "That is not the mistake made here."),
})


# --- numbers ----------------------------------------------------------------


def eq(*vs):
    """Options that are plain numbers."""
    return "$" + ",\\ ".join(rat(v) for v in vs) + "$"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Тоон шулуун ба эрэмбэ", "The number line and order"),
         ("Тоон шулуун дээр баруун талд байгаа тоо нь их.", "On the number line the number further right is larger."),
         ("Тэмдэгтэй бутархайг тоон шулуун дээр байрлуулж, жиших.", "Place signed fractions and decimals on the number line and compare them."),
         ("Сөрөг тоонуудаас тэгт ойр нь их.", "Among negative numbers the one nearer zero is larger."))


@A.kind("figure", 1, [(-2, 1, 4, Q(-5, 4)), (-1, 2, 3, Q(-2, 3)), (-3, 0, 2, Q(-5, 2))])
def _(lo, hi, d, v):
    f = v.p // v.q
    return P("$A$ цэгт харгалзах тоог бутархайгаар бичээрэй.", "Write the number at point $A$ as a fraction.", f"${rat(v)}$",
             [(f"${rat(-v)}$", "sign-lost", ("$A$ нь тэгийн зүүн талд байна.", "$A$ is to the left of zero.")), (f"${rat(f - (v - f))}$", "wrong-integer"), (f"${rat(v + 1)}$", "wrong-integer"), (f"${rat(v - Q(1, d))}$", "one-step-off")],
             (f"Нэгж хэрчмийг {W(d, 'dat')} хуваасан, нэг алхам нь ${F(1, d)}$. Тэгээс зүүн тийш ${-v*d}$ алхам: ${rat(v)}$.", f"Each unit is cut into ${d}$ parts, so one step is ${F(1, d)}$. Going left from zero takes ${-v*d}$ steps: ${rat(v)}$."),
             ("Хоёр бүхэл тооны хооронд хэдэн алхам байна вэ?", "How many steps are there between two whole numbers?"), [f"Eq(-{-v*d}*{S(Q(1, d))}, {S(v)})"], fig=nline(lo, hi, d, [("A", v)]))


@A.kind("compare", 1, [(Q(-7, 8), Q(-3, 4)), (Q(-2, 5), Q(-1, 2)), (Q(-5, 6), Q(-8, 9))])
def _(a, b):
    s, o = ("<", ">") if a < b else (">", "<")
    n = ilcm(a.q, b.q)
    x, y = a * n, b * n
    return P(f"$<$, $>$, $=$ тэмдгийн аль нь тохирох вэ? ${rat(a)}\\ \\square\\ {{{rat(b)}}}$", f"Which of $<$, $>$, $=$ goes in the box? ${rat(a)}\\ \\square\\ {{{rat(b)}}}$", f"${s}$",
             [(f"${o}$", "negatives-order"), ("$=$", "arith", ("Ерөнхий хуваарьт оруулбал хүртвэрүүд нь өөр.", "Over a common denominator the tops are different.")), (("жишиж болохгүй", "they cannot be compared"), "arith", ("Ямар ч хоёр рационал тоог жишиж болно.", "Any two rational numbers can be compared."))],
             (f"${rat(a)} = -{F(-x, n)}$, ${rat(b)} = -{F(-y, n)}$. ${x} {s} {y}$ тул ${rat(a)} {s} {rat(b)}$.", f"${rat(a)} = -{F(-x, n)}$ and ${rat(b)} = -{F(-y, n)}$. Since ${x} {s} {y}$, ${rat(a)} {s} {rat(b)}$."),
             ("Ерөнхий хуваарьт оруулаад аль нь тэгт ойр байгааг хараарай.", "Use a common denominator, then see which is nearer zero."), [f"{S(a)} {s} {S(b)}"])


@A.kind("reverse", 2, [(-1, Q(3, 4)), (1, Q(5, 3)), (-2, Q(5, 2))])
def _(c, d):
    a, b = c - d, c + d
    return P(f"Тоон шулуун дээр ${c}$ тооноос ${rat(d)}$ нэгж зайтай хоёр тоо бий. Тэднийг бутархайгаар бичээрэй.", f"Two numbers on the number line are ${rat(d)}$ units from ${c}$. Write them as fractions.", eq(a, b),
             [(eq(-d, d), "wrong-integer", (f"Зайг тэгээс биш, ${c}$ тооноос хэмжинэ.", f"Measure from ${c}$, not from zero.")), (eq(-b, b), "sign-lost"), (eq(a, -a), "sign-lost"), (eq(b, b + d), "wrong-direction")],
             (f"Зүүн тийш: ${c} - {rat(d)} = {rat(a)}$. Баруун тийш: ${c} + {rat(d)} = {rat(b)}$.", f"To the left: ${c} - {rat(d)} = {rat(a)}$. To the right: ${c} + {rat(d)} = {rat(b)}$."),
             ("Хоёр зүг рүү явж болно.", "You can go in two directions."), [f"Eq(Abs({S(a)} - ({c})), {S(d)})", f"Eq(Abs({S(b)} - ({c})), {S(d)})", f"Ne({S(a)}, {S(b)})"])


@A.kind("compare", 2, [(("-1.2", "-\\frac{5}{4}", "0.3", "-\\frac{1}{2}"), (Q(-6, 5), Q(-5, 4), Q(3, 10), Q(-1, 2))),
                       (("\\frac{2}{3}", "-0.7", "0.6", "-\\frac{3}{4}"), (Q(2, 3), Q(-7, 10), Q(3, 5), Q(-3, 4))),
                       (("-\\frac{9}{4}", "-2.3", "-\\frac{1}{5}", "-0.25"), (Q(-9, 4), Q(-23, 10), Q(-1, 5), Q(-1, 4)))])
def _(ts, vs):
    o = sorted(range(4), key=lambda i: vs[i])
    ln = lambda idx: "$" + " < ".join(ts[i] for i in idx) + "$"
    s = ", ".join(f"${t}$" for t in ts)
    return P(f"{s} тоонуудыг багаас нь их рүү $<$ тэмдгээр холбож бичээрэй.", f"Write {s} from least to greatest, joined by $<$.", ln(o),
             [(ln(o[::-1]), "order-reversed"), (ln(sorted(range(4), key=lambda i: abs(vs[i]))), "sizes-only"), (ln([o[1], o[0], o[2], o[3]]), "negatives-order"), (ln([o[0], o[1], o[3], o[2]]), "negatives-order", ("Сөрөг тоо эерэг тооноос үргэлж бага.", "A negative number is always less than a positive one.") if vs[o[2]] < 0 < vs[o[3]] else WHY["negatives-order"])],
             ("Бүгдийг аравтын бутархай болгоно: " + ", ".join(f"${t} = {float(v):.4g}$" for t, v in zip(ts, vs) if "frac" in t and v.q != 3) + (f", $\\frac{{2}}{{3}} \\approx 0.67$" if vs[0] == Q(2, 3) else "") + f". Дараалал: {ln(o)}.",
              "Turn everything into decimals: " + ", ".join(f"${t} = {float(v):.4g}$" for t, v in zip(ts, vs) if "frac" in t and v.q != 3) + (f", $\\frac{{2}}{{3}} \\approx 0.67$" if vs[0] == Q(2, 3) else "") + f". The order is {ln(o)}."),
             ("Бүгдийг нэг хэлбэрт оруулаарай.", "Put them all in one form."), [f"{S(vs[a])} < {S(vs[b])}" for a, b in zip(o, o[1:])])


@A.kind("reverse", 2, [("-3.5", "2.2", Q(-7, 2), Q(11, 5)), ("-\\frac{17}{4}", "-0.9", Q(-17, 4), Q(-9, 10)), ("-2", "\\frac{10}{3}", Q(-2), Q(10, 3))])
def _(l, r, a, b):
    ns = [n for n in range(-9, 10) if a < n < b]
    k = len(ns)
    s = ",\\ ".join(map(str, ns))
    return P(f"${l}$ ба ${r}$ хоёрын хооронд хэдэн бүхэл тоо байдаг вэ? Захын тоог оруулахгүй.", f"How many integers lie strictly between ${l}$ and ${r}$?", f"${k}$",
             [(f"${k+1}$", "end-value"), (f"${k-1}$", "end-value", ("Тоолохдоо нэгийг орхижээ. Тэг ч бүхэл тоо.", "One was missed. Zero is an integer too.") if 0 in ns else (f"Тоолохдоо нэгийг орхижээ. ${ns[0]}$ ч энэ завсарт орно.", f"One was missed. ${ns[0]}$ is in this interval too.")), (f"${k+2}$", "end-value")],
             (f"Эдгээр нь ${s}$, нийт ${k}$.", f"They are ${s}$, which makes ${k}$."), ("Хамгийн багаас нь эхэлж бичээрэй.", "List them starting from the smallest."),
             [f"{S(a)} < {ns[0]}", f"{ns[0]-1} <= {S(a)}", f"{ns[-1]} < {S(b)}", f"{ns[-1]+1} >= {S(b)}", f"Eq({ns[-1]} - ({ns[0]}) + 1, {k})"])


@A.kind("open", 3, [(Q(-3, 5), Q(-1, 2), 20), (Q(-2, 3), Q(-1, 2), 12), (Q(-3, 4), Q(-5, 8), 16)])
def _(a, b, n):
    v = (a + b) / 2
    assert v.q == n and (b - a) * n == 2
    return P(f"${rat(a)}$ ба ${rat(b)}$ хоёрын хооронд орших, хуваарь нь ${n}$ байх бутархайг олоорой.", f"Find the fraction with denominator ${n}$ that lies between ${rat(a)}$ and ${rat(b)}$.", f"${rat(v)}$",
             [(f"${rat(-v)}$", "sign-lost"), (f"$-{F(-a*n - 2 if a*n + 2 != b*n else -b*n - 1, n)}$", "negatives-order", ("Энэ нь хоёр тооны хооронд оршихгүй.", "This is not between the two numbers.")), (f"$-{F(-a*n + 1, n)}$", "negatives-order", ("Энэ нь хоёр тооны аль алинаас нь бага.", "This is smaller than both numbers.")), (f"$-{F(-a.p - b.p, a.q + b.q)}$", "tops-and-bottoms")],
             (f"${rat(a)} = -{F(-a*n, n)}$, ${rat(b)} = -{F(-b*n, n)}$. Хооронд нь ${rat(v)}$ байна.", f"${rat(a)} = -{F(-a*n, n)}$ and ${rat(b)} = -{F(-b*n, n)}$. Between them is ${rat(v)}$."),
             (f"Хоёуланг нь ${n}$ хуваарьтай болгоорой.", f"Rewrite both with denominator ${n}$."), [f"{S(a)} < {S(v)}", f"{S(v)} < {S(b)}"])


CITY = [("Улаангом", "Ulaangom"), ("Мөрөн", "Murun"), ("Ховд", "Khovd"), ("Даланзадгад", "Dalanzadgad")]


@A.kind("figure", 2, [("-21.4", "-19.8", "-21.9", "-12.5"), ("-8.6", "-9.1", "-8.75", "-9.05"), ("-1.3", "0.4", "-1.25", "0.35")])
def _(*t):
    v = [Q(x) for x in t]
    lo, hi = v.index(min(v)), v.index(max(v))
    s = sorted(range(4), key=lambda i: v[i])
    o = lambda i, j: (f"{CITY[i][0]}, {CITY[j][0]}", f"{CITY[i][1]}, {CITY[j][1]}")
    tb = lambda k: table([("Хот", "City")[k], *[c[k] for c in CITY]], [[("Температур", "Temperature")[k], *[f"${x}^\\circ$" for x in t]]])
    return P(f"Шөнийн температурыг хэмжжээ.{tb(0)}Хамгийн хүйтэн хот, дараа нь хамгийн дулаан хотыг бичээрэй.", f"These are night temperatures.{tb(1)}Write the coldest city, then the warmest.", o(lo, hi),
             [(o(hi, lo), "negatives-order" if v[hi] < 0 else "order-reversed"), (o(s[1], hi), "negatives-order"), (o(lo, s[2]), "arith", ("Аравтын орноор нь дахин жишээрэй.", "Compare them again place by place.") if int(v[s[2]]) == int(v[hi]) else (f"${t[hi]}$ нь ${t[s[2]]}$ тооноос тэгт ойр тул их.", f"${t[hi]}$ is nearer zero than ${t[s[2]]}$, so it is larger."))],
             (f"Хамгийн бага нь ${t[lo]}^\\circ$, хамгийн их нь ${t[hi]}^\\circ$.", f"The least is ${t[lo]}^\\circ$ and the greatest is ${t[hi]}^\\circ$."), ("Хамгийн бага тоо нь хамгийн хүйтэн.", "The smallest number is the coldest."),
             [f"Eq(Min({','.join(S(x) for x in v)}), {S(v[lo])})", f"Eq(Max({','.join(S(x) for x in v)}), {S(v[hi])})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Нэмэх", "Adding"),
         ("Тэмдэг ижил бол нэмнэ, өөр бол хасна. Том абсолют утгатай тооны тэмдгийг авна.", "Same signs: add. Different signs: subtract and keep the sign of the larger size."),
         ("Тэмдэгтэй энгийн болон аравтын бутархайг нэмэх.", "Add signed fractions and decimals."),
         ("Эхлээд хариуны тэмдгийг тогтооно, дараа нь тоог бодно.", "Decide the sign first, then work out the size."))


@B.kind("direct", 1, [(Q(-1, 4), Q(-1, 2)), (Q(-2, 3), Q(-1, 6)), (Q(-3, 10), Q(-2, 5))])
def _(a, b):
    n = ilcm(a.q, b.q)
    s = a + b
    return P(f"${rat(a)} + {br(b)}$ нийлбэрийг бутархайгаар бичээрэй.", f"Find ${rat(a)} + {br(b)}$ as a fraction.", f"${rat(s)}$",
             [(f"${rat(-s)}$", "sign-lost", ("Хоёр сөрөг тооны нийлбэр сөрөг.", "The sum of two negatives is negative.")), (f"${rat(Q(a.p + b.p, a.q + b.q))}$", "tops-and-bottoms"), (f"${rat(a - b)}$", "subtracted-sizes"), (f"${rat(b - a)}$", "subtracted-sizes")],
             (f"$-{F(-a*n, n)} - {F(-b*n, n)} = {rat(s)}$.",) * 2, ("Ерөнхий хуваарь олоорой.", "Find a common denominator."), [f"Eq({S(a)} + {S(b)}, {S(s)})"])


@B.kind("direct", 1, [("3.4", "-5.15"), ("-0.75", "2.1"), ("-6.3", "4.85")])
def _(x, y):
    a, b = Q(x), Q(y)
    s = a + b
    hi, lo = max(abs(a), abs(b)), min(abs(a), abs(b))
    return P(f"Бодоорой: ${x} + {f'({y})' if b < 0 else y}$.", f"Work out ${x} + {f'({y})' if b < 0 else y}$.", f"${dec(s)}$",
             [(f"${dec(-s)}$", "sign-lost"), (f"${dec((abs(a)+abs(b)) * (1 if s > 0 else -1))}$", "added-sizes"), (f"${dec((abs(a)+abs(b)) * (-1 if s > 0 else 1))}$", "added-sizes")],
             (f"Тэмдэг өөр тул хасна: ${dec(hi)} - {dec(lo)} = {dec(hi-lo)}$. Абсолют утга ихтэй нь {'эерэг' if s > 0 else 'сөрөг'} тул ${dec(s)}$.", f"The signs differ, so subtract: ${dec(hi)} - {dec(lo)} = {dec(hi-lo)}$. The larger size is {'positive' if s > 0 else 'negative'}, so the sum is ${dec(s)}$."),
             ("Аль тооны абсолют утга их вэ?", "Which number has the larger size?"), [f"Eq({S(a)} + {S(b)}, {S(s)})"])


@B.kind("figure", 2, [(-3, 1, Q(1, 2), Q(-5, 2)), (-2, 2, Q(-3, 2), Q(1, 2)), (-3, 1, Q(-1, 2), Q(-2))])
def _(lo, hi, a, b):
    d = b - a
    return P("$A$ цэгийн тоон дээр ямар тоо нэмбэл $B$ цэгийн тоо гарах вэ?", "What number must be added to the number at $A$ to give the number at $B$?", f"${rat(d)}$",
             [(f"${rat(-d)}$", "wrong-direction"), (f"${rat(a + b)}$", "wrong-operation", ("Хоёр цэгийн тоог нэмсэн байна. $A$ цэгээс $B$ цэг хүртэл аль зүгт хэдэн нэгж явахыг олно.", "The two numbers were added. Find which way and how many units to move from $A$ to $B$.")), (f"${rat(b)}$", "missed-term", ("Энэ нь $B$ цэгийн тоо, нэмсэн тоо биш.", "That is the number at $B$, not the number added.")), (f"${rat(d + Q(1, 2))}$", "one-step-off")],
             (f"$A$ нь ${rat(a)}$, $B$ нь ${rat(b)}$. {'Зүүн' if d < 0 else 'Баруун'} тийш ${rat(abs(d))}$ нэгж явна, өөрөөр хэлбэл ${rat(d)}$ нэмнэ.", f"$A$ is ${rat(a)}$ and $B$ is ${rat(b)}$. That is ${rat(abs(d))}$ units to the {'left' if d < 0 else 'right'}, so ${rat(d)}$ is added."),
             ("Аль зүг рүү, хэдэн нэгж явах вэ?", "Which way, and how many units?"), [f"Eq({S(a)} + {S(d)}, {S(b)})"], fig=nline(lo, hi, 2, [("A", a), ("B", b)]))


@B.kind("reverse", 2, [(Q(-2, 3), Q(1, 6)), (Q(3, 4), Q(-1, 8)), (Q(-1, 2), Q(-4, 5))])
def _(a, s):
    b = s - a
    return P(f"${rat(a)} + \\square = {rat(s)}$. Хоосон нүдэнд ямар бутархай байх вэ?", f"${rat(a)} + \\square = {rat(s)}$. Which fraction goes in the box?", f"${rat(b)}$",
             [(f"${rat(s + a)}$", "wrong-operation", ("Нийлбэрээс мэдэгдэж буй нэмэгдэхүүнийг хасна.", "Subtract the known number from the sum.")), (f"${rat(-b)}$", "sign-lost"), (f"${rat(-(s + a))}$", "wrong-operation"), (f"${rat(b * 2)}$", "arith")],
             (f"$\\square = {rat(s)} - {br(a)} = {rat(b)}$.",) * 2, ("Нийлбэрээс нэг нэмэгдэхүүнийг хасвал нөгөө нь гарна.", "Take one number away from the sum to get the other."), [f"Eq({S(a)} + {S(b)}, {S(s)})"])


@B.kind("multi-step", 2, [("-3.7", "5.2", "-6.3", "7.8"), ("2.45", "-7.1", "1.55", "-2.9"), ("-0.86", "-3.5", "-1.14", "9.5")])
def _(*t):
    v = [Q(x) for x in t]
    s = sum(v)
    e = t[0] + "".join(f" + ({x})" if x[0] == "-" else f" + {x}" for x in t[1:])
    a, b = v[0] + v[2], v[1] + v[3]
    pos = sum(x for x in v if x > 0)
    return P(f"Тохиромжтой дарааллаар нэмээрэй: ${e}$.", f"Add in a convenient order: ${e}$.", f"${dec(s)}$",
             [(f"${dec(-s)}$", "sign-lost"), (f"${dec(sum(abs(x) for x in v))}$", "sizes-only"), (f"${dec(s - v[3])}$", "missed-term"), (f"${dec(pos)}$", "missed-term", ("Зөвхөн эерэг тоонуудыг нэмжээ.", "Only the positive numbers were added."))],
             (f"${t[0]} + {br(v[2], dec)} = {dec(a)}$, ${t[1]} + {br(v[3], dec)} = {dec(b)}$. Нийлбэр нь ${dec(a)} + {br(b, dec)} = {dec(s)}$.", f"${t[0]} + {br(v[2], dec)} = {dec(a)}$ and ${t[1]} + {br(v[3], dec)} = {dec(b)}$. The total is ${dec(a)} + {br(b, dec)} = {dec(s)}$."),
             ("Нийлбэр нь бүхэл тоо болох хосыг хайгаарай.", "Look for pairs that add to a whole number."), [f"Eq({' + '.join(S(x) for x in v)}, {S(s)})"])


@B.kind("figure", 3, [(Q(1, 2), -3), (Q(-1, 4), 1), (Q(1, 5), Q(-7, 5))])
def _(k, c):
    f = rat if k.q == 4 else dec
    m = [[k * n + c for n in r] for r in ((2, 7, 6), (9, 5, 1), (4, 3, 8))]
    s = sum(m[0])
    x = m[1][2]
    c_ = lambda v: f"${f(v)}$"
    t = table([c_(v) for v in m[0]], [[c_(m[1][0]), c_(m[1][1]), "$x$"], [c_(m[2][0]), "$\\square$", "$\\square$"]])
    return P(f"Мөр, багана, диагональ бүрийн нийлбэр тэнцүү.{t}$x$-ийг олоорой.", f"Every row, column and diagonal has the same sum.{t}Find $x$.", f"${f(x)}$",
             [(f"${f(s)}$", "missed-term", ("Энэ нь мөрийн нийлбэр.", "That is the sum of a row.")) if s != x else ("$1$", "arith"), (f"${f(-x)}$", "sign-lost"), (f"${f(m[1][0] + m[1][1])}$", "missed-term", ("Нийлбэрээс хасах үлджээ.", "It still has to be taken from the row sum.")), (f"${f(x + k)}$", "arith")],
             (f"Эхний мөрийн нийлбэр ${f(s)}$. Хоёр дахь мөрөөс $x = {f(s)} - {br(m[1][0] + m[1][1], f)} = {f(x)}$.", f"The first row adds to ${f(s)}$. From the second row $x = {f(s)} - {br(m[1][0] + m[1][1], f)} = {f(x)}$."),
             ("Эхлээд бүтэн мөрийн нийлбэрийг олоорой.", "Start with the row that is complete."), [f"Eq({S(m[1][0])} + {S(m[1][1])} + {S(x)}, {' + '.join(S(v) for v in m[0])})", f"Eq({S(m[0][2])} + {S(x)} + {S(m[2][2])}, {S(s)})"])


@B.kind("explain", 3, [(1, -1, -1), (-1, 1, -1), (-1, 1, 1)])
def _(a, b, s):
    g = lambda v: ">" if v > 0 else "<"
    big_ = "a" if a == s else "b"
    o = "b" if big_ == "a" else "a"
    x, y = (5 * a, 2 * b) if big_ == "a" else (2 * a, 5 * b)
    return P(f"$a {g(a)} 0$, $b {g(b)} 0$, $a + b {g(s)} 0$. $|a|$ ба $|b|$ хоёрын аль нь их вэ?", f"$a {g(a)} 0$, $b {g(b)} 0$ and $a + b {g(s)} 0$. Which is larger, $|a|$ or $|b|$?", f"$|{big_}|$",
             [(f"$|{o}|$", "sign-lost", ("Нийлбэр нь абсолют утга ихтэй тооныхоо тэмдгийг авна.", "The sum takes the sign of the number with the larger size.")), (("тэнцүү", "they are equal"), "arith", ("Тэнцүү байсан бол нийлбэр $0$ гарна.", "If they were equal the sum would be $0$.")), (("тодорхойлох боломжгүй", "it cannot be decided"), "wrong-reason", ("Нийлбэрийн тэмдэг хариуг өгч байна.", "The sign of the sum decides it."))],
             (f"Нийлбэрийн тэмдэг нь абсолют утга ихтэй тооны тэмдэг, энд ${big_}$. Жишээ нь ${x} + {br(y)} = {x+y}$.", f"The sum has the sign of the number with the larger size, here ${big_}$. For example ${x} + {br(y)} = {x+y}$."),
             ("Нөхцөлд тохирох тоо сонгож үзээрэй.", "Try numbers that fit."), [f"({x}) + ({y}) {g(s)} 0", f"Abs({x if big_ == 'a' else y}) > Abs({y if big_ == 'a' else x})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: тэмдэг ба бэлтгэл алхам", "Drill: signs and the setting-up step"),
         ("Бүрэн бодох шаардлагагүй. Зөвхөн асуусан зүйлийг бичнэ.", "Do not work the whole thing out. Write only what is asked."),
         ("Хасахыг нэмэх, хуваахыг үржүүлэх болгож, хариуны тэмдгийг тогтоох.", "Turn a subtraction into an addition, a division into a product, and settle the sign."),
         ("Хасах нь эсрэг тоог нэмэх, хуваах нь урвуу тоогоор үржүүлэх үйлдэл.", "Subtracting is adding the opposite, dividing is multiplying by the reciprocal."))


@C.kind("stripped-drill", 1, [(Q(-3, 4), Q(1, 2)), (Q(5, 6), Q(-2, 3)), (Q(-7, 9), Q(-1, 3))])
def _(a, b):
    ex = lambda x, y: f"${rat(x)} + {br(y)}$"
    return P(f"${rat(a)} - {br(b)}$ ялгаврыг нийлбэр болгож бичээрэй. Бодох шаардлагагүй.", f"Write ${rat(a)} - {br(b)}$ as a sum. Do not work it out.", ex(a, -b),
             [(ex(a, b), "minus-negative", ("Хоёр дахь тооны тэмдгийг солино.", "The sign of the second number has to change.")), (ex(-a, -b), "sign-lost", ("Эхний тоо хэвээр үлдэнэ.", "The first number stays as it is.")), (ex(-a, b), "sign-lost", ("Эхний биш, хоёр дахь тооны тэмдгийг солино.", "Change the second sign, not the first."))],
             (f"Эхний тоо хэвээр, хоёр дахийн эсрэг тоог нэмнэ: ${rat(a)} + {br(-b)}$.", f"Keep the first number and add the opposite of the second: ${rat(a)} + {br(-b)}$."),
             (f"${rat(b)}$ тооны эсрэг тоо юу вэ?", f"What is the opposite of ${rat(b)}$?"), [f"Eq({S(a)} - {S(b)}, {S(a)} + {S(-b)})"])


SIGN = {1: ("эерэг", "positive"), -1: ("сөрөг", "negative")}


@C.kind("stripped-drill", 2, [("-\\frac{7}{8}", "0.9", Q(-7, 8), Q(9, 10)), ("\\frac{2}{5}", "-0.45", Q(2, 5), Q(-9, 20)), ("-1.3", "\\frac{5}{4}", Q(-13, 10), Q(5, 4))])
def _(x, y, a, b):
    s = 1 if a + b > 0 else -1
    fr, de = (a, b) if a.q != b.q and "frac" in x else (b, a)
    return P(f"${x} + {f'({y})' if y[0] == '-' else y}$ нийлбэр эерэг үү, сөрөг үү? Нийлбэрийг бодох шаардлагагүй.", f"Is ${x} + {f'({y})' if y[0] == '-' else y}$ positive or negative? You need not find the sum.", SIGN[s],
             [(SIGN[-s], "sizes-only", ("Абсолют утгуудыг дахин жишээрэй.", "Compare the sizes again.")), (("тэг", "zero"), "arith", ("Абсолют утгууд нь тэнцүү биш.", "The sizes are not equal.")), (("тодорхойлох боломжгүй", "it cannot be decided"), "wrong-reason", ("Абсолют утгуудыг жишвэл болно.", "Comparing the sizes settles it."))],
             (f"${rat(abs(fr))} = {dec(abs(fr))}$. ${dec(max(abs(a), abs(b)))} > {dec(min(abs(a), abs(b)))}$ тул {SIGN[s][0]} тооны тэмдэг үлдэнэ.", f"${rat(abs(fr))} = {dec(abs(fr))}$. Since ${dec(max(abs(a), abs(b)))} > {dec(min(abs(a), abs(b)))}$, the {SIGN[s][1]} number wins."),
             ("Бутархайг аравтын бутархай болгож жишээрэй.", "Turn the fraction into a decimal and compare."), [f"{S(a)} + {S(b)} {'>' if s > 0 else '<'} 0"])


@C.kind("stripped-drill", 1, [("(-1.2) \\cdot (-3) \\cdot \\left(-\\frac{1}{4}\\right) \\cdot 5", 3), ("(-2) \\cdot 0.6 \\cdot \\left(-\\frac{5}{7}\\right)", 2), ("(-1)^5 \\cdot (-4.1) \\cdot (-9)", 7)])
def _(e, n):
    s = (-1)**n
    return P(f"${e}$ үржвэрийн тэмдгийг хэлээрэй. Бодох шаардлагагүй.", f"Give the sign of ${e}$. Do not work it out.", SIGN[s],
             [(SIGN[-s], "even-count"), (("тэг", "zero"), "arith", ("Тэгтэй үржигдэхүүн байхгүй.", "No factor is zero.")), (("тодорхойлох боломжгүй", "it cannot be decided"), "even-count")],
             (f"Сөрөг үржигдэхүүн ${n}$ байна. Тоо нь {'тэгш' if s > 0 else 'сондгой'} тул үржвэр {SIGN[s][0]}.", f"There are ${n}$ negative factors. That is an {'even' if s > 0 else 'odd'} number, so the product is {SIGN[s][1]}."),
             ("Сөрөг үржигдэхүүнийг тоолоорой. Зэргийг ч задалж тоолно.", "Count the negative factors, writing out any power."), [f"{e.replace(chr(92)+'cdot', '*').replace('^', '**').replace(chr(92)+'left', '').replace(chr(92)+'right', '').replace(chr(92)+'frac{1}{4}', '1/4').replace(chr(92)+'frac{5}{7}', '5/7')} {'>' if s > 0 else '<'} 0"])


@C.kind("stripped-drill", 1, [(Q(-5, 6), Q(3, 8)), (Q(-4, 9), Q(-7, 12)), (Q(9, 10), Q(-2, 15))])
def _(a, b):
    n = ilcm(a.q, b.q)
    return P(f"${rat(a)}$ ба ${rat(b)}$ бутархайн хамгийн бага ерөнхий хуваарийг бичээрэй.", f"Write the least common denominator of ${rat(a)}$ and ${rat(b)}$.", f"${n}$",
             [(f"${a.q*b.q}$", "arith", ("Энэ нь ерөнхий хуваарь мөн, гэхдээ хамгийн бага нь биш.", "This is a common denominator, but not the least one.")), (f"${a.q+b.q}$", "tops-and-bottoms"), (f"${max(a.q, b.q)}$", "arith", (f"${max(a.q, b.q)}$ нь ${min(a.q, b.q)}$ гэсэн хуваарьт хуваагдахгүй.", f"${max(a.q, b.q)}$ is not divisible by ${min(a.q, b.q)}$."))],
             (f"${n} = {a.q} \\cdot {n//a.q} = {b.q} \\cdot {n//b.q}$. Үүнээс бага ерөнхий хуваарь байхгүй.", f"${n} = {a.q} \\cdot {n//a.q} = {b.q} \\cdot {n//b.q}$. No smaller number works."),
             ("Том хуваарьт хуваагддаг тоонуудыг багаас нь эхэлж шалгаарай.", "Try the multiples of the larger denominator in turn."), [f"Eq(ilcm({a.q}, {b.q}), {n})"])


@C.kind("stripped-drill", 2, [(Q(-3, 4), Q(-2, 5)), (Q(5, 8), Q(-7, 3)), (Q(-9, 2), Q(6))])
def _(a, b):
    ex = lambda x, y: f"${rat(x)} \\cdot {br(y)}$"
    return P(f"${rat(a)} \\div {br(b)}$ ногдворыг үржвэр болгож бичээрэй. Бодох шаардлагагүй.", f"Write ${rat(a)} \\div {br(b)}$ as a product. Do not work it out.", ex(a, 1 / b),
             [(ex(1 / a, b), "flip-wrong"), (ex(a, -1 / b), "sign-lost", ("Урвуу тоо авахад тэмдэг солигдохгүй.", "Taking the reciprocal does not change the sign.")), (ex(a, b), "not-flipped"), (ex(1 / a, 1 / b), "flip-wrong")],
             (f"Хуваагдагч хэвээр, хуваагчийн урвуу тоо ${rat(1/b)}$ болно: ${rat(a)} \\cdot {br(1/b)}$.", f"Keep the first number. The reciprocal of the divisor is ${rat(1/b)}$: ${rat(a)} \\cdot {br(1/b)}$."),
             ("Аль тоог урвуулах вэ?", "Which number gets flipped?"), [f"Eq({S(a)}/{S(b)}, {S(a)}*{S(1/b)})"])


@C.kind("stripped-drill", 2, [(7, 9, (3, 0, 1, 2)), (5, 8, (2, 4, 5, 3)), (4, 11, (0, 5, 1, 2))])
def _(a, b, pick):
    forms = [(f"\\frac{{-{a}}}{{{b}}}", -1), (f"\\frac{{{a}}}{{-{b}}}", -1), (f"-\\frac{{{a}}}{{{b}}}", -1), (f"\\frac{{-{a}}}{{-{b}}}", 1), (f"-\\frac{{-{a}}}{{{b}}}", 1), (f"\\frac{{{a}}}{{{b}}}", 1)]
    fs = [forms[i] for i in pick]
    odd = next(f for f in fs if [g[1] for g in fs].count(f[1]) == 1)
    show = fs[1:3] + [fs[0]] + fs[3:]
    v = -odd[1] * Q(a, b)
    return P(f"${',\\ '.join(f[0] for f in show)}$ бутархайнуудын гурав нь хоорондоо тэнцүү. Үлдсэн нэгийг нь бичээрэй.", f"Three of ${',\\ '.join(f[0] for f in show)}$ are equal. Write the one that is different.", f"${odd[0]}$",
             [(f"${f[0]}$", "sign-lost", ("Үүнтэй тэнцүү өөр хоёр бутархай бий.", "Two of the other fractions equal this one.") if f[0] == rat(v) else (f"Энэ нь ${rat(v)}$ бутархайтай тэнцүү.", f"This equals ${rat(v)}$.")) for f in show if f is not odd],
             (f"Гурав нь ${rat(v)}$ бутархайтай тэнцүү, харин " + (f"${odd[0]}$ тэнцүү биш." if odd[0] == rat(-v) else f"${odd[0]} = {rat(-v)}$."), f"Three of them equal ${rat(v)}$, but " + (f"${odd[0]}$ does not." if odd[0] == rat(-v) else f"${odd[0]} = {rat(-v)}$.")),
             ("Бутархай бүрд хэдэн хасах тэмдэг байна вэ?", "How many minus signs are in each fraction?"), [f"Eq({odd[1]}*{S(Q(a, b))}, {S(-v)})", f"Eq({' + '.join(str(f[1]) for f in fs)}, {-2*odd[1]})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хасах ба зай", "Subtracting and distance"),
         ("Хасахыг эсрэг тоог нэмэх болгоно. Зай нь ялгаврын абсолют утга.", "Change subtraction to adding the opposite. Distance is the size of the difference."),
         ("Тэмдэгтэй тоонуудыг хасах, хоёр тооны хоорондох зайг олох.", "Subtract signed numbers and find the distance between two of them."),
         ("$a - b = a + (-b)$, харин зай нь $|a - b|$.", "$a - b = a + (-b)$, and the distance is $|a - b|$."))


@D.kind("direct", 1, [(Q(-1, 6), Q(3, 4)), (Q(2, 5), Q(9, 10)), (Q(-3, 8), Q(-5, 6))])
def _(a, b):
    n = ilcm(a.q, b.q)
    s = a - b
    fr = lambda v: ("-" if v < 0 else "") + F(abs(v * n), n)
    return P(f"${rat(a)} - {br(b)}$ ялгаврыг бутархайгаар бичээрэй.", f"Find ${rat(a)} - {br(b)}$ as a fraction.", f"${rat(s)}$",
             [(f"${rat(-s)}$", "order-reversed"), (f"${rat(a + b)}$", "minus-negative" if b < 0 else "wrong-operation"), (f"${rat(-a - b)}$", "sign-lost"), (f"${rat(s + Q(1, n))}$", "arith")],
             (f"${rat(a)} - {br(b)} = {fr(a)} {'+' if b < 0 else '-'} {fr(abs(b))} = {rat(s)}$.",) * 2, ("Эхлээд ерөнхий хуваарьт оруулна.", "Use a common denominator first."), [f"Eq({S(a)} - {S(b)}, {S(s)})"])


@D.kind("direct", 1, [("-2.7", "-4.2"), ("1.05", "-3.6"), ("-5.4", "2.75")])
def _(x, y):
    a, b = Q(x), Q(y)
    s = a - b
    return P(f"Бодоорой: ${x} - {br(b, dec)}$.", f"Work out ${x} - {br(b, dec)}$.", f"${dec(s)}$",
             [(f"${dec(a + b)}$", "minus-negative" if b < 0 else "wrong-operation"), (f"${dec(-s)}$", "order-reversed"), (f"${dec(-a - b)}$", "sign-lost")],
             (f"${x} - {br(b, dec)} = {x} + {br(-b, dec)} = {dec(s)}$.",) * 2, ("Хасахын оронд эсрэг тоог нэмээрэй.", "Add the opposite instead."), [f"Eq({S(a)} - {S(b)}, {S(s)})"])


DAY = [("Даваа", "Monday"), ("Мягмар", "Tuesday"), ("Лхагва", "Wednesday"), ("Пүрэв", "Thursday")]


@D.kind("figure", 2, [(("4.5", "1.2", "-3.5", "2.4"), ("-6.5", "-12.3", "-15", "-8.1")), (("-2.3", "0.5", "3.6", "-4"), ("-14.8", "-9.5", "-7.2", "-17.1")), (("6.2", "7.4", "-1.5", "3"), ("-1.8", "0.9", "-10.5", "-5.5"))])
def _(hi, lo):
    d = [Q(a) - Q(b) for a, b in zip(hi, lo)]
    i = d.index(max(d))
    w = [Q(a) + Q(b) for a, b in zip(hi, lo)]
    s = sorted(range(4), key=lambda j: -d[j])
    assert d[s[0]] > d[s[1]]
    tb = lambda k: table([("Гараг", "Day")[k], *[x[k] for x in DAY]], [[("Өдрийн", "Daytime")[k], *[f"${x}^\\circ$" for x in hi]], [("Шөнийн", "Night")[k], *[f"${x}^\\circ$" for x in lo]]])
    o = lambda j, v: (f"{DAY[j][0]}, ${dec(v)}^\\circ$", f"{DAY[j][1]}, ${dec(v)}^\\circ$")
    return P(f"Дөрвөн өдрийн температур.{tb(0)}Өдөр, шөнийн температурын зөрөө аль өдөр хамгийн их, хэдэн градус байсан бэ?", f"Temperatures on four days.{tb(1)}On which day was the gap between day and night largest, and how many degrees was it?", o(i, d[i]),
             [(o(i, abs(w[i])), "minus-negative"), (o(s[1], d[s[1]]), "arith", ("Дөрвөн өдрийн зөрөөг бүгдийг нь бодоорой.", "Work out all four gaps.")), (o(s[2], d[s[2]]), "arith", ("Дөрвөн өдрийн зөрөөг бүгдийг нь бодоорой.", "Work out all four gaps."))],
             (f"{DAY[i][0]} гарагт ${hi[i]} - ({lo[i]}) = {dec(d[i])}$. Бусад өдөр зөрөө үүнээс бага.", f"On {DAY[i][1]} it was ${hi[i]} - ({lo[i]}) = {dec(d[i])}$. The other gaps are smaller."),
             ("Өдрийн температураас шөнийнхийг хасна.", "Take the night temperature from the daytime one."), [f"Eq({S(hi[i])} - {S(lo[i])}, {S(d[i])})", f"Eq(Max({','.join(S(x) for x in d)}), {S(d[i])})"])


@D.kind("reverse", 2, [(Q(-3, 5), Q(1, 10)), (Q(3, 4), Q(-5, 6)), (Q(-1, 3), Q(-1, 2))])
def _(b, r):
    a = r + b
    return P(f"Ямар бутархайгаас ${rat(b)}$ тоог хасахад ${rat(r)}$ гарах вэ?", f"From which fraction must ${rat(b)}$ be subtracted to give ${rat(r)}$?", f"${rat(a)}$",
             [(f"${rat(r - b)}$", "wrong-operation", ("Ялгавар дээр хасагчийг нэмнэ.", "Add the number that was taken away to the result.")), (f"${rat(-a)}$", "sign-lost"), (f"${rat(b - r)}$", "order-reversed"), (f"${rat(a*2)}$", "arith")],
             (f"${rat(r)} + {br(b)} = {rat(a)}$. Шалгалт: ${rat(a)} - {br(b)} = {rat(r)}$.", f"${rat(r)} + {br(b)} = {rat(a)}$. Check: ${rat(a)} - {br(b)} = {rat(r)}$."),
             ("Хасахын урвуу үйлдэл нь нэмэх.", "Adding undoes subtracting."), [f"Eq({S(a)} - {S(b)}, {S(r)})"])


@D.kind("explain", 2, [("-2.35", "2.35"), ("\\frac{7}{9}", "-\\frac{7}{9}"), ("-\\frac{4}{3}", "\\frac{4}{3}")])
def _(x, y):
    v = {"-2.35": Q(-47, 20), "\\frac{7}{9}": Q(7, 9), "-\\frac{4}{3}": Q(-4, 3)}[x]
    f = dec if "." in x else rat
    return P(f"$a - b = {x}$ бол $b - a$ хэд вэ?", f"If $a - b = {x}$, what is $b - a$?", f"${y}$",
             [(f"${x}$", "order-reversed", ("Хасах дарааллыг солиход тэмдэг солигдоно.", "Swapping the order changes the sign.")), ("$0$", "wrong-reason", ("Энэ нь $(a - b) + (b - a)$ нийлбэр.", "That is the sum $(a - b) + (b - a)$.")), (("тодорхойлох боломжгүй", "it cannot be decided"), "wrong-reason", ("$a$, $b$-г тус тусад нь мэдэх шаардлагагүй.", "You do not need $a$ and $b$ separately."))],
             (f"$b - a = -(a - b) = {f(-v)}$. Дарааллыг солиход эсрэг тоо гарна.", f"$b - a = -(a - b) = {f(-v)}$. Swapping the order gives the opposite."),
             ("Хялбар тоо авч үзээрэй: $5 - 3$ ба $3 - 5$.", "Try easy numbers: $5 - 3$ and $3 - 5$."), [f"Eq(1 - (1 - {S(v)}), {S(v)})", f"Eq((1 - {S(v)}) - 1, {S(-v)})"])


@D.kind("compare", 3, [(("-3.2", "1.5"), ("-6.1", "-1.9")), (("-4.8", "-0.7"), ("-1.6", "2.9")), (("2.4", "-2.7"), ("-7.3", "-2.5"))])
def _(p, r):
    d = [abs(Q(p[1]) - Q(p[0])), abs(Q(r[1]) - Q(r[0]))]
    win, k = (p, 0) if d[0] > d[1] else (r, 1)
    los = r if win is p else p
    o = lambda v: f"${dec(v)}$"
    return P(f"Тоон шулуун дээр ${p[0]}$ ба ${p[1]}$ тооны хоорондох зай, ${r[0]}$ ба ${r[1]}$ тооны хоорондох зайн аль нь их вэ? Их зайг нь бичээрэй.", f"On the number line, which is larger: the distance between ${p[0]}$ and ${p[1]}$, or between ${r[0]}$ and ${r[1]}$? Write the larger distance.", o(d[k]),
             [(o(d[1 - k]), "arith", ("Энэ нь бага зай.", "This is the smaller distance.")), (o(abs(Q(los[0]) + Q(los[1]))), "minus-negative"), (o(abs(Q(win[0]) + Q(win[1]))), "minus-negative"), (o(-d[k]), "sign-lost", ("Зай сөрөг байж болохгүй.", "A distance is never negative."))],
             (f"$|{p[1]} - {br(Q(p[0]), dec)}| = {dec(d[0])}$, $|{r[1]} - {br(Q(r[0]), dec)}| = {dec(d[1])}$.",) * 2, ("Зай нь ялгаврын абсолют утга.", "Distance is the size of the difference."),
             [f"Eq(Abs({S(p[1])} - {S(p[0])}), {S(d[0])})", f"Eq(Abs({S(r[1])} - {S(r[0])}), {S(d[1])})", f"{S(d[k])} > {S(d[1-k])}"])


@D.kind("multi-step", 3, [(Q(1, 2), Q(-2, 3), Q(5, 6)), (Q(-3, 4), Q(1, 3), Q(-1, 2)), (Q(-1, 5), Q(-1, 2), Q(7, 10))])
def _(a, b, c):
    s = a - b - c
    n = ilcm(a.q, b.q, c.q)
    e = f"{rat(a)} - {br(b)} - {br(c)}"
    t = lambda v: f"{'-' if v < 0 else '+'} {F(abs(v*n), n)}"
    ans = rat(s)
    why = lambda v: WHY["minus-negative"] if v < 0 else (f"${rat(v)}$ эерэг тоо тул түүнийг нэмэхгүй, хасна.", f"${rat(v)}$ is positive, so it is subtracted, not added.")
    return P(f"Бодоорой: ${e}$.", f"Work out ${e}$.", f"${ans}$",
             [(f"${rat(a - b + c)}$", "minus-negative", why(c)), (f"${rat(a + b - c)}$", "minus-negative", why(b)), (f"${rat(-s) if s else 1}$", "sign-lost"), (f"${rat(a - (b - c))}$", "order-of-operations"), (f"${rat(s + 1)}$", "arith")],
             (f"${'-' if a < 0 else ''}{F(abs(a*n), n)} {t(-b)} {t(-c)} = {ans}$.",) * 2, ("Хасах бүрийг эсрэг тоог нэмэх болгоорой.", "Turn every subtraction into adding the opposite."), [f"Eq({S(a)} - {S(b)} - {S(c)}, {S(s)})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Үржүүлэх ба хуваах", "Multiplying and dividing"),
         ("Тэмдэг ижил бол хариу эерэг, өөр бол сөрөг.", "Same signs give a positive answer, different signs a negative one."),
         ("Тэмдэгтэй бутархайг үржүүлэх, хуваах, дутуу үржигдэхүүнийг олох.", "Multiply and divide signed fractions and find a missing factor."),
         ("Тэмдгийг эхлээд тогтооно, дараа нь абсолют утгуудыг үржүүлж эсвэл хуваана.", "Settle the sign first, then multiply or divide the sizes."))


@E.kind("direct", 1, [(Q(-2, 3), Q(-9, 10)), (Q(5, 6), Q(-4, 15)), (Q(-3, 8), Q(4, 9))])
def _(a, b):
    s = a * b
    return P(f"${rat(a)} \\cdot {br(b)}$ үржвэрийг үл хураагдах бутархайгаар бичээрэй.", f"Find ${rat(a)} \\cdot {br(b)}$ in lowest terms.", f"${rat(s)}$",
             [(f"${rat(-s)}$", "sign-lost"), (f"${rat(a / b)}$", "flip-wrong", ("Үржүүлэхэд бутархайг урвуулахгүй.", "No fraction is flipped when multiplying.")), (f"${rat(a + b)}$", "wrong-operation", ("Үржүүлэхийн оронд нэмжээ.", "Added instead of multiplying.")), (f"${rat(s / 2)}$", "arith")],
             (f"Тэмдэг {'ижил тул эерэг' if s > 0 else 'өөр тул сөрөг'}: ${'' if s > 0 else '-'}{F(f'{abs(a.p)} \\cdot {abs(b.p)}', f'{a.q} \\cdot {b.q}')} = {rat(s)}$.", f"The signs are {'the same, so it is positive' if s > 0 else 'different, so it is negative'}: ${'' if s > 0 else '-'}{F(f'{abs(a.p)} \\cdot {abs(b.p)}', f'{a.q} \\cdot {b.q}')} = {rat(s)}$."),
             ("Үржүүлэхээсээ өмнө хурааж болно.", "You can cancel before multiplying."), [f"Eq({S(a)}*{S(b)}, {S(s)})"])


@E.kind("direct", 2, [("-0.5", "-4", "-1.3"), ("2.5", "-0.8", "0.7"), ("-1.5", "6", "-0.2")])
def _(*t):
    a, b, c = map(Q, t)
    s = a * b * c
    return P(f"Бодоорой: ${t[0]} \\cdot {br(b, dec)} \\cdot {br(c, dec)}$.", f"Work out ${t[0]} \\cdot {br(b, dec)} \\cdot {br(c, dec)}$.", f"${dec(s)}$",
             [(f"${dec(-s)}$", "even-count"), (f"${dec(s*10)}$", "place-value"), (f"${dec(s/10)}$", "place-value"), (f"${dec(a*b)}$", "missed-term")],
             (f"${t[0]} \\cdot {br(b, dec)} = {dec(a*b)}$, ${dec(a*b)} \\cdot {br(c, dec)} = {dec(s)}$.",) * 2, ("Эхлээд хялбар хосыг үржүүлээрэй.", "Multiply an easy pair first."), [f"Eq({S(a)}*{S(b)}*{S(c)}, {S(s)})"])


@E.kind("direct", 2, [(Q(-5, 6), Q(5, 12)), (Q(-7, 4), Q(-14)), (Q(9, 10), Q(-3, 5))])
def _(a, b):
    s = a / b
    return P(f"Бодоорой: ${rat(a)} \\div {br(b)}$.", f"Work out ${rat(a)} \\div {br(b)}$.", f"${rat(s)}$",
             [(f"${rat(-s)}$", "sign-lost"), (f"${rat(1/s)}$", "flip-wrong"), (f"${rat(a*b)}$", "not-flipped"), (f"${rat(-1/s)}$", "flip-wrong")],
             (f"${rat(a)} \\cdot {br(1/b)} = {rat(s)}$.",) * 2, ("Хуваагчийн урвуу тоогоор үржүүлнэ.", "Multiply by the reciprocal of the divisor."), [f"Eq({S(a)}/{S(b)}, {S(s)})"])


@E.kind("recall", 2, [("-2\\frac{1}{4}", Q(-9, 4)), ("-0.6", Q(-3, 5)), ("1.25", Q(5, 4))])
def _(x, v):
    return P(f"${x}$ тооны урвуу тоог энгийн бутархайгаар бичээрэй.", f"Write the reciprocal of ${x}$ as a fraction.", f"${rat(1/v)}$",
             [(f"${rat(-1/v)}$", "sign-lost", ("Урвуу тоо авахад тэмдэг хадгалагдана.", "The reciprocal keeps the sign.")), (f"${rat(-v)}$", "wrong-operation", ("Энэ нь эсрэг тоо, урвуу тоо биш.", "That is the opposite, not the reciprocal.")), (f"${rat(v)}$", "not-flipped", ("Бутархай болгосон ч урвуулаагүй байна.", "It was turned into a fraction but not flipped."))],
             (f"${x} = {rat(v)}$. Урвуу тоо нь ${rat(1/v)}$: ${rat(v)} \\cdot {br(1/v)} = 1$.", f"${x} = {rat(v)}$. The reciprocal is ${rat(1/v)}$: ${rat(v)} \\cdot {br(1/v)} = 1$."),
             ("Эхлээд энгийн бутархай болгоорой.", "Turn it into a fraction first."), [f"Eq({S(v)}*{S(1/v)}, 1)"])


@E.kind("reverse", 2, [(Q(-3, 4), Q(9, 8)), (Q(2, 5), Q(-6, 25)), (Q(-7, 10), Q(-14, 5))])
def _(a, s):
    b = s / a
    return P(f"${rat(a)}$ тоог ямар тоогоор үржүүлэхэд ${rat(s)}$ гарах вэ?", f"By what number must ${rat(a)}$ be multiplied to give ${rat(s)}$?", f"${rat(b)}$",
             [(f"${rat(-b)}$", "sign-lost"), (f"${rat(1/b)}$", "order-reversed", ("Хуваах дарааллыг сольжээ.", "The division was done the wrong way round.")), (f"${rat(s*a)}$", "wrong-operation", ("Үржүүлэх биш, хуваана.", "Divide, do not multiply.")), (f"${rat(s-a)}$", "wrong-operation")],
             (f"${rat(s)} \\div {br(a)} = {rat(s)} \\cdot {br(1/a)} = {rat(b)}$.",) * 2, ("Үржвэрийг мэдэгдэж буй үржигдэхүүнд хуваана.", "Divide the product by the known factor."), [f"Eq({S(a)}*{S(b)}, {S(s)})"])


@E.kind("multi-step", 2, [("-3.7", Q(2, 5), Q(3, 5)), ("-14", Q(7, 9), Q(2, 9)), ("6.2", Q(-3, 4), Q(-1, 4))])
def _(x, a, b):
    k = Q(x)
    s = k * (a + b)
    m = lambda v: f"{x} \\cdot {br(v)}"
    pl = f"({x})" if k < 0 else x
    return P(f"Хялбар аргаар бодоорой: ${m(a)} + {pl} \\cdot {br(b)}$.", f"Find an easy way to work out ${m(a)} + {pl} \\cdot {br(b)}$.", f"${dec(s)}$",
             [(f"${dec(-s)}$", "sign-lost"), (f"${dec(2*s)}$", "wrong-operation", (f"${x}$ хоёр удаа биш, нэг удаа хаалтын өмнө гарна.", f"${x}$ comes out of the bracket once, not twice.")), (f"${rat(a + b)}$", "missed-term", (f"Нийлбэрийг ${x}$ тоогоор үржүүлэх үлджээ.", f"It still has to be multiplied by ${x}$.")), (f"${dec(s*10)}$", "place-value")],
             (f"${x} \\cdot \\left({rat(a)} + {br(b)}\\right) = {x} \\cdot {br(a+b)} = {dec(s)}$.",) * 2, ("Ижил үржигдэхүүнийг хаалтын өмнө гаргаарай.", "Take the shared factor outside a bracket."), [f"Eq({S(k)}*{S(a)} + {S(k)}*{S(b)}, {S(s)})"])


@E.kind("figure", 2, [((-2, 1, 4), Q(3, 4), 6), ((-3, 2, 5), Q(-2, 5), -10), ((-4, -1, 3), Q(-3, 2), 7)])
def _(xs, k, z):
    v = k * z
    t = table(["$x$", *[f"${x}$" for x in xs], f"${z}$"], [["$y$", *[f"${rat(k*x)}$" for x in xs], "$\\square$"]])
    return P(f"$x$ бүрийг нэг ижил тоогоор үржүүлж $y$-ийг гаргажээ.{t}Хоосон нүдний тоог олоорой.", f"Every $x$ is multiplied by the same number to give $y$.{t}Find the missing number.", f"${rat(v)}$",
             [(f"${rat(-v)}$", "sign-lost"), (f"${rat(z/k)}$", "flip-wrong", ("Хуваах биш, үржүүлнэ.", "Multiply, do not divide.")), (f"${rat(k)}$", "missed-term", ("Энэ нь үржүүлэгч. Одоо $x$-ээр үржүүлнэ.", "That is the multiplier. Now multiply by $x$.")), (f"${rat(k*xs[2] + z - xs[2])}$", "wrong-operation", ("Нэмж шилжихгүй, үржүүлнэ.", "Multiply, do not add the step."))],
             (f"Үржүүлэгч нь ${rat(k*xs[0])} \\div {br(xs[0])} = {rat(k)}$. ${z} \\cdot {br(k)} = {rat(v)}$.", f"The multiplier is ${rat(k*xs[0])} \\div {br(xs[0])} = {rat(k)}$. ${z} \\cdot {br(k)} = {rat(v)}$."),
             ("Нэг баганын $y$-ийг $x$-д хуваагаарай.", "Divide $y$ by $x$ in one column."), [f"Eq({S(k*xs[1])}/({xs[1]})*({z}), {S(v)})", f"Eq({S(k*xs[2])}/({xs[2]})*({z}), {S(v)})"])


@E.kind("compare", 3, [(Q(-1, 2),), (Q(-3),), (Q(-2, 3),)])
def _(a):
    n = [("a", a), ("a^2", a**2), ("a^3", a**3)]
    o = sorted(n, key=lambda t: t[1])
    ln = lambda idx: "$" + " < ".join(o[i][0] for i in idx) + "$"
    return P(f"$a = {rat(a)}$. $a$, $a^2$, $a^3$ гурвыг багаас нь их рүү $<$ тэмдгээр холбож бичээрэй.", f"$a = {rat(a)}$. Write $a$, $a^2$, $a^3$ from least to greatest, joined by $<$.", ln((0, 1, 2)),
             [(ln((1, 0, 2)), "negatives-order"), (ln((2, 1, 0)), "order-reversed"), (ln((2, 0, 1)), "sign-lost", ("Сөрөг тооны квадрат эерэг.", "The square of a negative is positive."))],
             (f"$a^2 = {rat(a**2)}$, $a^3 = {rat(a**3)}$. Тиймээс {ln((0, 1, 2))}.", f"$a^2 = {rat(a**2)}$ and $a^3 = {rat(a**3)}$, so {ln((0, 1, 2))}."),
             ("Гурван утгыг бодоод жишээрэй.", "Work out the three values, then compare."), [f"Eq({S(a)}**2, {S(a**2)})", f"Eq({S(a)}**3, {S(a**3)})", f"{S(o[0][1])} < {S(o[1][1])}", f"{S(o[1][1])} < {S(o[2][1])}"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Өгүүлбэртэй бодлого", "Word problems"),
          ("Өсөлт, бууралтыг тэмдэгтэй тоогоор илэрхийлж, хариуг нэгжтэй нь бичнэ.", "Write rises and drops as signed numbers and answer with units."),
          ("Температур, гүн, мөнгөн дүнгийн өөрчлөлтийг тэмдэгтэй тоогоор бодох.", "Work with changes in temperature, depth and money as signed numbers."),
          ("Буурахыг сөрөг, нэмэгдэхийг эерэг тоогоор бичнэ.", "Write a drop as a negative and a rise as a positive."))


@G_.kind("modelling", 1, [("2.4", "-4.2"), ("3", "-1.5"), ("1.6", "7.8")])
def _(km, t0):
    k, t = Q(km), Q(t0)
    r = Q(13, 2)
    s = t - r * k
    return P(f"Уулын бэлд ${t0}^\\circ$. Нэг километр өгсөх тутам ${dec(r)}^\\circ$ хүйтэрнэ. ${km}$ км өгсөхөд температур хэд болох вэ?", f"It is ${t0}^\\circ$ at the foot of a mountain. For each kilometre you climb it gets ${dec(r)}^\\circ$ colder. What is the temperature after climbing ${km}$ km?",
             f"${dec(s)}^\\circ$", [(f"${dec(t + r*k)}^\\circ$", "sign-lost", ("Өгсөхөд хүйтэрнэ, дулаарахгүй.", "It gets colder as you climb, not warmer.")), (f"${dec(-r*k)}^\\circ$", "missed-term", ("Энэ нь зөвхөн өөрчлөлт. Анхны температурыг тооцоогүй байна.", "That is only the change. The starting temperature is missing.")), (f"${dec(t - r)}^\\circ$", "missed-term", ("Энэ нь нэг километр өгссөний дараах температур.", "That is the temperature after one kilometre.")), (f"${dec(-s)}^\\circ$", "sign-lost")],
             (f"Өөрчлөлт нь $-{dec(r)} \\cdot {km} = {dec(-r*k)}$. ${t0} - {dec(r*k)} = {dec(s)}$ градус.", f"The change is $-{dec(r)} \\cdot {km} = {dec(-r*k)}$. ${t0} - {dec(r*k)} = {dec(s)}$ degrees."),
             ("Нийт хэдэн градусаар хүйтэрсэн бэ?", "By how many degrees did it cool in all?"), [f"Eq({S(t)} - {S(r)}*{S(k)}, {S(s)})"])


@G_.kind("modelling", 2, [(Q(3, 4), Q(21, 4)), (Q(2, 5), Q(18, 5)), (Q(3, 2), Q(27, 2))])
def _(r, d):
    n = d / r
    mix = f"{d.p//d.q}\\frac{{{d.p%d.q}}}{{{d.q}}}"
    u = lambda v: (f"${rat(v)}$ цаг", f"${rat(v)}$ hours")
    return P(f"Худаг ухаж байна. Ёроол нь цаг тутамд ${rat(r)}$ м доошилно. Газрын гадаргын түвшнийг $0$ м гэвэл ёроол нь $-{mix}$ м түвшинд хэдэн цагийн дараа хүрэх вэ?", f"A well is being dug. Its bottom goes down ${rat(r)}$ m every hour. Ground level is $0$ m. After how many hours does the bottom reach the level $-{mix}$ m?",
             u(n), [(u(d * r), "not-flipped", ("Хуваахын оронд үржүүлжээ.", "Multiplied instead of dividing.")), (u(d - r), "wrong-operation", ("Хасах биш, хуваана.", "Divide, do not subtract.")), (u(n - 1), "one-step-off"), (u(-n), "sign-lost", ("Хугацаа сөрөг байж болохгүй.", "Time cannot be negative."))],
             (f"$-{mix} \\div {br(-r)} = {F(d.p, d.q)} \\cdot {rat(1/r)} = {n}$. Хариу: ${n}$ цаг.", f"$-{mix} \\div {br(-r)} = {F(d.p, d.q)} \\cdot {rat(1/r)} = {n}$. It takes ${n}$ hours."),
             ("Нийт гүнийг нэг цагийн гүнд хуваана.", "Divide the whole depth by the depth for one hour."), [f"Eq({n}*{S(-r)}, {S(-d)})"])


@G_.kind("modelling", 2, [("-4.5", 3, "2.5", "5.2"), ("-2.8", 4, "1.5", "3.6"), ("-6", 5, "1.2", "7.5")])
def _(s0, n, r, up):
    s = Q(s0) - n * Q(r) + Q(up)
    m = lambda v: (f"${dec(v)}$ м", f"${dec(v)}$ m")
    return P(f"Шумбагч ${s0}$ м түвшинд байв. ${n}$ минутын турш минут тутамд ${r}$ м доошилж, дараа нь ${up}$ м дээшлэв. Одоо ямар түвшинд байна вэ?", f"A diver was at ${s0}$ m. For ${n}$ minutes the diver went down ${r}$ m a minute, then came up ${up}$ m. At what level is the diver now?",
             m(s), [(m(Q(s0) + n * Q(r) + Q(up)), "sign-lost", ("Доошлохыг сөрөг тоогоор бичнэ.", "Going down is a negative change.")), (m(Q(s0) - Q(r) + Q(up)), "missed-term", (f"Доошлох хөдөлгөөн ${n}$ минут үргэлжилсэн.", f"The descent lasted ${n}$ minutes.")), (m(Q(s0) - n * Q(r) - Q(up)), "sign-lost", ("Дээшлэхийг нэмнэ.", "Coming up is added.")), (m(-s), "sign-lost")],
             (f"${s0} - {n} \\cdot {r} + {up} = {dec(s)}$ м.", f"${s0} - {n} \\cdot {r} + {up} = {dec(s)}$ m."), ("Эхлээд нийт хэдэн метр доошилсныг олоорой.", "First find how far down the diver went in all."), [f"Eq({S(s0)} - {n}*{S(r)} + {S(up)}, {S(s)})"])


@G_.kind("figure", 2, [("-3.5", "2", "-6.1", "-1.2", "1.3"), ("-0.8", "-4.2", "1.5", "3.1", "-2.6"), ("4.4", "-1.9", "-2.3", "0", "-5.2")])
def _(*t):
    v = [Q(x) for x in t]
    s = sum(v)
    m = s / 5
    days = [("Даваа", "Mon"), ("Мягмар", "Tue"), ("Лхагва", "Wed"), ("Пүрэв", "Thu"), ("Баасан", "Fri")]
    tb = lambda k: table([d[k] for d in days], [[f"${x}^\\circ$" for x in t]])
    pos, neg = sum(x for x in v if x > 0), sum(x for x in v if x < 0)
    return P(f"Өглөөний температурын дунджийг олоорой.{tb(0)}", f"Find the mean of the morning temperatures.{tb(1)}", f"${dec(m)}^\\circ$",
             [(f"${dec(sum(abs(x) for x in v)/5)}^\\circ$", "sizes-only"), (f"${dec(-m)}^\\circ$", "sign-lost"), (f"${dec(s)}^\\circ$", "missed-term", ("Энэ нь нийлбэр. Өдрийн тоонд хуваах үлджээ.", "That is the sum. Divide by the number of days.")), (f"${dec(s/4)}^\\circ$", "arith")],
             (f"Эерэг тоонуудын нийлбэр ${dec(pos)}$, сөрөг тоонуудынх ${dec(neg)}$. Нийт ${dec(s)}$, дундаж нь ${dec(s)} \\div 5 = {dec(m)}$ градус.", f"The positives add to ${dec(pos)}$ and the negatives to ${dec(neg)}$. The total is ${dec(s)}$, so the mean is ${dec(s)} \\div 5 = {dec(m)}$ degrees."),
             ("Эерэг, сөрөг тоонуудыг тус тусад нь нэмээрэй.", "Add the positives and the negatives separately."), [f"Eq(({' + '.join(S(x) for x in v)})/5, {S(m)})"])


@G_.kind("reverse", 3, [((20000, -7500, -3200, 15000), 41300), ((-12800, 30000, -9400, -5000), 18600), ((-4500, 25000, -16000, -8900), 12700)])
def _(ch, end):
    s = sum(ch)
    st = end - s
    c = lambda n: f"${'+' if n > 0 else '-'}{big(abs(n))}$"
    tb = lambda k: table([("Гүйлгээ", "Entry")[k], "$1$", "$2$", "$3$", "$4$"], [[("Өөрчлөлт", "Change")[k], *[c(n) for n in ch]]])
    m = lambda n: (f"${big(n)}$ төгрөг", f"${big(n)}$ tugriks")
    return P(f"Дансны дөрвөн гүйлгээ (төгрөг).{tb(0)}Эцэст нь ${big(end)}$ төгрөг үлдсэн. Анх хэдэн төгрөг байсан бэ?", f"Four entries on an account (in tugriks).{tb(1)}The balance afterwards was ${big(end)}$ tugriks. What was it at the start?", m(st),
             [(m(end + s), "wrong-operation", ("Эцсийн үлдэгдлээс нийт өөрчлөлтийг хасна.", "Take the total change away from the final balance.")), (m(s if s > 0 else -s), "missed-term", ("Энэ нь зөвхөн нийт өөрчлөлт.", "That is only the total change.") if s > 0 else ("Энэ нь зөвхөн нийт өөрчлөлтийн хэмжээ. Анхны үлдэгдлийг олно.", "That is only the size of the total change. Find the starting balance.")), (m(end - ch[-1]), "missed-term", ("Зөвхөн сүүлийн гүйлгээг буцаажээ.", "Only the last entry was undone.")), (m(end + sum(abs(n) for n in ch)), "sizes-only")],
             (f"Нийт өөрчлөлт ${big(s)}$. Анх ${big(end)} - {f'({big(s)})' if s < 0 else big(s)} = {big(st)}$ төгрөг байсан.", f"The total change is ${big(s)}$. The start was ${big(end)} - {f'({big(s)})' if s < 0 else big(s)} = {big(st)}$ tugriks."),
             ("Дөрвөн өөрчлөлтийн нийлбэрийг олоорой.", "Find the sum of the four changes."), [f"Eq({st} + {' + '.join(f'({n})' for n in ch)}, {end})"])


@G_.kind("compare", 2, [(5, "2", 8, "3"), (4, "1.8", 10, "5"), (6, "1.5", 8, "2.4")])
def _(t1, l1, t2, l2):
    a, b = -Q(l1) / t1, -Q(l2) / t2
    fast = "АБ"[0 if a < b else 1]
    lat = {"А": "A", "Б": "B"}
    slow = "Б" if fast == "А" else "А"
    f, s = min(a, b), max(a, b)
    o = lambda n, v: (f"{n} сав, ${dec(v)}$ л", f"tank {lat[n]}, ${dec(v)}$ L")
    return P(f"А сав ${t1}$ минутад ${l1}$ л, Б сав ${t2}$ минутад ${l2}$ л ус алджээ. Аль нь хурдан алдаж байна вэ? Тэр савны минут тутмын өөрчлөлтийг тэмдэгтэй тоогоор бичээрэй.", f"Tank A loses ${l1}$ L in ${t1}$ minutes and tank B loses ${l2}$ L in ${t2}$ minutes. Which leaks faster? Write its change per minute as a signed number.", o(fast, f),
             [(o(slow, s), "negatives-order", ("Абсолют утга ихтэй нь хурдан алдана.", "The larger size leaks faster.")), (o(fast, -f), "sign-lost", ("Ус багасаж байгаа тул өөрчлөлт сөрөг.", "The water goes down, so the change is negative.")), (o(slow, -s), "sign-lost")],
             (f"А: $-{l1} \\div {t1} = {dec(a)}$, Б: $-{l2} \\div {t2} = {dec(b)}$ литр. {fast} сав илүү хурдан алдаж байна.", f"A: $-{l1} \\div {t1} = {dec(a)}$, B: $-{l2} \\div {t2} = {dec(b)}$ litres. Tank {lat[fast]} leaks faster."),
             ("Сав бүрийн нэг минутын өөрчлөлтийг олоорой.", "Find the change in one minute for each tank."), [f"Eq(-{S(l1)}/{t1}, {S(a)})", f"Eq(-{S(l2)}/{t2}, {S(b)})", f"{S(f)} < {S(s)}"])


@G_.kind("figure", 3, [([(0, -5), (2, -6), (4, -4), (6, 1), (8, 3), (10, 0), (12, -3)], 8, 12), ([(0, -3), (2, -4), (4, -5), (6, -2), (8, 2), (10, 4), (12, 1)], 4, 8), ([(0, 2), (2, 1), (4, -1), (6, -3), (8, -6), (10, -4), (12, -5)], 0, 8)])
def _(path, a, b):
    y = dict(path)
    d = y[b] - y[a]
    r = Q(d, b - a)
    fig = tuple(plane(x=(0, 12), y=(-6, 4), paths=[path], points=path, data=True, xStep=2, yStep=1, xLabel=x, yLabel=yl) for x, yl in (("Цаг", "Температур, °C"), ("Hours", "Temperature, °C")))
    return P(f"Графикаас харахад ${a}$ цагаас ${b}$ цаг хүртэл температур цаг тутамд дунджаар хэдэн градусаар өөрчлөгдсөн бэ? Тэмдэгтэй тоогоор бичээрэй.", f"In the graph, by how many degrees an hour did the temperature change on average from hour ${a}$ to hour ${b}$? Write a signed number.",
             f"${dec(r)}^\\circ$", [(f"${dec(-r)}^\\circ$", "sign-lost"), (f"${d}^\\circ$", "missed-term", ("Энэ нь нийт өөрчлөлт. Цагийн тоонд хуваах үлджээ.", "That is the whole change. Divide by the hours.")), (f"${dec(Q(y[a] + y[b], b - a))}^\\circ$", "minus-negative", WHY["minus-negative"] if y[a] < 0 else (f"Эхний утга ${y[a]}$ эерэг тул түүнийг нэмэхгүй, хасна: ${y[b]} - {y[a]}$.", f"The first reading ${y[a]}$ is positive, so subtract it, do not add it: ${y[b]} - {y[a]}$.")), (f"${dec(Q(y[b], b - a))}^\\circ$", "missed-term")],
             (f"${y[a]}^\\circ$ байснаа ${y[b]}^\\circ$ болжээ. ${y[b]} - {br(y[a])} = {d}$, ${d} \\div {b-a} = {dec(r)}$.", f"It went from ${y[a]}^\\circ$ to ${y[b]}^\\circ$. ${y[b]} - {br(y[a])} = {d}$ and ${d} \\div {b-a} = {dec(r)}$."),
             ("Сүүлийн утгаас эхний утгыг хасаарай.", "Subtract the first reading from the last."), [f"Eq(({y[b]} - ({y[a]}))/Integer({b-a}), {S(r)})"], fig=fig)


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Алдааг нэрлээд зөв хариуг бичнэ.", "Name the mistake, then give the right answer."),
         ("Тэмдэгтэй тооны үйлдэлд гардаг түгээмэл алдааг таних.", "Recognise the usual mistakes with signed numbers."),
         ("Мөр бүрийн тэмдэг ба үйлдлийг шалгана.", "Check the sign and the operation on every line."))


@G.kind("find-the-mistake", 1, [(Q(-3, 4), Q(1, 4)), (Q(5, 8), Q(-7, 8)), (Q(-2, 9), Q(5, 9))])
def _(a, b):
    s = a + b
    w = (abs(a) + abs(b)) * (1 if s > 0 else -1)
    return P(f"Билгүүн ${rat(a)} + {br(b)} = {rat(w)}$ гэж бодов. Зөв хариуг олж, алдааг нь хэлээрэй.", f"Bilguun wrote ${rat(a)} + {br(b)} = {rat(w)}$. Find the right answer and say what went wrong.",
             (f"${rat(s)}$, тэмдэг өөр тул хасах ёстой", f"${rat(s)}$, the signs differ, so subtract"),
             [((f"${rat(-w)}$, зөвхөн тэмдэг нь буруу", f"${rat(-w)}$, only the sign is wrong"), "added-sizes"), ((f"${rat(w)}$, алдаагүй", f"${rat(w)}$, there is no mistake"), "added-sizes"), ((f"${rat(-s)}$, тэмдэг өөр тул хасах ёстой", f"${rat(-s)}$, the signs differ, so subtract"), "sign-lost")],
             (f"Тэмдэг өөр: ${rat(max(abs(a), abs(b)))} - {rat(min(abs(a), abs(b)))} = {rat(abs(s))}$. Абсолют утга ихтэй нь {SIGN[1 if s > 0 else -1][0]} тул ${rat(s)}$.", f"The signs differ: ${rat(max(abs(a), abs(b)))} - {rat(min(abs(a), abs(b)))} = {rat(abs(s))}$. The larger size is {SIGN[1 if s > 0 else -1][1]}, so the answer is ${rat(s)}$."),
             ("Хоёр тооны тэмдгийг хараарай.", "Look at the two signs."), [f"Eq({S(a)} + {S(b)}, {S(s)})", f"Ne({S(w)}, {S(s)})"])


@G.kind("find-the-mistake", 1, [("-2.5", "-1.5"), ("-0.7", "-0.6"), ("-3.2", "-4")])
def _(x, y):
    a, b = Q(x), Q(y)
    s = a + b
    return P(f"Анужин «Хоёр хасах нэмэх болно» гээд ${x} + ({y}) = {dec(-s)}$ гэж бичив. Түүний дүрэм энд тохирох уу? Зөв хариуг бичээрэй.", f"Anujin said “two minuses make a plus” and wrote ${x} + ({y}) = {dec(-s)}$. Does that rule apply here? Give the right answer.",
             (f"Үгүй, ${dec(s)}$", f"no, ${dec(s)}$"), [((f"Тийм, ${dec(-s)}$", f"yes, ${dec(-s)}$"), "sign-lost", ("Энэ дүрэм үржүүлэх, хуваахад л үйлчилнэ.", "That rule is only for multiplying and dividing.")), ((f"Үгүй, ${dec(a-b)}$", f"no, ${dec(a-b)}$"), "subtracted-sizes"), ((f"Үгүй, ${dec(b-a)}$", f"no, ${dec(b-a)}$"), "subtracted-sizes")],
             (f"Дүрэм нь үржүүлэх, хуваахад хамаарна. Хоёр сөрөг тооны нийлбэр сөрөг: ${dec(s)}$.", f"The rule is for multiplying and dividing. Two negatives add to a negative: ${dec(s)}$."),
             ("Хоёр өрийг нэмбэл юу гарах вэ?", "What do two debts add up to?"), [f"Eq({S(a)} + {S(b)}, {S(s)})"])


@G.kind("find-the-mistake", 2, [(Q(-1, 2), Q(-1, 3)), (Q(-2, 5), Q(-1, 4)), (Q(-1, 2), Q(-2, 7))])
def _(a, b):
    s = a + b
    w = Q(a.p + b.p, a.q + b.q)
    n = a.q * b.q
    return P(f"Тэмүүлэн ${rat(a)} + {br(b)} = {rat(w)}$ гэж бодов. Бутархайг ингэж нэмж болох уу? Зөв хариуг бичээрэй.", f"Temuulen wrote ${rat(a)} + {br(b)} = {rat(w)}$. Can fractions be added this way? Give the right answer.",
             (f"Үгүй, ${rat(s)}$", f"no, ${rat(s)}$"),
             [((f"Тийм, ${rat(w)}$", f"yes, ${rat(w)}$"), "tops-and-bottoms"), ((f"Үгүй, ${rat(-s)}$", f"no, ${rat(-s)}$"), "sign-lost"), ((f"Үгүй, ${rat(-w)}$", f"no, ${rat(-w)}$"), "tops-and-bottoms")],
             (f"Сөрөг тоо нэмэхэд нийлбэр ${rat(a)}$ тооноос багасах ёстой, гэтэл ${rat(w)} > {rat(a)}$. Зөв нь $-{F(-a*n, n)} - {F(-b*n, n)} = {rat(s)}$.", f"Adding a negative must give less than ${rat(a)}$, but ${rat(w)} > {rat(a)}$. The right sum is $-{F(-a*n, n)} - {F(-b*n, n)} = {rat(s)}$."),
             ("Сөрөг тоо нэмэхэд дүн ихсэх үү, багасах уу?", "Does adding a negative make the result larger or smaller?"), [f"Eq({S(a)} + {S(b)}, {S(s)})", f"{S(w)} > {S(a)}"])


@G.kind("find-the-mistake", 2, [(Q(-1, 2), Q(3, 4)), (Q(5, 6), Q(-2, 3)), (Q(-4, 7), Q(-8, 21))])
def _(a, b):
    s = a / b
    w = b / a
    return P(f"Номин ${rat(a)} \\div {br(b)} = {rat(1/a)} \\cdot {br(b)} = {rat(w)}$ гэж бодов. Алдааг хэлж, зөв хариуг бичээрэй.", f"Nomin wrote ${rat(a)} \\div {br(b)} = {rat(1/a)} \\cdot {br(b)} = {rat(w)}$. Say what went wrong and give the right answer.",
             (f"хуваагчийг урвуулах ёстой, ${rat(s)}$", f"the divisor should be flipped, ${rat(s)}$"),
             [((f"аль нь ч урвуулах ёсгүй, ${rat(a*b)}$", f"nothing should be flipped, ${rat(a*b)}$"), "not-flipped"), ((f"зөвхөн тэмдэг буруу, ${rat(-w)}$", f"only the sign is wrong, ${rat(-w)}$"), "flip-wrong"), ((f"хуваагчийг урвуулах ёстой, ${rat(-s)}$", f"the divisor should be flipped, ${rat(-s)}$"), "sign-lost")],
             (f"Хуваагдагч хэвээр үлдэнэ: ${rat(a)} \\cdot {br(1/b)} = {rat(s)}$.", f"The first number stays: ${rat(a)} \\cdot {br(1/b)} = {rat(s)}$."),
             ("Аль бутархай урвуулагдсан байна вэ?", "Which fraction was flipped?"), [f"Eq({S(a)}/{S(b)}, {S(s)})", f"Eq({S(1/a)}*{S(b)}, {S(w)})", f"Ne({S(w)}, {S(s)})"])


@G.kind("find-the-mistake", 2, [((-3, 2, -5, 2),), ((4, -6, -1, -5),), ((-2, -7, 3, 0),)])
def _(v):
    s = Q(sum(v), 4)
    a = Q(sum(abs(x) for x in v), 4)
    L = ",\\ ".join(map(str, v))
    e = " + ".join(str(x) if i == 0 else str(br(x)) for i, x in enumerate(v))
    w = Q(sum(v), 2)
    return P(f"Сүхээ ${L}$ тоонуудын дунджийг ${rat(a)}$ гэж олов. Тэр ямар алдаа гаргасан бэ? Зөв дунджийг бичээрэй.", f"Sukhee found the mean of ${L}$ to be ${rat(a)}$. What was the mistake? Give the right mean.",
             (f"сөрөг тэмдгийг орхисон, ${rat(s)}$", f"the minus signs were dropped, ${rat(s)}$"),
             [((f"буруу тоонд хуваасан, ${rat(w)}$", f"divided by the wrong number, ${rat(w)}$"), "arith", ("Дөрвөн тоо байгаа тул $4$-т хуваасан нь зөв.", "There are four numbers, so dividing by $4$ was right.")), ((f"сөрөг тэмдгийг орхисон, ${rat(-s)}$", f"the minus signs were dropped, ${rat(-s)}$"), "sign-lost"), ((f"алдаагүй, ${rat(a)}$", f"there is no mistake, ${rat(a)}$"), "sizes-only")],
             (f"Нийлбэр нь ${e} = {sum(v)}$, дундаж нь ${sum(v)} \\div 4 = {rat(s)}$.", f"The sum is ${e} = {sum(v)}$, so the mean is ${sum(v)} \\div 4 = {rat(s)}$."),
             ("Нийлбэрийг тэмдэгтэй нь бодоорой.", "Add the numbers with their signs."), [f"Eq(({'+'.join(f'({x})' for x in v)})/Integer(4), {S(s)})", f"Ne({S(a)}, {S(s)})"])


@G.kind("find-the-mistake", 2, [(Q(1, 2), Q(1, 4), -6), (Q(-3), Q(1, 5), -10), (Q(5, 2), Q(-1, 2), 8)])
def _(a, b, c):
    s = a + b * c
    w = (a + b) * c
    return P(f"Марал ${rat(a)} + {br(b)} \\cdot {br(c)} = {br(a+b)} \\cdot {br(c)} = {rat(w)}$ гэж бодов. Алдааг хэлж, зөв хариуг бичээрэй.", f"Maral wrote ${rat(a)} + {br(b)} \\cdot {br(c)} = {br(a+b)} \\cdot {br(c)} = {rat(w)}$. Say what went wrong and give the right answer.",
             (f"эхлээд үржүүлэх ёстой, ${rat(s)}$", f"multiply first, ${rat(s)}$"), [((f"эхлээд үржүүлэх ёстой, ${rat(-s)}$", f"multiply first, ${rat(-s)}$"), "sign-lost"), ((f"зөвхөн тэмдэг буруу, ${rat(-w)}$", f"only the sign is wrong, ${rat(-w)}$"), "order-of-operations"), ((f"алдаагүй, ${rat(w)}$", f"there is no mistake, ${rat(w)}$"), "order-of-operations")],
             (f"${br(b)} \\cdot {br(c)} = {rat(b*c)}$, дараа нь ${rat(a)} + {br(b*c)} = {rat(s)}$.", f"${br(b)} \\cdot {br(c)} = {rat(b*c)}$, then ${rat(a)} + {br(b*c)} = {rat(s)}$."),
             ("Аль үйлдлийг түрүүлж хийх вэ?", "Which operation comes first?"), [f"Eq({S(a)} + {S(b)}*({c}), {S(s)})", f"Ne({S(w)}, {S(s)})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог үйлдэл", "Mixed operations"),
         ("Хаалт, дараа нь үржүүлэх ба хуваах, эцэст нь нэмэх ба хасах.", "Brackets first, then multiply and divide, then add and subtract."),
         ("Хэд хэдэн үйлдлийг зөв дарааллаар хийж, урвуугаар нь ч бодох.", "Carry out several operations in order, and work backwards too."),
         ("Алхам бүрийн хариуг тэмдэгтэй нь бичиж явна.", "Write the result of each step with its sign."))


@H.kind("multi-step", 2, [(Q(1, 2), Q(3, 4), Q(-2, 3)), (Q(-5, 6), Q(-1, 2), Q(4, 3)), (Q(1, 4), Q(-3, 5), Q(-5, 8))])
def _(a, b, c):
    s = a - b * c
    return P(f"Бодоорой: ${rat(a)} - {br(b)} \\cdot {br(c)}$.", f"Work out ${rat(a)} - {br(b)} \\cdot {br(c)}$.", f"${rat(s)}$",
             [(f"${rat((a - b)*c)}$", "order-of-operations"), (f"${rat(a + b*c)}$", "minus-negative", WHY["minus-negative"] if b*c < 0 else (f"Үржвэр ${rat(b*c)}$ эерэг тул түүнийг нэмэхгүй, хасна.", f"The product ${rat(b*c)}$ is positive, so it is subtracted, not added.")), (f"${rat(-s)}$", "sign-lost"), (f"${rat(s + Q(1, 2))}$", "arith")],
             (f"${br(b)} \\cdot {br(c)} = {rat(b*c)}$. ${rat(a)} - {br(b*c)} = {rat(s)}$.",) * 2, ("Эхлээд үржвэрийг олоорой.", "Find the product first."), [f"Eq({S(a)} - {S(b)}*{S(c)}, {S(s)})"])


@H.kind("multi-step", 2, [("-0.4", "2.5", "-3"), ("1.2", "-0.5", "-4"), ("-2.5", "-1.6", "0.4")])
def _(x, y, z):
    a, b, c = map(Q, (x, y, z))
    s = a * (b - c)
    return P(f"$a = {x}$, $b = {y}$, $c = {z}$ бол $a(b - c)$ илэрхийллийн утгыг олоорой.", f"Find the value of $a(b - c)$ when $a = {x}$, $b = {y}$ and $c = {z}$.", f"${dec(s)}$",
             [(f"${dec(a*(b + c))}$", "minus-negative", WHY["minus-negative"] if c < 0 else (f"$c$ эерэг тоо тул хасна: ${y} - {z}$.", f"$c$ is positive, so subtract it: ${y} - {z}$.")), (f"${dec(a*b - c)}$", "order-of-operations", ("$a$ хаалт доторх хоёр гишүүнийг хоёуланг нь үржүүлнэ.", "$a$ multiplies both terms in the bracket.")), (f"${dec(-s)}$", "sign-lost"), (f"${dec(s*10)}$", "place-value")],
             (f"$b - c = {y} - {br(c, dec)} = {dec(b-c)}$. ${x} \\cdot {br(b-c, dec)} = {dec(s)}$.",) * 2, ("Эхлээд хаалт доторхыг бодоорой.", "Work out the bracket first."), [f"Eq({S(a)}*({S(b)} - {S(c)}), {S(s)})"])


@H.kind("multi-step", 3, [(Q(-3, 4), Q(1, 2), Q(2, 3)), (Q(5, 6), Q(1, 4), Q(2, 3)), (Q(-2, 5), Q(-1, 2), Q(3, 10))])
def _(n, a, b):
    d = a - b
    s = n / d
    return P(f"${rat(n)} \\div \\left({rat(a)} - {rat(b)}\\right)$ илэрхийллийн утгыг олоорой.", f"Find the value of ${rat(n)} \\div \\left({rat(a)} - {rat(b)}\\right)$.", f"${rat(s)}$",
             [(f"${rat(-s)}$", "sign-lost"), (f"${rat(n*d)}$", "not-flipped"), (f"${rat(n/a - b)}$", "order-of-operations"), (f"${rat(d/n)}$", "flip-wrong")],
             (f"${rat(a)} - {rat(b)} = {rat(d)}$. ${rat(n)} \\div {br(d)} = {rat(n)} \\cdot {br(1/d)} = {rat(s)}$.",) * 2, ("Хаалт доторх ялгаврыг эхлээд олно.", "Find the difference in the bracket first."), [f"Eq({S(n)}/({S(a)} - {S(b)}), {S(s)})"])


@H.kind("open", 3, [(("-2", "0.5", "3"), 0), (("1.5", "4", "-2"), 1), (("-6", "0.25", "1.5"), 0)])
def _(t, w):
    a, b, c = map(Q, t)
    C_ = br(c, dec)
    if w == 0:  # a · b - c  ->  a · (b - c)
        e, good, v = f"{t[0]} \\cdot {t[1]} - {C_}", f"{t[0]} \\cdot ({t[1]} - {C_})", a * (b - c)
        plain, bad2 = a * b - c, f"({t[0]} \\cdot {t[1]}) - {C_}"
        bad = f"{t[0]} \\cdot {t[1]} - ({t[2]})"
        chk = f"Eq({S(a)}*({S(b)} - {S(c)}), {S(v)})"
    else:  # a - b · c  ->  (a - b) · c
        e, good, v = f"{t[0]} - {t[1]} \\cdot {C_}", f"({t[0]} - {t[1]}) \\cdot {C_}", (a - b) * c
        plain, bad2 = a - b * c, f"{t[0]} - ({t[1]} \\cdot {C_})"
        bad = f"({t[0]}) - {t[1]} \\cdot {C_}"
        chk = f"Eq(({S(a)} - {S(b)})*{S(c)}, {S(v)})"
    same = (f"Хаалтгүй үеийнхтэй адил ${dec(plain)}$ гарна.", f"This gives ${dec(plain)}$, the same as without brackets.")
    return P(f"${e} = {dec(v)}$ тэнцэтгэл үнэн болохын тулд нэг хос хаалт тавиарай.", f"Add one pair of brackets so that ${e} = {dec(v)}$ is true.", f"${good} = {dec(v)}$",
             [(f"${bad2} = {dec(v)}$", "order-of-operations", same), (f"${bad} = {dec(v)}$", "order-of-operations", same), (f"$({e}) = {dec(v)}$", "order-of-operations", same)],
             (f"Хаалтгүй бол ${dec(plain)}$ гарна. ${good} = {dec(v)}$.", f"Without brackets it gives ${dec(plain)}$. ${good} = {dec(v)}$."), ("Хасахыг түрүүлж хийвэл юу гарах вэ?", "What happens if the subtraction is done first?"), [chk, f"Ne({S(plain)}, {S(v)})"])


@H.kind("figure", 3, [(-3, 1, 4, Q(-9, 4), Q(1, 2)), (-2, 2, 3, Q(-5, 3), Q(1, 3)), (-4, 0, 2, Q(-7, 2), Q(-1, 2))])
def _(lo, hi, d, a, b):
    m = (a + b) / 2
    return P("$A$ ба $B$ цэгийн яг дунд орших цэгт ямар тоо харгалзах вэ?", "What number is exactly halfway between $A$ and $B$?", f"${rat(m)}$",
             [(f"${rat((b - a)/2)}$", "wrong-integer", ("Энэ нь хагас зай. Түүнийг $A$ цэгийн тоон дээр нэмнэ.", "That is half the distance. Add it to the number at $A$.")), (f"${rat(a + b)}$", "missed-term", (f"Хоёрт хуваах үлджээ.", "It still has to be divided by two.")), (f"${rat(-m)}$", "sign-lost"), (f"${rat(b - a)}$", "wrong-operation", ("Энэ нь $AB$ хэрчмийн урт.", "That is the length of $AB$."))],
             (f"$A$ нь ${rat(a)}$, $B$ нь ${rat(b)}$. Хагас нийлбэр: $\\left({rat(a)} + {br(b)}\\right) \\div 2 = {rat(m)}$.", f"$A$ is ${rat(a)}$ and $B$ is ${rat(b)}$. Half the sum: $\\left({rat(a)} + {br(b)}\\right) \\div 2 = {rat(m)}$."),
             ("Хоёр тооны дунджийг олоорой.", "Find the mean of the two numbers."), [f"Eq({S(m)} - {S(a)}, {S(b)} - {S(m)})"], fig=nline(lo, hi, d, [("A", a), ("B", b)]))


@H.kind("reverse", 3, [(Q(-3, 4), Q(2), Q(-1, 2)), (Q(2, 5), Q(1), Q(-3)), (Q(-1, 2), Q(5), Q(-4))])
def _(k, s, r):
    x = (r + s) / k
    return P(f"Нэг тоог ${rat(k)}$ тоогоор үржүүлээд, гарсан дүнгээс {W(s, 'acc')} хасахад ${rat(r)}$ гарав. Анхны тоог олоорой.", f"A number was multiplied by ${rat(k)}$, then ${rat(s)}$ was subtracted, giving ${rat(r)}$. Find the number.", f"${rat(x)}$",
             [(f"${rat((r - s)/k)}$", "wrong-operation", ("Хасахыг нэмэх үйлдлээр буцаана.", "Undo the subtraction by adding.")), (f"${rat(-x)}$", "sign-lost"), (f"${rat(r*k - s)}$", "order-reversed", ("Үйлдлүүдийг урагш биш, буцаан хийнэ.", "Work backwards, not forwards.")), (f"${rat((r + s)*k)}$", "wrong-operation")],
             (f"Буцаана: ${rat(r)} + {rat(s)} = {rat(r+s)}$, ${rat(r+s)} \\div {br(k)} = {rat(x)}$.", f"Work backwards: ${rat(r)} + {rat(s)} = {rat(r+s)}$, then ${rat(r+s)} \\div {br(k)} = {rat(x)}$."),
             ("Сүүлийн үйлдлээс эхэлж буцаагаарай.", "Undo the last step first."), [f"Eq({S(k)}*{S(x)} - {S(s)}, {S(r)})"])


@H.kind("compare", 3, [((Q(-4), Q(-3, 2), Q(1, 2), Q(5)),), ((Q(-6), Q(-1, 3), Q(3, 4), Q(2)),), ((Q(-5, 2), Q(-2), Q(3, 2), Q(4)),)])
def _(v):
    ps = [(v[i] * v[j], v[i], v[j]) for i in range(4) for j in range(i)]
    mn, mx = min(ps), max(ps)
    return P(f"${',\\ '.join(rat(x) for x in v)}$ тоонуудын дурын хоёрыг хооронд нь үржүүлнэ. Гарч болох хамгийн бага үржвэрийг олоорой.", f"Any two of ${',\\ '.join(rat(x) for x in v)}$ are multiplied together. What is the smallest possible product?", f"${rat(mn[0])}$",
             [(f"${rat(v[0]*v[1])}$", "sign-lost", ("Хоёр сөрөг тооны үржвэр эерэг.", "Two negatives give a positive product.")), (f"${rat(v[1]*v[2])}$", "negatives-order", ("Сөрөг тоонуудаас абсолют утга ихтэй нь бага.", "Among negatives the larger size is the smaller number.")), (f"${rat(v[1]*v[3])}$", "negatives-order", ("Абсолют утга хамгийн ихтэй сөрөг үржвэрийг хайна.", "Look for the negative product with the largest size."))],
             (f"Үржвэр сөрөг, абсолют утга нь хамгийн их байх ёстой: ${rat(v[0])} \\cdot {rat(v[3])} = {rat(mn[0])}$.", f"It must be negative with the largest size: ${rat(v[0])} \\cdot {rat(v[3])} = {rat(mn[0])}$."),
             ("Хамгийн бага үржвэр ямар тэмдэгтэй байх вэ?", "What sign will the smallest product have?"), [f"Eq(Min({','.join(S(p[0]) for p in ps)}), {S(mn[0])})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхамтай, арга олж бодох бодлого.", "Stretch problems that need a plan and several steps."),
         ("Тэмдэгтэй тооны бүх үйлдлийг хамтад нь ашиглах.", "Use every operation on signed numbers together."),
         ("Эхний хэдэн алхмыг бодоод зүй тогтлыг нь хараарай.", "Work out the first few steps and look for a pattern."))


@X.kind("multi-step", 5, [(10,), (15,), (20,)])
def _(n):
    s = Q((-1)**(n - 1), n)
    e = f"\\left(\\frac{{1}}{{2}} - 1\\right) \\cdot \\left(\\frac{{1}}{{3}} - 1\\right) \\cdot \\ldots \\cdot \\left(\\frac{{1}}{{{n}}} - 1\\right)"
    return P(f"Үржвэрийг олоорой: ${e}$.", f"Find the product ${e}$.", f"${rat(s)}$",
             [(f"${rat(-s)}$", "even-count", (f"Үржигдэхүүн {n} биш, ${n-1}$ байна.".replace(f"{n} биш", f"${n}$ биш"), f"There are ${n-1}$ factors, not ${n}$.")), (f"${rat(s*(n-1))}$", "missed-term", ("Энэ нь зөвхөн сүүлийн үржигдэхүүний хэмжээ.", "That is only the size of the last factor.")), (f"${rat(Q(1, n-1) if s > 0 else Q(-1, n-1))}$", "one-step-off")],
             (f"Үржигдэхүүнүүд нь $-{F(1, 2)},\\ -{F(2, 3)},\\ \\ldots,\\ -{F(n-1, n)}$. Дараалсан хүртвэр, хуваарь хураагдаж ${F(1, n)}$ үлдэнэ. Сөрөг үржигдэхүүн ${n-1}$ тул хариу ${rat(s)}$.", f"The factors are $-{F(1, 2)},\\ -{F(2, 3)},\\ \\ldots,\\ -{F(n-1, n)}$. Tops cancel with bottoms, leaving ${F(1, n)}$. There are ${n-1}$ negative factors, so the answer is ${rat(s)}$."),
             ("Хаалт бүрийг нэг бутархай болгоод хураагаарай.", "Turn each bracket into one fraction, then cancel."), [f"Eq({'*'.join(f'(Rational(1,{k})-1)' for k in range(2, n+1))}, {S(s)})"])


@X.kind("multi-step", 5, [(Q(1, 2), Q(3, 4), -2), (Q(1, 3), Q(1, 2), -1), (Q(2, 5), Q(1, 2), -1)])
def _(r, l, g):
    x, n = Q(0), 0
    while x > g:
        x += r if n % 2 == 0 else -l
        n += 1
    assert x == g or x < g
    naive = 2 * abs(g) / (l - r)
    exact = x == g
    pairs = n // 2
    d = r - l
    return P(f"Царцаа $0$ цэгээс эхэлж баруун тийш ${rat(r)}$, зүүн тийш ${rat(l)}$ нэгж ээлжлэн үсэрнэ. Анх удаа ${g}$ цэгт {'хүрэх' if exact else 'хүрэх эсвэл зүүн талд нь гарах'} хүртэл хэдэн удаа үсрэх вэ?", f"A grasshopper starts at $0$ and jumps ${rat(r)}$ to the right, then ${rat(l)}$ to the left, in turn. How many jumps until it first {'reaches' if exact else 'reaches or passes'} ${g}$?", f"${n}$",
             [(f"${pairs}$", "missed-term", ("Энэ нь хос үсрэлтийн тоо.", "That is the number of pairs of jumps.")), (f"${n-1}$", "one-step-off"), (f"${n+2}$", "one-step-off", ("Нэг хос үсрэлтийг илүү тоолжээ.", "One extra pair of jumps was counted.")), (f"${n+1}$", "one-step-off")],
             (f"Хоёр үсрэлт нийлээд ${rat(r)} - {rat(l)} = {rat(d)}$. ${pairs}$ хосын дараа ${rat(d)} \\cdot {pairs} = {rat(d*pairs)}$. Өмнөх хосын дараа ${rat(d*(pairs-1))}$ байсан тул хариу ${n}$ үсрэлт.", f"Two jumps together make ${rat(r)} - {rat(l)} = {rat(d)}$. After ${pairs}$ pairs: ${rat(d)} \\cdot {pairs} = {rat(d*pairs)}$. One pair earlier it was at ${rat(d*(pairs-1))}$, so it takes ${n}$ jumps."),
             ("Хоёр үсрэлтийн дараа хаана байх вэ?", "Where is it after two jumps?"), [f"Eq({n}, 2*{pairs})", f"{pairs}*({S(r)} - {S(l)}) <= {g}", f"{pairs-1}*({S(r)} - {S(l)}) > {g}"])


@X.kind("reverse", 4, [(5, "-1.2", "-0.5"), (4, "0.75", "-1"), (6, "-2.5", "-1.6")])
def _(n, m1, m2):
    a, b = Q(m1), Q(m2)
    x = n * a - (n - 1) * b
    return P(f"${n}$ тооны дундаж ${m1}$. Нэг тоог нь хасахад үлдсэн тоонуудын дундаж ${m2}$ болов. Хассан тоог олоорой.", f"The mean of ${n}$ numbers is ${m1}$. When one number is removed, the mean of the rest is ${m2}$. Find the number removed.", f"${dec(x)}$",
             [(f"${dec(a - b)}$", "missed-term", ("Дунджуудыг биш, нийлбэрүүдийг хасна.", "Subtract the totals, not the means.")), (f"${dec(-x)}$", "order-reversed"), (f"${dec(n*a - n*b)}$", "one-step-off", (f"Үлдсэн тоо ${n-1}$ ширхэг.", f"There are ${n-1}$ numbers left.")), (f"${dec(n*a + (n-1)*b)}$", "minus-negative")],
             (f"Эхний нийлбэр ${n} \\cdot {br(a, dec)} = {dec(n*a)}$, дараах нийлбэр ${n-1} \\cdot {br(b, dec)} = {dec((n-1)*b)}$. ${dec(n*a)} - {br((n-1)*b, dec)} = {dec(x)}$.", f"The first total is ${n} \\cdot {br(a, dec)} = {dec(n*a)}$ and the second ${n-1} \\cdot {br(b, dec)} = {dec((n-1)*b)}$. ${dec(n*a)} - {br((n-1)*b, dec)} = {dec(x)}$."),
             ("Дунджаас нийлбэрийг нь олоорой.", "Find the totals from the means."), [f"Eq(({n}*{S(a)} - {S(x)})/{n-1}, {S(b)})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
