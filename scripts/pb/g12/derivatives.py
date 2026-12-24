# -*- coding: utf-8 -*-
"""Grade 12 · Derivatives.

Skill: understand f'(a) as the limit of average rates and as a slope, find
derivatives with the power, product, quotient and chain rules and those of
sine and cosine, read them from tables and graphs, and use them for velocity
and acceleration.
What goes wrong: height read for slope, the exponent not lowered, the product
rule replaced by f'g', the order in the quotient rule, the inner derivative
left out, the minus of (cos x)' lost, distance mixed up with displacement.
Can do it: choose the shortest rule, find a parameter from a derivative, pass
between f, f' and a story, and recognise a derivative hidden in a limit.
(Tangent equations, monotonicity, extrema and optimization are the next unit.)
"""
import re

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, big, curve, dec, plane, pt, rat, sg, table
from g12.limits import AST, bx, cl, ev, fp, gr, lm, mul, n, pl, pr, ps

UNIT, PREFIX = "derivatives", "g12-dv"
TITLE = ("Уламжлал", "Derivatives")
BLURB = ("Уламжлалын утга ба тодорхойлолт, зэрэг, үржвэр, ногдвор, давхар функцийн дүрэм, синус ба косинусын уламжлал, хүснэгт ба графикаас унших, хурд ба хурдатгал.",
         "The meaning and definition of the derivative, the power, product, quotient and chain rules, sine and cosine, reading tables and graphs, velocity and acceleration.")
MASTERY = {
    "skill": ("Уламжлалыг дүрмээр олж, налалт ба агшин зуурын хурд гэж ойлгон, томьёо, график, хүснэгт, хөдөлгөөний бодлогод хэрэглэнэ.",
              "Find derivatives with the rules, understand them as slope and instantaneous rate, and use them with formulas, graphs, tables and motion."),
    "mistakes": [
        ("$f'(a)$ налалтыг $f(a)$ өндөртэй андуурах.", "Mixing up the slope $f'(a)$ with the height $f(a)$."),
        ("Үржвэрийн уламжлалыг $f'g'$ гэж бичих.", "Writing $f'g'$ for the derivative of a product."),
        ("Ногдворын дүрмийн хүртвэрийн дарааллыг солих.", "Reversing the order in the numerator of the quotient rule."),
        ("Давхар функцийн дотоод функцийн уламжлалыг орхих.", "Leaving out the derivative of the inner function."),
        ("$(\\cos x)'$ уламжлалын хасах тэмдгийг мартах.", "Forgetting the minus sign in $(\\cos x)'$."),
    ],
    "canDo": ("Тохирох дүрмийг олж хэрэглэн, уламжлалын утгаас параметрийг олж, хязгаар дотор нуугдсан уламжлалыг таньж, хөдөлгөөнийг тайлбарлана.",
              "Pick and combine the rules, find a parameter from a derivative, recognise a derivative inside a limit, and describe a motion."),
}
WHY.update({
    "height": ("Энэ нь функцийн утга, өөрөөр хэлбэл өндөр. Уламжлал нь налалт.", "That is the value of the function, a height. The derivative is a slope."),
    "sign": ("Тооцоонд нэг тэмдгийг алджээ.", "A sign was lost in the working."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "upside-down": ("Харьцааг урвуу авчээ.", "The ratio is upside down."),
    "not-lowered": ("Илтгэгчийг нэгээр багасгахаа мартжээ.", "The exponent was not lowered by one."),
    "no-factor": ("Илтгэгчээр үржүүлэхээ мартжээ.", "The exponent did not come down as a factor."),
    "constant-stays": ("Тогтмол тооны уламжлал $0$.", "The derivative of a constant is $0$."),
    "split-product": ("$(fg)'$ нь $f'g'$ биш. Үржигдэхүүн бүр ээлжлэн дифференциалчлагдана.", "$(fg)'$ is not $f'g'$. Each factor takes its turn."),
    "half-product": ("Үржвэрийн дүрмийн зөвхөн нэг нэмэгдэхүүнийг бичжээ.", "Only one of the two terms of the product rule was written."),
    "split-quotient": ("Ногдворын уламжлал $\\frac{f'}{g'}$ биш.", "The derivative of a quotient is not $\\frac{f'}{g'}$."),
    "quotient-order": ("Хүртвэрийн дараалал эсрэг байна: $f'g - fg'$.", "The numerator is in the wrong order. It is $f'g - fg'$."),
    "no-square": ("Хуваарийг квадрат зэрэгт дэвшүүлэхээ мартжээ.", "The denominator was not squared."),
    "no-inner": ("Дотоод функцийн уламжлалаар үржүүлэхээ мартжээ.", "The derivative of the inner function was left out."),
    "inner-changed": ("Гадаад функцийг дифференциалчлахад дотоод функц хэвээр үлдэнэ.", "The inner function stays unchanged while the outer one is differentiated."),
    "cos-sign": ("$(\\cos x)' = -\\sin x$. Хасах тэмдгийг мартжээ.", "$(\\cos x)' = -\\sin x$. The minus sign was forgotten."),
    "order": ("Дараалал буруу байна. Муруй аль цэгт хамгийн эгц буурч байна вэ?", "The order is wrong. Where does the curve fall most steeply?"),
    "one-of-two": ("Хоёр хариутай. Нэгийг нь орхижээ.", "There are two answers. One is missing."),
    "position": ("Энэ нь байрлал. Хурд нь байрлалын уламжлал.", "That is the position. The velocity is its derivative."),
    "example": ("Тодорхой нэг функц авч шалгаарай.", "Test it with a definite function."),
    "misread": ("Графикийг буруу уншжээ. Дахин хараарай.", "The graph was misread. Look again."),
})
PI = sp.pi


# --- helpers ----------------------------------------------------------------
def L(v):
    t = re.sub(r"(?<=[\d}]) (?=\\(pi|sqrt))", "", sp.latex(sp.sympify(v)))
    return "-" + t[2:] if t.startswith("- ") else t


def m(v):
    return f"${L(v)}$"


def dc(c):
    """Coefficients of the derivative."""
    d = len(c) - 1
    return [Q(a) * (d - i) for i, a in enumerate(c[:-1])] or [Q(0)]


def dk(e, v, at=None, x="x"):
    """A check: the derivative of e is v (everywhere, or at one point)."""
    if at is None:
        return f"Eq(simplify(diff({e}, {x}) - ({v})), 0)"
    return f"Eq(simplify(diff({e}, {x}).subs({x}, {at}) - ({v})), 0)"


def par(v):
    return f"({rat(v)})" if Q(v) < 0 else rat(v)


def at(p, x):
    return next(Q(b) + Q(d - b, c - a) * (x - a) for (a, b), (c, d) in zip(p, p[1:]) if a <= x <= c)


def sl(p, x):
    """Slope of a broken line at x inside a segment."""
    return next(Q(d - b, c - a) for (a, b), (c, d) in zip(p, p[1:]) if a < x < c)


def fx(t, f="f'(x)"):
    return f"${f} = {t}$"


def ac(v):
    """The accusative ending read after the number v: f'(2)-ыг."""
    return W(v, "acc").split("$")[-1]


def gc(v):
    """The genitive ending read after the number v: f'(2)-ын."""
    return W(v, "gen").split("$")[-1]


def dfig(xl, yl, x, y, xs, ys, **kw):
    return tuple(plane(x=x, y=y, data=True, xStep=xs, yStep=ys, xLabel=xl[k], yLabel=yl[k], **kw) for k in (0, 1))


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Уламжлалын утга", "The meaning of the derivative"),
         ("$f'(a)$ нь өөрчлөлтийн дундаж хурдны хязгаар, муруйн $a$ цэг дээрх налалт.", "$f'(a)$ is the limit of average rates of change and the slope of the curve at $a$."),
         ("Уламжлалыг тодорхойлолт, хүснэгт, график, өгүүлбэрээс ойлгох.", "Understand a derivative from its definition, a table, a graph or a story."),
         ("$\\frac{f(a+h) - f(a)}{h}$ харьцааг хялбарчлаад $h \\to 0$ гэж авна.", "Simplify $\\frac{f(a+h) - f(a)}{h}$, then let $h \\to 0$."))


@A.kind("stripped-drill", 1, [(1, 3, 2), (2, -1, -1), (-1, 5, 3)])
def _(p, q, a):
    c = [p, q, 0]
    k = 2 * p * a + q
    e = lambda u, v: f"${pl([u, v], 'h')}$"
    return P(f"$f(x) = {pl(c)}$. $h \\ne 0$ үед $\\frac{{f({a} + h) - f({a})}}{{h}}$ харьцааг хялбарчлаарай. Хязгаарт шилжих шаардлагагүй.", f"$f(x) = {pl(c)}$. Simplify $\\frac{{f({a} + h) - f({a})}}{{h}}$ for $h \\ne 0$. Do not take the limit.",
             e(p, k), [(n(k), "arith", ("Энэ нь $h \\to 0$ үеийн хязгаар. Харьцаанд $h$ хэвээр үлдэнэ.", "That is the limit as $h \\to 0$. The ratio still contains $h$.")), (e(p, p * a + q), "arith", (f"$({a} + h)^2$ задлахад дундах гишүүн хоёр дахин авагдана.", f"Expanding $({a} + h)^2$ gives a doubled middle term.")), (f"${pl([p, k, 0], 'h')}$", "arith", ("Энэ нь $f$-ийн өөрчлөлт. $h$-д хуваахаа мартжээ.", "That is the change in $f$. It was not divided by $h$."))],
             (f"$f({a} + h) - f({a}) = {pl([p, k, 0], 'h')}$. $h$-д хуваахад ${pl([p, k], 'h')}$.", f"$f({a} + h) - f({a}) = {pl([p, k, 0], 'h')}$. Dividing by $h$ gives ${pl([p, k], 'h')}$."),
             (f"$x$ бүрийн оронд $({a} + h)$ бичээд хаалтыг задлаарай.", f"Write $({a} + h)$ for every $x$ and expand."), [f"Eq(simplify(({ps(c)}.subs(x, {a}+h) - {ps(c)}.subs(x, {a}))/h - (({p})*h+({k}))), 0)"])


@A.kind("figure", 1, [(3, Q(1, 10), "5.2", "6", "7"), (1, Q(1, 10), "4.6", "4.1", "3.8"), (2, Q(1, 5), "0.7", "1", "1.5")])
def _(a, d, u, v, w):
    lo, hi = a - d, a + d
    U, V, W_ = Q(u), Q(v), Q(w)
    r = (W_ - U) / (2 * d)
    t = table(["$x$", f"${dec(lo)}$", f"${a}$", f"${dec(hi)}$"], [["$f(x)$", f"${u}$", f"${v}$", f"${w}$"]])
    return P(f"$x = {dec(lo)}$ ба $x = {dec(hi)}$ хоёрын хоорондох өөрчлөлтийн дундаж хурдаар $f'({a})${ac(a)} үнэлээрэй.{t}", f"Estimate $f'({a})$ by the average rate of change between $x = {dec(lo)}$ and $x = {dec(hi)}$.{t}",
             f"${dec(r)}$", [(f"${dec((W_-V)/d)}$", "arith", (f"Зөвхөн баруун талын завсрыг авчээ. $x = {dec(lo)}$ утгыг хэрэглэнэ.", f"Only the interval on the right was used. Use the value at $x = {dec(lo)}$.")), (f"${dec((V-U)/d)}$", "arith", (f"Зөвхөн зүүн талын завсрыг авчээ. $x = {dec(hi)}$ утгыг хэрэглэнэ.", f"Only the interval on the left was used. Use the value at $x = {dec(hi)}$.")), (f"${dec(W_-U)}$", "arith", (f"Энэ нь $f$-ийн өөрчлөлт. $x$-ийн өөрчлөлт ${dec(2*d)}$ тоонд хуваагаагүй байна.", f"That is the change in $f$. It was not divided by the change in $x$, which is ${dec(2*d)}$."))],
             (f"$\\frac{{{w} - {u}}}{{{dec(hi)} - {dec(lo)}}} = \\frac{{{dec(W_-U)}}}{{{dec(2*d)}}} = {dec(r)}$.",) * 2,
             ("$f$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваагаарай.", "Divide the change in $f$ by the change in $x$."), [f"Eq(({S(W_)}-{S(U)})/({S(hi)}-{S(lo)}), {S(r)})"])


@A.kind("figure", 1, [([Q(1, 2), 0, -2], 2), ([Q(-1, 4), 0, 3], 2), ([Q(1, 8), 0, Q(3, 2)], 2)])
def _(c, a):
    y, k = ev(c, a), ev(dc(c), a)
    b = y - k * a
    q = 1 if k.q == 1 else 2
    return P(f"Зурагт $y = f(x)$ муруйг өгчээ. $x = {a}$ цэг дээрх шүргэгчийг тасархай шулуунаар зуржээ. $f'({a})${ac(a)} олоорой.", f"The figure shows the curve $y = f(x)$ and, dashed, its tangent at $x = {a}$. Find $f'({a})$.",
             n(k), [(n(y), "height"), (n(-k), "sign", ("Шүргэгч өгсөж байна уу, уруудаж байна уу?", "Does the tangent go up or down?")), (n(1 / k), "upside-down", ("Налалт нь босоо өөрчлөлтийг хэвтээ өөрчлөлтөд хуваасан тоо.", "The slope is the vertical change divided by the horizontal change.")), (n(b), "misread", ("Энэ нь шүргэгч $y$ тэнхлэгийг огтлох тоо.", "That is where the tangent meets the $y$-axis."))],
             (f"$f'({a})$ нь шүргэгчийн налалт. Шүргэгч ${pt(a, y)}$ ба ${pt(a+q, y+k*q)}$ цэгийг дайрна: ${F(rat(y+k*q) + ' - ' + par(y), f'{a+q} - {a}')} = {rat(k)}$.", f"$f'({a})$ is the slope of the tangent. It passes through ${pt(a, y)}$ and ${pt(a+q, y+k*q)}$: ${F(rat(y+k*q) + ' - ' + par(y), f'{a+q} - {a}')} = {rat(k)}$."),
             ("Тасархай шулуун дээр хоёр торны цэг олоорой.", "Find two grid points on the dashed line."), [dk(ps(c), S(k), a), f"Eq({S(k)}*{a}+({S(b)}), {S(y)})"],
             fig=plane(paths=curve(lambda t: float(ev(c, Q(t).limit_denominator(1000))), (-6, 6), (-6, 6)), lines=[(k, b, None, True)], points=[(float(a), float(y))]))


@A.kind("reverse", 2, [("(h - 2)^3 + 8", "x^3", -2, "(h-2)**3+8", "x**3", (-8, 8)), ("\\sqrt{16 + h} - 4", "\\sqrt{x}", 16, "sqrt(16+h)-4", "sqrt(x)", (4, -4)), ("\\frac{1}{5 + h} - \\frac{1}{5}", "\\frac{1}{x}", 5, "1/(5+h)-Rational(1,5)", "1/x", (Q(1, 5), Q(-1, 5)))])
def _(t, f, a, st, sf, o):
    top = f"\\frac{{{t}}}{{h}}"
    return P(f"$f(x) = {f}$ бол ${lm(0, top, x='h')}$ хязгаар $f'(a)$-тай тэнцүү. $a$-г олоорой.", f"If $f(x) = {f}$, then ${lm(0, top, x='h')}$ equals $f'(a)$. Find $a$.",
             n(a), [(n(o[0]), "height", (f"Энэ нь $f(a)$ утга. $a$ нь $f$-д орсон тоо.", f"That is the value $f(a)$. $a$ is the number that goes into $f$.")), (n(o[1]), "arith", ("Энэ нь хүртвэрт нэмсэн тоо. $f(a + h)$ хэсгийг хараарай.", "That is the number added in the numerator. Look at the part $f(a + h)$.")), (n(-a), "sign", ("$f(a + h)$ дотор $h$-тэй хамт ямар тоо байна вэ?", "What number stands with $h$ inside $f(a + h)$?"))],
             (f"Хүртвэр $f(a + h) - f(a)$ хэлбэртэй. $h$-тэй хэсгээс $a = {a}$, мөн $f({a}) = {rat(o[0])}$.", f"The numerator has the form $f(a + h) - f(a)$. The part with $h$ gives $a = {a}$, and $f({a}) = {rat(o[0])}$."),
             ("Хүртвэрийг $f(a + h) - f(a)$ хэлбэртэй харьцуулаарай.", "Compare the numerator with $f(a + h) - f(a)$."), [f"Eq(simplify(({sf}).subs(x, {a}+h) - ({sf}).subs(x, {a}) - ({st})), 0)"])


EST = [("Усны савнаас ус гоожиж байна. $t$ минутын дараа саванд $V(t)$ литр ус байна. $V(10) = 240$, $V'(10) = -6$. $V(10.5)$-ыг ойролцоогоор олоорой.", "Water is leaking from a tank. After $t$ minutes it holds $V(t)$ litres. $V(10) = 240$ and $V'(10) = -6$. Estimate $V(10.5)$.", 240, -6, Q(1, 2)),
       ("Өглөөний $t$ цагт агаарын температур $T(t)$ градус. $T(8) = 15$, $T'(8) = 2.4$. $T(8.5)$-ыг ойролцоогоор олоорой.", "At $t$ o'clock in the morning the air temperature is $T(t)$ degrees. $T(8) = 15$ and $T'(8) = 2.4$. Estimate $T(8.5)$.", 15, Q(12, 5), Q(1, 2)),
       ("Дугуйчин $t$ минутын дотор $s(t)$ метр явжээ. $s(3) = 900$, $s'(3) = 320$. $s(3.25)$-ыг ойролцоогоор олоорой.", "A cyclist rides $s(t)$ metres in $t$ minutes. $s(3) = 900$ and $s'(3) = 320$. Estimate $s(3.25)$.", 900, 320, Q(1, 4))]


@A.kind("modelling", 2, [0, 1, 2])
def _(i):
    mn, en, v, r, d = EST[i]
    a = v + r * d
    N = lambda t: f"${dec(t)}$"
    return P(mn, en, N(a), [(N(v + r), "arith", (f"Бүтэн нэгж хугацааны өөрчлөлтийг нэмжээ. Энд хугацаа ${dec(d)}$ нэгжээр өөрчлөгдсөн.", f"That adds the change for a whole unit of time. Here the time changes by ${dec(d)}$.")), (N(v - r * d), "sign", ("Уламжлалын тэмдэг өсөж байна уу, буурч байна уу гэдгийг заана.", "The sign of the derivative tells whether the quantity grows or falls.")), (N(r * d), "arith", ("Энэ нь зөвхөн өөрчлөлт. Эхний утгад нэмнэ.", "That is only the change. Add it to the starting value."))],
             (f"Богино хугацаанд өөрчлөлт ойролцоогоор ${dec(r)} \\cdot {dec(d)} = {dec(r*d)}$. ${dec(v)} {'-' if r < 0 else '+'} {dec(abs(r*d))} = {dec(a)}$.", f"Over a short time the change is about ${dec(r)} \\cdot {dec(d)} = {dec(r*d)}$. ${dec(v)} {'-' if r < 0 else '+'} {dec(abs(r*d))} = {dec(a)}$."),
             ("Уламжлалыг хугацааны өөрчлөлтөөр үржүүлээрэй.", "Multiply the derivative by the change in time."), [f"Eq({v}+{S(r)}*{S(d)}, {S(a)})"])


OR = [([Q(1, 2), 0, -4], (2, -2, 0)), ([Q(-1, 4), 0, 4], (0, 4, -2)), ([Q(1, 8), 0, -1, 0], (0, -4, 2))]


@A.kind("figure", 2, [0, 1, 2])
def _(i):
    c, xs = OR[i]
    k = [ev(dc(c), x) for x in xs]
    d = dict(zip("abc", k))
    o = sorted("abc", key=lambda t: d[t])
    J = lambda s: f"${' < '.join(s)}$"
    return P("$A$, $B$, $C$ цэгүүд $y = f(x)$ муруй дээр байна. $a$, $b$, $c$ нь муруйн $A$, $B$, $C$ цэг дээрх харгалзах налалт. $a$, $b$, $c$-г $<$ тэмдгээр өсөх дарааллаар бичээрэй.", "The points $A$, $B$, $C$ are on the curve $y = f(x)$. Let $a$, $b$, $c$ be the slopes of the curve at $A$, $B$, $C$, in that order. Write $a$, $b$, $c$ in increasing order with $<$ signs.",
             J(o), [(J(o[::-1]), "order", ("Буурах дарааллаар бичжээ.", "That is the decreasing order.")), (J([o[1], o[0], o[2]]), "order"), (J([o[0], o[2], o[1]]), "order", ("Хамгийн эгц өгсөж буй цэг хамгийн сүүлд байх ёстой.", "The point where the curve climbs most steeply should come last."))],
             ("Муруй " + ", ".join(f"${t.upper()}$ цэгт {'өгсөж' if d[t] > 0 else 'уруудаж' if d[t] < 0 else 'хэвтээ'}" for t in o) + " байна. " + (f"${o[2].upper()}$ цэгт илүү эгц өгсөнө. " if sum(bool(v > 0) for v in k) > 1 else "") + f"Иймд {J(o)}.", "The curve is " + ", ".join(f"{'rising' if d[t] > 0 else 'falling' if d[t] < 0 else 'level'} at ${t.upper()}$" for t in o) + (f", and it climbs more steeply at ${o[2].upper()}$" if sum(bool(v > 0) for v in k) > 1 else "") + f". So {J(o)}."),
             ("Өндрийг биш, цэг бүр дээр муруй өгсөж уруудаж байгааг хараарай.", "Look at how the curve rises or falls at each point, not at the heights."), [f"Eq({ps(dc(c))}.subs(x, {x}), {S(v)})" for x, v in zip(xs, k)],
             fig=plane(paths=curve(lambda t: float(ev(c, Q(t).limit_denominator(1000))), (-6, 6), (-6, 6)), points=[(float(x), float(ev(c, x)), t) for x, t in zip(xs, "ABC")]))


@A.kind("figure", 3, [[(-5, -2), (-2, 4), (1, 1), (5, 1)], [(-5, 3), (-3, -1), (0, 2), (2, -2), (5, 1)], [(-5, -4), (0, 1), (5, -4)]])
def _(*p):
    p = p[0] if len(p) == 1 else list(p)
    k = len(p) - 2
    return P("Зурагт $f$ функцийн графикийг өгчээ. $-5 < x < 5$ завсрын хэдэн цэгт $f$ функц уламжлалгүй вэ?", "The figure shows the graph of $f$. At how many points with $-5 < x < 5$ does $f$ have no derivative?",
             n(k), [(n(k + 1), "misread", ("Хэрчмүүдийг тоолжээ. Хэрчим бүрийн дотор уламжлал бий.", "The segments were counted. Inside each segment there is a derivative.")), (n(k + 2), "misread", ("Захын хоёр цэг завсарт ороогүй.", "The two end points are not in the interval.")), ("$0$", "example", ("График тасралтгүй ч хугарсан цэгт зүүн, баруун талын налалт өөр.", "The graph is continuous, but at a corner the slopes on the left and right differ."))],
             (f"Хугарсан цэгт зүүн ба баруун талын налалт өөр тул хязгаар оршин байхгүй. Ийм ${k}$ цэг бий.", f"At a corner the slope from the left and the slope from the right differ, so the limit does not exist. The number of corners is ${k}$."),
             ("Аль цэгт муруйд ганц чиглэл өгч болохгүй вэ?", "Where does the graph not have a single direction?"), [f"Ne({S(Q(b[1]-a[1], b[0]-a[0]))}, {S(Q(c[1]-b[1], c[0]-b[0]))})" for a, b, c in zip(p, p[1:], p[2:])] + [f"Eq({len(p)}-2, {k})"], fig=gr([p]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Уламжлал функц", "The derivative as a function"),
         ("$x$ цэг дээр $f'$-ийн өндөр нь $f$-ийн налалттай тэнцүү.", "The height of $f'$ at $x$ is the slope of $f$ there."),
         ("$f$ ба $f'$-ийн хоорондох холбоог томьёо, графикаас унших.", "Read the link between $f$ and $f'$ from formulas and graphs."),
         ("Аль график өгөгдсөнийг эхлээд тогтооно: $f$ үү, $f'$ үү?", "First decide what the graph shows: $f$ or $f'$."))


@B.kind("reverse", 1, [(2, -4, 6), (-3, 6, 12), (4, 1, -11)])
def _(k, b, v):
    x = Q(v - b, k)
    return P(f"$f'(x) = {pl([k, b])}$. $f$-ийн графикийн налалт $x$-ийн ямар утганд ${v}$ байх вэ?", f"$f'(x) = {pl([k, b])}$. For what $x$ is the slope of the graph of $f$ equal to ${v}$?",
             n(x), [(n(k * v + b), "arith", (f"${v}$ тоог $x$-ийн оронд орлуулжээ. Энэ нь налалт.", f"${v}$ was put in for $x$. It is the slope.")), (n(Q(-b, k)), "arith", (f"Энэ $x$-д налалт $0$ байна, ${v}$ биш.", f"At this $x$ the slope is $0$, not ${v}$.")), (n(Q(v + b, k)), "sign")],
             (f"${pl([k, b])} = {v}$, эндээс $x = {x}$.", f"${pl([k, b])} = {v}$, so $x = {x}$."),
             (f"$f'(x)$-ийг ${v}$ тоотой тэнцүүлээрэй.", f"Set $f'(x)$ equal to ${v}$."), [f"Eq(({k})*({x})+({b}), {v})"])


@B.kind("figure", 1, [([(-5, -5), (-2, 4), (4, 1)], -3, 2), ([(-4, 4), (0, -4), (3, -1)], -1, 2), ([(-6, 1), (-3, 1), (1, -3), (4, 3)], -1, 3)])
def _(p, a, b):
    u, v = sl(p, a), sl(p, b)
    return P(f"Зурагт $y = f(x)$ графикийг өгчээ. $f'({a}) + f'({b})$ нийлбэрийг олоорой.", f"The figure shows the graph of $y = f(x)$. Find $f'({a}) + f'({b})$.",
             n(u + v), [(n(at(p, a) + at(p, b)), "height", (f"Энэ нь $f({a}) + f({b})$, өндрүүдийн нийлбэр.", f"That is $f({a}) + f({b})$, a sum of heights.")), (n(u - v), "arith", ("Хоёр налалтыг хасжээ. Нэмэх ёстой.", "The slopes were subtracted. They should be added.")), (n(v), "arith", (f"Энэ нь зөвхөн $f'({b})$.", f"That is only $f'({b})$.")), (n(u), "arith", (f"Энэ нь зөвхөн $f'({a})$.", f"That is only $f'({a})$."))],
             (f"$x = {a}$ дээрх хэрчмийн налалт ${rat(u)}$, $x = {b}$ дээрхийнх ${rat(v)}$. Нийлбэр ${rat(u)} {sg(v)} = {rat(u+v)}$.", f"The segment over $x = {a}$ has slope ${rat(u)}$, the one over $x = {b}$ has slope ${rat(v)}$. The sum is ${rat(u)} {sg(v)} = {rat(u+v)}$."),
             ("Шулуун хэрчмийн уламжлал нь түүний налалт.", "The derivative on a straight piece is its slope."), [f"Eq({S(u)}+({S(v)}), {S(u+v)})"], fig=gr([p]))


@B.kind("figure", 2, [(1, -2, 2), (-2, 1, 3), (Q(1, 2), 1, 3)])
def _(k, b, v):
    x = (v - b) / Q(k)
    w = Q(k) * v + b
    return P(f"Зурагт $f$-ийн биш, $f'$-ийн графикийг өгчээ. $f$ функцийн графикийн налалт $x$-ийн ямар утганд ${v}$ байх вэ?", f"The figure shows the graph of $f'$, not of $f$. For what $x$ does the graph of $f$ have slope ${v}$?",
             n(x), [(n(w), "misread", (f"$x = {v}$ дээрх $f'$-ийн утгыг уншжээ. ${v}$ нь $y$ тэнхлэг дээр байна.", f"The value of $f'$ at $x = {v}$ was read. Here ${v}$ is on the $y$-axis.")), (n(k), "height", ("Энэ нь $f'$-ийн графикийн өөрийнх нь налалт.", "That is the slope of the graph of $f'$ itself.")), (n(-b / Q(k)), "misread", ("Энэ $x$-д $f'$ тэг байна.", "At this $x$, $f'$ is zero."))],
             (f"$f$-ийн налалт нь $f'$-ийн өндөр. График ${pt(x, v)}$ цэгийг дайрах тул $f'({rat(x)}) = {v}$.", f"The slope of $f$ is the height of $f'$. The graph passes through ${pt(x, v)}$, so $f'({rat(x)}) = {v}$."),
             (f"$f'$-ийн график дээр ${v}$ өндөртэй цэгийг олоорой.", f"Find the point at height ${v}$ on the graph of $f'$."), [f"Eq({S(k)}*({S(x)})+({b}), {v})"], fig=plane(lines=[(k, b)]))


CUB = [Q(1, 8), 0, Q(-3, 2), 0]
QN = [("$f(x) > 0$ ба $f'(x) < 0$", "$f(x) > 0$ and $f'(x) < 0$", -1, "BADC"), ("$f(x) < 0$ ба $f'(x) > 0$", "$f(x) < 0$ and $f'(x) > 0$", 3, "CDAB"), ("$f(x) < 0$ ба $f'(x) < 0$", "$f(x) < 0$ and $f'(x) < 0$", 1, "ACDB")]


@B.kind("figure", 2, [0, 1, 2])
def _(i):
    mn, en, x0, nm = QN[i]
    xs = [-3, -1, 1, 3]
    f, d = (lambda x: ev(CUB, x)), (lambda x: ev(dc(CUB), x))
    side = lambda v, k: (("эерэг", "positive"), ("сөрөг", "negative"))[int(bool(v < 0))][k]
    r = xs.index(x0)
    return P(f"Зурагт $y = f(x)$ графикийг өгчээ. {mn} байх цэгийн нэрийг бичээрэй.", f"The figure shows the graph of $y = f(x)$. Name the point at which {en}.",
             f"${nm[r]}$", [(f"${nm[j]}$", "height", (f"${nm[j]}$ цэгт $f(x)$ {side(f(xs[j]), 0)}, $f'(x)$ {side(d(xs[j]), 0)}.", f"At ${nm[j]}$, $f(x)$ is {side(f(xs[j]), 1)} and $f'(x)$ is {side(d(xs[j]), 1)}.")) for j in range(4) if j != r],
             (f"${nm[r]}$ цэг $x$ тэнхлэгээс {'дээш' if f(x0) > 0 else 'доош'} байрлаж, тэнд муруй {'өгсөж' if d(x0) > 0 else 'уруудаж'} байна.", f"${nm[r]}$ is {'above' if f(x0) > 0 else 'below'} the $x$-axis, and the curve is {'rising' if d(x0) > 0 else 'falling'} there."),
             ("$f(x)$-ийн тэмдгийг өндрөөс, $f'(x)$-ийн тэмдгийг налалтаас уншаарай.", "Read the sign of $f(x)$ from the height and the sign of $f'(x)$ from the slope."), [f"{ps(CUB)}.subs(x, {x0}) {'>' if f(x0) > 0 else '<'} 0", f"{ps(dc(CUB))}.subs(x, {x0}) {'>' if d(x0) > 0 else '<'} 0"],
             fig=plane(y=(-4, 4), paths=curve(lambda t: (t ** 3 - 12 * t) / 8, (-6, 6), (-4, 4), n=120), points=[(float(x), float(f(x)), nm[j]) for j, x in enumerate(xs)]))


@B.kind("reverse", 3, [("4xh + 2h^2 - h", "4x - 1", "4*x-1", "4*x*h+2*h**2-h", ["4x + 1", "4x", "4x + 2h - 1"]), ("3x^2h + 3xh^2 + h^3 + 5h", "3x^2 + 5", "3*x**2+5", "3*x**2*h+3*x*h**2+h**3+5*h", ["3x^2", "3x^2 + 3x + 5", "3x^2 + 3xh + h^2 + 5"]), ("6h - 2xh - h^2", "6 - 2x", "6-2*x", "6*h-2*x*h-h**2", ["6 + 2x", "-2x", "6 - 2x - h"])])
def _(t, r, sr, st, bad):
    ms = [("arith", ("Хуваасны дараа $h$ агуулаагүй гишүүн бүр үлдэнэ. Нэг гишүүн алдагдсан эсвэл тэмдэг нь солигджээ.", "After dividing, every term without $h$ stays. One term was lost or its sign changed.")),
          ("arith", ("Хуваасны дараа $h$ агуулаагүй гишүүн бүр үлдэж, $h$-тэй нь $0$ болно. Дахин шалгаарай.", "After dividing, every term without $h$ stays and every term with $h$ goes to $0$. Check again.")), ("arith", ("$h \\to 0$ гэж хязгаарт шилжээгүй байна.", "The limit as $h \\to 0$ was not taken."))]
    return P(f"$f(x + h) - f(x) = {t}$ бол $f'(x)$-ийг олоорой.", f"$f(x + h) - f(x) = {t}$. Find $f'(x)$.",
             fx(r), [(fx(b), *w) for b, w in zip(bad, ms)],
             (f"$h$-д хуваагаад $h \\to 0$ гэж авбал $h$ агуулсан гишүүд алга болж, ${r}$ үлдэнэ.", f"Divide by $h$ and let $h \\to 0$. The terms that still contain $h$ vanish and ${r}$ is left."),
             ("Уламжлалын тодорхойлолтод $f(x + h) - f(x)$ хаана байдгийг санаарай.", "Where does $f(x + h) - f(x)$ stand in the definition of the derivative?"), [f"Eq(simplify(limit(({st})/h, h, 0) - ({sr})), 0)"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Зэрэгт функцийн дүрэм", "The power rule"),
         ("$(x^n)' = nx^{n-1}$, тогтмолын уламжлал $0$.", "$(x^n)' = nx^{n-1}$, and the derivative of a constant is $0$."),
         ("Зэрэг, олон гишүүнт, язгуур, бутархайн уламжлалыг олж, буцааж хэрэглэх.", "Differentiate powers, polynomials, roots and fractions, and use the rule backwards."),
         ("Язгуур, бутархайг эхлээд $x$-ийн зэрэг болгож бичнэ.", "Write roots and fractions as powers of $x$ first."))


@C.kind("stripped-drill", 1, [("\\frac{6}{x^2\\sqrt{x}}", "6x^{-\\frac{5}{2}}", "6*x**Rational(-5,2)", "6/(x**2*sqrt(x))", [("6x^{\\frac{5}{2}}", "Хуваарьт байгаа зэргийг дээш гаргахад илтгэгчийн тэмдэг солигдоно.", "A power moved up from the denominator changes the sign of its exponent."), ("6x^{-\\frac{3}{2}}", "Хуваарьт $2$ ба $\\frac{1}{2}$ илтгэгчийг нэмнэ, хасахгүй.", "In the denominator the exponents $2$ and $\\frac{1}{2}$ are added, not subtracted."), ("6x^{-1}", "Илтгэгчийг үржүүлжээ. Нэмэх ёстой.", "The exponents were multiplied. They should be added.")]),
                               ("\\frac{3\\sqrt{x}}{x}", "3x^{-\\frac{1}{2}}", "3*x**Rational(-1,2)", "3*sqrt(x)/x", [("3x^{\\frac{1}{2}}", "$\\frac{1}{2} - 1$ сөрөг тоо гарна.", "$\\frac{1}{2} - 1$ is negative."), ("3x^{\\frac{3}{2}}", "Хуваахад илтгэгчийг хасна, нэмэхгүй.", "In a division the exponents are subtracted, not added."), ("3x^{-2}", "$\\sqrt{x} = x^{\\frac{1}{2}}$ гэдгийг хэрэглээрэй.", "Use $\\sqrt{x} = x^{\\frac{1}{2}}$.")]),
                               ("2x^3 \\cdot \\sqrt[3]{x}", "2x^{\\frac{10}{3}}", "2*x**Rational(10,3)", "2*x**3*x**Rational(1,3)", [("2x", "Илтгэгчийг үржүүлжээ. Нэмэх ёстой.", "The exponents were multiplied. They should be added."), ("2x^6", "$\\sqrt[3]{x} = x^{\\frac{1}{3}}$, харин $x^3$ биш.", "$\\sqrt[3]{x}$ is $x^{\\frac{1}{3}}$, not $x^3$."), ("2x^{\\frac{8}{3}}", "Үржүүлэхэд илтгэгчийг нэмнэ, хасахгүй.", "In a product the exponents are added, not subtracted.")])])
def _(t, r, sr, st, bad):
    return P(f"$x > 0$ үед ${t}$ илэрхийллийг $kx^n$ хэлбэрээр бичээрэй. Уламжлалыг олох шаардлагагүй.", f"For $x > 0$ write ${t}$ in the form $kx^n$. Do not differentiate.",
             f"${r}$", [(f"${b}$", "arith", (mn, en)) for b, mn, en in bad],
             (f"$\\sqrt{{x}} = x^{{\\frac{{1}}{{2}}}}$ гэж бичээд илтгэгчүүдийг нэгтгэнэ: ${r}$." if "[3]" not in t else f"$\\sqrt[3]{{x}} = x^{{\\frac{{1}}{{3}}}}$ гэж бичээд илтгэгчүүдийг нэгтгэнэ: ${r}$.", f"Write $\\sqrt{{x}} = x^{{\\frac{{1}}{{2}}}}$ and combine the exponents: ${r}$." if "[3]" not in t else f"Write $\\sqrt[3]{{x}} = x^{{\\frac{{1}}{{3}}}}$ and combine the exponents: ${r}$."),
             ("Язгуурыг бутархай илтгэгчтэй зэргээр бичээрэй.", "Write the root as a power with a fractional exponent."), [f"Eq(simplify(({st}).subs(x, 64) - ({sr}).subs(x, 64)), 0)"])


@C.kind("direct", 1, [[2, -5, 4, -9], [-1, 0, 6, 0, 7], [4, 3, 0, -8]])
def _(*c):
    c = list(c[0]) if len(c) == 1 else list(c)
    d = dc(c)
    k = len(c) - 1
    low = [Q(a) * (k - i) for i, a in enumerate(c[:-1])] + [Q(0)]
    return P(f"$f(x) = {pl(c)}$ бол $f'(x)$-ийг олоорой.", f"$f(x) = {pl(c)}$. Find $f'(x)$.",
             fx(pl(d)), [(fx(pl(d[:-1] + [d[-1] + c[-1]])), "constant-stays"), (fx(pl(low)), "not-lowered"), (fx(pl(c[:-1])), "no-factor")],
             (f"Гишүүн бүрийг тусад нь дифференциалчилна, ${rat(c[-1])}$ алга болно: $f'(x) = {pl(d)}$.", f"Differentiate term by term and ${rat(c[-1])}$ disappears: $f'(x) = {pl(d)}$."),
             ("Илтгэгчээр үржүүлээд, илтгэгчийг нэгээр багасгаарай.", "Multiply by the exponent, then lower the exponent by one."), [dk(ps(c), ps(d))])


@C.kind("direct", 2, [("4\\sqrt{x} - \\frac{8}{x}", "4*sqrt(x)-8/x", 4, "\\frac{2}{\\sqrt{x}} + \\frac{8}{x^2}", [(Q(1, 2), "$\\left(-\\frac{8}{x}\\right)' = \\frac{8}{x^2}$. Тэмдгийг алджээ.", "$\\left(-\\frac{8}{x}\\right)' = \\frac{8}{x^2}$. The sign was lost."), (Q(5, 2), "$(\\sqrt{x})' = \\frac{1}{2\\sqrt{x}}$. $2$-ыг мартжээ.", "$(\\sqrt{x})' = \\frac{1}{2\\sqrt{x}}$. The $2$ was forgotten."), (6, "Энэ нь $f(4)$ утга.", "That is the value $f(4)$.")]),
                      ("6\\sqrt{x} + \\frac{9}{x}", "6*sqrt(x)+9/x", 9, "\\frac{3}{\\sqrt{x}} - \\frac{9}{x^2}", [(Q(10, 9), "$\\left(\\frac{9}{x}\\right)' = -\\frac{9}{x^2}$. Тэмдгийг алджээ.", "$\\left(\\frac{9}{x}\\right)' = -\\frac{9}{x^2}$. The sign was lost."), (Q(17, 9), "$(\\sqrt{x})' = \\frac{1}{2\\sqrt{x}}$. $2$-ыг мартжээ.", "$(\\sqrt{x})' = \\frac{1}{2\\sqrt{x}}$. The $2$ was forgotten."), (19, "Энэ нь $f(9)$ утга.", "That is the value $f(9)$.")]),
                      ("\\frac{16}{x^2} + 4\\sqrt{x}", "16/x**2+4*sqrt(x)", 4, "-\\frac{32}{x^3} + \\frac{2}{\\sqrt{x}}", [(Q(3, 2), "$\\left(\\frac{16}{x^2}\\right)' = -\\frac{32}{x^3}$. Тэмдгийг алджээ.", "$\\left(\\frac{16}{x^2}\\right)' = -\\frac{32}{x^3}$. The sign was lost."), (Q(3, 4), "$x^{-2}$-ийн $-2$ илтгэгчээр үржүүлэхэд $2$-ыг мартжээ.", "The exponent of $x^{-2}$ is $-2$. The factor $2$ was forgotten."), (9, "Энэ нь $f(4)$ утга.", "That is the value $f(4)$.")])])
def _(t, s, a, d, bad):
    v = Q(sp.diff(sp.sympify(s)).subs("x", a))
    return P(f"$f(x) = {t}$ бол $f'({a})${ac(a)} олоорой.", f"$f(x) = {t}$. Find $f'({a})$.",
             n(v), [(n(b), "arith", (mn, en)) for b, mn, en in bad],
             (f"$f'(x) = {d}$. $f'({a}) = {rat(v)}$.",) * 2,
             ("$\\sqrt{x}$ ба бутархайг $x$-ийн зэргээр бичээрэй.", "Write $\\sqrt{x}$ and the fraction as powers of $x$."), [dk(s, S(v), a)])


@C.kind("multi-step", 2, [("\\frac{x^4 - 6x^2}{2x}", "(x**4-6*x**2)/(2*x)", "\\frac{1}{2}x^3 - 3x", "\\frac{3}{2}x^2 - 3", "3*x**2/2-3", ["2x^3 - 6x", "\\frac{1}{2}x^2 - 3", "\\frac{3}{2}x^2 - 3x"]),
                          ("\\frac{x^5 + 4x^3}{x^2}", "(x**5+4*x**3)/x**2", "x^3 + 4x", "3x^2 + 4", "3*x**2+4", ["\\frac{5x^4 + 12x^2}{2x}", "x^2 + 4", "3x^2 + 4x"]),
                          ("\\frac{6x^3 - x}{3x}", "(6*x**3-x)/(3*x)", "2x^2 - \\frac{1}{3}", "4x", "4*x", ["\\frac{18x^2 - 1}{3}", "2x", "4x - \\frac{1}{3}"])])
def _(t, s, sm, d, sd, bad):
    return P(f"$f(x) = {t}$ функцийг эхлээд хялбарчилж, дараа нь $f'(x)$-ийг олоорой.", f"Simplify $f(x) = {t}$ first, then find $f'(x)$.",
             fx(d), [(fx(bad[0]), "split-quotient"), (fx(bad[1]), "no-factor"), (fx(bad[2]), "not-lowered" if "\\frac{1}{3}" not in bad[2] else "constant-stays", ("Сүүлийн гишүүний уламжлалыг олоогүй байна.", "The last term was not differentiated."))],
             (f"$x \\ne 0$ үед $f(x) = {sm}$, эндээс $f'(x) = {d}$.", f"For $x \\ne 0$, $f(x) = {sm}$, so $f'(x) = {d}$."),
             ("Хүртвэрийн гишүүн бүрийг хуваарьт хуваагаарай.", "Divide each term of the numerator by the denominator."), [dk(s, sd)])


@C.kind("reverse", 2, [(2, 4), (-1, 9), (3, -3)])
def _(a, v):
    k = Q(v - 3 * a * a, 2 * a)
    return P(f"$f(x) = x^3 + kx^2$, $f'({a}) = {v}$ бол $k$-г олоорой.", f"$f(x) = x^3 + kx^2$ and $f'({a}) = {v}$. Find $k$.",
             n(k), [(n(Q(v - a ** 3, a * a)), "height", (f"$f({a}) = {v}$ гэж авчээ. Өгсөн нь уламжлалын утга.", f"That uses $f({a}) = {v}$, but the given value belongs to the derivative.")), (n(-k), "sign"), (n(v - 3 * a * a), "arith", (f"$k$-гийн коэффициент ${2*a}$ тоонд хуваахаа мартжээ.", f"It was not divided by ${2*a}$, the coefficient of $k$."))],
             (f"$f'(x) = 3x^2 + 2kx$. ${3*a*a} {'-' if a < 0 else '+'} {abs(2*a)}k = {v}$, эндээс $k = {k}$.", f"$f'(x) = 3x^2 + 2kx$. ${3*a*a} {'-' if a < 0 else '+'} {abs(2*a)}k = {v}$, so $k = {k}$."),
             ("Эхлээд дифференциалчлаад, дараа нь орлуулаарай.", "Differentiate first, substitute second."), [dk(f"x**3+({k})*x**2", v, a)])


@C.kind("reverse", 3, [(3, -1, 2), (-2, 5, 1), (1, 4, -3)])
def _(a, b, p):
    u, v = a * p * p + b * p, 2 * a * p + b
    eq = lambda x, y: f"{'' if x == 1 else '-' if x == -1 else x}a {'-' if y < 0 else '+'} {'' if abs(y) == 1 else abs(y)}b"
    return P(f"$f(x) = ax^2 + bx$, $f({p}) = {u}$, $f'({p}) = {v}$. $(a,\\ b)$ хосыг олоорой.", f"$f(x) = ax^2 + bx$, $f({p}) = {u}$ and $f'({p}) = {v}$. Find the pair $(a,\\ b)$.",
             pr(a, b), [(pr(a, -b), "sign", ("$b$-гийн тэмдгийг алджээ. Хоёр нөхцөлөөр шалгаарай.", "The sign of $b$ was lost. Check both conditions.")), (pr(a, v), "arith", (f"${v}$ нь $f'({p})$ утга, $b$ биш.", f"${v}$ is the value $f'({p})$, not $b$.")), (pr(2 * a, b), "arith", ("$x$-ийн өмнөх коэффициент $2a$-г $a$ гэж авчээ.", "The coefficient $2a$ was taken for $a$."))],
             (f"${eq(p*p, p)} = {u}$ ба ${eq(2*p, 1)} = {v}$. Систем бодоход $a = {a}$, $b = {b}$.", f"${eq(p*p, p)} = {u}$ and ${eq(2*p, 1)} = {v}$. Solving the system gives $a = {a}$, $b = {b}$."),
             ("Нэг тэгшитгэлийг $f$-ээс, нөгөөг $f'$-ээс бичээрэй.", "Write one equation from $f$ and one from $f'$."), [f"Eq(({a})*({p})**2+({b})*({p}), {u})", dk(f"({a})*x**2+({b})*x", v, p)])


@C.kind("compare", 3, [("x^3", "x**3", "6x^2", "6*x**2", (0, 4), "3x^2 = 12x"), ("x^3 - 2x", "x**3-2*x", "10x + 1", "10*x+1", (-2, 2), "3x^2 - 2 = 10"), ("2x^3", "2*x**3", "3x^2 + 36x", "3*x**2+36*x", (-2, 3), "6x^2 = 6x + 36")])
def _(f, sf, g, sg_, r, w):
    T = lambda *v: "$" + ",\\ ".join(f"x = {u}" for u in v) + "$"
    return P(f"$f(x) = {f}$, $g(x) = {g}$. Хоёр графикийн налалт тэнцүү байх бүх $x$-ийг олоорой.", f"$f(x) = {f}$ and $g(x) = {g}$. Find every $x$ at which the two graphs have equal slopes.",
             T(*r), [(T(r[1]), "one-of-two"), (T(r[0]), "one-of-two"), (T(-4, 4), "arith", ("$x^2$-ийн утгыг $x$ гэж авчээ.", "The value of $x^2$ was taken for $x$.")) if r == (-2, 2) else (T(-r[1], -r[0]), "sign")],
             (f"$f'(x) = g'(x)$: ${w}$, эндээс $x = {r[0]}$ эсвэл $x = {r[1]}$.", f"$f'(x) = g'(x)$: ${w}$, so $x = {r[0]}$ or $x = {r[1]}$."),
             ("$f(x) = g(x)$ биш, $f'(x) = g'(x)$ тэгшитгэлийг бодоорой.", "Solve $f'(x) = g'(x)$, not $f(x) = g(x)$."), [f"Eq(diff({sf}, x).subs(x, {u}), diff({sg_}, x).subs(x, {u}))" for u in r])


@C.kind("figure", 3, [(1, -3, Q(1, 2), 2), (-2, 4, -1, 1), (2, -4, 1, 1)])
def _(h, k, a, d):
    a = Q(a)
    e = lambda u, w: fx(pl([u, w]))
    c = [a, -2 * a * h, a * h * h + k]
    return P("Зурагт $f(x) = ax^2 + bx + c$ параболыг өгчээ. Орой ба өөр нэг цэгийг тэмдэглэв. $f'(x)$-ийг олоорой.", "The figure shows the parabola $f(x) = ax^2 + bx + c$ with its vertex and one more point marked. Find $f'(x)$.",
             e(2 * a, -2 * a * h), [(e(2 * a, 2 * a * h), "sign", ("Оройд уламжлал тэг байх ёстой. Шалгаарай.", "The derivative must be zero at the vertex. Check.")), (e(a, -a * h), "no-factor", ("Квадратын илтгэгч $2$-оор үржүүлэхээ мартжээ.", "The exponent $2$ of the square was not brought down.")), (e(2 * a, -2 * a * h + k), "constant-stays")],
             (f"$f(x) = {'' if a == 1 else '-' if a == -1 else rat(a)}({bx(h)})^2 {sg(k)} = {pl(c)}$. Иймд $f'(x) = {pl([2*a, -2*a*h])}$.", f"$f(x) = {'' if a == 1 else '-' if a == -1 else rat(a)}({bx(h)})^2 {sg(k)} = {pl(c)}$. So $f'(x) = {pl([2*a, -2*a*h])}$."),
             ("Параболыг оройгоор нь бичиж, хаалтыг задлаарай.", "Write the parabola from its vertex and expand."), [dk(ps(c), ps([2 * a, -2 * a * h])), f"Eq({ps(c)}.subs(x, {h+d}), {S(k + a*d*d)})"],
             fig=plane(paths=curve(lambda t: float(a) * (t - h) ** 2 + k, (-6, 6), (-6, 6), n=120), points=[(float(h), float(k)), (float(h + d), float(k + a * d * d))]))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Үржвэр ба ногдворын дүрэм", "Product and quotient rules"),
         ("$(fg)' = f'g + fg'$, $\\left(\\frac{f}{g}\\right)' = \\frac{f'g - fg'}{g^2}$.",) * 2,
         ("Үржвэр ба ногдворын уламжлалыг томьёо, хүснэгт, график, өгүүлбэрт хэрэглэх.", "Use the product and quotient rules with formulas, tables, graphs and stories."),
         ("Үржигдэхүүн бүр ээлжлэн дифференциалчлагдана. Ногдворт дараалал чухал.", "Each factor takes its turn. In a quotient the order matters."))


@D.kind("direct", 1, [([1, 0, 1], [2, -3]), ([1, 0, -2], [3, 1]), ([1, 0, 0, 1], [1, -4])])
def _(f, g):
    df, dg = dc(f), dc(g)
    s = lambda a, b: [Q(0)] * (max(len(a), len(b)) - len(a)) + list(a)
    u, v = mul(df, g), mul(f, dg)
    r = [x + y for x, y in zip(s(u, v), s(v, u))]
    w = [x - y for x, y in zip(s(u, v), s(v, u))]
    return P(f"$y = ({pl(f)})({pl(g)})$ бол $y'$-ийг олж, олон гишүүнт хэлбэрээр хялбарчлаарай.", f"$y = ({pl(f)})({pl(g)})$. Find $y'$ and simplify it to a polynomial.",
             fx(pl(r), "y'"), [(fx(pl(mul(df, dg)), "y'"), "split-product"), (fx(pl(u), "y'"), "half-product"), (fx(pl(w), "y'"), "sign", ("Үржвэрийн дүрэмд хоёр нэмэгдэхүүнийг нэмнэ, хасахгүй.", "In the product rule the two terms are added, not subtracted."))],
             (f"$y' = {pl(df) if len(df) and sum(x != 0 for x in df) == 1 else '(' + pl(df) + ')'}({pl(g)}) + ({pl(f)}){'' if dg == [1] else ' ' + chr(92) + 'cdot ' + pl(dg)} = {pl(r)}$.",) * 2,
             ("Эхний хаалтын уламжлал ба хоёр дахь хаалт, дараа нь эсрэгээр.", "The derivative of the first bracket times the second, then the other way round."), [dk(f"{ps(f)}*{ps(g)}", ps(r))])


@D.kind("figure", 2, [(1, "p", [(3, -2, 5, 4), (2, 1, -1, 3)]), (2, "q", [(1, 4, 2, 5), (6, 2, 1, -3)]), (2, "p", [(5, 1, 0, 2), (-4, 3, 6, -1)])])
def _(x, op, rows):
    f, g, d, e = rows[x - 1]
    t = table(["$x$", "$f(x)$", "$g(x)$", "$f'(x)$", "$g'(x)$"], [[n(i + 1), *map(n, r)] for i, r in enumerate(rows)])
    if op == "p":
        r = Q(d * g + f * e)
        nm = "h(x) = f(x)g(x)"
        w = [(n(d * e), "split-product"), (n(d * g), "half-product"), (n(d * g - f * e), "sign", ("Үржвэрийн дүрэмд хоёр нэмэгдэхүүнийг нэмнэ.", "In the product rule the two terms are added.")), (n(f * e), "half-product")]
        why = f"$h'({x}) = {d} \\cdot {par(g)} + {par(f)} \\cdot {par(e)} = {rat(r)}$."
    else:
        r = Q(d * g - f * e, g * g)
        nm = "h(x) = \\frac{f(x)}{g(x)}"
        w = [(n(-r), "quotient-order"), (n(Q(d, e)), "split-quotient"), (n(d * g - f * e), "no-square", ("$(g(x))^2$-д хуваахаа мартжээ.", "It was not divided by $(g(x))^2$."))]
        why = f"$h'({x}) = \\frac{{{d} \\cdot {par(g)} - {par(f)} \\cdot {par(e)}}}{{{par(g)}^2}} = {rat(r)}$."
    return P(f"${nm}$. Хүснэгтийг ашиглан $h'({x})${ac(x)} олоорой.{t}", f"${nm}$. Use the table to find $h'({x})$.{t}",
             n(r), w, (why, why), ("Дүрмийг эхлээд үсгээр бичээд, дараа нь тоог орлуулаарай.", "Write the rule with letters first, then put in the numbers."), [f"Eq(({d}*({g}) {'+' if op == 'p' else '-'} ({f})*({e})){'' if op == 'p' else f'/Rational({g*g})'}, {S(r)})"])


@D.kind("direct", 2, [("x", "x^2 + 1", "\\frac{1 - x^2}{(x^2 + 1)^2}", "x/(x**2+1)", "(1-x**2)/(x**2+1)**2", "1 \\cdot (x^2 + 1) - x \\cdot 2x", ["\\frac{x^2 - 1}{(x^2 + 1)^2}", "\\frac{1}{2x}", "\\frac{1 - x^2}{x^2 + 1}"]),
                       ("2x - 1", "x + 3", "\\frac{7}{(x + 3)^2}", "(2*x-1)/(x+3)", "7/(x+3)**2", "2(x + 3) - (2x - 1) \\cdot 1", ["-\\frac{7}{(x + 3)^2}", "2", "\\frac{7}{x + 3}"]),
                       ("x^2", "x - 2", "\\frac{x^2 - 4x}{(x - 2)^2}", "x**2/(x-2)", "(x**2-4*x)/(x-2)**2", "2x(x - 2) - x^2 \\cdot 1", ["\\frac{4x - x^2}{(x - 2)^2}", "2x", "\\frac{x^2 - 4x}{x - 2}"])])
def _(f, g, r, s, sr, w, bad):
    return P(f"$y = {F(f, g)}$ бол $y'$-ийг нэг бутархай хэлбэрээр, хүртвэрийг нь хялбарчилж бичээрэй.", f"$y = {F(f, g)}$. Write $y'$ as one fraction with a simplified numerator.",
             fx(r, "y'"), [(fx(b, "y'"), t) for b, t in zip(bad, ("quotient-order", "split-quotient", "no-square"))],
             (f"Хүртвэр: ${w}$. Хялбарчлаад хуваарийн квадратад хуваана: $y' = {r}$.", f"The numerator is ${w}$. Simplify it and divide by the square of the denominator: $y' = {r}$."),
             ("Хүртвэр нь $f'g - fg'$ гэсэн дараалалтай.", "The numerator is $f'g - fg'$, in that order."), [dk(s, sr)])


@D.kind("figure", 3, [(2, 1, 1, -2, 5), (0, -1, 3, Q(1, 2), 2), (-1, 2, 5, 1, -1)])
def _(a, p, b, q, c):
    p, q = Q(p), Q(q)
    f, g = p * a + b, q * a + c
    r = (p * g - f * q) / g ** 2
    return P(f"Үргэлжилсэн шулуун нь $f$-ийн, тасархай шулуун нь $g$-ийн график. $h(x) = \\frac{{f(x)}}{{g(x)}}$ бол $h'({a})${ac(a)} олоорой.", f"The solid line is the graph of $f$ and the dashed line is the graph of $g$. If $h(x) = \\frac{{f(x)}}{{g(x)}}$, find $h'({a})$.",
             n(r), [(n(-r), "quotient-order"), (n(p / q), "split-quotient"), (n(p * g - f * q), "no-square", ("Хүртвэрийг $(g(x))^2$-д хуваана.", "The numerator is divided by $(g(x))^2$.")), (n(f / g), "height", (f"Энэ нь $h({a})$ утга.", f"That is the value $h({a})$."))],
             (f"$f({a}) = {rat(f)}$, $f'({a}) = {rat(p)}$, $g({a}) = {rat(g)}$, $g'({a}) = {rat(q)}$. $h'({a}) = {F(rat(p) + ' ' + chr(92) + 'cdot ' + par(g) + ' - ' + rat(f) + ' ' + chr(92) + 'cdot ' + par(q), par(g) + '^2')} = {rat(r)}$.",) * 2,
             (f"Графикаас дөрвөн тоо уншина: $x = {a}$ дээрх хоёр өндөр, хоёр налалт.", f"Read four numbers: two heights at $x = {a}$ and two slopes."), [dk(f"({S(p)}*x+{b})/({S(q)}*x+({c}))", S(r), a)], fig=plane(lines=[(p, b), (q, c, None, True)]))


@D.kind("reverse", 3, [(2, 1, 7), (-3, 5, 1), (1, -3, -5)])
def _(d, x0, k):
    v = Q(d + k, (x0 + d) ** 2)
    s2 = (x0 + d) ** 2
    return P(f"$f(x) = {F('x - k', bx(-d))}$, $f'({x0}) = {rat(v)}$ бол $k$-г олоорой.", f"$f(x) = {F('x - k', bx(-d))}$ and $f'({x0}) = {rat(v)}$. Find $k$.",
             n(k), [(n(-k), "sign"), (n(v * s2 + d), "sign", (f"${d}$ тоог нөгөө талд гаргахад тэмдгийг нь солиогүй байна.", f"The ${d}$ kept its sign when it was moved to the other side.")), (n(v * s2), "arith", (f"Энэ нь $k {sg(d)}$ илэрхийллийн утга.", f"That is the value of $k {sg(d)}$."))],
             (f"$f'(x) = {F(f'({bx(-d)}) - (x - k)', f'({bx(-d)})^2')} = {F(f'k {sg(d)}', f'({bx(-d)})^2')}$. ${F(f'k {sg(d)}', s2)} = {rat(v)}$, $k = {k}$.",) * 2,
             ("Ногдворын дүрмээр $f'(x)$-ийг $k$-тай нь олоорой.", "Find $f'(x)$, with $k$ in it, by the quotient rule."), [dk(f"(x-({k}))/(x+({d}))", S(v), x0)])


@D.kind("multi-step", 3, [(12, 2, 3, -6), (20, 1, -4, 2), (18, 4, 6, 4)])
def _(c, a, f, d):
    g = Q(c, f)
    e = -d * g / f
    return P(f"Бүх $x$-д $f(x)g(x) = {c}$. $f({a}) = {f}$, $f'({a}) = {d}$ бол $g'({a})${ac(a)} олоорой.", f"$f(x)g(x) = {c}$ for every $x$. $f({a}) = {f}$ and $f'({a}) = {d}$. Find $g'({a})$.",
             n(e), [(n(-e), "sign"), (n(g), "height", (f"Энэ нь $g({a})$ утга.", f"That is the value $g({a})$.")), (n(Q(c, d)), "split-product", ("Үржвэрийн уламжлал $f'g'$ биш, тогтмолын уламжлал нь $0$.", "The derivative of the product is not $f'g'$, and the derivative of the constant is $0$."))],
             (f"$g({a}) = {rat(g)}$. $f'g + fg' = 0$: ${d} \\cdot {par(g)} + {par(f)}g'({a}) = 0$, эндээс $g'({a}) = {rat(e)}$.", f"$g({a}) = {rat(g)}$. $f'g + fg' = 0$: ${d} \\cdot {par(g)} + {par(f)}g'({a}) = 0$, so $g'({a}) = {rat(e)}$."),
             ("Тэнцэтгэлийн хоёр талыг дифференциалчлаарай.", "Differentiate both sides of the equality."), [f"Eq({d}*{S(g)}+({f})*{S(e)}, 0)", f"Eq(({f})*{S(g)}, {c})"])


@D.kind("modelling", 3, [(2000, 50, 300, -5), (3000, -20, 200, 4), (1500, 30, 400, -10)])
def _(p, dp, q, dq):
    r = dp * q + p * dq
    M = lambda v: f"${big(v)}$"
    w = lambda v: ("өсөж", "rising") if v > 0 else ("буурч", "falling")
    return P(f"Одоо талхны үнэ $p = {big(p)}$ төгрөг, өдөрт $q = {big(q)}$ талх зардаг. Үнэ өдөрт ${abs(dp)}$ төгрөгөөр {w(dp)[0]}, борлуулалт өдөрт ${abs(dq)}$ талхаар {w(dq)[0]} байна. Өдрийн орлого $R = pq$ одоо өдөрт хэдэн төгрөгийн хурдтай өөрчлөгдөж байна вэ? Буурч байвал сөрөг тоогоор бичээрэй.", f"A loaf of bread now costs $p = {big(p)}$ tugriks and $q = {big(q)}$ loaves are sold a day. The price is {w(dp)[1]} by ${abs(dp)}$ tugriks a day and the sales are {w(dq)[1]} by ${abs(dq)}$ loaves a day. At what rate, in tugriks per day, is the daily income $R = pq$ changing now? If it is falling, write a negative number.",
             M(r), [(M(dp * dq), "split-product"), (M(dp * q), "half-product", ("Борлуулалтын өөрчлөлтийг тооцоогүй байна.", "The change in sales was left out.")), (M(p * dq), "half-product", ("Үнийн өөрчлөлтийг тооцоогүй байна.", "The change in price was left out."))],
             (f"$R' = p'q + pq' = {dp} \\cdot {big(q)} + {big(p)} \\cdot {par(dq)} = {big(r)}$.",) * 2,
             ("$R = pq$ үржвэрийг дифференциалчлаарай.", "Differentiate the product $R = pq$."), [f"Eq({dp}*{q}+{p}*({dq}), {r})"])


@D.kind("find-the-mistake", 2, [(2, [3, -1], 1, ("Сувд", "Suvd")), (3, [1, 2], 1, ("Ганзориг", "Ganzorig")), (2, [-1, 5], -1, ("Номин", "Nomin"))])
def _(k, g, a, nm):
    f = [1] + [0] * k
    gt = "5 - x" if g == [-1, 5] else pl(g)
    df, dg = ev(dc(f), a), Q(g[0])
    u, v = df * ev(g, a), ev(f, a) * dg
    return P(f"$f(x) = x^{k}({gt})$ функцийн хувьд {nm[0]} үржигдэхүүн бүрийн уламжлалыг хооронд нь үржүүлж $f'({a}) = {rat(df*dg)}$ гэж олжээ. $f'({a})${gc(a)} зөв утгыг олоорой.", f"For $f(x) = x^{k}({gt})$, {nm[1]} multiplied the derivatives of the two factors and got $f'({a}) = {rat(df*dg)}$. Find the correct value of $f'({a})$.",
             n(u + v), [(n(df * dg), "split-product"), (n(u), "half-product"), (n(v), "half-product")],
             (f"$f'(x) = {'' if k == 1 else k}{'x' if k == 2 else 'x^' + str(k-1)}({gt}) {'-' if g[0] < 0 else '+'} {'' if abs(g[0]) == 1 else abs(g[0])}x^{k}$. $f'({a}) = {rat(u)} {sg(v)} = {rat(u+v)}$.",) * 2,
             ("Үржигдэхүүн бүр ээлжлэн дифференциалчлагдана.", "Each factor is differentiated in turn."), [dk(f"x**{k}*{ps(g)}", S(u + v), a)])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Давхар функцийн дүрэм", "The chain rule"),
         ("$(f(g(x)))' = f'(g(x)) \\cdot g'(x)$.",) * 2,
         ("Давхар функцийн уламжлалыг олж, хүснэгт, график, өгүүлбэрт хэрэглэх.", "Differentiate compositions and use the chain rule with tables, graphs and stories."),
         ("Гадаад функцийг дифференциалчилж, дотоодыг хэвээр үлдээгээд, дотоодын уламжлалаар үржүүлнэ.", "Differentiate the outer function, keep the inside, then multiply by the derivative of the inside."))


@E.kind("direct", 1, [("(3x - 2)^5", "15(3x - 2)^4", "(3*x-2)**5", "15*(3*x-2)**4", "5(3x - 2)^4", "15(3x - 2)^5", "5 \\cdot 3^4", "3"), ("(1 - 4x)^3", "-12(1 - 4x)^2", "(1-4*x)**3", "-12*(1-4*x)**2", "3(1 - 4x)^2", "-12(1 - 4x)^3", "3 \\cdot (-4)^2", "-4"), ("(x^2 + 5)^4", "8x(x^2 + 5)^3", "(x**2+5)**4", "8*x*(x**2+5)**3", "4(x^2 + 5)^3", "8x(x^2 + 5)^4", "4(2x)^3", "2x")])
def _(t, r, s, sr, b1, b2, b3, inner):
    return P(f"$y = {t}$ бол $y'$-ийг олоорой. Хаалтыг задлахгүйгээр бичээрэй.", f"$y = {t}$. Find $y'$. Leave the bracket unexpanded.",
             fx(r, "y'"), [(fx(b1, "y'"), "no-inner"), (fx(b2, "y'"), "not-lowered"), (fx(b3, "y'"), "inner-changed")],
             (f"Гадаад зэргийн уламжлал ${b1}$. Дотоод функцийн уламжлал ${inner}$. Үржвэр нь ${r}$.", f"The outer power gives ${b1}$. The derivative of the inside is ${inner}$. The product is ${r}$."),
             ("Хаалтан доторхыг нэг бүхэл зүйл гэж үзээрэй.", "Treat the bracket as one object."), [dk(s, sr)])


@E.kind("direct", 2, [("\\sqrt{x^2 + 9}", "sqrt(x**2+9)", 4, "\\frac{x}{\\sqrt{x^2 + 9}}", 8), ("\\sqrt{5x + 1}", "sqrt(5*x+1)", 3, "\\frac{5}{2\\sqrt{5x + 1}}", 5), ("\\sqrt{10 - x^2}", "sqrt(10-x**2)", 1, "-\\frac{x}{\\sqrt{10 - x^2}}", -2)])
def _(t, s, a, d, inn):
    e = sp.sympify(s)
    y, v = Q(e.subs("x", a)), Q(sp.diff(e).subs("x", a))
    return P(f"$f(x) = {t}$ бол $f'({a})${ac(a)} олоорой.", f"$f(x) = {t}$. Find $f'({a})$.",
             n(v), [(n(Q(1, 2 * y)), "no-inner"), (n(2 * v), "arith", ("$(\\sqrt{u})' = \\frac{1}{2\\sqrt{u}}$. Хуваарийн $2$-ыг мартжээ.", "$(\\sqrt{u})' = \\frac{1}{2\\sqrt{u}}$. The $2$ in the denominator was forgotten.")), (n(y), "height"), (n(-v), "sign")],
             (f"$f'(x) = {d}$. $f'({a}) = {rat(v)}$.",) * 2,
             ("Язгуурыг $\\frac{1}{2}$ илтгэгчтэй зэргээр бичээрэй.", "Write the root as a power with exponent $\\frac{1}{2}$."), [dk(s, S(v), a), f"Eq(diff(({s})**2, x).subs(x, {a}), {inn})"])


@E.kind("direct", 3, [("\\frac{1}{(2x + 1)^3}", "1/(2*x+1)**3", "-\\frac{6}{(2x + 1)^4}", "-6/(2*x+1)**4", "(2x + 1)^{-3}", ["-\\frac{3}{(2x + 1)^4}", "-\\frac{6}{(2x + 1)^2}", "\\frac{6}{(2x + 1)^4}"]), ("\\frac{5}{x^2 + 1}", "5/(x**2+1)", "-\\frac{10x}{(x^2 + 1)^2}", "-10*x/(x**2+1)**2", "5(x^2 + 1)^{-1}", ["-\\frac{5}{(x^2 + 1)^2}", "-10x", "\\frac{10x}{(x^2 + 1)^2}"]), ("\\frac{2}{(3 - x)^2}", "2/(3-x)**2", "\\frac{4}{(3 - x)^3}", "4/(3-x)**3", "2(3 - x)^{-2}", ["-\\frac{4}{(3 - x)^3}", "\\frac{4}{3 - x}", "\\frac{2}{(3 - x)^3}"])])
def _(t, s, r, sr, pw, bad):
    third = t.startswith("\\frac{2}")
    msg = [("no-inner",), ("arith", ("Сөрөг илтгэгчээс $1$-ийг хасахад илтгэгчийн абсолют утга ихэснэ. Илтгэгчийг шалгаарай.", "Subtracting $1$ from a negative exponent makes it larger in size. Check the exponent.")), ("no-factor", ("Илтгэгч $-2$. Үржүүлэхдээ $2$-ыг мартжээ.", "The exponent is $-2$. Its $2$ was left out of the product.")) if third else ("sign", ("Сөрөг илтгэгч урагш гарахад хасах тэмдэг өгнө.", "The negative exponent brings a minus sign with it."))]
    return P(f"$y = {t}$ функцийг сөрөг илтгэгчтэй зэргээр бичиж, $y'$-ийг олоорой. Хариуг эерэг илтгэгчтэй бутархайгаар бичээрэй.", f"Write $y = {t}$ as a power with a negative exponent and find $y'$. Give the answer as a fraction with positive exponents.",
             fx(r, "y'"), [(fx(b, "y'"), *w) for b, w in zip(bad, msg)],
             (f"$y = {pw}$. Илтгэгчээр үржүүлж, нэгээр багасгаад, дотоод функцийн уламжлалаар үржүүлнэ: $y' = {r}$.", f"$y = {pw}$. Multiply by the exponent, lower it by one and multiply by the derivative of the inside: $y' = {r}$."),
             (f"$y = {pw}$ гэж эхлээрэй.", f"Start from $y = {pw}$."), [dk(s, sr)])


@E.kind("figure", 2, [([(3, 2, 4, -1), (5, 3, -2, 6), (1, 1, 7, 2)], 1), ([(4, 3, 2, 5), (2, 1, -3, 4), (6, 2, -5, 1)], 2), ([(0, 2, 3, 1), (7, 3, 8, -2), (2, 1, 5, -4)], 3)])
def _(rows, a):
    b = rows[a - 1][1]
    inn, out = rows[a - 1][3], rows[b - 1][2]
    t = table(["$x$", "$f(x)$", "$g(x)$", "$f'(x)$", "$g'(x)$"], [[n(i + 1), *map(n, r)] for i, r in enumerate(rows)])
    return P(f"$h(x) = f(g(x))$. Хүснэгтийг ашиглан $h'$ функцийн $x = {a}$ дээрх утгыг олоорой.{t}", f"$h(x) = f(g(x))$. Use the table to find the value of $h'$ at $x = {a}$.{t}",
             n(out * inn), [(n(rows[a - 1][2] * inn), "inner-changed", (f"$f'({a})${ac(a)} авчээ. $f'$-д $g({a}) = {b}$ орно.", f"$f'({a})$ was used. What goes into $f'$ is $g({a}) = {b}$.")), (n(out), "no-inner"), (n(rows[b - 1][0]), "height", (f"Энэ нь $h({a}) = f({b})$ утга.", f"That is the value $h({a}) = f({b})$."))],
             (f"$h'({a}) = f'(g({a})) \\cdot g'({a}) = f'({b}) \\cdot {par(inn)} = {out} \\cdot {par(inn)} = {out*inn}$.",) * 2,
             (f"Эхлээд $g({a})${ac(a)} хүснэгтээс олоорой.", f"First find $g({a})$ in the table."), [f"Eq(({out})*({inn}), {out*inn})", f"Ne({b}, {a})"])


@E.kind("figure", 3, [([(-5, -4), (0, 1), (4, -7 + 2), (6, -5)], "f(2x)", "2*x", 1, 2, 2), ([(-6, 0), (2, -4), (5, 5)], "f(x^2)", "x**2", -2, 4, -4), ([(-6, 0), (-3, -3), (1, 5), (6, 5)], "f(1 - x)", "1-x", 2, -1, -1)])
def _(p, t, s, a, c, inn):
    k = sl(p, c)
    j = next((q for q in zip(p, p[1:]) if q[0][0] < c < q[1][0]))
    return P(f"Зурагт $y = f(x)$ графикийг өгчээ. $h(x) = {t}$ бол $h'({a})${ac(a)} олоорой.", f"The figure shows the graph of $y = f(x)$. If $h(x) = {t}$, find $h'({a})$.",
             n(k * inn), [(n(k), "no-inner"), (n(at(p, c)), "height", (f"Энэ нь $h({a}) = f({c})$ утга.", f"That is the value $h({a}) = f({c})$.")), (n(sl(p, a) * inn), "inner-changed", (f"Налалтыг $x = {a}$ дээр уншжээ. $f'$-д ${c}$ орно.", f"The slope was read at $x = {a}$. What goes into $f'$ is ${c}$.")), (n(inn), "arith", ("Энэ нь зөвхөн дотоод функцийн уламжлал.", "That is only the derivative of the inside."))],
             (f"$x = {a}$ үед дотоод функц ${c}$, уламжлал нь ${inn}$. Графикаас $f'({c}) = {rat(k)}$. $h'({a}) = {rat(k)} \\cdot {par(inn)} = {rat(k*inn)}$.", f"At $x = {a}$ the inside is ${c}$ and its derivative is ${inn}$. From the graph $f'({c}) = {rat(k)}$. $h'({a}) = {rat(k)} \\cdot {par(inn)} = {rat(k*inn)}$."),
             (f"$f'$-ийг $x$-ийн ямар утганд унших вэ?", f"At what $x$ do you read $f'$?"), [f"Eq(({s}).subs(x, {a}), {c})", dk(s, inn, a), f"Eq({S(k)}*({inn}), {S(k*inn)})"], fig=gr([p]))


@E.kind("reverse", 3, [(2, 3, Q(1)), (3, 2, Q(1, 2)), (-1, 4, Q(-1))])
def _(p, v, s):
    a = 2 * v * s
    b = v * v - a * p
    return P(f"$f(x) = \\sqrt{{ax + b}}$, $f({p}) = {v}$, $f'({p}) = {rat(s)}$. $(a,\\ b)$ хосыг олоорой.", f"$f(x) = \\sqrt{{ax + b}}$, $f({p}) = {v}$ and $f'({p}) = {rat(s)}$. Find the pair $(a,\\ b)$.",
             pr(a, b), [(pr(a / 2, v * v - a / 2 * p), "arith", ("$(\\sqrt{u})' = \\frac{1}{2\\sqrt{u}}$. Хуваарийн $2$-ыг мартжээ.", "$(\\sqrt{u})' = \\frac{1}{2\\sqrt{u}}$. The $2$ in the denominator was forgotten.")), (pr(a, v - a * p), "arith", (f"$f({p}) = {v}$ тэнцэтгэлийг квадрат зэрэгт дэвшүүлээгүй байна.", f"The equality $f({p}) = {v}$ was not squared.")), (pr(a, v * v + a * p), "sign", ("$b$-г олоход тэмдгийг алджээ.", "A sign was lost in finding $b$."))],
             (f"$f'(x) = \\frac{{a}}{{2\\sqrt{{ax + b}}}}$, иймд $\\frac{{a}}{{{2*v}}} = {rat(s)}$, $a = {a}$. ${'' if p == 1 else '-' if p == -1 else p}a + b = {v*v}$ тул $b = {b}$.", f"$f'(x) = \\frac{{a}}{{2\\sqrt{{ax + b}}}}$, so $\\frac{{a}}{{{2*v}}} = {rat(s)}$ and $a = {a}$. Since ${'' if p == 1 else '-' if p == -1 else p}a + b = {v*v}$, $b = {b}$."),
             (f"$x = {p}$ үед язгуурын утга ${v}$ гэдгийг уламжлалд хэрэглээрэй.", f"Use in the derivative that the root equals ${v}$ at $x = {p}$."), [dk(f"sqrt(({a})*x+({b}))", S(s), p), f"Eq(sqrt(({a})*({p})+({b})), {v})"])


@E.kind("multi-step", 4, [("x(2x - 1)^4", "x*(2*x-1)**4", "(2x - 1)^3(10x - 1)", "(2*x-1)**3*(10*x-1)", "(2x - 1)^4 + 8x(2x - 1)^3", ["8(2x - 1)^3", "(2x - 1)^3(6x - 1)", "(2x - 1)^4"]), ("x^2(x + 3)^3", "x**2*(x+3)**3", "x(x + 3)^2(5x + 6)", "x*(x+3)**2*(5*x+6)", "2x(x + 3)^3 + 3x^2(x + 3)^2", ["6x(x + 3)^2", "x(x + 3)^2(3x + 6)", "2x(x + 3)^3"]), ("x(4 - x)^3", "x*(4-x)**3", "4(4 - x)^2(1 - x)", "4*(4-x)**2*(1-x)", "(4 - x)^3 - 3x(4 - x)^2", ["-3(4 - x)^2", "2(4 - x)^2(2 + x)", "(4 - x)^3"])])
def _(t, s, r, sr, w, bad):
    f = lambda b: fx(b, "y'")
    mid = {"x(2": ("no-inner", ("Дотоод функцийн уламжлал $2$-ыг мартжээ.", "The derivative of the inside, $2$, was forgotten.")), "x^2": ("arith", ("Хаалтаас гаргасны дараа $2(x + 3) + 3x$ үлдэнэ. Дахин нэгтгээрэй.", "After factoring, $2(x + 3) + 3x$ is left. Combine it again.")), "x(4": ("sign", ("Дотоод функцийн уламжлал $-1$. Хасах тэмдгийг мартжээ.", "The derivative of the inside is $-1$. The minus was forgotten."))}[t[:3]]
    return P(f"$y = {t}$ бол $y'$-ийг үржигдэхүүнд задалж бичээрэй.", f"$y = {t}$. Write $y'$ in factored form.",
             f(r), [(f(bad[0]), "split-product"), (f(bad[1]), *mid), (f(bad[2]), "half-product")],
             (f"$y' = {w}$. Ерөнхий үржигдэхүүнийг хаалтаас гаргахад ${r}$.", f"$y' = {w}$. Taking out the common factor gives ${r}$."),
             ("Үржвэрийн дүрмээр эхэлж, хаалттай үржигдэхүүнд давхар функцийн дүрмийг хэрэглээрэй.", "Start with the product rule and use the chain rule for the bracket."), [dk(s, sr)])


RT = [("Өндөр $1$ км нэмэгдэх тутам агаарын температур $6.5^\\circ\\text{C}$-аар буурна. Уулчин цагт $0.4$ км өндөрсөж байна. Түүний эргэн тойрны температур цагт хэдэн градусаар өөрчлөгдөж байна вэ? Буурч байвал сөрөг тоогоор бичээрэй.", "The air temperature falls by $6.5^\\circ\\text{C}$ for every $1$ km of height. A climber gains $0.4$ km of height an hour. By how many degrees an hour does the temperature around the climber change? If it falls, write a negative number.", Q(-13, 2), Q(2, 5)),
      ("Машин $1$ км тутамд $0.08$ литр түлш зарцуулж, цагт $60$ км хурдтай явж байна. Түлшний зарцуулалт цагт хэдэн литр вэ?", "A car uses $0.08$ litres of fuel for every $1$ km and drives at $60$ km an hour. How many litres does it use an hour?", Q(2, 25), Q(60)),
      ("Усанд $1$ м гүнзгийрэх тутам даралт ойролцоогоор $10$ кПа-аар нэмэгдэнэ. Шумбагч секундэд $0.2$ м хурдтай дээш хөвж байна. Түүнд үйлчлэх даралт секундэд хэдэн кПа-аар өөрчлөгдөж байна вэ? Буурч байвал сөрөг тоогоор бичээрэй.", "Under water the pressure rises by about $10$ kPa for every $1$ m of depth. A diver is coming up at $0.2$ m a second. By how many kPa a second does the pressure on the diver change? If it falls, write a negative number.", Q(10), Q(-1, 5))]


RH = [("Уулчны өндөр нэг цагт хэдэн километрээр өөрчлөгдөж байна вэ?", "By how many kilometres does the climber's height change in one hour?"),
      ("Машин нэг цагт хэдэн километр явж байна вэ?", "How many kilometres does the car go in one hour?"),
      ("Шумбагчийн гүн нэг секундэд хэдэн метрээр өөрчлөгдөж байна вэ?", "By how many metres does the diver's depth change in one second?")]


@E.kind("modelling", 2, [0, 1, 2])
def _(i):
    mn, en, u, v = RT[i]
    N = lambda t: f"${dec(t)}$"
    return P(mn, en, N(u * v), [(N(-u * v), "sign", ("Хэмжигдэхүүн өсөж байна уу, буурч байна уу гэдгийг дахин бодоорой.", "Think again whether the quantity grows or falls.")), (N(u + v), "arith", ("Хоёр хурдыг нэмэхгүй, үржүүлнэ.", "The two rates are multiplied, not added.")), (N(u), "arith", ("Хоёр дахь хурдыг тооцоогүй байна.", "The second rate was not used."))],
             (f"Давхар функцийн дүрмээр хоёр хурдыг үржүүлнэ: ${dec(u)} \\cdot {'(' + dec(v) + ')' if v < 0 else dec(v)} = {dec(u*v)}$.", f"By the chain rule the two rates are multiplied: ${dec(u)} \\cdot {'(' + dec(v) + ')' if v < 0 else dec(v)} = {dec(u*v)}$."),
             RH[i], [f"Eq({S(u)}*({S(v)}), {S(u*v)})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Синус ба косинусын уламжлал", "Derivatives of sine and cosine"),
          ("$(\\sin x)' = \\cos x$, $(\\cos x)' = -\\sin x$. Өнцөг радианаар.", "$(\\sin x)' = \\cos x$ and $(\\cos x)' = -\\sin x$. Angles are in radians."),
          ("Синус, косинус орсон функцийн уламжлалыг бүх дүрэмтэй хослуулж олох.", "Differentiate functions with sine and cosine, together with all the rules."),
          ("Косинусын уламжлал хасах тэмдэгтэй. Дотоод функцийг мартаж болохгүй.", "The derivative of cosine has a minus sign. Do not forget the inside."))


@F_.kind("direct", 1, [("3\\sin x - 2\\cos x", "3*sin(x)-2*cos(x)", PI / 2, "3\\cos x + 2\\sin x", [(-2, "cos-sign"), (3, "height"), (5, "arith", "$\\cos\\frac{\\pi}{2} = 0$. Утгыг шалгаарай.", "$\\cos\\frac{\\pi}{2} = 0$. Check the value.")]),
                       ("4\\cos x + x", "4*cos(x)+x", PI / 6, "-4\\sin x + 1", [(3, "cos-sign"), (-2, "arith", "$x$-ийн уламжлал $1$. Түүнийг мартжээ.", "The derivative of $x$ is $1$. It was forgotten."), (1 - 2 * sp.sqrt(3), "arith", "$\\sin\\frac{\\pi}{6} = \\frac{1}{2}$, харин $\\frac{\\sqrt{3}}{2}$ биш.", "$\\sin\\frac{\\pi}{6}$ is $\\frac{1}{2}$, not $\\frac{\\sqrt{3}}{2}$.")]),
                       ("6\\sin x + \\pi", "6*sin(x)+pi", PI / 3, "6\\cos x", [(3 + PI, "constant-stays"), (-3, "sign"), (3 * sp.sqrt(3), "arith", "$\\cos\\frac{\\pi}{3} = \\frac{1}{2}$, харин $\\frac{\\sqrt{3}}{2}$ биш.", "$\\cos\\frac{\\pi}{3}$ is $\\frac{1}{2}$, not $\\frac{\\sqrt{3}}{2}$.")])])
def _(t, s, a, d, bad):
    v = sp.diff(sp.sympify(s)).subs("x", a)
    return P(f"$f(x) = {t}$. $x = {L(a)}$ үед $f'(x)$-ийн яг утгыг олоорой.", f"$f(x) = {t}$. Find the exact value of $f'(x)$ at $x = {L(a)}$.",
             m(v), [(m(b[0]), b[1], *([(b[2], b[3])] if len(b) > 2 else [])) for b in bad],
             (f"$f'(x) = {d}$. $x = {L(a)}$ үед ${L(v)}$.", f"$f'(x) = {d}$. At $x = {L(a)}$ this is ${L(v)}$."),
             ("Эхлээд дифференциалчилж, дараа нь онцгой өнцгийн утгыг орлуулаарай.", "Differentiate first, then use the exact values."), [dk(s, str(v), str(a))])


@F_.kind("direct", 2, [("\\sin(3x + 1)", "sin(3*x+1)", "3\\cos(3x + 1)", "3*cos(3*x+1)", [("\\cos(3x + 1)", "no-inner"), ("3\\cos 3x", "inner-changed"), ("-3\\cos(3x + 1)", "sign")]),
                       ("4\\cos\\frac{x}{2}", "4*cos(x/2)", "-2\\sin\\frac{x}{2}", "-2*sin(x/2)", [("2\\sin\\frac{x}{2}", "cos-sign"), ("-4\\sin\\frac{x}{2}", "no-inner"), ("-8\\sin\\frac{x}{2}", "arith", "Дотоод функцийн уламжлал $\\frac{1}{2}$, $2$ биш.", "The derivative of the inside is $\\frac{1}{2}$, not $2$.")]),
                       ("\\cos^3 x", "cos(x)**3", "-3\\cos^2 x\\sin x", "-3*cos(x)**2*sin(x)", [("3\\cos^2 x", "no-inner"), ("3\\cos^2 x\\sin x", "cos-sign"), ("-3\\sin^2 x", "inner-changed")])])
def _(t, s, r, sr, bad):
    return P(f"$y = {t}$ бол $y'$-ийг олоорой.", f"$y = {t}$. Find $y'$.",
             fx(r, "y'"), [(fx(b[0], "y'"), b[1], *([(b[2], b[3])] if len(b) > 2 else [])) for b in bad],
             (f"Гадаад функцийг дифференциалчилж, дотоодынх нь уламжлалаар үржүүлнэ: $y' = {r}$.", f"Differentiate the outer function and multiply by the derivative of the inside: $y' = {r}$."),
             ("Гадаад функц аль нь вэ, дотоод нь аль вэ?", "What is the outer function here and what is the inside?"), [dk(s, sr)])


NTH = [("sin", 50), ("cos", 23), ("sin", 101)]


@F_.kind("multi-step", 3, NTH)
def _(f, k):
    c = {"sin": ["\\sin x", "\\cos x", "-\\sin x", "-\\cos x"], "cos": ["\\cos x", "-\\sin x", "-\\cos x", "\\sin x"]}[f]
    r = k % 4
    d = lambda j: f"$y = {c[j]}$"
    return P(f"$y = {c[0]}$ функцээс дараалан ${k}$ удаа уламжлал авав. Гарсан функцийг $y = \\ldots$ хэлбэрээр бичээрэй.", f"The function $y = {c[0]}$ is differentiated ${k}$ times in a row. Write the result in the form $y = \\ldots$",
             d(r), [(d(j), "arith", (f"{W(k, 'acc')} $4$-т хуваахад гарах үлдэгдлийг дахин олоорой. Мөчлөг $4$ алхамтай.", f"Find the remainder of ${k}$ divided by $4$ again. The cycle has $4$ steps.")) for j in range(4) if j != r],
             (f"${c[0]} \\to {c[1]} \\to {c[2]} \\to {c[3]} \\to {c[0]}$. ${k} = 4 \\cdot {k//4} + {r}$ тул ${r}$ алхам үлдэнэ: ${c[r]}$.", f"${c[0]} \\to {c[1]} \\to {c[2]} \\to {c[3]} \\to {c[0]}$. ${k} = 4 \\cdot {k//4} + {r}$, so the number of steps left is ${r}$: ${c[r]}$."),
             ("Эхний дөрвөн уламжлалыг бичээд давтагдлыг хараарай.", "Write the first four derivatives and look for a pattern."), [f"Eq(simplify(diff({f}(x), x, {k}) - ({c[r].replace(chr(92), '').replace(' x', '(x)')})), 0)"])


@F_.kind("figure", 3, [(2, 4), (3, 6), (-2, 8)])
def _(a, T):
    b = 2 * PI / T
    v = a * b
    f = lambda t: float(a) * float(sp.sin(float(b) * t))
    w = [(m(b), "no-factor", ("Амплитудыг тооцоогүй байна.", "The amplitude was left out.")), (n(a), "no-inner"), (m(-v), "sign", ("$x = 0$ орчимд муруй өгсөж байна уу, уруудаж байна уу?", "Is the curve rising or falling near $x = 0$?")), ("$0$", "height", ("Энэ нь $f(0)$ утга.", "That is the value $f(0)$."))]
    return P("Зурагт $f(x) = a\\sin bx$ функцийн графикийг өгчээ. $b > 0$, $x$ радианаар. $f'(0)$-ийн яг утгыг олоорой.", "The figure shows the graph of $f(x) = a\\sin bx$ with $b > 0$ and $x$ in radians. Find the exact value of $f'(0)$.",
             m(v), w, (f"Үе ${T}$ тул $b = {L(b)}$. Амплитуд ${abs(a)}$, $x = 0$ орчимд муруй {'өгсөх' if a > 0 else 'уруудах'} тул $a = {a}$. $f'(x) = ab\\cos bx$, $f'(0) = ab = {L(v)}$.", f"The period is ${T}$, so $b = {L(b)}$. The amplitude is ${abs(a)}$ and the curve {'rises' if a > 0 else 'falls'} near $x = 0$, so $a = {a}$. $f'(x) = ab\\cos bx$ and $f'(0) = ab = {L(v)}$."),
             ("Графикаас амплитуд, үе, $x = 0$ орчмын чиглэлийг уншаад $a$, $b$-г олоорой.", "Read the amplitude, the period and the direction near $x = 0$, then find $a$ and $b$."), [dk(f"({a})*sin({b}*x)", str(v), 0)], fig=plane(y=(-4, 4), paths=curve(f, (-6, 6), (-4, 4), n=140)))


@F_.kind("direct", 3, [("\\frac{\\sin x}{\\cos x}", "sin(x)/cos(x)", "\\frac{1}{\\cos^2 x}", "1/cos(x)**2", "\\cos^2 x + \\sin^2 x", ["-\\frac{\\cos x}{\\sin x}", "\\frac{\\cos 2x}{\\cos^2 x}", "-\\frac{1}{\\cos^2 x}"]),
                       ("\\frac{\\cos x}{\\sin x}", "cos(x)/sin(x)", "-\\frac{1}{\\sin^2 x}", "-1/sin(x)**2", "-\\sin^2 x - \\cos^2 x", ["-\\frac{\\sin x}{\\cos x}", "-\\frac{\\cos 2x}{\\sin^2 x}", "\\frac{1}{\\sin^2 x}"]),
                       ("\\frac{\\sin x}{1 + \\cos x}", "sin(x)/(1+cos(x))", "\\frac{1}{1 + \\cos x}", "1/(1+cos(x))", "\\cos x(1 + \\cos x) + \\sin^2 x", ["-\\frac{\\cos x}{\\sin x}", "\\frac{\\cos x + \\cos 2x}{(1 + \\cos x)^2}", "-\\frac{1}{1 + \\cos x}"])])
def _(t, s, r, sr, w, bad):
    tr = "1 + \\cos x" if "1 +" in t else "1" if r[0] != "-" else "-1"
    ms = [("split-quotient",), ("cos-sign", ("Ногдворын дүрэмд хасах тэмдэг, косинусын уламжлалд бас хасах тэмдэг бий. Нэгийг нь алджээ.", "There is a minus in the quotient rule and another in the derivative of cosine. One of them was lost.")), ("quotient-order",)]
    return P(f"$y = {t}$ функцийн уламжлалыг ногдворын дүрмээр олж, хүртвэрт синус, косинус үлдэхгүй болтол хялбарчлаарай.", f"Find the derivative of $y = {t}$ with the quotient rule and simplify until there is no sine or cosine in the numerator.",
             fx(r, "y'"), [(fx(b, "y'"), *k) for b, k in zip(bad, ms)],
             (f"Хүртвэр: ${w} = {tr}$, учир нь $\\sin^2 x + \\cos^2 x = 1$. Иймд $y' = {r}$.", f"The numerator is ${w} = {tr}$, because $\\sin^2 x + \\cos^2 x = 1$. So $y' = {r}$."),
             ("$\\sin^2 x + \\cos^2 x = 1$ адилтгалыг хэрэглээрэй.", "Use the identity $\\sin^2 x + \\cos^2 x = 1$."), [dk(s, sr)])


@F_.kind("multi-step", 3, [("(\\sin x + \\cos x)^2", "(sin(x)+cos(x))**2", "1 + \\sin 2x", "2\\cos 2x", "2*cos(2*x)", ["\\cos 2x", "-2\\cos 2x", "2\\cos 2x + 1"]),
                           ("\\cos^2 x - \\sin^2 x", "cos(x)**2-sin(x)**2", "\\cos 2x", "-2\\sin 2x", "-2*sin(2*x)", ["-\\sin 2x", "2\\sin 2x", "-4\\sin 2x"]),
                           ("6\\sin x\\cos x", "6*sin(x)*cos(x)", "3\\sin 2x", "6\\cos 2x", "6*cos(2*x)", ["3\\cos 2x", "-6\\cos 2x", "12\\cos 2x"])])
def _(t, s, sm, r, sr, bad):
    third = ("constant-stays",) if "+ 1" in bad[2] else ("arith", ("Коэффициентийг хоёр дахин олон авчээ. Адилтгалыг шалгаарай.", "The coefficient is twice too large. Check the identity."))
    return P(f"$y = {t}$ илэрхийллийг давхар өнцгөөр бичээд $y'$-ийг олоорой. Хариунд зөвхөн $2x$ өнцөг байна.", f"Rewrite $y = {t}$ with a double angle and find $y'$. Only the angle $2x$ should appear in the answer.",
             fx(r, "y'"), [(fx(bad[0], "y'"), "no-inner"), (fx(bad[1], "y'"), "sign", ("Синус ба косинусын аль нь хасах тэмдэгтэй уламжлалтай вэ?", "Does the derivative of sine or that of cosine carry the minus sign?")), (fx(bad[2], "y'"), *third)],
             (f"$y = {sm}$, эндээс $y' = {r}$.", f"$y = {sm}$, so $y' = {r}$."),
             ("Хаалтыг задлаад давхар өнцгийн томьёог хэрэглээрэй.", "Expand the bracket, then use a double-angle formula.") if t[0] == "(" else ("Давхар өнцгийн томьёог хэрэглээрэй.", "Use a double-angle formula."), [dk(s, sr)])


@F_.kind("reverse", 3, [(3, "\\sin kx", "sin"), (5, "4\\cos kx", "4*cos"), (Q(1, 2), "\\sin kx", "sin")])
def _(k, t, s):
    k = Q(k)
    c = k * k
    ct = rat(c)
    return P(f"$k > 0$. $y = {t}$ функц бүх $x$-д $y'' + {ct}y = 0$ тэнцэтгэлийг хангана. $y''$ нь $y'$-ийн уламжлал. $k$-г олоорой.", f"$k > 0$. The function $y = {t}$ satisfies $y'' + {ct}y = 0$ for every $x$. Here $y''$ is the derivative of $y'$. Find $k$.",
             n(k), [(n(c), "arith", ("Энэ нь $k^2$. Квадрат язгуур аваагүй байна.", "That is $k^2$. The square root was not taken.")), (n(2 * k), "arith", (f"$k^2 = {ct}$ тэгшитгэлийг дахин бодоорой.", f"Solve $k^2 = {ct}$ again.")), (n(c * c), "arith", ("Квадрат язгуур авахын оронд дахин квадрат зэрэгт дэвшүүлжээ.", "It was squared again instead of taking the square root.")), (n(c / 2), "arith", ("Квадрат язгуур авахын оронд $2$-т хуваажээ.", "It was divided by $2$ instead of taking the square root."))],
             (f"Дифференциалчлах бүрд $k$ үржигдэхүүн гарч ирэх тул $y'' = -k^2y$. Иймд $k^2 = {ct}$, $k = {rat(k)}$.", f"Each differentiation brings a factor $k$, so $y'' = -k^2y$. Hence $k^2 = {ct}$ and $k = {rat(k)}$."),
             ("$y''$-ийг $y$-ээр илэрхийлээрэй.", "Write $y''$ in terms of $y$."), [f"Eq(simplify(diff({s}({S(k)}*x), x, 2) + {S(c)}*{s}({S(k)}*x)), 0)"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Хөдөлгөөн", "Motion"),
         ("Хурд $v = s'$, хурдатгал $a = v'$. Байрлал метрээр, хугацаа секундээр.", "Velocity $v = s'$, acceleration $a = v'$. Position in metres, time in seconds."),
         ("Байрлал, хурд, хурдатгалыг томьёо ба графикаас олж тайлбарлах.", "Find and interpret position, velocity and acceleration from formulas and graphs."),
         ("Хурдны тэмдэг чиглэлийг заана. $v = 0$ үед бие түр зогсоно.", "The sign of the velocity gives the direction. The body is at rest for a moment when $v = 0$."))
s_ = lambda c: f"s(t) = {pl(c, 't')}"


@G.kind("direct", 1, [([1, -6, 9, 0], 4), ([2, -3, 5], 3), ([-1, 12, 0, 1], 2)])
def _(c, t):
    v, a = ev(dc(c), t), ev(dc(dc(c)), t)
    u = lambda q: (f"${rat(q)}$ м/с", f"${rat(q)}$ m/s")
    w = [(u(ev(c, t)), "position"), (u(a), "arith", ("Энэ нь хурдатгалын утга. Нэг удаа илүү дифференциалчилжээ.", "That is the acceleration. It was differentiated once too often."))]
    w += [(u(q), g, h) for q, g, h in [((ev(c, t) - ev(c, 0)) / t, "arith", (f"Энэ нь эхний ${t}$ секундийн дундаж хурд.", f"That is the average velocity over the first ${t}$ seconds.")), (-v, "sign", ("Тэмдгийг алджээ.", "A sign was lost.")), (v + 1, "constant-stays", ("Тооцоонд $1$-ээр зөрсөн байна.", "The result is out by $1$."))]]
    return P(f"Бие шулуунаар ${s_(c)}$ хуулиар хөдөлнө. $t = {t}$ с үеийн хурдыг м/с-ээр олоорой.", f"A body moves along a line with ${s_(c)}$. Find its velocity at $t = {t}$ s, in m/s.",
             u(v), w, (f"$v(t) = s'(t) = {pl(dc(c), 't')}$. $v({t}) = {rat(v)}$ м/с.", f"$v(t) = s'(t) = {pl(dc(c), 't')}$. $v({t}) = {rat(v)}$ m/s."),
             ("Эхлээд $s'(t)$-г олоод, дараа нь $t$-г орлуулаарай.", "Find $s'(t)$ first, then put in $t$."), [dk(ps(c, "t"), S(v), t, "t")])


@G.kind("reverse", 2, [([1, -6, 9, 0], (1, 3)), ([1, -9, 24, 2], (2, 4)), ([2, -9, 12, 0], (1, 2))])
def _(c, r):
    T = lambda *v: "$" + ",\\ ".join(f"t = {u}" for u in v) + "$"
    ac = Q(-dc(dc(c))[1], dc(dc(c))[0])
    return P(f"Бие шулуунаар ${s_(c)}$ хуулиар хөдөлнө, $t \\ge 0$. Бие түр зогсох бүх $t$-г олоорой.", f"A body moves along a line with ${s_(c)}$ for $t \\ge 0$. Find all times $t$ at which it is at rest.",
             T(*r), [(T(r[0]), "one-of-two"), (T(r[1]), "one-of-two"), (f"$t = {rat(ac)}$", "arith", ("Энэ үед хурдатгал тэг байна, хурд биш.", "At this time the acceleration is zero, not the velocity."))],
             (f"$v(t) = {pl(dc(c), 't')} = {dc(c)[0]}(t - {r[0]})(t - {r[1]})$. $v = 0$ үед $t = {r[0]}$ ба $t = {r[1]}$.", f"$v(t) = {pl(dc(c), 't')} = {dc(c)[0]}(t - {r[0]})(t - {r[1]})$. $v = 0$ at $t = {r[0]}$ and $t = {r[1]}$."),
             ("Зогсох агшинд хурд ямар байх вэ?", "What is the velocity at a moment of rest?"), [dk(ps(c, "t"), 0, u, "t") for u in r])


PTS = [([(0, 0), (2, 20), (3, 20), (5, 10), (6, 10)], (0, 6), (0, 25)), ([(0, 10), (1, 25), (3, 15), (4, 15), (6, 20)], (0, 6), (0, 25)), ([(0, 20), (2, 10), (3, 10), (4, 25), (6, 5)], (0, 6), (0, 25))]


@G.kind("figure", 2, [0, 1, 2])
def _(i):
    p, x, y = PTS[i]
    k = [Q(d - b, c - a) for (a, b), (c, d) in zip(p, p[1:])]
    ask = [(4, "v"), (2, "v"), (5, "v")][i][0]
    v = sl(p, ask)
    oth = [u for u in dict.fromkeys(k) if u != v]
    fig = dfig(("Хугацаа t, с", "Time t, s"), ("Байрлал s, м", "Position s, m"), x, y, 1, 5, paths=[fp(*p)])
    return P(f"Зурагт шулуунаар хөдөлж буй биеийн байрлалыг өгчээ. $t = {ask}$ с үеийн хурдыг м/с-ээр, тэмдэгтэй нь бичээрэй.", f"The figure shows the position of a body moving along a line. Write its velocity at $t = {ask}$ s in m/s, with its sign.",
             n(v), [(n(at(p, ask)), "position"), (n(-v), "sign", ("График уруудаж байвал хурд сөрөг.", "Where the graph goes down, the velocity is negative.")), (n(oth[0]), "misread", ("Өөр хэрчмийн налалтыг уншжээ.", "The slope of another segment was read.")), (n(at(p, ask) / ask), "arith", ("Байрлалыг хугацаанд хуваажээ. Тухайн хэрчмийн налалтыг олно.", "The position was divided by the time. Find the slope of the segment."))],
             (f"$t = {ask}$ байх хэрчмийн налалт ${rat(v)}$, хурд нь ${rat(v)}$ м/с.", f"The segment that contains $t = {ask}$ has slope ${rat(v)}$, so the velocity is ${rat(v)}$ m/s."),
             ("Хурд нь байрлалын графикийн налалт.", "The velocity is the slope of the position graph."), [f"Eq(Rational({[(d-b) for (a, b), (c, d) in zip(p, p[1:]) if a < ask < c][0]}, {[(c-a) for (a, b), (c, d) in zip(p, p[1:]) if a < ask < c][0]}), {S(v)})"], fig=fig)


VT = [([(0, 2), (1, 4), (5, -4), (6, -4)], 3, 1, 5), ([(0, -2), (1, -4), (5, 4), (6, 4)], 3, 1, 5), ([(0, 3), (2, 4), (6, -4)], 4, 2, 6)]
AX = ("$t$ нь хугацаа (секунд), $v$ нь хурд (м/с).", "Here $t$ is the time in seconds and $v$ the velocity in m/s.")


@G.kind("figure", 3, [0, 1, 2])
def _(i):
    p, z, a, b = VT[i]
    dn = p[1][1] > 0
    w = [(n(a), "misread", (f"$t = {a}$ үед $v = {p[1][1]}$. Тэмдэг хараахан солигдоогүй тул бие чиглэлээ өөрчлөөгүй байна.", f"At $t = {a}$, $v = {p[1][1]}$. The sign has not changed yet, so the direction is still the same.")),
         (n(b), "misread", (f"$t = {b}$ үед $v = {p[2][1]}$. Бие аль хэдийн эргэж, буцаж яваа.", f"At $t = {b}$, $v = {p[2][1]}$. The body has already turned and is going back.")),
         (n(0), "misread", (f"$t = 0$ үед $v = {p[0][1]}$, хурдны тэмдэг солигдохгүй байна.", f"At $t = 0$, $v = {p[0][1]}$ and the velocity does not change its sign."))]
    return P(f"Зурагт шулуунаар хөдөлж буй биеийн $v(t)$ хурдны графикийг өгчээ. {AX[0]} Бие хэдэн секундийн үед эргэж буцах вэ?", f"The figure shows the velocity $v(t)$ of a body moving along a line. {AX[1]} At what second does the body turn back?",
             n(z), w, (f"Чиглэл солигдоход хурдны тэмдэг солигдоно. $t = {z}$ үед $v = 0$, түүний өмнө $v {'>' if dn else '<'} 0$, дараа нь $v {'<' if dn else '>'} 0$.", f"When the direction changes, the velocity changes its sign. At $t = {z}$, $v = 0$. Before that $v {'>' if dn else '<'} 0$ and after it $v {'<' if dn else '>'} 0$."),
             ("Хурдны тэмдэг хаана солигдож байна вэ?", "Where does the velocity change its sign?"), [f"Eq({S(at(p, z))}, 0)", f"({S(at(p, z-Q(1, 2)))})*({S(at(p, z+Q(1, 2)))}) < 0"], fig=gr([p], x=(0, 6), y=(-5, 5), xLabel="t", yLabel="v"))


@G.kind("figure", 2, [([(0, -3), (2, -5), (6, 3)], 5, 2, 6), ([(0, 5), (4, 3), (6, -3)], 2, 0, 4), ([(0, 4), (3, 4), (5, -2), (6, -2)], 4, 3, 5)])
def _(p, t, a, b):
    k, y = sl(p, t), at(p, t)
    u, v = at(p, a), at(p, b)
    oth = next(q for q in (Q(d - e, c - f) for (f, e), (c, d) in zip(p, p[1:])) if q != k)
    return P(f"Зурагт шулуунаар хөдөлж буй биеийн $v(t)$ хурдны графикийг өгчээ. {AX[0]} $t = {t}$ с үеийн хурдатгалыг $\\text{{м/с}}^2$-аар олоорой.", f"The figure shows the velocity $v(t)$ of a body moving along a line. {AX[1]} Find the acceleration at $t = {t}$ s, in $\\text{{m/s}}^2$.",
             n(k), [(n(y), "height", (f"Энэ нь $t = {t}$ үеийн хурд. Хурдатгал нь хурдны графикийн налалт.", f"That is the velocity at $t = {t}$. The acceleration is the slope of the velocity graph.")), (n(-k), "sign", ("Тэмдгийг алджээ. График өгсөж байна уу, уруудаж байна уу?", "The sign is wrong. Is the graph going up or down?")), (n(oth), "misread", ("Өөр хэрчмийн налалтыг уншжээ.", "The slope of another segment was read."))],
             (f"$t = {t}$ байх хэрчим ${pt(a, u)}$ цэгээс ${pt(b, v)}$ цэг хүрнэ. Налалт $\\frac{{{rat(v)} - {par(u)}}}{{{b} - {a}}} = {rat(k)}$.", f"The segment that contains $t = {t}$ goes from ${pt(a, u)}$ to ${pt(b, v)}$. Its slope is $\\frac{{{rat(v)} - {par(u)}}}{{{b} - {a}}} = {rat(k)}$."),
             ("Хурдатгал нь хурдны уламжлал.", "Acceleration is the derivative of velocity."), [f"Eq(Rational({v}-({u}), {b}-{a}), {S(k)})"], fig=gr([p], x=(0, 6), y=(-5, 5), xLabel="t", yLabel="v"))


@G.kind("modelling", 3, [(25, 20, 5), (15, 10, 3), (60, 20, 6)])
def _(h, u, t):
    v = u - 10 * t
    assert h + u * t - 5 * t * t == 0 and t > 0
    q = lambda x: (f"${x}$ м/с", f"${x}$ m/s")
    return P(f"Барилгын дээврээс дээш шидсэн бөмбөгийн өндөр $t$ секундийн дараа $h(t) = {h} + {u}t - 5t^2$ метр. Бөмбөг газарт ямар хурдтай унах вэ? Хурдны хэмжээг м/с-ээр, тэмдэггүй бичээрэй.", f"A ball is thrown upwards from the roof of a building. Its height after $t$ seconds is $h(t) = {h} + {u}t - 5t^2$ metres. How fast is it moving when it hits the ground? Write the speed, without a sign, in m/s.",
             q(-v), [(q(u), "arith", ("Энэ нь бөмбөгийг шидсэн агшны хурд.", "That is the speed at the moment of the throw.")), (q(10 * t), "arith", (f"Эхний ${u}$ м/с хурдыг тооцоогүй байна.", f"The starting velocity of ${u}$ m/s was left out.")), (q(u + 10 * t), "sign", ("$h'(t)$-ийн хоёр гишүүн эсрэг тэмдэгтэй.", "The two terms of $h'(t)$ have opposite signs."))],
             (f"$h(t) = 0$ үед $t = {t}$ (сөрөг шийд тохирохгүй). $h'(t) = {u} - 10t$, $h'({t}) = {v}$. Хурдны хэмжээ ${-v}$ м/с.", f"$h(t) = 0$ gives $t = {t}$ (the negative solution does not fit). $h'(t) = {u} - 10t$ and $h'({t}) = {v}$. The speed is ${-v}$ m/s."),
             ("Эхлээд бөмбөг хэзээ газарт хүрэхийг олоорой.", "First find when the ball reaches the ground."), [f"Eq({h}+{u}*{t}-5*{t}**2, 0)", dk(f"{h}+{u}*t-5*t**2", v, t, "t")])


@G.kind("multi-step", 3, [(4, 5), (6, 8), (2, 4)])
def _(b, T):
    c = [1, -b, 0]
    z = b // 2
    st, se = ev(c, z), ev(c, T)
    d = -st + se - st
    q = lambda x: (f"${rat(x)}$ м", f"${rat(x)}$ m")
    return P(f"Бие шулуунаар ${s_(c)}$ хуулиар хөдөлнө. Эхний ${T}$ секундэд нийт хэдэн метр зам туулсан бэ?", f"A body moves along a line with ${s_(c)}$. How many metres does it travel in total during the first ${T}$ seconds?",
             q(d), [(q(se), "position", ("Энэ нь хөдөлж эхэлсэн цэгээс холдсон зай. Бие замдаа эргэж буцсан.", "That is how far it ends from the start. The body turned back on the way.")), (q(se - st), "arith", ("Энэ нь зөвхөн буцаж эргэснээс хойшхи зам.", "That is only the distance after the turn.")), (q(-st), "arith", ("Энэ нь зөвхөн буцаж эргэх хүртэлх зам.", "That is only the distance before the turn.")), (q(se + st), "sign")],
             (f"$v(t) = 2t - {b}$, $t = {z}$ үед эргэнэ. $s(0) = 0$, $s({z}) = {rat(st)}$, $s({T}) = {rat(se)}$. Зам: ${rat(-st)} + {rat(se-st)} = {rat(d)}$ м.", f"$v(t) = 2t - {b}$, so it turns at $t = {z}$. $s(0) = 0$, $s({z}) = {rat(st)}$, $s({T}) = {rat(se)}$. The distance is ${rat(-st)} + {rat(se-st)} = {rat(d)}$ m."),
             ("Бие хэзээ эргэж буцахыг олоод, замыг хоёр хэсэгт бодоорой.", "Find when it turns and work out the two parts of the way."), [dk(ps(c, "t"), 0, z, "t"), f"Eq(Abs({S(st)}-0)+Abs({S(se)}-({S(st)})), {S(d)})"])


@G.kind("reverse", 3, [([2, 1, 0], 1, 7), ([1, 0, 0, 0], 0, 3), ([1, 0, 0, 0], 0, 6)])
def _(c, p, q):
    av = (ev(c, q) - ev(c, p)) / (q - p)
    t = sp.Symbol("t", positive=True)
    r = [x for x in sp.solve(sum(sp.Rational(k.p, k.q) * t ** (len(dc(c)) - 1 - i) for i, k in enumerate(dc(c))) - sp.Rational(av.p, av.q), t) if p < x < q][0]
    return P(f"Бие ${s_(c)}$ хуулиар хөдөлнө. ${p} \\le t \\le {q}$ завсрын ямар агшинд хурд нь энэ завсар дахь дундаж хурдтай тэнцэх вэ? $t$-г яг утгаар бичээрэй.", f"A body moves with ${s_(c)}$. At what moment of ${p} \\le t \\le {q}$ is its velocity equal to its average velocity over this interval? Write the exact value of $t$.",
             m(r), [(n(av), "arith", ("Энэ нь дундаж хурд. Агшныг асуусан.", "That is the average velocity. The question asks for the moment.")), (n(q), "arith", ("Завсрын төгсгөлд хурд дунджаас их байна.", "At the end of the interval the velocity is above the average.")), (n(p + Q(q - p, 2)), "arith", ("Дунд агшинд заавал тэнцэх албагүй. Тэгшитгэл бичээрэй.", "It need not happen in the middle. Write an equation.")), (n(2 * av), "arith"), (n(p), "arith", ("Завсрын эхэнд хурд дунджаас бага байна.", "At the start of the interval the velocity is below the average."))],
             (f"Дундаж хурд $\\frac{{{rat(ev(c, q))} - {rat(ev(c, p))}}}{{{q} - {p}}} = {rat(av)}$. ${pl(dc(c), 't')} = {rat(av)}$, эндээс $t = {L(r)}$.", f"The average velocity is $\\frac{{{rat(ev(c, q))} - {rat(ev(c, p))}}}{{{q} - {p}}} = {rat(av)}$. ${pl(dc(c), 't')} = {rat(av)}$, so $t = {L(r)}$."),
             ("$s'(t)$-г дундаж хурдтай тэнцүүлээрэй.", "Set $s'(t)$ equal to the average velocity."), [dk(ps(c, "t"), S(av), str(r), "t")])


@G.kind("modelling", 3, [(1, 6), (Q(3, 4), 9), (1, 10)])
def _(a, v):
    a = Q(a)
    va = f"{rat(2*a)}t"
    t = Q(v, 2 * a)
    d = v * t - a * t * t
    q = lambda x: (f"${rat(x)}$ м", f"${rat(x)}$ m")
    s1 = pl([a, 0, 0], "t")
    return P(f"Хоёр дугуйчин нэг цэгээс зэрэг, нэг зүгт хөдлөв. $t$ секундэд эхнийх нь $s_1 = {s1}$ метр, хоёр дахь нь $s_2 = {v}t$ метр явна. Хурд нь тэнцүү болох агшинд хоорондох зай хэдэн метр вэ?", f"Two cyclists start from one point at the same moment in the same direction. In $t$ seconds the first rides $s_1 = {s1}$ metres and the second $s_2 = {v}t$ metres. How many metres apart are they at the moment when their velocities are equal?",
             q(d), [(q(0), "position", ("Хурд тэнцүү байх нь байрлал тэнцүү гэсэн үг биш.", "Equal velocities do not mean equal positions.")), (q(v * t), "position", ("Энэ нь хоёр дахь дугуйчны туулсан зам.", "That is the distance ridden by the second cyclist.")), (q(t), "arith", ("Энэ нь секундээр илэрхийлсэн хугацаа.", "That is the time in seconds.")), (q(v), "arith", ("Энэ нь хурд.", "That is the velocity."))],
             (f"${va} = {v}$, $t = {rat(t)}$. ${v} \\cdot {rat(t)} - {rat(a*t*t)} = {rat(d)}$ м.", f"${va} = {v}$, so $t = {rat(t)}$. ${v} \\cdot {rat(t)} - {rat(a*t*t)} = {rat(d)}$ m."),
             ("Эхлээд хоёр хурдыг тэнцүүлж $t$-г олоорой.", "First set the two velocities equal and find $t$."), [dk(f"{v}*t-({S(a)})*t**2", 0, S(t), "t"), f"Eq({v}*{S(t)}-({S(a)})*{S(t)}**2, {S(d)})"])


@G.kind("explain", 3, [([1, -6, 0, 0], 1), ([1, -8, 0], 2), ([-1, 0, 12, 0], 1)])
def _(c, t):
    v, a = ev(dc(c), t), ev(dc(dc(c)), t)
    up = v * a > 0
    A_, B_ = ("хурдалж байна", "it is speeding up"), ("удааширч байна", "slowing down")
    A_ = ("хурдалж байна", "speeding up")
    good, bad = (A_, B_) if up else (B_, A_)
    return P(f"Бие шулуунаар ${s_(c)}$ хуулиар хөдөлнө. $t = {t}$ с үед бие хурдалж байна уу, удааширч байна уу? Хурд ба хурдатгалын тэмдгийг харьцуулаад бичээрэй.", f"A body moves along a line with ${s_(c)}$. At $t = {t}$ s, is it speeding up or slowing down? Compare the signs of the velocity and the acceleration.",
             good, [(bad, "sign", (f"$v({t}) = {rat(v)}$, $a({t}) = {rat(a)}$. Тэмдэг {'ижил' if up else 'эсрэг'} байна.", f"$v({t}) = {rat(v)}$ and $a({t}) = {rat(a)}$. The signs are {'the same' if up else 'opposite'}.")), (("тогтмол хурдтай байна", "moving at a constant velocity"), "arith", (f"$a({t}) = {rat(a)}$ тул хурд өөрчлөгдөж байна.", f"$a({t}) = {rat(a)}$, so the velocity is changing.")), (("зогссон байна", "at rest"), "arith", (f"$v({t}) = {rat(v)}$ тул бие зогсоогүй.", f"$v({t}) = {rat(v)}$, so it is not at rest."))],
             (f"$v({t}) = {rat(v)}$, $a({t}) = {rat(a)}$. " + ("Тэмдэг ижил тул хурдны хэмжээ өсөж, бие хурдалж байна." if up else "Тэмдэг эсрэг тул хурдны хэмжээ багасаж, бие удааширч байна."), f"$v({t}) = {rat(v)}$, $a({t}) = {rat(a)}$. " + ("The signs are the same, so the speed grows and the body is speeding up." if up else "The signs are opposite, so the speed gets smaller and the body is slowing down.")),
             ("Хурд ба хурдатгал ижил тэмдэгтэй бол хурдны хэмжээ өснө.", "If velocity and acceleration have the same sign, the speed grows."), [dk(ps(c, "t"), S(v), t, "t"), f"({S(v)})*({S(a)}) {'>' if up else '<'} 0", f"Eq(diff({ps(c, 't')}, t, 2).subs(t, {t}), {S(a)})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдаа, дүгнэлт, холимог бодлого", "Mistakes, claims and mixed problems"),
         ("Аль дүрмийг хэрэглэхээ шийдэхийн өмнө функцийн бүтцийг хараарай.", "Look at how the function is built before you decide on a rule."),
         ("Алдааг засаж, дүгнэлтийг шалгаж, уламжлалын санааг шинэ нөхцөлд хэрэглэх.", "Correct mistakes, test claims and use derivatives in unfamiliar settings."),
         ("$f'(a)$ бол тоо. Мэдэгдэхгүй бол үсгээр тэмдэглэж тэгшитгэл бичнэ.", "$f'(a)$ is a number. If it is unknown, name it with a letter and write an equation."))


@H.kind("find-the-mistake", 1, [(5, -2, 4, 2, ("Анударь", "Anudari")), (1, 2, 3, -2, ("Билгүүн", "Bilguun")), (7, -1, 3, 5, ("Энхжин", "Enkhjin"))])
def _(b, k, p, a, nm):
    t = f"{b} {'-' if k < 0 else '+'} {'' if abs(k) == 1 else abs(k)}x"
    i = b + k * a
    w = p * i ** (p - 1)
    v = w * k
    return P(f"$f(x) = ({t})^{p}$. {nm[0]} $f'(x) = {p}({t})^{p-1}$ гэж бичжээ. Алдааг засаж $f'({a})${gc(a)} зөв утгыг олоорой.", f"$f(x) = ({t})^{p}$. {nm[1]} wrote $f'(x) = {p}({t})^{p-1}$. Correct the mistake and find the right value of $f'({a})$.",
             n(v), [(n(w), "no-inner"), (n(k * i ** (p - 1)), "no-factor"), (n(i ** p), "height")],
             (f"Дотоод функцийн уламжлал ${k}$ дутуу байна. $f'({a}) = {p} \\cdot {par(i)}^{p-1} \\cdot {par(k)} = {v}$.", f"The derivative of the inside, ${k}$, is missing. $f'({a}) = {p} \\cdot {par(i)}^{p-1} \\cdot {par(k)} = {v}$."),
             (f"${t}$ илэрхийллийн уламжлал хэд вэ?", f"What is the derivative of ${t}$?"), [dk(f"({b}+({k})*x)**{p}", v, a)])


CL = [("$f(2) = g(2)$ бол $f'(2) = g'(2)$", "If $f(2) = g(2)$, then $f'(2) = g'(2)$", 1, "$f$ ба $g$ ижил функц бол үнэн. $f(x) = x$, $g(x) = 2$ бол $f(2) = g(2)$ боловч $f'(2) = 1$, $g'(2) = 0$.", "It is true when $f$ and $g$ are the same function. But for $f(x) = x$ and $g(x) = 2$, $f(2) = g(2)$ while $f'(2) = 1$ and $g'(2) = 0$.", ["Eq(diff(x, x), 1)", "Eq(diff(2*x**0, x), 0)"]),
      ("$g(x) = f(x) + 7$ бол бүх $x$-д $g'(x) = f'(x)$", "If $g(x) = f(x) + 7$, then $g'(x) = f'(x)$ for every $x$", 0, "Тогтмолын уламжлал $0$. График дээш шилжихэд налалт өөрчлөгдөхгүй.", "The derivative of a constant is $0$. Moving a graph up does not change its slopes.", ["Eq(simplify(diff(x**3+7, x) - diff(x**3, x)), 0)"]),
      ("$f$ нь $3$-р зэргийн олон гишүүнт бол $f'$ нь мөн $3$-р зэргийн олон гишүүнт", "If $f$ is a polynomial of degree $3$, then $f'$ is also a polynomial of degree $3$", 2, "Тэргүүлэх гишүүний хувьд $(ax^3)' = 3ax^2$, $a \\ne 0$. Иймд уламжлалын зэрэг үргэлж $2$.", "For the leading term $(ax^3)' = 3ax^2$ with $a \\ne 0$, so the degree of the derivative is always $2$.", ["Eq(degree(diff(5*x**3+x, x), x), 2)"])]


# what each claim assumes, and the reply to every wrong verdict (always, sometimes, never, linear only)
CP = [("$f$ ба $g$ нь бүх цэгт уламжлалтай функц. ", "$f$ and $g$ have a derivative at every point. "), ("$f$ нь бүх цэгт уламжлалтай функц. ", "$f$ has a derivative at every point. "), ("", "")]
CW = [{0: ("$f(x) = x$, $g(x) = 2$ функцийг авч шалгаарай.", "Test it with $f(x) = x$ and $g(x) = 2$."),
       2: ("$f$ ба $g$ ижил функц бол яах вэ?", "What if $f$ and $g$ are the same function?"),
       3: ("$f(x) = x$, $g(x) = 4 - x$ хоёулаа шугаман. Налалтыг нь харьцуулаарай.", "$f(x) = x$ and $g(x) = 4 - x$ are both linear. Compare their slopes.")},
      {1: ("Тогтмол $7$-гийн уламжлал хэд вэ? Энэ нь $f$ функцээс хамаарах уу?", "What is the derivative of the constant $7$? Does it depend on $f$?"),
       2: ("$f(x) = x^2$ функцийг авч шалгаарай.", "Test it with $f(x) = x^2$."),
       3: ("$f(x) = x^2$ шугаман биш. Түүнийг авч шалгаарай.", "$f(x) = x^2$ is not linear. Test it.")},
      {0: ("$f(x) = x^3$ функцийн уламжлалыг олоорой.", "Find the derivative of $f(x) = x^3$."),
       1: ("Дифференциалчлахад хамгийн том илтгэгч хэрхэн өөрчлөгдөх вэ?", "What happens to the highest exponent when you differentiate?"),
       3: ("Шугаман функцийн зэрэг $3$ биш.", "A linear function does not have degree $3$.")}]


@H.kind("explain", 2, [0, 1, 2])
def _(i):
    a, e, r, wm, we, ch = CL[i]
    return P(f"{CP[i][0]}«{a}» гэсэн өгүүлбэр үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"{CP[i][1]}Is this statement always, sometimes or never true? “{e}.”",
             AST[r], [*((AST[j], "example", CW[i][j]) for j in range(3) if j != r), (("зөвхөн шугаман функцийн хувьд үнэн", "true only for linear functions"), "example", CW[i][3])],
             (wm, we), ("Хоёр энгийн функц авч уламжлалыг нь олоорой.", "Take two simple functions and find their derivatives."), ch)


@H.kind("multi-step", 3, [((1, 2, 4), 2), ((-1, 3, 4), 3), ((0, 2, 5, -1), 2)])
def _(r, a):
    f = "".join("x" if q == 0 else f"({bx(q)})" for q in r)
    ot = [q for q in r if q != a]
    v = 1
    for q in ot:
        v *= a - q
    s = "*".join(f"(x-({q}))" for q in r)
    pr_ = " \\cdot ".join(par(a - q) for q in ot)
    return P(f"$P(x) = {f}$. Хаалтыг задлахгүйгээр $P'({a})${ac(a)} олоорой.", f"$P(x) = {f}$. Find $P'({a})$ without expanding the brackets.",
             n(v), [("$0$", "height", (f"Энэ нь $P({a})$ утга.", f"That is the value $P({a})$.")), (n(-v), "sign"), ("$1$", "split-product"), (n(sum(a - q for q in ot)), "arith", ("Үлдсэн хаалтуудын утгыг нэмжээ. Үржүүлэх ёстой.", "The values of the other brackets were added. They should be multiplied."))],
             (f"Үржвэрийн дүрмээр гарах нэмэгдэхүүнүүдээс $({bx(a)})$ үлдсэн нь бүгд $x = {a}$ үед тэг. Зөвхөн $({bx(a)})$ дифференциалчлагдсан нэмэгдэхүүн үлдэнэ: ${pr_} = {v}$.", f"Every term of the product rule that still contains $({bx(a)})$ is zero at $x = {a}$. Only the term in which $({bx(a)})$ was differentiated is left: ${pr_} = {v}$."),
             (f"$P(x) = ({bx(a)}) \\cdot Q(x)$ гэж бичээд үржвэрийн дүрмийг хэрэглээрэй.", f"Write $P(x) = ({bx(a)}) \\cdot Q(x)$ and use the product rule."), [dk(s, v, a)])


@H.kind("reverse", 3, [("f'(1)x^2 + 3x", 1, -3, "c = 2c + 3", "(-3)*x**2+3*x", (3, Q(-3, 2), 5)), ("f'(1)x^3 - 8x", 1, 4, "c = 3c - 8", "4*x**3-8*x", (-4, -8, Q(8, 3))), ("f'(2)x^2 + 6x", 2, -2, "c = 4c + 6", "(-2)*x**2+6*x", (2, -6, 6))])
def _(t, a, c, w, s, bad):
    ms = [("sign",), ("arith", (f"$x = {a}$ орлуулсны дараа гарах тэгшитгэлийг дахин бодоорой.", f"Solve again the equation you get after putting in $x = {a}$.")), ("arith", (f"$f'({a})$ тэгшитгэлийн хоёр талд бий.", f"$f'({a})$ appears on both sides."))]
    return P(f"$f(x) = {t}$ бол $f'({a})${ac(a)} олоорой.", f"$f(x) = {t}$. Find $f'({a})$.",
             n(c), [(n(b), *k) for b, k in zip(bad, ms)],
             (f"$f'({a}) = c$ гэж тэмдэглэнэ. $f(x)$-ийг дифференциалчлаад $x = {a}$ орлуулахад ${w}$, эндээс $c = {c}$.", f"Let $f'({a}) = c$. Differentiating $f(x)$ and putting in $x = {a}$ gives ${w}$, so $c = {c}$."),
             (f"$f'({a})$ бол тоо. Түүнийг $c$ гэж бичээрэй.", f"$f'({a})$ is just a number. Call it $c$."), [dk(s, c, a)])


LD = [("\\frac{f(3 + 2h) - f(3)}{h}", 3, 4, 8, 2, "\\frac{f(3 + 2h) - f(3)}{h} = 2 \\cdot \\frac{f(3 + 2h) - f(3)}{2h}", "(f(3+2*h)-f(3))/h"), ("\\frac{f(1 - h) - f(1)}{h}", 1, 6, -6, -1, "\\frac{f(1 - h) - f(1)}{h} = -\\frac{f(1 - h) - f(1)}{-h}", "(f(1-h)-f(1))/h"), ("\\frac{f(2 + h) - f(2 - h)}{h}", 2, -5, -10, 2, "\\frac{f(2 + h) - f(2)}{h} + \\frac{f(2 - h) - f(2)}{-h}", "(f(2+h)-f(2-h))/h")]


@H.kind("multi-step", 4, [0, 1, 2])
def _(i):
    t, a, d, r, k, w, s = LD[i]
    e, w2 = s, w if i < 2 else f"{t} = {w}"
    F2 = lambda u: f"({d}*(({u})-({a})) + (({u})-({a}))**2)"
    chk = re.sub(r"f\(([^()]*)\)", lambda z: F2(z[1]), e)
    return P(f"$f'({a}) = {d}$ бол ${lm(0, t, x='h')}$ хязгаарыг олоорой.", f"$f'({a}) = {d}$. Find ${lm(0, t, x='h')}$.",
             n(r), [(n(d), "no-inner", ("Хүртвэр дэх аргументын өөрчлөлт $h$-тэй тэнцүү биш байна.", "The change of the input in the numerator is not equal to $h$.")), ("$0$", "arith", ("$\\frac{0}{0}$ хэлбэр нь $0$ гэсэн хариу биш.", "The form $\\frac{0}{0}$ is not the answer $0$.")), (n(-r), "sign") if abs(r) != abs(d) else (n(2 * d), "arith", ("Аргументын өөрчлөлт $-h$, $2h$ биш.", "The input changes by $-h$, not by $2h$.")), (n(Q(d, 2)), "upside-down")],
             (f"${w2}$. Тодорхойлолт ёсоор хязгаар нь ${r}$.", f"${w2}$. By the definition the limit is ${r}$."),
             ("Хуваарийг хүртвэр дэх аргументын өөрчлөлттэй ижил болгоорой.", "Make the denominator equal to the change of the input in the numerator."), [f"Eq(limit(expand({chk})/1, h, 0), {r})"])


@H.kind("figure", 3, [([(-5, -4), (-1, 4), (5, 1)], 3, "xf(x)"), ([(-4, 5), (0, -3), (5, 2)], 2, "x^2f(x)"), ([(-6, 3), (-3, 3), (3, -3), (6, 0)], -1, "xf(x)")])
def _(p, a, t):
    k, y = sl(p, a), at(p, a)
    sq = t[1] == "^"
    u, du = (a * a, 2 * a) if sq else (a, 1)
    r = du * y + u * k
    return P(f"Зурагт $y = f(x)$ графикийг өгчээ. $h(x) = {t}$ бол $h'({a})${ac(a)} олоорой.", f"The figure shows the graph of $y = f(x)$. If $h(x) = {t}$, find $h'({a})$.",
             n(r), [(n(du * k), "split-product"), (n(u * k), "half-product"), (n(du * y), "half-product"), (n(u * y), "height", (f"Энэ нь $h({a})$ утга.", f"That is the value $h({a})$.")), (n(r + 1), "arith")],
             (f"$h'(x) = {'2x' if sq else ''}f(x) + {'x^2' if sq else 'x'}f'(x)$. Графикаас $f({a}) = {rat(y)}$, $f'({a}) = {rat(k)}$. Иймд $h'({a}) = {rat(du*y)} {sg(u*k)} = {rat(r)}$.", f"$h'(x) = {'2x' if sq else ''}f(x) + {'x^2' if sq else 'x'}f'(x)$. From the graph $f({a}) = {rat(y)}$ and $f'({a}) = {rat(k)}$. So $h'({a}) = {rat(du*y)} {sg(u*k)} = {rat(r)}$."),
             (f"$x = {a}$ дээр графикаас өндөр ба налалтыг хоёуланг нь уншаарай.", f"At $x = {a}$ read both the height and the slope."), [dk(f"x{'**2' if sq else ''}*({S(k)}*(x-({a}))+({S(y)}))", S(r), a)], fig=gr([p]))


@H.kind("reverse", 4, [("x^2", "x**2", 1, 1), ("x^3 + 2", "x**3+2", -1, 1), ("\\sqrt{x}", "sqrt(x)", 4, 1)])
def _(t, s, p, _z):
    e = sp.sympify(s)
    y, a = Q(e.subs("x", p)), Q(sp.diff(e).subs("x", p))
    b = y - a * p
    f = f"\\begin{{cases}} {t}, & {'0 < ' if 'sqrt' in t else ''}x \\le {p} \\\\ ax + b, & x > {p} \\end{{cases}}"
    return P(f"$f(x) = {f}$ функц $x = {p}$ дээр уламжлалтай. $(a,\\ b)$ хосыг олоорой.", f"$f(x) = {f}$ has a derivative at $x = {p}$. Find the pair $(a,\\ b)$.",
             pr(a, b), [(pr(a, y), "height", (f"${rat(y)}$ нь $x = {p}$ үеийн утга, $b$ биш.", f"${rat(y)}$ is the value at $x = {p}$, not $b$.")), (pr(a, -b), "sign", ("$b$-гийн тэмдгийг алджээ. Залгах цэг дээр хоёр утгыг жишээрэй.", "The sign of $b$ was lost. Compare the two values at the joint.")), (pr(y, 0), "height", ("$a$-гийн оронд функцийн утгыг авчээ. $a$ нь уламжлалын утга.", "The value of the function was taken for $a$. But $a$ is the value of the derivative.")), (pr(-a, b), "sign", ("$a$-гийн тэмдгийг алджээ.", "The sign of $a$ was lost."))],
             (f"Налалт тэнцүү: $a = {rat(a)}$. Утга тэнцүү: ${rat(y)} = {rat(a*p)} + b$, $b = {rat(b)}$.", f"Equal slopes: $a = {rat(a)}$. Equal values: ${rat(y)} = {rat(a*p)} + b$, so $b = {rat(b)}$."),
             ("Залгах цэг дээр утга нь ч, налалт нь ч тэнцүү байх ёстой.", "At the joint both the values and the slopes must agree."), [dk(s, S(a), p), f"Eq({S(a)}*({p})+({S(b)}), {S(y)})"])


SY = [("f(-x) = f(x)", 2, 5, -2, -5, "-f'(-x) = f'(x)", "x**2*Rational(5,4)"), ("f(-x) = -f(x)", 3, 4, -3, 4, "-f'(-x) = -f'(x)", "x**3*Rational(4,27)"), ("f(4 - x) = f(x)", 1, 6, 3, -6, "-f'(4 - x) = f'(x)", "-3*(x-2)**2")]


@H.kind("reverse", 4, [0, 1, 2])
def _(i):
    t, a, d, b, r, w, s = SY[i]
    o = -d if r == d else d
    return P(f"Бүх $x$-д ${t}$ бөгөөд $f'({a}) = {d}$. $f'({b})${ac(b)} олоорой.", f"${t}$ for every $x$, and $f'({a}) = {d}$. Find $f'({b})$.",
             n(r), [(n(o), "no-inner", ("Дотоод функцийн уламжлал $-1$ хаана орохыг шалгаарай.", "Check where the derivative of the inside, $-1$, comes in.")), ("$0$", "arith", ("Тэнцэтгэлийн хоёр талыг дифференциалчилж шалгаарай.", "Differentiate both sides of the equality and check.")), (n(b), "arith", ("Энэ нь $f'$-д орсон тоо, утга нь биш.", "That is the number that goes into $f'$, not its value.")), (n(-b), "arith", ("Энэ нь $f'$-ийн утга биш. Тэнцэтгэлийг дифференциалчлаарай.", "That is not a value of $f'$. Differentiate the equality."))],
             (f"Хоёр талыг дифференциалчилбал ${w}$. $x = {a}$ үед $f'({b}) = {r}$.", f"Differentiating both sides gives ${w}$. At $x = {a}$ this gives $f'({b}) = {r}$."),
             ("Зүүн талыг давхар функцийн дүрмээр дифференциалчлаарай.", "Differentiate the left side with the chain rule."), [dk(s, d, a), dk(s, r, b)])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү боловч зөвхөн энэ сэдвийн мэдлэгээр бодогдоно.", "Hard, but everything needed is in this unit."),
         ("Уламжлалын санааг шинэ хэлбэрийн бодлогод хэрэглэх.", "Use derivatives in problems of a new kind."),
         ("Уламжлалыг тодорхойлолтоор эсвэл дүрмээр олохын аль нь хялбар болохыг бодоорой.", "Think whether the definition or a rule is the easier way."))


@X.kind("multi-step", 5, [(1, 10), (1, 20), (-1, 8)])
def _(e, k):
    f = f"(1 {'+' if e > 0 else '-'} x)(1 {'+' if e > 0 else '-'} 2x) \\cdots (1 {'+' if e > 0 else '-'} {k}x)"
    r = e * k * (k + 1) // 2
    return P(f"$P(x) = {f}$ нь ${k}$ хаалтын үржвэр. $P'(0)$-ийг олоорой.", f"$P(x) = {f}$ is a product of ${k}$ brackets. Find $P'(0)$.",
             n(r), [("$1$", "height", ("Энэ нь $P(0)$ утга.", "That is the value $P(0)$.")), (n(-r), "sign"), (n(e * k), "arith", ("Хаалт бүрийн $x$-ийн коэффициент өөр өөр.", "The coefficient of $x$ is different in each bracket.")), (n(r - e * k), "arith", ("Сүүлийн хаалтыг орхижээ.", "The last bracket was left out."))],
             (f"Ээлжлэн дифференциалчлахад $x = 0$ үед бусад хаалт бүгд $1$. Иймд $P'(0) = {'' if e > 0 else '-('}1 + 2 + \\ldots + {k}{'' if e > 0 else ')'} = {r}$.", f"When one bracket is differentiated, all the others equal $1$ at $x = 0$. So $P'(0) = {'' if e > 0 else '-('}1 + 2 + \\ldots + {k}{'' if e > 0 else ')'} = {r}$."),
             ("Эхлээд хоёр, дараа нь гурван хаалттай үед бодоод зүй тогтлыг хараарай.", "Try it with two brackets, then with three, and look for the pattern."), [dk("*".join(f"(1+({e*j})*x)" for j in range(1, k + 1)), r, 0)])


@X.kind("multi-step", 5, [(3, 2, 4), (2, -5, 3), (-4, 6, 2)])
def _(k, d, a):
    r = d + k * a
    t = f"f(x + y) = f(x) + f(y) {'-' if k < 0 else '+'} {abs(k)}xy"
    return P(f"Дурын $x$, $y$ тоонд ${t}$ бөгөөд $f'(0) = {d}$. $f'({a})${ac(a)} олоорой.", f"${t}$ for all numbers $x$ and $y$, and $f'(0) = {d}$. Find $f'({a})$.",
             n(r), [(n(d), "arith", (f"${k}xy$ гишүүний нөлөөг тооцоогүй байна.", f"The effect of the term ${k}xy$ was left out.")), (n(k * a), "arith", ("$f'(0)$-ийг нэмээгүй байна.", "$f'(0)$ was not added.")), (n(d - k * a), "sign"), (n(d + k), "arith", (f"$x = {a}$-г орлуулаагүй байна.", f"$x = {a}$ was not put in."))],
             (f"$y = h$ гэвэл $\\frac{{f(x+h) - f(x)}}{{h}} = \\frac{{f(h)}}{{h}} {'-' if k < 0 else '+'} {abs(k)}x$. $x = y = 0$ гэвэл $f(0) = 0$ тул $\\frac{{f(h)}}{{h}} \\to f'(0) = {d}$. $f'({a}) = {d} {sg(k*a)} = {r}$.", f"With $y = h$, $\\frac{{f(x+h) - f(x)}}{{h}} = \\frac{{f(h)}}{{h}} {'-' if k < 0 else '+'} {abs(k)}x$. Putting $x = y = 0$ gives $f(0) = 0$, so $\\frac{{f(h)}}{{h}} \\to f'(0) = {d}$. $f'({a}) = {d} {sg(k*a)} = {r}$."),
             ("$y$-ийн оронд $h$ бичээд уламжлалын тодорхойлолтыг хэрэглээрэй.", "Write $h$ for $y$ and use the definition of the derivative."), [dk(f"({S(Q(k, 2))})*x**2+({d})*x", r, a), f"Eq(expand(({S(Q(k, 2))})*(x+y)**2+({d})*(x+y) - (({S(Q(k, 2))})*x**2+({d})*x) - (({S(Q(k, 2))})*y**2+({d})*y)), ({k})*x*y)"])


@X.kind("multi-step", 5, [("sin", 60), ("sin", 0), ("cos", 30)])
def _(f, a):
    th = PI * a / 180
    e = (sp.cos if f == "sin" else lambda z: -sp.sin(z))(th)
    v = e * PI / 180
    s = f"{f}(pi*x/180)"
    o = {("sin", 60): sp.sqrt(3) * PI / 360, ("sin", 0): PI / 360, ("cos", 30): PI / 360}[(f, a)]
    return P(f"$x$ нь градусаар хэмжсэн өнцөг: $f(x) = \\{f} x^\\circ$. $x = {a}$ үед $f'(x)$-ийн яг утгыг олоорой.", f"Here $x$ is an angle measured in degrees: $f(x) = \\{f} x^\\circ$. Find the exact value of $f'(x)$ at $x = {a}$.",
             m(v), [(m(e), "no-inner", ("Уламжлалын томьёо радианд зориулагдсан. $x^\\circ = \\frac{\\pi x}{180}$ радиан.", "The rule is for radians. $x^\\circ$ is $\\frac{\\pi x}{180}$ radians.")), (m(e * 180 / PI), "upside-down", ("$\\frac{\\pi}{180}$-аар үржүүлэх ёстой, хуваахгүй.", "Multiply by $\\frac{\\pi}{180}$, do not divide.")), (m(o), "cos-sign") if o == -v else (m(o), "arith", ("Тригонометрийн функцийн утгыг шалгаарай.", "Check the value of the trigonometric function.")), (m(-v), "sign")],
             (f"$f(x) = \\{f}\\frac{{\\pi x}}{{180}}$, $f'(x) = {'' if f == 'sin' else '-'}\\frac{{\\pi}}{{180}}\\{'cos' if f == 'sin' else 'sin'}\\frac{{\\pi x}}{{180}}$. $x = {a}$ үед ${L(v)}$.", f"$f(x) = \\{f}\\frac{{\\pi x}}{{180}}$, $f'(x) = {'' if f == 'sin' else '-'}\\frac{{\\pi}}{{180}}\\{'cos' if f == 'sin' else 'sin'}\\frac{{\\pi x}}{{180}}$. At $x = {a}$ this is ${L(v)}$."),
             ("Градусыг радиан руу хөрвүүлж, дотоод функцийг олоорой.", "Change degrees to radians and find the inside function."), [dk(s, str(v), a)])


@X.kind("multi-step", 5, [(10, 1), (20, 1), (9, -1)])
def _(k, a):
    y, d = a ** k, k * a ** (k - 1)
    b = y - d * a
    e = lambda u, v: f"${pl([u, v])}$"
    return P(f"$x^{{{k}}}$ олон гишүүнтийг $({bx(a)})^2$-д хуваахад гарах үлдэгдлийг $ax + b$ хэлбэрээр бичээрэй. Урт хуваалт хийх шаардлагагүй.", f"Write the remainder when $x^{{{k}}}$ is divided by $({bx(a)})^2$ in the form $ax + b$. Long division is not needed.",
             e(d, b), [(n(y), "height", (f"Энэ нь $({bx(a)})$-д хуваахад гарах үлдэгдэл.", f"That is the remainder on division by $({bx(a)})$.")), (e(d, -b), "sign"), (e(d, y), "arith", (f"$x = {a}$ үед үлдэгдэл ${y}$-тэй тэнцүү байх ёстой.", f"At $x = {a}$ the remainder must be equal to ${y}$."))],
             (f"$x^{{{k}}} = ({bx(a)})^2Q(x) + ax + b$. $x = {a}$ орлуулбал ${'a' if a == 1 else '-a'} + b = {y}$. Дифференциалчлаад $x = {a}$ орлуулбал $a = {d}$. Иймд $b = {b}$.", f"$x^{{{k}}} = ({bx(a)})^2Q(x) + ax + b$. At $x = {a}$: ${'a' if a == 1 else '-a'} + b = {y}$. Differentiate and put in $x = {a}$ again: $a = {d}$. So $b = {b}$."),
             (f"Тэнцэтгэлийг бичээд, өөрийг нь болон уламжлалыг нь $x = {a}$ үед авч үзээрэй.", f"Write the identity and look at it, and at its derivative, at $x = {a}$."), [f"Eq(rem(x**{k}, (x-({a}))**2, x), {d}*x+({b}))"])


PARTS = [A, B, C, D, E, F_, G, H, X]
