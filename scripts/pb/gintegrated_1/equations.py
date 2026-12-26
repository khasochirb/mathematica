# -*- coding: utf-8 -*-
"""Integrated Math 1 · Linear equations and inequalities.

Skill: solve an equation with a reason for every step, read what it means when
the letter disappears, solve an inequality and flip its sign at the right
moment, join conditions with "and" / "or", and read an absolute value as a
distance.
What goes wrong: a step done on one side only, the whole number forgotten when
fractions are cleared, 5 = 8 or 6 = 6 read as a value of x, the sign flipped
for the wrong reason, an end point lost, one of the two distances lost.
Can do it: find the equation or inequality hidden in a drawing, a table or a
measurement, solve it, and say which solutions really fit the situation.
"""
import math

import sympy as sp

from bank_kit import (WHY, F, P, Part, Q, S, W, ang, big, box_fig, circle, dec, geo_fig, lin, nline, note, polygon, rat, scatter, seg,
                      sg, table)

UNIT, PREFIX = "linear-equations-and-inequalities", "im1-le"
TITLE = ("Шугаман тэгшитгэл ба тэнцэтгэл биш", "Linear Equations & Inequalities")
BLURB = ("Алхам бүрээ үндэслэн бодох, зургаас тэгшитгэл гаргах, бутархай, шийдгүй ба дурын тоо шийд болох тохиолдол, тэмдэг эргэх дүрэм, давхар тэнцэтгэл биш, абсолют утга.",
         "Solving with a reason for each step, equations from drawings, fractions, no solution and every number, the flip rule, compound inequalities and absolute value.")
MASTERY = {
    "skill": ("Тэгшитгэл, тэнцэтгэл бишийг алхам бүрээ үндэслэн бодож, абсолют утгыг зай гэж уншина.",
              "Solve equations and inequalities with a reason for every step, and read an absolute value as a distance."),
    "mistakes": [
        ("Үйлдлийг зөвхөн нэг талд хийх.", "Doing an operation on one side only."),
        ("Бутархайг арилгахдаа бүхэл гишүүнийг үржүүлэхээ мартах.", "Forgetting to multiply the whole-number term when clearing fractions."),
        ("Хувьсагч алга болоход үлдсэн тоог шийд гэж унших.", "Reading the numbers that are left as a solution when the letter disappears."),
        ("Сөрөг тоонд хуваахдаа тэмдгийг эргүүлэхгүй байх, эсвэл шалтгаангүй эргүүлэх.", "Not flipping the sign when dividing by a negative number, or flipping it without a reason."),
        ("Завсрын захын тоог оруулах эсэхээ шалгахгүй байх.", "Not checking whether an end point belongs to the answer."),
        ("Абсолют утгатай нөхцөлийн хоёр талын нэгийг нь орхих.", "Losing one of the two sides of an absolute value condition."),
    ],
    "canDo": ("Зураг, хүснэгт, хэмжилтэд нуугдсан тэгшитгэл, тэнцэтгэл бишийг олж бодоод, нөхцөлд үнэхээр тохирох шийдийг ялгана.",
              "Find the equation or inequality hidden in a drawing, a table or a measurement, solve it, and keep the solutions that really fit."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "sign": ("Тэмдгийг алджээ. Хариугаа анхны нөхцөлд тавьж шалгаарай.", "A sign is lost. Put your answer back into the original condition."),
    "swapped": ("Хоёр тооны байрыг сольжээ.", "The two numbers are swapped."),
    "one-more": ("Нэгийг илүү тоолжээ. Захын утгыг шалгаарай.", "One is counted too many. Check the values at the ends."),
    "one-less": ("Нэгийг дутуу тоолжээ. Захын утгыг шалгаарай.", "One is missing. Check the values at the ends."),
    "end-point": ("Захын тоог оруулах эсэх нь буруу байна. Захын тоог нөхцөлд тавьж үзээрэй.", "An end point is treated wrongly. Put it into the condition and see."),
    "one-condition": ("Нэг нөхцөлийг орхижээ. Бүх нөхцөл зэрэг биелэх ёстой.", "One condition is left out. All of them must hold together."),
    "reversed": ("Тэнцэтгэл бишийн чиглэл эсрэг байна. Нэг утга туршаад үзээрэй.", "The inequality points the wrong way. Test one value."),
    "one-side": ("Зөвхөн нэг тохиолдлыг олжээ. Нөгөө талд бас нэг нь бий.", "Only one case is found. There is another one on the other side."),
    "not-both": ("Энэ хоёрын нэг нь нөхцөлд таарахгүй. Тус бүрийг нь шалгаарай.", "One of these two does not fit. Check each of them."),
})

X = sp.Symbol("x")


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def u(v, mn, en):
    return (f"${big(v) if Q(v).q == 1 else dec(v)}$ {mn}", f"${big(v) if Q(v).q == 1 else dec(v)}$ {en}")


def xs(*v):
    """Several values of x as one answer."""
    return "$" + ",\\ ".join(f"x = {rat(a)}" for a in v) + "$"


def bt(lo, a, b, hi, v="x", f=rat):
    return f"${f(lo)} {a} {v} {b} {f(hi)}$"


def poly(*c, fill=True, color=None):
    return polygon(*c, fill=fill, **({"color": color} if color else {}))


def two(f):
    """f(0) with Mongolian words, f(1) with English ones."""
    return f(0), f(1)


def triangle(a, b, la, lb):
    """Triangle ABC with the angles a, b drawn at A and B and the labels la, lb beside them."""
    ta, tb = math.tan(math.radians(a)), math.tan(math.radians(b))
    x = 10 * tb / (ta + tb)
    off = lambda t, lab: .9 / t + .5 + .13 * len(lab)
    pts = {"A": (0, 0), "B": (10, 0), "C": (x, x * ta), "u": (off(ta, la), .5), "v": (10 - off(tb, lb), .5)}
    return geo_fig(pts, [seg("A", "B"), seg("B", "C"), seg("C", "A"), ang("A", "B", "C"), ang("B", "A", "C"), note("u", la), note("v", lb)], show="ABC", height=180)


class Draw:
    """Collects points and objects of a drawing."""

    def __init__(self):
        self.p, self.o = {}, []

    def at(self, x, y):
        k = f"q{len(self.p)}"
        self.p[k] = (x, y)
        return k

    def line(self, a, b, **kw):
        self.o.append(seg(self.at(*a), self.at(*b), **kw))

    def box(self, x, y, w, h, text=None, fill=False, color=None):
        k = [self.at(*c) for c in ((x, y), (x + w, y), (x + w, y + h), (x, y + h))]
        if fill:
            self.o.append(poly(*k, color=color))
        self.o.append(polygon(*k))
        if text is not None:
            self.text(x + w / 2, y + h / 2, text)

    def text(self, x, y, t, **kw):
        self.o.append(note(self.at(x, y), t, **kw))

    def fig(self, height=170):
        return geo_fig(self.p, self.o, height=height)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Алхам бүрийн үндэслэл", "A reason for every step"),
         ("Тэгшитгэл бол тэнцвэр. Хоёр талд ижил үйлдэл хийхэд тэнцвэр хэвээр үлдэнэ.", "An equation is a balance. The same operation on both sides keeps it balanced."),
         ("Тэгшитгэлийг алхам бүрээ үндэслэн бодож, шийдийн утгыг тайлбарлах.", "Solve an equation with a reason for every step and say what the solution means."),
         ("Тал бүрийг хялбарчилна, хувьсагчийг нэг талд цуглуулна, хариуг анхны тэгшитгэлд шалгана.", "Simplify each side, collect the variable on one side, and check in the original equation."))


def mobile(p, q, r, s, e):
    def f(k):
        d = Draw()
        kg = ("кг", "kg")[k]
        d.line((0, 1), (0, 0)), d.line((-4.6, 0), (4.6, 0)), d.line((-4.6, 0), (-4.6, -1.4)), d.line((-7.4, -1.4), (-1.8, -1.4))

        def hang(x, y, items):
            for t in items:
                d.line((x, y), (x, y - .5))
                w = 1.4 if len(t) < 3 else 2.4
                d.box(x - w / 2, y - 1.8, w, 1.3, t, fill=len(t) < 3)
                y -= 1.8
        hang(-7.4, -1.4, ["x"] * p + ([f"{q} {kg}"] if q else []))
        hang(-1.8, -1.4, ["x"] * r + ([f"{s} {kg}"] if s else []))
        hang(4.6, 0, ([f"{e} {kg}"] if e else []))
        y = -1.8 if e else 0
        c = d.at(4.6, y - 1.5)
        d.line((4.6, y), (4.6, y - .5))
        d.o += [circle(c, 1.0), note(c, "y")]
        return d.fig(230)
    return two(f)


@A.kind("figure", 1, [(3, 0, 1, 8, 0), (2, 3, 1, 9, 0), (4, 0, 2, 6, 5)])
def _(p, q, r, s, e):
    x = Q(s - q, p - r)
    side = p * x + q
    y = 2 * side - e
    k = lambda v: u(v, "кг", "kg")
    L, R_ = lin(p, q), lin(r, s)
    return P("Дүүжин чимэглэлийн хөндлөвч бүрийг яг дундаас нь дүүжилсэн, бүгд тэнцвэртэй байна. $x$ гэсэн хайрцгууд ижил масстай. Бөмбөлгийн масс $y$ хэдэн килограмм бэ? Хөндлөвч, утасны массыг тооцохгүй.", "Every bar of this mobile hangs from its middle, and all of them are balanced. The boxes marked $x$ have equal masses. How many kilograms is the mass $y$ of the ball? Ignore the mass of the bars and strings.",
             k(y), [(k(side - e), "halfway", ("Доод хөндлөвчийн зөвхөн нэг үзүүрийг тооцжээ. Дээд хөндлөвчийн зүүн үзүүрт хоёр үзүүр нь хамт дүүжлэгдсэн.", "That counts only one end of the lower bar. Both of its ends hang from the left end of the upper bar.")), (k(x), "halfway", ("Энэ нь нэг хайрцгийн масс.", "That is the mass of one box.")), *([(k(2 * side), "halfway", ("Баруун талд бөмбөлөгтэй хамт өөр ачаа байгааг хасаагүй байна.", "The other load on the right, next to the ball, was not subtracted."))] if e else []), (k(q + s), "arith", ("Зөвхөн тоогоор бичсэн ачаануудыг нэмжээ. Хайрцгууд бас масстай.", "This adds only the loads with a number on them. The boxes have mass too."))],
             (f"Доод хөндлөвч: ${L} = {R_}$, эндээс $x = {rat(x)}$, үзүүр бүрт ${rat(side)}$ кг байна. Дээд хөндлөвчийн зүүн үзүүрт $2 \\cdot {rat(side)} = {rat(2*side)}$ кг дүүжлэгджээ. Иймд " + (f"$y + {e} = {rat(2*side)}$, $y = {rat(y)}$." if e else f"$y = {rat(y)}$."), f"The lower bar gives ${L} = {R_}$, so $x = {rat(x)}$, and each of its ends carries ${rat(side)}$ kg. The left end of the upper bar carries $2 \\cdot {rat(side)} = {rat(2*side)}$ kg. So " + (f"$y + {e} = {rat(2*side)}$ and $y = {rat(y)}$." if e else f"$y = {rat(y)}$.")),
             ("Доод хөндлөвчөөс эхлээрэй. Түүний хоёр үзүүр дэх масс тэнцүү.", "Start with the lower bar. The masses at its two ends are equal."),
             [f"Eq({p}*{S(x)}+{q}, {r}*{S(x)}+{s})", f"Eq({S(y)}+{e}, ({p}+{r})*{S(x)}+{q}+{s})"], fig=mobile(p, q, r, s, e))


TRAIL = [
    [("3(x - 2) + 4 = 2x + 7", "3*(x-2)+4", "2*x+7"), ("3x - 6 + 4 = 2x + 7", "3*x-6+4", "2*x+7"), ("3x - 2 = 2x + 7", "3*x-2", "2*x+7"), ("x - 2 = 7", "x-2", "7"), ("x = 9", "x", "9")],
    [("5x + 2(x - 1) = 3x + 14", "5*x+2*(x-1)", "3*x+14"), ("5x + 2x - 2 = 3x + 14", "5*x+2*x-2", "3*x+14"), ("7x - 2 = 3x + 14", "7*x-2", "3*x+14"), ("4x - 2 = 14", "4*x-2", "14"), ("4x = 16", "4*x", "16"), ("x = 4", "x", "4")],
    [("\\frac{x + 1}{2} + 1 = \\frac{x + 3}{6} + 4", "(x+1)/2+1", "(x+3)/6+4"), ("3(x + 1) + 6 = x + 3 + 24", "3*(x+1)+6", "x+3+24"), ("3x + 3 + 6 = x + 3 + 24", "3*x+3+6", "x+3+24"), ("3x + 9 = x + 27", "3*x+9", "x+27"), ("2x + 9 = 27", "2*x+9", "27"), ("2x = 18", "2*x", "18"), ("x = 9", "x", "9")],
]


@A.kind("explain", 2, [0, 1, 2])
def _(i):
    L = TRAIL[i]
    e = [(sp.sympify(a), sp.sympify(b)) for _, a, b in L]
    both = [j + 2 for j in range(len(L) - 1) if sp.simplify(e[j][0] - e[j + 1][0]) != 0 or sp.simplify(e[j][1] - e[j + 1][1]) != 0]
    assert len({sp.solve(a - b, X)[0] for a, b in e}) == 1
    r, tot = len(both), len(L) - 1
    names = ", ".join(f"${j}$" for j in both)
    return P(f"Номин тэгшитгэлийг ингэж бодов.{table(['Мөр', 'Тэгшитгэл'], [[f'${j+1}$', f'${l[0]}$'] for j, l in enumerate(L)])}Зарим мөрийг бичихдээ зөвхөн тал бүрийг хялбарчилсан, заримд нь хоёр талд ижил үйлдэл хийсэн. Хэдэн мөрийг хоёр талд ижил үйлдэл хийж гаргасан бэ?", f"Nomin solved an equation like this.{table(['Line', 'Equation'], [[f'${j+1}$', f'${l[0]}$'] for j, l in enumerate(L)])}For some lines she only simplified a side; for others she did the same operation on both sides. How many lines came from the same operation on both sides?",
             n(r), [(n(tot), "arith", ("Бүх шилжилтийг тоолжээ. Хаалт нээх, төсөөтэй гишүүдийг нэгтгэх нь зөвхөн нэг талын бичлэгийг өөрчилнө.", "That counts every step. Opening brackets and joining like terms only change how a side is written.")), (n(tot + 1), "arith", ("Бүх мөрийг тоолжээ. Эхний мөр бол өгсөн тэгшитгэл.", "That counts all the lines. The first line is the given equation.")), *([(n(tot - r), "swapped", ("Зөвхөн нэг талыг хялбарчилсан мөрүүдийг тоолжээ.", "That counts the lines where a side was only simplified."))] if tot - r != r else []), (n(r - 1), "one-less", ("Нэг мөр дутуу байна. Сүүлийн мөрийг гаргахад ч хоёр талд ижил үйлдэл хийсэн.", "One line is missing. The last line also came from the same operation on both sides."))],
             (f"Хоёр талд ижил үйлдэл хийж гаргасан мөрүүд: {names}. Бусад мөрд тал бүрийн утга хэвээр, зөвхөн бичлэг нь өөрчлөгдсөн. Нийт ${r}$.", f"The lines made by the same operation on both sides are {names}. In the others the value of each side is the same and only the writing changed. There are ${r}$."),
             ("Мөр бүрд асуугаарай: тал тус бүрийн утга өөрчлөгдсөн үү, эсвэл зөвхөн бичлэг нь үү?", "Ask of each line: did the value of a side change, or only the way it is written?"),
             [f"Eq({len(both)}, {'+'.join('1' for _ in both)})"] + [f"Eq(simplify(({L[j-2][1]})-({L[j-2][2]})-({L[j-1][1]})+({L[j-1][2]})), 0)" for j in range(2, len(L) + 1) if j not in both])


OPS = {"*": "··", "+": "++", "-": "−−", "/": ":÷"}


@A.kind("figure", 2, [((("*", 3), ("-", 8)),), ((("+", 6), ("*", -2)),), ((("+", 9), ("/", 4)),)])
def _(ops):
    def run(v, o):
        for a, b in o:
            v = v * b if a == "*" else v + b if a == "+" else v - b if a == "-" else v / b
        return sp.expand(v)
    sol = lambda o: sp.solve(run(X, o) - X, X)[0]
    x, rev = sol(ops), sol(ops[::-1])
    zero = sp.solve(run(X, ops), X)[0]
    def fig(k):
        d = Draw()
        d.box(0, 0, 1.8, 1.4, "x")
        for i, (a, b) in enumerate(ops):
            d.line((1.8 + 5 * i, .7), (3.3 + 5 * i, .7), arrows=1)
            t = f"({b})".replace("-", "−") if b < 0 else str(b)
            d.box(3.3 + 5 * i, -.2, 3.5, 1.8, f"{OPS[a][k]} {t}", fill=True)
        d.line((11.8, .7), (13.3, .7), arrows=1), d.box(13.3, 0, 1.8, 1.4, "x")
        return d.fig(90)
    ex = {"*-": lambda: lin(ops[0][1], -ops[1][1]), "+*": lambda: f"{ops[1][1]}(x + {ops[0][1]})", "+/": lambda: F(f"x + {ops[0][1]}", ops[1][1])}[ops[0][0] + ops[1][0]]()
    clear = {"*-": lambda: "2x = 8", "+*": lambda: "-2x - 12 = x", "+/": lambda: "x + 9 = 4x"}[ops[0][0] + ops[1][0]]()
    return P("Тооны машин зурагт үзүүлсэн хоёр үйлдлийг дараалан хийнэ. Нэг тоо машинаар ороод өөрөө хэвээрээ гарч ирэв. Тэр $x$ тоог олоорой.", "A number machine does the two operations in the figure one after the other. One number goes in and comes out unchanged. Find that number $x$.",
             xs(x), [(xs(rev), "order", ("Хоёр үйлдлийг эсрэг дарааллаар хийжээ. Сумны дагуу яваарай.", "The two operations were done in the opposite order. Follow the arrows.")), (xs(zero), "arith", ("Энэ тоог оруулахад машинаас $0$ гарна. Гарах тоо нь орсон тоотойгоо тэнцүү байх ёстой.", "This number makes the machine give $0$. The output must equal the input.")), (xs(-x), "sign")],
             (f"Машинаас ${ex}$ гарна. Энэ нь $x$-тэй тэнцүү: ${ex} = x$. Эндээс ${clear}$, $x = {rat(x)}$.", f"The machine gives ${ex}$. This must equal $x$: ${ex} = x$. So ${clear}$ and $x = {rat(x)}$."),
             ("Гарах тоог $x$-ээр илэрхийлээд, түүнийг $x$-тэй тэнцүүлээрэй.", "Write the output in terms of $x$ and set it equal to $x$."),
             [f"Eq({run(Q(x), ops)}, {x})", f"Eq(({sp.sstr(run(X, ops))}).subs(x, {x}), {x})"], fig=two(fig))


@A.kind("reverse", 2, [(5, -7, 2, 8), (2, 9, 6, -3), (4, 10, -3, -11)])
def _(a, b, c, d):
    L, R_ = lin(a, b), lin(c, d)
    k = lambda p, q: f"${lin(p, q)}$"
    return P(f"${L} = {R_}$ тэгшитгэлийн хоёр талд нэг ижил илэрхийлэл нэмэхэд зүүн талд зөвхөн $x$-тэй гишүүн, баруун талд зөвхөн тоо үлджээ. Нэмсэн илэрхийллийг бичээрэй.", f"One and the same expression was added to both sides of ${L} = {R_}$. After that only an $x$ term was left on the left side and only a number on the right side. Write the expression that was added.",
             k(-c, -b), [(k(c, b), "sign", ("Хоёр гишүүний тэмдэг хоёулаа эсрэг. Ингэвэл юу ч арилахгүй.", "Both signs are the wrong way round. With this nothing disappears.")), (k(-c, b), "sign", ("Баруун талын $x$ арилна, харин зүүн талын тоо хоёр дахин болно.", "The $x$ term on the right goes, but the number on the left is doubled.")), (k(-a, -d), "swapped", ("Ингэвэл зүүн талд тоо, баруун талд $x$-тэй гишүүн үлдэнэ.", "That leaves the number on the left and the $x$ term on the right."))],
             (f"Баруун талын ${lin(c, 0)}$-ийг арилгахын тулд ${lin(-c, 0)}$, зүүн талын ${rat(b)}$-ийг арилгахын тулд ${rat(-b)}$ нэмнэ. Нэг мөр болно: ${lin(a - c, 0)} = {rat(d - b)}$.".replace(f"${rat(b)}$-ийг", W(b, "acc") if b > 0 else f"${rat(b)}$ гэсэн тоог"), f"To remove ${lin(c, 0)}$ on the right we add ${lin(-c, 0)}$, and to remove ${rat(b)}$ on the left we add ${rat(-b)}$. This gives ${lin(a - c, 0)} = {rat(d - b)}$ in one step."),
             ("Баруун талд ямар гишүүн, зүүн талд ямар тоо илүүдэж байна вэ? Эсрэг тоог нь нэмэхэд арилна.", "Which term is unwanted on the right, and which number on the left? Adding the opposite removes it."),
             [f"Eq(expand(({a}*x+({b}))+({-c}*x+({-b}))), {a-c}*x)", f"Eq(expand(({c}*x+({d}))+({-c}*x+({-b}))), {d-b})"])


BAD = [  # the hidden solutions; each has exactly one wrong line
    [("3*(x-2)+4", "x+8"), ("3*x-2+4", "x+8"), ("3*x+2", "x+8"), ("2*x", "6"), ("x", "3")],
    [("2*(3*x+1)", "4*x+10"), ("6*x+2", "4*x+10"), ("2*x+2", "10"), ("2*x", "12"), ("x", "6")],
    [("7-2*(x-3)", "x+1"), ("13-2*x", "x+1"), ("13", "1-x"), ("12", "-x"), ("x", "-12")],
]


@A.kind("find-the-mistake", 3, [0, 1, 2])
def _(i):
    L = [(sp.sympify(a), sp.sympify(b)) for a, b in BAD[i]]
    ans = L[-1][1]
    v = [(a.subs(X, ans), b.subs(X, ans)) for a, b in L]
    ok = [a == b for a, b in v]
    w = ok.index(True)
    assert not any(ok[:w]) and all(ok[w:]) and w > 0
    assert len({sp.solve(a - b, X)[0] for a, b in L[:w]}) == 1 and len({sp.solve(a - b, X)[0] for a, b in L[w:]}) == 1
    why = lambda j: (("$1$-р мөр бол өгсөн тэгшитгэл, тэнд алдаа байхгүй.", "Line $1$ is the given equation, so the mistake is not there.") if j == 0 else
                     ("Энэ мөрд хоёр тал тэнцэхгүй, өмнөх мөртэй адил. Алдаа үүнээс хойш гарсан.", "In this line the sides still differ, as in the line before. The mistake comes later.") if j < w else
                     ("Хоёр тал үүнээс дээрх мөрд аль хэдийн тэнцсэн. Алдаа түүнээс өмнө гарсан.", "The sides were already equal in a line above this one. The mistake came earlier."))
    order = [j for j in (0, w - 1, w + 1, w + 2, 4, 1) if j != w and j < 5]
    return P(f"Дорж тэгшитгэлийг ${5}$ мөр бичиж бодсон бөгөөд яг нэг мөрд алдаа гаргажээ. Тэр олсон хариугаа мөр бүрийн хоёр талд орлуулж үзэв.{table(['Мөр', 'Зүүн тал', 'Баруун тал'], [[f'${j+1}$', n(a), n(b)] for j, (a, b) in enumerate(v)])}Алдаатай мөрийн дугаарыг бичээрэй.", f"Dorj solved an equation in ${5}$ lines and made a mistake in exactly one of them. Then he put the answer he had found into both sides of every line.{table(['Line', 'Left side', 'Right side'], [[f'${j+1}$', n(a), n(b)] for j, (a, b) in enumerate(v)])}Write the number of the line with the mistake.",
             n(w + 1), [(n(j + 1), "wrong-line", why(j)) for j in order],
             (f"Зөв алхам шийдийг өөрчлөхгүй. Хоёр тал ${w}$-р мөрд тэнцэхгүй, харин ${w+1}$-р мөрөөс эхлэн тэнцэж байна. Иймд ${w+1}$-р мөрийг бичихэд шийд өөрчлөгдсөн буюу алдаа тэнд гарчээ.", f"A correct step does not change the solution. In line ${w}$ the sides are different, and from line ${w+1}$ on they are equal. So the solution changed when line ${w+1}$ was written, and the mistake is there."),
             ("Зөв алхмын өмнө ба дараа нэг ижил тоо шийд болдог.", "Before and after a correct step the same number is the solution."),
             [f"Ne({v[w-1][0]}, {v[w-1][1]})", f"Eq({v[w][0]}, {v[w][1]})"])


@A.kind("multi-step", 2, [(5, -8, 2, 7, 1, 3), (7, -10, 4, 8, 2, -4), (4, 3, 1, -9, 3, 2)])
def _(a, b, c, d, p, q):
    x0 = Q(d - b, a - c)
    y0 = (x0 - q) / p
    e = lin(p, q, "y")
    side = lambda m, t: f"{m}({e}) {sg(t)}" if m != 1 else f"{e} {sg(t)}"
    old, new = f"{lin(a, b)} = {lin(c, d)}", f"{side(a, b)} = {side(c, d)}"
    v = lambda t: f"$y = {rat(t)}$"
    bad = (x0 + q) / p
    third = (v(bad), "sign", (f"${e} = {rat(x0)}$ тэгшитгэлд ${rat(q)}$ тоог буруу тэмдгээр зөөжээ.", f"In ${e} = {rat(x0)}$ the number ${rat(q)}$ was moved with the wrong sign.")) if bad != p * x0 + q else (v(-y0), "sign")
    return P(f"${old}$ тэгшитгэлийн шийд нь $x = {rat(x0)}$. Энэ тэгшитгэлийн $x$ бүрийн оронд ${e}$ илэрхийллийг тавихад ${new}$ болов. Шинэ тэгшитгэлийн шийд $y$-ийг олоорой.", f"The solution of ${old}$ is $x = {rat(x0)}$. Every $x$ in this equation was replaced by ${e}$, which gave ${new}$. Find the solution $y$ of the new equation.",
             v(y0), [(v(x0), "halfway", (f"Энэ нь анхны тэгшитгэлийн шийд. Шинэ тэгшитгэлд $x$-ийн оронд ${e}$ байгаа.", f"That is the solution of the original equation. In the new one ${e}$ stands in place of $x$.")), (v(p * x0 + q), "reversed", (f"${rat(x0)}$ тоог $y$-ийн оронд тавьжээ. ${rat(x0)}$ бол $y$-ийн биш, ${e}$-ийн утга.", f"This puts ${rat(x0)}$ in place of $y$. But ${rat(x0)}$ is the value of ${e}$, not of $y$.")), third],
             (f"Шинэ тэгшитгэлд ${e}$ нь анхны $x$-ийн байранд байна. Анхны тэгшитгэл зөвхөн $x = {rat(x0)}$ үед биелдэг тул ${e} = {rat(x0)}$. Эндээс $y = {rat(y0)}$.", f"In the new equation ${e}$ stands where $x$ stood. The original equation is true only for $x = {rat(x0)}$, so ${e} = {rat(x0)}$. This gives $y = {rat(y0)}$."),
             (f"Шинэ тэгшитгэлийг эхнээс нь бодох шаардлагагүй. ${e}$ ямар тоо байх ёстой вэ?", f"There is no need to solve the new equation from the start. What number must ${e}$ be?"),
             [f"Eq({a}*({S(x0)})+({b}), {c}*({S(x0)})+({d}))", f"Eq({a}*({p}*({S(y0)})+({q}))+({b}), {c}*({p}*({S(y0)})+({q}))+({d}))"])


@A.kind("reverse", 3, [(2, 1, 9, 5), (3, 4, -2, -6), (5, -3, 12, -2)])
def _(a, b, c, r):
    x = Q(c - b, a)
    f = f"x {sg(-r)}" if r else "x"
    br = f"({f})" if r else "x"
    L = f"({lin(a, b)}){br} = {rat(c)}{br}"
    return P(f"${lin(a, b)} = {rat(c)}$ тэгшитгэлийн хоёр талыг ${f}$ илэрхийллээр үржүүлэхэд ${L}$ болов. Шинэ тэгшитгэлийг хангадаг боловч анхны тэгшитгэлийг хангадаггүй тоог олоорой.", f"Both sides of ${lin(a, b)} = {rat(c)}$ were multiplied by ${f}$, which gave ${L}$. Find the number that satisfies the new equation but not the original one.",
             n(r), [(n(x), "swapped", ("Энэ тоо анхны тэгшитгэлийг бас хангана.", "This number satisfies the original equation too.")), (n(r + 1), "arith", (f"Энэ тоонд ${f}$ нь $1$ тул шинэ тэгшитгэл анхныхтайгаа адил, өөрөөр хэлбэл биелэхгүй.", f"Here ${f}$ is $1$, so the new equation says the same as the original one, and it is false.")), *([(n(-r), "sign", (f"Энэ тоонд ${f}$ тэг болохгүй.", f"At this number ${f}$ is not zero."))] if r else []), (n(c), "arith", ("Энэ бол баруун талын тоо. Түүнийг $x$-ийн оронд тавьж шалгаарай.", "That is the number on the right side. Put it in place of $x$ and check."))],
             (f"$x = {rat(r)}$ үед ${f}$ нь $0$ тул шинэ тэгшитгэл $0 = 0$ болж биелнэ. Харин анхны тэгшитгэлийн шийд нь $x = {rat(x)}$. Тиймээс хувьсагчтай илэрхийллээр үржүүлэхэд илүү шийд орж ирж болно.", f"At $x = {rat(r)}$ the expression ${f}$ is $0$, so the new equation becomes $0 = 0$, which is true. The original equation has the solution $x = {rat(x)}$. So multiplying by an expression with the variable can bring in an extra solution."),
             ("Дурын тоог $0$-ээр үржүүлбэл $0$ гарна. Хоёр талыг үржүүлсэн илэрхийлэл хэзээ $0$ болох вэ?", "Zero times any number is zero. When is the multiplier equal to $0$?"),
             [f"Eq(({a}*({r})+({b}))*0, ({c})*0)", f"Eq({r}-({r}), 0)", f"Ne({a}*({r})+({b}), {c})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Зурагт нуугдсан тэгшитгэл", "Equations hidden in drawings"),
         ("Зургаас тэнцүү хоёр хэмжээ олоод, хоёуланг нь $x$-ээр бичнэ.", "Find two quantities in the drawing that are equal and write both of them with $x$."),
         ("Периметр, талбай, өнцөг, ирмэгээс тэгшитгэл гаргаж бодох.", "Make and solve equations from perimeters, areas, angles and edges."),
         ("Нэг хэмжээг хоёр аргаар илэрхийлж тэнцүүлнэ. Эцэст нь асуусан зүйлийг олно.", "Write one quantity in two ways and set them equal. Then find what is asked."))


@B.kind("figure", 1, [(11, 3), (15, 5), (17, 3)])
def _(s, h):
    x = Q(s - h, 2)
    y = x + h
    a, b, H = float(x), float(y), s
    d = Draw()
    d.box(0, 0, b, a, fill=True), d.box(b, 0, a, b, fill=True), d.box(a, b, b, a, fill=True), d.box(0, a, a, b, fill=True)
    d.text(s / 2, s / 2, h)
    k0, k1 = d.at(-.9, 0), d.at(-.9, s)
    d.o.append(seg(k0, k1, f"{s}"))
    d.line((-1.3, 0), (-.5, 0)), d.line((-1.3, s), (-.5, s))
    k = lambda v: u(v, "см²", "cm²")
    return P("Ижил дөрвөн тэгш өнцөгтийг голд нь квадрат нүх үлдэхээр байрлуулж том квадрат бүтээв. Том квадратын тал ба нүхний талын уртыг зурагт см-ээр өгчээ. Нэг тэгш өнцөгтийн талбайг олоорой.", "Four equal rectangles are placed around a square hole and form a large square. The figure gives the side of the large square and the side of the hole in cm. Find the area of one rectangle.",
             k(x * y), [(k(4 * x * y), "halfway", ("Энэ нь дөрвөн тэгш өнцөгтийн нийт талбай.", "That is the area of all four rectangles.")), (k(x * x), "arith", ("Урт ба өргөнийг тэнцүү гэж үзжээ. Урт нь өргөнөөсөө нүхний талаар их.", "This takes the length equal to the width. The length is greater by the side of the hole.")), (k(x * (s)), "arith", ("Тэгш өнцөгтийн урт том квадратын талаас бага.", "A rectangle is shorter than the side of the large square."))],
             (f"Өргөнийг $x$ гэвэл урт нь $x + {h}$. Том квадратын тал: $x + (x + {h}) = {s}$, эндээс $x = {x}$. Талбай ${x} \\cdot {y} = {x*y}$ см². Шалгалт: $4 \\cdot {x*y} + {h}^2 = {s*s} = {s}^2$.", f"Let the width be $x$; then the length is $x + {h}$. The side of the large square is $x + (x + {h}) = {s}$, so $x = {x}$. The area is ${x} \\cdot {y} = {x*y}$ cm². Check: $4 \\cdot {x*y} + {h}^2 = {s*s} = {s}^2$."),
             ("Том квадратын нэг тал нэг тэгш өнцөгтийн урт ба нөгөөгийн өргөнөөс тогтоно.", "One side of the large square is made of the length of one rectangle and the width of another."),
             [f"Eq({x}+{x}+{h}, {s})", f"Eq(4*{x*y}+{h}**2, {s}**2)"], fig=d.fig(190))


def pie(sectors):
    d = Draw()
    c = d.at(0, 0)
    d.o.append(circle(c, 5))
    a = 90.0
    for name, lab, deg in sectors:
        d.line((0, 0), (5 * math.cos(math.radians(a)), 5 * math.sin(math.radians(a))))
        m = math.radians(a - deg / 2)
        r = 3.3
        d.text(r * math.cos(m), r * math.sin(m) + .45, name), d.text(r * math.cos(m), r * math.sin(m) - .5, lab)
        a -= deg
    assert abs(a + 270) < 1e-9
    return d.fig(230)


@B.kind("figure", 2, [(((1, 0), (2, 10), (3, -10)), 120, 36, 2), (((1, 0), (2, 0), (4, 0)), 150, 24, 2), (((1, 0), (1, 30), (2, -10)), 140, 72, 1)])
def _(e, fix, N, ask):
    p, q = sum(a for a, _ in e), sum(b for _, b in e)
    x = Q(360 - fix - q, p)
    v = [a * x + b for a, b in e] + [fix]
    assert all(t > 0 and Q(t * N, 360).q == 1 for t in v) and sum(v) == 360
    ans = Q(v[ask] * N, 360)
    lab = [lin(a, b).replace("-", "−") for a, b in e]
    lab = [f"({t})°" if " " in t else f"{t}°" for t in lab] + [f"{fix}°"]
    L = "ABCD"
    k = lambda t: u(t, "сурагч", "pupils")
    o = min(j for j in range(3) if j != ask)
    return P(f"${N}$ сурагчаас дуртай спортыг нь асууж, хариуг дугуй диаграммаар үзүүлэв. $A$, $B$, $C$, $D$ нь дөрвөн төрлийн спорт, өнцгүүдийг градусаар бичжээ. Хэдэн сурагч ${L[ask]}$-г нэрлэсэн бэ?", f"${N}$ pupils were asked for their favourite sport, and the pie chart shows the answers. $A$, $B$, $C$, $D$ stand for four sports, and the angles are in degrees. How many pupils named ${L[ask]}$?",
             k(ans), [(k(v[ask]), "halfway", ("Энэ нь секторын өнцөг. Сурагчийн тоо биш.", "That is the angle of the sector, not the number of pupils.")), (k(Q(v[o] * N, 360)), "wrong-sector", (f"Энэ нь ${L[o]}$ секторын сурагчид.", f"Those are the pupils of sector ${L[o]}$.")), (k(Q(N, 4)), "arith", ("Секторууд тэнцүү биш. Эхлээд өнцгийг нь олоорой.", "The sectors are not equal. Find the angle first."))],
             (f"Өнцгүүдийн нийлбэр $360^\\circ$: ${lin(p, q + fix)} = 360$, эндээс $x = {x}$. ${L[ask]}$-гийн өнцөг ${v[ask]}^\\circ$, сурагчийн тоо $\\frac{{{v[ask]}}}{{360}} \\cdot {N} = {ans}$.", f"The angles add up to $360^\\circ$: ${lin(p, q + fix)} = 360$, so $x = {x}$. The angle of ${L[ask]}$ is ${v[ask]}^\\circ$, and the number of pupils is $\\frac{{{v[ask]}}}{{360}} \\cdot {N} = {ans}$."),
             ("Бүтэн дугуйн өнцөг хэдэн градус вэ?", "How many degrees are there in a whole turn?"),
             [f"Eq({p}*{x}+({q})+{fix}, 360)", f"Eq({N}*{v[ask]}, 360*{ans})"], fig=pie([(L[j], lab[j], float(v[j])) for j in range(4)]))


@B.kind("figure", 2, [(((1, 0), (1, 4), (2, 0)), 8), (((1, 0), (1, 3), (1, 6)), 9), (((1, 0), (2, 0), (3, 0)), 6)])
def _(e, c):
    p, q = sum(a for a, _ in e), sum(b for _, b in e)
    x = Q(3 * c - q, p)
    v = [a * x + b for a, b in e]
    vol = v[0] * v[1] * v[2]
    lab = [lin(a, b) for a, b in e]
    k = lambda t: u(t, "см³", "cm³")
    m = max(map(float, v))
    return P(f"${c}$ см ирмэгтэй кубын бүх ирмэгийг утсаар хийжээ. Энэ утсыг бүтнээр нь ашиглан зурагт үзүүлсэн тэгш өнцөгт параллелепипедийн бүх ирмэгийг хийв. Хэмжээсийг см-ээр өгсөн. Параллелепипедийн эзлэхүүнийг олоорой.", f"All the edges of a cube with side ${c}$ cm are made of wire. The same wire, with nothing left over, is used to make all the edges of the rectangular box in the figure. Its measures are in cm. Find the volume of the box.",
             k(vol), [(k(c**3), "arith", ("Энэ нь кубын эзлэхүүн. Ирмэгүүдийн нийт урт тэнцүү ч эзлэхүүн нь тэнцүү биш.", "That is the volume of the cube. The edges have the same total length, but the volumes differ.")), (k(x), "halfway", ("Энэ нь $x$ буюу нэг ирмэгийн урт.", "That is $x$, the length of one edge.")), (k(12 * c), "halfway", ("Энэ нь утасны нийт урт, сантиметрээр.", "That is the total length of the wire, in centimetres."))],
             (f"Кубын утас $12 \\cdot {c} = {12*c}$ см. Параллелепипед урт, өргөн, өндөр тус бүрээс $4$ ирмэгтэй: $4({lin(p, q)}) = {12*c}$, эндээс $x = {x}$. Ирмэгүүд ${v[0]}$, ${v[1]}$, ${v[2]}$ см, эзлэхүүн ${v[0]} \\cdot {v[1]} \\cdot {v[2]} = {vol}$ см³.", f"The cube uses $12 \\cdot {c} = {12*c}$ cm of wire. The box has $4$ edges of each length: $4({lin(p, q)}) = {12*c}$, so $x = {x}$. The edges are ${v[0]}$, ${v[1]}$, ${v[2]}$ cm, and the volume is ${v[0]} \\cdot {v[1]} \\cdot {v[2]} = {vol}$ cm³."),
             ("Ижил урттай ирмэг хэд хэд байгааг тоолоорой.", "Count how many edges there are of each length."),
             [f"Eq(4*({p}*{x}+{q}), 12*{c})", f"Eq({v[0]}*{v[1]}*{v[2]}, {vol})"], fig=box_fig(float(v[1]), float(v[0]), float(v[2]), (lab[1], lab[0], lab[2]), height=190))


@B.kind("figure", 2, [((0, 14), (2, 0), (1, 9), (0, 19)), ((1, 0), (0, 20), (2, -10), (0, 28)), ((3, 0), (0, 22), (2, 6), (0, 16))])
def _(tl, tr, bl, br):
    val = lambda t, x: t[0] * x + t[1]
    sol = lambda f: sp.solve(f, X)
    x = sol(val(tl, X) + val(br, X) - val(tr, X) - val(bl, X))[0]
    a1 = sol(val(tl, X) + val(tr, X) - val(bl, X) - val(br, X))
    a2 = sol(val(tl, X) + val(bl, X) - val(tr, X) - val(br, X))
    P1, P2, P3, P4 = (Q(val(t, x)) / 2 for t in (tl, tr, bl, br))
    lo, hi = max(0, P1 - P2, P1 - P3 + 0), P1  # a + c = P1, b + c = P2, a + d = P3
    c = next(c for c in (Q(j, 2) for j in range(2, 200)) if all(t > Q(3, 2) for t in (P1 - c, c, P2 - c, P3 - P1 + c)) and (P2 - c) + (P3 - P1 + c) == P4)
    a, b, h = P1 - c, P2 - c, P3 - P1 + c
    lab = [lin(*t).replace("-", "−") for t in (tl, tr, bl, br)]
    d = Draw()
    A_, B_, C_, D_ = map(float, (a, b, c, h))
    z = 9 / (A_ + B_)
    A_, B_, C_, D_ = A_ * z, B_ * z, C_ * z, D_ * z
    d.box(0, D_, A_, C_, lab[0]), d.box(A_, D_, B_, C_, lab[1]), d.box(0, 0, A_, D_, lab[2]), d.box(A_, 0, B_, D_, lab[3])
    exp = next(val(t, x) for t in (bl, tl, tr) if t[0])
    s1 = lin(tl[0] + br[0], tl[1] + br[1])
    s2 = lin(tr[0] + bl[0], tr[1] + bl[1])
    return P("Тэгш өнцөгтийг талуудтай нь параллель хоёр хэрчмээр дөрвөн тэгш өнцөгт болгон хуваажээ. Хэсэг бүрийн дотор түүний периметрийг см-ээр бичжээ. $x$-ийг олоорой.", "A rectangle is cut into four rectangles by two segments parallel to its sides. The perimeter of each part, in cm, is written inside it. Find $x$.",
             xs(x), [*[(xs(t), "wrong-pair", ("Зэргэлдээ хоёр хэсгийг нэмж тэнцүүлжээ. Ижил урттай талууд диагоналийн дагуух хэсгүүдэд давтагдана.", "This pairs neighbouring parts. The same lengths come back in parts that lie diagonally.")) for t in (a1 + a2)], (xs(exp), "halfway", ("Энэ нь нэг хэсгийн периметр. $x$-ийг асуусан.", "That is the perimeter of one part. The question asks for $x$.")), (xs(2 * x), "arith"), (xs(x + 1), "arith")],
             (f"Диагоналийн дагуух хоёр хэсгийн периметрийн нийлбэр бүтэн тэгш өнцөгтийн периметртэй тэнцүү. Нөгөө хоёр хэсгийнх ч мөн адил. Иймд ${s1} = {s2}$, $x = {rat(x)}$.", f"The perimeters of two parts that lie diagonally add up to the perimeter of the whole rectangle. The same is true for the other two parts. So ${s1} = {s2}$ and $x = {rat(x)}$."),
             ("Диагоналийн дагуу орших хоёр хэсгийн периметрийг нэмбэл юу гарах вэ?", "What do you get if you add the perimeters of two parts that lie diagonally?"),
             [f"Eq(2*({a}+{c}), {val(tl, x)})", f"Eq(2*({b}+{c}), {val(tr, x)})", f"Eq(2*({S(a)}+{S(h)}), {val(bl, x)})", f"Eq(2*({S(b)}+{S(h)}), {val(br, x)})"], fig=d.fig(180))


@B.kind("figure", 3, [(10, 6, 4), (9, 5, 5), (15, 8, 4)])
def _(w, h, k):
    x = Q(2 * w, k + 1)
    assert 0 < x < w
    pts = {"A": (0, 0), "B": (w, 0), "C": (w, h), "D": (0, h), "P": (x, h), "m": (0, h * .5)}
    fig = geo_fig(pts, [polygon("A", "P", "D", fill=True), seg("A", "B", w), seg("B", "C"), seg("P", "C"), seg("D", "P", "x"), seg("D", "A"), seg("A", "P")], show="ABCDP", height=180)
    c = lambda v: u(v, "см", "cm") if Q(v).q in (1, 2, 4, 5, 10) else (f"{n(v)} см", f"{n(v)} cm")
    return P(f"$ABCD$ тэгш өнцөгтөд $AB = {w}$ см. $AP$ хэрчим түүнийг гурвалжин ба трапец болгон хуваана. Трапецын талбай гурвалжны талбайгаас ${k}$ дахин их. $DP = x$ уртыг олоорой.", f"In the rectangle $ABCD$, $AB = {w}$ cm. The segment $AP$ cuts it into a triangle and a trapezoid. The area of the trapezoid is ${k}$ times the area of the triangle. Find the length $DP = x$.",
             c(x), [(c(Q(2 * w, k)), "arith", (f"Бүх тэгш өнцөгтийг гурвалжнаас ${k}$ дахин их гэж үзжээ. ${k}$ дахин их нь зөвхөн трапец.", f"This makes the whole rectangle ${k}$ times the triangle. It is only the trapezoid that is ${k}$ times as large.")), (c(Q(w, k + 1)), "arith", ("Гурвалжны талбайн $\\frac{1}{2}$-ийг мартжээ.", "The $\\frac{1}{2}$ in the area of the triangle is forgotten.")), (c(w - x), "halfway", ("Энэ нь $PC$ хэрчмийн урт.", "That is the length of $PC$."))],
             (f"Өндрийг $h$ гэе. Гурвалжны талбай $\\frac{{xh}}{{2}}$, бүх тэгш өнцөгтийнх ${w}h$. Трапец гурвалжнаас ${k}$ дахин их тул бүх талбай гурвалжнаас ${k+1}$ дахин их: ${w}h = {k+1} \\cdot \\frac{{xh}}{{2}}$. $h$-д хуваавал ${w} = \\frac{{{k+1}x}}{{2}}$, $x = {rat(x)}$.", f"Let the height be $h$. The triangle has area $\\frac{{xh}}{{2}}$ and the whole rectangle ${w}h$. The trapezoid is ${k}$ times the triangle, so the whole is ${k+1}$ times the triangle: ${w}h = {k+1} \\cdot \\frac{{xh}}{{2}}$. Dividing by $h$ gives ${w} = \\frac{{{k+1}x}}{{2}}$ and $x = {rat(x)}$."),
             ("Тэгш өнцөгтийн өндрийг $h$ гэж тэмдэглээрэй. Бодож байхад тэр алга болно.", "Call the height of the rectangle $h$. It will disappear as you solve."),
             [f"Eq(({w}+{w}-{S(x)})*{h}/2, {k}*{S(x)}*{h}/2)"], fig=fig)


SQ = [(0, 0, 7), (7, 0, 6), (7, 6, 1), (8, 6, 5), (0, 7, 4), (4, 7, 4)]


@B.kind("figure", 3, [(3, "per"), (2, "area"), (5, "side")])
def _(s, ask):
    d = Draw()
    for a, b, c in SQ:
        d.box(a, 11 - b - c, c, c, {1: s, 4: "x"}.get(c), fill=c == 1)
    assert sum(c * c for _, _, c in SQ) == 13 * 11
    x = 4 * s
    w, h = 13 * s, 11 * s
    val = {"per": (2 * (w + h), "см", "cm"), "area": (w * h, "см²", "cm²"), "side": (7 * s, "см", "cm")}[ask]
    k = lambda v: u(v, val[1], val[2])
    q = {"per": ("Том тэгш өнцөгтийн периметрийг", "the perimeter of the large rectangle"), "area": ("Том тэгш өнцөгтийн талбайг", "the area of the large rectangle"), "side": ("Хамгийн том квадратын талын уртыг", "the side of the largest square")}[ask]
    wr = {"per": [(k(w + h), "halfway", ("Энэ нь урт ба өргөний нийлбэр. Периметр түүнээс хоёр дахин их.", "That is length plus width. The perimeter is twice as much.")), (k(x), "halfway", ("Энэ нь $x$.", "That is $x$.")), (k(2 * w), "arith", ("Зөвхөн урт хоёр талыг нэмжээ.", "This adds only the two long sides."))],
          "area": [(k(2 * (w + h)), "arith", ("Энэ нь периметрийн тоо.", "That is the number for the perimeter.")), (k(x * x), "halfway", ("Энэ нь $x$ талтай нэг квадратын талбай.", "That is the area of one square with side $x$.")), (k((7 * s) ** 2 + (6 * s) ** 2), "arith", ("Зөвхөн дээд хоёр квадратын талбайг нэмжээ.", "This adds only the two squares at the top."))],
          "side": [(k(x), "halfway", ("Энэ нь $x$ буюу тэнцүү хоёр квадратын тал.", "That is $x$, the side of the two equal squares.")), (k(6 * s), "arith", ("Энэ нь дээд талын баруун квадратын тал.", "That is the side of the upper right square.")), (k(5 * s), "arith", ("Энэ нь доод талын баруун квадратын тал.", "That is the side of the lower right square."))]}[ask]
    end = {"per": (f"Урт ${w}$, өргөн ${h}$ см, периметр ${2*(w+h)}$ см.", f"The length is ${w}$ and the width ${h}$ cm, so the perimeter is ${2*(w+h)}$ cm."), "area": (f"Урт ${w}$, өргөн ${h}$ см, талбай ${w*h}$ см².", f"The length is ${w}$ and the width ${h}$ cm, so the area is ${w*h}$ cm²."), "side": (f"Хамгийн том квадратын тал $x + {3*s} = {7*s}$ см.", f"The side of the largest square is $x + {3*s} = {7*s}$ cm.")}[ask]
    return P(f"Том тэгш өнцөгтийг зургаан квадратад хуваажээ. Будсан хамгийн жижиг квадратын тал ${s}$ см, хоёр квадратын тал $x$ см. {q[0]} олоорой.", f"A large rectangle is cut into six squares. The smallest one, shaded, has side ${s}$ cm, and two of the squares have side $x$ cm. Find {q[1]}.",
             k(val[0]), wr,
             (f"Доод баруун квадратын тал $x + {s}$, дээд баруунх нь $x + {2*s}$, дээд зүүнх нь $x + {3*s}$. Доод ба дээд талын урт тэнцүү: $3x + {s} = 2x + {5*s}$, эндээс $x = {x}$. {end[0]}", f"The lower right square has side $x + {s}$, the upper right one $x + {2*s}$ and the upper left one $x + {3*s}$. The lower and the upper side are equally long: $3x + {s} = 2x + {5*s}$, so $x = {x}$. {end[1]}"),
             ("Будсан квадратын хажуугийн квадратуудын талыг $x$-ээр илэрхийлээрэй. Дараа нь том тэгш өнцөгтийн доод ба дээд талыг тэнцүүлээрэй.", "Write the sides of the squares next to the shaded one in terms of $x$. Then set the lower and upper sides of the large rectangle equal."),
             [f"Eq(3*{x}+{s}, ({x}+{2*s})+({x}+{3*s}))", f"Eq({x}+({x}+{3*s}), ({x}+{s})+({x}+{2*s}))", f"Eq({w}*{h}, 2*{x}**2+{s}**2+({x}+{s})**2+({x}+{2*s})**2+({x}+{3*s})**2)"], fig=d.fig(210))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: зөвхөн нэг алхам", "Drill: one step only"),
         ("Бүтэн бодох шаардлагагүй. Асуусан алхмыг л бичнэ.", "Do not solve everything. Write only the step that is asked for."),
         ("Ерөнхий хуваарь, тэмдэг эргэх мөч, захын утга гэсэн алддаг алхмуудыг тусад нь давтах.", "Practise the steps that usually fail: the common denominator, the moment of the flip, the end point."),
         ("Сөрөг тоогоор үржүүлэх, хуваахад л тэмдэг эргэнэ. Нэмэх, хасахад хэзээ ч эргэхгүй.", "The sign flips only when you multiply or divide by a negative number, never when you add or subtract."))


@C.kind("reverse", 1, [(15, 5, 3, "2x - 1", "x + 4"), (24, 8, 3, "x - 2", "3x + 1"), (36, 9, 4, "x + 5", "3x - 1")])
def _(N, p, q, a, b):
    pr = lambda i, j: f"$({i},\\ {j})$"
    return P(f"${F(a, chr(92)+'square')} = {F(b, chr(92)+'square')}$ тэгшитгэлийн хоёр талыг ${N}$-ээр үржүүлэхэд ${N//p}({a}) = {N//q}({b})$ болов. Арчигдсан хуваариудыг (зүүн, баруун) хосоор бичээрэй.".replace(f"${N}$-ээр", W(N, "ins")), f"Both sides of ${F(a, chr(92)+'square')} = {F(b, chr(92)+'square')}$ were multiplied by ${N}$, which gave ${N//p}({a}) = {N//q}({b})$. Write the two missing denominators as the pair (left, right).",
             pr(p, q), [(pr(q, p), "swapped", (f"Хаалтын өмнөх тоо нь хуваарь биш. Тэр бол ${N}$ тоог хуваарьт хуваасан ногдвор.", f"The number in front of a bracket is not the denominator. It is ${N}$ divided by the denominator.") if N // p == q else ("Хоёр хуваарийн байрыг сольжээ.", "The two denominators are swapped.")), (pr(N, N), "arith", ("Тэгвэл үржүүлсний дараа хаалтын өмнө $1$ үлдэх байсан.", "Then the number in front of each bracket would be $1$ after multiplying.")), (pr(N - N // p, N - N // q), "arith", ("Хасах биш, хуваах хэрэгтэй.", "Divide here, do not subtract.")), (pr(p * 2, q * 2), "arith")],
             (f"Зүүн талд $\\frac{{{N}}}{{p}} = {N//p}$ тул $p = {p}$. Баруун талд $\\frac{{{N}}}{{q}} = {N//q}$ тул $q = {q}$.", f"On the left $\\frac{{{N}}}{{p}} = {N//p}$, so $p = {p}$. On the right $\\frac{{{N}}}{{q}} = {N//q}$, so $q = {q}$."),
             (f"${N}$ тоог хуваарьт хуваахад хаалтын өмнөх тоо гарна.", f"Dividing ${N}$ by the denominator gives the number in front of the bracket."),
             [f"Eq(Rational({N}, {p}), {N//p})", f"Eq(Rational({N}, {q}), {N//q})"])


@C.kind("reverse", 2, [(8, 24), (12, 36), (6, 60)])
def _(a, N):
    ks = [k for k in range(1, N + 1) if math.lcm(a, k) == N]
    r, dv = len(ks), len(sp.divisors(N))
    return P(f"$\\frac{{x}}{{{a}}} + 1 = \\frac{{x + 1}}{{k}}$ тэгшитгэлийн бутархайг арилгахын тулд хоёр талыг үржүүлэх хамгийн бага натурал тоо нь ${N}$. $k$ натурал тоо хэдэн янзын утга авч болох вэ?", f"The smallest positive integer by which both sides of $\\frac{{x}}{{{a}}} + 1 = \\frac{{x + 1}}{{k}}$ can be multiplied to remove the fractions is ${N}$. How many different values can the positive integer $k$ have?",
             n(r), [(n(dv), "arith", (f"Энэ нь ${N}$ тооны бүх хуваагчийн тоо. Зарим хуваагчийн хувьд ${N}$-ээс бага тоогоор үржүүлэхэд хангалттай.".replace(f"${N}$-ээс", W(N, "abl")), f"That is how many divisors ${N}$ has. For some of them a number smaller than ${N}$ is enough.")), (n(1), "arith", (f"Зөвхөн $k = {N}$ биш, өөр утга ч бий.", f"It is not only $k = {N}$. There are other values.")), (n(r + 1), "one-more", ("Нэг утга илүү байна. $k$ бүрд хамгийн бага ерөнхий хуваарийг олоорой.", "One value too many. Find the least common denominator for each $k$.")), (n(r - 1), "one-less", ("Нэг утга дутуу байна. Хуваагч бүрийг шалгаарай.", "One value is missing. Try every divisor."))],
             (f"${a}$ ба $k$-ийн хамгийн бага ерөнхий хуваарь ${N}$ байх ёстой. $k$ нь ${N}$ тооны хуваагч. Шалгавал $k = {', '.join(map(str, ks))}$ тохирно. Нийт ${r}$.", f"The least common denominator of ${a}$ and $k$ must be ${N}$, so $k$ is a divisor of ${N}$. Checking them gives $k = {', '.join(map(str, ks))}$. There are ${r}$."),
             (f"$k$ нь ${N}$ тооны хуваагч байх ёстой. Хуваагчдыг нэг нэгээр нь шалгаарай.", f"$k$ must be a divisor of ${N}$. Check the divisors one by one."),
             [f"Eq(lcm({a}, {k}), {N})" for k in ks] + [f"Ne(lcm({a}, {k}), {N})" for k in sp.divisors(N) if k not in ks])


FL = {"<": ">", ">": "<"}


@C.kind("multi-step", 1, [("<", ("+", -2), ("*", -4), ("/", -5), ("-", -5), ("/", 6)), (">", ("*", -1), ("/", 3), ("-", -4), ("/", -3), ("*", 2)), (">", ("-", -5), ("/", -4), ("*", -4), ("+", 2), ("*", 4))])
def _(s0, *ops):
    a, b = (Q(1), Q(3)) if s0 == "<" else (Q(3), Q(1))
    seq = []
    for o, v in ops:
        a, b = [t * v if o == "*" else t / v if o == "/" else t + v if o == "+" else t - v for t in (a, b)]
        seq.append("<" if a < b else ">")
    r = seq.count(">")
    f = sum(o in "*/" and v < 0 for o, v in ops)

    def track(flip):
        t, c = s0, 0
        for o, v in ops:
            t = FL[t] if flip(o, v) else t
            c += t == ">"
        return c
    assert track(lambda o, v: o in "*/" and v < 0) == r
    neg = track(lambda o, v: v < 0)
    mn = {"*": lambda v: f"${v}$ тоогоор үржүүлэх", "/": lambda v: f"${v}$ тоонд хуваах", "+": lambda v: f"${v}$ тоог нэмэх", "-": lambda v: f"${v}$ тоог хасах"}
    en = {"*": lambda v: f"multiply by ${v}$", "/": lambda v: f"divide by ${v}$", "+": lambda v: f"add ${v}$", "-": lambda v: f"subtract ${v}$"}
    W_ = ",\\ ".join(seq)
    return P(f"$a {s0} b$ тэнцэтгэл бишийн хоёр талд дараах таван үйлдлийг дараалан хийв.{table(['Алхам', 'Хоёр талд хийсэн үйлдэл'], [[f'${i+1}$', mn[o](v)] for i, (o, v) in enumerate(ops)])}Алхам бүрийн дараа хоёр талын хооронд байх тэмдгийг бичвэл $>$ тэмдэг хэдэн удаа гарах вэ?", f"The five operations in the table were done one after the other on both sides of $a {s0} b$.{table(['Step', 'Done on both sides'], [[f'${i+1}$', en[o](v)] for i, (o, v) in enumerate(ops)])}Write the sign that stands between the two sides after each step. How many times is it $>$?",
             n(r), [(n(neg), "flip-count", ("Сөрөг тоо нэмэх, хасахад тэмдэг эргэхгүй.", "Adding or subtracting a negative number does not flip the sign.")), (n(5 - r), "swapped", ("Энэ нь $<$ тэмдэг гарсан тоо.", "That is how many times the sign is $<$.")), (n(f), "halfway", ("Энэ нь тэмдэг хэдэн удаа эргэснийг заана.", "That is how many times the sign flips.")), (n(5 if s0 == ">" else 0), "flip-count", ("Сөрөг тоогоор үржүүлэх, хуваахад тэмдэг эргэнэ.", "Multiplying or dividing by a negative number flips the sign."))],
             (f"Тэмдэг зөвхөн сөрөг тоогоор үржүүлэх, хуваахад эргэнэ. Алхмуудын дараах тэмдгүүд: ${W_}$. $>$ тэмдэг ${r}$ удаа гарна.", f"The sign flips only when multiplying or dividing by a negative number. The signs after the steps are ${W_}$. So $>$ appears ${r}$ time{"" if r == 1 else "s"}."),
             ("Алхам бүрд асуугаарай: сөрөг тоогоор үржүүлсэн үү, эсвэл хуваасан уу?", "Ask at each step: was it a multiplication or a division by a negative number?"),
             [f"Eq({'+'.join('1' if t == '>' else '0' for t in seq)}, {r})", f"{S(a)} {seq[-1]} {S(b)}"])


@C.kind("reverse", 2, [("3n > 14", "\\ge", 5, lambda t: 3 * t > 14, 0), ("-4n > 17", "\\le", -5, lambda t: -4 * t > 17, 1), ("6n < 30", "\\le", 4, lambda t: 6 * t < 30, 2)])
def _(c, s, r, test, i):
    assert all(test(t) == (t >= r if s == "\\ge" else t <= r) for t in range(-60, 61))
    wr = [[(n(4), "arith", ("$n = 4$ үед $12 > 14$ болж биелэхгүй.", "At $n = 4$ it says $12 > 14$, which is false.")), (n(6), "arith", ("$n = 5$ бас тохирно: $15 > 14$.", "$n = 5$ fits too: $15 > 14$.")), (n(Q(14, 3)), "arith", ("Захын тоо бүхэл тоо байх ёстой.", "The number in the box must be an integer."))],
          [(n(-4), "arith", ("$n = -4$ үед $16 > 17$ болж биелэхгүй.", "At $n = -4$ it says $16 > 17$, which is false.")), (n(5), "sign", ("$n = 5$ үед $-20 > 17$ болж биелэхгүй.", "At $n = 5$ it says $-20 > 17$, which is false.")), (n(-6), "arith", ("$n = -5$ бас тохирно: $20 > 17$.", "$n = -5$ fits too: $20 > 17$."))],
          [(n(5), "end-point", ("$n = 5$ үед $30 < 30$ болж биелэхгүй.", "At $n = 5$ it says $30 < 30$, which is false.")), (n(6), "arith", ("$n = 6$ үед $36 < 30$ болж биелэхгүй.", "At $n = 6$ it says $36 < 30$, which is false.")), (n(3), "arith", ("$n = 4$ бас тохирно: $24 < 30$.", "$n = 4$ fits too: $24 < 30$."))]][i]
    ex = [("$n > \\frac{14}{3}$ буюу $n > 4\\frac{2}{3}$. Үүнийг хангах хамгийн бага бүхэл тоо $5$.", "$n > \\frac{14}{3}$, that is, $n > 4\\frac{2}{3}$. The least integer that satisfies it is $5$."),
          ("$-4$-т хуваахад тэмдэг эргэнэ: $n < -\\frac{17}{4}$ буюу $n < -4.25$. Үүнийг хангах хамгийн их бүхэл тоо $-5$.", "Dividing by $-4$ flips the sign: $n < -\\frac{17}{4}$, that is, $n < -4.25$. The greatest integer that satisfies it is $-5$."),
          ("$n < 5$. $5$ өөрөө тохирохгүй тул хамгийн их бүхэл тоо $4$.", "$n < 5$. The number $5$ itself does not fit, so the greatest integer is $4$.")][i]
    chk = [["3*5 > 14", "3*4 < 14"], ["-4*(-5) > 17", "-4*(-4) < 17"], ["6*4 < 30", "Eq(6*5, 30)"]][i]
    return P(f"$n$ нь бүхэл тоо. ${c}$ ба $n {s} \\square$ гэсэн хоёр нөхцөл яг ижил тоонуудыг өгнө. $\\square$ дотор ямар бүхэл тоо байх вэ?", f"$n$ is an integer. The conditions ${c}$ and $n {s} \\square$ give exactly the same numbers. What integer is in the $\\square$?",
             n(r), wr, ex, ("$n$-ийн завсрыг олоод, түүнд орох хамгийн захын бүхэл тоог хараарай.", "Find the range of $n$ and look for the last integer that is still in it."), chk)


@C.kind("reverse", 2, [(6, -2, "6 - 2x"), (12, 3, "3x + 12"), (10, -4, "10 - 4x")])
def _(b, a, t):
    m, c = abs(a), Q(-b, a)
    pr = lambda i, j: f"$({rat(i)},\\ {rat(j)})$"
    return P(f"$|{t}|$ нь тоон шулуун дээрх $x$ ба $c$ хоёрын хоорондох зайг $m$ дахин авсантай тэнцүү. Өөрөөр хэлбэл $|{t}| = m|x - c|$, $m > 0$. $(m,\\ c)$ хосыг олоорой.", f"$|{t}|$ is $m$ times the distance between $x$ and $c$ on the number line. In other words, $|{t}| = m|x - c|$ with $m > 0$. Find the pair $(m,\\ c)$.",
             pr(m, c), [(pr(m, -c), "sign", ("Зайн томьёонд $x$-ээс $c$-г хасна. $x = c$ үед илэрхийлэл $0$ болохыг шалгаарай.", "The distance is $x$ minus $c$. Check that the expression is $0$ at $x = c$.")), (pr(m, b), "arith", (f"Хаалтын гадна гаргахдаа ${b}$ тоог бас ${m}$ тоонд хуваах ёстой.", f"When ${m}$ is taken out, the number ${b}$ must be divided by it too.")), (pr(1, c), "arith", (f"$x$ нэгээр өөрчлөгдөхөд илэрхийлэл ${m}$ нэгжээр өөрчлөгдөнө.", f"When $x$ changes by one, the expression changes by ${m}$."))],
             (f"$|{t}|$ нь $x = {rat(c)}$ үед $0$ болох тул $c = {rat(c)}$. $x$-ийн коэффициентийн абсолют утга ${m}$ тул $|{t}| = {m}|x {sg(-c)}|$.", f"$|{t}|$ is $0$ at $x = {rat(c)}$, so $c = {rat(c)}$. The coefficient of $x$ has absolute value ${m}$, so $|{t}| = {m}|x {sg(-c)}|$."),
             ("Илэрхийлэл $x$-ийн ямар утганд $0$ болох вэ?", "For which $x$ is the expression $0$?"),
             [f"Eq(Abs({b}+({a})*({v})), {m}*Abs({v}-({S(c)})))" for v in (-7, 0, 3, 11)])


STEPS = [
    [("-2x < 8", "x > -4", "-2*x<8", "x>-4", 0), ("3x > -12", "x < -4", "3*x>-12", "x<-4", ("$x > -4$", "Эерэг $3$-т хуваасан тул тэмдэг эргэхгүй", "Dividing by the positive number $3$ does not flip the sign")), ("x - 5 < 3", "x < 8", "x-5<3", "x<8", 0), ("-x \\ge 7", "x \\ge -7", "-x>=7", "x>=-7", ("$x \\le -7$", "$-1$-ээр үржүүлсэн тул тэмдэг эргэх ёстой", "Multiplying by $-1$ must flip the sign")), ("\\frac{x}{-3} \\le 2", "x \\ge -6", "x/(-3)<=2", "x>=-6", 0)],
    [("x + 4 > -1", "x < -5", "x+4>-1", "x<-5", ("$x > -5$", "Хасахад тэмдэг эргэхгүй", "Subtracting does not flip the sign")), ("-5x \\le 0", "x \\ge 0", "-5*x<=0", "x>=0", 0), ("4x \\ge -8", "x \\ge -2", "4*x>=-8", "x>=-2", 0), ("6 < -3x", "x < -2", "6<-3*x", "x<-2", 0), ("-\\frac{x}{2} > 3", "x > -6", "-x/2>3", "x>-6", ("$x < -6$", "$-2$-оор үржүүлсэн тул тэмдэг эргэх ёстой", "Multiplying by $-2$ must flip the sign"))],
    [("7x < -21", "x < -3", "7*x<-21", "x<-3", 0), ("2 - x > 5", "x < -3", "2-x>5", "x<-3", 0), ("-6x \\ge 18", "x \\ge -3", "-6*x>=18", "x>=-3", ("$x \\le -3$", "$-6$-д хуваасан тул тэмдэг эргэх ёстой", "Dividing by $-6$ must flip the sign")), ("\\frac{x}{4} < -1", "x > -4", "x/4<-1", "x>-4", ("$x < -4$", "Эерэг $4$-өөр үржүүлсэн тул тэмдэг эргэхгүй", "Multiplying by the positive number $4$ does not flip the sign")), ("9 \\ge 3x", "x \\le 3", "9>=3*x", "x<=3", 0)],
]


@C.kind("find-the-mistake", 2, [0, 1, 2])
def _(i):
    T = STEPS[i]
    L = "ABCDE"
    same = lambda a, b: all(eval(a, {"x": Q(t, 2)}) == eval(b, {"x": Q(t, 2)}) for t in range(-60, 61))
    bad = [j for j, t in enumerate(T) if not same(t[2], t[3])]
    assert len(bad) == 2 and all(bool(t[4]) == (j in bad) for j, t in enumerate(T))
    ls = lambda js: "$" + ",\\ ".join(L[j] for j in sorted(js)) + "$"
    good = [j for j in range(5) if j not in bad]
    w = [(ls([bad[0], g]), "wrong-line", (f"${L[g]}$ алхам зөв. Нэг тоо туршаад үзээрэй.", f"Step ${L[g]}$ is correct. Test a number.")) for g in good[:2]] + [(ls([bad[1], good[2]]), "wrong-line", (f"${L[good[2]]}$ алхам зөв. Нэг тоо туршаад үзээрэй.", f"Step ${L[good[2]]}$ is correct. Test a number."))]
    ex = lambda k: " ".join(f"${L[j]}$: {T[j][4][1 + k]}, {('зөв нь', 'the correct line is')[k]} {T[j][4][0]}." for j in bad)
    rows = [[f"${L[j]}$", f"${t[0]}$", f"${t[1]}$"] for j, t in enumerate(T)]
    return P(f"Хүснэгтийн мөр бүрд тэнцэтгэл биш ба түүний дараагийн мөрийг бичжээ.{table(['Алхам', 'Өмнө', 'Дараа'], rows)}Яг хоёр алхам буруу. Тэдгээрийн үсгийг бичээрэй.", f"Each row of the table shows an inequality and the line written after it.{table(['Step', 'Before', 'After'], rows)}Exactly two steps are wrong. Write their letters.",
             ls(bad), w, (ex(0), ex(1)),
             ("Алхам бүрд хоёр талд ямар үйлдэл хийснийг олоод, тэмдэг эргэх ёстой эсэхийг шийдээрэй.", "Find what was done to both sides in each step and decide whether the sign has to flip."),
             [f"Ne(({T[j][2]}).subs(x, {v}), ({T[j][3]}).subs(x, {v}))" for j in bad for v in [next(t for t in range(-50, 50) if eval(T[j][2], {"x": Q(t)}) != eval(T[j][3], {"x": Q(t)}))]])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Бутархайтай тэгшитгэл", "Equations with fractions"),
         ("Гишүүн бүрийг хамгийн бага ерөнхий хуваариар үржүүлнэ. Бүхэл гишүүнийг бүү мартаарай.", "Multiply every term by the least common denominator. Do not forget the whole numbers."),
         ("Масштаб, хэсэг, гурвалжны өндрөөс гарсан бутархайтай тэгшитгэл, тэнцэтгэл бишийг бодох.", "Solve equations and inequalities with fractions that come from scales, parts and the heights of a triangle."),
         ("Хэсэг бүрийг бүхлийн бутархайгаар илэрхийлж, хуваарийг нэг үржүүлгээр арилгана.", "Write every part as a fraction of the whole and clear the denominators with one multiplication."))


@D.kind("modelling", 2, [(50000, 200000, 9), (25000, 100000, 6), (100000, 250000, 6)])
def _(a, b, d):
    k1, k2 = Q(a, 100000), Q(b, 100000)
    x = d / (1 / k1 - 1 / k2)
    assert x.q == 1
    k = lambda v: u(v, "км", "km")
    A_, B_ = f"$1 : {big(a)}$", f"$1 : {big(b)}$"
    t1 = "x" if k1 == 1 else f"\\frac{{x}}{{{dec(k1)}}}"
    t2 = "x" if k2 == 1 else f"\\frac{{x}}{{{dec(k2)}}}"
    return P(f"Нэг замыг хоёр газрын зураг дээр хэмжив. {A_} масштабтай зураг дээр тэр нь {B_} масштабтай зураг дээрхээс ${d}$ см-ээр урт байна. Зам үнэндээ хэдэн километр вэ?", f"One road is measured on two maps. On the map with scale {A_} it is ${d}$ cm longer than on the map with scale {B_}. How many kilometres long is the road really?",
             k(x), [(k(d * (k2 - k1)), "arith", ("Масштабуудын зөрүүгээр үржүүлжээ. Харин зураг дээрх уртууд нь замыг масштабт хуваахад гарна.", "This multiplies by the difference of the scales. The lengths on the maps come from dividing the road by each scale.")), (k(d * k1), "arith", (f"${d}$ см-ийг эхний зураг дээрх бүх урт гэж үзжээ. Энэ нь зөвхөн зөрүү.", f"This takes ${d}$ cm for the whole length on the first map. It is only the difference.")), *([(k(d * k2), "arith", (f"${d}$ см-ийг хоёр дахь зураг дээрх бүх урт гэж үзжээ. Энэ нь зөвхөн зөрүү.", f"This takes ${d}$ cm for the whole length on the second map. It is only the difference."))]), (k(2 * x), "arith")],
             (f"$1$ см нь эхний зурагт ${dec(k1)}$ км, хоёр дахьд ${dec(k2)}$ км. Зам $x$ км бол ${t1} - {t2} = {d}$. Эндээс $x = {x}$ км. Шалгалт: ${dec(x/k1)}$ см ба ${dec(x/k2)}$ см.", f"$1$ cm is ${dec(k1)}$ km on the first map and ${dec(k2)}$ km on the second. If the road is $x$ km long, ${t1} - {t2} = {d}$. So $x = {x}$ km. Check: ${dec(x/k1)}$ cm and ${dec(x/k2)}$ cm."),
             ("Зураг бүр дээр $1$ см хэдэн километр болохыг эхлээд олоорой.", "First find how many kilometres $1$ cm is on each map."),
             [f"Eq({x}*100000/Integer({a}) - {x}*100000/Integer({b}), {d})"])


@D.kind("find-the-mistake", 3, [(4, 3, 2), (6, 1, 2), (10, 2, 5)])
def _(a, b, c):
    x = -Q(b * a * a, c * c)
    L = f"\\frac{{x}}{{{a}}} + \\frac{{{b}}}{{{c}}}"
    R_ = f"\\frac{{x + {b}}}{{{a+c}}}"
    m = math.lcm(a, c, a + c)
    return P(f"Билгүүн бутархай нэмэхдээ хүртвэрүүдийг нь хооронд нь, хуваариудыг нь хооронд нь нэмдэг: ${L} = {R_}$. Энэ арга буруу. Гэвч $x$-ийн нэг утганд хоёр тал санамсаргүй тэнцэнэ. Тэр утгыг олоорой.", f"Bilguun adds fractions by adding the numerators and adding the denominators: ${L} = {R_}$. This rule is wrong, but for one value of $x$ the two sides happen to be equal. Find that value.",
             xs(x), [(xs(-x), "sign"), (xs(-b), "arith", ("Энэ утганд баруун тал $0$ болно, харин зүүн тал $0$ биш.", "Here the right side is $0$, but the left side is not.")), (xs(0), "arith", (f"$x = 0$ үед зүүн тал ${rat(Q(b, c))}$, баруун тал ${rat(Q(b, a+c))}$. Тэнцэхгүй.", f"At $x = 0$ the left side is ${rat(Q(b, c))}$ and the right side is ${rat(Q(b, a+c))}$. They are not equal."))],
             (f"Гишүүн бүрийг ${m}$-ээр үржүүлбэл ${lin(Q(m, a), Q(m*b, c))} = {'' if m == a + c else m // (a+c)}{'(' if m != a+c else ''}x + {b}{')' if m != a+c else ''}$. Эндээс $x = {rat(x)}$. Энэ үед хоёр тал ${rat(x/a + Q(b, c))}$-тэй тэнцүү.".replace(f"${m}$-ээр", W(m, "ins")).replace(f"${rat(x/a + Q(b, c))}$-тэй тэнцүү", f"хоёулаа ${rat(x/a + Q(b, c))}$"), f"Multiplying every term by ${m}$ gives ${lin(Q(m, a), Q(m*b, c))} = {'' if m == a + c else m // (a+c)}{'(' if m != a+c else ''}x + {b}{')' if m != a+c else ''}$. So $x = {rat(x)}$. Both sides are then ${rat(x/a + Q(b, c))}$."),
             ("Билгүүний бичсэнийг ердийн тэгшитгэл гэж үзээд бодоорой.", "Treat what Bilguun wrote as an ordinary equation and solve it."),
             [f"Eq({S(x)}/{a}+Rational({b},{c}), ({S(x)}+{b})/{a+c})"])


@D.kind("figure", 3, [(Q(1, 3), Q(1, 4), 36), (Q(2, 5), Q(1, 3), 24), (Q(1, 4), Q(2, 5), 36)])
def _(p, q, U):
    x = U / ((1 - p) * (1 - q))
    assert x.q == 1
    fr = lambda t: f"{t.p}/{t.q}"

    def f(k):
        d = Draw()
        w, h = 10.0, 6.4
        a, b = w * float(p), h * float(q)
        d.box(0, 0, a, h, fill=True, color="accent"), d.box(0, 0, w, b, fill=True, color="blue"), d.box(0, 0, w, h)
        d.text((a + w) / 2, (b + h) / 2, f"{U} {('см²', 'cm²')[k]}")
        d.line((0, h + .55), (a, h + .55)), d.line((0, h + .35), (0, h + .75)), d.line((a, h + .35), (a, h + .75)), d.text(a / 2, h + 1.25, fr(p))
        d.line((w + .55, 0), (w + .55, b)), d.line((w + .35, 0), (w + .75, 0)), d.line((w + .35, b), (w + .75, b)), d.text(w + 1.4, b / 2, fr(q))
        return d.fig(190)
    k = lambda v: u(v, "см²", "cm²") if Q(v).q in (1, 2, 4, 5, 10) else (f"{n(v)} см²", f"{n(v)} cm²")
    return P(f"Тэгш өнцөгт цаасны өргөний ${rat(p)}$ хэсэгт босоо улбар шар зурвас, өндрийн ${rat(q)}$ хэсэгт хэвтээ цэнхэр зурвас будав. Зурвасууд зүүн доод буланд давхцана. Будагдаагүй хэсэг ${U}$ см². Бүх цаасны талбайг олоорой.", f"On a rectangular sheet an upright orange strip covers ${rat(p)}$ of the width, and a level blue strip covers ${rat(q)}$ of the height. The strips overlap in the lower left corner. The part with no paint is ${U}$ cm². Find the area of the whole sheet.",
             k(x), [(k(U / (1 - p - q)), "arith", ("Давхцсан хэсгийг хоёр удаа тоолжээ.", "The overlap was counted twice.")), (k(U / (1 - p)), "arith", ("Зөвхөн улбар шар зурвасыг тооцжээ. Цэнхэр зурвасын үлдсэн хэсэг бас будагдсан.", "This counts only the orange strip. The rest of the blue strip is painted too.")), (k(x - U), "halfway", ("Энэ нь зөвхөн будагдаагүй хэсгийн талбай. Бүх цаасны талбайг асуусан.", "That is only the part with no paint. The question asks for the whole sheet.") if x == 2 * U else ("Энэ нь будагдсан хэсгийн талбай.", "That is the area of the painted part."))],
             (f"Бүх талбайг $x$ гэе. Давхцсан хэсэг нь улбар шар зурвасын ${rat(q)}$ буюу ${rat(p*q)}x$. $x - {rat(p)}x - {rat(q)}x + {rat(p*q)}x = {U}$, өөрөөр хэлбэл ${rat((1-p)*(1-q))}x = {U}$, $x = {x}$ см².", f"Let the whole area be $x$. The overlap is ${rat(q)}$ of the orange strip, which is ${rat(p*q)}x$. $x - {rat(p)}x - {rat(q)}x + {rat(p*q)}x = {U}$, that is, ${rat((1-p)*(1-q))}x = {U}$ and $x = {x}$ cm²."),
             ("Хоёр зурвасыг хасахад давхцсан хэсэг хоёр удаа хасагдана.", "When both strips are subtracted, the overlap is subtracted twice."),
             [f"Eq({x}-{S(p)}*{x}-{S(q)}*{x}+{S(p*q)}*{x}, {U})"], fig=two(f))


@D.kind("multi-step", 3, [((12, 15, 20), 60), ((20, 24, 24), 80), ((30, 48, 48), 180)])
def _(h, per):
    T = per / sum(Q(2, t) for t in h)
    a, b, c = sides = [2 * T / t for t in h]
    half = Q(per, 2)
    assert a < b + c and half * (half - a) * (half - b) * (half - c) == T ** 2  # such a triangle exists
    k = lambda t: u(t, "см²", "cm²")
    m = math.lcm(*[Q(2, t).q for t in h])
    co = [Q(2 * m, t) for t in h]
    sm = lambda g: " + ".join(g)
    fr = sm("\\frac{2S}{%d}" % t for t in h)
    lst = "$, $".join(str(t) for t in h)
    sd = "$, $".join(rat(t) for t in sides)
    return P(f"Гурвалжны гурван өндөр ${lst}$ см, периметр нь ${per}$ см. Гурвалжны талбайг олоорой.", f"The three heights of a triangle are ${lst}$ cm, and its perimeter is ${per}$ cm. Find the area of the triangle.",
             k(T), [(k(2 * T), "arith", ("Талбайн томьёоны $\\frac{1}{2}$-ийг мартжээ.", "The $\\frac{1}{2}$ in the area formula is forgotten.")), (k(Q(per * h[0], 2)), "arith", (f"Бүтэн периметрийг ${h[0]}$ см өндрөөр үржүүлжээ. Тал бүрд өөрийнх нь өндөр харгалзана.", f"This multiplies the whole perimeter by the height ${h[0]}$ cm. Every side has its own height.")), (k(a), "halfway", ("Энэ нь хамгийн урт талын урт, сантиметрээр.", "That is the length of the longest side, in centimetres."))],
             (f"Талбайг $S$ гэе. $S = \\frac{{ah}}{{2}}$ тул тал бүр нь $a = \\frac{{2S}}{{h}}$. Талуудын нийлбэр: ${fr} = {per}$. Хоёр талыг {W(m, 'ins')} үржүүлбэл ${sm(f'{t}S' for t in co)} = {big(per*m)}$, эндээс $S = {big(T)}$ см². Шалгалт: талууд ${sd}$ см.", f"Let the area be $S$. Since $S = \\frac{{ah}}{{2}}$, every side is $a = \\frac{{2S}}{{h}}$. The sides add up to ${fr} = {per}$. Multiplying both sides by ${m}$ gives ${sm(f'{t}S' for t in co)} = {big(per*m)}$, so $S = {big(T)}$ cm². Check: the sides are ${sd}$ cm."),
             ("Талбайг $S$ гэж тэмдэглээд, тал бүрийг $S$ ба өндрөөр нь илэрхийлээрэй.", "Call the area $S$ and write every side in terms of $S$ and its height."),
             [f"Eq({'+'.join(f'Rational({2*T},{t})' for t in h)}, {per})", f"Eq({half}*({half}-{a})*({half}-{b})*({half}-{c}), {T}**2)"])


@D.kind("reverse", 2, [(Q(2, 5), Q(3, 4), 12), (Q(1, 3), Q(3, 5), 20), (Q(-1, 4), Q(1, 3), 18)])
def _(lo, hi, m):
    a, b = lo * m, hi * m
    L = [t for t in range(-60, 61) if a < t < b]
    r = len(L)
    assert b.q == 1 and a.q > 1
    return P(f"$n$ нь бүхэл тоо, ${rat(lo)} < \\frac{{n}}{{{m}}} < {rat(hi)}$. $n$ хэдэн янзын утга авч болох вэ?", f"$n$ is an integer and ${rat(lo)} < \\frac{{n}}{{{m}}} < {rat(hi)}$. How many different values can $n$ have?",
             n(r), [(n(r + 1), "one-more", (f"$n = {b}$ үед баруун талд тэнцэж, хатуу тэмдэг биелэхгүй.", f"At $n = {b}$ there is equality on the right, and the strict sign does not hold.")), (n(r - 1), "one-less"), (n(b - 1), "arith", (f"Энэ нь $n$-ийн хамгийн их утга. Хэдэн утга байгааг асуусан.", "That is the greatest value of $n$. The question asks how many values there are.")), (n(r + 2), "one-more", ("Хэт олон байна. Хоёр захыг хоёуланг нь шалгаарай.", "Too many. Check both ends."))],
             (f"Гурван хэсгийг ${m}$-ээр үржүүлбэл ${dec(a) if a.q in (2, 4, 5) else rat(a)} < n < {b}$. Бүхэл утгууд нь ${L[0]}$-ээс ${L[-1]}$ хүртэл, нийт ${r}$.".replace(f"${m}$-ээр", W(m, "ins")).replace(f"${L[0]}$-ээс", W(L[0], "abl") if L[0] > 0 else f"${L[0]}$ тооноос"), f"Multiplying all three parts by ${m}$ gives ${dec(a) if a.q in (2, 4, 5) else rat(a)} < n < {b}$. The integers run from ${L[0]}$ to ${L[-1]}$, which makes ${r}$."),
             (f"Гурван хэсгийг {W(m, 'ins')} үржүүлээрэй.", f"Multiply all three parts by ${m}$."),
             [f"Rational({L[0]},{m}) > {S(lo)}", f"Rational({L[0]-1},{m}) < {S(lo)}", f"Rational({L[-1]},{m}) < {S(hi)}", f"Eq(Rational({L[-1]+1},{m}), {S(hi)})", f"Eq({L[-1]}-({L[0]})+1, {r})"])


@D.kind("find-the-mistake", 3, [(2, 3, 4), (2, 5, 3), (3, 4, 5)])
def _(a, b, w):
    m, t = a * b, a + b
    k, x = t * w, m * w
    assert math.gcd(a, b) == 1 and Q(x, a) + Q(x, b) == k
    v = lambda z: f"$x = {rat(z)}$"
    e = f"\\frac{{x}}{{{a}}} + \\frac{{x}}{{{b}}} = k"
    return P(f"${e}$ тэгшитгэлд $k$ нь ямар нэг тоо. Тэмүүлэн зүүн талыг {W(m, 'ins')} үржүүлсэн боловч баруун талыг үржүүлэхээ мартжээ. Тэгээд $x = {w}$ гэсэн буруу хариу гаргав. Тэгшитгэлийн зөв шийдийг олоорой.", f"In the equation ${e}$ the letter $k$ stands for some number. Temuulen multiplied the left side by ${m}$ but forgot to multiply the right side. He got the wrong answer $x = {w}$. Find the right solution of the equation.",
             v(x), [(v(k), "halfway", ("Энэ нь $k$-ийн утга. Түүнийг тэгшитгэлд тавиад $x$-ийг олоорой.", "That is the value of $k$. Put it into the equation and find $x$.")), (v(Q(w, m)), "arith", ("Үржүүлэхийн оронд хуваажээ. Зөв баруун тал Тэмүүлэнгийнхээс их байх ёстой.", "This divides where it should multiply. The right side should be greater than Temuulen's.")), (v(w), "halfway", (f"Энэ бол Тэмүүлэнгийн буруу хариу. Баруун талыг ч {W(m, 'ins')} үржүүлэх ёстой.", f"That is Temuulen's wrong answer. The right side must be multiplied by ${m}$ too."))],
             (f"Тэмүүлэн ${b}x + {a}x = k$ буюу ${t}x = k$ гэж бичсэн. $x = {w}$ гарсан тул $k = {t} \\cdot {w} = {k}$. Зөв нь ${t}x = {m} \\cdot {k} = {m*k}$, эндээс $x = {x}$. Энэ нь буруу хариунаас яг ${m}$ дахин их.", f"Temuulen wrote ${b}x + {a}x = k$, that is, ${t}x = k$. He got $x = {w}$, so $k = {t} \\cdot {w} = {k}$. The right line is ${t}x = {m} \\cdot {k} = {m*k}$, so $x = {x}$. This is exactly ${m}$ times the wrong answer."),
             ("Тэмүүлэнгийн бичсэн буруу тэгшитгэлийг сэргээж, эхлээд $k$-г олоорой.", "Write down the wrong equation that Temuulen had and find $k$ first."),
             [f"Eq(Rational({x},{a})+Rational({x},{b}), {k})", f"Eq({b}*{w}+{a}*{w}, {k})"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Шийдгүй, дурын тоо, ганц шийд", "No solution, every number, one solution"),
          ("Хувьсагч алга болоход үлдсэн тэнцэтгэл үнэн үү, худал уу гэдгийг харна.", "When the variable disappears, look at whether what is left is true or false."),
          ("Тэгшитгэл хэдэн шийдтэйг бүтцээр нь таньж, шийд нь нөхцөлд тохирохыг шалгах.", "Tell from its structure how many solutions an equation has, and check that a solution fits the situation."),
          ("$x$-ийн коэффициент тэнцүү бол тогтмол тоонуудыг жишнэ. Үнэн бол дурын тоо, худал бол шийдгүй.", "If the coefficients of $x$ are equal, compare the constants: true means every number, false means no solution."))


@E_.kind("reverse", 2, [(1, 2, 1, 3), (1, 4, 2, 3), (1, 2, 2, 5)])
def _(a, b, c, d):
    p, q = Q(a, b), Q(c, d)
    r = 1 / (1 - p - q)
    assert r.q == 1
    t = lambda i, j: F("x" if i == 1 else f"{i}x", j)
    return P(f"${t(a, b)} + {t(c, d)} + \\frac{{x}}{{\\square}} = x$ тэнцэтгэл $x$-ийн бүх утганд үнэн. $\\square$ дотор ямар тоо байх вэ?", f"The equality ${t(a, b)} + {t(c, d)} + \\frac{{x}}{{\\square}} = x$ is true for every $x$. What number is in the $\\square$?",
             n(r), [(n(b + d), "arith", ("Хуваариудыг нэмжээ. Гурван бутархайн нийлбэр $1$ байх ёстой.", "This adds the denominators. The three fractions must add up to $1$.")), (n(1 / r), "halfway", ("Энэ нь дутуу хэсэг өөрөө. $\\square$ бол түүний хуваарь.", "That is the missing part itself. The $\\square$ is its denominator.")), (n(1 / (p + q)), "arith", ("Эхний хоёр бутархайн нийлбэрийг ашиглажээ. $1$ болоход дутаж байгаа хэсэг хэрэгтэй.", "This uses the sum of the first two fractions. You need the part that is missing to make $1$."))],
             (f"$x$-ийн коэффициентүүд тэнцүү байх ёстой: ${rat(p)} + {rat(q)} + \\frac{{1}}{{\\square}} = 1$. ${rat(p)} + {rat(q)} = {rat(p+q)}$ тул дутуу хэсэг ${rat(1-p-q)}$. Иймд $\\square = {r}$.", f"The coefficients of $x$ must be equal: ${rat(p)} + {rat(q)} + \\frac{{1}}{{\\square}} = 1$. Since ${rat(p)} + {rat(q)} = {rat(p+q)}$, the missing part is ${rat(1-p-q)}$. So $\\square = {r}$."),
             ("$x$-ийн өмнөх бутархайнуудын нийлбэр хэд байх ёстой вэ?", "What must the fractions in front of $x$ add up to?"),
             [f"Eq({S(p)}+{S(q)}+Rational(1,{r}), 1)"])


@E_.kind("compare", 1, [("3(x + 2)", "3x + 5", 6, 5, "3x"), ("2(x - 3) + 4", "2x - 2", -2, -2, "2x"), ("5 - (x + 4)", "3 - x", 1, 3, "-x")])
def _(l, r, a, b, c):
    s = ">" if a > b else "<" if a < b else "="
    k = lambda z: f"${z}$"
    f = lambda v: f"{c} {sg(v)}"
    pl = lambda e: e.replace("3(", "3*(").replace("2(", "2*(").replace("3x", "3*x").replace("2x", "2*x")
    why = ("Хаалтыг нээж, тэмдгийг дахин шалгаарай.", "Open the brackets and check the signs again.")
    wr = {">": [("<", why), ("=", ("Хоёр талд ижил $x$-тэй гишүүн байгаа ч тогтмол тоо нь өөр.", "The $x$ terms are the same, but the constants are not.")), ("\\le", why)],
          "=": [("<", why), (">", why), ("\\ne", why)],
          "<": [(">", why), ("=", ("Хоёр талд ижил $x$-тэй гишүүн байгаа ч тогтмол тоо нь өөр.", "The $x$ terms are the same, but the constants are not.")), ("\\ge", why)]}[s]
    return P(f"${l}\\ \\square\\ {r}$. $\\square$ дотор $<$, $>$, $=$ тэмдгийн нэгийг тавихад $x$-ийн бүх утганд үнэн өгүүлбэр гарна. Тэр тэмдгийг бичээрэй.", f"${l}\\ \\square\\ {r}$. With one of the signs $<$, $>$, $=$ in the $\\square$ the statement is true for every $x$. Write that sign.",
             k(s), [(k(z), "sign", w) for z, w in wr],
             (f"Хялбарчилбал зүүн тал ${f(a)}$, баруун тал ${f(b)}$. Хоёр талаас ижил ${c}$-ийг хасахад ${a}\\ {s}\\ {b}$ үлдэнэ. Энэ нь $x$-ээс хамаарахгүй.", f"Simplified, the left side is ${f(a)}$ and the right side is ${f(b)}$. Taking away ${c}$ from both leaves ${a}\\ {s}\\ {b}$, whatever $x$ is."),
             ("Хоёр талыг хялбарчлаад зөвхөн тогтмол тоонуудыг жишээрэй.", "Simplify both sides and compare only the constants."),
             [f"Eq(simplify({pl(l)}-({pl(r)})), {a-b})", f"Eq({a}-({b}) {'>' if s == '>' else '<' if s == '<' else '=='} 0, True)" if s != "=" else f"Eq({a}, {b})"])


SAY = [("Ийм тэгшитгэл яг хоёр шийдтэй байна.", "Such an equation has exactly two solutions.", "never",
        ("Хоёр өөр шийд нь $(a - c)x = d - b$ тэнцэтгэлийг хангавал $a = c$, $d = b$ болно. Тэгвэл дурын тоо шийд болох тул яг хоёр шийд байж чадахгүй.", "If two different numbers satisfy $(a - c)x = d - b$, then $a = c$ and $d = b$. Then every number is a solution, so there can never be exactly two."), ["Eq(solve([2*x*1+y, 5*x+y], [x, y])[x], 0)", "Eq(solve([2*x*1+y, 5*x+y], [x, y])[y], 0)"]),
       ("Ийм тэгшитгэл хоёр өөр шийдтэй бол дурын тоо түүний шийд болно.", "If such an equation has two different solutions, then every number is a solution.", "always",
        ("$(a - c)x = d - b$ тэнцэтгэл хоёр өөр $x$-д биелвэл тэдгээрийн зөрүүг $a - c$-ээр үржүүлэхэд $0$ гарна. Иймд $a = c$, дараа нь $d = b$. Хоёр тал ижил болно.", "If $(a - c)x = d - b$ holds for two different $x$, then their difference times $a - c$ is $0$. So $a = c$, and then $d = b$. The two sides are the same."), ["Eq(solve([3*x+y, 7*x+y], [x, y])[x], 0)", "Eq(solve([3*x+y, 7*x+y], [x, y])[y], 0)"]),
       ("$a = c$ бол ийм тэгшитгэл шийдгүй.", "If $a = c$, such an equation has no solution.", "sometimes",
        ("$2x + 1 = 2x + 5$ шийдгүй. Харин $2x + 1 = 2x + 1$ тэгшитгэлд дурын тоо шийд болно. Хоёуланд нь $a = c$.", "$2x + 1 = 2x + 5$ has no solution, but every number is a solution of $2x + 1 = 2x + 1$. In both of them $a = c$."), ["Eq(simplify((2*x+1)-(2*x+5)), -4)", "Eq(simplify((2*x+1)-(2*x+1)), 0)"])]
ASN = {"always": ("үргэлж", "always"), "sometimes": ("заримдаа", "sometimes"), "never": ("хэзээ ч үгүй", "never")}


@E_.kind("explain", 3, [0, 1, 2])
def _(i):
    mn, en, a, why, chk = SAY[i]
    fb = {"always": ("Үүнийг үгүйсгэх жишээ бий. $a$, $b$, $c$, $d$-д тодорхой тоо тавьж үзээрэй.", "There is an example against it. Put numbers for $a$, $b$, $c$, $d$."),
          "sometimes": {"always": ("Эсрэг жишээ олдохгүй. Хоёр өөр шийд юу гэсэн үг болохыг бодоорой.", "No example against it exists. Think what two different solutions mean."), "never": ("Биелэх нэг ч жишээ олдохгүй. Нэг, эсвэл олон шийд гардаг нь ямар үед вэ?", "Not one example fits. When is there one solution, and when are there many?")}.get(a),
          "never": ("Биелэх жишээ бий. $a$, $b$, $c$, $d$-д тодорхой тоо тавьж үзээрэй.", "There is an example that fits. Put numbers for $a$, $b$, $c$, $d$.")}
    wr = [(ASN[k], "example", fb[k]) for k in ASN if k != a]
    return P(f"$a$, $b$, $c$, $d$ нь тогтмол тоо, тэгшитгэл нь $ax + b = cx + d$. «{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"$a$, $b$, $c$, $d$ are constants and the equation is $ax + b = cx + d$. “{en}” How often is this statement true? Answer with always, sometimes or never.",
             ASN[a], [*wr, (("зөвхөн $a = 0$ үед", "only when $a = 0$"), "example", ("$a = 0$ онцгой тохиолдол биш. $a$ ба $c$ тэнцүү эсэхийг хараарай.", "$a = 0$ is not special here. Look at whether $a$ and $c$ are equal."))],
             why, ("Бүгдийг нэг талд цуглуулбал $(a - c)x = d - b$ болно.", "Collect everything: $(a - c)x = d - b$."), chk)


@E_.kind("reverse", 3, [(1, "equal"), (3, "3"), (Q(1, 2), "half")])
def _(m, w):
    k = 2 * m
    say = {"equal": ("талбайн тоо (см²) периметрийн тоотой (см) тэнцүү", "the number for the area (cm²) equals the number for the perimeter (cm)"),
           "3": ("талбайн тоо (см²) периметрийн тооноос (см) $3$ дахин их", "the number for the area (cm²) is $3$ times the number for the perimeter (cm)"),
           "half": ("талбайн тоо (см²) периметрийн тооны (см) талтай тэнцүү", "the number for the area (cm²) is half the number for the perimeter (cm)")}[w]
    rhs = {"equal": "2x + 2k", "3": "6x + 6k", "half": "x + k"}[w]
    c = lambda v: f"$k = {rat(v)}$"
    g = {"equal": "2k", "3": "6k", "half": "k"}[w]
    return P(f"Тэгш өнцөгтийн нэг тал $k$ см, нөгөө тал $x$ см. Номин «{say[0]}» гэсэн нөхцөлийг $x$-ийн тэгшитгэл болгож бичжээ. Сөрөг $x$-ийг ч тэгшитгэлийн шийд гэж тооцно. $k$-ийн ямар утганд энэ тэгшитгэл огт шийдгүй байх вэ?", f"One side of a rectangle is $k$ cm and the other is $x$ cm. Nomin wrote the condition “{say[1]}” as an equation for $x$. Count a negative $x$ as a solution of the equation too. For which value of $k$ does this equation have no solution at all?",
             c(k), [(c(m), "arith", ("Периметрт тал бүр хоёр удаа орно.", "Each side is counted twice in the perimeter.")), (c(2 * k), "arith", (f"$k = {rat(2*k)}$ үед $x = {rat(2*k)}$ шийд болно.", f"At $k = {rat(2*k)}$ there is a solution, $x = {rat(2*k)}$.")), (c(0), "arith", ("$k = 0$ үед $x = 0$ тэгшитгэлийг хангана.", "At $k = 0$ the equation is satisfied by $x = 0$."))],
             (f"Тэгшитгэл: $kx = {rhs}$. $x$-ийг цуглуулбал $(k {sg(-k)})x = {g}$. $k = {rat(k)}$ үед зүүн тал $0$, баруун тал ${rat(2*m*k)}$ болж хэзээ ч тэнцэхгүй.", f"The equation is $kx = {rhs}$. Collecting $x$ gives $(k {sg(-k)})x = {g}$. At $k = {rat(k)}$ the left side is $0$ and the right side is ${rat(2*m*k)}$, so they are never equal."),
             ("$x$-тэй гишүүдийг нэг талд цуглуулаад, $x$-ийн коэффициентийг хараарай.", "Collect the terms with $x$ on one side and look at the coefficient of $x$."),
             [f"Eq(simplify({k}*x - {2*m}*(x+{k})), {-2*m*k})", f"Ne({-2*m*k}, 0)"])


def notch(Wd, H, a, b, la, lb, corner, lw=None):
    """The rectangle Wd by H with a piece a wide, b deep cut from the top: in the right corner or in the middle."""
    d = Draw()
    x0 = Wd - a if corner else (Wd - a) / 2
    c = [(0, 0), (Wd, 0), (Wd, H - b), (x0, H - b), (x0, H), (0, H)] if corner else [(0, 0), (Wd, 0), (Wd, H), (x0 + a, H), (x0 + a, H - b), (x0, H - b), (x0, H), (0, H)]
    d.o.append(polygon(*[d.at(*p) for p in c], fill=True)), d.o.append(polygon(*[d.at(*p) for p in c]))
    if corner:
        d.line((x0, H), (Wd, H), dashed=True), d.line((Wd, H), (Wd, H - b), dashed=True)
        d.text(x0 + a / 2, H + .75, la), d.text(Wd + .7, H - b / 2, lb)
    else:
        d.line((x0, H), (x0 + a, H), dashed=True)
        d.text(x0 + a / 2, H + .75, la), d.text(x0 + a + .65, H - b / 2, lb)
    d.text(Wd / 2, -.8, lw or Wd), d.text(-.8, H / 2, H)
    return d.fig(190)


@E_.kind("figure", 3, [(12, 8, "corner", 40, 3), (10, 7, "wide", 34, 2), (8, 9, "sheet", 44, 4)])
def _(w, h, how, per, c):
    whole = 2 * (w + h)
    per_ = {"corner": sp.Integer(whole), "wide": sp.Integer(whole + 2 * c), "sheet": whole + 2 * X}[how]
    any_, none = ("дурын тоо", "any number"), ("шийдгүй", "no solution")
    if how == "corner":
        assert per_ == per
        ans, fig = any_, notch(w, h, 4.6, c, "x", c, True)
        wr = [(none, "special", ("Тайрсны дараах хэвтээ, босоо талуудыг нэмээд үзээрэй. Нийлбэр нь $x$-ээс хамаарах уу?", "Add up the level sides and the upright sides after the cut. Does the sum depend on $x$?")), (n(c), "arith", (f"${c}$ зөвхөн нэг жишээ. Өөр утгыг ч шалгаарай.", f"${c}$ is only one example. Try other values too.")), (n(0), "special", ("$x$ алга болсон нь $x = 0$ гэсэн үг биш.", "The $x$ has disappeared, but this does not mean $x = 0$."))]
        ex = (f"Тайрсны дараа хэвтээ талуудын нийлбэр $2 \\cdot {w}$, босоо талуудынх $2 \\cdot {h}$ хэвээр байна. Периметр $x$-ээс хамаарахгүй, үргэлж ${whole}$ см.", f"After the cut the level sides still add up to $2 \\cdot {w}$ and the upright sides to $2 \\cdot {h}$. The perimeter does not depend on $x$: it is always ${whole}$ cm.")
        chk = [f"Eq(simplify({w}+({w}-x)+x+{h}+({h}-{c})+{c}), {per})"]
    elif how == "wide":
        assert per_ > per
        ans, fig = none, notch(w, h, 4, c, "x", c, False)
        wr = [(any_, "special", (f"Периметр $x$-ээс хамаарахгүй нь зөв, гэхдээ тэр нь ${per}$ биш.", f"It is true that the perimeter does not depend on $x$, but it is not ${per}$.")), (n(c), "arith", (f"$x = {c}$ үед периметр ${per_}$ см.", f"At $x = {c}$ the perimeter is ${per_}$ cm.")), (n(0), "special", ("$x$ алга болсон нь $x = 0$ гэсэн үг биш. Нөхцөлд $x > 0$.", "The $x$ has disappeared, but this does not mean $x = 0$. The condition says $x > 0$."))]
        ex = (f"Хэвтээ талуудын нийлбэр $2 \\cdot {w}$ хэвээр, харин босоо ${c}$ см урттай хоёр шинэ тал нэмэгдэнэ. Периметр $x$ ямар ч байсан ${whole} + {2*c} = {per_}$ см тул ${per}$ см болохгүй.", f"The level sides still add up to $2 \\cdot {w}$, but two new upright sides of ${c}$ cm appear. Whatever $x$ is, the perimeter is ${whole} + {2*c} = {per_}$ cm, so it is never ${per}$ cm.")
        chk = [f"Eq(simplify({w}+({w}-x)+x+2*{h}+2*{c}), {per_})", f"Ne({per_}, {per})"]
    else:
        x = Q(per - whole, 2)  # the sheet itself is x + w wide
        assert 0 < x < 7 and c < h
        ans, fig = n(x), notch(w + 4.2, h, 4.2, c, "x", c, True, f"x + {w}")
        wr = [(any_, "special", (f"Цаасны доод тал $x + {w}$ тул периметр $x$-ээс хамаарна.", f"The lower side of the sheet is $x + {w}$, so the perimeter depends on $x$.")), (none, "special", (f"Периметрийг $x$-ээр илэрхийлээд ${per}$ гэсэн тоотой тэнцүүлээрэй.", f"Write the perimeter in terms of $x$ and set it equal to ${per}$.")), (n(x + w), "halfway", (f"Энэ нь цаасны доод тал, $x + {w}$.", f"That is the lower side of the sheet, $x + {w}$."))]
        ex = (f"Булангаас тэгш өнцөгт тайрахад периметр өөрчлөгдөхгүй. Хэвтээ талуудын нийлбэр $2(x + {w})$, босоо талуудынх $2 \\cdot {h}$ см. $2(x + {w}) + {2*h} = {per}$, эндээс $x = {x}$.", f"Cutting a rectangle from a corner does not change the perimeter. The level sides add up to $2(x + {w})$ and the upright sides to $2 \\cdot {h}$ cm. $2(x + {w}) + {2*h} = {per}$ gives $x = {x}$.")
        chk = [f"Eq(({x}+{w})+{w}+{x}+{h}+({h}-{c})+{c}, {per})"]
    return P(f"Тэгш өнцөгт цааснаас зурагт тасархай зураасаар үзүүлсэн хэсгийг тайрч авав. Хэмжээс нь см-ээр, $0 < x < 7$. Үлдсэн дүрсийн периметр ${per}$ см байх $x$-ийг олоорой. Ийм $x$ бүгд тохирвол «дурын тоо», нэг нь ч тохирохгүй бол «шийдгүй» гэж бичээрэй.", f"The piece shown with a dashed line is cut from a rectangular sheet. The measures are in cm and $0 < x < 7$. Find $x$ so that the perimeter of the figure that is left is ${per}$ cm. Write “any number” if every such $x$ fits and “no solution” if none does.",
             ans, wr, ex, ("Үлдсэн дүрсийн бүх хэвтээ талыг, дараа нь бүх босоо талыг нэмээрэй.", "Add up all the level sides of the figure that is left, then all the upright ones."), chk, fig=fig)


@E_.kind("figure", 3, [(6, 60, (88, 90, 115, 290)), (7, 70, (20, 75, 132, 160)), (8, 64, (143, 205, 215, 305))])
def _(c, top, sums):
    rows = top // c
    fits = lambda s: s % 5 == 0 and 1 < (s // 5 - 1) % c + 1 < c and 1 < (s // 5 - 1) // c + 1 < rows
    good = [s for s in range(5, 5 * top) if fits(s)]
    ok = [s for s in sums if s in good]
    assert len(ok) == 1
    s = ok[0]

    def f(k):
        d = Draw()
        ctr = c + 3
        for j in range(4):
            for i in range(c):
                v = j * c + i + 1
                d.box(i * 1.25, -j, 1.25, 1, v, fill=v in (ctr, ctr - 1, ctr + 1, ctr - c, ctr + c))
        d.text(c * .625, -3.6, "…")
        return d.fig(150)

    def why(t):
        if t % 5:
            return (f"${t}$ тоо $5$-д хуваагдахгүй тул голын тоо бүхэл гарахгүй.", f"${t}$ is not divisible by $5$, so the middle number is not whole.")
        m = t // 5
        col, row = (m - 1) % c + 1, (m - 1) // c + 1
        return (f"Голын тоо ${m}$ болно. Тэр нь хүснэгтийн захад байгаа тул загалмай багтахгүй.", f"The middle number would be ${m}$. It stands at the edge of the table, so the cross does not fit.")
    L = ", ".join(f"${t}$" for t in sums)
    return P(f"$1$-ээс ${top}$ хүртэлх тоог мөр бүрд ${c}$-аар бичжээ. Зурагт эхний $4$ мөр байна. Зурагт будсантай адил загалмайгаар таван тоог бүрхэж, нийлбэрийг нь олно. Дөрвөн сурагч {L} гэсэн нийлбэр гаргажээ. Зөвхөн нэг нь боломжтой. Тэр нийлбэрийг бичээрэй.".replace(f"${c}$-аар", W(c, "ins")), f"The numbers from $1$ to ${top}$ are written ${c}$ in a row. The figure shows the first $4$ rows. A cross like the shaded one covers five numbers, and their sum is found. Four pupils got the sums {L}. Only one of them is possible. Write that sum.",
             n(s), [(n(t), "impossible", why(t)) for t in sums if t != s],
             (f"Голын тоо $n$ бол бусад нь $n - 1$, $n + 1$, $n - {c}$, $n + {c}$. Нийлбэр $5n$. $5n = {s}$ үед $n = {s//5}$, энэ нь захын мөр, баганад ороогүй тул загалмай багтана. Бусад нийлбэрт $n$ бүхэл биш, эсвэл хүснэгтийн захад гарна.", f"If the middle number is $n$, the others are $n - 1$, $n + 1$, $n - {c}$, $n + {c}$, and the sum is $5n$. For $5n = {s}$ we get $n = {s//5}$, which is not at an edge, so the cross fits. For the other sums $n$ is not whole or stands at an edge."),
             ("Голын тоог $n$ гээд нийлбэрийг олоорой. Дараа нь $n$ хүснэгтийн хаана байгааг хараарай.", "Call the middle number $n$ and find the sum. Then see where $n$ stands in the table."),
             [f"Eq({s//5}+{s//5-1}+{s//5+1}+{s//5-c}+{s//5+c}, {s})", f"Mod({s//5}, {c}) > 1", f"{s//5-c} > 0", f"{s//5+c} <= {top}"], fig=f(0))


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Тэнцэтгэл биш ба тэмдэг эргэх дүрэм", "Inequalities and the flip rule"),
          ("Сөрөг тоогоор үржүүлэх, хуваахад тэмдэг эргэнэ. Эцэст нь нөхцөлд тохирох бүхэл тоог авна.", "Multiplying or dividing by a negative number flips the sign. At the end keep the whole numbers that fit."),
          ("Жишилтийг тэнцэтгэл бишээр бичиж бодоод, хамгийн бага эсвэл хамгийн их тохирох тоог олох.", "Write a comparison as an inequality, solve it, and find the least or greatest number that works."),
          ("Аль тал нь их байх ёстойг тогтоогоод бичнэ. Захын утгыг заавал шалгана.", "Decide which side must be larger, write it down, and always check the value at the edge."))


@G_.kind("find-the-mistake", 1, [("-2x \\le 8", "x > -4", "x \\ge -4", -4, lambda t: -2 * t <= 8, lambda t: t > -4, 0), ("3 - x > 5", "x \\le -2", "x < -2", -2, lambda t: 3 - t > 5, lambda t: t <= -2, 1), ("4 - 3x \\ge -11", "x < 5", "x \\le 5", 5, lambda t: 4 - 3 * t >= -11, lambda t: t < 5, 2)])
def _(q, bad, good, r, f, g, i):
    assert [t for t in (Q(j, 4) for j in range(-200, 200)) if f(t) != g(t)] == [r]
    near = r + 1 if i == 0 else r - 1
    v = {0: ("-2 \\cdot (-4) = 8", "8 \\le 8", "Eq(-2*(-4), 8)"), 1: ("3 - (-2) = 5", "5 > 5", "Eq(3-(-2), 5)"), 2: ("4 - 3 \\cdot 5 = -11", "-11 \\ge -11", "Eq(4-3*5, -11)")}[i]
    out = i == 1
    return P(f"Билгүүн ${q}$ тэнцэтгэл бишийг бодоод ${bad}$ гэж хариулав. Энэ хариу зөвхөн нэг тооны хувьд буруу. Тэр тоог бичээрэй.", f"Bilguun solved ${q}$ and answered ${bad}$. This answer is wrong for just one number. Write that number.",
             n(r), [(n(-r), "sign", ("Энэ тоог анхны тэнцэтгэл биш ба Билгүүний хариунд тавьж жишээрэй. Хоёулаа ижил хариу өгнө.", "Put this number into the original inequality and into Bilguun's answer. They agree.")), (n(near), "arith", ("Энэ тоо хоёуланд нь шийд болно.", "This number is a solution of both.")), (n(0), "arith", ("$0$ тооны хувьд Билгүүний хариу анхны тэнцэтгэл биштэй таарна.", "At $0$ Bilguun's answer agrees with the original inequality."))],
             (f"Зөв шийд ${good}$. Ялгаа нь зөвхөн захын тоо ${r}$: ${v[0]}$ тул ${v[1]}$ нь " + ("худал, гэтэл Билгүүн түүнийг оруулжээ." if out else "үнэн, гэтэл Билгүүн түүнийг орхижээ."), f"The correct solution is ${good}$. The only difference is the end point ${r}$: ${v[0]}$, so ${v[1]}$ is " + ("false, but Bilguun included it." if out else "true, but Bilguun left it out.")),
             ("Өөрөө бодоод, хоёр хариуг тоон шулуун дээр жишээрэй.", "Solve it yourself and compare the two answers on a number line."),
             [v[2]])


@G_.kind("figure", 2, [(3,), (4,), (5,)])
def _(r):
    def cells(m):
        w = r * m
        return (m + 2) * (r + 2) - w, w
    m = next(k for k in range(1, 200) if cells(k)[1] > cells(k)[0])
    bd = Q(2 * r + 4, r - 2)
    nc = Q(2 * r, r - 2)
    noc = math.floor(nc) + 1
    tb = math.floor(Q(4, r - 2)) + 1

    def f(k):
        d = Draw()
        x0 = 0
        for t in (1, 2, 3):
            for i in range(t + 2):
                for j in range(r + 2):
                    d.box(x0 + i, j, 1, 1, fill=i in (0, t + 1) or j in (0, r + 1))
            d.text(x0 + (t + 2) / 2, -.9, f"{t}")
            x0 += t + 3.6
        return d.fig(170)
    o, w = lin(2, 2 * r + 4, "n"), f"{r}n"
    st = f"$n > {rat(bd)}$." if r == 3 else f"${lin(r-2, 0, 'n')} > {2*r+4}$, $n > {rat(bd)}$."
    return P("Плиткээр эхний гурван дүрсийг бүтээжээ. Дүрс бүр өмнөхөөсөө нэг баганаар урт болж, ирмэгээр нь будсан плитка тойрно. Хэддүгээр дүрсээс эхлэн цагаан плитка будсан плиткээс олон болох вэ? Дүрсийн дугаарыг бичээрэй.", "The first three figures of a tile pattern are shown. Each figure is one column longer than the one before, with shaded tiles all around the edge. From which figure on are there more white tiles than shaded ones? Write the number of that figure.",
             n(m), [(n(noc), "arith", ("Дөрвөн булангийн плиткийг тоолоогүй байна.", "The four corner tiles were not counted.")), (n(tb), "arith", ("Будсан плиткийн зөвхөн дээд, доод мөрийг тоолжээ.", "This counts only the top and bottom rows of shaded tiles.")), (n(m - 1), "end-point", ("Энэ дүрсэд цагаан плитка будсан плиткээс олон биш. Тоолж үзээрэй.", "In this figure there are not more white tiles than shaded ones. Count them.")), (n(m + 1), "arith", ("Өмнөх дүрсэд ч цагаан нь олон болчихсон.", "There are already more white ones in the figure before."))],
             (f"$n$-р дүрсэд цагаан ${w}$, будсан $2(n + 2) + 2 \\cdot {r} = {o}$ плитка бий. ${w} > {o}$, эндээс {st} Хамгийн бага натурал тоо ${m}$.", f"Figure $n$ has ${w}$ white tiles and $2(n + 2) + 2 \\cdot {r} = {o}$ shaded ones. ${w} > {o}$ gives {st} The least whole number is ${m}$."),
             ("$n$-р дүрсэд цагаан ба будсан плитка тус бүр хэд байхыг $n$-ээр илэрхийлээрэй.", "Write the number of white tiles and of shaded tiles in figure $n$ in terms of $n$."),
             [f"{r*m} > {(m+2)*(r+2)-r*m}", f"{r*(m-1)} <= {(m+1)*(r+2)-r*(m-1)}"], fig=f(0))


@G_.kind("modelling", 2, [(6000, 20, 4500), (8000, 15, 6000), (5000, 30, 4000)])
def _(p, g, q):
    T = g * q
    m = next(k for k in range(1, g) if k * p > T)
    bd = Q(T, p)
    k = lambda v: u(v, "хүн", "people")
    low = math.floor(bd)
    eq = bd.q == 1
    return P(f"Музейн нэг тасалбар ${big(p)}$ төгрөг. ${g}$ ба түүнээс олон тасалбар авбал нэг нь ${big(q)}$ төгрөг болно. ${g}$-д хүрэхгүй хүнтэй бүлэг ч ${g}$ тасалбар авч болно. Бүлэг хамгийн цөөндөө хэдэн хүнтэй байхад ${g}$ тасалбар авах нь хямд тусах вэ?".replace(f"${g}$-д", W(g, "dat")), f"A museum ticket costs ${big(p)}$ tugriks. If you buy ${g}$ or more tickets, each one costs ${big(q)}$ tugriks. A group of fewer than ${g}$ people may also buy ${g}$ tickets. What is the least number of people for which buying ${g}$ tickets is cheaper?",
             k(m), [(k(low), "end-point", ("Ийм тооны хүнд хоёр арга ижил үнэтэй. Хямд биш.", "For this many people both ways cost the same. It is not cheaper.") if eq else (f"${low}$ тасалбар ${big(low*p)}$ төгрөг, энэ нь ${big(T)}$ төгрөгөөс бага.", f"${low}$ tickets cost ${big(low*p)}$ tugriks, which is less than ${big(T)}$.")), (k(g), "arith", (f"${g}$-өөс цөөн хүнтэй байхад ч ашигтай болж эхэлнэ.".replace(f"${g}$-өөс", W(g, "abl")), f"It already pays for fewer than ${g}$ people.")), (k(m + 1), "arith", ("Нэгээр цөөн хүнтэй байхад ч хямд тусна.", "It is already cheaper with one person fewer."))],
             (f"${g}$ тасалбар ${g} \\cdot {big(q)} = {big(T)}$ төгрөг. $n$ хүн тус бүр энгийн тасалбар авбал ${big(p)}n$ төгрөг. ${big(p)}n > {big(T)}$, $n > {dec(bd)}$ тул хамгийн цөөндөө ${m}$ хүн.", f"${g}$ tickets cost ${g} \\cdot {big(q)} = {big(T)}$ tugriks. Ordinary tickets for $n$ people cost ${big(p)}n$ tugriks. ${big(p)}n > {big(T)}$ gives $n > {dec(bd)}$, so at least ${m}$ people."),
             (f"${g}$ тасалбарын нийт үнийг эхлээд олоорой.", f"First find the total price of ${g}$ tickets."),
             [f"{m}*{p} > {g}*{q}", f"{m-1}*{p} <= {g}*{q}", f"{m} < {g}"])


@G_.kind("figure", 3, [((55, 40, 25), 200), ((38, 45, 17), 150), ((90, 84, 46), 300)])
def _(v, N):
    a, rest = v[0], N - sum(v)
    top = max(v[1:])
    m = next(k for k in range(rest + 1) if a + k > top + rest - k)
    assert all(a + m > max(v[1] + y, v[2] + rest - m - y) for y in range(rest - m + 1)) and m <= rest
    o = "B" if v[1] == top else "C"
    maj = N // 2 + 1 - a
    d = Draw()
    z = 5 / max(v)
    for i, t in enumerate(v):
        d.box(i * 2.4, 0, 1.5, t * z, fill=True), d.text(i * 2.4 + .75, t * z + .45, t), d.text(i * 2.4 + .75, -.5, "ABC"[i])
    d.line((-.4, 0), (6.7, 0))
    k = lambda t: u(t, "санал", "votes")
    dd = top + rest - a
    return P(f"Сургуулийн зөвлөлийн сонгуульд нэр дэвшсэн $A$, $B$, $C$ гурван хүнд нийт ${N}$ санал өгчээ. Зурагт одоогоор тоолсон саналыг үзүүлэв. Үлдсэн саналаас $A$ хамгийн цөөндөө хэдийг авбал бусдаасаа олон санал авах нь гарцаагүй болох вэ?", f"In a school election ${N}$ votes were cast for three people, $A$, $B$ and $C$. The figure shows the votes counted so far. What is the least number of the remaining votes that makes it certain that $A$ will have more votes than each of the others?",
             k(m), [(k(maj), "arith", ("Энэ нь бүх саналын талаас олныг авах тоо. Ялахад тэгтэл олон хэрэггүй.", "That would give more than half of all votes. So many are not needed to win.")), (k(m - 1), "end-point", (f"Энэ тохиолдолд үлдсэн бүх санал ${o}$-д очвол ${o}$ нь $A$-аас цөөнгүй саналтай болно.", f"Then, if all the other remaining votes go to ${o}$, ${o}$ has at least as many votes as $A$.")), (k(rest // 2 + 1), "arith", ("Энэ нь зөвхөн үлдсэн саналын талаас олон. Одоо байгаа зөрүүг тооцоогүй.", "That is just over half of the remaining votes. The present difference is left out.")), (k(rest), "halfway", ("Энэ нь үлдсэн бүх санал.", "Those are all the remaining votes."))],
             (f"Үлдсэн санал ${N} - {sum(v)} = {rest}$. $A$ тэдгээрийн $x$-ийг авбал хамгийн муу тохиолдолд бусад нь бүгд ${o}$-д очно: ${a} + x > {top} + ({rest} - x)$. Эндээс $2x > {dd}$, хамгийн бага бүхэл тоо ${m}$.", f"There are ${N} - {sum(v)} = {rest}$ votes left. If $A$ gets $x$ of them, in the worst case all the others go to ${o}$: ${a} + x > {top} + ({rest} - x)$. So $2x > {dd}$, and the least whole number is ${m}$."),
             ("Хамгийн муу тохиолдлыг бодоорой: $A$-гийн аваагүй бүх санал нэг өрсөлдөгчид очно.", "Think of the worst case: all the votes that $A$ does not get go to one rival."),
             [f"{a}+{m} > {top}+{rest}-{m}", f"{a}+{m-1} <= {top}+{rest}-{m-1}"], fig=d.fig(190))


@G_.kind("figure", 3, [(50, 4, ((1, 47), (2, 41), (4, 35), (5, 29), (7, 22), (9, 13))), (80, 6, ((1, 76), (3, 60), (4, 58), (6, 42), (8, 33), (9, 25))), (90, 6, ((1, 82), (2, 80), (4, 65), (5, 61), (7, 47), (9, 38)))])
def _(b, m, pts):
    r = next(k for k in range(1, 100) if b - m * k < 0)
    z = Q(b, m)
    y10 = b - 10 * m
    assert all(abs(b - m * x - y) <= 4 for x, y in pts) and y10 % 10 == 0
    k = lambda t: u(t, "өдөр", "days")
    fig = scatter(pts, (0, 10), (0, 100 if b > 50 else 60), ("өдөр", "days"), ("цас, см", "snow, cm"), 1, 10, lines=[(-m, b)])
    zero = z.q == 1
    return P(f"Хавар уулын цасны зузааныг хэмжиж, цэгүүдэд ойролцоо шулуун татав. Энэ шулуунаар цааш таамаглавал цасны зузаан хэмжиж эхэлснээс хойш хэдэн бүтэн өдрийн дараа анх удаа сөрөг гарах вэ? Тэр өдрөөс загвар утгагүй болно.", f"The depth of the snow on a mountain was measured in spring, and a line was fitted to the points. If the line is continued, after how many whole days from the start of the measuring is the predicted depth negative for the first time? From that day on the model makes no sense.",
             n(r), [(n(r - 1), "end-point", ("Энэ өдөр таамагласан зузаан яг $0$, сөрөг биш.", "On this day the predicted depth is exactly $0$, not negative.") if zero else ("Энэ өдөр таамагласан зузаан эерэг хэвээр байна.", "On this day the predicted depth is still positive.")), (n(10), "arith", (f"$10$ дахь өдөр шулуун ${y10}$ см-ийг заана.", f"On day $10$ the line shows ${y10}$ cm.")), (n(r + 1), "arith", ("Өмнөх өдөр нь ч аль хэдийн сөрөг гарсан.", "It is already negative on the day before."))],
             (f"Шулуун $(0,\\ {b})$, $(10,\\ {y10})$ цэгийг дайрах тул өдөрт ${m}$ см буурна: $y = {b} - {m}x$. ${b} - {m}x < 0$, эндээс $x > {dec(z) if z.q in (1, 2, 4, 5) else rat(z)}$. Хамгийн бага бүхэл тоо ${r}$.", f"The line passes through $(0,\\ {b})$ and $(10,\\ {y10})$, so it falls by ${m}$ cm a day: $y = {b} - {m}x$. ${b} - {m}x < 0$ gives $x > {dec(z) if z.q in (1, 2, 4, 5) else rat(z)}$. The least whole number is ${r}$."),
             ("Шулууны тэгшитгэлийг хоёр захын цэгээс нь гаргаарай.", "Find the equation of the line from its two end points in the figure."),
             [f"{b}-{m}*{r} < 0", f"{b}-{m}*{r-1} >= 0", f"Eq({b}-{m}*10, {y10})"], fig=fig)


@G_.kind("modelling", 3, [(25, Q(3, 10), 600), (40, Q(1, 2), 1000), (50, Q(1), 1500)])
def _(w, e, L):
    r = math.floor(L / (w + e))
    nom = L // w
    assert nom > r and L % w == 0
    k = lambda v: u(v, "шуудай", "sacks")
    return P(f"Гурилын шуудай бүрийн масс ${w}$ кг, байж болох хазайлт нь ${dec(e)}$ кг-аас ихгүй гэж бичжээ. Ачааны лифт ${big(L)}$ кг хүртэл даана. Лифтний даац хэтрэхгүй нь гарцаагүй байхын тулд хамгийн олондоо хэдэн шуудай ачиж болох вэ?", f"The label on each sack of flour says ${w}$ kg, with an error of at most ${dec(e)}$ kg. A goods lift can carry up to ${big(L)}$ kg. What is the greatest number of sacks that is certain not to overload the lift?",
             k(r), [(k(nom), "arith", (f"Шуудай бүр яг ${w}$ кг биш байж болно. Бүгд хамгийн хүнд байвал ${dec(nom*(w+e))}$ кг болно.", f"A sack need not be exactly ${w}$ kg. If all of them are as heavy as possible, that is ${dec(nom*(w+e))}$ kg.")), (k(r - 1), "one-less", ("Нэг шуудай нэмэхэд ч даац хэтрэхгүй.", "One more sack is still certain to be safe.")), (k(nom + 1), "arith", (f"Бүгд яг ${w}$ кг байсан ч лифтний даац хэтэрнэ.", f"Even if every sack is exactly ${w}$ kg, the lift is overloaded."))],
             (f"Хамгийн муу тохиолдолд шуудай бүр ${w} + {dec(e)} = {dec(w+e)}$ кг. ${dec(w+e)}n \\le {big(L)}$ байх ёстой. ${dec(w+e)} \\cdot {r} = {dec(r*(w+e))}$, ${dec(w+e)} \\cdot {r+1} = {dec((r+1)*(w+e))}$ тул хамгийн олондоо ${r}$ шуудай.", f"In the worst case every sack is ${w} + {dec(e)} = {dec(w+e)}$ kg. We need ${dec(w+e)}n \\le {big(L)}$. ${dec(w+e)} \\cdot {r} = {dec(r*(w+e))}$ and ${dec(w+e)} \\cdot {r+1} = {dec((r+1)*(w+e))}$, so at most ${r}$ sacks."),
             ("Шуудай хамгийн ихдээ хэдэн килограмм байж болох вэ?", "How heavy can one sack be at most?"),
             [f"{r}*{S(w+e)} <= {L}", f"{r+1}*{S(w+e)} > {L}"])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("«Ба», «эсвэл»-ээр холбосон нөхцөл", "Conditions joined by “and” and “or”"),
         ("«Ба» үед бүх нөхцөл зэрэг биелнэ. Давхар тэнцэтгэл бишид бага тоог зүүн талд бичнэ.", "With “and” all conditions hold together. In a double inequality write the smaller number on the left."),
         ("Зураг, хэмжилт, өнцгөөс хэд хэдэн нөхцөл гаргаж, тэдгээрийн огтлолцлыг олох.", "Get several conditions from a drawing, a measurement or an angle and find where they overlap."),
         ("Нөхцөл бүрийг тусад нь бодоод тоон шулуун дээр давхцуулна. Захын тоог тусад нь шалгана.", "Solve each condition, lay the answers over each other on a number line, and check the ends separately."))


@G.kind("multi-step", 2, [("2x + 1", 2, 1, 10, 1), ("4x - 3", 4, -3, 50, 10), ("4x", 4, 0, 30, 1)])
def _(t, a, b, r, st):
    lo, hi = r - Q(st, 2), r + Q(st, 2)
    p, q = (lo - b) / a, (hi - b) / a
    wl, wh = Q(r - st - b, a), Q(r + st - b, a)
    f = lambda v: dec(v)
    sq = t == "4x"
    s0 = (f"Квадратын тал $x$ см. Периметрийг нь бүхэл см хүртэл тоймлоход ${r}$ см гарна.", f"The side of a square is $x$ cm. Its perimeter, rounded to the nearest whole centimetre, is ${r}$ cm.") if sq else \
        (f"${t}$ илэрхийллийн утгыг {'бүхэл тоо' if st == 1 else 'аравт'} хүртэл тоймлоход ${r}$ гарна.", f"The value of ${t}$, rounded to the nearest {'integer' if st == 1 else 'ten'}, is ${r}$.")
    return P(f"{s0[0]} Яг голд нь байвал ихэсгэж тоймлоно. $x$-ийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"{s0[1]} A value exactly in the middle is rounded up. Write all possible values of $x$ as a double inequality.",
             bt(p, "\\le", "<", q, f=f), [(bt(p, "\\le", "\\le", q, f=f), "end-point", (f"$x = {f(q)}$ үед {f'${t}$'} яг ${f(hi)}$ болж, ихэсгэж тоймлогдоно.", f"At $x = {f(q)}$ the value of ${t}$ is exactly ${f(hi)}$, and it is rounded up.")), (bt(wl, "\\le", "<", wh, f=f), "arith", (f"Тоймлоход хамгийн ихдээ ${f(Q(st, 2))}$ нэгжээр өөрчлөгдөнө, ${st}$ нэгжээр биш.", f"Rounding changes a value by at most ${f(Q(st, 2))}$, not by ${st}$.")), (bt(p, "<", "\\le", q, f=f), "end-point", ("Хоёр захын тэмдгийг сольжээ. Аль захын утга ихэсгэж тоймлогдохыг хараарай.", "The signs at the two ends are swapped. See which end is rounded up."))],
             (f"${f(lo)} \\le {t} < {f(hi)}$." + (f" Гурван хэсэг{'т' if b < 0 else 'ээс'} ${abs(b)}$-г {'нэмж' if b < 0 else 'хасаж'}, ".replace(f"${abs(b)}$-г", W(abs(b), "acc")) if b else " Гурван хэсгийг ") + f"${a}$-т хуваавал ".replace(f"${a}$-т", W(a, "dat")) + f"{bt(p, chr(92)+'le', '<', q, f=f)}.", f"${f(lo)} \\le {t} < {f(hi)}$." + (f" {'Adding' if b < 0 else 'Subtracting'} ${abs(b)}$ and dividing" if b else " Dividing") + f" all three parts by ${a}$ gives {bt(p, chr(92)+'le', '<', q, f=f)}."),
             (f"Тоймлоход ${r}$ гардаг хамгийн бага тоо хэд вэ?", f"What is the least number that rounds to ${r}$?"),
             [f"Eq({a}*{S(p)}+({b}), {S(lo)})", f"Eq({a}*{S(q)}+({b}), {S(hi)})", f"Eq(floor(({a}*{S(p)}+({b}))/{st}+Rational(1,2)), {r//st})", f"Eq(floor(({a}*{S(q)}+({b}))/{st}+Rational(1,2)), {r//st+1})"])


@G.kind("figure", 2, [((10, 90), (30, 120), 45), ((0, 70), (20, 110), 35), ((20, 100), (0, 80), 30)])
def _(A_, B_, T):
    lo, hi = max(A_[0], B_[0]), min(A_[1], B_[1])

    def f(k):
        d = Draw()
        z = .1
        for i in range(0, 13):
            d.line((i, 0), (i, .25))
            if i % 2 == 0:
                d.text(i, -.55, 10 * i)
            d.line((i, .25), (i, 3.3), dashed=True, color="var(--fg-3)")
        d.line((0, 0), (12, 0))
        for (a, b), y, nm in ((A_, 2.2, ("Ану", "Anu")), (B_, .8, ("Бат", "Bat"))):
            d.box(a * z, y, (b - a) * z, .8, fill=True, color="accent" if y > 2 else "blue"), d.text(-1, y + .4, nm[k])
        d.text(6, -1.35, ("14 цагаас хойших минут", "minutes after 14:00")[k])
        return d.fig(170)
    end = hi - T
    assert lo < end
    return P(f"Зурагт Ану, Бат хоёрын чөлөөт цагийг үзүүлэв. Тэд ${T}$ минутын киног хамт, бүтнээр нь үзнэ. Кино 14:00 цагаас хойш $x$ минутын дараа эхэлнэ. $x$-ийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows when Anu and Bat are free. They want to watch a whole film of ${T}$ minutes together. It starts $x$ minutes after 14:00. Write all possible values of $x$ as a double inequality.",
             bt(lo, "\\le", "\\le", end), [(bt(lo, "\\le", "\\le", hi), "arith", ("Кино дуусах хүртэл хоёулаа чөлөөтэй байх ёстой. Киноны уртыг хасаарай.", "Both must be free until the film ends. Take off the length of the film.")), (bt(min(A_[0], B_[0]), "\\le", "\\le", end), "one-condition", ("Эхлэх үед нэг нь чөлөөтэй биш байна.", "At the start one of them is not free yet.")), (bt(lo, "\\le", "\\le", max(A_[1], B_[1]) - T), "one-condition", ("Кино дуусахаас өмнө нэгнийх нь чөлөөт цаг дуусна.", "The free time of one of them ends before the film does."))],
             (f"Хоёулаа ${lo}$-аас ${hi}$ хүртэл чөлөөтэй. Иймд $x \\ge {lo}$ ба $x + {T} \\le {hi}$, эндээс {bt(lo, chr(92)+'le', chr(92)+'le', end)}.".replace(f"${lo}$-аас", W(lo, "abl")), f"Both are free from ${lo}$ to ${hi}$. So $x \\ge {lo}$ and $x + {T} \\le {hi}$, which gives {bt(lo, chr(92)+'le', chr(92)+'le', end)}."),
             ("Кино эхлэх, дуусах хоёр мөчид хоёулаа чөлөөтэй байх ёстой.", "Both must be free when the film starts and when it ends."),
             [f"Eq({end}+{T}, {hi})", f"Eq({lo}, Max({A_[0]}, {B_[0]}))", f"Eq({hi}, Min({A_[1]}, {B_[1]}))"], fig=two(f))


def scales(rows):
    """Tilted scales, one above the other. rows: (left boxes, left kg, right boxes, right kg, +1 when the left pan is lower)."""
    def f(k):
        d = Draw()
        for r, (p, q, s, t, up) in enumerate(rows):
            y0 = -5.6 * r
            dy = .55 * up
            d.line((-4, y0 - dy), (4, y0 + dy)), d.line((0, y0), (0, y0 - 3.1)), d.line((-1.1, y0 - 3.1), (1.1, y0 - 3.1))
            for x, y, m, w in ((-4, y0 - dy, p, q), (4, y0 + dy, s, t)):
                yp = y - 2.3
                d.line((x, y), (x - 2.2, yp)), d.line((x, y), (x + 2.2, yp)), d.line((x - 2.7, yp), (x + 2.7, yp))
                ws = [(.75, "x")] * m + ([(1.7, f"{w} {('кг', 'kg')[k]}")] if w else [])
                x1 = x - sum(a for a, _ in ws) / 2
                for a, lab in ws:
                    d.box(x1, yp, a, .8, lab, fill=lab == "x")
                    x1 += a
        return d.fig(270)
    return two(f)


@G.kind("figure", 2, [((3, 0, 1, 9), (2, 0, 0, 11)), ((4, 0, 1, 20), (3, 0, 1, 15)), ((2, 0, 0, 17), (3, 0, 1, 19))])
def _(a, b):
    f = lambda r, x: (r[0] * x + r[1]) - (r[2] * x + r[3])
    L = [x for x in range(1, 200) if f(a, x) > 0 and f(b, x) < 0]
    assert len(L) == 1
    x = L[0]
    lo, hi = Q(a[3] - a[1], a[0] - a[2]), Q(b[3] - b[1], b[0] - b[2])
    k = lambda v: u(v, "кг", "kg")
    e = lambda r: (lin(r[0], r[1]), lin(r[2], r[3]))
    sh = lambda v: rat(v) if v.q not in (2, 5) else dec(v)
    return P("Дээд ба доод зурагт хоёр жинлүүр байна. Хайрцаг бүрийн масс ижил, $x$ нь бүхэл тоотой килограмм. Нэг хайрцаг хэдэн килограмм бэ?", "The figure shows two scales, one above the other. All the boxes have the same mass, and $x$ is a whole number of kilograms. How many kilograms is one box?",
             k(x), [(k(x - 1), "one-condition", ("Ийм масстай бол дээд жинлүүр зурагт үзүүлснээр хазайхгүй.", "With this mass the upper scale would not tilt as shown.")), (k(x + 1), "one-condition", ("Ийм масстай бол доод жинлүүр зурагт үзүүлснээр хазайхгүй.", "With this mass the lower scale would not tilt as shown.")), (k(lo) if lo.q in (1, 2, 5) else (f"{n(lo)} кг", f"{n(lo)} kg"), "arith", ("Дээд жинлүүрийг тэнцвэртэй гэж үзжээ. Зүүн тавган дээрх нь хүнд байна.", "This treats the upper scale as balanced. The left pan is heavier."))],
             (f"Дээд жинлүүр: ${e(a)[0]} > {e(a)[1]}$, эндээс $x > {sh(lo)}$. Доод жинлүүр: ${e(b)[0]} < {e(b)[1]}$, эндээс $x < {sh(hi)}$. Энэ завсарт ганц бүхэл тоо ${x}$ бий.", f"Upper scale: ${e(a)[0]} > {e(a)[1]}$, so $x > {sh(lo)}$. Lower scale: ${e(b)[0]} < {e(b)[1]}$, so $x < {sh(hi)}$. The only integer in between is ${x}$."),
             ("Доошилсон тавган дээрх ачаа хүнд. Жинлүүр бүрээс нэг тэнцэтгэл биш гаргаарай.", "The pan that is lower holds the heavier load. Write one inequality from each scale."),
             [f"{a[0]*x+a[1]} > {a[2]*x+a[3]}", f"{b[0]*x+b[1]} < {b[2]*x+b[3]}", f"{f(a, x-1)} <= 0", f"{f(b, x+1)} >= 0"], fig=scales([(*a, 1), (*b, -1)]))


@G.kind("figure", 3, [((2, 0), (1, 24), "acute", (22, 45)), ((2, 0), (3, -15), "obtuse", (5, 21)), ((3, 0), (1, 20), "acute", (Q(35, 2), 30))])
def _(p, q, kind, r):
    ok = lambda x: (lambda a, b: a > 0 and b > 0 and 180 - a - b > 0 and (max(a, b, 180 - a - b) < 90 if kind == "acute" else 180 - a - b > 90))(p[0] * x + p[1], q[0] * x + q[1])
    assert all(ok(Q(j, 4)) == (r[0] < Q(j, 4) < r[1]) for j in range(-400, 800))
    a, b = 58, 52
    if kind == "obtuse":
        a, b = 28, 34
    lab = [lin(*t).replace("-", "−") for t in (p, q)]
    lab = [f"({t})°" if " " in t else f"{t}°" for t in lab]
    fig = triangle(a, b, *lab)
    f = lambda v: dec(v)
    b_ = lambda u_, v: bt(u_, "<", "<", v, f=f)
    third = (p[0] + q[0], 180 - p[1] - q[1])
    T = f"{third[1]} - {third[0]}x"
    zero = Q(third[1], third[0])
    pa, pb = Q(90 - p[1], p[0]), Q(90 - q[1], q[0])
    if kind == "acute":
        s = ("$ABC$ гурвалжны бүх өнцөг хурц", "every angle of the triangle $ABC$ is acute")
        wr = [(b_(0, r[1]), "one-condition", ("$C$ өнцөг ч хурц байх ёстой. Жижиг $x$-д тэр нь мохоо болно.", "Angle $C$ must be acute too. For small $x$ it is obtuse.")), (b_(r[0], min(zero, max(pa, pb))), "one-condition", ("Зурагт тэмдэглэсэн хоёр өнцөг хоёулаа $90^\\circ$-аас бага байх ёстой.", "Both of the angles marked in the figure must be less than $90^\\circ$.")), (b_(0, zero), "one-condition", ("Энэ нь зөвхөн гурвалжин байх нөхцөл.", "That is only the condition for a triangle to exist."))]
        ex = lambda k: f"${lin(*p)} < 90$, ${lin(*q)} < 90$, $C$: ${T} < 90$. " + ("Эдгээрээс", "These give")[k] + f" $x < {f(pa)}$, $x < {f(pb)}$, $x > {f(r[0])}$. " + (f"Гурвууланг зэрэг хангах завсар {b_(*r)}.", f"All three hold for {b_(*r)}.")[k]
    else:
        s = ("$ABC$ гурвалжны $C$ өнцөг мохоо", "angle $C$ of the triangle $ABC$ is obtuse")
        wr = [(b_(0, r[1]), "one-condition", ("$B$ өнцөг эерэг байх ёстой.", "Angle $B$ must be positive.")), (b_(r[0], zero), "one-condition", ("Энэ нь зөвхөн гурвалжин байх нөхцөл. $C$ өнцөг $90^\\circ$-аас их байх ёстой.", "That is only the condition for a triangle to exist. Angle $C$ must be more than $90^\\circ$.")), (b_(r[1], zero), "reversed", ("Энэ завсарт $C$ өнцөг $90^\\circ$-аас бага.", "In this range angle $C$ is less than $90^\\circ$."))]
        ex = lambda k: f"$C$: ${T} > 90$, " + ("эндээс", "so")[k] + f" $x < {f(r[1])}$. " + (f"$A$ ба $B$ эерэг байх ёстой: ${lin(*p)} > 0$, ${lin(*q)} > 0$, эндээс $x > {f(r[0])}$. Иймд {b_(*r)}.", f"$A$ and $B$ must be positive: ${lin(*p)} > 0$ and ${lin(*q)} > 0$ give $x > {f(r[0])}$. So {b_(*r)}.")[k]
    return P(f"{s[0]} байх $x$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй. Зураг масштабгүй.", f"Write as a double inequality all values of $x$ for which {s[1]}. The figure is not to scale.",
             b_(*r), wr, (ex(0), ex(1)),
             ("$C$ өнцгийг $x$-ээр илэрхийлээрэй. Гурвалжны өнцгүүдийн нийлбэр $180^\\circ$.", "Write angle $C$ in terms of $x$. The angles of a triangle add up to $180^\\circ$."),
             [f"Eq(180-({p[0]}*x+({p[1]}))-({q[0]}*x+({q[1]}))-({third[1]}-{third[0]}*x), 0)", f"Eq({third[1]}-{third[0]}*{S(r[0] if kind == 'acute' else r[1])}, 90)", f"Eq({S(min(pa, pb) if kind == 'acute' else Q(-q[1], q[0]))}, {S(r[1] if kind == 'acute' else r[0])})"], fig=fig)


@G.kind("reverse", 3, [("3x + 7", 3, 7, "len", 4), ("5 - 2x", -2, 5, "gap", 18), ("\\frac{x}{3} - 1", Q(1, 3), -1, "len", 12)])
def _(t, m, c, how, v):
    m, v = Q(m), Q(v)
    r = abs(m) * v if how == "len" else v / abs(m)
    f = lambda z: n(z)
    lo, hi = Q(1), Q(1) + (r if how == "len" else v)
    ends = sorted(((lo - c) / m, (hi - c) / m))
    if how == "len":
        s = (f"$a < {t} < b$ давхар тэнцэтгэл бишийн шийд нь тоон шулуун дээр ${v}$ нэгж урттай завсар. $b - a$ ялгаврыг олоорой.", f"The solutions of $a < {t} < b$ form an interval ${v}$ units long on the number line. Find $b - a$.")
        wr = [(f(v), "arith", (f"$x$ нэгээр өөрчлөгдөхөд ${t}$ нэгээр өөрчлөгдөхгүй. $x$-ийн коэффициентийг хараарай.", f"${t}$ does not change by the same amount as $x$. Look at the coefficient of $x$.")), (f(v / abs(m)), "arith", ("Үржүүлэхийн оронд хуваажээ.", "This divides where it should multiply.") if m > 1 else ("Хуваахын оронд үржүүлжээ.", "This multiplies where it should divide.")), (f(abs(m) * v + c), "arith", ("Тогтмол тоо хоёр захыг хоёуланг нь ижил зөөнө. Уртад нөлөөлөхгүй.", "The constant moves both ends equally. It does not affect the length."))]
        ex = (f"$x$ завсрын нэг захаас нөгөө хүртэл ${v}$ нэгж явахад ${t}$ нь ${rat(abs(m))} \\cdot {v} = {rat(r)}$ нэгжээр өөрчлөгдөнө. Иймд $b - a = {rat(r)}$.", f"When $x$ goes ${v}$ units, from one end of the interval to the other, ${t}$ changes by ${rat(abs(m))} \\cdot {v} = {rat(r)}$. So $b - a = {rat(r)}$.")
    else:
        s = (f"$a < {t} < b$ давхар тэнцэтгэл бишид $b - a = {v}$. Шийд нь тоон шулуун дээр хэдэн нэгж урттай завсар вэ?", f"In the double inequality $a < {t} < b$ we have $b - a = {v}$. How many units long is the interval of its solutions on the number line?")
        wr = [(f(v), "arith", ("$x$ нэгээр өөрчлөгдөхөд илэрхийлэл $2$ нэгжээр өөрчлөгдөнө.", "When $x$ changes by one, the expression changes by $2$.")), (f(v * abs(m)), "arith", ("Хуваахын оронд үржүүлжээ.", "This multiplies where it should divide.")), (f(-r), "sign", ("Урт сөрөг байж болохгүй. Сөрөг тоонд хуваахад хоёр зах байраа солино.", "A length cannot be negative. Dividing by a negative number swaps the ends."))]
        ex = (f"Гурван хэсгээс $5$-ыг хасаад $-2$-т хуваахад тэмдгүүд эргэж, захууд байраа солино. Хоорондын зай $\\frac{{{v}}}{{2}} = {rat(r)}$ болно.", f"After subtracting $5$ and dividing by $-2$ the signs flip and the ends change places. The distance between them becomes $\\frac{{{v}}}{{2}} = {rat(r)}$.")
    return P(*s, f(r), wr, ex, ("$a$-д дурын тоо тавьж нэг жишээ бодоод үзээрэй.", "Put any number for $a$ and work out one example."),
             [f"Eq({S(ends[1])}-({S(ends[0])}), {S(Q(v) if how == 'len' else r)})", f"Eq({S(hi)}-({S(lo)}), {S(r if how == 'len' else Q(v))})"])


TRUE = [(3, "гурав", "three", [("x > 3", "x>3"), ("x < 9", "x<9"), ("x > 8", "x>8"), ("x \\le 4", "x<=4")]),
        (3, "гурав", "three", [("x \\ge 7", "x>=7"), ("x < 12", "x<12"), ("x < 8", "x<8"), ("x > 20", "x>20")]),
        (1, "нэг", "one", [("x \\le 3", "x<=3"), ("x < 3", "x<3"), ("x > 3", "x>3"), ("2x > 7", "2*x>7")])]


@G.kind("figure", 3, [0, 1, 2])
def _(i):
    k, km, ke, T = TRUE[i]
    cnt = lambda x: sum(eval(e, {"x": x}) for _, e in T)
    L = [x for x in range(-60, 61) if cnt(x) == k]
    assert len(L) == 1
    x = L[0]
    say = lambda w: (f"$x = {w}$ үед өгүүлбэрүүдийн ${cnt(w)}$ нь үнэн.", f"At $x = {w}$ the number of true statements is ${cnt(w)}$.")
    tr = ", ".join(f"${t}$" for t, e in T if eval(e, {"x": x}))
    fl = ", ".join(f"${t}$" for t, e in T if not eval(e, {"x": x}))
    rows = [[f"${'ABCD'[j]}$", f"${t}$"] for j, (t, _) in enumerate(T)]
    oth = [w for w in (x - 1, x + 1, x + 4, x + 5) if w != x]
    return P(f"$x$ нь бүхэл тоо. Хүснэгтийн дөрвөн өгүүлбэрийн яг ${k}$ нь үнэн.{table(['Нэр', 'Өгүүлбэр'], rows)}$x$-ийг олоорой.", f"$x$ is an integer. Exactly ${k}$ of the four statements in the table {'is' if k == 1 else 'are'} true.{table(['Name', 'Statement'], rows)}Find $x$.",
             xs(x), [(xs(w), "count", say(w)) for w in oth],
             (f"$x = {x}$ үед үнэн нь: {tr}. Худал нь: {fl}. Тоон шулууны бусад хэсэгт үнэн өгүүлбэрийн тоо ${k}$ гарахгүй.", f"At $x = {x}$ true: {tr}; false: {fl}. Everywhere else on the number line the number of true statements is not ${k}$."),
             ("Захын тоонуудаар тоон шулууныг хэсэглээд, хэсэг бүрд үнэн өгүүлбэрийг тоолоорой.", "Cut the number line at the end points and count the true statements in each piece."),
             [f"Eq({'+'.join(str(int(eval(e, {'x': x}))) for _, e in T)}, {k})"] + [("" if eval(e, {"x": x}) else "Not") + f"({e.replace('x', f'Integer({x})')})" for _, e in T])


# ---------------------------------------------------------------- H
H_ = Part("H", 3, ("Абсолют утга бол зай", "Absolute value is a distance"),
          ("$|x - a|$ нь $x$ ба $a$ хоёрын хоорондох зай. Зай бага бол нэг завсар, их бол хоёр хэсэг гарна.", "$|x - a|$ is the distance between $x$ and $a$. A small distance gives one interval, a large one gives two pieces."),
          ("Зай, хэмжилтийн алдаа, тусгалыг абсолют утгаар бичиж, хоёр тохиолдлыг нь бодох.", "Write distances, errors of measurement and reflections with absolute values and solve both cases."),
          ("$|A| = b$ бол $A = b$ эсвэл $A = -b$. $|A| \\le b$ бол $-b \\le A \\le b$.", "$|A| = b$ means $A = b$ or $A = -b$. $|A| \\le b$ means $-b \\le A \\le b$."))


@H_.kind("figure", 2, [(3, 10, (-3, 5)), (-1, 14, (-4, 3)), (5, 9, (0, 7))])
def _(m, d, r):
    h = Q(d, 2)
    a, b = m + h, m - h
    return P(f"Тоон шулуун дээрх $x$ тоог $M$ цэгийн нөгөө талд, түүнээс ижил зайд тусгав. $x$ ба түүний дүрсийн хоорондох зай ${d}$ нэгж. $x$-ийн боломжит бүх утгыг олоорой.", f"On the number line the number $x$ is reflected in the point $M$: its image is on the other side, equally far away. The distance between $x$ and its image is ${d}$ units. Find all possible values of $x$.",
             xs(b, a), [(xs(m - d, m + d), "arith", (f"${d}$ нь $M$ хүртэлх зай биш, $x$-ээс дүрс хүртэлх бүтэн зай.", f"${d}$ is not the distance to $M$. It is the whole distance from $x$ to the image.")), (xs(a), "one-side", ("$x$ нь $M$-ийн зүүн талд ч байж болно.", "$x$ may also lie to the left of $M$.")), (xs(-h, h), "arith", ("Энэ нь $M$ цэг $0$ дээр байх үеийн хариу.", "That would be the answer if $M$ were at $0$."))],
             (f"$M$ нь ${m}$ дээр байна. $x$-ээс $M$ хүртэлх зай ${d}$-ийн тал: $2|x {sg(-m)}| = {d}$, $|x {sg(-m)}| = {dec(h)}$. Иймд {xs(b, a)}.".replace(f"${d}$-ийн", W(d, "gen")), f"$M$ is at ${m}$. The distance from $x$ to $M$ is half of ${d}$: $2|x {sg(-m)}| = {d}$, so $|x {sg(-m)}| = {dec(h)}$. This gives {xs(b, a)}."),
             ("$M$ цэг нь $x$ ба түүний дүрсийн яг дунд байна.", "$M$ is exactly in the middle between $x$ and its image."),
             [f"Eq(Abs({S(v)}-(2*({m})-({S(v)}))), {d})" for v in (a, b)], fig=nline(r[0], r[1], 1, [("M", m)]))


@H_.kind("reverse", 3, [((40, 47, 55), (3, 4, 12)), ((60, 68, 75), (2, 6, 9)), ((25, 31, 44), (3, 9, 10))])
def _(g, e):
    fit = [x for x in range(0, 200) if sorted(abs(x - t) for t in g) == sorted(e)]
    assert len(fit) == 1
    x = fit[0]
    near = sorted({t + s * k for t in g for k in e for s in (1, -1)} - {x}, key=lambda v: (abs(v - x), v))[:4]
    say = lambda v: (f"Хариу ${v}$ бол алдаанууд " + ", ".join(f"${abs(v-t)}$" for t in g) + " болно.", f"With ${v}$ buttons the errors would be " + ", ".join(f"${abs(v-t)}$" for t in g) + ".")
    k = lambda v: u(v, "товч", "buttons")
    names = [("Ану", "Anu"), ("Бат", "Bat"), ("Сараа", "Saraa")]
    return P(f"Саванд байгаа товчийг Ану ${g[0]}$, Бат ${g[1]}$, Сараа ${g[2]}$ гэж таажээ. Нэгнийх нь таамаг жинхэнэ тооноос ${e[0]}$-ээр, нөгөөгийнх нь ${e[1]}$-ээр, гурав дахийнх нь ${e[2]}$-оор зөрсөн. Аль нь хэнийх болохыг мэдэхгүй. Саванд хэдэн товч байгаа вэ?".replace(f"${e[0]}$-ээр", W(e[0], "ins")).replace(f"${e[1]}$-ээр", W(e[1], "ins")).replace(f"${e[2]}$-оор", W(e[2], "ins")), f"Anu, Bat and Saraa guessed that a jar holds ${g[0]}$, ${g[1]}$ and ${g[2]}$ buttons. One guess is off by ${e[0]}$, another by ${e[1]}$ and the third by ${e[2]}$, but we do not know which is which. How many buttons are in the jar?",
             k(x), [(k(v), "arith", say(v)) for v in near],
             (f"Жинхэнэ тоог $x$ гэе. $|x - {g[0]}|$, $|x - {g[1]}|$, $|x - {g[2]}|$ нь ямар нэг дарааллаар ${e[0]}$, ${e[1]}$, ${e[2]}$. $|x - {g[2]}| = {abs(x-g[2])}$ гэвэл $x = {x}$ эсвэл $x = {2*g[2]-x}$. $x = {x}$ үед бусад алдаа ${abs(x-g[0])}$, ${abs(x-g[1])}$ болж таарна. Бусад тохиолдлыг мөн ингэж шалгахад нэг нь ч таарахгүй.", f"Let the real number be $x$. Then $|x - {g[0]}|$, $|x - {g[1]}|$, $|x - {g[2]}|$ are ${e[0]}$, ${e[1]}$, ${e[2]}$ in some order. If $|x - {g[2]}| = {abs(x-g[2])}$, then $x = {x}$ or $x = {2*g[2]-x}$. At $x = {x}$ the other errors are ${abs(x-g[0])}$ and ${abs(x-g[1])}$, which fits. Checked in the same way, no other case fits."),
             ("Нэг таамгийн алдааг тогтоовол $x$ хоёр л утга авна. Хоёуланг нь бусад таамгаар шалгаарай.", "Fix the error of one guess: then $x$ has only two values. Test both with the other guesses."),
             [f"Eq(Abs({x}-{t}), {abs(x-t)})" for t in g] + [f"Eq({'+'.join(str(abs(x-t)) for t in g)}, {sum(e)})"])


@H_.kind("figure", 3, [(4, (-1, 7, 10), "<", (-2, 11)), (-1, (-5, 2, 4), "<", (-6, 5)), (2, (-1, 4, 7), "\\le", (-2, 8))])
def _(c, p, s, r):
    da, db, dc = (abs(t - c) for t in p)
    lo, hi = max(da, db), dc
    assert lo < hi
    l, h = ("<", "\\le") if s == "<" else ("\\le", "<")
    k = lambda a, x, y, b: bt(a, x, y, b, "r")
    A_ = f"|x {sg(-c)}|"
    return P(f"$A$, $B$ цэгт харгалзах тоо ${A_} {s} r$ тэнцэтгэл бишийн шийд, харин $C$-д харгалзах тоо шийд биш. $r$-ийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The numbers at $A$ and $B$ are solutions of ${A_} {s} r$, but the number at $C$ is not. Write all possible values of $r$ as a double inequality.",
             k(lo, l, h, hi), [(k(lo, h, l, hi), "end-point", (f"Захын хоёр утгыг шалгаарай: $r = {lo}$ үед $A$ шийд болох уу? $r = {hi}$ үед $C$ шийд болох уу?", f"Check both ends: is $A$ a solution when $r = {lo}$? Is $C$ a solution when $r = {hi}$?")), (k(lo, "<", "<", hi), "end-point"), (k(min(da, db), l, h, hi), "one-condition", ("$A$, $B$ хоёул орох ёстой тул холынх нь зайг авна.", "Both $A$ and $B$ must be inside, so take the farther one."))],
             (f"${rat(c)}$ тооноос $A$ хүртэл ${da}$, $B$ хүртэл ${db}$, $C$ хүртэл ${dc}$ нэгж. $A$ ба $B$ шийд байхын тулд ${lo} {s} r$. $C$ шийд биш байхын тулд $r {h} {hi}$. Иймд {k(lo, l, h, hi)}.", f"From ${rat(c)}$ it is ${da}$ units to $A$, ${db}$ to $B$ and ${dc}$ to $C$. $A$ and $B$ are solutions when ${lo} {s} r$. $C$ is not a solution when $r {h} {hi}$. So {k(lo, l, h, hi)}."),
             (f"Цэг бүрээс ${rat(c)}$ хүртэлх зайг олоорой.", f"Find how far each point is from ${rat(c)}$."),
             [f"Eq(Max(Abs({p[0]}-({c})), Abs({p[1]}-({c}))), {lo})", f"Eq(Abs({p[2]}-({c})), {hi})"], fig=nline(r[0], r[1], 1, list(zip("ABC", p))))


@H_.kind("modelling", 3, [(Q(20), Q("20.3"), 1), (Q(35), Q("35.5"), 1), (Q(50), Q("50.6"), 2)])
def _(d, h, k):
    t = (h - d) / (1 + k)
    gap = h - d
    c = lambda v: u(v, "мм", "mm")
    T = "t" if k == 1 else f"{k}t"
    return P(f"Голын диаметр $d$ нь $|d - {dec(d)}| \\le t$, нүхний диаметр $D$ нь $|D - {dec(h)}| \\le {T}$ нөхцөлийг хангана. Хэмжээс нь мм-ээр. $d \\le D$ бол гол нүхэнд орно. Гол бүр нүх бүрд заавал ордог байх $t$-ийн хамгийн их утгыг олоорой.", f"The diameter $d$ of a rod satisfies $|d - {dec(d)}| \\le t$, and the diameter $D$ of a hole satisfies $|D - {dec(h)}| \\le {T}$, in mm. A rod goes into a hole if $d \\le D$. Find the greatest $t$ for which every rod is certain to go into every hole.",
             c(t), [(c(gap), "arith", ("Зөвхөн нэг хэмжээ зөрж болно гэж үзжээ. Гол зузаан, нүх нарийн зэрэг байж болно.", "This lets only one size be off. The rod can be thick and the hole narrow at the same time.")), (c(gap / (2 * (1 + k))), "arith", ("Үүнээс их $t$ ч тохирно.", "A larger $t$ still works.")), (c(gap * 2), "arith", ("Ийм $t$ үед хамгийн зузаан гол хамгийн нарийн нүхэнд орохгүй.", "With this $t$ the thickest rod does not go into the narrowest hole."))],
             (f"Хамгийн зузаан гол ${dec(d)} + t$, хамгийн нарийн нүх ${dec(h)} - {T}$. ${dec(d)} + t \\le {dec(h)} - {T}$, эндээс ${lin(1+k, 0, 't')} \\le {dec(gap)}$, $t \\le {dec(t)}$.", f"The thickest rod is ${dec(d)} + t$ and the narrowest hole is ${dec(h)} - {T}$. ${dec(d)} + t \\le {dec(h)} - {T}$ gives ${lin(1+k, 0, 't')} \\le {dec(gap)}$, so $t \\le {dec(t)}$."),
             ("Хамгийн муу тохиолдол: гол хамгийн зузаан, нүх хамгийн нарийн.", "The worst case: the thickest rod and the narrowest hole."),
             [f"Eq({S(d)}+{S(t)}, {S(h)}-{k}*{S(t)})"])


@H_.kind("explain", 3, [("x - 5", 1, -5, "эерэг", "positive", 5), ("2x - 14", 2, -14, "эерэг", "positive", 14), ("3x + 12", 3, 12, "сөрөг", "negative", 12)])
def _(t, a, b, mn, en, L):
    sols = lambda k: [Q(k - b, a), Q(-k - b, a)]
    pos = en == "positive"
    good = lambda k: k > 0 and all((v > 0) == pos and v != 0 for v in sols(k))
    assert all(good(Q(j, 4)) == (0 < Q(j, 4) < L) for j in range(-40, 120))
    c = Q(-b, a)
    return P(f"$|{t}| = k$ тэгшитгэл яг хоёр шийдтэй, хоёулаа {mn} тоо. $k$-ийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The equation $|{t}| = k$ has exactly two solutions, and both are {en}. Write all possible values of $k$ as a double inequality.",
             bt(0, "<", "<", L, "k"), [(bt(0, "<", "\\le", L, "k"), "end-point", (f"$k = {L}$ үед нэг шийд нь $0$ болно. $0$ нь {mn} тоо биш.", f"At $k = {L}$ one solution is $0$, and $0$ is not {en}.")), (bt(0, "\\le", "<", L, "k"), "end-point", ("$k = 0$ үед ганц шийдтэй.", "At $k = 0$ there is only one solution.")), (bt(-L, "<", "<", L, "k"), "sign", ("Зай сөрөг байж болохгүй. $k < 0$ бол шийдгүй.", "A distance cannot be negative. For $k < 0$ there is no solution.")), (f"$k > {L}$", "reversed", ("Тэгвэл хоёр шийд $0$-ийн хоёр талд байрлана.", "Then the two solutions lie on opposite sides of $0$."))],
             (f"Хоёр шийд байхын тулд $k > 0$. Шийдүүд нь ${rat(c)}$ тооны хоёр талд ижил зайд байрлах тул $0$-д ойр шийд нь $0$-д хүрэх ёсгүй. $x = 0$ үед $|{b}| = {L}$ тул $k < {L}$.", f"Two solutions need $k > 0$. They lie equally far on both sides of ${rat(c)}$, and the one nearer to $0$ must not reach $0$. At $x = 0$ the left side is $|{b}| = {L}$, so $k < {L}$."),
             ("$k$ ихсэхэд хоёр шийд бие биеэсээ холдоно. Аль нь $0$-д түрүүлж хүрэх вэ? Тэр үед $k$ хэд вэ?", "As $k$ grows the two solutions move apart. What is $k$ when one of them reaches $0$?"),
             [f"Eq(Abs({b}), {L})", *[f"{S(v)} {'>' if pos else '<'} 0" for k in (Q(1, 2), L - Q(1, 2)) for v in sols(k)], f"{S(min(sols(L + 1)))} < 0", f"{S(max(sols(L + 1)))} > 0"])


@H_.kind("figure", 3, [(2, 5, 10, 4, "only"), (3, 6, 11, 5, "both"), (1, 4, 12, 3, "none")])
def _(a, ra, b, rb, how):
    A0, A1, B0, B1 = a - ra, a + ra, b - rb, b + rb
    s = {"only": ("$A$-гийн дохио хүрдэг, $B$-гийнх хүрдэггүй", "with a signal from $A$ but not from $B$"), "both": ("хоёр антенны дохио хоёулаа хүрдэг", "with a signal from both masts"), "none": ("$A$ ба $B$-гийн хооронд, аль ч антенны дохио хүрдэггүй", "between $A$ and $B$ with no signal from either mast")}[how]
    if how == "only":
        assert B0 < A1 < B1
        ans = bt(A0, "\\le", "<", B0)
        wr = [(bt(A0, "\\le", "\\le", A1), "one-condition", ("$B$-гийн дохио хүрдэг хэсгийг хасаагүй байна.", "The part with a signal from $B$ was not taken away.")), (bt(A0, "\\le", "\\le", B0), "end-point", (f"$x = {B0}$ цэгт $B$-гийн дохио хүрнэ.", f"At $x = {B0}$ there is a signal from $B$.")), (bt(B0, "\\le", "\\le", A1), "swapped", ("Тэнд хоёр антенны дохио хоёулаа хүрнэ.", "Both signals reach that part."))]
        ex = (f"$|x {sg(-a)}| \\le {ra}$ ба $|x {sg(-b)}| > {rb}$. Эхнийх нь {bt(A0, chr(92)+'le', chr(92)+'le', A1)}, хоёр дахь нь $x < {B0}$ эсвэл $x > {B1}$. Огтлолцол нь {ans}.", f"$|x {sg(-a)}| \\le {ra}$ and $|x {sg(-b)}| > {rb}$. The first gives {bt(A0, chr(92)+'le', chr(92)+'le', A1)}, the second $x < {B0}$ or $x > {B1}$. Together they give {ans}.")
    elif how == "both":
        assert A0 < B0 < A1 < B1
        ans = bt(B0, "\\le", "\\le", A1)
        wr = [(bt(A0, "\\le", "\\le", B1), "one-condition", ("Энэ хэсэгт ядаж нэг антенны дохио хүрнэ. Хоёулаа хүрэх хэсгийг асуусан.", "At least one signal reaches that part. The question asks for both.")), (bt(a, "\\le", "\\le", b), "arith", ("Энэ нь хоёр антенны хоорондох бүх зам.", "That is the whole road between the masts.")), (bt(B0, "<", "<", A1), "end-point", ("Захын цэгүүдэд дохио хүрсэн хэвээр байна.", "At the end points there is still a signal."))]
        ex = (f"$|x {sg(-a)}| \\le {ra}$ ба $|x {sg(-b)}| \\le {rb}$. Эхнийх нь {bt(A0, chr(92)+'le', chr(92)+'le', A1)}, хоёр дахь нь {bt(B0, chr(92)+'le', chr(92)+'le', B1)}. Огтлолцол нь {ans}.", f"$|x {sg(-a)}| \\le {ra}$ and $|x {sg(-b)}| \\le {rb}$. The first gives {bt(A0, chr(92)+'le', chr(92)+'le', A1)}, the second {bt(B0, chr(92)+'le', chr(92)+'le', B1)}. Together they give {ans}.")
    else:
        assert A1 < B0
        ans = bt(A1, "<", "<", B0)
        wr = [(bt(A1, "\\le", "\\le", B0), "end-point", ("Захын цэгүүдэд дохио хүрсэн хэвээр байна.", "At the end points there is still a signal.")), (bt(a, "<", "<", b), "arith", ("Энэ нь хоёр антенны хоорондох бүх зам.", "That is the whole road between the masts.")), (bt(ra, "<", "<", b - rb), "arith", (f"Зайг $0$-ээс биш, $A$-гаас тооцоорой.", "Measure the distance from $A$, not from $0$."))]
        ex = (f"$|x {sg(-a)}| > {ra}$ ба $|x {sg(-b)}| > {rb}$. $A$-гийн баруун талд $x > {A1}$, $B$-гийн зүүн талд $x < {B0}$. Иймд {ans}.", f"$|x {sg(-a)}| > {ra}$ and $|x {sg(-b)}| > {rb}$. To the right of $A$ this means $x > {A1}$, to the left of $B$ it means $x < {B0}$. So {ans}.")
    return P(f"Шулуун замыг тоон шулуунаар дүрслэв, нэгж нь $1$ км. Зам хоёр тийш цааш үргэлжилнэ. $A$ антенны дохио ${ra}$ км хүртэл, $B$ антенных ${rb}$ км хүртэл хүрнэ. Захын цэгт ч дохио хүрнэ. {s[0][0].upper() + s[0][1:] if s[0][0] != '$' else s[0]} бүх $x$ цэгийг давхар тэнцэтгэл бишээр бичээрэй.", f"A straight road is drawn as a number line with $1$ km as the unit. It goes on in both directions. The signal of mast $A$ reaches up to ${ra}$ km and that of mast $B$ up to ${rb}$ km, both limits included. Write as a double inequality all points $x$ of the road {s[1]}.",
             ans, wr, ex, ("Антенн бүрийн нөхцөлийг абсолют утгаар тусад нь бичээрэй.", "Write the condition for each mast separately with an absolute value."),
             [f"Eq({a}+{ra}, {A1})", f"Eq({b}-{rb}, {B0})"] + [f"Eq({int(bool(abs(v-a) <= ra))}{int(bool(abs(v-b) <= rb))}, {dict(only=10, both=11, none=0)[how]})" for v in [Q(A0 + B0, 2) if how == "only" else Q(min(A1, B0) + max(A1, B0), 2)]],
             fig=nline(0, 13, 1, [("A", a), ("B", b)]))


@H_.kind("figure", 3, [(40, 1, 4, 4), (54, 2, 0, 6), (36, 1, 2, 8)])
def _(L, m, c, g):
    k = 2 * (1 + m)
    T = L - 2 * c
    v = [Q(T - g, k), Q(T + g, k)]
    for x in v:
        r = m * x + c
        le, re = 2 * x, L - 2 * r  # where the two ends come to lie
        assert x.q == 1 and abs(re - le) == g and x <= re and le <= L - r and x + r < L
    d = Draw()
    x = float(v[0])
    r = m * x + c
    z = 12 / L
    d.box(0, 0, 12, 1.5, fill=True)
    d.line((x * z, 0), (x * z, 1.5), dashed=True), d.line((12 - r * z, 0), (12 - r * z, 1.5), dashed=True)
    d.text(x * z / 2, .75, "x"), d.text(12 - r * z / 2, .75, lin(m, c))
    d.line((0, -1), (12, -1)), d.line((0, -1.2), (0, -.8)), d.line((12, -1.2), (12, -.8)), d.text(6, -1.6, L)
    s = lin(m, c)
    e = f"{T} - {k}x"
    one = [Q(L - c - g, 1 + m), Q(L - c + g, 1 + m)]
    return P(f"Цаасан туузыг тасархай шугамаар нь дотогш, нэг тал руу нь хоёр захаас нь нугалав. Зурагт хэмжээсийг см-ээр өгчээ. Нугалсны дараа туузны хоёр үзүүрийн хоорондох зай ${g}$ см болов. Үзүүрүүд завсартай ч, давхцсан ч байж болно. $x$-ийн боломжит бүх утгыг олоорой.", f"Both ends of a paper strip are folded inwards along the dashed lines, on the same side. The figure gives the measures in cm. After folding, the two ends of the strip are ${g}$ cm apart. There may be a gap between them, or the flaps may overlap. Find all possible values of $x$.",
             xs(*v), [(xs(v[0]), "one-side", ("Үзүүрүүд давхцах тохиолдлыг орхижээ.", "The case where the flaps overlap is left out.")), (xs(v[1]), "one-side", ("Үзүүрүүдийн хооронд завсар үлдэх тохиолдлыг орхижээ.", "The case with a gap between the ends is left out.")), (xs(*one), "arith", ("Нугалсан хэсэг бүр туузны хоёр давхар урт эзэлнэ: нугаласны өмнөх ба доорх хэсэг.", "Each flap uses up twice its length of the strip: the flap itself and the part under it."))],
             (f"Нугалсан хэсэг бүр доороо өөртэйгөө ижил урттай хэсгийг бүрхэнэ. Туузны ${L}$ см-ээс $2x$ ба $2({s})$-ийг хасвал үзүүрүүдийн хоорондох зай гарна: $|{e}| = {g}$. ${e} = {g}$ бол $x = {v[0]}$ (завсартай), ${e} = -{g}$ бол $x = {v[1]}$ (давхцсан).", f"Each flap covers a part of the strip as long as itself. Taking $2x$ and $2({s})$ from ${L}$ cm leaves the distance between the ends: $|{e}| = {g}$. ${e} = {g}$ gives $x = {v[0]}$ (a gap), and ${e} = -{g}$ gives $x = {v[1]}$ (an overlap)."),
             ("Зүүн үзүүр зүүн захаас хэдэн см-т очих вэ? Баруун үзүүр баруун захаас хэдэн см-т очих вэ?", "How far from the left edge does the left end come to lie? How far from the right edge does the right end lie?"),
             [f"Eq(Abs({L}-2*{x_}-2*({m}*{x_}+{c})), {g})" for x_ in v], fig=d.fig(120))


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Бодож эхлэхээс өмнө аль нөхцөл шийдвэрлэхийг олоорой.", "Before you start, find out which condition decides."),
          ("Хэд хэдэн тохиолдол, хамгийн муу тохиолдол, өөрийгөө агуулсан илэрхийлэлтэй бодлого.", "Problems with several cases, a worst case, or an expression that contains itself."),
          ("Тохиолдол бүрийг тусад нь бодоод, хариу бүрийг анхны нөхцөлд шалгана.", "Work through each case separately and check every answer in the original condition."))


@X_.kind("multi-step", 4, [((2, -3), (1, 1), (-1, 15)), ((3, -2), (1, 8), (-1, 14)), ((1, 4), (2, -5), (-3, 20))])
def _(*L):
    f = lambda x: max(m * x + b for m, b in L)
    cr = lambda p, q: Q(q[1] - p[1], p[0] - q[0])
    dn = L[2]
    c = [(cr(l, dn), l) for l in L[:2]]
    x, l = min(c, key=lambda t: (f(t[0]), t[0]))
    M = f(x)
    assert all(f(Q(j, 40)) >= M for j in range(-2000, 2000))
    xo, lo = next(t for t in c if t[1] != l)
    bad = lo[0] * xo + lo[1]
    assert bad < M
    e = [f"${lin(*t)}$" if t[0] > 0 or t[1] < 0 else f"${t[1]} - {'' if t[0] == -1 else -t[0]}x$" for t in L]
    pl = [t.strip("$") for t in e]
    z = cr(L[0], L[1])
    other = L[0][0] * z + L[0][1]
    ov = l[0] * xo + l[1]
    return P(f"$x$-ийн утга бүрд {e[0]}, {e[1]}, {e[2]} гэсэн гурван илэрхийллийн утгын хамгийн ихийг нь $M$ гэе. $x$-ийг өөрчлөхөд $M$-ийн авч болох хамгийн бага утга хэд вэ?", f"For each $x$ let $M$ be the greatest of the values of the three expressions {e[0]}, {e[1]}, {e[2]}. What is the least value that $M$ can have as $x$ changes?",
             n(M), [(n(bad), "one-condition", (f"$x = {rat(xo)}$ үед ${pl[L.index(l)]} = {rat(ov)}$, энэ нь илүү их. Гурав дахь илэрхийллийг бас шалгаарай.", f"At $x = {rat(xo)}$ we have ${pl[L.index(l)]} = {rat(ov)}$, which is larger. Check the third expression too.")), (n(x), "halfway", ("Энэ нь $x$-ийн утга. $M$-ийг асуусан.", "That is the value of $x$. The question asks for $M$.")), (n(other), "arith", (f"Өсөж байгаа хоёр илэрхийллийг тэнцүүлжээ. Тэр үед ${pl[2]}$-ийн утга ${rat(dn[0]*z+dn[1])}$, $M$-ийн утга ${rat(f(z))}$.", f"This sets the two increasing expressions equal. There ${pl[2]}$ is ${rat(dn[0]*z+dn[1])}$ and $M$ is ${rat(f(z))}$."))],
             (f"$x$ ихсэхэд {e[0]}, {e[1]} өсөж, {e[2]} буурна. $M$ хамгийн бага байхад буурагч нь өсөгч хоёрын ихтэй тэнцэнэ. ${pl[L.index(l)]} = {pl[2]}$ үед $x = {rat(x)}$, утга нь ${rat(M)}$, гурав дахь нь ${rat(lo[0]*x+lo[1])}$ буюу түүнээс бага. Иймд $M$-ийн хамгийн бага утга ${rat(M)}$.", f"As $x$ grows, {e[0]} and {e[1]} increase and {e[2]} decreases. $M$ is least where the decreasing one equals the larger of the increasing ones. ${pl[L.index(l)]} = {pl[2]}$ gives $x = {rat(x)}$ with the value ${rat(M)}$, and there the third expression is ${rat(lo[0]*x+lo[1])}$, which is less. So the least value of $M$ is ${rat(M)}$."),
             ("Аль илэрхийлэл өсөж, аль нь буурах вэ? Буурагчийг өсөгч бүртэй нь тэнцүүлж үзээрэй.", "Which expressions increase and which one decreases? Set the decreasing one equal to each of the others."),
             [f"Eq(Max({', '.join(f'{m}*{S(x)}+({b})' for m, b in L)}), {S(M)})", f"Max({', '.join(f'{m}*{S(x-Q(1,10))}+({b})' for m, b in L)}) > {S(M)}", f"Max({', '.join(f'{m}*{S(x+Q(1,10))}+({b})' for m, b in L)}) > {S(M)}"])


@X_.kind("figure", 4, [((2, 0), (1, 20)), ((1, 18), (4, -18)), ((3, 0), (1, 26))])
def _(p, q):
    A_, B_ = p[0] * X + p[1], q[0] * X + q[1]
    C_ = 180 - A_ - B_
    v = []
    for e in (A_ - B_, A_ - C_, B_ - C_):
        s = Q(sp.solve(e, X)[0])
        a = [Q(t.subs(X, s)) for t in (A_, B_, C_)]
        assert all(t > 0 for t in a) and len(set(a)) == 2, (s, a)
        v.append((s, a))
    s = [t for t, _ in v]
    lab = [lin(*t).replace("-", "−") for t in (p, q)]
    lab = [f"({t})°" if " " in t else f"{t}°" for t in lab]
    fig = triangle(63, 41, *lab)
    st = sorted(s)
    ff = lambda *t: "$" + ",\\ ".join(f"x = {dec(i)}" for i in t) + "$"
    ang_ = lambda a: f"{dec(a[0])}^\\circ, {dec(a[1])}^\\circ, {dec(a[2])}^\\circ"
    c3 = f"{rat(180 - p[1] - q[1])} - {p[0]+q[0]}x"
    ex = [("A = B", 0), ("A = C", 1), ("B = C", 2)]
    body = lambda k: " ".join(f"$\\angle {t[0]} = \\angle {t[4]}$: $x = {dec(s[i])}$." for t, i in ex)
    return P("$ABC$ гурвалжны хоёр өнцгийг зурагт тэмдэглэжээ. Энэ гурвалжин адил хажуут байх $x$-ийн бүх утгыг олоорой. Зураг масштабгүй.", "Two angles of the triangle $ABC$ are marked in the figure. Find all values of $x$ for which the triangle is isosceles. The figure is not to scale.",
             ff(*st), [(ff(s[0]), "one-case", ("Зөвхөн $A$, $B$ өнцгийг тэнцүүлжээ. $C$ өнцөг тэдгээрийн нэгтэй тэнцүү байж ч болно.", "This only sets angles $A$ and $B$ equal. Angle $C$ may also equal one of them.")), (ff(*sorted(s[:2])), "one-case", ("$B$ ба $C$ өнцөг тэнцүү байх тохиолдол дутуу.", "The case where angles $B$ and $C$ are equal is missing.")), (ff(*sorted(s[1:])), "one-case", ("$A$ ба $B$ өнцөг тэнцүү байх тохиолдол дутуу.", "The case where angles $A$ and $B$ are equal is missing."))],
             (f"$C$ өнцөг ${c3}$ градус. Гурван тохиолдол бий. {body(0)} Тохиолдол бүрд гурван өнцөг эерэг гарна.", f"Angle $C$ is ${c3}$ degrees. There are three cases. {body(1)} In each case all three angles are positive."),
             ("Аль хоёр өнцөг тэнцүү болохыг хэлээгүй. Хэдэн тохиолдол байх вэ?", "It is not said which two angles are equal. How many cases are there?"),
             [f"Eq({p[0]}*{S(s[0])}+({p[1]}), {q[0]}*{S(s[0])}+({q[1]}))", f"Eq(2*({p[0]}*{S(s[1])}+({p[1]}))+{q[0]}*{S(s[1])}+({q[1]}), 180)", f"Eq({p[0]}*{S(s[2])}+({p[1]})+2*({q[0]}*{S(s[2])}+({q[1]})), 180)"], fig=fig)


@X_.kind("reverse", 4, [(6, Q(1, 3)), (10, Q(-1, 4)), (4, Q(3, 5))])
def _(a, r):
    x = a / (1 - r)
    assert x.q == 1
    o, c = ("+", rat(r)) if r > 0 else ("-", rat(-r))
    v = Q(0)
    for _ in range(80):
        v = a + r * v
    assert abs(v - x) < Q(1, 10**6)
    t1 = a + r * a
    return P(f"$x = {a} {o} {c}\\left({a} {o} {c}\\left({a} {o} \\dots\\right)\\right)$ илэрхийлэл төгсгөлгүй үргэлжилнэ. Энэ илэрхийлэл тодорхой утгатай гэдгийг мэднэ. Тэр $x$ утгыг олоорой.", f"The expression $x = {a} {o} {c}\\left({a} {o} {c}\\left({a} {o} \\dots\\right)\\right)$ goes on for ever. It is known that it has a definite value. Find that value $x$.",
             xs(x), [(xs(t1), "arith", ("Зөвхөн эхний хаалтыг тооцжээ. Илэрхийлэл цааш үргэлжилнэ.", "This uses only the first bracket. The expression goes on.")), (xs(a / (1 + r)), "sign"), (xs(a / abs(r)), "arith", (f"$x$-ээс ${a}$-г хасаагүй байна. Тэгшитгэлийг бүтнээр нь бичээрэй.".replace(f"${a}$-г", W(a, "acc")), f"The ${a}$ was not subtracted from $x$. Write the whole equation."))],
             (f"Том хаалтан доторх илэрхийлэл өөрөө $x$-тэй адил. Иймд $x = {a} {o} {c}x$, эндээс ${rat(1-r)}x = {a}$, $x = {x}$.", f"The expression inside the large bracket is the same as $x$ itself. So $x = {a} {o} {c}x$, which gives ${rat(1-r)}x = {a}$ and $x = {x}$."),
             ("Том хаалтан доторх илэрхийллийг бүхэл илэрхийлэлтэй жишээрэй.", "Compare what is inside the large bracket with the whole expression."),
             [f"Eq({a}+{S(r)}*{x}, {x})"])


@X_.kind("reverse", 5, [("3x - 5", 3, -5, 6, 1, ">"), ("20 - 2x", -2, 20, 4, 1, ">"), ("2x + 9", 2, 9, 3, 5, ">")])
def _(t, m, b, d, k, s):
    # m*x + b > k*a for every x with a <= x <= a + d
    end = 0 if m > 0 else d
    far = d - end
    sol = lambda e: Q(-(m * e + b), 1) / (m - k)
    r, w = sol(end), sol(far)
    up = m - k > 0
    ok = lambda a: all(m * (a + Q(d * j, 8)) + b > k * a for j in range(9))
    assert all(ok(Q(j, 6)) == (Q(j, 6) > r if up else Q(j, 6) < r) for j in range(-120, 120))
    sg_ = ">" if up else "<"
    A_ = "a" if k == 1 else f"{k}a"
    q = lambda z, v: f"$a {z} {rat(v)}$"
    x0 = "a" if end == 0 else f"a + {d}"
    val = lin(m, m * end + b, "a") if m > 0 else f"{m*end+b} - {-m}a"
    return P(f"$a \\le x \\le a + {d}$ завсрын бүх $x$-д ${t} > {A_}$ тэнцэтгэл биш биелнэ. $a$-ийн боломжит бүх утгыг тэнцэтгэл бишээр бичээрэй.", f"The inequality ${t} > {A_}$ holds for every $x$ in the interval $a \\le x \\le a + {d}$. Write all possible values of $a$ as an inequality.",
             q(sg_, r), [(q(sg_, w), "wrong-end", (f"Завсрын нөгөө захыг шалгажээ. ${t}$ хамгийн бага утгаа аль захад авах вэ?", f"The wrong end of the interval was used. At which end is ${t}$ least?")), (q("\\ge" if up else "\\le", r), "end-point", (f"$a = {rat(r)}$ үед нэг захад тэнцэтгэл гарна.", f"At $a = {rat(r)}$ there is equality at one end.")), (q("<" if up else ">", r), "reversed")],
             (f"$x$ ихсэхэд ${t}$ {'өснө' if m > 0 else 'буурна'}. Иймд хамгийн бага утга нь $x = {x0}$ үед буюу ${val}$. ${val} > {A_}$ байхад хангалттай, эндээс {q(sg_, r)}.", f"As $x$ grows, ${t}$ {'increases' if m > 0 else 'decreases'}. So its least value is at $x = {x0}$, and it is ${val}$. It is enough that ${val} > {A_}$, which gives {q(sg_, r)}."),
             (f"Хамгийн муу тохиолдлыг олоорой: завсрын аль $x$-д ${t}$ хамгийн бага вэ?", f"Find the worst case: for which $x$ of the interval is ${t}$ least?"),
             [f"Eq({m}*({S(r)}+{end})+({b}), {k}*({S(r)}))", f"Eq(simplify({m}*(x+{end})+({b})-{k}*x-({m-k})*(x-({S(r)}))), 0)", f"{m}*{end} <= {m}*{far}"])


@X_.kind("modelling", 4, [(Q(3, 5), Q(2, 3)), (Q(5, 7), Q(3, 4)), (Q(3, 7), Q(4, 9))])
def _(lo, hi):
    fits = lambda t: [g for g in range(t + 1) if lo < Q(g, t) < hi]
    r = next(t for t in range(1, 200) if fits(t))
    g, = fits(r)
    m = r - g
    A1, A2 = lo / (1 - lo), hi / (1 - hi)
    assert all(not any(A1 * i < z < A2 * i for z in range(200)) for i in range(1, m)) and A1 * m < g < A2 * m
    M = math.lcm(lo.q, hi.q)
    assert not fits(M)
    k = lambda t: u(t, "гишүүн", "members")
    same = lambda f: (k(f.q), "end-point", (f"${f.q}$ гишүүнтэй бол ${f.p}$ охин яг ${rat(f)}$ хэсэг болно. Тэмдэг хатуу тул энэ тохирохгүй.", f"With ${f.q}$ members, ${f.p}$ girls make exactly ${rat(f)}$. The sign is strict, so this does not fit."))
    co = lambda f: rat(f) if f != 1 else ""
    return P(f"Дугуйлангийн гишүүдийн $h$ хэсэг нь охид, ${rat(lo)} < h < {rat(hi)}$. Дугуйлан хамгийн цөөндөө хэдэн гишүүнтэй вэ?", f"The fraction $h$ of the members of a club are girls, and ${rat(lo)} < h < {rat(hi)}$. What is the least number of members the club can have?",
             k(r), [same(lo), same(hi), (k(M), "arith", (f"${M}$ гишүүнтэй бол охидын тоо {W(int(lo*M), 'abl')} их, {W(int(hi*M), 'abl')} бага байх ёстой. Ийм бүхэл тоо байхгүй.", f"With ${M}$ members the number of girls must be greater than ${lo*M}$ and less than ${hi*M}$. There is no such whole number."))],
             (f"Охид $k$, хөвгүүд $m$ байг. $h = \\frac{{k}}{{k + m}}$ тул ${lo.q}k > {lo.p}(k + m)$, ${hi.q}k < {hi.p}(k + m)$. Эндээс ${co(A1)}m < k < {co(A2)}m$. $m = 1, 2, \\dots$ гэж дараалан шалгахад анх $m = {m}$ үед бүхэл $k$ гарна: ${rat(A1*m)} < k < {rat(A2*m)}$, $k = {g}$. $m$ их бол $k$-ийн доод зах ч их тул гишүүд үүнээс цөөн болохгүй. Нийт ${g} + {m} = {r}$.", f"Let there be $k$ girls and $m$ boys. Since $h = \\frac{{k}}{{k + m}}$, we have ${lo.q}k > {lo.p}(k + m)$ and ${hi.q}k < {hi.p}(k + m)$. So ${co(A1)}m < k < {co(A2)}m$. Trying $m = 1, 2, \\dots$ in turn, the first integer $k$ appears at $m = {m}$: ${rat(A1*m)} < k < {rat(A2*m)}$ and $k = {g}$. For a greater $m$ the lower end for $k$ is greater too, so there cannot be fewer members. In all ${g} + {m} = {r}$."),
             ("Охидын тоог $k$, хөвгүүдийн тоог $m$ гээд, $k$-г $m$-ээр хоёр талаас нь хязгаарлаарай.", "Let there be $k$ girls and $m$ boys, and bound $k$ from both sides in terms of $m$."),
             [f"Rational({g},{r}) > {S(lo)}", f"Rational({g},{r}) < {S(hi)}"] + [f"Eq(floor({t}*{S(lo)})+1, ceiling({t}*{S(hi)}))" for t in range(1, r)])


PARTS = [A, B, C, D, E_, G_, G, H_, X_]
