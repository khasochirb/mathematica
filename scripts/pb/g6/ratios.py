# -*- coding: utf-8 -*-
"""Grade 6 · Ratios and rates.

Skill: write a ratio in the order asked, scale it up or down by multiplying
both numbers, compare ratios by making one number equal, and use the amount
for one to answer questions about speed, price and shares.
What goes wrong: the order is swapped, a part is compared with the other part
in place of the whole, the same number is added to both, the division is done
the wrong way round, total prices are compared in place of unit prices.
Can do it: solve a story with a ratio or a rate in two or three steps, from a
table, a tape or a graph, and check that the answer makes sense.
"""
from math import gcd

from bank_kit import WHY, F, Part, W, big, plane, rat, table
from bank_kit import P as _P
from sympy import Rational as Q

UNIT, PREFIX = "ratios-and-rates", "g6-rr"
TITLE = ("Харьцаа ба хурдац", "Ratios & Rates")
BLURB = ("Харьцаа бичих, тэнцүү харьцаа, харьцааг жиших, нэгжид ногдох хэмжээ, хурд, үнэ, хэсэгт хуваах, өгүүлбэртэй бодлого.",
         "Writing ratios, equivalent ratios, comparing ratios, the amount for one, speed, prices, sharing in a ratio and word problems.")
MASTERY = {
    "skill": ("Харьцааг асуусан дарааллаар бичиж, тэнцүү харьцаа ашиглан жишиж, нэгжид ногдох хэмжээг олж бодлого бодно.",
              "Write a ratio in the order asked, compare ratios through equivalent ones, and solve problems with the amount for one."),
    "mistakes": [
        ("Харьцааны хоёр тооны дарааллыг солих.", "Swapping the order of the two numbers."),
        ("Нийт тоотой жиших ёстойг нөгөө хэсэгтэй нь жиших.", "Comparing with the other part when the total was asked for."),
        ("Хоёр тоон дээр ижил тоо нэмээд тэнцүү харьцаа гэж бодох.", "Adding the same number to both and calling the ratios equal."),
        ("Хуваалтыг урвуу хийх.", "Dividing the wrong way round."),
        ("Нэгжийн үнийг биш, нийт үнийг жиших.", "Comparing total prices in place of unit prices."),
    ],
    "canDo": ("Хүснэгт, зураг, графикаас хэрэгтэй тоог уншиж, харьцаа ба хурдны хэд хэдэн алхамтай бодлогыг бодно.",
              "Read what is needed from a table, a drawing or a graph and solve a ratio or rate problem in several steps."),
}
WHY.update({
    "order-swapped": ("Тоонуудын дараалал асуусан дараалалтай таарахгүй байна.", "The numbers are not in the order asked for."),
    "part-for-whole": ("Нийт тоо хэрэгтэй. Хэсгүүдийг нэмнэ.", "The total is needed. Add the parts."),
    "whole-for-part": ("Нийт тоотой биш, нөгөө хэсэгтэй нь жишнэ.", "Compare with the other part, not with the total."),
    "difference-not-ratio": ("Харьцаа хасалтаар гардаггүй.", "A ratio does not come from subtracting."),
    "not-simplest": ("Цааш хялбарчилж болно.", "It can be simplified further."),
    "added-instead": ("Нэмэхгүй. Хоёр тоог ижил тоогоор үржүүлнэ.", "Do not add. Multiply both numbers by the same number."),
    "one-side-only": ("Нэг тоог нь л өөрчилжээ. Хоёуланг нь өөрчилнө.", "Only one number was changed. Change both."),
    "unit-conversion": ("Эхлээд хоёр хэмжээг ижил нэгжтэй болгоно.", "Write both amounts in the same unit first."),
    "upside-down": ("Хуваалтыг урвуу хийжээ.", "The division is the wrong way round."),
    "multiplied-not-divided": ("Хуваахын оронд үржүүлжээ.", "Multiplied instead of dividing."),
    "forgot-to-divide": ("Нэгжид ногдох хэмжээг олоогүй байна.", "The amount for one was not found."),
    "one-step-only": ("Бодолт дутуу байна. Дараагийн алхмыг хийгээрэй.", "The work stops too early. One more step is needed."),
    "other-part": ("Энэ нь нөгөө хэсэг.", "That is the other part."),
    "one-part": ("Энэ нь нэг хэсгийн хэмжээ.", "That is the size of one part."),
    "total-not-part": ("Энэ нь нийт хэмжээ, асуусан хэсэг биш.", "That is the total, not the part asked for."),
    "misread": ("Зураг, хүснэгтээ дахин уншаарай.", "Read the picture or table again."),
    "wrong-choice": ("Хоёуланг нь тооцоод жишээрэй.", "Work out both, then compare."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "repeats-mistake": ("Энэ нь яг засах ёстой алдаа.", "That is the very mistake to correct."),
})

ALL3 = ("Гурвууланг нь тооцоод жишээрэй.", "Work out all three, then compare.")


# --- helpers ---------------------------------------------------------------
def D(v):
    """A whole number or an exact decimal; None when the decimal never ends."""
    v = Q(v)
    if v.q == 1:
        return big(v)
    d = v.q
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return None if d != 1 else f"{float(v):.6f}".rstrip("0")


def N(v):
    return f"${D(v)}$"


def _opt(x):
    """A wrong option: text as it is, a number only when it is positive and writes exactly."""
    if x is None or isinstance(x, (str, tuple)):
        return x
    return N(x) if Q(x) > 0 and D(x) else None


def P(mn, en, ans, wrong, why, hint, check, fig=None):
    """bank_kit.P, with numbers allowed as answers and near misses added when options coincide."""
    ws = [(_opt(w[0]), *w[1:]) for w in wrong]
    if not isinstance(ans, (str, tuple)):
        v, s = Q(ans), Q(1)
        while v.q == 1 and v % (s * 10) == 0:
            s *= 10
        while v.q != 1 and (v / s).q != 1:
            s /= 10
        ws += [(_opt(v + s), "arith"), (_opt(v - s), "arith"), (_opt(v + 2 * s), "arith")]
        ans = N(v)
    two = lambda t: t if isinstance(t, tuple) else (t, t)
    return _P(mn, en, ans, [w for w in ws if w[0] is not None], two(why), two(hint), check, fig)


def rt(a, b):
    return f"${a} : {b}$"


def low(a, b):
    g = gcd(a, b)
    return a // g, b // g


def q(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


class Draw:
    """A small drawing: boxes, circles and short texts beside edges, in one scale."""

    def __init__(self, height=150):
        self.pts, self.obj, self.show, self.h = {}, [], [], height

    def at(self, x, y, name=None):
        i = name or f"p{len(self.pts)}"
        self.pts[i] = (float(x), float(y))
        if name:
            self.show.append(name)
        return i

    def line(self, x1, y1, x2, y2, label=None, **kw):
        self.obj.append({"kind": "segment", "from": self.at(x1, y1), "to": self.at(x2, y2), **({"label": label} if label else {}), **kw})
        return self

    def box(self, x, y, w, h, **kw):
        self.obj.append({"kind": "polygon", "points": [self.at(*p) for p in ((x, y), (x + w, y), (x + w, y + h), (x, y + h))], **kw})
        return self

    def dot(self, x, y, r, **kw):
        self.obj.append({"kind": "circle", "at": self.at(x, y), "r": r, **kw})
        return self

    def side(self, x, y, text, up=False):
        """A text beside an edge: next to a vertical edge, or above/below a horizontal one (up=True)."""
        e = 0.12
        return self.line(x - e, y, x + e, y, text) if up else self.line(x, y - e, x, y + e, text)

    def fig(self):
        return {"mode": "geo", "geo": {"points": [{"id": i, "x": round(x, 3), "y": round(y, 3)} for i, (x, y) in self.pts.items()],
                                       "hidePoints": [i for i in self.pts if i not in self.show], "height": self.h, "objects": self.obj}}


def tape(rows, top=None, bottom=None, height=120):
    """Rows of equal boxes [(name, boxes, colour)]; top and bottom are (text, from box, to box)."""
    d = Draw(height)
    n = len(rows)
    for k, (name, m, col) in enumerate(rows):
        y = (n - 1 - k) * 1.5
        for i in range(m):
            d.box(i, y, 1, 1, fill=True, color=col)
        d.side(0, y + 0.5, name)
    ys = {"top": (n - 1) * 1.5 + 1, "bottom": 0}
    for key, t in (("top", top), ("bottom", bottom)):
        if t:
            y = ys[key] + (0.35 if key == "top" else -0.35)
            d.line(t[1], y, t[2], y, t[0])
            for x in (t[1], t[2]):
                d.line(x, y - 0.15, x, y + 0.15)
    return d.fig()


def dline(n, top, bottom, names):
    """A double number line with n equal steps; top and bottom are {tick: text}."""
    d = Draw(130)
    for y, t, nm in ((1.6, top, names[0]), (0, bottom, names[1])):
        d.line(0, y, 2 * n, y)
        for i in range(n + 1):
            d.line(2 * i, y - 0.2, 2 * i, y + 0.2)
        for i, s in t.items():
            d.side(2 * i, y + (0.2 if y else -0.2), s, up=True)
        d.side(0, y, nm)
    return d.fig()


def rows(head, body):
    """The same table in both languages: cells are text or a (mn, en) pair."""
    pick = lambda c, k: c[k] if isinstance(c, tuple) else c
    return tuple(table([pick(c, k) for c in head], [[pick(c, k) for c in r] for r in body]) for k in (0, 1))


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Харьцаа бичих", "Writing ratios"),
         ("Тоонуудыг асуусан дарааллаар бичнэ.", "Write the numbers in the order asked for."),
         ("Хоёр хэсгийн, мөн хэсэг ба нийтийн харьцааг бичих.", "Write a ratio of two parts, or of a part to the total."),
         ("Юуг юутай жишиж байгааг эхлээд нэрлэнэ. «Нийт» гэвэл хэсгүүдийг нэмнэ.", "Name what is compared with what. If the total is asked for, add the parts."))


@A.kind("figure", 1, [(3, 5), (7, 4), (5, 6)])
def _(c, s):
    d, n, k = Draw(110), c + s, 0
    for i in range(n):
        x, y = (i % 6) * 1.4, -(i // 6) * 1.4
        if (i * c) // n != ((i + 1) * c) // n:
            d.dot(x + 0.5, y + 0.5, 0.5, fill=True, color="blue")
            k += 1
        else:
            d.box(x, y, 1, 1, fill=True, color="accent")
    assert k == c
    return P("Зурагт дугуй ба дөрвөлжин дүрс байна. Дугуй ба дөрвөлжин дүрсийн тооны харьцааг бичээрэй.", "The picture shows circles and squares. Write the ratio of circles to squares.",
             rt(c, s), [(rt(s, c), "order-swapped"), (rt(c, n), "whole-for-part"), (rt(s, n), "whole-for-part"), (rt(n, s), "order-swapped")],
             (f"Дугуй ${c}$, дөрвөлжин ${s}$: {rt(c, s)}.", f"There are ${c}$ circles and ${s}$ squares: {rt(c, s)}."), ("Эхэнд дугуйн тоо бичигдэнэ.", "The number of circles comes first."), [f"Eq({n} - {s}, {c})"], fig=d.fig())


@A.kind("direct", 1, [(11, 13), (14, 15), (16, 9)])
def _(g, b):
    n = g + b
    return P(f"Нэг ангид ${g}$ охин, ${b}$ хөвгүүн сурдаг. Охид ба нийт сурагчийн тооны харьцааг бичээрэй.", f"A class has ${g}$ girls and ${b}$ boys. Write the ratio of girls to all the pupils.",
             rt(g, n), [(rt(g, b), "part-for-whole"), (rt(n, g), "order-swapped"), (rt(b, n), "other-part", ("Хөвгүүд биш, охидыг асуусан.", "The question is about girls, not boys."))],
             (f"Нийт ${g} + {b} = {n}$ сурагч. Харьцаа нь {rt(g, n)}.", f"There are ${g} + {b} = {n}$ pupils. The ratio is {rt(g, n)}."), ("Нийт хэдэн сурагч байна вэ?", "How many pupils are there in all?"), [f"Eq(Rational({g}, {g}+{b}), Rational({g},{n}))", f"Eq({g}+{b}, {n})"])


TREE = [("Алим", "Apple"), ("Чацаргана", "Sea buckthorn"), ("Гүйлс", "Apricot"), ("Чавга", "Plum")]
TREEL = [("Алимны", "apple"), ("Чацарганы", "sea buckthorn"), ("Гүйлсний", "apricot"), ("Чавганы", "plum")]


@A.kind("figure", 2, [([12, 18, 9, 6], 0, 1), ([8, 20, 14, 6], 2, 0), ([10, 25, 15, 5], 1, 2)])
def _(vs, i, j):
    a, b = vs[i], vs[j]
    s, t = low(a, b)
    f = tuple({"mode": "barChart", "barChart": {"categories": [{"label": TREE[m][k], "value": vs[m]} for m in range(4)], "step": 5, "unit": ("мод", "trees")[k]}} for k in (0, 1))
    return P(f"Диаграмм хашаанд тарьсан модны тоог харуулна. {TREEL[i][0]} мод ба {TREEL[j][0].lower()} модны тооны харьцааг хамгийн энгийн хэлбэрээр бичээрэй.", f"The chart shows the trees planted in a yard. Write the ratio of {TREEL[i][1]} trees to {TREEL[j][1]} trees in simplest form.",
             rt(s, t), [(rt(t, s), "order-swapped"), (rt(a, b), "not-simplest"), (rt(*low(a, sum(vs))), "whole-for-part"), (rt(s, t + 1), "arith")],
             (f"{rt(a, b)}. Хоёуланг {W(a // s, 'dat')} хуваавал {rt(s, t)}.", f"{rt(a, b)}. Dividing both by ${a // s}$ gives {rt(s, t)}."), ("Хоёр баганыг уншаад, ижил тоонд хуваагаарай.", "Read the two bars, then divide both by the same number."), [f"Eq(Rational({a},{b}), Rational({s},{t}))", f"Eq(gcd({s},{t}), 1)"], fig=f)


@A.kind("reverse", 2, [(3, 7), (5, 8), (4, 13)])
def _(b, n):
    g = n - b
    return P(f"Шатрын дугуйлангийн хөвгүүд ба нийт сурагчийн тооны харьцаа {rt(b, n)}. Хөвгүүд ба охидын тооны харьцааг бичээрэй.", f"In a chess club the ratio of boys to all the pupils is {rt(b, n)}. Write the ratio of boys to girls.",
             rt(b, g), [(rt(g, b), "order-swapped"), (rt(b, n), "whole-for-part"), (rt(b, n + b), "part-for-whole", ("Нийт тоонд хөвгүүд аль хэдийн орсон.", "The total already includes the boys.")), (rt(g, n), "whole-for-part")],
             (f"${n}$ хэсгийн ${b}$ нь хөвгүүд, ${n} - {b} = {g}$ нь охид. Харьцаа нь {rt(b, g)}.", f"Out of ${n}$ parts, ${b}$ are boys and ${n} - {b} = {g}$ are girls. The ratio is {rt(b, g)}."), ("Нийт тооноос хөвгүүдийг хасвал юу үлдэх вэ?", "What is left when the boys are taken from the total?"), [f"Eq({b} + {g}, {n})"])


@A.kind("multi-step", 2, [(4, 9), (3, 5), (7, 3)])
def _(b, r):
    n = b + r
    return P(f"Уутанд цэнхэр ба улаан бөмбөлөг {rt(b, r)} харьцаатай байна. Нийт бөмбөлгийн хэдий хэсэг нь улаан бэ? Бутархайгаар бичээрэй.", f"A bag holds blue and red marbles in the ratio {rt(b, r)}. What fraction of all the marbles is red?",
             f"${F(r, n)}$", [(f"${F(b, n)}$", "other-part"), (f"${F(min(b, r), max(b, r))}$", "part-for-whole"), (f"${F(max(b, r), min(b, r))}$", "part-for-whole"), (f"${F(1, r)}$", "arith")],
             (f"Нийт ${b} + {r} = {n}$ хэсэг, үүний ${r}$ нь улаан: ${F(r, n)}$.", f"There are ${b} + {r} = {n}$ parts and ${r}$ of them are red: ${F(r, n)}$."), ("Хуваарьт нийт хэсгийн тоо орно.", "The number of all the parts goes below."), [f"Eq(Rational({r}, {b}+{r}) + Rational({b}, {b}+{r}), 1)", f"Eq({b}+{r}, {n})"])


@A.kind("recall", 2, [(40, "см", "cm", 1, "м", "m", 100, "уртын", "lengths"), (45, "минут", "minutes", 2, "цаг", "hours", 60, "хугацааны", "times"), (600, "г", "g", 1, "кг", "kg", 1000, "жингийн", "masses")])
def _(a, u, ue, b, v, ve, k, w, we):
    s, t = low(a, b * k)
    if b == 1:
        ve = ve.rstrip("s")
    return P(f"${a}$ {u} ба ${b}$ {v} гэсэн хоёр {w} харьцааг энэ дарааллаар нь, хамгийн энгийн хэлбэрээр бичээрэй.", f"Two {we} are ${a}$ {ue} and ${b}$ {ve}. Write the ratio of the first to the second in simplest form.",
             rt(s, t), [(rt(*low(a, b)), "unit-conversion"), (rt(t, s), "order-swapped"), (rt(s, t - s), "whole-for-part", ("Хоёр дахь хэмжээг бүтнээр нь авна. Эхний хэмжээг түүнээс хасахгүй.", "Take the whole of the second amount. Do not subtract the first from it.")), (rt(*low(a, b * 10)), "unit-conversion")],
             (f"${b}$ {v} нь ${b*k}$ {u}. {rt(a, b*k)} буюу {rt(s, t)}.", f"${b}$ {ve} is ${b*k}$ {ue}. {rt(a, b*k)} is {rt(s, t)}."), ("Хоёуланг нь ижил нэгжээр бичээрэй.", "Write both in the same unit."), [f"Eq(Rational({a}, {b}*{k}), Rational({s},{t}))", f"Eq(gcd({s},{t}), 1)"])


@A.kind("figure", 2, [(6, 4), (4, 6), (9, 3)])
def _(w, h):
    s, t = low(w, h)
    return P("Тэгш өнцөгтийн өргөн (хэвтээ тал) ба өндрийн (босоо тал) харьцааг хамгийн энгийн хэлбэрээр бичээрэй.", "Write the ratio of the width (across) to the height (up) of the rectangle in simplest form.",
             rt(s, t), [(rt(t, s), "order-swapped"), (rt(w, h), "not-simplest"), (rt(w + 1, h + 1), "misread", ("Шугамыг биш, нүдийг тоолно.", "Count the squares, not the lines.")), (rt(s, s + t), "whole-for-part")],
             (f"Өргөн ${w}$, өндөр ${h}$ нүд. {rt(w, h)} буюу {rt(s, t)}.", f"It is ${w}$ squares wide and ${h}$ squares high. {rt(w, h)} is {rt(s, t)}."), ("Тал бүрийн дагуух нүдийг тоолоорой.", "Count the squares along each side."), [f"Eq(Rational({w},{h}), Rational({s},{t}))", f"Eq(gcd({s},{t}), 1)"],
             fig=plane(x=(0, w + 2), y=(0, h + 2), bare=True, paths=[[(1, 1), (1 + w, 1), (1 + w, 1 + h), (1, 1 + h), (1, 1)]]))


@A.kind("multi-step", 3, [(20, 3), (28, 4), (18, 4)])
def _(n, m):
    a = n // m
    s, t = low(a, n - a)
    return P(f"{W(1, 'abl')} ${n}$ хүртэлх натурал тоонуудыг бичжээ. Хэд нь {W(m, 'dat')} хуваагдах, хэд нь хуваагдахгүй вэ? Эдгээр тооны харьцааг энэ дарааллаар нь, хамгийн энгийн хэлбэрээр бичээрэй.", f"The whole numbers from $1$ to ${n}$ are written down. Write the ratio of those divisible by ${m}$ to those that are not, in simplest form.",
             rt(s, t), [(rt(t, s), "order-swapped"), (rt(*low(a, n)), "whole-for-part"), (rt(1, m), "whole-for-part"), (rt(a, n - a), "not-simplest"), (rt(1, m - 1), "arith", ("Тоо бүрийг жагсааж тоолоорой.", "List the numbers and count them."))],
             (f"Хуваагддаг нь ${a}$ тоо, хуваагддаггүй нь ${n} - {a} = {n - a}$ тоо. {rt(a, n - a)}" + (f" буюу {rt(s, t)}." if s != a else "."), f"${a}$ numbers are divisible and ${n} - {a} = {n - a}$ are not. {rt(a, n - a)}" + (f" is {rt(s, t)}." if s != a else ".")), (f"{W(m, 'dat')} хуваагддаг тоонуудыг жагсаагаарай.", f"List the numbers divisible by ${m}$."), [f"Eq(floor(Rational({n},{m})), {a})", f"Eq(Rational({a},{n}-{a}), Rational({s},{t}))", f"Eq(gcd({s},{t}), 1)"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тэнцүү харьцаа", "Equivalent ratios"),
         ("Хоёр тоог ижил тоогоор үржүүлж эсвэл хуваана.", "Multiply or divide both numbers by the same number."),
         ("Харьцааг хялбарчлах, өргөтгөх, дутуу тоог нь олох.", "Simplify a ratio, scale it up and find a missing number."),
         ("Нэг тоо хэд дахин өөрчлөгдсөнийг олоод нөгөөд нь мөн тэгнэ.", "Find how many times one number changed and do the same to the other."))


@B.kind("direct", 1, [(24, 36), (45, 60), (42, 28)])
def _(a, b):
    s, t = low(a, b)
    p = next(k for k in (2, 3, 5, 7) if a % k == 0 and b % k == 0)
    return P(f"{rt(a, b)} харьцааг хамгийн энгийн хэлбэрт оруулаарай.", f"Write the ratio {rt(a, b)} in simplest form.",
             rt(s, t), [(rt(a // p, b // p), "not-simplest"), (rt(t, s), "order-swapped"), (rt(s, b // p), "one-side-only", ("Хоёр тоог өөр өөр тоонд хуваажээ. Ижил тоонд хуваана.", "The two numbers were divided by different numbers. Divide both by the same one.")), (rt(s + 1, t + 1), "arith")],
             (f"${a}$ ба ${b}$ хоёрын хамгийн их ерөнхий хуваагч ${a // s}$: ${a} \\div {a // s} = {s}$, ${b} \\div {a // s} = {t}$.", f"The greatest common factor of ${a}$ and ${b}$ is ${a // s}$: ${a} \\div {a // s} = {s}$, ${b} \\div {a // s} = {t}$."), ("Хоёр тоо хоёулаа хуваагддаг хамгийн их тоо хэд вэ?", "What is the largest number that divides both?"), [f"Eq(Rational({a},{b}), Rational({s},{t}))", f"Eq(gcd({s},{t}), 1)"])


@B.kind("reverse", 2, [("3 : 5 = \\square : 40", 24, 3, 5, 8, 38), ("\\square : 7 = 18 : 42", 3, 18, 42, Q(1, 6), 0), ("8 : \\square = 40 : 25", 5, 40, 25, Q(1, 5), 0)])
def _(s, v, a, b, k, add):
    l, r = s.split(" = ")
    fill = s.replace("\\square", str(v))
    x, y = [Q(z.split(" : ")[0]) / Q(z.split(" : ")[1]) for z in fill.split(" = ")]
    how = f"\\cdot {k}" if k > 1 else f"\\div {1 / Q(k)}"
    base = a if s.startswith(("3", "\\")) else b
    m = k if k > 1 else 1 / Q(k)
    hi = b * k if k > 1 else (b if base == a else a)
    lo = hi // m
    return P(f"Дутуу тоог олоорой: ${s}$.", f"Find the missing number: ${s}$.",
             v, [(add, "added-instead"), (base, "one-side-only"), (v + 1, "arith"), (v * 2, "arith"), (k if k > 1 else 1 / Q(k), "one-step-only", ("Энэ нь хэд дахин ялгаатайг заана.", "That is how many times larger it is."))],
             (f"${hi}$ нь {W(lo, 'abl')} ${m}$ дахин их. ${base} {how} = {v}$.", f"${hi}$ is ${m}$ times ${lo}$. ${base} {how} = {v}$."), ("Хоёулаа мэдэгдэж байгаа байрын тоонуудыг жишээрэй.", "Compare the two numbers in the position where both are known."), [f"Eq({q(x)}, {q(y)})", f"Eq({base}*{q(k)}, {v})"])


@B.kind("figure", 2, [(3, 4, (1, 2, 4, 5), 2, 15), (2, 5, (2, 3, 5, 8), 1, 14), (5, 6, (1, 3, 4, 6), 3, 34)])
def _(a, b, ks, i, bad):
    ys = [b * k for k in ks]
    v = ys[i]
    ys[i] = bad
    x = a * ks[i]
    o = 0 if i else 1
    t = rows([("Цагаан будаг (л)", "White paint (l)"), *[f"${a*k}$" for k in ks]], [[("Цэнхэр будаг (л)", "Blue paint (l)"), *[f"${y}$" for y in ys]]])
    return P(f"Өнгө ижил гарахын тулд хоёр будгийг тогтмол харьцаагаар хольдог. Доод мөрийн нэг тоо буруу. Түүний оронд байх зөв тоог бичээрэй.{t[0]}", f"To keep the colour the same, two paints are mixed in a fixed ratio. One number in the bottom row is wrong. Write the number that should be there.{t[1]}",
             v, [(bad, "repeats-mistake", ("Энэ нь хүснэгтэд байгаа буруу тоо.", "That is the wrong number in the table.")), (x + b - a, "added-instead"), (v + b, "arith"), (v - 1, "arith")],
             (f"Бусад баганын харьцаа {rt(a, b)}. ${x} = {a} \\cdot {ks[i]}$ тул доор нь ${b} \\cdot {ks[i]} = {v}$ байна.", f"The other columns give {rt(a, b)}. ${x} = {a} \\cdot {ks[i]}$, so below it stands ${b} \\cdot {ks[i]} = {v}$."), ("Багана бүрийн харьцааг хялбарчлаарай.", "Simplify the ratio in each column."), [f"Eq(Rational({x},{v}), Rational({a*ks[o]},{b*ks[o]}))", f"Ne(Rational({x},{bad}), Rational({a},{b}))"])


@B.kind("direct", 3, [("0.6", "1.5"), ("1.2", "0.9"), ("0.4", "1")])
def _(a, b):
    m, n = int(Q(a) * 10), int(Q(b) * 10)
    s, t = low(m, n)
    return P(f"{rt(a, b)} харьцааг бүхэл тоонуудаар, хамгийн энгийн хэлбэрээр бичээрэй.", f"Write the ratio {rt(a, b)} with whole numbers in simplest form.",
             rt(s, t), [(rt(m, n), "not-simplest"), (rt(t, s), "order-swapped"), (rt(m, n * 10) if m < 10 else rt(m, 9 * 10), "one-side-only", ("Хоёр тоог өөр өөр тоогоор үржүүлжээ. Ижил тоогоор үржүүлнэ.", "The two numbers were multiplied by different numbers. Multiply both by the same one.")), (rt(s, t + 1), "arith"), (rt(s + 1, t), "arith")],
             (f"Хоёуланг {W(10, 'ins')} үржүүлбэл {rt(m, n)}. Хялбарчилбал {rt(s, t)}.", f"Multiplying both by $10$ gives {rt(m, n)}. In simplest form it is {rt(s, t)}."), ("Аравтын цэггүй болгохын тулд хоёуланг нь ижил тоогоор үржүүлээрэй.", "Multiply both by the same number to lose the decimal points."), [f"Eq({q(Q(a))}/{q(Q(b))}, Rational({s},{t}))", f"Eq(gcd({s},{t}), 1)"])


@B.kind("open", 2, [(6, 8, 35), (10, 4, 42), (9, 15, 40)])
def _(a, b, n):
    s, t = low(a, b)
    k = n // (s + t)
    return P(f"{rt(a, b)} харьцаатай тэнцүү, хоёр тооны нийлбэр нь ${n}$ байх харьцааг олоорой.", f"Find the ratio that is equivalent to {rt(a, b)} and whose two numbers add up to ${n}$.",
             rt(s * k, t * k), [(rt(t * k, s * k), "order-swapped"), (rt(s, t), "one-step-only", ("Энэ харьцааны тоонуудын нийлбэр бага.", "The numbers of this ratio have a smaller sum.")), (rt(a, n - a), "one-side-only"), (rt(s * k + 1, t * k - 1), "arith")],
             (f"{rt(a, b)} нь {rt(s, t)}, нийлбэр нь ${s + t}$. ${n} \\div {s + t} = {k}$ тул {rt(s * k, t * k)}.", f"{rt(a, b)} is {rt(s, t)}, with sum ${s + t}$. ${n} \\div {s + t} = {k}$, so the ratio is {rt(s * k, t * k)}."), ("Эхлээд хялбарчлаад, тоонуудын нийлбэрийг хараарай.", "Simplify first, then look at the sum of the numbers."), [f"Eq(Rational({s*k},{t*k}), Rational({a},{b}))", f"Eq({s*k} + {t*k}, {n})"])


@B.kind("figure", 2, [(4, 2, 6), (3, 2, 6), (6, 4, 9)])
def _(w, h, W2):
    v = W2 * h // w
    x = w + 2
    return P(f"Гэрэл зургийг томруулахад өргөн ба өндрийн харьцаа хэвээр байна. Жижиг зургийг зурж үзүүлэв. Том зургийн өргөн ${W2}$ нүд бол өндөр нь хэдэн нүд вэ?", f"When a photo is enlarged, the ratio of width to height stays the same. The small photo is drawn. The large one is ${W2}$ squares wide. How many squares high is it?",
             v, [(h + W2 - w, "added-instead"), (h, "one-side-only"), (Q(W2 * w, h), "upside-down"), (v + 1, "arith")],
             (f"Жижиг зураг {rt(w, h)}. Өргөн ${D(Q(W2, w))}$ дахин ихэссэн тул өндөр нь ${h} \\cdot {D(Q(W2, w))} = {v}$.", f"The small photo is {rt(w, h)}. The width grew ${D(Q(W2, w))}$ times, so the height is ${h} \\cdot {D(Q(W2, w))} = {v}$."), ("Өргөн нь хэд дахин ихэссэн бэ?", "How many times wider did it get?"), [f"Eq(Rational({w},{h}), Rational({W2},{v}))"],
             fig=plane(x=(0, w + 2), y=(0, h + 2), bare=True, paths=[[(1, 1), (1 + w, 1), (1 + w, 1 + h), (1, 1 + h), (1, 1)]]))


@B.kind("explain", 2, [(20, 32, 15, 24), (18, 12, 27, 18), (14, 35, 6, 15)])
def _(a, b, c, d):
    s, t = low(a, b)
    return P(f"Тэмүүлэн {rt(a, b)} ба {rt(c, d)} харьцааг хоёуланг нь хялбарчлаад «тэнцүү» гэж дүгнэв. Хоёуланг нь хялбарчлахад ямар харьцаа гарсан бэ?", f"Temuulen simplified both {rt(a, b)} and {rt(c, d)} and said they are equal. Which ratio did he get both times?",
             rt(s, t), [(rt(t, s), "order-swapped"), (rt(*low(abs(a - c), abs(b - d) + 1)), "arith"), (rt(s, s + t), "whole-for-part"), (rt(2 * s, 2 * t), "not-simplest")],
             (f"${a} \\div {a // s} = {s}$, ${b} \\div {a // s} = {t}$ ба ${c} \\div {c // s} = {s}$, ${d} \\div {c // s} = {t}$.", f"${a} \\div {a // s} = {s}$, ${b} \\div {a // s} = {t}$ and ${c} \\div {c // s} = {s}$, ${d} \\div {c // s} = {t}$."), ("Харьцаа бүрийг хамгийн их ерөнхий хуваагчид нь хуваана.", "Divide each ratio by its greatest common factor."), [f"Eq(Rational({a},{b}), Rational({s},{t}))", f"Eq(Rational({c},{d}), Rational({s},{t}))"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Харьцааг жиших", "Comparing ratios"),
         ("Нэг тоог нь ижил болгоод нөгөөг нь жишнэ.", "Make one of the numbers equal, then compare the other."),
         ("Хоёр харьцааны аль нь их болохыг тогтоох.", "Decide which of two ratios is larger."),
         ("Хоёр дахь тоог хамгийн бага ерөнхий хуваагдагч болгож өргөтгөнө.", "Scale both so that the second numbers are the least common multiple."))


@C.kind("compare", 2, [(2, 3, 3, 4), (5, 6, 7, 8), (4, 5, 7, 10)])
def _(a, b, c, d):
    n = b * d // gcd(b, d)
    x, y = a * n // b, c * n // d
    g, l = ("A", "B") if x > y else ("B", "A")
    m = abs(x - y)
    t = rows([("Хольц", "Mix"), ("Сироп (аяга)", "Syrup (cups)"), ("Ус (аяга)", "Water (cups)")], [["$A$", f"${a}$", f"${b}$"], ["$B$", f"${c}$", f"${d}$"]])
    return P(f"Амтыг нь хэвээр хадгалж, хольц бүрийг ${n}$ аяга устай болтол нь олшруулав. Одоо аль хольц хэдэн аяга сиропоор илүү вэ?{t[0]}", f"Each mix is made larger, keeping its taste, until it has ${n}$ cups of water. Which one now has more syrup, and by how many cups?{t[1]}",
             f"${g}$, ${m}$", [(f"${l}$, ${m}$", "wrong-choice"), (f"${g}$, ${m + 1}$", "arith"), (f"${l}$, ${m + 1}$", "wrong-choice"), (f"${g}$, ${max(x, y)}$", "one-step-only", ("Энэ нь бүх сироп. Ялгаврыг асуусан.", "That is all the syrup. The difference was asked for."))],
             (f"$A$: ${a} \\cdot {n // b} = {x}$ аяга. $B$: ${c} \\cdot {n // d} = {y}$ аяга. ${g}$ илүү чихэрлэг.", f"$A$: ${a} \\cdot {n // b} = {x}$ cups. $B$: ${c} \\cdot {n // d} = {y}$ cups. Mix ${g}$ is sweeter."), (f"Ус хэд дахин нэмэгдэж ${n}$ болох вэ?", f"How many times must the water grow to reach ${n}$?"), [f"Eq(Rational({a},{b})*{n}, {x})", f"Eq(Rational({c},{d})*{n}, {y})", f"Eq(Abs({x}-{y}), {m})"])


@C.kind("figure", 2, [((4, 4), (3, 2)), ((2, 4), (3, 7)), ((5, 3), (6, 4))])
def _(p, r):
    d = Draw(120)
    for k, (c, s) in enumerate((p, r)):
        X = k * 6.5
        for i in range(c + s):
            x, y = X + (i % 4) * 1.3, 2.8 - (i // 4) * 1.3
            d.dot(x + 0.5, y + 0.5, 0.5, fill=True, color="blue") if i < c else d.box(x, y, 1, 1, fill=True, color="accent")
        d.line(X, 4.1, X + 4.9, 4.1, "AB"[k])
    u, v = Q(p[0], sum(p)), Q(r[0], sum(r))
    g = max(u, v)
    raw = {u: Q(p[0], p[1]), v: Q(r[0], r[1])}
    return P("$A$ ба $B$ хайрцагт дугуй, дөрвөлжин жигнэмэг бий. Дугуй жигнэмэг аль хайрцагт илүү их хэсгийг эзэлдэг вэ? Тэр хэсгийг бутархайгаар бичээрэй.", "Boxes $A$ and $B$ hold round and square biscuits. In which box do the round ones make up the larger part? Write that part as a fraction.",
             f"${'A' if u > v else 'B'}$, ${rat(g)}$", [(f"${'B' if u > v else 'A'}$, ${rat(min(u, v))}$", "wrong-choice"), (f"${'A' if u > v else 'B'}$, ${rat(1 - g)}$", "other-part"), (f"${'A' if u > v else 'B'}$, ${rat(raw[g])}$" if raw[g].q > 1 else None, "part-for-whole"), (f"${'B' if u > v else 'A'}$, ${rat(1 - min(u, v))}$", "wrong-choice")],
             (f"$A$: ${F(p[0], sum(p))}$. $B$: ${F(r[0], sum(r))}$. Их нь ${rat(g)}$.", f"$A$: ${F(p[0], sum(p))}$. $B$: ${F(r[0], sum(r))}$. The larger is ${rat(g)}$."), ("Хайрцаг бүрт нийт хэдэн жигнэмэг байна вэ?", "How many biscuits are there in each box?"), [f"Eq(Max(Rational({p[0]},{sum(p)}), Rational({r[0]},{sum(r)})), {q(g)})", f"Ne({q(u)}, {q(v)})"], fig=d.fig())


@C.kind("reverse", 3, [(3, 5, 9, 12), (2, 7, 6, 18), (4, 5, 12, 11)])
def _(a, b, c, d):
    w = c * b // a
    v = w - d
    return P(f"$A$ саванд ${a}$ халбага давс, ${b}$ литр ус бий. $B$ саванд ${c}$ халбага давс, ${d}$ литр ус бий. Хоёр ус адил шорвог болохын тулд $B$ саванд хэдэн литр ус нэмэх вэ?", f"Pot $A$ has ${a}$ spoons of salt in ${b}$ litres of water. Pot $B$ has ${c}$ spoons of salt in ${d}$ litres. How many litres of water must be added to pot $B$ to make both equally salty?",
             v, [(w, "one-step-only", ("Энэ нь $B$ саванд байх нийт ус.", "That is all the water pot $B$ should hold.")), (abs(b + c - a - d), "added-instead"), (c - a, "difference-not-ratio"), (d - b, "difference-not-ratio")],
             (f"Давс ${c // a}$ дахин их тул ус нь ${b} \\cdot {c // a} = {w}$ литр байх ёстой. ${w} - {d} = {v}$.", f"There is ${c // a}$ times as much salt, so there should be ${b} \\cdot {c // a} = {w}$ litres of water. ${w} - {d} = {v}$."), (f"${c}$ халбага давсанд хэдэн литр ус таарах вэ?", f"How many litres go with ${c}$ spoons of salt?"), [f"Eq(Rational({a},{b}), Rational({c},{d}+{v}))"])


@C.kind("compare", 2, [((12, 20), (15, 20), (14, 25)), ((9, 15), (8, 10), (14, 20)), ((6, 9), (10, 16), (9, 12))])
def _(*ps):
    v = [Q(a, b) for a, b in ps]
    i = v.index(max(v))
    ns = [("Анар", "Anar"), ("Бат", "Bat"), ("Туяа", "Tuya")]
    s, t = v[i].p, v[i].q
    r = sorted(v)
    tb = rows([("Тоглогч", "Player"), ("Оноосон", "Scored"), ("Нийт шидэлт", "Throws")], [[n, f"${a}$", f"${b}$"] for n, (a, b) in zip(ns, ps)])
    return P(f"Хамгийн амжилттай шидсэн тоглогчийг олоод, түүний оноосон ба нийт шидэлтийн харьцааг хамгийн энгийн хэлбэрээр бичээрэй.{tb[0]}", f"Find the player who threw most successfully. Write that player's ratio of scored throws to all throws in simplest form.{tb[1]}",
             rt(s, t), [(rt(r[1].p, r[1].q), "wrong-choice", ALL3), (rt(r[0].p, r[0].q), "wrong-choice", ALL3), (rt(s, t - s), "part-for-whole", ("Оноосон тоог оноогүй шидэлттэй биш, нийт шидэлттэй харьцуулна.", "Compare the scored throws with all the throws, not with the missed ones.")), (rt(t, s), "order-swapped")],
             ("; ".join(f"${a} : {b} = {x.p} : {x.q}$" for (a, b), x in zip(ps, v)) + f". Хамгийн их нь {rt(s, t)}.", "; ".join(f"${a} : {b} = {x.p} : {x.q}$" for (a, b), x in zip(ps, v)) + f". The largest is {rt(s, t)}."), ("Нийт шидэлтийн тоо өөр өөр тул оноосон тоог шууд жишиж болохгүй.", "The numbers of throws differ, so the scores cannot be compared directly."), [f"Eq(Max({', '.join(q(x) for x in v)}), Rational({s},{t}))"])


@C.kind("open", 3, [(5, 1, 2), (7, 1, 3), (6, 2, 5)])
def _(a, s, t):
    m = Q(a * t, s)
    v = int(m) - (1 if m.q == 1 else 0)
    return P(f"${a} : \\square$ харьцаа {rt(s, t)} харьцаанаас их байх ёстой. Хоосон нүдэнд тавьж болох хамгийн их натурал тоог олоорой.", f"The ratio ${a} : \\square$ must be larger than {rt(s, t)}. Find the largest whole number that can go in the box.",
             v, [(m, "arith", ("Энэ тоогоор хоёр харьцаа тэнцүү болно.", "With this number the two ratios are equal.")), (m + 1, "upside-down", ("Хоёр дахь тоо ихсэхэд харьцаа багасна.", "A larger second number makes the ratio smaller.")), (a + t - s, "added-instead"), (v - 1, "arith")],
             (f"{rt(a, D(m))} нь {rt(s, t)} харьцаатай тэнцүү. Хоёр дахь тоо үүнээс бага байх ёстой тул хамгийн ихдээ ${v}$.", f"{rt(a, D(m))} equals {rt(s, t)}. The second number must be smaller than that, so at most ${v}$."), ("Эхлээд тэнцүү байх тоог олоорой.", "First find the number that makes them equal."), [f"Rational({a},{v}) > Rational({s},{t})", f"Not(Rational({a},{v+1}) > Rational({s},{t}))"])


# ---------------------------------------------------------------- D
D_ = Part("D", 1, ("Дасгал: зөвхөн эхний алхам", "Drill: the first step only"),
          ("Асуусан алхмыг л хийнэ. Бүтэн бодох хэрэггүй.", "Do only the step asked for. Do not solve the whole problem."),
          ("Хуваах дараалал, нэг хэсгийн хэмжээ, ерөнхий тоог зөв олох.", "Get the order of division, the size of one part and the common number right."),
          ("«Нэгд ногдох нь» гэсэн хэмжигдэхүүнд нөгөөг нь хуваана.", "Divide by the quantity that should become one."))


@D_.kind("stripped-drill", 1, [("$3$ кг төмс $5400$ төгрөг. $1$ кг төмсний үнийг олохын тулд", "$3$ kg of potatoes cost $5400$ tugriks. You want the price of $1$ kg", 5400, 3), ("Дугуйчин $4$ цагт $52$ км явав. $1$ цагт явсан замыг олохын тулд", "A cyclist rides $52$ km in $4$ hours. You want the distance in $1$ hour", 52, 4), ("Гүйгч $5$ км замыг $35$ минутад гүйв. $1$ км гүйсэн хугацааг олохын тулд", "A runner covers $5$ km in $35$ minutes. You want the time for $1$ km", 35, 5)])
def _(mn, en, a, b):
    return P(f"{mn} ямар хуваах үйлдэл хийх вэ? Зөвхөн үйлдлийг бичээрэй.", f"{en}. Which division do you do? Write only the division.",
             f"${a} \\div {b}$", [(f"${b} \\div {a}$", "upside-down"), (f"${a} \\cdot {b}$", "multiplied-not-divided"), (f"${max(a, b)} - {min(a, b)}$", "difference-not-ratio")],
             (f"Нэг болгох хэмжигдэхүүн нь ${b}$ тул түүнд хуваана: ${a} \\div {b}$.", f"The quantity that becomes one is ${b}$, so divide by it: ${a} \\div {b}$."), ("Аль тоо нь $1$ болох ёстой вэ?", "Which number should become $1$?"), [f"Eq(Rational({a},{b})*{b}, {a})"])


@D_.kind("stripped-drill", 1, [(2, 3, 4), (1, 4, 7), (3, 5, 6)])
def _(a, b, c):
    n = a + b + c
    return P(f"Элс, хайрга, цементийг ${b} : {c} : {a}$ харьцаагаар хольжээ. Хольц нийт хэдэн тэнцүү хэсгээс бүрдэх вэ?", f"Sand, gravel and cement are mixed in the ratio ${b} : {c} : {a}$. How many equal parts make up the mix?",
             n, [(3, "misread", ("Энэ нь орцын төрлийн тоо.", "That is the number of ingredients.")), (b + c, "one-step-only", ("Нэг орцыг орхижээ.", "One ingredient was left out.")), (a * b * c, "multiplied-not-divided", ("Хэсгүүдийг үржүүлэхгүй, нэмнэ.", "Add the parts, do not multiply them."))],
             f"${b} + {c} + {a} = {n}$.", ("Бүх хэсгийг нэмээрэй.", "Add all the parts."), [f"Eq({a}+{b}+{c}, {n})"])


@D_.kind("figure", 1, [(4, 7, 28), (5, 3, 45), (3, 6, 36)])
def _(a, b, v):
    f = tuple(tape([(("Бат", "Bat")[k], a, "blue"), (("Сараа", "Saraa")[k], b, "accent")], **{"top": (f"{v}", 0, a)}) for k in (0, 1))
    one = v // a
    return P("Зурагт Бат, Сараа хоёрын наалтын тоог тэнцүү хэсгээр дүрсэлжээ. Нэг хэсэгт хэдэн наалт ногдох вэ?", "The picture shows Bat's and Saraa's stickers in equal parts. How many stickers does one part stand for?",
             one, [(Q(v, a + b), "part-for-whole", (f"${v}$ нь зөвхөн Батын наалт.", f"${v}$ is only Bat's stickers.")), (v - a, "difference-not-ratio"), (one * b, "one-step-only", ("Энэ нь Сараагийн бүх наалт.", "That is all of Saraa's stickers.")), (v, "forgot-to-divide")],
             (f"Батын ${a}$ хэсэг нь ${v}$ наалт: ${v} \\div {a} = {one}$.", f"Bat's ${a}$ parts are ${v}$ stickers: ${v} \\div {a} = {one}$."), ("Мэдэгдэж байгаа тоо хэдэн хэсгийг хамарч байна вэ?", "How many parts does the known number cover?"), [f"Eq({one}*{a}, {v})"], fig=f)


@D_.kind("stripped-drill", 2, [(3, 4, 5, 6), (5, 8, 7, 12), (4, 9, 7, 15)])
def _(a, b, c, d):
    n = b * d // gcd(b, d)
    return P(f"{rt(a, b)} ба {rt(c, d)} харьцааг жишихийн тулд хоёр дахь тоонуудыг нь ижил болгоно. Ингэхэд тохирох хамгийн бага тоог бичээрэй.", f"To compare {rt(a, b)} and {rt(c, d)}, their second numbers are made equal. Write the smallest number that works.",
             n, [(b * d, "not-simplest", ("Тохирно, гэхдээ хамгийн бага нь биш.", "It works, but it is not the smallest.")), (gcd(b, d), "upside-down", ("Энэ нь ерөнхий хуваагч. Ерөнхий хуваагдагч хэрэгтэй.", "That is the common factor. A common multiple is needed.")), (b + d, "added-instead", ("Нэмэхгүй, ерөнхий хуваагдагчийг олно.", "Do not add them. Find a common multiple.")), (n * 2, "arith")],
             (f"${b}$ ба ${d}$ хоёрын хамгийн бага ерөнхий хуваагдагч ${n}$.", f"The least common multiple of ${b}$ and ${d}$ is ${n}$."), (f"Аль тоо ${b}$, ${d}$ хоёрт зэрэг хуваагдах вэ?", f"Which numbers can be divided by both ${b}$ and ${d}$?"), [f"Eq(ilcm({b},{d}), {n})"])


@D_.kind("compare", 2, [("Цорго $4$ минутад $12$ литр ус гоожуулна.", "A tap gives $12$ litres in $4$ minutes.", "$1$ литр ус гоожих", "$1$ litre", 12, 4), ("Уншигч $20$ минутад $15$ хуудас уншина.", "A reader finishes $15$ pages in $20$ minutes.", "$1$ хуудас унших", "$1$ page", 15, 20), ("Гүйгч $24$ минутад $5$ км гүйнэ.", "A runner covers $5$ km in $24$ minutes.", "$1$ км гүйх", "$1$ kilometre", 5, 24)])
def _(mn, en, w, we, a, t):
    v, o = Q(t, a), Q(a, t)
    d = lambda x: f"${rat(x)}$"
    return P(f"{mn} {w} хугацаа хэдэн минут вэ? Бутархайгаар бичээрэй.", f"{en} How many minutes does {we} take? Write a fraction.",
             d(v), [(d(o), "upside-down"), (d(abs(a - t)), "difference-not-ratio"), (d(Q(t, a + t)), "part-for-whole", ("Энд хоёр хэмжээг нэмэхгүй.", "The two amounts are not added here.")), (d(a * t), "multiplied-not-divided")],
             (f"Хугацааг тоо хэмжээнд хуваана: ${t} \\div {a} = {rat(v)}$ минут.", f"Divide the time by the amount: ${t} \\div {a} = {rat(v)}$ of a minute." if v < 1 else f"Divide the time by the amount: ${t} \\div {a} = {rat(v)}$ minutes."), ("Хариу минутаар гарах тул минутыг хуваана.", "The answer is in minutes, so the minutes are divided."), [f"Eq({a}*{q(v)}, {t})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Нэгжид ногдох хэмжээ", "The amount for one"),
         ("Нэг цаг, нэг литр, нэг кг-д ногдох хэмжээг олоод хэрэглэнэ.", "Find the amount for one hour, one litre or one kilogram and use it."),
         ("Хурд, үнэ, зарцуулалтыг нэгжид ногдох хэмжээгээр нь олох, жиших.", "Find and compare speeds, prices and other rates through the amount for one."),
         ("Хуваагаад гарсан тоо юу илэрхийлэхийг нэгжээр нь шалгана.", "Check what the quotient means by looking at its units."))


@E.kind("direct", 1, [("Принтер $6$ минутад $90$ хуудас хэвлэв. $1$ минутад хэдэн хуудас хэвлэсэн бэ?", "A printer prints $90$ pages in $6$ minutes. How many pages is that in $1$ minute?", 90, 6), ("Туулай $8$ секундэд $96$ м гүйв. $1$ секундэд хэдэн метр гүйсэн бэ?", "A hare runs $96$ m in $8$ seconds. How many metres is that in $1$ second?", 96, 8), ("Машин $20$ л шатахуунаар $250$ км явав. $1$ л шатахуунаар хэдэн километр явсан бэ?", "A car goes $250$ km on $20$ litres of fuel. How many kilometres is that on $1$ litre?", 250, 20)])
def _(mn, en, a, b):
    v = Q(a, b)
    return P(mn, en, v, [(Q(b, a), "upside-down"), (a * b, "multiplied-not-divided"), (a - b, "difference-not-ratio"), (v * 10, "arith")],
             f"${a} \\div {b} = {D(v)}$.", (f"Нийт хэмжээг {W(b, 'dat')} хуваагаарай.", f"Divide the whole amount by ${b}$."), [f"Eq({b}*{q(v)}, {a})"])


@E.kind("figure", 2, [(9, 12, 14250, 14430), (8, 10, 6320, 6460), (13, 17, 25100, 25380)])
def _(s, e, a, b):
    t, d = e - s, b - a
    v = Q(d, t)
    tb = rows([("Цаг", "Time"), ("Километрийн заалт", "Kilometre reading")], [[f"${s}{{:}}00$", f"${big(a)}$"], [f"${e}{{:}}00$", f"${big(b)}$"]])
    return P(f"Жолооч замд гарахдаа болон очих газартаа хүрэхдээ машины километрийн заалтыг тэмдэглэв. Машин дунджаар цагт хэдэн километр явсан бэ?{tb[0]}", f"A driver wrote down the car's kilometre reading at the start and at the end of a trip. How many kilometres an hour did the car travel on average?{tb[1]}",
             v, [(d, "forgot-to-divide"), (Q(d, e), "misread", ("Цагийн заалтад биш, өнгөрсөн хугацаанд хуваана.", "Divide by the time that passed, not by the clock reading.")), (Q(d, t + 1), "arith"), (d - t, "difference-not-ratio")],
             (f"Зам: ${big(b)} - {big(a)} = {d}$ км. Хугацаа: ${e} - {s} = {t}$ цаг. ${d} \\div {t} = {D(v)}$ км/ц.", f"Distance: ${big(b)} - {big(a)} = {d}$ km. Time: ${e} - {s} = {t}$ hours. ${d} \\div {t} = {D(v)}$ km/h."), ("Хэдэн километр, хэдэн цаг явсныг эхлээд олоорой.", "First find how many kilometres and how many hours."), [f"Eq(Rational({b}-{a}, {e}-{s}), {q(v)})"])


@E.kind("figure", 2, [(15, 10, 80), (25, 50, 150), (45, 30, 240)])
def _(m, st, top):
    f = tuple(plane(x=(0, 5), y=(0, top), data=True, xStep=1, yStep=st, xLabel=("Хугацаа (цаг)", "Time (hours)")[k], yLabel=("Зам (км)", "Distance (km)")[k], lines=[(m, 0)]) for k in (0, 1))
    return P(f"График {'жолоочийн' if m > 20 else 'дугуйчны'} явсан замыг харуулна. Тэр цагт хэдэн километр явсан бэ?", f"The graph shows how far a {'driver' if m > 20 else 'cyclist'} has travelled. How many kilometres an hour is that?",
             m, [(2 * m, "forgot-to-divide", ("Энэ нь $2$ цагт явсан зам.", "That is the distance in $2$ hours.")), (st, "misread", ("Энэ нь тэнхлэгийн нэг хуваарь.", "That is one step on the axis.")), (4 * m, "forgot-to-divide", ("Энэ нь $4$ цагт явсан зам.", "That is the distance in $4$ hours.")), (m + 5, "misread")],
             (f"$2$ цагт ${2*m}$ км явсан: ${2*m} \\div 2 = {m}$ км/ц.", f"In $2$ hours the distance is ${2*m}$ km: ${2*m} \\div 2 = {m}$ km/h."), ("Торны зангилааг яг дайрсан цэгийг олоорой.", "Find a point where the line crosses a corner of the grid."), [f"Eq(Rational({2*m}, 2), {m})", f"Eq(Mod({2*m}, {st}), 0)"], fig=f)


@E.kind("compare", 2, [(("Будаа", "rice"), (2, 9000), (3, 12600), (5, 22000)), (("Элсэн чихэр", "sugar"), (2, 7600), (4, 14400), (5, 18500)), (("Гурил", "flour"), (5, 13000), (10, 25000), (25, 65000))])
def _(it, *ps):
    v = [Q(p, m) for m, p in ps]
    i = v.index(min(v))
    c = min(range(3), key=lambda j: ps[j][1])
    o = [j for j in range(3) if j != i]
    t = rows([("Савлагаа", "Pack"), ("Жин (кг)", "Mass (kg)"), ("Үнэ (төгрөг)", "Price (tugriks)")], [[f"${n}$", f"${m}$", f"${big(p)}$"] for n, (m, p) in zip("ABC", ps)])
    an = lambda j, x: f"${'ABC'[j]}$, ${big(x)}$"
    return P(f"{it[0]} гурван өөр савлагаатай. Аль савлагааны $1$ кг нь хамгийн хямд вэ? Савлагааны нэр ба тэр үнийг төгрөгөөр бичээрэй.{t[0]}", f"There are three packs of {it[1]}. In which pack is $1$ kg cheapest? Write the pack and that price in tugriks.{t[1]}",
             an(i, v[i]), [(an(o[0], v[o[0]]), "wrong-choice", ALL3), (an(o[1], v[o[1]]), "wrong-choice", ALL3), (an(c, ps[c][1]), "forgot-to-divide")],
             ("; ".join(f"${n}$: ${big(p)} \\div {m} = {big(x)}$" for n, (m, p), x in zip("ABC", ps, v)) + ".",) * 2, ("Үнэ бүрийг жинд нь хуваагаарай.", "Divide each price by the mass."), [f"Eq(Min({', '.join(f'Rational({p},{m})' for m, p in ps)}), {v[i]})"])


@E.kind("reverse", 3, [(15, 5, "Дугуйчин", "cyclist"), (40, 30, "Автобус", "bus"), (12, 8, "Гүйгч", "runner")])
def _(s, d, w, we):
    v = Q(d * 60, s)
    return P(f"{w} цагт ${s}$ км {'гүйнэ' if we == 'runner' else 'явна'}. ${d}$ км замыг хэдэн минутад туулах вэ?", f"A {we} covers ${s}$ km in an hour. How many minutes does it take to cover ${d}$ km?",
             v, [(s * d, "multiplied-not-divided"), (Q(s, d), "unit-conversion", ("Хэдэн минут болохыг асуусан.", "The question asks for minutes.")), (Q(60, d), "one-step-only", ("$60$ минутыг замын уртад биш, цагт явсан километрт хуваана.", "Divide $60$ minutes by the kilometres covered in an hour, not by the length of the trip.")), (Q(60, s), "one-step-only", ("Энэ нь $1$ км туулах хугацаа.", "That is the time for $1$ km."))],
             (f"$1$ км-т $60 \\div {s} = {D(Q(60, s))}$ минут. ${d} \\cdot {D(Q(60, s))} = {D(v)}$ минут.", f"$1$ km takes $60 \\div {s} = {D(Q(60, s))}$ minutes. ${d} \\cdot {D(Q(60, s))} = {D(v)}$ minutes."), ("$1$ км туулахад хэдэн минут болох вэ?", "How many minutes does $1$ km take?"), [f"Eq(Rational({s},60)*{q(v)}, {d})"])


@E.kind("modelling", 1, [(18, 15), (13, 10), (27, 20)])
def _(n, s):
    k = 60 // s
    v = n * k
    return P(f"Ануу судсаа ${s}$ секунд тоолоход ${n}$ удаа цохилжээ. Энэ хэмнэлээр $1$ минутад хэдэн удаа цохилох вэ?", f"Anu counted ${n}$ heartbeats in ${s}$ seconds. At this pace, how many beats is that in $1$ minute?",
             v, [(n + 60 - s, "added-instead"), (n * s, "arith"), (n * 10, "unit-conversion"), (n * (k - 1), "arith")],
             (f"$60 \\div {s} = {k}$. ${n} \\cdot {k} = {v}$ удаа.", f"$60 \\div {s} = {k}$. ${n} \\cdot {k} = {v}$ beats."), (f"$1$ минутад ${s}$ секунд хэдэн удаа багтах вэ?", f"How many times does ${s}$ seconds fit in $1$ minute?"), [f"Eq(Rational({n},{s})*60, {v})"])


@E.kind("multi-step", 2, [(300, 24, 500), (250, 30, 400), (400, 28, 600)])
def _(d, l, g):
    u = Q(l * 100, d)
    v = u * g / 100
    return P(f"Машин ${d}$ км замд ${l}$ литр шатахуун зарцуулав. Ийм зарцуулалтаар ${g}$ км явахад хэдэн литр шатахуун хэрэгтэй вэ?", f"A car used ${l}$ litres of fuel on ${d}$ km. At the same rate, how many litres are needed for ${g}$ km?",
             v, [(u, "one-step-only", ("Энэ нь $100$ км замд зарцуулах шатахуун.", "That is the fuel for $100$ km.")), (l + (g - d), "added-instead"), (Q(l * d, g), "upside-down"), (l * 2, "arith")],
             (f"$100$ км-т ${l} \\div {D(Q(d, 100))} = {D(u)}$ литр. ${D(u)} \\cdot {g // 100} = {D(v)}$ литр.", f"$100$ km takes ${l} \\div {D(Q(d, 100))} = {D(u)}$ litres. ${D(u)} \\cdot {g // 100} = {D(v)}$ litres."), ("$100$ км замд хэдэн литр хэрэгтэйг эхлээд олоорой.", "First find how many litres are needed for $100$ km."), [f"Eq(Rational({l},{d})*{g}, {q(v)})"])


@E.kind("compare", 2, [("3.9", 238), ("5.1", 347), ("2.9", 152)])
def _(t, d):
    a, b = round(float(t)), round(d, -1)
    v = Q(b, a)
    return P(f"Машин ${t}$ цагт ${d}$ км явав. Хугацааг бүхэл цаг, замыг аравтын орон хүртэл тоймлоод хурдыг ойролцоогоор олоорой. Цагт хэдэн километр вэ?", f"A car travels ${d}$ km in ${t}$ hours. Round the time to a whole hour and the distance to the nearest ten, and estimate the speed. How many kilometres an hour is it?",
             v, [(a * b, "multiplied-not-divided"), (b, "forgot-to-divide"), (b - a, "difference-not-ratio"), (v + 10, "arith")],
             (f"${t} \\approx {a}$, ${d} \\approx {b}$. ${b} \\div {a} = {D(v)}$ км/ц.", f"${t} \\approx {a}$ and ${d} \\approx {b}$. ${b} \\div {a} = {D(v)}$ km/h."), ("Эхлээд хоёр тоог тоймлоорой.", "Round both numbers first."), [f"Eq(Rational({b},{a}), {q(v)})", f"Abs({q(Q(t))} - {a}) < Rational(1,2)", f"Abs({d} - {b}) < 5"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Хэсэгт хуваах ба масштаб", "Sharing and scaling"),
          ("Эхлээд нэг хэсгийн хэмжээг олно.", "Find the size of one part first."),
          ("Нийт хэмжээ, ялгавар эсвэл нэг хэсгээс бусдыг нь олох.", "Work from a total, a difference or one part to the others."),
          ("Тэнцүү хэсгүүдийг зурж, мэдэгдэж байгаа тоог хэсгийн тоонд нь хуваана.", "Draw equal parts and divide the known number by the parts it covers."))
TWO = [(("Сүү", "Milk"), ("Ус", "Water")), (("Охид", "Girls"), ("Хөвгүүд", "Boys")), (("Хонь", "Sheep"), ("Ямаа", "Goats"))]


@G_.kind("figure", 1, [(3, 5, 40, "Сүү ба усыг хольж нийт $40$ литр ундаа бэлтгэв. Хэдэн литр сүү орсон бэ?", "Milk and water are mixed to make $40$ litres of a drink. How many litres of milk are used?", 0), (4, 3, 28, "Ангид нийт $28$ сурагч бий. Хэдэн охин байна вэ?", "There are $28$ pupils in a class. How many are girls?", 1), (7, 2, 180, "Айл нийт $180$ хонь, ямаатай. Хэдэн хонь байна вэ?", "A family has $180$ sheep and goats in all. How many are sheep?", 2)])
def _(a, b, n, mn, en, i):
    one = n // (a + b)
    f = tuple(tape([(TWO[i][0][k], a, "blue"), (TWO[i][1][k], b, "accent")]) for k in (0, 1))
    return P(f"{mn} Зургийн хэсгүүд тэнцүү.", f"{en} The parts in the picture are equal.", one * a,
             [(one * b, "other-part"), (one, "one-part"), (Q(n, a), "part-for-whole"), (Q(n, 2), "arith", ("Хоёр хэмжээ тэнцүү биш.", "The two amounts are not equal."))],
             (f"${a} + {b} = {a+b}$ хэсэг. ${n} \\div {a+b} = {one}$, ${one} \\cdot {a} = {one*a}$.", f"${a} + {b} = {a+b}$ parts. ${n} \\div {a+b} = {one}$, ${one} \\cdot {a} = {one*a}$."), ("Нийт хэдэн хэсэг байна вэ?", "How many parts are there in all?"), [f"Eq(Rational({a},{a}+{b})*{n}, {one*a})"], fig=f)


@G_.kind("figure", 2, [(5, 2, 12, ("Ах", "Brother"), ("Дүү", "Sister"), 1), (7, 4, 15, ("Ах", "Brother"), ("Дүү", "Sister"), 0), (3, 8, 40, ("Ах", "Brother"), ("Дүү", "Sister"), 1)])
def _(a, b, d, x, y, i):
    one = d // abs(a - b)
    v = one * (a, b)[i]
    f = tuple(tape([(x[k], a, "blue"), (y[k], b, "accent")]) for k in (0, 1))
    who, whe = (("Ах", "the brother"), ("Дүү", "the sister"))[i]
    return P(f"Ах, дүү хоёрын уншсан хуудсыг тэнцүү хэсгээр зурав. {'Ах' if a > b else 'Дүү'} нь ${d}$ хуудсаар илүү уншжээ. {who} нь хэдэн хуудас уншсан бэ?", f"The pages read by a brother and a sister are drawn in equal parts. The {'brother' if a > b else 'sister'} read ${d}$ pages more. How many pages did {whe} read?",
             v, [(one, "one-part"), (one * (b, a)[i], "other-part"), (one * (a + b), "total-not-part"), (Q(d * (a, b)[i], a + b), "part-for-whole", ("Мэдэгдэж байгаа тоо нь нийт хуудас биш, ялгавар.", "The known number is the difference, not the total."))],
             (f"Ялгавар нь ${max(a, b)} - {min(a, b)} = {abs(a-b)}$ хэсэг. ${d} \\div {abs(a-b)} = {one}$, ${one} \\cdot {(a, b)[i]} = {v}$.", f"The difference is ${max(a, b)} - {min(a, b)} = {abs(a-b)}$ parts. ${d} \\div {abs(a-b)} = {one}$, ${one} \\cdot {(a, b)[i]} = {v}$."), ("Нэг мөр нөгөөгөөсөө хэдэн хэсгээр урт байна вэ?", "By how many parts is one row longer?"), [f"Eq(Rational({v},{(a, b)[i]})*{abs(a-b)}, {d})"], fig=f)


@G_.kind("figure", 2, [(5, 2, 30, 4, 5), (6, 4, 18, 6, 3), (5, 3, 45, 6, 5)])
def _(n, i, km, l, j):
    u, w = Q(km, i), Q(l, i)
    v = u * j
    f = dline(n, {0: "0", i: str(km), j: "?"}, {0: "0", i: str(l), j: D(w * j)}, ("", ""))
    f["geo"]["objects"] = [o for o in f["geo"]["objects"] if o.get("label") != ""]
    return P("Дээд шулуун явсан замыг километрээр, доод шулуун зарцуулсан шатахууныг литрээр харуулна. Асуултын тэмдгийн оронд ямар тоо байх вэ?", "The top line shows the distance in kilometres and the bottom line the fuel used in litres. Which number replaces the question mark?",
             v, [(km + (j - i), "added-instead"), (u, "one-part", ("Энэ нь нэг алхмын хэмжээ.", "That is the size of one step.")), (v + u, "arith"), (km * 2 if v != km * 2 else v - u, "arith")],
             (f"${i}$ алхам нь ${km}$ км, нэг алхам нь ${km} \\div {i} = {D(u)}$ км. ${D(u)} \\cdot {j} = {D(v)}$ км.", f"${i}$ steps are ${km}$ km, so one step is ${km} \\div {i} = {D(u)}$ km. ${D(u)} \\cdot {j} = {D(v)}$ km."), ("Дээд шулууны нэг алхам хэдэн километр вэ?", "How many kilometres is one step on the top line?"), [f"Eq(Rational({km},{l})*{q(w*j)}, {q(v)})"], fig=f)


@G_.kind("figure", 3, [(5, 3, 2, 5), (4, 5, 3, 2), (6, 4, 4, 6)])
def _(a, b, c, k):
    n = a + b
    v = Q(n * k, c)
    path = [(1, 1), (1 + a, 1), (1 + a, 1 + b)]
    return P(f"Газрын зураг дээр $A$ тосгоноос $B$ тосгон хүрэх замыг зурав. Нэг нүдний тал $1$ см. Зургийн ${c}$ см нь бодит ${k}$ км болно. Зам хэдэн километр урт вэ?", f"A map shows the road from village $A$ to village $B$. Each square is $1$ cm wide. ${c}$ cm on the map is ${k}$ km in real life. How many kilometres long is the road?",
             v, [(n, "one-step-only", ("Энэ нь зураг дээрх урт сантиметрээр.", "That is the length on the map in centimetres.")), (n * k, "forgot-to-divide"), (Q(n * c, k), "upside-down"), (n + k - c, "added-instead")],
             (f"Зураг дээр ${a} + {b} = {n}$ см. ${n} \\div {c} = {D(Q(n, c))}$, ${D(Q(n, c))} \\cdot {k} = {D(v)}$ км.", f"On the map it is ${a} + {b} = {n}$ cm. ${n} \\div {c} = {D(Q(n, c))}$, ${D(Q(n, c))} \\cdot {k} = {D(v)}$ km."), (f"Замын уртад ${c}$ см хэдэн удаа багтах вэ?", f"How many times does ${c}$ cm fit into the road?"), [f"Eq(Rational({k},{c})*({a}+{b}), {q(v)})"],
             fig=plane(x=(0, a + 2), y=(0, b + 2), bare=True, paths=[path], points=[(1, 1, "A"), (1 + a, 1 + b, "B")]))


@G_.kind("reverse", 2, [(4, 5, 20), (7, 3, 21), (5, 8, 25)])
def _(a, b, k):
    v = k // a * (a + b) if k % a == 0 else k // b * (a + b)
    r = k % a == 0 and not (k % b == 0)
    one = k // a if r else k // b
    p, o = (a, b) if r else (b, a)
    v = one * (a + b)
    nm, ne = ("улаан", "red") if r else ("шар", "yellow")
    return P(f"Цэцгийн мандалд улаан ба шар цэцэг {rt(a, b)} харьцаатай байна. Үүний ${k}$ нь {nm}. Нийт хэдэн цэцэг байна вэ?", f"A flower bed has red and yellow flowers in the ratio {rt(a, b)}. ${k}$ of them are {ne}. How many flowers are there in all?",
             v, [(one * o, "other-part"), (one, "one-part"), (k * (a + b), "forgot-to-divide"), (k + a + b, "added-instead")],
             (f"{'Улаан' if r else 'Шар'} нь ${p}$ хэсэг: ${k} \\div {p} = {one}$. Нийт ${a} + {b} = {a+b}$ хэсэг: ${one} \\cdot {a+b} = {v}$.", f"The {ne} flowers are ${p}$ parts: ${k} \\div {p} = {one}$. There are ${a} + {b} = {a+b}$ parts: ${one} \\cdot {a+b} = {v}$."), (f"${k}$ цэцэг хэдэн хэсэг вэ?", f"How many parts are ${k}$ flowers?"), [f"Eq(Rational({p},{a}+{b})*{v}, {k})"])


@G_.kind("modelling", 3, [(2, 3, 4, 45), (1, 2, 5, 64), (3, 4, 5, 84)])
def _(a, b, c, n):
    one = n // (a + b + c)
    return P(f"Гурван найз ${n}$ жигнэмгийг ${a} : {b} : {c}$ харьцаагаар хуваав. Хамгийн их авсан нь хамгийн бага авснаасаа хэдээр илүү авсан бэ?", f"Three friends share ${n}$ biscuits in the ratio ${a} : {b} : {c}$. How many more does the one with the most get than the one with the fewest?",
             one * (c - a), [(one * c, "one-step-only", ("Энэ нь хамгийн их хувь. Ялгаврыг асуусан.", "That is the largest share. The difference was asked for.")), (c - a, "one-step-only", ("Энэ нь хэсгийн тоо, жигнэмгийн тоо биш.", "That is a number of parts, not of biscuits.")), (one, "one-part"), (one * a, "one-step-only")],
             (f"${a} + {b} + {c} = {a+b+c}$ хэсэг, нэг хэсэг ${n} \\div {a+b+c} = {one}$. Ялгавар ${c} - {a} = {c-a}$ хэсэг: ${one} \\cdot {c-a} = {one*(c-a)}$.", f"${a} + {b} + {c} = {a+b+c}$ parts, one part is ${n} \\div {a+b+c} = {one}$. The difference is ${c} - {a} = {c-a}$ parts: ${one} \\cdot {c-a} = {one*(c-a)}$."), ("Нэг хэсэгт хэдэн жигнэмэг ногдох вэ?", "How many biscuits are in one part?"), [f"Eq(Rational({n},{a}+{b}+{c})*({c}-{a}), {one*(c-a)})"])


FOOD = [("Гурил (г)", "Flour (g)", "Гурил", "flour"), ("Мах (г)", "Meat (g)", "Мах", "meat"), ("Сонгино (г)", "Onion (g)", "Сонгино", "onion")]


@G_.kind("multi-step", 2, [(4, (600, 500, 80), 10, 1), (6, (900, 720, 120), 5, 0), (5, (750, 600, 100), 8, 2)])
def _(n, vs, m, i):
    x = vs[i]
    v = Q(x * m, n)
    t = rows([("Орц", "Ingredient"), (f"${n}$ хүнд", f"For ${n}$ people")], [[(f[0], f[1]), f"${y}$"] for f, y in zip(FOOD, vs)])
    return P(f"Хуушуурын орцыг хүснэгтэд өгөв. ${m}$ хүнд хийхэд хэдэн грамм {FOOD[i][2].lower()} хэрэгтэй вэ?{t[0]}", f"The table gives the ingredients for khuushuur. How many grams of {FOOD[i][3]} are needed for ${m}$ people?{t[1]}",
             v, [(Q(x, n), "one-step-only", ("Энэ нь нэг хүнд ногдох хэмжээ.", "That is the amount for one person.")), (x + m - n, "added-instead"), (x * m, "forgot-to-divide"), (Q(vs[(i + 1) % 3] * m, n), "misread", ("Өөр орцын тоог авчээ.", "That uses a different ingredient."))],
             (f"$1$ хүнд ${x} \\div {n} = {D(Q(x, n))}$ г. ${D(Q(x, n))} \\cdot {m} = {D(v)}$ г.", f"$1$ person needs ${x} \\div {n} = {D(Q(x, n))}$ g. ${D(Q(x, n))} \\cdot {m} = {D(v)}$ g."), ("Нэг хүнд хэдэн грамм ногдох вэ?", "How many grams are there for one person?"), [f"Eq(Rational({x},{n})*{m}, {q(v)})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Юуг буруу хийснийг олоод зөв хариуг бичнэ.", "Find what was done wrong and write the right answer."),
         ("Харьцаа, хурдны түгээмэл алдааг таньж засах.", "Recognise and correct the usual mistakes with ratios and rates."),
         ("Хариуг анхны нөхцөлд тавьж шалгана.", "Test the answer against the story."))


@G.kind("find-the-mistake", 1, [(2, 3, 6), (5, 4, 20), (3, 7, 12)])
def _(a, b, c):
    w, v = b + c - a, b * c // a
    return P(f"Номин ${a} : {b} = {c} : \\square$ бодлогыг «${a} + {c-a} = {c}$ тул ${b} + {c-a} = {w}$» гэж бодов. Зөв тоог бичээрэй.", f"Nomin solved ${a} : {b} = {c} : \\square$ like this: “${a} + {c-a} = {c}$, so ${b} + {c-a} = {w}$.” Write the right number.",
             v, [(w, "repeats-mistake"), (b * (c - a), "arith"), (b, "one-side-only"), (v + b, "arith")],
             (f"Тэнцүү харьцааг нэмэх биш, үржүүлэх замаар олно: ${a} \\cdot {c // a} = {c}$, ${b} \\cdot {c // a} = {v}$.", f"Equal ratios come from multiplying, not adding: ${a} \\cdot {c // a} = {c}$, ${b} \\cdot {c // a} = {v}$."), (f"${a}$ хэд дахин ихсэж ${c}$ болсон бэ?", f"How many times larger is ${c}$ than ${a}$?"), [f"Eq(Rational({a},{b}), Rational({c},{v}))", f"Ne(Rational({a},{b}), Rational({c},{w}))"])


@G.kind("find-the-mistake", 1, [(3, 5), (2, 7), (4, 5)])
def _(a, b):
    return P(f"Савтай жимсний алим ба жүржийн тооны харьцаа {rt(a, b)}. Бат «жимсний ${F(a, b)}$ нь алим» гэв. Алдааг нь засаж, нийт жимсэнд алимын эзлэх хэсгийг бутархайгаар бичээрэй.", f"In a bowl the ratio of apples to oranges is {rt(a, b)}. Bat says: “${F(a, b)}$ of the fruit are apples.” Correct him: write the fraction of all the fruit that are apples.",
             f"${F(a, a+b)}$", [(f"${F(a, b)}$", "repeats-mistake"), (f"${F(b, a+b)}$", "other-part"), (f"${F(b, a)}$", "upside-down"), (f"${F(1, a)}$", "arith")],
             (f"Бат алимыг жүржид хуваажээ. Нийт ${a} + {b} = {a+b}$ хэсгийн ${a}$ нь алим: ${F(a, a+b)}$.", f"Bat divided by the oranges. There are ${a} + {b} = {a+b}$ parts and ${a}$ of them are apples: ${F(a, a+b)}$."), ("Бутархайн хуваарьт бүх жимс орно.", "All the fruit goes in the denominator."), [f"Eq(1 - Rational({b},{a}+{b}), Rational({a},{a+b}))"])


@G.kind("find-the-mistake", 2, [(5, 20), (4, 16), (3, 15)])
def _(d, t):
    w, v = t // d, Q(d * 60, t)
    if 60 % t:
        why = (f"${w}$ нь $1$ км-т зарцуулсан минут. $1$ цаг нь $60$ минут: $60 \\div {w} = {D(v)}$ км/ц.", f"${w}$ is the number of minutes for $1$ km. An hour is $60$ minutes: $60 \\div {w} = {D(v)}$ km/h.")
        hint = (f"$1$ км-т ${w}$ минут зарцуулжээ. $60$ минутад хэдэн километр гүйх вэ?", f"$1$ km took ${w}$ minutes. How many kilometres is that in $60$ minutes?")
    else:
        why = (f"${w}$ нь $1$ км-т зарцуулсан минут. $1$ цагт ${t}$ минут $60 \\div {t} = {60 // t}$ удаа багтана: ${d} \\cdot {60 // t} = {D(v)}$ км/ц.", f"${w}$ is the number of minutes for $1$ km. $60 \\div {t} = {60 // t}$, so in an hour it is ${d} \\cdot {60 // t} = {D(v)}$ km/h.")
        hint = (f"$1$ цагт ${t}$ минут хэдэн удаа багтах вэ?", f"How many times does ${t}$ minutes fit in $1$ hour?")
    return P(f"Гүйгч ${d}$ км замыг ${t}$ минутад гүйв. Сүхээ «${t} \\div {d} = {w}$ тул цагт ${w}$ км гүйжээ» гэв. Цагт хэдэн километр гүйсэн бэ?", f"A runner covers ${d}$ km in ${t}$ minutes. Sukhee says: “${t} \\div {d} = {w}$, so that is ${w}$ km an hour.” How many kilometres an hour is it really?",
             v, [(w, "repeats-mistake"), (d * t, "multiplied-not-divided"), (Q(60, d), "upside-down"), (d + 60 - t, "added-instead")],
             why, hint, [f"Eq({q(v)}*Rational({t},60), {d})", f"Ne({w}, {q(v)})"])


@G.kind("find-the-mistake", 2, [(4, 6400, 10, 14500), (3, 5400, 8, 13600), (6, 9000, 15, 21000)])
def _(a, p, b, r):
    u, v = Q(p, a), Q(r, b)
    return P(f"${a}$ дэвтэртэй боодол ${big(p)}$ төгрөг, ${b}$ дэвтэртэй боодол ${big(r)}$ төгрөг. Марал «${big(p)} < {big(r)}$ тул жижиг боодлын дэвтэр хямд» гэв. Хямд боодлын нэг дэвтэр нь хэдэн төгрөг вэ?", f"A pack of ${a}$ notebooks costs ${big(p)}$ tugriks and a pack of ${b}$ costs ${big(r)}$. Maral says: “${big(p)} < {big(r)}$, so notebooks in the small pack are cheaper.” How many tugriks is one notebook in the pack that is really cheaper?",
             v, [(u, "wrong-choice", ("Энэ нь жижиг боодлын нэг дэвтрийн үнэ.", "That is one notebook in the small pack.")), (abs(r - p), "difference-not-ratio"), (Q(r - p, b - a), "difference-not-ratio"), (r, "forgot-to-divide")],
             (f"Боодол дахь дэвтрийн тоо өөр тул нэг дэвтрийн үнийг жишнэ: ${big(p)} \\div {a} = {big(u)}$, ${big(r)} \\div {b} = {big(v)}$. Том боодол хямд.", f"The packs differ in size, so compare one notebook: ${big(p)} \\div {a} = {big(u)}$, ${big(r)} \\div {b} = {big(v)}$. The large pack is cheaper."), ("Боодол бүрийн нэг дэвтрийн үнийг олоорой.", "Find the price of one notebook in each pack."), [f"Eq(Min(Rational({p},{a}), Rational({r},{b})), {v})"])


@G.kind("find-the-mistake", 2, [(1, 3, 24), (2, 4, 48), (1, 5, 30)])
def _(a, b, n):
    w, v = Q(n, b) * a, Q(n * a, a + b)
    return P(f"${n}$ литр сүүг тараг бүрэх, бяслаг хийхэд {rt(a, b)} харьцаагаар хуваана. Дорж тараг бүрэх сүүг ${n} \\div {b} " + (f"\\cdot {a} " if a > 1 else "") + f"= {D(w)}$ литр гэж олов. Зөв хариу хэдэн литр вэ?", f"${n}$ litres of milk are split between yoghurt and cheese in the ratio {rt(a, b)}. Dorj found the milk for yoghurt as ${n} \\div {b} " + (f"\\cdot {a} " if a > 1 else "") + f"= {D(w)}$ litres. How many litres is the right answer?",
             v, [(w, "repeats-mistake"), (n - v, "other-part"), (Q(n, a + b) if a > 1 else Q(n, 2), "one-part" if a > 1 else "arith"), (n - w, "arith")],
             (f"Нийт ${a} + {b} = {a+b}$ хэсэгт хуваана: ${n} \\div {a+b} = {D(Q(n, a+b))}$" + (f", ${D(Q(n, a+b))} \\cdot {a} = {D(v)}$" if a > 1 else "") + " литр.", f"There are ${a} + {b} = {a+b}$ parts: ${n} \\div {a+b} = {D(Q(n, a+b))}$" + (f", ${D(Q(n, a+b))} \\cdot {a} = {D(v)}$" if a > 1 else "") + " litres."), ("Нийт сүү хэдэн тэнцүү хэсэгт хуваагдах вэ?", "Into how many equal parts is all the milk split?"), [f"Eq({q(v)} + {q(Q(n*b, a+b))}, {n})", f"Eq({q(v)}/{q(Q(n*b, a+b))}, Rational({a},{b}))"])


@G.kind("find-the-mistake", 2, [(2, 50, "м", "m", "см", "cm", 100), (3, 45, "цаг", "hours", "минут", "minutes", 60), (2, 400, "кг", "kg", "г", "g", 1000)])
def _(a, b, u, ue, w, we, k):
    s, t = low(a * k, b)
    x, y = low(a, b)
    return P(f"Анужин ${a}$ {u} ба ${b}$ {w} хоёрын харьцааг {rt(x, y)} гэж бичжээ. Зөв харьцааг хамгийн энгийн хэлбэрээр бичээрэй.", f"Anujin wrote the ratio of ${a}$ {ue} to ${b}$ {we} as {rt(x, y)}. Write the right ratio in simplest form.",
             rt(s, t), [(rt(x, y), "repeats-mistake"), (rt(t, s), "order-swapped"), (rt(*low(a * 10, b)), "unit-conversion"), (rt(s + 1, t), "arith")],
             (f"Нэгжийг ижил болгоогүй байна. ${a}$ {u} нь ${a*k}$ {w}: {rt(a*k, b)} буюу {rt(s, t)}.", f"The units were not made the same. ${a}$ {ue} is ${a*k}$ {we}: {rt(a*k, b)} is {rt(s, t)}."), (f"${a}$ {u} нь хэдэн {w} вэ?", f"How many {we} are in ${a}$ {ue}?"), [f"Eq(Rational({a}*{k},{b}), Rational({s},{t}))", f"Eq(gcd({s},{t}), 1)"])


@G.kind("find-the-mistake", 3, [(3, 4, 5, 6), (2, 3, 4, 5), (5, 6, 8, 9)])
def _(a, b, c, d):
    n = b * d // gcd(b, d)
    x, y = a * n // b, c * n // d
    return P(f"Хар ба цагаан будгийг $A$ хольцод {rt(a, b)}, $B$ хольцод {rt(c, d)} харьцаагаар оруулжээ. Билгүүн «${b} - {a} = {d} - {c}$ тул өнгө нь адил» гэв. Хоёуланд нь ${n}$ литр цагаан будаг орвол $B$ хольцод хар будаг хэдэн литрээр илүү байх вэ?", f"Black and white are mixed in the ratio {rt(a, b)} in mix $A$ and {rt(c, d)} in mix $B$. Bilguun says: “${b} - {a} = {d} - {c}$, so the shades are the same.” If each uses ${n}$ litres of white, how many more litres of black does mix $B$ use?",
             abs(y - x), [(y, "one-step-only", ("Энэ нь $B$ хольцын бүх хар будаг.", "That is all the black in mix $B$.")), (x, "one-step-only", ("Энэ нь $A$ хольцын бүх хар будаг.", "That is all the black in mix $A$.")), (c - a if c - a != abs(y - x) else c, "difference-not-ratio"), (abs(y - x) + 1, "arith")],
             (f"Ялгавраар жишиж болохгүй. $A$: ${a} \\cdot {n // b} = {x}$, $B$: ${c} \\cdot {n // d} = {y}$. ${y} - {x} = {y-x}$ литрээр илүү тул өнгө адил биш.", f"The differences do not compare the shades. $A$: ${a} \\cdot {n // b} = {x}$, $B$: ${c} \\cdot {n // d} = {y}$. ${y} - {x} = {y-x}$, so $B$ is darker."), (f"Харьцаа бүрийн хоёр дахь тоог ${n}$ болгоорой.", f"Turn the second number of each ratio into ${n}$."), [f"Eq(Rational({c},{d})*{n} - Rational({a},{b})*{n}, {y-x})", f"{y} > {x}"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамтай бодлого", "Problems with several steps"),
         ("Нэгжид ногдох хэмжээ эсвэл нэг хэсгээс эхэлнэ.", "Start from the amount for one or from one part."),
         ("Харьцаа ба хурдыг хэд хэдэн алхамтай бодлогод хэрэглэх.", "Use ratios and rates in problems with several steps."),
         ("Алхам бүрийн хариуг нэгжтэй нь бичиж явна.", "Write the units with the answer of every step."))


@H.kind("modelling", 2, [(3, 7500, 5, 20000), (4, 10000, 6, 20000), (2, 9000, 3, 15000)])
def _(a, p, b, m):
    u = Q(p, a)
    v = m - u * b
    return P(f"${a}$ кг алим ${big(p)}$ төгрөг. Туяа ${big(m)}$ төгрөгтэй очоод ${b}$ кг алим авбал хэдэн төгрөг үлдэх вэ?", f"${a}$ kg of apples cost ${big(p)}$ tugriks. Tuya has ${big(m)}$ tugriks and buys ${b}$ kg. How many tugriks are left?",
             v, [(u * b, "one-step-only", ("Энэ нь төлсөн мөнгө.", "That is the money paid.")), (m - p, "one-step-only", (f"Энэ нь ${a}$ кг авахад үлдэх мөнгө.", f"That is what is left after ${a}$ kg.")), (m - u, "one-step-only"), (u, "one-part", ("Энэ нь $1$ кг-ийн үнэ.", "That is the price of $1$ kg."))],
             (f"$1$ кг нь ${big(p)} \\div {a} = {big(u)}$. ${b}$ кг нь ${big(u)} \\cdot {b} = {big(u*b)}$. ${big(m)} - {big(u*b)} = {big(v)}$ төгрөг.", f"$1$ kg is ${big(p)} \\div {a} = {big(u)}$. ${b}$ kg is ${big(u)} \\cdot {b} = {big(u*b)}$. ${big(m)} - {big(u*b)} = {big(v)}$ tugriks."), ("$1$ кг алим ямар үнэтэй вэ?", "How much is $1$ kg of apples?"), [f"Eq({m} - Rational({p},{a})*{b}, {v})"])


@H.kind("multi-step", 2, [(12, 9, 3), (15, 11, 2), (14, 10, 4)])
def _(a, b, t):
    v = (a + b) * t
    return P(f"Хоёр дугуйчин нэг газраас эсрэг зүгт зэрэг гарав. Нэг нь цагт ${a}$ км, нөгөө нь ${b}$ км явна. ${t}$ цагийн дараа тэдний хоорондох зай хэдэн километр болох вэ?", f"Two cyclists leave the same place at the same time in opposite directions. One rides ${a}$ km an hour, the other ${b}$ km. How many kilometres apart are they after ${t}$ hours?",
             v, [((a - b) * t, "arith", ("Эсрэг зүгт явбал зайнуудыг нэмнэ.", "In opposite directions the distances are added.")), (a + b, "one-step-only", ("Энэ нь нэг цагийн дараах зай.", "That is the distance after one hour.")), (a * t, "one-step-only"), (b * t, "one-step-only")],
             (f"Цаг тутам ${a} + {b} = {a+b}$ км холдоно. ${a+b} \\cdot {t} = {v}$ км.", f"Every hour they move ${a} + {b} = {a+b}$ km further apart. ${a+b} \\cdot {t} = {v}$ km."), ("Нэг цагт хоорондох зай хэдээр ихсэх вэ?", "How much does the distance grow in one hour?"), [f"Eq({a}*{t} + {b}*{t}, {v})"])


@H.kind("multi-step", 3, [(12, 3, 90), (15, 5, 120), (20, 8, 60)])
def _(a, b, n):
    v = Q(n, a - b)
    return P(f"Хоосон саванд минутад ${a}$ литр ус орж, доод цоорхойгоор нь минутад ${b}$ литр гоожно. ${n}$ литрийн сав хэдэн минутад дүүрэх вэ?", f"Water runs into an empty tank at ${a}$ litres a minute and leaks out at ${b}$ litres a minute. How many minutes does it take to fill the ${n}$ litre tank?",
             v, [(Q(n, a), "one-step-only", ("Гоожсон усыг тооцоогүй байна.", "The leak was left out.")), (Q(n, a + b), "added-instead", ("Гоожсон усыг хасна, нэмэхгүй.", "The leak is subtracted, not added.")), (a - b, "one-step-only", ("Энэ нь минутад нэмэгдэх литр.", "That is the number of litres gained in a minute.")), (n - (a - b), "difference-not-ratio")],
             (f"Минутад ${a} - {b} = {a-b}$ литр нэмэгдэнэ. ${n} \\div {a-b} = {D(v)}$ минут.", f"Each minute adds ${a} - {b} = {a-b}$ litres. ${n} \\div {a-b} = {D(v)}$ minutes."), ("Нэг минутад саванд хэдэн литр ус үлдэх вэ?", "How many litres stay in the tank each minute?"), [f"Eq({a}*{q(v)} - {b}*{q(v)}, {n})"])


@H.kind("multi-step", 3, [(3, 5, 40, 5), (2, 3, 30, 3), (4, 5, 45, 10)])
def _(a, b, n, k):
    o = n // (a + b)
    x, y = a * o, b * o
    s, t = low(x + k, y)
    return P(f"Хайрцагт улаан, хөх бөмбөг {rt(a, b)} харьцаатай, нийт ${n}$ байв. ${k}$ улаан бөмбөг нэмжээ. Улаан ба хөх бөмбөгийн шинэ харьцааг хамгийн энгийн хэлбэрээр бичээрэй.", f"A box held ${n}$ red and blue balls in the ratio {rt(a, b)}. Then ${k}$ red balls were added. Write the new ratio of red to blue in simplest form.",
             rt(s, t), [(rt(*low(a + k, b)), "added-instead", ("Хэсгийн тоонд биш, бөмбөгийн тоонд нэмнэ.", "Add to the number of balls, not to the parts.")), (rt(a, b), "one-step-only", ("Энэ нь анхны харьцаа.", "That is the first ratio.")), (rt(t, s), "order-swapped"), (rt(*low(x, y + k)), "misread", ("Хөх биш, улаан бөмбөг нэмсэн.", "Red balls were added, not blue ones."))],
             (f"Нэг хэсэг ${n} \\div {a+b} = {o}$: улаан ${x}$, хөх ${y}$. Нэмсний дараа {rt(x+k, y)} буюу {rt(s, t)}." if s != x + k else f"Нэг хэсэг ${n} \\div {a+b} = {o}$: улаан ${x}$, хөх ${y}$. Нэмсний дараа {rt(s, t)}.", f"One part is ${n} \\div {a+b} = {o}$: ${x}$ red and ${y}$ blue. Afterwards it is {rt(x+k, y)}, or {rt(s, t)}." if s != x + k else f"One part is ${n} \\div {a+b} = {o}$: ${x}$ red and ${y}$ blue. Afterwards it is {rt(s, t)}."), ("Анх улаан, хөх тус бүр хэдэн бөмбөг байсан бэ?", "How many red and how many blue balls were there at first?"), [f"Eq(({n}*Rational({a},{a+b}) + {k})/({n}*Rational({b},{a+b})), Rational({s},{t}))", f"Eq(gcd({s},{t}), 1)"])


@H.kind("reverse", 3, [(3, 2, 5, 4), (4, 3, 6, 3), (5, 2, 3, 2)])
def _(a, b, c, n):
    v = Q(n * a * c, b)
    return P(f"Хүүхдүүд тоглоом солилцдог. $1$ машиныг ${a}$ бөмбөгөөр, ${b}$ бөмбөгийг ${c}$ картаар сольж болно. ${n}$ машиныг хэдэн картаар сольж болох вэ?", f"Children swap toys. $1$ car is worth ${a}$ balls and ${b}$ balls are worth ${c}$ cards. How many cards are ${n}$ cars worth?",
             v, [(n * a, "one-step-only", ("Энэ нь бөмбөгийн тоо.", "That is the number of balls.")), (n * a * c, "forgot-to-divide"), (Q(n * a * b, c), "upside-down"), (n * a + c - b, "added-instead")],
             (f"${n}$ машин нь ${n} \\cdot {a} = {n*a}$ бөмбөг. ${n*a} \\div {b} = {D(Q(n*a, b))}$, ${D(Q(n*a, b))} \\cdot {c} = {D(v)}$ карт.", f"${n}$ cars are ${n} \\cdot {a} = {n*a}$ balls. ${n*a} \\div {b} = {D(Q(n*a, b))}$, ${D(Q(n*a, b))} \\cdot {c} = {D(v)}$ cards."), (f"${n}$ машин хэдэн бөмбөг болох вэ?", f"How many balls are ${n}$ cars worth?"), [f"Eq({n}*{a}*Rational({c},{b}), {q(v)})"])


@H.kind("figure", 3, [(20, 10, 10, 100), (60, 40, 40, 320), (30, 20, 20, 160)])
def _(m, k, st, top):
    f = tuple(plane(x=(0, 5), y=(0, top), data=True, xStep=1, yStep=st, xLabel=("Хугацаа (цаг)", "Time (hours)")[j], yLabel=("Зам (км)", "Distance (km)")[j], lines=[(m, 0, "A"), (k, 0, "B")]) for j in (0, 1))
    far = 6
    return P(f"$A$ ба $B$ нэг газраас нэг зүгт зэрэг гарч, тогтмол хурдтай явна. ${far}$ цагийн дараа $A$ нь $B$-ээс хэдэн километр түрүүлсэн байх вэ?", f"$A$ and $B$ leave the same place together, in the same direction, and keep a steady speed. How many kilometres ahead of $B$ is $A$ after ${far}$ hours?",
             (m - k) * far, [(m - k, "one-step-only", ("Энэ нь нэг цагийн дараах ялгаа.", "That is the gap after one hour.")), (m * far, "one-step-only", ("Энэ нь $A$-гийн явсан зам.", "That is how far $A$ went.")), ((m - k) * 5, "misread", ("Энэ нь $5$ цагийн дараах ялгаа.", "That is the gap after $5$ hours.")), ((m + k) * far, "added-instead", ("Нэг зүгт явж байгаа тул хасна.", "They go the same way, so subtract."))],
             (f"$2$ цагт $A$ ${2*m}$ км, $B$ ${2*k}$ км явсан тул хурд нь ${m}$ ба ${k}$ км/ц. ${m} - {k} = {m-k}$, ${m-k} \\cdot {far} = {(m-k)*far}$ км.", f"In $2$ hours $A$ goes ${2*m}$ km and $B$ goes ${2*k}$ km, so the speeds are ${m}$ and ${k}$ km/h. ${m} - {k} = {m-k}$, ${m-k} \\cdot {far} = {(m-k)*far}$ km."), ("График дээрээс хоёр хурдыг олоорой.", "Read the two speeds from the graph."), [f"Eq(Rational({2*m},2)*{far} - Rational({2*k},2)*{far}, {(m-k)*far})", f"Eq(Mod({2*m},{st}), 0)", f"Eq(Mod({2*k},{st}), 0)"], fig=f)


@H.kind("recall", 3, [(3, 2, 50), (5, 4, 36), (4, 1, 60)])
def _(a, b, p):
    o = Q(p, 2 * (a + b))
    v = o * a * o * b
    return P(f"Тэгш өнцөгт хашааны урт ба өргөний харьцаа {rt(a, b)}, периметр нь ${p}$ м. Хашааны талбай хэдэн квадрат метр вэ?", f"The length and the width of a rectangular yard are in the ratio {rt(a, b)}, and its perimeter is ${p}$ m. What is its area in square metres?",
             v, [(Q(p, a + b) ** 2 * a * b, "part-for-whole", ("Периметрт урт, өргөн хоёр удаа ордог.", "The perimeter contains the length and the width twice.")), (a * b, "one-step-only", ("Хэсгийн тоог метр болгоогүй байна.", "The parts were not turned into metres.")), (o * a + o * b, "one-step-only", ("Энэ нь урт ба өргөний нийлбэр.", "That is the length plus the width.")), (v * 2, "arith")],
             (f"Урт ба өргөний нийлбэр ${p} \\div 2 = {p//2}$ м, нэг хэсэг ${p//2} \\div {a+b} = {o}$ м. Талууд ${o*a}$ м, ${o*b}$ м. ${o*a} \\cdot {o*b} = {v}$ м².", f"The length and width add up to ${p} \\div 2 = {p//2}$ m, one part is ${p//2} \\div {a+b} = {o}$ m. The sides are ${o*a}$ m and ${o*b}$ m. ${o*a} \\cdot {o*b} = {v}$ m²."), ("Урт ба өргөний нийлбэр периметрийн хагас байдаг.", "The length plus the width is half the perimeter."), [f"Eq(2*({o*a}+{o*b}), {p})", f"Eq(Rational({o*a},{o*b}), Rational({a},{b}))", f"Eq({o*a}*{o*b}, {v})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Эхлээд зураг эсвэл хүснэгт зурж үзээрэй.", "Try drawing a picture or a table first."),
         ("Харьцааны тухай бүх мэдлэгээ нэгтгэн хэрэглэх.", "Use everything about ratios together."),
         ("Өөрчлөгдөхгүй хэмжээг эсвэл ерөнхий тоог хайна.", "Look for what stays the same, or for a common number."))


@X.kind("multi-step", 4, [(2, 3, 4, 5), (3, 4, 6, 7), (5, 6, 9, 10)])
def _(a, b, c, d):
    n = b * c // gcd(b, c)
    x, y = a * n // b, d * n // c
    s, t = low(x, y)
    return P(f"Тэмээ ба адууны тооны харьцаа {rt(a, b)}, адуу ба үхрийн тооны харьцаа {rt(c, d)}. Тэмээ ба үхрийн тооны харьцааг хамгийн энгийн хэлбэрээр бичээрэй.", f"The ratio of camels to horses is {rt(a, b)} and the ratio of horses to cows is {rt(c, d)}. Write the ratio of camels to cows in simplest form.",
             rt(s, t), [(rt(*low(a, d)), "one-side-only", ("Адууны тоо хоёр харьцаанд өөр байна. Эхлээд ижил болгоно.", "The horses have different numbers in the two ratios. Make them equal first.")), (rt(t, s), "order-swapped"), (rt(*low(a * d, b * c)), "upside-down"), (rt(*low(a + c, b + d)), "added-instead")],
             (f"Адууг ${n}$ болгоно: тэмээ ба адуу {rt(x, n)}, адуу ба үхэр {rt(n, y)}. Тэмээ ба үхэр {rt(s, t)}.", f"Make the horses ${n}$: camels to horses {rt(x, n)}, horses to cows {rt(n, y)}. Camels to cows is {rt(s, t)}."), ("Адууны тоог хоёр харьцаанд ижил болгоорой.", "Make the number for horses the same in both ratios."), [f"Eq(Rational({a},{b})*Rational({c},{d}), Rational({s},{t}))", f"Eq(gcd({s},{t}), 1)"])


@X.kind("reverse", 5, [(5, 3, 6), (7, 3, 8), (5, 1, 10)])
def _(a, b, k):
    o = 2 * k // (a - b)
    v = o * (a + b)
    return P(f"Ганаа, Оюу хоёрын шагайны тооны харьцаа {rt(a, b)}. Ганаа Оюуд ${k}$ шагай өгөхөд хоёулаа тэнцүү шагайтай болов. Тэд нийт хэдэн шагайтай вэ?", f"Ganaa and Oyu have ankle bones in the ratio {rt(a, b)}. When Ganaa gives Oyu ${k}$ of them, they have the same number. How many ankle bones do they have altogether?",
             v, [(Q(k * (a + b), a - b), "arith", (f"Анх Ганаа {W(k, 'ins')} биш, {W(2 * k, 'ins')} илүү байсан.", f"At first Ganaa had ${2*k}$ more, not ${k}$ more.")), (o * a, "one-step-only", ("Энэ нь Ганаагийн анхны шагай.", "That is what Ganaa had at first.")), (o * b, "one-step-only", ("Энэ нь Оюугийн анхны шагай.", "That is what Oyu had at first.")), (2 * k, "one-step-only")],
             (f"Анхны ялгавар ${k} + {k} = {2*k}$ шагай, энэ нь ${a} - {b} = {a-b}$ хэсэг. Нэг хэсэг ${2*k} \\div {a-b} = {o}$. Нийт ${o} \\cdot {a+b} = {v}$.", f"The first difference was ${k} + {k} = {2*k}$ bones, which is ${a} - {b} = {a-b}$ parts. One part is ${2*k} \\div {a-b} = {o}$. In all ${o} \\cdot {a+b} = {v}$."), ("Өгөхөөс өмнө Ганаа хэдээр илүү байсан бэ?", "How many more did Ganaa have before giving any away?"), [f"Eq({o*a} - {k}, {o*b} + {k})", f"Eq({o*a} + {o*b}, {v})"])


@X.kind("multi-step", 4, [(4, 3, 24, 6, 5), (3, 5, 30, 10, 4), (5, 2, 20, 3, 6)])
def _(a, t, n, b, s):
    u = Q(n, a * t)
    v = u * b * s
    return P(f"${a}$ оёдолчин ${t}$ өдөрт ${n}$ дээл оёдог. Ийм хурдаар ${b}$ оёдолчин ${s}$ өдөрт хэдэн дээл оёх вэ?", f"${a}$ tailors sew ${n}$ deels in ${t}$ days. At the same pace, how many deels do ${b}$ tailors sew in ${s}$ days?",
             v, [(Q(n * b, a), "one-step-only", ("Өдрийн тоо өөрчлөгдсөнийг тооцоогүй байна.", "The change in the number of days was left out.")), (Q(n * s, t), "one-step-only", ("Оёдолчны тоо өөрчлөгдсөнийг тооцоогүй байна.", "The change in the number of tailors was left out.")), (n + (b - a) + (s - t), "added-instead"), (b * s, "one-step-only")],
             (f"$1$ оёдолчин $1$ өдөрт ${n} \\div {a} \\div {t} = {D(u)}$ дээл оёно. ${D(u)} \\cdot {b} \\cdot {s} = {D(v)}$ дээл.", f"$1$ tailor sews ${n} \\div {a} \\div {t} = {D(u)}$ deels in $1$ day. ${D(u)} \\cdot {b} \\cdot {s} = {D(v)}$ deels."), ("$1$ оёдолчин $1$ өдөрт хэдэн дээл оёх вэ?", "How many deels does $1$ tailor sew in $1$ day?"), [f"Eq(Rational({n},{a}*{t})*{b}*{s}, {q(v)})"])


PARTS = [A, B, C, D_, E, G_, G, H, X]
