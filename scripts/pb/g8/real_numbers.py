# -*- coding: utf-8 -*-
"""Grade 8 · The real number system.

Skill: say which set a number belongs to, move between fractions and decimals,
turn a repeating decimal into a fraction, and place a root between integers.
What goes wrong: every root is "irrational", a long decimal is "irrational",
the bar covers the wrong digits, the root is halved instead of rooted.
Can do it: puts fractions, decimals and roots in order and can defend it.
"""
from math import isqrt

from bank_kit import WHY, F, P, Part, R, W, big, rat, table
from sympy import Rational as Q

UNIT, PREFIX = "the-real-number-system", "g8-rn"
TITLE = ("Бодит тооны систем", "The Real Number System")
BLURB = ("Рационал ба иррационал тоог ялгах, үет аравтын бутархайг энгийн бутархай болгох, язгуурыг хоёр бүхэл тооны хооронд байрлуулах, бодит тоонуудыг жиших.",
         "Telling rational from irrational, turning repeating decimals into fractions, placing roots between integers and comparing real numbers.")
MASTERY = {
    "skill": ("Тоо аль олонлогт хамаарахыг хэлж, бутархай ба аравтын бичлэгийн хооронд шилжүүлж, язгуурын байрыг тоон шулуун дээр олно.",
              "Say which set a number belongs to, move between fractions and decimals, and place a root on the number line."),
    "mistakes": [
        ("Язгуур тэмдэгтэй тоо бүрийг иррационал гэж үзэх.", "Calling every number with a root sign irrational."),
        ("Урт аравтын бутархайг иррационал гэж үзэх.", "Calling a long decimal irrational."),
        ("Үеийн уртыг буруу тоолж, буруу тоогоор үржүүлэх.", "Miscounting the repeating block and multiplying by the wrong power of ten."),
        ("Язгуур авахын оронд хоёрт хуваах.", "Halving instead of taking the root."),
        ("Сөрөг тоонуудыг эерэг мэт жиших.", "Comparing negatives as if they were positive."),
    ],
    "canDo": ("Бутархай, аравтын бутархай, язгуурыг өсөх дарааллаар байрлуулж, шийдлээ үндэслэнэ.",
              "Put fractions, decimals and roots in order and justify the order."),
}
WHY.update({
    "root-is-irrational": ("Язгуур тэмдэг байх нь хангалтгүй. Доорх тоо гүйцэд квадрат эсэхийг шалгаарай.", "A root sign is not enough. Check whether the number inside is a perfect square."),
    "long-is-irrational": ("Үет буюу төгсгөлөг аравтын бутархай үргэлж рационал.", "A repeating or terminating decimal is always rational."),
    "wrong-set": ("Энэ олонлогийн тодорхойлолтыг дахин хараарай.", "Look again at what this set contains."),
    "wrong-block": ("Үед хэдэн цифр байгааг дахин тоолоорой.", "Count the digits in the repeating block again."),
    "place-value": ("Аравтын орныг буруу тоолжээ.", "The decimal place was miscounted."),
    "digits-as-decimal": ("Хүртвэр, хуваарийг цифр болгож бичиж болохгүй. Хуваана.", "The top and bottom are not the digits. Divide."),
    "halved": ("Язгуур авахын оронд хоёрт хуваажээ.", "Halved instead of taking the root."),
    "squared": ("Язгуур авахын оронд квадрат зэрэгт дэвшүүлжээ.", "Squared instead of taking the root."),
    "next-square": ("Дэргэдэх гүйцэд квадратыг буруу сонгожээ.", "The wrong neighbouring perfect square was used."),
    "negatives": ("Сөрөг тоонуудад модуль их нь бага.", "Among negatives the one with the larger size is smaller."),
    "wrong-reason": ("Энэ шалтгаан буруу.", "This reason is not right."),
    "not-simplified": ("Бутархайг зөв хялбарчлаарай.", "Reduce the fraction correctly."),
    "order-reversed": ("Дараалал урвуу байна.", "The order is reversed."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
})


def bar(ip, pre, per):
    return f"{ip}.{pre}\\overline{{{per}}}"


def val(ip, pre, per):
    k, n = len(pre), len(per)
    return Q(ip) + (Q(int(pre), 10**k) if pre else 0) + Q(int(per), 10**k * (10**n - 1))


def yes(v):
    return f"Eq({v}, True)"


RAT, IRR = ("рационал", "rational"), ("иррационал", "irrational")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Рационал уу, иррационал уу?", "Rational or irrational?"),
         ("Хоёр бүхэл тооны харьцаагаар бичигддэг тоо рационал.", "A number is rational if it can be written as a ratio of two integers."),
         ("Тоог зөв олонлогт нь хамааруулж, шалтгааныг хэлэх.", "Put a number in the right set and say why."),
         ("Эхлээд хялбарчилна. Дараа нь бутархай хэлбэрт орох эсэхийг шалгана.", "Simplify first. Then see whether it can be written as a fraction."))


@A.kind("explain", 1, [(49, 7), (81, 9), (121, 11)])
def _(n, r):
    return P(f"${R(n)}$ рационал тоо юу, иррационал тоо юу? Шалтгааныг бичээрэй.", f"Is ${R(n)}$ rational or irrational? Give a reason.",
             (f"рационал, ${R(n)} = {r}$", f"rational, ${R(n)} = {r}$"),
             [(("иррационал, язгуур тэмдэгтэй", "irrational, it has a root sign"), "root-is-irrational"), ((f"иррационал, ${n}$ тэгш биш", f"irrational, ${n}$ is not even"), "wrong-reason"), ((f"рационал, ${R(n)} = {rat(Q(n,2))}$", f"rational, ${R(n)} = {rat(Q(n,2))}$"), "halved")],
             (f"${n} = {r}^2$ гүйцэд квадрат тул ${R(n)} = {r}$, бүхэл тоо.", f"${n} = {r}^2$ is a perfect square, so ${R(n)} = {r}$, an integer."),
             (f"${n}$ ямар тооны квадрат вэ?", f"${n}$ is the square of which number?"), [f"Eq(sqrt({n}), {r})"])


@A.kind("explain", 1, [(20, 4, 5), (45, 6, 7), (90, 9, 10)])
def _(n, a, b):
    return P(f"${R(n)}$ рационал тоо юу, иррационал тоо юу? Шалтгааныг бичээрэй.", f"Is ${R(n)}$ rational or irrational? Give a reason.",
             (f"иррационал, ${n}$ гүйцэд квадрат биш", f"irrational, ${n}$ is not a perfect square"),
             [((f"рационал, ${R(n)} = {rat(Q(n,2))}$", f"rational, ${R(n)} = {rat(Q(n,2))}$"), "halved"), ((f"рационал, ${n}$ бүхэл тоо", f"rational, ${n}$ is an integer"), "wrong-reason"), ((f"рационал, ${n}$ гүйцэд квадрат", f"rational, ${n}$ is a perfect square"), "next-square")],
             (f"${a}^2 = {a*a}$, ${b}^2 = {b*b}$. ${n}$ эдгээрийн хооронд байгаа тул аль ч бүхэл тооны квадрат биш.", f"${a}^2 = {a*a}$ and ${b}^2 = {b*b}$. ${n}$ lies between them, so it is no integer's square."),
             ("Ойролцоох гүйцэд квадратуудыг бичээрэй.", "Write the perfect squares near it."), [f"{a*a} < {n}", f"{n} < {b*b}"])


@A.kind("direct", 2, [((-6, "\\frac{3}{8}", R(16), R(10)), 3), ((R(25), "0.\\overline{7}", R(33), 0), 2), ((R(50), "-\\frac{9}{4}", "2.15", R(64)), 0)])
def _(xs, i):
    s = ", ".join(f"${x}$" for x in xs)
    return P(f"{s} тоонуудын аль нь иррационал вэ?", f"Which of {s} is irrational?", f"${xs[i]}$",
             [(f"${x}$", "root-is-irrational" if "sqrt" in str(x) else "long-is-irrational" if "." in str(x) else "wrong-set") for j, x in enumerate(xs) if j != i],
             (f"${xs[i]}$ доторх тоо гүйцэд квадрат биш. Бусад нь бүхэл тоо буюу бутархай хэлбэрт орно.", f"The number inside ${xs[i]}$ is not a perfect square. The others are integers or can be written as fractions."),
             ("Язгууруудыг боломжтой бол бодоорой.", "Work out the roots where you can."), [f"{isqrt(int(xs[i][6:-1]))**2} < {xs[i][6:-1]}", f"{xs[i][6:-1]} < {(isqrt(int(xs[i][6:-1]))+1)**2}"])


@A.kind("explain", 2, [("0.151515\\ldots", "0.15115111511115\\ldots"), ("2.343434\\ldots", "2.34334333433334\\ldots"), ("0.808080\\ldots", "0.80880888088880\\ldots")])
def _(a, b):
    return P(f"$a = {a}$, $b = {b}$. Бичлэгийн зүй тогтол цааш үргэлжилнэ. Аль нь иррационал вэ? Яагаад?", f"$a = {a}$ and $b = {b}$, with the patterns continuing. Which is irrational? Why?",
             ("$b$, учир нь давтагдах үе байхгүй", "$b$, because no block repeats"),
             [(("$a$, учир нь төгсгөлгүй", "$a$, because it never ends"), "long-is-irrational"), (("хоёулаа, учир нь төгсгөлгүй", "both, because they never end"), "long-is-irrational"), (("аль нь ч биш, учир нь зүй тогтолтой", "neither, because both have a pattern"), "wrong-reason", ("Зүй тогтол байх нь хангалтгүй, яг ижил хэсэг давтагдах ёстой.", "A pattern is not enough: the same block must repeat."))],
             ("$a$-д хоёр цифр яг давтагдана, тиймээс рационал. $b$-д давтагдах хэсэг бүр уртасдаг тул үе үүсэхгүй.", "In $a$ the same two digits repeat, so it is rational. In $b$ each group is longer than the last, so no block repeats."),
             ("Ижил урттай хэсэг дахин дахин гарч байна уу?", "Does a block of fixed length come again and again?"), [f"Eq(100*Rational({int(a[0])*99+int(a[2:4])},99) - Rational({int(a[0])*99+int(a[2:4])},99), {int(a[0])*99+int(a[2:4])})"])


@A.kind("open", 2, [(4, 5), (6, 7), (9, 10)])
def _(a, b):
    n = a * a + 1
    return P(f"${a} < {R('n')} < {b}$ байх хамгийн бага бүхэл $n$-ийг олоод, ${R('n')}$ рационал эсэхийг хэлээрэй.",
             f"Find the smallest integer $n$ with ${a} < {R('n')} < {b}$ and say whether ${R('n')}$ is rational.",
             (f"$n = {n}$, иррационал", f"$n = {n}$, irrational"),
             [((f"$n = {a*a}$, рационал", f"$n = {a*a}$, rational"), "next-square", (f"${R(a*a)}$ нь яг ${a}$, тэнцэтгэл биш биелэхгүй.", f"${R(a*a)}$ is exactly ${a}$, so the inequality fails.")), ((f"$n = {n}$, рационал", f"$n = {n}$, rational"), "root-is-irrational", (f"${n}$ гүйцэд квадрат биш.", f"${n}$ is not a perfect square.")), ((f"$n = {a+1}$, иррационал", f"$n = {a+1}$, irrational"), "squared", ("Тэнцэтгэл бишийг квадрат зэрэгт дэвшүүлэх хэрэгтэй.", "The inequality has to be squared first."))],
             (f"Квадрат зэрэгт дэвшүүлбэл ${a*a} < n < {b*b}$. Хамгийн бага нь $n = {n}$, гүйцэд квадрат биш.", f"Squaring gives ${a*a} < n < {b*b}$. The smallest is $n = {n}$, which is not a perfect square."),
             ("Гурван хэсгийг бүгдийг квадрат зэрэгт дэвшүүлээрэй.", "Square all three parts."), [f"{a*a} < {n}", f"{n} < {b*b}"])


@A.kind("compare", 2, [(3, 12, 6), (2, 18, 6), (5, 20, 10)])
def _(a, b, r):
    return P(f"${R(a)}$ ба ${R(b)}$ хоёулаа иррационал. Тэдний үржвэр рационал уу? Тооцоолж харуулаарай.", f"${R(a)}$ and ${R(b)}$ are both irrational. Is their product rational? Show it.",
             (f"тийм, үржвэр нь ${r}$", f"yes, the product is ${r}$"), [((f"үгүй, үржвэр нь ${R(a*b+1)}$", f"no, the product is ${R(a*b+1)}$"), "arith"), ((f"үгүй, үржвэр нь ${R(a+b)}$", f"no, the product is ${R(a+b)}$"), "wrong-reason", ("Язгуур доорх тоог үржүүлнэ, нэмэхгүй.", "The numbers inside are multiplied, not added.")), ((f"тийм, үржвэр нь ${a*b}$", f"yes, the product is ${a*b}$"), "squared", ("Язгуур авахаа мартжээ.", "The root was forgotten."))],
             (f"${R(a)} \\cdot {R(b)} = {R(a*b)} = {r}$. Хоёр иррационал тооны үржвэр рационал байж болно.", f"${R(a)} \\cdot {R(b)} = {R(a*b)} = {r}$. The product of two irrational numbers can be rational."),
             ("Нэг язгуурын дор үржүүлээрэй.", "Multiply under one root."), [f"Eq(sqrt({a})*sqrt({b}), {r})"])


@A.kind("recall", 1, [("-8", 0), ("\\frac{5}{6}", 1), (R(36), 2)])
def _(x, i):
    names = [("бүхэл, рационал, бодит", "integer, rational, real"), ("рационал, бодит", "rational, real"), ("натурал, бүхэл, рационал, бодит", "natural, integer, rational, real"), ("иррационал, бодит", "irrational, real")]
    expl = [("Сөрөг тул натурал биш, гэхдээ бүхэл тоо.", "It is negative, so not natural, but it is an integer."), ("Бүхэл биш, хоёр бүхэл тооны харьцаа.", "It is not an integer, it is a ratio of two integers."), ("Хялбарчилбал $6$, натурал тоо.", "It simplifies to $6$, a natural number.")]
    return P(f"${x}$ тоо натурал, бүхэл, рационал, иррационал, бодит олонлогийн алинд хамаарах вэ? Бүгдийг бичээрэй.", f"Which of these sets contain ${x}$: natural, integer, rational, irrational, real? List them all.",
             names[i], [(n, "wrong-set") for j, n in enumerate(names) if j != i], expl[i],
             ("Хамгийн жижиг олонлогоос нь эхэлж шалгаарай.", "Start checking from the smallest set."), ["Eq(sqrt(36), 6)"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Бутархайгаас аравтын бутархай руу", "From fractions to decimals"),
         ("Хүртвэрийг хуваарьт хуваана. Үеийг дээр нь зураасаар тэмдэглэнэ.", "Divide the top by the bottom. Mark a repeating block with a bar."),
         ("Бутархайг төгсгөлөг эсвэл үет аравтын бутархай болгох.", "Write a fraction as a terminating or repeating decimal."),
         ("Үлдэгдэл давтагдмагц үе эхэлнэ.", "As soon as a remainder comes back, the block repeats."))


@B.kind("direct", 1, [(3, 8, "0.375"), (7, 20, "0.35"), (9, 16, "0.5625")])
def _(a, b, d):
    return P(f"${F(a, b)}$ бутархайг аравтын бутархайгаар бичээрэй.", f"Write ${F(a, b)}$ as a decimal.", f"${d}$",
             [(f"${a}.{b}$", "digits-as-decimal"), (f"$0.0{d[2:]}$", "place-value"), (f"$0.{a}{b}$", "digits-as-decimal"), (f"${d}5$", "arith")],
             (f"${a} \\div {b} = {d}$. Хуваалт үлдэгдэлгүй дуусна.", f"${a} \\div {b} = {d}$. The division ends."), ("Хүртвэрийн ард тэг залгаж хуваана.", "Add zeros after the top number and divide."), [f"Eq(Rational({a},{b}), Rational('{d}'))"])


@B.kind("direct", 1, [(5, 9, "", "5"), (4, 11, "", "36"), (7, 33, "", "21")])
def _(a, b, pre, per):
    d = bar(0, pre, per)
    return P(f"${F(a, b)}$ бутархайг аравтын бутархайгаар бичээрэй. Үеийг зураасаар тэмдэглээрэй.", f"Write ${F(a, b)}$ as a decimal. Mark the repeating block with a bar.", f"${d}$",
             [(f"$0.{per}$", "arith", ("Хуваалт дуусахгүй, цифрүүд давтагдана.", "The division does not end, the digits repeat.")), (f"$0.0\\overline{{{per}}}$", "place-value"), (f"$0.\\overline{{{int(per)+1}}}$", "arith"), (f"$0.\\overline{{{a}{b}}}$", "digits-as-decimal")],
             (f"${a} \\div {b} = 0.{(per*6)[:6]}\\ldots = {d}$.",) * 2, ("Үлдэгдэл хэзээ давтагдаж байгааг ажиглаарай.", "Watch for the remainder that comes back."), [f"Eq(Rational({a},{b}), Rational({val(0,pre,per).p},{val(0,pre,per).q}))"])


@B.kind("direct", 2, [(7, 12, "58", "3"), (5, 6, "8", "3"), (2, 15, "1", "3")])
def _(a, b, pre, per):
    d = bar(0, pre, per)
    return P(f"${F(a, b)}$ бутархайн аравтын бичлэгт зөвхөн нэг цифр давтагдана. Уг бичлэгийг олоорой.", f"Only one digit repeats in the decimal for ${F(a, b)}$. Find the decimal.", f"${d}$",
             [(f"$0.\\overline{{{pre}{per}}}$", "wrong-block"), (f"$0.\\overline{{{per}}}$", "wrong-block"), (f"$0.{pre}{per}$", "arith", ("Хуваалт дуусахгүй.", "The division does not end.")), (f"$0.0{pre}\\overline{{{per}}}$", "place-value")],
             (f"${a} \\div {b} = 0.{pre}{per*4}\\ldots = {d}$. Зөвхөн ${per}$ давтагдана.", f"${a} \\div {b} = 0.{pre}{per*4}\\ldots = {d}$. Only the ${per}$ repeats."), ("Хуваалтыг дөрвөн орон хүртэл хийгээрэй.", "Carry the division to four places."), [f"Eq(Rational({a},{b}), Rational({val(0,pre,per).p},{val(0,pre,per).q}))"])


@B.kind("explain", 2, [(9, 40, "2^3 \\cdot 5", 1), (7, 30, "2 \\cdot 3 \\cdot 5", 0), (11, 50, "2 \\cdot 5^2", 1)])
def _(a, b, f, t):
    g = (("төгсгөлөг", "terminating"), ("үет", "repeating"))
    ok, no = (g[0], g[1]) if t else (g[1], g[0])
    r = (("хуваарьт зөвхөн $2$ ба $5$ бий", "the bottom has only $2$ and $5$"), ("хуваарьт $3$ бий", "the bottom has a $3$"))
    rok, rno = (r[0], r[1]) if t else (r[1], r[0])
    j = lambda x, y: (f"{x[0]}, {y[0]}", f"{x[1]}, {y[1]}")
    return P(f"Хуваахгүйгээр ${F(a, b)}$ төгсгөлөг үү, үет үү гэдгийг хэлээрэй. Хуваарийг анхны тоонуудын үржвэрт задалж үндэслээрэй.", f"Without dividing, say whether ${F(a, b)}$ terminates or repeats. Use the prime factors of the bottom.",
             j(ok, rok), [(j(no, rno), "arith"), (j(no, rok), "wrong-reason"), (j(ok, rno), "wrong-reason")],
             (f"${b} = {f}$. Хуваарьт зөвхөн $2$ ба $5$ байвал төгсгөлөг, өөр анхны тоо байвал үет.", f"${b} = {f}$. Only $2$ and $5$ in the bottom gives a terminating decimal, any other prime gives a repeating one."),
             (f"${b}$ тоог задлаарай.", f"Factor ${b}$."), [f"Eq({f.replace('^','**').replace(chr(92)+'cdot','*')}, {b})"])


@B.kind("reverse", 1, [("0.36", 9, 25), ("0.125", 1, 8), ("2.45", 49, 20)])
def _(d, a, b):
    n = len(d.split(".")[1])
    k = int(d.replace(".", ""))
    return P(f"${d}$ тоог үл хураагдах бутархайгаар бичээрэй.", f"Write ${d}$ as a fraction in lowest terms.", f"${F(a, b)}$",
             [(f"${rat(Q(k, 10**(n+1)))}$", "place-value"), (f"${rat(Q(k, 10**n - 1))}$", "wrong-block", ("Энэ арга зөвхөн үет бутархайд хэрэглэгдэнэ.", "That rule is only for repeating decimals.")), (f"${F(b, a)}$", "not-simplified", ("Хүртвэр, хуваарийг сольжээ.", "Top and bottom are swapped.")), (f"${F(a+1, b)}$", "not-simplified")],
             (f"${d} = {F(k, 10**n)} = {F(a, b)}$.",) * 2, ("Таслалын хойно хэдэн цифр байна вэ?", "How many digits follow the point?"), [f"Eq(Rational('{d}'), Rational({a},{b}))"])


@B.kind("reverse", 3, [(3, 7, 10, "428571"), (2, 7, 9, "285714"), (5, 7, 8, "714285")])
def _(a, b, k, per):
    c = per[(k - 1) % 6]
    return P(f"${F(a, b)} = {bar(0, '', per)}$. Таслалын хойно ${k}$ дугаар байранд ямар цифр байх вэ?", f"${F(a, b)} = {bar(0, '', per)}$. Which digit is in place ${k}$ after the point?", f"${c}$",
             [(f"${per[k % 6]}$", "place-value"), (f"${per[(k-2) % 6]}$", "place-value"), (f"${per[5]}$", "wrong-block"), (f"${per[0]}$", "wrong-block")],
             (f"Үе $6$ цифртэй. ${k} = 6 + {k-6}$ тул үеийн ${k-6}$ дугаар цифр: ${c}$.", f"The block has $6$ digits. ${k} = 6 + {k-6}$, so it is digit ${k-6}$ of the block: ${c}$."), ("Үеийн уртыг ашиглаарай.", "Use the length of the block."), [f"Eq({k} - 6, {k-6})", f"Eq(floor(Rational({a},{b})*10**{k}) - 10*floor(Rational({a},{b})*10**{k-1}), {c})"])


@B.kind("modelling", 2, [(5, 8, 24), (7, 8, 40), (3, 8, 16)])
def _(a, b, n):
    d = str(a / b)
    return P(f"Номин ${n}$ шидэлтийн {W(n*a//b,'acc')} нь оруулав. Амжилтын хувь хэмжээг аравтын бутархайгаар бичээрэй.", f"Nomin made ${n*a//b}$ of ${n}$ shots. Write the success rate as a decimal.", f"${d}$",
             [(f"${b/a:.3f}$", "not-simplified", ("Хуваалтыг урвуу хийжээ.", "The division is upside down.")), (f"$0.{n*a//b}$", "digits-as-decimal"), (f"$0.{(b-a)*125}$", "wrong-reason", ("Энэ нь алдсан шидэлтийн хувь.", "That is the rate of misses.")), (f"$0.0{d[2:]}$", "place-value")],
             (f"${F(n*a//b, n)} = {F(a, b)} = {d}$.",) * 2, ("Эхлээд бутархайг хураагаарай.", "Reduce the fraction first."), [f"Eq(Rational({n*a//b},{n}), Rational('{d}'))"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Дасгал: үеийг арилгах", "Drill: clearing the repeating block"),
         ("Бутархайг олох шаардлагагүй. Зөвхөн асуусан мөрийг бичнэ.", "Do not find the fraction. Write only the line asked for."),
         ("Үеийн уртаар үржүүлэх тоог сонгож, үеийг хасаж арилгах.", "Choose the multiplier from the block length and subtract the block away."),
         ("Үе нэг цифртэй бол $10$, хоёр цифртэй бол $100$, гурван цифртэй бол $1000$.", "One repeating digit: $10$. Two: $100$. Three: $1000$."))


@C.kind("stripped-drill", 1, [("4", 10), ("27", 100), ("135", 1000)])
def _(per, m):
    d = bar(0, "", per)
    return P(f"$x = {d}$. Үеийг арилгахын тулд $x$-ийг хэдээр үржүүлэх вэ?", f"$x = {d}$. What should $x$ be multiplied by to clear the block?", f"${m}$",
             [(f"${big(m*10)}$", "wrong-block"), (f"${m-1}$", "wrong-reason", ("Энэ нь хассаны дараах коэффициент.", "That is the coefficient after subtracting.")), (f"${m//10 if m > 10 else 2}$", "wrong-block"), (f"${int(per)}$", "wrong-reason")],
             (f"Үед ${len(per)}$ цифр байна, тиймээс ${m}$.", f"The block has ${len(per)}$ digits, so ${m}$."), ("Зураасны доорх цифрийг тоолоорой.", "Count the digits under the bar."), [f"Eq(10**{len(per)}, {m})"])


@C.kind("stripped-drill", 1, [("7", 10), ("45", 100), ("162", 1000)])
def _(per, m):
    d = bar(0, "", per)
    return P(f"$x = {d}$ бол ${m}x$-ийг аравтын бутархайгаар бичээрэй.", f"If $x = {d}$, write ${m}x$ as a decimal.", f"${bar(int(per), '', per)}$",
             [(f"${per}$", "wrong-reason", ("Таслалын хойно үе үлдэнэ.", "The block still continues after the point.")), (f"$0.\\overline{{{per}0}}$", "place-value"), (f"${bar(int(per)*10, '', per)}$", "place-value"), (f"${bar(0, '0'*len(per), per)}$", "place-value")],
             (f"Таслал ${len(per)}$ орноор баруун тийш шилжинэ, үе хэвээр үлдэнэ: ${bar(int(per), '', per)}$.", f"The point moves ${len(per)}$ places right and the block goes on: ${bar(int(per), '', per)}$."), ("Таслалыг баруун тийш шилжүүлээрэй.", "Move the point to the right."), [f"Eq({m}*Rational({per},{m-1}), {per} + Rational({per},{m-1}))"])


@C.kind("stripped-drill", 2, [("8", 10), ("63", 100), ("207", 1000)])
def _(per, m):
    d = bar(0, "", per)
    return P(f"$x = {d}$. ${m}x - x$ ямар бүхэл тоотой тэнцүү вэ?", f"$x = {d}$. Which integer equals ${m}x - x$?", f"${int(per)}$",
             [(f"${m-1}$", "wrong-reason", ("Энэ нь зүүн талын коэффициент.", "That is the coefficient on the left.")), (f"${bar(int(per), '', per)}$", "wrong-reason", ("Үе хасагдаж арилна.", "The block is subtracted away.")), (f"${int(per)*9}$", "arith"), ("$0$", "arith")],
             (f"${bar(int(per), '', per)} - {d} = {int(per)}$. Таслалын хойших хэсэг ижил тул хасагдана.", f"${bar(int(per), '', per)} - {d} = {int(per)}$. The parts after the point are the same and cancel."), ("Хоёр тоог доош нь бичиж хасаарай.", "Write one under the other and subtract."), [f"Eq({m}*Rational({per},{m-1}) - Rational({per},{m-1}), {int(per)})"])


@C.kind("stripped-drill", 2, [("2", "7", 10, 100), ("4", "1", 10, 100), ("0", "36", 10, 1000)])
def _(pre, per, m1, m2):
    d = bar(0, pre, per)
    return P(f"$x = {d}$. Таслалын дараа шууд үе эхэлдэг хоёр тоо хэрэгтэй. Аль хоёр тоогоор үржүүлэх вэ?", f"$x = {d}$. You need two numbers whose block starts right after the point. Which two multipliers do you use?", f"${m1},\\ {m2}$",
             [(f"$1,\\ {m1}$", "wrong-block"), (f"$1,\\ {m2}$", "wrong-block", ("$x$ өөрөө үеэр эхлэхгүй байна.", "The block of $x$ itself does not start right after the point.")), (f"${m2},\\ {m2*10}$", "wrong-block")],
             (f"${m1}x = {bar(int(pre), '', per)}$, ${m2}x = {bar(int(pre+per), '', per)}$. Хоёуланд нь үе таслалын дараа шууд эхэлнэ.", f"${m1}x = {bar(int(pre), '', per)}$ and ${m2}x = {bar(int(pre+per), '', per)}$. In both the block starts right after the point."), ("Эхлээд үеийн өмнөх цифрийг таслалын зүүн талд гаргана.", "First move the non-repeating digit to the left of the point."), [f"Eq({m1}*Rational({val(0,pre,per).p},{val(0,pre,per).q}), {int(pre)} + Rational({per},{10**len(per)-1}))", f"Eq({m2}*Rational({val(0,pre,per).p},{val(0,pre,per).q}), {int(pre+per)} + Rational({per},{10**len(per)-1}))"])


@C.kind("stripped-drill", 1, [(99, 54), (9, 6), (99, 18)])
def _(m, n):
    q = Q(n, m)
    return P(f"Хасалтын дараа ${m}x = {n}$ гарав. $x$-ийг үл хураагдах бутархайгаар бичээрэй.", f"After subtracting you get ${m}x = {n}$. Write $x$ as a fraction in lowest terms.", f"${rat(q)}$",
             [(f"${rat(1/q)}$", "not-simplified", ("Хуваалтыг урвуу хийжээ.", "The division is upside down.")), (f"${rat(Q(n, m+1))}$", "wrong-block", (f"Хуваарь ${m+1}$ биш, ${m}$.", f"The bottom is ${m}$, not ${m+1}$.")), (f"${m-n}$", "arith", ("Хасахгүй, хуваана.", "Divide, do not subtract.")), (f"${rat(q+Q(1,q.q))}$", "arith")],
             (f"$x = {F(n, m)} = {rat(q)}$.",) * 2, ("Хоёр талыг коэффициентод хуваана.", "Divide both sides by the coefficient."), [f"Eq(Rational({n},{m}), Rational({q.p},{q.q}))"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Үет бутархайгаас энгийн бутархай руу", "From repeating decimals to fractions"),
         ("$x$ гэж тэмдэглээд үржүүлж, хасаж, хуваана.", "Call it $x$, multiply, subtract, divide."),
         ("Үет аравтын бутархайг үл хураагдах бутархай болгож, ашиглах.", "Turn a repeating decimal into a fraction in lowest terms and use it."),
         ("Үеийг арилгах дасгалын дарааллыг ашиглана.", "Use the steps from the drill above."))


def fracw(v, n):
    return [(f"${rat(1/v)}$", "not-simplified", ("Хүртвэр, хуваарийг сольжээ.", "Top and bottom are swapped.")), (f"${rat(n)}$", "wrong-block"), (f"${rat(v + Q(1, v.q))}$", "arith"), (f"${rat(Q(v.p, v.q + 1))}$", "wrong-block")]


@D.kind("multi-step", 1, [("6",), ("36",), ("405",)])
def _(per):
    v, m = val(0, "", per), 10**len(per)
    return P(f"${bar(0, '', per)}$ тоог үл хураагдах бутархайгаар бичээрэй.", f"Write ${bar(0, '', per)}$ as a fraction in lowest terms.", f"${rat(v)}$", fracw(v, Q(int(per), m)),
             (f"${m}x - x = {int(per)}$, ${m-1}x = {int(per)}$, $x = {F(int(per), m-1)} = {rat(v)}$.",) * 2, ("Үед хэдэн цифр байна вэ?", "How many digits are in the block?"), [f"Eq(Rational({int(per)},{m-1}), Rational({v.p},{v.q}))"])


@D.kind("multi-step", 2, [(1, "3"), (2, "18"), (3, "7")])
def _(ip, per):
    v, m = val(ip, "", per), 10**len(per)
    t = ip * m + int(per)
    return P(f"${bar(ip, '', per)}$ тоог зөв бус бутархайгаар бичээрэй.", f"Write ${bar(ip, '', per)}$ as an improper fraction.", f"${rat(v)}$", [(f"${rat(v-ip)}$", "arith", ("Бүхэл хэсэг орхигджээ.", "The whole part was left out."))] + fracw(v, Q(t, m)),
             (f"${m}x = {bar(t, '', per)}$, ${m}x - x = {t} - {ip} = {t-ip}$, $x = {F(t-ip, m-1)} = {rat(v)}$.",) * 2, ("Хасахад бүхэл хэсэг хоёр талд хоёуланд нь бий.", "Both numbers have a whole part when you subtract."), [f"Eq(Rational({t-ip},{m-1}), Rational({v.p},{v.q}))"])


@D.kind("multi-step", 3, [("1", "6"), ("5", "3"), ("2", "7")])
def _(pre, per):
    v = val(0, pre, per)
    return P(f"${bar(0, pre, per)}$ тоог үл хураагдах бутархайгаар бичээрэй.", f"Write ${bar(0, pre, per)}$ as a fraction in lowest terms.", f"${rat(v)}$", [(f"${rat(val(0, '', pre+per))}$", "wrong-block", ("Зөвхөн сүүлийн цифр давтагдана.", "Only the last digit repeats.")), (f"${rat(Q(int(pre+per), 90))}$", "arith", ("Хасахдаа давтагдахгүй цифрийг орхижээ.", "The digit that does not repeat was not subtracted.")), (f"${rat(Q(int(pre+per), 100))}$", "wrong-block"), (f"${rat(1/v)}$", "not-simplified")],
             (f"$100x - 10x = {int(pre+per)} - {int(pre)} = {int(pre+per)-int(pre)}$, $x = {F(int(pre+per)-int(pre), 90)} = {rat(v)}$.",) * 2, ("$10x$ ба $100x$-ийг бичээрэй.", "Write $10x$ and $100x$."), [f"Eq(Rational({int(pre+per)-int(pre)},90), Rational({v.p},{v.q}))"])


@D.kind("compare", 2, [("0.45", "45"), ("0.3", "3"), ("0.81", "81")])
def _(t, per):
    v = val(0, "", per)
    u = Q(t)
    return P(f"${bar(0, '', per)} - {t}$ ялгаврыг бутархайгаар бичээрэй.", f"Write the difference ${bar(0, '', per)} - {t}$ as a fraction.", f"${rat(v-u)}$",
             [("$0$", "arith", ("Хоёр тоо тэнцүү биш.", "The two numbers are not equal.")), (f"${rat(v)}$", "wrong-reason", ("Энэ нь эхний тоо. Хасах үйлдэл үлдлээ.", "That is the first number. The subtraction is left.")), (f"${rat(u)}$", "wrong-reason"), (f"${rat((v-u)*10)}$", "place-value")],
             (f"${bar(0, '', per)} = {rat(v)}$, ${t} = {rat(u)}$. Ялгавар нь ${rat(v)} - {rat(u)} = {rat(v-u)}$.", f"${bar(0, '', per)} = {rat(v)}$ and ${t} = {rat(u)}$. The difference is ${rat(v)} - {rat(u)} = {rat(v-u)}$."), ("Хоёуланг нь бутархай болгоорой.", "Turn both into fractions."), [f"Eq(Rational({v.p},{v.q}) - Rational({u.p},{u.q}), Rational({(v-u).p},{(v-u).q}))"])


@D.kind("multi-step", 2, [("3", "6"), ("2", "5"), ("18", "27")])
def _(a, b):
    v, w = val(0, "", a), val(0, "", b)
    s = v + w
    return P(f"${bar(0, '', a)} + {bar(0, '', b)}$ нийлбэрийг бутархай эсвэл бүхэл тоогоор бичээрэй.", f"Write ${bar(0, '', a)} + {bar(0, '', b)}$ as a fraction or an integer.", f"${rat(s)}$",
             [(f"${rat(Q(int(a)+int(b), 10**len(a)))}$", "wrong-block"), (f"${rat(v*w)}$", "arith", ("Үржүүлсэн байна, нэмэх хэрэгтэй.", "Multiplied instead of adding.")), (f"${rat(Q(s.p+1, s.q))}$", "arith"), (f"${rat(Q(int(a)+int(b), 10**len(a)*10))}$", "place-value")],
             (f"${rat(v)} + {rat(w)} = {rat(s)}$.",) * 2, ("Хоёуланг нь бутархай болгоод нэмээрэй.", "Turn both into fractions, then add."), [f"Eq(Rational({v.p},{v.q}) + Rational({w.p},{w.q}), Rational({s.p},{s.q}))"])


@D.kind("explain", 3, [(4, 5), (2, 3), (7, 8)])
def _(a, b):
    return P(f"$0.{a}\\overline{{9}}$ тоог бутархайгаар бичээд, $0.{b}$ гэсэн тоотой жишээрэй.", f"Write $0.{a}\\overline{{9}}$ as a fraction and compare it with $0.{b}$.", (f"${rat(Q(b,10))}$, тэнцүү", f"${rat(Q(b,10))}$, equal"),
             [((f"${rat(Q(a*10+9,100))}$, бага", f"${rat(Q(a*10+9,100))}$, smaller"), "wrong-block", ("$9$ төгсгөлгүй давтагдана.", "The $9$ never stops.")), ((f"${rat(Q(a*10+9,99))}$, бага", f"${rat(Q(a*10+9,99))}$, smaller"), "wrong-block"), ((f"${rat(Q(a,10))}$, бага", f"${rat(Q(a,10))}$, smaller"), "place-value")],
             (f"$100x - 10x = {a*10+9} - {a} = {a*9+9}$, $x = {F(a*9+9, 90)} = {rat(Q(b,10))}$. Нэг тооны хоёр өөр бичлэг.", f"$100x - 10x = {a*10+9} - {a} = {a*9+9}$, so $x = {F(a*9+9, 90)} = {rat(Q(b,10))}$. Two ways to write one number."), ("$10x$ ба $100x$-ийг хасаарай.", "Subtract $10x$ from $100x$."), [f"Eq(Rational({a*9+9},90), Rational({b},10))"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Язгуурын байрыг олох", "Locating a root"),
         ("Ойролцоох гүйцэд квадратуудаас эхэлнэ. Тооцоолуур хэрэглэхгүй.", "Start from the perfect squares nearby. No calculator."),
         ("Язгуурыг хоёр бүхэл тооны хооронд, дараа нь аравны нэг хүртэл байрлуулах.", "Place a root between two integers, then to the nearest tenth."),
         ("$a^2 < n < b^2$ бол язгуур нь $a$ ба $b$-ийн хооронд.", "If $a^2 < n < b^2$, the root lies between $a$ and $b$."))


@E.kind("direct", 1, [(30,), (58,), (110,)])
def _(n):
    a = isqrt(n)
    return P(f"${R(n)}$ дараалсан аль хоёр бүхэл тооны хооронд орших вэ?", f"Between which two consecutive integers does ${R(n)}$ lie?", f"${a} < {R(n)} < {a+1}$",
             [(f"${a+1} < {R(n)} < {a+2}$", "next-square"), (f"${n//2-1} < {R(n)} < {n//2+1}$", "halved"), (f"${a*a} < {R(n)} < {(a+1)**2}$", "squared", ("Гүйцэд квадратуудаас язгуур авах үлджээ.", "The roots of the squares still have to be taken.")), (f"${a-1} < {R(n)} < {a}$", "next-square")],
             (f"${a*a} < {n} < {(a+1)**2}$ тул ${a} < {R(n)} < {a+1}$.", f"${a*a} < {n} < {(a+1)**2}$, so ${a} < {R(n)} < {a+1}$."), ("Хажуугийн хоёр гүйцэд квадратыг ол.", "Find the perfect square on each side."), [f"{a*a} < {n}", f"{n} < {(a+1)**2}"])


@E.kind("direct", 2, [(27, 5), (62, 8), (45, 7)])
def _(n, r):
    a = isqrt(n)
    o = a + 1 if r == a else a
    return P(f"${R(n)}$ тоонд хамгийн ойр орших бүхэл тоог олоорой.", f"Which integer is closest to ${R(n)}$?", f"${r}$",
             [(f"${o}$", "next-square", ("Аль гүйцэд квадрат илүү ойр байгааг хасаж шалгаарай.", "Subtract to see which perfect square is closer.")), (f"${round(n/2)}$", "halved"), (f"${r+2}$", "arith"), (f"${n}$", "squared")],
             (f"${a*a} < {n} < {(a+1)**2}$. ${n} - {a*a} = {n-a*a}$, ${(a+1)**2} - {n} = {(a+1)**2-n}$. Ойр нь ${r}$.", f"${a*a} < {n} < {(a+1)**2}$. ${n} - {a*a} = {n-a*a}$ and ${(a+1)**2} - {n} = {(a+1)**2-n}$. The closer one is ${r}$."), ("Хоёр талын зайг жишээрэй.", "Compare the two distances."), [f"4*{n} {'<' if r == a else '>'} (2*{a}+1)**2", f"{a*a} < {n}", f"{n} < {(a+1)**2}"])


@E.kind("multi-step", 3, [(7, 26), (14, 37), (40, 63)])
def _(n, t):
    lo = t / 10
    sq, sq2 = Q(t * t, 100), Q((t + 1)**2, 100)
    dd = lambda q: f"{float(q):.2f}"
    return P(f"${lo}^2$ ба ${(t+1)/10}^2$-ийг бодоод, ${R(n)}$ эдгээр хоёр тооны хооронд орших эсэхийг шалгаарай.", f"Work out ${lo}^2$ and ${(t+1)/10}^2$. Does ${R(n)}$ lie between the two numbers?", (f"тийм, ${dd(sq)} < {n} < {dd(sq2)}$", f"yes, ${dd(sq)} < {n} < {dd(sq2)}$"),
             [((f"үгүй, ${dd(sq2)} < {n}$", f"no, ${dd(sq2)} < {n}$"), "arith"), ((f"үгүй, ${n} < {dd(sq)}$", f"no, ${n} < {dd(sq)}$"), "arith"), ((f"үгүй, ${lo*2:.1f} < {n}$", f"no, ${lo*2:.1f} < {n}$"), "halved", ("Квадрат зэрэг гэдэг нь хоёроор үржүүлэх биш.", "Squaring is not doubling."))],
             (f"${lo}^2 = {dd(sq)}$, ${(t+1)/10}^2 = {dd(sq2)}$. ${n}$ хооронд нь байна.", f"${lo}^2 = {dd(sq)}$ and ${(t+1)/10}^2 = {dd(sq2)}$. ${n}$ lies between them."), ("Тоог өөрөөр нь үржүүлнэ.", "Multiply the number by itself."), [f"Rational({t*t},100) < {n}", f"{n} < Rational({(t+1)**2},100)"])


@E.kind("figure", 2, [((5, 10, 20), "B"), ((3, 11, 23), "C"), ((8, 13, 30), "A")])
def _(ns, L):
    i = "ABC".index(L)
    n = ns[i]
    a = isqrt(n)
    fig = {"mode": "integerLine", "integerLine": {"min": 0, "max": 6, "points": [{"value": round(m**.5, 3), "label": "ABC"[k]} for k, m in enumerate(ns)]}}
    return P(f"$A$, $B$, $C$ цэгийн аль нь ${R(n)}$ тоог дүрсэлж байна вэ?", f"Which of the points $A$, $B$, $C$ shows ${R(n)}$?", f"${L}$",
             [(f"${x}$", "next-square") for x in "ABC" if x != L] + [(("аль нь ч биш", "none of them"), "root-is-irrational", ("Иррационал тоо ч тоон шулуун дээр байрлана.", "Irrational numbers have a place on the number line too."))],
             (f"${a*a} < {n} < {(a+1)**2}$ тул ${R(n)}$ нь ${a}$ ба ${a+1}$ гэсэн тоонуудын хооронд. Тэнд ${L}$ цэг байна.", f"${a*a} < {n} < {(a+1)**2}$, so ${R(n)}$ is between ${a}$ and ${a+1}$. The point there is ${L}$."), ("Язгуур аль хоёр бүхэл тооны хооронд байгааг ол.", "Find the two integers around the root."), [f"{a*a} < {n}", f"{n} < {(a+1)**2}"], fig=fig)


@E.kind("reverse", 2, [(6, 7), (3, 4), (8, 9)])
def _(a, b):
    k = b * b - a * a - 1
    return P(f"${R('n')}$ нь ${a}$ ба ${b}$ хоёрын хооронд оршдог бүхэл $n$ хэд байдаг вэ?", f"How many integers $n$ are there with ${R('n')}$ strictly between ${a}$ and ${b}$?", f"${k}$",
             [(f"${k+1}$", "arith", ("Захын тоог оруулж болохгүй.", "The end values do not count.")), (f"${k+2}$", "arith", ("Захын хоёр тоог оруулж болохгүй.", "The two end values do not count.")), (f"${b-a}$", "squared", ("Эхлээд квадрат зэрэгт дэвшүүлнэ.", "Square first.")), (f"${b*b}$", "arith")],
             (f"${a*a} < n < {b*b}$. Ийм бүхэл тоо ${b*b} - {a*a} - 1 = {k}$ ширхэг.", f"${a*a} < n < {b*b}$. There are ${b*b} - {a*a} - 1 = {k}$ such integers."), ("Нөхцөлийг квадрат зэрэгт дэвшүүлээрэй.", "Square the condition."), [f"Eq({b}**2 - {a}**2 - 1, {k})"])


@E.kind("multi-step", 2, [(12, 5), (30, 4), (70, 3)])
def _(n, c):
    a = isqrt(n)
    return P(f"${R(n)} + {c}$ илэрхийллийн утга дараалсан аль хоёр бүхэл тооны хооронд орших вэ?", f"Between which two consecutive integers is the value of ${R(n)} + {c}$?", f"${a+c},\\ {a+c+1}$",
             [(f"${a},\\ {a+1}$", "arith", (f"{W(c,'acc')} нэмээгүй байна.", f"The ${c}$ was not added.")), (f"${isqrt(n+c)},\\ {isqrt(n+c)+1}$", "wrong-reason", (f"${c}$ язгуур дотор ордоггүй.", f"The ${c}$ is not under the root.")), (f"${a+c+1},\\ {a+c+2}$", "next-square"), (f"${a+c-1},\\ {a+c}$", "next-square")],
             (f"${a} < {R(n)} < {a+1}$. Бүгдэд нь ${c}$ нэмбэл ${a+c} < {R(n)} + {c} < {a+c+1}$.", f"${a} < {R(n)} < {a+1}$. Adding ${c}$ throughout gives ${a+c} < {R(n)} + {c} < {a+c+1}$."), ("Эхлээд язгуурыг байрлуулаарай.", "Place the root first."), [f"{a*a} < {n}", f"{n} < {(a+1)**2}"])


# ---------------------------------------------------------------- G
G_ = Part("F", 2, ("Жиших ба эрэмбэлэх", "Comparing and ordering"),
          ("Бүгдийг нэг хэлбэрт оруулна: аравтын бутархай эсвэл квадрат.", "Put everything in one form: decimals or squares."),
          ("Бутархай, аравтын бутархай, язгуур, сөрөг тоонуудыг жиших.", "Compare fractions, decimals, roots and negatives."),
          ("Язгууртай жишихдээ нөгөө тоог квадрат зэрэгт дэвшүүлнэ.", "To compare with a root, square the other number."))


def cmp3(l, r, less, why, hint, check, mn0="Тэмдэг тавиарай", d=1):
    s, o = ("<", ">") if less else (">", "<")
    return P(f"$<$, $>$, $=$ тэмдгийн аль нь тохирох вэ? ${l}\\ \\square\\ {{{r}}}$", f"Which of $<$, $>$, $=$ goes in the box? ${l}\\ \\square\\ {{{r}}}$", f"${s}$",
             [(f"${o}$", "order-reversed", ("Жишилт урвуу байна.", "The comparison is the wrong way round.")), ("$=$", "arith", ("Хоёр тоо яг тэнцүү биш.", "The two are not exactly equal.")), (("жишиж болохгүй", "they cannot be compared"), "root-is-irrational", ("Аль ч хоёр бодит тоог жишиж болно.", "Any two real numbers can be compared."))], why, hint, check)


@G_.kind("compare", 1, [(50, 7), (35, 6), (83, 9)])
def _(n, k):
    return cmp3(R(n), k, n < k * k, (f"${k}^2 = {k*k}$. Язгуур доорх ${n}$ гэсэн тоотой жишнэ.", f"${k}^2 = {k*k}$. Compare it with ${n}$."), ("Бүхэл тоог квадрат зэрэгт дэвшүүлээрэй.", "Square the integer."), [f"{n} {'<' if n < k*k else '>'} {k*k}"])


@G_.kind("compare", 2, [(13, 7, 2), (20, 9, 2), (30, 11, 2)])
def _(n, a, b):
    q = Q(a * a, b * b)
    return cmp3(R(n), F(a, b), n < q, (f"$\\left({F(a, b)}\\right)^2 = {F(a*a, b*b)} = {float(q):.2f}$. Үүнийг ${n}$ гэсэн тоотой жишнэ.", f"$\\left({F(a, b)}\\right)^2 = {F(a*a, b*b)} = {float(q):.2f}$. Compare it with ${n}$."), ("Бутархайг квадрат зэрэгт дэвшүүлээрэй.", "Square the fraction."), [f"{n} {'<' if n < q else '>'} Rational({a*a},{b*b})"])


@G_.kind("compare", 2, [(10, 3), (17, 4), (24, 5)])
def _(n, k):
    return cmp3("-" + R(n), f"-{k}", n > k * k, (f"${k}^2 = {k*k}$ тоог ${n}$ гэсэн тоотой жишнэ. Хоёр тоо сөрөг тул модуль их нь бага.", f"Compare ${k}^2 = {k*k}$ with ${n}$. Both numbers are negative, so the one with the larger size is smaller."), ("Эерэг хоёр тоог жишээд, дараа нь тэмдгийг бодоорой.", "Compare the positives, then think about the signs."), [f"-sqrt({n}) {'<' if n > k*k else '>'} -{k}"])


@G_.kind("compare", 1, [("0.\\overline{6}", "0.67", 1, Q(2, 3), Q(67, 100)), ("0.35", "0.\\overline{35}", 1, Q(35, 100), Q(35, 99)), ("0.\\overline{4}", "0.44", 0, Q(4, 9), Q(44, 100))])
def _(l, r, less, v, w):
    return cmp3(l, r, less, ("Хоёуланг нь дөрвөн орон хүртэл дэлгэж бичээд, эхний ялгаатай цифрийг жишнэ.", "Write both to four places and compare the first digit that differs."), ("Үетэй тоог хэдэн орон дэлгэж бичээрэй.", "Write out a few more digits of the repeating one."), [f"Rational({v.p},{v.q}) {'<' if less else '>'} Rational({w.p},{w.q})"])


ORD = [(((R(8), 8**.5), ("2.9", 2.9), (F(8, 3), 8/3)), "8/3 < 2.828 < 2.9"), (((R(11), 11**.5), (F(10, 3), 10/3), ("3.3", 3.3)), ""), (((F(9, 4), 2.25), (R(5), 5**.5), ("2.\\overline{2}", 20/9)), "")]


@G_.kind("multi-step", 3, [(o[0],) for o in ORD])
def _(xs):
    s = sorted(xs, key=lambda t: t[1])
    j = lambda o: "$" + " < ".join(t[0] for t in o) + "$"
    return P("Өсөх дарааллаар бичээрэй: " + ", ".join(f"${t[0]}$" for t in xs) + ".", "Write in increasing order: " + ", ".join(f"${t[0]}$" for t in xs) + ".", j(s),
             [(j(s[::-1]).replace("<", "<"), "order-reversed"), (j([s[1], s[0], s[2]]), "arith"), (j([s[0], s[2], s[1]]), "arith")],
             ("Гурвууланг нь аравтын бутархайгаар ойролцоолно: " + ", ".join(f"${t[0]} \\approx {t[1]:.3f}$" for t in s) + ".", "Write all three as decimals: " + ", ".join(f"${t[0]} \\approx {t[1]:.3f}$" for t in s) + "."), ("Бүгдийг аравтын бутархай болгоорой.", "Turn them all into decimals."), [f"{s[0][1]} < {s[1][1]}", f"{s[1][1]} < {s[2][1]}"])


@G_.kind("open", 2, [("0.5", "0.6", 11, 20), ("\\frac{1}{4}", "\\frac{1}{3}", 7, 24), ("1.2", "1.3", 5, 4)])
def _(l, r, a, b):
    lo, hi = (Q(l), Q(r)) if "frac" not in l else (Q(1, 4), Q(1, 3))
    m = (lo + hi) / 2
    assert m == Q(a, b)
    return P(f"${l}$ ба ${r}$ хоёрын яг дунд орших рационал тоог бутархайгаар бичээрэй.", f"Write, as a fraction, the rational number exactly halfway between ${l}$ and ${r}$.", f"${rat(m)}$",
             [(f"${rat(lo+hi)}$", "arith", ("Нийлбэрийг хоёрт хуваах үлджээ.", "The sum still has to be halved.")), (f"${rat((hi-lo)/2)}$", "arith", ("Энэ нь зайн хагас. Бага тоон дээр нэмнэ.", "That is half the gap. Add it to the smaller number.")), (f"${rat(hi-lo)}$", "arith")],
             (f"$\\left({rat(lo)} + {rat(hi)}\\right) \\div 2 = {rat(lo+hi)} \\div 2 = {rat(m)}$.",) * 2, ("Хоёр тооны дунджийг ол.", "Find the mean of the two."), [f"Eq((Rational({lo.p},{lo.q}) + Rational({hi.p},{hi.q}))/2, Rational({m.p},{m.q}))"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Алдааг нэрлээд зөв хариуг бичнэ.", "Name the mistake and give the right answer."),
         ("Тооны олонлог, үе, язгуурын түгээмэл алдааг таних.", "Recognise the usual mistakes with sets, blocks and roots."),
         ("Хэлсэн зүйлийг нэг жишээгээр шалгана.", "Test the claim on one example."))


@G.kind("find-the-mistake", 1, [(64, 8), (100, 10), (144, 12)])
def _(n, r):
    return P(f"Ананд «${R(n)}$ язгууртай учраас иррационал» гэв. Юуг анзаараагүй вэ?", f"Anand says “${R(n)}$ is irrational because it has a root”. What was missed?", (f"${R(n)} = {r}$, рационал", f"${R(n)} = {r}$, rational"),
             [((f"${R(n)} = {n//2}$, рационал", f"${R(n)} = {n//2}$, rational"), "halved"), (("алдаагүй, иррационал", "nothing, it is irrational"), "root-is-irrational"), ((f"${R(n)} = {n}$, рационал", f"${R(n)} = {n}$, rational"), "squared")],
             (f"${r}^2 = {n}$ тул ${R(n)} = {r}$, бүхэл тоо.", f"${r}^2 = {n}$, so ${R(n)} = {r}$, an integer."), ("Язгуурыг бодоорой.", "Work out the root."), [f"Eq(sqrt({n}), {r})"])


@G.kind("find-the-mistake", 2, [("12",), ("48",), ("75",)])
def _(per):
    v = val(0, "", per)
    return P(f"Хулан ${bar(0, '', per)} = {F(per, 100)}$ гэж бичив. Алдааг засаж, үл хураагдах бутархайг бичээрэй.", f"Khulan wrote ${bar(0, '', per)} = {F(per, 100)}$. Fix the mistake and give the fraction in lowest terms.", f"${rat(v)}$",
             [(f"${rat(Q(int(per), 100))}$", "wrong-block", ("Энэ нь ижил утга, зөвхөн хураасан.", "This is the same value, only reduced.")), (f"${rat(Q(int(per), 90))}$", "wrong-block"), (f"${rat(Q(int(per), 999))}$", "wrong-block")],
             (f"${F(per, 100)}$ нь $0.{per}$, төгсгөлөг. Үе хоёр цифртэй тул хуваарь $99$: ${F(per, 99)} = {rat(v)}$.", f"${F(per, 100)}$ is $0.{per}$, which ends. The block has two digits, so the bottom is $99$: ${F(per, 99)} = {rat(v)}$."), ("Бичсэн бутархай нь ямар аравтын бутархайтай тэнцүү вэ?", "Which decimal does that fraction equal?"), [f"Eq(Rational({per},99), Rational({v.p},{v.q}))"])


@G.kind("find-the-mistake", 1, [(40, 20), (90, 45), (26, 13)])
def _(n, h):
    a = isqrt(n)
    return P(f"Энхжин «${R(n)} = {h}$» гэж хэлэв. Хариуг шалгаад, ${R(n)}$ аль хоёр бүхэл тооны хооронд байгааг бичээрэй.", f"Enkhjin says “${R(n)} = {h}$”. Check it, then write the two integers around ${R(n)}$.", f"${a},\\ {a+1}$",
             [(f"${h-1},\\ {h+1}$", "halved"), (f"${a+1},\\ {a+2}$", "next-square"), (f"${a-1},\\ {a}$", "next-square")],
             (f"${h}^2 = {big(h*h)}$, ${n}$ биш: хоёрт хуваажээ. ${a*a} < {n} < {(a+1)**2}$.", f"${h}^2 = {big(h*h)}$, not ${n}$: it was halved. ${a*a} < {n} < {(a+1)**2}$."), (f"${h}$ тоог квадрат зэрэгт дэвшүүлж шалгаарай.", f"Square ${h}$ to check."), [f"Ne({h}**2, {n})", f"{a*a} < {n}", f"{n} < {(a+1)**2}"])


@G.kind("find-the-mistake", 2, [(5, 7), (2, 3), (7, 10)])
def _(a, b):
    lo, hi = sorted([a, b])
    return P(f"Мөнх «${R(lo)} < {R(hi)}$ учраас $-{R(lo)} < -{R(hi)}$» гэв. Дүгнэлтийг засаарай.", f"Munkh says “since ${R(lo)} < {R(hi)}$, $-{R(lo)} < -{R(hi)}$”. Correct the conclusion.", f"$-{R(hi)} < -{R(lo)}$",
             [(f"$-{R(lo)} < -{R(hi)}$", "negatives"), (f"$-{R(lo)} = -{R(hi)}$", "arith"), (f"${R(hi)} < -{R(lo)}$", "negatives", ("Эерэг тоо сөрөг тооноос бага байж болохгүй.", "A positive number cannot be less than a negative one."))],
             (f"$-1$-ээр үржүүлэхэд жишилтийн чиглэл эсрэгээр солигдоно: $-{R(hi)} < -{R(lo)}$.", f"Multiplying by $-1$ turns the inequality round: $-{R(hi)} < -{R(lo)}$."), ("Хоёр тоог тоон шулуун дээр байрлуулаарай.", "Place both on the number line."), [f"-sqrt({hi}) < -sqrt({lo})"])


@G.kind("find-the-mistake", 2, [("3.14", "\\pi", Q(157, 50)), ("1.41", R(2), Q(141, 100)), ("1.73", R(3), Q(173, 100))])
def _(d, x, v):
    return P(f"Төгөлдөр «${x} = {d}$ учраас ${x}$ рационал» гэв. Хаана алдсан бэ?", f"Tuguldur says “${x} = {d}$, so ${x}$ is rational”. Where is the mistake?", (f"${d}$ нь зөвхөн ойролцоо утга", f"${d}$ is only an approximation"),
             [((f"${d}$ нь иррационал", f"${d}$ is irrational"), "long-is-irrational"), ((f"${x}$ бодит тоо биш", f"${x}$ is not a real number"), "wrong-set", ("Иррационал тоо бодит тоонд хамаарна.", "Irrational numbers are real numbers.")), ((f"алдаагүй, ${x}$ рационал", f"no mistake, ${x}$ is rational"), "wrong-reason")],
             (f"${x} \\approx {d}$. Аравтын бичлэг нь үегүй цааш үргэлжилдэг тул ${x}$ иррационал.", f"${x} \\approx {d}$. Its decimal goes on without a repeating block, so ${x}$ is irrational."), ("Тэнцүү ба ойролцоо хоёр ялгаатай.", "Equal and approximately equal are different."), [f"Ne({ {'3.14':'pi','1.41':'sqrt(2)','1.73':'sqrt(3)'}[d] }, Rational({v.p},{v.q}))"])


@G.kind("find-the-mistake", 3, [("1", "8"), ("3", "6"), ("7", "2")])
def _(pre, per):
    v, w = val(0, pre, per), val(0, "", pre + per)
    return P(f"Цэлмэг ${bar(0, pre, per)}$ тоог ${F(pre+per, 99)}$ гэж бичив. Ямар алдаа гарсан бэ? Зөв бутархайг бичээрэй.", f"Tselmeg wrote ${bar(0, pre, per)}$ as ${F(pre+per, 99)}$. What went wrong? Give the right fraction.", f"${rat(v)}$",
             [(f"${rat(Q(int(pre+per), 90))}$", "arith", ("Давтагдахгүй цифрийг хасаагүй байна.", "The digit that does not repeat was not subtracted.")), (f"${rat(w)}$", "wrong-block", ("Энэ нь хоёр цифр хоёулаа давтагдах үеийн утга.", "That is the value when both digits repeat.")), (f"${rat(Q(int(pre+per), 100))}$", "wrong-block")],
             (f"${F(pre+per, 99)}$ нь ${bar(0, '', pre+per)}$. Энд зөвхөн ${per}$ давтагдана: $x = {F(int(pre+per)-int(pre), 90)} = {rat(v)}$.", f"${F(pre+per, 99)}$ is ${bar(0, '', pre+per)}$. Here only the ${per}$ repeats: $x = {F(int(pre+per)-int(pre), 90)} = {rat(v)}$."), ("Аль цифр давтагдаж байна вэ?", "Which digit repeats?"), [f"Eq(Rational({int(pre+per)-int(pre)},90), Rational({v.p},{v.q}))", f"Ne(Rational({v.p},{v.q}), Rational({w.p},{w.q}))"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Өгүүлбэртэй бодлого", "Word problems"),
         ("Хариуг нэгжтэй нь бичээд, утга учиртай эсэхийг шалгана.", "Answer with units and check that it makes sense."),
         ("Бодит тооны мэдлэгийг хэмжилт, мөнгө, талбайд ашиглах.", "Use real numbers in measurement, money and area."),
         ("Талбайгаас тал руу шилжихэд язгуур авна.", "To go from an area to a side, take the root."))


@H.kind("modelling", 1, [(30,), (75,), (55,)])
def _(n):
    a = isqrt(n)
    return P(f"Квадрат хэлбэртэй хашааны талбай ${n}$ м². Талын урт нь ямар хоёр дараалсан бүхэл метрийн хооронд байх вэ?", f"A square yard has area ${n}$ m². Between which two consecutive whole numbers of metres is its side?", (f"${a}$ м ба ${a+1}$ м", f"${a}$ m and ${a+1}$ m"),
             [((f"${n//4}$ м ба ${n//4+1}$ м", f"${n//4}$ m and ${n//4+1}$ m"), "halved", ("Дөрөвт хуваах нь периметрт тохирно, талбайд биш.", "Dividing by four suits a perimeter, not an area.")), ((f"${a+1}$ м ба ${a+2}$ м", f"${a+1}$ m and ${a+2}$ m"), "next-square"), ((f"${n//2}$ м ба ${n//2+1}$ м", f"${n//2}$ m and ${n//2+1}$ m"), "halved"), ((f"${a-1}$ м ба ${a}$ м", f"${a-1}$ m and ${a}$ m"), "next-square")],
             (f"Тал нь ${R(n)}$ м. ${a*a} < {n} < {(a+1)**2}$.", f"The side is ${R(n)}$ m. ${a*a} < {n} < {(a+1)**2}$."), ("Квадратын талыг талбайгаас хэрхэн олох вэ?", "How do you get the side from the area?"), [f"{a*a} < {n}", f"{n} < {(a+1)**2}"])


@H.kind("modelling", 2, [(20, 5), (52, 8), (68, 9)])
def _(n, k):
    return P(f"Талбай нь ${n}$ м² квадрат шалыг тал нь ${k}$ м квадрат хивсээр бүтэн дэвсэж болох уу? Тооцоогоор харуулаарай.", f"A square floor has area ${n}$ m². Will a square carpet with side ${k}$ m cover it all? Show the calculation.", (f"тийм, ${k*k} > {n}$", f"yes, ${k*k} > {n}$"),
             [((f"үгүй, ${2*k} < {n}$", f"no, ${2*k} < {n}$"), "halved", ("Квадратын талбай нь талыг өөрөөр нь үржүүлсэнтэй тэнцүү.", "The area of a square is the side times itself.")), ((f"үгүй, ${4*k} < {n}$", f"no, ${4*k} < {n}$"), "halved", ("Энэ нь периметр.", "That is the perimeter.")), ((f"үгүй, ${k} < {n}$", f"no, ${k} < {n}$"), "squared", ("Уртыг талбайтай шууд жишиж болохгүй.", "A length cannot be compared with an area."))],
             (f"Хивсний талбай ${k}^2 = {k*k}$ м², шалныхаас их.", f"The carpet has area ${k}^2 = {k*k}$ m², more than the floor."), ("Хивсний талбайг ол.", "Find the area of the carpet."), [f"{k*k} > {n}"])


@H.kind("modelling", 2, [(3, 10000), (6, 50000), (9, 20000)])
def _(k, m):
    r = m // k
    left = m - r * k
    return P(f"${big(m)}$ төгрөгийг ${k}$ хүүхэд тэнцүү хуваав. Нэг хүүхдэд ногдох дүн төгсгөлөг аравтын бутархай юу? Хүн бүр бүхэл төгрөг авбал хэдэн төгрөг үлдэх вэ?", f"${big(m)}$ tugriks are shared equally by ${k}$ children. Is each share a terminating decimal? If everyone takes whole tugriks, how many are left?", (f"үгүй, ${left}$ төгрөг", f"no, ${left}$ tugriks"),
             [((f"тийм, ${left}$ төгрөг", f"yes, ${left}$ tugriks"), "long-is-irrational", ("Хуваалт дуусахгүй, цифр давтагдана.", "The division does not end, a digit repeats.")), (("тийм, $0$ төгрөг", "yes, $0$ tugriks"), "arith"), ((f"үгүй, ${left+1}$ төгрөг", f"no, ${left+1}$ tugriks"), "arith"), ((f"үгүй, ${k}$ төгрөг", f"no, ${k}$ tugriks"), "arith")],
             (f"${big(m)} \\div {k} = {bar(big(r), '', str(left*9//k))}$. ${k} \\cdot {big(r)} = {big(r*k)}$, үлдэгдэл ${left}$.", f"${big(m)} \\div {k} = {bar(big(r), '', str(left*9//k))}$. ${k} \\cdot {big(r)} = {big(r*k)}$, with ${left}$ left."), ("Үлдэгдэлтэй хуваана.", "Divide with a remainder."), [f"Eq({k}*{r} + {left}, {m})", f"{left} < {k}", f"Eq(Rational({left},{k}), Rational({left*9//k},9))"])


@H.kind("compare", 2, [(2, 3, "0.65"), (5, 6, "0.8"), (4, 9, "0.45")])
def _(a, b, d):
    v, w = Q(a, b), Q(d)
    f = v > w
    X = ("А", "A") if f else ("Б", "B")
    Y = ("Б", "B") if f else ("А", "A")
    s = str(int(v * 1000) / 1000)
    return P(f"А сав ${F(a, b)}$ хүртэл, адил хэмжээтэй Б сав ${d}$ хүртэл дүүрсэн. Аль саванд илүү их ус байна вэ? Ялгаврыг бутархайгаар бичээрэй.", f"Tank A is ${F(a, b)}$ full and tank B, of the same size, is ${d}$ full. Which holds more? Write the difference as a fraction.", (f"{X[0]} сав, ${rat(abs(v-w))}$", f"tank {X[1]}, ${rat(abs(v-w))}$"),
             [((f"{Y[0]} сав, ${rat(abs(v-w))}$", f"tank {Y[1]}, ${rat(abs(v-w))}$"), "order-reversed"), ((f"{X[0]} сав, ${rat(abs(v-w)*2)}$", f"tank {X[1]}, ${rat(abs(v-w)*2)}$"), "arith"), ((f"{Y[0]} сав, ${rat(v+w)}$", f"tank {Y[1]}, ${rat(v+w)}$"), "arith", ("Нэмсэн байна, хасах хэрэгтэй.", "Added instead of subtracting."))],
             (f"${d} = {rat(w)}$. Ялгавар ${rat(max(v,w))} - {rat(min(v,w))} = {rat(abs(v-w))}$.", f"${d} = {rat(w)}$. The difference is ${rat(max(v,w))} - {rat(min(v,w))} = {rat(abs(v-w))}$."), ("Хоёуланг нь бутархай болгоорой.", "Turn both into fractions."), [f"Eq(Abs(Rational({v.p},{v.q}) - Rational({w.p},{w.q})), Rational({abs(v-w).p},{abs(v-w).q}))"])


@H.kind("modelling", 3, [(2, 5), (3, 6), (4, 9)])
def _(a, b):
    n = a * a + b * b
    c = isqrt(n)
    return P(f"Тал нь ${a}$ м ба ${b}$ м хоёр квадрат талбайг нийлүүлж, ижил нийт талбайтай нэг квадрат талбай хийжээ. Шинэ талбайн тал рационал тоо юу? Аль хоёр бүхэл метрийн хооронд вэ?", f"Two square plots with sides ${a}$ m and ${b}$ m are replaced by one square plot of the same total area. Is its side rational? Between which whole metres is it?", (f"үгүй, ${c}$ ба ${c+1}$", f"no, ${c}$ and ${c+1}$"),
             [((f"тийм, яг ${a+b}$", f"yes, exactly ${a+b}$"), "wrong-reason", ("Талуудыг биш, талбайнуудыг нэмнэ.", "Add the areas, not the sides.")), ((f"үгүй, ${c+1}$ ба ${c+2}$", f"no, ${c+1}$ and ${c+2}$"), "next-square"), ((f"тийм, ${c}$ ба ${c+1}$", f"yes, ${c}$ and ${c+1}$"), "root-is-irrational", (f"${n}$ гүйцэд квадрат биш.", f"${n}$ is not a perfect square."))],
             (f"Нийт талбай ${a*a} + {b*b} = {n}$ м², тал нь ${R(n)}$ м. ${c*c} < {n} < {(c+1)**2}$.", f"The total area is ${a*a} + {b*b} = {n}$ m², so the side is ${R(n)}$ m. ${c*c} < {n} < {(c+1)**2}$."), ("Эхлээд талбайнуудыг нэмнэ.", "Add the areas first."), [f"Eq({a}**2+{b}**2, {n})", f"{c*c} < {n}", f"{n} < {(c+1)**2}"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү бодлого. Хэд хэдэн алхам шаардана.", "Stretch problems that take several steps."),
         ("Бодит тооны тухай дүгнэлтийг үндэслэж хэлэх.", "Reason about real numbers and justify the conclusion."),
         ("Тодорхойлолтоос эхэлнэ.", "Start from the definition."))


@X.kind("explain", 5, [(3, 2), (5, 3), (2, 5)])
def _(a, n):
    return P(f"${R(n)}$ иррационал гэдгийг мэднэ. ${a} + {R(n)}$ рационал байж болох уу? $r$ үсгээр тэмдэглээд үндэслээрэй.", f"You know ${R(n)}$ is irrational. Can ${a} + {R(n)}$ be rational? Call it $r$ and justify.", (f"үгүй, ${R(n)} = r - {a}$ рационал болох байсан", f"no, ${R(n)} = r - {a}$ would be rational"),
             [((f"тийм, ${a}$ рационал учраас", f"yes, because ${a}$ is rational"), "wrong-reason"), ((f"тийм, ${R(n)}$ тоог бөөрөнхийлж болно", f"yes, ${R(n)}$ can be rounded"), "wrong-reason", ("Ойролцоо утга нь тоо өөрөө биш.", "An approximation is not the number itself.")), ((f"үгүй, ${a}$ иррационал учраас", f"no, because ${a}$ is irrational"), "wrong-reason")],
             (f"$r$ рационал гэе. Тэгвэл ${R(n)} = r - {a}$ хоёр рационал тооны ялгавар тул рационал болно. Энэ нь өгсөнтэй зөрчилдөнө.", f"Suppose $r$ is rational. Then ${R(n)} = r - {a}$ is a difference of two rational numbers, so rational. That contradicts what is given."), ("Эсрэгээр нь үзээд зөрчил хайгаарай.", "Suppose the opposite and look for a contradiction."), [f"Eq(({a} + sqrt({n})) - {a}, sqrt({n}))"])


@X.kind("multi-step", 5, [(4, 7), (2, 11), (1, 13)])
def _(k, n):
    # digits: k/n decimal block sum
    x = Q(k, n)
    m = 1
    while (10**m - 1) % n:
        m += 1
    per = str(int(x * (10**m - 1))).zfill(m)
    s = sum(map(int, per))
    N = 2 * m
    return P(f"${F(k, n)}$ бутархайн аравтын бичлэгийн таслалын хойших эхний ${N}$ цифрийн нийлбэрийг олоорой.", f"Find the sum of the first ${N}$ digits after the point in the decimal for ${F(k, n)}$.", f"${2*s}$",
             [(f"${s}$", "wrong-block", (f"Энэ нь нэг үеийн нийлбэр. ${N}$ цифрт хоёр үе бий.", f"That is one block. ${N}$ digits hold two blocks.")), (f"${3*s}$", "wrong-block"), (f"${2*s+int(per[0])}$", "arith"), (f"${2*s-int(per[-1])}$", "arith")],
             (f"${F(k, n)} = {bar(0, '', per)}$. Нэг үеийн нийлбэр ${' + '.join(per)} = {s}$, хоёр үе: ${2*s}$.", f"${F(k, n)} = {bar(0, '', per)}$. One block adds to ${' + '.join(per)} = {s}$, two blocks to ${2*s}$."), ("Эхлээд үеийг ол.", "Find the block first."), [f"Eq(Rational({k},{n}), Rational({int(per)},{10**m-1}))", f"Eq(2*({'+'.join(per)}), {2*s})"])


@X.kind("reverse", 5, [(5, 3), (7, 2), (6, 5)])
def _(a, c):
    # largest n with sqrt(n)+c < a+c+... : sqrt(n + c) < a
    n = a * a - c - 1
    return P(f"$n$ бүхэл тоо, ${R('n + ' + str(c))} < {a}$ байв. $n$-ийн хамгийн их утгыг олоорой. Энэ үед язгуур рационал уу?", f"$n$ is an integer and ${R('n + ' + str(c))} < {a}$. Find the greatest $n$. Is the root rational then?", (f"$n = {n}$, иррационал", f"$n = {n}$, irrational"),
             [((f"$n = {n+1}$, рационал", f"$n = {n+1}$, rational"), "arith", (f"Энэ үед язгуур яг ${a}$ болно.", f"Then the root is exactly ${a}$.")), ((f"$n = {a*a-1}$, иррационал", f"$n = {a*a-1}$, irrational"), "arith", (f"{W(c,'acc')} хасаагүй байна.", f"The ${c}$ was not subtracted.")), ((f"$n = {n}$, рационал", f"$n = {n}$, rational"), "root-is-irrational", ("Язгуур доорх тоо гүйцэд квадрат биш.", "The number inside is not a perfect square."))],
             (f"$n + {c} < {a*a}$, $n < {a*a-c}$, хамгийн их нь ${n}$. Язгуур нь ${R(n+c)}$, ${n+c}$ гүйцэд квадрат биш.", f"$n + {c} < {a*a}$, so $n < {a*a-c}$ and the greatest is ${n}$. The root is ${R(n+c)}$, and ${n+c}$ is not a perfect square."), ("Хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Square both sides."), [f"{n}+{c} < {a*a}", f"Eq({n}+1+{c}, {a*a})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
