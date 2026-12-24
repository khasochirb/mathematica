# -*- coding: utf-8 -*-
"""Algebra 1 · Quadratic equations and functions.

Skill: read a parabola from its symmetry, find its vertex, solve a quadratic
equation by square roots, factoring, completing the square or the formula,
count solutions with the discriminant, and use all this in a story.
What goes wrong: the minus of -b/(2a) is lost, a product is split against a
number that is not zero, one of the two solutions is dropped, the number taken
out of the square is not multiplied by a, only part of the formula is divided
by 2a, a solution the story forbids is kept.
Can do it: sees symmetry and structure before calculating, moves between the
graph, the equation and the story, and finds an unknown coefficient.
"""
from itertools import permutations

from bank_kit import WHY, F, P, Part, W, big, curve, geo_fig, lin, par, plane, polygon, pt, rat, seg, sg, table
from sympy import Rational as Q, sqrt

UNIT, PREFIX = "quadratic-equations", "alg1-qe"
TITLE = ("Квадрат тэгшитгэл ба функц", "Quadratic Equations & Functions")
BLURB = ("Параболын тэгш хэм ба орой, квадрат тэгшитгэлийг язгуур гаргах, үржигдэхүүн болгон задлах, бүтэн квадрат ялгах, томьёогоор бодох, дискриминант, өгүүлбэртэй бодлого.",
         "The symmetry and vertex of a parabola, solving by square roots, factoring, completing the square and the formula, the discriminant, and word problems.")
MASTERY = {
    "skill": ("Параболын тэгш хэмийг ашиглаж, квадрат тэгшитгэлийг хэлбэрт нь тохирсон аргаар бодож, шийдийг график ба өгүүлбэртэй холбоно.",
              "Use the symmetry of a parabola, solve a quadratic equation by a method that suits it, and link the solutions to a graph or a story."),
    "mistakes": [
        ("Оройн томьёо $x = -\\frac{b}{2a}$-ийн хасах тэмдгийг орхих.", "Losing the minus in $x = -\\frac{b}{2a}$."),
        ("Үржвэр тэгтэй тэнцүү биш байхад үржигдэхүүн бүрийг тэр тоотой тэнцүүлэх.", "Splitting a product that is not equal to zero."),
        ("Квадрат язгуур гаргахдаа сөрөг тохиолдлыг мартах.", "Forgetting the negative case when taking a square root."),
        ("Бүтэн квадрат ялгахдаа хассан тоог хаалтны өмнөх коэффициентээр үржүүлэхгүй байх.", "Not multiplying the subtracted number by the coefficient in front of the bracket."),
        ("Өгүүлбэрт тохирохгүй шийдийг хариунд үлдээх.", "Keeping a solution that the story does not allow."),
    ],
    "canDo": ("Тооцоо хийхээс өмнө тэгш хэм ба бүтцийг олж хараад, үл мэдэгдэх коэффициентийг олж, график, тэгшитгэл, өгүүлбэрийн хооронд чөлөөтэй шилжинэ.",
              "See symmetry and structure before calculating, find an unknown coefficient, and move freely between a graph, an equation and a story."),
}
WHY.update({
    "solution-signs": ("Тоонууд нь зөв, тэмдэг нь эсрэг байна. Орлуулж шалгаарай.", "The numbers are right but the signs are reversed. Check by substituting."),
    "solution-missing": ("Энэ нь шийд мөн ч өөр нэг шийд дутуу байна.", "This is a solution, but another one is missing."),
    "sign-lost": ("Тэмдгийг алдсан байна. Дахин шалгаарай.", "The sign is wrong. Check it again."),
})


# ------------------------------------------------------------- helpers
def m(t):
    return f"${t}$"


def pol(cs, x="x"):
    """Coefficients, highest power first -> 3x^2 - 5x + 7."""
    out, n = "", len(cs) - 1
    for i, c in enumerate(map(Q, cs)):
        e = n - i
        if c == 0:
            continue
        v = "" if e == 0 else x if e == 1 else f"{x}^{e}"
        t = ("" if abs(c) == 1 and e else (big(abs(c)) if c.q == 1 else rat(abs(c)))) + v
        out = f"{out} {'-' if c < 0 else '+'} {t}" if out else ("-" if c < 0 else "") + t
    return out or "0"


def sy(cs):
    n = len(cs) - 1
    return " + ".join(f"({c})*x**{n - i}" for i, c in enumerate(cs))


def at(cs, x):
    n = len(cs) - 1
    return sum(Q(c) * Q(x) ** (n - i) for i, c in enumerate(cs))


def roots(*rs):
    """Every solution, smaller first."""
    return tuple(w.join(f"$x = {rat(r)}$" for r in sorted(map(Q, rs))) for w in (" эсвэл ", " or "))


def zero(cs, *rs):
    """These are all the real solutions of the polynomial."""
    return [f"Eq(simplify(expand(({sy(cs)}).subs(x, {r}))), 0)" for r in rs] + ([f"Eq(count_roots({sy(cs)}), {len(rs)})"])


def same(a, b):
    return f"Eq(expand(({a}) - ({b})), 0)"


def o(t, tag, mn, en):
    return (t, tag, (mn, en))


def par_fig(f, x, y, points=(), **kw):
    return plane(x=x, y=y, paths=curve(f, x, y), points=list(points), **kw)


def top(a):
    return ("хамгийн их", "greatest") if a < 0 else ("хамгийн бага", "least")


def opens(a):
    return ("доошоо", "down") if a < 0 else ("дээшээ", "up")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Параболыг унших", "Reading a parabola"),
         ("Тэгш хэмийг ашиглавал тооцоо цөөрнө.", "Use the symmetry: it saves calculation."),
         ("Параболын чиглэл, орой, тэгш хэмийн тэнхлэгийг график, хүснэгт, томьёоноос унших.", "Read the direction, vertex and axis of symmetry of a parabola from a graph, a table or a formula."),
         ("Тэгш хэмийн тэнхлэгээс ижил зайтай хоёр цэгт функцийн утга тэнцүү байна.", "At two points equally far from the axis of symmetry the function has equal values."))


@A.kind("direct", 1, [((5, 0, -1), (-1, 6, 0), (-3, 0, 2), (4, -8, 1)), ((-2, 1, 0), (3, 0, 5), (-1, 0, 9), (-4, 6, 1)), ((-1, 5, 2), (-6, 0, 3), (7, 1, 0), (-2, 0, 8))])
def _(*fs):
    k = min(range(4), key=lambda i: fs[i][0])
    wr = []
    for i, f in enumerate(fs):
        if i != k:
            wr.append(o(m(i + 1), "direction", "Энэ парабол дээшээ нээгдэнэ, учир нь $x^2$-ын коэффициент эерэг.", "This parabola opens up, because the coefficient of $x^2$ is positive.") if f[0] > 0 else
                      o(m(i + 1), "width", f"Доошоо нээгдэх нь зөв. Гэхдээ $x^2$-ын коэффициентийн абсолют утга ${-fs[k][0]}$ байх парабол үүнээс нарийн.", f"It does open down. But the parabola whose coefficient of $x^2$ has absolute value ${-fs[k][0]}$ is narrower."))
    T = lambda a, b: table([a, b], [[m(i + 1), m(f"y = {pol(f)}")] for i, f in enumerate(fs)])
    return P(f"Дөрвөн функцийн график бүгд парабол.{T('Дугаар', 'Функц')}Доошоо нээгдэх параболуудаас хамгийн нарийнынх нь дугаарыг бичээрэй.", f"The graphs of these four functions are parabolas.{T('Number', 'Function')}Among those that open down, one is the narrowest. Write its number.",
             m(k + 1), wr,
             (f"$x^2$-ын коэффициент сөрөг бол парабол доошоо нээгдэнэ. Сөрөг коэффициентүүдээс абсолют утга нь хамгийн их нь ${fs[k][0]}$, дугаар нь ${k+1}$.", f"The parabola opens down when the coefficient of $x^2$ is negative. Of the negative ones, ${fs[k][0]}$ has the greatest absolute value. That is number ${k+1}$."),
             ("Зөвхөн $x^2$-ын коэффициентүүдийг хараарай.", "Look only at the coefficients of $x^2$."), [f"Eq(Min({', '.join(str(f[0]) for f in fs)}), {fs[k][0]})", f"{fs[k][0]} < 0"])


@A.kind("direct", 1, [(-2, 8, 5), (-7, 1, -4), (-4, 9, 6)])
def _(p, q, y):
    h = Q(p + q, 2)
    return P(f"Парабол ${pt(p, y)}$ ба ${pt(q, y)}$ цэгийг дайрна. Тэгш хэмийн тэнхлэг нь босоо. Тэнхлэгийн тэгшитгэлийг бичээрэй.", f"A parabola passes through ${pt(p, y)}$ and ${pt(q, y)}$. Its axis of symmetry is vertical. Write the equation of the axis.",
             m(f"x = {rat(h)}"), [o(m(f"x = {rat(Q(q - p, 2))}"), "half-distance", "Энэ нь хоёр цэгийн хоорондох зайн хагас. Дундаж цэг нь хоёр координатын нийлбэрийн хагас байна.", "That is half the distance between the points. The middle is half the sum of the two coordinates."),
                                  o(m(f"x = {p + q}"), "not-halved", "Хоёр координатыг нэмсэн ч хоёрт хуваагаагүй байна.", "The coordinates were added but not divided by two."),
                                  o(m(f"y = {y}"), "wrong-axis", "Энэ бол хоёр цэгийг дайрсан хэвтээ шулуун. Тэгш хэмийн тэнхлэг босоо байна.", "That is the horizontal line through the two points. The axis of symmetry is vertical.")],
             (f"Хоёр цэг ижил өндөрт байгаа тул тэнхлэг яг дундуур нь өнгөрнө: $x = {F(f'{p} + {q}', 2)} = {rat(h)}$.", f"The two points are at the same height, so the axis passes halfway between them: $x = {F(f'{p} + {q}', 2)} = {rat(h)}$."),
             ("Хоёр цэгийн $y$ координатыг жишээрэй.", "Compare the $y$-coordinates of the two points."), [f"Eq(Rational({h.p},{h.q}) - ({p}), {q} - Rational({h.p},{h.q}))"])


@A.kind("find-the-mistake", 2, [((1, -4, 1), 4, -7, "16"), ((1, 2, -3), -3, -18, "9"), ((-1, 2, 5), -1, 4, "1")])
def _(cs, x0, bad, sq):
    h = int(-Q(cs[1], 2 * cs[0]))
    xs = range(h - 2, h + 3)
    v, mir = at(cs, x0), 2 * h - x0
    T = table([m("x"), *[m(x) for x in xs]], [[m("y"), *[m(bad if x == x0 else at(cs, x)) for x in xs]]])
    return P(f"$y = {pol(cs)}$ функцийн утгын хүснэгтэд нэг $y$ буруу бичигджээ.{T}Тэр $y$-ийн зөв утгыг олоорой.", f"In this table of values of $y = {pol(cs)}$ one value of $y$ is wrong.{T}What should that $y$ be?",
             m(v), [o(m(bad), "same-mistake", "Энэ бол хүснэгтэд байгаа буруу утга. Тэгш хэмтэй цэгийнх нь утгатай жишээрэй.", "That is the wrong value from the table. Compare it with the value at the mirror point."),
                    o(m(at(cs, h)), "other-column", "Энэ нь оройн $y$ координат. Тэр нь хүснэгтэд зөв байгаа.", "That is the $y$-coordinate of the vertex, which is right in the table."),
                    o(m(at(cs, h + 1)), "other-column", "Энэ нь тэнхлэгийн хажуугийн цэгүүд дэх утга. Тэдгээр нь хоорондоо тэнцүү тул зөв.", "That is the value next to the axis. Those two values agree, so they are right.")],
             (f"Тэгш хэмийн тэнхлэг $x = {h}$. $x = {mir}$ ба $x = {x0}$ үед $y$ тэнцүү байх ёстой. $x = {x0}$ үед $y = {v}$.", f"The axis of symmetry is $x = {h}$. The values at $x = {mir}$ and $x = {x0}$ must be equal. At $x = {x0}$, $y = {v}$."),
             ("Тэнхлэгийн хоёр талд ижил зайтай баганууд тэнцүү байна уу?", "Do the columns equally far from the axis agree?"), [f"Eq(({sy(cs)}).subs(x, {x0}), {v})", f"Eq(({sy(cs)}).subs(x, {mir}), {v})"] + [f"Ne(({sy(cs)}).subs(x, {x0}), {bad})"])


@A.kind("figure", 2, [(1, 1, -4, 1), (1, -1, -4, 1), (-1, 3, 4, -1)])
def _(a, h, k, side):
    q, l = h + 2 * side, h - 2 * side
    f = lambda x: a * (x - h) ** 2 + k if (x - h) * side >= -1e-9 else None
    S = (("баруун", "зүүн"), ("right", "left")) if side > 0 else (("зүүн", "баруун"), ("left", "right"))
    x, y = (-5, 6), (-5, 5)
    rng = (h, 6) if side > 0 else (-5, h)
    return P(f"Параболын тэгш хэмийн тэнхлэгээс {S[0][0]} талын хагасыг л зуржээ. Орой нь $V$. Нөгөө хагас нь $x$ тэнхлэгийг ямар цэгт огтлох вэ? Координатыг нь бичээрэй.", f"Only the half of a parabola to the {S[1][0]} of its axis of symmetry is drawn. Its vertex is $V$. At what point does the other half cross the $x$-axis? Give its coordinates.",
             m(pt(l, 0)), [o(m(pt(-q, 0)), "wrong-mirror", "Өгсөн цэгийг $y$ тэнхлэгээр тусгасан байна. Тусгах шулуун нь оройг дайрсан тэнхлэг.", "The point was reflected in the $y$-axis. The mirror is the axis through the vertex."),
                           o(m(pt(h, 0)), "axis-not-crossing", "Энэ цэг тэгш хэмийн тэнхлэг дээр байна. Парабол энд $x$ тэнхлэгийг огтлохгүй.", "This point is on the axis of symmetry. The parabola does not cross the $x$-axis there."),
                           o(m(pt(0, l)), "coordinates-swapped", "Координатуудын байр солигджээ. $x$ тэнхлэг дээр $y = 0$ байдаг.", "The coordinates are swapped. On the $x$-axis $y = 0$."),
                           o(m(pt(q, 0)), "given-point", "Энэ бол зурагт байгаа огтлолцох цэг.", "That is the crossing already shown in the figure.")],
             (f"Тэнхлэг нь $x = {h}$. Зурсан хагас $x = {q}$ цэгт, өөрөөр хэлбэл тэнхлэгээс $2$ нэгж зайд огтолж байна. Нөгөө талд мөн $2$ нэгж зайд: ${pt(l, 0)}$.", f"The axis is $x = {h}$. The drawn half crosses at $x = {q}$, which is $2$ units from the axis. On the other side it is also $2$ units away: ${pt(l, 0)}$."),
             ("Оройгоос дайрсан босоо шулуунаар тусгаарай.", "Reflect in the vertical line through the vertex."), [f"Eq({a}*({z} - ({h}))**2 + ({k}), 0)" for z in (l, q)],
             fig=plane(x=x, y=y, paths=curve(f, rng, y), points=[(h, k, "V")]))


@A.kind("figure", 2, [(1, 2, -3), (-1, 2, 3), (1, -2, -1)])
def _(a, h, k):
    b = -2 * a * h
    r, w = ("<", ">") if b < 0 else (">", "<")
    f = lambda x: a * (x - h) ** 2 + k
    sd = ("баруун", "right") if h > 0 else ("зүүн", "left")
    y = (-4, 6) if a > 0 else (-6, 4)
    return P("$y = ax^2 + bx + c$ функцийн график өгөгдсөн. $b$-г $0$-тэй жишиж, хариуг $<$, $>$ эсвэл $=$ тэмдгээр бичээрэй.", "The graph of $y = ax^2 + bx + c$ is shown. Compare $b$ with $0$. Write the answer with $<$, $>$ or $=$.",
             m(f"b {r} 0"), [o(m(f"b {w} 0"), "sign-lost", "$-\\frac{b}{2a}$ томьёоны хасах тэмдэг ба $a$-ийн тэмдгийг хоёуланг нь тооцоорой.", "Take into account both the minus in $-\\frac{b}{2a}$ and the sign of $a$."),
                             o(m("b = 0"), "axis-at-zero", "$b = 0$ бол орой $y$ тэнхлэг дээр байх байсан.", "If $b = 0$, the vertex would lie on the $y$-axis."),
                             o(("Тодорхойлох боломжгүй", "It cannot be determined"), "wrong-idea", "Нээгдэх чиглэл ба оройн байрлалаар $b$-ийн тэмдэг тодорхойлогдоно.", "The direction and the position of the vertex fix the sign of $b$.")],
             (f"Парабол {opens(a)[0]} нээгдсэн тул $a {'>' if a > 0 else '<'} 0$. Орой $y$ тэнхлэгийн {sd[0]} талд байгаа тул $-\\frac{{b}}{{2a}} {'>' if h > 0 else '<'} 0$. Эндээс $b {r} 0$.", f"The parabola opens {opens(a)[1]}, so $a {'>' if a > 0 else '<'} 0$. The vertex is to the {sd[1]} of the $y$-axis, so $-\\frac{{b}}{{2a}} {'>' if h > 0 else '<'} 0$. Hence $b {r} 0$."),
             ("$a$-ийн тэмдэг ямар вэ? $-\\frac{b}{2a}$-ийн тэмдэг ямар вэ?", "What is the sign of $a$? What is the sign of $-\\frac{b}{2a}$?"), [f"Eq(expand({a}*(x - ({h}))**2 + ({k})).coeff(x, 1), {b})", f"{b} {r} 0"], fig=par_fig(f, (-6, 6), y))


@A.kind("direct", 2, [((1, -6, 1), 0), ((-1, -4, 2), 0), ((1, 10, 4), 1)])
def _(cs, up):
    a, b, c = cs
    h = Q(-b, 2 * a)
    less = (a > 0) != bool(up)  # decreasing to the left of the axis when a > 0
    r, w = ("<", ">") if less else (">", "<")
    nm = ("өсөх", "increasing", "өсөж", "increases") if up else ("буурах", "decreasing", "буурч", "decreases")
    other = ("буурна", "decreases") if up else ("өснө", "increases")
    return P(f"$y = {pol(cs)}$ функц $x$-ийн ямар утгуудад {nm[0]} вэ? Хариуг $<$ эсвэл $>$ тэмдэгтэй тэнцэтгэл бишээр бичээрэй.", f"For what values of $x$ is the function $y = {pol(cs)}$ {nm[1]}? Write an inequality with $<$ or $>$.",
             m(f"x {r} {h}"), [o(m(f"x {w} {h}"), "wrong-side", f"Тэнхлэгийн энэ талд функц {other[0]}.", f"On this side of the axis the function {other[1]}."),
                               o(m(f"x {r} {-h}"), "sign-lost", "Оройн томьёонд хасах тэмдэг байгааг анхаараарай: $x = -\\frac{b}{2a}$.", "The vertex formula has a minus: $x = -\\frac{b}{2a}$."),
                               o(m(f"x {r} {2 * h}"), "not-halved", "$-b$-г $a$-д биш, $2a$-д хуваана.", "Divide $-b$ by $2a$, not by $a$.")],
             (f"Орой нь $x = -\\frac{{b}}{{2a}} = {h}$ дээр, парабол {opens(a)[0]} нээгдэнэ. Иймд $x {r} {h}$ үед функц {nm[2]} байна.", f"The vertex is at $x = -\\frac{{b}}{{2a}} = {h}$ and the parabola opens {opens(a)[1]}. So the function {nm[3]} for $x {r} {h}$."),
             ("Орой дээр өсөх, буурах нь солигдоно.", "The function turns at the vertex."), [f"Eq(solve(diff({sy(cs)}, x), x)[0], {h})", f"({sy(cs)}).subs(x, {h + (-2 if less else 1)}) {'<' if up else '>'} ({sy(cs)}).subs(x, {h + (-1 if less else 2)})"])


@A.kind("compare", 3, [(3, 1, (1, 4, 8)), (2, -1, (0, 3, 7)), (-1, 1, (-5, 0, 1))])
def _(h, a, xs):
    order = sorted(xs, key=lambda x: a * abs(x - h))
    ch = lambda t: m(" < ".join(f"f({x})" for x in t))
    assert order != list(xs)
    d = {x: abs(x - h) for x in xs}
    oth = [p for p in permutations(xs) if list(p) not in (order, list(xs), order[::-1])]
    s = "a > 0" if a > 0 else "a < 0"
    near = ("Тэнхлэгт ойр байх тусам утга бага", "The nearer to the axis, the smaller the value") if a > 0 else ("Тэнхлэгт ойр байх тусам утга их", "The nearer to the axis, the greater the value")
    return P(f"$f(x) = ax^2 + bx + c$, ${s}$ бөгөөд графикийн тэгш хэмийн тэнхлэг нь $x = {h}$. $f({xs[0]})$, $f({xs[1]})$, $f({xs[2]})$ утгыг багаас нь их рүү $<$ тэмдгээр холбож бичээрэй.", f"For $f(x) = ax^2 + bx + c$, ${s}$ and the axis of symmetry of the graph is $x = {h}$. Write $f({xs[0]})$, $f({xs[1]})$, $f({xs[2]})$ from least to greatest, joined by $<$ signs.",
             ch(order), [o(ch(xs), "order-of-x", "$x$-ийн дарааллаар бичжээ. Функц тэнхлэгийн нэг талд өсөж, нөгөө талд буурна.", "This is the order of the $x$ values. The function rises on one side of the axis and falls on the other."),
                         o(ch(order[::-1]), "direction", "Дараалал эсрэгээрээ байна. $a$-ийн тэмдгийг хараарай.", "The order is reversed. Look at the sign of $a$."),
                         *[o(ch(p), "distance", "Тоо бүрээс тэнхлэг хүртэлх зайг дахин олоорой.", "Find the distance from each number to the axis again.") for p in oth]],
             (f"$x = {xs[0]}$, $x = {xs[1]}$, $x = {xs[2]}$ цэгээс тэнхлэг хүртэлх зай ${d[xs[0]]}$, ${d[xs[1]]}$, ${d[xs[2]]}$. ${s}$ тул {near[0][0].lower() + near[0][1:]}.", f"The distances of $x = {xs[0]}$, $x = {xs[1]}$, $x = {xs[2]}$ from the axis are ${d[xs[0]]}$, ${d[xs[1]]}$, ${d[xs[2]]}$. Since ${s}$: {near[1][0].lower() + near[1][1:]}."),
             ("$a$, $b$, $c$ хэрэггүй. Тэнхлэг хүртэлх зайг жишээрэй.", "You do not need $a$, $b$ or $c$. Compare the distances to the axis."), [f"{a}*({order[i]} - ({h}))**2 < {a}*({order[i+1]} - ({h}))**2" for i in (0, 1)])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Оройг олох", "Finding the vertex"),
         ("Орой бол цэг тул хоёр координатыг нь бичнэ.", "A vertex is a point: give both coordinates."),
         ("Оройг томьёо, тэгш хэм, үржигдэхүүн хэлбэрээс олж, үл мэдэгдэх коэффициентийг тодорхойлох.", "Find a vertex from the formula, from symmetry or from factored form, and find an unknown coefficient."),
         ("Эхлээд $x = -\\frac{b}{2a}$, дараа нь түүнийг орлуулж $y$-ийг бодно.", "First $x = -\\frac{b}{2a}$, then substitute it to find $y$."))


@B.kind("find-the-mistake", 1, [(2, 12, -1, ("Туул", "Tuul")), (1, -8, 10, ("Мөнхөө", "Munkhuu")), (-1, -6, 2, ("Сувд", "Suvd"))])
def _(a, b, c, nm):
    cs = (a, b, c)
    w = b // (2 * a)
    h = -w
    return P(f"$y = {pol(cs)}$ параболын оройг олохдоо {nm[0]} $x = {F(b, f'2 \\cdot {par(a)}')} = {w}$ гэж бодож эхэлжээ. Алдааг засаад оройг олоорой.", f"To find the vertex of $y = {pol(cs)}$, {nm[1]} began with $x = {F(b, f'2 \\cdot {par(a)}')} = {w}$. Correct the mistake and find the vertex.",
             m(pt(h, at(cs, h))), [o(m(pt(w, at(cs, w))), "sign-lost", "Томьёоны хасах тэмдэг дутуу хэвээр байна: $x = -\\frac{b}{2a}$.", "The minus of the formula is still missing: $x = -\\frac{b}{2a}$."),
                                   o(m(pt(h, at(cs, w))), "old-value", f"$x$-ийг зассан ч $y$-ийг хуучин $x = {w}$ утгаар бодсон байна.", f"$x$ was corrected, but $y$ was still found from the old $x = {w}$."),
                                   o(m(pt(h, c)), "y-intercept", f"${c}$ нь $x = 0$ үеийн утга. Оройн $y$-ийг $x = {h}$ орлуулж олно.", f"${c}$ is the value at $x = 0$. For the vertex substitute $x = {h}$.")],
             (f"$x = -\\frac{{b}}{{2a}} = {h}$. $x = {h}$ үед $y = {at(cs, h)}$. Орой нь ${pt(h, at(cs, h))}$.", f"$x = -\\frac{{b}}{{2a}} = {h}$. At $x = {h}$, $y = {at(cs, h)}$. The vertex is ${pt(h, at(cs, h))}$."),
             ("Оройн томьёог бичээд, хийсэн тооцоотой нь жишээрэй.", "Write the vertex formula and compare it with the calculation."), [f"Eq(solve(diff({sy(cs)}, x), x)[0], {h})", f"Eq(({sy(cs)}).subs(x, {h}), {at(cs, h)})"])


@B.kind("reverse", 2, [(2, (1, -6, 1), 5), (3, (-1, -2, 4), -1), (-2, (1, -5, 3), 7)])
def _(a, g, c):
    h = Q(-g[1], 2 * g[0])
    b = -2 * a * h
    e = f"{pol((a, 0, 0))} + bx {sg(c)}"
    return P(f"$y = {pol(g)}$ ба $y = {e}$ параболууд нэг тэгш хэмийн тэнхлэгтэй. $b$-г олоорой.", f"The parabolas $y = {pol(g)}$ and $y = {e}$ have the same axis of symmetry. Find $b$.",
             m(b), [o(m(g[1]), "copied", "$x$-ийн коэффициентүүд нь биш, $-\\frac{b}{2a}$ утга нь тэнцүү байх ёстой.", "It is $-\\frac{b}{2a}$ that must be equal, not the coefficients of $x$."),
                    o(m(-b), "sign-lost", "$-\\frac{b}{2a}$ томьёоны хасах тэмдгийг дахин шалгаарай.", "Check the minus in $-\\frac{b}{2a}$ again."),
                    o(m(rat(h)), "axis-value", "Энэ нь тэнхлэгийн $x$. Түүнээс $b$-г олох үлджээ.", "That is the $x$ of the axis. You still have to find $b$ from it.")],
             (f"Эхний параболын тэнхлэг $x = {rat(h)}$. Хоёр дахь нь ${F('-b', 2 * a) if a > 0 else F('b', -2 * a)} = {rat(h)}$ тул $b = {b}$.", f"The axis of the first parabola is $x = {rat(h)}$. For the second ${F('-b', 2 * a) if a > 0 else F('b', -2 * a)} = {rat(h)}$, so $b = {b}$."),
             ("Эхлээд бүх коэффициент нь мэдэгдэж байгаа параболын тэнхлэгийг олоорой.", "First find the axis of the parabola whose coefficients are all known."), [f"Eq(solve(diff({sy(g)}, x), x)[0], solve(diff({sy((a, b, c))}, x), x)[0])"])


@B.kind("figure", 2, [(-1, 5), (-4, 2), (-3, 5)])
def _(p, q):
    h, k = (p + q) // 2, -((q - p) // 2) ** 2
    f = lambda x: (x - p) * (x - q)
    return P("$y = x^2 + bx + c$ функцийн графикийн орой зургийн доод захаас гарчээ. Оройг олоорой.", "The vertex of the graph of $y = x^2 + bx + c$ is below the edge of the picture. Find the vertex.",
             m(pt(h, k)), [o(m(pt(h, p * q)), "y-intercept", f"${p*q}$ нь $x = 0$ үеийн $y$. Оройд $x = {h}$ байна.", f"${p*q}$ is $y$ at $x = 0$. At the vertex $x = {h}$."),
                           o(m(pt(h, -k)), "sign-lost", "Орой $x$ тэнхлэгийн доор байгаа тул $y$ сөрөг.", "The vertex is below the $x$-axis, so $y$ is negative."),
                           o(m(pt(Q(q - p, 2), k)), "half-distance", "$x$ координатыг огтлолцох цэгүүдийн зайн хагасаар авчээ. Тэдгээрийн дунд цэгийг олоорой.", "Half the distance between the crossings was used as $x$. Find the point halfway between them.")],
             (f"График $x$ тэнхлэгийг $x = {p}$ ба $x = {q}$ цэгт огтолно, $x^2$-ын коэффициент $1$. Иймд $y = ({lin(1, -p)})({lin(1, -q)})$. Дунд нь $x = {h}$, $y = {par(h - p)} \\cdot {par(h - q)} = {k}$.", f"The graph crosses the $x$-axis at $x = {p}$ and $x = {q}$, and the coefficient of $x^2$ is $1$. So $y = ({lin(1, -p)})({lin(1, -q)})$. Halfway, $x = {h}$ and $y = {par(h - p)} \\cdot {par(h - q)} = {k}$."),
             ("$x$ тэнхлэгтэй огтлолцох цэгүүдээс нь функцийг үржигдэхүүн хэлбэрээр бичээрэй.", "Use the crossings with the $x$-axis to write the function in factored form."), [f"Eq((x - ({p})).subs(x, {h})*(x - ({q})).subs(x, {h}), {k})", same(f"(x - ({p}))*(x - ({q}))", f"(x - ({h}))**2 + ({k})")],
             fig=par_fig(f, (-6, 7), (-4, 7), [(p, 0), (q, 0)]))


@B.kind("reverse", 2, [(-1, 8, 10), (1, -6, 4), (-2, 4, 7)])
def _(a, b, M):
    h = -b // (2 * a)
    e = a * h * h + b * h
    c = M - e
    s = f"{pol((a, b, 0))} + c"
    return P(f"$y = {s}$ функцийн {top(a)[0]} утга ${M}$. $c$-г олоорой.", f"The {top(a)[1]} value of the function $y = {s}$ is ${M}$. Find $c$.",
             m(c), [o(m(M), "value-at-zero", f"$c$ нь $x = 0$ үеийн утга. ${M}$ гэсэн утга орой дээр гарна.", f"$c$ is the value at $x = 0$. The value ${M}$ is reached at the vertex."),
                    o(m(M + e), "not-moved", f"{W(e, 'acc')} нөгөө тал руу шилжүүлэхэд тэмдэг нь солигдоно.", f"When ${e}$ moves to the other side, its sign changes."),
                    o(m(-c), "sign-lost", "Тооны хэмжээ зөв, тэмдэг нь эсрэг байна.", "The size is right but the sign is reversed.")],
             (f"Орой нь $x = {h}$. Тэнд $y = {e} + c$. ${e} + c = {M}$ тул $c = {c}$.", f"The vertex is at $x = {h}$. There $y = {e} + c$. From ${e} + c = {M}$ we get $c = {c}$."),
             ("Оройн $x$-ийг олоод, $y$-ийг $c$-ээр илэрхийлээрэй.", "Find the $x$ of the vertex, then write $y$ there in terms of $c$."), [same(sy((a, b, c)), f"{a}*(x - ({h}))**2 + {M}")])


@B.kind("direct", 2, [(1, 6, 11), (1, -8, 3), (2, 4, 5)])
def _(a, r, c):
    h = r // 2
    e = f"{'' if a == 1 else a}x({lin(1, -r)}) + {c}"
    f = lambda x: a * x * (x - r) + c
    return P(f"$y = {e}$ параболын оройг хаалт нээхгүйгээр олоорой.", f"Find the vertex of the parabola $y = {e}$ without expanding.",
             m(pt(h, f(h))), [o(m(pt(r, c)), "equal-point", f"$x = {r}$ үед $y = {c}$ гарна. Гэхдээ $x = 0$ үед ч мөн ${c}$ гарах тул энэ орой биш.", f"At $x = {r}$, $y = {c}$. But $y$ is ${c}$ at $x = 0$ too, so this is not the vertex."),
                              o(m(pt(h, c)), "product-ignored", f"$x = {h}$ үед үржвэр хэсэг нь тэг биш.", f"At $x = {h}$ the product is not zero."),
                              o(m(pt(-h, f(h))), "sign-lost", f"$x({lin(1, -r)}) = 0$ байх тоонууд нь $0$ ба ${r}$. Дунд цэгийнх нь тэмдгийг шалгаарай.", f"$x({lin(1, -r)}) = 0$ at $0$ and ${r}$. Check the sign of the number halfway.")],
             (f"$x = 0$ ба $x = {r}$ үед $y = {c}$ буюу ижил өндөртэй. Тэнхлэг дунд нь: $x = {h}$. $y = {a * h if a * h > 0 else par(a * h)} \\cdot {par(h - r)} + {c} = {f(h)}$.", f"At $x = 0$ and $x = {r}$ the height is the same, $y = {c}$. The axis is halfway: $x = {h}$. $y = {a * h if a * h > 0 else par(a * h)} \\cdot {par(h - r)} + {c} = {f(h)}$."),
             (f"Үржвэр ямар хоёр $x$-д тэг болох вэ? Тэнд $y = {c}$.", f"For what two values of $x$ is the product zero? There $y = {c}$."), [same(f"{a}*x*(x - ({r})) + {c}", f"{a}*(x - ({h}))**2 + ({f(h)})")])


@B.kind("modelling", 3, [(1, 5), (1, 3), (2, 3)])
def _(p, q):
    T = p + q
    return P(f"Газраас дээш шидсэн бөмбөгийн өндөр хугацаанаас хамаарсан квадрат функц байв. Бөмбөг шидсэнээс хойш ${p}$ секунд ба ${q}$ секундийн дараа ижил өндөрт байсан. Шидсэнээс хойш хэдэн секундийн дараа газардсан бэ?", f"A ball was thrown up from the ground, and its height was a quadratic function of time. It was at the same height ${p}$ s and ${q}$ s after the throw. How many seconds after the throw did it land?",
             m(T), [o(m(rat(Q(T, 2))), "highest-moment", "Энэ бол хамгийн өндөрт байсан хугацаа.", "That is when the ball was highest."),
                    o(m(q), "still-in-air", f"${q}$ секундийн дараа бөмбөг ${p}$ секундийнхтэй ижил өндөрт буюу агаарт байсан.", f"At ${q}$ s the ball was as high as at ${p}$ s, so it was still in the air."),
                    o(m(q - p), "difference", "Энэ нь хоёр агшны хоорондох хугацаа.", "That is the time between the two moments."),
                    o(m(q + 2 * p), "counted-twice", f"Шидсэнээс хойших ${q}$ секундэд эхний ${p}$ секунд аль хэдийн орсон. Түүнийг дахин нэмжээ.", f"The ${q}$ s since the throw already include the first ${p}$ s. It was added a second time.")],
             (f"Тэгш хэмийн тэнхлэг $t = {F(f'{p} + {q}', 2)} = {rat(Q(T, 2))}$. Өндөр $t = 0$ үед $0$ тул тэнхлэгийн нөгөө талд $t = {T}$ үед дахин $0$ болно.", f"The axis of symmetry is $t = {F(f'{p} + {q}', 2)} = {rat(Q(T, 2))}$. The height is $0$ at $t = 0$, so it is $0$ again on the other side, at $t = {T}$."),
             ("Шидсэн агшин ба газардсан агшин тэгш хэмтэй.", "The throw and the landing are mirror images in time."), [f"Eq(5*{p}*({T} - {p}), 5*{q}*({T} - {q}))"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Задлах ба язгуур гаргах", "Factoring and square roots"),
         ("Үржигдэхүүн бүрийг тэгтэй тэнцүүлэхийн өмнө баруун тал тэг эсэхийг шалгана.", "Before setting each factor equal to zero, check that the right side is zero."),
         ("Квадрат тэгшитгэлийг үржигдэхүүн болгон задлах ба квадрат язгуур гаргах аргаар бодох.", "Solve quadratic equations by factoring and by taking square roots."),
         ("Үржвэр тэг бол үржигдэхүүний ядаж нэг нь тэг. Квадратыг тайлахад хоёр тохиолдол гарна.", "A product is zero when at least one factor is zero. Undoing a square gives two cases."))


@C.kind("direct", 1, [(2, -5, 3, 1), (4, 3, 1, -6), (5, -2, 2, 7)])
def _(a, b, c, d):
    r, s = Q(-b, a), Q(-d, c)
    return P(f"$({lin(a, b)})({lin(c, d)}) = 0$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of $({lin(a, b)})({lin(c, d)}) = 0$.",
             roots(r, s), [(roots(-r, -s), "solution-signs"),
                           o(roots(-b, -d), "leading-ignored", "$x$-ийн өмнөх коэффициентэд хуваагаагүй байна.", "The coefficient of $x$ was not divided out."),
                           (roots(r), "solution-missing"), (roots(s), "solution-missing")],
             (f"${lin(a, b)} = 0$ бол $x = {rat(r)}$. ${lin(c, d)} = 0$ бол $x = {rat(s)}$.", f"${lin(a, b)} = 0$ gives $x = {rat(r)}$. ${lin(c, d)} = 0$ gives $x = {rat(s)}$."),
             ("Үржигдэхүүн бүрийг тэгтэй тэнцүүлээрэй.", "Set each factor equal to zero."), zero([a * c, a * d + b * c, b * d], r, s))


@C.kind("modelling", 2, [(6, 5), (-8, 2), (10, -7)])
def _(c, k):
    D = k * k - 4 * c
    s = int(D ** 0.5)
    r, q = (k - s) // 2, (k + s) // 2
    mn = f"квадрат зэрэгт дэвшүүлээд {W(abs(c), 'acc')} {'нэмдэг' if c > 0 else 'хасдаг'}"
    en = f"squares a number and then {'adds' if c > 0 else 'subtracts'} ${abs(c)}$"
    return P(f"Нэг машин оруулсан тоог {mn}. Өөр нэг машин оруулсан тоог {W(k, 'ins')} үржүүлдэг. Аль ч машинд оруулахад ижил үр дүн гарах бүх тоог олоорой.", f"One machine {en}. Another machine multiplies a number by ${k}$. Find all the numbers that give the same result in both machines.",
             tuple(w.join(m(z) for z in (r, q)) for w in (" ба ", " and ")), [
                 o(tuple(w.join(m(z) for z in (-q, -r)) for w in (" ба ", " and ")), "solution-signs", "Тэмдэг нь эсрэг байна. Хоёр машинаар оруулж шалгаарай.", "The signs are reversed. Put the numbers through both machines."),
                 o(m(r), "solution-missing", "Энэ тоо тохирно. Гэхдээ өөр нэг тоо бий.", "This number works, but there is another one."), o(m(q), "solution-missing", "Энэ тоо тохирно. Гэхдээ өөр нэг тоо бий.", "This number works, but there is another one.")],
             (f"$x^2 {sg(c)} = {lin(k, 0)}$, ${pol([1, -k, c])} = 0$, $({lin(1, -r)})({lin(1, -q)}) = 0$. Тоонууд нь ${r}$ ба ${q}$.", f"$x^2 {sg(c)} = {lin(k, 0)}$, ${pol([1, -k, c])} = 0$, $({lin(1, -r)})({lin(1, -q)}) = 0$. The numbers are ${r}$ and ${q}$."),
             ("Оруулах тоог $x$ гээд хоёр машины үр дүнг тэнцүүлээрэй.", "Call the number $x$ and set the two results equal."), [f"Eq({par(z)}**2 + ({c}), ({k})*{par(z)})" for z in (r, q)] + zero([1, -k, c], r, q))


@C.kind("figure", 2, [(3, 2, 43), (5, 3, 49), (4, 3, 69)])
def _(a, b, S):
    x = int((S + a * b) ** 0.5)
    assert x * x == S + a * b and x > max(a, b)
    pts = {"A": (0, 0), "B": (x, 0), "C": (x, x - b), "D": (x - a, x - b), "E": (x - a, x), "G": (0, x), "H": (x, x)}
    fig = geo_fig(pts, [polygon("A", "B", "C", "D", "E", "G", fill=True), seg("A", "B", "x"), seg("G", "A", "x"), seg("E", "H", str(a), dashed=True), seg("H", "C", str(b), dashed=True)], height=180)
    return P(f"$x$ талтай квадрат цаасны нэг булангаас тэгш өнцөгт хайчилж авчээ. Зурагт хэмжээсийг сантиметрээр тэмдэглэсэн. Үлдсэн хэсгийн талбай ${S}$ см². $x$-ийг олоорой.", f"A rectangle was cut from one corner of a square sheet of side $x$. The figure shows the measures in centimetres. The area that is left is ${S}$ cm². Find $x$.",
             m(x), [o(m(x * x), "not-rooted", "Энэ нь бүтэн квадратын талбай буюу $x^2$. Квадрат язгуур гаргах үлджээ.", "That is the area of the whole square, $x^2$. The square root is still to be taken."),
                    o(m(f"\\pm {x}"), "does-not-fit", "Тал сөрөг байж болохгүй. Зөвхөн эерэг утга тохирно.", "A side cannot be negative. Only the positive value fits."),
                    o(m(rat(Q(x * x, 2))), "halved", "Квадрат язгуур гаргахын оронд хоёрт хуваажээ.", "Divided by two instead of taking the square root.")],
             (f"$x^2 - {a} \\cdot {b} = {S}$, $x^2 = {x*x}$. Тал эерэг тул $x = {x}$.", f"$x^2 - {a} \\cdot {b} = {S}$, $x^2 = {x*x}$. A side is positive, so $x = {x}$."),
             ("Бүтэн квадратын талбайгаас хайчилсан хэсгийг хасаарай.", "Subtract the part that was cut from the area of the whole square."), [f"Eq({x}**2 - {a}*{b}, {S})"], fig=fig)


@C.kind("find-the-mistake", 2, [(2, 5, ("Билгүүн", "Bilguun")), (1, 3, ("Наран", "Naran")), (3, 2, ("Төгөлдөр", "Tuguldur"))])
def _(p, q, nm):
    k = p + q + 1
    ok, bad, r = k - p, k + q, -p - 1
    e = f"({lin(1, p)})({lin(1, -q)}) = {k}"
    return P(f"{nm[0]} ${e}$ тэгшитгэлийг ${lin(1, p)} = {k}$ ба ${lin(1, -q)} = {k}$ гэж салгаад $x = {ok}$, $x = {bad}$ гэж олжээ. Арга нь буруу ч $x = {ok}$ нь санамсаргүй зөв таарсан байна. Тэгшитгэлийн нөгөө зөв шийдийг олоорой.", f"{nm[1]} split ${e}$ into ${lin(1, p)} = {k}$ and ${lin(1, -q)} = {k}$ and found $x = {ok}$ and $x = {bad}$. The method is wrong, but $x = {ok}$ is right by luck. Find the other correct solution.",
             m(f"x = {r}"), [o(m(f"x = {bad}"), "split-not-zero", f"$x = {bad}$ үед үржвэр ${(bad + p) * (bad - q)}$ гарна.", f"At $x = {bad}$ the product is ${(bad + p) * (bad - q)}$."),
                             o(m(f"x = {q}"), "zero-factor", f"$x = {q}$ үед үржвэр $0$ болно, ${k}$ биш.", f"At $x = {q}$ the product is $0$, not ${k}$."),
                             o(m(f"x = {-p}"), "zero-factor", f"$x = {-p}$ үед үржвэр $0$ болно, ${k}$ биш.", f"At $x = {-p}$ the product is $0$, not ${k}$.")],
             (f"Хаалтыг нээгээд бүгдийг нэг талд гаргавал ${pol([1, p - q, -p * q - k])} = 0$, $({lin(1, -ok)})({lin(1, -r)}) = 0$. Нөгөө шийд нь $x = {r}$.", f"Expand and move everything to one side: ${pol([1, p - q, -p * q - k])} = 0$, $({lin(1, -ok)})({lin(1, -r)}) = 0$. The other solution is $x = {r}$."),
             ("Эхлээд баруун талыг тэг болгоорой.", "First make the right side zero."), zero([1, p - q, -p * q - k], ok, r))


@C.kind("reverse", 2, [(2, -1, 3), (3, -4, -2), (-1, -2, 4)])
def _(a, r, s):
    b, c = -a * (r + s), a * r * s
    v = lambda x, y: m(f"b = {x},\\ c = {y}")
    e = f"{pol([a, 0, 0])} + bx + c"
    k = "" if a == 1 else "-" if a == -1 else a
    return P(f"${e} = 0$ тэгшитгэлийн шийдүүд ${r}$ ба ${s}$. $b$ ба $c$-г олоорой.", f"The solutions of ${e} = 0$ are ${r}$ and ${s}$. Find $b$ and $c$.",
             v(b, c), [o(v(b // a, c // a), "leading-ignored", f"$x^2$-ын коэффициент ${a}$ гэдгийг тооцоогүй байна.", f"The coefficient of $x^2$ is ${a}$, which was left out."),
                       o(v(-b, c), "sign-lost", "Шийд нь $r$ бол үржигдэхүүн нь $x - r$ байна.", "If $r$ is a solution, the factor is $x - r$."),
                       o(v(b, c // a), "one-term-only", f"Бүх гишүүнийг ${a}$ гэсэн коэффициентээр үржүүлээгүй байна.", f"Not every term was multiplied by ${a}$.")],
             (f"Зүүн тал нь ${k}({lin(1, -r)})({lin(1, -s)}) = {pol([a, b, c])}$. Иймд $b = {b}$, $c = {c}$.", f"The left side is ${k}({lin(1, -r)})({lin(1, -s)}) = {pol([a, b, c])}$. So $b = {b}$, $c = {c}$."),
             ("Шийдүүдээс нь үржигдэхүүн хэлбэрийг бичээрэй. Өмнөх коэффициентийг бүү мартаарай.", "Write the factored form from the solutions. Do not forget the coefficient in front."), zero([a, b, c], r, s))


@C.kind("multi-step", 3, [(-2, 2, 5), (4, 2, -1), (-5, 3, 1)])
def _(p, k, q):
    r, s = Q(p - q, k - 1), Q(-p - q, k + 1)
    L, M = lin(1, p), lin(k, q)
    return P(f"$({L})^2 = ({M})^2$ тэгшитгэлийг хаалт нээхгүйгээр бодож, бүх шийдийг бичээрэй.", f"Solve $({L})^2 = ({M})^2$ without expanding. Write all solutions.",
             roots(r, s), [o(roots(r), "negative-root-lost", "Хоёр квадрат тэнцүү бол суурь нь тэнцүү эсвэл эсрэг тоо байна. Эсрэг тохиолдлыг орхижээ.", "When two squares are equal, the numbers are equal or opposite. The opposite case is missing."),
                           o(roots(s), "solution-missing", "Энэ нь эсрэг тохиолдлын шийд. Тэнцүү байх тохиолдлыг орхижээ.", "This comes from the opposite case. The equal case is missing."),
                           (roots(-r, -s), "solution-signs")],
             (f"${L} = {M}$ бол $x = {r}$. ${L} = -({M})$ бол $x = {s}$.", f"${L} = {M}$ gives $x = {r}$. ${L} = -({M})$ gives $x = {s}$."),
             ("$A^2 = B^2$ бол $A = B$ эсвэл $A = -B$.", "If $A^2 = B^2$, then $A = B$ or $A = -B$."), zero([1 - k * k, 2 * p - 2 * k * q, p * p - q * q], r, s))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Бүтэн квадрат ялгах", "Completing the square"),
         ("Хариунд язгуур гарвал хураангуй хэлбэрээр, ойролцоолохгүйгээр бичнэ.", "When a root appears in the answer, leave it exact and simplified."),
         ("Бүтэн квадрат ялгаж тэгшитгэл бодох, хамгийн их ба бага утгыг олох.", "Complete the square to solve an equation or to find a least or greatest value."),
         ("$x$-ийн коэффициентийн хагасыг квадрат зэрэгт дэвшүүлж нэмээд, тэнцвэрийг хадгална.", "Add the square of half the coefficient of $x$ and keep the balance."))


@D.kind("find-the-mistake", 2, [(2, -3, 5, ("Оюука", "Oyuka")), (3, 1, 7, ("Дөлгөөн", "Dulguun")), (2, 2, 3, ("Гэрэл", "Gerel"))])
def _(a, h, c, nm):
    cs = (a, 2 * a * h, c)
    wr, ok = c - h * h, c - a * h * h
    return P(f"{nm[0]} ${pol(cs)} = {a}({lin(1, h)})^2 {sg(wr)}$ гэж бичжээ. Сүүлчийн тоо нь буруу. Зөв тэнцэтгэл ${pol(cs)} = {a}({lin(1, h)})^2 + k$ бол $k$-г олоорой.", f"{nm[1]} wrote ${pol(cs)} = {a}({lin(1, h)})^2 {sg(wr)}$. The last number is wrong. The correct equality is ${pol(cs)} = {a}({lin(1, h)})^2 + k$. Find $k$.",
             m(ok), [o(m(wr), "leading-ignored", f"${h*h}$ хаалтан дотор байгаа тул {W(a, 'ins')} үржигдэнэ.", f"The ${h*h}$ is inside the bracket, so it is multiplied by ${a}$."),
                     o(m(c + a * h * h), "sign-lost", "Квадратыг нээхэд нэмэгдсэн тоог хасаж тэнцүүлнэ, нэмэхгүй.", "The number that expanding the square adds must be subtracted, not added."),
                     o(m(-a * h * h), "constant-lost", f"Сул гишүүн {W(c, 'acc')} орхижээ.", f"The constant term ${c}$ was left out.")],
             (f"${a}({lin(1, h)})^2 = {pol((a, 2 * a * h, a * h * h))}$. ${a * h * h} {sg(ok)} = {c}$ тул зөв тоо нь ${ok}$.", f"${a}({lin(1, h)})^2 = {pol((a, 2 * a * h, a * h * h))}$. Since ${a * h * h} {sg(ok)} = {c}$, the right number is ${ok}$."),
             ("Баруун талын квадратыг нээж шалгаарай.", "Expand the square on the right to check."), [same(sy(cs), f"{a}*(x + ({h}))**2 + ({ok})")])


@D.kind("figure", 2, [(2, 65), (1, 60), (3, 64)])
def _(p, S):
    b = 4 * p
    r = int((S + 4 * p * p) ** 0.5) - 2 * p
    assert r * r + b * r == S
    u, w = 1.6, 3.4
    P0 = [0, u, u + w, 2 * u + w]
    pts = {f"p{i}{j}": (P0[i], P0[j]) for i in range(4) for j in range(4)}
    cross = polygon("p10", "p20", "p21", "p31", "p32", "p22", "p23", "p13", "p12", "p02", "p01", "p11", fill=True)
    ds = [seg(x, y, dashed=True) for x, y in (("p00", "p10"), ("p00", "p01"), ("p20", "p30"), ("p33", "p32"), ("p33", "p23"), ("p03", "p13"), ("p03", "p02"))]
    ins = [seg("p11", "p21"), seg("p21", "p22"), seg("p22", "p12"), seg("p12", "p11")]
    fig = geo_fig(pts, [cross, *ins, *ds, seg("p10", "p20", "x"), seg("p30", "p31", str(p), dashed=True), seg("p31", "p32", "x")], height=190)
    return P(f"$x$ талтай квадратын тал бүрд ${p}$ өргөнтэй тэгш өнцөгт залгажээ. Будсан дүрсийн талбай ${S}$. Дөрвөн булангийн дутуу квадратыг нөхөх аргаар $x$-ийг олоорой.", f"A rectangle of width ${p}$ is attached to each of the four sides of a square of side $x$. The shaded area is ${S}$. Fill in the four missing corner squares and find $x$.",
             m(r), [o(m(r + 2 * p), "not-asked", "Энэ нь нөхсөн том квадратын тал.", "That is the side of the completed large square."),
                    o(m(S + 4 * p * p), "not-asked", "Энэ нь нөхсөн том квадратын талбай.", "That is the area of the completed large square."),
                    o(m(-r - 4 * p), "does-not-fit", "Энэ тоо тэгшитгэлийг хангах ч тал сөрөг байж болохгүй.", "This number satisfies the equation, but a side cannot be negative.")],
             (f"Булангууд нийт $4 \\cdot {p*p} = {4*p*p}$. $(x + {2*p})^2 = {S} + {4*p*p} = {S + 4*p*p}$. Эерэг утга нь $x + {2*p} = {r + 2*p}$, $x = {r}$.", f"The corners add $4 \\cdot {p*p} = {4*p*p}$. $(x + {2*p})^2 = {S} + {4*p*p} = {S + 4*p*p}$. The positive value is $x + {2*p} = {r + 2*p}$, so $x = {r}$."),
             ("Нөхсөн том квадратын тал $x$-ээс хэдээр урт вэ?", "How much longer than $x$ is the side of the completed square?"), [f"Eq({r}**2 + 4*{p}*{r}, {S})", f"Eq(({r} + 2*{p})**2, {S} + 4*{p}**2)"], fig=fig)


@D.kind("direct", 2, [(2, -12, 8), (3, 12, 3), (-1, 10, -18)])
def _(a, b, c):
    B_, C_ = b // a, c // a
    h = B_ // 2
    d = h * h - C_
    e = lambda x, q: m(f"x = {x} \\pm \\sqrt{{{q}}}")
    step = f"${pol([1, B_, 0])} = {-C_}$"
    return P(f"${pol([a, b, c])} = 0$ тэгшитгэлийг бүтэн квадрат ялгаж бодоорой. Хариуг язгууртай нь үлдээгээрэй.", f"Solve ${pol([a, b, c])} = 0$ by completing the square. Leave the root in the answer.",
             e(-h, d), [o(e(h, d), "solution-signs", "Хаалтан доторх тоог нөгөө тал руу шилжүүлэхэд тэмдэг нь солигдоно.", "The number in the bracket changes its sign when it moves to the other side."),
                        o(e(-h, h * h + C_), "not-moved", "Сул гишүүнийг шилжүүлэхдээ тэмдгийг нь солиогүй байна.", "The sign of the constant term was not changed when it was moved."),
                        o(m(f"x = {-h} + \\sqrt{{{d}}}"), "negative-root-lost", "Квадрат язгуурын сөрөг тохиолдлыг орхижээ.", "The negative case of the square root is missing.")],
             (f"Хоёр талыг {W(a, 'dat')} хуваавал {step}. Хоёр талд ${h*h}$ нэмбэл $({lin(1, h)})^2 = {d}$. $x = {-h} \\pm \\sqrt{{{d}}}$.", f"Divide both sides by ${a}$: {step}. Add ${h*h}$ to both sides: $({lin(1, h)})^2 = {d}$. $x = {-h} \\pm \\sqrt{{{d}}}$."),
             ("Эхлээд $x^2$-ын коэффициентийг $1$ болгоорой.", "First make the coefficient of $x^2$ equal to $1$."), zero([a, b, c], f"{-h} + sqrt({d})", f"{-h} - sqrt({d})"))


@D.kind("reverse", 2, [(-5, 20), (3, 16), (-4, 9)])
def _(h, k):
    c = h * h - k
    return P(f"$x^2 {sg(2*h)}x + c = 0$ тэгшитгэлд бүтэн квадрат ялгахад $({lin(1, h)})^2 = {k}$ гарчээ. $c$-г олоорой.", f"Completing the square in $x^2 {sg(2*h)}x + c = 0$ gave $({lin(1, h)})^2 = {k}$. Find $c$.",
             m(c), [o(m(-c), "sign-lost", "Тооны хэмжээ зөв, тэмдэг нь эсрэг байна.", "The size is right but the sign is reversed."),
                    o(m(h * h + k), "not-moved", f"Баруун талын ${k}$ зүүн тал руу шилжихэд тэмдэг нь солигдоно.", f"The ${k}$ changes its sign when it moves to the left side."),
                    o(m(h * h), "right-side-ignored", "Энэ нь зөвхөн квадратыг нээхэд гарах сул гишүүн. Баруун талыг тооцоогүй байна.", "That is only the constant from expanding the square. The right side was left out.")],
             (f"$({lin(1, h)})^2 = {pol([1, 2*h, h*h])}$. Иймд ${pol([1, 2*h, h*h])} - {k} = 0$, $c = {h*h} - {k} = {c}$.", f"$({lin(1, h)})^2 = {pol([1, 2*h, h*h])}$. So ${pol([1, 2*h, h*h])} - {k} = 0$ and $c = {h*h} - {k} = {c}$."),
             ("Квадратыг нээгээд бүгдийг зүүн талд гаргаарай.", "Expand the square and move everything to the left."), [same(f"(x + ({h}))**2 - {k}", sy([1, 2 * h, c]))])


@D.kind("compare", 3, [(23, 8), (31, 10), (16, 6)])
def _(c, b):
    h = b // 2
    d = c - h * h
    return P(f"$x$ ямар ч тоо байсан $x^2 + {c}$ нь ${b}x$-ээс их. Хамгийн багадаа хэдээр их байх вэ?", f"For every number $x$, $x^2 + {c}$ is greater than ${b}x$. What is the least possible difference between them?",
             m(d), [o(m(c), "value-at-zero", f"$x = 0$ үед ялгавар ${c}$ байна. Үүнээс бага ялгавар бий.", f"At $x = 0$ the difference is ${c}$. A smaller one exists."),
                    o(m(h), "not-asked", "Энэ бол ялгавар хамгийн бага байх үеийн $x$.", "That is the $x$ at which the difference is least."),
                    o(m(c + h * h), "sign-lost", f"{W(h*h, 'acc')} хасахын оронд нэмжээ.", f"${h*h}$ was added instead of subtracted.")],
             (f"Ялгавар нь ${pol([1, -b, c])} = ({lin(1, -h)})^2 + {d}$. Квадрат хамгийн багадаа $0$ тул ялгавар хамгийн багадаа ${d}$.", f"The difference is ${pol([1, -b, c])} = ({lin(1, -h)})^2 + {d}$. The square is at least $0$, so the difference is at least ${d}$."),
             ("Ялгаврыг бичээд бүтэн квадрат ялгаарай.", "Write the difference and complete the square."), [same(sy([1, -b, c]), f"(x - {h})**2 + {d}"), f"{d} > 0"])


@D.kind("multi-step", 3, [(12, -4, 7), (30, 6, 14), (20, -2, 5)])
def _(N, b, c):
    h = b // 2
    k = c - h * h
    M = N // k
    assert N % k == 0 and k > 0
    return P(f"${F(N, pol([1, b, c]))}$ бутархайн хамгийн их утгыг олоорой.", f"Find the greatest value of the fraction ${F(N, pol([1, b, c]))}$.",
             m(M), [o(m(k), "denominator-value", "Энэ бол хуваарийн хамгийн бага утга. Бутархайн утгыг асууж байна.", "That is the least value of the denominator. The value of the fraction is asked."),
                    o(m(-h), "not-asked", "Энэ бол бутархай хамгийн их байх үеийн $x$.", "That is the $x$ at which the fraction is greatest."),
                    o(m(rat(Q(N, c))), "value-at-zero", "Энэ бол $x = 0$ үеийн утга. Хуваарь үүнээс бага болж чадна.", "That is the value at $x = 0$. The denominator can be smaller."),
                    o(m(N), "denominator-one", f"Ийм утга гарахын тулд хуваарь $1$ байх ёстой. Хуваарь хамгийн багадаа ${k}$.", f"That would need a denominator of $1$. The denominator is at least ${k}$.")],
             (f"${pol([1, b, c])} = ({lin(1, h)})^2 + {k}$ нь хамгийн багадаа ${k}$. Хүртвэр тогтмол, хуваарь эерэг тул бутархай хамгийн ихдээ $\\frac{{{N}}}{{{k}}} = {M}$.", f"${pol([1, b, c])} = ({lin(1, h)})^2 + {k}$ is at least ${k}$. The numerator is fixed and the denominator is positive, so the fraction is at most $\\frac{{{N}}}{{{k}}} = {M}$."),
             ("Хуваарь хамгийн бага үед бутархай хамгийн их байна.", "The fraction is greatest when its denominator is least."), [same(sy([1, b, c]), f"(x + ({h}))**2 + {k}"), f"Eq(Rational({N}, {k}), {M})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Квадрат тэгшитгэлийн томьёо", "The quadratic formula"),
         ("Эхлээд $a$, $b$, $c$-г тэмдэгтэй нь бичнэ. Дискриминант $D = b^2 - 4ac$.", "First write $a$, $b$, $c$ with their signs. The discriminant is $D = b^2 - 4ac$."),
         ("Квадрат тэгшитгэлийн томьёог зөв хэрэглэж, хариуг нь тайлбарлах.", "Use the quadratic formula correctly and interpret the result."),
         ("Стандарт хэлбэрт бичээд дискриминантыг, дараа нь хоёр шийдийг бодно.", "Write the standard form, find the discriminant, then the two solutions."))


@E.kind("find-the-mistake", 2, [("2x^2 + 7x + 3 = 0", (2, 7, 3), (2, 7, 3), "49 - 4 \\cdot 3 = 37", "37", 2), ("2x^2 - 7x + 3 = 0", (2, -7, 3), (2, -7, 3), "49 - 24 = 25", "25", 3), ("3x^2 = 7x - 2", (3, -7, 2), (3, -7, -2), "49 + 24 = 73", "73", 1)])
def _(e, real, cs, dt, dv, k):
    a, b, c = cs
    nb = b if k == 3 else -b
    r = "5" if dv == "25" else f"\\sqrt{{{dv}}}"
    lines = [f"a = {a},\\ b = {b},\\ c = {c}", f"D = {dt}", f"x = {F(f'{nb} \\pm {r}', 2 * a)}", f"x = {F(f'{nb} + {r}', 2 * a)},\\ x = {F(f'{nb} - {r}', 2 * a)}"]
    T = lambda u, v: table([u, v], [[m(i + 1), m(t)] for i, t in enumerate(lines)])
    fix = {1: ("$c$-г шилжүүлэхэд тэмдэг нь солигдоно, $c = 2$ байх ёстой", "$c$ changes its sign when it moves, so $c = 2$"), 2: ("$4ac$ үржвэрт $a$-г орхижээ, $D = 49 - 4 \\cdot 2 \\cdot 3 = 25$ байх ёстой", "$a$ is missing from $4ac$; it should be $D = 49 - 4 \\cdot 2 \\cdot 3 = 25$"), 3: ("Хүртвэрт $-b = 7$ байх ёстой", "The numerator should have $-b = 7$")}[k]
    wr = [o(m(i), "earlier-step", f"${i}$-р алхам зөв. Дараагийн алхмуудыг шалгаарай.", f"Step ${i}$ is right. Check the steps after it.") if i < k else o(m(i), "follows", f"Энэ алхам өмнөх алдаанаас болж буруу гарсан. Анхны алдаа түүнээс өмнө байна.", "This step is wrong only because of an earlier one. The first mistake comes before it.") for i in range(1, 5) if i != k]
    D_ = real[1] ** 2 - 4 * real[0] * real[2]
    return P(f"Нэг сурагч ${e}$ тэгшитгэлийг ингэж боджээ.{T('Алхам', 'Бичсэн нь')}Анхны алдаа хэддүгээр алхамд гарсан бэ? Дугаарыг нь бичээрэй.", f"A student solved ${e}$ like this.{T('Step', 'Written')}In what step is the first mistake? Write its number.",
             m(k), wr, (f"${k}$-р алхам буруу. {fix[0]}.", f"Step ${k}$ is wrong. {fix[1]}."),
             ("Алхам бүрийг өмнөх алхмаас нь өөрөө бодож шалгаарай.", "Work out each step yourself from the one before."), [f"Eq(discriminant({sy(real)}, x), {D_})"] + ([f"Ne({D_}, {dv})"] if k != 3 else [f"Eq(({sy(real)}).subs(x, 3), 0)"]))


@E.kind("multi-step", 2, [((2, -1), (1, 3), (4, 0)), ((3, 1), (1, -2), (-4, 0)), ((2, 3), (1, 1), (2, 5))])
def _(u, v, r):
    a, b, c = u[0] * v[0], u[0] * v[1] + u[1] * v[0] - r[0], u[1] * v[1] - r[1]
    D_ = b * b - 4 * a * c
    s = int(D_ ** 0.5)
    assert s * s == D_
    p, q = Q(-b - s, 2 * a), Q(-b + s, 2 * a)
    z = (Q(-u[1], u[0]), Q(-v[1], v[0]))
    e = f"({lin(*u)})({lin(*v)}) = {lin(*r)}"
    return P(f"${e}$ тэгшитгэлийг бодож, бүх шийдийг бичээрэй.", f"Solve ${e}$. Write all solutions.",
             roots(p, q), [o(roots(*z), "right-side-ignored", "Баруун тал тэг биш байхад үржигдэхүүн бүрийг тэгтэй тэнцүүлжээ.", "Each factor was set equal to zero although the right side is not zero."),
                           (roots(-p, -q), "solution-signs"), (roots(q), "solution-missing"), (roots(p), "solution-missing")],
             (f"Хаалтыг нээгээд бүгдийг зүүн талд гаргавал ${pol([a, b, c])} = 0$. $D = {D_}$, $x = {F(f'{-b} \\pm {s}', 2*a)}$. Шийдүүд нь ${rat(p)}$ ба ${rat(q)}$.", f"Expand and move everything to the left: ${pol([a, b, c])} = 0$. $D = {D_}$, $x = {F(f'{-b} \\pm {s}', 2*a)}$. The solutions are ${rat(p)}$ and ${rat(q)}$."),
             ("Эхлээд стандарт хэлбэрт бичээрэй.", "Write the standard form first."), [f"Eq(expand(({u[0]}*x + ({u[1]}))*({v[0]}*x + ({v[1]})) - (({r[0]})*x + ({r[1]}))).subs(x, Rational({t.p},{t.q})), 0)" for t in (p, q)] + zero([a, b, c], p, q)[-1:])


@E.kind("multi-step", 2, [(-6, 2, 2, 7), (4, -1, 2, 5), (-10, 13, 4, 3)])
def _(b, c, k, n):
    D_ = b * b - 4 * c
    assert k * k * n == D_
    h, g = -b // 2, k // 2
    rt = lambda u, w: (str(u) if u != 1 else "") + f"\\sqrt{{{w}}}"
    bad = sqrt(b * b + 4 * c)
    bt = {(-6, 2): "2\\sqrt{11}", (4, -1): "2\\sqrt{3}", (-10, 13): "2\\sqrt{38}"}[(b, c)]
    assert bad ** 2 == int(bt[0]) ** 2 * int(bt.split("{")[1][:-1])
    return P(f"$y = {pol([1, b, c])}$ парабол $x$ тэнхлэгийг хоёр цэгт огтолно. Энэ хоёр цэгийн хоорондох зайг олоорой. Хариуг хураангуй язгуур хэлбэрээр бичээрэй.", f"The parabola $y = {pol([1, b, c])}$ crosses the $x$-axis at two points. Find the distance between them. Write the answer as a simplified radical.",
             m(rt(k, n)), [o(m(rt(g, n)), "half-distance", "Энэ нь тэгш хэмийн тэнхлэгээс нэг цэг хүртэлх зай. Бүтэн зай нь хоёр дахин их.", "That is the distance from the axis of symmetry to one point. The whole distance is twice that."),
                           o(m(bt), "ac-sign", "$D = b^2 - 4ac$ томьёоны $4ac$-ийн өмнөх тэмдгийг шалгаарай.", "Check the sign in front of $4ac$ in $D = b^2 - 4ac$."),
                           o(m(f"{h} + {rt(g, n)}"), "one-solution", "Энэ нь нэг огтлолцох цэгийн $x$ координат.", "That is the $x$-coordinate of one crossing.")],
             (f"$D = {D_}$, $\\sqrt{{D}} = {rt(k, n)}$. Шийдүүд нь $x = {h} \\pm {rt(g, n)}$. Ялгавар нь ${rt(k, n)}$.", f"$D = {D_}$, $\\sqrt{{D}} = {rt(k, n)}$. The solutions are $x = {h} \\pm {rt(g, n)}$. Their difference is ${rt(k, n)}$."),
             ("Хоёр шийдийг олоод, ихээс нь багыг нь хасаарай.", "Find both solutions and subtract the smaller from the larger."), zero([1, b, c], f"{h} + {g}*sqrt({n})", f"{h} - {g}*sqrt({n})") + [f"Eq(2*{g}*sqrt({n}), {k}*sqrt({n}))"])


@E.kind("modelling", 3, [(3, 20, "9.43"), (5, 30, "12.04"), (1, 9, "6.08")])
def _(b, S, r):
    D_ = b * b + 4 * S
    R1 = lambda v: rat_dec(round(float(v) + 1e-9, 1))
    w = (-b + float(r)) / 2
    ans = R1(w)
    mt = lambda t: (f"${t}$ м", f"${t}$ m")
    return P(f"Тэгш өнцөгт хашааны урт нь өргөнөөсөө ${b}$ м-ээр илүү, талбай нь ${S}$ м². Өргөнийг нь олж, хариуг аравны нэг хүртэл тоймлоорой. $\\sqrt{{{D_}}} \\approx {r}$ гэж аваарай.", f"A rectangular yard is ${b}$ m longer than it is wide, and its area is ${S}$ m². Find its width, rounded to one decimal place. Use $\\sqrt{{{D_}}} \\approx {r}$.",
             mt(ans), [o(mt(R1(w + b)), "not-asked", "Энэ нь урт. Өргөнийг асууж байна.", "That is the length. The width is asked."),
                       o(mt("-" + R1(w + b)), "does-not-fit", "Энэ нь тэгшитгэлийн нөгөө шийд. Өргөн сөрөг байж болохгүй.", "That is the other solution of the equation. A width cannot be negative."),
                       o(mt(R1(2 * w)), "not-halved", "Томьёоны хүртвэрийг $2a = 2$-т хуваагаагүй байна.", "The numerator of the formula was not divided by $2a = 2$.")],
             (f"$x(x + {b}) = {S}$, ${pol([1, b, -S])} = 0$, $D = {D_}$. Эерэг шийд нь $x = {F(f'{-b} + \\sqrt{{{D_}}}', 2)} \\approx {F(f'{-b} + {r}', 2)} \\approx {ans}$.", f"$x(x + {b}) = {S}$, ${pol([1, b, -S])} = 0$, $D = {D_}$. The positive solution is $x = {F(f'{-b} + \\sqrt{{{D_}}}', 2)} \\approx {F(f'{-b} + {r}', 2)} \\approx {ans}$."),
             ("Өргөнийг $x$ гээд талбайн тэгшитгэл зохиогоорой.", "Call the width $x$ and write an equation for the area."), [f"Eq({b}**2 + 4*{S}, {D_})", f"Abs((-{b} + sqrt({D_}))/2 - Rational('{ans}')) < Rational(1, 20)", f"Abs(sqrt({D_}) - Rational('{r}')) < Rational(1, 200)"])


def rat_dec(v):
    return str(int(v)) if float(v).is_integer() else str(v)


@E.kind("multi-step", 3, [(1, -1, 3), (1, 1, 5), (2, -1, 1)])
def _(k, s, n):
    # (x + s k m)^2 = n^2
    e = f"x^2 {'-' if s < 0 else '+'} {2*k}mx + {'' if k == 1 else k*k}m^2 - {n*n}"
    M = ("" if k == 1 else str(k)) + "m"
    A_ = M if s < 0 else "-" + M
    B_ = "-" + M if s < 0 else M
    return P(f"${e} = 0$ тэгшитгэлд $m$ нь мэдэгдэж буй тоо. $x$-ийг $m$-ээр илэрхийлж, бүх шийдийг бичээрэй.", f"In ${e} = 0$ the letter $m$ stands for a known number. Express $x$ in terms of $m$. Write all solutions.",
             m(f"x = {A_} \\pm {n}"), [o(m(f"x = {B_} \\pm {n}"), "solution-signs", "$-b$-ийн тэмдгийг шалгаарай.", "Check the sign of $-b$."),
                                      o(m(f"x = {A_} \\pm {n*n if n > 1 else 2}"), "not-rooted" if n > 1 else "not-halved", "Язгуур гаргах ба $2$-т хуваах алхмуудаа дахин шалгаарай.", "Check the steps of taking the root and dividing by $2$."),
                                      o(m(f"x = {A_} + {n}"), "negative-root-lost", "Сөрөг язгуурын шийдийг орхижээ.", "The solution with the negative root is missing.")],
             (f"Томьёонд $b = {'-' if s < 0 else ''}{2*k}m$, $c = {'' if k == 1 else k*k}m^2 - {n*n}$. $D = {4*n*n}$, $x = {F(f'{chr(45) if s > 0 else str()}{2*k}m \\pm {2*n}', 2)} = {A_} \\pm {n}$.", f"In the formula $b = {'-' if s < 0 else ''}{2*k}m$, $c = {'' if k == 1 else k*k}m^2 - {n*n}$. $D = {4*n*n}$, $x = {F(f'{chr(45) if s > 0 else str()}{2*k}m \\pm {2*n}', 2)} = {A_} \\pm {n}$."),
             ("Томьёонд орлуулахад дискриминантаас $m$ хасагдана.", "Put it into the formula: $m$ cancels in the discriminant."), [f"Eq(expand((x + ({s*k})*m)**2 - {n*n} - (x**2 + ({2*s*k})*m*x + {k*k}*m**2 - {n*n})), 0)"])


@E.kind("find-the-mistake", 3, [(10, -4, ("Ачмаа", "Achmaa")), (-6, -8, ("Идэр", "Ider")), (12, -2, ("Цэлмэг", "Tselmeg"))])
def _(u, v, nm):
    r, s = u // 2, v // 2
    q = lambda p, t: m(f"{pol([1, -(p + t), p * t])} = 0")
    return P(f"$x^2 + bx + c = 0$ тэгшитгэлийг томьёогоор бодохдоо {nm[0]} хүртвэрийг зөв олсон ч $2$-т хуваахаа мартаж, ${u}$ ба ${v}$ гэсэн хариу гаргажээ. Анхны тэгшитгэлийг $b$, $c$-ийн утгатай нь бичээрэй.", f"Solving $x^2 + bx + c = 0$ with the formula, {nm[1]} found the numerators correctly but forgot to divide by $2$ and got ${u}$ and ${v}$. Write the original equation with the values of $b$ and $c$.",
             q(r, s), [o(q(u, v), "divide-by-2a", f"Энэ тэгшитгэлийн шийдүүд ${u}$ ба ${v}$. Тэдгээр нь зөв шийд биш.", f"This equation has the solutions ${u}$ and ${v}$, but those are not the correct ones."),
                       o(q(-r, -s), "solution-signs", "Шийд нь $r$ бол үржигдэхүүн нь $x - r$ байна.", "If $r$ is a solution, the factor is $x - r$."),
                       o(m(f"{pol([1, -(r + s), -r * s])} = 0"), "sign-lost", "Сул гишүүний тэмдгийг шалгаарай. Энэ нь хоёр шийдийн үржвэр байна.", "Check the sign of the constant term. It is the product of the two solutions.")],
             (f"Зөв шийдүүд нь ${u} : 2 = {r}$ ба ${v} : 2 = {s}$. $({lin(1, -r)})({lin(1, -s)}) = {pol([1, -(r+s), r*s])}$.".replace(" : 2", " \\div 2"), f"The correct solutions are ${u} \\div 2 = {r}$ and ${v} \\div 2 = {s}$. $({lin(1, -r)})({lin(1, -s)}) = {pol([1, -(r+s), r*s])}$."),
             ("Эхлээд зөв шийдүүдийг олоорой.", "Find the correct solutions first."), zero([1, -(r + s), r * s], r, s))


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Дискриминант ба параметр", "The discriminant and parameters"),
          ("Шийдийг олох шаардлагагүй, шийдийн тоо $D = b^2 - 4ac$-ийн тэмдгээс харагдана.", "You need not solve: the sign of $D = b^2 - 4ac$ gives the number of solutions."),
          ("Дискриминантаар бодит шийдийн тоог тогтоож, параметрийн утгыг олох.", "Count real solutions with the discriminant and find the value of a parameter."),
          ("$D > 0$ бол хоёр, $D = 0$ бол нэг бодит шийдтэй, $D < 0$ бол бодит шийдгүй.", "$D > 0$: two real solutions. $D = 0$: one. $D < 0$: none."))


@G_.kind("figure", 2, [((1, -4, 0), (1, 0, -3), (1, 4, 2)), ((-1, -3, 3), (-1, 1, 0), (-1, 4, -2)), ((1, -4, 2), (-1, 0, 3), (1, 4, 0))])
def _(*ps):
    y, x = (-6, 6), (-7, 7)
    D_ = {n: -4 * a * k for n, (a, h, k) in zip("ABC", ps)}
    order = "".join(sorted("ABC", key=D_.get))
    ch = lambda t: m(" < ".join(f"D_{c}" for c in t))
    P_ = []
    for a, h, k in ps:
        lo, hi = h - 2.6, h + 2.6
        P_ += curve(lambda t, a=a, h=h, k=k: a * (t - h) ** 2 + k, (max(lo, -7), min(hi, 7)), y, 60)
    wr = [order[::-1]] + [c for c in map("".join, permutations("ABC")) if c not in (order, order[::-1])]
    n = {c: 2 if D_[c] > 0 else 1 if D_[c] == 0 else 0 for c in "ABC"}
    return P("Оройг нь $A$, $B$, $C$ үсгээр тэмдэглэсэн гурван квадрат функцийн график өгөгдсөн. Дискриминантуудыг нь $D_A$, $D_B$, $D_C$ гэвэл тэдгээрийг багаас нь их рүү $<$ тэмдгээр холбож бичээрэй.", "The graphs of three quadratic functions are shown, with vertices $A$, $B$, $C$. Their discriminants are $D_A$, $D_B$, $D_C$. Write them from least to greatest, joined by $<$ signs.",
             ch(order), [o(ch(w), "sign-from-graph", "График $x$ тэнхлэгийг хэдэн цэгт огтлох нь $D$-ийн тэмдгийг заана. Дахин тоолоорой.", "The number of points on the $x$-axis tells the sign of $D$. Count them again.") for w in wr],
             (f"$x$ тэнхлэгтэй ерөнхий цэгийн тоо $A$ оройтой графикт ${n['A']}$, $B$ оройтойд ${n['B']}$, $C$ оройтойд ${n['C']}$. Хоёр цэгтэй бол $D > 0$, нэг бол $D = 0$, байхгүй бол $D < 0$. Иймд {ch(order)}.", f"The number of points on the $x$-axis is ${n['A']}$ for the graph with vertex $A$, ${n['B']}$ for $B$ and ${n['C']}$ for $C$. Two points mean $D > 0$, one means $D = 0$, none means $D < 0$. So {ch(order)}."),
             ("График бүр $x$ тэнхлэгтэй хэдэн ерөнхий цэгтэй вэ?", "How many points does each graph share with the $x$-axis?"), [f"{D_[order[0]]} < {D_[order[1]]}", f"{D_[order[1]]} < {D_[order[2]]}"] + [f"Eq(discriminant({a}*(x - ({h}))**2 + ({k}), x), {D_[c]})" for c, (a, h, k) in zip("ABC", ps)],
             fig=plane(x=x, y=y, paths=P_, points=[(h, k, c) for c, (a, h, k) in zip("ABC", ps)]))


@G_.kind("figure", 3, [(2, 0, 3), (-4, 0, -3), (4, 1, -2)])
def _(s, c, k0):
    k = Q(c) - Q(s * s, 4)
    f = lambda x: x * x + c
    e = f"x^2 {sg(-s)}x {sg(c)} - k" if c else f"x^2 {sg(-s)}x - k"
    return P(f"Зурагт $y = {pol([1, 0, c])}$ парабол ба $y = {lin(s, 0)} + k$ шулууны нэг байрлалыг харуулжээ. $k$ ямар утгатай үед шулуун параболтой яг нэг ерөнхий цэгтэй болох вэ?", f"The figure shows the parabola $y = {pol([1, 0, c])}$ and one position of the line $y = {lin(s, 0)} + k$. For what value of $k$ do the line and the parabola share exactly one point?",
             m(k), [o(m(-k), "sign-lost", "Тооны хэмжээ зөв, тэмдэг нь эсрэг байна.", "The size is right but the sign is reversed."),
                    o(m(k0), "shown-position", "Энэ бол зурагт байгаа шулууны $k$. Тэр шулуун параболыг хоёр цэгт огтолж байна.", "That is the $k$ of the line in the figure, which meets the parabola at two points."),
                    o(m(c - s * s), "four-forgotten", "Дискриминант дахь $4ac$-ийн $4$-ийг орхижээ.", "The $4$ of $4ac$ in the discriminant was left out.")],
             (f"$x^2 {sg(c) if c else ''} = {lin(s, 0)} + k$, ${e} = 0$. $D = {s*s} {'-' if c else '+'} 4{f'({c} - k)' if c else 'k'} = 0$, $k = {k}$.".replace("x^2  =", "x^2 ="), f"$x^2 {sg(c) if c else ''} = {lin(s, 0)} + k$, ${e} = 0$. $D = {s*s} {'-' if c else '+'} 4{f'({c} - k)' if c else 'k'} = 0$, $k = {k}$.".replace("x^2  =", "x^2 =")),
             ("Хоёр функцийг тэнцүүлээд дискриминантыг тэгтэй тэнцүүлээрэй.", "Set the two functions equal and make the discriminant zero."), [f"Eq(discriminant(x**2 + {c} - ({s})*x - ({k}), x), 0)", f"Eq(count_roots(x**2 + {c} - ({s})*x - ({k0})), 2)"],
             fig=plane(x=(-5, 5), y=(-5, 10), paths=curve(f, (-5, 5), (-5, 10)), lines=[(s, k0)]))


@G_.kind("conceptual", 3, [(8,), (10,), (7,)])
def _(s):
    cs = [i * (s - i) for i in range(1, s // 2 + 1)]
    n = len(cs)
    L = ",\\ ".join(map(str, cs))
    prs = ", ".join(f"${i} \\cdot {s-i} = {i*(s-i)}$" for i in range(1, s // 2 + 1))
    N = s * s // 4
    return P(f"$c$ нь эерэг бүхэл тоо. $c$-ийн хэдэн утганд $x^2 - {s}x + c = 0$ тэгшитгэлийн шийд бүр бүхэл тоо байх вэ? Ганц шийдтэй тохиолдлыг мөн тоолоорой.", f"$c$ is a positive integer. For how many values of $c$ is every solution of $x^2 - {s}x + c = 0$ an integer? Count the case of a single solution too.",
             m(n), [o(m(s - 1), "counted-twice", "Нэг $c$-г өгөх хосуудыг хоёр удаа тоолжээ, жишээлбэл $1$ ба " + W(s - 1, "gen") + " байрыг сольсон.", f"The same $c$ was counted twice, for example with $1$ and ${s-1}$ in the other order."),
                    o(m(N), "real-solutions", "Энэ нь бодит шийдтэй байх $c$-ийн тоо. Шийд нь бүхэл байх ёстой.", "That counts all $c$ for which there are real solutions. The solutions must be integers."),
                    o(m(n - 1), "one-missed", "Нэг утга дутуу байна. Нийлбэр нь тохирох хосуудыг дарааллаар нь бичээрэй.", "One value is missing. List the pairs with the right sum in order.")],
             (f"Шийдүүд нь $r$, $s$ бол $r + s = {s}$, $rs = c$. $c$ эерэг тул хоёулаа эерэг: {prs}. Нийт ${n}$ утга.", f"If the solutions are $r$ and $s$, then $r + s = {s}$ and $rs = c$. Since $c$ is positive, both are positive: {prs}. That makes ${n}$ values."),
             (f"Зүүн талыг $(x - r)(x - s)$ гэж бичвэл $r + s$ хэдтэй тэнцүү вэ?", "Factor the left side as $(x - r)(x - s)$. What is $r + s$?"),
             [f"Eq(floor(Rational({s}, 2)), {n})"] + [f"Eq(discriminant(x**2 - {s}*x + {c}, x), {(s - 2 * i) ** 2})" for i, c in enumerate(cs, 1)])


@G_.kind("multi-step", 2, [(3,), (2,), (5,)])
def _(r):
    n = 4 * r - 1
    return P(f"$b$-ийн хэдэн бүхэл утганд $x^2 + bx + {r*r} = 0$ тэгшитгэл бодит шийдгүй байх вэ?", f"For how many integers $b$ does $x^2 + bx + {r*r} = 0$ have no real solution?",
             m(n), [o(m(2 * r - 1), "negatives-missed", "Зөвхөн эерэг $b$-г тоолжээ. Сөрөг тоо ба тэгийг мөн тооцоорой.", "Only positive $b$ were counted. Negative numbers and zero count too."),
                    o(m(n + 2), "ends-included", f"$b = {2*r}$ ба $b = {-2*r}$ үед $D = 0$ тул нэг шийд бий. Эдгээр орохгүй.", f"At $b = {2*r}$ and $b = {-2*r}$, $D = 0$ and there is one solution. These do not count."),
                    o(m(n - 1), "zero-missed", "$b = 0$ тохиолдлыг орхижээ.", "The case $b = 0$ was left out.")],
             (f"$D = b^2 - {4*r*r} < 0$, $b^2 < {4*r*r}$. Иймд $b$ нь ${-2*r+1}$-ээс ${2*r-1}$ хүртэлх бүхэл тоо. Нийт ${n}$ тоо.".replace(f"${-2*r+1}$-ээс", W(-2 * r + 1, "abl")), f"$D = b^2 - {4*r*r} < 0$, $b^2 < {4*r*r}$. So $b$ is an integer from ${-2*r+1}$ to ${2*r-1}$. That makes ${n}$ numbers."),
             ("$D < 0$ нөхцөлийг $b^2$-аар бичээрэй.", "Write the condition $D < 0$ in terms of $b^2$."), [f"discriminant(x**2 + {2*r-1}*x + {r*r}, x) < 0", f"Eq(discriminant(x**2 + {2*r}*x + {r*r}, x), 0)", f"Eq(2*{2*r-1} + 1, {n})"])


ALW, SOM, NEV = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")


@G_.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    claim, ans, w, why, hint, check = [
        (("$a + b + c = 0$ бол $x = 1$ нь $ax^2 + bx + c = 0$ тэгшитгэлийн шийд болно", "If $a + b + c = 0$, then $x = 1$ is a solution of $ax^2 + bx + c = 0$"), ALW,
         {SOM: ("Тохирохгүй жишээ олох гэж оролдоорой: $x = 1$ орлуулахад зүүн тал ямагт $a + b + c$.", "Try to find a counterexample: at $x = 1$ the left side is always $a + b + c$."), NEV: ("$x^2 - 3x + 2 = 0$ дээр шалгаарай: $1 - 3 + 2 = 0$ бөгөөд $x = 1$ нь шийд.", "Check $x^2 - 3x + 2 = 0$: $1 - 3 + 2 = 0$ and $x = 1$ is a solution.")},
         ("$x = 1$ орлуулахад зүүн тал нь $a + b + c$ буюу $0$ болно.", "At $x = 1$ the left side is $a + b + c$, which is $0$."), ("$x = 1$ утгыг орлуулж үзээрэй.", "Substitute $x = 1$."), ["Eq((a*x**2 + b*x - a - b).subs(x, 1), 0)"]),
        (("$a$, $b$, $c$ бүхэл тоо, $D = b^2 - 4ac$ нь бүхэл тооны квадрат бол $ax^2 + bx + c = 0$ тэгшитгэлийн шийдүүд бүхэл тоо", "If $a$, $b$, $c$ are integers and $D = b^2 - 4ac$ is the square of an integer, then the solutions of $ax^2 + bx + c = 0$ are integers"), SOM,
         {ALW: ("$2x^2 - 3x + 1 = 0$ дээр шалгаарай: $D = 1$, нэг шийд нь $\\frac{1}{2}$.", "Check $2x^2 - 3x + 1 = 0$: $D = 1$ and one solution is $\\frac{1}{2}$."), NEV: ("$x^2 - 3x + 2 = 0$ дээр шалгаарай: $D = 1$, шийдүүд нь $1$ ба $2$.", "Check $x^2 - 3x + 2 = 0$: $D = 1$ and the solutions are $1$ and $2$.")},
         ("$x^2 - 3x + 2 = 0$ үед $D = 1$, шийдүүд нь $1$ ба $2$. $2x^2 - 3x + 1 = 0$ үед мөн $D = 1$, гэхдээ шийдүүд нь $1$ ба $\\frac{1}{2}$.", "For $x^2 - 3x + 2 = 0$, $D = 1$ and the solutions are $1$ and $2$. For $2x^2 - 3x + 1 = 0$ also $D = 1$, but the solutions are $1$ and $\\frac{1}{2}$."), ("$a$-ийн өөр өөр утгатай жишээ аваарай.", "Try examples with different values of $a$."), ["Eq(discriminant(x**2 - 3*x + 2, x), 1)", "Eq(discriminant(2*x**2 - 3*x + 1, x), 1)", "Eq((2*x**2 - 3*x + 1).subs(x, Rational(1, 2)), 0)"]),
        (("$b^2 - 4ac < 0$ бол $y = ax^2 + bx + c$ параболын орой $x$ тэнхлэг дээр байна", "If $b^2 - 4ac < 0$, the vertex of the parabola $y = ax^2 + bx + c$ lies on the $x$-axis"), NEV,
         {ALW: ("$y = x^2 + 1$ дээр шалгаарай: $D = -4$, орой нь $(0,\\ 1)$.", "Check $y = x^2 + 1$: $D = -4$ and the vertex is $(0,\\ 1)$."), SOM: ("Орой $x$ тэнхлэг дээр байвал тэгшитгэл нэг шийдтэй буюу $D = 0$ болно.", "If the vertex is on the $x$-axis, the equation has one solution, so $D = 0$.")},
         ("Орой $x$ тэнхлэг дээр байвал $ax^2 + bx + c = 0$ тэгшитгэл шийдтэй болно. $D < 0$ үед бодит шийд байхгүй.", "If the vertex were on the $x$-axis, $ax^2 + bx + c = 0$ would have a solution. When $D < 0$ there is no real solution."), ("$D < 0$ үед парабол $x$ тэнхлэгтэй хэдэн ерөнхий цэгтэй вэ?", "When $D < 0$, how many points does the parabola share with the $x$-axis?"), ["Eq(simplify(a*(-b/(2*a))**2 + b*(-b/(2*a)) + c + (b**2 - 4*a*c)/(4*a)), 0)"]),
    ][i]
    wr = [(k, "claim-not-tested", v) for k, v in w.items()]
    wr.append((("зөвхөн $a = 1$ үед", "only when $a = 1$"), "wrong-idea", [
        ("$a$ ямар ч байсан $x = 1$ үед зүүн тал $a + b + c$ байна.", "Whatever $a$ is, the left side at $x = 1$ is $a + b + c$."),
        ("$2x^2 - 2 = 0$ тэгшитгэлд $a = 2$, $D = 16$, шийдүүд нь $1$ ба $-1$. Өөр тохиолдол бий.", "In $2x^2 - 2 = 0$ we have $a = 2$, $D = 16$ and the solutions $1$ and $-1$. There are other cases."),
        ("$a = 1$ үед ч $D < 0$ бол парабол $x$ тэнхлэгтэй ерөнхий цэггүй.", "Even when $a = 1$, a parabola with $D < 0$ has no point on the $x$-axis.")][i]))
    return P(f"Батламж хэзээ үнэн бэ? «{claim[0]}». Үргэлж, заримдаа, хэзээ ч үгүй гэсэн үгсийн нэгээр хариулаарай.", f"When is this claim true? “{claim[1]}.” Answer with one of the words always, sometimes, never.",
             ans, wr, why, hint, check)


@G_.kind("reverse", 3, [(-1, 3), (-1, 8), (1, 15)])
def _(s, k):
    r = {3: 4, 8: 6, 15: 8}[k]
    p, q = 2 - r, 2 + r
    e = f"x^2 {'-' if s < 0 else '+'} mx + m + {k}"
    v = lambda *t: tuple(w.join(f"$m = {z}$" for z in t) for w in (" эсвэл ", " or "))
    return P(f"$m$-ийн ямар утгуудад ${e} = 0$ тэгшитгэл яг нэг шийдтэй байх вэ? Бүх утгыг бичээрэй.", f"For what values of $m$ does ${e} = 0$ have exactly one solution? Write all of them.",
             v(p, q), [o(v(-q, -p), "solution-signs", "Тэмдэг нь эсрэг байна. $D$-д орлуулж шалгаарай.", "The signs are reversed. Check by substituting into $D$."),
                       o(v(q), "solution-missing", "Энэ утга тохирно. Гэхдээ өөр нэг утга бий.", "This value works, but there is another one."),
                       o(v(-k), "constant-zero", "Энэ утганд сул гишүүн тэг болно. $D = 0$ байх ёстой.", "This makes the constant term zero. It is $D$ that must be zero.")],
             (f"$D = m^2 - 4(m + {k}) = m^2 - 4m - {4*k} = 0$. $(m {sg(-q)})(m {sg(-p)}) = 0$. $m = {p}$ эсвэл $m = {q}$.", f"$D = m^2 - 4(m + {k}) = m^2 - 4m - {4*k} = 0$. $(m {sg(-q)})(m {sg(-p)}) = 0$. $m = {p}$ or $m = {q}$."),
             ("Дискриминант нь $m$-ийн квадрат илэрхийлэл болно.", "The discriminant is a quadratic expression in $m$."), [f"Eq(discriminant(x**2 + ({s})*({z})*x + ({z}) + {k}, x), 0)" for z in (p, q)])


@G_.kind("modelling", 2, [(20, (15, 20, 25)), (30, (45, 50, 25)), (40, (90, 60, 80))])
def _(v, hs):
    M = v * v // 20
    n = [2 if h < M else 1 if h == M else 0 for h in hs]
    t = lambda q: m("(" + ",\\ ".join(map(str, q)) + ")")
    ch = lambda u, w: [w if z == u else z for z in n]
    return P(f"Дээш шидсэн бөмбөгийн өндөр $t$ секундийн дараа $h = {v}t - 5t^2$ метр. Бөмбөг ${hs[0]}$ м, ${hs[1]}$ м, ${hs[2]}$ м өндөрт тус бүр хэдэн удаа байх вэ? Гурван тоог энэ дарааллаар $(a,\\ b,\\ c)$ хэлбэрээр бичээрэй.", f"A ball is thrown up, and after $t$ seconds its height is $h = {v}t - 5t^2$ metres. How many times is it at each of the heights ${hs[0]}$ m, ${hs[1]}$ m, ${hs[2]}$ m? Write the three numbers in this order as $(a,\\ b,\\ c)$.",
             t(n), [o(t(ch(1, 2)), "top-twice", f"Хамгийн өндөр цэг буюу ${M}$ м-т бөмбөг нэг л удаа байна.", f"At the highest point, ${M}$ m, the ball is only once."),
                    o(t(ch(2, 1)), "way-down-missed", "Хамгийн өндөр цэгээс доогуур өндөрт бөмбөг өгсөхдөө ба буухдаа, хоёр удаа байна.", "Below the highest point the ball passes twice: going up and coming down."),
                    o(t(ch(0, 1)), "too-high", f"Бөмбөг ${M}$ м-ээс дээш гарахгүй.", f"The ball never gets higher than ${M}$ m.")],
             (f"$5t^2 - {v}t + h = 0$ тэгшитгэлд $D = {v*v} - 20h$. $h < {M}$ бол хоёр, $h = {M}$ бол нэг шийдтэй, $h > {M}$ бол бодит шийдгүй. Хариу нь {t(n)}.", f"For $5t^2 - {v}t + h = 0$, $D = {v*v} - 20h$. There are two solutions for $h < {M}$, one for $h = {M}$ and no real ones for $h > {M}$. The answer is {t(n)}."),
             ("Өндөр бүрд тэгшитгэл зохиогоод дискриминантын тэмдгийг хараарай.", "Write an equation for each height and look at the sign of its discriminant."), [f"Eq(count_roots(5*x**2 - {v}*x + {h}), {k})" for h, k in zip(hs, n)])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Өгүүлбэртэй бодлого", "Word problems"),
         ("Үл мэдэгдэхийг тэмдэглээд тэгшитгэл зохионо. Шийд бүр өгүүлбэрт тохирох эсэхийг шалгана.", "Name the unknown, write an equation and test each solution against the story."),
         ("Өгүүлбэрээс квадрат тэгшитгэл зохиож бодоод, тохирох шийдийг ялгах.", "Write a quadratic equation from a story, solve it and keep the solution that fits."),
         ("Сөрөг урт, сөрөг хугацаа зэрэг боломжгүй шийдийг хасна.", "Drop impossible solutions such as a negative length or time."))


@G.kind("modelling", 1, [(2, 100, 0), (2, 130, 1), (1, 85, 0)])
def _(d, S, odd):
    s = int((2 * S - d * d) ** 0.5)
    r = (s - d) // 2
    q = r + d
    assert r * r + q * q == S
    kind = (("тэгш", "even") if not odd else ("сондгой", "odd")) if d == 2 else ("", "")
    v = lambda a, b: m(f"{a},\\ {b}")
    a1, b1 = r - d, q - d
    return P(f"Дараалсан хоёр эерэг {kind[0]} бүхэл тооны квадратуудын нийлбэр ${S}$. Тоонуудыг олоорой.".replace("  ", " "), f"The squares of two consecutive positive {kind[1]} {'numbers' if d == 2 else 'integers'} add up to ${S}$. Find the numbers.".replace("  ", " "),
             v(r, q), [o(v(-q, -r), "does-not-fit", "Энэ хос тэгшитгэлийг хангах ч тоонууд эерэг байх ёстой.", "This pair satisfies the equation, but the numbers must be positive."),
                       o(v(a1, b1), "slip", f"Эдгээр тооны квадратуудын нийлбэр ${a1*a1 + b1*b1}$.", f"The squares of these numbers add up to ${a1*a1 + b1*b1}$."),
                       o(v(r * r, q * q), "not-rooted", "Эдгээр нь тоонуудын квадратууд. Тоонууд нь өөрсдөө хэд вэ?", "These are the squares of the numbers. What are the numbers themselves?")],
             (f"$n^2 + (n + {d})^2 = {S}$, $n^2 {sg(d)}n - {(S - d*d)//2} = 0$, $(n - {r})(n + {q}) = 0$. Эерэг шийд нь $n = {r}$, дараагийнх нь ${q}$.".replace("+ 1n", "+ n"), f"$n^2 + (n + {d})^2 = {S}$, $n^2 {sg(d)}n - {(S - d*d)//2} = 0$, $(n - {r})(n + {q}) = 0$. The positive solution is $n = {r}$, and the next number is ${q}$.".replace("+ 1n", "+ n")),
             (f"Бага тоог $n$ гэвэл нөгөө нь $n + {d}$.", f"If the smaller number is $n$, the other is $n + {d}$."), [f"Eq({r}**2 + {q}**2, {S})", f"Eq({q} - {r}, {d})"])


@G.kind("figure", 2, [(1, 1, 111), (3, 1, 131), (0, 2, 123)])
def _(e, t, S):
    D_ = e * e - 4 * (t - S)
    s = int(D_ ** 0.5)
    n = (s - e) // 2
    assert n * (n + e) + t == S
    regs, x0 = [], 0
    for i in (1, 2, 3):
        regs.append([(x0, 0), (x0 + i + e, 0), (x0 + i + e, i), (x0, i)] if t == 0 else [(x0, 0), (x0 + i + e, 0), (x0 + i + e, i), (x0 + 1, i), (x0 + 1, i + t), (x0, i + t), (x0, i)])
        x0 += i + e + 1
    f = lambda k: k * (k + e) + t
    fm = f"n(n + {e}) + {t}" if e else f"n^2 + {t}"
    return P(f"Адил квадратуудаар дараалсан дүрс угсарчээ. Зурагт $1$, $2$, $3$ дугаар дүрс байна. Дүрс бүр нэг ижил дүрмээр томорно. Хэддүгээр дүрсэд яг ${S}$ квадрат орох вэ?", f"Figures are built from equal squares. The picture shows figures $1$, $2$ and $3$, and they keep growing by the same rule. What is the number of the figure that has exactly ${S}$ squares?",
             m(n), [o(m(-n - e) if e else m(f"\\pm {n}"), "does-not-fit", "Дүрсийн дугаар сөрөг байж болохгүй.", "The number of a figure cannot be negative."),
                    o(m(n + 1), "off-by-one", f"Энэ дугаартай дүрсэд ${f(n+1)}$ квадрат орно.", f"The figure with this number has ${f(n+1)}$ squares."),
                    o(m(n - 1), "off-by-one", f"Энэ дугаартай дүрсэд ${f(n-1)}$ квадрат орно.", f"The figure with this number has ${f(n-1)}$ squares.")],
             (f"$n$ дугаар дүрсэд ${fm}$ квадрат орно. ${fm} = {S}$, ${pol([1, e, t - S], 'n')} = 0$. Эерэг шийд нь $n = {n}$.", f"Figure $n$ has ${fm}$ squares. ${fm} = {S}$, ${pol([1, e, t - S], 'n')} = 0$. The positive solution is $n = {n}$."),
             ("Дүрс бүрийг тэгш өнцөгт ба дээр нь тавьсан квадратууд гэж хараарай.", "See each figure as a rectangle with extra squares on top."), [f"Eq({n}*({n} + {e}) + {t}, {S})"] + [f"Eq({i}*({i} + {e}) + {t}, {f(i)})" for i in (1, 2, 3)],
             fig=plane(x=(-1, x0), y=(-1, 6), regions=regs, paths=[g + [g[0]] for g in regs], bare=True))


@G.kind("figure", 2, [(20, 12, 2), (24, 16, 4), (15, 11, 3)])
def _(L, W_, x):
    S = (L - x) * (W_ - x)
    a, b = 0.36 * L, 0.42 * W_
    k = x
    pts = {"A": (0, 0), "B": (L, 0), "C": (L, W_), "D": (0, W_), "e": (a, 0), "f": (a + k, 0), "g": (a + k, W_), "h": (a, W_), "p": (0, b), "q": (L, b), "r": (L, b + k), "s": (0, b + k),
           "u": (a, b), "v": (a + k, b), "w": (a + k, b + k), "z": (a, b + k)}
    beds = [polygon(*t, fill=True) for t in (("A", "e", "u", "p"), ("f", "B", "q", "v"), ("w", "r", "C", "g"), ("s", "z", "h", "D"))]
    fig = geo_fig(pts, [*beds, seg("A", "B"), seg("B", "C"), seg("C", "D", None), seg("D", "A", None), seg("h", "g", "x"), seg("q", "r", "x")], height=170)
    path = L * W_ - S
    return P(f"Урт нь ${L}$ м, өргөн нь ${W_}$ м тэгш өнцөгт цэцэрлэгийг ижил $x$ метр өргөнтэй хоёр зам огтолж байна. Будсан хэсэг нь зүлэг, талбай нь ${S}$ м². $x$-ийг олоорой.", f"A rectangular garden ${L}$ m long and ${W_}$ m wide is crossed by two paths of the same width, $x$ metres. The shaded part is grass, with an area of ${S}$ m². Find $x$.",
             m(x), [o(m(L + W_ - x), "does-not-fit", "Энэ нь тэгшитгэлийн нөгөө шийд. Зам цэцэрлэгээс өргөн байж болохгүй.", "That is the other solution. A path cannot be wider than the garden."),
                    o(m(path), "not-asked", "Энэ нь замуудын нийт талбай.", "That is the total area of the paths."),
                    o(m(rat(Q(path, L + W_))), "overlap-ignored", "Хоёр зам огтлолцсон квадратыг хоёр удаа хасжээ.", "The square where the paths cross was subtracted twice.")],
             (f"Замуудыг ирмэг рүү нь шахвал зүлэг $({L} - x)({W_} - x) = {S}$ болно. ${pol([1, -L - W_, path])} = 0$, $x = {x}$ эсвэл $x = {L + W_ - x}$. Зөвхөн $x = {x}$ тохирно.", f"Slide the paths to the edges: the grass is $({L} - x)({W_} - x) = {S}$. ${pol([1, -L - W_, path])} = 0$, so $x = {x}$ or $x = {L + W_ - x}$. Only $x = {x}$ fits."),
             ("Замуудыг цэцэрлэгийн зах руу шилжүүлж төсөөлөөрэй. Зүлэг ямар хэмжээтэй болох вэ?", "Imagine the paths moved to the edges of the garden. What size is the grass then?"), zero([1, -L - W_, L * W_ - S], x, L + W_ - x) + [f"{x} < {W_}"], fig=fig)


@G.kind("modelling", 2, [(50,), (40,), (60,)])
def _(v):
    d = v * v // 100 + 3 * v // 10
    assert 100 * d == v * v + 30 * v
    kmh = lambda t: (f"${t}$ км/ц", f"${t}$ km/h")
    return P(f"Сургалтад хэрэглэдэг ойролцоо дүрмээр $v$ км/ц хурдтай явж буй машин аюул хармагцаа бүрэн зогсох хүртлээ $\\frac{{v^2}}{{100}} + \\frac{{3v}}{{10}}$ метр явна. Машин ${d}$ м яваад зогссон бол хурд нь ямар байсан бэ?", f"By a rule of thumb used in driving lessons, a car going at $v$ km/h travels $\\frac{{v^2}}{{100}} + \\frac{{3v}}{{10}}$ metres from the moment the driver sees a danger until it stops. A car travelled ${d}$ m before it stopped. What was its speed?",
             kmh(v), [o(kmh(-v - 30), "does-not-fit", "Энэ тоо тэгшитгэлийг хангах ч хурд сөрөг байж болохгүй.", "This number satisfies the equation, but a speed cannot be negative."),
                      o(kmh(v + 30), "solution-signs", "Сөрөг шийдийн тэмдгийг хаяжээ. Эерэг шийдийг тусад нь олоорой.", "The sign of the negative solution was dropped. Find the positive solution separately."),
                      o(kmh(v // 10 * 3), "not-asked", "Энэ нь $\\frac{3v}{10}$ буюу тоормос гишгэхээс өмнө явсан зам, метрээр.", "That is $\\frac{3v}{10}$, the distance in metres before the brakes are used.")],
             (f"$\\frac{{v^2}}{{100}} + \\frac{{3v}}{{10}} = {d}$. $100$-аар үржүүлбэл ${pol([1, 30, -100*d], 'v')} = 0$, $(v - {v})(v + {v+30}) = 0$. Хурд эерэг тул $v = {v}$.", f"$\\frac{{v^2}}{{100}} + \\frac{{3v}}{{10}} = {d}$. Multiply by $100$: ${pol([1, 30, -100*d], 'v')} = 0$, $(v - {v})(v + {v+30}) = 0$. A speed is positive, so $v = {v}$."),
             ("Хоёр талыг $100$-аар үржүүлж бутархайгүй болгоорой.", "Multiply both sides by $100$ to clear the fractions."), [f"Eq(Rational({v}**2, 100) + Rational(3*{v}, 10), {d})"])


@G.kind("modelling", 3, [(20, 1), (30, 2), (25, 1)])
def _(v, d):
    t = Q(v + 5 * d, 10)
    f = lambda x: v * x - 5 * x * x
    assert d < t < Q(v, 5) and f(t) == f(t - d)
    n = lambda q: m(rat_dec(float(q)))
    H = rat_dec(float(f(t)))
    return P(f"Нэгдүгээр бөмбөгийг дээш шидэхэд $t$ секундийн дараа өндөр нь ${v}t - 5t^2$ метр байв. Нэгдүгээр бөмбөгийг шидсэнээс ${d}$ секундийн дараа хоёр дахь бөмбөгийг мөн тэр газраас адил хурдаар шиджээ. Нэгдүгээрийг шидсэнээс хойш хэдэн секундийн дараа хоёр бөмбөг ижил өндөрт байх вэ?", f"A first ball is thrown up, and after $t$ seconds its height is ${v}t - 5t^2$ metres. A second ball is thrown ${d}$ s later from the same place in exactly the same way. How many seconds after the first throw are the two balls at the same height?",
             n(t), [o(n(t - d), "other-start", "Энэ нь хоёр дахь бөмбөгийг шидсэнээс хойших хугацаа.", "That is the time since the second throw."),
                    o(n(Q(v, 10)), "highest-moment", "Энэ үед нэгдүгээр бөмбөг хамгийн өндөрт байна. Хоёр дахь нь доор байна.", "At this moment the first ball is at its highest. The second is lower."),
                    o(n(Q(v, 5)), "landing", "Энэ үед нэгдүгээр бөмбөг газардана.", "At this moment the first ball lands.")],
             (f"Нэгдүгээр бөмбөг $t$, хоёр дахь нь $t - {d}$ секунд ниссэн. ${v}t - 5t^2 = {v}(t - {d}) - 5(t - {d})^2$. Хаалтыг нээж хялбарчилбал ${10*d}t = {v*d + 5*d*d}$, $t = {rat_dec(float(t))}$.", f"The first ball has flown for $t$ seconds and the second for $t - {d}$. ${v}t - 5t^2 = {v}(t - {d}) - 5(t - {d})^2$. Expanding and simplifying gives ${10*d}t = {v*d + 5*d*d}$, $t = {rat_dec(float(t))}$."),
             (f"Хоёр дахь бөмбөгийн өндрийг $t - {d}$ орлуулж бичээрэй.", f"Write the height of the second ball by substituting $t - {d}$."), [f"Eq({v}*Rational({t.p},{t.q}) - 5*Rational({t.p},{t.q})**2, {v}*(Rational({t.p},{t.q}) - {d}) - 5*(Rational({t.p},{t.q}) - {d})**2)"])


@G.kind("modelling", 3, [(240, 2, 4, 12), (180, 3, 2, 18), (300, 5, 3, 25)])
def _(C_, d, e, n):
    p = C_ // n
    assert n * p == C_ == (n - d) * (p + e)
    b = Q(-d)
    c = -Q(C_ * d, e)
    return P(f"Хэсэг найз нөхөд ${C_}\\,000$ ₮-өөр автобус хөлсөлж, мөнгийг тэнцүү хуваахаар болжээ. Гэвч ${d}$ хүн явж чадахгүй болсон тул үлдсэн хүн бүр төлөх ёстойгоосоо ${e}000$ ₮ илүү төлөв. Анх хэдэн хүн явахаар байсан бэ?", f"A group of friends hired a bus for ${C_}\\,000$ ₮ and planned to share the cost equally. Then ${d}$ of them could not come, so each of the others paid ${e}000$ ₮ more than planned. How many people were in the group at first?",
             m(n), [o(m(n - d), "not-asked", "Энэ нь явсан хүний тоо. Анхны тоог асууж байна.", "That is how many people went. The number at first is asked."),
                    o(m(-(n - d)), "does-not-fit", "Энэ тоо тэгшитгэлийг хангах ч хүний тоо сөрөг байж болохгүй.", "This number satisfies the equation, but a number of people cannot be negative."),
                    o(m(p), "not-asked", "Энэ нь хүн бүрийн анх төлөх байсан мөнгө, мянган төгрөгөөр.", "That is what each person was to pay at first, in thousands of tugriks.")],
             (f"Анх $n$ хүн тус бүр $p$ мянган төгрөг төлөх байв: $np = {C_}$, $(n - {d})(p + {e}) = {C_}$. Хаалтыг нээвэл ${e}n - {d}p = {d*e}$, эндээс $p$-г олж орлуулбал ${pol([1, b, c], 'n')} = 0$. Эерэг шийд нь $n = {n}$.", f"At first $n$ people were to pay $p$ thousand tugriks each: $np = {C_}$, $(n - {d})(p + {e}) = {C_}$. Expanding gives ${e}n - {d}p = {d*e}$. Express $p$ and substitute: ${pol([1, b, c], 'n')} = 0$. The positive solution is $n = {n}$."),
             ("Хүний тоог $n$, нэг хүний төлөх мөнгийг $p$ гээд хоёр үржвэр бичээрэй.", "Call the number of people $n$ and the share of one person $p$, and write two products."), [f"Eq({n}*Rational({C_}, {n}), {C_})", f"Eq(({n} - {d})*(Rational({C_}, {n}) + {e}), {C_})", f"Eq({n}**2 + ({b})*{n} + ({c}), 0)"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Бүтцийг ашиглах", "Using structure"),
         ("Тооцоо хийхээс өмнө тэгшитгэлийн бүтцийг хараарай.", "Look at the structure before you calculate."),
         ("Орлуулга, тэгш хэм, үржигдэхүүн хэлбэрийг хослуулж олон алхамтай бодлого бодох.", "Combine substitution, symmetry and factored form in problems with several steps."),
         ("Давтагдсан илэрхийллийг нэг тоо гэж үзэх, эсвэл шийдийг таагаад шалгах нь тооцоог богиносгоно.", "Treating a repeated expression as one number, or spotting a solution, shortens the work."))


@H.kind("multi-step", 2, [(1, -2027), (1, 2024), (-1, -499)])
def _(r, s):
    cs = (1, -(r + s), r * s)
    t = f"1 {sg(cs[1])} {sg(cs[2])}" if r == 1 else f"1 {sg(-cs[1])} {sg(cs[2])}"
    return P(f"${pol(cs)} = 0$ тэгшитгэлийн бүх шийдийг дискриминант бодохгүйгээр олоорой.", f"Find all solutions of ${pol(cs)} = 0$ without working out the discriminant.",
             roots(r, s), [(roots(-r, -s), "solution-signs"), (roots(r), "solution-missing"), (roots(s), "solution-missing")],
             (f"$x = {r}$ орлуулбал ${t} = 0$ тул энэ шийд. Нөгөө үржигдэхүүн нь ${lin(1, -s)}$: $({lin(1, -r)})({lin(1, -s)}) = 0$. Нөгөө шийд нь $x = {s}$.", f"Substituting $x = {r}$ gives ${t} = 0$, so it is a solution. The other factor is ${lin(1, -s)}$: $({lin(1, -r)})({lin(1, -s)}) = 0$. The other solution is $x = {s}$."),
             ("$x = 1$ ба $x = -1$ утгыг орлуулж үзээрэй.", "Try $x = 1$ and $x = -1$."), zero(cs, r, s))


@H.kind("multi-step", 2, [((1, -1), 2, 3), ((1, 2), -1, 6), ((2, -1), 1, 7)])
def _(u, p, q):
    a, b = u
    U = lin(a, b)
    f = lambda t: Q(t - b, a)
    S, R_ = -(p + q), p * q
    mid = f"{'-' if S < 0 else '+'} {abs(S)}"
    e = f"({U})^2 {mid}({U}) {sg(R_)}"
    return P(f"${e} = 0$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of ${e} = 0$.",
             roots(f(p), f(q)), [o(roots(p, q), "stopped-early", f"Эдгээр нь ${U}$ илэрхийллийн утгууд. $x$-ийг олох үлджээ.", f"These are the values of ${U}$. You still have to find $x$."),
                                 (roots(f(p)), "solution-missing"), (roots(-f(p), -f(q)), "solution-signs")],
             (f"$u = {U}$ гэвэл ${pol([1, S, R_], 'u')} = 0$, $u = {p}$ эсвэл $u = {q}$. ${U} = {p}$ бол $x = {f(p)}$, ${U} = {q}$ бол $x = {f(q)}$.", f"Let $u = {U}$: ${pol([1, S, R_], 'u')} = 0$, so $u = {p}$ or $u = {q}$. ${U} = {p}$ gives $x = {f(p)}$, and ${U} = {q}$ gives $x = {f(q)}$."),
             ("Давтагдаж байгаа хаалтыг нэг үсгээр тэмдэглээрэй.", "Use one letter for the bracket that repeats."), zero([a * a, 2 * a * b + S * a, b * b + S * b + R_], f(p), f(q)))


@H.kind("reverse", 2, [((1, -2, -8), -2), ((1, 3, -10), 3), ((2, -12, 10), -1)])
def _(g, a):
    k = Q(a, g[0])
    b, c = g[1] * k, g[2] * k
    e = f"{pol((a, b, 0))} + c"
    wr = [o(m(g[2]), "copied", "Сул гишүүн нь мөн бусад коэффициентийн адил өөрчлөгдөнө.", "The constant term changes in the same way as the other coefficients."), o(m(-c), "sign-lost", "Тооны хэмжээ зөв, тэмдэг нь эсрэг байна.", "The size is right but the sign is reversed."), o(m(g[2] + a), "added-not-multiplied", "Коэффициентүүд нэмэгдээгүй, нэг ижил тоогоор үржигдсэн.", "The coefficients were multiplied by one number, not increased by it."), o(m(2 * c), "slip", "$x^2$-ын коэффициент хэд дахин өөрчлөгдсөнийг дахин олоорой.", "Find again by what factor the coefficient of $x^2$ changed.")]
    return P(f"$y = {pol(g)}$ ба $y = {e}$ параболууд $x$ тэнхлэгийг ижил хоёр цэгт огтолно. $c$-г олоорой.", f"The parabolas $y = {pol(g)}$ and $y = {e}$ cross the $x$-axis at the same two points. Find $c$.",
             m(c), wr, (f"Огтлолцох цэгүүд ижил тул үржигдэхүүнүүд нь ижил, зөвхөн өмнөх тоо нь ялгаатай. Эхний функцийг ${rat(k)}$ тоогоор үржүүлбэл хоёр дахь нь гарна: $c = {par(k)} \\cdot {par(g[2])} = {c}$.", f"The crossings are the same, so the factors are the same and only the number in front differs. Multiplying the first function by ${rat(k)}$ gives the second: $c = {par(k)} \\cdot {par(g[2])} = {c}$."),
             ("Хоёр функцийг үржигдэхүүн хэлбэрээр бичвэл юугаараа ялгаатай вэ?", "Write both functions in factored form. How do they differ?"), [same(f"Rational({k.p},{k.q})*({sy(g)})", sy((a, b, c))), f"discriminant({sy(g)}, x) > 0"])


@H.kind("multi-step", 3, [(-3, -1, 2, 5), (5, -2, 3, -1), (-4, 1, 5, 2)])
def _(b, c, k, e):
    v = -k * c + e
    ex = f"{pol([k, k * b, e], 't')}"
    return P(f"$t$ тоо нь ${pol([1, b, c])} = 0$ тэгшитгэлийн шийд. ${ex}$ илэрхийллийн утгыг олоорой.", f"The number $t$ is a solution of ${pol([1, b, c])} = 0$. Find the value of ${ex}$.",
             m(v), [o(m(k * c + e), "sign-lost", f"${pol([1, b, 0], 't')}$ нь ${c}$ биш, ${-c}$ байна.", f"${pol([1, b, 0], 't')}$ equals ${-c}$, not ${c}$."),
                    o(m(-c + e), "not-multiplied", f"${pol([1, b, 0], 't')}$ утгыг ${k}$ дахин авахаа мартжээ.", f"The value of ${pol([1, b, 0], 't')}$ was not multiplied by ${k}$."),
                    o(m(-k * c), "constant-lost", "Илэрхийллийн сул гишүүнийг орхижээ.", "The constant term of the expression was left out.")],
             (f"$t$ шийд тул ${pol([1, b, 0], 't')} = {-c}$. ${ex} = {k}({pol([1, b, 0], 't')}) {sg(e)} = {k} \\cdot {par(-c)} {sg(e)} = {v}$.", f"Since $t$ is a solution, ${pol([1, b, 0], 't')} = {-c}$. ${ex} = {k}({pol([1, b, 0], 't')}) {sg(e)} = {k} \\cdot {par(-c)} {sg(e)} = {v}$."),
             (f"$t$-г олох хэрэггүй. ${pol([1, b, 0], 't')}$ хэдтэй тэнцүү вэ?", f"You do not need to find $t$. What is ${pol([1, b, 0], 't')}$?"), [f"Eq(simplify(expand(({sy([k, k*b, e])}).subs(x, z))), {v})".replace("z", f"((-({b}) + sqrt({b*b - 4*c}))/2)")])


@H.kind("reverse", 3, [(-6, 11, 4), (10, 7, 6), (-8, 3, 2)])
def _(b, c, d):
    h = -b // 2
    a = h - d // 2
    return P(f"$f(x) = {pol([1, b, c])}$ бөгөөд $f(a) = f(a + {d})$. $a$-г олоорой.", f"$f(x) = {pol([1, b, c])}$ and $f(a) = f(a + {d})$. Find $a$.",
             m(a), [o(m(a + d), "other-point", f"Энэ нь $a + {d}$.", f"That is $a + {d}$."), o(m(h), "axis-value", "Энэ нь тэгш хэмийн тэнхлэгийн $x$.", "That is the $x$ of the axis of symmetry."),
                    o(m(h - d), "not-halved", f"${d}$ нь хоёр тооны хоорондох зай. Тэнхлэг хүртэлх зай нь түүний хагас.", f"${d}$ is the distance between the two numbers. The distance to the axis is half of it.")],
             (f"Утга нь тэнцүү тул $a$ ба $a + {d}$ нь $x = {h}$ тэнхлэгийн хоёр талд ижил зайтай. Иймд $a = {h} - {d // 2} = {a}$.", f"The values are equal, so $a$ and $a + {d}$ are equally far from the axis $x = {h}$. So $a = {h} - {d // 2} = {a}$."),
             ("Функцийн утга хоёр цэгт тэнцүү байвал тэдгээр цэг хаана байрлах вэ?", "Where do two points lie when the function has equal values there?"), [f"Eq(({sy([1, b, c])}).subs(x, {a}), ({sy([1, b, c])}).subs(x, {a + d}))"])


@H.kind("multi-step", 3, [(-6, 7, 2), (4, 1, 3), (-10, 20, 5)])
def _(b, c, d):
    h = -b // 2
    assert h * h - d == c
    v = 2 * (h * h + d)
    return P(f"${pol([1, b, c])} = 0$ тэгшитгэлийн шийдүүд $p$ ба $q$. $p^2 + q^2$ нийлбэрийг олоорой.", f"The solutions of ${pol([1, b, c])} = 0$ are $p$ and $q$. Find $p^2 + q^2$.",
             m(v), [o(m(b * b), "square-of-sum", "Энэ нь $(p + q)^2$. Түүнд $2pq$ илүү орсон байна.", "That is $(p + q)^2$, which contains an extra $2pq$."),
                    o(m(b * b - c), "product-once", "$(p + q)^2$-аас $pq$-г нэг удаа хасжээ. Хоёр удаа хасах ёстой.", "$pq$ was subtracted from $(p + q)^2$ once. It must be subtracted twice."),
                    o(m(2 * h * h), "root-part-lost", "Язгууртай хэсгийн квадратыг орхижээ.", "The square of the part with the root was left out.")],
             (f"$(x {sg(-h)})^2 = {d}$, $x = {h} \\pm \\sqrt{{{d}}}$. Хоёр шийдийн квадратыг нэмэхэд язгууртай гишүүд хасагдана: $2 \\cdot ({h*h} + {d}) = {v}$.", f"$(x {sg(-h)})^2 = {d}$, $x = {h} \\pm \\sqrt{{{d}}}$. When the squares of the two solutions are added, the terms with a root cancel: $2 \\cdot ({h*h} + {d}) = {v}$."),
             ("Шийдүүдийг язгууртай нь бичээд квадратуудыг нь нэмээрэй.", "Write the solutions with the root and add their squares."), [f"Eq(expand(({h} + sqrt({d}))**2 + ({h} - sqrt({d}))**2), {v})"] + zero([1, b, c], f"{h} + sqrt({d})", f"{h} - sqrt({d})"))


@H.kind("figure", 3, [(8, 2), (3, 1), (15, 3)])
def _(c, t):
    assert c - t * t == 2 * t
    f = lambda x: c - x * x
    xr = (-5, 5) if c > 3 else (-3, 3)
    pts = {"A": (-t, 0), "B": (t, 0), "C": (t, 2 * t), "D": (-t, 2 * t), "V": (0, c), "l": (xr[0], 0), "r": (xr[1], 0), "o": (0, 0), "u": (0, c * 1.12)}
    n = 24
    R_ = (c + c * 0.08) ** 0.5
    objs = [seg("l", "r"), seg("o", "u", dashed=True), polygon("A", "B", "C", "D", fill=True), seg("C", "D")]
    for i in range(n + 1):
        x = -R_ + 2 * R_ * i / n
        pts[f"q{i}"] = (x, f(x))
        if i:
            objs.append(seg(f"q{i-1}", f"q{i}"))
    fig = geo_fig(pts, objs, height=190)
    return P(f"Зурагт квадратын нэг тал $x$ тэнхлэг дээр, нөгөө хоёр орой нь $y = {c} - x^2$ парабол дээр байна. Квадратын талыг олоорой.", f"In the figure one side of a square lies on the $x$-axis and its other two vertices are on the parabola $y = {c} - x^2$. Find the side of the square.",
             m(2 * t), [o(m(t), "half-side", "Энэ нь $y$ тэнхлэгээс босоо тал хүртэлх зай. Тал нь хоёр дахин урт.", "That is the distance from the $y$-axis to a vertical side. The side is twice as long."),
                        o(m(4 * t * t), "not-asked", "Энэ нь квадратын талбай.", "That is the area of the square."),
                        o(m(-(c // t)), "does-not-fit", "Энэ нь тэгшитгэлийн сөрөг шийд. Урт сөрөг байж болохгүй.", "That is the negative solution of the equation. A length cannot be negative."),
                        o(m(c), "vertex-height", "Энэ нь параболын оройн өндөр.", "That is the height of the vertex of the parabola.")],
             (f"Баруун дээд орой нь $(t,\\ {c} - t^2)$ бол тал нь $2t$. $2t = {c} - t^2$, ${pol([1, 2, -c], 't')} = 0$. Эерэг шийд нь $t = {t}$, тал нь ${2*t}$.", f"If the upper right vertex is $(t,\\ {c} - t^2)$, the side is $2t$. $2t = {c} - t^2$, ${pol([1, 2, -c], 't')} = 0$. The positive solution is $t = {t}$, so the side is ${2*t}$."),
             ("Баруун дээд оройн $x$ координатыг $t$ гээд талыг хоёр янзаар илэрхийлээрэй.", "Let $t$ be the $x$-coordinate of the upper right vertex and write the side in two ways."), [f"Eq(2*{t}, {c} - {t}**2)", f"Eq(count_roots(x**2 + 2*x - {c}), 2)"], fig=fig)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Нэг санааг олж харвал тооцоо нь богино болно.", "Once you see the idea, the calculation is short."),
         ("Квадрат тэгшитгэлийн санаануудыг шинэ нөхцөлд хослуулан хэрэглэх.", "Combine the ideas of the unit in an unfamiliar situation."),
         ("Нөхцөлийг үржигдэхүүн, бүтэн квадрат эсвэл шинэ үсгээр бичиж үзнэ.", "Try writing the condition with factors, a perfect square or a new letter."))


@Z.kind("reverse", 4, [((2, 12), (4, 7), ("Солонго", "Solongo"), ("Ганаа", "Ganaa")), ((-2, 9), (-1, 4), ("Мишээл", "Misheel"), ("Очир", "Ochir")), ((-1, -20), (-2, -7), ("Нандин", "Nandin"), ("Баяр", "Bayar"))])
def _(u, v, A_, B_):
    c, s = u[0] * u[1], v[0] + v[1]
    d = int((s * s - 4 * c) ** 0.5)
    r, q = (s - d) // 2, (s + d) // 2
    assert d * d == s * s - 4 * c
    return P(f"Хоёр сурагч $x^2 + bx + c = 0$ хэлбэрийн нэг тэгшитгэлийг бодов. {A_[0]} $b$-г буруу хуулж авсан тул ${u[0]}$ ба ${u[1]}$, {B_[0]} $c$-г буруу хуулж авсан тул ${v[0]}$ ба ${v[1]}$ гэсэн шийд гаргажээ. Бусад бүх зүйл зөв. Анхны тэгшитгэлийн шийдүүдийг олоорой.", f"Two students solved the same equation of the form $x^2 + bx + c = 0$. {A_[1]} copied $b$ wrongly and got the solutions ${u[0]}$ and ${u[1]}$. {B_[1]} copied $c$ wrongly and got ${v[0]}$ and ${v[1]}$. Everything else was right. Find the solutions of the original equation.",
             roots(r, q), [o(roots(*v), "wrong-constant", f"Энэ хариу буруу $c$-ээс гарсан. Зөв $c$-г {A_[0]} хуулж авсан.", f"These come from the wrong $c$. {A_[1]} copied $c$ correctly."),
                           (roots(-r, -q), "solution-signs"),
                           o(roots(*u), "wrong-coefficient", f"Энэ хариу буруу $b$-ээс гарсан. Зөв $b$-г {B_[0]} хуулж авсан.", f"These come from the wrong $b$. {B_[1]} copied $b$ correctly.")],
             (f"$c$ зөв байсан тул $({lin(1, -u[0])})({lin(1, -u[1])})$ үржвэрээс $c = {c}$. $b$ зөв байсан тул $({lin(1, -v[0])})({lin(1, -v[1])})$ үржвэрээс $b = {-s}$. Анхны тэгшитгэл ${pol([1, -s, c])} = 0$, шийдүүд нь ${r}$ ба ${q}$.", f"$c$ was right, so the product $({lin(1, -u[0])})({lin(1, -u[1])})$ gives $c = {c}$. $b$ was right, so the product $({lin(1, -v[0])})({lin(1, -v[1])})$ gives $b = {-s}$. The original equation is ${pol([1, -s, c])} = 0$, with solutions ${r}$ and ${q}$."),
             ("Сурагч бүрийн тэгшитгэлийг шийдүүдээс нь сэргээгээд, аль коэффициент нь зөв болохыг хараарай.", "Rebuild each student's equation from its solutions and see what coefficient is right."), zero([1, -s, c], r, q) + [f"Eq(({u[0]})*({u[1]}), {c})", f"Eq(({v[0]}) + ({v[1]}), {s})"])


@Z.kind("multi-step", 4, [(3, -5), (-2, -4), (-6, 1)])
def _(a, b):
    e = f"x^2 + y^2 {sg(-2*a)}x {sg(-2*b)}y + {a*a + b*b}"
    return P(f"Бодит $x$ ба $y$ тоо ${e} = 0$ тэнцэтгэлийг хангана. $(x,\\ y)$-ийг олоорой.", f"The real numbers $x$ and $y$ satisfy ${e} = 0$. Find $(x,\\ y)$.",
             m(pt(a, b)), [o(m(pt(-a, -b)), "solution-signs", "Хаалт бүрийг тэгтэй тэнцүүлэхэд тэмдэг нь солигдоно.", "The signs change when each bracket is set equal to zero."),
                           o(m(pt(2 * a, 2 * b)), "not-halved", "Коэффициентүүдийг хагаслаагүй байна.", "The coefficients were not halved."),
                           o(m(pt(b, a)), "coordinates-swapped", "$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped.")],
             (f"$x$ ба $y$-ээр тус тусад нь бүтэн квадрат ялгавал $({lin(1, -a)})^2 + ({lin(1, -b, 'y')})^2 = 0$. Хоёр квадратын нийлбэр тэг тул хоёулаа тэг: $x = {a}$, $y = {b}$.", f"Complete the square for $x$ and for $y$: $({lin(1, -a)})^2 + ({lin(1, -b, 'y')})^2 = 0$. The sum of two squares is zero only when both are zero: $x = {a}$, $y = {b}$."),
             (f"${a*a + b*b} = {a*a} + {b*b}$ гэж хуваагаарай.", f"Use ${a*a + b*b} = {a*a} + {b*b}$."), [f"Eq(expand((x - ({a}))**2 + (y - ({b}))**2 - (x**2 + y**2 + ({-2*a})*x + ({-2*b})*y + {a*a + b*b})), 0)"])


@Z.kind("multi-step", 5, [(24, 1), (120, 2), (360, 3)])
def _(N, r):
    s = -3 - r
    u = r * r + 3 * r
    e = "x(x + 1)(x + 2)(x + 3)"
    assert r * (r + 1) * (r + 2) * (r + 3) == N and u * (u + 2) == N
    return P(f"${e} = {N}$ тэгшитгэлийн бүх бодит шийдийг олоорой.", f"Find all real solutions of ${e} = {N}$.",
             roots(r, s), [o(roots(r), "solution-missing", "Энэ шийд зөв. Гэхдээ дөрвөн сөрөг тооны үржвэр мөн эерэг байна.", "This solution is right. But a product of four negative numbers is positive too."),
                           o(roots(s), "solution-missing", "Энэ шийд зөв. Гэхдээ эерэг шийд бас бий.", "This solution is right. But there is a positive one too."),
                           (roots(-r, -s), "solution-signs"),],
             (f"Захын хоёр ба дундах хоёр үржигдэхүүнийг үржүүлбэл $x(x + 3) = x^2 + 3x$, $(x + 1)(x + 2) = x^2 + 3x + 2$. $u = x^2 + 3x$ гэвэл $u(u + 2) = {N}$, $u = {u}$ эсвэл $u = {-u-2}$. $x^2 + 3x = {u}$ бол $x = {r}$ эсвэл $x = {s}$. $x^2 + 3x = {-u-2}$ тэгшитгэл бодит шийдгүй.", f"Multiply the outer two and the inner two factors: $x(x + 3) = x^2 + 3x$, $(x + 1)(x + 2) = x^2 + 3x + 2$. With $u = x^2 + 3x$, $u(u + 2) = {N}$, so $u = {u}$ or $u = {-u-2}$. $x^2 + 3x = {u}$ gives $x = {r}$ or $x = {s}$. $x^2 + 3x = {-u-2}$ has no real solution."),
             ("Эхний үржигдэхүүнийг сүүлчийнхтэй, дундах хоёрыг хооронд нь үржүүлээрэй.", "Multiply the first factor by the last, and the middle two together."), [f"Eq({z}*({z}+1)*({z}+2)*({z}+3), {N})".replace("--", "") for z in (f"({r})", f"({s})")] + [f"Eq(count_roots(x*(x+1)*(x+2)*(x+3) - {N}), 2)"])


@Z.kind("reverse", 5, [(2,), (3,), (5,)])
def _(p):
    k = p - 1
    hi, lo = p + 3, 1 - p
    v = lambda *t: tuple(w.join(f"$m = {z}$" for z in t) for w in (" эсвэл ", " or "))
    return P(f"$x^2 - mx + m + {k} = 0$ тэгшитгэлийн хоёр шийд хоёулаа бүхэл тоо байх $m$-ийн бүх утгыг олоорой.", f"Find all values of $m$ for which both solutions of $x^2 - mx + m + {k} = 0$ are integers.",
             v(lo, hi), [o(v(hi), "solution-missing", f"Энэ утга зөв. Гэхдээ ${p}$ нь хоёр сөрөг тооны үржвэр ч байж болно.", f"This value is right. But ${p}$ can also be a product of two negative numbers."),
                         o(v(lo), "solution-missing", f"Энэ утга зөв. Гэхдээ ${p}$ нь хоёр эерэг тооны үржвэр ч байж болно.", f"This value is right. But ${p}$ can also be a product of two positive numbers."),
                         o(v(lo - 2, hi - 2), "shift-forgotten", "Нэг хасаад олсон тоонуудын нийлбэрийг авчээ. Шийдүүд нь тэдгээрээс тус бүр нэгээр их.", "The numbers were added before one was put back. Each solution is one greater.")],
             (f"Шийдүүд нь $r$, $s$ бол $r + s = m$, $rs = m + {k}$. Хасвал $rs - r - s = {k}$, $(r - 1)(s - 1) = {p}$. ${p} = 1 \\cdot {p} = (-1) \\cdot ({-p})$ тул шийдүүд нь $2$, ${p+1}$ эсвэл $0$, ${1-p}$. Иймд $m = {hi}$ эсвэл $m = {lo}$.", f"If the solutions are $r$ and $s$, then $r + s = m$ and $rs = m + {k}$. Subtract: $rs - r - s = {k}$, $(r - 1)(s - 1) = {p}$. Since ${p} = 1 \\cdot {p} = (-1) \\cdot ({-p})$, the solutions are $2$, ${p+1}$ or $0$, ${1-p}$. So $m = {hi}$ or $m = {lo}$."),
             ("$rs - (r + s)$ хэдтэй тэнцүү вэ? Хоёр талд $1$ нэмээд үржигдэхүүн болгон задлаарай.", "What is $rs - (r + s)$? Add $1$ to both sides and factor."), zero([1, -hi, hi + k], 2, p + 1) + zero([1, -lo, lo + k], 0, 1 - p) + [f"isprime({p})"])


PARTS = [A, B, C, D, E, G_, G, H, Z]
