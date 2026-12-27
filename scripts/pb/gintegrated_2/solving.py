# -*- coding: utf-8 -*-
"""Integrated Math 2 · Solving quadratic equations.

Skill: solve a quadratic equation by the method that fits it (factoring, square
roots, completing the square, the formula), tell the number and kind of its
solutions from the discriminant, write complex solutions, and find where a line
meets a parabola.
What goes wrong: dividing by the unknown, one of the two roots lost, a root
taken before the coefficient is divided out, a coefficient read before
everything stands on one side, “no solution” said for a negative discriminant,
two x-values written as one point, a solution kept that the situation forbids.
Can do it: find the quadratic equation hidden in a graph, a figure, a sequence,
a table or a condition on a parameter, solve it, and say how many of its
solutions answer the question.
"""
import math

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, ang, curve, dec, geo_fig, lin, note, par, plane, polygon, pt, rat, seg, sg, table

UNIT, PREFIX = "solving-quadratic-equations", "im2-sq"
TITLE = ("Квадрат тэгшитгэл бодох", "Solving Quadratic Equations")
BLURB = ("Үржигдэхүүнд задлах, квадрат язгуур гаргах, бүтэн квадрат ялгах арга ба квадрат тэгшитгэлийн томьёо, дискриминант, түүнээс гарах комплекс тоо, шулуун параболтой огтлолцох нь.",
         "Factoring, square roots, completing the square and the formula; the discriminant; the complex numbers it forces; and where a line meets a parabola.")
MASTERY = {
    "skill": ("Квадрат тэгшитгэлийг тохирох аргаар бодож, шийдийн тоо ба төрлийг дискриминантаар тодорхойлж, шулуун ба параболын огтлолцлыг олно.",
              "Solve a quadratic equation by the method that fits it, tell the number and kind of its solutions from the discriminant, and find where a line meets a parabola."),
    "mistakes": [
        ("Хоёр талыг үл мэдэгдэгчтэй илэрхийлэлд хувааж шийд алдах.", "Dividing both sides by an expression with the unknown and losing a solution."),
        ("Квадрат язгуур гаргахдаа сөрөг утгыг мартах.", "Forgetting the negative value when taking a square root."),
        ("Квадратын өмнөх коэффициентэд хуваахаасаа өмнө язгуур гаргах.", "Taking the root before dividing by the coefficient in front of the square."),
        ("Бүх гишүүнийг нэг талд шилжүүлэхээс өмнө $a$, $b$, $c$-г унших.", "Reading $a$, $b$, $c$ before all the terms stand on one side."),
        ("$D < 0$ үед огт шийдгүй гэж хэлэх.", "Saying that there is no solution at all when $D < 0$."),
        ("Огтлолцлын хоёр $x$ утгыг нэг цэгийн координат гэж бичих.", "Writing the two $x$-values of the intersections as the coordinates of one point."),
        ("Бодлогын нөхцөлд тохирохгүй шийдийг хариунд үлдээх.", "Keeping a solution that the conditions of the problem rule out."),
    ],
    "canDo": ("График, дүрс, дараалал, хүснэгт, параметрийн нөхцөлд нуугдсан квадрат тэгшитгэлийг зохиож бодоод, шийдүүдээс хэд нь асуултад хариулахыг тогтооно.",
              "Find the quadratic equation hidden in a graph, a figure, a sequence, a table or a condition on a parameter, solve it, and decide how many of its solutions answer the question."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "sign": ("Тэмдгийг эсрэгээр авчээ. Шийдийг тэгшитгэлд орлуулж шалгаарай.", "The signs are the wrong way round. Put the solutions back into the equation."),
    "one-lost": ("Энэ нь нэг л шийд. Нөгөөг нь мартжээ.", "That is only one solution. The other one is missing."),
    "example": ("Хэд хэдэн жишээ авч шалгаарай.", "Try several examples."),
})
X = sp.symbols("x")
DT = {2: "$2$-т", 3: "$3$-т", 4: "$4$-т", 5: "$5$-д"}
ASN = (("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"))


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def u(v, mn, en):
    v = v if isinstance(v, str) else rat(v)
    return (f"${v}$ {mn}", f"${v}$ {en}")


def pr(x, y):
    return f"${pt(x, y)}$"


def ls(*vs):
    """All solutions, least first, each once."""
    return "$" + ",\\ ".join(rat(v) for v in sorted({Q(v) for v in vs})) + "$"


def co(a):
    a = Q(a)
    return "" if a == 1 else "-" if a == -1 else rat(a)


def sf(a, b, c, x="x"):
    """ax^2 + bx + c as printed."""
    s = f"{co(a)}{x}^2"
    if b:
        s += f" {'-' if Q(b) < 0 else '+'} {'' if abs(b) == 1 else rat(abs(Q(b)))}{x}"
    return s + (f" {sg(c)}" if c else "")


def rt(N):
    """The root of a natural number, simplified, as printed."""
    a, b = 1, int(N)
    for i in range(2, math.isqrt(b) + 1):
        while b % (i * i) == 0:
            a, b = a * i, b // (i * i)
    return str(a) if b == 1 else ("" if a == 1 else str(a)) + f"\\sqrt{{{b}}}"


def sols(eq):
    return sorted(sp.solve(sp.sympify(eq), X), key=lambda v: float(sp.re(v)))


def V(a, h, k):
    return lambda t: float(a) * (t - float(h)) ** 2 + float(k)


def claim(mn, en, k, why, hint, fb):
    """A sentence judged always, sometimes or never."""
    rest = [w for j, w in enumerate(ASN) if j != k]
    return P(f"«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"“{en}” How often is this true? Answer with one of the three words “always”, “sometimes”, “never”.",
             ASN[k], [*[(w, "example", t) for w, t in zip(rest, fb)], (("мэдэх боломжгүй", "cannot be known"), "example")], why, hint, None)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Тэгтэй тэнцүү үржвэр", "A product equal to zero"),
         ("Нэг талд тэг үлдээж, үржигдэхүүнд задална. Үл мэдэгдэгчид хуваавал шийд алдагдаж болно.", "Leave zero on one side and factor. Dividing by the unknown may lose a solution."),
         ("Тэгтэй тэнцүү үржвэрийн чанараар тэгшитгэл бодож, шийд бүрийг нөхцөлөөр шалгах.", "Solve with the zero-product property and test every solution against the conditions."),
         ("$AB = 0$ бол $A = 0$ эсвэл $B = 0$. Тэгээс өөр тоонд ийм дүрэм байхгүй.", "If $AB = 0$, then $A = 0$ or $B = 0$. There is no such rule for a number other than zero."))


@A.kind("direct", 1, [(2, 0, 5), (3, 3, 4), (2, -1, 0)])
def _(q, h, e):
    # (x - h) q^x = q^e (x - h)
    N = q ** e
    if h == 0:
        eq = f"x \\cdot {q}^x = {N}x"
        out = "x"
    else:
        b = f"x {sg(-h)}"
        out = f"({b})"
        eq = f"({b}) \\cdot {q}^x = " + (b if N == 1 else f"{N}({b})")
    return P(f"${eq}$ тэгшитгэлийн бүх шийдийг бичээрэй.", f"Write all the solutions of the equation ${eq}$.",
             ls(h, e), [(n(e), "lost", (f"Хоёр талыг ${out.strip('()')}$ илэрхийлэлд хуважээ. Тэр илэрхийлэл тэг байх үеийг тусад нь шалгаарай.", f"Both sides were divided by ${out.strip('()')}$. Look separately at the case where that is zero.")), (n(h), "one-lost", ("Хоёр дахь үржигдэхүүн бас тэг болж чадна.", "The second factor can be zero too.")), (ls(h, N), "power", (f"${N}$ нь зэргийн утга. Зэргийн илтгэгч нь хэд вэ?", f"${N}$ is the value of the power. What is the exponent?")), (ls(-h, -e), "sign")],
             (f"${out}({q}^x - {N}) = 0$. Иймд ${out.strip('()')} = 0$ эсвэл ${q}^x = {N}$. " + (f"Эхнийхээс $x = {h}$, хоёр дахиас $x = {e}$." if h else f"Хоёр дахиас $x = {e}$.") + " Хоёул тохирно.", f"${out}({q}^x - {N}) = 0$. So ${out.strip('()')} = 0$ or ${q}^x = {N}$. " + (f"The first gives $x = {h}$ and the second $x = {e}$." if h else f"The second gives $x = {e}$.") + " Both fit."),
             ("Бүгдийг нэг талд гаргаад ижил үржигдэхүүнийг хаалтын өмнө гаргаарай.", "Bring everything to one side and take out the factor that both terms share."),
             [f"Eq(({v}-({h}))*{q}**({v}), {N}*({v}-({h})))" for v in (h, e)])


@A.kind("figure", 2, [((2, -4), (-1, -2)), ((Q(-1, 2), -2), (2, -5)), ((1, 1), (Q(-1, 2), 3))])
def _(f, g):
    x1, x2, g0 = Q(-f[1]) / Q(f[0]), Q(1 - g[1]) / Q(g[0]), Q(-g[1]) / Q(g[0])
    assert x1.q == x2.q == 1 and x1 != x2
    return P("Зурагт $f$ ба $g$ шугаман функцийн графикийг үзүүлэв. $f(x) \\cdot g(x) = f(x)$ тэгшитгэлийн бүх шийдийг бичээрэй.", "The figure shows the graphs of two linear functions $f$ and $g$. Write all the solutions of the equation $f(x) \\cdot g(x) = f(x)$.",
             ls(x1, x2), [(n(x2), "lost", ("Хоёр талыг $f(x)$-д хуважээ. $f(x) = 0$ үед бас тэнцэнэ.", "Both sides were divided by $f(x)$. The equation also holds where $f(x) = 0$.")), (ls(x1, g0), "zero-of-g", ("$f(x) = 0$ ба $g(x) = 0$ үеийг авчээ. Гэтэл $g(x) = 0$ үед баруун тал тэг биш.", "This takes $f(x) = 0$ and $g(x) = 0$. But where $g(x) = 0$ the right side is not zero.")), (n(x1), "one-lost"), (ls(x1, -x2), "sign", ("Графикийн цэгийн $x$-ийг тэмдэгтэй нь дахин уншаарай.", "Read the $x$ of the point on the graph again, with its sign."))],
             (f"$f(x) \\cdot g(x) - f(x) = 0$, $f(x) \\cdot (g(x) - 1) = 0$. Графикаас $f(x) = 0$ нь $x = {x1}$ үед, $g(x) = 1$ нь $x = {x2}$ үед.", f"$f(x) \\cdot g(x) - f(x) = 0$, $f(x) \\cdot (g(x) - 1) = 0$. From the graph, $f(x) = 0$ at $x = {x1}$ and $g(x) = 1$ at $x = {x2}$."),
             ("Бүгдийг нэг талд гаргаад ерөнхий үржигдэхүүнийг хаалтын өмнө гаргаарай.", "Bring everything to one side and take out the common factor."),
             [f"Eq(({S(f[0])}*{t}+({S(f[1])}))*({S(g[0])}*{t}+({S(g[1])})), {S(f[0])}*{t}+({S(f[1])}))" for t in (f"({x1})", f"({x2})")],
             fig=plane(lines=[(*f, "f"), (*g, "g")]))


@A.kind("figure", 1, [(2, 5, 3.3), (3, 7, 4.6), (4, 4, 2.8)])
def _(a, b, d):
    assert d not in (a, b)
    p = {"A": (0, 0), "B": (d, 0), "C": (d + b, 0), "D": (d + b, d), "E": (d + b, d + a), "F": (d, d + a), "G": (0, d + a), "H": (0, d), "M": (d, d)}
    g = 0.55
    p |= {"t1": (d / 2, -g), "t2": (d + b / 2, -g), "t3": (-g, d / 2), "t4": (-g, d + a / 2)}
    fig = geo_fig(p, [polygon("A", "B", "M", "H", fill=True), polygon("M", "D", "E", "F", fill=True), polygon("A", "C", "E", "G"), seg("B", "F"), seg("H", "D"), note("t1", "x"), note("t2", b), note("t3", "x"), note("t4", a)], height=190)
    one = a == b
    return P("Зурагт том тэгш өнцөгтийг дөрвөн хэсэгт хуваажээ. Будсан хоёр хэсгийн талбайн нийлбэр нь будаагүй хоёр хэсгийн талбайн нийлбэртэй тэнцүү. $x$-ийн боломжит бүх утгыг бичээрэй. Зураг масштабгүй.", "In the figure a large rectangle is cut into four parts. The areas of the two shaded parts add up to the same number as the areas of the two unshaded parts. Write all the possible values of $x$. Not to scale.",
             ls(a, b), [(ls(-a, -b), "sign"), (n(a + b), "arith", ("Тэгшитгэлээс $x$-тэй гишүүний коэффициент гарчээ. Үржигдэхүүнд задалж дуусгаарай.", "That is the coefficient of the term with $x$. Go on and factor.")), (n(a * b), "halfway", ("Энэ нь баруун дээд хэсгийн талбай.", "That is the area of the upper right part.")), (n(max(a, b) if not one else Q(a, 2)), "arith" if one else "one-lost")],
             (f"$x^2 + {a*b} = {a}x + {b}x$, ${sf(1, -a-b, a*b)} = 0$, " + (f"$(x - {a})^2 = 0$, $x = {a}$." if one else f"$(x - {a})(x - {b}) = 0$, $x = {a}$ эсвэл $x = {b}$. Хоёул эерэг тул хоёул тохирно."), f"$x^2 + {a*b} = {a}x + {b}x$, ${sf(1, -a-b, a*b)} = 0$, " + (f"$(x - {a})^2 = 0$, $x = {a}$." if one else f"$(x - {a})(x - {b}) = 0$, $x = {a}$ or $x = {b}$. Both are positive, so both are possible.")),
             ("Дөрвөн хэсгийн талбайг бичээд тэнцүүлээрэй.", "Write the areas of the four parts and set the two sums equal."),
             [f"Eq({v}**2 + {a}*{b}, {a}*{v} + {b}*{v})" for v in {a, b}] + [f"Eq(expand((Symbol('x')-{a})*(Symbol('x')-{b}) - (Symbol('x')**2+{a*b}-{a+b}*Symbol('x'))), 0)"], fig=fig)


@A.kind("multi-step", 2, [(2, 2, 40), (-1, -2, -19), (5, 5, 100)])
def _(r1, d, last):
    R = list(range(r1, last + (1 if d > 0 else -1), d))
    assert R[-1] == last
    f = lambda r: f"(x {sg(-Q(r))})"
    N = len(R)
    s = sum(R)
    return P(f"${f(R[0])}{f(R[1])}{f(R[2])} \\cdots {f(last)} = 0$ тэгшитгэлийн зүүн талд хаалтын доторх тоо жигд өөрчлөгдөнө. Бүх шийдийн нийлбэрийг олоорой.", f"On the left side of ${f(R[0])}{f(R[1])}{f(R[2])} \\cdots {f(last)} = 0$ the numbers in the brackets change evenly. Find the sum of all the solutions.",
             n(s), [(n(-s), "sign", ("Хаалт бүрийг тэгтэй тэнцүүлээрэй. Шийдийн тэмдэг хаалтан дахь тэмдгийн эсрэг.", "Set every bracket equal to zero. The sign of a solution is the opposite of the sign in the bracket.")), (n(N), "halfway", ("Энэ нь шийдийн тоо, нийлбэр нь биш.", "That is the number of solutions, not their sum.")), (n(r1 + last), "halfway", ("Энэ нь эхний ба сүүлийн шийдийн нийлбэр.", "That is the sum of the first and last solutions only.")), (n(s - last), "arith")],
             (f"Шийдүүд: ${R[0]},\\ {R[1]},\\ {R[2]},\\ \\ldots,\\ {last}$. Энэ нь ${N}$ гишүүнтэй арифметик прогресс. Нийлбэр нь $\\frac{{{N} \\cdot ({R[0]} {sg(last)})}}{{2}} = {s}$.", f"The solutions are ${R[0]},\\ {R[1]},\\ {R[2]},\\ \\ldots,\\ {last}$, an arithmetic sequence with ${N}$ terms. Their sum is $\\frac{{{N} \\cdot ({R[0]} {sg(last)})}}{{2}} = {s}$."),
             ("Хаалт бүр нэг шийд өгнө. Шийдүүд ямар дараалал үүсгэх вэ?", "Every bracket gives one solution. What sequence do they form?"),
             [f"Eq({'+'.join(f'({r})' for r in R)}, {s})"])


@A.kind("multi-step", 2, [7, 10, Q(9, 2)])
def _(k):
    N = 2 * k - 1
    assert N > 1 and Q(N).q == 1
    assert sum(range(1, int(N) + 1)) == k * N
    N = int(N)
    return P(f"$1 + 2 + 3 + \\cdots + n$ нийлбэр сүүлийн нэмэгдэхүүн $n$-ээс ${rat(k)}$ дахин их. $1 + 2 + \\cdots + n = \\frac{{n(n + 1)}}{{2}}$ гэдгийг ашиглан $n$ натурал тоог олоорой.", f"The sum $1 + 2 + 3 + \\cdots + n$ is ${rat(k)}$ times its last term $n$. Use $1 + 2 + \\cdots + n = \\frac{{n(n + 1)}}{{2}}$ to find the natural number $n$.",
             n(N), [(ls(0, N), "condition", ("$n = 0$ тэгшитгэлд тохирох ч натурал тоо биш.", "$n = 0$ satisfies the equation but is not a natural number.")), (n(2 * k), "arith", ("$n + 1$-ийн утгыг хариу болгожээ. $1$-ийг хасаарай.", "That is the value of $n + 1$. Subtract $1$.")), (n(k - 1), "arith", ("Хуваарь $2$-ыг тооцоогүй байна.", "The denominator $2$ was left out.")), (n(2 * k + 1), "sign", ("$1$-ийг хасахын оронд нэмжээ.", "The $1$ was added instead of subtracted."))],
             (f"$\\frac{{n(n + 1)}}{{2}} = {rat(k)}n$, $n(n + 1) - {rat(2*k)}n = 0$, $n(n - {N}) = 0$. $n$ натурал тоо тул $n = {N}$.", f"$\\frac{{n(n + 1)}}{{2}} = {rat(k)}n$, $n(n + 1) - {rat(2*k)}n = 0$, $n(n - {N}) = 0$. Since $n$ is a natural number, $n = {N}$."),
             ("Тэгшитгэлийг зохиогоод бүх гишүүнийг нэг талд гаргаж, $n$-ийг хаалтын өмнө гаргаарай.", "Write the equation, bring all the terms to one side and take out $n$."),
             [f"Eq({'+'.join(map(str, range(1, N+1)))}, {S(k)}*{N})"])


CA = [("$ab = a$ бол $b = 1$.", "If $ab = a$, then $b = 1$.", 1,
       ("$ab - a = 0$, $a(b - 1) = 0$. Иймд $a = 0$ эсвэл $b = 1$. $a \\ne 0$ бол $b = 1$, харин $a = 0$ бол $b$ ямар ч тоо байж болно.", "$ab - a = 0$, $a(b - 1) = 0$. So $a = 0$ or $b = 1$. If $a \\ne 0$, then $b = 1$, but if $a = 0$, then $b$ can be any number."),
       ("Бүгдийг нэг талд гаргаад үржигдэхүүнд задлаарай.", "Bring everything to one side and factor."),
       [("$a = 0$, $b = 5$ үед $ab = a$ биелэх үү?", "Does $ab = a$ hold for $a = 0$, $b = 5$?"), ("$a = 2$ үед $b$ ямар байх вэ?", "What is $b$ when $a = 2$?")]),
      ("$ab = 0$ ба $a - b = 3$ бол $a = 3$ эсвэл $b = -3$.", "If $ab = 0$ and $a - b = 3$, then $a = 3$ or $b = -3$.", 0,
       ("$ab = 0$ тул $a = 0$ эсвэл $b = 0$. $a = 0$ бол $b = -3$, $b = 0$ бол $a = 3$. Өөр боломж байхгүй.", "Since $ab = 0$, $a = 0$ or $b = 0$. If $a = 0$, then $b = -3$, and if $b = 0$, then $a = 3$. There is no other case."),
       ("$a = 0$ ба $b = 0$ тохиолдлыг тусад нь үзээрэй.", "Look at the cases $a = 0$ and $b = 0$ separately."),
       [("Биелэхгүй жишээ олох гээд үзээрэй. $a$, $b$-гийн нэг нь заавал тэг.", "Try to find an example against it. One of $a$, $b$ must be zero."), ("$a = 3$, $b = 0$ жишээг шалгаарай.", "Check the example $a = 3$, $b = 0$.")]),
      ("$ab = 0$ ба $a + b = 5$ бол $a = b$.", "If $ab = 0$ and $a + b = 5$, then $a = b$.", 2,
       ("$a = b$ бол $a^2 = 0$ тул $a = b = 0$, гэтэл нийлбэр нь $5$ байх ёстой. Нөхцөлд тохирох хосууд нь зөвхөн $0$ ба $5$.", "If $a = b$, then $a^2 = 0$, so $a = b = 0$, but the sum must be $5$. The only pairs that fit are made of $0$ and $5$."),
       ("$ab = 0$ үед $a$, $b$-гийн дор хаяж нэг нь ямар тоо вэ?", "If $ab = 0$, what number is at least one of $a$, $b$?"),
       [("$a = 0$, $b = 5$ үед $a = b$ байна уу?", "Is $a = b$ when $a = 0$, $b = 5$?"), ("$a = b$ байх жишээ байна уу? Тэгвэл $a^2 = 0$ болно.", "Is there an example with $a = b$? Then $a^2 = 0$.")])]


@A.kind("explain", 2, [0, 1, 2])
def _(i):
    return claim(*CA[i])


@A.kind("figure", 2, [(1, 0, -6), (-1, 0, -12), (1, 1, -11)])
def _(m, b, c):
    # P(a, a^2 + c) on y = mx + b
    r = sp.solve(X ** 2 + c - m * X - b, X)
    assert len(r) == 2 and all(v.is_integer for v in r)
    al, be = sorted(r)
    line = lin(m, b, "a")
    other = sp.solve(X ** 2 + c + m * X - b, X)
    return P(f"$P(a,\\ a^2 {sg(c)})$ цэгийг зурагт байгаа $l$ шулууны хувьд тэгш хэмтэй хувиргахад цэг байрандаа үлдэв. $a$-гийн боломжит бүх утгыг бичээрэй.", f"The point $P(a,\\ a^2 {sg(c)})$ is reflected in the line $l$ of the figure and does not move. Write all the possible values of $a$.",
             ls(al, be), [(ls(*other), "sign", ("$l$ шулууны налалтын тэмдгийг дахин уншаарай.", "Read the sign of the slope of $l$ again.")), (n(be), "one-lost"), (n(al), "one-lost"), (n(b - c), "halfway")],
             (f"Тэгш хэмийн тэнхлэг дээр орших цэг л байрандаа үлдэнэ. Зургаас $l$ нь $y = {lin(m, b)}$ тул $a^2 {sg(c)} = {line}$, ${sf(1, -m, c-b, 'a')} = 0$. Эндээс $a = {al}$ эсвэл $a = {be}$.", f"Only a point on the line of reflection stays in place. In the figure $l$ is $y = {lin(m, b)}$, so $a^2 {sg(c)} = {line}$, ${sf(1, -m, c-b, 'a')} = 0$. So $a = {al}$ or $a = {be}$."),
             ("Шулууны хувьд тэгш хэмтэй хувиргахад ямар цэгүүд байрандаа үлддэг вэ?", "What points stay in place when a line reflects them?"),
             [f"Eq(({v})**2+({c}), ({m})*({v})+({b}))" for v in (al, be)], fig=plane(lines=[(m, b, "l")]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Квадрат язгуур гаргах", "Taking square roots"),
         ("Эхлээд квадратыг ганцааранг нь үлдээгээд, дараа нь хоёр тэмдэгтэй язгуур гаргана.", "First leave the square alone on one side, then take the root with both signs."),
         ("$(x - h)^2 = c$ хэлбэрт шилжих тэгшитгэлийг дүрс, график, бодит нөхцөлөөс зохиож бодох.", "Find and solve equations of the form $(x - h)^2 = c$ in figures, graphs and real situations."),
         ("$(x - h)^2 = c$, $c \\ge 0$ бол $x = h \\pm \\sqrt{c}$. Хоёр шийд $h$-аас ижил зайд байна.", "If $(x - h)^2 = c$ with $c \\ge 0$, then $x = h \\pm \\sqrt{c}$. The two solutions are equally far from $h$."))


@B.kind("figure", 1, [((2, 1), -3, 25), ((-1, 5), 2, 25), ((3, -1), -3, 7)])
def _(A_, y0, R2):
    h, k = A_
    d = abs(k - y0)
    c = R2 - d * d
    r = math.isqrt(R2)
    R_ = str(r) if r * r == R2 else f"\\sqrt{{{R2}}}"
    w = math.isqrt(c)
    whole = w * w == c
    ans = ls(h - w, h + w) if whole else f"${h} \\pm \\sqrt{{{c}}}$"
    wr = [(ls(h - r, h + r) if whole else f"${h} \\pm \\sqrt{{{R2}}}$", "leg", ("$A$ цэгээс шулуун хүртэлх босоо зайг тооцоогүй байна.", "The vertical distance from $A$ to the line was left out.")),
          (n(h + w) if whole else f"${h} + \\sqrt{{{c}}}$", "one-lost"),
          (ls(-w, w) if whole else f"$\\pm \\sqrt{{{c}}}$", "halfway", ("Энэ нь $x$-ийн $A$-аас зөрөх хэмжээ. $A$-гийн $x$ координатыг нэмээрэй.", "That is how far $x$ is from the $x$ of $A$. Add the $x$-coordinate of $A$.")),
          (f"${h} \\pm \\sqrt{{{R2 + d*d}}}$", "sign", ("Босоо зайн квадратыг хасахын оронд нэмжээ.", "The square of the vertical distance was added instead of subtracted."))]
    return P(f"Зурагт байгаа $l$ шулууны зарим цэг $A$ цэгээс яг ${R_}$ нэгж зайд байна. Эдгээр цэгийн $x$ координатыг бүгдийг нь бичээрэй.", f"Some points of the line $l$ in the figure are exactly ${R_}$ units from the point $A$. Write the $x$-coordinates of all of them.",
             ans, wr,
             (f"$A{pt(h, k)}$, шулуун нь $y = {y0}$, босоо зай ${d}$. $(x {sg(-h)})^2 + {d}^2 = {R2}$, $(x {sg(-h)})^2 = {c}$, " + (f"$x {sg(-h)} = \\pm {w}$. Иймд $x = {h-w}$ эсвэл $x = {h+w}$." if whole else f"$x = {h} \\pm \\sqrt{{{c}}}$."),
              f"$A{pt(h, k)}$, the line is $y = {y0}$, the vertical distance is ${d}$. $(x {sg(-h)})^2 + {d}^2 = {R2}$, $(x {sg(-h)})^2 = {c}$, " + (f"$x {sg(-h)} = \\pm {w}$. So $x = {h-w}$ or $x = {h+w}$." if whole else f"$x = {h} \\pm \\sqrt{{{c}}}$.")),
             ("Шулуун дээрх цэгийг $x$-ээр тэмдэглээд зайн томьёог бичээрэй.", "Call the $x$ of the point on the line $x$ and write the distance formula."),
             [f"Eq(({h}+{e}*sqrt({c})-({h}))**2 + ({y0}-({k}))**2, {R2})" for e in (1, -1)],
             fig=plane(lines=[(0, y0, "l")], points=[(h, k, "A")]))


@B.kind("modelling", 2, [(1, 12, 25), (1, 15, 36), (Q(1, 4), 20, 16)])
def _(a, T, h):
    r = sp.sqrt(Q(h) / Q(a))
    assert r.is_integer and r < T and 50 <= a * T * T <= 250
    t1, t2 = T - r, T + r
    f = f"h = {co(a)}({T} - t)^2"
    div = f"$({T} - t)^2 = {r*r}$" if a != 1 else f"$({T} - t)^2 = {h}$"
    return P(f"Савны ёроолын нүхээр ус гоожиж байна. Гоожиж эхэлснээс хойш $t$ минутын дараах усны гүн ${f}$ см. Томьёо сав хоосортол хүчинтэй. Хэдэн минутын дараа ус ${h}$ см гүн байх вэ?", f"Water runs out through a hole in the bottom of a tank. The depth of the water $t$ minutes after the start is ${f}$ cm. The formula holds until the tank is empty. After how many minutes is the water ${h}$ cm deep?",
             u(t1, "минут", "minutes"), [((f"${t1}$ ба ${t2}$ минут", f"${t1}$ and ${t2}$ minutes"), "condition", ("Хоёр дахь агшинд сав аль хэдийн хоосон байна. Сав хэзээ хоосорсныг олоорой.", "By the second moment the tank is already empty. Find when it becomes empty.")), (u(t2, "минут", "minutes"), "condition", ("Сав үүнээс өмнө хоосорсон.", "The tank was empty before that.")), (u(r, "минут", "minutes"), "halfway", (f"Энэ нь ${T} - t$-ийн утга.", f"That is the value of ${T} - t$.")), (u(T, "минут", "minutes"), "halfway", ("Энэ үед сав хоосон.", "At that moment the tank is empty."))],
             (f"{div}, ${T} - t = \\pm {r}$, $t = {t1}$ эсвэл $t = {t2}$. Сав $t = {T}$ үед хоосорсон тул зөвхөн $t = {t1}$ тохирно.", f"{div}, ${T} - t = \\pm {r}$, $t = {t1}$ or $t = {t2}$. The tank is empty at $t = {T}$, so only $t = {t1}$ fits."),
             ("Хоёр шийд гарна. Сав хэдэн минутад хоосрохыг шалгаарай.", "There are two solutions. Check when the tank becomes empty."),
             [f"Eq({S(a)}*({T}-{t1})**2, {h})", f"{t1} < {T}", f"{t2} > {T}"])


@B.kind("modelling", 2, [(2000, 1280, 2), (1800, 800, 5), (900, 625, 6)])
def _(N1, N2, d):
    g = math.gcd(N1, N2)
    p, q = math.isqrt(N1 // g), math.isqrt(N2 // g)
    assert p * p * g == N1 and q * q * g == N2
    x = Q(q * d, p - q)
    neg = Q(-q * d, p + q)
    assert x.is_integer and N1 * x ** 2 == N2 * (x + d) ** 2
    U = lambda v: u(v, "см", "cm")
    return P(f"Шалыг ${N1}$ ширхэг квадрат хавтангаар зайгүй бүрж болно. Тал нь ${d}$ см-ээр илүү урт квадрат хавтан авбал мөн энэ шаланд ${N2}$ ширхэг орно. Жижиг хавтангийн тал хэдэн см вэ?", f"A floor can be covered without gaps by ${N1}$ square tiles. With square tiles whose sides are ${d}$ cm longer, ${N2}$ tiles cover the same floor. How many centimetres is the side of a small tile?",
             U(x), [(U(x + d), "halfway", ("Энэ нь том хавтангийн тал.", "That is the side of a large tile.")), (U(Q(N2 * d, N1 - N2)), "not-squared", ("Хавтангийн тоог талтай нь урвуу пропорционал гэж үзжээ. Талбай нь талын квадрат.", "The number of tiles was taken as inversely proportional to the side. The area is the square of the side.")), (U(p), "halfway", ("Энэ нь тэгшитгэлийг хялбарчлахад гарах тоо, хавтангийн тал биш.", "That number appears when the equation is simplified. It is not the side of a tile.")), (U(q * d), "arith")],
             (f"Шалны талбай ижил: ${N1}x^2 = {N2}(x + {d})^2$. ${g}$-д хуваавал ${p*p}x^2 = {q*q}(x + {d})^2$, ${p}x = \\pm {q}(x + {d})$. Сөрөг шийд тохирохгүй тул ${p}x = {q}x + {q*d}$, $x = {x}$.", f"The floor has the same area: ${N1}x^2 = {N2}(x + {d})^2$. Divide by ${g}$: ${p*p}x^2 = {q*q}(x + {d})^2$, ${p}x = \\pm {q}(x + {d})$. The negative solution does not fit, so ${p}x = {q}x + {q*d}$, $x = {x}$."),
             ("Шалны талбайг хоёр янзаар бичээд ерөнхий хуваагчид нь хуваана. Хоёр тал бүтэн квадрат болно.", "Write the area of the floor in two ways and divide by the common factor. Both sides become perfect squares."),
             [f"Eq({N1}*{x}**2, {N2}*({x}+{d})**2)", f"{S(neg)} < 0"])


@B.kind("find-the-mistake", 1, [(2, 1, 5), (3, -2, 4), (5, 4, 3)])
def _(a, h, q):
    c = a * q * q
    s = f"x {sg(-h)}"
    T = table(["Алхам", "Бичсэн нь"], [["$1$", f"${a}({s})^2 = {c}$"], ["$2$", f"${a}({s}) = \\pm\\sqrt{{{c}}}$"]])
    T2 = table(["Step", "Written"], [["$1$", f"${a}({s})^2 = {c}$"], ["$2$", f"${a}({s}) = \\pm\\sqrt{{{c}}}$"]])
    return P(f"Номин тэгшитгэл бодож эхлээд $2$-р алхамд алджээ.{T}Тэгшитгэлийн зөв шийдүүдийг бичээрэй.", f"Nomin began to solve an equation and made a mistake in step $2$.{T2}Write the correct solutions of the equation.",
             ls(h - q, h + q), [(n(h + q), "one-lost"), (ls(-h - q, -h + q), "sign", ("Хаалтан доторх тооны тэмдгийг буруу шилжүүлжээ.", "The number in the bracket was moved with the wrong sign.")), (ls(h - q * q, h + q * q), "root", (f"{DT[a]} хуваасан ч квадрат язгуур гаргаагүй байна.", f"The division by ${a}$ is done, but the square root was not taken.")), (ls(-q, q), "halfway", (f"Энэ нь ${s}$-ийн утгууд.", f"Those are the values of ${s}$."))],
             (f"Язгуур гаргахын өмнө {DT[a]} хуваана: $({s})^2 = {q*q}$, ${s} = \\pm {q}$. Иймд $x = {h-q}$ эсвэл $x = {h+q}$. Номин ${a}$ тоо квадратын гадна байхад нь язгуур гаргажээ.", f"Divide by ${a}$ before taking the root: $({s})^2 = {q*q}$, ${s} = \\pm {q}$. So $x = {h-q}$ or $x = {h+q}$. Nomin took the root while the ${a}$ still stood outside the square."),
             (f"${a}$ квадратын дотор байна уу, гадна байна уу?", f"Is the ${a}$ inside the square or outside it?"),
             [f"Eq({a}*({v}-({h}))**2, {c})" for v in (h - q, h + q)])


@B.kind("reverse", 2, [(-5, "neg", 0), (6, "pos", 0), (3, "gt", -1)])
def _(h, mode, m):
    c = (h - m) ** 2 - 1
    s = f"x {sg(-h)}"
    con = {"neg": ("хоёр шийд хоёулаа сөрөг", "both solutions are negative"), "pos": ("хоёр шийд хоёулаа эерэг", "both solutions are positive"), "gt": (f"хоёр шийд хоёулаа ${m}$-ээс их", f"both solutions are greater than ${m}$")}[mode]
    d = abs(h - m)
    return P(f"$c$ бүхэл тоо, $({s})^2 = c$ тэгшитгэл хоёр өөр шийдтэй бөгөөд {con[0]}. $c$-гийн хамгийн их утгыг олоорой.", f"$c$ is a whole number, the equation $({s})^2 = c$ has two different solutions, and {con[1]}. Find the greatest possible value of $c$.",
             n(c), [(n(c + 1), "boundary", (f"Энэ утгад нэг шийд яг ${m}$ болно.", f"For this value one solution is exactly ${m}$.")), (n(d - 1), "not-squared", ("Энэ нь $\\sqrt{c}$-гийн хамгийн их бүхэл утга. Асуулт $c$-г асууж байна, $\\sqrt{c}$ бүхэл байх албагүй.", "That is the greatest whole value of $\\sqrt{c}$. The question asks for $c$, and $\\sqrt{c}$ need not be a whole number.")), (n((d - 1) ** 2), "whole-root", ("$\\sqrt{c}$ бүхэл байх албагүй. Үүнээс их $c$ бий.", "$\\sqrt{c}$ need not be a whole number. There is a greater $c$.")), (n(d), "not-squared", ("Энэ нь хязгаар хүртэлх зай. $\\sqrt{c}$ түүнээс бага байна, $c$-г олохын тулд квадрат зэрэгт дэвшүүлнэ.", "That is the distance to the limit. $\\sqrt{c}$ is less than it, and squaring gives the bound for $c$."))],
             (f"$x = {h} \\pm \\sqrt{{c}}$. Нөхцөл биелэхийн тулд $\\sqrt{{c}}$ нь ${h}$ ба ${m}$ хоёрын хоорондох зайнаас бага байна: $\\sqrt{{c}} < {d}$, $c < {d*d}$. Иймд хамгийн их бүхэл $c = {c}$.", f"$x = {h} \\pm \\sqrt{{c}}$. The condition holds when $\\sqrt{{c}}$ is less than the distance between ${h}$ and ${m}$: $\\sqrt{{c}} < {d}$, $c < {d*d}$. So the greatest whole number is $c = {c}$."),
             (f"Шийдүүд $x = {h}$ цэгээс ижил зайд байна. Тэр цэгээс хязгаар хүртэл хэр зайтай вэ?", f"The solutions are equally far from the point $x = {h}$. How far is that point from the limit?"),
             [(f"{h}+sqrt({c}) < 0" if mode == "neg" else f"{h}-sqrt({c}) > {m}"), (f"{h}+sqrt({c+1}) >= 0" if mode == "neg" else f"{h}-sqrt({c+1}) <= {m}")])


@B.kind("figure", 2, [(1, -4, 1, 16, 2, -3), (-2, -3, Q(1, 2), 13, 0, -1), (2, 5, -1, -13, 3, 4)])
def _(h, k, a, y, px, py):
    assert V(a, h, k)(px) == py
    r2 = Q(y - k) / Q(a)
    L = rt(4 * r2)
    H = rt(r2)
    tall = curve(V(a, h, k), (-6, 6), (-6, 6), n=120)
    return P(f"$y = {y}$ шулуун зурагт байгаа параболыг $A$, $B$ цэгт огтолно. Энэ хоёр цэг зурагт багтаагүй. $AB$ хэрчмийн яг уртыг хураангуй язгуур хэлбэрээр бичээрэй.", f"The line $y = {y}$ meets the parabola in the figure at $A$ and $B$. These two points lie outside the picture. Write the exact length of the segment $AB$ in simplest radical form.",
             f"${L}$", [(f"${H}$", "halfway", ("Энэ нь тэнхлэгээс нэг цэг хүртэлх зай. $AB$ нь хоёр дахин урт.", "That is the distance from the axis to one point. $AB$ is twice as long.")), (n(2 * r2), "root", ("Квадрат язгуур гаргаагүй байна.", "The square root was not taken.")), (f"${rt(abs(4*Q(y)/Q(a)))}$", "vertex", ("Оройн өндрийг тооцоогүй байна.", "The height of the vertex was left out.")), (f"${rt(4*abs(y-k)) if a not in (1, -1) else rt(abs(y-k)*16)}$", "arith", ("$a$-гийн утга ба зайг хоёр дахин ихэсгэх алхмаа дахин шалгаарай.", "Check the value of $a$ and the step where the distance is doubled."))],
             (f"Орой ${pt(h, k)}$, ${pt(px, py)}$ цэгээр $a = {rat(a)}$: $y = {co(a)}(x {sg(-h)})^2 {sg(k)}$. $y = {y}$ үед $(x {sg(-h)})^2 = {r2}$, $x = {h} \\pm {H}$. Иймд $AB = 2 \\cdot {H} = {L}$.", f"The vertex is ${pt(h, k)}$ and the point ${pt(px, py)}$ gives $a = {rat(a)}$: $y = {co(a)}(x {sg(-h)})^2 {sg(k)}$. For $y = {y}$, $(x {sg(-h)})^2 = {r2}$, $x = {h} \\pm {H}$. So $AB = 2 \\cdot {H} = {L}$."),
             ("Орой ба өөр нэг торны цэгээр параболын оройн хэлбэрийг бичээрэй.", "Use the vertex and one more grid point to write the vertex form of the parabola."),
             [f"Eq({S(a)}*(sqrt({r2}))**2+({k}), {y})", f"Eq(2*sqrt({r2}), sqrt({4*r2}))", f"Eq({S(a)}*({px}-({h}))**2+({k}), {py})"], fig=plane(paths=tall))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Бүтэн квадрат ялгах", "Completing the square"),
         ("Дунд коэффициентийг хагаслаад, дараа нь квадрат зэрэгт дэвшүүлнэ. Нэмсэн тоогоо хоёр талд нэмнэ.", "Halve the middle coefficient, then square it. Add the number to both sides."),
         ("Бүтэн квадрат ялгах аргыг тэгш хэм, дүрс, графиктай холбож хэрэглэх.", "Use completing the square together with symmetry, figures and graphs."),
         ("$x^2 + bx + \\left(\\frac{b}{2}\\right)^2 = \\left(x + \\frac{b}{2}\\right)^2$. $x^2$-ын коэффициент эхлээд $1$ байх ёстой.", "$x^2 + bx + \\left(\\frac{b}{2}\\right)^2 = \\left(x + \\frac{b}{2}\\right)^2$. The coefficient of $x^2$ must first be $1$."))


@C.kind("stripped-drill", 1, [(1, ("$b$-тэй", "$b$ itself"), "b"), (3, ("$3b$-тэй", "$3b$"), "3b"), (-2, ("$-2b$-тэй", "$-2b$"), "-2b")])
def _(k, w, t):
    b = 4 * k
    return P(f"$b \\ne 0$. $x^2 + bx$ илэрхийллийг бүтэн квадрат болгохын тулд нэмэх тоо нь {w[0]} тэнцүү. $b$-г олоорой.", f"$b \\ne 0$. The number that must be added to $x^2 + bx$ to make a perfect square is equal to {w[1]}. Find $b$.",
             n(b), [(n(2 * k), "halved-once", ("$\\frac{b^2}{2}$ гэж авчээ. Эхлээд хагаслаад, дараа нь квадрат зэрэгт дэвшүүлнэ.", "This uses $\\frac{b^2}{2}$. Halve first, then square.")), (n(k), "not-halved", ("$b^2$ гэж авчээ. $b$-г эхлээд хагасална.", "This uses $b^2$. The number $b$ is halved first.")), (n(4 * k * k), "halfway", ("Энэ нь нэмэх тоо, $b$ биш.", "That is the number to be added, not $b$.")), (n(-b), "sign", ("$b$-гийн тэмдгийг шалгаарай.", "Check the sign of $b$."))],
             (f"Нэмэх тоо $\\left(\\frac{{b}}{{2}}\\right)^2 = \\frac{{b^2}}{{4}}$. $\\frac{{b^2}}{{4}} = {t}$, $b^2 = {co(4*k)}b$, $b(b {sg(-4*k)}) = 0$. $b \\ne 0$ тул $b = {b}$.", f"The number to be added is $\\left(\\frac{{b}}{{2}}\\right)^2 = \\frac{{b^2}}{{4}}$. $\\frac{{b^2}}{{4}} = {t}$, $b^2 = {co(4*k)}b$, $b(b {sg(-4*k)}) = 0$. Since $b \\ne 0$, $b = {b}$."),
             ("Нэмэх тоог $b$-ээр илэрхийлээд тэгшитгэл зохиогоорой.", "Express the number to be added in terms of $b$ and write an equation."),
             [f"Eq((Rational({b},2))**2, {k}*({b}))", f"Eq(expand((Symbol('x')+Rational({b},2))**2 - Symbol('x')**2 - ({b})*Symbol('x')), {k*b})"])


@C.kind("figure", 2, [(1, 7, 40), (3, 13, 119), (2, 8, 36)])
def _(p, q, S_):
    m, d = Q(p + q, 2), Q(q - p, 2)
    M2 = S_ + d * d
    r = math.isqrt(int(M2))
    whole = r * r == M2
    M = str(r) if whole else rt(M2)
    x = f"{r - m}" if whole else f"{M} - {m}"
    assert math.sqrt(M2) > m
    xd = 3.0
    w, h = 7.0 + xd - 1, 3.6
    fig = geo_fig({"A": (0, 0), "B": (w, 0), "C": (w, h), "D": (0, h)}, [polygon("A", "B", "C", "D", fill=True), seg("A", "B", f"x + {q}"), seg("B", "C", f"x + {p}")], height=160)
    return P(f"Зурагт байгаа тэгш өнцөгтийн талбай ${S_}$. $m$ нь хоёр талын уртын дундаж. Талуудыг $m$-ээр илэрхийлж, $x$-ийн яг утгыг олоорой. Зураг масштабгүй.", f"The rectangle in the figure has area ${S_}$. Let $m$ be the mean of the lengths of its two sides. Write the sides in terms of $m$ and find the exact value of $x$. Not to scale.",
             f"${x}$", [(f"${M}$", "halfway", ("Энэ нь $m$-ийн утга. $x$-ийг олоорой.", "That is the value of $m$. Go on to $x$.")), (f"$-{r+m}$" if whole else f"$-{M} - {m}$", "condition", ("Энэ утгад талын урт сөрөг болно.", "For this value the sides would be negative.")), (f"${rat(M2 - m)}$", "root", (f"$m^2$-аас ${m}$ тоог шууд хасчээ. Эхлээд язгуур гаргаарай.", f"The number ${m}$ was subtracted from $m^2$. Take the root first.")), (f"${r + int(d)}$" if whole else f"${M} + {d}$", "halfway", ("Энэ нь тэгш өнцөгтийн урт тал.", "That is the longer side of the rectangle."))],
             (f"$m = x + {m}$, талууд нь $m - {d}$ ба $m + {d}$. $(m - {d})(m + {d}) = {S_}$, $m^2 - {d*d} = {S_}$, $m^2 = {M2}$. $m > 0$ тул $m = {M}$, $x = {M} - {m}" + (f" = {r-m}$." if whole else "$."), f"$m = x + {m}$, and the sides are $m - {d}$ and $m + {d}$. $(m - {d})(m + {d}) = {S_}$, $m^2 - {d*d} = {S_}$, $m^2 = {M2}$. Since $m > 0$, $m = {M}$ and $x = {M} - {m}" + (f" = {r-m}$." if whole else "$.")),
             ("Талууд нь дунджаасаа адил хэмжээгээр зөрнө. Үржвэр нь квадратуудын ялгавар болно.", "The sides differ from the mean by the same amount. Their product is a difference of squares."),
             [f"Eq(expand((sqrt({M2})-{m}+{p})*(sqrt({M2})-{m}+{q})), {S_})", f"sqrt({M2}) > {m}"], fig=fig)


@C.kind("figure", 2, [(1, -5, 1), (-2, -3, Q(1, 2)), (2, 3, -1)])
def _(h, k, a):
    c = Q(-k) / Q(a)
    assert c > 0 and rt(c) == f"\\sqrt{{{c}}}"
    dx = 1 if Q(a).q == 1 else 2
    A2 = f"{co(a)}(x {sg(-h)})^2 {sg(k)}"
    return P("Зурагт байгаа параболын $x$ тэнхлэгтэй огтлолцох цэгүүд торны цэг биш. Тэдгээрийн $x$ координатын яг утгыг бичээрэй.", "The points where the parabola in the figure crosses the $x$-axis are not grid points. Write the exact values of their $x$-coordinates.",
             f"${h} \\pm \\sqrt{{{c}}}$", [(f"${-h} \\pm \\sqrt{{{c}}}$", "sign", ("Оройн $x$ координатыг тэмдэгтэй нь дахин уншаарай.", "Read the $x$-coordinate of the vertex again, with its sign.")), (ls(h - c, h + c), "root", ("Квадрат язгуур гаргаагүй байна.", "The square root was not taken.")), (f"${h} + \\sqrt{{{c}}}$", "one-lost"), (f"$\\pm \\sqrt{{{c}}}$", "halfway", ("Энэ нь тэнхлэгээс хэмжсэн зай. Оройн $x$-ийг нэмээрэй.", "That is measured from the axis. Add the $x$ of the vertex."))],
             (f"Орой ${pt(h, k)}$, түүнээс $x$ чиглэлд ${dx}$ нэгж холдоход $y$-ийн өөрчлөлт ${rat(Q(a)*dx*dx)}$ тул $a = {rat(a)}$. ${A2} = 0$, $(x {sg(-h)})^2 = {c}$, $x = {h} \\pm \\sqrt{{{c}}}$.", f"The vertex is ${pt(h, k)}$. At ${dx}$ across from it $y$ has changed by ${rat(Q(a)*dx*dx)}$, so $a = {rat(a)}$. ${A2} = 0$, $(x {sg(-h)})^2 = {c}$, $x = {h} \\pm \\sqrt{{{c}}}$."),
             ("Оройн хэлбэрийг графикаас бичээд тэгтэй тэнцүүлээрэй.", "Write the vertex form from the graph and set it equal to zero."),
             [f"Eq({S(a)}*({h}+{e}*sqrt({c})-({h}))**2+({k}), 0)" for e in (1, -1)], fig=plane(paths=curve(V(a, h, k), (-6, 6), (-6, 6), n=120)))


@C.kind("find-the-mistake", 2, [(3, 12, 15), (2, -12, 14), (4, 8, 12)])
def _(a, b, c):
    p, q = b // a, c // a
    r = math.isqrt((p // 2) ** 2 + q)
    assert r * r == (p // 2) ** 2 + q
    h = -p // 2
    bad = c + (p // 2) ** 2
    l1, l2 = f"{sf(a, b, 0)} = {c}", f"{sf(1, p, 0)} = {c}"
    l3 = f"(x {sg(-h)})^2 = {bad}"
    mk = lambda A_, B_: table([A_, B_], [["$1$", f"${l1}$"], ["$2$", f"${l2}$"], ["$3$", f"${l3}$"]])
    return P(f"Ганаа бүтэн квадрат ялгаж эхлэв.{mk('Алхам', 'Бичсэн нь')}Нэг алхам буруу. Эхний тэгшитгэлийн зөв шийдүүдийг бичээрэй.", f"Ganaa began to complete the square.{mk('Step', 'Written')}One step is wrong. Write the correct solutions of the first equation.",
             ls(h - r, h + r), [(f"${h} \\pm {rt(bad)}$" if math.isqrt(bad) ** 2 != bad else ls(h - math.isqrt(bad), h + math.isqrt(bad)), "copied", ("Энэ нь Ганаагийн буруу мөрөөс гарна. $2$-р алхмыг шалгаарай.", "That follows from Ganaa's wrong line. Check step $2$.")), (ls(-h - r, -h + r), "sign"), (n(h + r), "one-lost"), (ls(h - r * r, h + r * r), "root", ("Квадрат язгуур гаргаагүй байна.", "The square root was not taken."))],
             (f"$2$-р алхамд баруун талыг {DT[a]} хуваагаагүй. Зөв нь ${sf(1, p, 0)} = {q}$. Хоёр талд ${(p//2)**2}$ нэмбэл $(x {sg(-h)})^2 = {r*r}$, $x {sg(-h)} = \\pm {r}$. Иймд $x = {h-r}$ эсвэл $x = {h+r}$.", f"In step $2$ the right side was not divided by ${a}$. It should be ${sf(1, p, 0)} = {q}$. Add ${(p//2)**2}$ to both sides: $(x {sg(-h)})^2 = {r*r}$, $x {sg(-h)} = \\pm {r}$. So $x = {h-r}$ or $x = {h+r}$."),
             ("Мөр бүрийг өмнөхтэй нь харьцуулаарай. Хоёр талд ижил үйлдэл хийсэн үү?", "Compare every line with the one before. Was the same done to both sides?"),
             [f"Eq({a}*({v})**2+({b})*({v}), {c})" for v in (h - r, h + r)])


@C.kind("reverse", 2, [(3, 5, 1), (2, -7, 4), (5, 3, -1)])
def _(a, b, c):
    D = b * b - 4 * a * c
    s = lin(2 * a, b)
    return P(f"${sf(a, b, c)} = 0$ тэгшитгэлийн хоёр талыг {W(4 * a, 'ins')} үржүүлээд бүтэн квадрат ялгавал бутархай гарахгүй: $({s})^2 = r$. $r$ тоог олоорой.", f"If both sides of ${sf(a, b, c)} = 0$ are multiplied by ${4*a}$ and the square is completed, no fractions appear: $({s})^2 = r$. Find the number $r$.",
             n(D), [(n(-4 * a * c), "one-side", (f"${b*b}$ тоог хоёр талд нэмэх ёстой.", f"The number ${b*b}$ must be added to both sides.")), (n(b * b + 4 * a * c), "sign", ("Сул гишүүнийг нөгөө талд гаргахад тэмдэг нь солигдоно.", "The constant changes its sign when it goes to the other side.")), (n(b * b - c), "not-multiplied", ("Сул гишүүнийг үржүүлэхээ мартжээ.", "The constant was not multiplied.")), (n(b * b), "arith", ("Сул гишүүн үлдсэн. Түүнийг баруун талд гаргаарай.", "The constant is still missing. Move it to the right side."))],
             (f"${sf(4*a*a, 4*a*b, 4*a*c)} = 0$, ${sf(4*a*a, 4*a*b, 0)} = {-4*a*c}$. Хоёр талд ${b*b}$ нэмбэл $({s})^2 = {-4*a*c} + {b*b} = {D}$.", f"${sf(4*a*a, 4*a*b, 4*a*c)} = 0$, ${sf(4*a*a, 4*a*b, 0)} = {-4*a*c}$. Add ${b*b}$ to both sides: $({s})^2 = {-4*a*c} + {b*b} = {D}$."),
             (f"$({s})^2$ хаалтыг нээгээд үржүүлсэн тэгшитгэлтэй жишээрэй.", f"Open $({s})^2$ and compare it with the multiplied equation."),
             [f"Eq(expand(({2*a}*Symbol('x')+({b}))**2 - {D} - {4*a}*({a}*Symbol('x')**2+({b})*Symbol('x')+({c}))), 0)"])


@C.kind("reverse", 3, [(1, 57), (-3, 40), (6, 94)])
def _(b, m):
    o = -b - m
    t = f"{m}^2 {'-' if b < 0 else '+'} " + (str(m) if abs(b) == 1 else f"{abs(b)} \\cdot {m}")
    return P(f"${sf(1, b, 0)} = {t}$ тэгшитгэлийн бүх шийдийг их тооцоогүйгээр олоорой.", f"Find all the solutions of ${sf(1, b, 0)} = {t}$ without long calculations.",
             ls(m, o), [(n(m), "one-lost", ("Нэг шийд нь илт. Парабол тэгш хэмтэй тул нөгөө талд бас нэг шийд бий.", "One solution is plain. A parabola is symmetric, so there is another on the other side.")), (ls(m, -m), "centre", ("Тэгш хэмийн төв тэг биш. $x^2 + bx$-ийн тэнхлэг $x = -\\frac{b}{2}$.", "The centre of symmetry is not zero. The axis of $x^2 + bx$ is $x = -\\frac{b}{2}$.")), (ls(m, b - m), "sign", ("Хоёр шийдийн нийлбэрийн тэмдгийг шалгаарай.", "Check the sign of the sum of the two solutions.")), (ls(-m, -o), "sign")],
             (f"$x = {m}$ илт тохирно. Бүтэн квадрат ялгавал $\\left(x {sg(Q(b, 2))}\\right)^2 = \\left({m} {sg(Q(b, 2))}\\right)^2$, иймд шийдүүд $x = {rat(Q(-b, 2))}$ тэнхлэгийн хоёр талд ижил зайд байна. Нийлбэр нь ${-b}$, нөгөө шийд нь ${-b} - {m} = {o}$.", f"$x = {m}$ plainly fits. Completing the square gives $\\left(x {sg(Q(b, 2))}\\right)^2 = \\left({m} {sg(Q(b, 2))}\\right)^2$, so the solutions are equally far from the axis $x = {rat(Q(-b, 2))}$. Their sum is ${-b}$ and the other one is ${-b} - {m} = {o}$."),
             ("Нэг шийдийг шууд харж болно. Бүтэн квадрат ялгаад нөгөөг нь тэгш хэмээр олоорой.", "One solution can be seen at once. Complete the square and find the other by symmetry."),
             [f"Eq(({v})**2+({b})*({v}), {m}**2+({b})*{m})" for v in (m, o)])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Квадрат тэгшитгэлийн томьёо", "The quadratic formula"),
         ("Эхлээд бүх гишүүнийг нэг талд гаргаж, $a$, $b$, $c$-г тэмдэгтэй нь бичнэ.", "First bring all the terms to one side and write $a$, $b$, $c$ with their signs."),
         ("Томьёогоор яг шийд олж, томьёоны хэсэг бүр юу хэлж байгааг ашиглах.", "Find exact solutions with the formula and use what each part of it says."),
         ("$x = \\frac{-b \\pm \\sqrt{D}}{2a}$, $D = b^2 - 4ac$. Хоёр шийд $-\\frac{b}{2a}$-аас тэнцүү зайд байна.", "$x = \\frac{-b \\pm \\sqrt{D}}{2a}$, $D = b^2 - 4ac$. The two solutions are equally far from $-\\frac{b}{2a}$."))


@D.kind("find-the-mistake", 1, [(3, -5, 2), (2, 1, 6), (5, -9, 2)])
def _(a, b, c):
    DD = b * b + 4 * a * c
    r = math.isqrt(DD)
    assert r * r == DD
    s1, s2 = Q(-b - r, 2 * a), Q(-b + r, 2 * a)
    return P(f"Тэмүүлэн ${sf(a, b, 0)} = {c}$ тэгшитгэлийг томьёогоор бодохдоо $a = {a}$, $b = {b}$, $c = {c}$ гэж авчээ. Энэ гурвын нэг нь буруу. Зөв шийдүүдийг бичээрэй.", f"To solve ${sf(a, b, 0)} = {c}$ with the formula, Temuulen took $a = {a}$, $b = {b}$, $c = {c}$. One of the three is wrong. Write the correct solutions.",
             ls(s1, s2), [(ls(-s1, -s2), "sign", ("Томьёо $-b$-ээр эхэлнэ. $b$-гийн тэмдгийг шалгаарай.", "The formula begins with $-b$. Check the sign of $b$.")), (ls(2 * a * s1, 2 * a * s2), "not-divided", ("Хүртвэрийг $2a$-д хуваагаагүй байна.", "The numerator was not divided by $2a$.")), (ls(2 * s1, 2 * s2), "not-divided", ("Хүртвэрийг $a$-д хуважээ. $2a$-д хуваах ёстой.", "The numerator was divided by $a$. It must be divided by $2a$.")), (n(max(s1, s2)), "one-lost")],
             (f"${sf(a, b, -c)} = 0$ тул $c = {-c}$. $D = {par(b)}^2 - 4 \\cdot {a} \\cdot ({-c}) = {DD}$, $x = \\frac{{{-b} \\pm {r}}}{{{2*a}}}$. Иймд $x = {rat(s1)}$ эсвэл $x = {rat(s2)}$.", f"${sf(a, b, -c)} = 0$, so $c = {-c}$. $D = {par(b)}^2 - 4 \\cdot {a} \\cdot ({-c}) = {DD}$, $x = \\frac{{{-b} \\pm {r}}}{{{2*a}}}$. So $x = {rat(s1)}$ or $x = {rat(s2)}$."),
             ("Томьёо хэрэглэхэд тэгшитгэлийн баруун тал ямар байх ёстой вэ?", "What must stand on the right side before the formula is used?"),
             [f"Eq({a}*({S(v)})**2+({b})*({S(v)}), {c})" for v in (s1, s2)])


@D.kind("reverse", 2, [(1, 36, 7), (1, 49, -3), (2, 100, 4)])
def _(a, DD, s):
    r = math.isqrt(DD)
    d = Q(r, a)
    assert r * r == DD and d.q == 1
    A2 = f"{co(a)}x^2 + bx + c = 0"
    ask = [(-a * (s + o), a * s * o) for o in (s - d, s + d)]
    return P(f"${A2}$ тэгшитгэлийн дискриминант ${DD}$, нэг шийд нь ${s}$. Нөгөө шийд нь ямар тоо байж болох вэ? Боломжит бүх утгыг бичээрэй.", f"The discriminant of ${A2}$ is ${DD}$ and one solution is ${s}$. What can the other solution be? Write all the possible values.",
             ls(s - d, s + d), [(n(s - d), "one-lost", ("Өгсөн шийд хоёр шийдийн их нь ч, бага нь ч байж болно.", "The given solution may be the greater or the smaller of the two.")), (n(s + d), "one-lost", ("Өгсөн шийд хоёр шийдийн их нь ч, бага нь ч байж болно.", "The given solution may be the greater or the smaller of the two.")), (ls(s - Q(d, 2), s + Q(d, 2)), "half", ("$\\frac{\\sqrt{D}}{2a}$ нь нэг шийдээс тэнхлэг хүртэлх зай. Хоёр шийдийн хоорондох зай хоёр дахин их.", "$\\frac{\\sqrt{D}}{2a}$ is the distance from one solution to the axis. The two solutions are twice as far apart.")), (ls(s - DD, s + DD), "root", ("Дискриминантаас язгуур гаргаагүй байна.", "The root of the discriminant was not taken."))],
             (f"Томьёогоор хоёр шийдийн зөрүү $\\frac{{\\sqrt{{D}}}}{{a}} = {f'{r}' if a == 1 else F(r, a) + f' = {d}'}$. Иймд нөгөө шийд ${s} - {d} = {s-d}$ эсвэл ${s} + {d} = {s+d}$.", f"By the formula the two solutions differ by $\\frac{{\\sqrt{{D}}}}{{a}} = {f'{r}' if a == 1 else F(r, a) + f' = {d}'}$. So the other one is ${s} - {d} = {s-d}$ or ${s} + {d} = {s+d}$."),
             ("$\\frac{-b + \\sqrt{D}}{2a}$ ба $\\frac{-b - \\sqrt{D}}{2a}$ хоёрын зөрүүг олоорой.", "Find the difference between $\\frac{-b + \\sqrt{D}}{2a}$ and $\\frac{-b - \\sqrt{D}}{2a}$."),
             [f"Eq(({b})**2 - 4*{a}*({c}), {DD})" for b, c in ask] + [f"Eq({a}*({s})**2+({b})*({s})+({c}), 0)" for b, c in ask])


@D.kind("figure", 2, [("diff", 3, "side"), ("sum", 6, "side"), ("diff", 2, "diag")])
def _(mode, k, want):
    fig = geo_fig({"A": (0, 0), "B": (3, 0), "C": (3, 3), "D": (0, 3)}, [polygon("A", "B", "C", "D"), seg("A", "C")], show="ABCD", height=150)
    if mode == "diff":
        s, d = k + k * sp.sqrt(2), 2 * k + k * sp.sqrt(2)
        st = (f"Квадратын диагональ $AC$ талаасаа ${k}$ см-ээр урт.", f"The diagonal $AC$ of the square is ${k}$ cm longer than its side.")
        T = {"side": f"{k} + {k}\\sqrt{{2}}", "diag": f"{2*k} + {k}\\sqrt{{2}}"}
        eq, D_ = f"(x + {k})^2 = 2x^2", 8 * k * k
        std, root = sf(1, -2 * k, -k * k), f"{2*k} \\pm {rt(D_)}"
        lost = [(f"${k} - {k}\\sqrt{{2}}$", "condition", ("Энэ тоо сөрөг тул урт байж чадахгүй.", "That number is negative and cannot be a length.")), (f"${k} + {rt(D_)}$", "not-divided", ("Хүртвэрийн хоёр гишүүнийг хоёуланг нь $2$-т хуваана.", "Both terms of the numerator are divided by $2$."))]
    else:
        s, d = -k + k * sp.sqrt(2), 2 * k - k * sp.sqrt(2)
        st = (f"Квадратын тал ба диагональ $AC$-ийн уртын нийлбэр ${k}$ см.", f"The side and the diagonal $AC$ of the square are ${k}$ cm long together.")
        T = {"side": f"{k}\\sqrt{{2}} - {k}", "diag": f"{2*k} - {k}\\sqrt{{2}}"}
        eq, D_ = f"({k} - x)^2 = 2x^2", 8 * k * k
        std, root = sf(1, 2 * k, -k * k), f"-{2*k} \\pm {rt(D_)}"
        lost = [(f"$-{k} - {k}\\sqrt{{2}}$", "condition", ("Энэ тоо сөрөг тул урт байж чадахгүй.", "That number is negative and cannot be a length.")), (f"${rt(D_)} - {k}$", "not-divided", ("Хүртвэрийн хоёр гишүүнийг хоёуланг нь $2$-т хуваана.", "Both terms of the numerator are divided by $2$."))]
    other = "diag" if want == "side" else "side"
    q = {"side": ("Квадратын талын", "of the side"), "diag": ("Диагоналийн", "of the diagonal")}[want]
    oth = {"side": ("Энэ нь квадратын тал. Диагоналийг асуужээ.", "That is the side. The diagonal is asked for."), "diag": ("Энэ нь диагональ. Талыг асуужээ.", "That is the diagonal. The side is asked for.")}[other]
    v = s if want == "side" else d
    sgn = "+" if mode == "diff" else "-"
    fin = (f" Диагональ нь $x + {k} = {T['diag']}$ см.", f" The diagonal is $x + {k} = {T['diag']}$ cm.") if want == "diag" else ("", "")
    return P(f"{st[0]} {q[0]} яг уртыг олоорой.", f"{st[1]} Find the exact length {q[1]}.",
             u(T[want], "см", "cm"), [(u(T[other], "см", "cm"), "halfway", oth), *[((f"{t} см", f"{t} cm"), g, w) for t, g, w in lost], (u(k, "см", "cm"), "arith")],
             (f"Талыг $x$ гэвэл Пифагорын теоремоор ${eq}$, ${std} = 0$. $D = {D_}$, $x = \\frac{{{root}}}{{2}}$. $x > 0$ тул $x = {T['side']}$.{fin[0]}", f"Let the side be $x$. By the Pythagorean theorem ${eq}$, ${std} = 0$. $D = {D_}$, $x = \\frac{{{root}}}{{2}}$. Since $x > 0$, $x = {T['side']}$.{fin[1]}"),
             ("Талыг $x$ гэж тэмдэглээд диагоналийг $x$-ээр илэрхийлж, Пифагорын теорем бичээрэй.", "Call the side $x$, express the diagonal in terms of $x$ and use the Pythagorean theorem."),
             [f"Eq(expand(({d})**2), expand(2*({s})**2))", f"Eq(simplify(({d}) {'-' if mode == 'diff' else '+'} ({s})), {k})", f"({s}) > 0"], fig=fig)


@D.kind("figure", 3, [1, 2, 4])
def _(m):
    x = (m + math.sqrt(m * m + 4)) / 2
    D_ = m * m + 4
    even = m % 2 == 0
    ans = f"{m//2} + {rt(D_//4)}" if even else F(f"{m} + \\sqrt{{{D_}}}", 2)
    neg = f"{m//2} - {rt(D_//4)}" if even else F(f"{m} - \\sqrt{{{D_}}}", 2)
    p = {"A": (0, 0), "B": (x, 0), "C": (x, 1), "D": (0, 1), "E": (m, 0), "F": (m, 1)}
    g = 0.17 if m == 1 else 0.22 if m == 2 else 0.35
    p |= {"t1": (x / 2, 1 + g), "t2": (-g, 0.5)}
    o = [polygon("E", "B", "C", "F", fill=True), polygon("A", "B", "C", "D"), note("t1", "x"), note("t2", "1")]
    for i in range(1, m + 1):
        p[f"a{i}"], p[f"b{i}"] = (i, 0), (i, 1)
        o.append(seg(f"a{i}", f"b{i}", dashed=True))
    fig = geo_fig(p, o, height={1: 180, 2: 150, 4: 110}[m])
    sq = ("нэг квадратыг", "one square with side $1$ is cut off") if m == 1 else (f"${m}$ ширхэг квадратыг", f"${m}$ squares with side $1$ are cut off")
    s0 = "x - 1" if m == 1 else f"x - {m}"
    return P(f"Зурагт талууд нь $1$ ба $x$ тэгш өнцөгт байна. Түүнээс тал нь $1$ байх {sq[0]} тайрч авбал үлдсэн будсан тэгш өнцөгтийн урт ба богино талын харьцаа анхныхтай тэнцүү. $x$-ийн яг утгыг олоорой.", f"The rectangle in the figure has sides $1$ and $x$. When {sq[1]}, the shaded rectangle that is left has the same ratio of long side to short side as the whole one. Find the exact value of $x$.",
             f"${ans}$", [(f"${neg}$", "condition", ("Энэ тоо сөрөг тул урт байж чадахгүй.", "That number is negative and cannot be a length.")), (f"${m} + \\sqrt{{{D_}}}$" if not even else f"${m} + {rt(D_)}$", "not-divided", ("Хүртвэрийг $2$-т хуваагаагүй байна.", "The numerator was not divided by $2$.")), (n(m + 1), "equal", ("Энэ үед үлдсэн хэсэг нь квадрат болно.", "Then the part that is left would be a square.")), (n(m + Q(1, 2)), "arith", ("Харьцааг шалгаарай: үлдсэн хэсгийн урт тал $1$.", "Check the ratio: the long side of the part that is left is $1$."))],
             (f"Үлдсэн тэгш өнцөгтийн урт тал $1$, богино тал ${s0}$. $\\frac{{x}}{{1}} = \\frac{{1}}{{{s0}}}$, ${sf(1, -m, -1)} = 0$. $D = {D_}$ бөгөөд $x > 0$ тул $x = {ans}$.", f"The long side of the part that is left is $1$ and the short side is ${s0}$. $\\frac{{x}}{{1}} = \\frac{{1}}{{{s0}}}$, ${sf(1, -m, -1)} = 0$. $D = {D_}$ and $x > 0$, so $x = {ans}$."),
             ("Үлдсэн хэсгийн урт тал аль нь вэ? Хоёр харьцааг тэнцүүлээрэй.", "What is the long side of the part that is left? Set the two ratios equal."),
             [f"Eq(simplify((({m}+sqrt({D_}))/2)*((({m}+sqrt({D_}))/2)-{m})), 1)", f"(({m}+sqrt({D_}))/2) > {m}", f"(({m}+sqrt({D_}))/2) < {m+1}"], fig=fig)


@D.kind("multi-step", 3, [(2, 2), (4, 2), (1, 3)])
def _(p, q):
    DD = p * p + 4 * q
    even = p % 2 == 0
    ans = f"{p//2} + {rt(DD//4)}" if even else F(f"{p} + \\sqrt{{{DD}}}", 2)
    neg = f"{p//2} - {rt(DD//4)}" if even else F(f"{p} - \\sqrt{{{DD}}}", 2)
    t = lambda k, mn: ("" if k == 1 else f"{k} \\cdot ") + mn
    rec = f"a_n = {t(p, 'a_{n-1}')} + {t(q, 'a_{n-2}')}"
    return P(f"Геометр прогрессын бүх гишүүн эерэг. $n \\ge 3$ үед ${rec}$. Прогрессын хуваарийн яг утгыг олоорой.", f"All the terms of a geometric sequence are positive. For $n \\ge 3$ we have ${rec}$. Find the exact value of its common ratio.",
             f"${ans}$", [(f"${neg}$", "condition", ("Энэ тоо сөрөг. Тэгвэл гишүүдийн тэмдэг ээлжлэн солигдоно.", "That number is negative. The signs of the terms would then alternate.")), (n(p + q), "equal-terms", ("Өмнөх хоёр гишүүнийг тэнцүү гэж үзжээ.", "This takes the two terms before as equal.")), (f"${p} + {rt(DD)}$", "not-divided", ("Хүртвэрийг $2$-т хуваагаагүй байна.", "The numerator was not divided by $2$.")), (n(Q(p, 2)), "halfway", ("Томьёоны язгуурт хэсгийг орхижээ.", "The root part of the formula was left out."))],
             (f"Хуваарийг $r$ гэвэл $a_{{n-1}} = a_{{n-2}} \\cdot r$, $a_n = a_{{n-2}} \\cdot r^2$. $a_{{n-2}}$-т хуваавал $r^2 = {lin(p, q, 'r')}$, ${sf(1, -p, -q, 'r')} = 0$. $D = {DD}$ ба $r > 0$ тул $r = {ans}$.", f"With ratio $r$ we have $a_{{n-1}} = a_{{n-2}} \\cdot r$ and $a_n = a_{{n-2}} \\cdot r^2$. Dividing by $a_{{n-2}}$ gives $r^2 = {lin(p, q, 'r')}$, ${sf(1, -p, -q, 'r')} = 0$. $D = {DD}$ and $r > 0$, so $r = {ans}$."),
             ("Гурван дараалсан гишүүнийг эхнийх нь ба $r$-ээр илэрхийлээрэй.", "Express three consecutive terms by the first of them and the ratio $r$."),
             [f"Eq(expand((({p}+sqrt({DD}))/2)**2), expand({p}*({p}+sqrt({DD}))/2+{q}))", f"({p}-sqrt({DD}))/2 < 0"])


@D.kind("reverse", 3, [(2, -5, 3, 1), (3, 4, -2, 1), (4, -6, 1, 2)])
def _(p, q, k, d):
    # solutions multiplied by k/d
    t = Q(k, d)
    if d == 1:
        eq = f"ax^2 {'+' if k > 0 else '-'} {abs(k)}bx + {k*k}c = 0"
        sub = f"x = {k}t"
        div, fac = f"${k*k}$", f"{k*k}(at^2 + bt + c) = 0"
    else:
        eq = f"{d*d}ax^2 + {d}bx + c = 0"
        sub = f"{d}x = t"
        div, fac = "", "at^2 + bt + c = 0"
    r = [t * p, t * q]
    return P(f"$ax^2 + bx + c = 0$ тэгшитгэлийн шийдүүд ${p}$ ба ${q}$. ${eq}$ тэгшитгэлийн бүх шийдийг бичээрэй.", f"The solutions of $ax^2 + bx + c = 0$ are ${p}$ and ${q}$. Write all the solutions of ${eq}$.",
             ls(*r), [(ls(p / t, q / t), "inverse", ("Шийдүүдийг урвуу тийш өөрчилжээ. Олсон тоогоо шинэ тэгшитгэлд орлуулж шалгаарай.", "The solutions were changed the other way. Put your numbers into the new equation.")), (ls(p, q), "copied", ("Коэффициентүүд өөрчлөгдсөн тул шийд ч өөрчлөгдөнө.", "The coefficients have changed, so the solutions change too.")), (ls(t * t * p, t * t * q), "squared", ("Шийдийг нэг тоогоор хоёр удаа өөрчилжээ. Нэг удаа л өөрчилнө.", "The solutions were changed twice by the same number. Once is enough.")), (ls(-r[0], -r[1]), "sign")],
             (f"${sub}$ гэж орлуулбал ${fac}$. Иймд $t = {p}$ эсвэл $t = {q}$. Эндээс $x = {rat(r[0])}$ эсвэл $x = {rat(r[1])}$.", f"With ${sub}$ the equation becomes ${fac}$. So $t = {p}$ or $t = {q}$, and $x = {rat(r[0])}$ or $x = {rat(r[1])}$."),
             ("Анхны тэгшитгэлийн үл мэдэгдэгчийг ямар тоогоор үржүүлбэл шинэ тэгшитгэлийнх гарах вэ?", "By what number must the unknown of the first equation be multiplied to give the new one?"),
             [f"Eq({'1' if d == 1 else d*d}*({S(v)})**2+({k if d == 1 else d})*({-(p+q)})*({S(v)})+({k*k if d == 1 else 1})*({p*q}), 0)" for v in r])


# ---------------------------------------------------------------- E
EE = Part("E", 2, ("Дискриминант", "The discriminant"),
          ("Дискриминант шийдийг олохгүйгээр тоог нь хэлнэ. Асуултад хариулахад шийд өөрөө хэрэгтэй эсэхийг бодоорой.", "The discriminant tells the number of solutions without finding them. Ask yourself whether the solutions themselves are needed."),
          ("Дискриминантын тэмдгээр шийдийн тоог тогтоож, дүрс, график, параметрийн бодлогод хэрэглэх.", "Use the sign of the discriminant to count solutions in problems with figures, graphs and parameters."),
          ("$D > 0$: хоёр бодит шийд. $D = 0$: нэг. $D < 0$: бодит шийдгүй.", "$D > 0$: two real solutions. $D = 0$: one. $D < 0$: no real solution."))


@EE.kind("figure", 2, [([(4, 3), (-2, 3), (3, 4), (-4, 4), (1, -5)],), ([(2, 1), (-3, 2), (-1, 1), (5, 5), (0, 4)],), ([(-5, 6), (0, -3), (4, 5), (-4, 3), (2, 2)],)])
def _(V_):
    L = "KLMNP"
    DD = {c: b * b - 4 * c_ for c, (b, c_) in zip(L, V_)}
    pick = lambda f: "$" + ",\\ ".join(c for c in L if f(DD[c])) + "$"
    ans = pick(lambda d: d < 0)
    first = next(c for c in L if DD[c] < 0)
    swp = "$" + ",\\ ".join(c for c, (b, c_) in zip(L, V_) if c_ > 0) + "$"
    return P("Зурагт цэг бүр нэг тэгшитгэлийг төлөөлнө: $(b,\\ c)$ цэгт $x^2 + bx + c = 0$ тэгшитгэл харгалзана. Бодит шийдгүй тэгшитгэлүүдийн цэгийн үсгийг таслалаар тусгаарлан бичээрэй.", "In the figure every point stands for an equation: the point $(b,\\ c)$ for $x^2 + bx + c = 0$. Write the letters of the points whose equations have no real solution, separated by commas.",
             ans, [(pick(lambda d: d <= 0), "zero", ("$D = 0$ үед нэг бодит шийд бий.", "When $D = 0$ there is one real solution.")), (pick(lambda d: d > 0), "opposite", ("Эдгээр нь хоёр бодит шийдтэй.", "These have two real solutions.")), (swp, "sign-of-c", ("$c > 0$ байх нь хангалтгүй. $b^2$-ыг $4c$-тэй жишээрэй.", "It is not enough that $c > 0$. Compare $b^2$ with $4c$.")), (f"${first}$", "incomplete", ("Бусад цэгүүдийг ч шалгаарай.", "Check the other points too.")), ("$" + ",\\ ".join(L) + "$", "arith")],
             ("$D = b^2 - 4c$: " + ", ".join(f"${c}$: ${DD[c]}$" for c in L) + f". $D < 0$ байх цэгүүд: {ans}.", "$D = b^2 - 4c$: " + ", ".join(f"${c}$: ${DD[c]}$" for c in L) + f". $D < 0$ for {ans}."),
             ("Цэг бүрийн хувьд $b^2$ ба $4c$-г жишээрэй. Хэвтээ тэнхлэг нь $b$.", "For every point compare $b^2$ with $4c$. The horizontal axis is $b$."),
             [f"({b})**2-4*({c_}) {'<' if DD[c] < 0 else '>='} 0" for c, (b, c_) in zip(L, V_)], fig=plane(points=[(*p, c) for c, p in zip(L, V_)], xLabel="b", yLabel="c"))


RTS = [("ax^2 - 2cx + b = 0", 2, "4c^2 - 4ab", "$c^2 = a^2 + b^2$ ба $a^2 + b^2 \\ge 2ab > ab$ тул $D > 0$.", "Since $c^2 = a^2 + b^2$ and $a^2 + b^2 \\ge 2ab > ab$, we have $D > 0$.", "4*(a**2+b**2)-4*a*b", 1),
       ("(a + b)x^2 + 2cx + a + b = 0", 0, "4c^2 - 4(a + b)^2", "$c^2 = a^2 + b^2$ тул $D = -8ab < 0$.", "Since $c^2 = a^2 + b^2$, $D = -8ab < 0$.", "4*(a**2+b**2)-4*(a+b)**2", -1),
       ("(c + b)x^2 + 2ax + c - b = 0", 1, "4a^2 - 4(c + b)(c - b)", "$(c + b)(c - b) = c^2 - b^2 = a^2$ тул $D = 0$.", "Since $(c + b)(c - b) = c^2 - b^2 = a^2$, $D = 0$.", "4*a**2-4*((a**2+b**2)-b**2)", 0)]


@EE.kind("figure", 3, [0, 1, 2])
def _(i):
    eq, k, d, mn, en, e, s = RTS[i]
    E_ = sp.sympify(e)
    a, b = sp.symbols("a b")
    for p, q in ((1, 1), (3, 4), (5, 12), (1, 9), (7, 7)):
        assert sp.sign(E_.subs({a: p, b: q})) == s
    fig = geo_fig({"C": (0, 0), "A": (5, 0), "B": (0, 3), "la": (-0.4, 1.5), "lb": (2.5, -0.45), "lc": (2.75, 1.95)}, [polygon("A", "B", "C"), ang("C", "A", "B", right=True), note("la", "a"), note("lb", "b"), note("lc", "c")], height=150)
    fb = {0: ("Пифагорын теоремоор $c^2$-ыг орлуулаад $D$-ийн тэмдгийг дахин тодорхойлоорой.", "Replace $c^2$ by the Pythagorean theorem and find the sign of $D$ again.")}
    wr = [(n(v), "sign-of-D", fb[0]) for v in (0, 1, 2) if v != k] + [(n(3), "too-many", ("Квадрат тэгшитгэл хоёроос олон шийдгүй.", "A quadratic equation has at most two solutions."))]
    chk = {0: ["Eq(expand(4*(Symbol('a')**2+Symbol('b')**2)-4*Symbol('a')*Symbol('b') - (4*(Symbol('a')-Symbol('b')/2)**2+3*Symbol('b')**2)), 0)", "4*25-4*12 > 0"], 1: ["Eq(expand(4*(Symbol('a')**2+Symbol('b')**2)-4*(Symbol('a')+Symbol('b'))**2), -8*Symbol('a')*Symbol('b'))"], 2: ["Eq(expand(4*Symbol('a')**2-4*(Symbol('a')**2+Symbol('b')**2-Symbol('b')**2)), 0)"]}[i]
    return P(f"Зурагт тэгш өнцөгт гурвалжны талуудыг $a$, $b$, $c$ гэж тэмдэглэв. ${eq}$ тэгшитгэл хэдэн өөр бодит шийдтэй вэ? Тоог бичээрэй.", f"The sides of the right triangle in the figure are $a$, $b$ and $c$. How many different real solutions does the equation ${eq}$ have? Write the number.",
             n(k), wr, (f"$D = {d}$. {mn} Иймд бодит шийдийн тоо ${k}$.", f"$D = {d}$. {en} So the number of real solutions is ${k}$."),
             ("Дискриминантыг бичээд, $a$, $b$, $c$-г холбох теоремыг ашиглаарай.", "Write the discriminant and use the theorem that connects $a$, $b$ and $c$."), chk, fig=fig)


@EE.kind("figure", 2, [(1, -1, 5, "none"), (-1, -2, 3, "two"), (Q(1, 2), -4, 2, "none")])
def _(a, p, q, mode):
    f = lambda t: float(a) * (t - p) * (t - q)
    N = q - p - 1
    ks = [k for k in range(-60, 60) if (f(k) < 0 if mode == "none" else f(k) > 0)]
    assert len(ks) == N
    w = {"none": ("бодит шийдгүй", "no real solution"), "two": ("хоёр өөр бодит шийдтэй", "two different real solutions")}[mode]
    sg_ = "<" if mode == "none" else ">"
    fb1 = ("Графикийн $k$ тэнхлэгийг огтлох хоёр цэгт $D = 0$, шийд нь нэг. Тэднийг тоолохгүй.", "At the two points where the graph crosses the $k$-axis $D = 0$ and there is one solution. They do not count.")
    return P(f"Квадрат тэгшитгэлийн коэффициентүүд $k$ тооноос хамаарна. Зурагт дискриминант $D$ нь $k$-гаас хэрхэн хамаарахыг үзүүлэв. $k$-гийн хэдэн бүхэл утгад тэгшитгэл {w[0]} вэ?", f"The coefficients of a quadratic equation depend on a number $k$. The figure shows how its discriminant $D$ depends on $k$. For how many integers $k$ does the equation have {w[1]}?",
             n(N), [(n(N + 2), "boundary", fb1), (n(N + 1), "boundary", ("Хоёр захын бүхэл тоог хоёуланг нь хасна.", "Both end values must be left out.")), (n(2), "crossings", ("Энэ нь $D = 0$ байх $k$-гийн тоо.", "That is the number of $k$ with $D = 0$.")), (n(N - 1), "arith", ("Тэгийг тоолсон эсэхээ шалгаарай.", "Check whether you counted zero."))],
             (f"$D {sg_} 0$ байх хэрэгтэй. Графикаас ${p} < k < {q}$. Энэ завсарт ${p+1}$, $\\ldots$, ${q-1}$ гэсэн ${N}$ бүхэл тоо байна.", f"We need $D {sg_} 0$. From the graph, ${p} < k < {q}$. This interval contains the ${N}$ integers ${p+1}$, $\\ldots$, ${q-1}$."),
             ("Дискриминант ямар тэмдэгтэй байх ёстой вэ? Тэр хэсгийг графикаас олоорой.", "What sign must the discriminant have? Find that part of the graph."),
             [f"Eq({q}-({p})-1, {N})", f"{S(a)}*({p+1}-({p}))*({p+1}-({q})) {sg_} 0", f"Eq({S(a)}*({p}-({p})), 0)"],
             fig=plane(x=(-6, 6), y=(-10, 10), yStep=2, paths=curve(f, (-6, 6), (-10, 10), n=120), xLabel="k", yLabel="D"))


@EE.kind("modelling", 3, [30, 20, 50])
def _(S_):
    p = next(v for v in range(1, 200) if v * v >= 16 * S_)
    assert (p - 1) ** 2 < 16 * S_ < p * p
    r = math.isqrt(S_)
    whole = min(2 * (d + S_ // d) for d in range(1, S_ + 1) if S_ % d == 0)
    U = lambda v: u(v, "см", "cm")
    return P(f"Тэгш өнцөгтийн талбай ${S_}$ см², периметр нь $P$ см бөгөөд $P$ бүхэл тоо. Талууд нь бүхэл байх албагүй. $P$-гийн хамгийн бага утгыг олоорой.", f"A rectangle has area ${S_}$ cm² and perimeter $P$ cm, where $P$ is a whole number. Its sides need not be whole numbers. Find the least possible $P$.",
             U(p), [(U(p - 1), "rounded-down", ("Ийм периметрт дискриминант сөрөг гарна.", "For this perimeter the discriminant is negative.")), (U(whole), "whole-sides", ("Энэ нь талууд бүхэл үеийн хамгийн бага периметр. Талууд бүхэл байх албагүй.", "That is the least perimeter with whole-number sides. The sides need not be whole.")), (U(math.isqrt(4 * S_) + 1), "half", ("Энэ нь периметрийн хагаст тавих хязгаар.", "That is the bound for half of the perimeter.")), (U(4 * r), "rounded-down", ("Квадратын талыг доош нь бүхэлчилжээ. Талбай хүрэхгүй.", "The side of the square was rounded down. The area is too small."))],
             (f"Нэг тал $x$ бол нөгөө нь $\\frac{{P}}{{2}} - x$: $x^2 - \\frac{{P}}{{2}}x + {S_} = 0$. Шийдтэй байхын тулд $D = \\frac{{P^2}}{{4}} - {4*S_} \\ge 0$, $P^2 \\ge {16*S_}$. ${p-1}^2 = {(p-1)**2}$, ${p}^2 = {p*p}$ тул хамгийн бага нь $P = {p}$.", f"If one side is $x$, the other is $\\frac{{P}}{{2}} - x$: $x^2 - \\frac{{P}}{{2}}x + {S_} = 0$. For a solution we need $D = \\frac{{P^2}}{{4}} - {4*S_} \\ge 0$, $P^2 \\ge {16*S_}$. As ${p-1}^2 = {(p-1)**2}$ and ${p}^2 = {p*p}$, the least is $P = {p}$."),
             ("Нэг талыг $x$ гээд талбайн тэгшитгэл зохионо. Тэр тэгшитгэл хэзээ шийдтэй вэ?", "Call one side $x$ and write the equation for the area. When does it have a solution?"),
             [f"Rational({p*p},4)-{4*S_} >= 0", f"Rational({(p-1)**2},4)-{4*S_} < 0"])


@EE.kind("multi-step", 3, [(2, 5, 1, 7, 14), (-1, 0, -1, 3, 8), (10, 6, 2, 6, 1)])
def _(k, y1, p, q, y2):
    h, d = Q(p + q, 2), Q(q - p, 2)
    r2 = Q(y2 - k, y1 - k)
    r = sp.sqrt(r2)
    D_ = d * r
    assert r.is_rational and h.q == 1
    T = lambda A_, B_, one, two: table([A_, B_], [[f"$f(x) = {k}$", one], [f"$f(x) = {y1}$", two]])
    return P(f"$f$ квадрат функц.{T('Тэгшитгэл', 'Бодит шийд', 'яг нэг', f'${p}$ ба ${q}$')}$f(x) = {y2}$ тэгшитгэлийн бүх шийдийг бичээрэй.", f"$f$ is a quadratic function.{T('Equation', 'Real solutions', 'exactly one', f'${p}$ and ${q}$')}Write all the solutions of the equation $f(x) = {y2}$.",
             ls(h - D_, h + D_), [(ls(h - d * r2, h + d * r2), "not-rooted", ("Өндрийн зөрүү өссөнтэй ижил харьцаагаар зайг ихэсгэжээ. Өндөр нь зайн квадратаас хамаарна.", "The distance was increased in the same ratio as the height. The height depends on the square of the distance.")), (ls(p - (y2 - y1), q + (y2 - y1)) if y2 > y1 else ls(p - (y1 - y2), q + (y1 - y2)), "linear", ("Өндрийн зөрүүг $x$ дээр шууд нэмжээ.", "The difference of heights was added directly to $x$.")), (n(h + D_), "one-lost"), (n(h), "halfway", ("Энэ нь оройн $x$ координат.", "That is the $x$-coordinate of the vertex."))],
             (f"$f(x) = {k}$ нэг шийдтэй тул оройн $y$ нь ${k}$, харин $x$ нь ${p}$, ${q}$ хоёрын дунд: ${h}$. $f(x) = a(x {sg(-h)})^2 {sg(k)}$, $f({q}) = {y1}$ тул $a = {rat(Q(y1-k)/d**2)}$. $f(x) = {y2}$ үед $(x {sg(-h)})^2 = {rat(D_**2)}$, $x = {h-D_}$ эсвэл $x = {h+D_}$.", f"$f(x) = {k}$ has one solution, so the $y$ of the vertex is ${k}$, and its $x$ is halfway between ${p}$ and ${q}$: ${h}$. $f(x) = a(x {sg(-h)})^2 {sg(k)}$, and $f({q}) = {y1}$ gives $a = {rat(Q(y1-k)/d**2)}$. For $f(x) = {y2}$, $(x {sg(-h)})^2 = {rat(D_**2)}$, so $x = {h-D_}$ or $x = {h+D_}$."),
             ("Хэвтээ шулуун параболтой ганц ерөнхий цэгтэй бол тэр цэг параболын юу вэ?", "If a horizontal line meets a parabola at one point only, what point of the parabola is it?"),
             [f"Eq({S(Q(y1-k)/d**2)}*(({v})-({h}))**2+({k}), {y2})" for v in (h - D_, h + D_)] + [f"Eq({S(Q(y1-k)/d**2)}*(({p})-({h}))**2+({k}), {y1})"])


CE = [("$a \\ne 0$ бөгөөд $ax^2 + bx + c = 0$ тэгшитгэл бодит шийдгүй бол $ax^2 + bx - c = 0$ тэгшитгэл хоёр бодит шийдтэй.", "If $a \\ne 0$ and $ax^2 + bx + c = 0$ has no real solution, then $ax^2 + bx - c = 0$ has two real solutions.", 0,
       ("Эхний тэгшитгэлд $b^2 - 4ac < 0$ тул $4ac > b^2 \\ge 0$. Хоёр дахийн дискриминант $b^2 + 4ac > 0$.", "For the first equation $b^2 - 4ac < 0$, so $4ac > b^2 \\ge 0$. The discriminant of the second is $b^2 + 4ac > 0$."),
       ("Хоёр дискриминантыг зэрэгцүүлж бичээд $4ac$-гийн тэмдгийг олоорой.", "Write the two discriminants side by side and find the sign of $4ac$."),
       [("Эсрэг жишээ олох гээд үзээрэй. $4ac$ ямар тэмдэгтэй вэ?", "Try to find an example against it. What is the sign of $4ac$?"), ("$x^2 + 1 = 0$ ба $x^2 - 1 = 0$ хосыг шалгаарай.", "Check the pair $x^2 + 1 = 0$ and $x^2 - 1 = 0$.")]),
      ("$x^2 + bx + c = 0$ хоёр бодит шийдтэй бол $x^2 + bx + c + 1 = 0$ бас хоёр бодит шийдтэй.", "If $x^2 + bx + c = 0$ has two real solutions, then $x^2 + bx + c + 1 = 0$ has two real solutions too.", 1,
       ("Дискриминант $4$-өөр багасна. $x^2 - 9 = 0$ ба $x^2 - 8 = 0$ хоёул хоёр шийдтэй, харин $x^2 - 1 = 0$ хоёр шийдтэй, $x^2 = 0$ ганц шийдтэй.", "The discriminant falls by $4$. Both $x^2 - 9 = 0$ and $x^2 - 8 = 0$ have two solutions, but $x^2 - 1 = 0$ has two while $x^2 = 0$ has only one."),
       ("Сул гишүүн $1$-ээр нэмэгдэхэд дискриминант хэрхэн өөрчлөгдөх вэ?", "How does the discriminant change when the constant grows by $1$?"),
       [("$x^2 - 1 = 0$ тэгшитгэлээс эхэлж шалгаарай.", "Start from the equation $x^2 - 1 = 0$."), ("$x^2 - 9 = 0$ тэгшитгэлээс эхэлж шалгаарай.", "Start from the equation $x^2 - 9 = 0$.")]),
      ("$c < 0$ бөгөөд $x^2 + bx + c = 0$ тэгшитгэл бодит шийдгүй.", "$c < 0$ and the equation $x^2 + bx + c = 0$ has no real solution.", 2,
       ("$c < 0$ бол $-4c > 0$, $b^2 \\ge 0$ тул $D = b^2 - 4c > 0$. Ийм тэгшитгэл үргэлж хоёр бодит шийдтэй.", "If $c < 0$, then $-4c > 0$, and $b^2 \\ge 0$, so $D = b^2 - 4c > 0$. Such an equation always has two real solutions."),
       ("$c < 0$ үед $-4c$ ямар тэмдэгтэй вэ?", "What is the sign of $-4c$ when $c < 0$?"),
       [("$x^2 - 4 = 0$ тэгшитгэлийг шалгаарай.", "Check the equation $x^2 - 4 = 0$."), ("Нэг ч ийм тэгшитгэл олдохгүй. $D$-ийн тэмдгийг шалгаарай.", "No such equation can be found. Check the sign of $D$.")])]


@EE.kind("explain", 2, [0, 1, 2])
def _(i):
    return claim(*CE[i])


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Комплекс шийд", "Complex solutions"),
          ("Дискриминант сөрөг үед бодит шийд байхгүй, харин хосмог хоёр комплекс шийд бий.", "With a negative discriminant there is no real solution, but there are two conjugate complex ones."),
          ("Комплекс тоог бодит тоонуудтай нэг системд үзэж, квадрат тэгшитгэлийн комплекс шийдийг олж тайлбарлах.", "See complex numbers as one system with the real ones, and find and explain complex solutions of quadratic equations."),
          ("$i^2 = -1$. $a + bi$ тооны бодит хэсэг $a$, хуурмаг хэсэг $b$. $q > 0$ бол $\\sqrt{-q} = i\\sqrt{q}$.", "$i^2 = -1$. The number $a + bi$ has real part $a$ and imaginary part $b$. For $q > 0$, $\\sqrt{-q} = i\\sqrt{q}$."))


def cx(a, b):
    a, b = Q(a), Q(b)
    im = f"{'' if abs(b) == 1 else rat(abs(b))}i"
    if b == 0:
        return rat(a)
    if a == 0:
        return ("-" if b < 0 else "") + im
    return f"{rat(a)} {'-' if b < 0 else '+'} {im}"


@FF.kind("multi-step", 1, [((2, 12), (3, -3)), ((-1, 8), (4, -2)), ((25, -15), (-4, 5))])
def _(z, d):
    m = -z[1] // d[1]
    assert z[1] + m * d[1] == 0 and m >= 3
    v = z[0] + m * d[0]
    T = [(z[0] + i * d[0], z[1] + i * d[1]) for i in range(3)]
    f = "$, $".join(cx(*t) for t in T)
    return P(f"Арифметик прогресс ${f}$, $\\ldots$ гэж эхэлнэ. Түүний зөвхөн нэг гишүүн бодит тоо. Тэр тоог олоорой.", f"An arithmetic sequence begins ${f}$, $\\ldots$. Just one of its terms is a real number. Find that number.",
             n(v), [(n(m + 1), "halfway", ("Энэ нь гишүүний дугаар. Гишүүнийг өөрийг нь олоорой.", "That is the number of the term. Find the term itself.")), (n(v - d[0]), "one-off", ("Нэг алхам дутуу явжээ.", "That is one step too few.")), (n(v + d[0]), "one-off", ("Нэг алхам илүү явжээ.", "That is one step too many.")), (n(z[0]), "first", ("Зөвхөн эхний гишүүний бодит хэсгийг авчээ.", "That is only the real part of the first term."))],
             (f"Ялгавар нь ${cx(*d)}$. Хуурмаг хэсэг эхэндээ ${z[1]}$, алхам бүрд ${d[1]}$ нэмэгдэх тул ${m}$ алхмын дараа тэг болно. Тэр үед бодит хэсэг ${z[0]} {sg(m*d[0])} = {v}$.", f"The common difference is ${cx(*d)}$. The imaginary part begins at ${z[1]}$ and ${d[1]}$ is added in every step, so it is zero after ${m}$ steps. Then the real part is ${z[0]} {sg(m*d[0])} = {v}$."),
             ("Бодит ба хуурмаг хэсэг тус тусдаа жигд өөрчлөгдөнө. Хуурмаг хэсэг хэзээ тэг болох вэ?", "The real and imaginary parts change evenly, each by itself. When is the imaginary part zero?"),
             [f"Eq(({z[0]}+({z[1]})*I) + {m}*({d[0]}+({d[1]})*I), {v})"])


RING = [(["2x = 7", "x^2 + 4 = 0", "x + 8 = 3", "x^2 = 7", "3x = 12"], "QCZRN"), (["x^2 = 5", "x - 6 = 1", "4x + 3 = 0", "x^2 + 9 = 0", "2x = -10"], "RNQCZ"), (["x + 9 = 4", "x^2 + 2 = 0", "5x = 20", "x^2 - 3 = 0", "3x + 1 = 0"], "ZCNRQ")]


def rings():
    p, o = {}, []
    for i, l in enumerate("NZQRC"):
        w, h = 3 + 2.6 * i, 1.5 + 1.05 * i
        c = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
        for j, q in enumerate(c):
            p[f"{l}{j}"] = q
        o.append(polygon(*[f"{l}{j}" for j in range(4)]))
        p[f"{l}t"] = (0 if i == 0 else -w / 2 + 0.65, 0)
        o.append(note(f"{l}t", l))
    return geo_fig(p, o, height=190)


@FF.kind("figure", 1, [0, 1, 2])
def _(i):
    eqs, key = RING[i]
    L = "ABDEF"

    def ring(e):
        a, b = e.split(" = ")
        ex = sp.sympify(f"({a.replace('^', '**').replace('2x', '2*x').replace('3x', '3*x').replace('4x', '4*x').replace('5x', '5*x')}) - ({b})")
        r = sp.solve(ex, X)
        lv = lambda v: "N" if v.is_integer and v > 0 else "Z" if v.is_integer else "Q" if v.is_rational else "R" if v.is_real else "C"
        s = {lv(v) for v in r}
        assert len(s) == 1
        return s.pop()
    assert "".join(ring(e) for e in eqs) == key, (i, [ring(e) for e in eqs])
    order = [L[key.index(c)] for c in "NZQRC"]
    ch = lambda o: "$" + " < ".join(o) + "$"
    sw = lambda a, b: [order[b] if j == a else order[a] if j == b else c for j, c in enumerate(order)]
    T = lambda h1, h2: table([h2, h1], [[f"${c}$", f"${e}$"] for c, e in zip(L, eqs)])
    return P(f"Зурагт натурал $N$, бүхэл $Z$, рационал $Q$, бодит $R$, комплекс $C$ тооны олонлогууд бие биедээ багтана.{T('Тэгшитгэл', 'Үсэг')}Тэгшитгэл бүрийн шийд багтах хамгийн дотор талын олонлогийг олоорой. Дараа нь хамгийн дотор талын олонлогоос эхлэн тэгшитгэлүүдийн үсгийг дарааллаар нь бичиж, хооронд нь $<$ тэмдэг тавиарай.", f"The figure shows the sets of natural numbers $N$, integers $Z$, rational numbers $Q$, real numbers $R$ and complex numbers $C$, one inside another.{T('Equation', 'Letter')}For each equation find the innermost set that contains its solutions. Order the letters of the equations from the innermost set outwards and join them with $<$ signs.",
             ch(order), [(ch(order[::-1]), "reversed", ("Дараалал эсрэгээрээ. Хамгийн дотор талынхаас эхэлнэ.", "The order is reversed. Begin with the innermost.")), (ch(sw(3, 4)), "real-complex", ("Сөрөг тооны язгуур бодит тоо биш.", "The root of a negative number is not a real number.")), (ch(sw(1, 2)), "integer-rational", ("Бутархай шийд бүхэл тоо биш.", "A solution that is a fraction is not an integer.")), (ch(sw(2, 3)), "rational-irrational", ("Бүтэн квадрат биш тооны язгуур рационал биш.", "The root of a number that is not a perfect square is not rational."))],
             ("Шийдийг олоод олонлогийг нь тогтооно: " + ", ".join(f"${c}$: ${k}$" for c, k in zip(L, key)) + f". Иймд {ch(order)}.", "Solve each and find its set: " + ", ".join(f"${c}$: ${k}$" for c, k in zip(L, key)) + f". So {ch(order)}."),
             ("Тэгшитгэл бүрийг бодоод шийд нь натурал, бүхэл, бутархай, иррационал, бодит биш алин болохыг бичээрэй.", "Solve each equation and note whether the solution is natural, an integer, a fraction, irrational or not real."),
             ["Eq(sqrt(-1), I)"] + [f"Eq(Poly({'x**2+4' if i == 0 else 'x**2+9' if i == 1 else 'x**2+2'}, x).discriminant(), {(-16, -36, -8)[i]})"], fig=rings())


@FF.kind("recall", 2, [("x^2 + 9", "(x + 3i)(x - 3i)", ["(x + 3)(x - 3)", "(x + 3i)^2", "(x - 3i)^2"], "x^2 - (3i)^2", "x**2+9", "(x+3*I)*(x-3*I)"),
                       ("4x^2 + 25", "(2x + 5i)(2x - 5i)", ["(2x + 5)(2x - 5)", "(2x + 5i)^2", "(4x + 5i)(x - 5i)"], "(2x)^2 - (5i)^2", "4*x**2+25", "(2*x+5*I)*(2*x-5*I)"),
                       ("x^2 - 4x + 13", "(x - 2 + 3i)(x - 2 - 3i)", ["(x + 2 + 3i)(x + 2 - 3i)", "(x - 2 + 3i)^2", "(x - 2 + 3)(x - 2 - 3)"], "(x - 2)^2 - (3i)^2", "x**2-4*x+13", "(x-2+3*I)*(x-2-3*I)")])
def _(t, ans, wr, mid, e, a):
    fb = [("Хаалтыг нээж шалгаарай: анхны илэрхийлэл гарахгүй.", "Open the brackets and check: this does not give the first expression.")] * 3
    fb[1] = ("Квадрат нээвэл $i$-тэй дунд гишүүн үлдэнэ. Хоёр хаалт эсрэг тэмдэгтэй байх ёстой.", "Opening the square leaves a middle term with $i$. The two brackets need opposite signs.") if wr[1].endswith("^2") else fb[1]
    if wr[2].endswith("^2"):
        fb[2] = fb[1]
    return P(f"${t}$ илэрхийлэл бодит коэффициенттэй үржигдэхүүнд задардаггүй. Түүнийг $i$ ашиглан хоёр шугаман хаалтын үржвэр болгож бичээрэй.", f"${t}$ cannot be factored with real coefficients. Use $i$ to write it as a product of two linear brackets.",
             f"${ans}$", [(f"${w}$", "expand", f) for w, f in zip(wr, fb)],
             (f"$i^2 = -1$ тул ${t} = {mid}$. Энэ нь квадратуудын ялгавар: ${ans}$.", f"Since $i^2 = -1$, ${t} = {mid}$. This is a difference of squares: ${ans}$."),
             ("Нэмэх тоог $i$-гийн тусламжаар хасах квадрат болгож бичээрэй.", "Use $i$ to write the added number as a subtracted square."),
             [f"Eq(expand({a}), {e})"])


@FF.kind("figure", 2, [(3, 2, 1), (-1, 2, -1), (1, 4, Q(1, 4))])
def _(h, q, a):
    k = a * q * q
    gy = (-3, 9) if a > 0 else (-9, 3)
    f, g = V(a, h, k), V(-a, h, k)
    o = curve(f, (-6, 6), gy, n=120)
    b = curve(g, (-6, 6), gy, n=120)
    dirn = ("дээшээ", "up", "доошоо", "down") if a > 0 else ("доошоо", "down", "дээшээ", "up")
    c = lambda s, t: f"${s} \\pm {t}i$"
    return P(f"Зурагт {dirn[0]} нээгдсэн улбар шар парабол $y = f(x)$-ийг оройг нь дайрсан хэвтээ шулууны хувьд тэгш хэмтэй хувиргаж, {dirn[2]} нээгдсэн цэнхэр парабол гаргажээ. $f(x) = 0$ тэгшитгэлийн комплекс шийдүүдийг бичээрэй.", f"In the figure the orange parabola $y = f(x)$, which opens {dirn[1]}, was reflected in the horizontal line through its vertex to give the blue one, which opens {dirn[3]}. Write the complex solutions of $f(x) = 0$.",
             c(h, q), [(ls(h - q, h + q), "of-the-image", ("Эдгээр нь цэнхэр параболын огтлолцол. Улбар шар парабол $x$ тэнхлэгийг огтлохгүй.", "Those belong to the blue parabola. The orange one does not cross the $x$-axis.")), (c(h, abs(k)), "height", ("Оройн өндрийг авчээ. Тэгш хэмийн тэнхлэгээс цэнхэр параболын $x$ тэнхлэгтэй огтлолцох цэг хүртэл хэр зайтай вэ?", "That uses the height of the vertex. How far from its axis of symmetry does the blue parabola cross the $x$-axis?")) if abs(k) != q else (c(h, 2 * q), "height", ("Энэ нь огтлолцох хоёр цэгийн хоорондох зай. Тэгш хэмийн тэнхлэгээс нэг цэг хүртэл хэмжээрэй.", "That is the distance between the two crossings. Measure from the axis of symmetry to one of them.")), (c(-h, q), "sign", ("Оройн $x$-ийг тэмдэгтэй нь дахин уншаарай.", "Read the $x$ of the vertex again, with its sign.")), (f"$\\pm {q}i$", "halfway", ("Бодит хэсэг нь дутуу. Энэ нь оройн $x$ координат.", "The real part is missing. It is the $x$-coordinate of the vertex."))],
             (f"Цэнхэр парабол $x = {h} \\pm {q}$ үед тэнхлэгийг огтолно: $(x {sg(-h)})^2 = {q*q}$. Улбар шарынх зөвхөн $a$-гийн тэмдгээр ялгаатай тул $(x {sg(-h)})^2 = -{q*q}$, $x = {h} \\pm {q}i$.", f"The blue parabola crosses the axis at $x = {h} \\pm {q}$: $(x {sg(-h)})^2 = {q*q}$. The orange one differs only in the sign of $a$, so $(x {sg(-h)})^2 = -{q*q}$, $x = {h} \\pm {q}i$."),
             ("Хоёр параболын оройн хэлбэрийг бичээрэй. Юугаар ялгаатай вэ?", "Write the vertex forms of the two parabolas. How do they differ?"),
             [f"Eq(expand({S(a)}*(({h}+{e}*{q}*I)-({h}))**2+({S(k)})), 0)" for e in (1, -1)] + [f"Eq(-({S(a)})*({q})**2+({S(k)}), 0)"],
             fig=plane(x=(-6, 6), y=gy, paths=o + b, blue=list(range(len(o), len(o) + len(b)))))


@FF.kind("reverse", 3, [("k^2 - 9", "k", 3, -3), ("k^2 - 4", "1 - k", -2, 2), ("k^2 - 5k + 4", "k - 2", 4, 1)])
def _(b, c, k, o):
    v = lambda t, x: sp.sympify(t.replace("^", "**").replace("5k", "5*k")).subs("k", x)
    assert v(b, k) == 0 == v(b, o) and v(c, k) > 0 > v(c, o)
    C2 = f"+ {c}"
    cv, co_ = v(c, k), v(c, o)
    return P(f"$k$ бодит тоо. $x^2 + ({b})x {C2} = 0$ тэгшитгэлийн хоёр шийд хоёулаа тэгээс ялгаатай бөгөөд бодит хэсэг нь $0$, өөрөөр хэлбэл $ri$ хэлбэртэй ($r$ бодит). $k$-г олоорой.", f"$k$ is a real number. Both solutions of $x^2 + ({b})x {C2} = 0$ are different from zero and have real part $0$, that is, they have the form $ri$ with a real $r$. Find $k$.",
             n(k), [(ls(k, o), "condition", (f"$k = {o}$ үед сул гишүүн сөрөг тул шийдүүд бодит болно.", f"For $k = {o}$ the constant is negative, so the solutions are real.")), (n(o), "condition", ("Энэ утгад шийдүүд бодит болно. Сул гишүүний тэмдгийг шалгаарай.", "For this value the solutions are real. Check the sign of the constant.")), (n({3: 9, -2: 4, 4: 5}[k]), "arith", ("$x$-ийн өмнөх коэффициент тэг болохгүй байна.", "This does not make the coefficient of $x$ zero.")), (n(0), "arith", ("$x$-ийн өмнөх коэффициент тэг болохгүй байна.", "This does not make the coefficient of $x$ zero."))],
             (f"Шийдүүдийн бодит хэсэг $-\\frac{{b}}{{2a}}$ тул ${b} = 0$, $k = {k}$ эсвэл $k = {o}$. $k = {k}$ үед $x^2 = {-cv}$, шийдүүд $\\pm {'' if cv == 1 else ('i' + rt(cv)) if math.isqrt(cv)**2 != cv else rt(cv)}{'' if cv != 1 and math.isqrt(cv)**2 != cv else 'i'}$. $k = {o}$ үед $x^2 = {-co_}$, шийдүүд бодит. Иймд $k = {k}$.", f"The real part of the solutions is $-\\frac{{b}}{{2a}}$, so ${b} = 0$, $k = {k}$ or $k = {o}$. For $k = {k}$, $x^2 = {-cv}$ and the solutions are $\\pm {'' if cv == 1 else ('i' + rt(cv)) if math.isqrt(cv)**2 != cv else rt(cv)}{'' if cv != 1 and math.isqrt(cv)**2 != cv else 'i'}$. For $k = {o}$, $x^2 = {-co_}$ and they are real. So $k = {k}$."),
             ("Томьёонд бодит хэсгийг өгдөг бутархай тэг байх ёстой. Дараа нь язгуур доорх тооны тэмдгийг шалгаарай.", "The fraction that gives the real part in the formula must be zero. Then check the sign of the number under the root."),
             [f"Eq({str(sp.sympify(b.replace('^', '**').replace('5k', '5*k'))).replace('k', f'({w})')}, 0)" for w in (k, o)] + [f"{str(sp.sympify(c)).replace('k', f'({k})')} > 0", f"{str(sp.sympify(c)).replace('k', f'({o})')} < 0"])


@FF.kind("multi-step", 3, [(-3, 50), (2, 30), (-4, 100)])
def _(h, N):
    b, m = -2 * h, h * h
    qs = [q for q in range(1, 50) if m + q * q <= N]
    k = len(qs)
    brute = sum(1 for c in range(1, N + 1) if b * b - 4 * c < 0 and math.isqrt(c - m) ** 2 == c - m)
    assert brute == k
    return P(f"$n$ нь $1$-ээс ${N}$ хүртэлх натурал тоо. ${sf(1, b, 0)} + n = 0$ тэгшитгэл бодит шийдгүй, харин комплекс шийдүүдийнх нь бодит ба хуурмаг хэсэг бүхэл тоо. Ийм хэдэн $n$ байгаа вэ?", f"$n$ is a natural number from $1$ to ${N}$. The equation ${sf(1, b, 0)} + n = 0$ has no real solution, but its complex solutions have integers as real and imaginary parts. How many such $n$ are there?",
             n(k), [(n(k + 1), "zero", (f"$n = {m}$ үед ганц бодит шийд гарна. Түүнийг тоолохгүй.", f"For $n = {m}$ there is one real solution. It does not count.")), (n(N - m), "all", ("Энэ нь бодит шийдгүй бүх $n$-ийн тоо. Хуурмаг хэсэг бүхэл байх ёстой.", "That counts all $n$ without a real solution. The imaginary part must be an integer.")), (n(math.isqrt(N)), "no-shift", (f"${N}$ хүртэлх бүтэн квадратыг тоолжээ. Гэтэл $n - {m}$ бүтэн квадрат байх ёстой.", f"This counts perfect squares up to ${N}$. It is $n - {m}$ that must be a perfect square.")), (n(2 * k), "double", ("Нэг $n$-д хосмог хоёр шийд харгалзана. $n$-ийг нэг удаа тоолно.", "One $n$ gives two conjugate solutions. Count $n$ once."))],
             (f"$(x {sg(-h)})^2 = {m} - n$, $x = {h} \\pm i\\sqrt{{n - {m}}}$. $n - {m}$ нь $1$-ээс ${N-m}$ хүртэлх бүтэн квадрат: $" + "$, $".join(str(q * q) for q in qs) + f"$. Нийт ${k}$.", f"$(x {sg(-h)})^2 = {m} - n$, $x = {h} \\pm i\\sqrt{{n - {m}}}$. So $n - {m}$ is a perfect square from $1$ to ${N-m}$: $" + "$, $".join(str(q * q) for q in qs) + f"$. That makes ${k}$."),
             ("Бүтэн квадрат ялгаад хуурмаг хэсгийг $n$-ээр илэрхийлээрэй.", "Complete the square and express the imaginary part in terms of $n$."),
             [f"{m}+{len(qs)}**2 <= {N}", f"{m}+{len(qs)+1}**2 > {N}"])


@FF.kind("reverse", 3, [(18, 1), (40, 3), (80, 2)])
def _(c, k):
    # solutions p +- kp*i, so p^2(1 + k^2) = c
    p = math.isqrt(c // (1 + k * k))
    assert p * p * (1 + k * k) == c
    q, b = k * p, -2 * p
    rel = "q = p" if k == 1 else f"q = {k}p"
    sq = "p^2" if k == 1 else f"({k}p)^2"
    return P(f"$x^2 + bx + {c} = 0$ тэгшитгэлийн комплекс шийдүүд $p \\pm qi$ бөгөөд $p$, $q$ нь натурал тоо, ${rel}$. $b$-г олоорой.", f"The complex solutions of $x^2 + bx + {c} = 0$ are $p \\pm qi$, where $p$ and $q$ are natural numbers and ${rel}$. Find $b$.",
             n(b), [(n(-b), "sign", ("$(x - p)^2$ хаалтыг нээхэд $x$-ийн өмнө $-2p$ гарна.", "Opening $(x - p)^2$ gives $-2p$ in front of $x$.")), (n(p), "halfway", ("Энэ нь $p$-ийн утга. $b$-г олоорой.", "That is the value of $p$. Go on to $b$.")), (n(-p), "half", ("$(x - p)^2$ хаалтыг нээхэд дунд гишүүн $-2px$ болно.", "The middle term of $(x - p)^2$ is $-2px$.")), (n(-2 * p * p), "root", ("$p^2$-ын утгыг $p$-ийн оронд авчээ.", "The value of $p^2$ was used in place of $p$."))],
             (f"$x = p \\pm qi$ бол $(x - p)^2 = -q^2$, $x^2 - 2px + p^2 + q^2 = 0$. Иймд $p^2 + {sq} = {c}$, $p^2 = {p*p}$, $p > 0$ тул $p = {p}$. $b = -2p = {b}$.", f"If $x = p \\pm qi$, then $(x - p)^2 = -q^2$, $x^2 - 2px + p^2 + q^2 = 0$. So $p^2 + {sq} = {c}$, $p^2 = {p*p}$, and $p = {p}$ since $p > 0$. $b = -2p = {b}$."),
             ("$x = p \\pm qi$ шийдтэй тэгшитгэлийг $(x - p)^2 = -q^2$ хэлбэрээс эхэлж гаргаарай.", "Start from $(x - p)^2 = -q^2$ to get the equation with the solutions $x = p \\pm qi$."),
             [f"Eq(expand(({p}+{e}*{q}*I)**2+({b})*({p}+{e}*{q}*I)+{c}), 0)" for e in (1, -1)])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Шулуун параболтой уулзах нь", "Where a line meets a parabola"),
         ("Шулууны $y$-ийг параболын тэгшитгэлд орлуулна. Гарсан квадрат тэгшитгэлийн шийд бүр нэг ерөнхий цэг өгнө.", "Put the $y$ of the line into the equation of the parabola. Every solution of the quadratic equation gives one common point."),
         ("Шулуун ба параболын ерөнхий цэгийг олж, тоог дискриминантаар тогтоож, урвуу бодлого бодох.", "Find the common points of a line and a parabola, count them with the discriminant and solve reverse problems."),
         ("Хоёр өөр шийд: огтолно. Нэг шийд: шүргэнэ. Бодит шийдгүй: уулзахгүй.", "Two different solutions: the line cuts the parabola. One: it touches it. No real solution: they do not meet."))


@G.kind("figure", 2, [(1, -1, -6), (1, 2, -3), (Q(1, 2), -2, -4)])
def _(a, b, c):
    # solve x^2 + bx + c = 0 (scaled by 1/a) with y = ax^2: line y = a(-bx - c)
    m, k = Q(-b) * a, Q(-c) * a
    assert m.q == k.q == 1 or a == 1
    gy = (-2, 10)
    ln = lambda p, q: f"$y = {lin(p, q)}$"
    B2 = sf(1, b, c)
    mult = (f" Хоёр талыг $2$-т хуваавал $\\frac{{1}}{{2}}x^2 = {lin(m, k)}$.", f" Dividing both sides by $2$ gives $\\frac{{1}}{{2}}x^2 = {lin(m, k)}$.") if a != 1 else ("", "")
    return P(f"Зурагт $y = ax^2$ параболыг зурав. Дээр нь нэг шулуун нэмж зураад, огтлолцох цэгүүдийн $x$ координатаас ${B2} = 0$ тэгшитгэлийн шийдийг унших гэж байна. Тэр шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"The figure shows a parabola $y = ax^2$. We want to draw one line on it and read the solutions of ${B2} = 0$ from the $x$-coordinates of the intersections. Write the equation of that line in the form $y = mx + b$.",
             ln(m, k), [(ln(-m, -k), "sign", ("Гишүүдийг нөгөө талд гаргахдаа тэмдгийг нь солино.", "The terms change their signs when they go to the other side.")), (ln(-b, -c) if a != 1 else ln(m, -k), "coefficient" if a != 1 else "sign", ("Зурагт байгаа параболын $a$-г шалгаарай.", "Check the $a$ of the parabola in the figure.") if a != 1 else ("Сул гишүүний тэмдгийг шалгаарай.", "Check the sign of the constant.")), (ln(-m, k), "sign", ("$x$-тэй гишүүний тэмдгийг шалгаарай.", "Check the sign of the term with $x$.")), (ln(k, m), "swapped", ("Налалт ба сул гишүүн байраа сольжээ.", "The slope and the constant have changed places."))],
             (f"График ${pt(2, 4*a)}$ цэгийг дайрах тул $a = {rat(a)}$. Тэгшитгэлээс $x^2 = {lin(-b, -c)}$.{mult[0]} Зүүн тал нь парабол, баруун тал нь шулуун: {ln(m, k)}.", f"The graph passes through ${pt(2, 4*a)}$, so $a = {rat(a)}$. From the equation, $x^2 = {lin(-b, -c)}$.{mult[1]} The left side is the parabola and the right side is the line {ln(m, k)}."),
             ("Тэгшитгэлийн зүүн талд яг зурсан параболын илэрхийллийг үлдээгээрэй.", "Leave exactly the expression of the drawn parabola on the left side."),
             [f"Eq(expand(({S(a)}*Symbol('x')**2-({S(m)})*Symbol('x')-({S(k)}))/{S(a)} - (Symbol('x')**2+({b})*Symbol('x')+({c}))), 0)"], fig=plane(x=(-6, 6), y=gy, paths=curve(V(a, 0, 0), (-6, 6), gy, n=120)))


@G.kind("figure", 3, [(1, 3, 3, 1), (1, 8, 2, -1), (Q(1, 2), 4, 2, 1)])
def _(a, b, k, e):
    # y = ax^2 and y = mx + b meet at x = -e*t (A) and x = e*k*t (B)
    t = math.isqrt(int(b / a) // k)
    assert a * k * t * t == b
    xa, xb = -e * t, e * k * t
    m = Q(a) * (xa + xb)
    assert m.q == 1
    assert all(a * v * v == m * v + b for v in (xa, xb))
    ln = lambda p, q: f"$y = {lin(p, q)}$"
    par_ = f"{co(a)}x^2"
    quad = ("хоёрдугаар", "second") if e < 0 else ("нэгдүгээр", "first")
    A_, B_ = ("t", f"-{k}t") if e < 0 else ("-t", f"{k}t")
    fac = f"(x - t)(x + {k}t)" if e < 0 else f"(x + t)(x - {k}t)"
    mc = "m" if a == 1 else f"{rat(1 / Q(a))}m"
    kt = ("" if k == 2 else str(k - 1)) + "t"
    ex = f"x^2 {'+' if e < 0 else '-'} {kt}x - {k}t^2"
    rel = f"{mc} = {'-' if e < 0 else ''}{kt} = {xa + xb}"
    gy = (-2, 10)
    return P(f"Зурагт $y = {par_}$ парабол ба $P$ цэгийг үзүүлэв. $P$ цэгийг дайрсан $l$ шулуун параболыг $A$, $B$ цэгт огтолно. $B$ цэг {quad[0]} мөчид байна. $B$ цэгээс $y$ тэнхлэг хүртэлх зай $A$ цэгээс $y$ тэнхлэг хүртэлх зайнаас ${k}$ дахин их. $l$ шулууны тэгшитгэлийг бичээрэй.", f"The figure shows the parabola $y = {par_}$ and the point $P$. A line $l$ through $P$ meets the parabola at $A$ and $B$. The point $B$ is in the {quad[1]} quadrant. The distance from $B$ to the $y$-axis is ${k}$ times the distance from $A$ to the $y$-axis. Write the equation of $l$.",
             ln(m, b), [(ln(-m, b), "sign", ("Энэ шулуунд $y$ тэнхлэгээс хол цэг нөгөө мөчид гарна.", "For this line the point farther from the $y$-axis is in the other quadrant.")), (ln(m, -b), "constant", ("$P$ цэгийн координатыг орлуулж шалгаарай.", "Put the coordinates of $P$ into the line.")), (ln(a * e * (k + 1) * t, b), "same-side", ("$A$, $B$ цэгүүд $y$ тэнхлэгийн хоёр талд байна. Тэдгээрийн $x$ координат эсрэг тэмдэгтэй.", "$A$ and $B$ lie on opposite sides of the $y$-axis. Their $x$-coordinates have opposite signs.")), (ln(xb, b), "halfway", ("Налалтын оронд $B$ цэгийн $x$ координатыг тавьжээ.", "The $x$-coordinate of $B$ stands in place of the slope."))],
             (f"$P(0,\\ {b})$ тул $l$ нь $y = mx + {b}$. ${par_} = mx + {b}$, $x^2 - {mc}x - {rat(b / Q(a))} = 0$. $A$, $B$ цэгүүд $y$ тэнхлэгийн хоёр талд орших тул $x$ координат нь ${A_}$ ба ${B_}$ ($t > 0$). ${fac} = {ex}$. Эндээс ${k}t^2 = {rat(b / Q(a))}$, $t = {t}$, ${rel}$" + (f", $m = {m}$" if a != 1 else "") + f". Шулуун нь {ln(m, b)}.", f"Since $P(0,\\ {b})$, $l$ is $y = mx + {b}$. ${par_} = mx + {b}$, $x^2 - {mc}x - {rat(b / Q(a))} = 0$. $A$ and $B$ lie on opposite sides of the $y$-axis, so their $x$-coordinates are ${A_}$ and ${B_}$ with $t > 0$. ${fac} = {ex}$. So ${k}t^2 = {rat(b / Q(a))}$, $t = {t}$, ${rel}$" + (f", $m = {m}$" if a != 1 else "") + f". The line is {ln(m, b)}."),
             ("Ойр цэгээс $y$ тэнхлэг хүртэлх зайг $t$ гэж тэмдэглээд хоёр $x$ координатыг $t$-ээр илэрхийлээрэй.", "Call the distance from the nearer point to the $y$-axis $t$ and write both $x$-coordinates in terms of $t$."),
             [f"Eq({S(a)}*({v})**2, ({S(m)})*({v})+{b})" for v in (xa, xb)] + [f"Eq({abs(xb)}, {k}*{abs(xa)})"], fig=plane(x=(-6, 6), y=gy, paths=curve(V(a, 0, 0), (-6, 6), gy, n=120), points=[(0, b, "P")]))


@G.kind("find-the-mistake", 1, [(-2, -3, 1, 1), (3, -2, 2, 4), (0, -5, -1, 1)])
def _(b, c, m, k):
    r = sorted(sp.solve(X ** 2 + (b - m) * X + c - k, X))
    assert len(r) == 2 and all(v.is_integer for v in r)
    p, q = r
    ys = [m * v + k for v in r]
    pp = lambda *t: "$" + ",\\ ".join(pt(*v) for v in t) + "$"
    return P(f"$y = {sf(1, b, c)}$ парабол ба $y = {lin(m, k)}$ шулууны огтлолцлыг олохдоо Сараа $x = {q}$, $x = {p}$ гэж зөв олоод «огтлолцох цэг нь ${pt(q, p)}$» гэж бичжээ. Энэ буруу. Огтлолцох бүх цэгийн координатыг бичээрэй.", f"Looking for the intersections of the parabola $y = {sf(1, b, c)}$ and the line $y = {lin(m, k)}$, Saraa correctly found $x = {q}$ and $x = {p}$. Then she wrote “the point is ${pt(q, p)}$”, which is wrong. Write the coordinates of all the points of intersection.",
             pp((p, ys[0]), (q, ys[1])), [(pp((q, ys[1])), "one-lost", ("Хоёр $x$ утга хоёр цэг өгнө.", "Two values of $x$ give two points.")), (pp((p, ys[1]), (q, ys[0])), "mixed", ("$y$ утгууд байраа сольжээ. $x$ бүрийг шулууны тэгшитгэлд орлуулаарай.", "The values of $y$ have changed places. Put each $x$ into the equation of the line.")), (pp((p, 0), (q, 0)), "zero-y", ("Эдгээр цэг $x$ тэнхлэг дээр байна. $y$-ийг шулуунаас олоорой.", "Those points are on the $x$-axis. Find $y$ from the line.")), (pp((ys[0], p), (ys[1], q)), "swapped", ("Координатын дарааллыг сольжээ. $x$-ийг эхэнд бичнэ.", "The coordinates are in the wrong order. The $x$ comes first."))],
             (f"$x$ утга бүр нэг цэгт харгалзана. $x = {p}$ бол $y = {ys[0]}$, $x = {q}$ бол $y = {ys[1]}$. Огтлолцох цэгүүд нь ${pt(p, ys[0])}$ ба ${pt(q, ys[1])}$.", f"Every value of $x$ belongs to one point. If $x = {p}$, then $y = {ys[0]}$, and if $x = {q}$, then $y = {ys[1]}$. The points are ${pt(p, ys[0])}$ and ${pt(q, ys[1])}$."),
             ("Сараагийн цэг шулуун дээр байна уу? Нэг $x$ утгад нэг $y$ олоорой.", "Is Saraa's point on the line? Find one $y$ for each value of $x$."),
             [f"Eq(({v})**2+({b})*({v})+({c}), {w})" for v, w in zip(r, ys)] + [f"Eq(({m})*({v})+({k}), {w})" for v, w in zip(r, ys)])


@G.kind("figure", 3, [(8, 4, 3), (18, 6, 4), (Q(25, 2), 5, 4)])
def _(d, v, slow):
    assert v * v == 2 * d and slow < v
    f = lambda t: float(d) + t * t / 2
    ds = dec(d)
    yb = 60
    fig = tuple(plane(x=(0, 10), y=(0, yb), xStep=1, yStep=10, data=True, paths=curve(f, (0, 10), (0, yb)), lines=[(slow, 0, None, True)], xLabel=("t, с", "t, s")[k], yLabel=("s, м", "s, m")[k]) for k in (0, 1))
    U = lambda w: u(w, "м/с", "m/s")
    return P(f"Автобус хөдлөх үед Бат түүнээс ${ds}$ м хойно байв. $t$ секундийн дараа автобус Батын эхэлсэн цэгээс $s = {ds} + 0.5t^2$ метр зайд байна (зурагт муруй). Бат тэр агшинд гүйж эхлээд тогтмол хурдтай гүйнэ. Тасархай шугам ${slow}$ м/с хурдтай гүйвэл гүйцэхгүйг харуулна. Автобусыг гүйцэхийн тулд Бат хамгийн багадаа ямар хурдтай гүйх вэ?", f"Bat was ${ds}$ m behind a bus when it started. After $t$ seconds the bus is $s = {ds} + 0.5t^2$ metres from Bat's starting point (the curve in the figure). Bat starts at the same moment and runs at a constant speed. The dashed line shows that at ${slow}$ m/s he does not catch it. What is the least speed at which Bat catches the bus?",
             U(v), [(U(v + 1), "whole", ("Үүнээс бага хурдаар ч гүйцнэ. Шулуун муруйг дөнгөж шүргэх тохиолдлыг олоорой.", "A lower speed is enough. Find the case where the line just touches the curve.")), (U(v * v), "root", ("Квадрат язгуур гаргаагүй байна.", "The square root was not taken.")), (U(slow), "from-the-figure", ("Зурагт энэ хурдны шулуун муруйд хүрэхгүй байна.", "In the figure the line for this speed does not reach the curve.")), (U(2 * v), "arith", ("Дискриминант дахь $4$-ийг анхаараарай.", "Mind the $4$ in the discriminant."))],
             (f"$vt = {ds} + 0.5t^2$, $t^2 - 2vt + {rat(2*d)} = 0$. Уулзахын тулд $D = 4v^2 - {rat(8*d)} \\ge 0$, $v^2 \\ge {rat(2*d)}$, $v \\ge {v}$. $v = {v}$ үед шулуун муруйг шүргэж, Бат ${v}$ секундийн дараа гүйцнэ.", f"$vt = {ds} + 0.5t^2$, $t^2 - 2vt + {rat(2*d)} = 0$. They meet if $D = 4v^2 - {rat(8*d)} \\ge 0$, $v^2 \\ge {rat(2*d)}$, $v \\ge {v}$. For $v = {v}$ the line touches the curve and Bat catches the bus after ${v}$ seconds."),
             ("Батын явсан зам $s = vt$. Энэ шулуун муруйтай хэзээ ерөнхий цэгтэй вэ?", "Bat's distance is $s = vt$. When does this line have a common point with the curve?"),
             [f"Eq({v}*{v}, {S(d)}+Rational({v*v},2))", f"Eq((2*{v})**2-4*2*{S(d)}, 0)", f"(2*{slow})**2-4*2*{S(d)} < 0"], fig=fig)


CG = [("$y = mx + 1$ шулуун $y = x^2$ параболтой яг хоёр ерөнхий цэгтэй.", "The line $y = mx + 1$ has exactly two common points with the parabola $y = x^2$.", 0,
       ("$x^2 - mx - 1 = 0$, $D = m^2 + 4$. Энэ нь $m$-ийн ямар ч утгад эерэг.", "$x^2 - mx - 1 = 0$, $D = m^2 + 4$. This is positive for every value of $m$."),
       [("$D$ тэг эсвэл сөрөг байх $m$ олох гээд үзээрэй.", "Try to find an $m$ for which $D$ is zero or negative."), ("$m = 0$ үеийг шалгаарай.", "Check the case $m = 0$.")]),
      ("$y = mx - 1$ шулуун $y = x^2$ параболтой ерөнхий цэгтэй.", "The line $y = mx - 1$ has a common point with the parabola $y = x^2$.", 1,
       ("$x^2 - mx + 1 = 0$, $D = m^2 - 4$. $m = 3$ үед $D > 0$ тул цэг бий, $m = 0$ үед $D < 0$ тул байхгүй.", "$x^2 - mx + 1 = 0$, $D = m^2 - 4$. For $m = 3$, $D > 0$ and there are common points; for $m = 0$, $D < 0$ and there are none."),
       [("$m = 0$ үеийг шалгаарай.", "Check the case $m = 0$."), ("$m = 3$ үеийг шалгаарай.", "Check the case $m = 3$.")]),
      ("$y = mx$ шулуун $y = x^2$ параболтой нэг ч ерөнхий цэггүй.", "The line $y = mx$ has no common point with the parabola $y = x^2$.", 2,
       ("$x^2 - mx = 0$, $D = m^2 \\ge 0$. $(0,\\ 0)$ цэг $m$-ийн ямар ч утгад хоёр график дээр байна.", "$x^2 - mx = 0$, $D = m^2 \\ge 0$. The point $(0,\\ 0)$ lies on both graphs for every value of $m$."),
       [("$m = 1$ үеийг шалгаарай.", "Check the case $m = 1$."), ("Ерөнхий цэггүй $m$ олдохгүй. $x = 0$-ийг орлуулаарай.", "There is no such $m$. Put in $x = 0$.")])]


@G.kind("explain", 2, [0, 1, 2])
def _(i):
    mn, en, k, why, fb = CG[i]
    return claim(mn, en, k, why, ("Шулууныг параболд орлуулж, дискриминантыг $m$-ээр илэрхийлээрэй.", "Put the line into the parabola and express the discriminant in terms of $m$."), fb)


@G.kind("multi-step", 2, [(0, -4, 2, -1), (4, -5, 2, 3), (-5, 6, -3, 9)])
def _(b, c, m, k):
    r = sorted(sp.solve(X ** 2 + (b - m) * X + c - k, X))
    p, q = map(int, r)
    dx, dy = q - p, m * (q - p)
    N = dx * dx + dy * dy
    a_, b_ = pt(p, m * p + k), pt(q, m * q + k)
    return P(f"$y = {lin(m, k)}$ шулуун $y = {sf(1, b, c)}$ параболыг $A$, $B$ цэгт огтолно. $AB$ хэрчмийн яг уртыг хураангуй язгуур хэлбэрээр бичээрэй.", f"The line $y = {lin(m, k)}$ meets the parabola $y = {sf(1, b, c)}$ at $A$ and $B$. Write the exact length of the segment $AB$ in simplest radical form.",
             f"${rt(N)}$", [(n(dx), "horizontal", ("Зөвхөн $x$ координатын зөрүүг авчээ.", "Only the difference of the $x$-coordinates was taken.")), (n(dx + abs(dy)), "legs-added", ("Хэвтээ ба босоо зөрүүг шууд нэмжээ.", "The horizontal and vertical differences were simply added.")), (n(N), "root", ("Квадрат язгуур гаргаагүй байна.", "The square root was not taken.")), (n(abs(dy)) if abs(dy) != dx else n(2 * dx + 1), "arith", ("Зайн томьёог бүтнээр нь хэрэглээрэй.", "Use the whole distance formula."))],
             (f"${sf(1, b, c)} = {lin(m, k)}$, ${sf(1, b-m, c-k)} = 0$, $x = {p}$ эсвэл $x = {q}$. Цэгүүд нь ${a_}$ ба ${b_}$. $AB = \\sqrt{{{dx}^2 + {abs(dy)}^2}} = \\sqrt{{{N}}} = {rt(N)}$.", f"${sf(1, b, c)} = {lin(m, k)}$, ${sf(1, b-m, c-k)} = 0$, $x = {p}$ or $x = {q}$. The points are ${a_}$ and ${b_}$. $AB = \\sqrt{{{dx}^2 + {abs(dy)}^2}} = \\sqrt{{{N}}} = {rt(N)}$."),
             ("Эхлээд хоёр цэгийн координатыг олж, дараа нь зайн томьёо хэрэглээрэй.", "First find the coordinates of the two points, then use the distance formula."),
             [f"Eq(({v})**2+({b})*({v})+({c}), ({m})*({v})+({k}))" for v in (p, q)] + [f"Eq(sqrt(({q}-({p}))**2*(1+({m})**2)), sqrt({N}))"])


@G.kind("figure", 3, [(1, 1, 5), (1, 2, 6), (2, -1, Q(5, 2))])
def _(a, m, w):
    # ax^2 - mx - b = 0, sqrt(m^2 + 4ab)/a = w
    b = (Q(w) * a) ** 2 - m * m
    b = b / (4 * a)
    assert b.q == 1 and b > 0
    x1, x2 = Q(m, 2 * a) - Q(w) / 2, Q(m, 2 * a) + Q(w) / 2
    x = (float(x1) - 1.1, float(x2) + 1.1)
    y = (-1.5, float(max(a * x1 ** 2, a * x2 ** 2)) * 1.25)
    T = lambda p: ((float(p[0]) - x[0]) / (x[1] - x[0]) * 10, (float(p[1]) - y[0]) / (y[1] - y[0]) * 6.5)
    ya, yb = a * x1 ** 2, a * x2 ** 2
    p = {"A": T((x1, ya)), "B": T((x2, yb)), "C": T((x1, 0)), "D": T((x2, 0)), "ax0": T((x[0], 0)), "ax1": T((x[1], 0)), "ay0": T((0, y[0])), "ay1": T((0, y[1]))}
    p |= {"axn": (p["ax1"][0] + .3, p["ax1"][1]), "ayn": (p["ay1"][0], p["ay1"][1] + .6)}
    o = [seg("ax0", "ax1"), seg("ay0", "ay1"), note("axn", "x"), note("ayn", "y"), seg("A", "C", dashed=True), seg("B", "D", dashed=True)]
    run = [t for t in curve(V(a, 0, 0), x, y)[0]]
    for i, t in enumerate(run):
        p[f"c{i}"] = T(t)
    o += [seg(f"c{i}", f"c{i+1}", color="accent") for i in range(len(run) - 1)]
    e0, e1 = float(x1) - .7, float(x2) + .6
    p |= {"l0": T((e0, m * e0 + float(b))), "l1": T((e1, m * e1 + float(b)))}
    o.append(seg("l0", "l1", color="blue"))
    fig = geo_fig(p, o, show="ABCD", height=200)
    ln = ("" if abs(m) == 1 else str(abs(m))) + "x"
    ln = ("-" if m < 0 else "") + ln
    W_ = rat(w)
    D_ = (Q(w) * a) ** 2
    return P(f"$y = {ln} + b$ шулуун $y = {co(a)}x^2$ параболыг $A$, $B$ цэгт огтолно. $C$, $D$ нь тэдгээрээс $x$ тэнхлэгт буулгасан перпендикулярын суурь. $CD = {W_}$. $b$-г олоорой. Зураг масштабгүй.", f"The line $y = {ln} + b$ meets the parabola $y = {co(a)}x^2$ at $A$ and $B$. $C$ and $D$ are the feet of the perpendiculars from them to the $x$-axis, and $CD = {W_}$. Find $b$. Not to scale.",
             n(b), [(n(D_), "halfway", ("Энэ нь дискриминант. Түүнээс $b$-г олоорой.", "That is the discriminant. Find $b$ from it.")), (n(D_ - m * m), "not-divided", ("$b$-гийн өмнөх коэффициентэд хуваагаагүй байна.", "The division by the coefficient of $b$ is missing.")), (n((D_ + m * m) / (4 * a)), "sign", ("Дискриминант дахь эхний гишүүнийг хасахын оронд нэмжээ.", "The first term of the discriminant was added instead of subtracted.")), (n(Q(w)), "copied", ("Энэ нь $CD$-ийн урт.", "That is the length of $CD$."))],
             (f"${co(a)}x^2 {'-' if m > 0 else '+'} {'' if abs(m) == 1 else abs(m)}x - b = 0$, $D = {m*m} + {4*a}b$. Хоёр шийдийн зөрүү " + (f"$\\sqrt{{D}} = {W_}$" if a == 1 else f"$\\frac{{\\sqrt{{D}}}}{{{a}}} = {W_}$") + f" тул $D = {rat(D_)}$. ${m*m} + {4*a}b = {rat(D_)}$, $b = {rat(b)}$.", f"${co(a)}x^2 {'-' if m > 0 else '+'} {'' if abs(m) == 1 else abs(m)}x - b = 0$, $D = {m*m} + {4*a}b$. The two solutions differ by " + (f"$\\sqrt{{D}} = {W_}$" if a == 1 else f"$\\frac{{\\sqrt{{D}}}}{{{a}}} = {W_}$") + f", so $D = {rat(D_)}$. ${m*m} + {4*a}b = {rat(D_)}$, $b = {rat(b)}$."),
             ("$CD$ нь хоёр шийдийн зөрүү. Томьёонд хоёр шийд юугаар ялгардаг вэ?", "$CD$ is the difference of the two solutions. How do they differ in the formula?"),
             [f"Eq({a}*({S(v)})**2, {m}*({S(v)})+{S(b)})" for v in (x1, x2)] + [f"Eq({S(x2)}-({S(x1)}), {S(w)})"], fig=fig)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Тэгшитгэлээ өөрөө зохионо. Гарсан шийд бүр нөхцөлд тохирох эсэхийг шалгаарай.", "Write the equation yourself. Check whether every solution fits the conditions."),
         ("Өгөгдөл, график, дүрс, дарааллын бодлогыг квадрат тэгшитгэлд шилжүүлж бодох.", "Turn problems about data, graphs, figures and sequences into quadratic equations."),
         ("Үл мэдэгдэгчийг тэмдэглээд тэгшитгэл зохионо. Бодоод шийд бүрийг нөхцөлөөр шалгана.", "Name the unknown, write the equation, solve it, test the solutions."))


@H.kind("multi-step", 2, [(3, 10, 2, 5), (1, 3, 2, 9), (4, 1, 3, 3)])
def _(p, v, q, M):
    N = 1 + p + q
    c = M * N - v * q
    r = sorted(sp.solve(X ** 2 + p * X - c, X))
    assert len(r) == 2 and all(t.is_integer for t in r)
    for t in r:
        assert len({t * t, t, v}) == 3
    s1, s2 = r
    T = lambda a, b: table([a, "$x^2$", "$x$", f"${v}$"], [[b, "$1$", f"${p}$", f"${q}$"]])
    return P(f"Хүснэгтэд өгөгдлийн утгууд ба давтамжийг өгөв.{T('Утга', 'Давтамж')}Бүх өгөгдлийн дундаж ${M}$. $x$-ийн боломжит бүх утгыг бичээрэй.", f"The table gives the values in a data set and how often each occurs.{T('Value', 'Frequency')}The mean of all the data is ${M}$. Write all the possible values of $x$.",
             ls(s1, s2), [(ls(-s1, -s2), "sign"), (n(max(s1, s2)), "one-lost", ("Өгөгдөл сөрөг байж болно. Нөгөө шийдийг бас шалгаарай.", "Data may be negative. Check the other solution too.")), (n(min(s1, s2)), "one-lost"), (n(M), "copied", ("Энэ нь дундаж. $x$-ийг олоорой.", "That is the mean. Find $x$."))],
             (f"Нийт ${N}$ өгөгдөл тул нийлбэр нь ${N} \\cdot {M} = {N*M}$. $x^2 + {'' if p == 1 else p}x + {v*q} = {N*M}$, ${sf(1, p, -c)} = 0$, $x = {s1}$ эсвэл $x = {s2}$. Хоёул дундаж ${M}$ өгнө.", f"There are ${N}$ numbers, so their sum is ${N} \\cdot {M} = {N*M}$. $x^2 + {'' if p == 1 else p}x + {v*q} = {N*M}$, ${sf(1, p, -c)} = 0$, $x = {s1}$ or $x = {s2}$. Both give the mean ${M}$."),
             ("Давтамжийг тооцож бүх өгөгдлийн нийлбэрийг $x$-ээр бичээрэй.", "Use the frequencies to write the sum of all the data in terms of $x$."),
             [f"Eq(Rational(({t})**2+{p}*({t})+{v*q}, {N}), {M})" for t in r])


@H.kind("figure", 2, [(Q(-1, 2), 5, 12), (-1, 6, 8), (-2, 10, 8)])
def _(m, b, A_):
    r = sorted(sp.solve(X * (m * X + b) - A_, X))
    assert len(r) == 2 and all(v.is_integer for v in r)
    p, q = r
    y1, y2 = m * p + b, m * q + b
    pp = lambda *t: "$" + ",\\ ".join(pt(*v) for v in t) + "$"
    eq = sf(1, Q(b, m), Q(-A_, 1) / m)
    top = int(-b / Q(m)) if -b / Q(m) > b else b
    gx = (-1, 11) if top == 10 else (-1, 7)
    return P(f"$P$ цэг зурагт байгаа $l$ шулуун дээр, нэгдүгээр мөчид байна. $O(0,\\ 0)$ ба $P$ нь талууд нь тэнхлэгүүдтэй параллель тэгш өнцөгтийн эсрэг оройнууд. Тэгш өнцөгтийн талбай ${A_}$. $P$ цэгийн боломжит бүх координатыг бичээрэй.", f"The point $P$ is on the line $l$ in the figure, in the first quadrant. $O(0,\\ 0)$ and $P$ are opposite corners of a rectangle with sides parallel to the axes. The area of the rectangle is ${A_}$. Write the coordinates of all the possible points $P$.",
             pp((p, y1), (q, y2)), [(pp((p, y1)), "one-lost"), (pp((q, y2)), "one-lost"), (pp((p, q), (q, p)) if (p, q) != (p, y1) else pp((p, p), (q, q)), "mixed", ("Хоёр $x$ утгыг цэгийн хоёр координат болгожээ. $y$-ийг шулуунаас олоорой." if (p, q) != (p, y1) else "$y$-ийг шулуунаас олоорой.", "The two values of $x$ were used as the two coordinates. Find $y$ from the line." if (p, q) != (p, y1) else "Find $y$ from the line.")), (pp((p, 0), (q, 0)), "zero-y", ("$P$ цэг $x$ тэнхлэг дээр биш. $y$-ийг шулуунаас олоорой.", "$P$ is not on the $x$-axis. Find $y$ from the line."))],
             (f"Графикаас $l$ нь $y = {lin(m, b)}$. Талбай $x \\cdot y$ тул $x\\left({lin(m, b)}\\right) = {A_}$, ${eq} = 0$, $x = {p}$ эсвэл $x = {q}$. Харгалзах $y$ нь ${y1}$ ба ${y2}$.", f"In the figure $l$ is $y = {lin(m, b)}$. The area is $x \\cdot y$, so $x\\left({lin(m, b)}\\right) = {A_}$, ${eq} = 0$, $x = {p}$ or $x = {q}$. The matching values of $y$ are ${y1}$ and ${y2}$."),
             ("$P$ цэгийн $y$-ийг $x$-ээр илэрхийлээд талбайн тэгшитгэл зохиогоорой.", "Express the $y$ of $P$ in terms of $x$ and write the equation for the area."),
             [f"Eq({v}*({S(m)}*{v}+{b}), {A_})" for v in r], fig=plane(x=gx, y=gx, lines=[(m, b, "l")]))


@H.kind("figure", 3, [(2, -4, 1, -3, 3, 9), (-1, -3, 1, 1, 5, 6), (1, 5, -1, -4, 2, 18)])
def _(h, k, a, xa, xb, A_):
    w = xb - xa
    y = Q(2 * A_, w)
    assert y.q == 1
    N = sum({1: 2, 0: 1, -1: 0}[int(sp.sign(Q(s * y - k) / a))] for s in (1, -1))
    ops = [v for v in (4, 3, 2, 1, 0) if v != N]
    fb = {4: ("$x$ тэнхлэгийн дээр ч, доор ч хоёр цэг байх албагүй. Оройн өндрийг шалгаарай.", "There need not be two points above the $x$-axis and two below it. Check the height of the vertex."), 3: ("Энэ өндөрт орой тохирох эсэхийг шалгаарай.", "Check whether the vertex is at this height."), 2: ("$P$ цэг $x$ тэнхлэгийн дээр ч, доор ч байж болно.", "$P$ may be above the $x$-axis or below it."), 1: ("Параболын тэгш хэмийг ашиглаарай.", "Use the symmetry of the parabola."), 0: ("Ийм өндөртэй цэг бий.", "There are points at this height.")}
    if N == 2:
        fb[1] = ("Парабол тэгш хэмтэй тул нэг өндөрт хоёр цэг байна.", "The parabola is symmetric, so there are two points at one height.")
    part = []
    for s in (1, -1):
        c = Q(s * y - k) / a
        part.append((s * y, c, 2 if c > 0 else 1 if c == 0 else 0))
    mn = "; ".join(f"$y = {v}$ үед $(x {sg(-h)})^2 = {rat(c)}$, цэгийн тоо ${t}$" for v, c, t in part)
    en = "; ".join(f"for $y = {v}$, $(x {sg(-h)})^2 = {rat(c)}$, number of points ${t}$" for v, c, t in part)
    return P(f"Зурагт парабол ба $x$ тэнхлэг дээрх $A$, $B$ цэгийг үзүүлэв. Парабол дээр $P$ цэг авахад $ABP$ гурвалжны талбай ${A_}$ болжээ. Ийм $P$ цэг хэд байгаа вэ? Зургаас гадна орших цэгийг ч тоолно.", f"The figure shows a parabola and the points $A$ and $B$ on the $x$-axis. A point $P$ is taken on the parabola so that the area of triangle $ABP$ is ${A_}$. How many such points $P$ are there? Points outside the picture count too.",
             n(N), [(n(v), "count", fb[v]) for v in ops],
             (f"$AB = {w}$, $\\frac{{1}}{{2}} \\cdot {w} \\cdot |y| = {A_}$ тул $|y| = {y}$. Графикаас $y = {co(a)}(x {sg(-h)})^2 {sg(k)}$. {mn}. Нийт ${N}$.", f"$AB = {w}$ and $\\frac{{1}}{{2}} \\cdot {w} \\cdot |y| = {A_}$, so $|y| = {y}$. From the graph $y = {co(a)}(x {sg(-h)})^2 {sg(k)}$. {en[0].upper() + en[1:]}. In all ${N}$."),
             ("Талбайгаас гурвалжны өндрийг олоод, $P$ тэнхлэгийн дээр ба доор байх хоёр тохиолдлыг үзээрэй.", "Find the height of the triangle from its area, then look at $P$ above the axis and below it."),
             [f"Eq(Rational({w},2)*{y}, {A_})"] + [f"{S(c)} {'>' if t == 2 else '<' if t == 0 else '>='} 0" for _v, c, t in part],
             fig=plane(paths=curve(V(a, h, k), (-6, 6), (-6, 6), n=120), points=[(xa, 0, "A"), (xb, 0, "B")]))


@H.kind("modelling", 3, [(6, 10), (4, 6), (10, 20)])
def _(d, s):
    N = next(k for k in range(1, 100) if k * (k + 1) // 2 > d * k + s)
    assert all(k * (k + 1) // 2 != d * k + s for k in range(1, 100)) and all(k * (k + 1) // 2 < d * k + s for k in range(1, N))
    b, c = 2 * d - 1, 2 * s
    DD = b * b + 4 * c
    r = math.isqrt(DD)
    n0 = next(k for k in range(1, 100) if k * (k + 1) // 2 > d * k)
    n1 = next(k for k in range(1, 100) if k > d)
    ms = lambda k: k * (k + 1) // 2
    T = lambda d0, an, bo: table([d0, "$1$", "$2$", "$3$", "$4$"], [[an, *[f"${ms(k)}$" for k in range(1, 5)]], [bo, *[f"${d*k+s}$" for k in range(1, 5)]]])
    return P(f"Ану, Болд хоёр нэг өдөр ном уншиж эхэлсэн боловч Болд урьд нь хэдэн хуудсыг нь уншчихсан байжээ. Хүснэгтэд өдөр бүрийн эцэст хүртэл уншсан нийт хуудсыг харуулав.{T('Өдөр', 'Ану', 'Болд')}Ану өдөр бүр өмнөх өдрөөсөө нэг хуудас илүү, Болд өдөр бүр ижил тооны хуудас уншина. Анугийн нийт хуудас анх хэдэн өдрийн дараа Болдынхоос их болох вэ? $1 + 2 + \\cdots + n = \\frac{{n(n + 1)}}{{2}}$ гэдгийг ашиглаж болно.", f"Anu and Bold began to read a book on the same day, but Bold had read some of it before. The table shows the total number of pages read by the end of each day.{T('Day', 'Anu', 'Bold')}Every day Anu reads one page more than the day before, and Bold reads the same number of pages. After how many days is Anu's total greater than Bold's for the first time? You may use $1 + 2 + \\cdots + n = \\frac{{n(n + 1)}}{{2}}$.",
             u(N, "өдөр", "days"), [(u(N - 1, "өдөр", "days"), "rounded-down", ("Энэ өдрийн эцэст Болд арай илүү уншсан байна.", "At the end of this day Bold is still ahead.")), (u(n0, "өдөр", "days"), "head-start", ("Болдын урьдчилж уншсан хуудсыг тооцоогүй байна.", "The pages Bold had read before were left out.")), (u(n1, "өдөр", "days"), "daily", ("Энэ нь нэг өдрийн хуудас Болдынхоос анх давах өдөр. Нийт хуудсыг жишнэ.", "That is the first day on which Anu reads more in one day. Compare the totals.")), (u(N + 1, "өдөр", "days"), "one-off", ("Үүнээс өмнөх өдөр аль хэдийн давсан байна.", "She is already ahead one day earlier."))],
             (f"Болд өдөрт ${d}$ хуудас уншдаг, урьд нь ${s}$ хуудас уншсан: $n$ өдрийн дараа ${d}n + {s}$. $\\frac{{n(n + 1)}}{{2}} > {d}n + {s}$, $n^2 - {b}n - {c} > 0$. Эерэг язгуур нь $\\frac{{{b} + \\sqrt{{{DD}}}}}{{2}}$, ${r} < \\sqrt{{{DD}}} < {r+1}$. Шалгавал $n = {N-1}$ үед ${ms(N-1)} < {d*(N-1)+s}$, $n = {N}$ үед ${ms(N)} > {d*N+s}$. Иймд ${N}$ өдөр.", f"Bold reads ${d}$ pages a day and had read ${s}$ before: after $n$ days ${d}n + {s}$. $\\frac{{n(n + 1)}}{{2}} > {d}n + {s}$, $n^2 - {b}n - {c} > 0$. The positive root is $\\frac{{{b} + \\sqrt{{{DD}}}}}{{2}}$, with ${r} < \\sqrt{{{DD}}} < {r+1}$. Check: for $n = {N-1}$, ${ms(N-1)} < {d*(N-1)+s}$, and for $n = {N}$, ${ms(N)} > {d*N+s}$. So ${N}$ days."),
             ("Хоёр нийлбэрийг $n$-ээр бичээд тэнцүү болох үеийг томьёогоор үнэлээрэй.", "Write both totals in terms of $n$ and use the formula to see when they would be equal."),
             [f"{N}*{N+1}/2 > {d}*{N}+{s}", f"{N-1}*{N}/2 < {d}*{N-1}+{s}"])


@H.kind("figure", 3, [(3, -4, 1, 1), (2, 5, -1, 3), (4, -3, Q(1, 2), 2)])
def _(h, k, a, p):
    # f(x^2) = f(px): equal inputs, or inputs with sum 2h
    r = math.isqrt(p * p + 8 * h)
    assert r * r == p * p + 8 * h
    s1, s2 = Q(-p - r, 2), Q(-p + r, 2)
    f = V(a, h, k)
    al = {0, p, s1, s2}
    ex = sp.Poly(sp.expand((X ** 2 - h) ** 2 - (p * X - h) ** 2), X)
    assert set(sp.roots(ex)) == {sp.Integer(int(v)) for v in al}
    px = "x" if p == 1 else f"{p}x"
    rx = (-2, 9) if h == 4 else (-6, 6)
    return P(f"Зурагт $y = f(x)$ параболыг үзүүлэв. $f(x^2) = f({px})$ тэгшитгэлийн бүх шийдийг бичээрэй.", f"The figure shows the parabola $y = f(x)$. Write all the solutions of the equation $f(x^2) = f({px})$.",
             ls(*al), [(ls(0, p), "equal-inputs", (f"Зөвхөн $x^2 = {px}$ үеийг авчээ. Парабол өөр хоёр цэгт ижил утгатай байж болно.", f"This takes only $x^2 = {px}$. A parabola can have the same value at two different inputs.")), (ls(s1, s2), "mirror-only", (f"$x^2$ ба ${px}$ хоорондоо тэнцүү байж бас болно.", f"$x^2$ and ${px}$ can also be equal to each other.")), (ls(*[-v for v in al]), "sign"), (n(h), "halfway", ("Энэ нь параболын тэнхлэг.", "That is the axis of the parabola."))],
             (f"Графикаас тэгш хэмийн тэнхлэг $x = {h}$. Хоёр утга тэнцүү бол $x^2$ ба ${px}$ тэнцүү, эсвэл тэнхлэгийн хоёр талд ижил зайд буюу нийлбэр нь ${2*h}$. $x^2 = {px}$ бол $x = 0$ эсвэл $x = {p}$. $x^2 + {px} = {2*h}$ бол $x = {s1}$ эсвэл $x = {s2}$. Шийдүүд: {ls(*al)}.", f"From the graph the axis of symmetry is $x = {h}$. The two values are equal if $x^2$ and ${px}$ are equal, or if they are equally far from the axis on its two sides, so that their sum is ${2*h}$. If $x^2 = {px}$, then $x = 0$ or $x = {p}$. If $x^2 + {px} = {2*h}$, then $x = {s1}$ or $x = {s2}$. The solutions: {ls(*al)}."),
             ("Парабол ямар хоёр цэгт ижил утгатай байдаг вэ?", "At what two inputs does a parabola have the same value?"),
             [f"Eq((({v})**2-{h})**2, ({p}*({v})-{h})**2)" for v in sorted(al)], fig=plane(x=rx, paths=curve(f, rx, (-6, 6), n=120)))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Тэгшитгэлийг шууд бодохоос өмнө нэмэх, хасах, задлах өнцгийг хайгаарай.", "Before solving directly, look for something to add, subtract or factor."),
         ("Шийдийг өөрийг нь олохгүйгээр шаардлагатай зүйлийг олж, бүхэл тооны нөхцөлийг ашиглах.", "Find what is asked without the solutions themselves, and use conditions on whole numbers."),
         ("Хоёр тэгшитгэлийг хасах, эсвэл бүтэн квадрат ялгаад квадратуудын ялгаврыг задлах нь олон бодлогыг богиносгоно.", "Subtracting two equations, or completing the square and factoring a difference of squares, shortens many problems."))


@Z.kind("multi-step", 4, [((1, -2, -1), (-1, 6, 5)), ((1, 1, -3), (-1, 5, 1)), ((2, -3, 0), (-1, 3, 6))])
def _(f, g):
    # combine so that x^2 disappears
    s, t = -g[0], f[0]
    m, b = Q(s * f[1] + t * g[1], s + t), Q(s * f[2] + t * g[2], s + t)
    assert m.q == b.q == 1
    d = [u_ - v for u_, v in zip(f, g)]
    DD = d[1] ** 2 - 4 * d[0] * d[2]
    assert DD > 0 and math.isqrt(DD) ** 2 != DD
    ln = lambda p, q: f"$y = {lin(p, q)}$"
    mul = ("" if t == 1 else str(t))
    two = "2y" if s + t == 2 else f"{s+t}y"
    sm, sb = s * f[1] + t * g[1], s * f[2] + t * g[2]
    how = ("Хоёр тэгшитгэлийг нэмбэл", "Add the two equations:") if t == 1 else (f"Хоёр дахь тэгшитгэлийг {W(t, 'ins')} үржүүлж эхнийх дээр нэмбэл", f"Multiply the second equation by ${t}$ and add it to the first:")
    return P(f"$y = {sf(*f)}$ ба $y = {sf(*g)}$ параболууд хоёр цэгт огтлолцоно. Эдгээр цэгийг дайрсан шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй. Цэгүүдийг олох шаардлагагүй.", f"The parabolas $y = {sf(*f)}$ and $y = {sf(*g)}$ meet at two points. Write the equation of the line through these two points in the form $y = mx + b$. You do not need to find the points.",
             ln(m, b), [(ln(sm, sb), "not-divided", (f"$y$-ийн коэффициентэд хуваагаагүй байна.", f"The division by the coefficient of $y$ is missing.")), (ln(f[1] - g[1], f[2] - g[2]), "subtracted", ("Хасахад $x^2$ арилаагүй байна. Коэффициентүүдийн тэмдгийг хараарай.", "Subtracting does not remove $x^2$ here. Look at the signs of its coefficients.")), (ln(m, -b) if b else ln(-m, 1), "sign", ("Сул гишүүний тэмдгийг шалгаарай.", "Check the sign of the constant.")), (ln(-m, b), "sign", ("Налалтын тэмдгийг шалгаарай.", "Check the sign of the slope."))],
             (f"Ерөнхий цэг хоёр тэгшитгэлийг хоёуланг нь хангана. {how[0]} $x^2$ арилна: ${two} = {lin(sm, sb)}$, эндээс {ln(m, b)}. Хоёр цэг хоёул энэ шулуун дээр байна.", f"A common point satisfies both equations. {how[1]} $x^2$ disappears and ${two} = {lin(sm, sb)}$, so {ln(m, b)}. Both points lie on this line."),
             ("Хоёр тэгшитгэлийг $x^2$ арилахаар нийлүүлээрэй. Гарсан тэгшитгэл юуны тэгшитгэл вэ?", "Combine the two equations so that $x^2$ disappears. What does the new equation describe?"),
             [f"Eq(expand({s}*({f[0]}*x**2+({f[1]})*x+({f[2]}))+{t}*({g[0]}*x**2+({g[1]})*x+({g[2]}))-{s+t}*(({m})*x+({b}))), 0)", f"{DD} > 0"])


@Z.kind("explain", 5, [40, 50, 99])
def _(N):
    ok = [v for v in range(1, N + 1) if v % 4 in (0, 1)]
    seen = {b * b - 4 * k for b in range(0, 2) for k in range(-N, 1)}
    assert set(ok) == {v for v in seen if 1 <= v <= N}
    assert all((b * b - 4 * a * c) % 4 in (0, 1) for a in range(-4, 5) for b in range(-4, 5) for c in range(-4, 5))
    k = len(ok)
    z, o = N // 4, len([v for v in ok if v % 4 == 1])
    return P(f"$a$, $b$, $c$ бүхэл тоо, $a \\ne 0$. $1$-ээс ${N}$ хүртэлх натурал тоонуудаас хэд нь ямар нэг $ax^2 + bx + c = 0$ тэгшитгэлийн дискриминант байж чадах вэ?", f"$a$, $b$, $c$ are integers and $a \\ne 0$. How many of the natural numbers from $1$ to ${N}$ can be the discriminant of some equation $ax^2 + bx + c = 0$?",
             n(k), [(n(N), "all", ("$2$ гэсэн тоо $b^2 - 4ac$ хэлбэрт бичигдэх эсэхийг шалгаарай.", "Check whether the number $2$ can be written as $b^2 - 4ac$.")), (n(math.isqrt(N)), "squares", ("Дискриминант бүтэн квадрат байх албагүй.", "A discriminant need not be a perfect square.")), (n(z), "even-only", ("$b$ сондгой байх тохиолдлыг орхижээ.", "The case of an odd $b$ was left out.")), (n(N - z), "arith", ("$4$-т хуваахад $2$ эсвэл $3$ үлдэгдэлтэй тоо дискриминант болохгүй.", "A number with remainder $2$ or $3$ on division by $4$ cannot be a discriminant."))],
             (f"$b$ тэгш бол $b^2$ нь $4$-т хуваагдана, сондгой бол $1$ үлдэнэ. Иймд $D = b^2 - 4ac$-г $4$-т хуваахад үлдэгдэл $0$ эсвэл $1$. Ийм тоо бүр тохирно: $a = 1$, $b = 0$ эсвэл $b = 1$ гэж аваад $c$-г тааруулна. $4$-т хуваагдах тоо ${z}$, $1$ үлдэгдэлтэй тоо ${o}$, нийт ${k}$.", f"If $b$ is even, $b^2$ is divisible by $4$; if $b$ is odd, the remainder is $1$. So $D = b^2 - 4ac$ leaves remainder $0$ or $1$ on division by $4$. Every such number works: take $a = 1$, $b = 0$ or $b = 1$, and choose $c$ to fit. There are ${z}$ numbers divisible by $4$ and ${o}$ with remainder $1$, together ${k}$."),
             ("$b^2$-ыг $4$-т хуваахад ямар үлдэгдэл гарч болох вэ?", "What remainders can $b^2$ leave on division by $4$?"),
             [f"Eq(floor(Rational({N},4)) + floor(Rational({N}+3,4)), {k})", "Eq(1-4*1*(-3), 13)"])


@Z.kind("multi-step", 4, [(3, 8), (2, 5), (4, 14)])
def _(p, c):
    ab = p * p - c
    DD = p * p - 4 * ab
    assert DD > 0
    r = [(-p + e * sp.sqrt(DD)) / 2 for e in (1, -1)]
    assert sp.expand(r[0] ** 2 - p * r[1] - c) == 0 and sp.expand(r[1] ** 2 - p * r[0] - c) == 0
    return P(f"Өөр хоёр бодит тоо $a$, $b$ нь $a^2 = {p}b + {c}$ ба $b^2 = {p}a + {c}$ тэнцэтгэлийг хангана. $ab$ үржвэрийг олоорой.", f"Two different real numbers $a$ and $b$ satisfy $a^2 = {p}b + {c}$ and $b^2 = {p}a + {c}$. Find the product $ab$.",
             n(ab), [(n(-p), "halfway", ("Энэ нь $a + b$ нийлбэр.", "That is the sum $a + b$.")), (n(2 * ab), "halfway", ("Энэ нь $2ab$. Хоёрт хуваагаарай.", "That is $2ab$. Halve it.")), (n(2 * c - p * p), "halfway", ("Энэ нь $a^2 + b^2$ нийлбэр.", "That is the sum $a^2 + b^2$.")), (n(-c), "swapped-equal", ("$a$, $b$ нь $x^2 = " + f"{p}x + {c}$ тэгшитгэлийн шийд биш. Энэ тэгшитгэл $a = b$ үед л гарна.", f"$a$ and $b$ are not solutions of $x^2 = {p}x + {c}$. That equation belongs to the case $a = b$."))],
             (f"Хасвал $a^2 - b^2 = {p}(b - a)$, $(a - b)(a + b + {p}) = 0$. $a \\ne b$ тул $a + b = -{p}$. Нэмбэл $a^2 + b^2 = {p}(a + b) + {2*c} = {2*c-p*p}$. $2ab = (a + b)^2 - (a^2 + b^2) = {p*p} {sg(p*p-2*c)} = {2*ab}$, $ab = {ab}$.", f"Subtract: $a^2 - b^2 = {p}(b - a)$, $(a - b)(a + b + {p}) = 0$. Since $a \\ne b$, $a + b = -{p}$. Add: $a^2 + b^2 = {p}(a + b) + {2*c} = {2*c-p*p}$. $2ab = (a + b)^2 - (a^2 + b^2) = {p*p} {sg(p*p-2*c)} = {2*ab}$, $ab = {ab}$."),
             ("Хоёр тэнцэтгэлийг хасаад үржигдэхүүнд задлаарай.", "Subtract the two equalities and factor."),
             [f"Eq(expand((({r[0]}))**2 - {p}*({r[1]}) - {c}), 0)", f"Eq(expand((({r[1]}))**2 - {p}*({r[0]}) - {c}), 0)", f"Eq(expand(({r[0]})*({r[1]})), {ab})"])


@Z.kind("multi-step", 5, [(3, 27), (2, 21), (4, 15)])
def _(h, k):
    c = h * h + k
    good = [v for v in range(1, 2000) if math.isqrt(v * v + 2 * h * v + c) ** 2 == v * v + 2 * h * v + c]
    assert len(good) == 1
    N = good[0]
    m = N + h
    M = math.isqrt(m * m + k)
    fac = [(d, k // d) for d in range(1, k + 1) if d * d < k and k % d == 0]
    rows = "; ".join(f"${d} \\cdot {e}$: $n + {h} = {(e-d)//2}$" for d, e in fac)
    big_ = (k - 1) // 2
    return P(f"$n^2 + {2*h}n + {c}$ нь натурал тооны квадрат байх $n$ натурал тоог олоорой.", f"Find the natural number $n$ for which $n^2 + {2*h}n + {c}$ is the square of a natural number.",
             n(N), [(n(m), "halfway", (f"Энэ нь $n + {h}$-ийн утга.", f"That is the value of $n + {h}$.")), (n(M), "halfway", ("Энэ нь квадрат зэрэгт дэвшүүлсэн натурал тоо, $n$ биш.", "That is the number that is squared, not $n$.")), (n(m + h), "sign", (f"${h}$ тоог хасахын оронд нэмжээ.", f"The ${h}$ was added instead of subtracted.")), (n(0), "condition", ("$n$ натурал тоо байх ёстой.", "$n$ must be a natural number.")), (n(1), "arith")],
             (f"$(n + {h})^2 + {k} = m^2$ гэвэл $(m - n - {h})(m + n + {h}) = {k}$. ${k}$ тоог хоёр натурал тооны үржвэр болгоход {rows}. $n$ натурал байх нь зөвхөн $n + {h} = {m}$ үед: $n = {N}$.", f"Let $(n + {h})^2 + {k} = m^2$. Then $(m - n - {h})(m + n + {h}) = {k}$. Writing ${k}$ as a product of two natural numbers gives {rows}. Only $n + {h} = {m}$ gives a natural number: $n = {N}$."),
             ("Бүтэн квадрат ялгаад хоёр квадратын ялгаврыг үржигдэхүүнд задлаарай.", "Complete the square and factor the difference of two squares."),
             [f"Eq({N}**2+{2*h}*{N}+{c}, {M}**2)", *[f"Eq(({(d+e)//2})**2-({(e-d)//2})**2, {k})" for d, e in fac]])


@Z.kind("reverse", 4, [6, -3, 10])
def _(a):
    k = -1 - a
    e1, e2 = f"x^2 + kx {sg(a)}", f"x^2 {'-' if a < 0 else '+'} {abs(a)}x + k"
    kk = sp.symbols("k")
    assert sp.resultant(X ** 2 + kk * X + a, X ** 2 + a * X + kk, X).subs(kk, k) == 0
    assert set(v for v in sp.solve(sp.resultant(X ** 2 + kk * X + a, X ** 2 + a * X + kk, X), kk) if v.is_real) == {k, a}
    return P(f"${e1} = 0$ ба ${e2} = 0$ тэгшитгэл ерөнхий шийдтэй бөгөөд $k \\ne {a}$. $k$-г олоорой.", f"The equations ${e1} = 0$ and ${e2} = 0$ have a common solution, and $k \\ne {a}$. Find $k$.",
             n(k), [(n(1), "halfway", ("Энэ нь ерөнхий шийд $x$-ийн утга.", "That is the common solution $x$.")), (n(-k), "sign", ("$x$-ийн утгыг орлуулсны дараа тэмдгээ шалгаарай.", "Check the signs after putting in the value of $x$.")), (n(a), "condition", ("Нөхцөлөөр энэ утга хасагдсан. Тэгвэл хоёр тэгшитгэл адилхан болно.", "The condition rules this out. The two equations would be the same.")), (n(-a), "arith", ("Олсон $x$-ийг анхны тэгшитгэлд бүтнээр нь орлуулаарай.", "Put the $x$ you found into every term of the first equation."))],
             (f"Хасвал $(k {sg(-a)})x - (k {sg(-a)}) = 0$, $(k {sg(-a)})(x - 1) = 0$. $k \\ne {a}$ тул $x = 1$. Орлуулбал $1 + k {sg(a)} = 0$, $k = {k}$.", f"Subtract: $(k {sg(-a)})x - (k {sg(-a)}) = 0$, $(k {sg(-a)})(x - 1) = 0$. Since $k \\ne {a}$, $x = 1$. Put it in: $1 + k {sg(a)} = 0$, $k = {k}$."),
             ("Ерөнхий шийд хоёр тэгшитгэлийн ялгаврыг ч хангана.", "The common solution also satisfies the difference of the two equations."),
             [f"Eq(1+({k})+({a}), 0)", f"Eq(1+({a})+({k}), 0)", f"Ne({k}, {a})"])


PARTS = [A, B, C, D, EE, FF, G, H, Z]
