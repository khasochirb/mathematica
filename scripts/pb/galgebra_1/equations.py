# -*- coding: utf-8 -*-
"""Algebra 1 · Solving linear equations.

Skill: undo an equation step by step, collect a variable that stands on both
sides, clear brackets, fractions and decimals, say how many solutions there
are, solve a formula for any letter, and write the equation for a story.
What goes wrong: the steps are undone in the wrong order, a step is done on one
side or on one term only, the minus in front of a fraction reaches only the
first term of the numerator, "0 = 5" and "5 = 5" are read as x = 0, a
multiplied letter is subtracted, a relation in words is written backwards.
Can do it: treats an unknown coefficient like a number, sees what an equation
is built from before touching it, writes one equation for an unfamiliar story,
checks in the original line and answers what was asked.
"""
import math

from bank_kit import WHY, F, P, Part, Q, S, W, ang, arc, big, br, circle, geo_fig, lin, polygon, pt, rat, seg, sg, table

UNIT, PREFIX = "linear-equations", "alg1-le"
TITLE = ("Шугаман тэгшитгэл бодох", "Solving Linear Equations")
BLURB = ("Урвуу үйлдлээр бодох, хоёр талдаа хувьсагчтай тэгшитгэл, хаалт ба бутархай, шийдийн тоо ба параметр, томьёоноос үсэг илэрхийлэх, бодлогоос тэгшитгэл зохиох.",
         "Inverse operations, variables on both sides, brackets and fractions, the number of solutions and parameters, solving a formula for a letter, and equations from stories.")
MASTERY = {
    "skill": ("Шугаман тэгшитгэлийг хаалт, бутархай, параметртэй нь бодож, шийдийн тоог тодорхойлж, томьёоноос үсэг илэрхийлж, бодлогоос тэгшитгэл зохионо.",
              "Solve linear equations with brackets, fractions and parameters, decide how many solutions there are, solve formulas for a letter, and write an equation from a story."),
    "mistakes": [
        ("Үйлдлүүдийг буруу дарааллаар буцаах.", "Undoing the operations in the wrong order."),
        ("Үйлдлийг зөвхөн нэг талд эсвэл зөвхөн нэг гишүүнд хийх.", "Doing an operation on one side only, or to one term only."),
        ("Бутархайн өмнөх хасах тэмдгийг хүртвэрийн хоёр дахь гишүүнд хэрэглэхгүй орхих.", "Letting the minus in front of a fraction reach only the first term of the numerator."),
        ("$5 = 5$ эсвэл $0 = 5$ гарсныг $x = 0$ гэж унших.", "Reading $5 = 5$ or $0 = 5$ as $x = 0$."),
        ("Томьёонд үржигдэж байгаа үсгийг хасаж арилгах.", "Subtracting a letter that is multiplied in a formula."),
        ("«Дахин олон», «$5$-аар их» гэх мэт харьцааг эсрэгээр нь бичих.", "Writing “times as many” or “$5$ more than” the wrong way round."),
    ],
    "canDo": ("Параметртэй тэгшитгэлийг шинжилж, танил бус бодлогод нэг үл мэдэгдэгчтэй тэгшитгэл зохиож, шийдээ анхны тэгшитгэлд шалган, яг асуусан зүйлд хариулна.",
              "Analyse an equation with a parameter, write an equation in one unknown for an unfamiliar story, check in the original equation and answer exactly what was asked."),
}
WHY.update({
    "moved-without-sign": ("Гишүүнийг нөгөө талд шилжүүлэхдээ тэмдгийг нь өөрчлөөгүй байна.", "A term was moved to the other side without changing its sign."),
    "sign-lost": ("Тэмдэг эсрэг байна. Шийдээ анхны тэгшитгэлд орлуулж шалгаарай.", "The sign is the wrong way round. Check the answer in the original equation."),
    "forgot-to-divide": ("$x$-ийн коэффициентод хуваах үлджээ.", "It still has to be divided by the coefficient of $x$."),
})


# --- helpers ----------------------------------------------------------------
def X(v, x="x"):
    return f"${x} = {rat(v)}$"


def N_(v):
    return f"${rat(v)}$"


def U(mn, en):
    s = lambda v: big(v) if Q(v).q == 1 else rat(v)
    return lambda v: (f"${s(v)}$ {mn}", f"${s(v)}$ {en}")


def end(n, case):
    """The Mongolian ending of a number, with its hyphen, for -4 as well as 4."""
    return "-" + W(abs(n), case).rsplit("-", 1)[1]


def w(a, tag, mn, en):
    return (a, tag, (mn, en))


def sol(l, r, v, x="x"):
    """The value v of x makes the two sides equal, and the equation is not an identity."""
    return [f"Eq(({l}).subs({x}, {S(v)}), ({r}).subs({x}, {S(v)}))", f"Ne(diff(({l}) - ({r}), {x}), 0)"]


def both(a, b, c, d):
    """Slips in ax + b = cx + d."""
    x = Q(d - b, a - c)
    o = [(X(Q(d + b, a - c)), "moved-without-sign")]
    if a + c:
        o.append((X(Q(d - b, a + c)), "moved-without-sign"))
    return o + [(X(d - b), "forgot-to-divide"), (X(-x), "sign-lost")]


def drawn(pts, objs, texts, show=(), height=170):
    """geo_fig with words centred at given places: texts = [(x, y, text)].
    The drawing pushes a label 13 px away from the middle of all points, so the
    anchor stands 13 px back, and hidden points shift that middle when needed."""
    ax = [p[0] for p in pts.values()]
    ay = [p[1] for p in pts.values()]
    d = 13 / min(320 / (max(ax) - min(ax) + 2.4), height / (max(ay) - min(ay) + 2.4))
    for extra in range(60):
        q = dict(pts)
        for i in range(extra):
            q[f"z{i}"] = (min(ax), min(ay))
        c = sum(p[1] for p in q.values()) / len(q)
        for _ in range(30):  # the anchors move the middle too
            r = dict(q)
            for i, (x, y, _t) in enumerate(texts):
                b = y - d if y > c else y + d
                r[f"s{i}"], r[f"t{i}"] = (x - 0.05, b), (x + 0.05, b)
            c = sum(p[1] for p in r.values()) / len(r)
        if all((r[f"s{i}"][1] - c) * (y - r[f"s{i}"][1]) > 0.02 for i, (_x, y, _t) in enumerate(texts)):
            return geo_fig(r, [*objs, *[seg(f"s{i}", f"t{i}", t, bare=True) for i, (_x, _y, t) in enumerate(texts)]], show=show, height=height)
    raise AssertionError("no room for the labels")


def box(pts, objs, n, x, y, a, b):
    """A rectangle with its corner at (x, y)."""
    pts.update({f"{n}a": (x, y), f"{n}b": (x + a, y), f"{n}c": (x + a, y + b), f"{n}d": (x, y + b)})
    objs.append(polygon(f"{n}a", f"{n}b", f"{n}c", f"{n}d"))


def mi(t):
    return str(t).replace("-", "−")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Тэгшитгэлийг буцааж задлах", "Undoing an equation"),
         ("Сүүлд хийсэн үйлдлээс эхэлж, хоёр талд нь урвуу үйлдэл хийнэ.", "Start from the operation done last and do its inverse on both sides."),
         ("Урвуу үйлдлүүдийг эсрэг дарааллаар хийж үл мэдэгдэгчийг олох.", "Find the unknown by doing the inverse operations in reverse order."),
         ("Тэгшитгэлийн хоёр талд үргэлж ижил үйлдэл хийнэ. Эцэст нь шийдээ орлуулж шалгана.", "Always do the same to both sides. At the end substitute the solution to check."))


@A.kind("figure", 1, [((("*", 3), ("-", 5), ("/", 2)), 8, "(3*x-5)/2"), ((("+", 4), ("*", 2), ("-", 9)), 3, "2*(x+4)-9"), ((("/", 5), ("+", 6), ("*", -2)), -4, "-2*(x/5+6)")])
def _(ops, out, e):
    do = {"+": lambda v, n: Q(v) + n, "-": lambda v, n: Q(v) - n, "*": lambda v, n: Q(v) * n, "/": lambda v, n: Q(v) / n}
    inv = {"+": "-", "-": "+", "*": "/", "/": "*"}
    tex = {"+": "+", "-": "-", "*": "\\cdot", "/": "\\div"}

    def run(v, seq):
        for o, n in seq:
            v = do[o](v, n)
        return v
    un = [(inv[o], n) for o, n in ops]
    x = run(out, un[::-1])
    assert run(x, ops) == out
    sym = {"+": "+", "-": "−", "*": "×", "/": "÷"}
    ps, ob, tx = {"low": (0, -1)}, [], []  # a hidden point that makes room for the labels
    lab = ["x"] + [f"{sym[o]} {n}" if n > 0 else f"{sym[o]} (−{-n})" for o, n in ops] + [mi(out)]
    for i, t in enumerate(lab):
        a = i * 2.8
        box(ps, ob, f"m{i}", a, 0, 2, 1.2)
        tx.append((a + 1, 0.6, t))
        if i < 4:
            ps.update({f"u{i}": (a + 2.1, 0.6), f"v{i}": (a + 2.7, 0.6), f"p{i}": (a + 2.45, 0.78), f"q{i}": (a + 2.45, 0.42)})
            ob += [seg(f"u{i}", f"v{i}"), seg(f"p{i}", f"v{i}"), seg(f"q{i}", f"v{i}")]
    back, v = [], Q(out)
    for o, n in un[::-1]:
        z = do[o](v, n)
        back.append(f"{rat(v)} {tex[o]} {br(n)} = {rat(z)}")
        v = z
    chain = "$, $".join(back)
    return P("Зурагт $x$ тоог гурван үйлдлээр дараалан хувиргажээ. $x$-ийг олоорой.", "The picture shows a number $x$ changed by three operations, one after the other. Find $x$.", X(x),
             [w(X(run(out, un)), "undo-order", "Урвуу үйлдлүүдийг эхний үйлдлээс нь эхэлж хийжээ. Сүүлийн үйлдлээс эхэлнэ.", "The inverse operations were done starting from the first one. Start from the last."),
              w(X(run(out, ops)), "wrong-inverse", "Гарсан тоог дахин урагш нь хувиргажээ. Энэ бол гаралт, иймд буцах ёстой.", "The final number was sent forward through the operations again. It is the output, so go back."),
              w(X(run(out, un[:0:-1])), "partial-answer", "Эхний үйлдлийг буцаах үлджээ.", "The first operation still has to be undone.")],
             (f"${chain}$. Иймд $x = {rat(x)}$.", f"${chain}$. So $x = {rat(x)}$."),
             ("Гаралтаас эхэлж зүүн тийш яваарай.", "Start from the output and walk to the left."), sol(e, str(out), x), fig=drawn(ps, ob, tx, height=110))


@A.kind("reverse", 2, [(4, 6, 9), (3, 5, 1), (5, 8, 12)])
def _(m, c, r):
    x = m * (r - c)
    a = m * x - c
    return P(f"Бат бодсон тоогоо {W(m, 'ins')} үржүүлээд {W(c, 'acc')} хасах ёстой байв. Гэтэл андуурч {W(m, 'dat')} хуваагаад {W(c, 'acc')} нэмэхэд ${r}$ гарчээ. Зөв үйлдлээр хэд гарах байсан бэ?",
             f"Bat had to multiply his number by ${m}$ and then subtract ${c}$. By mistake he divided it by ${m}$ and then added ${c}$, and got ${r}$. What should the correct result be?", N_(a),
             [w(N_(x), "partial-answer", "Энэ нь Батын бодсон тоо. Одоо зөв үйлдлүүдийг хийгээрэй.", "That is Bat's number. Now do the correct operations."),
              w(N_(m * r - c), "wrong-operation", f"Зөв үйлдлүүдийг ${r}$ дээр хийжээ. Эхлээд Батын бодсон тоог олно.", f"The correct operations were done on ${r}$. First find Bat's number."),
              w(N_(m * m * (r + c) - c), "wrong-inverse", f"{W(c, 'acc')} нэмснийг буцаахдаа дахин нэмжээ. Хасах ёстой.", f"To undo adding ${c}$ it was added again. It has to be subtracted.")],
             (f"${F('x', m)} + {c} = {r}$, ${F('x', m)} = {r-c}$, $x = {x}$. Зөв нь ${m} \\cdot {br(x)} - {c} = {a}$.", f"${F('x', m)} + {c} = {r}$, ${F('x', m)} = {r-c}$, $x = {x}$. Correctly: ${m} \\cdot {br(x)} - {c} = {a}$."),
             ("Эхлээд андуурсан үйлдлүүдийг буцааж, бодсон тоог нь олоорой.", "First undo the mistaken operations to find his number."), sol(f"x/{m}+{c}", str(r), x) + [f"Eq({m}*({x})-{c}, {a})"])


ONE_SIDE = ("Баруун тал өөрчлөгдөөгүй байна. Үйлдлийг хоёр талд хийнэ.", "The right side was left unchanged. The operation is done on both sides.")


@A.kind("compare", 1, [(0,), (1,), (2,)])
def _(i):
    l, r, l2, a, how, hen, wr, x, s1, s2 = [
        ("7x - 4", 10, "7x + 3", 17, "Хоёр талд $7$ нэмсэн", "$7$ was added to both sides",
         [(10, *ONE_SIDE), (3, "Баруун талаас $7$ хасжээ. Зүүн талд $7$ нэмсэн.", "$7$ was subtracted on the right. On the left it was added."), (7, "Энэ нь нэмсэн тоо. Баруун талын шинэ утгыг олоорой.", "That is the number added. Find the new right side.")], 2, "7*x-4", "7*x+3"),
        ("2x + 5", -3, "6x + 15", -9, "Хоёр талыг $3$-аар үржүүлсэн", "Both sides were multiplied by $3$",
         [(-3, *ONE_SIDE), (7, "$15$ нь $5$-аас $10$-аар их боловч $2x$ ч бас өөрчлөгдсөн. Энд нэмэх үйлдэл хийгээгүй.", "$15$ is $10$ more than $5$, but $2x$ changed as well. It was not an addition."), (-1, "Баруун талыг $3$-т хуваажээ. Зүүн талыг үржүүлсэн.", "The right side was divided by $3$. The left side was multiplied.")], -4, "2*x+5", "6*x+15"),
        ("8x - 12", 20, "2x - 3", 5, "Хоёр талыг $4$-т хуваасан", "Both sides were divided by $4$",
         [(20, *ONE_SIDE), (29, "$-3$ нь $-12$-оос $9$-өөр их боловч $8x$ ч бас өөрчлөгдсөн. Энд нэмэх үйлдэл хийгээгүй.", "$-3$ is $9$ more than $-12$, but $8x$ changed as well. It was not an addition."), (80, "Баруун талыг $4$-өөр үржүүлжээ. Зүүн талыг хуваасан.", "The right side was multiplied by $4$. The left side was divided.")], 4, "8*x-12", "2*x-3")][i]
    return P(f"${l} = {r}$ тэгшитгэлийн хоёр талд ижил үйлдэл хийхэд ${l2} = \\square$ болжээ. $\\square$ дотор ямар тоо байх вэ?", f"The same operation was done on both sides of ${l} = {r}$ and the result was ${l2} = \\square$. What number is in the $\\square$?", N_(a),
             [w(N_(v), "one-side-only" if v == r else "wrong-operation", m, e) for v, m, e in wr],
             (f"{how}, иймд ${l2} = {a}$.", f"{hen}, so ${l2} = {a}$."), ("Зүүн талыг юу хийж өөрчилсөн бэ?", "What was done to the left side?"), [f"Eq(({s1}).subs(x, {x}), {r})", f"Eq(({s2}).subs(x, {x}), {a})"])


@A.kind("direct", 1, [(7, 4, 9), (-2, 3, 4), (5, 6, 2)])
def _(c, m, r):
    x = m * (c - r)
    e = f"{c} - {F('x', m)} = {r}"
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", X(x),
             [w(X(-x), "sign-lost", "Бутархайн өмнөх хасах тэмдгийг орхижээ.", "The minus in front of the fraction was left out."),
              w(X(Q(c - r, m)), "wrong-inverse", f"$x$ нь {W(m, 'dat')} хуваагдсан тул буцаахдаа {W(m, 'ins')} үржүүлнэ.", f"$x$ is divided by ${m}$, so multiply by ${m}$ to undo it."),
              w(X(-m * (r + c)), "moved-without-sign", f"${c}${end(c, 'acc')} нөгөө талд шилжүүлэхдээ тэмдгийг нь өөрчлөөгүй байна.", f"${c}$ was moved to the other side without changing its sign.")],
             (f"$-{F('x', m)} = {r} {sg(-c)} = {r-c}$. Хоёр талыг $-{m}${end(m, 'ins')} үржүүлнэ: $x = {x}$.", f"$-{F('x', m)} = {r} {sg(-c)} = {r-c}$. Multiply both sides by $-{m}$: $x = {x}$."),
             ("Бутархайн өмнө хасах тэмдэг байгааг анхаараарай.", "Notice the minus in front of the fraction."), sol(f"{c}-x/{m}", str(r), x))


@A.kind("figure", 2, [(7, 31, 8, 3), (-7, 23, 6, 4), (-14, 4, 9, 4)])
def _(a, b, n, j):
    d = Q(b - a, n)
    v = a + j * d
    k = 10 / n
    ps, ob = {"l": (0, 0), "r": (10, 0), "B": (j * k, 0)}, [seg("l", "r")]
    for i in range(n + 1):
        ps.update({f"a{i}": (i * k, -0.2), f"b{i}": (i * k, 0.2)})
        ob.append(seg(f"a{i}", f"b{i}"))
    fig = drawn(ps, ob, [(0, -0.75, mi(a)), (10, -0.75, mi(b))], show=("B",), height=100)
    return P("Тоон шулуун дээрх зураасууд хоорондоо ижил зайтай. $B$ цэгт харгалзах тоог олоорой.", "The marks on the number line are equally spaced. Find the number at point $B$.", N_(v),
             [w(N_(d), "partial-answer", "Энэ нь хөрш хоёр зураасын хоорондох зай.", "That is the distance between two neighbouring marks."),
              w(N_(a + (j + 1) * d), "one-step-off", "Зүүн захын зураасыг нэг алхам гэж тоолжээ. Алхам нь зураас биш, зураасуудын хоорондох зай.", "The left end mark was counted as a step. A step is a gap, not a mark."),
              w(N_(j * d), "missed-fixed", f"Тоолол $0$-ээс биш, ${a}$ гэсэн тооноос эхэлнэ.", f"The line starts at ${a}$, not at $0$.")],
             (f"Нэг алхмыг $x$ гэвэл ${a} + {n}x = {b}$, $x = {d}$. $B$ дээр ${a} + {j} \\cdot {d} = {v}$.", f"Call one step $x$: ${a} + {n}x = {b}$, $x = {d}$. At $B$: ${a} + {j} \\cdot {d} = {v}$."),
             (f"${a}$ ба ${b}$ хоёрын хооронд хэдэн алхам байна вэ?", f"How many steps are there from ${a}$ to ${b}$?"), sol(f"{a}+{n}*x", str(b), d) + [f"Eq({a}+{j}*{d}, {v})"], fig=fig)


@A.kind("reverse", 1, [(-4, "*", 3, 10), (6, "/", 2, -7), (-5, "*", -2, -1)])
def _(s, o, m, b):
    mul = o == "*"
    k = Q(m) if mul else Q(1, m)
    left = lin(m, b) if mul else f"{F('x', m)} {sg(b)}"
    first = lin(m, 0) if mul else F("x", m)
    E = lambda l, r: f"${l} = {rat(r)}$"
    r1 = k * s
    one = f"${m}${end(m, 'ins')} үржүүлээд" if mul else f"{W(m, 'dat')} хуваагаад"
    two = f"хоёр талд ${b}$ нэмэв" if b > 0 else f"хоёр талаас {W(-b, 'acc')} хасав"
    return P(f"$x = {s}$ тэнцэтгэлийн хоёр талыг {one}, дараа нь {two}. Гарсан тэгшитгэлийг бичээрэй.", f"Both sides of $x = {s}$ were {'multiplied' if mul else 'divided'} by ${m}$, and then ${abs(b)}$ was {'added to' if b > 0 else 'subtracted from'} both sides. Write the equation that results.", E(left, r1 + b),
             [w(E(left, s), "one-side-only", "Баруун тал өөрчлөгдөөгүй байна.", "The right side was not changed."),
              w(E(left, r1), "one-side-only", "Хоёр дахь үйлдлийг зөвхөн зүүн талд хийжээ.", "The second operation was done on the left side only."),
              w(E(left, s + b), "one-side-only", "Эхний үйлдлийг зөвхөн зүүн талд хийжээ.", "The first operation was done on the left side only.")],
             (f"Эхлээд ${first} = {rat(r1)}$, дараа нь ${left} = {rat(r1 + b)}$.", f"First ${first} = {rat(r1)}$, then ${left} = {rat(r1 + b)}$."),
             ("Алхам бүрийн дараа тэгшитгэлийг бүтнээр нь бичээрэй.", "Write the whole equation after each step."), sol(f"{S(k)}*x+({b})", S(r1 + b), s))


@A.kind("multi-step", 2, [(0,), (1,), (2,)])
def _(i):
    x4 = F("x", 4)
    e, s, r, x, work, wr = [
        (F("2(x - 3) + 5", 3) + " = 7", "(2*(x-3)+5)/3", 7, 11, "2(x - 3) + 5 = 21,\\ 2(x - 3) = 16,\\ x - 3 = 8",
         [(8, "partial-answer", "Энэ нь $x - 3$ илэрхийллийн утга.", "That is the value of $x - 3$."), (5, "wrong-inverse", "Сүүлийн алхамд $3$-ыг нэмэхийн оронд хасжээ.", "In the last step $3$ was subtracted instead of added."), (16, "partial-answer", "Энэ нь $2(x - 3)$ илэрхийллийн утга. Хуваах ба нэмэх алхам үлджээ.", "That is the value of $2(x - 3)$. A division and an addition are still left.")]),
        (f"5\\left({F('x + 2', 3)} - 4\\right) = -10", "5*((x+2)/3-4)", -10, 4, f"{F('x + 2', 3)} - 4 = -2,\\ {F('x + 2', 3)} = 2,\\ x + 2 = 6",
         [(6, "partial-answer", "Энэ нь $x + 2$ илэрхийллийн утга.", "That is the value of $x + 2$."), (8, "wrong-inverse", "Сүүлийн алхамд $2$-ыг хасахын оронд нэмжээ.", "In the last step $2$ was added instead of subtracted."), (-20, "wrong-inverse", "$-4$-ийг буцаахдаа $4$ нэмэхийн оронд дахин хасжээ.", "To undo $-4$ you add $4$. It was subtracted again.")]),
        (F(f"{x4} + 1", 2) + " - 3 = -1", "(x/4+1)/2-3", -1, 12, f"{F(x4 + ' + 1', 2)} = 2,\\ {x4} + 1 = 4,\\ {x4} = 3",
         [(3, "partial-answer", f"Энэ нь ${x4}$ илэрхийллийн утга.", f"That is the value of ${x4}$."), (20, "wrong-inverse", "$1$-ийг хасахын оронд нэмжээ.", "$1$ was added instead of subtracted."), (-36, "wrong-inverse", "$-3$-ыг буцаахдаа $3$ нэмэхийн оронд дахин хасжээ.", "To undo $-3$ you add $3$. It was subtracted again.")])][i]
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", X(x), [w(X(v), t, m, n) for v, t, m, n in wr],
             (f"Гаднаас нь эхэлж нэг нэгээр нь буцаана: ${work},\\ x = {x}$.", f"Undo the layers one by one from the outside: ${work},\\ x = {x}$."),
             ("Хамгийн сүүлд ямар үйлдэл хийгдсэн бэ?", "Which operation was done last?"), sol(s, str(r), x))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Хоёр талдаа хувьсагчтай тэгшитгэл", "Variables on both sides"),
         ("Тал бүрийг хялбарчлаад, хувьсагчтай гишүүдийг нэг талд цуглуулна.", "Simplify each side, then collect the variable on one side."),
         ("Хувьсагч хоёр талд нь байгаа тэгшитгэл зохиож бодох.", "Write and solve an equation with the variable on both sides."),
         ("Коэффициент нь бага гишүүнийг хоёр талаас хасвал хувьсагчийн коэффициент эерэг үлдэнэ.", "Subtract the term with the smaller coefficient from both sides, and the coefficient left is positive."))


@B.kind("figure", 1, [(4, 3, 1, 18), (5, 2, 2, 14), (3, 7, 1, 23)])
def _(p, u, q, v):
    x = Q(v - u, p - q)
    figs = []
    for kg in ("кг", "kg"):
        ps, ob, tx = {}, [], []
        for side, (n, m) in enumerate(((p, u), (q, v))):
            o = side * 5.2
            ps.update({f"p{side}l": (o - 0.3, 1.5), f"p{side}r": (o + 4.1, 1.5), f"h{side}": (o + 1.9, 1.5), f"g{side}": (o + 1.9, 0.8)})
            ob += [seg(f"p{side}l", f"p{side}r"), seg(f"h{side}", f"g{side}")]
            for i in range(n):
                cx, cy = o + 1.2 * (i % 3), 1.5 + 1.05 * (i // 3)
                box(ps, ob, f"b{side}{i}", cx, cy, 1, 1)
                tx.append((cx + 0.5, cy + 0.5, "x"))
            cx, cy = o + 1.2 * (n % 3), 1.5 + 1.05 * (n // 3)  # the weight stands after the boxes
            box(ps, ob, f"w{side}", cx, cy, 1.6, 1)
            tx.append((cx + 0.8, cy + 0.5, f"{m} {kg}"))
        ps.update({"f": (4.5, 0.8), "f1": (4, 0), "f2": (5, 0)})
        ob += [seg("g0", "g1"), polygon("f", "f1", "f2")]
        figs.append(drawn(ps, ob, tx, height=190))
    k = U("кг", "kg")
    return P("Жинлүүр тэнцвэртэй байна. $x$ гэж тэмдэглэсэн хайрцгууд ижил масстай. Нэг хайрцгийн массыг олоорой.", "The scale is balanced. All the boxes marked $x$ have the same mass. Find the mass of one box.", k(x),
             [w(k(Q(v - u, p + q)), "moved-without-sign", "Хоёр тавган дээрх хайрцгуудыг нэмжээ. Хоёр тавгаас ижил тооны хайрцаг авна.", "The boxes on the two pans were added. Take the same number of boxes off both pans."),
              w(k(Q(v + u, p - q)), "moved-without-sign", "Туухайнуудын массыг нэмжээ. Хоёр тавгаас ижил масс авна.", "The weights were added. Take the same mass off both pans."),
              w(k(v - u), "forgot-to-divide", f"Энэ нь ${p - q}$ хайрцгийн нийт масс.", f"That is the mass of ${p - q}$ boxes together.")],
             (f"${lin(p, u)} = {lin(q, v)}$, ${p-q}x = {v-u}$, $x = {x}$.",) * 2, ("Хоёр тавгаас ижил зүйлийг зэрэг аваарай.", "Take equal things off both pans."), sol(f"{p}*x+{u}", f"{q}*x+{v}", x), fig=tuple(figs))


@B.kind("direct", 2, [("5x - 3 - 2x = 9 + x - 4", "5*x-3-2*x", "9+x-4", 3, -3, 1, 5), ("10 - 3x + 1 = 2x - 9 - x", "10-3*x+1", "2*x-9-x", -3, 11, 1, -9), ("x - 6 + 4x = 3 + 7x - 1", "x-6+4*x", "3+7*x-1", 5, -6, 7, 2)])
def _(e, l, r, a, b, c, d):
    x = Q(d - b, a - c)
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", X(x), both(a, b, c, d),
             (f"Тал бүрийг хялбарчилна: ${lin(a, b)} = {lin(c, d)}$. ${lin(a-c, 0)} = {d-b}$, $x = {x}$.", f"Simplify each side: ${lin(a, b)} = {lin(c, d)}$. ${lin(a-c, 0)} = {d-b}$, $x = {x}$."),
             ("Эхлээд тал бүрийн төсөөтэй гишүүдийг нэгтгээрэй.", "First combine the like terms on each side."), sol(l, r, x) + [f"Eq(expand({l}-({a}*x+({b}))), 0)", f"Eq(expand({r}-({c}*x+({d}))), 0)"])


@B.kind("figure", 2, [((2, 0), (1, -3), 6, (1, 1), (1, 0), 4, [[8, 1, 6], [3, 5, 7], [4, 9, 2]]),
                      ((3, 2), (1, -2), 13, (2, 1), (1, 4), 5, [[17, 3, 13], [7, 11, 15], [9, 19, 5]]),
                      ((-1, 0), (2, -1), 0, (1, 1), (1, 0), -2, [[2, -5, 0], [-3, -1, 1], [-2, 3, -4]])])
def _(e1, e2, n, mid, low, x, M):
    val = lambda e: e[0] * x + e[1]
    s = sum(M[0])
    assert [val(e1), val(e2), n] == M[0] and val(mid) == M[1][1] and val(low) == M[2][0]
    assert all(sum(r) == s for r in M) and all(sum(r[i] for r in M) == s for i in range(3)) and M[0][0] + M[1][1] + M[2][2] == s == M[0][2] + M[1][1] + M[2][0]
    a, b, c, d = e1[0] + e2[0], e1[1] + e2[1], mid[0] + low[0], mid[1] + low[1]
    cw = 2.3
    ps, ob = {}, []
    for i in range(4):
        ps.update({f"h{i}": (0, i * 1.3), f"k{i}": (3 * cw, i * 1.3), f"v{i}": (i * cw, 0), f"u{i}": (i * cw, 3.9)})
        ob += [seg(f"h{i}", f"k{i}"), seg(f"v{i}", f"u{i}")]
    tx = [((i + 0.5) * cw, 3.25, mi(t)) for i, t in enumerate((lin(*e1), lin(*e2), n))] + [(1.5 * cw, 1.95, mi(lin(*mid))), (0.5 * cw, 0.65, mi(lin(*low)))]
    g = lambda e: lin(*e) if not e[1] and e[0] > 0 else f"({lin(*e)})"
    return P("Шидэт квадратын мөр, багана, диагональ бүрийн тоонуудын нийлбэр тэнцүү байдаг. $x$-ийг олоорой.", "In a magic square every row, column and diagonal has the same sum. Find $x$.", X(x),
             [w(X(s), "partial-answer", "Энэ нь нэг мөрийн нийлбэр.", "That is the sum of a row."), w(X(M[1][1]), "partial-answer", "Энэ нь дунд нүдний тоо.", "That is the number in the middle square."), *both(a, b, c, d)],
             (f"Дээд мөр ба баруун дээд булангаас эхэлсэн диагональ: ${g(e1)} + {g(e2)} + {n} = {n} + {g(mid)} + {g(low)}$. Эндээс ${lin(a, b)} = {lin(c, d)}$, $x = {x}$.", f"The top row and the diagonal from the top right corner: ${g(e1)} + {g(e2)} + {n} = {n} + {g(mid)} + {g(low)}$. So ${lin(a, b)} = {lin(c, d)}$, $x = {x}$."),
             ("Гурван нүд нь бүгд бөглөгдсөн мөр ба диагоналийг олоорой.", "Find a row and a diagonal whose three squares are all filled."), sol(f"{a}*x+({b})", f"{c}*x+({d})", x) + [f"Eq({M[0][0]}+({M[0][1]}), {M[1][1]}+({M[2][0]}))"], fig=drawn(ps, ob, tx, height=190))


@B.kind("reverse", 2, [("kx + 5 = 2x - k", "k*x+5", "2*x-k", -2, 9, "-2k + 5 = -4 - k,\\ -k = -9", 3), ("5x - k = kx + 1", "5*x-k", "k*x+1", 2, 3, "10 - k = 2k + 1,\\ 9 = 3k", 9), ("k(x + 1) = 3x - k", "k*(x+1)", "3*x-k", -4, 6, "-3k = -12 - k,\\ -2k = -12", 3)])
def _(e, l, r, x, k, work, bad):
    return P(f"${e}$ тэгшитгэлийн шийд нь $x = {x}$. $k$-г олоорой.", f"The solution of ${e}$ is $x = {x}$. Find $k$.", X(k, "k"),
             [w(X(bad, "k"), "moved-without-sign", "$k$-тай гишүүнийг нөгөө талд шилжүүлэхдээ тэмдгийг нь өөрчлөөгүй байна.", "A term with $k$ was moved to the other side without changing its sign."),
              w(X(-k, "k"), "sign-lost", "Тэмдэг эсрэг байна. Олсон $k$-гаа орлуулж шалгаарай.", "The sign is the wrong way round. Substitute your $k$ to check."),
              w(X(x, "k"), "partial-answer", "Энэ нь $x$-ийн утга. Бодлогод $k$-г асуусан.", "That is the value of $x$. The question asks for $k$.")],
             (f"$x = {x}$ гэж орлуулна: ${work}$, $k = {k}$.", f"Substitute $x = {x}$: ${work}$, $k = {k}$."),
             ("$x$-ийн оронд шийдийг тавихад $k$-тай тэгшитгэл гарна.", "Putting in the solution for $x$ leaves an equation in $k$."), [f"Eq(({l}).subs(x, {x}).subs(k, {k}), ({r}).subs(x, {x}).subs(k, {k}))", f"Ne(diff(({l}-({r})).subs(k, {k}), x), 0)"])


@B.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    div = ("$x$-ийн коэффициентод хуваах үлджээ.", "It still has to be divided by the coefficient of $x$.")
    mn, en, e, l, r, x, wr = [
        ("$5x - 7$ илэрхийллийн утга $2x + 8$ илэрхийллийн утгаас $6$-аар их", "is the value of $5x - 7$ greater by $6$ than the value of $2x + 8$", "5x - 7 = 2x + 8 + 6", "5*x-7", "2*x+14", 7,
         [(3, "reversed-relation", "Их талыг нь дахин ихэсгэжээ. $6$-г бага талд нь нэмж тэнцүүлнэ.", "The larger side was made larger still. Add $6$ to the smaller side."), (5, "missed-fixed", "Энэ утганд хоёр илэрхийлэл тэнцүү. Зөрүү нь $6$ байх ёстой.", "Here the two expressions are equal. They must differ by $6$."), (21, "forgot-to-divide", *div)]),
        ("$3x + 4$ илэрхийллийн утга $7x - 2$ илэрхийллийн утгаас $10$-аар бага", "is the value of $3x + 4$ smaller by $10$ than the value of $7x - 2$", "3x + 4 = 7x - 2 - 10", "3*x+4", "7*x-12", 4,
         [(-1, "reversed-relation", "Бага талыг нь дахин багасгажээ. $10$-ыг их талаас нь хасаж тэнцүүлнэ.", "The smaller side was made smaller still. Subtract $10$ from the larger side."), (Q(3, 2), "missed-fixed", "Энэ утганд хоёр илэрхийлэл тэнцүү. Зөрүү нь $10$ байх ёстой.", "Here the two expressions are equal. They must differ by $10$."), (16, "forgot-to-divide", *div)]),
        ("$2x + 9$ илэрхийллийн утга $x - 3$ илэрхийллийн утгаас $5$ дахин их", "is the value of $2x + 9$ equal to $5$ times the value of $x - 3$", "2x + 9 = 5(x - 3)", "2*x+9", "5*(x-3)", 8,
         [(Q(-16, 3), "reversed-relation", "Их талыг нь дахин $5$-аар үржүүлжээ. Бага талыг нь үржүүлж тэнцүүлнэ.", "The larger side was multiplied by $5$ once more. Multiply the smaller side."), (4, "distribute-first-term-only", "$5$-аар $x$ ба $-3$ хоёуланг нь үржүүлнэ.", "The $5$ multiplies both $x$ and $-3$."), (24, "forgot-to-divide", *div)])][i]
    return P(f"$x$-ийн ямар утганд {mn} байх вэ?", f"For which $x$ {en}?", X(x), [w(X(v), t, m, n) for v, t, m, n in wr],
             (f"${e}$. Эндээс $x = {x}$.", f"${e}$. So $x = {x}$."), ("Аль талыг өөрчилбөл хоёр тал тэнцэх вэ?", "Which side has to be changed to make the two equal?"), sol(l, r, x))


@B.kind("figure", 2, [((5, -1), (2, 3), (1, 4)), ((4, 2), (1, 5), (2, 0)), ((6, -5), (2, 1), (3, 0))])
def _(p, t, s):
    a, b, c, d = p[0], p[1], t[0] + s[0], t[1] + s[1]
    x = Q(d - b, a - c)
    L, T, M = (e[0] * x + e[1] for e in (p, t, s))
    assert L == T + M and min(T, M) > 0
    T_ = 8 * float(T) / float(L)
    ps = {"a": (0, 0), "b": (8, 0), "c": (8, 1.7), "d": (T_, 1.7), "e": (T_, 3.6), "f": (0, 3.6)}
    fig = drawn(ps, [polygon(*"abcdef")], [(4, -0.6, mi(lin(*p))), (T_ / 2, 4.1, mi(lin(*t))), ((T_ + 8) / 2, 2.2, mi(lin(*s)))], height=170)
    return P("Зурган дээрх дүрсийн бүх өнцөг тэгш. Хэвтээ талуудын уртыг см-ээр тэмдэглэжээ. $x$-ийг олоорой.", "All the corners of the figure are right angles. The lengths of its horizontal sides are marked in cm. Find $x$.", X(x),
             [w(X(Q(t[1] - b, a - t[0])), "missed-part", "Доод талыг зөвхөн хамгийн дээд талтай тэнцүүлжээ. Дунд өндөрт байгаа хэвтээ тал бас орно.", "The bottom side was set equal to the top side alone. The horizontal side at the middle height counts as well."), *both(a, b, c, d)],
             (f"Доод тал нь дээрх хоёр хэвтээ талын нийлбэртэй тэнцүү: ${lin(*p)} = {lin(c, d)}$, $x = {x}$.", f"The bottom side equals the sum of the two horizontal sides above it: ${lin(*p)} = {lin(c, d)}$, $x = {x}$."),
             ("Доод талын урт дээрх ямар хоёр талын нийлбэр вэ?", "Which two sides above add up to the bottom side?"), sol(f"{a}*x+({b})", f"({t[0]}*x+{t[1]})+({s[0]}*x+{s[1]})", x), fig=fig)


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Дасгал: зөвхөн нэг алхам", "Drill: one step only"),
         ("Тэгшитгэлийг бүтнээр нь бодохгүй. Зөвхөн асуусан алхмыг бичнэ.", "Do not solve the whole equation. Write only the step asked for."),
         ("Бутархай арилгах, хаалт нээх, өгүүлбэрийг тэгшитгэлээр бичих алхам.", "Clear fractions, open brackets, and put a sentence into an equation."),
         ("Үржүүлэхдээ гишүүн бүрийг үржүүлнэ. Бутархайн зураас хаалтын үүрэг гүйцэтгэнэ.", "Multiply every term. A fraction bar works like a bracket."))


@C.kind("stripped-drill", 1, [(12, 0), (4, 1), (3, 2)])
def _(k, i):
    mn, en = [(f"Сургуулийн нэг багшид ${k}$ сурагч ногдоно. Сурагчийн тоог $x$, багшийн тоог $y$ гэе.", f"A school has ${k}$ pupils for every teacher. Let $x$ be the number of pupils and $y$ the number of teachers."),
              (f"Сүрэгт хонь ямаанаас ${k}$ дахин олон байна. Хонины тоог $x$, ямааны тоог $y$ гэе.", f"A herd has ${k}$ times as many sheep as goats. Let $x$ be the number of sheep and $y$ the number of goats."),
              (f"Аялалд явсан нэг том хүнд ${k}$ хүүхэд ногдоно. Хүүхдийн тоог $x$, том хүний тоог $y$ гэе.", f"On a trip there are ${k}$ children for every adult. Let $x$ be the number of children and $y$ the number of adults.")][i]
    return P(f"{mn} $x$ ба $y$-ийг холбосон тэгшитгэл бичээрэй.", f"{en} Write an equation that connects $x$ and $y$.", f"$x = {k}y$",
             [w(f"${k}x = y$", "reversed-relation", f"$y = 1$ гэж шалгаарай. Энэ үед $x = {k}$ байх ёстой.", f"Test $y = 1$. Then $x$ must be ${k}$."),
              w(f"$x = y + {k}$", "wrong-operation", f"Энэ нь «{W(k, 'ins')} олон» гэсэн үг. Энд «${k}$ дахин олон» байна.", f"That says “${k}$ more”. Here it is “${k}$ times as many”."),
              w(f"$x + y = {k}$", "wrong-operation", f"Энэ нь нийтдээ ${k}$ гэсэн үг.", f"That says there are ${k}$ altogether.")],
             (f"$y = 1$ бол $x = {k}$, $y = 2$ бол $x = {2*k}$. Иймд $x = {k}y$.", f"If $y = 1$ then $x = {k}$, if $y = 2$ then $x = {2*k}$. So $x = {k}y$."),
             ("$y$-д жижиг тоо өгөөд $x$-ийг олж үзээрэй.", "Give $y$ a small value and see what $x$ is."), [f"Eq(({k}*y).subs(y, 1), {k})", f"Eq(({k}*y).subs(y, 2), {2*k})"])


@C.kind("figure", 1, [(0,), (1,), (2,)])
def _(i):
    x2, x5 = F("x", 2), F("x", 5)
    e1, op2, e3, op3, a, wr, ck, h = [
        ("5(x - 2) = 3x + 4", ("хаалт нээсэн", "brackets opened"), "2x - 10 = 4", ("хоёр талаас $3x$ хассан", "$3x$ subtracted from both sides"), "5x - 10 = 3x + 4",
         [("5x - 2 = 3x + 4", "distribute-first-term-only", "$5$-аар $-2$-ыг бас үржүүлнэ.", "The $5$ multiplies the $-2$ as well."), ("5x + 10 = 3x + 4", "distribute-sign", "$5 \\cdot (-2)$ үржвэр сөрөг байна.", "$5 \\cdot (-2)$ is negative."), ("5x + 3 = 3x + 4", "wrong-operation", "$5$ ба $-2$-ыг үржүүлэхийн оронд нэмжээ.", "$5$ and $-2$ were added instead of multiplied.")], ["Eq(expand(5*(x-2)-(5*x-10)), 0)", "Eq(expand((5*x-10)-(3*x+4)), 2*x-14)"], ("$5$-аар хаалтан доторх гишүүн бүрийг үржүүлээрэй.", "Multiply every term in the bracket by $5$.")),
        ("4x + 12 - 5 = x - 2", ("төсөөтэй гишүүдийг нэгтгэсэн", "like terms combined"), "3x + 7 = -2", ("хоёр талаас $x$ хассан", "$x$ subtracted from both sides"), "4x + 7 = x - 2",
         [("4x + 17 = x - 2", "sign-lost", "$5$-ыг хасах ёстой байтал нэмжээ.", "The $5$ was added instead of subtracted."), ("16x - 5 = x - 2", "unlike-terms", "$4x$ ба $12$ төсөөтэй гишүүд биш.", "$4x$ and $12$ are not like terms."), ("4x - 7 = x - 2", "sign-lost", "$12 - 5$ ялгавар эерэг байна.", "$12 - 5$ is positive.")], ["Eq(12-5, 7)", "Eq(expand((4*x+7)-(x-2)), 3*x+9)"], ("Зүүн талын аль хоёр гишүүн төсөөтэй вэ?", "Which two terms on the left are alike?")),
        (f"{x2} + 1 = {x5} + 4", ("хоёр талыг $10$-аар үржүүлсэн", "both sides multiplied by $10$"), "3x + 10 = 40", ("хоёр талаас $2x$ хассан", "$2x$ subtracted from both sides"), "5x + 10 = 2x + 40",
         [("5x + 1 = 2x + 4", "multiplied-one-term", "$1$ ба $4$-ийг мөн $10$-аар үржүүлнэ.", "The $1$ and the $4$ are multiplied by $10$ as well."), ("2x + 10 = 5x + 40", "inverted", f"$10 \\cdot {x2} = 5x$, харин $10 \\cdot {x5} = 2x$.", f"$10 \\cdot {x2} = 5x$ and $10 \\cdot {x5} = 2x$."), ("5x + 10 = 2x + 4", "multiplied-one-term", "Баруун талын $4$-ийг үржүүлээгүй байна.", "The $4$ on the right was not multiplied.")], ["Eq(expand(10*(x/2+1)), 5*x+10)", "Eq(expand(10*(x/5+4)), 2*x+40)"], ("Гишүүн бүрийг $10$-аар үржүүлээрэй.", "Multiply every term by $10$."))][i]
    t = lambda h_, k: table(h_, [["$1$", f"${e1}$", ("анхны тэгшитгэл", "the original")[k]], ["$2$", "?", op2[k]], ["$3$", f"${e3}$", op3[k]]])
    return P(f"Бодолтын хоёр дахь мөр арчигджээ. Тэр мөрийн тэгшитгэлийг бичээрэй.{t(['Мөр', 'Тэгшитгэл', 'Хийсэн үйлдэл'], 0)}", f"The second line of this solution has been rubbed out. Write the equation in that line.{t(['Line', 'Equation', 'What was done'], 1)}", f"${a}$",
             [w(f"${e}$", g, m, n) for e, g, m, n in wr],
             (f"Хоёр дахь мөр нь ${a}$. Үүнээс гурав дахь мөр шууд гарна.", f"The second line is ${a}$. The third line follows from it at once."), h, ck)


@C.kind("stripped-drill", 1, [(0,), (1,), (2,)])
def _(i):
    e, n, a, wr, ck = [
        ("0.25x - 1.3 = 0.4", 100, "25x - 130 = 40", [("25x - 13 = 4", "drop"), ("25x - 130 = 4", "one"), ("2.5x - 13 = 4", "ten")], [("0.25", 25), ("1.3", 130), ("0.4", 40)]),
        ("1.2x + 0.05 = 3", 100, "120x + 5 = 300", [("12x + 5 = 3", "drop"), ("120x + 5 = 3", "one"), ("12x + 0.5 = 30", "ten")], [("1.2", 120), ("0.05", 5), ("3", 300)]),
        ("0.6 - 0.125x = 2", 1000, "600 - 125x = 2000", [("6 - 125x = 2", "drop"), ("600 - 125x = 2", "one"), ("60 - 12.5x = 200", "ten")], [("0.6", 600), ("0.125", 125), ("2", 2000)])][i]
    fb = {"drop": ("decimal-point-dropped", ("Аравтын цэгийг зүгээр л арилгаж болохгүй. Гишүүн бүрийг нэг ижил тоогоор үржүүлнэ.", "The decimal point cannot simply be dropped. Every term is multiplied by the same number.")),
          "one": ("one-side-only", ("Баруун талыг мөн ижил тоогоор үржүүлнэ.", "The right side has to be multiplied by the same number.")),
          "ten": ("partial-answer", ("Аравтын бутархай үлдсэн байна. Илүү их тоогоор үржүүлнэ.", "A decimal is still left. Multiply by a larger number."))}
    return P(f"${e}$ тэгшитгэлийн хоёр талыг $10$, $100$, $1000$ тооны аль нэгээр үржүүлж, бүх аравтын бутархайг арилгаарай. Тохирох хамгийн бага тоог нь авна. Гарсан тэгшитгэлийг бичээрэй.", f"Multiply both sides of ${e}$ by the smallest of $10$, $100$, $1000$ that removes every decimal. Write the equation you get.", f"${a}$",
             [(f"${t}$", *fb[g]) for t, g in wr],
             (f"{W(n, 'ins')} үржүүлнэ: ${a}$.", f"Multiply by ${n}$: ${a}$."), ("Аль тоо аравтын цэгийн ард хамгийн олон оронтой вэ?", "Which number has the most digits after the decimal point?"), [f"Eq(Rational('{p}')*{n}, {q})" for p, q in ck])


@C.kind("stripped-drill", 2, [(2, 3, 4, 6), (1, -2, 3, 5), (3, 4, 2, 3)])
def _(c, b, m, n):
    L = math.lcm(m, n)
    u, v = L // m, L // n
    e = f"{c} - {F(lin(1, -b), m)} = {F('x', n)}"
    E = lambda t: f"${t} - {u}x = {lin(v, 0)}$"
    good = c * L + u * b
    return P(f"${e}$ тэгшитгэлийн хоёр талыг {W(L, 'ins')} үржүүлээд, бутархайгүй, хаалтгүй бичиж, зүүн талыг хялбарчлаарай.", f"Multiply both sides of ${e}$ by ${L}$, write the result without fractions or brackets, and simplify the left side.", E(good),
             [w(E(c * L - u * b), "distribute-sign", "Бутархайн өмнөх хасах тэмдэг хүртвэрийн хоёр гишүүнд хоёуланд нь хамаарна.", "The minus in front of the fraction applies to both terms of the numerator."),
              w(E(c + u * b), "multiplied-one-term", f"${c}$ гэсэн бүхэл тоог үржүүлээгүй байна.", f"The whole number ${c}$ was not multiplied."),
              w(E(c * L + b), "distribute-first-term-only", f"{W(u, 'ins')} хүртвэрийн хоёр гишүүнийг хоёуланг нь үржүүлнэ.", f"The ${u}$ multiplies both terms of the numerator.")],
             (f"${c*L} - {u}({lin(1, -b)}) = {lin(v, 0)}$, эндээс ${good} - {u}x = {lin(v, 0)}$.", f"${c*L} - {u}({lin(1, -b)}) = {lin(v, 0)}$, so ${good} - {u}x = {lin(v, 0)}$."),
             ("Бутархайн хүртвэрийг хаалтад аваарай.", "Put the numerator in brackets."), [f"Eq(expand({L}*({c}-(x-({b}))/{m}) - ({good}-{u}*x)), 0)", f"Eq({L}*x/{n}, {v}*x)"])


@C.kind("reverse", 2, [(0,), (1,), (2,)])
def _(i):
    a, b, k, wr, ck = [
        (f"{F(2, 3)}x - 4 = 6", "x - 6 = 9", Q(3, 2), [(Q(2, 3), "inverted", "Энэ нь $x$-ийн коэффициент. Түүгээр үржүүлбэл шинэ коэффициент $1$ болохгүй.", "That is the coefficient of $x$. Multiplying by it does not make the new coefficient $1$."), (3, "partial-answer", "$3$-аар үржүүлбэл $x$ биш, $2x$ гарна.", "Multiplying by $3$ gives $2x$, not $x$."), (-2, "wrong-operation", "$-4$ дээр $-2$-ыг нэмбэл $-6$ гарах ч хоёр талыг үржүүлсэн, нэмээгүй.", "Adding $-2$ to $-4$ gives $-6$, but the sides were multiplied, not added to.")], [("2/3", 1), ("-4", -6), ("6", 9)]),
        ("12x + 30 = 18", "2x + 5 = 3", Q(1, 6), [(6, "inverted", "Хоёр талыг $6$-д хуваасантай адил. Энэ нь ямар тоогоор үржүүлсэнтэй адил вэ?", "It is the same as dividing both sides by $6$. Which multiplication does that?"), (2, "partial-answer", "Энэ нь $x$-ийн шинэ коэффициент.", "That is the new coefficient of $x$."), (-10, "wrong-operation", "Энэ нь $x$-ийн хоёр коэффициентын зөрүү. Хоёр талыг үржүүлсэн, нэмээгүй.", "That is the difference of the two coefficients of $x$. The sides were multiplied, not added to.")], [("12", 2), ("30", 5), ("18", 3)]),
        (f"{F('x', 4)} - {F(1, 2)} = 3", "-x + 2 = -12", -4, [(4, "sign-lost", "Гишүүн бүрийн тэмдэг мөн өөрчлөгдсөн байна.", "The sign of every term has changed too."), (-1, "partial-answer", "$-1$-ээр үржүүлбэл зөвхөн тэмдэг нь өөрчлөгдөнө. Бутархай үлдэнэ.", "Multiplying by $-1$ changes only the signs. The fractions stay."), (Q(-1, 4), "inverted", "Энэ тоогоор үржүүлбэл хоёр дахь тэгшитгэлээс эхнийх нь гарна.", "Multiplying by this number leads from the second equation back to the first.")], [("1/4", -1), ("-1/2", 2), ("3", -12)])][i]
    return P(f"${a}$ тэгшитгэлийн хоёр талыг нэг тоогоор үржүүлэхэд ${b}$ гарчээ. Тэр тоог бичээрэй.", f"Both sides of ${a}$ were multiplied by one number, and the result was ${b}$. Write that number.", N_(k),
             [w(N_(v), t, m, n) for v, t, m, n in wr],
             (f"Баруун тал: ${ck[2][0]} \\cdot {br(k)} = {ck[2][1]}$. Зүүн талын гишүүн бүр мөн ийм тоогоор үржигдсэн.", f"On the right: ${ck[2][0]} \\cdot {br(k)} = {ck[2][1]}$. Every term on the left was multiplied by the same number."),
             ("Баруун талын хоёр тоог жишээрэй.", "Compare the two numbers on the right."), [f"Eq(({p})*({S(k)}), {q})" for p, q in ck])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хаалт, бутархай, аравтын бутархай", "Brackets, fractions and decimals"),
         ("Хаалтыг дотроос нь нээж, бутархайг нэг үржүүлгээр арилгана.", "Open brackets from the inside and clear the fractions with one multiplication."),
         ("Давхар хаалт, бутархай, аравтын бутархай хуваарьтай тэгшитгэлийг бодох.", "Solve equations with nested brackets, fractions and decimal denominators."),
         ("Хаалт эсвэл бутархайн өмнө хасах тэмдэг байвал дотор талын гишүүн бүрийн тэмдэг солигдоно.", "A minus in front of a bracket or a fraction changes the sign of every term inside."))


@D.kind("direct", 2, [(0,), (1,), (2,)])
def _(i):
    e, l, r, x, k1, k2, line, wr = [
        (f"{F('x', '0.2')} - {F('x', '0.5')} = 9", "5*x-2*x", "9", 3, ("0.2", 5), ("0.5", 2), "5x - 2x = 9", [(-30, "wrong-operation", "$x$-ийг $0.2$ ба $0.5$-д хуваахын оронд эдгээр тоогоор үржүүлжээ.", "$x$ was multiplied by $0.2$ and $0.5$ instead of divided."), (-3, "inverted", "$0.2$-т хуваахыг $2$-оор, $0.5$-д хуваахыг $5$-аар үржүүлэхтэй адил гэж бодсон байна.", "Dividing by $0.2$ was taken for multiplying by $2$, and dividing by $0.5$ for multiplying by $5$."), (9, "forgot-to-divide", *WHY["forgot-to-divide"])]),
        (f"{F('x', '0.25')} + {F('x', '0.5')} = 3", "4*x+2*x", "3", Q(1, 2), ("0.25", 4), ("0.5", 2), "4x + 2x = 3", [(4, "wrong-operation", "$x$-ийг $0.25$ ба $0.5$-д хуваахын оронд эдгээр тоогоор үржүүлжээ.", "$x$ was multiplied by $0.25$ and $0.5$ instead of divided."), (2, "inverted", "$6x = 3$ тэгшитгэлд хуваалтыг урвуу хийжээ.", "In $6x = 3$ the division was done upside down."), (Q(1, 10), "inverted", "$0.25$-д хуваахыг $25$-аар, $0.5$-д хуваахыг $5$-аар үржүүлэхтэй адил гэж бодсон байна.", "Dividing by $0.25$ was taken for multiplying by $25$, and dividing by $0.5$ for multiplying by $5$.")]),
        (f"{F('x', '0.1')} - 12 = {F('x', '0.5')}", "10*x-12", "2*x", Q(3, 2), ("0.1", 10), ("0.5", 2), "10x - 12 = 2x", [(-30, "wrong-operation", "$x$-ийг $0.1$ ба $0.5$-д хуваахын оронд эдгээр тоогоор үржүүлжээ.", "$x$ was multiplied by $0.1$ and $0.5$ instead of divided."), (-3, "inverted", "$0.1$-д хуваахыг $1$-ээр, $0.5$-д хуваахыг $5$-аар үржүүлэхтэй адил гэж бодсон байна.", "Dividing by $0.1$ was taken for multiplying by $1$, and dividing by $0.5$ for multiplying by $5$."), (1, "moved-without-sign", "$2x$-ийг нөгөө талд шилжүүлэхдээ тэмдгийг нь өөрчлөөгүй байна.", "$2x$ was moved to the other side without changing its sign.")])][i]
    f1, f2 = F("x", k1[0]), F("x", k2[0])
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", X(x), [w(X(v), t, m, n) for v, t, m, n in wr],
             (f"${f1} = {k1[1]}x$, ${f2} = {k2[1]}x$. Иймд ${line}$, $x = {rat(x)}$.", f"${f1} = {k1[1]}x$ and ${f2} = {k2[1]}x$. So ${line}$, $x = {rat(x)}$."),
             (f"${F(1, k1[0])}$ бутархай ямар бүхэл тоотой тэнцүү вэ?", f"Which whole number is equal to ${F(1, k1[0])}$?"), sol(l, r, x) + [f"Eq(1/Rational('{k}'), {v})" for k, v in (k1, k2)])


@D.kind("direct", 2, [(3, 3, 2, 3, 4), (1, 2, 3, 10, 2), (5, -5, 4, -1, 3)])
def _(c, b, m, f, n):
    L = math.lcm(m, n)
    u, v = L // m, L // n
    x = Q(c * L + u * b - v * f, u + v)
    assert x.q == 1
    e = f"{c} - {F(lin(1, -b), m)} = {F(lin(1, f), n)}"
    vb = f"{v}({lin(1, f)})" if v > 1 else lin(1, f)
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", X(x),
             [w(X(Q(c * L - u * b - v * f, u + v)), "distribute-sign", "Бутархайн өмнөх хасах тэмдэг хүртвэрийн хоёр дахь гишүүнд бас хамаарна.", "The minus in front of the fraction applies to the second term of the numerator as well."),
              w(X(Q(c + u * b - v * f, u + v)), "multiplied-one-term", f"${c}$ гэсэн бүхэл тоог {W(L, 'ins')} үржүүлээгүй байна.", f"The whole number ${c}$ was not multiplied by ${L}$."), (X(-x), "sign-lost")],
             (f"{W(L, 'ins')} үржүүлнэ: ${c*L} - {u}({lin(1, -b)}) = {vb}$, ${lin(-u, c*L+u*b)} = {lin(v, v*f)}$, $x = {x}$.", f"Multiply by ${L}$: ${c*L} - {u}({lin(1, -b)}) = {vb}$, ${lin(-u, c*L+u*b)} = {lin(v, v*f)}$, $x = {x}$."),
             ("Үржүүлсний дараа хүртвэр бүрийг хаалттай нь үлдээгээрэй.", "After multiplying, keep each numerator in brackets."), sol(f"{c}-(x-({b}))/{m}", f"(x+({f}))/{n}", x))


@D.kind("multi-step", 2, [(0,), (1,), (2,)])
def _(i):
    e, l, r, x, work, wr = [
        ("5 - 2\\left[x - 3(x + 1)\\right] = 27", "5-2*(x-3*(x+1))", "27", 4, "5 - 2(-2x - 3) = 27,\\ 5 + 4x + 6 = 27,\\ 4x = 16",
         [(7, "distribute-sign", "$-3(x + 1)$-ийг нээхэд $-3x - 3$ гарна, $-3x + 3$ биш.", "$-3(x + 1)$ opens to $-3x - 3$, not to $-3x + 3$."), (5, "distribute-first-term-only", "$-3$-аар $1$-ийг бас үржүүлнэ.", "The $-3$ multiplies the $1$ as well."), (-7, "distribute-sign", "$-2$-оор $-2x - 3$-ыг үржүүлэхэд хоёр гишүүн хоёулаа эерэг болно.", "When $-2$ multiplies $-2x - 3$, both terms become positive.")]),
        ("3\\left[2x - (x - 4)\\right] = x + 2", "3*(2*x-(x-4))", "x+2", -5, "3(x + 4) = x + 2,\\ 3x + 12 = x + 2,\\ 2x = -10",
         [(7, "distribute-sign", "$-(x - 4)$-ийг нээхэд $-x + 4$ гарна.", "$-(x - 4)$ opens to $-x + 4$."), (-1, "distribute-first-term-only", "$3$-аар $4$-ийг бас үржүүлнэ.", "The $3$ multiplies the $4$ as well."), (5, "sign-lost", *WHY["sign-lost"])]),
        ("x - \\left[4 - 2(x - 5)\\right] = 1", "x-(4-2*(x-5))", "1", 5, "x - (14 - 2x) = 1,\\ 3x - 14 = 1,\\ 3x = 15",
         [(Q(-5, 3), "distribute-sign", "$-2(x - 5)$-ыг нээхэд $-2x + 10$ гарна, $-2x - 10$ биш.", "$-2(x - 5)$ opens to $-2x + 10$, not to $-2x - 10$."), (-15, "distribute-sign", "Гадна талын хасах тэмдэг $-2x$-д бас хамаарна.", "The outer minus applies to $-2x$ as well."), (Q(10, 3), "distribute-first-term-only", "$-2$-оор $-5$-ыг бас үржүүлнэ.", "The $-2$ multiplies the $-5$ as well.")])][i]
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", X(x), [w(X(v), t, m, n) for v, t, m, n in wr],
             (f"Эхлээд дотор талын хаалтыг нээнэ: ${work}$, $x = {x}$.", f"Open the inner bracket first: ${work}$, $x = {x}$."), ("Дөрвөлжин хаалтан доторхыг эхлээд хялбарчлаарай.", "First simplify what is in the square brackets."), sol(l, r, x))


@D.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    x2, x3 = F("x", 2), F("x", 3)
    near = ("Энэ нь тэмдэглэсэн өнцгийн хамар өнцөг.", "That is the angle next to a marked one.")
    t1, t2, l, x, a, vert, eqn, wr = [
        ("(x/2 + 40)°", "(2x/3 + 25)°", "x/2+40", 90, 85, True, f"{x2} + 40 = {F('2x', 3)} + 25", [(90, "partial-answer", "Энэ нь $x$-ийн утга.", "That is the value of $x$."), (95, "wrong-angle", *near), (45, "partial-answer", f"Энэ нь зөвхөн ${x2}$. $40$-ийг нэмээгүй байна.", f"That is only ${x2}$. The $40$ was not added.")]),
        ("(x/3 + 20)°", "(x/2 + 60)°", "x/3+20", 120, 60, False, f"{x3} + 20 + {x2} + 60 = 180", [(120, "partial-answer", "Энэ нь том өнцөг. Багынх нь хэмжээг асуусан.", "That is the larger angle. The smaller one is asked for."), (40, "partial-answer", f"Энэ нь зөвхөн ${x3}$. $20$-ийг нэмээгүй байна.", f"That is only ${x3}$. The $20$ was not added."), (90, "wrong-angle", "Хоёр өнцөг хоорондоо тэнцүү биш.", "The two angles are not equal.")]),
        ("(3x/4 + 10)°", "(x − 20)°", "3*x/4+10", 120, 100, True, f"{F('3x', 4)} + 10 = x - 20", [(120, "partial-answer", "Энэ нь $x$-ийн утга.", "That is the value of $x$."), (80, "wrong-angle", *near), (90, "partial-answer", f"Энэ нь зөвхөн ${F('3x', 4)}$. $10$-ыг нэмээгүй байна.", f"That is only ${F('3x', 4)}$. The $10$ was not added.")])][i]
    if vert:  # the marked angles open to the right and to the left
        h = math.radians(a) / 2
        c, s = 5 * math.cos(h), 5 * math.sin(h)
        fig = drawn({"O": (0, 0), "A": (c, s), "B": (c, -s), "C": (-c, s), "D": (-c, -s)}, [seg("A", "D"), seg("B", "C"), ang("O", "A", "B"), ang("O", "C", "D")], [(3.3, 0, t1), (-3.3, 0, t2)], height=190)
        q = ("Хоёр шулуун огтлолцжээ. Тэмдэглэсэн нэг өнцгийн хэмжээг градусаар олоорой.", "Two straight lines cross. Find the size of one marked angle in degrees.")
        s_ = ("Босоо өнцгүүд тэнцүү", "Vertical angles are equal")
        ck = sol("x/2+40", "2*x/3+25", x) if i == 0 else sol("3*x/4+10", "x-20", x)
    else:
        g = math.radians(a)
        fig = drawn({"O": (0, 0), "A": (5, 0), "B": (-5, 0), "C": (3.6 * math.cos(g), 3.6 * math.sin(g))}, [seg("A", "B"), seg("O", "C"), ang("O", "A", "C"), ang("O", "B", "C")], [(3, 0.7, t1), (-2.1, 1.1, t2)], height=170)
        q = ("Шулууны нэг цэгээс цацраг татжээ. Тэмдэглэсэн хоёр өнцгийн багынх нь хэмжээг градусаар олоорой.", "A ray is drawn from a point of a straight line. Find the size of the smaller marked angle in degrees.")
        s_ = ("Хамар өнцгүүдийн нийлбэр $180°$", "The two angles add up to $180°$")
        ck = sol("x/3+20+x/2+60", "180", x)
    d = lambda v: f"${v}°$"
    return P(q[0], q[1], d(a), [w(d(v), t, m, n) for v, t, m, n in wr],
             (f"{s_[0]}: ${eqn}$. $x = {x}$, өнцөг нь ${a}°$.", f"{s_[1]}: ${eqn}$. $x = {x}$, and the angle is ${a}°$."),
             ("Зургийн хоёр өнцөг ямар холбоотой вэ?", "How are the two angles in the picture related?"), ck + [f"Eq(({l}).subs(x, {x}), {a})"], fig=fig)


@D.kind("reverse", 3, [(0,), (1,), (2,)])
def _(i):
    e, l, r, x, a, work, wr = [
        (f"{F('x + a', 3)} = {F('x', 2)} - 1", "(x+a)/3", "x/2-1", 10, 2, f"{F('10 + a', 3)} = 4,\\ 10 + a = 12", [(-2, "sign-lost", "$10 + a = 12$ тэгшитгэлээс $a$-г дахин олоорой.", "Find $a$ from $10 + a = 12$ again."), (22, "moved-without-sign", "$10$-ыг хасахын оронд нэмжээ.", "$10$ was added instead of subtracted."), (-6, "one-side-only", "Баруун талын $4$-ийг $3$-аар үржүүлээгүй байна.", "The $4$ on the right was not multiplied by $3$.")]),
        (f"{F('2x - a', 5)} = x + 3", "(2*x-a)/5", "x+3", -4, -3, f"{F('-8 - a', 5)} = -1,\\ -8 - a = -5", [(3, "sign-lost", "$-a = 3$ гарна. $a$-гийн тэмдгийг анхаараарай.", "The line is $-a = 3$. Watch the sign of $a$."), (13, "moved-without-sign", "$-8$-ыг нөгөө талд шилжүүлэхдээ тэмдгийг нь өөрчлөөгүй байна.", "$-8$ was moved to the other side without changing its sign."), (-7, "one-side-only", "Баруун талын $-1$-ийг $5$-аар үржүүлээгүй байна.", "The $-1$ on the right was not multiplied by $5$.")]),
        (f"{F('x', 4)} + {F('a', 6)} = {F('x + a', 5)}", "x/4+a/6", "(x+a)/5", 8, 12, f"2 + {F('a', 6)} = {F('8 + a', 5)},\\ 60 + 5a = 48 + 6a", [(-12, "sign-lost", "$60 + 5a = 48 + 6a$ тэгшитгэлээс $a$-г дахин олоорой.", "Find $a$ from $60 + 5a = 48 + 6a$ again."), (-46, "multiplied-one-term", "$2$ гэсэн бүхэл тоог $30$-аар үржүүлээгүй байна.", "The whole number $2$ was not multiplied by $30$."), (108, "moved-without-sign", "$48$-ыг нөгөө талд шилжүүлэхдээ тэмдгийг нь өөрчлөөгүй байна.", "$48$ was moved to the other side without changing its sign.")])][i]
    return P(f"${e}$ тэгшитгэлийн шийд нь $x = {x}$. $a$-г олоорой.", f"The solution of ${e}$ is $x = {x}$. Find $a$.", X(a, "a"), [w(X(v, "a"), t, m, n) for v, t, m, n in wr],
             (f"$x = {x}$ гэж орлуулна: ${work}$, $a = {a}$.", f"Substitute $x = {x}$: ${work}$, $a = {a}$."), ("Шийдийг орлуулахад ганц үл мэдэгдэгч $a$ үлдэнэ.", "After substituting the solution, $a$ is the only unknown left."), [f"Eq(({l}).subs(x, {x}).subs(a, {a}), ({r}).subs(x, {x}).subs(a, {a}))"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Шийдийн тоо ба параметр", "Number of solutions and parameters"),
          ("$x$-ийн коэффициент тэг болох эсэхийг эхэлж харна.", "Look first at whether the coefficient of $x$ becomes zero."),
          ("Тэгшитгэл хэдэн шийдтэй болохыг, энэ нь параметрээс хэрхэн хамаарахыг тодорхойлох.", "Decide how many solutions an equation has and how that depends on a parameter."),
          ("$mx = n$ хэлбэрт оруулна. $m \\ne 0$ бол нэг шийдтэй. $m = 0$ бол $n$-ийг харна.", "Bring it to $mx = n$. If $m \\ne 0$ there is one solution. If $m = 0$, look at $n$."))
NONE, ALL = ("шийдгүй", "no solution"), ("төгсгөлгүй олон шийдтэй", "infinitely many solutions")
ONE = lambda v: (X(v), X(v))
HOWMANY = ("Тэгшитгэлийг бодоорой. «Шийдгүй» эсвэл «төгсгөлгүй олон шийдтэй» бол тэгж бичээрэй.", "Solve the equation. Write “no solution” or “infinitely many solutions” if that is the case.")


@E_.kind("direct", 1, [(0,), (1,), (2,)])
def _(i):
    e, good, wr, work, ck = [
        (f"{F('x', 2)} + {F('x', 3)} = {F('5x', 6)} + 1", NONE, [(ALL, "contradiction-missed", "$x$-тэй гишүүд арилсан ч $0 = 1$ үлдэнэ. Энэ нь худал.", "The $x$ terms go, but $0 = 1$ is left. That is false."), (ONE(0), "contradiction-missed", "$x = 0$-ийг орлуулбал $0 = 1$ гарна.", "Substituting $x = 0$ gives $0 = 1$."), (ONE(1), "contradiction-missed", "$x = 1$-ийг орлуулж шалгаарай. Хоёр тал $1$-ээр зөрнө.", "Substitute $x = 1$ to check. The sides differ by $1$.")], ("Зүүн тал нь $\\frac{5x}{6}$. Хоёр талаас үүнийг хасахад $0 = 1$ гэсэн худал тэнцэтгэл үлдэнэ.", "The left side is $\\frac{5x}{6}$. Subtracting it from both sides leaves the false statement $0 = 1$."), ["Eq(expand(x/2+x/3-5*x/6-1), -1)"]),
        (f"{F('3x - 6', 3)} = x - 2", ALL, [(NONE, "identity-missed", "Хоёр тал яг ижил. Дурын тоо орлуулж шалгаарай.", "The two sides are identical. Substitute any number to check."), (ONE(0), "identity-missed", "$x = 0$ тохирно, гэхдээ $x = 5$ ч бас тохирно.", "$x = 0$ works, but so does $x = 5$."), (ONE(2), "identity-missed", "$x = 2$ тохирно, гэхдээ $x = 5$ ч бас тохирно.", "$x = 2$ works, but so does $x = 5$.")], ("$\\frac{3x - 6}{3} = x - 2$ тул хоёр тал яг ижил. Энэ бол адилтгал.", "$\\frac{3x - 6}{3} = x - 2$, so the two sides are identical. This is an identity."), ["Eq(expand((3*x-6)/3-(x-2)), 0)"]),
        (f"{F('4x + 2', 2)} = x + 1", ONE(0), [(NONE, "zero-means-no-solution", "$x = 0$ нь жинхэнэ шийд. Шийдгүй гэдэг нь огт өөр.", "$x = 0$ is a real solution. That is different from having none."), (ALL, "identity-missed", "$x = 1$-ийг орлуулахад хоёр тал тэнцэхгүй.", "The sides are not equal when $x = 1$."), (ONE(-1), "divided-one-term", "$4x$ ба $2$ хоёуланг нь $2$-т хуваана.", "Both $4x$ and $2$ are divided by $2$.")], ("Зүүн тал нь $2x + 1$. $2x + 1 = x + 1$, эндээс $x = 0$.", "The left side is $2x + 1$. From $2x + 1 = x + 1$ we get $x = 0$."), ["Eq(expand((4*x+2)/2-(x+1)), x)"])][i]
    return P(f"${e}$. {HOWMANY[0]}", f"${e}$. {HOWMANY[1]}", good, [w(v, t, m, n) for v, t, m, n in wr], work, ("Эхлээд зүүн талыг хялбарчлаарай.", "Simplify the left side first."), ck)


@E_.kind("figure", 2, [([5, 8, None], [None, 4, 7]), ([4, None, 10], [None, 7, 10]), ([2, 6, None], [None, 9, 12])])
def _(l, r):
    fit = lambda v: next(Q(b - a, j - i) for i, a in enumerate(v) for j, b in enumerate(v) if a is not None and b is not None and j > i)
    a, c = fit(l), fit(r)
    b, d = (next(y - m * i for i, y in enumerate(v) if y is not None) for v, m in ((l, a), (r, c)))
    good = ONE(Q(d - b, a - c)) if a != c else ALL if b == d else NONE
    c_ = lambda v: "?" if v is None else f"${v}$"
    t = lambda L, R: table(["$x$", "$0$", "$1$", "$2$"], [[L, *map(c_, l)], [R, *map(c_, r)]])
    fill = ("Дутуу тоонуудыг нөхөж, хоёр мөрийн өсөлтийг жишээрэй.", "Fill in the missing numbers and compare how the two rows grow.")
    wr = [w(ALL, "identity-missed", *fill), w(NONE, "contradiction-missed", *fill), w(ONE(1), "one-step-off", *fill), w(ONE(2), "one-step-off", *fill), w(ONE(0), "one-step-off", *fill)]
    sv = rat(Q(d - b, a - c)) if a != c else ""
    fin = ("Хоёр тал яг ижил, бүх тоо шийд болно.", "The two sides are identical, so every number is a solution.") if good is ALL else (f"$x$ арилж, ${b} = {d}$ гэсэн худал тэнцэтгэл үлдэнэ.", f"The $x$ disappears and the false statement ${b} = {d}$ is left.") if good is NONE else (f"Эндээс $x = {sv}$.", f"So $x = {sv}$.")
    return P(f"Тэгшитгэлийн тал бүр $ax + b$ хэлбэрийн илэрхийлэл. Зарим утгыг нь хүснэгтэд өгчээ.{t('Зүүн тал', 'Баруун тал')}{HOWMANY[0]}", f"Each side of an equation is an expression of the form $ax + b$. The table gives some of their values.{t('Left side', 'Right side')}{HOWMANY[1]}", good, [z for z in wr if z[0] != good],
             (f"Зүүн тал ${lin(a, b)}$, баруун тал ${lin(c, d)}$. {fin[0]}", f"The left side is ${lin(a, b)}$ and the right side is ${lin(c, d)}$. {fin[1]}"), ("$x$ нэгээр өсөхөд тал бүр хэдээр өсөж байна вэ?", "By how much does each side grow when $x$ grows by one?"),
             [f"Eq(({a}*x+({b})).subs(x, {i}), {v})" for i, v in enumerate(l) if v is not None] + [f"Eq(({c}*x+({d})).subs(x, {i}), {v})" for i, v in enumerate(r) if v is not None] + ([f"Eq({a}, {c})"] if a == c else sol(f"{a}*x+{b}", f"{c}*x+({d})", Q(d - b, a - c))))


@E_.kind("reverse", 2, [(0,), (1,), (2,)])
def _(i):
    chk = ("Тэмдэг эсрэг байна. Олсон $k$-гаа орлуулж шалгаарай.", "The sign is the wrong way round. Substitute your $k$ to check.")
    e, l, r, k, work, wr = [
        ("3x + k = 5x - 12", "3*x+k", "5*x-12", 12, "3k + k = 5k - 12,\\ 4k = 5k - 12", [(6, "missed-part", "Зүүн талд $x$-ийг $k$-гаар солиход $3k + k$ болно. Нэг $k$-г орхижээ.", "Replacing $x$ by $k$ on the left gives $3k + k$. One $k$ was left out."), (-12, "sign-lost", *chk), (Q(-4, 3), "moved-without-sign", "$k$-тай гишүүнийг нөгөө талд шилжүүлэхдээ тэмдгийг нь өөрчлөөгүй байна.", "A term with $k$ was moved to the other side without changing its sign.")]),
        ("2(x - 3) = k + 4x", "2*(x-3)", "k+4*x", -2, "2k - 6 = k + 4k,\\ -6 = 3k", [(-3, "missed-part", "Баруун талд $x$-ийг $k$-гаар солиход $k + 4k$ болно. Нэг $k$-г орхижээ.", "Replacing $x$ by $k$ on the right gives $k + 4k$. One $k$ was left out."), (2, "sign-lost", *chk), (-1, "distribute-first-term-only", "$2$-оор $-3$-ыг бас үржүүлнэ.", "The $2$ multiplies the $-3$ as well.")]),
        (f"{F('x + k', 4)} = x - 3", "(x+k)/4", "x-3", 6, f"{F('2k', 4)} = k - 3,\\ 2k = 4k - 12", [(4, "missed-part", "Хүртвэрт $x$-ийг $k$-гаар солиход $2k$ болно. Нэг $k$-г орхижээ.", "Replacing $x$ by $k$ in the numerator gives $2k$. One $k$ was left out."), (-6, "sign-lost", *chk), (Q(3, 2), "multiplied-one-term", "Баруун талын $-3$-ыг $4$-өөр үржүүлээгүй байна.", "The $-3$ on the right was not multiplied by $4$.")])][i]
    return P(f"${e}$ тэгшитгэлийн шийд $k$ тоотой тэнцүү. $k$-г олоорой.", f"The solution of ${e}$ is equal to $k$. Find $k$.", X(k, "k"), [w(X(v, "k"), t, m, n) for v, t, m, n in wr],
             (f"$x$-ийн оронд $k$ бичнэ: ${work}$, $k = {k}$.", f"Write $k$ in place of $x$: ${work}$, $k = {k}$."), ("Шийдийг $x$-ийн оронд тавьж болно. Энд шийд нь $k$.", "A solution can be put in place of $x$. Here the solution is $k$."), [f"Eq(({l}).subs(x, {k}).subs(k, {k}), ({r}).subs(x, {k}).subs(k, {k}))"])


AL, SO, NE = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")


@E_.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    e, mn, en, good, wr, why, ck = [
        ("ax + 5 = 5", "$x = 0$ гэсэн шийдтэй", "has $x = 0$ as a solution", AL, [(SO, "$a$-д хэд хэдэн утга өгч, $x = 0$-ийг орлуулж үзээрэй.", "Give $a$ several values and substitute $x = 0$ each time."), (NE, "$a = 1$, $x = 0$ гэж шалгаарай.", "Test $a = 1$ and $x = 0$."), (("зөвхөн $a = 0$ үед", "only when $a = 0$"), "$a = 1$ үед ч $x = 0$ тохирно.", "$x = 0$ works for $a = 1$ too.")], ("$a \\cdot 0 + 5 = 5$ нь $a$ ямар ч байсан үнэн.", "$a \\cdot 0 + 5 = 5$ is true whatever $a$ is."), ["Eq(a*0 + 5, 5)"]),
        ("ax = 3", "шийдтэй", "has a solution", SO, [(AL, "$a = 0$ үед юу болох вэ?", "What happens when $a = 0$?"), (NE, "$a = 1$ үед $x = 3$ шийд болно.", "For $a = 1$ the solution is $x = 3$."), (("зөвхөн $a = 3$ үед", "only when $a = 3$"), "$a = 1$ үед ч шийд бий: $x = 3$.", "There is a solution for $a = 1$ too: $x = 3$.")], ("$a \\ne 0$ бол $x = \\frac{3}{a}$. $a = 0$ бол $0 = 3$ болж, шийдгүй.", "If $a \\ne 0$, then $x = \\frac{3}{a}$. If $a = 0$, it says $0 = 3$ and there is no solution."), ["Eq(a*(3/a), 3)", "Ne(0*x, 3)"]),
        ("x + a = x + a + 1", "шийдтэй", "has a solution", NE, [(AL, "Хоёр талаас $x$ ба $a$-г хасаад юу үлдэхийг хараарай.", "Subtract $x$ and $a$ from both sides and see what is left."), (SO, "$a$ хоёр талд ижил байна. Түүний утга нөлөөлөхгүй.", "$a$ is the same on both sides. Its value makes no difference."), (("зөвхөн $a = 0$ үед", "only when $a = 0$"), "$a = 0$ үед $x = x + 1$ болно. Энэ нь боломжгүй.", "For $a = 0$ it says $x = x + 1$, which is impossible.")], ("Хоёр талаас $x + a$-г хасахад $0 = 1$ үлдэнэ. Энэ нь $a$ ямар ч байсан худал.", "Subtracting $x + a$ from both sides leaves $0 = 1$, which is false whatever $a$ is."), ["Eq(expand(x + a + 1 - (x + a)), 1)"])][i]
    return P(f"$a$ нь тогтмол тоо. «${e}$ тэгшитгэл {mn}» гэсэн өгүүлбэр $a$-гийн янз бүрийн утганд үнэн байх уу? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"$a$ is a constant. “The equation ${e}$ {en}.” As $a$ changes, is this true always, sometimes or never? Answer with one of these three words.", good, [w(v, "wrong-reason", m, n) for v, m, n in wr], why, ("$a$-д $0$ ба өөр нэг тоо өгч үзээрэй.", "Try $0$ and one other number for $a$."), ck)


@E_.kind("multi-step", 3, [("kx + 6 = 3x + 2k", "k*x+6", "3*x+2*k", 3, 2, "(k - 3)x = 2(k - 3)"), ("kx - 20 = 5x - 4k", "k*x-20", "5*x-4*k", 5, -4, "(k - 5)x = -4(k - 5)"), ("k(x + 1) = 2x + 7k - 12", "k*(x+1)", "2*x+7*k-12", 2, 6, "(k - 2)x = 6(k - 2)")])
def _(e, l, r, k0, x, form):
    return P(f"$k \\ne {k0}$ бол ${e}$ тэгшитгэл $k$ ямар ч байсан нэг ижил шийдтэй. Тэр шийдийг олоорой.", f"If $k \\ne {k0}$, the equation ${e}$ has the same single solution whatever $k$ is. Find it.", X(x),
             [w(X(k0), "wrong-reason", "Энэ нь $k$-гийн авч болохгүй утга. $x$-ийг олоорой.", "That is the excluded value of $k$. Find $x$."), (X(-x), "sign-lost"),
              w("$x = k$", "wrong-reason", "Шийд $k$-гаас хамаарахгүй гэж өгсөн.", "The solution is said not to depend on $k$.")],
             (f"$x$-тэй гишүүдийг нэг талд цуглуулна: ${form}$. $k \\ne {k0}$ тул хуваана: $x = {x}$.", f"Collect the terms with $x$: ${form}$. Since $k \\ne {k0}$, divide: $x = {x}$."),
             ("$x$-ийг хаалтны өмнө гаргаарай. Эсвэл $k$-д тохиромжтой нэг утга өгч үзээрэй.", "Take $x$ outside a bracket. Or give $k$ a convenient value."), [f"Eq(expand(({l}).subs(x, {x}) - ({r}).subs(x, {x})), 0)", f"Eq(expand({l}-({r})), expand((k-{k0})*(x-({x}))))"])


@E_.kind("multi-step", 3, [(3, 2, 3, "none"), (4, 3, 1, "one"), (4, 2, 3, "x1")])
def _(m, p, q, ask):
    R_ = range(1, m + 1)
    pairs = [(a, b) for a in R_ for b in R_]
    none = [z for z in pairs if z[0] == p and z[1] != q]
    one = [z for z in pairs if z[0] != p]
    x1 = [z for z in one if sum(z) == p + q]
    good = len({"none": none, "one": one, "x1": x1}[ask])
    T = {"none": ("шийдгүй", "have no solution"), "one": ("нэг шийдтэй", "have exactly one solution"), "x1": ("$x = 1$ гэсэн ганц шийдтэй", "have $x = 1$ as its only solution")}[ask]
    lst = ",\\ ".join(f"({a},\\ {b})" for a, b in x1)
    wr, ex = {
        "none": ([(m, "identity-missed", f"$a = {p}$, $b = {q}$ үед адилтгал болно. Тэр хосыг тоолохгүй.", f"For $a = {p}$, $b = {q}$ it is an identity. That pair does not count."), (len(one), "wrong-reason", "Энэ нь нэг шийдтэй хосын тоо.", "That is the number of pairs with exactly one solution."), (1, "wrong-reason", "Энэ нь төгсгөлгүй олон шийдтэй хосын тоо.", "That is the number of pairs with infinitely many solutions.")],
                 (f"$a = {p}$ үед $x$ арилж, $b = {q}$ үлдэнэ. $b \\ne {q}$ бол энэ нь худал. Ийм ${good}$ хос бий.", f"With $a = {p}$ the $x$ disappears and $b = {q}$ is left. This is false when $b \\ne {q}$, which gives ${good}$ pairs.")),
        "one": ([(m * m, "wrong-reason", f"Энэ нь бүх хосын тоо. $a = {p}$ үед $x$ арилна.", f"That is the number of all pairs. For $a = {p}$ the $x$ disappears."), (m, "wrong-reason", f"Энэ нь $a = {p}$ байх хосын тоо. Тэдгээрт ганц шийд гарахгүй.", f"That is the number of pairs with $a = {p}$. Those do not give a single solution."), (len(none), "wrong-reason", "Энэ нь шийдгүй хосын тоо.", "That is the number of pairs with no solution.")],
                (f"$a \\ne {p}$ бол нэг шийдтэй. $a$ нь ${m-1}$, $b$ нь ${m}$ утга авна: ${m-1} \\cdot {m} = {good}$.", f"There is one solution exactly when $a \\ne {p}$. That leaves ${m-1}$ values for $a$ and ${m}$ for $b$: ${m-1} \\cdot {m} = {good}$.")),
        "x1": ([(len(x1) + 1, "identity-missed", f"$a = {p}$, $b = {q}$ үед $x = 1$ тохирох ч ганц шийд биш.", f"For $a = {p}$, $b = {q}$ the number $x = 1$ works, but it is not the only solution."), (len(one), "wrong-reason", "Энэ нь нэг шийдтэй бүх хосын тоо. Шийд нь $1$ байх ёстой.", "That counts every pair with a single solution. The solution must be $1$."), (1, "missed-part", f"Өөр хос бас бий. $a + b = {p + q}$ байх хосуудыг бүгдийг нь шалгаарай.", f"There are other pairs. Check every pair with $a + b = {p + q}$.")],
               (f"$x = 1$ бол $a + b = {p+q}$. $a \\ne {p}$ байх хосууд нь ${lst}$. Нийт ${good}$ хос.", f"With $x = 1$ we need $a + b = {p+q}$. The pairs with $a \\ne {p}$ are ${lst}$, ${good}$ in all."))}[ask]
    nums = ", ".join(f"${v}$" for v in R_)
    ck = {"none": [f"Eq({m}-1, {good})", f"Eq(expand(({p}*x+{q})-({p}*x+b)), {q}-b)"], "one": [f"Eq(({m}-1)*{m}, {good})"], "x1": [f"Eq({len([a for a in R_ if 1 <= p + q - a <= m and a != p])}, {good})", *[f"Eq({p}+{q}, {a}+{b})" for a, b in x1]]}[ask]
    return P(f"$a$ ба $b$ тус бүр {nums} гэсэн утгуудын аль нэгийг авна. Тэд тэнцүү ч байж болно. ${lin(p, q)} = ax + b$ тэгшитгэл {T[0]} байх $(a,\\ b)$ хос хэд байх вэ?", f"$a$ and $b$ each take one of the values {nums}, and they may be equal. For how many pairs $(a,\\ b)$ does ${lin(p, q)} = ax + b$ {T[1]}?", N_(good),
             [w(N_(v), t, mn, en) for v, t, mn, en in wr], ex, ("$x$-ийн коэффициентууд тэнцэх ба тэнцэхгүй тохиолдлыг ялгаарай.", "Separate the cases where the coefficients of $x$ are equal and where they are not."), ck)


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Үсэгт тэгшитгэл ба томьёо", "Literal equations and formulas"),
          ("Асуусан үсгээс бусад бүх үсгийг тоо гэж үзнэ.", "Treat every letter except the one asked for as a number."),
          ("Томьёоноос хэрэгтэй үсгээ илэрхийлж, зургаас томьёо гаргаж ашиглах.", "Solve a formula for a letter, and build a formula from a figure."),
          ("Үржигдэж байгаа үсгийг хуваалтаар, нэмэгдэж байгаа үсгийг хасалтаар арилгана.", "Undo a multiplied letter with division and an added letter with subtraction."))


@F_.kind("direct", 1, [(0,), (1,), (2,)])
def _(i):
    tk = F("T - c", "k")
    f, x, a, work, wr, ck = [
        (f"m = {F('a + b + c', 3)}", "c", "3m - a - b", "3m = a + b + c", [("m - a - b", "multiplied-one-term", "$m$-ийг $3$-аар үржүүлээгүй байна.", "$m$ was not multiplied by $3$."), ("3m + a + b", "wrong-inverse", "Нэмэгдэж байгаа $a$ ба $b$-г хасаж арилгана.", "$a$ and $b$ are added, so subtract them."), (F("m - a - b", 3), "wrong-inverse", "$3$-т хуваасныг $3$-аар үржүүлж буцаана.", "Undo dividing by $3$ with multiplying by $3$.")], "Eq(expand((a + b + (3*m - a - b))/3), m)"),
        ("T = c + k(n - 1)", "n", f"{tk} + 1", f"T - c = k(n - 1),\\ {tk} = n - 1", [(f"{tk} - 1", "wrong-inverse", "Сүүлийн алхамд $1$-ийг хасахгүй, нэмнэ.", "In the last step $1$ is added, not subtracted."), (F("T - c + 1", "k"), "undo-order", "Эхлээд $k$-д хувааж, дараа нь $1$-ийг нэмнэ.", "Divide by $k$ first, then add $1$."), (tk, "partial-answer", "Энэ нь $n - 1$-тэй тэнцүү. Нэг алхам үлджээ.", "That is equal to $n - 1$. One step is left.")], "Eq(expand(c + k*((t - c)/k + 1 - 1)), t)"),
        ("A = P(1 + rt)", "r", F("A - P", "Pt"), "A = P + Prt,\\ A - P = Prt", [(F("A - 1", "Pt"), "distribute-first-term-only", "Хаалтыг нээхэд $1$-ийг ч бас $P$-ээр үржүүлнэ.", "When the bracket is opened, the $1$ is multiplied by $P$ too."), (F("A", "Pt") + " - P", "divided-one-term", "$A - P$-г бүхэлд нь $Pt$-д хуваана.", "The whole of $A - P$ is divided by $Pt$."), ("A - P - Pt", "wrong-operation", "$Pt$ нь $r$-тэй үржигдэж байгаа тул хуваана.", "$Pt$ multiplies $r$, so divide by it.")], "Eq(simplify(p*(1 + ((a - p)/(p*t))*t) - a), 0)")][i]
    return P(f"${f}$ томьёоноос ${x}$-{'г' if x == 'c' else 'ийг'} илэрхийлээрэй.", f"Solve the formula ${f}$ for ${x}$.", f"${x} = {a}$", [w(f"${x} = {v}$", t, m, n) for v, t, m, n in wr],
             (f"${work}$, эндээс ${x} = {a}$.", f"${work}$, so ${x} = {a}$."), (f"${x}$ дээр хийсэн үйлдлүүдийг дарааллаар нь нэрлээд, сүүлийнхээс нь буцаагаарай.", f"Name the operations done to ${x}$ in order, and undo them from the last."), [ck])


@F_.kind("multi-step", 2, [(0,), (1,), (2,)])
def _(i):
    a, b, res, work, wr, ck = [
        ("x = 2y + 1", "y = 3z - 2", F("x + 3", 6), "x = 2(3z - 2) + 1 = 6z - 3", [(F("x - 3", 6), "moved-without-sign", "$-3$-ыг нөгөө талд шилжүүлэхэд $+3$ болно.", "$-3$ becomes $+3$ on the other side."), (F("x + 1", 6), "distribute-first-term-only", "$2(3z - 2)$-ыг нээхэд $6z - 4$ гарна.", "$2(3z - 2)$ opens to $6z - 4$."), ("x + 3 - 6", "wrong-operation", "$6$ нь $z$-тэй үржигдэж байгаа тул хасахгүй, хуваана.", "The $6$ multiplies $z$, so divide by it, do not subtract it.")], "Eq(expand(2*(3*((x+3)/6)-2)+1), x)"),
        ("x = 5 - y", "y = 4z + 1", F("4 - x", 4), "x = 5 - (4z + 1) = 4 - 4z", [(F("x - 4", 4), "sign-lost", "$z$-ийн өмнө хасах тэмдэг байсан.", "There was a minus in front of $z$."), (F("6 - x", 4), "distribute-sign", "$-(4z + 1)$-ийг нээхэд $1$-ийн тэмдэг бас солигдоно.", "Opening $-(4z + 1)$ changes the sign of the $1$ as well."), ("4 - x - 4", "wrong-operation", "$4$ нь $z$-тэй үржигдэж байгаа тул хасахгүй, хуваана.", "The $4$ multiplies $z$, so divide by it, do not subtract it.")], "Eq(expand(5-(4*((4-x)/4)+1)), x)"),
        (f"x = {F('y', 3)} + 2", "y = 6z - 3", F("x - 1", 2), f"x = {F('6z - 3', 3)} + 2 = 2z + 1", [(F("x + 1", 2), "moved-without-sign", "$1$-ийг нөгөө талд шилжүүлэхэд $-1$ болно.", "$1$ becomes $-1$ on the other side."), (F("x + 1", 6), "divided-one-term", "$6z$ ба $-3$ хоёуланг нь $3$-т хуваана.", "Both $6z$ and $-3$ are divided by $3$."), ("x - 1 - 2", "wrong-operation", "$2$ нь $z$-тэй үржигдэж байгаа тул хасахгүй, хуваана.", "The $2$ multiplies $z$, so divide by it, do not subtract it.")], "Eq(expand((6*((x-1)/2)-3)/3+2), x)")][i]
    return P(f"${a}$ ба ${b}$ бол $z$-ийг $x$-ээр илэрхийлээрэй.", f"${a}$ and ${b}$. Write $z$ in terms of $x$.", f"$z = {res}$", [w(f"$z = {v}$", t, m, n) for v, t, m, n in wr],
             (f"${work}$. Эндээс $z = {res}$.", f"${work}$. So $z = {res}$."), ("Эхлээд $y$-ийн оронд түүний илэрхийллийг бичээрэй.", "First write the expression for $y$ in place of $y$."), [ck])


@F_.kind("compare", 2, [(0,), (1,), (2,)])
def _(i):
    ah, a2, pp = F("ah", "h"), F("2a", 2), F("P", "Pt")
    f, x, one, two, a, wr, ck = [
        (f"S = {F('(a + b)h', 2)}", "b", F("2S - ah", "h"), F("2S", "h"), "a", [("ah", "divided-one-term", "$ah$-ийг бас $h$-д хуваана.", "The $ah$ is divided by $h$ as well."), (F("a", "h"), "arith", f"${ah}$ бутархайг хураахад $h$ үлдэхгүй.", f"No $h$ is left when ${ah}$ is simplified."), ("h", "arith", f"${ah}$ бутархайг хураахад $h$ арилж, нөгөө үсэг үлдэнэ.", f"In ${ah}$ the $h$ cancels and the other letter stays.")], ("Eq(simplify((2*s-a*h)/h-(2*s/h-a)), 0)", f"{F('2S - ah', 'h')} = {F('2S', 'h')} - {ah} = {F('2S', 'h')} - a")),
        ("P = 2a + 2b", "b", F("P - 2a", 2), F("P", 2), "a", [("2a", "divided-one-term", "$2a$-г бас $2$-т хуваана.", "The $2a$ is divided by $2$ as well."), (F("a", 2), "arith", "$2a$-г $2$-т нэг л удаа хуваана.", "The $2a$ is divided by $2$ only once."), ("2", "arith", f"${a2}$ бутархайг хураахад $2$ арилж, үсэг үлдэнэ.", f"In ${a2}$ the $2$ cancels and the letter stays.")], ("Eq(expand((p-2*a)/2-(p/2-a)), 0)", f"{F('P - 2a', 2)} = {F('P', 2)} - {a2} = {F('P', 2)} - a")),
        ("A = P(1 + rt)", "r", F("A - P", "Pt"), F("A", "Pt"), F(1, "t"), [("P", "divided-one-term", "$P$-г бас $Pt$-д хуваана.", "The $P$ is divided by $Pt$ as well."), ("1", "arith", f"${pp}$ бутархайг хураахад хуваарьт $t$ үлдэнэ.", f"When ${pp}$ is simplified, $t$ stays in the denominator."), (F("P", "t"), "arith", f"${pp}$ бутархайд $P$ хураагдана.", f"The $P$ cancels in ${pp}$.")], ("Eq(simplify((a-p)/(p*t)-(a/(p*t)-1/t)), 0)", f"{F('A - P', 'Pt')} = {F('A', 'Pt')} - {pp} = {F('A', 'Pt')} - {F(1, 't')}"))][i]
    return P(f"${f}$ томьёоноос Номин ${x} = {one}$, Билгүүн ${x} = {two} - \\square$ гэж гаргажээ. Хоёулаа зөв бол $\\square$ дотор юу байх вэ? Хураангуй хэлбэрээр бичээрэй.", f"From ${f}$ Nomin got ${x} = {one}$ and Bilguun got ${x} = {two} - \\square$. Both are right. What is in the $\\square$? Write it in simplest form.", f"${a}$", [w(f"${v}$", t, m, n) for v, t, m, n in wr],
             (f"${ck[1]}$.",) * 2, ("Номины бутархайг хоёр бутархайн ялгавар болгож бичээрэй.", "Split Nomin's fraction into a difference of two fractions."), [ck[0]])


@F_.kind("modelling", 2, [(0,), (4,), (-3,)])
def _(d):
    x = 10 + 5 * d
    ask = {0: ("Цельсийн ямар хэмд хоёр томьёо ижил тоо өгөх вэ?", "At what Celsius temperature do the two formulas give the same number?"),
           4: ("Цельсийн ямар хэмд хялбар томьёо $4$-өөр их тоо өгөх вэ?", "At what Celsius temperature does the easy formula give a number that is $4$ too large?"),
           -3: ("Цельсийн ямар хэмд хялбар томьёо $3$-аар бага тоо өгөх вэ?", "At what Celsius temperature does the easy formula give a number that is $3$ too small?")}[d]
    G = lambda v: f"${v}°$"
    fth = F(1, 5)
    left = w(G(2 + d), "forgot-to-divide", f"${fth}C = {2 + d}$ үлдэнэ. $C$-г олоход нэг алхам дутуу байна.", f"${fth}C = {2 + d}$ is left. One more step is needed to get $C$.")
    same = w(G(10), "missed-fixed", "Энэ хэмд хоёр томьёо ижил тоо өгнө.", "At this temperature the two formulas give the same number.")
    wr = {0: [w(G(50), "partial-answer", "Энэ нь Фаренгейтийн хэм. Цельсийн хэмийг асуусан.", "That is the Fahrenheit temperature. The question asks for Celsius."), left, w(G(-10), "sign-lost", "Тэмдэг эсрэг байна. Хоёр томьёонд орлуулж шалгаарай.", "The sign is the wrong way round. Check in both formulas.")],
          4: [same, w(G(-10), "reversed-relation", "Энэ хэмд хялбар томьёо $4$-өөр бага тоо өгнө.", "At this temperature the easy formula gives a number $4$ too small."), left],
          -3: [same, w(G(25), "reversed-relation", "Энэ хэмд хялбар томьёо $3$-аар их тоо өгнө.", "At this temperature the easy formula gives a number $3$ too large."), left]}[d]
    ex = f"2C + 30 = {F(9, 5)}C + 32{'' if d == 0 else ' ' + sg(d)}"
    return P(f"Цельсийн $C$ хэмийг Фаренгейтийн $F$ хэм рүү $F = {F(9, 5)}C + 32$ томьёогоор шилжүүлнэ. Цээжээр бодох хялбар томьёо нь $F = 2C + 30$. {ask[0]}", f"A temperature of $C$ degrees Celsius is changed to $F$ degrees Fahrenheit by $F = {F(9, 5)}C + 32$. An easy formula for mental work is $F = 2C + 30$. {ask[1]}", G(x), wr,
             (f"${ex}$, ${fth}C = {2 + d}$, $C = {x}$.",) * 2, ("Хоёр томьёоны баруун талыг ашиглан тэгшитгэл зохиогоорой.", "Write an equation from the right sides of the two formulas."), [f"Eq(2*({x})+30, Rational(9,5)*({x})+32+({d}))"])


@F_.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    if i == 0:
        ps = {"p": (0, 0), "q": (5, 0), "r": (5, 3), "s": (0, 3), "O": (0, 1.5), "O2": (5, 1.5)}
        fig = drawn(ps, [seg("p", "q"), seg("s", "r"), arc("O", 1.5, 90, 270), arc("O2", 1.5, -90, 90), seg("p", "s", dashed=True)], [(2.5, 3.5, "a"), (2.5, -0.5, "a"), (0.4, 1.5, "d")], height=180)
        T = ("Гүйлтийн зам $a$ урттай хоёр шулуун хэсэг, $d$ диаметртэй хоёр хагас тойргоос тогтоно. Замын нэг тойргийн урт $P$. $a$-г $P$ ба $d$-ээр илэрхийлээрэй.", "A running track has two straight parts of length $a$ and two half circles of diameter $d$. One lap is $P$ long. Write $a$ in terms of $P$ and $d$.")
        x, a, eq = "a", "\\frac{P - \\pi d}{2}", "P = 2a + \\pi d"
        wr = [("P - \\pi d", "forgot-to-divide", "Энэ нь хоёр шулуун хэсгийн нийт урт.", "That is the length of both straight parts together."), ("\\frac{P - 2\\pi d}{2}", "wrong-formula", "Хоёр хагас тойрог нийлээд нэг тойрог болно. Түүний урт $\\pi d$.", "The two half circles make one circle, and its length is $\\pi d$."), ("\\frac{P + \\pi d}{2}", "wrong-inverse", "$\\pi d$ нэмэгдэж байгаа тул хасаж арилгана.", "$\\pi d$ is added, so subtract it.")]
        ck, h = "Eq(expand(2*((p-pi*d)/2)+pi*d), p)", ("Хоёр хагас тойргийг нийлүүлбэл ямар дүрс болох вэ?", "What do the two half circles make together?")
    elif i == 1:
        ps = {"p": (0, 0), "q": (4, 0), "r": (4, 2.6), "s": (0, 2.6), "O": (2, 2.6)}
        fig = drawn(ps, [seg("p", "q"), seg("q", "r"), seg("s", "p"), arc("O", 2, 0, 180)], [(-0.45, 1.3, "h"), (4.45, 1.3, "h"), (2, -0.5, "d")], height=190)
        T = ("Цонхны хүрээ зурагт үзүүлсэн хэлбэртэй: $h$ урттай хоёр босоо тал, $d$ урттай доод тал, $d$ диаметртэй хагас тойрог. Хүрээний нийт урт $P$. $h$-ийг $P$ ба $d$-ээр илэрхийлээрэй.", "A window frame has the shape in the picture: two vertical sides of length $h$, a bottom side of length $d$ and a half circle of diameter $d$. The whole frame is $P$ long. Write $h$ in terms of $P$ and $d$.")
        x, a, eq = "h", "\\frac{P - d}{2} - \\frac{\\pi d}{4}", "P = 2h + d + \\frac{\\pi d}{2}"
        wr = [("\\frac{P - d}{2} - \\frac{\\pi d}{2}", "divided-one-term", "Хагас тойргийн уртыг бас $2$-т хуваана.", "The length of the half circle is divided by $2$ as well."), ("\\frac{P}{2} - \\frac{\\pi d}{4}", "missed-part", "Доод тал $d$-г орхижээ.", "The bottom side $d$ was left out."), ("P - d - \\frac{\\pi d}{2}", "forgot-to-divide", "Энэ нь $2h$-тэй тэнцүү. Хүрээ хоёр босоо талтай.", "That is equal to $2h$. The frame has two vertical sides.")]
        ck, h = "Eq(expand(2*((p-d)/2-pi*d/4)+d+pi*d/2), p)", ("Хүрээний бүх хэсгийн уртыг нэмээрэй.", "Add the lengths of all the parts of the frame.")
    else:
        r, s = 1.1, 4.4
        cs = {"O1": (0, 0), "O2": (s, 0), "O3": (s / 2, s * math.sqrt(3) / 2)}
        ps, ob = dict(cs), []
        for n, (u, v, g) in enumerate((("O1", "O2", -90), ("O2", "O3", 30), ("O3", "O1", 150))):
            o = (r * math.cos(math.radians(g)), r * math.sin(math.radians(g)))
            ps[f"u{n}"], ps[f"v{n}"] = (cs[u][0] + o[0], cs[u][1] + o[1]), (cs[v][0] + o[0], cs[v][1] + o[1])
            ob += [seg(f"u{n}", f"v{n}", color="accent"), arc(v, r, g, g + 120, color="accent"), seg(u, v, dashed=True)]
        ob += [circle(k, r, dashed=True) for k in cs]
        ps["e"] = (-r * math.cos(math.radians(20)), r * math.sin(math.radians(20)))
        ob.append(seg("O1", "e"))
        fig = drawn(ps, ob, [(s / 2, 0.45, "a"), (-0.4, 0.55, "r")], height=190)
        T = ("Ижил гурван дугуйг $L$ урттай туузаар тойруулан чангалжээ. Дугуйн радиус $r$, хоёр дугуйн төвийн хоорондох зай бүр $a$. Туузны гурван нум нийлээд нэг бүтэн тойрог болно. $a$-г $L$ ба $r$-ээр илэрхийлээрэй.", "A belt of length $L$ is stretched around three equal wheels. Each wheel has radius $r$, and the centres of any two wheels are $a$ apart. The three arcs of the belt together make one full circle. Write $a$ in terms of $L$ and $r$.")
        x, a, eq = "a", "\\frac{L - 2\\pi r}{3}", "L = 3a + 2\\pi r"
        wr = [("\\frac{L}{3} - 2\\pi r", "divided-one-term", "$2\\pi r$-ийг бас $3$-т хуваана.", "The $2\\pi r$ is divided by $3$ as well."), ("\\frac{L - 6\\pi r}{3}", "wrong-formula", "Гурван нум нийлээд гурав биш, нэг бүтэн тойрог болно.", "The three arcs make one full circle, not three."), ("L - 2\\pi r", "forgot-to-divide", "Энэ нь гурван шулуун хэсгийн нийт урт.", "That is the length of the three straight parts together.")]
        ck, h = "Eq(expand(3*((l-2*pi*r)/3)+2*pi*r), l)", ("Туузны шулуун хэсэг бүр төвүүдийн хоорондох зайтай тэнцүү.", "Each straight part of the belt is as long as the distance between two centres.")
    return P(T[0], T[1], f"${x} = {a}$", [w(f"${x} = {v}$", t, m, n) for v, t, m, n in wr],
             (f"${eq}$, эндээс ${x} = {a}$.", f"${eq}$, so ${x} = {a}$."), h, [ck], fig=fig)


@F_.kind("figure", 3, [(4, "a"), (3, "c"), (3, "n")])
def _(n, ask):
    # strips glued with an overlap, drawn on two levels
    a, c = 3.0, 0.8
    ps, ob = {}, []
    for i in range(n):
        box(ps, ob, f"s{i}", i * (a - c), 0.28 * (i % 2), a, 0.8)
    all_ = n * a - (n - 1) * c

    def bar(k, x1, x2, y):
        ps.update({f"{k}1": (x1, y), f"{k}2": (x2, y), f"{k}3": (x1, y - 0.15), f"{k}4": (x1, y + 0.15), f"{k}5": (x2, y - 0.15), f"{k}6": (x2, y + 0.15)})
        ob.extend([seg(f"{k}1", f"{k}2"), seg(f"{k}3", f"{k}4"), seg(f"{k}5", f"{k}6")])
    bar("p", 0, a, -0.55)
    bar("o", a - c, a, 1.5)
    tx = [(a / 2, -1.15, "a"), (a - c / 2, 2.1, "c")]
    if ask != "n":
        bar("L", 0, all_, -1.9)
        tx.append((all_ / 2, -2.5, "L"))
    fig = drawn(ps, ob, tx, height=170)
    if ask == "n":
        T = (f"$a$ урттай туузнуудыг $c$ урттай давхцалтай дараалуулан нааж байна. Зурагт эхний ${n}$ туузыг харуулав. $n$ тууз наахад нийт урт нь $L$ болжээ. $n$-ийг $L$, $a$, $c$-ээр илэрхийлээрэй.", f"Strips of length $a$ are glued in a row, and neighbours overlap by $c$. The picture shows the first ${n}$ strips. With $n$ strips the whole length is $L$. Write $n$ in terms of $L$, $a$ and $c$.")
        r, eq = F("L - c", "a - c"), "L = na - (n - 1)c = n(a - c) + c"
        wr = [(F("L", "a - c"), "missed-fixed", "Сүүлийн тууз дараагийн туузтай давхцахгүй тул $c$ илүү үлдэнэ.", "The last strip has no next strip to overlap, so an extra $c$ remains."), (F("L + c", "a - c"), "moved-without-sign", "$c$-г нөгөө талд шилжүүлэхэд хасах тэмдэгтэй болно.", "$c$ gets a minus when it moves to the other side."), (F("L", "a") + " - c", "wrong-operation", "$n = 1$ үед $L = a$ байх ёстой. Үүгээр шалгаарай.", "For $n = 1$ we must have $L = a$. Check with this.")]
        ck = "Eq(simplify(((l-c)/(a-c))*a-((l-c)/(a-c)-1)*c-l), 0)"
    else:
        T = (f"$a$ урттай ${n}$ туузыг $c$ урттай давхцалтай дараалуулан наахад нийт урт нь $L$ болжээ. ${ask}$-г бусад үсгээр илэрхийлээрэй.", f"${n}$ strips of length $a$ are glued in a row, neighbours overlap by $c$, and the whole length is $L$. Write ${ask}$ in terms of the other letters.")
        eq = f"L = {n}a - {n-1}c"
        if ask == "a":
            r = F("L + 3c", 4)
            wr = [(F("L + 4c", 4), "one-step-off", "$4$ тууз $3$ газар л давхцана.", "$4$ strips overlap in only $3$ places."), (F("L - 3c", 4), "moved-without-sign", "$-3c$-г нөгөө талд шилжүүлэхэд $+3c$ болно.", "$-3c$ becomes $+3c$ on the other side."), (F("L", 4) + " + 3c", "divided-one-term", "$3c$-г бас $4$-т хуваана.", "The $3c$ is divided by $4$ as well.")]
            ck = "Eq(expand(4*((l+3*c)/4)-3*c), l)"
        else:
            r = F("3a - L", 2)
            wr = [(F("3a - L", 3), "one-step-off", "$3$ тууз $2$ газар л давхцана.", "$3$ strips overlap in only $2$ places."), (F("L - 3a", 2), "sign-lost", "Нийт урт $L$ нь $3a$-аас бага тул энэ илэрхийлэл сөрөг гарна.", "The whole length $L$ is less than $3a$, so this would be negative."), ("3a - L", "forgot-to-divide", "Энэ нь хоёр давхцлын нийт урт.", "That is the length of both overlaps together.")]
            ck = "Eq(expand(3*a-2*((3*a-l)/2)), l)"
    return P(T[0], T[1], f"${ask} = {r}$", [w(f"${ask} = {v}$", t, m, k) for v, t, m, k in wr], (f"Давхцал бүр нийт уртыг $c$-ээр багасгана: ${eq}$. Эндээс ${ask} = {r}$.", f"Each overlap shortens the whole by $c$: ${eq}$. So ${ask} = {r}$."),
             ("Туузны тоо ба давхцлын тоо хэдээр зөрөх вэ?", "How do the number of strips and the number of overlaps differ?"), [ck], fig=fig)


def fence(i):
    out = []
    for wall in ("хана", "wall"):
        ps = {"a": (0, 0), "b": (7, 0), "c": (7, 3), "d": (0, 3), "m": (3.5, 0), "n": (3.5, 3)}
        ob = [seg("d", "a"), seg("a", "b"), seg("b", "c")]
        tx = [(-0.45, 1.5, "a"), (7.45, 1.5, "a")]
        if i > 0:
            ob.append(seg("m", "n"))
            tx.append((3.95, 1.5, "a"))
        if i == 1:
            ob.append(seg("c", "d"))
        else:
            ps.update({"e": (-0.8, 3), "f": (7.8, 3), "e2": (-0.8, 3.35), "f2": (7.8, 3.35)})
            ob += [seg("e", "f"), seg("e2", "f2"), seg("e", "e2"), seg("f", "f2")]
            tx.append((3.5, 3.85, wall))
        out.append(drawn(ps, ob, tx, height=170))
    return out[0] if i == 1 else tuple(out)


@F_.kind("figure", 3, [(0, "a(L - 2a)", 2, 1), (1, "\\frac{a(L - 3a)}{2}", 3, 2), (2, "a(L - 3a)", 3, 1)])
def _(i, s, p, q):
    T = [("Тэгш өнцөгт талбайн нэг тал нь хана. Бусад гурван талд нь нийт $L$ метр хашаа барьжээ.", "One side of a rectangular yard is a wall. The other three sides use $L$ metres of fence in all."),
         ("Тэгш өнцөгт талбайг хашаагаар хүрээлээд, дундуур нь бас нэг хашаа татаж хоёр хэсэгт хуваажээ. Нийт $L$ метр хашаа орсон.", "A rectangular yard is fenced all round and divided into two parts by one more fence. $L$ metres of fence are used in all."),
         ("Тэгш өнцөгт талбайн нэг тал нь хана. Бусад гурван талд нь хашаа барьж, дундуур нь бас нэг хашаа татаж хоёр хэсэгт хуваажээ. Нийт $L$ метр хашаа орсон.", "One side of a rectangular yard is a wall. The other three sides are fenced, and one more fence divides the yard into two parts. $L$ metres of fence are used in all.")][i]
    half = lambda t: t if q == 1 else F(t, 2)
    b = half(f"L - {p}a")
    tot = f"L = {p}a + {'b' if q == 1 else '2b'}"
    return P(f"{T[0]} Зурагт $a$ гэж тэмдэглэсэн хэрчмүүд тэнцүү. Талбайн хэмжээ $S$-ийг $L$ ба $a$-аар илэрхийлээрэй.", f"{T[1]} The segments marked $a$ are equal. Write the area $S$ of the yard in terms of $L$ and $a$.", f"$S = {s}$",
             [w(f"$S = {half(f'a(L - {p-1}a)' if p > 2 else 'a(L - a)')}$", "missed-part", f"Зурагт $a$ урттай ${p}$ хашаа байна. Нэгийг нь орхижээ.", f"The picture shows ${p}$ fences of length $a$. One was left out."),
              w(f"$S = {b}$", "partial-answer", "Энэ нь нөгөө талын урт. Талбайг олохын тулд $a$-аар үржүүлнэ.", "That is the length of the other side. Multiply by $a$ to get the area."),
              w(f"$S = {half(f'a(L + {p}a)')}$", "moved-without-sign", f"${p}a$-г нөгөө талд шилжүүлэхэд хасах тэмдэгтэй болно.", f"${p}a$ gets a minus when it moves to the other side.")],
             (f"Нөгөө талыг $b$ гэвэл ${tot}$, эндээс $b = {b}$. $S = ab = {s}$.", f"Call the other side $b$: ${tot}$, so $b = {b}$. $S = ab = {s}$."), ("Нөгөө талыг $b$ гээд бүх хашааны уртыг нэмээрэй.", "Call the other side $b$ and add up all the fences."), [f"Eq(expand((a*(l-{p}*a)/{q}).subs(l, {p}*a+{q}*b)), a*b)"], fig=fence(i))


# ---------------------------------------------------------------- G
G_ = Part("G", 2, ("Бодлогоос тэгшитгэл зохиох", "Equations from stories"),
          ("Нэг үл мэдэгдэгчийг $x$ гэж үзээд бусдыг нь түүгээр илэрхийлнэ.", "Call one unknown $x$ and write everything else with it."),
          ("Өгүүлбэртэй бодлогын нөхцөлөөр тэгшитгэл зохиож бодох.", "Turn a story into an equation and solve it."),
          ("Бодсоны дараа асуултыг дахин уншина: $x$-ийг асуусан уу, өөр зүйлийг асуусан уу?", "After solving, read the question again: does it ask for $x$ or for something else?"))


@G_.kind("modelling", 1, [(3, 10, 0), (4, 9, 1), (5, 16, 2)])
def _(k, g, i):
    y = Q(2 * g, k - 1)
    a = k * y
    assert y.q == 1 and a > g
    A1, abl, dat, gen, T, hav = [("Бат", "Доржоос", "Доржид", "Доржийн", "ямаа", "ямаатай"), ("Номин", "Сараагаас", "Сараад", "Сараагийн", "ном", "номтой"), ("Анужин", "Билгүүнээс", "Билгүүнд", "Билгүүний", "наалт", "наалттай")][i]
    Ae, Be, En = [("Bat", "Dorj", "goats"), ("Nomin", "Saraa", "books"), ("Anujin", "Bilguun", "stickers")][i]
    u = U(T, En)
    f0 = Q(g * k, k - 1)
    return P(f"{A1} {abl} ${k}$ дахин олон {hav}. {A1} {dat} ${g}$ {T} өгвөл хоёулаа тэнцүү {hav} болно. {A1} анх хэдэн {hav} байсан бэ?", f"{Ae} has ${k}$ times as many {En} as {Be}. If {Ae} gives {Be} ${g}$ {En}, they will have the same number. How many {En} did {Ae} have at first?", u(a),
             [w(u(y), "partial-answer", f"Энэ нь {gen} анхны тоо.", f"That is how many {Be} had at first."), w(u(f0), "missed-part", f"{A1} ${g}$ {T} өгөхөд {dat} мөн ${g}$ {T} нэмэгдэнэ.", f"When {Ae} gives away ${g}$, the number {Be} has grows by ${g}$ too."), w(u(a - g), "partial-answer", "Энэ нь өгсний дараах тоо.", "That is the number after the gift.")],
             (f"{gen} анхны тоог $x$ гэвэл ${k}x - {g} = x + {g}$, $x = {y}$, ${k}x = {a}$.", f"If {Be} has $x$ at first, then ${k}x - {g} = x + {g}$, $x = {y}$, ${k}x = {a}$."), ("Өгсний дараа хоёулаа хэдтэй болох вэ?", "How many does each of them have afterwards?"), sol(f"{k}*x-{g}", f"x+{g}", y) + [f"Eq({k}*{y}, {a})"])


@G_.kind("modelling", 2, [(20, 3, 5, 2, 50), (25, 1, 4, 1, 61), (30, 4, 3, 2, 38)])
def _(N, z, p, q, s):
    m = N - z
    x = Q(s + q * m, p + q)
    assert x.q == 1 and 0 < x < m
    u = U("бодлого", "problems")
    t = lambda h: table(h[:2], [[h[2], f"$+{p}$"], [h[3], f"$-{q}$"], [h[4], "$0$"]])
    e = f"{p}x - {'' if q == 1 else q}({m} - x) = {s}"
    return P(f"Тэмцээнд ${N}$ бодлого өгчээ.{t(['Хариулт', 'Оноо', 'Зөв', 'Буруу', 'Хоосон'])}Тэмүүлэн ${z}$ бодлогыг хоосон орхиж, нийт ${s}$ оноо авчээ. Тэр хэдэн бодлогыг зөв бодсон бэ?", f"A contest has ${N}$ problems.{t(['Answer', 'Points', 'Right', 'Wrong', 'Blank'])}Temuulen left ${z}$ {'problem' if z == 1 else 'problems'} blank and scored ${s}$ points in all. How many problems did he get right?", u(x),
             [w(u(m - x), "partial-answer", "Энэ нь буруу бодсон бодлогын тоо.", "That is the number of wrong answers."), w(u(m), "partial-answer", "Энэ нь хариулсан бүх бодлогын тоо.", "That is the number of all answered problems."), w(u(x - 1), "arith", f"Ингэвэл нийт оноо ${s - p - q}$ болно. Дахин бодоорой.", f"That would give ${s - p - q}$ points. Work it out again.")],
             (f"Зөв бодсоныг $x$ гэвэл буруу бодсон нь ${m} - x$. ${e}$, ${p+q}x = {s + q*m}$, $x = {x}$.", f"If $x$ are right, then ${m} - x$ are wrong. ${e}$, ${p+q}x = {s + q*m}$, $x = {x}$."), ("Буруу хариултын тоог $x$-ээр хэрхэн бичих вэ?", "How do you write the number of wrong answers with $x$?"), sol(f"{p}*x-{q}*({m}-x)", str(s), x))


@G_.kind("modelling", 2, [(2, 4, 391), (3, 7, 1222), (2, 5, 230)])
def _(n, d, D_):
    x = Q(D_ - d, 9)
    assert x.q == 1 and len(str(x)) == n and 10 * x + d == x + D_
    nm = {2: ("Хоёр оронтой", "a two-digit"), 3: ("Гурван оронтой", "a three-digit")}[n]
    return P(f"{nm[0]} тооны ард ${d}$ гэсэн цифр залгаж бичихэд тоо {W(D_, 'ins')} ихэсжээ. Анхны тоог олоорой.", f"The digit ${d}$ is written at the end of {nm[1]} number, and the number grows by ${D_}$. Find the original number.", N_(x),
             [w(N_(10 * x + d), "partial-answer", "Энэ нь цифр залгасны дараах тоо.", "That is the number after the digit is added."), w(N_(D_ - d), "forgot-to-divide", "Энэ нь анхны тооноос $9$ дахин их.", "That is $9$ times the original number."), w(N_(x + 1), "arith", "Шалгаж үзвэл тооны өсөлт $9$-өөр илүү гарна. Хуваалтаа нягтлаарай.", "A check shows a growth that is $9$ too large. Look at the division again.")],
             (f"Анхны тоог $x$ гэвэл шинэ тоо нь $10x + {d}$. $10x + {d} = x + {D_}$, $9x = {D_-d}$, $x = {x}$.", f"If the original number is $x$, the new one is $10x + {d}$. $10x + {d} = x + {D_}$, $9x = {D_-d}$, $x = {x}$."),
             ("$12$-ын ард $0$ залгавал тоо хэд дахин ихсэх вэ?", "How many times larger does $12$ become when a $0$ is written after it?"), sol(f"10*x+{d}", f"x+{D_}", x))


@G_.kind("figure", 2, [(260, 10, 40, 5, 2), (340, 8, 20, 4, 3), (440, 15, 70, 5, 2)])
def _(a, p, b, q, k):
    t = Q(a - k * b, p + k * q)
    A1, B1 = a - p * t, b + q * t
    assert t.q == 1 and A1 == k * B1 > 0
    u = U("минут", "minutes")
    tb = lambda h: table(h[:3], [[h[3], f"${a}$", f"$-{p}$"], [h[4], f"${b}$", f"$+{q}$"]])
    return P(f"Хоёр сав дахь усны хэмжээ минут бүр ижил хэмжээгээр өөрчлөгдөнө.{tb(['Сав', 'Эхэнд (л)', 'Минутад (л)', 'А', 'Б'])}Хэдэн минутын дараа А савны ус Б савны уснаас ${k}$ дахин их болох вэ?", f"The water in two tanks changes at a steady rate.{tb(['Tank', 'At the start (L)', 'Per minute (L)', 'A', 'B'])}After how many minutes will tank A hold ${k}$ times as much water as tank B?", u(t),
             [w(u(Q(a - b, p + q)), "missed-fixed", "Энэ үед хоёр савны ус тэнцүү болно.", "At that moment the two tanks hold the same amount."), w(u(Q(a - k * b, p + q)), "distribute-first-term-only", f"{W(k, 'ins')} Б савны нэмэгдэх усыг ч үржүүлнэ.", f"The ${k}$ multiplies the water that flows into B as well."), w(u(Q(k * a - b, k * p + q)), "reversed-relation", f"Их байх савны усыг {W(k, 'ins')} үржүүлжээ. Бага талыг нь үржүүлж тэнцүүлнэ.", f"The larger amount was multiplied by ${k}$. Multiply the smaller one to make them equal.")],
             (f"${a} - {p}t = {k}({b} + {q}t)$, ${a - k*b} = {p + k*q}t$, $t = {t}$. Энэ үед А савд ${A1}$ л, Б савд ${B1}$ л байна.", f"${a} - {p}t = {k}({b} + {q}t)$, ${a - k*b} = {p + k*q}t$, $t = {t}$. Then A holds ${A1}$ L and B holds ${B1}$ L."), ("$t$ минутын дараах усны хэмжээг сав бүрээр бичээрэй.", "Write the amount in each tank after $t$ minutes."), sol(f"{a}-{p}*t", f"{k}*({b}+{q}*t)", t, "t"))


@G_.kind("modelling", 2, [(Q(1, 3), Q(1, 4), 90), (Q(1, 4), Q(2, 5), 108), (Q(2, 5), Q(1, 3), 84)])
def _(f1, f2, left):
    c = (1 - f1) * (1 - f2)
    x = left / c
    assert x.q == 1
    u = U("км", "km")
    return P(f"Аялагчид эхний өдөр бүх замын ${rat(f1)}$ хэсгийг, хоёр дахь өдөр үлдсэн замын ${rat(f2)}$ хэсгийг туулав. Одоо ${left}$ км үлджээ. Бүх зам хэдэн км вэ?", f"On the first day some travellers covered ${rat(f1)}$ of the whole route, and on the second day ${rat(f2)}$ of what remained. Now ${left}$ km are left. How long is the whole route in km?", u(x),
             [w(u(left / (1 - f1 - f2)), "wrong-whole", f"${rat(f2)}$ хэсгийг бүх замаас биш, эхний өдрийн дараа үлдсэн замаас авна.", f"The ${rat(f2)}$ is taken from what was left after the first day, not from the whole route."), w(u(x * (1 - f1)), "partial-answer", "Энэ нь эхний өдрийн дараа үлдсэн зам.", "That is what was left after the first day."), w(u(left / f2), "wrong-whole", f"${left}$ км нь хоёр дахь өдөр туулсан зам биш, түүний дараа үлдсэн зам.", f"${left}$ km is not what was covered on the second day. It is what was left after it.")],
             (f"Эхний өдрийн дараа ${rat(1-f1)}x$, хоёр дахь өдрийн дараа ${rat(1-f2)} \\cdot {rat(1-f1)}x = {rat(c)}x$ үлдэнэ. ${rat(c)}x = {left}$, $x = {x}$.", f"After the first day ${rat(1-f1)}x$ is left, after the second ${rat(1-f2)} \\cdot {rat(1-f1)}x = {rat(c)}x$. ${rat(c)}x = {left}$, $x = {x}$."), ("Өдөр бүрийн дараа үлдсэн замыг $x$-ээр бичээрэй.", "Write what is left after each day in terms of $x$."), sol(f"x-{S(f1)}*x-{S(f2)}*(x-{S(f1)}*x)", str(left), x))


@G_.kind("modelling", 2, [(20, 10, 4000), (50, 20, 9000), (10, 20, -7200)])
def _(up, d, D_):
    k = Q(100 + up, 100) * Q(100 - d, 100)
    x = Q(D_) / (k - 1)
    assert x.q == 1
    T = U("төгрөг", "tugriks")
    dd = lambda v: f"{float(v):g}"
    m = abs(D_)
    how = ("их", "more") if D_ > 0 else ("бага", "less")
    last = w(T(m / Q(up, 100)), "missed-part", "Хямдралыг тооцоогүй байна.", "The price cut was left out.") if D_ > 0 else w(T(m / Q(d, 100)), "missed-part", "Эхний нэмэгдлийг тооцоогүй байна.", "The first rise was left out.")
    return P(f"Барааны үнийг ${up}\\%$-иар нэмээд, дараа нь шинэ үнийг ${d}\\%$-иар бууруулжээ. Одоогийн үнэ анхны үнээсээ ${big(m)}$ төгрөгөөр {how[0]} байна. Анхны үнийг олоорой.", f"The price of an item was raised by ${up}\\%$, and then the new price was cut by ${d}\\%$. The price is now ${big(m)}$ tugriks {how[1]} than at first. Find the original price.", T(x),
             [w(T(m / Q(abs(up - d), 100)), "percents-added", "Хувиудыг шууд хасаж болохгүй. Хоёр дахь хувийг шинэ үнээс бодно.", "The percents cannot simply be subtracted. The second one is taken from the new price."), last, w(T(x * k), "partial-answer", "Энэ нь одоогийн үнэ.", "That is the price now.")],
             (f"${dd(Q(100-d, 100))} \\cdot {dd(Q(100+up, 100))}x = {dd(k)}x$. ${dd(k)}x = x {'+' if D_ > 0 else '-'} {big(m)}$, $x = {big(x)}$.",) * 2, ("Анхны үнийг $x$ гээд өөрчлөлт бүрийн дараах үнийг бичээрэй.", "Call the original price $x$ and write the price after each change."), sol(f"{S(k)}*x", f"x+({D_})", x))


@G_.kind("modelling", 3, [(4, 6, 5, 10, 0), (12, 15, 4, 6, 1), (10, 15, 8, 4, 2)])
def _(v1, v2, late, early, i):
    one = lambda m: Q(m, 60) / (Q(1, v1) - Q(1, v2))
    x = one(late + early)
    assert x.q == 1
    who = [("Сараа гэрээсээ сургууль руу", "Saraa walks from home to school", "Сургууль гэрээс нь", "the school"), ("Бат гэрээсээ уулзалт руу дугуйгаар", "Bat cycles from home to a meeting", "Уулзалтын газар гэрээс нь", "the meeting place"), ("Номин гэрээсээ бэлтгэл рүү дугуйгаар", "Nomin cycles from home to her training", "Бэлтгэлийн газар гэрээс нь", "the training place")][i]
    u = U("км", "km")
    sm = rat(Q(late + early, 60))
    return P(f"{who[0]} цагт ${v1}$ км хурдтай явбал ${late}$ минут хоцорно. Цагт ${v2}$ км хурдтай явбал ${early}$ минут эрт очно. {who[2]} хэдэн км зайтай вэ?", f"{who[1]}. At ${v1}$ km per hour the trip ends ${late}$ minutes late. At ${v2}$ km per hour it ends ${early}$ minutes early. How many km from home is {who[3]}?", u(x),
             [w(u(abs(one(early - late))), "wrong-operation", "Хоцорсон ба эрт очсон минутыг хасжээ. Тэдгээр нь товлосон цагийн хоёр талд байгаа тул нэмнэ.", "The minutes late and early were subtracted. They lie on opposite sides of the set time, so add them."),
              w(u(x * 60), "unit-mixed", "Минутыг цагт шилжүүлээгүй байна.", "The minutes were not changed to hours."),
              w(u(one(early)), "missed-part", f"Зөвхөн эрт очсон ${early}$ минутыг тооцжээ. Хоёр хугацаа ${late + early}$ минутаар зөрнө.", f"Only the ${early}$ minutes early were used. The two times differ by ${late + early}$ minutes."), w(u(one(late)), "missed-part", f"Зөвхөн хоцорсон ${late}$ минутыг тооцжээ. Хоёр хугацаа ${late + early}$ минутаар зөрнө.", f"Only the ${late}$ minutes late were used. The two times differ by ${late + early}$ minutes.")],
             (f"Хоёр хугацаа ${late} + {early} = {late+early}$ минут буюу ${sm}$ цагаар зөрнө. ${F('x', v1)} - {F('x', v2)} = {sm}$, $x = {x}$.", f"The two times differ by ${late} + {early} = {late+early}$ minutes, that is ${sm}$ of an hour. ${F('x', v1)} - {F('x', v2)} = {sm}$, $x = {x}$."), ("Замыг $x$ гээд хоёр хугацааг бичээрэй. Тэд хэдэн минутаар зөрөх вэ?", "Call the distance $x$ and write the two times. By how many minutes do they differ?"), sol(f"x/{v1}-x/{v2}", S(Q(late + early, 60)), x))


@G_.kind("figure", 3, [(2, 3, 4), (3, 5, 2), (3, 4, 5)])
def _(m, n, d):
    # m long sides on top = n short sides below
    wd = Q(m * d, n - m)
    l = wd + d
    assert m * l == n * wd and wd.q == 1
    W_, H = m * l, wd + l
    k = 7 / float(W_)
    ps, ob = {}, []
    for i in range(n):
        box(ps, ob, f"v{i}", float(i * wd) * k, 0, float(wd) * k, float(l) * k)
    for i in range(m):
        box(ps, ob, f"h{i}", float(i * l) * k, float(l) * k, float(l) * k, float(wd) * k)
    per = 2 * (W_ + H)
    u = U("см", "cm")
    return P(f"Том тэгш өнцөгтийг ижил жижиг тэгш өнцөгтүүдээс бүтээжээ. Жижиг тэгш өнцөгтийн урт нь өргөнөөсөө ${d}$ см-ээр их. Том тэгш өнцөгтийн периметрийг олоорой.", f"The large rectangle is made of equal small rectangles. A small rectangle is ${d}$ cm longer than it is wide. Find the perimeter of the large rectangle.", u(per),
             [w(u(W_ + H), "half-forgotten", "Энэ нь периметрийн хагас.", "That is half of the perimeter."), w(u(2 * (l + wd)), "partial-answer", "Энэ нь нэг жижиг тэгш өнцөгтийн периметр.", "That is the perimeter of one small rectangle."), w(u(wd), "partial-answer", "Энэ нь жижиг тэгш өнцөгтийн өргөн.", "That is the width of a small rectangle.")],
             (f"Өргөнийг $x$ гэвэл ${m}(x + {d}) = {n}x$, $x = {wd}$. Том тэгш өнцөгтийн талууд ${W_}$ ба ${H}$ см, периметр нь $2({W_} + {H}) = {per}$ см.", f"Call the width $x$: ${m}(x + {d}) = {n}x$, $x = {wd}$. The sides of the large rectangle are ${W_}$ and ${H}$ cm, and its perimeter is $2({W_} + {H}) = {per}$ cm."), ("Том тэгш өнцөгтийн дээд ба доод талыг жижиг тэгш өнцөгтийн талуудаар бичээрэй.", "Write the top and the bottom of the large rectangle with the sides of the small ones."), sol(f"{m}*(x+{d})", f"{n}*x", wd) + [f"Eq(2*({m}*({wd}+{d})+{wd}+{wd}+{d}), {per})"], fig=geo_fig(ps, ob, height=180))


# ---------------------------------------------------------------- H
H_ = Part("H", 3, ("Алдаа олох, ухаалаг бодох", "Find the mistake, work smart"),
          ("Бодолт бүрийг анхны мөртэй нь тулгаж шалгана.", "Check every solution against its first line."),
          ("Бодолтын алдааг засах, тэгшитгэлийн бүтцийг ашиглан хялбар бодох.", "Correct a wrong solution, and use the structure of an equation to save work."),
          ("Шийдийг үргэлж анхны тэгшитгэлд орлуулж шалгана.", "Always check a solution in the original equation."))


@H_.kind("find-the-mistake", 2, [(4, 6, 2, 0, 11), (9, -6, 3, 0, 13), (10, 15, 5, 1, 7)])
def _(a, b, m, c, d):
    p, q = a // m, b // m
    x, bad = Q(d - q, p - c), Q(d - b, p - c)
    assert x.q == 1
    R = lin(c, d)
    f = F(lin(a, b), m)
    t = lambda h: table(h, [["$1$", f"${f} = {R}$"], ["$2$", f"${lin(p, b)} = {R}$"], ["$3$", f"$x = {rat(bad)}$"]])
    third = (X(d - q), "forgot-to-divide") if p - c != 1 else (X(d + q), "moved-without-sign")
    return P(f"Билгүүний бодолтод нэг алдаа байна.{t(['Мөр', 'Бодолт'])}Тэгшитгэлийн зөв шийдийг бичээрэй.", f"There is one mistake in Bilguun's work.{t(['Line', 'Work'])}Write the correct solution of the equation.", X(x),
             [w(X(bad), "divided-one-term", f"Энэ нь Билгүүний хариу. Тэр зөвхөн эхний гишүүнийг {W(m, 'dat')} хуваажээ.", f"That is Bilguun's answer. He divided only the first term by ${m}$."), third, (X(-x), "sign-lost")],
             (f"Алдаа $2$ дахь мөрөнд байна: хүртвэрийн хоёр гишүүнийг хоёуланг нь {W(m, 'dat')} хуваана. ${lin(p, q)} = {R}$, $x = {x}$.", f"The mistake is in line $2$: both terms of the numerator are divided by ${m}$. ${lin(p, q)} = {R}$, $x = {x}$."), (f"${f}$ бутархайг хоёр бутархай болгож задлаарай.", f"Split ${f}$ into two fractions."), sol(f"({a}*x+({b}))/{m}", f"{c}*x+{d}", x))


@H_.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    two = ("Энэ нь Сүхээгийн тэгшитгэлийн шийд. Түүний тэгшитгэлд хоёр алдаа бий.", "That is the solution of Sukhee's equation. It has two mistakes.")
    mn, en, bad, good, l, r, x, wr = [
        ("$n$ тоонд $5$-ыг нэмж, нийлбэрийг $2$-оор үржүүлэхэд $A$ гарчээ. $n$ тоог $3$-аар үржүүлэхэд $B$ гарчээ. $A$ тоо $B$ тооноос $4$-өөр бага.", "Adding $5$ to a number $n$ and multiplying the sum by $2$ gives $A$. Multiplying $n$ by $3$ gives $B$. The number $A$ is $4$ less than $B$.", "2n + 5 = 4 - 3n", "2(n + 5) = 3n - 4", "2*(n+5)", "3*n-4", 14, [(Q(-1, 5), "reversed-relation", *two), (Q(-6, 5), "reversed-relation", "«$4$-өөр бага» гэдгийг $3n - 4$ гэж бичнэ.", "“$4$ less than” is written $3n - 4$."), (9, "distribute-first-term-only", "Нийлбэрийг бүхэлд нь $2$-оор үржүүлэх тул хаалт хэрэгтэй.", "The whole sum is multiplied by $2$, so a bracket is needed.")]),
        ("$n$ тооноос $2$-ыг хасаж, ялгаврыг $4$-өөр үржүүлэхэд $A$ гарчээ. $n$ тоог $2$-оор үржүүлэхэд $B$ гарчээ. $A$ тоо $B$ тооноос $6$-аар их.", "Subtracting $2$ from a number $n$ and multiplying the difference by $4$ gives $A$. Multiplying $n$ by $2$ gives $B$. The number $A$ is $6$ more than $B$.", "4n - 2 = 2n + 6", "4(n - 2) = 2n + 6", "4*(n-2)", "2*n+6", 7, [(4, "distribute-first-term-only", "Энэ нь Сүхээгийн тэгшитгэлийн шийд. Ялгаврыг бүхэлд нь $4$-өөр үржүүлнэ.", "That is the solution of Sukhee's equation. The whole difference is multiplied by $4$."), (1, "reversed-relation", "$6$-г буруу талд нь нэмжээ. Энэ тооны хувьд $A$ нь $B$ тооноос $6$-аар их биш, бага байна.", "The $6$ was added on the wrong side. For this number $A$ is $6$ less than $B$, not $6$ more."), (-7, "sign-lost", "Тэмдэг эсрэг байна. Бодлогын нөхцөлөөр шалгаарай.", "The sign is the wrong way round. Check with the text of the problem.")]),
        ("$n$ тоонд $1$-ийг нэмж, нийлбэрийг $3$-аар үржүүлэхэд $A$ гарчээ. $n$ тоог $5$-аар үржүүлэхэд $B$ гарчээ. $A$ тоо $B$ тооноос $7$-гоор бага.", "Adding $1$ to a number $n$ and multiplying the sum by $3$ gives $A$. Multiplying $n$ by $5$ gives $B$. The number $A$ is $7$ less than $B$.", "3n + 1 = 7 - 5n", "3(n + 1) = 5n - 7", "3*(n+1)", "5*n-7", 5, [(Q(3, 4), "reversed-relation", *two), (Q(1, 2), "reversed-relation", "«$7$-гоор бага» гэдгийг $5n - 7$ гэж бичнэ.", "“$7$ less than” is written $5n - 7$."), (4, "distribute-first-term-only", "Нийлбэрийг бүхэлд нь $3$-аар үржүүлэх тул хаалт хэрэгтэй.", "The whole sum is multiplied by $3$, so a bracket is needed.")])][i]
    return P(f"{mn} Сүхээ үүнийг ${bad}$ гэж буруу бичжээ. $n$ тоог олоорой.", f"{en} Sukhee wrote this as ${bad}$, which is wrong. Find the number $n$.", X(x, "n"), [w(X(v, "n"), t, m, e) for v, t, m, e in wr],
             (f"Зөв тэгшитгэл нь ${good}$. Эндээс $n = {x}$.", f"The correct equation is ${good}$. So $n = {x}$."), ("Юуг үржүүлж, юунаас юуг хасаж байгааг тус тусад нь бичээрэй.", "Write separately what is multiplied and what is subtracted from what."), sol(l, r, x, "n"))


@H_.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    xa, bc = F("x", "a"), F("bc", 2)
    f, bad, a, work, wr, ck = [
        (f"{xa} + b = c", "ac - b", "a(c - b)", f"{xa} = c - b", [("ac - b", "multiplied-one-term", "Энэ нь Анужины хариу. $a$-аар $b$-г бас үржүүлнэ.", "That is Anujin's answer. The $a$ multiplies the $b$ as well."), ("a(c + b)", "wrong-inverse", "$b$ нэмэгдэж байгаа тул хасаж арилгана.", "$b$ is added, so subtract it."), (F("c - b", "a"), "wrong-inverse", "$x$ нь $a$-д хуваагдсан тул буцаахдаа үржүүлнэ.", "$x$ is divided by $a$, so multiply to undo it.")], "Eq(simplify(a*(c-b)/a+b-c), 0)"),
        (f"y = {F('a - x', 'b')}", "by - a", "a - by", "by = a - x", [("by - a", "sign-lost", "Энэ нь Анужины хариу. $x$-ийн өмнөх хасах тэмдгийг орхижээ.", "That is Anujin's answer. The minus in front of $x$ was left out."), ("b(a - y)", "undo-order", "$b$-ээр зөвхөн $y$-ийг үржүүлнэ, $a$-г үржүүлэхгүй.", "The $b$ multiplies only $y$, not $a$."), (f"a - {F('y', 'b')}", "wrong-inverse", "$b$-д хуваасныг үржүүлж буцаана.", "Undo dividing by $b$ with multiplying.")], "Eq(simplify((a-(a-b*y))/b-y), 0)"),
        (f"{F('2x - a', 'b')} = c", f"{bc} + a", F("bc + a", 2), "2x = bc + a", [(f"{bc} + a", "divided-one-term", "Энэ нь Анужины хариу. $a$-г бас $2$-т хуваана.", "That is Anujin's answer. The $a$ is divided by $2$ as well."), (F("bc - a", 2), "moved-without-sign", "$-a$-г нөгөө талд шилжүүлэхэд $+a$ болно.", "$-a$ becomes $+a$ on the other side."), ("bc + a", "forgot-to-divide", *WHY["forgot-to-divide"])], "Eq(simplify((2*((b*c+a)/2)-a)/b-c), 0)")][i]
    return P(f"${f}$ тэгшитгэлээс Анужин $x = {bad}$ гэж буруу илэрхийлжээ. $x$-ийг зөв илэрхийлээрэй.", f"From ${f}$ Anujin got $x = {bad}$, which is wrong. Solve for $x$ correctly.", f"$x = {a}$", [w(f"$x = {v}$", t, m, n) for v, t, m, n in wr],
             (f"${work}$, эндээс $x = {a}$.", f"${work}$, so $x = {a}$."), ("Үсгүүдийн оронд хялбар тоо тавьж шалгаж болно.", "You can put easy numbers in place of the letters to check."), [ck])


@H_.kind("recall", 2, [(0,), (1,), (2,)])
def _(i):
    ln2 = ("Эдгээр нь хоёр дахь мөрийн утгууд. Шалгалтыг анхны тэгшитгэлд хийнэ.", "Those are the values in the second line. The check is done in the original equation.")
    e, l2, x, lv, rv, l, r, wr, true = [
        ("4 - 3(x - 1) = x + 9", "1 - 3x = x + 9", -2, 13, 7, "4-3*(x-1)", "x+9", [((7, 7), "wrong-line", *ln2), ((-5, 7), "distribute-sign", "$-3 \\cdot (-3)$ үржвэр эерэг байна.", "$-3 \\cdot (-3)$ is positive."), ((-3, 7), "undo-order", "$4 - 3$-ыг эхэлж бодож болохгүй. Үржүүлэх үйлдлийг эхэлж хийнэ.", "$4 - 3$ must not be worked out first. The multiplication comes first.")], Q(-1, 2)),
        ("2(x + 5) = 5x - 4", "2x + 5 = 5x - 4", 3, 16, 11, "2*(x+5)", "5*x-4", [((11, 11), "wrong-line", *ln2), ((16, 19), "sign-lost", "Баруун талд $4$-ийг нэмэхгүй, хасна.", "On the right the $4$ is subtracted, not added."), ((13, 11), "undo-order", "Эхлээд хаалтан доторхыг бодоод, дараа нь $2$-оор үржүүлнэ.", "Work out the bracket first, then multiply by $2$.")], Q(14, 3)),
        (f"{F('x', 2)} + 1 = {F('x', 4)} + 3", "2x + 1 = x + 3", 2, 2, Q(7, 2), "x/2+1", "x/4+3", [((5, 5), "wrong-line", *ln2), ((2, 5), "arith", f"${F(2, 4)}$ нь $2$ биш, ${F(1, 2)}$.", f"${F(2, 4)}$ is ${F(1, 2)}$, not $2$."), ((3, Q(7, 2)), "arith", f"${F(2, 2)}$ нь $2$ биш, $1$.", f"${F(2, 2)}$ is $1$, not $2$.")], 8)][i]
    p = lambda v: f"${pt(*v)}$"
    return P(f"Билгүүн ${e}$ тэгшитгэлээс ${l2}$ гэсэн мөр гаргаад $x = {x}$ гэж олжээ. Түүний хариуг анхны тэгшитгэлд орлуулж, (зүүн талын утга, баруун талын утга) гэсэн хосыг бичээрэй.", f"From ${e}$ Bilguun got the line ${l2}$ and then $x = {x}$. Substitute his answer into the original equation and write the pair (value of the left side, value of the right side).", p((lv, rv)), [w(p(v), t, m, n) for v, t, m, n in wr],
             (f"Зүүн тал ${rat(lv)}$, баруун тал ${rat(rv)}$. Тэнцүү биш тул $x = {x}$ шийд биш. Зөв шийд нь $x = {rat(true)}$.", f"The left side is ${rat(lv)}$ and the right side is ${rat(rv)}$. They differ, so $x = {x}$ is not a solution. The correct one is $x = {rat(true)}$."), ("Хоёр дахь мөрд биш, эхний тэгшитгэлд орлуулаарай.", "Substitute into the first equation, not into the second line."),
             [f"Eq(({l}).subs(x, {x}), {S(lv)})", f"Eq(({r}).subs(x, {x}), {S(rv)})"] + sol(l, r, true))


@H_.kind("compare", 2, [(["2x - 3 = 7", "6x - 9 = 21", "2x + 3 = -7", "x - 1.5 = 3.5"], 3, 5, -5, [(2, -3, 7), (6, -9, 21), (2, 3, -7), (1, Q(-3, 2), Q(7, 2))]),
                          (["4x + 8 = 20", "x + 8 = 5", "x + 2 = 5", "-4x - 8 = -20"], 2, 3, -3, [(4, 8, 20), (1, 8, 5), (1, 2, 5), (-4, -8, -20)]),
                          ([f"{F('x', 2)} + {F('x', 3)} = 5", "3x + 2x = 30", "x = 6", "3x + 2x = 5"], 4, 6, 1, [(Q(5, 6), 0, 5), (5, 0, 30), (1, 0, 6), (5, 0, 5)])])
def _(es, k, x, y, cs):
    t = lambda h: table(h, [[f"${i+1}$", f"${e}$"] for i, e in enumerate(es)])
    assert all(Q(d - b) / a == (x if i + 1 != k else y) for i, (a, b, d) in enumerate(cs))
    how = {3: ("Эхний тэгшитгэлийг $3$-аар үржүүлбэл $2$ дугаартай нь, $2$-т хуваавал $4$ дугаартай нь гарна.", "Multiplying the first equation by $3$ gives number $2$, and dividing it by $2$ gives number $4$."), 2: ("Эхний тэгшитгэлийг $4$-т хуваавал $3$ дугаартай нь, $-1$-ээр үржүүлбэл $4$ дугаартай нь гарна.", "Dividing the first equation by $4$ gives number $3$, and multiplying it by $-1$ gives number $4$."), 4: ("Эхний тэгшитгэлийг $6$-аар үржүүлбэл $2$ дугаартай нь гарч, түүний шийд нь $3$ дугаартай мөр болно.", "Multiplying the first equation by $6$ gives number $2$, and number $3$ is its solution.")}[k]
    return P(f"Дөрвөн тэгшитгэлийн гурав нь ижил шийдтэй.{t(['Дугаар', 'Тэгшитгэл'])}Өөр шийдтэй нэгийнх нь дугаарыг бичээрэй.", f"Three of the four equations have the same solution.{t(['Number', 'Equation'])}Write the number of the one with a different solution.", N_(k), [w(N_(i), "equivalence-missed", f"Энэ тэгшитгэлийн шийд нь $x = {x}$. Өөр хоёр тэгшитгэл ч ийм шийдтэй.", f"The solution of this one is $x = {x}$. Two others have it as well.") for i in range(1, 5) if i != k],
             (f"{how[0]} Эдгээрийн шийд нь $x = {x}$, харин ${k}$ дугаартай тэгшитгэлийн шийд нь $x = {y}$.", f"{how[1]} Their solution is $x = {x}$, but number ${k}$ has the solution $x = {y}$."), ("Хоёр талыг нэг тоогоор үржүүлэх, хуваах замаар нэгээс нь нөгөөг нь гаргаж болох уу?", "Can you get one from another by multiplying or dividing both sides?"), [f"Eq({S(a)}*({x if i + 1 != k else y})+({S(b)}), {S(d)})" for i, (a, b, d) in enumerate(cs)])


@H_.kind("multi-step", 3, [(0,), (1,), (2,)])
def _(i):
    e, x, sm, work, wr, ck = [
        ("x + 2x + 3x + \\dots + 20x = 630", 3, "210x = 630", ("$1 + 2 + \\dots + 20 = 10 \\cdot 21 = 210$.",) * 2, [(Q(63, 2), "wrong-sum", "Гишүүний тоо $20$-ийг коэффициентуудын нийлбэр гэж авчээ. Коэффициентууд $1$, $2$, $3$ гэх мэт өсөж байна.", "The number of terms, $20$, was taken for the sum of the coefficients. The coefficients grow: $1$, $2$, $3$ and so on."), (Q(3, 2), "wrong-sum", "$21$ гэсэн нийлбэртэй хос $20$ биш, $10$ байна.", "There are $10$ pairs with the sum $21$, not $20$."), (30, "wrong-sum", "Зөвхөн нэг хосын нийлбэр $21$-ийг авчээ. Ийм хос $10$ бий.", "Only one pair with the sum $21$ was used. There are $10$ such pairs.")], ["Eq(20*21/2, 210)", "Eq(210*3, 630)"]),
        ("(x + 1) + (x + 2) + \\dots + (x + 20) = 410", 10, "20x + 210 = 410", ("$20$ ширхэг $x$ байгаа ба $1 + 2 + \\dots + 20 = 210$.", "There are $20$ terms $x$, and $1 + 2 + \\dots + 20 = 210$."), [(200, "forgot-to-divide", "$20x = 200$ гарна. $x$-ийн коэффициентод хуваах үлджээ.", "The line is $20x = 200$. It still has to be divided by the coefficient of $x$."), (Q(41, 2), "missed-part", "$1$, $2$, $\\dots$, $20$ тоонуудын нийлбэрийг хасаагүй байна.", "The sum of the numbers $1$, $2$, $\\dots$, $20$ was not subtracted."), (Q(-1, 2), "wrong-sum", "$1 + 2 + \\dots + 20$ нийлбэр $420$ биш. $21$ гэсэн нийлбэртэй $10$ хос бий.", "The sum $1 + 2 + \\dots + 20$ is not $420$. There are $10$ pairs with the sum $21$.")], ["Eq(20*21/2, 210)", "Eq(20*10 + 210, 410)"]),
        ("100x - 99x + 98x - 97x + \\dots + 2x - x = 150", 3, "50x = 150", ("Хос бүр $x$ өгнө: $100x - 99x = x$. Ийм $50$ хос байна.", "Each pair gives $x$: $100x - 99x = x$. There are $50$ such pairs."), [(Q(3, 2), "wrong-sum", "$100$ гишүүн байгаа ч хос нь $50$.", "There are $100$ terms, but only $50$ pairs."), (150, "missed-part", "Зөвхөн нэг хосыг тооцжээ.", "Only one pair was counted."), (-3, "sign-lost", "$100x - 99x$ нь $x$, $-x$ биш.", "$100x - 99x$ is $x$, not $-x$.")], ["Eq(expand(100*x - 99*x), x)", "Eq((100 - 2)/2 + 1, 50)", "Eq(50*3, 150)"])][i]
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", X(x), [w(X(v), t, m, n) for v, t, m, n in wr],
             (f"{work[0]} Иймд ${sm}$, $x = {x}$.", f"{work[1]} So ${sm}$ and $x = {x}$."), ("Гишүүдийг хосоор нь бүлэглээрэй.", "Group the terms in pairs."), ck)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Шууд бодохоос өмнө тэгшитгэлийн бүтцийг ажиглаарай.", "Look at how the equation is built before you start."),
         ("Танил бус тэгшитгэл, параметр, хөдөлгөөний бодлогыг шугаман тэгшитгэлд шилжүүлэх.", "Bring unfamiliar equations, parameters and motion to a linear equation."),
         ("Ижил хэсэг гаргахын тулд хоёр талд тохиромжтой тоо нэмж, хасаж болно.", "To make equal parts appear, add or subtract a suitable number on both sides."))


@Z.kind("reverse", 4, [(0,), (1,), (2,)])
def _(i):
    x0, e2, x, work, wr, ck = [
        (4, "ax + c = b", -4, "c - b = 4a,\\ ax = b - c = -4a", [(4, "sign-lost", "$b$ ба $c$ байраа сольсон тул $c - b$ ялгаврын тэмдэг өөрчлөгдөнө.", "$b$ and $c$ have changed places, so $c - b$ changes its sign."), (Q(1, 4), "inverted", "$a$ хэвээрээ байгаа тул урвуу тоо гарахгүй. Тэмдгийг ч бас шалгаарай.", "$a$ has not changed, so there is no reciprocal. Check the sign as well."), (Q(-1, 4), "inverted", "Тэмдэг нь зөв, гэхдээ $a$ хэвээрээ тул урвуу тоо гарахгүй.", "The sign is right, but $a$ has not changed, so there is no reciprocal.")], "(b-c)/a"),
        (6, "3ax + b = c", 2, "c - b = 6a,\\ 3ax = c - b = 6a", [(18, "inverted", "Коэффициент $3$ дахин ихэсвэл шийд $3$ дахин багасна.", "When the coefficient becomes $3$ times larger, the solution becomes $3$ times smaller."), (6, "wrong-reason", "Коэффициент өөрчлөгдсөн тул шийд ч өөрчлөгдөнө.", "The coefficient has changed, so the solution changes too."), (3, "wrong-operation", "$6$-гаас $3$-ыг хасахгүй, $6$-г $3$-т хуваана.", "$6$ is divided by $3$. The $3$ is not subtracted.")], "(c-b)/(3*a)"),
        (5, "ax + 2b = 2c", 10, "c - b = 5a,\\ ax = 2(c - b) = 10a", [(5, "wrong-reason", "$a$-г $2$-оор үржүүлээгүй тул энэ нь анхны тэгшитгэлийг $2$-оор үржүүлсэн тэгшитгэл биш.", "$a$ was not multiplied by $2$, so this is not the first equation multiplied by $2$."), (Q(5, 2), "inverted", "$c - b$ ялгавар $2$ дахин ихэссэн, багасаагүй.", "The difference $c - b$ became $2$ times larger, not smaller."), (7, "wrong-operation", "$5$ дээр $2$-ыг нэмэхгүй, $5$-ыг $2$-оор үржүүлнэ.", "$5$ is multiplied by $2$. The $2$ is not added.")], "(2*c-2*b)/a")][i]
    return P(f"$a \\ne 0$ бөгөөд $ax + b = c$ тэгшитгэлийн шийд нь $x = {x0}$. ${e2}$ тэгшитгэлийн шийдийг олоорой.", f"$a \\ne 0$, and the solution of $ax + b = c$ is $x = {x0}$. Find the solution of ${e2}$.", X(x), [w(X(v), t, m, n) for v, t, m, n in wr],
             (f"${work}$. $a \\ne 0$ тул $x = {x}$.", f"${work}$. Since $a \\ne 0$, $x = {x}$."), ("$c - b$ ялгаврыг $a$-аар илэрхийлээрэй.", "Write the difference $c - b$ in terms of $a$."), [f"Eq(simplify(({ck}).subs(c, b+{x0}*a)), {x})"])


@Z.kind("modelling", 5, [(4, 6, 2), (3, 5, 3), (5, 10, 3)])
def _(p, q, k):
    t = (k - 1) / (Q(k, p) - Q(1, q))
    assert 0 < t < p and 1 - t / q == k * (1 - t / p)
    u = N_  # no unit: a typed fraction with a word after it is not matched
    burnt = f"${q}$ цаг шатдаг лаа"
    return P(f"Ижил өндөртэй хоёр лааг зэрэг асаав. Лаа тус бүр жигд шатна. Нэг нь ${p}$ цаг, нөгөө нь ${q}$ цаг шатаад дуусна. Хэдэн цагийн дараа {burnt} нөгөөгөөсөө ${k}$ дахин өндөр болох вэ?", f"Two candles of the same height are lit at the same moment. Each burns at a steady rate. One burns down in ${p}$ hours and the other in ${q}$ hours. After how many hours is the ${q}$-hour candle ${k}$ times as tall as the other one?", u(t),
             [w(u(p), "contradiction-missed", "Энэ үед хурдан шатдаг лаа дуусчихсан байна.", "By then the faster candle has burned out."), w(u(Q(p + q, 2)), "averaged", "Энэ нь хоёр хугацааны дундаж. Тэр үед хурдан шатдаг лаа дуусчихсан байна.", "That is the average of the two times. By then the faster candle has burned out."), w(u(Q(p, 2)), "wrong-reason", f"Энэ үед хурдан шатдаг лаа хагасаа шатсан. Нөгөө нь ${k}$ дахин өндөр эсэхийг шалгаарай.", f"By then half of the faster candle has burned. Check whether the other one is ${k}$ times as tall.")],
             (f"Анхны өндрийг $1$ гэвэл $1 - {F('t', q)} = {k}\\left(1 - {F('t', p)}\\right)$. Эндээс $t = {rat(t)}$.", f"Take the starting height as $1$: $1 - {F('t', q)} = {k}\\left(1 - {F('t', p)}\\right)$. So $t = {rat(t)}$."), ("Анхны өндрийг $1$ гээд $t$ цагийн дараах өндрүүдийг бичээрэй.", "Take the starting height as $1$ and write both heights after $t$ hours."), sol(f"1-t/{q}", f"{k}*(1-t/{p})", t, "t"))


@Z.kind("figure", 5, [(3, 0), (4, 180), (7, -180)])
def _(h, th):
    v = Q(2 * (30 * h + th), 11)
    assert 0 < v < 60
    ps, ob, tx = {"O": (0, 0)}, [circle("O", 3)], []
    for i in range(12):
        g = math.radians(90 - 30 * i)
        ps[f"a{i}"], ps[f"b{i}"] = (2.75 * math.cos(g), 2.75 * math.sin(g)), (3 * math.cos(g), 3 * math.sin(g))
        ob.append(seg(f"a{i}", f"b{i}"))
        if i % 3 == 0:
            tx.append((2.3 * math.cos(g), 2.3 * math.sin(g), str(i or 12)))
    g = math.radians(90 - 30 * h)
    ps["H"], ps["M"] = (1.2 * math.cos(g), 1.2 * math.sin(g)), (0, 1.75)
    ob += [seg("O", "H", color="accent"), seg("O", "M")]
    fig = drawn(ps, ob, tx, height=190)
    ask = ("давхцах", "exactly on top of each other") if th == 0 else ("яг эсрэг зүг рүү заах", "pointing in exactly opposite directions")
    g0 = 30 * h + th
    rhs = f"{30*h} + 0.5t{'' if th == 0 else ' ' + sg(th)}"
    u = N_  # no unit: a typed fraction with a word after it is not matched
    return P(f"Цаг яг ${h}$ болж байна. Хэдэн минутын дараа минутын зүү ба цагийн зүү анх удаа {ask[0]} вэ? Хариуг бутархайгаар бичээрэй.", f"It is exactly ${h}$ o'clock. After how many minutes will the minute hand and the hour hand first be {ask[1]}? Write the answer as a fraction.", u(v),
             [w(u(Q(g0, 6)), "missed-part", "Цагийн зүү ч бас хөдөлнө.", "The hour hand moves as well."), w(u(Q(2 * g0, 13)), "rates-added", "Хоёр зүү нэг зүгт эргэнэ. Хурдуудыг нь нэмэхгүй, хасна.", "Both hands turn the same way. Their speeds are subtracted, not added."), w(u(Q(g0, 5)), "arith", "Цагийн зүү минутад $1°$ биш, $0.5°$ эргэнэ.", "The hour hand turns $0.5°$ a minute, not $1°$.")],
             (f"Минутын зүү минутад $6°$, цагийн зүү $0.5°$ эргэнэ. $6t = {rhs}$, $5.5t = {g0}$, $t = {rat(v)}$.", f"The minute hand turns $6°$ a minute and the hour hand $0.5°$. $6t = {rhs}$, $5.5t = {g0}$, $t = {rat(v)}$."), ("Зүү тус бүр нэг минутад хэдэн градус эргэх вэ?", "How many degrees does each hand turn in a minute?"), sol("6*t", f"{30*h}+t/2+({th})", v, "t"), fig=fig)


@Z.kind("reverse", 5, [("a(x - 1) = 3x + 5", "a*(x-1)", "3*x+5", 3, 1, 8), ("a(x + 1) = 2x + 11", "a*(x+1)", "2*x+11", 2, -1, 9), ("a(x - 2) = x + 10", "a*(x-2)", "x+10", 1, 2, 12)])
def _(e, l, r, p, c, n):
    good = sum(1 for a in range(-60, 61) if a != p and Q(n, a - p).q == 1)
    s = f"{c} + {F(n, f'a - {p}')}"
    return P(f"$a$ нь бүхэл тоо. $a$-гийн хэдэн утганд ${e}$ тэгшитгэлийн шийд бүхэл тоо байх вэ?", f"$a$ is an integer. For how many values of $a$ is the solution of ${e}$ an integer?", N_(good),
             [w(N_(good // 2), "missed-part", f"$a - {p}$ сөрөг ч байж болно. Сөрөг хуваагчдыг орхижээ.", f"$a - {p}$ may be negative too. The negative divisors were left out."), w(N_(good - 1), "missed-part", "$x = 0$ ч бүхэл тоо. Түүнд харгалзах $a$-г орхижээ.", "$x = 0$ is an integer too. The $a$ that gives it was left out."), w(N_(good + 1), "identity-missed", f"$a = {p}$ үед $x$ арилж, тэгшитгэл шийдгүй болно.", f"For $a = {p}$ the $x$ disappears and there is no solution.")],
             (f"$x$-тэй гишүүдийг цуглуулж бодвол $x = {s}$. $a - {p}$ нь {W(n, 'gen')} хуваагч байх ёстой. Эерэг, сөрөг нийлээд ${good}$ хуваагч бий.", f"Collect $x$ and solve: $x = {s}$. So $a - {p}$ must be a divisor of ${n}$. Counting positive and negative ones, there are ${good}$."),
             ("Шийдийг $a$-аар илэрхийлээд, тогтмол тоо ба бутархайн нийлбэр болгож бичээрэй.", "Write the solution in terms of $a$ as a constant plus a fraction."), [f"Eq(simplify(({l}-({r})).subs(x, {c}+{n}/(a-{p}))), 0)", f"Eq(2*divisor_count({n}), {good})"])


@Z.kind("multi-step", 5, [(0,), (1,), (2,)])
def _(i):
    e, x, l, r, tr, wr = [
        (f"{F('x + 1', 49)} + {F('x + 3', 47)} = {F('x + 5', 45)} + {F('x + 7', 43)}", -50, "(x+1)/49+(x+3)/47", "(x+5)/45+(x+7)/43", ("Бутархай бүр дээр $1$ нэмэхэд хүртвэр бүр $x + 50$ болно. Зүүн талын хуваарь бүр баруун талынхаас том тул хоёр талын коэффициент тэнцүү биш. Иймд $x + 50 = 0$.", "Add $1$ to each fraction and every numerator becomes $x + 50$. Both denominators on the left are larger than those on the right, so the coefficients on the two sides are not equal. So $x + 50 = 0$."), (50, -1)),
        (f"{F('x - 1', 9)} + {F('x - 2', 8)} = {F('x - 3', 7)} + {F('x - 4', 6)}", 10, "(x-1)/9+(x-2)/8", "(x-3)/7+(x-4)/6", ("Бутархай бүрээс $1$ хасахад хүртвэр бүр $x - 10$ болно. Зүүн талын хуваарь бүр баруун талынхаас том тул хоёр талын коэффициент тэнцүү биш. Иймд $x - 10 = 0$.", "Subtract $1$ from each fraction and every numerator becomes $x - 10$. Both denominators on the left are larger than those on the right, so the coefficients on the two sides are not equal. So $x - 10 = 0$."), (-10, 1)),
        (f"{F('x + 2', 28)} + {F('x + 5', 25)} + {F('x + 9', 21)} = -3", -30, "(x+2)/28+(x+5)/25+(x+9)/21", "-3", ("Бутархай бүр дээр $1$ нэмэхэд хүртвэр бүр $x + 30$, баруун тал $0$ болно. Иймд $x + 30 = 0$.", "Add $1$ to each fraction: every numerator becomes $x + 30$ and the right side becomes $0$. So $x + 30 = 0$."), (30, -2))][i]
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", X(x),
             [(X(wr[0]), "sign-lost"), w(X(wr[1]), "partial-answer", "Энэ утганд зөвхөн эхний бутархай тэг болно.", "This value makes only the first fraction zero."), w(X(0), "arith", "$x = 0$-ийг орлуулахад хоёр тал тэнцэхгүй.", "The two sides are not equal when $x = 0$.")],
             (f"{tr[0]} $x = {x}$.", f"{tr[1]} $x = {x}$."), ("Бутархай бүрд хүртвэр ба хуваарийн нийлбэр, ялгаврыг ажиглаарай.", "In each fraction look at the sum or the difference of the numerator and the denominator."), sol(l, r, x))


PARTS = [A, B, C, D, E_, F_, G_, H_, Z]
