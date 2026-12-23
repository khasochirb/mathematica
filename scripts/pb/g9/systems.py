# -*- coding: utf-8 -*-
"""Grade 9 · Linear inequalities in two variables and their systems.

Skill: test a point, draw and read a half-plane, find the region where several
inequalities hold, turn a story into constraints and pick the best corner.
What goes wrong: shading above whenever the sign is ">", not reversing the sign
after dividing by a negative, counting a dashed boundary as a solution, being
content when only one condition holds, "at least" written as "at most", and
using a crossing point that another condition forbids.
Can do it: writes the constraints of a real situation, finds the corners of the
region and says which plan is best and why.
"""
from bank_kit import F, P, Part, S, W, WHY, big, lin, par, plane, pt, rat, region, sg, table
from sympy import Rational as Q

UNIT, PREFIX = "inequalities-in-two-variables", "g9-si"
TITLE = ("Тэнцэтгэл бишийн систем", "Inequalities in Two Variables")
BLURB = ("Хоёр хувьсагчтай тэнцэтгэл бишийн шийдийг шалгах, шийдийн мужийг унших, өгүүлбэрээс нөхцөл бичих, мужийн орой дээр хамгийн сайн утгыг олох.",
         "Testing solutions of inequalities in two variables, reading solution regions, writing constraints from stories, and finding the best value at a corner.")
MASTERY = {
    "skill": ("Хоёр хувьсагчтай тэнцэтгэл биш ба тэдгээрийн системийн шийдийн мужийг олж, бодит нөхцөлийг системээр бичиж, хамгийн ашигтай хувилбарыг оройнуудаас олно.",
              "Find the solution region of inequalities in two variables and of their systems, write a real situation as a system, and find the best plan among the corners."),
    "mistakes": [
        ("$y$-ийг ганцааранг нь үлдээлгүйгээр $>$ тэмдгийг харж шулууны дээд талыг будах.", "Shading above the line because of a $>$ sign without getting $y$ alone."),
        ("Сөрөг тоонд хуваахдаа тэмдгийг эргүүлэхгүй орхих.", "Not reversing the sign when dividing by a negative."),
        ("Тасархай хилийн цэгийг шийдэд оруулах.", "Counting points of a dashed boundary as solutions."),
        ("Нэг нөхцөл биелэхэд системийн шийд гэж үзэх.", "Accepting a point that meets only one of the conditions."),
        ("«Дор хаяж», «хамгийн ихдээ» гэсэн үгийг эсрэгээр нь бичих.", "Writing “at least” as “at most” and the other way round."),
        ("Бусад нөхцөлийг зөрчсөн огтлолцлыг орой гэж авах.", "Taking a crossing point as a corner although another condition forbids it."),
    ],
    "canDo": ("Бодит байдлын нөхцөлүүдийг системээр бичиж, мужийн оройнуудыг олж, хамгийн сайн хувилбарыг үндэслэлтэй сонгоно.",
              "Write the conditions of a real situation as a system, find the corners of the region and justify the best plan."),
}
WHY.update({
    "sign-not-flipped": ("Сөрөг тоонд хуваахад тэмдэг эргэнэ.", "Dividing by a negative reverses the sign."),
    "wrong-side": ("Нөгөө тал нь шийд. Нэг цэг орлуулж шалгаарай.", "The solutions are on the other side. Test one point."),
    "boundary": ("Хилийн цэг шийдэд орох эсэхийг шалгаарай.", "Check whether the boundary counts."),
    "swap-xy": ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped."),
    "sign-lost": ("Тэмдэг алдагдсан байна.", "A sign was lost."),
    "one-condition": ("Бүх нөхцөл зэрэг биелэх ёстой.", "All the conditions must hold together."),
    "at-least-at-most": ("«Багагүй» ба «ихгүй» гэсэн утгыг сольжээ.", "“At least” and “at most” are swapped."),
    "swap-coefficients": ("Коэффициентуудыг сольжээ.", "The coefficients are swapped."),
    "fake-corner": ("Энэ цэг өөр нэг нөхцөлийг зөрчинө.", "This point breaks another condition."),
    "partial-answer": ("Энэ нь завсрын хариу. Асуултыг дахин уншаарай.", "That is a halfway result. Read the question again."),
    "wrong-line": ("Хилийн шулууны тэгшитгэл буруу байна.", "The equation of the boundary line is wrong."),
    "wrong-count": ("Нэг бүрчлэн дахин тоолоорой.", "List them one by one and count again."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "not-best": ("Өөр оройд үүнээс сайн утга гарна.", "Another corner gives a better value."),
    "wrong-reason": ("Энэ нь зөв үндэслэл биш.", "That is not the right reason."),
    "missing-coefficient": ("Нэг бүрд орох хэмжээг тооцоогүй байна.", "The amount for each one was left out."),
})
LE, GE = "\\le", "\\ge"
FLIP = {"<": ">", ">": "<", LE: GE, GE: LE}
PY = {"<": "<", ">": ">", LE: "<=", GE: ">="}
SOFT = {"<": LE, ">": GE, LE: "<", GE: ">"}
YES, NO = ("Тийм", "yes"), ("Үгүй", "no")


def ex(a, b):
    """ax + by as a textbook prints it."""
    t = lin(a, 0) if a else ""
    v = lin(abs(b), 0, "y") if b else ""
    if not a:
        return lin(b, 0, "y")
    return t if not b else f"{t} {'-' if b < 0 else '+'} {v}"


def iq(a, b, s, c):
    return f"{ex(a, b)} {s} {rat(c)}"


def past(up):
    """Feedback for a value that works but is not the largest (up) or the smallest one."""
    return (f"Энэ утга тохирно, гэхдээ үүнээс {'их' if up else 'бага'} утга бас тохирно.", f"This value works, but a {'larger' if up else 'smaller'} one works too.")


def yq(m, s, b):
    return f"y {s} {lin(m, b)}"


def two(p):
    return p if isinstance(p, tuple) else (p, p)


def j2(w, t):
    """A word pair with something after it."""
    t = two(t)
    return (f"{w[0]}, {t[0]}", f"{w[1]}, {t[1]}")


def ok(a, b, s, c, x, y):
    """Does (x, y) satisfy ax + by (s) c?"""
    v = a * x + b * y - c
    return {"<": v < 0, ">": v > 0, LE: v <= 0, GE: v >= 0}[s]


def chk(a, b, s, c, x, y, want=True):
    t = f"{S(a)}*({S(x)}) + {S(b)}*({S(y)}) {PY[s]} {S(c)}"
    assert bool(ok(a, b, s, c, x, y)) == want, (t, want)
    return t if want else f"Not({t})"


def on(a, b, c, x, y):
    return f"Eq({S(a)}*({S(x)}) + {S(b)}*({S(y)}), {S(c)})"


def show(ineqs, x=(-6, 6), y=(-6, 6), shade=True, solid=None, **kw):
    """The solution region of [(a, b, s, c), …] with its boundaries, dashed when they are left out."""
    lines, vert = [], []
    for a, b, s, c in ineqs:
        d = s in "<>" if solid is None else not solid
        if b:
            lines.append((-Q(a) / b, Q(c) / b, None, d))
        else:
            vert.append(dict(x=float(Q(c) / a), **({"dashed": True} if d else {})))
    r = [region(x, y, [(a, b, c) if s in ("<", LE) else (-a, -b, -c) for a, b, s, c in ineqs])] if shade else None
    return plane(x=x, y=y, lines=lines, **({"verticals": vert} if vert else {}), **({"regions": r} if r else {}), **kw)


def cross(p, q):
    """Where a1x + b1y = c1 meets a2x + b2y = c2."""
    (a, b, c), (d, e, f) = p, q
    D = Q(a * e - b * d)
    return (c * e - b * f) / D, (a * f - c * d) / D


def pts(ps):
    return "$" + ",\\ ".join(pt(*p) for p in ps) + "$"


def money(v):
    return (f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Цэг шийд мөн үү?", "Is the point a solution?"),
         ("Цэгийн координатыг орлуулж, гарсан тэнцэтгэл биш үнэн эсэхийг шалгана.", "Substitute the coordinates and check whether the inequality is true."),
         ("Хос тоо хоёр хувьсагчтай тэнцэтгэл бишийг хангах эсэхийг шалгах.", "Check whether a pair satisfies an inequality in two variables."),
         ("Эхний тоог $x$-ийн, хоёр дахийг $y$-ийн оронд тавина.", "Put the first number in place of $x$ and the second in place of $y$."))


@A.kind("direct", 1, [((3, -1), (2, -3, GE, 9)), ((4, 5), (5, -2, "<", 10)), ((-2, 4), (3, 2, ">", 1))])
def _(p, q):
    a, b, s, c = q
    v = a * p[0] + b * p[1]
    t = ok(*q, *p)
    G, H_ = (YES, NO) if t else (NO, YES)
    f = lambda w, n: j2(w, (f"зүүн тал ${n}$", f"the left side is ${n}$"))
    return P(f"${pt(*p)}$ цэг ${iq(*q)}$ тэнцэтгэл бишийн шийд мөн үү? Зүүн талын утгыг бичээрэй.", f"Is ${pt(*p)}$ a solution of ${iq(*q)}$? Write the value of the left side.",
             f(G, v), [(f(H_, v), "boundary" if v == c else "wrong-side", ("Гарсан тоог баруун талтай дахин жишээрэй.", "Compare the number with the right side again.")), (f(NO if G == YES else YES, a * p[1] + b * p[0]), "swap-xy"), (f(H_, a * p[0] - b * p[1]), "sign-lost"), (f(G, v + 1), "arith")],
             (f"${a} \\cdot {par(p[0])} {sg(b)} \\cdot {par(p[1])} = {v}$. ${v} {s} {c}$ нь {'үнэн' if t else 'худал'}.", f"${a} \\cdot {par(p[0])} {sg(b)} \\cdot {par(p[1])} = {v}$. ${v} {s} {c}$ is {'true' if t else 'false'}."),
             ("Сөрөг тоог хаалттай орлуулаарай.", "Substitute negative numbers in brackets."), [chk(*q, *p, want=t), on(a, b, v, *p)])


@A.kind("figure", 1, [((2, 1, LE, 6), [(1, 3), (4, 1), (-2, 5), (3, 2)]), ((1, -1, ">", 2), [(1, 4), (2, -3), (3, 1), (5, 1)]), ((1, 2, GE, 4), [(-3, 2), (4, 0), (2, 3), (1, 1)])])
def _(q, ps):
    L = "ABCD"
    good = [L[i] for i, p in enumerate(ps) if ok(*q, *p)]
    bad = [c for c in L if c not in good]
    edge = [L[i] for i, p in enumerate(ps) if q[0] * p[0] + q[1] * p[1] == q[3]]
    f = lambda t: f"${',\\ '.join(sorted(t))}$"
    w = [(f(bad), "wrong-side"), (f(good[:1]), "wrong-count", ("Бүх цэгийг шалгаарай.", "Check every point."))]
    if edge:
        w.insert(1, (f([c for c in good if c not in edge] if edge[0] in good else good + edge), "boundary"))
    w += [(f(good + bad[:1]), "wrong-count", ("Нэг илүү цэг орсон байна.", "One point too many.")), (f(L), "wrong-count", ("Бүх цэг хангахгүй.", "Not every point works."))]
    vals = ", ".join(str(q[0] * x + q[1] * y) for x, y in ps)
    return P(f"$A$, $B$, $C$, $D$ цэгүүдийн аль нь ${iq(*q)}$ тэнцэтгэл бишийг хангах вэ? Тохирох бүх үсгийг бичээрэй.", f"Which of the points $A$, $B$, $C$, $D$ satisfy ${iq(*q)}$? Write all the letters.",
             f(good), w, (f"$A$, $B$, $C$, $D$ цэгт зүүн тал дарааллаараа ${vals}$.", f"At $A$, $B$, $C$, $D$ the left side is ${vals}$ in turn."),
             ("Цэг бүрийн координатыг уншаад орлуулаарай.", "Read each point's coordinates and substitute."), [chk(*q, *p, want=L[i] in good) for i, p in enumerate(ps)], fig=plane(points=[(*p, L[i]) for i, p in enumerate(ps)]))


@A.kind("explain", 1, [((2, 3), (2, 1), "<"), ((4, 1), (1, -3), ">"), ((-1, 5), (3, 2), "<")])
def _(p, q, s):
    c = q[0] * p[0] + q[1] * p[1]
    a, b = iq(*q, s, c), iq(*q, SOFT[s], c)
    return P(f"${pt(*p)}$ цэг ${ex(*q)} = {c}$ шулуун дээр оршино. Энэ цэг ${a}$ ба ${b}$ тэнцэтгэл бишийн алийг нь хангах вэ?", f"The point ${pt(*p)}$ lies on the line ${ex(*q)} = {c}$. Which of ${a}$ and ${b}$ does it satisfy?",
             (f"зөвхөн ${b}$", f"only ${b}$"), [((f"зөвхөн ${a}$", f"only ${a}$"), "boundary"), (("хоёуланг нь", "both"), "boundary", (f"${c} {s} {c}$ худал.", f"${c} {s} {c}$ is false.")), (("алийг нь ч үгүй", "neither"), "boundary", (f"${c} {SOFT[s]} {c}$ үнэн.", f"${c} {SOFT[s]} {c}$ is true."))],
             (f"Зүүн тал яг ${c}$. ${c} {s} {c}$ худал, ${c} {SOFT[s]} {c}$ үнэн.", f"The left side is exactly ${c}$. ${c} {s} {c}$ is false and ${c} {SOFT[s]} {c}$ is true."),
             (f"Тоо өөрөөсөө {'бага' if s == '<' else 'их'} байж чадах уу? Өөртэйгөө тэнцүү юу?", f"Can a number be {'less' if s == '<' else 'greater'} than itself? Is it equal to itself?"), [chk(*q, s, c, *p, want=False), chk(*q, SOFT[s], c, *p)])


@A.kind("reverse", 2, [((2, 3, "<", 20), 4), ((4, -1, ">", 5), 3), ((1, -2, LE, 3), 5)])
def _(q, x):
    a, b, s, c = q
    e = Q(c - a * x, b)
    t = FLIP[s] if b < 0 else s
    up = t in ("<", LE)
    k = e if t in (LE, GE) else (e - 1 if up else e + 1)
    w = ("их", "largest") if up else ("бага", "smallest")
    out = k + 1 if up else k - 1
    v = a * x + b * out
    bad = f"${a*x} {'-' if b < 0 else '+'} {abs(b)} \\cdot {out} = {v}$, ${v} {s} {c}$"
    no = ("boundary",) if t in "<>" else ("arith", (f"{bad} худал.", f"{bad} is false."))
    yes = ("arith", past(up))
    return P(f"$({x},\\ k)$ цэг ${iq(*q)}$ тэнцэтгэл бишийг хангана. Бүхэл тоо $k$-ийн хамгийн {w[0]} утгыг олоорой.", f"The point $({x},\\ k)$ satisfies ${iq(*q)}$. Find the {w[1]} whole number $k$.",
             f"$k = {k}$", [(f"$k = {k + 1}$", *(no if up else yes)), (f"$k = {k - 1}$", *(yes if up else no)), (f"$k = {-k if k else 2}$", "sign-lost"), (f"$k = {c - a*x}$", "partial-answer", ("Энэ нь $k$-ийн коэффициентод хуваахаас өмнөх тоо.", "This still has to be divided by the coefficient of $k$."))],
             (f"${a*x} {sg(b)}k {s} {c}$, ${lin(b, 0, 'k')} {s} {c - a*x}$, $k {t} {e}$.",) * 2, (f"$x$-ийн оронд ${x}$ тавиад $k$-г олоорой.", f"Put ${x}$ in place of $x$ and solve for $k$."), [chk(*q, x, k), chk(*q, x, k + (1 if up else -1), want=False)])


@A.kind("open", 3, [((1, 2), 6), ((2, 1), 7), ((1, 3), 10)])
def _(q, c):
    al = [(x, y) for x in range(1, c + 1) for y in range(1, c + 1) if q[0] * x + q[1] * y <= c]
    n = len(al)
    st = len([1 for x, y in al if q[0] * x + q[1] * y < c])
    z = len([1 for x in range(0, c + 1) for y in range(0, c + 1) if q[0] * x + q[1] * y <= c])
    big_y = q[1] > q[0]
    rows = {}
    for x, y in al:
        rows[y if big_y else x] = rows.get(y if big_y else x, 0) + 1
    v = "y" if big_y else "x"
    ls = ", ".join(f"${v} = {k}$: ${m}$" for k, m in rows.items())
    o = "x" if big_y else "y"
    A_, B_ = (q[1], q[0]) if big_y else (q[0], q[1])
    return P(f"$x$, $y$ хоёулаа натурал тоо. ${iq(*q, LE, c)}$ тэнцэтгэл бишийг хангах хэдэн $(x,\\ y)$ хос байх вэ?", f"$x$ and $y$ are both natural numbers. How many pairs $(x,\\ y)$ satisfy ${iq(*q, LE, c)}$?",
             f"${n}$", [(f"${st}$", "boundary", ("Тэнцүү болох хосуудыг орхижээ.", "The pairs that give equality were missed.")), (f"${z}$", "wrong-count", ("$0$ натурал тоо биш.", "$0$ is not a natural number here.")), (f"${n + 1}$", "wrong-count"), (f"${c}$", "wrong-count")],
             (f"${v}$-ийн утга бүрд тохирох ${o}$-ийг тоолно. {ls}. Нийт ${n}$.", f"For each value of ${v}$, count the values of ${o}$. {ls}. In all ${n}$."),
             (f"${v} = 1$-ээс эхлээд дарааллаар нь туршаарай.", f"Start from ${v} = 1$ and go up."), [f"Eq({' + '.join(f'floor(Rational({c} - {A_}*{k}, {B_}))' for k in rows)}, {n})", f"{A_}*{max(rows) + 1} + {B_} > {c}"])


@A.kind("compare", 2, [(900, 600, 5000, 3, 4), (1200, 500, 6000, 4, 3), (700, 1500, 9000, 6, 3)])
def _(a, b, c, x, y):
    v = a * x + b * y
    d = c - v
    good = d >= 0
    f = lambda g, n: ((f"Хүрнэ, ${big(n)}$ төгрөг үлдэнэ", f"enough, ${big(n)}$ tugriks left") if g else (f"Хүрэхгүй, ${big(n)}$ төгрөг дутна", f"not enough, ${big(n)}$ tugriks short"))
    return P(f"Дэвтэр ${a}$, үзэг ${b}$ төгрөг. $x$ дэвтэр, $y$ үзэг ${c}$ төгрөгт багтах нөхцөл нь ${a}x + {b}y \\le {c}$. ${x}$ дэвтэр, ${y}$ үзгэнд мөнгө хүрэх үү? Хэд үлдэх, эсвэл дутах вэ?",
             f"A notebook costs ${a}$ and a pen ${b}$ tugriks. $x$ notebooks and $y$ pens fit in a budget of ${c}$ tugriks when ${a}x + {b}y \\le {c}$. Is the money enough for ${x}$ notebooks and ${y}$ pens? How much is left or missing?",
             f(good, abs(d)), [(f(not good, abs(d)), "wrong-side", ("Нийт үнийг төсөвтэй дахин жишээрэй.", "Compare the total with the budget again.")), (f(c >= a * y + b * x, abs(c - a * y - b * x)), "swap-xy", ("Дэвтэр, үзэгний тоог сольжээ.", "The numbers of notebooks and pens were swapped.")), (f(good, abs(d) + 100), "arith"), (f(not good, abs(d) + 100), "arith")],
             (f"${a} \\cdot {x} + {b} \\cdot {y} = {v}$, ${v} {LE if good else '>'} {c}$. Зөрүү ${abs(d)}$ төгрөг.", f"${a} \\cdot {x} + {b} \\cdot {y} = {v}$, ${v} {LE if good else '>'} {c}$. The difference is ${abs(d)}$ tugriks."),
             ("Нийт үнийг бодоод төсөвтэй жишээрэй.", "Work out the total and compare it with the budget."), [chk(a, b, LE, c, x, y, want=good), f"Eq({c} - ({a}*{x} + {b}*{y}), {d})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Дасгал: хилийн шулуун ба тал", "Drill: the boundary and the side"),
         ("Зөвхөн асуусан алхмыг бичнэ. График зурах шаардлагагүй.", "Write only the step asked for. No graphs."),
         ("Хилийн шулууныг олж, $y$-ийг ганцааранг нь үлдээж, шийдийн талыг тогтоох.", "Find the boundary line, get $y$ alone and decide on which side the solutions lie."),
         ("$<$, $>$ бол хил тасархай, $\\le$, $\\ge$ бол бүтэн. $y$ ганцаараа байхад $>$ нь дээд, $<$ нь доод тал.", "With $<$ or $>$ the boundary is dashed, with $\\le$ or $\\ge$ it is solid. Once $y$ is alone, $>$ means above and $<$ below."))
DASH, SOLID = ("тасархай", "dashed"), ("бүтэн", "solid")


@B.kind("stripped-drill", 1, [(2, ">", -1), (-3, LE, 4), (Q(1, 2), "<", 3)])
def _(m, s, b):
    g, h = (DASH, SOLID) if s in "<>" else (SOLID, DASH)
    e = lambda p, q: f"$y = {lin(p, q)}$"
    return P(f"${yq(m, s, b)}$. Хилийн шулууны тэгшитгэлийг бичээрэй. Шулууныг бүтэн зурах уу, тасархай зурах уу?", f"${yq(m, s, b)}$. Write the equation of the boundary line. Is it drawn solid or dashed?",
             j2(g, e(m, b)), [(j2(h, e(m, b)), "boundary"), (j2(g, e(m, -b)), "wrong-line"), (j2(h, e(-m, b)), "wrong-line")],
             (f"Тэмдгийг $=$ болговол $y = {lin(m, b)}$. ${s}$ тэмдэг тэнцүүг {'агуулахгүй' if s in '<>' else 'агуулна'}.", f"Replacing the sign by $=$ gives $y = {lin(m, b)}$. The sign ${s}$ {'does not include' if s in '<>' else 'includes'} equality."),
             ("Шулуун дээрх цэг шийд болох уу?", "Are the points on the line solutions?"), [chk(-m, 1, s, b, 0, b, want=s not in "<>")])


@B.kind("stripped-drill", 1, [((2, 1, LE, 5),), ((-3, 1, ">", 4),), ((6, 2, "<", 10),)])
def _(q):
    a, b, s, c = q
    m, k = Q(-a, b), Q(c, b)
    return P(f"${iq(*q)}$ тэнцэтгэл бишийг $y$-ийг ганцааранг нь үлдээж бичээрэй.", f"Rewrite ${iq(*q)}$ with $y$ alone.",
             f"${yq(m, s, k)}$", [(f"${yq(-m, s, k)}$", "sign-lost"), (f"${yq(m, FLIP[s], k)}$", "sign-not-flipped", ("Гишүүн шилжүүлэхэд тэнцэтгэл бишийн тэмдэг эргэхгүй.", "Moving a term across does not reverse the inequality sign.") if b == 1 else ("Эерэг тоонд хуваахад тэмдэг эргэхгүй.", "Dividing by a positive does not reverse the sign.")), (f"${yq(m, s, -k)}$", "sign-lost"), (f"${yq(m, s, c)}$", "arith")],
             ((f"$x$-тэй гишүүнийг баруун талд шилжүүлнэ: ${yq(m, s, k)}$.", f"Move the $x$ term to the right: ${yq(m, s, k)}$.") if b == 1 else (f"${b}y {s} {lin(-a, c)}$, бүх гишүүнийг {W(b, 'dat')} хуваана: ${yq(m, s, k)}$.", f"${b}y {s} {lin(-a, c)}$. Divide every term by ${b}$: ${yq(m, s, k)}$.")),
             ("Шилжүүлэхэд гишүүний тэмдэг солигдоно.", "A term changes sign when it moves across."), [on(a, b, c, 0, k), on(a, b, c, 1, m + k), chk(*q, 0, k + (-1 if s in ("<", LE) else 1))])


@B.kind("stripped-drill", 2, [((3, -2, "<", 8),), ((1, -1, GE, 2),), ((-4, -2, ">", 6),)])
def _(q):
    a, b, s, c = q
    m, k, t = Q(-a, b), Q(c, b), FLIP[s]
    return P(f"${iq(*q)}$ тэнцэтгэл бишид $y$-ийн коэффициент сөрөг байна. $y$-ийг ганцааранг нь үлдээж бичээрэй.", f"In ${iq(*q)}$ the coefficient of $y$ is negative. Rewrite it with $y$ alone.",
             f"${yq(m, t, k)}$", [(f"${yq(m, s, k)}$", "sign-not-flipped"), (f"${yq(-m, t, k)}$", "sign-lost"), (f"${yq(m, t, -k)}$", "sign-lost")],
             (f"${lin(b, 0, 'y')} {s} {lin(-a, c)}$. {W(b, 'dat')} хуваахад тэмдэг эргэнэ: ${yq(m, t, k)}$.", f"${lin(b, 0, 'y')} {s} {lin(-a, c)}$. Dividing by ${b}$ reverses the sign: ${yq(m, t, k)}$."),
             ("Сөрөг тоонд хуваахад юу болох вэ?", "What happens when you divide by a negative?"), [on(a, b, c, 0, k), on(a, b, c, 1, m + k), chk(*q, 0, k + (1 if t in (">", GE) else -1))])


@B.kind("compare", 2, [((1, -1, ">", 3),), ((2, 3, ">", 12),), ((5, -2, "<", 10),)])
def _(q):
    a, b, s, c = q
    t = FLIP[s] if b < 0 else s
    up, dn = ("Дээр", "above"), ("Доор", "below")
    g, h = (up, dn) if t in (">", GE) else (dn, up)
    m, k = Q(-a, b), Q(c, b)
    return P(f"${iq(*q)}$ тэнцэтгэл бишийн шийдийн муж хилийн шулуунаасаа дээр байх уу, доор байх уу?", f"Is the solution region of ${iq(*q)}$ above or below its boundary line?",
             g, [(h, "sign-not-flipped" if b < 0 else "wrong-side"), (("Зөвхөн шулуун дээр", "only on the line"), "boundary", ("Тэнцэтгэл бишийн шийд бүхэл бүтэн хагас хавтгай.", "The solutions fill a whole half-plane.")), (("Хоёр талд нь", "on both sides"), "wrong-side", ("Нэг тал нь л шийд болно.", "Only one side is a solution."))],
             (f"$y$-ийг ганцааранг нь үлдээвэл ${yq(m, t, k)}$, иймд шулууны {'дээд' if g == up else 'доод'} тал.", f"With $y$ alone it is ${yq(m, t, k)}$, so the side {'above' if g == up else 'below'} the line."),
             ("Эхлээд $y$-ийг ганцааранг нь үлдээгээрэй.", "Get $y$ alone first."), [chk(*q, 0, k + 1, want=g == up), chk(*q, 0, k - 1, want=g == dn)])


@B.kind("explain", 2, [((-3, 1, GE),), ((2, -5, "<"),), ((1, 4, ">"),)])
def _(q):
    a, b, s = q
    e = f"{ex(a, b)} {s} 0"
    return P(f"Алдар ${e}$ тэнцэтгэл бишийн хилийн шулууны аль талыг будахаа $(0,\\ 0)$ цэгээр шалгах гэжээ. Энэ цэг тохирох уу? Яагаад?", f"To decide which side of the boundary of ${e}$ to shade, Aldar wants to test $(0,\\ 0)$. Is this a suitable point? Why?",
             (f"Үгүй, $(0,\\ 0)$ хилийн шулуун дээр оршино", f"no, $(0,\\ 0)$ lies on the boundary line"), [(("Тийм, $(0,\\ 0)$ үргэлж тохирно", "yes, $(0,\\ 0)$ always works"), "boundary", ("Хил $(0,\\ 0)$ цэгийг дайрвал тал сонгож чадахгүй.", "If the boundary passes through $(0,\\ 0)$, it cannot tell the sides apart.")), (("Тийм, тооцоо нь хялбар", "yes, the calculation is easy"), "wrong-reason"), (("Үгүй, координат нь сөрөг биш", "no, its coordinates are not negative"), "wrong-reason")],
             (f"$(0,\\ 0)$ үед зүүн тал $0$, өөрөөр хэлбэл цэг ${ex(a, b)} = 0$ шулуун дээр байна. Өөр цэг, жишээ нь $(1,\\ 0)$ цэгийг авна.", f"At $(0,\\ 0)$ the left side is $0$, so the point is on ${ex(a, b)} = 0$. Take another point, such as $(1,\\ 0)$."),
             ("Энэ цэгийг хилийн шулууны тэгшитгэлд орлуулаарай.", "Substitute the point into the equation of the boundary."), [on(a, b, 0, 0, 0), f"Ne({a}*1 + ({b})*0, 0)"])


@B.kind("stripped-drill", 1, [(2, 3, 12), (4, -1, 8), (-3, 5, 15)])
def _(a, b, c):
    x, y = Q(c, a), Q(c, b)
    f = lambda p, q: f"${pt(*p)},\\ {pt(*q)}$"
    return P(f"${iq(a, b, LE, c)}$ мужийн хилийн шулуун $x$ тэнхлэг, $y$ тэнхлэгийг аль цэгүүдэд огтлох вэ? Энэ дарааллаар бичээрэй.", f"At which points does the boundary of ${iq(a, b, LE, c)}$ cross the $x$-axis and the $y$-axis? Write them in this order.",
             f((x, 0), (0, y)), [(f((0, x), (y, 0)), "swap-xy"), (f((-x, 0), (0, -y)), "sign-lost"), (f((a, 0), (0, b)), "wrong-line", ("Коэффициент нь огтлолцлын цэг биш.", "The coefficients are not the crossing points.")), (f((c, 0), (0, c)), "arith")],
             (f"$y = 0$ үед ${lin(a, 0)} = {c}$, $x = {x}$. $x = 0$ үед ${lin(b, 0, 'y')} = {c}$, $y = {y}$.", f"When $y = 0$, ${lin(a, 0)} = {c}$ and $x = {x}$. When $x = 0$, ${lin(b, 0, 'y')} = {c}$ and $y = {y}$."),
             ("$x$ тэнхлэг дээр $y = 0$.", "On the $x$-axis $y = 0$."), [on(a, b, c, x, 0), on(a, b, c, 0, y)])


@B.kind("stripped-drill", 1, [("x", GE, -2), ("y", "<", 4), ("x", "<", 3)])
def _(v, s, c):
    side = {("x", 1): ("баруун", "to the right of"), ("x", 0): ("зүүн", "to the left of"), ("y", 1): ("дээд", "above"), ("y", 0): ("доод", "below")}
    g = s in (">", GE)
    d = s in "<>"
    T = lambda k, dd: (f"{side[(v, k)][0]} тал, {(DASH if dd else SOLID)[0]}", f"{side[(v, k)][1]} it, {(DASH if dd else SOLID)[1]}")
    o = "y" if v == "x" else "x"
    w = (f"{side[(o, g)][0]} тал, {(DASH if d else SOLID)[0]}", f"{side[(o, g)][1]} it, {(DASH if d else SOLID)[1]}")
    p = (lambda t: (t, 7)) if v == "x" else (lambda t: (7, t))
    k = (1, 0) if v == "x" else (0, 1)
    return P(f"Координатын хавтгайд ${v} {s} {c}$ мужийг дүрсэлнэ. Хилийн шулууны аль талыг будах вэ? Шулуун бүтэн үү, тасархай юу?", f"The region ${v} {s} {c}$ is drawn on the coordinate plane. On which side of the boundary line is it? Is the line solid or dashed?",
             T(g, d), [(T(not g, d), "wrong-side"), (T(g, not d), "boundary"), (w, "swap-xy", (f"${v} = {c}$ нь {'босоо' if v == 'x' else 'хэвтээ'} шулуун.", f"${v} = {c}$ is a {'vertical' if v == 'x' else 'horizontal'} line."))],
             (f"${v} = {c}$ нь {'босоо' if v == 'x' else 'хэвтээ'} шулуун. ${v}$ нь {'их' if g else 'бага'} байх {side[(v, g)][0]} талыг будна, хил нь {(DASH if d else SOLID)[0]}.", f"${v} = {c}$ is a {'vertical' if v == 'x' else 'horizontal'} line. Shade the side where ${v}$ is {'larger' if g else 'smaller'}. The boundary is {(DASH if d else SOLID)[1]}."),
             (f"${v} = {c}$ шулуун босоо юу, хэвтээ юу?", f"Is the line ${v} = {c}$ vertical or horizontal?"), [chk(*k, s, c, *p(c + 1), want=g), chk(*k, s, c, *p(c - 1), want=not g)])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Графикаас тэнцэтгэл биш рүү", "From a graph to an inequality"),
         ("Хилийн шулууны тэгшитгэл, хилийн төрөл, будсан талыг дарааллаар нь тогтооно.", "Work out the boundary line, its type and the shaded side, in this order."),
         ("Будсан мужийг тэнцэтгэл бишээр бичих, мужаас утга унших.", "Write a shaded region as an inequality and read values from it."),
         ("Хилийн тэгшитгэлийг бичээд, будсан талын нэг цэгийг орлуулж тэмдгээ тогтооно.", "Write the equation of the boundary, then test a point of the shaded side to get the sign."))


def hw(m, s, b):
    """Wrong readings of a half-plane y (s) mx + b."""
    return [(f"${yq(m, FLIP[s], b)}$", "wrong-side"), (f"${yq(m, SOFT[s], b)}$", "boundary"), (f"${yq(-m, s, b)}$", "wrong-line"), (f"${yq(m, s, -b)}$", "wrong-line")]


@C.kind("figure", 1, [(2, GE, -1), (-1, "<", 3), (1, LE, 2)])
def _(m, s, b):
    return P("Будсан мужийг илэрхийлэх тэнцэтгэл бишийг $y$-ийг ганцааранг нь үлдээж бичээрэй.", "Write the inequality for the shaded region, with $y$ alone.", f"${yq(m, s, b)}$", hw(m, s, b),
             (f"Хил: $y = {lin(m, b)}$, {(DASH if s in '<>' else SOLID)[0]}. {'Дээд' if s in ('>', GE) else 'Доод'} тал будагдсан: ${yq(m, s, b)}$.", f"Boundary: $y = {lin(m, b)}$, {(DASH if s in '<>' else SOLID)[1]}. The side {'above' if s in ('>', GE) else 'below'} is shaded: ${yq(m, s, b)}$."),
             ("Хил $y$ тэнхлэгийг хаана огтолж байна вэ?", "Where does the boundary cross the $y$-axis?"), [chk(-m, 1, s, b, 0, b + (1 if s in (">", GE) else -1)), f"Eq({m}*1 + ({b}), {m+b})"], fig=show([(-m, 1, s, b)]))


@C.kind("figure", 3, [((1, 2, "<", 4),), ((3, 2, GE, 6),), ((5, -2, LE, 10),)])
def _(q):
    a, b, s, c = q
    x, y = Q(c, a), Q(c, b)
    t = (0, 0)
    return P(f"Хилийн шулуун ${pt(x, 0)}$ ба ${pt(0, y)}$ цэгийг дайрна. Будсан мужийг бүхэл коэффициенттэй тэнцэтгэл бишээр бичээрэй. Зүүн тал нь $ax + by$ хэлбэртэй, коэффициентууд нь $1$-ээс өөр ерөнхий хуваагчгүй байна.", f"The boundary passes through ${pt(x, 0)}$ and ${pt(0, y)}$. Write the shaded region as an inequality with left side $ax + by$ and whole-number coefficients that have no common factor other than $1$.",
             f"${iq(*q)}$", [(f"${iq(a, b, FLIP[s], c)}$", "wrong-side"), (f"${iq(a, b, SOFT[s], c)}$", "boundary"), (f"${iq(b, a, s, c)}$", "swap-coefficients"), (f"${iq(a, -b, s, c)}$", "wrong-line")],
             (f"Хоёр цэг ${ex(a, b)} = {c}$ шулууныг хангана. $(0,\\ 0)$ үед $0 {'<' if c > 0 else '>'} {c}$, муж энэ цэгийг {'агуулна' if ok(*q, *t) else 'агуулахгүй'}: ${iq(*q)}$.", f"Both points satisfy ${ex(a, b)} = {c}$. At $(0,\\ 0)$, $0 {'<' if c > 0 else '>'} {c}$, and the region {'contains' if ok(*q, *t) else 'does not contain'} this point: ${iq(*q)}$."),
             ("$(0,\\ 0)$ цэг будагдсан уу?", "Is $(0,\\ 0)$ shaded?"), [on(a, b, c, x, 0), on(a, b, c, 0, y), chk(*q, 0, 0, want=bool(ok(*q, 0, 0)))], fig=show([q]))


@C.kind("figure", 1, [((1, 0, ">", -3),), ((0, 1, LE, 2),), ((1, 0, LE, 4),)])
def _(q):
    a, b, s, c = q
    v, o = ("x", "y") if a else ("y", "x")
    f = lambda w, t, n: f"${w} {t} {n}$"
    return P("Зурагт ямар тэнцэтгэл бишийн шийдийг будсан бэ?", "Write the inequality that has the shaded region as its solutions.", f(v, s, c),
             [(f(v, FLIP[s], c), "wrong-side"), (f(o, s, c), "swap-xy", ("Босоо шулуун дээр $x$, хэвтээ шулуун дээр $y$ өөрчлөгдөхгүй.", "On a vertical line $x$ stays the same, on a horizontal line $y$ does.")), (f(v, SOFT[s], c), "boundary"), (f(v, s, -c), "sign-lost")],
             (f"Хил нь ${v} = {c}$, {(DASH if s in '<>' else SOLID)[0]} шулуун. Будсан хэсэгт ${v}$ нь {W(c, 'abl')} {dict(zip(('<', '>', LE, GE), ('бага', 'их', 'ихгүй', 'багагүй')))[s]}.", f"The boundary is the {(DASH if s in '<>' else SOLID)[1]} line ${v} = {c}$. In the shaded part ${v}$ is {dict(zip(('<', '>', LE, GE), ('less than', 'greater than', 'at most', 'at least')))[s]} ${c}$."),
             ("Хилийн цэгүүдийн аль координат нь ижил байна вэ?", "Which coordinate is the same all along the boundary?"), [chk(*q, *((c + (1 if s in (">", GE) else -1),) * 2)), chk(*q, *((c - (1 if s in (">", GE) else -1),) * 2), want=False)], fig=show([q]))


@C.kind("open", 2, [((3, -4), (0, 0), True), ((-2, 5), (4, 3), False), ((Q(1, 2), 1), (2, -3), True)])
def _(l, p, inc):
    m, b = l
    v = m * p[0] + b
    s = (GE if inc else ">") if p[1] > v else (LE if inc else "<")
    return P(f"Мужийн хил нь $y = {lin(m, b)}$ шулуун. ${pt(*p)}$ цэг мужид оршино. Хилийн цэгүүд мужид {'орно' if inc else 'орохгүй'}. Мужийг тэнцэтгэл бишээр бичээрэй.", f"A region has the line $y = {lin(m, b)}$ as its boundary and contains the point ${pt(*p)}$. The boundary {'belongs' if inc else 'does not belong'} to the region. Write the inequality.",
             f"${yq(m, s, b)}$", hw(m, s, b), (f"$x = {p[0]}$ үед шулууны $y = {rat(v)}$. Цэгийн $y = {p[1]}$ нь үүнээс {'их' if p[1] > v else 'бага'}, иймд ${yq(m, s, b)}$.", f"At $x = {p[0]}$ the line has $y = {rat(v)}$. The point has $y = {p[1]}$, which is {'more' if p[1] > v else 'less'}, so ${yq(m, s, b)}$."),
             ("Цэгийг орлуулаад зүүн, баруун талыг жишээрэй.", "Substitute the point and compare the two sides."), [chk(-m, 1, s, b, *p), chk(-m, 1, s, b, 0, b, want=inc)])


@C.kind("figure", 2, [(1, "<", 1, 3), (-2, ">", 3, 2), (Q(1, 2), "<", 3, 4)])
def _(m, s, b, x):
    e = m * x + b
    up = s == "<"
    k = e - 1 if up else e + 1
    return P(f"Будсан мужид $x = {x}$ байх цэгүүдийг авч үзье. Тэдгээрийн $y$ координатын хамгийн {'их' if up else 'бага'} бүхэл утгыг олоорой.", f"Look at the points of the shaded region with $x = {x}$. What is the {'largest' if up else 'smallest'} whole number their $y$-coordinate can be?",
             f"${k}$", [(f"${e}$", "boundary", ("Хил тасархай тул энэ цэг мужид орохгүй.", "The boundary is dashed, so this point is not in the region.")), (f"${e + 1 if up else e - 1}$", "wrong-side"), (f"${x}$", "swap-xy"), (f"${k - 1 if up else k + 1}$", "arith", past(up))],
             (f"$x = {x}$ үед хил ${pt(x, e)}$ цэгийг дайрна. Хил тасархай тул $y {s} {e}$, хамгийн {'их' if up else 'бага'} бүхэл утга ${k}$.", f"At $x = {x}$ the boundary passes through ${pt(x, e)}$. It is dashed, so $y {s} {e}$ and the {'largest' if up else 'smallest'} whole number is ${k}$."),
             (f"$x = {x}$ дээр босоо шугам татаж, хилтэй огтлолцохыг хараарай.", f"Go straight up at $x = {x}$ and see where you meet the boundary."), [chk(-m, 1, s, b, x, k), chk(-m, 1, s, b, x, k + (1 if up else -1), want=False)], fig=show([(-m, 1, s, b)]))


@C.kind("reverse", 3, [(1, LE, -2), (-2, ">", 2), (-1, GE, 1)])
def _(m, s, b):
    t = {"<": GE, ">": LE, LE: ">", GE: "<"}[s]
    return P("Будсан хэсгийг биш, будаагүй хэсгийг илэрхийлэх тэнцэтгэл бишийг $y$-ийг ганцааранг нь үлдээж бичээрэй. Хил аль хэсэгт хамаарахыг шулууны төрлөөс харна.", "Write the inequality for the part that is not shaded, with $y$ alone. The type of the line tells which part the boundary belongs to.",
             f"${yq(m, t, b)}$", [(f"${yq(m, s, b)}$", "wrong-side", ("Энэ нь будсан хэсэг.", "This is the shaded part.")), (f"${yq(m, FLIP[s], b)}$", "boundary", ("Хил зөвхөн нэг хэсэгт хамаарна.", "The boundary belongs to only one of the parts.")), (f"${yq(-m, t, b)}$", "wrong-line"), (f"${yq(m, t, -b)}$", "wrong-line")],
             (f"Будсан хэсэг ${yq(m, s, b)}$. Үлдсэн цэгүүдэд энэ худал, өөрөөр хэлбэл ${yq(m, t, b)}$.", f"The shaded part is ${yq(m, s, b)}$. For all the other points this is false, which means ${yq(m, t, b)}$."),
             ("Эхлээд будсан хэсгийн тэнцэтгэл бишийг бичээрэй.", "Write the inequality of the shaded part first."), [chk(-m, 1, t, b, 0, b, want=t in (LE, GE)), chk(-m, 1, s, b, 0, b, want=s in (LE, GE)), chk(-m, 1, t, b, 0, b + (1 if t in (">", GE) else -1))], fig=show([(-m, 1, s, b)]))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Тэнцэтгэл бишийн систем", "Systems of inequalities"),
         ("Системийн шийд бүх тэнцэтгэл бишийг зэрэг хангана.", "A solution of a system satisfies every inequality at the same time."),
         ("Системийн шийдийн мужийг олох, унших, нөхцөлүүдийг хооронд нь харьцуулах.", "Find and read the solution region of a system and compare its conditions."),
         ("Муж бүрийг тусад нь будаад, давхцсан хэсгийг авна.", "Shade each region on its own and keep the overlap."))


@D.kind("direct", 1, [((5, 6), (1, -1, "<", 0), (1, 1, "<", 8)), ((3, 1), (2, 1, LE, 6), (1, -2, GE, 0)), ((-1, 4), (3, 1, ">", 0), (1, 2, "<", 6))])
def _(p, q, r):
    k = [ok(*q, *p), ok(*r, *p)]
    assert sum(k) == 1, p
    bad, good = (r, q) if k[0] else (q, r)
    v = lambda e: e[0] * p[0] + e[1] * p[1]
    f = lambda e, n: (f"${iq(*e)}$, зүүн тал ${n}$", f"${iq(*e)}$, left side ${n}$")
    return P(f"${pt(*p)}$ цэг ${iq(*q)}$, ${iq(*r)}$ системийн шийд биш. Биелэхгүй байгаа тэнцэтгэл бишийг олж, зүүн талынх нь утгыг хамт бичээрэй.", f"${pt(*p)}$ is not a solution of the system ${iq(*q)}$, ${iq(*r)}$. Find the inequality that fails and write the value of its left side too.",
             f(bad, v(bad)), [(f(good, v(good)), "one-condition", ("Энэ нь биелж байна.", "This one holds.")), (f(bad, bad[0] * p[1] + bad[1] * p[0] + (bad[0] == bad[1])), "arith" if bad[0] == bad[1] else "swap-xy"), (f(good, -v(good) if v(good) else 1), "sign-lost")],
             (f"${ex(*good[:2])} = {v(good)}$, ${v(good)} {good[2]} {good[3]}$ үнэн. ${ex(*bad[:2])} = {v(bad)}$, ${v(bad)} {bad[2]} {bad[3]}$ худал.", f"${ex(*good[:2])} = {v(good)}$ and ${v(good)} {good[2]} {good[3]}$ is true. ${ex(*bad[:2])} = {v(bad)}$ and ${v(bad)} {bad[2]} {bad[3]}$ is false."),
             ("Цэгийг хоёр тэнцэтгэл бишид тус тусад нь орлуулаарай.", "Substitute the point into each inequality."), [chk(*good, *p), chk(*bad, *p, want=False)])


@D.kind("figure", 2, [((1, GE, -1), (-1, LE, 3)), ((2, "<", 1), (-1, GE, -2)), ((Q(1, 2), LE, 2), (-2, ">", -3))])
def _(u, v):
    f = lambda a, b: f"${yq(*a)},\\ {yq(*b)}$"
    fl = lambda t: (t[0], FLIP[t[1]], t[2])
    sf = lambda t: (t[0], SOFT[t[1]], t[2])
    e = [(-m, 1, s, b) for m, s, b in (u, v)]
    x, y = cross((*e[0][:2], e[0][3]), (*e[1][:2], e[1][3]))
    T = next((a, b) for a in range(-5, 6) for b in range(-5, 6) if all(ok(*i, a, b) and i[0] * a + i[1] * b != i[3] for i in e))
    return P("Будсан муж хоёр тэнцэтгэл бишийн системийн шийд. Системийг бичээрэй.", "The shaded region is the solution of a system of two inequalities. Write the system.",
             f(u, v), [(f(fl(u), v), "wrong-side"), (f(u, fl(v)), "wrong-side"), (f(sf(u), sf(v)), "boundary"), (f(fl(u), fl(v)), "wrong-side")],
             (f"Хилүүд: $y = {lin(u[0], u[2])}$, $y = {lin(v[0], v[2])}$. Муж доторх ${pt(*T)}$ цэгийг орлуулж тэмдгүүдийг тогтооно: {f(u, v)}.", f"The boundaries are $y = {lin(u[0], u[2])}$ and $y = {lin(v[0], v[2])}$. Test the point ${pt(*T)}$ of the region to get the signs: {f(u, v)}."),
             ("Шулуун бүрийг тусад нь авч үзээрэй: муж дээр нь үү, доор нь уу?", "Take one line at a time: is the region above it or below it?"), [*[chk(*i, *T) for i in e]], fig=show(e))


@D.kind("figure", 2, [((1, 0), (-1, 4), (GE, LE)), ((2, -3), (-1, 3), ("<", ">")), ((-1, -1), (1, 3), (GE, GE))])
def _(u, v, ss):
    e = [(-u[0], 1, ss[0], u[1]), (-v[0], 1, ss[1], v[1])]
    x, y = cross((*e[0][:2], e[0][3]), (*e[1][:2], e[1][3]))
    P4 = [(max(x - 4, -5), y), (x, y + 2), (x + 3, y), (x, y - 3)]
    P4 = [(int(a), int(b)) for a, b in P4]
    L = "ABCD"
    i = [n for n, p in enumerate(P4) if all(ok(*q, *p) for q in e)]
    assert len(i) == 1
    i = i[0]
    half = [n for n in range(4) if n != i]
    return P(f"Хоёр шулуун хавтгайг дөрвөн хэсэгт хуваана. ${yq(u[0], ss[0], u[1])}$, ${yq(v[0], ss[1], v[1])}$ системийн шийдийн мужид аль үсэг байрлаж байна вэ?", f"The two lines cut the plane into four parts. Which letter lies in the solution region of the system ${yq(u[0], ss[0], u[1])}$, ${yq(v[0], ss[1], v[1])}$?",
             f"${L[i]}$", [(f"${L[n]}$", "one-condition" if any(ok(*q, *P4[n]) for q in e) else "wrong-side") for n in half],
             (f"${L[i]}$ цэгийн координат ${pt(*P4[i])}$ хоёр тэнцэтгэл бишийг хоёуланг нь хангана.", f"The point ${L[i]}$ is ${pt(*P4[i])}$ and satisfies both inequalities."),
             ("Үсэг бүхий цэгүүдийн координатыг орлуулаарай.", "Substitute the coordinates of the lettered points."), [*[chk(*q, *P4[i]) for q in e], *[f"Not(And({chk2(e[0], P4[n])}, {chk2(e[1], P4[n])}))" for n in half]], fig=show(e, shade=False, points=[(*p, L[n]) for n, p in enumerate(P4)]))


def chk2(q, p):
    a, b, s, c = q
    return f"{S(a)}*({p[0]}) + {S(b)}*({p[1]}) {PY[s]} {S(c)}"


@D.kind("explain", 2, [((1, ">", -1), (1, "<", 2), 1), ((2, ">", 3), (2, "<", -1), 2), ((-1, ">", 4), (-1, ">", 1), 0)])
def _(u, v, k):
    O = [("Хагас хавтгай", "a half-plane"), ("Зурвас", "a strip"), ("Хоосон", "empty")]
    why = [(f"Хоёулаа шулууны дээд тал. ${yq(*u)}$ биелэхэд нөгөө нь өөрөө биелнэ.", f"Both are the side above. Whenever ${yq(*u)}$ holds, the other holds by itself."),
           (f"$y$ нь параллель хоёр шулууны хооронд байна.", "$y$ lies between two parallel lines."),
           (f"Цэг дээд шулуунаас дээр, доод шулуунаас доор зэрэг байж чадахгүй.", "No point can be above the upper line and below the lower one at once.")][k]
    a, b = (-u[0], 1, u[1], u[2]), (-v[0], 1, v[1], v[2])
    ck = [f"{u[2]} {'<' if k == 1 else '>'} {v[2]}", *([] if k == 2 else [chk(*a, 0, u[2] + 1), chk(*b, 0, u[2] + 1)])]
    return P(f"${yq(*u)}$, ${yq(*v)}$ системийн шийд ямар дүрстэй вэ: хагас хавтгай, зурвас, эсвэл хоосон уу?", f"What does the solution of the system ${yq(*u)}$, ${yq(*v)}$ look like: a half-plane, a strip, or is it empty?",
             O[k], [*[(O[i], "one-condition") for i in range(3) if i != k], (("Өнцөг", "an angle"), "wrong-reason", ("Параллель шулуунууд өнцөг үүсгэхгүй.", "Parallel lines do not form an angle."))], why,
             ("Хилийн хоёр шулууны налалт ижил байна. Аль нь дээр байрлах вэ?", "The boundaries have the same slope. Which one is higher?"), ck)


@D.kind("multi-step", 2, [(-1, 4, 2, 5), (-3, 3, -2, 2), (0, 7, -4, 1)])
def _(a, b, c, d):
    v = (b - a) * (d - c)
    return P(f"${a} \\le x \\le {b}$ ба ${c} \\le y \\le {d}$ нөхцөлийг хангах цэгүүд ямар дүрс үүсгэх вэ? Талбайг нь олоорой.", f"What shape do the points with ${a} \\le x \\le {b}$ and ${c} \\le y \\le {d}$ make? Find its area.",
             (f"{'квадрат' if b - a == d - c else 'тэгш өнцөгт'}, ${v}$", f"{'a square' if b - a == d - c else 'a rectangle'}, ${v}$"), [((f"{'квадрат' if b - a == d - c else 'тэгш өнцөгт'}, ${abs(b*d)}$", f"{'a square' if b - a == d - c else 'a rectangle'}, ${abs(b*d)}$"), "sign-lost", ("Талын урт нь хоёр захын тооны ялгавар.", "A side is the difference of the two end numbers.")), ((f"{'квадрат' if b - a == d - c else 'тэгш өнцөгт'}, ${2*(b-a+d-c)}$", f"{'a square' if b - a == d - c else 'a rectangle'}, ${2*(b-a+d-c)}$"), "partial-answer", ("Энэ нь периметр.", "That is the perimeter.")), ((f"гурвалжин, ${rat(Q(v, 2))}$", f"a triangle, ${rat(Q(v, 2))}$"), "wrong-reason", ("Дөрвөн хил дөрвөн тал үүсгэнэ.", "Four boundaries make four sides.")), ((f"зурвас, ${b-a}$", f"a strip, ${b-a}$"), "one-condition")],
             (f"Талууд нь ${b} - ({a}) = {b-a}$ ба ${d} - ({c}) = {d-c}$. Талбай ${b-a} \\cdot {d-c} = {v}$.", f"The sides are ${b} - ({a}) = {b-a}$ and ${d} - ({c}) = {d-c}$. The area is ${b-a} \\cdot {d-c} = {v}$."),
             ("Хилийн дөрвөн шулууныг ойролцоогоор зураарай.", "Sketch the four boundary lines."), [f"Eq(({b} - ({a}))*({d} - ({c})), {v})"])


@D.kind("reverse", 3, [((2, 3), 6), ((3, 10), 15), ((4, 9), 13)])
def _(p, c):
    x, y = p
    k = -(-y // x)
    return P(f"${pt(x, y)}$ цэг $y \\le kx$, $x + y \\le {c}$ системийн шийд болох хамгийн бага бүхэл $k$-г олоорой.", f"Find the smallest whole number $k$ for which ${pt(x, y)}$ is a solution of the system $y \\le kx$, $x + y \\le {c}$.",
             f"$k = {k}$", [(f"$k = {k - 1}$", "boundary", (f"Шалгаарай: ${y} \\le {k-1} \\cdot {x}$ худал.", f"Check: ${y} \\le {k-1} \\cdot {x}$ is false.")), (f"$k = {k + 1}$", "arith", ("Үүнээс бага утга тохирно.", "A smaller value works.")), (f"$k = {c - x}$", "arith", ("Үүнээс бага утга тохирно.", "A smaller value works.")), (f"$k = {x + y}$", "wrong-reason")],
             (f"${x} + {y} = {x+y} \\le {c}$ үнэн. ${y} \\le {x}k$ буюу $k \\ge {F(y, x)}$, хамгийн бага бүхэл утга ${k}$.", f"${x} + {y} = {x+y} \\le {c}$ is true. ${y} \\le {x}k$ means $k \\ge {F(y, x)}$, so the smallest whole number is ${k}$."),
             ("Цэгийг эхний тэнцэтгэл бишид орлуулаарай.", "Substitute the point into the first inequality."), [f"{y} <= {k}*{x}", f"Not({y} <= {k-1}*{x})", f"{x} + {y} <= {c}"])


@D.kind("compare", 3, [(("x \\ge 2", "x \\ge 5", "y \\le 1"), 0), (("y \\le x + 1", "x \\ge 0", "y \\le x + 4"), 2), (("x \\ge 0", "x + y \\ge -3", "y \\ge 0"), 1)])
def _(q, i):
    o = [k for k in range(3) if k != i]
    why = [("$x \\ge 5$ бол $x \\ge 2$ өөрөө биелнэ.", "If $x \\ge 5$, then $x \\ge 2$ holds by itself."), ("$y \\le x + 1$ бол $y \\le x + 4$ өөрөө биелнэ.", "If $y \\le x + 1$, then $y \\le x + 4$ holds by itself."), ("$x \\ge 0$, $y \\ge 0$ бол нийлбэр нь сөрөг биш тул $-3$-аас их.", "If $x \\ge 0$ and $y \\ge 0$, the sum is not negative, so it is above $-3$.")][{0: 0, 2: 1, 1: 2}[i]]
    ck = {0: ["5 >= 2"], 2: ["4 >= 1"], 1: ["0 + 0 >= -3"]}[i]
    return P(f"${q[0]}$, ${q[1]}$, ${q[2]}$ системээс нэг тэнцэтгэл бишийг хасахад шийдийн муж өөрчлөгдөхгүй. Аль нь вэ?", f"In the system ${q[0]}$, ${q[1]}$, ${q[2]}$ one inequality can be removed without changing the solution region. Which one?",
             f"${q[i]}$", [(f"${q[o[0]]}$", "wrong-reason", ("Үүнийг хасвал шинэ цэгүүд нэмэгдэнэ.", "Without it, new points come in.")), (f"${q[o[1]]}$", "wrong-reason", ("Үүнийг хасвал шинэ цэгүүд нэмэгдэнэ.", "Without it, new points come in.")), (("аль нь ч биш", "none of them"), "wrong-reason", ("Нэг нөхцөл нь нөгөөгөөс шууд гарна.", "One of them follows from the others."))],
             why, ("Нэг нөхцөл биелэхэд аль нөхцөл өөрөө биелэх вэ?", "Which condition holds automatically when the others do?"), ck)


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Нөхцөлийг тэнцэтгэл бишээр бичих", "Writing constraints"),
         ("Өгүүлбэр бүрийг нэг тэнцэтгэл биш болгоно. Хувьсагч юуг тоолж байгааг анхаараарай.", "Turn each sentence into one inequality. Watch what the variables count."),
         ("Бодит нөхцөлийг хоёр хувьсагчтай тэнцэтгэл биш, системээр бичих.", "Write real conditions as inequalities and systems in two variables."),
         ("«Ихгүй», «хамгийн ихдээ» нь $\\le$; «багагүй», «дор хаяж» нь $\\ge$.", "“At most” is $\\le$; “at least” is $\\ge$."))


@E.kind("stripped-drill", 1, [(0, 45), (1, 8), (2, 20)])
def _(i, n):
    s = [("Автобусанд $x$ хүүхэд, $y$ том хүн суусан. Нийт {n} зорчигчоос олон байж болохгүй.", "A bus carries $x$ children and $y$ adults. There may be no more than {n} passengers.", LE),
         ("Багт $x$ охин, $y$ хөвгүүн бий. Багт дор хаяж {n} хүүхэд байх ёстой.", "A team has $x$ girls and $y$ boys. It needs at least {n} children.", GE),
         ("Сагсанд $x$ алим, $y$ жүрж байна. Нийт жимс {n} ширхэгээс цөөн.", "A basket holds $x$ apples and $y$ oranges. There are fewer than {n} fruits.", "<")][i]
    t = s[2]
    return P(s[0].replace("{n}", f"${n}$") + " Үүнийг тэнцэтгэл бишээр бичээрэй.", s[1].replace("{n}", f"${n}$") + " Write this as an inequality.",
             f"$x + y {t} {n}$", [(f"$x + y {FLIP[t]} {n}$", "at-least-at-most"), (f"$x + y {SOFT[t]} {n}$", "boundary", (f"Яг ${n}$ байж болох уу?", f"Is exactly ${n}$ allowed?")), (f"$xy {t} {n}$", "wrong-reason", ("Хоёр тоог нэмнэ, үржүүлэхгүй.", "The two numbers are added, not multiplied."))],
             (f"Нийт тоо $x + y$. Яг ${n}$ байж {'болно' if t in (LE, GE) else 'болохгүй'}: $x + y {t} {n}$.", f"The total is $x + y$. Exactly ${n}$ is {'allowed' if t in (LE, GE) else 'not allowed'}: $x + y {t} {n}$."),
             (f"Нийт яг ${n}$ байвал нөхцөл биелэх үү?", f"Does the condition hold when the total is exactly ${n}$?"), [chk(1, 1, t, n, n - 3, 3, want=t in (LE, GE)), chk(1, 1, t, n, n - 3, 2 if t in ("<", LE) else 4)])


@E.kind("modelling", 1, [(2500, 1800, 20000), (3200, 1500, 25000), (4500, 2800, 60000)])
def _(a, b, c):
    e = lambda p, q, s, r: f"${p}x + {q}y {s} {big(r)}$"
    return P(f"Нэг хуушуур ${a}$, нэг цай ${b}$ төгрөг. Найзууд $x$ хуушуур, $y$ цай авахад ${big(c)}$ төгрөгөөс илүү зарцуулахгүй. Тэнцэтгэл бишийг бичээрэй.", f"A meat pastry costs ${a}$ and a tea ${b}$ tugriks. Some friends buy $x$ meat pastries and $y$ teas and spend no more than ${big(c)}$ tugriks. Write the inequality.",
             e(a, b, LE, c), [(e(a, b, GE, c), "at-least-at-most"), (e(b, a, LE, c), "swap-coefficients"), (f"$x + y \\le {big(c)}$", "missing-coefficient"), (e(a, b, "<", c), "boundary", ("Яг ийм мөнгө зарцуулж болно.", "Spending exactly this much is allowed."))],
             (f"Хуушуур ${a}x$, цай ${b}y$ төгрөг. Нийлбэр нь ${big(c)}$ төгрөгөөс ихгүй.", f"The pastries cost ${a}x$ and the teas ${b}y$ tugriks. The sum is at most ${big(c)}$ tugriks."),
             ("$x$ хуушуур хэдэн төгрөг вэ?", "How much do $x$ pastries cost?"), [chk(a, b, LE, c, 1, 1), f"Eq({a}*2 + {b}*3, {2*a + 3*b})", f"{a}*{c // a + 1} > {c}"])


@E.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    s = [("Танхимд $x$ ширээ, $y$ сандал тавина. Сандлын тоо ширээнийхээс дор хаяж $4$ дахин олон байна.", "A hall gets $x$ tables and $y$ chairs. There must be at least $4$ times as many chairs as tables.", "y \\ge 4x", ["x \\ge 4y", "y \\le 4x", "y \\ge x + 4"], (2, 8), (2, 7)),
         ("Клубт $x$ хөвгүүн, $y$ охин бий. Охидын тоо хөвгүүдийн тооны хагасаас ихгүй.", "A club has $x$ boys and $y$ girls. The number of girls is at most half the number of boys.", "y \\le \\frac{x}{2}", ["y \\le 2x", "y \\ge \\frac{x}{2}", "x \\le \\frac{y}{2}"], (10, 5), (10, 6)),
         ("Хашаанд $x$ ямаа, $y$ хонь байна. Хонь ямаанаас дор хаяж $5$-аар олон.", "A yard holds $x$ goats and $y$ sheep. There are at least $5$ more sheep than goats.", "y \\ge x + 5", ["x \\ge y + 5", "y \\ge 5x", "y \\le x + 5"], (3, 8), (3, 7))][i]
    tags = [["swap-xy", "at-least-at-most", "wrong-reason"], ["wrong-reason", "at-least-at-most", "swap-xy"], ["swap-xy", "wrong-reason", "at-least-at-most"]][i]
    alt = {"wrong-reason": ("«Дахин», «хагас», «-аар олон» гэсэн үгийг анхаараарай.", "Mind the difference between “times as many”, “half” and “more than”.")}
    g, b = s[4], s[5]
    q = [(-4, 1, GE, 0), (Q(-1, 2), 1, LE, 0), (-1, 1, GE, 5)][i]
    return P(s[0] + " Нөхцөлийг $x$, $y$-ээр бичээрэй.", s[1] + " Write this condition with $x$ and $y$.", f"${s[2]}$", [((f"${w}$", t, alt[t]) if t in alt else (f"${w}$", t)) for w, t in zip(s[3], tags)],
             (f"Шалгалт: $x = {g[0]}$, $y = {g[1]}$ тохирно, $x = {b[0]}$, $y = {b[1]}$ тохирохгүй.", f"Check: $x = {g[0]}$, $y = {g[1]}$ fits, $x = {b[0]}$, $y = {b[1]}$ does not."),
             (f"$x = {g[0]}$ үед $y$ ямар байж болох вэ?", f"What may $y$ be when $x = {g[0]}$?"), [chk(*q, *g), chk(*q, *b, want=False)])


@E.kind("modelling", 2, [(5, 8, 2), (12, 7, 3), (15, 20, 4)])
def _(a, b, h):
    c = 60 * h
    e = lambda p, q, s, r: f"${p}x + {q}y {s} {r}$"
    return P(f"Анужин алгебрын бодлогыг ${a}$, геометрийн бодлогыг ${b}$ минутад боддог. $x$ алгебр, $y$ геометрийн бодлогыг ${h}$ цагт багтаан бодох нөхцөлийг минутаар бичээрэй.", f"Anujin needs ${a}$ minutes for an algebra problem and ${b}$ minutes for a geometry problem. Write, in minutes, the condition for doing $x$ algebra and $y$ geometry problems within ${h}$ hours.",
             e(a, b, LE, c), [(e(a, b, LE, h), "wrong-reason", ("Зүүн тал минутаар, баруун тал цагаар байна.", "The left side is in minutes and the right side in hours.")), (e(a, b, GE, c), "at-least-at-most"), (e(b, a, LE, c), "swap-coefficients"), (f"$x + y \\le {c}$", "missing-coefficient")],
             (f"${h}$ цаг нь ${c}$ минут. ${a}x + {b}y \\le {c}$.", f"${h}$ hours are ${c}$ minutes. ${a}x + {b}y \\le {c}$."), (f"${h}$ цаг хэдэн минут вэ?", f"How many minutes are ${h}$ hours?"), [f"Eq(60*{h}, {c})", chk(a, b, LE, c, 1, 1)])


@E.kind("modelling", 2, [(3, 2, 10), (4, 3, 12), (2, 5, 15)])
def _(a, b, c):
    f = lambda s, t, u: f"$x {s} {a},\\ y {t} {b},\\ x + y {u} {c}$"
    return P(f"Билгүүн долоо хоногт $x$ цаг гүйж, $y$ цаг усанд сэлнэ. Гүйлт ${a}$ цагаас, сэлэлт ${b}$ цагаас багагүй, нийт дасгал ${c}$ цагаас ихгүй. Гурван тэнцэтгэл бишээр бичээрэй.", f"Each week Bilguun runs for $x$ hours and swims for $y$ hours: at least ${a}$ hours of running, at least ${b}$ hours of swimming and at most ${c}$ hours in total. Write three inequalities.",
             f(GE, GE, LE), [(f(LE, LE, GE), "at-least-at-most"), (f(GE, GE, GE), "at-least-at-most"), (f(">", ">", "<"), "boundary"), (f"$x \\ge {b},\\ y \\ge {a},\\ x + y \\le {c}$", "swap-coefficients", ("Гүйлт, сэлэлтийн тоог сольжээ.", "The numbers for running and swimming are swapped."))],
             (f"«Багагүй» нь $\\ge$, «ихгүй» нь $\\le$: {f(GE, GE, LE)}.", f"“At least” is $\\ge$ and “at most” is $\\le$: {f(GE, GE, LE)}."), ("Өгүүлбэрийн хэсэг бүрд нэг тэнцэтгэл биш бичээрэй.", "Write one inequality for each part of the sentence."), [f"And({a} >= {a}, {b} >= {b}, {a} + {b} <= {c})", chk(1, 1, LE, c, c, 1, want=False)])


@E.kind("explain", 2, [(0, 2, 3, 24), (1, 40, 25, 600), (2, 6, 4, 60)])
def _(i, a, b, c):
    s = [("$x$ том талх, $y$ бялуунд {c} аяга гурил хүрэх нөхцөл", "The condition for {c} cups of flour to be enough for $x$ big loaves and $y$ cakes is", "Нэг бялуунд ${b}$ аяга гурил орно", "one cake takes ${b}$ cups of flour", ["Нийт ${b}$ бялуу хийнэ", "Нэг талханд ${b}$ аяга гурил орно", "Дор хаяж ${b}$ аяга гурил үлдэнэ"], ["${b}$ cakes are baked in all", "one loaf takes ${b}$ cups of flour", "at least ${b}$ cups of flour is left"]),
         ("Лифт $x$ том хайрцаг, $y$ жижиг хайрцгийг даах нөхцөл (кг)", "The condition for a lift to carry $x$ big and $y$ small boxes (in kg) is", "Нэг жижиг хайрцаг ${b}$ кг жинтэй", "one small box weighs ${b}$ kg", ["Лифтэд ${b}$ жижиг хайрцаг бий", "Нэг том хайрцаг ${b}$ кг жинтэй", "Лифт ${b}$ кг хүртэл даана"], ["there are ${b}$ small boxes in the lift", "one big box weighs ${b}$ kg", "the lift carries up to ${b}$ kg"]),
         ("Зогсоолд $x$ микробус, $y$ машин багтах нөхцөл (эгнээний урт, метрээр)", "The condition for $x$ minibuses and $y$ cars to fit in a parking row (length in metres) is", "Нэг машинд ${b}$ м зай ноогдоно", "one car takes ${b}$ m", ["Зогсоолд ${b}$ машин бий", "Нэг микробусад ${b}$ м зай ноогдоно", "Эгнээ ${b}$ м урт"], ["there are ${b}$ cars in the row", "one minibus takes ${b}$ m", "the row is ${b}$ m long"])][i]
    r = lambda t: t.replace("{b}", str(b)).replace("{c}", f"${c}$")
    head = (r(s[0]), r(s[1]))
    if i:
        head = (head[0], head[1])
    return P(f"{head[0]}: ${a}x + {b}y \\le {c}$. Энд ${b}$ гэсэн тоо юуг илэрхийлэх вэ?", f"{head[1]} ${a}x + {b}y \\le {c}$. What does the number ${b}$ mean?",
             (r(s[2]), r(s[3])), [((r(m), r(e)), t, *([("Коэффициент нь нэг бүрд ноогдох хэмжээг заана.", "The coefficient gives the amount for one item.")] if t == "wrong-reason" else [])) for m, e, t in zip(s[4], s[5], ["wrong-reason", "swap-coefficients", "wrong-reason"])],
             (f"$y$ нэгээр нэмэгдэхэд зүүн тал ${b}$ нэгжээр өснө, иймд ${b}$ нь $y$-ээр тоолсон нэг зүйлд ноогдох хэмжээ.", f"When $y$ goes up by one, the left side goes up by ${b}$, so ${b}$ is the amount for one of the things counted by $y$."),
             (f"${b}$-ийг аль хувьсагч үржүүлж байна вэ?".replace(f"${b}$-ийг", W(b, "acc")), f"Which variable is multiplied by ${b}$?"), [f"Eq(({a}*2 + {b}*4) - ({a}*2 + {b}*3), {b})"])


@E.kind("reverse", 2, [(40, 30, 600, 6), (25, 15, 400, 7), (50, 20, 900, 11)])
def _(a, b, c, x):
    r = c - a * x
    y = r // b
    return P(f"Ачааны машин хамгийн ихдээ ${c}$ кг даана: ${a}x + {b}y \\le {c}$. ${a}$ кг-ын ${x}$ хайрцгийг аль хэдийн ачсан. ${b}$ кг-ын хайрцгаас хамгийн олондоо хэдийг нэмж ачиж болох вэ?", f"A van carries at most ${c}$ kg: ${a}x + {b}y \\le {c}$. ${x}$ boxes of ${a}$ kg are already loaded. At most how many boxes of ${b}$ kg can be added?",
             (f"${y}$ хайрцаг", f"${y}$ boxes"), [((f"${y + 1}$ хайрцаг", f"${y + 1}$ boxes"), "boundary", ("Энэ нь даацаас хэтэрнэ.", "That is over the limit.")), ((f"${c // b}$ хайрцаг", f"${c // b}$ boxes"), "partial-answer", ("Аль хэдийн ачсан хайрцгийг тооцоогүй.", "The boxes already loaded were left out.")), ((f"${y - 1}$ хайрцаг", f"${y - 1}$ boxes"), "arith", past(True)), ((f"${r}$ хайрцаг", f"${r}$ boxes"), "partial-answer", ("Энэ нь үлдсэн даац (кг).", "That is the weight still allowed (kg)."))],
             (f"${a} \\cdot {x} = {a*x}$ кг ачсан, ${c} - {a*x} = {r}$ кг үлдсэн. ${b}y \\le {r}$, $y$-ийн хамгийн их бүхэл утга ${y}$.", f"${a} \\cdot {x} = {a*x}$ kg is loaded and ${c} - {a*x} = {r}$ kg is left. ${b}y \\le {r}$, and the largest whole $y$ is ${y}$."),
             ("Хэдэн кг даац үлдсэн бэ?", "How many kg are still allowed?"), [chk(a, b, LE, c, x, y), chk(a, b, LE, c, x, y + 1, want=False)])


@E.kind("figure", 3, [((4, 1, 40), (2, 3, 60)), ((3, 2, 48), (1, 4, 36)), ((5, 2, 70), (3, 6, 90))])
def _(p, q):
    t = table(["", "Ширээ", "Сандал", "Нийт"], [["Мод, м", *[f"${v}$" for v in p]], ["Ажил, цаг", *[f"${v}$" for v in q]]])
    e = table(["", "Table", "Chair", "Total"], [["Wood, m", *[f"${v}$" for v in p]], ["Work, h", *[f"${v}$" for v in q]]])
    f = lambda a, b, s=LE: f"${iq(*a[:2], s, a[2])},\\ {iq(*b[:2], s, b[2])}$"
    return P(f"Хүснэгтэд нэг ширээ, нэг сандалд орох мод, ажил, мөн байгаа нийт нөөцийг өгчээ.{t}$x$ ширээ, $y$ сандал хийх нөөц хүрэх хоёр нөхцөлийг бичээрэй.", f"The table shows the wood and work needed for one table and one chair, and the total available.{e}Write the two conditions for having enough to make $x$ tables and $y$ chairs.",
             f(p, q), [(f(p, q, GE), "at-least-at-most"), (f((p[0], q[0], p[2]), (p[1], q[1], q[2])), "swap-coefficients", ("Хүснэгтийг мөрөөр нь унших ёстой.", "The table must be read row by row.")), (f((p[1], p[0], p[2]), (q[1], q[0], q[2])), "swap-coefficients"), (f"${iq(p[0] + q[0], p[1] + q[1], LE, p[2] + q[2])}$", "one-condition", ("Мод ба цагийг нэмж болохгүй.", "Wood and hours cannot be added."))],
             (f"Мөр бүр нэг нөхцөл өгнө. Мод: ${iq(*p[:2], LE, p[2])}$. Ажил: ${iq(*q[:2], LE, q[2])}$.", f"Each row gives one condition. Wood: ${iq(*p[:2], LE, p[2])}$. Work: ${iq(*q[:2], LE, q[2])}$."),
             ("$x$ ширээ, $y$ сандалд нийт хэдэн метр мод орох вэ?", "How many metres of wood do $x$ tables and $y$ chairs take?"), [chk(*p[:2], LE, p[2], 1, 1), chk(*q[:2], LE, q[2], 1, 1), f"Eq({p[0]}*2 + {p[1]}*3, {2*p[0] + 3*p[1]})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Шийдийн муж ба оройнууд", "Regions and their corners"),
          ("Мужийн орой нь хилийн хоёр шулууны огтлолцол бөгөөд бүх нөхцөлийг хангана.", "A corner is where two boundaries meet, and it satisfies every condition."),
          ("Шийдийн мужийн оройнуудыг олж, дүрсийг нь судлах.", "Find the corners of a solution region and study its shape."),
          ("Хилийн хоёр шулууны системийг бодоод, олсон цэгийг үлдсэн нөхцөлөөр шалгана.", "Solve the system of two boundaries, then check the point in the other conditions."))


@G_.kind("multi-step", 1, [(2, 3, 12), (1, 4, 8), (5, 2, 20)])
def _(a, b, c):
    x, y = Q(c, a), Q(c, b)
    s = x * y / 2
    return P(f"$x \\ge 0$, $y \\ge 0$, ${iq(a, b, LE, c)}$ системийн шийдийн муж гурвалжин болно. Талбайг нь олоорой.", f"The solution region of $x \\ge 0$, $y \\ge 0$, ${iq(a, b, LE, c)}$ is a triangle. Find its area.",
             f"${rat(s)}$", [(f"${rat(x*y)}$", "partial-answer", ("Хагасыг нь авах үлджээ.", "It still has to be halved.")), (f"${rat(x + y)}$", "wrong-reason", ("Катетуудыг нэмэхгүй, үржүүлнэ.", "The legs are multiplied, not added.")), (f"${rat(Q(a*b, 2))}$", "wrong-line", ("Коэффициентууд нь катетын урт биш.", "The coefficients are not the legs.")), (f"${c}$", "arith"), (f"${rat(s + 2)}$", "arith")],
             (f"Хил тэнхлэгүүдийг ${pt(x, 0)}$, ${pt(0, y)}$ цэгт огтолно. $\\frac{{1}}{{2}} \\cdot {x} \\cdot {y} = {rat(s)}$.", f"The boundary meets the axes at ${pt(x, 0)}$ and ${pt(0, y)}$. $\\frac{{1}}{{2}} \\cdot {x} \\cdot {y} = {rat(s)}$."),
             ("Гурвалжны хоёр катет тэнхлэгүүд дээр байрлана.", "The two legs lie on the axes."), [on(a, b, c, x, 0), on(a, b, c, 0, y), f"Eq({S(x)}*{S(y)}/2, {S(s)})"])


@G_.kind("direct", 2, [((2, 1, 8), (1, 2, 10)), ((3, 1, 9), (1, 1, 5)), ((1, 3, 12), (2, 1, 9))])
def _(p, q):
    x, y = cross(p, q)
    return P(f"Мужийн нэг орой ${ex(*p[:2])} = {p[2]}$ ба ${ex(*q[:2])} = {q[2]}$ шулууны огтлолцол дээр байна. Энэ оройг олоорой.", f"One corner of a region is where the lines ${ex(*p[:2])} = {p[2]}$ and ${ex(*q[:2])} = {q[2]}$ meet. Find this corner.",
             f"${pt(x, y)}$", [(f"${pt(y, x)}$", "swap-xy"), (f"${pt(Q(p[2], p[0]), 0)}$", "partial-answer", ("Энэ цэг зөвхөн нэг шулуун дээр оршино.", "This point is on one line only.")), (f"${pt(x + 1, y - 1)}$", "arith"), (f"${pt(0, p[2])}$", "partial-answer", ("Энэ цэг зөвхөн нэг шулуун дээр оршино.", "This point is on one line only.") if p[1] == 1 else ("Энэ цэг аль ч шулуун дээр оршихгүй.", "This point is on neither line."))],
             (f"Системийг бодвол $x = {x}$, $y = {y}$. Шалгалт: ${p[0]*x} + {p[1]*y} = {p[2]}$, ${q[0]*x} + {q[1]*y} = {q[2]}$.", f"Solving the system gives $x = {x}$, $y = {y}$. Check: ${p[0]*x} + {p[1]*y} = {p[2]}$ and ${q[0]*x} + {q[1]*y} = {q[2]}$."),
             ("Нэг хувьсагчийг илэрхийлж нөгөө тэгшитгэлд орлуулаарай.", "Express one variable and substitute."), [on(*p, x, y), on(*q, x, y)])


def quad(p, q):
    """Corners of x >= 0, y >= 0, p, q (both <=): origin, x-axis, crossing, y-axis."""
    x, y = cross(p, q)
    a, b = min(Q(p[2], p[0]), Q(q[2], q[0])), min(Q(p[2], p[1]), Q(q[2], q[1]))
    return [(Q(0), Q(0)), (a, Q(0)), (x, y), (Q(0), b)]


@G_.kind("figure", 1, [((2, 1, 12), (1, 2, 12)), ((1, 1, 9), (1, 4, 24)), ((3, 1, 15), (1, 1, 7))])
def _(p, q):
    v = quad(p, q)
    x, y = v[2]
    return P(f"Будсан мужийн нэг орой тэнхлэг дээр оршихгүй. Тэр оройн координатыг уншиж, $x + y$-ийн утгыг олоорой.", "One corner of the shaded region is not on an axis. Read its coordinates and find $x + y$ there.",
             f"${x + y}$", [(f"${x}$", "partial-answer"), (f"${y}$", "partial-answer"), (f"${v[1][0]}$", "wrong-reason", ("Энэ орой $x$ тэнхлэг дээр байна.", "This corner is on the $x$-axis.")), (f"${v[3][1]}$", "wrong-reason", ("Энэ орой $y$ тэнхлэг дээр байна.", "This corner is on the $y$-axis.")), (f"${x*y}$", "arith")],
             (f"Орой ${pt(x, y)}$, иймд $x + y = {x + y}$.", f"The corner is ${pt(x, y)}$, so $x + y = {x + y}$."), ("Хоёр налуу хил хаана огтлолцож байна вэ?", "Where do the two sloping boundaries meet?"),
             [on(*p, x, y), on(*q, x, y), f"Eq({x} + {y}, {x + y})"], fig=show([(1, 0, GE, 0), (0, 1, GE, 0), (*p[:2], LE, p[2]), (*q[:2], LE, q[2])], x=(-1, 10), y=(-1, 10)))


@G_.kind("multi-step", 3, [((2, 1, 8), (1, 2, 10)), ((1, 1, 6), (1, 3, 12)), ((3, 2, 12), (1, 2, 8))])
def _(p, q):
    v = quad(p, q)
    far = (max(Q(p[2], p[0]), Q(q[2], q[0])), Q(0))
    up = (Q(0), max(Q(p[2], p[1]), Q(q[2], q[1])))
    return P(f"$x \\ge 0$, $y \\ge 0$, ${iq(*p[:2], LE, p[2])}$, ${iq(*q[:2], LE, q[2])}$ мужийн бүх оройг олоорой.", f"Find all the corners of the region $x \\ge 0$, $y \\ge 0$, ${iq(*p[:2], LE, p[2])}$, ${iq(*q[:2], LE, q[2])}$.",
             pts(v), [(pts([v[0], far, v[2], v[3]]), "fake-corner"), (pts([v[0], v[1], v[2], up]), "fake-corner"), (pts([v[0], v[1], v[3]]), "partial-answer", ("Хоёр налуу хилийн огтлолцлыг орхижээ.", "The crossing of the two sloping boundaries was left out."))],
             (f"Налуу хилүүд ${pt(*v[2])}$ цэгт огтлолцоно. $x$ тэнхлэг дээр ${pt(*v[1])}$, $y$ тэнхлэг дээр ${pt(*v[3])}$. ${pt(*far)}$, ${pt(*up)}$ нь нэг нөхцөлийг зөрчинө.", f"The sloping boundaries meet at ${pt(*v[2])}$. On the $x$-axis we get ${pt(*v[1])}$ and on the $y$-axis ${pt(*v[3])}$. ${pt(*far)}$ and ${pt(*up)}$ break one of the conditions."),
             ("Тэнхлэг бүр дээр хоёр хилийн аль нь түрүүлж тааралдах вэ?", "On each axis, which boundary comes first?"),
             [on(*p, *v[2]), on(*q, *v[2]), *[c for w in v for c in (chk(*p[:2], LE, p[2], *w), chk(*q[:2], LE, q[2], *w))], f"Not(And({chk2((*p[:2], LE, p[2]), far)}, {chk2((*q[:2], LE, q[2]), far)}))", f"Not(And({chk2((*p[:2], LE, p[2]), up)}, {chk2((*q[:2], LE, q[2]), up)}))"])


@G_.kind("compare", 2, [((1, 2, 8), (1, 0, 6), (1, 1, 6)), ((2, 1, 10), (0, 1, 4), (1, 1, 8)), ((1, -1, 1), (1, 0, 5), (1, 2, 12))])
def _(p, q, r):
    x, y = cross(p, q)
    v = r[0] * x + r[1] * y
    good = v <= r[2]
    G, H_ = (YES, NO) if good else (NO, YES)
    f = lambda w, n: j2(w, f"${ex(*r[:2])} = {n}$")
    return P(f"Мужийн нөхцөлүүд: ${iq(*p[:2], LE, p[2])}$, ${iq(*q[:2], LE, q[2])}$, ${iq(*r[:2], LE, r[2])}$. Эхний хоёр хил ${pt(x, y)}$ цэгт огтлолцоно. Энэ цэг мужийн орой мөн үү? Гурав дахь нөхцөлийн зүүн талыг бодож үзүүлээрэй.", f"A region is given by ${iq(*p[:2], LE, p[2])}$, ${iq(*q[:2], LE, q[2])}$, ${iq(*r[:2], LE, r[2])}$. The first two boundaries meet at ${pt(x, y)}$. Is this point a corner of the region? Show it by working out the left side of the third condition.",
             f(G, v), [(f(H_, v), "fake-corner" if not good else "wrong-reason", ("Гарсан тоог гурав дахь нөхцөлтэй жишээрэй.", "Compare the number with the third condition.")), (f(H_, r[2]), "arith"), (f(G, v + 1), "arith"), (f(H_, v - 2), "arith")],
             (f"${ex(*r[:2])} = {v}$, ${v} {LE if good else '>'} {r[2]}$. {'Нөхцөл биелж байна.' if good else 'Нөхцөл зөрчигдсөн тул орой биш.'}", f"${ex(*r[:2])} = {v}$ and ${v} {LE if good else '>'} {r[2]}$. {'The condition holds.' if good else 'The condition is broken, so it is not a corner.'}"),
             ("Орой бүх нөхцөлийг хангах ёстой.", "A corner must satisfy every condition."), [on(*p, x, y), on(*q, x, y), chk(*r[:2], LE, r[2], x, y, want=good)])


@G_.kind("explain", 2, [(("x \\ge 1", "y \\ge x"), 1, [(1, 0, GE, 1), (-1, 1, GE, 0)]), (("x \\ge 0", "y \\ge 0", "3x + y \\le 6"), 0, [(1, 0, GE, 0), (0, 1, GE, 0), (3, 1, LE, 6)]), (("x \\ge 0", "y \\le 4", "y \\ge 1"), 1, [(1, 0, GE, 0), (0, 1, LE, 4), (0, 1, GE, 1)])])
def _(q, i, e):
    O = [("Хязгаартай", "bounded"), ("Хязгааргүй", "unbounded")]
    s = ", ".join(f"${t}$" for t in q)
    far = (100, 200) if len(q) == 2 else (100, 2)
    why = [("Муж гурвалжин: $x$ нь $0$-ээс $2$, $y$ нь $0$-ээс $6$ хүртэл л байна.", "The region is a triangle: $x$ runs only from $0$ to $2$ and $y$ from $0$ to $6$."), (f"$x$ хэчнээн ч их байж болно. Жишээ нь ${pt(*far)}$ цэг бүх нөхцөлийг хангана.", f"$x$ can be as large as we like. For example ${pt(*far)}$ satisfies every condition.")][i]
    ck = [chk(*t, *far) for t in e] if i else ["Eq(3*2 + 0, 6)", "3*Rational(21,10) + 0 > 6", "3*0 + 7 > 6"]
    return P(f"{s} системийн шийдийн муж хязгаартай дүрс үү, эсвэл хязгааргүй үргэлжлэх үү?", f"Is the solution region of {s} bounded, or does it go on for ever?",
             O[i], [(O[1 - i], "wrong-reason", ("Маш том $x$ аваад туршаарай.", "Try a very large $x$.")), (("Хоосон", "empty"), "one-condition", ("Бүх нөхцөлийг хангах цэг байгаа.", "There are points that satisfy everything.")), (("Ганц цэг", "a single point"), "wrong-reason", ("Нөхцөлийг хангах цэг олон бий.", "Many points satisfy the conditions."))],
             why, ("$x$ эсвэл $y$-ийг хязгааргүй өсгөж болох уу?", "Can $x$ or $y$ grow without end?"), ck)


@G_.kind("figure", 3, [((3, 2, 12),), ((3, 4, 24),), ((5, 3, 15),)])
def _(p):
    a, b, c = p
    x, y = Q(c, a), Q(c, b)
    f = lambda q, u, v, w: f"$x {u} 0,\\ y {v} 0,\\ {iq(q[0], q[1], w, c)}$"
    return P("Будсан гурвалжны талууд мужид багтана. Гурвалжныг бүхэл коэффициенттэй гурван тэнцэтгэл бишийн системээр бичээрэй. Коэффициентууд нь $1$-ээс өөр ерөнхий хуваагчгүй байна.", "Write the shaded triangle, boundary included, as a system of three inequalities with whole-number coefficients. The coefficients have no common factor other than $1$.",
             f(p, GE, GE, LE), [(f((b, a), GE, GE, LE), "swap-coefficients"), (f(p, GE, GE, GE), "wrong-side"), (f(p, LE, LE, LE), "wrong-side", ("Гурвалжинд $x$, $y$ сөрөг биш байна.", "In the triangle $x$ and $y$ are not negative.")), (f"${iq(a, b, LE, c)}$", "one-condition")],
             (f"Налуу хил ${pt(x, 0)}$, ${pt(0, y)}$ цэгийг дайрна: ${ex(a, b)} = {c}$. $(1,\\ 1)$ цэг мужид оршино: ${a+b} \\le {c}$.", f"The sloping side passes through ${pt(x, 0)}$ and ${pt(0, y)}$: ${ex(a, b)} = {c}$. The point $(1,\\ 1)$ is inside: ${a+b} \\le {c}$."),
             ("Гурвалжны хоёр тал тэнхлэгүүд дээр байна. Гурав дахь талын тэгшитгэлийг олоорой.", "Two sides are on the axes. Find the equation of the third."), [on(a, b, c, x, 0), on(a, b, c, 0, y), chk(a, b, LE, c, 1, 1)], fig=show([(1, 0, GE, 0), (0, 1, GE, 0), (a, b, LE, c)], x=(-2, 9), y=(-2, 9)))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Хамгийн сайн хувилбар", "The best plan"),
         ("Шугаман илэрхийллийн хамгийн их, хамгийн бага утга мужийн орой дээр гарна.", "A linear expression takes its largest and smallest values at the corners."),
         ("Мужийн оройнууд дээр ашиг, зардлыг тооцож, хамгийн сайныг олох.", "Work out profit or cost at the corners and pick the best."),
         ("Орой бүрийг илэрхийлэлд орлуулаад утгуудыг жишнэ.", "Substitute every corner into the expression and compare."))


def score(cf, v):
    return [cf[0] * x + cf[1] * y for x, y in v]


@G.kind("direct", 1, [((9, 5), [(0, 0), (12, 0), (6, 12), (0, 20)]), ((6, 4), [(0, 0), (5, 0), (3, 4), (0, 6)]), ((8, 2), [(0, 0), (5, 0), (3, 4), (0, 6)])])
def _(cf, v):
    s = score(cf, v)
    m = max(s)
    i = s.index(m)
    w = sorted(set(s) - {m, 0}, reverse=True)
    T = table(["$(x,\\ y)$", *[f"${pt(*p)}$" for p in v]], [["$P$", *["?"] * 4]])
    e = f"P = {cf[0]}x + {cf[1]}y"
    return P(f"Мужийн оройнууд хүснэгтэд байна. ${e}$-ийн хамгийн их утгыг олоорой.{T}", f"The table lists the corners of a region. Find the largest value of ${e}$.{T}",
             f"${m}$", [*[(f"${k}$", "not-best") for k in w], (f"${cf[0]*max(p[0] for p in v) + cf[1]*max(p[1] for p in v)}$", "fake-corner", ("Хамгийн их $x$, хамгийн их $y$ нэг цэгт байхгүй.", "The largest $x$ and the largest $y$ are not at the same point."))],
             (f"$P$-ийн утгууд дарааллаараа ${', '.join(map(str, s))}$. Хамгийн их нь ${pt(*v[i])}$ оройд ${m}$.", f"The values of $P$ are ${', '.join(map(str, s))}$ in turn. The largest is ${m}$, at ${pt(*v[i])}$."),
             ("Орой бүрд $P$-г бодоорой.", "Work out $P$ at every corner."), [f"Eq(Max({', '.join(f'{cf[0]}*{x} + {cf[1]}*{y}' for x, y in v)}), {m})"])


@G.kind("figure", 2, [([(1, 1, LE, 8), (1, 0, GE, 2), (0, 1, GE, 1)], (4, 3), 0), ([(1, 1, LE, 7), (1, 0, GE, 1), (0, 1, GE, 2)], (2, 5), 1), ([(1, 2, LE, 11), (1, 0, GE, 1), (0, 1, GE, 1)], (5, 2), 0)])
def _(e, cf, mx):
    p, u, w = e
    a, b = u[3], w[3]
    v = [(a, b), (Q(p[3] - p[1] * b, p[0]), b), (a, Q(p[3] - p[0] * a, p[1]))]
    s = score(cf, v)
    m = max(s) if mx else min(s)
    i = s.index(m)
    n = ("хамгийн их", "largest") if mx else ("хамгийн бага", "smallest")
    q = "P" if mx else "C"
    return P(f"Будсан муж дээр ${q} = {cf[0]}x + {cf[1]}y$-ийн {n[0]} утгыг олоорой.", f"Find the {n[1]} value of ${q} = {cf[0]}x + {cf[1]}y$ on the shaded region.",
             f"${m}$", [*[(f"${k}$", "not-best") for k in s if k != m], ("$0$", "fake-corner", ("$(0,\\ 0)$ цэг мужид байхгүй.", "$(0,\\ 0)$ is not in the region.")), (f"${m + cf[0]}$", "arith")],
             (f"Оройнууд: {pts(v)}. Утгууд нь ${', '.join(map(str, s))}$. {n[0].capitalize()} нь ${m}$.", f"The corners are {pts(v)}. The values are ${', '.join(map(str, s))}$. The {n[1]} is ${m}$."),
             ("Гурван оройн координатыг эхлээд уншаарай.", "Read the coordinates of the three corners first."), [f"Eq({'Max' if mx else 'Min'}({', '.join(f'{cf[0]}*{x} + {cf[1]}*{y}' for x, y in v)}), {m})", *[chk(*t, *c) for t in e for c in v]], fig=show(e, x=(-1, 10), y=(-1, 10)))


@G.kind("reverse", 3, [((12, 0), (6, 12), 5), ((5, 0), (3, 4), 3), ((8, 0), (2, 9), 4)])
def _(p, q, b):
    a = Q(b * q[1], p[0] - q[0])
    return P(f"$P = ax + {b}y$ нь ${pt(*p)}$ ба ${pt(*q)}$ хоёр оройд ижил утгатай. $a$-г олоорой.", f"$P = ax + {b}y$ has the same value at the corners ${pt(*p)}$ and ${pt(*q)}$. Find $a$.",
             f"$a = {rat(a)}$", [(f"$a = {b}$", "wrong-reason", ("$a$ ба $y$-ийн коэффициент тэнцүү байх албагүй.", "$a$ need not equal the coefficient of $y$.")), (f"$a = {rat(Q(b*q[1], p[0]))}$", "arith", (f"Баруун талын ${q[0]}a$-г орхижээ.", f"The ${q[0]}a$ on the right was left out.")), (f"$a = {rat(Q(b*q[1], p[0] + q[0]))}$", "sign-lost"), (f"$a = {b*q[1]}$", "partial-answer")],
             (f"${p[0]}a = {q[0]}a + {b} \\cdot {q[1]}$, ${p[0]-q[0]}a = {b*q[1]}$, $a = {rat(a)}$. Тэгвэл энэ хоёр оройг холбосон талын бүх цэгт $P$ ижил.", f"${p[0]}a = {q[0]}a + {b} \\cdot {q[1]}$, ${p[0]-q[0]}a = {b*q[1]}$, so $a = {rat(a)}$. Then $P$ is the same all along the side between the two corners."),
             ("Хоёр оройд $P$-г $a$-аар илэрхийлээд тэнцүүлээрэй.", "Write $P$ at both corners in terms of $a$ and set them equal."), [f"Eq({S(a)}*{p[0]}, {S(a)}*{q[0]} + {b}*{q[1]})"])


@G.kind("modelling", 3, [((2, 1, 8), (1, 2, 10), (5000, 4000)), ((1, 1, 6), (1, 3, 12), (3000, 4000)), ((3, 2, 12), (1, 2, 8), (6000, 5000))])
def _(p, q, cf):
    v = quad(p, q)
    s = score(cf, v)
    m = max(s)
    assert s[2] == m and s.count(m) == 1
    x, y = v[2]
    f = lambda a, b, c: (f"$x = {a}$, $y = {b}$, ${big(c)}$ төгрөг", f"$x = {a}$, $y = {b}$, ${big(c)}$ tugriks")
    o = [k for k in (1, 3)]
    rows = lambda a, b, c: [[a, f"${p[0]}$", f"${p[1]}$", f"${p[2]}$"], [b, f"${q[0]}$", f"${q[1]}$", f"${q[2]}$"], [c, f"${cf[0]}$", f"${cf[1]}$", "?"]]
    t = table(["", "Тавиур", "Хайрцаг", "Нийт"], rows("Банз", "Цаг", "Ашиг, төгрөг"))
    e = table(["", "Shelf", "Box", "Total"], rows("Boards", "Hours", "Profit, tugriks"))
    return P(f"Цех $x$ тавиур, $y$ хайрцаг хийнэ. Хүснэгтэд нэг бүрд орох банз, цаг, олох ашиг, мөн байгаа нөөцийг өгчээ.{t}Хамгийн их ашигтай төлөвлөгөө ба ашгийг олоорой.",
             f"A workshop makes $x$ shelves and $y$ boxes. The table shows the boards, hours and profit for each one, and what is available.{e}Find the plan with the largest profit, and the profit.",
             f(x, y, m), [(f(*v[1], s[1]), "not-best"), (f(*v[3], s[3]), "not-best"), (f(y, x, cf[0] * y + cf[1] * x) if x != y else f(x + 1, y, m + cf[0]), "swap-xy", ("Энэ төлөвлөгөөнд банз хүрэхгүй.", "There are not enough boards for this plan.")), (f(v[1][0], v[3][1], cf[0] * v[1][0] + cf[1] * v[3][1]), "fake-corner")],
             (f"${iq(*p[:2], LE, p[2])}$, ${iq(*q[:2], LE, q[2])}$. Оройнууд {pts(v)}, ашиг ${',\\ '.join(big(k) for k in s)}$.", f"${iq(*p[:2], LE, p[2])}$, ${iq(*q[:2], LE, q[2])}$. The corners are {pts(v)} with profits ${',\\ '.join(big(k) for k in s)}$."),
             ("Банз, цаг тус бүрд нэг тэнцэтгэл биш бичээд оройнуудыг олоорой.", "Write one inequality for boards and one for hours, then find the corners."), [on(*p, x, y), on(*q, x, y), f"Eq(Max({', '.join(f'{cf[0]}*{a} + {cf[1]}*{b}' for a, b in v)}), {m})"])


@G.kind("multi-step", 3, [((2, 1, 10), (1, 3, 12), (3, 4)), ((3, 2, 13), (1, 2, 8), (5, 4)), ((2, 3, 16), (3, 1, 9), (5, 4))])
def _(p, q, cf):
    al = [(x, y) for x in range(0, 20) for y in range(0, 20) if p[0] * x + p[1] * y <= p[2] and q[0] * x + q[1] * y <= q[2]]
    s = sorted(((cf[0] * x + cf[1] * y, x, y) for x, y in al), reverse=True)
    assert s[0][0] > s[1][0], s[:3]
    c = cross(p, q)
    assert c[0].q > 1 or c[1].q > 1
    m, x, y = s[0]
    r = (int(c[0] + 1), int(c[1]) + 1)
    return P(f"$x$, $y$ бүхэл бөгөөд сөрөг биш. ${iq(*p[:2], LE, p[2])}$, ${iq(*q[:2], LE, q[2])}$. Хилүүд бүхэл биш цэгт огтлолцдог. $P = {cf[0]}x + {cf[1]}y$ хамгийн их байх $(x,\\ y)$ хосыг олоорой.", f"$x$ and $y$ are whole numbers, not negative. ${iq(*p[:2], LE, p[2])}$, ${iq(*q[:2], LE, q[2])}$. The boundaries do not meet at whole numbers. Find the pair $(x,\\ y)$ that makes $P = {cf[0]}x + {cf[1]}y$ largest.",
             f"${pt(x, y)}$", [(f"${pt(*r)}$", "fake-corner"), (f"${pt(s[1][1], s[1][2])}$", "not-best", (f"Энд $P = {s[1][0]}$. Үүнээс их утга бий.", f"Here $P = {s[1][0]}$. A larger value exists.")), (f"${pt(s[2][1], s[2][2])}$", "not-best", (f"Энд $P = {s[2][0]}$. Үүнээс их утга бий.", f"Here $P = {s[2][0]}$. A larger value exists.")), (f"${pt(*c)}$", "wrong-reason", ("Энэ цэгийн координат бүхэл биш.", "The coordinates are not whole numbers."))],
             (f"Хилүүд ${pt(*c)}$ цэгт огтлолцоно. Ойролцоох зөвшөөрөгдсөн бүхэл цэгүүдээс ${pt(x, y)}$ хамгийн их $P = {m}$ өгнө, дараагийнх нь ${pt(s[1][1], s[1][2])}$, $P = {s[1][0]}$.", f"The boundaries meet at ${pt(*c)}$. Among the allowed whole points nearby, ${pt(x, y)}$ gives the largest $P = {m}$. The next is ${pt(s[1][1], s[1][2])}$ with $P = {s[1][0]}$."),
             ("Огтлолцлын цэгийн ойролцоох бүхэл цэгүүдийг шалгаарай.", "Check the whole points near the crossing."), [f"Eq(Max({', '.join(str(k[0]) for k in s[:8])}), {cf[0]}*{x} + {cf[1]}*{y})", chk(*p[:2], LE, p[2], x, y), chk(*q[:2], LE, q[2], x, y), f"Not(And({chk2((*p[:2], LE, p[2]), r)}, {chk2((*q[:2], LE, q[2]), r)}))"])


@G.kind("compare", 3, [([(0, 0), (5, 0), (3, 4), (0, 6)], 5), ([(0, 0), (6, 0), (4, 5), (0, 7)], 2), ([(0, 0), (8, 0), (5, 6), (0, 9)], 3)])
def _(v, b):
    p, q = v[1], v[2]
    e = Q(b * q[1], p[0] - q[0])
    k = int(e) + 1
    return P(f"Мужийн оройнууд {pts(v)}. $P = kx + {b}y$ хамгийн их утгаа зөвхөн ${pt(*p)}$ цэгт авах хамгийн бага бүхэл $k$-г олоорой.", f"A region has corners {pts(v)}. Find the smallest whole number $k$ for which $P = kx + {b}y$ is largest at ${pt(*p)}$ only.",
             f"$k = {k}$", [(f"$k = {rat(e)}$", "boundary", ("Энэ үед хоёр оройд утга тэнцэнэ.", "Then the two corners tie.")), (f"$k = {k + 1}$", "arith", ("Үүнээс бага утга тохирно.", "A smaller value works.")), (f"$k = {int(Q(b*v[3][1], p[0])) + 1}$", "not-best", (f"${pt(*q)}$ оройг ч давах ёстой.", f"It must also beat the corner ${pt(*q)}$.")), (f"$k = {b*q[1]}$", "partial-answer")],
             (f"${p[0]}k > {q[0]}k + {b*q[1]}$, ${p[0]-q[0]}k > {b*q[1]}$, $k > {rat(e)}$. ${p[0]}k > {b*v[3][1]}$ ч биелнэ. Хамгийн бага бүхэл утга ${k}$.", f"${p[0]}k > {q[0]}k + {b*q[1]}$, ${p[0]-q[0]}k > {b*q[1]}$, so $k > {rat(e)}$. Then ${p[0]}k > {b*v[3][1]}$ holds too. The smallest whole number is ${k}$."),
             (f"${pt(*p)}$ дээрх $P$-г бусад оройнхтой жишээрэй.", f"Compare $P$ at ${pt(*p)}$ with the other corners."), [f"{k}*{p[0]} > {k}*{q[0]} + {b}*{q[1]}", f"{k}*{p[0]} > {b}*{v[3][1]}", f"{k-1}*{p[0]} <= {k-1}*{q[0]} + {b}*{q[1]}"])


# ---------------------------------------------------------------- H
H = Part("H", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Алдааг олж, зөв хариуг бичнэ.", "Find the mistake and write the right answer."),
         ("Муж, систем, нөхцөл бичихэд гардаг түгээмэл алдааг таних.", "Recognise the usual mistakes with regions, systems and constraints."),
         ("Нэг цэг орлуулж шалгахад ихэнх алдаа илэрнэ.", "Testing a single point uncovers most mistakes."))


@H.kind("find-the-mistake", 2, [((2, -1, ">", 4),), ((1, -3, GE, 6),), ((-3, -1, "<", 2),)])
def _(q):
    a, b, s, c = q
    m, k, t = Q(-a, b), Q(c, b), FLIP[s]
    w = ("дээд", "above") if s in (">", GE) else ("доод", "below")
    r = ("доод", "below") if s in (">", GE) else ("дээд", "above")
    f = lambda side, e: (f"{side[0]} тал, ${e}$", f"{side[1]}, ${e}$")
    return P(f"Дорж ${iq(*q)}$ мужийг зурахдаа «тэмдэг нь ${s}$ тул шулууны {w[0]} талыг будна» гэв. $y$-ийг ганцааранг нь үлдээж, аль талыг будахыг бичээрэй.", f"To graph ${iq(*q)}$ Dorj said “the sign is ${s}$, so I shade {w[1]} the line”. Rewrite it with $y$ alone and say which side to shade.",
             f(r, yq(m, t, k)), [(f(w, yq(m, s, k)), "sign-not-flipped"), (f(r, yq(m, t, -k)), "sign-lost"), (f(w, yq(-m, s, k)), "sign-lost"), (f(r, yq(-m, t, k)), "sign-lost")],
             (f"$y$-ийн коэффициент сөрөг тул тэмдэг эргэнэ: ${yq(m, t, k)}$. {r[0].capitalize()} талыг будна.", f"The coefficient of $y$ is negative, so the sign reverses: ${yq(m, t, k)}$. Shade {r[1]} the line."),
             ("Тэмдгийг $y$ ганцаараа байхад л уншина.", "Read the sign only when $y$ is alone."), [on(a, b, c, 0, k), on(a, b, c, 1, m + k), chk(*q, 0, k + (1 if t in (">", GE) else -1)), chk(*q, 0, k - (1 if t in (">", GE) else -1), want=False)])


@H.kind("find-the-mistake", 1, [((1, 5), (2, 1), ">"), ((3, -1), (2, -4), "<"), ((-2, 1), (Q(1, 2), -1), ">")])
def _(p, l, s):
    m, b = l
    x, y = p
    g, w = m * x + b, m * y + b
    good, wr = ok(-m, 1, s, b, x, y), ok(-m, 1, s, b, y, x)
    assert good and not wr
    f = lambda u, n, k: j2(u, f"${n} {s} {rat(k)}$")
    return P(f"Номин ${pt(*p)}$ цэгийг ${yq(m, s, b)}$ тэнцэтгэл бишид орлуулаад ${x} {s} {rat(w)}$ гэж гаргаж, «худал, шийд биш» гэв. Зөв орлуулгыг хийж, цэг шийд мөн эсэхийг бичээрэй.", f"Nomin substituted ${pt(*p)}$ into ${yq(m, s, b)}$, got ${x} {s} {rat(w)}$ and said “false, not a solution”. Substitute correctly and say whether the point is a solution.",
             j2(("Шийд мөн", "it is a solution"), f"${y} {s} {rat(g)}$"), [(j2(("Шийд биш", "it is not a solution"), f"${x} {s} {rat(w)}$"), "swap-xy"), (j2(("Шийд биш", "it is not a solution"), f"${y} {s} {rat(g)}$"), "wrong-reason", ("Энэ тэнцэтгэл биш үнэн байна.", "This inequality is true.")), (j2(("Шийд мөн", "it is a solution"), f"${x} {s} {rat(w)}$"), "swap-xy")],
             (f"$x = {x}$, $y = {y}$: ${y} {s} {rat(m)} \\cdot {par(x)} {sg(b)} = {rat(g)}$, үнэн. Номин $x$, $y$-ийг сольсон.", f"$x = {x}$, $y = {y}$: ${y} {s} {rat(m)} \\cdot {par(x)} {sg(b)} = {rat(g)}$, which is true. Nomin swapped $x$ and $y$."),
             ("Хосын аль тоо нь $y$ вэ?", "Which number of the pair is $y$?"), [chk(-m, 1, s, b, x, y), f"Eq({S(m)}*({x}) + ({b}), {S(g)})"])


@H.kind("find-the-mistake", 2, [((2, GE, 0), (1, "<", 2)), ((-1, "<", 5), (1, GE, 1)), ((3, LE, -4), (-1, ">", 4))])
def _(u, v):
    e = [(-m, 1, s, b) for m, s, b in (u, v)]
    x, y = cross((*e[0][:2], e[0][3]), (*e[1][:2], e[1][3]))
    st, so = (u, v) if u[1] in "<>" else (v, u)
    f = lambda w, t: j2(w, f"${yq(*t)}$")
    return P(f"Сүхээ «${pt(x, y)}$ нь хоёр хилийн огтлолцол тул ${yq(*u)}$, ${yq(*v)}$ системийн шийд мөн» гэв. Энэ цэгт биелэхгүй тэнцэтгэл бишийг бичээрэй.", f"Sukhee says “${pt(x, y)}$ is where the two boundaries meet, so it is a solution of the system ${yq(*u)}$, ${yq(*v)}$”. Write the inequality that fails at this point.",
             f"${yq(*st)}$", [(f"${yq(*so)}$", "boundary", ("Энэ нь тэнцүүг зөвшөөрнө.", "This one allows equality.")), (("хоёулаа", "both"), "boundary", ("Нэг нь тэнцүүг зөвшөөрнө.", "One of them allows equality.")), (("аль нь ч биш", "neither"), "boundary", ("Тэмдгүүдийг анхааралтай хараарай.", "Look closely at the signs."))],
             (f"$x = {x}$ үед ${y} {st[1]} {y}$ гарч худал болно. Хил нь тасархай тул орой шийд биш.", f"At $x = {x}$ it says ${y} {st[1]} {y}$, which is false. That boundary is dashed, so the corner is not a solution."),
             ("Цэгийг хоёр тэнцэтгэл бишид орлуулаарай.", "Substitute the point into both."), [chk(-st[0], 1, st[1], st[2], x, y, want=False), chk(-so[0], 1, so[1], so[2], x, y)])


@H.kind("find-the-mistake", 1, [(3, 10, "роман", "өгүүллэг", "novels", "story books"), (5, 12, "сарнай", "алтанзул", "roses", "tulips"), (4, 15, "цамц", "малгай", "shirts", "hats")])
def _(a, c, m1, m2, e1, e2):
    return P(f"Сараа $x$ {m1}, $y$ {m2} авна. Дор хаяж ${a}$ {m1}, нийт хамгийн ихдээ ${c}$ ширхэг. Сараа $x \\le {a}$, $x + y \\le {c}$ гэж бичжээ. Буруу тэнцэтгэл бишийг засаж бичээрэй.", f"Saraa buys $x$ {e1} and $y$ {e2}: at least ${a}$ {e1} and at most ${c}$ items in all. Saraa wrote $x \\le {a}$, $x + y \\le {c}$. Correct the wrong inequality.",
             f"$x \\ge {a}$", [(f"$x + y \\ge {c}$", "at-least-at-most", ("Энэ нөхцөл зөв бичигдсэн байсан.", "That condition was already right.")), (f"$x > {a}$", "boundary", (f"Яг ${a}$ ширхэг авч болно.", f"Exactly ${a}$ is allowed.")), (f"$y \\ge {a}$", "swap-xy")],
             (f"«Дор хаяж ${a}$» гэдэг нь ${a}$ юм уу түүнээс олон: $x \\ge {a}$.", f"“At least ${a}$” means ${a}$ or more: $x \\ge {a}$."), (f"$x = {a+1}$ байж болох уу?", f"May $x$ be ${a+1}$?"), [f"{a+1} >= {a}", f"Not({a+1} <= {a})"])


@H.kind("find-the-mistake", 2, [(2, 1, 24, 0), (3, 2, 30, 1), (4, 5, 60, 2)])
def _(a, b, c, i):
    s = [("Нэг бялуунд ${a}$, нэг боовонд ${b}$ өндөг орно. Нийт ${c}$ өндөг бий.", "A cake takes ${a}$ eggs and a bun ${b}$. There are ${c}$ eggs.", "$x$ бялуу, $y$ боов", "$x$ cakes and $y$ buns"),
         ("Нэг дээлэнд ${a}$ м, нэг хантаазанд ${b}$ м даавуу орно. Нийт ${c}$ м даавуу бий.", "A deel takes ${a}$ m of cloth and a waistcoat ${b}$ m. There are ${c}$ m of cloth.", "$x$ дээл, $y$ хантааз", "$x$ deels and $y$ waistcoats"),
         ("Том майханд ${a}$, айлын майханд ${b}$ хүн унтана. Нийт ${c}$ хүнээс олон байрлуулахгүй.", "A small tent sleeps ${a}$ people and a family tent ${b}$. No more than ${c}$ people may stay.", "$x$ том майхан, $y$ айлын майхан", "$x$ small tents and $y$ family tents")][i]
    if i == 2:
        s = ("Жижиг майханд ${a}$, том майханд ${b}$ хүн унтана. Зусланд нийт ${c}$ хүнээс олон байж болохгүй.", s[1].replace("family", "big").replace("No more than ${c}$ people may stay.", "The camp may not have more than ${c}$ people."), "$x$ жижиг, $y$ том майхан дүүрэн", "$x$ small and $y$ big full tents")
    r = lambda t: t.replace("{a}", str(a)).replace("{b}", str(b)).replace("{c}", str(c))
    return P(f"{r(s[0])} {s[2]} байх нөхцөлийг Марал $x + y \\le {c}$ гэж бичив. Засаж бичээрэй.", f"{r(s[1])} For {s[3]} Maral wrote the condition $x + y \\le {c}$. Correct it.",
             f"${iq(a, b, LE, c)}$", [(f"${iq(b, a, LE, c)}$", "swap-coefficients"), (f"${iq(a, b, GE, c)}$", "at-least-at-most"), (f"$x + y \\le {a + b}$", "missing-coefficient")],
             (f"$x + y$ нь зүйлийн тоо, харин ${c}$ нь өөр нэгжтэй. Нэг бүрд орох хэмжээгээр үржүүлнэ: ${iq(a, b, LE, c)}$.", f"$x + y$ counts the items, but ${c}$ counts something else. Multiply by the amount for each: ${iq(a, b, LE, c)}$."),
             ("$x + y$ юуг тоолж байна вэ?", "What does $x + y$ count?"), [chk(a, b, LE, c, 1, 1), f"{a}*{c - 1} + {b} > {c}"])


@H.kind("find-the-mistake", 2, [(1, "<", 2, 0), (-1, GE, 1, 1), (2, ">", -1, 2)])
def _(m, s, b, k):
    # k: 0 the line type is wrong, 1 the side is wrong, 2 both
    d = {0: SOFT[s], 1: FLIP[s], 2: SOFT[FLIP[s]]}[k]
    ln = ("шулууныг тасархай болгоно", "make the line dashed") if s in "<>" else ("шулууныг бүтэн болгоно", "make the line solid")
    sd = ("нөгөө талыг будна", "shade the other side")
    bo = (f"{ln[0]}, {sd[0]}", f"{ln[1]} and {sd[1]}")
    O = [ln, sd, bo]
    nm = (f"шулуун {(DASH if s in '<>' else SOLID)[0]}, {'дээд' if s in ('>', GE) else 'доод'} тал", f"a {(DASH if s in '<>' else SOLID)[1]} line, the side {'above' if s in ('>', GE) else 'below'}")
    return P(f"Марал ${yq(m, s, b)}$ мужийг ингэж зуржээ. Юуг засах вэ?", f"Maral drew the region ${yq(m, s, b)}$ like this. What must be corrected?",
             O[k], [*[(O[i], "boundary" if i == 0 else "wrong-side", ("Шулууны төрөл, будсан талыг тус тусад нь шалгаарай.", "Check the type of the line and the shaded side separately.")) for i in range(3) if i != k], (("Алдаагүй", "nothing is wrong"), "wrong-reason", ("Тэнцэтгэл бишийн тэмдгийг зурагтай жишээрэй.", "Compare the sign with the picture."))],
             (f"${yq(m, s, b)}$ гэдэг нь {nm[0]}.", f"${yq(m, s, b)}$ means {nm[1]}."), ("Хил нь шийдэд орох уу? $y$ нь шулуунаас их үү, бага уу?", "Does the boundary count? Is $y$ above or below the line?"),
             [chk(-m, 1, s, b, 0, b, want=s in (LE, GE)), chk(-m, 1, s, b, 0, b + (1 if s in (">", GE) else -1)), f"{'Ne' if k else 'Eq'}({1 if (d in ('>', GE)) == (s in ('>', GE)) else 0}, 1)"], fig=show([(-m, 1, d, b)]))


@H.kind("find-the-mistake", 3, [((2, 1, 8), (1, 2, 10), (1, 1)), ((1, 1, 6), (1, 3, 12), (2, 3)), ((3, 2, 12), (1, 2, 8), (3, 4))])
def _(p, q, cf):
    v = quad(p, q)
    up = (Q(0), max(Q(p[2], p[1]), Q(q[2], q[1])))
    s = score(cf, v)
    m = max(s)
    w = cf[0] * up[0] + cf[1] * up[1]
    assert w > m
    e = f"P = {ex(*cf)}"
    return P(f"$x \\ge 0$, $y \\ge 0$, ${iq(*p[:2], LE, p[2])}$, ${iq(*q[:2], LE, q[2])}$ муж дээр Оюун ${e}$-ийн хамгийн их утгыг ${pt(*up)}$ цэгт ${w}$ гэж олжээ. Энэ цэг мужид байхгүй. Зөв утгыг олоорой.", f"For the region $x \\ge 0$, $y \\ge 0$, ${iq(*p[:2], LE, p[2])}$, ${iq(*q[:2], LE, q[2])}$ Oyun found the largest value of ${e}$ to be ${w}$ at ${pt(*up)}$. This point is not in the region. Find the right value.",
             f"${m}$", [(f"${w}$", "fake-corner"), (f"${s[1]}$", "not-best"), (f"${s[3]}$", "not-best"), (f"${m + 1}$", "arith"), (f"${m - 1}$", "arith")],
             (f"Жинхэнэ оройнууд {pts(v)}, утгууд нь ${', '.join(map(str, s))}$. Хамгийн их нь ${m}$.", f"The real corners are {pts(v)} with values ${', '.join(map(str, s))}$. The largest is ${m}$."),
             ("Орой болох цэг бүрийг бүх нөхцөлөөр шалгаарай.", "Check every candidate in all the conditions."), [f"Not(And({chk2((*p[:2], LE, p[2]), up)}, {chk2((*q[:2], LE, q[2]), up)}))", on(*p, *v[2]), on(*q, *v[2]), f"Eq(Max({', '.join(map(str, s))}), {cf[0]}*{v[s.index(m)][0]} + {cf[1]}*{v[s.index(m)][1]})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхам, өөрийн санаа шаардсан бодлого.", "Problems that need several steps and an idea of your own."),
         ("Муж, орой, параметрийг хослуулан ашиглах.", "Combine regions, corners and an unknown constant."),
         ("Эхлээд мужийг ойролцоогоор зурж үзээрэй.", "Sketch the region first."))


@X.kind("figure", 4, [((2, 1), (-1, 4), -1), ((1, 2), (-1, 4), -2), ((1, 1), (-2, 4), -1)])
def _(u, v, y0):
    e = [(-u[0], 1, LE, u[1]), (-v[0], 1, LE, v[1]), (0, 1, GE, y0)]
    f = lambda a, b, c: f"$y {a} {lin(*u)},\\ y {b} {lin(*v)},\\ y {c} {y0}$"
    return P("Будсан гурвалжны талууд мужид багтана. Гурвалжныг гурван тэнцэтгэл бишийн системээр бичээрэй.", "The sides of the shaded triangle belong to the region. Write the triangle as a system of three inequalities.",
             f(LE, LE, GE), [(f(GE, LE, GE), "wrong-side"), (f(LE, GE, GE), "wrong-side"), (f("<", "<", ">"), "boundary"), (f(LE, LE, LE), "wrong-side")],
             (f"Хилүүд $y = {lin(*u)}$, $y = {lin(*v)}$, $y = {y0}$. Гурвалжин эхний хоёрын доор, гурав дахийн дээр оршино.", f"The boundaries are $y = {lin(*u)}$, $y = {lin(*v)}$ and $y = {y0}$. The triangle is below the first two and above the third."),
             ("Гурван талын тэгшитгэлийг тус тусад нь бичээрэй.", "Write the equation of each side."), [chk(*t, 0, 0) for t in e], fig=show(e))


@X.kind("reverse", 4, [(2, 1, 16), (3, 2, 12), (1, 2, 25)])
def _(a, b, s):
    k2 = 2 * s * a * b
    k = int(Q(k2) ** Q(1, 2))
    assert k * k == k2
    return P(f"$x \\ge 0$, $y \\ge 0$, ${ex(a, b)} \\le k$ гурвалжны талбай ${s}$. $k$-г олоорой.", f"The triangle $x \\ge 0$, $y \\ge 0$, ${ex(a, b)} \\le k$ has area ${s}$. Find $k$.",
             f"$k = {k}$", [(f"$k = {s}$", "partial-answer", ("Энэ нь өгсөн талбай, $k$ биш.", "That is the given area, not $k$.")), (f"$k = {k2}$", "partial-answer", ("Энэ нь $k^2$.", "That is $k^2$.")), (f"$k = {2*s}$", "wrong-reason", ("Талбай нь катетуудын үржвэрийн хагас.", "The area is half the product of the legs.")), (f"$k = {k + 2}$", "arith")],
             (f"Катетууд ${F('k', a) if a > 1 else 'k'}$ ба ${F('k', b) if b > 1 else 'k'}$. ${F('k^2', 2*a*b)} = {s}$, $k^2 = {k2}$, $k = {k}$.", f"The legs are ${F('k', a) if a > 1 else 'k'}$ and ${F('k', b) if b > 1 else 'k'}$. ${F('k^2', 2*a*b)} = {s}$, $k^2 = {k2}$, so $k = {k}$."),
             ("Катетуудыг $k$-ээр илэрхийлээрэй.", "Write the legs in terms of $k$."), [f"Eq(Rational({k},{a})*Rational({k},{b})/2, {s})"])


@X.kind("reverse", 5, [(1, 8), (2, 9), (3, 10)])
def _(a, s):
    k = s - 2 * a
    return P(f"$x \\ge {a}$, $x + y \\le {s}$, $y \\ge x + k$ систем ядаж нэг шийдтэй байх хамгийн их $k$-г олоорой.", f"Find the largest $k$ for which the system $x \\ge {a}$, $x + y \\le {s}$, $y \\ge x + k$ has at least one solution.",
             f"$k = {k}$", [(f"$k = {s - a}$", "partial-answer", (f"Энэ нь $x = {a}$ үеийн хамгийн их $y$.", f"That is the largest $y$ at $x = {a}$.")), (f"$k = {s}$", "one-condition"), (f"$k = {k - 1}$", "boundary", ("Хил мужид орно, тул үүнээс их утга болно.", "The boundaries count, so a larger value works.")), (f"$k = {k + 1}$", "arith")],
             (f"$k \\le y - x$. Мужид $y - x$ хамгийн их байх цэг нь ${pt(a, s-a)}$ орой: ${s-a} - {a} = {k}$.", f"$k \\le y - x$. In the region $y - x$ is largest at the corner ${pt(a, s-a)}$: ${s-a} - {a} = {k}$."),
             ("$y - x$ аль цэгт хамгийн их болох вэ?", "At which point is $y - x$ largest?"), [f"{a} + {s-a} <= {s}", f"Eq({s-a} - {a}, {k})", f"Eq(2*{a} + {k}, {s})"])


@X.kind("explain", 5, [(3,), (4,), (5,)])
def _(n):
    return P(f"$|x| + |y| \\le {n}$ тэнцэтгэл бишийг хангах бүх цэг ямар дүрс үүсгэх вэ? Талбайг нь олоорой.", f"What shape is made by all the points with $|x| + |y| \\le {n}$? Find its area.",
             (f"квадрат, ${2*n*n}$", f"a square, ${2*n*n}$"), [((f"квадрат, ${4*n*n}$", f"a square, ${4*n*n}$"), "wrong-reason", (f"${pt(n, n)}$ цэг тохирохгүй.", f"The point ${pt(n, n)}$ does not fit.")), ((f"гурвалжин, ${rat(Q(n*n, 2))}$", f"a triangle, ${rat(Q(n*n, 2))}$"), "partial-answer", ("Энэ нь дөрөвний нэг хэсэг.", "That is one quarter of it.")), ((f"дугуй, ${n*n}\\pi$", f"a disc, ${n*n}\\pi$"), "wrong-reason", ("Хил нь шулуун хэрчмүүдээс тогтоно.", "The boundary is made of straight pieces."))],
             (f"$x \\ge 0$, $y \\ge 0$ хэсэгт $x + y \\le {n}$ гурвалжин, талбай нь ${F(n*n, 2)}$. Дөрвөн ижил хэсэг квадрат үүсгэнэ: $4 \\cdot {F(n*n, 2)} = {2*n*n}$.", f"Where $x \\ge 0$ and $y \\ge 0$ it is the triangle $x + y \\le {n}$ with area ${F(n*n, 2)}$. Four equal pieces make a square: $4 \\cdot {F(n*n, 2)} = {2*n*n}$."),
             ("Эхлээд зөвхөн $x \\ge 0$, $y \\ge 0$ хэсгийг авч үзээрэй.", "Start with the part where $x \\ge 0$ and $y \\ge 0$."), [f"Eq(4*Rational({n}*{n}, 2), {2*n*n})", f"Eq(sqrt({n}**2 + {n}**2)**2, {2*n*n})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
