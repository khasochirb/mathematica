# -*- coding: utf-8 -*-
"""Grade 9 · Piecewise and absolute-value graphs.

Skill: read, evaluate and build functions whose rule changes at a boundary: the
V graph of |x|, piecewise rules, step prices and tariffs with brackets.
What goes wrong: the sign inside the bars, the wrong piece at a boundary, both
pieces used at once, a solution kept that lies outside its piece, "each started
hour" priced proportionally, the higher rate charged on the whole amount.
Can do it: from a story or a graph write the pieces with their conditions, use
the right one, and check whether they meet.
"""
from bank_kit import F, P, Part, WHY, S, W, big, br, lin, plane, pt, rat, sg, table
from sympy import Rational as Q

UNIT, PREFIX = "piecewise-and-absolute-value-graphs", "g9-pw"
TITLE = ("Хэсэгчилсэн ба абсолют утгын график", "Piecewise & Absolute-Value Graphs")
BLURB = ("V хэлбэрийн график ба түүний шилжилт, хэсэгчилсэн функцийн утга ба график, шатлалтай үнэ, хэтэрсэн хэсгийг өөр үнээр бодох загвар.",
         "The V graph and its shifts, evaluating and graphing piecewise functions, step prices and tariffs with brackets.")
MASTERY = {
    "skill": ("Дүрэм нь хил дээр өөрчлөгддөг функцийг уншиж, утгыг олж, графикаар дүрсэлж, бодит байдлаас зохионо.",
              "Read, evaluate, graph and build functions whose rule changes at a boundary."),
    "mistakes": [
        ("Абсолют утгын доторх тэмдгийг буруу уншиж, оройг эсрэг тийш шилжүүлэх.", "Misreading the sign inside the bars and moving the vertex the wrong way."),
        ("Хилийн цэг дээр буруу томьёо хэрэглэх.", "Using the wrong piece at a boundary."),
        ("Нөхцөлд үл нийцэх шийдийг хасахгүй үлдээх.", "Keeping a solution that lies outside its piece."),
        ("Эхэлсэн цагийг бүтэн цагаар тооцохгүй байх.", "Not charging a started hour as a whole hour."),
        ("Хэтэрсэн хэсгийн үнийг нийт хэмжээнд хэрэглэх.", "Charging the higher rate on the whole amount."),
    ],
    "canDo": ("Өгүүлбэр эсвэл графикаас хэсэг бүрийн томьёог нөхцөлтэй нь бичиж, зөв хэсгийг хэрэглэн, хэсгүүд хил дээр нийлэх эсэхийг шалгана.",
              "From a story or a graph, write each piece with its condition, use the right one and check whether the pieces meet at the boundary."),
}
WHY.update({
    "inside-sign": ("Абсолют утгын доторх тоо оройг эсрэг тэмдгээр шилжүүлнэ.", "The number inside the bars moves the vertex with the opposite sign."),
    "outside-sign": ("Гадна талын тоо оройг бичигдсэн тэмдгээрээ босоо шилжүүлнэ.", "The number outside moves the vertex up or down exactly as written."),
    "swap-hk": ("Хэвтээ ба босоо шилжилтийг сольжээ.", "The horizontal and vertical shifts are swapped."),
    "opens-wrong": ("Гаруудын чиглэлийг буруу тогтоожээ: коэффициентын тэмдгийг хараарай.", "The arms go the other way: look at the sign of the coefficient."),
    "slope-of-arm": ("Гарын налалт буруу байна. Оройгоос нэг нэгж хажуу тийш шилжихэд $y$ хэдээр өөрчлөгдөхийг хараарай.", "The slope of the arm is wrong. Move one unit sideways from the vertex and see how $y$ changes."),
    "abs-negative": ("Абсолют утга сөрөг байж болохгүй.", "An absolute value is never negative."),
    "one-solution": ("V график тэгш хэмтэй тул хоёр цэг байна.", "The V is symmetric, so there are two points."),
    "wrong-piece": ("Буруу хэсгийн томьёог хэрэглэжээ. Нөхцөлийг эхлээд шалгаарай.", "The wrong piece was used. Check the conditions first."),
    "both-pieces": ("Оролт бүр зөвхөн нэг хэсэгт хамаарна.", "Each input belongs to just one piece."),
    "outside-piece": ("Энэ $x$ тухайн хэсгийн нөхцөлийг хангахгүй.", "This $x$ does not satisfy the condition of its piece."),
    "boundary": ("Хилийн утга аль хэсэгт хамаарахыг тэнцүүгийн тэмдэг заана.", "The equals sign shows which piece owns the boundary."),
    "proportional": ("Эхэлсэн цагийг бүтэн цагаар тооцно, хэсэгчлэн хуваахгүй.", "A started hour counts as a whole hour, it is not split."),
    "whole-at-high-rate": ("Өндөр үнэ зөвхөн хэтэрсэн хэсэгт үйлчилнэ.", "The higher rate applies only to the part above the limit."),
    "whole-at-low-rate": ("Хэтэрсэн хэсгийг өөр үнээр бодно.", "The part above the limit has a different rate."),
    "excess-only": ("Хязгаар хүртэлх хэсгийн төлбөрийг орхижээ.", "The charge for the part up to the limit was left out."),
    "one-step-off": ("Нэгээр зөрсөн байна. Дахин тоолоорой.", "It is out by one. Count again."),
    "sign-lost": ("Тэмдэг алдсан байна.", "A sign was lost."),
    "arith": ("Тооцоондоо алдсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "partial-answer": ("Энэ нь хариуны зөвхөн нэг хэсэг.", "That is only part of the answer."),
    "forgot-constant": ("Сул гишүүнийг орхижээ.", "The constant term was left out."),
    "swap-xy": ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped."),
    "open-dot": ("Онгорхой цэг графикт орохгүй.", "An open dot is not part of the graph."),
    "misread": ("Графикийг буруу уншжээ. Дахин хараарай.", "The graph was misread. Look again."),
    "wrong-reason": ("Энэ нөхцөл бодлогод тохирохгүй.", "That does not fit the problem."),
})


def nth(n):
    """The ordinal word after a one-digit numeral: $3$ дахь, $4$ дэх."""
    return "дэх" if n % 10 in (1, 4, 9) else "дахь"


def unfit(x, first):
    """Feedback naming the listed value that fails its own piece."""
    return (f"$x = {rat(x)}$ {'эхний' if first else 'хоёр дахь'} хэсгийн нөхцөлийг хангахгүй.", f"$x = {rat(x)}$ does not satisfy the condition of the {'first' if first else 'second'} piece.")


def V(a, h, k):
    """a|x - h| + k as a textbook prints it."""
    a = Q(a)
    c = "" if a == 1 else "-" if a == -1 else rat(a)
    return f"{c}|{lin(1, -h)}|" + (f" {sg(k)}" if k else "")


def Y(a, h, k):
    return f"$y = {V(a, h, k)}$"


def val(a, h, k, x):
    return Q(a) * abs(Q(x) - h) + k


def chk(a, h, k, x, y):
    return f"Eq({S(a)}*Abs({S(x)} - ({S(h)})) + ({S(k)}), {S(y)})"


def vpath(a, h, k, b=6):
    """The V as three points, cut off at the edge of the grid."""
    a = Q(a)
    room = Q(b - k if a > 0 else k + b) / abs(a)
    l, r = min(room, h + b), min(room, b - h)
    n = lambda v: int(v) if Q(v).q == 1 else float(v)
    return [(n(h - l), n(k + a * l)), (h, k), (n(h + r), n(k + a * r))]


def cs(*rows):
    """A piecewise rule."""
    return "\\begin{cases} " + " \\\\ ".join(f"{e}, & {c}" for e, c in rows) + " \\end{cases}"


def u(v, mn, en):
    return (f"${v if isinstance(v, str) else rat(v)}$ {mn}", f"${v if isinstance(v, str) else rat(v)}$ {en}")


def tug(v):
    v = Q(v)
    return (f"${big(v) if v.q == 1 else rat(v)}$ төгрөг", f"${big(v) if v.q == 1 else rat(v)}$ tugriks")


def dfig(xl, yl, x, y, xs, ys, **kw):
    """A graph from a story: named axes at the left and bottom; the (mn, en) pair."""
    return tuple(plane(x=x, y=y, data=True, xStep=xs, yStep=ys, xLabel=xl[k], yLabel=yl[k], **kw) for k in (0, 1))


def two(p, q):
    return (f"${rat(p)}$ ба ${rat(q)}$", f"${rat(p)}$ and ${rat(q)}$")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("V хэлбэрийн график", "The V graph"),
         ("Абсолют утгатай функцийн график орой дээр нийлэх хоёр гараас тогтоно.", "The graph of an absolute value is two arms meeting at the vertex."),
         ("Координатын эхэд оройтой V графикийг унших, утга ба оролтыг олох.", "Read a V with its vertex at the origin and find values and inputs."),
         ("Баруун гар дээр $|x| = x$, зүүн гар дээр $|x| = -x$.", "On the right arm $|x| = x$, on the left arm $|x| = -x$."))


@A.kind("direct", 1, [(-2, 9, -4), (3, -5, -2), (-1, 4, -7)])
def _(a, k, x):
    v = val(a, 0, k, x)
    return P(f"{Y(a, 0, k)} бол $x = {x}$ үед $y$ хэд вэ?", f"If {Y(a, 0, k)}, what is $y$ when $x = {x}$?", f"${v}$",
             [(f"${a*x + k}$", "abs-negative"), (f"${v - k}$", "forgot-constant"), (f"${-a*abs(x) + k}$", "sign-lost"), (f"${v + 1}$", "arith")],
             (f"$|{x}| = {-x}$ тул $y = {a if a != -1 else '-1'} \\cdot {-x} {sg(k)} = {v}$.", f"$|{x}| = {-x}$, so $y = {a if a != -1 else '-1'} \\cdot {-x} {sg(k)} = {v}$."), ("Эхлээд абсолют утгыг бодно.", "Work out the absolute value first."), [chk(a, 0, k, x, v)])


@A.kind("figure", 1, [(2,), (-1,), (3,)])
def _(a):
    a = Q(a)
    x = 1 if a.q == 1 else 2
    return P("Графикийн тэгшитгэлийг абсолют утга ашиглан бичээрэй.", "Write the equation of this graph using an absolute value.", Y(a, 0, 0),
             [(Y(-a, 0, 0), "opens-wrong"), (Y(1 / a, 0, 0) if abs(a) != 1 else Y(1, 0, -1), "slope-of-arm"), (f"$y = {lin(a, 0)}$", "abs-negative", ("Шулуун биш, хоёр гартай график байна.", "This is not one straight line. It has two arms.")), (Y(a + 1 if a != -1 else -2, 0, 0), "slope-of-arm")],
             (f"Орой координатын эхэд байна. Баруун гар ${pt(x, a*x)}$ цэгийг дайрах тул налалт нь ${rat(a)}$: {Y(a, 0, 0)}.", f"The vertex is at the origin. The right arm passes through ${pt(x, a*x)}$, so its slope is ${rat(a)}$: {Y(a, 0, 0)}."),
             ("Баруун гарын налалт хэд вэ?", "What is the slope of the right arm?"), [chk(a, 0, 0, 2, 2*a), chk(a, 0, 0, -2, 2*a)], fig=plane(paths=[vpath(a, 0, 0)]))


@A.kind("reverse", 1, [(2, 0, 10), (3, -4, 8), (-1, 6, 1)])
def _(a, k, y):
    x = Q(y - k, a)
    return P(f"{Y(a, 0, k)} график дээрх $y = {y}$ байх бүх цэгийн $x$-ийг олоорой.", f"Find $x$ for every point of the graph of {Y(a, 0, k)} with $y = {y}$.", f"$x = {-x},\\ x = {x}$",
             [(f"$x = {x}$", "one-solution"), (f"$x = {-y},\\ x = {y}$", "partial-answer", ("Коэффициент ба сул гишүүнийг тооцоогүй байна.", "The coefficient and the constant were not used.")), (f"$x = {val(a, 0, k, y)}$", "swap-xy"), (f"$x = {-x-1},\\ x = {x+1}$", "arith")],
             (f"$|x| = {x}$ болно. ${-x}$ ба ${x}$ хоёулаа тэгээс ${x}$ нэгж зайтай.", f"This gives $|x| = {x}$. Both ${-x}$ and ${x}$ are ${x}$ units from zero."), ("$|x|$-ийг ганцааранг нь үлдээгээрэй.", "Get $|x|$ alone."), [chk(a, 0, k, x, y), chk(a, 0, k, -x, y)])


@A.kind("explain", 2, [(3, "<"), (-2, "<"), (5, "\\ge")])
def _(a, s):
    m = -a if s == "<" else a
    return P(f"$x {s} 0$ үед {Y(a, 0, 0)} функцийг абсолют утгын тэмдэггүй бичээрэй.", f"For $x {s} 0$, write {Y(a, 0, 0)} without the absolute value bars.", f"$y = {lin(m, 0)}$",
             [(f"$y = {lin(-m, 0)}$", "sign-lost", (f"$x {s} 0$ үед $|x| = {'-x' if s == '<' else 'x'}$.", f"When $x {s} 0$, $|x| = {'-x' if s == '<' else 'x'}$.")), (f"$y = {lin(m, 0)} - 1$" if s != "<" else f"$y = {abs(a)}$", "arith", ("$x$-тэй гишүүн байх ёстой.", "There must be a term with $x$.") if s == "<" else ("Сул гишүүн байхгүй.", "There is no constant term.")), ("$y = -x$" if s == "<" else "$y = x$", "slope-of-arm")],
             (f"$x {s} 0$ үед $|x| = {'-x' if s == '<' else 'x'}$ тул $y = {lin(m, 0)}$.", f"When $x {s} 0$, $|x| = {'-x' if s == '<' else 'x'}$, so $y = {lin(m, 0)}$."), (f"$x = {-2 if s == '<' else 2}$ тоогоор шалгаж үзээрэй.", f"Try $x = {-2 if s == '<' else 2}$."), [f"Eq({a}*Abs({-2 if s == '<' else 2}), {m}*({-2 if s == '<' else 2}))"])


@A.kind("multi-step", 2, [(-3, 12, 5), (4, -8, -7), (-6, 3, 10)])
def _(p, q, x):
    a = Q(q, abs(p))
    v = a * abs(x)
    return P(f"$y = a|x|$ график ${pt(p, q)}$ цэгийг дайрна. $x = {x}$ үед $y$ хэд вэ?", f"The graph of $y = a|x|$ passes through ${pt(p, q)}$. What is $y$ when $x = {x}$?", f"${v}$",
             [(f"${-v}$", "abs-negative", ("$y$-ийн тэмдэг $a$-аас л хамаарна.", "The sign of $y$ depends only on $a$.")), (f"${rat(a)}$", "partial-answer", ("Энэ нь $a$. $y$-ийг олох үлджээ.", "That is $a$. $y$ is still to be found.")), (f"${q + abs(x) - abs(p)}$", "arith", ("Нэмэхгүй, коэффициентоор үржүүлнэ.", "Multiply by the coefficient, do not add.")), (f"${rat(v + a)}$", "one-step-off")],
             (f"${q} = a \\cdot |{p}|$, $a = {rat(a)}$. $y = {rat(a)} \\cdot |{x}| = {v}$.",) * 2, ("Эхлээд $a$-г олоорой.", "Find $a$ first."), [f"Eq({S(a)}*Abs({p}), {q})", f"Eq({S(a)}*Abs({x}), {v})"])


@A.kind("compare", 3, [(3, 6), (2, 8), (4, 12)])
def _(a, h):
    return P(f"$y = {h}$ шулуун $y = |x|$ ба {Y(a, 0, 0)} графикийг тус бүр хоёр цэгт огтолно. Эхний хоёр цэгийн хоорондох зай дараагийн хоёрынхоос хэд дахин их вэ?", f"The line $y = {h}$ meets each of the graphs $y = |x|$ and {Y(a, 0, 0)} at two points. How many times as far apart are the first two points as the other two?", f"${a}$",
             [("$1$", "slope-of-arm", ("Гар эгц байх тусам цэгүүд ойртоно.", "The steeper the arms, the closer the points.")), (f"${2*h - 2*h//a}$", "arith", ("Энэ нь хоёр зайн ялгавар.", "That is the difference of the two distances.")), (f"${rat(Q(1, a))}$", "swap-xy", ("Харьцааг урвуу авчээ.", "The ratio is upside down.")), (f"${2*a}$", "arith")],
             (f"Эхний зай $2 \\cdot {h} = {2*h}$. Хоёр дахь графикт $|x| = {h//a}$ тул зай нь $2 \\cdot {h//a} = {2*h//a}$. ${2*h} \\div {2*h//a} = {a}$.", f"The first distance is $2 \\cdot {h} = {2*h}$. On the second graph $|x| = {h//a}$, so the distance is $2 \\cdot {h//a} = {2*h//a}$. ${2*h} \\div {2*h//a} = {a}$."),
             (f"График бүрд $y = {h}$ байх хоёр $x$-ийг олоорой.", f"On each graph find both values of $x$ with $y = {h}$."), [f"Eq({a}*Abs({h//a}), {h})", f"Eq(Rational({2*h}, {2*h//a}), {a})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Оройн байрлал ба шилжилт", "The vertex and shifts"),
         ("Орой нь абсолют утга тэг болох $x$ дээр байна.", "The vertex is at the $x$ that makes the absolute value zero."),
         ("Шилжүүлсэн V графикийн орой, тэгшитгэл, тэнхлэгтэй огтлолцох цэгийг олох.", "Find the vertex, equation and intercepts of a shifted V."),
         ("$y = a|x - h| + k$ графикийн орой $(h,\\ k)$, гаруудын налалт $a$ ба $-a$.", "The graph of $y = a|x - h| + k$ has vertex $(h,\\ k)$ and arms of slope $a$ and $-a$."))


@B.kind("direct", 1, [(1, -2, -4), (-3, 5, 1), (2, -6, 3)])
def _(a, h, k):
    return P(f"{Y(a, h, k)} графикийн оройн координатыг олоорой.", f"Find the coordinates of the vertex of {Y(a, h, k)}.", f"${pt(h, k)}$",
             [(f"${pt(-h, k)}$", "inside-sign"), (f"${pt(h, -k)}$", "outside-sign"), (f"${pt(k, h)}$", "swap-hk"), (f"${pt(-h, -k)}$", "inside-sign")],
             (f"${lin(1, -h)} = 0$ үед $x = {h}$, тэнд $y = {k}$.", f"${lin(1, -h)} = 0$ when $x = {h}$, and there $y = {k}$."), ("Абсолют утга хэзээ тэг болох вэ?", "When is the absolute value zero?"), [chk(a, h, k, h, k)])


@B.kind("figure", 1, [(1, 2, -3), (-1, -3, 4), (1, -1, 1)])
def _(a, h, k):
    return P("Графикийн тэгшитгэлийг абсолют утга ашиглан бичээрэй.", "Write the equation of the graph using an absolute value.", Y(a, h, k),
             [(Y(a, -h, k), "inside-sign"), (Y(-a, h, k), "opens-wrong"), (Y(a, h, -k), "outside-sign"), (Y(a, k, h), "swap-hk")],
             (f"Орой ${pt(h, k)}$, баруун гарын налалт ${a}$: {Y(a, h, k)}.", f"The vertex is ${pt(h, k)}$ and the right arm has slope ${a}$: {Y(a, h, k)}."), ("Оройн координатыг уншаад $|x - h| + k$ хэлбэрт тавиарай.", "Read the vertex and use the form $|x - h| + k$."), [chk(a, h, k, h, k), chk(a, h, k, h + 2, k + 2*a)], fig=plane(paths=[vpath(a, h, k)]))


@B.kind("reverse", 2, [(-4, -3), (5, -2), (-1, 6)])
def _(h, k):
    s = (f"{'зүүн' if h < 0 else 'баруун'} тийш ${abs(h)}$, {'доош' if k < 0 else 'дээш'} ${abs(k)}$", f"${abs(h)}$ {'unit' if abs(h) == 1 else 'units'} {'left' if h < 0 else 'right'} and ${abs(k)}$ units {'down' if k < 0 else 'up'}")
    return P(f"$y = |x|$ графикийг {s[0]} нэгж шилжүүлэв. Шинэ графикийн тэгшитгэлийг бичээрэй.", f"The graph of $y = |x|$ is moved {s[1]}. Write the equation of the new graph.", Y(1, h, k),
             [(Y(1, -h, k), "inside-sign"), (Y(1, h, -k), "outside-sign"), (Y(1, k, h), "swap-hk"), (Y(1, -h, -k), "inside-sign")],
             (f"Шинэ орой ${pt(h, k)}$. Дотор нь ${lin(1, -h)}$, гадна нь ${k}$ орно: {Y(1, h, k)}.", f"The new vertex is ${pt(h, k)}$, so ${lin(1, -h)}$ goes inside and ${k}$ outside: {Y(1, h, k)}."), ("Орой хаана очих вэ?", "Where does the vertex go?"), [chk(1, h, k, h, k), chk(1, h, k, 0, abs(h) + k)])


@B.kind("explain", 2, [(-2, 1, 6), (3, -4, -5), (-1, -7, 2)])
def _(a, h, k):
    up = a > 0
    return P(f"{Y(a, h, k)} функцийн хамгийн {'бага' if up else 'их'} утга хэд вэ?", f"What is the {'least' if up else 'greatest'} value of {Y(a, h, k)}?", f"${k}$",
             [(f"${h}$", "swap-hk", ("Энэ нь оройн $x$. Утгыг $y$-ээр хэлнэ.", "That is the $x$ of the vertex. The value is $y$.")), (f"${a + k}$", "arith", ("Абсолют утгыг хамгийн багадаа $0$ гэж үзнэ.", "The absolute value can be as small as $0$.")), (f"${val(a, h, k, 0)}$", "misread", ("Энэ нь $x = 0$ үеийн утга.", "That is the value at $x = 0$.")), (f"${-k}$", "outside-sign")],
             (f"${V(1, h, 0)} \\ge 0$. Тэг болох үед $y = {k}$, бусад үед $y$ түүнээс {'их' if up else 'бага'}.", f"${V(1, h, 0)} \\ge 0$. When it is zero, $y = {k}$, and everywhere else $y$ is {'larger' if up else 'smaller'}."), ("Орой хамгийн дээд цэг үү, хамгийн доод цэг үү?", "Is the vertex the highest or the lowest point?"), [chk(a, h, k, h, k), f"{val(a, h, k, h+1)} {'>' if up else '<'} {k}", f"{val(a, h, k, h-1)} {'>' if up else '<'} {k}"])


@B.kind("reverse", 2, [(-1, 7, 5), (2, 10, -3), (-9, 1, 4)])
def _(p, q, y):
    h = Q(p + q, 2)
    return P(f"$y = a|x - h| + k$ ($a \\ne 0$) график ${pt(p, y)}$ ба ${pt(q, y)}$ цэгийг дайрна. $h$-г олоорой.", f"The graph of $y = a|x - h| + k$ ($a \\ne 0$) passes through ${pt(p, y)}$ and ${pt(q, y)}$. Find $h$.", f"$h = {h}$",
             [(f"$h = {Q(q - p, 2)}$", "arith", ("Энэ нь хоёр цэгийн хоорондох зайн хагас.", "That is half the distance between the points.")), (f"$h = {p + q}$", "partial-answer", ("Хоёрт хуваах үлджээ.", "It still has to be halved.")), (f"$h = {y}$", "swap-xy"), (f"$h = {-h}$", "inside-sign")],
             (f"Хоёр цэг ижил өндөрт байгаа тул орой голд нь байна: $h = {F(f'{p} + {br(q)}', 2)} = {h}$.", f"The points are at the same height, so the vertex is halfway: $h = {F(f'{p} + {br(q)}', 2)} = {h}$."), ("V график оройгоо дайрсан босоо шулууны хувьд тэгш хэмтэй.", "A V is symmetric about the vertical line through its vertex."), [f"Eq(Abs({p} - ({h})), Abs({q} - ({h})))"])


@B.kind("multi-step", 2, [(1, -2, -4), (2, 1, -6), (-3, 4, 9)])
def _(a, h, k):
    d = Q(-k, a)
    p, q = h - d, h + d
    X_ = lambda s, t: f"$x = {s},\\ x = {t}$"
    return P(f"{Y(a, h, k)} график $x$ тэнхлэгийг $x$-ийн ямар утгад огтлох вэ?", f"At which values of $x$ does the graph of {Y(a, h, k)} meet the $x$-axis?", X_(p, q),
             [(f"$x = {q}$", "one-solution"), (X_(-q, -p), "inside-sign"), (X_(-d, d), "partial-answer", ("Оройн хэвтээ шилжилтийг тооцоогүй байна.", "The horizontal shift of the vertex was not used.")), (X_(h + k, h - k), "slope-of-arm")],
             (f"$y = 0$ үед ${V(1, h, 0)} = {d}$. ${lin(1, -h)} = {-d}$ эсвэл ${lin(1, -h)} = {d}$, эндээс $x = {p}$, $x = {q}$.", f"When $y = 0$, ${V(1, h, 0)} = {d}$. So ${lin(1, -h)} = {-d}$ or ${lin(1, -h)} = {d}$, which gives $x = {p}$, $x = {q}$."), ("$x$ тэнхлэг дээр $y$ хэд вэ?", "What is $y$ on the $x$-axis?"), [chk(a, h, k, p, 0), chk(a, h, k, q, 0)])


@B.kind("figure", 3, [(2, -1, -5), (4, 2, -5), (3, 1, -4)])
def _(a, h, k):
    a = Q(a)
    n = a.q
    return P("Графикийн орой ба нэг цэгийг тэмдэглэжээ. Тэгшитгэлийг нь абсолют утга ашиглан бичээрэй.", "The vertex and one more point of the graph are marked. Write its equation using an absolute value.", Y(a, h, k),
             [(Y(1 if a > 0 else -1, h, k), "slope-of-arm"), (Y(a, -h, k), "inside-sign"), (Y(-a, h, k), "opens-wrong"), (Y(1/a, h, k), "slope-of-arm")],
             (f"Орой ${pt(h, k)}$. Баруун гар ${pt(h + n, k + a*n)}$ цэгийг дайрах тул налалт нь ${rat(a)}$: {Y(a, h, k)}.", f"The vertex is ${pt(h, k)}$. The right arm passes through ${pt(h + n, k + a*n)}$, so its slope is ${rat(a)}$: {Y(a, h, k)}."), ("Оройгоос тэмдэглэсэн цэг хүртэл хэд хажуу тийш, хэд босоо явах вэ?", "How far across and how far up or down is it from the vertex to the marked point?"), [chk(a, h, k, h, k), chk(a, h, k, h + n, k + a*n)],
             fig=plane(paths=[vpath(a, h, k)], points=[(h, k), (h + n, int(k + a*n))]))


@B.kind("explain", 3, [(2, 3, 5), (-4, -1, 7), (3, 6, 0)])
def _(a, h, k):
    n = 1 if k == 0 else 2 if a * k < 0 else 0
    ax = ("Орой тэнхлэгийн хаана байгааг, гарууд аль тийш явахыг шалгаарай.", "Check where the vertex is relative to the axis and which way the arms go.")
    w = [(f"${i}$", "misread", ax) for i in range(4)]
    ex = {0: (f"Орой ${pt(h, k)}$ тэнхлэгээс дээр, гарууд дээшээ явна. Огтлолцохгүй.", f"The vertex ${pt(h, k)}$ is above the axis and the arms go up, so they never meet it."),
          2: (f"Орой ${pt(h, k)}$ тэнхлэгээс дээр, гарууд доошоо явна. Гар бүр нэг удаа огтолно.", f"The vertex ${pt(h, k)}$ is above the axis and the arms go down. Each arm crosses once."),
          1: (f"Орой ${pt(h, k)}$ яг тэнхлэг дээр байна. Өөр огтлолцох цэг байхгүй.", f"The vertex ${pt(h, k)}$ is on the axis itself. There is no other common point.")}[n]
    d = Q(-k, a)
    return P(f"{Y(a, h, k)} график $x$ тэнхлэгтэй хэдэн ерөнхий цэгтэй вэ? График зурахгүйгээр тогтоогоорой.", f"How many points does the graph of {Y(a, h, k)} share with the $x$-axis? Decide without drawing it.", f"${n}$", [x for i, x in enumerate(w) if i != n],
             ex, ("Орой хаана байна, гарууд аль тийш явж байна вэ?", "Where is the vertex and which way do the arms go?"), [f"{d} < 0" if n == 0 else f"{d} > 0" if n == 2 else f"Eq({d}, 0)"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: аль хэсэг вэ?", "Drill: which piece?"),
         ("Зөвхөн асуусан зүйлийг бичнэ. Цааш бодох шаардлагагүй.", "Write only what is asked. Do not go further."),
         ("Нөхцөл, хил, тэмдгийг зөв уншиж нэг шийдвэр гаргах.", "Make one decision: a condition, a boundary or a sign."),
         ("Эхлээд нөхцөлийг, дараа нь томьёог хараарай.", "Look at the condition first and the formula second."))


@C.kind("stripped-drill", 1, [(("x + 6", "x^2", "10 - x"), -1, 4, "<", "\\le", 4), (("3x", "5 - x", "x^2 - 1"), 0, 3, "\\le", "<", 0), (("2 - x", "4x", "x - 9"), -2, 5, "<", "<", 5)])
def _(e, a, b, s1, s2, x):
    o = {"<": "\\le", "\\le": "<"}
    rows = [f"x {s1} {a}", f"{a} {o[s1]} x {s2} {b}", f"x {'>' if s2 == chr(92) + 'le' else chr(92) + 'ge'} {b}"]
    f = cs(*zip(e, rows))
    far = lambda n: ((f"$x = {x}$ нь ${rows[n]}$ нөхцөлийг хангахгүй.", f"$x = {x}$ does not satisfy ${rows[n]}$."),) if x != (a if n == 0 or (n == 1 and i == 0) else b) else ()
    i = 0 if (x < a or (x == a and s1 == "\\le")) else 1 if (x < b or (x == b and s2 == "\\le")) else 2
    return P(f"$f(x) = {f}$. $f({x})$ утгыг олоход хэрэглэх илэрхийллийг бичээрэй.", f"$f(x) = {f}$. Write the expression you would use to find $f({x})$.", f"${e[i]}$", [(f"${t}$", "boundary", *far(n)) for n, t in enumerate(e) if n != i] + [(f"${e[0]} + {e[1]}$", "both-pieces")],
             (f"$x = {x}$ нь зөвхөн {('эхний', 'дундах', 'сүүлийн')[i]} мөрийн нөхцөлийг хангана.", f"$x = {x}$ satisfies only the condition in the {('first', 'middle', 'last')[i]} row."), ("Тэнцүүгийн тэмдэг аль мөрөнд байна вэ?", "Which row has the equals sign?"),
             [f"Eq({x} {('<' if s1 == '<' else '<=')} {a}, {i == 0})", f"Eq({x} {('<' if s2 == '<' else '<=')} {b}, {i <= 1})"])


@C.kind("stripped-drill", 2, [(2, -1, 3, 0), (-1, 4, 1, 1), (3, -5, 2, 0)])
def _(m, b, c, own):
    y = m * c + b
    f = cs((lin(m, b), f"x {'\\le' if own else '<'} {c}"), (lin(1, 7), f"x {'>' if own else '\\ge'} {c}"))
    o, k = ("онгорхой", "open"), ("битүү", "closed")
    g, w = (k, o) if own else (o, k)
    d = lambda p, q: (f"${p}$, {q[0]}", f"${p}$, {q[1]}")
    return P(f"$f(x) = {f}$. Эхний хэсгийн график ямар цэгт дуусах вэ? Цэгийн координатыг, битүү эсвэл онгорхой болохыг бичээрэй.", f"$f(x) = {f}$. At which point does the graph of the first piece end? Write its coordinates and whether it is open or closed.", d(pt(c, y), g),
             [(d(pt(c, y), w), "boundary"), (d(pt(c, c + 7), g), "wrong-piece"), (d(pt(y, c), g), "swap-xy"), (d(pt(c, y + 1), g), "arith")],
             (f"$x = {c}$ үед ${lin(m, b)} = {y}$. Нөхцөлд $x = {c}$ {'орсон тул битүү' if own else 'ороогүй тул онгорхой'} цэг.", f"At $x = {c}$, ${lin(m, b)} = {y}$. The condition {'includes' if own else 'leaves out'} $x = {c}$, so the dot is {'closed' if own else 'open'}."), ("Хилийн $x$-ийг эхний томьёонд орлуулаарай.", "Put the boundary $x$ into the first formula."), [f"Eq({m}*{c} + ({b}), {y})"])


COND = [("Илгээмжийн жин $m$ нь $5$ кг-аас их, $10$ кг-аас ихгүй.", "The weight $m$ of a parcel is more than $5$ kg and not more than $10$ kg.", "5 < m \\le 10", ["5 \\le m \\le 10", "5 \\le m < 10", "m > 5"], ["Eq(5 < 5, False)", "10 <= 10"]),
        ("Хямдралтай тасалбар $n$ настай хүүхдэд үйлчилнэ: $n$ нь $6$-гаас багагүй, $12$-оос бага.", "A reduced-price ticket is for a child aged $n$, where $n$ is at least $6$ and less than $12$.", "6 \\le n < 12", ["6 < n < 12", "6 \\le n \\le 12", "n \\ge 6"], ["6 <= 6", "Eq(12 < 12, False)"]),
        ("Шөнийн үнэ $t = 21$ цагаас эхэлж, $t = 24$ цаг болоход дуусна. $t = 21$ орно, $t = 24$ орохгүй.", "The night price starts at $t = 21$ and stops at $t = 24$ hours. $t = 21$ is included and $t = 24$ is not.", "21 \\le t < 24", ["21 < t < 24", "21 \\le t \\le 24", "21 < t \\le 24"], ["21 <= 21", "Eq(24 < 24, False)"])]


@C.kind("stripped-drill", 1, [0, 1, 2])
def _(i):
    m, e, r, w, c = COND[i]
    return P(f"{m} Нөхцөлийг давхар тэнцэтгэл бишээр бичээрэй.", f"{e} Write this condition as a double inequality.", f"${r}$", [(f"${w[0]}$", "boundary", ("Хилийн утга орох эсэхийг дахин уншаарай.", "Read again whether the end values are included.")), (f"${w[1]}$", "boundary", ("Хилийн утга орох эсэхийг дахин уншаарай.", "Read again whether the end values are included.")), (f"${w[2]}$", "partial-answer" if i < 2 else "boundary", ("Хоёр захыг хоёуланг нь зөв бичээрэй.", "Both ends must be right."))],
             (f"Орох захад тэнцүүтэй тэмдэг, орохгүй захад тэнцүүгүй тэмдэг бичнэ: ${r}$.", f"Use the sign with the bar where the end is included and the plain sign where it is not: ${r}$."), ("Хоёр захын утга тус бүр орох уу?", "Is each end value included?"), c)


@C.kind("stripped-drill", 1, [(-7,), (4,), (-3,)])
def _(h):
    return P(f"Бүх $x$-ийн хувьд $|{lin(1, -h)}| = |x - h|$ бол $h$ хэд вэ?", f"If $|{lin(1, -h)}| = |x - h|$ for every $x$, what is $h$?", f"$h = {h}$", [(f"$h = {-h}$", "inside-sign"), ("$h = 0$", "partial-answer", ("Энэ нь шилжээгүй графикт таарна.", "That fits a graph that has not moved.")), (f"$h = {h - 1}$", "arith")],
             (f"${lin(1, -h)} = x - ({h})$ тул $h = {h}$." if h < 0 else f"${lin(1, -h)}$ илэрхийллийг $x - h$-тэй шууд тулгавал $h = {h}$.", f"${lin(1, -h)} = x - ({h})$, so $h = {h}$." if h < 0 else f"Comparing ${lin(1, -h)}$ with $x - h$ gives $h = {h}$."), ("Нэмэхийг сөрөг тоо хасах болгон бичиж болно.", "Adding can be written as subtracting a negative.") if h < 0 else (f"${lin(1, -h)}$ ба $x - h$ илэрхийллийг хооронд нь жишээрэй.", f"Compare ${lin(1, -h)}$ with $x - h$."), [f"Eq(expand(x - ({h})) - (x + ({-h})), 0)"])


@C.kind("stripped-drill", 2, [(5, "<"), (-2, "<"), (3, ">")])
def _(h, s):
    e = lin(1, -h)
    r = lin(-1, h) if s == "<" else e
    r2 = f"{h} - x" if (s == "<" and h > 0) else r
    t = h - 2 if s == "<" else h + 2
    return P(f"$x {s} {h}$ үед $|{e}|$ илэрхийллийг абсолют утгын тэмдэггүй бичээрэй.", f"For $x {s} {h}$, write $|{e}|$ without the absolute value bars.", f"${r2}$",
             [(f"${e if s == '<' else lin(-1, h)}$", "abs-negative", (f"$x = {t}$ үед энэ илэрхийлэл сөрөг гарна.", f"At $x = {t}$ this expression is negative.")), (f"${lin(1, h)}$", "sign-lost"), (f"${lin(-1, -h)}$", "sign-lost", ("Хоёр гишүүний тэмдгийг хоёуланг нь шалгаарай.", "Check the signs of both terms."))],
             (f"$x {s} {h}$ үед ${e}$ {'сөрөг тул эсрэг тэмдэгтэй авна' if s == '<' else 'эерэг тул хэвээр үлдэнэ'}: ${r2}$.", f"When $x {s} {h}$, ${e}$ is {'negative, so its sign is changed' if s == '<' else 'positive, so it stays as it is'}: ${r2}$."), (f"$x = {t}$ үед ${e}$ ямар тэмдэгтэй вэ?", f"What sign does ${e}$ have at $x = {t}$?"), [f"Eq(Abs({t} - ({h})), {'-' if s == '<' else ''}({t} - ({h})))"])


@C.kind("stripped-drill", 1, [(2, 20, 3), (3, 0, 3), (0, 45, 1)])
def _(h, m, n):
    t = (f"${h}$ цаг ${m}$ минут", f"${h}$ hours ${m}$ minutes") if h and m else (f"яг ${h}$ цаг", f"exactly ${h}$ hours") if h else (f"${m}$ минут", f"${m}$ minutes")
    H_ = lambda v: u(v, "цаг", "hours" if v != 1 else "hour")
    return P(f"Зогсоолд эхэлсэн цаг бүрийг бүтэн цагаар тооцно. {t[0][0].upper() + t[0][1:]} зогссон машинд хэдэн цагийн төлбөр бодох вэ?", f"A car park charges every started hour as a whole hour. A car was parked for {t[1]}. How many hours does it pay for?", H_(n),
             [(H_(n - 1) if n > 1 else H_(0), "proportional", ("Эхэлсэн цаг ч тооцогдоно.", "The started hour counts too.") if m else ("Хоёр биш, гурван бүтэн цаг өнгөрсөн.", "Three whole hours have passed, not two.")), (H_(n + 1), "one-step-off", (f"${n + 1}$ {nth(n + 1)} цаг эхлээгүй байна.", f"Hour number ${n + 1}$ has not started.") if m else ("Шинэ цаг эхлээгүй байна.", "No new hour has started.")), (H_(Q(h * 60 + m, 60)) if m else H_(n + 2), "proportional" if m else "one-step-off")],
             ((f"${h}$ бүтэн цаг өнгөрч, дараагийн цаг эхэлсэн тул ${n}$ цаг." if h and m else f"Яг ${h}$ цаг болсон, дараагийн цаг эхлээгүй тул ${n}$ цаг." if h else f"Нэг ч бүтэн цаг өнгөрөөгүй ч эхний цаг эхэлсэн тул ${n}$ цаг."),
              (f"${h}$ whole hours have passed and another has started, so ${n}$ hours." if h and m else f"Exactly ${h}$ hours have passed and no new hour has started, so ${n}$ hours." if h else f"No whole hour has passed, but the first one has started, so ${n}$ hour.")),
             ("Хэд дэх цаг нь эхэлсэн байна вэ?", "Which hour has already started?"), [f"Eq(ceiling(Rational({h*60 + m}, 60)), {n})"])


@C.kind("stripped-drill", 2, [(150, 180, 260, 230), (100, 170, 240, 160), (200, 190, 280, 310)])
def _(L, p, q, n):
    return P(f"Цахилгааны эхний ${L}$ кВт·ц тус бүр ${p}$ төгрөг, түүнээс хэтэрсэн кВт·ц тус бүр ${q}$ төгрөг. ${n}$ кВт·ц хэрэглэсний төлбөрийг бодох илэрхийллийг бичээрэй. Бодох шаардлагагүй.", f"The first ${L}$ kWh of electricity cost ${p}$ tugriks each and every kWh above that costs ${q}$ tugriks. Write the expression for the cost of ${n}$ kWh. Do not work it out.", f"${L} \\cdot {p} + {n-L} \\cdot {q}$",
             [(f"${n} \\cdot {q}$", "whole-at-high-rate"), (f"${L} \\cdot {p} + {n} \\cdot {q}$", "both-pieces", (f"Эхний ${L}$ кВт·ц-ийг хоёр удаа тооцжээ.", f"The first ${L}$ kWh were charged twice.")), (f"${n-L} \\cdot {q}$", "excess-only"), (f"${n} \\cdot {p}$", "whole-at-low-rate")],
             (f"Хэтэрсэн хэсэг нь ${n} - {L} = {n-L}$ кВт·ц: ${L} \\cdot {p} + {n-L} \\cdot {q}$.", f"The part above the limit is ${n} - {L} = {n-L}$ kWh: ${L} \\cdot {p} + {n-L} \\cdot {q}$."), (f"${n}$ кВт·ц-ийн хэд нь хязгаараас хэтэрсэн бэ?", f"How many of the ${n}$ kWh are above the limit?"), [f"Eq({L} + {n-L}, {n})", f"Ne({L*p + (n-L)*q}, {n*q})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хэсэгчилсэн функцийн утга", "Evaluating piecewise functions"),
         ("Оролт аль нөхцөлийг хангаж байгааг тогтоож, зөвхөн тэр мөрийн томьёог хэрэглэнэ.", "Find the condition the input satisfies and use only the formula in that row."),
         ("Хэсэгчилсэн функцийн утга ба өгсөн утганд харгалзах оролтыг олох.", "Find values of a piecewise function and the inputs that give a value."),
         ("Тэгшитгэл бодсоны дараа шийд бүрийг өөрийн нөхцөлөөр шалгана.", "After solving, check each solution against the condition of its own piece."))


def pw2(l, r, c, own_right=True):
    """Two linear pieces l = (m, b), r = (m, b) meeting at x = c."""
    return cs((lin(*l), f"x {'<' if own_right else chr(92) + 'le'} {c}"), (lin(*r), f"x {chr(92) + 'ge' if own_right else '>'} {c}"))


def f2(l, r, c, x, own_right=True):
    left = x < c or (x == c and not own_right)
    m, b = l if left else r
    return m * x + b


@D.kind("direct", 1, [((1, 5), (2, 0), 0, -3), ((-2, 1), (3, -4), 2, 4), ((4, 7), (-1, 6), -1, -2)])
def _(l, r, c, x):
    v = f2(l, r, c, x)
    o = (r if x < c else l)
    m, b = (l if x < c else r)
    w = o[0] * x + o[1]
    mx = f"{x}" if m == 1 else f"{m} \\cdot {br(x)}"
    return P(f"$f(x) = {pw2(l, r, c)}$ бол $f({x})$ утгыг олоорой.", f"If $f(x) = {pw2(l, r, c)}$, find $f({x})$.", f"${v}$",
             [(f"${w}$", "wrong-piece"), (f"${v + w}$", "both-pieces"), (f"${m*x - b}$" if b else f"${-m*x}$", "sign-lost"), (f"${-m*x + b}$", "sign-lost"), (f"${v + 1}$", "arith")],
             (f"${x} {'<' if x < c else '>'} {c}$ тул ${lin(m, b)}$ томьёог хэрэглэнэ: ${mx} {sg(b)} = {v}$.", f"${x} {'<' if x < c else '>'} {c}$, so use ${lin(m, b)}$: ${mx} {sg(b)} = {v}$."), (f"${x}$ аль нөхцөлийг хангах вэ?", f"Which condition does ${x}$ satisfy?"), [f"{x} {'<' if x < c else '>='} {c}", f"Eq({m}*({x}) + ({b}), {v})"])


@D.kind("multi-step", 2, [((2, 9), 3, (-1, 8), -2, 1), ((1, 9), -1, (2, -5), -4, 3), ((-3, 0), 5, (1, 6), -1, 2)])
def _(l, k, r, a, b):
    f = cs((lin(*l), f"x \\le {a}"), (str(k), f"{a} < x < {b}"), (lin(*r), f"x \\ge {b}"))
    p, q = l[0] * a + l[1], r[0] * b + r[1]
    return P(f"$g(x) = {f}$. $g({a}) + g({b})$ нийлбэрийг олоорой.", f"$g(x) = {f}$. Find $g({a}) + g({b})$.", f"${p+q}$",
             [(f"${2*k}$", "boundary"), (f"${p+k}$", "boundary"), (f"${k+q}$", "boundary"), (f"${p-q}$", "sign-lost", ("Нийлбэрийг асуужээ.", "The sum is asked for."))],
             (f"$g({a}) = {p}$, $g({b}) = {q}$. Нийлбэр нь ${p} + {br(q)} = {p+q}$.", f"$g({a}) = {p}$ and $g({b}) = {q}$. The sum is ${p} + {br(q)} = {p+q}$."), ("Хоёр оролт хоёулаа хил дээр байна. Тэнцүүтэй мөрийг хайгаарай.", "Both inputs are at a boundary. Look for the row with the equals sign."), [f"Eq({l[0]}*({a}) + ({l[1]}), {p})", f"Eq({r[0]}*({b}) + ({r[1]}), {q})"])


@D.kind("multi-step", 3, [((-2, 1), (1, -5), 1, -1), ((3, 8), (-1, 2), 0, -2), ((1, 6), (2, -1), 2, -3)])
def _(l, r, c, x):
    a = f2(l, r, c, x)
    v = f2(l, r, c, a)
    o = r if a >= c else l
    n = l if a >= c else r
    return P(f"$f(x) = {pw2(l, r, c)}$ бол $f(f({x}))$ утгыг олоорой.", f"If $f(x) = {pw2(l, r, c)}$, find $f(f({x}))$.", f"${v}$",
             [(f"${n[0]*a + n[1]}$", "wrong-piece", (f"$f({x}) = {a}$. Энэ шинэ оролт нөгөө хэсэгт хамаарна.", f"$f({x}) = {a}$, and this new input belongs to the other piece.")), (f"${a}$", "partial-answer", (f"Энэ нь $f({x})$. Түүнийг дахин оролт болгоно.", f"That is $f({x})$. Use it as the next input.")), (f"${a*a}$", "arith", ("Үржүүлэхгүй, гаралтыг дахин оруулна.", "Do not multiply. Put the output back in.")), (f"${v+1}$", "arith")],
             (f"$f({x}) = {a}$. ${a} \\ge {c}$ тул дараа нь $f({a}) = {v}$." if a >= c else f"$f({x}) = {a}$. ${a} < {c}$ тул дараа нь $f({a}) = {v}$.", f"$f({x}) = {a}$. Since ${a} {'\\ge' if a >= c else '<'} {c}$, the next step is $f({a}) = {v}$."), ("Алхам бүрд аль хэсэг болохыг дахин шалгаарай.", "Check the piece again at each step."), [f"{x} < {c}", f"Eq({l[0]}*({x}) + ({l[1]}), {a})", f"Eq({o[0]}*({a}) + ({o[1]}), {v})", f"Eq({a} >= {c}, {a >= c})"])


@D.kind("reverse", 3, [((1, 4), (-2, 5), 0, 1), ((2, 3), (1, -1), 1, 7), ((-1, 4), (3, -6), 1, 0)])
def _(l, r, c, k):
    p, q = Q(k - l[1], l[0]), Q(k - r[1], r[0])
    ok = [x for x, t in ((p, p < c), (q, q >= c)) if t]
    X_ = lambda v: "$" + ",\\ ".join(f"x = {rat(x)}" for x in v) + "$"
    bad = [x for x in (p, q) if x not in ok]
    w = [(X_([p]), "partial-answer", ("Хоёр дахь хэсгийг ч шалгах хэрэгтэй.", "The second piece has to be checked too.")), (X_([q]), "partial-answer", ("Эхний хэсгийг ч шалгах хэрэгтэй.", "The first piece has to be checked too.")), (X_([-p, q]), "sign-lost"), (X_([f2(l, r, c, k)]), "swap-xy", (f"Энэ нь $f({k})$. ${k}$ бол гаралт.", f"That is $f({k})$. Here ${k}$ is the output."))] if len(ok) == 2 else \
        [(X_([p, q]), "outside-piece", *[unfit(x, x == p) for x in bad[:1]]), (X_(bad), "outside-piece"), (X_([-ok[0]]), "sign-lost"), (X_([f2(l, r, c, k)]), "swap-xy", (f"Энэ нь $f({k})$. ${k}$ бол гаралт.", f"That is $f({k})$. Here ${k}$ is the output."))]
    t = lambda x, s, y: f"${rat(x)} {s} {c}$" if y else f"${rat(x)} \\not{s} {c}$".replace("\\not<", "\\ge").replace("\\not\\ge", "<")
    return P(f"$f(x) = {pw2(l, r, c)}$. $f(x) = {k}$ тэгшитгэлийн бүх шийдийг олоорой.", f"$f(x) = {pw2(l, r, c)}$. Find every solution of $f(x) = {k}$.", X_(ok), w,
             (f"${lin(*l)} = {k}$ бол $x = {rat(p)}$, {t(p, '<', p < c)} тул {'тохирно' if p < c else 'тохирохгүй'}. ${lin(*r)} = {k}$ бол $x = {rat(q)}$, {t(q, chr(92) + 'ge', q >= c)} тул {'тохирно' if q >= c else 'тохирохгүй'}.",
              f"${lin(*l)} = {k}$ gives $x = {rat(p)}$, and {t(p, '<', p < c)}, so it {'counts' if p < c else 'does not count'}. ${lin(*r)} = {k}$ gives $x = {rat(q)}$, and {t(q, chr(92) + 'ge', q >= c)}, so it {'counts' if q >= c else 'does not count'}."),
             ("Хэсэг бүрд тэгшитгэл бодоод, шийдийг нөхцөлөөр нь шалгаарай.", "Solve in each piece, then test the solution against its condition."), [f"Eq({l[0]}*{S(p)} + ({l[1]}), {k})", f"Eq({S(p)} < {c}, {p < c})", f"Eq({r[0]}*{S(q)} + ({r[1]}), {k})", f"Eq({S(q)} >= {c}, {q >= c})"])


@D.kind("reverse", 3, [(3, 1, 2, 9, 6), (4, -5, 2, 1, 6), (0, 3, -2, 11, 4)])
def _(c, b, p, v, x):
    k = Q(v - b, p)
    f = cs((f"kx {sg(b)}", f"x < {c}"), ("x + k", f"x \\ge {c}"))
    r = x + k
    return P(f"$f(x) = {f}$ бөгөөд $f({p}) = {v}$. $f({x})$ утгыг олоорой.", f"$f(x) = {f}$ and $f({p}) = {v}$. Find $f({x})$.", f"${r}$",
             [(f"${k}$", "partial-answer", ("Энэ нь $k$. Асуусан утгыг олох үлджээ.", "That is $k$. The value asked for is still to be found.")), (f"${k*x + b}$", "wrong-piece"), (f"${x + v - p}$", "wrong-piece", ("$k$-г олохдоо буруу хэсгийг хэрэглэжээ.", "The wrong piece was used to find $k$.")), (f"${x - k}$", "sign-lost")],
             (f"${p} < {c}$ тул ${lin(p, 0, 'k')} {sg(b)} = {v}$, $k = {k}$. ${x} \\ge {c}$ тул $f({x}) = {x} + {br(k)} = {r}$.", f"${p} < {c}$, so ${lin(p, 0, 'k')} {sg(b)} = {v}$ and $k = {k}$. ${x} \\ge {c}$, so $f({x}) = {x} + {br(k)} = {r}$."), (f"$f({p}) = {v}$ аль хэсэгт хамаарах вэ?", f"To which piece does $f({p}) = {v}$ belong?"), [f"{p} < {c}", f"Eq({k}*({p}) + ({b}), {v})", f"Eq({x} + ({k}), {r})"])


@D.kind("multi-step", 3, [(2, 1, 3), (3, -2, -4), (-2, 4, 1)])
def _(a, h, k):
    m, b = -a, k + a * h
    return P(f"$x < {h}$ үед {Y(a, h, k)} функцийг абсолют утгын тэмдэггүй бичиж хялбарчлаарай.", f"For $x < {h}$, write {Y(a, h, k)} without the bars and simplify.", f"$y = {lin(m, b)}$",
             [(f"$y = {lin(a, k - a*h)}$", "wrong-piece", (f"Энэ нь $x \\ge {h}$ үеийн томьёо.", f"That is the formula for $x \\ge {h}$.")), (f"$y = {lin(m, k - a*h)}$", "sign-lost", ("Хаалтны өмнөх хасах тэмдэг хоёр гишүүнийг хоёуланг нь өөрчилнө.", "The minus in front of the bracket changes both terms.")), (f"$y = {lin(m, k)}$", "partial-answer", ("Хаалтыг бүтнээр нь нээгээгүй байна.", "The bracket was not fully opened."))],
             (f"$x < {h}$ үед $|{lin(1, -h)}| = {f'{h} - x' if h > 0 else lin(-1, h)}$. $y = {a}({f'{h} - x' if h > 0 else lin(-1, h)}) {sg(k)} = {lin(m, b)}$.", f"When $x < {h}$, $|{lin(1, -h)}| = {f'{h} - x' if h > 0 else lin(-1, h)}$. $y = {a}({f'{h} - x' if h > 0 else lin(-1, h)}) {sg(k)} = {lin(m, b)}$."),
             ("Абсолют утгын доторх илэрхийлэл энд сөрөг. Тэмдгийг нь солиорой.", "The expression inside the bars is negative here. Change its sign."), [chk(a, h, k, h - 2, m*(h-2) + b), chk(a, h, k, h - 5, m*(h-5) + b)])


@D.kind("compare", 2, [((1, 2), 3, (2, 5), -2, 2), ((2, 5), 1, (-1, 1), -3, 1), ((-1, 2), 4, (3, 0), -4, 3)])
def _(l, k, r, a, b):
    f = cs((lin(*l), f"x \\le {a}"), (str(k), f"{a} < x < {b}"), (lin(*r), f"x \\ge {b}"))
    g = lambda x: l[0]*x + l[1] if x <= a else k if x < b else r[0]*x + r[1]
    n = sum(g(x) == k for x in range(-60, 60))
    mid = b - a - 1
    assert n == mid, (n, mid)
    return P(f"$f(x) = {f}$. $f(x) = {k}$ байх хэдэн бүхэл тоо $x$ байна вэ?", f"$f(x) = {f}$. For how many integers $x$ is $f(x) = {k}$?", f"${n}$",
             [(f"${mid + 1}$", "boundary"), (f"${mid + 2}$", "boundary"), (f"${mid - 1}$", "one-step-off"), ("$1$", "partial-answer")],
             (f"Дундах хэсэгт ${a} < x < {b}$, бүхэл тоонууд нь ${', '.join(str(x) for x in range(a+1, b))}$. Бусад хоёр хэсэгт {k} гарахгүй.".replace(f"хэсэгт {k} гарахгүй", f"хэсэгт ${k}$ утга гарахгүй"), f"In the middle piece ${a} < x < {b}$, the integers are ${', '.join(str(x) for x in range(a+1, b))}$. The other two pieces never give ${k}$."),
             ("Хилийн хоёр тоо энэ хэсэгт орох уу?", "Do the two boundary numbers belong to this piece?"), [f"Eq({b} - ({a}) - 1, {n})", f"Ne({l[0]}*({a}) + ({l[1]}), {k})", f"Ne({r[0]}*({b}) + ({r[1]}), {k})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Хэсэгчилсэн функцийн график", "Graphs of piecewise functions"),
         ("Битүү цэг графикт орно, онгорхой цэг орохгүй.", "A closed dot is part of the graph, an open dot is not."),
         ("Хэсэгчилсэн функцийн графикийг унших, хэсгүүд нийлэх эсэхийг шалгах.", "Read a piecewise graph and test whether the pieces meet."),
         ("Хил дээр хэсэг бүрийн утгыг тус тусад нь бодож жишнэ.", "At a boundary, work out each piece separately and compare."))


@E.kind("figure", 1, [([(-5, -3), (1, 3)], [(1, -2), (5, 2)], 1), ([(-4, 4), (-1, 1)], [(-1, 5), (4, 0)], 0), ([(-5, 0), (2, 0)], [(2, 4), (4, -2)], 1)])
def _(p, q, right):
    c = q[0][0]
    a, b = p[1][1], q[0][1]
    v, w = (b, a) if right else (a, b)
    return P(f"$y = f(x)$ функцийн графикаас $f({c})$ утгыг олоорой.", f"Use the graph of $y = f(x)$ to find $f({c})$.", f"${v}$",
             [(f"${w}$", "open-dot"), (two(*sorted((a, b))), "both-pieces", ("Функц нэг оролтод хоёр утгатай байж болохгүй.", "A function cannot have two values at one input.")), (f"${rat(Q(a + b, 2))}$", "both-pieces", ("Хоёр хэсгийн дундаж авахгүй.", "Do not average the two pieces.")), (f"${c}$" if c not in (v, w) else f"${v + 1}$", "swap-xy")],
             (f"$x = {c}$ дээр хоёр цэг байна. Битүү цэгийн $y$ нь ${v}$ тул $f({c}) = {v}$.", f"There are two dots at $x = {c}$. The height of the closed one is ${v}$, so $f({c}) = {v}$."), ("Аль цэг битүү байна вэ?", "Which dot is closed?"), [f"Ne({v}, {w})", f"Eq({len({a, b})}, 2)"],
             fig=plane(paths=[p, q], points=[(c, v)], open=[(c, w)]))


@E.kind("figure", 2, [([(-5, -1), (-1, 3)], (-1, 4), -1, 1), ([(-6, 2), (1, 2)], (2, -5), 1, 1), ([(-5, 5), (0, 0)], (Q(1, 2), -3), 0, 0)])
def _(p, r, c, own):
    m, b = r
    y = m * c + b
    e = 6 if m != 2 else 5
    q = [(c, float(y)), (e, float(m * e + b))]
    s = "\\ge" if own else ">"
    return P(f"$y = f(x)$ функцийн графикийн $x {s} {c}$ байх хэсгийн томьёог бичээрэй.", f"Write the formula of the part of the graph with $x {s} {c}$.".replace("the graph", "the graph of $y = f(x)$"), f"$y = {lin(m, b)}$",
             [(f"$y = {lin(m, y)}$" if c else f"$y = {lin(1/Q(m), b)}$", "misread", ("Энэ хэсгийг сунгахад $y$ тэнхлэгийг хаана огтлохыг хараарай.", "See where this part would meet the $y$-axis if extended.") if c else ("Налалтыг урвуу авчээ.", "The slope is upside down.")), (f"$y = {lin(-Q(m), b)}$", "sign-lost"), (f"$y = {lin(Q(p[1][1] - p[0][1], p[1][0] - p[0][0]), p[1][1] - Q(p[1][1] - p[0][1], p[1][0] - p[0][0]) * p[1][0])}$", "wrong-piece"), (f"$y = {lin(m, -b)}$", "sign-lost")],
             (f"Энэ хэсэг ${pt(c, y)}$ цэгээс эхэлж, ${pt(e, m*e+b)}$ цэгийг дайрна. Налалт нь ${rat(m)}$: $y = {lin(m, b)}$.", f"This part starts at ${pt(c, y)}$ and passes through ${pt(e, m*e+b)}$. Its slope is ${rat(m)}$: $y = {lin(m, b)}$."), ("Энэ хэсгийн хоёр цэгийг сонгож налалтыг олоорой.", "Take two points of this part and find the slope."), [f"Eq({S(m)}*({c}) + ({b}), {S(y)})", f"Eq({S(m)}*{e} + ({b}), {S(m*e+b)})"],
             fig=plane(paths=[p, q], points=[(c, float(y)) if own else p[1]], open=[p[1] if own else (c, float(y))]))


@E.kind("figure", 3, [([(-5, -3), (1, 3)], [(1, 2), (5, -2)], 2, 0), ([(-5, 4), (-1, 0)], [(-1, 3), (4, -2)], 3, 0), ([(-5, -4), (0, 1)], [(0, -2), (4, 2)], -2, 0)])
def _(p, q, k, _z):
    # the right piece starts with an open dot at height k, so only the left piece counts
    c = q[0][0]
    m1 = Q(p[1][1] - p[0][1], p[1][0] - p[0][0])
    x = p[0][0] + Q(k - p[0][1]) / m1
    X_ = lambda *v: "$" + ",\\ ".join(f"x = {rat(a)}" for a in v) + "$"
    return P(f"$y = f(x)$ функцийн графикаас $f(x) = {k}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Use the graph of $y = f(x)$ to find every solution of $f(x) = {k}$.", X_(x),
             [(X_(x, c), "open-dot"), (X_(c), "open-dot"), (X_(k), "swap-xy", (f"${k}$ нь $y$-ийн утга.", f"${k}$ is a value of $y$.")), (X_(x - 1), "misread")],
             (f"$y = {k}$ өндөрт зүүн хэсэг дээр ${pt(x, k)}$ цэг бий. ${pt(c, k)}$ нь онгорхой цэг тул тооцохгүй.", f"At height $y = {k}$ the left part has the point ${pt(x, k)}$. The dot at ${pt(c, k)}$ is open, so it does not count."), (f"$y = {k}$ хэвтээ шулууны дагуу явж цэг бүрийг шалгаарай.", f"Move along the horizontal line $y = {k}$ and check each point."), [f"Eq({p[0][1]} + {S(m1)}*({S(x)} - ({p[0][0]})), {k})", f"Eq({q[0][1]}, {k})", f"{S(x)} < {c}"],
             fig=plane(paths=[p, q], points=[(c, p[1][1])], open=[q[0]]))


@E.kind("compare", 2, [((1, 3), (-2, 6), 1), ((2, -1), (1, -4), 3), ((-1, 5), (3, -1), -1)])
def _(l, r, c):
    a, b = l[0]*c + l[1], r[0]*c + r[1]
    d = abs(a - b)
    return P(f"$f(x) = {pw2(l, r, c)}$. $x = {c}$ дээр график тасарна. Хоёр хэсгийн захын цэгүүдийн хоорондох босоо зайг олоорой." if d else f"$f(x) = {pw2(l, r, c)}$. $x = {c}$ дээрх хоёр хэсгийн захын цэгүүдийн хоорондох босоо зайг олоорой.", f"$f(x) = {pw2(l, r, c)}$. " + ("The graph breaks at $x = {c}$. Find the vertical distance between the end points of the two pieces." if d else "Find the vertical distance between the end points of the two pieces at $x = {c}$.").replace("{c}", str(c)), f"${d}$",
             [(f"${abs(l[1] - r[1])}$" if abs(l[1] - r[1]) != d else f"${d+2}$", "misread", ("$x = 0$ биш, хилийн $x$-ийг орлуулна.", "Substitute the boundary $x$, not $x = 0$.")), (f"${abs(a) + abs(b)}$" if abs(a) + abs(b) != d else f"${d+1}$", "sign-lost"), (f"${b}$" if b > 0 else f"${a}$", "partial-answer", ("Энэ нь зөвхөн нэг хэсгийн утга.", "That is the value of just one piece.")), (f"${d + 3}$", "arith"), ("$0$", "wrong-reason", ("Хоёр хэсгийн утгыг тус бүрд нь бодоорой.", "Work out both values.")), (f"${d+4}$", "arith")],
             (f"$x = {c}$ үед эхний томьёо ${a}$, хоёр дахь нь ${b}$ гэсэн утга өгнө. Зай нь ${d}$.", f"At $x = {c}$ the first formula gives ${a}$ and the second gives ${b}$. The distance is ${d}$."), ("Хилийн $x$-ийг хоёр томьёонд хоёуланд нь орлуулаарай.", "Put the boundary $x$ into both formulas."), [f"Eq(Abs(({l[0]}*({c}) + ({l[1]})) - ({r[0]}*({c}) + ({r[1]}))), {d})"])


@E.kind("reverse", 3, [((1, 3), 2, 1), ((-2, 5), 1, 3), ((3, -4), -1, 2)])
def _(l, m, c):
    y = l[0]*c + l[1]
    k = y - m * c
    tm = lambda n: f"{n * c}" if abs(n) == 1 else f"{n} \\cdot {c}"
    f = cs((lin(*l), f"x < {c}"), (f"{lin(m, 0)} + k", f"x \\ge {c}"))
    return P(f"$f(x) = {f}$. $k$-ийн ямар утганд график $x = {c}$ дээр тасрахгүй вэ?", f"$f(x) = {f}$. For which $k$ does the graph have no break at $x = {c}$?", f"$k = {k}$",
             [(f"$k = {y}$", "partial-answer", (f"Энэ нь $x = {c}$ үеийн $y$. $k$ биш.", f"That is $y$ at $x = {c}$, not $k$.")), (f"$k = {l[1]}$", "misread", ("Сул гишүүнүүд тэнцүү байх албагүй.", "The constant terms do not have to be equal.")), (f"$k = {y + m*c}$", "sign-lost"), (f"$k = {-k}$", "sign-lost")],
             (f"Хил дээр хоёр томьёо тэнцүү байна: ${tm(l[0])} {sg(l[1])} = {tm(m)} + k$, ${y} = {m*c} + k$, $k = {k}$.", f"The two formulas must agree at the boundary: ${tm(l[0])} {sg(l[1])} = {tm(m)} + k$, ${y} = {m*c} + k$, $k = {k}$."), (f"$x = {c}$ үед хоёр томьёоны утга ямар байх ёстой вэ?", f"What must be true of the two formulas at $x = {c}$?"), [f"Eq({l[0]}*{c} + ({l[1]}), {m}*{c} + ({k}))"])


@E.kind("figure", 2, [([(-5, 1), (2, 3)], [(2, -1), (6, 1)], 1), ([(-6, -4), (-1, 1)], [(-1, 4), (3, 0)], 0), ([(-4, 5), (3, -2)], [(3, 1), (5, 3)], 1)])
def _(p, q, right):
    c = q[0][0]
    a, b = p[1][1], q[0][1]
    v, w = (b, a) if right else (a, b)
    return P(f"Энэ график функцийг дүрслэхгүй. $f({c}) = {v}$ байх функц болгохын тулд аль цэгийг онгорхой болгох вэ?", f"This graph is not the graph of a function. Which dot should be made open to get a function with $f({c}) = {v}$?", f"${pt(c, w)}$",
             [(f"${pt(c, v)}$", "open-dot", (f"Тэгвэл $f({c}) = {w}$ болно.", f"Then $f({c})$ would be ${w}$.")), (f"${pt(w, c)}$", "swap-xy"), (f"${pt(v, c)}$", "swap-xy"), (f"${pt(c, 0)}$", "misread")],
             (f"$f({c}) = {v}$ байхын тулд ${pt(c, v)}$ битүү үлдэнэ. Нөгөө цэг ${pt(c, w)}$ онгорхой болно.", f"For $f({c}) = {v}$ the dot ${pt(c, v)}$ stays closed. The other one, ${pt(c, w)}$, becomes open."), (f"$x = {c}$ дээр хэдэн битүү цэг байж болох вэ?", f"How many closed dots may there be at $x = {c}$?"), [f"Ne({v}, {w})"],
             fig=plane(paths=[p, q], points=[(c, a), (c, b)]))


@E.kind("recall", 3, [(2, 1), (-3, 4), (5, -2)])
def _(h, k):
    l, r = (-1, k + h), (1, k - h)
    L = f"{k+h} - x" if k + h > 0 else lin(*l)
    f = cs((L, f"x < {h}"), (lin(*r), f"x \\ge {h}"))
    return P(f"$f(x) = {f}$ функцийн график V хэлбэртэй. Томьёог нь абсолют утга ашиглан нэг мөрөөр бичээрэй.", f"The graph of $f(x) = {f}$ is a V. Write it as one formula with an absolute value.", f"$f(x) = {V(1, h, k)}$",
             [(f"$f(x) = {V(1, -h, k)}$", "inside-sign"), (f"$f(x) = {V(1, h, -k)}$", "outside-sign"), (f"$f(x) = {V(-1, h, k)}$", "opens-wrong"), (f"$f(x) = {V(1, h, 0)}$", "forgot-constant")],
             (f"Хэсгүүд $x = {h}$ дээр нийлнэ, тэнд $y = {k}$. Орой ${pt(h, k)}$, гаруудын налалт $-1$ ба $1$: $f(x) = {V(1, h, k)}$.", f"The pieces meet at $x = {h}$, where $y = {k}$. The vertex is ${pt(h, k)}$ and the arms have slopes $-1$ and $1$: $f(x) = {V(1, h, k)}$."), ("Орой нь томьёо солигддог цэг дээр байна.", "The vertex is where the formula changes."), [f"Eq(Abs({h-3} - ({h})) + ({k}), -({h-3}) + ({k+h}))", f"Eq(Abs({h+4} - ({h})) + ({k}), ({h+4}) + ({k-h}))"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Шатлалтай үнэ ба тариф", "Step prices and tariffs"),
          ("Эхлээд аль шатлалд хамаарахыг тогтооно. Хариуг нэгжтэй бичнэ.", "First decide which bracket applies. Answer with units."),
          ("Шатлалтай үнэ, хэтэрсэн хэсгийн тариф, эхэлсэн цагийн төлбөрийг бодох.", "Work with step prices, rates above a limit and charges for started hours."),
          ("Хязгаар хүртэлх хэсэг ба хэтэрсэн хэсгийг тусад нь бодоод нэмнэ.", "Work out the part up to the limit and the part above it, then add."))
_B = "\\le"


@G_.kind("figure", 1, [((1, 3, 5), (4000, 6500, 9000), (3, 4)), ((2, 5, 10), (5000, 8000, 12000), (2, 6)), ((1, 4, 8), (3500, 7000, 10500), (4, 1))])
def _(L, c, w):
    pr = lambda m: next(p for l, p in zip(L, c) if m <= l)
    pn = lambda m: next((p for l, p in zip(L, c) if m < l), c[-1])
    a, b = w
    t = lambda h, g: table([h, *[f"${x}$" for x in L]], [[g, *[f"${big(x)}$" for x in c]]])
    s = pr(a) + pr(b)
    return P(f"Илгээмжийн үнэ жингээс хамаарна. Хүснэгтэд шатлал бүрийн дээд хязгаарыг өгсөн, хязгаар өөрөө орно.{t('Жин, кг хүртэл', 'Үнэ, төгрөг')}${a}$ кг ба ${b}$ кг жинтэй хоёр илгээмжийг тус тусад нь илгээхэд нийт хэдэн төгрөг төлөх вэ?", f"The price of a parcel depends on its weight. The table gives the upper limit of each bracket, and the limit itself is included.{t('Weight, up to (kg)', 'Price (tugriks)')}Two parcels of ${a}$ kg and ${b}$ kg are sent separately. What is the total price?", tug(s),
             [(tug(pn(a) + pn(b)), "boundary", ("Хязгаар дээрх жин бага үнэтэй шатлалд хамаарна.", "A weight exactly at the limit belongs to the cheaper bracket.")), (tug(max(pr(a), pr(b))), "partial-answer", ("Хоёр илгээмжийн үнийг нэмнэ.", "Add the prices of both parcels.")), (tug(c[-1]), "wrong-reason", ("Илгээмжүүдийг тусад нь илгээж байгаа тул жинг нь нэмэхгүй.", "The parcels go separately, so their weights are not added.")), (tug(s + 500), "arith"), (tug(s + 1000), "arith")],
             (f"${a}$ кг: ${big(pr(a))}$ төгрөг. ${b}$ кг: ${big(pr(b))}$ төгрөг. Нийт ${big(s)}$ төгрөг.", f"${a}$ kg: ${big(pr(a))}$ tugriks. ${b}$ kg: ${big(pr(b))}$ tugriks. Together ${big(s)}$ tugriks."), ("Жин бүрийг багтаах хамгийн бага хязгаарыг олоорой.", "For each weight find the smallest limit that covers it."), [f"Eq({pr(a)} + {pr(b)}, {s})", f"{a} <= {next(l for l in L if a <= l)}"])


@G_.kind("modelling", 1, [(1500, 2, 20), (2000, 3, 45), (1200, 4, 5)])
def _(c, h, m):
    n = h + 1
    return P(f"Зогсоол эхэлсэн цаг бүрд ${c}$ төгрөг авна. ${h}$ цаг ${m}$ минут зогсоход хэдэн төгрөг төлөх вэ?", f"A car park charges ${c}$ tugriks for every started hour. What does a stay of ${h}$ hours ${m}$ minutes cost?", tug(c * n),
             [(tug(c * h), "proportional", ("Эхэлсэн цаг ч бүтэн цагаар тооцогдоно.", "The started hour is charged too.")), (tug(Q(c * (h * 60 + m), 60)), "proportional"), (tug(c * (n + 1)), "one-step-off"), (tug(c), "partial-answer")],
             (f"${n}$ {nth(n)} цаг эхэлсэн тул ${n} \\cdot {c} = {big(c*n)}$ төгрөг.", f"Hour number ${n}$ has started, so ${n} \\cdot {c} = {big(c*n)}$ tugriks."), ("Хэдэн цаг эхэлсэн байна вэ?", "How many hours have started?"), [f"Eq(ceiling(Rational({h*60+m}, 60))*{c}, {c*n})"])


@G_.kind("figure", 2, [((1, 3, 5), (2, 5, 9), 3), ((2, 4, 6), (3, 4, 8), 2), ((1, 2, 5), (1, 4, 7), 2)])
def _(L, c, x):
    st = [0, *L]
    v = next(p for l, p in zip(L, c) if x <= l)
    w = c[c.index(v) + 1]
    fig = dfig(("Хугацаа (цаг)", "Time (hours)"), ("Төлбөр (мянган төгрөг)", "Cost (thousand tugriks)"), (0, 6), (0, 10), 1, 1,
               paths=[[(a, p), (b, p)] for a, b, p in zip(st, L, c)], points=list(zip(L, c)), open=[(a, p) for a, p in zip(st, c)])
    T = lambda q: tug(q * 1000)
    return P(f"Дугуй түрээслэх төлбөрийг графикаар үзүүлэв. ${x}$ цагийн түрээс хэдэн төгрөг вэ?", f"The graph shows the cost of hiring a bicycle. What does a hire of ${x}$ hours cost?", T(v),
             [(T(w), "open-dot"), (T(v + w), "both-pieces"), (T(x), "swap-xy", ("Төлбөрийг босоо тэнхлэгээс уншина.", "The cost is read on the vertical axis.")), (T(Q(v + w, 2)), "both-pieces", ("Хоёр шатлалын дундаж авахгүй.", "Do not average the two steps.")), (T(c[-1] + 1), "misread")],
             (f"${x}$ цаг дээрх битүү цэг ${v}$ мянган төгрөгийг заана: ${big(v*1000)}$ төгрөг.", f"The closed dot at ${x}$ hours is at ${v}$ thousand: ${big(v*1000)}$ tugriks."), ("Хил дээр битүү цэгийг уншина.", "At a boundary read the closed dot."), [f"Eq({v}*1000, {v*1000})", f"Ne({v}, {w})"], fig=fig)


@G_.kind("reverse", 2, [(8000, 5000, 28000), (10000, 6000, 28000), (12000, 7000, 47000)])
def _(p, q, t):
    n = 1 + (t - p) // q
    assert (t - p) % q == 0
    H_ = lambda v: u(v, "цаг", "hours")
    return P(f"Завь түрээслэх эхний цаг ${big(p)}$ төгрөг, дараа нь эхэлсэн цаг бүр ${big(q)}$ төгрөг. Болд ${big(t)}$ төгрөг төлсөн бол завийг хамгийн ихдээ хэдэн цаг түрээсэлсэн байж болох вэ?", f"The first hour of hiring a boat costs ${big(p)}$ tugriks and every started hour after it costs ${big(q)}$ tugriks. Bold paid ${big(t)}$ tugriks. What is the longest time he could have had the boat?", H_(n),
             [(H_(n - 1), "partial-answer", ("Эхний цагийг нэмээгүй байна.", "The first hour was not added.")), (H_(n + 1), "one-step-off"), (H_(Q(t, q)), "wrong-reason", ("Эхний цаг өөр үнэтэй.", "The first hour has a different price.")), (H_(Q(t, p + q)), "both-pieces", ("Эхний цагийн төлбөрийг нэг л удаа төлнө.", "The first-hour price is paid only once."))],
             (f"${big(t)} - {big(p)} = {big(t-p)}$, ${big(t-p)} \\div {big(q)} = {n-1}$. Эхний цагтай нийлээд ${n}$ цаг.", f"${big(t)} - {big(p)} = {big(t-p)}$ and ${big(t-p)} \\div {big(q)} = {n-1}$. With the first hour that is ${n}$ hours."), ("Эхний цагийн дараа хэдэн төгрөг төлсөн бэ?", "How much was paid after the first hour?"), [f"Eq({p} + {q}*({n} - 1), {t})"])


@G_.kind("direct", 2, [(Q(-23, 10), Q(17, 5)), (Q(-1, 2), Q(29, 10)), (Q(-41, 10), Q(6))])
def _(a, b):
    from sympy import floor
    from bank_kit import dec
    p, q = floor(a), floor(b)
    tr = lambda x: int(x)
    return P(f"$\\lfloor x \\rfloor$ нь $x$-ээс ихгүй хамгийн их бүхэл тоо. $\\lfloor {dec(a)} \\rfloor + \\lfloor {dec(b)} \\rfloor$ нийлбэрийг олоорой.", f"$\\lfloor x \\rfloor$ is the greatest integer that is not more than $x$. Find $\\lfloor {dec(a)} \\rfloor + \\lfloor {dec(b)} \\rfloor$.", f"${p+q}$",
             [(f"${tr(a) + q}$", "arith", (f"${p} < {dec(a)} < {tr(a)}$ тул бага талынхыг авна.", f"${p} < {dec(a)} < {tr(a)}$, so take the lower one.")), (f"${p + q + 2}$", "one-step-off"), (f"${dec(a + b)}$" if (a + b).q != 1 else f"${p+q-2}$", "wrong-reason", ("Тоо тус бүрийг эхлээд бүхэлчилнэ.", "Round each number first.")), (f"${p + q - 1}$", "one-step-off")],
             (f"$\\lfloor {dec(a)} \\rfloor = {p}$, $\\lfloor {dec(b)} \\rfloor = {q}$. Нийлбэр нь ${p+q}$.", f"$\\lfloor {dec(a)} \\rfloor = {p}$ and $\\lfloor {dec(b)} \\rfloor = {q}$. The sum is ${p+q}$."), ("Сөрөг тоог тоон шулуун дээр зүүн тийш бүхэлчилнэ.", "On the number line a negative number is rounded to the left."), [f"Eq(floor({S(a)}) + floor({S(b)}), {p+q})"])


@G_.kind("modelling", 2, [(10, 500, 700, 16), (15, 400, 650, 23), (20, 450, 600, 35)])
def _(L, p, q, n):
    v = L*p + (n-L)*q
    return P(f"Хэвлэлийн газар эхний ${L}$ хуудас тус бүрд ${p}$ төгрөг, түүнээс хэтэрсэн хуудас бүрд ${q}$ төгрөг авна. ${n}$ хуудас хэвлүүлэхэд хэдэн төгрөг төлөх вэ?", f"A print shop charges ${p}$ tugriks a page for the first ${L}$ pages and ${q}$ tugriks for every page above that. What do ${n}$ pages cost?", tug(v),
             [(tug(n*q), "whole-at-high-rate"), (tug(n*p), "whole-at-low-rate"), (tug((n-L)*q), "excess-only"), (tug(L*p + n*q), "both-pieces")],
             (f"${L} \\cdot {p} = {big(L*p)}$, ${n-L} \\cdot {q} = {big((n-L)*q)}$. Нийт ${big(v)}$ төгрөг.", f"${L} \\cdot {p} = {big(L*p)}$ and ${n-L} \\cdot {q} = {big((n-L)*q)}$. Together ${big(v)}$ tugriks."), (f"Хэдэн хуудас ${L}$-аас хэтэрсэн бэ?".replace(f"${L}$-аас", W(L, "abl")), f"How many pages are above ${L}$?"), [f"Eq({L}*{p} + ({n}-{L})*{q}, {v})"])


@G_.kind("modelling", 3, [(40, 8000, 46), (40, 10000, 44), (40, 12000, 45)])
def _(L, r, n):
    o = Q(3, 2) * r
    v = L*r + (n-L)*o
    return P(f"Ажилчин долоо хоногийн эхний ${L}$ цагт цаг тутам ${big(r)}$ төгрөг авна. ${L}$ цагаас хэтэрсэн цагийн хөлс $1.5$ дахин их. ${n}$ цаг ажилласан долоо хоногийн цалинг олоорой.", f"For the first ${L}$ hours of a week a worker earns ${big(r)}$ tugriks an hour. Hours above ${L}$ are paid at $1.5$ times that rate. Find the pay for a week of ${n}$ hours.", tug(v),
             [(tug(n*r), "whole-at-low-rate", ("Хэтэрсэн цагийг өндөр хөлсөөр бодно.", f"Hours above ${L}$ are paid at the higher rate.")), (tug(n*o), "whole-at-high-rate", ("Өндөр хөлс зөвхөн хэтэрсэн цагт үйлчилнэ.", f"The higher rate applies only to the hours above ${L}$.")), (tug((n-L)*o), "excess-only", ("Эхний цагуудын цалинг нэмээгүй байна.", "The pay for the normal hours was not added.")), (tug(L*r + (n-L)*o/3), "arith", ("Илүү цагт зөвхөн нэмэгдлийг биш, бүтэн $1.5$ дахин хөлс бодно.", "Overtime is paid at the full $1.5$ times rate, not just the extra half."))],
             (f"Илүү цагийн хөлс $1.5 \\cdot {big(r)} = {big(o)}$. ${L} \\cdot {big(r)} + {n-L} \\cdot {big(o)} = {big(v)}$ төгрөг.", f"The overtime rate is $1.5 \\cdot {big(r)} = {big(o)}$. ${L} \\cdot {big(r)} + {n-L} \\cdot {big(o)} = {big(v)}$ tugriks."), ("Хэдэн цаг илүү ажилласан бэ?", "How many hours of overtime were there?"), [f"Eq({L}*{r} + ({n}-{L})*{r}*Rational(3,2), {v})"])


@G_.kind("modelling", 3, [(5, 1000, 600), (10, 800, 500), (4, 1500, 900)])
def _(L, p, q):
    b = L*p - q*L
    return P(f"Такси эхний ${L}$ км-ийн километр тутамд ${p}$ төгрөг, түүнээс цааших километр тутамд ${q}$ төгрөг авна. $x > {L}$ үед $x$ км-ийн төлбөр $C(x)$-ийн томьёог хялбарчилж бичээрэй.", f"A taxi charges ${p}$ tugriks a kilometre for the first ${L}$ km and ${q}$ tugriks a kilometre after that. For $x > {L}$, write a simplified rule for the cost $C(x)$ of $x$ km.", f"$C(x) = {lin(q, b)}$",
             [(f"$C(x) = {lin(q, L*p)}$", "both-pieces", (f"Эхний ${L}$ км-ийг хоёр үнээр давхар тооцжээ.", f"The first ${L}$ km were charged at both rates.")), (f"$C(x) = {lin(q, 0)}$", "whole-at-low-rate", (f"Эхний ${L}$ км өөр үнэтэй.", f"The first ${L}$ km have a different price.")), (f"$C(x) = {lin(p + q, 0)}$", "both-pieces"), (f"$C(x) = {lin(q, -q*L)}$", "excess-only")],
             (f"Эхний ${L}$ км: ${big(L*p)}$. Үлдсэн $x - {L}$ км: ${q}(x - {L})$. $C(x) = {L*p} + {q}(x - {L}) = {lin(q, b)}$.", f"The first ${L}$ km cost ${big(L*p)}$ and the other $x - {L}$ km cost ${q}(x - {L})$. $C(x) = {L*p} + {q}(x - {L}) = {lin(q, b)}$."), (f"${L}$ км-ээс хойш хэдэн километр явсан бэ?", f"How many kilometres come after the first ${L}$ km?"), [f"Eq(expand({L}*{p} + {q}*(x - {L}) - ({q}*x + {b})), 0)"])


@G_.kind("reverse", 3, [(150, 180, 260, 210), (100, 170, 240, 145), (200, 190, 280, 250)])
def _(L, p, q, n):
    t = L*p + (n-L)*q
    K = lambda v: u(v, "кВт·ц", "kWh")
    return P(f"Цахилгааны эхний ${L}$ кВт·ц тус бүр ${p}$ төгрөг, хэтэрсэн кВт·ц тус бүр ${q}$ төгрөг. Айл ${big(t)}$ төгрөг төлсөн бол хэдэн кВт·ц хэрэглэсэн бэ?", f"The first ${L}$ kWh cost ${p}$ tugriks each and every kWh above that costs ${q}$ tugriks. A family paid ${big(t)}$ tugriks. How many kWh did they use?", K(n),
             [(K(n - L), "excess-only", (f"Энэ нь зөвхөн хэтэрсэн хэсэг.", "That is only the part above the limit.")), (K(round(t / p)), "whole-at-low-rate"), (K(round(t / q)), "whole-at-high-rate"), (K(n + 10), "arith")],
             (f"${L} \\cdot {p} = {big(L*p)}$ төгрөг. ${big(t)} - {big(L*p)} = {big(t-L*p)}$, ${big(t-L*p)} \\div {q} = {n-L}$. Нийт ${L} + {n-L} = {n}$ кВт·ц.", f"${L} \\cdot {p} = {big(L*p)}$ tugriks. ${big(t)} - {big(L*p)} = {big(t-L*p)}$ and ${big(t-L*p)} \\div {q} = {n-L}$. In total ${L} + {n-L} = {n}$ kWh."), (f"Эхний ${L}$ кВт·ц хэдэн төгрөг болох вэ?", f"What do the first ${L}$ kWh cost?"), [f"Eq({L}*{p} + ({n}-{L})*{q}, {t})", f"{n} > {L}"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Алдааг олж, зөв хариуг бичнэ.", "Find the mistake and write the right answer."),
         ("Абсолют утга, хил, тарифтай холбоотой түгээмэл алдааг засах.", "Correct the usual mistakes with absolute values, boundaries and tariffs."),
         ("Нэг тоо орлуулж хариуг шалгана.", "Substitute a number to test the answer."))


@G.kind("find-the-mistake", 1, [(1, -4, 2), (2, 3, -1), (-1, -5, -6)])
def _(a, h, k):
    return P(f"Анужин {Y(a, h, k)} графикийн орой ${pt(-h, k)}$ гэв. Зөв оройг бичээрэй.", f"Anujin says the vertex of {Y(a, h, k)} is ${pt(-h, k)}$. Write the right vertex.", f"${pt(h, k)}$",
             [(f"${pt(-h, -k)}$", "outside-sign", ("Хоёр координатын тэмдэг хоёулаа буруу байна.", "Both coordinates have the wrong sign.")), (f"${pt(h, -k)}$", "outside-sign"), (f"${pt(k, h)}$", "swap-hk"), (f"${pt(k, -h)}$", "swap-hk")],
             (f"Орой дээр абсолют утга тэг болно: ${lin(1, -h)} = 0$, $x = {h}$. Анужин тэмдгийг эсрэгээр уншжээ.", f"At the vertex the absolute value is zero: ${lin(1, -h)} = 0$, $x = {h}$. Anujin read the sign the wrong way."), (f"$x = {-h}$ үед абсолют утга тэг болж байна уу?", f"Is the absolute value zero at $x = {-h}$?"), [chk(a, h, k, h, k), f"Ne(Abs({-h} - ({h})), 0)"])


@G.kind("find-the-mistake", 1, [((1, 4), (3, -2), 2), ((2, 5), (-1, 1), -3), ((-1, 6), (2, 1), 4)])
def _(l, r, c):
    w, v = l[0]*c + l[1], r[0]*c + r[1]
    return P(f"$f(x) = {pw2(l, r, c)}$. Билгүүн $f({c}) = {w}$ гэж бодов. Зөв утгыг олоорой.", f"$f(x) = {pw2(l, r, c)}$. Bilguun found $f({c}) = {w}$. Find the right value.", f"${v}$",
             [(f"${v + w}$", "both-pieces"), (f"${rat(Q(v + w, 2))}$", "both-pieces"), (f"${r[0]*c - r[1]}$", "sign-lost"), (f"${v + 1}$", "arith")],
             (f"$x = {c}$ нь $x \\ge {c}$ нөхцөлд хамаарна. Билгүүн эхний мөрийг хэрэглэжээ. $f({c}) = {r[0]} \\cdot {br(c)} {sg(r[1])} = {v}$.", f"$x = {c}$ belongs to the condition $x \\ge {c}$, but Bilguun used the first row. $f({c}) = {r[0]} \\cdot {br(c)} {sg(r[1])} = {v}$."), ("Аль мөрөнд тэнцүүгийн тэмдэг байна вэ?", "Which row has the equals sign?"), [f"{c} >= {c}", f"Eq({r[0]}*({c}) + ({r[1]}), {v})", f"Ne({v}, {w})"])


@G.kind("find-the-mistake", 1, [(2, -1), (5, 3), (-4, -9)])
def _(h, x):
    v = abs(x - h)
    return P(f"Номин «бүх $x$-ийн хувьд $|{lin(1, -h)}| = {lin(1, -h)}$» гэв. $x = {x}$ үед зүүн ба баруун талын утгыг олж, буруу болохыг харуулаарай.", f"Nomin says “$|{lin(1, -h)}| = {lin(1, -h)}$ for every $x$”. Find the left and right sides at $x = {x}$ to show that this is wrong.", two(v, x - h),
             [(two(x - h, x - h), "abs-negative"), (two(v, v), "sign-lost", ("Баруун талд абсолют утга байхгүй.", "There is no absolute value on the right.")), (two(abs(x) + abs(h), x - h) if abs(x) + abs(h) != v else two(v + 1, x - h), "arith"), (two(v, x + h), "sign-lost")],
             (f"Зүүн тал $|{x} {sg(-h)}| = {v}$, баруун тал ${x} {sg(-h)} = {x-h}$. Тэнцүү биш.", f"The left side is $|{x} {sg(-h)}| = {v}$ and the right side is ${x} {sg(-h)} = {x-h}$. They are not equal."), ("Абсолют утга сөрөг байж болох уу?", "Can an absolute value be negative?"), [f"Eq(Abs({x} - ({h})), {v})", f"Eq({x} - ({h}), {x-h})", f"Ne({v}, {x-h})"])


@G.kind("find-the-mistake", 2, [(-3,), (2,), (-1,)])
def _(k):
    return P(f"Сүхээ энэ графикийн тэгшитгэлийг {Y(1, -k, 0)} гэж бичжээ. Зөв тэгшитгэлийг бичээрэй.", f"Sukhee wrote {Y(1, -k, 0)} for this graph. Write the right equation.", Y(1, 0, k),
             [(Y(1, k, 0), "swap-hk"), (Y(1, 0, -k), "outside-sign"), (Y(-1, 0, k), "opens-wrong")],
             (f"Орой ${pt(0, k)}$ цэгт байна: график хажуу тийш биш, босоо шилжсэн. {Y(1, 0, k)}.", f"The vertex is at ${pt(0, k)}$: the graph moved vertically, not sideways. {Y(1, 0, k)}."), ("Орой аль тэнхлэг дээр байна вэ?", "On which axis is the vertex?"), [chk(1, 0, k, 0, k), chk(1, 0, k, 2, 2 + k)], fig=plane(paths=[vpath(1, 0, k)]))


@G.kind("find-the-mistake", 2, [(20000, 1, 30), (16000, 2, 30), (24000, 1, 15)])
def _(c, h, m):
    t = Q(h * 60 + m, 60)
    n = h + 1
    w = c * t
    from bank_kit import dec
    return P(f"Теннисний талбайн түрээс эхэлсэн цаг бүрд ${big(c)}$ төгрөг. Марал ${h}$ цаг ${m}$ минутын төлбөрийг ${dec(t)} \\cdot {big(c)} = {big(w)}$ төгрөг гэж бодов. Зөв төлбөрийг олоорой.", f"A tennis court costs ${big(c)}$ tugriks for every started hour. For ${h}$ h ${m}$ min Maral worked out ${dec(t)} \\cdot {big(c)} = {big(w)}$ tugriks. Find the right charge.", tug(n * c),
             [(tug(h * c), "proportional", ("Эхэлсэн цагийг хаяж болохгүй.", "The started hour cannot be dropped.")), (tug((n + 1) * c), "one-step-off"), (tug(w + c), "proportional"), (tug(c), "partial-answer")],
             (f"Эхэлсэн цагийг бүтнээр тооцно: ${n}$ цаг, ${n} \\cdot {big(c)} = {big(n*c)}$ төгрөг.", f"A started hour is charged in full: ${n}$ hours, ${n} \\cdot {big(c)} = {big(n*c)}$ tugriks."), (f"${h}$ цаг ${m}$ минутад хэдэн цаг эхэлсэн бэ?", f"How many hours have started after ${h}$ h ${m}$ min?"), [f"Eq(ceiling({S(t)})*{c}, {n*c})", f"Ne({S(w)}, {n*c})"])


@G.kind("find-the-mistake", 2, [(10, 1000, 1500, 14), (5, 1200, 2000, 8), (20, 800, 1100, 25)])
def _(L, p, q, n):
    v = L*p + (n-L)*q
    return P(f"Утасны интернэтийн эхний ${L}$ ГБ тус бүр ${p}$ төгрөг, түүнээс хэтэрсэн ГБ тус бүр ${q}$ төгрөг. Тэмүүлэн ${n}$ ГБ-ын төлбөрийг ${n} \\cdot {q} = {big(n*q)}$ төгрөг гэж бодов. Зөв төлбөрийг олоорой.", f"The first ${L}$ GB of mobile data cost ${p}$ tugriks each and every GB above that costs ${q}$ tugriks. For ${n}$ GB Temuulen worked out ${n} \\cdot {q} = {big(n*q)}$ tugriks. Find the right cost.", tug(v),
             [(tug(n*p), "whole-at-low-rate"), (tug((n-L)*q), "excess-only"), (tug(L*q + (n-L)*p), "both-pieces", ("Хоёр үнийг сольж хэрэглэжээ.", "The two rates were swapped.")), (tug(L*p + n*q), "both-pieces")],
             (f"Өндөр үнэ зөвхөн хэтэрсэн ${n-L}$ ГБ-д үйлчилнэ: ${L} \\cdot {p} + {n-L} \\cdot {q} = {big(v)}$ төгрөг.", f"The higher rate applies only to the ${n-L}$ GB above the limit: ${L} \\cdot {p} + {n-L} \\cdot {q} = {big(v)}$ tugriks."), ("Өндөр үнэ хэдэн ГБ-д үйлчлэх вэ?", "How many GB have the higher rate?"), [f"Eq({L}*{p} + ({n}-{L})*{q}, {v})"])


@G.kind("find-the-mistake", 3, [((1, 5), (2, 3), 1, 3), ((-1, 3), (2, -5), 0, 1), ((-1, 1), (1, -7), 2, -2)])
def _(l, r, c, k):
    p, q = Q(k - l[1], l[0]), Q(k - r[1], r[0])
    gp, gq = p < c, q >= c
    good, bad = (p, q) if gp and not gq else (q, p) if gq and not gp else (None, None)
    X_ = lambda *v: "$" + ",\\ ".join(f"x = {rat(a)}" for a in v) + "$"
    if good is None:  # both fit: nothing to reject
        raise AssertionError((p, q, c))
    return P(f"$f(x) = {pw2(l, r, c)}$. Анужин $f(x) = {k}$ тэгшитгэлээс $x = {rat(p)}$ ба $x = {rat(q)}$ гэсэн хоёр шийд гаргажээ. Аль нь үнэхээр шийд болох вэ?", f"$f(x) = {pw2(l, r, c)}$. From $f(x) = {k}$ Anujin got two solutions, $x = {rat(p)}$ and $x = {rat(q)}$. Which one is really a solution?", X_(good),
             [(X_(bad), "outside-piece"), (X_(p, q), "outside-piece", unfit(bad, bad == p)), (("шийдгүй", "no solution"), "wrong-reason", (f"$x = {rat(good)}$ өөрийн хэсгийн нөхцөлийг хангана.", f"$x = {rat(good)}$ satisfies the condition of its piece."))],
             (f"$x = {rat(bad)}$ нь ${lin(*(l if bad == p else r))}$ томьёоноос гарсан ч $x {'<' if bad == p else chr(92) + 'ge'} {c}$ нөхцөлийг хангахгүй. $x = {rat(good)}$ нөхцөлөө хангана.", f"$x = {rat(bad)}$ comes from ${lin(*(l if bad == p else r))}$ but does not satisfy $x {'<' if bad == p else chr(92) + 'ge'} {c}$. $x = {rat(good)}$ satisfies its condition."), ("Шийд бүр аль мөрнөөс гарсан бэ? Тэр мөрийн нөхцөлийг шалгаарай.", "Which row did each solution come from? Check that row's condition."), [f"Eq({S(p)} < {c}, {gp})", f"Eq({S(q)} >= {c}, {gq})", f"Eq({l[0]}*{S(p)} + ({l[1]}), {k})", f"Eq({r[0]}*{S(q)} + ({r[1]}), {k})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Хэд хэдэн алхмыг дараалан хийнэ.", "Several steps, one after another."),
         ("V график, хэсэгчилсэн томьёо, тарифыг нэг бодлогод хослуулах.", "Combine V graphs, piecewise rules and tariffs in one problem."),
         ("Эхлээд аль хэсэг дээр ажиллаж байгаагаа тодорхойлно.", "First decide which piece you are working on."))


@H.kind("multi-step", 2, [(1, -4, -1, 4), (-2, 1, 1, 7), (3, 2, -1, 14)])
def _(h, k, x, y):
    a = Q(y - k, abs(x - h))
    return P(f"V хэлбэрийн графикийн орой ${pt(h, k)}$ бөгөөд график ${pt(x, y)}$ цэгийг дайрна. Тэгшитгэлийг нь $y = a|x - h| + k$ хэлбэрт бичээрэй.", f"A V-shaped graph has vertex ${pt(h, k)}$ and passes through ${pt(x, y)}$. Write its equation in the form $y = a|x - h| + k$.", Y(a, h, k),
             [(Y(a, -h, k), "inside-sign"), (Y(-a, h, k), "opens-wrong", ("Налалт сөрөг байгаа нь зүүн гар. $a$ нь баруун гарын налалт.", "The negative slope belongs to the left arm. $a$ is the slope of the right arm.")), (Y(1, h, k), "slope-of-arm"), (Y(a, h, -k), "outside-sign"), (Y(a + 1, h, k), "slope-of-arm")],
             (f"${y} = a|{x} {sg(-h)}| {sg(k)}$, ${y - k} = {abs(x-h)}a$, $a = {rat(a)}$. {Y(a, h, k)}.",) * 2, ("Оройг хэлбэрт тавиад, цэгийг орлуулж $a$-г олоорой.", "Put in the vertex, then substitute the point to find $a$."), [chk(a, h, k, x, y), chk(a, h, k, h, k)])


@H.kind("figure", 2, [(1, -1, -2, 2), (2, 1, -4, 4), (1, 0, -1, 4)])
def _(a, h, k, y):
    d = Q(y - k, a)
    s = d * (y - k)
    return P(f"V график ба $y = {y}$ шулуун гурвалжин үүсгэнэ. Гурвалжны талбайг олоорой.", f"The V and the line $y = {y}$ form a triangle. Find its area.", f"${s}$",
             [(f"${2*s}$", "partial-answer", ("Суурь ба өндрийн үржвэрийн хагасыг авна.", "Take half of base times height.")), (f"${rat(s/2)}$", "partial-answer", ("Суурь нь хоёр гарын хоорондох бүтэн зай.", "The base is the whole distance between the arms.")), (f"${rat(2*d + y - k)}$", "arith", ("Суурь ба өндрийг нэмжээ.", "The base and height were added.")), (f"${s + 2}$", "arith")],
             (f"Суурь нь ${pt(h-d, y)}$ ба ${pt(h+d, y)}$ цэгийн хооронд, урт нь ${2*d}$. Өндөр нь ${y} - ({k}) = {y-k}$. Талбай $\\frac{{1}}{{2}} \\cdot {2*d} \\cdot {y-k} = {s}$.", f"The base runs between ${pt(h-d, y)}$ and ${pt(h+d, y)}$ and has length ${2*d}$. The height is ${y} - ({k}) = {y-k}$. The area is $\\frac{{1}}{{2}} \\cdot {2*d} \\cdot {y-k} = {s}$."),
             ("Гурвалжны суурь хэвтээ шулуун дээр, өндөр нь оройгоос хэмжигдэнэ.", "The base lies on the horizontal line and the height is measured from the vertex."), [chk(a, h, k, h - d, y), chk(a, h, k, h + d, y), f"Eq(Rational(1,2)*{2*d}*{y-k}, {s})"], fig=plane(paths=[vpath(a, h, k)], lines=[(0, y)]))


@H.kind("compare", 3, [(2000, 9000), (1500, 8000), (3000, 10000)])
def _(c, f):
    n = f // c
    return P(f"А зогсоол эхэлсэн цаг бүрд ${c}$ төгрөг, Б зогсоол хугацаанаас үл хамааран ${big(f)}$ төгрөг авна. Зогсох хугацаа $t$ цаг ямар байхад Б хямд вэ? Тэнцэтгэл бишээр бичээрэй.", f"Car park A charges ${c}$ tugriks for every started hour. Car park B charges ${big(f)}$ tugriks for any length of stay. For which stays of $t$ hours is B cheaper? Write an inequality.", f"$t > {n}$",
             [(f"$t \\ge {n}$", "boundary", (f"Яг ${n}$ цагт А нь ${big(n*c)}$ төгрөг, хямд хэвээр.", f"At exactly ${n}$ hours A costs ${big(n*c)}$ tugriks, which is still cheaper.")), (f"$t > {rat(Q(f, c))}$", "proportional"), (f"$t > {n+1}$", "one-step-off", (f"${n+1}$ {nth(n + 1)} цаг эхэлмэгц А үнэтэй болно.", f"A becomes dearer as soon as hour ${n+1}$ starts.")), (f"$t < {n}$", "wrong-reason", ("Богино хугацаанд А хямд.", "For short stays A is cheaper."))],
             (f"${n}$ цаг хүртэл А хамгийн ихдээ ${big(n*c)}$ төгрөг. ${n}$ цагаас хэтэрмэгц ${big((n+1)*c)}$ төгрөг болж ${big(f)}$ төгрөгөөс давна.", f"Up to ${n}$ hours A costs at most ${big(n*c)}$ tugriks. As soon as the stay passes ${n}$ hours it costs ${big((n+1)*c)}$ tugriks, more than ${big(f)}$ tugriks."), (f"А зогсоолын төлбөр хэдэн цаг дээр ${big(f)}$ төгрөгөөс давах вэ?", f"When does the cost at A go above ${big(f)}$ tugriks?"), [f"{n*c} < {f}", f"{(n+1)*c} > {f}"])


@H.kind("multi-step", 2, [(20, 25000, 20000, 50), (10, 30000, 24000, 30), (30, 18000, 15000, 45)])
def _(L, p, q, n):
    t = L*p + (n-L)*q
    v = Q(t, n)
    return P(f"Цамцны захиалгад эхний ${L}$ ширхэг тус бүр ${big(p)}$ төгрөг, түүнээс хэтэрсэн ширхэг тус бүр ${big(q)}$ төгрөг. Нийт ${n}$ цамц захиалбал нэг цамц дунджаар хэдэн төгрөг болох вэ?", f"In an order of shirts the first ${L}$ cost ${big(p)}$ tugriks each and every shirt above that costs ${big(q)}$ tugriks. If ${n}$ shirts are ordered, what is the average price of a shirt?", tug(v),
             [(tug(Q(p + q, 2)), "both-pieces", ("Хоёр үнээр авсан тоо тэнцүү биш тул энгийн дундаж тохирохгүй.", "Different numbers were bought at the two prices, so a plain average does not work.")), (tug(q), "wrong-reason", (f"Эхний ${L}$ цамц өөр үнэтэй.", f"The first ${L}$ shirts have a different price.")), (tug(t), "partial-answer", ("Энэ нь нийт үнэ. Цамцны тоонд хуваана.", "That is the total. Divide it by the number of shirts.")), (tug(p), "whole-at-low-rate")],
             (f"Нийт үнэ ${L} \\cdot {big(p)} + {n-L} \\cdot {big(q)} = {big(t)}$. Дундаж нь ${big(t)} \\div {n} = {big(v)}$ төгрөг.", f"The total is ${L} \\cdot {big(p)} + {n-L} \\cdot {big(q)} = {big(t)}$. The average is ${big(t)} \\div {n} = {big(v)}$ tugriks."), ("Эхлээд нийт үнийг олоорой.", "Find the total price first."), [f"Eq(({L}*{p} + ({n}-{L})*{q})/Integer({n}), {S(v)})"])


@H.kind("figure", 3, [([(0, 0), (2, 8), (3, 8), (5, 14)],), ([(0, 0), (1, 6), (4, 6), (6, 14)],), ([(0, 0), (3, 6), (4, 6), (6, 12)],)])
def _(p):
    (a, b), (c, d) = p[2], p[3]
    m = Q(d - b, c - a)
    k = b - m * a
    m1 = Q(p[1][1], p[1][0])
    return P(f"Графикт аялагчийн $t$ цагт туулсан замыг $d$ километрээр үзүүлэв. ${a} \\le t \\le {c}$ үеийн $d$-г $t$-ээр илэрхийлсэн томьёог бичээрэй.", f"The graph shows the distance $d$ in kilometres that a hiker has walked after $t$ hours. Write a formula for $d$ in terms of $t$ for ${a} \\le t \\le {c}$.", f"$d = {lin(m, k, 't')}$",
             [(f"$d = {lin(m, b, 't')}$", "misread", (f"${b}$ км нь $t = 0$ биш, $t = {a}$ үеийн зам.", f"${b}$ km is the distance at $t = {a}$, not at $t = 0$.")), (f"$d = {lin(m, 0, 't')}$", "forgot-constant"), (f"$d = {lin(m1, 0, 't')}$" if (m1, 0) != (m, k) and m1 != m else f"$d = {b}$", "wrong-piece"), (f"$d = {lin(m, -k, 't')}$", "sign-lost"), (f"$d = {lin(m+1, k, 't')}$", "slope-of-arm")],
             (f"Хурд нь ${F(f'{d} - {b}', f'{c} - {a}')} = {m}$ км/ц. $t = {a}$ үед $d = {b}$ тул $d = {b} + {m}(t - {a}) = {lin(m, k, 't')}$.", f"The speed is ${F(f'{d} - {b}', f'{c} - {a}')} = {m}$ km/h. At $t = {a}$, $d = {b}$, so $d = {b} + {m}(t - {a}) = {lin(m, k, 't')}$."), ("Энэ хэсгийн налалтыг олоод, эхний цэгийг нь ашиглаарай.", "Find the slope of this part and use its starting point."), [f"Eq({m}*{a} + ({k}), {b})", f"Eq({m}*{c} + ({k}), {d})"],
             fig=dfig(("Хугацаа (цаг)", "Time (hours)"), ("Зам (км)", "Distance (km)"), (0, 6), (0, 14), 1, 2, paths=[p]))


@H.kind("multi-step", 3, [(2, Q(1, 2), 2), (1, Q(1, 3), 3), (-1, Q(1, 2), 4)])
def _(h, m, b):
    # |x - h| = mx + b
    q = (b + h) / (1 - m)
    p = (h - b) / (1 + m)
    g = lin(m, b)
    X_ = lambda *v: "$" + ",\\ ".join(f"x = {rat(a)}" for a in v) + "$"
    return P(f"$y = |{lin(1, -h)}|$ ба $y = {g}$ графикийн огтлолцох цэгүүдийн $x$-ийг олоорой.", f"Find $x$ at each point where the graphs $y = |{lin(1, -h)}|$ and $y = {g}$ meet.", X_(p, q),
             [(X_(q), "one-solution", ("Зүүн гарыг ч шалгаарай.", "Check the left arm too.")), (X_(p), "one-solution", ("Баруун гарыг ч шалгаарай.", "Check the right arm too.")), (X_(-q, q), "arith", ("Энд шулуун налуу тул шийдүүд тэгш хэмтэй биш.", "The line is slanted here, so the solutions are not symmetric.")), (X_(p - 1, q + 1), "arith")],
             (f"Баруун гар: ${lin(1, -h)} = {g}$, $x = {rat(q)}$. Зүүн гар: ${lin(-1, h)} = {g}$, $x = {rat(p)}$.", f"Right arm: ${lin(1, -h)} = {g}$, $x = {rat(q)}$. Left arm: ${lin(-1, h)} = {g}$, $x = {rat(p)}$."), ("Гар тус бүрд нэг тэгшитгэл бичээрэй.", "Write one equation for each arm."), [f"Eq(Abs({S(x)} - ({h})), {S(m)}*{S(x)} + {b})" for x in (p, q)] + [f"{S(q)} >= {h}", f"{S(p)} < {h}"])


@H.kind("figure", 3, [([(0, 0), (3, 30), (7, 30), (13, 0)], 20, 2, 9), ([(0, 0), (2, 40), (6, 40), (14, 0)], 20, 1, 10), ([(0, 0), (6, 30), (8, 30), (11, 0)], 10, 2, 10)])
def _(p, y, a, b):
    d = b - a
    s_ = lambda v: u(v, "секунд", "seconds")
    r, f = Q(p[1][1], p[1][0]), Q(p[2][1], p[3][0] - p[2][0])
    return P(f"Графикт дроны өндрийг үзүүлэв. Дрон ${y}$ метрээс дээш өндөрт хэдэн секунд байсан бэ?", f"The graph shows the height of a drone. For how many seconds was it higher than ${y}$ metres?", s_(d),
             [(s_(p[2][0] - p[1][0]), "partial-answer", ("Энэ нь зөвхөн хамгийн дээд өндөрт байсан хугацаа.", "That is only the time at the greatest height.")), (s_(b), "partial-answer", (f"Дрон ${y}$ метрт хүрэхээс өмнөх хугацааг хасаарай.", f"Take away the time before it reached ${y}$ metres.")), (s_(p[3][0]), "misread", ("Энэ нь нислэгийн нийт хугацаа.", "That is the length of the whole flight.")), (s_(d + 1), "one-step-off")],
             (f"Өгсөхдөө $t = {a}$ үед, буухдаа $t = {b}$ үед ${y}$ метрт байна. ${b} - {a} = {d}$ секунд.", f"It is at ${y}$ metres at $t = {a}$ on the way up and at $t = {b}$ on the way down. ${b} - {a} = {d}$ seconds."), (f"Дрон хэзээ яг ${y}$ метр өндөрт байсан бэ?", f"When was the drone exactly ${y}$ metres high?"), [f"Eq({S(r)}*{a}, {y})", f"Eq({p[2][1]} - {S(f)}*({b} - {p[2][0]}), {y})", f"Eq({b} - {a}, {d})"],
             fig=dfig(("Хугацаа (секунд)", "Time (seconds)"), ("Өндөр (м)", "Height (m)"), (0, 14), (0, 40), 1, 10, paths=[p]))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Абсолют утгын утга санааг бүтээлчээр ашиглана.", "Use the meaning of the absolute value in a new way."),
         ("Абсолют утгыг зай гэж ойлгож, хэд хэдэн хэсэгт хуваан бодох.", "See the absolute value as a distance and split into cases."),
         ("Дүрэм солигдох цэгүүдийг олж, хэсэг бүрийг тусад нь үзнэ.", "Find where the rule changes and look at each part."))


@X.kind("multi-step", 4, [(1, 5), (-2, 4), (3, 10)])
def _(a, b):
    v = b - a
    m = Q(a + b, 2)
    return P(f"$y = |{lin(1, -a)}| + |{lin(1, -b)}|$ функцийн хамгийн бага утгыг олоорой.", f"Find the least value of $y = |{lin(1, -a)}| + |{lin(1, -b)}|$.", f"${v}$",
             [("$0$", "abs-negative", ("Хоёр абсолют утга нэгэн зэрэг тэг болохгүй.", "The two absolute values cannot both be zero at once.")), (f"${abs(a) + abs(b)}$" if abs(a) + abs(b) != v else f"${v + 2}$", "misread", ("Энэ нь $x = 0$ үеийн утга.", "That is the value at $x = 0$.") if abs(a) + abs(b) != v else ("Тооцоог дахин шалгаарай.", "Check the calculation again.")), (f"${rat(m)}$", "swap-xy", ("Энэ нь утга биш, $x$.", "That is an $x$, not the value.")), (f"${rat(Q(v, 2))}$", "partial-answer", ("Энэ нь зөвхөн нэг абсолют утгын хэмжээ.", "That is the size of just one of the absolute values.")), (f"${v+1}$", "arith")],
             (f"$x$ нь ${a}$ ба ${b}$ хоёрын хооронд байхад хоёр зайн нийлбэр яг ${b} - ({a}) = {v}$. Гадна талд нь нийлбэр үүнээс их.", f"When $x$ is between ${a}$ and ${b}$, the two distances add up to exactly ${b} - ({a}) = {v}$. Outside, the sum is larger."), (f"$|{lin(1, -a)}|$ нь тоон шулуун дээрх $x$ ба ${a}$ хоёрын хоорондох зай.", f"$|{lin(1, -a)}|$ is the distance between $x$ and ${a}$ on the number line."),
             [f"Eq(Abs({S(m)} - ({a})) + Abs({S(m)} - ({b})), {v})", f"Abs({a-1} - ({a})) + Abs({a-1} - ({b})) > {v}", f"Abs({b+1} - ({a})) + Abs({b+1} - ({b})) > {v}"])


@X.kind("multi-step", 4, [(3, 2), (4, 4), (2, 5)])
def _(c, k):
    n = len({s * t for t in (c + k, c - k) if t >= 0 for s in (1, -1)})
    ex = {4: (f"$|x| - {c} = {k}$ эсвэл $|x| - {c} = {-k}$. $|x| = {c+k}$ ба $|x| = {c-k}$ тус бүр хоёр шийдтэй, нийт ${n}$.", f"$|x| - {c} = {k}$ or $|x| - {c} = {-k}$. $|x| = {c+k}$ and $|x| = {c-k}$ have two solutions each, ${n}$ in all."),
          3: (f"$|x| = {c+k}$ хоёр шийдтэй, $|x| = 0$ нэг шийдтэй, нийт ${n}$.", f"$|x| = {c+k}$ has two solutions and $|x| = 0$ has one, ${n}$ in all."),
          2: (f"$|x| = {c+k}$ хоёр шийдтэй, $|x| = {c-k}$ шийдгүй, нийт ${n}$.", f"$|x| = {c+k}$ has two solutions and $|x| = {c-k}$ has none, ${n}$ in all.")}[n]
    return P(f"$||x| - {c}| = {k}$ тэгшитгэл хэдэн шийдтэй вэ?", f"How many solutions does $||x| - {c}| = {k}$ have?", f"${n}$", [(f"${i}$", "one-solution" if i < n else "wrong-reason", ("Гадна ба дотор талын абсолют утга бүрийг тусад нь задлаарай.", "Open the outer and the inner absolute value one at a time.")) for i in (1, 2, 3, 4) if i != n],
             ex, (f"Эхлээд $|x| - {c}$ ямар хоёр утгатай байж болохыг олоорой.", f"First find the two possible values of $|x| - {c}$."), [f"Eq(Abs(Abs({c+k}) - {c}), {k})", f"Eq(sign({c-k}), {(c > k) - (c < k)})", f"Eq(2 + (1 + sign({c-k})), {n})"])


@X.kind("multi-step", 4, [(4,), (3,), (6,)])
def _(k):
    s = 2 * k * k
    return P(f"$|x| + |y| = {k}$ тэгшитгэлийн график битүү дөрвөн өнцөгт үүсгэнэ. Түүний талбайг олоорой.", f"The graph of $|x| + |y| = {k}$ is a closed four-sided shape. Find its area.", f"${s}$",
             [(f"${k*k}$", "partial-answer", ("Дөрвөн гурвалжныг бүгдийг нь нэмээрэй.", "Add up all four triangles.")), (f"${4*k*k}$", "arith", (f"Диагональ нь ${2*k}$, тал нь биш.", f"${2*k}$ is the diagonal, not the side.")), (f"${rat(Q(k*k, 2))}$", "partial-answer", ("Энэ нь зөвхөн нэг дөрөвт дэх гурвалжин.", "That is the triangle in just one quadrant.")), (f"${4*k}$", "arith", ("Талбайг олно, оройн координатыг нэмэхгүй.", "Find the area, do not add coordinates."))],
             (f"Оройнууд нь ${pt(k, 0)}$, ${pt(0, k)}$, ${pt(-k, 0)}$, ${pt(0, -k)}$. Дөрвөн тэгш өнцөгт гурвалжны талбай $4 \\cdot \\frac{{1}}{{2}} \\cdot {k} \\cdot {k} = {s}$.", f"The corners are ${pt(k, 0)}$, ${pt(0, k)}$, ${pt(-k, 0)}$, ${pt(0, -k)}$. The four right triangles have total area $4 \\cdot \\frac{{1}}{{2}} \\cdot {k} \\cdot {k} = {s}$."), ("$x \\ge 0$, $y \\ge 0$ үед тэгшитгэл ямар болох вэ?", "What does the equation become when $x \\ge 0$ and $y \\ge 0$?"), [f"Eq(4*Rational(1,2)*{k}*{k}, {s})", f"Eq(Abs({k}) + Abs(0), {k})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
