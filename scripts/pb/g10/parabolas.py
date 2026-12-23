# -*- coding: utf-8 -*-
"""Grade 10 · Quadratic functions and parabolas.

Skill: read a parabola in its three forms (vertex, standard, factored), in a
table and in a graph, pass from one to another, and use the vertex to find a
greatest or least value.
What goes wrong: the sign of h, the sign of -b/2a, the constant of the vertex
form taken for the y-intercept, a forgotten in front of the bracket, the place
of the maximum given instead of its value.
Can do it: turn a story into a quadratic function, find its best value, and
sketch or recognise the graph from a few features.
"""
from bank_kit import WHY, P, Part, Q, S, W, big, curve, geo_fig, par, plane, pt, rat, seg, sg, table

UNIT, PREFIX = "quadratic-functions", "g10-qf"
TITLE = ("Квадрат функц ба парабол", "Quadratic Functions & Parabolas")
BLURB = ("Оройн, стандарт, үржигдэхүүнд задалсан хэлбэр, тэгш хэмийн тэнхлэг, тэнхлэгүүдтэй огтлолцох цэг, график унших, хамгийн их ба хамгийн бага утгын бодлого.",
         "Vertex, standard and factored form, the axis of symmetry, intercepts, reading graphs, and maximum and minimum problems.")
MASTERY = {
    "skill": ("Параболыг оройн, стандарт, үржигдэхүүнд задалсан хэлбэр, хүснэгт, графикаар нь уншиж, нэг хэлбэрээс нөгөөд шилжүүлж, оройг ашиглан хамгийн их ба бага утгыг олно.",
              "Read a parabola in vertex, standard and factored form, in a table and in a graph, move between them, and use the vertex to find a greatest or least value."),
    "mistakes": [
        ("$y = a(x-h)^2 + k$ хэлбэрээс $h$-ийн тэмдгийг эсрэгээр унших.", "Reading the sign of $h$ the wrong way round in $y = a(x-h)^2 + k$."),
        ("$x = -\\frac{b}{2a}$ томьёоны хасах тэмдэг эсвэл $2$-ыг орхих.", "Dropping the minus sign or the $2$ in $x = -\\frac{b}{2a}$."),
        ("Оройн хэлбэрийн $k$-г $y$ тэнхлэгтэй огтлолцох цэг гэж үзэх.", "Taking the $k$ of the vertex form for the $y$-intercept."),
        ("Графикаас тэгшитгэл бичихдээ $a$ коэффициентыг мартах.", "Forgetting the coefficient $a$ when writing an equation from a graph."),
        ("Хамгийн их утгын оронд түүнд хүрэх $x$-ийг бичих.", "Giving the $x$ where the maximum occurs instead of the maximum value."),
    ],
    "canDo": ("Бодит бодлогыг квадрат функцээр загварчилж хамгийн сайн утгыг олж, хэдхэн шинжээр нь графикийг таньж, тэгшитгэлийг бичнэ.",
              "Model a real problem with a quadratic function, find the best value, and recognise a graph and write its equation from a few features."),
}
WHY.update({
    "h-sign": ("$h$ бол хаалтыг тэг болгодог $x$. Тэмдгийг эсрэгээр авчээ.", "$h$ is the $x$ that makes the bracket zero. Its sign was taken the wrong way round."),
    "k-sign": ("$k$-гийн тэмдгийг алджээ.", "The sign of $k$ was lost."),
    "a-sign": ("$a$-ийн тэмдэг буруу байна: парабол дээшээ нээгдсэн үү, доошоо нээгдсэн үү?", "The sign of $a$ is wrong. Does the parabola open up or down?"),
    "swap-xy": ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped."),
    "forgot-a": ("$a$ коэффициентыг мартжээ.", "The coefficient $a$ was forgotten."),
    "forgot-square": ("Квадрат зэргийг мартжээ.", "The square was forgotten."),
    "a-upside": ("Хуваалтыг урвуу хийжээ.", "The division is upside down."),
    "axis-sign": ("$x = -\\frac{b}{2a}$ томьёоны хасах тэмдгийг орхижээ.", "The minus sign in $x = -\\frac{b}{2a}$ was dropped."),
    "no-half": ("$2$-т хуваахаа мартжээ.", "It was not divided by $2$."),
    "k-as-c": ("$x = 0$ гэж орлуулаагүй байна.", "$x = 0$ was not substituted."),
    "c-as-k": ("Энэ нь $y$ тэнхлэгтэй огтлолцох утга. Оройн $y$-ийг олохын тулд оройн $x$-ийг орлуулна.", "That is the value on the $y$-axis. For the vertex, substitute the $x$ of the vertex."),
    "x-not-value": ("Энэ нь оройн $x$. Харин $y$-ийн утгыг асуусан.", "That is the $x$ of the vertex. The value of $y$ was asked for."),
    "roots-sign": ("Хаалт бүр $x$-ийн ямар утганд тэг болохыг шалгаарай. Тэмдгүүд эсрэгээр болжээ.", "Check when each bracket is zero. The signs are the wrong way round."),
    "one-root": ("Парабол тэгш хэмтэй тул тэнхлэгийн нөгөө талд бас нэг цэг бий.", "The parabola is symmetric, so there is another point on the other side of the axis."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин орлуулж шалгаарай.", "There is a slip in the arithmetic. Substitute again and check."),
    "middle-term": ("$(x-h)^2$-ыг задлахад дундах гишүүн гарна. Түүнийг орхижээ.", "Expanding $(x-h)^2$ gives a middle term, and it was left out."),
    "distance": ("Энэ нь хоёр цэгийн хоорондох зай, координат биш.", "That is a distance between two points, not a coordinate."),
    "half-only": ("Тэнхлэгийн зөвхөн нэг талын хэсгийг авчээ.", "Only the part on one side of the axis was taken."),
    "wrong-direction": ("Тэнцэтгэл бишийн тэмдэг эсрэг байна. Нэг тоо авч шалгаарай.", "The inequality points the wrong way. Test it with a number."),
    "count": ("Оройн байрлал ба параболын чиглэлийг хамтад нь харна.", "Look at the position of the vertex together with the direction of the parabola."),
    "wrong-reason": ("Энэ нь шалтгаан биш.", "That is not the reason."),
    "half-area": ("Гурвалжны талбайд хагасыг нь авна.", "For a triangle, take half."),
})


# --- helpers ----------------------------------------------------------------
def co(a, t):
    """A coefficient in front of a term: co(-1, 'x') -> '-x'."""
    a = Q(a)
    return t if a == 1 else "-" + t if a == -1 else rat(a) + t


def br_(h, x="x"):
    return f"({x} {sg(-Q(h))})" if h else x


def vf(a, h, k):
    """a(x - h)^2 + k."""
    return co(a, br_(h) + "^2") + (f" {sg(k)}" if k else "")


def qd(a, b, c, x="x"):
    """ax^2 + bx + c."""
    t = co(a, f"{x}^2")
    if b:
        t += f" {'-' if b < 0 else '+'} {co(abs(Q(b)), x)}"
    return t + (f" {sg(c)}" if c else "")


def ff(a, p, q):
    """a(x - p)(x - q), a zero root written as x, the smaller root first."""
    p, q = sorted((Q(p), Q(q)))
    if q == 0:
        p, q = q, p
    return co(a, br_(p) + br_(q))


def std(a, h, k):
    return Q(a), -2 * Q(a) * h, Q(a) * h * h + k


def e(a, h, k, x="x"):
    """Vertex form for sympy."""
    return f"({S(a)}*({x}-({S(h)}))**2+({S(k)}))"


def s(a, b, c, x="x"):
    return f"({S(a)}*({x})**2+({S(b)})*({x})+({S(c)}))"


def same(u, v):
    return f"Eq(expand({u}), expand({v}))"


def fig(a, h, k, x=(-6, 6), y=(-6, 6), **kw):
    if "points" in kw:
        kw["points"] = [(float(p[0]), float(p[1]), *p[2:]) for p in kw["points"]]
    return plane(x=x, y=y, paths=curve(lambda t: float(a) * (t - float(h)) ** 2 + float(k), x, y), **kw)


def tab(xs, ys):
    c = lambda v: v if isinstance(v, str) else f"${rat(v)}$"
    return table(["$x$", *map(c, xs)], [["$y$", *map(c, ys)]])


def two(p, q):
    return f"$x = {rat(min(p, q))},\\ x = {rat(max(p, q))}$"


def u(v, mn, en):
    return (f"${v if isinstance(v, str) else rat(v)}$ {mn}", f"${v if isinstance(v, str) else rat(v)}$ {en}")


def d1(v):
    """A decimal with no trailing zeros."""
    return f"{float(v):g}"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Параболтай танилцах", "Meet the parabola"),
         ("Хамгийн энгийн параболын чиглэл, өргөн, тэгш хэмийг судална.", "The direction, width and symmetry of the simplest parabolas."),
         ("$y = ax^2$ функцийн график ба хүснэгтийг унших, $a$-г олох.", "Read the graph and table of $y = ax^2$ and find $a$."),
         ("$a$-ийн тэмдэг чиглэлийг, $|a|$ нь өргөнийг заана. $x$ ба $-x$ үед $y$ ижил.", "The sign of $a$ gives the direction and $|a|$ the width. $x$ and $-x$ give the same $y$."))


@A.kind("figure", 1, [(2, -3), (-1, -4), (3, -5)])
def _(a, x):
    v = a * x * x
    return P(f"Хүснэгтэд $y = ax^2$ функцийн утгыг өгчээ. $p$-г олоорой.{tab([1, 2, x], [a, 4*a, '$p$'])}", f"The table belongs to a function $y = ax^2$. Find $p$.{tab([1, 2, x], [a, 4*a, '$p$'])}",
             f"${v}$", [(f"${-v}$", "a-sign", ("Сөрөг тооны квадрат эерэг. Тэмдгийг дахин шалгаарай.", "The square of a negative number is positive. Check the sign again.") if a > 0 else ("$a$-ийн хасах тэмдгийг орхижээ.", "The minus sign of $a$ was dropped.")), (f"${a*x}$", "forgot-square"), (f"${x*x}$", "forgot-a") if a != 1 else (f"${2*v}$", "arith"), (f"${2*a*x}$", "forgot-square", ("Квадрат зэрэг нь $2$-оор үржүүлэх үйлдэл биш.", "Squaring is not multiplying by $2$.")), (f"${(a*x)**2}$", "arith", ("Эхлээд квадрат зэрэгт дэвшүүлж, дараа нь $a$-аар үржүүлнэ.", "Square first, then multiply by $a$."))],
             (f"$x = 1$ үед $y = a$ тул $a = {a}$. $p = {a} \\cdot {par(x)}^2 = {v}$.", f"When $x = 1$, $y = a$, so $a = {a}$. Then $p = {a} \\cdot {par(x)}^2 = {v}$."),
             ("$x = 1$ багана $a$-г шууд өгнө.", "The column $x = 1$ gives $a$ at once."), [f"Eq({a}*({x})**2, {v})", f"Eq({a}*2**2, {4*a})"])


@A.kind("figure", 2, [(2, 2), (Q(-1, 2), 2), (Q(1, 4), 4)])
def _(a, x):
    a = Q(a)
    y = a * x * x
    return P("Зурагт $y = ax^2$ функцийн график өгчээ. $a$-г олоорой.", "The graph of $y = ax^2$ is shown. Find $a$.",
             f"${rat(a)}$", [(f"${rat(Q(y, x))}$", "forgot-square"), (f"${rat(-a)}$", "a-sign"), (f"${rat(1/a)}$", "a-upside"), (f"${rat(y)}$", "arith", ("Энэ нь цэгийн $y$. Үүнийг $x^2$-д хуваана.", "That is the $y$ of the point. Divide it by $x^2$."))],
             (f"График ${pt(x, y)}$ цэгийг дайрна: ${rat(y)} = a \\cdot {x}^2$, эндээс $a = {rat(a)}$.", f"The graph passes through ${pt(x, y)}$: ${rat(y)} = a \\cdot {x}^2$, so $a = {rat(a)}$."),
             ("Тэмдэглэсэн цэгийн координатыг $y = ax^2$-д орлуулаарай.", "Substitute the marked point into $y = ax^2$."), [f"Eq({S(a)}*{x}**2, {S(y)})"],
             fig=fig(a, 0, 0, (-5, 5), (-2, 8) if a > 0 else (-8, 2), points=[(x, y)]))


AT = {Q(2): (1.5, 4.5), Q(1, 2): (-3, 4.5), Q(-1): (2, -4), Q(-1, 2): (-3, -4.5), Q(1): (-2, 4), Q(-2): (1.5, -4.5), Q(1, 3): (-3, 3)}


@A.kind("compare", 2, [(2, Q(1, 2), -1), (Q(-1, 2), 1, -2), (Q(1, 3), -1, 2)])
def _(*v):
    v = [Q(t) for t in v]
    o = sorted("abc", key=lambda n: v["abc".index(n)])
    ch = lambda q: "$" + " < ".join(q) + "$"
    ab = sorted("abc", key=lambda n: abs(v["abc".index(n)]))
    return P("Зурагт $y = ax^2$, $y = bx^2$, $y = cx^2$ функцийн графикууд өгчээ. График бүрийг коэффициентын үсгээр нь тэмдэглэв. $a$, $b$, $c$-г $<$ тэмдгээр өсөх дарааллаар бичээрэй.",
             "The graphs of $y = ax^2$, $y = bx^2$ and $y = cx^2$ are shown, each marked with the letter of its coefficient. Write $a$, $b$, $c$ in increasing order with $<$ signs.",
             ch(o), [(ch(o[::-1]), "wrong-direction", ("Дарааллыг эсрэгээр бичжээ. Хамгийн багаас нь эхэлнэ.", "The order is reversed. Start with the smallest.")), (ch(ab), "a-sign", ("Доошоо нээгдсэн параболын коэффициент сөрөг, иймд хамгийн бага.", "A parabola that opens down has a negative coefficient.")), (ch([o[0], o[2], o[1]]), *(("a-upside", ("Нарийн параболын $|a|$ их байдаг.", "The narrower parabola has the larger $|a|$.")) if v["abc".index(o[1])] > 0 else ("a-sign", (f"Доошоо нээгдсэн параболын коэффициент сөрөг, дээшээ нээгдсэнийх эерэг. Иймд ${o[2]}$ хамгийн их.", f"A parabola opening down has a negative coefficient and one opening up a positive one, so ${o[2]}$ is the largest.")))), (ch([o[1], o[0], o[2]]), "a-upside", ("Чиглэл ба өргөнийг хоёуланг нь шалгаарай.", "Check both the direction and the width."))],
             ("Доошоо нээгдсэн параболын коэффициент сөрөг, дээшээ нээгдсэнийх эерэг. Нэг чиглэлтэй хоёрын нарийн нь $|a|$ ихтэй.", "A parabola opening down has a negative coefficient and one opening up a positive one. Of two with the same direction, the narrower has the larger $|a|$."),
             ("Эхлээд тэмдгээр нь, дараа нь өргөнөөр нь ялгаарай.", "Sort them by sign first, then by width."), [f"{S(v['abc'.index(o[0])])} < {S(v['abc'.index(o[1])])}", f"{S(v['abc'.index(o[1])])} < {S(v['abc'.index(o[2])])}"],
             fig=plane(x=(-5, 5), y=(-5, 5), paths=[p for t in v for p in curve(lambda q, t=t: float(t) * q * q, (-5, 5), (-5, 5))], points=[(*AT[t], n) for t, n in zip(v, "abc")]))


@A.kind("recall", 1, [(-4, 7), (3, -5), (6, 9)])
def _(x, y):
    return P(f"${pt(x, y)}$ цэг $y = ax^2$ парабол дээр оршино. Энэ парабол дээрх $y = {y}$ байх нөгөө цэгийг бичээрэй.", f"The point ${pt(x, y)}$ lies on a parabola $y = ax^2$. Write the other point of the parabola with $y = {y}$.",
             f"${pt(-x, y)}$", [(f"${pt(x, -y)}$", "swap-xy", ("Парабол $x$ тэнхлэгийн хувьд биш, $y$ тэнхлэгийн хувьд тэгш хэмтэй.", "The parabola is symmetric about the $y$-axis, not the $x$-axis.")), (f"${pt(-x, -y)}$", "swap-xy", ("$y$ хэвээр үлдэх ёстой.", "$y$ has to stay the same.")), (f"${pt(y, x)}$", "swap-xy")],
             (f"$(-x)^2 = x^2$ тул $x = {-x}$ үед ч $y = {y}$ байна.", f"Since $(-x)^2 = x^2$, $x = {-x}$ also gives $y = {y}$."),
             ("Тэгш хэмийн тэнхлэг нь $x = 0$.", "The axis of symmetry is $x = 0$."), [f"Eq(({x})**2, ({-x})**2)"])


@A.kind("find-the-mistake", 2, [(-1, -4), (-2, -3), (-3, -2)])
def _(a, x):
    v = a * x * x
    f = f"y = {qd(a, 0, 0)}"
    return P(f"Болд ${f}$ функцийн $x = {x}$ үеийн утгыг $y = {(a*x)**2}$ гэж олжээ. Алдааг нь засаж зөв утгыг бичээрэй.", f"For ${f}$ Bold found $y = {(a*x)**2}$ when $x = {x}$. Correct him and write the right value.",
             f"${v}$", [(f"${-v}$", "a-sign", ("Өмнөх хасах тэмдгийг орхижээ.", "The minus sign in front was dropped.")), (f"${a*x}$", "forgot-square"), (f"${-a*x}$", "forgot-square"), (f"${2*a*x}$", "forgot-square", ("Квадрат зэрэг нь $2$-оор үржүүлэх үйлдэл биш.", "Squaring is not multiplying by $2$."))],
             (f"Болд эхлээд үржүүлээд дараа нь квадрат зэрэгт дэвшүүлжээ. Зөв нь: ${par(x)}^2 = {x*x}$, ${a} \\cdot {x*x} = {v}$.", f"Bold multiplied first and squared afterwards. Correct: ${par(x)}^2 = {x*x}$ and ${a} \\cdot {x*x} = {v}$."),
             ("Зөвхөн $x$ квадрат зэрэгтэй байна.", "Only $x$ is squared."), [f"Eq({a}*({x})**2, {v})", f"Eq(({a}*({x}))**2, {(a*x)**2})"])


@A.kind("modelling", 3, [(40, 80), (30, 90), (40, 60)])
def _(p, q):
    r = Q(q, p)
    v = r * r
    return P(f"Машины тоормослох зам $d = \\frac{{v^2}}{{100}}$ (метр), энд $v$ нь хурд (км/ц). Хурд ${p}$ км/ц-ээс ${q}$ км/ц болж өсвөл тоормослох зам хэд дахин уртсах вэ?", f"The braking distance of a car is $d = \\frac{{v^2}}{{100}}$ metres at a speed of $v$ km/h. The speed rises from ${p}$ km/h to ${q}$ km/h. How many times longer does the braking distance become?",
             (f"${d1(v)}$ дахин", f"${d1(v)}$ times"), [(u(d1(r), "дахин", "times"), "forgot-square", ("Энэ нь хурд хэд дахин өссөнийг заана. Зам хурдны квадратаар өснө.", "That is how many times the speed grew. The distance grows with its square.")), (u(d1(r**3), "дахин", "times"), "arith", ("Харьцааг гурван удаа биш, хоёр удаа үржүүлнэ.", "Multiply the ratio by itself twice, not three times.")), (u(q-p, "дахин", "times"), "arith", ("Энэ нь хурдны ялгавар.", "That is the difference of the speeds.")), (u(d1(2*r), "дахин", "times"), "forgot-square", ("Квадрат зэрэг нь $2$-оор үржүүлэх үйлдэл биш.", "Squaring is not multiplying by $2$."))],
             (f"Эхэндээ ${d1(Q(p*p,100))}$ м, дараа нь ${d1(Q(q*q,100))}$ м. ${d1(Q(q*q,100))} \\div {d1(Q(p*p,100))} = {d1(v)}$.", f"First ${d1(Q(p*p,100))}$ m, then ${d1(Q(q*q,100))}$ m. ${d1(Q(q*q,100))} \\div {d1(Q(p*p,100))} = {d1(v)}$."),
             ("Хоёр замыг тус тусад нь олоод харьцуулаарай.", "Find both distances, then compare them."), [f"Eq(Rational({q}**2, {p}**2), {S(v)})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Оройн хэлбэр", "Vertex form"),
         ("Орой ба тэнхлэгийг хаалтнаас нь уншина.", "Read the vertex and the axis from the bracket."),
         ("$y = a(x-h)^2 + k$ хэлбэрээс оройг олох, графикаас энэ хэлбэрийг бичих.", "Find the vertex from $y = a(x-h)^2 + k$ and write this form from a graph."),
         ("Орой нь $(h,\\ k)$. $h$ бол хаалтыг тэг болгодог $x$. $a$-г өөр нэг цэгээс олно.", "The vertex is $(h,\\ k)$, where $h$ makes the bracket zero. Another point gives $a$."))


@B.kind("direct", 1, [(2, 1, -5), (-1, -4, 3), (-3, 2, 6)])
def _(a, h, k):
    return P(f"$y = {vf(a, h, k)}$ параболын оройг олоорой.", f"Find the vertex of the parabola $y = {vf(a, h, k)}$.",
             f"${pt(h, k)}$", [(f"${pt(-h, k)}$", "h-sign"), (f"${pt(k, h)}$", "swap-xy"), (f"${pt(h, -k)}$", "k-sign"), (f"${pt(a, k)}$", "arith", ("Хаалтын өмнөх тоо өргөн ба чиглэлийг заана, оройг биш.", "The number in front of the bracket gives width and direction, not the vertex."))],
             (f"Хаалт $x = {h}$ үед тэг болж, $y = {k}$ гарна. Орой нь ${pt(h, k)}$.", f"The bracket is zero when $x = {h}$, and then $y = {k}$. The vertex is ${pt(h, k)}$."),
             ("Хаалтыг тэг болгох $x$-ийг олоорой.", "Find the $x$ that makes the bracket zero."), [f"Eq({e(a, h, k, f'({h})')}, {k})", f"Eq({e(a, h, k, f'({h}+1)')}, {e(a, h, k, f'({h}-1)')})"])


@B.kind("figure", 2, [(1, 2, -3), (-1, -1, 4), (1, -3, 1)])
def _(a, h, k):
    return P(f"Зурагт өгсөн парабол нь $y = {co(a, 'x^2')}$ параболыг зөөхөд гарчээ. Тэгшитгэлийг нь оройн хэлбэрээр бичээрэй.", f"The parabola in the graph is $y = {co(a, 'x^2')}$ moved to a new place. Write its equation in vertex form.",
             f"$y = {vf(a, h, k)}$", [(f"$y = {vf(a, -h, k)}$", "h-sign"), (f"$y = {vf(a, h, -k)}$", "k-sign"), (f"$y = {vf(a, k, h)}$", "swap-xy"), (f"$y = {vf(-a, h, k)}$", "a-sign")],
             (f"Орой нь ${pt(h, k)}$ цэгт байна. $y = {vf(a, h, k)}$.", f"The vertex is at ${pt(h, k)}$, so $y = {vf(a, h, k)}$."),
             ("Оройн координатыг зургаас уншаарай.", "Read the coordinates of the vertex from the graph."), [f"Eq({e(a, h, k, f'({h})')}, {k})", f"Eq({e(a, h, k, f'({h}+2)')}, {k+4*a})"],
             fig=fig(a, h, k))


@B.kind("figure", 3, [(2, 1, -4, 2), (Q(-1, 2), -1, 4, 2), (Q(1, 4), 2, -1, -4)])
def _(a, h, k, d):
    a = Q(a)
    p = (h + d, a * d * d + k)
    dy = p[1] - k
    return P("Параболын орой ба түүний өөр нэг цэгийг тэмдэглэв. Тэгшитгэлийг оройн хэлбэрээр бичээрэй.", "The vertex of the parabola and one more point are marked. Write its equation in vertex form.",
             f"$y = {vf(a, h, k)}$", [(f"$y = {vf(1 if a > 0 else -1, h, k)}$", "forgot-a"), (f"$y = {vf(dy, h, k)}$", "forgot-square", ("$y$-ийн өөрчлөлтийг $(x-h)^2$-д хуваах үлджээ.", "The change in $y$ still has to be divided by $(x-h)^2$.")), (f"$y = {vf(a, -h, k)}$", "h-sign"), (f"$y = {vf(-a, h, k)}$", "a-sign")],
             (f"Орой ${pt(h, k)}$ тул $y = a{br_(h)}^2 {sg(k)}$. ${pt(*p)}$ цэгийг орлуулна: ${rat(p[1])} = a \\cdot {d*d} {sg(k)}$, $a = {rat(a)}$.", f"The vertex is ${pt(h, k)}$, so $y = a{br_(h)}^2 {sg(k)}$. Substitute ${pt(*p)}$: ${rat(p[1])} = a \\cdot {d*d} {sg(k)}$, $a = {rat(a)}$."),
             ("Оройг орлуулаад, $a$-г нөгөө цэгээс нь олоорой.", "Put in the vertex, then find $a$ from the other point."), [f"Eq({e(a, h, k, f'({p[0]})')}, {S(p[1])})"],
             fig=fig(a, h, k, points=[(h, k), p]))


MV = {("x", -1): ("зүүн тийш", "left"), ("x", 1): ("баруун тийш", "right"), ("y", -1): ("доош", "down"), ("y", 1): ("дээш", "up")}
sgn = lambda v: 1 if v > 0 else -1


@B.kind("direct", 2, [(1, -3, -2), (-2, 5, 1), (3, -1, 4)])
def _(a, h, k):
    m, n = MV["x", sgn(h)], MV["y", sgn(k)]
    return P(f"$y = {co(a, 'x^2')}$ параболыг {m[0]} ${abs(h)}$ нэгж, {n[0]} ${abs(k)}$ нэгж зөөв. Шинэ параболын тэгшитгэлийг оройн хэлбэрээр бичээрэй.", f"The parabola $y = {co(a, 'x^2')}$ is moved ${abs(h)}$ {'unit' if abs(h) == 1 else 'units'} {m[1]} and ${abs(k)}$ {'unit' if abs(k) == 1 else 'units'} {n[1]}. Write the new equation in vertex form.",
             f"$y = {vf(a, h, k)}$", [(f"$y = {vf(a, -h, k)}$", "h-sign"), (f"$y = {vf(a, h, -k)}$", "k-sign"), (f"$y = {vf(a, k, h)}$", "swap-xy", ("Хэвтээ ба босоо зөөлтийг сольжээ.", "The horizontal and vertical moves are swapped.")), (f"$y = {vf(a, -h, -k)}$", "h-sign")],
             (f"Орой нь $(0,\\ 0)$ цэгээс ${pt(h, k)}$ цэгт очно. $y = {vf(a, h, k)}$.", f"The vertex goes from $(0,\\ 0)$ to ${pt(h, k)}$. So $y = {vf(a, h, k)}$."),
             ("Орой нь хаана очсоныг эхлээд олоорой.", "First find where the vertex lands."), [f"Eq({e(a, h, k, f'({h})')}, {k})"])


@B.kind("reverse", 3, [((1, 2), (-3, -1)), ((-4, -5), (2, 0)), ((3, -2), (1, 6))])
def _(p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]
    t = lambda x, y: tuple(f"${abs(x)}$ {('нэгж', 'units')[i]} {MV['x', sgn(x)][i]}, ${abs(y)}$ {('нэгж', 'units')[i]} {MV['y', sgn(y)][i]}" for i in (0, 1))
    return P(f"$y = {vf(1, *p)}$ параболыг зөөж $y = {vf(1, *q)}$ параболтой давхцуулав. Хэвтээ чиглэлд болон босоо чиглэлд хэдэн нэгж, аль тийш зөөсөн бэ?", f"The parabola $y = {vf(1, *p)}$ is moved onto $y = {vf(1, *q)}$. How many units does it move horizontally and vertically, and which way?",
             t(dx, dy), [(t(-dx, dy), "h-sign", ("Хэвтээ чиглэл эсрэг байна. Хоёр оройн $x$-ийг жишээрэй.", "The horizontal direction is wrong. Compare the $x$ of the two vertices.")), (t(dx, -dy), "k-sign", ("Босоо чиглэл эсрэг байна. Хоёр оройн $y$-ийг жишээрэй.", "The vertical direction is wrong. Compare the $y$ of the two vertices.")), (t(dy, dx), "swap-xy", ("Хэвтээ ба босоо зөөлтийг сольжээ.", "The horizontal and vertical moves are swapped.")), (t(-dx, -dy), "h-sign", ("Эсрэг чиглэлд зөөжээ: эхний оройгоос хоёр дахь руу явна.", "The move is backwards: go from the first vertex to the second."))],
             (f"Орой ${pt(*p)}$ цэгээс ${pt(*q)}$ цэгт очсон. $x$ нь ${abs(dx)}$ нэгжээр {'багасаж' if dx < 0 else 'нэмэгдэж'}, $y$ нь ${abs(dy)}$ нэгжээр {'багассан' if dy < 0 else 'нэмэгдсэн'}.", f"The vertex goes from ${pt(*p)}$ to ${pt(*q)}$. $x$ {'falls' if dx < 0 else 'rises'} by ${abs(dx)}$ and $y$ {'falls' if dy < 0 else 'rises'} by ${abs(dy)}$."),
             ("Хоёр параболын оройг олоод жишээрэй.", "Find both vertices and compare them."), [f"Eq({p[0]} + ({dx}), {q[0]})", f"Eq({p[1]} + ({dy}), {q[1]})"])


@B.kind("reverse", 3, [((2, -3), (4, 5)), ((-1, 4), (2, -5)), ((3, 1), (-1, 9))])
def _(v, p):
    (h, k), (x, y) = v, p
    d = x - h
    a = Q(y - k, d * d)
    return P(f"Параболын орой ${pt(h, k)}$. Парабол ${pt(x, y)}$ цэгийг дайрна. Тэгшитгэл нь $y = a(x-h)^2 + k$ бол $a$-г олоорой.", f"A parabola has vertex ${pt(h, k)}$ and passes through ${pt(x, y)}$. Its equation is $y = a(x-h)^2 + k$. Find $a$.",
             f"${rat(a)}$", [(f"${rat(Q(y-k, d))}$", "forgot-square"), (f"${rat(-a)}$", "a-sign"), (f"${rat(Q(y-k, (x+h)**2))}$", "h-sign"), (f"${rat(1/a)}$", "a-upside")],
             (f"${y} = a({x} {sg(-h)})^2 {sg(k)}$, ${y-k} = {d*d}a$, $a = {rat(a)}$.",) * 2,
             ("$h$, $k$ ба цэгийн координатыг орлуулаарай.", "Substitute $h$, $k$ and the coordinates of the point."), [f"Eq({S(a)}*({x}-({h}))**2 + ({k}), {y})"])


@B.kind("explain", 2, [(1, 3, 5), (-2, -1, 4), (4, 2, -3)])
def _(a, h, k):
    t = co(a, br_(h) + "^2")
    up = a > 0
    return P(f"$y = {vf(a, h, k)}$ функцийн утга яагаад {W(k, 'abl')} {'бага' if up else 'их'} байж чадахгүй вэ?", f"Why can the value of $y = {vf(a, h, k)}$ never be {'less' if up else 'greater'} than ${k}$?",
             (f"${t}$ хэзээ ч {'сөрөг' if up else 'эерэг'} биш", f"${t}$ is never {'negative' if up else 'positive'}"),
             [((f"Учир нь $x$ нь {W(h, 'abl')} {'бага' if up else 'их'} байж болохгүй", f"because $x$ may not be {'less' if up else 'greater'} than ${h}$"), "wrong-reason", ("$x$ дурын утга авч болно.", "$x$ may take any value.")), ((f"Учир нь $y$ тэнхлэгийг ${pt(0, k)}$ цэгт огтолдог", f"because it crosses the $y$-axis at ${pt(0, k)}$"), "k-as-c"), (("Учир нь хаалт тэгтэй тэнцэж чадахгүй", "because the bracket can never be zero"), "wrong-reason", (f"$x = {h}$ үед хаалт тэг болно.", f"The bracket is zero when $x = {h}$."))],
             (f"Квадрат зэрэг тэгээс багагүй тул ${t} {'\\ge' if up else '\\le'} 0$. Үүн дээр ${k}$ нэмбэл $y {'\\ge' if up else '\\le'} {k}$.", f"A square is at least zero, so ${t} {'\\ge' if up else '\\le'} 0$. Adding ${k}$ gives $y {'\\ge' if up else '\\le'} {k}$."),
             ("Квадрат зэргийн утга ямар тэмдэгтэй байж болох вэ?", "What sign can a square have?"), [f"Eq({e(a, h, k, f'({h})')}, {k})", f"{e(a, h, k, f'({h}+1)')} {'>' if up else '<'} {k}"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: нэг шинж, нэг алхам", "Drill: one feature, one step"),
         ("Зөвхөн асуусан шинжийг бичнэ. График зурах шаардлагагүй.", "Write only the feature asked for. No graphs."),
         ("Тэгшитгэлээс тэнхлэг, огтлолцлын цэг, коэффициентын тэмдгийг шууд унших.", "Read the axis, an intercept or the sign of a coefficient straight from an equation."),
         ("$y$ тэнхлэг дээр $x = 0$. Тэгш хэмийн тэнхлэг нь $x = -\\frac{b}{2a}$.", "On the $y$-axis $x = 0$. The axis of symmetry is $x = -\\frac{b}{2a}$."))


@C.kind("stripped-drill", 1, [(2, -3, 5), (-1, 4, -7), (3, 6, 8)])
def _(a, b, c):
    f = f"{c} {'-' if b < 0 else '+'} {co(abs(b), 'x')} {'-' if a < 0 else '+'} {co(abs(a), 'x^2')}"
    return P(f"$y = {f}$ парабол $y$ тэнхлэгийг аль цэгт огтлох вэ?", f"At what point does the parabola $y = {f}$ cross the $y$-axis?",
             f"${pt(0, c)}$", [(f"${pt(c, 0)}$", "swap-xy"), (f"${pt(0, a)}$", "arith", ("Энэ нь $x^2$-ын коэффициент.", "That is the coefficient of $x^2$.")), (f"${pt(0, -c)}$", "k-sign", ("Сул гишүүний тэмдгийг алджээ.", "The sign of the constant was lost.")), (f"${pt(0, b)}$", "arith", ("Энэ нь $x$-ийн коэффициент.", "That is the coefficient of $x$."))],
             (f"$x = 0$ гэж орлуулахад зөвхөн сул гишүүн үлдэнэ: $y = {c}$.", f"Put $x = 0$ and only the constant is left: $y = {c}$."),
             ("$y$ тэнхлэг дээр $x$ хэд вэ?", "What is $x$ on the $y$-axis?"), [f"Eq({s(a, b, c, 0)}, {c})"])


@C.kind("stripped-drill", 1, [(1, -8, 3), (2, 12, -1), (-1, 5, 4)])
def _(a, b, c):
    h = Q(-b, 2 * a)
    ax = lambda v: f"$x = {rat(v)}$"
    return P(f"$y = {qd(a, b, c)}$ параболын тэгш хэмийн тэнхлэгийн тэгшитгэлийг бичээрэй.", f"Write the equation of the axis of symmetry of $y = {qd(a, b, c)}$.",
             ax(h), [(ax(-h), "axis-sign"), (ax(2 * h), "no-half"), (ax(Q(-b, 2)), "forgot-a"), (ax(c), "arith", ("Энэ нь сул гишүүн. Тэнхлэгт $a$ ба $b$ л нөлөөлнө.", "That is the constant. Only $a$ and $b$ decide the axis."))],
             (f"$x = -\\frac{{b}}{{2a}} = -\\frac{{{b}}}{{2 \\cdot {a if a > 0 else f'({a})'}}} = {rat(h)}$.",) * 2, ("$a$ ба $b$-г тэмдэгтэй нь бичээд томьёонд орлуулаарай.", "Write $a$ and $b$ with their signs, then use the formula."), [f"Eq(-Rational({b}, 2*({a})), {S(h)})"])


@C.kind("figure", 2, [(1, 1, -3), (-1, 1, 4), (Q(1, 2), 3, 1)])
def _(a, h, k):
    A_, B_, C_ = std(a, h, k)
    t = lambda i, j: f"$a {i} 0,\\ c {j} 0$"
    i, j = "<>"[bool(A_ > 0)], "<>"[bool(C_ > 0)]
    f = {"<": ">", ">": "<"}
    return P("Зурагт $y = ax^2 + bx + c$ параболыг өгчээ. $a$ ба $c$-г $0$-тэй жишиж, $<$ эсвэл $>$ тэмдгээр бичээрэй.", "The graph shows a parabola $y = ax^2 + bx + c$. Compare $a$ and $c$ with $0$, writing $<$ or $>$ for each.",
             t(i, j), [(t(f[i], j), "a-sign"), (t(i, f[j]), "k-as-c", ("$c$ нь $y$ тэнхлэгтэй огтлолцох цэгийн өндөр. Тэр цэг тэгээс дээш үү, доош уу?", "$c$ is the height of the crossing with the $y$-axis. Is that point above or below zero?")), (t(f[i], f[j]), "a-sign", ("Хоёр тэмдэг хоёулаа эсрэг байна.", "Both signs are the wrong way round."))],
             (f"Парабол {'дээшээ' if A_ > 0 else 'доошоо'} нээгдсэн тул $a {i} 0$. $y$ тэнхлэгийг тэгээс {'дээш' if C_ > 0 else 'доош'} огтолж байгаа тул $c {j} 0$.", f"The parabola opens {'up' if A_ > 0 else 'down'}, so $a {i} 0$. It meets the $y$-axis {'above' if C_ > 0 else 'below'} zero, so $c {j} 0$."),
             ("$x = 0$ үед $y = c$.", "When $x = 0$, $y = c$."), [f"{S(A_)} {i} 0", f"{S(C_)} {j} 0"], fig=fig(a, h, k))


@C.kind("stripped-drill", 2, [(1, 3, -4), (2, -1, -5), (-1, 2, 6)])
def _(a, h, k):
    c = a * h * h + k
    return P(f"$y = {vf(a, h, k)}$ парабол $y$ тэнхлэгийг аль цэгт огтлох вэ?", f"Where does the parabola $y = {vf(a, h, k)}$ cross the $y$-axis?",
             f"${pt(0, c)}$", [(f"${pt(0, k)}$", "k-as-c"), (f"${pt(h, k)}$", "c-as-k", ("Энэ нь орой.", "That is the vertex.")), (f"${pt(0, -a*h*h + k)}$", "arith", ("Квадрат зэргийн тэмдгийг алджээ.", "The sign of the square was lost.")), (f"${pt(c, 0)}$", "swap-xy")],
             (f"$x = 0$: $y = {'' if a == 1 else '-' if a == -1 else a}{(par(-h) if a == 1 or h > 0 else f' \\cdot {-h}')}^2 {sg(k)} = {a*h*h} {sg(k)} = {c}$.",) * 2, ("Хаалтад $x = 0$ гэж орлуулаарай.", "Put $x = 0$ into the bracket."), [f"Eq({e(a, h, k, 0)}, {c})"])


@C.kind("reverse", 2, [(1, 3, 7), (1, -2, -5), (2, 3, 1)])
def _(a, h, c):
    b = -2 * a * h
    return P(f"$y = {co(a, 'x^2')} + bx {sg(c)}$ параболын тэгш хэмийн тэнхлэг $x = {h}$. $b$-г олоорой.", f"The axis of symmetry of $y = {co(a, 'x^2')} + bx {sg(c)}$ is $x = {h}$. Find $b$.",
             f"${b}$", [(f"${-b}$", "axis-sign"), (f"${-a*h}$", "no-half", ("$2$-оор үржүүлэхээ мартжээ.", "The factor $2$ was forgotten.")), (f"${h}$", "arith", ("Энэ нь тэнхлэгийн $x$. Томьёонд орлуулж $b$-г олно.", "That is the $x$ of the axis. Put it into the formula to get $b$.")), (f"${-h}$", "arith", ("$2a$-аар үржүүлэх үлджээ.", "It still has to be multiplied by $2a$."))],
             (f"$-\\frac{{b}}{{2 \\cdot {a}}} = {h}$, эндээс $b = {b}$.", f"$-\\frac{{b}}{{2 \\cdot {a}}} = {h}$, so $b = {b}$."),
             ("Тэнхлэгийн томьёог бичээд $b$-г олоорой.", "Write the axis formula and solve it for $b$."), [f"Eq(-Rational({b}, 2*{a}), {h})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Стандарт хэлбэр", "Standard form"),
         ("Стандарт хэлбэр ба оройн хэлбэрийн хооронд шилжинэ.", "Move between standard form and vertex form."),
         ("$y = ax^2 + bx + c$ хэлбэрээс оройг олох, хоёр хэлбэрийг нэгээс нөгөөд шилжүүлэх.", "Find the vertex from $y = ax^2 + bx + c$ and pass from one form to the other."),
         ("Эхлээд $x = -\\frac{b}{2a}$, дараа нь энэ $x$-ийг орлуулж $y$-ийг олно.", "First $x = -\\frac{b}{2a}$, then substitute it to get $y$."))


@D.kind("direct", 1, [(-6, 5), (4, 1), (-2, 6)])
def _(b, c):
    h = Q(-b, 2)
    k = h * h + b * h + c
    n = h * h - b * h + c
    return P(f"$y = {qd(1, b, c)}$ параболын оройг олоорой.", f"Find the vertex of $y = {qd(1, b, c)}$.",
             f"${pt(h, k)}$", [(f"${pt(-h, n)}$", "axis-sign"), (f"${pt(h, c)}$", "c-as-k"), (f"${pt(-b, c)}$", "no-half"), (f"${pt(k, h)}$", "swap-xy")],
             (f"$x = -\\frac{{{b}}}{{2}} = {h}$. $y = {par(h)}^2 {sg(b)} \\cdot {par(h)} {sg(c)} = {k}$.",) * 2, ("Оройн $x$-ийг олоод тэгшитгэлд орлуулаарай.", "Find the $x$ of the vertex and substitute it."), [f"Eq({s(1, b, c, h)}, {k})", f"Eq({s(1, b, c, h+1)}, {s(1, b, c, h-1)})"])


@D.kind("multi-step", 2, [(2, 8, 3), (-1, 6, -5), (-2, 4, 1)])
def _(a, b, c):
    h = Q(-b, 2 * a)
    k = a * h * h + b * h + c
    t = lambda v, up: (f"${rat(v)}$, хамгийн {'бага' if up else 'их'} утга", f"${rat(v)}$, {'minimum' if up else 'maximum'} value")
    up = a > 0
    return P(f"$y = {qd(a, b, c)}$ функц хамгийн их утгатай юу, хамгийн бага утгатай юу? Тэр утгыг олоорой.", f"Does $y = {qd(a, b, c)}$ have a maximum or a minimum value? Find that value.",
             t(k, up), [(t(k, not up), "a-sign"), (t(h, up), "x-not-value"), (t(c, up), "c-as-k"), (t(-k, up), "k-sign", ("Утгын тэмдгийг алджээ.", "The sign of the value was lost."))],
             (f"$a = {a}$ тул парабол {'дээшээ' if up else 'доошоо'} нээгдэнэ. Орой: $x = {h}$, $y = {k}$.", f"$a = {a}$, so the parabola opens {'up' if up else 'down'}. Vertex: $x = {h}$, $y = {k}$."),
             ("$a$-ийн тэмдэг хамгийн их үү, бага уу гэдгийг хэлнэ.", "The sign of $a$ tells you whether it is a maximum or a minimum."), [f"Eq({s(a, b, c, h)}, {k})", f"{s(a, b, c, h+1)} {'>' if up else '<'} {k}"])


@D.kind("direct", 2, [(2, 3, -4), (-1, -2, 7), (3, 1, 2)])
def _(a, h, k):
    A_, b, c = std(a, h, k)
    return P(f"$y = {vf(a, h, k)}$ тэгшитгэлийг $y = ax^2 + bx + c$ хэлбэрт бичээрэй.", f"Write $y = {vf(a, h, k)}$ in the form $y = ax^2 + bx + c$.",
             f"$y = {qd(a, b, c)}$", [(f"$y = {qd(a, 0, c)}$", "middle-term"), (f"$y = {qd(a, b, h*h + k)}$", "forgot-a", ("$a$-аар бүх гишүүнийг үржүүлээгүй байна.", "Not every term was multiplied by $a$.")), (f"$y = {qd(a, -b, c)}$", "h-sign", ("Дундах гишүүний тэмдгийг алджээ.", "The sign of the middle term was lost.")), (f"$y = {qd(a, b/2, c)}$", "no-half", ("Дундах гишүүнд $2$ үржигдэхүүнийг орхижээ.", "The factor $2$ is missing in the middle term."))],
             (f"${br_(h)}^2 = {qd(1, -2*h, h*h)}$. {('Үүнийг %s үржүүлж, $%s$ нэмнэ' % (W(a, 'ins'), k))}: $y = {qd(a, b, c)}$.", f"${br_(h)}^2 = {qd(1, -2*h, h*h)}$. Multiply by ${a}$ and add ${k}$: $y = {qd(a, b, c)}$."),
             ("Эхлээд квадратыг задалж, дараа нь $a$-аар үржүүлээрэй.", "Expand the square first, then multiply by $a$."), [same(e(a, h, k), s(a, b, c))])


@D.kind("reverse", 3, [(6, 4), (-8, 10), (2, 7)])
def _(b, c):
    h = Q(-b, 2)
    k = c - h * h
    return P(f"$y = {qd(1, b, c)}$ тэгшитгэлийг оройн хэлбэрт бичээрэй.", f"Write $y = {qd(1, b, c)}$ in vertex form.",
             f"$y = {vf(1, h, k)}$", [(f"$y = {vf(1, -h, k)}$", "h-sign"), (f"$y = {vf(1, h, c)}$", "c-as-k"), (f"$y = {vf(1, h, c + h*h)}$", "k-sign", ("Нэмсэн квадратаа хасах ёстой.", "The square that was added has to be subtracted.")), (f"$y = {vf(1, 2*h, k)}$", "no-half")],
             (f"Орой: $x = {h}$, $y = {k}$. Иймд $y = {vf(1, h, k)}$.", f"Vertex: $x = {h}$, $y = {k}$. So $y = {vf(1, h, k)}$."),
             ("Оройг олоод $y = a(x-h)^2 + k$ хэлбэрт орлуулаарай.", "Find the vertex and put it into $y = a(x-h)^2 + k$."), [same(e(1, h, k), s(1, b, c))])


@D.kind("find-the-mistake", 3, [(4, 1), (6, -2), (2, 5)])
def _(b, c):
    h = b // 2
    k, w = -h * h + b * h + c, h * h + b * h + c
    return P(f"Номин $y = {qd(-1, b, c)}$ параболын оройг олохдоо $x = {h}$, $y = {h*h} + {b*h} {sg(c)} = {w}$ гэж бичжээ. Зөв оройг олоорой.", f"To find the vertex of $y = {qd(-1, b, c)}$ Nomin wrote $x = {h}$, $y = {h*h} + {b*h} {sg(c)} = {w}$. Find the correct vertex.",
             f"${pt(h, k)}$", [(f"${pt(-h, -h*h - b*h + c)}$", "axis-sign", ("Номингийн олсон $x$ зөв. Алдаа $y$-ийн тооцоонд байна.", "Her $x$ is right. The mistake is in $y$.")), (f"${pt(h, c)}$", "c-as-k"), (f"${pt(h, -w)}$", "arith", ("Зөвхөн $x^2$ гишүүний тэмдэг буруу байсан.", "Only the sign of the $x^2$ term was wrong.")), (f"${pt(k, h)}$", "swap-xy")],
             (f"$-x^2$ гишүүний хасах тэмдгийг орхижээ. $y = -{h}^2 + {b*h} {sg(c)} = {k}$.", f"The minus sign of $-x^2$ was lost. $y = -{h}^2 + {b*h} {sg(c)} = {k}$."),
             ("$x = " + str(h) + "$ утгыг гишүүн бүрд дахин орлуулаарай.", "Substitute $x = " + str(h) + "$ into every term again."), [f"Eq({s(-1, b, c, h)}, {k})", f"Ne({w}, {k})"])


@D.kind("reverse", 3, [(3, -2), (-2, 1), (1, -5)])
def _(h, k):
    _a, b, c = std(1, h, k)
    t = lambda p, q: f"$b = {rat(p)},\\ c = {rat(q)}$"
    return P(f"$y = x^2 + bx + c$ параболын орой ${pt(h, k)}$. $b$ ба $c$-г олоорой.", f"The vertex of $y = x^2 + bx + c$ is ${pt(h, k)}$. Find $b$ and $c$.",
             t(b, c), [(t(-b, c), "h-sign"), (t(b, k), "k-as-c", ("$c$ нь оройн $y$ биш, $x = 0$ үеийн утга.", "$c$ is not the $y$ of the vertex but the value when $x = 0$.")), (t(b / 2, c), "no-half", ("Квадратыг задлахад дундах гишүүн хоёр дахин авагдана.", "Expanding the square doubles the middle term.")), (t(h, k), "arith", ("Энэ нь оройн координат. Оройн хэлбэрийг бичээд задална.", "Those are the coordinates of the vertex. Write the vertex form and expand."))],
             (f"$y = {vf(1, h, k)} = {qd(1, b, c)}$.",) * 2, ("Оройн хэлбэрээр бичээд хаалтыг задлаарай.", "Write the vertex form and expand it."), [same(e(1, h, k), s(1, b, c))])


@D.kind("figure", 3, [(1, 1, -4), (-1, 2, 3), (2, -1, -3)])
def _(a, h, k):
    _a, b, c = std(a, h, k)
    return P("Зурагт өгсөн параболын тэгшитгэлийг стандарт хэлбэрээр бичээрэй. Орой ба $y$ тэнхлэгтэй огтлолцох цэгийг тэмдэглэв.", "Write the equation of the parabola in standard form. The vertex and the point on the $y$-axis are marked.",
             f"$y = {qd(a, b, c)}$", [(f"$y = {qd(a, -b, c)}$", "h-sign", ("Тэнхлэг $y$ тэнхлэгийн нөгөө талд гарч байна.", "This puts the axis on the other side of the $y$-axis.")), (f"$y = {qd(a, b, k)}$", "k-as-c", ("$c$ нь оройн өндөр биш, $y$ тэнхлэгтэй огтлолцох өндөр.", "$c$ is the height on the $y$-axis, not the height of the vertex.")), (f"$y = {qd(-a, b, c)}$", "a-sign"), (f"$y = {qd(a, 0, c)}$", "middle-term")],
             (f"Орой ${pt(h, k)}$, $c = {c}$. $a$-г олбол ${c} = a \\cdot {h*h} {sg(k)}$, $a = {a}$. $y = {vf(a, h, k)} = {qd(a, b, c)}$.", f"Vertex ${pt(h, k)}$ and $c = {c}$. For $a$: ${c} = a \\cdot {h*h} {sg(k)}$, $a = {a}$. $y = {vf(a, h, k)} = {qd(a, b, c)}$."),
             ("Оройн хэлбэрээр эхлээд бичвэл хялбар.", "It is easier to write the vertex form first."), [same(e(a, h, k), s(a, b, c))], fig=fig(a, h, k, points=[(h, k), (0, c)]))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("x тэнхлэгтэй огтлолцох цэг", "Crossing the x-axis"),
         ("Огтлолцлын цэгийг олох, тоолох, графикаас унших.", "Find the crossing points, count them and read them from a graph."),
         ("Параболын $x$ тэнхлэгтэй огтлолцох цэгийг тэгшитгэл, график, дискриминантаар олж тоолох.", "Find and count where a parabola meets the $x$-axis from the equation, the graph and the discriminant."),
         ("$x$ тэнхлэг дээр $y = 0$. Тэнхлэг хоёр огтлолцлын яг дунд байна. $D = b^2 - 4ac$ тэдгээрийн тоог заана.", "On the $x$-axis $y = 0$. The axis is midway between the two crossings. $D = b^2 - 4ac$ gives their number."))


@E.kind("direct", 1, [(1, 4, -2), (-3, -1, 6), (2, 0, -5)])
def _(a, p, q):
    return P(f"$y = {ff(a, p, q)}$ парабол $x$-ийн ямар утгуудад $x$ тэнхлэгийг огтлох вэ? Бүгдийг нь бичээрэй.", f"For what values of $x$ does the parabola $y = {ff(a, p, q)}$ meet the $x$-axis? Write all of them.",
             two(p, q), [(two(-p, -q), "roots-sign"), (f"$x = {rat(Q(p+q, 2))}$", "no-half", ("Энэ нь тэгш хэмийн тэнхлэг.", "That is the axis of symmetry.")), (f"$x = {q}$", "one-root", ("Бүх утга биш: өөр нэг үржигдэхүүн ч тэг болж чадна.", "Not all of them: another factor can be zero too.")), (f"$x = {p}$", "one-root", ("Бүх утга биш: өөр нэг үржигдэхүүн ч тэг болж чадна.", "Not all of them: another factor can be zero too."))],
             (f"Үржвэр тэг болохын тулд үржигдэхүүнүүдийн аль нэг нь тэг байна: $x = {min(p, q)}$ эсвэл $x = {max(p, q)}$.", f"The product is zero when one of the factors is zero: $x = {min(p, q)}$ or $x = {max(p, q)}$."),
             ("$x$-ийн ямар утганд үржигдэхүүн бүр тэг болох вэ?", "When is each factor zero?"), [f"Eq({a}*({p}-({p}))*({p}-({q})), 0)", f"Eq({a}*({q}-({p}))*({q}-({q})), 0)"])


@E.kind("direct", 2, [(1, 2, 5), (1, -10, 25), (2, 3, -1)])
def _(a, b, c):
    D_ = b * b - 4 * a * c
    n = 0 if D_ < 0 else 1 if D_ == 0 else 2
    g = ("$D = b^2 - 4ac$ утгын тэмдгийг шалгаарай.", "Check the sign of $D = b^2 - 4ac$.")
    return P(f"$y = {qd(a, b, c)}$ парабол $x$ тэнхлэгтэй хэдэн ерөнхий цэгтэй вэ? Тэгшитгэлийг бодохгүйгээр хариулаарай.", f"How many points does the parabola $y = {qd(a, b, c)}$ share with the $x$-axis? Answer without solving an equation.",
             f"${n}$", [(f"${i}$", "count", g) for i in (0, 1, 2) if i != n] + [("$3$", "count", ("Парабол $x$ тэнхлэгтэй хоёроос олон ерөнхий цэгтэй байж чадахгүй.", "A parabola cannot share more than two points with the $x$-axis."))],
             (f"$D = {par(b)}^2 - 4 \\cdot {a} \\cdot ({c}) = {D_}$. " + ("Сөрөг тул ерөнхий цэггүй." if n == 0 else "Тэгтэй тэнцүү тул орой нь $x$ тэнхлэг дээр оршино." if n == 1 else "Эерэг тул хоёр цэгт огтолно."), f"$D = {par(b)}^2 - 4 \\cdot {a} \\cdot ({c}) = {D_}$. " + ("It is negative, so there are none." if n == 0 else "It is zero, so the vertex is on the $x$-axis." if n == 1 else "It is positive, so there are two.")),
             ("Дискриминант $D = b^2 - 4ac$ огтлолцлыг тоолно.", "The discriminant $D = b^2 - 4ac$ counts the crossings."), [f"Eq(({b})**2 - 4*{a}*({c}), {D_})", f"{D_} {'<' if n == 0 else '>='} 0"])


@E.kind("figure", 3, [(1, -1, 3), (-1, -3, 1), (Q(1, 2), -2, 4)])
def _(a, p, q):
    a = Q(a)
    h, c = Q(p + q, 2), a * p * q
    k = a * (h - p) * (h - q)
    return P("Параболын тэгшитгэлийг $y = a(x-p)(x-q)$ хэлбэрээр бичээрэй. $a$, $p$, $q$-г зургаас олно.", "Write the equation of the parabola in the form $y = a(x-p)(x-q)$. Find $a$, $p$ and $q$ from the graph.",
             f"$y = {ff(a, p, q)}$", [(f"$y = {ff(a, -p, -q)}$", "roots-sign"), (f"$y = {ff(-a, p, q)}$", "a-sign"), (f"$y = {ff(2*a, p, q)}$", "forgot-a", ("$a$ буруу байна. $y$ тэнхлэг дээрх цэгийг орлуулж шалгаарай.", "$a$ is wrong. Check it with the point on the $y$-axis.")), (f"$y = {vf(a, h, k)}$", "c-as-k", ("Энэ нь оройн хэлбэр. Асуусан хэлбэр өөр.", "This is the vertex form. A different form was asked for."))],
             (f"$x$ тэнхлэгийг ${p}$ ба ${q}$ дээр огтолно. $x = 0$ үед $y = {rat(c)}$: ${rat(c)} = a \\cdot ({p*q})$, $a = {rat(a)}$.", f"It meets the $x$-axis at ${p}$ and ${q}$. When $x = 0$, $y = {rat(c)}$: ${rat(c)} = a \\cdot ({p*q})$, so $a = {rat(a)}$."),
             ("$a$-г $y$ тэнхлэг дээрх цэгээс олоорой.", "Use the point on the $y$-axis to find $a$."), [f"Eq({S(a)}*(0-({p}))*(0-({q})), {S(c)})"], fig=fig(a, h, k, points=[(p, 0), (q, 0), (0, c)]))


@E.kind("reverse", 2, [(-1, 3), (8, 2), (-6, -1)])
def _(r, m):
    o = 2 * m - r
    return P(f"Параболын тэгш хэмийн тэнхлэг $x = {m}$. Парабол $x$ тэнхлэгийг $x = {r}$ дээр огтолдог бол нөгөө огтлолцлын $x$-ийг олоорой.", f"The axis of symmetry of a parabola is $x = {m}$, and one crossing with the $x$-axis is at $x = {r}$. Find the $x$ of the other crossing.",
             f"$x = {o}$", [(f"$x = {-r}$", "roots-sign", ("Энэ парабол $y$ тэнхлэгийн хувьд биш, өгсөн тэнхлэгийн хувьд тэгш хэмтэй.", "It is symmetric about the given axis, not about the $y$-axis.")), (f"$x = {abs(m-r)}$", "distance", ("Энэ нь тэнхлэг хүртэлх зай.", "That is the distance to the axis.")), (f"$x = {rat(Q(m+r, 2))}$", "no-half", ("Тэнхлэг өөрөө дунд цэг. Дахин дундажлахгүй.", "The axis is itself the midpoint. Do not average again.")), (f"$x = {2*r-m}$", "arith", ("Тэнхлэгийн нөгөө тал руу явах ёстой.", "The step has to go to the other side of the axis."))],
             (f"$x = {r}$ цэгээс тэнхлэг хүртэл ${abs(m-r)}$ нэгж. Нөгөө талд мөн ийм зайд $x = {o}$.", f"From $x = {r}$ to the axis is ${abs(m-r)}$ units. The same distance on the other side is $x = {o}$."),
             ("Тэнхлэг хоёр огтлолцлын яг дунд байна.", "The axis is exactly midway between the crossings."), [f"Eq(Rational({r} + ({o}), 2), {m})"])


@E.kind("reverse", 3, [(1, -6), (1, 10), (2, -8)])
def _(a, b):
    c = Q(b * b, 4 * a)
    h = Q(-b, 2 * a)
    return P(f"$y = {qd(a, b, 0)} + c$ параболын орой $x$ тэнхлэг дээр оршино. $c$-г олоорой.", f"The vertex of $y = {qd(a, b, 0)} + c$ lies on the $x$-axis. Find $c$.",
             f"${c}$", [(f"${-c}$", "k-sign", ("Тэмдгийг алджээ. Оройг орлуулж шалгаарай.", "The sign is lost. Check by substituting the vertex.")), (f"${h}$", "x-not-value", ("Энэ нь оройн $x$.", "That is the $x$ of the vertex.")), (f"${b*b}$", "no-half", ("$b^2 = 4ac$ нөхцөлөөс $4a$-д хуваах үлджээ.", "In $b^2 = 4ac$ it still has to be divided by $4a$.")), ("$0$", "arith", ("$c = 0$ бол парабол координатын эхийг дайрна, орой нь тэнд биш.", "With $c = 0$ the graph passes through the origin, but its vertex is elsewhere."))],
             (f"Нэг ерөнхий цэгтэй тул $D = 0$: ${par(b)}^2 - 4 \\cdot {a} \\cdot c = 0$, $c = {c}$.", f"There is one common point, so $D = 0$: ${par(b)}^2 - 4 \\cdot {a} \\cdot c = 0$, $c = {c}$."),
             ("Орой $x$ тэнхлэг дээр байвал $D$ хэд вэ?", "What is $D$ when the vertex is on the $x$-axis?"), [f"Eq({s(a, b, c, h)}, 0)"])


@E.kind("reverse", 4, [(-4, 0), (6, 2), (10, 0)])
def _(b, n):
    m = b * b // 4
    r, f = (">", "<") if n == 0 else ("<", ">")
    return P(f"$y = {qd(1, b, 0)} + k$ парабол $x$ тэнхлэг{'тэй огтлолцохгүй' if n == 0 else 'ийг хоёр цэгт огтолно'}. $k$-гийн боломжит бүх утгыг тэнцэтгэл бишээр бичээрэй.", f"The parabola $y = {qd(1, b, 0)} + k$ {'does not meet the $x$-axis' if n == 0 else 'crosses the $x$-axis at two points'}. Write all possible values of $k$ as an inequality.",
             f"$k {r} {m}$", [(f"$k {f} {m}$", "wrong-direction"), (f"$k \\{'g' if n == 0 else 'l'}e {m}$", "count", (f"$k = {m}$ үед парабол $x$ тэнхлэгтэй яг нэг ерөнхий цэгтэй.", f"When $k = {m}$ it shares exactly one point with the $x$-axis.")), (f"$k {r} {b*b}$", "no-half", ("$4$-т хуваахаа мартжээ.", "The division by $4$ was forgotten.")), (f"$k {r} {-m}$", "k-sign")],
             (f"$D = {par(b)}^2 - 4k {'<' if n == 0 else '>'} 0$, эндээс $k {r} {m}$.", f"$D = {par(b)}^2 - 4k {'<' if n == 0 else '>'} 0$, so $k {r} {m}$."),
             ("$D$-гийн тэмдэг ямар байх ёстой вэ?", "What sign must $D$ have?"), [f"({b})**2 - 4*({m}{'+' if n == 0 else '-'}1) {'<' if n == 0 else '>'} 0", f"Eq(({b})**2 - 4*{m}, 0)"])


@E.kind("figure", 2, [(1, -1, -2, 2), (-1, 1, 5, 1), (Q(1, 2), -1, -4, 4)])
def _(a, h, k, m):
    a = Q(a)
    d = int(((m - k) / a) ** Q(1, 2))
    p, q = h - d, h + d
    fm = a * (m - h) ** 2 + k
    return P(f"Зурагт $y = f(x)$ функцийн график өгчээ. $f(x) = {m}$ байх бүх $x$-ийг олоорой.", f"The graph of $y = f(x)$ is shown. Find every $x$ for which $f(x) = {m}$.",
             two(p, q), [(f"$x = {q}$", "one-root"), (f"$x = {p}$", "one-root"), (two(-p, -q), "roots-sign", ("Тэмдгийг эсрэгээр уншжээ.", "The signs were read the wrong way round.")), (f"$x = {rat(fm)}$", "swap-xy", (f"Энэ нь $f({m})$. Харин $y$ нь өгөгдсөн, $x$-ийг олно.", f"That is $f({m})$. Here $y$ is given and $x$ is wanted."))],
             (f"$y = {m}$ өндөрт татсан хэвтээ шулуун графиктай $x = {p}$ ба $x = {q}$ дээр огтлолцоно.", f"A horizontal line at height $y = {m}$ meets the graph at $x = {p}$ and $x = {q}$."),
             (f"$y$ тэнхлэг дээр {W(m, 'acc')} олоод хэвтээ чиглэлд хоёр тийш явна.", f"Find ${m}$ on the $y$-axis and move across both ways."), [f"Eq({e(a, h, k, f'({p})')}, {m})", f"Eq({e(a, h, k, f'({q})')}, {m})"], fig=fig(a, h, k))


# ---------------------------------------------------------------- F
G = 5  # half of 10 m/s^2
F_ = Part("F", 2, ("Хамгийн их ба хамгийн бага утга", "Maximum and minimum problems"),
          ("Хэмжигдэхүүнийг квадрат функцээр илэрхийлээд оройг олно.", "Write the quantity as a quadratic function, then find its vertex."),
          ("Бодит бодлогыг квадрат функцээр загварчилж, хамгийн их эсвэл бага утгыг олох.", "Model a situation with a quadratic function and find its greatest or least value."),
          ("Хувьсагчаа тодорхойлж, функцээ бичээд, оройг нь олно. Асуусан нь $x$ үү, $y$ үү гэдгийг шалгана.", "Name the variable, write the function, find the vertex. Check whether $x$ or $y$ is asked for."))


@F_.kind("modelling", 1, [(20,), (30,), (40,)])
def _(b):
    t = Q(b, 10)
    H = b * t - 5 * t * t
    return P(f"Бөмбөгийг дээш шидэв. $t$ секундийн дараа өндөр нь $h = {b}t - 5t^2$ метр. Бөмбөг хамгийн ихдээ хэдэн метр өндөрт хүрэх вэ?", f"A ball is thrown up. After $t$ seconds its height is $h = {b}t - 5t^2$ metres. What is the greatest height it reaches?",
             u(H, "м", "m"), [(u(t, "м", "m"), "x-not-value", ("Энэ нь хамгийн өндөрт хүрэх хугацаа.", "That is the time at which it is highest.")), (u(b * t, "м", "m"), "arith", ("$5t^2$ гишүүнийг хасаагүй байна.", "The term $5t^2$ was not subtracted.")), (u(2 * t, "м", "m"), "x-not-value", ("Энэ нь газарт унах хугацаа.", "That is the time when it lands.")), (u(b, "м", "m"), "arith", ("Энэ нь эхний хурд.", "That is the starting speed."))],
             (f"Орой: $t = -\\frac{{{b}}}{{2 \\cdot (-5)}} = {t}$ с. $h = {b} \\cdot {t} - 5 \\cdot {t}^2 = {H}$ м.", f"Vertex: $t = -\\frac{{{b}}}{{2 \\cdot (-5)}} = {t}$ s. $h = {b} \\cdot {t} - 5 \\cdot {t}^2 = {H}$ m."),
             ("Оройн $t$-г олоод $h$-г бодоорой.", "Find the $t$ of the vertex, then $h$."), [f"Eq({b}*{t} - 5*{t}**2, {H})", f"Eq(Rational({b}, 10), {t})"])


@F_.kind("modelling", 2, [(15, 20, 4), (10, 15, 3), (20, 25, 5)])
def _(b, c, r):
    f = f"-5t^2 + {b}t + {c}"
    return P(f"${c}$ метр өндөр дээврээс чулууг дээш шидэв. $t$ секундийн дараах өндөр нь $h = {f}$ метр. Чулуу хэдэн секундийн дараа газарт унах вэ?", f"A stone is thrown up from a roof ${c}$ metres high. Its height after $t$ seconds is $h = {f}$ metres. After how many seconds does it hit the ground?",
             u(r, "с", "s"), [(u(1, "с", "s"), "roots-sign", ("Хаалтыг тэгтэй тэнцүүлэхэд тэмдгийг алджээ.", "A sign was lost when the bracket was set equal to zero.")), (u(Q(b, 10), "с", "s"), "x-not-value", ("Энэ нь хамгийн өндөрт хүрэх хугацаа.", "That is when it is highest.")), (u(Q(b, 5), "с", "s"), "c-as-k", ("Энэ үед чулуу дээврийн өндөрт буцаж ирнэ.", "At that moment it is back at the height of the roof.")), (u(c, "с", "s"), "arith", ("Энэ нь эхний өндөр.", "That is the starting height."))],
             (f"$h = 0$: $-5(t - {r})(t + 1) = 0$, $t = {r}$ эсвэл $t = -1$. Хугацаа сөрөг байж болохгүй тул ${r}$ с.", f"$h = 0$: $-5(t - {r})(t + 1) = 0$, $t = {r}$ or $t = -1$. Time cannot be negative, so ${r}$ s."),
             ("Газарт унах үед $h$ хэд вэ?", "What is $h$ when it hits the ground?"), [f"Eq(-5*{r}**2 + {b}*{r} + {c}, 0)", f"Eq(-5*(-1)**2 + {b}*(-1) + {c}, 0)"])


def hplot(b, T, top, step, **kw):
    f = lambda t: b * t - 5 * t * t
    return tuple(plane(x=(0, T), y=(0, top), data=True, yStep=step, xLabel=("Хугацаа, с", "Time, s")[i], yLabel=("Өндөр, м", "Height, m")[i], paths=curve(f, (0, b / 5), (0, top)), **kw) for i in (0, 1))


@F_.kind("figure", 2, [(20, 15, 1, 3, 25), (30, 25, 1, 5, 50), (25, 20, 1, 4, 35)])
def _(b, m, p, q, top):
    return P(f"Зурагт шидсэн бөмбөгийн өндөр хугацаанаас хэрхэн хамаарахыг харуулав. Бөмбөг ${m}$ метрээс дээш өндөрт хэдэн секунд байсан бэ?", f"The graph shows the height of a thrown ball over time. For how many seconds was the ball higher than ${m}$ metres?",
             u(q - p, "с", "s"), [(u(q, "с", "s"), "distance", ("Энэ нь бууж явахдаа энэ өндөрт хүрсэн агшин. Эхний агшныг хасна.", "That is the moment it comes back to this height. Subtract the first moment.")), (u(b // 5, "с", "s"), "arith", ("Энэ нь бүх нислэгийн хугацаа.", "That is the whole flight.")), (u(p, "с", "s"), "distance", ("Энэ нь дээшлэхдээ энэ өндөрт хүрсэн агшин.", "That is the moment it first reaches this height.")), (u(Q(q - p, 2), "с", "s"), "half-only"), (u(p + q + 1, "с", "s"), "arith")],
             (f"Бөмбөг ${m}$ м өндөрт $t = {p}$ ба $t = {q}$ үед байсан. ${q} - {p} = {q-p}$.", f"It is at ${m}$ m when $t = {p}$ and when $t = {q}$. ${q} - {p} = {q-p}$."),
             ("Өндөр энэ утгатай байх хоёр агшныг олоорой.", "Find the two moments when the height has this value."), [f"Eq({b}*{p} - 5*{p}**2, {m})", f"Eq({b}*{q} - 5*{q}**2, {m})"], fig=hplot(b, b // 5 + 1, top, 5))


@F_.kind("modelling", 3, [(40,), (60,), (24,)])
def _(L):
    w = L // 4
    ar = w * (L - 2 * w)
    return P(f"Айл байшингийнхаа хананд тулгаж тэгш өнцөгт хэлбэртэй талбай хашина. Ханын талд хашаа хэрэггүй. ${L}$ метр хашаагаар хамгийн ихдээ хэдэн квадрат метр талбай хашиж болох вэ?", f"A family fences a rectangular yard against the wall of their house. The wall side needs no fence. What is the greatest area, in square metres, that ${L}$ metres of fence can enclose?",
             (f"${ar}$ м²", f"${ar}$ m²"), [((f"${w*w}$ м²", f"${w*w}$ m²"), "arith", ("Дөрвөн талыг бүгдийг хашсан байна. Нэг тал нь хана.", "All four sides were fenced. One side is the wall.")), ((f"${2*ar}$ м²", f"${2*ar}$ m²"), "forgot-a", ("Хоёр хажуу тал нийтдээ $2w$ болохыг тооцоогүй байна.", "The two side fences take $2w$ together.")), ((f"${w}$ м²", f"${w}$ m²"), "x-not-value", ("Энэ нь хажуу талын урт. Талбайг асуусан.", "That is the length of a side. The area was asked for."))],
             (f"Хажуу тал $w$ бол талбай $S = w({L} - 2w)$. Орой нь $w = {w}$ үед, $S = {w} \\cdot {L-2*w} = {ar}$.", f"If a side is $w$, the area is $S = w({L} - 2w)$. The vertex is at $w = {w}$, and $S = {w} \\cdot {L-2*w} = {ar}$."),
             ("Ханатай перпендикуляр талыг $w$ гэж аваарай.", "Call the side perpendicular to the wall $w$."), [f"Eq({w}*({L} - 2*{w}), {ar})", f"({w}+1)*({L} - 2*({w}+1)) < {ar}", f"({w}-1)*({L} - 2*({w}-1)) < {ar}"])


@F_.kind("reverse", 3, [(8,), (10,), (12,)])
def _(d):
    m = d * d // 4
    return P(f"Хоёр тооны ялгавар ${d}$. Эдгээр тооны үржвэр хамгийн багадаа хэд байж болох вэ?", f"Two numbers differ by ${d}$. What is the least possible value of their product?",
             f"${-m}$", [(f"${m}$", "k-sign", ("Нэг тоо нь сөрөг, нөгөө нь эерэг байж болно.", "One of the numbers can be negative and the other positive.")), ("$0$", "arith", ("Тэгээс бага үржвэр гарч болно.", "The product can be less than zero.")), (f"${-(d-1)}$", "arith", ("Үүнээс бага үржвэр гаргах хос бий.", "Another pair gives a smaller product.")), (f"${-d//2}$", "x-not-value", ("Энэ нь тоонуудын нэг.", "That is one of the numbers."))],
             (f"Тоонууд $x$ ба $x + {d}$. Үржвэр $x^2 + {d}x$, орой нь $x = {-d//2}$: ${-d//2} \\cdot {d//2} = {-m}$.", f"The numbers are $x$ and $x + {d}$. The product is $x^2 + {d}x$ with vertex at $x = {-d//2}$: ${-d//2} \\cdot {d//2} = {-m}$."),
             ("Бага тоог $x$ гэж аваад үржвэрийг бичээрэй.", "Call the smaller number $x$ and write the product."), [f"Eq({-d//2}*{d//2}, {-m})", f"Eq({d//2} - ({-d//2}), {d})", f"{-d//2 + 1}*{d//2 + 1} > {-m}"])


@F_.kind("modelling", 4, [(5000, 100, 500, 5), (4000, 120, 500, 10), (6000, 80, 1000, 5)])
def _(p, n, st, l):
    k = (Q(n, l) - Q(p, st)) / 2
    best = p + st * k
    T = lambda v: (f"${int(v)}$ төгрөг" if v < 10000 else f"${int(v)//1000}\\,{int(v)%1000:03d}$ төгрөг", f"${int(v)}$ tugriks" if v < 10000 else f"${int(v)//1000}\\,{int(v)%1000:03d}$ tugriks")
    top = p + st * Q(n, l)
    R = lambda i: (p + st * i) * (n - l * i)
    return P(f"Сургуулийн концертын тасалбар ${p}$ төгрөг байхад ${n}$ хүн ирдэг. Үнийг ${st}$ төгрөгөөр нэмэх бүрд ирэх хүн {W(l, 'ins')} цөөрнө. Орлого хамгийн их байхын тулд тасалбарын үнэ хэд байх ёстой вэ?", f"When a school concert ticket costs ${p}$ tugriks, ${n}$ people come. Each rise of ${st}$ tugriks loses ${l}$ people. What ticket price brings in the most money?",
             T(best), [(T(top), "roots-sign", ("Энэ үнээр хэн ч ирэхгүй, орлого тэг.", "At this price nobody comes and the income is zero.")), (T(st * k), "x-not-value", ("Энэ нь зөвхөн нэмсэн дүн. Эхний үнэ дээр нэмнэ.", "That is only the increase. Add it to the first price.")), (T(p), "arith", ("Үнийг нэмэхэд орлого эхэндээ өснө.", "Raising the price increases the income at first.")), (T(best + st), "arith", ("Оройгоос нэг алхам хэтэрсэн байна.", "That is one step past the vertex."))],
             (f"$n$ удаа нэмбэл орлого $({p} + {st}n)({n} - {l}n)$. Тэг болох утгууд $n = {-Q(p, st)}$ ба $n = {Q(n, l)}$, дундаж нь ${k}$. Үнэ ${p} + {st} \\cdot {k} = {big(best)}$ төгрөг.", f"After $n$ rises the income is $({p} + {st}n)({n} - {l}n)$. It is zero at $n = {-Q(p, st)}$ and $n = {Q(n, l)}$, midway is ${k}$. The price is ${p} + {st} \\cdot {k} = {big(best)}$ tugriks."),
             ("Үнийг $n$ удаа нэмсэн гэж үзээд орлогыг бичээрэй.", "Suppose the price is raised $n$ times and write the income."), [f"{R(k)} > {R(k+1)}", f"{R(k)} > {R(k-1)}", f"Eq(({p}+{st}*{k})*({n}-{l}*{k}), {R(k)})"])


def arch(w, h):
    n = 24
    pts = {f"p{i}": (Q(w * i, n) - Q(w, 2), h - Q(4 * h, w * w) * (Q(w * i, n) - Q(w, 2)) ** 2) for i in range(n + 1)}
    pts.update(o=(0, 0), t=(0, h))
    sc = 6 / float(max(w, h))
    return geo_fig({k: (float(x) * sc, float(y) * sc) for k, (x, y) in pts.items()}, [*(seg(f"p{i}", f"p{i+1}") for i in range(n)), seg("p0", "p24", str(w)), seg("o", "t", str(h), color="accent")])


@F_.kind("figure", 4, [(8, 4, 3), (12, 9, 5), (6, 9, 8)])
def _(w, h, m):
    a = Q(4 * h, w * w)
    x = int(((h - m) / a) ** Q(1, 2))
    return P(f"Хаалганы нуман хэсэг парабол хэлбэртэй. Доод талдаа ${w}$ м өргөн, хамгийн өндөр хэсэгтээ ${h}$ м өндөр. Газраас ${m}$ м өндөрт нумын өргөн хэдэн метр вэ?", f"The arch of a gate is a parabola, ${w}$ m wide at the ground and ${h}$ m high in the middle. How many metres wide is the arch ${m}$ m above the ground?",
             u(2 * x, "м", "m"), [(u(x, "м", "m"), "half-only"), (u(rat(Q(w * (h - m), h)), "м", "m"), "forgot-square", ("Өргөн өндөртэй пропорционал буурдаггүй. Нум муруй шугамтай.", "The width does not fall in proportion to the height. The sides are curved.")), (u(w - 2, "м", "m"), "arith", ("Тэгшитгэл бичиж шалгаарай.", "Write the equation and check.")), (u(w, "м", "m"), "c-as-k", ("Энэ нь газар дээрх өргөн.", "That is the width at the ground.")), (u(h - m, "м", "m"), "distance", ("Энэ нь орой хүртэлх өндөр.", "That is the height left to the top."))],
             (f"Координатын эхийг суурийн дунд авбал $y = {h} - {co(a, 'x^2')}$. $y = {m}$ үед $x^2 = {x*x}$, $x = \\pm {x}$, өргөн нь ${2*x}$ м.", f"Put the origin at the middle of the base: $y = {h} - {co(a, 'x^2')}$. When $y = {m}$, $x^2 = {x*x}$, $x = \\pm {x}$, so the width is ${2*x}$ m."),
             ("Координатын эхийг суурийн дунд байрлуулаад тэгшитгэл бичээрэй.", "Place the origin at the middle of the base and write an equation."), [f"Eq({h} - {S(a)}*{S(Q(w, 2))}**2, 0)", f"Eq({h} - {S(a)}*{x}**2, {m})"], fig=arch(w, h))


# ---------------------------------------------------------------- G
G_ = Part("G", 2, ("График уншиж, байгуулах", "Reading and building graphs"),
          ("Тэгш хэмийг ашиглаж цөөн цэгээс бүх параболыг сэргээнэ.", "Use symmetry to rebuild the whole parabola from a few points."),
          ("Параболын график ба хүснэгтээс мэдээлэл унших, цөөн шинжээс тэгшитгэлийг бичих.", "Read a parabola's graph and table, and write the equation from a few features."),
          ("Чиглэл, тэнхлэг, орой, огтлолцлын цэгийг ол. Цэг бүр тэнхлэгийн нөгөө талд хостой.", "Find the direction, axis, vertex and intercepts. Every point has a partner across the axis."))


@G_.kind("recall", 1, [(1, -6, 5), (-1, 4, 3), (2, 8, -1)])
def _(a, b, c):
    t = Q(-b, a)
    return P(f"$y = {qd(a, b, c)}$ парабол ${pt(0, c)}$ цэгийг дайрна. Парабол дээрх энэ цэгтэй ижил өндөрт байрлах нөгөө цэгийг олоорой.", f"The parabola $y = {qd(a, b, c)}$ passes through ${pt(0, c)}$. Find the other point of the parabola at the same height.",
             f"${pt(t, c)}$", [(f"${pt(t/2, c)}$", "no-half", ("Энэ нь тэнхлэг дээр байна. Тэнхлэгийн нөгөө талд гарах ёстой.", "That is on the axis. The point must be on the far side of it.")), (f"${pt(-t, c)}$", "axis-sign"), (f"${pt(0, -c)}$", "k-sign", ("Тэгш хэмийн тэнхлэг босоо, өндөр өөрчлөгдөхгүй.", "The axis is vertical, so the height does not change.")), (f"${pt(t/2, a*t*t/4 + b*t/2 + c)}$", "c-as-k", ("Энэ нь орой.", "That is the vertex."))],
             (f"Тэнхлэг $x = {t/2}$. $x = 0$ цэгийн хос нь тэнхлэгийн нөгөө талд $x = {t}$.", f"The axis is $x = {t/2}$. The partner of $x = 0$ on the other side is $x = {t}$."),
             ("Эхлээд тэгш хэмийн тэнхлэгийг олоорой.", "Find the axis of symmetry first."), [f"Eq({s(a, b, c, t)}, {c})", f"Ne({t}, 0)"])


@G_.kind("reverse", 3, [(-1, 3, -6), (2, 4, -8), (-5, 1, 10)])
def _(p, q, c):
    a = Q(c, p * q)
    return P(f"Парабол $x$ тэнхлэгийг $x = {p}$ ба $x = {q}$ дээр, $y$ тэнхлэгийг ${pt(0, c)}$ цэгт огтолно. Тэгшитгэлийг нь үржигдэхүүнд задалсан хэлбэрээр бичээрэй.", f"A parabola meets the $x$-axis at $x = {p}$ and $x = {q}$ and the $y$-axis at ${pt(0, c)}$. Write its equation in factored form.",
             f"$y = {ff(a, p, q)}$", [(f"$y = {ff(1, p, q)}$", "forgot-a"), (f"$y = {ff(a, -p, -q)}$", "roots-sign"), (f"$y = {ff(-a, p, q)}$", "a-sign"), (f"$y = {ff(c, p, q)}$", "forgot-a", ("$a$ нь $c$ биш. $x = 0$ гэж орлуулж $a$-г олно.", "$a$ is not $c$. Put $x = 0$ to find $a$."))],
             (f"$y = a{br_(p)}{br_(q)}$. $x = 0$ үед ${c} = a \\cdot ({p*q})$, $a = {a}$.", f"$y = a{br_(p)}{br_(q)}$. When $x = 0$, ${c} = a \\cdot ({p*q})$, so $a = {a}$."),
             ("Огтлолцлын цэгээс хаалтуудыг, $y$ тэнхлэгээс $a$-г олоорой.", "The $x$-crossings give the brackets and the $y$-axis gives $a$."), [f"Eq({a}*(0-({p}))*(0-({q})), {c})", f"Ne({a}, 1)"])


@G_.kind("figure", 3, [(1, 2, -3, 10), (-1, -1, 4, 9), (Q(1, 2), -2, -3, 8)])
def _(a, h, k, x):
    a = Q(a)
    v = a * (x - h) ** 2 + k
    n = lambda t: f"${rat(t)}$"
    d = 1 if abs(a) == 1 else 2
    return P(f"Парабол зургийн гадна үргэлжилнэ. $x = {x}$ үед $y$ хэд байх вэ?", f"The parabola continues outside the picture. What is $y$ when $x = {x}$?",
             n(v), [(n(a * (x + h) ** 2 + k), "h-sign"), (n(a * (x - h) ** 2), "k-sign", ("$k$-г нэмэхээ мартжээ.", "$k$ was not added.")), (n((x - h) ** 2 + k), "forgot-a") if a != 1 else (n(x * x + k), "h-sign", ("Парабол хэвтээ чиглэлд зөөгдсөнийг тооцоогүй байна.", "The sideways shift was not used.")), (n(a * (x - h) + k), "forgot-square")],
             (f"Орой ${pt(h, k)}$, ${pt(h+d, a*d*d+k)}$ цэгийг дайрна: $y = {vf(a, h, k)}$. $x = {x}$ үед $y = {rat(v)}$.", f"The vertex is ${pt(h, k)}$ and it passes through ${pt(h+d, a*d*d+k)}$: $y = {vf(a, h, k)}$. When $x = {x}$, $y = {rat(v)}$."),
             ("Эхлээд тэгшитгэлийг оройн хэлбэрээр бичээрэй.", "Write the equation in vertex form first."), [f"Eq({e(a, h, k, x)}, {S(v)})"], fig=fig(a, h, k))


@G_.kind("figure", 2, [(1, 2, -1, range(-1, 4), 5), (-1, 1, 6, range(-2, 3), 4), (2, -1, -3, range(-2, 3), -4)])
def _(a, h, k, xs, x):
    f = lambda t: a * (t - h) ** 2 + k
    ys = [f(t) for t in xs]
    v = f(x)
    return P(f"Хүснэгт квадрат функцийн утгуудыг харуулна. $x = {x}$ үеийн $y$-ийг олоорой.{tab(xs, ys)}", f"The table shows values of a quadratic function. Find $y$ when $x = {x}$.{tab(xs, ys)}",
             f"${v}$", [(f"${f(x-1 if x > h else x+1)}$", "arith", ("Нэг алхам дутуу тоолжээ.", "One step short.")), (f"${-v}$", "k-sign", ("Тэгш хэмтэй цэгүүдийн $y$ ижил, эсрэг биш.", "Symmetric points have the same $y$, not opposite values.")), (f"${f(x+1 if x > h else x-1)}$", "arith", ("Нэг алхам илүү тоолжээ.", "One step too many.")), (f"${k}$", "c-as-k", ("Энэ нь оройн $y$.", "That is the $y$ of the vertex."))],
             (f"Утгууд $x = {h}$ шулууны хоёр талд тэгш хэмтэй. $x = {x}$ утгын хос нь $x = {2*h-x}$, иймд $y = {v}$.", f"The values are symmetric about $x = {h}$. The partner of $x = {x}$ is $x = {2*h-x}$, so $y = {v}$."),
             ("Хүснэгтэд давтагдсан $y$ байна уу? Тэнхлэг хаана вэ?", "Does any $y$ repeat in the table? Where is the axis?"), [f"Eq({e(a, h, k, f'({x})')}, {e(a, h, k, f'({2*h-x})')})", f"Eq({e(a, h, k, f'({x})')}, {v})"])


@G_.kind("figure", 2, [(1, -2, -1, 1), (1, 1, -4, 2), (Q(1, 2), 1, Q(-9, 2), 3)])
def _(a, h, k, d):
    p, q = h - d, h + d
    n = 2 * d - 1
    return P("График дээр $y < 0$ байх хэдэн бүхэл $x$ байна вэ?", "For how many integer values of $x$ is $y < 0$ on this graph?",
             f"${n}$", [(f"${n+2}$", "count", ("$x$ тэнхлэг дээрх цэгт $y = 0$ тул тоолохгүй.", "On the $x$-axis $y = 0$, so those points do not count.")), (f"${n+1}$", "distance", ("Энэ нь хоёр огтлолцлын хоорондох зай. Доторх бүхэл тоог тоолно.", "That is the distance between the crossings. Count the integers inside.")), (f"${n+3}$", "arith", ("$x$ тэнхлэгээс доош байрлах хэсгийг дахин тоолоорой.", "Count the part below the $x$-axis again."))],
             (f"$y < 0$ нь $x = {p}$ ба $x = {q}$ хоёрын хооронд. Дотор нь ${n}$ бүхэл тоо байна.", f"$y < 0$ between $x = {p}$ and $x = {q}$. There {'is' if n == 1 else 'are'} ${n}$ integer{'' if n == 1 else 's'} inside."),
             ("$y < 0$ гэдэг нь график $x$ тэнхлэгээс доош байна гэсэн үг.", "$y < 0$ means the graph is below the $x$-axis."), [f"Eq({e(a, h, k, f'({p})')}, 0)", f"Eq({e(a, h, k, f'({q})')}, 0)", f"Eq({q} - ({p}) - 1, {n})"], fig=fig(a, h, k))


CLAIMS = [
    ("$y = ax^2 + bx + c$ парабол $y$ тэнхлэгийг яг нэг цэгт огтолно", "The parabola $y = ax^2 + bx + c$ crosses the $y$-axis at exactly one point", 0,
     "$x = 0$ үед яг нэг утга $y = c$ гарна.", "When $x = 0$ there is exactly one value, $y = c$.", "$x = 0$ гэж орлуулаад үзээрэй.", "Try $x = 0$.", ["Eq(3*0**2 + 5*0 + 7, 7)"]),
    ("$y = ax^2 + bx + c$ парабол $x$ тэнхлэгийг хоёр цэгт огтолно", "The parabola $y = ax^2 + bx + c$ crosses the $x$-axis at two points", 1,
     "$y = x^2 - 1$ хоёр цэгт огтолно, харин $y = x^2 + 1$ огтлохгүй.", "$y = x^2 - 1$ crosses it twice, but $y = x^2 + 1$ does not meet it.", "$y = x^2 - 1$ ба $y = x^2 + 1$ хоёрыг жишээрэй.", "Compare $y = x^2 - 1$ with $y = x^2 + 1$.", ["0**2 - 4*1*(-1) > 0", "0**2 - 4*1*1 < 0"]),
    ("$a < 0$ бөгөөд орой нь $x$ тэнхлэгээс доош байрлах парабол $x$ тэнхлэгийг огтолно", "A parabola with $a < 0$ and its vertex below the $x$-axis crosses the $x$-axis", 2,
     "Доошоо нээгдсэн параболын хамгийн өндөр цэг нь орой. Тэр нь сөрөг байвал бүх $y$ сөрөг.", "When it opens down, the vertex is the highest point. If that is negative, every $y$ is negative.", "Ийм параболыг тоймлон зураад үзээрэй.", "Sketch such a parabola.", ["-(5 - 5)**2 - 2 < 0", "-(9 - 5)**2 - 2 < 0"]),
]
AST = [("үргэлж үнэн", "always true"), ("заримдаа үнэн", "sometimes true"), ("хэзээ ч үнэн биш", "never true")]


@G_.kind("explain", 3, [0, 1, 2])
def _(i):
    m, n, r, wm, we, hm, he, ch = CLAIMS[i]
    g = ("Хэд хэдэн өөр параболыг тоймлон зурж шалгаарай.", "Sketch several different parabolas and test it.")
    return P(f"«{m}» гэсэн өгүүлбэр үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"Is this always, sometimes or never true? “{n}.”",
             AST[r], [(AST[j], "count", g) for j in range(3) if j != r] + [(("зөвхөн $b = 0$ үед үнэн", "true only when $b = 0$"), "wrong-reason", ("$b$ нь зөвхөн тэнхлэгийн байрлалд нөлөөлнө. Өөр $b$-тэй жишээ авч үзээрэй.", "Try an example with another value of $b$."))],
             (wm, we), (hm, he), ch)


@G_.kind("figure", 3, [(1, 1, -4), (1, -2, -1), (-1, 1, 3)])
def _(a, h, k):
    _a, b, c = std(a, h, k)
    return P(f"Зурагт $y = {qd(a, b, c)}$ параболыг өгчээ. Үүнийг $x$ тэнхлэгийн хувьд тэгш хэмээр хувиргахад гарах параболын тэгшитгэлийг стандарт хэлбэрээр бичээрэй.", f"The graph shows $y = {qd(a, b, c)}$. The parabola is reflected in the $x$-axis. Write the equation of the image in standard form.",
             f"$y = {qd(-a, -b, -c)}$", [(f"$y = {qd(-a, b, c)}$", "a-sign", ("Зөвхөн эхний гишүүний тэмдгийг сольжээ. Бүх гишүүний тэмдэг солигдоно.", "Only the first sign was changed. Every term changes sign.")), (f"$y = {qd(a, -b, c)}$", "swap-xy", ("Энэ нь $y$ тэнхлэгийн хувьд тэгш хэмтэй парабол.", "That is the reflection in the $y$-axis.")), (f"$y = {qd(a, b, -c)}$", "k-sign", ("Зөвхөн сул гишүүний тэмдгийг сольжээ.", "Only the constant changed sign."))],
             (f"Цэг бүрийн $y$ эсрэг тэмдэгтэй болно: $y = -({qd(a, b, c)}) = {qd(-a, -b, -c)}$.", f"Every $y$ changes sign: $y = -({qd(a, b, c)}) = {qd(-a, -b, -c)}$."),
             ("Орой ба хоёр огтлолцлын цэг хаана очихыг төсөөлөөрэй.", "Picture where the vertex and the crossings go."), [same(f"-{e(a, h, k)}", s(-a, -b, -c)), same(e(-a, h, -k), s(-a, -b, -c))], fig=fig(a, h, k))


@G_.kind("figure", 2, [(1, 1, -4, 1, -3), (-1, 0, 4, -1, 2), (1, -1, -2, 1, 1)])
def _(a, h, k, m, n):
    _a, b, c = std(a, h, k)
    B_, C_ = b - m, c - n
    r = int((B_ * B_ - 4 * a * C_) ** Q(1, 2))
    x1, x2 = sorted((Q(-B_ - r, 2 * a), Q(-B_ + r, 2 * a)))
    y1, y2 = m * x1 + n, m * x2 + n
    t = lambda p, q: f"${pt(*p)}$, ${pt(*q)}$"
    return P("Шулуун ба парабол аль цэгүүдэд огтлолцож байна вэ? Хоёр цэгийг хоёуланг нь бичээрэй.", "At which points do the line and the parabola meet? Write both points.",
             t((x1, y1), (x2, y2)), [(t((y1, x1), (y2, x2)), "swap-xy"), (t((-x1, y1), (-x2, y2)), "roots-sign", ("$x$-ийн тэмдгийг эсрэгээр уншжээ.", "The signs of $x$ were read the wrong way round.")), (t((h, k), (0, c)), "c-as-k", ("Орой ба $y$ тэнхлэг дээрх цэгийг бичжээ. Хоёр график давхцах цэгийг олно.", "These are the vertex and the point on the $y$-axis. Find where the two graphs meet.")) if h else (t((-2, 0), (2, 0)), "c-as-k", ("Энэ нь параболын $x$ тэнхлэгтэй огтлолцох цэгүүд. Хоёр график давхцах цэгийг олно.", "These are the points of the parabola on the $x$-axis. Find where the two graphs meet."))],
             (f"$x = {x1}$ үед хоёулаа $y = {y1}$, $x = {x2}$ үед хоёулаа $y = {y2}$.", f"When $x = {x1}$ both give $y = {y1}$, and when $x = {x2}$ both give $y = {y2}$."),
             ("Хоёр график хоёулаа дайрах цэгийг торны огтлолцол дээр хайгаарай.", "Look for the grid corners that lie on both graphs."), [f"Eq({s(a, b, c, x1)}, {m}*({x1})+({n}))", f"Eq({s(a, b, c, x2)}, {m}*({x2})+({n}))"], fig=fig(a, h, k, lines=[(m, n)]))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Multi-step problems"),
         ("Хэд хэдэн шинжийг хослуулж ашиглана.", "Use several features together."),
         ("Параболын хэлбэрүүд, график, загварчлалыг нэг бодлогод хослуулах.", "Combine the forms, the graph and modelling in one problem."),
         ("Юу мэдэгдэж байгааг бичээд, оройг эсвэл огтлолцлыг эхлээд олно.", "Write down what is known, then find the vertex or the crossings first."))


@H.kind("multi-step", 3, [(1, -2, -3), (-1, 2, 8), (1, -6, 8)])
def _(a, b, c):
    h = Q(-b, 2 * a)
    k = a * h * h + b * h + c
    r = int((b * b - 4 * a * c) ** Q(1, 2))
    p, q = h - Q(r, 2), h + Q(r, 2)
    ar = abs(k) * r / 2
    return P(f"$y = {qd(a, b, c)}$ параболын орой ба $x$ тэнхлэгтэй огтлолцох хоёр цэгийг холбоход гурвалжин үүснэ. Гурвалжны талбайг олоорой.", f"The vertex of $y = {qd(a, b, c)}$ and its two crossings with the $x$-axis are joined to make a triangle. Find its area.",
             f"${ar}$", [(f"${2*ar}$", "half-area"), (f"${rat(ar/2)}$", "half-only", ("Тэнхлэгийн нэг талын хагас гурвалжин гарчээ.", "That is the half on one side of the axis.")), (f"${rat(Q(r*abs(c), 2))}$", "c-as-k", ("Өндөр нь оройн $y$, сул гишүүн биш.", "The height is the $y$ of the vertex, not the constant.")), (f"${r + abs(k)}$", "arith", ("Суурь ба өндрийг нэмжээ.", "The base and the height were added."))],
             (f"$x$ тэнхлэгийг ${p}$ ба ${q}$ дээр огтолно, суурь ${r}$. Орой ${pt(h, k)}$, өндөр ${abs(k)}$. Талбай $\\frac{{1}}{{2}} \\cdot {r} \\cdot {abs(k)} = {ar}$.", f"It meets the $x$-axis at ${p}$ and ${q}$, so the base is ${r}$. The vertex is ${pt(h, k)}$, so the height is ${abs(k)}$. Area $\\frac{{1}}{{2}} \\cdot {r} \\cdot {abs(k)} = {ar}$."),
             ("Суурь $x$ тэнхлэг дээр, өндөр нь оройноос бууна.", "The base lies on the $x$-axis and the height comes from the vertex."), [f"Eq({s(a, b, c, p)}, 0)", f"Eq({s(a, b, c, q)}, 0)", f"Eq({s(a, b, c, h)}, {k})", f"Eq(Rational(1,2)*({q}-({p}))*{abs(k)}, {ar})"])


@H.kind("multi-step", 3, [(2, 3), (-1, 4), (4, 1)])
def _(h, d):
    p, q = h - d, h + d
    return P(f"$y = {vf(1, h, -d*d)}$ тэгшитгэлийг үржигдэхүүнд задалсан хэлбэрээр бичээрэй.", f"Write $y = {vf(1, h, -d*d)}$ in factored form.",
             f"$y = {ff(1, p, q)}$", [(f"$y = {ff(1, -p, -q)}$", "roots-sign"), (f"$y = {ff(1, h, -d*d)}$", "arith", ("$h$ ба $k$-г шууд хаалтад хийж болохгүй. Огтлолцлыг олно.", "$h$ and $k$ cannot simply be put into brackets. Find the crossings.")), (f"$y = {ff(1, -d, d)}$", "h-sign", ("Парабол хэвтээ чиглэлд зөөгдсөнийг тооцоогүй байна.", "The sideways shift was not used.")), (f"$y = {ff(1, h-d*d, h+d*d)}$", "forgot-square", ("Квадрат язгуур аваагүй байна.", "The square root was not taken."))],
             (f"$y = 0$: ${br_(h)}^2 = {d*d}$, $x {sg(-h)} = \\pm {d}$, $x = {p}$ эсвэл $x = {q}$.", f"$y = 0$: ${br_(h)}^2 = {d*d}$, $x {sg(-h)} = \\pm {d}$, so $x = {p}$ or $x = {q}$."),
             ("$x$ тэнхлэгтэй огтлолцох цэгүүдийг олоорой.", "Find where it meets the $x$-axis."), [same(e(1, h, -d*d), f"(x-({p}))*(x-({q}))")])


@H.kind("find-the-mistake", 2, [(-2, 12, -7), (-1, 10, -5), (3, -12, 4)])
def _(a, b, c):
    h = Q(-b, 2 * a)
    k = a * h * h + b * h + c
    w = ("хамгийн бага", "minimum") if a > 0 else ("хамгийн их", "maximum")
    return P(f"Сараа $y = {qd(a, b, c)}$ функцийн {w[0]} утгыг ${h}$ гэж хариулжээ. Энэ хариулт буруу. Зөв хариуг олоорой.", f"Saraa says the {w[1]} value of $y = {qd(a, b, c)}$ is ${h}$. Her answer is wrong. Find the correct one.",
             f"${k}$", [(f"${c}$", "c-as-k"), (f"${-k}$", "k-sign", ("Утгын тэмдгийг алджээ.", "The sign of the value was lost.")), (f"${a*h*h + c}$", "middle-term", ("$bx$ гишүүнийг орлуулаагүй байна.", "The term $bx$ was left out of the substitution.")), (f"${-h}$", "axis-sign")],
             (f"Сараа оройн $x$-ийг бичжээ. Утга нь $x = {h}$ үеийн $y$: ${a} \\cdot {h}^2 {sg(b)} \\cdot {h} {sg(c)} = {k}$.", f"Saraa gave the $x$ of the vertex. The value is $y$ at $x = {h}$: ${a} \\cdot {h}^2 {sg(b)} \\cdot {h} {sg(c)} = {k}$."),
             ("Сараагийн олсон тоо юуг заах вэ?", "What does Saraa's number stand for?"), [f"Eq({s(a, b, c, h)}, {k})", f"Eq({s(a, b, c, h+1)}, {s(a, b, c, h-1)})"])


@H.kind("modelling", 4, [(8, 4, 2, "3.25"), (6, "4.5", 2, "3.2"), (10, 5, 2, "3.8")])
def _(w, h, t, g):
    hh, gg = Q(h), Q(g)
    a = 4 * hh / (w * w)
    y = hh - a * Q(t, 2) ** 2
    ans = y - gg
    lab = lambda v: (f"${d1(v)}$ м", f"${d1(v)}$ m")
    return P(f"Хонгилын хөндлөн огтлол парабол хэлбэртэй, суурь нь ${w}$ м өргөн, хамгийн өндөр цэг нь ${h}$ м. ${t}$ м өргөн, ${g}$ м өндөр машин хонгилын яг голоор явна. Машины дээд булангаас хонгилын тааз хүртэл босоогоор хэдэн метр зай үлдэх вэ?", f"The cross-section of a tunnel is a parabola, ${w}$ m wide at the ground and ${h}$ m high in the middle. A truck ${t}$ m wide and ${g}$ m high drives exactly along the middle. How many metres are left, measured straight up, from a top corner of the truck to the tunnel?",
             lab(ans), [(lab(hh - gg), "c-as-k", ("Энэ нь хонгилын голд үлдэх зай. Булан дээр тааз илүү намхан.", "That is the gap in the middle. The tunnel is lower above the corner.")), (lab(y), "arith", ("Энэ нь таазны өндөр. Машины өндрийг хасна.", "That is the height of the tunnel there. Subtract the height of the truck.")), (lab(abs(hh - a * t * t - gg)), "half-only", ("Машин голоор явж байгаа тул голоос булан хүртэл өргөний хагас байна.", "The truck is in the middle, so a corner is half its width from the centre."))],
             (f"$y = {h} - {d1(a)}x^2$, энд $x$ нь голоос хэмжсэн зай. $x = {t//2}$ үед $y = {d1(y)}$. ${d1(y)} - {g} = {d1(ans)}$ м.", f"$y = {h} - {d1(a)}x^2$, with $x$ measured from the middle. When $x = {t//2}$, $y = {d1(y)}$. ${d1(y)} - {g} = {d1(ans)}$ m."),
             ("Голоос машины булан хүртэл хэдэн метр вэ?", "How far is a corner of the truck from the middle?"), [f"Eq({S(hh)} - {S(a)}*{S(Q(w, 2))}**2, 0)", f"Eq({S(hh)} - {S(a)}*{t//2}**2 - {S(gg)}, {S(ans)})", f"{S(ans)} > 0"])


@H.kind("compare", 3, [(30, 20, 25, 5), (40, 30, 50, 5), (20, 40, 90, 10)])
def _(b, g, top, st):
    X, Y = b * b // 20, g * g // 20
    d = abs(X - Y)
    return P(f"Эхний бөмбөгийн өндөр $h = {b}t - 5t^2$ метр. Хоёр дахь бөмбөгийн өндрийг графикаар өгчээ. Хоёр бөмбөгийн хүрсэн хамгийн их өндөр хэдэн метрээр ялгаатай вэ?", f"The height of the first ball is $h = {b}t - 5t^2$ metres. The height of the second is shown in the graph. By how many metres do their greatest heights differ?",
             u(d, "м", "m"), [(u(abs(b - g), "м", "m"), "arith", ("Хамгийн их өндрүүдийг биш, эхний хурдуудыг хасжээ.", "The starting speeds were subtracted, not the heights.")), (u(X, "м", "m"), "x-not-value", ("Энэ нь эхний бөмбөгийн хамгийн их өндөр.", "That is the greatest height of the first ball.")), (u(Y, "м", "m"), "x-not-value", ("Энэ нь хоёр дахь бөмбөгийн хамгийн их өндөр.", "That is the greatest height of the second ball.")), (u(X + Y, "м", "m"), "arith", ("Хасахын оронд нэмжээ.", "Added instead of subtracting."))],
             (f"Эхнийх: $t = {b//10}$ үед ${X}$ м. Хоёр дахь: графикийн орой ${Y}$ м. Ялгавар ${d}$ м.", f"First: ${X}$ m when $t = {b//10}$. Second: the top of the graph is at ${Y}$ m. The difference is ${d}$ m."),
             ("Нэгнийх нь оройг томьёоноос, нөгөөгийнхийг графикаас олоорой.", "Find one vertex from the formula and the other from the graph."), [f"Eq({b}*{b//10} - 5*{b//10}**2, {X})", f"Eq({g}*{g//10} - 5*{g//10}**2, {Y})", f"Eq(Abs({X}-{Y}), {d})"], fig=hplot(g, g // 5 + 1, top, st))


@H.kind("multi-step", 3, [((2, 5), -3), ((3, 2), 5), ((-1, 9), 2)])
def _(p, c):
    x, y = p
    k = Q(y - x * x - c, x)
    h = -k / 2
    v = c - h * h
    return P(f"$y = x^2 + kx {sg(c)}$ парабол ${pt(x, y)}$ цэгийг дайрна. Параболын оройг олоорой.", f"The parabola $y = x^2 + kx {sg(c)}$ passes through ${pt(x, y)}$. Find its vertex.",
             f"${pt(h, v)}$", [(f"${pt(-h, v)}$", "axis-sign"), (f"${pt(k, c)}$", "arith", ("$k$ нь оройн координат биш, $x$-ийн коэффициент.", "$k$ is a coefficient, not a coordinate of the vertex.")), (f"${pt(h, c)}$", "c-as-k"), (f"${pt(2*h, c)}$", "no-half")],
             (f"${y} = {x*x} {sg(x)}k {sg(c)}$, $k = {k}$. $y = {qd(1, k, c)}$, орой нь $x = {h}$, $y = {v}$.", f"${y} = {x*x} {sg(x)}k {sg(c)}$, so $k = {k}$. For $y = {qd(1, k, c)}$ the vertex is at $x = {h}$, $y = {v}$."),
             ("Эхлээд цэгийг орлуулж $k$-г олоорой.", "First substitute the point to find $k$."), [f"Eq(({x})**2 + ({k})*({x}) + ({c}), {y})", f"Eq({s(1, k, c, h)}, {v})"])


@H.kind("reverse", 4, [(5, 25, 100), (4, 14, 50), (10, 30, 50)])
def _(p, q, m):
    h = (p + q) // 2
    a = -Q(m, (h - p) * (q - h))
    return P(f"Дэлгүүр барааг $x$ мянган төгрөгөөр зарахад $P = a(x - {p})(x - {q})$ мянган төгрөгийн ашигтай. Хамгийн их ашиг нь ${m}$ мянган төгрөг. $a$-г олоорой.", f"When a shop sells an item for $x$ thousand tugriks, its profit is $P = a(x - {p})(x - {q})$ thousand tugriks. The greatest profit is ${m}$ thousand tugriks. Find $a$.",
             f"${rat(a)}$", [(f"${rat(-a)}$", "a-sign", ("Хамгийн их утгатай парабол доошоо нээгдэх ёстой.", "A parabola with a maximum opens down.")), (f"${rat(1/a)}$" if abs(a) != 1 else f"${rat(Q(-m, h))}$", "a-upside", ("Хаалтуудын үржвэрт хуваах үйлдлийг шалгаарай.", "Check the division by the product of the brackets.")), (f"${rat(Q(m, p*q))}$", "c-as-k", ("Энэ нь $x = 0$ үеийн утгаар бодсон. Орой нь дунд байна.", "This used $x = 0$. The vertex is midway between the zeros.")), (f"${rat(a/2)}$", "half-only", ("Хаалтуудын үржвэрийг дахин бодоорой.", "Work out the product of the brackets again."))],
             (f"Орой $x = {h}$ дээр: ${m} = a \\cdot {h-p} \\cdot ({h-q})$, $a = {rat(a)}$.", f"The vertex is at $x = {h}$: ${m} = a \\cdot {h-p} \\cdot ({h-q})$, so $a = {rat(a)}$."),
             ("Ашиг хамгийн их байх үнийг эхлээд олоорой.", "First find the price that gives the greatest profit."), [f"Eq({S(a)}*({h}-{p})*({h}-{q}), {m})", f"Eq(2*{h}, {p}+{q})"])


CASES = [("$a > 0$ ба $c < 0$", "$a > 0$ and $c < 0$", 2, "$x = 0$ үед график $x$ тэнхлэгээс доор, мөн дээшээ нээгдсэн тул хоёр тийшээ өгсөж огтолно.", "At $x = 0$ the graph is below the $x$-axis and it opens up, so it crosses on both sides.", ["1**2 - 4*3*(-2) > 0"]),
         ("$a < 0$, орой нь $x$ тэнхлэгээс доош", "$a < 0$ and the vertex is below the $x$-axis", 0, "Орой нь хамгийн өндөр цэг бөгөөд тэр нь $x$ тэнхлэгээс доош байна.", "The vertex is the highest point and it is below the $x$-axis.", ["0**2 - 4*(-1)*(-3) < 0"]),
         ("$a > 0$, орой нь $x$ тэнхлэг дээр", "$a > 0$ and the vertex is on the $x$-axis", 1, "Орой нь хамгийн доод цэг тул бусад бүх цэг $x$ тэнхлэгээс дээш байна.", "The vertex is the lowest point, so every other point is above the $x$-axis.", ["Eq((-6)**2 - 4*1*9, 0)"])]


@H.kind("explain", 3, [0, 1, 2])
def _(i):
    m, n, r, wm, we, ch = CASES[i]
    g = WHY["count"] if i else ("$x = 0$ үед график хаана байгааг ба параболын чиглэлийг хамтад нь харна.", "Look at where the graph is when $x = 0$ together with the way it opens.")
    return P(f"$y = ax^2 + bx + c$ параболын тухай зөвхөн дараахыг мэднэ: {m}. Энэ парабол $x$ тэнхлэгтэй хэдэн ерөнхий цэгтэй вэ?", f"All we know about $y = ax^2 + bx + c$ is this: {n}. How many points does it share with the $x$-axis?",
             f"${r}$", [(f"${j}$", "count", g) for j in (0, 1, 2) if j != r] + [("$3$", "count", ("Парабол $x$ тэнхлэгтэй хоёроос олон ерөнхий цэгтэй байж чадахгүй.", "A parabola cannot share more than two points with the $x$-axis."))],
             (wm, we), ("Тоймлон зураад үзээрэй.", "Make a sketch."), ch)


@H.kind("figure", 3, [(1, 3, -2), (-1, -1, 5), (Q(1, 2), -1, -5)])
def _(a, h, k):
    A_, b, c = std(a, h, k)
    v = A_ + b + c
    assert v.q == 1
    return P("Зурагт $y = ax^2 + bx + c$ функцийн график өгчээ. $a + b + c$ нийлбэрийг графикаас олоорой.", "The graph of $y = ax^2 + bx + c$ is shown. Use it to find the sum $a + b + c$.",
             f"${v}$", [(f"${k}$", "c-as-k", ("Энэ нь оройн $y$.", "That is the $y$ of the vertex.")), (f"${h}$", "x-not-value", ("Энэ нь оройн $x$.", "That is the $x$ of the vertex.")), (f"${rat(A_ - b + c)}$", "h-sign", ("Энэ нь $x = -1$ үеийн утга.", "That is the value at $x = -1$.")), (f"${rat(c)}$", "k-as-c", ("Энэ нь зөвхөн $c$, $x = 0$ үеийн утга.", "That is only $c$, the value at $x = 0$."))],
             (f"$x = 1$ үед $y = a + b + c$. Графикаас $x = 1$ үед $y = {v}$.", f"When $x = 1$, $y = a + b + c$. On the graph $y = {v}$ at $x = 1$."),
             ("$x$-ийн ямар утганд $ax^2 + bx + c$ нь $a + b + c$ болох вэ?", "For which $x$ does $ax^2 + bx + c$ become $a + b + c$?"), [f"Eq({e(a, h, k, 1)}, {v})"], fig=fig(a, h, k))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Санаагаа өөрөө олох бодлого.", "Problems where you have to find the idea."),
         ("Параболын шинжүүдийг шинэ нөхцөлд хэрэглэх.", "Use the features of a parabola in a new situation."),
         ("Юу өөрчлөгдөж, юу тогтмол үлдэхийг ажиглаарай.", "Notice what changes and what stays fixed."))


@X.kind("figure", 5, [(1, 9), (Q(1, 2), 10), (Q(1, 4), 11)])
def _(a, k):
    a = Q(a)
    x = 1 / a
    per = 4 * x + 2 * (k - a * x * x)
    xr = {Q(1): 4, Q(1, 2): 5, Q(1, 4): 7}[a]
    r = {Q(1): 2, Q(1, 2): 3, Q(1, 4): 3}[a]
    top = float(k - a * r * r)
    return P(f"Тэгш өнцөгтийн доод тал $x$ тэнхлэг дээр, дээд хоёр орой нь $y = {k} - {co(a, 'x^2')}$ парабол дээр оршино. Ийм тэгш өнцөгтийн периметр хамгийн ихдээ хэд вэ? Зурагт нэг жишээг харуулав.", f"A rectangle has its lower side on the $x$-axis and its two upper corners on the parabola $y = {k} - {co(a, 'x^2')}$. What is the greatest perimeter it can have? The picture shows one such rectangle.",
             f"${per}$", [(f"${rat(per/2)}$", "half-only", ("Зөвхөн хоёр талын нийлбэр. Периметр дөрвөн талтай.", "That is only two sides. A perimeter has four.")), (f"${2*k}$", "x-not-value", ("Өргөнийг тэг гэж авчээ.", "The width was taken as zero.")), (f"${rat(2*x)}$", "x-not-value", ("Энэ нь периметр хамгийн их үеийн өргөн.", "That is the width when the perimeter is greatest.")), (f"${rat(2*x + 2*(k - a*x*x))}$", "half-only", ("Өргөн нь $x$ биш, $2x$.", "The width is $2x$, not $x$."))],
             (f"Баруун дээд орой $(x,\\ {k} - {co(a, 'x^2')})$ бол өргөн $2x$. Периметр $4x + 2({k} - {co(a, 'x^2')}) = {qd(-2*a, 4, 2*k)}$. Орой $x = {x}$ үед периметр ${per}$.", f"If the upper right corner is $(x,\\ {k} - {co(a, 'x^2')})$, the width is $2x$. The perimeter is $4x + 2({k} - {co(a, 'x^2')}) = {qd(-2*a, 4, 2*k)}$. At the vertex $x = {x}$ it is ${per}$."),
             ("Баруун дээд оройн абсциссыг $x$ гэж аваад периметрийг бичээрэй.", "Call the first coordinate of the upper right corner $x$ and write the perimeter."), [f"Eq(4*{x} + 2*({k} - {S(a)}*{x}**2), {per})", f"4*({x}+1) + 2*({k} - {S(a)}*({x}+1)**2) < {per}", f"4*({x}-1) + 2*({k} - {S(a)}*({x}-1)**2) < {per}"],
             fig=plane(x=(-xr, xr), y=(-1, k + 1), paths=curve(lambda t: k - float(a) * t * t, (-xr, xr), (-1, k + 1)) + [[(-r, 0), (-r, top), (r, top), (r, 0)]]))


@X.kind("reverse", 5, [(2, -1), (3, 4), (-1, 5)])
def _(m, n):
    f = f"x^2 - 2kx + k^2 {sg(m) if abs(m) != 1 else ('+' if m > 0 else '-') + ' '}k {sg(n)}".replace("  ", " ")
    L = lambda a, b: f"$y = {co(a, 'x')} {sg(b)}$"
    return P(f"$k$ өөрчлөгдөхөд $y = {f}$ параболын орой нэг шулуун дагуу хөдөлнө. Тэр шулууны тэгшитгэлийг бичээрэй.", f"As $k$ changes, the vertex of $y = {f}$ moves along a straight line. Write the equation of that line.",
             L(m, n), [(L(-m, n), "h-sign"), (L(m, -n), "k-sign", ("Сул гишүүний тэмдгийг алджээ.", "The sign of the constant was lost.")), (L(n, m), "swap-xy", ("Налалт ба сул гишүүнийг сольжээ.", "The slope and the constant are swapped.")), (L(2 * m, n), "no-half", ("Оройн $x$ нь $2k$ биш, $k$.", "The $x$ of the vertex is $k$, not $2k$."))],
             (f"$y = (x - k)^2 {sg(m) if abs(m) != 1 else ('+ ' if m > 0 else '- ')}k {sg(n)}$. Орой: $x = k$, $y = {co(m, 'k')} {sg(n)}$. $k$-г $x$-ээр солиход {L(m, n)}.".replace("  ", " "), f"$y = (x - k)^2 {sg(m) if abs(m) != 1 else ('+ ' if m > 0 else '- ')}k {sg(n)}$. Vertex: $x = k$, $y = {co(m, 'k')} {sg(n)}$. Replace $k$ by $x$: {L(m, n)}.".replace("  ", " ")),
             ("Оройг $k$-гаар илэрхийлээрэй.", "Write the vertex in terms of $k$."), [f"Eq(expand((x-k)**2 + ({m})*k + ({n})), expand(x**2 - 2*k*x + k**2 + ({m})*k + ({n})))"])


@X.kind("explain", 5, [(4, 0), (2, -3), (-1, 5)])
def _(p, c):
    con = "" if p == 0 else f" {'-' if p > 0 else '+'} {co(abs(p), 'k')}"
    f = f"x^2 + kx{con}" + (f" {sg(c)}" if c else "")
    y = p * p + c
    return P(f"$k$-гийн ямар ч утганд $y = {f}$ парабол нэг тогтсон цэгийг дайрна. Тэр цэгийг олоорой.", f"Whatever the value of $k$, the parabola $y = {f}$ passes through one fixed point. Find that point.",
             f"${pt(p, y)}$", [(f"${pt(-p, y)}$", "h-sign", ("$k$-тай гишүүдийн нийлбэр тэг болох $x$-ийг дахин олоорой.", "Find again the $x$ for which the terms with $k$ add up to zero.")), (f"${pt(0, c)}$", "k-as-c", ("$x = 0$ үед $y$ нь $k$-гаас хамаарна.", "When $x = 0$, $y$ still depends on $k$.")), (f"${pt(p, c)}$", "arith", ("$x^2$ гишүүнийг тооцоогүй байна.", "The term $x^2$ was left out.")), (f"${pt(y, p)}$", "swap-xy")],
             (f"$k$-тай гишүүд: $k{br_(p)}$. $x = {p}$ үед тэг болж, $y = {par(p)}^2{' ' + sg(c) if c else ''} = {y}$ гэж $k$-гаас хамаарахгүй утга гарна.", f"The terms with $k$ are $k{br_(p)}$. They vanish when $x = {p}$, and then $y = {par(p)}^2{' ' + sg(c) if c else ''} = {y}$ whatever $k$ is."),
             ("$k$-тай гишүүдийг бүлэглээд $k$-г хаалтны өмнө гаргаарай.", "Group the terms with $k$ and take $k$ out as a common factor."), [f"Eq(expand(({p})**2 + k*({p}) - ({p})*k + ({c})), {y})"])


@X.kind("modelling", 4, [(40,), (56,), (80,)])
def _(L):
    t = L // 4
    m = Q(t * t, 2)
    return P(f"${L}$ см утсыг хоёр хэсэг болгон таслаад, хэсэг бүрээр нь квадрат хийнэ. Хоёр квадратын талбайн нийлбэр хамгийн багадаа хэдэн квадрат сантиметр байх вэ?", f"A wire ${L}$ cm long is cut into two pieces, and each piece is bent into a square. What is the least possible total area of the two squares, in square centimetres?",
             (f"${m}$ см²", f"${m}$ cm²"), [((f"${t*t}$ см²", f"${t*t}$ cm²"), "x-not-value", ("Энэ нь утсыг таслаагүй үеийн талбай, хамгийн их нь.", "That is the area with no cut, which is the largest.")), ((f"${m/2}$ см²", f"${m/2}$ cm²"), "half-only", ("Энэ нь нэг квадратын талбай.", "That is the area of one square.")), ((f"${2*t}$ см²", f"${2*t}$ cm²"), "forgot-square", ("Квадрат зэрэг нь $2$-оор үржүүлэх үйлдэл биш.", "Squaring is not multiplying by $2$.")), ((f"${2*m*2}$ см²", f"${2*m*2}$ cm²"), "arith")],
             (f"Талууд нь $x$ ба ${t} - x$. Нийлбэр $x^2 + ({t} - x)^2 = {qd(2, -2*t, t*t)}$, орой нь $x = {rat(Q(t, 2))}$, утга нь ${m}$.", f"The sides are $x$ and ${t} - x$. The total is $x^2 + ({t} - x)^2 = {qd(2, -2*t, t*t)}$, with vertex at $x = {rat(Q(t, 2))}$ and value ${m}$."),
             (f"Хоёр квадратын талын нийлбэр ${t}$ см.", f"The sides of the two squares add up to ${t}$ cm."), [f"Eq(2*Rational({t}, 2)**2, {m})", f"(Rational({t},2)+1)**2 + (Rational({t},2)-1)**2 > {m}"])


PARTS = [A, B, C, D, E, F_, G_, H, X]
