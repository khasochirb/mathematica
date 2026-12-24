# -*- coding: utf-8 -*-
"""Algebra 2 · Functions and transformations.

Skill: treat f(x) as an object: use its notation on numbers and expressions,
read its domain and range, move, reflect and stretch its graph, and work with
absolute-value and piecewise functions.
What goes wrong: f(a + b) split into f(a) + f(b), the direction of f(x + 3),
the constant added before the stretch, the bars opened before they stand
alone, a solution kept outside its own piece.
Can do it: pass between a formula, a graph, a table and a story, work back to
an unknown transformation or parameter, and say when a claim fails.
"""
from bank_kit import WHY, P, Part, Q, S, W, curve, geo_fig, big, lin, nline, par, plane, pt, rat, seg, sg, table

UNIT, PREFIX = "functions-and-transformations", "alg2-ft"
TITLE = ("Функц ба түүний хувиргалт", "Functions & Transformations")
BLURB = ("Функцийн тэмдэглэгээ, тодорхойлогдох ба утгын муж, графикийг шилжүүлэх, тэгш хэмээр хувиргах, сунгах, абсолют утга ба хэсэгчилсэн функц.",
         "Function notation, domain and range, shifting, reflecting and stretching graphs, absolute value and piecewise functions.")
MASTERY = {
    "skill": ("Функцийг томьёо, график, хүснэгтээр уншиж, графикийг $y = a \\cdot f(x-h) + k$ хэлбэрээр хувиргаж, абсолют утгатай ба хэсэгчилсэн функцтэй ажиллана.",
              "Read a function as a rule, a graph or a table, transform its graph as $y = a \\cdot f(x-h) + k$, and work with absolute-value and piecewise functions."),
    "mistakes": [
        ("$f(a + b)$-г $f(a) + f(b)$ гэж салгах.", "Splitting $f(a + b)$ into $f(a) + f(b)$."),
        ("$f(x + 3)$-ыг баруун тийш шилжилт гэж унших.", "Reading $f(x + 3)$ as a shift to the right."),
        ("Сунгахаас өмнө тогтмол тоог нэмэх.", "Adding the constant before the stretch."),
        ("Абсолют утгыг тусгаарлахаасаа өмнө хоёр тэгшитгэл болгон салгах.", "Splitting into two equations before the absolute value stands alone."),
        ("Хэсэгчилсэн функцийн нөхцөлд үл нийцэх шийдийг үлдээх.", "Keeping a solution that does not satisfy the condition of its piece."),
    ],
    "canDo": ("Томьёо, график, хүснэгт, өгүүлбэрийн аль нэгээс нөгөөд шилжиж, үл мэдэгдэх хувиргалт, параметрийг буцааж олж, буруу дүгнэлтийг няцаана.",
              "Pass between a formula, a graph, a table and a story, work back to an unknown transformation or parameter, and disprove a false claim."),
}
WHY.update({
    "inside-sign": ("Хэвтээ шилжилтийн чиглэлийг эсрэгээр авчээ. Доторх илэрхийлэл ямар $x$-д хэрэгтэй тоо болохыг шалгаарай.", "The sideways shift went the wrong way. Check which $x$ gives the number needed inside."),
    "outside-sign": ("Гадна талын тогтмол тооны тэмдгийг алджээ.", "The sign of the constant outside was lost."),
    "in-out": ("Хэвтээ ба босоо өөрчлөлтийг сольжээ.", "The horizontal and the vertical change are swapped."),
    "no-shift": ("Хэвтээ шилжилтийг тооцоогүй байна.", "The sideways shift was left out."),
    "forgot-a": ("Үржүүлэгчийг мартжээ.", "The factor was forgotten."),
    "a-sign": ("Үржүүлэгчийн тэмдгийг алджээ.", "The sign of the factor was lost."),
    "inverted-a": ("Харьцааг эсрэгээр нь авчээ.", "The ratio was taken upside down."),
    "k-scaled": ("Дараалал алдагдсан: эхлээд үржүүлж, дараа нь нэмнэ.", "The order slipped: multiply first, then add."),
    "sign": ("Тооцоонд нэг тэмдгийг алджээ.", "A sign was lost in the working."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "missing-one": ("Хариуны зарим нь дутуу байна.", "Some of the answers are missing."),
    "extra": ("Нөхцөлийг хангахгүй утга орсон байна.", "A value that breaks the condition is included."),
    "halfway": ("Энэ бол завсрын утга. Бодлогын асуултыг дахин уншаарай.", "That is a value on the way. Read the question again."),
    "flip": ("Тэнцэтгэл бишийн тэмдэг эсрэг байна. Нэг тоо авч шалгаарай.", "The inequality points the wrong way. Test one number."),
    "ends": ("Захын утга орох эсэхийг дахин шалгаарай.", "Check again whether the end values are included."),
    "swap": ("Хоёр тооны байрыг сольжээ.", "The two numbers are swapped."),
    "wrong-piece": ("Буруу хэсгийн томьёог хэрэглэжээ. Эхлээд нөхцөлийг шалгаарай.", "The wrong piece was used. Check the condition first."),
    "wrong-reason": ("Энэ нь үргэлж биелэхгүй. Өөр функц авч шалгаарай.", "That does not always hold. Test another function."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def co(a, t):
    a = Q(a)
    return t if a == 1 else "-" + t if a == -1 else rat(a) + t


def tail(k):
    return f" {sg(k)}" if k else ""


def xh(h, x="x"):
    """x - h as printed."""
    return f"{x} {sg(-Q(h))}" if h else x


def af(a, h, k, f="f"):
    return co(a, f"{f}({xh(h)})") + tail(k)


def rt(a, h, k):
    return co(a, f"\\sqrt{{{xh(h)}}}") + tail(k)


def ab(a, h, k=0):
    return co(a, f"|{xh(h)}|") + tail(k)


def qd(a, b, c, x="x"):
    t = co(a, f"{x}^2")
    if b:
        t += f" {'-' if b < 0 else '+'} {co(abs(Q(b)), x)}"
    return t + tail(c)


def xs(*v, x="x"):
    """x = 1, x = 2 from the smallest."""
    return "$" + ",\\ ".join(f"{x} = {rat(q)}" for q in sorted(set(map(Q, v)))) + "$"


def I(a, b, v="x", s=("\\le", "\\le")):
    return f"${rat(a)} {s[0]} {v} {s[1]} {rat(b)}$"


def ip(p, x):
    """The broken line through p at x; None outside."""
    for (a, b), (c, d) in zip(p, p[1:]):
        if a <= x <= c:
            return b + Q((d - b) * (Q(x) - a), c - a)
    return None


def hits(p, v):
    """How many points of the broken line are at height v (no flat piece at v)."""
    out = set()
    for (a, b), (c, d) in zip(p, p[1:]):
        assert not b == d == v
        if b != d and min(b, d) <= v <= max(b, d):
            out.add(a + Q((v - b) * (c - a), d - b))
    return len(out)


def gr(*paths, x=(-6, 6), y=(-6, 6), **kw):
    for k in ("points", "open"):
        if k in kw:
            kw[k] = [(float(p[0]), float(p[1]), *p[2:]) for p in kw[k]]
    return plane(x=x, y=y, paths=[[(float(a), float(b)) for a, b in p] for p in paths], **kw)


def cs(*rows):
    return "\\begin{cases} " + " \\\\ ".join(f"{e}, & {c}" for e, c in rows) + " \\end{cases}"


def units(k):
    return f"${k}$ {'unit' if k == 1 else 'units'}"


def side(h):
    return (f"${abs(h)}$ нэгж {'баруун' if h > 0 else 'зүүн'} тийш", f"{units(abs(h))} {'right' if h > 0 else 'left'}")


def up(k):
    return (f"${abs(k)}$ нэгж {'дээш' if k > 0 else 'доош'}", f"{units(abs(k))} {'up' if k > 0 else 'down'}")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Функцийн тэмдэглэгээ", "Function notation"),
         ("Оролтыг $x$ бүрийн оронд бүхлээр нь, хаалттай орлуулна.", "Put the whole input, in brackets, in place of every $x$."),
         ("Функцийн утгыг тоо ба илэрхийлэл дээр олох, өгсөн утгаас оролтыг буцааж олох.", "Evaluate a function at numbers and expressions, and work back from a value to the input."),
         ("$f(a + 3)$ олохдоо $x$ бүрийн оронд $(a + 3)$ бичнэ.", "For $f(a + 3)$ write $(a + 3)$ in place of every $x$."))


@A.kind("direct", 1, [(3, -5, 2), (1, 4, -6), (-2, 7, 5)])
def _(p, q, r):
    f = qd(p, q, r)
    A_ = lambda b, c, a=2 * p: f"${qd(a, b, c, 'a')}$"
    return P(f"$f(x) = {f}$. $f(a) + f(-a)$ нийлбэрийг хялбарчлаарай.", f"$f(x) = {f}$. Simplify the sum $f(a) + f(-a)$.",
             A_(0, 2 * r), [(n(2 * r), "sign", ("$(-a)^2 = a^2$ тул квадрат гишүүд хасагдахгүй, нэмэгдэнэ.", "$(-a)^2 = a^2$, so the square terms add, they do not cancel.")), (A_(2 * q, 2 * r), "sign", ("$f(-a)$-д $x$-тэй гишүүний тэмдэг солигдоно.", "In $f(-a)$ the term with $x$ changes sign.")), (A_(0, r), "arith", ("Сул гишүүн $f(a)$ ба $f(-a)$ хоёуланд нь бий.", "The constant term is in both $f(a)$ and $f(-a)$."))],
             (f"$f(-a) = {qd(p, -q, r, 'a')}$, $f(a) = {qd(p, q, r, 'a')}$. Нэмэхэд $a$-тай гишүүд хасагдаж, ${qd(2*p, 0, 2*r, 'a')}$ үлдэнэ.", f"$f(-a) = {qd(p, -q, r, 'a')}$ and $f(a) = {qd(p, q, r, 'a')}$. When they are added the terms with $a$ cancel and ${qd(2*p, 0, 2*r, 'a')}$ is left."),
             ("Эхлээд $f(-a)$-г тусад нь бичээрэй.", "First write $f(-a)$ on its own."), [f"Eq(expand({p}*a**2+({q})*a+({r}) + {p}*(-a)**2+({q})*(-a)+({r})), {2*p}*a**2+({2*r}))"])


@A.kind("reverse", 2, [(2, 3, -1), (3, -1, -2), (-1, 4, -1)])
def _(a, b, x):
    f = lambda t: a * t * t + b * t
    ext = f(1) + (f(2) - f(1)) * (x - 1)
    t = table(["$x$", f"${x}$", "$1$", "$2$"], [["$f(x)$", "?", n(f(1)), n(f(2))]])
    return P(f"$f(x) = ax^2 + bx$ функцийн утгыг хүснэгтээр өгчээ. Дутуу утгыг олоорой.{t}", f"The table gives values of the function $f(x) = ax^2 + bx$. Find the missing value.{t}",
             n(f(x)), [(n(f(-x)), "sign", (f"$f({x})$ ба $f({-x})$ тэнцүү биш, $bx$ гишүүн тэмдгээ сольдог.", f"$f({x})$ and $f({-x})$ are not equal, because the term $bx$ changes sign.")), (n(-f(-x)), "sign", (f"$f({x})$ нь $-f({-x})$ биш. $ax^2$ гишүүн тэмдгээ хадгална.", f"$f({x})$ is not $-f({-x})$. The term $ax^2$ keeps its sign.")), (n(ext), "arith", ("Функц шугаман биш тул тэнцүү алхмаар үргэлжлүүлж болохгүй.", "The function is not linear, so equal steps cannot be used."))],
             (f"$a + b = {f(1)}$, $4a + 2b = {f(2)}$. Эндээс $a = {a}$, $b = {b}$. $f({x}) = {a} \\cdot {x*x} {sg(b*x)} = {f(x)}$.", f"$a + b = {f(1)}$ and $4a + 2b = {f(2)}$, so $a = {a}$ and $b = {b}$. $f({x}) = {a} \\cdot {x*x} {sg(b*x)} = {f(x)}$."),
             ("Мэдэгдэж байгаа хоёр баганаас $a$, $b$-ийн хоёр тэгшитгэл бичээрэй.", "Write two equations for $a$ and $b$ from the two known columns."), [f"Eq({a}+({b}), {f(1)})", f"Eq(4*({a})+2*({b}), {f(2)})", f"Eq({a}*({x})**2+({b})*({x}), {f(x)})"])


@A.kind("figure", 2, [([(-5, 1), (-2, -2), (1, 5), (5, 1)], -2, 3), ([(-4, -1), (-1, 3), (3, -1), (5, 5)], 1, 5), ([(-5, -1), (-3, -3), (0, 4), (4, 0)], -3, 2)])
def _(p, r, s):
    assert hits([(x, y - x) for x, y in p], 0) == 2 and ip(p, r) == r and ip(p, s) == s
    return P("Зурагт $y = f(x)$ функцийн график өгөгдөв. $f(x) = x$ байх бүх $x$-ийг олоорой.", "The figure shows the graph of $y = f(x)$. Find every $x$ with $f(x) = x$.",
             xs(r, s), [(xs(r), "missing-one", ("Координатууд нь тэнцүү өөр нэг цэг бий.", "There is one more point with equal coordinates.")), (xs(s), "missing-one", ("Координатууд нь тэнцүү өөр нэг цэг бий.", "There is one more point with equal coordinates.")), (xs(-r, -s), "sign", ("Эдгээр $x$-д $f(x) = x$ биелэхгүй. Координатыг тэмдэгтэй нь уншаарай.", "For these $x$, $f(x) = x$ does not hold. Read the coordinates with their signs."))],
             (f"$f(x) = x$ гэдэг нь цэгийн хоёр координат тэнцүү гэсэн үг. Ийм цэгүүд нь ${pt(r, r)}$ ба ${pt(s, s)}$.", f"$f(x) = x$ means that the two coordinates of the point are equal. Such points are ${pt(r, r)}$ and ${pt(s, s)}$."),
             ("Графикийг $y = x$ шулуун хаана огтлохыг төсөөлөөрэй.", "Think where the line $y = x$ would cross the graph."), [f"Eq({S(ip(p, r))}, {r})", f"Eq({S(ip(p, s))}, {s})"], fig=gr(p))


@A.kind("direct", 2, [(-3, 100), (5, 50), (-8, 200)])
def _(q, m):
    r = 4 * m + 2 * q
    return P(f"$f(x) = {qd(1, q, 0)}$. $f({m+1}) - f({m-1})$ ялгаврыг олоорой.", f"$f(x) = {qd(1, q, 0)}$. Find the difference $f({m+1}) - f({m-1})$.",
             n(r), [(n(4 + 2 * q), "arith", (f"Энэ нь $f(2)$. Утгуудын ялгавар нь оролтуудын ялгавар дахь утга биш.", "That is $f(2)$. A difference of values is not the value at the difference of the inputs.")), (n(4 * m), "arith", ("Зөвхөн квадратуудын ялгаврыг авчээ. $x$-тэй гишүүн бас өөрчлөгдөнө.", "Only the squares were subtracted. The term with $x$ changes too.")), (n(4 * m - 2 * q), "sign")],
             (f"${m+1}^2 - {m-1}^2 = 2 \\cdot {2*m} = {4*m}$. ${q} \\cdot ({m+1} - {m-1}) = {2*q}$. Нийт ${4*m} {sg(2*q)} = {r}$.", f"${m+1}^2 - {m-1}^2 = 2 \\cdot {2*m} = {4*m}$. ${q} \\cdot ({m+1} - {m-1}) = {2*q}$. Altogether ${4*m} {sg(2*q)} = {r}$."),
             ("Квадратуудын ялгаврын томьёо ашиглавал том тоог квадрат зэрэгт дэвшүүлэх шаардлагагүй.", "With the difference of two squares there is no need to square large numbers."), [f"Eq({m+1}**2+({q})*{m+1} - {m-1}**2-({q})*{m-1}, {r})"])


@A.kind("modelling", 2, [(3, 39), (4, 88), (2, 44)])
def _(a, d):
    x = Q(d - a * a, 2 * a)
    assert x == int(x) > 0
    M = lambda v: (f"{n(v)} м", f"{n(v)} m")
    return P(f"$x$ метр талтай квадрат зүлгийн талбай $S(x) = x^2$. Зүлгийн тал бүрийг ${a}$ метрээр уртасгахад талбай нь ${d}$ м² нэмэгдсэн. Зүлгийн анхны тал хэдэн метр байсан бэ?", f"A square lawn with side $x$ metres has area $S(x) = x^2$. When every side was made ${a}$ metres longer, the area grew by ${d}$ m². How many metres was the side at first?",
             M(x), [(M(x + a), "halfway", ("Энэ нь шинэ талын урт.", "That is the new side.")), (M(Q(d, 2 * a)), "arith", (f"$S(x + {a})$-ийн хаалтыг нээхэд ${a}^2$ бас гарна.", f"Expanding $S(x + {a})$ also gives ${a}^2$.")), (M(Q(d, a)), "arith", (f"$S(x + {a}) - S(x)$ нь ${a}x$ биш.", f"$S(x + {a}) - S(x)$ is not ${a}x$."))],
             (f"$S(x + {a}) - S(x) = (x + {a})^2 - x^2 = {lin(2*a, a*a)}$. ${lin(2*a, a*a)} = {d}$, $x = {rat(x)}$.",) * 2,
             ("Нэмэгдсэн талбайг $S$ ашиглан ялгавар болгож бичээрэй.", "Write the extra area as a difference using $S$."), [f"Eq(({S(x)}+{a})**2 - ({S(x)})**2, {d})"])


@A.kind("reverse", 3, [(-6, 4), (-10, 2), (8, 6)])
def _(q, d):
    p = (-q - d) // 2
    assert 2 * p == -q - d
    return P(f"$f(x) = {qd(1, q, 0)}$ ба $f(p) = f(p + {d})$. $p$-г олоорой.", f"$f(x) = {qd(1, q, 0)}$ and $f(p) = f(p + {d})$. Find $p$.",
             f"$p = {p}$", [(f"$p = {-q//2}$", "halfway", ("Энэ нь тэгш хэмийн тэнхлэгийн $x$. Хоёр цэг түүний хоёр талд ижил зайд байна.", "That is the $x$ of the axis of symmetry. The two points lie on both sides of it at equal distances.")), (f"$p = {p+d}$", "halfway", (f"Энэ нь $p + {d}$. $p$-г олоорой.", f"That is $p + {d}$. Find $p$.")), (f"$p = {-p}$", "sign"), (f"$p = {-q-d}$", "arith")],
             (f"$x^2 {'-' if q < 0 else '+'} {abs(q)}x$ параболын тэгш хэмийн тэнхлэг $x = {-q//2}$. $p$ ба $p + {d}$ хоёрын дундаж нь ${-q//2}$ тул $p = {-q//2} - {d//2} = {p}$.", f"The axis of symmetry of the parabola $x^2 {'-' if q < 0 else '+'} {abs(q)}x$ is $x = {-q//2}$. The mean of $p$ and $p + {d}$ is ${-q//2}$, so $p = {-q//2} - {d//2} = {p}$."),
             ("Параболын тэгш хэмийн тэнхлэг ижил өндөртэй хоёр цэгийн яг дундуур өнгөрнө.", "The axis of symmetry of a parabola passes exactly halfway between two points of equal height."), [f"Eq({p}**2+({q})*({p}), ({p+d})**2+({q})*({p+d}))".replace(f"Eq({p}**2", f"Eq(({p})**2")])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тодорхойлогдох ба утгын муж", "Domain and range"),
         ("Хуваарь тэг байж болохгүй, квадрат язгуур доор сөрөг тоо байж болохгүй.", "No zero in a denominator and no negative number under a square root."),
         ("Томьёо, график, өгүүлбэрээс тодорхойлогдох ба утгын мужийг олох.", "Find the domain and the range from a formula, a graph or a story."),
         ("Тодорхойлогдох муж нь боломжтой $x$, утгын муж нь гарч болох $y$.", "The domain is the possible $x$, the range is the $y$ that can come out."))


@B.kind("recall", 1, [(6, 2, 3), (5, -1, 4), (4, 3, 7)])
def _(c, a, b):
    return P(f"$f(x) = \\frac{{{c}}}{{{ab(1, a, -b)}}}$ функцийн тодорхойлогдох мужид ордоггүй бүх $x$-ийг олоорой.", f"Find every $x$ that is not in the domain of $f(x) = \\frac{{{c}}}{{{ab(1, a, -b)}}}$.",
             xs(a - b, a + b), [(xs(a + b), "missing-one", ("Абсолют утга доторх илэрхийлэл сөрөг ч байж болно.", "The expression inside the absolute value can be negative too.")), (xs(a), "halfway", (f"$x = {a}$ үед хуваарь ${-b}$ болно, тэг биш.", f"At $x = {a}$ the denominator is ${-b}$, not zero.")), (xs(-a - b, b - a), "sign", ("Утгаа хуваарьт орлуулж шалгаарай.", "Test your values in the denominator."))],
             (f"$|{xh(a)}| = {b}$ үед хуваарь тэг. ${xh(a)} = {b}$ бол $x = {a+b}$, ${xh(a)} = {-b}$ бол $x = {a-b}$.", f"The denominator is zero when $|{xh(a)}| = {b}$. If ${xh(a)} = {b}$ then $x = {a+b}$, and if ${xh(a)} = {-b}$ then $x = {a-b}$."),
             ("Хуваарийг тэгтэй тэнцүүлээрэй.", "Set the denominator equal to zero."), [f"Eq(Abs({v}-({a}))-{b}, 0)" for v in (a - b, a + b)])


@B.kind("figure", 2, [((-5, -4), (-1, -1), (-1, 2), (4, 5), 1), ((-4, 5), (1, 1), (1, -2), (5, -4), 0), ((-5, -3), (0, 0), (0, 3), (4, 5), 0)])
def _(a, b, c, d, own):
    """own: the first piece keeps its end point b; otherwise the second piece keeps c."""
    lo, hi = sorted((b[1], c[1]))
    closed = b[1] if own else c[1]
    s = ("<" if closed == lo else "\\le", "<" if closed == hi else "\\le")
    m, M = min(a[1], d[1]), max(a[1], d[1])
    o = tuple("\\le" if t == "<" else "<" for t in s)
    lohi = I(lo, hi, "y", s)
    return P(f"Зурагт хоёр хэсгээс тогтох $f$ функцийн график өгөгдөв. ${m} \\le y \\le {M}$ завсрын ямар $y$ нь $f$ функцийн утга болохгүй вэ? Бүгдийг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graph of a function $f$ made of two pieces. For ${m} \\le y \\le {M}$, which values of $y$ does $f$ never take? Write all of them as a double inequality.",
             lohi, [(I(lo, hi, "y", o), "ends", ("Битүү цэгийн $y$ нь функцийн утга, онгорхой цэгийнх биш.", "The $y$ of a closed dot is a value of the function, the $y$ of an open dot is not.")), (I(lo, hi, "y", ("<", "<")), "ends", ("Онгорхой цэгийн $y$ функцийн утга биш тул хариунд орно.", "The $y$ of the open dot is not a value of the function, so it belongs in the answer.")), (I(lo, hi, "y"), "ends", ("Битүү цэгийн $y$ функцийн утга тул хариунд орохгүй.", "The $y$ of the closed dot is a value of the function, so it is not in the answer."))],
             (f"Нэг хэсэг ${closed}$ өндөр дэх битүү цэгт, нөгөө нь ${lo + hi - closed}$ өндөр дэх онгорхой цэгт дуусна. Хооронд нь график байхгүй: ${lohi[1:-1]}$.", f"One piece ends at a closed dot at height ${closed}$, the other at an open dot at height ${lo + hi - closed}$. There is no graph in between: ${lohi[1:-1]}$."),
             ("Графикт огт цэггүй өндрүүд $y$ тэнхлэг дээр хаанаас хаа хүртэл байна вэ?", "At which heights on the $y$-axis does the graph have no point at all?"), [f"Eq(Min({b[1]}, {c[1]}), {lo})", f"Eq(Max({b[1]}, {c[1]}), {hi})", f"{m} < {lo}", f"{hi} < {M}"],
             fig=gr([a, b], [c, d], points=[a, d, b if own else c], open=[c if own else b]))


@B.kind("direct", 2, [("\\frac{12}{x^2 + 3}", "x^2", 0, 12, 3), ("\\frac{20}{(x - 1)^2 + 4}", "(x - 1)^2", 1, 20, 4), ("\\frac{10}{|x| + 5}", "|x|", 0, 10, 5)])
def _(f, e, x0, c, d):
    m = c // d
    return P(f"$f(x) = {f}$ функцийн утгын мужийг $y$-ийн давхар тэнцэтгэл бишээр бичээрэй.", f"Write the range of $f(x) = {f}$ as a double inequality in $y$.",
             I(0, m, "y", ("<", "\\le")), [(I(0, m, "y"), "ends", ("Хүртвэр тэг биш тул бутархай тэг болохгүй.", "The numerator is not zero, so the fraction is never zero.")), (f"$y \\le {m}$", "extra", ("Хүртвэр, хуваарь хоёулаа эерэг тул сөрөг утга гарахгүй.", "Numerator and denominator are both positive, so no negative value comes out.")), (f"$y \\ge {m}$", "flip", ("Хуваарь ихсэхэд бутархай багасна.", "When the denominator grows the fraction gets smaller."))],
             (f"${e} \\ge 0$ тул хуваарь хамгийн багадаа ${d}$. Тэр үед $y = {m}$ хамгийн их. Хуваарь хязгааргүй өсөхөд $y$ тэг рүү ойртох боловч тэг болохгүй.", f"${e} \\ge 0$, so the denominator is at least ${d}$, and then $y = {m}$ is greatest. As the denominator grows without limit, $y$ comes close to zero but never reaches it."),
             ("Хуваарийн хамгийн бага утга хэд вэ?", "What is the least value of the denominator?"), [f"Eq(Rational({c}, {d}), {m})", f"Eq(({f.replace(chr(92) + 'frac{', '(').replace('}{', ')/(').replace('}', ')').replace('^', '**').replace('|x|', 'Abs(x)')}).subs(x, {x0}), {m})"])


@B.kind("reverse", 2, [(2, 6, 3), (3, -12, 2), (4, 20, 3)])
def _(a, b, c):
    x0 = b // a
    k = c * x0
    f = f"\\sqrt{{{lin(a, -b)}}} + \\sqrt{{k - {c}x}}"
    return P(f"$f(x) = {f}$ функцийн тодорхойлогдох мужид яг нэг тоо байгаа. $k$-г олоорой.", f"The domain of $f(x) = {f}$ has exactly one number in it. Find $k$.",
             f"$k = {k}$", [(f"$k = {x0}$", "halfway", ("Энэ нь мужид байгаа цорын ганц $x$.", "That is the only $x$ in the domain.")), (f"$k = {-k}$", "sign"), (f"$k = {b}$", "arith", ("Хоёр дахь язгуурын $x$-ийн коэффициент өөр байна.", "The coefficient of $x$ in the second root is different.")), (f"$k = {x0+c}$", "arith")],
             (f"${lin(a, -b)} \\ge 0$ тул $x \\ge {x0}$. $k - {c}x \\ge 0$ тул $x \\le \\frac{{k}}{{{c}}}$. Нэг л тоо үлдэхийн тулд $\\frac{{k}}{{{c}}} = {x0}$, $k = {k}$.", f"${lin(a, -b)} \\ge 0$ gives $x \\ge {x0}$, and $k - {c}x \\ge 0$ gives $x \\le \\frac{{k}}{{{c}}}$. Only one number is left when $\\frac{{k}}{{{c}}} = {x0}$, so $k = {k}$."),
             ("Нэг язгуур $x$-ийг доороос, нөгөө нь дээрээс хязгаарлана.", "One root limits $x$ from below, the other from above."), [f"Eq({a}*({x0})-({b}), 0)", f"Eq({k}-{c}*({x0}), 0)"])


@B.kind("modelling", 3, [(40, 22), (50, 30), (36, 24)])
def _(L, w):
    lo, hi = Q(L - w, 2), Q(L, 2)
    assert 0 < lo < hi
    fig = [geo_fig({"A": (0, 0), "B": (8, 0), "C": (1.2, 0), "D": (6.8, 0), "E": (6.8, -3), "F": (1.2, -3), "G": (0, .5), "H": (8, .5)},
                   [seg("A", "B"), seg("B", "H"), seg("G", "H", f"{w} {'мm'[k]}"), seg("G", "A"), seg("F", "C", "x"), seg("F", "E"), seg("D", "E", "x")]) for k in (0, 1)]
    return P(f"Зурагт ${w}$ м урт ханын дэргэд тэгш өнцөгт хашаа барьж байгааг үзүүлэв. Гурван талд нь нийт ${L}$ м торыг бүгдийг нь хэрэглэх бөгөөд дөрөв дэх тал нь хана. Ханад перпендикуляр тал $x$ м бол хашааны талбай $S(x) = x({L} - 2x)$ м². $S$ функцийн тодорхойлогдох мужийг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows a rectangular yard built against a wall ${w}$ m long. All ${L}$ m of the wire fence go on three sides, and the wall is the fourth side. If the sides perpendicular to the wall are $x$ m, the area is $S(x) = x({L} - 2x)$ m². Write the domain of $S$ as a double inequality.",
             I(lo, hi, s=("\\le", "<")), [(I(0, hi, s=("<", "<")), "missing-one", ("Хашааны ханын дагуух тал ханаас урт байж болохгүй.", "The side along the wall cannot be longer than the wall.")), (I(lo, hi, s=("<", "<")), "ends", (f"$x = {lo}$ үед хашааны ханын дагуух тал ханатай яг тэнцүү урттай. Энэ боломжтой.", f"At $x = {lo}$ the yard is exactly as long as the wall. That is possible.")), (I(L - w, L, s=("\\le", "<")), "arith", ("$x$ урттай хоёр тал байгаа.", "There are two sides of length $x$."))],
             (f"Ханын дагуух тал ${L} - 2x$ м. $0 < {L} - 2x \\le {w}$ байх ёстой. Эндээс $x < {hi}$, $x \\ge {lo}$.", f"The side along the wall is ${L} - 2x$ m, and $0 < {L} - 2x \\le {w}$ must hold. So $x < {hi}$ and $x \\ge {lo}$."),
             ("Ханын дагуух талын урт ямар хязгаарт байх вэ?", "Between what limits must the side along the wall be?"), [f"Eq({L}-2*{S(lo)}, {w})", f"Eq({L}-2*{S(hi)}, 0)"], fig=tuple(fig))


@B.kind("multi-step", 3, [(-3, 5, 2, 1), (-4, 8, 3, -1), (-2, 6, -2, 4)])
def _(lo, hi, a, b):
    r = sorted((Q(lo - b, a), Q(hi - b, a)))
    e = lin(a, b)
    fw = sorted((a * lo + b, a * hi + b))
    return P(f"$f(x)$ функцийн тодорхойлогдох муж нь ${lo} \\le x \\le {hi}$. $g(x) = f({e})$ функцийн тодорхойлогдох мужийг давхар тэнцэтгэл бишээр бичээрэй.", f"The domain of $f(x)$ is ${lo} \\le x \\le {hi}$. Write the domain of $g(x) = f({e})$ as a double inequality.",
             I(*r), [(I(*fw), "inside-sign", (f"Захын тоонуудыг ${e}$-д орлуулжээ. Харин ${e}$ өөрөө эдгээр хязгаарт байх ёстой.", f"The end numbers were put into ${e}$. It is ${e}$ itself that must lie between them.")), (I(lo, hi), "no-shift", (f"$f$-д $x$ биш, ${e}$ орж байна.", f"What goes into $f$ is ${e}$, not $x$.")), (I(lo - b, hi - b), "arith", ("Коэффициентод хуваахаа мартжээ.", "The division by the coefficient was forgotten."))],
             (f"${lo} \\le {e} \\le {hi}$, ${lo - b} \\le {co(a, 'x')} \\le {hi - b}$, {I(*r)}.",) * 2,
             (f"$f$-д орох тоо ${lo}$ ба ${hi}$ хоёрын хооронд байх ёстой.", f"The number that goes into $f$ must lie between ${lo}$ and ${hi}$."), [f"Eq(Min({S(Q(lo - b, a))}, {S(Q(hi - b, a))}), {S(r[0])})", f"Eq({a}*{S(r[0])}+({b}), {lo if a > 0 else hi})", f"Eq({a}*{S(r[1])}+({b}), {hi if a > 0 else lo})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: эхний алхам", "Drill: the first step"),
         ("Зөвхөн асуусан алхмыг хийнэ.", "Do only the step that is asked."),
         ("Шилжилтийн чиглэл, үржүүлэгч, нөхцөлийг зөв унших.", "Read the direction of a shift, a factor and a condition correctly."),
         ("Доторх илэрхийллийг $x - h$ хэлбэрт оруулаад $h$-ийн тэмдгийг харна.", "Put the inside in the form $x - h$ and look at the sign of $h$."))


@C.kind("stripped-drill", 1, [(4, 1), (-5, 2), (3, -2)])
def _(d, v):
    r = v - d
    X = lambda t: f"$x = {t}$"
    return P(f"$f({lin(1, d)})$-д ямар $x$ орлуулбал $f({v})$ гарах вэ?", f"What $x$ must be put into $f({lin(1, d)})$ to get $f({v})$?",
             X(r), [(X(v + d), "inside-sign"), (X(v), "no-shift", (f"$x = {v}$ үед $f({v+d})$ гарна.", f"At $x = {v}$ we get $f({v+d})$.")), (X(-d), "halfway", ("Энэ $x$-д $f(0)$ гарна.", "This $x$ gives $f(0)$."))],
             (f"${lin(1, d)} = {v}$, $x = {r}$.",) * 2, (f"Хаалт доторх илэрхийлэл ${v}$ болох ёстой.", f"The expression in the bracket must equal ${v}$."), [f"Eq({r}+({d}), {v})"])


@C.kind("stripped-drill", 1, [("4 - 3f(x + 1)", -3, -1, 4), ("-5 + \\frac{f(x - 2)}{2}", Q(1, 2), 2, -5), ("-(f(x + 6) - 2)", -1, -6, 2)])
def _(e, a, h, k):
    A3 = lambda p, q, r: f"$a = {rat(p)},\\ h = {q},\\ k = {r}$"
    return P(f"$y = {e}$ томьёог $y = a \\cdot f(x - h) + k$ хэлбэрт оруулав. $a$, $h$, $k$-г бичээрэй.", f"$y = {e}$ is written in the form $y = a \\cdot f(x - h) + k$. Write $a$, $h$ and $k$.",
             A3(a, h, k), [(A3(a, -h, k), "inside-sign"), (A3(-a, h, k), "a-sign"), (A3(a, k, h), "in-out")],
             (f"$y = {af(a, h, k)}$ тул $a = {rat(a)}$, $h = {h}$, $k = {k}$.", f"$y = {af(a, h, k)}$, so $a = {rat(a)}$, $h = {h}$ and $k = {k}$."),
             ("$f$-ийн өмнөх үржүүлэгчийг тэмдэгтэй нь олоорой.", "Find the factor in front of $f$ together with its sign."), [f"Eq(expand({S(a)}*F+({k}) - ({['4-3*F', '-5+F/2', '-(F-2)'][[4, -5, 2].index(k)]})), 0)"])


@C.kind("stripped-drill", 1, [(3, 12), (2, -10), (-4, 8)])
def _(a, b):
    h = -b // a
    c = abs(a)
    y = lambda t: f"$y = {t}$"
    return P(f"$y = |{lin(a, b)}|$ функцийг $y = a|x - h|$ хэлбэрээр бичээрэй. $a > 0$ байна.", f"Write the function $y = |{lin(a, b)}|$ in the form $y = a|x - h|$ with $a > 0$.",
             y(ab(c, h)), [(y(ab(c, -b)), "arith", ("Хоёр дахь гишүүнээс бас үржүүлэгчийг гаргах ёстой.", "The factor must be taken out of the second term as well.")), (y(ab(c, -h)), "inside-sign", (f"$x = {h}$ үед абсолют утга тэг болох ёстой.", f"The absolute value must be zero at $x = {h}$.")), (y(ab(1, h)), "forgot-a")],
             (f"${lin(a, b)} = {a}({xh(h)})$ ба $|{a}| = {c}$ тул $y = {ab(c, h)}$.", f"${lin(a, b)} = {a}({xh(h)})$ and $|{a}| = {c}$, so $y = {ab(c, h)}$."),
             ("$x$-ийн коэффициентыг хаалтны өмнө гаргаарай.", "Take the coefficient of $x$ out as a common factor."), [f"Eq(expand({a}*(x-({h}))), {a}*x+({b}))"])


ISO = [("5 - 2|x + 1| = -3", "x + 1", 4, [(-4, "a-sign", ("$-2$-т хуваахад баруун талын тэмдэг бас солигдоно.", "Dividing by $-2$ changes the sign on the right as well.")), (-1, "arith", ("$5$-ыг нөгөө тал руу шилжүүлэхдээ нэмжээ. Хасах ёстой.", "The $5$ was added to the other side. It has to be subtracted.")), (8, "arith", ("Үржүүлэгчид хуваахаа мартжээ.", "The division by the factor was forgotten."))], "(5-(-3))/2"),
       ("\\frac{|x - 3|}{4} + 2 = 7", "x - 3", 20, [(26, "arith", ("$4$-өөр үржүүлэхээс өмнө $2$-ыг хасна.", "Subtract the $2$ before multiplying by $4$.")), (5, "forgot-a", ("$4$-т хуваасныг буцаагаагүй байна.", "The division by $4$ has not been undone.")), (36, "sign", ("$2$-ыг нэмжээ. Хасах ёстой.", "The $2$ was added. It has to be subtracted."))], "(7-2)*4"),
       ("3(|x + 5| - 4) = 6", "x + 5", 6, [(2, "halfway", ("$4$-ийг нөгөө тал руу шилжүүлээгүй байна.", "The $4$ has not been moved yet.")), (Q(10, 3), "arith", ("Хаалтны гаднах $3$ нь $4$-ийг бас үржүүлнэ.", "The $3$ outside the bracket multiplies the $4$ too.")), (-2, "sign", ("$4$-ийг хасжээ. Нэмэх ёстой.", "The $4$ was subtracted. It has to be added."))], "6/3+4")]


@C.kind("stripped-drill", 2, [0, 1, 2])
def _(i):
    e, x, v, w, c = ISO[i]
    A1 = lambda t: f"$|{x}| = {rat(t)}$"
    return P(f"${e}$ тэгшитгэлд абсолют утгыг тусгаарлаж, $|{x}| = c$ хэлбэрээр бичээрэй. $x$-ийг олох шаардлагагүй.", f"In ${e}$ get the absolute value alone and write the equation in the form $|{x}| = c$. Do not find $x$.",
             A1(v), [(A1(t[0]), *t[1:]) for t in w],
             [("$-2|x + 1| = -3 - 5 = -8$, $|x + 1| = 4$.",) * 2, ("$\\frac{|x - 3|}{4} = 7 - 2 = 5$, $|x - 3| = 20$.",) * 2, ("$|x + 5| - 4 = 6 \\div 3 = 2$, $|x + 5| = 6$.",) * 2][i],
             ("Абсолют утга дээр хийсэн үйлдлүүдийг сүүлийнхээс нь эхлэн буцаана.", "Undo what was done to the absolute value, starting from the last step."), [f"Eq({c}, {v})"])


@C.kind("figure", 2, [(-3, 2, 1, 0, [(-6, 1), (3,), (0,), (4,), (-2,), (6, 0)]), (-1, 4, 0, 1, [(-5, 4), (0,), (3,), (-2,), (1,), (6, 3)]), (-4, 1, 0, 0, [(-6, -3), (-1,), (2,), (5,), (-3,), (5, 1)])])
def _(a, b, l, r, q):
    s, o = ("\\le" if l else "<", "\\le" if r else "<"), ("<" if l else "\\le", "<" if r else "\\le")
    p, m, t = [q[0], (a, q[1][0])], [(a, q[2][0]), (b, q[3][0])], [(b, q[4][0]), q[5]]
    cl = [m[0] if l else p[1], m[1] if r else t[0]]
    op = [p[1] if l else m[0], t[0] if r else m[1]]
    return P("Зурагт гурван хэсгээс тогтох $f$ функцийн график өгөгдөв. Дундах хэсгийн томьёог ямар $x$-д хэрэглэх вэ? Давхар тэнцэтгэл бишээр бичээрэй.", "The figure shows the graph of a function $f$ made of three pieces. For which $x$ is the formula of the middle piece used? Write a double inequality.",
             I(a, b, s=s), [(I(a, b, s=o), "ends", ("Битүү ба онгорхой цэгийг сольж уншжээ.", "The closed and the open dots were read the wrong way round.")), (I(*sorted((m[0][1], m[1][1])), s=s), "swap", ("Эдгээр нь захын цэгүүдийн $y$. Нөхцөлийг $x$-ээр бичнэ.", "Those are the $y$ of the end points. The condition is about $x$.")), (I(a, b, s=(s[0], o[1])), "ends")],
             (f"Дундах хэсгийн хоёр захын цэг хоёулаа онгорхой: ${I(a, b, s=s)[1:-1]}$.", f"Both ends of the middle piece are open: ${I(a, b, s=s)[1:-1]}$.") if not l and not r else
             (f"Дундах хэсгийн зүүн захын цэг {'битүү' if l else 'онгорхой'}, баруун захын цэг {'битүү' if r else 'онгорхой'}: ${I(a, b, s=s)[1:-1]}$.", f"The left end of the middle piece is {'closed' if l else 'open'} and its right end is {'closed' if r else 'open'}: ${I(a, b, s=s)[1:-1]}$."),
             ("Битүү цэг хэсэгтээ хамаарна, онгорхой цэг хамаарахгүй.", "A closed dot belongs to its piece, an open dot does not."), [f"Eq({len(set(cl) & set(m))}, {int(l) + int(r)})", f"{a} < {b}"],
             fig=gr(p, m, t, points=cl, open=op))


@C.kind("stripped-drill", 2, [(-1, 4, 1, 3), (-5, 2, 1, -2), (-3, 6, -2, -1)])
def _(r, s, a, h):
    return P(f"$f(x) = 0$ тэгшитгэл яг хоёр шийдтэй: $x = {r}$, $x = {s}$. ${af(a, h, 0)} = 0$ тэгшитгэлийн бүх шийдийг бичээрэй.", f"The equation $f(x) = 0$ has exactly two solutions, $x = {r}$ and $x = {s}$. Write all solutions of ${af(a, h, 0)} = 0$.",
             xs(r + h, s + h), [(xs(r - h, s - h), "inside-sign"), (xs(r, s), "no-shift"), (xs(r + h), "missing-one"), (xs(-r - h, -s - h), "sign")],
             (f"${xh(h)} = {r}$ эсвэл ${xh(h)} = {s}$. Эндээс $x = {r+h}$, $x = {s+h}$." + (" Гадна талын үржүүлэгч тэг дээр нөлөөлөхгүй." if a != 1 else ""), f"${xh(h)} = {r}$ or ${xh(h)} = {s}$, so $x = {r+h}$ and $x = {s+h}$." + (" The factor outside has no effect on a zero." if a != 1 else "")),
             ("Хаалт доторх илэрхийлэл ямар хоёр тоотой тэнцэх ёстой вэ?", "Which two numbers must the bracket equal?"), [f"Eq({r+h}-({h}), {r})", f"Eq({s+h}-({h}), {s})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Графикийн хувиргалт", "Transforming graphs"),
         ("Доторх тоо графикийг хэвтээгээр, гаднах тоо босоогоор өөрчилнө.", "A number inside changes the graph sideways, a number outside changes it up and down."),
         ("$y = a \\cdot f(x - h) + k$ хувиргалтыг хоёр чиглэлд хэрэглэх.", "Use the transformation $y = a \\cdot f(x - h) + k$ in both directions."),
         ("Дараалал: $h$ шилжилт, $a$ сунгалт ба тэгш хэм, эцэст нь $k$ шилжилт.", "The order: shift by $h$, stretch or reflect by $a$, and shift by $k$ last."))


@D.kind("reverse", 1, [(4, 10), (3, 12), (5, 12)])
def _(r, y):
    a = Q(y, r)
    A1 = lambda v: f"$a = {rat(v)}$"
    return P(f"$y = \\sqrt{{x}}$ графикийг босоо чиглэлд $a$ дахин сунгахад гарсан $y = a\\sqrt{{x}}$ график ${pt(r*r, y)}$ цэгийг дайрна. $a$-г олоорой.", f"The graph of $y = \\sqrt{{x}}$ is stretched vertically by the factor $a$. The new graph $y = a\\sqrt{{x}}$ passes through ${pt(r*r, y)}$. Find $a$.",
             A1(a), [(A1(Q(y, r * r)), "arith", ("$x$-ээс квадрат язгуур аваагүй байна.", "The square root of $x$ was not taken.")), (A1(1 / a), "inverted-a"), (A1(y - r), "arith", ("Сунгалт бол нэмэх биш, үржүүлэх үйлдэл.", "A stretch multiplies, it does not add.")), (A1(y * r), "arith", ("Үржүүлэх биш, хуваах ёстой.", "Divide, do not multiply."))],
             (f"$\\sqrt{{{r*r}}} = {r}$ тул ${y} = {r}a$, $a = {rat(a)}$.", f"$\\sqrt{{{r*r}}} = {r}$, so ${y} = {r}a$ and $a = {rat(a)}$."),
             (f"$x = {r*r}$ үед $\\sqrt{{x}}$ хэд вэ?", f"What is $\\sqrt{{x}}$ at $x = {r*r}$?"), [f"Eq({S(a)}*sqrt({r*r}), {y})"])


@D.kind("recall", 2, [(-6, 11), (4, 9), (-10, 28)])
def _(b, c):
    q = b * b // 4
    r = c - q
    h = -b // 2
    return P(f"$y = {qd(1, b, c)}$ графикийг доош хэдэн нэгж шилжүүлбэл $x$ тэнхлэгтэй яг нэг ерөнхий цэгтэй болох вэ?", f"How many units down must the graph of $y = {qd(1, b, c)}$ be moved to have exactly one point in common with the $x$-axis?",
             n(r), [(n(c), "halfway", ("Ингэж шилжүүлбэл график координатын эхийг дайрах ч $x$ тэнхлэгийг өөр нэг цэгт бас огтолно.", "Then the graph passes through the origin, but it crosses the $x$-axis at one more point.")), (n(q), "halfway", ("Энэ нь бүтэн квадрат ялгахад нэмж хасах тоо. Оройн өндрийг олоорой.", "That is the number added and subtracted to complete the square. Find the height of the vertex.")), (n(c + q), "sign")],
             (f"${qd(1, b, c)} = ({xh(h)})^2 {sg(r)}$. Орой нь ${pt(h, r)}$ тул доош ${r}$ нэгж шилжүүлнэ.", f"${qd(1, b, c)} = ({xh(h)})^2 {sg(r)}$. The vertex is ${pt(h, r)}$, so the graph moves down ${r}$ units."),
             ("Параболын орой $x$ тэнхлэг дээр очих ёстой.", "The vertex of the parabola must land on the $x$-axis."), [f"Eq(expand((x-({h}))**2+({r})), x**2+({b})*x+({c}))"])


@D.kind("figure", 2, [(-2, -4, 5), (3, -2, -4), (-3, -5, 4)])
def _(a, h, k):
    y = lambda p, q, r: f"$y = {rt(p, q, r)}$"
    v = k + 2 * a
    return P("Зурагт $y = \\sqrt{x}$ графикийг хувиргаж гаргасан муруй өгөгдөв. Тэгшитгэлийг нь $y = a\\sqrt{x - h} + k$ хэлбэрээр бичээрэй.", "The curve in the figure was made by transforming the graph of $y = \\sqrt{x}$. Write its equation in the form $y = a\\sqrt{x - h} + k$.",
             y(a, h, k), [(y(a, -h, k), "inside-sign"), (y(-a, h, k), "a-sign", ("Муруй эхлэлээсээ дээш явж байна уу, доош явж байна уу?", "Does the curve go up or down from its starting point?")), (y(a / abs(a), h, k), "forgot-a", ("Эхлэлээс $4$ нэгж баруун тийш явахад $y$ хэдээр өөрчлөгдөхийг шалгаарай.", "Check how much $y$ changes $4$ units to the right of the start."))],
             (f"Эхлэл нь ${pt(h, k)}$ тул $h = {h}$, $k = {k}$. $4$ нэгж баруун тийш ${pt(h+4, v)}$ цэг: ${v} = a\\sqrt{{4}} {sg(k)}$, $a = {a}$.", f"It starts at ${pt(h, k)}$, so $h = {h}$ and $k = {k}$. The point $4$ units to the right is ${pt(h+4, v)}$: ${v} = a\\sqrt{{4}} {sg(k)}$, $a = {a}$."),
             ("Эхлэлийн цэгээс $h$, $k$-г, тэмдэглэсэн нөгөө цэгээс $a$-г олоорой.", "The starting point gives $h$ and $k$, the other marked point gives $a$."), [f"Eq({a}*sqrt({h+4}-({h}))+({k}), {v})"],
             fig=plane(paths=curve(lambda t: a * max(t - h, 0) ** .5 + k if t >= h - 1e-9 else None, (h, 6), (-6, 6)), points=[(h, k), (h + 4, v)]))


@D.kind("figure", 2, [([(-5, 3), (-2, -1), (2, 3), (5, -3)], -2), ([(-4, 4), (-1, -2), (3, 2), (5, -2)], 4), ([(-5, -4), (-3, 2), (1, -2), (4, 4)], -1)])
def _(p, h):
    v = ip(p, -h)
    K = lambda t: f"$k = {rat(t)}$"
    return P(f"Зурагт $y = f(x)$ функцийн график өгөгдөв. $y = f({xh(h)}) + k$ график координатын эхийг дайрна. $k$-г олоорой.", f"The figure shows the graph of $y = f(x)$. The graph of $y = f({xh(h)}) + k$ passes through the origin. Find $k$.",
             K(-v), [(K(v), "outside-sign", (f"$f({-h}) = {v}$. Нийлбэр тэг болох ёстой.", f"$f({-h}) = {v}$. The sum must be zero.")), (K(-ip(p, h)), "inside-sign", (f"$x = 0$ үед хаалт доторх илэрхийлэл ${-h}$ болно, ${h}$ биш.", f"At $x = 0$ the bracket is ${-h}$, not ${h}$.")), (K(-ip(p, 0)), "no-shift", ("$f(0)$-ийг авчээ. Хэвтээ шилжилтийг тооцоорой.", "That uses $f(0)$. Take the sideways shift into account."))],
             (f"$x = 0$ үед $y = f({-h}) + k = 0$. Графикаас $f({-h}) = {v}$ тул $k = {-v}$.", f"At $x = 0$, $y = f({-h}) + k = 0$. From the graph $f({-h}) = {v}$, so $k = {-v}$."),
             ("Координатын эхийг дайрна гэдэг нь $x = 0$ үед $y = 0$ гэсэн үг.", "Passing through the origin means $y = 0$ at $x = 0$."), [f"Eq({S(ip(p, -h))}+({S(-v)}), 0)"], fig=gr(p))


@D.kind("modelling", 2, [([40, 60, 80, 50], -1, Q(3, 2), 11), ([30, 50, 90, 70], 1, 2, 12), ([20, 40, 60, 30], -2, 3, 11)])
def _(p, d, a, t):
    f = lambda u: p[u - 10] if 10 <= u <= 13 else None
    src = t - d
    r = a * f(src)
    N = lambda v: (f"${rat(v)}$ хүн", f"${rat(v)}$ people")
    other = f(t + d)
    w3 = (N(a * other), "inside-sign", ("Цагийг эсрэг тийш шилжүүлжээ.", "The time was shifted the wrong way.")) if other else (N(a * f(12)), "arith", ("Цагийг зөвхөн $1$-ээр шилжүүлжээ.", "The time was shifted by $1$ hour only."))
    tb = lambda k: table([("Цаг $t$", "Time $t$")[k], "$10$", "$11$", "$12$", "$13$"], [[("Хүн $p(t)$", "People $p(t)$")[k], *map(n, p)]])
    ad = (f"{'эрт' if d < 0 else 'хожуу'}", f"{'earlier' if d < 0 else 'later'}")
    q = f"{rat(a) if Q(a).q == 1 else float(a)}"
    return P(f"Хүснэгтэд өчигдөр $t$ цагт музейд байсан хүний тоо $p(t)$-г өгөв. Өнөөдөр бүх зүйл өчигдрийнхөөс ${abs(d)}$ цагаар {ad[0]} болж, хүний тоо харгалзах үеийнхээс ${q}$ дахин их байв. Өнөөдөр ${t}$ цагт хэдэн хүн байсан бэ?{tb(0)}", f"The table gives $p(t)$, the number of people in a museum at $t$ o'clock yesterday. Today everything happened ${abs(d)}$ {'hour' if abs(d) == 1 else 'hours'} {ad[1]} than yesterday, with ${q}$ times as many people at each matching moment. How many people were there at ${t}$ o'clock today?{tb(1)}",
             N(r), [w3, (N(a * f(t)), "no-shift", ("Өчигдрийн яг тэр цагийн тоог авчээ. Өнөөдөр цаг нь шилжсэн.", "That uses the same time yesterday. Today the times have shifted.")), (N(f(src)), "forgot-a")],
             (f"Өнөөдөр ${t}$ цаг нь өчигдрийн ${src}$ цагт харгалзана: ${q} \\cdot p({src}) = {q} \\cdot {f(src)} = {rat(r)}$ хүн.", f"Today at ${t}$ matches yesterday at ${src}$: ${q} \\cdot p({src}) = {q} \\cdot {f(src)} = {rat(r)}$ people."),
             (f"Өнөөдөр ${t}$ цагт болсон зүйл өчигдөр хэдэн цагт болсон бэ?", f"At what time yesterday was the moment that matches ${t}$ o'clock today?"), [f"Eq({S(a)}*{f(src)}, {S(r)})", f"Eq({src}+({d}), {t})"])


@D.kind("figure", 3, [([(-5, 0), (-3, 2), (-1, 1)], 2, 5), ([(0, 1), (2, -2), (5, 0)], -2, -5), ([(-5, -4), (-2, 4), (0, 2)], Q(1, 2), 5)])
def _(p, a, h):
    q = [(x + h, a * y) for x, y in p]
    g = lambda t: f"$g(x) = {t}$"
    return P("Зурагт $f$ ба $g$ функцийн график өгөгдөв. $g(x) = a \\cdot f(x - h)$. $a$ ба $h$-ийг олж, $g(x)$-ийг $f$-ээр илэрхийлж бичээрэй.", "The figure shows the graphs of $f$ and $g$, where $g(x) = a \\cdot f(x - h)$. Find $a$ and $h$ and write $g(x)$ in terms of $f$.",
             g(af(a, h, 0)), [(g(af(a, -h, 0)), "inside-sign"), (g(af(1 / Q(a), h, 0)), "inverted-a", ("$f$-ийн өндрөөс $g$-ийн өндөр гарахаар үржүүлнэ.", "Multiply so that a height of $f$ gives a height of $g$.")), (g(af(1, h, 0)), "forgot-a", ("Өндрүүд нь бас өөрчлөгдсөн байна.", "The heights have changed too.")), (g(af(a, 0, h)), "in-out")],
             (f"$f$-ийн ${pt(*p[1])}$ орой $g$-ийн ${pt(*q[1])}$ оройд очсон. $h = {q[1][0]} - {par(p[1][0])} = {h}$, $a = \\frac{{{rat(q[1][1])}}}{{{p[1][1]}}} = {rat(a)}$.", f"The corner ${pt(*p[1])}$ of $f$ goes to the corner ${pt(*q[1])}$ of $g$. $h = {q[1][0]} - {par(p[1][0])} = {h}$ and $a = \\frac{{{rat(q[1][1])}}}{{{p[1][1]}}} = {rat(a)}$."),
             ("Хоёр графикийн харгалзах оройг олоод координатуудыг нь харьцуулаарай.", "Find matching corners of the two graphs and compare their coordinates."), [f"Eq({S(a)}*({p[i][1]}), {S(q[i][1])})" for i in range(3)] + [f"Eq({p[1][0]}+({h}), {q[1][0]})"],
             fig=gr(p, q, points=[(*p[1], "f"), (*q[1], "g")]))


@D.kind("figure", 3, [(-3, 1, -1, 2, ">"), (1, 5, 1, -3, "<"), (-4, 2, Q(-1, 2), -1, "\\ge")])
def _(r, s, a, h, sig):
    t = ("\\le", "\\le") if sig == "\\ge" else ("<", "<")
    return P(f"Зурагт $y = f(x)$ параболыг өгөв. $f({xh(h)}) {sig} 0$ тэнцэтгэл бишийн шийдийг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the parabola $y = f(x)$. Write the solution of $f({xh(h)}) {sig} 0$ as a double inequality.",
             I(r + h, s + h, s=t), [(I(r - h, s - h, s=t), "inside-sign"), (I(r, s, s=t), "no-shift", ("Энэ нь $f(x)$-ийн хувьд үнэн. Шилжилтийг тооцоорой.", "That is right for $f(x)$. Take the shift into account.")), (I(min(r + h, s), max(r + h, s), s=t), "arith", ("Хоёр захыг хоёуланг нь шилжүүлнэ.", "Both ends have to be shifted."))],
             (f"Графикаас $f(x) {sig} 0$ нь {I(r, s, s=t)} үед биелнэ. Иймд ${rat(r)} {t[0]} {xh(h)} {t[1]} {rat(s)}$, {I(r + h, s + h, s=t)}.", f"From the graph, $f(x) {sig} 0$ holds for {I(r, s, s=t)}. So ${rat(r)} {t[0]} {xh(h)} {t[1]} {rat(s)}$, which gives {I(r + h, s + h, s=t)}."),
             (f"Эхлээд $f(x) {sig} 0$ байх $x$-ийг графикаас уншаарай.", f"First read from the graph the $x$ with $f(x) {sig} 0$."), [f"Eq({S(a)}*({r}-({r}))*({r}-({s})), 0)", f"{S(a)}*({Q(r+s, 2)}-({r}))*({Q(r+s, 2)}-({s})) {'<' if sig == '<' else '>'} 0", f"Eq({r+h}-({h}), {r})", f"Eq({s+h}-({h}), {s})"],
             fig=plane(paths=curve(lambda t: float(a) * (t - r) * (t - s), (-6, 6), (-6, 6)), points=[(r, 0), (s, 0)]))


@D.kind("reverse", 3, [(-2, 4, 3, 1), (1, 5, -2, 1), (0, 6, Q(1, 2), 2)])
def _(lo, hi, a, k):
    glo, ghi = sorted((a * lo + k, a * hi + k))
    A2 = lambda p, q: f"$a = {rat(p)},\\ k = {rat(q)}$"
    s = ">" if a > 0 else "<"
    b = -Q(a)
    other = (A2(b, glo - min(b * lo, b * hi)), "a-sign", (f"$a {s} 0$ гэсэн нөхцөлийг зөрчжээ.", f"This breaks the condition $a {s} 0$."))
    return P(f"$f$ функцийн утгын муж нь {I(lo, hi, 'y')}. $g(x) = a \\cdot f(x) + k$ функцийн утгын муж нь {I(glo, ghi, 'y')} ба $a {s} 0$. $a$ ба $k$-г олоорой.", f"The range of $f$ is {I(lo, hi, 'y')}. The range of $g(x) = a \\cdot f(x) + k$ is {I(glo, ghi, 'y')}, and $a {s} 0$. Find $a$ and $k$.",
             A2(a, k), [other, (A2(1 / Q(a), k), "inverted-a"), (A2(a, -k), "outside-sign"), (A2(a, glo), "arith")],
             ((f"Мужийн урт ${rat(hi-lo)}$ байснаа ${rat(ghi-glo)}$ болсон ба $a {s} 0$ тул $a = {rat(a)}$. ") + ("$f$-ийн хамгийн бага утга $g$-ийн хамгийн бага утгад очно" if a > 0 else "$a$ сөрөг тул $f$-ийн хамгийн их утга $g$-ийн хамгийн бага утгад очно") + f": ${rat(a)} \\cdot {lo if a > 0 else hi} + k = {rat(glo)}$, $k = {k}$.".replace("\\cdot -2", "\\cdot (-2)"),
              f"The length of the range changed from ${rat(hi-lo)}$ to ${rat(ghi-glo)}$ and $a {s} 0$, so $a = {rat(a)}$. " + ("The least value of $f$ goes to the least value of $g$" if a > 0 else "Since $a$ is negative, the greatest value of $f$ goes to the least value of $g$") + f": ${rat(a)} \\cdot {lo if a > 0 else hi} + k = {rat(glo)}$, $k = {k}$.".replace("\\cdot -2", "\\cdot (-2)")),
             ("Хоёр мужийн уртыг харьцуулаарай. Шилжилт уртыг өөрчлөхгүй.", "Compare the lengths of the two ranges. A shift does not change the length."), [f"Eq(Min({S(a)}*({lo})+{k}, {S(a)}*({hi})+{k}), {S(glo)})", f"Eq(Max({S(a)}*({lo})+{k}, {S(a)}*({hi})+{k}), {S(ghi)})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Абсолют утга", "Absolute value"),
         ("Абсолют утгыг тусгаарласны дараа хоёр тохиолдлыг авч үзнэ.", "Get the absolute value alone, then take the two cases."),
         ("Абсолют утгатай график, тэгшитгэл, тэнцэтгэл бишийг зай гэж ойлгож бодох.", "Work with graphs, equations and inequalities with absolute values by thinking of distance."),
         ("$|x - a|$ бол $x$-ээс $a$ хүртэлх зай.", "$|x - a|$ is the distance from $x$ to $a$."))


@E.kind("compare", 1, [(1, 5, "<"), (-4, 2, ">"), (3, -7, "\\le")])
def _(a, b, s):
    m = Q(a + b, 2)
    near_a = s != ">"
    left = (a < b) == near_a
    r = ("<" if left else ">") if "e" not in s else ("\\le" if left else "\\ge")
    fl = {"<": ">", ">": "<", "\\le": "\\ge", "\\ge": "\\le"}[r]
    X = lambda q, v: f"$x {q} {rat(v)}$"
    test = m + (-1 if left else 1)
    cmp_ = {"<": "<", ">": ">", "\\le": "<="}[s]
    return P(f"$|{xh(a)}| {s} |{xh(b)}|$ тэнцэтгэл бишийг бодоорой.", f"Solve $|{xh(a)}| {s} |{xh(b)}|$.",
             X(r, m), [(X(fl, m), "flip"), (X(r, Q(a - b, 2)), "sign", ("Дундаж цэгийг олохдоо нэг тэмдгийг алджээ.", "A sign was lost in finding the midpoint.")), (X(r, b), "arith", ("Хил нь хоёр цэгийн яг дунд байна.", "The boundary is exactly halfway between the two points.")), (X(r, a), "arith")],
             (f"$x$ нь ${a}$ ба ${b}$ хоёроос {W(a if near_a else b, 'dat')} {'ойр' if '\\le' not in s else 'ойр эсвэл хоёроос ижил зайд'} байна. Дунд нь $x = {rat(m)}$ тул ${X(r, m)[1:-1]}$.", f"Of ${a}$ and ${b}$, $x$ is nearer to ${a if near_a else b}${'' if '\\le' not in s else ', or equally far from both'}. The middle is $x = {rat(m)}$, so ${X(r, m)[1:-1]}$."),
             ("Хоёр тал тус бүр ямар хоёр цэг хоорондын зайг илэрхийлж байна вэ?", "Which distance does each side stand for?"), [f"Eq(Abs({S(m)}-({a})), Abs({S(m)}-({b})))", f"Abs({S(test)}-({a})) {cmp_} Abs({S(test)}-({b}))"])


@E.kind("modelling", 1, [(2, 8), (15, 25), (-25, -15)])
def _(lo, hi):
    c, r = (lo + hi) // 2, (hi - lo) // 2
    A1 = lambda p, q, s="\\le": f"$|{xh(p, 't')}| {s} {q}$"
    return P(f"Нэг төрлийн эмийг ${lo}$ хэмээс ${hi}$ хэм хүртэлх температурт хадгална. Хоёр зах нь орно. Зөвшөөрөгдөх температур $t$-г нэг абсолют утгатай, $|t - c| \\le r$ хэлбэрийн тэнцэтгэл бишээр бичээрэй.", f"A certain medicine is kept at ${lo}$ to ${hi}$ degrees Celsius, both ends included. Write the allowed temperatures $t$ with one absolute value, as an inequality of the form $|t - c| \\le r$.",
             A1(c, r), [(A1(c, hi - lo), "arith", ("Мужийн бүтэн уртыг авчээ. Төвөөс зах хүртэлх зай түүний тал нь.", "The whole length was used. The distance from the centre to an end is half of it.")), (A1(-c, r), "sign", ("Төвийн тэмдгийг шалгаарай. Төв дээр абсолют утга тэг болно.", "Check the sign of the centre. The absolute value is zero there.")), (A1(c, r, "\\ge"), "flip", ("Энэ нь мужаас гадуурх температур.", "Those are the temperatures outside the range."))],
             (f"Төв нь $\\frac{{{lo} {sg(hi)}}}{{2}} = {c}$, төвөөс зах хүртэл ${hi} - {par(c)} = {r}$. Иймд ${A1(c, r)[1:-1]}$.", f"The centre is $\\frac{{{lo} {sg(hi)}}}{{2}} = {c}$ and the distance to an end is ${hi} - {par(c)} = {r}$. So ${A1(c, r)[1:-1]}$."),
             ("Мужийн яг дундах температур хэд вэ?", "Which temperature is exactly in the middle?"), [f"Eq(Abs({lo}-({c})), {r})", f"Eq(Abs({hi}-({c})), {r})"])


@E.kind("figure", 2, [(2, 3, -1, [0, 1, 4, 6]), (-2, -1, 4, [-4, -3, 0, 2]), (1, 1, -3, [-5, -3, 3, 5])])
def _(a, h, k, xx):
    y = lambda t: a * abs(t - h) + k
    p = [(t, y(t)) for t in xx]
    V = lambda u, v: f"${pt(u, v)}$"
    low = min(p[1][1], p[2][1]) if a > 0 else max(p[1][1], p[2][1])
    return P("Зурагт $y = a|x - h| + k$ функцийн графикийн хоёр хэсгийг өгөв. Орой орчмын хэсэг нь арилсан. Оройн координатыг олоорой.", "The figure shows two parts of the graph of $y = a|x - h| + k$. The part near the vertex has been rubbed out. Find the coordinates of the vertex.",
             V(h, k), [(V(Q(p[1][0] + p[2][0], 2), Q(p[1][1] + p[2][1], 2)), "arith", ("Арилсан хэсгийн хоёр захын цэгийн дундаж цэгийг авчээ. Цацрагууд хаана уулзахыг олоорой.", "That is the midpoint between the two inner ends. Find where the arms meet.")), (V(-h, k), "sign"), (V(k, h), "swap"), (V(h, low), "arith", ("$x$ нь зөв. $y$-ийг цацрагийг үргэлжлүүлж олоорой.", "The $x$ is right. Extend an arm to find $y$."))],
             (f"Зүүн цацраг $y = {lin(-a, a*h+k)}$, баруун цацраг $y = {lin(a, -a*h+k)}$. ${lin(-a, a*h+k)} = {lin(a, -a*h+k)}$ тул $x = {h}$, $y = {k}$.", f"The left arm is $y = {lin(-a, a*h+k)}$ and the right arm is $y = {lin(a, -a*h+k)}$. ${lin(-a, a*h+k)} = {lin(a, -a*h+k)}$ gives $x = {h}$, $y = {k}$."),
             ("Хоёр цацрагийг үргэлжлүүлбэл хаана уулзах вэ? Налалтуудыг нь ашиглаарай.", "Where do the two arms meet when extended? Use their slopes."), [f"Eq({a}*Abs({u}-({h}))+({k}), {v})" for u, v in p],
             fig=gr(p[:2], p[2:], points=p))


@E.kind("recall", 2, [(-5, 6), (10, 24), (-13, 30)])
def _(b, c):
    import math
    ro = lambda e: [(-b + t * math.isqrt(b * b - 4 * e)) // 2 for t in (-1, 1)]
    p, q = ro(-c), ro(c)
    f = qd(1, b, 0)
    return P(f"$|{f}| = {c}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of $|{f}| = {c}$.",
             xs(*p, *q), [(xs(*p), "missing-one", (f"${f} = {-c}$ тохиолдлыг орхижээ.", f"The case ${f} = {-c}$ was left out.")), (xs(*q), "missing-one", (f"${f} = {c}$ тохиолдлыг орхижээ.", f"The case ${f} = {c}$ was left out.")), (xs(*[-t for t in p + q]), "sign", ("Үржигдэхүүн бүр ямар $x$-д тэг болохыг шалгаарай.", "Check which $x$ makes each factor zero."))],
             (f"${f} = {c}$: {xs(*p)}. ${f} = {-c}$: {xs(*q)}.",) * 2,
             ("Доторх илэрхийлэл хоёр өөр утгатай байж болно. Тус бүрд квадрат тэгшитгэл бичээрэй.", "The inside can have two different values. Write a quadratic equation for each."), [f"Eq(Abs(({t})**2+({b})*({t})), {c})" for t in p + q])


@E.kind("multi-step", 3, [(3, 1, 4), (-2, 1, 3), (1, 2, -1)])
def _(h, p, q):
    good = [t for t in (p, q) if t >= 0]
    sol = [h + s * t for t in good for s in (1, -1)]
    B_, C_ = -(p + q), p * q
    e = f"({xh(h)})^2 {'-' if B_ < 0 else '+'} {co(abs(B_), f'|{xh(h)}|')} {sg(C_)} = 0"
    m = f"m^2 {'-' if B_ < 0 else '+'} {co(abs(B_), 'm')} {sg(C_)} = 0"
    bad = (xs(*[h + s * t for t in (p, q) for s in (1, -1)]), "extra", ("Абсолют утга сөрөг тоотой тэнцэхгүй.", "An absolute value cannot equal a negative number."))
    w = [(xs(h + p, h + q), "missing-one" if q > 0 else "extra", ("Абсолют утгын утга бүрээс хоёр $x$ гарна.", "Each value of the absolute value gives two values of $x$.") if q > 0 else (f"$|{xh(h)}|$ сөрөг байж болохгүй, харин эерэг утгаас хоёр $x$ гарна.", f"$|{xh(h)}|$ cannot be negative, and its positive value gives two values of $x$.")), (xs(p, q, x="x"), "halfway", (f"Эдгээр нь $|{xh(h)}|$-ийн хувьд олсон тоо. $x$-ийг олох үлдсэн.", f"Those numbers were found for $|{xh(h)}|$. It is still left to find $x$.")), (xs(*[-t for t in sol]), "sign"), bad]
    if q < 0:
        w = [bad, *w]
    return P(f"${e}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of ${e}$.",
             xs(*sol), w,
             (f"$m = |{xh(h)}|$ гэвэл ${m}$, $m = {p}$ эсвэл $m = {q}$. " + (f"$m \\ge 0$ тул зөвхөн $m = {p}$. " if q < 0 else "") + f"Иймд {xs(*sol)}.", f"Let $m = |{xh(h)}|$. Then ${m}$, so $m = {p}$ or $m = {q}$. " + (f"Since $m \\ge 0$, only $m = {p}$ is left. " if q < 0 else "") + f"So {xs(*sol)}."),
             (f"$({xh(h)})^2 = |{xh(h)}|^2$ гэдгийг ашиглаарай.", f"Use the fact that $({xh(h)})^2 = |{xh(h)}|^2$."), [f"Eq(({t}-({h}))**2+({B_})*Abs({t}-({h}))+({C_}), 0)" for t in sol])


@E.kind("multi-step", 3, [(2, 3, 1), (-1, 5, 2), (4, 4, 3)])
def _(c, R, r):
    d = R - r
    J = lambda t: I(c - t, c + t, "a")
    return P(f"$|x - a| \\le {r}$ тэнцэтгэл бишийн шийд бүр $|{xh(c)}| \\le {R}$ тэнцэтгэл бишийг бас хангана. $a$-гийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"Every solution of $|x - a| \\le {r}$ also satisfies $|{xh(c)}| \\le {R}$. Write all values of $a$ as a double inequality.",
             J(d), [(J(R), "arith", (f"Зөвхөн $a$ биш, түүнээс ${r}$ зайтай захын цэгүүд нь бас багтах ёстой.", f"Not only $a$ but also the end points at distance ${r}$ from it must fit.")), (J(R + r), "sign", ("Энэ нь хоёр шийдийн муж ядаж нэг ерөнхий цэгтэй байх нөхцөл.", "That is the condition for the two solution sets to have at least one common point.")), (J(r), "arith")],
             (f"Эхнийх нь $a - {r} \\le x \\le a + {r}$, хоёр дахь нь ${c-R} \\le x \\le {c+R}$. $a - {r} \\ge {c-R}$ ба $a + {r} \\le {c+R}$ байх ёстой: {J(d)}.", f"The first is $a - {r} \\le x \\le a + {r}$ and the second is ${c-R} \\le x \\le {c+R}$. We need $a - {r} \\ge {c-R}$ and $a + {r} \\le {c+R}$: {J(d)}."),
             ("Нэг хэрчим нөгөөгийн дотор бүхлээрээ багтах ёстой.", "One segment must lie completely inside the other."), [f"Eq({c-d}-{r}, {c-R})", f"Eq({c+d}+{r}, {c+R})"])


@E.kind("modelling", 3, [(1, 4, 9), (2, 3, 8), (0, 6, 10)])
def _(a, b, c):
    f = lambda t: sum(abs(Q(t) - v) for v in (a, b, c))
    M = lambda v: (f"{n(v)} км", f"{n(v)} km")
    s = f"S(x) = |{xh(a)}| + |{xh(b)}| + |{xh(c)}|"
    return P(f"Зурагт шулуун замын дагуух $A$, $B$, $C$ гурван айлын байршлыг километрээр тэмдэглэв. Замын $x$ км дээр худаг гаргана. Худгаас гурван айл хүртэлх зайн нийлбэр ${s}$. Энэ нийлбэр хамгийн багадаа хэд байх вэ?", f"The figure marks three homes $A$, $B$ and $C$ along a straight road, in kilometres. A well will be dug at kilometre $x$. The distances from the well to the three homes add up to ${s}$. What is the least possible value of this sum?",
             M(c - a), [(M(f(Q(a + b + c, 3))), "arith", ("Энэ нь худгийг байршлуудын арифметик дундаж дээр гаргах үеийн нийлбэр. Үүнээс бага болгож болно.", "That is the sum when the well is at the mean of the positions. It can be smaller.")), (M(f(a)), "arith", ("Энэ нь худаг $A$ айлын дэргэд байх үеийн нийлбэр.", "That is the sum with the well at $A$.")), (M(f(c)), "arith", ("Энэ нь худаг $C$ айлын дэргэд байх үеийн нийлбэр.", "That is the sum with the well at $C$."))],
             (f"$A$ ба $C$ хүртэлх зайн нийлбэр ${c-a}$-аас багагүй ба худаг хоёрын хооронд байхад яг ${c-a}$ болно. $x = {b}$ үед $B$ хүртэлх зай $0$. Хамгийн бага нийлбэр ${c-a}$ км.".replace(f"${c-a}$-аас", W(c - a, "abl")), f"The distances to $A$ and $C$ add up to at least ${c-a}$, and to exactly ${c-a}$ when the well is between them. At $x = {b}$ the distance to $B$ is $0$. The least sum is ${c-a}$ km."),
             ("Эхлээд зөвхөн $A$ ба $C$ хүртэлх зайн нийлбэрийг бодоод үзээрэй.", "First think only of the distances to $A$ and $C$."), [f"Eq(Abs({b}-{a})+Abs({b}-{b})+Abs({b}-{c}), {c-a})", *[f"Abs({t}-{a})+Abs({t}-{b})+Abs({t}-{c}) >= {c-a}" for t in range(-1, 12)]],
             fig=nline(0, 10, 1, [("A", a), ("B", b), ("C", c)]))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Хэсэгчилсэн функц", "Piecewise functions"),
          ("Эхлээд нөхцөлийг, дараа нь зөвхөн тэр хэсгийн томьёог хэрэглэнэ.", "First check the condition, then use only the formula of that piece."),
          ("Хэсэгчилсэн функцийг зохиох, бодох, бодит байдалд хэрэглэх.", "Build piecewise functions, solve with them and use them in real situations."),
          ("Олсон $x$ бүрийг өөрийнх нь хэсгийн нөхцөлөөр шалгана.", "Check every $x$ you find against the condition of its own piece."))


@F_.kind("recall", 1, [("x^2 - 1", "7 - x", 2, 3, (-2, 4), 2), ("x + 8", "x^2 - 2x", 0, 3, (-5, 3), -1), ("x^2 + 2x", "2x - 9", 1, 15, (-5, 12), 3)])
def _(l, r, c, k, ok, bad):
    f = cs((l, f"x < {c}"), (r, f"x \\ge {c}"))
    sy = lambda e: e.replace("^", "**").replace("2x", "2*x")
    i = 0 if "^" in l else 1
    cond = [f"x < {c}", f"x \\ge {c}"][i]
    q, li = (l, r) if i == 0 else (r, l)
    return P(f"$f(x) = {f}$. $f(x) = {k}$ байх бүх $x$-ийг олоорой.", f"$f(x) = {f}$. Find every $x$ with $f(x) = {k}$.",
             xs(*ok), [(xs(*ok, bad), "extra", (f"$x = {bad}$ нь ${cond}$ нөхцөлийг хангахгүй.", f"$x = {bad}$ does not satisfy ${cond}$.")), (xs(ok[0]), "missing-one", ("Хоёр дахь хэсгийг бас шалгаарай.", "Check the second piece as well.")), (xs(ok[1]), "missing-one", ("Эхний хэсгийг бас шалгаарай.", "Check the first piece as well."))],
             (f"${q} = {k}$: {xs(ok[i], bad)}. $x = {bad}$ нь ${cond}$ нөхцөлийг хангахгүй. ${li} = {k}$: $x = {ok[1-i]}$, нөхцөлийг хангана.", f"${q} = {k}$: {xs(ok[i], bad)}. $x = {bad}$ does not satisfy ${cond}$. ${li} = {k}$: $x = {ok[1-i]}$, which satisfies its condition."),
             ("Хэсэг бүрийг тус тусад нь бодоод шийдээ нөхцөлөөр шалгаарай.", "Solve each piece separately and test the solutions against the conditions."),
             [f"Eq(({sy(l)}).subs(x, {ok[0]}), {k})", f"{ok[0]} < {c}", f"Eq(({sy(r)}).subs(x, {ok[1]}), {k})", f"{ok[1]} >= {c}", f"Eq(({sy(q)}).subs(x, {bad}), {k})", f"{bad} {'>=' if i == 0 else '<'} {c}"])


@F_.kind("reverse", 2, [(1, 3, 3, 4, 1), (-2, 2, 9, -1, 7), (-1, 4, -7, -6, -2)])
def _(c, d, p, q, r):
    a, b = Q(c * c + q - p, c), Q(d * d + q - r, d)
    f = cs((f"ax {sg(p)}", f"x < {c}"), (qd(1, 0, q), f"{c} \\le x \\le {d}"), (f"bx {sg(r)}", f"x > {d}"))
    A2 = lambda u, v: f"$a = {rat(u)},\\ b = {rat(v)}$"
    return P(f"$f(x) = {f}$ функцийн график тасралтгүй, гурван хэсэг нь хил дээрээ нийлдэг. $a$ ба $b$-г олоорой.", f"The graph of $f(x) = {f}$ has no breaks: the three pieces meet at the boundaries. Find $a$ and $b$.",
             A2(a, b), [(A2(b, a), "swap"), (A2(-a, -b), "sign"), (A2(a, d * d + q - r), "arith", (f"$b$-г ${d}$-аар үржүүлснийг буцаагаагүй байна.".replace(f"${d}$-аар", W(d, "ins")), f"The multiplication of $b$ by ${d}$ has not been undone.")), (A2(c * c + q, d * d + q), "halfway", ("Эдгээр нь дундах хэсгийн захын утгууд.", "Those are the end values of the middle piece."))],
             (f"$x = {c}$: ${co(c, 'a')} {sg(p)} = {c*c+q}$, $a = {rat(a)}$. $x = {d}$: ${co(d, 'b')} {sg(r)} = {d*d+q}$, $b = {rat(b)}$.",) * 2,
             ("Дундах хэсгийн хоёр захын утгыг эхлээд олоорой.", "First find the values of the middle piece at its two ends."), [f"Eq({S(a)}*({c})+({p}), ({c})**2+({q}))", f"Eq({S(b)}*({d})+({r}), ({d})**2+({q}))"])


@F_.kind("compare", 2, [(2000, 1500, 20), (1500, 1200, 10), (3000, 2500, 30)])
def _(p, q, m):
    lim = Q(q * m, p)
    r = int(lim) + 1
    assert r < m
    f = cs((f"{p}n", f"n < {m}"), (f"{q}n", f"n \\ge {m}"))
    N = lambda v: (f"${v}$ дэвтэр", f"${v}$ notebook{'' if v == 1 else 's'}")
    same = lim == int(lim)
    return P(f"Дэлгүүрт $n$ дэвтрийн үнэ $C(n) = {f}$ төгрөг. ${m}$ дэвтэр авах нь $n$ дэвтэр авахаас хямд байх, $n < {m}$ нөхцөлийг хангах хамгийн бага $n$-ийг олоорой.", f"In a shop $n$ notebooks cost $C(n) = {f}$ tugriks. Find the least $n$ with $n < {m}$ for which buying ${m}$ notebooks is cheaper than buying $n$.",
             N(r), [(N(r - 1), "ends", (f"${r-1}$ дэвтэр ${m}$ дэвтэртэй ижил үнэтэй." if same else f"${r-1}$ дэвтэр ${m}$ дэвтрээс хямд.", f"${r-1}$ notebooks cost the same as ${m}$." if same else f"${r-1}$ notebooks are cheaper than ${m}$.")), (N(m - 1), "arith", ("Энэ тоо нөхцөлийг хангах ч хамгийн бага нь биш." if r < m - 1 else "Тооцоог шалгаарай.", "That number works, but it is not the least." if r < m - 1 else "Check the arithmetic.")), (N(r + 1), "arith", ("Нэгээр илүү байна.", "That is one too many.") if r + 1 < m else (f"$n < {m}$ нөхцөлийг хангахгүй байна.", f"This breaks the condition $n < {m}$.")), (N(1), "arith", ("Нэг дэвтэр хамаагүй хямд. $C(1)$-ийг бодоод үзээрэй.", "One notebook is much cheaper. Work out $C(1)$."))],
             (f"$C({m}) = {big(q*m)}$. ${p}n > {big(q*m)}$, $n > {rat(lim)}$. Хамгийн бага бүхэл тоо ${r}$.", f"$C({m}) = {big(q*m)}$. ${p}n > {big(q*m)}$ gives $n > {rat(lim)}$. The least whole number is ${r}$."),
             (f"Эхлээд $C({m})$-ийг олоорой.", f"First find $C({m})$."), [f"{p}*{r} > {q}*{m}", f"{p}*{r-1} <= {q}*{m}"])


@F_.kind("reverse", 2, [(3, 1, 10), (1, 7, 12), (3, -2, 16)])
def _(a, b, k):
    od = Q(k - b, a)
    ok = od == int(od) and int(od) % 2 == 1
    ans = [int(od), 2 * k] if ok else [2 * k]
    f = cs(("\\frac{n}{2}", "n = 2, 4, 6, \\ldots"), (lin(a, b, "n"), "n = 1, 3, 5, \\ldots"))
    X = lambda *v: xs(*v, x="n")
    if ok:
        w = [(X(2 * k), "missing-one", ("Сондгой $n$-ийг бас шалгаарай.", "Check odd $n$ as well.")), (X(od), "missing-one", ("Тэгш $n$-ийг бас шалгаарай.", "Check even $n$ as well.")), (X(k // 2), "wrong-piece", (f"Энэ нь $f({k})$. ${k}$ бол гаралт.", f"That is $f({k})$. Here ${k}$ is the output."))]
    else:
        w = [(X(int(od), 2 * k), "extra", (f"$n = {od}$ тэгш тоо. Хоёр дахь томьёог зөвхөн сондгой $n$-д хэрэглэнэ.", f"$n = {od}$ is even. The second formula is only for odd $n$.")), (X(od), "wrong-piece", (f"${od}$ тэгш тоо тул $f({od}) = {od/2}$.", f"${od}$ is even, so $f({od}) = {od/2}$.")), (X(k // 2), "wrong-piece", (f"Энэ нь $f({k})$. ${k}$ бол гаралт.", f"That is $f({k})$. Here ${k}$ is the output."))]
    return P(f"Натурал тоон дээр $f(n) = {f}$ гэж өгөв. $f(n) = {k}$ байх бүх $n$-ийг олоорой.", f"For natural numbers, $f(n) = {f}$. Find every $n$ with $f(n) = {k}$.",
             X(*ans), w,
             (f"$n$ тэгш бол $\\frac{{n}}{{2}} = {k}$, $n = {2*k}$. $n$ сондгой бол ${lin(a, b, 'n')} = {k}$, $n = {od}$" + (", сондгой тул болно." if ok else ". Энэ тэгш тоо тул болохгүй."), f"If $n$ is even, $\\frac{{n}}{{2}} = {k}$ and $n = {2*k}$. If $n$ is odd, ${lin(a, b, 'n')} = {k}$ and $n = {od}$" + (", which is odd, so it fits." if ok else ". This is even, so it does not fit.")),
             ("Тэгш ба сондгой $n$-ийг тусад нь авч үзээрэй.", "Treat even and odd $n$ separately."), [f"Eq(Rational({2*k}, 2), {k})", f"Eq({a}*{od}+({b}), {k})", f"Eq(Mod({od}, 2), {1 if ok else 0})"])


@F_.kind("multi-step", 3, [(1, -1, -2, 4), (2, -3, 1, 2), (3, 1, -1, 6)])
def _(a, p, b, q):
    m, c = a - b, -a * p + b * q
    e = f"{ab(a, p)} {'-' if b < 0 else '+'} {ab(abs(b), q)}"
    L = lambda u, v: f"${lin(u, v)}$"
    return P(f"{I(p, q)} үед ${e}$ илэрхийллийг абсолют утгын тэмдэггүй бичиж хялбарчлаарай.", f"For {I(p, q)}, write ${e}$ without absolute value bars and simplify.",
             L(m, c), [(L(a + b, -a * p - b * q), "sign", (f"Энэ завсарт ${xh(q)}$ эерэг биш тул тэмдгийг нь эсрэгээр авна.", f"In this interval ${xh(q)}$ is not positive, so its sign is changed.")), (L(-m, -c), "sign", ("Абсолют утга тус бүрийн тэмдгийг эсрэгээр авчээ.", "Each absolute value was opened with the wrong sign.")), (L(m, -a * p - b * q), "arith", ("Хаалт нээхэд тогтмол гишүүний тэмдэг алдагджээ.", "The sign of a constant was lost when opening a bracket."))],
             (f"$|{xh(p)}| = {xh(p)}$, $|{xh(q)}| = {q} - x$. ${co(a, f'({xh(p)})') if a != 1 else xh(p)} {'-' if b < 0 else '+'} {co(abs(b), f'({q} - x)')} = {lin(m, c)}$.",) * 2,
             (f"${xh(p)}$ ба ${xh(q)}$ энэ завсарт ямар тэмдэгтэй вэ?", f"What signs do ${xh(p)}$ and ${xh(q)}$ have in this interval?"), [f"Eq({a}*Abs({t}-({p}))+({b})*Abs({t}-({q})), {m}*({t})+({c}))" for t in (p, q, S(Q(p + q, 2)))])


@F_.kind("figure", 3, [(3, 2, 8, 4), (4, 5, 9, 3), (5, 1, 8, 4)])
def _(w, h, W_, H):
    c = w * h - H * w
    s = lambda u, v: f"$S(t) = {lin(u, v, 't')}$"
    t0 = w + 2
    out = [(0, 0), (0, h), (w, h), (w, H), (W_, H), (W_, 0), (0, 0)]
    return P(f"Зурагт хоёр тэгш өнцөгтөөс тогтох дүрс өгөгдөв. $x = t$ босоо шулуунаас зүүн талд байгаа хэсгийн талбайг $S(t)$ гэе. Зурагт $t = {t0}$ үеийн хэсгийг будав. ${w} \\le t \\le {W_}$ үед $S(t)$-г хялбарчилсан томьёогоор бичээрэй.", f"The figure shows a shape made of two rectangles. Let $S(t)$ be the area of the part to the left of the vertical line $x = t$. The figure shades this part for $t = {t0}$. Write a simplified formula for $S(t)$ when ${w} \\le t \\le {W_}$.",
             s(H, c), [(s(H, 0), "wrong-piece", ("Хоёр дахь тэгш өнцөгт $x = 0$-ээс эхлээгүй.", "The second rectangle does not start at $x = 0$.")), (s(H, w * h), "arith", (f"Хоёр дахь тэгш өнцөгтийн өргөн $t$ биш, $t - {w}$.", f"The width of the second part is $t - {w}$, not $t$.")), (s(H, -H * w), "missing-one", ("Эхний тэгш өнцөгтийн талбайг нэмээгүй байна.", "The area of the first rectangle was not added.")), (s(h, 0), "wrong-piece")],
             (f"Эхний тэгш өнцөгт бүтнээрээ орно: ${w} \\cdot {h} = {w*h}$. Хоёр дахийн өргөн $t - {w}$, өндөр ${H}$. $S(t) = {w*h} + {H}(t - {w}) = {lin(H, c, 't')}$.", f"The first rectangle is completely included: ${w} \\cdot {h} = {w*h}$. The second part has width $t - {w}$ and height ${H}$. $S(t) = {w*h} + {H}(t - {w}) = {lin(H, c, 't')}$."),
             (f"$t = {w}$ үед талбай хэд вэ? Цааш нэг нэгж явахад хэдээр нэмэгдэх вэ?", f"What is the area at $t = {w}$? How much is added for each further unit?"), [f"Eq({H}*{w}+({c}), {w*h})", f"Eq({H}*{W_}+({c}), {w*h}+{H}*{W_-w})"],
             fig=gr(out, x=(0, 10), y=(0, 6), regions=[[(0, 0), (0, h), (w, h), (w, H), (t0, H), (t0, 0)]], verticals=[dict(x=t0, dashed=True)]))


@F_.kind("modelling", 3, [(18000, 12, 2500, 2000), (20000, 15, 3000, 2000), (24000, 10, 4000, 3000)])
def _(F0, L, p, b):
    x1, x2 = Q(F0, b), Q(p * L - F0, p - b)
    assert x1 == int(x1) < L < x2 == int(x2)
    N = lambda *v: xs(*v)
    return P(f"А багцад сарын ${big(F0)}$ төгрөгөөр ${L}$ гигабайт дата орох ба түүнээс хэтэрсэн гигабайт бүр ${p}$ төгрөг. Б багцад гигабайт бүр ${b}$ төгрөг, суурь төлбөргүй. Сард $x$ гигабайт хэрэглэсэн гэвэл хоёр багцын төлбөр тэнцүү байх бүх $x$-ийг олоорой.", f"Plan A costs ${big(F0)}$ tugriks a month with ${L}$ gigabytes of data included, and every gigabyte above that costs ${p}$ tugriks. Plan B costs ${b}$ tugriks for every gigabyte, with no fixed charge. Suppose $x$ gigabytes are used in a month. Find every $x$ for which the two plans cost the same.",
             N(x1, x2), [(N(x1), "missing-one", (f"$x > {L}$ байх хэсгийг бас шалгаарай.", f"Check $x > {L}$ as well.")), (N(x2), "missing-one", (f"$x \\le {L}$ байх хэсгийг бас шалгаарай.", f"Check $x \\le {L}$ as well.")), (N(x1, L), "arith", (f"$x = {L}$ үед А багц ${big(F0)}$, Б багц ${big(b*L)}$ төгрөг. Тэнцүү биш.", f"At $x = {L}$ plan A costs ${big(F0)}$ and plan B ${big(b*L)}$ tugriks. They are not equal."))],
             (f"$x \\le {L}$: ${b}x = {big(F0)}$, $x = {x1}$. $x > {L}$: ${big(F0)} + {p}(x - {L}) = {b}x$, ${p-b}x = {big(p*L-F0)}$, $x = {x2}$.",) * 2,
             ("А багцын төлбөрийг хоёр хэсэгтэй функцээр бичээрэй.", "Write the cost of plan A as a function with two pieces."), [f"Eq({b}*{x1}, {F0})", f"{x1} < {L}", f"Eq({F0}+{p}*({x2}-{L}), {b}*{x2})", f"{x2} > {L}"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олж засах", "Find and fix the mistake"),
         ("Дүгнэлт бүрийг тоо орлуулж эсвэл зураг төсөөлж шалгана.", "Test every claim with a number or a picture."),
         ("Функцийн тухай буруу дүгнэлт, буруу дарааллыг илрүүлж засах.", "Spot and repair false claims and wrong orders in work with functions."),
         ("Нэг эсрэг жишээ дүгнэлтийг няцаахад хангалттай.", "One counterexample is enough to disprove a claim."))


@G.kind("find-the-mistake", 1, [(6, 3, ("Болд", "Bold")), (-8, 2, ("Номин", "Nomin")), (20, 5, ("Ганаа", "Ganaa"))])
def _(c, d, nm):
    a = Q(c, 2 * d)
    A1 = lambda v: f"$a = {rat(v)}$"
    return P(f"$f(x) = {qd(1, 0, c)}$. {nm[0]} $f(a + {d}) = f(a) + f({d})$ үргэлж үнэн гэжээ. Энэ нь буруу, $a$-гийн зөвхөн нэг утганд биелнэ. Тэр $a$-г олоорой.", f"$f(x) = {qd(1, 0, c)}$. {nm[1]} said that $f(a + {d}) = f(a) + f({d})$ is always true. That is wrong: it holds for only one value of $a$. Find that $a$.",
             A1(a), [(A1(0), "arith", (f"$a = 0$ үед зүүн тал $f({d})$, баруун тал $f(0) + f({d})$. $f(0)$ тэг биш.", f"At $a = 0$ the left side is $f({d})$ and the right side is $f(0) + f({d})$. But $f(0)$ is not zero.")), (A1(-a), "sign"), (A1(Q(c, d)), "arith", (f"$(a + {d})^2$-ийн дундах гишүүн ${2*d}a$.", f"The middle term of $(a + {d})^2$ is ${2*d}a$."))],
             (f"$a^2 + {2*d}a + {d*d} {sg(c)} = a^2 {sg(c)} + {d*d} {sg(c)}$, ${2*d}a = {c}$, $a = {rat(a)}$.",) * 2,
             ("Хоёр талын хаалтыг тус тусад нь нээж бичээрэй.", "Expand both sides separately."), [f"Eq(({S(a)}+{d})**2+({c}), {S(a)}**2+({c})+{d}**2+({c}))"])


@G.kind("compare", 2, [(-1, 5), (3, 4), (2, -6)])
def _(a, k):
    d = abs(a * k - k)
    st = (("$x$ тэнхлэгийн хувьд тэгш хэмээр хувиргаж", "reflected it in the $x$-axis") if a == -1 else (f"босоо чиглэлд ${a}$ дахин сунгаж", f"stretched it vertically by the factor ${a}$"))
    st2 = (("$x$ тэнхлэгийн хувьд тэгш хэмээр хувиргав", "reflected it in the $x$-axis") if a == -1 else (f"босоо чиглэлд ${a}$ дахин сунгав", f"stretched it vertically by the factor ${a}$"))
    return P(f"$y = f(x)$ графикийг Анар эхлээд {st[0]}, дараа нь {up(k)[0]} шилжүүлэв. Саруул эхлээд {up(k)[0]} шилжүүлж, дараа нь {st2[0]}. Тэдний гаргасан хоёр график босоо чиглэлд бие биеэсээ хэдэн нэгжийн зайд байх вэ?", f"Anar took the graph of $y = f(x)$, first {st[1]} and then moved it {up(k)[1]}. Saruul first moved it {up(k)[1]} and then {st2[1]}. How many units apart, measured vertically, are their two graphs?",
             n(d), [(n(0), "k-scaled", ("Дараалал солигдоход үр дүн өөрчлөгдөнө. Хоёр томьёог бичээд үзээрэй.", "The order matters. Write both formulas.")), (n(abs(k)), "arith", ("Энэ нь зөвхөн нэг шилжилтийн хэмжээ.", "That is the size of one shift only.")) if d != abs(k) else (n(abs(a * k)), "halfway", ("Энэ нь Саруулын томьёоны тогтмол тооны хэмжээ. Хоёр томьёоны ялгаврыг авна.", "That is the size of the constant in Saruul's formula. Take the difference of the two formulas.")), (n(abs(a * k)), "halfway", ("Энэ нь Саруулын томьёоны тогтмол тооны хэмжээ. Хоёр томьёоны ялгаврыг авна.", "That is the size of the constant in Saruul's formula. Take the difference of the two formulas.")), (n(abs(a * k + k)), "sign", ("Хоёр тогтмолыг нэмжээ. Ялгаврыг нь авна.", "The two constants were added. Take their difference.")), (n(d + abs(a)), "arith")],
             (f"Анар: $y = {co(a, 'f(x)')} {sg(k)}$. Саруул: $y = {co(a, f'(f(x) {sg(k)})')} = {co(a, 'f(x)')} {sg(a*k)}$. Ялгавар ${d}$ нэгж.", f"Anar: $y = {co(a, 'f(x)')} {sg(k)}$. Saruul: $y = {co(a, f'(f(x) {sg(k)})')} = {co(a, 'f(x)')} {sg(a*k)}$. The difference is ${d}$ units."),
             ("Хоёр дарааллын томьёог $f(x)$-ээр бичээд хасаарай.", "Write a formula with $f(x)$ for each order and subtract."), [f"Eq(Abs(expand({a}*(F+({k})) - ({a}*F+({k})))), {d})"])


CL = [("$y = f(x)$ графикийг $3$ нэгж баруун тийш шилжүүлэхэд өөртэйгөө давхцана.", "If the graph of $y = f(x)$ is moved $3$ units to the right, it falls exactly on itself.", 1,
       ("$f(x) = 5$ шиг тогтмол функцийн график давхцана, $f(x) = x^2$-ийнх давхцахгүй. Тиймээс заримдаа.", "The graph of a constant function such as $f(x) = 5$ falls on itself, the graph of $f(x) = x^2$ does not. So sometimes.")),
      ("$y = f(x)$ графикийг $3$ нэгж баруун тийш шилжүүлэх, босоо чиглэлд $2$ дахин сунгах хоёрын дарааллыг солиход үр дүн өөрчлөгдөхгүй.", "The graph of $y = f(x)$ is moved $3$ units to the right and stretched vertically by the factor $2$. Doing these two in the other order gives the same graph.", 0,
       ("Шилжилт зөвхөн $x$-ийг, сунгалт зөвхөн $y$-ийг өөрчилнө. Аль ч дарааллаар $y = 2f(x - 3)$ гарна. Тиймээс үргэлж.", "The shift changes only $x$ and the stretch only $y$. Either order gives $y = 2f(x - 3)$. So always.")),
      ("$f$-ийн утгын муж $y \\ge 0$ бол $y = -f(x) - 1$ график $x$ тэнхлэгтэй огтлолцоно.", "If the range of $f$ is $y \\ge 0$, then the graph of $y = -f(x) - 1$ meets the $x$-axis.", 2,
       ("$f(x) \\ge 0$ тул $-f(x) - 1 \\le -1$. Энэ нь тэг болохгүй. Тиймээс хэзээ ч үгүй.", "$f(x) \\ge 0$, so $-f(x) - 1 \\le -1$, which is never zero. So never."))]


@G.kind("explain", 2, [0, 1, 2])
def _(i):
    m, e, r, w = CL[i]
    T = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    fb = {(0, 0): ("$f(x) = x^2$ графикаар шалгаарай.", "Test it with the graph of $f(x) = x^2$."), (0, 2): ("Тогтмол функцийн график ямар байдгийг санаарай.", "Remember what the graph of a constant function looks like."),
          (1, 1): ("Хоёр дарааллын томьёог бичээд харьцуулаарай. $f$-ээс хамаарахгүй.", "Write the formula for each order and compare. It does not depend on $f$."), (1, 2): ("Нэг цэг аваад хоёр дарааллаар нь хувиргаж үзээрэй.", "Take one point and transform it in both orders."),
          (2, 0): ("$f(x) = x^2$ авбал $-x^2 - 1$ тэг болох уу?", "With $f(x) = x^2$, can $-x^2 - 1$ be zero?"), (2, 1): ("$-f(x) - 1$-ийн хамгийн их утга хэд вэ?", "What is the greatest value of $-f(x) - 1$?")}
    return P(f"«{m[:-1]}» гэсэн дүгнэлт хэзээ үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"Is this claim always, sometimes or never true? “{e}” Write one of the three words.",
             T[r], [*((T[j], "wrong-reason", fb[i, j]) for j in range(3) if j != r), (("$f(x) = x$ үед л үнэн", "only for $f(x) = x$"), "wrong-reason", ("Нэг функц шалгаад дүгнэлт хийж болохгүй. Өөр функцүүд дээр шалгаарай.", "One function is not enough to decide. Test other functions."))], w,
             ("Хэд хэдэн энгийн функц дээр шалгаарай.", "Test it on several simple functions."), None)


@G.kind("find-the-mistake", 2, [(3, 4, 27, ("Номин", "Nomin")), (2, -3, 10, ("Сүхээ", "Sukhee")), (-2, 5, -16, ("Марал", "Maral"))])
def _(a, k, w, nm):
    y = Q(w, a) - k
    r = a * y + k
    e = f"{co(a, 'f(x)')} {sg(k)}"
    act = (f"${abs(k)}$ {'нэмээд' if k > 0 else 'хасаад'}", f"{'added' if k > 0 else 'subtracted'} ${abs(k)}$")
    return P(f"$y = f(x)$ графикийн нэг цэгийн $y$-ээс $y = {e}$ график дээрх харгалзах утгыг олохдоо {nm[0]} эхлээд {act[0]}, дараа нь {W(a, 'ins')} үржүүлж, ${w}$ гаргажээ. Зөв утгыг олоорой.", f"To turn the $y$ of a point of $y = f(x)$ into the matching value on $y = {e}$, {nm[1]} first {act[1]}, then multiplied by ${a}$, and got ${w}$. Find the right value.",
             n(r), [(n(y), "halfway", ("Энэ нь $f(x)$-ийн анхны утга.", "That is the original value of $f(x)$.")), (n(w + k), "arith", ("Буруу үр дүн дээр дахин үйлдэл хийх нь засвар болохгүй. Анхны $y$-ийг олоорой.", "Another step on the wrong result does not repair it. Find the original $y$.")), (n(Q(w, a)), "halfway", ("Зөвхөн нэг үйлдлийг буцаажээ.", "Only one step was undone.")), (n(a * y), "arith", ("Сүүлийн тогтмол тоог мартжээ.", "The constant at the end was forgotten.")), (n(r + 1), "arith")],
             (f"Буцаавал $f(x) = {w} \\div {par(a)} {sg(-k)} = {y}$. Зөв нь ${a} \\cdot {par(y)} {sg(k)} = {r}$.", f"Going back, $f(x) = {w} \\div {par(a)} {sg(-k)} = {y}$. The right value is ${a} \\cdot {par(y)} {sg(k)} = {r}$."),
             ("Хийсэн үйлдлүүдийг буцааж, цэгийн анхны $y$-ийг олоорой.", "Undo the steps to find the original $y$ of the point."), [f"Eq({a}*({y}+({k})), {w})", f"Eq({a}*({y})+({k}), {r})"])


@G.kind("find-the-mistake", 3, [("x + 1", "x < 3", "1", "x \\ge 3", 4, "<", "x+1", 3, -1), ("5 - x", "x > 2", "-1", "x \\le 2", 3, "<", "5-x", 2, 1), ("x - 4", "x > 1", "3", "x \\le 1", -3, ">", "x-4", 1, 1)])
def _(e, c1, v, c2, m, s, sy, b, st):
    big_ = s == "<"
    nm = ("хамгийн их", "greatest") if big_ else ("хамгийн бага", "least")
    le = "\\le" if big_ else "\\ge"
    y = lambda t, q: f"$y {q} {t}$"
    return P(f"$f(x) = {cs((e, c1), (v, c2))}$. Билгүүн «Функцийн {nm[0]} утга ${m}$» гэжээ. Энэ нь буруу. Утгын мужийг $y$-ийн тэнцэтгэл бишээр зөв бичээрэй.", f"$f(x) = {cs((e, c1), (v, c2))}$. Bilguun said that the {nm[1]} value of the function is ${m}$. That is wrong. Write the correct range as an inequality in $y$.",
             y(m, s), [(y(m, le), "ends", (f"$x = {b}$ эхний нөхцөлийг хангахгүй тул ${m}$ гэсэн утга гарахгүй.", f"$x = {b}$ does not satisfy the first condition, so the value ${m}$ never comes out.")), (y(m, ">" if big_ else "<"), "flip"), (y(v, le), "wrong-piece", ("Энэ нь зөвхөн тогтмол хэсгийн утгаас гарсан хязгаар.", "That limit comes from the constant piece only.")), (f"$y = {v}$", "wrong-piece")],
             (f"${c1}$ үед ${e} {s} {m}$ ба ${m}$-д дурын хэмжээгээр ойртоно. Хоёр дахь хэсгийн утга ${v}$ нь мөн энэ мужид орно. ${m}$ өөрөө утга болохгүй тул $y {s} {m}$.".replace(f"${m}$-д", W(m, "dat")), f"For ${c1}$ we have ${e} {s} {m}$, and the values come as close to ${m}$ as we like. The value ${v}$ of the second piece lies in the same range. Since ${m}$ itself is never a value, $y {s} {m}$."),
             (f"$f({b})$-ийг бодоод үзээрэй.", f"Work out $f({b})$."), [f"Eq(({sy}).subs(x, {b}), {m})", f"({sy}).subs(x, {b + st}) {s} {m}", f"{v} {s} {m}"])


@G.kind("find-the-mistake", 3, [(-2, 3, 6), (-3, 1, 8), (1, 5, 7)])
def _(p, q, N):
    r = p + N + 1
    f, g = f"\\sqrt{{{xh(p)}}} \\cdot \\sqrt{{{xh(q)}}}", f"\\sqrt{{({xh(p)})({xh(q)})}}"
    return P(f"Тэмүүлэн $f(x) = {f}$ ба $g(x) = {g}$ хоёрыг нэг функц гэжээ. Энэ нь буруу. ${-N} \\le x \\le {N}$ байх хэдэн бүхэл $x$-д $g(x)$ утгатай, харин $f(x)$ утгагүй вэ?", f"Temuulen said that $f(x) = {f}$ and $g(x) = {g}$ are the same function. That is wrong. For how many integers $x$ with ${-N} \\le x \\le {N}$ does $g(x)$ have a value while $f(x)$ has none?",
             n(r), [(n(r - 1), "ends", (f"$x = {p}$ үед $g({p}) = 0$ боловч $f({p})$-д $\\sqrt{{{p-q}}}$ гарна. Энэ тоог бас тоолно.", f"At $x = {p}$, $g({p}) = 0$, but $f({p})$ contains $\\sqrt{{{p-q}}}$. This number counts too.")), (n(N - q + 1), "swap", ("Эдгээр $x$-д хоёр функц хоёулаа утгатай.", "For these $x$ both functions have a value.")), (n(r + N - q + 1), "extra", ("Хоёулаа утгатай $x$-ийг бас тоолжээ.", "The $x$ for which both have a value were counted too.")), (n(0), "arith")],
             (f"$f$ нь $x \\ge {q}$ үед утгатай. $g$ нь хоёр үржигдэхүүн хоёулаа сөрөг биш эсвэл хоёулаа эерэг биш үед, өөрөөр хэлбэл $x \\ge {q}$ эсвэл $x \\le {p}$ үед утгатай. {W(-N, "abl")} ${p}$ хүртэл нийт ${r}$ бүхэл тоо бий.", f"$f$ has a value for $x \\ge {q}$. $g$ has a value when both factors are at least zero or both are at most zero, that is for $x \\ge {q}$ or $x \\le {p}$. From ${-N}$ to ${p}$ there are ${r}$ integers."),
             ("Хоёр сөрөг тооны үржвэр ямар тэмдэгтэй вэ?", "What sign does the product of two negative numbers have?"), [f"Eq({sum(1 for t in range(-N, N+1) if (t-p)*(t-q) >= 0 and not (t >= p and t >= q))}, {p} - ({-N}) + 1)", f"Eq({p}+{N}+1, {r})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("График, томьёо, тэгшитгэлийг хослуулан хэрэглэнэ.", "Use the graph, the formula and an equation together."),
         ("Функц, хувиргалт, абсолют утгыг нэг бодлогод хослуулах.", "Combine functions, transformations and absolute value in one problem."),
         ("Юуг олохоо эхлээд томьёогоор бичнэ.", "First write what you are looking for as a formula."))


@H.kind("reverse", 1, [(2, -1, 6), (5, 3, -8), (-3, Q(1, 2), 3)])
def _(x, a, k):
    m = Q(k) / (1 - Q(a))
    y = af(a, 0, k)
    M = lambda v: f"$m = {rat(v)}$"
    return P(f"$y = f(x)$ график дээрх ${pt(x, 0)[:-2]}m)$ цэг $y = {y}$ график болгон хувиргахад байрандаа үлдэв. $m$-ийг олоорой.", f"The point ${pt(x, 0)[:-2]}m)$ of the graph of $y = f(x)$ stays in the same place when the graph is changed into $y = {y}$. Find $m$.",
             M(m), [(M(-m), "sign"), (M(k), "arith", ("$f(x)$-тэй гишүүнийг мартжээ.", "The term with $f(x)$ was forgotten.")), (M(0), "arith", (f"$f(x) = 0$ байсан цэг ${k}$ өндөрт очно.", f"A point with $f(x) = 0$ goes to height ${k}$.")), (M(a * k + k), "halfway", ("Тогтмол тоог хувиргалтад орлуулжээ. Цэг байрандаа үлдэх нөхцөлийг бичээрэй.", "The constant was put through the change. Write the condition that the point stays."))],
             (f"Өндөр нь өөрчлөгдөхгүй: $m = {co(a, 'm')} {sg(k)}$. Эндээс $m = {rat(m)}$.", f"The height does not change: $m = {co(a, 'm')} {sg(k)}$, so $m = {rat(m)}$."),
             ("Хувиргасны дараах өндөр нь мөн $m$ байх ёстой.", "The height after the change must be $m$ again."), [f"Eq({S(a)}*{S(m)}+({k}), {S(m)})"])


@H.kind("figure", 2, [([(-5, 0), (-3, 4), (0, -4), (3, 1), (5, -1)], [2, 3, 1]), ([(-5, 3), (-1, -3), (2, 2), (5, -4)], [2, 3, 4]), ([(-4, -1), (-2, 4), (1, 1), (4, 3)], [1, 2, 6])])
def _(p, w):
    u, d = hits(p, 2), hits(p, -2)
    r = u + d
    fb = {u: ("Энэ нь зөвхөн $f(x) = 2$-ын шийдийн тоо.", "That counts only $f(x) = 2$."), d: ("Энэ нь зөвхөн $f(x) = -2$-ын шийдийн тоо.", "That counts only $f(x) = -2$.")} if d else {}
    if u == d:
        fb = {u: ("$f(x) = 2$ ба $f(x) = -2$ хоёрын зөвхөн нэгийг тоолжээ.", "Only one of $f(x) = 2$ and $f(x) = -2$ was counted.")}
    back = ("$y = 2$ ба $y = -2$ шулуун графиктай хаана огтлолцохыг дахин тоолоорой.", "Count again where the lines $y = 2$ and $y = -2$ meet the graph.")
    return P("Зурагт $y = f(x)$ функцийн график өгөгдөв. $|f(x)| = 2$ тэгшитгэл хэдэн шийдтэй вэ?", "The figure shows the graph of $y = f(x)$. How many solutions does $|f(x)| = 2$ have?",
             n(r), [(n(v), "missing-one", fb.get(v, back)) for v in w],
             (f"$f(x) = 2$ нь ${u}$ шийдтэй, $f(x) = -2$ нь ${d}$ шийдтэй. Нийт ${r}$." if d else f"$f(x) = 2$ нь ${u}$ шийдтэй. График $y = -2$ хүртэл доошлохгүй тул $f(x) = -2$ шийдгүй. Нийт ${r}$.", f"$f(x) = 2$ has ${u}$ solutions and $f(x) = -2$ has ${d}$. Altogether ${r}$." if d else f"$f(x) = 2$ has ${u}$ solutions. The graph never comes down to $y = -2$, so $f(x) = -2$ has none. Altogether ${r}$."),
             ("$|f(x)| = 2$ бол $f(x)$ ямар хоёр утгатай байж болох вэ?", "If $|f(x)| = 2$, which two values can $f(x)$ have?"), [f"Eq({u}+{d}, {r})", *[f"Eq({S(ip(p, x))}, {y})" for x, y in p]], fig=gr(p))


@H.kind("multi-step", 2, [(4, 8), (6, -12), (-2, 16)])
def _(h, m):
    x = Q(h * h + m, 2 * h)
    p = lambda u, v: f"${pt(u, v)}$"
    return P(f"$y = x^2$ параболыг {side(h)[0]}, {up(m)[0]} шилжүүлэв. Анхны ба шинэ парабол ямар цэгт огтлолцох вэ?", f"The parabola $y = x^2$ is moved {side(h)[1]} and {up(m)[1]}. At which point do the old and the new parabola meet?",
             p(x, x * x), [(p(h, m), "halfway", ("Энэ нь шинэ параболын орой.", "That is the vertex of the new parabola.")), (p(Q(h, 2), Q(h * h, 4)), "outside-sign", ("Босоо шилжилтийг тооцоогүй байна.", "The vertical shift was left out.")), (p(-x, x * x), "inside-sign")],
             (f"$x^2 = ({xh(h)})^2 {sg(m)}$, ${2*h}x = {h*h+m}$, $x = {x}$, $y = {x*x}$.",) * 2,
             ("Шинэ параболын тэгшитгэлийг бичээд хоёр $y$-ийг тэнцүүлээрэй.", "Write the equation of the new parabola and set the two values of $y$ equal."), [f"Eq(({S(x)})**2, ({S(x)}-({h}))**2+({m}))"])


@H.kind("reverse", 2, [(1, 3, 16), (2, -1, 18), (3, 4, 12)])
def _(a, h, A_):
    import math
    k = math.isqrt(A_ * a)
    assert k * k == A_ * a
    K = lambda v: f"$k = {rat(v)}$"
    base = {1: "2k", 2: "k"}.get(a) or F1("2k", a)
    return P(f"$k > 0$ ба $y = {co(a, f'|{xh(h)}|')} - k$ функцийн график $x$ тэнхлэгтэй хамт ${A_}$ квадрат нэгж талбайтай гурвалжин үүсгэнэ. $k$-г олоорой.", f"$k > 0$, and the graph of $y = {co(a, f'|{xh(h)}|')} - k$ forms a triangle of area ${A_}$ square units with the $x$-axis. Find $k$.",
             K(k), [(K(A_), "arith", ("Талбайг өндөртэй андуурчээ.", "The area was taken for the height.")), (K(Q(2 * k, a)), "halfway", ("Энэ нь гурвалжны суурь. Харин $k$ бол өндөр.", "That is the base of the triangle. But $k$ is the height.")) if 2 * k != a * k else (K(Q(k, a)), "halfway", ("Энэ нь суурийн тал.", "That is half of the base.")), (K(Q(k, a)), "halfway", ("Энэ нь суурийн тал.", "That is half of the base.")), (K(2 * k), "arith"), (K(k + 1), "arith")],
             (f"$x$ тэнхлэгтэй огтлолцох цэгүүд суурийн дундаас ${'k' if a == 1 else F1('k', a)}$ зайтай тул суурь ${base}$, өндөр $k$. Талбай ${'k^2' if a == 1 else F1('k^2', a)} = {A_}$, $k = {k}$.", f"The points on the $x$-axis are ${'k' if a == 1 else F1('k', a)}$ from the middle of the base, so the base is ${base}$ and the height is $k$. The area is ${'k^2' if a == 1 else F1('k^2', a)} = {A_}$, so $k = {k}$."),
             ("Суурь ба өндрийг $k$-гаар илэрхийлээрэй.", "Write the base and the height in terms of $k$."), [f"Eq(Rational(1,2)*(2*Rational({k},{a}))*{k}, {A_})", f"Eq({a}*Abs({h}+Rational({k},{a})-({h}))-{k}, 0)"])


def F1(a, b):
    return f"\\frac{{{a}}}{{{b}}}"


@H.kind("multi-step", 3, [([1, 4, -2, 3, 0], [6, -3, 3, 12, -6], 3, 2), ([3, -1, 2, 5, 0], [4, -6, 2, -4, -10], -2, 1), ([6, -4, 2, 8, 1], [5, 1, -3, 3, -2], Q(1, 2), 3)])
def _(f, g, a, h):
    fit = [(Q(g[t], f[0]), t) for t in (1, 2, 3) if all(Q(g[t], f[0]) * f[i] == g[t + i] for i in range(5 - t))]
    assert fit == [(Q(a), h)], fit
    t = table(["$x$", "$1$", "$2$", "$3$", "$4$", "$5$"], [["$f(x)$", *map(n, f)], ["$g(x)$", *map(n, g)]])
    A2 = lambda p, q: f"$a = {rat(p)},\\ h = {q}$"
    return P(f"$g(x) = a \\cdot f(x - h)$ бөгөөд $h$ нь $1$, $2$, $3$ гурвын нэг. Хүснэгт ашиглан $a$ ба $h$-ийг олоорой.{t}", f"$g(x) = a \\cdot f(x - h)$, and $h$ is one of $1$, $2$, $3$. Use the table to find $a$ and $h$.{t}",
             A2(a, h), [(A2(1 / Q(a), h), "inverted-a"), (A2(Q(g[0], f[0]), 0), "no-shift", ("Нэг баганын утгуудыг харьцуулжээ. Бусад баганад энэ харьцаа таарахгүй.", "Values in the same column were compared. The ratio fails in the other columns.")), (A2(-Q(a), h), "a-sign"), (A2(a, -h), "inside-sign")],
             (f"$h = {h}$ үед $g({h+1}) = a \\cdot f(1)$, ${g[h]} = {f[0] if f[0] != 1 else ''}a$, $a = {rat(a)}$. Шалгалт: $g({h+2}) = {rat(a)} \\cdot {par(f[1])} = {g[h+1]}$. Үлдсэн багана ч таарна, $h$-ийн өөр утгад таарахгүй." if h < 3 else f"$h = {h}$ үед $g({h+1}) = a \\cdot f(1)$, ${g[h]} = {f[0]}a$, $a = {rat(a)}$. Шалгалт: $g({h+2}) = {rat(a)} \\cdot {par(f[1])} = {g[h+1]}$. $h$-ийн өөр утгад таарахгүй.",
              f"With $h = {h}$, $g({h+1}) = a \\cdot f(1)$, ${g[h]} = {f[0] if f[0] != 1 else ''}a$ and $a = {rat(a)}$. Check: $g({h+2}) = {rat(a)} \\cdot {par(f[1])} = {g[h+1]}$. " + ("The remaining columns fit too, and no other value of $h$ fits." if h < 3 else "No other value of $h$ fits.")),
             ("$f$-ийн мөрийг баруун тийш $1$, $2$, $3$ нүдээр шилжүүлж, харьцаа нь тогтмол болохыг хайгаарай.", "Slide the row of $f$ to the right by $1$, $2$ and $3$ cells and look for a constant ratio."), [f"Eq({S(a)}*({f[i]}), {g[h+i]})" for i in range(5 - h)])


@H.kind("multi-step", 3, [(-2, 3), (4, 1), (-6, 1)])
def _(b, m):
    v = -b // 2
    w = 2 * m - v
    c = w * w - v * v
    y = lambda B_, C_: f"$y = {qd(1, B_, C_)}$"
    return P(f"$y = {qd(1, b, 0)}$ графикийг $x = {m}$ босоо шулууны хувьд тэгш хэмээр хувиргав. Шинэ графикийн тэгшитгэлийг $y = x^2 + bx + c$ хэлбэрээр бичээрэй.", f"The graph of $y = {qd(1, b, 0)}$ is reflected in the vertical line $x = {m}$. Write the equation of the new graph in the form $y = x^2 + bx + c$.",
             y(-2 * w, c), [(y(-b, 0), "no-shift", ("Энэ нь $y$ тэнхлэгийн хувьд тэгш хэмээр хувиргасан график.", "That is the reflection in the $y$-axis.")), (y(2 * w, c), "sign", ("Оройн $x$-ийн тэмдгийг шалгаарай.", "Check the sign of the $x$ of the vertex.")), (y(-2 * w, w * w), "arith", ("Оройн $y$-ийг мартжээ.", "The $y$ of the vertex was forgotten.")), (y(-2 * (v + m), (v + m) ** 2 - v * v), "arith", (f"Оройг ${m}$ нэгж шилжүүлжээ. Тэгш хэмтэй хоёр цэг шулуунаас ижил зайд байна.", f"The vertex was moved by ${m}$. Mirror images are at equal distances from the line."))],
             (f"Орой ${pt(v, -v*v)}$ нь $x = {m}$ шулууны нөгөө талд ижил зайд, ${pt(w, -v*v)}$ цэгт очно. $y = ({xh(w)})^2 - {v*v} = {qd(1, -2*w, c)}$.", f"The vertex ${pt(v, -v*v)}$ goes to the same distance on the other side of $x = {m}$, to ${pt(w, -v*v)}$. $y = ({xh(w)})^2 - {v*v} = {qd(1, -2*w, c)}$."),
             ("Эхлээд параболын оройг тэгш хэмээр хувиргаарай.", "Reflect the vertex first."), [f"Eq(expand(({2*m}-x)**2+({b})*({2*m}-x)), x**2+({-2*w})*x+({c}))"])


@H.kind("multi-step", 3, [(2, 1), (3, -1), (-1, 4)])
def _(a, b):
    s = [(1, 0)]
    for _i in range(3):
        s.append((a * s[-1][0], a * s[-1][1] + b))
    y = lambda p, q: f"y = {co(p, 'f(x)')}{tail(q)}"
    op = (("$x$ тэнхлэгийн хувьд тэгш хэмээр хувиргаж", "it is reflected in the $x$-axis") if a == -1 else (f"босоо чиглэлд ${a}$ дахин сунгаж", f"it is stretched vertically by the factor ${a}$"))
    Y = lambda p, q: f"${y(p, q)}$"
    return P(f"$y = f(x)$ графикийг {op[0]}, дараа нь {up(b)[0]} шилжүүлнэ. Энэ хоёр алхмыг дарааллаар нь нийт $3$ удаа давтав. Гарсан графикийн тэгшитгэлийг $y = a \\cdot f(x) + k$ хэлбэрээр бичээрэй.", f"The graph of $y = f(x)$ is changed in two steps: {op[1]} and then moved {up(b)[1]}. The two steps are done $3$ times in all, one round after another. Write the equation of the final graph in the form $y = a \\cdot f(x) + k$.",
             Y(*s[3]), [(Y(a ** 3, 3 * b), "k-scaled", ("Өмнөх давталтад гарсан тогтмол тоо дараагийн давталтад бас өөрчлөгдөнө.", "The constant from one round is changed again in the next round.")), (Y(*s[2]), "halfway", ("Энэ нь $2$ удаа давтсаны дараах тэгшитгэл.", "That is the equation after $2$ rounds.")), (Y(3 * a, 3 * b), "arith", ("Давталт бүрийн үржүүлэгчид нэмэгдэхгүй, хоорондоо үржигдэнэ.", "The factors of the rounds multiply, they do not add.")), (Y(a ** 3, b), "k-scaled")],
             (f"$1$ удаагийн дараа ${y(*s[1])}$, $2$ удаагийн дараа ${y(*s[2])}$, $3$ удаагийн дараа ${y(*s[3])}$.", f"After $1$ round ${y(*s[1])}$, after $2$ rounds ${y(*s[2])}$, after $3$ rounds ${y(*s[3])}$."),
             ("Давталт бүрийн дараах томьёог бичээд дараагийн давталтад бүхлээр нь хувиргаарай.", "Write the formula after each round and change the whole of it in the next one."), [f"Eq(expand({a}*({a}*({a}*F+({b}))+({b}))+({b})), {s[3][0]}*F+({s[3][1]}))"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Зураг зурж, хэд хэдэн энгийн тохиолдлыг шалгаж эхлээрэй.", "Begin with a sketch and a few simple cases."),
         ("Функцийн чанарыг ашиглан стандарт бус бодлого бодох.", "Solve unusual problems by using properties of functions."),
         ("Тэгш хэм, давталт, хилийн тохиолдлыг хайна.", "Look for symmetry, repetition and boundary cases."))


@X.kind("reverse", 4, [(2, 5, None), (-3, 4, None), (3, 7, 6)])
def _(c, k, two):
    cond = f"f(x) = f({two} - x)" if two else f"f({c} + x) = f({c} - x)"
    return P(f"Бүх $x$-ийн хувьд ${cond}$. $f(x) = 0$ тэгшитгэл яг ${k}$ шийдтэй. Эдгээр шийдийн нийлбэрийг олоорой.", f"For every $x$, ${cond}$. The equation $f(x) = 0$ has exactly ${k}$ solutions. Find the sum of these solutions.",
             n(c * k), [(n(0), "arith", (f"Шийдүүд $x = 0$ биш, $x = {c}$ шулууны хувьд тэгш хэмтэй.", f"The solutions are symmetric about $x = {c}$, not about $x = 0$.")), (n(2 * c * k), "arith", ("Нэг хосын нийлбэрийг шийдийн тоогоор үржүүлжээ. Хос тутамд хоёр шийд бий.", "The sum of a pair was multiplied by the number of solutions. Each pair has two.")), (n(c), "halfway", ("Энэ нь шийдүүдийн дундаж.", "That is the mean of the solutions.")), (n(2 * c), "halfway", ("Энэ нь зөвхөн нэг хосын нийлбэр.", "That is the sum of one pair only."))],
             (f"График $x = {c}$ шулууны хувьд тэгш хэмтэй тул шийдүүд хосолно, хосын нийлбэр ${2*c}$." + (f" ${k}$ сондгой тул нэг шийд нь $x = {c}$ өөрөө. ${k//2} \\cdot {par(2*c)} {sg(c)} = {c*k}$." if k % 2 else f" ${k//2} \\cdot {par(2*c)} = {c*k}$."), f"The graph is symmetric about the line $x = {c}$, so the solutions come in pairs, and each pair adds up to ${2*c}$." + (f" Since ${k}$ is odd, one solution is $x = {c}$ itself. ${k//2} \\cdot {par(2*c)} {sg(c)} = {c*k}$." if k % 2 else f" ${k//2} \\cdot {par(2*c)} = {c*k}$.")),
             ("Өгсөн тэнцэтгэл графикийн ямар тэгш хэмийг илэрхийлж байна вэ?", "What symmetry of the graph does the given equality describe?"), [f"Eq({k//2}*(2*({c})) + {k % 2}*({c}), {c*k})", f"Eq({'({} - x + x)/2'.format(two) if two else '(({0} + x) + ({0} - x))/2'.format(c)}, {c})"])


@X.kind("reverse", 4, [(2, 1, 6, 1), (3, -2, 9, -4), (1, 5, 4, 2)])
def _(a, h, b, c):
    r = b + c
    d = Q(2 * b, a)
    K = lambda v: f"$k = {rat(v)}$"
    e = f"|{co(a, f'|{xh(h)}|')} - {b}| {sg(c)}"
    return P(f"${e} = k$ тэгшитгэл яг гурван шийдтэй. $k$-г олоорой.", f"The equation ${e} = k$ has exactly three solutions. Find $k$.",
             K(r), [(K(b), "outside-sign", (f"Гаднах ${sg(c)}$-ийг тооцоогүй байна.".replace(f"${sg(c)}$-ийг", "тогтмол тоог"), "The constant outside was left out.")), (K(c), "arith", ("Энэ үед яг хоёр шийд гарна.", "That gives exactly two solutions.")), (K(b - c), "sign"), (K(r + 1), "arith")],
             (f"${co(a, f'|{xh(h)}|')} = {b} + (k {sg(-c)})$ эсвэл ${co(a, f'|{xh(h)}|')} = {b} - (k {sg(-c)})$. Гурван шийд гарахын тулд нэг нь $|{xh(h)}| = 0$ байх ёстой: $k {sg(-c)} = {b}$, $k = {r}$. Шийдүүд нь {xs(h - d, h, h + d)}.", f"${co(a, f'|{xh(h)}|')} = {b} + (k {sg(-c)})$ or ${co(a, f'|{xh(h)}|')} = {b} - (k {sg(-c)})$. For three solutions one of them must be $|{xh(h)}| = 0$: $k {sg(-c)} = {b}$, so $k = {r}$. The solutions are {xs(h - d, h, h + d)}."),
             (f"Шийдүүд $x = {h}$-ийн хувьд тэгш хэмтэй. Тэдний тоо сондгой бол яах вэ?".replace(f"$x = {h}$-ийн", f"$x = {h}$ шулууны"), f"The solutions are symmetric about $x = {h}$. What if their number is odd?"), [f"Eq(Abs({a}*Abs({S(t)}-({h}))-{b})+({c}), {r})" for t in (h - d, h, h + d)])


@X.kind("multi-step", 5, [(3, 2, 1, 20), (4, 3, 3, 41), (5, -2, 2, -6)])
def _(T, d, c, x):
    q, r = divmod(x, T)
    base = abs(r - c)
    v = base + q * d
    return P(f"Бүх $x$-ийн хувьд $f(x + {T}) = f(x) {sg(d)}$, харин $0 \\le x < {T}$ үед $f(x) = |x - {c}|$. $f({x})$-ийг олоорой.", f"For every $x$, $f(x + {T}) = f(x) {sg(d)}$, and $f(x) = |x - {c}|$ for $0 \\le x < {T}$. Find $f({x})$.",
             n(v), [(n(abs(x - c)), "wrong-piece", (f"$|x - {c}|$ томьёо зөвхөн $0 \\le x < {T}$ үед үйлчилнэ.", f"The formula $|x - {c}|$ works only for $0 \\le x < {T}$.")), (n(base), "halfway", (f"Энэ нь $f({r})$. Алхам бүрд гарах өөрчлөлтийг тооцоорой.", f"That is $f({r})$. Take the change at every step into account.")), (n(base + d), "arith", ("Зөвхөн нэг алхам тооцжээ.", "Only one step was counted.")), (n(v + d), "arith", ("Алхмын тоо нэгээр зөрсөн байна.", "The number of steps is out by one."))],
             (f"${x} = {q} \\cdot {T} {sg(r)}$ тул $f({x}) = f({r}) + {par(q)} \\cdot {par(d)}$. $f({r}) = |{r} - {c}| = {base}$. $f({x}) = {base} {sg(q*d)} = {v}$.", f"${x} = {q} \\cdot {T} {sg(r)}$, so $f({x}) = f({r}) + {par(q)} \\cdot {par(d)}$. $f({r}) = |{r} - {c}| = {base}$, and $f({x}) = {base} {sg(q*d)} = {v}$."),
             (f"${x}$-аас хэдэн удаа ${T}$-аар алхвал $0 \\le x < {T}$ завсарт орох вэ?".replace(f"${x}$-аас", W(x, "abl")).replace(f"${T}$-аар", W(T, "ins")), f"How many steps of ${T}$ take ${x}$ into the interval $0 \\le x < {T}$?"), [f"Eq({q}*{T}+{r}, {x})", f"Eq(Abs({r}-{c})+({q})*({d}), {v})", f"{r} < {T}"])


@X.kind("figure", 5, [(1, 2, 1), (2, 3, 1), (1, 3, 2)])
def _(a, p, q):
    lo = Q(q, p)
    assert 0 < lo < a
    M = lambda u, v: I(u, v, "m", ("<", "<"))
    r_ = a * p - q
    return P(f"Зурагт $y = {ab(a, p, q)}$ функцийн график өгөгдөв. $y = mx$ шулуун энэ графиктай яг хоёр цэгт огтлолцоно. $m$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graph of $y = {ab(a, p, q)}$. The line $y = mx$ meets this graph at exactly two points. Write all values of $m$ as a double inequality.",
             M(lo, a), [(M(0, a), "arith", ("Налалт бага үед шулуун оройн доогуур өнгөрч, графиктай огтлолцохгүй.", "With a small slope the line passes below the vertex and misses the graph.")), (M(-a, a), "arith", ("Шулуун координатын эхийг дайрдаг. Оройн доогуур өнгөрөх тохиолдлыг хасаарай.", "The line passes through the origin. Leave out the lines that pass below the vertex.")), (f"$m > {rat(lo)}$", "missing-one", ("Хэт эгц шулуун баруун цацрагтай огтлолцохгүй.", "A line that is too steep does not meet the right arm.")), (M(lo, a + 1), "arith")],
             (f"$y = mx$ координатын эхийг дайрна. Орой ${pt(p, q)}$-ийг дайрах үеийн налалт ${rat(lo)}$, тэр үед нэг ерөнхий цэгтэй. Налалт үүнээс бага бол хамгийн ихдээ нэг ерөнхий цэгтэй. Баруун цацрагийн налалт ${a}$. $m \\ge {a}$ үед баруун цацрагтай огтлолцохгүй. Иймд {M(lo, a)}.".replace(f"${pt(p, q)}$-ийг", f"${pt(p, q)}$ цэгийг").replace("Орой $", "Оройн $"), f"$y = mx$ passes through the origin. Through the vertex ${pt(p, q)}$ its slope is ${rat(lo)}$, and then there is one common point. With a smaller slope there is at most one. The right arm has slope ${a}$, and for $m \\ge {a}$ the line does not meet the right arm. So {M(lo, a)}."),
             ("Шулууныг координатын эхийг тойруулан эргүүлж, хоёр хязгаарын байрлалыг олоорой.", "Turn the line about the origin and find the two limiting positions."),
             [f"Eq({S(lo)}*{p}, {q})", *[f"Eq({_meet(a, p, q, m)}, {2 if lo < m < a else 1 if m >= a or m == lo or m < -a else 0})" for m in (lo - Q(1, 10), lo, (lo + a) / 2, Q(a), Q(a) + 1, Q(-a), Q(-a) - 1)]],
             fig=plane(x=(-6, 6), y=(-3, 9), paths=curve(lambda t: a * abs(t - p) + q, (-6, 6), (-3, 9), n=120)))


def _meet(a, p, q, m):
    """How many points y = mx shares with y = a|x - p| + q."""
    right = m != a and Q(q - a * p) / (m - a) > p
    left = m != -a and Q(q + a * p) / (m + a) < p
    return int(bool(right)) + int(bool(left)) + int(m * p == q)


PARTS = [A, B, C, D, E, F_, G, H, X]
