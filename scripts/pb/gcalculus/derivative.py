# -*- coding: utf-8 -*-
"""Calculus · The derivative.

Skill: pass from the average rate of change to the rate at one moment, read the
derivative as a slope and as a rate with a unit, read the graph of f' for what
it says about f, and differentiate powers, sine, cosine, e^x, ln x and sums.
What goes wrong: the average rate given as the rate at a point, the height of
the graph taken for its slope, h = 0 put in before cancelling, the power rule
used on a denominator or on e^x, a constant such as pi^2 differentiated like a
power, a slope counted in squares when the two axes have different scales.
Can do it: find a value or a constant of an unknown function from what is known
about its derivative, see a derivative hidden in a limit, and explain where and
why a derivative does not exist.
"""
import math

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, br, curve, dec, geo_fig, note, par, plane, pt, rat, seg, sg, table
from graph_kit import gf, touching, two

UNIT, PREFIX = "the-derivative", "cal-de"
TITLE = ("Уламжлал", "The Derivative")
BLURB = ("Өөрчлөлтийн дундаж ба агшин зуурын хурд, ялгаврын харьцаа, уламжлалын утга ба нэгж, $f$ ба $f'$-ийн график, уламжлал байхгүй цэг, зэрэгт функцийн дүрэм, $\\sin x$, $\\cos x$, $e^x$, $\\ln x$-ийн уламжлал.",
         "Average and instantaneous rates of change, the difference quotient, the meaning and unit of a derivative, the graphs of $f$ and $f'$, points with no derivative, the power rule, and the derivatives of $\\sin x$, $\\cos x$, $e^x$ and $\\ln x$.")
MASTERY = {
    "skill": ("Уламжлалыг шүргэгчийн налалт, агшин зуурын хурд, хязгаар гэж гурван янзаар уншиж, зэрэг, синус, косинус, $e^x$, $\\ln x$-ийн нийлбэрийн уламжлалыг олно.",
              "Read a derivative as a slope, as a rate at one moment and as a limit, and differentiate sums of powers, sine, cosine, $e^x$ and $\\ln x$."),
    "mistakes": [
        ("Завсар дээрх дундаж хурдыг цэг дээрх хурд гэж бичих.", "Giving the average rate over an interval as the rate at a point."),
        ("$f(a)$ утгыг $f'(a)$ гэж унших.", "Reading the value $f(a)$ as $f'(a)$."),
        ("$\\frac{1}{x^n}$-ийг зэрэг болгож бичихгүйгээр дүрэм хэрэглэх.", "Using the rule on $\\frac{1}{x^n}$ without writing it as a power first."),
        ("$\\pi^2$, $e^3$ зэрэг тогтмол тооноос тэгээс өөр уламжлал гаргах.", "Giving a constant such as $\\pi^2$ or $e^3$ a derivative that is not zero."),
        ("Хоёр тэнхлэгийн масштаб өөр байхад налалтыг нүд тоолж олох.", "Counting squares for a slope when the two axes have different scales."),
    ],
    "canDo": ("Уламжлалынх нь тухай мэдээллээс функцийн утга, тогтмолыг олж, хязгаарт нуугдсан уламжлалыг таньж, уламжлал хаана, яагаад байхгүйг тайлбарлана.",
              "Find values and constants of a function from facts about its derivative, spot a derivative hidden in a limit, and explain where and why a derivative does not exist."),
}
WHY.update({
    "sign": ("Тооцоонд нэг тэмдгийг алджээ.", "A sign was lost in the working."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "misread": ("Графикийг буруу уншжээ. Дахин хараарай.", "The graph was misread. Look again."),
    "height-not-slope": ("Энэ нь графикийн өндөр. Асуусан зүйл нь налалт.", "That is the height of the graph. The question is about the slope."),
    "average-not-point": ("Энэ нь завсар дээрх дундаж хурд, нэг агшны хурд биш.", "That is the average rate over an interval, not the rate at one moment."),
    "zero-form": ("$h = 0$ үед $\\frac{0}{0}$ гардаг ч энэ нь хязгаар $0$ гэсэн үг биш.", "At $h = 0$ the form is $\\frac{0}{0}$, but that does not make the limit $0$."),
    "off-by-one": ("Тоолохдоо нэгээр алджээ.", "The count is off by one."),
    "example": ("Тодорхой нэг функц аваад шалгаарай.", "Test it on a definite function."),
})
x = sp.Symbol("x", real=True)
h = sp.Symbol("h", real=True)
G6, G8 = (-6, 6), (-8, 8)


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def d_(v):
    """An exact decimal in maths."""
    return f"${dec(Q(str(v)))}$"


def end(t, v, case):
    """$t$ with the ending of the whole number v, the last number read in t."""
    return f"${t}$-{W(abs(v), case).rsplit('-', 1)[1]}"


def dr(a, case, f="f"):
    """$f'(a)$ with the ending of a."""
    return end(f"{f}'({a})", a, case)


def pl(cs, v="x"):
    """[2, -5, -3] -> 2x^2 - 5x - 3."""
    deg, t = len(cs) - 1, ""
    for i, c in enumerate(cs):
        c, e = Q(c), deg - i
        if c == 0:
            continue
        u = "" if e == 0 else v if e == 1 else f"{v}^{e}"
        a = u if abs(c) == 1 and u else rat(abs(c)) + u
        t = (("-" if c < 0 else "") + a) if not t else f"{t} {'-' if c < 0 else '+'} {a}"
    return t or "0"


def co(a, t):
    a = Q(a)
    return t if a == 1 else "-" + t if a == -1 else rat(a) + t


def term(a, t):
    """A signed term after another one."""
    a = Q(a)
    return f"{'-' if a < 0 else '+'} {co(abs(a), t)}"


def lm(to, body, v="h"):
    return f"\\displaystyle\\lim_{{{v} \\to {to}}} {body}"


def fl(p):
    return [(float(a), float(b)) for a, b in p]


def ip(p, t):
    """The broken line through p at t, and its slope just there."""
    for (a, b), (c, d) in zip(p, p[1:]):
        if a <= t <= c:
            return b + Q((d - b) * (t - a), c - a)


def slope(p, t):
    for (a, b), (c, d) in zip(p, p[1:]):
        if a < t < c:
            return Q(d - b, c - a)


def pr(a, b):
    return f"${pt(a, b)}$"


def labelled(xl, yl, **kw):
    """A data plot with named axes, Mongolian and English."""
    return tuple(plane(data=True, xLabel=xl[k], yLabel=yl[k], **kw) for k in (0, 1))




def nu(v):
    """A decimal when it ends, else a fraction."""
    v = Q(v)
    return dec(v) if 1000 % v.q == 0 else rat(v)


KMH = lambda v: (f"${nu(v)}$ км/ц", f"${nu(v)}$ km/h")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Өөрчлөлтийн дундаж хурд", "The average rate of change"),
         ("Дундаж хурд нь график дээрх хоёр цэгийг дайрсан огтлогчийн налалт.", "The average rate is the slope of the secant through two points of the graph."),
         ("Дундаж хурдыг график, хүснэгт, томьёоноос олж, буцааж хэрэглэх.", "Find an average rate from a graph, a table or a rule, and work back from it."),
         ("$f(x)$-ийн $x = a$-аас $x = b$ хүртэлх дундаж хурд: $\\frac{f(b) - f(a)}{b - a}$.", "The average rate of $f(x)$ from $x = a$ to $x = b$: $\\frac{f(b) - f(a)}{b - a}$."))


@A.kind("figure", 1, [(1, 0, 1, -1), (-1, 1, 2, 1), (1, -2, 2, 1)])
def _(s, c, k, side):
    # f(t) = s((t-c)^3 - 12(t-c))/8 + k has turning points at c-2 and c+2
    f = lambda t: s * ((t - c) ** 3 - 12 * (t - c)) / 8 + k
    fq = lambda t: Q(s * ((t - c) ** 3 - 12 * (t - c)), 8) + k
    a, b, o = c + 4 * side, c - 2 * side, c + 2 * side
    assert fq(a) == fq(b) and fq(a) != fq(o) and sorted(sp.solve(s * ((x - c) ** 3 - 12 * (x - c)) / 8 + k - fq(a), x)) == sorted([a, b])
    return P(f"Зурагт $y = f(x)$ функцийн графикийг өгчээ. $x = {a}$ ба $x = b$ хоёрын хооронд $f$-ийн өөрчлөлтийн дундаж хурд $0$. $b \\ne {a}$ бол $b$-г олоорой.", f"The figure shows the graph of $y = f(x)$. Between $x = {a}$ and $x = b$ the average rate of change of $f$ is $0$. Find $b$, given that $b \\ne {a}$.",
             n(b), [(n(o), "misread", (f"$x = {o}$ дээр график хэвтээ боловч тэндэх өндөр {end(f'f({a})', a, 'com')} тэнцүү биш.", f"The graph is flat at $x = {o}$, but its height there is not equal to $f({a})$.")), (n(fq(a)), "height-not-slope", (f"Энэ нь {end(f'f({a})', a, 'gen')} утга. Бодлого $x$-ийг асуусан.", f"That is the value $f({a})$. The question asks for an $x$.")), (n(-a), "misread", ("График $y$ тэнхлэгийн хувьд тэгш хэмтэй биш. Өндрийг нь шалгаарай.", "The graph is not symmetric about the $y$-axis. Check the height there."))],
             (f"Дундаж хурд $0$ бол $f(b) = f({a}) = {rat(fq(a))}$. $y = {rat(fq(a))}$ өндөрт байгаа нөгөө цэг нь $x = {b}$.", f"If the average rate is $0$, then $f(b) = f({a}) = {rat(fq(a))}$. The other point at the height $y = {rat(fq(a))}$ is at $x = {b}$."),
             ("Огтлогчийн налалт $0$ бол хоёр цэгийн өндөр ямар байх вэ?", "If the slope of the secant is $0$, how do the heights of the two points compare?"), [f"Eq(({s}*(({a}-({c}))**3-12*({a}-({c}))) - {s}*(({b}-({c}))**3-12*({b}-({c}))))/Rational({a}-({b})), 0)"],
             fig=plane(x=G6, y=G6, paths=curve(f, G6, G6, 160), points=[(a, float(fq(a)), "A")]))


@A.kind("compare", 1, [([0, 2, 3, 6, 8], [0, 90, 150, 270, 350]), ([0, 1, 4, 6, 7], [0, 50, 185, 315, 370]), ([0, 3, 5, 6, 8], [0, 165, 245, 315, 435])])
def _(t, s):
    v = [Q(s[i + 1] - s[i], t[i + 1] - t[i]) for i in range(4)]
    m = max(v)
    assert v.count(m) == 1 and m <= 80
    i = v.index(m)
    big_ = max(range(4), key=lambda j: s[j + 1] - s[j])
    assert big_ != i
    tb = lambda k: table([("Хугацаа, ц", "Time, h")[k], *map(n, t)][:6], [[("Зам, км", "Distance, km")[k], *map(n, s)]])
    return P(f"Машины туулсан замыг хөдөлснөөс хойш таван удаа тэмдэглэв. Дараалсан хоёр тэмдэглэлийн хооронд машины дундаж хурд хамгийн ихдээ хэдэн км/ц байсан бэ?{tb(0)}", f"The distance covered by a car was noted five times after it set off. What was the greatest average speed, in km/h, between two notes that follow each other?{tb(1)}",
             KMH(m), [(KMH(v[big_]), "arith", ("Хамгийн урт замыг авчээ. Гэхдээ тэр замд хамгийн их хугацаа зарцуулсан.", "The longest stretch was taken, but it also took the most time.")), (KMH(Q(s[-1], t[-1])), "average-not-point", ("Энэ нь бүх замын дундаж хурд.", "That is the average speed of the whole trip.")), (KMH(s[big_ + 1] - s[big_]), "arith", ("Замыг хугацаанд хуваагаагүй байна.", "The distance was not divided by the time.")), (KMH(min(v)), "misread", ("Энэ нь хамгийн бага дундаж хурд.", "That is the least average speed."))],
             (f"Дундаж хурдууд: ${',\\ '.join(rat(u) for u in v)}$. Хамгийн их нь $\\frac{{{s[i+1]} - {s[i]}}}{{{t[i+1]} - {t[i]}}} = {rat(m)}$ км/ц.", f"The average speeds are ${',\\ '.join(rat(u) for u in v)}$. The greatest is $\\frac{{{s[i+1]} - {s[i]}}}{{{t[i+1]} - {t[i]}}} = {rat(m)}$ km/h."),
             ("Хугацааны завсрууд тэнцүү биш байгааг анхаараарай.", "Notice that the time steps are not equal."), [f"Eq(Max({', '.join(f'Rational({s[j+1]}-{s[j]}, {t[j+1]}-{t[j]})' for j in range(4))}), {S(m)})"])


@A.kind("multi-step", 2, [(1, 3, 9, 6, 2), (0, 2, 10, -3, 2), (-2, 1, 3, 4, -1)])
def _(a, b, c, p, q):
    r = Q(p * (b - a) + q * (c - b), c - a)
    return P(f"$f$-ийн өөрчлөлтийн дундаж хурд $[{a};\\ {b}]$ завсарт ${p}$, $[{b};\\ {c}]$ завсарт ${q}$. $[{a};\\ {c}]$ завсар дахь дундаж хурдыг олоорой.", f"The average rate of change of $f$ is ${p}$ on the interval $[{a};\\ {b}]$ and ${q}$ on $[{b};\\ {c}]$. Find its average rate of change on $[{a};\\ {c}]$.",
             n(r), [(n(Q(p + q, 2)), "average-not-point", ("Хоёр завсрын урт тэнцүү биш тул хоёр хурдны энгийн дундаж болохгүй.", "The two intervals have different lengths, so the plain mean of the two rates does not work.")), (n(p + q), "arith", ("Хурдуудыг нэмжээ. Нэмэгддэг нь функцийн өөрчлөлт.", "The rates were added. It is the changes in the function that add up.")), (n(r * (c - a)), "arith", (f"Энэ нь $f({c}) - f({a})$ өөрчлөлт. Завсрын уртад хуваах үлдсэн.", f"That is the change $f({c}) - f({a})$. It still has to be divided by the length of the interval."))],
             (f"Өөрчлөлт: ${p} \\cdot {b-a} = {p*(b-a)}$ ба ${par(q)} \\cdot {c-b} = {q*(c-b)}$, нийт ${p*(b-a)+q*(c-b)}$. Завсрын урт ${c-a}$ тул дундаж хурд ${rat(r)}$.", f"The changes are ${p} \\cdot {b-a} = {p*(b-a)}$ and ${par(q)} \\cdot {c-b} = {q*(c-b)}$, together ${p*(b-a)+q*(c-b)}$. The interval has length ${c-a}$, so the average rate is ${rat(r)}$."),
             ("Завсар бүрд функц хэдээр өөрчлөгдсөнийг эхлээд олоорой.", "First find by how much the function changes on each interval."), [f"Eq(Rational(({p})*({b}-({a}))+({q})*({c}-({b})), {c}-({a})), {S(r)})"])


@A.kind("reverse", 2, [(-3, 1, 4), (1, 2, 8), (4, -1, 6)])
def _(k, a, m):
    b = m - k - a
    f = lambda t: t * t + k * t
    assert b != a and Q(f(b) - f(a), b - a) == m
    return P(f"$f(x) = {pl([1, k, 0])}$. $x = {a}$-{W(abs(a), 'abl').rsplit('-', 1)[1]} $x = b$ хүртэлх өөрчлөлтийн дундаж хурд ${m}$ ба $b > {a}$. $b$-г олоорой.", f"$f(x) = {pl([1, k, 0])}$. The average rate of change from $x = {a}$ to $x = b$ is ${m}$, and $b > {a}$. Find $b$.",
             n(b), [(n(Q(m - k, 2)), "average-not-point", (f"Энэ цэг дээр агшин зуурын хурд ${m}$ болно. Бодлого дундаж хурдыг өгсөн.", f"At this point the rate at one moment is ${m}$. The problem gives an average rate.")), (n(m - k), "arith", (f"$b + ({a})$ нийлбэрээс ${a}$-ийн хэсгийг салгаагүй байна.", f"This is the sum of $b$ and ${a}$. The number ${a}$ was not taken away.") if a < 0 else (f"Энэ нь $b + {a}$. Эхний цэгийг хасах үлдсэн.", f"That is $b + {a}$. The first point still has to be taken away.")), (n(m - k + a), "sign"), (n(m + k - a), "sign")],
             (f"$\\frac{{f(b) - f({a})}}{{b {sg(-a)}}} = b {sg(a)} {sg(k)}$. $b {sg(a+k)} = {m}$, $b = {b}$.",) * 2,
             ("Хүртвэрийг үржигдэхүүн болгон задалж, хуваарьтай хураагаарай.", "Factor the numerator and cancel it with the denominator."), [f"Eq(Rational(({b})**2+({k})*({b})-({a})**2-({k})*({a}), {b}-({a})), {m})"])


@A.kind("figure", 3, [([(0, 4), (2, 3), (4, 1), (6, 2)], 4, 2), ([(0, -1), (3, 2), (5, -2), (6, -1)], 5, 3), ([(0, 5), (2, 4), (4, 0), (6, 3)], 4, 6)])
def _(p, t, c):
    m = ip(p, t)
    r = c + t * m
    return P(f"$x > 0$ бүрийн хувьд $m(x)$ нь $f$-ийн $0$-ээс $x$ хүртэлх өөрчлөлтийн дундаж хурд. Зурагт $y = m(x)$ графикийг өгчээ. $f(0) = {c}$ бол {end(f'f({t})', t, 'acc')} олоорой.", f"For every $x > 0$, $m(x)$ is the average rate of change of $f$ from $0$ to $x$. The figure shows the graph of $y = m(x)$. If $f(0) = {c}$, find $f({t})$.",
             n(r), [(n(c + m), "arith", (f"$m({t})$ нь нэгж тутмын өөрчлөлт. Завсрын урт ${t}$.", f"$m({t})$ is the change for one unit of $x$. The interval has length ${t}$.")) if m else (n(0), "height-not-slope", (f"Энэ нь $m({t})$, харин $f({t})$ биш.", f"That is $m({t})$, not $f({t})$.")), (n(t * m), "arith", (f"Энэ нь зөвхөн өөрчлөлт. $f(0)$-ийг нэмээгүй байна.", "That is only the change. $f(0)$ was not added.")), (n(m), "height-not-slope", (f"Энэ нь $m({t})$, харин $f({t})$ биш.", f"That is $m({t})$, not $f({t})$.")), (n(c - t * m), "sign"), (n(c + t), "misread", (f"$x = {t}$-ийг $f(0)$ дээр шууд нэмжээ. $m({t})$-ийг уншаарай.", f"$x = {t}$ was added to $f(0)$. Read $m({t})$ from the graph.")), (n(-c), "sign")],
             (f"Графикаас $m({t}) = {rat(m)}$. $\\frac{{f({t}) - {c}}}{{{t}}} = {rat(m)}$, $f({t}) = {c} + {t} \\cdot {par(m)} = {rat(r)}$.", f"From the graph $m({t}) = {rat(m)}$. $\\frac{{f({t}) - {c}}}{{{t}}} = {rat(m)}$, so $f({t}) = {c} + {t} \\cdot {par(m)} = {rat(r)}$."),
             (f"$m({t})$-ийн томьёог $f({t})$ ба $f(0)$-оор бичээрэй.", f"Write $m({t})$ in terms of $f({t})$ and $f(0)$."), [f"Eq(({S(r)}-({c}))/{t}, {S(m)})"], fig=plane(x=(-1, 7), y=(-3, 6), paths=[fl(p)], points=[(float(a), float(b)) for a, b in p[1:]], open=[p[0]]))


@A.kind("figure", 2, [([(0, 0), (2, 4), (6, 20), (8, 24)], [(0, 0), (2, 10), (6, 16), (8, 24)], 2, 6), ([(0, 0), (1, 2), (4, 14), (8, 24)], [(0, 0), (1, 4), (4, 10), (8, 22)], 1, 4), ([(0, 0), (3, 6), (7, 22), (8, 24)], [(0, 0), (3, 12), (7, 14), (8, 16)], 3, 7)])
def _(p, q, a, b):
    u, v = Q(ip(p, b) - ip(p, a), b - a), Q(ip(q, b) - ip(q, a), b - a)
    r = u - v
    assert r > 0 and all(slope(z, t) <= 5 for z in (p, q) for t in (a / 2, (a + b) / 2, (b + 8) / 2))
    return P(f"Хоёр явган аялагч нэг замаар явав. Улбар шар шугам Туяагийн, цэнхэр шугам Болдын туулсан замыг харуулна. Гарснаас хойш $t = {a}$ цагаас $t = {b}$ цаг хүртэл Туяагийн дундаж хурд Болдынхоос хэдэн км/ц-аар их байсан бэ?",
             f"Two hikers walked along the same trail. The orange line shows the distance covered by Tuya, the blue line that of Bold. From $t = {a}$ hours to $t = {b}$ hours after the start, by how many km/h was Tuya's average speed greater than Bold's?",
             KMH(r), [(KMH(r * (b - a)), "arith", ("Энэ нь туулсан замуудын ялгавар. Хугацаанд хуваах үлдсэн.", "That is the difference of the two distances. It still has to be divided by the time.")), (KMH(u), "arith", ("Энэ нь зөвхөн Туяагийн дундаж хурд.", "That is Tuya's average speed only.")), (KMH(v), "arith", ("Энэ нь зөвхөн Болдын дундаж хурд.", "That is Bold's average speed only.")), (KMH(abs(Q(ip(p, b) - ip(q, b), b))), "average-not-point", (f"Замыг эхнээс нь тооцжээ. Завсар $t = {a}$-аас эхэлнэ.", f"The whole trail from the start was used. The interval begins at $t = {a}$."))],
             (f"Туяа: $\\frac{{{ip(p, b)} - {ip(p, a)}}}{{{b} - {a}}} = {nu(u)}$, Болд: $\\frac{{{ip(q, b)} - {ip(q, a)}}}{{{b} - {a}}} = {nu(v)}$. Ялгавар ${nu(r)}$ км/ц.", f"Tuya: $\\frac{{{ip(p, b)} - {ip(p, a)}}}{{{b} - {a}}} = {nu(u)}$, Bold: $\\frac{{{ip(q, b)} - {ip(q, a)}}}{{{b} - {a}}} = {nu(v)}$. The difference is ${nu(r)}$ km/h."),
             ("Хүн бүрийн хоёр цэгийг өөрийнх нь шугамаас уншаарай.", "Read two points for each hiker from that hiker's own line."), [f"Eq(Rational({ip(p, b)}-{ip(p, a)}, {b-a}) - Rational({ip(q, b)}-{ip(q, a)}, {b-a}), {S(r)})"],
             fig=labelled(("t, цаг", "t, hours"), ("Зам, км", "Distance, km"), x=(0, 8), y=(0, 24), yStep=2, points=[*p[1:3], *q[1:3]], **two([fl(p)], [fl(q)])))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Огтлогчоос шүргэгч рүү", "From the secant to the tangent"),
         ("Хоёр дахь цэг эхнийх рүү ойртоход огтлогчийн налалт $f'(a)$ руу ойртоно.", "As the second point comes to the first one, the slope of the secant approaches $f'(a)$."),
         ("Ялгаврын харьцааны хязгаараар цэг дээрх уламжлалыг олох.", "Find the derivative at a point as the limit of the difference quotient."),
         ("$f'(a) = \\lim_{h \\to 0} \\frac{f(a + h) - f(a)}{h}$. Эхлээд $h$-ийг хураана, дараа нь $h \\to 0$.", "$f'(a) = \\lim_{h \\to 0} \\frac{f(a + h) - f(a)}{h}$. First cancel $h$, then let $h \\to 0$."))


@B.kind("figure", 1, [("x**2", 3, 0), ("5-x**2", 2, 0), ("x**3", 1, 0)])
def _(s, a, _z):
    f = sp.sympify(s, locals={"x": x})
    hs = [Q(1, 10), Q(1, 100), Q(-1, 100), Q(-1, 10)]
    D = [f.subs(x, a + t) - f.subs(x, a) for t in hs]
    r = sp.diff(f, x).subs(x, a)
    t = table(["$h$", *(d_(dec(u)) for u in hs)], [[f"$f({a} + h) - f({a})$", *(d_(dec(u)) for u in D)]])
    return P(f"$f'({a})$ бүхэл тоо гэдэг нь мэдэгдэж байна. Хүснэгтээс {dr(a, 'acc')} олоорой.{t}", f"It is known that $f'({a})$ is a whole number (it may be negative). Use the table to find $f'({a})$.{t}",
             n(r), [(n(0), "zero-form", (f"$0$ руу ойртож байгаа нь зөвхөн хүртвэр. Түүнийг $h$-д хуваах ёстой.", "It is only the numerator that approaches $0$. It has to be divided by $h$.")), (n(-r), "sign", ("Тэмдэг буруу. Эерэг $h$-ийн баганыг хараарай.", "The sign is wrong. Look at a column with a positive $h$.")), (f"${dec(D[0]/hs[0])}$", "average-not-point", ("Энэ нь $h = 0.1$ үеийн огтлогчийн налалт. $h$-ийг улам багасгана.", "That is the slope of the secant for $h = 0.1$. Take a smaller $h$."))],
             (f"$\\frac{{{dec(D[1])}}}{{0.01}} = {dec(D[1]/hs[1])}$ ба $\\frac{{{dec(D[2])}}}{{-0.01}} = {dec(D[2]/hs[2])}$. Хоёр талаас ойртох бүхэл тоо нь ${r}$.", f"$\\frac{{{dec(D[1])}}}{{0.01}} = {dec(D[1]/hs[1])}$ and $\\frac{{{dec(D[2])}}}{{-0.01}} = {dec(D[2]/hs[2])}$. The whole number approached from both sides is ${r}$."),
             ("Хүснэгтэд харьцааны зөвхөн хүртвэр байна.", "The table gives only the numerator of the quotient."), [f"Eq(limit((({s}).subs(x, {a}+h)-({s}).subs(x, {a}))/h, h, 0), {r})"])


@B.kind("recall", 2, [(2, 7, 5, -3), (-1, 4, -6, 2), (3, -2, 9, 1)])
def _(a, p, q, r):
    ex = f"{p} {term(q, 'h')} {term(r, 'h^2')}"
    pq = lambda u, v: f"${pt(u, v)}$"
    return P(f"Бүх $h$-ийн хувьд $f({a} + h) = {ex}$. $(f({a}),\\ f'({a}))$ хосыг олоорой.", f"For every $h$, $f({a} + h) = {ex}$. Find the pair $(f({a}),\\ f'({a}))$.",
             pq(p, q), [(pq(p, r), "arith", ("$h^2$-ийн коэффициентийг авчээ. $h$-д хуваасны дараа тэр гишүүнд $h$ үлдэж, хязгаарт алга болно.", "The coefficient of $h^2$ was taken. After dividing by $h$ that term still has an $h$ and vanishes in the limit.")), (pq(p, q + r), "average-not-point", ("Энд $h = 1$ гэж авсан байна. $h \\to 0$ байх ёстой.", "This takes $h = 1$. It should be $h \\to 0$.")), (pq(p + q + r, q), "arith", (f"$f({a})$ нь $h = 0$ үеийн утга.", f"$f({a})$ is the value at $h = 0$."))],
             (f"$h = 0$ үед $f({a}) = {p}$. $\\frac{{f({a} + h) - f({a})}}{{h}} = {pl([r, q], 'h')} \\to {q}$.", f"At $h = 0$, $f({a}) = {p}$. $\\frac{{f({a} + h) - f({a})}}{{h}} = {pl([r, q], 'h')} \\to {q}$."),
             (f"$h = 0$ гэж аваад {end(f'f({a})', a, 'acc')} олоорой. Дараа нь ялгаврын харьцааг бичээрэй.", f"Put $h = 0$ to get $f({a})$. Then write the difference quotient."), [f"Eq(limit((({p}+({q})*h+({r})*h**2)-({p}))/h, h, 0), {q})"])


@B.kind("figure", 2, [("h**2/2+h-3", 2), ("4-2*h-h**2", 1), ("h**2/2-2*h+2", 4)])
def _(s, a):
    e = sp.sympify(s, locals={"h": h})
    f = lambda t: float(e.subs(h, t))
    L, va = e.subs(h, 0), e.subs(h, a)
    return P(f"$P$ нь $y = f(x)$ муруй дээрх $x = {a}$ цэг, $Q$ нь $x = {a} + h$ цэг, $h \\ne 0$. $PQ$ огтлогчийн налалтыг $m(h)$ гэе. Зурагт $m(h)$-ийн графикийг өгчээ, хэвтээ тэнхлэг нь $h$. {dr(a, 'acc')} олоорой.", f"On the curve $y = f(x)$, $P$ is the point with $x = {a}$ and $Q$ the point with $x = {a} + h$, $h \\ne 0$. Let $m(h)$ be the slope of the secant $PQ$. The figure shows the graph of $m(h)$; the horizontal axis is $h$. Find $f'({a})$.",
             n(L), [(n(va), "average-not-point", (f"$h = {a}$ үеийн утгыг уншжээ. $P$ цэгт $h = 0$ харгалзана.", f"This is the value at $h = {a}$. The point $P$ belongs to $h = 0$.")), (("оршин байхгүй", "it does not exist"), "zero-form", ("$m(0)$ утга байхгүй ч $h \\to 0$ үеийн хязгаар бий.", "$m(0)$ has no value, but the limit as $h \\to 0$ exists.")), (n(-L), "sign", ("Цоорхойн өндрийн тэмдгийг шалгаарай.", "Check the sign of the height of the hole.")), (n(0), "zero-form", ("$h = 0$ нь хэвтээ тэнхлэг дээрх утга. Налалтыг босоо тэнхлэгээс уншина.", "$h = 0$ is on the horizontal axis. The slope is read on the vertical axis."))],
             (f"$h \\to 0$ үед $m(h)$ нь цоорхойн өндөр {W(L, 'dat') if L >= 0 else end(str(L), L, 'dat')} ойртоно. Иймд $f'({a}) = {L}$.", f"As $h \\to 0$, $m(h)$ approaches ${L}$, the height of the hole. So $f'({a}) = {L}$."),
             ("$f'$-ийг тодорхойлдог хязгаарт $h$ ямар тоо руу ойртдог вэ?", "Which number does $h$ approach in the limit that defines $f'$?"), [f"Eq(limit({s}, h, 0), {L})", f"Eq(({s}).subs(h, {a}), {va})"],
             fig=plane(x=G6, y=G6, xLabel="h", yLabel="m", paths=curve(f, G6, G6, 120), open=[(0, float(L))]))


@B.kind("modelling", 2, [(10, 2, 2, "0.1"), (15, 1, 3, "0.5"), (12, Q(3, 2), 4, "0.2")])
def _(a, b, t, dt):
    d = Q(dt)
    v = a + 2 * b * t
    avg = a + b * (2 * t + d)
    r = avg - v
    U = lambda w: (f"${dec(w)}$ м/с", f"${dec(w)}$ m/s")
    f = f"{a}t + {dec(b) if Q(b) != 1 else ''}t^2"
    assert v <= 25
    return P(f"Машин $t$ секундэд $s(t) = {f}$ метр замыг туулна. Хурдны камер $t = {t}$ ба $t = {dec(t+d)}$ агшинд зураг авч, хоёр зургийн хоорондох дундаж хурдыг бодов. Энэ тоо $t = {t}$ агшны жинхэнэ хурдаас хэдэн м/с-ээр их вэ?", f"In $t$ seconds a car covers $s(t) = {f}$ metres. A speed camera takes pictures at $t = {t}$ and $t = {dec(t+d)}$ and works out the average speed between them. By how many m/s is this number greater than the true speed at the moment $t = {t}$?",
             U(r), [(U(2 * b * d), "average-not-point", (f"Энэ хугацаанд хурд өөрөө ингэж ихэссэн. Дундаж хурд хоёр захын хурдны дунд байна.", "That is how much the speed itself grew in that time. The average speed lies halfway between the two end speeds.")), (U(0), "average-not-point", ("Хурд ихсэж байгаа тул дундаж хурд эхний агшныхаас их гарна.", "The speed is growing, so the average speed comes out greater than the speed at the first moment.")), (U(d), "arith", ("Энэ нь хугацааны завсар.", "That is the time between the pictures.")), (U(avg), "arith", ("Энэ нь камерын бодсон дундаж хурд. Жинхэнэ хурдыг хасах үлдсэн.", "That is the average speed found by the camera. The true speed still has to be subtracted."))],
             (f"$\\frac{{s({t} + h) - s({t})}}{{h}} = {dec(v)} + {'' if b == 1 else dec(b)}h$. $h \\to 0$ үед хурд ${dec(v)}$ м/с, $h = {dt}$ үед дундаж нь ${dec(avg)}$ м/с. Ялгавар ${dec(r)}$ м/с.", f"$\\frac{{s({t} + h) - s({t})}}{{h}} = {dec(v)} + {'' if b == 1 else dec(b)}h$. As $h \\to 0$ the speed is ${dec(v)}$ m/s, and for $h = {dt}$ the average is ${dec(avg)}$ m/s. The difference is ${dec(r)}$ m/s."),
             (f"$t = {t}$ дээрх ялгаврын харьцааг $h$-ээр илэрхийлээрэй.", f"Write the difference quotient at $t = {t}$ in terms of $h$."), [f"Eq((({a}*{S(t+d)}+{S(b)}*{S(t+d)}**2)-({a}*{t}+{S(b)}*{t}**2))/{S(d)} - diff({a}*x+{S(b)}*x**2, x).subs(x, {t}), {S(r)})"])


@B.kind("explain", 3, [((1, 3, 4), ("2", "11", "16.3"), 5), ((0, 2, 5), ("8", "3.2", "-1"), -2), ((2, 4, 6), ("1", "2.4", "5.8"), 1)])
def _(X, Y, r):
    y = [Q(t) for t in Y]
    L, R_ = (y[1] - y[0]) / (X[1] - X[0]), (y[2] - y[1]) / (X[2] - X[1])
    assert L < r < R_ and [k for k in range(-20, 20) if L < k < R_] == [r]
    c = X[1]
    full = (y[2] - y[0]) / (X[2] - X[0])
    t = table(["$x$", *map(n, X)], [["$f(x)$", *(f"${v}$" for v in Y)]])
    return P(f"$x$ ихсэх тусам $f$-ийн графикийн налалт ихэсдэг. $f'({c})$ бүхэл тоо бол {dr(c, 'acc')} олоорой.{t}", f"The slope of the graph of $f$ grows all the time as $x$ grows. If $f'({c})$ is an integer, find $f'({c})$.{t}",
             n(r), [(n(r + 1), "arith", (f"Энэ тоо баруун талын огтлогчийн налалт болох ${dec(R_)}$ тооноос их байна.", f"That is more than ${dec(R_)}$, the slope of the secant on the right.")), (n(r - 1), "arith", (f"Энэ тоо зүүн талын огтлогчийн налалт болох ${dec(L)}$ тооноос бага байна.", f"That is less than ${dec(L)}$, the slope of the secant on the left.")), (f"${Y[1]}$", "height-not-slope", (f"Энэ нь $f({c})$ утга, налалт биш.", f"That is the value $f({c})$, not the slope."))],
             (f"Огтлогчийн налалт зүүн талд ${dec(L)}$, баруун талд ${dec(R_)}$. Налалт ихэсдэг тул ${dec(L)} < f'({c}) < {dec(R_)}$. Энд ганц бүхэл тоо байна: ${r}$.", f"The secant on the left has slope ${dec(L)}$, the one on the right ${dec(R_)}$. The slope is growing, so ${dec(L)} < f'({c}) < {dec(R_)}$. There is only one integer there: ${r}$."),
             (f"$x = {c}$-ийн зүүн ба баруун талын огтлогчийн налалтыг олоорой.", f"Find the slopes of the secants to the left and to the right of $x = {c}$."), [f"({S(y[1])}-({S(y[0])}))/{X[1]-X[0]} < {r}", f"({S(y[2])}-({S(y[1])}))/{X[2]-X[1]} > {r}", f"({S(y[2])}-({S(y[1])}))/{X[2]-X[1]} <= {r+1}", f"({S(y[1])}-({S(y[0])}))/{X[1]-X[0]} >= {r-1}"])


@B.kind("reverse", 3, [(6, 2, -1), (12, 3, -2), (-8, 2, 1)])
def _(k, a, m):
    b = Q(-k, a * m)
    f = F(k, "x") if k > 0 else "-" + F(-k, "x")
    assert b.q == 1 and b != a and (Q(k, b) - Q(k, a)) / (b - a) == m
    r = f"-\\frac{{{k}}}{{{a}b}}" if k > 0 else f"\\frac{{{-k}}}{{{a}b}}"
    return P(f"$P$, $Q$ хоёр $y = {f}$ график дээр оршино. $P$ цэгийн $x$ координат ${a}$, $PQ$ огтлогчийн налалт ${m}$. $Q$ цэгийн $x$ координатыг олоорой.", f"The points $P$ and $Q$ are on the graph of $y = {f}$. The $x$-coordinate of $P$ is ${a}$, and the secant $PQ$ has slope ${m}$. Find the $x$-coordinate of $Q$.",
             n(b), [(n(b - a), "arith", (f"Энэ нь $P$-ээс $Q$ хүртэлх $h$ алхам. Үүн дээр {W(a, 'acc')} нэмнэ.", f"That is the step $h$ from $P$ to $Q$. Add ${a}$ to it.")), (n(-b), "sign"), (n(b * a), "arith", (f"$P$ цэгийн $x$ координатад хуваагаагүй байна.", "The division by the $x$-coordinate of $P$ was left out."))],
             (f"$Q$-ийн $x$ координатыг $b$ гэвэл налалт $\\frac{{f(b) - f({a})}}{{b - {a}}} = {r}$. ${r} = {m}$, $b = {b}$.", f"Let the $x$-coordinate of $Q$ be $b$. The slope is $\\frac{{f(b) - f({a})}}{{b - {a}}} = {r}$. ${r} = {m}$, so $b = {b}$."),
             ("Огтлогчийн налалтыг бичээд хүртвэрийг ерөнхий хуваарьт оруулаарай.", "Write the slope of the secant and put its numerator over a common denominator."), [f"Eq((Rational({k},{b})-Rational({k},{a}))/({b}-({a})), {m})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Уламжлалын утга ба нэгж", "What a derivative means and its unit"),
         ("$f'(a)$-ийн нэгж нь $f$-ийн нэгжийг $x$-ийн нэгжид хуваасан нэгж.", "The unit of $f'(a)$ is the unit of $f$ divided by the unit of $x$."),
         ("Уламжлалын тоо, тэмдэг, нэгжийг бодит нөхцөлд унших.", "Read the number, the sign and the unit of a derivative in a real situation."),
         ("$f'(a)$: $x = a$ агшинд $x$-ийн нэгж тутамд $f$ хэдээр өөрчлөгдөж байгааг хэлнэ.", "$f'(a)$ tells how fast $f$ is changing for each unit of $x$ at the moment $x = a$."))
SAY = [("T", "a", ("Уулын бэлээс дээш $h$ км өндөрт агаарын температур $T(h)$ градус. $2$ км өндөрт температур километр тутамд $6.5$ градусаар буурч байна.", "At $h$ km above the foot of a mountain the air temperature is $T(h)$ degrees. At a height of $2$ km the temperature is falling by $6.5$ degrees per kilometre."), "2", "-6.5"),
       ("M", "t", ("Утасны цэнэг $t$ цагийн дараа $M(t)$ хувь болно. $3$ цагийн дараа цэнэг цагт $12$ хувиар буурч байв.", "After $t$ hours a phone battery holds $M(t)$ percent. After $3$ hours it was going down by $12$ percent an hour."), "3", "-12"),
       ("L", "t", ("Модны өндөр $t$ насандаа $L(t)$ метр. $5$ настайдаа мод жилд $0.4$ метр өсөж байв.", "The height of a tree at the age of $t$ years is $L(t)$ metres. At the age of $5$ years it was growing by $0.4$ metres a year."), "5", "0.4")]


@C.kind("stripped-drill", 1, [0, 1, 2])
def _(i):
    f, v, st, a, b = SAY[i]
    neg = b.startswith("-")
    w = b.lstrip("-")
    flip = w if neg else "-" + w
    e = lambda p, q: f"$({p},\\ {q})$"
    return P(f"{st[0]} Үүнийг ${f}'(p) = q$ гэж бичвэл $(p,\\ q)$ хос хэд байх вэ?", f"{st[1]} This can be written as ${f}'(p) = q$. Find the pair $(p,\\ q)$.",
             e(a, b), [(e(a, flip), "sign", ("Буурч байвал уламжлал сөрөг, өсөж байвал эерэг.", "A falling quantity has a negative derivative, a growing one a positive derivative.")), (e(b, a), "arith", ("Хувьсагчийн утга ба хурдыг сольжээ. Хаалтан дотор эхнийх нь, тэнцүүгийн баруун талд хурд байна.", "The value of the variable and the rate are swapped. The first goes in the bracket, the rate on the right side.")), (e("0", b), "misread", (f"Хаалтан дотор хувьсагчийн яг тэр үеийн утга болох ${a}$ байна.", f"The bracket holds the value of the variable at that moment, which is ${a}$."))],
             (f"Хувьсагчийн утга ${a}$, өөрчлөлтийн хурд нь ${b}$: ${f}'({a}) = {b}$.", f"The value of the variable is ${a}$ and the rate of change is ${b}$: ${f}'({a}) = {b}$."),
             ("Аль тоо хувьсагчийн утгыг, аль тоо хурдыг илэрхийлж байна вэ? Хэмжигдэхүүн өсөж байна уу, буурч байна уу?", "Which number is the value of the variable and which is the rate? Is the quantity growing or falling?"), [f"{b} {'<' if neg else '>'} 0", f"Eq(Abs({b}), {w})"])


UN = [(("Усан санд ус дүүргэж байна. $t$ цагийн дараа усны гүн $h(t)$ метр. $h'(2) = 0.3$. Энэ агшинд гүн минутад хэдэн сантиметрээр нэмэгдэж байна вэ?", "A pool is being filled. After $t$ hours the water is $h(t)$ metres deep, and $h'(2) = 0.3$. By how many centimetres a minute is the depth growing at that moment?"), "0.3", 100, 60, ("м/ц", "см/мин", "m/h", "cm/min")),
      (("Саванд $t$ цагийн дараа $V(t)$ м³ ус байна. $V'(4) = 1.2$. Энэ агшинд саванд минутад хэдэн литр ус нэмэгдэж байна вэ?", "After $t$ hours a tank holds $V(t)$ m³ of water, and $V'(4) = 1.2$. How many litres of water a minute are flowing in at that moment?"), "1.2", 1000, 60, ("м³/ц", "л/мин", "m³/h", "L/min")),
      (("Галт тэрэг $t$ минутад $s(t)$ км замыг туулна. $s'(10) = 1.2$. Энэ агшинд галт тэрэгний хурд секундэд хэдэн метр вэ?", "In $t$ minutes a train covers $s(t)$ km, and $s'(10) = 1.2$. What is the speed of the train at that moment in metres per second?"), "1.2", 1000, 60, ("км/мин", "м/с", "km/min", "m/s"))]


@C.kind("modelling", 2, [0, 1, 2])
def _(i):
    st, v, up, dn, u = UN[i]
    q = Q(v)
    r = q * up / dn
    U = lambda w: (f"${dec(w)}$ {u[1]}", f"${dec(w)}$ {u[3]}")
    return P(*st, U(r), [(U(q * up), "arith", ("Зөвхөн хүртвэрийн нэгжийг хувиргажээ. Хугацааны нэгж бас өөрчлөгдөнө.", "Only the unit on top was changed. The unit of time changes too.")), (U(q * up * dn), "arith", (f"{W(60, 'ins')} хуваахын оронд үржүүлжээ.", f"This multiplies by $60$ instead of dividing.")), (U(q), "arith", (f"Энэ нь хуучин нэгжээр ({u[0]}) илэрхийлсэн тоо.", f"That is the number in the old unit, {u[2]}.")), (U(q * 10), "arith")],
             (f"${v}$ {u[0]} $= \\frac{{{v} \\cdot {up}}}{{{dn}}} = {dec(r)}$ {u[1]}.", f"${v}$ {u[2]} $= \\frac{{{v} \\cdot {up}}}{{{dn}}} = {dec(r)}$ {u[3]}."),
             ("Хүртвэр ба хуваарийн нэгжийг тус тусад нь хувиргаарай.", "Convert the unit on top and the unit at the bottom one at a time."), [f"Eq(Rational('{v}')*{up}/{dn}, {S(r)})"])


@C.kind("figure", 2, [([(0, 0), (2, 8), (6, 16), (8, 28), (12, 40)], 12, 2, 40, 4), ([(0, 0), (4, 20), (8, 30), (10, 45), (12, 55)], 12, 2, 60, 5), ([(0, 0), (1, 20), (3, 50), (5, 70), (6, 90)], 6, 1, 90, 10)])
def _(p, xm, xs, ym, ys):
    m = [Q(d - b, c - a) for (a, b), (c, d) in zip(p, p[1:])]
    lo, hi = min(m), max(m)
    assert m.count(lo) == 1
    r = 60 / lo
    i = m.index(lo)
    walk = ("Явган хүн", "A walker") if xm == 6 else ("Дугуйчин", "A cyclist")
    return P(f"{walk[0]} замын хэсэг бүрийг тогтмол хурдаар туулав. Хэвтээ тэнхлэгт туулсан зам $s$-ийг, босоо тэнхлэгт хугацаа $t$-г авчээ. Хамгийн их хурд хэдэн км/ц байсан бэ?", f"{walk[1]} covered each part of the road at a constant speed. The horizontal axis shows the distance $s$ and the vertical axis the time $t$. What was the greatest speed in km/h?",
             KMH(r), [(KMH(60 / hi), "misread", ("Хамгийн эгц хэсгийг авчээ. Энд эгц хэсэг нь нэг километрт их хугацаа зарцуулсныг харуулна.", "The steepest part was taken. Here steep means a lot of time for one kilometre.")), (KMH(lo), "arith", ("Энэ нь нэг километрт зарцуулсан минут. Хурд нь замыг хугацаанд хуваасан тоо.", "That is the number of minutes for one kilometre. Speed is distance divided by time.")), (KMH(Q(60 * p[-1][0], p[-1][1])), "average-not-point", ("Энэ нь бүх замын дундаж хурд.", "That is the average speed of the whole trip."))],
             (f"Налалт хамгийн бага хэсэг нь {end(f's = {p[i][0]}', p[i][0], 'abl')} $s = {p[i+1][0]}$ хүртэл: ${p[i+1][0]-p[i][0]}$ км замыг ${p[i+1][1]-p[i][1]}$ минутад туулсан. Хурд $\\frac{{{p[i+1][0]-p[i][0]}}}{{{p[i+1][1]-p[i][1]}}} \\cdot 60 = {rat(r)}$ км/ц.", f"The part with the least slope is from $s = {p[i][0]}$ to $s = {p[i+1][0]}$: ${p[i+1][0]-p[i][0]}$ km in ${p[i+1][1]-p[i][1]}$ minutes. The speed is $\\frac{{{p[i+1][0]-p[i][0]}}}{{{p[i+1][1]-p[i][1]}}} \\cdot 60 = {rat(r)}$ km/h."),
             ("Тэнхлэгүүд солигдсон байна. Энэ графикийн налалт ямар нэгжтэй вэ?", "The axes are swapped. What is the unit of the slope of this graph?"), [f"Eq(Max({', '.join(f'Rational(60*({c}-{a}), {d}-{b})' for (a, b), (c, d) in zip(p, p[1:]))}), {S(r)})"],
             fig=labelled(("s, км", "s, km"), ("t, мин", "t, min"), x=(0, xm), y=(0, ym), xStep=xs, yStep=ys, paths=[fl(p)], points=p[1:]))


@C.kind("figure", 2, [([(0, 8), (4, 4), (8, 2)], [(0, 2), (4, 6), (8, 10)], 6), ([(0, 2), (4, 10), (8, 8)], [(0, 4), (4, 4), (8, 2)], 2), ([(0, 10), (6, 4), (8, 4)], [(0, 3), (2, 5), (8, 11)], 4)])
def _(p, q, t):
    a, b = ip(p, t), ip(q, t)
    r = a - b
    U = lambda v: (f"${rat(v)}$ л/мин", f"${rat(v)}$ L/min")
    assert r != 0 and a.q == b.q == 1
    return P(f"Саванд ус орж, бас гарч байна. Улбар шар шугам орох урсгалын хурдыг, цэнхэр шугам гарах урсгалын хурдыг л/мин-аар харуулна. Савны усны хэмжээ $V(t)$ литр бол {dr(t, 'acc', 'V')} тэмдэгтэй нь, л/мин-аар бичээрэй.", f"Water runs into a tank and out of it at the same time. The orange line shows the rate of the flow in, the blue line the rate of the flow out, in L/min. The tank holds $V(t)$ litres. Write $V'({t})$ in L/min, with its sign.",
             U(r), [(U(-r), "sign", ("Орсноос гарсныг хасна. Аль шугам дээр байна вэ?", "Take the flow out away from the flow in. Which line is higher?")), (U(a), "misread", ("Энэ нь зөвхөн орох урсгалын хурд.", "That is only the rate of the flow in.")), (U(a + b), "arith", ("Хоёр урсгалыг нэмжээ. Нэг нь усыг багасгадаг.", "The two flows were added. One of them takes water away.")), (U(b), "misread", ("Энэ нь зөвхөн гарах урсгалын хурд.", "That is only the rate of the flow out."))],
             (f"$t = {t}$ үед орох урсгал ${a}$, гарах урсгал ${b}$. $V'({t}) = {a} - {b} = {r}$ л/мин.", f"At $t = {t}$ the flow in is ${a}$ and the flow out is ${b}$. $V'({t}) = {a} - {b} = {r}$ L/min."),
             ("$V'(t)$ нь усны хэмжээ минутад хэдэн литрээр өөрчлөгдөж байгааг хэлнэ.", "$V'(t)$ tells by how many litres a minute the amount of water is changing."), [f"Eq({S(a)}-{S(b)}, {S(r)})"],
             fig=labelled(("t, мин", "t, min"), ("л/мин", "L/min"), x=(0, 8), y=(0, 12), yStep=1, points=[(t, float(a)), (t, float(b))], **two([fl(p)], [fl(q)])))


@C.kind("figure", 3, [("x**2/2", 2, (4, 6), 14, 8), ("3*x-x**2/4", 4, (0, 4), 20, 10), ("x**2/8", 4, (2, 0), 12, 8)])
def _(s, t, o, goal, top):
    e = sp.sympify(s, locals={"x": x})
    y, v = e.subs(x, t), sp.diff(e, x).subs(x, t)
    assert Q(y - o[1], t - o[0]) == v and goal > top and e.subs(x, 0) == 0
    r = t + (goal - y) / v
    U = lambda w: (f"${rat(w)}$ с", f"${rat(w)}$ s")
    f = lambda u: float(e.subs(x, u))
    return P(f"Дроны хөөрснөөс хойш туулсан замыг муруйгаар, $t = {t}$ дээрх шүргэгчийг тасархай шулуунаар зуржээ. $t = {t}$ агшнаас дрон тэр агшны хурдаа өөрчлөхгүй нисвэл хөөрснөөс хойш хэдэн секундын дараа нийт ${goal}$ м замыг туулсан байх вэ?", f"The curve shows the distance flown by a drone since take-off, and the dashed line is the tangent at $t = {t}$. If from $t = {t}$ on the drone keeps the speed it has at that moment, how many seconds after take-off will it have flown ${goal}$ m in all?",
             U(r), [(U((goal - y) / v), "arith", (f"Энэ нь {end(f't = {t}', t, 'abl')} хойш өнгөрөх хугацаа. Өмнөх ${t}$ секундийг нэмнэ.", f"That is the time after $t = {t}$. The first ${t}$ seconds have to be added.")), (U(Q(goal) / v), "arith", (f"Бүх замыг $t = {t}$ агшны хурдаар туулсан гэж үзжээ. Эхэнд хурд өөр байсан.", f"This takes the speed of the moment $t = {t}$ for the whole flight. At the start the speed was different.")), (U(Q(goal * t) / y), "average-not-point", (f"Эхний ${t}$ секундийн дундаж хурдыг хэрэглэжээ. Шүргэгчийн налалт хэрэгтэй.", f"The average speed of the first ${t}$ seconds was used. The slope of the tangent is needed.")), (U(t + Q(goal) / v), "arith")],
             (f"Шүргэгч ${pt(t, y)}$ ба ${pt(*o)}$ цэгийг дайрна: хурд ${rat(v)}$ м/с. Үлдсэн ${goal} - {y} = {goal-y}$ м замд ${rat((goal-y)/v)}$ с орно. ${t} + {rat((goal-y)/v)} = {rat(r)}$ с.", f"The tangent passes through ${pt(t, y)}$ and ${pt(*o)}$: the speed is ${rat(v)}$ m/s. The remaining ${goal} - {y} = {goal-y}$ m take ${rat((goal-y)/v)}$ s. ${t} + {rat((goal-y)/v)} = {rat(r)}$ s."),
             ("Хурд тогтмол бол графикийн үргэлжлэл нь шүргэгч шулуун болно. Шүргэгчийн налалт хэд вэ?", "With a constant speed the graph goes on along the tangent. What is the slope of the tangent?"),
             [f"Eq({y} + diff({s}, x).subs(x, {t})*({S(r)}-{t}), {goal})"],
             fig=labelled(("t, с", "t, s"), ("Зам, м", "Distance, m"), x=(0, top), y=(0, top), paths=curve(f, (0, 6 if top == 10 else top), (0, top), 120), lines=[(*touching(f, float(v), t), None, True)], points=[(t, float(y)), o]))


REL = [(("Сүргийн толгой $t$ жилийн дараа $P(t)$ болно. $P(3) = 4000$, $P'(3) = 320$. Энэ агшинд сүрэг жилд өөрийн тооныхоо хэдэн хувиар өсөж байна вэ?", "After $t$ years a herd has $P(t)$ animals. $P(3) = 4000$ and $P'(3) = 320$. By what percent of its own size a year is the herd growing at that moment?"), 3, 4000, 320),
       (("Хадгаламжид $t$ жилийн дараа $P(t)$ мянган төгрөг байна. $P(2) = 2500$, $P'(2) = 225$. Энэ агшинд мөнгө жилд өөрийн дүнгийнхээ хэдэн хувиар өсөж байна вэ?", "After $t$ years a savings account holds $P(t)$ thousand tugriks. $P(2) = 2500$ and $P'(2) = 225$. By what percent of its own size a year is the money growing at that moment?"), 2, 2500, 225),
       (("Нуурт $t$ жилийн дараа $P(t)$ мянган м³ ус байна. $P(5) = 6000$, $P'(5) = -240$. Энэ агшинд ус жилд өөрийн хэмжээнийхээ хэдэн хувиар багасаж байна вэ?", "After $t$ years a lake holds $P(t)$ thousand m³ of water. $P(5) = 6000$ and $P'(5) = -240$. By what percent of its own size a year is the water shrinking at that moment?"), 5, 6000, -240)]


@C.kind("modelling", 2, [0, 1, 2])
def _(i):
    st, t, v, d = REL[i]
    a = abs(d)
    r = Q(100 * a, v)
    U = lambda w: f"${rat(w)}\\%$"
    return P(*st, U(r), [(U(r / 100), "arith", (f"{W(100, 'ins')} үржүүлж хувь болгоогүй байна.", "The ratio was not turned into a percent.")), (U(r * t), "arith", (f"Уламжлал аль хэдийн нэг жилд ногдох хэмжээ. ${t}$ жилээр үржүүлэхгүй.", f"The derivative is already the change per year. It is not multiplied by ${t}$ years.")), (U(Q(a, 100)), "arith", (f"$P({t})$ хэмжээг хэрэглээгүй байна.", f"The size $P({t})$ was not used."))],
             (f"$\\frac{{{a}}}{{{v}}} = {dec(Q(a, v))}$, өөрөөр хэлбэл жилд ${rat(r)}\\%$.", f"$\\frac{{{a}}}{{{v}}} = {dec(Q(a, v))}$, that is ${rat(r)}\\%$ a year."),
             (f"Нэг жилд ногдох өөрчлөлтийг тэр агшны хэмжээтэй харьцуулаарай.", "Compare the change per year with the size at that moment."), [f"Eq(Rational({a}, {v})*100, {S(r)})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Функц ба түүний уламжлалын график", "The graphs of a function and its derivative"),
         ("$f'$ графикийн өндөр нь $f$ графикийн налалт.", "The height of the graph of $f'$ is the slope of the graph of $f$."),
         ("$f$ ба $f'$-ийн мэдээллийг бие биеэс нь гаргаж, уламжлал байхгүй цэгийг таних.", "Pass between $f$ and $f'$, and recognise a point with no derivative."),
         ("Аль график өгснийг эхлээд тогтооно. $f'(a)$ байхын тулд зүүн, баруун талын налалт тэнцүү, төгсгөлөг байна.", "First make sure which graph is given. For $f'(a)$ to exist, the slopes from the left and from the right must be equal and finite."))


def steps(p):
    return dict(paths=[[(float(a), float(v)), (float(b), float(v))] for a, b, v in p], open=[(float(t), float(v)) for a, b, v in p for t in (a, b)])


@D.kind("figure", 2, [([(0, 2, 2), (2, 5, -1), (5, 7, 3)], 0, 1, 5), ([(-4, -1, -2), (-1, 3, 1), (3, 6, -3)], -4, 5, 3), ([(-3, 0, 3), (0, 4, -2), (4, 6, 1)], 4, 1, -3)])
def _(p, a, c, b):
    lo, hi = min(a, b), max(a, b)
    parts = [(max(u, lo), min(w, hi), v) for u, w, v in p if max(u, lo) < min(w, hi)]
    tot = sum((w - u) * v for u, w, v in parts)
    s = 1 if b > a else -1
    r = c + s * tot
    sm = sum(v for _u, _w, v in parts)
    ex = " + ".join(f"{par(v)} \\cdot {w-u}" if v < 0 else f"{v} \\cdot {w-u}" for u, w, v in parts)
    return P(f"$f$ бүх цэгт тасралтгүй. Зурагт $f$-ийн биш, $f'$-ийн графикийг өгчээ. $f({a}) = {c}$ бол {end(f'f({b})', b, 'acc')} олоорой.", f"The function $f$ is continuous everywhere. The figure shows the graph of $f'$, not of $f$. If $f({a}) = {c}$, find $f({b})$.",
             n(r), [(n(c + s * sm), "arith", ("Налалтуудыг нэмжээ. Налалт бүрийг завсрынхаа уртаар үржүүлнэ.", "The slopes were added. Each slope has to be multiplied by the length of its interval.")), (n(c - s * tot), "sign", ("Өөрчлөлтийн тэмдгийг эсрэгээр авчээ.", "The change was taken with the wrong sign.")), (n(s * tot), "arith", (f"Энэ нь зөвхөн өөрчлөлт. {end(f'f({a})', a, 'acc')} нэмээгүй байна.", f"That is only the change. $f({a})$ was not added.")), (n(parts[-1][2]), "height-not-slope", ("Энэ нь $f'$-ийн утга.", "That is a value of $f'$.")), (n(c + s * tot + 1), "arith")],
             (f"$f'$ тогтмол байх завсарт $f$ шулуун. {end(f'x = {lo}', lo, 'abl')} $x = {hi}$ хүртэл өөрчлөлт: ${ex} = {tot}$. $f({b}) = {c} {sg(s*tot)} = {r}$.", f"Where $f'$ is constant, $f$ is a straight line. From $x = {lo}$ to $x = {hi}$ it changes by ${ex} = {tot}$. $f({b}) = {c} {sg(s*tot)} = {r}$."),
             ("Завсар бүрд $f$ ямар налалттай шулуун байх вэ?", "What is the slope of the straight line $f$ on each interval?"), [f"Eq({c}+({s})*({'+'.join(f'({v})*({w}-({u}))' for u, w, v in parts)}), {r})"], fig=plane(x=(-6, 8) if hi > 4 else G6, y=(-4, 5), **steps(p)))


PAR = [("2*sin(pi*x/3)", 1, -5, "SIN"), ("(x**3-12*x)/8", 1, -4, "CUB"), ("x**4/16-x**2+2", 1, -5, "W")]


@D.kind("figure", 2, [0, 1, 2])
def _(i):
    s, m, b, _k = PAR[i]
    e = sp.sympify(s, locals={"x": x})
    fp = sp.lambdify(x, sp.diff(e, x), "math")
    f = sp.lambdify(x, e, "math")

    def count(v):
        N = 24000
        g = [fp(-6 + 12 * (j + .5) / N) - v if -6 <= f(-6 + 12 * (j + .5) / N) <= 6 else None for j in range(N)]
        return sum(1 for u, w in zip(g, g[1:]) if u is not None and w is not None and u * w < 0)
    c = count(m)
    assert c == (4, 2, 3)[i]
    return P("Зурагт $y = f(x)$ муруй ба тасархай шулууныг өгчээ. Зурагт байгаа муруйн хэдэн цэг дээрх шүргэгч тасархай шулуунтай параллель вэ?", "The figure shows the curve $y = f(x)$ and a dashed line. At how many points of the curve in the figure is the tangent parallel to the dashed line?",
             n(c), [(n(c + count(-m)), "sign", ("Налалт нь $-1$ байх цэгүүдийг бас тоолжээ. Тэнд муруй буурч байна.", "The points with slope $-1$ were counted too. There the curve is falling.")), (n(c - 1), "off-by-one", ("Нэг цэгийг орхижээ. Муруйн өсөж байгаа хэсэг бүрийг шалгаарай.", "One point was missed. Check every rising part of the curve.")), (n(c + 1), "off-by-one", ("Нэгээр илүү тоолжээ. Налалт нь яг $1$ болох цэгүүдийг тоолно.", "That is one too many. Count the points where the slope is exactly $1$."))],
             (f"Шулууны налалт $1$ тул $f'(x) = 1$ байх цэгүүдийг тоолно. Муруйн өсөж байгаа хэсгүүд дээр хайвал ийм ${c}$ цэг олдоно.", f"The slope of the line is $1$, so we count the points with $f'(x) = 1$. Looking along the rising parts of the curve gives ${c}$ such points."),
             ("Муруйн дагуу явахад налалт хэдийд $1$-ийг давж ихсэж, хэдийд буцаж багасах вэ?", "Going along the curve, when does the slope rise above $1$ and when does it drop back?"),
             ["Eq(Abs(cos(pi*x/3)*2*pi/3-1).subs(x, 3*acos(3/(2*pi))/pi), 0)", "3/(2*pi) < 1", f"Eq({c}, 4)"] if i == 0 else [f"Eq(Poly(diff({s}, x)-1, x).count_roots(-6, 6), {c})"],
             fig=plane(x=G6, y=G6, paths=curve(lambda t: f(t), G6, G6, 240), lines=[(m, b, None, True)]))


@D.kind("figure", 2, [([4, -1, 3, 6, 2], 2, 5, 4), ([2, 5, -3, 1, 7], -1, -3, 3), ([-2, 6, 1, 5, 3], 3, 2, 5)])
def _(v, k, c, a):
    r = v[a - k - 1]
    ar = f"x {sg(-k)}"
    t = table(["$x$", *(n(j) for j in range(1, 6))], [["$f'(x)$", *map(n, v)]])
    w = [(n(v[a - 1]), "misread", (f"Энэ нь $f'({a})$. График хөдөлсөн тул өөр цэгийн налалт хэрэгтэй.", f"That is $f'({a})$. The graph has moved, so the slope at another point is needed.")), (n(r + c), "arith", ("Графикийг босоогоор шилжүүлэхэд налалт өөрчлөгдөхгүй.", "Moving a graph up or down does not change its slope.")), (n(v[a - 1] + c), "arith", ("Хэвтээ шилжилтийг тооцоогүй, босоо шилжилтийг налалт дээр нэмжээ.", "The sideways shift was ignored and the vertical shift was added to the slope."))]
    if 1 <= a + k <= 5:
        w.insert(1, (n(v[a + k - 1]), "sign", (f"Хэвтээ шилжилтийн чиглэлийг эсрэгээр авч, {dr(a + k, 'acc')} уншжээ.", f"The sideways shift was taken the wrong way: $f'({a+k})$ was read.")))
    return P(f"$g(x) = f({ar}) {sg(c)}$. Хүснэгтээс {dr(a, 'acc', 'g')} олоорой.{t}", f"$g(x) = f({ar}) {sg(c)}$. Use the table to find $g'({a})$.{t}",
             n(r), w, (f"$g$-ийн график нь $f$-ийн графикийг шилжүүлсэн график. $x = {a}$ цэг $f$-ийн $x = {a-k}$ цэгээс ирсэн, налалт нь хадгалагдана: $g'({a}) = f'({a-k}) = {r}$.", f"The graph of $g$ is a shift of the graph of $f$. Its point at $x = {a}$ came from the point of $f$ at $x = {a-k}$, and the slope is kept: $g'({a}) = f'({a-k}) = {r}$."),
             ("Графикийг шилжүүлэхэд шүргэгч нь хамт шилжинэ. Энэ цэг хаанаас ирсэн бэ?", "When a graph is shifted, its tangent moves with it. Where did this point come from?"), [f"Eq({v}[{a}-({k})-1], {r})"])


ONE = [([("2", "-2"), ("\\infty", "\\infty"), ("-3", "-3"), ("0", "4"), ("1", "-1")], 3, 1, 2, 4), ([("0", "0"), ("5", "-5"), ("1", "2"), ("-\\infty", "-\\infty"), ("0", "3")], 1, 2, 4, 5), ([("-\\infty", "\\infty"), ("0", "1"), ("4", "-4"), ("\\infty", "\\infty"), ("-1", "-1")], 5, 3, 4, 2)]


@D.kind("explain", 2, [0, 1, 2])
def _(i):
    v, a, opp, inf, half = ONE[i]
    t = table(["$x$", *(n(j) for j in range(1, 6))], [["$L$", *(f"${p}$" for p, _q in v)], ["$R$", *(f"${q}$" for _p, q in v)]])
    q_ = "\\frac{f(x + h) - f(x)}{h}"
    oo = lambda s: s.replace("\\infty", "oo")
    assert [j for j, (p, q) in enumerate(v, 1) if p == q and "infty" not in p] == [a]
    return P(f"$f$ тасралтгүй функц. Хүснэгтэд ${q_}$ харьцааны хязгаарыг өгчээ: $h$ зүүн талаас $0$ руу ойртоход $L$, баруун талаас ойртоход $R$. Хүснэгт дэх зөвхөн нэг $x$ дээр уламжлал оршин байна. Тэр $x$-ийг олоорой.{t}", f"The function $f$ is continuous. The table gives the limits of the quotient ${q_}$: $L$ when $h$ approaches $0$ from the left and $R$ when it approaches from the right. The derivative exists at only one $x$ in the table. Find that $x$.{t}",
             n(a), [(n(inf), "example", (f"$x = {inf}$ дээр харьцаа хязгааргүй өснө эсвэл буурна. Тэнд шүргэгч босоо, уламжлал байхгүй.", f"At $x = {inf}$ the quotient grows or falls without bound. The tangent there is vertical and there is no derivative.")), (n(opp), "sign", (f"$x = {opp}$ дээр хоёр хязгаар тэмдгээрээ ялгаатай тул тэнцүү биш. Тэнд хугарлын цэг байна.", f"At $x = {opp}$ the two limits differ in sign, so they are not equal. There is a corner there.")), (n(half), "example", (f"$x = {half}$ дээр зүүн, баруун талын хязгаар өөр байна.", f"At $x = {half}$ the limits from the left and from the right are different."))],
             (f"$x = {a}$ дээр $L = R = {v[a-1][0]}$, энэ нь тоо. Бусад баганад $L$ ба $R$ тэнцүү биш эсвэл хязгааргүй байна.", f"At $x = {a}$, $L = R = {v[a-1][0]}$, which is a number. In the other columns $L$ and $R$ are different or infinite."),
             ("Хоёр талын хязгаар тэнцүү, бас тоо байх ёстой.", "The two one-sided limits must be equal, and they must be numbers."), [f"Eq({v[a-1][0]}, {v[a-1][1]})", *(f"Ne({oo(p)}, {oo(q)})" for j, (p, q) in enumerate(v, 1) if j not in (a, inf)), f"Eq(Abs({oo(v[inf-1][0])}), oo)"])


MOD = [([(1, -1), (1, 2), (1, 5)], 3), ([(1, 0), (1, 1), (1, 4), (1, 6)], 5), ([(3, 2), (1, -1), (2, -4)], 0)]


@D.kind("recall", 3, [0, 1, 2])
def _(i):
    v, a = MOD[i]
    sgn = [k if a > c else -k for k, c in v]
    r = sum(sgn)
    one = lambda k, c: co(k, f"|{'x' if c == 0 else 'x ' + sg(-c)}|")
    f = " + ".join(one(*q) for q in v)
    s = "+".join(f"{k}*Abs(x-({c}))" for k, c in v)
    val = sum(k * abs(a - c) for k, c in v)
    ex = " ".join((str(t) if j == 0 else sg(t)) for j, t in enumerate(sgn))
    tot = sum(k for k, _c in v)
    return P(f"$f(x) = {f}$. {dr(a, 'acc')} олоорой.", f"$f(x) = {f}$. Find $f'({a})$.",
             n(r), [(n(tot), "sign", (f"Абсолют утга бүрийн налалтыг эерэг гэж авчээ. $x = {a}$ үед зарим абсолют утгын доторх илэрхийлэл сөрөг.", f"Every absolute value was given a positive slope. At $x = {a}$ some of the expressions inside are negative.")), (n(val), "height-not-slope", (f"Энэ нь $f({a})$ утга.", f"That is the value $f({a})$.")), (n(-tot), "sign", ("Абсолют утга бүрийн налалтыг сөрөг гэж авчээ.", "Every absolute value was given a negative slope.")), (n(-r), "sign"), (("оршин байхгүй", "it does not exist"), "example", (f"$x = {a}$ дээр нэг ч абсолют утга тэг болохгүй тул хугарал байхгүй.", f"None of the absolute values is zero at $x = {a}$, so there is no corner."))],
             (f"{end(f'x = {a}', a, 'gen')} ойролцоо абсолют утга бүрийн график шулуун. Налалтуудын нийлбэр: ${ex} = {r}$.", f"Near $x = {a}$ each absolute value is a straight line. The sum of the slopes is ${ex} = {r}$."),
             ("$x$ нь абсолют утга тэг болох цэгээс баруун талд байвал түүний налалт эерэг, зүүн талд байвал сөрөг.", "To the right of its zero an absolute value has a positive slope, to the left a negative one."), [f"Eq((({s}).subs(x, {a}+Rational(1,10))-({s}).subs(x, {a}-Rational(1,10)))*5, {r})", f"Eq((({s}).subs(x, {a}+Rational(1,10))-({s}).subs(x, {a}))*10, {r})"])


HT = [([(-4, -2), (0, 6), (5, 1)], "x^2", Q(1), 2, "x**2", -4, "f(x) - x^2"), ([(-5, 1), (0, 6), (4, 2)], "x^2", Q(-1), -2, "-x**2", 2, "f(x) + x^2"), ([(-7, -2), (-1, -8), (5, -2)], "x^2", Q(1), -3, "x**2", 5, "f(x) - x^2")]


@D.kind("figure", 3, [0, 1, 2])
def _(i):
    p, _s, k, r, _e, lo, g = HT[i]
    y = ip(p, r)
    d = lambda t: ip(p, t) - 2 * k * t
    assert d(r) == 0
    pts_ = [Q(j, 8) for j in range(8 * p[0][0], 8 * p[-1][0] + 1)]
    assert [t for t in pts_ if d(t) == 0] == [r] and (d(pts_[0]) > 0) != (d(pts_[-1]) > 0)
    rng = G8 if i == 2 else G6
    top = p[1][0]
    line = "2x" if k > 0 else "-2x"
    return P(f"Зурагт $f$-ийн биш, $f'$-ийн графикийг өгчээ. $g(x) = {g}$. Зурагт харагдах $x$-ийн утгуудаас $g$-ийн графикийн шүргэгч хэвтээ байх $x$-ийг олоорой.", f"The figure shows the graph of $f'$, not of $f$. Let $g(x) = {g}$. Among the values of $x$ in the figure, find the $x$ at which the graph of $g$ has a horizontal tangent.",
             f"$x = {r}$", [(f"$x = {top}$", "misread", (f"Энэ нь $f'$-ийн графикийн хугарлын цэг. $g'(x) = 0$ нөхцөл хэрэгтэй.", "That is the corner of the graph of $f'$. The condition is $g'(x) = 0$.")), (f"$x = {y}$", "height-not-slope", (f"Энэ нь олох цэг дээрх $f'$-ийн утга, $x$ биш.", "That is the value of $f'$ at the point, not the $x$.")), (f"$x = {-r}$", "sign", (f"$x^2$ гишүүний уламжлалын тэмдгийг алджээ.", "The sign of the derivative of the $x^2$ term was lost.")), (f"$x = {p[-1][0]}$", "misread", ("Энэ нь графикийн төгсгөл.", "That is where the drawn graph ends."))],
             (f"$g'(x) = f'(x) {'-' if k > 0 else '+'} 2x = 0$ буюу $f'(x) = {line}$. $y = {line}$ шулуун өгсөн графикийг ${pt(r, y)}$ цэгт огтолно. $x = {r}$.", f"$g'(x) = f'(x) {'-' if k > 0 else '+'} 2x = 0$, that is $f'(x) = {line}$. The line $y = {line}$ meets the given graph at ${pt(r, y)}$. So $x = {r}$."),
             (f"$g'(x)$-ийг $f'(x)$-ээр илэрхийлээд, зурагт нэг шулуун нэмж зураарай.", "Write $g'(x)$ in terms of $f'(x)$, then add one line to the figure."), [f"Eq({S(ip(p, r))}, diff({_e}, x).subs(x, {r}))"], fig=plane(x=rng, y=rng, paths=[fl(p)], points=[(float(a), float(b)) for a, b in p]))


STP = [([(-5, 2), (-3, 4), (0, 1), (2, -5), (5, -1)], "D", ["B", "E", "C"]), ([(-5, -1), (-2, -6), (0, 0), (3, 5), (5, 2)], "B", ["D", "C", "A"]), ([(-4, -3), (-2, 0), (1, 3), (3, -4), (5, 2)], "D", ["C", "B", "A"])]


@D.kind("figure", 2, [0, 1, 2])
def _(i):
    p, a, w = STP[i]
    nm = dict(zip("ABCDE", p))
    assert max("ABCDE", key=lambda k: abs(nm[k][1])) == a and nm[a][1] < 0 and max("ABCDE", key=lambda k: nm[k][1]) == w[0]
    L = lambda k: f"${k}$"

    def why(k):
        u, v = nm[k]
        if k == w[0]:
            return (f"Энд $f'$ хамгийн их утгатай. Харин ${a}$ цэгийн $x$ дээр налалтын абсолют утга илүү их.", f"Here $f'$ has its greatest value. But at the $x$ of ${a}$ the slope is larger in size.")
        if v == 0:
            return ("Энд $f'(x) = 0$ тул $f$-ийн график хэвтээ.", "Here $f'(x) = 0$, so the graph of $f$ is flat.")
        return (f"Энд налалт ${v}$, абсолют утга нь ${a}$ цэгийнхээс бага.", f"Here the slope is ${v}$, smaller in size than at ${a}$.")
    return P(f"Зурагт $f'$-ийн графикийг өгчээ. $A$, $B$, $C$, $D$, $E$ цэгүүдийн $x$ утгуудаас алинд нь $f$-ийн график хамгийн эгц (өсөж эсвэл буурч) байх вэ? Цэгийн үсгийг бичээрэй.", f"The figure shows the graph of $f'$. Of the $x$-values of the points $A$, $B$, $C$, $D$, $E$, at which one is the graph of $f$ steepest (rising or falling)? Write the letter of the point.",
             L(a), [(L(k), "height-not-slope", why(k)) for k in w],
             (f"$f$ хэр эгц болохыг $f'$-ийн абсолют утга заана. Хамгийн их абсолют утга нь ${a}$ цэгт: $|{nm[a][1]}| = {-nm[a][1]}$. Тэнд $f$ буурч байна.", f"How steep $f$ is, is given by the size of $f'$. It is largest at ${a}$: $|{nm[a][1]}| = {-nm[a][1]}$. There $f$ is falling."),
             ("Буурч байгаа график ч эгц байж болно. $f'$-ийн тэмдэг биш, хэмжээ нь чухал.", "A falling graph can be steep too. It is the size of $f'$ that matters, not its sign."), [f"Eq(Max({', '.join(f'Abs({v})' for _u, v in p)}), Abs({nm[a][1]}))"], fig=plane(x=G6, y=(-7, 6), paths=[fl(p)], points=[(u, v, k) for k, (u, v) in nm.items()]))


# ---------------------------------------------------------------- E
E = Part("E", 1, ("Зэрэгт функцийн дүрэм", "The power rule"),
         ("$\\frac{1}{x^n}$ ба язгуурыг эхлээд зэрэг болгож бичнэ, дараа нь дүрмийг хэрэглэнэ.", "Write $\\frac{1}{x^n}$ and roots as powers first, then use the rule."),
         ("Зэрэг, тогтмол үржигдэхүүн, нийлбэрийн уламжлалыг олж, буцааж хэрэглэх.", "Differentiate powers, constant multiples and sums, and use the rules backwards."),
         ("$(x^n)' = nx^{n-1}$, $(cf)' = cf'$, $(f + g)' = f' + g'$.", "$(x^n)' = nx^{n-1}$, $(cf)' = cf'$, $(f + g)' = f' + g'$."))
ROWS = [([("\\frac{5}{x^2}", "-\\frac{10}{x^3}", "5/x**2", "-10/x**3"), ("6\\sqrt{x}", "\\frac{3}{\\sqrt{x}}", "6*sqrt(x)", "3/sqrt(x)"), ("\\frac{1}{2x}", "-\\frac{2}{x^2}", "1/(2*x)", "-2/x**2"), ("\\frac{x^3}{3}", "x^2", "x**3/3", "x**2")], "-\\frac{1}{2x^2}", "-1/(2*x**2)", "\\frac{1}{2x} = \\frac{1}{2}x^{-1}"),
        ([("x\\sqrt{x}", "\\frac{3}{2}\\sqrt{x}", "x**Rational(3,2)", "3*sqrt(x)/2"), ("(3x)^2", "6x", "9*x**2", "6*x"), ("\\frac{2}{\\sqrt{x}}", "-\\frac{1}{x\\sqrt{x}}", "2/sqrt(x)", "-1/x**Rational(3,2)"), ("-\\frac{1}{x^2}", "\\frac{2}{x^3}", "-1/x**2", "2/x**3")], "18x", "18*x", "(3x)^2 = 9x^2"),
        ([("(x^2)^3", "6x^5", "x**6", "6*x**5"), ("\\frac{x^2}{4}", "\\frac{x}{2}", "x**2/4", "x/2"), ("4x - 9", "4", "4*x-9", "4"), ("\\frac{1}{x^4}", "\\frac{1}{4x^3}", "1/x**4", "1/(4*x**3)")], "-\\frac{4}{x^5}", "-4/x**5", "\\frac{1}{x^4} = x^{-4}")]


@E.kind("find-the-mistake", 1, [0, 1, 2])
def _(i):
    rows, good, gs, how = ROWS[i]
    X = sp.Symbol("x", positive=True)
    ok = [sp.simplify(sp.diff(sp.sympify(a, locals={"x": X}), X) - sp.sympify(b, locals={"x": X})) == 0 for _f, _g, a, b in rows]
    assert ok.count(False) == 1
    b = ok.index(False) + 1
    t = table(["$n$", "$f(x)$", "$f'(x)$"], [[f"${j}$", f"${f}$", f"${g}$"] for j, (f, g, _a, _b) in enumerate(rows, 1)])
    return P(f"Дөрвөн уламжлалын нэг нь буруу. Буруу мөрийн дугаар $n$-ийг бичээрэй. $x > 0$.{t}", f"One of the four derivatives is wrong. Write its number $n$. Here $x > 0$.{t}",
             n(b), [(n(j), "example", (f"Энэ мөр зөв: $\\left({rows[j-1][0]}\\right)' = {rows[j-1][1]}$. Дүрмээр дахин шалгаарай.", f"This one is right: $\\left({rows[j-1][0]}\\right)' = {rows[j-1][1]}$. Check it again with the rule.")) for j in range(1, 5) if j != b],
             (f"${how}$ тул $n = {b}$ мөрийн зөв уламжлал нь ${good}$.", f"${how}$, so the right derivative for $n = {b}$ is ${good}$."),
             ("Функц бүрийг эхлээд $kx^p$ хэлбэрт оруулаарай.", "First bring each function to the form $kx^p$."), [f"Eq(simplify(diff({a}, x) - ({b_})), 0)" for k, (_f, _g, a, b_) in enumerate(rows, 1) if k != b] + [f"Eq(simplify(diff({rows[b-1][2]}, x) - ({gs})), 0)", f"Ne(diff({rows[b-1][2]}, x).subs(x, 2), ({rows[b-1][3]}).subs(x, 2))"])


@E.kind("reverse", 2, [("cx^3", 3, 2, 7, 6), ("cx^4", 4, 3, 5, 6), ("c\\sqrt{x}", Q(1, 2), 4, 6, 36)])
def _(f, e, a, v, b):
    k = Q(b, a)
    K = lambda p: sp.nsimplify(k ** Q(p))
    r = v * K(Q(e) - 1)
    der = {3: "3cx^2", 4: "4cx^3"}.get(e, "\\frac{c}{2\\sqrt{x}}")
    return P(f"$f(x) = {f}$, $c$ нь мэдэгдэхгүй тогтмол. $f'({a}) = {v}$ бол {dr(b, 'acc')} олоорой.", f"$f(x) = {f}$, where $c$ is an unknown constant. If $f'({a}) = {v}$, find $f'({b})$.",
             n(r), [(n(v * k), "arith", (f"$x$ нь ${rat(k)}$ дахин ихсэхэд уламжлал мөн ${rat(k)}$ дахин ихэснэ гэж үзжээ. Уламжлал $x$-тэй шууд пропорциональ биш.", f"This says that when $x$ becomes ${rat(k)}$ times as large, so does the derivative. The derivative is not proportional to $x$ here.")), (n(v * K(e)), "arith", ("Функцийн өөрийнх нь зэргийг хэрэглэжээ. Уламжлалын зэрэг нэгээр бага.", "The power of the function itself was used. The power in the derivative is one less.")), (n(v), "arith", ("Уламжлал тогтмол биш, $x$-ээс хамаарна.", "The derivative is not constant. It depends on $x$.")), (n(v + b - a), "arith")],
             (f"$f'(x) = {der}$. $x$ нь ${rat(k)}$ дахин ихсэхэд $\\frac{{f'({b})}}{{f'({a})}} = {rat(K(Q(e)-1))}$: ${v} \\cdot {rat(K(Q(e)-1))} = {rat(r)}$.", f"$f'(x) = {der}$. When $x$ becomes ${rat(k)}$ times as large, $\\frac{{f'({b})}}{{f'({a})}} = {rat(K(Q(e)-1))}$: ${v} \\cdot {rat(K(Q(e)-1))} = {rat(r)}$."),
             (f"$\\frac{{f'({b})}}{{f'({a})}}$ харьцаанд $c$ хураагдана.", f"In the ratio $\\frac{{f'({b})}}{{f'({a})}}$ the constant $c$ cancels."), [f"Eq({v}*diff(x**{S(e)}, x).subs(x, {b})/diff(x**{S(e)}, x).subs(x, {a}), {S(r)})"])


@E.kind("figure", 2, [([(-5, -2), (-1, 0), (3, 6)], [(-5, 5), (-2, -1), (4, 2)], 2, -4, 1), ([(-4, 6), (0, -2), (4, 0)], [(-6, 1), (-3, -5), (3, 1)], 3, 2, -2), ([(-3, -4), (0, 2), (6, 0)], [(-5, 0), (1, 6), (4, -3)], -3, 2, 3)])
def _(p, q, a, b, c):
    u, v = slope(p, c), slope(q, c)
    r = a * u + b * v + 2 * c
    ex = f"{co(a, 'f(x)')} {term(b, 'g(x)')} + x^2"
    return P(f"Зурагт $f$-ийн графикийг улбар шараар, $g$-ийн графикийг цэнхрээр зурав. $h(x) = {ex}$ бол {dr(c, 'acc', 'h')} олоорой.", f"In the figure the graph of $f$ is orange and the graph of $g$ is blue. If $h(x) = {ex}$, find $h'({c})$.",
             n(r), [(n(a * ip(p, c) + b * ip(q, c) + 2 * c), "height-not-slope", ("Графикуудаас налалтыг биш, өндрийг уншжээ.", "The heights of the graphs were read instead of the slopes.")), (n(a * u + b * v), "arith", ("$x^2$ гишүүний уламжлалыг орхижээ.", "The derivative of the term $x^2$ was left out.")), (n(a * u - b * v + 2 * c), "sign", ("$g$-ийн гишүүний тэмдгийг алджээ.", "The sign of the term with $g$ was lost.")), (n(u + v + 2 * c), "arith", ("Тогтмол үржигдэхүүнүүдийг орхижээ.", "The constant factors were left out."))],
             (f"$x = {c}$ дээр $f' = {rat(u)}$, $g' = {rat(v)}$, $(x^2)' = {2*c}$. $h'({c}) = {a} \\cdot {br(u)} {sg(b)} \\cdot {br(v)} {sg(2*c)} = {rat(r)}$.", f"At $x = {c}$, $f' = {rat(u)}$, $g' = {rat(v)}$ and $(x^2)' = {2*c}$. $h'({c}) = {a} \\cdot {br(u)} {sg(b)} \\cdot {br(v)} {sg(2*c)} = {rat(r)}$."),
             (f"Нийлбэрийн уламжлалыг гишүүн гишүүнээр нь авна. $x = {c}$ орчим шулуун хэрчим бүрийн налалтыг уншаарай.", f"Differentiate the sum term by term. Read the slope of each straight piece near $x = {c}$."), [f"Eq(({a})*{S(u)}+({b})*{S(v)}+diff(x**2, x).subs(x, {c}), {S(r)})"],
             fig=plane(x=G6, y=G6, points=[*p, *q], **two([fl(p)], [fl(q)])))


REC = [(4, 1, 1, "4/x"), (-4, 2, 1, "-4/x**2"), (-8, 1, 1, "-8/x")]


@E.kind("figure", 3, [0, 1, 2])
def _(i):
    k, m, _x, s = REC[i]
    g = lambda t: -m * k / t ** (m + 1) if t > 0.05 else None
    y1, y2 = Q(-m * k), Q(-m * k, 2 ** (m + 1))
    fr = lambda c, e: ("-" if c < 0 else "") + F(abs(c), "x" if e == 1 else f"x^{e}")
    f = lambda c, e: f"$f(x) = {fr(c, e)}$"
    ex = "2" if m == 1 else "3"
    return P(f"$f(x) = \\frac{{k}}{{x^n}}$, $n$ нь натурал тоо, $x > 0$. Зурагт $f'$-ийн графикийг өгчээ. $k$, $n$-ийг олж, $f(x)$-ийн томьёог тоонуудтай нь бичээрэй.", f"$f(x) = \\frac{{k}}{{x^n}}$, where $n$ is a natural number and $x > 0$. The figure shows the graph of $f'$. Find $k$ and $n$ and write the formula of $f(x)$ with numbers.",
             f(k, m), [(f(-m * k, m + 1), "height-not-slope", ("Энэ нь зурсан график болох $f'(x)$-ийн томьёо.", "That is the formula of the drawn graph, $f'(x)$.")), (f(-k, m), "sign", ("Сөрөг илтгэгч урагш бууж коэффициентийн тэмдгийг өөрчилнө.", "The negative exponent comes down in front and changes the sign of the coefficient.")), (f(k, m + 1), "arith", ("Уламжлал авахад илтгэгч нэгээр өөрчлөгдсөнийг буцаагаагүй байна.", "The exponent of $f'$ was kept. Differentiating had changed it by one.")), (f(-m * k, m), "arith")],
             (f"$f'(x) = -\\frac{{nk}}{{x^{{n+1}}}}$. $f'(1) = {y1}$, $f'(2) = {rat(y2)}$. $\\frac{{f'(1)}}{{f'(2)}} = 2^{{n+1}} = {2**(m+1)}$, $n = {m}$. $-{'' if m == 1 else m}k = {y1}$, $k = {k}$.", f"$f'(x) = -\\frac{{nk}}{{x^{{n+1}}}}$. $f'(1) = {y1}$ and $f'(2) = {rat(y2)}$. $\\frac{{f'(1)}}{{f'(2)}} = 2^{{n+1}} = {2**(m+1)}$, so $n = {m}$. $-{'' if m == 1 else m}k = {y1}$, so $k = {k}$."),
             ("$f'(1)$ ба $f'(2)$-ыг графикаас уншаад харьцааг нь олоорой.", "Read $f'(1)$ and $f'(2)$ from the graph and find their ratio."), [f"Eq(diff({s}, x).subs(x, 1), {y1})", f"Eq(diff({s}, x).subs(x, 2), {S(y2)})"],
             fig=plane(x=(-1, 9), y=(-2, 9) if y1 > 0 else (-9, 2), paths=curve(g, (0.1, 9), (-9, 9), 400), points=[(1, float(y1)), (2, float(y2))]))


SEC = [("\\frac{x^5 - 32}{x - 2}", "2", "x^5", "5x^4", 80, 2, "x**5", 16, "(x**5-32)/(x-2)"), ("\\frac{x^{10} - 1}{x + 1}", "-1", "x^{10}", "10x^9", -10, -1, "x**10", 10, "(x**10-1)/(x+1)"), ("\\frac{x\\sqrt{x} - 8}{x - 4}", "4", "x\\sqrt{x}", "\\frac{3}{2}\\sqrt{x}", 3, 4, "x**Rational(3,2)", 2, "(x**Rational(3,2)-8)/(x-4)")]


@E.kind("recall", 3, [0, 1, 2])
def _(i):
    q, to, f, d, r, a, s, w, qs = SEC[i]
    val = sp.sympify(s, locals={"x": x}).subs(x, a)
    return P(f"${lm(to, q, 'x')}$ хязгаарыг олоорой.", f"Find ${lm(to, q, 'x')}$.",
             n(r), [(n(0), "zero-form", ("$\\frac{0}{0}$ хэлбэр нь хариу биш. Хязгаарыг олох хэрэгтэй.", "The form $\\frac{0}{0}$ is not an answer. The limit still has to be found.")), (n(val), "height-not-slope", (f"Энэ нь $f(x) = {f}$ функцийн $x = {a}$ дээрх утга, уламжлал нь биш.", f"That is the value of $f(x) = {f}$ at $x = {a}$, not its derivative.")), (n(w), "arith", (["Илтгэгчийг урагш буулгаж үржүүлэхээ мартжээ.", "$x^9$-ийн $x = -1$ дээрх тэмдгийг алджээ."][i] if i < 2 else "$\\frac{3}{2}$ үржигдэхүүнийг мартжээ.", ["The exponent was not brought down in front.", "The sign of $x^9$ at $x = -1$ was lost."][i] if i < 2 else "The factor $\\frac{3}{2}$ was forgotten.")), (n(-r), "sign")],
             (f"$f(x) = {f}$ гэвэл $f({a}) = {val}$ тул хязгаар нь $f'({a})$. $f'(x) = {d}$, $f'({a}) = {r}$.", f"With $f(x) = {f}$ we have $f({a}) = {val}$, so the limit is $f'({a})$. $f'(x) = {d}$ and $f'({a}) = {r}$."),
             (f"$\\frac{{f(x) - f(a)}}{{x - a}}$ хэлбэрт оруулж хараарай. $x \\to a$ үед энэ харьцаа юу руу ойртох вэ?", "Look at it as $\\frac{f(x) - f(a)}{x - a}$. What does this quotient approach as $x \\to a$?"), [f"Eq(limit({qs}, x, {to}), {r})", f"Eq(diff({s}, x).subs(x, {a}), {r})"])


@E.kind("modelling", 2, [("0.25", "25", "2"), ("1", "100", "1"), ("4", "400", "0.5")])
def _(l, cm, v):
    lq = Q(l)
    r = Q(v) / 100
    assert 1 / sp.sqrt(lq) == Q(v)
    U = lambda w: (f"${dec(w)}$ с", f"${dec(w)}$ s")
    return P(f"$l$ метр урттай савлуур нэг бүтэн савлахад ойролцоогоор $T(l) = 2\\sqrt{{l}}$ секунд зарцуулна. Савлуурын уртыг ${cm}$ см-ээс $1$ см-ээр уртасгав. $T'(l)$-ийг ашиглан хугацаа ойролцоогоор хэдэн секундээр нэмэгдэхийг олж, аравтын бутархайгаар бичээрэй.", f"A pendulum $l$ metres long takes about $T(l) = 2\\sqrt{{l}}$ seconds for one full swing there and back. Its length was ${cm}$ cm and is made $1$ cm longer. Use $T'(l)$ to find by about how many seconds the time grows. Write a decimal.",
             U(r), [(U(Q(v)), "arith", (f"Энэ нь $1$ метр тутмын хурд. $1$ см нь $0.01$ м.", "That is the rate per metre. $1$ cm is $0.01$ m.")), (U(2 * r), "arith", ("$\\sqrt{l}$-ийн уламжлал дахь $\\frac{1}{2}$ үржигдэхүүнийг мартжээ.", "The factor $\\frac{1}{2}$ in the derivative of $\\sqrt{l}$ was forgotten.")), (U(Q(1) / sp.sqrt(Q(cm))), "arith", ("Томьёонд уртыг сантиметрээр орлуулжээ. $l$ нь метрээр байна.", "The length was put in in centimetres. In the formula $l$ is in metres.")), (U(r / 2), "arith")],
             (f"$T'(l) = 2 \\cdot \\frac{{1}}{{2\\sqrt{{l}}}} = \\frac{{1}}{{\\sqrt{{l}}}}$, $T'({l}) = {v}$ с/м. $1$ см $= 0.01$ м тул ${v} \\cdot 0.01 = {dec(r)}$ с.", f"$T'(l) = 2 \\cdot \\frac{{1}}{{2\\sqrt{{l}}}} = \\frac{{1}}{{\\sqrt{{l}}}}$ and $T'({l}) = {v}$ s/m. Since $1$ cm $= 0.01$ m, the change is ${v} \\cdot 0.01 = {dec(r)}$ s."),
             ("Уртыг метрт шилжүүлээд, уламжлалын нэгжийг бичээрэй.", "Change the length to metres and write down the unit of the derivative."), [f"Eq(diff(2*sqrt(x), x).subs(x, {S(lq)})/100, {S(r)})", f"Abs(2*sqrt({S(lq + Q(1, 100))})-2*sqrt({S(lq)}) - {S(r)}) < {S(r)}/20"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Синус, косинус, илтгэгч ба логарифм функц", "Sine, cosine, exponential and logarithm"),
          ("Өнцөг радианаар. $e$ ба $\\pi$-тэй хариуг яг хэвээр нь үлдээнэ.", "Angles are in radians. Leave answers with $e$ and $\\pi$ exact."),
          ("Дөрвөн үндсэн уламжлалыг графиктай холбож, нийлбэрт хэрэглэх.", "Link the four basic derivatives to their graphs and use them in sums."),
          ("$(\\sin x)' = \\cos x$, $(\\cos x)' = -\\sin x$, $(e^x)' = e^x$, $(\\ln x)' = \\frac{1}{x}$.", "$(\\sin x)' = \\cos x$, $(\\cos x)' = -\\sin x$, $(e^x)' = e^x$, $(\\ln x)' = \\frac{1}{x}$."))
FIN = [("a\\sin x + be^x", 2, 5, "\\pi", "2e^{\\pi} - 3", [("2e^{\\pi} + 3", "sign", ("$\\cos \\pi = -1$ гэдгийг анхаараарай.", "Remember that $\\cos \\pi = -1$.")), ("2e^{\\pi}", "height-not-slope", ("Энэ нь $f(\\pi)$. $\\sin \\pi = 0$ боловч уламжлалд $\\cos \\pi$ орно.", "That is $f(\\pi)$. $\\sin \\pi = 0$, but the derivative has $\\cos \\pi$.")), ("3e^{\\pi} - 2", "arith", ("$a$ ба $b$-г сольжээ.", "$a$ and $b$ are swapped."))], "3*sin(x)+2*exp(x)", "pi", "2*exp(pi)-3", "f(0) = b = 2$, $f'(0) = a + b = 5$, $a = 3", "3\\cos x + 2e^x"),
       ("a\\cos x + be^x", 1, 4, "\\frac{\\pi}{2}", "4e^{\\frac{\\pi}{2}} + 3", [("4e^{\\frac{\\pi}{2}} - 3", "sign", ("$(\\cos x)' = -\\sin x$ ба $a$ сөрөг. Тэмдгүүдийг дахин шалгаарай.", "$(\\cos x)' = -\\sin x$ and $a$ is negative. Check the signs again.")), ("4e^{\\frac{\\pi}{2}}", "height-not-slope", ("Энэ нь $f\\left(\\frac{\\pi}{2}\\right)$ утга.", "That is the value $f\\left(\\frac{\\pi}{2}\\right)$.")), ("4e^{\\frac{\\pi}{2}} - 1", "arith", ("$f(0) = a + b$, зөвхөн $a$ биш.", "$f(0) = a + b$, not just $a$."))], "-3*cos(x)+4*exp(x)", "pi/2", "4*exp(pi/2)+3", "f'(0) = b = 4$, $f(0) = a + b = 1$, $a = -3", "3\\sin x + 4e^x"),
       ("a\\cos x + bx", 5, 2, "\\frac{\\pi}{2}", "-3", [("7", "sign", ("Косинусын уламжлалын хасах тэмдгийг мартжээ.", "The minus sign in the derivative of cosine was forgotten.")), ("2", "arith", ("$\\sin \\frac{\\pi}{2} = 1$, $0$ биш.", "$\\sin \\frac{\\pi}{2} = 1$, not $0$.")), ("\\pi", "height-not-slope", ("Энэ нь $f\\left(\\frac{\\pi}{2}\\right)$ утга.", "That is the value $f\\left(\\frac{\\pi}{2}\\right)$."))], "5*cos(x)+2*x", "pi/2", "-3", "f(0) = a = 5$, $f'(0) = b = 2", "-5\\sin x + 2")]


@F_.kind("reverse", 2, [0, 1, 2])
def _(i):
    f, v, w, at, r, wr, s, sa, sr, how, der = FIN[i]
    pa = f"f'\\left({at}\\right)" if "frac" in at else f"f'({at})"
    return P(f"$f(x) = {f}$, $f(0) = {v}$, $f'(0) = {w}$. ${pa}$ утгыг олоорой.", f"$f(x) = {f}$, $f(0) = {v}$ and $f'(0) = {w}$. Find ${pa}$.",
             f"${r}$", [(f"${t}$", *q) for t, *q in wr],
             (f"${how}$. $f'(x) = {der}$, ${pa} = {r}$.",) * 2,
             ("$x = 0$ үед $\\sin 0 = 0$, $\\cos 0 = 1$, $e^0 = 1$. Эндээс $a$, $b$-г олоорой.", "At $x = 0$, $\\sin 0 = 0$, $\\cos 0 = 1$ and $e^0 = 1$. Use this to find $a$ and $b$."), [f"Eq(({s}).subs(x, 0), {v})", f"Eq(diff({s}, x).subs(x, 0), {w})", f"Eq(diff({s}, x).subs(x, {sa}), {sr})"])


@F_.kind("figure", 3, [(-2, 1, 3), (1, 2, 4), (3, 1, -1)])
def _(c, p, q):
    r = q - c
    f = lambda t: r * math.exp(t - p) + c
    assert abs((f(p + 1e-6) - f(p - 1e-6)) / 2e-6 - r) < 1e-6
    return P(f"$f(x) = ae^x + c$. Зурагт функцийн график ба түүний хэвтээ асимптотыг (тасархай шулуун) өгчээ. $P$ цэгийн $x$ координат ${p}$. {dr(p, 'acc')} олоорой.", f"$f(x) = ae^x + c$. The figure shows the graph of the function and its horizontal asymptote (the dashed line). The $x$-coordinate of $P$ is ${p}$. Find $f'({p})$.",
             n(r), [(n(q), "height-not-slope", (f"Энэ нь $P$ цэгийн өндөр. $c$ тогтмолын уламжлал $0$ гэдгийг анхаараарай.", "That is the height of $P$. Remember that the constant $c$ has derivative $0$.")), (n(-r), "sign", (f"График $P$ дээр {'өсөж' if r > 0 else 'буурч'} байна. Тэмдгийг шалгаарай.", f"At $P$ the graph is {'rising' if r > 0 else 'falling'}. Check the sign.")), (n(c), "misread", ("Энэ нь асимптотын өндөр.", "That is the height of the asymptote.")), (n(q + c), "sign", ("$P$ ба асимптотын өндрийг нэмжээ.", "The heights of $P$ and of the asymptote were added."))],
             (f"$f'(x) = ae^x = f(x) - c$. Асимптот $y = {c}$ тул $c = {c}$. $f'({p}) = {q} {sg(-c)} = {r}$.", f"$f'(x) = ae^x = f(x) - c$. The asymptote is $y = {c}$, so $c = {c}$. $f'({p}) = {q} {sg(-c)} = {r}$."),
             ("$f'(x) = ae^x$. Энэ хэмжээг зурагт $P$ цэг ба асимптотын хооронд хараарай.", "$f'(x) = ae^x$. Look for this length in the figure between $P$ and the asymptote."), [f"Eq(simplify(diff({r}*exp(x-{p})+({c}), x).subs(x, {p})), {r})", f"Eq(limit({r}*exp(x-{p})+({c}), x, -oo), {c})"],
             fig=plane(x=G6, y=G6, paths=curve(f, G6, G6, 200), lines=[(0, c, None, True)], points=[(p, q, "P")]))


UNM = [("e^{x + \\ln 3} - \\ln(5x)", "3e^x - \\ln 5 - \\ln x", "3e^x - \\frac{1}{x}", "3e - 1", [("e - 1", "arith", ("$e^{x + \\ln 3} = 3e^x$. $3$ үржигдэхүүнийг орхижээ.", "$e^{x + \\ln 3} = 3e^x$. The factor $3$ was left out.")), ("3e - \\frac{1}{5}", "arith", ("$\\ln 5$ тогтмолын уламжлал $0$, $\\ln x$-ийнх $\\frac{1}{x}$.", "The constant $\\ln 5$ has derivative $0$, and $\\ln x$ has derivative $\\frac{1}{x}$.")), ("3e + 1", "sign")], "exp(x+log(3))-log(5*x)", "3*E-1"),
       ("e^{x + \\ln 2} + \\ln x^3", "2e^x + 3\\ln x", "2e^x + \\frac{3}{x}", "2e + 3", [("2e + 1", "arith", ("$\\ln x^3 = 3\\ln x$. $3$ үржигдэхүүнийг орхижээ.", "$\\ln x^3 = 3\\ln x$. The factor $3$ was left out.")), ("e + 3", "arith", ("$e^{x + \\ln 2} = 2e^x$. $2$ үржигдэхүүнийг орхижээ.", "$e^{x + \\ln 2} = 2e^x$. The factor $2$ was left out.")), ("2e", "height-not-slope", ("Энэ нь $f(1)$ утга.", "That is the value $f(1)$."))], "exp(x+log(2))+log(x**3)", "2*E+3"),
       ("e^{x - \\ln 2} + \\ln \\frac{4}{x}", "\\frac{1}{2}e^x + \\ln 4 - \\ln x", "\\frac{1}{2}e^x - \\frac{1}{x}", "\\frac{e}{2} - 1", [("\\frac{e}{2} + 1", "sign", ("$\\ln \\frac{4}{x} = \\ln 4 - \\ln x$. Хасах тэмдгийг мартжээ.", "$\\ln \\frac{4}{x} = \\ln 4 - \\ln x$. The minus sign was forgotten.")), ("e - 1", "arith", ("$e^{x - \\ln 2} = \\frac{1}{2}e^x$. $\\frac{1}{2}$ үржигдэхүүнийг орхижээ.", "$e^{x - \\ln 2} = \\frac{1}{2}e^x$. The factor $\\frac{1}{2}$ was left out.")), ("2e - 1", "arith", ("$e^{-\\ln 2} = \\frac{1}{2}$, $2$ биш.", "$e^{-\\ln 2} = \\frac{1}{2}$, not $2$."))], "exp(x-log(2))+log(4/x)", "E/2-1")]


@F_.kind("recall", 2, [0, 1, 2])
def _(i):
    f, g, d, r, w, s, sr = UNM[i]
    return P(f"$f(x) = {f}$, $x > 0$. Зэрэг ба логарифмын чанараар функцийг нийлбэр болгож хялбарчлаад {dr(1, 'acc')} олоорой.", f"$f(x) = {f}$, $x > 0$. Use the laws of powers and logarithms to write the function as a simple sum, then find $f'(1)$.",
             f"${r}$", [(f"${t}$", *q) for t, *q in w],
             (f"$f(x) = {g}$, $f'(x) = {d}$, $f'(1) = {r}$.",) * 2,
             ("$e^{a + b} = e^a \\cdot e^b$, мөн үржвэр, ногдвор, зэргийн логарифмын чанарыг санаарай.", "Remember $e^{a + b} = e^a \\cdot e^b$ and the logarithm of a product, a quotient and a power."), [f"Abs(N(diff({s}, x).subs(x, 1) - ({sr}))) < 1e-12"])


WV = [(lambda t: 2 * math.cos(t), "2\\sin x", "2\\cos x", "-2\\sin x", "\\sin x", "2*sin(x)", "2*cos(x)", (-3, 3)), (lambda t: -3 * math.sin(t), "3\\cos x", "-3\\sin x", "-3\\cos x", "\\cos x", "3*cos(x)", "-3*sin(x)", (-4, 4)), (lambda t: 2 * math.sin(t), "-2\\cos x", "2\\sin x", "2\\cos x", "-\\cos x", "-2*cos(x)", "2*sin(x)", (-3, 3))]


@F_.kind("figure", 2, [0, 1, 2])
def _(i):
    g, r, d, neg, one, s, sd, y = WV[i]
    f = lambda t: f"$f(x) = {t}$"
    assert all(abs(g(t / 7) - float(sp.sympify(sd).subs("x", t / 7))) < 1e-9 for t in range(40))
    return P("$f(x) = a\\sin x + b\\cos x$. Зурагт $f$-ийн биш, $f'$-ийн графикийг өгчээ. $a$, $b$-г олж, $f(x)$-ийн томьёог бичээрэй.", "$f(x) = a\\sin x + b\\cos x$. The figure shows the graph of $f'$, not of $f$. Find $a$ and $b$ and write the formula of $f(x)$.",
             f(r), [(f(d), "height-not-slope", ("Энэ нь зурсан график болох $f'(x)$-ийн томьёо.", "That is the formula of the drawn graph, $f'(x)$.")), (f(neg), "sign", ("Уламжлалыг нь олж шалгаарай. Тэмдэг эсрэг гарна.", "Differentiate it to check. The sign comes out wrong.")), (f(one), "arith", ("Долгионы өндрийг харгалзаагүй байна.", "The height of the wave was not used."))],
             (f"Графикаас $f'(x) = {d}$. $({r})' = {d}$ тул $f(x) = {r}$.", f"From the graph $f'(x) = {d}$. Since $({r})' = {d}$, $f(x) = {r}$."),
             ("Эхлээд зурсан долгионы томьёог бичээрэй. Дараа нь юуны уламжлал ийм болохыг бодоорой.", "First write the formula of the drawn wave. Then think what has this derivative."), [f"Eq(diff({s}, x), {sd})"], fig=gf([g], 0, 2, Q(1, 2), y))


@F_.kind("multi-step", 3, [(2, 3), (3, 2), (2, -3)])
def _(b, a):
    v = Q(b) ** a
    pw = Q(a) * Q(b) ** (a - 1)
    kv = f"{v}k" if v.q == 1 else f"\\frac{{k}}{{{v.q}}}"
    c = rat(v)
    return P(f"$f(x) = {b}^x$, $f'(0) = k$. {dr(a, 'acc')} $k$-аар илэрхийлж бичээрэй.", f"$f(x) = {b}^x$ and $f'(0) = k$. Write $f'({a})$ in terms of $k$.",
             f"${kv}$", [(n(pw), "arith", (f"Зэрэгт функцийн дүрмийг хэрэглэжээ. ${b}^x$-д $x$ нь илтгэгчид байгаа.", f"The power rule was used. In ${b}^x$ the $x$ is in the exponent.")), ("$k$", "arith", (f"Энэ нь $x = 0$ дээрх налалт. График муруй тул $x = {a}$ дээр налалт өөр.", f"That is the slope at $x = 0$. The graph is curved, so the slope at $x = {a}$ is different.")), (n(v), "height-not-slope", (f"Энэ нь $f({a})$ утга, налалт биш.", f"That is the value $f({a})$, not the slope."))],
             (f"$\\frac{{f({a} + h) - f({a})}}{{h}} = \\frac{{{b}^{{{a}}} \\cdot {b}^h - {b}^{{{a}}}}}{{h}} = {c} \\cdot \\frac{{{b}^h - 1}}{{h}}$. $h \\to 0$ үед $\\frac{{{b}^h - 1}}{{h}} \\to f'(0) = k$. Иймд $f'({a}) = {kv}$.", f"$\\frac{{f({a} + h) - f({a})}}{{h}} = \\frac{{{b}^{{{a}}} \\cdot {b}^h - {b}^{{{a}}}}}{{h}} = {c} \\cdot \\frac{{{b}^h - 1}}{{h}}$. As $h \\to 0$, $\\frac{{{b}^h - 1}}{{h}} \\to f'(0) = k$. So $f'({a}) = {kv}$."),
             (f"$x = {a}$ дээрх ялгаврын харьцааг бичээд ${b}^{{{a} + h}} = {b}^{{{a}}} \\cdot {b}^h$ гэдгийг ашиглаарай.", f"Write the difference quotient at $x = {a}$ and use ${b}^{{{a} + h}} = {b}^{{{a}}} \\cdot {b}^h$."), [f"Eq(diff({b}**x, x).subs(x, {a}), {S(v)}*diff({b}**x, x).subs(x, 0))"])


ORD = [("1", [("a", "e^x", "exp(x)", "e \\approx 2.7"), ("b", "x^3", "x**3", "3"), ("c", "\\ln x", "log(x)", "1")]),
       ("2", [("a", "e^x", "exp(x)", "e^2 \\approx 7.4"), ("b", "6\\sqrt{x}", "6*sqrt(x)", "\\frac{3}{\\sqrt{2}} \\approx 2.1"), ("c", "x^2", "x**2", "4")]),
       ("\\frac{1}{2}", [("a", "\\ln x", "log(x)", "2"), ("b", "e^x", "exp(x)", "\\sqrt{e} \\approx 1.6"), ("c", "\\frac{1}{x}", "1/x", "-4")])]


@F_.kind("compare", 2, [0, 1, 2])
def _(i):
    a, fs = ORD[i]
    av = sp.sympify(a) if "frac" not in a else Q(1, 2)
    v = {k: sp.N(sp.diff(sp.sympify(s, locals={"x": x}), x).subs(x, av)) for k, _f, s, _t in fs}
    y = {k: sp.N(sp.sympify(s, locals={"x": x}).subs(x, av)) for k, _f, s, _t in fs}
    o = sorted(v, key=lambda k: v[k])
    ch = lambda z: f"${' < '.join(z)}$"
    hv = sorted(y, key=lambda k: y[k])
    lst = ", ".join(f"$y = {f}$" for _k, f, _s, _t in fs)
    w = [(ch(hv), "height-not-slope", ("Функцүүдийн утгыг жишжээ. Налалтыг жиших ёстой.", "The values of the functions were compared. It is the slopes that have to be compared.")) if hv != o else (ch([o[0], o[2], o[1]]), "arith", ("Хоёр том налалтыг дахин жишээрэй.", "Compare the two larger slopes again.")),
         (ch(o[::-1]), "sign", ("Ихээс нь бага руу бичжээ.", "This goes from the greatest to the least.")), (ch([o[1], o[0], o[2]]), "arith", ("Хоёр бага налалтыг дахин жишээрэй.", "Compare the two smaller slopes again.")), (ch([o[0], o[2], o[1]]), "arith", ("Хоёр том налалтыг дахин жишээрэй.", "Compare the two larger slopes again."))]
    return P(f"{lst} графикуудын $x = {a}$ дээрх налалтыг дарааллаар нь $a$, $b$, $c$ гэе. $a$, $b$, $c$-г багаас нь их рүү $<$ тэмдгээр жагсааж бичээрэй ($e \\approx 2.72$).", f"Let $a$, $b$, $c$ be the slopes of the graphs of {lst} at $x = {a}$, in that order. Write $a$, $b$, $c$ from the least to the greatest with $<$ signs ($e \\approx 2.72$).",
             ch(o), w, (f"${',\\ '.join(f'{k} = {t}' for k, _f, _s, t in fs)}$. Иймд {ch(o)}.", f"${',\\ '.join(f'{k} = {t}' for k, _f, _s, t in fs)}$. So {ch(o)}."),
             (f"Функц бүрийн уламжлалыг олоод $x = {a}$-ийг орлуулаарай." if i == 2 else f"Функц бүрийн уламжлалыг олоод {end(f'x = {a}', int(a), 'acc')} орлуулаарай.", f"Differentiate each function and put in $x = {a}$."),
             [f"N(diff({dict((k, s) for k, _f, s, _t in fs)[p]}, x).subs(x, {av})) < N(diff({dict((k, s) for k, _f, s, _t in fs)[q]}, x).subs(x, {av}))" for p, q in zip(o, o[1:])])


@F_.kind("modelling", 2, [(50, 30, 2), (40, 24, 3), (60, 45, 5)])
def _(c, k, v):
    r = Q(k, v)
    assert r.q == 1 and r > 1
    U = lambda w: (f"${rat(w)}$ өдөр", f"${rat(w)}$ days")
    return P(f"Анудари шинэ үг цээжилж байна. $t \\ge 1$ өдрийн дараа мэдэх үгийнх нь тоо ойролцоогоор $N(t) = {c} + {k}\\ln t$. Хэдэн өдрийн дараа цээжлэх хурд нь өдөрт ${v}$ үг болж буурах вэ?", f"Anudari is learning new words. After $t \\ge 1$ days she knows about $N(t) = {c} + {k}\\ln t$ of them. After how many days does the rate at which she learns fall to ${v}$ words a day?",
             U(r), [(U(k * v), "arith", (f"$\\frac{{{k}}}{{t}} = {v}$ тэгшитгэлд хуваахын оронд үржүүлжээ.", f"In $\\frac{{{k}}}{{t}} = {v}$ the numbers were multiplied instead of divided.")), (U(k - v), "arith", (f"Уламжлал нь $\\frac{{{k}}}{{t}}$. Энд хасах биш, хуваах үйлдэл байна.", f"The derivative is $\\frac{{{k}}}{{t}}$. It asks for a division, not a subtraction.")), (U(Q(c, v)), "arith", ("Тогтмол гишүүнийг хэрэглэжээ. Түүний уламжлал $0$.", "The constant term was used. Its derivative is $0$.")), (U(2 * r), "arith")],
             (f"$N'(t) = \\frac{{{k}}}{{t}}$. $\\frac{{{k}}}{{t}} = {v}$, $t = {r}$.",) * 2,
             ("Цээжлэх хурд нь $N'(t)$.", "The rate of learning is $N'(t)$."), [f"Eq(diff({c}+{k}*log(x), x).subs(x, {r}), {v})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олж, дүгнэлтийг шалгах", "Find the mistake, test the claim"),
         ("Бодолтын мөр бүрийг өмнөх мөртэй нь жишнэ. Дүгнэлтийг тодорхой функц дээр шалгана.", "Compare each line of a solution with the one before. Test a claim on a definite function."),
         ("Уламжлалын тухай буруу бодолт, буруу дүгнэлтийг илрүүлж засах.", "Spot and correct wrong solutions and wrong claims about derivatives."),
         ("Дүгнэлт буруу бол нэг эсрэг жишээ хангалттай. $y = x^2$, $y = |x|$, $y = c$ функцээр эхлээрэй.", "One counterexample is enough to break a claim. Start with $y = x^2$, $y = |x|$ and $y = c$."))
ST = [("x^2 - 3x", 2, ["f(2 + h) = (2 + h)^2 - 3(2 + h)", "f(2 + h) = h^2 + h - 2", "f(2 + h) - f(2) = h^2 + h - 4", "\\frac{f(2 + h) - f(2)}{h} = h + 1 - \\frac{4}{h}"], 3, ("$f(2) = -2$ тул $f(2 + h) - f(2) = h^2 + h - 2 + 2 = h^2 + h$. Эндээс $f'(2) = 1$.", "$f(2) = -2$, so $f(2 + h) - f(2) = h^2 + h - 2 + 2 = h^2 + h$. This gives $f'(2) = 1$."),
       ["Eq(expand((2+h)**2-3*(2+h)), h**2+h-2)", "Eq((x**2-3*x).subs(x, 2), -2)", "Eq(expand((2+h)**2-3*(2+h)+2), h**2+h)"]),
      ("\\frac{1}{x}", 2, ["f(2 + h) - f(2) = \\frac{1}{2 + h} - \\frac{1}{2}", "f(2 + h) - f(2) = \\frac{2 - 2 + h}{2(2 + h)}", "\\frac{f(2 + h) - f(2)}{h} = \\frac{1}{2(2 + h)}", "f'(2) = \\frac{1}{4}"], 2, ("Хүртвэр нь $2 - (2 + h) = -h$. Хаалтын өмнөх хасах тэмдгийг $h$-д хэрэглээгүй байна. Зөв хариу $f'(2) = -\\frac{1}{4}$.", "The numerator is $2 - (2 + h) = -h$. The minus sign in front of the bracket was not used on $h$. The right answer is $f'(2) = -\\frac{1}{4}$."),
       ["Eq(simplify(1/(2+h)-Rational(1,2)+h/(2*(2+h))), 0)", "Eq(diff(1/x, x).subs(x, 2), -Rational(1,4))"]),
      ("x^3", 1, ["f(1 + h) = 1 + 3h + 3h^2 + h^3", "f(1 + h) - f(1) = 3h + 3h^2 + h^3", "\\frac{f(1 + h) - f(1)}{h} = 3 + 3h + h^2", "f'(1) = 3 + 3 + 1 = 7"], 4, ("Хязгаарт $h \\to 0$ байх ёстой, гэтэл $h = 1$ гэж орлуулжээ. $f'(1) = 3$.", "In the limit $h \\to 0$, but $h = 1$ was put in. $f'(1) = 3$."),
       ["Eq(expand((1+h)**3), 1+3*h+3*h**2+h**3)", "Eq(limit(((1+h)**3-1)/h, h, 0), 3)"])]


@G.kind("find-the-mistake", 2, [0, 1, 2])
def _(i):
    f, a, ln, b, why, ch = ST[i]
    t = [table(["$n$", hd], [[f"${j}$", f"${s}$"] for j, s in enumerate(ln, 1)]) for hd in ("Бодолт", "Working")]
    msg = lambda j: ("Энэ мөр зөв. Тооцоог дахин хийж шалгаарай.", "This line is right. Work it out again to check.") if j < b else ("Алдаа үүнээс өмнөх мөрөнд гарсан.", "The mistake was made in an earlier line.")
    return P(f"Сурагч $f(x) = {f}$ функцийн {dr(a, 'acc')} тодорхойлолтоор олов. Анхны буруу мөрийн дугаар $n$-ийг бичээрэй.{t[0]}", f"A pupil found $f'({a})$ for $f(x) = {f}$ from the definition. Write the number $n$ of the first wrong line.{t[1]}",
             n(b), [(n(j), "example", msg(j)) for j in range(1, 5) if j != b], why,
             (f"{end(f'f({a})', a, 'gen')} утгыг өөрөө олж, мөр бүрийг дараалан шалгаарай.", f"Work out $f({a})$ yourself and check the lines one after another."), ch)


CL = [(("$f'(3)$ оршин байвал $f$ функц $x = 3$ дээр тасралтгүй", "If $f'(3)$ exists, then $f$ is continuous at $x = 3$"), 0, ("Шүргэгчтэй байхын тулд график тэр цэг дээр тасраагүй байх ёстой. Дифференциалчлагдах функц тасралтгүй.", "To have a tangent, the graph cannot be broken at that point. A differentiable function is continuous."), ["Eq(limit((x-3)*((x**2-9)/(x-3)), x, 3), 0)"]),
      (("$f'(2) = 0$ бол $f(2) = 0$", "If $f'(2) = 0$, then $f(2) = 0$"), 1, ("$f(x) = (x - 2)^2$ үед $f(2) = 0$, харин $f(x) = (x - 2)^2 + 1$ үед $f(2) = 1$. Хоёуланд нь $f'(2) = 0$.", "For $f(x) = (x - 2)^2$ we have $f(2) = 0$, but for $f(x) = (x - 2)^2 + 1$ we have $f(2) = 1$. In both cases $f'(2) = 0$."), ["Eq(diff((x-2)**2+1, x).subs(x, 2), 0)", "Ne(((x-2)**2+1).subs(x, 2), 0)", "Eq(((x-2)**2).subs(x, 2), 0)"]),
      (("$x = 1$ нь $f$-ийн графикийн хугарлын цэг бол $f'(1) = 0$", "If the graph of $f$ has a corner at $x = 1$, then $f'(1) = 0$"), 2, ("Хугарлын цэг дээр зүүн, баруун талын налалт өөр тул $f'(1)$ оршин байхгүй. Байхгүй зүйл $0$-тэй тэнцүү байж чадахгүй.", "At a corner the slopes from the left and from the right are different, so $f'(1)$ does not exist. It cannot be equal to $0$."), ["Ne(limit(Abs(h)/h, h, 0, '+'), limit(Abs(h)/h, h, 0, '-'))"])]
TRY = [("График нь тасарсан цэг дээр шүргэгч зурж болох эсэхийг бодоорой.", "Can a tangent be drawn at a point where the graph is broken?"),
       ("$y = (x - 2)^2$ ба $y = (x - 2)^2 + 1$ функцийг шалгаарай.", "Test $y = (x - 2)^2$ and $y = (x - 2)^2 + 1$."),
       ("$y = |x - 1|$ функцийг $x = 1$ дээр шалгаарай.", "Test $y = |x - 1|$ at $x = 1$.")]
ASN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]


@G.kind("explain", 2, [0, 1, 2])
def _(i):
    st, r, why, ch = CL[i]
    return P(f"«{st[0]}.» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"“{st[1]}.” How often is this true? Answer with one of the words “always”, “sometimes”, “never”.",
             ASN[r], [*((ASN[j], "example", TRY[i]) for j in range(3) if j != r), (("зөвхөн тэгш функцэд", "only for even functions"), "example", ("Тэгш функц байх нь энд хамаагүй.", "Being even has nothing to do with this."))],
             why, ("Өгүүлбэр үнэн байх, худал байх жишээг тус тусад нь хайгаарай.", "Look for one example where it is true and one where it is false."), ch)


CN = [("x^3 + \\pi^2", 2, 12, "12 + 2\\pi", "\\pi^2", "2\\pi", "12 + \\pi^2", "8 + \\pi^2", "x**3+pi**2", "3x^2"), ("4x^2 + e^3", 1, 8, "8 + 3e^2", "e^3", "3e^2", "8 + e^3", "4 + e^3", "4*x**2+exp(3)", "8x"), ("x^4 - \\ln 7", 1, 4, "4 - \\frac{1}{7}", "\\ln 7", "\\frac{1}{7}", "4 - \\ln 7", "1 - \\ln 7", "x**4-log(7)", "4x^3")]


@G.kind("find-the-mistake", 1, [(0, ("Номин", "Nomin")), (1, ("Тэмүүлэн", "Temuulen")), (2, ("Сувд", "Suvd"))])
def _(i, nm):
    f, a, r, bad, c, cd, kept, val, s, d = CN[i]
    return P(f"$f(x) = {f}$ функцийн хувьд {nm[0]} $f'({a}) = {bad}$ гэж олжээ. Алдааг засаж, {dr(a, 'gen')} зөв утгыг бичээрэй.", f"For $f(x) = {f}$, {nm[1]} found $f'({a}) = {bad}$. Correct the mistake and write the right value of $f'({a})$.",
             n(r), [(f"${bad}$", "arith", (f"Энэ нь буруу хариу. ${c}$ дотор $x$ байхгүй тул тогтмол тоо.", f"That is the wrong answer again. There is no $x$ in ${c}$, so it is a constant.")), (f"${kept}$", "arith", (f"${c}$ тогтмолын уламжлал $0$. Түүнийг хэвээр үлдээжээ.", f"The constant ${c}$ has derivative $0$, but it was kept.")), (f"${val}$", "height-not-slope", (f"Энэ нь $f({a})$ утга.", f"That is the value $f({a})$."))],
             (f"${c}$ нь тогтмол тоо, уламжлал нь $0$, ${cd}$ биш. $f'(x) = {d}$, $f'({a}) = {r}$.", f"${c}$ is a constant. Its derivative is $0$, not ${cd}$. $f'(x) = {d}$ and $f'({a}) = {r}$."),
             (f"${c}$-ийн утга $x$-ээс хамаарах уу?" if i != 1 else "$e^3$-ийн утга $x$-ээс хамаарах уу?", f"Does the value of ${c}$ depend on $x$?"), [f"Eq(diff({s}, x).subs(x, {a}), {r})"])


SC = [([(0, 10), (1, 10), (3, 40), (6, 50)], 2, 6, 1, 60, 10), ([(0, 80), (2, 70), (4, 30), (6, 20)], 3, 6, 1, 90, 10), ([(0, 1), (20, 2), (60, 6), (80, 7)], 40, 80, 10, 8, 1)]


@G.kind("find-the-mistake", 2, [(0, ("Сараа", "Saraa")), (1, ("Билгүүн", "Bilguun")), (2, ("Мишээл", "Misheel"))])
def _(i, nm):
    p, a, xm, xs, ym, ys = SC[i]
    r = slope(p, a)
    bad = r * xs / ys
    (u, y1), (v, y2) = next((q, z) for q, z in zip(p, p[1:]) if q[0] < a < z[0])
    return P(f"Зурагт $y = f(x)$ графикийг өгчээ. {nm[0]} шугамын нүд тоолоод $f'({a}) = {rat(bad)}$ гэж бичжээ. Тэнхлэгийн тоонуудыг хараад {dr(a, 'gen')} зөв утгыг олоорой.", f"The figure shows the graph of $y = f(x)$. {nm[1]} counted grid squares and wrote $f'({a}) = {rat(bad)}$. Look at the numbers on the axes and find the right value of $f'({a})$.",
             n(r), [(n(bad), "misread", ("Нүд тоолоход хоёр тэнхлэгийн масштаб өөр байгааг тооцоогүй болно.", "Counting squares ignores that the two axes have different scales.")), (n(1 / r), "arith", ("Харьцааг урвуу авчээ. $y$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваана.", "The ratio is upside down. Divide the change in $y$ by the change in $x$.")), (n(y2 - y1), "arith", ("Энэ нь зөвхөн $y$-ийн өөрчлөлт.", "That is only the change in $y$.")), (n(-r), "sign")],
             (f"График {pr(u, y1)} ба {pr(v, y2)} цэгийг дайрна. $f'({a}) = \\frac{{{y2} - {y1}}}{{{v} - {u}}} = {rat(r)}$.", f"The graph passes through {pr(u, y1)} and {pr(v, y2)}. $f'({a}) = \\frac{{{y2} - {y1}}}{{{v} - {u}}} = {rat(r)}$."),
             ("Нэг нүд хэвтээ чиглэлд хэдтэй, босоо чиглэлд хэдтэй тэнцүү вэ?", "How much is one square worth across, and how much up?"), [f"Eq(Rational({y2}-{y1}, {v}-{u}), {S(r)})", f"Eq({S(r)}*{xs}/{ys}, {S(bad)})"],
             fig=labelled(("x", "x"), ("y", "y"), x=(0, xm), y=(0, ym), xStep=xs, yStep=ys, paths=[fl(p)], points=p))


@G.kind("find-the-mistake", 2, [(1, 5, 2, 4, 11, ("Оюу", "Oyu")), (0, -1, 3, 6, 7, ("Анар", "Anar")), (2, 4, 9, 5, -3, ("Энхээ", "Enkhee"))])
def _(a, p, q, b, v, nm):
    r = v - (p - q)
    return P(f"Бүх $x$-д $f'(x) = g'(x)$. $f({a}) = {p}$, $g({a}) = {q}$, $f({b}) = {v}$. {nm[0]} «уламжлал нь тэнцүү тул $g({b}) = {v}$» гэжээ. Алдааг засаж, {end(f'g({b})', b, 'acc')} олоорой.", f"For every $x$, $f'(x) = g'(x)$. Also $f({a}) = {p}$, $g({a}) = {q}$ and $f({b}) = {v}$. {nm[1]} says, “The derivatives are equal, so $g({b}) = {v}$.” Correct the mistake and find $g({b})$.",
             n(r), [(n(v), "example", (f"$x = {a}$ дээр хоёр функцийн утга өөр байна. Тэнцүү нь налалт, өндөр биш.", f"At $x = {a}$ the two functions have different values. It is the slopes that are equal, not the heights.")), (n(v + p - q), "sign", ("Аль функц нь дээр байгааг шалгаарай.", "Check which of the two graphs is higher.")), (n(p - q), "arith", ("Энэ нь хоёр функцийн ялгавар $f(x) - g(x)$.", "That is the difference $f(x) - g(x)$ of the two functions."))],
             (f"Хоёр функц ижил хурдаар өөрчлөгдөх тул ялгавар нь тогтмол: $f(x) - g(x) = {p} {sg(-q)} = {p-q}$. $g({b}) = {v} {sg(q-p)} = {r}$.", f"The two functions change at the same rate, so their difference is constant: $f(x) - g(x) = {p} {sg(-q)} = {p-q}$. $g({b}) = {v} {sg(q-p)} = {r}$."),
             ("Хоёр графикийн хоорондох босоо зай өөрчлөгдөх үү?", "Does the vertical distance between the two graphs change?"), [f"Eq({v}-({r}), {p}-({q}))"])


AB = [("x^3 - 4x^2", "x^2|x - 4|", 0, 4, "x**3-4*x**2", 16), ("x^3 + 3x^2", "x^2|x + 3|", 0, -3, "x**3+3*x**2", 9), ("(x - 1)^2(x - 5)", "(x - 1)^2|x - 5|", 1, 5, "(x-1)**2*(x-5)", 16)]


@G.kind("explain", 3, [(0, ("Ариунаа", "Ariunaa")), (1, ("Төгөлдөр", "Tuguldur")), (2, ("Золбоо", "Zolboo"))])
def _(i, nm):
    f, g, z, r, s, k = AB[i]
    X = lambda *v: "$" + ",\\ ".join(f"x = {t}" for t in sorted(v)) + "$"
    e = sp.sympify(s, locals={"x": x})
    side = lambda t, d: sp.limit((sp.Abs(e.subs(x, t + h)) / h), h, 0, d)
    assert side(z, "+") == side(z, "-") == 0 and side(r, "+") == k == -side(r, "-")
    return P(f"$f(x) = |{f}|$. {nm[0]} «абсолют утгын доторх илэрхийлэл хоёр цэгт тэг болдог тул график тэр хоёр цэгт хоёуланд нь хугарна» гэжээ. Үнэндээ уламжлал зөвхөн нэг цэгт оршин байхгүй. Тэр $x$-ийг олоорой.", f"$f(x) = |{f}|$. {nm[1]} says, “The expression inside is zero at two points, so the graph has a corner at both.” In fact the derivative fails to exist at only one point. Find that $x$.",
             X(r), [(X(z), "example", (f"$x = {z}$ орчим график $x$ тэнхлэгт хүрээд буцна, доторх илэрхийллийн тэмдэг солигдохгүй. Налалт $0$.", f"Near $x = {z}$ the graph touches the $x$-axis and turns back, and the expression inside does not change sign. The slope is $0$.")), (X(z, r), "example", (f"$x = {z}$ дээр зүүн, баруун талын налалт хоёулаа $0$.", f"At $x = {z}$ the slopes from the left and from the right are both $0$.")), (("тийм цэг байхгүй", "there is no such point"), "example", (f"$x = {r}$ дээр доторх илэрхийллийн тэмдэг солигдоно.", f"At $x = {r}$ the expression inside changes sign."))],
             (f"$f(x) = {g}$. $x = {z}$ дээр хоёр талын налалт $0$ тул $f'({z}) = 0$. $x = {r}$ дээр зүүн талын налалт ${-k}$, баруун талынх ${k}$: хугарлын цэг.", f"$f(x) = {g}$. At $x = {z}$ both one-sided slopes are $0$, so $f'({z}) = 0$. At $x = {r}$ the slope is ${-k}$ from the left and ${k}$ from the right: a corner."),
             ("Доторх илэрхийллийг үржигдэхүүн болгон задалж, цэг бүрийн хоёр талд тэмдгийг нь хараарай.", "Factor the expression inside and look at its sign on both sides of each point."), [f"Eq(limit(Abs(({s}).subs(x, {z}+h))/h, h, 0, '+'), limit(Abs(({s}).subs(x, {z}+h))/h, h, 0, '-'))", f"Ne(limit(Abs(({s}).subs(x, {r}+h))/h, h, 0, '+'), limit(Abs(({s}).subs(x, {r}+h))/h, h, 0, '-'))"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Multi-step problems"),
         ("Уламжлалын хэд хэдэн санааг нэг бодлогод хослуулна.", "Combine several ideas about derivatives in one problem."),
         ("Тэгш хэм, параметр, график, загварыг уламжлалтай хослуулах.", "Combine derivatives with symmetry, a parameter, a graph and a model."),
         ("Мэдэгдэж байгаа зүйлээ $f'$-ийн тухай тэгшитгэл болгож бичээрэй.", "Turn what you know into an equation about $f'$."))


@H.kind("multi-step", 3, [(3, 0, -5, -1), (5, 0, 2, -1), (4, -1, -3, -2)])
def _(c, lo, m, g):
    hi = 2 * c - g
    r = -m
    assert hi == 2 * c - lo + 1 and g == lo - 1
    if lo == 0:
        ss = f"f'(0) + f'(1) + f'(2) + \\ldots + f'({hi})"
    else:
        ss = f"f'({lo}) + f'({lo+1}) + f'({lo+2}) + \\ldots + f'({hi})"
    chk = "+".join(f"({S(Q(m, g - c))}*({j}-{c}))" for j in range(lo, hi + 1))
    cub = "+".join(f"({S(Q(m, (g - c) ** 3))}*({j}-{c})**3)" for j in range(lo, hi + 1))
    return P(f"$f$ бүх цэгт уламжлалтай, график нь $x = {c}$ шулууны хувьд тэгш хэмтэй. $f'({g}) = {m}$ бол ${ss}$ нийлбэрийг олоорой.", f"$f$ has a derivative at every point, and its graph is symmetric about the line $x = {c}$. If $f'({g}) = {m}$, find the sum ${ss}$.",
             n(r), [(n(m), "sign", ("Тэгш хэмтэй цэгүүд дээр налалт эсрэг тэмдэгтэй байдаг.", "At points that mirror each other the slopes have opposite signs.")), (n(0), "off-by-one", (f"Бүх гишүүн хураагдахгүй. $f'({hi})$ хосгүй үлдэнэ.", f"Not everything cancels. $f'({hi})$ is left without a partner.")), (n((hi - lo + 1) * m), "arith", ("Бүх налалтыг тэнцүү гэж үзжээ.", "This takes all the slopes to be equal.")), (n(2 * r), "off-by-one")],
             (f"Тэгш хэмтэй хоёр цэг дээр налалтууд эсрэг: $f'({c} + t) = -f'({c} - t)$, мөн $f'({c}) = 0$. {end(f'x = {lo}', lo, 'abl')} $x = {2*c-lo}$ хүртэлх нийлбэр $0$. Үлдэх нь $f'({hi}) = -f'({g}) = {r}$.", f"At mirror points the slopes are opposite: $f'({c} + t) = -f'({c} - t)$, and $f'({c}) = 0$. The sum from $x = {lo}$ to $x = {2*c-lo}$ is $0$. What is left is $f'({hi}) = -f'({g}) = {r}$."),
             (f"$x = {c}$ шулуунаас ижил зайтай хоёр цэгийн налалтыг жишээрэй.", f"Compare the slopes at two points at the same distance from the line $x = {c}$."), [f"Eq({chk}, {r})", f"Eq({cub}, {r})"])



@H.kind("reverse", 3, [0, 1, 2])
def _(i):
    if i < 2:
        b, lo, hi = (3, -5, 10) if i == 0 else (-6, 0, 20)
        f = f"x^3 {term(b, 'x^2')} + kx"
        d = f"3x^2 {term(2*b, 'x')} + k"
        disc = lambda k: 4 * b * b - 12 * k
        cond = (f"${4*b*b} - 12k > 0$, $k < {b*b//3}$",) * 2
    else:
        lo, hi = -10, 10
        f, d = "x^3 + kx^2 + 12x", "3x^2 + 2kx + 12"
        disc = lambda k: 4 * k * k - 144
        cond = ("$4k^2 - 144 > 0$, $k < -6$ эсвэл $k > 6$", "$4k^2 - 144 > 0$, $k < -6$ or $k > 6$")
    ks = [k for k in range(lo, hi + 1) if disc(k) > 0]
    z = [k for k in range(lo, hi + 1) if disc(k) == 0]
    ze = tuple(w.join(f"$k = {k}$" for k in z) for w in (" ба ", " and "))
    none = [k for k in range(lo, hi + 1) if disc(k) < 0]
    s = "x**3+(%s)*x**2+k*x" % (3 if i == 0 else -6) if i < 2 else "x**3+k*x**2+12*x"
    X, K = sp.symbols("x k", real=True)
    e = sp.sympify(s, locals={"x": X, "k": K})
    assert all(len(sp.real_roots(sp.Poly(sp.diff(e, X).subs(K, k), X))) == 2 and len(set(sp.real_roots(sp.Poly(sp.diff(e, X).subs(K, k), X)))) == 2 for k in ks)
    r = len(ks)
    return P(f"$f(x) = {f}$, $k$ нь бүхэл тоо, ${lo} \\le k \\le {hi}$. $f$-ийн график яг хоёр цэгт хэвтээ шүргэгчтэй байх $k$-гийн утга хэд байгаа вэ?", f"$f(x) = {f}$, where $k$ is an integer and ${lo} \\le k \\le {hi}$. For how many values of $k$ does the graph of $f$ have a horizontal tangent at exactly two points?",
             n(r), [(n(r + len(z)), "off-by-one", (f"{ze[0]} үед дискриминант $0$ тул зөвхөн нэг цэг гарна.", f"At {ze[1]} the discriminant is $0$, so there is only one point.")), (n(len(none)), "sign", ("Хэвтээ шүргэгчгүй байх утгуудыг тоолжээ.", "These are the values with no horizontal tangent at all.")), (n(hi - lo + 1), "example", ("Бүх $k$-г тоолжээ. $f'(x) = 0$ тэгшитгэл үргэлж хоёр шийдтэй байдаггүй.", "Every $k$ was counted. The equation $f'(x) = 0$ does not always have two solutions.")), (n(r - 1), "off-by-one")],
             (f"$f'(x) = {d} = 0$ тэгшитгэл хоёр өөр шийдтэй байх ёстой: {cond[0]}. Ийм ${r}$ бүхэл тоо байна.", f"$f'(x) = {d} = 0$ must have two different solutions: {cond[1]}. There are ${r}$ such integers."),
             ("$f'(x) = 0$ квадрат тэгшитгэлийн дискриминантыг бичээрэй.", "Write the discriminant of the quadratic equation $f'(x) = 0$."), [f"{disc(k)} > 0" for k in (ks[0], ks[-1])] + [f"Eq({disc(z[-1])}, 0)", f"Eq({sum(1 for k in range(lo, hi+1) if disc(k) > 0)}, {r})"])


@H.kind("reverse", 3, [(-1, 0, 0), (-1, 3, 1), (1, 6, 5)])
def _(s, p, q):
    # f + s f' = x^2 + p x + q, f = x^2 + ax + b
    a = p - 2 * s
    b = q - s * a
    f = lambda u, v: f"$f(x) = {pl([1, u, v])}$"
    op = "+" if s > 0 else "-"
    lhs = f"(x^2 + ax + b) {op} (2x + a)"
    A1 = f"a {'+' if s > 0 else '-'} 2 = {p}"
    return P(f"$f(x) = x^2 + ax + b$ бөгөөд бүх $x$-д $f(x) {op} f'(x) = {pl([1, p, q])}$. $f(x)$-ийг олоорой.", f"$f(x) = x^2 + ax + b$, and for every $x$, $f(x) {op} f'(x) = {pl([1, p, q])}$. Find $f(x)$.",
             f(a, b), [(f(a, q), "arith", ("$f'(x)$-ийн сул гишүүн $a$-г тооцоогүй байна.", "The constant term $a$ of $f'(x)$ was left out.")), (f(-a, b), "sign", ("$a$-гийн тэмдгийг шалгаарай.", "Check the sign of $a$.")), (f(p + 2 * s, q + s * (p + 2 * s)), "sign", (f"Тэгшитгэлийг шийдэхдээ $f'(x)$-ийн тэмдгийг эсрэгээр авчээ.", "The term $f'(x)$ was used with the wrong sign when solving.")), (f(p, q), "arith", ("Энэ нь тэгшитгэлийн баруун тал.", "That is the right side of the equation."))],
             (f"${lhs} = {pl([1, p, q])}$. $x$-ийн коэффициент: ${A1}$, $a = {a}$. Сул гишүүн: $b {op} a = {q}$, $b = {b}$.", f"${lhs} = {pl([1, p, q])}$. The coefficient of $x$: ${A1}$, so $a = {a}$. The constant term: $b {op} a = {q}$, so $b = {b}$."),
             ("$f'(x)$-ийг $a$-гаар бичээд ижил зэрэгтэй гишүүдийн коэффициентийг жишээрэй.", "Write $f'(x)$ in terms of $a$ and compare the coefficients of equal powers."), [f"Eq(expand(x**2+({a})*x+({b}) + ({s})*diff(x**2+({a})*x+({b}), x)), x**2+({p})*x+({q}))"])


@H.kind("figure", 3, [(1, -1, Q(-1, 2), 2, 0), (2, -3, -1, 0, -3), (-1, 5, Q(1, 2), 2, 5)])
def _(m, b, k, c, a):
    u = Q(c - b) / (m - k)
    y = m * u + b
    r = 2 * u - a
    assert u.q == 1 and y.q == 1 and sp.integrate((m - k) * x + (b - c), (x, a, r)) == 0
    return P(f"Зурагт $f'$-ийн графикийг улбар шар шулуунаар, $g'$-ийн графикийг цэнхэр шулуунаар өгчээ. $f$ ба $g$-ийн графикууд $x = {a}$ дээр огтлолцоно. Тэд өөр ямар $x$ дээр огтлолцох вэ?", f"In the figure the orange line is the graph of $f'$ and the blue line is the graph of $g'$. The graphs of $f$ and $g$ meet at $x = {a}$. At what other $x$ do they meet?",
             f"$x = {r}$", [(f"$x = {u}$", "height-not-slope", (f"$x = {u}$ дээр $f'$, $g'$ хоёр тэнцүү. Энэ нь налалт тэнцүү гэсэн үг, өндөр тэнцүү биш.", f"At $x = {u}$ it is $f'$ and $g'$ that are equal. The slopes agree there, not the heights.")), (f"$x = {2*u+a if a else 2*u+2}$", "sign", (f"Хоёр огтлолцол {end(f'x = {u}', u, 'gen')} хоёр талд ижил зайтай байх ёстой.", f"The two meeting points must be at equal distances from $x = {u}$.")), (f"$x = {-r}$", "sign"), (f"$x = {u-a if u - a not in (u, r) else r+1}$", "arith")],
             (f"$d(x) = f(x) - g(x)$ нь квадрат функц, $d'(x) = f'(x) - g'(x)$ нь $x = {u}$ дээр $0$. Иймд $x = {u}$ нь $d$-ийн параболын тэгш хэмийн тэнхлэг. $d({a}) = 0$ тул $d({r}) = 0$.", f"$d(x) = f(x) - g(x)$ is a quadratic function, and $d'(x) = f'(x) - g'(x)$ is $0$ at $x = {u}$. So $x = {u}$ is the axis of symmetry of the parabola $d$. Since $d({a}) = 0$, also $d({r}) = 0$."),
             ("$f(x) - g(x)$ функцийн график ямар муруй вэ? Түүний хэвтээ шүргэгчтэй цэг хаана байна вэ?", "What kind of curve is the graph of $f(x) - g(x)$? Where is its tangent horizontal?"), [f"Eq(integrate(({S(m)}-({S(k)}))*x+({b}-({c})), (x, {a}, {r})), 0)", f"Eq({S(m)}*{u}+({b}), {S(k)}*{u}+({c}))"],
             fig=plane(x=G6, y=G6, points=[(0, b), (0, c)], **two(curve(lambda t: float(m) * t + b, G6, G6), curve(lambda t: float(k) * t + c, G6, G6))))


def road(p, q, L):
    """The road drawn with heights stretched, so that the slopes can be seen."""
    k = 5.0
    f = lambda t: float(p) * t + (float(q) - float(p)) * t * t / (2 * L)
    U = 10 / (1.7 * L)
    P_, o = {}, []
    pts_ = [(-0.35 * L, -0.35 * L * float(p))] + [(L * j / 24, f(L * j / 24)) for j in range(25)] + [(1.35 * L, f(L) + 0.35 * L * float(q))]
    for j, (u, v) in enumerate(pts_):
        P_[f"r{j}"] = (u * U, v * U * k)
    P_["A"], P_["B"] = P_["r1"], P_["r25"]
    o += [seg(f"r{j}", f"r{j+1}", color="accent") if 0 < j < 25 else seg(f"r{j}", f"r{j+1}") for j in range(26)]
    lo = min(v for _u, v in P_.values()) - 1.0
    P_.update(a=(0, lo), b=(L * U, lo), m=(L * U / 2, lo - 0.45))
    o += [seg("A", "a", dashed=True), seg("B", "b", dashed=True), seg("a", "b", arrows=1), note("m", f"{L}")]
    return tuple(geo_fig(P_, [*o[:-1], note("m", f"{L} {u}")], show=("A", "B"), height=170) for u in ("м", "m"))


@H.kind("modelling", 3, [("0.08", "-0.02", 100), ("0.08", "0.02", 40), ("-0.05", "0.03", 200)])
def _(p, q, L):
    p_, q_ = Q(p), Q(q)
    r = L * (p_ + q_) / 2
    up = r > 0
    U = lambda w: (f"${dec(w)}$ м", f"${dec(w)}$ m")
    a = (q_ - p_) / (2 * L)
    return P(f"Замын хоёр шулуун хэсгийг $AB$ нумаар холбоно. Нум нь $y = ax^2 + bx + c$ параболын хэсэг, $A$ дээр $x = 0$, $B$ дээр $x = {L}$ (метрээр). Зам хугаралгүй байхын тулд нумын налалт $A$ дээр ${p}$, $B$ дээр ${q}$ байх ёстой. $B$ цэг $A$ цэгээс хэдэн метрээр {'өндөр' if up else 'нам'} байх вэ? Зураг масштабгүй.", f"Two straight parts of a road are joined by the arc $AB$. The arc is part of the parabola $y = ax^2 + bx + c$, with $x = 0$ at $A$ and $x = {L}$ at $B$ (in metres). For a road with no corner the slope of the arc must be ${p}$ at $A$ and ${q}$ at $B$. By how many metres is $B$ {'higher' if up else 'lower'} than $A$? The figure is not to scale.",
             U(abs(r)), [(U(abs(2 * r)), "arith", ("Хоёр налалтын дундажийг авахын оронд нийлбэрийг нь авчээ.", "The sum of the two slopes was used instead of their mean.")), (U(abs(L * p_)), "average-not-point", ("Бүх нумыг $A$ дээрх налалттай гэж үзжээ. Налалт замын турш өөрчлөгдөнө.", "This gives the whole arc the slope it has at $A$. The slope changes along the way.")), (U(abs(L * q_)), "average-not-point", ("Бүх нумыг $B$ дээрх налалттай гэж үзжээ. Налалт замын турш өөрчлөгдөнө.", "This gives the whole arc the slope it has at $B$. The slope changes along the way.")), (U(abs(L * (p_ - q_) / 2)), "sign", ("Налалтуудыг нэмэхийн оронд хасжээ.", "The slopes were subtracted instead of added."))],
             (f"$y' = 2ax + b$. $x = 0$: $b = {p}$. $x = {L}$: ${2*L}a {'+' if p_ > 0 else '-'} {dec(abs(p_))} = {q}$, $a = {dec(a)}$. $y({L}) - y(0) = {L*L}a + {L}b = {dec(r)}$ м.", f"$y' = 2ax + b$. $x = 0$: $b = {p}$. $x = {L}$: ${2*L}a {'+' if p_ > 0 else '-'} {dec(abs(p_))} = {q}$, $a = {dec(a)}$. $y({L}) - y(0) = {L*L}a + {L}b = {dec(r)}$ m."),
             ("$y'$-ийг бичээд хоёр захын налалтаас $a$, $b$-г олоорой. $c$ хэрэггүй.", "Write $y'$ and find $a$ and $b$ from the slopes at the two ends. You do not need $c$."), [f"Eq({S(a)}*{L}**2+{S(p_)}*{L}, {S(r)})", f"Eq(diff({S(a)}*x**2+{S(p_)}*x, x).subs(x, {L}), {S(q_)})"], fig=road(p_, q_, L))


SW = [("x + \\sin x", lambda t: t + math.sin(t), 10, "1 + \\cos x", "\\cos x = -1", "\\pi,\\ 3\\pi,\\ 5\\pi,\\ \\ldots", "x+sin(x)"), ("x - \\cos x", lambda t: t - math.cos(t), 12, "1 + \\sin x", "\\sin x = -1", "\\frac{3\\pi}{2},\\ \\frac{7\\pi}{2},\\ \\ldots", "x-cos(x)"), ("x + \\cos x", lambda t: t + math.cos(t), 20, "1 - \\sin x", "\\sin x = 1", "\\frac{\\pi}{2},\\ \\frac{5\\pi}{2},\\ \\ldots", "x+cos(x)")]


@H.kind("figure", 3, [0, 1, 2])
def _(i):
    f, g, N, d, eq, sol, s = SW[i]
    d1 = sp.lambdify(x, sp.diff(sp.sympify(s, locals={"x": x}), x), "math")
    r = sum(1 for j in range(1, 2 * N) if abs(d1(j * math.pi / 2)) < 1e-9)
    assert r == N // 2
    return P(f"Зурагт $f(x) = {f}$ функцийн графикийн эхний хэсгийг өгчээ. $0 < x < {N}\\pi$ завсарт график хэдэн цэгт хэвтээ шүргэгчтэй вэ?", f"The figure shows the first part of the graph of $f(x) = {f}$. At how many points with $0 < x < {N}\\pi$ does the graph have a horizontal tangent?",
             n(r), [(n(N), "arith", ("Үе бүрд хоёр цэг тоолжээ. $f'(x) = 0$ нь нэг үед ганц шийдтэй.", "Two points were counted in each period. In one period $f'(x) = 0$ has a single solution.")), (n(r + 1), "off-by-one"), (n(0), "example", ("График бүхэлдээ өсдөг ч зарим цэгт налалт нь агшин зуур $0$ болно.", "The graph rises as a whole, but at some points its slope is $0$ for an instant.")), (n(r - 1), "off-by-one")],
             (f"$f'(x) = {d} = 0$, ${eq}$. Шийдүүд $x = {sol}$, $2\\pi$ үе бүрд нэг. ${N}\\pi$ урттай завсарт ${r}$ үе багтана, ${r}$ цэг.", f"$f'(x) = {d} = 0$, ${eq}$. The solutions are $x = {sol}$, one in each period of $2\\pi$. The interval of length ${N}\\pi$ holds ${r}$ periods, so ${r}$ points."),
             ("$f'(x) = 0$ тэгшитгэл нэг үед хэдэн шийдтэй вэ?", "How many solutions does $f'(x) = 0$ have in one period?"), [f"Eq(Sum(1, (k, 1, {N}//2)).doit(), {r})", f"Eq(diff({s}, x).subs(x, {['pi', '3*pi/2', 'pi/2'][i]}), 0)", f"Eq(diff({s}, x).subs(x, {['pi', '3*pi/2', 'pi/2'][i]}+pi), 2)"], fig=gf([g], 0, 4, Q(1, 2), (-2, 14), ys=2, every=2))


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Санаагаа өөрөө олох бодлого.", "Problems where you have to find the idea."),
          ("Уламжлалыг танихад хэцүү хэлбэрт нь олж, хэрэглэх.", "Find and use a derivative where it is hard to recognise."),
          ("Хязгаар, тэнцэтгэл биш, коэффициентүүдийн нийлбэрт уламжлал нуугдсан эсэхийг хараарай.", "Look for a derivative hidden in a limit, an inequality or a sum of coefficients."))
NL = [("\\left(2 + \\frac{1}{n}\\right)^3 - \\left(2 - \\frac{2}{n}\\right)^3", "x^3", "3x^2", 2, 1, 2, 12, "x**3", "(2+h)**3-(2-2*h)**3"), ("\\sqrt{9 + \\frac{5}{n}} - \\sqrt{9 - \\frac{1}{n}}", "\\sqrt{x}", "\\frac{1}{2\\sqrt{x}}", 9, 5, 1, Q(1, 6), "sqrt(x)", "sqrt(9+5*h)-sqrt(9-h)"), ("e^{\\frac{4}{n}} - e^{-\\frac{1}{n}}", "e^x", "e^x", 0, 4, 1, 1, "exp(x)", "exp(4*h)-exp(-h)")]


@X_.kind("multi-step", 5, [0, 1, 2])
def _(i):
    b, f, d, a, p, q, v, s, hs = NL[i]
    r = (p + q) * v
    t = lambda c: "" if c == 1 else str(c)
    assert Q(r).q == 1
    br_n = f"n\\left({b}\\right)"
    return P(f"$n$ натурал тоо. ${lm('\\infty', br_n, 'n')}$ хязгаарыг олоорой.", f"Here $n$ is a natural number. Find ${lm('\\infty', br_n, 'n')}$.",
             n(r), [(n((p - q) * v), "sign", ("Хоёр дахь алхам сөрөг тул хасахад нэмэгдэнэ.", "The second step is negative, so subtracting it adds.")), (n(0), "zero-form", ("Хаалт $0$ руу ойртох ч $n$ хязгааргүй өснө. Үржвэрийг хамтад нь авч үзнэ.", "The bracket goes to $0$, but $n$ grows without bound. The product has to be looked at as a whole.")), (n(v), "arith", (f"Энэ нь $f(x) = {f}$ функцийн $x = {a}$ дээрх уламжлал. Алхмуудын уртыг тооцоогүй байна.", f"That is the derivative of $f(x) = {f}$ at $x = {a}$. The sizes of the steps were not used.")), (n(-r), "sign"), (n(r + v), "arith")],
             (f"$h = \\frac{{1}}{{n}} \\to 0$, $f(x) = {f}$ гэе. $\\frac{{f({a} + {t(p)}h) - f({a})}}{{h}} \\to {t(p)}f'({a})$, $\\frac{{f({a}) - f({a} - {t(q)}h)}}{{h}} \\to {t(q)}f'({a})$. Нийлбэр ${p+q}f'({a}) = {p+q} \\cdot {rat(v)} = {rat(r)}$.", f"Let $h = \\frac{{1}}{{n}} \\to 0$ and $f(x) = {f}$. $\\frac{{f({a} + {t(p)}h) - f({a})}}{{h}} \\to {t(p)}f'({a})$ and $\\frac{{f({a}) - f({a} - {t(q)}h)}}{{h}} \\to {t(q)}f'({a})$. The sum is ${p+q}f'({a}) = {p+q} \\cdot {rat(v)} = {rat(r)}$."),
             (f"$\\frac{{1}}{{n}}$-ийг $h$ гэж тэмдэглээд, хаалтан дотор {end(f'f({a})', a, 'acc')} нэг удаа хасаж, нэг удаа нэмээрэй.", f"Call $\\frac{{1}}{{n}}$ by the name $h$. Inside the bracket subtract $f({a})$ once and add it once."), [f"Eq(limit(({hs})/h, h, 0), {S(r)})"])


@X_.kind("multi-step", 4, [(3, 4, 1, 5), (5, 12, -3, 13), (8, 6, -5, 10)])
def _(a, b, c, R_):
    r = R_ + c
    f = f"{a}\\sin x + {b}\\cos x {term(c, 'x')}"
    assert abs(max(a * math.cos(j / 5000) - b * math.sin(j / 5000) + c for j in range(31416)) - r) < 1e-5
    return P(f"$f(x) = {f}$ функцийн графикийн шүргэгчийн налалт хамгийн ихдээ хэд байх вэ?", f"What is the greatest possible slope of a tangent to the graph of $f(x) = {f}$?",
             n(r), [(n(a + b + c), "arith", ("$\\cos x$ ба $-\\sin x$ хоёр нэг цэгт зэрэг $1$ болж чадахгүй.", "$\\cos x$ and $-\\sin x$ cannot both be $1$ at the same point.")), (n(a + c), "arith", ("Энэ нь зөвхөн $x = 0$ дээрх налалт.", "That is only the slope at $x = 0$.")), (n(R_), "arith", (f"${co(c, 'x')}$ гишүүний уламжлалыг орхижээ.", f"The derivative of the term ${co(c, 'x')}$ was left out.")), (n(b + c), "arith")],
             (f"$f'(x) = {a}\\cos x - {b}\\sin x {sg(c)}$. ${a}\\cos x - {b}\\sin x = {R_}\\cos(x + \\alpha)$ тул хамгийн ихдээ $\\sqrt{{{a}^2 + {b}^2}} = {R_}$. Хамгийн их налалт ${R_} {sg(c)} = {r}$.", f"$f'(x) = {a}\\cos x - {b}\\sin x {sg(c)}$. Since ${a}\\cos x - {b}\\sin x = {R_}\\cos(x + \\alpha)$, it is at most $\\sqrt{{{a}^2 + {b}^2}} = {R_}$. The greatest slope is ${R_} {sg(c)} = {r}$."),
             ("Уламжлалыг олоод, синус ба косинусын нийлбэрийг нэг косинус болгож бичээрэй.", "Differentiate, then write the sum of the sine and the cosine as a single cosine."), [f"Eq(sqrt({a}**2+{b}**2)+({c}), {r})", f"Eq({a}*Rational({a},{R_})+{b}*Rational({b},{R_})+({c}), {r})"])


@X_.kind("reverse", 4, [(-4, -5, 10), (6, 0, 20), (-2, -10, 10)])
def _(b, lo, hi):
    k0 = b * b // 4
    r = hi - k0 + 1
    v = -b // 2
    return P(f"$f(x) = |x^2 {term(b, 'x')} + k|$, $k$ нь бүхэл тоо, ${lo} \\le k \\le {hi}$. $f$ бүх $x$ дээр уламжлалтай байх $k$-гийн утга хэд байгаа вэ?", f"$f(x) = |x^2 {term(b, 'x')} + k|$, where $k$ is an integer and ${lo} \\le k \\le {hi}$. For how many values of $k$ does $f$ have a derivative at every $x$?",
             n(r), [(n(r - 1), "off-by-one", (f"$k = {k0}$ утгыг орхижээ. Тэр үед $f(x) = (x {sg(-v)})^2$, хугарал байхгүй.", f"The value $k = {k0}$ was left out. Then $f(x) = (x {sg(-v)})^2$, which has no corner.")), (n(k0 - lo), "sign", ("Хугарлын цэгтэй байх утгуудыг тоолжээ.", "These are the values for which the graph has corners.")), (n(hi - lo + 1), "example", ("Бүх $k$-г тоолжээ. Парабол $x$ тэнхлэгийг огтолбол абсолют утга хугарал үүсгэнэ.", "Every $k$ was counted. If the parabola crosses the $x$-axis, the absolute value makes corners.")), (n(r + 1), "off-by-one")],
             (f"Парабол $x$ тэнхлэгийг хоёр цэгт огтолбол тэнд хугарал үүснэ. Огтлохгүй эсвэл зөвхөн шүргэх нөхцөл: ${b*b} - 4k \\le 0$, $k \\ge {k0}$. $k = {k0}$-{W(k0, 'abl').rsplit('-', 1)[1]} ${hi}$ хүртэл ${r}$ утга байна.", f"If the parabola crosses the $x$-axis at two points, corners appear there. It does not cross, or only touches, when ${b*b} - 4k \\le 0$, $k \\ge {k0}$. From $k = {k0}$ to ${hi}$ there are ${r}$ values."),
             ("Абсолют утгын доторх параболын тэмдэг солигдож байвал юу болох вэ? Зөвхөн хүрээд буцвал яах вэ?", "What happens if the parabola inside changes sign? And if it only touches zero?"), [f"Eq({b}**2-4*{k0}, 0)" if b > 0 else f"Eq(({b})**2-4*{k0}, 0)", f"Eq({hi}-{k0}+1, {r})", f"Eq(diff(x**2+({b})*x+{k0}, x).subs(x, {v}), 0)", f"({b})**2-4*({k0}-1) > 0"])


@X_.kind("figure", 5, [(1, 2, 1), (2, 1, -1), (-1, 0, 2)])
def _(c, v, m):
    U = [1, m - 2 * c, c * c - m * c + v]
    L_ = [-1, m + 2 * c, -c * c - m * c + v]
    ev = lambda p, t: p[0] * t * t + p[1] * t + p[2]
    assert ev(U, c) == ev(L_, c) == v and all(ev(U, t) > ev(L_, t) for t in range(-9, 10) if t != c)
    s = lambda p: f"({p[0]})*x**2+({p[1]})*x+({p[2]})"
    t = f"h" if m == 1 else ("-h" if m == -1 else f"{m}h")
    f = lambda p: curve(lambda z: ev(p, z), G6, G6, 200)
    lt = "-x^2" + ("" if not L_[1] else f" {term(L_[1], 'x')}") + ("" if not L_[2] else f" {sg(L_[2])}")
    return P(f"$f$-ийн томьёо мэдэгдэхгүй, гэхдээ бүх $x$-д ${lt} \\le f(x) \\le {pl(U)}$. Зурагт хоёр захын муруйг өгчээ. {dr(c, 'acc')} олоорой.", f"The formula of $f$ is not known, but ${lt} \\le f(x) \\le {pl(U)}$ for every $x$. The figure shows the two outer curves. Find $f'({c})$.",
             n(m), [(n(v) if v != m else n(v + 2), "height-not-slope", (f"Энэ нь $f({c})$ утга, налалт биш.", f"That is the value $f({c})$, not the slope.")), (("олох боломжгүй", "it cannot be found"), "example", (f"$x = {c}$ дээр $f$ хоёр муруйн хооронд шахагдана. Тэнд утга, налалт нь хоёулаа тодорхой.", f"At $x = {c}$ the function is squeezed between the two curves. There both its value and its slope are fixed.")), (n(-m), "sign"), (n(m - 2 * c if m - 2 * c not in (m, v, -m) else m + 2 * c + 1), "arith", ("Аль нэг муруйн $x = 0$ дээрх налалтыг авчээ.", "This is the slope of one of the curves at $x = 0$.") if m - 2 * c not in (m, v, -m) else WHY["arith"])],
             (f"Хоёр муруй $x = {c}$ дээр {pr(c, v)} цэгт нийлнэ, тиймээс $f({c}) = {v}$. $x = {c} + h$ үед ${(str(v) + (' + ' if m > 0 else ' - ') if v else '' if m > 0 else '-') + t.lstrip('-')} - h^2 \\le f({c} + h) \\le {(str(v) + (' + ' if m > 0 else ' - ') if v else '' if m > 0 else '-') + t.lstrip('-')} + h^2$. Иймд ялгаврын харьцаа ${m} - |h|$ ба ${m} + |h|$-ийн хооронд байж, ${m}$ руу ойртоно.", f"The two curves meet at {pr(c, v)}, so $f({c}) = {v}$. For $x = {c} + h$, ${(str(v) + (' + ' if m > 0 else ' - ') if v else '' if m > 0 else '-') + t.lstrip('-')} - h^2 \\le f({c} + h) \\le {(str(v) + (' + ' if m > 0 else ' - ') if v else '' if m > 0 else '-') + t.lstrip('-')} + h^2$. So the difference quotient lies between ${m} - |h|$ and ${m} + |h|$ and approaches ${m}$."),
             (f"Хоёр муруй хаана нийлж байна вэ? Тэнд тэдний налалтыг жишээрэй.", "Where do the two curves meet? Compare their slopes there."), [f"Eq(diff({s(U)}, x).subs(x, {c}), {m})", f"Eq(diff({s(L_)}, x).subs(x, {c}), {m})", f"Eq(({s(U)}).subs(x, {c}), ({s(L_)}).subs(x, {c}))"], fig=plane(x=G6, y=G6, **two(f(U), f(L_))))


@X_.kind("multi-step", 4, [(1, 3, 4, -3), (2, 1, 6, 13), (-1, 6, 1, -4)])
def _(p, v, u, w):
    m = Q(w - v, u - p)
    up = m > 0
    ex = {1: "4a + 3b + 2c + d", 2: "32a + 12b + 4c + d", -1: "-4a + 3b - 2c + d"}[p]
    es = {1: "4*a+3*b+2*c+d", 2: "32*a+12*b+4*c+d", -1: "-4*a+3*b-2*c+d"}[p]
    return P(f"$f(x) = ax^4 + bx^3 + cx^2 + dx + e$, $f({p}) = {v}$. $f$-ийн графикийн $x = {p}$ дээрх шүргэгч {pr(u, w)} цэгийг дайрна. ${ex}$ илэрхийллийн утгыг олоорой.", f"$f(x) = ax^4 + bx^3 + cx^2 + dx + e$ and $f({p}) = {v}$. The tangent to the graph of $f$ at $x = {p}$ passes through the point {pr(u, w)}. Find the value of ${ex}$.",
             n(m), [(n(v), "height-not-slope", (f"Энэ нь $f({p})$ утга. Асуусан илэрхийлэлд $e$ байхгүй, коэффициентүүд нь ч өөр.", f"That is the value $f({p})$. The expression asked for has no $e$, and its coefficients are different.")), (("олох боломжгүй", "it cannot be found"), "example", ("$a$, $b$, $c$, $d$-г тус бүрд нь олох боломжгүй ч асуусан илэрхийллийн утга тодорхой.", "$a$, $b$, $c$, $d$ cannot be found one by one, but the value of this expression is fixed.")), (n(-m), "sign", (f"Шүргэгч {'өсөж' if up else 'буурч'} байна. Тэмдгийг шалгаарай.", f"The tangent is {'rising' if up else 'falling'}. Check the sign.")), (n(1 / m), "arith")],
             (f"$f'(x) = 4ax^3 + 3bx^2 + 2cx + d$ тул ${ex} = f'({p})$. Энэ нь {pr(p, v)}, {pr(u, w)} цэгүүдийг дайрсан шүргэгчийн налалт: $\\frac{{{w} {sg(-v)}}}{{{u} {sg(-p)}}} = {rat(m)}$.", f"$f'(x) = 4ax^3 + 3bx^2 + 2cx + d$, so ${ex} = f'({p})$. This is the slope of the tangent, which passes through {pr(p, v)} and {pr(u, w)}: $\\frac{{{w} {sg(-v)}}}{{{u} {sg(-p)}}} = {rat(m)}$."),
             (f"$f'(x)$-ийг бичээд $x = {p}$ гэж орлуулаарай.", f"Write down $f'(x)$ and put in $x = {p}$."), [f"Eq(expand(diff(a*x**4+b*x**3+c*x**2+d*x+e, x).subs(x, {p}) - ({es})), 0)", f"Eq(Rational({w - v}, {u - p}), {S(m)})"])


PARTS = [A, B, C, D, E, F_, G, H, X_]
