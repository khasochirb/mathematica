# -*- coding: utf-8 -*-
"""Grade 12 · Limits and continuity.

Skill: read a limit from a table, a graph or a rule, find it by substitution,
by cancelling the factor behind 0/0, side by side at a seam, at infinity by
comparing degrees, and use it to decide where a function is continuous.
What goes wrong: f(a) taken for the limit, 0/0 called 0, one side checked and
the other forgotten, c/0 mixed up with 0/0, first coefficients compared
instead of leading ones, a hole not counted as a break.
Can do it: find a parameter from a limit or from continuity, move between a
graph and limit statements both ways, and explain which condition fails.
"""
import math

from bank_kit import WHY, F, P, Part, Q, S, W, big, circle, curve, dec, geo_fig, plane, pt, rat, seg, sg, table

UNIT, PREFIX = "limits-and-continuity", "g12-lc"
TITLE = ("Хязгаар ба тасралтгүй байдал", "Limits & Continuity")
BLURB = ("Хязгаарыг хүснэгт, график, томьёогоор олох, $\\frac{0}{0}$ хэлбэр, нэг талын хязгаар, асимптот, хязгааргүй дэх хязгаар, тасралтгүй байдал ба завсрын утгын теорем.",
         "Limits from tables, graphs and rules, the $\\frac{0}{0}$ form, one-sided limits, asymptotes, limits at infinity, continuity and the Intermediate Value Theorem.")
MASTERY = {
    "skill": ("Хязгаарыг орлуулах, хураах, нэг талаас нь ойртох, зэргийг жиших аргаар олж, функц хаана тасралтгүй болохыг тогтооно.",
              "Find limits by substitution, by cancelling, from one side and by comparing degrees, and decide where a function is continuous."),
    "mistakes": [
        ("$f(a)$ утгыг хязгаар гэж бичих.", "Writing the value $f(a)$ as the limit."),
        ("$\\frac{0}{0}$ хэлбэрийг $0$ эсвэл «хязгаар байхгүй» гэж үзэх.", "Taking the form $\\frac{0}{0}$ for $0$ or for “no limit”."),
        ("Ойртолтын зөвхөн нэг талыг шалгах.", "Checking the approach from one side only."),
        ("$\\frac{c}{0}$ ба $\\frac{0}{0}$ хэлбэрийг андуурах.", "Mixing up the forms $\\frac{c}{0}$ and $\\frac{0}{0}$."),
        ("Хязгааргүйд тэргүүлэх гишүүний биш, эхэнд бичигдсэн гишүүний коэффициентийг жиших.", "Comparing the first written coefficients at infinity, not the leading ones."),
    ],
    "canDo": ("Хязгаар эсвэл тасралтгүй байдлын нөхцөлөөс параметрийг олж, график ба хязгаарын бичлэгийн хооронд хоёр тийш шилжинэ.",
              "Find a parameter from a limit or from continuity, and pass between a graph and limit statements both ways."),
}
WHY.update({
    "value-not-limit": ("Энэ нь функцийн тухайн цэг дээрх утгаас гарсан тоо. Хязгаарыг ойролцоох утгууд тодорхойлно.", "That comes from the value of the function at the point. The limit is set by the values nearby."),
    "zero-form": ("$\\frac{0}{0}$ нь $0$ гэсэн хариу биш. Эхлээд хураах хэрэгтэй.", "$\\frac{0}{0}$ is not the answer $0$. Cancel first."),
    "blow-up": ("Хүртвэр, хуваарь хоёулаа тэг болж байна. Энэ нь хязгаар нь $\\infty$ гэсэн үг биш.", "The numerator and the denominator both become zero. That does not mean the limit is $\\infty$."),
    "wrong-infinity": ("Тэмдэг буруу байна. Хүртвэр ба хуваарийн тэмдгийг тус тусад нь тогтоогоорой.", "The sign is wrong. Work out the signs of the numerator and the denominator separately."),
    "infinity-zero": ("Хуваарь тэг рүү, хүртвэр тэгээс өөр тоо руу ойртоход бутархайн модул хязгааргүй өснө.", "When the denominator goes to zero and the numerator does not, the size of the fraction grows without bound."),
    "sign": ("Тооцоонд нэг тэмдгийг алджээ.", "A sign was lost in the working."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "upside-down": ("Харьцааг урвуу авчээ.", "The ratio is upside down."),
    "not-divided": ("Сүүлд нь үл мэдэгдэгчийн коэффициентэд хуваахаа мартжээ.", "The last division, by the coefficient of the unknown, was forgotten."),
    "one-side": ("Энэ нь зөвхөн нэг талын хязгаар. Нөгөө талыг нь бас шалгана.", "That is the limit from one side only. Check the other side too."),
    "order": ("Дараалал буруу байна. Гурван хязгаарыг тус тусад нь олоод жишээрэй.", "The order is wrong. Find the three limits separately, then compare."),
    "one-of-two": ("Хоёр хариутай. Нэгийг нь орхижээ.", "There are two answers. One is missing."),
    "example": ("Тодорхой нэг функцийн график дээр шалгаарай.", "Test it on the graph of a definite function."),
    "misread": ("Графикийг буруу уншжээ. Дахин хараарай.", "The graph was misread. Look again."),
    "strict": ("Захын утгыг шалгаарай.", "Check the end value."),
})
INF, NINF = "$\\infty$", "$-\\infty$"
SAYINF = ("Хариу нь тоо, $\\infty$ эсвэл $-\\infty$ байж болно.", "The answer may be a number, $\\infty$ or $-\\infty$.")
DNE = ("хязгаар оршин байхгүй", "the limit does not exist")
SAYDNE = ("Хязгаар байхгүй бол «хязгаар оршин байхгүй» гэж бичээрэй.", "If there is none, write “the limit does not exist”.")


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def pl(cs, x="x"):
    """[2, -5, -3] -> 2x^2 - 5x - 3."""
    d, t = len(cs) - 1, ""
    for i, c in enumerate(cs):
        c, e = Q(c), d - i
        if c == 0:
            continue
        v = "" if e == 0 else x if e == 1 else f"{x}^{e}"
        a = v if abs(c) == 1 and v else rat(abs(c)) + v
        t = (("-" if c < 0 else "") + a) if not t else f"{t} {'-' if c < 0 else '+'} {a}"
    return t or "0"


def ps(cs, x="x"):
    d = len(cs) - 1
    return "(" + "+".join(f"({S(c)})*{x}**{d-i}" for i, c in enumerate(cs)) + ")"


def ev(cs, v):
    r = Q(0)
    for c in cs:
        r = r * Q(v) + Q(c)
    return r


def mul(a, b):
    r = [Q(0)] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            r[i + j] += Q(u) * Q(v)
    return r


def lm(a, body, side="", x="x"):
    """The limit in LaTeX, without dollar signs."""
    a = a if isinstance(a, str) else rat(a)
    return f"\\displaystyle\\lim_{{{x} \\to {a}{'^' + side if side else ''}}} {body}"


def cl(a, e, v, side=None, x="x"):
    """A check that the limit of e really is v."""
    a, v = (t if isinstance(t, str) else S(t) for t in (a, v))
    return f"Eq(limit({e}, {x}, {a}{', ' + repr(side) if side else ''}), {v})"


def cs(*rows):
    return "\\begin{cases} " + " \\\\ ".join(f"{e}, & {c}" for e, c in rows) + " \\end{cases}"


def fp(*q):
    return [(float(a), float(b), *r) for a, b, *r in q]


def gr(paths, dots=(), opens=(), x=(-6, 6), y=(-6, 6), **kw):
    if dots:
        kw["points"] = fp(*dots)
    if opens:
        kw["open"] = fp(*opens)
    return plane(x=x, y=y, paths=[fp(*p) for p in paths], **kw)


def pr(a, b):
    return f"${pt(a, b)}$"


def bx(v):
    """x - v as a factor's inside."""
    v = Q(v)
    return "x" if v == 0 else f"x {sg(-v)}"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хязгаарын санаа", "The idea of a limit"),
         ("Хязгаар нь $x$ хоёр талаас ойртоход $f(x)$ ойртох тоо.", "The limit is the number $f(x)$ approaches as $x$ comes near from both sides."),
         ("Хязгаарыг хүснэгт, график, өгүүлбэрээс унших.", "Read a limit from a table, a graph or a story."),
         ("Цэгийн ойролцоох утгуудыг хараарай. Цэг дээрх утга нь хязгаарт нөлөөлөхгүй.", "Look at the values near the point. The value at the point has no effect on the limit."))


@A.kind("figure", 1, [([3, -1], 2, 8), ([1, 0, 0], -1, -2), ([-2, 4], 3, 0)])
def _(c, a, v):
    xs = [a - Q(1, 10), a - Q(1, 100), Q(a), a + Q(1, 100), a + Q(1, 10)]
    ys = [v if x == a else ev(c, x) for x in xs]
    L = ev(c, a)
    t = table(["$x$", *(f"${dec(x)}$" for x in xs)], [["$f(x)$", *(f"${dec(y)}$" for y in ys)]])
    q = f"${lm(a, 'f(x)')}$"
    return P(f"Хүснэгтийг ашиглан {q} хязгаарыг бүхэл тоогоор үнэлээрэй.{t}", f"Use the table to estimate {q} as a whole number.{t}",
             n(L), [(n(v), "value-not-limit"), (f"${dec(ys[1])}$", "arith", (f"Энэ нь хүснэгтийн нэг утга. $x$ цааш ойртоход $f(x)$ өөрчлөгдсөөр байна.", "That is one value from the table. It keeps changing as $x$ comes nearer.")), (n(a), "arith", ("Энэ нь $x$ ойртох тоо. $f(x)$ ойртох тоог асуусан.", "That is the number $x$ approaches. The question is about $f(x)$."))],
             (f"$x$ хоёр талаас ${a}$ тоонд ойртоход $f(x)$ нь ${rat(L)}$ тоонд ойртоно. $f({a}) = {v}$ нь хамаагүй.", f"As $x$ approaches ${a}$ from both sides, $f(x)$ approaches ${rat(L)}$. The value $f({a}) = {v}$ does not matter."),
             (f"$x = {a}$ баганыг таглаад үлдсэн утгуудыг хараарай.", f"Cover the column $x = {a}$ and look at the others."), [cl(a, ps(c), L), f"Ne({v}, {S(L)})"])


@A.kind("figure", 1, [(0, 1, 3, -2), (1, -2, -1, 3), (2, 2, -2, 4)])
def _(i, a, L, v):
    paths = [[[(-5, -3), (1, 3), (5, 1)]], [[(-5, 5), (-2, -1), (4, 2)]], curve(lambda t: t * t / 2 - 4, (-4, 4), (-6, 6))][i]
    q = f"${lm(a, 'f(x)')} - f({a})$"
    return P(f"Зурагт $y = f(x)$ графикийг өгчээ. {q} илэрхийллийн утгыг олоорой.", f"The figure shows the graph of $y = f(x)$. Find the value of {q}.",
             n(L - v), [(n(0), "value-not-limit", ("Хязгаар ба утгыг тэнцүү гэж үзжээ. Энд нэг нь онгорхой, нөгөө нь битүү цэг.", "The limit and the value were taken as equal. Here one is an open point and the other a filled one.")), (n(v - L), "order", ("Хасах дарааллыг сольжээ.", "The subtraction was done in the wrong order.")), (n(L + v), "arith", ("Хоёр тоог нэмжээ. Хасах ёстой.", "The two numbers were added. They should be subtracted."))],
             (f"Хязгаар нь онгорхой цэгийн өндөр ${L}$, утга нь битүү цэгийн өндөр $f({a}) = {v}$. Ялгавар ${L - v}$.", f"The limit is the height of the open point, ${L}$, and the value is the height of the filled point, $f({a}) = {v}$. The difference is ${L - v}$."),
             ("Муруйн дагуу явахад ямар өндөрт очих вэ? Битүү цэг хаана байна вэ?", "What height does the curve lead to? Where is the filled point?"), [f"Eq(({L}) - ({v}), {L-v})", f"Ne({L}, {v})"], fig=gr(paths, [(a, v)], [(a, L)]))


@A.kind("multi-step", 2, [([1, 0, -3], 2, 9, 1), ([-2, 5], -1, 0, 4), ([1, 1, 0], -2, 5, 3)])
def _(c, a, v, b):
    L, M = ev(c, a), ev(c, b)
    f = cs((pl(c), f"x \\ne {a}"), (v, f"x = {a}"))
    q = f"${lm(a, 'f(x)')} + {lm(b, 'f(x)')}$"
    return P(f"$f(x) = {f}$ бол {q} нийлбэрийг олоорой.", f"$f(x) = {f}$. Find the sum {q}.",
             n(L + M), [(n(v + M), "value-not-limit"), (n(L), "arith", ("Энэ нь зөвхөн эхний хязгаар.", "That is only the first limit.")), (n(M), "arith", (f"Энэ нь зөвхөн хоёр дахь хязгаар. $x \\to {a}$ үед ч хязгаар бий.", f"That is only the second limit. There is a limit as $x \\to {a}$ as well.")), (n(L - M), "sign")],
             (f"$x \\ne {a}$ үеийн дүрмийг хоёуланд нь хэрэглэнэ: ${rat(L)} {sg(M)} = {rat(L+M)}$.", f"Both limits use the rule for $x \\ne {a}$: ${rat(L)} {sg(M)} = {rat(L+M)}$."),
             (f"$x \\to {a}$ үед $x$ нь ${a}$ тоотой тэнцэх үү?", f"When $x \\to {a}$, is $x$ ever equal to ${a}$?"), [cl(a, ps(c), L), cl(b, ps(c), M), f"Ne({v}, {S(L)})"])


@A.kind("figure", 2, [(0, 2), (1, 3), (2, 4)])
def _(i, a):
    c, who = [([5, 0, 0], ("Унаж буй чулууны", "of a falling stone")), ([2, 0, 0], ("Налуугаар өнхрөх бөмбөгний", "of a ball rolling down a slope")), ([-2, 20, 0], ("Тоормослож буй машины", "of a braking car"))][i]
    pos = lambda t: ev(c, t)
    iv = [(a - Q(1, 10), a), (a - Q(1, 100), a), (a, a + Q(1, 100)), (a, a + Q(1, 10))]
    av = [(pos(q) - pos(p)) / (q - p) for p, q in iv]
    L = 2 * c[0] * a + c[1]
    assert L > 0
    rows = [[f"${dec(p)}$", f"${dec(q)}$", f"${dec(r)}$"] for (p, q), r in zip(iv, av)]
    T = [table(h, rows) for h in (["Эхлэл, с", "Төгсгөл, с", "Дундаж хурд, м/с"], ["From, s", "To, s", "Average speed, m/s"])]
    return P(f"{who[0]} богино хугацаан дахь дундаж хурдыг хүснэгтэд өгчээ. $t = {a}$ с агшин дахь хурдыг м/с-ээр, бүхэл тоогоор үнэлээрэй.{T[0]}", f"The table gives the average speed {who[1]} over short times. Estimate its speed at the moment $t = {a}$ s, in m/s, as a whole number.{T[1]}",
             n(L), [(f"${dec(av[2])}$", "arith", (f"Энэ нь ${dec(iv[2][0])}$ ба ${dec(iv[2][1])}$ секундийн хоорондох дундаж хурд. Хугацаа богиносоход тоо өөрчлөгдсөөр байна.", f"That is the average speed between ${dec(iv[2][0])}$ s and ${dec(iv[2][1])}$ s. The number still changes as the time gets shorter.")),
                    (f"${dec(av[0])}$", "one-side", ("Энэ нь зөвхөн нэг мөрийн утга. Хоёр талын мөрүүд ямар тоонд ойртож байна вэ?", "That is the value of a single row. What number do the rows from both sides approach?")), (n(pos(a) / a), "arith", ("Энэ нь хөдөлгөөний эхнээс авсан дундаж хурд.", "That is the average speed from the very start."))],
             (f"Хугацаа богиносох тусам дундаж хурд ${dec(av[1])}$ ба ${dec(av[2])}$ болж, хоёр талаас ${L}$ тоонд ойртоно.", f"As the time gets shorter the average speeds become ${dec(av[1])}$ and ${dec(av[2])}$. From both sides they approach ${L}$."),
             (f"$t = {a}$ агшны өмнөх ба дараах мөрүүдийг харьцуулаарай.", f"Compare the rows just before and just after $t = {a}$."), [cl(0, f"(({c[0]})*({a}+h)**2+({c[1]})*({a}+h) - ({pos(a)}))/h", L, x="h")])


@A.kind("reverse", 3, [(5, -3, 2, Q(1, 10)), (-4, 1, 3, Q(1, 5)), (8, 3, -1, Q(1, 25))])
def _(m, b, a, e):
    L = m * a + b
    d = e / abs(m)
    q = lm(a, f"({pl([m, b])}) = {L}")
    return P(f"${q}$. ${pl([m, b])}$ ба ${L}$ хоёрын зөрүүний модул ${dec(e)}$ тооноос бага байхын тулд $x$ ба ${a}$ хоёрын зай ямар тооноос бага байх ёстой вэ? Ийм хамгийн их тоог аравтын бутархайгаар бичээрэй.", f"${q}$. How near to ${a}$ must $x$ be, so that ${pl([m, b])}$ is less than ${dec(e)}$ away from ${L}$? Write the largest number that the distance has to stay below, as a decimal.",
             f"${dec(d)}$", [(f"${dec(e)}$", "arith", ("Энэ нь $y$-ийн зөрүү. $x$-ийн зай үүнээс өөр.", "That is the distance in $y$. The distance in $x$ is different.")), (f"${dec(e*abs(m))}$", "upside-down", (f"$x$-ийн зай ${abs(m)}$ дахин бага байх ёстой. Үржүүлэхгүй, хуваана.", f"The distance in $x$ must be ${abs(m)}$ times smaller. Divide, do not multiply.")), (f"${dec(2*d)}$", "arith", ("Энэ нь хоёр талын зайн нийлбэр. Нэг талын зайг асуусан.", "That is both sides added together. The distance on one side is wanted."))],
             (f"$|{pl([m, b])} {sg(-L)}| = {abs(m)}|{bx(a)}|$. ${abs(m)}|{bx(a)}| < {dec(e)}$ тул $|{bx(a)}| < {dec(d)}$.", f"$|{pl([m, b])} {sg(-L)}| = {abs(m)}|{bx(a)}|$. Since ${abs(m)}|{bx(a)}| < {dec(e)}$, $|{bx(a)}| < {dec(d)}$."),
             ("$x$ нэг нэгжээр өөрчлөгдөхөд илэрхийлэл хэдэн нэгжээр өөрчлөгдөх вэ?", "By how much does the expression change when $x$ changes by one unit?"), [f"Eq({abs(m)}*{S(d)}, {S(e)})", f"Eq(({m})*({a})+({b}), {L})"])


def ngon(k, r=3.0, out=False):
    R_ = r / math.cos(math.pi / k) if out else r
    p = {f"p{i}": (R_ * math.cos(2 * math.pi * i / k + math.pi / 2), R_ * math.sin(2 * math.pi * i / k + math.pi / 2)) for i in range(k)}
    return geo_fig({"O": (0, 0), **p}, [circle("O", r), *[seg(f"p{i}", f"p{(i+1) % k}") for i in range(k)]], show=("O",))


@A.kind("recall", 2, [(0, 5, 6), (1, 3, 8), (2, 4, 5)])
def _(i, r, k):
    where = [("тойрогт зөв $n$ өнцөгт багтжээ", "A regular polygon with $n$ sides is inscribed in"), ("тойрогт зөв $n$ өнцөгт багтжээ", "A regular polygon with $n$ sides is inscribed in"), ("тойргийг зөв $n$ өнцөгт багтаажээ", "A regular polygon with $n$ sides is drawn around")][i]
    area = i == 1
    what = [("периметр", "perimeter"), ("талбай", "area"), ("периметр", "perimeter")][i]
    u = (" см$^2$", " cm$^2$") if area else (" см", " cm")
    un = ("квадрат сантиметрээр", "in square centimetres") if area else ("сантиметрээр", "in centimetres")
    good, other = (r * r, 2 * r) if area else (2 * r, r * r)
    e = {0: f"2*{r}*n*sin(pi/n)", 1: f"{r}**2*n*sin(2*pi/n)/2", 2: f"2*{r}*n*tan(pi/n)"}[i]
    return P(f"Радиус нь ${r}$ см {where[0]}. Зурагт $n = {k}$ үеийг үзүүлэв. $n \\to \\infty$ үед олон өнцөгтийн {what[0]} ямар тоонд ойртох вэ? Хариуг {un[0]}, $\\pi$-тэй бичээрэй.", f"{where[1]} a circle of radius ${r}$ cm. The figure shows $n = {k}$. What number does the {what[1]} of the polygon approach as $n \\to \\infty$? Answer {un[1]}, with $\\pi$ in it.",
             f"${good}\\pi$", [(f"${other}\\pi$", "arith", ("Тойргийн урт ба дугуйн талбайн томьёог сольжээ.", "The formulas for the length of a circle and the area of a disc were swapped.")), (INF, "example", ("Талын тоо өсөх боловч тал бүр богиносно. Олон өнцөгт дугуйгаас холдохгүй.", "The number of sides grows, but each side gets shorter. The polygon stays close to the circle.")), (f"${r}\\pi$", "arith", ("Радиусыг томьёонд буруу орлуулжээ.", "The radius was put into the formula wrongly."))],
             ("Талын тоо өсөхөд олон өнцөгт дугуйд хүссэнээрээ ойртоно. " + (f"Дугуйн талбай $\\pi \\cdot {r}^2 = {good}\\pi$." if area else f"Тойргийн урт $2\\pi \\cdot {r} = {good}\\pi$."), "With more sides the polygon comes as near to the circle as we like. " + (f"The area of the disc is $\\pi \\cdot {r}^2 = {good}\\pi$." if area else f"The length of the circle is $2\\pi \\cdot {r} = {good}\\pi$.")),
             ("$n$ маш том үед олон өнцөгт ямар дүрстэй бараг ижил харагдах вэ?", "When $n$ is very large, what shape does the polygon look like?"), [f"Eq(limit({e}, n, oo), {good}*pi)"], fig=ngon(k, out=i == 2))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Шууд орлуулах ба хязгаарын чанарууд", "Substitution and limit laws"),
         ("Хуваарь тэг болохгүй бол $x$-ийн оронд тоог нь шууд орлуулна.", "If the denominator does not become zero, put the number in place of $x$."),
         ("Хязгаарыг шууд орлуулгаар ба хязгаарын чанараар олох.", "Find limits by direct substitution and by the limit laws."),
         ("Нийлбэр, ялгавар, үржвэр, ногдворын хязгаарыг хэсэг бүрийн хязгаараас олно.", "The limit of a sum, difference, product or quotient comes from the limits of its parts."))


@B.kind("direct", 1, [([1, 0, -5, 1], -2), ([-1, 2, 4], -3), ([1, 1, -1, 2], -3)])
def _(c, a):
    L, d = ev(c, a), len(c) - 1
    flip = ev([-c[0], *c[1:]], a)
    pw = f"{'-' if c[0] < 0 else ''}({a})^{d}"
    return P(f"${lm(a, f'({pl(c)})')}$ хязгаарыг олоорой.", f"Find ${lm(a, f'({pl(c)})')}$.",
             n(L), [(n(ev(c, -a)), "sign", (f"$x = {-a}$ орлуулжээ. Харин $x \\to {a}$.", f"That puts in $x = {-a}$, but $x \\to {a}$.")), (n(flip), "sign", (f"${pw} = {rat(c[0]*a**d)}$. Энэ гишүүний тэмдгийг алджээ.", f"${pw} = {rat(c[0]*a**d)}$. The sign of this term was lost.")), (n(L - c[-1]), "arith", ("Сул гишүүнийг мартжээ.", "The constant term was forgotten."))],
             (f"Олон гишүүнт тул орлуулна: $x = {a}$ үед ${pl(c)} = {rat(L)}$.", f"This is a polynomial, so substitute: at $x = {a}$, ${pl(c)} = {rat(L)}$."),
             ("Сөрөг тоог хаалттай нь орлуулаарай.", "Substitute the negative number with its brackets."), [cl(a, ps(c), L)])


TRIG = [("\\frac{\\pi}{2}", "pi/2", "\\frac{\\sin x}{1 + \\cos x}", "sin(x)/(1+cos(x))", "1", "\\frac{1}{1 + 0} = 1",
         [("0", "$\\sin\\frac{\\pi}{2} = 1$, $\\cos\\frac{\\pi}{2} = 0$. Хоёр утгыг сольжээ.", "$\\sin\\frac{\\pi}{2} = 1$ and $\\cos\\frac{\\pi}{2} = 0$. The two values were swapped."),
          ("\\frac{1}{2}", "$\\cos\\frac{\\pi}{2}$ нь $1$ биш, $0$.", "$\\cos\\frac{\\pi}{2}$ is $0$, not $1$."), ("\\frac{\\pi}{2}", "Энэ нь $x$ ойртох тоо.", "That is the number $x$ approaches.")]),
        ("\\frac{\\pi}{6}", "pi/6", "4\\cos^2 x", "4*cos(x)**2", "3", "4 \\cdot \\left(\\frac{\\sqrt{3}}{2}\\right)^2 = 3",
         [("1", "$\\cos\\frac{\\pi}{6} = \\frac{\\sqrt{3}}{2}$. Синусын утгыг авчээ.", "$\\cos\\frac{\\pi}{6} = \\frac{\\sqrt{3}}{2}$. The value of the sine was used."),
          ("2\\sqrt{3}", "Косинусыг квадрат зэрэгт дэвшүүлэхээ мартжээ.", "The cosine was not squared."), ("\\frac{3}{4}", "$4$-өөр үржүүлэхээ мартжээ.", "The factor $4$ was forgotten.")]),
        ("\\frac{\\pi}{6}", "pi/6", "(2\\sin x + \\cos 2x)", "2*sin(x)+cos(2*x)", "\\frac{3}{2}", "2 \\cdot \\frac{1}{2} + \\frac{1}{2} = \\frac{3}{2}",
         [("1 + \\frac{\\sqrt{3}}{2}", "Косинусын дотор $2x = \\frac{\\pi}{3}$ байх ёстой.", "Inside the cosine there must be $2x = \\frac{\\pi}{3}$."),
          ("1 + \\sqrt{3}", "$\\cos 2x$ нь $2\\cos x$ биш.", "$\\cos 2x$ is not $2\\cos x$."), ("\\sqrt{3} + \\frac{1}{2}", "$\\sin\\frac{\\pi}{6} = \\frac{1}{2}$, харин $\\frac{\\sqrt{3}}{2}$ биш.", "$\\sin\\frac{\\pi}{6}$ is $\\frac{1}{2}$, not $\\frac{\\sqrt{3}}{2}$.")])]


@B.kind("recall", 2, [0, 1, 2])
def _(i):
    a, sa, f, sf, v, w, bad = TRIG[i]
    return P(f"${lm(a, f)}$ хязгаарын яг утгыг олоорой.", f"Find the exact value of ${lm(a, f)}$.",
             f"${v}$", [(f"${b}$", "arith", (mn, en)) for b, mn, en in bad],
             (f"Синус ба косинус хаа сайгүй тасралтгүй тул орлуулна: ${w}$.", f"Sine and cosine are continuous everywhere, so substitute: ${w}$."),
             ("Онцгой өнцгийн яг утгыг санаарай.", "Recall the exact values of the special angles."), [f"Eq(limit({sf}, x, {sa}), {v.replace(chr(92)+'frac{3}{2}', 'Rational(3,2)')})"])


LAWS = [("(2f(x) - f(x)g(x))", 3, -2, 12, "2 \\cdot 3 - 3 \\cdot (-2) = 12", "2*u-u*v",
         [(0, "Сөрөг тоог хасах нь нэмэхтэй адил: $-3 \\cdot (-2) = 6$.", "Taking away a negative adds: $-3 \\cdot (-2) = 6$."), (8, "Үржвэрт $f(x)$-ийн хязгаарыг орхижээ.", "The limit of $f(x)$ was left out of the product."), (9, "Эхний гишүүний $2$-ыг мартжээ.", "The $2$ of the first term was forgotten.")]),
        ("(f(x)^2 + 3g(x))", -4, 2, 22, "(-4)^2 + 3 \\cdot 2 = 22", "u**2+3*v",
         [(-10, "$(-4)^2 = 16$, харин $-16$ биш.", "$(-4)^2$ is $16$, not $-16$."), (-2, "Квадрат зэргийг $2$-оор үржүүлэх гэж уншжээ.", "The square was read as multiplying by $2$."), (18, "$g(x)$-ийн $3$ коэффициентийг мартжээ.", "The coefficient $3$ of $g(x)$ was forgotten.")]),
        ("\\frac{f(x) - g(x)}{f(x)g(x)}", 6, -3, Q(-1, 2), "\\frac{6 - (-3)}{6 \\cdot (-3)} = -\\frac{1}{2}", "(u-v)/(u*v)",
         [(Q(1, 2), "Хуваарийн тэмдгийг алджээ.", "The sign of the denominator was lost."), (Q(-1, 6), "$6 - (-3) = 9$, харин $3$ биш.", "$6 - (-3)$ is $9$, not $3$."), (-2, "Бутархайг урвуу авчээ.", "The fraction is upside down.")])]


@B.kind("direct", 2, [0, 1, 2])
def _(i):
    e, u, v, r, w, s, bad = LAWS[i]
    a = [2, 5, -1][i]
    f, g = lm(a, f"f(x) = {u}"), lm(a, f"g(x) = {v}")
    return P(f"${f}$, ${g}$ бол ${lm(a, e)}$ хязгаарыг олоорой.", f"${f}$ and ${g}$. Find ${lm(a, e)}$.",
             n(r), [(n(b), "arith", (mn, en)) for b, mn, en in bad],
             (f"Хэсэг бүрийн хязгаарыг орлуулна: ${w}$.", f"Put in the limit of each part: ${w}$."),
             ("$f(x)$ ба $g(x)$-ийн оронд хязгаарыг нь бичээрэй.", "Write the limits in place of $f(x)$ and $g(x)$."), [f"Eq(({s}).subs([(u, {u}), (v, {v})]), {S(r)})"])


@B.kind("figure", 3, [([(-5, -2), (2, 4), (5, 1)], 2, 4, -1, 1, -5), ([(-5, 4), (-1, -2), (4, 3)], -1, -2, 5, -1, 2), ([(-5, -5), (1, -4), (5, 4)], 1, -4, 5, 2, -4)])
def _(p, a, L, v, m, b):
    g = m * a + b
    q = f"${lm(a, 'f(x)g(x)')}$"
    return P(f"Зурагт $f$-ийн графикийг үргэлжилсэн шугамаар, $g$-ийн графикийг тасархай шулуунаар зуржээ. {q} хязгаарыг олоорой.", f"The graph of $f$ is solid and the graph of $g$ is the dashed line. Find {q}.",
             n(L * g), [(n(v * g), "value-not-limit", (f"$f({a})$ утгыг авчээ. $f$-ийн хязгаар нь онгорхой цэгийн өндөр.", f"The value $f({a})$ was used. The limit of $f$ is the height of the open point.")), (n(L + g), "arith", ("Хоёр хязгаарыг нэмжээ. Үржүүлэх ёстой.", "The two limits were added. They should be multiplied.")), (n(L), "arith", ("Энэ нь зөвхөн $f$-ийн хязгаар.", "That is the limit of $f$ alone."))],
             (f"$x \\to {a}$ үед $f(x) \\to {L}$, $g(x) \\to {g}$. Үржвэр нь ${L} \\cdot {('(%d)' % g) if g < 0 else g} = {L*g}$.", f"As $x \\to {a}$, $f(x) \\to {L}$ and $g(x) \\to {g}$. The product is ${L} \\cdot {('(%d)' % g) if g < 0 else g} = {L*g}$."),
             ("График бүр ямар өндөрт хүргэж байгааг тусад нь уншаарай.", "Read separately what height each graph leads to."), [f"Eq(({L})*(({m})*({a})+({b})), {L*g})"], fig=gr([p], [(a, v)], [(a, L)], lines=[(m, b, None, True)]))


@B.kind("reverse", 2, [(3, -1, 14), (-2, 5, 3), (4, -6, -2)])
def _(a, c, L):
    k = Q(L - a * a - c, a)
    return P(f"${lm(a, f'(x^2 + kx {sg(c)}) = {L}')}$ бол $k$-г олоорой.", f"${lm(a, f'(x^2 + kx {sg(c)}) = {L}')}$. Find $k$.",
             n(k), [(n(L - a * a - c), "not-divided"), (n(-k), "sign"), (n(Q(L - a * a + c, a)), "sign", ("Сул гишүүнийг нөгөө талд гаргахад тэмдгийг нь солиогүй байна.", "The constant kept its sign when it was moved to the other side."))],
             (f"Орлуулбал ${a*a} {'-' if a < 0 else '+'} {abs(a)}k {sg(c)} = {L}$, эндээс $k = {k}$.", f"Substituting gives ${a*a} {'-' if a < 0 else '+'} {abs(a)}k {sg(c)} = {L}$, so $k = {k}$."),
             (f"$x = {a}$ орлуулаад $k$-гийн тэгшитгэл бичээрэй.", f"Put in $x = {a}$ and write an equation for $k$."), [cl(a, f"x**2+({k})*x+({c})", L)])


@B.kind("reverse", 2, [(3, 2, 11), (2, -3, -17), (5, 1, 9)])
def _(m, a, L):
    r = Q(L + a * a, m)
    return P(f"${lm(a, f'({m}f(x) - x^2) = {L}')}$ бол ${lm(a, 'f(x)')}$ хязгаарыг олоорой.", f"${lm(a, f'({m}f(x) - x^2) = {L}')}$. Find ${lm(a, 'f(x)')}$.",
             n(r), [(n(Q(L - a * a, m)), "sign", (f"$x^2$-ийн хязгаар ${a*a}$ хасагдсан тул нөгөө талд нэмэгдэнэ.", f"The limit of $x^2$, which is ${a*a}$, is subtracted, so it is added on the other side.")), (n(L + a * a), "not-divided"), (n(Q(L, m)), "arith", ("$x^2$-ийн хязгаарыг тооцоогүй байна.", "The limit of $x^2$ was not taken into account."))],
             (f"$f(x)$-ийн хязгаарыг $A$ гэвэл ${m}A - {a*a} = {L}$, эндээс $A = {r}$.", f"Let $A$ be the limit of $f(x)$. Then ${m}A - {a*a} = {L}$, so $A = {r}$."),
             ("Мэдэгдэхгүй хязгаарыг нэг үсгээр тэмдэглээрэй.", "Name the unknown limit with a letter."), [f"Eq({m}*({r}) - ({a})**2, {L})"])


CH = [((-1, "(x^2 - 2x)", "x**2-2*x", 3), (0, "\\frac{x^2 + 5}{x + 2}", "(x**2+5)/(x+2)", Q(5, 2)), (9, "(\\sqrt{x} - 1)", "sqrt(x)-1", 2)),
      ((-2, "x^3", "x**3", -8), (3, "(-x^2)", "-x**2", -9), (1, "\\frac{x - 8}{x + 1}", "(x-8)/(x+1)", Q(-7, 2))),
      ((-1, "(x^2 + x)", "x**2+x", 0), ("\\pi", "\\cos x", "cos(x)", -1), (2, "\\frac{1 - x}{x + 1}", "(1-x)/(x+1)", Q(-1, 3)))]


@B.kind("compare", 3, [0, 1, 2])
def _(i):
    t = CH[i]
    d = dict(zip("abc", (q[3] for q in t)))
    o = sorted("abc", key=lambda k: d[k])
    J = lambda s: f"${' < '.join(s)}$"
    txt = [f"${k} = {lm(q[0], q[1])}$" for k, q in zip("abc", t)]
    vals = [f"${k} = {rat(d[k])}$" for k in "abc"]
    return P(f"{txt[0]}, {txt[1]}, {txt[2]}. $a$, $b$, $c$ тоог $<$ тэмдгээр өсөх дарааллаар бичээрэй.", f"{txt[0]}, {txt[1]}, {txt[2]}. Write $a$, $b$, $c$ in increasing order with $<$ signs.",
             J(o), [(J(o[::-1]), "order", ("Буурах дарааллаар бичжээ.", "That is the decreasing order.")), (J([o[1], o[0], o[2]]), "order"), (J([o[0], o[2], o[1]]), "order")],
             (f"{', '.join(vals)}. Иймд {J(o)}.", f"{', '.join(vals)}. So {J(o)}."),
             ("Гурвууланд нь шууд орлуулж болно.", "Direct substitution works in all three."), [cl("pi" if q[0] == "\\pi" else q[0], q[2], q[3]) for q in t])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Тодорхой бус хэлбэр", "The indeterminate form"),
         ("Орлуулахад $\\frac{0}{0}$ гарвал нийтлэг үржигдэхүүнийг хураагаад дахин орлуулна.", "If substitution gives $\\frac{0}{0}$, cancel the common factor and substitute again."),
         ("$\\frac{0}{0}$ хэлбэрийн хязгаарыг хялбарчилж олох.", "Find a limit of the form $\\frac{0}{0}$ by simplifying."),
         ("$x \\to a$ үед $\\frac{0}{0}$ гарвал хүртвэр, хуваарь хоёуланд нь $(x - a)$ үржигдэхүүн бий.", "If $x \\to a$ gives $\\frac{0}{0}$, both parts of the fraction have the factor $(x - a)$."))


@C.kind("stripped-drill", 1, [(3, -2, -1), (-4, 1, 2), (2, -5, -1)])
def _(p, q, r):
    N, D = mul([1, -p], [1, -q]), mul([1, -p], [1, -r])
    f = lm("a", F(pl(N), pl(D)))
    return P(f"${f}$ хязгаарт $x = a$ орлуулахад $\\frac{{0}}{{0}}$ хэлбэр гарна. $a$-г олоорой. Хязгаарыг бодох шаардлагагүй.", f"Putting $x = a$ into ${f}$ gives the form $\\frac{{0}}{{0}}$. Find $a$. You do not have to find the limit.",
             n(p), [(n(q), "zero-form", (f"$x = {q}$ үед зөвхөн хүртвэр тэг болно. Энэ нь $\\frac{{0}}{{c}} = 0$.", f"At $x = {q}$ only the numerator is zero. That is $\\frac{{0}}{{c}} = 0$.")), (n(r), "infinity-zero", (f"$x = {r}$ үед зөвхөн хуваарь тэг болно. Энэ нь $\\frac{{c}}{{0}}$ хэлбэр.", f"At $x = {r}$ only the denominator is zero. That is the form $\\frac{{c}}{{0}}$.")), (n(-p), "sign", ("Хаалт ямар $x$-д тэг болохыг шалгаарай.", "Check which $x$ makes the bracket zero."))],
             (f"$\\frac{{({bx(p)})({bx(q)})}}{{({bx(p)})({bx(r)})}}$. Хоёуланг нь тэг болгох тоо $a = {p}$.", f"$\\frac{{({bx(p)})({bx(q)})}}{{({bx(p)})({bx(r)})}}$. The number that makes both zero is $a = {p}$."),
             ("Хүртвэр, хуваарийг үржигдэхүүн болгон задлаарай.", "Factor the numerator and the denominator."), [f"Eq({ps(N)}.subs(x, {p}), 0)", f"Eq({ps(D)}.subs(x, {p}), 0)", f"Ne({ps(D)}.subs(x, {q}), 0)", f"Ne({ps(N)}.subs(x, {r}), 0)"])


@C.kind("direct", 2, [(2, 1, 3, -3), (1, -6, -2, 0), (3, -2, 1, -4)])
def _(m, k, p, r):
    N, D = mul([m, k], [1, -p]), mul([1, -p], [1, -r])
    L = Q(m * p + k, p - r)
    f = F(pl(N), pl(D))
    dn = f"x({bx(p)})" if r == 0 else f"({bx(p)})({bx(r)})"
    return P(f"${lm(p, f)}$ хязгаарыг олоорой.", f"Find ${lm(p, f)}$.",
             n(L), [("$0$", "zero-form"), (n(m), "arith", (f"Тэргүүлэх коэффициентүүдийг жиших арга $x \\to \\infty$ үед хэрэгтэй. Энд $x \\to {p}$.", f"Comparing leading coefficients is for $x \\to \\infty$. Here $x \\to {p}$.")), (n(1 / L), "upside-down"), (INF, "blow-up")],
             (f"$\\frac{{({pl([m, k])})({bx(p)})}}{{{dn}}} = {F(pl([m, k]), bx(r))}$. $x = {p}$ орлуулбал ${rat(L)}$.", f"$\\frac{{({pl([m, k])})({bx(p)})}}{{{dn}}} = {F(pl([m, k]), bx(r))}$. At $x = {p}$ this is ${rat(L)}$."),
             (f"Хүртвэр, хуваарь хоёуланд нь $({bx(p)})$ үржигдэхүүн бий.", f"Both the numerator and the denominator have the factor $({bx(p)})$."), [cl(p, f"{ps(N)}/{ps(D)}", L)])


@C.kind("multi-step", 2, [(3, -2, 2), (-1, 4, 1), (5, 0, 5)])
def _(p, q, k):
    N, D = mul([1, -p], [1, -q]), [k, -k * p]
    y = Q(p - q, k)
    f = F(pl(N), pl(D))
    simp = f"\\frac{{{bx(q)}}}{{{k}}}" if k > 1 else bx(q)
    return P(f"$f(x) = {f}$ функцийн график нэг цоорхойтой. Цоорхойн координатыг бичээрэй.", f"The graph of $f(x) = {f}$ has one hole. Write its coordinates.",
             pr(p, y), [(pr(p, 0), "zero-form", ("$\\frac{0}{0}$ гэдэг нь $y = 0$ гэсэн үг биш. Хураасны дараа орлуулна.", "$\\frac{0}{0}$ does not mean $y = 0$. Substitute after cancelling.")), (pr(q, 0), "arith", ("Энэ цэгт график $x$ тэнхлэгийг огтолно. Цоорхой биш.", "There the graph crosses the $x$-axis. It is not a hole.")), (pr(p, k * y), "arith", (f"Хуваарийн ${k}$ үржигдэхүүнийг мартжээ.", f"The factor ${k}$ of the denominator was forgotten.")), (pr(p, -y), "sign")],
             (f"$x \\ne {p}$ үед $f(x) = {simp}$. $x \\to {p}$ үеийн хязгаар ${rat(y)}$ тул цоорхой ${pt(p, y)}$ цэгт байна.", f"For $x \\ne {p}$, $f(x) = {simp}$. The limit as $x \\to {p}$ is ${rat(y)}$, so the hole is at ${pt(p, y)}$."),
             ("Ямар $x$-д хүртвэр, хуваарь зэрэг тэг болох вэ? Тэнд хязгаар нь хэд вэ?", "For which $x$ are the numerator and the denominator both zero? What is the limit there?"), [cl(p, f"{ps(N)}/{ps(D)}", y)])


@C.kind("figure", 3, [(2, 1), (-1, 3), (3, -2)])
def _(a, m):
    e = lambda u, v: f"${pl(mul([1, u], [1, v]))}$"
    t = f"f(x) = \\frac{{x^2 + bx + c}}{{{bx(a)}}}"
    return P(f"Зурагт ${t}$ функцийн графикийг өгчээ. $b$, $c$ тоог олж, хүртвэрийг $x^2 + bx + c$ хэлбэрээр бичээрэй.", f"The figure shows the graph of ${t}$. Find $b$ and $c$, and write the numerator in the form $x^2 + bx + c$.",
             e(-a, m), [(e(a, m), "sign", (f"Хураагдах үржигдэхүүн $({bx(a)})$ байх ёстой.", f"The factor that cancels must be $({bx(a)})$.")), (e(-a, -m), "sign", (f"Шулууны тэгшитгэлийг дахин уншаарай. $y$ тэнхлэгийг ${m}$ дээр огтолж байна.", f"Read the line again. It meets the $y$-axis at ${m}$.")), (f"${bx(-m)}$", "arith", ("Энэ нь шулууны тэгшитгэл. Хүртвэр нь шулуун ба хуваарийн үржвэр.", "That is the rule of the line. The numerator is the line times the denominator."))],
             (f"График нь $y = {bx(-m)}$ шулуун, зөвхөн $x = {a}$ дээр цоорхойтой. Хүртвэр $({bx(-m)})({bx(a)}) = {pl(mul([1, -a], [1, m]))}$.", f"The graph is the line $y = {bx(-m)}$ with a hole at $x = {a}$. The numerator is $({bx(-m)})({bx(a)}) = {pl(mul([1, -a], [1, m]))}$."),
             ("Шулууны тэгшитгэлийг бичээд хуваариар үржүүлээрэй.", "Write the equation of the line and multiply it by the denominator."), [f"Eq(simplify({ps(mul([1, -a], [1, m]))}/(x-({a})) - (x+({m}))), 0)"],
             fig=gr([[(max(-6, -6 - m), max(-6, -6 - m) + m), (min(6, 6 - m), min(6, 6 - m) + m)]], (), [(a, a + m)]))


@C.kind("direct", 2, [("(3 + h)^2 - 9", "(3+h)**2-9", 6, 3, "6h + h^2", "6 + h"), ("(h - 4)^2 - 16", "(h-4)**2-16", -8, -4, "h^2 - 8h", "h - 8"), ("(1 + h)^3 - 1", "(1+h)**3-1", 3, 1, "3h + 3h^2 + h^3", "3 + 3h + h^2")])
def _(t, s, L, half, ex, sm):
    f = lm(0, F(t, "h"), x="h")
    return P(f"${f}$ хязгаарыг олоорой.", f"Find ${f}$.",
             n(L), [("$0$", "zero-form"), (n(half), "arith", ("Хаалтыг задлахад гарах $h$-тэй гишүүний коэффициентийг шалгаарай.", "Check the coefficient of $h$ after expanding the bracket.")), (INF, "blow-up"), (n(-L), "sign")],
             (f"$\\frac{{{ex}}}{{h}} = {sm}$. $h \\to 0$ үед ${L}$.", f"$\\frac{{{ex}}}{{h}} = {sm}$. As $h \\to 0$ this goes to ${L}$."),
             ("Хаалтыг задлаад $h$-ийг хураагаарай.", "Expand the bracket and cancel $h$."), [cl(0, f"({s})/h", L, x="h")])


@C.kind("recall", 3, [("x^3 - 8", "x^2 - 4", 2, 3, "(x**3-8)/(x**2-4)", "\\frac{x^2 + 2x + 4}{x + 2}", [(2, "$x$-ийн зэргүүдийг шууд хураажээ. Зөвхөн үржигдэхүүнийг хурааж болно.", "The powers of $x$ were cancelled directly. Only factors can be cancelled."), (1, "$x^3 - 8 = (x - 2)(x^2 + 2x + 4)$. Дундах гишүүний тэмдгийг алджээ.", "$x^3 - 8 = (x - 2)(x^2 + 2x + 4)$. The sign of the middle term was lost.")]),
                       ("x^3 + 27", "x + 3", -3, 27, "(x**3+27)/(x+3)", "x^2 - 3x + 9", [(9, "$x^3 + 27 = (x + 3)(x^2 - 3x + 9)$. Дундах гишүүний тэмдгийг алджээ.", "$x^3 + 27 = (x + 3)(x^2 - 3x + 9)$. The sign of the middle term was lost."), (18, "Дундах $-3x$ гишүүнийг мартжээ.", "The middle term $-3x$ was forgotten.")]),
                       ("x^3 - 3x^2 - x + 3", "x - 3", 3, 8, "(x**3-3*x**2-x+3)/(x-3)", "x^2 - 1", [(10, "Хураасны дараа $x^2 - 1$ үлдэх ёстой. Тэмдгийг алджээ.", "After cancelling, $x^2 - 1$ should be left. The sign was lost."), (9, "Хураасны дараа $x^2 - 1$ үлдэх ёстой. $-1$-ийг мартжээ.", "After cancelling, $x^2 - 1$ should be left. The $-1$ was forgotten.")])])
def _(N, D, a, L, s, sm, bad):
    return P(f"${lm(a, F(N, D))}$ хязгаарыг олоорой.", f"Find ${lm(a, F(N, D))}$.",
             n(L), [*((n(b), "arith", (mn, en)) for b, mn, en in bad), ("$0$", "zero-form")],
             (f"$({bx(a)})$-ыг хураахад ${sm}$ үлдэнэ. $x = {a}$ үед ${L}$.", f"Cancelling $({bx(a)})$ leaves ${sm}$. At $x = {a}$ this is ${L}$."),
             (f"Хүртвэрээс $({bx(a)})$ үржигдэхүүнийг ялгаарай.", f"Take the factor $({bx(a)})$ out of the numerator."), [cl(a, s, L)])


@C.kind("recall", 3, [(1, 2, False), (5, 3, False), (0, 3, True)])
def _(c, d, up):
    a = d * d - c
    r = f"\\sqrt{{{pl([1, c])}}}"
    N, D = f"{r} - {d}", bx(a)
    f = F(D, N) if up else F(N, D)
    L = Q(2 * d) if up else Q(1, 2 * d)
    s = f"(sqrt(x+{c})-{d})/(x-({a}))"
    return P(f"${lm(a, f)}$ хязгаарыг олоорой.", f"Find ${lm(a, f)}$.",
             n(L), [("$0$", "zero-form"), (n(d if up else Q(1, d)), "arith", (f"${r} + {d}$ нийлбэрийн хоёр нэмэгдэхүүн хоёулаа ${d}$ болно.", f"Both terms of ${r} + {d}$ become ${d}$.")), (n(1 / L), "upside-down")],
             (f"$({r} - {d})({r} + {d}) = {D}$ тул бутархай {'$' + r + ' + ' + str(d) + '$' if up else '$' + F(1, r + ' + ' + str(d)) + '$'} болно. $x \\to {a}$ үед ${rat(L)}$.", f"$({r} - {d})({r} + {d}) = {D}$, so the fraction becomes {'$' + r + ' + ' + str(d) + '$' if up else '$' + F(1, r + ' + ' + str(d)) + '$'}. As $x \\to {a}$ this goes to ${rat(L)}$."),
             (f"Хүртвэр, хуваарийг ${r} + {d}$ илэрхийллээр үржүүлээрэй.", f"Multiply the numerator and the denominator by ${r} + {d}$."), [cl(a, f"1/({s})" if up else s, L)])


@C.kind("multi-step", 3, [(1, 3), (1, -5), (6, 2)])
def _(k, a):
    c = Q(k, a)
    top = f"\\frac{{{k}}}{{x}} {sg(-c)}"
    L = -Q(k, a * a)
    f = f"\\frac{{{top}}}{{{bx(a)}}}"
    m = F(f"-{'' if c == 1 else rat(abs(c))}({bx(a)})", "x") if c > 0 and c.q == 1 else None
    num = f"\\frac{{{k}}}{{x}} {sg(-c)} = " + (m or (F(f"-({bx(a)})", f"{a}x") if c > 0 else F(bx(a), f"{-a}x")))
    return P(f"${lm(a, f)}$ хязгаарыг олоорой.", f"Find ${lm(a, f)}$.",
             n(L), [(n(-L), "sign", (f"Ерөнхий хуваарьт шилжүүлэхэд хүртвэрт ямар тэмдэгтэй $({bx(a)})$ гарахыг шалгаарай.", f"Check the sign of $({bx(a)})$ in the numerator after using a common denominator.") if a > 0 else (f"Хураасны дараа ${F(1, f'{-a}x')}$ үлдэнэ. $x = {a}$ орлуулахад тэмдэг нь ямар болох вэ?", f"After cancelling, ${F(1, f'{-a}x')}$ is left. What sign does it have at $x = {a}$?")), ("$0$", "zero-form"), (n(-c), "arith", (f"Хураасны дараа хуваарьт үлдсэн $x$-ийг ${a}$ болгож орлуулаагүй байна.", f"The $x$ left in the denominator after cancelling was not replaced by ${a}$."))],
             (f"${num}$. $({bx(a)})$-ыг хураагаад $x = {a}$ орлуулбал ${rat(L)}$.", f"${num}$. Cancel $({bx(a)})$ and put in $x = {a}$: ${rat(L)}$."),
             ("Эхлээд хүртвэрийн хоёр гишүүнийг ерөнхий хуваарьт шилжүүлээрэй.", "First bring the two terms of the numerator to a common denominator."), [cl(a, f"({k}/x-({S(c)}))/(x-({a}))", L)])


@C.kind("reverse", 4, [(2, 7), (-3, -4), (4, 3)])
def _(a, L):
    r = a - L
    b, c = -(a + r), a * r
    f = lm(a, f"\\frac{{x^2 + bx + c}}{{{bx(a)}}} = {L}")
    return P(f"${f}$ бол $(b,\\ c)$ хосыг олоорой.", f"${f}$. Find the pair $(b,\\ c)$.",
             pr(b, c), [(pr(-b, c), "sign", ("Хаалтыг задлахад $x$-тэй гишүүний тэмдгийг алджээ.", "The sign of the $x$ term was lost in expanding.")), (pr(b, -c), "sign", ("Хаалтыг задлахад сул гишүүний тэмдгийг алджээ.", "The sign of the constant was lost in expanding.")), (pr(-(a + L), a * L), "arith", (f"${L}$ нь хязгаар, хүртвэрийн язгуур биш.", f"${L}$ is the limit, not a root of the numerator."))],
             (f"Хязгаар төгсгөлөг тул $x = {a}$ үед хүртвэр тэг: $x^2 + bx + c = ({bx(a)})({bx(r)})$, учир нь ${a} {sg(-r)} = {L}$. Эндээс $b = {b}$, $c = {c}$.", f"The limit is finite, so the numerator is zero at $x = {a}$: $x^2 + bx + c = ({bx(a)})({bx(r)})$, because ${a} {sg(-r)} = {L}$. So $b = {b}$, $c = {c}$."),
             (f"Хуваарь тэг болж байхад хязгаар төгсгөлөг байхын тулд хүртвэр $x = {a}$ үед хэд байх ёстой вэ?", f"The denominator goes to zero, yet the limit is finite. What must the numerator be at $x = {a}$?"), [cl(a, f"(x**2+({b})*x+({c}))/(x-({a}))", L)])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Нэг талын хязгаар", "One-sided limits"),
         ("$x \\to a^-$ нь зүүн талаас, $x \\to a^+$ нь баруун талаас ойртохыг заана.", "$x \\to a^-$ means from the left and $x \\to a^+$ from the right."),
         ("Нэг талын хязгаарыг олж, хоёр талын хязгаар оршин байгаа эсэхийг тогтоох.", "Find one-sided limits and decide whether the two-sided limit exists."),
         ("Зүүн, баруун талын хязгаар тэнцүү байвал л хязгаар оршин байна.", "The limit exists only when the two sides agree."))
JP = [([[(-5, 0), (1, 3)], [(1, -2), (5, 2)]], 1, 3, -2, [(1, -2)], [(1, 3)]),
      ([[(-5, 3), (-2, -3)], [(-2, 1), (4, 4)]], -2, -3, 1, [(-2, -3)], [(-2, 1)]),
      (curve(lambda t: t * t, (-2.4, 2), (-6, 6)) + [[(2, -3), (6, 1)]], 2, 4, -3, [(2, 1)], [(2, 4), (2, -3)])]


@D.kind("figure", 1, [0, 1, 2])
def _(i):
    p, a, L, R_, dots, opens = JP[i]
    q = f"${lm(a, 'f(x)', '-')} - {lm(a, 'f(x)', '+')}$"
    return P(f"$y = f(x)$ графикаас уншиж {q} ялгаврыг олоорой.", f"Use the graph of $y = f(x)$ to find the difference {q}.",
             n(L - R_), [(n(R_ - L), "order", ("Зүүн ба баруун талыг сольжээ. $a^-$ нь зүүн талыг заана.", "Left and right are swapped. $a^-$ means the left side.")), (n(L + R_), "arith", ("Хоёр хязгаарыг нэмжээ. Хасах ёстой.", "The two limits were added. They should be subtracted.")), (n(L), "one-side", ("Энэ нь зөвхөн зүүн талын хязгаар.", "That is only the limit from the left."))],
             (f"Өндөр нь зүүн талаас ${L}$ тоонд, баруун талаас ${R_}$ тоонд ойртоно. Ялгавар ${L} {sg(-R_)} = {L-R_}$.", f"From the left the height approaches ${L}$, from the right ${R_}$. The difference is ${L} {sg(-R_)} = {L-R_}$."),
             ("Зүүн талын хэсгийг дагаж, дараа нь баруун талын хэсгийг дагаж ойртоорой.", "Follow the left piece to the break, then the right piece."), [f"Eq(({L})-({R_}), {L-R_})"], fig=gr(p, dots, opens))


PW = [(1, "x^2 + 2", "x**2+2", "5 - 2x", "5-2*x"), (-1, "2x + 5", "2*x+5", "x^2 - 3", "x**2-3"), (3, "x^2 - 4", "x**2-4", "\\frac{15}{x}", "15/x")]


@D.kind("direct", 2, [0, 1, 2])
def _(i):
    import sympy as sp
    a, l, sl, r, sr = PW[i]
    L, R_ = (Q(sp.sympify(t).subs("x", a)) for t in (sl, sr))
    f = cs((l, f"x < {a}"), (r, f"x > {a}"))
    same = L == R_
    wrong = [(DNE, "one-side", (f"Зүүн, баруун талын хязгаар тэнцүү байна. $x = {a}$ үед функц утгагүй байх нь хамаагүй.", f"The two sides agree. It does not matter that the function has no value at $x = {a}$.")), (n(2 * L), "arith", ("Зүүн, баруун талын хязгаарыг нэмэхгүй, жишнэ.", "The two one-sided limits are compared, not added.")), ("$0$", "arith", ("Энэ нь зүүн, баруун талын хязгаарын ялгавар. Хязгаар нь тэдний ерөнхий утга.", "That is the difference of the two sides. The limit is their common value."))] if same else \
        [(n(L), "one-side"), (n(R_), "one-side"), (n((L + R_) / 2), "arith", ("Зүүн, баруун талын хязгаарын дундаж нь хязгаар биш.", "The average of the two sides is not a limit."))]
    return P(f"$f(x) = {f}$. ${lm(a, 'f(x)')}$ хязгаарыг олоорой. {SAYDNE[0]}", f"$f(x) = {f}$. Find ${lm(a, 'f(x)')}$. {SAYDNE[1]}",
             n(L) if same else DNE, wrong,
             (f"Зүүн талаас ${rat(L)}$, баруун талаас ${rat(R_)}$. " + (f"Тэнцүү тул хязгаар нь ${rat(L)}$." if same else "Тэнцүү биш тул хязгаар оршин байхгүй."), f"From the left ${rat(L)}$, from the right ${rat(R_)}$. " + (f"They agree, so the limit is ${rat(L)}$." if same else "They differ, so there is no limit.")),
             (f"${a}$ тооноос бага $x$-д аль дүрэм, их $x$-д аль дүрэм үйлчлэх вэ?", f"What rule works just below ${a}$, and what rule just above?"), [cl(a, sl, L), cl(a, sr, R_), f"{'Eq' if same else 'Ne'}({S(L)}, {S(R_)})"])


@D.kind("multi-step", 3, [(3, -3, "-"), (-2, 2, "+"), (5, 0, "-")])
def _(a, q, side):
    N = mul([1, -a], [1, -q])
    v = a - q
    L = -v if side == "-" else v
    f = F(pl(N), f"|{bx(a)}|")
    neg = side == "-"
    return P(f"${lm(a, f, side)}$ хязгаарыг олоорой.", f"Find ${lm(a, f, side)}$.",
             n(L), [(n(-L), "sign", (f"$x \\to {a}^{side}$ үед ${bx(a)}$ {'сөрөг тул $|' + bx(a) + '| = -(' + bx(a) + ')$' if neg else 'эерэг тул $|' + bx(a) + '| = ' + bx(a) + '$'}.", f"As $x \\to {a}^{side}$, ${bx(a)}$ is {'negative, so $|' + bx(a) + '| = -(' + bx(a) + ')$' if neg else 'positive, so $|' + bx(a) + '| = ' + bx(a) + '$'}.")), ("$0$", "zero-form"), (DNE, "one-side", ("Хоёр талын хязгаар оршин байхгүй ч нэг талынх нь оршин байна.", "The two-sided limit does not exist, but this one-sided limit does."))],
             (f"Энэ талд $|{bx(a)}| = {'-(' + bx(a) + ')' if neg else bx(a)}$ тул бутархай ${'-(' + bx(q) + ')' if neg and q else '-x' if neg else bx(q)}$ болно. $x \\to {a}^{side}$ үед ${L}$.", f"On this side $|{bx(a)}| = {'-(' + bx(a) + ')' if neg else bx(a)}$, so the fraction becomes ${'-(' + bx(q) + ')' if neg and q else '-x' if neg else bx(q)}$. As $x \\to {a}^{side}$ this goes to ${L}$."),
             (f"${bx(a)}$ энэ талд эерэг үү, сөрөг үү?", f"Is ${bx(a)}$ positive or negative on this side?"), [cl(a, f"{ps(N)}/Abs(x-({a}))", L, side)])


@D.kind("reverse", 2, [(2, 3), (-1, -7), (4, 2)])
def _(a, p):
    k = Q(p * a - a * a, 2)
    f = cs(("x^2 + k", f"x < {a}"), (f"{pl([p, 0])} - k", f"x > {a}"))
    return P(f"$f(x) = {f}$ бөгөөд ${lm(a, 'f(x)')}$ хязгаар оршин байна. $k$-г олоорой.", f"$f(x) = {f}$ and ${lm(a, 'f(x)')}$ exists. Find $k$.",
             n(k), [(n(2 * k), "not-divided"), (n(-k), "sign"), (n(Q(p * a + a * a, 2)), "sign", (f"Нөгөө талд гаргахад ${a*a}$ тооны тэмдгийг солиогүй байна.", f"The ${a*a}$ kept its sign when it was moved to the other side."))],
             (f"Зүүн, баруун талын хязгаар тэнцүү: ${a*a} + k = {p*a} - k$, $2k = {rat(2*k)}$, $k = {rat(k)}$.", f"The two sides must agree: ${a*a} + k = {p*a} - k$, $2k = {rat(2*k)}$, $k = {rat(k)}$."),
             ("Зүүн ба баруун талын хязгаарыг $k$-гаар илэрхийлж тэнцүүлээрэй.", "Write the left and right limits in terms of $k$ and make them equal."), [f"Eq(limit(x**2+({k}), x, {a}, '-'), limit(({p})*x-({k}), x, {a}, '+'))"])


BR = [([[(-6, 1), (-3, 4), (0, 1)], [(0, -2), (3, 1)], [(3, -3), (6, 0)]], [(-3, -1), (0, 1), (3, -3)], [(-3, 4), (0, -2), (3, 1)], 2, 3),
      ([[(-6, -4), (-4, -2), (-1, 1)], [(-1, 4), (2, -2), (6, 2)]], [(-4, 3), (-1, 4), (2, 2)], [(-4, -2), (-1, 1), (2, -2)], 1, 3),
      ([[(-6, 0), (-4, 2)], [(-4, -3), (-1, 0)], [(-1, 3), (1, 1), (3, 3)], [(3, -2), (6, 1)]], [(-4, 2), (-1, 3), (1, -4), (3, 3)], [(-4, -3), (-1, 0), (1, 1), (3, -2)], 3, 4)]


@D.kind("figure", 2, [0, 1, 2])
def _(i):
    p, dots, opens, k, al = BR[i]
    x = [d[0] for d in dots]
    ends = {q[0][0] for q in p[1:]}
    assert len(ends) == k and len(x) == al
    return P("Зурагт өгсөн $f$ функцийн хувьд $-6 < c < 6$ завсрын хэдэн $c$ тоонд $\\displaystyle\\lim_{x \\to c} f(x)$ оршин байхгүй вэ?", "For the function $f$ in the figure, how many numbers $c$ with $-6 < c < 6$ are there for which $\\displaystyle\\lim_{x \\to c} f(x)$ does not exist?",
             n(k), [(n(al), "value-not-limit", ("Онгорхой цэгийн хоёр талд график нэг өндөрт ойртож байвал хязгаар оршин байна.", "If the graph leads to the same height on both sides of an open point, the limit exists.")), (n(al - k if al - k != k else 0), "arith", ("Зөвхөн зүүн, баруун талын хязгаар зөрж буй цэгүүдийг тоолно.", "Count only the points where the two sides disagree.")), (n(k + 3), "misread"), (n(k - 1), "misread", ("Нэг үсрэлтийг орхижээ.", "One jump was missed."))],
             (f"График ${al}$ газар тасарсан боловч зөвхөн ${k}$ газар зүүн, баруун талын хязгаар зөрж байна: {', '.join(f'$x = {v}$' for v in sorted(ends))}.", f"The graph is broken in ${al}$ places, but the left and right limits differ in only ${k}$: {', '.join(f'$x = {v}$' for v in sorted(ends))}."),
             ("Тасралт бүр дээр хоёр талаас ямар өндөрт ойртохыг жишээрэй.", "At each break compare the heights approached from the two sides."), [f"Eq({al} - {al-k}, {k})"], fig=gr(p, dots, opens))


@D.kind("figure", 2, [([2, 3, 5, 6, 8], 6), ([1, 2, 4, 7, 9], 4), ([3, 4, 6, 7, 9], 9)])
def _(h, v):
    a = h.index(v)
    fig = tuple(plane(x=(0, 5), y=(0, 10), data=True, xStep=1, yStep=1, xLabel=("Хугацаа t, цаг", "Time t, hours")[k], yLabel=("Төлбөр C, мянган төгрөг", "Charge C, thousand tugriks")[k],
                      paths=[fp((j, y), (j + 1, y)) for j, y in enumerate(h)], points=fp(*[(j + 1, y) for j, y in enumerate(h)]), open=fp(*[(j, y) for j, y in enumerate(h)])) for k in (0, 1))
    q, q0 = (f"$\\displaystyle\\lim_{{t \\to a^{s}}} C(t) = {y}$" for s, y in (("+", v), ("-", h[a - 1])))
    return P(f"Зурагт зогсоолын төлбөрийг өгчээ. {q0} ба {q} бол $a$-г олоорой.", f"The graph shows the charge at a car park. {q0} and {q}. Find $a$.",
             n(a), [(n(a + 1), "one-side", (f"$t = {a+1}$ үед зүүн талын хязгаар ${v}$. Баруун талын хязгаар ${v}$ байх ёстой.", f"At $t = {a+1}$ it is the left limit that equals ${v}$. The right limit should be ${v}$.")), (n(v), "misread", ("Энэ нь төлбөр. $a$ нь $t$ тэнхлэг дээр байна.", "That is the charge. $a$ is on the $t$-axis.")), (n(a - 1), "misread", (f"$t = {a-1}$ үед баруун талын хязгаар ${h[a-1]}$ мянга.", f"At $t = {a-1}$ the right limit is ${h[a-1]}$ thousand."))],
             (f"$t = {a}$ хүртэл төлбөр ${h[a-1]}$ мянга, түүнээс хойш ${v}$ мянган төгрөг. Иймд зүүн талын хязгаар ${h[a-1]}$, баруун талынх ${v}$ байх цэг нь $a = {a}$.", f"Up to $t = {a}$ the charge is ${h[a-1]}$ thousand tugriks and just after it ${v}$ thousand. So the left limit is ${h[a-1]}$ and the right limit is ${v}$ at $a = {a}$."),
             ("График аль хугацаанд нэг өндрөөс нөгөө рүү үсэрч байна вэ?", "At what time does the graph jump from one height to the other?"), [f"Eq({h[a]}, {v})", f"Ne({h[a-1]}, {v})"], fig=fig)


@D.kind("explain", 3, [("\\sqrt{9 - x^2}", "9-x**2", 3, 0, (9, 0)), ("\\sqrt{25 - x^2}", "25-x**2", -5, 1, (25, 0)), ("\\sqrt{8 - 2x}", "8-2*x", 4, 0, (8, 2))])
def _(f, s, a, right, o):
    sd = [("зүүн", "left"), ("баруун", "right")][right]
    return P(f"$f(x) = {f}$. $x$ нь $a$ тоонд зөвхөн {sd[0]} талаас нь ойртож болно, нөгөө талд нь функц утгагүй. $a$-г олоорой.", f"$f(x) = {f}$. Here $x$ can approach $a$ only from the {sd[1]}, because on the other side the function has no values. Find $a$.",
             n(a), [(n(-a), "one-side", (f"${-a}$ тооны хоёр талыг шалгаарай. Функц аль талд нь утгатай вэ?", f"Check both sides of ${-a}$. On which side does the function have values?")), (n(o[0]), "arith", ("Язгуур доорх илэрхийллийг тэгтэй тэнцүүлж бодоорой.", "Set the expression under the root equal to zero and solve.")), (n(o[1]), "arith", ("Энэ тооны хоёр талд хоёуланд нь функц утгатай.", "The function has values on both sides of this number."))],
             (f"$x = {a}$ үед язгуур доор $0$. {sd[0].capitalize()} талд нь эерэг, нөгөө талд нь сөрөг тоо гарна.", f"At $x = {a}$ the expression under the root is $0$. It is positive on the {sd[1]} and negative on the other side."),
             ("Тодорхойлогдох мужийг олж, захын цэгийг нь хараарай.", "Find the domain and look at its end."), [f"Eq(({s}).subs(x, {a}), 0)", f"({s}).subs(x, {a}{'+' if right else '-'}Rational(1,10)) > 0", f"({s}).subs(x, {a}{'-' if right else '+'}Rational(1,10)) < 0"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Хязгааргүй хязгаар ба босоо асимптот", "Infinite limits and vertical asymptotes"),
         ("Хариу нь $\\infty$ эсвэл $-\\infty$ байж болно.", "The answer can be $\\infty$ or $-\\infty$."),
         ("$\\frac{c}{0}$ хэлбэрийн хязгаарын тэмдгийг тогтоож, босоо асимптотыг олох.", "Find the sign of a limit of the form $\\frac{c}{0}$ and the vertical asymptotes."),
         ("Хүртвэрийн ба хуваарийн тэмдгийг цэгийн ойролцоо тус тусад нь тогтооно.", "Near the point, find the signs of the numerator and the denominator separately."))


@E.kind("direct", 1, [("-3", "-3", 4), ("5", "5", -1), ("x - 5", "x-5", 2)])
def _(N, s, a):
    c = a - 5 if "x" in N else int(N)
    f = F(N, f"({bx(a)})^2") if not N.startswith("-") else f"\\left(-{F(N[1:], f'({bx(a)})^2')}\\right)"
    pos = c > 0
    return P(f"${lm(a, f)}$ хязгаарыг олоорой. {SAYINF[0]}", f"Find ${lm(a, f)}$. {SAYINF[1]}",
             INF if pos else NINF, [(NINF if pos else INF, "wrong-infinity", ("Хуваарь квадрат тул хоёр талд эерэг. Хүртвэрийн тэмдгийг хараарай.", "The denominator is a square, so it is positive on both sides. Look at the sign of the numerator.")), ("$0$", "infinity-zero"), (n(c), "infinity-zero", ("Энэ нь зөвхөн хүртвэрийн хязгаар. Хуваарь тэг рүү ойртож байна.", "That is the limit of the numerator only. The denominator goes to zero."))],
             (f"$x \\to {a}$ үед хүртвэр ${c}$, хуваарь $({bx(a)})^2$ эерэг хэвээр $0$ рүү ойртоно. Иймд {INF if pos else NINF}.", f"As $x \\to {a}$ the numerator is near ${c}$ and the denominator $({bx(a)})^2$ goes to $0$ staying positive. So the limit is {INF if pos else NINF}."),
             (f"$({bx(a)})^2$ хэзээ сөрөг байх вэ?", f"When is $({bx(a)})^2$ negative?"), [f"Eq(limit(({s})/(x-({a}))**2, x, {a}, '+'), {'oo' if pos else '-oo'})", f"Eq(limit(({s})/(x-({a}))**2, x, {a}, '-'), {'oo' if pos else '-oo'})"])


@E.kind("direct", 2, [("x + 1", "x+1", "x - 2", "x-2", 2, "-", -1), ("x - 6", "x-6", "x + 3", "x+3", -3, "-", 1), ("2x", "2*x", "5 - x", "5-x", 5, "+", -1)])
def _(N, sn, D_, sd, a, side, sgn):
    import sympy as sp
    c = sp.sympify(sn).subs("x", a)
    ds = sp.sympify(sd).subs("x", a + (Q(1, 10) if side == "+" else -Q(1, 10)))
    w = lambda v: ("эерэг", "positive") if v > 0 else ("сөрөг", "negative")
    good, bad = (INF, NINF) if sgn > 0 else (NINF, INF)
    return P(f"${lm(a, F(N, D_), side)}$ хязгаарыг олоорой. {SAYINF[0]}", f"Find ${lm(a, F(N, D_), side)}$. {SAYINF[1]}",
             good, [(bad, "wrong-infinity"), ("$0$", "infinity-zero"), (n(c), "infinity-zero", ("Энэ нь зөвхөн хүртвэрийн хязгаар.", "That is the limit of the numerator only."))],
             (f"Хүртвэр ${c}$ тоонд ойртоно, {w(c)[0]}. Энэ талд хуваарь {w(ds)[0]} хэвээр $0$ рүү ойртоно. Иймд {good}.", f"The numerator approaches ${c}$, which is {w(c)[1]}. On this side the denominator goes to $0$ staying {w(ds)[1]}. So the limit is {good}."),
             (f"$x = {dec(a + (Q(1, 10) if side == '+' else -Q(1, 10)))}$ үед хуваарь ямар тэмдэгтэй вэ?", f"What is the sign of the denominator at $x = {dec(a + (Q(1, 10) if side == '+' else -Q(1, 10)))}$?"), [f"Eq(limit(({sn})/({sd}), x, {a}, '{side}'), {'oo' if sgn > 0 else '-oo'})"])


@E.kind("figure", 2, [(2, 1, 2), (-1, -2, 3), (-2, 3, -2)])
def _(h, v, k):
    f = lambda t: None if abs(t - h) < 1e-9 else k / (t - h) + v
    i = NINF if k > 0 else INF
    q, r = f"$\\displaystyle\\lim_{{x \\to a^-}} f(x) = {i[1:-1]}$", "$\\displaystyle\\lim_{x \\to \\infty} f(x) = L$"
    return P(f"Зурагт $f$-ийн график ба хоёр асимптотыг өгчээ. {q}, {r}. $(a,\\ L)$ хосыг бичээрэй.", f"The figure shows the graph of $f$ and its two asymptotes. {q} and {r}. Write the pair $(a,\\ L)$.",
             pr(h, v), [(pr(-h, v), "sign", ("$a$-гийн тэмдгийг буруу уншжээ.", "The sign of $a$ was misread.")), (pr(h, -v), "sign", ("$L$-ийн тэмдгийг буруу уншжээ.", "The sign of $L$ was misread.")), (pr(h, 0), "misread", ("Хэвтээ асимптот $x$ тэнхлэг биш.", "The horizontal asymptote is not the $x$-axis."))],
             (f"Босоо асимптот $x = {h}$, хэвтээ асимптот $y = {v}$. Иймд $a = {h}$, $L = {v}$.", f"The vertical asymptote is $x = {h}$ and the horizontal one is $y = {v}$. So $a = {h}$ and $L = {v}$."),
             ("Эхний бичлэг босоо, хоёр дахь нь хэвтээ асимптотыг илэрхийлнэ.", "The first statement describes a vertical asymptote, the second a horizontal one."), [f"Eq(limit({k}/(x-({h}))+({v}), x, {h}, '-'), {'-oo' if k > 0 else 'oo'})", f"Eq(limit({k}/(x-({h}))+({v}), x, oo), {v})"],
             fig=plane(paths=curve(f, (-6, h - 0.01), (-6, 6), n=200) + curve(f, (h + 0.01, 6), (-6, 6), n=200), lines=[(0, v, None, True)], verticals=[dict(x=h, dashed=True)]))


@E.kind("multi-step", 2, [(4, -3), (-5, 2), (1, 0)])
def _(p, r):
    D_ = mul([1, -p], [1, -r])
    f = F(bx(p), pl(D_))
    e = lambda v: f"$x = {v}$"
    return P(f"$y = {f}$ функцийн графикийн босоо асимптотын тэгшитгэлийг бичээрэй.", f"Write the equation of the vertical asymptote of the graph of $y = {f}$.",
             e(r), [(e(p), "blow-up", (f"$x = {p}$ үед $\\frac{{0}}{{0}}$ гарна. Үржигдэхүүн хураагдах тул энд цоорхой бий.", f"At $x = {p}$ we get $\\frac{{0}}{{0}}$. The factor cancels, so there is a hole there.")), (f"$x = {p},\\ x = {r}$", "blow-up", (f"$x = {p}$ нь асимптот биш, цоорхой. Хураагаад шалгаарай.", f"$x = {p}$ is a hole, not an asymptote. Cancel and check.")), ("$y = 0$", "arith", ("Энэ нь хэвтээ асимптот.", "That is the horizontal asymptote.")), (e(-r), "sign")],
             (f"$x \\ne {p}$ үед $y = {F(1, bx(r))}$. Хураагдаагүй үржигдэхүүн $x = {r}$ үед тэг болно.", f"For $x \\ne {p}$, $y = {F(1, bx(r))}$. The factor that did not cancel is zero at $x = {r}$."),
             ("Хуваарийг үржигдэхүүн болгон задлаад хураагаарай.", "Factor the denominator and cancel."), [f"Eq(Abs(limit((x-({p}))/{ps(D_)}, x, {r}, '+')), oo)", cl(p, f"(x-({p}))/{ps(D_)}", Q(1, p - r))])


@E.kind("reverse", 3, [(3, -2), (5, 1), (-4, 2)])
def _(p, q):
    D_ = pl(mul([1, -p], [1, -q]))
    t = lambda *v: "$" + ",\\ ".join(f"k = {rat(u)}" for u in sorted(v)) + "$"
    f = F("x + k", D_)
    return P(f"$y = {f}$ функцийн график зөвхөн нэг босоо асимптоттой. $k$-гийн бүх боломжит утгыг бичээрэй.", f"The graph of $y = {f}$ has only one vertical asymptote. Write all possible values of $k$.",
             t(-p, -q), [(t(p, q), "sign", ("Хүртвэр $x + k$ тул $k$ нь язгуурын эсрэг тоо.", "The numerator is $x + k$, so $k$ is the opposite of the root.")), (t(-p), "one-of-two"), (t(-q), "one-of-two")],
             (f"Хуваарь $({bx(p)})({bx(q)})$. Хүртвэр аль нэг хаалттай ижил бол нэг асимптот цоорхой болно: $k = {-p}$ эсвэл $k = {-q}$.", f"The denominator is $({bx(p)})({bx(q)})$. If the numerator equals one of the brackets, one asymptote turns into a hole: $k = {-p}$ or $k = {-q}$."),
             ("Нэг асимптот алга болохын тулд юу хураагдах ёстой вэ?", "What must cancel for one asymptote to disappear?"), [cl(p, f"(x-({p}))/{ps(mul([1, -p], [1, -q]))}", Q(1, p - q)), cl(q, f"(x-({q}))/{ps(mul([1, -p], [1, -q]))}", Q(1, q - p))])


@E.kind("figure", 3, [(1, 2, 2, (3, 1)), (-2, -1, 1, (1, -1)), (-4, -2, 2, (0, -1))])
def _(k, h, m, q):
    f = lambda t: None if abs(t - h) < 1e-9 else k / (t - h) ** m

    def ex(K, H, M):
        b = bx(H)
        return f"${'-' if K < 0 else ''}{F(abs(K), b if M == 1 else f'({b})^2')}$"
    return P("Зурагт $f(x) = \\frac{k}{(x - h)^n}$ функцийн графикийг өгчээ. $n$ нь $1$ эсвэл $2$. $f(x)$-ийн томьёог $k$, $h$, $n$-ийн тоон утгатай бичээрэй.", "The figure shows the graph of $f(x) = \\frac{k}{(x - h)^n}$, where $n$ is $1$ or $2$. Write the formula of $f(x)$ with numbers in place of $k$, $h$, $n$.",
             ex(k, h, m), [(ex(k, h, 3 - m), "example", ("Асимптотын хоёр талд график нэг зүгт явж байна уу, эсрэг зүгт үү? Энэ нь $n$-ийг заана.", "Do the two branches go the same way at the asymptote, or opposite ways? That tells you $n$.")), (ex(k, -h, m), "sign", ("Хуваарь ямар $x$-д тэг болохыг шалгаарай.", "Check which $x$ makes the denominator zero.")), (ex(-k, h, m), "sign", ("Тэмдэглэсэн цэгийг орлуулж $k$-гийн тэмдгийг шалгаарай.", "Put in the marked point to check the sign of $k$."))],
             (f"Асимптот $x = {h}$. Хоёр салаа {'нэг зүгт явах тул $n = 2$' if m == 2 else 'эсрэг зүгт явах тул $n = 1$'}. ${pt(*q)}$ цэгээс $k = {k}$.", f"The asymptote is $x = {h}$. The branches go {'the same way, so $n = 2$' if m == 2 else 'opposite ways, so $n = 1$'}. The point ${pt(*q)}$ gives $k = {k}$."),
             ("Асимптотоос $h$-ийг, салааны чиглэлээс $n$-ийг, тэмдэглэсэн цэгээс $k$-г олоорой.", "Get $h$ from the asymptote, $n$ from the directions of the branches and $k$ from the marked point."), [f"Eq({S(k)}/({q[0]}-({h}))**{m}, {q[1]})"],
             fig=plane(paths=curve(f, (-6, h - 0.01), (-6, 6), n=200) + curve(f, (h + 0.01, 6), (-6, 6), n=200), points=[q], verticals=[dict(x=h, dashed=True)]))


@E.kind("reverse", 3, [(1, 3, 10000), (4, -2, 400), (9, 5, 2500)])
def _(k, a, N):
    d = Q(int(k ** .5), int(N ** .5))
    assert d * d == Q(k, N)
    f = F(k, f"({bx(a)})^2")
    return P(f"$f(x) = {f}$. $f(x) > {big(N)}$ байхын тулд $x$ ба ${a}$ хоёрын зай ямар тооноос бага байх ёстой вэ? Аравтын бутархайгаар бичээрэй.", f"$f(x) = {f}$. For $f(x) > {big(N)}$ the distance between $x$ and ${a}$ must be less than what number? Write it as a decimal.",
             f"${dec(d)}$", [(f"${dec(Q(k, N))}$", "arith", ("Энэ нь зайн квадрат. Язгуур авахаа мартжээ.", "That is the square of the distance. The square root was not taken.")), (n(1 / d), "upside-down"), (f"${dec(2*d)}$", "arith", ("Энэ нь хоёр талын зайн нийлбэр.", "That is the distances on both sides added together."))],
             (f"$({bx(a)})^2 < \\frac{{{k}}}{{{big(N)}}} = {dec(Q(k, N))}$, эндээс $|{bx(a)}| < {dec(d)}$.", f"$({bx(a)})^2 < \\frac{{{k}}}{{{big(N)}}} = {dec(Q(k, N))}$, so $|{bx(a)}| < {dec(d)}$."),
             (f"$({bx(a)})^2$ ямар тооноос бага байх ёстой вэ?", f"What must $({bx(a)})^2$ be less than?"), [f"Eq({k}/{S(d)}**2, {N})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Хязгааргүй дэх хязгаар", "Limits at infinity"),
          ("$x$ маш том үед хамгийн их зэрэгтэй гишүүн бусдыгаа давна.", "When $x$ is very large, the term of highest degree outweighs the others."),
          ("Функцийн $x \\to \\pm\\infty$ үеийн хязгаар ба хэвтээ асимптотыг олох.", "Find limits as $x \\to \\pm\\infty$ and horizontal asymptotes."),
          ("Хүртвэр, хуваарийг $x$-ийн хамгийн их зэрэгт хуваана.", "Divide the numerator and the denominator by the highest power of $x$."))


@F_.kind("direct", 1, [([3, 1, -4], [6, 0, 5]), ([5, 0, 0, -1], [2, 0, 1, 3]), ([-8, 3, 1], [2, 1, 7])])
def _(N, D_):
    L = Q(N[0], D_[0])
    d = len(N) - 1
    return P(f"${lm(chr(92) + 'infty', F(pl(N), pl(D_)))}$ хязгаарыг олоорой.", f"Find ${lm(chr(92) + 'infty', F(pl(N), pl(D_)))}$.",
             n(L), [(n(1 / L), "upside-down"), (n(Q(N[-1], D_[-1])), "arith", ("Энэ нь сул гишүүдийн харьцаа, өөрөөр хэлбэл $x = 0$ үеийн утга.", "That is the ratio of the constants, the value at $x = 0$.")), (INF, "example", ("Хүртвэр, хуваарь хоёулаа өсөх боловч зэрэг нь ижил.", "The numerator and the denominator both grow, but their degrees are equal.")), ("$0$", "example", ("Хуваарийн зэрэг хүртвэрийнхээс их биш.", "The degree of the denominator is not greater."))],
             (f"$x^{d}$-д хуваахад бусад гишүүн $0$ рүү ойртоно. Үлдэх нь {'$' + F(N[0], D_[0]) + (' = ' + rat(L) if rat(L) != F(N[0], D_[0]) else '') + '$'}.", f"Divide by $x^{d}$ and the other terms go to $0$. What is left is {'$' + F(N[0], D_[0]) + (' = ' + rat(L) if rat(L) != F(N[0], D_[0]) else '') + '$'}."),
             (f"Бүх гишүүнийг $x^{d}$-д хуваагаарай.", f"Divide every term by $x^{d}$."), [f"Eq(limit({ps(N)}/{ps(D_)}, x, oo), {S(L)})"])


@F_.kind("direct", 2, [("2x^3 - x", "x^2 + 1", "(2*x**3-x)/(x**2+1)", -1, "2x", 2), ("5 - x^2", "x + 4", "(5-x**2)/(x+4)", 1, "-x", -1), ("7x + 2", "x^2 + 3", "(7*x+2)/(x**2+3)", 0, "\\frac{7}{x}", 7)])
def _(N, D_, s, r, ld, c):
    good = {-1: NINF, 1: INF, 0: "$0$"}[r]
    ot = [(INF if r == -1 else NINF, "wrong-infinity", (f"$x$ сөрөг, модулиараа маш том үед ${ld}$ ямар тоо болохыг шалгаарай.", f"Check what ${ld}$ is like when $x$ is negative and very large in size.")), (n(c), "arith", ("Коэффициентийн харьцааг зөвхөн зэрэг тэнцүү үед авна.", "The ratio of coefficients works only when the degrees are equal."))]
    ot.append(("$0$", "example", ("Хүртвэрийн зэрэг их тул бутархайн модул өснө.", "The numerator has the higher degree, so the fraction grows in size.")) if r else (INF, "example", ("Хуваарийн зэрэг их тул бутархай жижгэрнэ.", "The denominator has the higher degree, so the fraction gets small.")))
    return P(f"${lm('-' + chr(92) + 'infty', F(N, D_))}$ хязгаарыг олоорой. {SAYINF[0]}", f"Find ${lm('-' + chr(92) + 'infty', F(N, D_))}$. {SAYINF[1]}",
             good, ot, (f"$x$ модулиараа маш том үед бутархай ойролцоогоор ${ld}$. $x \\to -\\infty$ үед энэ нь {good} рүү тэмүүлнэ.", f"When $x$ is very large in size, the fraction is about ${ld}$. As $x \\to -\\infty$ this goes to {good}."),
             ("Хүртвэр, хуваарийн тэргүүлэх гишүүдийн харьцааг хялбарчлаарай.", "Simplify the ratio of the leading terms."), [f"Eq(limit({s}, x, -oo), {['0', 'oo', '-oo'][r]})"])


@F_.kind("reverse", 2, [(3, 2, 5), (4, -3, 2), (2, 4, Q(-1, 2))])
def _(d, c, L):
    a = c * Q(L)
    f = F("ax^n + x", pl([c] + [0] * (d - 1) + [7]))
    return P(f"$n \\ge 2$ натурал тоо ба ${lm(chr(92) + 'infty', f + ' = ' + rat(L))}$. $(a,\\ n)$ хосыг олоорой.", f"$n \\ge 2$ is a whole number and ${lm(chr(92) + 'infty', f + ' = ' + rat(L))}$. Find the pair $(a,\\ n)$.",
             pr(a, d), [(pr(L, d), "arith", (f"${rat(L)}$ нь коэффициентүүдийн харьцаа, $a$ өөрөө биш.", f"${rat(L)}$ is the ratio of the coefficients, not $a$ itself.")), (pr(a, d + 1), "example", ("$n$ хуваарийн зэргээс их бол хязгаар төгсгөлөг биш.", "If $n$ is greater than the degree of the denominator, the limit is not finite.")), (pr(-a, d), "sign"), (pr(Q(L) / c, d), "upside-down", (f"$a$ тоог ${c}$ тоонд хуваахад хязгаар гарна. Буцаахдаа үржүүлнэ.", f"Dividing $a$ by ${c}$ gives the limit. To go back, multiply."))],
             (f"Хязгаар тэгээс өөр төгсгөлөг тоо тул зэрэг тэнцүү: $n = {d}$. ${F('a', c)} = {rat(L)}$, $a = {a}$.", f"The limit is finite and not zero, so the degrees are equal: $n = {d}$. ${F('a', c)} = {rat(L)}$, so $a = {a}$."),
             ("Хязгаар нь $0$ биш, $\\infty$ ч биш. Зэргүүд ямар байх ёстой вэ?", "The limit is neither zero nor infinite. What does this say about the degrees?"), [f"Eq(limit((({a})*x**{d}+x)/(({c})*x**{d}+7), x, oo), {S(L)})"])


@F_.kind("direct", 2, [("(20 + 70 \\cdot 0.9^x)", "20+70*Rational(9,10)**x", "\\infty", "oo", 20, [(90, "Энэ нь $x = 0$ үеийн утга.", "That is the value at $x = 0$."), (83, "Энэ нь $x = 1$ үеийн утга.", "That is the value at $x = 1$."), ("\\infty", "Суурь $1$-ээс бага тул $0.9^x$ буурна.", "The base is less than $1$, so $0.9^x$ gets smaller.")]),
                        ("(3 - 2^x)", "3-2**x", "-\\infty", "-oo", 3, [(2, "Энэ нь $x = 0$ үеийн утга.", "That is the value at $x = 0$."), ("-\\infty", "Энэ нь $x \\to \\infty$ үед гарна.", "That happens when $x \\to \\infty$."), (1, "$2^x$ нь $2$ тоо биш. $x \\to -\\infty$ үед $0$ рүү ойртоно.", "$2^x$ does not stay at $2$. It goes to $0$ as $x \\to -\\infty$.")]),
                        ("\\frac{6}{1 + 3^{-x}}", "6/(1+3**(-x))", "\\infty", "oo", 6, [(3, "Энэ нь $x = 0$ үеийн утга.", "That is the value at $x = 0$."), (0, "$3^{-x} = \\frac{1}{3^x}$ нь өсөхгүй, $0$ рүү ойртоно.", "$3^{-x} = \\frac{1}{3^x}$ does not grow, it goes to $0$."), ("\\infty", "Хуваарь $1$ тоонд ойртоно, $0$ рүү биш.", "The denominator goes to $1$, not to $0$.")])])
def _(f, s, a, sa, L, bad):
    z = {"oo": "0.9^x" if "0.9" in f else "3^{-x}", "-oo": "2^x"}[sa]
    return P(f"${lm(a, f)}$ хязгаарыг олоорой.", f"Find ${lm(a, f)}$.",
             n(L), [(f"${b}$", "arith", (mn, en)) for b, mn, en in bad],
             (f"$x \\to {a}$ үед ${z} \\to 0$. Иймд хязгаар нь ${L}$.", f"As $x \\to {a}$, ${z} \\to 0$. So the limit is ${L}$."),
             ("Илтгэгч функц хаашаа явж байгааг график дээр төсөөлөөрэй.", "Picture on a graph where the exponential part is going."), [f"Eq(limit({s}, x, {sa}), {L})"])


@F_.kind("modelling", 2, [12, 20, 5])
def _(f):
    t = F(f"{f}u", f"u - {f}")
    return P(f"Линзээс $u$ см зайд байгаа биетийн дүрс линзээс $v = {t}$ см зайд үүснэ, $u > {f}$. Биет хязгааргүй холдоход дүрс ба линзийн хоорондох зай хэдэн сантиметрт ойртох вэ?", f"An object is $u$ cm from a lens, with $u > {f}$, and its image forms $v = {t}$ cm from the lens. As the object moves away without end, what distance in centimetres does the image approach?",
             n(f), [(INF, "example", ("Хүртвэр, хуваарийн зэрэг ижил тул хязгаар төгсгөлөг.", "The degrees are equal, so the limit is finite.")), ("$0$", "example", ("$u$ нь хүртвэрт ч, хуваарьт ч бий. Тэргүүлэх коэффициентүүдийг жишээрэй.", "$u$ is in the numerator as well as in the denominator. Compare the leading coefficients.")), ("$1$", "arith", (f"Хүртвэрийн ${f}$ коэффициентийг мартжээ.", f"The coefficient ${f}$ of the numerator was forgotten."))],
             (f"$v = {F(f, '1 - ' + F(f, 'u'))}$. $u \\to \\infty$ үед ${F(f, 'u')} \\to 0$ тул $v \\to {f}$.", f"$v = {F(f, '1 - ' + F(f, 'u'))}$. As $u \\to \\infty$, ${F(f, 'u')} \\to 0$, so $v \\to {f}$."),
             ("Хүртвэр, хуваарийг $u$-д хуваагаарай.", "Divide the numerator and the denominator by $u$."), [f"Eq(limit({f}*u/(u-{f}), u, oo), {f})"])


@F_.kind("modelling", 3, [(600000, 1500, 50), (900000, 2000, 100), (450000, 1200, 30)])
def _(K, u, e):
    N = K // e
    assert N * e == K
    m = lambda v: f"${big(v)}$"
    return P(f"$n$ ширхэг дэвтэр хэвлэхэд нийт ${big(K)} + {u}n$ төгрөг зарцуулна. $n \\to \\infty$ үед нэг дэвтрийн дундаж өртөг тодорхой тоонд ойртоно. Дундаж өртөг тэр тооноос хамгийн ихдээ ${e}$ төгрөгөөр илүү байхын тулд хамгийн багадаа хэдэн дэвтэр хэвлэх вэ?", f"Printing $n$ notebooks costs ${big(K)} + {u}n$ tugriks in total. As $n \\to \\infty$, the average cost of one notebook approaches a certain number. What is the smallest number of notebooks for which the average cost is at most ${e}$ tugriks above that number?",
             m(N), [(m(K // u), "arith", (f"Тогтмол зардлыг ${u}$ тоонд хуваажээ. Хэтрэлт $\\frac{{{big(K)}}}{{n}}$ нь ${e}$ төгрөгөөс ихгүй байх ёстой.", f"The fixed cost was divided by ${u}$. The excess $\\frac{{{big(K)}}}{{n}}$ has to be at most ${e}$.")), (m(u + e), "arith", ("Энэ нь дундаж өртөг. Дэвтрийн тоог асуусан.", "That is the average cost. The number of notebooks is wanted.")), (m(N + 1), "strict", ("«Хамгийн ихдээ» гэдэг тул яг тэнцүү байж болно.", "“At most” allows equality."))],
             (f"Дундаж өртөг ${F(big(K), 'n')} + {u}$, хязгаар нь ${u}$. ${F(big(K), 'n')} \\le {e}$, эндээс $n \\ge {big(N)}$.", f"The average cost is ${F(big(K), 'n')} + {u}$ and its limit is ${u}$. ${F(big(K), 'n')} \\le {e}$, so $n \\ge {big(N)}$."),
             ("Нийт зардлыг $n$-д хувааж, хоёр гишүүн болгоорой.", "Divide the total cost by $n$ and write it as two terms."), [f"Eq(limit(({K}+{u}*n)/n, n, oo), {u})", f"Eq(Rational({K}, {N}), {e})"])


@F_.kind("multi-step", 3, [(2, 1, -3, 1), (-1, 2, 3, 1), (3, -1, 13, 4)])
def _(m, p, q, d):
    x0 = Q(m * d - q, p)
    f = F(pl([m, p, q]), pl([1, 0, d]))
    return P(f"$y = {f}$ функцийн график хэвтээ асимптотоо нэг цэгт огтолно. Тэр цэгийн координатыг олоорой.", f"The graph of $y = {f}$ crosses its horizontal asymptote at one point. Find the coordinates of that point.",
             pr(x0, m), [(pr(0, Q(q, d)), "arith", ("Энэ цэгт график $y$ тэнхлэгийг огтолно.", "That is where the graph meets the $y$-axis.")), (pr(x0, 0), "arith", (f"Хэвтээ асимптот $y = {m}$. Цэгийн $y$ нь үүнтэй тэнцүү.", f"The horizontal asymptote is $y = {m}$, so that is the $y$ of the point.")), (pr(-x0, m), "sign")],
             (f"Асимптот $y = {m}$. ${pl([m, p, q])} = {'-' if m == -1 else m}({pl([1, 0, d])})$, эндээс $x = {rat(x0)}$.", f"The asymptote is $y = {m}$. ${pl([m, p, q])} = {'-' if m == -1 else m}({pl([1, 0, d])})$, so $x = {rat(x0)}$."),
             ("Эхлээд хэвтээ асимптотыг олж, функцийг түүнтэй тэнцүүлээрэй.", "Find the horizontal asymptote first, then set the function equal to it."), [f"Eq(limit({ps([m, p, q])}/{ps([1, 0, d])}, x, oo), {m})", f"Eq({S(ev([m, p, q], x0))}/{S(ev([1, 0, d], x0))}, {m})"])


@F_.kind("multi-step", 4, [("\\frac{\\sqrt{9x^2 + 2}}{x}", "sqrt(9*x**2+2)/x", -3, -9, "\\sqrt{9x^2} = 3|x| = -3x", "9"), ("\\frac{10x}{\\sqrt{4x^2 + 1}}", "10*x/sqrt(4*x**2+1)", -5, Q(-5, 2), "\\sqrt{4x^2} = 2|x| = -2x", "4"), ("\\frac{x - 1}{\\sqrt{25x^2 + 3}}", "(x-1)/sqrt(25*x**2+3)", Q(-1, 5), Q(-1, 25), "\\sqrt{25x^2} = 5|x| = -5x", "25")])
def _(f, s, L, bad, w, k):
    return P(f"${lm('-' + chr(92) + 'infty', f)}$ хязгаарыг олоорой.", f"Find ${lm('-' + chr(92) + 'infty', f)}$.",
             n(L), [(n(-L), "sign", ("Энэ нь $x \\to \\infty$ үеийн хязгаар. $x$ сөрөг үед $\\sqrt{x^2} = -x$.", "That is the limit as $x \\to \\infty$. For negative $x$, $\\sqrt{x^2} = -x$.")), (n(bad), "arith", (f"${k}$ язгуур дотор байгаа тул түүнээс язгуур авна.", f"The ${k}$ is inside the root, so take its square root.")), ("$0$", "example", ("Язгуур нь $x$-ийн нэгдүгээр зэрэгтэй ижил хурдаар өснө.", "The root grows as fast as the first power of $x$."))],
             (f"$x$ сөрөг, модулиараа маш том үед язгуур ойролцоогоор ${w}$. Харьцаа ${rat(L)}$ тоонд ойртоно.", f"When $x$ is negative and very large in size, the root is about ${w}$. The ratio approaches ${rat(L)}$."),
             ("$x < 0$ үед $\\sqrt{x^2}$ юутай тэнцүү вэ?", "What is $\\sqrt{x^2}$ when $x < 0$?"), [f"Eq(limit({s}, x, -oo), {S(L)})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Тасралтгүй байдал", "Continuity"),
         ("$f(a)$ утга, $x \\to a$ үеийн хязгаар хоёулаа оршин байж, тэнцүү байвал $f$ функц $a$ дээр тасралтгүй.", "$f$ is continuous at $a$ when the value $f(a)$ and the limit as $x \\to a$ both exist and are equal."),
         ("Тасралтыг олж ангилах, параметрийг олох, завсрын утгын теоремыг хэрэглэх.", "Find and classify breaks, find a parameter, and use the Intermediate Value Theorem."),
         ("Утга, хязгаар, тэнцэл гэсэн гурван зүйлийг дарааллаар нь шалгана.", "Check three things in order: the value, the limit, and whether they are equal."))


def hyp(lo, hi, k, r, c):
    return curve(lambda t: None if abs(t - r) < 1e-9 else k / (t - r) + c, (lo, hi), (-6, 6), n=160)


BK = [  # paths, dots, opens, asymptote, removable, jump
    ([[(-6, 0), (-3, 3), (0, 0)], *hyp(0, 2.99, -3, 3, 1), *hyp(3.01, 6, 3, 3, -4)], [(-3, -2), (0, 0)], [(-3, 3), (0, 2)], 3, -3, 0),
    ([*hyp(-6, -3.01, 2, -3, 1), *hyp(-2.99, -1, 2, -3, -3), [(-1, 1), (2, 4), (6, 0)]], [(-1, 1), (2, -1)], [(-1, -2), (2, 4)], -3, 2, -1),
    ([[(-6, 4), (-2, 0)], [(-2, -3), (1, 0), (2, 1)], *hyp(2, 3.99, -2, 4, 0), *hyp(4.01, 6, -2, 4, 2)], [(-2, -3), (1, 3)], [(-2, 0), (1, 0)], 4, 1, -2)]


@G.kind("figure", 1, [(0, 0), (1, 1), (2, 2)])
def _(i, w):
    p, dots, opens, r, rem, jump = BK[i]
    v = [rem, jump, r]
    nm = [("арилгаж болох тасралттай", "a removable discontinuity"), ("үсрэлттэй", "a jump discontinuity"), ("хязгааргүй тасралттай", "an infinite discontinuity")][w]
    msg = [(f"$x = {rem}$ үед зүүн, баруун талын хязгаар тэнцүү. Энэ нь арилгаж болох тасралт.", f"At $x = {rem}$ the two sides agree. That break is removable."), (f"$x = {jump}$ үед зүүн, баруун талын хязгаар төгсгөлөг боловч өөр. Энэ нь үсрэлт.", f"At $x = {jump}$ the one-sided limits are finite but different. That is a jump."), (f"$x = {r}$ орчимд $f(x)$-ийн модул хязгааргүй өснө. Энэ нь хязгааргүй тасралт.", f"Near $x = {r}$ the size of $f(x)$ grows without bound. That is an infinite discontinuity.")]
    extra = 5 if 5 not in v else 6
    return P(f"Зурагт өгсөн $f$ функц гурван цэгт тасралттай. $f$ функц $x$-ийн ямар утганд {nm[0]} вэ?", f"The function $f$ in the figure is discontinuous at three points. At what $x$ does $f$ have {nm[1]}?",
             n(v[w]), [*((n(v[j]), "misread", msg[j]) for j in range(3) if j != w), (n(extra), "misread", ("Энэ цэгт график тасралтгүй.", "The graph is continuous there."))],
             (msg[w][0], msg[w][1]), ("Тасралт бүр дээр зүүн ба баруун талын хязгаарыг хараарай.", "At each break look at the left and the right limits."), [f"Eq({len({rem, jump, r})}, 3)"], fig=gr(p, dots, opens, verticals=[dict(x=r, dashed=True)]))


CD = [("\\frac{x^2 - 1}{x - 1}", "x \\ne 1", "3", "x = 1", 1, 3, "$x \\to 1$ үед хязгаар $2$, харин $f(1) = 3$.", "As $x \\to 1$ the limit is $2$, but $f(1) = 3$.", [cl(1, "(x**2-1)/(x-1)", 2), "Ne(2, 3)"]),
      ("x + 2", "x \\le 0", "5 - x", "x > 0", 0, 2, "$f(0) = 2$ утгатай. Зүүн талын хязгаар $2$, баруун талынх $5$.", "$f(0) = 2$ exists. The left limit is $2$ and the right limit is $5$.", [cl(0, "x+2", 2), cl(0, "5-x", 5), "Ne(2, 5)"]),
      ("\\frac{x^2 - 16}{x - 4}", "x < 4", "x + 4", "x > 4", 4, 1, "Аль ч мөрөнд $x = 4$ ороогүй тул $f(4)$ утгагүй. Хязгаар нь $8$ боловч хамаагүй.", "Neither row includes $x = 4$, so $f(4)$ has no value. The limit is $8$, but that does not help.", [cl(4, "(x**2-16)/(x-4)", 8), "Eq(4+4, 8)"])]


@G.kind("explain", 2, [0, 1, 2])
def _(i):
    a1, c1, a2, c2, a, r, mn, en, ch = CD[i]
    f = cs((a1, c1), (a2, c2))
    L = f"$\\displaystyle\\lim_{{x \\to {a}}} f(x)$"
    msg = {1: (f"$f({a})$ утгатай байна.", f"$f({a})$ does have a value."), 2: (f"$x \\to {a}$ үед зүүн, баруун талын хязгаар тэнцүү байна." if r != 1 else "Түүнээс өмнөх нөхцөл биелэх эсэхийг эхлээд шалгаарай.", "The two one-sided limits do agree." if r != 1 else "First check whether an earlier condition already fails."), 3: ("Түүнээс өмнөх нөхцөл биелэх эсэхийг эхлээд шалгаарай.", "First check whether an earlier condition already fails."), 0: (f"$f$ функц $x = {a}$ дээр тасралттай. Нэг нөхцөл биелэхгүй.", f"$f$ is not continuous at $x = {a}$. One condition does fail.")}
    return P(f"$f(x) = {f}$. $f$ функц $x = {a}$ дээр тасралтгүй байх гурван нөхцөл: ($1$) $f({a})$ утгатай; ($2$) {L} оршин байна; ($3$) эдгээр нь тэнцүү. Биелэхгүй хамгийн эхний нөхцөлийн дугаарыг бичээрэй. Бүгд биелбэл $0$ гэж бичээрэй.", f"$f(x) = {f}$. For $f$ to be continuous at $x = {a}$: ($1$) $f({a})$ has a value; ($2$) {L} exists; ($3$) the two are equal. Write the number of the first condition that fails, or $0$ if none fails.",
             n(r), [(n(j), "example", msg[j]) for j in (3, 2, 1, 0) if j != r], (mn + f" ${r}$ {'дүгээр' if r == 1 else 'дугаар'} нөхцөл биелэхгүй.", en + f" Condition ${r}$ fails."),
             (f"Эхлээд $f({a})$ хэд болохыг олоорой.", f"First find $f({a})$."), ch)


@G.kind("reverse", 2, [("\\frac{x^2 + x - 6}{x - 2}", "(x**2+x-6)/(x-2)", 2, 5, "x + 3", [(2, "Энэ нь $x$ ойртох тоо. $k$ нь хязгаартай тэнцүү.", "That is the number $x$ approaches. $k$ equals the limit."), (-1, "Хураасны дараа $x + 3$ үлдэнэ. Тэмдгийг алджээ.", "After cancelling, $x + 3$ is left. The sign was lost.")]),
                       ("\\frac{\\sqrt{x} - 2}{x - 4}", "(sqrt(x)-2)/(x-4)", 4, Q(1, 4), "\\frac{1}{\\sqrt{x} + 2}", [(4, "Бутархайг урвуу авчээ.", "The fraction is upside down."), (Q(1, 2), "$\\sqrt{4} + 2 = 4$. Нэг нэмэгдэхүүнийг орхижээ.", "$\\sqrt{4} + 2 = 4$. One term was left out.")]),
                       ("\\frac{x^2 - 9}{2x + 6}", "(x**2-9)/(2*x+6)", -3, -3, "\\frac{x - 3}{2}", [(-6, "Хуваарийн $2$ үржигдэхүүнийг мартжээ.", "The factor $2$ of the denominator was forgotten."), (3, "Тэмдгийг алджээ.", "The sign was lost.")])])
def _(f, s, a, k, sm, bad):
    g = cs((f, f"x \\ne {a}"), ("k", f"x = {a}"))
    return P(f"$f(x) = {g}$ функц $x = {a}$ дээр тасралтгүй бол $k$-г олоорой.", f"$f(x) = {g}$ is continuous at $x = {a}$. Find $k$.",
             n(k), [("$0$", "zero-form"), *((n(b), "arith", (mn, en)) for b, mn, en in bad)],
             (f"$k$ нь $x \\to {a}$ үеийн хязгаартай тэнцүү. Хураахад ${sm}$, хязгаар нь ${rat(k)}$.", f"$k$ must equal the limit as $x \\to {a}$. Cancelling gives ${sm}$, and the limit is ${rat(k)}$."),
             (f"$f({a})$ ба хязгаар тэнцүү байх ёстой.", f"$f({a})$ and the limit must be equal."), [cl(a, s, k)])


@G.kind("multi-step", 2, [(-2, 2), (3, -1), (4, 0)])
def _(p, r):
    D_ = mul([1, -p], [1, -r])
    t = lambda *v: "$" + ",\\ ".join(f"x = {u}" for u in sorted(v)) + "$"
    f = F(bx(p), pl(D_))
    return P(f"$f(x) = {f}$ функцийн бүх тасралтын цэгийг $x = \\ldots$ хэлбэрээр бичээрэй.", f"Write all the points where $f(x) = {f}$ is discontinuous, in the form $x = \\ldots$",
             t(p, r), [(t(r), "one-of-two", (f"$x = {p}$ үед үржигдэхүүн хураагдах ч $f({p})$ утгагүй. Энэ нь ч тасралт.", f"At $x = {p}$ the factor cancels, but $f({p})$ still has no value. That is a discontinuity too.")), (t(p), "one-of-two", (f"$x = {r}$ үед ч хуваарь тэг болно.", f"The denominator is zero at $x = {r}$ as well.")), (t(-p, -r) if {-p, -r} != {p, r} else t(p, 0, r), "sign", ("Хуваарь ямар $x$-д тэг болохыг шалгаарай.", "Check for which $x$ the denominator is zero."))],
             (f"Хуваарь $x = {min(p, r)}$ ба $x = {max(p, r)}$ үед тэг. Нэг нь цоорхой, нөгөө нь босоо асимптот, хоёулаа тасралт.", f"The denominator is zero at $x = {min(p, r)}$ and $x = {max(p, r)}$. One is a hole and the other a vertical asymptote. Both are discontinuities."),
             ("Функц утгагүй байх бүх $x$-ийг олоорой.", "Find every $x$ where the function has no value."), [f"Eq({ps(D_)}.subs(x, {p}), 0)", f"Eq({ps(D_)}.subs(x, {r}), 0)"])


@G.kind("figure", 2, [([3, -1, -4, 2, 5], 0, 2), ([-2, 4, 1, -3, 6], 0, 3), ([1, 2, 6, 4, 5], 3, 1)])
def _(v, c, k):
    assert sum((a - c) * (b - c) < 0 for a, b in zip(v, v[1:])) == k
    t = table(["$x$", *(f"${i}$" for i in range(1, 6))], [["$f(x)$", *map(n, v)]])
    return P(f"$f$ нь $[1,\\ 5]$ завсарт тасралтгүй. $f(x) = {c}$ тэгшитгэл энэ завсарт хамгийн багадаа хэдэн шийдтэй байх нь гарцаагүй вэ?{t}", f"$f$ is continuous on $[1,\\ 5]$. What is the least number of solutions that $f(x) = {c}$ must have on this interval?{t}",
             n(k), [(n(k + 1), "arith", (f"Утга ${c}$ тооны нэг талаас нөгөөд хэдэн удаа шилжсэнийг тоолоорой.", f"Count how many times the values cross from one side of ${c}$ to the other.")), ("$0$" if c else n(k - 1), "example", (f"Хүснэгтэд ${c}$ байхгүй ч тасралтгүй функц завсрын утгыг алгасахгүй." if c else "Нэг шилжилтийг орхижээ.", f"There is no ${c}$ in the table, but a continuous function cannot skip a value in between." if c else "One crossing was missed.")), (n(4), "arith", ("Энэ нь хүснэгтийн завсрын тоо. Завсар бүрд заавал шийд байх албагүй.", "That is the number of intervals in the table. Not every one must contain a solution.")), (n(5), "arith", ("Энэ нь хүснэгтийн утгын тоо.", "That is the number of values in the table."))],
             (f"Хөрш хоёр утга ${c}$ тооны хоёр талд байх завсар ${k}$ байна. Завсрын утгын теорем ёсоор тэдгээр бүрд дор хаяж нэг шийд бий.", f"In ${k}$ of the intervals the two neighbouring values lie on opposite sides of ${c}$. By the Intermediate Value Theorem each of these contains at least one solution."),
             (f"Утга бүр ${c}$ тооноос их үү, бага уу?", f"Is each value above or below ${c}$?"), [f"({v[i]}-{c})*({v[i+1]}-{c}) {'<' if (v[i]-c)*(v[i+1]-c) < 0 else '>'} 0" for i in range(4)])


@G.kind("reverse", 2, [([1, 0, 1, -20], 2), ([1, 0, 2, 7], -2), ([2, 0, -1, -9], 1)])
def _(c, k):
    lo, hi = ev(c, k), ev(c, k + 1)
    assert lo < 0 < hi
    return P(f"${pl(c)} = 0$ тэгшитгэл ганц бодит шийдтэй. Тэр нь $n$ ба $n + 1$ гэсэн дараалсан хоёр бүхэл тооны хооронд байна. $n$-ийг олоорой.", f"The equation ${pl(c)} = 0$ has exactly one real solution. It lies between two consecutive integers $n$ and $n + 1$. Find $n$.",
             n(k), [(n(k + 1), "arith", ("Энэ нь завсрын баруун зах. $n$ нь бага тоо.", "That is the right end. $n$ is the smaller number.")), (n(k - 1), "arith", (f"$x = {k-1}$ ба $x = {k}$ үед зүүн тал ижил тэмдэгтэй байна.", f"At $x = {k-1}$ and at $x = {k}$ the left side has the same sign.")), (n(-k), "sign")],
             (f"$f(x) = {pl(c)}$ тасралтгүй. $f({k}) = {rat(lo)} < 0$, $f({k+1}) = {rat(hi)} > 0$ тул шийд энэ хоёрын хооронд байна.", f"$f(x) = {pl(c)}$ is continuous. $f({k}) = {rat(lo)} < 0$ and $f({k+1}) = {rat(hi)} > 0$, so the solution is between them."),
             ("Бүхэл тоо орлуулж, тэмдэг хаана солигдохыг олоорой.", "Try integers and see where the sign changes."), [f"{ps(c)}.subs(x, {k}) < 0", f"{ps(c)}.subs(x, {k+1}) > 0", f"{ps(c)}.subs(x, {k-1}) < 0"])


@G.kind("reverse", 3, [(-1, "x^2 + 3", 4, 2, "x - 7", -5), (1, "2x", 2, 3, "x^2 + 3", 12), (-2, "x^2", 4, 2, "3x", 6)])
def _(p, l, u, q, r, v):
    a = Q(v - u, q - p)
    b = u - a * p
    f = cs((l, f"x \\le {p}"), ("ax + b", f"{p} < x < {q}"), (r, f"x \\ge {q}"))
    lp = lambda t: f"{'-' if t < 0 else ''}{'' if abs(t) == 1 else abs(t)}a + b"
    return P(f"$f(x) = {f}$ функц хаа сайгүй тасралтгүй. $(a,\\ b)$ хосыг олоорой.", f"$f(x) = {f}$ is continuous everywhere. Find the pair $(a,\\ b)$.",
             pr(a, b), [(pr(-a, b), "sign", ("$a$-гийн тэмдгийг алджээ. Хоёр захын утгаар шалгаарай.", "The sign of $a$ was lost. Check with the two end values.")), (pr(a, u), "arith", (f"${u}$ нь $x = {p}$ үеийн утга, $b$ биш.", f"${u}$ is the value at $x = {p}$, not $b$.")), (pr(a, -b), "sign", ("$b$-гийн тэмдгийг алджээ. Хоёр захын утгаар шалгаарай.", "The sign of $b$ was lost. Check with the two end values."))],
             (f"$x = {p}$ дээр ${lp(p)} = {u}$, $x = {q}$ дээр ${lp(q)} = {v}$. Хасахад $a = {rat(a)}$, дараа нь $b = {rat(b)}$.", f"At $x = {p}$, ${lp(p)} = {u}$ and at $x = {q}$, ${lp(q)} = {v}$. Subtracting gives $a = {rat(a)}$, and then $b = {rat(b)}$."),
             ("Залгаас бүр дээр зүүн, баруун талын хязгаарыг тэнцүүлээрэй.", "Make the two sides equal at each joint."), [f"Eq({S(a)}*({p})+({S(b)}), {u})", f"Eq({S(a)}*({q})+({S(b)}), {v})"])


@G.kind("recall", 3, [3, 1, 5])
def _(r):
    f = F(1, f"x^2 + kx + {r*r}")
    I = lambda a, s: f"${-a} {s} k {s} {a}$"
    return P(f"$f(x) = {f}$ функц бүх $x$-д тасралтгүй байх $k$-гийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"Write all the values of $k$ for which $f(x) = {f}$ is continuous for every $x$, as a double inequality.",
             I(2 * r, "<"), [(I(2 * r, "\\le"), "strict", (f"$k = {2*r}$ үед хуваарь $x = {-r}$ дээр тэг болно.", f"At $k = {2*r}$ the denominator is zero at $x = {-r}$.")), (f"$k > {2*r}$", "example", ("Энэ үед хуваарь хоёр язгууртай, функц хоёр цэгт тасралттай.", "Then the denominator has two roots and the function has two breaks.")), (I(4 * r * r, "<"), "arith", (f"$k^2 < {4*r*r}$ тэнцэтгэл бишээс язгуур аваагүй байна.", f"The square root of $k^2 < {4*r*r}$ was not taken."))],
             (f"Хуваарь хэзээ ч тэг болохгүй байх ёстой: $k^2 - 4 \\cdot {r*r} < 0$, эндээс ${-2*r} < k < {2*r}$.", f"The denominator must never be zero: $k^2 - 4 \\cdot {r*r} < 0$, so ${-2*r} < k < {2*r}$."),
             ("Хуваарь дахь квадрат гурван гишүүнт язгуургүй байх нөхцөлийг бичээрэй.", "Write the condition for the quadratic in the denominator to have no roots."), [f"Eq(({2*r})**2-4*{r*r}, 0)", f"({2*r-1})**2-4*{r*r} < 0", f"({2*r+1})**2-4*{r*r} > 0"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдаа, дүгнэлт, холимог бодлого", "Mistakes, claims and mixed problems"),
         ("Хязгаарын хэлбэрийг эхлээд тогтоогоод аргаа шийдээрэй.", "Decide the form of the limit first, then the method."),
         ("Алдааг засаж, дүгнэлтийг шалгаж, хязгаарын хэд хэдэн санааг хамтад нь хэрэглэх.", "Correct mistakes, test claims, and combine several ideas about limits."),
         ("Тоо, $\\frac{0}{0}$, $\\frac{c}{0}$, эсвэл $x \\to \\infty$. Тохиолдол бүр өөрийн аргатай.", "A number, $\\frac{0}{0}$, $\\frac{c}{0}$ or $x \\to \\infty$. Each case has its own method."))


@H.kind("find-the-mistake", 2, [(1, 2, -1, ("Номин", "Nomin")), (-2, 3, 1, ("Тэмүүлэн", "Temuulen")), (4, 1, -3, ("Ануужин", "Anujin"))])
def _(p, q, r, nm):
    N, D_ = mul([1, -p], [1, -q]), mul([1, -p], [1, -r])
    L = Q(p - q, p - r)
    f = lm(p, F(pl(N), pl(D_)))
    red = F(pl(N[1:]), pl(D_[1:]))
    return P(f"${f}$ хязгаарыг бодохдоо {nm[0]} хүртвэр, хуваариас $x^2$-ийг зурж хасаад ${red}$ болгож, хариуг $1$ гэжээ. Зөв хязгаарыг олоорой.", f"To find ${f}$, {nm[1]} crossed out $x^2$ in the numerator and the denominator, got ${red}$ and the answer $1$. Find the correct limit.",
             n(L), [("$1$", "arith", ("$x^2$ нь үржигдэхүүн биш, нэмэгдэхүүн. Нэмэгдэхүүнийг хурааж болохгүй.", "$x^2$ is a term, not a factor. Terms cannot be cancelled.")), ("$0$", "zero-form"), (n(1 / L), "upside-down")],
             (f"Зөвхөн үржигдэхүүнийг хураана: $\\frac{{({bx(p)})({bx(q)})}}{{({bx(p)})({bx(r)})}} = {F(bx(q), bx(r))}$. $x = {p}$ үед ${rat(L)}$.", f"Only factors cancel: $\\frac{{({bx(p)})({bx(q)})}}{{({bx(p)})({bx(r)})}} = {F(bx(q), bx(r))}$. At $x = {p}$ this is ${rat(L)}$."),
             ("Хураахын өмнө үржигдэхүүн болгон задална.", "Factor before you cancel."), [cl(p, f"{ps(N)}/{ps(D_)}", L), f"Eq({ps(N[1:])}.subs(x, {p})/{ps(D_[1:])}.subs(x, {p}), 1)"])


@H.kind("find-the-mistake", 2, [("5 + 2x - 3x^2", "4x^2 + 7", "(5+2*x-3*x**2)/(4*x**2+7)", Q(5, 4), Q(-3, 4), Q(5, 7)), ("1 - 6x^3", "9 + 2x^3", "(1-6*x**3)/(9+2*x**3)", Q(1, 9), -3, 3), ("7x + x^2", "2 - 5x^2", "(7*x+x**2)/(2-5*x**2)", Q(7, 2), Q(-1, 5), Q(1, 5))])
def _(N, D_, s, bad, L, o):
    f = lm("\\infty", F(N, D_))
    return P(f"Болд «Эхний коэффициентүүдийг хуваана» гээд ${f} = {rat(bad)}$ гэж бичжээ. Зөв хязгаарыг олоорой.", f"Bold said, “Divide the first coefficients,” and wrote ${f} = {rat(bad)}$. Find the correct limit.",
             n(L), [(n(bad), "arith", ("Эхэнд бичсэн гишүүд хамгийн их зэрэгтэй биш байна.", "The terms written first do not have the highest degree.")), (n(o), "arith" if o != -L else "sign", ("Тэмдгийг алджээ." if o == -L else "Энэ нь $x = 0$ үеийн утга.", "The sign was lost." if o == -L else "That is the value at $x = 0$.")), (n(1 / Q(L)), "upside-down")],
             (f"Хамгийн их зэрэгтэй гишүүдийн коэффициентийг авна. Хязгаар нь ${rat(L)}$.", f"Take the coefficients of the terms of highest degree. The limit is ${rat(L)}$."),
             ("Хүртвэр, хуваарийг зэргийн буурах дарааллаар дахин бичээрэй.", "Rewrite both parts in descending powers."), [f"Eq(limit({s}, x, oo), {S(L)})"])


@H.kind("compare", 2, [(3, -2, -3), (-1, 4, 2), (2, 0, 5)])
def _(p, q, r):
    f, g = F(pl(mul([1, -p], [1, -q])), pl(mul([1, -p], [1, -r]))), F(bx(q), bx(r))
    return P(f"$f(x) = {f}$, $g(x) = {g}$. $x$-ийн ямар утганд энэ хоёр функцийн зөвхөн нэг нь утгатай вэ?", f"$f(x) = {f}$ and $g(x) = {g}$. For what $x$ does only one of the two functions have a value?",
             n(p), [(n(r), "arith", (f"$x = {r}$ үед хоёулаа утгагүй.", f"At $x = {r}$ neither of them has a value.")), (n(q), "arith", (f"$x = {q}$ үед хоёулаа $0$ утгатай.", f"At $x = {q}$ both are equal to $0$.")), (("ийм $x$ байхгүй", "there is no such $x$"), "example", ("Үржигдэхүүнийг хураахад функцийн тодорхойлогдох муж өөрчлөгддөг.", "Cancelling a factor changes the domain of the function."))],
             (f"$f(x) = \\frac{{{'x' if q == 0 else '(' + bx(q) + ')'}({bx(p)})}}{{({bx(p)})({bx(r)})}}$. $x = {p}$ үед $f$ утгагүй, харин $g({p}) = {rat(Q(p-q, p-r))}$. Энэ цэг $f$-ийн графикийн цоорхой.", f"$f(x) = \\frac{{{'x' if q == 0 else '(' + bx(q) + ')'}({bx(p)})}}{{({bx(p)})({bx(r)})}}$. At $x = {p}$, $f$ has no value but $g({p}) = {rat(Q(p-q, p-r))}$. This is the hole in the graph of $f$."),
             ("$f$-ийн хуваарь хэзээ тэг болох вэ? $g$-ийнх хэзээ тэг болох вэ?", "When is the denominator of $f$ zero? When is that of $g$ zero?"), [f"Eq({ps(mul([1, -p], [1, -r]))}.subs(x, {p}), 0)", f"Ne({p}-({r}), 0)", cl(p, f"{ps(mul([1, -p], [1, -q]))}/{ps(mul([1, -p], [1, -r]))}", Q(p - q, p - r))])


AST = [("үргэлж үнэн", "always true"), ("заримдаа үнэн", "sometimes true"), ("хэзээ ч үнэн биш", "never true")]
CLAIMS = [
    ("$f(3) = 7$ бол $\\displaystyle\\lim_{x \\to 3} f(x) = 7$", "If $f(3) = 7$, then $\\displaystyle\\lim_{x \\to 3} f(x) = 7$", 1, "$f(x) = 2x + 1$ функцийн хувьд үнэн. $f(3) = 7$ боловч бусад $x$-д $f(x) = x$ байвал хязгаар нь $3$, тул худал.", "It is true for $f(x) = 2x + 1$. If $f(3) = 7$ but $f(x) = x$ everywhere else, the limit is $3$, so it is false.", ["Eq(limit(2*x+1, x, 3), 7)", "Ne(limit(x, x, 3), 7)"]),
    ("$f$ функц $x = 2$ дээр тасралтгүй бол $\\displaystyle\\lim_{x \\to 2} f(x)$ оршин байна", "If $f$ is continuous at $x = 2$, then $\\displaystyle\\lim_{x \\to 2} f(x)$ exists", 0, "Хязгаар оршин байх нь тасралтгүй байдлын тодорхойлолтын нэг нөхцөл.", "The existence of the limit is one of the conditions in the definition of continuity.", ["Eq(limit(x**2, x, 2), 4)"]),
    ("$\\displaystyle\\lim_{x \\to 1^-} f(x) = 2$ ба $\\displaystyle\\lim_{x \\to 1^+} f(x) = 5$ бол $f$ функц $x = 1$ дээр тасралтгүй", "If $\\displaystyle\\lim_{x \\to 1^-} f(x) = 2$ and $\\displaystyle\\lim_{x \\to 1^+} f(x) = 5$, then $f$ is continuous at $x = 1$", 2, "Зүүн, баруун талын хязгаар зөрсөн тул хязгаар оршин байхгүй. $f(1)$ ямар ч утгатай байсан засагдахгүй.", "The two sides disagree, so there is no limit. No value of $f(1)$ can repair that.", ["Ne(2, 5)"])]


@H.kind("explain", 3, [0, 1, 2])
def _(i):
    m, e, r, wm, we, ch = CLAIMS[i]
    return P(f"«{m}» гэсэн өгүүлбэр үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"Is this always, sometimes or never true? “{e}.”",
             AST[r], [*((AST[j], "example") for j in range(3) if j != r), (("зөвхөн олон гишүүнтийн хувьд үнэн", "true only for polynomials"), "example", ("Олон гишүүнт биш функц авч шалгаарай.", "Test it with a function that is not a polynomial."))],
             (wm, we), ("Цоорхойтой, үсрэлттэй, тасралтгүй гурван график төсөөлөөрэй.", "Picture three graphs: one with a hole, one with a jump and a continuous one."), ch)


CO = [([(-5, 2), (-1, -2), (4, 3)], -1, -2, 4, "x - 3", "x-3", 2), ([(-5, -4), (3, 4), (5, 2)], 3, 4, -1, "2x + 1", "2*x+1", 1), ([(-6, 0), (-3, 4), (2, -1), (5, 2)], 2, -1, 5, "x^2 - 2", "x**2-2", -2)]


@H.kind("figure", 3, [0, 1, 2])
def _(i):
    p, c, L, v, t, s, a = CO[i]
    at = lambda x: next(Q(b) + Q(d - b, e - q) * (x - q) for (q, b), (e, d) in zip(p, p[1:]) if q <= x <= e)
    q = f"${lm(a, f'f({t})')}$"
    w = at(a)
    return P(f"Зурагт $y = f(x)$ графикийг өгчээ. {q} хязгаарыг олоорой.", f"The figure shows the graph of $y = f(x)$. Find {q}.",
             n(L), [(n(v), "value-not-limit"), (n(c), "arith", ("Энэ нь дотор талын илэрхийллийн хязгаар. Одоо $f$-ийг хараарай.", "That is the limit of the inside. Now look at $f$.")), (n(w), "arith", (f"$f$-ийг $x = {a}$ дээр уншсан байна. Дотор талын илэрхийлэл өөр тоонд ойртоно.", f"$f$ was read at $x = {a}$. The inside approaches a different number."))],
             (f"$x \\to {a}$ үед ${t} \\to {c}$. График $x = {c}$ орчимд ${L}$ өндөрт ойртоно. $f({c}) = {v}$ нь хамаагүй.", f"As $x \\to {a}$, ${t} \\to {c}$. Near $x = {c}$ the graph approaches the height ${L}$. The value $f({c}) = {v}$ does not matter."),
             ("Эхлээд хаалтан доторх илэрхийлэл ямар тоонд ойртохыг олоорой.", "First find what the expression in the brackets approaches."), [cl(a, s, c), f"Eq({S(at(c))}, {L})"], fig=gr([p], [(c, v)], [(c, L)]))


@H.kind("figure", 3, [(0, 3), (2, -1), (-1, 2)])
def _(a, c):
    sq = "x^2" if a == 0 else f"({bx(a)})^2"
    t = f"{c} - {sq} \\le f(x) \\le {c} + {sq}"
    lo, hi = (lambda x: c - (x - a) ** 2), (lambda x: c + (x - a) ** 2)
    return P(f"$f$ функцийн томьёо мэдэгдэхгүй, гэхдээ бүх $x$-д ${t}$. Зурагт хоёр захын муруйг өгчээ. ${lm(a, 'f(x)')}$ хязгаарыг олоорой. {SAYDNE[0]}", f"The formula of $f$ is not known, but ${t}$ for every $x$. The figure shows the two outer curves. Find ${lm(a, 'f(x)')}$. {SAYDNE[1]}",
             n(c), [(DNE, "example", ("$f$-ийн томьёо мэдэгдэхгүй ч хоёр муруйн завсар $f(x)$-ийг шахаж байна.", "The formula is unknown, but the two curves leave $f(x)$ no room.")), (n(a), "arith", ("Энэ нь $x$ ойртох тоо.", "That is the number $x$ approaches.")), (n(-c), "sign", ("Хоёр муруйн уулзах цэгийн өндрийг дахин уншаарай.", "Read again the height at which the two curves meet."))],
             (f"$x \\to {a}$ үед хоёр захын муруй хоёулаа ${c}$ тоонд ойртоно. $f(x)$ тэдний хооронд байх тул хязгаар нь ${c}$.", f"As $x \\to {a}$ both outer curves approach ${c}$. $f(x)$ is between them, so its limit is ${c}$."),
             (f"$x = {a}$ орчимд хоёр муруйн хоорондох зай хэд болох вэ?", f"What happens to the gap between the two curves near $x = {a}$?"), [cl(a, f"{c}-(x-({a}))**2", c), cl(a, f"{c}+(x-({a}))**2", c)], fig=plane(paths=curve(lo, (-6, 6), (-6, 6), n=120) + curve(hi, (-6, 6), (-6, 6), n=120)))


@H.kind("multi-step", 3, [(1, 5, 4, -1, 2), (-2, -3, 2, 5, 1), (0, 7, 6, -5, 4)])
def _(p, u, q, v, x):
    m = Q(v - u, q - p)
    y = u + m * (x - p)
    l, r = lm(p, f"f(x) = {u}", "+"), lm(q, f"f(x) = {v}", "-")
    return P(f"${p} < x < {q}$ завсарт $f$ функцийн график шулуун хэрчим. ${l}$, ${r}$ бол $f({x})$ утгыг олоорой.", f"For ${p} < x < {q}$ the graph of $f$ is a straight segment. ${l}$ and ${r}$. Find $f({x})$.",
             n(y), [(n(Q(u + v, 2)), "arith", (f"Энэ нь хэрчмийн дундаж цэгийн өндөр. $x = {x}$ нь дунд нь биш.", f"That is the height of the midpoint. $x = {x}$ is not in the middle.")), (n(m), "arith", ("Энэ нь хэрчмийн налалт.", "That is the slope of the segment.")), (n(v - m * (x - p)), "order", ("Хоёр захын хязгаарыг сольж авчээ.", "The limits at the two ends were swapped."))],
             (f"Хэрчмийн үзүүрүүд ${pt(p, u)}$ ба ${pt(q, v)}$ цэгүүдэд ойртоно. Налалт ${rat(m)}$. $f({x}) = {u} {'-' if m < 0 else '+'} {rat(abs(m))} \\cdot {x-p} = {rat(y)}$.", f"The ends of the segment approach ${pt(p, u)}$ and ${pt(q, v)}$. The slope is ${rat(m)}$. $f({x}) = {u} {'-' if m < 0 else '+'} {rat(abs(m))} \\cdot {x-p} = {rat(y)}$."),
             ("Хязгаарууд хэрчмийн хоёр үзүүрийн өндрийг өгнө.", "The limits give the heights of the two ends."), [f"Eq({u}+{S(m)}*({x}-({p})), {S(y)})", f"Eq({u}+{S(m)}*({q}-({p})), {v})"])


SX = [("\\frac{\\sin 5x}{2x}", "sin(5*x)/(2*x)", Q(5, 2), "\\frac{5}{2} \\cdot \\frac{\\sin 5x}{5x}", [(Q(2, 5), "upside-down", None, None), (1, "arith", "Хуваарьт $5x$ биш, $2x$ байна.", "The denominator is $2x$, not $5x$.")]),
      ("\\frac{\\sin 3x}{\\sin 4x}", "sin(3*x)/sin(4*x)", Q(3, 4), "\\frac{3}{4} \\cdot \\frac{\\sin 3x}{3x} \\cdot \\frac{4x}{\\sin 4x}", [(Q(4, 3), "upside-down", None, None), (1, "arith", "Хоёр синусын дотор өөр өөр илэрхийлэл байна.", "The two sines have different expressions inside.")]),
      ("\\frac{1 - \\cos^2 x}{4x^2}", "(1-cos(x)**2)/(4*x**2)", Q(1, 4), "\\frac{1}{4} \\cdot \\left(\\frac{\\sin x}{x}\\right)^2", [(4, "upside-down", None, None), (1, "arith", "Хуваарийн $4$ коэффициентийг мартжээ.", "The coefficient $4$ of the denominator was forgotten.")])]


@H.kind("multi-step", 4, [0, 1, 2])
def _(i):
    f, s, L, w, bad = SX[i]
    k = "$\\displaystyle\\lim_{x \\to 0} \\frac{\\sin x}{x} = 1$"
    return P(f"$x$ радианаар өгөгдсөн. {k} гэдгийг ашиглан ${lm(0, f)}$ хязгаарыг олоорой.", f"$x$ is in radians. Use {k} to find ${lm(0, f)}$.",
             n(L), [("$0$", "zero-form", ("$\\frac{0}{0}$ нь $0$ гэсэн хариу биш. Өгсөн хязгаарыг ашиглахаар хувиргаарай.", "$\\frac{0}{0}$ is not the answer $0$. Rewrite the fraction so that the given limit can be used.")), *((n(b), t, *([(mn, en)] if mn else [])) for b, t, mn, en in bad)],
             (f"${w}$. $x \\to 0$ үед синустай бутархай бүр $1$ тоонд ойртох тул хариу ${rat(L)}$.", f"${w}$. As $x \\to 0$ each fraction with a sine goes to $1$, so the answer is ${rat(L)}$."),
             ("Синусын доторх илэрхийлэл ба түүний хуваарийг ижил болгоорой." if i < 2 else "$1 - \\cos^2 x$-ийг синусаар илэрхийлээрэй.", "Make the expression inside each sine match its denominator." if i < 2 else "Write $1 - \\cos^2 x$ with a sine."), [f"Eq(limit({s}, x, 0), {S(L)})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү боловч зөвхөн энэ сэдвийн мэдлэгээр бодогдоно.", "Hard, but everything needed is in this unit."),
         ("Хязгаарын хэд хэдэн аргыг нэг бодлогод хослуулах.", "Combine several limit methods in one problem."),
         ("Хязгаар оршин байх нөхцөл өөрөө тэгшитгэл өгнө.", "The condition that a limit exists is itself an equation."))


@X.kind("multi-step", 5, [("(\\sqrt{x^2 + 6x} - x)", "sqrt(x**2+6*x)-x", 3, "\\frac{6x}{\\sqrt{x^2 + 6x} + x}", 6), ("(x - \\sqrt{x^2 - 8x})", "x-sqrt(x**2-8*x)", 4, "\\frac{8x}{x + \\sqrt{x^2 - 8x}}", 8), ("(\\sqrt{4x^2 + 20x} - 2x)", "sqrt(4*x**2+20*x)-2*x", 5, "\\frac{20x}{\\sqrt{4x^2 + 20x} + 2x}", 10)])
def _(f, s, L, w, dbl):
    return P(f"${lm(chr(92) + 'infty', f)}$ хязгаарыг олоорой.", f"Find ${lm(chr(92) + 'infty', f)}$.",
             n(L), [("$0$", "example", ("Хоёр хэсэг хоёулаа хязгааргүй өсөх боловч ялгавар нь тэг болох албагүй. Том тоо орлуулж шалгаарай.", "Both parts grow without bound, but their difference need not go to zero. Try a large number.")), (INF, "example", ("Хоёр хэсэг бараг ижил хурдаар өсөх тул ялгавар нь төгсгөлөг үлдэнэ.", "The two parts grow at almost the same rate, so the difference stays finite.")), (n(dbl), "arith", ("Хосмогоор үржүүлэхэд хуваарьт хоёр нэмэгдэхүүн гарна. Нэгийг нь орхижээ.", "Multiplying by the conjugate gives two terms in the denominator. One was left out."))],
             (f"Хосмогоор үржүүлж, хуваахад ${w}$. Хүртвэр, хуваарийг $x$-д хуваахад хязгаар ${L}$.", f"Multiply and divide by the conjugate: ${w}$. Divide both parts by $x$ and the limit is ${L}$."),
             ("Илэрхийллийг хосмогоор нь үржүүлж, хуваагаарай.", "Multiply and divide by the conjugate."), [f"Eq(limit({s}, x, oo), {L})"])


@X.kind("reverse", 5, [(2, Q(3, 2)), (3, Q(1, 2)), (5, -1)])
def _(c, L):
    L = Q(L)
    a, b = 2 * c * L, c * c
    f = lm(0, f"\\frac{{\\sqrt{{ax + b}} - {c}}}{{x}} = {rat(L)}")
    return P(f"${f}$ бол $(a,\\ b)$ хосыг олоорой.", f"${f}$. Find the pair $(a,\\ b)$.",
             pr(a, b), [(pr(a / 2, b), "arith", (f"$\\sqrt{{ax + b}} + {c}$ нийлбэр ${2*c}$ тоонд ойртоно, ${c}$ биш.", f"The sum $\\sqrt{{ax + b}} + {c}$ approaches ${2*c}$, not ${c}$.")), (pr(a, c), "arith", (f"$\\sqrt{{b}} = {c}$ тул $b$ нь ${c}$ биш.", f"$\\sqrt{{b}} = {c}$, so $b$ is not ${c}$.")), (pr(-a, b), "sign")],
             (f"$x \\to 0$ үед хүртвэр тэг байх ёстой: $\\sqrt{{b}} = {c}$, $b = {b}$. Хосмогоор үржүүлэхэд ${F('a', f'{chr(92)}sqrt{{ax + {b}}} + {c}')} \\to {F('a', 2*c)} = {rat(L)}$, $a = {a}$.", f"The numerator must go to zero: $\\sqrt{{b}} = {c}$, $b = {b}$. Multiplying by the conjugate gives ${F('a', f'{chr(92)}sqrt{{ax + {b}}} + {c}')} \\to {F('a', 2*c)} = {rat(L)}$, so $a = {a}$."),
             ("Хязгаар төгсгөлөг байхын тулд $x = 0$ үед хүртвэр хэд байх ёстой вэ?", "For a finite limit, what must the numerator be at $x = 0$?"), [cl(0, f"(sqrt(({a})*x+{b})-{c})/x", L)])


@X.kind("reverse", 5, [(1, 4, 1, 1), (2, 3, 0, -1), (3, -2, 4, 2)])
def _(m, k, p, q):
    b = k - m * q
    f = lm("\\infty", f"\\left(\\frac{{{pl([m, k, p])}}}{{{pl([1, q])}}} - ax - b\\right) = 0")
    c = p - b * q
    return P(f"${f}$ бол $(a,\\ b)$ хосыг олоорой.", f"${f}$. Find the pair $(a,\\ b)$.",
             pr(m, b), [(pr(m, k), "arith", ("Зөвхөн хүртвэрийн коэффициентийг авчээ. Хуваарийн сул гишүүн ч нөлөөлнө.", "Only the coefficients of the numerator were used. The constant in the denominator matters too.")), (pr(m, k + m * q), "sign", ("Хуваах үйлдэлд хасахын оронд нэмжээ.", "In the division a subtraction was done as an addition.")), (pr(m, -b), "sign")],
             (f"Хуваахад $\\frac{{{pl([m, k, p])}}}{{{pl([1, q])}}} = {pl([m, b])} {'-' if c < 0 else '+'} {F(abs(c), pl([1, q]))}$. Сүүлийн бутархай $0$ рүү ойртох тул $a = {m}$, $b = {b}$.", f"Division gives $\\frac{{{pl([m, k, p])}}}{{{pl([1, q])}}} = {pl([m, b])} {'-' if c < 0 else '+'} {F(abs(c), pl([1, q]))}$. The last fraction goes to $0$, so $a = {m}$, $b = {b}$."),
             ("Олон гишүүнтийг үлдэгдэлтэй хуваагаарай.", "Divide the polynomials with a remainder."), [f"Eq(limit({ps([m, k, p])}/{ps([1, q])} - {m}*x - ({b}), x, oo), 0)"])


@X.kind("figure", 5, [Q(1), Q(2), Q(1, 2)])
def _(k):
    h = 2 if k == Q(1, 2) else 1
    y = k * h * h
    ky = "x^2" if k == 1 else f"{rat(k)}x^2"
    q0 = y / 2 + 1 / (2 * k)
    L = 1 / (2 * k)
    m = -1 / (k * h)
    w = 3
    # y = m x + q0 is the perpendicular bisector of OP
    assert m * Q(h, 2) + q0 == y / 2
    M = lambda t: (float(t), float(m * t + q0))
    fig = plane(x=(-w, w), y=(-1, 5), paths=curve(lambda t: float(k) * t * t, (-w, w), (-1, 5), n=100) + [[(0.0, 0.0), (float(h), float(y))], [M(Q(-3, 2)), M(Q(2))]],
                points=[(float(h), float(y), "P"), (0.0, float(q0), "Q"), (0.0, 0.0, "O")])
    return P(f"$y = {ky}$ параболын $x > 0$ хэсэг дээр $P$ цэг авав. $O(0,\\ 0)$ нь координатын эх. $OP$ хэрчмийн дундаж перпендикуляр $y$ тэнхлэгийг $Q(0,\\ q)$ цэгт огтолно. $P$ цэг параболоор $O$ руу ойртоход $q$ ямар тоонд ойртох вэ?", f"The point $P$ is on the part of the parabola $y = {ky}$ with $x > 0$, and $O(0,\\ 0)$ is the origin. The perpendicular bisector of $OP$ meets the $y$-axis at $Q(0,\\ q)$. What number does $q$ approach as $P$ moves along the parabola towards $O$?",
             n(L), [("$0$", "example", ("$P$ цэг $O$ руу ойртоход перпендикуляр нь бараг хэвтээ болох ч $O$-гоор өнгөрөхгүй.", "As $P$ nears $O$ the bisector becomes almost horizontal, but it does not pass through $O$.")), (n(2 * L), "arith", ("Перпендикуляр $OP$ хэрчмийн дундаж цэгийг дайрна, $P$ цэгийг биш.", "The bisector goes through the midpoint of $OP$, not through $P$.")), (INF, "example", ("$q$-г $P$ цэгийн $x$ координатаар илэрхийлж шалгаарай.", "Write $q$ in terms of the $x$ coordinate of $P$ and check."))],
             (f"$P(t,\\ {ky.replace('x', 't')})$. $OP$ шулууны налалт ${'' if k == 1 else rat(k)}t$, перпендикулярынх $-{F(1, 't') if k == 1 else F(k.q, ('' if k.p == 1 else str(k.p)) + 't')}$. Дундаж цэгээс $q = {F('t^2', 2) if k == 1 else ('t^2' if k == 2 else F('t^2', 4))} + {rat(L)}$. $t \\to 0$ үед $q \\to {rat(L)}$.", f"Let $P(t,\\ {ky.replace('x', 't')})$. The slope of $OP$ is ${'' if k == 1 else rat(k)}t$ and that of the bisector is $-{F(1, 't') if k == 1 else F(k.q, ('' if k.p == 1 else str(k.p)) + 't')}$. The midpoint gives $q = {F('t^2', 2) if k == 1 else ('t^2' if k == 2 else F('t^2', 4))} + {rat(L)}$. As $t \\to 0$, $q \\to {rat(L)}$."),
             ("$P$-г $t$ координатаар илэрхийлж, дундаж перпендикулярын тэгшитгэлийг бичээрэй.", "Write $P$ with a coordinate $t$ and find the equation of the perpendicular bisector."), [cl(0, f"{S(k)}*t**2/2 + 1/(2*{S(k)})", L, x="t"), f"Eq(simplify(({S(k)}*t**2/2+1/(2*{S(k)}))**2 - (t**2 + ({S(k)}*t**2/2-1/(2*{S(k)}))**2)), 0)"], fig=fig)


PARTS = [A, B, C, D, E, F_, G, H, X]
