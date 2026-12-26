# -*- coding: utf-8 -*-
"""Algebra 2 · Rational functions.

Skill: model with direct and inverse variation, read holes and asymptotes from
the factored form and from a graph, calculate with rational expressions, and
solve rational equations while watching the domain.
What goes wrong: "inverse" taken as subtraction, every zero of the denominator
called an asymptote, a term cancelled instead of a factor, the minus reaching
only one term, a root outside the domain kept, times added instead of rates.
Can do it: turns a story, a graph or a list of features into a rational
function and back, uses structure (a common part, a shift, a repeated factor)
instead of long algebra, and rejects what the domain does not allow.
"""
import re

from bank_kit import F, P, Part, Q, S, W, WHY, big, cube_fig, curve, dec, geo_fig, lin, plane, pt, rat, seg, table

UNIT, PREFIX = "rational-functions", "alg2-rf"
TITLE = ("Рационал функц", "Rational Functions")
BLURB = ("Шууд ба урвуу пропорционал хамаарал, асимптот ба цоорхой, рационал илэрхийллийн үйлдэл, рационал тэгшитгэл, ажил, хурд, хольцын бодлого.",
         "Direct and inverse variation, asymptotes and holes, operations on rational expressions, rational equations, and work, speed and mixture problems.")
MASTERY = {
    "skill": ("Урвуу пропорционал хамаарлыг загварчилж, рационал функцийн асимптот ба цоорхойг олж, рационал илэрхийлэл дээр үйлдэл хийж, рационал тэгшитгэлийг тодорхойлогдох мужийг нь шалгаж бодно.",
              "Model with inverse variation, find the asymptotes and holes of a rational function, calculate with rational expressions, and solve rational equations while checking the domain."),
    "mistakes": [
        ("Урвуу пропорционал хамаарлыг $y = k - x$ гэж бичих.", "Writing inverse variation as $y = k - x$."),
        ("Хуваарийн тэг бүрийг босоо асимптот гэж үзэх.", "Calling every zero of the denominator a vertical asymptote."),
        ("Үржигдэхүүний оронд нэмэгдэхүүнийг хураах.", "Cancelling a term of a sum instead of a factor."),
        ("Хасахдаа хоёр дахь хүртвэрийн зөвхөн эхний гишүүний тэмдгийг солих.", "Changing the sign of only the first term of the numerator being subtracted."),
        ("Хуваарийг тэг болгодог тоог шийд гэж бичих.", "Keeping a root that makes a denominator zero."),
        ("Хамтын ажилд хурдын оронд хугацааг нэмэх эсвэл дундажлах.", "Adding or averaging times instead of rates in shared work."),
    ],
    "canDo": ("Өгүүлбэр, график эсвэл шинж чанараас рационал функц зохиож, тэгшитгэлийг бүтцийг нь ашиглан бодоод, тодорхойлогдох мужид орохгүй шийдийг хасна.",
              "Build a rational function from a story, a graph or a list of features, solve equations by using their structure, and reject roots outside the domain."),
}
WHY.update({
    "treated-as-direct": ("Шууд пропорционал гэж бодсон байна. Урвуу үед $xy$ үржвэр тогтмол.", "That treats it as direct variation. In inverse variation the product $xy$ is constant."),
    "sum-kept-constant": ("Нийлбэрийг тогтмол гэж үзжээ. Урвуу үед үржвэр тогтмол.", "That keeps the sum constant. In inverse variation the product is constant."),
    "swapped-letters": ("Хоёр утгын байрыг сольжээ.", "The two values are swapped."),
    "halfway-answer": ("Энэ нь завсрын хариу. Асуултыг дахин уншаарай.", "This is a halfway result. Read the question again."),
    "root-sign": ("Тэмдэг буруу байна. Хариугаа бодлогын нөхцөлд орлуулж шалгаарай.", "The sign is wrong. Test your answer in the original problem."),
    "missed-value": ("Нэг утга дутуу байна.", "One value is missing."),
    "slip": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "kept-excluded": ("Энэ утгад хуваарь тэг болно, иймд шийд биш.", "This value makes a denominator zero, so it is not a solution."),
    "hole-called-asymptote": ("Хураагддаг үржигдэхүүн цоорхой үүсгэнэ, босоо асимптот үүсгэхгүй.", "A factor that cancels gives a hole, not a vertical asymptote."),
    "cancelled-terms": ("Нийлбэрийн гишүүнийг хураажээ. Зөвхөн үржигдэхүүнийг хураана.", "A term of a sum was cancelled. Only factors can be cancelled."),
    "upside-down": ("Хүртвэр, хуваарийг сольжээ.", "The numerator and denominator are swapped."),
})


# --- maths on the page -> sympy, so that a check reads what the pupil reads ---
def px(t):
    """LaTeX of an expression -> a sympy string: fractions, roots, powers, implied products."""
    t = t.strip("$").replace("\\left", "").replace("\\right", "").replace("\\cdot", "*").replace("\\div", "/").replace("\\ ", " ")
    pos = 0

    def group():
        nonlocal pos
        assert t[pos] == "{", t[pos:]
        depth, start = 0, pos + 1
        while True:
            depth += {"{": 1, "}": -1}.get(t[pos], 0)
            pos += 1
            if depth == 0:
                return px(t[start:pos - 1])
    out = []

    def put(s, value=True):
        if value and out and re.search(r"[\w)]$", out[-1]):
            out.append("*")
        out.append(s)
    while pos < len(t):
        c = t[pos]
        if t.startswith("\\frac", pos):
            pos += 5
            a = group()
            put(f"(({a})/({group()}))")
        elif t.startswith("\\sqrt", pos):
            pos += 5
            n = "2"
            if t[pos] == "[":
                n, pos = t[pos + 1:t.index("]", pos)], t.index("]", pos) + 1
            put(f"root({group()}, {n})")
        elif c == "^":
            pos += 1
            if t[pos] == "{":
                e = group()
            else:
                e, pos = t[pos], pos + 1
            out.append(f"**({e})")
        elif c == "(":
            put("(")
            pos += 1
        elif c.isdigit():
            m = re.match(r"\d+(?:\.\d+)?", t[pos:]).group(0)
            put(m)
            pos += len(m)
        elif c.isalpha():
            put(c)
            pos += 1
        elif c == " ":
            pos += 1
        else:
            assert c in "+-*/)", (c, t)
            out.append(c)
            pos += 1
    return "".join(out)


def same(a, b):
    """a and b, both as printed, are the same expression."""
    return f"Eq(simplify(({px(a)}) - ({px(b)})), 0)"


def at(e, v, r, x="x"):
    """The printed expression e has the value r at x = v."""
    return f"Eq(({px(e)}).subs({x}, {rq(v)}), {rq(r)})"


def rq(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def solved(l, r, *vals, x="x"):
    """The printed equation l = r has exactly these solutions (solve drops the excluded ones)."""
    return f"Eq(FiniteSet(*solve(({px(l)}) - ({px(r)}), {x})), FiniteSet({', '.join(rq(v) for v in vals)}))"

# --- writing ---------------------------------------------------------------
def m(t):
    return f"${t}$"


def n_(v):
    return f"${rat(v)}$"


def fx(a):
    """The factor that is zero at x = a."""
    return "x" if a == 0 else f"({lin(1, -a)})"


def bare(a):
    return lin(1, -Q(a))


def quad(a, b, c):
    """ax^2 + bx + c."""
    t = ("" if a == 1 else "-" if a == -1 else str(a)) + "x^2"
    if b:
        t += (" + " if b > 0 else " - ") + ("" if abs(b) == 1 else str(abs(b))) + "x"
    return t + (f" {'+' if c > 0 else '-'} {abs(c)}" if c else "")


def prod(p, q):
    return quad(1, -(p + q), p * q)


def xs(*v, x="x"):
    return "$" + ",\\ ".join(f"{x} = {rat(a)}" for a in v) + "$"


def ys(v):
    return f"$y = {rat(v)}$"


def pts_(*p):
    return "$" + ",\\ ".join(pt(*q) for q in p) + "$"


def over(k, d):
    """k/d with the minus in front."""
    return F(k, d) if k > 0 else "-" + F(-k, d)


def plus(k, d):
    """The term k/d after another one."""
    return f"{'+' if k > 0 else '-'} {F(abs(k), d)}"


def pole(k, a=0, b=0):
    return lambda t: None if abs(t - a) < 1e-9 else float(k) / (t - a) + float(b)


def hyper(k, a, b, x, y):
    """Both branches of y = k/(x - a) + b, drawn apart so that nothing joins across the asymptote."""
    f, e = pole(k, a, b), 0.02
    return (curve(f, (x[0], a - e), y, 160) if x[0] < a else []) + (curve(f, (a + e, x[1]), y, 160) if x[1] > a else [])


def u(v, mn, en, one=None):
    return (f"${rat(v)}$ {mn}", f"${rat(v)}$ {one if one and v == 1 else en}")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Урвуу пропорционал хамаарал", "Inverse variation"),
         ("Урвуу үед $xy$ үржвэр, шууд үед $\\frac{y}{x}$ харьцаа тогтмол.", "In inverse variation the product $xy$ is constant, in direct variation the ratio $\\frac{y}{x}$ is."),
         ("Урвуу пропорционал хамаарлыг хүснэгт, график, хувиар таньж, тогтмолыг нь олох.", "Recognise inverse variation in a table, a graph or a percentage and find its constant."),
         ("Мэдэгдэж байгаа хосоос $k = xy$-ийг олоод, $y = \\frac{k}{x}$-д орлуулна.", "Find $k = xy$ from a known pair and put it into $y = \\frac{k}{x}$."))


@A.kind("direct", 1, [(3, 16, 8, 4), (5, 12, -4, 10), (-6, 8, 3, 12)])
def _(x1, y1, x2, y3):
    k = x1 * y1
    p, q = Q(k, x2), Q(k, y3)
    a = lambda s, t: f"$p = {rat(s)},\\ q = {rat(t)}$"
    T = table(["$x$", m(x1), m(x2), "$q$"], [["$y$", m(y1), "$p$", m(y3)]])
    return P(f"$y$ нь $x$-т урвуу пропорционал. Хүснэгтийн $p$, $q$-г олоорой.{T}", f"$y$ varies inversely with $x$. Find $p$ and $q$ in the table.{T}",
             a(p, q), [(a(Q(y1 * x2, x1), Q(x1 * y3, y1)), "treated-as-direct"), (a(x1 + y1 - x2, x1 + y1 - y3), "sum-kept-constant"), (a(q, p), "swapped-letters")],
             (f"$k = {x1 if x1 > 0 else f'({x1})'} \\cdot {y1} = {k}$. $p = {F(k, x2)} = {rat(p)}$, $q = {F(k, y3)} = {rat(q)}$.",) * 2,
             ("Нэгдүгээр баганаас $xy$ үржвэрийг олоорой.", "Find the product $xy$ from the first column."), [f"Eq({rq(p)}*({x2}), {k})", f"Eq({rq(q)}*({y3}), {k})", f"Eq(({x1})*({y1}), {k})"])


@A.kind("compare", 1, [((2, 3, 6), 36, 1), ((1, 2, 4), 16, 0), ((1, 3, 6), -18, 2)])
def _(X, k, w):
    y = [Q(k, v) for v in X]
    s = {36: -2, 16: -3, -18: 2}[k]
    line = [y[0] + s * (v - X[0]) for v in X]
    sq = [Q(k * X[0], v * v) for v in X]
    rest = [line, sq]
    rows = [rest.pop(0) if i != w else y for i in range(3)]
    L = "uvw"
    T = table(["$x$", *map(m, X)], [[m(L[i]), *map(n_, rows[i])] for i in range(3)])
    others = [i for i in range(3) if i != w]
    return P(f"$u$, $v$, $w$ хэмжигдэхүүний зөвхөн нэг нь $x$-т урвуу пропорционал. Тэр хэмжигдэхүүнийг $x$-ээр илэрхийлсэн томьёог бичээрэй.{T}", f"Only one of $u$, $v$ and $w$ varies inversely with $x$. Write its formula in terms of $x$.{T}",
             f"${L[w]} = {over(k, 'x')}$",
             [(f"${L[others[0]]} = {lin(s, line[0] - s * X[0])}$", "sum-kept-constant", ("$x$ нэгээр өсөх бүрд энэ хэмжигдэхүүн ижил хэмжээгээр өөрчлөгдөнө. Энэ нь шугаман хамаарал.", "That quantity changes by the same amount each time $x$ grows by one. It is a linear relation.")),
              (f"${L[others[1]]} = {over(k * X[0], 'x^2')}$", "slip", ("Энэ хэмжигдэхүүн $x$-ийн квадратад урвуу пропорционал. $x$-тэй үржүүлсэн үржвэр нь тогтмол биш.", "That quantity varies inversely with the square of $x$. Its product with $x$ is not constant.")),
              (f"${L[w]} = {rat(Q(k, X[0] ** 2))}x$", "treated-as-direct")],
             (f"${L[w]}$-ийн мөрөнд $x$-тэй үржүүлсэн үржвэр бүр ${k}$: " + ", ".join(f"${v} \\cdot {f'({rat(t)})' if t < 0 else rat(t)}$" for v, t in zip(X, y)) + ".",
              f"For ${L[w]}$ every product with $x$ is ${k}$: " + ", ".join(f"${v} \\cdot {f'({rat(t)})' if t < 0 else rat(t)}$" for v, t in zip(X, y)) + "."),
             ("Багана бүрд $x$-ийг мөр бүрийн тоогоор үржүүлж, үржвэрүүдийг жишээрэй.", "In each column multiply $x$ by the number in each row and compare the products."),
             [f"Eq({v}*{rq(t)}, {k})" for v, t in zip(X, y)] + [f"Ne({X[0]}*{rq(r[0])}, {X[2]}*{rq(r[2])})" for r in (line, sq)])


@A.kind("figure", 2, [(3, 4, 17), (2, 9, 35), (5, 2, 13)])
def _(a, b, t):
    k = a * b
    return P(f"Зурагт $y = \\frac{{k}}{{x}}$ функцийн графикийн $x > 0$ байх хэсэг, түүн дээрх $A$ цэгийг харуулав. $B$ цэг мөн энэ график дээр байх бөгөөд $x$ координат нь ${t}$. Хоёр тал нь координатын тэнхлэг дээр, эсрэг хоёр орой нь $O(0,\\ 0)$ ба $B$ байх тэгш өнцөгтийн талбайг олоорой.",
             f"The figure shows the part of the graph of $y = \\frac{{k}}{{x}}$ with $x > 0$ and a point $A$ on it. The point $B$ is also on this graph and has $x$-coordinate ${t}$. A rectangle has two sides on the coordinate axes and opposite corners $O(0,\\ 0)$ and $B$. Find its area.",
             m(k), [(m(t * b), "slip", (f"$B$ цэгийн өндрийг $A$ цэгийнхтэй адил гэж үзжээ. $x = {t}$ үед $y$ өөр байна.", f"That uses the height of $A$ for $B$. At $x = {t}$ the value of $y$ is different.")),
                    (n_(Q(k, 2)), "slip", ("Энэ нь гурвалжны талбай. Тэгш өнцөгтийнх үүнээс хоёр дахин их.", "That is the area of a triangle. The rectangle is twice as large.")),
                    (n_(2 * (t + Q(k, t))), "slip", ("Энэ нь периметр. Талбайг асуусан.", "That is the perimeter. The question asks for the area.")), (n_(Q(k, t)), "halfway-answer")],
             (f"$k = {a} \\cdot {b} = {k}$. $B$ цэгийн өндөр ${F(k, t)}$, иймд талбай ${t} \\cdot {F(k, t)} = {k}$. График дээрх ямар ч цэгт талбай $k$-тай тэнцүү.", f"$k = {a} \\cdot {b} = {k}$. The height of $B$ is ${F(k, t)}$, so the area is ${t} \\cdot {F(k, t)} = {k}$. For any point of this graph the area equals $k$."),
             ("$A$ цэгийн координатаас $k$-г олоорой.", "Find $k$ from the coordinates of $A$."), [f"Eq({t}*Rational({a*b},{t}), {k})"],
             fig=plane(x=(-1, 10), y=(-1, 10), paths=curve(pole(k), (0.05, 10), (0, 10), 200), points=[(a, b, "A")]))


@A.kind("reverse", 2, [(4, 15, 9), (3, 20, 8), (-5, 12, 18)])
def _(d, y1, y2):
    x = Q(y2 * d, y1 - y2)
    k = x * y1
    up = d > 0
    return P(f"$y$ нь $x$-т урвуу пропорционал. $x$-ийн утгыг {W(abs(d), 'ins')} {'ихэсгэхэд' if up else 'багасгахад'} $y$-ийн утга {W(y1, 'abl')} ${y2}$ болж {'багасав' if up else 'ихсэв'}. $y = \\frac{{k}}{{x}}$ томьёоны $k$-г олоорой.",
             f"$y$ varies inversely with $x$. When $x$ is {'increased' if up else 'decreased'} by ${abs(d)}$, $y$ {'falls' if up else 'rises'} from ${y1}$ to ${y2}$. Find $k$ in the formula $y = \\frac{{k}}{{x}}$.",
             n_(k), [(n_(x), "halfway-answer", ("Энэ нь $x$-ийн эхний утга. $k$-г олохдоо $y$-ийн эхний утгаар үржүүлнэ.", "That is the first value of $x$. Multiply it by the first value of $y$ to get $k$.")),
                     (n_((x + d) * y1), "slip", ("$x$-ийн шинэ утгыг $y$-ийн хуучин утгаар үржүүлжээ. Нэг хосын хоёр утгыг авна.", "The new $x$ was multiplied by the old $y$. Both values must come from the same pair.")),
                     (n_(abs(d) * y1), "slip", ("$x$-ийн өөрчлөлтийг $x$-ийн утга гэж үзжээ.", "The change in $x$ was used as the value of $x$."))],
             (f"$x$-ийн эхний утгыг $a$ гэвэл ${y1}a = {y2}(a {'+' if up else '-'} {abs(d)})$. Эндээс $a = {rat(x)}$, $k = {rat(x)} \\cdot {y1} = {rat(k)}$.", f"Let $a$ be the first value of $x$: ${y1}a = {y2}(a {'+' if up else '-'} {abs(d)})$. So $a = {rat(x)}$ and $k = {rat(x)} \\cdot {y1} = {rat(k)}$."),
             ("Өөрчлөлтийн өмнөх ба дараах $xy$ үржвэрийг тэнцүүлээрэй.", "The product $xy$ is the same before and after the change."), [f"Eq({rq(x)}*{y1}, {k})", f"Eq(({rq(x)}+({d}))*{y2}, {k})", f"{rq(x)} > 0"])


@A.kind("reverse", 2, [(4, 10, 14), (6, 4, 9), (5, -2, 20)])
def _(x1, z1, x2):
    z = Q(z1 * x2, x1)
    return P(f"$y$ нь $x$-т, $z$ нь $y$-т урвуу пропорционал. $x = {x1}$ үед $z = {z1}$. $x = {x2}$ үед $z$-ийг олоорой.", f"$y$ varies inversely with $x$, and $z$ varies inversely with $y$. When $x = {x1}$, $z = {z1}$. Find $z$ when $x = {x2}$.",
             n_(z), [(n_(Q(z1 * x1, x2)), "slip", ("$z$-ийг $x$-т урвуу пропорционал гэж үзжээ. Хоёр удаа урвуу бол шууд болно.", "That makes $z$ vary inversely with $x$. Inverse twice gives direct variation.")),
                     (n_(z1 + x2 - x1), "slip", ("$x$-ийн нэмэгдсэн хэмжээг $z$ дээр нэмжээ. Пропорционал хамаарал нь үржвэрээр өөрчлөгдөнө.", "The increase of $x$ was added to $z$. Variation works by multiplying, not by adding.")),
                     (n_(z1 * x2), "slip", ("Тогтмолыг олохдоо $x$-ийн эхний утгад хуваах үлджээ.", "The division by the first value of $x$ was left out."))],
             (f"$y = \\frac{{a}}{{x}}$, $z = \\frac{{b}}{{y}} = \\frac{{b}}{{a}}x$, иймд $z$ нь $x$-т шууд пропорционал. Коэффициент нь ${rat(Q(z1, x1))}$, $z = {rat(z)}$.", f"$y = \\frac{{a}}{{x}}$ and $z = \\frac{{b}}{{y}} = \\frac{{b}}{{a}}x$, so $z$ varies directly with $x$. The coefficient is ${rat(Q(z1, x1))}$, which gives $z = {rat(z)}$."),
             ("$y$-ийг $x$-ээр, дараа нь $z$-ийг $x$-ээр илэрхийлээрэй.", "Write $y$ in terms of $x$, then $z$ in terms of $x$."), [f"Eq({rq(z)}/{x2}, Rational({z1},{x1}))"])


@A.kind("multi-step", 3, [(25, 1), (20, -1), (150, 1)])
def _(p, s):
    f = 1 / (1 + Q(s * p, 100))
    c = abs(f - 1) * 100
    pc = lambda v: f"${rat(v)}\\%$"
    new = f * 100
    wr = [(pc(p), "treated-as-direct", ("$x$-ийн өөрчлөлтийн хувийг шууд авчээ. $y$-ийн өөрчлөлтийн хувь үүнээс өөр.", "The percentage of $x$ was copied. The percentage for $y$ is different.")),
          (pc(new), "halfway-answer", ("Энэ нь $y$-ийн шинэ утга хуучныхаа хэдэн хувь болохыг заана. Өөрчлөлтийг асуусан.", "That is the new value of $y$ as a percentage of the old one. The question asks for the change.")),
          (pc(abs(100 - p)), "slip", (f"Энэ нь $100\\%$ ба ${p}\\%$-ийн ялгавар. $y$-ийн өөрчлөлтийг үржигчээс нь олно.", f"That is the difference of $100\\%$ and ${p}\\%$. The change of $y$ comes from its multiplier."))]
    return P(f"$y$ нь $x$-т урвуу пропорционал, хоёулаа эерэг. $x$-ийг ${p}\\%$-иар {'ихэсгэвэл $y$ хэдэн хувиар багасах' if s > 0 else 'багасгавал $y$ хэдэн хувиар ихсэх'} вэ?", f"$y$ varies inversely with $x$ and both are positive. $x$ is {'increased' if s > 0 else 'decreased'} by ${p}\\%$. By what percentage does $y$ {'decrease' if s > 0 else 'increase'}?",
             pc(c), wr, (f"$x$-ийг ${dec(1 + Q(s * p, 100))}$-ээр үржүүлсэн тул $y$ нь ${dec(1 + Q(s * p, 100))}$-д хуваагдана: $1 \\div {dec(1 + Q(s * p, 100))} = {dec(f)}$. Өөрчлөлт ${rat(c)}\\%$.".replace(f"${dec(1 + Q(s * p, 100))}$-ээр үржүүлсэн тул $y$ нь ${dec(1 + Q(s * p, 100))}$-д хуваагдана", f"үржүүлсэн тоо ${dec(1 + Q(s * p, 100))}$, $y$-ийг энэ тоонд хуваана"),
                          f"$x$ is multiplied by ${dec(1 + Q(s * p, 100))}$, so $y$ is divided by it: $1 \\div {dec(1 + Q(s * p, 100))} = {dec(f)}$. The change is ${rat(c)}\\%$."),
             ("$x = 100$, $y = 100$ гэж аваад бодож үзээрэй.", "Try it with $x = 100$ and $y = 100$."), [f"Eq((1+Rational({s*p},100))*(1-({s})*Rational({c.p},{100*c.q})), 1)"])


@A.kind("figure", 3, [(2, 4), (1, 5), (4, 3)])
def _(a, b):
    k = a * b
    return P("Зурагт $x > 0$ үед $y = ax$ ба $y = \\frac{k}{x}$ функцийн графикийг зурж, огтлолцлын цэгийг тэмдэглэжээ. $x < 0$ үед эдгээр график өөр нэг цэгт огтлолцоно. Тэр цэгийн координатыг олоорой.",
             "The figure shows the graphs of $y = ax$ and $y = \\frac{k}{x}$ for $x > 0$, with the point where they meet. For $x < 0$ the two graphs meet at one more point. Find its coordinates.",
             pts_((-a, -b)), [(pts_((-a, b)), "root-sign", ("Энэ цэг дээр $xy$ сөрөг. Харин $k$ эерэг.", "At that point $xy$ is negative, but $k$ is positive.")), (pts_((a, -b)), "root-sign", ("Энд $x$ эерэг байна. Бодлого $x < 0$ үеийг асуусан.", "Here $x$ is positive. The question is about $x < 0$.")), (pts_((-b, -a)), "swapped-letters", ("Координатуудыг сольжээ. Энэ цэг шулуун дээр байхгүй.", "The coordinates are swapped. That point is not on the straight line."))],
             (f"$ax = \\frac{{k}}{{x}}$-ээс $x^2 = \\frac{{k}}{{a}}$, иймд шийдүүд нь эсрэг тоо: ${a}$ ба ${-a}$. Шулуун эхийг дайрах тул $y$ нь ${-b}$.", f"$ax = \\frac{{k}}{{x}}$ gives $x^2 = \\frac{{k}}{{a}}$, so the solutions are opposite numbers: ${a}$ and ${-a}$. The line passes through the origin, so $y$ is ${-b}$."),
             ("Хоёр график хоёулаа координатын эхийн хувьд тэгш хэмтэй.", "Both graphs are symmetric about the origin."), [f"Eq(Rational({b},{a})*({-a}), {-b})", f"Eq({k}/({-a}), {-b})"],
             fig=plane(x=(-1, 7), y=(-1, 7), paths=curve(pole(k), (0.05, 7), (0, 7), 200) + curve(lambda t: b * t / a, (0, 7), (0, 7), 100), points=[(a, b)]))


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Пропорционал хамаарлын загвар", "Models with variation"),
         ("Томьёог үгээс нь бичиж, мэдэгдэж байгаа утгаар $k$-г олно.", "Write the formula from the words, then find $k$ from the known values."),
         ("Квадрат, язгуур, хэд хэдэн хувьсагч орсон пропорционал хамаарлыг загварчлах.", "Model variation with squares, roots and more than one variable."),
         ("«Шууд» гэсэн хэмжигдэхүүнийг хүртвэрт, «урвуу» гэснийг хуваарьт бичнэ.", "A quantity that varies directly goes in the numerator, inversely in the denominator."))


@B.kind("direct", 2, [(6, 2, 9, 8, 4), (3, 1, 12, 18, 3), (10, 5, -4, 4, 2)])
def _(x1, y1, z1, x2, y2):
    k = Q(z1 * y1 ** 2, x1)
    z = k * x2 / y2 ** 2
    return P(f"$z$ нь $x$-т шууд, $y$-ийн квадратад урвуу пропорционал. $x = {x1}$, $y = {y1}$ үед $z = {z1}$. $x = {x2}$, $y = {y2}$ үед $z$-ийг олоорой.", f"$z$ varies directly with $x$ and inversely with the square of $y$. When $x = {x1}$ and $y = {y1}$, $z = {z1}$. Find $z$ when $x = {x2}$ and $y = {y2}$.",
             n_(z), [(n_(Q(z1 * y1, x1) * x2 / y2), "slip", ("$y$-ийг квадрат зэрэгт дэвшүүлээгүй байна.", "$y$ was not squared.")), (n_(Q(z1, x1 * y1 ** 2) * x2 * y2 ** 2), "treated-as-direct", ("$y^2$-ийг хүртвэрт бичжээ. Урвуу хамааралтай тул хуваарьт бичнэ.", "$y^2$ was put in the numerator. It varies inversely, so it belongs in the denominator.")), (n_(Q(z1 * x2, x1)), "halfway-answer", ("Зөвхөн $x$-ийн өөрчлөлтийг тооцжээ. $y$ ч бас өөрчлөгдсөн.", "Only the change of $x$ was used. $y$ has changed too."))],
             (f"$z = \\frac{{kx}}{{y^2}}$. ${z1} = {F(f'{x1}k', y1 ** 2) if y1 > 1 else f'{x1}k'}$, $k = {rat(k)}$. $z = {F(f'{rat(k) if k > 0 else f'({rat(k)})'} \\cdot {x2}', y2 ** 2)} = {rat(z)}$.",) * 2,
             ("$z = \\frac{kx}{y^2}$ гэж бичээрэй.", "Start from $z = \\frac{kx}{y^2}$."), [f"Eq({rq(k)}*{x1}/{y1}**2, {z1})", f"Eq({rq(k)}*{x2}/{y2}**2, {rq(z)})"])


@B.kind("modelling", 2, [(3, 4, 1), (5, 9, 1), (8, 16, -1)])
def _(d, f, s):
    r = int(f ** 0.5)
    new = Q(d * r) if s > 0 else Q(d, r)
    ans = abs(new - d)
    M = lambda v: u(v, "м", "m")
    raw = abs((Q(d * f) if s > 0 else Q(d, f)) - d)
    return P(f"Чийдэнгийн гэрэлтүүлэг зайн квадратад урвуу пропорционал. Чийдэнгээс ${d}$ м зайд байсан хэмжигчийг {'холдуулахад' if s > 0 else 'ойртуулахад'} гэрэлтүүлэг ${f}$ дахин {'багасав' if s > 0 else 'ихсэв'}. Хэмжигчийг хэдэн метр {'холдуулсан' if s > 0 else 'ойртуулсан'} бэ?",
             f"The brightness of a small lamp varies inversely with the square of the distance. A meter ${d}$ m from the lamp is moved {'away' if s > 0 else 'closer'} and the brightness becomes ${f}$ times {'smaller' if s > 0 else 'greater'}. How many metres was the meter moved?",
             M(ans), [(M(new), "halfway-answer", ("Энэ нь чийдэн хүртэлх шинэ зай. Хэр зэрэг зөөснийг асуусан.", "That is the new distance from the lamp. The question asks how far the meter was moved.")), (M(raw), "slip", ("Зайг гэрэлтүүлэгтэй ижил тоо дахин өөрчилжээ. Хамаарал зайн квадратаар явна.", "The distance was changed by the same factor as the brightness. The relation uses the square of the distance.")), (M(d * f if s > 0 else Q(d, f)), "slip", ("Квадрат язгуур аваагүй, мөн анхны зайг хасаагүй байна.", "No square root was taken, and the first distance was not compared with the new one."))],
             (f"Гэрэлтүүлэг ${f} = {r}^2$ дахин өөрчлөгдсөн тул зай ${r}$ дахин өөрчлөгдөнө: шинэ зай ${rat(new)}$ м. Зөөсөн зай ${max(rat(new), str(d), key=lambda t: Q(t))} - {min(rat(new), str(d), key=lambda t: Q(t))} = {rat(ans)}$ м.", f"The brightness changes ${f} = {r}^2$ times, so the distance changes ${r}$ times: the new distance is ${rat(new)}$ m. It was moved ${max(rat(new), str(d), key=lambda t: Q(t))} - {min(rat(new), str(d), key=lambda t: Q(t))} = {rat(ans)}$ m."),
             ("Зай хэд дахин өөрчлөгдвөл квадрат нь өгсөн тоо дахин өөрчлөгдөх вэ?", "By what factor must the distance change so that its square changes by the given factor?"), [f"Eq((({rq(new)})/{d})**{2 * s}, {f})", f"Eq(Abs({rq(new)}-{d}), {rq(ans)})"])


@B.kind("figure", 2, [(6, 2, 4), (8, 1, 2), (5, 2, Q(5, 2))])
def _(v, p, w):
    k = v * p
    q = Q(k) / w
    A = lambda t: u(t, "атм", "atm")
    return P(f"Тогтмол температурт хийн даралт $P$ эзэлхүүн $V$-д урвуу пропорционал. Зурагт хамаарлын график, нэг хэмжилтийн цэгийг харуулав. Энэ хэмжилтийн дараа хийг ${dec(w)}$ л болтол шахвал даралт хэдэн атмосферээр (атм) нэмэгдэх вэ?",
             f"At constant temperature the pressure $P$ of a gas varies inversely with its volume $V$. The figure shows the graph and one measurement. After this measurement the gas is squeezed to ${dec(w)}$ L. By how many atmospheres (atm) does the pressure rise?",
             A(q - p), [(A(q), "halfway-answer", ("Энэ нь шинэ даралт. Хэдээр нэмэгдсэнийг асуусан.", "That is the new pressure. The question asks for the increase.")), (A(v - Q(w)), "slip", ("Энэ нь эзэлхүүний өөрчлөлт. Даралтын өөрчлөлтийг асуусан.", "That is the change in volume. The question asks about the pressure.")), (A(abs(p * Q(w) / v - p)), "treated-as-direct", ("Даралтыг эзэлхүүнд шууд пропорционал гэж бодсон байна.", "That treats the pressure as varying directly with the volume.")), (A(k), "halfway-answer", ("Энэ нь $PV$ үржвэр.", "That is the product $PV$."))],
             (f"Графикаас $PV = {v} \\cdot {p} = {k}$. $V = {dec(w)}$ үед $P = {rat(q)}$. Өсөлт ${rat(q)} - {p} = {rat(q - p)}$ атм.", f"From the graph $PV = {v} \\cdot {p} = {k}$. When $V = {dec(w)}$, $P = {rat(q)}$. The rise is ${rat(q)} - {p} = {rat(q - p)}$ atm."),
             ("Тэмдэглэсэн цэгээс $PV$ үржвэрийг олоорой.", "Find the product $PV$ from the marked point."), [f"Eq(Rational({k})/{rq(w)} - {p}, {rq(q - p)})"],
             fig=tuple(plane(x=(0, 10), y=(0, 8), paths=curve(pole(k), (0.05, 10), (0, 8), 200), points=[(v, p)], xLabel=a, yLabel=b) for a, b in (("V (л)", "P (атм)"), ("V (L)", "P (atm)"))))


@B.kind("multi-step", 3, [(3, 4, 2, 4), (2, 12, 3, 4), (5, -6, 2, 3)])
def _(a, b, x2, x3):
    f = lambda x: a * x + Q(b, x)
    return P(f"$y$ нь хоёр нэмэгдэхүүний нийлбэр: нэг нь $x$-т шууд, нөгөө нь $x$-т урвуу пропорционал. $x = 1$ үед $y = {rat(f(1))}$, $x = {x2}$ үед $y = {rat(f(x2))}$. $x = {x3}$ үед $y$-ийг олоорой.", f"$y$ is the sum of two parts: one varies directly with $x$ and the other inversely with $x$. When $x = 1$, $y = {rat(f(1))}$. When $x = {x2}$, $y = {rat(f(x2))}$. Find $y$ when $x = {x3}$.",
             n_(f(x3)), [(n_(f(1) + (f(x2) - f(1)) / (x2 - 1) * (x3 - 1)), "slip", ("Хамаарлыг шугаман гэж үзжээ. Хоёр дахь нэмэгдэхүүнд $x$ хуваарьт байна.", "That treats the relation as linear. In the second part $x$ is in the denominator.")), (n_(a * x3), "halfway-answer", ("Энэ нь зөвхөн шууд пропорционал хэсэг.", "That is only the part that varies directly.")), (n_(a * x3 + b), "slip", ("Урвуу хэсгийг $x$-д хуваагаагүй байна.", "The inverse part was not divided by $x$.")), (n_(b * x3 + Q(a, x3)), "swapped-letters", ("Хоёр коэффициентийг сольжээ.", "The two coefficients are swapped."))],
             (f"$y = ax + \\frac{{b}}{{x}}$. $a + b = {rat(f(1))}$, ${x2}a + \\frac{{b}}{{{x2}}} = {rat(f(x2))}$. Эндээс $a = {a}$, $b = {b}$, $y = {a} \\cdot {x3} {'+' if b > 0 else '-'} {F(abs(b), x3)} = {rat(f(x3))}$.", f"$y = ax + \\frac{{b}}{{x}}$. $a + b = {rat(f(1))}$ and ${x2}a + \\frac{{b}}{{{x2}}} = {rat(f(x2))}$. So $a = {a}$, $b = {b}$ and $y = {a} \\cdot {x3} {'+' if b > 0 else '-'} {F(abs(b), x3)} = {rat(f(x3))}$."),
             ("Хоёр өөр коэффициент авч, систем тэгшитгэл зохиогоорой.", "Use two different coefficients and write a system of equations."), [f"Eq(FiniteSet(*linsolve([a+b-({rq(f(1))}), {x2}*a+b/{x2}-({rq(f(x2))})], [a,b])), FiniteSet(({a},{b})))", f"Eq({a}*{x3}+Rational({b},{x3}), {rq(f(x3))})"])


@B.kind("reverse", 3, [("2", 1), ("3", -1), ("1.5", 1)])
def _(L, s):
    l = Q(L)
    T = lambda v: (f"${dec(v)}$ дахин", f"${dec(v)}$ times")
    return P(f"Чавхдасны дууны давтамж уртад нь урвуу, таталтын хүчний квадрат язгуурт шууд пропорционал. Чавхдасны уртыг ${L}$ дахин {'ихэсгэв' if s > 0 else 'багасгав'}. Давтамжийг хэвээр байлгахын тулд таталтын хүчийг хэд дахин {'ихэсгэх' if s > 0 else 'багасгах'} вэ?",
             f"The frequency of a string varies inversely with its length and directly with the square root of its tension. The string is made ${L}$ times {'longer' if s > 0 else 'shorter'}. How many times {'greater' if s > 0 else 'smaller'} must the tension be made to keep the same frequency?",
             T(l * l), [(T(l), "halfway-answer", ("Таталтын хүчний язгуур ийм тоо дахин өөрчлөгдөнө. Хүчийг өөрийг нь асуусан.", "That is the change in the square root of the tension. The question asks for the tension itself.")), ((f"$\\sqrt{{{L}}}$ дахин", f"$\\sqrt{{{L}}}$ times"), "slip", ("Язгуур авах биш, квадрат зэрэгт дэвшүүлэх ёстой.", "The factor must be squared, not put under a root.")), (T(l ** 3), "slip", ("Илүү нэг удаа үржүүлжээ. Язгуурыг арилгахад квадрат зэрэг хангалттай.", "That multiplies once too often. Squaring is enough to remove the root."))],
             (f"$f = \\frac{{k\\sqrt{{T}}}}{{l}}$. Давтамж хэвээр байхын тулд $\\sqrt{{T}}$ нь $l$-ийн адил ${L}$ дахин өөрчлөгдөнө. Иймд $T$ нь ${L}^2 = {dec(l * l)}$ дахин өөрчлөгдөнө.", f"$f = \\frac{{k\\sqrt{{T}}}}{{l}}$. For the same frequency $\\sqrt{{T}}$ must change ${L}$ times, just like $l$. So $T$ changes ${L}^2 = {dec(l * l)}$ times."),
             ("Томьёог бичээд, хүртвэр ба хуваарь ижил тоо дахин өөрчлөгдөх нөхцөлийг олоорой.", "Write the formula. The numerator and the denominator must change by the same factor."), [f"Eq(sqrt({rq(l * l)})/{rq(l)}, 1)"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: асимптот ба цоорхой", "Drill: asymptotes and holes"),
         ("График бүү зур. Эхлээд задалж, зөвхөн асуусан зүйлийг бичээрэй.", "Do not draw the graph. Factor first and write only what is asked."),
         ("Рационал функцийн асимптот ба цоорхойг томьёо, хүснэгтээс олох.", "Find asymptotes and holes from a formula or a table."),
         ("Хураагддаг үржигдэхүүн цоорхой, хуваарьт үлддэг үржигдэхүүн босоо асимптот үүсгэнэ.", "A factor that cancels gives a hole. A factor that stays in the denominator gives a vertical asymptote."))


@C.kind("stripped-drill", 1, [((2, -1), (3, 1), (1, 2), (-1, 4)), ((4, 3), (1, -5), (2, 1), (1, 6)), ((5, -2), (-1, 3), (2, 1), (5, 4))])
def _(a, b, c, d):
    g = lambda t: "(" + (lin(*t) if t[0] > 0 else f"{t[1]} - {'' if t[0] == -1 else -t[0]}x") + ")"
    f = F(g(a) + g(b), g(c) + g(d))
    N, D = a[0] * b[0], c[0] * d[0]
    v, z = Q(N, D), Q(a[1] * b[1], c[1] * d[1])
    return P(f"$f(x) = {f}$ функцийн хэвтээ асимптотын тэгшитгэлийг бичээрэй.", f"Write the equation of the horizontal asymptote of $f(x) = {f}$.",
             ys(v), [(ys(z), "slip", ("Энэ нь $f(0)$. Хэвтээ асимптотыг $x^2$-ын коэффициентуудаас олно.", "That is $f(0)$. The horizontal asymptote comes from the coefficients of $x^2$.")), (ys(-v), "root-sign", ("Тэмдэг буруу байна. $x^2$-ын хоёр коэффициентын тэмдгийг дахин шалгаарай.", "The sign is wrong. Check the signs of the two coefficients of $x^2$ again.")), (ys(0), "slip", ("Хүртвэр, хуваарийн зэрэг тэнцүү тул $y = 0$ биш.", "The degrees of the numerator and the denominator are equal, so it is not $y = 0$."))],
             (f"Хаалтыг нээвэл хүртвэр ${quad(N, 0, 0)}$, хуваарь ${quad(D, 0, 0)}$ гишүүнээр эхэлнэ. Зэрэг тэнцүү тул $y = {rat(v)}$.", f"When the brackets are expanded, the numerator starts with ${quad(N, 0, 0)}$ and the denominator with ${quad(D, 0, 0)}$. The degrees are equal, so $y = {rat(v)}$."),
             ("Бүх хаалтыг нээх шаардлагагүй. Зөвхөн $x^2$-ын коэффициентуудыг олоорой.", "There is no need to expand everything. Find only the coefficients of $x^2$."), [f"Eq(limit({px(f)}, x, oo), {rq(v)})"])


@C.kind("stripped-drill", 1, [(-2, 2), (3, 1), (1, -5)])
def _(r, s):
    b, c = -(r + s), r * s
    den = "x^3" + (f" {'+' if b > 0 else '-'} {'' if abs(b) == 1 else abs(b)}x^2" if b else "") + f" {'+' if c > 0 else '-'} {abs(c)}x"
    f = F(bare(r), den)
    A_ = lambda *v: xs(*v)
    return P(f"$f(x) = {f}$ функцийн графикийн бүх босоо асимптотын тэгшитгэлийг бичээрэй.", f"Write the equations of all vertical asymptotes of the graph of $f(x) = {f}$.",
             A_(0, s), [(A_(0, s, r), "hole-called-asymptote"), (A_(s), "missed-value", ("Хуваарийг задлахад хаалтын гадна гарах $x$ үржигдэхүүнийг орхижээ.", "The factor $x$ taken out of the denominator was forgotten.")), (A_(r), "hole-called-asymptote", ("Энэ үржигдэхүүн хураагдана. Тэнд цоорхой бий.", "That factor cancels. There is a hole there."))],
             (f"Хуваарь $x{fx(r)}{fx(s)}$. ${fx(r)}$ хураагдаж цоорхой үүсгэнэ. Үлдсэн $x$ ба ${fx(s)}$ үржигдэхүүнээс $x = 0$, $x = {s}$.", f"The denominator is $x{fx(r)}{fx(s)}$. ${fx(r)}$ cancels and gives a hole. The factors $x$ and ${fx(s)}$ stay, so $x = 0$ and $x = {s}$."),
             ("Хуваарийн $x$-ийг хаалтын гадна гаргаад, үлдсэнийг задлаарай.", "Take $x$ out of the denominator and factor the rest."), [same(den, f"x{fx(r)}{fx(s)}"), f"Eq(FiniteSet(*solve(cancel(1/({px(f)})), x)), FiniteSet(0, {s}))"])


@C.kind("figure", 2, [(10, -1, 2), (-7, 1, 3), (5, -3, -2)])
def _(a, v, h):
    g = lambda t: Q(t + a) / (t - v)
    y = g(h)
    e = Q(1, 100)
    f2 = lambda t: format(round(float(g(t)) + 1e-9, 2), ".2f")
    X = sorted([h - e, h + e, v - e, v + e])
    T = table(["$x$", *[m(dec(t)) for t in X]], [["$f(x)$", *[m(f2(t)) for t in X]]])
    lo, hi = min(v, h), max(v, h)
    gen = lambda t: "$x = " + W(t, "gen")[1:]
    return P(f"$f$ нь рационал функц, $x = {lo}$ ба $x = {hi}$ үед тодорхойлогдохгүй. Хүснэгтэд түүний утгыг зууны орон хүртэл тоймлон өгөв. График нь нэг цоорхойтой, координат нь бүхэл тоонууд. Цоорхойн координатыг бичээрэй.{T}",
             f"$f$ is a rational function that is not defined at $x = {lo}$ and $x = {hi}$. The table gives its values rounded to two decimals. The graph has one hole, and its coordinates are integers. Write the coordinates of the hole.{T}",
             pts_((h, y)), [(pts_((v, y)), "hole-called-asymptote", (f"{gen(v)} орчимд утга хэмжээгээрээ асар их болж байна. Тэнд босоо асимптот бий.", f"Near $x = {v}$ the values become very large in size. There is a vertical asymptote there.")), (pts_((h, 0)), "slip", ("Цоорхойн өндөр тэг биш. Хүснэгтээс ойролцоох утгыг хараарай.", "The height of the hole is not zero. Look at the values next to it in the table.")), (pts_((y, h)), "swapped-letters")],
             (f"{gen(h)} хоёр талд утга ${f2(h - e)}$ ба ${f2(h + e)}$, аль аль нь ${rat(y)}$ орчим. {gen(v)} орчимд утга хэмжээгээрээ асар их тул тэнд асимптот байна. Цоорхой нь ${pt(h, y)}$.", f"On the two sides of $x = {h}$ the values are ${f2(h - e)}$ and ${f2(h + e)}$, both close to ${rat(y)}$. Near $x = {v}$ the values are huge in size, so there is an asymptote. The hole is ${pt(h, y)}$."),
             ("Аль утгын хоёр талд $f(x)$ нэг тоонд ойртож байна вэ?", "On the two sides of which number does $f(x)$ come close to a single value?"), [f"Eq(({h}+({a}))/Rational({h - v}), {y})", f"Ne({v}+({a}), 0)"])


@C.kind("reverse", 2, [(3, -12), (-2, -10), (4, 12)])
def _(h, c):
    v = Q(c, h)
    b = -(h + v)
    den = f"x^2 + bx {'+' if c > 0 else '-'} {abs(c)}"
    f = F(bare(h), den)
    return P(f"$f(x) = {f}$ функцийн график $x = {h}$ үед цоорхойтой. Босоо асимптотын тэгшитгэлийг бичээрэй.", f"The graph of $f(x) = {f}$ has a hole at $x = {h}$. Write the equation of its vertical asymptote.",
             xs(v), [(xs(h), "hole-called-asymptote", (f"$x = {h}$ үед цоорхой бий гэж өгсөн.", f"The problem says there is a hole at $x = {h}$.")), (xs(-v), "root-sign"), (xs(b), "halfway-answer", ("Энэ нь $b$-ийн утга. Хуваарийг задлах үлджээ.", "That is the value of $b$. The denominator still has to be factored."))],
             (f"Хуваарь $x = {h}$ үед тэг болно, эндээс $b = {rat(b)}$. Хуваарь ${prod(h, int(v))} = {fx(h)}{fx(int(v))}$, иймд $x = {rat(v)}$ босоо асимптот.", f"The denominator is zero at $x = {h}$, which gives $b = {rat(b)}$. The denominator is ${prod(h, int(v))} = {fx(h)}{fx(int(v))}$, so $x = {rat(v)}$ is the vertical asymptote."),
             (f"Цоорхой байхын тулд ${bare(h)}$ хуваарийн үржигдэхүүн байх ёстой.", f"For a hole, ${bare(h)}$ must be a factor of the denominator."), [f"Eq(FiniteSet(*solve(x**2+({rq(b)})*x+({c}), x)), FiniteSet({h}, {rq(v)}))"])


@C.kind("multi-step", 3, [(2, 3, -4, 1), (1, -4, 3, 7), (3, 2, 1, 5)])
def _(a, b, c, d):
    x0 = Q(a * d - c, b)
    f = F(quad(a, b, c), quad(1, 0, d))
    return P(f"$f(x) = {f}$ функцийн график хэвтээ асимптоттойгоо нэг цэгт огтлолцоно. Тэр цэгийн координатыг олоорой.", f"The graph of $f(x) = {f}$ crosses its horizontal asymptote at one point. Find the coordinates of that point.",
             pts_((x0, a)), [(pts_((0, Q(c, d))), "slip", ("Энэ нь график $y$ тэнхлэгтэй огтлолцох цэг.", "That is where the graph meets the $y$-axis.")), (pts_((x0, 0)), "halfway-answer", (f"$x$ нь зөв. Харин цэг $y = {a}$ асимптот дээр байх ёстой.", f"The $x$ is right, but the point must lie on the asymptote $y = {a}$.")), (pts_((a, x0)), "swapped-letters"), (pts_((-x0, a)), "root-sign")],
             (f"Зэрэг тэнцүү тул асимптот нь $y = {a}$. ${quad(a, b, c)} = {a if a != 1 else ''}{'(' if a != 1 else ''}{quad(1, 0, d)}{')' if a != 1 else ''}$, $x^2$ гишүүд хасагдаж ${lin(b, c)} = {a * d}$, $x = {rat(x0)}$.", f"The degrees are equal, so the asymptote is $y = {a}$. ${quad(a, b, c)} = {a if a != 1 else ''}{'(' if a != 1 else ''}{quad(1, 0, d)}{')' if a != 1 else ''}$, the $x^2$ terms cancel, ${lin(b, c)} = {a * d}$ and $x = {rat(x0)}$."),
             ("Хэвтээ асимптотыг олоод, $f(x)$-ийг түүнтэй тэнцүүлээрэй.", "Find the horizontal asymptote and set $f(x)$ equal to it."), [solved(f, str(a), x0), f"Eq(limit({px(f)}, x, oo), {a})"])


@C.kind("compare", 3, [(1, -3), (-2, 4), (5, 2)])
def _(h, v):
    f = F(f"{fx(h)}^2{fx(v)}", f"{fx(h)}{fx(v)}^2")
    return P(f"$f(x) = {f}$ функцийн график нэг цоорхойтой. Цоорхойн координатыг бичээрэй.", f"The graph of $f(x) = {f}$ has one hole. Write its coordinates.",
             pts_((h, 0)), [(pts_((v, 0)), "hole-called-asymptote", (f"${fx(v)}$ хуваарьт нэг удаа үлдэнэ. Тэнд босоо асимптот бий.", f"One factor ${fx(v)}$ stays in the denominator. There is a vertical asymptote there.")), (pts_((h, Q(1, h - v))), "cancelled-terms", (f"Хүртвэрт ${fx(h)}$ нэг удаа үлдэнэ. Түүнийг орхижээ.", f"One factor ${fx(h)}$ stays in the numerator. It was left out.")), (pts_((0, h)), "swapped-letters")],
             (f"Хураавал ${F(bare(h), bare(v))}$ болно. $x = {h}$ үед хүртвэр нь $0$. Иймд цоорхой нь ${pt(h, 0)}$, $x$ тэнхлэг дээр байна.", f"Cancelling leaves ${F(bare(h), bare(v))}$, and at $x = {h}$ its numerator is $0$. So the hole is ${pt(h, 0)}$, on the $x$-axis."),
             ("Үржигдэхүүн бүр хүртвэр, хуваарьт хэдэн удаа байгааг тоолоорой.", "Count how many times each factor appears above and below."), [f"Eq(limit({px(f)}, x, {h}), 0)", f"Eq(({fx(h).replace('(', '').replace(')', '')}).subs(x, {h}), 0)", same(f, F(fx(h), fx(v)))])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Рационал функцийн график", "Graphs of rational functions"),
         ("Асимптотыг эхлээд олоорой. Тасархай шугам нь асимптот, цагаан дугуй нь цоорхой.", "Find the asymptotes first. A dashed line is an asymptote and an open circle is a hole."),
         ("Рационал функцийн график, томьёо, шинж чанарыг холбох.", "Connect the graph, the formula and the features of a rational function."),
         ("$y = \\frac{b}{x-h} + a$ графикийн асимптот нь $x = h$ ба $y = a$.", "The asymptotes of $y = \\frac{b}{x-h} + a$ are $x = h$ and $y = a$."))


@D.kind("direct", 2, [(3, 1, 2), (2, -7, -1), (-1, 6, 4)])
def _(a, c, h):
    b = c + a * h
    top = lin(a, c) if a > 0 else f"{c} - x"
    f, d = F(top, bare(h)), bare(h)
    g = lambda s, t: f"${s} {plus(t, d)}$"
    return P(f"$f(x) = {f}$ функцийг $a + {F('b', d)}$ хэлбэрт бичээрэй. Энд $a$, $b$ нь тоо.", f"Write $f(x) = {f}$ in the form $a + {F('b', d)}$, where $a$ and $b$ are numbers.",
             g(a, b), [(g(a, c), "slip", ("Сул гишүүнийг шууд авчээ. Үлдэгдлийг олох хэрэгтэй.", "The constant term was copied. The remainder has to be found.")), (g(a, c - a * h), "root-sign", ("Үлдэгдлийг олохдоо тэмдгийг алджээ.", "A sign was lost when the remainder was found.")), (g(b, a), "swapped-letters", ("Ногдвор ба үлдэгдлийн байрыг сольжээ.", "The quotient and the remainder are swapped."))],
             (f"${top} = {'' if a == 1 else '-' if a == -1 else a}({d}) {'+' if b > 0 else '-'} {abs(b)}$. ${d}$-д хуваахад ${a} {plus(b, d)}$.".replace(f"${d}$-д хуваахад", "Хуваарьт хуваахад"), f"${top} = {'' if a == 1 else '-' if a == -1 else a}({d}) {'+' if b > 0 else '-'} {abs(b)}$. Dividing by the denominator gives ${a} {plus(b, d)}$."),
             ("Хүртвэрийг хуваарьт хувааж, ногдвор ба үлдэгдлийг олоорой.", "Divide the numerator by the denominator and find the quotient and the remainder."), [same(f, f"{a} {plus(b, d)}")])


@D.kind("reverse", 2, [(6, 2, 1), (8, -3, -2), (-12, 1, 3)])
def _(k, h, v):
    x0 = h - Q(k, v)
    s = lambda t, a, b: a if t > 0 else b
    return P(f"$y = {over(k, 'x')}$ функцийн графикийг ${abs(h)}$ нэгж {s(h, 'баруун', 'зүүн')} тийш, ${abs(v)}$ нэгж {s(v, 'дээш', 'доош')} шилжүүлэв. Шинэ график $x$ тэнхлэгтэй огтлолцох цэгийн координатыг олоорой.",
             f"The graph of $y = {over(k, 'x')}$ is shifted ${abs(h)}$ {'unit' if abs(h) == 1 else 'units'} {s(h, 'right', 'left')} and ${abs(v)}$ {'unit' if abs(v) == 1 else 'units'} {s(v, 'up', 'down')}. Find the coordinates of the point where the new graph meets the $x$-axis.",
             pts_((x0, 0)), [(pts_((-h - Q(k, v), 0)), "root-sign", ("Хэвтээ шилжилтийн чиглэлийг эсрэгээр авчээ.", "The horizontal shift went the wrong way.")), (pts_((h + Q(k, v), 0)), "root-sign", ("Босоо шилжилтийн чиглэлийг эсрэгээр авчээ.", "The vertical shift went the wrong way.")), (pts_((h, 0)), "slip", ("Энэ нь босоо асимптот $x$ тэнхлэгийг огтлох газар. График тэнд цэггүй.", "That is where the vertical asymptote meets the $x$-axis. The graph has no point there."))],
             (f"Шинэ тэгшитгэл $y = {over(k, bare(h))} {'+' if v > 0 else '-'} {abs(v)}$. $y = 0$ үед ${over(k, bare(h))} = {-v}$, ${bare(h)} = {rat(Q(-k, v))}$, $x = {rat(x0)}$.", f"The new equation is $y = {over(k, bare(h))} {'+' if v > 0 else '-'} {abs(v)}$. When $y = 0$, ${over(k, bare(h))} = {-v}$, ${bare(h)} = {rat(Q(-k, v))}$ and $x = {rat(x0)}$."),
             ("Шилжүүлсэн графикийн тэгшитгэлийг бичээд $y = 0$ гэж аваарай.", "Write the equation of the shifted graph and put $y = 0$."), [solved(f"{over(k, bare(h))} + {v}" if v > 0 else f"{over(k, bare(h))} - {-v}", "0", x0)])


GX = (-8, 8)


@D.kind("figure", 2, [(6, -1, 1, 2), (-4, 1, -2, 3), (-4, 2, 3, -2)])
def _(k, h, a, p):
    q = a + Q(k, p - h)
    assert q.q == 1
    c = lambda *v: "$" + ",\\ ".join(f"c = {rat(t)}" for t in sorted(v)) + "$"
    return P("Зурагт $f$ рационал функцийн график, асимптотууд ба цоорхойг харуулав. $f(x) = c$ тэгшитгэл шийдгүй байх $c$-ийн бүх утгыг олоорой.", "The figure shows the graph of a rational function $f$ with its asymptotes and its hole. Find every value of $c$ for which the equation $f(x) = c$ has no solution.",
             c(a, q), [(c(a), "missed-value", ("Цоорхойн өндрийг орхижээ. Тэр өндөрт графикт цэг байхгүй.", "The height of the hole was left out. The graph has no point at that height.")), (c(q), "missed-value", ("Хэвтээ асимптотыг орхижээ.", "The horizontal asymptote was left out.")), (c(h, p), "swapped-letters", ("Эдгээр нь $x$-ийн тодорхойлогдохгүй утгууд. $c$ нь $y$-ийн утга.", "Those are the excluded values of $x$. The number $c$ is a value of $y$."))],
             (f"$y = {a}$ асимптоттой график огтлолцохгүй. $y = {rat(q)}$ өндөрт байх ёстой ганц цэг нь цоорхой. Бусад өндөр бүрд яг нэг цэг бий.", f"The graph never meets the asymptote $y = {a}$. At the height $y = {rat(q)}$ the only possible point is the hole. At every other height there is exactly one point."),
             ("Аль хэвтээ шулуун графиктай огтлолцохгүй вэ?", "Imagine horizontal lines. At which heights do they miss the graph?"),
             [f"Eq(FiniteSet(*solve({k}/(x-({h})) + ({a}) - ({q}), x)), FiniteSet({p}))", f"Eq(len(solve({k}/(x-({h})), x)), 0)"],
             fig=plane(x=GX, y=GX, paths=hyper(k, h, a, GX, GX), lines=[(0, a, None, True)], verticals=[dict(x=h, dashed=True)], open=[(p, int(q))]))


@D.kind("open", 3, [(1, 3, -2, 4), (-3, -2, 1, 5), (4, 5, 2, -1)])
def _(v, a, h, z):
    f = lambda a, z, h, v: f"$f(x) = {F(f'{a}{fx(z)}{fx(h)}', f'{fx(v)}{fx(h)}')}$"
    return P(f"$f$ рационал функцийн хүртвэр, хуваарь хоёулаа квадрат олон гишүүнт. График нь $x = {v}$ босоо, $y = {a}$ хэвтээ асимптоттой, $x = {h}$ үед цоорхойтой, $x$ тэнхлэгтэй ${pt(z, 0)}$ цэгт огтлолцоно. $f(x)$-ийг задалсан хэлбэрээр, хураалгүй бичээрэй.",
             f"The numerator and the denominator of a rational function $f$ are both quadratic. Its graph has the vertical asymptote $x = {v}$, the horizontal asymptote $y = {a}$ and a hole at $x = {h}$, and it meets the $x$-axis at ${pt(z, 0)}$. Write $f(x)$ in factored form, without cancelling.",
             f(a, z, h, v), [(f"$f(x) = {F(f'{fx(z)}{fx(h)}', f'{fx(v)}{fx(h)}')}$", "slip", ("Энэ функцийн хэвтээ асимптот $y = 1$. Коэффициентийг орхижээ.", "The horizontal asymptote of that function is $y = 1$. The coefficient was left out.")), (f(a, -z, -h, -v), "root-sign", ("Хаалт бүрийн тэмдэг эсрэг байна. Хаалт ямар $x$-д тэг болохыг шалгаарай.", "Every bracket has the wrong sign. Check which $x$ makes each bracket zero.")), (f(a, v, h, z), "upside-down", ("Тэг ба босоо асимптотыг сольжээ. Тэг хүртвэрт, асимптот хуваарьт бичигдэнэ.", "The zero and the vertical asymptote are swapped. The zero belongs in the numerator."))],
             (f"Цоорхойгоос ${fx(h)}$ хоёуланд нь, асимптотоос ${fx(v)}$ хуваарьт, тэгээс ${fx(z)}$ хүртвэрт орно. Хэвтээ асимптот $y = {a}$ тул коэффициент ${a}$.", f"The hole puts ${fx(h)}$ in both, the asymptote puts ${fx(v)}$ in the denominator and the zero puts ${fx(z)}$ in the numerator. The horizontal asymptote $y = {a}$ makes the coefficient ${a}$."),
             ("Шинж чанар бүр нэг үржигдэхүүн өгнө. Аль нь хүртвэрт, аль нь хуваарьт орох вэ?", "Each feature gives one factor. Decide whether it goes above, below or in both."), [f"Eq(limit({a}*(x-({z}))/(x-({v})), x, oo), {a})", f"Ne({h}, {v})", f"Eq({px(f'{a}{fx(z)}{fx(h)}')}, {a}*(x-({z}))*(x-({h})))"])


@D.kind("figure", 3, [(Q(1), -2), (Q(-1), 1), (Q(1, 2), Q(1, 2))])
def _(s, b):
    X = lambda y: (y - b) / s
    p1, p2, z = (X(1), 1), (X(-1), -1), (X(0), 0)
    assert all(q[0].q == 1 for q in (p1, p2, z))
    return P("Зурагт $y = f(x)$ шулууныг харуулав. $y = \\frac{1}{f(x)}$ функцийн графикийг энэ координатын хавтгайд нэмж зурвал хоёр график ямар хоёр цэгт огтлолцох вэ? Хоёр цэгийн координатыг бичээрэй.", "The figure shows the line $y = f(x)$. The graph of $y = \\frac{1}{f(x)}$ is drawn on the same axes. At which two points do the graphs meet? Write the coordinates of both.",
             pts_(p1, p2), [(pts_(p1), "one-point", ("$f(x) = -1$ байх цэгийг орхижээ.", "The point where $f(x) = -1$ was left out.")), (pts_(z), "zero-taken", ("Энд $f(x) = 0$ тул $\\frac{1}{f(x)}$ утгагүй. Шинэ график тэнд босоо асимптоттой.", "Here $f(x) = 0$, so $\\frac{1}{f(x)}$ is undefined. The new graph has a vertical asymptote there.")), (pts_((p1[0], -1), (p2[0], 1)), "root-sign", ("Хоёр цэгийн $y$ координатыг сольжээ.", "The $y$-coordinates of the two points are swapped."))],
             (f"$f(x) = \\frac{{1}}{{f(x)}}$ бол $(f(x))^2 = 1$, иймд $f(x) = 1$ эсвэл $f(x) = -1$. Шулуунаас ${pt(*p1)}$ ба ${pt(*p2)}$.", f"If $f(x) = \\frac{{1}}{{f(x)}}$, then $(f(x))^2 = 1$, so $f(x) = 1$ or $f(x) = -1$. On the line these are ${pt(*p1)}$ and ${pt(*p2)}$."),
             ("Ямар тоо өөрийн урвуутайгаа тэнцүү вэ?", "Which numbers are equal to their own reciprocal?"), [f"Eq(FiniteSet(*solve(({S(s)}*x+{S(b)})**2-1, x)), FiniteSet({p1[0]}, {p2[0]}))"],
             fig=plane(lines=[(s, b)]))


@D.kind("multi-step", 3, [(2, 7, -3, Q(1, 100)), (1, 4, 1, Q(1, 100)), (3, 2, -1, Q(1, 1000))])
def _(a, c, h, e):
    b = c + a * h
    lim = abs(b) / e + h
    x0 = int(lim) + 1
    f, d = F(lin(a, c), bare(h)), bare(h)
    return P(f"$f(x) = {f}$ функцийн утга хэвтээ асимптотын өндрөөс ${dec(e)}$-ээс бага зөрүүтэй байх хамгийн бага натурал $x$-ийг олоорой.", f"Find the smallest natural number $x$ for which the value of $f(x) = {f}$ differs from the height of the horizontal asymptote by less than ${dec(e)}$.",
             m(x0), [(m(x0 - 1), "slip", (f"Энэ утгад зөрүү яг ${dec(e)}$ байна. Түүнээс бага байх ёстой.", f"There the difference is exactly ${dec(e)}$. It must be less than that.")), (m(int(abs(b) / e)), "halfway-answer", ("Энэ нь хуваарийн хязгаар утга. $x$-ийг өөрийг нь олоорой.", "That is the bound for the denominator. Find $x$ itself.")), (m(int(abs(b) / e) - h + 1), "root-sign", ("Хуваарийн тогтмол тоог нөгөө талд шилжүүлэхэд тэмдэг нь солигдоно.", "The constant of the denominator changes sign when it moves to the other side.")), (m(int(abs(c) / e)), "slip", ("Хүртвэрийн сул гишүүнийг үлдэгдэл гэж үзжээ. Эхлээд хуваалтыг хийнэ.", "The constant of the numerator was taken for the remainder. Divide first."))],
             (f"$f(x) = {a} {plus(b, d)}$, асимптот $y = {a}$. ${F(abs(b), d)} < {dec(e)}$ буюу ${d} > {int(abs(b) / e)}$, $x > {x0 - 1}$. Хамгийн бага натурал тоо ${x0}$.", f"$f(x) = {a} {plus(b, d)}$ and the asymptote is $y = {a}$. ${F(abs(b), d)} < {dec(e)}$ means ${d} > {int(abs(b) / e)}$, so $x > {x0 - 1}$. The smallest natural number is ${x0}$."),
             ("Функцээс асимптотын өндрийг хасаад хялбарчлаарай.", "Subtract the height of the asymptote from the function and simplify."), [f"Abs(({px(f)}).subs(x, {x0}) - {a}) < {rq(e)}", f"Eq(Abs(({px(f)}).subs(x, {x0 - 1}) - {a}), {rq(e)})"])


# ---------------------------------------------------------------- E
EE = Part("E", 2, ("Рационал илэрхийлэл дээрх үйлдлүүд", "Operations on rational expressions"),
          ("Эхлээд задална. Зөвхөн үржигдэхүүнийг хураана.", "Factor first. Cancel only factors."),
          ("Рационал илэрхийллийг үржүүлэх, хуваах, нэмэх, хасах, давхар бутархайг хялбарчлах.", "Multiply, divide, add and subtract rational expressions and simplify fractions within fractions."),
          ("Нэмэх, хасахдаа задалсан хуваариудаас ерөнхий хуваарийг байгуулна.", "To add or subtract, build the common denominator from the factored denominators."))


@EE.kind("direct", 1, [(4, 1), (-3, 1), (5, -1)])
def _(a, mode):
    f1 = F(quad(1, -a, 0), quad(1, 0, -a * a))
    sq, cube = quad(1, 2 * a, a * a), "x^3"
    e = f"{f1} \\cdot {F(sq, cube)}" if mode > 0 else f"{f1} \\div {F(cube, sq)}"
    p, q = lin(1, a), lin(1, -a)
    return P(f"Хялбарчлаарай: ${e}$", f"Simplify: ${e}$",
             m(F(p, "x^2")), [(m(F(q, "x^2")), "root-sign", ("Аль хаалт хураагдсаныг шалгаарай. Нөгөө хаалт нь үлдэнэ.", "Check which bracket cancelled. The other one stays.")), (m(F(p, "x")), "slip", ("$x$-ийн зэргийг хураахдаа алджээ: $x$ ба $x^3$-аас хуваарьт $x^2$ үлдэнэ.", "A power of $x$ was lost: $x$ over $x^3$ leaves $x^2$ in the denominator.")), (m(F("x^2", p)), "upside-down")],
             (f"${F(f'x{fx(a)}', f'{fx(a)}{fx(-a)}')} \\cdot {F(f'{fx(-a)}^2', 'x^3')} = {F(p, 'x^2')}$.",) * 2,
             ("Квадрат олон гишүүнт бүрийг задлаарай." if mode > 0 else "Хуваагчийг урвуулж үржүүлээд, квадрат олон гишүүнт бүрийг задлаарай.", "Factor every quadratic." if mode > 0 else "Turn the divisor over, multiply, and factor every quadratic."),
             [f"Eq(simplify(({px(f1)})*({px(sq)})/x**3 - ({px(F(p, 'x^2'))})), 0)"])


@EE.kind("multi-step", 2, [(1, 2, 3), (-1, 1, 3), (-4, -1, 2)])
def _(p, q, r):
    e = f"{F(1, prod(p, q))} + {F(1, prod(q, r))}"
    d = r - q
    return P(f"Нэг бутархай болгож хялбарчлаарай: ${e}$. Хуваарийг задалсан хэлбэрээр үлдээгээрэй.", f"Write as one fraction in simplest form: ${e}$. Leave the denominator factored.",
             m(F(2, fx(p) + fx(r))), [(m(F(1, fx(p) + fx(r))), "slip", ("Хүртвэрийг дахин нэмээрэй. Хураасны дараа хүртвэрт $2$ үлдэнэ.", "Add the numerators again. After cancelling, $2$ is left above.")), (m(F(2, fx(p) + fx(q) + fx(r))), "slip", (f"Хүртвэр бүрийг дутуу үржигдэхүүнээр нь үржүүлээгүй байна.", "The numerators were not multiplied by the factors missing from their denominators.")), (m(F(2, f"{fx(q)}^2")), "cancelled-terms", (f"Хоёр хуваарьт давтагдсан үржигдэхүүн үлдэж, бусад нь алга болжээ. Эсрэгээрээ, давтагдсан ${fx(q)}$ нь хураагдана.", f"The shared factor was kept and the others were dropped. It is the shared ${fx(q)}$ that cancels."))],
             (f"${F(f'{fx(r)} + {fx(p)}', fx(p) + fx(q) + fx(r))} = {F(lin(2, -p - r), fx(p) + fx(q) + fx(r))} = {F(2, fx(p) + fx(r))}$, учир нь ${lin(2, -p - r)} = 2{fx(q)}$.", f"${F(f'{fx(r)} + {fx(p)}', fx(p) + fx(q) + fx(r))} = {F(lin(2, -p - r), fx(p) + fx(q) + fx(r))} = {F(2, fx(p) + fx(r))}$, because ${lin(2, -p - r)} = 2{fx(q)}$."),
             ("Хоёр хуваарийг задлаад, ижил үржигдэхүүнийг олоорой.", "Factor both denominators and find the factor they share."), [same(e, F(2, fx(p) + fx(r))), f"Eq({d}, {q - p})"])


@EE.kind("multi-step", 2, [
    ("\\frac{1 + \\frac{3}{x}}{1 - \\frac{9}{x^2}}", "x^2", "\\frac{x^2 + 3x}{x^2 - 9}", "\\frac{x}{x - 3}",
     [("\\frac{x}{x + 3}", "root-sign", "Аль хаалт хураагдсаныг шалгаарай.", "Check which bracket cancelled."), ("\\frac{1}{x - 3}", "slip", "Хүртвэрийн гишүүн бүрийг $x^2$-аар үржүүлнэ. Нэг $x$ дутуу байна.", "Every term above is multiplied by $x^2$. One $x$ is missing."), ("\\frac{x - 3}{x}", "upside-down", None, None)]),
    ("\\frac{x - \\frac{16}{x}}{1 - \\frac{4}{x}}", "x", "\\frac{x^2 - 16}{x - 4}", "x + 4",
     [("x - 4", "root-sign", "$x^2 - 16$-г задлахад нэг хаалт нь хураагдаж, нөгөө нь үлдэнэ.", "One factor of $x^2 - 16$ cancels and the other one stays."), ("x^2 + 4", "cancelled-terms", "Нийлбэрийн гишүүдийг тус тусад нь хуваажээ. Эхлээд хүртвэрийг задална.", "The terms were divided one by one. Factor the numerator first."), ("\\frac{x + 4}{x}", "slip", "Хуваарийг бас $x$-ээр үржүүлнэ.", "The denominator is multiplied by $x$ as well.")]),
    ("\\frac{\\frac{1}{x} - \\frac{1}{5}}{x - 5}", "5x", "\\frac{5 - x}{5x(x - 5)}", "-\\frac{1}{5x}",
     [("\\frac{1}{5x}", "root-sign", "$5 - x$ ба $x - 5$ эсрэг тэмдэгтэй. Хураахад $-1$ үлдэнэ.", "$5 - x$ and $x - 5$ have opposite signs. Cancelling them leaves $-1$."), ("-5x", "upside-down", None, None), ("-\\frac{1}{x}", "slip", "Ерөнхий хуваарийн $5$-ыг орхижээ.", "The $5$ of the common denominator was left out.")])])
def _(e, by, mid, ans, wr):
    return P(f"Хялбарчлаарай: $${e}$$", f"Simplify: $${e}$$",
             m(ans), [(m(w[0]), w[1], (w[2], w[3])) if w[2] else (m(w[0]), w[1]) for w in wr],
             (f"Хүртвэр, хуваарийг ${by}$-ээр үржүүлбэл ${mid}$. Задалж хураавал ${ans}$.".replace("$-ээр", "$-аар" if by == "x^2" else "$-ээр"), f"Multiply the top and the bottom by ${by}$: ${mid}$. Factor and cancel: ${ans}$."),
             ("Дотор талын бүх бутархай алга болохоор ямар илэрхийллээр үржүүлэх вэ?", "What can you multiply the top and the bottom by to clear all the small fractions?"), [same(e, ans), same(mid, ans)])


@EE.kind("reverse", 2, [(5, 3), (7, 4), (2, 5)])
def _(a, b):
    v = Q(a - b, a)
    return P(f"$\\frac{{a}}{{b}} = {F(a, b)}$ бол $\\frac{{a^2 - b^2}}{{a^2 + ab}}$ илэрхийллийн утгыг олоорой.", f"If $\\frac{{a}}{{b}} = {F(a, b)}$, find the value of $\\frac{{a^2 - b^2}}{{a^2 + ab}}$.",
             n_(v), [(n_(Q(-b, a)), "cancelled-terms", ("$a^2$ гишүүдийг хураажээ. Эхлээд хүртвэр, хуваарийг задална.", "The terms $a^2$ were cancelled. Factor the numerator and the denominator first.")), (n_(Q(a - b, b)), "slip", ("Хураасны дараа хуваарьт $a$ үлдэнэ, $b$ биш.", "After cancelling, the denominator is $a$, not $b$.")), (n_(Q(a + b, a)), "root-sign", ("$a + b$ үржигдэхүүн хураагдана. Хүртвэрт $a - b$ үлдэнэ.", "The factor $a + b$ cancels. The numerator is $a - b$."))],
             (f"$\\frac{{(a - b)(a + b)}}{{a(a + b)}} = \\frac{{a - b}}{{a}} = 1 - \\frac{{b}}{{a}} = 1 - {F(b, a)} = {rat(v)}$.",) * 2,
             ("Хялбарчлаад, үлдсэн бутархайг $\\frac{b}{a}$-аар илэрхийлээрэй.", "Simplify, then write what is left in terms of $\\frac{b}{a}$."), [f"Eq(Rational({a*a - b*b},{a*a + a*b}), {rq(v)})"])


@EE.kind("recall", 3, [("\\frac{3}{x}", 3, 0), ("\\frac{1}{x + 2}", 1, 2), ("5 - \\frac{2}{x}", -2, 0)])
def _(f, c, d):
    a, b = ("x", "(x + h)") if d == 0 else (f"(x + {d})", f"(x + h + {d})")
    g = lambda k, den: m(over(k, den))
    D_ = a + b
    return P(f"$f(x) = {f}$, $h \\neq 0$. $\\frac{{f(x + h) - f(x)}}{{h}}$ илэрхийллийг хялбарчлаарай. Хуваарийг задалсан хэлбэрээр үлдээгээрэй.", f"$f(x) = {f}$ and $h \\neq 0$. Simplify $\\frac{{f(x + h) - f(x)}}{{h}}$. Leave the denominator factored.",
             g(-c, D_), [(g(c, D_), "root-sign", ("Хасах дарааллыг шалгаарай: эхлээд $f(x + h)$, дараа нь $f(x)$.", "Check the order of the subtraction: first $f(x + h)$, then $f(x)$.")), (m(("-" if c > 0 else "") + F(f"{'' if abs(c) == 1 else abs(c)}h", D_)), "halfway-answer", ("Энэ нь $f(x + h) - f(x)$ ялгавар. $h$-д хуваах үлджээ.", "That is the difference $f(x + h) - f(x)$. It still has to be divided by $h$.")), (g(-c, (b if b.startswith("(") else f"({b})") + "^2"), "slip", ("$f(x)$-ийн хуваарийг $f(x + h)$-ийнхтэй адил болгожээ. Хоёр хуваарь өөр.", "The denominator of $f(x)$ was replaced by that of $f(x + h)$. The two are different."))],
             (f"Ялгавар нь ${over(c, b.strip('()'))} {plus(-c, a.strip('()'))} = {'-' if c > 0 else ''}{F(f'{'' if abs(c) == 1 else abs(c)}h', D_)}$. $h$-д хуваахад ${over(-c, D_)}$.", f"The difference is ${over(c, b.strip('()'))} {plus(-c, a.strip('()'))} = {'-' if c > 0 else ''}{F(f'{'' if abs(c) == 1 else abs(c)}h', D_)}$. Dividing by $h$ gives ${over(-c, D_)}$."),
             ("$f(x + h)$-ийг бичээд, хоёр бутархайг ерөнхий хуваарьт шилжүүлээрэй.", "Write $f(x + h)$ and bring the two fractions to a common denominator."), [f"Eq(simplify((({px(f)}).subs(x, x+h) - ({px(f)}))/h - ({px(over(-c, D_))})), 0)"])


def circuit(a, b):
    """Two resistors side by side in a circuit."""
    a, b = a.replace("-", "−"), b.replace("-", "−")
    pts = {"s": (0, 1.5), "l": (1.5, 1.5), "r": (7.5, 1.5), "t": (9, 1.5), "lu": (1.5, 3), "ld": (1.5, 0), "ru": (7.5, 3), "rd": (7.5, 0)}
    o = [seg("s", "l"), seg("r", "t"), seg("lu", "ld"), seg("ru", "rd")]
    for n, y, lab in (("u", 3, a), ("d", 0, b)):
        pts.update({f"{n}1": (3, y), f"{n}2": (6, y), f"{n}a": (3, y - .35), f"{n}b": (6, y - .35), f"{n}c": (6, y + .35), f"{n}e": (3, y + .35)})
        o += [seg(f"l{n}", f"{n}1"), seg(f"{n}2", f"r{n}"), seg(f"{n}b", f"{n}c"), seg(f"{n}e", f"{n}a")]
        top, bot = (f"{n}c", f"{n}e"), (f"{n}a", f"{n}b")
        o += [seg(*top, lab), seg(*bot)] if n == "u" else [seg(*bot, lab), seg(*top)]
    return geo_fig(pts, o, height=170)


@EE.kind("figure", 2, [("x", "x + 4", "\\frac{x(x + 4)}{2(x + 2)}", "2x + 4", "x(x + 4)"), ("x", "3x", "\\frac{3x}{4}", "4x", "3x^2"), ("x - 1", "x + 1", "\\frac{x^2 - 1}{2x}", "2x", "x^2 - 1")])
def _(a, b, r, s, p):
    half = {"2x + 4": "x + 2", "4x": "2x", "2x": "x"}[s]
    return P("Зэрэгцээ холбосон хоёр эсэргүүцлийн ерөнхий эсэргүүцэл $R$ нь $\\frac{1}{R} = \\frac{1}{R_1} + \\frac{1}{R_2}$ томьёогоор олддог. Зурагт хоёр эсэргүүцлийг өгөв. $R$-ийг $x$-ээр илэрхийлж, нэг бутархайгаар хялбарчилж бичээрэй.",
             "The total resistance $R$ of two resistors in parallel satisfies $\\frac{1}{R} = \\frac{1}{R_1} + \\frac{1}{R_2}$. The figure gives the two resistances. Write $R$ in terms of $x$ as one fraction in simplest form.",
             m(r), [(m(s), "slip", ("Энэ нь хоёр эсэргүүцлийн нийлбэр. Зэрэгцээ холболтод урвуу утгыг нь нэмнэ.", "That is the sum of the two resistances. In parallel the reciprocals are added.")), (m(F(s, p)), "upside-down", ("Энэ нь $\\frac{1}{R}$. Урвуулах үлджээ.", "That is $\\frac{1}{R}$. It still has to be turned over.")), (m(half), "slip", ("Энэ нь хоёр эсэргүүцлийн дундаж. Зэрэгцээ холбоход $R$ хамгийн бага эсэргүүцлээс ч бага болно.", "That is the average of the two resistances. In parallel $R$ is less than even the smaller one."))],
             (f"$\\frac{{1}}{{R}} = {F(1, a)} + {F(1, b)} = {F(s, p)}$. Урвуулбал $R = {r}$.", f"$\\frac{{1}}{{R}} = {F(1, a)} + {F(1, b)} = {F(s, p)}$. Turning it over gives $R = {r}$."),
             ("Эхлээд $\\frac{1}{R}$-ийг нэг бутархайгаар бичээрэй.", "First write $\\frac{1}{R}$ as one fraction."), [f"Eq(simplify(1/(1/({px(a)}) + 1/({px(b)})) - ({px(r)})), 0)"], fig=circuit(a, b))


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Рационал тэгшитгэл", "Rational equations"),
          ("Хуваарийг тэг болгох тоог эхлээд бичээрэй. Бүх шийдийг олоорой.", "Write down first which numbers make a denominator zero. Find all solutions."),
          ("Рационал тэгшитгэлийг ерөнхий хуваариар үржүүлж эсвэл шинэ хувьсагч оруулж бодох.", "Solve rational equations by clearing denominators or by a new variable."),
          ("Бүх гишүүнийг ерөнхий хуваариар үржүүлж, гарсан тоог анхны хуваарьтай тулгана.", "Multiply every term by the common denominator and test each result in the original denominators."))


@FF.kind("direct", 1, [(2, 3, 1, -3, 18), (3, 1, 2, -4, 25), (5, 0, -3, 2, -18)])
def _(a, p, b, q, c):
    x0 = Q(c + a * q + b * p, a + b)
    L, R_ = f"{over(a, bare(p))} {plus(b, bare(q))}", over(c, prod(p, q))
    assert x0 not in (p, q)
    mul = lambda k, d: d.strip("()") if k == 1 else f"{k}{d}"
    s = f"{mul(a, fx(q))} {'+' if b > 0 else '-'} {mul(abs(b), fx(p))}"
    return P(f"${L} = {R_}$ тэгшитгэлийг бодоорой.", f"Solve ${L} = {R_}$.",
             xs(x0), [(xs(Q(c + a * p + b * q, a + b)), "slip", ("Бутархай бүрийг өөрийнх нь хуваариар үржүүлжээ. Хүртвэр нь дутуу үржигдэхүүнээрээ үржигдэнэ.", "Each numerator was multiplied by its own denominator. It needs the factor that is missing.")), (xs(Q(c, a + b)), "slip", ("Хаалт нээхэд гарсан тогтмол гишүүдийг орхижээ.", "The constant terms from the brackets were left out.")), (xs(p), "kept-excluded"), (xs(-x0), "root-sign", ("Тэмдэг буруу байна. Хариугаа тэгшитгэлд орлуулж шалгаарай.", "The sign is wrong. Test your answer in the equation."))],
             (f"${fx(p)}{fx(q)}$ ерөнхий хуваариар үржүүлбэл ${s} = {c}$, ${lin(a + b, -a * q - b * p)} = {c}$, $x = {rat(x0)}$. Энэ утгад хуваарь тэг болохгүй.", f"Multiply by the common denominator ${fx(p)}{fx(q)}$: ${s} = {c}$, ${lin(a + b, -a * q - b * p)} = {c}$, $x = {rat(x0)}$. No denominator is zero there."),
             ("Баруун талын хуваарийг задалж, ерөнхий хуваарийг олоорой.", "Factor the denominator on the right to see the common denominator."), [solved(L, R_, x0)])


@FF.kind("multi-step", 2, [(3, 5), (1, -4), (5, 2)])
def _(p, A_):
    B_ = 2 * p
    L = F("x", bare(p))
    R_ = f"{F(('' if B_ == 1 else str(B_)) + 'x', quad(1, 0, -p * p))} {plus(A_, lin(1, p))}"
    return P(f"${L} = {R_}$ тэгшитгэлийг бодоорой.", f"Solve ${L} = {R_}$.",
             xs(A_), [(xs(*sorted((p, A_))), "kept-excluded", (f"$x = {p}$ үед анхны хуваарь тэг болно. Энэ утга тодорхойлогдох мужид орохгүй.", f"At $x = {p}$ an original denominator is zero. That root is outside the domain.")), (xs(p), "kept-excluded"), (xs(-A_), "root-sign"), (xs(*sorted((-p, A_))), "kept-excluded", (f"$x = {-p}$ үед хуваарь тэг болно.", f"At $x = {-p}$ a denominator is zero."))],
             (f"$x{fx(-p)} = {B_}x {'+' if A_ > 0 else '-'} {abs(A_) if abs(A_) != 1 else ''}{fx(p)}$, ${prod(p, A_)} = 0$, $x = {p}$ эсвэл $x = {A_}$. $x = {p}$ хуваарийг тэг болгох тул шийд нь зөвхөн $x = {A_}$.", f"$x{fx(-p)} = {B_}x {'+' if A_ > 0 else '-'} {abs(A_) if abs(A_) != 1 else ''}{fx(p)}$, ${prod(p, A_)} = 0$, so $x = {p}$ or $x = {A_}$. $x = {p}$ makes a denominator zero, so only $x = {A_}$ is left."),
             ("Квадрат тэгшитгэлийн шийд бүрийг анхны хуваарьтай тулгаж шалгаарай.", "Test each root of the quadratic in the original denominators."), [solved(L, R_, A_), f"Eq(({p})**2-({p + A_})*({p})+({p * A_}), 0)"])


@FF.kind("reverse", 2, [(4, 6, "3,\\ 8", 1), (5, 10, "2,\\ 25", 1), (-2, 6, "-4,\\ 3", 1)])
def _(a, b, near, _x):
    s, r = a + b, Q(1, a) + Q(1, b)
    return P(f"Хоёр тооны нийлбэр ${s}$, урвуу тоонуудынх нь нийлбэр ${rat(r)}$. Хоёр тоог олоорой.", f"The sum of two numbers is ${s}$ and the sum of their reciprocals is ${rat(r)}$. Find the two numbers.",
             f"${a},\\ {b}$", [(f"${near}$", "slip", (f"Эдгээрийн үржвэр зөв, харин нийлбэр нь ${s}$ биш.", f"The product of these is right, but their sum is not ${s}$.")), (f"${-a},\\ {-b}$", "root-sign", ("Тэмдэг буруу байна. Нийлбэрийг нь шалгаарай.", "The signs are wrong. Check the sum.")), (f"${rat(Q(1, a))},\\ {rat(Q(1, b))}$", "upside-down", ("Эдгээр нь олох тоонуудын урвуу.", "Those are the reciprocals of the numbers."))],
             (f"Тоонуудыг $x$, $y$ гэвэл $\\frac{{1}}{{x}} + \\frac{{1}}{{y}} = \\frac{{x + y}}{{xy}}$, ${F(s, 'xy')} = {rat(r)}$, $xy = {a * b}$. $x + y = {s}$, иймд $t^2 {'-' if s > 0 else '+'} {abs(s)}t {'+' if a * b > 0 else '-'} {abs(a * b)} = 0$, тоонууд нь ${a}$ ба ${b}$.", f"Let the numbers be $x$ and $y$. Then $\\frac{{1}}{{x}} + \\frac{{1}}{{y}} = \\frac{{x + y}}{{xy}}$, so ${F(s, 'xy')} = {rat(r)}$ and $xy = {a * b}$. With $x + y = {s}$ the equation is $t^2 {'-' if s > 0 else '+'} {abs(s)}t {'+' if a * b > 0 else '-'} {abs(a * b)} = 0$, and the numbers are ${a}$ and ${b}$."),
             ("Урвуу тоонуудын нийлбэрийг нэг бутархай болгоорой.", "Write the sum of the reciprocals as one fraction."), [f"Eq(FiniteSet(*solve(x + 1/({rq(r)} - 1/x) - ({s}), x)), FiniteSet({a}, {b}))"])


@FF.kind("multi-step", 3, [(1, -2, 2), (-1, 3, 3), (0, 3, -2)])
def _(p, q, t):
    A_, B_ = bare(p), bare(q)
    rhs = t + Q(1, t)
    sol = lambda k: (p - k * q) / (1 - k)
    x1, x2 = sol(Q(t)), sol(Q(1, t))
    L = f"{F(A_, B_)} + {F(B_, A_)}"
    tA = f"{t}x" if p == 0 else f"{t}({A_})"
    return P(f"${L} = {rat(rhs)}$ тэгшитгэлийг бодоорой.", f"Solve ${L} = {rat(rhs)}$.",
             xs(*sorted((x1, x2))), [(xs(*sorted((Q(t), Q(1, t)))), "halfway-answer", ("Эдгээр нь шинэ хувьсагчийн утга. $x$-ийг олох үлджээ.", "Those are values of the new variable. Now find $x$.")), (xs(x1), "missed-value", ("Нэг шийд дутуу байна. Шинэ хувьсагч хоёр утгатай.", "One solution is missing. The new variable has two values.")), (xs(*sorted((-x1, -x2))), "root-sign"), (xs(x2), "missed-value", ("Нэг шийд дутуу байна. Шинэ хувьсагч хоёр утгатай.", "One solution is missing. The new variable has two values."))],
             (f"$t = {F(A_, B_)}$ гэвэл $t + \\frac{{1}}{{t}} = {rat(rhs)}$, $t = {t}$ эсвэл $t = {rat(Q(1, t))}$. ${A_} = {t}({B_})$-аас $x = {rat(x1)}$, ${tA} = {B_}$-аас $x = {rat(x2)}$.".replace("$-аас", "$ үед"), f"Let $t = {F(A_, B_)}$. Then $t + \\frac{{1}}{{t}} = {rat(rhs)}$, so $t = {t}$ or $t = {rat(Q(1, t))}$. ${A_} = {t}({B_})$ gives $x = {rat(x1)}$ and ${tA} = {B_}$ gives $x = {rat(x2)}$."),
             ("Хоёр бутархай бие биеийнхээ урвуу. Нэгийг нь $t$ гэж тэмдэглээрэй.", "The two fractions are reciprocals of each other. Call one of them $t$."), [solved(L, rat(rhs), x1, x2)])


@FF.kind("recall", 3, [("2^{\\frac{6}{x}} = 4^{x - 2}", "6/x", "2*(x-2)", "x - 2", "\\frac{6}{x} = 2(x - 2)", "x^2 - 2x - 3 = 0", -1, 3, "1", "7"), ("9^{\\frac{4}{x}} = 3^{x + 2}", "2*4/x", "x+2", "x + 2", "\\frac{8}{x} = x + 2", "x^2 + 2x - 8 = 0", -4, 2, "-1", "5"), ("5^{x - 1} = 25^{\\frac{3}{x}}", "x-1", "2*3/x", "x - 1", "x - 1 = \\frac{6}{x}", "x^2 - x - 6 = 0", -2, 3, None, None)])
def _(e, l, r, lt, s1, s2, x1, x2, c, d):
    bad = f"$x = {c} - \\sqrt{{{d}}},\\ x = {c} + \\sqrt{{{d}}}$" if c else "$x = \\frac{1 - \\sqrt{13}}{2},\\ x = \\frac{1 + \\sqrt{13}}{2}$"
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.",
             xs(x1, x2), [(bad, "slip", ("Хоёр суурь өөр байхад илтгэгчүүдийг шууд тэнцүүлжээ. Эхлээд нэг суурьт шилжүүлнэ.", "The exponents were set equal although the bases differ. Write both sides with one base first.")), (xs(x2), "missed-value", ("Сөрөг шийд дутуу байна. $x \\neq 0$ байхад хангалттай.", "The negative solution is missing. The only condition is $x \\neq 0$.")), (xs(-x2, -x1), "root-sign", ("Тэмдэг буруу байна. Квадрат тэгшитгэлийг задалсныг шалгаарай.", "The signs are wrong. Check the factoring of the quadratic."))],
             (f"Нэг суурьт шилжүүлбэл ${s1}$, эндээс ${s2}$, $x = {x1}$ эсвэл $x = {x2}$.", f"With one base: ${s1}$, so ${s2}$ and $x = {x1}$ or $x = {x2}$."),
             ("Хоёр талыг ижил суурьтай зэрэг болгоорой.", "Write both sides as powers of the same base."), [f"Eq(FiniteSet(*solve({l} - ({r}), x)), FiniteSet({x1}, {x2}))"])


@FF.kind("multi-step", 3, [((1, 1, 1, -1), 2, 3), ((6, 5, 9, -5), 3, 5), ((3, 8, 1, -4), -1, 4)])
def _(c, x, y):
    a, b, d, e = c
    r1, r2 = Q(a, x) + Q(b, y), Q(d, x) + Q(e, y)
    e1, e2 = f"{F(a, 'x')} {plus(b, 'y')} = {rat(r1)}", f"{F(d, 'x')} {plus(e, 'y')} = {rat(r2)}"
    return P(f"${e1}$, ${e2}$ тэгшитгэлийн системийг бодоорой. Хариуг $(x,\\ y)$ хосоор бичээрэй.", f"Solve the system ${e1}$, ${e2}$. Write the answer as a pair $(x,\\ y)$.",
             pts_((x, y)), [(pts_((Q(1, x), Q(1, y))), "halfway-answer", ("Эдгээр нь $\\frac{1}{x}$ ба $\\frac{1}{y}$-ийн утга.", "Those are the values of $\\frac{1}{x}$ and $\\frac{1}{y}$.")), (pts_((y, x)), "swapped-letters"), (pts_((x, -y)), "root-sign", ("$y$-ийн тэмдэг буруу байна. Хоёр тэгшитгэлд орлуулж шалгаарай.", "The sign of $y$ is wrong. Test the pair in both equations."))],
             (f"$u = \\frac{{1}}{{x}}$, $v = \\frac{{1}}{{y}}$ гэвэл систем шугаман болно. Шийд нь $u = {rat(Q(1, x))}$, $v = {rat(Q(1, y))}$, иймд $x = {x}$, $y = {y}$.", f"With $u = \\frac{{1}}{{x}}$ and $v = \\frac{{1}}{{y}}$ the system is linear. Its solution is $u = {rat(Q(1, x))}$, $v = {rat(Q(1, y))}$, so $x = {x}$ and $y = {y}$."),
             ("$\\frac{1}{x}$ ба $\\frac{1}{y}$-ийг шинэ хувьсагч болгоорой.", "Use $\\frac{1}{x}$ and $\\frac{1}{y}$ as new variables."), [f"Eq(linsolve([{a}*x+({b})*y-({rq(r1)}), {d}*x+({e})*y-({rq(r2)})], [x,y]), FiniteSet((Rational(1,{x}), Rational(1,{y}))))"])


@FF.kind("figure", 3, [(6, 1, 3, 2, -3), (4, -3, -2, 4, -1), (8, 2, 1, 2, -4)])
def _(k, c, h, r, s):
    A_, B_ = lin(1, -h), lin(1, c - h)
    new, op = sorted((r + h, s + h)), sorted((r - h, s - h))
    return P(f"Зурагт $y = {F(k, 'x')}$ ба $y = {lin(1, c)}$ функцийн графикийг зурж, огтлолцлын цэгүүдийг тэмдэглэв. Зургийг ашиглан ${F(k, A_)} = {B_}$ тэгшитгэлийг бодоорой.", f"The figure shows the graphs of $y = {F(k, 'x')}$ and $y = {lin(1, c)}$ with their common points marked. Use it to solve ${F(k, A_)} = {B_}$.",
             xs(*new), [(xs(*sorted((r, s))), "halfway-answer", ("Эдгээр нь зургийн огтлолцлын цэгүүдийн $x$. Шинэ тэгшитгэлийн графикууд шилжсэн байна.", "Those are the $x$ of the points in the figure. The graphs of the new equation are shifted.")), (xs(*op), "root-sign", ("Шилжилтийн чиглэлийг эсрэгээр авчээ.", "The shift was taken the wrong way.")), (xs(new[1]), "missed-value", ("Зурагт хоёр огтлолцлын цэг бий. Нөгөөгөөс нь бас шийд гарна.", "The figure has two common points. The other one gives a solution too."))],
             (f"$t = {A_}$ гэвэл ${B_} = {lin(1, c, 't')}$, тэгшитгэл ${F(k, 't')} = {lin(1, c, 't')}$ болно. Зургаас $t = {s}$, $t = {r}$, иймд $x = {new[0]}$, $x = {new[1]}$.", f"Let $t = {A_}$. Then ${B_} = {lin(1, c, 't')}$ and the equation is ${F(k, 't')} = {lin(1, c, 't')}$. The figure gives $t = {s}$ and $t = {r}$, so $x = {new[0]}$ and $x = {new[1]}$."),
             ("Хоёр графикийг хоёуланг нь хажуу тийш ижил хэмжээгээр шилжүүлбэл юу болох вэ?", "What happens if both graphs are shifted sideways by the same amount?"), [solved(F(k, A_), B_, *new), solved(F(k, "x"), lin(1, c), r, s)],
             fig=plane(x=GX, y=GX, paths=hyper(k, 0, 0, GX, GX), lines=[(1, c)], points=[(r, r + c), (s, s + c)]))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Ажил, хурд, хольц ба дундаж", "Work, speed, mixtures and averages"),
         ("Үл мэдэгдэгчийг тэмдэглэж, рационал тэгшитгэл зохионо. Хариу нөхцөлд таарч байгааг шалгана.", "Name the unknown and write a rational equation. Check that the answer fits the story."),
         ("Өгүүлбэртэй бодлогод рационал функц, рационал тэгшитгэл зохиож бодох.", "Write and solve rational functions and equations for real situations."),
         ("Ажлын хурд $= \\frac{1}{t}$, хугацаа $= \\frac{s}{v}$. Ажлын хурдуудыг хооронд нь нэмнэ, хугацааг нэмж болохгүй.", "Work rate $= \\frac{1}{t}$, time $= \\frac{s}{v}$. Rates add, times do not."))


def hours(v):
    return u(v, "цаг", "hours", "hour")


def kmh(v):
    return u(v, "км/ц", "km/h")


@G.kind("modelling", 2, [(12, 20, 75), (9, 15, 80), (10, 30, 50)])
def _(a, b, p):
    k = Q(p, 100)
    x = (k * b - a) / (1 - k)
    return P(f"Сагсан бөмбөгийн тоглогч ${b}$ шидэлт хийж, {W(a, 'acc')} нь оруулжээ. Цаашид хэдэн шидэлтийг дараалан оруулбал нийт шидэлтийнхээ ${p}\\%$-ийг оруулсан болох вэ?", f"A basketball player has scored ${a}$ of ${b}$ shots. How many more shots in a row must go in so that ${p}\\%$ of all the shots have been scored?",
             n_(x), [(n_(k * b - a), "slip", ("Шидэлтийн нийт тоо ч бас нэмэгдэнэ. Хуваарийг мартжээ.", "The total number of shots grows as well. The denominator was forgotten.")), (n_(b + x), "halfway-answer", ("Энэ нь эцсийн нийт шидэлтийн тоо. Нэмж хийх шидэлтийг асуусан.", "That is the total number of shots at the end. The question asks for the extra ones.")), (n_(k * b), "halfway-answer", (f"Энэ нь ${b}$ шидэлтийн ${p}\\%$. Шидэлтийн нийт тоо өөрчлөгдөнө.", f"That is ${p}\\%$ of ${b}$ shots. The total number of shots changes."))],
             (f"Нэмж хийх шидэлтийн тоог $x$ гэвэл ${F(f'{a} + x', f'{b} + x')} = {rat(k)}$. ${k.q}({a} + x) = {f'{k.p}({b} + x)' if k.p != 1 else f'{b} + x'}$, $x = {rat(x)}$.", f"Let $x$ be the number of extra shots: ${F(f'{a} + x', f'{b} + x')} = {rat(k)}$. ${k.q}({a} + x) = {f'{k.p}({b} + x)' if k.p != 1 else f'{b} + x'}$, so $x = {rat(x)}$."),
             ("Хүртвэр, хуваарь хоёулаа $x$-ээр нэмэгдэнэ.", "Both the numerator and the denominator grow by $x$."), [f"Eq(({a}+{rq(x)})/({b}+{rq(x)}), {rq(k)})"])


@G.kind("modelling", 2, [(4, 12), (10, 15), (6, 12)])
def _(a, b):
    r = Q(1, a) + Q(1, b)
    pairs = 1 / r
    assert pairs.q == 1
    t = 2 * pairs
    return P(f"$A$ хоолой хоосон савыг ${a}$ цагт, $B$ хоолой ${b}$ цагт дангаараа дүүргэнэ. Эхний цагт зөвхөн $A$, дараагийн цагт зөвхөн $B$ гэх мэтээр нэг нэг цагаар ээлжлэн нээнэ. Хоосон сав хэдэн цагт дүүрэх вэ?", f"Pipe $A$ alone fills an empty tank in ${a}$ hours and pipe $B$ alone in ${b}$ hours. They are opened in turn for one hour each: only $A$ in the first hour, only $B$ in the next, and so on. In how many hours is the empty tank full?",
             hours(t), [(hours(pairs), "slip", ("Хоёр хоолойг зэрэг нээсэн гэж бодсон байна. Энд нэгэн зэрэг зөвхөн нэг нь нээлттэй.", "That is for both pipes open together. Here only one is open at a time.")), (hours(Q(a + b, 2)), "slip", ("Хугацааны дундаж авчээ. Нэг цагт дүүрэх хэсгийг нэмнэ.", "The times were averaged. Add the parts filled in an hour instead.")), (hours(a + b), "slip", ("Хугацааг нэмжээ. Нэг цагт дүүрэх хэсгийг нэмнэ.", "The times were added. Add the parts filled in an hour instead."))],
             (f"Хоёр цагт савын $\\frac{{1}}{{{a}}} + \\frac{{1}}{{{b}}} = {rat(r)}$ хэсэг дүүрнэ. Ийм ${rat(pairs)}$ хос цаг хэрэгтэй: ${rat(pairs)} \\cdot 2 = {rat(t)}$ цаг.", f"In two hours $\\frac{{1}}{{{a}}} + \\frac{{1}}{{{b}}} = {rat(r)}$ of the tank is filled. This is needed ${rat(pairs)}$ times: ${rat(pairs)} \\cdot 2 = {rat(t)}$ hours."),
             ("Хоёр цаг тутамд савын хэдэн хэсэг дүүрэх вэ?", "What part of the tank is filled in every two hours?"), [f"Eq({rq(pairs)}*(Rational(1,{a})+Rational(1,{b})), 1)", f"Eq(2*{rq(pairs)}, {t})", f"{rq(pairs - 1)}*(Rational(1,{a})+Rational(1,{b})) + Rational(1,{a}) < 1"])


@G.kind("reverse", 2, [(30, 40), (40, 48), (60, 45)])
def _(v1, A_):
    v2 = 1 / (Q(2, A_) - Q(1, v1))
    frac = F("2s", F("s", v1) + " + " + F("s", "v"))
    return P(f"Машин замын эхний хагасыг ${v1}$ км/ц хурдтай туулав. Бүх замын дундаж хурд ${A_}$ км/ц байхын тулд хоёр дахь хагасыг ямар хурдтай туулах вэ?", f"A car drives the first half of a road at ${v1}$ km/h. At what speed must it drive the second half so that the average speed for the whole road is ${A_}$ km/h?",
             kmh(v2), [(kmh(2 * A_ - v1), "slip", ("Хоёр хурдны дундаж авчээ. Хоёр хагаст зарцуулах хугацаа өөр учраас ингэж болохгүй.", "That averages the two speeds. It does not work because the two halves take different times.")), (kmh(A_), "slip", ("Дундаж хурдаар л явбал эхний хагаст гарсан зөрүү арилахгүй.", "Driving at the average speed does not make up for the first half.")), (kmh(Q(A_ + v1, 2)), "slip", ("Энэ хурд эхний хурд ба дундаж хурдны хооронд байна. Хоёр дахь хурд дундаж хурдны нөгөө талд байх ёстой.", "That speed lies between the first speed and the average. The second speed must lie on the other side of the average."))],
             (f"Замын хагасыг $s$, хоёр дахь хурдыг $v$ гэвэл ${frac} = {A_}$. Эндээс $\\frac{{1}}{{{v1}}} + \\frac{{1}}{{v}} = {F(2, A_)}$, $v = {rat(v2)}$.", f"Let half the road be $s$ and the second speed $v$: ${frac} = {A_}$. So $\\frac{{1}}{{{v1}}} + \\frac{{1}}{{v}} = {F(2, A_)}$ and $v = {rat(v2)}$."),
             ("Дундаж хурд нь бүх замыг бүх хугацаанд хуваасантай тэнцүү.", "The average speed is the whole distance divided by the whole time."), [f"Eq(2/(Rational(1,{v1})+1/{rq(v2)}), {A_})"])


@G.kind("compare", 2, [(4, 10, 60), (5, 80, 20), (10, 0, 35)])
def _(v, p, q):
    f = F(f"{v * p} + {q}x" if p else f"{q}x", f"{v} + x")
    pc = lambda t: f"${rat(t)}\\%$"
    first = (f"${v}$ л ${p}\\%$-ийн давсны уусмал дээр", f"${v}$ L of {'an' if p == 80 else 'a'} ${p}\\%$ salt solution") if p else (f"${v}$ л цэвэр усан дээр", f"${v}$ L of pure water")
    return P(f"{first[0]} $x$ л ${q}\\%$-ийн давсны уусмал нэмэхэд хольцын концентраци $C(x) = {f}$ хувь болно. $x$-ийг хязгааргүй ихэсгэхэд концентраци хэдэн хувьд ойртох вэ?", f"When $x$ L of a ${q}\\%$ salt solution is added to {first[1]}, the mixture has concentration $C(x) = {f}$ percent. What percentage does the concentration approach as $x$ grows without limit?",
             pc(q), [(pc(Q(p + q, 2)), "slip", ("Энэ нь хоёр концентрацийн дундаж. Хоёр уусмалыг тэнцүү хэмжээгээр хольсон үед л ийм болно.", "That is the average of the two concentrations. It happens only when equal amounts are mixed.")), (pc(p), "slip", ("Энэ нь $x = 0$ үеийн концентраци.", "That is the concentration at $x = 0$.")), (pc(100), "slip", (f"Нэмж байгаа уусмал өөрөө ердөө ${q}\\%$-ийн концентрацитай.", f"The solution being added is itself only ${q}\\%$ salt."))],
             (f"Хүртвэр, хуваарийн зэрэг тэнцүү. Хэвтээ асимптот $C = {q}$. Нэмсэн уусмал маш их болоход хольцын концентраци түүнийхтэй бараг адил болно.", f"The numerator and the denominator have equal degrees, so the horizontal asymptote is $C = {q}$. This makes sense: with a huge amount added, the mixture is almost the added solution."),
             ("$C(x)$-ийн хэвтээ асимптотыг олоорой.", "Find the horizontal asymptote of $C(x)$."), [f"Eq(limit({px(f)}, x, oo), {q})", f"Eq(({px(f)}).subs(x, 0), {p})"])


@G.kind("figure", 2, [(32, 1), (50, 2), (100, 1)])
def _(V, n):
    sq = "x^2" if n == 1 else "2x^2"
    ans = f"{sq} + {F(4 * V, 'x')}"
    alt = "2x^2" if n == 1 else "x^2"
    return P(f"Зурагт суурь нь $x$ см талтай квадрат, эзэлхүүн нь ${V}$ см³ хайрцгийг харуулав. Хайрцаг {'таггүй, дээд тал нь нээлттэй' if n == 1 else 'тагтай, бүх талаараа битүү'}. Гадаргуугийн талбайг (см²) $x$-ээр илэрхийлээрэй.", f"The figure shows a box with a square base of side $x$ cm and volume ${V}$ cm³. The box {'has no lid, its top is open' if n == 1 else 'has a lid and is closed on all sides'}. Write its surface area in cm² in terms of $x$.",
             m(ans), [(m(f"{alt} + {F(4 * V, 'x')}"), "slip", ("Квадрат хэлбэртэй талын тоог шалгаарай: суурь ба таг.", "Check the number of square faces: the base and the lid.")), (m(f"{sq} + {4 * V}"), "slip", (f"Хажуугийн талын өндрийг олохдоо $x^2$-д хуваана. Хажуугийн нэг талын талбай ${F(V, 'x')}$ болно.", f"The height comes from dividing by $x^2$. One side face has area ${F(V, 'x')}$.")), (m(f"{sq} + {F(V, 'x')}"), "slip", ("Хажуугийн зөвхөн нэг талыг тооцжээ. Ийм тал дөрөв бий.", "Only one side face was counted. There are four of them."))],
             (f"Өндөр $h = {F(V, 'x^2')}$. Хажуугийн дөрвөн тал $4xh = {F(4 * V, 'x')}$, квадрат тал{'' if n == 1 else ' хоёр'}: ${sq}$. Нийт ${ans}$.", f"The height is $h = {F(V, 'x^2')}$. The four side faces give $4xh = {F(4 * V, 'x')}$ and the square {'face gives' if n == 1 else 'faces give'} ${sq}$. In total ${ans}$."),
             ("Эзэлхүүнээс хайрцгийн өндрийг $x$-ээр илэрхийлээрэй.", "Use the volume to write the height in terms of $x$."), [f"Eq(simplify({n}*x**2 + 4*x*({V}/x**2) - ({px(ans)})), 0)"], fig=cube_fig("x"))


@G.kind("modelling", 3, [(360, 3, 6, 12), (300, 5, 3, 20), (280, 1, 5, 7)])
def _(T, a, d, nn):
    assert Q(T, nn) - Q(T, nn + a) == d
    return P(f"Хэсэг найз автобус хөлсөлж, ${big(T * 1000)}$ төгрөгийг тэнцүү хуваахаар болжээ. Дахин ${a}$ хүн нэгдэхэд нэг хүний төлөх мөнгө ${big(d * 1000)}$ төгрөгөөр багасав. Эхэндээ хэдэн найз байсан бэ?", f"A group of friends hires a bus and agrees to share the ${big(T * 1000)}$ tugriks equally. When ${a}$ more {'person joins' if a == 1 else 'people join'}, each person pays ${big(d * 1000)}$ tugriks less. How many friends were there at first?",
             m(nn), [(m(nn - a), "slip", ("Нэгдсэн хүнийг эхний тооноос хасжээ. Тэгшитгэлийн $n$ өөрөө эхний тоо.", "The people who joined were subtracted. The $n$ in the equation is already the first number.")), (m(nn + a), "halfway-answer", ("Энэ нь эцсийн хүний тоо. Эхний тоог асуусан.", "That is the number at the end. The question asks for the number at first.")), (n_(Q(T, a * d)), "slip", ("Нийт мөнгийг нэмэгдсэн хүний тоо ба багассан дүнд шууд хуваажээ. Нэг хүний төлөх мөнгийг хоёр тохиолдолд бичиж хасна.", "The total was divided by the extra people and the saving. Write what one person pays in each case and subtract.")), (n_(Q(T, d)), "slip", ("Нийт мөнгийг зөвхөн багассан дүнд хуваажээ.", "The total was divided by the saving only."))],
             (f"Эхний хүний тоог $n$ гэвэл ${F(big(T * 1000), 'n')} - {F(big(T * 1000), f'n + {a}')} = {big(d * 1000)}$. Эндээс $n(n + {a}) = {T * a // d}$, эерэг шийд нь $n = {nn}$.", f"Let $n$ be the first number: ${F(big(T * 1000), 'n')} - {F(big(T * 1000), f'n + {a}')} = {big(d * 1000)}$. This gives $n(n + {a}) = {T * a // d}$, and the positive solution is $n = {nn}$."),
             ("Нэг хүний төлөх мөнгийг өмнө ба дараа гэж хоёр бутархайгаар бичээрэй.", "Write what one person pays before and after as two fractions."), [f"Eq(FiniteSet(*solve({T}/x - {T}/(x+{a}) - {d}, x)), FiniteSet({nn}, {-nn - a}))"])


@G.kind("modelling", 3, [(2, 3, 6), (6, 5, 15), (4, 6, 12)])
def _(t, d, s):
    f = s - d
    assert Q(1, s) + Q(1, f) == Q(1, t)
    return P(f"Хоёр насос зэрэг ажиллаад усан санг ${t}$ цагт дүүргэнэ. Дангаараа ажиллахад нэг нь нөгөөгөөсөө ${d}$ цагаар удаан дүүргэдэг. Удаан насос дангаараа санг хэдэн цагт дүүргэх вэ?", f"Two pumps together fill a pool in ${t}$ hours. Alone, one of them needs ${d}$ hours more than the other. In how many hours does the slower pump fill the pool alone?",
             hours(s), [(hours(f), "halfway-answer", ("Энэ нь хурдан насосны хугацаа.", "That is the time of the faster pump.")), (hours(2 * t), "slip", ("Хоёр насос ижил хурдтай биш. Нэг нь нөгөөгөөсөө удаан.", "The pumps are not equally fast. One is slower than the other.")), (hours(t + d), "slip", ("Хамтын хугацаан дээр зөрүүг нэмжээ. Хурдан насос ч дангаараа хамтынхаас удаан дүүргэнэ.", "The difference was added to the time together. Even the faster pump alone needs longer than both together."))],
             (f"Хурдан насосны хугацааг $x$ гэвэл $\\frac{{1}}{{x}} + \\frac{{1}}{{x + {d}}} = \\frac{{1}}{{{t}}}$. ${quad(1, d - 2 * t, -t * d)} = 0$, эерэг шийд нь $x = {f}$. Удаан насос ${f} + {d} = {s}$ цаг.", f"Let the faster pump need $x$ hours: $\\frac{{1}}{{x}} + \\frac{{1}}{{x + {d}}} = \\frac{{1}}{{{t}}}$. Then ${quad(1, d - 2 * t, -t * d)} = 0$ and the positive solution is $x = {f}$. The slower pump needs ${f} + {d} = {s}$ hours."),
             ("Хоёр насосны нэг цагт дүүргэх хэсгийг нэмээрэй.", "Add the parts of the pool that the two pumps fill in one hour."), [f"Eq(FiniteSet(*solve(1/x+1/(x+{d})-Rational(1,{t}), x)), FiniteSet({f}, {-t * d // f}))", f"Eq({f}+{d}, {s})", f"Eq(x**2+({d - 2 * t})*x-{t * d}, expand((x-{f})*(x+{t * d // f})))"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдаа ба дүгнэлт", "Mistakes and claims"),
         ("Дүгнэлт бүрийг нэг жишээгээр шалгаж, алдааг засаарай.", "Test each claim on an example and correct each mistake."),
         ("Рационал функц, тэгшитгэлийн тухай дүгнэлтийг шалгаж, алдааг олж засах.", "Test claims about rational functions and equations, and find and correct mistakes."),
         ("Нэг эсрэг жишээ «үргэлж» гэсэн дүгнэлтийг няцаана.", "One counterexample is enough to reject an “always”."))

AW = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}


@H.kind("explain", 2, [
    ("s", ("$x = 2$ үед рационал функцийн хуваарь тэг болдог бол график нь $x = 2$ босоо асимптоттой.", "If the denominator of a rational function is zero at $x = 2$, its graph has the vertical asymptote $x = 2$."),
     ("$\\frac{1}{x - 2}$ үед үнэн, харин $\\frac{x^2 - 4}{x - 2}$-ийн график тэнд цоорхойтой.", "It is true for $\\frac{1}{x - 2}$, but the graph of $\\frac{x^2 - 4}{x - 2}$ has a hole there."),
     ("Хуваарийн тэг бүр асимптот өгдөггүй. $\\frac{x^2 - 4}{x - 2}$-ийг шалгаарай.", "Not every zero of the denominator gives an asymptote. Try $\\frac{x^2 - 4}{x - 2}$."),
     ("$\\frac{1}{x - 2}$ функцийг шалгаарай. Түүний график ийм асимптоттой.", "Try $\\frac{1}{x - 2}$. Its graph does have this asymptote."), ["Eq(limit((x**2-4)/(x-2), x, 2), 4)", "Eq(limit(1/(x-2), x, 2, '+'), oo)"]),
    ("n", ("Рационал функцийн график босоо асимптоттойгоо огтлолцоно.", "The graph of a rational function crosses its vertical asymptote."),
     ("$x = a$ босоо асимптот бол $f(a)$ тодорхойлогдохгүй, иймд график $x = a$ шулуун дээр цэггүй.", "If $x = a$ is a vertical asymptote, $f(a)$ is undefined, so the graph has no point on the line $x = a$."),
     ("Огтлолцоход $x = a$ үеийн утга хэрэгтэй. Тэнд хуваарь тэг.", "Crossing needs a value at $x = a$. The denominator is zero there."),
     ("Хэвтээ асимптоттой андуурсан байж магадгүй. Босоо асимптот дээр функц утгагүй.", "This may be a mix-up with horizontal asymptotes. On a vertical asymptote the function has no value."), ["Eq(limit(1/(x-2), x, 2, '+'), oo)"]),
    ("a", ("Рационал функцийн хүртвэрийн зэрэг хуваарийн зэргээс бага бол график нь $y = 0$ хэвтээ асимптоттой.", "If the numerator of a rational function has a smaller degree than the denominator, its graph has the horizontal asymptote $y = 0$."),
     ("$x$ маш их болоход хуваарь хүртвэрээс олон дахин их болж, утга $0$-д ойртоно.", "For very large $x$ the denominator is many times larger than the numerator, so the values approach $0$."),
     ("График $y = 0$-ийг дунд хэсэгтээ огтолж болно. Асимптот нь зөвхөн маш их $x$-ийн тухай хэлдэг.", "The graph may cross $y = 0$ in the middle. The asymptote only describes very large $x$."),
     ("$\\frac{1}{x}$ функцийг шалгаарай. Түүний график ийм асимптоттой.", "Try $\\frac{1}{x}$. Its graph does have this asymptote."), ["Eq(limit((5*x-3)/(x**2+1), x, oo), 0)"])])
def _(r, cl, why, fb1, fb2, chk):
    rest = [k for k in "asn" if k != r]
    fbs = {"s": {"a": fb1, "n": fb2}, "n": {"a": fb1, "s": fb2}, "a": {"s": fb1, "n": fb2}}[r]
    third = ("зөвхөн $x > 0$ үед", "only for $x > 0$")
    return P(f"«{cl[0]}» Энэ дүгнэлт хэзээ үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгээр хариулаарай.", f"“{cl[1]}” When is this claim true? Answer with one of the words always, sometimes, never.",
             AW[r], [(AW[k], "claim", fbs[k]) for k in rest] + [(third, "claim", ("$x$-ийн тэмдэг энд хамаагүй.", "The sign of $x$ does not matter here."))],
             why, ("Хуваарь нь өөр өөр хоёр, гурван функц дээр шалгаарай.", "Test it on two or three functions with different denominators."), chk)


@H.kind("find-the-mistake", 2, [(6, 2), (12, 4), (-15, 6)])
def _(a, c):
    x = 1 / (Q(1, c) - Q(1, a))
    L = f"\\frac{{1}}{{x}} {plus(1 if a > 0 else -1, abs(a))}"
    s = f"x {'+' if a > 0 else '-'} {abs(a)}"
    return P(f"Туяа ${L} = {F(1, c)}$ тэгшитгэлийн бутархай бүрийг урвуулж, ${s} = {c}$ гэж бичээд $x = {c - a}$ гэжээ. Алдааг засаж, тэгшитгэлийг бодоорой.", f"Tuya turned over every fraction in ${L} = {F(1, c)}$, wrote ${s} = {c}$ and got $x = {c - a}$. Correct the mistake and solve the equation.",
             xs(x), [(xs(Q(1, c) - Q(1, a)), "halfway-answer", ("Энэ нь $\\frac{1}{x}$-ийн утга.", "That is the value of $\\frac{1}{x}$.")), (xs(abs(a) - c), "slip", ("Хуваариудыг хасжээ. Бутархайнуудыг өөрсдийг нь хасах хэрэгтэй.", "The denominators were subtracted. Subtract the fractions themselves.")), (xs(1 / (Q(1, c) + Q(1, a))), "root-sign", ("Нэг бутархайг нөгөө талд шилжүүлэхэд тэмдэг нь солигдоно.", "A fraction changes its sign when it moves to the other side.")), (xs(-x), "root-sign")],
             (f"{'Нийлбэрийн урвуу нь урвуу тоонуудын нийлбэр' if a > 0 else 'Ялгаврын урвуу нь урвуу тоонуудын ялгавар'} биш. $\\frac{{1}}{{x}} = {F(1, c)} {plus(-1 if a > 0 else 1, abs(a))} = {rat(1 / x)}$, иймд $x = {rat(x)}$.", f"The reciprocal of a {'sum is not the sum' if a > 0 else 'difference is not the difference'} of the reciprocals. $\\frac{{1}}{{x}} = {F(1, c)} {plus(-1 if a > 0 else 1, abs(a))} = {rat(1 / x)}$, so $x = {rat(x)}$."),
             ("Урвуулахаас өмнө $\\frac{1}{x}$-ийг нэг бутархайтай тэнцүүлээрэй.", "Before turning anything over, write $\\frac{1}{x}$ equal to a single fraction."), [solved(L, F(1, c), x)])


@H.kind("compare", 3, [("\\frac{x^2 - x - 6}{x - 3}", 3, 5, 0, "x + 2 = 5", "x = 3", "x = 3"), ("\\frac{(x - 2)(x^2 - 1)}{x - 2}", 2, 3, 1, "x^2 - 1 = 3", "x = -2,\\ x = 2", "x = 2"), ("\\frac{x^2(x + 1)}{x + 1}", -1, 4, 2, "x^2 = 4", "x = -2,\\ x = 2", "x = -1")])
def _(f, h, c, n, eq, r, ex):
    rest = [v for v in (1, 2, 0, 3) if v != n]
    fb = {0: ("График энэ өндөрт цэгтэй. $f(x)$-ийг өгсөн тоотой тэнцүүлж бодоорой.", "The graph does have points at this height. Solve the equation $f(x) = $ the given number."),
          3: ("Хураасны дараа гарах тэгшитгэл хамгийн ихдээ хоёр шийдтэй.", "After cancelling, the equation has at most two solutions.")}
    lim = ("Хуваарийг тэг болгох $x$ шийд болж чадахгүй. Гарсан шийд бүрийг шалгаарай.", "A value of $x$ that makes the denominator zero cannot be used. Test each solution.")
    two = ("Квадрат тэгшитгэлийн хоёр шийдийг хоёуланг нь шалгаарай.", "Test both solutions of the quadratic equation.")
    return P(f"$f(x) = {f}$ функцийн график ба $y = {c}$ шулуун хэдэн ерөнхий цэгтэй вэ?", f"How many points do the graph of $f(x) = {f}$ and the line $y = {c}$ have in common?",
             m(n), [(m(v), "count", (two if n == 2 and v == 1 else fb.get(v, lim))) for v in rest],
             (f"Хураавал ${eq}$, эндээс ${r}$. Харин $x \\neq {h}$ байх ёстой. Үлдсэн шийдийн тоо ${n}$.", f"Cancelling gives ${eq}$, so ${r}$. But $x \\neq {h}$ must hold. The number of solutions left is ${n}$."),
             ("Хураахаасаа өмнө тодорхойлогдох мужийг бичээрэй.", "Write down the domain before you cancel."), [f"Eq(len(Complement(FiniteSet(*solve(cancel({px(f)}) - {c}, x)), FiniteSet({h}))), {n})"])


STEPS = [
    (2, ["\\frac{4}{x - 1} - \\frac{2}{x + 1}", "\\frac{4(x + 1) - 2(x - 1)}{(x - 1)(x + 1)}", "\\frac{4x + 4 - 2x - 2}{(x - 1)(x + 1)}", "\\frac{2x + 2}{(x - 1)(x + 1)}", "\\frac{2}{x - 1}"],
     ("Хаалт нээхэд $-2 \\cdot (-1) = +2$ байх ёстой.", "Expanding must give $-2 \\cdot (-1) = +2$.")),
    (1, ["\\frac{3}{x + 2} + \\frac{1}{x - 2}", "\\frac{3(x + 2) + (x - 2)}{(x + 2)(x - 2)}", "\\frac{3x + 6 + x - 2}{(x + 2)(x - 2)}", "\\frac{4x + 4}{(x + 2)(x - 2)}", "\\frac{4(x + 1)}{(x + 2)(x - 2)}"],
     ("Хүртвэр бүрийг өөрийнх нь биш, нөгөө хуваариар үржүүлэх ёстой.", "Each numerator must be multiplied by the other denominator, not by its own.")),
    (4, ["\\frac{x}{x - 3} - \\frac{3}{x + 3}", "\\frac{x(x + 3) - 3(x - 3)}{(x - 3)(x + 3)}", "\\frac{x^2 + 3x - 3x + 9}{(x - 3)(x + 3)}", "\\frac{x^2 + 9}{x^2 - 9}", "-1"],
     ("$x^2$ ба $9$ нь үржигдэхүүн биш, нэмэгдэхүүн тул хураагдахгүй.", "$x^2$ and $9$ are terms, not factors, so they cannot be cancelled."))]


@H.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    r, st, why = STEPS[i]
    T = lambda a: table([a, "$=$"], [[m(k), m(s)] for k, s in enumerate(st[1:], 1)])
    chk = [same(st[k - 1], st[k]) if k != r else f"Ne((({px(st[k - 1])}) - ({px(st[k])})).subs(x, 5), 0)" for k in range(1, 5)]
    fb = ("Энэ алхмыг өмнөхтэй нь жишихэд тэнцүү байна. $x$-ийн оронд тоо тавьж шалгаарай.", "This step is equal to the one before it. Put a number in place of $x$ to check.")
    return P(f"Анар ${st[0]}$ илэрхийллийг хялбарчилсан алхмуудыг хүснэгтэд бичжээ. Алдаа яг нэг алхамд гарсан. Тэр алхмын дугаарыг бичээрэй.{T('алхам')}", f"The table shows how Anar simplified ${st[0]}$. Exactly one step contains a mistake. Write the number of that step.{T('step')}",
             m(r), [(m(k), "wrong-step", fb) for k in (1, 2, 3, 4) if k != r],
             why, ("Алхам бүрийг өмнөхтэй нь жишиж, нэг тоо орлуулж шалгаарай.", "Compare each step with the one before it by putting in one number."), chk)


@H.kind("figure", 2, [(2, 1, 3, "h"), (-4, -2, 1, "a"), (3, -1, -2, "k")])
def _(a, h, k, w):
    f = lambda a, h, k: f"$y = {over(a, bare(h))} {'+' if k > 0 else '-'} {abs(k)}$"
    s = {"h": (a, -h, k), "a": (-a, h, k), "k": (a, h, -k)}
    p = h + (abs(a) if abs(a) != 4 else 2)
    fb = {"h": ("Босоо асимптотыг зургаас дахин уншаарай. Хуваарь тэнд тэг болно.", "Read the vertical asymptote from the figure again. The denominator is zero there."), "a": ("Салбарууд асимптотуудын аль талд байгааг хараарай. Хүртвэрийн тэмдэг үүнийг заана.", "See on which side of the asymptotes the branches lie. The sign of the numerator decides this."), "k": ("Хэвтээ асимптотын өндрийг зургаас дахин уншаарай.", "Read the height of the horizontal asymptote from the figure again.")}
    return P(f"Марал зурагт байгаа графикийн тэгшитгэлийг {f(*s[w])} гэж бичжээ. Зөвхөн нэг тэмдэг буруу. Зөв тэгшитгэлийг $y$-ээр эхлүүлж бичээрэй.", f"Maral wrote {f(*s[w])} for the graph in the figure. Only one sign is wrong. Write the correct equation, starting with $y$.",
             f(a, h, k), [(f(*s[q]), "wrong-sign", fb[q]) for q in (w, *[z for z in "hak" if z != w])],
             (f"Асимптотууд нь $x = {h}$ ба $y = {k}$. Тэмдэглэсэн цэгийг шалгавал: $x = {p}$ үед $y = {rat(Q(a, p - h) + k)}$. Иймд {f(a, h, k)}.", f"The asymptotes are $x = {h}$ and $y = {k}$. Check the marked point: at $x = {p}$, $y = {rat(Q(a, p - h) + k)}$. So the equation is {f(a, h, k)}."),
             ("Асимптотуудыг тэгшитгэлтэй тулгаад, дараа нь тэмдэглэсэн цэгийг шалгаарай.", "Compare the asymptotes with the equation, then test the marked point."), [f"Eq(Rational({a},{p - h})+({k}), {rat(Q(a, p - h) + k)})", f"Ne({s[w][0]}/Rational({p}-({s[w][1]}))+({s[w][2]}), {rat(Q(a, p - h) + k)})"],
             fig=plane(x=GX, y=GX, paths=hyper(a, h, k, GX, GX), lines=[(0, k, None, True)], verticals=[dict(x=h, dashed=True)], points=[(p, int(Q(a, p - h) + k))]))


OR = [("x > 1", ("\\frac{1}{x}", "\\frac{1}{x + 1}", "\\frac{1}{x - 1}"), (1, 0, 2), Q(2), "Гурван хүртвэр ижил, хуваариуд эерэг. Хуваарь их байх тусам бутархай бага.", "The numerators are equal and the denominators are positive. The larger the denominator, the smaller the fraction."),
      ("0 < x < 1", ("\\frac{1}{x}", "\\frac{1}{x + 1}", "\\frac{1}{x - 1}"), (2, 1, 0), Q(1, 2), "$x - 1 < 0$ тул нэг бутархай сөрөг. Үлдсэн хоёрын хуваарь их нь бага.", "$x - 1 < 0$, so one fraction is negative. Of the other two, the one with the larger denominator is smaller."),
      ("x > 1", ("\\frac{x}{x + 1}", "\\frac{x + 1}{x}", "\\frac{x - 1}{x}"), (2, 0, 1), Q(2), "$1$-тэй жишнэ: $\\frac{x - 1}{x} = 1 - \\frac{1}{x}$, $\\frac{x}{x + 1} = 1 - \\frac{1}{x + 1}$, харин $\\frac{x + 1}{x} > 1$.", "Compare with $1$: $\\frac{x - 1}{x} = 1 - \\frac{1}{x}$ and $\\frac{x}{x + 1} = 1 - \\frac{1}{x + 1}$, but $\\frac{x + 1}{x} > 1$.")]


@H.kind("compare", 3, [(0,), (1,), (2,)])
def _(i):
    cond, e, o, t, wmn, wen = OR[i]
    ch = lambda o: "$" + " < ".join(e[j] for j in o) + "$"
    a, b, c = o
    fb = ("Нөхцөлд тохирох нэг тоо авч гурван утгыг бодоорой.", "Take one number that fits the condition and work out the three values.")
    sub = lambda j: f"({px(e[j])}).subs(x, {rq(t)})"
    return P(f"${cond}$ үед ${e[0]}$, ${e[1]}$, ${e[2]}$ бутархайг багаас нь их рүү эрэмбэлж, $<$ тэмдгээр холбож бичээрэй.", f"For ${cond}$, put ${e[0]}$, ${e[1]}$ and ${e[2]}$ in order from smallest to largest, joined with $<$.",
             ch(o), [(ch((c, b, a)), "order", ("Их нь эхэнд орсон байна. Багаас нь их рүү эрэмбэлнэ.", "The largest came first. Go from smallest to largest.")), (ch((b, a, c)), "order", fb), (ch((a, c, b)), "order", fb)],
             (wmn + f" Иймд {ch(o)}.", wen + f" So {ch(o)}."),
             ("Нэг тоо орлуулж дарааллыг таамаглаад, дараа нь шалтгааныг олоорой.", "Try one number to guess the order, then look for the reason."), [f"{sub(a)} < {sub(b)}", f"{sub(b)} < {sub(c)}", f"Eq({len(set(o))}, 3)"])


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Хэцүү бодлого. Шууд бодохоосоо өмнө зүй тогтлыг нь хайгаарай.", "Hard problems. Look for a pattern before you calculate."),
          ("Рационал функцийн бүтэц, зүй тогтлыг ашиглан хэцүү бодлого бодох.", "Use the structure of rational functions to solve hard problems."),
          ("Жижиг тохиолдлоос эхэлж, юу давтагдаж, юу хураагдаж байгааг ажиглана.", "Start with small cases and see what repeats and what cancels."))


@X_.kind("figure", 4, [(2, 6, 6), (2, 4, 4), (1, 6, 3)])
def _(a, b, c):
    k = a * b
    d = Q(k, c)
    s = abs(a * d - c * b) / Q(2)
    return P(f"Зурагт $x > 0$ үед $y = {F('k', 'x')}$ функцийн график, түүн дээрх $A$, $B$ цэгийг харуулав. $O$ нь координатын эх. $OAB$ гурвалжны талбайг олоорой.", f"The figure shows the graph of $y = {F('k', 'x')}$ for $x > 0$ with the points $A$ and $B$ on it. $O$ is the origin. Find the area of triangle $OAB$.",
             n_(s), [(n_(2 * s), "slip", ("Хоёрт хуваахаа мартжээ.", "The division by two was forgotten.")), (n_(k), "slip", ("Энэ нь $k$, нэг цэгийн координатуудын үржвэр.", "That is $k$, the product of the coordinates of one point.")), (n_(Q(k, 2)), "slip", ("Энэ нь нэг цэгээс тэнхлэгт перпендикуляр буулгахад үүсэх гурвалжны талбай.", "That is the area of the triangle made by one point and an axis."))],
             (f"$A{pt(a, b)}$, $B{pt(c, d)}$. $A$, $B$ цэгээс $x$ тэнхлэгт перпендикуляр буулгавал талбай нь трапецынхтай тэнцүү, учир нь хоёр тэгш өнцөгт гурвалжин тус бүр ${rat(Q(k, 2))}$ талбайтай: $\\frac{{{b} + {rat(d)}}}{{2}} \\cdot ({c} - {a}) = {rat(s)}$.", f"$A{pt(a, b)}$ and $B{pt(c, d)}$. Drop perpendiculars from $A$ and $B$ to the $x$-axis. The two right triangles both have area ${rat(Q(k, 2))}$, so the area asked for equals that of the trapezoid: $\\frac{{{b} + {rat(d)}}}{{2}} \\cdot ({c} - {a}) = {rat(s)}$."),
             ("$A$, $B$ цэгээс $x$ тэнхлэгт перпендикуляр буулгаарай.", "Drop perpendiculars from $A$ and $B$ to the $x$-axis."), [f"Eq(Abs(Matrix([[{a},{b}],[{c},{rat(d)}]]).det())/2, {rq(s)})", f"Eq(Rational({b + d},2)*({c - a}), {rq(s)})"],
             fig=plane(x=(-1, 7), y=(-1, 7), paths=curve(pole(k), (0.05, 7), (0, 7), 200), points=[(a, b, "A"), (c, int(d), "B")]))


def orbit(f, x, n):
    for _ in range(n):
        x = f(x)
    return x


@X_.kind("multi-step", 4, [("\\frac{1}{1 - x}", "1/(1-x)", 3, 100, 3), ("\\frac{x - 1}{x + 1}", "(x-1)/(x+1)", 2, 50, 4), ("\\frac{x - 3}{x + 1}", "(x-3)/(x+1)", 2, 2027, 3)])
def _(f, code, x0, n, per):
    import sympy as sp
    fn = lambda v: sp.sympify(code).subs("x", v)
    cyc = [Q(orbit(fn, sp.Integer(x0), i)) for i in range(per)]
    assert orbit(fn, sp.Integer(x0), per) == x0 and len(set(cyc)) == per
    r = cyc[n % per]
    others = [v for v in cyc if v != r]
    fb = ("Энэ утга дараалалд гарна, гэхдээ өөр байранд. Үлдэгдлээ шалгаарай.", "This value does occur in the sequence, but at another place. Check your remainder.")
    chain = " \\to ".join(rat(v) for v in cyc + [Q(x0)])
    return P(f"$f(x) = {f}$. $x = {x0}$ тооноос эхлээд $f$-ийг дараалан ${n}$ удаа хэрэглэв, өөрөөр хэлбэл гарсан утга бүрийг дахин $f$-д орлуулав. Эцэст нь ямар тоо гарах вэ?", f"$f(x) = {f}$. Start with $x = {x0}$ and apply $f$ exactly ${n}$ times in a row, each time putting the last result back into $f$. What number comes out at the end?",
             n_(r), [(n_(v), "wrong-place", fb) for v in others] + [(n_(-r), "root-sign", ("Тэмдэг буруу байна. Эхний хэдэн утгыг дахин бодоорой.", "The sign is wrong. Work out the first few values again.")), (n_(1 / r), "upside-down")],
             (f"${chain}$: утга ${per}$ алхам тутамд давтагдана. ${n} = {per} \\cdot {n // per} + {n % per}$ тул ${n % per}$ алхмын дараах утга гарна: ${rat(r)}$.", f"${chain}$: the values repeat every ${per}$ steps. ${n} = {per} \\cdot {n // per} + {n % per}$, so the result is the value after ${n % per}$ {'step' if n % per == 1 else 'steps'}: ${rat(r)}$."),
             ("Эхний таван утгыг бодоод, хэзээ давтагдаж эхлэхийг ажиглаарай.", "Work out the first five values and see when they start to repeat."),
             [f"Eq({('Lambda(x, ' + code + ')')}({rq(cyc[i])}), {rq(cyc[(i + 1) % per])})" for i in range(per)] + [f"Eq({n} % {per}, {n % per})"])


@X_.kind("multi-step", 4, [10, 25, 50])
def _(n):
    v = Q(n + 1, 2 * n)
    f = lambda k: f"\\left(1 - \\frac{{1}}{{{k}^2}}\\right)"
    return P(f"Үржвэрийг олоорой: $${f(2)}{f(3)}{f(4)} \\cdots {f(n)}$$", f"Find the product: $${f(2)}{f(3)}{f(4)} \\cdots {f(n)}$$",
             n_(v), [(n_(Q(1, 2)), "slip", ("Эхний хэсгээс $\\frac{1}{2}$ үлдэнэ, харин сүүлийн хэсгээс бас нэг үржигдэхүүн үлдэнэ.", "The first part leaves $\\frac{1}{2}$, but the last part leaves a factor as well.")), (n_(Q(n + 1, n)), "slip", ("Энэ нь зөвхөн сүүлийн хэсгээс үлдэх үржигдэхүүн.", "That is only the factor left from the last part.")), (n_(Q(n - 1, 2 * n)), "slip", (f"Төгсгөлд $1 + \\frac{{1}}{{{n}}}$ үржигдэхүүн үлдэнэ. Тэмдгийг шалгаарай.", f"The factor left at the end is $1 + \\frac{{1}}{{{n}}}$. Check the sign.")), (n_(1 - Q(1, n * n)), "slip")],
             (f"$1 - \\frac{{1}}{{k^2}} = \\frac{{k - 1}}{{k}} \\cdot \\frac{{k + 1}}{{k}}$. Эхний бутархайнуудын үржвэр $\\frac{{1}}{{{n}}}$, хоёр дахь бутархайнуудынх ${F(n + 1, 2)}$. Нийт ${F(n + 1, 2 * n)}{'' if v.q == 2 * n else ' = ' + rat(v)}$.", f"$1 - \\frac{{1}}{{k^2}} = \\frac{{k - 1}}{{k}} \\cdot \\frac{{k + 1}}{{k}}$. The first fractions multiply to $\\frac{{1}}{{{n}}}$ and the second ones to ${F(n + 1, 2)}$. In total ${F(n + 1, 2 * n)}{'' if v.q == 2 * n else ' = ' + rat(v)}$."),
             ("Хаалт бүрийг хоёр бутархайн үржвэр болгон задлаарай.", "Factor each bracket into a product of two fractions."), [f"Eq(Product(1-1/k**2, (k, 2, {n})).doit(), {rq(v)})"])


@X_.kind("multi-step", 5, [4, 6, 12])
def _(n):
    div = [d for d in range(1, n * n + 1) if n * n % d == 0]
    c = (len(div) + 1) // 2
    return P(f"$x$, $y$ натурал тоонууд бөгөөд $x \\le y$. $\\frac{{1}}{{x}} + \\frac{{1}}{{y}} = \\frac{{1}}{{{n}}}$ байх $(x,\\ y)$ хос хэдэн ширхэг байх вэ?", f"$x$ and $y$ are natural numbers with $x \\le y$. How many pairs $(x,\\ y)$ satisfy $\\frac{{1}}{{x}} + \\frac{{1}}{{y}} = \\frac{{1}}{{{n}}}$?",
             m(c), [(m(len(div)), "slip", ("$x \\le y$ нөхцөлийг тооцоогүй тул хосууд давхар тоологджээ.", "The condition $x \\le y$ was not used, so pairs were counted twice.")), (m(c - 1), "slip", (f"Нэг хос дутуу. $x = y = {2 * n}$ бас тохирно.", f"One pair is missing. $x = y = {2 * n}$ also works.")), (m(1), "slip", (f"Зөвхөн $x = y = {2 * n}$ биш. Өөр хосууд бий.", f"$x = y = {2 * n}$ is not the only pair."))],
             (f"${n}(x + y) = xy$-ээс $(x - {n})(y - {n}) = {n * n}$. $x$, $y$ хоёулаа {W(n, 'abl')} их тул {W(n * n, 'acc')} хоёр натурал тооны үржвэрт хэдэн янзаар задлахыг олно. Үржигдэхүүний дарааллыг тооцохгүй: ${c}$.", f"From ${n}(x + y) = xy$ we get $(x - {n})(y - {n}) = {n * n}$. Both $x$ and $y$ are greater than ${n}$, so count the ways to write ${n * n}$ as a product of two natural numbers, in any order: ${c}$."),
             (f"Тэгшитгэлийг $(x - {n})(y - {n})$ үржвэр гарахаар хувиргаарай.", f"Rearrange the equation so that the product $(x - {n})(y - {n})$ appears."), [f"Eq(ceiling(divisor_count({n * n})/2), {c})", *[f"Eq(Rational(1,{n + d})+Rational(1,{n + n * n // d}), Rational(1,{n}))" for d in div[:c]]])


@X_.kind("multi-step", 5, [(1, 4), (1, 9), (2, 16)])
def _(r, c):
    s = int(c ** 0.5)
    k0 = r + Q(c, r)
    f = F(f"x^2 - kx + {c}", bare(r))
    ks = sorted([k0, Q(2 * s), Q(-2 * s)])
    K = lambda *v: "$" + ",\\ ".join(f"k = {rat(t)}" for t in sorted(v)) + "$"
    return P(f"${f} = 0$ тэгшитгэл яг нэг шийдтэй байх $k$-ийн бүх утгыг олоорой.", f"Find every value of $k$ for which the equation ${f} = 0$ has exactly one solution.",
             K(*ks), [(K(2 * s, -2 * s), "missed-value", (f"Квадрат тэгшитгэлийн нэг шийд нь $x = {r}$ байж хасагдах тохиолдлыг мартжээ.", f"One case is missing: a root of the quadratic may be $x = {r}$, which is excluded.")), (K(k0), "missed-value", ("Дискриминант тэг байх тохиолдлыг мартжээ.", "The case where the discriminant is zero is missing.")), (K(k0, 2 * s), "missed-value", ("Дискриминант тэг байх $k$ хоёр утгатай: эерэг ба сөрөг.", "The discriminant is zero for two values of $k$, one positive and one negative."))],
             (f"Дискриминант $k^2 - {4 * c} = 0$ үед $k = \\pm {2 * s}$, давхар шийд нь $x = \\pm {s}$, зөвшөөрөгдөнө. Эсвэл нэг шийд нь $x = {r}$: ${r * r} - {'' if r == 1 else r}k + {c} = 0$, $k = {rat(k0)}$, үлдэх шийд нь $x = {rat(Q(c, r))}$.", f"When the discriminant $k^2 - {4 * c} = 0$, $k = \\pm {2 * s}$ and the double root $x = \\pm {s}$ is allowed. Or one root is $x = {r}$: ${r * r} - {'' if r == 1 else r}k + {c} = 0$, $k = {rat(k0)}$, and the root left is $x = {rat(Q(c, r))}$."),
             ("Квадрат тэгшитгэл нэг шийдтэй байх, эсвэл хоёр шийдийн нэг нь хуваарийг тэг болгох гэсэн хоёр тохиолдол бий.", "There are two cases: the quadratic has one root, or it has two and one of them makes the denominator zero."),
             [f"Eq((({rq(k)})**2-{4 * c})*(({r})**2-({rq(k)})*{r}+{c}), 0)" for k in ks] + [f"Ne({s}, {r})", f"Ne({rq(Q(c, r))}, {r})"])


PARTS = [A, B, C, D, EE, FF, G, H, X_]
