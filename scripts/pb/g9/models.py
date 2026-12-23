# -*- coding: utf-8 -*-
"""Grade 9 · Linear models, direct and inverse variation.

Skill: decide from a story, a table or a graph whether a relation is linear,
direct or inverse, find its constants and use it both ways.
What goes wrong: every relation is treated as y = kx, "y falls" is taken for
inverse, k is divided out where it should be multiplied, start and rate are
swapped, and the model is used where it no longer describes anything.
Can do it: picks the model from the structure of the situation, finds the
constants from one or two readings, predicts, and checks that the answer fits.
"""
from bank_kit import F, P, Part, S, W, WHY, big, dec, geo_fig, lin, par, plane, polygon, pt, rat, scatter, seg, sg, table
from sympy import Rational as Q

UNIT, PREFIX = "linear-models-and-variation", "g9-lm"
TITLE = ("Шугаман загвар ба пропорционал хамаарал", "Linear Models & Variation")
BLURB = ("Бодит байдлыг шугаман загвараар дүрслэх, хоёр хэмжилтээс загвар зохиох, шууд ба урвуу пропорционал хамаарлыг таньж ашиглах.",
         "Describing real situations with linear models, building a model from two readings, and recognising and using direct and inverse variation.")
MASTERY = {
    "skill": ("Өгүүлбэр, хүснэгт, графикаас хамаарал нь шугаман, шууд эсвэл урвуу пропорционал болохыг таньж, тогтмолуудыг нь олж, загвараа хоёр тийш нь ашиглана.",
              "Tell from a story, a table or a graph whether a relation is linear, direct or inverse, find its constants and use it in both directions."),
    "mistakes": [
        ("Шугаман хамаарал бүрийг $y = kx$ гэж үзэх.", "Treating every linear relation as $y = kx$."),
        ("$y$ буурч байвал урвуу пропорционал гэж шууд дүгнэх.", "Calling a relation inverse just because $y$ falls."),
        ("Урвуу хамаарлын $k$-г үржүүлэхийн оронд хувааж олох.", "Dividing instead of multiplying to find $k$ in inverse variation."),
        ("Эхний утга ба өөрчлөлтийн хурдыг солих.", "Swapping the starting value and the rate."),
        ("Загварыг утга учраа алдсан хэсэгт нь ашиглах.", "Using a model where it no longer makes sense."),
    ],
    "canDo": ("Нөхцөлийн бүтцээс загвараа сонгож, нэг юм уу хоёр хэмжилтээс тогтмолуудыг олж, таамаглал хийгээд хариу нь нөхцөлд тохирч байгааг шалгана.",
              "Pick the model from the structure of the situation, find its constants from one or two readings, predict, and check that the answer fits."),
}
WHY.update({
    "treated-as-direct": ("Шууд пропорционал гэж үзжээ. Энд тийм биш.", "It was treated as direct variation. It is not."),
    "treated-as-inverse": ("Урвуу пропорционал гэж үзжээ. Энд тийм биш.", "It was treated as inverse variation. It is not."),
    "forgot-start": ("Эхний утгыг тооцоогүй байна.", "The starting value was left out."),
    "swap-start-rate": ("Эхний утга ба өөрчлөлтийн хурдыг сольжээ.", "The starting value and the rate are swapped."),
    "sign-of-rate": ("Өсөж байна уу, буурч байна уу? Тэмдгийг шалгаарай.", "Is it rising or falling? Check the sign."),
    "k-upside-down": ("Хуваалтыг урвуу хийжээ.", "The division is upside down."),
    "partial-answer": ("Энэ нь завсрын хариу. Асуултыг дахин уншаарай.", "That is a halfway result. Read the question again."),
    "one-step-off": ("Нэг алхмаар зөрсөн байна.", "One step out."),
    "added-instead": ("Энд нэмж, хасаж шилжихгүй, үржүүлж, хувааж шилжинэ.", "Here you multiply or divide, not add or subtract."),
    "wrong-type": ("$\\frac{y}{x}$, $xy$ хоёрын аль нэг нь тогтмол эсэхийг шалгаарай.", "Check whether $\\frac{y}{x}$ or $xy$ is constant."),
    "wrong-reason": ("Энэ нь энд гарсан алдаа биш.", "That is not the mistake made here."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "start-sign": ("Эхний утгыг буруу тэмдэгтэй авчээ.", "The starting value has the wrong sign."),
    "wrong-count": ("Дахин нэг бүрчлэн тоолоорой.", "List them one by one and count again."),
})
XL, YL = ("x", "x"), ("y", "y")


def u(v, mn, en):
    """A value with its unit in both languages; v is a number or ready LaTeX."""
    v = v if isinstance(v, str) else (dec(v) if Q(v).q in (2, 4, 5, 10, 20, 25, 100) else big(v) if Q(v).q == 1 else rat(v))
    return (f"${v}$ {mn}", f"${v}$ {en}")


def tab(xs, ys, x="x", y="y"):
    f = lambda v: f"${v}$" if isinstance(v, str) else f"${rat(v)}$"
    return table([f"${x}$", *map(f, xs)], [[f"${y}$", *map(f, ys)]])


def back(b, m, x="t"):
    m = Q(m)
    c = "" if abs(m) == 1 else dec(abs(m))
    return f"{big(b)} {'-' if m < 0 else '+'} {c}{x}"


def inv(k, x="x"):
    k = Q(k)
    return ("-" if k < 0 else "") + F(rat(abs(k)), x)


def curve(k, lo, hi, n=48):
    """The branch y = k/x from lo to hi, as joined-up points."""
    return [(round(float(lo * (Q(hi) / lo) ** Q(i, n)), 4), round(float(k / (lo * (Q(hi) / lo) ** Q(i, n))), 4)) for i in range(n + 1)]


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Загвар зохиох", "Building a model"),
         ("Эхний утга ба өөрчлөлтийн хурдыг олж, шугаман загвар бичнэ.", "Find the starting value and the rate, then write the linear model."),
         ("Өгүүлбэр, графикаас шугаман загвар зохиож, утгыг нь тайлбарлах.", "Build a linear model from a story or a graph and interpret it."),
         ("Эхний утга нь сул гишүүн, нэгж тутмын өөрчлөлт нь хувьсагчийн коэффициент.", "The starting value is the constant, the change per unit is the coefficient of the variable."))


@A.kind("modelling", 1, [(86, -2), (4, 3), (120, -5)])
def _(b, m):
    d = ("доошилно", "goes down") if m < 0 else ("дээшилнэ", "goes up")
    e = back(b, m)
    return P(f"Дрон газраас ${b}$ м өндөрт байна. Секунд тутамд ${abs(m)}$ м {d[0]}. $t$ секундийн дараах өндөр $h$-ийн томьёог бичээрэй.",
             f"A drone is ${b}$ m above the ground and {d[1]} ${abs(m)}$ m every second. Write a formula for its height $h$ after $t$ seconds.",
             f"$h = {e}$", [(f"$h = {back(b, -m)}$", "sign-of-rate"), (f"$h = {back(abs(m), b if m > 0 else -b)}$", "swap-start-rate"), (f"$h = {abs(m)}t$", "forgot-start"), (f"$h = {b + m}t$", "swap-start-rate")],
             (f"$t = 0$ үед өндөр ${b}$, секунд бүрд ${abs(m)}$ нэгжээр {'буурна' if m < 0 else 'өснө'}: $h = {e}$.", f"At $t = 0$ the height is ${b}$ and it {'falls' if m < 0 else 'rises'} by ${abs(m)}$ each second: $h = {e}$."),
             ("Нэг секундийн дараа өндөр хэд болох вэ?", "What is the height after one second?"), [f"Eq({b} + ({m})*0, {b})", f"Eq(({b} + ({m})*3) - ({b} + ({m})*2), {m})"])


@A.kind("figure", 2, [(90, 15, 4), (80, 10, 5), (140, 20, 4)])
def _(b, m, s):
    x = Q(b, m)
    f = scatter([(0, b), (2, b - 2 * m)], (0, 9), (0, b + m), ("Цаг", "Hours"), ("Литр", "Litres"), 1, m)
    for g in f:
        g["plane"]["paths"] = [[[0, b], [s, b - m * s]]]
    return P(f"Савнаас ус жигд гоожиж байна. Графикт эхний ${s}$ цагийг дүрсэлжээ. Сав хоосрох хүртэл нийт хэдэн цаг болох вэ?",
             f"Water leaks steadily from a tank. The graph shows the first ${s}$ hours. How many hours does it take in all for the tank to empty?",
             u(x, "цаг", "hours"), [(u(x - s, "цаг", "hours"), "partial-answer", ("Энэ нь графикийн төгсгөлөөс хойш үлдсэн хугацаа.", "That is the time left after the graph ends.")), (u(x + 1, "цаг", "hours"), "one-step-off"), (u(m, "цаг", "hours"), "swap-start-rate", ("Энэ нь цагт гоожих усны хэмжээ (литр), хугацаа биш.", "That is how many litres leak in an hour, not a time.")), (u(x - 1, "цаг", "hours"), "one-step-off")],
             (f"Эхэндээ ${b}$ литр, цаг тутамд ${m}$ литр гоожно. $V = {b} - {m}t = 0$, $t = {x}$.", f"It starts at ${b}$ litres and loses ${m}$ litres an hour. $V = {b} - {m}t = 0$, so $t = {x}$."),
             ("Нэг цагт хэдэн литр гоожиж байна вэ?", "How many litres leak in one hour?"), [f"Eq({b} - {m}*{x}, 0)"], fig=f)


@A.kind("explain", 1, [(2000, 750, 4), (5000, 1200, 3), (3500, 400, 6)])
def _(b, m, k):
    return P(f"Ном хэвлэж хавтаслах төлбөр $C = {m}n + {b}$ төгрөг, $n$ нь хуудасны тоо. Номд ${k}$ хуудас нэмбэл төлбөр хэдээр өсөх вэ?",
             f"Printing and binding a book costs $C = {m}n + {b}$ tugriks, where $n$ is the number of pages. By how much does the cost rise if the book gets ${k}$ more pages?",
             u(m * k, "төгрөг", "tugriks"), [(u(m * k + b, "төгрөг", "tugriks"), "forgot-start", ("Эхний төлбөр аль хэдийн орсон, дахин нэмэгдэхгүй.", "The fixed fee is already paid. It is not added again.")), (u(m, "төгрөг", "tugriks"), "partial-answer", ("Энэ нь нэг хуудасны нэмэгдэл.", "That is the rise for one page.")), (u(b * k, "төгрөг", "tugriks"), "swap-start-rate")],
             (f"Хуудас тутамд ${m}$ төгрөг нэмэгдэнэ: ${m} \\cdot {k} = {big(m*k)}$. ${b}$ өөрчлөгдөхгүй.", f"Each page adds ${m}$ tugriks: ${m} \\cdot {k} = {big(m*k)}$. The ${b}$ does not change."),
             ("Аль тоо хуудасны тооноос хамаарах вэ?", "Which number depends on how many pages there are?"), [f"Eq(({m}*(20 + {k}) + {b}) - ({m}*20 + {b}), {m*k})"])


@A.kind("modelling", 2, [(90, 12, 30), (85, 15, 25), (96, 9, 15)])
def _(b, m, y):
    t = Q(b - y, m)
    return P(f"Утас ${b}$ хувь цэнэгтэй, видео үзэхэд цагт ${m}$ хувь буурна. Цэнэг ${y}$ хувь болтол хэдэн цаг видео үзэх боломжтой вэ?",
             f"A phone is at ${b}$ percent and loses ${m}$ percent per hour of video. For how many hours can you watch before it reaches ${y}$ percent?",
             u(t, "цаг", "hours"), [(u(Q(b, m), "цаг", "hours"), "partial-answer", ("Энэ нь цэнэг бүрэн дуусах хугацаа.", "That is when the charge runs out completely.")), (u(Q(b + y, m), "цаг", "hours"), "sign-of-rate"), (u(b - y, "цаг", "hours"), "partial-answer", ("Энэ нь зарцуулах цэнэг. Хурдад нь хуваана.", "That is the charge used. Divide by the rate.")), (u(t + 1, "цаг", "hours"), "one-step-off")],
             (f"${b} - {m}t = {y}$, ${m}t = {b-y}$, $t = {t}$.",) * 2, ("Цэнэг нийт хэдэн хувиар буурах вэ?", "By how many percent does the charge drop in all?"), [f"Eq({b} - {m}*{S(t)}, {y})"])


@A.kind("explain", 3, [(24, 3), (30, 4), (18, Q(3, 2))])
def _(b, m):
    e = Q(b, 1) / m
    return P(f"Лааны өндрийг (см) $h = {back(b, -m)}$ загвараар илэрхийлнэ, $t$ нь асаснаас хойших цаг. $t$-ийн ямар утгад загвар утга учиртай вэ? Давхар тэнцэтгэл бишээр бичээрэй.",
             f"The height of a candle (cm) is modelled by $h = {back(b, -m)}$, where $t$ is the hours since it was lit. For which $t$ does the model make sense? Write a double inequality.",
             f"$0 \\le t \\le {dec(e)}$", [(f"$0 \\le t \\le {b}$", "swap-start-rate", ("Энэ нь лааны анхны өндөр.", "That is the height of the new candle.")), (f"$t \\ge {dec(e)}$", "sign-of-rate", ("Энэ үед өндөр сөрөг гарна.", "Then the height comes out negative.")), (f"$t \\ge 0$", "partial-answer", ("Лаа хэзээ нэгэн цагт дуусна.", "The candle runs out at some point."))],
             (f"Хугацаа сөрөг биш, өндөр ч сөрөг биш. ${back(b, -m)} = 0$ үед $t = {dec(e)}$.", f"Neither the time nor the height can be negative. ${back(b, -m)} = 0$ when $t = {dec(e)}$."),
             ("Лаа хэзээ дуусах вэ?", "When does the candle run out?"), [f"Eq({b} - {S(m)}*{S(e)}, 0)", f"{b} - {S(m)}*({S(e)} + 1) < 0"])


@A.kind("multi-step", 3, [(4000, 3, 1000), (5000, 2, 1500), (6000, 4, 1200)])
def _(b, f, m):
    c = b - f * m
    return P(f"Такси эхний ${f}$ км-т нийт ${b}$ төгрөг, түүнээс цааш км тутамд ${m}$ төгрөг авна. $n$ км явсан хүний төлбөр $C$-г хамгийн хялбар хэлбэрээр бичээрэй, $n \\ge {f}$.",
             f"A taxi charges ${b}$ tugriks in total for the first ${f}$ km and ${m}$ tugriks for every km after that. Write the fare $C$ for $n$ km in simplest form, for $n \\ge {f}$.",
             f"$C = {lin(m, c, 'n')}$", [(f"$C = {lin(m, b, 'n')}$", "forgot-start", (f"Эхний ${f}$ км-ийг давхар тооцжээ.", f"The first ${f}$ km were charged twice.")), (f"$C = {lin(m, b + f*m, 'n')}$", "start-sign"), (f"$C = {lin(b, -f*m, 'n')}$", "swap-start-rate"), (f"$C = {m}n$", "forgot-start")],
             (f"Нэмэлт зам $n - {f}$ км: $C = {b} + {m}(n - {f}) = {lin(m, c, 'n')}$.", f"The extra distance is $n - {f}$ km: $C = {b} + {m}(n - {f}) = {lin(m, c, 'n')}$."),
             (f"${f}$ км-ээс цааш хэдэн километр явсан бэ? $n$-ээр бичээрэй.", f"How many km are there beyond ${f}$? Write it with $n$."), [f"Eq({m}*{f} + {c}, {b})", f"Eq({m}*({f} + 5) + {c}, {b} + {m}*5)"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Хоёр хэмжилтээс загвар гаргах", "A model from two readings"),
         ("Эхлээд өөрчлөлтийн хурдыг, дараа нь эхний утгыг олно.", "Find the rate first, then the starting value."),
         ("Хоёр хэмжилтээс шугаман загвар зохиож, таамаглал хийж, шалгах.", "Build a linear model from two readings, predict and check."),
         ("Утгын өөрчлөлтийг хувьсагчийн өөрчлөлтөд хувааж $m$-ийг, нэг хэмжилтийг орлуулж $b$-г олно.", "Divide the change in value by the change in the variable to get $m$, then substitute one reading to get $b$."))


def two(a, y1, c, y2):
    m = Q(y2 - y1, c - a)
    return m, y1 - m * a


@B.kind("stripped-drill", 1, [(100, 41, 250, 29), (150, 52, 400, 27), (50, 44, 300, 14)])
def _(a, y1, c, y2):
    v = Q(y1 - y2, c - a) * 100
    return P(f"Машин ${a}$ км яваад ${y1}$ литр, ${c}$ км яваад ${y2}$ литр түлштэй үлджээ. ${100}$ км тутамд хэдэн литр түлш зарцуулж байна вэ?",
             f"A car had ${y1}$ litres of fuel left after ${a}$ km and ${y2}$ litres after ${c}$ km. How many litres does it use per ${100}$ km?",
             u(v, "литр", "litres"), [(u(y1 - y2, "литр", "litres"), "partial-answer", (f"Энэ нь ${c-a}$ км-т зарцуулсан түлш.", f"That is the fuel for ${c-a}$ km.")), (u(Q(y2 * 100, c), "литр", "litres"), "treated-as-direct", ("Үлдсэн биш, зарцуулсан түлшийг бодно.", "Use the fuel spent, not the fuel left.")), (u(v + 2, "литр", "litres"), "arith"), (u(Q(c - a, y1 - y2), "литр", "litres"), "k-upside-down")],
             (f"${c} - {a} = {c-a}$ км-т ${y1} - {y2} = {y1-y2}$ литр. ${F(y1-y2, c-a)} \\cdot 100 = {dec(v)}$.", f"${y1} - {y2} = {y1-y2}$ litres for ${c} - {a} = {c-a}$ km. ${F(y1-y2, c-a)} \\cdot 100 = {dec(v)}$."),
             ("Хоёр хэмжилтийн хооронд хэдэн километр явж, хэдэн литр зарцуулсан бэ?", "How far did it go, and how much fuel did it use, between the two readings?"), [f"Eq(Rational({y1-y2},{c-a})*100, {S(v)})"])


@B.kind("modelling", 2, [(20, 14, 50, 20), (30, 17, 70, 25), (40, 22, 100, 37)])
def _(a, y1, c, y2):
    m, b = two(a, y1, c, y2)
    return P(f"Пүршинд ${a}$ г ачаа өлгөхөд урт нь ${y1}$ см, ${c}$ г өлгөхөд ${y2}$ см болов. Урт нь ачаанаас шугаман хамаарна. Ачаагүй пүршний уртыг олоорой.",
             f"A spring is ${y1}$ cm long with a ${a}$ g weight and ${y2}$ cm long with a ${c}$ g weight. Its length depends linearly on the weight. How long is the spring with no weight?",
             u(b, "см", "cm"), [(u(y1 - (y2 - y1), "см", "cm"), "one-step-off", (f"Ачаа ${c-a}$ биш, ${a}$ граммаар буурна.", f"The weight drops by ${a}$ g, not ${c-a}$ g.")), (u(y2 - y1, "см", "cm"), "partial-answer"), (u(0, "см", "cm"), "treated-as-direct"), (u(y1 + m * a, "см", "cm"), "sign-of-rate")],
             (f"Нэг граммд ${F(y2-y1, c-a)} = {dec(m)}$ см сунана. ${y1} - {dec(m)} \\cdot {a} = {b}$ см.", f"It stretches ${F(y2-y1, c-a)} = {dec(m)}$ cm per gram. ${y1} - {dec(m)} \\cdot {a} = {b}$ cm."),
             ("Нэг граммд хэдэн см сунаж байна вэ?", "How much does it stretch per gram?"), [f"Eq({S(m)}*{a} + {b}, {y1})", f"Eq({S(m)}*{c} + {b}, {y2})"])


@B.kind("figure", 2, [((2, 10), (6, 22)), ((1, 8), (5, 16)), ((2, 16), (6, 4))])
def _(p, q):
    m, b = two(*p, *q)
    return P("Хоёр хэмжилтийг цэгээр тэмдэглэжээ. Хамаарал шугаман бол $y$-ийг $x$-ээр илэрхийлсэн томьёог бичээрэй.", "Two readings are plotted. The relation is linear. Write the formula for $y$ in terms of $x$.",
             f"$y = {lin(m, b)}$", [(f"$y = {lin(m, p[1])}$", "forgot-start", ("Энэ $y$ нь $x = 0$ үеийнх биш.", "That $y$ is not the one for $x = 0$.")), (f"$y = {lin(-m, p[1] + m*p[0])}$", "sign-of-rate"), (f"$y = {lin(b, m)}$", "swap-start-rate"), (f"$y = {lin(m, 0)}$", "treated-as-direct")],
             (f"$m = {F(q[1]-p[1], q[0]-p[0])} = {m}$. $x = {p[0]}$, $y = {p[1]}$ үед $b = {p[1]} - ({m*p[0]}) = {b}$.", f"$m = {F(q[1]-p[1], q[0]-p[0])} = {m}$. From $x = {p[0]}$, $y = {p[1]}$: $b = {p[1]} - ({m*p[0]}) = {b}$."),
             ("Хоёр цэгийн координатыг эхлээд уншаарай.", "Read the coordinates of the two points first."), [f"Eq({m}*{x} + ({b}), {y})" for x, y in (p, q)], fig=scatter([p, q], (0, 8), (0, 24), XL, YL, 1, 2))


@B.kind("compare", 3, [(2, 60, 5, 120, 7, 150), (1, 35, 4, 80, 6, 118), (3, 90, 8, 50, 10, 30)])
def _(a, y1, c, y2, n, real):
    m, b = two(a, y1, c, y2)
    v = m * n + b
    d = v - real
    if d == 0:
        real += 4
        d = v - real
    more, less = ("их", "too high"), ("бага", "too low")
    A1, A0 = (more, less) if d > 0 else (less, more)
    B1 = more if y2 > real else less
    j = lambda x, w: (f"${x}$ градусаар {w[0]}", f"${x}$ degrees {w[1]}")
    return P(f"Зуухны халуун ${a}$ минутад ${y1}$, ${c}$ минутад ${y2}$ градус байв. Шугаман загвараар ${n}$ минутын халууныг таамаглаарай. Бодит халуун ${real}$ градус байсан. Таамаг үүнээс хэдэн градусаар их, эсвэл бага гарсан бэ?",
             f"An oven was at ${y1}$ degrees after ${a}$ minute{'s' if a != 1 else ''} and ${y2}$ degrees after ${c}$ minutes. Predict the temperature at ${n}$ minutes with a linear model. It was really ${real}$ degrees. How much too high or too low was the prediction?",
             j(abs(d), A1), [(j(abs(d), A0), "sign-of-rate", ("Таамгаас бодит утгыг хасна.", "Subtract the real value from the prediction.")), (j(abs(d) + abs(m), A1), "one-step-off"), (j(abs(y2 - real), B1), "partial-answer", ("Хоёр дахь хэмжилттэй биш, таамагтай жишнэ.", "Compare with the prediction, not with the second reading.")), (j(abs(m), A1), "partial-answer")],
             (f"Минутад ${m}$ градусаар өөрчлөгдөнө. Таамаг: ${y2} + ({m}) \\cdot {n-c} = {v}$. ${v} - {real} = {d}$.", f"The rate is ${m}$ degrees a minute. Prediction: ${y2} + ({m}) \\cdot {n-c} = {v}$. ${v} - {real} = {d}$."),
             ("Эхлээд загвараар таамгаа олоорой.", "Work out the prediction first."), [f"Eq(Rational({y2-y1},{c-a})*({n} - {c}) + {y2}, {v})", f"Eq({v} - {real}, {d})"])


@B.kind("modelling", 2, [(2018, 640, 2022, 760), (2015, 900, 2021, 780), (2016, 450, 2024, 650)])
def _(a, y1, c, y2):
    m = Q(y2 - y1, c - a)
    return P(f"Сургууль ${a}$ онд ${y1}$, ${c}$ онд ${y2}$ сурагчтай байв. Тоо нь жигд өөрчлөгддөг. $x$ нь ${a}$ оноос хойш өнгөрсөн жил бол сурагчдын тоо $y$-ийн загварыг бичээрэй.",
             f"A school had ${y1}$ pupils in ${a}$ and ${y2}$ in ${c}$. The number changes steadily. If $x$ is the number of years since ${a}$, write a model for the number of pupils $y$.",
             f"$y = {lin(m, y1)}$", [(f"$y = {lin(y2-y1, y1)}$", "partial-answer", (f"Энэ нь ${c-a}$ жилийн өөрчлөлт.", f"That is the change over ${c-a}$ years.")), (f"$y = {lin(m, y2)}$", "forgot-start", ("$x = 0$ үед эхний оны тоо гарах ёстой.", "At $x = 0$ the model must give the first year's number.")), (f"$y = {lin(-m, y1)}$", "sign-of-rate"), (f"$y = {lin(y1, m)}$", "swap-start-rate")],
             (f"Жилд ${F(y2-y1, c-a)} = {m}$. $x = 0$ үед ${y1}$, иймд $y = {lin(m, y1)}$.", f"Per year: ${F(y2-y1, c-a)} = {m}$. At $x = 0$ it is ${y1}$, so $y = {lin(m, y1)}$."),
             (f"${a}$ онд $x$ хэдтэй тэнцүү вэ?", f"What is $x$ in ${a}$?"), [f"Eq({m}*({c}-{a}) + {y1}, {y2})"])


@B.kind("multi-step", 3, [(20, 170, 40), (10, 260, 30), (30, 130, 70)])
def _(lo, hi, c):
    m = Q(hi - lo, 100)
    v = m * c + lo
    return P(f"Шинэ термометр мөс хайлахад (${0}$ градус) ${lo}$, ус буцлахад (${100}$ градус) ${hi}$ гэж заадаг. Хуваарь нь жигд. ${c}$ градуст хэд гэж заах вэ?",
             f"A new thermometer reads ${lo}$ when ice melts (${0}$ degrees) and ${hi}$ when water boils (${100}$ degrees). Its scale is even. What does it read at ${c}$ degrees?",
             f"${v}$", [(f"${rat(m*c)}$", "forgot-start"), (f"${rat(Q(hi*c, 100))}$", "treated-as-direct"), (f"${c + lo}$", "added-instead", ("Нэг градуст яг нэг хуваарь харгалзахгүй.", "One degree is not one mark on this scale.")), (f"${rat(v + m)}$", "one-step-off")],
             (f"Нэг градуст ${F(f'{hi} - {lo}', 100)} = {dec(m)}$ хуваарь. ${lo} + {dec(m)} \\cdot {c} = {v}$.", f"One degree is ${F(f'{hi} - {lo}', 100)} = {dec(m)}$ marks. ${lo} + {dec(m)} \\cdot {c} = {v}$."),
             ("Нэг градуст хэдэн хуваарь харгалзах вэ?", "How many marks is one degree?"), [f"Eq({S(m)}*100 + {lo}, {hi})", f"Eq({S(m)}*{c} + {lo}, {v})"])


@B.kind("figure", 3, [((1, 3, 4, 7), 4, 3, 2, 21), ((0, 2, 5, 6), -3, 30, 2, 18), ((2, 3, 6, 8), 5, -4, 1, 13)])
def _(xs, m, b, i, w):
    ys = [m * x + b for x in xs]
    v, x0 = ys[i], xs[i]
    ys[i] = w
    ans = lambda x, y: f"$x = {x},\\ y = {y}$"
    o = [j for j in range(4) if j != i]
    return P(f"Дөрвөн хэмжилтийн гурав нь нэг шулуун дээр оршино, нэг $y$ нь буруу бичигджээ. Тэр баганыг засаж бичээрэй.{tab(xs, ys)}",
             f"Three of these four readings lie on one line, and one $y$ was written down wrong. Write that column correctly.{tab(xs, ys)}",
             ans(x0, v), [(ans(x0, w), "wrong-reason", ("Энэ нь хүснэгтэд байгаа буруу утга.", "That is the wrong value already in the table.")), (ans(x0, v + m), "one-step-off"), (ans(x0, v - m), "one-step-off"), (ans(xs[o[0]], ys[o[0]] + 1), "wrong-reason")],
             (f"${pt(xs[o[0]], ys[o[0]])}$, ${pt(xs[o[1]], ys[o[1]])}$, ${pt(xs[o[2]], ys[o[2]])}$ цэгүүд $y = {lin(m, b)}$ шулуун дээр оршино. $x = {x0}$ үед $y = {v}$.", f"${pt(xs[o[0]], ys[o[0]])}$, ${pt(xs[o[1]], ys[o[1]])}$ and ${pt(xs[o[2]], ys[o[2]])}$ are on $y = {lin(m, b)}$. At $x = {x0}$, $y = {v}$."),
             ("Хөрш хоёр баганын хооронд $x$ нэгээр өсөхөд $y$ хэдээр өөрчлөгдөхийг олоорой.", "Between neighbouring columns, find how much $y$ changes when $x$ goes up by one."),
             [*[f"Eq({m}*{xs[j]} + ({b}), {ys[j]})" for j in o], f"Eq({m}*{x0} + ({b}), {v})", f"Ne({w}, {v})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Шууд пропорционал хамаарал", "Direct variation"),
         ("Шууд пропорционал бол $y = kx$, харьцаа $\\frac{y}{x}$ тогтмол.", "In direct variation $y = kx$, so the ratio $\\frac{y}{x}$ is constant."),
         ("Шууд пропорционал хамаарлын коэффициентыг олж, утгыг тооцох.", "Find the constant of a direct variation and use it."),
         ("$y$-ийг $x$-д хувааж $k$-г олно.", "Divide $y$ by $x$ to get $k$."))


@C.kind("direct", 1, [(12, 51), (14, 35), (15, -9)])
def _(x, y):
    k = Q(y, x)
    return P(f"$y$ нь $x$-тэй шууд пропорционал, $x = {x}$ үед $y = {y}$. $y$-ийг $x$-ээр илэрхийлсэн томьёог бичээрэй.", f"$y$ varies directly with $x$, and $y = {y}$ when $x = {x}$. Write the formula for $y$ in terms of $x$.",
             f"$y = {lin(k, 0)}$", [(f"$y = {lin(1/k, 0)}$", "k-upside-down"), (f"$y = {lin(1, y-x)}$", "added-instead"), (f"$y = {inv(x*y)}$", "treated-as-inverse"), (f"$y = {lin(-k, 0)}$", "sign-of-rate")],
             (f"$k = {F(y, x) if y > 0 else '-' + F(-y, x)} = {rat(k)}$.",) * 2, ("$y = kx$ гэж бичээд утгуудыг орлуулаарай.", "Write $y = kx$ and substitute."), [f"Eq({S(k)}*{x}, {y})"])


@C.kind("stripped-drill", 2, [("4y = 6x", Q(3, 2), "4*y - 6*x"), ("2x - 5y = 0", Q(2, 5), "2*x - 5*y"), ("\\frac{x}{3} = \\frac{y}{12}", Q(4), "4*x - y")])
def _(e, k, c):
    return P(f"${e}$ бол $y$ нь $x$-тэй шууд пропорционал. Зөвхөн пропорционал коэффициент $k$-г бичээрэй.", f"If ${e}$, then $y$ varies directly with $x$. Write only the constant $k$.",
             f"$k = {rat(k)}$", [(f"$k = {rat(1/k)}$", "k-upside-down"), (f"$k = {rat(-k)}$", "sign-of-rate"), (f"$k = {rat(k + 1)}$", "arith"), (f"$k = {rat(k*2)}$", "arith")],
             (f"$y$-ийг ганцааранг нь үлдээвэл $y = {lin(k, 0)}$.", f"With $y$ alone, $y = {lin(k, 0)}$."), ("$y$-ийг тэнцэтгэлийн нэг талд ганцааранг нь үлдээгээрэй.", "Get $y$ alone on one side."), [f"Eq(({c}).subs(y, {S(k)}*x), 0)"])


@C.kind("figure", 2, [(Q(3, 2), 2, 20), (Q(-2, 3), 3, 24), (Q(5, 2), 2, 18)])
def _(k, x, n):
    y, v = k * x, k * n
    return P(f"Графикт шууд пропорционал хамаарлыг дүрсэлжээ. $x = {n}$ үед $y$ хэд байх вэ?", f"The graph shows a direct variation. What is $y$ when $x = {n}$?",
             f"${v}$", [(f"${rat(n/k)}$", "k-upside-down"), (f"${-v}$", "sign-of-rate"), (f"${n + y - x}$", "added-instead"), (f"${rat(v + k)}$", "one-step-off")],
             (f"Шулуун ${pt(x, y)}$ цэгийг дайрна: $k = {rat(k)}$. $y = {rat(k)} \\cdot {n} = {v}$.", f"The line passes through ${pt(x, y)}$: $k = {rat(k)}$. $y = {rat(k)} \\cdot {n} = {v}$."),
             ("Тэмдэглэсэн цэгээс $k$-г олоорой.", "Get $k$ from the marked point."), [f"Eq(Rational({y},{x})*{n}, {v})"], fig=plane(lines=[(k, 0)], points=[(x, int(y))]))


@C.kind("explain", 2, [(50, 20), (120, -25), (36, 50)])
def _(y, p):
    v = Q(y * (100 + p), 100)
    ins = {20: "оор", -25: "аар", 50: "аар"}[p]
    w = ("ихсэхэд", "increases") if p > 0 else ("буурахад", "decreases")
    return P(f"$y$ нь $x$-тэй шууд пропорционал бөгөөд одоо $y = {y}$. $x$ нь ${abs(p)}$ хувиар {w[0]} $y$ хэд болох вэ?", f"$y$ varies directly with $x$ and right now $y = {y}$. What does $y$ become when $x$ {w[1]} by ${abs(p)}$ percent?",
             f"${v}$", [(f"${y + p}$", "added-instead", ("Хувийг тоо шиг нэмж, хасаж болохгүй.", "A percentage is not added or subtracted like a number.")), (f"${rat(Q(y*(100 - p), 100))}$", "treated-as-inverse", ("Шууд хамааралд хоёр хэмжигдэхүүн нэг зүгт өөрчлөгдөнө.", "In direct variation both quantities move the same way.")), (f"${abs(v - y)}$", "partial-answer", ("Энэ нь зөвхөн өөрчлөлт.", "That is only the change.")), (f"${y}$", "wrong-reason", ("$x$ өөрчлөгдвөл $y$ мөн өөрчлөгдөнө.", "When $x$ changes, $y$ changes too."))],
             (f"$x$-ийг ${dec(Q(100+p, 100))}$-{ins} үржүүлбэл $y$ мөн ${dec(Q(100+p, 100))}$-{ins} үржигдэнэ: ${y} \\cdot {dec(Q(100+p, 100))} = {v}$.", f"$x$ is multiplied by ${dec(Q(100+p, 100))}$, so $y$ is too: ${y} \\cdot {dec(Q(100+p, 100))} = {v}$."),
             ("$x$ ямар тоогоор үржигдэв?", "What number was $x$ multiplied by?"), [f"Eq({y}*Rational({100+p},100), {v})"])


@C.kind("compare", 2, [((2, 4, 6), (5, 10, 15), (5, 9, 13)), ((3, 6, 9), (8, 14, 20), (7, 14, 21)), ((4, 8, 10), (6, 12, 15), (6, 10, 12))])
def _(xs, a, b):
    ra = Q(a[0], xs[0])
    isa = all(Q(y, x) == ra for x, y in zip(xs, a))
    L, k = ("A", ra) if isa else ("B", Q(b[0], xs[0]))
    o = "B" if isa else "A"
    oth = b if isa else a
    f = lambda v: f"${v}$"
    T = table(["$x$", *map(f, xs)], [["$y_A$", *map(f, a)], ["$y_B$", *map(f, b)]])
    j = lambda s, v: f"${s},\\ k = {rat(v)}$"
    return P(f"$A$, $B$ хоёр хамаарлын зөвхөн нэг нь шууд пропорционал. Тэр хамаарлын үсэг ба $k$-г бичээрэй.{T}", f"Only one of the relations $A$ and $B$ is a direct variation. Write its letter and its $k$.{T}",
             j(L, k), [(j(o, Q(oth[0], xs[0])), "wrong-type", ("Энэ хамаарлын харьцаа багана бүрд ижил биш.", "This ratio is not the same in every column.")), (j(L, 1/k), "k-upside-down"), (j(o, oth[1] - oth[0]), "treated-as-direct", ("Жигд өсөх нь хангалтгүй, харьцаа тогтмол байх ёстой.", "Steady growth is not enough. The ratio must be constant."))],
             (f"$\\frac{{y}}{{x}}$ харьцаа ${L}$-д бүгд ${rat(k)}$. ${o}$-д ${F(oth[0], xs[0])} \\ne {F(oth[1], xs[1])}$.", f"The ratio $\\frac{{y}}{{x}}$ is always ${rat(k)}$ in ${L}$. In ${o}$, ${F(oth[0], xs[0])} \\ne {F(oth[1], xs[1])}$."),
             ("Багана бүрд $y$-ийг $x$-д хуваагаарай.", "Divide $y$ by $x$ in every column."), [*[f"Eq(Rational({y},{x}), {S(k)})" for x, y in zip(xs, a if isa else b)], f"Ne(Rational({oth[0]},{xs[0]}), Rational({oth[1]},{xs[1]}))"])


@C.kind("reverse", 2, [(4, 10, 25, 14), (6, 9, 30, 8), (8, -6, -15, 12)])
def _(x, y, y2, x3):
    k = Q(y, x)
    a, b = y2 / k, k * x3
    j = lambda p, q: f"$a = {rat(p)},\\ b = {rat(q)}$"
    T = tab((x, "a", x3), (y, y2, "b"))
    return P(f"$y$ нь $x$-тэй шууд пропорционал. $a$, $b$-г олоорой.{T}", f"$y$ varies directly with $x$. Find $a$ and $b$.{T}",
             j(a, b), [(j(y2 * k, Q(x3) / k), "k-upside-down"), (j(x + y2 - y, y + x3 - x), "added-instead"), (j(Q(x*y, y2), Q(x*y, x3)), "treated-as-inverse"), (j(b, a), "wrong-reason", ("Хоёр утгын байрыг сольжээ.", "The two values are swapped."))],
             (f"$k = {rat(k)}$. $a = {y2} : {par(k)} = {a}$, $b = {rat(k)} \\cdot {x3} = {b}$.", f"$k = {rat(k)}$. $a = {y2} : {par(k)} = {a}$, $b = {rat(k)} \\cdot {x3} = {b}$."),
             ("Бүтэн баганаас $k$-г олоорой.", "Get $k$ from the complete column."), [f"Eq({S(k)}*{a}, {y2})", f"Eq({S(k)}*{x3}, {b})", f"Eq({S(k)}*{x}, {y})"])


@C.kind("multi-step", 3, [(3, 5, 40), (2, 7, 63), (4, 6, 25)])
def _(a, b, s):
    k = Q(s, a + b)
    return P(f"$y$ нь $x$-тэй шууд пропорционал. $x = {a}$ ба $x = {b}$ үеийн хоёр $y$-ийн нийлбэр ${s}$. $k$-г олоорой.", f"$y$ varies directly with $x$. The two values of $y$ at $x = {a}$ and $x = {b}$ add up to ${s}$. Find $k$.",
             f"$k = {rat(k)}$", [(f"$k = {rat(Q(s, a*b))}$", "wrong-reason", (f"${a}k$ ба ${b}k$-г үржүүлэхгүй, нэмнэ.", f"Add ${a}k$ and ${b}k$, do not multiply them.")), (f"$k = {rat(Q(s, 2))}$", "partial-answer"), (f"$k = {rat(1/k)}$", "k-upside-down"), (f"$k = {s - a - b}$", "added-instead")],
             (f"${a}k + {b}k = {s}$, ${a+b}k = {s}$, $k = {rat(k)}$.",) * 2, ("Хоёр утгыг $k$-ээр бичээрэй.", "Write both values in terms of $k$."), [f"Eq({a}*{S(k)} + {b}*{S(k)}, {s})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Урвуу пропорционал хамаарал", "Inverse variation"),
         ("Урвуу пропорционал бол үржвэр $xy = k$ тогтмол.", "In inverse variation the product $xy = k$ is constant."),
         ("Урвуу пропорционал хамаарлын тогтмолыг олж, утгыг тооцох.", "Find the constant of an inverse variation and use it."),
         ("$x$-ийг $y$-ээр үржүүлж $k$-г олно.", "Multiply $x$ by $y$ to get $k$."))


@D.kind("stripped-drill", 1, [(8, 9, 0), (6, 14, 1), (12, 25, 2)])
def _(a, b, i):
    t = [("${a}$ будагчин ажлыг ${b}$ өдөрт дуусгана. Будагчдын тоо $x$, өдрийн тоо $y$ нь урвуу пропорционал.", "${a}$ painters finish a job in ${b}$ days. The number of painters $x$ and of days $y$ vary inversely."),
         ("${a}$ морь өвсийг ${b}$ өдөрт идэж дуусгана. Морины тоо $x$, өдрийн тоо $y$ нь урвуу пропорционал.", "${a}$ horses eat the hay in ${b}$ days. The number of horses $x$ and of days $y$ vary inversely."),
         ("Зааланд ${a}$ эгнээ, эгнээ бүрд ${b}$ суудал байна. Нийт суудлын тоог хэвээр үлдээвэл эгнээний тоо $x$, нэг эгнээний суудал $y$ нь урвуу пропорционал.", "A hall has ${a}$ rows with ${b}$ seats in each. If the total number of seats stays the same, the number of rows $x$ and of seats in a row $y$ vary inversely.")][i]
    t = [s.replace("{a}", str(a)).replace("{b}", str(b)) for s in t]
    k = a * b
    return P(t[0] + " Томьёог $xy = k$ хэлбэрээр бичээрэй.", t[1] + " Write the formula in the form $xy = k$.",
             f"$xy = {k}$", [(f"$y = {rat(Q(b, a))}x$", "treated-as-direct"), (f"$x + y = {a+b}$", "added-instead"), (f"$y = {rat(Q(a, b))}x$", "k-upside-down"), (f"$xy = {a+b}$", "arith")],
             (f"$k = {a} \\cdot {b} = {k}$.", f"$k = {a} \\cdot {b} = {k}$."),
             ("Юу өөрчлөгдөхгүй үлдэх вэ?", "What stays the same?"), [f"Eq({a}*{b}, {k})"])


@D.kind("direct", 1, [(8, 9, 6), (4, 15, 10), (-3, 8, 12)])
def _(x, y, n):
    k = x * y
    v = Q(k, n)
    return P(f"$y$ нь $x$-тэй урвуу пропорционал, $x = {x}$ үед $y = {y}$. $x = {n}$ үед $y$-ийг олоорой.", f"$y$ varies inversely with $x$, and $y = {y}$ when $x = {x}$. Find $y$ when $x = {n}$.",
             f"${v}$", [(f"${rat(Q(y*n, x))}$", "treated-as-direct"), (f"${k}$", "partial-answer", ("Энэ нь тогтмол $k$.", "That is the constant $k$.")), (f"${y + x - n}$", "added-instead"), (f"${-v}$", "sign-of-rate")],
             (f"$k = {x} \\cdot {y} = {k}$, $y = {F(k, n) if k > 0 else '-' + F(-k, n)} = {v}$.",) * 2, ("$x$ ба $y$-ийн үржвэр тогтмол.", "The product of $x$ and $y$ is constant."), [f"Eq({n}*({v}), {x}*{y})"])


@D.kind("figure", 2, [(12, 2, 24), (8, 2, 32), (18, 3, 36)])
def _(k, x, n):
    y, v = k // x, Q(k, n)
    hi = 10
    return P(f"Графикт урвуу пропорционал хамаарлыг дүрсэлжээ. $x = {n}$ үед $y$ хэд байх вэ?", f"The graph shows an inverse variation. What is $y$ when $x = {n}$?",
             f"${dec(v)}$", [(f"${rat(Q(y*n, x))}$", "treated-as-direct"), (f"${rat(Q(n, k))}$", "k-upside-down"), ("$0$", "wrong-reason", ("Муруй $x$ тэнхлэгт ойртох боловч хүрэхгүй.", "The curve gets close to the $x$-axis but never reaches it.")), (f"${k}$", "partial-answer")],
             (f"${pt(x, y)}$ цэгээс $k = {x} \\cdot {y} = {k}$. $y = {F(k, n)} = {dec(v)}$.", f"From ${pt(x, y)}$, $k = {x} \\cdot {y} = {k}$. $y = {F(k, n)} = {dec(v)}$."),
             ("Тэмдэглэсэн цэгийн координатуудыг үржүүлээрэй.", "Multiply the coordinates of the marked point."), [f"Eq({n}*{S(v)}, {x}*{y})"], fig=plane(x=(-1, hi), y=(-1, hi), paths=[curve(k, Q(k, hi), hi)], points=[(x, y)]))


@D.kind("reverse", 2, [(3, 20, 12, 15), (6, 8, 16, 4), (10, 9, 6, 45)])
def _(x, y, y2, x3):
    k = x * y
    a, b = Q(k, y2), Q(k, x3)
    j = lambda p, q: f"$a = {rat(p)},\\ b = {rat(q)}$"
    T = tab((x, "a", x3), (y, y2, "b"))
    return P(f"$y$ нь $x$-тэй урвуу пропорционал. $a$, $b$-г олоорой.{T}", f"$y$ varies inversely with $x$. Find $a$ and $b$.{T}",
             j(a, b), [(j(Q(x*y2, y), Q(y*x3, x)), "treated-as-direct"), (j(x + y - y2, x + y - x3), "added-instead"), (j(b, a), "wrong-reason", ("Хоёр утгын байрыг сольжээ.", "The two values are swapped.")), (j(a + 1, b + 1), "arith")],
             (f"$k = {x} \\cdot {y} = {k}$. $a = {F(k, y2)} = {a}$, $b = {F(k, x3)} = {b}$.",) * 2, ("Бүтэн баганын хоёр тоог үржүүлээрэй.", "Multiply the two numbers of the complete column."), [f"Eq({a}*{y2}, {x}*{y})", f"Eq({b}*{x3}, {x}*{y})"])


@D.kind("explain", 2, [(20, Q(4), "4 дахин ихсэхэд", "is multiplied by 4"), (12, Q(1, 3), "3 дахин багасахад", "is divided by 3"), (45, Q(3, 2), "1.5 дахин ихсэхэд", "is multiplied by 1.5")])
def _(y, f, mn, en):
    v = y / f
    n, w = mn.split(" ", 1)
    e = en.rsplit(" ", 1)[0]
    up = f > 1
    s = f"{y} {':' if up else chr(92) + 'cdot'} {n} = {v}"
    return P(f"$y$ нь $x$-тэй урвуу пропорционал бөгөөд одоо $y = {y}$. $x$ нь ${n}$ {w} $y$ хэд болох вэ?", f"$y$ varies inversely with $x$ and right now $y = {y}$. What does $y$ become when $x$ {e} ${n}$?",
             f"${v}$", [(f"${rat(y*f)}$", "treated-as-direct"), (f"${rat(y - f)}$", "added-instead"), (f"${rat(y + f)}$", "added-instead"), (f"${y}$", "wrong-reason", ("Үржвэр тогтмол тул $y$ өөрчлөгдөх ёстой.", "The product is constant, so $y$ has to change."))],
             (f"Үржвэр $xy$ тогтмол. $x$ нь ${n}$ {w} $y$ нь ${n}$ дахин {'багасна' if up else 'ихэснэ'}: ${s}$.", f"The product $xy$ is constant. When $x$ {e} ${n}$, $y$ is {'divided' if up else 'multiplied'} by ${n}$: ${s}$."),
             ("Үржвэр өөрчлөгдөхгүй байхын тулд $y$ яах ёстой вэ?", "What must happen to $y$ to keep the product the same?"), [f"Eq({S(f)}*{v}, {y})"])


@D.kind("modelling", 3, [(36,), (48,), (60,)])
def _(s):
    ds = [(d, s // d) for d in range(1, s + 1) if s % d == 0 and d <= s // d]
    a, b = ds[-1]
    p = 2 * (a + b)
    c = ds[-2]
    return P(f"Талбай нь ${s}$ м² тэгш өнцөгт хашааны хоёр тал бүхэл метр урттай. Хамгийн богино хашлаганы урт хэдэн метр байх вэ?", f"A rectangular yard has area ${s}$ m² and both sides are whole numbers of metres. What is the shortest possible length of fence around it?",
             u(p, "м", "m"), [(u(2 * sum(c), "м", "m"), "one-step-off", ("Талууд нь хоорондоо илүү ойр байж болно.", "The sides can be closer to each other.")), (u(a + b, "м", "m"), "partial-answer", ("Энэ нь хагас периметр.", "That is half the perimeter.")), (u(2 * (1 + s), "м", "m"), "wrong-reason", ("Энэ нь хамгийн урт хашлага.", "That is the longest fence.")), (u(p + 2, "м", "m"), "arith")],
             (f"$xy = {s}$. Талууд ойртох тусам периметр багасна: ${a} \\cdot {b} = {s}$, $2 \\cdot ({a} + {b}) = {p}$.", f"$xy = {s}$. The closer the sides, the shorter the fence: ${a} \\cdot {b} = {s}$, $2 \\cdot ({a} + {b}) = {p}$."),
             (f"Үржвэр нь ${s}$ байх бүхэл тоон хосуудыг бичээрэй.", f"List the pairs of whole numbers whose product is ${s}$."), [f"Eq({a}*{b}, {s})", *[f"{2*(x+y)} > {p}" for x, y in ds[:-1]], f"Eq(2*({a}+{b}), {p})"])


@D.kind("reverse", 3, [(12,), (16,), (30,)])
def _(k):
    ds = [d for d in range(1, k + 1) if k % d == 0]
    n = len(ds)
    return P(f"$y = {inv(k)}$ хамаарлын график дээр хоёр координат нь хоёулаа натурал тоо байх хэдэн цэг байдаг вэ?", f"How many points on the graph of $y = {inv(k)}$ have two natural numbers as coordinates?",
             f"${n}$", [(f"${(n + 1) // 2}$", "wrong-count", (f"${pt(1, k)}$ ба ${pt(k, 1)}$ хоёр өөр цэг.", f"${pt(1, k)}$ and ${pt(k, 1)}$ are different points.")), (f"${n - 2}$", "wrong-count", (f"$x = 1$ ба $x = {k}$ үеийн цэгийг орхижээ.", f"The points at $x = 1$ and $x = {k}$ were missed.")), (f"${k}$", "wrong-count", ("$x$ натурал байсан ч $y$ бутархай гарч болно.", "$x$ may be natural while $y$ is a fraction.")), (f"${n+1}$", "wrong-count")],
             (f"$xy = {k}$ байх тул $x$ нь {W(k, 'gen')} хуваагч: ${', '.join(map(str, ds))}$. Нийт ${n}$.", f"$xy = {k}$, so $x$ is a divisor of ${k}$: ${', '.join(map(str, ds))}$. That is ${n}$."),
             (f"$x$ ба $y$-ийн үржвэр ${k}$ байна.", f"$x$ times $y$ is ${k}$."), [f"Eq(divisor_count({k}), {n})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Шууд уу, урвуу юу, аль нь ч биш үү?", "Direct, inverse or neither?"),
         ("Харьцаа, үржвэрийн аль нь тогтмол байгааг шалгана.", "Check whether the ratio or the product stays constant."),
         ("Хүснэгт, томьёо, график, өгүүлбэрээс хамаарлын төрлийг таних.", "Recognise the type of relation from a table, a formula, a graph or a story."),
         ("$\\frac{y}{x}$ тогтмол бол шууд, $xy$ тогтмол бол урвуу, аль нь ч биш бол өөр хамаарал.", "Constant $\\frac{y}{x}$ means direct, constant $xy$ means inverse, otherwise neither."))
DIR, INV, NEI = ("Шууд", "direct"), ("Урвуу", "inverse"), ("Аль нь ч биш", "neither")


def ty(t, f):
    return (f"{t[0]}, ${f}$", f"{t[1]}, ${f}$")


@E.kind("figure", 1, [((2, 5, 6), (30, 12, 10), 1), ((2, 6, 10), (3, 9, 15), 0), ((1, 2, 3), (7, 9, 11), 2)])
def _(xs, ys, t):
    a, d = Q(ys[0], xs[0]), ys[1] - ys[0]
    k = xs[0] * ys[0]
    m = Q(d, xs[1] - xs[0])
    l = f"y = {lin(m, ys[0] - m*xs[0])}"
    f = [f"y = {lin(a, 0)}", f"y = {inv(k)}", l]
    T = [DIR, INV, NEI]
    col = ("$\\frac{y}{x}$ ба $xy$ хоёрыг багана бүрд шалгаарай.", "Check both $\\frac{y}{x}$ and $xy$ in every column.")
    w = [(ty(T[i], f[i]), "wrong-type", col) for i in range(3) if i != t]
    if t == 0:
        w.insert(1, (ty(DIR, f"y = {lin(1/a, 0)}"), "k-upside-down"))
    w.append((ty(T[2], f[t]) if t != 2 else ty(DIR, f[2]), "wrong-type", col))
    ch = [[f"Eq(Rational({y},{x}), {S(a)})" for x, y in zip(xs, ys)], [f"Eq({x}*{y}, {k})" for x, y in zip(xs, ys)], [f"Eq({S(m)}*{x} + {S(ys[0]-m*xs[0])}, {y})" for x, y in zip(xs, ys)] + [f"Ne({xs[0]}*{ys[0]}, {xs[1]}*{ys[1]})", f"Ne(Rational({ys[0]},{xs[0]}), Rational({ys[1]},{xs[1]}))"]][t]
    why = [(f"$\\frac{{y}}{{x}} = {rat(a)}$ бүх баганад ижил.", f"$\\frac{{y}}{{x}} = {rat(a)}$ in every column."), (f"$xy = {k}$ бүх баганад ижил.", f"$xy = {k}$ in every column."), (f"Харьцаа ч, үржвэр ч тогтмол биш. $x$ нэгээр өсөхөд $y$ нь ${m}$ нэгжээр өснө: ${l}$.", f"Neither the ratio nor the product is constant. $y$ goes up by ${m}$ each time $x$ goes up by one: ${l}$.")][t]
    return P(f"Энэ хамаарал шууд пропорционал уу, урвуу пропорционал уу, аль нь ч биш үү? Томьёог нь бичээрэй.{tab(xs, ys)}", f"Is this relation direct variation, inverse variation or neither? Write its formula.{tab(xs, ys)}",
             ty(T[t], f[t]), w, why, ("Багана бүрд $\\frac{y}{x}$ ба $xy$-ийг бодоорой.", "Work out $\\frac{y}{x}$ and $xy$ in every column."), ch)


@E.kind("stripped-drill", 2, [("\\frac{y}{5} = \\frac{2}{x}", 1, 10, "y*x - 10"), ("\\frac{x}{2} = \\frac{y}{14}", 0, 7, "y - 7*x"), ("4xy = 36", 1, 9, "4*x*y - 36")])
def _(e, t, k, c):
    j = lambda q, v: (f"{q[0]}, $k = {rat(v)}$", f"{q[1]}, $k = {rat(v)}$")
    T = (DIR, INV)
    wk = {10: Q(2, 5), 7: 28, 9: 36}[k]
    return P(f"${e}$ бол $x$, $y$ шууд пропорционал уу, урвуу пропорционал уу? $k$-г бичээрэй.", f"If ${e}$, do $x$ and $y$ vary directly or inversely? Write $k$.",
             j(T[t], k), [(j(T[1 - t], k), "wrong-type"), (j(T[t], wk), "arith"), (j(T[1 - t], wk), "wrong-type")],
             ((f"Хувиргавал $xy = {k}$: үржвэр тогтмол." if t else f"Хувиргавал $y = {k}x$: харьцаа тогтмол."), (f"Rearranged, $xy = {k}$: the product is constant." if t else f"Rearranged, $y = {k}x$: the ratio is constant.")),
             ("$y$-ийг ганцааранг нь үлдээгээрэй.", "Get $y$ alone."), [f"Eq(simplify(({c}).subs(y, {f'{k}/x' if t else f'{k}*x'})), 0)"])


@E.kind("figure", 2, [((1, 5), (3, 3), -1, 6), ((1, 7), (3, 3), -2, 9), ((2, 5), (4, 4), Q(-1, 2), 6)])
def _(p, q, m, b):
    x, y = p[0] * p[1], q[0] * q[1]
    return P(f"График дээр $x$ өсөхөд $y$ буурч байна. Энэ урвуу пропорционал хамаарал мөн үү? Тэмдэглэсэн хоёр цэгээр шалтгаанаа үзүүлээрэй.", f"On this graph $y$ falls as $x$ grows. Is it an inverse variation? Use the two marked points to show why.",
             (f"Үгүй, ${p[0]} \\cdot {p[1]} \\ne {q[0]} \\cdot {q[1]}$", f"no, ${p[0]} \\cdot {p[1]} \\ne {q[0]} \\cdot {q[1]}$"),
             [(("Тийм, $x$ өсөхөд $y$ буурч байна", "yes, $y$ falls when $x$ grows"), "wrong-type", ("Буурах нь хангалтгүй. Үржвэр тогтмол байх ёстой.", "Falling is not enough. The product must be constant.")), ((f"Тийм, $k = {x}$", f"yes, $k = {x}$"), "wrong-type"), ((f"Үгүй, график доошоо налсан тул шууд пропорционал", "no, it slopes down, so it is direct variation"), "treated-as-direct", ("График координатын эхийг дайрахгүй байна.", "The graph misses the origin."))],
             (f"Үржвэрүүд нь ${x}$ ба ${y}$, тогтмол биш. Энэ нь $y = {lin(m, b)}$ шулуун.", f"The products are ${x}$ and ${y}$, not constant. This is the line $y = {lin(m, b)}$."),
             ("Цэг бүрийн координатуудыг үржүүлээрэй.", "Multiply the coordinates of each point."), [f"Ne({x}, {y})", *[f"Eq({S(m)}*{a} + {b}, {c})" for a, c in (p, q)]], fig=plane(x=(-1, 10), y=(-1, 10), lines=[(m, b)], points=[p, q]))


@E.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    s = [("Сантехникч ирэхэд $15000$ төгрөг, цаг тутамд $20000$ төгрөг авна. $x$ цагийн төлбөр $y$ төгрөг.", "A plumber charges $15000$ tugriks to come and $20000$ tugriks an hour. The cost of $x$ hours is $y$ tugriks.", NEI, "y = 20000x + 15000"),
         ("$90000$ төгрөгийн шагналыг $x$ сурагч тэнцүү хуваана. Нэг сурагчид $y$ төгрөг ноогдоно.", "A prize of $90000$ tugriks is shared equally by $x$ pupils. Each gets $y$ tugriks.", INV, "y = \\frac{90000}{x}"),
         ("Нэг килограмм төмс $2400$ төгрөг. $x$ кг төмс $y$ төгрөг.", "Potatoes cost $2400$ tugriks a kilogram. $x$ kg cost $y$ tugriks.", DIR, "y = 2400x")][i]
    f = ["y = 20000x + 15000", "y = \\frac{90000}{x}", "y = 2400x"]
    alt = [["y = 35000x", "y = \\frac{20000}{x}", "y = 20000x"], ["y = 90000x", "y = 90000 - x", "y = \\frac{x}{90000}"], ["y = \\frac{2400}{x}", "y = 2400 + x", "y = \\frac{x}{2400}"]][i]
    T = [[DIR, INV, DIR], [DIR, NEI, INV], [INV, NEI, INV]][i]
    ch = [["Ne(Rational(20000*1+15000,1), Rational(20000*2+15000,2))", "Ne((20000*1+15000)*1, (20000*2+15000)*2)"], ["Eq(3*Rational(90000,3), 10*Rational(90000,10))"], ["Eq(Rational(2400*3,3), Rational(2400*7,7))"]][i]
    why = [("Дуудлагын төлбөр байгаа тул харьцаа ч, үржвэр ч тогтмол биш.", "Because of the call-out fee neither the ratio nor the product is constant."), ("Сурагчийн тоо ба нэгд ноогдох мөнгөний үржвэр үргэлж $90000$.", "Pupils times money each is always $90000$."), ("Төлбөрийг жинд хуваахад үргэлж $2400$ гарна.", "Cost divided by weight is always $2400$.")][i]
    return P(s[0] + " Хамаарал шууд, урвуу пропорционалын аль нь вэ, эсвэл аль нь ч биш үү? Томьёог бичээрэй.", s[1] + " Is this direct variation, inverse variation or neither? Write the formula.",
             ty(s[2], s[3]), [(ty(t, a), "wrong-type") for t, a in zip(T, alt)], why, ("$x$-ийг хоёр дахин ихэсгэвэл $y$ яах вэ?", "What happens to $y$ when $x$ is doubled?"), ch)


@E.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    s = [("$x$ өсөхөд $y$ буурч байвал энэ нь урвуу пропорционал хамаарал.", "If $y$ falls when $x$ grows, the relation is an inverse variation.", 1, "$xy = 12$ ($x > 0$) үед үнэн, $y = 12 - x$ үед худал.", "True for $xy = 12$ ($x > 0$), false for $y = 12 - x$.", ["Eq(2*6, 3*4)", "Ne(2*(12-2), 3*(12-3))"]),
         ("Шууд пропорционал хамаарлын график $(0,\\ 0)$ цэгийг дайрна.", "The graph of a direct variation passes through $(0,\\ 0)$.", 0, "$y = kx$, $x = 0$ үед $k$ ямар ч байсан $y = 0$.", "$y = kx$, so at $x = 0$ we get $y = 0$ whatever $k$ is.", ["Eq((k*x).subs(x, 0), 0)"]),
         ("$y = \\frac{k}{x}$, $k \\ne 0$ хамаарлын график $y$ тэнхлэгийг огтолно.", "The graph of $y = \\frac{k}{x}$, $k \\ne 0$, crosses the $y$-axis.", 2, "$y$ тэнхлэг дээр $x = 0$, харин $0$-т хувааж болохгүй.", "On the $y$-axis $x = 0$, and we cannot divide by $0$.", ["Eq(0*5, 0)", "Ne(0*5, 12)"])][i]
    O = [("Үргэлж үнэн", "always true"), ("Заримдаа үнэн", "sometimes true"), ("Хэзээ ч үнэн биш", "never true")]
    return P(f"«{s[0]}» Энэ үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"“{s[1]}” Is this always, sometimes or never true?",
             O[s[2]], [*[(O[k], "wrong-reason", ("Нэг жишээ, нэг эсрэг жишээ хайж үзээрэй.", "Look for an example and for a counterexample.")) for k in range(3) if k != s[2]], (("$k > 0$ үед л үнэн", "true only when $k > 0$"), "wrong-reason", ("$k$-ийн тэмдгээс хамаарахгүй.", "It does not depend on the sign of $k$.") if i else ("Буурдаг хамаарал бүр урвуу пропорционал биш: $y = 12 - x$ ч буурна.", "Not every falling relation is an inverse variation: $y = 12 - x$ falls too."))],
             (s[3], s[4]), ("Хэд хэдэн томьёон дээр туршиж үзээрэй.", "Try it on a few formulas."), s[5])


@E.kind("compare", 2, [(4, 12, 8), (6, 10, 3), (5, 20, 10)])
def _(x, y, n):
    a, b = Q(y * n, x), Q(x * y, n)
    j = lambda p, q: (f"шууд бол ${rat(p)}$, урвуу бол ${rat(q)}$", f"direct ${rat(p)}$, inverse ${rat(q)}$")
    return P(f"$x = {x}$ үед $y = {y}$. $x = {n}$ үед $y$ хэд байх вэ: шууд пропорционал бол? урвуу пропорционал бол?", f"$y = {y}$ when $x = {x}$. What is $y$ when $x = {n}$ if the variation is direct? If it is inverse?",
             j(a, b), [(j(b, a), "wrong-type", ("Хоёр хариуг сольжээ.", "The two answers are swapped.")), (j(a, y - (n - x)), "added-instead"), (j(y + n - x, b), "added-instead"), (j(a, -a), "wrong-reason", ("Урвуу гэдэг нь сөрөг гэсэн үг биш.", "Inverse does not mean negative."))],
             (f"Шууд: $y = {F(y, x)} \\cdot {n} = {a}$. Урвуу: $y = {F(f'{x} \\cdot {y}', n)} = {b}$.", f"Direct: $y = {F(y, x)} \\cdot {n} = {a}$. Inverse: $y = {F(f'{x} \\cdot {y}', n)} = {b}$."),
             ("Нэг загварт харьцаа, нөгөөд үржвэр хадгалагдана.", "One model keeps the ratio, the other keeps the product."), [f"Eq(Rational({y},{x}), {S(a)}/{n})", f"Eq({n}*{S(b)}, {x}*{y})"])


@E.kind("figure", 2, [(12, [(2, 6), (3, 4), (6, 3), (4, 3)], "C"), (8, [(1, 8), (3, 3), (4, 2), (8, 1)], "B"), (18, [(2, 9), (3, 6), (6, 3), (9, 3)], "D")])
def _(k, ps, bad):
    L = "ABCD"
    i = L.index(bad)
    x, y = ps[i]
    return P("Дөрвөн цэгийн гурав нь нэг урвуу пропорционал хамаарлын график дээр оршино. Дээр нь оршихгүй цэгийн үсгийг бичээрэй.", "Three of the four points lie on the graph of the same inverse variation. Write the letter of the point that does not.",
             f"${bad}$", [(f"${c}$", "wrong-type", ("Энэ цэгийн координатын үржвэр бусадтай таарна.", "The product of its coordinates matches the others.")) for c in L if c != bad],
             (f"Гурван цэгийн үржвэр ${k}$, харин ${bad}$ цэгийнх ${x} \\cdot {y} = {x*y}$.", f"Three products are ${k}$, but for ${bad}$ it is ${x} \\cdot {y} = {x*y}$."),
             ("Цэг бүрийн координатуудыг үржүүлээрэй.", "Multiply the coordinates of each point."), [*[f"Eq({a}*{b}, {k})" for j, (a, b) in enumerate(ps) if j != i], f"Ne({x}*{y}, {k})"], fig=plane(x=(-1, 10), y=(-1, 10), points=[(*p, L[j]) for j, p in enumerate(ps)]))


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Өгүүлбэртэй бодлого", "Word problems"),
          ("Юу тогтмол байгааг эхлээд олоорой. Хариуг нэгжтэй нь бичнэ.", "First find what stays constant. Answer with units."),
          ("Нөхцөлд тохирох загварыг сонгож, бодлого бодох.", "Choose the model that fits a situation and solve with it."),
          ("Харьцаа, үржвэр, эсвэл эхний утга ба хурд: аль нь тогтмол байгаагаар загвараа сонгоно.", "Pick the model by what is constant: a ratio, a product, or a start and a rate."))


def lever(m1, d1, m2):
    """A balanced beam drawn to scale, masses above, pivot below. Returns the (mn, en) pair."""
    d2 = Q(m1) * d1 / m2
    k = 8 / float(d1 + d2)
    p = float(d1) * k
    pts = {"l": (0, 0), "p": (p, 0), "r": (8, 0), "a": (p - .45, -1), "b": (p + .45, -1)}
    ob = [polygon("p", "a", "b")]
    for n, x in (("s", 0), ("t", 8)):
        pts.update({n + "1": (x - .5, 0), n + "2": (x + .5, 0), n + "3": (x + .5, .9), n + "4": (x - .5, .9)})
    out = []
    for kg, me in ((" кг", " м"), (" kg", " m")):
        o = [*ob, seg("l", "p", dec(d1) + me), seg("p", "r", "x" + me)]
        for n, v in (("s", m1), ("t", m2)):
            o += [seg(n + "4", n + "3", f"{v}{kg}"), seg(n + "1", n + "4"), seg(n + "3", n + "2"), seg(n + "1", n + "2")]
        out.append(geo_fig(pts, o, height=150))
    return tuple(out)


@G_.kind("figure", 2, [(60, Q(1), 20), (32, Q(3, 2), 24), (45, Q(2), 60)])
def _(a, d, b):
    x = Q(a) * d / b
    return P("Хөшүүрэг тэнцвэртэй байна. Тэнцвэртэй үед масс ба тулгуур хүртэлх зайн үржвэр хоёр талд ижил. $x$-ийг олоорой.", "The beam is balanced. When it balances, mass times distance to the pivot is the same on both sides. Find $x$.",
             u(x, "м", "m"), [(u(Q(b) * d / a, "м", "m"), "treated-as-direct", ("Хөнгөн тал нь тулгуураас холдох ёстой.", "The lighter side has to be farther out.")), (u(a * d, "м", "m"), "partial-answer", ("Энэ нь үржвэр. Нөгөө талын масст хуваана.", "That is the product. Divide by the other mass.")), (u(x + Q(1, 2), "м", "m"), "arith"), (u(d + 1, "м", "m"), "added-instead")],
             (f"${a} \\cdot {dec(d)} = {b}x$, $x = {dec(a*d)} : {b} = {dec(x)}$ м.", f"${a} \\cdot {dec(d)} = {b}x$, $x = {dec(a*d)} : {b} = {dec(x)}$ m."), ("Зүүн талын үржвэрийг эхлээд бодоорой.", "Work out the product on the left first."), [f"Eq({a}*{S(d)}, {b}*{S(x)})"], fig=lever(a, d, b))


@G_.kind("modelling", 2, [(6, 10, 4), (8, 15, 10), (9, 16, 12)])
def _(a, d, t):
    n = Q(a * d, t)
    return P(f"${a}$ ажилчин хашааг ${d}$ өдөрт барина. Ижил хурдаар ажиллаж ${t}$ өдөрт дуусгахын тулд хэдэн ажилчин нэмж авах вэ?", f"${a}$ workers build a fence in ${d}$ days. All work at the same speed. How many extra workers are needed to finish in ${t}$ days?",
             u(n - a, "ажилчин", "workers"), [(u(n, "ажилчин", "workers"), "partial-answer", ("Энэ нь нийт ажилчны тоо. Нэмэлтийг нь асуусан.", "That is the total. The question asks for the extra ones.")), (u(d - t, "ажилчин", "workers"), "added-instead"), (u(n + a, "ажилчин", "workers"), "arith"), (u(a * d, "ажилчин", "workers"), "partial-answer")],
             (f"Ажлын хэмжээ ${a} \\cdot {d} = {a*d}$. ${a*d} : {t} = {n}$ ажилчин хэрэгтэй, ${n} - {a} = {n-a}$ нэмнэ.", f"The job is ${a} \\cdot {d} = {a*d}$. It needs ${a*d} : {t} = {n}$ workers, so ${n} - {a} = {n-a}$ more."),
             ("Ажилчин, өдөр хоёрын үржвэр тогтмол.", "Workers times days is constant."), [f"Eq(({a} + {n-a})*{t}, {a}*{d})"])


@G_.kind("multi-step", 3, [(150, 21, 6, 75), (40, 30, 10, 10), (24, 14, 4, 6)])
def _(p, d, s, q):
    v = Q(p * (d - s), p + q)
    return P(f"Зуслангийн хоол ${p}$ хүүхдэд ${d}$ өдөр хүрнэ. ${s}$ өдрийн дараа ${q}$ хүүхэд нэмж иржээ. Үлдсэн хоол цааш хэдэн өдөр хүрэх вэ?", f"A camp has food for ${p}$ children for ${d}$ days. After ${s}$ days ${q}$ more children arrive. For how many more days will the remaining food last?",
             u(v, "өдөр", "days"), [(u(d - s, "өдөр", "days"), "partial-answer", ("Хүүхдийн тоо нэмэгдсэнийг тооцоогүй.", "The new children were not taken into account.")), (u(Q(p * d, p + q), "өдөр", "days"), "forgot-start", (f"Эхний ${s}$ өдөр идсэн хоолыг хасаагүй.", f"The food eaten in the first ${s}$ days was not removed.")), (u(v + s, "өдөр", "days"), "partial-answer", ("Энэ нь эхнээсээ нийт өдөр.", "That counts from the very start.")), (u(Q((p + q) * (d - s), p), "өдөр", "days"), "treated-as-direct")],
             (f"${s}$ өдрийн дараа ${p} \\cdot {d-s} = {big(p*(d-s))}$ хүүхэд-өдрийн хоол үлдэнэ. ${big(p*(d-s))} : {p+q} = {v}$.", f"After ${s}$ days, food for ${p} \\cdot {d-s} = {big(p*(d-s))}$ child-days is left. ${big(p*(d-s))} : {p+q} = {v}$."),
             (f"${s}$ өдрийн дараа хоол ${p}$ хүүхдэд хэдэн өдөр хүрэхээр үлдсэн бэ?", f"After ${s}$ days, for how many days would the food still last ${p}$ children?"), [f"Eq(({p} + {q})*{v}, {p}*({d} - {s}))"])


@G_.kind("modelling", 2, [(72, 5, 4), (60, 6, 5), (50, 6, 4)])
def _(v, t, n):
    w = Q(v * t, n)
    return P(f"Хоёр хотын хооронд ${v}$ км/ц хурдаар ${t}$ цаг явдаг. ${n}$ цагт хүрэхийн тулд хурдаа хэдээр нэмэх вэ?", f"The drive between two towns takes ${t}$ hours at ${v}$ km/h. By how much must the speed increase to arrive in ${n}$ hours?",
             u(w - v, "км/ц", "km/h"), [(u(w, "км/ц", "km/h"), "partial-answer", ("Энэ нь шинэ хурд. Нэмэгдлийг асуусан.", "That is the new speed. The question asks for the increase.")), (u(Q(v, t), "км/ц", "km/h"), "added-instead", ("Эхлээд замын уртыг олж, түүнийг шинэ хугацаанд хуваагаарай.", "Find the distance first, then divide it by the new time.")), (u(v - Q(v * n, t), "км/ц", "km/h"), "treated-as-direct"), (u(w - v + 5, "км/ц", "km/h"), "arith")],
             (f"Зам ${v} \\cdot {t} = {v*t}$ км. ${v*t} : {n} = {w}$ км/ц, ${w} - {v} = {w-v}$.", f"The distance is ${v} \\cdot {t} = {v*t}$ km. ${v*t} : {n} = {w}$ km/h, and ${w} - {v} = {w-v}$."),
             ("Замын урт өөрчлөгдөхгүй.", "The distance does not change."), [f"Eq(({v} + {w-v})*{n}, {v}*{t})"])


@G_.kind("multi-step", 3, [(3, 24000, 15000, 95000), (4, 26000, 10000, 88000), (5, 60000, 20000, 200000)])
def _(a, c, f, s):
    k = c // a
    n = Q(s - f, k)
    return P(f"Орчуулгын үнэ хуудасны тоотой шууд пропорционал: ${a}$ хуудас ${big(c)}$ төгрөг. Яаралтай бол нэмж ${big(f)}$ төгрөг авна. Яаралтай захиалгад ${big(s)}$ төгрөг төлсөн бол хэдэн хуудас байсан бэ?",
             f"The price of a translation varies directly with the pages: ${a}$ pages cost ${big(c)}$ tugriks. A rush order costs ${big(f)}$ tugriks more. A rush order cost ${big(s)}$ tugriks. How many pages was it?",
             u(n, "хуудас", "pages"), [(u(Q(s * a, c), "хуудас", "pages"), "forgot-start", ("Яаралтай захиалгын нэмэлтийг хасаагүй.", "The rush fee was not removed.")), (u(Q(s - f, c), "хуудас", "pages"), "partial-answer", (f"${big(c)}$ төгрөг нэг биш, ${a}$ хуудасны үнэ.", f"${big(c)}$ tugriks is for ${a}$ pages, not one.")), (u(n + 1, "хуудас", "pages"), "one-step-off"), (u(n + a, "хуудас", "pages"), "arith")],
             (f"Нэг хуудас ${big(k)}$ төгрөг. ${big(k)}x + {big(f)} = {big(s)}$, $x = {n}$.", f"One page costs ${big(k)}$ tugriks. ${big(k)}x + {big(f)} = {big(s)}$, so $x = {n}$."),
             ("Эхлээд нэг хуудасны үнийг олоорой.", "Find the price of one page first."), [f"Eq(Rational({c},{a})*{n} + {f}, {s})"])


@G_.kind("modelling", 2, [(40, 15, 24), (36, 20, 48), (54, 10, 30)])
def _(a, r, b):
    v = Q(a * r, b)
    return P(f"Хоёр араат дугуй шүдээрээ холбогдон эргэнэ. ${a}$ шүдтэй нь ${r}$ удаа эргэхэд ${b}$ шүдтэй нь хэдэн удаа эргэх вэ?", f"Two gear wheels turn together. When the one with ${a}$ teeth turns ${r}$ times, how many times does the one with ${b}$ teeth turn?",
             u(v, "удаа", "times"), [(u(Q(b * r, a), "удаа", "times"), "treated-as-direct", ("Цөөн шүдтэй дугуй илүү олон эргэнэ.", "The wheel with fewer teeth turns more often.")), (u(r + a - b, "удаа", "times"), "added-instead"), (u(r, "удаа", "times"), "wrong-reason", ("Шүдний тоо өөр тул эргэлт нь ижил биш.", "The teeth differ, so the turns differ.")), (u(v + 2, "удаа", "times"), "arith")],
             (f"Өнгөрсөн шүдний тоо ижил: ${a} \\cdot {r} = {a*r} = {b}x$, $x = {v}$.", f"The same number of teeth pass: ${a} \\cdot {r} = {a*r} = {b}x$, so $x = {v}$."),
             ("Хоёр дугуйн өнгөрөөсөн шүдний тоо тэнцүү.", "Both wheels pass the same number of teeth."), [f"Eq({b}*{v}, {a}*{r})"])


@G_.kind("figure", 2, [((3, 2), (1, 10), 6), ((2, 4), (4, 0), 5), ((1, 12), (4, 0), 2)])
def _(p, q, n):
    y1, y2 = p[0] * n + p[1], q[0] * n + q[1]
    L, o = ("a", "b") if y1 < y2 else ("b", "a")
    d, x = abs(y1 - y2), Q(q[1] - p[1], p[0] - q[0])
    j = lambda s, v: (f"${s}$ багц, ${v}$ мянган төгрөгөөр", f"plan ${s}$, by ${v}$ thousand tugriks")
    return P(f"Графикт $a$, $b$ хоёр интернэтийн багцын төлбөрийг дүрсэлжээ. ${n}$ гигабайт хэрэглэхэд аль багц, хэдэн мянган төгрөгөөр хямд вэ?", f"The graph shows the cost of two internet plans, $a$ and $b$. Which plan is cheaper for ${n}$ gigabytes, and by how many thousand tugriks?",
             j(L, d), [(j(o, d), "wrong-reason", ("Доод талын шулуун нь хямд багц.", "The lower line is the cheaper plan.")), (j(L, d + 2), "arith", ("Босоо тэнхлэгийн нэг алхам хоёр мянган төгрөг.", "One step on the vertical axis is two thousand tugriks.")), (j(L, abs(p[1] - q[1])), "swap-start-rate", ("Энэ нь эхний төлбөрийн зөрүү.", "That is the difference of the fixed fees.")), (j(o, d + 2), "arith")],
             (f"${n}$ гигабайтад $a$: ${y1}$, $b$: ${y2}$ мянган төгрөг. Зөрүү ${d}$ мянга.", f"For ${n}$ gigabytes $a$ costs ${y1}$ and $b$ costs ${y2}$ thousand tugriks. The difference is ${d}$ thousand."),
             (f"$x = {n}$ дээр босоо шугам зурж, хоёр шулууны өндрийг уншаарай.", f"Go up at $x = {n}$ and read the height of both lines."), [f"Eq(Abs(({p[0]}*{n} + {p[1]}) - ({q[0]}*{n} + {q[1]})), {d})"],
             fig=scatter([(*max((x, m * x + b) for x in range(9) if m * x + b <= 28), l) for (m, b), l in ((p, "a"), (q, "b"))], (0, 8), (0, 28), ("Гигабайт", "Gigabytes"), ("Мянган төгрөг", "Thousand tugriks"), 1, 2, lines=[p, q]))


@G_.kind("modelling", 3, [(240000, 12, 2), (210000, 7, 2), (300000, 15, 3)])
def _(s, n, k):
    a, b = Q(s, n), Q(s, n - k)
    return P(f"${n}$ хүн микробус ${big(s)}$ төгрөгөөр хөлсөлж, тэнцүү хувааж төлөхөөр тохиров. ${k}$ хүн явахаа больсон бол үлдсэн хүн бүр хэдэн төгрөг нэмж төлөх вэ?", f"${n}$ people agree to share the ${big(s)}$ tugrik hire of a minibus equally. ${k}$ of them drop out. How much more does each of the others pay?",
             u(b - a, "төгрөг", "tugriks"), [(u(b, "төгрөг", "tugriks"), "partial-answer", ("Энэ нь шинэ төлбөр. Нэмэгдлийг асуусан.", "That is the new share. The question asks for the increase.")), (u(a * k, "төгрөг", "tugriks"), "partial-answer", ("Энэ дүнг үлдсэн хүмүүс хуваана.", "The others share this amount.")), (u(a, "төгрөг", "tugriks"), "partial-answer"), (u(Q(a * k, n), "төгрөг", "tugriks"), "arith")],
             (f"Өмнө ${big(s)} : {n} = {big(a)}$, одоо ${big(s)} : {n-k} = {big(b)}$. Зөрүү ${big(b-a)}$.", f"Before: ${big(s)} : {n} = {big(a)}$. Now: ${big(s)} : {n-k} = {big(b)}$. The difference is ${big(b-a)}$."),
             ("Өмнөх ба шинэ төлбөрийг тус тусад нь олоорой.", "Find the old share and the new share."), [f"Eq(Rational({s},{n-k}) - Rational({s},{n}), {b-a})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолтын алдааг олж, зөв хариуг бичнэ.", "Find the mistake in the working and give the right answer."),
         ("Загвар сонгох, хэрэглэхэд гардаг түгээмэл алдааг таних.", "Recognise the usual mistakes in choosing and using a model."),
         ("Хариу нь нөхцөлд тохирч байна уу гэдгийг эхэлж шалгана.", "First check whether the answer fits the situation."))


@G.kind("find-the-mistake", 1, [(6, 10, 15), (4, 18, 12), (5, 16, 20)])
def _(x, y, n):
    w, v = Q(y * n, x), Q(x * y, n)
    return P(f"$y$ нь $x$-тэй урвуу пропорционал, $x = {x}$ үед $y = {y}$. Номин $x = {n}$ үед $y = {rat(Q(y, x))} \\cdot {n} = {w}$ гэж бодов. $y$-ийн зөв утгыг олоорой.", f"$y$ varies inversely with $x$, and $y = {y}$ when $x = {x}$. For $x = {n}$ Nomin worked out $y = {rat(Q(y, x))} \\cdot {n} = {w}$. Find the correct $y$.",
             f"${v}$", [(f"${w}$", "treated-as-direct"), (f"${x*y}$", "partial-answer", ("Энэ нь $k$.", "That is $k$.")), (f"${y - (n - x)}$", "added-instead"), (f"${v + 1}$", "arith")],
             (f"Номин шууд пропорционал гэж бодсон. Урвуу хамааралд $k = {x} \\cdot {y} = {x*y}$, $y = {F(x*y, n)} = {v}$.", f"Nomin used direct variation. For inverse variation $k = {x} \\cdot {y} = {x*y}$ and $y = {F(x*y, n)} = {v}$."),
             ("$x$ өссөн бол $y$ өсөх үү, буурах уу?", "When $x$ goes up, should $y$ go up or down?"), [f"Eq({n}*{v}, {x}*{y})", f"Ne({n}*{w}, {x}*{y})"])


@G.kind("find-the-mistake", 2, [(2018, 30, 640, 2023), (2015, -20, 900, 2025), (2020, 15, 300, 2026)])
def _(a, m, b, c):
    v = m * (c - a) + b
    return P(f"Сургуулийн сурагчдын тоо $y = {lin(m, b)}$, $x$ нь ${a}$ оноос хойш өнгөрсөн жил. Билгүүн ${c}$ оны тоог олохдоо $x = {c}$ гэж орлуулжээ. Зөв хариуг олоорой.", f"The number of pupils in a school is $y = {lin(m, b)}$, where $x$ is the number of years since ${a}$. To find the number in ${c}$, Bilguun put in $x = {c}$. Find the right answer.",
             u(v, "сурагч", "pupils"), [(u(m * c + b, "сурагч", "pupils"), "wrong-reason", ("Ийм олон, эсвэл сөрөг тооны сурагч байх боломжгүй.", "No school has that many, or a negative number of, pupils.")), (u(m * (c - a), "сурагч", "pupils"), "forgot-start"), (u(b - m * (c - a), "сурагч", "pupils"), "sign-of-rate"), (u(v + m, "сурагч", "pupils"), "one-step-off")],
             (f"$x$ нь он биш, өнгөрсөн жилийн тоо: $x = {c} - {a} = {c-a}$. $y = {m} \\cdot {c-a} + {b} = {v}$.", f"$x$ is the years that have passed, not the year: $x = {c} - {a} = {c-a}$. $y = {m} \\cdot {c-a} + {b} = {v}$."),
             (f"${c}$ он хүртэл хэдэн жил өнгөрсөн бэ?", f"How many years have passed by ${c}$?"), [f"Eq({m}*({c} - {a}) + {b}, {v})"])


@G.kind("find-the-mistake", 2, [(24, 3, 10), (20, 2, 13), (35, 5, 9)])
def _(b, m, t):
    w = b - m * t
    return P(f"Лааны өндөр $h = {b} - {m}t$ см, $t$ нь асаснаас хойших цаг. Анужин ${t}$ цагийн дараах өндрийг $h = {w}$ гэж олжээ. Лаа тэр үед үнэндээ ямар өндөртэй байх вэ?", f"A candle is $h = {b} - {m}t$ cm tall, where $t$ is the hours since it was lit. For ${t}$ hours Anujin found $h = {w}$. How tall is the candle really at that time?",
             u(0, "см", "cm"), [(u(w, "см", "cm"), "wrong-reason", ("Өндөр сөрөг байж болохгүй.", "A height cannot be negative.")), (u(-w, "см", "cm"), "sign-of-rate", ("Хасах тэмдгийг зүгээр орхиж болохгүй.", "You cannot just drop the minus sign.")), (u(b, "см", "cm"), "forgot-start", ("Энэ нь шинэ лааны өндөр.", "That is the height of the new candle."))],
             (f"$h = 0$ болох хугацаа: $t = {F(b, m)} = {rat(Q(b, m))}$. ${t}$ цагийн дараа гэхэд лаа аль хэдийн шатаж дууссан.", f"$h = 0$ when $t = {F(b, m)} = {rat(Q(b, m))}$. After ${t}$ hours the candle has already burned out."),
             ("Лаа хэдэн цагийн дараа дуусах вэ?", "When does the candle run out?"), [f"{b} - {m}*{t} < 0", f"{S(Q(b, m))} < {t}"])


@G.kind("find-the-mistake", 2, [((1, 2, 4), (20, 18, 14), 6), ((2, 3, 5), (12, 10, 6), 7), ((1, 3, 5), (30, 24, 18), 8)])
def _(xs, ys, n):
    m = Q(ys[1] - ys[0], xs[1] - xs[0])
    b = ys[0] - m * xs[0]
    k = xs[0] * ys[0]
    v = m * n + b
    return P(f"Сүхээ «$y$ буурч байгаа тул $xy = {k}$» гэж бичжээ.{tab(xs, ys)}Энэ буруу. Хүснэгтэд тохирох зөв томьёог бичээрэй.", f"Sukhee wrote “$y$ is falling, so $xy = {k}$”.{tab(xs, ys)}This is wrong. Write the right formula for the table.",
             f"$y = {lin(m, b)}$", [(f"$y = {inv(k)}$", "treated-as-inverse"), (f"$y = {lin(m, ys[0])}$", "forgot-start", ("Хүснэгтийн эхний $y$ нь $x = 0$ үеийн утга биш.", "The first $y$ in the table is not the value at $x = 0$.")), (f"$y = {lin(-m, b)}$", "sign-of-rate"), (f"$y = {lin(ys[0]//xs[0], 0)}$", "treated-as-direct")],
             (f"${xs[0]} \\cdot {ys[0]} = {k}$, харин ${xs[1]} \\cdot {ys[1]} = {xs[1]*ys[1]}$ тул урвуу биш. $x$ нэгээр өсөхөд $y$ нь ${-m}$ нэгжээр буурна: $y = {lin(m, b)}$.", f"${xs[0]} \\cdot {ys[0]} = {k}$ but ${xs[1]} \\cdot {ys[1]} = {xs[1]*ys[1]}$, so it is not inverse. $y$ falls by ${-m}$ each time $x$ goes up by one: $y = {lin(m, b)}$."),
             ("Хоёр дахь баганын үржвэрийг шалгаарай.", "Check the product in the second column."), [*[f"Eq({m}*{x} + {b}, {y})" for x, y in zip(xs, ys)], f"Ne({xs[0]*ys[0]}, {xs[1]*ys[1]})"])


@G.kind("find-the-mistake", 2, [(40, 3, 30), (50, 2, 25), (36, 2, 24)])
def _(a, d, b):
    v, w = Q(a * d, b), a + d - b
    return P(f"Тулгуураас ${d}$ м зайд ${a}$ кг ачаа байна. Нөгөө талд ${b}$ кг ачаа тавьж тэнцвэржүүлэхэд Марал ${a} + {d} = {b} + x$ гэж бичээд $x = {w}$ м гэж олов. Зөв зайг олоорой.", f"A ${a}$ kg load sits ${d}$ m from the pivot of a beam. To balance it with ${b}$ kg on the other side, Maral wrote ${a} + {d} = {b} + x$ and got $x = {w}$ m. Find the right distance.",
             u(v, "м", "m"), [(u(w, "м", "m"), "added-instead", ("Масс ба зайг нэмдэггүй, үржүүлдэг.", "Mass and distance are multiplied, not added.")), (u(Q(b * d, a), "м", "m"), "treated-as-direct"), (u(a * d, "м", "m"), "partial-answer"), (u(d, "м", "m"), "wrong-reason", ("Масс нь өөр тул зай нь ижил биш.", "The masses differ, so the distances differ."))],
             (f"Нэмэх биш, үржүүлэх ёстой: ${a} \\cdot {d} = {b}x$, $x = {v}$ м.", f"Multiply, do not add: ${a} \\cdot {d} = {b}x$, so $x = {v}$ m."),
             ("Тэнцвэрт аль үйлдлийн үр дүн хоёр талд ижил байдаг вэ?", "In balance, which operation gives the same result on both sides?"), [f"Eq({b}*{S(v)}, {a}*{d})", f"Ne({b}*{w}, {a}*{d})"])


@G.kind("find-the-mistake", 3, [(9000, 8000, 2, 3), (7000, 10000, 2, 4), (12000, 6000, 1, 5)])
def _(m, b, x, k):
    y, v = m * x + b, m * x * k + b
    return P(f"Заал ${x}$ цаг түрээслэхэд ${big(y)}$ төгрөг. Үүний ${big(b)}$ төгрөг нь цагаас хамаарахгүй суурь төлбөр. Тэмүүлэн «${x*k}$ цаг бол ${k}$ дахин их, ${big(y*k)}$ төгрөг» гэв. Зөв төлбөрийг олоорой.",
             f"Hiring a hall for ${x}$ hour{'s' if x != 1 else ''} costs ${big(y)}$ tugriks. Of this, ${big(b)}$ tugriks is a fixed fee that does not depend on time. Temuulen says “${x*k}$ hours cost ${k}$ times as much, ${big(y*k)}$ tugriks”. Find the right cost.",
             u(v, "төгрөг", "tugriks"), [(u(y * k, "төгрөг", "tugriks"), "treated-as-direct"), (u(m * x * k, "төгрөг", "tugriks"), "forgot-start"), (u(y + m, "төгрөг", "tugriks"), "one-step-off"), (u((y - b) + b * k, "төгрөг", "tugriks"), "swap-start-rate")],
             (f"Зөвхөн цагийн хэсэг ${k}$ дахин өснө: ${big(y)} - {big(b)} = {big(m*x)}$, ${big(m*x)} \\cdot {k} + {big(b)} = {big(v)}$.", f"Only the hourly part grows ${k}$ times: ${big(y)} - {big(b)} = {big(m*x)}$, ${big(m*x)} \\cdot {k} + {big(b)} = {big(v)}$."),
             ("Аль хэсэг нь цагаас хамаарах вэ?", "Which part depends on the time?"), [f"Eq(({y} - {b})*{k} + {b}, {v})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог: загваруудыг хослуулах", "Mixed: combining models"),
         ("Хэд хэдэн загвар, график хосолсон бодлого.", "Problems that combine several models and graphs."),
         ("Шугаман, шууд, урвуу хамаарлыг нэг бодлогод хослуулан ашиглах.", "Use linear, direct and inverse relations together."),
         ("Хамаарал бүрийг тусад нь томьёогоор бичээд, дараа нь холбоно.", "Write each relation as its own formula, then connect them."))


@H.kind("multi-step", 2, [(2, 12, 36, 8), (3, 10, 40, 5), (4, 6, 30, 3)])
def _(x, y, z, n):
    k, c = x * y, Q(z, y)
    v = c * Q(k, n)
    return P(f"$y$ нь $x$-тэй урвуу, $z$ нь $y$-тэй шууд пропорционал. $x = {x}$ үед $y = {y}$, $z = {z}$. $x = {n}$ үед $z$-ийг олоорой.", f"$y$ varies inversely with $x$, and $z$ varies directly with $y$. When $x = {x}$, $y = {y}$ and $z = {z}$. Find $z$ when $x = {n}$.",
             f"${v}$", [(f"${rat(Q(k, n))}$", "partial-answer", ("Энэ нь $y$. Одоо $z$-ийг олно.", "That is $y$. Now find $z$.")), (f"${rat(Q(z*n, x))}$", "treated-as-direct"), (f"${z}$", "wrong-reason", ("$x$ өөрчлөгдвөл $y$, улмаар $z$ өөрчлөгдөнө.", "When $x$ changes, $y$ changes and so does $z$.")), (f"${rat(v + c)}$", "arith")],
             (f"$xy = {k}$ тул $x = {n}$ үед $y = {rat(Q(k, n))}$. $z = {F(z, y)} \\cdot {rat(Q(k, n))} = {v}$.", f"$xy = {k}$, so at $x = {n}$, $y = {rat(Q(k, n))}$. $z = {F(z, y)} \\cdot {rat(Q(k, n))} = {v}$."),
             ("Эхлээд $y$-ийг олоорой.", "Find $y$ first."), [f"Eq(Rational({z},{y})*Rational({x}*{y},{n}), {v})"])


@H.kind("figure", 3, [(2, 60, 3, 5, 40), (2, 80, 4, 5, 60), (3, 60, 4, 6, 40)])
def _(a, h, b, c, y):
    m = Q(h - y, c - b)
    t = c + y / m
    f = scatter([(a, h), (b, h), (c, y)], (0, 10), (0, 100), ("Минут", "Minutes"), ("Литр", "Litres"), 1, 10)
    for g in f:
        g["plane"]["paths"] = [[[0, 0], [a, h], [b, h], [c, y]]]
    return P(f"Ванны усыг дүүргээд, хэсэг хүлээгээд, буцааж юүлж эхэлжээ. Ус ижил хурдаар юүлэгдвэл ванн эхнээсээ нийт хэдэн минутын дараа хоосрох вэ?", f"A bath was filled, left for a while, and is now being emptied. If it keeps emptying at the same speed, how many minutes after the start will it be empty?",
             u(t, "минут", "minutes"), [(u(Q(h) / m, "минут", "minutes"), "partial-answer", ("Энэ нь юүлэх үргэлжлэх хугацаа.", "That is how long the emptying takes.")), (u(t + 1, "минут", "minutes"), "one-step-off"), (u(t - 1, "минут", "minutes"), "one-step-off")],
             (f"Минутад ${rat(Q(h - y, c - b))}$ литр юүлэгдэнэ. ${y}$ литрт ${rat(y/m)}$ минут хэрэгтэй: ${c} + {rat(y/m)} = {rat(t)}$.", f"It loses ${rat(Q(h - y, c - b))}$ litres a minute. The last ${y}$ litres take ${rat(y/m)}$ minutes: ${c} + {rat(y/m)} = {rat(t)}$."),
             ("Сүүлчийн хэсэгт минутад хэдэн литр буурч байна вэ?", "In the last part, how many litres go each minute?"), [f"Eq({y} - {S(m)}*({S(t)} - {c}), 0)"], fig=f)


@H.kind("compare", 2, [((1, 2, 3, 4), (3, 5), (8, 10, 17, 17)), ((1, 3, 5, 7), (2, 10), (13, 15, 20, 21)), ((2, 4, 6, 8), (-2, 40), (35, 33, 28, 26))])
def _(xs, mb, ys):
    m, b = mb
    ps = [m * x + b for x in xs]
    er = [abs(p - y) for p, y in zip(ps, ys)]
    i = er.index(max(er))
    assert er.count(max(er)) == 1
    j = lambda x, d: (f"$x = {x}$, зөрүү ${d}$", f"$x = {x}$, difference ${d}$")
    o = [k for k in range(4) if k != i]
    return P(f"$y = {lin(m, b)}$ загварыг бодит хэмжилттэй жишжээ. $x$-ийн аль утгад таамаг бодит $y$-ээс хамгийн их зөрсөн бэ? Зөрүүг бичээрэй.{tab(xs, ys)}", f"The model $y = {lin(m, b)}$ is compared with real readings. At which $x$ is the prediction farthest from the real $y$? Write the difference too.{tab(xs, ys)}",
             j(xs[i], er[i]), [(j(xs[o[0]], er[o[0]] + (er[o[0]] == 0)), "arith"), (j(xs[i], er[i] + 1), "arith"), (j(xs[o[-1]], er[o[-1]] + (er[o[-1]] == 0)), "arith"), (j(xs[o[1]], er[i]), "arith")],
             (f"Таамаг: ${', '.join(map(str, ps))}$. Зөрүү: ${', '.join(map(str, er))}$.", f"Predictions: ${', '.join(map(str, ps))}$. Differences: ${', '.join(map(str, er))}$."),
             ("Багана бүрд загварын утгыг бодоорой.", "Work out the model's value in every column."), [*[f"Eq(Abs({m}*{x} + {b} - {y}), {e})" for x, y, e in zip(xs, ys, er)], *[f"{er[i]} > {er[k]}" for k in o]])


@H.kind("reverse", 3, [(36, 4), (50, 2), (48, 3)])
def _(k, m):
    x = int((k // m) ** .5)
    y = m * x
    return P(f"$y = {inv(k)}$ ба $y = {m}x$ хамаарлын графикууд $x > 0$ үед аль цэгт огтлолцох вэ?", f"At which point with $x > 0$ do the graphs of $y = {inv(k)}$ and $y = {m}x$ meet?",
             f"${pt(x, y)}$", [(f"${pt(y, x)}$", "wrong-reason", ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped.")), (f"${pt(k//m, k)}$", "partial-answer", (f"$x^2 = {k//m}$, $x$ өөрөө биш.", f"$x^2 = {k//m}$, not $x$ itself.")), (f"${pt(x, x)}$", "arith"), (f"${pt(m, Q(k, m))}$", "wrong-reason", ("Энэ цэг шулуун дээр оршихгүй.", "This point is not on the line."))],
             (f"${m}x = {inv(k)}$, $x^2 = {k//m}$, $x = {x}$, $y = {y}$.",) * 2, ("Хоёр илэрхийллийг тэнцүүлээд $x$-ээр үржүүлээрэй.", "Set the two expressions equal and multiply by $x$."), [f"Eq({x}*{y}, {k})", f"Eq({m}*{x}, {y})"])


@H.kind("compare", 3, [((2, 12), (6, 4), 4), ((1, 10), (5, 2), 2), ((3, 20), (10, 6), 5)])
def _(p, q, n):
    m, b = two(*p, *q)
    l, i = m * n + b, Q(p[0] * p[1], n)
    return P(f"${pt(*p)}$, ${pt(*q)}$ хоёр хэмжилтэд шугаман загвар ч, урвуу пропорционал загвар ч тохирно. $x = {n}$ үед хоёр загварын таамаг хэдээр зөрөх вэ?", f"Both a linear model and an inverse variation fit the two readings ${pt(*p)}$ and ${pt(*q)}$. By how much do their predictions differ at $x = {n}$?",
             f"${l - i}$", [(f"${l}$", "partial-answer", ("Энэ нь шугаман загварын таамаг.", "That is the linear prediction.")), (f"${i}$", "partial-answer", ("Энэ нь урвуу загварын таамаг.", "That is the inverse prediction.")), (f"${l + i}$", "arith"), ("$0$", "wrong-reason", ("Загварууд зөвхөн өгсөн хоёр цэг дээр давхцана.", "The models agree only at the two given points."))],
             (f"Шугаман: $y = {lin(m, b)}$, утга нь ${l}$. Урвуу: $y = {inv(p[0]*p[1])}$, утга нь ${i}$. ${l} - {i} = {l-i}$.", f"Linear: $y = {lin(m, b)}$, value ${l}$. Inverse: $y = {inv(p[0]*p[1])}$, value ${i}$. ${l} - {i} = {l-i}$."),
             ("Хоёр загварын томьёог тус тусад нь бичээрэй.", "Write the formula of each model."), [*[f"Eq({m}*{x} + {b}, {y})" for x, y in (p, q)], f"Eq({p[0]}*{p[1]}, {q[0]}*{q[1]})", f"Eq({m}*{n} + {b} - Rational({p[0]*p[1]},{n}), {l-i})"])


@H.kind("modelling", 3, [(240000, 5000, 17000), (180000, 8000, 20000), (350000, 6000, 20000)])
def _(s, t, y):
    n = Q(s, y - t)
    assert n.q == 1
    return P(f"Анги музейд явахдаа автобусны хөлс ${big(s)}$ төгрөгийг тэнцүү хувааж төлөөд, хүн бүр ${t}$ төгрөгийн тасалбар авчээ. Нэг хүний зардал ${big(y)}$ төгрөг болсон бол хэдэн хүн явсан бэ?", f"On a class trip the ${big(s)}$ tugrik bus was shared equally and everyone bought {'an' if t == 8000 else 'a'} ${t}$ tugrik museum ticket. Each person spent ${big(y)}$ tugriks. How many people went?",
             u(n, "хүн", "people"), [(u(s // y, "хүн", "people"), "forgot-start", ("Тасалбарын үнийг хасаагүй байна.", "The ticket price was not removed.")), (u(s // (y + t), "хүн", "people"), "sign-of-rate", ("Тасалбарын үнийг нэмэх биш, хасах ёстой.", "The ticket price has to be subtracted, not added.")), (u(n + 5, "хүн", "people"), "arith"), (u(s // t, "хүн", "people"), "partial-answer")],
             (f"Нэг хүнд ноогдох автобусны хөлс ${big(y)} - {t} = {big(y-t)}$. ${big(s)} : {big(y-t)} = {n}$.", f"Each person's bus share is ${big(y)} - {t} = {big(y-t)}$. ${big(s)} : {big(y-t)} = {n}$."),
             ("Нэг хүн автобусанд хэдэн төгрөг төлсөн бэ?", "How much did each person pay for the bus?"), [f"Eq(Rational({s},{n}) + {t}, {y})"])


@H.kind("multi-step", 2, [((2, 4), 16, (4, 7)), ((3, 5), 45, (2, 6)), ((4, 6), 12, (10, 3))])
def _(a, z, b):
    k = Q(z, a[0] * a[1])
    v = k * b[0] * b[1]
    return P(f"$z$ нь $x$ ба $y$-ийн үржвэртэй шууд пропорционал. $x = {a[0]}$, $y = {a[1]}$ үед $z = {z}$. $x = {b[0]}$, $y = {b[1]}$ үед $z$-ийг олоорой.", f"$z$ varies directly with the product of $x$ and $y$. When $x = {a[0]}$ and $y = {a[1]}$, $z = {z}$. Find $z$ when $x = {b[0]}$ and $y = {b[1]}$.",
             f"${v}$", [(f"${b[0]*b[1]}$" if k != 1 else f"${v+1}$", "partial-answer", ("$k$-ээр үржүүлээгүй байна.", "It was not multiplied by $k$.")), (f"${rat(Q(z*b[0], a[0]))}$", "partial-answer", ("Зөвхөн $x$-ийн өөрчлөлтийг тооцжээ.", "Only the change in $x$ was used.")), (f"${rat(Q(z*(b[0]+b[1]), a[0]+a[1]))}$", "added-instead"), (f"${rat(v + k)}$", "arith"), (f"${rat(v * 2)}$", "arith")],
             (f"$z = kxy$, $k = {F(z, a[0]*a[1])} = {rat(k)}$. $z = {rat(k)} \\cdot {b[0]} \\cdot {b[1]} = {v}$.",) * 2, ("$z = kxy$ гэж бичээд $k$-г олоорой.", "Write $z = kxy$ and find $k$."), [f"Eq(Rational({z},{a[0]*a[1]})*{b[0]}*{b[1]}, {v})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхам, өөрийн санаа шаардсан бодлого.", "Problems that need several steps and an idea of your own."),
         ("Загваруудыг шинэ нөхцөлд бие даан хэрэглэх.", "Use the models on your own in a new situation."),
         ("Мэдэгдэхгүй хэмжигдэхүүнийг үсгээр тэмдэглэнэ. Заримдаа тэр нь хураагдаж алга болно.", "Give an unknown quantity a letter. Sometimes it cancels out."))


@X.kind("explain", 4, [(25,), (100,), (-20,)])
def _(p):
    f = Q(100 + p, 100)
    d = (1 / f - 1) * 100
    a, b = (("ихсэхэд", "increases"), ("буурах", "decrease")) if p > 0 else (("буурахад", "decreases"), ("ихсэх", "increase"))
    v = abs(d)
    return P(f"$y$ нь $x$-тэй урвуу пропорционал. $x$ нь ${abs(p)}$ хувиар {a[0]} $y$ хэдэн хувиар {b[0]} вэ?", f"$y$ varies inversely with $x$. By what percent does $y$ {b[1]} when $x$ {a[1]} by ${abs(p)}$ percent?",
             u(v, "хувь", "percent"), [(u(abs(p), "хувь", "percent"), "added-instead", ("Хувиуд ижил биш. $x = 100$ гэж аваад туршаарай.", "The percentages are not the same. Try $x = 100$.")), (u(100 / f if p > 0 else 100 * f, "хувь", "percent"), "partial-answer", ("Энэ нь үлдсэн хувь, өөрчлөлт биш.", "That is what is left, not the change.")), (u(100 + p, "хувь", "percent"), "partial-answer"), (u(v + 5, "хувь", "percent"), "arith"), (u(v / 2, "хувь", "percent"), "arith")],
             (f"$x$ нь ${dec(f)}$ дахин болбол $y$ нь ${rat(1/f)}$ дахин болно. Өөрчлөлт ${dec(v)}$ хувь.", f"If $x$ is multiplied by ${dec(f)}$, $y$ is multiplied by ${rat(1/f)}$. The change is ${dec(v)}$ percent."),
             ("$x$ ямар тоогоор үржигдэв? $y$ ямар тоонд хуваагдах вэ?", "What was $x$ multiplied by? What is $y$ divided by?"), [f"Eq((1/{S(f)} - 1)*100, {S(d)})"])


@X.kind("multi-step", 5, [(4, 6), (3, 6), (5, 15)])
def _(a, b):
    t = 1 / (Q(2, a) - Q(1, b))
    assert t.q == 1
    return P(f"Ижил өндөртэй хоёр лааг зэрэг асаав. Эхнийх нь ${a}$ цагт, хоёр дахь нь ${b}$ цагт жигд шатаж дуусна. Хэдэн цагийн дараа хоёр дахь лаа эхнийхээс ${2}$ дахин өндөр байх вэ?", f"Two candles of the same height are lit together. The first burns down steadily in ${a}$ hours, the second in ${b}$ hours. After how many hours is the second ${2}$ times as tall as the first?",
             u(t, "цаг", "hours"), [(u(Q(a, 2), "цаг", "hours") if Q(a, 2) != t else u(Q(b, 2), "цаг", "hours"), "partial-answer", ("Зөвхөн нэг лааны хагасыг авч үзжээ.", "Only half of one candle was considered.")), (u(b - a, "цаг", "hours"), "added-instead"), (u(Q(a + b, 2), "цаг", "hours"), "added-instead"), (u(t + 1, "цаг", "hours"), "arith"), (u(Q(t, 2), "цаг", "hours"), "arith")],
             (f"Анхны өндрийг $1$ гэе. $1 - {F('t', b)} = 2(1 - {F('t', a)})$, эндээс $t = {t}$.", f"Take the first height as $1$. $1 - {F('t', b)} = 2(1 - {F('t', a)})$, which gives $t = {t}$."),
             ("Анхны өндрийг $1$ гэж авбал лаа тус бүр цагт ямар хэсгээрээ богиносох вэ?", "Take the height as $1$. How much does each candle lose in an hour?"), [f"Eq(1 - Rational({t},{b}), 2*(1 - Rational({t},{a})))"])


@X.kind("multi-step", 5, [(60, 40), (30, 60), (90, 45)])
def _(a, b):
    v = Q(2 * a * b, a + b)
    return P(f"Дорж тосгон руу ${a}$ км/ц, буцахдаа мөн замаар ${b}$ км/ц хурдтай явжээ. Нийт замын дундаж хурдыг олоорой.", f"Dorj drove to a village at ${a}$ km/h and came back along the same road at ${b}$ km/h. Find the average speed for the whole trip.",
             u(v, "км/ц", "km/h"), [(u(Q(a + b, 2), "км/ц", "km/h"), "added-instead", ("Удаан явсан хэсэгт илүү их хугацаа зарцуулсан тул энгийн дундаж болохгүй.", "More time was spent at the slower speed, so the simple mean is wrong.")), (u(a + b, "км/ц", "km/h"), "arith"), (u(v + 5, "км/ц", "km/h"), "arith"), (u(v / 2, "км/ц", "km/h"), "partial-answer", ("Зам хоёр удаа туулагдсан.", "The road was driven twice."))],
             (f"Нэг талын замыг $d$ гэе. Хугацаа ${F('d', a)} + {F('d', b)}$, зам $2d$. Дундаж хурд $2d : \\left({F('d', a)} + {F('d', b)}\\right) = {v}$ км/ц.", f"Let one way be $d$. The time is ${F('d', a)} + {F('d', b)}$ and the distance $2d$. The average is $2d : \\left({F('d', a)} + {F('d', b)}\\right) = {v}$ km/h."),
             ("Замын уртыг өөрөө сонгоод туршаарай.", "Choose a length for the road and try it."), [f"Eq(2/(Rational(1,{a}) + Rational(1,{b})), {v})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
