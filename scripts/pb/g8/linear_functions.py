# -*- coding: utf-8 -*-
"""Grade 8 · Linear functions.

Skill: read a straight-line relation in any of its four forms (rule, table,
graph, story), move between them, and say what m and b mean.
What goes wrong: slope upside down, sign lost in a difference, m and b swapped,
"straight line" taken for "proportional", start value read as the rate.
Can do it: from two readings of a real situation, write the rule, predict, and
say what each number means.
"""
from bank_kit import WHY, F, P, Part, W, big, lin, par, plane, pt, rat, sg, table
from sympy import Rational as Q

UNIT, PREFIX = "linear-functions", "g8-lf"
TITLE = ("Шугаман функц", "Linear Functions")
BLURB = ("Функц мөн эсэхийг таних, налалтыг цэг, хүснэгт, графикаас олох, тэгшитгэл бичих, пропорционал хамаарлыг ялгах, бодит байдлыг шугаман функцээр дүрслэх.",
         "Recognising a function, slope from points, tables and graphs, writing the equation, telling proportional from linear, and modelling real situations.")
MASTERY = {
    "skill": ("Шугаман хамаарлыг тэгшитгэл, хүснэгт, график, өгүүлбэр гэсэн дөрвөн хэлбэрийн алинаар нь ч уншиж, нэгээс нь нөгөөд шилжүүлж, $m$ ба $b$ юу илэрхийлэхийг тайлбарлана.",
              "Read a linear relation as an equation, a table, a graph or a story, move between them, and say what $m$ and $b$ mean."),
    "mistakes": [
        ("Налалтыг урвуу бодох: $x$-ийн өөрчлөлтийг $y$-ийн өөрчлөлтөд хуваах.", "Slope upside down: change in $x$ over change in $y$."),
        ("Сөрөг координат хасахдаа тэмдэг алдах.", "Losing a sign when subtracting a negative coordinate."),
        ("$m$ ба $b$-г солих.", "Swapping $m$ and $b$."),
        ("Шулуун график бүрийг пропорционал гэж үзэх.", "Taking every straight line for a proportional relationship."),
        ("Эхний утгыг өөрчлөлтийн хурд гэж андуурах.", "Reading the starting value as the rate of change."),
    ],
    "canDo": ("Бодит байдлын хоёр хэмжилтээс функцийн тэгшитгэлийг бичиж, цаашдын утгыг таамаглаж, тоо бүрийн утгыг тайлбарлана.",
              "From two readings of a real situation, write the rule, predict a later value and explain what each number means."),
}
WHY.update({
    "slope-upside-down": ("Хуваалтыг урвуу хийжээ: $y$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваана.", "The division is upside down: change in $y$ over change in $x$."),
    "slope-sign": ("Тэмдэг алдсан байна. Хоёр ялгаврыг нэг дарааллаар хасах хэрэгтэй.", "A sign was lost. Subtract in the same order on top and bottom."),
    "slope-is-rise": ("Энэ нь зөвхөн $y$-ийн өөрчлөлт. $x$-ийн өөрчлөлтөд хуваах үлджээ.", "That is only the change in $y$. It still has to be divided by the change in $x$."),
    "swap-m-b": ("$m$ ба $b$-г сольжээ: $m$ нь $x$-ийн өмнөх коэффициент.", "$m$ and $b$ are swapped: $m$ is the number in front of $x$."),
    "sign-of-b": ("Сул гишүүний тэмдгийг алдсан байна.", "The sign of the constant term is lost."),
    "sign-of-m": ("Налалтын тэмдгийг алдсан байна: шулуун өсөж байна уу, буурч байна уу?", "The sign of the slope is lost: is the line rising or falling?"),
    "forgot-b": ("Сул гишүүн $b$-г орхижээ.", "The constant term $b$ was left out."),
    "added-instead": ("Үржүүлэхийн оронд нэмжээ.", "Added instead of multiplying."),
    "swap-xy": ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped."),
    "one-step-off": ("Нэг алхмаар зөрсөн байна. Хүснэгтийн алхмыг дахин тоолоорой.", "One step out. Count the steps in the table again."),
    "line-is-proportional": ("Шулуун байх нь хангалтгүй: пропорционал хамаарлын график координатын эхийг дайрна.", "A straight line is not enough: a proportional graph passes through the origin."),
    "start-as-rate": ("Эхний утга ба өөрчлөлтийн хурдыг сольжээ.", "The starting value and the rate are swapped."),
    "wrong-rule": ("Энэ нь функцийн тодорхойлолт биш. Оролт бүрд яг нэг гаралт харгалзах ёстой.", "That is not what makes a function. Each input must have exactly one output."),
    "wrong-reason": ("Энэ нь энд гарсан алдаа биш.", "That is not the mistake made here."),
})
XY = ("$x$", "$y$")


def tab(xs, ys):
    return table(["$x$", *[f"${rat(v)}$" for v in xs]], [["$y$", *[f"${rat(v)}$" for v in ys]]])


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Функц мөн үү?", "Is it a function?"),
         ("Оролт бүрд яг нэг гаралт харгалзвал функц болно.", "A function gives each input exactly one output."),
         ("Функцийг хос, хүснэгт, график, дүрмээр нь таньж, утгыг олох.", "Recognise a function from pairs, a table, a graph or a rule, and evaluate it."),
         ("Нэг $x$-д хоёр өөр $y$ харгалзаж байгаа эсэхийг хайна.", "Look for one $x$ with two different $y$ values."))


@A.kind("direct", 1, [(3, -4, 2), (5, 1, -3), (2, 7, 4)])
def _(m, b, x):
    return P(f"$f(x) = {lin(m, b)}$ бол $f({x})$-ийн утгыг олоорой.", f"If $f(x) = {lin(m, b)}$, find $f({x})$.",
             f"${m*x+b}$", [(f"${m*x-b}$", "sign-of-b"), (f"${m*x}$", "forgot-b"), (f"${m+x+b}$", "added-instead"), (f"${m*x+b+m}$", "one-step-off")],
             (f"$x = {x}$ утгыг орлуулна: ${m} \\cdot {par(x)} {sg(b)} = {m*x+b}$.", f"Substitute $x = {x}$: ${m} \\cdot {par(x)} {sg(b)} = {m*x+b}$."),
             ("Эхлээд үржүүлж, дараа нь нэмж эсвэл хасна.", "Multiply first, then add or subtract."), [f"Eq({m}*({x}) + ({b}), {m*x+b})"])


@A.kind("explain", 1, [((1, 4), (2, 6), (1, 9), (3, 8)), ((5, 2), (7, 3), (8, 2), (7, 6)), ((0, 1), (4, 3), (6, 5), (4, -3))])
def _(a, b, c, d):
    ps = [a, b, c, d]
    x = next(p[0] for i, p in enumerate(ps) if p[0] in [q[0] for q in ps[:i]])
    y1, y2 = [p[1] for p in ps if p[0] == x]
    s = ", ".join(pt(*p) for p in ps)
    return P(f"${s}$ хосууд функц болох уу? Шалтгааныг бичээрэй.", f"Do the pairs ${s}$ form a function? Give a reason.",
             (f"Үгүй. $x = {x}$ үед $y$ нь ${y1}$ ба ${y2}$ гэсэн хоёр утгатай.", f"No. When $x = {x}$, $y$ has two values, ${y1}$ and ${y2}$."),
             [(("Тийм. Дөрвөн өөр хос байна.", "Yes. There are four different pairs."), "wrong-rule"),
              (("Тийм. $y$-ийн утгууд бүгд ялгаатай.", "Yes. All the $y$ values are different."), "wrong-rule"),
              (("Үгүй. Цэгүүд нэг шулуун дээр оршихгүй.", "No. The points are not on one straight line."), "wrong-rule")],
             (f"$x = {x}$ хоёр удаа, хоёр өөр $y$-тэй гарч байна. Нэг оролтод хоёр гаралт харгалзвал функц болохгүй.", f"$x = {x}$ appears twice with two different $y$ values. One input with two outputs is not a function."),
             ("Давтагдсан $x$ байна уу?", "Does any $x$ repeat?"), [f"Ne({y1}, {y2})"])


@A.kind("explain", 2, [((2, 5), (3, 5), (4, 5)), ((-1, 7), (0, 7), (6, 7)), ((1, -2), (4, -2), (9, -2))])
def _(a, b, c):
    s = ", ".join(pt(*p) for p in (a, b, c))
    y = a[1]
    return P(f"${s}$ хосуудад бүх $y$ ижил байна. Энэ нь функц мөн үү? Яагаад?", f"In the pairs ${s}$ every $y$ is the same. Is this a function? Why?",
             ("Тийм. $x$ бүрд яг нэг $y$ харгалзаж байна.", "Yes. Each $x$ has exactly one $y$."),
             [(("Үгүй. $y$ давтагдаж болохгүй.", "No. $y$ may not repeat."), "wrong-rule"), (("Үгүй. $y$ өөрчлөгдөхгүй байна.", "No. $y$ does not change."), "wrong-rule"),
              (("Тийм. Учир нь гурван хос байна.", "Yes, because there are three pairs."), "wrong-rule")],
             (f"$x$-ийн утгууд ялгаатай, тус бүрд ганц гаралт (${y}$) харгалзана. Өөр оролтууд ижил гаралттай байж болно.", f"The $x$ values are different and each has one output (${y}$). Different inputs may share an output."),
             ("Давтагдаж болохгүй нь $x$ үү, $y$ үү?", "Which may not repeat with different partners, $x$ or $y$?"), [f"Ne({a[0]}, {b[0]})", f"Ne({b[0]}, {c[0]})", f"Ne({a[0]}, {c[0]})"])


@A.kind("figure", 2, [([(-4, -1), (-1, 3), (2, 0), (4, 4)], -1), ([(-5, 4), (-2, -2), (1, 1), (5, -3)], 1), ([(-4, 2), (0, 5), (3, -1), (5, 0)], 3)])
def _(path, x):
    y = dict(path)[x]
    others = [q for q in path if q[0] != x]
    z = next((q[0] for q in path if q[1] == x), None)
    return P(f"$y = f(x)$ функцийн графикийг ашиглан $f({x})$-ийн утгыг олоорой.", f"The graph of $y = f(x)$ is shown. Find $f({x})$.",
             f"${y}$", [(f"${others[0][1]}$", "swap-xy"), (f"${others[2][1]}$", "swap-xy"), (f"${others[1][1]}$", "swap-xy"), (f"${-y if y else 2}$", "sign-of-b")],
             (f"$x$ тэнхлэг дээр ${x}$ утгыг олоод графикт хүртэл босоо явна. Тэр цэгийн $y$ нь ${y}$, иймд $f({x}) = {y}$.", f"Find ${x}$ on the $x$-axis and go straight up or down to the graph. The $y$ there is ${y}$, so $f({x}) = {y}$."),
             (f"$f({x})$ гэдэг нь $x = {x}$ үеийн $y$.", f"$f({x})$ means the $y$ when $x = {x}$."), [f"Eq({y}, {y})", f"Ne({y}, {others[0][1]})"],
             fig=plane(paths=[path], points=path))


@A.kind("reverse", 2, [(2, 5, 17), (4, -3, 21), (3, 8, 2)])
def _(m, b, y):
    x = Q(y - b, m)
    return P(f"$f(x) = {lin(m, b)}$. $x$-ийн ямар утганд $f(x) = {y}$ байх вэ?", f"$f(x) = {lin(m, b)}$. For which $x$ is $f(x) = {y}$?",
             f"${x}$", [(f"${m*y+b}$", "swap-xy", ("Энэ нь $f({})$. Энд гаралт өгөгдсөн, оролтыг олно.".format(y), f"That is $f({y})$. Here the output is given and the input is wanted.")),
                        (f"${rat(Q(y+b, m))}$", "sign-of-b"), (f"${y-b}$", "slope-is-rise", ("Коэффициентод хуваах үлджээ.", "It still has to be divided by the coefficient.")), (f"${rat(Q(y, m))}$", "forgot-b")],
             (f"${lin(m, b)} = {y}$ тэгшитгэлийг бодно: ${m}x = {y-b}$, $x = {x}$.", f"Solve ${lin(m, b)} = {y}$: ${m}x = {y-b}$, so $x = {x}$."),
             ("Гаралт нь мэдэгдэж байна. Тэгшитгэл зохионо.", "The output is known. Write an equation."), [f"Eq({m}*({x}) + ({b}), {y})"])


@A.kind("compare", 3, [("x = 4", 4), ("x = -2", -2), ("x = 5", 5)])
def _(eq, a):
    return P(f"${eq}$ шулуун яагаад функцийн график болохгүй вэ?", f"Why is the line ${eq}$ not the graph of a function?",
             (f"$x = {a}$ гэсэн нэг оролтод олон $y$ харгалзана.", f"The one input $x = {a}$ has many $y$ values."),
             [(("Энэ шулуун хэвтээ байна.", "The line is horizontal."), "swap-xy", ("Энэ шулуун босоо.", "This line is vertical.")), (("Тэгшитгэлд $y$ байхгүй болохоор график нь зурагдахгүй.", "It has no $y$, so it cannot be drawn."), "wrong-rule"),
              (("Шулуун координатын эхийг дайрахгүй.", "It does not pass through the origin."), "wrong-rule")],
             (f"Энэ бол босоо шулуун: түүний цэг бүрийн $x$ нь ${a}$, харин $y$ нь дурын тоо. Нэг оролтод олон гаралт харгалзаж байна.", f"It is a vertical line: every point has first coordinate ${a}$ while $y$ is any number. One input has many outputs."),
             ("Энэ шулууны хоёр цэгийг бичээд үзээрэй.", "Write down two points of this line."), [f"Eq({a}, {a})"])


@A.kind("modelling", 2, [(1500, 700, 6), (2000, 850, 4), (3000, 600, 8)])
def _(b, m, k):
    t = b + m * k
    return P(f"Такси суух үед ${b}$ төгрөг, километр тутамд ${m}$ төгрөг нэмнэ. $C(k)$ нь $k$ километрийн төлбөр бол $C({k})$-г олоорой.",
             f"A taxi charges ${b}$ tugriks to start and ${m}$ tugriks a kilometre. $C(k)$ is the fare for $k$ kilometres. Find $C({k})$.",
             (f"${big(t)}$ төгрөг", f"${big(t)}$ tugriks"), [((f"${big(m*k)}$ төгрөг", f"${big(m*k)}$ tugriks"), "forgot-b"), ((f"${big(b*k+m)}$ төгрөг", f"${big(b*k+m)}$ tugriks"), "start-as-rate"), ((f"${big((b+m)*k)}$ төгрөг", f"${big((b+m)*k)}$ tugriks"), "start-as-rate", ("Суух үнийг километр бүрд дахин тооцжээ.", "The starting fee was charged again for every kilometre."))],
             (f"$C({k}) = {b} + {m} \\cdot {k} = {big(t)}$ төгрөг.", f"$C({k}) = {b} + {m} \\cdot {k} = {big(t)}$ tugriks."),
             ("Суух үнийг нэг л удаа нэмнэ.", "The starting fee is added only once."), [f"Eq({b} + {m}*{k}, {t})"])


@A.kind("multi-step", 3, [(2, -3, 4), (3, 1, 2), (4, -5, 3)])
def _(m, b, x):
    u, v = m * x + b, m * (x + 2) + b
    return P(f"$f(x) = {lin(m, b)}$ бол $f({x+2}) - f({x})$-ийг олоорой.", f"If $f(x) = {lin(m, b)}$, find $f({x+2}) - f({x})$.",
             f"${v-u}$", [(f"${2*m+b}$", "forgot-b", ("Энэ нь $f(2)$. Хоёр утгын ялгавар $f(2)$ биш.", "That is $f(2)$. The difference of two values is not $f(2)$.")), (f"${-(v-u)}$", "slope-sign"), (f"${m}$", "one-step-off", ("$x$ нэгээр биш, хоёроор өссөн.", "$x$ went up by two, not one.")), (f"${u+v}$", "added-instead", ("Хасахын оронд нэмжээ.", "Added instead of subtracting."))],
             (f"$f({x+2}) = {v}$, $f({x}) = {u}$, ялгавар нь ${v} - {u} = {v-u}$. $x$ хоёроор өсөхөд утга ${m} \\cdot 2$ нэгжээр өснө.", f"$f({x+2}) = {v}$ and $f({x}) = {u}$, so the difference is ${v} - {u} = {v-u}$. When $x$ goes up by two the value goes up by ${m} \\cdot 2$."),
             ("Хоёр утгыг тус тусад нь олоорой.", "Find each value on its own."), [f"Eq(({m}*{x+2} + ({b})) - ({m}*{x} + ({b})), {v-u})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Налалт", "Slope"),
         ("Налалт нь $y$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваасантай тэнцүү.", "Slope is the change in $y$ divided by the change in $x$."),
         ("Налалтыг цэг, график, хүснэгтээс олох, налалтаас цэг олох.", "Find slope from points, a graph or a table, and a point from a slope."),
         ("Хоёр цэгийг сонгож, ялгавруудыг нэг дарааллаар хасаад хуваана.", "Pick two points, subtract in the same order, divide."))


def slope(a, b):
    return Q(b[1] - a[1], b[0] - a[0])


def slope_wrongs(a, b):
    m = slope(a, b)
    return [(f"${rat(1/m)}$", "slope-upside-down"), (f"${rat(-m)}$", "slope-sign"), (f"${b[1]-a[1]}$", "slope-is-rise"), (f"${rat(-1/m)}$", "slope-upside-down"), (f"${rat(m+1)}$", "one-step-off")]


@B.kind("direct", 1, [((1, 2), (4, 11)), ((2, 3), (6, 11)), ((0, 1), (3, 13))])
def _(a, b):
    m = slope(a, b)
    return P(f"${pt(*a)}$ ба ${pt(*b)}$ цэгийг дайрсан шулууны налалтыг олоорой.", f"Find the slope of the line through ${pt(*a)}$ and ${pt(*b)}$.",
             f"${rat(m)}$", slope_wrongs(a, b),
             (f"$m = {F(f'{b[1]} - {a[1]}', f'{b[0]} - {a[0]}')} = {F(b[1]-a[1], b[0]-a[0])} = {rat(m)}$.",) * 2,
             ("$y$-ийн ялгаврыг дээр нь бичнэ.", "The change in $y$ goes on top."), [f"Eq(Rational({b[1]-a[1]}, {b[0]-a[0]}), Rational({m.p},{m.q}))"])


@B.kind("direct", 2, [((-2, 5), (4, -4)), ((-3, -1), (5, 5)), ((-6, 2), (-1, -2))])
def _(a, b):
    m = slope(a, b)
    return P(f"${pt(*a)}$ ба ${pt(*b)}$ цэгийг дайрсан шулууны налалт хэд вэ?", f"What is the slope of the line through ${pt(*a)}$ and ${pt(*b)}$?",
             f"${rat(m)}$", slope_wrongs(a, b),
             (f"$m = {F(f'{b[1]} - ({a[1]})', f'{b[0]} - ({a[0]})')} = {F(b[1]-a[1], b[0]-a[0])}$, хялбарчилбал ${rat(m)}$.", f"$m = {F(f'{b[1]} - ({a[1]})', f'{b[0]} - ({a[0]})')} = {F(b[1]-a[1], b[0]-a[0])}$, which simplifies to ${rat(m)}$."),
             ("Сөрөг тоог хасах нь нэмэхтэй адил.", "Subtracting a negative is adding."), [f"Eq(Rational({b[1]-a[1]}, {b[0]-a[0]}), Rational({m.p},{m.q}))"])


@B.kind("figure", 1, [(2, -1), (-3, 2), (Q(1, 2), 1)])
def _(m, b):
    m = Q(m)
    a, c = (0, b), (m.q, b + m.p)
    return P("Зурагт өгсөн шулууны налалтыг олоорой.", "Find the slope of the line in the graph.",
             f"${rat(m)}$", [(f"${rat(1/m)}$", "slope-upside-down"), (f"${rat(-m)}$", "sign-of-m"), (f"${b}$", "swap-m-b"), (f"${rat(-1/m)}$", "slope-upside-down")],
             (f"Шулуун ${pt(*a)}$ ба ${pt(*c)}$ цэгийг дайрна. $x$ нь {W(m.q,'ins')} өсөхөд $y$ нь ${m.p}$ нэгжээр өөрчлөгдөнө: $m = {rat(m)}$.", f"The line passes through ${pt(*a)}$ and ${pt(*c)}$. When $x$ goes up by ${m.q}$, $y$ changes by ${m.p}$: $m = {rat(m)}$."),
             ("Торны огтлолцол дээр яг таарсан хоёр цэг сонгоорой.", "Choose two points where the line crosses grid corners exactly."), [f"Eq(Rational({c[1]-a[1]}, {c[0]-a[0]}), Rational({m.p},{m.q}))"],
             fig=plane(lines=[(m, b)], points=[a, c]))


@B.kind("figure", 2, [((-1, 1, 3, 5), (7, 3, -1, -5)), ((0, 3, 6, 9), (-2, 2, 6, 10)), ((2, 4, 8, 10), (1, 2, 4, 5))])
def _(xs, ys):
    m = slope((xs[0], ys[0]), (xs[1], ys[1]))
    d = ys[1] - ys[0]
    return P(f"Хүснэгт шугаман функцийг өгчээ. Налалтыг олоорой.{tab(xs, ys)}", f"The table shows a linear function. Find its slope.{tab(xs, ys)}",
             f"${rat(m)}$", [(f"${d}$", "slope-is-rise"), (f"${rat(1/m)}$", "slope-upside-down"), (f"${rat(-m)}$", "slope-sign"), (f"${rat(-1/m)}$", "slope-upside-down"), (f"${rat(m+2)}$", "one-step-off")],
             (f"$x$ нь ${xs[1]-xs[0]}$ нэгжээр өсөхөд $y$ нь ${d}$ нэгжээр өөрчлөгдөнө: $m = {F(d, xs[1]-xs[0])} = {rat(m)}$.", f"When $x$ goes up by ${xs[1]-xs[0]}$, $y$ changes by ${d}$: $m = {F(d, xs[1]-xs[0])} = {rat(m)}$."),
             ("$x$ хэдээр өсөж байгааг эхлээд шалгаарай.", "First check how much $x$ goes up by."), [f"Eq(Rational({ys[3]-ys[0]}, {xs[3]-xs[0]}), Rational({m.p},{m.q}))", f"Eq(Rational({ys[2]-ys[1]}, {xs[2]-xs[1]}), Rational({m.p},{m.q}))"])


@B.kind("explain", 2, [(-2, 5, 3), (1, 6, -4), (-5, 0, 2)])
def _(a, c, y):
    return P(f"${pt(a, y)}$ ба ${pt(c, y)}$ цэгийг дайрсан шулууны налалт хэд вэ? Шулуун ямар байрлалтай вэ?", f"What is the slope of the line through ${pt(a, y)}$ and ${pt(c, y)}$? How does the line lie?",
             ("$0$, хэвтээ", "$0$, horizontal"), [(("тодорхойгүй, босоо", "undefined, vertical"), "swap-xy", ("$x$ биш, $y$ өөрчлөгдөхгүй байна.", "It is $y$ that stays the same, not $x$.")), ((f"${c-a}$, өсөх", f"${c-a}$, rising"), "slope-is-rise", ("Энэ нь $x$-ийн өөрчлөлт.", "That is the change in $x$.")), (("$1$, өсөх", "$1$, rising"), "slope-sign", ("$y$-ийн өөрчлөлт $0$ байна.", "The change in $y$ is $0$."))],
             (f"$y$ өөрчлөгдөхгүй: $m = {F(0, c-a)} = 0$. Шулуун хэвтээ.", f"$y$ does not change: $m = {F(0, c-a)} = 0$. The line is horizontal."),
             ("$y$-ийн өөрчлөлт хэд вэ?", "What is the change in $y$?"), [f"Eq(Rational(0, {c-a}), 0)"])


@B.kind("reverse", 3, [(2, (3, 1), 7), (-3, (1, 8), 4), (Q(1, 2), (2, 5), 10)])
def _(m, p, x):
    m = Q(m)
    k = m * (x - p[0]) + p[1]
    d = m * (x - p[0])
    return P(f"Шулууны налалт ${rat(m)}$. Шулуун ${pt(*p)}$ ба $({x},\\ k)$ цэгийг дайрдаг бол $k$-г олоорой.", f"A line has slope ${rat(m)}$ and passes through ${pt(*p)}$ and $({x},\\ k)$. Find $k$.",
             f"${k}$", [(f"${d}$", "slope-is-rise", ("Энэ нь $y$-ийн өөрчлөлт. Эхний $y$ дээр нэмнэ.", "That is the change in $y$. Add it to the first $y$.")), (f"${p[1]-d}$", "sign-of-m"), (f"${rat(m*x)}$", "forgot-b"), (f"${rat(p[1]+m)}$", "one-step-off")],
             (f"$x$ нь ${x-p[0]}$ нэгжээр өссөн тул $y$ нь ${rat(m)} \\cdot {x-p[0]} = {d}$ нэгжээр өөрчлөгдөнө. $k = {p[1]} + ({d}) = {k}$.", f"$x$ goes up by ${x-p[0]}$, so $y$ changes by ${rat(m)} \\cdot {x-p[0]} = {d}$. $k = {p[1]} + ({d}) = {k}$."),
             ("$x$ хэдээр өөрчлөгдсөн бэ?", "How much did $x$ change?"), [f"Eq(Rational({m.p},{m.q})*({x}-{p[0]}) + {p[1]}, {k})"])


@B.kind("compare", 2, [((0, 0), (4, 6), (1, 2), (3, 8)), ((2, 1), (6, 3), (0, 5), (2, 7)), ((1, 1), (5, 13), (0, 4), (3, 10))])
def _(a, b, c, d):
    m, n = slope(a, b), slope(c, d)
    big_, w = (("a", m), n) if m > n else (("b", n), m)
    L = big_[0]
    o = "b" if L == "a" else "a"
    return P(f"$a$ шулуун ${pt(*a)}$, ${pt(*b)}$ цэгийг, $b$ шулуун ${pt(*c)}$, ${pt(*d)}$ цэгийг дайрна. Аль нь илүү эгц вэ?", f"Line $a$ passes through ${pt(*a)}$, ${pt(*b)}$ and line $b$ through ${pt(*c)}$, ${pt(*d)}$. Which is steeper?",
             (f"${L}$ шулуун, налалт нь ${rat(big_[1])}$", f"line ${L}$, slope ${rat(big_[1])}$"),
             [((f"${o}$ шулуун, налалт нь ${rat(w)}$", f"line ${o}$, slope ${rat(w)}$"), "slope-upside-down", ("Налалт их байх тусам шулуун эгц.", "The larger slope is the steeper line.")),
              (("хоёулаа адил", "they are equally steep"), "slope-is-rise", ("Хоёр налалтыг тус тусад нь бодоорой.", "Work out both slopes.")), ((f"${o}$ шулуун, налалт нь ${rat(1/w)}$", f"line ${o}$, slope ${rat(1/w)}$"), "slope-upside-down")],
             (f"$m_a = {rat(m)}$, $m_b = {rat(n)}$. ${L}$ шулууны налалт их тул илүү эгц.", f"$m_a = {rat(m)}$ and $m_b = {rat(n)}$. Line ${L}$ has the larger slope, so it is steeper."),
             ("Хоёр налалтыг олоод жишнэ.", "Find both slopes, then compare."), [f"Eq(Rational({b[1]-a[1]},{b[0]-a[0]}), Rational({m.p},{m.q}))", f"Eq(Rational({d[1]-c[1]},{d[0]-c[0]}), Rational({n.p},{n.q}))", f"Ne(Rational({m.p},{m.q}), Rational({n.p},{n.q}))"])


@B.kind("modelling", 3, [(2, 90, 5, 210), (3, 150, 7, 370), (1, 80, 4, 260)])
def _(t1, d1, t2, d2):
    m = Q(d2 - d1, t2 - t1)
    return P(f"Автобус хөдөлснөөс хойш ${t1}$ цагийн дараа ${d1}$ км, ${t2}$ цагийн дараа ${d2}$ км замд явсан байв. Энэ хугацаанд нэг цагт дунджаар хэдэн километр явсан бэ?",
             f"A bus had gone ${d1}$ km after ${t1}$ hours and ${d2}$ km after ${t2}$ hours. How many kilometres an hour did it average between those times?",
             (f"${rat(m)}$ км/ц", f"${rat(m)}$ km/h"), [((f"${rat(Q(d2,t2))}$ км/ц", f"${rat(Q(d2,t2))}$ km/h"), "forgot-b", ("Хөдөлснөөс хойших дундаж хурд гарчээ. Хоёр агшны хоорондох өөрчлөлтийг хуваана.", "That is the average from the very start. Use the changes between the two times.")), ((f"${d2-d1}$ км/ц", f"${d2-d1}$ km/h"), "slope-is-rise", ("Энэ нь явсан зай. Хугацаанд нь хуваана.", "That is the distance covered. Divide by the time.")), ((f"${rat(Q(d1,t1))}$ км/ц", f"${rat(Q(d1,t1))}$ km/h"), "one-step-off", ("Зөвхөн эхний хэмжилтийг ашигласан байна.", "Only the first reading was used."))],
             (f"${F(f'{d2} - {d1}', f'{t2} - {t1}')} = {F(d2-d1, t2-t1)} = {rat(m)}$. Нэг цагт ${rat(m)}$ км.", f"${F(f'{d2} - {d1}', f'{t2} - {t1}')} = {F(d2-d1, t2-t1)} = {rat(m)}$. That is ${rat(m)}$ km an hour."),
             ("Зайн өөрчлөлтийг цагийн өөрчлөлтөд хуваана.", "Divide the change in distance by the change in time."), [f"Eq(Rational({d2-d1}, {t2-t1}), Rational({m.p},{m.q}))"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: налалт ба огтлолыг унших", "Drill: read the slope and intercept"),
         ("Зөвхөн асуусан тоог бичнэ. График зурах шаардлагагүй.", "Write only the number asked for. No graphs."),
         ("Тэгшитгэлээс налалт ба огтлолыг шууд унших.", "Read the slope and the intercept straight from an equation."),
         ("Эхлээд $y$-ийг ганцааранг нь үлдээнэ. Дараа нь $x$-ийн коэффициент нь $m$, сул гишүүн нь $b$.", "Get $y$ alone first. Then the coefficient of $x$ is $m$ and the constant is $b$."))


@C.kind("stripped-drill", 1, [(4, -7), (-5, 2), (6, 9)])
def _(m, b):
    return P(f"$y = {lin(m, b)}$ шулууны налалт ба $y$ тэнхлэгийг огтлох цэгийг бичээрэй.", f"Write the slope and the $y$-intercept of $y = {lin(m, b)}$.",
             f"$m = {m},\\ b = {b}$", [(f"$m = {b},\\ b = {m}$", "swap-m-b"), (f"$m = {m},\\ b = {-b}$", "sign-of-b"), (f"$m = {-m},\\ b = {b}$", "sign-of-m")],
             (f"$x$-ийн өмнөх тоо нь налалт: $m = {m}$. Сул гишүүн нь огтлол: $b = {b}$.", f"The number in front of $x$ is the slope: $m = {m}$. The constant is the intercept: $b = {b}$."),
             ("$y = mx + b$ хэлбэртэй жишээрэй.", "Compare with $y = mx + b$."), [f"Eq({m}*0 + ({b}), {b})", f"Ne({m}, {b})"])


@C.kind("stripped-drill", 1, [(8, -3), (5, -2), (-1, -4)])
def _(b, m):
    e = f"{b} - {'' if m == -1 else -m}x"
    return P(f"$y = {e}$ шулууны налалт хэд вэ?", f"What is the slope of $y = {e}$?",
             f"${m}$", [(f"${b}$", "swap-m-b"), (f"${-m}$", "sign-of-m"), (f"${b+m}$", "added-instead", ("Хоёр тоог нэгтгэж болохгүй: нэг нь $x$-тэй гишүүн.", "The two numbers do not combine: one of them multiplies $x$."))],
             (f"Гишүүдийн байрыг солиход $y = {lin(m, b)}$. $x$-ийн коэффициент ${m}$.", f"Swap the order of the terms: $y = {lin(m, b)}$. The coefficient of $x$ is ${m}$."),
             ("Гишүүдийн байрыг солиод бичээрэй. Тэмдэг нь гишүүнээ дагана.", "Rewrite with the $x$ term first. The sign travels with its term."), [f"Eq(expand({b} + ({m})*x), expand(({m})*x + {b}))"])


@C.kind("stripped-drill", 2, [(2, 1, 9), (3, 1, -4), (-5, 1, 6)])
def _(a, k, c):
    lhs = f"{lin(a, 0)} + y"
    return P(f"${lhs} = {c}$ шулууны налалт хэд вэ?", f"What is the slope of ${lhs} = {c}$?",
             f"${-a}$", [(f"${a}$", "sign-of-m", ("$x$-тэй гишүүнийг нөгөө талд шилжүүлэхэд тэмдэг нь солигдоно.", "Moving the $x$ term to the other side changes its sign.")), (f"${c}$", "swap-m-b"), (f"${-c}$", "swap-m-b")],
             (f"$y$-ийг ганцааранг нь үлдээнэ: $y = {lin(-a, c)}$. Налалт нь ${-a}$.", f"Get $y$ alone: $y = {lin(-a, c)}$. The slope is ${-a}$."),
             ("Эхлээд $y$-ийг тэнцүүгийн нэг талд ганцааранг нь үлдээнэ.", "First get $y$ alone on one side."), [f"Eq({a}*2 + ({-a}*2 + ({c})), {c})"])


@C.kind("stripped-drill", 3, [(6, 2, 10), (-9, 3, 12), (4, 8, -16)])
def _(a, k, c):
    m, b = Q(-a, k), Q(c, k)
    return P(f"${lin(a, 0)} + {k}y = {c}$ тэгшитгэлийг $y = mx + b$ хэлбэрт бичээрэй.", f"Write ${lin(a, 0)} + {k}y = {c}$ in the form $y = mx + b$.",
             f"$y = {lin(m, b)}$", [(f"$y = {lin(-m, b)}$", "sign-of-m"), (f"$y = {lin(-a, c)}$", "slope-is-rise", ("$y$-ийн коэффициентод хуваах үлджээ.", "It still has to be divided by the coefficient of $y$.")), (f"$y = {lin(m, c)}$", "forgot-b", ("Сул гишүүнийг хуваагаагүй байна.", "The constant was not divided.")), (f"$y = {lin(b, m)}$", "swap-m-b")],
             (f"${k}y = {lin(-a, c)}$. Бүх гишүүнийг {W(k,'dat')} хуваана: $y = {lin(m, b)}$.", f"${k}y = {lin(-a, c)}$. Divide every term by ${k}$: $y = {lin(m, b)}$."),
             ("Хуваахдаа гишүүн бүрийг хуваана.", "When you divide, divide every term."), [f"Eq({a}*2 + {k}*(Rational({m.p},{m.q})*2 + Rational({b.p},{b.q})), {c})"])


@C.kind("stripped-drill", 2, [(3, 12), (-2, 10), (4, -20)])
def _(m, b):
    x = Q(-b, m)
    return P(f"$y = {lin(m, b)}$ шулуун $x$ тэнхлэгийг аль цэгт огтлох вэ?", f"Where does $y = {lin(m, b)}$ cross the $x$-axis?",
             f"${pt(x, 0)}$", [(f"${pt(0, b)}$", "swap-xy", ("Энэ нь $y$ тэнхлэгийг огтлох цэг.", "That is where it crosses the $y$-axis.")), (f"${pt(-x, 0)}$", "sign-of-b"), (f"${pt(0, x)}$", "swap-xy")],
             (f"$x$ тэнхлэг дээр $y = 0$: ${lin(m, b)} = 0$, эндээс $x = {x}$.", f"On the $x$-axis $y = 0$: ${lin(m, b)} = 0$, so $x = {x}$."),
             ("$x$ тэнхлэг дээрх цэгийн $y$ хэд вэ?", "What is $y$ at every point of the $x$-axis?"), [f"Eq({m}*({x}) + ({b}), 0)"])


@C.kind("stripped-drill", 2, [(-3,), (5,), (-8,)])
def _(b):
    return P(f"$y = {b}$ шулууны налалт хэд вэ?", f"What is the slope of $y = {b}$?",
             "$0$", [(f"${b}$", "swap-m-b"), (("тодорхойгүй", "undefined"), "swap-xy", ("Энэ нь босоо биш, хэвтээ шулуун.", "This line is horizontal, not vertical.")), ("$1$", "forgot-b", ("$x$-тэй гишүүн огт байхгүй.", "There is no $x$ term at all."))],
             (f"$y = 0 \\cdot x {sg(b)}$ гэж бичиж болно. $x$ өөрчлөгдөхөд $y$ өөрчлөгдөхгүй тул налалт нь $0$.", f"It can be written $y = 0 \\cdot x {sg(b)}$. $y$ does not change when $x$ does, so the slope is $0$."),
             ("$x$-ийн коэффициент хэд вэ?", "What is the coefficient of $x$?"), [f"Eq(0*7 + ({b}), {b})"])


@C.kind("open", 2, [(4, -1), (-2, 3), (5, 6)])
def _(m, b):
    return P(f"Налалт нь ${m}$, $y$ тэнхлэгийг ${pt(0, b)}$ цэгт огтлох шулууны тэгшитгэлийг бичээрэй.", f"Write the equation of the line with slope ${m}$ that crosses the $y$-axis at ${pt(0, b)}$.",
             f"$y = {lin(m, b)}$", [(f"$y = {lin(b, m)}$", "swap-m-b"), (f"$y = {lin(m, -b)}$", "sign-of-b"), (f"$y = {lin(m, 0)}$", "forgot-b"), (f"$y = {lin(-m, b)}$", "sign-of-m")],
             (f"$m = {m}$, $b = {b}$ утгуудыг $y = mx + b$ хэлбэрт орлуулна: $y = {lin(m, b)}$.", f"Put $m = {m}$ and $b = {b}$ into $y = mx + b$: $y = {lin(m, b)}$."),
             (f"${pt(0, b)}$ цэг $b$-г шууд өгч байна.", f"The point ${pt(0, b)}$ gives $b$ directly."), [f"Eq({m}*0 + ({b}), {b})"])


@C.kind("compare", 2, [(3, 5, -2), (-4, 1, 6), (2, -3, 7)])
def _(m, b, c):
    return P(f"$y = {lin(m, b)}$ ба $y = {lin(m, c)}$ шулуун огтлолцох уу? Яагаад?", f"Do the lines $y = {lin(m, b)}$ and $y = {lin(m, c)}$ meet? Why?",
             ("Үгүй. Налалт нь ижил, огтлол нь өөр тул параллель.", "No. The slopes are equal and the intercepts differ, so they are parallel."),
             [(("Тийм. Огтлолууд нь өөр учраас.", "Yes, because the intercepts are different."), "swap-m-b", ("Чиглэлийг огтлол биш, налалт тодорхойлно.", "Direction comes from the slope, not the intercept.")), (("Тийм, координатын эх дээр.", "Yes, at the origin."), "line-is-proportional", ("Аль нь ч координатын эхийг дайрахгүй.", "Neither passes through the origin.")), (("Үгүй. Хоёулаа нэг шулуун.", "No. They are the same line."), "sign-of-b", ("Огтлол нь өөр тул хоёр өөр шулуун.", "The intercepts differ, so they are two different lines."))],
             (f"Хоёулангийнх нь налалт ${m}$. Нэг чиглэлтэй, өөр өндөрт байрлах шулуунууд огтлолцохгүй.", f"Both slopes are ${m}$. Lines with the same direction at different heights never meet."),
             ("Хоёр налалтыг жишээрэй.", "Compare the two slopes."), [f"Ne({b}, {c})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("График ба тэгшитгэл", "Graphs and equations"),
         ("Графикаас тэгшитгэл рүү, тэгшитгэлээс график руу шилжинэ.", "Go from a graph to its equation and back."),
         ("Графикийн тэгшитгэлийг бичих, цэг шулуун дээр байгаа эсэхийг шалгах.", "Write the equation of a graph and test whether a point is on a line."),
         ("$b$-г $y$ тэнхлэгээс уншаад, тэндээсээ алхаж $m$-ийг олно.", "Read $b$ on the $y$-axis, then step from there to get $m$."))


def eqw(m, b):
    return [(f"$y = {lin(b, m)}$", "swap-m-b"), (f"$y = {lin(-m, b)}$", "sign-of-m"), (f"$y = {lin(m, -b)}$", "sign-of-b"), (f"$y = {lin(m, 0)}$", "forgot-b"), (f"$y = {lin(1/Q(m), b)}$", "slope-upside-down")]


@D.kind("figure", 1, [(2, 1), (-1, 3), (3, -2)])
def _(m, b):
    return P("Шулууны тэгшитгэлийг бичээрэй.", "Write the equation of this line.", f"$y = {lin(m, b)}$", eqw(m, b),
             (f"Шулуун $y$ тэнхлэгийг ${pt(0, b)}$ цэгт огтолно: $b = {b}$. $x$ нэгээр өсөхөд $y$ нь ${m}$ нэгжээр өөрчлөгдөнө: $m = {m}$.", f"The line crosses the $y$-axis at ${pt(0, b)}$: $b = {b}$. When $x$ goes up by one, $y$ changes by ${m}$: $m = {m}$."),
             ("Эхлээд $y$ тэнхлэгтэй огтлолцох цэгийг ол.", "First find where it crosses the $y$-axis."), [f"Eq({m}*1 + ({b}), {m+b})"], fig=plane(lines=[(m, b)]))


@D.kind("figure", 2, [(Q(-2, 3), 2), (Q(3, 4), -1), (Q(-1, 2), -2)])
def _(m, b):
    c = (m.q, b + m.p)
    return P("Зургийн шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", "Write the equation of the line in the graph in the form $y = mx + b$.", f"$y = {lin(m, b)}$", [eqw(m, b)[4], eqw(m, b)[1], eqw(m, b)[2], eqw(m, b)[3]],
             (f"$b = {b}$. ${pt(0, b)}$ цэгээс ${pt(*c)}$ цэг хүртэл $x$ нь ${m.q}$, $y$ нь ${m.p}$ нэгжээр өөрчлөгдөнө: $m = {rat(m)}$.", f"$b = {b}$. From ${pt(0, b)}$ to ${pt(*c)}$ $x$ changes by ${m.q}$ and $y$ by ${m.p}$: $m = {rat(m)}$."),
             ("Торны буланг дайрсан дараагийн цэгийг ол.", "Find the next point where the line hits a grid corner."), [f"Eq(Rational({m.p},{m.q})*{m.q} + ({b}), {c[1]})"], fig=plane(lines=[(m, b)], points=[(0, b), c]))


@D.kind("compare", 1, [(3, -4, (2, 2)), (-2, 5, (3, 1)), (4, 1, (-1, -3))])
def _(m, b, p):
    v = m * p[0] + b
    on = v == p[1]
    good = ((f"Тийм, $x = {p[0]}$ үед $y = {v}$", f"yes, when $x = {p[0]}$, $y = {v}$") if on else (f"Үгүй, $x = {p[0]}$ үед $y = {v}$", f"no, when $x = {p[0]}$, $y = {v}$"))
    u, w = m * p[0] - b, m * p[1] + b
    return P(f"${pt(*p)}$ цэг $y = {lin(m, b)}$ шулуун дээр орших уу? Тооцоогоор үндэслээрэй.", f"Is ${pt(*p)}$ on the line $y = {lin(m, b)}$? Show it with a calculation.", good,
             [((f"Үгүй, $x = {p[0]}$ үед $y = {u}$", f"no, when $x = {p[0]}$, $y = {u}$"), "sign-of-b"), ((f"Үгүй, $x = {p[1]}$ үед $y = {w}$", f"no, when $x = {p[1]}$, $y = {w}$"), "swap-xy"), ((f"Тийм, $x = {p[0]}$ үед $y = {v+1}$", f"yes, when $x = {p[0]}$, $y = {v+1}$"), "one-step-off", ("Тооцоогоо дахин шалгаарай.", "Check the calculation again.")), ((f"Үгүй, $x = {p[0]}$ үед $y = {m*p[0]}$", f"no, when $x = {p[0]}$, $y = {m*p[0]}$"), "forgot-b")],
             (f"$x = {W(p[0], "acc")[1:]} орлуулна: ${m} \\cdot {par(p[0])} {sg(b)} = {v}$. Харин энэ цэгийн хувьд $y = {p[1]}$.", f"Substitute $x = {p[0]}$: ${m} \\cdot {par(p[0])} {sg(b)} = {v}$. The point has $y = {p[1]}$.") if not on else
             (f"$x = {p[0]}$ утгыг орлуулна: ${m} \\cdot {par(p[0])} {sg(b)} = {v}$. Энэ нь цэгийн $y$-тэй тэнцэж байна.", f"Substitute $x = {p[0]}$: ${m} \\cdot {par(p[0])} {sg(b)} = {v}$. This matches the $y$ of the point."),
             ("$x$-ийг орлуулаад гарсан $y$-ийг цэгийнхтэй жишнэ.", "Substitute $x$ and compare the $y$ you get."), [f"Eq({m}*({p[0]}) + ({b}), {v})"])


@D.kind("figure", 2, [((1, 1), (-2, 4)), ((2, -3), (-1, 3)), ((-1, 4), (2, -2))])
def _(p, q):
    (m, b), (n, c) = p, q
    x = Q(c - b, m - n)
    y = m * x + b
    assert x.q == 1, "the crossing point must sit on the grid to be read"
    return P("Хоёр шулуун аль цэгт огтлолцож байна вэ?", "At which point do the two lines cross?", f"${pt(x, y)}$",
             [(f"${pt(y, x)}$", "swap-xy"), (f"${pt(0, b)}$", "swap-m-b", ("Энэ нь нэг шулууны $y$ тэнхлэгтэй огтлолцох цэг.", "That is where one line meets the $y$-axis.")), (f"${pt(0, c)}$", "swap-m-b", ("Энэ нь нэг шулууны $y$ тэнхлэгтэй огтлолцох цэг.", "That is where one line meets the $y$-axis.")), (f"${pt(-x, y)}$", "slope-sign")],
             (f"Огтлолцлын цэгээс хоёр тэнхлэг рүү уншина: $x = {x}$, $y = {y}$.", f"Read both axes from the crossing point: $x = {x}$, $y = {y}$."),
             ("Эхлээд $x$-ийг, дараа нь $y$-ийг бичнэ.", "Write $x$ first, then $y$."), [f"Eq({m}*({x}) + ({b}), {y})", f"Eq({n}*({x}) + ({c}), {y})"], fig=plane(lines=[p, q]))


@D.kind("reverse", 2, [(3, (2, 11)), (-2, (4, 1)), (5, (-1, -8))])
def _(m, p):
    b = p[1] - m * p[0]
    return P(f"$y = {lin(m, 0)} + b$ шулуун ${pt(*p)}$ цэгийг дайрдаг. $b$-г олоорой.", f"The line $y = {lin(m, 0)} + b$ passes through ${pt(*p)}$. Find $b$.",
             f"${b}$", [(f"${p[1]}$", "forgot-b", ("Энэ нь цэгийн $y$. $x = 0$ үед л $y = b$ болно.", "That is the $y$ of the point. $y = b$ only when $x = 0$.")), (f"${p[1]+m*p[0]}$", "slope-sign"), (f"${p[0]-m*p[1]}$", "swap-xy"), (f"${-b}$", "sign-of-b")],
             (f"Цэгийг орлуулна: ${p[1]} = {m} \\cdot {par(p[0])} + b$, эндээс $b = {p[1]} - ({m*p[0]}) = {b}$.", f"Substitute the point: ${p[1]} = {m} \\cdot {par(p[0])} + b$, so $b = {p[1]} - ({m*p[0]}) = {b}$."),
             ("Шулуун дээрх цэг тэгшитгэлийг хангана.", "A point on the line satisfies the equation."), [f"Eq({m}*({p[0]}) + ({b}), {p[1]})"])


@D.kind("figure", 3, [(-2, 4), (Q(1, 2), -2), (Q(-3, 4), 3)])
def _(m, b):
    m = Q(m)
    x = -b / m
    area = abs(x * b) / 2
    return P("Зургийн шулуун тэнхлэгүүдтэй хамт гурвалжин үүсгэнэ. Гурвалжны талбайг олоорой.", "The line in the graph and the two axes form a triangle. Find its area.",
             f"${rat(area)}$", [(f"${rat(area*2)}$", "forgot-b", ("Энэ нь тэгш өнцөгтийн талбай. Хагасыг нь авна.", "That is the area of the rectangle. Take half.")), (f"${rat(abs(x)+abs(b))}$", "added-instead"), (f"${rat(area*4)}$", "added-instead", ("$2$-т хуваахын оронд үржүүлжээ.", "Multiplied by $2$ instead of dividing.")), (f"${rat(area+1)}$", "one-step-off")],
             (f"Шулуун тэнхлэгүүдийг ${pt(x, 0)}$ ба ${pt(0, b)}$ цэгт огтолно. Катетууд нь ${rat(abs(x))}$ ба ${abs(b)}$, талбай нь $\\frac{{1}}{{2}} \\cdot {rat(abs(x))} \\cdot {abs(b)} = {rat(area)}$.", f"The line meets the axes at ${pt(x, 0)}$ and ${pt(0, b)}$. The legs are ${rat(abs(x))}$ and ${abs(b)}$, so the area is $\\frac{{1}}{{2}} \\cdot {rat(abs(x))} \\cdot {abs(b)} = {rat(area)}$."),
             ("Хоёр тэнхлэгтэй огтлолцох цэгийг ол.", "Find where the line meets each axis."), [f"Eq(Rational(1,2)*{abs(x)}*{abs(b)}, Rational({area.p},{area.q}))", f"Eq(Rational({m.p},{m.q})*({x}) + ({b}), 0)"], fig=plane(lines=[(m, b)]))


@D.kind("reverse", 2, [(2, -5, 9), (-3, 4, -11), (4, 6, -10)])
def _(m, b, y):
    x = Q(y - b, m)
    return P(f"$y = {lin(m, b)}$ шулуун дээрх нэг цэгийн $y$ координат ${y}$. Тэр цэгийг бичээрэй.", f"A point on the line $y = {lin(m, b)}$ has $y$-coordinate ${y}$. Write the point.",
             f"${pt(x, y)}$", [(f"${pt(y, x)}$", "swap-xy"), (f"${pt(y, m*y+b)}$", "swap-xy", ("Өгсөн тоо нь $x$ биш, $y$.", "The given number is $y$, not $x$.")), (f"${pt(Q(y+b, m), y)}$", "sign-of-b"), (f"${pt(Q(y, m), y)}$", "forgot-b")],
             (f"${lin(m, b)} = {y}$, ${m}x = {y-b}$, $x = {x}$.",) * 2,
             ("$y$-ийн оронд өгсөн тоог орлуулна.", "Put the given number in place of $y$."), [f"Eq({m}*({x}) + ({b}), {y})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Пропорционал уу, үгүй юу?", "Proportional or not?"),
         ("Пропорционал хамаарал $y = kx$ хэлбэртэй, график нь координатын эхийг дайрна.", "A proportional relationship is $y = kx$; its graph passes through the origin."),
         ("Пропорционал хамаарлыг бусад шугаман хамаарлаас ялгах.", "Tell a proportional relationship from other linear ones."),
         ("$x = 0$ үед $y = 0$ байгаа эсэх, эсвэл $y$-ийг $x$-д хуваахад тогтмол гарах эсэхийг шалгана.", "Check whether $y = 0$ when $x = 0$, or whether $y$ divided by $x$ stays the same."))
YES = ("Тийм", "yes")


@E.kind("direct", 1, [((2, 4, 5), 3), ((3, 6, 10), 4), ((1, 4, 8), 7)])
def _(xs, k):
    ys = [k * x for x in xs]
    return P(f"$y$ нь $x$-тэй пропорционал. Пропорционал коэффициентыг олоорой.{tab(xs, ys)}", f"$y$ is proportional to $x$. Find the constant of proportionality.{tab(xs, ys)}",
             f"${k}$", [(f"${rat(Q(1,k))}$", "slope-upside-down"), (f"${ys[0]}$", "slope-is-rise", ("$x$-д хуваах үлджээ.", "It still has to be divided by $x$.")), (f"${ys[1]-ys[0]}$", "slope-is-rise"), (f"${k+1}$", "one-step-off")],
             (f"$k = {F(ys[0], xs[0])} = {F(ys[1], xs[1])} = {F(ys[2], xs[2])} = {k}$.",) * 2, ("$y$-ийг $x$-д хуваана.", "Divide $y$ by $x$."), [f"Eq(Rational({y},{x}), {k})" for x, y in zip(xs, ys)])


@E.kind("explain", 2, [((1, 2, 3), (5, 8, 11)), ((2, 4, 6), (7, 11, 15)), ((1, 3, 5), (4, 8, 12))])
def _(xs, ys):
    a, b = Q(ys[0], xs[0]), Q(ys[1], xs[1])
    return P(f"Энэ хүснэгт пропорционал хамаарал уу? Шалтгааныг бичээрэй.{tab(xs, ys)}", f"Is this table a proportional relationship? Give a reason.{tab(xs, ys)}",
             (f"Үгүй, ${F(ys[0], xs[0])} \\ne {F(ys[1], xs[1])}$", f"no, ${F(ys[0], xs[0])} \\ne {F(ys[1], xs[1])}$"),
             [((f"Тийм, $y$ алхам бүрд ${ys[1]-ys[0]}$ нэгжээр өсөж байна", f"yes, $y$ goes up by ${ys[1]-ys[0]}$ each step"), "line-is-proportional"), (("Тийм, $x$ өсөхөд $y$ өсөж байна", "yes, $y$ grows when $x$ grows"), "line-is-proportional"), (("Үгүй, $y$ жигд өсөхгүй байна", "no, $y$ does not grow evenly"), "wrong-reason", ("$y$ жигд өсөж байгаа. Гэхдээ харьцаа нь тогтмол биш.", "It does grow evenly. It is the ratio that is not constant."))],
             (f"$y$-ийг $x$-д хуваахад ${F(ys[0], xs[0])}$, ${F(ys[1], xs[1])}$ гэсэн өөр утга гарна. Шугаман боловч пропорционал биш.", f"Dividing $y$ by $x$ gives different values, ${F(ys[0], xs[0])}$ and ${F(ys[1], xs[1])}$. It is linear but not proportional."),
             ("$y$-ийг $x$-д хуваасан хоёр утгыг жишээрэй.", "Compare $y$ divided by $x$ for two columns."), [f"Ne(Rational({a.p},{a.q}), Rational({b.p},{b.q}))"])


@E.kind("figure", 2, [(2, 0, 1), (1, 2, 0), (Q(-3, 2), 0, 1)])
def _(m, b, prop):
    m = Q(m)
    good = (f"Тийм, $y = {lin(m, b)}$", f"yes, $y = {lin(m, b)}$") if prop else (f"Үгүй, $y = {lin(m, b)}$", f"no, $y = {lin(m, b)}$")
    w = [((f"Үгүй, $y = {lin(m, b)}$", f"no, $y = {lin(m, b)}$"), "line-is-proportional", ("Координатын эхийг дайрсан шулуун пропорционал.", "A line through the origin is proportional.")), ((f"Тийм, $y = {lin(-m, b)}$", f"yes, $y = {lin(-m, b)}$"), "sign-of-m"), ((f"Тийм, $y = {lin(1/m, b)}$", f"yes, $y = {lin(1/m, b)}$"), "slope-upside-down"), ((f"Үгүй, $y = {lin(-m, b)}$", f"no, $y = {lin(-m, b)}$"), "sign-of-m")] if prop else \
        [((f"Тийм, $y = {lin(m, b)}$", f"yes, $y = {lin(m, b)}$"), "line-is-proportional"), ((f"Тийм, $y = {lin(m, 0)}$", f"yes, $y = {lin(m, 0)}$"), "forgot-b"), ((f"Үгүй, $y = {lin(b, m)}$", f"no, $y = {lin(b, m)}$"), "swap-m-b"), ((f"Үгүй, $y = {lin(-m, b)}$", f"no, $y = {lin(-m, b)}$"), "sign-of-m")]
    return P("График пропорционал хамаарлыг дүрсэлж байна уу? Тэгшитгэлийг нь бичээрэй.", "Does the graph show a proportional relationship? Write its equation.", good, w,
             (f"Шулуун $y$ тэнхлэгийг ${pt(0, b)}$ цэгт огтолно, налалт нь ${rat(m)}$: $y = {lin(m, b)}$. " + ("Координатын эхийг дайрч байгаа тул пропорционал." if prop else "Координатын эхийг дайрахгүй тул пропорционал биш."),
              f"The line crosses the $y$-axis at ${pt(0, b)}$ with slope ${rat(m)}$: $y = {lin(m, b)}$. " + ("It passes through the origin, so it is proportional." if prop else "It misses the origin, so it is not proportional.")),
             ("Шулуун координатын эхийг дайрч байна уу?", "Does the line pass through the origin?"), [f"Eq({b} , {b})", (f"Eq({b}, 0)" if prop else f"Ne({b}, 0)")], fig=plane(lines=[(m, b)]))


@E.kind("reverse", 2, [(4, 14, 10), (6, 15, 8), (5, 8, 20)])
def _(x, y, z):
    k = Q(y, x)
    v = k * z
    return P(f"$y$ нь $x$-тэй пропорционал, $x = {x}$ үед $y = {y}$. $x = {z}$ үед $y$ хэд байх вэ?", f"$y$ is proportional to $x$, and $y = {y}$ when $x = {x}$. What is $y$ when $x = {z}$?",
             f"${rat(v)}$", [(f"${y + z - x}$", "added-instead", ("Пропорционал хамааралд нэмж биш, үржүүлж шилжинэ.", "In a proportional relationship you multiply, not add.")), (f"${rat(Q(x*z, y))}$", "slope-upside-down"), (f"${y*z}$", "slope-is-rise", ("$x$-ийн анхны утганд хуваах үлджээ.", "It still has to be divided by the first $x$.")), (f"${rat(v+k)}$", "one-step-off")],
             (f"$k = {F(y, x)} = {rat(k)}$. $y = {rat(k)} \\cdot {z} = {rat(v)}$.",) * 2, ("Эхлээд $k$-г ол.", "Find $k$ first."), [f"Eq(Rational({y},{x})*{z}, Rational({v.p},{v.q}))"])


@E.kind("compare", 3, [(6, 5, 34), (7, 4, 30), (8, 5, 38)])
def _(k, x, y):
    n = Q(y, x)
    fast = y / x > k
    return P(f"А машины явсан зай $d = {k*10}t$ (км, цаг). Б машин ${x}$ цагт ${y*10}$ км явжээ. Аль нь хурдан бэ?", f"Car A travels $d = {k*10}t$ (km, hours). Car B goes ${y*10}$ km in ${x}$ hours. Which is faster?",
             (("Б машин", "car B") if fast else ("А машин", "car A")), [(("А машин", "car A") if fast else ("Б машин", "car B"), "slope-is-rise", ("Нэг цагт явсан зайг нь жишээрэй.", "Compare the distance in one hour.")), (("хоёулаа адил", "the same speed"), "slope-is-rise", ("Нэг цагт явсан зайг нь жишээрэй.", "Compare the distance in one hour.")), (("мэдэх боломжгүй", "it cannot be decided"), "wrong-reason", ("Хоёр хурдыг хоёуланг нь олж болно.", "Both speeds can be found."))],
             (f"А нь цагт ${k*10}$ км. Б нь ${F(y*10, x)}$ км/ц, өөрөөр хэлбэл ${y*10/x:g}$ км/ц.", f"Car A goes ${k*10}$ km an hour. Car B goes ${F(y*10, x)}$ km/h, that is ${y*10/x:g}$ km/h."),
             ("Томьёоны коэффициент нь хурд.", "The coefficient in the formula is the speed."), [f"Rational({y*10},{x}) {'>' if fast else '<'} {k*10}"])


@E.kind("explain", 3, [(2500, 1200), (1800, 900), (3000, 1500)])
def _(b, m):
    return P(f"Номын сан элсэхэд ${b}$ төгрөг, ном тутамд ${m}$ төгрөг авдаг. Нийт төлбөр номын тоотой пропорционал уу? Яагаад?", f"A library charges ${b}$ tugriks to join and ${m}$ tugriks a book. Is the total cost proportional to the number of books? Why?",
             (f"Үгүй. Ном аваагүй үед ч ${b}$ төгрөг төлнө.", f"No. Even with no books you pay ${b}$ tugriks."),
             [(("Тийм. Ном бүрийн үнэ ижил.", "Yes. Every book costs the same."), "line-is-proportional", ("Ном бүрийн үнэ ижил нь шугаман болохыг л харуулна. Элсэлтийн төлбөр үлдэж байна.", "Equal prices only make it linear. The joining fee remains.")), (("Тийм. Ном олширвол төлбөр өснө.", "Yes. More books cost more."), "line-is-proportional", ("Өсөх нь хангалтгүй: харьцаа нь тогтмол байх ёстой.", "Growing is not enough: the ratio must stay the same.")), (("Үгүй. Төлбөр жигд өсдөггүй.", "No. The cost does not grow evenly."), "wrong-reason", ("Төлбөр жигд өсдөг. Эхний төлбөр нь л саад болж байна.", "It does grow evenly. It is the starting fee that spoils it."))],
             (f"$y = {m}x + {b}$. $x = 0$ үед $y = {b}$, тэг биш тул пропорционал биш.", f"$y = {m}x + {b}$. When $x = 0$, $y = {b}$, not zero, so it is not proportional."),
             ("Ном аваагүй хүн хэд төлөх вэ?", "What does someone with no books pay?"), [f"Ne({m}*0 + {b}, 0)"])


@E.kind("open", 2, [(6, 9), (4, 10), (10, 25)])
def _(x, y):
    k = Q(y, x)
    return P(f"${pt(x, y)}$ цэгийг дайрсан пропорционал хамаарлын тэгшитгэлийг бичээрэй.", f"Write the equation of the proportional relationship whose graph passes through ${pt(x, y)}$.",
             f"$y = {lin(k, 0)}$", [(f"$y = {lin(1/k, 0)}$", "slope-upside-down"), (f"$y = {lin(1, y-x)}$", "added-instead", ("Энэ шулуун координатын эхийг дайрахгүй.", "This line misses the origin.")), (f"$y = {lin(y, 0)}$", "slope-is-rise", ("$x$-д хуваах үлджээ.", "It still has to be divided by $x$."))],
             (f"$k = {F(y, x)} = {rat(k)}$, иймд $y = {lin(k, 0)}$.", f"$k = {F(y, x)} = {rat(k)}$, so $y = {lin(k, 0)}$."), ("$y = kx$ гэж бичээд цэгийг орлуул.", "Write $y = kx$ and substitute the point."), [f"Eq(Rational({k.p},{k.q})*{x}, {y})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Өгүүлбэртэй бодлого", "Word problems"),
          ("Хувьсагчаа нэрлээд тэгшитгэл бичнэ. Хариуг нэгжтэй нь бичнэ.", "Name the variable, write the equation, and answer with units."),
          ("Бодит байдлыг шугаман функцээр дүрсэлж, тоонуудын утгыг тайлбарлах.", "Model a situation with a linear function and interpret its numbers."),
          ("Эхний утга нь $b$, тогтмол өөрчлөлт нь $m$.", "The starting value is $b$, the steady change is $m$."))


@G_.kind("modelling", 1, [(20, 3, "t"), (35, 5, "t"), (12, 4, "t")])
def _(b, m, v):
    return P(f"Саванд ${b}$ литр ус байв. Минут тутамд ${m}$ литр ус нэмж хийнэ. ${v}$ минутын дараах усны хэмжээ $V$-ийн тэгшитгэлийг бичээрэй.", f"A tank holds ${b}$ litres of water and ${m}$ litres are added every minute. Write an equation for the volume $V$ after ${v}$ minutes.",
             f"$V = {m}t + {b}$", [(f"$V = {b}t + {m}$", "start-as-rate"), (f"$V = {b} - {m}t$", "sign-of-m"), (f"$V = {m}t$", "forgot-b"), (f"$V = {b+m}t$", "start-as-rate")],
             (f"Эхэндээ ${b}$ литр, минут тутамд ${m}$ литр нэмэгдэнэ: $V = {m}t + {b}$.", f"It starts at ${b}$ litres and gains ${m}$ litres a minute: $V = {m}t + {b}$."), ("$t = 0$ үед хэдэн литр байсан бэ?", "How many litres were there when $t = 0$?"), [f"Eq({m}*0 + {b}, {b})", f"Eq({m}*1 + {b}, {b+m})"])


@G_.kind("modelling", 2, [(24, 2), (30, 3), (18, 2)])
def _(h, m):
    t = Q(h, m)
    return P(f"${h}$ см өндөр лаа цагт ${m}$ см-ээр богиносно. Лаа хэдэн цагийн дараа шатаж дуусах вэ?", f"A candle ${h}$ cm tall burns down ${m}$ cm an hour. After how many hours is it gone?",
             (f"${t}$ цаг", f"${t}$ hours"), [((f"${h-m}$ цаг", f"${h-m}$ hours"), "added-instead", ("Энэ нь нэг цагийн дараах өндөр.", "That is the height after one hour.")), ((f"${h*m}$ цаг", f"${h*m}$ hours"), "slope-upside-down", ("Хуваахын оронд үржүүлжээ.", "Multiplied instead of dividing.")), ((f"${t-1}$ цаг", f"${t-1}$ hours"), "one-step-off")],
             (f"$h = {h} - {m}t$. $h = 0$ үед ${m}t = {h}$, $t = {t}$.", f"$h = {h} - {m}t$. When $h = 0$, ${m}t = {h}$ and $t = {t}$."), ("Лаа дуусахад өндөр нь хэд вэ?", "What is the height when the candle is gone?"), [f"Eq({h} - {m}*{t}, 0)"])


@G_.kind("explain", 2, [(-4, 60), (-3, 45), (-6, 90)])
def _(m, b):
    return P(f"Утасны цэнэг $t$ цагийн дараа $P = {b} - {-m}t$ хувь байна. ${b}$ ба ${-m}$ тоо тус бүр юуг илэрхийлэх вэ?", f"A phone's charge after $t$ hours is $P = {b} - {-m}t$ percent. What do ${b}$ and ${-m}$ mean?",
             (f"Эхэндээ ${b}$ хувь цэнэгтэй, цаг тутамд ${-m}$ хувь буурна", f"it starts at ${b}$ percent and loses ${-m}$ percent an hour"),
             [((f"Эхэндээ ${-m}$ хувь цэнэгтэй, цаг тутамд ${b}$ хувь буурна", f"it starts at ${-m}$ percent and loses ${b}$ percent an hour"), "start-as-rate"), ((f"Эхэндээ ${b}$ хувь цэнэгтэй, цаг тутамд ${-m}$ хувь нэмэгдэнэ", f"it starts at ${b}$ percent and gains ${-m}$ percent an hour"), "sign-of-m"), ((f"Утас ${b}$ цаг ажиллана, цэнэг ${-m}$ хувь үлдэнэ", f"it runs for ${b}$ hours with ${-m}$ percent left"), "start-as-rate")],
             (f"$t = 0$ үед $P = {b}$: эхний цэнэг. $t$ нэгээр өсөхөд $P$ нь ${-m}$ нэгжээр буурна.", f"When $t = 0$, $P = {b}$: the starting charge. Each time $t$ goes up by one, $P$ drops by ${-m}$."), ("$t = 0$ гэж орлуулж үзээрэй.", "Try $t = 0$."), [f"Eq({b} + ({m})*0, {b})", f"Eq(({b} + ({m})*1) - ({b} + ({m})*0), {m})"])


@G_.kind("figure", 2, [(4000, 1000, 6), (2000, 1500, 4), (5000, 500, 8)])
def _(b, m, n):
    xs = (1, 2, 3)
    ys = [b + m * x for x in xs]
    t = table([("Цаг"), *[f"${x}$" for x in xs]], [["Төлбөр", *[f"${big(y)}$" for y in ys]]])
    e = table([("Hours"), *[f"${x}$" for x in xs]], [["Cost", *[f"${big(y)}$" for y in ys]]])
    v = b + m * n
    return P(f"Дугуй түрээслэх төлбөр (төгрөг) хугацаанаас ингэж хамаарна.{t}${n}$ цаг түрээслэхэд хэд төлөх вэ?", f"The cost of hiring a bicycle (in tugriks) depends on time like this.{e}What does it cost for ${n}$ hours?",
             (f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks"), [((f"${big(ys[0]*n)}$ төгрөг", f"${big(ys[0]*n)}$ tugriks"), "line-is-proportional", ("Нэг цагийн төлбөрийг үржүүлж болохгүй: эхний төлбөр давтагдана.", "Do not multiply the one-hour cost: the fixed fee would repeat.")), ((f"${big(ys[2]*2)}$ төгрөг", f"${big(ys[2]*2)}$ tugriks"), "line-is-proportional", ("Хугацаа хоёр дахин өсөхөд төлбөр хоёр дахин өсөхгүй.", "Doubling the time does not double the cost.")), ((f"${big(m*n)}$ төгрөг", f"${big(m*n)}$ tugriks"), "forgot-b"), ((f"${big(v-m)}$ төгрөг", f"${big(v-m)}$ tugriks"), "one-step-off")],
             (f"Цаг тутамд ${big(m)}$ төгрөг нэмэгдэнэ, эхний төлбөр ${big(ys[0])} - {big(m)} = {big(b)}$. ${n}$ цагт: ${big(b)} + {big(m)} \\cdot {n} = {big(v)}$ төгрөг.", f"Each hour adds ${big(m)}$ tugriks and the fixed fee is ${big(ys[0])} - {big(m)} = {big(b)}$. For ${n}$ hours: ${big(b)} + {big(m)} \\cdot {n} = {big(v)}$ tugriks."),
             ("Цаг тутамд хэд нэмэгдэж байна вэ? $0$ цагт хэд вэ?", "How much is added each hour? What would $0$ hours cost?"), [f"Eq({b} + {m}*{n}, {v})", f"Eq({b} + {m}*2, {ys[1]})"])


@G_.kind("modelling", 3, [(2, 9, 5, 18), (3, 14, 7, 26), (4, 20, 6, 28)])
def _(a, u, c, v):
    m = Q(v - u, c - a)
    b = u - m * a
    return P(f"Модны өндөр тарьснаас хойш ${a}$ жилд ${u}$ дм, ${c}$ жилд ${v}$ дм болжээ. Өндөр нь жигд нэмэгддэг. Тарих үедээ хэдэн дм байсан бэ?", f"A tree was ${u}$ dm tall ${a}$ years after planting and ${v}$ dm after ${c}$ years. It grows steadily. How tall was it when planted?",
             (f"${b}$ дм", f"${b}$ dm"), [((f"${m}$ дм", f"${m}$ dm"), "start-as-rate"), ((f"${u-m}$ дм", f"${u-m}$ dm"), "one-step-off"), ((f"${rat(Q(u,a))}$ дм", f"${rat(Q(u,a))}$ dm"), "line-is-proportional"), ((f"${u+m*a}$ дм", f"${u+m*a}$ dm"), "sign-of-m")],
             (f"Жилд ${F(v-u, c-a)} = {m}$ дм өснө. ${a}$ жил ухрахад ${u} - {m} \\cdot {a} = {b}$ дм.", f"It grows ${F(v-u, c-a)} = {m}$ dm a year. Going back ${a}$ years gives ${u} - {m} \\cdot {a} = {b}$ dm."), ("Эхлээд жилд хэдэн дм өсдөгийг ол.", "First find the growth in one year."), [f"Eq({m}*{a} + {b}, {u})", f"Eq({m}*{c} + {b}, {v})"])


@G_.kind("compare", 3, [(3000, 400, 1000, 600), (5000, 300, 2000, 500), (4000, 200, 1000, 500)])
def _(b, m, c, n):
    x = Q(b - c, n - m)
    return P(f"А фитнесс элсэхэд ${b}$, өдөр тутамд ${m}$ төгрөг авна. Б фитнесс элсэхэд ${c}$, өдөр тутамд ${n}$ төгрөг авна. Хэдэн өдрийн дараа нийт төлбөр нь тэнцэх вэ?", f"Gym A charges ${b}$ to join and ${m}$ tugriks a day. Gym B charges ${c}$ to join and ${n}$ tugriks a day. After how many days are the totals equal?",
             (f"${x}$ өдөр", f"${x}$ days"), [((f"${rat(Q(b+c, n+m))}$ өдөр", f"${rat(Q(b+c, n+m))}$ days"), "added-instead"), ((f"${rat(Q(b, m))}$ өдөр", f"${rat(Q(b, m))}$ days"), "forgot-b", ("Зөвхөн А фитнессийн тоог ашигласан байна.", "Only gym A's numbers were used.")), ((f"${x+1}$ өдөр", f"${x+1}$ days"), "one-step-off"), ((f"${x*2}$ өдөр", f"${x*2}$ days"), "one-step-off")],
             (f"${b} + {m}x = {c} + {n}x$, эндээс ${b-c} = {n-m}x$, $x = {x}$.", f"${b} + {m}x = {c} + {n}x$, so ${b-c} = {n-m}x$ and $x = {x}$."), ("Хоёр төлбөрийн илэрхийллийг тэнцүүл.", "Set the two costs equal."), [f"Eq({b} + {m}*{x}, {c} + {n}*{x})"])


@G_.kind("reverse", 2, [(5000, 800, 9000), (3000, 450, 6600), (2000, 600, 8000)])
def _(b, m, y):
    x = Q(y - b, m)
    return P(f"Сараа ${b}$ төгрөгтэй байсан, өдөр бүр ${m}$ төгрөг хураана. Хэдэн өдрийн дараа ${y}$ төгрөгтэй болох вэ?", f"Saraa has ${b}$ tugriks and saves ${m}$ tugriks every day. After how many days will Saraa have ${y}$ tugriks?",
             (f"${rat(x)}$ өдөр", f"${rat(x)}$ days"), [((f"${rat(Q(y, m))}$ өдөр", f"${rat(Q(y, m))}$ days"), "forgot-b"), ((f"${y-b}$ өдөр", f"${y-b}$ days"), "slope-is-rise", ("Энэ нь дутуу мөнгө. Өдрийн хуримтлалд хуваана.", "That is the money still needed. Divide by the daily saving.")), ((f"${rat(Q(y+b, m))}$ өдөр", f"${rat(Q(y+b, m))}$ days"), "sign-of-b")],
             (f"${b} + {m}x = {y}$, ${m}x = {y-b}$, $x = {rat(x)}$.",) * 2, ("Хэдэн төгрөг дутуу байна вэ?", "How much is still missing?"), [f"Eq({b} + {m}*Rational({x.p},{x.q}), {y})", f"Eq({x.q}, 1)"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Алдааг нэг өгүүлбэрээр нэрлээд зөв хариуг бичнэ.", "Name the mistake in one sentence, then give the right answer."),
         ("Налалт, огтлол, пропорционал хамаарлын түгээмэл алдааг таних.", "Recognise the usual mistakes with slope, intercept and proportionality."),
         ("Бодолтыг мөр мөрөөр нь шалгана.", "Check the working line by line."))
WHO = ["Тэмүүлэн", "Анужин", "Билгүүн", "Номин", "Сүхээ", "Марал"]
WHO_EN = ["Temuulen", "Anujin", "Bilguun", "Nomin", "Sukhee", "Maral"]


def fix(mn, en, wrong_a, wrong_b, wrong_c):
    return (mn, en), [(wrong_a, "wrong-reason"), (wrong_b, "wrong-reason"), (wrong_c, "wrong-reason")]


def err_opts(x):
    """Three plausible but wrong diagnoses, ending in the answer that was already wrong."""
    return [((f"Алдаагүй, хариу ${x}$", f"no mistake, the answer is ${x}$"), "wrong-reason", ("Хариуг анхны өгөгдөлд буцааж шалгаарай.", "Check the answer against what was given.")),
            (("Хоёр цэгийн дарааллыг солих ёстой байсан", "the two points should have been taken in the other order"), "wrong-reason", ("Дараалал налалтад нөлөөлөхгүй.", "The order of the points does not matter.")),
            (("Хариуг эерэг болгох ёстой байсан", "the answer should have been made positive"), "wrong-reason", ("Налалт сөрөг байж болно.", "A slope may be negative."))]


@G.kind("find-the-mistake", 1, [((1, 3), (4, 15)), ((2, 1), (7, 11)), ((3, 2), (5, 10))])
def _(a, b):
    m = slope(a, b)
    return P(f"Билгүүн ${pt(*a)}$ ба ${pt(*b)}$ цэгийн налалтыг ${F(f'{b[0]} - {a[0]}', f'{b[1]} - {a[1]}')} = {rat(1/m)}$ гэж бодов. Ямар алдаа гаргасан бэ?", f"Bilguun found the slope through ${pt(*a)}$ and ${pt(*b)}$ as ${F(f'{b[0]} - {a[0]}', f'{b[1]} - {a[1]}')} = {rat(1/m)}$. What went wrong?",
             (f"Хуваалтыг урвуу хийсэн, налалт нь ${rat(m)}$", f"the division is upside down, the slope is ${rat(m)}$"), err_opts(rat(1 / m)),
             (f"$y$-ийн өөрчлөлт дээр, $x$-ийн өөрчлөлт доор: ${F(b[1]-a[1], b[0]-a[0])} = {rat(m)}$.", f"Change in $y$ goes on top, change in $x$ below: ${F(b[1]-a[1], b[0]-a[0])} = {rat(m)}$."), ("Хүртвэрт аль координат байх ёстой вэ?", "Which coordinate belongs on top?"), [f"Eq(Rational({b[1]-a[1]},{b[0]-a[0]}), Rational({m.p},{m.q}))"])


@G.kind("find-the-mistake", 2, [((-2, 1), (4, 13)), ((-3, 2), (2, 12)), ((-1, 5), (3, -3))])
def _(a, b):
    m = slope(a, b)
    w = Q(b[1] - a[1], b[0] + a[0])
    return P(f"Анужин ${pt(*a)}$ ба ${pt(*b)}$ цэгийн налалтыг ${F(f'{b[1]} - {a[1]}', f'{b[0]} - {-a[0]}')} = {rat(w)}$ гэж бодов. Алдааг олж засаарай.", f"Anujin found the slope through ${pt(*a)}$ and ${pt(*b)}$ as ${F(f'{b[1]} - {a[1]}', f'{b[0]} - {-a[0]}')} = {rat(w)}$. Find and fix the mistake.",
             (f"${b[0]} - ({a[0]}) = {b[0]-a[0]}$ байх ёстой, налалт нь ${rat(m)}$", f"it should be ${b[0]} - ({a[0]}) = {b[0]-a[0]}$, the slope is ${rat(m)}$"), err_opts(rat(w)),
             (f"Сөрөг тоог хасахад нэмэгдэнэ: ${b[0]} - ({a[0]}) = {b[0]-a[0]}$. $m = {F(b[1]-a[1], b[0]-a[0])} = {rat(m)}$.", f"Subtracting a negative adds: ${b[0]} - ({a[0]}) = {b[0]-a[0]}$. $m = {F(b[1]-a[1], b[0]-a[0])} = {rat(m)}$."), ("Хуваарийг анхааралтай хараарай.", "Look closely at the denominator."), [f"Eq(Rational({b[1]-a[1]},{b[0]-a[0]}), Rational({m.p},{m.q}))", f"Ne(Rational({w.p},{w.q}), Rational({m.p},{m.q}))"])


@G.kind("find-the-mistake", 1, [(7, -2), (4, -5), (9, -3)])
def _(b, m):
    e = f"{b} - {-m}x"
    return P(f"Номин «$y = {e}$ шулууны налалт ${b}$, учир нь ${b}$ эхэнд байна» гэв. Зөв үү? Засаарай.", f"Nomin says “the slope of $y = {e}$ is ${b}$ because ${b}$ comes first”. Is that right? Correct it.",
             (f"Буруу, налалт нь $x$-ийн коэффициент ${m}$", f"no, the slope is the coefficient of $x$, ${m}$"), [((f"Зөв, налалт ${b}$", f"yes, the slope is ${b}$"), "swap-m-b"), ((f"Буруу, налалт ${-m}$", f"no, the slope is ${-m}$"), "sign-of-m"), ((f"Буруу, налалт ${b+m}$", f"no, the slope is ${b+m}$"), "added-instead")],
             (f"Эхэнд байгаа нь чухал биш, $x$-ийг үржүүлж буй тоо нь налалт: $y = {lin(m, b)}$. Налалт ${m}$, огтлол ${b}$.", f"Coming first does not matter. The slope is the number that multiplies $x$: $y = {lin(m, b)}$. The slope is ${m}$ and the intercept ${b}$."), ("$x$-тэй гишүүнийг ол.", "Find the term with $x$."), [f"Eq(expand({b} + ({m})*x), expand(({m})*x + {b}))"])


@G.kind("find-the-mistake", 2, [((1, 2, 3), (7, 10, 13), 6), ((1, 2, 3), (9, 13, 17), 5), ((2, 3, 4), (11, 14, 17), 8)])
def _(xs, ys, n):
    m = ys[1] - ys[0]
    b = ys[0] - m * xs[0]
    v = m * n + b
    k = Q(ys[0] * n, xs[0])
    return P(f"Сүхээ энэ хүснэгтээс $x = {n}$ үед $y = {rat(k)}$ гэж хэлэв.{tab(xs, ys)}Түүний алдаа юу вэ? Зөв утгыг олоорой.", f"From this table Sukhee says $y = {rat(k)}$ when $x = {n}$.{tab(xs, ys)}What is the mistake? Find the right value.",
             (f"Пропорционал гэж үзсэн, $y = {v}$", f"it was treated as proportional, $y = {v}$"), [((f"Нэг алхам илүү тоолсон, $y = {v-m}$", f"one step too many was counted, $y = {v-m}$"), "one-step-off"), ((f"Алдаагүй, $y = {rat(k)}$", f"no mistake, $y = {rat(k)}$"), "line-is-proportional"), ((f"$b$-г орхисон, $y = {m*n}$", f"$b$ was left out, $y = {m*n}$"), "forgot-b")],
             (f"$y$-ийг $x$-д хуваахад ${F(ys[0], xs[0])}$, ${F(ys[1], xs[1])}$ гэсэн өөр утга гарах тул пропорционал биш. $y = {lin(m, b)}$, $x = {n}$ үед $y = {v}$.", f"Dividing gives ${F(ys[0], xs[0])}$ and ${F(ys[1], xs[1])}$, so it is not proportional. $y = {lin(m, b)}$, and $y = {v}$ when $x = {n}$."), ("$x = 0$ үед $y$ хэд вэ?", "What is $y$ when $x = 0$?"), [f"Eq({m}*{xs[2]} + {b}, {ys[2]})", f"Eq({m}*{n} + {b}, {v})", f"Ne({b}, 0)"])


@G.kind("find-the-mistake", 2, [(3, (2, 7)), (4, (3, 5)), (-2, (1, 6))])
def _(m, p):
    b = p[1] - m * p[0]
    return P(f"Марал налалт нь ${m}$, ${pt(*p)}$ цэгийг дайрсан шулууныг $y = {lin(m, p[1])}$ гэж бичив. Алдааг засаарай.", f"Maral wrote $y = {lin(m, p[1])}$ for the line with slope ${m}$ through ${pt(*p)}$. Correct the mistake.",
             f"$y = {lin(m, b)}$", [(f"$y = {lin(p[1], m)}$", "swap-m-b"), (f"$y = {lin(m, p[0])}$", "swap-xy"), (f"$y = {lin(m, p[1]+m*p[0])}$", "sign-of-b"), (f"$y = {lin(m, 0)}$", "forgot-b")],
             (f"${pt(*p)}$ цэгийн $x$ нь $0$ биш тул ${p[1]}$ огтлол болохгүй. ${p[1]} = {m} \\cdot {p[0]} + b$, $b = {b}$.", f"The $x$ of ${pt(*p)}$ is not $0$, so ${p[1]}$ is not the intercept. ${p[1]} = {m} \\cdot {p[0]} + b$ gives $b = {b}$."), ("Маралын тэгшитгэлд цэгийг орлуулж шалгаарай.", "Test the point in Maral's equation."), [f"Eq({m}*{p[0]} + ({b}), {p[1]})", f"Ne({m}*{p[0]} + {p[1]}, {p[1]})"])


@G.kind("find-the-mistake", 3, [(4, 2, 8), (6, 3, 12), (10, 5, 20)])
def _(a, k, c):
    m, b = Q(-a, k), Q(c, k)
    return P(f"Тэмүүлэн ${a}x + {k}y = {c}$ тэгшитгэлээс $y = {lin(m, c)}$ гэж гаргав. Алдааг олж засаарай.", f"From ${a}x + {k}y = {c}$ Temuulen got $y = {lin(m, c)}$. Find and fix the mistake.",
             (f"{W(c,'acc')} хуваагаагүй, $y = {lin(m, b)}$", f"${c}$ was not divided, $y = {lin(m, b)}$"), [((f"$x$-ийн тэмдэг буруу, $y = {lin(-m, c)}$", f"the sign of $x$ is wrong, $y = {lin(-m, c)}$"), "sign-of-m"), ((f"Хуваах хэрэггүй, $y = {lin(-a, c)}$", f"nothing should be divided, $y = {lin(-a, c)}$"), "slope-is-rise", ("$y$-ийн коэффициент $1$ биш.", "The coefficient of $y$ is not $1$.")), ((f"{W(c,'gen')} тэмдэг буруу, $y = {lin(m, -c)}$", f"the sign of ${c}$ is wrong, $y = {lin(m, -c)}$"), "sign-of-b")],
             (f"${k}y = {lin(-a, c)}$. Гишүүн бүрийг {W(k,'dat')} хуваана: $y = {lin(m, b)}$.", f"${k}y = {lin(-a, c)}$. Divide every term by ${k}$: $y = {lin(m, b)}$."), (f"Бүх гишүүн {W(k,'dat')} хуваагдсан уу?", f"Was every term divided by ${k}$?"), [f"Eq({a}*1 + {k}*(Rational({m.p},{m.q}) + Rational({b.p},{b.q})), {c})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог: тэгшитгэл зохиох", "Mixed: writing the equation"),
         ("Өгөгдлөөс $m$-ийг, дараа нь $b$-г олно.", "Find $m$ from what is given, then $b$."),
         ("Цэг, хүснэгт, параллель шулуунаас тэгшитгэл зохиож, цааш нь ашиглах.", "Build an equation from points, a table or a parallel line, then use it."),
         ("$m$-ийг олоод нэг цэгийг орлуулж $b$-г гаргана.", "Find $m$, then substitute one point to get $b$."))


@H.kind("multi-step", 2, [((1, 5), (3, 11)), ((2, -1), (5, 5)), ((-1, 7), (2, -5))])
def _(a, c):
    m = slope(a, c)
    b = a[1] - m * a[0]
    return P(f"${pt(*a)}$ ба ${pt(*c)}$ цэгийг дайрсан шулууны тэгшитгэлийг бичээрэй.", f"Write the equation of the line through ${pt(*a)}$ and ${pt(*c)}$.",
             f"$y = {lin(m, b)}$", [(f"$y = {lin(m, a[1])}$", "forgot-b", ("Цэгийн $y$-ийг огтлол гэж авчээ.", "The $y$ of a point was taken for the intercept.")), (f"$y = {lin(-m, a[1]+m*a[0])}$", "slope-sign"), (f"$y = {lin(m, -b)}$", "sign-of-b"), (f"$y = {lin(b, m)}$", "swap-m-b"), (f"$y = {lin(m, 0)}$", "forgot-b")],
             (f"$m = {F(c[1]-a[1], c[0]-a[0])} = {rat(m)}$. ${pt(*a)}$ цэгийг орлуулна: ${a[1]} = {rat(m)} \\cdot {par(a[0])} + b$, $b = {rat(b)}$.", f"$m = {F(c[1]-a[1], c[0]-a[0])} = {rat(m)}$. Substitute ${pt(*a)}$: ${a[1]} = {rat(m)} \\cdot {par(a[0])} + b$, so $b = {rat(b)}$."), ("Эхлээд налалтыг ол.", "Find the slope first."), [f"Eq({m}*({p[0]}) + ({b}), {p[1]})" for p in (a, c)])


@H.kind("multi-step", 2, [((2, 4, 6), (3, 9, 15)), ((-2, 0, 2), (9, 1, -7)), ((3, 6, 9), (4, 6, 8))])
def _(xs, ys):
    m = slope((xs[0], ys[0]), (xs[1], ys[1]))
    b = ys[0] - m * xs[0]
    d = ys[1] - ys[0]
    return P(f"Хүснэгтийн функцийг тэгшитгэлээр бичээрэй.{tab(xs, ys)}", f"Write the function in the table as an equation.{tab(xs, ys)}",
             f"$y = {lin(m, b)}$", [(f"$y = {lin(d, ys[0])}$", "slope-is-rise"), (f"$y = {lin(m, ys[0])}$", "forgot-b", ("Хүснэгтийн эхний утга $x = 0$ үеийнх биш.", "The first value in the table is not the one for $x = 0$.")), (f"$y = {lin(-m, b)}$", "sign-of-m"), (f"$y = {lin(m, -b)}$", "sign-of-b"), (f"$y = {lin(d, b)}$", "slope-is-rise")],
             (f"$m = {F(d, xs[1]-xs[0])} = {rat(m)}$. $x = {xs[1]}$, $y = {ys[1]}$ утгыг орлуулбал $b = {rat(b)}$.", f"$m = {F(d, xs[1]-xs[0])} = {rat(m)}$. Substituting $x = {xs[1]}$, $y = {ys[1]}$ gives $b = {rat(b)}$."), ("$x$ хэдээр өсөж байна вэ?", "How much does $x$ go up by?"), [f"Eq(Rational({m.p},{m.q})*({x}) + Rational({b.p},{b.q}), {y})" for x, y in zip(xs, ys)])


@H.kind("multi-step", 2, [(3, 4, (2, 1)), (-2, 7, (3, -1)), (5, -6, (1, 8))])
def _(m, c, p):
    b = p[1] - m * p[0]
    return P(f"$y = {lin(m, c)}$ шулуунтай параллель, ${pt(*p)}$ цэгийг дайрсан шулууны тэгшитгэлийг бичээрэй.", f"Write the equation of the line parallel to $y = {lin(m, c)}$ through ${pt(*p)}$.",
             f"$y = {lin(m, b)}$", [(f"$y = {lin(m, p[1])}$", "forgot-b", ("Цэгийн $y$-ийг огтлол гэж авчээ.", "The $y$ of the point was taken for the intercept.")), (f"$y = {lin(-m, p[1]+m*p[0])}$", "sign-of-m", ("Параллель шулууны налалт яг ижил.", "Parallel lines have exactly the same slope.")), (f"$y = {lin(m, c+p[1])}$", "added-instead", ("Огтлолыг цэгийг орлуулж олно.", "Find the intercept by substituting the point.")), (f"$y = {lin(m, -b)}$", "sign-of-b")],
             (f"Налалт нь ижил: $m = {m}$. ${p[1]} = {m} \\cdot {p[0]} + b$, $b = {b}$.", f"The slope is the same: $m = {m}$. ${p[1]} = {m} \\cdot {p[0]} + b$ gives $b = {b}$."), ("Параллель шулуунуудын юу нь ижил вэ?", "What do parallel lines share?"), [f"Eq({m}*{p[0]} + ({b}), {p[1]})", f"Ne({b}, {c})"])


@H.kind("multi-step", 3, [((1, 4), (3, 10), 8), ((2, 3), (4, -1), 7), ((0, -5), (2, 3), 6)])
def _(a, c, x):
    m = slope(a, c)
    b = a[1] - m * a[0]
    v = m * x + b
    return P(f"${pt(*a)}$, ${pt(*c)}$, $({x},\\ k)$ гурван цэг нэг шулуун дээр оршино. $k$-г олоорой.", f"The points ${pt(*a)}$, ${pt(*c)}$ and $({x},\\ k)$ lie on one line. Find $k$.",
             f"${v}$", [(f"${m*x}$", "forgot-b"), (f"${c[1]+m}$", "one-step-off"), (f"${2*c[1]-a[1]}$", "one-step-off", ("$x$-ийн алхам ижил биш байна.", "The steps in $x$ are not equal.")), (f"${v-2*m}$", "one-step-off")],
             (f"$m = {m}$. ${pt(*c)}$ цэгээс $x$ нь ${x-c[0]}$ нэгжээр өснө: $k = {c[1]} + ({m}) \\cdot {x-c[0]} = {v}$.", f"$m = {m}$. From ${pt(*c)}$ $x$ goes up by ${x-c[0]}$: $k = {c[1]} + ({m}) \\cdot {x-c[0]} = {v}$."), ("Налалт гурван цэгийн аль ч хосод ижил.", "The slope is the same for any two of the points."), [f"Eq({m}*({a[0]}) + ({b}), {a[1]})", f"Eq({m}*{x} + ({b}), {v})"])


@H.kind("compare", 3, [(3, 2, ((0, 5), (2, 9))), (2, 7, ((1, 1), (3, 9))), (-1, 6, ((0, 1), (4, 9)))])
def _(m, b, q):
    n = slope(*q)
    c = q[0][1] - n * q[0][0]
    up = "f" if m > n else "g"
    lo = "g" if up == "f" else "f"
    return P(f"$f(x) = {lin(m, b)}$. $g$ нь шугаман, график нь ${pt(*q[0])}$, ${pt(*q[1])}$ цэгийг дайрна. Аль функц хурдан өсөх вэ? $y$ тэнхлэг дээр аль нь дээр байх вэ?", f"$f(x) = {lin(m, b)}$. $g$ is linear and its graph passes through ${pt(*q[0])}$ and ${pt(*q[1])}$. Which grows faster? Which is higher on the $y$-axis?",
             (f"${up}$ хурдан өснө, $y$ тэнхлэг дээр ${'f' if b > c else 'g'}$ дээр", f"${up}$ grows faster, ${'f' if b > c else 'g'}$ is higher on the $y$-axis"),
             [((f"${lo}$ хурдан өснө, $y$ тэнхлэг дээр ${'f' if b > c else 'g'}$ дээр", f"${lo}$ grows faster, ${'f' if b > c else 'g'}$ is higher on the $y$-axis"), "swap-m-b"), ((f"${up}$ хурдан өснө, $y$ тэнхлэг дээр ${'g' if b > c else 'f'}$ дээр", f"${up}$ grows faster, ${'g' if b > c else 'f'}$ is higher on the $y$-axis"), "swap-m-b", ("$x = 0$ үеийн утгуудыг жишээрэй.", "Compare the values at $x = 0$.")), ((f"${lo}$ хурдан өснө, $y$ тэнхлэг дээр ${'g' if b > c else 'f'}$ дээр", f"${lo}$ grows faster, ${'g' if b > c else 'f'}$ is higher on the $y$-axis"), "swap-m-b")],
             (f"$g$-ийн налалт ${n}$, $g(0) = {c}$. $f$-ийн налалт ${m}$, $f(0) = {b}$.", f"$g$ has slope ${n}$ and $g(0) = {c}$. $f$ has slope ${m}$ and $f(0) = {b}$."), ("$g$-ийн тэгшитгэлийг эхлээд бич.", "Write the equation of $g$ first."), [f"Eq({n}*{q[1][0]} + ({c}), {q[1][1]})", f"Ne({m}, {n})", f"Ne({b}, {c})"])


@H.kind("reverse", 3, [(2, 5, 3), (3, -4, 2), (4, 1, 5)])
def _(m, b, a):
    return P(f"$f$ шугаман функц, $f(0) = {b}$, $f({a}) = {m*a+b}$. $f({2*a})$-г олоорой.", f"$f$ is linear, $f(0) = {b}$ and $f({a}) = {m*a+b}$. Find $f({2*a})$.",
             f"${2*m*a+b}$", [(f"${2*(m*a+b)}$", "line-is-proportional", ("$x$ хоёр дахин өсөхөд $y$ хоёр дахин өсөх нь зөвхөн пропорционал үед үнэн.", "Doubling $x$ doubles $y$ only for a proportional relationship.")), (f"${2*m*a}$", "forgot-b"), (f"${m*a+b+m}$", "one-step-off"), (f"${2*m*a-b}$", "sign-of-b")],
             (f"$x$ нь ${a}$ нэгжээр өсөхөд $f$ нь ${m*a}$ нэгжээр өснө. Дахин ${a}$ нэгж: ${m*a+b} + {m*a} = {2*m*a+b}$.", f"When $x$ goes up by ${a}$, $f$ goes up by ${m*a}$. Another ${a}$: ${m*a+b} + {m*a} = {2*m*a+b}$."), (f"$f$ нь $0$-ээс ${a}$ хүртэл хэдээр өссөн бэ?", f"How much did $f$ grow from $0$ to ${a}$?"), [f"Eq({m}*{2*a} + ({b}), {2*m*a+b})"])


@H.kind("multi-step", 3, [(2, 3, 12), (-1, 5, 2), (3, -2, 20)])
def _(m, b, s):
    # shift the start, keep the rate
    return P(f"$y = {lin(m, b)}$ шулууныг дээш ${s}$ нэгжээр зөөв. Шинэ шулууны тэгшитгэл ба $x$ тэнхлэгийг огтлох цэгийг олоорой.", f"The line $y = {lin(m, b)}$ is moved up ${s}$ units. Find the new equation and where the new line crosses the $x$-axis.",
             f"$y = {lin(m, b+s)},\\ {pt(Q(-(b+s), m), 0)}$", [(f"$y = {lin(m, b-s)},\\ {pt(Q(-(b-s), m), 0)}$", "sign-of-b"), (f"$y = {lin(m+s, b)},\\ {pt(Q(-b, m+s), 0)}$", "swap-m-b", ("Дээш зөөхөд налалт өөрчлөгдөхгүй.", "Moving up does not change the slope.")), (f"$y = {lin(m, b+s)},\\ {pt(0, b+s)}$", "swap-xy", ("Энэ нь $y$ тэнхлэгийг огтлох цэг.", "That is where it crosses the $y$-axis."))],
             (f"Дээш зөөхөд зөвхөн $b$ өөрчлөгдөнө: $y = {lin(m, b+s)}$. $y = 0$ үед $x = {rat(Q(-(b+s), m))}$.", f"Moving up changes only $b$: $y = {lin(m, b+s)}$. When $y = 0$, $x = {rat(Q(-(b+s), m))}$."), ("$m$ өөрчлөгдөх үү, $b$ өөрчлөгдөх үү?", "Does $m$ change, or $b$?"), [f"Eq({m}*Rational({-(b+s)},{m}) + ({b+s}), 0)"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү бодлого. Хэд хэдэн алхам шаардана.", "Stretch problems that take several steps."),
         ("Шугаман функцийн бүх мэдлэгийг хамтад нь ашиглах.", "Use everything about linear functions together."),
         ("Мэдэхгүй тоогоо үсгээр тэмдэглээд тэгшитгэл зохионо.", "Give the unknown a letter and write an equation."))


@X.kind("multi-step", 5, [(2, 4), (3, 6), (1, 18)])
def _(m, s):
    # area between y = mx + b (b > 0) and the axes equals s
    b2 = 2 * m * s
    from math import isqrt
    b = isqrt(b2)
    assert b * b == b2
    return P(f"$y = {lin(m, 0)} + b$ шулуун тэнхлэгүүдтэй ${s}$ талбайтай гурвалжин үүсгэнэ, $b > 0$. $b$-г олоорой.", f"The line $y = {lin(m, 0)} + b$ forms a triangle of area ${s}$ with the axes, and $b > 0$. Find $b$.",
             f"${b}$", [(f"${s}$", "forgot-b", ("Энэ нь талбай. Катетуудыг $b$-ээр илэрхийлээрэй.", "That is the area. Write the legs in terms of $b$.")), (f"${2*s}$", "one-step-off"), (f"${rat(Q(b,m))}$", "swap-xy", ("Энэ нь $x$ тэнхлэг дээрх катет.", "That is the leg on the $x$-axis.")), (f"${b*2}$", "one-step-off"), (f"${b+1}$", "one-step-off")],
             (f"Катетууд нь $b$ ба ${F('b', m) if m > 1 else 'b'}$. $\\frac{{1}}{{2}} \\cdot b \\cdot {F('b', m) if m > 1 else 'b'} = {s}$, $b^2 = {b*b}$, $b = {b}$.", f"The legs are $b$ and ${F('b', m) if m > 1 else 'b'}$. $\\frac{{1}}{{2}} \\cdot b \\cdot {F('b', m) if m > 1 else 'b'} = {s}$, so $b^2 = {b*b}$ and $b = {b}$."), ("$x$ тэнхлэгийг огтлох цэгийг $b$-ээр илэрхийл.", "Write the $x$-intercept in terms of $b$."), [f"Eq(Rational({b*b}, {2*m}), {s})"])


@X.kind("multi-step", 5, [(3, 7), (4, 5), (5, 8)])
def _(m, d):
    # f(f(x)) comparisons are later topics; use f(x+2)-f(x) and f(1)
    b = d - m
    return P(f"$f$ шугаман функц. Дурын $x$-д $f(x + 2) - f(x) = {2*m}$, мөн $f(1) = {d}$. $f(x)$-ийг олоорой.", f"$f$ is linear. For every $x$, $f(x + 2) - f(x) = {2*m}$, and $f(1) = {d}$. Find $f(x)$.",
             f"$f(x) = {lin(m, b)}$", [(f"$f(x) = {lin(2*m, d-2*m)}$", "slope-is-rise", ("$x$ хоёроор өссөн тул хоёрт хуваана.", "$x$ went up by two, so divide by two.")), (f"$f(x) = {lin(m, d)}$", "forgot-b", ("$f(1)$ нь огтлол биш, $f(0)$ нь огтлол.", "$f(1)$ is not the intercept, $f(0)$ is.")), (f"$f(x) = {lin(m, d+m)}$", "sign-of-b")],
             (f"$x$ хоёроор өсөхөд ${2*m}$ өснө: $m = {m}$. $f(1) = {m} + b = {d}$, $b = {b}$.", f"The value grows by ${2*m}$ when $x$ grows by two: $m = {m}$. $f(1) = {m} + b = {d}$, so $b = {b}$."), ("$x$ нэгээр өсөхөд $f$ хэдээр өсөх вэ?", "How much does $f$ grow when $x$ grows by one?"), [f"Eq(({m}*(5+2) + {b}) - ({m}*5 + {b}), {2*m})", f"Eq({m} + ({b}), {d})"])


@X.kind("explain", 4, [(2, 5), (3, 4), (-1, 6)])
def _(m, k):
    # all lines y = kx + (c - k*a) pass through a fixed point
    return P(f"$y = m(x - {k}) + {k+1}$ шулуун $m$-ийн ямар ч утганд нэг цэгийг дайрна. Тэр цэгийг олоорой. $m = {m}$ үед тэгшитгэлийг $y = mx + b$ хэлбэрт бичээрэй.", f"Whatever $m$ is, the line $y = m(x - {k}) + {k+1}$ passes through one fixed point. Find it. Then write the line for $m = {m}$ in the form $y = mx + b$.",
             f"${pt(k, k+1)},\\ y = {lin(m, k+1-m*k)}$", [(f"${pt(-k, k+1)},\\ y = {lin(m, k+1+m*k)}$", "sign-of-b"), (f"${pt(k+1, k)},\\ y = {lin(m, k+1-m*k)}$", "swap-xy"), (f"${pt(k, k+1)},\\ y = {lin(m, k+1-k)}$", "forgot-b", ("Хаалт нээхдээ хоёр дахь гишүүнийг үржүүлээгүй байна.", "The second term in the bracket was not multiplied."))],
             (f"$x = {k}$ үед хаалт $0$ болж $m$ алга болно: $y = {k+1}$. $m = {m}$ үед хаалт нээвэл $y = {lin(m, k+1-m*k)}$.", f"When $x = {k}$ the bracket is $0$ and $m$ disappears: $y = {k+1}$. For $m = {m}$, opening the bracket gives $y = {lin(m, k+1-m*k)}$."), ("$m$-ийн үржигдэхүүн хэдийд тэг болох вэ?", "When is the factor next to $m$ zero?"), [f"Eq({m}*({k} - {k}) + {k+1}, {k+1})", f"Eq(expand({m}*(x - {k}) + {k+1}), expand({m}*x + ({k+1-m*k})))"])


PARTS = [A, B, C, D, E, G_, G, H, X]
