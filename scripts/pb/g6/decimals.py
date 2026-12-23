# -*- coding: utf-8 -*-
"""Grade 6 · Decimals.

Skill: read a decimal by place value, compare and round it, and add, subtract,
multiply and divide decimals, checking the size of the answer.
What goes wrong: a longer decimal is taken as a larger one, right-hand edges
are lined up instead of the points, the point is lost or misplaced in a
product, a zero in a quotient is dropped, a number is rounded twice.
Can do it: solves money and measurement stories in two or three steps, works
backwards, and spots a misplaced point from an estimate.
"""
from decimal import Decimal, ROUND_HALF_UP
from itertools import permutations

from bank_kit import F, P as _P, Part, S, W, WHY, _suffix, big, dec, geo_fig, polygon, seg, table, ang
from sympy import Rational as Q

UNIT, PREFIX = "decimals", "g6-de"
TITLE = ("Аравтын бутархай", "Decimals")
BLURB = ("Аравтын бутархайн орны утга, жиших, тоймлох, аравтын бутархайн дөрвөн үйлдэл, өгүүлбэртэй бодлого.",
         "Decimal place value, comparing and rounding, the four operations on decimals, and word problems.")
MASTERY = {
    "skill": ("Аравтын бутархайг орны утгаар нь уншиж, жишиж, тоймлоно. Дөрвөн үйлдлийг хийж, хариугаа ойролцоогоор шалгана.",
              "Read decimals by place value, compare and round them, carry out the four operations, and check answers by estimating."),
    "mistakes": [
        ("Олон цифртэй аравтын бутархайг их гэж үзэх.", "Taking the decimal with more digits as the larger one."),
        ("Аравтын цэгийг биш, баруун захын цифрүүдийг зэрэгцүүлж нэмэх, хасах.", "Lining up the right-hand digits instead of the points when adding or subtracting."),
        ("Үржвэрт аравтын цэгийг буруу газар тавих.", "Putting the point in the wrong place in a product."),
        ("Ногдворт байх ёстой тэгийг орхих.", "Leaving out a zero that belongs in the quotient."),
        ("Нэгээс бага тоонд хуваахад хариу багасна гэж бодох.", "Expecting a smaller answer when dividing by a number less than one."),
        ("Тоог хоёр удаа дараалан тоймлох.", "Rounding a number twice in a row."),
    ],
    "canDo": ("Үнэ, хэмжээтэй холбоотой хоёр, гурван алхамтай бодлогыг бодож, хариуны хэмжээ зөв эсэхийг үнэлнэ.",
              "Solve money and measurement problems with two or three steps and judge whether the size of the answer is right."),
}
WHY.update({
    "place-off": ("Аравтын цэгийн байрыг шалгаарай.", "Check where the point goes."),
    "digit-only": ("Цифрийн байрлаж буй орныг анхаараарай.", "Look at the place the digit stands in."),
    "zero-lost": ("Хоосон оронд тэг бичих хэрэгтэй.", "An empty place needs a zero."),
    "longer-larger": ("Цифрийн тоо биш, орны утга нь чухал.", "The number of digits does not matter, their places do."),
    "one-step-off": ("Нэг алхмаар зөрсөн байна.", "One step out."),
    "not-aligned": ("Аравтын цэгүүдийг зэрэгцүүлж бичнэ.", "Line up the decimal points."),
    "carry-lost": ("Орон шилжүүлэхийг мартжээ.", "The carrying or borrowing was forgotten."),
    "wrong-operation": ("Өөр үйлдэл хийжээ.", "A different operation was used."),
    "missed-step": ("Бодолт дутуу байна. Дараагийн алхмыг хийгээрэй.", "The work stops too early. One more step is needed."),
    "missed-one": ("Нэг хэсгийг нь орхижээ.", "One part was left out."),
    "wrong-order": ("Дараалал буруу байна.", "The order is wrong."),
    "other-part": ("Энэ нь үлдсэн хэсэг.", "That is the other part."),
    "one-part-only": ("Энэ нь зөвхөн нэг хэсэг.", "That is only one part."),
    "wrong-place": ("Өөр орон хүртэл тоймложээ.", "It was rounded to a different place."),
    "wrong-way": ("Аль тоонд илүү ойр байгааг шалгаарай.", "Check which value is nearer."),
    "double-round": ("Анхны тоог нэг л удаа тоймлоно.", "Round the original number once only."),
    "divisor-only": ("Хуваагдагч, хуваагчийг хоёуланг нь ижил тоогоор үржүүлнэ.", "Multiply both numbers of the division by the same number."),
    "order-of-operations": ("Үйлдлийн дараалал зөрчигдсөн байна.", "The order of operations was broken."),
    "wrong-choice": ("Аравны орноос эхлэн орон ороор нь жишээрэй.", "Compare place by place, starting with the tenths."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-line": ("Мөр бүрийг өмнөхтэй нь харьцуулж шалгаарай.", "Check each line against the one before it."),
    "wrong-reason": ("Энэ дүгнэлт өгөгдсөнөөс гарахгүй.", "That does not follow from what is given."),
})


# --- helpers ---------------------------------------------------------------
def P(mn, en, ans, wrong, why, hint, check, fig=None):
    return _P(mn, en, ans, [w for w in wrong if w[0] is not None], why, hint, check, fig)


def q(s):
    """'0.45' -> 9/20, exactly."""
    return Q(str(s))


def d(v):
    """A decimal as it is written; strings keep their zeros (2.30)."""
    return v if isinstance(v, str) else dec(Q(v))


def ok(v):
    n = Q(v).q
    while n % 2 == 0:
        n //= 2
    while n % 5 == 0:
        n //= 5
    return Q(v) > 0 and n == 1


def D(v):
    """An answer or a wrong answer; None (dropped) when it is not a short positive decimal."""
    return f"${dec(Q(v))}$" if ok(v) and len(dec(Q(v))) < 8 else None


def U(v, mn, en):
    return (f"{D(v)} {mn}", f"{D(v)} {en}") if D(v) else None


def T(v):
    v = Q(v)
    return (f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks") if v > 0 and v.q == 1 else None


def WD(v, case):
    """A decimal with its ending: the part after the point is read last."""
    s = d(v)
    if "." not in s:
        return W(int(s), case)
    return f"${s}$-{_suffix(int(s.split('.')[1]), case)}"


def rnd(v, n):
    return Q(str((Decimal(dec(Q(v)))).quantize(Decimal(1).scaleb(-n), ROUND_HALF_UP)))


def zoom(marks, labels, points, height=70):
    """A piece of the number line cut into equal steps: labels and points are {step: text}."""
    L = 14 / marks
    pts, obj = {"l": (-0.7, 0), "r": (14.7, 0)}, [seg("l", "r")]
    for i in range(marks + 1):
        h = 0.45 if i in labels else 0.25
        pts[f"u{i}"], pts[f"v{i}"] = (i * L, -h), (i * L, h)
        obj.append(seg(f"u{i}", f"v{i}"))
    for i, t in labels.items():
        # A speck inside the foot of the tick carries the number, so it lands under the line.
        pts[f"m{i}"], pts[f"n{i}"] = (i * L - 0.07, -0.45), (i * L + 0.07, -0.45)
        obj.append(seg(f"m{i}", f"n{i}", t))
    ren = {}
    for i, t in points.items():
        pts[t] = (i * L, 0)
        ren[t] = 1
    return geo_fig(pts, obj, show=tuple(ren), height=height)


def hundred(rects, height=170):
    """A 10 by 10 square; rects = [(x0, y0, x1, y1, colour)] are shaded."""
    pts, obj = {"a": (0, 0), "b": (10, 0), "c": (10, 10), "e": (0, 10)}, []
    for n, (x0, y0, x1, y1, col) in enumerate(rects):
        pts.update({f"p{n}": (x0, y0), f"q{n}": (x1, y0), f"r{n}": (x1, y1), f"s{n}": (x0, y1)})
        obj.append(polygon(f"p{n}", f"q{n}", f"r{n}", f"s{n}", color=col, fill=True))
    obj.append(polygon("a", "b", "c", "e"))
    for i in range(1, 10):
        pts.update({f"t{i}": (i, 0), f"u{i}": (i, 10), f"v{i}": (0, i), f"w{i}": (10, i)})
        obj += [seg(f"t{i}", f"u{i}"), seg(f"v{i}", f"w{i}")]
    return geo_fig(pts, obj, height=height)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Орны утга", "Place value"),
         ("Аравтын цэгийн баруун талд аравны, зууны, мянганы орон дараалан байрлана.", "To the right of the point come the tenths, hundredths and thousandths."),
         ("Цифрийн орны утгыг олох, аравтын бутархайг зураг, тоон шулуунаас унших.", "Find the value of a digit and read decimals from pictures and number lines."),
         ("Хоосон орон бүрт тэг бичнэ.", "Write a zero in every empty place."))


@A.kind("figure", 1, [(37,), (60,), (8,)])
def _(n):
    c, r = divmod(n, 10)
    rects = ([(0, 0, c, 10, "accent")] if c else []) + ([(c, 10 - r, c + 1, 10, "accent")] if r else [])
    v = Q(n, 100)
    return P("Том квадрат нь нэг бүхэл. Будсан хэсгийг аравтын бутархайгаар бичээрэй.", "The large square is one whole. Write the shaded part as a decimal.", D(v),
             [(D(1 - v), "other-part", ("Энэ нь будаагүй хэсэг.", "That is the part not shaded.")), (D(v / 10), "place-off"), (D(v * 10), "place-off", ("Нэг жижиг нүд нь $0.01$.", "One small square is $0.01$.")), (D(v + q("0.1")), "one-step-off")],
             (f"$100$ нүднээс ${n}$ нь будсан: ${F(n, 100)} = {d(v)}$.", f"${n}$ of the $100$ squares are shaded: ${F(n, 100)} = {d(v)}$."),
             ("Нийт хэдэн жижиг нүд байна вэ? Нэг багана хэдэн нүдтэй вэ?", "How many small squares are there? How many are in one column?"), [f"Eq(Rational({n},100), {S(v)})"], fig=hundred(rects))


@A.kind("direct", 1, [("4.736", 3, -2), ("28.509", 9, -3), ("61.274", 2, -1)])
def _(s, k, p):
    v = k * Q(10) ** p
    pl = {-1: ("аравны", "tenths"), -2: ("зууны", "hundredths"), -3: ("мянганы", "thousandths")}[p]
    return P(f"${s}$ тооны ${k}$ цифрийн орны утгыг аравтын бутархайгаар бичээрэй.", f"What is the digit ${k}$ worth in ${s}$? Write it as a decimal.", D(v),
             [(D(k), "digit-only"), (D(v * 10), "place-off"), (D(v / 10), "place-off"), (D(v * 100), "place-off")],
             (f"${k}$ нь {pl[0]} оронд байна: ${F(k, 10**-p)} = {d(v)}$.", f"${k}$ stands in the {pl[1]} place: ${F(k, 10**-p)} = {d(v)}$."), ("Цэгээс хойш хэд дэх цифр вэ?", "Which digit after the point is it?"), [f"Eq(Rational({k},{10**-p}), {S(v)})"])


@A.kind("reverse", 1, [(3, 5, 0, 8), (7, 0, 4, 0), (12, 0, 6, 9)])
def _(w, a, b, c):
    v = w + Q(a, 10) + Q(b, 100) + Q(c, 1000)
    ps = [(a, "аравны", 10), (b, "зууны", 100), (c, "мянганы", 1000)]
    ex = " + ".join([str(w)] + [F(x, n) for x, _, n in ps if x])
    sq = Q("".join(str(x) for x, *_ in ps if x)) / 10 ** len([1 for x, *_ in ps if x])
    return P(f"${ex}$ нийлбэрийг нэг аравтын бутархайгаар бичээрэй.", f"Write the sum ${ex}$ as one decimal.", D(v),
             [(D(w + sq), "zero-lost"), (D(w + sq / 100 if a == 0 else w + Q(a, 100) + Q(b, 10) + Q(c, 1000)), "place-off"), (D(v / 10), "place-off"), (D(v * 10), "place-off"), (D(w * 10 + sq), "zero-lost")],
             ("Орон бүрт нь цифрийг бичиж, хоосон оронд тэг тавина: $" + d(v) + "$.", "Write each digit in its place and a zero in the empty ones: $" + d(v) + "$."),
             ("Аль орон хоосон байна вэ?", "Which place is empty?"), [f"Eq({w} + Rational({a},10) + Rational({b},100) + Rational({c},1000), {S(v)})"])


@A.kind("modelling", 2, [(7, 20), (11, 25), (5, 8)])
def _(a, b):
    v = Q(a, b)
    n = 100 if 100 % b == 0 else 1000
    k = n // b
    return P(f"${F(a, b)}$ бутархайг аравтын бутархай болгож бичээрэй.", f"Write ${F(a, b)}$ as a decimal.", D(v),
             [(D(q(f"{a}.{b}")), "arith", ("Хүртвэр, хуваарийг цэгээр зааглаж болохгүй.", "The top and bottom are not simply split by a point.")), (D(q(f"0.{b}")), "arith", ("Хуваарь аравтын хэсэг болохгүй.", "The bottom does not become the decimal part.")), (D(v / 10), "place-off"), (D(Q(a, 100) if n == 100 else Q(a, 10)), "arith", ("Хүртвэрийг ч үржүүлэх хэрэгтэй.", "The top has to be multiplied too."))],
             (f"${F(f'{a} {chr(92)}cdot {k}', f'{b} {chr(92)}cdot {k}')} = {F(a*k, n)} = {d(v)}$.",) * 2, (f"Хуваарийг ${n}$ болгоорой.", f"Turn the bottom into ${n}$."), [f"Eq({S(v)}*{b}, {a})"])


@A.kind("figure", 2, [("3.4", "0.1", 6), ("0.7", "0.1", 3), ("5.2", "0.01", 8)])
def _(lo, w, k):
    lo, w = q(lo), q(w)
    v = lo + w * k / 10
    lab = {0: d(lo), 10: d(lo + w)}
    return P("$A$ цэгт харгалзах тоог бичээрэй.", "Write the number at $A$.", D(v),
             [(D(lo + w * k), "place-off", ("Хоёр бичсэн тооны хоорондох зайг арав хуваасан.", "The gap between the two written numbers is cut into ten.")), (D(lo + w * (k + 1) / 10), "one-step-off"), (D(lo + w * k / 100), "place-off", (f"Нэг алхам нь ${d(w/100)}$ биш, ${d(w/10)}$.", f"One step is ${d(w/10)}$, not ${d(w/100)}$.")), (D(lo + w * (k - 1) / 10), "one-step-off")],
             (f"Нэг алхам нь ${d(w)} \\div 10 = {d(w/10)}$. ${d(lo)} + {k} \\cdot {d(w/10)} = {d(v)}$.", f"One step is ${d(w)} \\div 10 = {d(w/10)}$. ${d(lo)} + {k} \\cdot {d(w/10)} = {d(v)}$."),
             ("Нэг жижиг алхам хэдтэй тэнцүү вэ?", "How much is one small step?"), [f"Eq({S(lo)} + {k}*{S(w)}/10, {S(v)})"], fig=zoom(10, lab, {k: "A"}))


@A.kind("reverse", 2, [((2, 5, 7), 6), ((3, 4, 9), 4), ((1, 6, 8), 8)])
def _(c, m):
    al = sorted({Q(100 * a + 10 * b + e, 100) for a, b, e in permutations(c)})
    good = [x for x in al if x < m]
    v = good[-1]
    cs = ",\\ ".join(map(str, c))
    up = [x for x in al if x > m]
    return P(f"${cs}$ цифр бүрийг нэг удаа ашиглан цэгийн ард хоёр цифртэй тоо зохионо. {W(m, 'abl')} бага ийм тоонуудаас хамгийн ихийг нь бичээрэй.", f"Use each of the digits ${cs}$ once to make a number with two decimal places. Write the largest such number that is less than ${m}$.", D(v),
             [(D(al[-1]) if al[-1] != v else D(al[0]), "wrong-choice", (f"Нөхцөлийг шалгаарай: {W(m, 'abl')} бага, боломжит хамгийн их.", f"Check the condition: less than ${m}$ and as large as possible.")), (D(good[-2]), "wrong-order", ("Аравны оронд илүү их цифр тавьж болно.", "A larger digit can go in the tenths place.")), (D(up[0]), "wrong-choice", (f"Энэ тоо {W(m, 'abl')} бага биш.", f"This number is not less than ${m}$.")), (D(good[0]), "wrong-order"), (D(v / 10), "place-off")],
             (f"Бүхэл хэсэгт {W(m, 'abl')} бага хамгийн их цифр ${int(v)}$, дараа нь үлдсэн цифрүүдийг ихээс нь эхэлж бичнэ: ${d(v)}$.", f"The largest digit less than ${m}$ goes in the whole part: ${int(v)}$. Then the others, larger first: ${d(v)}$."),
             ("Эхлээд бүхэл хэсгийн цифрийг тогтоогоорой.", "Decide the whole-number digit first."), [f"Eq(Max({','.join(S(x) for x in good)}), {S(v)})", f"{S(v)} < {m}"])


@A.kind("compare", 2, [("6.56", "6", 0, 2), ("44.27", "4", 0, 1), ("8.108", "8", 0, 3)])
def _(s, k, i, j):
    di = s.replace(".", "")
    n = 10 ** ([p for p, c in enumerate(di) if c == k][1] - i)
    far = ("Хоёр цифр хэдэн орноор зөрж байгааг тоолоорой.", "Count how many places apart the two digits are.")
    vs = [int(k) * Q(10) ** (s.index(".") - 1 - p) for p, c in enumerate(di) if c == k]
    return P(f"${s}$ тоонд ${k}$ цифр хоёр удаа орсон. Зүүн талын цифрийн утга баруун талын цифрийн утгаас хэд дахин их вэ?", f"The digit ${k}$ appears twice in ${s}$. How many times larger is the value of the left one than that of the right one?", f"${n}$",
             [(f"${n*10}$", "place-off", far), (f"${n//10}$", "place-off", far), (f"${2 if n > 2 else 3}$", "arith", ("Цифрийн тоог биш, орны утгыг харьцуулна.", "Compare the values of the places, not how many digits there are.")), (("тэнцүү", "they are equal"), "digit-only"), (f"${n*100}$", "place-off", far)],
             (f"Утга нь ${d(vs[0])}$ ба ${d(vs[1])}$: ${d(vs[0])} \\div {d(vs[1])} = {n}$.", f"The values are ${d(vs[0])}$ and ${d(vs[1])}$: ${d(vs[0])} \\div {d(vs[1])} = {n}$."), ("Баруун тийш нэг орон шилжихэд утга арав дахин багасна.", "Each place to the right is ten times smaller."), [f"Eq({S(vs[0])}/{S(vs[1])}, {n})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Жиших ба тоймлох", "Comparing and rounding"),
         ("Бүхэл хэсгээс эхлээд орон ороор нь зүүнээс баруун тийш жишнэ.", "Compare from left to right, place by place, starting with the whole part."),
         ("Аравтын бутархайг жиших, эрэмбэлэх, тоймлох.", "Compare, order and round decimals."),
         ("Төгсгөлд нь тэг нэмж цифрийн тоог тэнцүүлж болно.", "You may add zeros at the end to make the lengths equal."))


@B.kind("compare", 1, [("0.45", "0.5"), ("2.30", "2.3"), ("1.1", "1.08")])
def _(a, b):
    x, y = q(a), q(b)
    s = "<" if x < y else ">" if x > y else "="
    n = max(len(a.split(".")[1]), len(b.split(".")[1]))
    pad = lambda t: t + "0" * (n - len(t.split(".")[1]))
    return P(f"${a}\\ \\square\\ {b}$. Хоосон нүдэнд $<$, $>$, $=$ тэмдгийн аль нь тохирох вэ?", f"${a}\\ \\square\\ {b}$. Which of $<$, $>$, $=$ goes in the box?", f"${s}$",
             [(f"${t}$", "longer-larger") for t in "<>=" if t != s] + [(("жишиж болохгүй", "they cannot be compared"), "wrong-reason", ("Аль ч хоёр тоог жишиж болно.", "Any two numbers can be compared."))],
             (f"Цифрийн тоог тэнцүүлнэ: ${pad(a)} {s} {pad(b)}$.", f"Make the lengths equal: ${pad(a)} {s} {pad(b)}$.") if s != "=" else ("Төгсгөлд нь тэг нэмэхэд тооны утга өөрчлөгдөхгүй: $2.3 = 2.30$.", "A zero at the end does not change the value: $2.3 = 2.30$."), ("Богино тооны төгсгөлд тэг нэмээрэй.", "Add a zero at the end of the shorter number."), [f"{'Eq(' + S(x) + ', ' + S(y) + ')' if s == '=' else S(x) + ' ' + s + ' ' + S(y)}"])


KID = [("Бат", "Bat"), ("Сараа", "Saraa"), ("Номин", "Nomin"), ("Дорж", "Dorj")]


@B.kind("figure", 1, [(("8.42", "8.4", "8.35", "8.5"), 1, "run"), (("3.6", "3.58", "3.09", "3.7"), 1, "jump"), (("9.05", "9.1", "8.98", "9.12"), 0, "run")])
def _(t, r, w):
    v = [q(x) for x in t]
    o = sorted(range(4), key=lambda i: v[i], reverse=w == "jump")
    i = o[r]
    h = {"run": ("Хугацаа (с)", "Time (s)"), "jump": ("Урт (м)", "Length (m)")}[w]
    tb = lambda k: table([("Сурагч", "Student")[k], *[c[k] for c in KID]], [[h[k], *[f"${x}$" for x in t]]])
    a = {"run": ("$60$ метрийн гүйлтийн дүнг өгөв.", "These are the results of a $60$ metre race."), "jump": ("Уртын харайлтын дүнг өгөв.", "These are the results of a long jump.")}[w]
    p = [("Хэн түрүүлсэн бэ?", "Who came first?"), ("Хэн хоёрдугаар байр эзэлсэн бэ?", "Who came second?")][r]
    s = [t[j] for j in o]
    ex = ("Гүйлтэд хугацаа бага байх нь сайн", "In a race a shorter time is better") if w == "run" else ("Харайлтад урт их байх нь сайн", "In a jump a greater length is better")
    sg = " < " if w == "run" else " > "

    def bad(j):
        if r and j == o[0]:
            return KID[j], "wrong-choice", ("Энэ нь нэгдүгээр байр. Хоёрдугаар байрыг асуусан.", "That is first place. Second place was asked for.")
        if not r and j == o[-1]:
            return KID[j], "wrong-choice", (f"{ex[0]}.", f"{ex[1]}.")
        return KID[j], "wrong-choice"
    return P(f"{a[0]}{tb(0)}{p[0]}", f"{a[1]}{tb(1)}{p[1]}", KID[i], [bad(j) for j in range(4) if j != i],
             (f"{ex[0]}: ${sg.join(s)}$.", f"{ex[1]}: ${sg.join(s)}$."), ("Их тоо сайн уу, бага тоо сайн уу?", "Is a larger or a smaller number better here?"), [f"{S(q(s[n]))} {sg.strip()} {S(q(s[n+1]))}" for n in range(3)])


@B.kind("compare", 1, [("0.6", "0.56", "0.605"), ("1.3", "1.03", "1.303"), ("4.72", "4.7", "4.207")])
def _(*t):
    s = sorted(t, key=q)
    o = lambda x: "$" + ",\\ ".join(x) + "$"
    lt = lambda x: "$" + " < ".join(x) + "$"
    bl = sorted(t, key=lambda x: (len(x), q(x)))
    return P(f"{o(t)} тоонуудыг багаас их рүү эрэмбэлж, $<$ тэмдгээр холбож бичээрэй.", f"Write the numbers {o(t)} in order from smallest to largest, with $<$ between them.", lt(s),
             [(lt(bl), "longer-larger"), (lt(s[::-1]), "wrong-order", ("Энэ нь ихээс бага руу эрэмбэлсэн дараалал.", "This goes from largest to smallest.")), (lt([s[1], s[0], s[2]]), "wrong-order"), (lt([s[0], s[2], s[1]]), "wrong-order")],
             ("Мянганы орон хүртэл тэгээр гүйцээнэ: $" + " < ".join(x + "0" * (3 - len(x.split('.')[1])) for x in s) + "$.", "Fill up with zeros to the thousandths: $" + " < ".join(x + "0" * (3 - len(x.split('.')[1])) for x in s) + "$."),
             ("Гурвуулангийнх нь цифрийн тоог тэгээр тэнцүүлээрэй.", "Use zeros to give all three the same length."), [f"{S(q(s[0]))} < {S(q(s[1]))}", f"{S(q(s[1]))} < {S(q(s[2]))}"])


@B.kind("direct", 1, [("6.374", 1), ("12.618", 0), ("0.2857", 2)])
def _(t, n):
    v = rnd(q(t), n)
    u = Q(1, 10 ** n)
    w = [("бүхэл тоо хүртэл", "to the nearest whole number"), ("аравны орон хүртэл", "to the nearest tenth"), ("зууны орон хүртэл", "to the nearest hundredth")][n]
    down = v - u if v > q(t) else v + u
    nx = t.split(".")[1][n]
    return P(f"${t}$ тоог {w[0]} тоймлоорой.", f"Round ${t}$ {w[1]}.", D(v),
             [(D(down), "wrong-way"), (D(rnd(q(t), n + 1)), "wrong-place"), (D(rnd(q(t), n - 1)) if n else D(10), "wrong-place"), (D(v + 2 * u), "arith")],
             (f"Дараагийн цифр нь ${nx}$ тул {'дээш' if int(nx) > 4 else 'доош'} тоймлоно: ${t} \\approx {d(v)}$.", f"The next digit is ${nx}$, so round {'up' if int(nx) > 4 else 'down'}: ${t} \\approx {d(v)}$."), ("Тоймлох орны дараагийн цифрийг хараарай.", "Look at the digit after the place you round to."), [f"Abs({S(q(t))} - {S(v)}) < {S(u/2)}"])


@B.kind("reverse", 2, [("3.7", 1), ("0.9", 1), ("8", 0)])
def _(t, n):
    v = q(t)
    lo = v - Q(1, 2 * 10 ** n)
    u = Q(1, 10 ** (n + 1))
    w = [("бүхэл тоо хүртэл", "to the nearest whole number", "нэг", "one decimal place"), ("аравны орон хүртэл", "to the nearest tenth", "хоёр", "two decimal places")][n]
    return P(f"Цэгийн ард {w[2]} цифртэй тоог {w[0]} тоймлоход ${t}$ гарав. Анхны тоо хамгийн багадаа хэд байсан бэ?", f"A number with {w[3]} was rounded {w[1]} and became ${t}$. What is the smallest it could have been?", D(lo),
             [(D(lo - u), "one-step-off", ("Энэ тоо доош тоймлогдоно.", "This number rounds down.")), (D(v + 4 * u), "wrong-order", ("Энэ нь хамгийн их боломжит тоо.", "That is the largest possible number.")), (D(v - 4 * u), "one-step-off", ("Үүнээс бага тоо ч тохирно.", "A smaller number works too.")), (D(v), "wrong-choice", ("Үүнээс бага тоо ч тохирно.", "A smaller number works too."))],
             (f"${d(lo)}$ дээш тоймлогдож ${t}$ болно. Харин ${d(lo-u)}$ нь ${d(v - 10*u)}$ болно.", f"${d(lo)}$ rounds up to ${t}$, but ${d(lo-u)}$ rounds to ${d(v - 10*u)}$."), ("Аль цифрээс эхлэн дээш тоймлодог вэ?", "From which digit on do we round up?"), [f"Eq(floor({S(lo)}*{10**n} + Rational(1,2)), {S(v)}*{10**n})", f"Eq(floor({S(lo-u)}*{10**n} + Rational(1,2)), {S(v)}*{10**n} - 1)"])


@B.kind("reverse", 2, [(4, 7, "4.68", ">"), (2, 3, "2.51", "<"), (9, 5, "9.35", ">")])
def _(w, e, t, s):
    ds = [k for k in range(10) if (Q(100 * w + 10 * k + e, 100) > q(t)) == (s == ">")]
    k = min(ds) if s == ">" else max(ds)
    g = ("бага", "smallest") if s == ">" else ("их", "largest")
    n = lambda k: f"{w}.{k}{e}"
    off = k - 1 if s == ">" else k + 1
    tie = ("Энэ цифрээр тэнцэтгэл биш биелэхгүй.", "The inequality is not true with this digit.")
    return P(f"${w}.\\square{e} {s} {t}$. Хоосон нүдэнд тохирох хамгийн {g[0]} цифрийг олоорой.", f"${w}.\\square{e} {s} {t}$. Find the {g[1]} digit that fits in the box.", f"${k}$",
             [(f"${off}$", "one-step-off", tie), (f"${2*k-off}$", "one-step-off", (f"Тохирно, гэхдээ хамгийн {g[0]} нь биш.", f"It fits, but it is not the {g[1]}.")), (f"${9 if s == '>' else 0}$", "wrong-order", (f"Тохирно, гэхдээ хамгийн {g[0]} нь биш.", f"It fits, but it is not the {g[1]}.")), (f"${off - (k - off)}$", "wrong-choice")],
             (f"${n(k)} {s} {t}$ үнэн, харин ${n(off)}$ тохирохгүй.", f"${n(k)} {s} {t}$ is true, but ${n(off)}$ does not fit."), ("Аравны оронд тавих цифрүүдийг дараалан шалгаарай.", "Try the digits for the tenths place one by one."), [f"{S(q(n(k)))} {s} {S(q(t))}", f"Not({S(q(n(off)))} {s} {S(q(t))})"])


@B.kind("figure", 2, [("2.3", "0.1", (2, 6, 8), "2.36", 0), ("0.4", "0.1", (5, 7, 9), "0.45", 0), ("7", "1", (1, 2, 4), "7.38", 1)])
def _(lo, w, ps, t, near):
    lo, w = q(lo), q(w)
    L = "ABC"
    vs = [lo + w * k / 10 for k in ps]
    i = min(range(3), key=lambda j: abs(vs[j] - q(t)))
    s, e = ((f"${t}$ тоонд хамгийн ойр байгаа цэгийн үсгийг бичээрэй.", f"Write the letter of the point nearest to ${t}$.") if near else (f"${t}$ тоонд харгалзах цэгийн үсгийг бичээрэй.", f"Write the letter of the point at ${t}$."))
    return P(s, e, f"${L[i]}$",
             [(f"${L[j]}$", "one-step-off", (f"Энэ цэгт ${d(vs[j])}$ байна.", f"This point is ${d(vs[j])}$.")) for j in range(3) if j != i] + [(("ийм цэг алга", "there is no such point"), "wrong-reason", ("Нэг алхмын хэмжээг дахин олоорой.", "Work out the size of one step again."))],
             (f"Нэг алхам нь ${d(w/10)}$. ${L[i]}$ цэгт ${d(vs[i])}$ байна.", f"One step is ${d(w/10)}$. Point ${L[i]}$ is at ${d(vs[i])}$."), ("Нэг жижиг алхам хэдтэй тэнцүү вэ?", "How much is one small step?"),
             [f"Abs({S(vs[i])} - {S(q(t))}) < Abs({S(vs[j])} - {S(q(t))})" for j in range(3) if j != i], fig=zoom(10, {0: d(lo), 10: d(lo + w)}, dict(zip(ps, L))))


@B.kind("reverse", 2, [("0.3", "0.34"), ("1.2", "1.3"), ("5", "5.5")])
def _(a, b):
    v = (q(a) + q(b)) / 2
    h = (q(b) - q(a)) / 2
    return P(f"${a}$ ба ${b}$ хоёрын яг голд байрлах тоог олоорой.", f"Find the number exactly halfway between ${a}$ and ${b}$.", D(v),
             [(D(h), "missed-step", ("Энэ нь зайн хагас. Бага тоон дээр нэмээрэй.", "That is half the gap. Add it to the smaller number.")), (D(q(a) + h / 10), "place-off"), (D(q(a) + q(b)), "missed-step", ("Нийлбэрийг хоёрт хуваах үлджээ.", "The sum still has to be divided by two.")), (D(q(b) + h), "arith"), (D(v + h / 2), "arith")],
             (f"${b} - {a} = {d(2*h)}$, хагас нь ${d(h)}$. ${a} + {d(h)} = {d(v)}$.", f"${b} - {a} = {d(2*h)}$ and half of it is ${d(h)}$. ${a} + {d(h)} = {d(v)}$."), ("Хоёр тооны хоорондох зайг олоорой.", "Find the gap between the two numbers."), [f"Eq({S(v)} - {S(q(a))}, {S(q(b))} - {S(v)})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: цэгээ зөв тавих", "Drill: putting the point in the right place"),
         ("Бүрэн бодох шаардлагагүй. Зөвхөн асуусан зүйлийг бичнэ.", "Do not work the whole thing out. Write only what is asked."),
         ("Аравтын цэгийг шилжүүлэх, цифрийн тоог тэнцүүлэх, ойролцоогоор шалгах.", "Move the point, even up the lengths, and check by estimating."),
         ("Үржүүлэхэд цэгийн ардах цифрүүдийг нийтэд нь тоолно.", "When multiplying, count all the digits after the points."))


@C.kind("stripped-drill", 1, [(23, 14, "2.3", "1.4"), (36, 12, "0.36", "1.2"), (53, 7, "5.3", "0.07")])
def _(m, n, a, b):
    v = q(a) * q(b)
    k = len(a.split(".")[1]) + len(b.split(".")[1])
    return P(f"${m} \\cdot {n} = {m*n}$. Үүнийг ашиглан ${a} \\cdot {b}$ үржвэрийг бичээрэй.", f"${m} \\cdot {n} = {m*n}$. Use this to write the product ${a} \\cdot {b}$.", D(v),
             [(D(v * 10), "place-off"), (D(v / 10), "place-off"), (D(m * n), "place-off", ("Аравтын цэг тавиагүй байна.", "The point is missing.")), (D(v * 100), "place-off")],
             (f"Хоёр тооны цэгийн ард нийт ${k}$ цифр байгаа тул үржвэрт ${k}$ цифр зааглана: ${d(v)}$.", f"The two numbers have ${k}$ digits after their points in all, so the product has ${k}$: ${d(v)}$."), ("Хоёр тооны цэгийн ардах цифрүүдийг тоолоорой.", "Count the digits after both points."), [f"Eq({S(q(a))}*{S(q(b))}, {S(v)})", f"Eq({m}*{n}, {m*n})"])


@C.kind("stripped-drill", 1, [("3.6", "0.12", 100), ("7.5", "0.3", 10), ("0.84", "0.007", 1000)])
def _(a, b, k):
    o = lambda x, y: f"${d(x)} \\div {d(y)}$"
    x, y = q(a), q(b)
    return P(f"${a} \\div {b}$ үйлдлийн хуваагдагч, хуваагчийг ижил тоогоор үржүүлж, хуваагчийг ${d(y*k)}$ болгоорой. Гарсан хуваах үйлдлийг бичээрэй. Бодох шаардлагагүй.", f"Multiply both numbers in ${a} \\div {b}$ by the same number so that the divisor becomes ${d(y*k)}$. Write the new division. Do not work it out.", o(x * k, y * k),
             [(o(x, y * k), "divisor-only"), (o(x * k / 10, y * k), "divisor-only", ("Хоёр тоог ижил тоогоор үржүүлээгүй байна.", "The two numbers were not multiplied by the same number.")), (o(x / k, y * k), "divisor-only", ("Хуваагдагчийн цэгийг эсрэг зүгт шилжүүлжээ.", "The point of the first number was moved the wrong way.")), (o(x * k * 10, y * k), "place-off")],
             (f"Хоёуланг нь ${k}$-аар үржүүлнэ: ${d(x*k)} \\div {d(y*k)}$.".replace(f"${k}$-аар", W(k, "ins")), f"Multiply both by ${k}$: ${d(x*k)} \\div {d(y*k)}$."), (f"${b}$ тоог хэдээр үржүүлбэл ${d(y*k)}$ гарах вэ?", f"What must ${b}$ be multiplied by to give ${d(y*k)}$?"), [f"Eq({S(x)}/{S(y)}, {S(x*k)}/{S(y*k)})"])


@C.kind("stripped-drill", 1, [("4.7", "\\cdot", 100), ("38.2", "\\div", 1000), ("0.056", "\\cdot", 10)])
def _(a, op, k):
    v = q(a) * k if op == "\\cdot" else q(a) / k
    n = len(str(k)) - 1
    w = ("баруун", "right") if op == "\\cdot" else ("зүүн", "left")
    return P(f"Цэгийг шилжүүлж бичээрэй: ${a} {op} {k}$.", f"Move the point to find ${a} {op} {k}$.", D(v),
             [(D(v / 10), "place-off"), (D(v * 10), "place-off"), (D(q(a) / k if op == "\\cdot" else q(a) * k), "place-off", ("Цэгийг эсрэг зүгт шилжүүлжээ.", "The point was moved the wrong way.")), (D(v / 100), "place-off")],
             (f"${k}$ тоо ${n}$ тэгтэй тул цэгийг {w[0]} тийш ${n}$ орон шилжүүлнэ: ${d(v)}$.", f"${k}$ has ${n}$ zero{'s' if n > 1 else ''}, so move the point ${n}$ place{'s' if n > 1 else ''} to the {w[1]}: ${d(v)}$."), ("Хариу анхны тооноос их байх уу, бага байх уу?", "Should the answer be larger or smaller than the first number?"), [f"Eq({S(q(a))}{'*' if op[1] == 'c' else '/'}{k}, {S(v)})"])


@C.kind("stripped-drill", 1, [("9", "3.46"), ("5.2", "1.875"), ("0.4", "0.27")])
def _(a, b):
    n = len(b.split(".")[1])
    p = (a if "." in a else a + ".")
    k = n - len(p.split(".")[1])
    v = p + "0" * k
    t = len(b.replace(".", ""))
    w = [x for x in dict.fromkeys([n, t, 1, 3, 4]) if x != k][:3]
    return P(f"${a} - {b}$ үйлдлийг баганаар бодохын өмнө ${a}$ тооны цэгийн ардах цифрийн тоог тэгээр гүйцээж, ${b}$-тай адил болгоно. Хэдэн тэг нэмж бичих вэ?".replace(f"${b}$-тай", WD(b, "com")), f"Before subtracting ${a} - {b}$ in columns, zeros are written after the point of ${a}$ so that it has as many decimal places as ${b}$. How many zeros are added?", f"${k}$",
             [(f"${x}$", "arith", (f"${b}$ тоо цэгийн ард ${n}$ цифртэй.", f"${b}$ has ${n}$ digits after the point.")) for x in w],
             (f"${b}$ тоо цэгийн ард ${n}$ цифртэй тул ${a} = {v}$.", f"${b}$ has ${n}$ digits after the point, so ${a} = {v}$."), (f"${b}$ тоо цэгийн ард хэдэн цифртэй вэ?", f"How many digits does ${b}$ have after the point?"), [f"Eq({S(q(a))}, {S(q(v))})"])


@C.kind("stripped-drill", 1, [("4.9", "\\cdot", "7.2"), ("23.8", "\\div", "5.9"), ("18.7", "+", "6.15")])
def _(a, op, b):
    x, y = rnd(q(a), 0), rnd(q(b), 0)
    f = {"\\cdot": lambda m, n: m * n, "\\div": lambda m, n: m / n, "+": lambda m, n: m + n}[op]
    v = f(x, y)
    lo = f(Q(int(q(a))), Q(int(q(b))))
    c = {"\\cdot": "*", "\\div": "/", "+": "+"}[op]
    return P(f"Тоо бүрийг бүхэл тоо хүртэл тоймлоод хариуг ойролцоогоор олоорой: ${a} {op} {b}$.", f"Round each number to the nearest whole number and estimate ${a} {op} {b}$.", D(v),
             [(D(lo), "wrong-way", ("Аравтын хэсгийг зүгээр хаяж болохгүй, тоймлоно.", "Do not just drop the decimal part. Round.")), (D(v * 10), "place-off"), (D(v / 10), "place-off"), (D(x + y if op != "+" else x - y), "wrong-operation"), (D(v + 1), "arith")],
             (f"${a} \\approx {x}$, ${b} \\approx {y}$. ${x} {op} {y} = {v}$.", f"${a} \\approx {x}$ and ${b} \\approx {y}$. ${x} {op} {y} = {v}$."), ("Тоо тус бүр аль бүхэл тоонд ойр вэ?", "Which whole number is each one nearest to?"), [f"Eq({x}{c}{y}, {v})"])


@C.kind("stripped-drill", 2, [(350, 1000, ("г", "g"), ("кг", "kg")), (85, 100, ("см", "cm"), ("м", "m")), (2040, 1000, ("м", "m"), ("км", "km"))])
def _(n, k, u, w):
    v = Q(n, k)
    o = lambda x: U(x, *w)
    if d(v)[0] != "0":
        third = (o(q(d(v).replace("0", "", 1))), "zero-lost")
    elif v * 100 == n:
        third = (o(v * 100), "place-off", (f"Нэгжийг шилжүүлээгүй байна. $1$ {w[0]} нь ${k}$ {u[0]}.", f"The unit was not converted. $1$ {w[1]} is ${k}$ {u[1]}."))
    else:
        third = (o(v * 100), "place-off")
    return P(f"${n}$ {u[0]} хэдэн {w[0]} вэ? Аравтын бутархайгаар бичээрэй.", f"Write ${n}$ {u[1]} in {w[1]} as a decimal.", o(v),
             [(o(v * 10), "place-off"), (o(v / 10), "place-off"), third, (o(v / 100), "place-off")],
             (f"$1$ {w[0]} нь ${k}$ {u[0]}. ${n} \\div {k} = {d(v)}$.", f"$1$ {w[1]} is ${k}$ {u[1]}. ${n} \\div {k} = {d(v)}$."), (f"$1$ {w[0]} хэдэн {u[0]} вэ?", f"How many {u[1]} are in $1$ {w[1]}?"), [f"Eq({S(v)}*{k}, {n})"])


# ---------------------------------------------------------------- D
E_ = Part("D", 1, ("Нэмэх ба хасах", "Adding and subtracting"),
          ("Аравтын цэгүүдийг нэг баганад зэрэгцүүлж бичнэ. Хоосон оронд тэг тавина.", "Write the decimal points under each other and fill empty places with zeros."),
          ("Аравтын бутархайг нэмэх, хасах, дутуу тоог олох.", "Add and subtract decimals and find missing numbers."),
          ("Хариугаа урвуу үйлдлээр шалгаарай.", "Check with the opposite operation."))


@E_.kind("direct", 1, [("4.7", "2.58"), ("13.65", "0.8"), ("6.275", "3.9")])
def _(a, b):
    x, y = q(a), q(b)
    s = x + y
    A_, B_ = int(a.replace(".", "")), int(b.replace(".", ""))
    n = max(len(a.split(".")[1]), len(b.split(".")[1]))
    return P(f"Бодоорой: ${a} + {b}$.", f"Work out ${a} + {b}$.", D(s),
             [(D(Q(A_ + B_, 10 ** n)), "not-aligned"), (D(s - 1), "carry-lost"), (D(x - y), "wrong-operation"), (D(s * 10), "place-off"), (D(s + q("0.1")), "arith")],
             (f"${a + '0' * (n - len(a.split('.')[1]))} + {b + '0' * (n - len(b.split('.')[1]))} = {d(s)}$.",) * 2, ("Богино тооны ард тэг нэмээрэй.", "Add zeros to the shorter number."), [f"Eq({S(x)} + {S(y)}, {S(s)})"])


@E_.kind("direct", 1, [("10", "3.46"), ("7", "0.825"), ("5.3", "2.78")])
def _(a, b):
    x, y = q(a), q(b)
    s = x - y
    n = len(b.split(".")[1])
    p = a if "." in a else a + "."
    return P(f"Бодоорой: ${a} - {b}$.", f"Work out ${a} - {b}$.", D(s),
             [(D(s + 1), "carry-lost"), (D(s + q("0.1")), "carry-lost"), (D(x + y), "wrong-operation"), (D(s * 10), "place-off"), (D(s + Q(1, 10 ** n)), "arith")],
             (f"${p + '0' * (n - len(p.split('.')[1]))} - {b} = {d(s)}$.",) * 2, (f"${a}$ тооны ард тэг нэмж бичээрэй.", f"Write ${a}$ with zeros after the point."), [f"Eq({S(x)} - {S(y)}, {S(s)})"])


@E_.kind("reverse", 2, [("\\square - 2.45 = 3.8", "3.8", "+", "2.45"), ("\\square + 1.7 = 6.05", "6.05", "-", "1.7"), ("9.2 - \\square = 4.65", "9.2", "-", "4.65")])
def _(e, a, o, b):
    x, y = q(a), q(b)
    v = x + y if o == "+" else x - y
    c = e.replace("\\square", S(v)).split(" = ")
    return P(f"${e}$. Хоосон нүдэнд ямар тоо байх вэ?", f"${e}$. What number goes in the box?", D(v),
             [(D(x - y if o == "+" else x + y), "wrong-operation", ("Олсон тоогоо нүдэнд тавьж шалгаарай.", "Put your number in the box and check.")), (D(v + 1), "carry-lost"), (D(v + q("0.1")), "carry-lost"), (D(v - q("0.1")), "carry-lost")],
             (f"$\\square = {a} {o} {b} = {d(v)}$.",) * 2, ("Аль үйлдлээр буцааж олох вэ?", "Which operation takes you back?"), [f"Eq({S(x)} {o} {S(y)}, {S(v)})", "Eq(" + " ".join(t if t in "+-" or "Rational" in t else S(q(t)) for t in c[0].replace(S(v), S(v).replace(" ", "")).split()) + f", {S(q(c[1]))})"])


@E_.kind("figure", 1, [("12.5", "4.75", "3.9"), ("9", "2.6", "3.85"), ("20.4", "7.8", "6.55")])
def _(t, a, b):
    T_, x, y = q(t), q(a), q(b)
    v = T_ - x - y
    k = 14 / float(T_)
    p = {"p": (0, 0), "q": (float(x) * k, 0), "r": (float(x + y) * k, 0), "s": (14, 0), "a": (0, -1.6), "b": (14, -1.6), "c": (0, -2), "e": (0, -1.2), "f": (14, -2), "g": (14, -1.2)}
    o = [seg("p", "q", a), seg("q", "r", b), seg("r", "s", "x"), seg("a", "b", t), seg("c", "e"), seg("f", "g")]
    for i, n in enumerate("pqrs"):
        X = p[n][0]
        p[f"k{i}"], p[f"l{i}"] = (X, -0.3), (X, 0.3)
        o.append(seg(f"k{i}", f"l{i}"))
    return P("Замын хэсгүүдийн уртыг километрээр өгөв. $x$ хэсэг хэдэн километр вэ?", "The lengths of the parts of a road are in kilometres. How many kilometres is part $x$?", D(v),
             [(D(x + y), "missed-step", ("Энэ нь мэдэгдэж байгаа хоёр хэсгийн нийлбэр.", "That is the sum of the two known parts.")), (D(T_ - x), "missed-one"), (D(T_ - y), "missed-one"), (D(v + 1), "carry-lost")],
             (f"${a} + {b} = {d(x+y)}$, ${t} - {d(x+y)} = {d(v)}$ км.", f"${a} + {b} = {d(x+y)}$ and ${t} - {d(x+y)} = {d(v)}$ km."), ("Мэдэгдэж байгаа хоёр хэсгийг эхлээд нэмээрэй.", "Add the two known parts first."), [f"Eq({S(x)} + {S(y)} + {S(v)}, {S(T_)})"], fig=geo_fig(p, o, height=95))


@E_.kind("direct", 2, [("3.7", "4.85", "6.3"), ("2.64", "5.9", "7.36"), ("8.25", "1.8", "0.75")])
def _(a, b, c):
    x, y, z = q(a), q(b), q(c)
    s = x + y + z
    one = ("Нэг нэмэгдэхүүнийг нь орхижээ.", "One of the numbers was left out.")
    return P(f"Хялбар дарааллаар нэмээрэй: ${a} + {b} + {c}$.", f"Add in an easy order: ${a} + {b} + {c}$.", D(s),
             [(D(x + z), "missed-one", one), (D(s - 1), "carry-lost"), (D(x + y), "missed-one", one), (D(s + 1), "carry-lost")],
             (f"${a} + {c} = {d(x+z)}$, ${d(x+z)} + {b} = {d(s)}$.",) * 2, ("Нийлбэр нь бүхэл тоо болох хосыг хайгаарай.", "Look for a pair whose sum is a whole number."), [f"Eq({S(x)} + {S(y)} + {S(z)}, {S(s)})"])


@E_.kind("figure", 2, [("0.8", "0.1", "0.6", "0.5"), ("1.6", "0.2", "1.2", "1"), ("2.7", "2.2", "2.9", "2.6")])
def _(a, b, c, m):
    a, b, c, m = map(q, (a, b, c, m))
    t = a + b + c
    x = t - m - c
    r = lambda v: f"${d(v)}$"
    tb = table([r(a), r(b), r(c)], [["", r(m), ""], ["$x$", "", ""]])
    return P(f"Мөр, багана, диагональ бүрийн гурван тооны нийлбэр хоорондоо тэнцүү.{tb}$x$-ийг олоорой.", f"In every row, column and diagonal the three numbers have the same sum.{tb}Find $x$.", D(x),
             [(D(t), "missed-step", ("Энэ нь нэг мөрийн нийлбэр.", "That is the sum of one row.")), (D(t - m), "missed-one", ("Диагональ дээрх нэг тоог хасаагүй байна.", "One number on the diagonal was not taken away.")), (D(x + q("0.1")), "arith"), (D(t - m - a), "wrong-choice", ("Энэ нь нөгөө диагоналийн булан.", "That is the corner on the other diagonal."))],
             (f"Дээд мөрийн нийлбэр ${d(a)} + {d(b)} + {d(c)} = {d(t)}$. Диагоналиас $x = {d(t)} - {d(c)} - {d(m)} = {d(x)}$.", f"The top row adds up to ${d(a)} + {d(b)} + {d(c)} = {d(t)}$. On the diagonal $x = {d(t)} - {d(c)} - {d(m)} = {d(x)}$."),
             ("Аль мөрийн гурван тоо бүгд мэдэгдэж байна вэ?", "Which row has all three numbers?"), [f"Eq({S(x)} + {S(m)} + {S(c)}, {S(a)} + {S(b)} + {S(c)})", f"Eq({S(t)}, 3*{S(m)})"])


@E_.kind("reverse", 3, [((3, 6, 5), (1, 4, 8)), ((5, 7, 4), (2, 6, 9)), ((4, 2, 7), (3, 9, 6))])
def _(p, r):
    n = lambda t: Q(100 * t[0] + 10 * t[1] + t[2], 100)
    s = n(p) + n(r)
    y = d(s)
    A_, B_ = p[1], r[2]
    o = lambda a, b: f"${a},\\ {b}$"
    w1 = lambda x: f"${p[0]}.{x}{p[2]}$"
    return P(f"${p[0]}.\\square{p[2]} + {r[0]}.{r[1]}\\triangle = {y}$. $\\square$, $\\triangle$ хоёрын оронд байх цифрийг олоод, эхний нэмэгдэхүүнийг бүтнээр нь бичээрэй.", f"${p[0]}.\\square{p[2]} + {r[0]}.{r[1]}\\triangle = {y}$. Find the digits for $\\square$ and $\\triangle$, then write the first number in full.", w1(A_),
             [(w1(A_ + 1), "carry-lost", ("Зууны орноос шилжсэн нэгийг тооцоогүй байна.", "The one carried from the hundredths was left out.")), (w1(B_), "wrong-idea", ("Энэ нь $\\triangle$-ийн цифр.", "That is the digit for $\\triangle$.")), (w1(A_ - 1), "carry-lost")],
             (f"Зууны орон: ${p[2]} + {B_} = {p[2]+B_}$, нэгийг шилжүүлнэ. Аравны орон: $1 + {A_} + {r[1]} = {1+A_+r[1]}$.", f"Hundredths: ${p[2]} + {B_} = {p[2]+B_}$, carry one. Tenths: $1 + {A_} + {r[1]} = {1+A_+r[1]}$."), ("Зууны орноос эхлээрэй.", "Start with the hundredths."), [f"Eq({S(n(p))} + {S(n(r))}, {S(s)})"])


# ---------------------------------------------------------------- E
M_ = Part("E", 2, ("Үржүүлэх", "Multiplying"),
          ("Цэггүй мэт үржүүлээд, дараа нь хоёр тооны цэгийн ардах нийт цифрийн тоогоор цэгээ тавина.", "Multiply as if there were no points, then place the point by counting the digits after both points."),
          ("Аравтын бутархайг үржүүлэх, талбай олох, хариуг ойролцоогоор шалгах.", "Multiply decimals, find areas and check by estimating."),
          ("Нэгээс бага тоогоор үржүүлэхэд хариу багасна.", "Multiplying by a number less than one makes the result smaller."))


@M_.kind("direct", 1, [("2.4", "0.35"), ("0.06", "1.7"), ("4.5", "3.2")])
def _(a, b):
    x, y = q(a), q(b)
    s = x * y
    return P(f"Бодоорой: ${a} \\cdot {b}$.", f"Work out ${a} \\cdot {b}$.", D(s),
             [(D(s * 10), "place-off"), (D(s / 10), "place-off"), (D(x + y), "wrong-operation"), (D(s * 100), "place-off")],
             (f"${int(a.replace('.', ''))} \\cdot {int(b.replace('.', ''))} = {int(a.replace('.', '')) * int(b.replace('.', ''))}$, цэгийн ард нийт ${len(a.split('.')[1]) + len(b.split('.')[1])}$ цифр зааглахад ${d(s)}$.", f"${int(a.replace('.', ''))} \\cdot {int(b.replace('.', ''))} = {int(a.replace('.', '')) * int(b.replace('.', ''))}$. With ${len(a.split('.')[1]) + len(b.split('.')[1])}$ digits after the point it is ${d(s)}$."),
             ("Хариу ойролцоогоор хэд байх вэ?", "About how large should the answer be?"), [f"Eq({S(x)}*{S(y)}, {S(s)})"])


@M_.kind("figure", 1, [(6, 4), (3, 7), (8, 5)])
def _(c, r):
    s = Q(c * r, 100)
    return P("Том квадрат нь нэг бүхэл. Давхар будсан хэсгийг аравтын бутархайгаар бичээрэй.", "The large square is one whole. Write the part shaded twice as a decimal.", D(s),
             [(D(s * 10), "place-off", ("Нэг жижиг нүд нь $0.01$.", "One small square is $0.01$.")), (D(Q(c + r, 10)), "wrong-operation"), (D(Q(c, 10)), "one-part-only", ("Энэ нь зөвхөн баганаар будсан хэсэг.", "That is the part shaded by columns.")), (D(Q(r, 10)), "one-part-only", ("Энэ нь зөвхөн мөрөөр будсан хэсэг.", "That is the part shaded by rows."))],
             (f"${c} \\cdot {r} = {c*r}$ нүд давхар будагдсан: ${d(Q(c, 10))} \\cdot {d(Q(r, 10))} = {d(s)}$.", f"${c} \\cdot {r} = {c*r}$ squares are shaded twice: ${d(Q(c, 10))} \\cdot {d(Q(r, 10))} = {d(s)}$."), ("Давхар будсан хэдэн нүд байна вэ?", "How many squares are shaded twice?"), [f"Eq(Rational({c},10)*Rational({r},10), {S(s)})"], fig=hundred([(0, 0, c, 10, "accent"), (0, 0, 10, r, "blue")]))


@M_.kind("figure", 2, [("5", "3.5", "2.4", "1.5"), ("6.2", "4", "3", "2.5"), ("4.5", "4", "1.5", "2.2")])
def _(w, h, a, b):
    W_, H_, x, y = map(q, (w, h, a, b))
    s = W_ * H_ - x * y
    k = 9 / float(W_)
    X, Y, u, v = float(W_) * k, float(H_) * k, float(x) * k, float(y) * k
    p = {"a": (0, 0), "b": (X, 0), "c": (X, Y - v), "d": (X - u, Y - v), "e": (X - u, Y), "f": (0, Y)}
    o = [seg("a", "b", w), seg("b", "c"), seg("c", "d", a), seg("d", "e", b), seg("e", "f"), seg("f", "a", h)] + [ang(n, l, m) for n, l, m in (("a", "b", "f"), ("b", "a", "c"), ("c", "b", "d"), ("d", "c", "e"), ("e", "d", "f"), ("f", "a", "e"))]
    sh = lambda v: U(v, "м²", "m²")
    return P("Өрөөний шалны хэмжээг метрээр өгөв. Шалны талбайг олоорой.", "The sizes of a floor are given in metres. Find the area of the floor.", sh(s),
             [(sh(W_ * H_), "missed-step", ("Энэ нь дутуу буланг хасаагүй талбай.", "The missing corner was not taken off.")), (sh(x * y), "one-part-only", ("Энэ нь дутуу булангийн талбай.", "That is the area of the missing corner.")), (sh(W_ * H_ + x * y), "wrong-operation"), (sh(2 * (W_ + H_)), "wrong-operation", ("Энэ нь периметр.", "That is the perimeter."))],
             (f"${w} \\cdot {h} = {d(W_*H_)}$, дутуу булан ${a} \\cdot {b} = {d(x*y)}$. ${d(W_*H_)} - {d(x*y)} = {d(s)}$ м².", f"${w} \\cdot {h} = {d(W_*H_)}$, the missing corner is ${a} \\cdot {b} = {d(x*y)}$. ${d(W_*H_)} - {d(x*y)} = {d(s)}$ m²."), ("Дүрсийг бүтэн тэгш өнцөгт болгож гүйцээгээд үзээрэй.", "Complete the shape to a full rectangle."), [f"Eq({S(W_-x)}*{S(H_)} + {S(x)}*{S(H_-y)}, {S(s)})"], fig=geo_fig(p, o, height=165))


@M_.kind("direct", 2, [("0.25", "7.3", "4"), ("0.5", "3.9", "20"), ("1.25", "0.67", "8")])
def _(a, b, c):
    x, y, z = q(a), q(b), q(c)
    s = x * y * z
    return P(f"Хялбар дарааллаар үржүүлээрэй: ${a} \\cdot {b} \\cdot {c}$.", f"Multiply in an easy order: ${a} \\cdot {b} \\cdot {c}$.", D(s),
             [(D(s * 10), "place-off"), (D(s / 10), "place-off"), (D(x * z + y), "wrong-operation", ("Сүүлийн үйлдэл нь мөн үржүүлэх.", "The last step is a multiplication too.")), (D(y * z), "missed-one")],
             (f"${a} \\cdot {c} = {d(x*z)}$, ${d(x*z)} \\cdot {b} = {d(s)}$.",) * 2, ("Үржвэр нь бүхэл тоо болох хосыг хайгаарай.", "Look for a pair whose product is a whole number."), [f"Eq({S(x)}*{S(y)}*{S(z)}, {S(s)})"])


@M_.kind("reverse", 2, [("2.4", "3.5", "0.24", "35"), ("1.6", "4.5", "16", "0.45"), ("3.2", "2.5", "0.32", "0.25")])
def _(a, b, c, e):
    s, v = q(a) * q(b), q(c) * q(e)
    f = v / s
    how = ("Нэг тоо арав дахин багасаж, нөгөө нь арав дахин ихэссэн тул үржвэр хэвээр", "One number is ten times smaller and the other ten times larger, so the product stays the same") if f == 1 else ("Хоёр тоо тус бүр арав дахин багассан тул үржвэр зуу дахин багасна", "Both numbers are ten times smaller, so the product is a hundred times smaller")
    return P(f"${a} \\cdot {b} = {d(s)}$. Үүнийг ашиглан ${c} \\cdot {e}$ үржвэрийг олоорой.", f"${a} \\cdot {b} = {d(s)}$. Use this to find ${c} \\cdot {e}$.", D(v),
             [(D(v * 10), "place-off"), (D(v / 10), "place-off"), (D(v * 100), "place-off"), (D(v / 100), "place-off")],
             (f"{how[0]}: ${d(v)}$.", f"{how[1]}: ${d(v)}$."), ("Тоо тус бүр хэд дахин өөрчлөгдсөн бэ?", "How many times did each number change?"), [f"Eq({S(q(a))}*{S(q(b))}, {S(s)})", f"Eq({S(q(c))}*{S(q(e))}, {S(v)})"])


@M_.kind("compare", 2, [("8.4", ("1.05", "0.9", "1")), ("0.6", ("0.6", "1.2", "0.06")), ("12.5", ("0.99", "1.01", "0.1"))])
def _(a, ms):
    v = [q(m) for m in ms]
    i = v.index(max(v))
    ex = lambda m: f"${a} \\cdot {m}$"
    return P(f"{ex(ms[0])}, {ex(ms[1])}, {ex(ms[2])} үржвэрүүдийн аль нь {WD(a, 'abl')} их вэ? Тэр үржвэрийг бичээрэй. Бодох шаардлагагүй.", f"Which of the products {ex(ms[0])}, {ex(ms[1])}, {ex(ms[2])} is greater than ${a}$? Write that product. You need not work it out.", ex(ms[i]),
             [(ex(ms[j]), "wrong-reason", (f"${ms[j]}$ нь $1$-ээс их биш тул үржвэр ихсэхгүй.", f"${ms[j]}$ is not more than $1$, so the product does not grow.")) for j in range(3) if j != i] + [(("аль нь ч биш", "none of them"), "wrong-reason", ("$1$-ээс их үржигдэхүүн байгаа эсэхийг хараарай.", "Look for a factor greater than $1$."))],
             (f"$1$-ээс их тоогоор үржүүлэхэд л тоо ихэснэ: ${ms[i]} > 1$.", f"A number grows only when multiplied by more than $1$: ${ms[i]} > 1$."), ("Үржүүлж буй тоо бүрийг $1$-тэй жишээрэй.", "Compare each multiplier with $1$."), [f"{S(q(a))}*{S(v[i])} > {S(q(a))}"] + [f"{S(q(a))}*{S(v[j])} <= {S(q(a))}" for j in range(3) if j != i])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Хуваах", "Dividing"),
          ("Хуваагчийг бүхэл тоо болгоно. Хуваагдагчийг мөн ижил тоогоор үржүүлнэ.", "Make the divisor a whole number and multiply the other number by the same amount."),
          ("Бүхэл тоонд болон аравтын бутархайд хуваах, үлдэгдлийг тайлбарлах.", "Divide by whole numbers and by decimals, and make sense of what is left over."),
          ("Ногдворыг хуваагчаар үржүүлж шалгаарай.", "Check by multiplying the quotient by the divisor."))


@G_.kind("direct", 1, [("7.38", 6), ("12.24", 4), ("0.945", 7)])
def _(a, n):
    x = q(a)
    v = x / n
    zl = d(v).replace(".0", ".", 1)
    return P(f"Бодоорой: ${a} \\div {n}$.", f"Work out ${a} \\div {n}$.", D(v),
             [(D(v * 10), "place-off"), (D(v / 10), "place-off"), (D(q(zl)) if q(zl) != v else D(v + q("0.1")), "zero-lost" if q(zl) != v else "arith"), (D(x - n) if x > n else D(v * 100), "wrong-operation" if x > n else "place-off")],
             (f"${d(v)} \\cdot {n} = {a}$ тул ногдвор ${d(v)}$.", f"${d(v)} \\cdot {n} = {a}$, so the quotient is ${d(v)}$."), ("Бүхэл хэсгийг хувааж дуусаад ногдворт цэг тавина.", "Put the point in the quotient when the whole part is finished."), [f"Eq({S(v)}*{n}, {S(x)})"])


@G_.kind("direct", 2, [("4.32", "0.12"), ("9.1", "0.7"), ("0.75", "2.5")])
def _(a, b):
    x, y = q(a), q(b)
    v = x / y
    k = 10 ** len(b.split(".")[1])
    return P(f"Бодоорой: ${a} \\div {b}$.", f"Work out ${a} \\div {b}$.", D(v),
             [(D(v / 10), "divisor-only"), (D(v * 10), "place-off"), (D(v / 100), "divisor-only"), (D(x * y), "wrong-operation"), (D(v * 100), "place-off")],
             (f"Хоёуланг нь {W(k, 'ins')} үржүүлнэ: ${d(x*k)} \\div {d(y*k)} = {d(v)}$.", f"Multiply both by ${k}$: ${d(x*k)} \\div {d(y*k)} = {d(v)}$."), ("Хуваагчийг бүхэл тоо болгоорой.", "Make the divisor a whole number."), [f"Eq({S(v)}*{S(y)}, {S(x)})"])


@G_.kind("direct", 2, [(27, 4), (13, 8), (9, 20)])
def _(a, b):
    v = Q(a, b)
    w, r = divmod(a, b)
    return P(f"${a} \\div {b}$ ногдворыг үлдэгдэлгүй, аравтын бутархайгаар бичээрэй.", f"Write ${a} \\div {b}$ as a decimal, with no remainder.", D(v),
             [(D(q(f"{w}.{r}")), "arith", ("Үлдэгдлийг цэгийн ард шууд бичиж болохгүй.", "The remainder cannot simply be written after the point.")), (D(Q(b, a)), "wrong-order"), (D(v * 10), "place-off"), (D(v / 10), "place-off"), (D(v + q("0.1")), "arith")],
             (f"${a}.000 \\div {b} = {d(v)}$. Шалгавал ${d(v)} \\cdot {b} = {a}$.", f"${a}.000 \\div {b} = {d(v)}$. Check: ${d(v)} \\cdot {b} = {a}$."), ("Хуваагдагчийн ард цэг тавьж, тэг нэмээд үргэлжлүүлэн хуваана.", "Put a point and zeros after the first number and keep dividing."), [f"Eq({S(v)}*{b}, {a})"])


@G_.kind("reverse", 2, [("0.6", "2.1", 0), ("0.25", "1.5", 0), ("4.8", "0.8", 1)])
def _(a, b, k):
    x, y = q(a), q(b)
    v = y / x if not k else x / y
    e = f"\\square \\cdot {a} = {b}" if not k else f"{a} \\div \\square = {b}"
    w = f"{b} \\div {a}" if not k else f"{a} \\div {b}"
    return P(f"${e}$. Хоосон нүдэнд ямар тоо байх вэ?", f"${e}$. What number goes in the box?", D(v),
             [(D(x * y), "wrong-operation", ("Олсон тоогоо нүдэнд тавьж шалгаарай.", "Put your number in the box and check.")), (D(v / 10), "place-off"), (D(v * 10), "place-off"), (D(abs(x - y)), "wrong-operation")],
             (f"$\\square = {w} = {d(v)}$.",) * 2, ("Аль үйлдлээр буцааж олох вэ?", "Which operation takes you back?"), [f"Eq({S(v)}*{S(x)}, {S(y)})" if not k else f"Eq({S(x)}/{S(v)}, {S(y)})"])


@G_.kind("figure", 2, [("3.2", 8, 5), ("1.5", 6, 4), ("0.9", 5, 3)])
def _(t, n, k):
    x = q(t)
    st = x / n
    v = st * k
    return P(f"$0$ ба ${t}$ хоёрын хоорондох зайг тэнцүү алхмуудад хуваажээ. $A$ цэгт харгалзах тоог бичээрэй.", f"The distance from $0$ to ${t}$ is cut into equal steps. Write the number at $A$.", D(v),
             [(D(st), "missed-step", ("Энэ нь нэг алхмын хэмжээ.", "That is the size of one step.")), (D(Q(k, 10)), "arith", ("Нэг алхам нь $0.1$ биш.", "One step is not $0.1$.")), (D(x - v), "other-part", ("Энэ нь нөгөө үзүүр хүртэлх зай.", "That is the distance to the other end.")), (D(v + st), "one-step-off")],
             (f"${n}$ алхам байна. Нэг алхам нь ${t} \\div {n} = {d(st)}$, ${k} \\cdot {d(st)} = {d(v)}$.", f"There are ${n}$ steps. One step is ${t} \\div {n} = {d(st)}$, and ${k} \\cdot {d(st)} = {d(v)}$."), ("Нийт хэдэн алхам байна вэ?", "How many steps are there in all?"), [f"Eq({S(v)}*{n}, {S(x)}*{k})"], fig=zoom(n, {0: "0", n: t}, {k: "A"}))


@G_.kind("modelling", 2, [("5", "0.7", ("$5$ л сүү байна. Хамгийн олондоо $0.7$ литрийн хэдэн сав дүүргэж болох вэ?", "There are $5$ L of milk. At most how many $0.7$ L jugs can be filled?"), 0), ("9.2", "1.5", ("$9.2$ м даавуу байна. Нэг хормойд $1.5$ м даавуу орно. Хамгийн олондоо хэдэн хормой оёж болох вэ?", "There are $9.2$ m of cloth. One skirt takes $1.5$ m. At most how many skirts can be made?"), 0), ("20", "3.2", ("$20$ тонн нүүрсийг нэг дор зөөнө. $3.2$ тонны даацтай машин хамгийн цөөндөө хэд хэрэгтэй вэ?", "There are $20$ tonnes of coal. At least how many $3.2$ tonne trucks are needed to carry it in one go?"), 1)])
def _(a, b, w, up):
    x, y = q(a), q(b)
    f = x // y
    n = f + up
    r = x - f * y
    return P(*w, f"${n}$",
             [(f"${f + 1 - up}$", "wrong-way", ("Үлдсэн хэсэг нэг бүтэн хэмжээнд хүрэхгүй.", "What is left is not enough for one more.") if not up else ("Үлдсэн нүүрсэнд ч машин хэрэгтэй.", "The coal that is left needs a truck too.")), (f"${n - 2 if up else n - 1}$", "one-step-off"), (f"${n + 2}$", "arith"), (f"${n + 5}$", "arith")],
             (f"${f} \\cdot {b} = {d(f*y)}$, ${d(r)}$ үлдэнэ. " + ("Үлдсэнд нь дахин нэг машин хэрэгтэй" if up else "Энэ нь дахин нэгд хүрэлцэхгүй") + f" тул хариу ${n}$.", f"${f} \\cdot {b} = {d(f*y)}$ and ${d(r)}$ is left. " + ("One more truck is needed for it" if up else "That is not enough for one more") + f", so the answer is ${n}$."), ("Үлдсэн хэсгийг юу хийх вэ гэдгийг бодоорой.", "Think about what happens to the part that is left."), [f"{f}*{S(y)} < {S(x)}", f"{f+1}*{S(y)} > {S(x)}", f"Eq({n}, {f} + {up})"])


@G_.kind("figure", 3, [((("A", "0.4", 6000), ("B", "0.5", 7000), ("C", "0.8", 11600)), 0), ((("A", "1.5", 4200), ("B", "2", 5800), ("C", "0.5", 1500)), 1), ((("A", "2.5", 9500), ("B", "0.8", 3200), ("C", "1.2", 4680)), 2)])
def _(t, g):
    G0 = [("шар тос", "butter", "кг", "kg"), ("жимсний шүүс", "fruit juice", "л", "L"), ("цагаан будаа", "rice", "кг", "kg")][g]
    u = [Q(p) / q(w) for _, w, p in t]
    i = u.index(min(u))
    tb = lambda k: table([("Савлагаа", "Pack")[k], *[f"${n}$" for n, *_ in t]], [[(f"Хэмжээ ({G0[2]})", f"Amount ({G0[3]})")[k], *[f"${w}$" for _, w, _ in t]], [("Үнэ (төгрөг)", "Price (tugriks)")[k], *[f"${big(p)}$" for *_, p in t]]])
    return P(f"Нэг төрлийн {G0[0]} гурван өөр савлагаатай зарагдаж байна.{tb(0)}Аль савлагаанд $1$ {G0[2]} нь хамгийн хямд вэ? Үсгийг нь бичээрэй.", f"The same {G0[1]} is sold in three packs.{tb(1)}In which pack is $1$ {G0[3]} cheapest? Write its letter.", f"${t[i][0]}$",
             [(f"${t[j][0]}$", "wrong-choice", (f"Энд $1$ {G0[2]} нь ${big(u[j])}$ төгрөг.", f"Here $1$ {G0[3]} costs ${big(u[j])}$ tugriks.")) for j in range(3) if j != i] + [(("бүгд адил", "all the same"), "wrong-reason", ("Нэгжийн үнийг тус бүрд нь тооцоорой.", "Work out the unit price for each pack."))],
             ("Үнийг хэмжээнд нь хуваана: " + ", ".join(f"${big(p)} \\div {w} = {big(u[j])}$" for j, (_, w, p) in enumerate(t)) + f". Хамгийн хямд нь ${t[i][0]}$.", "Divide price by amount: " + ", ".join(f"${big(p)} \\div {w} = {big(u[j])}$" for j, (_, w, p) in enumerate(t)) + f". The cheapest is ${t[i][0]}$."),
             (f"$1$ {G0[2]} хэдэн төгрөг болохыг олоорой.", f"Find the price of $1$ {G0[3]}."), [f"Eq(Min({','.join(f'{p}/{S(q(w))}' for _, w, p in t)}), {t[i][2]}/{S(q(t[i][1]))})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолтод ямар алдаа гарсныг олж, асуусан зөв хариуг бичнэ.", "Find what went wrong, then write the right answer that is asked for."),
         ("Аравтын бутархайн түгээмэл алдааг таньж засах.", "Recognise and correct the usual mistakes with decimals."),
         ("Хариу боломжтой эсэхийг ойролцоо тооцоогоор эхлээд шалгана.", "First check by estimating whether the answer is possible."))


@G.kind("find-the-mistake", 1, [("0.7", "0.12", "0.305"), ("2.6", "2.15", "2.408"), ("5.9", "5.75", "5.086")])
def _(*t):
    w = sorted(t, key=lambda x: -len(x))
    s = sorted(t, key=q, reverse=True)
    o = lambda x: "$" + " > ".join(x) + "$"
    return P(f"Марал {o(w)} гэж бичжээ. Тэр цифр олонтой тоог их гэж бодсон. Зөв дарааллыг ихээс бага руу бичээрэй.", f"Maral wrote {o(w)}. She thought that more digits make a larger number. Write the right order from largest to smallest.", o(s),
             [(o(w), "longer-larger"), (o([s[1], s[0], s[2]]), "wrong-order"), (o([s[0], s[2], s[1]]), "wrong-order"), (o([s[2], s[1], s[0]]), "wrong-order", ("Энэ нь багаас их рүү эрэмбэлсэн дараалал.", "This goes from smallest to largest."))],
             ("Мянганы орон хүртэл тэгээр гүйцээнэ: $" + " > ".join(x + "0" * (3 - len(x.split(".")[1])) for x in s) + "$.", "Fill up with zeros to the thousandths: $" + " > ".join(x + "0" * (3 - len(x.split(".")[1])) for x in s) + "$."),
             ("Эхлээд аравны орны цифрүүдийг жишээрэй.", "Compare the tenths first."), [f"{S(q(s[0]))} > {S(q(s[1]))}", f"{S(q(s[1]))} > {S(q(s[2]))}"])


@G.kind("find-the-mistake", 1, [("3.4", "2.15"), ("6.25", "1.3"), ("0.48", "7.5")])
def _(a, b):
    n = max(len(a.split(".")[1]), len(b.split(".")[1]))
    A_, B_ = int(a.replace(".", "")), int(b.replace(".", ""))
    w, s = Q(A_ + B_, 10 ** n), q(a) + q(b)
    return P(f"Билгүүн ${a} + {b} = {d(w)}$ гэж бодов. Алдааг нь олоод зөв нийлбэрийг бичээрэй.", f"Bilguun wrote ${a} + {b} = {d(w)}$. Find the mistake and write the right sum.", D(s),
             [(D(w), "not-aligned"), (D(s - 1), "carry-lost"), (D(s + q("0.1")), "arith"), (D(s * 10), "place-off")],
             (f"Цэгүүдийг биш, баруун захын цифрүүдийг зэрэгцүүлжээ. Зөв нь ${a + '0' * (n - len(a.split('.')[1]))} + {b + '0' * (n - len(b.split('.')[1]))} = {d(s)}$.", f"The right-hand digits were lined up instead of the points. The right sum is ${a + '0' * (n - len(a.split('.')[1]))} + {b + '0' * (n - len(b.split('.')[1]))} = {d(s)}$."), ("Аравны орны цифрүүд нэг баганад байна уу?", "Are the tenths in the same column?"), [f"Eq({S(q(a))} + {S(q(b))}, {S(s)})", f"Ne({S(w)}, {S(s)})"])


@G.kind("find-the-mistake", 1, [("0.2", "0.4"), ("0.3", "0.3"), ("0.6", "0.7")])
def _(a, b):
    s = q(a) * q(b)
    w = s * 10
    n = int(s * 100)
    return P(f"Анужин ${a} \\cdot {b} = {d(w)}$ гэж бодов. Энэ хариу үржигдэхүүн бүрээс их тул буруу. Зөв үржвэрийг бичээрэй.", f"Anujin wrote ${a} \\cdot {b} = {d(w)}$. This is larger than both factors, so it is wrong. Write the right product.", D(s),
             [(D(w), "place-off"), (D(s / 10), "place-off"), (D(q(a) + q(b)), "wrong-operation"), (D(n), "place-off")],
             (f"${F(a[2:], 10)} \\cdot {F(b[2:], 10)} = {F(n, 100)} = {d(s)}$.",) * 2, ("Аравны нэгийн аравны нэг нь зууны нэг.", "A tenth of a tenth is a hundredth."), [f"Eq({S(q(a))}*{S(q(b))}, {S(s)})", f"{S(w)} > Max({S(q(a))}, {S(q(b))})"])


@G.kind("find-the-mistake", 2, [("8", "0.5"), ("6", "0.2"), ("3", "0.25")])
def _(a, b):
    v, w = q(a) / q(b), q(a) * q(b)
    k = 1 / q(b)
    return P(f"Дорж ${a} \\div {b} = {d(w)}$ гэж бодов. ${d(w)} \\cdot {b}$ үржвэр нь {WD(a, 'com')} тэнцэхгүй байна. Зөв ногдворыг олоорой.", f"Dorj wrote ${a} \\div {b} = {d(w)}$. But ${d(w)} \\cdot {b}$ does not give ${a}$. Find the right quotient.", D(v),
             [(D(w), "wrong-operation", ("Хуваахын оронд үржүүлжээ.", "Multiplied instead of dividing.")), (D(v / 10), "divisor-only"), (D(v * 10), "place-off"), (D(q(a) - q(b)), "wrong-operation")],
             (f"$1$ дотор ${b}$ нь ${k}$ удаа багтана. ${a} \\cdot {k} = {d(v)}$.", f"${b}$ fits into $1$ exactly ${k}$ times. ${a} \\cdot {k} = {d(v)}$."), (f"$1$ дотор ${b}$ хэдэн удаа багтах вэ?", f"How many times does ${b}$ fit into $1$?"), [f"Eq({S(v)}*{S(q(b))}, {a})", f"Ne({S(w)}*{S(q(b))}, {a})"])


@G.kind("find-the-mistake", 2, [("3.449", 1), ("7.46", 0), ("0.6348", 2)])
def _(t, n):
    x = q(t)
    m = rnd(x, n + 1)
    w, v = rnd(m, n), rnd(x, n)
    fm = lambda y, k: f"{Decimal(dec(y)):.{k}f}"
    pl = [("бүхэл тоо хүртэл", "to the nearest whole number"), ("аравны орон хүртэл", "to the nearest tenth"), ("зууны орон хүртэл", "to the nearest hundredth")][n]
    return P(f"Номин ${t}$ тоог {pl[0]} тоймлохдоо эхлээд ${fm(m, n+1)}$, дараа нь ${fm(w, n)}$ болгов. Хоёр удаа тоймлосон нь буруу. Зөв хариуг бичээрэй.", f"To round ${t}$ {pl[1]}, Nomin first got ${fm(m, n+1)}$ and then ${fm(w, n)}$. Rounding twice is wrong. Write the right answer.", D(v),
             [(D(w), "double-round"), (D(m), "wrong-place"), (D(v - Q(1, 10 ** n)), "wrong-way"), (D(rnd(x, n + 2)) if n < 2 else D(x), "wrong-place")],
             (f"${t}$ нь {WD(fm(w, n), 'abl')} илүү {WD(fm(v, n), 'dat')} ойр. Дараагийн цифр нь ${t.split('.')[1][n]}$ тул доош тоймлоно.", f"${t}$ is nearer to ${fm(v, n)}$ than to ${fm(w, n)}$. The next digit is ${t.split('.')[1][n]}$, so round down."), ("Анхны тооны зөвхөн дараагийн цифрийг хараарай.", "Look only at the next digit of the original number."), [f"Abs({S(x)} - {S(v)}) < Abs({S(x)} - {S(w)})"])


@G.kind("find-the-mistake", 2, [("6.12", 3), ("8.24", 4), ("15.35", 5)])
def _(a, n):
    v = q(a) / n
    w = q(d(v).replace(".0", ".", 1))
    return P(f"Тэмүүлэн ${a} \\div {n} = {d(w)}$ гэж бодов. Ногдворын нэг цифрийг орхижээ. Зөв ногдворыг бичээрэй.", f"Temuulen wrote ${a} \\div {n} = {d(w)}$. One digit of the quotient is missing. Write the right quotient.", D(v),
             [(D(w), "zero-lost"), (D(v / 10), "place-off"), (D(v * 10), "place-off"), (D(int(v) + (v - int(v)) / 10), "zero-lost", ("Нэг тэг илүү бичжээ.", "There is one zero too many."))],
             (f"Аравны орны ${a.split('.')[1][0]}$ нь {W(n, 'dat')} хуваагдахгүй тул ногдворын аравны оронд $0$ бичнэ: ${d(v)}$.", f"The ${a.split('.')[1][0]}$ in the tenths is less than ${n}$, so the quotient has $0$ tenths: ${d(v)}$."), (f"Хариугаа {W(n, 'ins')} үржүүлж шалгаарай.", f"Check by multiplying the answer by ${n}$."), [f"Eq({S(v)}*{n}, {S(q(a))})", f"Ne({S(w)}*{n}, {S(q(a))})"])


@G.kind("find-the-mistake", 3, [(("0.4 \\cdot (5 - 1.8) = 0.4 \\cdot 3.2", "= 12.8", "\\approx 13"), 2, ("$0.4 \\cdot 3.2 = 1.28$. Цэгийг буруу тавьжээ.", "$0.4 \\cdot 3.2 = 1.28$. The point is in the wrong place."), ("Eq(5 - Rational(18,10), Rational(32,10))", "Ne(Rational(4,10)*Rational(32,10), Rational(128,10))")),
                                 (("9 - 2.4 \\cdot 1.5 = 6.6 \\cdot 1.5", "= 9.9", "\\approx 10"), 1, ("Үржүүлэхийг түрүүлж хийнэ: $2.4 \\cdot 1.5 = 3.6$, $9 - 3.6 = 5.4$.", "Multiply first: $2.4 \\cdot 1.5 = 3.6$ and $9 - 3.6 = 5.4$."), ("Ne(9 - Rational(24,10)*Rational(15,10), Rational(66,10)*Rational(15,10))", "Eq(Rational(66,10)*Rational(15,10), Rational(99,10))")),
                                 (("7.2 \\div 0.9 + 1.64 = 8 + 1.64", "= 9.64", "\\approx 9.7"), 3, ("$9.64$ тооны зууны орон $4$ тул аравны орон хүртэл доош тоймлоно: $9.6$.", "$9.64$ has $4$ hundredths, so to the nearest tenth it rounds down to $9.6$."), ("Eq(Rational(72,10)/Rational(9,10), 8)", "Eq(8 + Rational(164,100), Rational(964,100))", "Abs(Rational(964,100) - Rational(96,10)) < Abs(Rational(964,100) - Rational(97,10))"))])
def _(ls, i, why, ck):
    tb = lambda k: table([("Мөр", "Line")[k], ("Бодолт", "Working")[k]], [[f"${n+1}$", f"${l}$"] for n, l in enumerate(ls)])
    to = ("аравны орон хүртэл", "to the nearest tenth") if i == 3 else ("бүхэл тоо хүртэл", "to the nearest whole number")
    return P(f"Хариуг эцэст нь {to[0]} тоймложээ. Анхны алдаа аль мөрөнд гарсан бэ? Мөрийн дугаарыг бичээрэй.{tb(0)}", f"The result is rounded {to[1]} at the end. Find the first mistake and write the number of its line.{tb(1)}", f"${i}$",
             [(f"${n}$", "wrong-line") for n in (1, 2, 3) if n != i] + [(("алдаа байхгүй", "there is no mistake"), "wrong-line")], why, ("Мөр бүрийг тусад нь дахин бодож шалгаарай.", "Work out each line again on its own."), list(ck))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Өгүүлбэртэй ба холимог бодлого", "Word problems and mixed problems"),
         ("Хэдэн алхам хэрэгтэйг эхлээд тогтооно. Хариуг нэгжтэй нь бичнэ.", "Decide first how many steps are needed. Answer with units."),
         ("Үнэ, жин, замын бодлогыг аравтын бутархайгаар бодох, буцааж бодох.", "Solve problems about prices, weights and distances with decimals, and work backwards."),
         ("Хариугаа ойролцоо тооцоогоор шалгаарай.", "Check your answer with an estimate."))


@H.kind("multi-step", 2, [("1.4", 16000, 50000), ("2.5", 4800, 20000), ("0.6", 24000, 20000)])
def _(w, p, m):
    g = {16000: ("мах", "meat"), 4800: ("лууван", "carrots"), 24000: ("бяслаг", "cheese")}[p]
    c = q(w) * p
    v = m - c
    return P(f"$1$ кг {g[0]} ${big(p)}$ төгрөг. ${w}$ кг {g[0]} аваад ${big(m)}$ төгрөг өгвөл хэдэн төгрөгийн хариулт авах вэ?", f"$1$ kg of {g[1]} costs ${big(p)}$ tugriks. How much change do you get from ${big(m)}$ tugriks when you buy ${w}$ kg?", T(v),
             [(T(c), "missed-step", ("Энэ нь худалдан авалтын үнэ.", "That is what the shopping costs.")), (T(abs(m - p)), "missed-step", ("Жинг тооцоогүй байна.", "The weight was not used.")), (T(v + 1000), "arith"), (T(v + 100), "arith")],
             (f"${big(p)} \\cdot {w} = {big(c)}$, ${big(m)} - {big(c)} = {big(v)}$ төгрөг.", f"${big(p)} \\cdot {w} = {big(c)}$ and ${big(m)} - {big(c)} = {big(v)}$ tugriks."), (f"${w}$ кг {g[0]} хэдэн төгрөг болох вэ?", f"How much do ${w}$ kg cost?"), [f"Eq({S(q(w))}*{p} + {v}, {m})"])


@H.kind("figure", 2, [(("1.8", "4.6", "7.5", "5.2"), "sum"), (("2.4", "5.1", "6.8", "3.9"), "diff"), (("1.5", "3.7", "6.2", "4.8"), "gap")])
def _(t, w):
    v = [q(x) for x in t]
    nm = [("5 сар", "May"), ("6 сар", "June"), ("7 сар", "July"), ("8 сар", "August")]
    f = tuple({"mode": "barChart", "barChart": {"categories": [{"label": nm[j][k], "value": float(v[j])} for j in range(4)], "step": 2, "unit": ("см", "cm")[k]}} for k in (0, 1))
    if w == "sum":
        s, sm, se = sum(v), "Дөрвөн сард нийт хэдэн сантиметр хур тунадас орсон бэ?", "How many centimetres of rain fell in the four months altogether?"
        bad = [(s - v[0], "missed-one"), (s - 1, "carry-lost"), (s + 1, "carry-lost"), (max(v), "one-part-only")]
        ex = " + ".join(t) + f" = {d(s)}"
        ck = f"Eq({' + '.join(S(x) for x in v)}, {S(s)})"
    elif w == "diff":
        s, sm, se = max(v) - min(v), "Хамгийн их ба хамгийн бага сарын хур тунадас хэдэн сантиметрээр зөрөх вэ?", "By how many centimetres do the wettest and the driest month differ?"
        bad = [(max(v) + min(v), "wrong-operation"), (max(v) - sorted(v)[1], "wrong-choice", ("Хамгийн бага сарыг дахин хараарай.", "Look again for the driest month.")), (s + 1, "carry-lost"), (sorted(v)[2] - min(v), "wrong-choice", ("Хамгийн их сарыг дахин хараарай.", "Look again for the wettest month."))]
        ex = f"{d(max(v))} - {d(min(v))} = {d(s)}"
        ck = f"Eq(Max({','.join(S(x) for x in v)}) - Min({','.join(S(x) for x in v)}), {S(s)})"
    else:
        s, sm, se = q("20") - sum(v), "Есдүгээр сарыг оруулаад таван сарын нийт хур тунадас $20$ см болно. Есдүгээр сард хэдэн сантиметр хур тунадас орох вэ?", "With September the total for five months is $20$ cm. How many centimetres fall in September?"
        bad = [(sum(v), "missed-step", ("Энэ нь дөрвөн сарын нийлбэр.", "That is the total of the four months.")), (s + 1, "carry-lost"), (q("20") - max(v), "missed-one", ("Зөвхөн долоон сарыг хассан байна. Дөрвөн сарыг бүгдийг нь хасна.", "Only July was subtracted. Subtract all four months.")), (s + q("0.1"), "arith")]
        ex = " + ".join(t) + f" = {d(sum(v))}$, $20 - {d(sum(v))} = {d(s)}"
        ck = f"Eq({' + '.join(S(x) for x in v)} + {S(s)}, 20)"
    return P(f"Диаграмм сар бүрийн хур тунадсыг харуулна. {sm}", f"The chart shows the rainfall of each month. {se}", U(s, "см", "cm"), [(U(b[0], "см", "cm"), *b[1:]) for b in bad],
             (f"${ex}$ см.", f"${ex}$ cm."), ("Шаардлагатай утгуудыг баганын дээрээс уншаарай.", "Read the values you need above the bars."), [ck], fig=f)


@H.kind("multi-step", 2, [("8.5", 240), ("7.5", 360), ("9.2", 150)])
def _(r, km):
    v = q(r) * km / 100
    u = lambda x: U(x, "л", "L")
    return P(f"Машин $100$ км замд ${r}$ л бензин зарцуулдаг. ${km}$ км явахад хэдэн литр бензин зарцуулах вэ?", f"A car uses ${r}$ L of petrol for $100$ km. How many litres does it use for ${km}$ km?", u(v),
             [(u(v * 10), "place-off"), (u(v / 10), "place-off"), (u(q(r) + Q(km, 100)), "wrong-operation"), (u(q(r) * (km // 100)), "missed-one", ("Бүтэн зуун километрийг л тооцжээ.", "Only the full hundreds of kilometres were counted."))],
             (f"${km} \\div 100 = {d(Q(km, 100))}$, ${r} \\cdot {d(Q(km, 100))} = {d(v)}$ л.", f"${km} \\div 100 = {d(Q(km, 100))}$ and ${r} \\cdot {d(Q(km, 100))} = {d(v)}$ L."), (f"${km}$ км нь $100$ км-ээс хэд дахин урт вэ?", f"How many times longer is ${km}$ km than $100$ km?"), [f"Eq({S(q(r))}*{km}/100, {S(v)})"])


@H.kind("reverse", 2, [("0.4", "+", "1.3", "3.3"), ("1.5", "-", "0.8", "5.2"), ("0.2", "+", "0.45", "1.05")])
def _(k, o, c, r):
    K, c_, R = q(k), q(c), q(r)
    b = R - c_ if o == "+" else R + c_
    x = b / K
    w = ("нэмэхэд", "added", "-") if o == "+" else ("хасахад", "subtracted", "+")
    return P(f"Нэг тоог {WD(k, 'ins')} үржүүлээд, дараа нь {WD(c, 'acc')} {w[0]} ${r}$ гарав. Анхны тоог олоорой.", f"A number was multiplied by ${k}$, then ${c}$ was {w[1]}, and the result was ${r}$. Find the number.", D(x),
             [(D(b), "missed-step"), (D(b * K), "wrong-operation", ("Үржүүлэхийг хуваах үйлдлээр буцаана.", "Undo the multiplication by dividing.")), (D((R + c_ if o == "+" else R - c_) / K), "wrong-operation", ("Сүүлийн үйлдлийг урвуу үйлдлээр нь буцаана.", "Undo the last step with the opposite operation.")), (D(x * 10), "place-off"), (D(x / 10), "place-off")],
             (f"Буцааж бодно: ${r} {w[2]} {c} = {d(b)}$, ${d(b)} \\div {k} = {d(x)}$.", f"Work backwards: ${r} {w[2]} {c} = {d(b)}$, then ${d(b)} \\div {k} = {d(x)}$."), ("Хамгийн сүүлд хийсэн үйлдлээс эхэлж буцаагаарай.", "Undo the last operation first."), [f"Eq({S(x)}*{S(K)} {o} {S(c_)}, {S(R)})"])


@H.kind("multi-step", 2, [("3.7", "0.5", 8), ("2.95", "0.25", 6), ("5.1", "0.6", 10)])
def _(t, e, n):
    g = {8: ("аяга", "cups", "тай"), 6: ("ном", "books", "той"), 10: ("шил чанамал", "jars of jam", "тай")}[n]
    x, y = q(t), q(e)
    v = (x - y) / n
    u = lambda z: U(z, "кг", "kg")
    return P(f"Дотроо ижил ${n}$ {g[0]}{g[2]} хайрцаг ${t}$ кг жинтэй. Хоосон хайрцаг ${e}$ кг. Нэг {g[0]} хэдэн кг жинтэй вэ?", f"A box with ${n}$ equal {g[1]} weighs ${t}$ kg. The empty box weighs ${e}$ kg. How many kilograms does one of the {g[1]} weigh?", u(v),
             [(u(x - y), "missed-step", ("Энэ нь бүгдийнх нь жин.", "That is the weight of all of them.")), (u((x + y) / n), "wrong-operation", ("Хайрцгийн жинг нэмэх биш, хасна.", "Take the box away, do not add it.")), (u(v / 10), "place-off"), (u(v * 10), "place-off"), (u(x / n), "missed-step")],
             (f"${t} - {e} = {d(x-y)}$, ${d(x-y)} \\div {n} = {d(v)}$ кг.", f"${t} - {e} = {d(x-y)}$ and ${d(x-y)} \\div {n} = {d(v)}$ kg."), ("Хайрцаггүйгээр хэдэн кг вэ?", "How much is it without the box?"), [f"Eq({n}*{S(v)} + {S(y)}, {S(x)})"])


@H.kind("multi-step", 2, [("6.5", "-", "1.5", "\\cdot", "0.4"), ("2.4", "+", "3.6", "\\div", "0.6"), ("7.2", "-", "2.7", "\\div", "0.9")])
def _(a, p, b, m, c):
    x, y, z = q(a), q(b), q(c)
    t = y * z if m == "\\cdot" else y / z
    g = lambda i, j: i + j if p == "+" else i - j
    s = g(x, t)
    k = g(x, y) * z if m == "\\cdot" else g(x, y) / z
    return P(f"Бодоорой: ${a} {p} {b} {m} {c}$.", f"Work out ${a} {p} {b} {m} {c}$.", D(s),
             [(D(k), "order-of-operations"), (D(t), "missed-step"), (D(g(x, y)), "missed-step"), (D(x + t if p == "-" else abs(x - t)), "wrong-operation"), (D(g(x, t / 10)), "place-off")],
             (f"${b} {m} {c} = {d(t)}$, ${a} {p} {d(t)} = {d(s)}$.",) * 2, ("Аль үйлдлийг түрүүлж хийх вэ?", "Which operation comes first?"), [f"Eq({S(x)} {p} {S(y)}{'*' if m[1] == 'c' else '/'}{S(z)}, {S(s)})"])


@H.kind("figure", 3, [(("0.85", "1.2", "0.65", "2.4"), "3", "4"), (("1.3", "0.45", "2.25", "0.9"), "2", "2.5"), (("0.7", "1.55", "1.8", "0.35"), "2.5", "2.4")])
def _(ws, n, lim):
    w = [q(x) for x in ws]
    it = [("Гурил", "Flour"), ("Алим", "Apples"), ("Будаа", "Rice"), ("Төмс", "Potatoes")]
    pk = {"3": (0, 1, 2), "2": (0, 1, 3), "2.5": (1, 3)}[n]
    L_ = q(lim)
    tot = sum(w[i] for i in pk)
    v = L_ - tot
    tb = lambda k: table([("Бараа", "Item")[k], *[c[k] for c in it]], [[("Жин (кг)", "Weight (kg)")[k], *[f"${x}$" for x in ws]]])
    nm = [", ".join(it[i][k].lower() for i in pk) for k in (0, 1)]
    nm[1] = " and ".join(nm[1].rsplit(", ", 1))
    if v < 0:
        v = -v
    u = lambda z: U(z, "кг", "kg")
    more = L_ > tot
    q_ = ("дахин хэдэн кг ачаа хийж болох вэ", "how many more kilograms fit") if more else ("даацаас хэдэн кг-аар хэтрэх вэ", "by how many kilograms is it overloaded")
    return P(f"Уутны даац ${lim}$ кг.{tb(0)}Уутанд {nm[0]} хийвэл {q_[0]}?", f"A bag can carry ${lim}$ kg.{tb(1)}If the {nm[1]} are put in, {q_[1]}?", u(v),
             [(u(tot), "missed-step", ("Энэ нь хийсэн барааны нийт жин.", "That is the total weight of the items.")), (u(v + 1), "carry-lost"), (u(v + q("0.1")), "arith"), (u(abs(L_ - tot + w[pk[0]])), "missed-one")],
             (f"${' + '.join(ws[i] for i in pk)} = {d(tot)}$, ${lim if more else d(tot)} - {d(tot) if more else lim} = {d(v)}$ кг.", f"${' + '.join(ws[i] for i in pk)} = {d(tot)}$ and ${lim if more else d(tot)} - {d(tot) if more else lim} = {d(v)}$ kg."), ("Уутанд хийх барааны нийт жинг олоорой.", "Find the total weight of what goes in."), [f"Eq(Abs({S(L_)} - ({' + '.join(S(w[i]) for i in pk)})), {S(v)})"])


@H.kind("explain", 3, [("Аравтын бутархайн төгсгөлд тэг нэмж бичихэд тооны утга өөрчлөгдөхгүй", "Writing a zero at the end of a decimal does not change its value", 1, "0.5 = 0.50", "Eq(Rational(5,10), Rational(50,100))"),
                       ("Хоёр аравтын бутархайн нийлбэр хэзээ ч бүхэл тоо болохгүй", "The sum of two decimals is never a whole number", 0, "1.4 + 2.6 = 4", "Eq(Rational(14,10) + Rational(26,10), 4)"),
                       ("Цэгийн ард олон цифртэй тоо үргэлж их байдаг", "The number with more digits after the point is always larger", 0, "0.125 < 0.3", "Rational(125,1000) < Rational(3,10)")])
def _(mn, en, yes, ex, ck):
    y, n = ("Тийм", "Yes"), ("Үгүй", "No")
    a, b = (y, n) if yes else (n, y)
    w = (f"Нэмсэн орон нь хоосон тул утга хэвээр үлдэнэ. Жишээ нь ${ex}$.", f"The added place is empty, so the value stays. For example ${ex}$.") if yes else (f"Нэг эсрэг жишээ хангалттай: ${ex}$.", f"One example against it is enough: ${ex}$.")
    return P(f"Ганаа «{mn}» гэв. Энэ үнэн үү? Жишээгээр шалгаад «Тийм» эсвэл «Үгүй» гэж бичээрэй.", f"Ganaa says: “{en}.” Is this true? Test it with examples and write “Yes” or “No”.", a,
             [(b, "wrong-reason", ("Хэд хэдэн өөр жишээгээр шалгаарай.", "Test it with several different examples.")), (("Зөвхөн нэгээс бага тоонд", "Only for numbers less than one"), "wrong-reason"), (("Мэдэх боломжгүй", "It cannot be known"), "wrong-reason")],
             w, ("Энгийн хоёр, гурван жишээ авч үзээрэй.", "Try two or three simple examples."), [ck])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхамтай, арга олж бодох бодлого.", "Stretch problems that need a plan and several steps."),
         ("Аравтын бутархайн мэдлэгээ шинэ нөхцөлд ашиглах.", "Use what you know about decimals in new situations."),
         ("Зураг зурах, эсвэл хэд хэдэн тоогоор туршиж үзэх нь тусална.", "Draw a picture, or try a few numbers first."))


@X.kind("reverse", 4, [("4.2",), ("7.5",), ("12.6",)])
def _(a):
    x = q(a)
    g = 9 * x
    return P(f"Цэгийн ард нэг цифртэй тоог хуулж бичихдээ аравтын цэгийг нь орхижээ. Ингэхэд тоо {WD(g, 'ins')} ихэссэн. Анхны тоог олоорой.", f"A number with one decimal place was copied without its point. This made it larger by ${d(g)}$. Find the original number.", D(x),
             [(D(g / 10), "wrong-operation", ("Тоо арав дахин ихсэхэд нэмэгдсэн хэсэг нь есөн ижил хэсэг.", "When a number becomes ten times larger, it grows by nine equal parts.")), (D(x * 10), "missed-step", ("Энэ нь цэггүй бичсэн тоо.", "That is the number without its point.")), (D(x + 1), "arith"), (D(x / 10), "place-off")],
             (f"Цэггүй тоо арав дахин их. Ялгаа нь анхны тооны $10 - 1 = 9$ дахин: ${d(g)} \\div 9 = {a}$.", f"Without the point it is ten times larger. The difference is $10 - 1 = 9$ times the original: ${d(g)} \\div 9 = {a}$."), ("Цэгийг орхиход тоо хэд дахин ихсэх вэ?", "How many times larger does a number become without its point?"), [f"Eq(10*{S(x)} - {S(x)}, {S(g)})"])


@X.kind("multi-step", 4, [("1.35", "0.85"), ("2.6", "1.45"), ("0.92", "0.56")])
def _(f, h):
    x, y = q(f), q(h)
    half = x - y
    v = y - half
    u = lambda z: U(z, "кг", "kg")
    return P(f"Дүүрэн зөгийн балтай сав ${f}$ кг. Балны талыг хэрэглэсний дараа савтайгаа ${h}$ кг болов. Хоосон сав хэдэн кг вэ?", f"A jar full of honey weighs ${f}$ kg. After half of the honey is used, the jar and honey weigh ${h}$ kg. How much does the empty jar weigh?", u(v),
             [(u(half), "missed-step", ("Энэ нь балны талын жин.", "That is the weight of half the honey.")), (u(2 * half), "missed-step", ("Энэ нь бүх балны жин.", "That is the weight of all the honey.")), (u(x / 2), "wrong-operation", ("Савны жин хагасалдаггүй.", "The jar itself does not get halved.")), (u(v + q("0.1")), "arith")],
             (f"Балны тал нь ${f} - {h} = {d(half)}$ кг. Нөгөө талыг нь хасахад ${h} - {d(half)} = {d(v)}$ кг.", f"Half the honey is ${f} - {h} = {d(half)}$ kg. Take away the other half: ${h} - {d(half)} = {d(v)}$ kg."), ("Хэрэглэсэн бал хэдэн кг вэ?", "How much did the used honey weigh?"), [f"Eq({S(v)} + 2*{S(half)}, {S(x)})", f"Eq({S(v)} + {S(half)}, {S(y)})"])


@X.kind("compare", 5, [((1, 2, 3, 4),), ((2, 3, 5, 6),), ((1, 4, 5, 7),)])
def _(c):
    pr = {}
    for a, b, e, f in permutations(c):
        pr[Q(10 * a + b, 10) * Q(10 * e + f, 10)] = (a, b, e, f)
    o = sorted(pr, reverse=True)
    v = o[0]
    a, b, e, f = max((pr[v], pr[v][2:] + pr[v][:2]))
    cs = ",\\ ".join(map(str, c))
    return P(f"$\\square.\\square \\cdot \\square.\\square$ үржвэрт ${cs}$ цифр бүрийг нэг удаа тавина. Гарч болох хамгийн их үржвэрийг олоорой.", f"Put each of the digits ${cs}$ once in $\\square.\\square \\cdot \\square.\\square$. Find the largest possible product.", D(v),
             [(D(o[1]), "wrong-order", ("Ойрхон боловч хамгийн их нь биш. Аравны орны цифрүүдийг сольж үзээрэй.", "Close, but not the largest. Try swapping the tenths.")), (D(o[2]), "wrong-order"), (D(v * 10), "place-off"), (D(o[-1]), "wrong-order", ("Энэ нь хамгийн бага үржвэр.", "That is the smallest product."))],
             (f"Том хоёр цифр бүхэл хэсэгт байна. Хоёр боломжийг жишнэ: ${a}.{b} \\cdot {e}.{f} = {d(v)}$, ${a}.{f} \\cdot {e}.{b} = {d(Q(10*a+f, 10)*Q(10*e+b, 10))}$.", f"The two largest digits go in the whole parts. Compare the two ways: ${a}.{b} \\cdot {e}.{f} = {d(v)}$ and ${a}.{f} \\cdot {e}.{b} = {d(Q(10*a+f, 10)*Q(10*e+b, 10))}$."),
             ("Хамгийн том хоёр цифрийг хаана тавих вэ?", "Where should the two largest digits go?"), [f"Eq(Max({','.join(S(x) for x in o)}), {S(v)})"])


PARTS = [A, B, C, E_, M_, G_, G, H, X]
