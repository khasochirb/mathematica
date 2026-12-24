# -*- coding: utf-8 -*-
"""Algebra 1 · Linear functions and slope.

Skill: find a slope from points, a graph, a table or a story, and write a line
in the form that suits what is known: y = mx + b, y - y1 = m(x - x1) or
ax + by = c; use slopes to decide when lines are parallel or perpendicular.
What goes wrong: rise and run swapped, squares counted without the scale, the
sign inside y - y1 = m(x - x1), a coefficient of ax + by = c read as the
slope, only half of the perpendicular rule used, a point read as the start.
Can do it: find the line hidden in a figure or a story, use it to answer a
question nobody asked in that form before, and say when a claim about lines
is always true.
"""
from bank_kit import WHY, F, P, Part, Q, S, W, big, br, dec, lin, par, plane, pt, rat, seg, sg, table  # noqa: F401
from sympy import sqrt

UNIT, PREFIX = "linear-functions", "alg1-lf"
TITLE = ("Шугаман функц ба налалт", "Linear Functions & Slope")
BLURB = ("Налалт нь өөрчлөлтийн хурд болох нь, $y = mx + b$ хэлбэр, цэг ба налалтаар бичсэн тэгшитгэл, стандарт хэлбэр, параллель ба перпендикуляр шулуунууд.",
         "Slope as a rate, $y = mx + b$, point-slope and standard forms, parallel and perpendicular lines.")
MASTERY = {
    "skill": ("Налалтыг цэг, график, хүснэгт, өгүүлбэрээс олж, шулууны тэгшитгэлийг тохирох хэлбэрээр бичнэ.",
              "Find a slope from points, a graph, a table or a story, and write the equation of a line in a suitable form."),
    "mistakes": [
        ("$y$-ийн өөрчлөлт ба $x$-ийн өөрчлөлтийн байрыг солих.", "Swapping the rise and the run."),
        ("Тэнхлэгийн хуваарийг харалгүй нүд тоолох.", "Counting squares without looking at the scale of the axes."),
        ("$y - y_1 = m(x - x_1)$ хэлбэрт координатын тэмдгийг буруу тавих.", "Putting the wrong sign of a coordinate into $y - y_1 = m(x - x_1)$."),
        ("$ax + by = c$ тэгшитгэлийн $a$-г налалт гэж унших.", "Reading $a$ in $ax + by = c$ as the slope."),
        ("Перпендикуляр шулууны налалтад зөвхөн тэмдгийг солих, эсвэл зөвхөн урвууг нь авах.", "Changing only the sign, or only flipping the fraction, for a perpendicular slope."),
        ("Өгөгдсөн цэгийн $y$ утгыг $b$ гэж авах.", "Taking the $y$ value of a given point for $b$."),
    ],
    "canDo": ("Зураг, өгүүлбэрт нуугдсан шулууныг олж тэгшитгэлийг нь бичээд, шинэ асуултад хариулж, шулууны тухай өгүүлбэр үргэлж үнэн эсэхийг шийднэ.",
              "Find the line hidden in a figure or a story, write its equation, answer a new question with it, and decide whether a claim about lines is always true."),
}
WHY.update({
    "run-over-rise": ("Хоёр өөрчлөлтийн байрыг сольжээ. Налалт нь $y$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваасан тоо.", "The rise and the run are swapped. Slope is the change in $y$ divided by the change in $x$."),
    "slope-sign": ("Налалтын тэмдгийг алджээ. Шулуун баруун тийш өсөж байна уу, буурч байна уу?", "The sign of the slope is lost. Does the line go up or down to the right?"),
    "scale": ("Торны нүдийг тоолжээ. Тэнхлэг дээрх тоонуудыг уншаарай.", "That counts squares. Read the numbers on the axes."),
    "start-ignored": ("Эхний утгыг тооцоогүй байна.", "The starting value is left out."),
    "swap-m-b": ("Налалт ба $b$-гийн байрыг сольжээ.", "The slope and $b$ are swapped."),
    "b-sign": ("Сул гишүүний тэмдгийг алджээ.", "The sign of the constant term is lost."),
    "axes-swapped": ("Хоёр тэнхлэгийн огтлолыг сольжээ.", "The two intercepts are swapped."),
    "only-sign": ("Зөвхөн тэмдгийг сольжээ. Бутархайг бас урвуулах ёстой.", "Only the sign was changed. The fraction must be flipped too."),
    "only-flip": ("Зөвхөн урвууг нь авчээ. Тэмдгийг бас солих ёстой.", "The fraction was only flipped. The sign must change too."),
    "parallel-taken": ("Налалтыг хэвээр авчээ. Тийм шулуун параллель болно.", "The slope was kept. That line is parallel."),
    "point-sign": ("$y - y_1 = m(x - x_1)$ хэлбэрт координатыг хасна. Сөрөг тоог хасвал нэмэх болно.", "In $y - y_1 = m(x - x_1)$ the coordinates are subtracted. Subtracting a negative number gives a plus."),
    "point-as-b": ("Цэгийн $y$ координатыг $b$ гэж авчээ. $b$ нь $x = 0$ үеийн утга.", "The $y$-coordinate of the point was taken for $b$. But $b$ is the value at $x = 0$."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "other-letter": ("Тэнд өнцөг тэгш биш. Хоёр талын налалтыг үржүүлээд үзээрэй.", "The angle there is not a right angle. Multiply the slopes of its two sides."),
    "example": ("Хэд хэдэн жишээ зурж шалгаарай.", "Draw several examples and check."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def Y(m, b):
    return f"$y = {lin(m, b)}$"


def u(v, mn, en):
    return (f"${v}$ {mn}", f"${v}$ {en}")


def std(a, b, c, op=" = "):
    """ax + by = c as printed."""
    co = lambda k, t: t if k == 1 else "-" + t if k == -1 else f"{rat(k)}{t}"
    return f"{co(a, 'x')} {'-' if b < 0 else '+'} {co(abs(b), 'y')}{op}{big(c)}"


def ps(m, x, y):
    """y - y1 = m(x - x1) as printed."""
    m = Q(m)
    c = "" if m == 1 else "-" if m == -1 else rat(m)
    return f"y {sg(-y)} = {c}(x {sg(-x)})"


def fl(p):
    return (float(p[0]), float(p[1]), *p[2:])


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Налалт", "Slope"),
         ("Налалт нь $y$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваасан тоо. Тэнхлэгийн хуваарь, тэмдгийг анхаараарай.", "Slope is the rise divided by the run. Watch the scale and the sign."),
         ("Налалтыг зураг, хүснэгтээс уншиж, цэгийн байрлалыг олох.", "Read a slope from a figure or a table and use it to place points."),
         ("$m = \\frac{y_2 - y_1}{x_2 - x_1}$: дээр, доор ижил дарааллаар хасна.", "$m = \\frac{y_2 - y_1}{x_2 - x_1}$: subtract in the same order on top and below."))


@A.kind("figure", 1, [(-3, -1, 2, 3, 1), (-1, 4, -3, 2, 1), (4, 2, 3, 4, -1)])
def _(x, y, p, q, d):
    X, Y_ = x + d * q, y + d * p
    right = d > 0
    w = lambda a, b: f"${pt(a, b)}$"
    return P(f"Налалт нь ${rat(Q(p, q))}$ байх шулуун $A$ цэгийг дайрна. $A$-аас {'баруун' if right else 'зүүн'} тийш энэ шулууны хоёр координат нь бүхэл тоо байх хамгийн ойрын цэгийг олоорой.",
             f"A line with slope ${rat(Q(p, q))}$ passes through $A$. Going {'right' if right else 'left'} from $A$, find the nearest point of the line whose coordinates are both whole numbers.",
             w(X, Y_), [(w(x + d * abs(p), y + d * q * (1 if p > 0 else -1)), "run-over-rise"), (w(X, y - d * p), "slope-sign", ("Босоо чиглэлийг эсрэгээр авчээ.", "The vertical direction is the wrong way.")), (w(x - d * q, y - d * p), "arith", ("$A$-гийн нөгөө талын цэг байна.", "That point is on the other side of $A$.")), (w(X, y), "arith", ("Зөвхөн хажуу тийш явжээ. $y$-ийн өөрчлөлтийг бас тооцоорой.", "That moves only sideways. Use the rise too."))],
             (f"$x$ {W(q, 'ins')} {'ихсэхэд' if right else 'багасахад'} $y$ {W(abs(p), 'ins')} {'ихэснэ' if d * p > 0 else 'багасна'}: ${pt(x, y)} \\to {pt(X, Y_)}$.", f"When $x$ {'grows' if right else 'drops'} by ${q}$, $y$ {'grows' if d * p > 0 else 'drops'} by ${abs(p)}$: ${pt(x, y)} \\to {pt(X, Y_)}$."),
             ("Бутархайн хуваарь нь хажуу тийш, хүртвэр нь босоо тийш явах алхам.", "The denominator is the step sideways and the numerator is the step up or down."),
             [f"Eq(Rational({Y_ - y}, {X - x}), {S(Q(p, q))})"], fig=plane(points=[(x, y, "A")]))


ORD = [([(Q(1, 2), 2), (-2, 1), (1, -2)], "bac", "acb"), ([(0, 3), (2, -1), (Q(-1, 2), -2)], "cab", "acb"), ([(Q(3, 2), 1), (Q(-1, 3), 4), (-1, -2)], "cba", "bca")]


@A.kind("compare", 2, [0, 1, 2])
def _(i):
    L, good, steep = ORD[i]
    m = dict(zip("abc", [Q(l[0]) for l in L]))
    ch = lambda s: "$" + " < ".join(f"m_{c}" for c in s) + "$"
    assert good == "".join(sorted("abc", key=lambda c: m[c])) and steep == "".join(sorted("abc", key=lambda c: abs(m[c])))
    mid = good[1] + good[0] + good[2]
    return P("Зурагт $a$, $b$, $c$ шулуун байна. Налалтыг нь $m_a$, $m_b$, $m_c$ гэе. Эдгээр гурван тоог $<$ тэмдгээр холбож, багаас их рүү бичээрэй.", "The figure shows the lines $a$, $b$ and $c$ with slopes $m_a$, $m_b$ and $m_c$. Write these three numbers from least to greatest, joined with $<$.",
             ch(good), [(ch(steep), "slope-sign", ("Эгц байдлаар нь эрэмбэлжээ. Буурч байгаа шулууны налалт сөрөг.", "That orders by steepness. A falling line has a negative slope.")), (ch(good[::-1]), "arith", ("Дараалал эсрэгээрээ байна.", "The order is reversed.")), (ch(mid), "arith", ("Эхний хоёр налалтыг дахин жишээрэй.", "Compare the first two slopes again.")), (ch(good[0] + good[2] + good[1]), "arith", ("Сүүлийн хоёр налалтыг дахин жишээрэй.", "Compare the last two slopes again."))],
             (f"$m_a = {rat(m['a'])}$, $m_b = {rat(m['b'])}$, $m_c = {rat(m['c'])}$. Иймд {ch(good)}.", f"$m_a = {rat(m['a'])}$, $m_b = {rat(m['b'])}$, $m_c = {rat(m['c'])}$. So {ch(good)}."),
             ("Эхлээд аль нь буурч байгааг хараарай.", "First see which lines go down."),
             [f"{S(m[good[0]])} < {S(m[good[1]])}", f"{S(m[good[1]])} < {S(m[good[2]])}"], fig=plane(lines=[(*l, c) for l, c in zip(L, "abc")]))


@A.kind("modelling", 2, [(12, 45), (15, 40), (20, 35)])
def _(k, h):
    r = Q(k * h, 100)
    return P(f"Тэргэнцрийн налуу замын налалт $\\frac{{1}}{{{k}}}$-ээс ихгүй байх ёстой. Хаалганы өмнөх шат ${h}$ см өндөр. Налуу зам хэвтээ чиглэлд хамгийн багадаа хэдэн метр газар эзлэх вэ?", f"The slope of a wheelchair ramp may not be more than $\\frac{{1}}{{{k}}}$. The step in front of a door is ${h}$ cm high. What is the least horizontal distance, in metres, that the ramp needs?",
             u(dec(r), "м", "m"), [(u(k * h, "м", "m"), "arith", ("Энэ нь сантиметрээр гарсан тоо. Метрт шилжүүлээрэй.", "That number is in centimetres. Change it to metres.")), (u(rat(Q(h, k * 100)), "м", "m"), "run-over-rise", ("Өндрийг хуваажээ. Зам өндрөөсөө олон дахин урт байх ёстой.", "The height was divided. The ramp must be many times longer than it is high.")), (u(rat(Q(k * h, 10)), "м", "m"), "arith", ("$1$ м нь $100$ см.", "$1$ m is $100$ cm."))],
             (f"$\\frac{{{h}}}{{x}} \\le \\frac{{1}}{{{k}}}$ тул $x \\ge {k} \\cdot {h} = {k*h}$ см. Энэ нь ${dec(r)}$ м.", f"$\\frac{{{h}}}{{x}} \\le \\frac{{1}}{{{k}}}$, so $x \\ge {k} \\cdot {h} = {k*h}$ cm. That is ${dec(r)}$ m."),
             ("Өндөр ба налалтыг мэднэ. Хэвтээ чиглэлийн зайг олоорой.", "You know the height and the slope. Find the horizontal distance."), [f"Eq(Rational({h}, 100)/({S(r)}), Rational(1, {k}))"])


@A.kind("find-the-mistake", 2, [(10, 10, (0, 60), 10, 1, 4), (-10, 50, (0, 50), 5, 1, 4), (15, 10, (0, 80), 10, 0, 4)])
def _(m, b, y, st, x1, x2):
    p, q = (x1, m * x1 + b), (x2, m * x2 + b)
    sq = Q(m, st)
    return P(f"Зурагт хоёр цэгийг тэмдэглэв. Сүхээ торны нүдийг тоолоод налалтыг ${rat(sq)}$ гэжээ. Зөв налалтыг олоорой.", f"Two points are marked on the line. Sukhee counted squares of the grid and got the slope ${rat(sq)}$. Find the correct slope.",
             n(m), [(n(Q(1, m)), "run-over-rise"), (n(-m), "slope-sign"), *([] if abs(m) == st else [(n(st * (1 if m > 0 else -1)), "scale", ("Энэ нь босоо тэнхлэгийн нэг нүдний утгаас гарсан тоо. $y$ ба $x$-ийн өөрчлөлтийг бүхлээр нь аваарай.", "That comes from one square of the vertical axis. Take the whole rise and the whole run."))]), (n(q[1] - p[1]), "halfway", ("Энэ нь $y$-ийн өөрчлөлт. $x$-ийн өөрчлөлтөд хуваагаарай.", "That is the rise. Divide it by the run."))],
             (f"Босоо тэнхлэгийн нэг нүд {W(st, 'dat')} тэнцүү. $m = {F(f'{q[1]} - {p[1]}', f'{q[0]} - {p[0]}')} = {m}$.", f"One square of the vertical axis is ${st}$. $m = {F(f'{q[1]} - {p[1]}', f'{q[0]} - {p[0]}')} = {m}$."),
             ("Хоёр тэнхлэгийн хуваарь ижил үү?", "Do the two axes have the same scale?"), [f"Eq(Rational({q[1] - p[1]}, {q[0] - p[0]}), {m})"],
             fig=plane(x=(0, 5), y=y, yStep=st, data=True, xLabel="x", yLabel="y", lines=[(m, b)], points=[p, q]))


@A.kind("figure", 3, [(2, 3, 1, 4, 9, 11), (-3, 20, 1, 3, 6, 12), (Q(3, 2), 1, 2, 6, 8, 14)])
def _(m, b, x1, x2, x3, x4):
    f = lambda t: m * t + b
    y = [f(t) for t in (x1, x2, x3, x4)]
    a = lambda p, q: f"$p = {rat(p)},\\ q = {rat(q)}$"
    T = table(["$x$", f"${x1}$", f"${x2}$", "$p$", f"${x4}$"], [["$y$", n(y[0]), n(y[1]), n(y[2]), "$q$"]])
    tp, tq = x2 + (x2 - x1), y[2] + (y[1] - y[0])
    same = ("Хүснэгтийн алхам жигд гэж үзжээ. $x$ хэдээр өөрчлөгдсөнийг шалгаарай.", "This assumes equal steps in the table. Check how much $x$ changes.")
    return P(f"Хүснэгтэд шугаман функцийн утгууд байна.{T}$p$ ба $q$-г олоорой.", f"The table shows a linear function.{T}Find $p$ and $q$.",
             a(x3, y[3]), [(a(tp, tq), "scale", same), (a(tp, y[3]), "scale", ("$p$-г олохдоо $x$-ийн алхам жигд гэж үзжээ.", "For $p$ this assumes equal steps of $x$.")), (a(x3, m * x4), "start-ignored", ("$q$-г олохдоо зөвхөн налалтаар үржүүлжээ. $b$-г нэмэх ёстой.", "For $q$ this only multiplies by the slope. $b$ must be added.")), (a(x3, tq), "scale", same)],
             (f"$m = {F(f'{rat(y[1])} - {rat(y[0])}', f'{x2} - {x1}')} = {rat(m)}$, иймд {Y(m, b)}. ${rat(y[2])} = {lin(m, b, 'p')}$ тул $p = {x3}$. $q = {rat(m)} \\cdot {x4} {sg(b)} = {rat(y[3])}$.", f"$m = {F(f'{rat(y[1])} - {rat(y[0])}', f'{x2} - {x1}')} = {rat(m)}$, so {Y(m, b)}. From ${rat(y[2])} = {lin(m, b, 'p')}$ we get $p = {x3}$. $q = {rat(m)} \\cdot {x4} {sg(b)} = {rat(y[3])}$."),
             ("Эхний хоёр баганаас налалтыг олоорой.", "Find the slope from the first two columns."), [f"Eq({S(m)}*{x3}+({b}), {S(y[2])})", f"Eq({S(m)}*{x4}+({b}), {S(y[3])})", f"Eq({S(m)}*{x1}+({b}), {S(y[0])})"])


@A.kind("figure", 3, [((-4, -3), (-1, -1), (5, 1)), ((-5, 4), (-3, 3), (3, 3)), ((-2, -5), (0, -2), (4, -1))])
def _(a, b, c):
    m = Q(b[1] - a[1], b[0] - a[0])
    y = b[1] + m * (c[0] - b[0])
    w = lambda v: f"${pt(c[0], v)}$"
    assert y != c[1]
    return P("$C$ цэгийг зөвхөн дээш эсвэл доош зөөж $A$, $B$, $C$ цэгийг нэг шулуун дээр байрлуулна. $C$-гийн шинэ координатыг бичээрэй.", "Point $C$ may move only straight up or straight down. It is moved so that $A$, $B$ and $C$ lie on one line. Write the new coordinates of $C$.",
             w(y), [(w(b[1] + (b[1] - a[1])), "arith", ("$AB$ алхмыг нэг л удаа давтжээ. $B$-ээс $C$ хүртэл $x$ хэдээр өөрчлөгдсөнийг тооцоорой.", "This repeats the step from $A$ to $B$ only once. Use the run from $B$ to $C$.")), (w(b[1] - m * (c[0] - b[0])), "slope-sign", ("Чиглэл эсрэг байна. $AB$ шулуун баруун тийш хэрхэн явж байгааг хараарай.", "That is the wrong direction. See how the line $AB$ goes to the right.")), (w(b[1] + (c[0] - b[0]) / m), "run-over-rise"), (w(m * c[0]), "start-ignored", ("Зөвхөн $x$-ийг налалтаар үржүүлжээ. $B$ цэгийн өндрөөс эхлээрэй.", "This only multiplies $x$ by the slope. Start from the height of $B$."))],
             (f"$AB$-гийн налалт ${rat(m)}$. $B$-ээс $C$ хүртэл $x$-ийн өөрчлөлт ${c[0] - b[0]}$ тул $y = {rat(b[1])} + {br(m)} \\cdot {c[0] - b[0]} = {rat(y)}$.", f"The slope of $AB$ is ${rat(m)}$. The run from $B$ to $C$ is ${c[0] - b[0]}$, so $y = {rat(b[1])} + {br(m)} \\cdot {c[0] - b[0]} = {rat(y)}$."),
             ("$BC$-гийн налалт $AB$-гийнхтэй тэнцүү байх ёстой.", "The slope of $BC$ must equal the slope of $AB$."), [f"Eq(Rational({b[1]-a[1]}, {b[0]-a[0]}), ({S(y)}-({b[1]}))/({c[0]}-({b[0]})))"],
             fig=plane(points=[(*a, "A"), (*b, "B"), (*c, "C")]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Налалт бол өөрчлөлтийн хурд", "Slope as a rate of change"),
         ("Налалтыг нэгжтэй нь уншаарай: нэг цагт, нэг килограммд.", "Read a slope with its units: for each hour, for each kilogram."),
         ("График, хүснэгт, өгүүлбэрээс өөрчлөлтийн хурдыг олж жиших.", "Find and compare rates of change from graphs, tables and stories."),
         ("$y$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваана. Нэгжийг нь бас хуваана.", "Divide the change in $y$ by the change in $x$. Divide the units too."))


def trip(path, x, y, st):
    return tuple(plane(x=x, y=y, yStep=st, data=True, paths=[[fl(p) for p in path]], xLabel=("цаг", "hours")[k], yLabel=("км", "km")[k]) for k in (0, 1))


@B.kind("figure", 1, [([(0, 0), (3, 12), (4, 12), (6, 0)], (0, 12), 2), ([(0, 0), (2, 24), (3, 24), (6, 0)], (0, 24), 4), ([(0, 0), (1, 15), (3, 15), (6, 0)], (0, 15), 5)])
def _(p, y, st):
    D, t1, t2, t3 = p[1][1], p[1][0], p[2][0], p[3][0]
    r = Q(D, t3 - t2)
    k = lambda v: u(rat(v), "км/ц", "km/h")
    return P("Тэмүүлэн гэрээсээ гарч тосгон хүрээд буцаж ирэв. График түүний гэрээсээ хэр хол байгааг харуулна. Буцахдаа цагт хэдэн километр явсан бэ?", "Temuulen went from home to a village and came back. The graph shows the distance from home. How many kilometres per hour did he go on the way back?",
             k(r), [(k(Q(D, t1)), "arith", ("Энэ нь очих замын хурд.", "That is the speed on the way there.")), (k(Q(D, t3)), "arith", ("Бүх хугацаанд хуваажээ. Зөвхөн буцсан хугацааг аваарай.", "This divides by the whole time. Take only the time of the way back.")), (k(Q(D, t3 - t1)), "arith", ("Зогссон хугацааг оруулжээ.", "This includes the time of the stop.")), (k(D), "halfway", ("Энэ нь зам. Хугацаанд нь хуваагаарай.", "That is the distance. Divide it by the time."))],
             (f"Буцах үеийн налалт ${F(f'0 - {D}', f'{t3} - {t2}')} = {rat(-r)}$. Зай багасаж байгаа тул сөрөг. Хурд нь ${rat(r)}$ км/ц.", f"The slope on the way back is ${F(f'0 - {D}', f'{t3} - {t2}')} = {rat(-r)}$. It is negative because the distance gets smaller. The speed is ${rat(r)}$ km/h."),
             ("Гэртээ ойртож байхад график доошилно.", "The graph goes down while he is getting closer to home."), [f"Eq(Rational({D}, {t3}-{t2}), {S(r)})"], fig=trip(p, (0, t3), y, st))


@B.kind("compare", 2, [(75,), (250,), (900,)])
def _(v):
    r = Q(v * 60, 1000)
    return P(f"$s = {v}t$ томьёонд $s$ нь метрээр, $t$ нь минутаар хэмжигдэнэ. $s$-ийг километрээр, $t$-г цагаар хэмжвэл $s = kt$ болно. $k$-г олоорой.", f"In the formula $s = {v}t$, $s$ is in metres and $t$ is in minutes. If $s$ is in kilometres and $t$ is in hours, the formula is $s = kt$. Find $k$.",
             f"${dec(r)}$", [(f"${big(v*60)}$", "halfway", ("Энэ нь нэг цагт явсан метр. Километрт шилжүүлээрэй.", "That is metres in one hour. Change it to kilometres.")), (f"${dec(Q(v, 1000))}$", "halfway", ("Энэ нь нэг минутад явсан километр. Нэг цаг $60$ минуттай.", "That is kilometres in one minute. An hour has $60$ minutes.")), (f"${v}$", "arith", ("Нэгж өөрчлөгдвөл налалтын тоо бас өөрчлөгдөнө.", "When the units change, the number for the slope changes too.")), (f"${dec(r*10)}$", "arith", ("$1$ км нь $1000$ м.", "$1$ km is $1000$ m."))],
             (f"Нэг цагт ${v} \\cdot 60 = {big(v*60)}$ м буюу ${dec(r)}$ км явна. Иймд $k = {dec(r)}$.", f"In one hour it is ${v} \\cdot 60 = {big(v*60)}$ m, which is ${dec(r)}$ km. So $k = {dec(r)}$."),
             ("Нэг цагт хэдэн метр явахыг эхлээд олоорой.", "First find how many metres it is in one hour."), [f"Eq({v}*60/Integer(1000), {S(r)})"])


@B.kind("find-the-mistake", 2, [("9:40", "11:10", Q(3, 2), 36, 126, "11.10 - 9.40"), ("8:45", "11:00", Q(9, 4), 20, 110, "11.00 - 8.45"), ("10:50", "12:05", Q(5, 4), 15, 115, "12.05 - 10.50")])
def _(a, b, h, d1, d2, w):
    x, y = w.split(" - ")
    bad = Q(x) - Q(y)
    r = Q(d2 - d1) / h
    mins = int(h * 60)
    k = lambda v: u(rat(v), "км/ц", "km/h")
    return P(f"Автобус {a} цагт ${d1}$ км-ийн тэмдгийг, {b} цагт ${d2}$ км-ийн тэмдгийг өнгөрөв. Номин хугацааг ${w} = {dec(bad)}$ цаг гэж бодсон нь буруу. Автобусны дундаж хурдыг олоорой.", f"A bus passed the ${d1}$ km mark at {a} and the ${d2}$ km mark at {b}. Nomin worked out the time as ${w} = {dec(bad)}$ hours, which is wrong. Find the average speed of the bus.",
             k(r), [(k(Q(d2 - d1) / bad), "arith", ("Номингийн буруу хугацааг хэрэглэжээ. Нэг цаг $60$ минуттай.", "This uses Nomin's wrong time. An hour has $60$ minutes.")), (k(d2 - d1), "halfway", ("Энэ нь явсан зам. Хугацаанд хуваагаарай.", "That is the distance. Divide it by the time.")), (k(Q(d2) / h), "start-ignored", ("Эхний тэмдгийг хасаагүй байна.", "The first mark was not subtracted.")), (k(Q(d2 - d1, mins)), "arith", ("Энэ нь нэг минутад явсан километр.", "That is kilometres in one minute."))],
             (f"Хугацаа ${mins}$ минут буюу ${dec(h)}$ цаг. $\\frac{{{d2} - {d1}}}{{{dec(h)}}} = {rat(r)}$ км/ц.", f"The time is ${mins}$ minutes, which is ${dec(h)}$ hours. $\\frac{{{d2} - {d1}}}{{{dec(h)}}} = {rat(r)}$ km/h."),
             ("Хооронд нь хэдэн минут өнгөрснийг тоолоорой.", "Count how many minutes passed between the two times."), [f"Eq(({d2}-{d1})/Rational({mins}, 60), {S(r)})"])


@B.kind("figure", 2, [("төмс", "Potatoes", Q(3, 2), (0, 9), (0, 6), [(3, 2), (6, 4)]), ("гурил", "Flour", Q(5, 2), (0, 10), (0, 4), [(5, 2), (10, 4)]), ("будаа", "Rice", Q(4), (0, 12), (0, 3), [(4, 1), (8, 2)])])
def _(mn, en, p, x, y, pts):
    if p == 4:
        pts = [(8, 2), (12, 3)]
    X, Y_ = pts[0]
    fig = tuple(plane(x=x, y=y, data=True, lines=[(1 / p, 0)], points=pts, xLabel=("үнэ, мянган ₮", "cost, thousand ₮")[k], yLabel=("масс, кг", "mass, kg")[k]) for k in (0, 1))
    return P(f"График {mn} худалдаж авахад төлөх үнэ ба массын хамаарлыг харуулна. Нэг килограмм нь хэдэн мянган төгрөг вэ?", f"{en} are sold by mass. The graph shows the cost and the mass. How many thousand tugriks does one kilogram cost?" if en == "Potatoes" else f"{en} is sold by mass. The graph shows the cost and the mass. How many thousand tugriks does one kilogram cost?",
             f"${dec(p)}$", [(n(1 / p), "run-over-rise", ("Энэ нь шулууны налалт буюу мянган төгрөгт ногдох килограмм. Асуулт эсрэгээр нь асууж байна.", "That is the slope of the line: kilograms for a thousand tugriks. The question asks the other way round.")), (n(X), "halfway", (f"Энэ нь ${Y_}$ кг-ийн үнэ.", f"That is the cost of ${Y_}$ kg.")), (n(X - Y_), "arith", ("Үнийг массад хуваана, хасахгүй.", "Divide the cost by the mass. Do not subtract.")), (n(X + Y_), "arith", ("Үнийг массад хуваана, нэмэхгүй.", "Divide the cost by the mass. Do not add."))],
             (f"${Y_}$ кг нь ${X}$ мянган төгрөг. ${F(X, Y_)} = {dec(p)}$ мянган төгрөг.", f"${Y_}$ kg cost ${X}$ thousand tugriks. ${F(X, Y_)} = {dec(p)}$ thousand tugriks."),
             ("Хэвтээ тэнхлэг юуг, босоо тэнхлэг юуг заахыг уншаарай.", "Read what the horizontal axis shows and what the vertical axis shows."), [f"Eq(Rational({X}, {Y_}), {S(p)})", f"Eq(Rational({pts[1][0]}, {pts[1][1]}), {S(p)})"], fig=fig)


@B.kind("multi-step", 3, [([(0, 0), (1, 60), (2, 60), (5, 210)], (0, 210), 30), ([(0, 0), (2, 80), (4, 80), (5, 140)], (0, 140), 20), ([(0, 0), (3, 180), (4, 180), (6, 330)], (0, 330), 30)])
def _(p, y, st):
    D, T = p[3][1], p[3][0]
    stop = p[2][0] - p[1][0]
    v1, v2 = Q(p[1][1], p[1][0]), Q(D - p[2][1], T - p[2][0])
    k = lambda v: u(rat(v), "км/ц", "km/h")
    return P(f"График машины явсан замыг харуулна. Замдаа нэг удаа зогссон. Зогссон хугацааг оруулаад эхний ${T}$ цагийн дундаж хурдыг олоорой.", f"The graph shows the distance a car has gone. It stopped once on the way. Find the average speed over the first ${T}$ hours, with the stop included.",
             k(Q(D, T)), [(k((v1 + v2) / 2), "arith", ("Хоёр хурдны дунджийг авчээ. Нийт замыг нийт хугацаанд хуваана.", "This averages the two speeds. Divide the total distance by the total time.")), (k(Q(D, T - stop)), "arith", ("Зогссон хугацааг хасжээ. Асуултад түүнийг оруулахыг хэлсэн.", "The stop was left out, but the question includes it.")), (k(v2), "halfway", ("Энэ нь зөвхөн сүүлийн хэсгийн хурд.", "That is the speed of the last part only.")), (k(v1), "halfway", ("Энэ нь зөвхөн эхний хэсгийн хурд.", "That is the speed of the first part only."))],
             (f"${T}$ цагт ${D}$ км явсан: ${F(D, T)} = {rat(Q(D, T))}$ км/ц. Энэ нь графикийн эхний ба сүүлийн цэгийг холбосон шулууны налалт.", f"It went ${D}$ km in ${T}$ hours: ${F(D, T)} = {rat(Q(D, T))}$ km/h. This is the slope of the line that joins the first and the last point of the graph."),
             ("Зөвхөн эхний ба сүүлийн цэг хэрэгтэй.", "Only the first and the last point matter."), [f"Eq(Rational({D}, {T}), {S(Q(D, T))})"], fig=trip(p, (0, T), y, st))


REP = [([(1, 24), (3, 52), (6, 94)], (12, 5), [(0, 10), (2, 40)], (0, 70), 10, "BAC"),
       ([(2, 19), (4, 37), (5, 46)], (8, 40), [(0, 20), (5, 50)], (0, 60), 10, "CBA"),
       ([(1, 40), (3, 60), (4, 70)], (16, 5), [(0, 0), (4, 50)], (0, 70), 10, "ACB")]


@B.kind("compare", 3, [0, 1, 2])
def _(i):
    T, (m, b), g, y, st, good = REP[i]
    s = {"A": Q(T[1][1] - T[0][1], T[1][0] - T[0][0]), "B": Q(m), "C": Q(g[1][1] - g[0][1], g[1][0] - g[0][0])}
    assert good == "".join(sorted("ABC", key=lambda c: s[c])) and T[2][1] - T[1][1] == s["A"] * (T[2][0] - T[1][0])
    ch = lambda q: "$" + " < ".join(f"v_{c}" for c in q) + "$"
    tb = table(["$t$, ", ] + [f"${t}$" for t, _d in T], [["$d$"] + [f"${d}$" for _t, d in T]]).replace("$t$, ", "$t$")
    fig = plane(x=(0, 5), y=y, yStep=st, data=True, xLabel="t", yLabel="d", lines=[(s["C"], g[0][1])], points=g)
    return P(f"Гурван дугуйчин жигд хурдтай явна. $t$ нь цаг, $d$ нь замын эхнээс хэмжсэн километр. $A$-гийн зам хүснэгтэд, $B$-гийнх $d = {lin(m, b, 't')}$, $C$-гийнх графикт байна.{tb}Хурдыг нь $v_A$, $v_B$, $v_C$ гэж тэмдэглээд, $<$ тэмдгээр холбож, багаас их рүү бичээрэй.", f"Three cyclists ride at steady speeds. $t$ is in hours and $d$ is in kilometres from the start of the road. The table is for $A$, the formula $d = {lin(m, b, 't')}$ is for $B$ and the graph is for $C$.{tb}Call the speeds $v_A$, $v_B$ and $v_C$. Write them from least to greatest, joined with $<$.",
             ch(good), [(ch(good[::-1]), "arith", ("Дараалал эсрэгээрээ байна.", "The order is reversed.")), (ch(good[1] + good[0] + good[2]), "arith", ("Эхний хоёр хурдыг дахин бодоорой.", "Work out the first two speeds again.")), (ch(good[0] + good[2] + good[1]), "arith", ("Сүүлийн хоёр хурдыг дахин бодоорой.", "Work out the last two speeds again.")), (ch(good[1] + good[2] + good[0]), "arith")],
             (f"$v_A = {F(f'{T[1][1]} - {T[0][1]}', f'{T[1][0]} - {T[0][0]}')} = {rat(s['A'])}$, $v_B = {m}$, $v_C = {F(f'{g[1][1]} - {g[0][1]}', f'{g[1][0]} - {g[0][0]}')} = {dec(s['C'])}$. Иймд {ch(good)}.", f"$v_A = {F(f'{T[1][1]} - {T[0][1]}', f'{T[1][0]} - {T[0][0]}')} = {rat(s['A'])}$, $v_B = {m}$, $v_C = {F(f'{g[1][1]} - {g[0][1]}', f'{g[1][0]} - {g[0][0]}')} = {dec(s['C'])}$. So {ch(good)}."),
             ("Хурд бол налалт. Хаанаас эхэлсэн нь хамаагүй.", "Speed is the slope. Where each one started does not matter."), [f"{S(s[good[0]])} < {S(s[good[1]])}", f"{S(s[good[1]])} < {S(s[good[2]])}"], fig=fig)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("y = mx + b хэлбэр", "The form y = mx + b"),
         ("$m$ нь налалт, $b$ нь шулуун $y$ тэнхлэгийг огтлох өндөр.", "$m$ is the slope and $b$ is the height at which the line crosses the $y$-axis."),
         ("$m$ ба $b$-г уншиж, тэдгээрийг өөрчлөхөд юу болохыг хэлэх.", "Read $m$ and $b$ and say what happens when they change."),
         ("Эхлээд $y = mx + b$ хэлбэрт оруулна. Бутархайг гишүүн тус бүрт нь хуваана.", "First bring it to the form $y = mx + b$. Divide a fraction term by term."))


@C.kind("stripped-drill", 1, [("6 - 5x", 2, -5, 6), ("8 - 3x", 4, -3, 8), ("x - 10", 5, 1, -10)])
def _(t, k, a, c):
    w = lambda m, b: f"$({rat(m)},\\ {rat(b)})$"
    m, b = Q(a, k), Q(c, k)
    return P(f"$y = {F(t, k)}$ шулууны тэгшитгэлийг $y = mx + b$ хэлбэрт оруулаарай. $m$ ба $b$-г $(m,\\ b)$ гэсэн эрэмбэлсэн хосоор бичээрэй.", f"Bring the equation of the line $y = {F(t, k)}$ to the form $y = mx + b$. Write $m$ and $b$ as the ordered pair $(m,\\ b)$.",
             w(m, b), [(w(b, m), "swap-m-b"), (w(m, c), "arith", (f"Сул гишүүнийг {W(k, 'dat')} хуваагаагүй байна.", f"The constant term was not divided by ${k}$.")), (w(a, b), "arith", (f"$x$-ийн коэффициентийг {W(k, 'dat')} хуваагаагүй байна.", f"The coefficient of $x$ was not divided by ${k}$.")), (w(-m, b), "slope-sign")],
             (f"${F(t, k)} = {lin(m, b)}$, иймд $m = {rat(m)}$, $b = {rat(b)}$.", f"${F(t, k)} = {lin(m, b)}$, so $m = {rat(m)}$ and $b = {rat(b)}$."),
             ("Хүртвэрийн гишүүн бүрийг хуваарьт хуваагаарай.", "Divide each term of the numerator by the denominator."), [f"Eq(expand(({a}*x+({c}))/{k}), {S(m)}*x+({S(b)}))"])


@C.kind("figure", 1, [((2, -3), (-1, 4)), ((Q(-1, 2), -1), (1, 3)), ((Q(3, 2), 2), (-1, -3))])
def _(p, q):
    (m, b), (k, c) = p, q
    return P("Гурав дахь шулуун зурагт байгаа $p$ шулуунтай ижил налалттай, харин $y$ тэнхлэгийг $q$ шулуунтай нэг цэгт огтолно. Тэгшитгэлийг нь $y = mx + b$ хэлбэрээр бичээрэй.", "A third line has the same slope as line $p$ in the figure and crosses the $y$-axis at the same point as line $q$. Write its equation in the form $y = mx + b$.",
             Y(m, c), [(Y(k, b), "swap-m-b", ("$p$ ба $q$-гийн үүргийг сольжээ.", "The roles of $p$ and $q$ are swapped.")), (Y(m, b), "arith", ("Энэ нь $p$ шулуун өөрөө.", "That is line $p$ itself.")), (Y(k, c), "arith", ("Энэ нь $q$ шулуун өөрөө.", "That is line $q$ itself.")), (Y(-Q(m), c), "slope-sign")],
             (f"$p$-гийн налалт ${rat(m)}$. $q$ шулуун $y$ тэнхлэгийг ${pt(0, c)}$ цэгт огтолно. Иймд {Y(m, c)}.", f"The slope of $p$ is ${rat(m)}$. Line $q$ crosses the $y$-axis at ${pt(0, c)}$. So {Y(m, c)}."),
             ("$p$-ээс $m$-ийг, $q$-ээс $b$-г уншаарай.", "Read $m$ from $p$ and $b$ from $q$."), [f"Eq({S(m)}*0+({c}), {S(k)}*0+({c}))", f"Ne({b}, {c})"], fig=plane(lines=[(m, b, "p"), (k, c, "q")]))


@C.kind("reverse", 2, [(Q(-2, 5), 7, 6), (Q(3, 4), -1, -9), (Q(-3, 2), 4, -6)])
def _(m, b, d):
    r = Q(d) / m
    up = d > 0
    return P(f"{Y(m, b)} шулуун дээр цэг хөдөлж, $y$ координат нь {W(abs(d), 'ins')} {'ихсэв' if up else 'багасав'}. $x$ координат нь хэдээр өөрчлөгдсөн бэ? Ихэссэн бол эерэг, багассан бол сөрөг тоогоор бичээрэй.", f"A point moves along the line {Y(m, b)} and its $y$-coordinate {'grows' if up else 'drops'} by ${abs(d)}$. By how much does its $x$-coordinate change? Write a positive number if it grows and a negative number if it drops.",
             n(r), [(n(-r), "slope-sign", ("Тэмдэг эсрэг байна. Шулуун баруун тийш өсөх үү, буурах уу?", "The sign is wrong. Does the line go up or down to the right?")), (n(m * d), "run-over-rise", ("Налалтаар үржүүлжээ. $y$-ийн өөрчлөлтийг мэдэж байгаа тул хуваана.", "This multiplies by the slope. The change in $y$ is known, so divide.")), (n((Q(d) - b) / m), "arith", ("$b$ нь өөрчлөлтөд нөлөөлөхгүй.", "$b$ plays no part in a change."))],
             (f"$m = \\frac{{\\Delta y}}{{\\Delta x}}$ тул $\\Delta x = {d} \\cdot {br(1 / m)} = {rat(r)}$. Энд $\\Delta$ нь өөрчлөлтийг заана.", f"$m = \\frac{{\\Delta y}}{{\\Delta x}}$, so $\\Delta x = {d} \\cdot {br(1 / m)} = {rat(r)}$. Here $\\Delta$ means the change."),
             ("Налалт нь $y$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваасан тоо.", "Slope is the change in $y$ divided by the change in $x$."), [f"Eq({S(m)}*({S(r)}), {d})"])


QUAD = [("II", ">", "<"), ("I", "<", "<"), ("IV", ">", ">")]


@C.kind("explain", 3, [0, 1, 2])
def _(i):
    q, s, t = QUAD[i]
    o = {"<": ">", ">": "<"}
    w = lambda a, b: f"$m {a} 0,\\ b {b} 0$"
    end = {">": ("баруун тийш өснө", "goes up to the right"), "<": ("баруун тийш буурна", "goes down to the right")}[s]
    pos = {">": ("дээгүүр", "above"), "<": ("доогуур", "below")}[t]
    return P(f"$y = mx + b$ шулуун координатын хавтгайн ${q}$ мөчийг дайрахгүй. Шулуун хэвтээ биш, координатын эхийг дайрахгүй. $m$ ба $b$ тус бүрийг тэгтэй жишиж, тэнцэтгэл бишээр бичээрэй.", f"The line $y = mx + b$ does not pass through quadrant ${q}$. It is not horizontal and does not pass through the origin. Compare each of $m$ and $b$ with zero and write two inequalities.",
             w(s, t), [(w(o[s], t), "slope-sign"), (w(s, o[t]), "b-sign", ("$b$-гийн тэмдгийг дахин бодоорой. Шулуун $y$ тэнхлэгийг хаана огтлох вэ?", "Think about the sign of $b$ again. Where does the line cross the $y$-axis?")), (w(o[s], o[t]), "arith", ("Хоёр тэмдэг хоёулаа эсрэг байна. Тоймлон зураад үзээрэй.", "Both signs are the wrong way. Make a sketch."))],
             (f"Ийм шулуун {end[0]}, $y$ тэнхлэгийг координатын эхээс {pos[0]} огтолно. Иймд $m {s} 0$, $b {t} 0$.", f"Such a line {end[1]} and crosses the $y$-axis {pos[1]} the origin. So $m {s} 0$ and $b {t} 0$."),
             ("Боломжит дөрвөн тохиолдлыг тоймлон зураарай.", "Sketch the four possible cases."),
             # a sample line with these signs has no point in the quadrant: its value at the corner of the quadrant and its slope point away
             [f"Max({', '.join(str((1 if s == '>' else -1) * k - 1) for k in (range(-9, 1) if q == 'II' else range(0, 10)))}) < 0" if t == "<" else f"Min({', '.join(str(k + 1) for k in range(0, 10))}) > 0"])


SC = [(6, 2, 1), (-4, 1, 3), (10, 5, 2)]


@C.kind("reverse", 3, [0, 1, 2])
def _(i):
    x0, km, kb = SC[i]
    r = Q(x0 * kb, km)
    ch = [("$m$-ийг $2$ дахин ихэсгэж, $b$-г хэвээр үлдээв", "$m$ is made $2$ times as large and $b$ stays the same"), ("$b$-г $3$ дахин ихэсгэж, $m$-ийг хэвээр үлдээв", "$b$ is made $3$ times as large and $m$ stays the same"), ("$m$-ийг $5$ дахин, $b$-г $2$ дахин ихэсгэв", "$m$ is made $5$ times and $b$ is made $2$ times as large")][i]
    wr = [[(12, "arith", ("Эсрэгээр нь өөрчилжээ. $m$ нь $-\\frac{b}{m}$-ийн хуваарьт байна.", "This changes it the other way. $m$ is in the denominator of $-\\frac{b}{m}$.")), (6, "arith", ("Налалт өөрчлөгдвөл энэ цэг хөдөлнө. Хэвээр үлдэх нь $y$ тэнхлэг дээрх цэг.", "This point moves when the slope changes. The point on the $y$-axis stays.")), (8, "arith", ("Үржүүлэхийн оронд нэмжээ.", "This adds instead of multiplying."))],
          [(Q(-4, 3), "arith", ("Эсрэгээр нь өөрчилжээ. $b$ нь $-\\frac{b}{m}$-ийн хүртвэрт байна.", "This changes it the other way. $b$ is in the numerator of $-\\frac{b}{m}$.")), (12, "slope-sign", ("Тэмдэг нь өөрчлөгдөхгүй.", "The sign does not change.")), (-4, "arith", ("$b$ өөрчлөгдвөл шулуун бүхэлдээ шилжинэ.", "When $b$ changes, the whole line moves."))],
          [(25, "run-over-rise", ("$m$ ба $b$-гийн үүргийг сольжээ.", "The roles of $m$ and $b$ are swapped.")), (100, "arith", ("Хоёр тоогоор хоёулангаар нь үржүүлжээ. $m$ нь $-\\frac{b}{m}$-ийн хуваарьт байна.", "This multiplies by both numbers. $m$ is in the denominator of $-\\frac{b}{m}$.")), (2, "halfway", ("$b$-гийн өөрчлөлтийг тооцоогүй байна.", "The change of $b$ is left out."))]][i]
    return P(f"$y = mx + b$ шулуун $x$ тэнхлэгийг $x = {x0}$ цэгт огтолно. {ch[0]}. Шинэ шулуун $x$ тэнхлэгийг $x$-ийн ямар утганд огтлох вэ?", f"The line $y = mx + b$ crosses the $x$-axis at $x = {x0}$. Then {ch[1]}. At what value of $x$ does the new line cross the $x$-axis?",
             n(r), [(n(w[0]), *w[1:]) for w in wr],
             (f"$mx + b = 0$ үед $x = -\\frac{{b}}{{m}} = {x0}$. Шинэ утга нь ${x0} \\cdot {rat(Q(kb, km))} = {rat(r)}$.", f"When $mx + b = 0$, $x = -\\frac{{b}}{{m}} = {x0}$. The new value is ${x0} \\cdot {rat(Q(kb, km))} = {rat(r)}$."),
             ("$x$ тэнхлэгийг огтлох утгыг $m$, $b$-гээр илэрхийлээрэй.", "Write the crossing value in terms of $m$ and $b$."), [f"Eq(simplify(-({kb}*(-m*({x0})))/({km}*m)), {S(r)})"])


@C.kind("figure", 3, [(2, -3, (3, 9), (0, 16), 1, (4, 5), (6, 9)), (Q(-1, 2), 8, (4, 10), (0, 8), 1, (6, 5), (10, 3)), (Q(3, 2), 1, (2, 8), (0, 14), 1, (4, 7), (6, 10))])
def _(m, b, x, y, st, p, q):
    m = Q(m)
    assert m * p[0] + b == p[1] and m * q[0] + b == q[1]
    e = m * x[0] + b
    return P(f"Зурагт шулууны зөвхөн нэг хэсэг, $x = {x[0]}$-{W(x[0], 'abl').rsplit('-', 1)[1]} баруун тийш харагдана. Энэ шулуун $y$ тэнхлэгийг $y$-ийн ямар утганд огтлох вэ?", f"The figure shows only a part of a line, to the right of $x = {x[0]}$. At what value of $y$ does this line cross the $y$-axis?",
             n(b), [(n(e), "arith", (f"Энэ нь зургийн зүүн зах дахь утга. Тэнд $x = {x[0]}$, харин $y$ тэнхлэг дээр $x = 0$.", f"That is the value at the left edge of the figure. There $x = {x[0]}$, but on the $y$-axis $x = 0$.")), (n(p[1] + m * p[0]), "slope-sign", ("$0$ руу буцахдаа буруу чиглэлд явжээ.", "Going back to $0$, this moves the wrong way.")), (n(-b), "b-sign"), (n(p[1]), "point-as-b")],
             (f"${pt(*p)}$ ба ${pt(*q)}$ цэгээс $m = {rat(m)}$. $b = {rat(p[1])} - {br(m)} \\cdot {p[0]} = {rat(b)}$.", f"The points ${pt(*p)}$ and ${pt(*q)}$ give $m = {rat(m)}$. $b = {rat(p[1])} - {br(m)} \\cdot {p[0]} = {rat(b)}$."),
             ("Хэвтээ тэнхлэг хэдээс эхэлж байгааг хараарай.", "Look at the number where the horizontal axis starts."), [f"Eq({S(m)}*{p[0]}+({b}), {p[1]})", f"Eq({S(m)}*{q[0]}+({b}), {q[1]})"],
             fig=plane(x=x, y=y, yStep=st, data=True, xLabel="x", yLabel="y", lines=[(m, b)], points=[p, q]))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Цэг ба налалтаар бичсэн тэгшитгэл", "A line from a point and a slope"),
         ("Нэг цэг ба налалт мэдвэл $y - y_1 = m(x - x_1)$ гэж шууд бичнэ.", "With one point and the slope you can write $y - y_1 = m(x - x_1)$ at once."),
         ("Мэдэж байгаа цэгээс эхлэн шулууны тэгшитгэл бичиж хэрэглэх.", "Write and use the equation of a line starting from a known point."),
         ("Координатыг хасна. Хаалтыг задалсны дараа цэгээ буцааж орлуулж шалгана.", "Subtract the coordinates. After expanding, put the point back in to check."))


@D.kind("stripped-drill", 1, [(-2, 7, 3), (4, -1, -2), (-3, -5, Q(1, 2))])
def _(x, y, m):
    w = lambda a, b, k=m: f"${ps(k, a, b)}$"
    return P(f"${pt(x, y)}$ цэгийг дайрсан, налалт нь ${rat(m)}$ байх шулууны тэгшитгэлийг $y - y_1 = m(x - x_1)$ хэлбэрээр бичээрэй. Хаалтыг бүү задлаарай.", f"Write the equation of the line through ${pt(x, y)}$ with slope ${rat(m)}$ in the form $y - y_1 = m(x - x_1)$. Do not expand the bracket.",
             w(x, y), [(w(-x, y), "point-sign", ("$x$ координатын тэмдгийг алджээ. Томьёонд $x_1$-ийг хасна.", "The sign of the $x$-coordinate is wrong. The formula subtracts $x_1$.")), (w(x, -y), "point-sign", ("$y$ координатын тэмдгийг алджээ. Томьёонд $y_1$-ийг хасна.", "The sign of the $y$-coordinate is wrong. The formula subtracts $y_1$.")), (w(-x, -y), "point-sign"), (w(y, x), "axes-swapped", ("$x_1$ ба $y_1$-ийг сольжээ.", "$x_1$ and $y_1$ are swapped."))],
             (f"$x_1 = {x}$, $y_1 = {y}$ гэж орлуулна: ${ps(m, x, y)}$.", f"Put in $x_1 = {x}$ and $y_1 = {y}$: ${ps(m, x, y)}$."),
             ("Сөрөг тоог хасвал юу болох вэ?", "What happens when you subtract a negative number?"), [f"Eq({S(m)}*(({x})-({x})), ({y})-({y}))", f"Eq({y}+{S(m)}*(0-({x})), {S(Q(y) - Q(m) * x)})"])


@D.kind("reverse", 2, [(1, 2, 3, 4), (-2, 5, -2, 3), (4, -1, Q(1, 2), -2)])
def _(x, y, m, x2):
    a = y + m * (x2 - x)
    second = f"y - a = {rat(m)}(x {sg(-x2)})"
    return P(f"Номин ${ps(m, x, y)}$, Сүхээ ${second}$ гэж бичжээ. Хоёр тэгшитгэл нэг шулууныг заана. $a$-г олоорой.", f"Nomin wrote ${ps(m, x, y)}$ and Sukhee wrote ${second}$. Both equations describe the same line. Find $a$.",
             n(a), [(n(y), "arith", ("Хоёр хүн өөр цэг авсан. $y$ координат нь бас өөр.", "They used different points, so the $y$-coordinates differ too.")), (n(-a), "b-sign", ("Тэгшитгэлд $a$-г хассан байгааг анхаараарай.", "Notice that $a$ is subtracted in the equation.")), (n(y + (x2 - x)), "arith", ("$x$-ийн өөрчлөлтийг налалтаар үржүүлээгүй байна.", "The change in $x$ was not multiplied by the slope.")), (n(y - m * (x2 - x)), "slope-sign")],
             (f"Сүхээгийн цэгт $x = {x2}$. Номингийн тэгшитгэлд орлуулбал $a = {y} + {br(Q(m))} \\cdot ({x2} {sg(-x)}) = {rat(a)}$.", f"Sukhee's point has $x = {x2}$. Nomin's equation gives $a = {y} + {br(Q(m))} \\cdot ({x2} {sg(-x)}) = {rat(a)}$."),
             (f"$(x_1,\\ y_1)$ цэг өөрөө шулуун дээр байна. $x = {x2}$ үед $y$ хэд вэ?", f"The point $(x_1,\\ y_1)$ is itself on the line. What is $y$ when $x = {x2}$?"), [f"Eq(({S(a)})-({y}), {S(m)}*(({x2})-({x})))"])


@D.kind("figure", 2, [((-3, -1), (1, 5)), ((-2, 3), (3, -1)), ((-1, -2), (4, 4))])
def _(a, b):
    m = Q(b[1] - a[1], b[0] - a[0])
    r = a[0] - a[1] / m
    c = a[1] - m * a[0]
    assert a[0] < r < b[0] and a[1] * b[1] < 0
    return P("$AB$ хэрчим $x$ тэнхлэгийг $x$-ийн ямар утганд огтлох вэ? Яг утгыг бутархайгаар бичээрэй.", "At what value of $x$ does the segment $AB$ cross the $x$-axis? Write the exact value as a fraction.",
             n(r), [(n(c), "axes-swapped", ("Энэ нь $y$ тэнхлэгийг огтлох утга.", "That is where it crosses the $y$-axis.")), (n(a[0] - m * a[1]), "run-over-rise", ("$y$-ийн өөрчлөлтийг налалтад хуваана, үржүүлэхгүй.", "Divide the change in $y$ by the slope. Do not multiply.")), (n(-r), "slope-sign", ("Тэмдэг эсрэг байна. Зураг дээр аль талд огтолж байна вэ?", "The sign is wrong. On which side is the crossing in the figure?")), (n(Q(a[0] + b[0], 2)), "arith", ("Энэ нь хэрчмийн дунд цэгийн $x$. Огтлол тэнд биш.", "That is the $x$ of the middle of the segment. The crossing is not there."))],
             (f"$m = {rat(m)}$, $A{pt(*a)}$. $0 {sg(-a[1])} = {rat(m)}(x {sg(-a[0])})$ тэгшитгэлээс $x = {rat(r)}$.", f"$m = {rat(m)}$ and $A{pt(*a)}$. The equation $0 {sg(-a[1])} = {rat(m)}(x {sg(-a[0])})$ gives $x = {rat(r)}$."),
             ("Шулууны тэгшитгэл бичээд $y = 0$ гэж аваарай.", "Write the equation of the line and put $y = 0$."), [f"Eq({S(m)}*({S(r)}-({a[0]}))+({a[1]}), 0)", f"Eq({S(m)}*({b[0]}-({a[0]}))+({a[1]}), {b[1]})"],
             fig=plane(points=[(*a, "A"), (*b, "B")], paths=[[fl(a), fl(b)]]))


CLK = [("Явган аялагч", "A hiker", 11, 14, 4), ("Ачааны машин", "A lorry", 9, 50, 60), ("Дугуйчин", "A cyclist", 10, 27, 12)]


@D.kind("modelling", 3, [0, 1, 2])
def _(i):
    mn, en, t, d, v = CLK[i]
    w = lambda m, b: f"$d = {lin(m, b)}$"
    return P(f"{mn} ${t}$ цагт замын ${d}$ км-ийн тэмдгийг цагт ${v}$ км-ийн жигд хурдтай өнгөрөв. $d$ нь тэмдгийн тоо, $x$ нь цагийн заалт (${t}$ цагт $x = {t}$). $d$-г $d = mx + b$ хэлбэрээр бичээрэй.", f"{en} passed the ${d}$ km mark of a road at ${t}$ o'clock, going at a steady ${v}$ km per hour. $d$ is the number on the mark and $x$ is the time on the clock (at ${t}$ o'clock $x = {t}$). Write $d$ in the form $d = mx + b$.",
             w(v, d - v * t), [(w(v, d), "point-as-b", (f"Энэ томьёо $x = 0$ үед ${d}$ гэж өгнө. Харин ${d}$ км нь $x = {t}$ үеийн утга.", f"This gives ${d}$ at $x = 0$. But ${d}$ km is the value at $x = {t}$.")), (w(v, d + v * t), "point-sign", (f"$x - {t}$ байх ёстой газар нэмжээ.", f"This adds where $x - {t}$ is needed.")), (w(v, v * t - d), "b-sign"), (w(-v, d + v * t), "slope-sign", ("Цаг өнгөрөхөд тэмдгийн тоо ихсэх ёстой.", "The number on the mark must grow with time."))],
             (f"${t}$ цагт ${d}$ км: $d - {d} = {v}(x - {t})$, иймд {w(v, d - v*t)}. Томьёо зөвхөн замд гарснаас хойш утга учиртай.", f"${d}$ km at ${t}$ o'clock: $d - {d} = {v}(x - {t})$, so {w(v, d - v*t)}. The formula makes sense only after the start."),
             (f"${pt(t, d)}$ цэг ба налалтыг мэднэ.", f"You know the point ${pt(t, d)}$ and the slope."), [f"Eq({v}*{t}+({d - v*t}), {d})"])


@D.kind("find-the-mistake", 2, [(-2, 7, -3), (5, -4, 2), (-4, -3, Q(1, 2))])
def _(x, y, m):
    m = Q(m)
    good = y - m * x
    # the slip: one coordinate goes in with the wrong sign
    if y > 0 or m.q != 1:
        ln, bad = f"y {sg(-y)} = {rat(m)}(x {sg(x)})", y + m * x
        msg = (f"$x_1 = {x}$ тул $x - ({x})$ буюу $x + {-x}$ гэж бичих ёстой.", f"$x_1 = {x}$, so it must be $x - ({x})$, that is $x + {-x}$.")
    else:
        ln, bad = f"y {sg(y)} = {rat(m)}(x {sg(-x)})", -y - m * x
        msg = (f"$y_1 = {y}$ тул $y - ({y})$ буюу $y + {-y}$ гэж бичих ёстой.", f"$y_1 = {y}$, so it must be $y - ({y})$, that is $y + {-y}$.")
    third = -good if good not in (0, bad, -bad) else good + 1
    return P(f"Маралд ${pt(x, y)}$ цэгийг дайрсан, налалт нь ${rat(m)}$ байх шулуун хэрэгтэй. Тэр ${ln}$ гэж бичээд {Y(m, bad)} гэж гаргажээ. Алдааг засаж, зөв тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"Maral needs the line through ${pt(x, y)}$ with slope ${rat(m)}$. She wrote ${ln}$ and got {Y(m, bad)}. Correct the mistake and write the right equation in the form $y = mx + b$.",
             Y(m, good), [(Y(m, bad), "point-sign", ("Энэ нь Маралын буруу хариу. Өгсөн цэгийг орлуулж шалгаарай.", "That is Maral's wrong answer. Test it with the given point.")), (Y(m, y), "point-as-b"), (Y(m, third), "b-sign"), (Y(-m, y + m * x), "slope-sign", ("Налалт биш, цэгийн координатын тэмдэг буруу байсан.", "The slope was fine. A coordinate had the wrong sign."))],
             (f"{msg[0]} ${ps(m, x, y)}$ тэгшитгэлээс {Y(m, good)}.", f"{msg[1]} ${ps(m, x, y)}$ gives {Y(m, good)}."),
             ("Маралын шулуун өгсөн цэгийг дайрах эсэхийг шалгаарай.", "Check whether Maral's line passes through the given point."), [f"Eq({S(m)}*({x})+({S(good)}), {y})", f"Ne({S(m)}*({x})+({S(bad)}), {y})"])


@D.kind("figure", 3, [(6, 3, 4), (5, 6, 2), (8, 3, 5)])
def _(H, d, h):
    m = Q(h - H, d)
    r = -H / m
    k = lambda v: u(rat(v), "м", "m")
    fig = tuple(plane(x=(0, d + 1), y=(0, H + 1), data=True, xLabel=("зай, м", "distance, m")[i], yLabel=("өндөр, м", "height, m")[i], points=[(0, H, "L"), (d, h, "F")], paths=[[(0.0, float(H)), (float(d), float(h))], [(float(d), 0.0), (float(d), float(h))]]) for i in (0, 1))
    return P(f"Гэрлийн шонгийн орой $L$-ээс гарсан гэрэл хашааны орой $F$-ийг шүргэж, цааш шулуунаар явж газарт тусна. Шонгийн ёроолоос хэдэн метрийн зайд тусах вэ?", f"Light from the lamp $L$ at the top of a post just passes the top $F$ of a fence and goes on in a straight line to the ground. How many metres from the foot of the post does it reach the ground?",
             k(r), [(k(r - d), "halfway", ("Энэ нь хашаанаас хэмжсэн зай. Шонгоос хэмжээрэй.", "That is measured from the fence. Measure from the post.")), (k(d + h), "arith", ("Хашааны өндрийг зайтай нь нэмжээ. Гэрлийн шулууны налалтыг олоорой.", "This adds the height of the fence to the distance. Find the slope of the light ray.")), (k(2 * d), "arith", ("Гэрэл хашаа хүртэл хэр их доошилсныг тооцоогүй байна.", "This does not use how far the light drops by the fence.")), (k(Q(H * d, h)), "arith", ("Гэрэл хашаа хүртэл хэдэн метр доошилсныг олоод налалтыг бодоорой.", "Find how many metres the light drops by the fence, then the slope."))],
             (f"$m = {F(f'{h} - {H}', d)} = {rat(m)}$, иймд {Y(m, H)}. $y = 0$ үед $x = {rat(r)}$.", f"$m = {F(f'{h} - {H}', d)} = {rat(m)}$, so {Y(m, H)}. When $y = 0$, $x = {rat(r)}$."),
             ("$L$ ба $F$ цэгийг дайрсан шулууны тэгшитгэлийг бичээрэй.", "Write the equation of the line through $L$ and $F$."), [f"Eq({S(m)}*{S(r)}+{H}, 0)", f"Eq({S(m)}*{d}+{H}, {h})"], fig=fig)


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Стандарт хэлбэр ба тэнхлэгийн огтлол", "Standard form and intercepts"),
         ("$ax + by = c$ хэлбэрээс тэнхлэгүүдийг огтлох цэгийг шууд олно, налалтыг биш.", "The form $ax + by = c$ shows the intercepts at once, not the slope."),
         ("$ax + by = c$ хэлбэрийг уншиж, графикаас бичиж, коэффициентийг нь олох.", "Read the form $ax + by = c$, write it from a graph and find its coefficients."),
         ("$y = 0$ гэвэл $x$ тэнхлэгийн огтлол, $x = 0$ гэвэл $y$ тэнхлэгийн огтлол гарна.", "Put $y = 0$ for the $x$-intercept and $x = 0$ for the $y$-intercept."))


@E.kind("stripped-drill", 1, [(3, -4, 24), (-2, 5, 20), (5, 3, -30)])
def _(a, b, c):
    p, q = Q(c, a), Q(c, b)
    w = lambda s, t: f"$({rat(s)},\\ {rat(t)})$"
    return P(f"${std(a, b, c)}$ шулуун $x$ тэнхлэгийг $x = p$, $y$ тэнхлэгийг $y = q$ үед огтолно. $(p,\\ q)$ эрэмбэлсэн хосыг бичээрэй.", f"The line ${std(a, b, c)}$ crosses the $x$-axis at $x = p$ and the $y$-axis at $y = q$. Write the ordered pair $(p,\\ q)$.",
             w(p, q), [(w(q, p), "axes-swapped"), (w(-p, -q), "b-sign", ("Хоёр тэмдэг хоёулаа эсрэг байна.", "Both signs are the wrong way.")), (w(p, -q), "b-sign", ("$q$-гийн тэмдгийг алджээ.", "The sign of $q$ is wrong.")), (w(a, b), "arith", ("Эдгээр нь коэффициентүүд. $y = 0$ гэж аваад $x$-ийг олоорой.", "Those are the coefficients. Put $y = 0$ and find $x$."))],
             (f"$y = 0$: ${rat(a)}x = {c}$, $p = {rat(p)}$. $x = 0$: ${rat(b)}y = {c}$, $q = {rat(q)}$.",) * 2,
             ("Нэг хувьсагчийг тэг гэж аваад нөгөөг нь олоорой.", "Make one variable zero and find the other."), [f"Eq({a}*({S(p)}), {c})", f"Eq({b}*({S(q)}), {c})"])


@E.kind("figure", 2, [(4, 3, 3, 4, 12), (-5, 2, 2, -5, -10), (3, -4, 4, -3, 12)])
def _(p, q, a, b, c):
    w = lambda *t: f"${std(*t)}$"
    assert a * p == c and b * q == c
    return P("Зурагт байгаа шулууны тэгшитгэлийг $ax + by = c$ хэлбэрээр бичээрэй. $a$, $b$, $c$ нь $1$-ээс өөр ерөнхий хуваагчгүй бүхэл тоо, $a > 0$ байна.", "Write the equation of the line in the figure in the form $ax + by = c$, where $a$, $b$ and $c$ are integers with no common factor other than $1$ and $a > 0$.",
             w(a, b, c), [(w(abs(b), a if b > 0 else -a, c), "axes-swapped", ("$a$ ба $b$-г сольжээ. $x$ тэнхлэгийн огтлолыг орлуулж шалгаарай.", "$a$ and $b$ are swapped. Test it with the $x$-intercept.")), (w(a, -b, c), "slope-sign"), (w(a, b, -c), "b-sign"), (w(a, b, 1), "arith", ("$c$ буруу байна. Огтлолын цэгийг орлуулаарай.", "$c$ is wrong. Put in one of the intercepts."))],
             (f"Огтлолын цэгүүд ${pt(p, 0)}$, ${pt(0, q)}$. ${std(a, b, c)}$ тэгшитгэлд $y = 0$ гэвэл $x = {p}$, $x = 0$ гэвэл $y = {q}$.", f"The intercepts are ${pt(p, 0)}$ and ${pt(0, q)}$. In ${std(a, b, c)}$, $y = 0$ gives $x = {p}$ and $x = 0$ gives $y = {q}$."),
             ("$c$ нь хоёр огтлолын координатад хоёуланд нь хуваагддаг тоо байх нь тохиромжтой.", "It helps to take for $c$ a number that both intercepts divide."), [f"Eq({a}*({p})+({b})*0, {c})", f"Eq({b}*({q}), {c})", f"Eq(gcd(gcd({a}, {b}), {c}), 1)"], fig=plane(lines=[(Q(-q, p), q)], points=[(p, 0), (0, q)]))


@E.kind("modelling", 2, [(6000, 4000, 48000), (8000, 5000, 80000), (9000, 6000, 90000)])
def _(a, b, c):
    p, q = c // a, c // b
    return P(f"Музейд $x$ том хүн, $y$ хүүхэд орж, нийт ${std(a, b, c)}$ төгрөг төлжээ. Энэ мөнгөөр зөвхөн хүүхэд орвол, зөвхөн том хүн орсноос хэдэн хүнээр олон орох вэ?", f"$x$ adults and $y$ children enter a museum and pay ${std(a, b, c)}$ tugriks in all. With this money, how many more people can enter if only children go than if only adults go?",
             n(q - p), [(n(q), "halfway", ("Энэ нь зөвхөн хүүхэд орох үеийн хүний тоо.", "That is the number of people if only children go.")), (n(p), "halfway", ("Энэ нь зөвхөн том хүн орох үеийн хүний тоо.", "That is the number of people if only adults go.")), (n(p + q), "arith", ("Хоёр тоог нэмжээ. «Хэдээр олон» гэвэл хасна.", "This adds the two numbers. “How many more” asks for a difference.")), (n((a - b) // 1000), "arith", ("Энэ нь үнийн зөрүү, мянган төгрөгөөр.", "That is the difference of the prices, in thousands."))],
             (f"$x = 0$ үед $y = {q}$, $y = 0$ үед $x = {p}$. Зөрүү нь ${q} - {p} = {q - p}$.", f"$x = 0$ gives $y = {q}$ and $y = 0$ gives $x = {p}$. The difference is ${q} - {p} = {q - p}$."),
             ("«Зөвхөн хүүхэд» гэвэл $x$ хэд вэ?", "What is $x$ if only children go?"), [f"Eq({b}*{q}, {c})", f"Eq({a}*{p}, {c})", f"Eq({c}/Integer({b}) - {c}/Integer({a}), {q-p})"])


@E.kind("reverse", 3, [(3, 4, 14), (2, 5, 21), (3, -2, -4)])
def _(a, b, s):
    f = Q(1, a) + Q(1, b)
    c = s / f
    left = std(a, b, 0).split(" = ")[0]
    return P(f"${left} = c$ шулуун $x$ тэнхлэгийг $x = p$, $y$ тэнхлэгийг $y = q$ үед огтолно. $p + q = {s}$ бол $c$-г олоорой.", f"The line ${left} = c$ crosses the $x$-axis at $x = p$ and the $y$-axis at $y = q$. If $p + q = {s}$, find $c$.",
             n(c), [*([] if a + b == 1 else [(n(s * (a + b)), "arith", (f"$p + q$-г коэффициентүүдийн нийлбэрээр үржүүлжээ. $p = \\frac{{c}}{{{a}}}$ гэж бичээд үзээрэй.", f"This multiplies $p + q$ by the sum of the coefficients. Write $p = \\frac{{c}}{{{a}}}$."))]), (n(s), "arith", ("$c$ нь огтлолуудын нийлбэр биш.", "$c$ is not the sum of the intercepts.")), (n(c / a), "halfway", ("Энэ нь $p$. $c$-г олоорой.", "That is $p$. Find $c$.")), (n(c / b), "halfway", ("Энэ нь $q$. $c$-г олоорой.", "That is $q$. Find $c$."))],
             (f"$p = \\frac{{c}}{{{a}}}$, $q = {'-' if b < 0 else ''}\\frac{{c}}{{{abs(b)}}}$. $\\frac{{c}}{{{a}}} {'-' if b < 0 else '+'} \\frac{{c}}{{{abs(b)}}} = {s}$, иймд $c = {rat(c)}$.", f"$p = \\frac{{c}}{{{a}}}$ and $q = {'-' if b < 0 else ''}\\frac{{c}}{{{abs(b)}}}$. $\\frac{{c}}{{{a}}} {'-' if b < 0 else '+'} \\frac{{c}}{{{abs(b)}}} = {s}$, so $c = {rat(c)}$."),
             ("Хоёр огтлолыг $c$-гээр илэрхийлээрэй.", "Write both intercepts in terms of $c$."), [f"Eq({S(c)}/{a} + {S(c)}/({b}), {s})"])


@E.kind("multi-step", 3, [(5, 12, 60), (3, -4, 24), (8, 15, 120)])
def _(a, b, c):
    p, q = c // a, abs(c // b)
    r = sqrt(p * p + q * q)
    return P(f"${std(a, b, c)}$ шулуун $x$ тэнхлэгийг $A$, $y$ тэнхлэгийг $B$ цэгт огтолно. $AB$ хэрчмийн уртыг олоорой.", f"The line ${std(a, b, c)}$ crosses the $x$-axis at $A$ and the $y$-axis at $B$. Find the length of segment $AB$.",
             n(r), [(n(p + q), "arith", ("Хоёр катетыг нэмжээ. Пифагорын теоремыг хэрэглээрэй.", "This adds the two legs. Use the Pythagorean theorem.")), (n(Q(p * q, 2)), "arith", ("Энэ нь тэнхлэгүүдтэй үүсгэсэн гурвалжны талбай.", "That is the area of the triangle formed with the axes.")), (n(r * r), "halfway", ("Энэ нь уртын квадрат. Язгуур гаргаарай.", "That is the square of the length. Take the root.")), (n(abs(p - q)), "arith", ("Хоёр катетыг хасжээ. Пифагорын теоремыг хэрэглээрэй.", "This subtracts the two legs. Use the Pythagorean theorem."))],
             (f"$A({p},\\ 0)$, $B(0,\\ {c // b})$. $AB = \\sqrt{{{p}^2 + {q}^2}} = \\sqrt{{{p*p+q*q}}} = {r}$.",) * 2,
             ("$A$, $B$ ба координатын эх тэгш өнцөгт гурвалжин үүсгэнэ.", "$A$, $B$ and the origin form a right triangle."), [f"Eq(({c}/Integer({a}))**2 + ({c}/Integer({b}))**2, {r}**2)"])


HV = [((1, -3), (1, 1), 8, 0), ((2, 6), (1, -5), 10, 1), ((-1, 4), (3, 6), 12, 0)]


@E.kind("explain", 3, [0, 1, 2])
def _(i):
    A_, B_, c, v = HV[i]
    ka, kb = Q(-A_[1], A_[0]), Q(-B_[1], B_[0])
    r, o = (kb, ka) if v else (ka, kb)
    br_ = lambda t: "4 - k" if t == (-1, 4) else lin(*t, "k")
    st = f"({br_(A_)})x + ({br_(B_)})y = {c}"
    zero = ("y", "x") if v else ("x", "y")
    return P(f"$k$-гийн ямар утганд ${st}$ шулуун {'босоо' if v else 'хэвтээ'} байх вэ?", f"For what value of $k$ is the line ${st}$ {'vertical' if v else 'horizontal'}?",
             n(r), [(n(o), "axes-swapped", (f"Энэ утганд шулуун {'хэвтээ' if v else 'босоо'} болно.", f"For this value the line is {'horizontal' if v else 'vertical'}.")), (n(-r), "b-sign", ("Тэмдгийг алджээ. Орлуулж шалгаарай.", "The sign is wrong. Put it in and check.")), (n(0), "arith", ("$k$ өөрөө биш, коэффициент нь тэг байх ёстой.", "It is the coefficient that must be zero, not $k$ itself.")), (n(-o), "arith")],
             (f"{'Босоо' if v else 'Хэвтээ'} шулууны тэгшитгэлд ${zero[0]}$ байхгүй. ${br_(B_ if v else A_)} = 0$ тул $k = {rat(r)}$. Энэ үед ${zero[1]}$-ийн коэффициент тэг биш.", f"The equation of a {'vertical' if v else 'horizontal'} line has no ${zero[0]}$. ${br_(B_ if v else A_)} = 0$, so $k = {rat(r)}$. The coefficient of ${zero[1]}$ is then not zero."),
             (f"{'Босоо шулуун $x = 3$' if v else 'Хэвтээ шулуун $y = 3$'} гэх мэт тэгшитгэлтэй.", f"A {'vertical line has an equation like $x = 3$' if v else 'horizontal line has an equation like $y = 3$'}."),
             [f"Eq(({(B_ if v else A_)[0]})*({r})+({(B_ if v else A_)[1]}), 0)", f"Ne(({(A_ if v else B_)[0]})*({r})+({(A_ if v else B_)[1]}), 0)"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Параллель ба перпендикуляр шулуун", "Parallel and perpendicular lines"),
          ("Параллель бол налалт тэнцүү. Перпендикуляр бол налалтын үржвэр $-1$.", "Parallel lines have equal slopes. The slopes of perpendicular lines multiply to $-1$."),
          ("Налалтаар шулуунуудын харилцан байрлалыг тогтоож хэрэглэх.", "Use slopes to decide how lines lie and to find new lines."),
          ("Перпендикуляр налалт: бутархайг урвуулж, тэмдгийг нь солино. Үржвэр $-1$ эсэхийг шалгана.", "For a perpendicular slope flip the fraction and change its sign. Check that the product is $-1$."))


@G_.kind("stripped-drill", 1, [(Q(-3, 4),), (Q(5, 2),), (Q(-1, 5),)])
def _(m):
    r = -1 / m
    return P(f"Налалт нь ${dec(m)}$ байх шулуунтай перпендикуляр шулууны налалтыг олоорой. Бүхэл тоо эсвэл энгийн бутархайгаар бичээрэй.", f"Find the slope of a line perpendicular to a line with slope ${dec(m)}$. Write a whole number or a fraction.",
             n(r), [(n(1 / m), "only-flip"), (n(-m), "only-sign"), (n(m), "parallel-taken")],
             (f"${dec(m)} = {rat(m)}$. Урвуулж, тэмдгийг солиход ${rat(r)}$ гарна. Шалгавал ${rat(m)} \\cdot {br(r)} = -1$.", f"${dec(m)} = {rat(m)}$. Flip it and change the sign: ${rat(r)}$. Check: ${rat(m)} \\cdot {br(r)} = -1$."),
             ("Эхлээд энгийн бутархай болгоорой.", "First write it as a fraction."), [f"Eq({S(m)}*({S(r)}), -1)"])


@G_.kind("direct", 1, [("p", "y", 5, -3, 7), ("p", "x", 2, 4, -1), ("l", "x", -6, 5, 2)])
def _(rel, var, c, x, y):
    vert = (var == "y") == (rel == "p")
    e = lambda v, t: f"${v} = {t}$"
    r = e("x", x) if vert else e("y", y)
    pt_ = lambda k: (x, y)[k]
    return P(f"${pt(x, y)}$ цэгийг дайрсан, ${var} = {c}$ шулуунтай {'перпендикуляр' if rel == 'p' else 'параллель'} шулууны тэгшитгэлийг бичээрэй.", f"Write the equation of the line through ${pt(x, y)}$ that is {'perpendicular' if rel == 'p' else 'parallel'} to the line ${var} = {c}$.",
             r, [(e("y", y) if vert else e("x", x), "parallel-taken", ("Энэ шулуун нөгөө чиглэлд байна.", "This line goes in the other direction.")), (e("x", y) if vert else e("y", x), "axes-swapped", ("Нөгөө координатыг нь авчээ.", "This uses the other coordinate.")), (e("y", x) if vert else e("x", y), "axes-swapped", ("Хувьсагч ба координатыг хоёуланг нь дахин шалгаарай.", "Check both the variable and the coordinate again.")), (e(var, c), "arith", ("Энэ нь өгсөн шулуун өөрөө.", "That is the given line itself."))],
             (f"${var} = {c}$ шулуун {'хэвтээ' if var == 'y' else 'босоо'}, иймд олох шулуун {'босоо' if vert else 'хэвтээ'}. Цэгийг дайрах тул {r}.", f"The line ${var} = {c}$ is {'horizontal' if var == 'y' else 'vertical'}, so the new line is {'vertical' if vert else 'horizontal'}. It passes through the point, so {r}."),
             ("Өгсөн шулуун хэвтээ юү, босоо юу?", "Is the given line horizontal or vertical?"), [f"Eq({x if vert else y} - ({x if vert else y}), 0)", f"Ne({c}, {x if var == 'x' else y})"])


REL = {"pp": ("перпендикуляр", "perpendicular"), "pl": ("параллель", "parallel"), "s": ("давхцана", "same line"), "x": ("аль нь ч биш", "neither")}
PAIR = [((2, 3, 6), (3, -2, 5), "pp"), ((4, -6, 10), (-6, 9, -15), "s"), ((5, -2, 8), (-10, 4, 6), "pl")]


@G_.kind("compare", 2, [0, 1, 2])
def _(i):
    p, q, k = PAIR[i]
    m1, m2 = Q(-p[0], p[1]), Q(-q[0], q[1])
    b1, b2 = Q(p[2], p[1]), Q(q[2], q[1])
    assert k == ("pp" if m1 * m2 == -1 else "s" if (m1, b1) == (m2, b2) else "pl" if m1 == m2 else "x")
    fb = {"pp": ("Налалтуудын үржвэр $-1$ эсэхийг шалгаарай.", "Check whether the slopes multiply to $-1$."), "pl": ("$y = mx + b$ хэлбэрт оруулаад, налалт ба $b$ хоёуланг нь жишээрэй.", "Bring both to the form $y = mx + b$, then compare the slopes and $b$."), "s": ("$y = mx + b$ хэлбэрт оруулаад, налалт ба $b$ хоёулаа тэнцүү эсэхийг шалгаарай.", "Bring both to the form $y = mx + b$, then check whether the slopes and $b$ are both equal."), "x": ("Хоёр тэгшитгэлийг $y = mx + b$ хэлбэрт оруулж жишээрэй.", "Bring both equations to the form $y = mx + b$ and compare.")}
    res = {"pp": (f"Налалтуудын үржвэр $-1$ тул перпендикуляр.", f"The slopes multiply to $-1$, so the lines are perpendicular."), "s": ("Налалт ба $b$ хоёулаа тэнцүү тул хоёр шулуун давхцана.", "Both the slope and $b$ are equal, so it is the same line."), "pl": ("Налалт тэнцүү, $b$ өөр тул параллель.", "The slopes are equal and $b$ differs, so the lines are parallel.")}[k]
    return P(f"${std(*p)}$ ба ${std(*q)}$ шулуунууд хэрхэн байрлах вэ? «параллель», «перпендикуляр», «давхцана», «аль нь ч биш» гэсэн хариултын нэгийг бичээрэй.", f"How do the lines ${std(*p)}$ and ${std(*q)}$ lie? Answer with one of these: “parallel”, “perpendicular”, “same line”, “neither”.",
             REL[k], [(REL[o], "arith", fb[o]) for o in ("pl", "pp", "s", "x") if o != k],
             (f"{Y(m1, b1)}, {Y(m2, b2)}. {res[0]}", f"{Y(m1, b1)} and {Y(m2, b2)}. {res[1]}"),
             ("Тэгшитгэл бүрээс $y$-ийг илэрхийлээрэй.", "Solve each equation for $y$."), [f"Eq({S(m1)}*({S(m2)}), -1)" if k == "pp" else f"Eq({S(m1)}, {S(m2)})", f"{'Eq' if k == 's' else 'Ne'}({S(b1)}, {S(b2)})"])


@G_.kind("figure", 2, [(2, -3, 4, 3), (Q(-3, 2), 2, 3, 1), (Q(1, 3), 1, -1, -2)])
def _(m, b, x, y):
    m = Q(m)
    assert m * x + b != y
    k = -1 / m
    r = y - k * x
    f = lambda s: y - s * x
    return P("$P$ цэгийг дайруулж, зурагт байгаа шулуунд перпендикуляр шулуун татав. Энэ шинэ шулуун $y$ тэнхлэгийг $y$-ийн ямар утганд огтлох вэ?", "A new line is drawn through $P$ perpendicular to the line in the figure. At what value of $y$ does the new line cross the $y$-axis?",
             n(r), [(n(f(m)), "parallel-taken"), (n(f(-m)), "only-sign"), (n(f(1 / m)), "only-flip"), (n(b), "arith", ("Энэ нь зурагт байгаа шулууны $b$.", "That is $b$ of the line in the figure."))],
             (f"Зурагт байгаа шулууны налалт ${rat(m)}$, шинэ шулууных ${rat(k)}$. $b = {y} - {br(k)} \\cdot {br(Q(x))} = {rat(r)}$.", f"The slope in the figure is ${rat(m)}$, so the new slope is ${rat(k)}$. $b = {y} - {br(k)} \\cdot {br(Q(x))} = {rat(r)}$."),
             ("Зурагт байгаа шулууны налалтыг эхлээд уншаарай.", "First read the slope of the line in the figure."), [f"Eq({S(m)}*({S(k)}), -1)", f"Eq({S(k)}*({x})+({S(r)}), {y})"], fig=plane(lines=[(m, b)], points=[(x, y, "P")]))


@G_.kind("multi-step", 3, [(2, 3, 12, 30), (5, 2, 4, 18), (3, -4, 8, -12)])
def _(a, b, c, d):
    r = abs(Q(d - c, b))
    left = std(a, b, 0).split(" = ")[0]
    return P(f"${left} = {c}$ ба ${left} = {d}$ параллель шулуунуудыг нэг босоо шулуун $A$ ба $B$ цэгт огтолно. $AB$ хэрчмийн уртыг олоорой.", f"One vertical line cuts the parallel lines ${left} = {c}$ and ${left} = {d}$ at $A$ and $B$. Find the length of segment $AB$.",
             n(r), [(n(abs(d - c)), "arith", (f"$y$-ийн коэффициентэд хуваагаагүй байна.", "This was not divided by the coefficient of $y$.")), (n(abs(Q(d - c, a))), "axes-swapped", ("Энэ нь хэвтээ чиглэлийн зай.", "That is the distance in the horizontal direction.")), (n(abs(Q(c, b) + Q(d, b))) if Q(c, b) + Q(d, b) not in (r, -r) else n(2 * r), "arith", ("$y$ тэнхлэгийг огтлох хоёр утгыг нэмжээ. Зайг олохдоо хасна.", "This adds the two $y$-intercepts. Subtract them for a distance."))],
             (f"$x = 0$ гэж авбал $y$ нь ${rat(Q(c, b))}$ ба ${rat(Q(d, b))}$. Параллель тул зөрүү нь бүх $x$-д ижил: ${rat(r)}$.", f"With $x = 0$, $y$ is ${rat(Q(c, b))}$ and ${rat(Q(d, b))}$. The lines are parallel, so the difference is the same for every $x$: ${rat(r)}$."),
             ("Босоо шулууныг хаана татсан нь хамаагүй. $x = 0$ гэж аваад үзээрэй.", "It does not matter where the vertical line is. Take $x = 0$."), [f"Eq(Abs(({c})/Integer({b}) - ({d})/Integer({b})), {S(r)})"])


TRI = [((-4, -2), (2, 1), (0, 5), "B"), ((-1, 3), (2, -3), (5, 6), "A"), ((-5, 1), (5, 3), (1, -3), "C")]


@G_.kind("figure", 3, [0, 1, 2])
def _(i):
    a, b, c, k = TRI[i]
    V = dict(A=a, B=b, C=c)
    sl = lambda p, q: Q(V[q][1] - V[p][1], V[q][0] - V[p][0])
    o1, o2 = [q for q in "ABC" if q != k]
    assert sl(k, o1) * sl(k, o2) == -1
    s1, s2 = "".join(sorted(k + o1)), "".join(sorted(k + o2))
    return P("Зурагт байгаа $ABC$ гурвалжин тэгш өнцөгт үү? Налалтаар шалгаарай. Тэгш өнцөгтэй бол тэр оройн үсгийг, үгүй бол «үгүй» гэж бичээрэй.", "Is triangle $ABC$ in the figure right-angled? Check with slopes. If it is, write the letter of the vertex with the right angle. If not, write “no”.",
             f"${k}$", [(f"${o1}$", "other-letter"), (f"${o2}$", "other-letter"), (("үгүй", "no"), "arith", ("Хоёр налалтын үржвэр $-1$ болж байна. Гурван хос бүрийг шалгаарай.", "Two of the slopes multiply to $-1$. Check all three pairs."))],
             (f"${s1}$-гийн налалт ${rat(sl(k, o1))}$, ${s2}$-гийн налалт ${rat(sl(k, o2))}$. Үржвэр нь $-1$ тул ${k}$ өнцөг тэгш.", f"The slope of ${s1}$ is ${rat(sl(k, o1))}$ and the slope of ${s2}$ is ${rat(sl(k, o2))}$. Their product is $-1$, so angle ${k}$ is a right angle."),
             ("Гурван талын налалтыг олоод хос хосоор нь үржүүлээрэй.", "Find the slopes of the three sides and multiply them in pairs."), [f"Eq({S(sl(k, o1))}*({S(sl(k, o2))}), -1)"], fig=plane(points=[(*a, "A"), (*b, "B"), (*c, "C")], paths=[[fl(a), fl(b), fl(c), fl(a)]]))


ASN = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}
CLAIM = [("n", "Налалт нь хоёулаа эерэг хоёр шулуун перпендикуляр байна.", "Two lines that both have positive slopes are perpendicular.",
          "Хоёр эерэг тооны үржвэр эерэг, $-1$ болж чадахгүй.", "The product of two positive numbers is positive, so it cannot be $-1$.",
          ("зөвхөн урвуу тоо бол", "only if they are reciprocals"), ("Харилцан урвуу хоёр эерэг тооны үржвэр $1$, харин $-1$ биш.", "Two positive reciprocals multiply to $1$, not to $-1$.")),
         ("s", "Нэгнийх нь налалт эерэг, нөгөөгийнх нь сөрөг хоёр шулуун перпендикуляр байна.", "Two lines, one with a positive slope and one with a negative slope, are perpendicular.",
          "Налалт нь $2$ ба $-\\frac{1}{2}$ бол тийм, $2$ ба $-3$ бол үгүй.", "It is so for slopes $2$ and $-\\frac{1}{2}$, but not for $2$ and $-3$.",
          ("зөвхөн $b$ тэнцүү бол", "only if $b$ is the same"), ("$y = mx + b$ тэгшитгэлийн $b$ нь шулууны чиглэлд нөлөөлөхгүй.", "The $b$ in $y = mx + b$ does not affect the direction of a line.")),
         ("a", "$y = mx + b$ хэлбэртэй, налалт нь өөр, $b$ нь ижил хоёр шулуун $y$ тэнхлэг дээр огтлолцоно.", "Two lines $y = mx + b$ with different slopes and the same $b$ meet on the $y$-axis.",
          "Хоёулаа $(0,\\ b)$ цэгийг дайрна. Налалт өөр тул өөр огтлолцол байхгүй.", "Both pass through $(0,\\ b)$. The slopes differ, so there is no other meeting point.",
          ("зөвхөн $b = 0$ бол", "only if $b = 0$"), ("$b$ ямар ч тоо байсан хоёулаа $(0,\\ b)$ цэгийг дайрна.", "Whatever $b$ is, both lines pass through $(0,\\ b)$."))]


@G_.kind("explain", 2, [0, 1, 2])
def _(i):
    k, mn, en, wm, we, o, ow = CLAIM[i]
    return P(f"«{mn[:-1]}». Энэ өгүүлбэр хэзээ үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", f"“{en}” How often is this true? Answer with one of these: “always”, “sometimes”, “never”.",
             ASN[k], [(ASN[j], "example") for j in "asn" if j != k] + [(o, "example", ow)], (wm, we), ("Тодорхой налалт авч шалгаарай.", "Test it with particular slopes."), None)


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолт бүрд нэг алдаа бий. Алдааг олоод зөв хариуг бичээрэй.", "Each solution has one mistake. Find it and write the right answer."),
         ("Шулууны тэгшитгэл, налалтын түгээмэл алдааг таньж засах.", "Spot and correct common mistakes with slopes and equations of lines."),
         ("Гарсан хариуг өгсөн цэг, хүснэгт, өгүүлбэрт буцааж шалгаарай.", "Check the result against the given point, table or story."))


@G.kind("find-the-mistake", 2, [([1, 3, 5], 3, 1), ([2, 5, 8], -2, 15), ([2, 6, 10], Q(1, 2), 3)])
def _(xs, m, b):
    m = Q(m)
    ys = [m * x + b for x in xs]
    st = xs[1] - xs[0]
    dy = ys[1] - ys[0]
    bad = ys[0] - dy * xs[0]
    T = table(["$x$"] + [n(x) for x in xs], [["$y$"] + [n(v) for v in ys]])
    return P(f"Билгүүн «$y$ алхам бүрд {W(int(abs(dy)), 'ins')} {'ихэсдэг' if dy > 0 else 'багасдаг'} тул налалт ${rat(dy)}$» гээд {Y(dy, bad)} гэж бичжээ.{T}Хүснэгтэд тохирох шугаман функцийг $y = mx + b$ хэлбэрээр зөв бичээрэй.", f"Bilguun said “$y$ {'grows' if dy > 0 else 'drops'} by ${int(abs(dy))}$ each time, so the slope is ${rat(dy)}$” and wrote {Y(dy, bad)}.{T}Write the linear function that fits the table in the form $y = mx + b$.",
             Y(m, b), [(Y(dy, bad), "scale", (f"Энэ нь Билгүүний хариу. $x$ нь {W(st, 'ins')} өсөж байгааг анзаараарай.", f"That is Bilguun's answer. Notice that $x$ grows by ${st}$.")), (Y(m, ys[0]), "point-as-b", ("Хүснэгтийн эхний $y$ утгыг $b$ гэж авчээ. Тэнд $x$ тэг биш.", "The first $y$ in the table was taken for $b$. But $x$ is not zero there.")), (Y(m, bad), "halfway", ("Налалт зөв. $b$-г шинэ налалтаар дахин бодоорой.", "The slope is right. Work out $b$ again with it.")), (Y(b, m), "swap-m-b")],
             (f"$x$ нь {W(st, 'ins')} өсдөг тул $m = {F(rat(dy), st)}{'' if m.q == st and dy == m.p else f' = {rat(m)}'}$. $b = {rat(ys[0])} - {br(m)} \\cdot {xs[0]} = {rat(b)}$.", f"$x$ grows by ${st}$, so $m = {F(rat(dy), st)}{'' if m.q == st and dy == m.p else f' = {rat(m)}'}$. $b = {rat(ys[0])} - {br(m)} \\cdot {xs[0]} = {rat(b)}$."),
             ("Хүснэгтэд $x$ хэдээр өсөж байна вэ?", "By how much does $x$ grow in the table?"), [f"Eq({S(m)}*{x}+({b}), {S(v)})" for x, v in zip(xs, ys)])


PERP = [(3, -1, 6, 2, -3), (Q(-2, 3), 4, 2, -1, Q(2, 3)), (Q(1, 2), 5, -1, 3, 2)]


@G.kind("find-the-mistake", 2, [0, 1, 2])
def _(i):
    m, b, x, y, bad = PERP[i]
    m, bad = Q(m), Q(bad)
    k = -1 / m
    f = lambda s: Y(s, y - s * x)
    half = ("Зөвхөн тэмдгийг солих нь хангалтгүй.", "Changing only the sign is not enough.") if bad == -m else ("Зөвхөн урвуулах нь хангалтгүй.", "Flipping alone is not enough.")
    return P(f"${pt(x, y)}$ цэгийг дайрсан, {Y(m, b)} шулуунтай перпендикуляр шулуун хэрэгтэй. Анужин налалтыг ${rat(bad)}$ гэж авсан нь буруу. Зөв тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"The line through ${pt(x, y)}$ perpendicular to {Y(m, b)} is needed. Anujin took the slope ${rat(bad)}$, which is wrong. Write the correct equation in the form $y = mx + b$.",
             f(k), [(f(bad), "only-sign" if bad == -m else "only-flip"), (f(m), "parallel-taken"), (Y(k, b), "point-as-b", ("Өгсөн шулууны $b$-г авчээ. Шинэ шулуун өөр цэгийг дайрна.", "This keeps $b$ of the given line. The new line passes through another point.")), (Y(k, y), "point-as-b")],
             (f"{half[0]} Зөв налалт ${rat(k)}$, учир нь ${rat(m)} \\cdot {br(k)} = -1$. $b = {y} - {br(k)} \\cdot {br(Q(x))} = {rat(y - k*x)}$, иймд {f(k)}.", f"{half[1]} The right slope is ${rat(k)}$, because ${rat(m)} \\cdot {br(k)} = -1$. $b = {y} - {br(k)} \\cdot {br(Q(x))} = {rat(y - k*x)}$, so {f(k)}."),
             (f"Анужингийн налалтыг {W(m.p, 'ins') if m.q == 1 else f'${rat(m)}$-ээр' if m.p == 1 else f'${rat(m)}$-оор'} үржүүлж шалгаарай.", f"Multiply Anujin's slope by ${rat(m)}$ and check."), [f"Eq({S(m)}*({S(k)}), -1)", f"Eq({S(k)}*({x})+({S(y - k*x)}), {y})"])


@G.kind("figure", 3, [(Q(-2, 3), 4, 6, (2, 1)), (Q(1, 2), -2, 4, (1, 0)), (Q(-3, 4), 3, 12, (3, -1))])
def _(m, b, x, p):
    h = 1 / m
    assert h * p[0] + b == p[1]
    g, w = m * x + b, h * x + b
    r = abs(g - w)
    return P(f"Маралд {Y(m, b)} шулууныг зурах даалгавар өгчээ. Тэр зурагт байгаа шулууныг зурсан нь буруу. $x = {x}$ үед Маралын шулуун ба зөв шулууны $y$ утга хэдээр зөрөх вэ? Эерэг тоогоор бичээрэй.", f"Maral had to draw the line {Y(m, b)}. She drew the line in the figure, which is wrong. At $x = {x}$, by how much do the $y$ values of Maral's line and the right line differ? Write a positive number.",
             n(r), [(n(abs(w)), "halfway", ("Энэ нь Маралын шулууны утгаас гарсан тоо. Зөв шулууны утгатай жишээрэй.", "That comes from the value on Maral's line. Compare it with the value on the right line.")), (n(x), "arith", ("Энэ нь $x$. $y$ утгуудыг жишээрэй.", "That is $x$. Compare the $y$ values.")), (n(abs(m - h)), "halfway", (f"Энэ нь налалтын зөрүү. $x = {x}$ үеийн утгуудыг олоорой.", f"That is the difference of the slopes. Find the values at $x = {x}$.")), (n(abs(b)), "arith", ("Энэ нь $b$-гээс гарсан тоо. $b$ хоёр шулуунд ижил тул зөрүүнд нөлөөлөхгүй.", "That comes from $b$. It is the same for both lines, so it does not affect the difference."))],
             (f"Марал $y$ ба $x$-ийн өөрчлөлтийн байрыг сольж, {Y(h, b)} шулууныг зуржээ. $x = {x}$ үед зөв утга ${rat(g)}$, Маралынх ${rat(w)}$. Зөрүү нь ${rat(r)}$.", f"Maral swapped the rise and the run and drew {Y(h, b)}. At $x = {x}$ the right value is ${rat(g)}$ and Maral's is ${rat(w)}$. The difference is ${rat(r)}$."),
             ("Маралын зурсан шулууны тэгшитгэлийг бичээрэй.", "Write the equation of the line Maral drew."), [f"Eq(Abs({S(m)}*{x}+({b})-({S(h)}*{x}+({b}))), {S(r)})"], fig=plane(lines=[(h, b)], points=[(0, b), p]))


@G.kind("find-the-mistake", 2, [(3, 4, 24), (5, 2, 20), (2, 7, 28)])
def _(a, b, c):
    p, q = c // a, c // b
    w = lambda *t: f"${std(*t)}$"
    return P(f"${std(a, b, c)}$ шулууныг зурахын тулд Сүхээ ${pt(0, p)}$ ба ${pt(q, 0)}$ цэгийг тэмдэглээд холбожээ. Сүхээгийн зурсан шулууны тэгшитгэлийг $ax + by = {c}$ хэлбэрээр бичээрэй.", f"To draw the line ${std(a, b, c)}$, Sukhee marked ${pt(0, p)}$ and ${pt(q, 0)}$ and joined them. Write the equation of the line Sukhee drew in the form $ax + by = {c}$.",
             w(b, a, c), [(w(a, b, c), "axes-swapped", ("Энэ нь даалгавраар өгсөн шулуун. Сүхээ хоёр огтлолыг сольсон.", "That is the line he was given. Sukhee swapped the intercepts.")), (w(p, q, c), "arith", ("Огтлолыг коэффициент болгож авчээ. Коэффициент нь $c$-г огтлолд хуваасан тоо.", "This uses the intercepts as coefficients. A coefficient is $c$ divided by the intercept.")), (w(b, -a, c), "slope-sign"), (w(q, p, c), "arith", ("Огтлолыг коэффициент болгож авчээ. Коэффициент нь $c$-г огтлолд хуваасан тоо.", "This uses the intercepts as coefficients. A coefficient is $c$ divided by the intercept."))],
             (f"$y = 0$ үед $x = {q}$: $x$-ийн коэффициент ${F(c, q)} = {b}$. $x = 0$ үед $y = {p}$: $y$-ийн коэффициент ${F(c, p)} = {a}$. Иймд ${std(b, a, c)}$.", f"At $y = 0$, $x = {q}$: the coefficient of $x$ is ${F(c, q)} = {b}$. At $x = 0$, $y = {p}$: the coefficient of $y$ is ${F(c, p)} = {a}$. So ${std(b, a, c)}$."),
             ("Сүхээгийн хоёр цэгийг $ax + by = c$-д орлуулаарай.", "Put Sukhee's two points into $ax + by = c$."), [f"Eq({b}*{q}, {c})", f"Eq({a}*{p}, {c})"])


@G.kind("find-the-mistake", 2, [(3, 45000, 60000, 12), (2, 30000, 80000, 10), (4, 100000, 70000, 6)])
def _(k, s, b, t):
    r = b + Q(s, k) * t
    w = lambda v: u(big(v), "төгрөг", "tugriks")
    return P(f"Солонго ${big(b)}$ төгрөгтэй бөгөөд ${k}$ сар тутамд ${big(s)}$ төгрөг жигд хуримтлуулна. Тэр $x$ сарын дараах мөнгөө $y = {big(s)}x + {big(b)}$ гэж бичсэн нь буруу. ${t}$ сарын дараа Солонго хэдэн төгрөгтэй болох вэ?", f"Solongo has ${big(b)}$ tugriks and saves steadily ${big(s)}$ tugriks every ${k}$ months. For her money after $x$ months she wrote $y = {big(s)}x + {big(b)}$, which is wrong. How many tugriks will she have after ${t}$ months?",
             w(r), [(w(s * t + b), "arith", (f"Солонгын буруу томьёог хэрэглэжээ. ${big(s)}$ төгрөг нь ${k}$ сарын хуримтлал.", f"This uses Solongo's wrong formula. ${big(s)}$ tugriks is what she saves in ${k}$ months.")), (w(r - b), "start-ignored", ("Эхэнд байсан мөнгийг нэмээгүй байна.", "The money she had at the start was not added.")), (w(b + s), "arith", (f"Зөвхөн эхний ${k}$ сарын хуримтлалыг тооцжээ.", f"This counts only the first ${k}$ months."))],
             (f"Нэг сард $\\frac{{{big(s)}}}{{{k}}} = {big(s // k)}$ төгрөг нэмэгдэнэ. ${big(s // k)} \\cdot {t} + {big(b)} = {big(r)}$ төгрөг.", f"Each month adds $\\frac{{{big(s)}}}{{{k}}} = {big(s // k)}$ tugriks. ${big(s // k)} \\cdot {t} + {big(b)} = {big(r)}$ tugriks."),
             ("Налалт нь нэг сард нэмэгдэх мөнгө.", "The slope is the money added in one month."), [f"Eq({b}+Rational({s}, {k})*{t}, {r})"])


SAY = [("Тэмүүлэн «$y = 5x$ тэгшитгэлд $y = mx + b$ хэлбэрийн $b$ байхгүй тул шулуун нь $y$ тэнхлэгийг огтлохгүй» гэжээ. Энэ буруу. Огтлох цэгийг нь бичээрэй.", "Temuulen says “$y = 5x$ has no $b$ as in $y = mx + b$, so its line does not cross the $y$-axis”. This is wrong. Write the point where it crosses.",
        "$(0,\\ 0)$", [("$(0,\\ 5)$", "swap-m-b", ("$5$ нь налалт, $b$ биш.", "$5$ is the slope, not $b$.")), ("$(5,\\ 0)$", "axes-swapped", ("$x = 5$ үед $y = 25$, тэг биш.", "At $x = 5$, $y = 25$, not zero.")), ("$(1,\\ 5)$", "arith", ("Энэ цэг шулуун дээр боловч $y$ тэнхлэг дээр биш.", "This point is on the line but not on the $y$-axis."))],
        ("$y = 5x + 0$, иймд $b = 0$. Шулуун $(0,\\ 0)$ цэгийг дайрна.", "$y = 5x + 0$, so $b = 0$. The line passes through $(0,\\ 0)$."), ("$x = 0$ гэж орлуулаарай.", "Put in $x = 0$."), ["Eq(5*0, 0)"]),
       ("Тэмүүлэн «$y = 4$ тэгшитгэлд $x$ байхгүй тул налалт нь тодорхойгүй» гэжээ. Энэ буруу. Налалт нь хэд вэ?", "Temuulen says “$y = 4$ has no $x$, so its slope is undefined”. This is wrong. What is the slope?",
        "$0$", [("$4$", "swap-m-b", ("$4$ бол $b$. $x$-ийн коэффициентийг хараарай.", "$4$ is $b$. Look at the coefficient of $x$.")), ("$1$", "arith", ("Налалт нь $1$ бол $x$ ихсэхэд $y$ бас ихсэх ёстой.", "With slope $1$, $y$ would grow with $x$.")), (("тодорхойгүй", "undefined"), "arith", ("Босоо шулууны налалт тодорхойгүй. Энэ шулуун хэвтээ.", "A vertical line has an undefined slope. This line is horizontal."))],
        ("$y = 0 \\cdot x + 4$. Шулуун хэвтээ, $y$-ийн өөрчлөлт тэг, иймд $m = 0$.", "$y = 0 \\cdot x + 4$. The line is horizontal and its rise is zero, so $m = 0$."), ("$x$ ихсэхэд $y$ яаж өөрчлөгдөх вэ?", "How does $y$ change when $x$ grows?"), ["Eq(Rational(4 - 4, 7 - 1), 0)"]),
       ("Тэмүүлэн «$x = 3$ шулуун дээр $x$ өөрчлөгдөхгүй тул налалт нь $0$» гэжээ. Энэ буруу. Энэ шулууны налалтын тухай юу гэж хэлэх вэ? Нэг үгээр бичээрэй.", "Temuulen says “$x$ does not change on the line $x = 3$, so its slope is $0$”. This is wrong. What do we say about the slope of this line? Write one word.",
        ("тодорхойгүй", "undefined"), [("$0$", "arith", ("Энэ нь Тэмүүлэний хариу. Хэвтээ шулууны налалт тэг, энэ шулуун босоо.", "That is Temuulen's answer. A horizontal line has slope zero, but this one is vertical.")), ("$3$", "arith", ("$3$ нь шулууны цэгүүдийн $x$ координат.", "$3$ is the $x$-coordinate of the points on the line.")), ("$1$", "arith", ("Налалтын томьёонд $x$-ийн өөрчлөлт хэд болохыг бодоорой.", "Work out the run in the slope formula."))],
        ("$(3,\\ 1)$ ба $(3,\\ 5)$ цэгийн хувьд $x$-ийн өөрчлөлт $3 - 3 = 0$. Тэгд хуваах боломжгүй тул налалт тодорхойгүй.", "For $(3,\\ 1)$ and $(3,\\ 5)$ the run is $3 - 3 = 0$. We cannot divide by zero, so the slope is undefined."), ("Шулуун дээр хоёр цэг авч томьёонд орлуулаарай.", "Take two points on the line and use the formula."), ["Eq(3 - 3, 0)"])]


@G.kind("find-the-mistake", 1, [0, 1, 2])
def _(i):
    mn, en, a, w, why, hint, ch = SAY[i]
    return P(mn, en, a, w, why, hint, ch)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамтай бодлого", "Multi-step problems"),
         ("Хэд хэдэн санааг дараалуулан хэрэглэнэ. Зураг зурж эхлэхэд тус болно.", "Use several ideas in turn. A sketch is a good start."),
         ("Налалт, тэгшитгэл, харилцан байрлалыг нэг бодлогод хослуулах.", "Combine slopes, equations and the position of lines in one problem."),
         ("Юу мэдэгдэж байгааг бичээд, шулуун бүрийн налалт ба нэг цэгийг олоорой.", "Write down what is known, then find the slope and one point of each line."))


@H.kind("modelling", 2, [(15, 1), (20, 1), (25, -1)])
def _(d, s):
    r = Q(9, 5) * d
    return P(f"Цельсийн $C$ градусыг Фаренгейтийн $F$ градус руу $F = \\frac{{9}}{{5}}C + 32$ томьёогоор шилжүүлнэ. Өдөртөө агаар Цельсийн ${d}$ градусаар {'дулаарчээ' if s > 0 else 'хүйтэрчээ'}. Энэ нь Фаренгейтийн хэдэн градусын өөрчлөлт вэ? Эерэг тоогоор бичээрэй.", f"A temperature of $C$ degrees Celsius is $F$ degrees Fahrenheit, where $F = \\frac{{9}}{{5}}C + 32$. During one day the air became ${d}$ degrees Celsius {'warmer' if s > 0 else 'colder'}. By how many degrees Fahrenheit did it change? Write a positive number.",
             n(r), [(n(r + 32), "arith", ("Энэ нь температур. Өөрчлөлтөд $32$ нэмэгдэхгүй.", "That is a temperature. The $32$ is not added to a change.")), (n(Q(5, 9) * d), "run-over-rise", ("Урвуу чиглэлд, Фаренгейтээс Цельс рүү шилжүүлжээ.", "This changes the other way, from Fahrenheit to Celsius.")), (n(d + 32), "arith", ("Налалтыг хэрэглээгүй байна.", "The slope was not used.")), (n(d), "arith", ("Хоёр хуваарийн градус өөр хэмжээтэй.", "A degree is not the same size on the two scales."))],
             (f"Цельсийн $1$ градусын өөрчлөлт нь Фаренгейтийн $\\frac{{9}}{{5}}$ градусын өөрчлөлт. $\\frac{{9}}{{5}} \\cdot {d} = {rat(r)}$.", f"A change of $1$ degree Celsius is a change of $\\frac{{9}}{{5}}$ degrees Fahrenheit. $\\frac{{9}}{{5}} \\cdot {d} = {rat(r)}$."),
             ("Өөрчлөлтөд $\\frac{9}{5}$ ба $32$-ын аль нь нөлөөлөх вэ?", "For a change, does $\\frac{9}{5}$ matter or $32$?"), [f"Eq((Rational(9,5)*(10+{d})+32)-(Rational(9,5)*10+32), {rat(r)})"])


@H.kind("reverse", 3, [(3, 5, -1), (Q(-1, 2), 5, 0), (-2, 7, 3)])
def _(m, b, i):
    T = {-1: ("a - 1", "3a + 2"), 0: ("2a", "5 - a"), 3: ("3 - a", "2a + 1")}[i]
    X, Z = {-1: ("a-1", "3*a+2"), 0: ("2*a", "5-a"), 3: ("3-a", "2*a+1")}[i]
    W_ = {-1: [(3, 2, "point-as-b", ("$x$ нь $a$ биш, $a - 1$.", "$x$ is $a - 1$, not $a$.")), (3, -1, "arith", ("$a$-г $x$-ээр илэрхийлэхдээ тэмдэг алджээ: $a = x + 1$.", "A sign is lost when writing $a$ in terms of $x$: $a = x + 1$.")), (Q(1, 3), 5, "run-over-rise")],
          0: [(-1, 5, "point-as-b", ("$x$ нь $a$ биш, $2a$. Иймд $a = \\frac{x}{2}$.", "$x$ is $2a$, not $a$. So $a = \\frac{x}{2}$.")), (-2, 5, "run-over-rise"), (Q(1, 2), 5, "slope-sign")],
          3: [(2, 1, "point-as-b", ("$x$ нь $a$ биш, $3 - a$.", "$x$ is $3 - a$, not $a$.")), (2, 7, "slope-sign"), (-2, -5, "arith", ("$a = 3 - x$ гэж орлуулаад дахин бодоорой.", "Put in $a = 3 - x$ and work it out again."))]}[i]
    inv = {-1: "a = x + 1", 0: "a = \\frac{x}{2}", 3: "a = 3 - x"}[i]
    return P(f"$a$ өөрчлөгдөхөд $({T[0]},\\ {T[1]})$ цэг нэг шулуунаар хөдөлнө. Тэр шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"As $a$ changes, the point $({T[0]},\\ {T[1]})$ moves along a line. Write the equation of this line in the form $y = mx + b$.",
             Y(m, b), [(Y(w[0], w[1]), *w[2:]) for w in W_],
             (f"$x = {T[0]}$ тул ${inv}$. Үүнийг $y = {T[1]}$-д орлуулбал {Y(m, b)}.", f"$x = {T[0]}$, so ${inv}$. Put this into $y = {T[1]}$: {Y(m, b)}."),
             ("$a$-д хоёр утга өгч хоёр цэг олж болно.", "You can give $a$ two values and get two points."), [f"Eq(expand({S(m)}*({X})+({b})), {Z})"])


@H.kind("reverse", 3, [(Q(3, 2), 6), (-2, 8), (Q(1, 3), -2)])
def _(m, b):
    m = Q(m)
    return P(f"{Y(m, b)} шулууны цэг бүрийн хоёр координатын байрыг сольжээ: $(x,\\ y)$ цэг $(y,\\ x)$ болно. Шинэ цэгүүд нэг шулуун дээр байна. Тэгшитгэлийг нь $y = mx + b$ хэлбэрээр бичээрэй.", f"The coordinates of every point of the line {Y(m, b)} are swapped: the point $(x,\\ y)$ becomes $(y,\\ x)$. The new points lie on one line. Write its equation in the form $y = mx + b$.",
             Y(1 / m, -b / m), [(Y(1 / m, b), "arith", ("Налалт зөв. Сул гишүүн бас өөрчлөгдөнө. Нэг цэгээр шалгаарай.", "The slope is right. The constant term changes too. Test one point.")), (Y(-1 / m, b), "only-sign", ("Энэ нь перпендикуляр шулууны налалт. Байр солиход тэмдэг өөрчлөгдөхгүй.", "That is the slope of a perpendicular line. Swapping does not change the sign.")), (Y(b, m), "swap-m-b", ("$m$ ба $b$ биш, $x$ ба $y$ байраа солино.", "It is $x$ and $y$ that are swapped, not $m$ and $b$.")), (Y(1 / m, b / m), "b-sign")],
             (f"Шинэ шулуунд $x = {lin(m, b, 'y')}$. Эндээс $y$-ийг илэрхийлбэл {Y(1/m, -b/m)}.", f"On the new line $x = {lin(m, b, 'y')}$. Solving for $y$ gives {Y(1/m, -b/m)}."),
             ("Шулуун дээр хоёр цэг авч координатыг нь солиод үзээрэй.", "Take two points of the line and swap their coordinates."), [f"Eq(expand({S(1/m)}*({S(m)}*x+({b}))+({S(-b/m)})), x)"])


@H.kind("modelling", 3, [("хуушуурыг", "fried pies", 2000, 150, 200, 10), ("бялууг", "slices of cake", 6000, 90, 1000, 15), ("цайны савыг", "tea flasks", 40000, 24, 5000, 2)])
def _(mn, en, p, q, dp, dq):
    r = p + Q(q, dq) * dp
    w = lambda v: u(big(v), "төгрөг", "tugriks")
    return P(f"Дэлгүүр {mn} ${big(p)}$ төгрөгөөр зарахад өдөрт ${q}$ ширхэг зарагддаг. Үнийг ${big(dp)}$ төгрөгөөр нэмэх бүрд зарагдах тоо {W(dq, 'ins')} багасна. Хамаарлыг шугаман гэвэл ямар үнэд нэг ч ширхэг зарагдахгүй вэ?", f"A shop sells ${q}$ {en} a day at ${big(p)}$ tugriks each. Each time the price goes up by ${big(dp)}$ tugriks, it sells ${dq}$ fewer. If the relation is linear, at what price will it sell none at all?",
             w(r), [(w(r - p), "start-ignored", ("Энэ нь үнийг хэдээр нэмэх тоо. Одоогийн үнийг нэмээрэй.", "That is how much the price goes up. Add the present price.")), (w(p + dp), "arith", ("Үнийг нэг удаа л нэмжээ. Хэдэн удаа нэмэхийг олоорой.", "The price was raised only once. Find how many times it must be raised.")), (w(p + q * dp), "arith", (f"Үнэ нэмэх бүрд тоо {W(dq, 'ins')} багасдгийг тооцоогүй байна.", f"This forgets that each step takes away ${dq}$."))],
             (f"$\\frac{{{q}}}{{{dq}}} = {q // dq}$ удаа нэмэхэд борлуулалт тэг болно. ${big(p)} + {q // dq} \\cdot {big(dp)} = {big(r)}$ төгрөг.", f"After $\\frac{{{q}}}{{{dq}}} = {q // dq}$ steps nothing is sold. ${big(p)} + {q // dq} \\cdot {big(dp)} = {big(r)}$ tugriks."),
             (f"Зарагдах тоо тэг болтол хэдэн удаа {W(dq, 'ins')} багасах вэ?", f"How many times can ${dq}$ be taken away before the number sold is zero?"), [f"Eq({q}-Rational({dq}, {dp})*({r}-{p}), 0)"])


SQ = [((-3, -2), (1, -1)), ((-4, 1), (-1, -1)), ((0, -4), (4, -2))]


@H.kind("figure", 3, [0, 1, 2])
def _(i):
    a, b = SQ[i]
    dx, dy = b[0] - a[0], b[1] - a[1]
    c = (b[0] - dy, b[1] + dx)
    w = lambda x, y: f"${pt(x, y)}$"
    return P("$AB$ нь $ABCD$ квадратын тал. Квадрат $AB$ шулууны дээд талд байрлана. $C$ оройн координатыг олоорой.", "$AB$ is a side of the square $ABCD$. The square lies above the line $AB$. Find the coordinates of vertex $C$.",
             w(*c), [(w(a[0] - dy, a[1] + dx), "arith", ("Энэ нь $D$ орой. $BC$ тал $B$-ээс эхэлнэ.", "That is vertex $D$. Side $BC$ starts at $B$.")), (w(b[0] + dy, b[1] + dx), "only-flip", ("$x$ ба $y$-ийн өөрчлөлтийн байрыг сольсон ч тэмдгийг солиогүй байна.", "The rise and the run were swapped, but no sign was changed.")), (w(b[0] + dy, b[1] - dx), "arith", ("Энэ цэг $AB$-гийн доод талд байна.", "That point is below $AB$."))],
             (f"$A$-аас $B$ хүртэл $x$-ийн өөрчлөлт ${dx}$, $y$-ийн өөрчлөлт ${dy}$. $BC$ перпендикуляр, урт нь ижил тул $x$-ийн өөрчлөлт ${-dy}$, $y$-ийн өөрчлөлт ${dx}$. $C{pt(*c)}$.", f"From $A$ to $B$ the run is ${dx}$ and the rise is ${dy}$. $BC$ is perpendicular and equally long, so its run is ${-dy}$ and its rise is ${dx}$. $C{pt(*c)}$."),
             ("$BC$ нь $AB$-д перпендикуляр бөгөөд түүнтэй тэнцүү.", "$BC$ is perpendicular to $AB$ and equally long."), [f"Eq(Rational({dy}, {dx})*Rational({c[1]-b[1]}, {c[0]-b[0]}), -1)", f"Eq({dx}**2+({dy})**2, ({c[0]-b[0]})**2+({c[1]-b[1]})**2)"], fig=plane(points=[(*a, "A"), (*b, "B")], paths=[[fl(a), fl(b)]]))


@H.kind("multi-step", 4, [(2, -5, 0, 5), (-3, 2, 4, 0), (Q(1, 2), 1, 5, -4)])
def _(m, b, x, y):
    m = Q(m)
    k = -1 / m
    c = y - k * x
    X = (c - b) / (m - k)
    Y_ = m * X + b
    assert X.q == 1 and Y_.q == 1
    w = lambda s, t: f"${pt(s, t)}$"
    return P(f"$P{pt(x, y)}$ цэгээс {Y(m, b)} шулуунд перпендикуляр буулгав. Перпендикуляр энэ шулуунтай огтлолцох цэгийг олоорой.", f"A perpendicular is drawn from the point $P{pt(x, y)}$ to the line {Y(m, b)}. Find the point where it meets the line.",
             w(X, Y_), [(w(X, k * X + b if k * X + b != Y_ else Y_ + 1), "arith", ("$x$ зөв байна. $y$-ийг өгсөн шулууны тэгшитгэлээс дахин бодоорой.", "The $x$ is right. Work out $y$ again from the equation of the given line.")), (w(Y_, X) if X != Y_ else w(-X, Y_), "axes-swapped", ("Координатуудыг дахин шалгаарай. Цэг өгсөн шулуун дээр байх ёстой.", "Check the coordinates again. The point must lie on the given line.")), (w(0, c) if c != b and (0, c) != (x, y) else w(0, b), "arith", ("Энэ цэгт шулуун $y$ тэнхлэгийг огтолно. Хоёр шулууны огтлолцлыг олоорой.", "That is where a line crosses the $y$-axis. Find where the two lines meet.")), (w(x, m * x + b), "arith", ("$P$-ээс босоо чиглэлд буусан цэг байна. Перпендикулярын налалтыг олоорой.", "That goes straight up or down from $P$. Find the slope of the perpendicular."))],
             (f"Перпендикулярын налалт ${rat(k)}$, тэгшитгэл нь {Y(k, c)}. ${lin(m, b)} = {lin(k, c)}$ тэгшитгэлээс $x = {rat(X)}$, $y = {rat(Y_)}$.", f"The perpendicular has slope ${rat(k)}$ and equation {Y(k, c)}. From ${lin(m, b)} = {lin(k, c)}$ we get $x = {rat(X)}$ and $y = {rat(Y_)}$."),
             ("$P$-г дайрсан перпендикуляр шулууны тэгшитгэлийг бичээд хоёр $y$-ийг тэнцүүлээрэй.", "Write the equation of the perpendicular through $P$ and set the two values of $y$ equal."), [f"Eq({S(m)}*({X})+({b}), {Y_})", f"Eq({S(k)}*(({X})-({x}))+({y}), {Y_})"])


@H.kind("figure", 3, [(-1, 7, 3, (0, 8), (0, 8)), (-2, 8, 4, (0, 6), (0, 9)), (Q(-1, 2), 5, 3, (0, 11), (0, 6))])
def _(m, b, c, x, y):
    m = Q(m)
    p, q = -b / m, -c / m
    T, t = b * p / 2, c * q / 2
    return P("Зурагт хоёр параллель шулуун ба координатын тэнхлэгүүд дөрвөн өнцөгтийг хүрээлнэ (будсан хэсэг). Талбайг нь олоорой.", "In the figure two parallel lines and the axes enclose a quadrilateral (the shaded part). Find its area.",
             n(T - t), [(n(T), "halfway", ("Энэ нь том гурвалжны талбай. Жижгийг нь хасаарай.", "That is the area of the large triangle. Subtract the small one.")), (n(T + t), "arith", ("Хоёр гурвалжны талбайг нэмжээ. Хасах ёстой.", "This adds the areas of the two triangles. Subtract instead.")), (n(2 * (T - t)), "arith", ("Гурвалжны талбайн $\\frac{1}{2}$-ийг мартжээ.", "The $\\frac{1}{2}$ in the area of a triangle was forgotten.")), (n((b - c) * (p - q) / 2), "arith", ("Огтлолуудын зөрүүгээр нэг гурвалжин үүсэхгүй. Хоёр талбайг тусад нь олоорой.", "The differences of the intercepts do not make one triangle. Find the two areas separately."))],
             (f"Том гурвалжны талбай $\\frac{{1}}{{2}} \\cdot {rat(p)} \\cdot {b} = {rat(T)}$, жижгийнх $\\frac{{1}}{{2}} \\cdot {rat(q)} \\cdot {c} = {rat(t)}$. ${rat(T)} - {rat(t)} = {rat(T - t)}$.", f"The large triangle has area $\\frac{{1}}{{2}} \\cdot {rat(p)} \\cdot {b} = {rat(T)}$ and the small one $\\frac{{1}}{{2}} \\cdot {rat(q)} \\cdot {c} = {rat(t)}$. ${rat(T)} - {rat(t)} = {rat(T - t)}$."),
             ("Том гурвалжнаас жижиг гурвалжныг хасаарай.", "Take the small triangle away from the large one."), [f"Eq(Rational(1,2)*{S(p)}*{b} - Rational(1,2)*{S(q)}*{c}, {S(T - t)})", f"Eq({S(m)}*{S(p)}+{b}, 0)", f"Eq({S(m)}*{S(q)}+{c}, 0)"],
             fig=plane(x=x, y=y, lines=[(m, b), (m, c)], regions=[[(0.0, float(c)), (0.0, float(b)), (float(p), 0.0), (float(q), 0.0)]]))


@H.kind("figure", 4, [(2, (2, 6), (4, 4), (-1, 6), (-1, 8)), (-1, (1, 3), (3, -2), (-3, 5), (-4, 5)), (3, (-3, 1), (-2, 4), (-5, 3), (-2, 6))])
def _(b, p, q, x, y):
    m1, m2 = Q(p[1] - b, p[0]), Q(q[1] - b, q[0])
    lo, hi = sorted((m1, m2))
    assert p[0] * q[0] > 0
    w = lambda s, t: f"${rat(s)} \\le m \\le {rat(t)}$"
    i1, i2 = Q(p[0], p[1] - b), Q(q[0], q[1] - b)
    return P(f"$y = mx {sg(b)}$ шулуун зурагт байгаа $AB$ хэрчимтэй ерөнхий цэгтэй. $m$-ийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The line $y = mx {sg(b)}$ has a point in common with the segment $AB$ in the figure. Write all possible values of $m$ as a double inequality.",
             w(lo, hi), [(f"${rat(lo)} < m < {rat(hi)}$", "arith", ("$A$ эсвэл $B$-г дайрсан шулуун бас хэрчимтэй ерөнхий цэгтэй.", "A line through $A$ or $B$ also has a point in common with the segment.")), (w(*sorted((Q(p[1], p[0]), Q(q[1], q[0])))), "start-ignored", (f"Координатын эхээс хэмжжээ. Бүх шулуун ${pt(0, b)}$ цэгийг дайрна.", f"This measures from the origin. All the lines pass through ${pt(0, b)}$.")), (w(*sorted((i1, i2))) if (i1, i2) != (m1, m2) and set((i1, i2)) != {m1, m2} else w(-hi, -lo), "run-over-rise" if set((i1, i2)) != {m1, m2} else "slope-sign"), (w(-hi, -lo), "slope-sign")],
             (f"Шулуун ${pt(0, b)}$ цэгийг дайрна. $A$-г дайрвал $m = {rat(m1)}$, $B$-г дайрвал $m = {rat(m2)}$. Хооронд нь байгаа налалт бүр хэрчмийг огтолно: {w(lo, hi)}.", f"The line passes through ${pt(0, b)}$. Through $A$ the slope is $m = {rat(m1)}$ and through $B$ it is $m = {rat(m2)}$. Every slope between them cuts the segment: {w(lo, hi)}."),
             ("Ийм шулуун бүр $y$ тэнхлэгийн нэг цэгийг дайрна. Тэр цэгээ тойруулан эргүүлээд үзээрэй.", "Every such line passes through one point of the $y$-axis. Turn the line about that point."), [f"Eq({S(m1)}*({p[0]})+({b}), {p[1]})", f"Eq({S(m2)}*({q[0]})+({b}), {q[1]})", f"{S(lo)} < {S(hi)}"], fig=plane(x=x, y=y, points=[(*p, "A"), (*q, "B")], paths=[[fl(p), fl(q)]]))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Санаагаа өөрөө олох бодлого.", "Problems where you have to find the idea."),
         ("Шулууны тэгшитгэл, налалтыг шинэ нөхцөлд хэрэглэх.", "Use slopes and equations of lines in a new situation."),
         ("Зураг зураад, юу өөрчлөгдөхгүй байгааг хайгаарай.", "Draw a picture and look for what stays the same."))


@X.kind("reverse", 4, [(1, 7), (2, -3), (-1, 5)])
def _(k, s):
    y = k * s
    t = lambda c, d: f"${c}x {'+' if k > 0 else '-'} {'' if abs(k) == 1 else abs(k)}{d}$".replace("$", "")
    e = lambda c, d: f"$y = {t(c, d)}$"
    w = lambda p, q: f"${pt(p, q)}$"
    return P(f"$a \\ne b$, $a + b = {s}$ бол {e('a', 'b')} ба {e('b', 'a')} шулуунуудын огтлолцлын цэгийг олоорой.", f"$a \\ne b$ and $a + b = {s}$. Find the point where the lines {e('a', 'b')} and {e('b', 'a')} meet.",
             w(k, y), [(w(0, s), "arith", ("$x = 0$ үед хоёр шулууны утга өөр байна.", "At $x = 0$ the two lines have different values.")), (w(y, k), "axes-swapped", ("Координатуудын байрыг сольжээ.", "The coordinates are swapped.")), (w(-k, y), "b-sign", ("$x$-ийн тэмдгийг алджээ. Хоёр тэгшитгэлд орлуулж шалгаарай.", "The sign of $x$ is wrong. Test it in both equations.")), (w(k, -y), "b-sign", ("$y$-ийн тэмдгийг алджээ.", "The sign of $y$ is wrong."))],
             (f"${t('a', 'b')} = {t('b', 'a')}$ тэгшитгэлээс $(a - b)x = {'a - b' if k == 1 else '-(a - b)' if k == -1 else f'{k}(a - b)'}$. $a \\ne b$ тул $x = {k}$. Эндээс $y = {'a + b' if k == 1 else '-(a + b)' if k == -1 else f'{k}(a + b)'} = {y}$.", f"From ${t('a', 'b')} = {t('b', 'a')}$ we get $(a - b)x = {'a - b' if k == 1 else '-(a - b)' if k == -1 else f'{k}(a - b)'}$. Since $a \\ne b$, $x = {k}$. Then $y = {'a + b' if k == 1 else '-(a + b)' if k == -1 else f'{k}(a + b)'} = {y}$."),
             ("Хоёр $y$-ийг тэнцүүлж, $x$-тэй гишүүдийг нэг талд цуглуулаарай.", "Set the two values of $y$ equal and collect the terms with $x$."), [f"Eq(expand((a*({k})+({k})*({s}-a))), {y})", f"Eq(expand((({s}-a)*({k})+({k})*a)), {y})"])


@X.kind("figure", 4, [((0, 3), (8, 5), (-1, 9), (-1, 6)), ((-4, 2), (5, 4), (-5, 6), (-1, 6)), ((-5, 4), (4, 2), (-6, 5), (-1, 6))])
def _(a, b, x, y):
    m = Q(b[1] + a[1], b[0] - a[0])
    r = a[0] + a[1] / m
    m0 = Q(b[1] - a[1], b[0] - a[0])
    return P("$A$ цэгээс гарсан гэрлийн туяа $x$ тэнхлэг дээрх толинд тусаж, ойгоод $B$ цэгт хүрэв. Туяа тольтой хоёр талдаа ижил өнцөг үүсгэнэ. Туяа толинд $x$-ийн ямар утганд тусах вэ?", "A ray of light from $A$ is reflected by a mirror on the $x$-axis and reaches $B$. The ray makes equal angles with the mirror on both sides. At what value of $x$ does it hit the mirror?",
             n(r), [(n(Q(a[0] + b[0], 2)), "arith", ("Дунд цэгийг авчээ. $A$ ба $B$ толиноос өөр өндөрт байна.", "This takes the middle, but $A$ and $B$ are at different heights.")), (n(a[0] - a[1] / m0), "arith", ("Энэ нь $AB$ шулууны $x$ тэнхлэгтэй огтлолцох утга. Туяа толинд тусаад ойдог.", "That is where the line $AB$ meets the $x$-axis. The ray is reflected.")), (n(b[0] - a[1] / m), "arith", ("Хоёр цэгийн өндрийг сольж хэрэглэжээ.", "The heights of the two points were mixed up."))],
             (f"$A$-гийн толин дахь дүр $A'({a[0]},\\ {-a[1]})$. $A'B$ шулууны налалт ${rat(m)}$, энэ шулуун $x = {rat(r)}$ үед $x$ тэнхлэгийг огтолно.", f"The mirror image of $A$ is $A'({a[0]},\\ {-a[1]})$. The line $A'B$ has slope ${rat(m)}$ and crosses the $x$-axis at $x = {rat(r)}$."),
             ("$A$-г $x$ тэнхлэгийн хувьд тэгш хэмээр хувиргаад $B$-тэй шулуунаар холбоорой.", "Reflect $A$ in the $x$-axis and join the image to $B$ with a straight line."), [f"Eq({S(m)}*({S(r)}-({a[0]}))-{a[1]}, 0)", f"Eq({a[1]}/({S(r)}-({a[0]})), {b[1]}/({b[0]}-({S(r)})))"], fig=plane(x=x, y=y, points=[(*a, "A"), (*b, "B")]))


@X.kind("multi-step", 4, [(3, 4, 2), (-1, 6, 3), (2, 3, Q(1, 3))])
def _(x, y, m):
    m = Q(m)
    k = -1 / m
    p, q = x - y / m, x - y / k
    d = abs(p - q)
    return P(f"Перпендикуляр хоёр шулуун $P{pt(x, y)}$ цэгт огтлолцоно. Нэгнийх нь налалт ${rat(m)}$. Энэ хоёр шулуун ба $x$ тэнхлэгээр хүрээлэгдсэн гурвалжны талбайг олоорой.", f"Two perpendicular lines meet at $P{pt(x, y)}$. One of them has slope ${rat(m)}$. Find the area of the triangle formed by the two lines and the $x$-axis.",
             n(d * y / 2), [(n(d * y), "arith", ("$\\frac{1}{2}$-ийг мартжээ.", "The $\\frac{1}{2}$ was forgotten.")), (n(d), "halfway", ("Энэ нь суурийн урт. Талбайг олоорой.", "That is the length of the base. Find the area.")), (n(abs(p + q) * y / 2), "arith", ("Огтлолуудыг нэмжээ. Суурь нь тэдгээрийн хоорондох зай.", "The intercepts were added. The base is the distance between them.")), (n(d * y / 2 + y), "arith")],
             (f"Хоёр дахь налалт ${rat(k)}$. Шулуунууд $x$ тэнхлэгийг $x = {rat(p)}$ ба $x = {rat(q)}$ үед огтолно. Суурь ${rat(d)}$, өндөр ${y}$: $\\frac{{1}}{{2}} \\cdot {rat(d)} \\cdot {y} = {rat(d*y/2)}$.", f"The second slope is ${rat(k)}$. The lines cross the $x$-axis at $x = {rat(p)}$ and $x = {rat(q)}$. The base is ${rat(d)}$ and the height is ${y}$: $\\frac{{1}}{{2}} \\cdot {rat(d)} \\cdot {y} = {rat(d*y/2)}$."),
             ("Гурвалжны суурь $x$ тэнхлэг дээр байна.", "The base of the triangle lies on the $x$-axis."), [f"Eq({S(m)}*({S(p)}-({x}))+{y}, 0)", f"Eq({S(k)}*({S(q)}-({x}))+{y}, 0)", f"Eq(Abs({S(p)}-({S(q)}))*{y}/2, {S(d*y/2)})"])


@X.kind("figure", 5, [(6, 4, 2, 3), (8, 3, 2, 3), (5, 4, 2, 2)])
def _(w, h, w1, h1):
    T = w * h + w1 * h1
    m = Q(h * h, 2) / (Q(w * h) - Q(T, 2))
    X_ = h / m
    assert w1 <= X_ <= w
    pts = [(0, 0), (w, 0), (w, h), (w1, h), (w1, h + h1), (0, h + h1), (0, 0)]
    return P("$y = mx$ шулуун зурагт байгаа зургаан өнцөгтийг тэнцүү талбайтай хоёр хэсэгт хуваана. $m$-ийг олоорой.", "The line $y = mx$ cuts the hexagon in the figure into two parts of equal area. Find $m$.",
             n(m), [*([(n(1 / m), "run-over-rise")] if m != 1 else []), (n(Q(h, w)), "arith", ("Энэ шулуун зөвхөн доод тэгш өнцөгтийг хагаслана. Дээд хэсгийг бас тооцоорой.", "This line halves only the lower rectangle. Count the upper part too.")), (n(Q(h + h1, w)), "arith", ("Энэ нь бүтэн том тэгш өнцөгтийг хагаслах шулуун. Зурагт нэг булан нь байхгүй.", "This line would halve the full large rectangle. One corner of it is missing here.")), (n(Q(h, w1)), "arith", ("Дотогшоо өнцгийг дайрсан шулуун талбайг хагаслах албагүй. Талбайг бодоорой.", "The line through the inner corner need not halve the area. Work out the areas."))],
             (f"Нийт талбай ${w} \\cdot {h} + {w1} \\cdot {h1} = {T}$, хагас нь ${rat(Q(T, 2))}$. Шулуун $y = {h}$ шулуунтай $x = t$ үед огтлолцоно. Доод хэсгийн талбай ${w*h} - \\frac{{{h}t}}{{2}} = {rat(Q(T, 2))}$, иймд $t = {rat(X_)}$, $m = \\frac{{{h}}}{{t}} = {rat(m)}$.", f"The whole area is ${w} \\cdot {h} + {w1} \\cdot {h1} = {T}$ and half of it is ${rat(Q(T, 2))}$. The line meets $y = {h}$ at $x = t$. The area of the lower part is ${w*h} - \\frac{{{h}t}}{{2}} = {rat(Q(T, 2))}$, so $t = {rat(X_)}$ and $m = \\frac{{{h}}}{{t}} = {rat(m)}$."),
             ("Шулуун доод тэгш өнцөгтийн дээд талыг огтолно. Шулуунаас доош үлдэх талбайг бичээрэй.", "The line cuts the top side of the lower rectangle. Write the area below the line."), [f"Eq({w*h}-{h}*({S(X_)})/2, Rational({T}, 2))", f"Eq({S(m)}*({S(X_)}), {h})"], fig=plane(x=(0, w + 1), y=(0, h + h1 + 1), paths=[[fl(p) for p in pts]]))


@X.kind("open", 5, [(2, 3), (1, 4), (3, 4)])
def _(a, b):
    N = a * b
    ds = [d for d in range(1, N + 1) if N % d == 0]
    ps_ = [(a + d, b + N // d) for d in ds]
    assert all(Q(a, p) + Q(b, q) == 1 for p, q in ps_)
    assert len(ps_) == sum(1 for p in range(1, 500) for q in [Q(b * p, p - a) if p != a else Q(-1)] if q > 0 and q.q == 1)
    L = ",\\ ".join(f"({p};\\,{q})" for p, q in ps_).replace(";\\,", ",\\ ")
    r = len(ds)
    chk = " + ".join(f"Rational({a},{p}) + Rational({b},{q})" for p, q in ps_)
    return P(f"${pt(a, b)}$ цэгийг дайрсан шулуун тэнхлэгүүдийг $(p,\\ 0)$ ба $(0,\\ q)$ цэгт огтолно. $p$, $q$ нь натурал тоо. Ийм хэдэн шулуун байх вэ?", f"A line through ${pt(a, b)}$ crosses the axes at $(p,\\ 0)$ and $(0,\\ q)$, where $p$ and $q$ are positive integers. How many such lines are there?",
             n(r), [(n(r - 1), "arith", ("Нэг шулууныг орхижээ. $p$-г нэг нэгээр нь ихэсгэж шалгаарай.", "One line is missing. Test the values of $p$ one by one.")), *([] if r % 2 else [(n(Q(r, 2)), "arith", ("Хагасыг нь л олжээ. $(p,\\ q)$ хос бүр өөр шулуун.", "That is only half of them. Each pair $(p,\\ q)$ is a different line."))]), (n(1), "arith", ("Нэгээс олон шулуун бий. $p$-д өөр утга өгөөрэй.", "There is more than one. Try other values of $p$.")), (n(r + 1), "arith", ("Нэгийг илүү тоолжээ. $p$, $q$ хоёулаа натурал тоо байх ёстой.", "One is counted too many. Both $p$ and $q$ must be positive integers."))],
             (f"Налалтуудыг тэнцүүлбэл ${f'q - {b}' if a == 1 else F(f'q - {b}', a)} = \\frac{{{b}}}{{p - {a}}}$, иймд $(p - {a})(q - {b}) = {N}$. Боломжит $(p,\\ q)$ хос: ${L}$. Нийт ${r}$.", f"Equal slopes give ${f'q - {b}' if a == 1 else F(f'q - {b}', a)} = \\frac{{{b}}}{{p - {a}}}$, so $(p - {a})(q - {b}) = {N}$. The possible pairs $(p,\\ q)$ are ${L}$. There are ${r}$."),
             (f"$p > {a}$ байх ёстой. $q$-г $p$-ээр илэрхийлээд утгуудыг шалгаарай.", f"$p$ must be greater than ${a}$. Write $q$ in terms of $p$ and test values."), [f"Eq({chk}, {r})", f"Eq(divisor_count({N}), {r})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
