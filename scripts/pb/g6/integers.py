# -*- coding: utf-8 -*-
"""Grade 6 · Integers.

Skill: read, order and calculate with positive and negative whole numbers, and
use them for levels, temperatures, money and scores.
What goes wrong: among negatives the bigger-looking one is called larger, sizes
are added when the signs differ, minus a negative stays a minus, "two minuses
make a plus" is used on a sum, the minus sign inside a size is kept.
Can do it: predicts the sign first, works several operations in the right order
and says what a negative answer means in the story.
"""
from bank_kit import Part, W, WHY, br, plane, table
from bank_kit import P as _P

UNIT, PREFIX = "integers", "g6-in"
TITLE = ("Бүхэл тоо", "Integers")
BLURB = ("Бүхэл тоог тоон шулуун дээр уншиж, жишиж, абсолют утгыг нь олж, дөрвөн үйлдэл хийж, өгүүлбэртэй бодлогод хэрэглэх.",
         "Reading and ordering integers on the number line, absolute value, the four operations and stories.")
MASTERY = {
    "skill": ("Эерэг, сөрөг бүхэл тоог жишиж, дөрвөн үйлдлийг зөв хийж, хариуны тэмдгийг урьдчилж хэлнэ.",
              "Compare integers, carry out the four operations and predict the sign of the answer."),
    "mistakes": [
        ("Сөрөг тоонуудыг эерэг мэт жиших.", "Comparing negatives as if they were positive."),
        ("Тэмдэг өөр байхад абсолют утгуудыг нэмэх.", "Adding the sizes when the signs are different."),
        ("Сөрөг тоог хасахдаа нэмэх болгож өөрчлөхгүй үлдээх.", "Not turning minus a negative into plus."),
        ("Үржүүлэхийн тэмдгийн дүрмийг нэмэхэд хэрэглэх.", "Using the sign rule for products on a sum."),
    ],
    "canDo": ("Хэд хэдэн үйлдэлтэй бодлогыг тэмдгийн алдаагүй бодож, сөрөг хариу юуг илэрхийлэхийг хэлнэ.",
              "Solve a problem with several operations without sign errors and say what a negative answer means."),
}
WHY.update({
    "sign-lost": ("Хариуны тэмдэг буруу байна.", "The sign of the answer is wrong."),
    "one-step-off": ("Нэг алхмаар зөрсөн байна.", "One step out."),
    "tick-size": ("Нэг хуваарь хэдэн нэгж болохыг эхлээд олоорой.", "First find how much one tick is worth."),
    "from-zero": ("Зайг тэгээс биш, өгсөн тооноос хэмжинэ.", "Measure from the given number, not from zero."),
    "one-only": ("Нэг хариуг л бичжээ, нөгөө нь дутуу.", "Only one of the answers is given."),
    "negatives-order": ("Сөрөг тоонуудаас тэгт ойр нь их.", "Among negatives the one nearer zero is larger."),
    "order-reversed": ("Дараалал урвуу байна.", "The order is reversed."),
    "sizes-only": ("Тэмдгийг орхиж, абсолют утгаар нь бодожээ.", "The signs were dropped and only the sizes were used."),
    "end-value": ("Захын тоог буруу тоолжээ.", "An end value was counted wrongly."),
    "abs-kept-sign": ("Абсолют утга нь тэг хүртэлх зай, сөрөг байж болохгүй.", "Absolute value is a distance from zero, so it is never negative."),
    "added-sizes": ("Тэмдэг өөр үед абсолют утгуудыг хасна, нэмэхгүй.", "When the signs differ, subtract the sizes, do not add them."),
    "subtracted-sizes": ("Тэмдэг ижил үед абсолют утгуудыг нэмнэ.", "When the signs are the same, add the sizes."),
    "minus-negative": ("Сөрөг тоог хасах нь эсрэг тоог нь нэмэхтэй адил.", "Subtracting a negative is adding its opposite."),
    "wrong-direction": ("Тоон шулуун дээр буруу зүг рүү явжээ.", "Moved the wrong way on the number line."),
    "wrong-operation": ("Үйлдлээ буруу сонгожээ.", "The wrong operation was used."),
    "missed-term": ("Нэг хэсгийг орхисон байна.", "One part was left out."),
    "even-count": ("Сөрөг үржигдэхүүний тоог дахин тоолоорой.", "Count the negative factors again."),
    "order-of-operations": ("Үйлдлийн дараалал зөрчигдсөн байна.", "The order of operations was broken."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
})
X_ = "\\cdot"
D_ = "\\div"


def P(mn, en, ans, wrong, why, hint, check, fig=None):
    return _P(mn, en, ans, [w for w in wrong if w[0] is not None], why, hint, check, fig)


def n(v):
    return f"${v}$"


def L(vs):
    return "$" + ",\\ ".join(str(v) for v in vs) + "$"


def deg(v):
    return f"${v}^\\circ$"


def metre(v):
    return (f"${v}$ м", f"${v}$ m")


def signed(v):
    """A term of a sum after the first one."""
    return f"+ {br(v)}"


def total(vs):
    return " ".join([str(vs[0]), *[signed(v) for v in vs[1:]]])


def zline(lo, hi, step, labels, pts):
    """A number line with a tick every `step`; only `labels` get a number, points are lettered."""
    k = 10 / (hi - lo)
    P_, O, hide = [], [], []

    def add(i, x, y, label=""):
        P_.append({"id": i, "x": round(float(x), 3), "y": float(y), "label": label})
        if not label:
            hide.append(i)
    add("L", lo * k, 0), add("R", hi * k, 0), add("up", lo * k, 0.5)
    O.append({"kind": "line", "from": "L", "to": "R"})
    for j, v in enumerate(range(lo, hi + 1, step)):
        h = 0.26 if v in labels else 0.15
        add(f"a{j}", v * k, -h), add(f"b{j}", v * k, h)
        O.append({"kind": "segment", "from": f"a{j}", "to": f"b{j}"})
        if v in labels:
            add(f"c{j}", v * k - 0.1, 0), add(f"d{j}", v * k + 0.1, 0)
            O.append({"kind": "segment", "from": f"c{j}", "to": f"d{j}", "label": str(v).replace("-", "−")})
    for name, v in pts:
        add(name, v * k, 0, name)
    return {"mode": "geo", "geo": {"points": P_, "objects": O, "hidePoints": hide, "height": 120}}


def levels(pts, y):
    """Side view of a lake: heights above (+) and below (-) the surface, read off the grid."""
    return tuple(plane(x=(1, 11), y=y, points=[(a + 1, b, c) for a, b, c in pts], paths=[[(1, 0), (11, 0)]], data=True, xStep=20, yStep=2, yLabel=t) for t in ("Түвшин, м", "Level, m"))


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Бүхэл тоо ба тоон шулуун", "Integers and the number line"),
         ("Тэгээс баруун талд эерэг, зүүн талд сөрөг тоо байрлана.", "Positive numbers are to the right of zero, negative numbers to the left."),
         ("Бүхэл тоог тоон шулуунаас унших, эсрэг тоог олох.", "Read integers from a number line and find opposites."),
         ("Нэг хуваарь хэдэн нэгж болохыг эхлээд олоод, тэгээс тоолно.", "Find what one tick is worth, then count from zero."))


@A.kind("modelling", 1, [("Нуурын гадаргыг $0$ м гэе. Загас гадаргаас $12$ м доор байна. Загасны түвшнийг", "Call the surface of a lake $0$ m. A fish is $12$ m below the surface. Write its level", -12, "Гадаргаас доош тул сөрөг", "It is below the surface, so it is negative"),
                         ("Уулын бэлийг $0$ м гэе. Уулчин бэлээс $300$ м дээш авирчээ. Уулчны түвшнийг", "Call the foot of a mountain $0$ m. A climber has gone $300$ m up from it. Write the climber's level", 300, "Бэлээс дээш тул эерэг", "It is above the foot, so it is positive"),
                         ("Уурхайн амыг $0$ м гэе. Ажилчин $45$ м гүнд байна. Ажилчны түвшнийг", "Call the mouth of a mine $0$ m. A worker is at a depth of $45$ m. Write the worker's level", -45, "Гүн нь амнаас доош тул сөрөг", "The depth is below the mouth, so it is negative")])
def _(mn, en, v, wm, we):
    return P(f"{mn} бүхэл тоогоор бичээрэй.", f"{en} as an integer.", metre(v),
             [(metre(-v), "wrong-direction", ("Дээш эерэг, доош сөрөг.", "Up is positive, down is negative.")), (metre(0), "from-zero", ("Энэ нь эхлэх түвшин.", "That is the starting level.")), (metre(v * 2), "arith")],
             (f"{wm}: ${v}$ м.", f"{we}: ${v}$ m."), ("Тэг түвшнээс дээш үү, доош уу?", "Is it above or below the zero level?"), [f"Eq(0 {'+' if v > 0 else '-'} {abs(v)}, {v})"])


@A.kind("figure", 1, [(-6, 6, 1, (0, 5), -4), (-12, 8, 2, (0, 8), -10), (-30, 20, 5, (0, 20), -15)])
def _(lo, hi, s, lab, v):
    return P("$A$ цэгт ямар тоо харгалзах вэ?", "What number is at point $A$?", n(v),
             [(n(-v), "sign-lost", ("$A$ нь тэгийн зүүн талд байна.", "$A$ is to the left of zero.")), (n(v // s) if s > 1 else n(v - 2), "tick-size"), (n(v + s), "one-step-off"), (n(v - s), "one-step-off")],
             (f"Нэг хуваарь ${s}$ нэгж. Тэгээс зүүн тийш ${-v//s}$ хуваарь: ${v}$.", f"One tick is ${s}$. Going left from zero takes ${-v//s}$ ticks: ${v}$."),
             ("Тоотой хоёр хуваарийн хооронд хэдэн алхам байна вэ?", "How many steps are there between the two numbered ticks?"), [f"Eq(-{-v//s}*{s}, {v})", f"Eq({lab[1]}/{s}, {lab[1]//s})"], fig=zline(lo, hi, s, lab, [("A", v)]))


@A.kind("figure", 2, [(-7, 5, 3, -5), (-5, 7, 4, 1), (-6, 6, 5, -2)])
def _(lo, hi, a, c):
    return P("Хуваарь бүр $1$ нэгж. $A$ ба $B$ цэгт эсрэг тоонууд харгалзана. $C$ цэгийн тоог олоорой.", "Each tick is $1$ unit. The numbers at $A$ and $B$ are opposites. Find the number at $C$.", n(c),
             [(n(-c), "sign-lost"), (n(c + a), "from-zero", ("Энэ нь $A$ цэгээс тоолсон алхам. Тэг нь $A$ ба $B$ хоёрын дунд байна.", "Those are the steps from $A$. Zero is halfway between $A$ and $B$.")), (n(c - 1), "one-step-off"), (n(c + 1), "one-step-off")],
             (f"$A$, $B$ хоёрын хооронд ${2*a}$ нэгж байгаа тул тэг нь дундаа, тус бүрээс ${a}$ нэгж зайтай. Тэндээс тоолбол $C$ нь ${c}$.", f"$A$ and $B$ are ${2*a}$ units apart, so zero is in the middle, ${a}$ units from each. Counting from there, $C$ is ${c}$."),
             ("Эсрэг тоонууд тэгээс ижил зайтай.", "Opposites are the same distance from zero."), [f"Eq({a} + (-{a}), 0)", f"Eq({c} - (-{a}), {c + a})"], fig=zline(lo, hi, 1, (), [("A", -a), ("B", a), ("C", c)]))


@A.kind("recall", 1, [(7, 2), (4, 3), (9, 4)])
def _(a, k):
    e = str(-a)
    for _i in range(k - 1):
        e = f"-({e})"
    v = a * (-1)**k
    return P(f"${e}$ илэрхийллийг нэг тоогоор бичээрэй.", f"Write ${e}$ as a single number.", n(v),
             [(n(-v), "even-count", ("Хасах тэмдгийг дахин тоолоорой.", "Count the minus signs again.")), (n(k * v), "wrong-operation", ("Тоог нэмэхгүй, зөвхөн тэмдэг нь солигдоно.", "Nothing is added. Only the sign changes.")), ("$0$", "wrong-operation", ("Энэ нь тоо ба эсрэг тооны нийлбэр.", "That is a number plus its opposite."))],
             (f"Хасах тэмдэг бүр эсрэг тоо руу шилжүүлнэ. ${k}$ хасах тэмдэг байгаа тул хариу ${v}$.", f"Every minus sign takes you to the opposite. There are ${k}$ minus signs, so the answer is ${v}$."),
             ("Дотор талын хаалтнаас эхлээрэй.", "Start from the inside bracket."), [f"Eq({e}, {v})"])


@A.kind("reverse", 2, [(-2, 5), (1, 6), (-7, 4)])
def _(c, d):
    a, b = c - d, c + d
    return P(f"Тоон шулуун дээр ${c}$ тооноос ${d}$ нэгж зайтай хоёр тоог бичээрэй.", f"Write the two numbers that are ${d}$ units from ${c}$ on the number line.", L((a, b)),
             [(L((-d, d)), "from-zero"), (L((-b, -a)), "sign-lost"), (n(b), "one-only"), (L((a - 1, b + 1)), "one-step-off")],
             (f"Зүүн тийш: ${c} - {d} = {a}$. Баруун тийш: ${c} + {d} = {b}$.", f"To the left: ${c} - {d} = {a}$. To the right: ${c} + {d} = {b}$."),
             ("Хоёр зүг рүү явж болно.", "You can go in two directions."), [f"Eq({c} - ({a}), {d})", f"Eq({b} - ({c}), {d})"])


@A.kind("recall", 1, [(("-8", "0", "3.5", "12"), 2), (("-2", "\\frac{1}{2}", "7", "-15"), 1), (("100", "-1", "0", "-0.4"), 3)])
def _(t, i):
    lo = {"3.5": 3, "\\frac{1}{2}": 0, "-0.4": -1}[t[i]]
    val = {"3.5": "Rational(7,2)", "\\frac{1}{2}": "Rational(1,2)", "-0.4": "Rational(-2,5)"}[t[i]]
    rest = [x for j, x in enumerate(t) if j != i]
    return P(f"{L(t)} тоонуудын нэг нь бүхэл тоо биш. Түүнийг бичээрэй.", f"One of {L(t)} is not an integer. Write it.", n(t[i]),
             [(n(x), "sign-lost" if x[0] == "-" else "wrong-operation", ("Энэ бол сөрөг бүхэл тоо.", "This is a negative integer.") if x[0] == "-" else ("Тэг бол бүхэл тоо.", "Zero is an integer.") if x == "0" else ("Энэ бол бүхэл тоо.", "This is an integer.")) for x in rest],
             (f"${t[i]}$ нь ${lo}$ ба ${lo+1}$ хоёрын хооронд байрлана. Бусад нь бүхэл тоо.", f"${t[i]}$ lies between ${lo}$ and ${lo+1}$. The others are integers."),
             ("Аль нь хоёр бүхэл тооны хооронд орших вэ?", "Which one lies between two whole numbers?"), [f"{lo} < {val}", f"{val} < {lo+1}"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Жиших ба эрэмбэлэх", "Comparing and ordering"),
         ("Тоон шулуун дээр баруун талд байгаа тоо нь их.", "On the number line the number further right is larger."),
         ("Бүхэл тоонуудыг жишиж, эрэмбэлэх.", "Compare integers and put them in order."),
         ("Сөрөг тоонуудаас тэгт ойр нь их.", "Among negative numbers the one nearer zero is larger."))


@B.kind("compare", 1, [(-7, -4), (3, -12), (-9, 0)])
def _(a, b):
    s, o = ("<", ">") if a < b else (">", "<")
    return P(f"Хоосон нүдэнд $<$, $>$, $=$ тэмдгийн аль нь тохирох вэ? ${a}\\ \\square\\ {{{b}}}$", f"Which of $<$, $>$, $=$ goes in the box? ${a}\\ \\square\\ {{{b}}}$", f"${s}$",
             [(f"${o}$", "negatives-order", ("Тоон шулуун дээр аль нь баруун талд байгааг хараарай.", "See which one is further right on the number line.")), ("$=$", "arith", ("Хоёр өөр тоо.", "These are two different numbers.")), (("жишиж болохгүй", "they cannot be compared"), "arith", ("Аль ч хоёр бүхэл тоог жишиж болно.", "Any two integers can be compared."))],
             (f"Тоон шулуун дээр ${max(a, b)}$ нь баруун талд байгаа тул ${a} {s} {b}$.", f"${max(a, b)}$ is further right on the number line, so ${a} {s} {b}$."),
             ("Хоёр тоог тоон шулуун дээр төсөөлөөрэй.", "Picture both numbers on a number line."), [f"{a} {s} {b}"])


@B.kind("compare", 1, [((3, -5, 0, -2),), ((-1, -11, 1, -10),), ((-3, 6, -8, -6),)])
def _(v):
    ln = lambda o: "$" + " < ".join(map(str, o)) + "$"
    s = sorted(v)
    return P(f"{L(v)} тоонуудыг багаас нь их рүү $<$ тэмдгээр холбож бичээрэй.", f"Write {L(v)} from least to greatest, joined by $<$.", ln(s),
             [(ln(s[::-1]), "order-reversed"), (ln(sorted(v, key=abs)), "sizes-only"), (ln([s[1], s[0], s[2], s[3]]), "negatives-order"), (ln([s[0], s[2], s[1], s[3]]), "negatives-order")],
             (f"Тэгээс зүүн тийш хамгийн хол нь ${s[0]}$, баруун талд хамгийн хол нь ${s[-1]}$: {ln(s)}.", f"${s[0]}$ is the furthest left and ${s[-1]}$ the furthest right: {ln(s)}."),
             ("Сөрөг тоонуудаас эхлээрэй.", "Start with the negative numbers."), [f"{a} < {b}" for a, b in zip(s, s[1:])])


CITY = [("Улаангом", "Ulaangom"), ("Мөрөн", "Murun"), ("Ховд", "Khovd"), ("Даланзадгад", "Dalanzadgad")]


def ctable(k, *rows):
    return table([("Хот", "City")[k], *[c[k] for c in CITY]], [[r[0][k], *[deg(x) for x in r[1]]] for r in rows])


@B.kind("figure", 2, [((-31, -24, -27, -12),), ((-9, -14, 2, -5),), ((-18, -20, -21, -7),)])
def _(v):
    s = sorted(range(4), key=lambda i: v[i])
    row = (("Температур", "Temperature"), v)
    return P(f"Шөнийн температурыг хэмжжээ.{ctable(0, row)}Хүйтнээрээ хоёрдугаарт орох хотыг бичээрэй.", f"These are night temperatures.{ctable(1, row)}Write the second coldest city.", CITY[s[1]],
             [(CITY[s[0]], "one-step-off", ("Энэ нь хамгийн хүйтэн хот.", "That is the coldest city.")), (CITY[s[2]], "order-reversed", ("Энэ нь дулаанаараа хоёрдугаарт орно.", "That is the second warmest.")), (CITY[s[3]], "sizes-only", ("Энэ нь хамгийн дулаан хот.", "That is the warmest city."))],
             (f"Багаас нь эрэмбэлбэл ${' < '.join(str(v[i]) for i in s)}$. Хоёр дахь нь ${v[s[1]]}$ градус.", f"From the lowest: ${' < '.join(str(v[i]) for i in s)}$. The second is ${v[s[1]]}$ degrees."),
             ("Температур бага байх тусам хүйтэн.", "The lower the temperature, the colder it is."), [f"{v[a]} < {v[b]}" for a, b in zip(s, s[1:])])


@B.kind("open", 2, [("4", "<", 47, (8, 9), tuple(range(7))), ("6", ">", 62, (0, 1), tuple(range(3, 10))), ("9", ">", 93, (0, 1, 2), tuple(range(4, 10)))])
def _(t, s, m, good, bad):
    eq = sorted([*good, m % 10])
    return P(f"$-{t}\\square\\ {s}\\ {{-{m}}}$ үнэн болгох бүх цифрийг бичээрэй.", f"Write every digit that makes $-{t}\\square\\ {s}\\ {{-{m}}}$ true.", L(good),
             [(L(bad), "negatives-order"), (L(eq), "end-value", (f"$-{m}$ өөрөөсөө их ч биш, бага ч биш.", f"$-{m}$ is neither larger nor smaller than itself.")), (n(good[-1]), "one-only"), (n(good[0]), "one-only")],
             (f"{' ба '.join(f'$-{t}{g} {s} -{m}$' for g in good)}. Сөрөг тооны абсолют утга {'их' if s == '<' else 'бага'} байх тусам тоо өөрөө {'бага' if s == '<' else 'их'}.", f"{' and '.join(f'$-{t}{g} {s} -{m}$' for g in good)}. The {'larger' if s == '<' else 'smaller'} the size of a negative, the {'smaller' if s == '<' else 'larger'} the number."),
             (f"Бидний хайж буй тоо $-{m}$ тооноос аль талд байх ёстой вэ?", f"On which side of $-{m}$ must the number we want be?"), [f"-{t}{g} {s} -{m}" for g in good] + [f"Not(-{t}{g} {s} -{m})" for g in bad])


@B.kind("figure", 3, [(-6, 6, -5, 2), (-5, 7, -2, 4), (-7, 7, -6, -3)])
def _(lo, hi, a, b):
    nm = {"a": a, "b": b, "-a": -a, "-b": -b}
    o = sorted(nm, key=nm.get)
    ln = lambda x: "$" + " < ".join(x) + "$"
    return P("$a$, $b$, $-a$, $-b$ дөрвийг багаас нь их рүү $<$ тэмдгээр холбож бичээрэй.", "Write $a$, $b$, $-a$, $-b$ from least to greatest, joined by $<$.", ln(o),
             [(ln(o[::-1]), "order-reversed"), (ln(["-b", "-a", "a", "b"] if b > 0 else ["-a", "-b", "b", "a"]), "sign-lost", ("$-a$ нь $a$ тооны эсрэг талд байна. Энд $a$ сөрөг тул $-a$ эерэг.", "$-a$ is on the other side of zero from $a$. Here $a$ is negative, so $-a$ is positive.")), (ln([o[1], o[0], o[3], o[2]]), "negatives-order"), (ln([o[0], o[2], o[1], o[3]]), "arith")],
             (f"$a = {a}$, $b = {b}$ тул $-a = {-a}$, $-b = {-b}$. Тиймээс {ln(o)}.", f"$a = {a}$ and $b = {b}$, so $-a = {-a}$ and $-b = {-b}$. This gives {ln(o)}."),
             ("Эсрэг тоонуудыг тэгийн нөгөө талд тэмдэглээрэй.", "Mark the opposites on the other side of zero."), [f"{nm[p]} < {nm[q]}" for p, q in zip(o, o[1:])], fig=zline(lo, hi, 1, (0,), [("a", a), ("b", b)]))


@B.kind("explain", 2, [("Хамгийн их сөрөг бүхэл тоог", "Write the largest negative integer", -1, ((0, "Тэг сөрөг тоо биш.", "Zero is not negative."), (-9, "Энэ тооноос их сөрөг тоо бий.", "There are larger negative numbers."), (-100, "Энэ тооноос их сөрөг тоо бий.", "There are larger negative numbers.")), "Сөрөг тоонуудаас тэгт хамгийн ойр нь", "The negative integer nearest zero is", ["-1 < 0", "Eq(-1 + 1, 0)"]),
                         ("Хоёр оронтой хамгийн бага бүхэл тоог", "Write the smallest two-digit integer", -99, ((10, "Хоёр оронтой сөрөг тоо ч бий.", "There are negative two-digit numbers too."), (-10, "Энэ нь хоёр оронтой хамгийн их сөрөг тоо.", "That is the largest negative two-digit number."), (99, "Энэ бол хоёр оронтой хамгийн их тоо.", "That is the largest two-digit number.")), "Сөрөг талд тэгээс хамгийн хол хоёр оронтой тоо нь", "The two-digit number furthest from zero on the negative side is", ["-99 < -10", "-99 < 10", "Eq(-99 - 1, -100)"]),
                         ("Гурван оронтой хамгийн их сөрөг бүхэл тоог", "Write the largest negative three-digit integer", -100, ((-999, "Энэ бол гурван оронтой хамгийн бага тоо.", "That is the smallest three-digit number."), (-99, "Энэ тоо хоёр оронтой.", "This number has two digits."), (100, "Энэ тоо эерэг.", "This number is positive.")), "Гурван оронтой сөрөг тоонуудаас тэгт хамгийн ойр нь", "The negative three-digit number nearest zero is", ["-100 > -999", "Eq(-100 + 1, -99)"])])
def _(mn, en, v, wr, wm, we, ck):
    return P(f"{mn} бичээрэй.", f"{en}.", n(v), [(n(w), "negatives-order", (a, b)) for w, a, b in wr], (f"{wm} ${v}$.", f"{we} ${v}$."),
             ("Тоон шулуун дээр хаана байрлахыг төсөөлөөрэй.", "Picture where it is on the number line."), ck)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Абсолют утга", "Absolute value"),
         ("Тооны абсолют утга нь тэр тооноос тэг хүртэлх зай.", "The absolute value of a number is its distance from zero."),
         ("Абсолют утгыг олох, зай гэж ойлгож хэрэглэх.", "Find absolute values and use them as distances."),
         ("Абсолют утга хэзээ ч сөрөг байдаггүй: $|-5| = |5| = 5$.", "An absolute value is never negative: $|-5| = |5| = 5$."))


@C.kind("direct", 1, [(-8, 1, 5), (-12, -1, -7), (6, -1, -15)])
def _(a, s, b):
    v = abs(a) + s * abs(b)
    o = "+" if s > 0 else "-"
    return P(f"Бодоорой: $|{a}| {o} |{b}|$.", f"Work out $|{a}| {o} |{b}|$.", n(v),
             [(n(a + s * b), "abs-kept-sign"), (n(abs(a) - s * abs(b)), "wrong-operation"), (n(-v), "sign-lost"), (n(-abs(a) - abs(b)), "abs-kept-sign", *([(f"Хоёр абсолют утгыг олоод хасаарай: ${abs(a)} - {abs(b)}$.", f"Find the two absolute values, then subtract: ${abs(a)} - {abs(b)}$.")] if v < 0 else []))],
             (f"$|{a}| = {abs(a)}$, $|{b}| = {abs(b)}$. ${abs(a)} {o} {abs(b)} = {v}$.",) * 2, ("Абсолют утга бүрийг эхлээд олоорой.", "Find each absolute value first."), [f"Eq(Abs({a}) {o} Abs({b}), {v})"])


@C.kind("recall", 2, [("-|-7|", -7), ("-|5|", -5), ("|-(-3)|", 3)])
def _(e, v):
    return P(f"${e}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${e}$.", n(v),
             [(n(-v), "abs-kept-sign" if v > 0 else "sign-lost", ("Абсолют утга сөрөг байж болохгүй.", "An absolute value is never negative.") if v > 0 else ("Абсолют утгын өмнөх хасах тэмдэг хэвээр үлдэнэ.", "The minus in front of the absolute value stays.")), ("$0$", "arith"), (n(2 * v), "wrong-operation")],
             ((f"${e[1:]} = {abs(v)}$. Өмнөх хасах тэмдэг хэвээр: ${v}$." if v < 0 else f"$-(-3) = 3$, $|3| = 3$."), (f"${e[1:]} = {abs(v)}$. The minus in front stays: ${v}$." if v < 0 else f"$-(-3) = 3$ and $|3| = 3$.")),
             ("Аль тэмдэг абсолют утгын дотор, аль нь гадна байна вэ?", "Which sign is inside the bars and which is outside?"), [f"Eq({'-Abs(-7)' if v == -7 else '-Abs(5)' if v == -5 else 'Abs(-(-3))'}, {v})"])


@C.kind("reverse", 1, [(0, 14), (3, 10), (-4, 2)])
def _(k, r):
    x = r - k
    st = f"{r} {'-' if k > 0 else '+'} {abs(k)} = " if k else ""
    e = "|x|" + (f" + {k}" if k > 0 else f" - {-k}" if k < 0 else "")
    return P(f"${e} = {r}$ байх бүх бүхэл тоо $x$-ийг бичээрэй.", f"Write every integer $x$ for which ${e} = {r}$.", L((-x, x)),
             [(n(x), "one-only"), (n(-x), "one-only"), (L((-r, r)) if k else L((-x - 1, x + 1)), "arith")],
             (f"$|x| = {st}{x}$. Тэгээс ${x}$ нэгж зайтай хоёр тоо бий: ${-x}$ ба ${x}$.", f"$|x| = {st}{x}$. Two numbers are ${x}$ units from zero: ${-x}$ and ${x}$."),
             ("Тэгээс ижил зайтай хэдэн тоо байдаг вэ?", "How many numbers are at the same distance from zero?"), [f"Eq(Abs({-x}) + ({k}), {r})", f"Eq(Abs({x}) + ({k}), {r})"])


@C.kind("multi-step", 2, [(4, "<"), (6, "\\le"), (9, "<")])
def _(m, s):
    t = m if s == "\\le" else m - 1
    k = 2 * t + 1
    return P(f"$|n| {s} {m}$ байх хэдэн бүхэл тоо $n$ байдаг вэ?", f"How many integers $n$ satisfy $|n| {s} {m}$?", n(k),
             [(n(k - 1), "end-value", ("Тэгийг тоолоогүй байна.", "Zero was not counted.")), (n(t), "one-only", ("Сөрөг тоонууд ба тэгийг тоолоогүй байна.", "The negative numbers and zero were not counted.")), (n(k + 2) if s == "<" else n(k - 2), "end-value"), (n(t + 1), "one-only")],
             (f"${-t}$ тооноос ${t}$ хүртэл: сөрөг ${t}$, эерэг ${t}$, бас тэг. Нийт ${k}$.", f"From ${-t}$ to ${t}$: ${t}$ negative, ${t}$ positive and zero. That makes ${k}$."),
             ("Сөрөг, эерэг тоонууд, тэгийг тус тусад нь тоолоорой.", "Count the negatives, the positives and zero."), [f"Eq({t} - (-{t}) + 1, {k})", f"Abs(-{t}) {'<=' if s != '<' else '<'} {m}", f"Not(Abs({t+1}) {'<=' if s != '<' else '<'} {m})"])


@C.kind("reverse", 2, [(18, 0), (26, 1), (10, 0)])
def _(d, up):
    h = d // 2
    v = h if up else -h
    return P(f"Хоёр эсрэг тоо тоон шулуун дээр хоорондоо ${d}$ нэгж зайтай. {'Их' if up else 'Бага'} тоог нь бичээрэй.", f"Two opposite numbers are ${d}$ units apart on the number line. Write the {'larger' if up else 'smaller'} one.", n(v),
             [(n(-v), "sign-lost", ("Нөгөө тоог нь бичжээ.", "That is the other number.")), (n(2 * v), "arith", ("Хоорондын зай нь тэг хүртэлх зайг хоёр дахин авсантай тэнцүү.", "The distance between them is twice the distance to zero.")), (n(-2 * v), "arith")],
             (f"Тэг нь яг дунд нь: ${d} \\div 2 = {h}$. Тоонууд нь ${-h}$ ба ${h}$.", f"Zero is exactly in the middle: ${d} \\div 2 = {h}$. The numbers are ${-h}$ and ${h}$."),
             ("Тэг хаана байрлах вэ?", "Where is zero?"), [f"Eq({h} - (-{h}), {d})"])


@C.kind("figure", 2, [((6, -4, -8), (-10, 8)), ((8, -6, -2), (-8, 10)), ((4, -10, -6), (-12, 6))])
def _(v, y):
    pts = [(2 + 3 * i, h, "ABC"[i]) for i, h in enumerate(v)]
    i = max(range(3), key=lambda j: abs(v[j]))
    r = sorted((j for j in range(3) if j != i), key=lambda j: -abs(v[j]))
    return P("Нуурын гадарга $0$ м түвшинд байна. $A$, $B$, $C$ цэгийн аль нь гадаргаас хамгийн хол байна вэ? Түвшнийг нь бичээрэй.", "The surface of the lake is at $0$ m. Which of $A$, $B$, $C$ is furthest from the surface? Write its level.", metre(v[i]),
             [(metre(-v[i]), "sign-lost"), (metre(v[r[0]]), "sizes-only", ("Тэг хүртэлх зайг нь жишээрэй.", "Compare the distances from zero.")), (metre(v[r[1]]), "sizes-only", ("Тэг хүртэлх зайг нь жишээрэй.", "Compare the distances from zero."))],
             (f"Гадарга хүртэлх зай: $|{v[0]}| = {abs(v[0])}$, $|{v[1]}| = {abs(v[1])}$, $|{v[2]}| = {abs(v[2])}$ м. Хамгийн хол нь ${'ABC'[i]}$, түвшин нь ${v[i]}$ м.", f"Distances to the surface: $|{v[0]}| = {abs(v[0])}$, $|{v[1]}| = {abs(v[1])}$, $|{v[2]}| = {abs(v[2])}$ m. The furthest is ${'ABC'[i]}$, at ${v[i]}$ m."),
             ("Дээш, доош хамаагүй, зөвхөн зайг хараарай.", "Up or down does not matter, look only at the distance."), [f"Eq(Max({','.join(f'Abs({x})' for x in v)}), Abs({v[i]}))"], fig=levels(pts, y))


@C.kind("find-the-mistake", 2, [(-9, 2), (-15, -6), (-20, 11)])
def _(a, b):
    return P(f"Тэмүүлэн $|{a}| > |{b}|$ тул ${a} > {b}$ гэж бичив. ${a}$ ба ${b}$ хоёрыг зөв жишиж бичээрэй.", f"Temuulen wrote: $|{a}| > |{b}|$, so ${a} > {b}$. Write the correct comparison of ${a}$ and ${b}$.", f"${a} < {b}$",
             [(f"${a} > {b}$", "sizes-only"), (f"${a} = {b}$", "arith"), (f"${-a} < {b}$", "sign-lost")],
             (f"${a}$ нь тэгээс илүү хол боловч зүүн талд байгаа тул бага: ${a} < {b}$.", f"${a}$ is further from zero, but on the left, so it is smaller: ${a} < {b}$."),
             ("Тэгээс хол байх нь их гэсэн үг мөн үү?", "Does being further from zero mean being larger?"), [f"{a} < {b}", f"Abs({a}) > Abs({b})"])


# ---------------------------------------------------------------- D
D = Part("D", 1, ("Нэмэх", "Adding"),
         ("Тэмдэг ижил бол нэмнэ, өөр бол хасна. Том абсолют утгатай тооны тэмдгийг авна.", "Same signs: add. Different signs: subtract and keep the sign of the larger size."),
         ("Бүхэл тоонуудыг нэмэх, дутуу нэмэгдэхүүнийг олох.", "Add integers and find a missing addend."),
         ("Эхлээд хариуны тэмдгийг тогтооно, дараа нь тоог бодно.", "Decide the sign first, then work out the size."))


@D.kind("direct", 1, [(-8, 5), (-6, -7), (9, -14)])
def _(a, b):
    s = a + b
    same = a * b > 0
    hi, lo = max(abs(a), abs(b)), min(abs(a), abs(b))
    return P(f"Бодоорой: ${a} {signed(b)}$.", f"Work out ${a} {signed(b)}$.", n(s),
             [(n(-s), "sign-lost"), (n(-(hi - lo) if same else -(hi + lo)), "subtracted-sizes" if same else "added-sizes"), (n(hi - lo if same else hi + lo), "subtracted-sizes" if same else "added-sizes")],
             ((f"Тэмдэг ижил: ${hi} + {lo} = {hi+lo}$. Хоёулаа сөрөг тул ${s}$." if same else f"Тэмдэг өөр: ${hi} - {lo} = {hi-lo}$. Абсолют утга ихтэй нь сөрөг тул ${s}$."), (f"Same signs: ${hi} + {lo} = {hi+lo}$. Both are negative, so ${s}$." if same else f"Different signs: ${hi} - {lo} = {hi-lo}$. The larger size is negative, so ${s}$.")),
             ("Хоёр тооны тэмдэг ижил үү, өөр үү?", "Are the two signs the same or different?"), [f"Eq({a} + ({b}), {s})"])


@D.kind("figure", 1, [(-6, 6, -5, 2), (-6, 6, 3, -4), (-8, 4, -1, -7)])
def _(lo, hi, a, b):
    d = b - a
    return P("$A$ цэгийн тоон дээр ямар тоо нэмбэл $B$ цэгийн тоо гарах вэ?", "What number must be added to the number at $A$ to give the number at $B$?", n(d),
             [(n(-d), "wrong-direction"), (n(a + b), "wrong-operation", ("Хоёр цэгийн тоог нэмжээ. $A$ цэгээс хэдэн алхам явахыг олно.", "The two numbers were added. Find how far to move from $A$.")), (n(b), "missed-term", ("Энэ нь $B$ цэгийн тоо.", "That is the number at $B$.")), (n(d + 1), "one-step-off")],
             (f"${a}$ тооноос ${b}$ хүртэл {'баруун' if d > 0 else 'зүүн'} тийш ${abs(d)}$ алхам: ${a} {signed(d)} = {b}$.", f"From ${a}$ to ${b}$ is ${abs(d)}$ steps to the {'right' if d > 0 else 'left'}: ${a} {signed(d)} = {b}$."),
             ("Аль зүг рүү, хэдэн алхам явах вэ?", "Which way, and how many steps?"), [f"Eq({a} + ({d}), {b})"], fig=zline(lo, hi, 1, (lo, 0, hi), [("A", a), ("B", b)]))


@D.kind("figure", 1, [(5, 8), (9, 4), (3, 10)])
def _(p, m):
    s = p - m
    fig = tuple({"mode": "groups", "groups": [{"count": p, "color": "#dc2626", "label": ("улаан", "red")[k]}, {"count": m, "color": "#3b82f6", "label": ("цэнхэр", "blue")[k]}]} for k in (0, 1))
    return P("Улаан дөрвөлжин бүр $1$, цэнхэр дөрвөлжин бүр $-1$ гэсэн утгатай. Бүх дөрвөлжингийн утгын нийлбэрийг олоорой.", "Every red counter is worth $1$ and every blue counter $-1$. Find the total of all the counters.", n(s),
             [(n(-s), "sign-lost"), (n(p + m), "added-sizes", ("Цэнхэр дөрвөлжинг $-1$ гэж тооцно.", "A blue counter counts as $-1$.")), (n(-p - m), "added-sizes")],
             (f"Нэг улаан, нэг цэнхэр нийлээд $0$. Хосолсны дараа ${abs(s)}$ {'улаан' if s > 0 else 'цэнхэр'} үлдэнэ: ${p} + (-{m}) = {s}$.", f"A red and a blue make $0$. After pairing, ${abs(s)}$ {'red' if s > 0 else 'blue'} are left: ${p} + (-{m}) = {s}$."),
             ("Улаан, цэнхэр хоёрыг хосолж хасаарай.", "Pair a red with a blue and cancel them."), [f"Eq({p}*1 + {m}*(-1), {s})"], fig=fig)


@D.kind("reverse", 2, [(-6, 3), (4, -9), (-5, -12)])
def _(a, s):
    b = s - a
    return P(f"${a} + \\square = {s}$. Хоосон нүдэнд ямар тоо байх вэ?", f"${a} + \\square = {s}$. What number goes in the box?", n(b),
             [(n(s + a), "wrong-operation", ("Нийлбэрээс мэдэгдэж байгаа нэмэгдэхүүнийг хасна.", "Subtract the known number from the sum.")), (n(-b), "sign-lost"), (n(-(s + a)), "wrong-operation"), (n(b + 1), "one-step-off")],
             (f"${a}$ тооноос ${s}$ хүртэл {'баруун' if b > 0 else 'зүүн'} тийш ${abs(b)}$ алхам. Тиймээс ${b}$.", f"From ${a}$ to ${s}$ is ${abs(b)}$ steps to the {'right' if b > 0 else 'left'}, so ${b}$."),
             ("Тоон шулуун дээр хэдэн алхам явах вэ?", "How many steps is it on the number line?"), [f"Eq({a} + ({b}), {s})"])


@D.kind("multi-step", 2, [((-17, 8, 17, -5),), ((26, -9, -26, -11),), ((-38, 45, -12, -45),)])
def _(v):
    s = sum(v)
    i, j = next((i, j) for i in range(4) for j in range(i + 1, 4) if v[i] + v[j] == 0)
    r = [x for k, x in enumerate(v) if k not in (i, j)]
    return P(f"Хялбар аргаар нэмээрэй: ${total(v)}$.", f"Find an easy way to add ${total(v)}$.", n(s),
             [(n(-s), "sign-lost"), (n(sum(map(abs, v))), "sizes-only"), (n(r[0] - r[1]), "minus-negative", ("Үлдсэн хоёр тооны тэмдгийг дахин хараарай.", "Look again at the signs of the two numbers left.")), (n(s + r[0]), "arith")],
             (f"${v[i]} {signed(v[j])} = 0$. Үлдсэн нь ${r[0]} {signed(r[1])} = {s}$.", f"${v[i]} {signed(v[j])} = 0$. That leaves ${r[0]} {signed(r[1])} = {s}$."),
             ("Эсрэг тоонуудын хосыг хайгаарай.", "Look for a pair of opposites."), [f"Eq({'+'.join(f'({x})' for x in v)}, {s})"])


@D.kind("figure", 3, [(1, -5), (-1, 3), (2, -11)])
def _(k, c):
    m = [[k * x + c for x in r] for r in ((2, 7, 6), (9, 5, 1), (4, 3, 8))]
    s = sum(m[0])
    x = m[1][2]
    t = table([n(v) for v in m[0]], [[n(m[1][0]), n(m[1][1]), "$x$"], [n(m[2][0]), "$\\square$", "$\\square$"]])
    return P(f"Мөр, багана, диагональ бүрийн нийлбэр тэнцүү.{t}$x$-ийг олоорой.", f"Every row, column and diagonal has the same sum.{t}Find $x$.", n(x),
             [(n(s), "missed-term", ("Энэ нь мөрийн нийлбэр.", "That is the sum of a row.")), (n(-x), "sign-lost"), (n(m[1][0] + m[1][1]), "missed-term", ("Энэ нь хоёр тооны нийлбэр. $x$ нэмэхэд мөрийн нийлбэр гарах ёстой.", "That is the sum of two numbers. Adding $x$ must give the row sum.")), (n(x + 1), "arith"), (n(x - 2), "arith")],
             (f"Эхний мөр: ${total(m[0])} = {s}$. Хоёрдугаар мөрийн хоёр тоо: ${total(m[1][:2])} = {m[1][0]+m[1][1]}$. Нийлбэр ${s}$ болохын тулд $x = {x}$.", f"First row: ${total(m[0])} = {s}$. The two numbers in the second row: ${total(m[1][:2])} = {m[1][0]+m[1][1]}$. To make ${s}$, $x = {x}$."),
             ("Эхлээд бүтэн мөрийн нийлбэрийг олоорой.", "Start with the row that is complete."), [f"Eq({m[1][0]} + ({m[1][1]}) + ({x}), {'+'.join(f'({v})' for v in m[0])})", f"Eq({m[0][2]} + ({x}) + ({m[2][2]}), {s})"])


@D.kind("multi-step", 3, [(-5, 8), (-9, 6), (-12, 14)])
def _(a, b):
    s = sum(range(a, b + 1))
    k = min(-a, b)
    r = list(range(k + 1, b + 1)) if b > -a else list(range(-k - 1, a - 1, -1))
    return P(f"${a}$ тооноос ${b}$ хүртэлх бүх бүхэл тооны нийлбэрийг олоорой. Захын хоёр тоог оруулна.", f"Find the sum of all the integers from ${a}$ to ${b}$, both included.", n(s),
             [(n(-s), "sign-lost"), (n(a + b), "missed-term", ("Зөвхөн захын хоёр тоог нэмжээ.", "Only the two end numbers were added.")), (n(sum(abs(x) for x in range(a, b + 1))), "sizes-only"), (n(s - r[-1]), "end-value")],
             (f"${-k}$ тооноос ${k}$ хүртэлх тоонууд хос хосоороо $0$ болно. Үлдсэн нь ${total(r)} = {s}$.", f"The numbers from ${-k}$ to ${k}$ cancel in pairs. That leaves ${total(r)} = {s}$."),
             ("Эсрэг тоонуудыг хосолж хасаарай.", "Pair up the opposites."), [f"Eq(Sum(Symbol('i'), (Symbol('i'), {a}, {b})).doit(), {s})"])


@D.kind("find-the-mistake", 2, [(-7, 3), (6, -10), (-12, 5)])
def _(a, b):
    s = a + b
    w = -(abs(a) + abs(b))
    return P(f"Билгүүн ${a} {signed(b)} = {w}$ гэж бодов. Зөв хариуг бичээрэй.", f"Bilguun wrote ${a} {signed(b)} = {w}$. Write the right answer.", n(s),
             [(n(-s), "sign-lost"), (n(-w), "added-sizes"), (n(w), "added-sizes")],
             (f"Тэмдэг өөр тул хасна: ${max(abs(a), abs(b))} - {min(abs(a), abs(b))} = {abs(s)}$. Абсолют утга ихтэй нь сөрөг тул ${s}$.", f"The signs differ, so subtract: ${max(abs(a), abs(b))} - {min(abs(a), abs(b))} = {abs(s)}$. The larger size is negative, so ${s}$."),
             ("Хоёр тооны тэмдгийг хараарай.", "Look at the two signs."), [f"Eq({a} + ({b}), {s})", f"Ne({w}, {s})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Хасах", "Subtracting"),
         ("Хасахын оронд эсрэг тоог нь нэмнэ.", "Instead of subtracting, add the opposite."),
         ("Бүхэл тоог хасах, хоёр тооны хоорондох зайг олох.", "Subtract integers and find the distance between two of them."),
         ("$a - b = a + (-b)$. Эхний тоо хэвээр үлдэнэ.", "$a - b = a + (-b)$. The first number stays the same."))


@E.kind("stripped-drill", 1, [(5, -3), (-4, 9), (-11, -6)])
def _(a, b):
    ex = lambda x, y: f"${x} {signed(y)}$"
    return P(f"${a} - {br(b)}$ ялгаврыг нийлбэр болгож бичээрэй. Бодох шаардлагагүй.", f"Write ${a} - {br(b)}$ as a sum. Do not work it out.", ex(a, -b),
             [(ex(a, b), "minus-negative", ("Хоёр дахь тооны тэмдгийг солино.", "The sign of the second number has to change.")), (ex(-a, -b), "sign-lost", ("Эхний тоо хэвээр үлдэнэ.", "The first number stays as it is.")), (ex(-a, b), "sign-lost", ("Эхний биш, хоёр дахь тооны тэмдгийг солино.", "Change the second sign, not the first."))],
             (f"${b}$ тооны эсрэг тоо ${-b}$. Тиймээс ${a} {signed(-b)}$.", f"The opposite of ${b}$ is ${-b}$, so ${a} {signed(-b)}$."),
             (f"${b}$ тооны эсрэг тоо юу вэ?", f"What is the opposite of ${b}$?"), [f"Eq({a} - ({b}), {a} + ({-b}))"])


@E.kind("direct", 1, [(3, 11), (-7, -12), (-8, 6)])
def _(a, b):
    s = a - b
    return P(f"Бодоорой: ${a} - {br(b)}$.", f"Work out ${a} - {br(b)}$.", n(s),
             [(n(-s), "order-reversed", ("Хасах дарааллыг сольжээ.", "The subtraction was done the wrong way round.")), (n(a + b), "minus-negative" if b < 0 else "wrong-operation"), (n(-a - b), "sign-lost", ("Эхний тооны тэмдэг хэвээр үлдэнэ.", "The sign of the first number stays the same.")), (n(s - 1), "arith")],
             (f"${a} - {br(b)} = {a} {signed(-b)} = {s}$.",) * 2, ("Хасахын оронд эсрэг тоог нэмээрэй.", "Add the opposite instead."), [f"Eq({a} - ({b}), {s})"])


@E.kind("figure", 1, [(4, 3), (-2, 3), (1, 4)])
def _(a, k):
    bs = [2, 1, 0, -1]
    v = a + k
    tb = table([f"${a} - {br(b)}$" for b in bs], [[n(a - b) for b in bs]])
    return P(f"Хүснэгтийн зүй тогтлыг хараарай.{tb}Энэ зүй тогтлоор ${a} - (-{k})$ хэд болох вэ?", f"Look at the pattern in the table.{tb}Following the pattern, what is ${a} - (-{k})$?", n(v),
             [(n(a - k), "minus-negative"), (n(v - 1), "one-step-off"), (n(-v), "sign-lost"), (n(v + 1), "one-step-off")],
             (f"Хасаж байгаа тоо $1$-ээр багасах бүрд хариу $1$-ээр ихэснэ. ${a} - (-1) = {a+1}$, цааш ${a} - (-{k}) = {v}$.", f"Each time the number taken away drops by $1$, the answer grows by $1$. ${a} - (-1) = {a+1}$, and going on, ${a} - (-{k}) = {v}$."),
             ("Хариу нь алхам бүрд яаж өөрчлөгдөж байна вэ?", "How does the answer change at each step?"), [f"Eq({a} - (-{k}), {v})"])


@E.kind("reverse", 2, [(-4, -3), (6, -8), (-9, 5)])
def _(b, r):
    a = r + b
    return P(f"$\\square - {br(b)} = {r}$. Хоосон нүдэнд ямар тоо байх вэ?", f"$\\square - {br(b)} = {r}$. What number goes in the box?", n(a),
             [(n(r - b), "wrong-operation", ("Хасагчийг хариун дээр нэмнэ.", "Add the number that was taken away to the result.")), (n(-a), "sign-lost"), (n(b - r), "order-reversed"), (n(a + 2), "arith")],
             (f"${r} {signed(b)} = {a}$. Шалгалт: ${a} - {br(b)} = {r}$.", f"${r} {signed(b)} = {a}$. Check: ${a} - {br(b)} = {r}$."),
             ("Хасахын урвуу үйлдэл нь нэмэх.", "Adding undoes subtracting."), [f"Eq({a} - ({b}), {r})"])


@E.kind("figure", 2, [((6, -8), (-10, 8)), ((4, -8), (-10, 6)), ((-2, -10), (-12, 4))])
def _(v, y):
    d = v[0] - v[1]
    return P(f"$A$ цэг $B$ цэгээс хэдэн метр дээр байна вэ?", "How many metres higher is $A$ than $B$?", metre(d),
             [(metre(abs(v[0] + v[1])), "minus-negative"), (metre(-d), "sign-lost", ("Хоорондох зай сөрөг байж болохгүй.", "A distance cannot be negative.")), (metre(d - 2), "one-step-off"), (metre(-v[1]), "missed-term", ("Энэ нь $B$ цэгээс гадарга хүртэлх зай.", "That is the distance from $B$ to the surface."))],
             (f"$A$ нь ${v[0]}$ м, $B$ нь ${v[1]}$ м түвшинд. ${v[0]} - ({v[1]}) = {d}$ м.", f"$A$ is at ${v[0]}$ m and $B$ at ${v[1]}$ m. ${v[0]} - ({v[1]}) = {d}$ m."),
             ("Дээд түвшнээс доод түвшнийг хасаарай.", "Take the lower level from the higher one."), [f"Eq({v[0]} - ({v[1]}), {d})"], fig=levels([(3, v[0], "A"), (7, v[1], "B")], y))


@E.kind("figure", 3, [((-6, 2, -10, 5), (-15, -9, -4, -7)), ((3, -8, -1, 7), (-6, -12, -14, 9)), ((-11, 2, 4, -3), (-2, -16, -5, -10))])
def _(a, b):
    d = [y - x for x, y in zip(a, b)]
    s = sorted(range(4), key=lambda i: d[i])
    assert d[s[0]] < d[s[1]]
    rows = ((("Өчигдөр", "Yesterday"), a), (("Өнөөдөр", "Today"), b))
    i = s[0]
    return P(f"Хоёр өдрийн температур:{ctable(0, *rows)}Температур хамгийн их буурсан хотын өөрчлөлтийг тэмдэгтэй тоогоор бичээрэй.", f"Temperatures on two days:{ctable(1, *rows)}In one city the temperature fell the most. Write its change as a signed number.", deg(d[i]),
             [(deg(-d[i]), "sign-lost", ("Буурсан тул өөрчлөлт сөрөг.", "It fell, so the change is negative.")), (deg(a[i] + b[i]), "minus-negative", *([("Өчигдрийн температурыг нэмэхгүй, хасна.", "Subtract yesterday's temperature, do not add it.")] if a[i] > 0 else [])), (deg(d[s[1]]), "missed-term", ("Дөрвөн хотын өөрчлөлтийг бүгдийг нь бодоорой.", "Work out the change in all four cities.")), (deg(min(b)), "missed-term", ("Энэ нь өнөөдрийн температур, өөрчлөлт биш.", "That is today's temperature, not the change."))],
             ("Өнөөдрийнхөөс өчигдрийнхийг хасна: " + ", ".join(f"${y} - {br(x)} = {y-x}$" for x, y in zip(a, b)) + f". Хамгийн их буурсан нь {CITY[i][0]}, ${d[i]}$.", "Today minus yesterday: " + ", ".join(f"${y} - {br(x)} = {y-x}$" for x, y in zip(a, b)) + f". The largest fall is in {CITY[i][1]}, ${d[i]}$."),
             ("Өөрчлөлт нь шинэ утгаас хуучин утгыг хассантай тэнцүү.", "The change is the new value minus the old one."), [f"Eq(Min({','.join(f'({y}) - ({x})' for x, y in zip(a, b))}), {d[i]})"])


@E.kind("find-the-mistake", 2, [(-6, -4), (-3, -10), (7, -5)])
def _(a, b):
    s, w = a - b, a + b
    return P(f"Анужин ${a} - ({b}) = {a} - {-b} = {w}$ гэж бодов. Алдааг засаж, зөв хариуг бичээрэй.",
             f"Anujin wrote ${a} - ({b}) = {a} - {-b} = {w}$. Correct the mistake and write the right answer.", n(s),
             [(n(w), "minus-negative"), (n(-s), "sign-lost"), (n(-w), "sign-lost", ("Эхний тооны тэмдэг хэвээр үлдэнэ.", "The sign of the first number stays the same."))],
             (f"$-({b})$ нь ${-b}$ болно. Тиймээс ${a} - ({b}) = {a} + {-b} = {s}$.", f"$-({b})$ becomes ${-b}$, so ${a} - ({b}) = {a} + {-b} = {s}$."),
             ("Хаалтын өмнөх хасах тэмдэг юу хийдэг вэ?", "What does the minus in front of the bracket do?"), [f"Eq({a} - ({b}), {s})", f"Ne({s}, {w})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Үржүүлэх ба хуваах", "Multiplying and dividing"),
          ("Тэмдэг ижил бол хариу эерэг, өөр бол сөрөг.", "Same signs give a positive answer, different signs a negative one."),
          ("Бүхэл тоог үржүүлэх, хуваах, дутуу тоог олох.", "Multiply and divide integers and find missing numbers."),
          ("Тэмдгийг эхлээд тогтооно, дараа нь абсолют утгуудыг үржүүлж эсвэл хуваана.", "Settle the sign first, then multiply or divide the sizes."))
SIGN = {1: ("эерэг", "positive"), -1: ("сөрөг", "negative")}


@G_.kind("direct", 1, [(-7, 6), (-8, -5), (4, -12)])
def _(a, b):
    s = a * b
    return P(f"Бодоорой: ${a} {X_} {br(b)}$.", f"Work out ${a} {X_} {br(b)}$.", n(s),
             [(n(-s), "sign-lost"), (n(a + b), "wrong-operation", ("Үржүүлэхийн оронд нэмжээ.", "Added instead of multiplying.")), (n(s + abs(a)), "arith"), (n(-s - abs(a)), "arith")],
             (f"Тэмдэг {'ижил тул эерэг' if s > 0 else 'өөр тул сөрөг'}: ${s}$.", f"The signs are {'the same, so it is positive' if s > 0 else 'different, so it is negative'}: ${s}$."),
             ("Тэмдэг нь ижил үү, өөр үү?", "Are the signs the same or different?"), [f"Eq(({a})*({b}), {s})"])


@G_.kind("direct", 1, [(-54, 9), (-42, -7), (60, -4)])
def _(a, b):
    s = a // b
    return P(f"Бодоорой: ${a} {D_} {br(b)}$.", f"Work out ${a} {D_} {br(b)}$.", n(s),
             [(n(-s), "sign-lost"), (n(a - b), "wrong-operation", ("Хуваахын оронд хасжээ.", "Subtracted instead of dividing.")), (n(s + 1), "arith"), (n(-s - 1), "arith")],
             (f"Тэмдэг {'ижил тул эерэг' if s > 0 else 'өөр тул сөрөг'}: ${s}$. Шалгалт: ${s} {X_} {br(b)} = {a}$.", f"The signs are {'the same, so it is positive' if s > 0 else 'different, so it is negative'}: ${s}$. Check: ${s} {X_} {br(b)} = {a}$."),
             ("Хариуг хуваагчаар үржүүлж шалгаарай.", "Check by multiplying the answer by the divisor."), [f"Eq(({s})*({b}), {a})"])


@G_.kind("reverse", 2, [(f"\\square {X_} (-6) = 42", -7, 7, 36, "({x})*(-6) - 42", f"$42 {D_} (-6) = -7$."), (f"\\square {D_} (-3) = 8", -24, 24, 5, "({x})/(-3) - 8", f"$8 {X_} (-3) = -24$."), (f"-45 {D_} \\square = 9", -5, 5, -36, "-45/({x}) - 9", f"$-45 {D_} 9 = -5$.")])
def _(e, v, w1, w2, ck, why):
    return P(f"${e}$. Хоосон нүдэнд ямар тоо байх вэ?", f"${e}$. What number goes in the box?", n(v),
             [(n(w1), "sign-lost"), (n(w2), "wrong-operation"), (n(v - 1), "arith"), (n(v + 1), "arith")],
             (why, why), ("Урвуу үйлдэл хийгээрэй.", "Use the inverse operation."), [f"Eq({ck.format(x=v)}, 0)"])


@G_.kind("stripped-drill", 1, [((-2, 5, -3, -1),), ((-4, -9, 7, 6),), ((-1, -8, -2, -3, -5),)])
def _(v):
    k = sum(x < 0 for x in v)
    s = (-1)**k
    e = f" {X_} ".join(str(v[0]) if i == 0 else br(x) for i, x in enumerate(v))
    return P(f"${e}$ үржвэр эерэг үү, сөрөг үү? Бодох шаардлагагүй.", f"Is ${e}$ positive or negative? Do not work it out.", SIGN[s],
             [(SIGN[-s], "even-count"), (("тэг", "zero"), "arith", ("Тэгтэй тэнцүү үржигдэхүүн алга.", "No factor is zero.")), (("тодорхойлох боломжгүй", "it cannot be decided"), "even-count")],
             (f"Сөрөг үржигдэхүүн ${k}$ байна. Энэ нь {'тэгш' if s > 0 else 'сондгой'} тоо тул үржвэр {SIGN[s][0]}.", f"There are ${k}$ negative factors, an {'even' if s > 0 else 'odd'} number, so the product is {SIGN[s][1]}."),
             ("Сөрөг үржигдэхүүнийг тоолоорой.", "Count the negative factors."), [f"{'*'.join(f'({x})' for x in v)} {'>' if s > 0 else '<'} 0"])


@G_.kind("figure", 3, [(-3, -6, 4, 5), (7, -2, -9, -4), (-5, 8, -6, -3)])
def _(r1, c1, c2, r2):
    v = r2 * c2
    t = table(["$\\times$", "$\\square$", n(c2)], [[n(r1), n(r1 * c1), "$\\square$"], ["$\\square$", n(r2 * c1), "$A$"]])
    return P(f"Үржүүлэхийн хүснэгтийн зарим тоо дутуу байна.{t}$A$ нүдний тоог олоорой.", f"Some numbers are missing from this multiplication table.{t}Find the number in cell $A$.", n(v),
             [(n(-v), "sign-lost"), (n(r1 * c2), "missed-term", ("Энэ нь дээд мөрийн тоо.", "That is the number in the row above.")), (n(r2), "missed-term", ("Энэ нь мөрийн толгойн тоо. Одоо баганынхаар нь үржүүлнэ.", "That is the number at the head of the row. Now multiply by the column.")), (n(v + c2), "arith")],
             (f"Дундах баганын толгой: ${r1*c1} {D_} {br(r1)} = {c1}$. Доод мөрийн толгой: ${r2*c1} {D_} {br(c1)} = {r2}$. $A = {r2} {X_} {br(c2)} = {v}$.", f"Head of the middle column: ${r1*c1} {D_} {br(r1)} = {c1}$. Head of the bottom row: ${r2*c1} {D_} {br(c1)} = {r2}$. $A = {r2} {X_} {br(c2)} = {v}$."),
             ("Эхлээд дундах баганын толгойн тоог олоорой.", "First find the number at the head of the middle column."), [f"Eq({r1*c1}/({r1}), {c1})", f"Eq({r2*c1}/({c1}), {r2})", f"Eq(({r2})*({c2}), {v})"])


@G_.kind("open", 3, [(6, -2), (-4, -5), (-7, 4)])
def _(a, b):
    s, p = a + b, a * b
    return P(f"Хоёр бүхэл тооны нийлбэр ${s}$, үржвэр ${p}$. Тэр хоёр тоог олоорой.", f"Two integers have the sum ${s}$ and the product ${p}$. Find them.", L((min(a, b), max(a, b))),
             [(L((-max(a, b), -min(a, b))), "sign-lost", (f"Нийлбэр нь ${-s}$ болно.", f"Their sum is ${-s}$.")), (L((-abs(a), abs(b))) if p > 0 else L((min(abs(a), abs(b)), max(abs(a), abs(b)))), "sign-lost", (f"Үржвэр нь ${-p}$ болно.", f"Their product is ${-p}$.")), (L((1, p)), "missed-term", ("Үржвэр нь таарсан ч нийлбэр нь таарахгүй.", "The product fits but the sum does not.")), (n(a), "one-only")],
             (f"${a} {X_} {br(b)} = {p}$, ${a} {signed(b)} = {s}$.", f"${a} {X_} {br(b)} = {p}$ and ${a} {signed(b)} = {s}$."),
             (f"Үржвэр {'эерэг' if p > 0 else 'сөрөг'} тул хоёр тооны тэмдэг {'ижил' if p > 0 else 'өөр'}.", f"The product is {'positive' if p > 0 else 'negative'}, so the signs are {'the same' if p > 0 else 'different'}."), [f"Eq(({a})*({b}), {p})", f"Eq({a} + ({b}), {s})"])


@G_.kind("reverse", 2, [(-2, -3), (5, -2), (-3, 4)])
def _(a, k):
    s = [a * k**i for i in range(4)]
    return P(f"Дарааллын тоо бүрийг нэг ижил тоогоор үржүүлэхэд дараагийн тоо нь гарна: ${s[0]},\\ {s[1]},\\ {s[2]},\\ \\square$. Хоосон нүдний тоог олоорой.", f"Each number in the pattern is the one before it multiplied by the same number: ${s[0]},\\ {s[1]},\\ {s[2]},\\ \\square$. Find the missing number.", n(s[3]),
             [(n(-s[3]), "sign-lost"), (n(s[2] + s[1] - s[0]), "wrong-operation", ("Нэмэхгүй, үржүүлнэ.", "Multiply, do not add.")), (n(k), "missed-term", ("Энэ нь үржүүлэгч.", "That is the multiplier.")), (n(s[3] + s[0]), "arith")],
             (f"Үржүүлэгч: ${s[1]} {D_} {br(s[0])} = {k}$. ${s[2]} {X_} {br(k)} = {s[3]}$.", f"The multiplier is ${s[1]} {D_} {br(s[0])} = {k}$. ${s[2]} {X_} {br(k)} = {s[3]}$."),
             ("Хоёр дахь тоог эхнийхэд нь хуваагаарай.", "Divide the second number by the first."), [f"Eq({s[2]}/({s[1]})*({s[2]}), {s[3]})", f"Eq({s[1]}/({s[0]}), {k})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Өгүүлбэртэй бодлого", "Word problems"),
         ("Өсөлт, бууралтыг тэмдэгтэй тоогоор бичиж бодно. Хариуг нэгжтэй нь бичнэ.", "Write rises and falls as signed numbers. Answer with units."),
         ("Температур, гүн, мөнгө, онооны бодлогыг бүхэл тоогоор бодох.", "Solve problems about temperature, depth, money and points with integers."),
         ("Буурах, доошлох, алдахыг сөрөг тоогоор бичнэ.", "Falls, descents and losses are negative."))


@G.kind("modelling", 1, [(-8, 11, -9), (-15, 7, -4), (3, -10, 5)])
def _(a, b, c):
    s = a + b + c
    w = lambda d: ("дулаар", "хүйтэр")[d < 0]
    e = lambda d: ("rose", "fell")[d < 0]
    return P(f"Өглөө ${a}^\\circ$ байв. Үд гэхэд ${abs(b)}^\\circ$-аар {w(b)}ч, орой нь ${abs(c)}^\\circ$-аар {w(c)}лээ. Орой хэдэн градус болсон бэ?", f"It was ${a}^\\circ$ in the morning. By noon it {e(b)} by ${abs(b)}^\\circ$ and by evening it {e(c)} by ${abs(c)}^\\circ$. What was the temperature in the evening?", deg(s),
             [(deg(a + b - c), "sign-lost", ("Орой хүйтэрсэн тул сүүлийн өөрчлөлтийг хасна.", "It got colder by evening, so subtract the last change.") if c < 0 else ("Орой дулаарсан тул сүүлийн өөрчлөлтийг нэмнэ.", "It got warmer by evening, so add the last change.")), (deg(a + b), "missed-term", ("Энэ нь үдийн температур.", "That is the noon temperature.")), (deg(-s), "sign-lost"), (deg(a - b + c), "sign-lost")],
             (f"${a} {signed(b)} {signed(c)} = {s}$ градус.", f"${a} {signed(b)} {signed(c)} = {s}$ degrees."),
             ("Дулаарахыг нэмнэ, хүйтрэхийг хасна.", "Add when it gets warmer, subtract when it gets colder."), [f"Eq({a} + ({b}) + ({c}), {s})"])


@G.kind("modelling", 2, [(-5, 6, 4, 9), (-12, 5, 3, 7), (-2, 8, 6, 15)])
def _(a, t, r, up):
    s = a - t * r + up
    return P(f"Шумбагч онгоц ${a}$ м түвшинд байв. ${t}$ минутын турш минут бүр ${r}$ м доошилж, дараа нь ${up}$ м дээшлэв. Одоо ямар түвшинд байна вэ?", f"A submarine was at ${a}$ m. For ${t}$ minutes it went down ${r}$ m every minute, then it rose ${up}$ m. At what level is it now?", metre(s),
             [(metre(a + t * r + up), "sign-lost", ("Доошлохыг хасна.", "Going down is subtracted.")), (metre(a - t * r), "missed-term", ("Дээшилснийг тооцоогүй байна.", "The rise was left out.")), (metre(a - r + up), "missed-term", (f"Доошлох хөдөлгөөн ${t}$ минут үргэлжилсэн.", f"The descent lasted ${t}$ minutes.")), (metre(a - t * r - up), "sign-lost")],
             (f"${t} {X_} (-{r}) = {-t*r}$. ${a} + ({-t*r}) + {up} = {s}$ м.", f"${t} {X_} (-{r}) = {-t*r}$. ${a} + ({-t*r}) + {up} = {s}$ m."),
             ("Эхлээд нийт хэдэн метр доошилсныг олоорой.", "First find how far it went down in all."), [f"Eq({a} - {t}*{r} + {up}, {s})"])


KID = [("Номин", "Nomin"), ("Сүхээ", "Sukhee")]


@G.kind("figure", 2, [((8, 5, 2), (7, 1, 7), 5, -2), ((6, 4, 5), (9, 3, 3), 4, -1), ((10, 5, 0), (9, 2, 4), 3, -2)])
def _(p, q, good, bad):
    u, v = p[0] * good + p[1] * bad, q[0] * good + q[1] * bad
    d = v - u
    assert d > 0
    tb = lambda k: table([("Сурагч", "Student")[k], ("Зөв", "Right")[k], ("Буруу", "Wrong")[k], ("Хоосон", "Blank")[k]], [[KID[0][k], *map(n, p)], [KID[1][k], *map(n, q)]])
    return P(f"Тэмцээнд зөв хариулт ${good}$, буруу хариулт ${bad}$, хоосон нь $0$ оноо.{tb(0)}Сүхээ Номиноос хэдэн оноогоор илүү авсан бэ?", f"In a contest a right answer scores ${good}$, a wrong one ${bad}$ and a blank $0$.{tb(1)}By how many points does Sukhee beat Nomin?", n(d),
             [(n(-d), "order-reversed"), (n(abs(q[0] - p[0]) * good) if abs(q[0] - p[0]) * good != d else None, "missed-term", ("Буруу хариултын оноог тооцоогүй байна.", "The wrong answers were left out.")), (n(v), "missed-term", ("Энэ нь Сүхээгийн оноо.", "That is Sukhee's score.")), (n(u), "missed-term", ("Энэ нь Номины оноо.", "That is Nomin's score."))],
             (f"Номин: ${p[0]} {X_} {good} + {p[1]} {X_} ({bad}) = {u}$. Сүхээ: ${q[0]} {X_} {good} + {q[1]} {X_} ({bad}) = {v}$. Ялгавар нь ${d}$.", f"Nomin: ${p[0]} {X_} {good} + {p[1]} {X_} ({bad}) = {u}$. Sukhee: ${q[0]} {X_} {good} + {q[1]} {X_} ({bad}) = {v}$. The difference is ${d}$."),
             ("Сурагч бүрийн оноог тусад нь олоорой.", "Find each student's score separately."), [f"Eq(({q[0]}*{good} + {q[1]}*({bad})) - ({p[0]}*{good} + {p[1]}*({bad})), {d})", f"Eq({sum(p)}, {sum(q)})"])


@G.kind("reverse", 2, [(-4, -11), (-13, -6), (2, 9)])
def _(now, d):
    s = now - d
    return P(f"Температур ${abs(d)}^\\circ$-аар {'буурч' if d < 0 else 'нэмэгдэж'}, ${now}^\\circ$ болжээ. Анх хэдэн градус байсан бэ?", f"The temperature {'fell' if d < 0 else 'rose'} by ${abs(d)}^\\circ$ to ${now}^\\circ$. What was it at first?", deg(s),
             [(deg(now + d), "wrong-direction", ("Өөрчлөлтийг буцааж тооцно.", "Undo the change instead of repeating it.")), (deg(-s), "sign-lost"), (deg(d), "missed-term", ("Энэ нь өөрчлөлт.", "That is the change.")), (deg(-now - d), "sign-lost")],
             (f"{'Буурахын' if d < 0 else 'Нэмэгдэхийн'} өмнөх утга: ${now} {'+' if d < 0 else '-'} {abs(d)} = {s}$ градус.", f"Before the {'fall' if d < 0 else 'rise'}: ${now} {'+' if d < 0 else '-'} {abs(d)} = {s}$ degrees."),
             ("Буцааж бодоорой.", "Work backwards."), [f"Eq({s} + ({d}), {now})"])


@G.kind("figure", 2, [((-6, -8, -3, 2, 4, -1, -4), 4, 5), ((3, 1, -5, -4, 0, 2, -2), 1, 2), ((-2, 2, 5, 4, -3, -5, -8), 3, 4)])
def _(v, i, j):
    f = [a - b for a, b in zip(v, v[1:])]
    d = v[i] - v[j]
    assert d == max(f) and f.count(d) == 1
    p = [(2 * k, x) for k, x in enumerate(v)]
    fig = tuple(plane(x=(0, 12), y=(-10 if min(v) < -6 else -6, 6), paths=[p], points=p, data=True, xStep=2, yStep=1, xLabel=x, yLabel=y) for x, y in (("Цаг", "Температур, °C"), ("Hours", "Temperature, °C")))
    second = sorted(f)[-2]
    return P("График температурыг $2$ цаг тутамд үзүүлнэ. $2$ цагийн дотор хамгийн ихдээ хэдэн градусаар буурсан бэ?", "The graph shows the temperature every $2$ hours. What is the largest fall within $2$ hours, in degrees?", deg(d),
             [(deg(abs(v[i] + v[j])), "minus-negative"), (deg(max(v) - min(v)), "missed-term", ("Энэ нь хамгийн дулаан, хамгийн хүйтэн хоёрын зөрөө.", "That is the gap between the warmest and the coldest.")), (deg(second), "missed-term", ("Үүнээс огцом буурсан хэсэг бий.", "There is a steeper fall.")), (deg(d + 1), "one-step-off")],
             (f"${2*i}$ цагт ${v[i]}^\\circ$, ${2*j}$ цагт ${v[j]}^\\circ$ байв: ${v[i]} - {br(v[j])} = {d}$.", f"It was ${v[i]}^\\circ$ at hour ${2*i}$ and ${v[j]}^\\circ$ at hour ${2*j}$: ${v[i]} - {br(v[j])} = {d}$."),
             ("Хамгийн огцом доошилсон хэсгийг хайгаарай.", "Look for the steepest way down."), [f"Eq(Max({','.join(f'({a}) - ({b})' for a, b in zip(v, v[1:]))}), {d})"], fig=fig)


@G.kind("modelling", 2, [(-3, -27, 6), (8, -20, 7), (-30, -6, 8)])
def _(a, b, t):
    r = (b - a) // t
    assert r * t == b - a
    return P(f"Температур ${t}$ цагийн турш жигд өөрчлөгдөж ${a}^\\circ$-аас ${b}^\\circ$ болов. Нэг цагт хэдэн градусаар өөрчлөгдсөн бэ? Тэмдэгтэй тоогоор бичээрэй.", f"Over ${t}$ hours the temperature changed steadily from ${a}^\\circ$ to ${b}^\\circ$. By how many degrees did it change each hour? Write a signed number.", deg(r),
             [(deg(-r), "sign-lost"), (deg(b - a), "missed-term", ("Энэ нь нийт өөрчлөлт. Цагийн тоонд хуваана.", "That is the whole change. Divide it by the hours.")), (deg(r - 1), "arith"), (deg(a - b), "order-reversed")],
             (f"Нийт өөрчлөлт: ${b} - {br(a)} = {b-a}$. Нэг цагт ${b-a} {D_} {t} = {r}$.", f"The whole change is ${b} - {br(a)} = {b-a}$. Each hour: ${b-a} {D_} {t} = {r}$."),
             ("Эхлээд нийт өөрчлөлтийг олоорой.", "Find the whole change first."), [f"Eq({a} + {t}*({r}), {b})"])


@G.kind("figure", 3, [((25, -18, None, 32), -15), ((-20, 14, -9, None), 23), ((None, -35, 28, 12), 17)])
def _(v, x):
    i = v.index(None)
    know = [a for a in v if a is not None]
    t = sum(know) + x
    m = lambda a: (f"${a}$ мянган төгрөг", f"${a}$ thousand tugriks")
    tb = lambda k: table([("Долоо хоног", "Week")[k], "$1$", "$2$", "$3$", "$4$"], [[("Ашиг", "Profit")[k], *["$\\square$" if a is None else n(a) for a in v]]])
    return P(f"Мухлагийн ашгийг мянган төгрөгөөр бичжээ. Сөрөг тоо нь алдагдал.{tb(0)}Дөрвөн долоо хоногийн нийт ашиг ${t}$ мянган төгрөг. ${i+1}$ {'дугаар' if i == 2 else 'дүгээр'} долоо хоногийн ашгийг мянган төгрөгөөр олоорой.", f"A kiosk's profit is given in thousands of tugriks. A negative number is a loss.{tb(1)}The total for the four weeks is ${t}$ thousand tugriks. Find the profit in week ${i+1}$, in thousands of tugriks.", m(x),
             [(m(sum(know)), "missed-term", ("Энэ нь бусад гурван долоо хоногийн нийлбэр.", "That is the sum of the other three weeks.")), (m(-x), "sign-lost"), (m(t + sum(know)), "wrong-operation"), (m(t - sum(map(abs, know))), "sizes-only")],
             (f"Мэдэгдэж байгаа гурвынх: ${total(know)} = {sum(know)}$. ${t} - {br(sum(know))} = {x}$ мянган төгрөг.", f"The three known weeks: ${total(know)} = {sum(know)}$. ${t} - {br(sum(know))} = {x}$ thousand tugriks."),
             ("Эхлээд мэдэгдэж байгаа гурван тоог нэмээрэй.", "Add the three known numbers first."), [f"Eq({'+'.join(f'({a})' for a in know)} + ({x}), {t})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог үйлдэл", "Mixed operations"),
         ("Хаалт, дараа нь үржүүлэх ба хуваах, эцэст нь нэмэх ба хасах.", "Brackets first, then multiply and divide, then add and subtract."),
         ("Хэд хэдэн үйлдлийг зөв дарааллаар хийж, буцааж бодох.", "Carry out several operations in order, and work backwards."),
         ("Алхам бүрийн хариуг тэмдэгтэй нь бичиж явна.", "Write the result of each step with its sign."))


@H.kind("reverse", 1, [(-12, 4, 0), (-12, 4, 3), (-15, -5, 1)])
def _(a, b, i):
    ops = [("нэмэх", "add", a + b), ("хасах", "subtract", a - b), ("үржүүлэх", "multiply", a * b), ("хуваах", "divide", a // b)]
    g = ops[i]
    return P(f"${a}\\ \\square\\ {{{br(b)}}} = {g[2]}$. Хоосон нүдэнд нэмэх, хасах, үржүүлэх, хуваахын аль үйлдэл байх вэ?", f"${a}\\ \\square\\ {{{br(b)}}} = {g[2]}$. Which operation goes in the box: add, subtract, multiply or divide?", (g[0], g[1]),
             [((o[0], o[1]), "wrong-operation", (f"Энэ үйлдлээр ${o[2]}$ гарна.", f"That gives ${o[2]}$.")) for j, o in enumerate(ops) if j != i],
             (f"Дөрвөн үйлдлийг шалгавал: {', '.join(f'{o[0]} ${o[2]}$' for o in ops)}.", f"Trying all four: {', '.join(f'{o[1]} ${o[2]}$' for o in ops)}."),
             ("Дөрвөн үйлдлийг ээлжлэн шалгаарай.", "Try the four operations in turn."), [f"Eq({a} {'+-*/'[i]} ({b}), {g[2]})"] + [f"Ne({o[2]}, {g[2]})" for j, o in enumerate(ops) if j != i])


@H.kind("multi-step", 2, [(-4, 3, -5), (10, -2, 7), (-6, -4, -3)])
def _(a, b, c):
    s = a + b * c
    return P(f"Бодоорой: ${a} {signed(b)} {X_} {br(c)}$.", f"Work out ${a} {signed(b)} {X_} {br(c)}$.", n(s),
             [(n((a + b) * c), "order-of-operations"), (n(a - b * c), "sign-lost", ("Үржвэрийн тэмдгийг дахин шалгаарай.", "Check the sign of the product again.")), (n(-s), "sign-lost"), (n(s + 2), "arith")],
             (f"${b} {X_} {br(c)} = {b*c}$. ${a} {signed(b*c)} = {s}$.",) * 2, ("Эхлээд үржүүлээрэй.", "Multiply first."), [f"Eq({a} + ({b})*({c}), {s})"])


@H.kind("figure", 2, [((-5, 0, 4), -2, 3, -7), ((-3, 2, 6), -4, -1, -5), ((-6, 1, 3), 3, -8, -2)])
def _(xs, k, c, z):
    f = lambda x: k * x + c
    rm = f"$x$-ийг ${br(k)}$ тоогоор үржүүлээд {W(abs(c), 'acc')} {'нэмнэ' if c > 0 else 'хасна'}"
    re_ = f"$x$ is multiplied by ${br(k)}$, then ${abs(c)}$ is {'added' if c > 0 else 'subtracted'}"
    t = table(["$x$", *map(n, xs), n(z)], [["$y$", *[n(f(x)) for x in xs], "$\\square$"]])
    v = f(z)
    return P(f"Дүрэм: {rm.replace(f'${br(k)}$', f'${k}$')}.{t}Хоосон нүдний тоог олоорой.", f"The rule: {re_.replace(f'${br(k)}$', f'${k}$')}.{t}Find the missing number.", n(v),
             [(n(k * z), "missed-term", ("Хоёр дахь алхам дутуу байна.", "The second step is missing.")), (n(-k * z + c), "sign-lost", ("Үржвэрийн тэмдгийг дахин шалгаарай.", "Check the sign of the product again.")), (n(k * (z + c)), "order-of-operations"), (n(k * z - c), "sign-lost")],
             (f"${z} {X_} {br(k)} = {k*z}$, ${k*z} {'+' if c > 0 else '-'} {abs(c)} = {v}$.",) * 2, ("Дүрмийг бичсэн дарааллаар нь хийгээрэй.", "Follow the rule in the order it is written."), [f"Eq(({k})*({z}) + ({c}), {v})", f"Eq(({k})*({xs[0]}) + ({c}), {f(xs[0])})"])


@H.kind("reverse", 3, [(-3, 5, 23), (4, -6, -26), (-5, -2, -17)])
def _(k, c, r):
    x = (r - c) // k
    assert x * k + c == r
    a = "нэмэхэд" if c > 0 else "хасахад"
    return P(f"Нэг тоог ${k}$ тоогоор үржүүлээд {W(abs(c), 'acc')} {a} ${r}$ гарав. Анхны тоог олоорой.", f"A number was multiplied by ${k}$, then ${abs(c)}$ was {'added' if c > 0 else 'subtracted'}, giving ${r}$. Find the number.", n(x),
             [(n(-x), "sign-lost"), (n(r * k + c), "order-reversed", ("Урагш биш, буцааж бодно.", "Work backwards, not forwards.")), (n(r - c), "missed-term", ("Үржүүлснийг буцаах үлджээ.", "The multiplication still has to be undone.")), (n(x + 1), "arith")],
             (f"Буцаана: ${r} {'-' if c > 0 else '+'} {abs(c)} = {r-c}$, ${r-c} {D_} {br(k)} = {x}$.", f"Work backwards: ${r} {'-' if c > 0 else '+'} {abs(c)} = {r-c}$, then ${r-c} {D_} {br(k)} = {x}$."),
             ("Сүүлийн үйлдлээс эхэлж буцаагаарай.", "Undo the last step first."), [f"Eq(({k})*({x}) + ({c}), {r})"])


@H.kind("open", 3, [(-2, 5, 8, 0), (-3, 4, -6, 1), (-20, 4, -9, 2)])
def _(a, b, c, m):
    if m == 0:
        e, good, v, pl, chk = f"{a} {X_} {b} - {c}", f"{a} {X_} ({b} - {c})", a * (b - c), a * b - c, f"({a})*({b} - {c})"
        bad = [f"({a} {X_} {b}) - {c}", f"({a}) {X_} {b} - {c}"]
        first = ("хасахыг", "the subtraction")
    elif m == 1:
        e, good, v, pl, chk = f"{a} + {b} {X_} ({c})", f"({a} + {b}) {X_} ({c})", (a + b) * c, a + b * c, f"({a} + {b})*({c})"
        bad = [f"{a} + ({b} {X_} ({c}))", f"({a}) + {b} {X_} ({c})"]
        first = ("нэмэхийг", "the addition")
    else:
        e, good, v, pl, chk = f"{a} {D_} {b} + ({c})", f"{a} {D_} ({b} + ({c}))", a // (b + c), a // b + c, f"({a})/({b} + ({c}))"
        bad = [f"({a} {D_} {b}) + ({c})", f"({a}) {D_} {b} + ({c})"]
        first = ("нэмэхийг", "the addition")
    same = (f"Хаалтгүй үеийнхтэй адил ${pl}$ гарна.", f"This gives ${pl}$, the same as without the brackets.")
    return P(f"${e} = {v}$ тэнцэтгэл үнэн болохоор нэг хос хаалт нэмж бичээрэй.", f"Add one pair of brackets so that ${e} = {v}$ is true.", f"${good} = {v}$",
             [(f"${bad[0]} = {v}$", "order-of-operations", same), (f"${bad[1]} = {v}$", "order-of-operations", same), (f"$({e}) = {v}$", "order-of-operations", same)],
             (f"Хаалтгүй бол ${pl}$ гарна. {first[0].capitalize()} түрүүлж хийвэл ${good} = {v}$.", f"Without the brackets it gives ${pl}$. With {first[1]} first, ${good} = {v}$."),
             (f"{first[0].capitalize()} түрүүлж хийвэл юу гарах вэ?", f"What happens if {first[1]} is done first?"), [f"Eq({chk}, {v})", f"Ne({pl}, {v})"])


@H.kind("figure", 3, [(-7, 5, -5, 3), (-9, 3, -8, -2), (-6, 6, -5, -1)])
def _(lo, hi, a, b):
    m = (a + b) // 2
    assert 2 * m == a + b
    return P("$A$ ба $B$ цэгийн яг дунд орших цэгт ямар тоо харгалзах вэ?", "What number is exactly halfway between $A$ and $B$?", n(m),
             [(n(-m), "sign-lost"), (n((b - a) // 2), "from-zero", ("Энэ нь хагас зай. Түүнийг $A$ цэгээс тоолно.", "That is half the distance. Count it from $A$.")), (n(a + b), "missed-term", ("Хоёрт хуваах үлджээ.", "It still has to be divided by two.")), (n(m + 1), "one-step-off"), (n(b - a), "wrong-operation")],
             (f"Хоорондын зай ${b} - ({a}) = {b-a}$, хагас нь ${(b-a)//2}$. ${a} + {(b-a)//2} = {m}$.", f"The distance is ${b} - ({a}) = {b-a}$ and half of it is ${(b-a)//2}$. ${a} + {(b-a)//2} = {m}$."),
             ("Хоёр цэгийн хооронд хэдэн алхам байна вэ?", "How many steps are there between the two points?"), [f"Eq({m} - ({a}), {b} - ({m}))"], fig=zline(lo, hi, 1, (0,), [("A", a), ("B", b)]))


@H.kind("find-the-mistake", 3, [((f"-2 {X_} (-5) + (-16) {D_} 4", f"10 + (-16) {D_} 4", "10 + (-4)", "14"), 3, 6, "10 + (-4) = 6", "$10$ дээр $-4$-ийг нэмбэл багасна", "Adding $-4$ to $10$ makes it smaller", "(-2)*(-5) + (-16)/4", 6),
                                 ((f"8 - (-3) {X_} (-4)", f"11 {X_} (-4)", "-44", None), 1, -4, "8 - 12 = -4", "Хасахаас өмнө үржүүлэх ёстой", "The multiplication comes before the subtraction", "8 - (-3)*(-4)", -4),
                                 ((f"(-9 - 3) {D_} (-2)", f"(-12) {D_} (-2)", "-6", None), 2, 6, f"(-12) {D_} (-2) = 6", "Тэмдэг ижил тул ногдвор эерэг", "The signs are the same, so the quotient is positive", "(-9 - 3)/(-2)", 6)])
def _(ls, bad, v, fix, wm, we, ck, val):
    ls = [x for x in ls if x]
    t = table([f"${i}$" for i in range(1, len(ls))], [[f"$= {x}$" for x in ls[1:]]])
    k = len(ls) - 1
    st = lambda i: (f"${i}$ дэх алхам", f"step ${i}$")
    return P(f"Марал ${ls[0]}$ илэрхийллийг алхам алхмаар бодов.{t}Анх аль алхам дээр алдсан бэ? Дугаарыг нь бичээрэй.", f"Maral worked out ${ls[0]}$ step by step.{t}At which step did the first mistake happen? Write its number.", n(bad),
             [(n(i), "arith", ("Энэ алхмыг өмнөхтэй нь жишиж дахин шалгаарай.", "Check this step again against the one before it.")) for i in range(1, k + 1) if i != bad] + [(("алдаа байхгүй", "there is no mistake"), "arith", ("Эцсийн хариу буруу байна.", "The final answer is wrong."))] + ([(n(3), "arith", ("Ийм алхам байхгүй.", "There is no such step."))] if k < 3 else []),
             (f"{wm}. Зөв нь ${fix}$.", f"{we}. It should be ${fix}$."), ("Алхам бүрийг өмнөхөөс нь дахин бодоорой.", "Redo each step from the one before."), [f"Eq({ck}, {val})", f"Ne({ls[-1]}, {val})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхамтай, арга олж бодох бодлого.", "Stretch problems that need a plan and several steps."),
         ("Бүхэл тооны бүх үйлдлийг хамтад нь ашиглах.", "Use every operation on integers together."),
         ("Хос, зүй тогтол хайж, тэмдгийг эхлээд тогтооно.", "Look for pairs and patterns, and settle the sign first."))


@X.kind("multi-step", 4, [(20,), (31,), (50,)])
def _(m):
    s = -m // 2 if m % 2 == 0 else (m + 1) // 2
    last = f"{'-' if m % 2 == 0 else '+'} {m}"
    p = m // 2
    return P(f"$1 - 2 + 3 - 4 + \\ldots {last}$ илэрхийллийн утгыг олоорой.", f"Find the value of $1 - 2 + 3 - 4 + \\ldots {last}$.", n(s),
             [(n(-s), "sign-lost"), (n(-m if m % 2 == 0 else -p), "missed-term", ("Хос бүр хоёр тооноос бүрдэнэ.", "Each pair uses two numbers.") if m % 2 == 0 else ("Сүүлийн тоо хосгүй үлдсэнийг тооцоогүй байна.", "The last number has no pair and was left out.")), (n(m * (m + 1) // 2), "sizes-only"), (n(s + 1), "one-step-off")],
             (f"$1 - 2 = -1$, $3 - 4 = -1$ гэх мэт ${p}$ хос бий: ${p} {X_} (-1) = {-p}$." + (f" Сүүлийн ${m}$ хосгүй: ${-p} + {m} = {s}$." if m % 2 else ""), f"$1 - 2 = -1$, $3 - 4 = -1$ and so on, which makes ${p}$ pairs: ${p} {X_} (-1) = {-p}$." + (f" The last ${m}$ has no pair: ${-p} + {m} = {s}$." if m % 2 else "")),
             ("Тоонуудыг хоёр хоёроор нь бүлэглээрэй.", "Group the numbers in twos."), [f"Eq(Sum((-1)**(Symbol('i')+1)*Symbol('i'), (Symbol('i'), 1, {m})).doit(), {s})"])


@X.kind("compare", 4, [((-6, -4, -1, 2, 5),), ((-7, -3, 2, 4, 6),), ((-8, -5, 1, 3, 4),)])
def _(v):
    from itertools import combinations
    c = {t: t[0] * t[1] * t[2] for t in combinations(v, 3)}
    b = max(c, key=c.get)
    return P(f"{L(v)} тооноос гурвыг нь авч үржүүлнэ. Гарч болох хамгийн их үржвэрийг олоорой.", f"Take three of the numbers {L(v)} and multiply them. What is the largest product you can get?", n(c[b]),
             [(n(v[2] * v[3] * v[4]), "sizes-only", ("Хоёр сөрөг тооны үржвэр эерэг болохыг ашиглаарай.", "Use the fact that two negatives give a positive product.")), (n(v[0] * v[1] * v[2]) if v[0] * v[1] * v[2] != c[b] else None, "even-count", *([("Эерэг тоонуудаас хамгийн ихийг нь аваарай.", "Take the largest of the positive numbers.")] if v[0] * v[1] * v[2] > 0 else [])), (n(-c[b]), "sign-lost"), (n(v[0] * v[1]), "missed-term"), (n(v[0] * v[3] * v[4]), "even-count")],
             (f"Хоёр сөрөг, нэг эерэг тоог авна: ${b[0]} {X_} ({b[1]}) {X_} {b[2]} = {c[b]}$.", f"Take two negatives and one positive: ${b[0]} {X_} ({b[1]}) {X_} {b[2]} = {c[b]}$."),
             ("Сөрөг тоо хэдийг авбал үржвэр эерэг гарах вэ?", "How many negatives give a positive product?"), [f"Eq(Max({','.join(map(str, c.values()))}), ({b[0]})*({b[1]})*({b[2]}))"])


@X.kind("reverse", 5, [(20, 5, -2, 14), (15, 4, -1, 9), (25, 3, -2, 19)])
def _(m, g, b, r):
    s = r * g + (m - r) * b
    w = m - r
    return P(f"Тэмцээнд ${m}$ асуулт байв. Зөв хариулт ${g}$, буруу хариулт ${b}$ оноо. Батаа бүгдэд нь хариулж ${s}$ оноо авчээ. Хэдэн асуултад зөв хариулсан бэ?", f"A contest had ${m}$ questions. A right answer scored ${g}$ and a wrong one ${b}$. Bataa answered them all and scored ${s}$. How many answers were right?", n(r),
             [(n(w), "missed-term", ("Энэ нь буруу хариултын тоо.", "That is the number of wrong answers.")), (n(s // g), "missed-term", ("Буруу хариултын хасагдсан оноог тооцоогүй байна.", "The points lost for wrong answers were left out.")), (n(r + 1), "one-step-off"), (n(r - 1), "one-step-off")],
             (f"Бүгд зөв бол ${m} {X_} {g} = {m*g}$. Буруу хариулт бүр ${g} - ({b}) = {g-b}$ оноо бууруулна: $({m*g} - {s}) {D_} {g-b} = {w}$ буруу, ${m} - {w} = {r}$ зөв.", f"All right would give ${m} {X_} {g} = {m*g}$. Each wrong answer costs ${g} - ({b}) = {g-b}$ points: $({m*g} - {s}) {D_} {g-b} = {w}$ wrong, so ${m} - {w} = {r}$ right."),
             ("Бүгдэд нь зөв хариулсан бол хэдэн оноо авах байсан бэ?", "How many points would all right answers have given?"), [f"Eq({r}*{g} + ({m} - {r})*({b}), {s})", f"Eq(({m}*{g} - {s})/({g} - ({b})), {w})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
