# -*- coding: utf-8 -*-
"""Grade 6 · Fractions.

Skill: rewrite fractions as equal ones, compare them, add, subtract, multiply
and divide them (mixed numbers too), and pick the operation a story needs.
What goes wrong: the same number is added to top and bottom, tops and bottoms
are added separately, the larger denominator is called the larger fraction,
whole and fraction parts are multiplied separately, the wrong fraction is
flipped, a part of the rest is taken of the whole.
Can do it: solves a story with two or three fraction steps, works backwards,
and judges from the size of the numbers whether an answer can be right.
"""
from math import sqrt

from bank_kit import F, Part, S, W, WHY, _suffix, ang, big, geo_fig, nline, polygon, rat, seg, table
from bank_kit import P as _P
from sympy import Rational as Q
from sympy import ilcm

UNIT, PREFIX = "fractions", "g6-fr"
TITLE = ("Бутархай", "Fractions")
BLURB = ("Тэнцүү бутархай, бутархай жиших, холимог тоо, бутархайн дөрвөн үйлдэл, өгүүлбэртэй бодлого.",
         "Equal fractions, comparing, mixed numbers, the four operations on fractions, and word problems.")
MASTERY = {
    "skill": ("Бутархайг хурааж, жишиж, дөрвөн үйлдлийг хийнэ. Өгүүлбэртэй бодлогод тохирох үйлдлийг олж хэрэглэнэ.",
              "Simplify and compare fractions, carry out the four operations, and find the operation a story needs."),
    "mistakes": [
        ("Хүртвэр, хуваарь дээр ижил тоо нэмбэл бутархай өөрчлөгдөхгүй гэж бодох.", "Thinking a fraction stays the same when one number is added to top and bottom."),
        ("Хүртвэрийг хүртвэртэй, хуваарийг хуваарьтай нэмэх.", "Adding tops together and bottoms together."),
        ("Хуваарь нь том бутархайг их гэж үзэх.", "Taking the fraction with the larger denominator as the larger one."),
        ("Холимог тоог үржүүлэхдээ бүхэл ба бутархай хэсгийг тус тусад нь үржүүлэх.", "Multiplying the whole parts and the fraction parts separately."),
        ("Хуваахдаа хуваагчийн оронд хуваагдагчийг урвуулах.", "Flipping the first fraction instead of the divisor."),
        ("Үлдсэн хэсгээс авах ёстой бутархайг бүхлээс авах.", "Taking a fraction of the whole when it is a fraction of the rest."),
    ],
    "canDo": ("Хоёр, гурван алхамтай бутархайн бодлогыг бодож, буцааж шалгаж, хариу нь боломжтой эсэхийг үнэлнэ.",
              "Solve a fraction problem with two or three steps, work backwards, and judge whether an answer is possible."),
}
WHY.update({
    "other-part": ("Энэ нь үлдсэн хэсэг.", "That is the other part."),
    "part-to-part": ("Хуваарьт бүх хэсгийн тоо орно.", "The bottom counts all the parts."),
    "upside-down": ("Хүртвэр, хуваарийг сольжээ.", "Top and bottom are swapped."),
    "added-same": ("Хүртвэр, хуваарьт ижил тоо нэмж болохгүй, ижил тоогоор үржүүлнэ.", "Do not add the same number to top and bottom. Multiply both by it."),
    "one-side-only": ("Хүртвэр, хуваарийг хоёуланг нь ижил тоогоор үржүүлнэ.", "Multiply both the top and the bottom."),
    "tops-and-bottoms": ("Хүртвэрүүдийг, хуваариудыг тус тусад нь нэмж, хасаж болохгүй. Ерөнхий хуваарь олно.", "Tops and bottoms are not added or subtracted separately. Find a common denominator."),
    "bigger-denominator": ("Хуваарь том байх тусам нэг хэсэг нь жижиг.", "The larger the denominator, the smaller each part."),
    "not-common": ("Энэ нь хоёр хуваарьт хоёуланд нь хуваагдахгүй.", "This is not divisible by both denominators."),
    "not-least": ("Энэ нь ерөнхий хуваарь мөн, гэхдээ хамгийн бага нь биш.", "This is a common denominator, but not the least one."),
    "one-step-off": ("Нэг алхмаар зөрсөн байна.", "One step out."),
    "wrong-whole": ("Бүхэл хэсгийг дахин шалгаарай.", "Check the whole-number part again."),
    "whole-part-lost": ("Бүхэл хэсгийг орхижээ.", "The whole-number part is left out."),
    "no-regroup": ("Бутархай хэсгийг хасахын тулд нэг бүхлийг задлах хэрэгтэй.", "One whole has to be broken up before the fraction parts can be subtracted."),
    "parts-separately": ("Холимог тоог эхлээд бутархай болгоно. Хэсгүүдийг тус тусад нь үржүүлж болохгүй.", "Turn mixed numbers into fractions first. The parts cannot be multiplied separately."),
    "wrong-operation": ("Өөр үйлдэл хийжээ.", "A different operation was used."),
    "flip-wrong": ("Зөвхөн хуваагчийг урвуулна.", "Only the divisor is flipped."),
    "not-flipped": ("Хуваагчийг урвуулаагүй байна.", "The divisor was not flipped."),
    "missed-step": ("Бодолт дутуу байна. Дараагийн алхмыг хийгээрэй.", "The work stops too early. One more step is needed."),
    "wrong-base": ("Бутархайг буруу хэмжээнээс авчээ.", "The fraction was taken of the wrong amount."),
    "one-part-only": ("Энэ нь зөвхөн нэг хэсэг.", "That is only one part."),
    "order-of-operations": ("Үйлдлийн дараалал зөрчигдсөн байна.", "The order of operations was broken."),
    "wrong-order": ("Дараалал буруу байна.", "The order is wrong."),
    "missed-one": ("Нэгийг нь орхижээ.", "One of them is missing."),
    "wrong-choice": ("Бүгдийг ижил хуваарьтай болгоод жишээрэй.", "Give them all the same denominator, then compare."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-line": ("Мөр бүрийг өмнөхтэй нь харьцуулж шалгаарай.", "Check each line against the one before it."),
    "wrong-reason": ("Энэ дүгнэлт өгөгдсөнөөс гарахгүй.", "That does not follow from what is given."),
})


# --- helpers ---------------------------------------------------------------
def P(mn, en, ans, wrong, why, hint, check, fig=None):
    return _P(mn, en, ans, [w for w in wrong if w[0] is not None], why, hint, check, fig)


def mix(v):
    """A mixed number when the value is above one: 11/8 -> 1\\frac{3}{8}."""
    v = Q(v)
    w = v.p // v.q
    return rat(v) if v.q == 1 or w == 0 else f"{w}{F(v.p % v.q, v.q)}"


def imp(v):
    """Always top over bottom: 11/8 -> \\frac{11}{8}."""
    v = Q(v)
    return str(v.p) if v.q == 1 else F(v.p, v.q)


def M(v):
    """An answer or a wrong answer; None (dropped) when it is not positive."""
    return f"${mix(v)}$" if Q(v) > 0 else None


def U(v, mn, en):
    return (f"${mix(v)}$ {mn}", f"${mix(v)}$ {en}") if Q(v) > 0 else None


def T(v):
    v = Q(v)
    return (f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks") if v > 0 and v.q == 1 else None


def WF(v, case):
    """A fraction with its ending; it is read numerator last: 2/3 «гуравны хоёр»."""
    v = Q(v)
    return f"${mix(v)}$-{_suffix(v.p % v.q or v.p // v.q, case)}"


def over(v, n):
    """v written with denominator n, not simplified."""
    return F(int(Q(v) * n), n)


def txt(v):
    """A length inside a drawing: plain text."""
    v = Q(v)
    w = v.p // v.q
    return str(w) if v.q == 1 else (f"{w} " if w else "") + f"{v.p % v.q}/{v.q}"


GREY = "#9aa3af"


def bars(rows, cuts=None):
    """Strips of equal length, one whole each: rows = [(shaded, parts)]."""
    pts, obj = {}, []
    for r, (k, d) in enumerate(rows):
        y = -2.6 * r
        x = lambda i: 12 * i / d
        pts.update({f"{r}a": (0, y), f"{r}b": (12, y), f"{r}c": (12, y + 1.7), f"{r}d": (0, y + 1.7), f"{r}e": (x(k), y), f"{r}f": (x(k), y + 1.7)})
        obj.append(polygon(f"{r}a", f"{r}e", f"{r}f", f"{r}d", color="accent", fill=True))
        obj.append(polygon(f"{r}a", f"{r}b", f"{r}c", f"{r}d"))
        for i in range(1, d):
            pts[f"{r}s{i}"], pts[f"{r}t{i}"] = (x(i), y), (x(i), y + 1.7)
            obj.append(seg(f"{r}s{i}", f"{r}t{i}"))
    return geo_fig(pts, obj, height=70 if len(rows) == 1 else 120)


def cells(c, r, rects, size=1.0, height=150):
    """A grid of c by r cells; rects = [(x0, y0, x1, y1, colour)] are shaded."""
    pts, obj = {"a": (0, 0), "b": (c * size, 0), "c": (c * size, r * size), "d": (0, r * size)}, []
    for n, (x0, y0, x1, y1, col) in enumerate(rects):
        pts.update({f"p{n}": (x0 * size, y0 * size), f"q{n}": (x1 * size, y0 * size), f"r{n}": (x1 * size, y1 * size), f"s{n}": (x0 * size, y1 * size)})
        obj.append(polygon(f"p{n}", f"q{n}", f"r{n}", f"s{n}", color=col, fill=True))
    obj.append(polygon("a", "b", "c", "d"))
    for i in range(1, c):
        pts[f"u{i}"], pts[f"v{i}"] = (i * size, 0), (i * size, r * size)
        obj.append(seg(f"u{i}", f"v{i}"))
    for j in range(1, r):
        pts[f"w{j}"], pts[f"z{j}"] = (0, j * size), (c * size, j * size)
        obj.append(seg(f"w{j}", f"z{j}"))
    return geo_fig(pts, obj, height=height)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Тэнцүү бутархай ба холимог тоо", "Equal fractions and mixed numbers"),
         ("Хүртвэр, хуваарийг ижил тоогоор үржүүлж эсвэл хуваахад бутархайн утга өөрчлөгдөхгүй.", "Multiplying or dividing the top and bottom by the same number keeps the value."),
         ("Тэнцүү бутархай олох, хураах, зурагнаас бутархай унших.", "Find equal fractions, simplify, and read fractions from pictures."),
         ("Хүртвэр, хуваарийг хоёуланг нь хуваадаг хамгийн их тоонд хуваана.", "Divide top and bottom by the largest number that goes into both."))


@A.kind("figure", 1, [(6, 8), (4, 10), (9, 12)])
def _(k, d):
    v = Q(k, d)
    return P("Зурвасын будсан хэсгийг хураасан бутархайгаар бичээрэй.", "Write the shaded part of the strip as a fraction in simplest form.", M(v),
             [(M(1 - v), "other-part", ("Энэ нь будаагүй хэсэг.", "That is the part not shaded.")), (M(Q(k, d - k)), "part-to-part"), (M(1 / v), "upside-down"), (M(Q(1, k)), "one-part-only")],
             (f"Нийт ${d}$ хэсгээс ${k}$ нь будагдсан: ${F(k, d)} = {rat(v)}$.", f"${k}$ of the ${d}$ parts are shaded: ${F(k, d)} = {rat(v)}$."),
             ("Нийт хэсгийг, дараа нь будсан хэсгийг тоолоорой.", "Count all the parts, then the shaded ones."), [f"Eq(Rational({k},{d}), {S(v)})"], fig=bars([(k, d)]))


@A.kind("reverse", 1, [(2, 3, 12, 10), (3, 4, 20, 9), (5, 6, 24, 15)])
def _(a, b, c, d):
    x, y = a * c // b, b * d // a
    o = lambda p, q: f"${p},\\ {q}$"
    return P(f"${F(a, b)} = {F(chr(92) + 'square', c)} = {F(d, chr(92) + 'triangle')}$. $\\square$, $\\triangle$ хоёрын оронд байх тоог дарааллаар нь бичээрэй.",
             f"${F(a, b)} = {F(chr(92) + 'square', c)} = {F(d, chr(92) + 'triangle')}$. Write the numbers for $\\square$ and $\\triangle$, in that order.", o(x, y),
             [(o(a + c - b, b + d - a), "added-same"), (o(x, b + d - a), "added-same"), (o(a, b), "one-side-only"), (o(a + c - b, y), "added-same")],
             (f"${c} \\div {b} = {c//b}$ тул $\\square = {a} \\cdot {c//b} = {x}$. ${d} \\div {a} = {d//a}$ тул $\\triangle = {b} \\cdot {d//a} = {y}$.", f"${c} \\div {b} = {c//b}$, so $\\square = {a} \\cdot {c//b} = {x}$. ${d} \\div {a} = {d//a}$, so $\\triangle = {b} \\cdot {d//a} = {y}$."),
             ("Хуваарь хэд дахин ихэссэн бэ?", "How many times larger did the denominator become?"), [f"Eq(Rational({x},{c}), Rational({a},{b}))", f"Eq(Rational({d},{y}), Rational({a},{b}))"])


@A.kind("modelling", 1, [(45,), (24,), (50,)])
def _(m):
    v = Q(m, 60)
    return P(f"${m}$ минут нь нэг цагийн хэдий хэсэг вэ? Хураасан бутархайгаар бичээрэй.", f"What fraction of an hour is ${m}$ minutes? Write it in simplest form.", M(v),
             [(M(Q(m, 100)), "wrong-base", ("Нэг цаг $60$ минут, $100$ биш.", "An hour has $60$ minutes, not $100$.")), (M(1 - v), "other-part"), (M(1 / v), "upside-down"), (M(Q(1, m)), "arith")],
             (f"${F(m, 60)} = {rat(v)}$.",) * 2, ("Нэг цагт хэдэн минут байдаг вэ?", "How many minutes are there in an hour?"), [f"Eq({S(v)}*60, {m})"])


@A.kind("compare", 2, [(((4, 6), (10, 15), (6, 8), (14, 21)), 2), (((12, 25), (6, 10), (9, 15), (15, 25)), 0), (((9, 12), (15, 20), (21, 28), (10, 16)), 3)])
def _(fs, i):
    show = ",\\ ".join(F(*f) for f in fs)
    v = Q(*fs[i - 1])
    return P(f"${show}$ бутархайнуудын гурав нь хоорондоо тэнцүү. Үлдсэн нэгийг нь бичээрэй.", f"Three of the fractions ${show}$ are equal. Write the one that is different.", f"${F(*fs[i])}$",
             [(f"${F(*f)}$", "arith", (f"Энэ нь ${rat(v)}$ бутархайтай тэнцүү.", f"This equals ${rat(v)}$.")) for f in fs if f is not fs[i]],
             (f"Гурав нь ${rat(v)}$ болж хураагдана, харин ${F(*fs[i])} {'= ' + rat(Q(*fs[i])) if Q(*fs[i]).q != fs[i][1] else chr(92) + 'ne ' + rat(v)}$.", f"Three of them simplify to ${rat(v)}$, but ${F(*fs[i])} {'= ' + rat(Q(*fs[i])) if Q(*fs[i]).q != fs[i][1] else chr(92) + 'ne ' + rat(v)}$."),
             ("Бүгдийг хурааж үзээрэй.", "Simplify each one."), [f"Eq(Rational{f}, {S(v)})" for f in fs if f is not fs[i]] + [f"Ne(Rational{fs[i]}, {S(v)})"])


@A.kind("figure", 2, [(0, 3, 6, Q(5, 3)), (1, 4, 4, Q(5, 2)), (2, 5, 6, Q(10, 3))])
def _(lo, hi, d, v):
    w = v.p // v.q
    k = int((v - w) * d)
    return P("$A$ цэгт харгалзах тоог холимог тоогоор бичээрэй. Бутархайг нь хураана.", "Write the number at $A$ as a mixed number in simplest form.", M(v),
             [(M(v + 1), "wrong-whole"), (M(v + Q(1, d)), "one-step-off"), (M(w + Q(k, d + 1)), "arith", ("Зураасыг биш, хоорондох зайг тоолно.", "Count the gaps, not the marks.")), (M(v - w), "whole-part-lost")],
             (f"Нэг нэгжийг ${d}$ тэнцүү хэсэгт хуваажээ. $A$ нь ${w}$-ийн баруун талд ${k}$ алхам: ${w}{F(k, d)} = {mix(v)}$.".replace(f"${w}$-ийн", W(w, "gen")), f"Each unit is cut into ${d}$ equal parts. $A$ is ${k}$ steps to the right of ${w}$: ${w}{F(k, d)} = {mix(v)}$."),
             ("Хоёр бүхэл тооны хооронд хэдэн алхам байна вэ?", "How many steps are there between two whole numbers?"), [f"Eq({w} + Rational({k},{d}), {S(v)})"], fig=nline(lo, hi, d, [("A", v)]))


@A.kind("figure", 2, [(4, 3, 5, Q(2, 3)), (5, 3, 4, Q(3, 5)), (4, 4, 3, Q(5, 8))])
def _(c, r, k, t):
    n = c * r
    x = int(n * t) - k
    full = k // c
    rects = [(0, r - full, c, r, "accent")] * (full > 0) + [(0, r - full - 1, k % c, r - full, "accent")] * (k % c > 0)
    return P(f"Дүрсийн ${rat(t)}$ хэсэг нь будсан байхын тулд нэмж хэдэн нүд будах вэ?", f"How many more squares must be shaded so that ${rat(t)}$ of the figure is shaded?", f"${x}$",
             [(f"${x + k}$", "missed-step", ("Энэ нь будсан байх ёстой нийт нүдний тоо. Аль хэдийн будсаныг хасна.", "That is how many should be shaded in all. Take away those already shaded.")), (f"${n - k}$", "other-part", ("Энэ нь одоо будаагүй бүх нүдний тоо.", "That is all the squares not shaded now.")), (f"${abs(t.p - k) if abs(t.p - k) not in (0, x) else x + 1}$", "arith"), (f"${x + 2}$", "arith")],
             (f"${n}$ нүдний ${rat(t)}$ хэсэг нь ${x+k}$ нүд. ${k}$ нь будсан тул ${x+k} - {k} = {x}$.", f"${rat(t)}$ of ${n}$ squares is ${x+k}$ squares. ${k}$ are shaded already, so ${x+k} - {k} = {x}$."),
             ("Нийт хэдэн нүд будсан байх ёстой вэ?", "How many squares should be shaded in all?"), [f"Eq(Rational({k} + {x}, {n}), {S(t)})"], fig=cells(c, r, rects))


@A.kind("reverse", 3, [(3, 5, 40), (2, 7, 45), (4, 5, 63)])
def _(a, b, s):
    k = s // (a + b)
    return P(f"Нэг бутархай ${F(a, b)}$ бутархайтай тэнцүү. Түүний хүртвэр ба хуваарийн нийлбэр ${s}$. Хүртвэр нь хэд вэ?", f"A fraction equals ${F(a, b)}$. Its top and bottom add up to ${s}$. What is its top number?", f"${a*k}$",
             [(f"${b*k}$", "upside-down", ("Энэ нь хуваарь.", "That is the bottom number.")), (f"${k}$", "missed-step", ("Энэ нь үржүүлэх тоо. Хүртвэрийг олоорой.", "That is the number to multiply by. Now find the top.")), (f"${s - a - b}$", "added-same"), (f"${a*k + a}$", "arith")],
             (f"${a} + {b} = {a+b}$, ${s} \\div {a+b} = {k}$. Бутархай нь ${F(f'{a} {chr(92)}cdot {k}', f'{b} {chr(92)}cdot {k}')} = {F(a*k, b*k)}$.", f"${a} + {b} = {a+b}$ and ${s} \\div {a+b} = {k}$. The fraction is ${F(f'{a} {chr(92)}cdot {k}', f'{b} {chr(92)}cdot {k}')} = {F(a*k, b*k)}$."),
             (f"${F(a, b)}$ бутархайн хүртвэр, хуваарийн нийлбэр хэд вэ?", f"What do the top and bottom of ${F(a, b)}$ add up to?"), [f"Eq(Rational({a*k}, {s} - {a*k}), Rational({a},{b}))"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Бутархай жиших", "Comparing fractions"),
         ("Ижил хуваарьтай болгоно, эсвэл хагас ба нэгтэй харьцуулна.", "Use a common denominator, or compare with a half and with one."),
         ("Бутархайг жиших, эрэмбэлэх, тоон шулуун дээр олох.", "Compare and order fractions and find them on a number line."),
         ("Ижил хуваарьтай бол хүртвэр ихтэй нь их.", "With the same denominator, the larger top wins."))


@B.kind("compare", 1, [(Q(3, 4), Q(5, 6)), (Q(4, 7), Q(5, 9)), (Q(2, 3), Q(7, 10))])
def _(a, b):
    n = ilcm(a.q, b.q)
    s, o = ("<", ">") if a < b else (">", "<")
    return P(f"${rat(a)}\\ \\square\\ {{{rat(b)}}}$. Хоосон нүдэнд $<$, $>$, $=$ тэмдгийн аль нь тохирох вэ?", f"${rat(a)}\\ \\square\\ {{{rat(b)}}}$. Which of $<$, $>$, $=$ goes in the box?", f"${s}$",
             [(f"${o}$", "bigger-denominator" if (a.q > b.q) == (a < b) else "wrong-choice"), ("$=$", "arith", ("Ерөнхий хуваарьт оруулбал хүртвэрүүд нь өөр.", "Over a common denominator the tops are different.")), (("жишиж болохгүй", "they cannot be compared"), "wrong-reason", ("Аль ч хоёр бутархайг жишиж болно.", "Any two fractions can be compared."))],
             (f"${rat(a)} = {over(a, n)}$, ${rat(b)} = {over(b, n)}$. ${a*n} {s} {b*n}$.", f"${rat(a)} = {over(a, n)}$ and ${rat(b)} = {over(b, n)}$. ${a*n} {s} {b*n}$."),
             (f"Хоёуланг нь ${n}$ хуваарьтай болгоорой.", f"Give both the denominator ${n}$."), [f"{S(a)} {s} {S(b)}"])


@B.kind("figure", 1, [(12, (3, 5, 8, 10), Q(2, 3)), (10, (2, 4, 5, 8), Q(2, 5)), (8, (2, 3, 6, 7), Q(1, 4))])
def _(d, ks, t):
    L = "ABCD"
    i = ks.index(int(t * d))
    return P(f"${rat(t)}$ бутархай тоон шулууны аль цэгт байна вэ? Үсгийг нь бичээрэй.", f"At which point on the number line is ${rat(t)}$? Write its letter.", f"${L[i]}$",
             [(f"${L[j]}$", "one-step-off", (f"Энэ цэгт ${F(k, d)}$ байна.", f"That point is ${F(k, d)}$.")) for j, k in enumerate(ks) if j != i],
             (f"$0$ ба $1$ хоёрын хооронд ${d}$ алхам бий. ${rat(t)} = {over(t, d)}$ тул ${t*d}$ дахь зураас.", f"There are ${d}$ steps from $0$ to $1$. ${rat(t)} = {over(t, d)}$, so it is mark number ${t*d}$."),
             ("Нэг алхам нь ямар бутархай вэ?", "What fraction is one step?"), [f"Eq({S(t)}*{d}, {ks[i]})"], fig=nline(0, 1, d, list(zip(L, [Q(k, d) for k in ks]))))


@B.kind("compare", 2, [((4, 9), (5, 8), (3, 7), (6, 11)), ((7, 12), (4, 9), (5, 11), (8, 15)), ((3, 8), (9, 16), (5, 9), (6, 13))])
def _(*fs):
    hi = [f for f in fs if Q(*f) > Q(1, 2)]
    lo = [f for f in fs if f not in hi]
    o = lambda *x: "$" + ",\\ ".join(F(*f) for f in x) + "$"
    return P(f"{o(*fs)} бутархайнуудаас $\\frac{{1}}{{2}}$-ээс ихийг нь бүгдийг бичээрэй.", f"Write all the fractions among {o(*fs)} that are greater than $\\frac{{1}}{{2}}$.", o(*hi),
             [(o(*lo), "wrong-choice", ("Эдгээрийн хүртвэр хуваарийнхаа хагасаас бага.", "Their tops are less than half of their bottoms.")), (o(hi[0]), "missed-one"), (o(hi[0], lo[0]), "wrong-choice", (f"${F(*lo[0])}$ нь хагасаас бага.", f"${F(*lo[0])}$ is less than a half."))],
             (f"Хүртвэр нь хуваарийн хагасаас их байх ёстой: " + ", ".join(f"${2*a} > {b}$" for a, b in hi) + ".", f"The top must be more than half of the bottom: " + ", ".join(f"${2*a} > {b}$" for a, b in hi) + "."),
             ("Хүртвэрийг $2$-оор үржүүлээд хуваарьтай нь жишээрэй.", "Double the top and compare it with the bottom."), [f"Rational{f} > Rational(1,2)" for f in hi] + [f"Rational{f} < Rational(1,2)" for f in lo])


@B.kind("explain", 2, [(Q(5, 6), Q(8, 9), Q(7, 8)), (Q(11, 12), Q(6, 7), Q(9, 10)), (Q(7, 8), Q(12, 13), Q(14, 15))])
def _(*v):
    m = max(v)
    s = ",\\ ".join(rat(x) for x in v)
    g = ",\\ ".join(rat(1 - x) for x in v)
    return P(f"${s}$ бутархайн аль нь $1$-д хамгийн ойр вэ? Ерөнхий хуваарь олохгүйгээр бодоод үзээрэй.", f"Which of ${s}$ is nearest to $1$? Try to do it without a common denominator.", M(m),
             [(M(x), "wrong-choice", (f"$1$ хүртэл ${rat(1-x)}$ дутуу, энэ нь ${rat(1-m)}$-ээс их.".replace(f"${rat(1-m)}$-ээс", WF(1 - m, "abl")), f"It is ${rat(1-x)}$ short of $1$, which is more than ${rat(1-m)}$.")) for x in v if x != m] + [(("бүгд адил", "all the same"), "wrong-reason", ("Дутуу хэсгүүд нь өөр хэмжээтэй.", "The missing parts are different sizes."))],
             (f"$1$ хүртэл дутуу нь: ${g}$. Хамгийн бага нь ${rat(1-m)}$ тул хариу ${rat(m)}$.", f"The missing parts are ${g}$. The smallest is ${rat(1-m)}$, so the answer is ${rat(m)}$."),
             ("Бутархай бүр $1$-ээс хэдээр дутуу вэ?", "How far is each fraction from $1$?"), [f"Eq(Min({','.join(S(1-x) for x in v)}), 1 - {S(m)})"])


@B.kind("reverse", 2, [(15, Q(3, 4)), (12, Q(5, 8)), (20, Q(2, 3))])
def _(d, t):
    n = int(t * d)
    m = ilcm(d, t.q)
    return P(f"$\\frac{{\\square}}{{{d}}} < {rat(t)}$. Хоосон нүдэнд тохирох хамгийн их бүхэл тоог олоорой.", f"$\\frac{{\\square}}{{{d}}} < {rat(t)}$. Find the largest whole number that fits in the box.", f"${n}$",
             [(f"${n+1}$", "one-step-off", ("Энэ тоогоор тэнцэтгэл биш биелэхгүй.", "This number is already too large.")), (f"${n-1}$", "one-step-off", ("Үүнээс их тоо ч тохирно.", "A larger number fits too.")), (f"${t.p + d - t.q}$", "added-same"), (f"${t.p}$", "one-side-only")],
             (f"${F(n, d)} = {over(Q(n, d), m)}$, ${rat(t)} = {over(t, m)}$, ${F(n+1, d)} = {over(Q(n+1, d), m)}$. Тиймээс ${n}$ тохирно, ${n+1}$ тохирохгүй.", f"${F(n, d)} = {over(Q(n, d), m)}$, ${rat(t)} = {over(t, m)}$, ${F(n+1, d)} = {over(Q(n+1, d), m)}$. So ${n}$ fits and ${n+1}$ does not."),
             (f"Хоёр бутархайг ${m}$ хуваарьтай болгоорой.", f"Give both fractions the denominator ${m}$."), [f"Rational({n},{d}) < {S(t)}", f"Rational({n+1},{d}) >= {S(t)}"])


KID = [("Бат", "Bat"), ("Сараа", "Saraa"), ("Номин", "Nomin"), ("Дорж", "Dorj")]


@B.kind("figure", 2, [((Q(3, 5), Q(1, 2), Q(7, 10), Q(2, 3)), 1), ((Q(5, 8), Q(2, 3), Q(7, 12), Q(3, 4)), 0), ((Q(5, 6), Q(7, 9), Q(13, 18), Q(2, 3)), 1)])
def _(v, most):
    b = max(v) if most else min(v)
    i = v.index(b)
    n = ilcm(*[x.q for x in v])
    tb = lambda k: table([("Сурагч", "Student")[k], *[c[k] for c in KID]], [[("Уншсан хэсэг", "Part read")[k], *[f"${rat(x)}$" for x in v]]])
    q = ("Хэн хамгийн их уншсан бэ?", "Who has read the most?") if most else ("Хэнд уншаагүй хуудас хамгийн олон үлдсэн бэ?", "Who has the most pages left to read?")
    return P(f"Дөрвөн сурагч ижил ном уншиж байна.{tb(0)}{q[0]}", f"Four students are reading the same book.{tb(1)}{q[1]}", KID[i],
             [(KID[j], "wrong-choice") for j in range(4) if j != i],
             (f"${n}$ хуваарьтай болгоно: " + ", ".join(f"${over(x, n)}$" for x in v) + f". {'Хамгийн их' if most else 'Хамгийн бага'} нь ${over(b, n)}$, {KID[i][0]}.", f"With denominator ${n}$: " + ", ".join(f"${over(x, n)}$" for x in v) + f". The {'largest' if most else 'smallest'} is ${over(b, n)}$, {KID[i][1]}."),
             ("Дөрвөн бутархайг ижил хуваарьтай болгоорой.", "Give the four fractions the same denominator."), [f"Eq({'Max' if most else 'Min'}({','.join(S(x) for x in v)}), {S(b)})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: бэлтгэл алхмууд", "Drill: the setting-up steps"),
         ("Бүрэн бодох шаардлагагүй. Зөвхөн асуусан зүйлийг бичнэ.", "Do not work the whole thing out. Write only what is asked."),
         ("Ерөнхий хуваарь, бутархай руу шилжүүлэх, урвуу тоо, үйлдлээ таних.", "Common denominators, changing mixed numbers, reciprocals, and spotting the operation."),
         ("Нэмж, хасахад ерөнхий хуваарь, хуваахад урвуу тоо хэрэгтэй.", "Adding and subtracting need a common denominator, dividing needs a reciprocal."))


@C.kind("stripped-drill", 1, [(Q(5, 6), Q(3, 8)), (Q(7, 10), Q(4, 15)), (Q(3, 4), Q(5, 12))])
def _(a, b):
    n = ilcm(a.q, b.q)
    return P(f"${rat(a)}$, ${rat(b)}$ хоёр бутархайн хамгийн бага ерөнхий хуваарийг бичээрэй.", f"Write the least common denominator of ${rat(a)}$ and ${rat(b)}$.", f"${n}$",
             [(f"${a.q*b.q}$", "not-least"), (f"${2*n}$", "not-least"), (f"${a.q+b.q}$", "not-common"), (f"${max(a.q, b.q)}$", "not-common")],
             (f"${n} \\div {a.q} = {n//a.q}$, ${n} \\div {b.q} = {n//b.q}$. Хоёуланд нь хуваагдах үүнээс бага тоо байхгүй.", f"${n} \\div {a.q} = {n//a.q}$ and ${n} \\div {b.q} = {n//b.q}$. No smaller number is divisible by both."),
             ("Том хуваарьт хуваагддаг тоонуудыг багаас нь эхлэн шалгаарай.", "Try the multiples of the larger denominator in turn."), [f"Eq(ilcm({a.q}, {b.q}), {n})"])


@C.kind("stripped-drill", 1, [(Q(5, 6), Q(3, 4), 12), (Q(2, 3), Q(4, 5), 15), (Q(3, 8), Q(1, 6), 24)])
def _(a, b, n):
    o = lambda x, y: f"${F(x, n)},\\ {F(y, n)}$"
    x, y = int(a * n), int(b * n)
    return P(f"${rat(a)}$, ${rat(b)}$ хоёр бутархайг ${n}$ хуваарьтай болгож дарааллаар нь бичээрэй. Нэмэх шаардлагагүй.", f"Rewrite ${rat(a)}$ and ${rat(b)}$ with denominator ${n}$, in that order. Do not add them.", o(x, y),
             [(o(a.p, b.p), "one-side-only"), (o(a.p + n - a.q, b.p + n - b.q), "added-same"), (o(a.p * (n // b.q), b.p * (n // a.q)), "arith", ("Бутархай бүрийг өөрийнх нь хуваарьт тохирох тоогоор үржүүлнэ.", "Multiply each fraction by the number that fits its own bottom."))],
             (f"${rat(a)} = {F(f'{a.p} {chr(92)}cdot {n//a.q}', n)} = {F(x, n)}$, ${rat(b)} = {F(f'{b.p} {chr(92)}cdot {n//b.q}', n)} = {F(y, n)}$.",) * 2,
             (f"${a.q}$-ыг хэдээр үржүүлбэл ${n}$ гарах вэ?".replace(f"${a.q}$-ыг", W(a.q, "acc")), f"What times ${a.q}$ makes ${n}$?"), [f"Eq(Rational({x},{n}), {S(a)})", f"Eq(Rational({y},{n}), {S(b)})"])


@C.kind("stripped-drill", 1, [(2, 3, 4), (3, 2, 5), (4, 5, 6)])
def _(w, a, b):
    v = w * b + a
    return P(f"${w}{F(a, b)}$ холимог тоог нэг бутархай болгож бичээрэй. Бүхэл хэсэг үлдээхгүй.", f"Write the mixed number ${w}{F(a, b)}$ as a single fraction with no whole part.", f"${F(v, b)}$",
             [(f"${F(w + a, b)}$", "arith", ("Бүхэл хэсгийг хуваариар үржүүлж байж нэмнэ.", "Multiply the whole part by the bottom before adding.")), (f"${F(w * a, b)}$", "arith", ("Бүхэл хэсгийг хүртвэрээр биш, хуваариар үржүүлнэ.", "Multiply the whole part by the bottom, not by the top.")), (f"${F(w * a + b, b)}$", "arith"), (f"${F(w * b, b)}$", "missed-step", ("Бутархай хэсгийн хүртвэрийг нэмээгүй байна.", "The top of the fraction part was not added."))],
             (f"${w} \\cdot {b} + {a} = {v}$, хуваарь хэвээр: ${F(v, b)}$.", f"${w} \\cdot {b} + {a} = {v}$ and the bottom stays: ${F(v, b)}$."),
             (f"${w}$ бүхэлд хэдэн ${F(1, b)}$ байх вэ?", f"How many times does ${F(1, b)}$ go into ${w}$ wholes?"), [f"Eq({w} + Rational({a},{b}), Rational({v},{b}))"])


@C.kind("stripped-drill", 2, [(4, 1, 3), (6, 2, 5), (3, 3, 8)])
def _(w, a, b):
    return P(f"${w}{F(a, b)} = {w-1}{F(chr(92) + 'square', b)}$. Хоосон нүдэнд ямар тоо байх вэ?", f"${w}{F(a, b)} = {w-1}{F(chr(92) + 'square', b)}$. What number goes in the box?", f"${a+b}$",
             [(f"${a+10}$", "no-regroup", (f"Нэг бүхэл нь $10$ биш, ${b}$ хэсэгтэй.", f"One whole has ${b}$ parts here, not $10$.")), (f"${a+1}$", "no-regroup", (f"Нэг бүхэл нь ${b}$ хэсэгтэй.", f"One whole has ${b}$ parts.")), (f"${b}$", "missed-step", (f"Анхнаасаа байсан ${a}$ хэсгийг нэмээрэй.", f"Add the ${a}$ parts that were there already.")), (f"${a}$", "no-regroup")],
             (f"Нэг бүхлийг ${F(b, b)}$ болгоно: ${F(b, b)} + {F(a, b)} = {F(a+b, b)}$.", f"Turn one whole into ${F(b, b)}$: ${F(b, b)} + {F(a, b)} = {F(a+b, b)}$."),
             (f"Нэг бүхэлд хэдэн ${F(1, b)}$ байдаг вэ?", f"How many times does ${F(1, b)}$ go into one whole?"), [f"Eq({w} + Rational({a},{b}), {w-1} + Rational({a+b},{b}))"])


@C.kind("stripped-drill", 1, [(Q(5, 8), Q(3, 4)), (Q(7, 9), Q(2)), (Q(6), Q(2, 5))])
def _(a, b):
    ex = lambda x, y: f"${imp(x)} \\cdot {imp(y)}$"
    return P(f"${rat(a)} \\div {rat(b)}$ ногдворыг үржвэр болгож бичээрэй. Бодох шаардлагагүй.", f"Write ${rat(a)} \\div {rat(b)}$ as a multiplication. Do not work it out.", ex(a, 1 / b),
             [(ex(1 / a, b), "flip-wrong"), (ex(a, b), "not-flipped"), (ex(1 / a, 1 / b), "flip-wrong")],
             (f"Эхний тоо хэвээр, ${rat(b)}$ тооны урвуу тоо ${rat(1/b)}$: ${rat(a)} \\cdot {rat(1/b)}$.", f"Keep the first number. The reciprocal of ${rat(b)}$ is ${rat(1/b)}$: ${rat(a)} \\cdot {rat(1/b)}$."),
             ("Аль тоог урвуулах вэ?", "Which number gets flipped?"), [f"Eq({S(a)}/{S(b)}, {S(a)}*{S(1/b)})"])


OPS = {"+": ("нэмэх", "addition"), "-": ("хасах", "subtraction"), "*": ("үржүүлэх", "multiplication"), "/": ("хуваах", "division")}


@C.kind("stripped-drill", 2, [("$\\frac{3}{4}$ кг самрыг $\\frac{1}{8}$ кг-аар савлана. Хэдэн уут болох вэ?", "$\\frac{3}{4}$ kg of nuts is packed in bags of $\\frac{1}{8}$ kg. How many bags are there?", "/", "Eq(Rational(3,4)/Rational(1,8), 6)", ("$\\frac{3}{4}$ дотор $\\frac{1}{8}$ хэдэн удаа багтахыг олно. Энэ нь хуваах үйлдэл.", "Find how many times $\\frac{1}{8}$ fits into $\\frac{3}{4}$. That is division.")),
                               ("Талбайн $\\frac{3}{5}$ хэсэгт төмс тарьжээ. Төмстэй хэсгийн $\\frac{1}{4}$-ийг нь хураажээ. Нийт талбайн хэдий хэсгийг хураасан бэ?", "Potatoes grow on $\\frac{3}{5}$ of a field. $\\frac{1}{4}$ of the potato part has been dug. What fraction of the whole field is that?", "*", "Eq(Rational(3,5)*Rational(1,4), Rational(3,20))", ("Бутархайн хэсгийг олохдоо үржүүлнэ: $\\frac{3}{5} \\cdot \\frac{1}{4}$.", "A part of a part is a multiplication: $\\frac{3}{5} \\cdot \\frac{1}{4}$.")),
                               ("Лонхонд $\\frac{7}{8}$ л сүү байв. Дорж $\\frac{1}{3}$ л-ийг нь уусан. Хэдэн литр үлдсэн бэ?", "A bottle held $\\frac{7}{8}$ L of milk. Dorj drank $\\frac{1}{3}$ L. How many litres are left?", "-", "Eq(Rational(7,8) - Rational(1,3), Rational(13,24))", ("Байснаас уусныг хасна: $\\frac{7}{8} - \\frac{1}{3}$.", "Take away what was drunk: $\\frac{7}{8} - \\frac{1}{3}$."))])
def _(mn, en, op, ck, why):
    own = {("*", "-"): ("Хасах биш: төмстэй хэсгийн $\\frac{1}{4}$-ийг олно.", "It is not a subtraction: find $\\frac{1}{4}$ of the potato part."),
           ("-", "*"): ("$\\frac{1}{3}$ нь сүүний хэсэг биш, уусан сүүний литр.", "$\\frac{1}{3}$ is not a part of the milk. It is the number of litres drunk.")}
    return P(f"{mn} Ямар үйлдлээр бодох вэ? Зөвхөн үйлдлийн нэрийг бичээрэй.", f"{en} Which operation solves this? Write only its name.", OPS[op],
             [(OPS[o], "wrong-operation", own.get((op, o), ("Хариу өгөгдсөн тооноос их гарах уу, бага гарах уу гэдгийг бодоорой.", "Think whether the answer should be more or less than the given number."))) for o in "/*-+" if o != op],
             why, ("Бодлогод юуг олохыг өөрийн үгээр хэлээд үзээрэй.", "Say in your own words what has to be found."), [ck])


@C.kind("stripped-drill", 2, [(6, "\\div", Q(2, 3)), (12, "\\cdot", Q(5, 8)), (10, "\\div", Q(5, 4))])
def _(n, op, b):
    v = n / b if op == "\\div" else n * b
    more = v > n
    a, z = (("их", "more"), ("бага", "less")) if more else (("бага", "less"), ("их", "more"))
    why = {(True): (f"$1$-ээс бага тоонд хуваахад хариу ихэснэ: ${n} \\div {rat(b)} = {rat(v)}$.", f"Dividing by a number less than $1$ makes the result larger: ${n} \\div {rat(b)} = {rat(v)}$.")}.get(more) or \
        ((f"$1$-ээс бага тоогоор үржүүлэхэд хариу багасна: ${n} \\cdot {rat(b)} = {mix(v)}$.", f"Multiplying by a number less than $1$ makes the result smaller: ${n} \\cdot {rat(b)} = {mix(v)}$.") if op == "\\cdot" else
         (f"$1$-ээс их тоонд хуваахад хариу багасна: ${n} \\div {rat(b)} = {mix(v)}$.", f"Dividing by a number greater than $1$ makes the result smaller: ${n} \\div {rat(b)} = {mix(v)}$."))
    return P(f"${n} {op} {rat(b)}$ үйлдлийн хариу {W(n, 'abl')} их үү, бага уу? Бодох шаардлагагүй.", f"Is ${n} {op} {rat(b)}$ more or less than ${n}$? You need not work it out.", a,
             [(z, "wrong-reason", ("Хоёр дахь тоог $1$-тэй жишээрэй.", "Compare the second number with $1$.")), (("тэнцүү", "equal"), "wrong-reason", ("Зөвхөн $1$-ээр үржүүлэх, хуваахад тоо өөрчлөгдөхгүй.", "Only multiplying or dividing by $1$ leaves a number unchanged.")), (("хэлэх боломжгүй", "it cannot be decided"), "wrong-reason", ("Хоёр дахь тоог $1$-тэй жишвэл мэдэж болно.", "Comparing the second number with $1$ decides it."))],
             why, (f"${rat(b)}$ нь $1$-ээс их үү, бага уу?", f"Is ${rat(b)}$ more or less than $1$?"), [f"{n}{'/' if op == chr(92) + 'div' else '*'}{S(b)} {'>' if more else '<'} {n}"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Нэмэх ба хасах", "Adding and subtracting"),
         ("Ерөнхий хуваарьт оруулаад хүртвэрүүдийг нэмж, хасна. Хариуг хураана.", "Use a common denominator, then add or subtract the tops. Simplify the answer."),
         ("Өөр хуваарьтай бутархай, холимог тоог нэмэх, хасах.", "Add and subtract fractions with different denominators and mixed numbers."),
         ("Хариу $1$-ээс их бол холимог тоогоор бичнэ.".replace("$1$-ээс", "нэгээс"), "If the answer is more than one, write it as a mixed number."))


@D.kind("figure", 1, [((3, 4), (5, 8)), ((2, 3), (5, 6)), ((4, 5), (1, 2))])
def _(p, q):
    a, b = Q(*p), Q(*q)
    s, n = a + b, ilcm(p[1], q[1])
    return P("Хоёр зурвас ижил урттай, тус бүр нь нэг бүхэл. Будсан хэсгүүдийн нийлбэрийг холимог тоогоор бичээрэй.", "The two strips are equally long and each is one whole. Write the sum of the shaded parts as a mixed number.", M(s),
             [(M(Q(p[0] + q[0], p[1] + q[1])), "tops-and-bottoms"), (M(s - 1), "whole-part-lost"), (M(2 - s), "other-part", ("Энэ нь будаагүй хэсгүүдийн нийлбэр.", "That is the sum of the unshaded parts.")), (M(s + Q(1, n)), "arith")],
             (f"${F(*p)} + {F(*q)} = {over(a, n)} + {over(b, n)} = {over(s, n)} = {mix(s)}$.",) * 2, ("Зурвас бүрийн будсан хэсгийг бутархайгаар бичээрэй.", "Write the shaded part of each strip as a fraction."), [f"Eq(Rational{p} + Rational{q}, {S(s)})"], fig=bars([p, q]))


@D.kind("direct", 1, [(Q(5, 6), Q(3, 8)), (Q(7, 9), Q(1, 6)), (Q(9, 10), Q(3, 4))])
def _(a, b):
    s, n = a - b, ilcm(a.q, b.q)
    return P(f"Бодоорой: ${rat(a)} - {rat(b)}$.", f"Work out ${rat(a)} - {rat(b)}$.", M(s),
             [(M(Q(abs(a.p - b.p), abs(a.q - b.q))), "tops-and-bottoms"), (M(Q(abs(a.p - b.p), n)), "one-side-only", ("Хуваарийг солиход хүртвэр ч өөрчлөгдөнө.", "When the bottom changes, the top changes too.")), (M(a + b), "wrong-operation"), (M(s + Q(1, n)), "arith")],
             (f"${over(a, n)} - {over(b, n)} = {rat(s)}$.",) * 2, (f"Ерөнхий хуваарь нь ${n}$.", f"A common denominator is ${n}$."), [f"Eq({S(a)} - {S(b)}, {S(s)})"])


@D.kind("reverse", 2, [("\\square - \\frac{3}{8} = \\frac{1}{4}", Q(5, 8), Q(1, 8), ("\\frac{1}{4} + \\frac{3}{8}",), "x - Rational(3,8) - Rational(1,4)"),
                       ("\\frac{5}{6} - \\square = \\frac{1}{3}", Q(1, 2), Q(7, 6), ("\\frac{5}{6} - \\frac{1}{3}",), "Rational(5,6) - x - Rational(1,3)"),
                       ("\\square + \\frac{1}{4} = \\frac{11}{12}", Q(2, 3), Q(7, 6), ("\\frac{11}{12} - \\frac{1}{4}",), "x + Rational(1,4) - Rational(11,12)")])
def _(e, v, bad, w, ck):
    return P(f"${e}$. Хоосон нүдэнд ямар бутархай байх вэ?", f"${e}$. Which fraction goes in the box?", M(v),
             [(M(bad), "wrong-operation", ("Олсон тоогоо нүдэнд тавьж шалгаарай.", "Put your number in the box and check.")), (M(v + Q(1, 12)), "arith"), (M(v - Q(1, 12)), "arith"), (M(v / 2), "arith")],
             (f"$\\square = {w[0]} = {rat(v)}$.",) * 2, ("Аль үйлдлээр буцааж олох вэ?", "Which operation takes you back?"), [f"Eq({ck.replace('x', S(v))}, 0)"])


@D.kind("direct", 2, [(Q(17, 4), Q(5, 3)), (Q(31, 6), Q(5, 2)), (Q(32, 5), Q(37, 10))])
def _(a, b):
    s, n = a - b, ilcm(a.q, b.q)
    fl = lambda v: v.p // v.q
    fa, fb = a - fl(a), b - fl(b)
    k = lambda v: f"{fl(v)}{over(v - fl(v), n)}"
    return P(f"Бодоорой: ${mix(a)} - {mix(b)}$. Хариуг холимог тоогоор бичээрэй.", f"Work out ${mix(a)} - {mix(b)}$. Give a mixed number.", M(s),
             [(M(fl(a) - fl(b) + abs(fa - fb)), "no-regroup", ("Бага бутархайгаас ихийг хасах боломжгүй тул нэг бүхлийг задална.", "The first fraction part is smaller, so one whole must be broken up.")), (M(s + 1), "wrong-whole", ("Задалсан нэг бүхлийг бүхэл хэсгээс хасаагүй байна.", "The whole that was broken up was not taken off.")), (M(a + b), "wrong-operation"), (M(s - 1), "wrong-whole")],
             (f"${k(a)} - {k(b)} = {fl(a)-1}{F(int((fa+1)*n), n)} - {k(b)} = {mix(s)}$.",) * 2, ("Эхний тооны нэг бүхлийг бутархай болгож задлаарай.", "Break one whole of the first number into parts."), [f"Eq({S(a)} - {S(b)}, {S(s)})"])


@D.kind("figure", 2, [(Q(3, 4), Q(2, 3), Q(2)), (Q(3, 2), Q(5, 6), Q(4)), (Q(4, 5), Q(1, 2), Q(2))])
def _(a, b, p):
    x = p - a - b
    A_, B_, X_ = float(a), float(b), float(x)
    k = 8 / A_
    cx = (A_ * A_ + X_ * X_ - B_ * B_) / (2 * A_)
    cy = sqrt(X_ * X_ - cx * cx)
    fig = geo_fig({"p": (0, 0), "q": (8, 0), "r": (cx * k, cy * k)}, [seg("p", "q", txt(a)), seg("q", "r", txt(b)), seg("r", "p", "x")], height=150)
    return P(f"Гурвалжны талуудыг метрээр өгөв. Периметр нь ${mix(p)}$ м. $x$ тал хэдэн метр вэ?", f"The sides of the triangle are in metres. Its perimeter is ${mix(p)}$ m. How many metres is side $x$?", M(x),
             [(M(a + b), "missed-step", ("Энэ нь хоёр талын нийлбэр. Периметрээс хасах үлджээ.", "That is the sum of two sides. Take it from the perimeter.")), (M(p - a), "missed-one", ("Зөвхөн нэг талыг хасжээ.", "Only one side was taken away.")), (M(p - b), "missed-one", ("Зөвхөн нэг талыг хасжээ.", "Only one side was taken away.")), (M(a - b), "wrong-operation")],
             (f"${mix(a)} + {mix(b)} = {mix(a+b)}$, ${mix(p)} - {mix(a+b)} = {mix(x)}$.",) * 2, ("Мэдэгдэж байгаа хоёр талыг эхлээд нэмээрэй.", "Add the two known sides first."), [f"Eq({S(a)} + {S(b)} + {S(x)}, {S(p)})"], fig=fig)


@D.kind("multi-step", 2, [(Q(3, 8), Q(2, 5), Q(5, 8), Q(4, 5)), (Q(5, 6), Q(3, 7), Q(1, 6), Q(6, 7)), (Q(4, 9), Q(3, 4), Q(5, 9), Q(1, 2))])
def _(a, b, c, d):
    s = a + b + c + d
    e = " + ".join(rat(x) for x in (a, b, c, d))
    return P(f"Хялбар дарааллаар нэмээрэй: ${e}$. Хариуг холимог тоогоор бичээрэй.", f"Add in an easy order: ${e}$. Give a mixed number.", M(s),
             [(M(Q(a.p + b.p + c.p + d.p, a.q + b.q + c.q + d.q)), "tops-and-bottoms"), (M(s - 1), "missed-step", ("Нэг бүхэл болсон хосыг нэмээгүй байна.", "The pair that makes one whole was left out.")), (M(s - d), "missed-one"), (M(s + 1), "wrong-whole")],
             (f"${rat(a)} + {rat(c)} = 1$, ${rat(b)} + {rat(d)} = {mix(b+d)}$. Нийлбэр нь ${mix(s)}$.", f"${rat(a)} + {rat(c)} = 1$ and ${rat(b)} + {rat(d)} = {mix(b+d)}$. The sum is ${mix(s)}$."),
             ("Нийлээд нэг бүхэл болох хосыг хайгаарай.", "Look for a pair that makes one whole."), [f"Eq({S(a)} + {S(b)} + {S(c)} + {S(d)}, {S(s)})"])


@D.kind("figure", 3, [(Q(1, 3), Q(1, 6), Q(1, 2), Q(1, 4)), (Q(1, 2), Q(3, 8), Q(1, 4), Q(1, 3)), (Q(1, 5), Q(1, 2), Q(3, 10), Q(2, 5))])
def _(a, c, b, d):
    x = c + d
    r = lambda v: f"${rat(v)}$"
    t = table(["$+$", r(b), "$\\square$"], [[r(a), r(a + b), r(a + d)], [r(c), r(c + b), "$x$"]])
    return P(f"Нүд бүрт мөрийнх нь эхний тоо ба баганынх нь хамгийн дээд тооны нийлбэрийг бичжээ.{t}$x$-ийг олоорой.", f"Each inside cell is the sum of the first number in its row and the top number in its column.{t}Find $x$.", M(x),
             [(M(d), "missed-step", ("Энэ нь $\\square$ дахь тоо. Одоо мөрийнх нь тоог нэмээрэй.", "That is the number for $\\square$. Now add the number of its row.")), (M(c + a + d), "arith", ("Нэг тоог илүү нэмжээ.", "One number was added too many times.")), (M(a + b), "wrong-choice", ("Энэ нь хүснэгтэд байгаа өөр нийлбэр.", "That is another sum in the table.")), (M(x + Q(1, 12)), "arith")],
             (f"$\\square = {rat(a+d)} - {rat(a)} = {rat(d)}$. $x = {rat(c)} + {rat(d)} = {rat(x)}$.",) * 2, ("Эхлээд дээд мөрийн хоосон нүдийг олоорой.", "Find the empty cell in the top row first."), [f"Eq({S(x)} - {S(c)}, {S(a+d)} - {S(a)})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Үржүүлэх ба хуваах", "Multiplying and dividing"),
         ("Холимог тоог эхлээд бутархай болгоно. Хуваахдаа хуваагчийн урвуу тоогоор үржүүлнэ.", "Turn mixed numbers into fractions first. To divide, multiply by the reciprocal of the divisor."),
         ("Бутархай, холимог тоог үржүүлэх, хуваах, хэсгээр нь бүхлийг олох.", "Multiply and divide fractions and mixed numbers, and find a whole from its part."),
         ("Үржүүлэхээсээ өмнө хурааж болно.", "You can simplify before multiplying."))


@E.kind("figure", 1, [((2, 3), (3, 4)), ((3, 5), (1, 2)), ((1, 3), (4, 5))])
def _(p, q):
    a, b = Q(*p), Q(*q)
    s = a * b
    c, r = p[1], q[1]
    return P("Давхар будсан хэсэг нь бүтэн тэгш өнцөгтийн хэдий хэсэг вэ? Хураасан бутархайгаар бичээрэй.", "What fraction of the whole rectangle is shaded twice? Write it in simplest form.", M(s),
             [(M(a), "one-part-only", ("Энэ нь зөвхөн баганаар будсан хэсэг.", "That is the part shaded by columns only.")), (M(b), "one-part-only", ("Энэ нь зөвхөн мөрөөр будсан хэсэг.", "That is the part shaded by rows only.")), (M(a + b - s), "wrong-choice", ("Энэ нь ядаж нэг удаа будсан хэсэг.", "That is the part shaded at least once.")), (M(1 - s), "other-part")],
             (f"${c} \\cdot {r} = {c*r}$ нүднээс ${p[0]} \\cdot {q[0]} = {p[0]*q[0]}$ нь давхар будагдсан: ${F(p[0]*q[0], c*r)}{'' if s.q == c*r else ' = ' + rat(s)}$. Энэ нь ${F(*p)} \\cdot {F(*q)}$ үржвэр.", f"Of ${c} \\cdot {r} = {c*r}$ squares, ${p[0]} \\cdot {q[0]} = {p[0]*q[0]}$ are shaded twice: ${F(p[0]*q[0], c*r)}{'' if s.q == c*r else ' = ' + rat(s)}$. This is the product ${F(*p)} \\cdot {F(*q)}$."),
             ("Нийт нүд хэд вэ? Давхар будсан нүд хэд вэ?", "How many squares are there? How many are shaded twice?"), [f"Eq(Rational({p[0]}*{q[0]}, {c}*{r}), {S(s)})"],
             fig=cells(c, r, [(0, 0, p[0], r, "accent"), (0, 0, c, q[0], "blue")], size=1.4))


@E.kind("direct", 1, [(Q(4, 9), Q(3, 8)), (Q(5, 6), Q(9, 10)), (Q(7, 12), Q(8, 21))])
def _(a, b):
    s = a * b
    return P(f"${rat(a)} \\cdot {rat(b)}$ үржвэрийг хураасан бутархайгаар бичээрэй.", f"Find ${rat(a)} \\cdot {rat(b)}$ in simplest form.", M(s),
             [(M(a / b), "flip-wrong", ("Үржүүлэхэд бутархайг урвуулахгүй.", "Nothing is flipped when multiplying.")), (M(Q(a.p * b.p, a.q + b.q)), "tops-and-bottoms", ("Хуваариудыг нэмэхгүй, үржүүлнэ.", "The bottoms are multiplied, not added.")), (M(Q(a.p + b.p, a.q + b.q)), "wrong-operation"), (M(s / 2), "arith")],
             (f"${F(f'{a.p} {chr(92)}cdot {b.p}', f'{a.q} {chr(92)}cdot {b.q}')} = {rat(s)}$.",) * 2, ("Үржүүлэхээсээ өмнө хураагаад үзээрэй.", "Try simplifying before you multiply."), [f"Eq({S(a)}*{S(b)}, {S(s)})"])


@E.kind("direct", 2, [(Q(5, 6), Q(5, 12)), (Q(3, 4), Q(9, 10)), (Q(8, 15), Q(4, 5))])
def _(a, b):
    s = a / b
    return P(f"Бодоорой: ${rat(a)} \\div {rat(b)}$.", f"Work out ${rat(a)} \\div {rat(b)}$.", M(s),
             [(M(a * b), "not-flipped"), (M(1 / s), "flip-wrong"), (M(a - b), "wrong-operation"), (M(s / 2), "arith")],
             (f"${rat(a)} \\cdot {rat(1/b)} = {rat(s)}$.",) * 2, ("Хуваагчийн урвуу тоогоор үржүүлнэ.", "Multiply by the reciprocal of the divisor."), [f"Eq({S(a)}/{S(b)}, {S(s)})"])


@E.kind("direct", 2, [(Q(5, 2), Q(8, 5)), (Q(5, 4), Q(8, 3)), (Q(10, 3), Q(9, 4))])
def _(a, b):
    s = a * b
    fl = lambda v: v.p // v.q
    return P(f"Бодоорой: ${mix(a)} \\cdot {mix(b)}$.", f"Work out ${mix(a)} \\cdot {mix(b)}$.", M(s),
             [(M(fl(a) * fl(b) + (a - fl(a)) * (b - fl(b))), "parts-separately"), (M(a + b), "wrong-operation"), (M(fl(a) * fl(b)), "whole-part-lost", ("Зөвхөн бүхэл хэсгүүдийг үржүүлжээ.", "Only the whole parts were multiplied.")), (M(s + 1), "arith")],
             (f"${imp(a)} \\cdot {imp(b)} = {mix(s)}$.",) * 2, ("Хоёр холимог тоог бутархай болгоорой.", "Turn both mixed numbers into fractions."), [f"Eq({S(a)}*{S(b)}, {S(s)})"])


@E.kind("reverse", 2, [(Q(3, 5), 24), (Q(2, 7), 18), (Q(5, 8), 45)])
def _(f, a):
    v = a / f
    return P(f"Нэг тооны ${rat(f)}$ хэсэг нь ${a}$. Тэр тоог олоорой.", f"${rat(f)}$ of a number is ${a}$. Find the number.", M(v),
             [(M(Q(a, f.p)), "one-part-only", (f"Энэ нь ${F(1, f.q)}$ хэсэг. Бүхэлд ийм ${f.q}$ хэсэг бий.", f"That is ${F(1, f.q)}$ of it. The whole has ${f.q}$ such parts.")), (M(a * f), "wrong-operation", (f"${a}$ нь бүхэл биш, хэсэг нь.", f"${a}$ is the part, not the whole.")), (M(a * f.q), "missed-step", (f"${f.p}$-т хуваах үлджээ.".replace(f"${f.p}$-т", W(f.p, "dat")), f"It still has to be divided by ${f.p}$.")), (M(v - a), "other-part")],
             (f"${F(1, f.q)}$ хэсэг нь ${a} \\div {f.p} = {a//f.p}$. Бүхэл нь ${a//f.p} \\cdot {f.q} = {v}$.", f"${F(1, f.q)}$ of it is ${a} \\div {f.p} = {a//f.p}$. The whole is ${a//f.p} \\cdot {f.q} = {v}$."),
             (f"${F(1, f.q)}$ хэсэг нь хэд вэ?", f"How much is ${F(1, f.q)}$ of it?"), [f"Eq({S(f)}*{v}, {a})"])


@E.kind("figure", 2, [(Q(1, 2), Q(3, 4)), (Q(3, 5), Q(2, 3)), (Q(3, 2), Q(6, 5))])
def _(s, h):
    x = s / h
    w = float(x)
    k = 7 / max(w, float(h))
    fig = geo_fig({"p": (0, 0), "q": (w * k, 0), "r": (w * k, float(h) * k), "s": (0, float(h) * k)}, [seg("p", "q", "x"), seg("q", "r", txt(h)), seg("r", "s"), seg("s", "p"), ang("p", "q", "s"), ang("q", "p", "r"), ang("r", "q", "s"), ang("s", "p", "r")], height=150)
    return P(f"Тэгш өнцөгтийн талбай ${mix(s)}$ м², нэг тал нь зурагт метрээр өгөгдсөн. $x$ тал хэдэн метр вэ?", f"The rectangle has area ${mix(s)}$ m². One side is given in metres. How many metres is side $x$?", M(x),
             [(M(s * h), "wrong-operation", ("Үржүүлэхгүй, талбайг талд нь хуваана.", "Do not multiply. Divide the area by the side.")), (M(abs(s - h)), "wrong-operation", ("Хасах биш, хуваана.", "Divide, do not subtract.")), (M(1 / x), "upside-down", ("Хуваах дарааллыг сольжээ.", "The division was done the wrong way round.")), (M(s / 2 - h if s / 2 > h else x / 2), "arith")],
             (f"$x = {mix(s)} \\div {mix(h)} = {imp(s)} \\cdot {rat(1/h)} = {mix(x)}$.",) * 2, ("Талбай нь хоёр талын үржвэр.", "The area is the product of the two sides."), [f"Eq({S(x)}*{S(h)}, {S(s)})"], fig=fig)


@E.kind("compare", 2, [(40, Q(3, 8), 36, Q(4, 9)), (30, Q(5, 6), 32, Q(3, 4)), (21, Q(2, 3), 25, Q(3, 5))])
def _(m, a, n, b):
    x, y = m * a, n * b
    hi = max(x, y)
    return P(f"{W(m, 'gen')} ${rat(a)}$ хэсэг, {W(n, 'gen')} ${rat(b)}$ хэсэг хоёрын аль нь их вэ? Их утгыг нь бичээрэй.", f"Which is larger, ${rat(a)}$ of ${m}$ or ${rat(b)}$ of ${n}$? Write the larger value.", f"${hi}$",
             [(f"${min(x, y)}$", "wrong-choice", ("Энэ нь бага утга.", "That is the smaller value.")), (f"${abs(x-y)}$", "wrong-operation", ("Энэ нь хоёр утгын ялгавар.", "That is the difference of the two values.")), (f"${m - x if x == hi else n - y}$", "other-part"), (f"${x + y}$", "wrong-operation", ("Энэ нь хоёр утгын нийлбэр.", "That is the sum of the two values."))],
             (f"${m} \\cdot {rat(a)} = {x}$, ${n} \\cdot {rat(b)} = {y}$. Их нь ${hi}$.", f"${m} \\cdot {rat(a)} = {x}$ and ${n} \\cdot {rat(b)} = {y}$. The larger is ${hi}$."),
             ("Тооны хэсгийг олохдоо тоог бутархайгаар үржүүлнэ.", "To find a part of a number, multiply the number by the fraction."), [f"Eq(Max({m}*{S(a)}, {n}*{S(b)}), {hi})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Өгүүлбэртэй бодлого", "Word problems"),
          ("Бутархай бүр юуны хэсэг болохыг эхлээд тогтооно. Хариуг нэгжтэй нь бичнэ.", "Decide first what each fraction is a fraction of. Answer with units."),
          ("Бутархайн өгүүлбэртэй бодлогыг хоёр, гурван алхмаар бодох.", "Solve fraction stories in two or three steps."),
          ("Зурвас зурж хэсгүүдийг тэмдэглэхэд бодлого ойлгомжтой болно.", "Drawing a strip and marking the parts makes the story clear."))


@G_.kind("modelling", 1, [(Q(9, 2), Q(3, 4)), (Q(21, 4), Q(3, 8)), (Q(20, 3), Q(5, 6))])
def _(t, b):
    n = t / b
    u = lambda v: U(v, "лонх", "bottles")
    return P(f"${mix(t)}$ л айргийг ${rat(b)}$ литрийн лонхонд дүүргэж савлав. Хэдэн лонх дүүрэх вэ?", f"${mix(t)}$ L of airag is poured into bottles of ${rat(b)}$ L. How many bottles are filled?", u(n),
             [(u(t * b), "wrong-operation", ("Хуваахын оронд үржүүлжээ.", "Multiplied instead of dividing.")), (u(t - b), "wrong-operation", ("Энэ нь нэг лонх дүүргэсний дараа үлдэх литр.", "That is the number of litres left after one bottle.")), (u(n - 1), "one-step-off"), (u(n + 2), "arith")],
             (f"${imp(t)} \\div {rat(b)} = {imp(t)} \\cdot {rat(1/b)} = {n}$ лонх.", f"${imp(t)} \\div {rat(b)} = {imp(t)} \\cdot {rat(1/b)} = {n}$ bottles."), ("Нийт айрагт нэг лонхны хэмжээ хэдэн удаа багтах вэ?", "How many times does one bottle fit into the whole amount?"), [f"Eq({n}*{S(b)}, {S(t)})"])


@G_.kind("multi-step", 2, [(Q(7, 2), 3, Q(3, 4)), (Q(5), 4, Q(2, 3)), (Q(17, 4), 5, Q(1, 2))])
def _(t, n, b):
    x = t - n * b
    u = lambda v: U(v, "кг", "kg")
    return P(f"Эмээ ${mix(t)}$ кг гурилтай байв. Нэг талханд ${rat(b)}$ кг гурил ордог. ${n}$ талх барьсны дараа хэдэн кг гурил үлдэх вэ?", f"Grandmother has ${mix(t)}$ kg of flour. One loaf takes ${rat(b)}$ kg. How much flour is left after she bakes ${n}$ loaves?", u(x),
             [(u(n * b), "missed-step", ("Энэ нь хэрэглэсэн гурил.", "That is the flour used.")), (u(t - b), "missed-one", ("Зөвхөн нэг талханд орох гурилыг хасжээ.", "Only the flour for one loaf was taken away.")), (u(x + b), "one-step-off"), (u(t + n * b), "wrong-operation")],
             (f"${n} \\cdot {rat(b)} = {mix(n*b)}$, ${mix(t)} - {mix(n*b)} = {mix(x)}$ кг.", f"${n} \\cdot {rat(b)} = {mix(n*b)}$ and ${mix(t)} - {mix(n*b)} = {mix(x)}$ kg."), (f"${n}$ талханд нийт хэдэн кг гурил орох вэ?", f"How much flour do ${n}$ loaves take?"), [f"Eq({S(t)} - {n}*{S(b)}, {S(x)})"])


ANIM = [("Хонь", "Sheep"), ("Ямаа", "Goats"), ("Үхэр", "Cattle"), ("Адуу", "Horses")]


@G_.kind("figure", 2, [((12, 9, 6, 3), 1), ((14, 8, 10, 8), 0), ((10, 6, 5, 3), 2)])
def _(vs, i):
    n = sum(vs)
    v = Q(vs[i], n)
    f = tuple({"mode": "barChart", "barChart": {"categories": [{"label": ANIM[j][k], "value": vs[j]} for j in range(4)], "step": 2, "unit": ("толгой", "animals")[k]}} for k in (0, 1))
    nm = [("хонь", "sheep"), ("ямаа", "goats"), ("үхэр", "cattle"), ("адуу", "horses")][i]
    return P(f"Диаграмм нэг айлын малын тоог харуулна. Нийт малын хэдий хэсэг нь {nm[0]} вэ? Хураасан бутархайгаар бичээрэй.", f"The chart shows the animals of one family. What fraction of all the animals are {nm[1]}? Write it in simplest form.", M(v),
             [(M(Q(vs[i], n - vs[i])), "part-to-part", ("Хуваарьт бусад мал биш, бүх малын тоо орно.", "The bottom is the number of all the animals, not of the others.")), (M(1 - v), "other-part"), (M(Q(1, 4)), "wrong-base", ("Дөрвөн төрлийн мал тэнцүү тоотой биш.", "The four kinds are not equal in number.")), (M(Q(1, vs[i])), "arith")],
             (f"Нийт ${' + '.join(map(str, vs))} = {n}$. ${F(vs[i], n)}{'' if v.q == n else ' = ' + rat(v)}$.", f"In total ${' + '.join(map(str, vs))} = {n}$. ${F(vs[i], n)}{'' if v.q == n else ' = ' + rat(v)}$."), ("Эхлээд нийт хэдэн мал байгааг олоорой.", "First find how many animals there are in all."), [f"Eq(Rational({vs[i]}, {'+'.join(map(str, vs))}), {S(v)})"], fig=f)


@G_.kind("multi-step", 2, [(120, Q(1, 3), Q(1, 4)), (180, Q(2, 5), Q(1, 3)), (200, Q(1, 4), Q(2, 5))])
def _(n, a, b):
    r = n - n * a
    x = r - r * b
    u = lambda v: U(v, "хуудас", "pages")
    return P(f"Ном ${n}$ хуудастай. Анужин эхний өдөр номын ${rat(a)}$ хэсгийг, маргааш нь үлдсэн хуудасны ${rat(b)}$ хэсгийг уншжээ. Одоо хэдэн хуудас үлдсэн бэ?", f"A book has ${n}$ pages. Anujin read ${rat(a)}$ of the book on the first day and ${rat(b)}$ of the remaining pages on the next day. How many pages are left?", u(x),
             [(u(n - n * a - n * b), "wrong-base", ("Хоёр дахь өдрийн хэсгийг бүх номоос биш, үлдсэн хуудаснаас авна.", "The second fraction is of the pages left, not of the whole book.")), (u(r * b), "missed-step", ("Энэ нь хоёр дахь өдөр уншсан хуудас.", "That is what was read on the second day.")), (u(r), "missed-step", ("Энэ нь эхний өдрийн дараа үлдсэн хуудас.", "That is what was left after the first day.")), (u(n * a + r * b), "other-part")],
             (f"Эхний өдрийн дараа ${n} - {n*a} = {r}$ хуудас үлдэв. ${r} \\cdot {rat(b)} = {r*b}$, ${r} - {r*b} = {x}$.", f"After the first day ${n} - {n*a} = {r}$ pages are left. ${r} \\cdot {rat(b)} = {r*b}$ and ${r} - {r*b} = {x}$."), ("Эхний өдрийн дараа хэдэн хуудас үлдсэн бэ?", "How many pages were left after the first day?"), [f"Eq(({n} - {n}*{S(a)})*(1 - {S(b)}), {x})"])


@G_.kind("reverse", 3, [(Q(2, 5), 18000), (Q(3, 8), 25000), (Q(4, 7), 9000)])
def _(f, l):
    v = l / (1 - f)
    return P(f"Тэмүүлэн мөнгөнийхөө ${rat(f)}$ хэсгээр ном авахад ${big(l)}$ төгрөг үлджээ. Тэр анх хэдэн төгрөгтэй байсан бэ?", f"Temuulen spent ${rat(f)}$ of his money on a book and had ${big(l)}$ tugriks left. How much did he have at first?", T(v),
             [(T(l / f), "wrong-base", (f"Үлдсэн мөнгө нь ${rat(f)}$ биш, ${rat(1-f)}$ хэсэг.", f"The money left is ${rat(1-f)}$ of it, not ${rat(f)}$.")), (T(v - l), "other-part", ("Энэ нь номын үнэ.", "That is the price of the book.")), (T(l + l * f), "wrong-base", ("Бутархайг үлдсэн мөнгөнөөс биш, анхны мөнгөнөөс авна.", "The fraction is of the money at first, not of what is left.")), (T(l * (1 - f)), "wrong-operation"), (T(v + 1000), "arith")],
             (f"Үлдсэн нь $1 - {rat(f)} = {rat(1-f)}$ хэсэг. ${F(1, f.q)}$ хэсэг нь ${big(l)} \\div {(1-f).p} = {big(l/(1-f).p)}$, анх ${big(l/(1-f).p)} \\cdot {f.q} = {big(v)}$ төгрөг.", f"What is left is $1 - {rat(f)} = {rat(1-f)}$. ${F(1, f.q)}$ of it is ${big(l)} \\div {(1-f).p} = {big(l/(1-f).p)}$, so he had ${big(l/(1-f).p)} \\cdot {f.q} = {big(v)}$ tugriks."),
             ("Үлдсэн мөнгө нь нийт мөнгөний хэдий хэсэг вэ?", "What fraction of all the money is left?"), [f"Eq({v} - {v}*{S(f)}, {l})"])


ING = [("Гурил", "Flour"), ("Мах", "Meat"), ("Сонгино", "Onion")]


@G_.kind("figure", 2, [(4, 6, (Q(1, 2), Q(3, 4), Q(1, 8)), 1), (3, 2, (Q(3, 4), Q(9, 10), Q(1, 5)), 0), (2, 5, (Q(2, 5), Q(1, 2), Q(1, 10)), 2)])
def _(p, q, vs, i):
    a = vs[i]
    x = a * q / p
    u = lambda v: U(v, "кг", "kg")
    tb = lambda k: table([("Орц", "Ingredient")[k], *[c[k] for c in ING]], [[("Хэмжээ (кг)", "Amount (kg)")[k], *[f"${rat(v)}$" for v in vs]]])
    nm = [("гурил", "flour"), ("мах", "meat"), ("сонгино", "onion")][i]
    return P(f"${p}$ хүний буузны орцыг өгөв.{tb(0)}${q}$ хүнд ижил буузыг хийхэд хэдэн кг {nm[0]} хэрэгтэй вэ?", f"These are the ingredients of buuz for ${p}$ people.{tb(1)}How many kilograms of {nm[1]} are needed to make the same buuz for ${q}$ people?", u(x),
             [(u(a * q), "missed-step", (f"Өгсөн хэмжээ нэг хүнийх биш, ${p}$ хүнийх.", f"The amount given is for ${p}$ people, not for one.")), (u(a * p / q), "upside-down", ("Хүний тоог урвуу харьцуулжээ.", "The numbers of people were compared the wrong way round.")), (u(a / p), "missed-step", ("Энэ нь нэг хүнд ногдох хэмжээ.", "That is the amount for one person.")), (u(a + abs(q - p)), "wrong-operation")],
             (f"Нэг хүнд ${rat(a)} \\div {p} = {rat(a/p)}$ кг. ${q}$ хүнд ${rat(a/p)} \\cdot {q} = {mix(x)}$ кг.", f"One person: ${rat(a)} \\div {p} = {rat(a/p)}$ kg. For ${q}$ people: ${rat(a/p)} \\cdot {q} = {mix(x)}$ kg."), ("Нэг хүнд хэдэн кг ногдох вэ?", "How much is needed for one person?"), [f"Eq({S(a)}/{p}*{q}, {S(x)})"])


@G_.kind("multi-step", 3, [(5, Q(3, 4)), (4, Q(3, 5)), (7, Q(5, 6))])
def _(t, b):
    qn = t / b
    n = qn.p // qn.q
    x = t - n * b
    u = lambda v: U(v, "м", "m")
    return P(f"${t}$ м туузнаас ${rat(b)}$ м урттай хэсгүүдийг аль болох олныг хайчлав. Хэдэн метр тууз илүүдэх вэ?", f"As many pieces of ${rat(b)}$ m as possible are cut from a ${t}$ m ribbon. How many metres of ribbon are left over?", u(x),
             [(u(qn - n), "wrong-base", (f"Энэ нь нэг хэсгийн уртын бутархай. Метрээр олохдоо ${rat(b)}$-ээр үржүүлнэ.".replace(f"${rat(b)}$-ээр", WF(b, "ins")), f"That is a fraction of one piece. Multiply it by ${rat(b)}$ to get metres.")), (u(b - x), "other-part", ("Энэ нь дахин нэг хэсэг гаргахад дутах урт.", "That is what is missing for one more piece.")), (u(t - b), "missed-step"), (u(x / 2), "arith")],
             (f"${t} \\div {rat(b)} = {mix(qn)}$, бүтэн ${n}$ хэсэг гарна. ${n} \\cdot {rat(b)} = {mix(n*b)}$, ${t} - {mix(n*b)} = {rat(x)}$ м.", f"${t} \\div {rat(b)} = {mix(qn)}$, so there are ${n}$ full pieces. ${n} \\cdot {rat(b)} = {mix(n*b)}$ and ${t} - {mix(n*b)} = {rat(x)}$ m."), ("Эхлээд бүтэн хэдэн хэсэг гарахыг олоорой.", "First find how many full pieces there are."), [f"Eq({n}*{S(b)} + {S(x)}, {t})", f"{S(x)} < {S(b)}"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолтод ямар алдаа гарсныг олж, асуусан зөв хариуг бичнэ.", "Find what went wrong, then write the right answer that is asked for."),
         ("Бутархайн түгээмэл алдааг таньж засах.", "Recognise and correct the usual mistakes with fractions."),
         ("Хариу боломжтой эсэхийг тооны хэмжээгээр нь эхлээд шалгана.", "First check from the size of the numbers whether the answer is possible."))


@G.kind("find-the-mistake", 1, [(Q(1, 2), Q(1, 3)), (Q(2, 5), Q(1, 4)), (Q(3, 4), Q(1, 6))])
def _(a, b):
    s, w, n = a + b, Q(a.p + b.p, a.q + b.q), ilcm(a.q, b.q)
    return P(f"Билгүүн ${rat(a)} + {rat(b)} = {F(a.p + b.p, a.q + b.q)}$ гэж бичжээ. Алдааг нь олоод зөв нийлбэрийг бичээрэй.", f"Bilguun wrote ${rat(a)} + {rat(b)} = {F(a.p + b.p, a.q + b.q)}$. Find the mistake and write the right sum.", M(s),
             [(M(w), "tops-and-bottoms"), (M(Q(a.p + b.p, n)), "one-side-only", ("Хуваарийг солиход хүртвэр ч өөрчлөгдөнө.", "When the bottom changes, the top changes too.")), (M(Q(a.p + b.p, max(a.q, b.q))), "tops-and-bottoms"), (M(a * b), "wrong-operation")],
             (f"Хүртвэр, хуваарийг тус тусад нь нэмжээ. ${rat(w)} < {rat(a)}$ тул хариу боломжгүй. Зөв нь ${over(a, n)} + {over(b, n)} = {rat(s)}$." if w < a else f"Хүртвэр, хуваарийг тус тусад нь нэмжээ. Зөв нь ${over(a, n)} + {over(b, n)} = {rat(s)}$.", f"Tops and bottoms were added separately. Since ${rat(w)} < {rat(a)}$, the answer is impossible. The right sum is ${over(a, n)} + {over(b, n)} = {rat(s)}$."),
             (f"Нийлбэр нь ${rat(a)}$ тооноос бага байж болох уу?", f"Can the sum be less than ${rat(a)}$?"), [f"Eq({S(a)} + {S(b)}, {S(s)})", f"{S(w)} < {S(a)}"])


@G.kind("find-the-mistake", 1, [(2, 3, 4), (3, 5, 3), (1, 4, 5)])
def _(a, b, k):
    v, w = Q(a, b), Q(a + k, b + k)
    n = ilcm(v.q, w.q)
    f = F(a + k, b + k)
    return P(f"Марал ${F(a, b)}$ бутархайн хүртвэр, хуваарь дээр ${k}$-ийг нэмээд ${F(a, b)} = {f}$ гэж бичжээ. Үнэндээ энэ хоёр бутархайн аль нь их вэ?".replace(f"${k}$-ийг", W(k, "acc")), f"Maral added ${k}$ to the top and bottom of ${F(a, b)}$ and wrote ${F(a, b)} = {f}$. Which of the two fractions is really larger?", f"${f}$",
             [(f"${F(a, b)}$", "wrong-choice"), (("тэнцүү", "they are equal"), "added-same"), (("жишиж болохгүй", "they cannot be compared"), "wrong-reason", ("Аль ч хоёр бутархайг жишиж болно.", "Any two fractions can be compared."))],
             (f"${F(a, b)} = {over(v, n)}$, ${f} = {over(w, n)}$. Ижил тоо нэмэхэд бутархайн утга өөрчлөгддөг.", f"${F(a, b)} = {over(v, n)}$ and ${f} = {over(w, n)}$. Adding the same number changes the value of a fraction."),
             ("Хоёр бутархайг ижил хуваарьтай болгоорой.", "Give the two fractions the same denominator."), [f"Rational({a+k},{b+k}) > Rational({a},{b})"])


@G.kind("figure", 1, [((0, 6, 9, 12), 2), ((0, 4, 8, 10, 12), 2), ((0, 6, 8, 12), 1)])
def _(cut, i):
    v = Q(cut[i + 1] - cut[i], 12)
    n = len(cut) - 1
    pts = {"a": (0, 0), "b": (12, 0), "c": (12, 2), "d": (0, 2), "p": (cut[i], 0), "q": (cut[i + 1], 0), "r": (cut[i + 1], 2), "s": (cut[i], 2), "m": (0, 1), "n": (12, 1)}
    obj = [polygon("p", "q", "r", "s", color="accent", fill=True), seg("m", "n", color=GREY, dashed=True)]
    for x in range(1, 12):
        if x not in cut:
            pts[f"u{x}"], pts[f"v{x}"] = (x, 0), (x, 2)
            obj.append(seg(f"u{x}", f"v{x}", color=GREY, dashed=True))
    obj.append(polygon("a", "b", "c", "d"))
    for x in cut[1:-1]:
        pts[f"u{x}"], pts[f"v{x}"] = (x, 0), (x, 2)
        obj.append(seg(f"u{x}", f"v{x}"))
    return P(f"Номин «Зурвас ${n}$ хэсэгтэй, нэг нь будсан тул ${F(1, n)}$ хэсэг нь будагдсан» гэв. Зурвасын хэдий хэсэг нь үнэндээ будагдсан бэ?", f"Nomin says: “The strip has ${n}$ parts and one is shaded, so ${F(1, n)}$ is shaded.” What fraction of the strip is really shaded?", M(v),
             [(M(Q(1, n)), "wrong-base", ("Хэсгүүд нь тэнцүү биш.", "The parts are not equal.")), (M(1 - v), "other-part"), (M(Q(1, 12)), "one-part-only", ("Будсан хэсэгт олон жижиг багана багтана.", "The shaded part covers more than one narrow column.")), (M(v * 2), "arith")],
             (f"Хэсгүүд тэнцүү биш. $12$ тэнцүү баганын ${cut[i+1]-cut[i]}$ нь будсан: ${F(cut[i+1]-cut[i], 12)} = {rat(v)}$.", f"The parts are not equal. ${cut[i+1]-cut[i]}$ of $12$ equal columns are shaded: ${F(cut[i+1]-cut[i], 12)} = {rat(v)}$."),
             ("Зурвасыг тасархай шугамаар тэнцүү баганад хуваасныг ашиглаарай.", "Use the dashed lines, which cut the strip into equal columns."), [f"Eq(Rational({cut[i+1]} - {cut[i]}, 12), {S(v)})"], fig=geo_fig(pts, obj, height=80))


@G.kind("find-the-mistake", 2, [(Q(3, 4), Q(2, 3)), (Q(5, 6), Q(1, 2)), (Q(4, 9), Q(2, 5))])
def _(a, b):
    s, w = a / b, b / a
    return P(f"Сүхээ ${rat(a)} \\div {rat(b)} = {rat(1/a)} \\cdot {rat(b)} = {rat(w)}$ гэж бодов. Алдааг нь олоод зөв хариуг холимог тоогоор бичээрэй.", f"Sukhee wrote ${rat(a)} \\div {rat(b)} = {rat(1/a)} \\cdot {rat(b)} = {rat(w)}$. Find the mistake and write the right answer as a mixed number.", M(s),
             [(M(w), "flip-wrong"), (M(a * b), "not-flipped"), (M(1 / (a * b)), "flip-wrong"), (M(s + 1), "wrong-whole")],
             (f"Хуваагдагчийг урвуулсан нь буруу. ${rat(a)} \\cdot {rat(1/b)} = {imp(s)} = {mix(s)}$.", f"The first fraction was flipped by mistake. ${rat(a)} \\cdot {rat(1/b)} = {imp(s)} = {mix(s)}$."), ("Аль бутархайг урвуулсан байна вэ?", "Which fraction was flipped?"), [f"Eq({S(a)}/{S(b)}, {S(s)})", f"Ne({S(w)}, {S(s)})"])


@G.kind("find-the-mistake", 2, [(5, 1, 2, 3, 4), (7, 1, 3, 5, 6), (4, 2, 1, 4, 5)])
def _(w1, a, w2, b, d):
    s = w1 + Q(a, d) - w2 - Q(b, d)
    bad = w1 - w2 + Q(b - a, d)
    return P(f"Анужин ${w1}{F(a, d)} - {w2}{F(b, d)} = {w1-w2}{F(b-a, d)}$ гэж бодов. Бутархай хэсгийг ${b} - {a}$ гэж хассан нь буруу. Зөв хариуг олоорой.", f"Anujin wrote ${w1}{F(a, d)} - {w2}{F(b, d)} = {w1-w2}{F(b-a, d)}$. It was wrong to subtract the fraction parts as ${b} - {a}$. Find the right answer.", M(s),
             [(M(bad), "no-regroup"), (M(s + 1), "wrong-whole"), (M(w1 - w2), "whole-part-lost", ("Бутархай хэсгийг орхижээ.", "The fraction part was left out.")), (M(s - 1), "wrong-whole")],
             (f"${w1}{F(a, d)} = {w1-1}{F(a+d, d)}$. ${w1-1}{F(a+d, d)} - {w2}{F(b, d)} = {mix(s)}$.",) * 2, (f"${w1}{F(a, d)}$ тооны нэг бүхлийг задлаарай.", f"Break up one whole of ${w1}{F(a, d)}$."), [f"Eq({w1} + Rational({a},{d}) - {w2} - Rational({b},{d}), {S(s)})", f"Ne({S(bad)}, {S(s)})"])


@G.kind("find-the-mistake", 2, [(Q(5, 2), Q(10, 3)), (Q(3, 2), Q(5, 2)), (Q(13, 4), Q(7, 3))])
def _(a, b):
    fl = lambda v: v.p // v.q
    s = a * b
    w = fl(a) * fl(b) + (a - fl(a)) * (b - fl(b))
    return P(f"Дорж ${mix(a)} \\cdot {mix(b)} = {mix(w)}$ гэж бодов. Бүхэл хэсгүүдийг, бутархай хэсгүүдийг тус тусад нь үржүүлжээ. Зөв үржвэрийг холимог тоогоор бичээрэй.", f"Dorj wrote ${mix(a)} \\cdot {mix(b)} = {mix(w)}$. He multiplied the whole parts and the fraction parts separately. Write the right product as a mixed number.", M(s),
             [(M(w), "parts-separately"), (M(fl(a) * fl(b) + (a - fl(a)) + (b - fl(b))), "parts-separately"), (M(a + b), "wrong-operation"), (M(s + 1), "wrong-whole")],
             (f"${imp(a)} \\cdot {imp(b)} = {imp(s)} = {mix(s)}$.",) * 2, ("Холимог тоонуудыг бутархай болгоорой.", "Turn the mixed numbers into fractions."), [f"Eq({S(a)}*{S(b)}, {S(s)})", f"Ne({S(w)}, {S(s)})"])


@G.kind("find-the-mistake", 3, [(("\\frac{2}{3} + \\frac{1}{5} = \\frac{2}{15} + \\frac{1}{15}", "= \\frac{3}{15}", "= \\frac{1}{5}"), 1, ("Хуваарийг солиход хүртвэр ч өөрчлөгдөнө: $\\frac{2}{3} = \\frac{10}{15}$, $\\frac{1}{5} = \\frac{3}{15}$. Зөв хариу $\\frac{13}{15}$.", "When the bottom changes, so does the top: $\\frac{2}{3} = \\frac{10}{15}$ and $\\frac{1}{5} = \\frac{3}{15}$. The right answer is $\\frac{13}{15}$."), ("Ne(Rational(2,3) + Rational(1,5), Rational(3,15))", "Eq(Rational(2,15) + Rational(1,15), Rational(3,15))", "Eq(Rational(3,15), Rational(1,5))")),
                                 (("3\\frac{1}{3} \\div \\frac{5}{6} = \\frac{10}{3} \\div \\frac{5}{6}", "= \\frac{10}{3} \\cdot \\frac{5}{6}", "= \\frac{50}{18}"), 2, ("Хуваагчийг урвуулаагүй байна. Зөв нь $\\frac{10}{3} \\cdot \\frac{6}{5} = 4$.", "The divisor was not flipped. It should be $\\frac{10}{3} \\cdot \\frac{6}{5} = 4$."), ("Eq(3 + Rational(1,3), Rational(10,3))", "Ne(Rational(10,3)/Rational(5,6), Rational(10,3)*Rational(5,6))", "Eq(Rational(10,3)*Rational(5,6), Rational(50,18))")),
                                 (("2\\frac{1}{4} \\cdot \\frac{2}{3} = \\frac{9}{4} \\cdot \\frac{2}{3}", "= \\frac{18}{12}", "= \\frac{2}{3}"), 3, ("Хураахдаа хүртвэр, хуваарийг сольжээ. $\\frac{18}{12} = \\frac{3}{2} = 1\\frac{1}{2}$.", "Top and bottom were swapped when simplifying. $\\frac{18}{12} = \\frac{3}{2} = 1\\frac{1}{2}$."), ("Eq(2 + Rational(1,4), Rational(9,4))", "Eq(Rational(9,4)*Rational(2,3), Rational(18,12))", "Ne(Rational(18,12), Rational(2,3))"))])
def _(ls, i, why, ck):
    tb = lambda k: table([("Мөр", "Line")[k], ("Бодолт", "Working")[k]], [[f"${n+1}$", f"${l}$"] for n, l in enumerate(ls)])
    return P(f"Бодолтын аль мөрөнд анхны алдаа гарсан бэ? Мөрийн дугаарыг бичээрэй.{tb(0)}", f"Find the first mistake and write the number of its line.{tb(1)}", f"${i}$",
             [(f"${n}$", "wrong-line") for n in (1, 2, 3) if n != i] + [(("алдаа байхгүй", "there is no mistake"), "wrong-line")], why, ("Мөр бүрийг тусад нь дахин бодож шалгаарай.", "Work out each line again on its own."), list(ck))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Хаалт, дараа нь үржүүлэх ба хуваах, эцэст нь нэмэх ба хасах үйлдлийг хийнэ.", "Brackets first, then multiply and divide, then add and subtract."),
         ("Бутархайн хэд хэдэн үйлдлийг нэг бодлогод хослуулах, буцааж бодох.", "Combine several fraction operations and work backwards."),
         ("Алхам бүрийн хариуг хурааж яваарай.", "Simplify after every step."))


@H.kind("multi-step", 2, [(Q(1, 3), "+", Q(3, 5), "\\cdot", Q(5, 6)), (Q(5, 6), "-", Q(1, 2), "\\cdot", Q(1, 3)), (Q(7, 8), "-", Q(1, 6), "\\div", Q(2, 3))])
def _(a, p, b, m, c):
    t = b * c if m == "\\cdot" else b / c
    ad = lambda x, y: x + y if p == "+" else x - y
    s = ad(a, t)
    o = ad(a, b) * c if m == "\\cdot" else ad(a, b) / c
    return P(f"Бодоорой: ${rat(a)} {p} {rat(b)} {m} {rat(c)}$.", f"Work out ${rat(a)} {p} {rat(b)} {m} {rat(c)}$.", M(s),
             [(M(o), "order-of-operations"), (M(t), "missed-step"), (M(a + t if p == "-" else a * t), "wrong-operation"), (M(s / 2), "arith")],
             (f"${rat(b)} {m} {rat(c)} = {rat(t)}$, ${rat(a)} {p} {rat(t)} = {rat(s)}$.",) * 2, ("Аль үйлдлийг түрүүлж хийх вэ?", "Which operation comes first?"), [f"Eq({S(a)} {p} {S(b)}{'*' if m[1] == 'c' else '/'}{S(c)}, {S(s)})"])


@H.kind("multi-step", 2, [(Q(3, 4), "-", Q(1, 3), "\\div", Q(5, 6)), (Q(1, 2), "+", Q(2, 5), "\\cdot", Q(5, 6)), (Q(5, 6), "-", Q(1, 4), "\\div", Q(7, 8))])
def _(a, p, b, m, c):
    d = a + b if p == "+" else a - b
    s = d * c if m == "\\cdot" else d / c
    o = b * c if m == "\\cdot" else b / c
    return P(f"Бодоорой: $\\left({rat(a)} {p} {rat(b)}\\right) {m} {rat(c)}$.", f"Work out $\\left({rat(a)} {p} {rat(b)}\\right) {m} {rat(c)}$.", M(s),
             [(M(a + o if p == "+" else a - o), "order-of-operations", ("Хаалт доторхыг түрүүлж бодно.", "Work out the bracket first.")), (M(d * c), "not-flipped") if m == "\\div" else (M(d / c), "flip-wrong", ("Үржүүлэхэд бутархайг урвуулахгүй.", "Do not flip a fraction when multiplying.")), (M(d), "missed-step"), (M(s * 2), "arith")],
             (f"${rat(a)} {p} {rat(b)} = {rat(d)}$, ${rat(d)} {m} {rat(c)} = {rat(s)}$.",) * 2, ("Хаалт доторхыг эхлээд бодоорой.", "Start with the bracket."), [f"Eq(({S(a)} {p} {S(b)}){'*' if m[1] == 'c' else '/'}{S(c)}, {S(s)})"])


@H.kind("figure", 2, [(1,), (2,), (3,)])
def _(k):
    pts = {"a": (0, 0), "b": (8, 0), "c": (8, 8), "d": (0, 8), "m": (4, 0), "n": (4, 8), "o": (4, 4), "e": (8, 4), "w": (0, 4)}
    fr = polygon("a", "b", "c", "d")
    if k == 1:
        pts.update(p=(6, 0), q=(6, 4), r=(4, 2), s=(8, 2), t=(6, 2))
        obj = [polygon("o", "e", "c", "n", color="accent", fill=True), polygon("m", "p", "t", "r", color="accent", fill=True), fr, seg("m", "n"), seg("o", "e"), seg("p", "q"), seg("r", "s")]
        v, parts = Q(5, 16), (Q(1, 4), Q(1, 16))
        bad = [(Q(1, 3), "wrong-base"), (Q(2, 6), "wrong-base"), (Q(3, 8), "arith"), (Q(1, 4), "missed-one")]
    elif k == 2:
        pts.update(p=(6, 0), q=(6, 4))
        obj = [polygon("a", "m", "n", "d", color="accent", fill=True), polygon("m", "p", "q", "o", color="accent", fill=True), fr, seg("m", "n"), seg("o", "e"), seg("p", "q")]
        v, parts = Q(5, 8), (Q(1, 2), Q(1, 8))
        bad = [(Q(1, 2), "missed-one"), (Q(3, 4), "arith"), (Q(3, 8), "other-part")]
    else:
        obj = [polygon("w", "o", "n", "d", color="accent", fill=True), polygon("o", "b", "e", color="accent", fill=True), fr, seg("m", "n"), seg("w", "e"), seg("o", "b")]
        v, parts = Q(3, 8), (Q(1, 4), Q(1, 8))
        bad = [(Q(2, 5), "wrong-base"), (Q(1, 2), "arith"), (Q(1, 4), "missed-one")]
    x, y = parts
    n = v.q
    return P("Квадратыг тэнцүү хэсгүүдэд хувааж, зарим хэсгийг нь дахин тэнцүү хуваажээ. Квадратын хэдий хэсэг нь будагдсан бэ?", "A square is cut into equal parts, and some of the parts are cut again into equal parts. What fraction of the square is shaded?", M(v),
             [(M(b), t, ("Хэсгүүд нь өөр хэмжээтэй тул шууд тоолж болохгүй.", "The parts have different sizes, so they cannot simply be counted.")) if t == "wrong-base" else (M(b), t) for b, t in bad],
             (f"Том хэсэг нь ${rat(x)}$, жижиг хэсэг нь ${rat(y)}$. ${over(x, n)} + {rat(y)} = {rat(v)}$.", f"The large part is ${rat(x)}$ and the small part is ${rat(y)}$. ${over(x, n)} + {rat(y)} = {rat(v)}$."),
             ("Будсан хэсэг тус бүр квадратын хэдий хэсэг вэ?", "What fraction of the square is each shaded part?"), [f"Eq({S(x)} + {S(y)}, {S(v)})"], fig=geo_fig(pts, obj, height=150))


@H.kind("multi-step", 2, [(Q(3, 5), Q(1, 4)), (Q(5, 8), Q(1, 5)), (Q(4, 9), Q(3, 8))])
def _(a, b):
    s = a * (1 - b)
    return P(f"Ангийн ${rat(a)}$ хэсэг нь охид. Охидын ${rat(b)}$ хэсэг нь нүдний шил зүүдэг. Шил зүүдэггүй охид ангийн хэдий хэсэг вэ?", f"${rat(a)}$ of a class are girls. ${rat(b)}$ of the girls wear glasses. What fraction of the class are girls without glasses?", M(s),
             [(M(a * b), "other-part", ("Энэ нь шил зүүдэг охид.", "Those are the girls with glasses.")), (M(a - b), "wrong-base", ("Хоёр дахь бутархай ангийн биш, охидын хэсэг.", "The second fraction is of the girls, not of the class.")), (M(1 - b), "wrong-base", ("Энэ нь ангийн биш, охидын хэсэг.", "That is a fraction of the girls, not of the class.")), (M(1 - a * b), "other-part")],
             (f"Охидын $1 - {rat(b)} = {rat(1-b)}$ хэсэг нь шилгүй. ${rat(a)} \\cdot {rat(1-b)} = {rat(s)}$.", f"$1 - {rat(b)} = {rat(1-b)}$ of the girls have no glasses. ${rat(a)} \\cdot {rat(1-b)} = {rat(s)}$."), ("Охидын хэдий хэсэг нь шил зүүдэггүй вэ?", "What fraction of the girls do not wear glasses?"), [f"Eq({S(a)} - {S(a)}*{S(b)}, {S(s)})"])


@H.kind("reverse", 3, [(Q(2, 3), Q(1, 3), 1, Q(3, 4)), (Q(3, 5), Q(1, 4), -1, Q(5, 6)), (Q(4, 9), Q(1, 12), 1, Q(3, 2))])
def _(k, c, g, x):
    r = k * x + g * c
    w = ("нэмэхэд", "added", "+", "-") if g > 0 else ("хасахад", "subtracted", "-", "+")
    back = r - g * c
    return P(f"Нэг тоог {WF(k, 'ins')} үржүүлээд, дараа нь {WF(c, 'acc')} {w[0]} ${rat(r)}$ гарав. Анхны тоог олоорой.", f"A number was multiplied by ${rat(k)}$, then ${rat(c)}$ was {w[1]}, and the result was ${rat(r)}$. Find the number.", M(x),
             [(M(back * k), "wrong-operation", ("Үржүүлэхийг хуваах үйлдлээр буцаана.", "Undo the multiplication by dividing.")), (M(back), "missed-step"), (M((r + g * c) / k), "wrong-operation", ("Сүүлийн үйлдлийг урвуу үйлдлээр нь буцаана.", "Undo the last step with the opposite operation.")), (M(r * k + g * c), "wrong-order", ("Үйлдлүүдийг урагш биш, буцаан хийнэ.", "Work backwards, not forwards.")), (M(x * 2), "arith")],
             (f"Буцааж бодно: ${rat(r)} {w[3]} {rat(c)} = {rat(back)}$, ${rat(back)} \\div {rat(k)} = {mix(x)}$.", f"Work backwards: ${rat(r)} {w[3]} {rat(c)} = {rat(back)}$, then ${rat(back)} \\div {rat(k)} = {mix(x)}$."), ("Хамгийн сүүлд хийсэн үйлдлээс эхэлж буцаагаарай.", "Undo the last operation first."), [f"Eq({S(k)}*{S(x)} {w[2]} {S(c)}, {S(r)})"])


@H.kind("explain", 3, [("Тоог хуваахад хариу нь тэр тооноос үргэлж бага гардаг", "Dividing a number always gives something smaller than the number", 0, "3 \\div \\frac{1}{2} = 6", "3/Rational(1,2) > 3",
                        ("Бүхэл тоогоор төдийгүй бутархайгаар шалгаарай.", "Test it with fractions too, not only with whole numbers.")),
                       ("Нэгээс бага хоёр эерэг бутархайг үржүүлэхэд хариу хоёулангаас нь үргэлж бага гардаг", "When two positive fractions less than one are multiplied, the result is always less than both", 1, "\\frac{1}{2} \\cdot \\frac{2}{3} = \\frac{1}{3}", "Rational(1,2)*Rational(2,3) < Min(Rational(1,2), Rational(2,3))",
                        ("$1$-ээс бага эерэг тоогоор үржүүлэхэд тоо багасдаг. Хэд хэдэн жишээгээр шалгаарай.", "Multiplying by a positive number less than $1$ makes a number smaller. Test it with several examples.")),
                       ("Хуваарь нь том бутархай үргэлж бага байдаг", "The fraction with the larger denominator is always the smaller one", 0, "\\frac{5}{6} > \\frac{1}{2}", "Rational(5,6) > Rational(1,2)",
                        ("Хүртвэр нь өөр бутархайнуудыг жишээрэй.", "Compare fractions with different tops."))])
def _(mn, en, yes, ex, ck, tip):
    y, n = ("Тийм", "Yes"), ("Үгүй", "No")
    a, b = (y, n) if yes else (n, y)
    w = (f"Үргэлж үнэн. Бутархайн зөвхөн нэг хэсгийг авч байгаа тул хариу багасна. Жишээ нь ${ex}$.", f"It is always true. Only a part of the fraction is taken, so the result is smaller. For example ${ex}$.") if yes else (f"Нэг эсрэг жишээ хангалттай: ${ex}$.", f"One example against it is enough: ${ex}$.")
    return P(f"Ганаа «{mn}» гэв. Энэ үргэлж үнэн үү? Жишээгээр шалгаад «Тийм» эсвэл «Үгүй» гэж бичээрэй.", f"Ganaa says: “{en}.” Is this always true? Test it with examples and write “Yes” or “No”.", a,
             [(b, "wrong-reason", tip), (("Зөвхөн бүхэл тоонд", "Only for whole numbers"), "wrong-reason"), (("Зөвхөн ижил хуваарьтай үед", "Only with equal denominators"), "wrong-reason")],
             w, ("Хэд хэдэн өөр жишээ авч үзээрэй.", "Try several different examples."), [ck])


@H.kind("compare", 3, [((Q(3, 4), Q(1, 2), Q(5, 6), Q(2, 3)),), ((Q(2, 5), Q(3, 4), Q(1, 3), Q(7, 12)),), ((Q(3, 8), Q(2, 3), Q(1, 4), Q(1, 2)),)])
def _(v):
    hi, lo = max(v), min(v)
    s = sorted(v)
    x = hi / lo
    return P(f"${',{0} '.format(chr(92)).join(rat(a) for a in v)}$ бутархайнуудаас хоёрыг авч, нэгийг нь нөгөөд нь хуваана. Гарч болох хамгийн их ногдворыг холимог тоогоор бичээрэй.", f"Take two of the fractions ${',{0} '.format(chr(92)).join(rat(a) for a in v)}$ and divide one by the other. Write the largest possible quotient as a mixed number.", M(x),
             [(M(hi / s[2]), "wrong-choice", ("Их тоонд хуваахад ногдвор бага гарна.", "Dividing by a large number gives a small quotient.")), (M(s[2] / lo), "wrong-choice", ("Хуваагдагч нь хамгийн их байх ёстой.", "The number being divided should be the largest.")), (M(hi / s[1]), "wrong-choice", ("Хуваагч нь хамгийн бага байх ёстой.", "The divisor should be the smallest.")), (M(hi * lo), "not-flipped")],
             (f"Хамгийн ихийг хамгийн багад хуваана: ${rat(hi)} \\div {rat(lo)} = {mix(x)}$.", f"Divide the largest by the smallest: ${rat(hi)} \\div {rat(lo)} = {mix(x)}$."), ("Ногдвор их байхын тулд хуваагч ямар байх ёстой вэ?", "What should the divisor be like to make the quotient large?"), [f"Eq(Max({','.join(f'{S(a)}/{S(b)}' for a in v for b in v if a != b)}), {S(x)})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхамтай, арга олж бодох бодлого.", "Stretch problems that need a plan and several steps."),
         ("Бутархайн мэдлэгээ шинэ нөхцөлд ашиглах.", "Use what you know about fractions in new situations."),
         ("Зургаар дүрслэх, эсвэл хялбар тохиолдлоос эхлэх нь тусална.", "A drawing or a simpler case first will help."))


@X.kind("multi-step", 4, [(Q(1, 2), Q(1, 3), 8), (Q(2, 5), Q(1, 4), 14), (Q(3, 8), Q(1, 3), 21)])
def _(a, b, k):
    r = 1 - a - b
    n = k / r
    u = lambda v: U(v, "мал", "animals") if Q(v).q == 1 else None
    return P(f"Малчны малын ${rat(a)}$ хэсэг нь хонь, ${rat(b)}$ хэсэг нь ямаа, үлдсэн ${k}$ нь адуу. Малчин нийт хэдэн малтай вэ?", f"${rat(a)}$ of a herder's animals are sheep, ${rat(b)}$ are goats, and the other ${k}$ are horses. How many animals are there in all?", u(n),
             [(u(n - k), "other-part", ("Энэ нь хонь, ямааны тоо.", "That is the number of sheep and goats.")), (u(n * a), "one-part-only", ("Энэ нь хонины тоо.", "That is the number of sheep.")), (u(k * r.q), "missed-step") if r.p != 1 else (u(n + k), "arith"), (u(n * b), "one-part-only", ("Энэ нь ямааны тоо.", "That is the number of goats."))],
             (f"Адуу нь $1 - {rat(a)} - {rat(b)} = {rat(r)}$ хэсэг. ${k} \\div {rat(r)} = {n}$.", f"The horses are $1 - {rat(a)} - {rat(b)} = {rat(r)}$ of all. ${k} \\div {rat(r)} = {n}$."), ("Адуу нь нийт малын хэдий хэсэг вэ?", "What fraction of the animals are horses?"), [f"Eq({n}*{S(a)} + {n}*{S(b)} + {k}, {n})"])


@X.kind("modelling", 5, [(6, 3), (12, 4), (10, 15)])
def _(a, b):
    r = Q(1, a) + Q(1, b)
    t = 1 / r
    u = lambda v: U(v, "цаг", "hours")
    return P(f"Усан санг нэг хоолой ${a}$ цагт, нөгөө хоолой ${b}$ цагт дүүргэдэг. Хоёр хоолойг зэрэг нээвэл сан хэдэн цагт дүүрэх вэ?", f"One pipe fills a pool in ${a}$ hours, another fills it in ${b}$ hours. How many hours does it take with both pipes open?", u(t),
             [(u(Q(a + b, 2)), "wrong-operation", ("Дундаж биш: хоёр хоолой хамтдаа илүү хурдан дүүргэнэ.", "It is not the average: two pipes together are faster.")), (u(a + b), "wrong-operation", ("Хоёулаа нээлттэй бол хугацаа багасна.", "With both open it takes less time.")), (u(abs(a - b)), "wrong-operation"), (u(min(a, b)), "wrong-choice", ("Нөгөө хоолой ч бас ус нэмж байгаа.", "The other pipe adds water too."))],
             (f"Нэг цагт ${F(1, a)} + {F(1, b)} = {rat(r)}$ хэсэг дүүрнэ. Бүтэн сан $1 \\div {rat(r)} = {t}$ цагт дүүрнэ.", f"In one hour ${F(1, a)} + {F(1, b)} = {rat(r)}$ of it is filled. The whole pool takes $1 \\div {rat(r)} = {t}$ hours."), ("Хоёр хоолой нэг цагт сангийн хэдий хэсгийг дүүргэх вэ?", "What fraction of the pool do both pipes fill in one hour?"), [f"Eq({t}*(Rational(1,{a}) + Rational(1,{b})), 1)"])


@X.kind("multi-step", 5, [(6,), (8,), (10,)])
def _(n):
    v = Q(n, n + 1)
    f = lambda k: f"\\frac{{1}}{{{k} \\cdot {k+1}}}"
    e = f"{f(1)} + {f(2)} + {f(3)} + \\ldots + {f(n)}"
    return P(f"Эхлээд хоёр, гурав, дөрвөн нэмэгдэхүүний нийлбэрийг олж, зүй тогтлыг хараарай. Дараа нь бүх нийлбэрийг бичээрэй: ${e}$.", f"First find the sum of two, three and four terms and look for a pattern. Then write the whole sum: ${e}$.", M(v),
             [(M(Q(n - 1, n)), "one-step-off"), (M(Q(n + 1, n + 2)), "one-step-off"), (M(Q(1, n + 1)), "tops-and-bottoms", ("Энэ нь эхний нэмэгдэхүүн $\\frac{1}{2}$-ээс бага тул нийлбэр байж чадахгүй.", "This is less than the first term, $\\frac{1}{2}$, so it cannot be the sum."))],
             (f"$\\frac{{1}}{{2}} + \\frac{{1}}{{6}} = \\frac{{2}}{{3}}$, $\\frac{{2}}{{3}} + \\frac{{1}}{{12}} = \\frac{{3}}{{4}}$, $\\frac{{3}}{{4}} + \\frac{{1}}{{20}} = \\frac{{4}}{{5}}$. ${n}$ нэмэгдэхүүнд ${rat(v)}$ гарна.", f"$\\frac{{1}}{{2}} + \\frac{{1}}{{6}} = \\frac{{2}}{{3}}$, $\\frac{{2}}{{3}} + \\frac{{1}}{{12}} = \\frac{{3}}{{4}}$, $\\frac{{3}}{{4}} + \\frac{{1}}{{20}} = \\frac{{4}}{{5}}$. With ${n}$ terms it is ${rat(v)}$."),
             ("Нийлбэрийн хүртвэр, хуваарь нэмэгдэхүүний тоотой хэрхэн холбогдож байна вэ?", "How do the top and bottom of each sum depend on the number of terms?"), [f"Eq({' + '.join(f'Rational(1,{k*(k+1)})' for k in range(1, n+1))}, {S(v)})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
