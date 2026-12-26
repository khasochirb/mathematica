# -*- coding: utf-8 -*-
"""Precalculus · Unit 7 · Trig graphs and equations.

Skill: use the numbers of a wave (amplitude, midline, period, phase) in both directions, use the basic
identities sin^2 + cos^2 = 1 and tan = sin/cos, find every solution on a named interval, and join a wave with
the other families of the course: a parabola, a root, a logarithm, an exponential, a fraction, an inverse.
What goes wrong: a half period taken for a whole one, the partner solution lost, the period added after
dividing instead of before, a factor of zero divided away, a root taken without its sign, the range of
the inner wave forgotten in a composition.
Can do it: say from a picture how the number of solutions changes with a parameter, rebuild a wave from
what is seen of it, and solve an equation in which a wave meets another kind of function.
Sum and double-angle formulas are not taught in this course, so no problem needs them.
"""
import math
import re

import sympy as sp

from bank_kit import WHY, F, Part, Q, W, note, rat, seg, sg, table
from bank_kit import P as _P
from graph_kit import gf

UNIT, PREFIX = "trigonometric-graphs-and-equations", "pcl-tg"
TITLE = ("Тригонометр функцийн график ба тэгшитгэл", "Trig Graphs & Equations")
BLURB = ("Синусын долгион, амплитуд, үе ба шилжилт, үндсэн адилтгалууд, завсар дахь тригонометр тэгшитгэл, долгион ба бусад функц.",
         "Sine waves, amplitude, period and shifts, the basic identities, trig equations on an interval, and waves joined with other functions.")
MASTERY = {
    "skill": ("Долгионы тоонуудыг график, томьёо, хүснэгт, өгүүлбэрийн аль нэгээс нь нөгөөд нь шилжүүлж, завсар дахь бүх шийдийг олно.",
              "Carry the numbers of a wave between graph, formula, table and story, and find every solution on an interval."),
    "mistakes": [
        ("Оргилоос хотгор хүртэлх зайг бүтэн үе гэж авах.", "Taking the distance from a peak to a trough as a whole period."),
        ("Нэг өндөрт хүрэх хоёр дахь шийдийг мартах.", "Forgetting the second solution at the same height."),
        ("Үеийг өнцгийн үржүүлэгчид хуваахаас өмнө биш, дараа нь нэмэх.", "Adding the period after dividing by the factor of the angle, not before."),
        ("Тэг байж болох илэрхийлэлд хуваах.", "Dividing by an expression that can be zero."),
        ("Дотор талын долгион $-1$-ээс $1$ хүртэл л утга авдгийг мартах.", "Forgetting that the wave inside takes only values from $-1$ to $1$."),
    ],
    "canDo": ("Параметр өөрчлөгдөхөд шийдийн тоо хэрхэн өөрчлөгдөхийг графикаас хэлж, долгион өөр төрлийн функцтэй нийлсэн тэгшитгэлийг бодно.",
              "Tell from a graph how the number of solutions changes with a parameter, and solve equations in which a wave meets another kind of function."),
}
WHY.update({
    "half-period": ("Үеийн хагасыг бүтэн үе гэж авчээ.", "Half of the period was taken for the whole."),
    "lost": ("Зарим шийд дутуу байна. Нэг өндөрт долгион ихэвчлэн хоёр удаа хүрдэг.", "Some solutions are missing. The wave usually reaches a height twice in one turn."),
    "extra": ("Энд тэгшитгэлийг хангахгүй утга орсон байна. Утга бүрийг орлуулж шалгаарай.", "This contains a value that does not satisfy the equation. Substitute every value."),
    "ends": ("Завсрын төгсгөлийн цэгүүдийг дахин шалгаарай.", "Check the end points of the interval again."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
})
PI = sp.pi
r2, r3 = sp.sqrt(2), sp.sqrt(3)


# --- helpers ----------------------------------------------------------------
def tg(x, k):
    """~ stands for the tangent: tg in Mongolian, tan in English (the lessons do the same)."""
    if isinstance(x, tuple):
        return tg(x[k], k)
    n = ("tg", "tan")[k]
    x = x.replace("~^", "\\text{%s}^" % n)
    return re.sub(r"([\da-z}])~", r"\1\\,~", x).replace("~", "\\text{%s}\\," % n)


def P(mn, en, ans, wrong, why, hint, check, fig=None):
    """The kit's P with ~ for the tangent in every text."""
    both = lambda t: (tg(t, 0), tg(t, 1))
    return _P(tg(mn, 0), tg(en, 1), both(ans), [(both(w[0]), w[1], *map(both, w[2:])) for w in wrong], both(why), both(hint), check, fig)


def L(v):
    """A sympy value in LaTeX."""
    t = sp.latex(sp.nsimplify(sp.sympify(v))).replace(" \\pi", "\\pi").replace(" \\sqrt", "\\sqrt")
    return "-" + t[2:] if t.startswith("- ") else t


def m(v):
    return f"${L(v)}$"


def ss(v):
    return f"({sp.sstr(sp.sympify(v))})"


def xs(vs, name="x"):
    """All solutions: $x = a,\\ b$. vs are multiples of pi."""
    return f"${name} = " + ",\\ ".join(L(Q(v) * PI) for v in vs) + "$"


def iq(a, b, l="\\le", r="\\le", x="x"):
    return f"${L(a)} {l} {x} {r} {L(b)}$"


def pr(x, y):
    t = f"{L(x)},\\ {L(y)}"
    return f"$\\left({t}\\right)$" if "frac" in t else f"$({t})$"


def T(i):
    """sin t, cos t, tan t for a multiple of pi, exact."""
    return sp.sin(i * PI), sp.cos(i * PI), sp.tan(i * PI)


def sols(f, lo, hi, vs, hi_in=False, undefined=None):
    """Numeric proof that vs (multiples of pi) are ALL the solutions of f(x) = 0 on [lo pi, hi pi)."""
    n, a, b = 20000, float(lo) * math.pi, float(hi) * math.pi
    found = []

    def g(x):
        try:
            v = f(x)
            return v if abs(v) < 1e6 else None
        except (ValueError, ZeroDivisionError):
            return None
    step = (b - a) / n
    val = [g(a + (i + .37) * step) for i in range(-1, n + 1)]
    for i in range(1, len(val) - 1):
        p, q, s = val[i - 1], val[i], val[i + 1]
        if None in (p, q, s):
            continue
        x = a + (i - 1 + .37) * step
        if q * s < 0 and abs(q) < .5 and abs(s) < .5 or abs(q) <= abs(p) and abs(q) <= abs(s) and abs(q) < 1e-5:
            found.append(x)
    want = [float(v) * math.pi for v in vs]
    for w in want:
        v = g(w)
        assert v is not None and abs(v) < 1e-9, ("not a solution", w / math.pi)
        assert a - 1e-9 <= w <= b + 1e-9
    for x in found:
        end = abs(x - b) < 4 * step and not hi_in or abs(x - a) < 4 * step
        assert end or any(abs(x - w) < 4 * step for w in want), ("missed", x / math.pi)


def rng(f, lo, hi, a, b, n=20000):
    """Numeric proof that f runs from a to b on [lo, hi]."""
    v = [f(lo + (hi - lo) * i / n) for i in range(n + 1)]
    assert abs(min(v) - float(a)) < 1e-5 and abs(max(v) - float(b)) < 1e-5, (min(v), max(v), a, b)


def where(test, lo, hi, ok, n=4001):
    """The condition `test` holds exactly where `ok` says it does on the interval (sample points off the ends)."""
    for i in range(n):
        x = lo + (hi - lo) * (i + .43) / n
        assert bool(test(x)) == bool(ok(x)), x


def G(fs, lo, hi, step, y, *a, lab=(), h=5.2, pi=True, **kw):
    """gf with words in the drawing: lab = [(x in axis units, y, text)]."""
    fig = gf(fs, lo, hi, step, y, *a, h=h, pi=pi, **kw)
    lo, hi = float(lo), float(hi)
    for i, (px, py, t) in enumerate(lab):
        k = f"lab{i}"
        fig["geo"]["points"].append({"id": k, "x": round((px - lo) / (hi - lo) * 10, 4), "y": round((py - y[0]) / (y[1] - y[0]) * h, 4)})
        fig["geo"]["hidePoints"].append(k)
        fig["geo"]["objects"].append(note(k, t))
    return fig


def two(p, q):
    """Join two (mn, en) pairs of sentences."""
    return (p[0] + q[0], p[1] + q[1])


def both(f):
    """A figure drawn once with Mongolian and once with English words: f(k)."""
    return (f(0), f(1))


AL, SO, NE = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Долгион юу хэлж байна вэ", "What a wave tells"),
         ("Долгионы нэг хэсгийг мэдвэл үлдсэнийг нь тэгш хэмээр гүйцээнэ.", "A piece of a wave gives the rest by symmetry."),
         ("Долгионы зарим утгаас дундаж шугам, амплитуд, үе, бусад утгыг нь олох.", "Find the midline, amplitude, period and other values of a wave from a few of its values."),
         ("Оргил ба хотгор дундаж шугамаас ижил зайд байна. Хагас үеийн зайтай хоёр цэг дундаж шугамын хоёр талд ижил зайд байна.", "Peaks and troughs are equally far from the midline. Two points half a period apart lie equally far on opposite sides of the midline."))


@A.kind("direct", 1, [(1, 7, 2), (-5, 3, 3), (2, 10, Q(1, 2))])
def _(lo, hi, k):
    d, a = Q(lo + hi, 2), Q(hi - lo, 2)
    n = a * k
    mk = f"${k}$ дахин ихэсгэв" if k > 1 else "$2$ дахин багасгав"
    ek = f"made ${k}$ times as large" if k > 1 else "made $2$ times smaller"
    y = lambda p, q: f"${rat(p)} \\le y \\le {rat(q)}$"
    return P(f"$y = a\\sin bx + d$ функцийн утгын муж ${lo} \\le y \\le {hi}$. Томьёонд зөвхөн $a$-г {mk}. Шинэ утгын мужийг давхар тэнцэтгэл бишээр бичээрэй.",
             f"The range of $y = a\\sin bx + d$ is ${lo} \\le y \\le {hi}$. In the formula only $a$ is {ek}. Write the new range as a double inequality.",
             y(d - n, d + n),
             [(y(min(lo * k, hi * k), max(lo * k, hi * k)), "arith", ("Хоёр хязгаарыг $a$-тай адил өөрчилжээ. Ингэвэл $d$ бас өөрчлөгдөнө.", "Both limits were changed in the same way as $a$. That would change $d$ as well.")),
              (y(lo, lo + 2 * n), "arith", ("Дундаж шугам хөдөлжээ. $d$ хэвээр тул долгион дээш ч, доош ч ижил хэмжээгээр өөрчлөгдөнө.", "The midline has moved. $d$ stays, so the wave changes equally upwards and downwards.")),
              (y(-n, n), "arith", ("Дундаж шугамыг $0$ гэж үзжээ.", "The midline was taken as $0$."))],
             (f"Дундаж шугам $d = \\frac{{{lo} + {hi}}}{{2}} = {rat(d)}$ хэвээр, амплитуд ${rat(a)}$ байснаа ${rat(n)}$ болно. Утгын муж ${rat(d)} - {rat(n)}$-ээс ${rat(d)} + {rat(n)}$ хүртэл.".replace(f"${rat(d)} - {rat(n)}$-ээс", f"${rat(d-n)}$ ба").replace(f"${rat(d)} + {rat(n)}$ хүртэл", f"${rat(d+n)}$ хоёрын хооронд байна"),
              f"The midline $d = \\frac{{{lo} + {hi}}}{{2}} = {rat(d)}$ stays and the amplitude ${rat(a)}$ becomes ${rat(n)}$. The range lies between ${rat(d-n)}$ and ${rat(d+n)}$."),
             ("Эхлээд дундаж шугам ба амплитудыг олоорой.", "Find the midline and the amplitude first."),
             [f"Eq(({lo}+{hi})/2-({hi}-({lo}))/2*{ss(k)}, {ss(d-n)})", f"Eq(({lo}+{hi})/2+({hi}-({lo}))/2*{ss(k)}, {ss(d+n)})"])


A2 = [("f(x) = a\\sin x + d", "a > 0", "0 \\le x \\le \\pi", 9, 4, 4, 5, "sin", (0, 1), ("Энэ завсарт $\\sin x$ нь $0$-ээс $1$ хүртэл утга авна", "Here $\\sin x$ takes the values from $0$ to $1$")),
      ("f(x) = a\\sin x + d", "a < 0", "0 \\le x \\le \\pi", 3, -4, 3, -7, "sin", (0, 1), ("Энэ завсарт $\\sin x$ нь $0$-ээс $1$ хүртэл утга авна", "Here $\\sin x$ takes the values from $0$ to $1$")),
      ("f(x) = a\\cos x + d", "a > 0", "0 \\le x \\le \\frac{\\pi}{2}", 8, 5, 5, 3, "cos", (0, Q(1, 2)), ("Энэ завсарт $\\cos x$ нь $1$-ээс $0$ хүртэл буурна", "Here $\\cos x$ falls from $1$ to $0$"))]


@A.kind("reverse", 2, [0, 1, 2])
def _(i):
    e, sa, iv, M, mm, d, a, f, w, why = A2[i]
    g = lambda x: a * getattr(math, f)(x) + d
    rng(g, 0, float(w[1]) * math.pi, mm, M)
    rng(g, 0, 7, d - abs(a), d + abs(a))
    y = lambda p, q: f"${p} \\le y \\le {q}$"
    s = abs(a)
    return P(f"${e}$, ${sa}$. ${iv}$ үед энэ функцийн хамгийн их утга ${M}$, хамгийн бага утга ${mm}$. $x$ дурын бодит тоо байх үеийн утгын мужийг $y$-ийн давхар тэнцэтгэл бишээр бичээрэй.",
             f"${e}$ with ${sa}$. For ${iv}$ the greatest value of this function is ${M}$ and the least is ${mm}$. Write its range over all real $x$ as a double inequality in $y$.",
             y(d - s, d + s),
             [(y(mm, M), "arith", ("Энэ нь зөвхөн өгсөн завсар дахь утгууд. Долгион цааш үргэлжилнэ.", "Those are only the values on the given interval. The wave goes on.")),
              (y(M, M + s) if a > 0 else y(mm - s, mm), "arith", ("Дундаж шугам хаана байгааг шалгаарай. Синус эсвэл косинус $0$ байх үед функц $d$-тэй тэнцүү.", "Check where the midline is. When the sine or cosine is $0$, the function equals $d$.")),
              (y(mm - s, M + s), "arith", ("Амплитудыг хоёр талд нь нэмж хасжээ. Нэг тал нь аль хэдийн өгөгдсөн.", "The amplitude was added on both sides. One side is already known."))],
             (f"{why[0]}. Тиймээс дундаж шугам $d = {d}$, амплитуд ${M} - {'(' if mm < 0 else ''}{mm}{')' if mm < 0 else ''} = {s}$. Бүтэн долгион ${d-s}$ ба ${d+s}$ хоёрын хооронд хэлбэлзэнэ.",
              f"{why[1]}. So the midline is $d = {d}$ and the amplitude is ${M} - {'(' if mm < 0 else ''}{mm}{')' if mm < 0 else ''} = {s}$. The whole wave swings between ${d-s}$ and ${d+s}$."),
             ("Өгсөн завсарт долгионы аль хэсэг багтахыг зураарай.", "Sketch the part of the wave that lies in the given interval."),
             [f"Eq({a}*{f}(0)+{d}, {M if f == 'cos' else d})", f"Eq({a}*{f}(pi/2)+{d}, {d if f == 'cos' else a+d})", f"Eq({d}-Abs({a}), {d-s})", f"Eq({d}+Abs({a}), {d+s})"])


@A.kind("reverse", 2, [(8, (1, 3, 5, 7), (7, 5, 1)), (12, (2, 5, 8, 11), (-1, 6, 5)), (20, (0, 5, 10, 15), (Q(5, 2), 9, Q(13, 2)))])
def _(t, x, v):
    p, q, r = map(Q, v)
    d = (p + r) / 2
    ans = 2 * d - q
    assert x[2] - x[0] == x[3] - x[1] == Q(t, 2)
    # such a wave exists: a quarter period apart the heights over the midline are A sin u, A cos u
    amp, u = math.hypot(p - d, q - d), math.atan2(p - d, q - d)
    f = lambda z: amp * math.sin(2 * math.pi / t * (z - x[0]) + u) + float(d)
    assert all(abs(f(a) - float(b)) < 1e-9 for a, b in zip(x, (p, q, r, ans)))
    n = lambda z: rat(z) if Q(z).q == 1 else f"{float(z):g}"
    return P(f"$f$ нь ${t}$ үетэй $y = a\\sin(b(x - c)) + d$ хэлбэрийн долгион. Хүснэгтээс $f({x[3]})$-ыг олоорой." .replace("$-ыг", "$ утгыг") + table(["$x$", *(f"${z}$" for z in x)], [["$f(x)$", *(f"${n(z)}$" for z in (p, q, r)), "$?$"]]),
             f"$f$ is a wave of the form $y = a\\sin(b(x - c)) + d$ with period ${t}$. Use the table to find the value $f({x[3]})$." + table(["$x$", *(f"${z}$" for z in x)], [["$f(x)$", *(f"${n(z)}$" for z in (p, q, r)), "$?$"]]),
             f"${n(ans)}$",
             [(f"${n(d)}$", "arith", ("Энэ нь дундаж шугам.", "That is the midline.")),
              (f"${n(-q)}$", "arith", (f"$f({x[1]})$-ийн тэмдгийг сольжээ. Утгууд $0$-ийн биш, дундаж шугамын хувьд тэгш хэмтэй.", f"The sign of $f({x[1]})$ was changed. The values are symmetric about the midline, not about $0$.")),
              (f"${n(q+r-p)}$", "arith", (f"$x$ нь {W(x[0], 'abl')} ${x[2]}$ болоход гарсан өөрчлөлтийг давтжээ. Долгион ижил хэмжээгээр өөрчлөгдсөөр байдаггүй.", f"The change from $x = {x[0]}$ to $x = {x[2]}$ was repeated. A wave does not keep changing by the same amount."))],
             (f"${x[0]}$ ба ${x[2]}$ хагас үеийн зайтай тул $d = \\frac{{{n(p)} + {n(r)}}}{{2}} = {n(d)}$. ${x[1]}$ ба ${x[3]}$ мөн хагас үеийн зайтай: $f({x[3]}) = 2 \\cdot {n(d)} - {n(q)} = {n(ans)}$.",
              f"${x[0]}$ and ${x[2]}$ are half a period apart, so $d = \\frac{{{n(p)} + {n(r)}}}{{2}} = {n(d)}$. ${x[1]}$ and ${x[3]}$ are also half a period apart: $f({x[3]}) = 2 \\cdot {n(d)} - {n(q)} = {n(ans)}$."),
             ("Хагас үеийн зайтай хоёр утгын дундаж нь юу вэ?", "What is the average of two values half a period apart?"),
             [f"Eq({ss(p)}+{ss(r)}, {ss(q)}+{ss(ans)})", f"Eq({x[3]}-{x[1]}, Rational({t},2))"])


@A.kind("figure", 2, [(2, 9, 5, 4, (0, 10), 6), (1, 3, 3, -1, (-4, 4), 4), (3, 8, 7, 5, (0, 9), 8)])
def _(px, py, qx, qy, yr, hi):
    a, q = py - qy, qx - px
    f = lambda x: qy + a * math.cos(math.pi / 2 * (x - px) / q)
    tx, ty = px + 2 * q, qy - a
    assert abs(f(tx) - ty) < 1e-9 and hi < tx
    c = lambda u, v: f"$({u},\\ {v})$"
    return P("Зурагт долгионы $P$ оргил, долгион дундаж шугамаа дараагийн удаа огтлох $Q$ цэгийг тэмдэглэв. $Q$-ийн дараах хамгийн ойрын хотгорын координатыг бичээрэй.".replace("$Q$-ийн", "$Q$ цэгийн"),
             "The figure marks a peak $P$ of a wave and the point $Q$ where the wave next crosses its midline. Write the coordinates of the first trough after $Q$.",
             c(tx, ty),
             [(c(tx, qy), "arith", ("Хотгор дундаж шугам дээр биш, түүнээс амплитудын зайд доор байна.", "A trough is not on the midline. It is one amplitude below it.")),
              (c(px + 4 * q, ty), "arith", ("Оргилоос бүтэн үеийн дараа дахин оргил байна. Хотгор хагас үеийн дараа ирнэ.", "A whole period after a peak there is a peak again. The trough comes after half a period.")),
              (c(qx, ty), "arith", ("Энэ нь $Q$ цэгийн яг доорх цэг. Долгион хотгорт хүртлээ баруун тийш бас явна.", "That point is straight below $Q$. The wave also moves right before it reaches the trough."))],
             (f"$P$-ээс $Q$ хүртэл дөрөвний нэг үе: баруун тийш ${q}$, доош ${a}$. Хотгор хүртэл дахиад ийм алхам хийнэ: $({qx} + {q},\\ {qy} - {a}) = ({tx},\\ {ty})$.".replace("$P$-ээс", "$P$ цэгээс"),
              f"From $P$ to $Q$ is a quarter period: ${q}$ to the right and ${a}$ down. The trough is one more such step: $({qx} + {q},\\ {qy} - {a}) = ({tx},\\ {ty})$."),
             ("Оргил, дундаж шугам, хотгорын хооронд ижил алхам байна.", "The steps from peak to midline and from midline to trough are equal."),
             [f"Eq({qy}+{a}*cos(pi/2*({tx}-{px})/{q}), {ty})", f"Eq({qy}+{a}*cos(pi/2*({qx}-{px})/{q}), {qy})"],
             fig=G([f], 0, hi, 1, yr, pi=False, pts={"P": (px, py), "Q": (qx, qy)}))


@A.kind("modelling", 2, [(4, 5, 12), (5, 2, 15), (8, 5, 16)])
def _(n, ms, hi):
    t = n * ms
    hz = Q(1000, t)
    assert hz.q == 1
    f = lambda x: 2.5 * math.sin(2 * math.pi * x / n)
    return P(f"Осциллограф бол цахилгаан хүчдэлийн өөрчлөлтийг график болгон харуулдаг багаж. Зурагт түүний дэлгэцийг өгөв. $t$ нь хугацаа, $u$ нь хүчдэл. Нэг нүдний өргөн ${ms}$ миллисекунд. $1$ секундэд $1000$ миллисекунд бий. Нэг бүтэн долгионыг нэг хэлбэлзэл гэнэ. Хүчдэл $1$ секундэд хэдэн хэлбэлзэл хийх вэ?",
             f"An oscilloscope is an instrument that shows a changing voltage as a graph. The figure is its screen, where $t$ is the time and $u$ the voltage. One square is ${ms}$ milliseconds wide. There are $1000$ milliseconds in $1$ second. One full wave is called one vibration. How many vibrations does the voltage make in $1$ second?",
             f"${hz}$",
             [(f"${2*hz}$", "half-period"), (f"${t}$", "arith", ("Энэ нь нэг хэлбэлзлийн хугацаа, миллисекундээр.", "That is the time of one vibration, in milliseconds.")),
              (m(Q(1000, ms)), "arith", ("Нэг нүдийг бүтэн хэлбэлзэл гэж тоолжээ.", "One square was counted as a full vibration."))],
             (f"Бүтэн долгион ${n}$ нүд эзэлнэ: ${n} \\cdot {ms} = {t}$ миллисекунд. $1000 : {t} = {hz}$ хэлбэлзэл.", f"A full wave is ${n}$ squares wide: ${n} \\cdot {ms} = {t}$ milliseconds. $1000 : {t} = {hz}$ vibrations."),
             ("Оргилоос дараагийн оргил хүртэл хэдэн нүд байгааг тоолоорой.", "Count the squares from one peak to the next."), [f"Eq(1000/Rational({n}*{ms}), {hz})"],
             fig=G([f], 0, hi, 1, (-3, 3), pi=False, nox=True, noy=True, names=("t", "u"), h=4))


@A.kind("modelling", 2, [100, 40, 250])
def _(n):
    s = 172
    ans = 2 * s - n
    assert 1 <= ans <= 365
    f = lambda d: math.cos(2 * math.pi * (d - s) / 365)
    assert abs(f(n) - f(ans)) < 1e-9 and all(abs(f(d) - f(n)) > 1e-3 for d in range(1, 366) if d not in (n, ans))
    return P(f"Нэгэн хотод өдрийн урт $365$ хоногийн үетэй долгионоор өөрчлөгддөг гэж үзье. Өдөр оны ${s}$ дахь хоногт буюу $6$ дугаар сарын $21$-нд хамгийн урт байдаг. Оны ${n}$ дахь хоногийнхтой ижил урттай өдөр тухайн онд дахиад нэг удаа тохионо. Энэ нь оны хэд дэх хоног вэ?",
             f"Suppose that in a town the length of the day changes as a wave with a period of $365$ days. The day is longest on day ${s}$ of the year, which is $21$ June ($6$th month). In the same year there is one other day as long as day ${n}$. What is the number of that day?",
             f"${ans}$",
             [(f"${365-n}$", "arith", ("Тэгш хэмийн шугамыг оны дунд авчээ. Тэгш хэмийн шугам нь хамгийн урт өдөр дээр байна.", "The mirror line was put in the middle of the year. It is at the longest day.")),
              (f"${abs(s-n)}$", "arith", ("Энэ нь хамгийн урт өдөр хүртэлх хоногийн тоо.", "That is the number of days to the longest day.")),
              (f"${n + 183 if n < 183 else n - 183}$", "half-period", ("Ингэвэл хагас үеийн зайд очно. Тийм хоёр өдрийн нэг нь дунджаас урт, нөгөө нь яг тэр хэмжээгээр богино байна.", "That is half a period away. One of two such days is longer than the average and the other is shorter by the same amount."))],
             (f"Долгион оргилынхоо хоёр талд тэгш хэмтэй. ${n}$ дахь хоног оргилоос ${abs(s-n)}$ хоногийн зайтай тул нөгөө нь ${s} {'+' if n < s else '-'} {abs(s-n)} = {ans}$.", f"The wave is symmetric about its peak. Day ${n}$ is ${abs(s-n)}$ days from the peak, so the other day is ${s} {'+' if n < s else '-'} {abs(s-n)} = {ans}$."),
             ("Долгион оргилынхоо хоёр талд ямар байдаг вэ?", "What does a wave look like on the two sides of its peak?"), [f"Eq(cos(2*pi*({n}-{s})/365), cos(2*pi*({ans}-{s})/365))"])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Томьёо ба график", "Formula and graph"),
         ("Нэг долгионыг олон янзаар бичиж болно. Цэг орлуулж шалгаарай.", "One wave can be written in many ways. Test with points."),
         ("Долгионы графикаас томьёоны тоог, томьёоноос графикийн чанарыг олох.", "Find the numbers of a formula from the graph of a wave, and features of the graph from the formula."),
         ("$y = a\\sin(b(x - c)) + d$: $|a|$ нь амплитуд, $\\frac{2\\pi}{b}$ нь үе, $c$ нь фазын шилжилт, $y = d$ нь дундаж шугам.", "$y = a\\sin(b(x - c)) + d$: $|a|$ is the amplitude, $\\frac{2\\pi}{b}$ the period, $c$ the phase shift and $y = d$ the midline."))

B1 = [(lambda x: 2 * math.sin(math.pi * x / 4), (-3, 3), 8, 4,
       [("2\\sin\\frac{\\pi x}{4}", "2*sin(pi*x/4)"), ("2\\cos\\left(\\frac{\\pi}{4}(x - 2)\\right)", "2*cos(pi/4*(x-2))"), ("-2\\sin\\left(\\frac{\\pi}{4}(x + 4)\\right)", "-2*sin(pi/4*(x+4))"), ("-2\\cos\\left(\\frac{\\pi}{4}(x - 2)\\right)", "-2*cos(pi/4*(x-2))")], 2, 2, -2),
      (lambda x: 3 * math.cos(math.pi * x / 6), (-4, 4), 12, 2,
       [("-3\\cos\\left(\\frac{\\pi}{6}(x - 6)\\right)", "-3*cos(pi/6*(x-6))"), ("3\\sin\\left(\\frac{\\pi}{6}(x - 3)\\right)", "3*sin(pi/6*(x-3))"), ("3\\cos\\left(\\frac{\\pi}{6}(x + 12)\\right)", "3*cos(pi/6*(x+12))"), ("3\\sin\\left(\\frac{\\pi}{6}(x + 3)\\right)", "3*sin(pi/6*(x+3))")], 0, 3, -3),
      (lambda x: -2 * math.sin(math.pi * x / 2), (-3, 3), 4, 3,
       [("2\\sin\\left(\\frac{\\pi}{2}(x - 2)\\right)", "2*sin(pi/2*(x-2))"), ("2\\cos\\left(\\frac{\\pi}{2}(x + 1)\\right)", "2*cos(pi/2*(x+1))"), ("2\\cos\\left(\\frac{\\pi}{2}(x - 1)\\right)", "2*cos(pi/2*(x-1))"), ("-2\\sin\\left(\\frac{\\pi}{2}(x + 4)\\right)", "-2*sin(pi/2*(x+4))")], 1, -2, 2)]


@B.kind("figure", 2, [0, 1, 2])
def _(i):
    f, yr, t, bad, rows, x0, right, wrong = B1[i]
    X = sp.Symbol("x")
    for n, (_, e) in enumerate(rows, 1):
        g = sp.lambdify(X, sp.sympify(e), "math")
        same = all(abs(f(k * .13) - g(k * .13)) < 1e-9 for k in range(-90, 90))
        assert same == (n != bad), n
    tb = table(["№", "$y$"], [[f"${n}$", f"${s}$"] for n, (s, _) in enumerate(rows, 1)])
    te = table(["No.", "$y$"], [[f"${n}$", f"${s}$"] for n, (s, _) in enumerate(rows, 1)])
    fb = ("Энэ томьёо зөв. Оргил, хотгор, тэгүүд нь графиктай таарна.", "This formula is right. Its peaks, troughs and zeros agree with the graph.")
    return P("Хүснэгтийн гурван томьёо зурагт байгаа долгионыг өгнө, нэг нь өгөхгүй. Тэр нэгийн дугаарыг бичээрэй." + tb, "Three formulas in the table give the wave in the figure and one does not. Write the number of that one." + te,
             f"${bad}$", [(f"${n}$", "arith", fb) for n in (1, 2, 3, 4) if n != bad],
             (f"$x = {x0}$ үед график дээр $y = {right}$. ${bad}$ дугаартай томьёо $y = {wrong}$ гэж өгнө. Бусад гурав нь оргил, хотгор бүрдээ графиктай таарна.", f"At $x = {x0}$ the graph has $y = {right}$. Formula ${bad}$ gives $y = {wrong}$. The other three agree with the graph at every peak and trough."),
             ("Графикийн оргилын $x$ координатыг томьёо бүрд орлуулаарай.", "Put the $x$-coordinate of a peak of the graph into every formula."),
             [f"Eq({rows[bad-1][1].replace('x', '('+str(x0)+')')}, {wrong})"] + [f"Eq({e.replace('x', '('+str(x0)+')')}, {right})" for n, (_, e) in enumerate(rows, 1) if n != bad],
             fig=G([f], 0, 8 if t == 4 else t, 1, yr, pi=False))


@B.kind("figure", 3, [(3, Q(3, 2)), (4, Q(4)), (2, Q(4, 3))])
def _(a, s):
    half = 2 * a / s
    b = PI / half
    T_ = 2 * half
    f = lambda x: a * math.sin(float(b) * x)
    assert abs((f(float(half / 2)) - f(-float(half / 2))) / float(half) - float(s)) < 1e-9
    return P(f"Зурагт $y = {a}\\sin bx$ функцийн график, $b > 0$. $C$ хотгор ба түүний дараах $D$ оргилыг дайрсан шулууны налалт ${rat(s)}$. $b$-г олоорой. Хариуг $\\pi$-тэй бичээрэй.",
             f"The figure shows the graph of $y = {a}\\sin bx$ with $b > 0$. The line through the trough $C$ and the next peak $D$ has slope ${rat(s)}$. Find $b$. Leave $\\pi$ in the answer.",
             m(b), [(m(2 * b), "half-period", ("Хотгороос оргил хүртэлх зайг бүтэн үе гэж авчээ. Энэ нь хагас үе.", "The distance from the trough to the peak was taken as a whole period. It is half a period.")),
                    (m(b / 2), "arith", ("Үеийг хоёр дахин их авчээ. Хотгороос оргил хүртэл хагас үе байна.", "The period was taken twice as long. From the trough to the peak is half a period.")),
                    (m(half), "arith", ("Энэ нь хагас үеийн урт. $b$-г үеэс олох үлджээ.", "That is the length of half a period. $b$ still has to be found from the period."))],
             (f"$C$-ээс $D$ хүртэл өндөр $2 \\cdot {a} = {2*a}$-аар өснө. Хэвтээ зай ${2*a} : {rat(s)} = {rat(half)}$, энэ нь хагас үе. Үе ${rat(T_)}$, $b = \\frac{{2\\pi}}{{{rat(T_)}}} = {L(b)}$.".replace("$C$-ээс $D$ хүртэл", "$C$ цэгээс $D$ цэг хүртэл").replace(f"= {2*a}$-аар", f"= {2*a}$ нэгжээр"),
              f"From $C$ to $D$ the height grows by $2 \\cdot {a} = {2*a}$. The horizontal distance is ${2*a} : {rat(s)} = {rat(half)}$, which is half a period. The period is ${rat(T_)}$ and $b = \\frac{{2\\pi}}{{{rat(T_)}}} = {L(b)}$."),
             ("Налалт ба өндрийн ялгавраас хэвтээ зайг олоорой.", "Find the horizontal distance from the slope and the difference in height."),
             [f"Eq(2*{a}/(pi/{ss(b)}), {ss(s)})"],
             fig=G([f], -half, half, half / 2, (-a - 1, a + 1), pi=False, nox=True, pts={"C": (-half / 2, -a), "D": (half / 2, a)}, more=[(-half / 2 * Q(6, 5), -a * 1.2, half / 2 * Q(6, 5), a * 1.2, {"color": "blue"})]))


@B.kind("figure", 3, [(3, 4, 1, (0, 5)), (2, 2, -1, (-2, 2)), (-2, 3, 4, (0, 5))])
def _(a, w, d, yr):
    b = PI / w
    f = lambda x: a * abs(math.sin(math.pi * x / w)) + d
    e = lambda a_, b_, d_: "$y = " + ("" if a_ == 1 else "-" if a_ == -1 else rat(a_)) + "\\left|\\sin" + argb(b_) + "\\right|" + (f" {sg(d_)}" if d_ else "") + "$"
    x0 = 0
    ok = [(0, d), (Q(w, 2), a + d), (w, d)]
    return P("Зурагт байгаа графикийн тэгшитгэлийг $y = a|\\sin bx| + d$ хэлбэрээр бичээрэй. $b > 0$, харин $a$ сөрөг байж болно.", "Write the equation of the graph in the figure in the form $y = a|\\sin bx| + d$. Here $b > 0$, but $a$ may be negative.",
             e(a, b, d),
             [(e(a, 2 * b, d), "arith", ("Абсолют утга авахад синусын хотгорууд эргэж, график хоёр дахин ойрхон давтагдана. Хоёр шовх үзүүрийн хоорондох нэг нум нь синусын хагас үе.", "The absolute value turns the troughs over, so the graph repeats twice as often. One arch, from one sharp point to the next, is half a period of the sine.")),
              (e(-a, b, d), "arith", (f"Энэ тэгшитгэлийн график $y = {d}$ шулууны нөгөө талд байрлана.", f"The graph of this equation lies on the other side of the line $y = {d}$.")),
              (e(a, b, d + a), "arith", ("$\\sin bx = 0$ үед $y = d$. Энэ нь шовх үзүүрүүдийн өндөр.", "When $\\sin bx = 0$, $y = d$. That is the height of the sharp points."))],
             (f"Графикийн шовх үзүүрүүдэд $\\sin bx = 0$ тул $d = {d}$. Хоёр шовх үзүүрийн хоорондох нумын дундах цэгт $|\\sin bx| = 1$: $a + d = {a+d}$, $a = {a}$. Нэг нумын өргөн ${w}$ нь синусын хагас үе тул $b = \\frac{{\\pi}}{{{w}}}$.",
              f"At the sharp points $\\sin bx = 0$, so $d = {d}$. In the middle of an arch between two sharp points $|\\sin bx| = 1$: $a + d = {a+d}$ and $a = {a}$. One arch is ${w}$ wide. That is half a period of the sine, so $b = \\frac{{\\pi}}{{{w}}}$."),
             ("Графикийн шовх үзүүрүүд дээр $\\sin bx$ хэдтэй тэнцүү вэ?", "What is $\\sin bx$ at the sharp points of the graph?"), [f"Eq({a}*Abs(sin({ss(b)}*{ss(p)}))+{d}, {q})" for p, q in ok] + [f"Eq(Abs(sin({ss(b)}*{ss(Q(w,4))})), sqrt(2)/2)"],
             fig=G([f], 0, {4: 12, 2: 8, 3: 12}[w], 1, yr, pi=False))


def argb(b, x="x"):
    """b x after sin or cos, b a multiple of pi or a number: \\frac{\\pi x}{4}, \\pi x, 2x."""
    b = sp.sympify(b)
    p = "\\pi " if b.has(PI) else ""
    q = Q(sp.simplify(b / PI if p else b))
    top = ("" if q.p == 1 else str(q.p)) + p + x
    return F(top, q.q) if q.q > 1 else top if p and q.p == 1 else " " + top


def wv(a, f, b, d=0, x="x"):
    a = Q(a)
    return ("" if a == 1 else "-" if a == -1 else rat(a)) + "\\" + f + argb(b, x) + (f" {sg(d)}" if d else "")


@B.kind("find-the-mistake", 2, [("sin", 1, Q(1), 2, ("Тэмүүлэн", "Temuulen")), ("cos", 3, Q(2), 1, ("Анужин", "Anujin")), ("sin", 2, PI / 3, -1, ("Билгүүн", "Bilguun"))])
def _(f, a, b, d, nm):
    T_ = 2 * PI / b
    F_ = getattr(math, f)
    g = lambda x: abs(a * F_(float(b) * x) + d)
    gap = lambda p: max(abs(g(x * .037 + p) - g(x * .037)) for x in range(400))
    assert gap(float(T_)) < 1e-9 and all(gap(float(T_) / n) > .1 for n in range(2, 9))
    ab = lambda t: f"y = \\left|{t}\\right|"
    e, e0 = ab(wv(a, f, b, d)), ab(wv(1, f, b))
    hi, lo = abs(a + d), abs(d - a)
    return P(f"${e0}$ функцийн үе ${L(T_/2)}$. {nm[0]} үүнээс ${e}$ функцийн үе бас ${L(T_/2)}$ гэж дүгнэжээ. Энэ дүгнэлт буруу. ${e}$ функцийн зөв үеийг олоорой.",
             f"The period of ${e0}$ is ${L(T_/2)}$. From this {nm[1]} concluded that the period of ${e}$ is ${L(T_/2)}$ as well. That is wrong. Find the correct period of ${e}$.",
             m(T_), [(m(T_ / 2), "half-period", ("Хагас үеийн дараа функц өөр утгатай байна. Оргил ба хотгорт авах утгыг жишээрэй.", "After half a period the function has a different value. Compare its values at a peak and at a trough of the wave inside.")),
                     (m(2 * T_), "arith", ("Функц үүнээс хагас дахин богино зайд давтагдана.", "The function already repeats after half of this distance.")),
                     (m(b), "arith", ("Энэ нь $x$-ийг үржүүлж байгаа тоо. Үеийг олохдоо $2\\pi$ тоог үүнд хуваана.", "That is the number multiplying $x$. For the period divide $2\\pi$ by it."))],
             (f"${wv(a, f, b, d)}$ нь ${L(T_)}$ үетэй. Түүний оргилд абсолют утга ${hi}$, хагас үеийн дараа хотгорт ${lo}$ болно. Эдгээр нь өөр тул хагас үе тохирохгүй. Зөв үе ${L(T_)}$.",
              f"${wv(a, f, b, d)}$ has period ${L(T_)}$. At its peak the absolute value is ${hi}$, and half a period later, at the trough, it is ${lo}$. These differ, so half a period does not fit. The correct period is ${L(T_)}$."),
             ("Абсолют утгын доторх долгионы оргил ба хотгорт функц ямар утга авах вэ?", "What values does the function take at a peak and at a trough of the wave inside the absolute value?"),
             [f"Eq(2*pi/{ss(b)}, {ss(T_)})", f"Eq(Abs({a}+({d})), {hi})", f"Eq(Abs(({d})-{a}), {lo})", f"Ne({hi}, {lo})"])


B5 = [("y = \\sin(2x + c)", "0 \\le c < 2\\pi", ("$y$ тэнхлэгийн хувьд тэгш хэмтэй", "symmetric about the $y$-axis"), (Q(1, 2), Q(3, 2)), (0, 1), 2, "sin", True,
       ("График $y$ тэнхлэгийн хувьд тэгш хэмтэй бол $x = 0$ үед долгион оргил эсвэл хотгор дээрээ байна: $\\sin c = 1$ эсвэл $\\sin c = -1$.", "A graph symmetric about the $y$-axis has a peak or a trough at $x = 0$: $\\sin c = 1$ or $\\sin c = -1$.")),
      ("y = \\sin(3x + c)", "0 \\le c < 2\\pi", ("координатын эхийн хувьд тэгш хэмтэй", "symmetric about the origin"), (0, 1), (Q(1, 2), Q(3, 2)), 3, "sin", False,
       ("График координатын эхийн хувьд тэгш хэмтэй бол координатын эхийг дайрна: $\\sin c = 0$.", "A graph symmetric about the origin passes through the origin: $\\sin c = 0$.")),
      ("y = \\cos(2x + c)", "-\\pi \\le c \\le \\pi", ("координатын эхийн хувьд тэгш хэмтэй", "symmetric about the origin"), (-Q(1, 2), Q(1, 2)), (-1, 1), 2, "cos", False,
       ("График координатын эхийн хувьд тэгш хэмтэй бол координатын эхийг дайрна: $\\cos c = 0$.", "A graph symmetric about the origin passes through the origin: $\\cos c = 0$."))]


@B.kind("reverse", 3, [0, 1, 2])
def _(i):
    e, iv, how, good, bad, b, f, even, why = B5[i]
    F_ = getattr(math, f)
    for c in good:
        assert all(abs(F_(b * x + float(c) * math.pi) - (1 if even else -1) * F_(-b * x + float(c) * math.pi)) < 1e-9 for x in (.3, .7, 1.1))
    # no other c on a fine grid has this symmetry
    lo = -1 if i == 2 else 0
    for j in range(721):
        c = Q(j, 360) + lo
        if c not in good and c < 2:
            assert max(abs(F_(b * x + float(c) * math.pi) - (1 if even else -1) * F_(-b * x + float(c) * math.pi)) for x in (.3, .7, 1.1)) > 1e-4, c
    cs = lambda v: xs(v, "c")
    return P(f"${e}$ функцийн график {how[0]}. ${iv}$ байх $c$-гийн бүх утгыг олоорой.", f"The graph of ${e}$ is {how[1]}. Find all values of $c$ with ${iv}$.",
             cs(good), [(cs(good[1:]), "lost", ("Долгионы нөгөө зүгт харсан байрлал бас тохирно. Нэг утга дутуу байна.", "The wave facing the other way fits too. One value is missing.")),
                        (cs(bad), "arith", ("Эдгээр утганд график өөр төрлийн тэгш хэмтэй болно.", "With these values the graph has the other kind of symmetry.")),
                        (cs([Q(g) / b for g in good] if i != 1 else [0, Q(1, 3)]), "arith", (f"$c$-г ${b}$-д хуваасан байна. Тэр нь шилжилтийг өгнө, $c$ өөрөө хаалт дотор нэмэгдэж байгаа тоо.".replace(f"${b}$-д", f"${b}$ тоонд"), f"$c$ was divided by ${b}$. That gives a shift, while $c$ itself is the number added inside the brackets."))],
             (f"{why[0]} Өгсөн завсарт {cs(good)}.", f"{why[1]} On the given interval {cs(good)}."),
             ("$x = 0$ үед график ямар цэгтэй байх ёстой вэ?", "What must happen on the graph at $x = 0$?"),
             [f"Eq({f}({b}*(pi/7)+{ss(g*PI)}), {'' if even else '-'}{f}(-{b}*(pi/7)+{ss(g*PI)}))" for g in good])


@B.kind("figure", 3, [("sin", (3, 0), (-2, 1), (-4, 4)), ("cos", (4, 1), (-1, -2), (-4, 6)), ("sin", (1, -3), (3, 2), (-4, 5))])
def _(f, p, q, yr):
    A_, d1, A2_, d2 = p[0], p[1], q[0], q[1]
    k, c = A_ - A2_, d1 - d2
    F_ = getattr(math, f)
    ends = {t: abs(k * t + c) for t in (1, -1)}
    v = max(ends.values())
    t = 1 if ends[1] > ends[-1] else -1
    assert abs(max(abs(A_ * F_(x / 1000) + d1 - A2_ * F_(x / 1000) - d2) for x in range(6300)) - v) < 1e-4
    e1, e2 = wv(A_, f, 1, d1), wv(A2_, f, 1, d2)
    dif = f"{wv(k, f, 1, c)}"
    lab = {(3, 0): ((.5, 3.45, "3sin x"), (1.5, 3.45, "−2sin x + 1")), (4, 1): ((.55, 4.5, "4cos x + 1"), (1.55, -3.5, "−cos x − 2")), (1, -3): ((.5, -1.5, "sin x − 3"), (1.28, 3.5, "3sin x + 2"))}[p]
    return P(f"Зурагт $y = {e1}$ ба $y = {e2}$ функцийн графикийг өгчээ. Хоёр дахь нь цэнхэр. Босоо шулуун хоёр графикийг $A$ ба $B$ цэгт огтолно. $AB$ хэрчмийн урт хамгийн ихдээ хэд байх вэ?",
             f"The figure shows the graphs of $y = {e1}$ and $y = {e2}$. The second one is blue. A vertical line meets the two graphs at $A$ and $B$. What is the greatest possible length of the segment $AB$?",
             f"${v}$", [(f"${ends[-t]}$", "arith", (f"Энэ нь $\\{f} x = {-t}$ үеийн урт. $\\{f} x = {t}$ үеийнхтэй жишээрэй.", f"That is the length when $\\{f} x = {-t}$. Compare it with the length when $\\{f} x = {t}$.")),
                        (f"${abs(A_)+abs(A2_)}$", "arith", ("Амплитудуудыг нэмжээ. Дундаж шугамууд өөр өндөрт байгааг, амплитудууд нийлэх эсэхийг шалгаарай.", "The amplitudes were added. The midlines are at different heights, and the two waves may move together.")),
                        (f"${abs(c)}$", "arith", ("Энэ нь дундаж шугамуудын хоорондох зай.", "That is the distance between the midlines."))],
             (f"$AB$ нь хоёр утгын ялгаврын абсолют утга: $|{dif}|$. $\\{f} x = {t}$ үед ${v}$, $\\{f} x = {-t}$ үед ${ends[-t]}$ болно. Хамгийн их нь ${v}$.", f"$AB$ is the absolute value of the difference: $|{dif}|$. It is ${v}$ when $\\{f} x = {t}$ and ${ends[-t]}$ when $\\{f} x = {-t}$. The greatest is ${v}$."),
             ("Хоёр функцийн ялгаврыг нэг синус эсвэл косинусаар бичээрэй.", "Write the difference of the two functions with a single sine or cosine."),
             [f"Eq(Max(Abs({k}+({c})), Abs(-({k})+({c}))), {v})", f"Eq({A_}*{t}+({d1})-(({A2_})*{t}+({d2})), {k*t+c})"],
             fig=G([lambda x: A_ * F_(x) + d1, lambda x: A2_ * F_(x) + d2], 0, 2, Q(1, 2), yr, blue=(1,), lab=lab))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Шийд хаана, хэдэн удаа", "Where and how many solutions"),
         ("Тэгшитгэлийг бүрэн бодох албагүй. Асуусан тоо эсвэл томьёог л бичнэ.", "There is no need to solve in full. Write only the number or formula asked for."),
         ("Долгионы тэгш хэм ба үеийг ашиглан шийдүүдийн байрлал, тоог олох.", "Use the symmetry and the period of a wave to find where its solutions are and how many there are."),
         ("Нэг үед $\\sin x = v$ нь $|v| < 1$ үед хоёр, $|v| = 1$ үед нэг шийдтэй. Хоёр шийд оргил эсвэл хотгорын хоёр талд ижил зайд байна.", "In one period $\\sin x = v$ has two solutions when $|v| < 1$ and one when $|v| = 1$. The two lie equally far on either side of a peak or a trough."))


@C.kind("stripped-drill", 2, [(1, 4, 9), (2, 8, 12), (3, 5, 13)])
def _(a, b, c):
    t, top = c - a, Q(a + b, 2)
    ans = top + t
    kk = math.cos(math.pi * (b - a) / t)
    f = lambda x: math.cos(2 * math.pi * (x - float(top)) / t)
    assert all(abs(f(x) - kk) < 1e-9 for x in (a, b, c)) and abs(f(float(ans)) - 1) < 1e-9 and ans > c
    n = lambda v: f"${float(v):g}$"
    return P(f"Зурагт долгионыг хэвтээ шулуун дараалсан $A$, $B$, $C$ цэгүүдэд огтолжээ. Тэдгээрийн $x$ координат ${a}$, ${b}$, ${c}$. $C$-гийн баруун талд байгаа эхний оргилын $x$ координатыг олоорой.".replace("$C$-гийн баруун", "$C$ цэгийн баруун"),
             f"In the figure a horizontal line cuts a wave at the neighbouring points $A$, $B$ and $C$. Their $x$-coordinates are ${a}$, ${b}$, ${c}$. Find the $x$-coordinate of the first peak to the right of $C$.",
             n(ans), [(n(Q(b + c, 2)), "arith", ("Энэ нь $B$ ба $C$ хоёрын хоорондох хотгор.", "That is the trough between $B$ and $C$.")),
                      (n(c + b - a), "arith", ("Энэ цэгт шулуун долгионыг дахин огтолно. Оргил түүнээс өмнө байна.", "There the line cuts the wave again. The peak comes before it.")),
                      (n(c + Q(t, 2)), "arith", ("$C$ цэгт хагас үе нэмжээ. $C$ өөрөө хотгор биш.", "Half a period was added at $C$, but $C$ itself is not a trough."))],
             (f"$A$ ба $B$ нэг оргилын хоёр талд ижил зайд байгаа тул тэр оргил $x = \\frac{{{a} + {b}}}{{2}} = {float(top):g}$ дээр байна. $A$-аас $C$ хүртэл бүтэн үе: ${c} - {a} = {t}$. Дараагийн оргил ${float(top):g} + {t} = {float(ans):g}$.".replace("$A$-аас $C$ хүртэл", "$A$ цэгээс $C$ цэг хүртэл"),
              f"$A$ and $B$ are equally far from one peak, so that peak is at $x = \\frac{{{a} + {b}}}{{2}} = {float(top):g}$. From $A$ to $C$ is a whole period: ${c} - {a} = {t}$. The next peak is at ${float(top):g} + {t} = {float(ans):g}$."),
             ("Өсөж байгаа хоёр огтлолцлын хооронд яг нэг үе байна.", "Between two crossings on the way up there is exactly one period."),
             [f"Eq(cos(2*pi*({z}-{ss(top)})/{t}), cos(2*pi*({a}-{ss(top)})/{t}))" for z in (b, c)] + [f"Eq({ss(top)}+{t}, {ss(ans)})"],
             fig=G([f], a - 1, c + 1, 1, (-1.5, 1.5), pi=False, nox=True, noy=True, ys=1.5, hl=(kk,), pts={"A": (a, kk), "B": (b, kk), "C": (c, kk)}, h=4))


@C.kind("figure", 2, [(4, "cos", 1, 0, (-5, 5)), (Q(5, 2), "sin", 1, 0, (-3, 3)), (3, "sin", 2, 1, (-3, 5))])
def _(a, f, b, d, yr):
    lev = range(math.ceil(d - a), math.floor(d + a) + 1)
    inner = [k for k in lev if abs(k - d) < a]
    ends = len(lev) - len(inner)
    ans = b * (2 * len(inner) + ends)
    F_ = getattr(sp, f)
    # exact list of the points
    X = sp.Symbol("x")
    tot = 0
    for k in lev:
        s = sp.solveset(sp.Eq(F_(X), sp.nsimplify(Q(k - d) / Q(a))), X, sp.Interval.Ropen(0, 2 * PI))
        tot += len(s) * b
    assert tot == ans
    e = wv(a, f, b, d) if a != Q(5, 2) else "2.5\\sin x"
    return P(f"Зурагт $y = {e}$ функцийн графикийг өгчээ. $0 \\le x < 2\\pi$ үед график дээр $y$ координат нь бүхэл тоо байх хэдэн цэг байх вэ?", f"The figure shows the graph of $y = {e}$. For $0 \\le x < 2\\pi$, how many points of the graph have an integer as their $y$-coordinate?",
             f"${ans}$", [(f"${len(lev)}$", "arith", ("Зөвхөн бүхэл өндрүүдийг тоолжээ. Нэг өндөрт хэд хэдэн цэг байдаг.", "Only the integer heights were counted. There are several points at one height.")),
                          (f"${ans+1}$", "ends", ("$x = 2\\pi$ дээрх цэгийг бас тоолжээ. Энэ төгсгөл завсарт орохгүй.", "The point at $x = 2\\pi$ was counted too. That end is not in the interval.")),
                          (f"${b*(2*(len(inner)-1)+ends)}$", "arith", ("Нэг бүхэл өндрийг орхижээ. Сөрөг тоо, тэгийг бас тоолно.", "One integer height was left out. Negative numbers and zero count too."))],
             two((f"Бүхэл өндрүүд ${lev[0]}$ ба ${lev[-1]}$ хоёрын хооронд, нийт ${len(lev)}$. Нэг үед оргил эсвэл хотгорын өндөрт нэг, бусад өндөр бүрт хоёр цэг байна: $2 \\cdot {len(inner)} + {ends} = {2*len(inner)+ends}$. ", f"The integer heights run from ${lev[0]}$ to ${lev[-1]}$, ${len(lev)}$ in all. In one period there is one point at the height of a peak or a trough and two at every other height: $2 \\cdot {len(inner)} + {ends} = {2*len(inner)+ends}$. ") if ends else
              (f"Бүхэл өндрүүд ${lev[0]}$ ба ${lev[-1]}$ хоёрын хооронд, нийт ${len(lev)}$. Оргил, хотгорын өндөр бүхэл тоо биш тул нэг үед өндөр бүрт хоёр цэг байна: $2 \\cdot {len(inner)} = {2*len(inner)}$. ", f"The integer heights run from ${lev[0]}$ to ${lev[-1]}$, ${len(lev)}$ in all. The peaks and troughs are not at integer heights, so in one period there are two points at every height: $2 \\cdot {len(inner)} = {2*len(inner)}$. "),
              (f"Завсарт ${b}$ үе багтах тул хариу ${ans}$.", f"The number of periods in the interval is ${b}$, so the answer is ${ans}$.")),
             ("Торын хэвтээ шулуун бүр графикийг хэдэн удаа огтлохыг тоолоорой.", "Count how often every horizontal grid line meets the graph."), [f"Eq({b}*(2*{len(inner)}+{ends}), {ans})", f"Eq({ss(a)}*{f}(0)+{d}, {ss(a*F_(0)+d)})"],
             fig=G([lambda x: float(a) * getattr(math, f)(b * x) + d], 0, 2, Q(1, 4), yr, every=2, h=6))


@C.kind("figure", 2, [("sin", Q(1, 2), Q(1, 6), Q(5, 6), Q(1, 6)), ("cos", Q(1, 2), Q(1, 3), Q(5, 3), Q(2, 3)), ("sin", r3 / 2, Q(1, 3), Q(2, 3), Q(1, 9))])
def _(f, v, s, e, gap):
    b = (e - s) / gap
    assert b.q == 1
    b = int(b)
    ff = lambda x: getattr(math, f)(b * x)
    sols(lambda x: ff(x) - float(v), 0, Q(2, b), [s / b, e / b])
    T_ = Q(2, b)
    return P(f"Зурагт $y = \\{f} bx$ функцийн график $y = {L(v)}$ шулуунтай огтлолцжээ, $b > 0$. $\\{f} bx = {L(v)}$ тэгшитгэлийн хамгийн бага хоёр эерэг шийд нь $A$, $B$ цэгийн $x$ координат бөгөөд $AB = {L(gap*PI)}$. $b$-г олоорой.".replace("огтлолцжээ, $b > 0$.", "огтлолцжээ. $b > 0$."),
             f"In the figure the graph of $y = \\{f} bx$ meets the line $y = {L(v)}$. Here $b > 0$. The two smallest positive solutions of $\\{f} bx = {L(v)}$ are the $x$-coordinates of $A$ and $B$, and $AB = {L(gap*PI)}$. Find $b$.",
             f"${b}$", [(m(2 / gap), "arith", ("$AB$-г бүтэн үе гэж авчээ.".replace("$AB$-г", "$AB$ хэрчмийг"), "$AB$ was taken as a whole period.")), (m(1 / gap), "half-period", ("$AB$ хагас үе биш. Шулуун дундаж шугамаас дээгүүр явж байна.", "$AB$ is not half a period. The line runs above the midline.")),
                        (m(e / gap), "arith", ("Хоёр дахь шийдийг л ашиглажээ. Хоёр шийдийн ялгаврыг ав.".replace("ялгаврыг ав.", "ялгаврыг авна."), "Only the second solution was used. Take the difference of the two."))],
             (f"$\\{f} t = {L(v)}$ тэгшитгэлийн хамгийн бага хоёр эерэг шийд $t = {L(s*PI)}$, $t = {L(e*PI)}$, ялгавар нь ${L((e-s)*PI)}$. $t = bx$ тул $b \\cdot AB = {L((e-s)*PI)}$, $b = {L((e-s)*PI)} : {L(gap*PI)} = {b}$.", f"The two smallest positive solutions of $\\{f} t = {L(v)}$ are $t = {L(s*PI)}$ and $t = {L(e*PI)}$, and their difference is ${L((e-s)*PI)}$. As $t = bx$, $b \\cdot AB = {L((e-s)*PI)}$ and $b = {L((e-s)*PI)} : {L(gap*PI)} = {b}$."),
             ("$t = bx$ гэж орлуулаад $t$-ийн хоёр шийдийг эхлээд олоорой.", "Put $t = bx$ and first find the two values of $t$."), [f"Eq({f}({ss(s*PI)}), {ss(v)})", f"Eq({f}({ss(e*PI)}), {ss(v)})", f"Eq(({ss(e*PI)}-{ss(s*PI)})/{b}, {ss(gap*PI)})"],
             fig=G([ff], 0, T_ * Q(5, 4), T_ / 4, (-1.5, 1.5), nox=True, noy=True, ys=1.5, hl=(float(v),), pts={"A": (s / b, float(v)), "B": (e / b, float(v))}, h=4))


@C.kind("stripped-drill", 3, [(4, "cos", PI, 1), (2, "sin", 3, -5), (3, "sin", PI / 2, 2)])
def _(a, f, b, d):
    ks = [d - a, d, d + a]
    F_ = getattr(math, f)
    ll = lambda v: "$k = " + ",\\ ".join(str(z) for z in v) + "$"
    t = 2 * PI / b
    # spacing of the solutions for a few heights: equal only at the three levels
    for v in (-.9, -.5, .3, .7):
        u = math.acos(v)
        assert abs(2 * u - (2 * math.pi - 2 * u)) > .1
    return P(f"$k$-гийн зарим утганд ${wv(a, f, b, d)} = k$ тэгшитгэл шийдтэй бөгөөд бүх бодит шийд нь тоон шулуун дээр хоорондоо тэнцүү зайтай байрлана. Ийм $k$-гийн бүх утгыг олоорой.", f"For some values of $k$ the equation ${wv(a, f, b, d)} = k$ has solutions and all its real solutions are equally spaced along the number line. Find all such values of $k$.",
             ll(ks), [(ll([d]), "lost", ("Дундаж шугам тохирно. Долгион шулуунд үе бүрт нэг л удаа хүрэх өндрүүд бас бий.", "The midline fits. There are also heights that the wave reaches only once in each period.")),
                      (ll([d - a, d + a]), "lost", ("Оргил ба хотгорын өндөр тохирно. Шийдүүд үе бүрт хоёр байж ч тэнцүү зайтай байж болно.", "The heights of the peaks and the troughs fit. Two solutions in each period can be equally spaced as well.")),
                      (ll([-a, 0, a]), "arith", (f"Долгион дундаж шугамынхаа ойролцоо хэлбэлзэнэ. ${d}$-ийг нэмээгүй байна.".replace(f"${d}$-ийг", f"${d}$ тоог"), f"The wave swings about its midline. The number ${d}$ was not added."))],
             (f"Шулуун оргилууд эсвэл хотгоруудад хүрвэл шийд үе бүрт нэг байна: $k = {d+a}$, $k = {d-a}$. Дундаж шугам долгионыг хагас үе тутам огтолно: $k = {d}$. Бусад өндөрт хоёр өөр зай ээлжилнэ.", f"If the line touches the peaks or the troughs, there is one solution in each period: $k = {d+a}$ and $k = {d-a}$. The midline cuts the wave every half period: $k = {d}$. At any other height two different gaps take turns."),
             ("Долгион ба $y = k$ шулууныг зураад, шулууныг дээш доош хөдөлгөөрэй.", "Draw the wave and the line $y = k$ and move the line up and down."),
             [f"Eq({d}-{a}, {ks[0]})", f"Eq({d}+{a}, {ks[2]})", f"Eq({f}({ss(b)}*({ss(t/2)}+{ss(0 if f=='sin' else t/4)})), {f}({ss(b)}*{ss(0 if f=='sin' else t/4)}))"])


C5 = [("2\\sin x = 1", 3, [Q(1, 6), Q(5, 6), Q(13, 6), Q(17, 6)], lambda x: 2 * math.sin(x) - 1, "2*sin(x)-1"),
      ("2\\cos x = -1", 2, [Q(2, 3), Q(4, 3), Q(8, 3), Q(10, 3)], lambda x: 2 * math.cos(x) + 1, "2*cos(x)+1"),
      ("~x = 1", 3, [Q(1, 4), Q(5, 4), Q(9, 4), Q(13, 4)], lambda x: math.sin(x) - math.cos(x), "tan(x)-1")]


@C.kind("reverse", 3, [0, 1, 2])
def _(i):
    e, n, v, f, c = C5[i]
    sols(f, 0, v[3], v, hi_in=True)
    lo, hi = v[n - 1], v[n]
    r = lambda a, b, l, u: iq(a * PI, b * PI, l, u, "c")
    lst = "$, $".join(L(z * PI) for z in v)
    return P(f"$0 \\le x \\le c$ завсарт ${e}$ тэгшитгэл яг ${n}$ шийдтэй. $c$-гийн бүх боломжит утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"On the interval $0 \\le x \\le c$ the equation ${e}$ has exactly ${n}$ solutions. Write all possible values of $c$ as a double inequality.",
             r(lo, hi, "\\le", "<"),
             [(r(lo, hi, "<", "\\le"), "ends", (f"$c = {L(lo*PI)}$ бол тэр шийд завсарт орно. $c = {L(hi*PI)}$ бол дараагийн шийд бас орно.", f"If $c = {L(lo*PI)}$, that solution is in the interval. If $c = {L(hi*PI)}$, the next one is in it too.")),
              (r(v[n - 2], lo, "\\le", "<"), "arith", ("Энд шийдийн тоо нэгээр дутуу байна.", "Here there is one solution too few.")),
              (r(lo, lo + 2, "\\le", "<"), "arith", ("Дараагийн шийд хэзээ гарахыг дахин шалгаарай.", "Check again where the next solution comes."))],
             (f"Эерэг шийдүүд дарааллаараа ${lst}$, ... Яг ${n}$ шийд орохын тулд ${L(lo*PI)}$ завсарт орж, ${L(hi*PI)}$ гадна үлдэнэ.", f"In order, the positive solutions are ${lst}$, ... For exactly ${n}$ of them ${L(lo*PI)}$ must be in the interval and ${L(hi*PI)}$ must stay outside."),
             ("Эхний хэдэн эерэг шийдийг эрэмбэлж бичээрэй.", "List the first few positive solutions in order."), [f"Eq({c.replace('x', ss(z*PI))}, 0)" for z in v])


C6 = [("2\\cos^2 x = 1", "\\cos x = \\pm\\frac{\\sqrt{2}}{2}", Q(1, 4), 2, lambda x: 2 * math.cos(x) ** 2 - 1, "x", 1),
      ("\\sin^2 3x = 1", "\\sin 3x = \\pm 1", Q(1, 6), 3, lambda x: math.sin(3 * x) ** 2 - 1, "3x", 3),
      ("~^2 2x = 1", "~2x = \\pm 1", Q(1, 8), 4, lambda x: math.sin(2 * x) ** 2 - math.cos(2 * x) ** 2, "2x", 2)]


@C.kind("reverse", 4, [0, 1, 2])
def _(i):
    e, h, c, n, f, inner, b = C6[i]
    vs = [c + Q(j, n) for j in range(2 * n)]
    sols(f, 0, 2, vs)
    gen = lambda a, s: f"$x = {L(a*PI)} + {s}$"
    pk = lambda n_: "\\pi k" if n_ == 1 else F("\\pi k", n_)
    inn = {0: ("\\frac{\\pi}{4} + \\frac{\\pi k}{2}"), 1: "\\frac{\\pi}{2} + \\pi k", 2: "\\frac{\\pi}{4} + \\frac{\\pi k}{2}"}[i]
    more = ("", "") if i == 0 else (f": ${inner} = {inn}$",) * 2
    chk = {0: "2*cos(X)**2-1", 1: "sin(3*X)**2-1", 2: "tan(2*X)**2-1"}[i]
    return P(f"${e}$ тэгшитгэлийн бүх шийдийг $x = c + \\frac{{\\pi k}}{{n}}$ хэлбэрийн нэг томьёогоор бичээрэй. $k$ дурын бүхэл тоо, $n$ натурал тоо, $c$ нь хамгийн бага эерэг шийд.", f"Write all solutions of ${e}$ in one formula of the form $x = c + \\frac{{\\pi k}}{{n}}$, where $k$ is any integer, $n$ is a natural number and $c$ is the smallest positive solution.",
             gen(c, pk(n)), [(gen(c, "2\\pi k"), "lost", ("Энэ нь нэг эргэлтэд нэг л шийд өгнө. Бусад нь дутуу байна.", "That gives only one solution in each turn. The others are missing.")),
                             (gen(c, pk(n - 1)) if n != 2 else gen(c, "\\pi k"), "lost", ("Дараалсан хоёр шийдийн хоорондох зайг дахин олоорой.", "Find the distance between two neighbouring solutions again.")),
                             (gen(c, pk(2 * n)), "extra", ("Зай нь хагас болж, тэгшитгэлийг хангахгүй утгууд орж ирлээ.", "The spacing is halved, so values that do not satisfy the equation come in."))],
             (f"${h}$. Нэгж тойрог дээр ийм цэгүүд тэнцүү зайтай{more[0]}. Эндээс $x = {L(c*PI)} + {pk(n)}$.", f"${h}$. On the unit circle these points are equally spaced{more[1]}. So $x = {L(c*PI)} + {pk(n)}$."),
             ("Нэг эргэлт дэх бүх шийдийг нэгж тойрог дээр тэмдэглээрэй.", "Mark all solutions of one turn on the unit circle."), [f"Eq({chk.replace('X', ss(v*PI))}, 0)" for v in vs[:4]])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Долгион өөр графиктай уулзахад", "When a wave meets another graph"),
         ("Зураг дээр шулууныг хөдөлгөж, огтлолцлын тоо хэзээ өөрчлөгдөхийг ажиглаарай.", "Move the line in the picture and watch when the number of common points changes."),
         ("Долгион ба шулуун, парабол, логарифмын графикийн огтлолцлоос шийдийн тоо, байрлалыг олох.", "Find the number and place of solutions from where a wave meets a line, a power or a logarithm graph."),
         ("$f(x) = g(x)$ тэгшитгэлийн шийд бол хоёр графикийн ерөнхий цэгийн $x$ координат. Долгион $-1$-ээс бага, $1$-ээс их утга авахгүй.", "A solution of $f(x) = g(x)$ is the $x$-coordinate of a common point of the two graphs. A sine or cosine is never less than $-1$ or more than $1$."))


@D.kind("figure", 1, [(Q(1, 6), Q(7, 6), r3), (Q(2, 3), Q(5, 3), -r3 / 3), (Q(3, 4), Q(7, 4), Q(-1))])
def _(p, q, a):
    s, c, _ = T(p)
    assert sp.simplify(a * s - c) == 0
    sols(lambda x: float(a) * math.sin(x) - math.cos(x), 0, 2, [p, q])
    nod = " Хариунд хуваарь язгуургүй байна." if a.has(r3) and a != r3 else ""
    noe = " Leave no root in the denominator." if a.has(r3) and a != r3 else ""
    return P(f"Зурагт $y = \\cos x$ ба $y = a\\sin x$ функцийн график $P$ цэгт огтлолцжээ. Хоёр дахь нь цэнхэр. $P$ цэгийн $x$ координат ${L(p*PI)}$. $a$-г яг олоорой.{nod}", f"In the figure the graphs of $y = \\cos x$ and $y = a\\sin x$ meet at $P$. The second one is blue. The $x$-coordinate of $P$ is ${L(p*PI)}$. Find the exact value of $a$.{noe}",
             m(a), [(m(sp.radsimp(1 / a)) if a != -1 else "$1$", "arith", ("Синус ба косинусын байрыг сольсон эсвэл тэмдгийг мартжээ. $a$ нь синусыг үржүүлж байна.", "The sine and the cosine were swapped or a sign was lost. The factor $a$ multiplies the sine.")),
                    (m(-a) if a != -1 else m(r2), "arith", (f"Тэмдгийг шалгаарай. $x = {L(p*PI)}$ үед синус, косинусын тэмдэг ямар вэ?", f"Check the sign. What signs do the sine and the cosine have at $x = {L(p*PI)}$?") if a != -1 else
                     ("Синусын утгаас косинусын утгыг хасжээ. $a$-г олохдоо косинусын утгыг синусын утгад хуваана.", "The cosine was subtracted from the sine. To find $a$, divide the value of the cosine by the value of the sine.")),
                    (m(c), "arith", ("Энэ нь $P$ цэгийн $y$ координат.", "That is the $y$-coordinate of $P$.")), (m(s), "arith", (f"Энэ нь $\\sin{L(p*PI)}$-ийн утга.", f"That is the value of $\\sin{L(p*PI)}$."))],
             (f"$P$ цэгт $a\\sin{L(p*PI)} = \\cos{L(p*PI)}$, өөрөөр хэлбэл $a \\cdot {L(s)} = {L(c)}$. Эндээс $a = {L(a)}$.", f"At $P$, $a\\sin{L(p*PI)} = \\cos{L(p*PI)}$, that is $a \\cdot {L(s)} = {L(c)}$. So $a = {L(a)}$."),
             ("Ерөнхий цэгт хоёр функцийн утга тэнцүү.", "At a common point the two functions have the same value."), [f"Eq(simplify({ss(a)}*sin({ss(p*PI)})), cos({ss(p*PI)}))"],
             fig=G([math.cos, lambda x: float(a) * math.sin(x)], 0, 2, Q(1, 2), (-2, 2), nox=True, noy=True, blue=(1,), lab=[(1.85, 1.3, "cos x"), {r3: (.88, 1.5, "a sin x"), -r3 / 3: (1.4, .95, "a sin x"), Q(-1): (1.4, 1.35, "a sin x")}[a]], pts={"P": (p, float(c))}))


D2 = [("(x - 2)\\sin x > 0", "0 < x < 2\\pi", (Q(2), PI), lambda x: (x - 2) * math.sin(x) > 0, 2 * math.pi, [(2, 2 * PI), (0, PI), (PI, 2 * PI)],
       ("$\\sin x$ нь $0 < x < \\pi$ үед эерэг, $\\pi < x < 2\\pi$ үед сөрөг. $x - 2$ нь $x > 2$ үед эерэг, $x < 2$ үед сөрөг. $2 < \\pi$ тул хоёулаа зөвхөн $2 < x < \\pi$ үед эерэг. Хоёулаа сөрөг байх $x$ алга.", "$\\sin x$ is positive for $0 < x < \\pi$ and negative for $\\pi < x < 2\\pi$. $x - 2$ is positive for $x > 2$ and negative for $x < 2$. As $2 < \\pi$, both are positive only for $2 < x < \\pi$. They are never both negative."), ["2 < pi", "(3-2)*sin(3) > 0", "(1-2)*sin(1) < 0", "(4-2)*sin(4) < 0"]),
      ("(4 - x)\\sin x < 0", "0 < x < 2\\pi", (PI, Q(4)), lambda x: (4 - x) * math.sin(x) < 0, 2 * math.pi, [(PI, 2 * PI), (4, 2 * PI), (0, 4)],
       ("$\\sin x$ нь $0 < x < \\pi$ үед эерэг, $\\pi < x < 2\\pi$ үед сөрөг. $4 - x$ нь $x < 4$ үед эерэг, $x > 4$ үед сөрөг. $\\pi < 4$ тул тэмдгүүд зөвхөн $\\pi < x < 4$ үед өөр байна.", "$\\sin x$ is positive for $0 < x < \\pi$ and negative for $\\pi < x < 2\\pi$. $4 - x$ is positive for $x < 4$ and negative for $x > 4$. As $\\pi < 4$, the signs differ only for $\\pi < x < 4$."), ["pi < 4", "(4-Rational(7,2))*sin(Rational(7,2)) < 0", "(4-5)*sin(5) > 0", "(4-1)*sin(1) > 0"]),
      ("(x - 1)\\cos x > 0", "0 < x < \\frac{3\\pi}{2}", (Q(1), PI / 2), lambda x: (x - 1) * math.cos(x) > 0, 1.5 * math.pi, [(0, PI / 2), (1, 3 * PI / 2), (PI / 2, 3 * PI / 2)],
       ("$\\cos x$ нь $0 < x < \\frac{\\pi}{2}$ үед эерэг, $\\frac{\\pi}{2} < x < \\frac{3\\pi}{2}$ үед сөрөг. $x - 1$ нь $x > 1$ үед эерэг, $x < 1$ үед сөрөг. $1 < \\frac{\\pi}{2}$ тул хоёулаа зөвхөн $1 < x < \\frac{\\pi}{2}$ үед эерэг. Хоёулаа сөрөг байх $x$ алга.", "$\\cos x$ is positive for $0 < x < \\frac{\\pi}{2}$ and negative for $\\frac{\\pi}{2} < x < \\frac{3\\pi}{2}$. $x - 1$ is positive for $x > 1$ and negative for $x < 1$. As $1 < \\frac{\\pi}{2}$, both are positive only for $1 < x < \\frac{\\pi}{2}$. They are never both negative."), ["1 < pi/2", "(Rational(5,4)-1)*cos(Rational(5,4)) > 0", "(Rational(1,2)-1)*cos(Rational(1,2)) < 0", "(3-1)*cos(3) < 0"])]


@D.kind("multi-step", 2, [0, 1, 2])
def _(i):
    e, iv, a, test, hi, w, why, chk = D2[i]
    where(test, 0, hi, lambda x: float(a[0]) < x < float(a[1]))
    r = lambda p: iq(p[0], p[1], "<", "<")
    return P(f"${iv}$ үед ${e}$ тэнцэтгэл бишийг бодоорой. Хариуг $x$-ийн давхар тэнцэтгэл бишээр бичээрэй.", f"Solve ${e}$ for ${iv}$. Write the answer as a double inequality in $x$.",
             r(a), [(r(p), "arith", ("Энэ завсрын хэсэг бүрээс нэг тоо авч хоёр үржигдэхүүний тэмдгийг шалгаарай.", "Take a number from each part of this interval and check the signs of the two factors.")) for p in w], why,
             ("Үржигдэхүүн бүр тэмдгээ хаана сольдгийг тоон шулуун дээр тэмдэглээрэй. $\\pi \\approx 3.14$.", "Mark on a number line where each factor changes its sign. $\\pi \\approx 3.14$."), chk)


D3 = [(math.sin, "\\sin x", "", 0, Q(5, 6), (Q(1, 2), 1), (0, 1), 1, Q(1, 6), ("\\frac{5\\pi}{6}", "\\frac{1}{2}"), (Q(1, 2), Q(1)), "l"),
      (lambda x: 2 * math.cos(x), "2\\cos x", "", 0, Q(5, 3), (-2, 1), (-2, 2), 2, Q(1, 3), ("\\frac{5\\pi}{3}", "1"), (-2, 1), "r"),
      (lambda x: 4 * math.sin(x), "4\\sin x", "", -Q(1, 6), Q(1), (0, 4), (-2, 4), 4, Q(1, 6), ("\\pi", "0"), (0, 4), "l")]


@D.kind("figure", 3, [0, 1, 2])
def _(i):
    f, e, _, lo, hi, (a, b), yr, amp, st, (xe, ye), _, closed = D3[i]
    l, r = ("\\le", "<") if closed == "l" else ("<", "\\le")

    def count(k):
        n, c = 6000, 0
        v = [f(math.pi * (float(lo) + float(hi - lo) * j / n)) - k for j in range(n + 1)]
        for j in range(n):
            if v[j] * v[j + 1] < 0:
                c += 1
        return c
    for j in range(1, 60):
        k = yr[0] - .5 + (yr[1] - yr[0] + 1) * (j + .31) / 60
        assert (count(k) == 2) == (float(a) < k < float(b)), (k, count(k))
    iv = f"{L(lo*PI)} \\le x \\le {L(hi*PI)}"
    edge = a if closed == "l" else b
    far = b if closed == "l" else a
    end = ({0: ("Шулуун доошлоод баруун төгсгөлөөс доогуур орвол зөвхөн нэг шийд үлдэнэ", "If the line goes below the right end, only one solution is left"), 1: ("Шулуун дээшлээд баруун төгсгөлөөс дээгүүр гарвал зөвхөн нэг шийд үлдэнэ", "If the line goes above the right end, only one solution is left"), 2: ("Шулуун доошлоод баруун төгсгөлөөс доогуур орвол зөвхөн нэг шийд үлдэнэ эсвэл шийдгүй болно", "If the line goes below the right end, one solution or none is left")})[i]
    tip = ("оргилд", "the peak") if closed == "l" else ("хотгорт", "the trough")
    R_ = lambda p, q, x, y: iq(p, q, x, y, "k")
    return P(f"Зурагт $y = {e}$ функцийн графикийг зөвхөн ${iv}$ үед өгчээ. Энэ завсарт ${e} = k$ тэгшитгэл яг $2$ шийдтэй байх $k$-гийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graph of $y = {e}$ only for ${iv}$. Write, as a double inequality, all values of $k$ for which ${e} = k$ has exactly $2$ solutions on this interval.",
             R_(a, b, l, r),
             [(R_(a, b, "\\le", "\\le"), "ends", (f"$k = {L(far)}$ үед шулуун графикт зөвхөн {tip[0]} хүрнэ. Нэг шийд гарна.", f"For $k = {L(far)}$ the line only touches the graph at {tip[1]}. That gives one solution.")),
              (R_(a, b, "<", "<"), "ends", (f"$k = {L(edge)}$ үед графикийн баруун төгсгөл шулуун дээр байна. Энэ цэг бас шийд.", f"For $k = {L(edge)}$ the right end of the graph is on the line. That point is a solution too.")),
              (R_(yr[0] if closed == "l" and i == 0 else -amp, amp, l, r), "arith", ("График завсрын төгсгөлд тасарч байна. Төгсгөлийн цэгийн өндрийг олоорой.", "The graph stops at the end of the interval. Find the height of its end point."))],
             (f"$x = {xe}$ төгсгөлд $y = {ye}$. {end[0]}. {'Оргилын' if closed == 'l' else 'Хотгорын'} өндөр ${L(far)}$, тэнд шийд нэг болно. Тиймээс ${L(a)} {l} k {r} {L(b)}$.", f"At the end $x = {xe}$ the value is $y = {ye}$. {end[1]}. The height of {tip[1]} is ${L(far)}$, and there the solutions become one. So ${L(a)} {l} k {r} {L(b)}$."),
             ("Графикийн баруун төгсгөлийн цэгийн өндрийг эхлээд олоорой.", "First find the height of the right end of the graph."),
             [f"Eq({ {0:'sin(5*pi/6)',1:'2*cos(5*pi/3)',2:'4*sin(pi)'}[i] }, {ss(edge)})", f"Eq({ {0:'sin(pi/2)',1:'2*cos(pi)',2:'4*sin(pi/2)'}[i] }, {ss(far)})"],
             fig=G([f], lo, hi, st, yr, ys=1, h=4.6))


@D.kind("figure", 3, [("sin", 2, 1, 1, 3, (0, 4)), ("cos", 3, -1, 2, 4, (0, 5)), ("sin", 4, -1, 3, 5, (0, 6))])
def _(f, a, d, small, big_, yr):
    F_ = getattr(math, f)
    g = lambda x: abs(a * F_(x) + d)

    def cnt(k):
        v = [g(2 * math.pi * (j + .237) / 9001) - k for j in range(9002)]
        return sum(v[j] * v[j + 1] < 0 for j in range(9001))
    for k in (.05, small * .5, small - .05):
        assert cnt(k) == 4, (k, cnt(k))
    for k in (small + .05, big_ - .05):
        assert cnt(k) == 2
    e = f"\\left|{wv(a, f, 1, d)}\\right|"
    R_ = lambda p, q, x, y: iq(p, q, x, y, "k")
    return P(f"Зурагт $y = {e}$ функцийн графикийг өгчээ. $0 \\le x < 2\\pi$ үед ${e} = k$ тэгшитгэл яг $4$ шийдтэй байх $k$-гийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graph of $y = {e}$. Write, as a double inequality, all values of $k$ for which ${e} = k$ has exactly $4$ solutions for $0 \\le x < 2\\pi$.",
             R_(0, small, "<", "<"), [(R_(0, small, "\\le", "<"), "ends", ("$k = 0$ үед шийд $2$ байна.", "For $k = 0$ there are $2$ solutions.")), (R_(0, small, "<", "\\le"), "ends", (f"$k = {small}$ үед шулуун намхан оргилд хүрэх тул шийд $3$ болно.", f"For $k = {small}$ the line touches the lower peak, so there are $3$ solutions.")),
                                          (R_(0, big_, "<", "<"), "arith", (f"${small}$-ээс дээш шулуун намхан оргилыг огтлохгүй. Тэнд $2$ шийд үлдэнэ.".replace(f"${small}$-ээс дээш", f"$y = {small}$ өндрөөс дээш"), f"Above the height $y = {small}$ the line no longer cuts the lower peak. Only $2$ solutions are left."))],
             (f"${wv(a, f, 1, d)}$ нь ${d-a}$ ба ${d+a}$ хоёрын хооронд хэлбэлзэнэ. Абсолют утга авахад ${small}$ ба ${big_}$ өндөртэй хоёр оргил гарна. Шулуун хоёуланг нь огтлохын тулд $k$ нь $0$ ба ${small}$ хоёрын хооронд байна.", f"${wv(a, f, 1, d)}$ swings between ${d-a}$ and ${d+a}$. With the absolute value there are two peaks, of heights ${small}$ and ${big_}$. The line cuts both of them when $k$ is between $0$ and ${small}$."),
             ("Хэвтээ шулууныг $x$ тэнхлэгээс дээш аажмаар хөдөлгөөрэй.", "Move a horizontal line slowly up from the $x$-axis."), [f"Eq(Min(Abs({a}+({d})), Abs(-{a}+({d}))), {small})", f"Eq(Max(Abs({a}+({d})), Abs(-{a}+({d}))), {big_})"],
             fig=G([g], 0, 2, Q(1, 2), yr))


D5 = [("\\sqrt{x}", lambda x: math.sqrt(x), 3, Q(9), "$9$", (0, 12), 3, [("$3$", ("$\\sqrt{x} = 3$ болно. $x$-ийг олохын тулд квадрат зэрэгт дэвшүүлнэ.", "Then $\\sqrt{x} = 3$. Square it to find $x$.")), ("$36$", ("Тэг хоорондын зайг $2\\pi$ гэж авчээ. Синус $\\pi$ тутам тэг болно.", "The zeros were taken $2\\pi$ apart. The sine is zero every $\\pi$.")), ("$\\sqrt{3}$", ("Квадрат зэрэгт дэвшүүлэхийн оронд язгуур гаргажээ.", "A root was taken instead of squaring."))], "sqrt(9)", 3),
      ("x^2", lambda x: x * x, 5, sp.sqrt(5), "$\\sqrt{5}$", (0, Q(5, 2)), 5, [("$5$", ("$x^2 = 5$ болно. $x$-ийг олох үлджээ.", "Then $x^2 = 5$. It remains to find $x$.")), ("$\\sqrt{10}$", ("Тэг хоорондын зайг $2\\pi$ гэж авчээ. Синус $\\pi$ тутам тэг болно.", "The zeros were taken $2\\pi$ apart. The sine is zero every $\\pi$.")), ("$25$", ("Язгуур гаргахын оронд квадрат зэрэгт дэвшүүлжээ.", "It was squared instead of taking a root."))], "sqrt(5)**2", 5),
      ("2^x", lambda x: 2 ** x, 4, sp.log(5, 2), "$\\log_2 5$", (0, Q(13, 5)), 5, [("$5$", ("$2^x = 5$ болно. $x$-ийг олох үлджээ.", "Then $2^x = 5$. It remains to find $x$.")), ("$2$", ("Энэ нь $2^x = 4$ байх цэг. $x > 0$ үед эхний тэг $2^x = 2$ байхад гарна.", "That is where $2^x = 4$. For $x > 0$ the first zero comes when $2^x = 2$.")), ("$\\log_2 6$", ("Нэгээр илүү тоолжээ. $x > 0$ үед $2^x$ нь $1$-ээс их тул эхний тэг $2^x = 2$ байхад гарна.", "One too many was counted. For $x > 0$, $2^x$ is more than $1$ and the first zero comes when $2^x = 2$."))], "2**(log(5)/log(2))", 5)]


@D.kind("figure", 3, [0, 1, 2])
def _(i):
    e, u, n, ans, a, xr, val, w, c, v = D5[i]
    f = lambda x: math.sin(math.pi * u(x))
    x0 = float(ans)
    z = [j for j in range(1, 40000) if f(j / 10000 * float(xr[1]) / 4 + 1e-7) * f((j + 1) / 10000 * float(xr[1]) / 4 + 1e-7) < 0]
    roots = [(j + .5) / 40000 * float(xr[1]) for j in z if j > 3]
    assert abs(roots[n - 1] - x0) < 1e-3, (roots[:6], x0)
    first = {0: "1", 1: "1", 2: "2"}[i]
    return P(f"Зурагт $y = \\sin\\left(\\pi \\cdot {e}\\right)$ функцийн графикийг өгчээ. $x > 0$ үед график $x$ тэнхлэгтэй огтлолцох ${n}$ дахь цэг нь $A$. $A$ цэгийн $x$ координатыг яг олоорой.", f"The figure shows the graph of $y = \\sin\\left(\\pi \\cdot {e}\\right)$. For $x > 0$ the graph meets the $x$-axis many times. Counted from the left, $A$ is meeting point number ${n}$. Find the exact $x$-coordinate of $A$.",
             a, [(t, "arith", fb) for t, fb in w],
             (f"Синус $\\pi$-ийн бүхэл үржвэр дээр тэг болно. Тиймээс ${e}$ бүхэл тоо байна. $x > 0$ үед эхний утга нь ${first}$, ${n}$ дахь утга нь ${v}$. ${e} = {v}$ тэгшитгэлээс {a}.", f"The sine is zero at integer multiples of $\\pi$, so ${e}$ is an integer. For $x > 0$ its first such value is ${first}$ and value number ${n}$ is ${v}$. From ${e} = {v}$ the answer is {a}."),
             (f"${e}$ ямар тоо байхад синус тэг болох вэ?", f"For what values of ${e}$ is the sine zero?"), [f"Eq(simplify({c}), {v})", f"Eq(sin(pi*{v}), 0)"],
             fig=G([f], xr[0], xr[1], Q(xr[1], 5), (-1.5, 1.5), pi=False, nox=True, noy=True, ys=1.5, pts={"A": (x0, 0)}, h=3.6))


D6 = [("sin", 5, 5), ("cos", 3, 3), ("sin", 7, 7)]


@D.kind("figure", 4, D6)
def _(f, base, ans):
    F_ = getattr(math, f)
    g = lambda x: F_(math.pi * x) - math.log(x, base)
    n = 60000
    xs_ = [(1 / base) * .8 + (base * 1.05 - .8 / base) * (j + .311) / n for j in range(n + 1)]
    v = [g(x) for x in xs_]
    r = [xs_[j] for j in range(n) if v[j] * v[j + 1] < 0]
    assert len(r) == ans, r
    # no near miss: every local extreme of the difference is clearly away from zero
    assert all(abs(v[j]) > .02 for j in range(1, n) if (v[j] - v[j - 1]) * (v[j + 1] - v[j]) < 0), base
    whole = (f"$x = 1$ үед $0 = 0$: нэг шийд" , "at $x = 1$, $0 = 0$: one solution") if f == "sin" else ("$\\frac{1}{2} < x < 1$ үед косинус $0$-ээс $-1$ хүртэл буурч, логарифм сөрөг: нэг шийд", "for $\\frac{1}{2} < x < 1$ the cosine falls from $0$ to $-1$ and the logarithm is negative: one solution")
    arches = (ans - 1) // 2
    tops = (f"долгион тэнхлэгээс дээш гарсан ${arches}$ нумтай, логарифмын график нум бүрийг хоёр удаа огтолно", f"the wave has ${arches}$ arches above the axis and the logarithm graph cuts each of them twice") if arches > 1 else ("долгион тэнхлэгээс дээш гарсан нэг нумтай, логарифмын график түүнийг хоёр удаа огтолно", "the wave has one arch above the axis and the logarithm graph cuts it twice")
    return P(f"Зурагт $y = \\log_{base} x$ функцийн графикийг өгчээ. $\\{f} \\pi x = \\log_{base} x$ тэгшитгэл хэдэн шийдтэй вэ? Долгионыг өөрөө нэмж зураарай.", f"The figure shows the graph of $y = \\log_{base} x$. How many solutions does $\\{f} \\pi x = \\log_{base} x$ have? Add the wave yourself.",
             f"${ans}$", [(f"${ans-1}$", "lost", ("$x \\le 1$ байх шийдийг мартжээ.", "The solution with $x \\le 1$ was forgotten.")), (f"${arches+1}$", "lost", ("Долгионы тэнхлэгээс дээш гарсан нум бүр дээр нэг шийд тоолжээ. Логарифмын график ийм нумын өсөх, буурах хэсгийг хоёуланг нь огтолно.", "One solution was counted on each arch of the wave above the axis. The logarithm graph cuts both the rising and the falling side of such an arch.")), (f"${ans+1}$", "extra", (f"$x = {base}$ үед логарифм $1$ боловч долгион тэнд $1$ биш.", f"At $x = {base}$ the logarithm is $1$, but the wave is not $1$ there.")), (f"${ans+2}$", "extra", (f"$x > {base}$ үед логарифм $1$-ээс их тул шийд байхгүй.", f"For $x > {base}$ the logarithm is more than $1$, so there are no solutions there."))],
             (f"Долгион $1$-ээс хэтрэхгүй тул $x \\le {base}$. {whole[0][0].upper() + whole[0][1:]}. $1 < x < {base}$ үед {tops[0]}. Нийт $1 + 2 \\cdot {arches} = {ans}$.", f"The wave is never more than $1$, so $x \\le {base}$. {whole[1][0].upper() + whole[1][1:]}. For $1 < x < {base}$ {tops[1]}. In all $1 + 2 \\cdot {arches} = {ans}$."),
             (f"$\\log_{base} x = 1$ байх цэгийн баруун талд шийд байж болох уу?", f"Can there be a solution to the right of the point where $\\log_{base} x = 1$?"), [f"Eq(log({base},{base}), 1)", f"Eq(1+2*{arches}, {ans})"] + [f"{f}(pi*{ss(x)}) > log({ss(x)})/log({base})" for x in ({5: (Q(5, 2), Q(9, 2)), 3: (Q(2),), 7: (Q(5, 2), Q(9, 2), Q(13, 2))}[base])],
             fig=G([lambda x: math.log(x, base) if x > 0 else None], 0, base + 1, 1, (-2, 2), pi=False, h=4.4))


D7 = [("x\\sin x", lambda x: x * math.sin(x), "x", 1, [Q(1, 2), Q(5, 2)], "\\sin x = 1", (0, 3), [([Q(1, 2), Q(3, 2)], 0), ([1, 2], 1), ([Q(1, 2), 1], 2)], "x*sin(x)-x"),
      ("x\\cos x", lambda x: x * math.cos(x), "-x", -1, [Q(1), Q(3)], "\\cos x = -1", (0, Q(7, 2)), [([1, 2], 0), ([Q(1, 2), Q(3, 2)], 1), ([2, 4], 3)], "x*cos(x)+x"),
      ("x\\sin 2x", lambda x: x * math.sin(2 * x), "x", 1, [Q(1, 4), Q(5, 4)], "\\sin 2x = 1", (0, Q(3, 2)), [([Q(1, 4), Q(3, 4)], 0), ([Q(1, 2), 1], 1), ([Q(1, 2), Q(5, 2)], 2)], "x*sin(2*x)-x")]


@D.kind("figure", 3, [0, 1, 2])
def _(i):
    e, f, l, s, v, h, xr, w, c = D7[i]
    sols(lambda x: (f(x) - s * x) / x if x > 1e-3 else 1, 0, xr[1], v, hi_in=True)
    M = float(xr[1]) * math.pi
    top = math.ceil(M)
    FB = [("Эдгээрийн нэгэнд график $y = x$, нөгөөд нь $y = -x$ шулуунд хүрнэ. Асуусан шулуунаа шалгаарай.", "At one of these the graph touches $y = x$ and at the other $y = -x$. Check the line asked for."),
          ("Энд график $x$ тэнхлэгийг огтолж байна.", "There the graph crosses the $x$-axis."),
          ("Утга бүрийг орлуулж шалгаарай.", "Substitute both values and check."),
          ("Эдгээр цэгт график $y = x$ шулуунд хүрнэ. Асуусан шулуунаа шалгаарай.", "At these points the graph touches $y = x$. Check the line asked for.")]
    li = lambda q: "$" + "$, $".join("x = " + L(Q(z) * PI) for z in q) + "$"
    return P(f"Зурагт $x > 0$ үеийн $y = {e}$ функцийн график, мөн цэнхэр $y = x$ ба $y = -x$ шулууныг өгчээ. График $y = {l}$ шулуунтай уулзах эхний хоёр цэг нь $A$, $B$. Энэ хоёр цэгийн $x$ координатыг олоорой.", f"The figure shows the graph of $y = {e}$ for $x > 0$ and, in blue, the lines $y = x$ and $y = -x$. $A$ and $B$ are the first two points where the graph meets the line $y = {l}$. Find the $x$-coordinates of these two points.",
             xs(v), [(xs(p), "arith", FB[k]) for p, k in w],
             (f"Уулзах цэгт ${e} = {l}$. $x > 0$ тул $x$-д хувааж болно: ${h}$. Хамгийн бага хоёр эерэг шийд нь {xs(v)}.", f"At a meeting point ${e} = {l}$. As $x > 0$, we may divide by $x$: ${h}$. The two smallest positive solutions are {xs(v)}."),
             (f"${e} = {l}$ тэгшитгэлийн хоёр талыг $x$-д хуваагаарай.", f"Divide both sides of ${e} = {l}$ by $x$."), [f"Eq({c.replace('x', ss(z*PI))}, 0)" for z in v],
             fig=G([f], 0, xr[1], Q(1, 2) if i != 2 else Q(1, 4), (-top, top), ys=top, nox=True, noy=True, lab=[(float(xr[1]) * .45, .45 * M + .22 * top, "y = x"), (float(xr[1]) * .66, -.66 * M - .2 * top, "y = −x")], more=[(0, 0, xr[1], M, {"color": "blue"}), (0, 0, xr[1], -M, {"color": "blue"})], pts={"A": (v[0], s * float(v[0]) * math.pi), "B": (v[1], s * float(v[1]) * math.pi)}))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Адилтгалыг ажиллуулах", "Putting identities to work"),
         ("Бүх илэрхийллийг синус, косинусаар бичээд $\\sin^2 x + \\cos^2 x = 1$ адилтгалыг хайгаарай.", "Write everything with sines and cosines and look for $\\sin^2 x + \\cos^2 x = 1$."),
         ("Үндсэн адилтгалыг зай, тойрог, график, завсартай холбож ашиглах.", "Use the basic identities together with distances, circles, graphs and intervals."),
         ("$\\sin^2 x + \\cos^2 x = 1$, $~x = \\frac{\\sin x}{\\cos x}$, $\\sqrt{u^2} = |u|$.", "$\\sin^2 x + \\cos^2 x = 1$, $~x = \\frac{\\sin x}{\\cos x}$, $\\sqrt{u^2} = |u|$."))
E.method = (tg(E.method[0], 0), tg(E.method[1], 1))

E1 = [("A(\\sin t,\\ \\cos t)", "B(2\\cos t,\\ -2\\sin t)", sp.sqrt(5), "(\\sin t - 2\\cos t)^2 + (\\cos t + 2\\sin t)^2", "5\\sin^2 t + 5\\cos^2 t = 5", ("sin(t)", "cos(t)", "2*cos(t)", "-2*sin(t)"), [(5, 0), (3, 1), (1, 2)]),
      ("A(\\cos t,\\ \\sin t)", "B(-3\\sin t,\\ 3\\cos t)", sp.sqrt(10), "(\\cos t + 3\\sin t)^2 + (\\sin t - 3\\cos t)^2", "10\\cos^2 t + 10\\sin^2 t = 10", ("cos(t)", "sin(t)", "-3*sin(t)", "3*cos(t)"), [(10, 0), (4, 1), (2, 2)]),
      ("A(3\\cos t,\\ 3\\sin t)", "B(4\\sin t,\\ -4\\cos t)", Q(5), "(3\\cos t - 4\\sin t)^2 + (3\\sin t + 4\\cos t)^2", "25\\cos^2 t + 25\\sin^2 t = 25", ("3*cos(t)", "3*sin(t)", "4*sin(t)", "-4*cos(t)"), [(25, 0), (7, 1), (1, 2)])]


@E.kind("multi-step", 2, [0, 1, 2])
def _(i):
    a, b, ans, sq, r, (p, q, u, v), w = E1[i]
    t = sp.Symbol("t")
    assert sp.simplify(sum(sp.sympify(f"({x}-({y}))**2") for x, y in ((p, u), (q, v))) - ans ** 2) == 0
    FB = [("Энэ нь уртын квадрат. Язгуур гаргах үлджээ.", "That is the square of the length. Take the root."), ("Координатын эх хүртэлх хоёр зайг нэмжээ. $A$, $B$, координатын эх нэг шулуун дээр байх албагүй.", "The two distances from the origin were added. $A$, $B$ and the origin need not be on one line."), ("Координатын эх хүртэлх хоёр зайг хасжээ. Зайны томьёог хэрэглээрэй.", "The two distances from the origin were subtracted. Use the distance formula.")]
    return P(f"${a}$ ба ${b}$ цэгийн хоорондох зай $t$ дурын бодит тоо байхад тогтмол байна. $AB$-ийн уртыг олоорой.".replace("$AB$-ийн уртыг", "$AB$ хэрчмийн уртыг"), f"The distance between the points ${a}$ and ${b}$ is the same for every real number $t$. Find the length $AB$.",
             m(ans), [(f"${x}$", "arith", FB[k]) for x, k in w],
             (f"$AB^2 = {sq}$. Хаалтуудыг нээхэд $\\sin t\\cos t$-тэй гишүүд устаж, ${r}$ үлдэнэ. $AB = {L(ans)}$.".replace("$\\sin t\\cos t$-тэй", "$\\sin t\\cos t$ агуулсан"), f"$AB^2 = {sq}$. When the brackets are opened, the terms with $\\sin t\\cos t$ cancel and ${r}$ is left. $AB = {L(ans)}$."),
             ("Хоёр цэгийн хоорондох зайны томьёог хэрэглээрэй.", "Use the formula for the distance between two points."),
             [f"Eq(simplify((({p})-({u}))**2+(({q})-({v}))**2), {ss(ans**2)})"])


E2 = [("\\frac{\\cos^2 x}{1 - \\sin x}", "\\frac{1 - \\sin^2 x}{1 - \\sin x} = 1 + \\sin x", Q(1, 2), 2, "\\sin x = 1", "cos(x)**2/(1-sin(x))", "1+sin(x)", 0),
      ("\\frac{\\sin^2 x}{1 + \\cos x}", "\\frac{1 - \\cos^2 x}{1 + \\cos x} = 1 - \\cos x", Q(1), 2, "\\cos x = -1", "sin(x)**2/(1+cos(x))", "1-cos(x)", 0),
      ("\\frac{\\cos^2 x}{1 + \\sin x} + 1", "\\frac{1 - \\sin^2 x}{1 + \\sin x} + 1 = 2 - \\sin x", Q(3, 2), 3, "\\sin x = -1", "cos(x)**2/(1+sin(x))+1", "2-sin(x)", 1)]


@E.kind("multi-step", 3, [0, 1, 2])
def _(i):
    e, s, p, y, c, chk, sim, at0 = E2[i]
    g = sp.lambdify(sp.Symbol("x"), sp.sympify(chk), "math")
    assert abs(g(float(p) * math.pi + 1e-4) - y) < 1e-6
    return P(f"$0 \\le x \\le 2\\pi$ үед $y = {e}$ функцийн график гөлгөр долгион боловч нэг цэг нь дутуу, өөрөөр хэлбэл цоорхойтой. Энэ цоорхойн координатыг бичээрэй.", f"For $0 \\le x \\le 2\\pi$ the graph of $y = {e}$ is a smooth wave with one point missing, a hole. Write the coordinates of the hole.",
             pr(p * PI, y), [(pr(p * PI, at0), "arith", ("Хуваарь тэг болоход утгыг тэг гэж авчээ. Илэрхийллийг хялбарчилж, цоорхойн өндрийг олоорой.", "The fraction was given the value zero where its denominator is zero. Simplify first and find the height of the hole.")),
                             (pr((p + 1) * PI if p < 1 else (p - 1) * PI, y - 2 if y == 2 else 1), "arith", ("Энэ цэгт хуваарь тэг биш тул график тасрахгүй.", "At this point the denominator is not zero, so the graph has no hole.")),
                             (pr(p * PI, y - 1), "arith", ("Хялбарчилсан функцийн энэ $x$ дээрх утгыг дахин тооцоорой.", "Work out again the value of the simplified function at this $x$."))],
             (f"${s}$, гэхдээ хуваарь тэг байж болохгүй. ${c}$ үед буюу $x = {L(p*PI)}$ дээр функц тодорхойлогдохгүй. Тэнд долгионы өндөр ${y}$ байх байсан.", f"${s}$, but the denominator must not be zero. When ${c}$, that is at $x = {L(p*PI)}$, the function is undefined. The wave would have the height ${y}$ there."),
             ("Хүртвэрийг хуваарийн илэрхийллээр бичиж, хураагаарай.", "Write the numerator with the expression in the denominator and cancel."), [f"Eq(simplify({chk}-({sim})), 0)", f"Eq({sim.replace('x', ss(p*PI))}, {y})"])


E3 = [("\\sqrt{1 - \\cos^2 x} = -\\sin x", "0 < x \\le 2\\pi", (1, 2), lambda x: abs(math.sin(x)) + math.sin(x), (0, 2), ("\\sin x", "\\sin x \\le 0"), [(0, 1), (Q(1, 2), Q(3, 2)), (Q(3, 2), 2)], ["Eq(sqrt(1-cos(7*pi/6)**2), -sin(7*pi/6))", "Ne(sqrt(1-cos(pi/6)**2), -sin(pi/6))", "Eq(sin(pi), 0)"]),
      ("\\sqrt{1 - \\sin^2 x} = -\\cos x", "0 \\le x \\le 2\\pi", (Q(1, 2), Q(3, 2)), lambda x: abs(math.cos(x)) + math.cos(x), (0, 2), ("\\cos x", "\\cos x \\le 0"), [(1, 2), (0, 1), (Q(1, 2), 1)], ["Eq(sqrt(1-sin(pi)**2), -cos(pi))", "Ne(sqrt(1-sin(pi/3)**2), -cos(pi/3))", "Eq(cos(pi/2), 0)"]),
      ("\\sqrt{1 - \\sin^2 x} = \\cos x", "-\\pi \\le x \\le \\pi", (-Q(1, 2), Q(1, 2)), lambda x: abs(math.cos(x)) - math.cos(x), (-1, 1), ("\\cos x", "\\cos x \\ge 0"), [(-1, 1), (0, 1), (0, Q(1, 2))], ["Eq(sqrt(1-sin(-pi/3)**2), cos(-pi/3))", "Ne(sqrt(1-sin(2*pi/3)**2), cos(2*pi/3))", "Eq(cos(pi/2), 0)"])]


@E.kind("reverse", 3, [0, 1, 2])
def _(i):
    e, iv, (a, b), t, (lo, hi), (f, cond), w, chk = E3[i]
    where(lambda x: abs(t(x)) < 1e-9, lo * math.pi, hi * math.pi, lambda x: float(a) * math.pi <= x <= float(b) * math.pi)
    r = lambda p, q: iq(p * PI, q * PI)
    return P(f"${iv}$ үед ${e}$ тэнцэтгэлийг хангах $x$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"Write, as a double inequality, all values of $x$ with ${iv}$ for which ${e}$.",
             r(a, b), [(r(*p), "arith", ("Энэ завсраас хэд хэдэн өнцөг аваад баруун талын тэмдгийг шалгаарай. Завсрын бүх хэсэг орсон эсэхийг бас шалгаарай.", "Take a few angles from this interval and check the sign of the right side. Check also that no part is left out.")) for p in w],
             (f"Зүүн тал $\\sqrt{{{f.replace(' x', '')}^2 x}} = |{f}|$. Абсолют утга өгсөн баруун талтай тэнцэхийн тулд ${cond}$ байна. Энэ нь {r(a, b)} үед биелнэ.", f"The left side is $\\sqrt{{{f.replace(' x', '')}^2 x}} = |{f}|$. For the absolute value to equal the given right side we need ${cond}$. That holds for {r(a, b)}."),
             ("Квадрат язгуурын утга хэзээ ч сөрөг байдаггүй.", "The value of a square root is never negative."), chk)


E4 = [("x = 1 + 3\\cos t", "y = -2 + 3\\sin t", (1, -2, 3), ("1+3*cos(t)", "-2+3*sin(t)")), ("x = 2\\cos t - 3", "y = 2\\sin t + 1", (-3, 1, 2), ("2*cos(t)-3", "2*sin(t)+1")), ("x = 4\\sin t", "y = 5 - 4\\cos t", (0, 5, 4), ("4*sin(t)", "5-4*cos(t)"))]


@E.kind("multi-step", 3, [0, 1, 2])
def _(i):
    ex, ey, (h, k, r), (cx, cy) = E4[i]
    br = lambda v, c: f"{v}^2" if c == 0 else f"({v} {sg(-c)})^2"
    eq = lambda h_, k_, r_: f"${br('x', h_)} + {br('y', k_)} = {r_}$"
    ix, iy = (("\\cos t", "\\sin t") if i < 2 else ("\\sin t", "\\cos t"))
    fr = lambda v, c, s=1: F(f"{v} {sg(-c)}" if c else v, r) if s > 0 else F(f"{c} - {v}", r)
    return P(f"$t$ хугацаанд хөдөлж буй цэгийн координат ${ex}$, ${ey}$. Цэг тойргоор хөдөлнө. Энэ тойргийн тэгшитгэлийг $(x - h)^2 + (y - k)^2 = c$ хэлбэрээр бичээрэй.", f"A moving point has the coordinates ${ex}$, ${ey}$ at time $t$. The point moves on a circle. Write the equation of this circle in the form $(x - h)^2 + (y - k)^2 = c$.",
             eq(h, k, r * r), [(eq(h, k, r), "arith", ("Баруун талд радиусын квадрат байна.", "The right side is the square of the radius.")), (eq(-h, -k, r * r), "arith", ("Төвийн координатын тэмдэг эсрэг байна.", "The signs of the coordinates of the centre are reversed.")), (eq(h, k, 1), "arith", (f"${r}$-д хуваасныг баруун талд тооцоогүй байна.".replace(f"${r}$-д", f"${r}$ тоонд"), f"The division by ${r}$ was not carried over to the right side."))],
             (f"${ix} = {fr('x', h)}$, ${iy} = {fr('y', k, 1 if i < 2 else -1)}$. Квадратуудынх нь нийлбэр $1$ тул {eq(h, k, r*r)}.", f"${ix} = {fr('x', h)}$ and ${iy} = {fr('y', k, 1 if i < 2 else -1)}$. Their squares add up to $1$, so {eq(h, k, r*r)}."),
             ("$\\cos t$ ба $\\sin t$-г $x$, $y$-ээр илэрхийлээд квадрат зэрэгт дэвшүүлээрэй.", "Express $\\cos t$ and $\\sin t$ with $x$ and $y$ and square them."), [f"Eq(simplify(({cx}-({h}))**2+({cy}-({k}))**2), {r*r})"])


@E.kind("multi-step", 3, [(4, 1), (5, -1), (8, 1)])
def _(k, s):
    p = Q(1, k)
    ans = 1 + 2 * s * p
    op = "+" if s > 0 else "-"
    assert 2 * p <= 1  # sin x cos x = 1/k is possible
    return P(f"$~x + \\frac{{1}}{{~x}} = {k}$. $(\\sin x {op} \\cos x)^2$ илэрхийллийн утгыг олоорой.", f"$~x + \\frac{{1}}{{~x}} = {k}$. Find the value of $(\\sin x {op} \\cos x)^2$.",
             m(ans), [(m(1 - 2 * s * p), "arith", ("Давхар үржвэрийн тэмдэг буруу байна.", "The sign of the double product is wrong.")), (m(1 + s * p), "arith", ("Квадратыг задлахад $\\sin x\\cos x$ хоёр удаа орно.".replace("задлахад", "нээхэд"), "When the square is opened, $\\sin x\\cos x$ appears twice.")), (m(p), "arith", ("Энэ нь $\\sin x\\cos x$ үржвэрийн утга.", "That is the value of the product $\\sin x\\cos x$."))],
             (f"$~x + \\frac{{1}}{{~x}} = \\frac{{\\sin x}}{{\\cos x}} + \\frac{{\\cos x}}{{\\sin x}} = \\frac{{1}}{{\\sin x\\cos x}}$ тул $\\sin x\\cos x = \\frac{{1}}{{{k}}}$. $(\\sin x {op} \\cos x)^2 = 1 {op} 2\\sin x\\cos x = {L(ans)}$.", f"$~x + \\frac{{1}}{{~x}} = \\frac{{\\sin x}}{{\\cos x}} + \\frac{{\\cos x}}{{\\sin x}} = \\frac{{1}}{{\\sin x\\cos x}}$, so $\\sin x\\cos x = \\frac{{1}}{{{k}}}$. $(\\sin x {op} \\cos x)^2 = 1 {op} 2\\sin x\\cos x = {L(ans)}$."),
             ("Зүүн талыг синус, косинусаар бичээд ерөнхий хуваарьт оруулаарай.", "Write the left side with sine and cosine over a common denominator."), [f"Eq(simplify(tan(x)+1/tan(x)-1/(sin(x)*cos(x))), 0)", f"Eq(1+({2*s})*Rational(1,{k}), {ss(ans)})"])


E6 = [("Хэрэв $0 < x < \\frac{\\pi}{2}$ бол $\\sin x + \\cos x > 1$.", "If $0 < x < \\frac{\\pi}{2}$, then $\\sin x + \\cos x > 1$.", AL,
       {"sometimes": ("Нийлбэрийг квадрат зэрэгт дэвшүүлээд $1$-тэй жишээрэй.", "Square the sum and compare it with $1$."), "never": ("$x = \\frac{\\pi}{4}$ гэж шалгаарай.", "Test $x = \\frac{\\pi}{4}$.")},
       ("$(\\sin x + \\cos x)^2 = 1 + 2\\sin x\\cos x$. $0 < x < \\frac{\\pi}{2}$ үед хоёулаа эерэг тул энэ нь $1$-ээс их. Нийлбэр өөрөө эерэг учраас мөн $1$-ээс их.", "$(\\sin x + \\cos x)^2 = 1 + 2\\sin x\\cos x$. For $0 < x < \\frac{\\pi}{2}$ both are positive, so this is more than $1$. The sum itself is positive, so it is also more than $1$."),
       ("Нийлбэрийн квадрат ямар байх вэ?", "What is the square of the sum?"), ["sin(pi/6)+cos(pi/6) > 1", "Eq(expand((sin(x)+cos(x))**2 - 2*sin(x)*cos(x) - sin(x)**2 - cos(x)**2), 0)"], lambda: all(math.sin(j / 1000 * math.pi / 2) + math.cos(j / 1000 * math.pi / 2) > 1 for j in range(1, 1000))),
      ("Хэрэв $a \\ne 0$, $d \\ne 0$ бол $y = a\\sin x + d$ функцийн график $x$ тэнхлэгийг огтолно.", "If $a \\ne 0$ and $d \\ne 0$, then the graph of $y = a\\sin x + d$ crosses the $x$-axis.", SO,
       {"always": ("$a = 1$, $d = 3$ гэж шалгаарай.", "Test $a = 1$, $d = 3$."), "never": ("$a = 3$, $d = 1$ гэж шалгаарай.", "Test $a = 3$, $d = 1$.")},
       ("Утгын муж нь $d - |a|$ ба $d + |a|$ хоёрын хооронд. $a = 3$, $d = 1$ бол $0$ дотор нь орж, график тэнхлэгийг огтолно. $a = 1$, $d = 3$ бол бүх утга $2$-оос багагүй тул огтлохгүй.", "The values lie between $d - |a|$ and $d + |a|$. With $a = 3$, $d = 1$ the number $0$ is among them and the graph crosses the axis. With $a = 1$, $d = 3$ every value is at least $2$ and it does not."),
       ("Утгын мужид $0$ орох эсэхийг бодоорой.", "Think about whether $0$ is in the range."), ["1-3 < 0", "1+3 > 0", "3-1 > 0"], lambda: True),
      ("Хэрэв $x$ бодит тоо бол $\\sin x\\cos x = 1$.", "If $x$ is a real number, then $\\sin x\\cos x = 1$.", NE,
       {"always": ("$x = 0$ гэж шалгаарай.", "Test $x = 0$."), "sometimes": ("Үржвэр $1$ байхын тулд $\\sin x$, $\\cos x$ ямар байх ёстойг бодоорой.", "Think what $\\sin x$ and $\\cos x$ would have to be for the product to be $1$.")},
       ("$|\\sin x| \\le 1$, $|\\cos x| \\le 1$ тул үржвэр $1$ байхын тулд хоёулаа $1$ эсвэл хоёулаа $-1$ байх хэрэгтэй. Тэгвэл $\\sin^2 x + \\cos^2 x = 2$ болж, адилтгалд харшилна.", "Since $|\\sin x| \\le 1$ and $|\\cos x| \\le 1$, the product is $1$ only if both are $1$ or both are $-1$. Then $\\sin^2 x + \\cos^2 x = 2$, which breaks the identity."),
       ("Синус ба косинус зэрэг $1$ болж чадах уу?", "Can the sine and the cosine both be $1$ at once?"), ["Eq(1**2+1**2, 2)", "Eq(sin(pi/4)*cos(pi/4), Rational(1,2))"], lambda: max(math.sin(j / 1000) * math.cos(j / 1000) for j in range(7000)) < .51)]


@E.kind("explain", 3, [0, 1, 2])
def _(i):
    mn, en, right, fb, why, hint, chk, t = E6[i]
    assert t()
    return P(f"Дүгнэлт: {mn} Энэ нь хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгээр хариулаарай.", f"Claim: {en} How often is this true? Answer with one of the words “always”, “sometimes”, “never”.", right,
             [(w, "arith", fb[w[1]]) for w in (AL, SO, NE) if w != right] + [(("мэдэх боломжгүй", "it cannot be known"), "arith", ("Мэдэж болно. Өгсөн нөхцөлийг ашиглаарай.", "It can be decided. Use the given condition."))], why, hint, chk)


# ---------------------------------------------------------------- F
F_ = Part("F", 3, ("Завсар дахь бүх шийд", "Every solution on an interval"),
          ("Тэг байж болох илэрхийлэлд хуваахгүй. Сүүлд нь шийд бүрийг анхны тэгшитгэлд орлуулна.", "Never divide by something that can be zero. At the end put every solution into the first equation."),
          ("Адилтгал, үржигдэхүүн, логарифм, систем ашиглан тригонометр тэгшитгэлийн бүх шийдийг олох.", "Find all solutions of trig equations with identities, factors, logarithms and systems."),
          ("Нэг функц болгож, үржигдэхүүнд задалж, жишиг өнцөг ба мөчөөр бүх шийдийг бичнэ. Тэгшитгэлд бутархай, язгуур, логарифм байвал тодорхойлогдох мужийг шалгана.", "Bring it to one function, factor, then write every solution from the reference angle and the quadrant. With a fraction, a root or a logarithm check the domain."))

FULL = "0 \\le x < 2\\pi"

F1 = [("~x = 2\\sin x", [0, Q(1, 3), 1, Q(5, 3)], [Q(1, 3), Q(5, 3)], "1 - 2\\cos x", "\\cos x = \\frac{1}{2}", 2, [0, Q(1, 3), 1]),
      ("~x = \\sqrt{2}\\sin x", [0, Q(1, 4), 1, Q(7, 4)], [Q(1, 4), Q(7, 4)], "1 - \\sqrt{2}\\cos x", "\\cos x = \\frac{\\sqrt{2}}{2}", r2, [0, Q(1, 4), 1]),
      ("~x = -2\\sin x", [0, Q(2, 3), 1, Q(4, 3)], [Q(2, 3), Q(4, 3)], "1 + 2\\cos x", "\\cos x = -\\frac{1}{2}", -2, [0, Q(2, 3), 1])]


@F_.kind("multi-step", 3, [0, 1, 2])
def _(i):
    e, v, half, br, c, k, part = F1[i]
    sols(lambda x: math.tan(x) - float(k) * math.sin(x), 0, 2, v)
    return P(f"${FULL}$ үед ${e}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of ${e}$ for ${FULL}$.",
             xs(v), [(xs(half), "lost", ("$\\sin x$-д хуваажээ. $\\sin x = 0$ байх шийдүүд алга болсон.".replace("$\\sin x$-д", "$\\sin x$ илэрхийлэлд"), "Both sides were divided by $\\sin x$. The solutions with $\\sin x = 0$ are gone.")), (xs([0, 1]), "lost", ("Хаалт доторх үржигдэхүүний шийд дутуу байна.", "The solutions from the factor in brackets are missing.")), (xs(part), "lost", (f"${c}$ нэг эргэлтэд хоёр шийдтэй.", f"${c}$ has two solutions in one turn."))],
             (f"$\\frac{{\\sin x}}{{\\cos x}}$ хэлбэрээр бичиж $\\cos x$-ээр үржүүлээд нэг тал руу шилжүүлбэл $\\sin x({br}) = 0$. $\\sin x = 0$: {xs([0, 1])}. ${c}$: {xs(half)}. Эдгээр цэгт $\\cos x \\ne 0$.", f"Write $\\frac{{\\sin x}}{{\\cos x}}$ on the left, multiply by $\\cos x$ and move everything to one side: $\\sin x({br}) = 0$. $\\sin x = 0$: {xs([0, 1])}. ${c}$: {xs(half)}. At all of these $\\cos x \\ne 0$."),
             ("Тангенсыг синус, косинусаар бичээд ерөнхий үржигдэхүүнийг хаалтнаас гаргаарай.", "Write the tangent with sine and cosine and take out the common factor."), [f"Eq(tan({ss(z*PI)})-{ss(k)}*sin({ss(z*PI)}), 0)" for z in v])


F2 = [("\\frac{1}{1 - \\sin x} + \\frac{1}{1 + \\sin x} = 8", "\\frac{2}{1 - \\sin^2 x} = \\frac{2}{\\cos^2 x} = 8", "\\cos^2 x = \\frac{1}{4}", "\\cos x = \\pm\\frac{1}{2}", [Q(1, 3), Q(2, 3), Q(4, 3), Q(5, 3)], [Q(1, 3), Q(5, 3)], [Q(1, 6), Q(5, 6), Q(7, 6), Q(11, 6)], "1/(1-sin(X))+1/(1+sin(X))-8"),
      ("\\frac{1}{1 - \\cos x} + \\frac{1}{1 + \\cos x} = 4", "\\frac{2}{1 - \\cos^2 x} = \\frac{2}{\\sin^2 x} = 4", "\\sin^2 x = \\frac{1}{2}", "\\sin x = \\pm\\frac{\\sqrt{2}}{2}", [Q(1, 4), Q(3, 4), Q(5, 4), Q(7, 4)], [Q(1, 4), Q(3, 4)], [0, Q(1, 2), 1, Q(3, 2)], "1/(1-cos(X))+1/(1+cos(X))-4"),
      ("\\frac{1}{1 - \\sin x} + \\frac{1}{1 + \\sin x} = \\frac{8}{3}", "\\frac{2}{1 - \\sin^2 x} = \\frac{2}{\\cos^2 x} = \\frac{8}{3}", "\\cos^2 x = \\frac{3}{4}", "\\cos x = \\pm\\frac{\\sqrt{3}}{2}", [Q(1, 6), Q(5, 6), Q(7, 6), Q(11, 6)], [Q(1, 6), Q(11, 6)], [Q(1, 3), Q(2, 3), Q(4, 3), Q(5, 3)], "1/(1-sin(X))+1/(1+sin(X))-8/Integer(3)")]


@F_.kind("multi-step", 3, [0, 1, 2])
def _(i):
    e, s1, s2, s3, v, half, oth, c = F2[i]
    g = sp.lambdify(sp.Symbol("X"), sp.sympify(c), "math")
    sols(g, 0, 2, v)
    return P(f"${FULL}$ үед ${e}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of ${e}$ for ${FULL}$.",
             xs(v), [(xs(half), "lost", ("Квадрат язгуурын сөрөг утгыг мартжээ.", "The negative root was forgotten.")), (xs(oth), "extra", ("Синус ба косинусыг андуурсан эсвэл утгыг буруу олжээ. Нэг утгыг анхны тэгшитгэлд орлуулаарай.", "The sine and the cosine were mixed up or a value is wrong. Put one of these into the first equation.")), (xs(v[:2]), "lost", ("Хоёр дахь хагас эргэлтийн шийдүүд дутуу байна.", "The solutions in the second half of the turn are missing.")), (xs([v[0], v[2]]), "lost", ("Бусад мөчийн шийдүүд дутуу байна.", "The solutions in the other quadrants are missing."))],
             (f"Ерөнхий хуваарьт оруулбал ${s1}$. Эндээс ${s2}$, ${s3}$. Шийдүүд: {xs(v)}.", f"Over a common denominator ${s1}$. So ${s2}$ and ${s3}$. The solutions are {xs(v)}."),
             ("Хоёр бутархайг ерөнхий хуваарьт оруулаарай. Хуваарь нь квадратуудын ялгавар болно.", "Put the two fractions over a common denominator. It is a difference of squares."), [f"Eq(simplify({c.replace('X', ss(z*PI))}), 0)" for z in v])


F3 = [("2\\cos^3 x - \\cos^2 x - 2\\cos x + 1 = 0", "c = \\cos x", "(2c - 1)(c^2 - 1) = 0", "c = \\frac{1}{2},\\ 1,\\ -1", [0, Q(1, 3), 1, Q(5, 3)], [([Q(1, 3), Q(5, 3)], 0), ([0, Q(1, 3), Q(5, 3)], 1), ([0, Q(1, 6), 1, Q(11, 6)], 2)], "2*cos(X)**3-cos(X)**2-2*cos(X)+1"),
      ("2\\sin^3 x + \\sin^2 x - 2\\sin x - 1 = 0", "c = \\sin x", "(2c + 1)(c^2 - 1) = 0", "c = -\\frac{1}{2},\\ 1,\\ -1", [Q(1, 2), Q(7, 6), Q(3, 2), Q(11, 6)], [([Q(7, 6), Q(11, 6)], 0), ([Q(1, 2), Q(7, 6), Q(11, 6)], 1), ([Q(1, 6), Q(1, 2), Q(5, 6), Q(3, 2)], 2)], "2*sin(X)**3+sin(X)**2-2*sin(X)-1"),
      ("~^3 x - ~^2 x - 3\\,~x + 3 = 0", "c = ~x", "(c - 1)(c^2 - 3) = 0", "c = 1,\\ \\sqrt{3},\\ -\\sqrt{3}", [Q(1, 4), Q(1, 3), Q(2, 3), Q(5, 4), Q(4, 3), Q(5, 3)], [([Q(1, 4), Q(5, 4)], 0), ([Q(1, 4), Q(1, 3), Q(5, 4), Q(4, 3)], 1), ([Q(1, 6), Q(1, 4), Q(5, 6), Q(7, 6), Q(5, 4), Q(11, 6)], 2)], "tan(X)**3-tan(X)**2-3*tan(X)+3")]


@F_.kind("multi-step", 4, [0, 1, 2])
def _(i):
    e, sub, fac, roots, v, w, c = F3[i]
    g = sp.lambdify(sp.Symbol("X"), sp.sympify(c), "math")
    if i < 2:
        sols(g, 0, 2, v)
    else:
        sols(lambda x: g(x) * math.cos(x) ** 3, 0, 2, v)
    FB = [("Квадрат үржигдэхүүн тэг болох шийдүүд дутуу байна.", "The solutions from the squared factor are missing."), ("Квадрат язгуурын сөрөг утгаас гарах шийд дутуу байна.", "The solutions from the negative root are missing."), ("Нэг үржигдэхүүний шийдүүдэд тэмдэг эсвэл жишиг өнцөг буруу байна.", "For one factor the sign or the reference angle is wrong.")]
    return P(f"${FULL}$ үед ${e}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of ${e}$ for ${FULL}$.",
             xs(v), [(xs(p), "lost", FB[k]) for p, k in w],
             (f"${sub}$ гэвэл олон гишүүнтийг бүлэглэж ${fac}$ болгоно. ${roots}$. Эндээс {xs(v)}.", f"With ${sub}$ the polynomial can be grouped as ${fac}$. ${roots}$. So {xs(v)}."),
             ("Эхний хоёр ба сүүлийн хоёр гишүүнийг тус тусад нь бүлэглээрэй.", "Group the first two terms and the last two terms."), [f"Eq(simplify({c.replace('X', ss(z*PI))}), 0)" for z in v])


F4 = [(lambda x: math.sin(x) + abs(math.sin(x)), "y = \\sin x + |\\sin x|", "\\sin x + |\\sin x| = 1", [Q(1, 6), Q(5, 6)], [([Q(1, 2)], 0), ([Q(1, 6), Q(5, 6), Q(7, 6), Q(11, 6)], 1), ([Q(1, 6)], 2)], (0, 3), ("$\\sin x < 0$ үед зүүн тал $0$ болно. $\\sin x \\ge 0$ үед $2\\sin x = 1$, $\\sin x = \\frac{1}{2}$.", "When $\\sin x < 0$, the left side is $0$. When $\\sin x \\ge 0$, $2\\sin x = 1$ and $\\sin x = \\frac{1}{2}$."), "sin(X)+Abs(sin(X))-1"),
      (lambda x: math.cos(x) + abs(math.cos(x)), "y = \\cos x + |\\cos x|", "\\cos x + |\\cos x| = \\sqrt{2}", [Q(1, 4), Q(7, 4)], [([0], 0), ([Q(1, 4), Q(3, 4), Q(5, 4), Q(7, 4)], 1), ([Q(1, 4)], 2)], (0, 3), ("$\\cos x < 0$ үед зүүн тал $0$ болно. $\\cos x \\ge 0$ үед $2\\cos x = \\sqrt{2}$, $\\cos x = \\frac{\\sqrt{2}}{2}$.", "When $\\cos x < 0$, the left side is $0$. When $\\cos x \\ge 0$, $2\\cos x = \\sqrt{2}$ and $\\cos x = \\frac{\\sqrt{2}}{2}$."), "cos(X)+Abs(cos(X))-sqrt(2)"),
      (lambda x: abs(math.sin(x)) - math.sin(x), "y = |\\sin x| - \\sin x", "|\\sin x| - \\sin x = \\sqrt{3}", [Q(4, 3), Q(5, 3)], [([Q(1, 3), Q(2, 3)], 3), ([Q(1, 3), Q(2, 3), Q(4, 3), Q(5, 3)], 1), ([Q(4, 3)], 2)], (0, 3), ("$\\sin x \\ge 0$ үед зүүн тал $0$ болно. $\\sin x < 0$ үед $-2\\sin x = \\sqrt{3}$, $\\sin x = -\\frac{\\sqrt{3}}{2}$.", "When $\\sin x \\ge 0$, the left side is $0$. When $\\sin x < 0$, $-2\\sin x = \\sqrt{3}$ and $\\sin x = -\\frac{\\sqrt{3}}{2}$."), "Abs(sin(X))-sin(X)-sqrt(3)")]


@F_.kind("figure", 3, [0, 1, 2])
def _(i):
    f, gr, e, v, w, yr, why, c = F4[i]
    k = {0: 1.0, 1: math.sqrt(2), 2: math.sqrt(3)}[i]
    sols(lambda x: f(x) - k, 0, 2, v)
    FB = [("Энэ нь графикийн оргил. Оргилын өндөр $2$.", "That is the peak of the graph. Its height is $2$."), ("Графикийн хэвтээ хэсэгт функцийн утга $0$ байна. Тэнд шийд байхгүй.", "On the flat part of the graph the value is $0$. There are no solutions there."), ("Оргилын нөгөө талд ижил өндөртэй цэг бас бий.", "There is a point of the same height on the other side of the peak."), ("Энд $\\sin x$ эерэг тул зүүн тал $0$ болно.", "Here $\\sin x$ is positive, so the left side is $0$.")]
    return P(f"Зурагт ${gr}$ функцийн графикийг өгчээ. ${FULL}$ үед ${e}$ тэгшитгэлийн бүх шийдийг олоорой.", f"The figure shows the graph of ${gr}$. Find all solutions of ${e}$ for ${FULL}$.",
             xs(v), [(xs(p), "arith", FB[n]) for p, n in w], (f"{why[0]} Энэ нөхцөлд тохирох шийдүүд: {xs(v)}.", f"{why[1]} The solutions that fit this case are {xs(v)}."),
             ("Абсолют утгыг нээхийн тулд хоёр тохиолдол авч үзээрэй.", "Take two cases to remove the absolute value."), [f"Eq(simplify({c.replace('X', ss(z*PI))}), 0)" for z in v],
             fig=G([f], 0, 2, Q(1, 2), yr, h=4.4))


@F_.kind("figure", 3, [(2, Q(3), Q(1, 6), r3, "3"), (2, r2, Q(1, 4), r2, "\\sqrt{2}"), (2 * r3, Q(1), Q(1, 3), r3, "1")])
def _(a, b, p, y, bl):
    s, c, t = T(p)
    assert sp.simplify(a * c - y) == 0 and sp.simplify(b * t - y) == 0
    sols(lambda x: float(a) * math.cos(x) ** 2 - float(b) * math.sin(x), 0, Q(1, 2), [p])
    r = sp.Symbol("s")
    quad = sp.expand(a * (1 - r ** 2) - b * r)
    neg_ = [z for z in sp.solve(quad, r) if z != s][0]
    assert abs(float(neg_)) > 1
    bt = "" if b == 1 else bl + ("\\," if bl.startswith("\\") else "")
    eb = f"{bt}~x"
    q = lambda u, v: pr(u, v)
    return P(f"Зурагт $0 \\le x < \\frac{{\\pi}}{{2}}$ үеийн $y = {L(a)}\\cos x$ ба $y = {eb}$ функцийн графикийг өгчээ. Хоёр дахь нь цэнхэр. Графикуудын огтлолцох $P$ цэгийн координатыг яг олоорой.", f"The figure shows the graphs of $y = {L(a)}\\cos x$ and $y = {eb}$ for $0 \\le x < \\frac{{\\pi}}{{2}}$. The second one is blue. Find the exact coordinates of the point $P$ where they meet.",
             q(p * PI, y), [(q((Q(1, 2) - p) * PI if p != Q(1, 4) else PI / 3, y), "arith", ("Синус ба косинусын утгыг андуурсан эсвэл өнцгийг буруу олжээ. $x$-ээ хоёр томьёонд орлуулж шалгаарай.", "The values of the sine and the cosine were mixed up or the angle is wrong. Put this $x$ into both formulas.")),
                            (q(p * PI, s), "arith", ("Хоёр дахь тоо нь синусын утга. $P$ цэгийн өндрийг функцийн томьёоноос олно.", "The second number is the value of the sine. Find the height of $P$ from the formula of a function.")),
                            (q(p * PI, c), "arith", ("Хоёр дахь тоо нь косинусын утга. Өмнөх үржүүлэгчийг мартжээ.", "The second number is the value of the cosine. The factor in front was forgotten.")), (q(p * PI, t), "arith", ("Хоёр дахь тоо нь тангенсын утга. Өмнөх үржүүлэгчийг мартжээ.", "The second number is the value of the tangent. The factor in front was forgotten."))],
             (f"${L(a)}\\cos x = {eb}$ тэгшитгэлийг $\\cos x$-ээр үржүүлбэл ${L(a)}\\cos^2 x = {bt}\\sin x$, өөрөөр хэлбэл ${L(a)}(1 - \\sin^2 x) = {bt}\\sin x$. Квадрат тэгшитгэлийн нэг шийд $\\sin x = {L(neg_)}$ боломжгүй, нөгөө нь $\\sin x = {L(s)}$. Эндээс $x = {L(p*PI)}$, $y = {L(a)}\\cos{L(p*PI)} = {L(y)}$.",
              f"Multiply ${L(a)}\\cos x = {eb}$ by $\\cos x$: ${L(a)}\\cos^2 x = {bt}\\sin x$, that is ${L(a)}(1 - \\sin^2 x) = {bt}\\sin x$. One root of this quadratic, $\\sin x = {L(neg_)}$, is impossible and the other is $\\sin x = {L(s)}$. So $x = {L(p*PI)}$ and $y = {L(a)}\\cos{L(p*PI)} = {L(y)}$."),
             ("Тэгшитгэлийг зөвхөн $\\sin x$ агуулсан квадрат тэгшитгэл болгоорой.", "Turn the equation into a quadratic in $\\sin x$ only."), [f"Eq({ss(a)}*cos({ss(p*PI)}), {ss(y)})", f"Eq({ss(b)}*tan({ss(p*PI)}), {ss(y)})"],
             fig=both(lambda k: G([lambda x: float(a) * math.cos(x), lambda x: float(b) * math.tan(x) if x < 1.55 else None], 0, Q(1, 2), Q(1, 4), (0, 4), nox=True, noy=True, blue=(1,), pts={"P": (p, float(y))},
                                  lab=[(.09, float(a) + .3, {2: "2cos x"}.get(a, "2√3 cos x")), (math.atan(3.3 / float(b)) / math.pi - .07, 3.4, {3: "3", 1: "", r2: "√2 "}[b] + ("tg x", "tan x")[k])])))


F6 = [("x + y = \\frac{\\pi}{2}", "\\sin x = \\sqrt{3}\\sin y", ("$x$ ба $y$ хурц өнцөг", "$x$ and $y$ are acute angles"), (Q(1, 3), Q(1, 6)), [(Q(1, 6), Q(1, 3)), (Q(1, 4), Q(1, 4)), (Q(1, 3), Q(2, 3))],
       ("$y = \\frac{\\pi}{2} - x$ тул $\\sin y = \\cos x$. Тэгвэл $\\sin x = \\sqrt{3}\\cos x$, $~x = \\sqrt{3}$, $x = \\frac{\\pi}{3}$, $y = \\frac{\\pi}{6}$.", "$y = \\frac{\\pi}{2} - x$, so $\\sin y = \\cos x$. Then $\\sin x = \\sqrt{3}\\cos x$, $~x = \\sqrt{3}$, $x = \\frac{\\pi}{3}$ and $y = \\frac{\\pi}{6}$."), lambda x, y: (x + y - math.pi / 2, math.sin(x) - math.sqrt(3) * math.sin(y)), ["Eq(sin(pi/3), sqrt(3)*sin(pi/6))", "Eq(pi/3+pi/6, pi/2)"], (.5, .5)),
      ("x + y = \\pi", "\\cos x - \\cos y = 1", ("$0 \\le x \\le \\pi$, $0 \\le y \\le \\pi$", "$0 \\le x \\le \\pi$, $0 \\le y \\le \\pi$"), (Q(1, 3), Q(2, 3)), [(Q(2, 3), Q(1, 3)), (Q(1, 6), Q(5, 6)), (Q(1, 2), Q(1, 2))],
       ("$y = \\pi - x$ тул $\\cos y = -\\cos x$. Тэгвэл $2\\cos x = 1$, $x = \\frac{\\pi}{3}$, $y = \\frac{2\\pi}{3}$.", "$y = \\pi - x$, so $\\cos y = -\\cos x$. Then $2\\cos x = 1$, $x = \\frac{\\pi}{3}$ and $y = \\frac{2\\pi}{3}$."), lambda x, y: (x + y - math.pi, math.cos(x) - math.cos(y) - 1), ["Eq(cos(pi/3)-cos(2*pi/3), 1)", "Eq(pi/3+2*pi/3, pi)"], (1, 1)),
      ("x - y = \\frac{\\pi}{2}", "\\sin x + \\cos y = \\sqrt{3}", ("$0 < y < \\frac{\\pi}{2}$", "$0 < y < \\frac{\\pi}{2}$"), (Q(2, 3), Q(1, 6)), [(Q(1, 6), Q(2, 3)), (Q(5, 6), Q(1, 3)), (Q(1, 3), Q(1, 6))],
       ("$x = \\frac{\\pi}{2} + y$ тул $\\sin x = \\cos y$. Тэгвэл $2\\cos y = \\sqrt{3}$, $y = \\frac{\\pi}{6}$, $x = \\frac{2\\pi}{3}$.", "$x = \\frac{\\pi}{2} + y$, so $\\sin x = \\cos y$. Then $2\\cos y = \\sqrt{3}$, $y = \\frac{\\pi}{6}$ and $x = \\frac{2\\pi}{3}$."), lambda x, y: (x - y - math.pi / 2, math.sin(x) + math.cos(y) - math.sqrt(3)), ["Eq(sin(2*pi/3)+cos(pi/6), sqrt(3))", "Eq(2*pi/3-pi/6, pi/2)"], None)]


@F_.kind("recall", 3, [0, 1, 2])
def _(i):
    e1, e2, cond, v, w, why, t, chk, _ = F6[i]
    assert all(abs(z) < 1e-9 for z in t(*(float(q) * math.pi for q in v)))
    assert all(any(abs(z) > 1e-6 for z in t(*(float(q) * math.pi for q in u))) for u in w)
    q = lambda u: pr(u[0] * PI, u[1] * PI)
    FB = [("$x$ ба $y$-ийн байрыг сольжээ. Хосын эхний тоо нь $x$.", "$x$ and $y$ were swapped. The first number of the pair is $x$."), ("Нэг тэгшитгэл биелж байна. Хоёр дахийг нь бас шалгаарай.", "One equation holds. Check the second one too."), ("Хоёр тэгшитгэлийг хоёуланг нь шалгаарай.", "Check both equations.")]
    return P(f"$\\begin{{cases}} {e1} \\\\ {e2} \\end{{cases}}$ системийг бодоорой. {cond[0]}. Хариуг $(x,\\ y)$ хос хэлбэрээр бичээрэй.", f"Solve the system $\\begin{{cases}} {e1} \\\\ {e2} \\end{{cases}}$, where {cond[1]}. Write the answer as the pair $(x,\\ y)$.",
             q(v), [(q(u), "arith", FB[j]) for j, u in enumerate(w)], why, ("Эхний тэгшитгэлээс нэг өнцгийг нөгөөгөөр нь илэрхийлж, хоёр дахьд орлуулаарай.", "Express one angle with the other from the first equation and put it into the second."), chk)


F7 = [("\\log_3(\\sin x) - \\log_3(\\cos x) = \\frac{1}{2}", "\\sin x > 0", "\\cos x > 0", "~x = \\sqrt{3}", [Q(1, 3)], [Q(1, 3), Q(4, 3)], [Q(1, 6)], [Q(2, 3)], ("I", "I"), lambda x: math.log(math.sin(x), 3) - math.log(math.cos(x), 3) - .5, "log(sin(X)/cos(X))/log(3)-Rational(1,2)", ["sin(pi/3) > 0", "cos(pi/3) > 0", "sin(4*pi/3) < 0"], Q(4, 3)),
      ("\\log_2(\\sin x) = \\log_2(-\\cos x)", "\\sin x > 0", "\\cos x < 0", "~x = -1", [Q(3, 4)], [Q(3, 4), Q(7, 4)], [Q(1, 4)], [Q(5, 4)], ("II", "II"), lambda x: math.log(math.sin(x), 2) - math.log(-math.cos(x), 2), "log(-sin(X)/cos(X))", ["sin(3*pi/4) > 0", "cos(3*pi/4) < 0", "sin(7*pi/4) < 0"], Q(7, 4)),
      ("\\log_3(\\cos x) - \\log_3(-\\sin x) = \\frac{1}{2}", "\\cos x > 0", "\\sin x < 0", "~x = -\\frac{\\sqrt{3}}{3}", [Q(11, 6)], [Q(5, 6), Q(11, 6)], [Q(5, 3)], [Q(1, 6)], ("IV", "IV"), lambda x: math.log(math.cos(x), 3) - math.log(-math.sin(x), 3) - .5, "log(-cos(X)/sin(X))/log(3)-Rational(1,2)", ["cos(11*pi/6) > 0", "sin(11*pi/6) < 0", "cos(5*pi/6) < 0"], Q(5, 6))]


@F_.kind("multi-step", 4, [0, 1, 2])
def _(i):
    e, c1, c2, t, v, both_, w1, w2, qd, f, chk, more, bad = F7[i]
    sols(f, 0, 2, v)
    return P(f"${FULL}$ үед ${e}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of ${e}$ for ${FULL}$.",
             xs(v), [(xs(both_), "extra", (f"$x = {L(bad*PI)}$ үед логарифмын дор сөрөг тоо гарна.", f"At $x = {L(bad*PI)}$ there is a negative number under the logarithm.")), (xs(w1), "arith", (f"Тангенсын утга эсвэл тэмдэг буруу байна. ${t}$ байх ёстой.", f"The value or the sign of the tangent is wrong. It should be ${t}$.")), (xs(w2), "arith", ("Энэ өнцөг буруу мөчид байна. Логарифмын доорх илэрхийллүүд эерэг эсэхийг шалгаарай.", "This angle is in the wrong quadrant. Check that the expressions under the logarithms are positive."))],
             (f"Логарифм тодорхойлогдохын тулд ${c1}$, ${c2}$ байх ёстой, өнцөг $\\text{{{qd[0]}}}$ мөчид байна. Логарифмын чанараар ${t}$. Энэ нь хоёр өнцөгт биелэх боловч зөвхөн {xs(v)} нөхцөлд тохирно.", f"The logarithms need ${c1}$ and ${c2}$, so the angle is in quadrant $\\text{{{qd[1]}}}$. By the rules of logarithms ${t}$. Two angles satisfy that, but only {xs(v)} meets the condition."),
             ("Логарифмын доорх илэрхийллүүд ямар тэмдэгтэй байх ёстойг эхлээд бичээрэй.", "First write what signs the expressions under the logarithms must have."), [f"Eq(simplify({chk.replace('X', ss(z*PI))}), 0)" for z in v] + more)


F8 = [("\\sin x(2\\sin x - 1) = 1", "\\sin x = 1", "2\\sin x - 1 = 1", [Q(1, 2)], "2\\sin^2 x - \\sin x - 1 = 0", "\\sin x = 1,\\ -\\frac{1}{2}", [Q(1, 2), Q(7, 6), Q(11, 6)], [[Q(7, 6), Q(11, 6)], [Q(1, 6), Q(5, 6), Q(3, 2)]], "sin(X)*(2*sin(X)-1)-1", ("Дорж", "Dorj")),
      ("\\cos x(2\\cos x + 1) = 1", "\\cos x = 1", "2\\cos x + 1 = 1", [0, Q(1, 2), Q(3, 2)], "2\\cos^2 x + \\cos x - 1 = 0", "\\cos x = \\frac{1}{2},\\ -1", [Q(1, 3), 1, Q(5, 3)], [[Q(1, 3), Q(5, 3)], [0, Q(2, 3), Q(4, 3)]], "cos(X)*(2*cos(X)+1)-1", ("Сувд", "Suvd")),
      ("\\sin x(2\\sin x + 1) = 1", "\\sin x = 1", "2\\sin x + 1 = 1", [0, Q(1, 2), 1], "2\\sin^2 x + \\sin x - 1 = 0", "\\sin x = \\frac{1}{2},\\ -1", [Q(1, 6), Q(5, 6), Q(3, 2)], [[Q(1, 6), Q(5, 6)], [Q(1, 2), Q(7, 6), Q(11, 6)]], "sin(X)*(2*sin(X)+1)-1", ("Ганаа", "Ganaa"))]


@F_.kind("find-the-mistake", 3, [0, 1, 2])
def _(i):
    e, a, b, his, q, r, v, w, c, nm = F8[i]
    sols(sp.lambdify(sp.Symbol("X"), sp.sympify(c), "math"), 0, 2, v)
    return P(f"${FULL}$ үед ${e}$ тэгшитгэлийг бодохдоо {nm[0]} ${a}$ эсвэл ${b}$ гэж бичээд {xs(his)} гэсэн хариу гаргажээ. Энэ арга буруу. Тэгшитгэлийн бүх зөв шийдийг олоорой.", f"To solve ${e}$ for ${FULL}$, {nm[1]} wrote ${a}$ or ${b}$ and got {xs(his)}. This method is wrong. Find all the correct solutions.",
             xs(v), [(xs(his), "arith", ("Үржвэр $1$ байхад үржигдэхүүн бүр $1$ байх албагүй. Энэ дүрэм зөвхөн $0$-д үйлчилнэ.", "When a product is $1$, its factors need not be $1$. That rule works only for $0$.")), (xs(w[0]), "lost", ("Квадрат тэгшитгэлийн хоёр дахь язгуураас гарах шийд дутуу байна.", "The solution from the second root of the quadratic is missing.")), (xs(w[1]), "arith", ("Квадрат тэгшитгэлийн язгууруудын тэмдэг солигджээ.", "The signs of the roots of the quadratic are reversed."))],
             (f"Бүгдийг нэг тал руу шилжүүлнэ: ${q}$. Эндээс ${r}$. Шийдүүд: {xs(v)}.", f"Move everything to one side: ${q}$. So ${r}$. The solutions are {xs(v)}."),
             ("Хаалтыг нээгээд баруун талд $0$ үлдээгээрэй.", "Open the brackets and leave $0$ on the right."), [f"Eq({c.replace('X', ss(z*PI))}, 0)" for z in v])


# ---------------------------------------------------------------- G
G_ = Part("G", 3, ("Долгион өөр функцийн дотор", "Waves inside other functions"),
          ("Дотор талын долгион ямар утга авахыг эхлээд олоод, дараа нь гадна талын функцийг хэрэглээрэй.", "First find what values the wave inside takes, then use the outer function."),
          ("Долгион илтгэгч, логарифм, хуваарь, урвуу функцтэй нийлэхэд муж, асимптот, утгыг олох.", "Find domains, ranges, asymptotes and values when a wave meets an exponent, a logarithm, a denominator or an inverse."),
          ("$-1 \\le \\sin x \\le 1$ гэдгээс эхэлнэ. Логарифмын дор эерэг, язгуурын дор сөрөг биш, хуваарьт тэгээс ялгаатай тоо байна.", "Start from $-1 \\le \\sin x \\le 1$. A logarithm needs a positive number, a square root a number that is not negative, a denominator a number that is not zero."))


G1 = [("y = 2^{2\\sin x + 1}", lambda x: 2 ** (2 * math.sin(x) + 1), "2\\sin x + 1", (-1, 3), (Q(1, 2), 8), "2^{-1} = \\frac{1}{2}", "2^3 = 8", [(-1, 3, 0), (Q(1, 2), 2, 1), (0, 8, 2)], ["Eq(2**(-1), Rational(1,2))", "Eq(2**3, 8)", "Eq(2*sin(pi/2)+1, 3)", "Eq(2*sin(3*pi/2)+1, -1)"]),
      ("y = \\log_2(5 + 3\\sin x)", lambda x: math.log2(5 + 3 * math.sin(x)), "5 + 3\\sin x", (2, 8), (1, 3), "\\log_2 2 = 1", "\\log_2 8 = 3", [(2, 8, 0), (-3, 3, 3), (0, 3, 2)], ["Eq(log(2,2), 1)", "Eq(log(8,2), 3)", "Eq(5+3*sin(pi/2), 8)", "Eq(5+3*sin(3*pi/2), 2)"]),
      ("y = 3^{1 - \\cos x}", lambda x: 3 ** (1 - math.cos(x)), "1 - \\cos x", (0, 2), (1, 9), "3^0 = 1", "3^2 = 9", [(0, 2, 0), (Q(1, 3), 3, 3), (0, 9, 2)], ["Eq(3**0, 1)", "Eq(3**2, 9)", "Eq(1-cos(0), 0)", "Eq(1-cos(pi), 2)"])]


@G_.kind("multi-step", 3, [0, 1, 2])
def _(i):
    e, f, inn, (a, b), (lo, hi), s1, s2, w, chk = G1[i]
    rng(f, 0, 2 * math.pi, lo, hi)
    r = lambda p, q: iq(p, q, x="y")
    FB = [("Энэ нь дотор талын илэрхийллийн утгууд. Гадна талын функцийг хэрэглэх үлджээ.", "Those are the values of the inside expression. The outer function still has to be applied."), ("Дотор талын хамгийн их утгыг дахин тооцоорой.", "Work out the greatest value of the inside again."), ("Хамгийн бага утгыг дахин тооцоорой. Функц энэ доод хязгаарт хүрэхгүй.", "Work out the least value again. The function does not reach this lower limit."), ("Дотор талын илэрхийллийн бүх тоог тооцоогүй байна.", "Not every number of the inside expression was used.")]
    return P(f"${e}$ функцийн утгын мужийг $y$-ийн давхар тэнцэтгэл бишээр бичээрэй.", f"Write the range of the function ${e}$ as a double inequality in $y$.",
             r(lo, hi), [(r(p, q), "arith", FB[k]) for p, q, k in w],
             (f"${a} \\le {inn} \\le {b}$. Гадна талын функц өсөх функц тул хамгийн бага утга ${s1}$, хамгийн их утга ${s2}$.", f"${a} \\le {inn} \\le {b}$. The outer function is increasing, so the least value is ${s1}$ and the greatest is ${s2}$."),
             (f"${inn}$ ямар утгуудыг авах вэ?", f"What values does ${inn}$ take?"), chk)


G2 = [("y = \\frac{6}{2 + \\sin x}", lambda x: 6 / (2 + math.sin(x)), "2 + \\sin x", (1, 3), (2, 6), 6, [(1, 3, 0), (3, 6, 1), (-6, 6, 2)]),
      ("y = \\frac{12}{5 - \\cos x}", lambda x: 12 / (5 - math.cos(x)), "5 - \\cos x", (4, 6), (2, 3), 12, [(4, 6, 0), (Q(12, 5), 3, 1), (-12, 12, 2)]),
      ("y = \\frac{6}{\\sin x - 3}", lambda x: 6 / (math.sin(x) - 3), "\\sin x - 3", (-4, -2), (-3, -Q(3, 2)), 6, [(-4, -2, 0), (-3, -2, 1), (-6, 6, 2)])]


@G_.kind("multi-step", 3, [0, 1, 2])
def _(i):
    e, f, inn, (a, b), (lo, hi), n, w = G2[i]
    rng(f, 0, 2 * math.pi, lo, hi)
    r = lambda p, q: iq(p, q, x="y")
    mid = {0: 3, 1: Q(12, 5), 2: -2}[i]
    FB = [("Энэ нь хуваарийн авах утгууд.", "Those are the values of the denominator."), (f"${L(mid)}$ нь дотор талын функц $0$ байх үеийн утга. Хуваарийн хамгийн их, хамгийн бага утгыг ашиглана.", f"${L(mid)}$ is the value when the sine or cosine is $0$. Use the greatest and the least value of the denominator."), ("Бутархайн утгын муж $0$-ийн хувьд тэгш хэмтэй байх албагүй. Хуваарийг хязгаараас нь тооцоорой.", "The range of a fraction need not be symmetric about $0$. Work it out from the limits of the denominator.")]
    return P(f"${e}$ функцийн утгын мужийг $y$-ийн давхар тэнцэтгэл бишээр бичээрэй.", f"Write the range of the function ${e}$ as a double inequality in $y$.",
             r(lo, hi), [(r(p, q), "arith", FB[k]) for p, q, k in w],
             (f"${a} \\le {inn} \\le {b}$, хуваарь тэг болохгүй, тэмдгээ ч солихгүй. Хуваарь ихсэхэд бутархай багасна: ${F(n, a)} = {L(Q(n, a))}$ нь хамгийн их, ${F(n, b)} = {L(Q(n, b))}$ нь хамгийн бага утга.", f"${a} \\le {inn} \\le {b}$, so the denominator is never zero and does not change its sign. As it grows, the fraction gets smaller: ${F(n, a)} = {L(Q(n, a))}$ is the greatest value and ${F(n, b)} = {L(Q(n, b))}$ the least."),
             ("Хуваарь хамгийн их байхад бутархай ямар байх вэ?", "What happens to the fraction when the denominator is greatest?"), [f"Eq(Rational({n},{a}), {ss(hi)})", f"Eq(Rational({n},{b}), {ss(lo)})"])


G3 = [("\\cos x", "y = \\frac{1}{\\cos x - k}", math.cos, .5, sp.Rational(1, 2), [Q(1, 3), Q(5, 3)], Q(1, 3), [(-Q(1, 2), 0), (r3 / 2, 1), (Q(1, 3), 2)], "cos"),
      ("\\sin x", "y = \\frac{1}{\\sin x - k}", math.sin, -math.sqrt(2) / 2, -r2 / 2, [Q(5, 4), Q(7, 4)], Q(1, 4), [(r2 / 2, 0), (-Q(1, 2), 1), (-r3 / 2, 1)], "sin"),
      ("\\sin x", "y = \\frac{1}{\\sin x - k}", math.sin, 1, Q(1), [Q(1, 2)], Q(1, 4), [(-1, 0), (0, 1), (Q(1, 2), 2)], "sin")]


@G_.kind("figure", 3, [0, 1, 2])
def _(i):
    g, e, f, k, ks, v, st, w, nm = G3[i]
    sols(lambda x: f(x) - k, 0, 2, v)
    FB = [("Тэмдгийг шалгаарай. Асимптот дээр хуваарь тэг болно.", "Check the sign. At an asymptote the denominator is zero."), ("Асимптотын $x$ дээрх синус эсвэл косинусын утгыг дахин олоорой.", "Find again the value of the sine or cosine at the $x$ of an asymptote."), ("Энэ нь өнцөг дэх $\\pi$-ийн өмнөх тоо. Функцийн утгыг олно.", "That is the number in front of $\\pi$. The value of the function is needed.")]
    at = "$, $".join("x = " + L(z * PI) for z in v)
    return P(f"Зурагт $0 \\le x \\le 2\\pi$ үеийн ${e}$ функцийн график ба түүний бүх босоо асимптотыг тасархай шугамаар өгчээ. $k$-г яг олоорой.", f"The figure shows the graph of ${e}$ for $0 \\le x \\le 2\\pi$, with all its vertical asymptotes dashed. Find the exact value of $k$.",
             m(ks), [(m(z), "arith", FB[n]) for z, n in w],
             (f"Босоо асимптот: ${at}$. Тэнд хуваарь тэг: ${g} = k$. $k = \\{nm}{L(v[0]*PI)} = {L(ks)}$.", f"{'Vertical asymptotes' if len(v) > 1 else 'Vertical asymptote'}: ${at}$. There the denominator is zero: ${g} = k$. $k = \\{nm}{L(v[0]*PI)} = {L(ks)}$."),
             ("Асимптотын $x$-ийг тэнхлэгээс уншаад, хуваарийг тэгтэй тэнцүүлээрэй.", "Read the $x$ of an asymptote from the axis and set the denominator equal to zero."), [f"Eq({nm}({ss(z*PI)}), {ss(ks)})" for z in v],
             fig=G([lambda x: 1 / (f(x) - k) if abs(f(x) - k) > 1e-7 else None], 0, 2, st, (-6, 6), ys=2, vd=[float(z) for z in v], h=6))


G4 = [("f(x) = 2\\sin x + 1", "-\\frac{\\pi}{2} \\le x \\le \\frac{\\pi}{2}", 2, Q(1, 6), "2\\sin x + 1 = 2", "\\sin x = \\frac{1}{2}", lambda x: 2 * math.sin(x) + 1, (-Q(1, 2), Q(1, 2)), (-2, 4), [(Q(5, 6), 0), (Q(1, 3), 1)], "2*sin(X)+1"),
      ("f(x) = 4\\cos x - 1", "0 \\le x \\le \\pi", -3, Q(2, 3), "4\\cos x - 1 = -3", "\\cos x = -\\frac{1}{2}", lambda x: 4 * math.cos(x) - 1, (0, 1), (-6, 4), [(Q(4, 3), 0), (Q(1, 3), 1)], "4*cos(X)-1"),
      ("f(x) = ~x + 2", "-\\frac{\\pi}{2} < x < \\frac{\\pi}{2}", 1, -Q(1, 4), "~x + 2 = 1", "~x = -1", lambda x: math.tan(x) + 2 if abs(x) < 1.55 else None, (-Q(1, 2), Q(1, 2)), (-3, 7), [(Q(3, 4), 0), (Q(1, 4), 1)], "tan(X)+2")]


@G_.kind("figure", 3, [0, 1, 2])
def _(i):
    e, dom, y, a, s1, s2, f, xr, yr, w, c = G4[i]
    assert abs(f(float(a) * math.pi) - y) < 1e-9
    FB = [("Энэ утга $f$ функцийн өгсөн тодорхойлогдох мужид орохгүй.", "This value is not in the given domain of $f$."), ("$x$-ийн утгыг $f$-д орлуулж шалгаарай. Тэмдэг эсвэл жишиг өнцөг буруу байна.", "Put this value into $f$ and check. The sign or the reference angle is wrong.")]
    rec = {0: Q(1, 2), 1: -Q(1, 3), 2: Q(1)}[i]
    return P(f"Зурагт ${e}$ функцийн графикийг ${dom}$ мужид өгчээ. Энэ мужид функц урвуутай. $f^{{-1}}({y})$ утгыг олоорой.", f"The figure shows the graph of ${e}$ on the domain ${dom}$. On this domain the function has an inverse. Find the value $f^{{-1}}({y})$.",
             m(a * PI), [(m(z * PI), "arith", FB[n]) for z, n in w] + [(m(rec), "arith", (f"$f^{{-1}}({y})$ нь $\\frac{{1}}{{{y}}}$ биш. $f(x) = {y}$ байх $x$-ийг олно.", f"$f^{{-1}}({y})$ is not $\\frac{{1}}{{{y}}}$. Find the $x$ with $f(x) = {y}$."))],
             (f"$f^{{-1}}({y})$ нь $f(x) = {y}$ байх $x$. ${s1}$, ${s2}$. Өгсөн мужид үүнийг хангах цорын ганц утга $x = {L(a*PI)}$.", f"$f^{{-1}}({y})$ is the $x$ with $f(x) = {y}$. ${s1}$, ${s2}$. The only such value in the given domain is $x = {L(a*PI)}$."),
             (f"$f(x) = {y}$ тэгшитгэлийг өгсөн мужид бодоорой.", f"Solve $f(x) = {y}$ on the given domain."), [f"Eq({c.replace('X', ss(a*PI))}, {y})"],
             fig=G([f], xr[0], xr[1], Q(1, 4), yr, ys=1 if i == 0 else 2, h=5.6))


G5 = [("y = \\sqrt{-\\cos x} + \\log_2(2\\sin x - 1)", "0 \\le x \\le 2\\pi", (Q(1, 2), Q(5, 6)), ("\\le", "<"), lambda x: -math.cos(x) >= 0 and 2 * math.sin(x) - 1 > 0, (0, 2), "-\\cos x \\ge 0", "\\frac{\\pi}{2} \\le x \\le \\frac{3\\pi}{2}", "2\\sin x - 1 > 0", "\\frac{\\pi}{6} < x < \\frac{5\\pi}{6}", ["Eq(2*sin(5*pi/6)-1, 0)", "Eq(cos(pi/2), 0)", "2*sin(2*pi/3)-1 > 0", "-cos(2*pi/3) > 0"]),
      ("y = \\sqrt{\\sin x} + \\log_3(1 - 2\\cos x)", "0 < x < 2\\pi", (Q(1, 3), Q(1)), ("<", "\\le"), lambda x: math.sin(x) >= 0 and 1 - 2 * math.cos(x) > 0, (0, 2), "\\sin x \\ge 0", "0 < x \\le \\pi", "1 - 2\\cos x > 0", "\\frac{\\pi}{3} < x < \\frac{5\\pi}{3}", ["Eq(1-2*cos(pi/3), 0)", "Eq(sin(pi), 0)", "1-2*cos(pi/2) > 0", "sin(pi/2) > 0"]),
      ("y = \\sqrt{2\\cos x - 1} + \\log_5(\\sin x)", "-\\pi \\le x \\le \\pi", (Q(0), Q(1, 3)), ("<", "\\le"), lambda x: 2 * math.cos(x) - 1 >= 0 and math.sin(x) > 0, (-1, 1), "2\\cos x - 1 \\ge 0", "-\\frac{\\pi}{3} \\le x \\le \\frac{\\pi}{3}", "\\sin x > 0", "0 < x < \\pi", ["Eq(2*cos(pi/3)-1, 0)", "Eq(sin(0), 0)", "2*cos(pi/6)-1 > 0", "sin(pi/6) > 0"])]


@G_.kind("multi-step", 4, [0, 1, 2])
def _(i):
    e, iv, (a, b), (l, r), t, (lo, hi), c1, r1, c2, r2_, chk = G5[i]
    where(t, lo * math.pi, hi * math.pi, lambda x: float(a) * math.pi <= x <= float(b) * math.pi)
    R_ = lambda x, y: iq(a * PI, b * PI, x, y)
    return P(f"${iv}$ үед ${e}$ функцийн тодорхойлогдох мужийг $x$-ийн давхар тэнцэтгэл бишээр бичээрэй.", f"For ${iv}$ write the domain of ${e}$ as a double inequality in $x$.",
             R_(l, r), [(R_("\\le", "\\le"), "ends", ("Нэг төгсгөлд логарифмын дор $0$ гарна. Тэр цэг орохгүй.", "At one end there is $0$ under the logarithm. That point is not included.")), (R_("<", "<"), "ends", ("Язгуурын дор $0$ байж болно. Тэр төгсгөл орно.", "The number under the root may be $0$. That end is included.")), (f"${r2_}$", "arith", ("Энэ нь зөвхөн логарифмын нөхцөл. Язгуурын нөхцөлийг бас тооцоорой.", "That is only the condition of the logarithm. Use the condition of the root as well."))],
             (f"Язгуур: ${c1}$, эндээс ${r1}$. Логарифм: ${c2}$, эндээс ${r2_}$. Хоёр нөхцөлийн ерөнхий хэсэг {R_(l, r)}.", f"Root: ${c1}$, so ${r1}$. Logarithm: ${c2}$, so ${r2_}$. The part common to both is {R_(l, r)}."),
             ("Хоёр нөхцөлийг тус тусад нь бодоод ерөнхий хэсгийг авна.", "Solve the two conditions separately and take the common part."), chk)


@G_.kind("modelling", 3, [(16, 1, 5), (40, 3, 4), (50, 1, 6)])
def _(a, lim, n):
    assert Q(a, 2 ** n) < lim <= Q(a, 2 ** (n - 1))
    f = lambda t: a * .5 ** t * math.cos(math.pi * t)
    st = {16: 4, 40: 10, 50: 20}[a]
    fr = Q(a, 2 ** n)
    return P(f"Усан дотор дүүжилсэн туухай савлаж, савлалт нь багассаар байна. $t$ секундийн дараа туухай голын байрлалаасаа $x = {a} \\cdot \\left(\\frac{{1}}{{2}}\\right)^t\\cos\\pi t$ сантиметрийн зайд байна, баруун тал нь эерэг. $t = 0, 1, 2, \\ldots$ бүхэл секундүүдийн аль нь дээр туухай анх удаа голоосоо ${lim}$ см-ээс бага зайд байх вэ? $t$-ийн утгыг бичээрэй.".replace("сантиметрийн зайд байна, баруун тал нь эерэг.", "сантиметрт байна. Баруун тал нь эерэг.").replace("бүхэл секундүүдийн аль нь дээр туухай анх удаа голоосоо", "бүхэл секундүүдийг авч үзье. Туухай анх удаа голоосоо").replace("зайд байх вэ? $t$-ийн утгыг бичээрэй.", "зайд байх $t$-ийн утгыг олоорой."),
             f"A weight hanging in water swings, and its swings get smaller. After $t$ seconds it is $x = {a} \\cdot \\left(\\frac{{1}}{{2}}\\right)^t\\cos\\pi t$ centimetres from its middle position, positive to the right. Look at the whole seconds $t = 0, 1, 2, \\ldots$ and find the first $t$ at which the weight is less than ${lim}$ cm from the middle.",
             f"${n}$", [(f"${n-1}$", "arith", (f"$t = {n-1}$ үед зай {lim} см-ээс бага биш.".replace(f"{lim} см", f"${lim}$ см"), f"At $t = {n-1}$ the distance is not less than ${lim}$ cm.")), ("$1$", "arith", ("$t = 1$ үед $x$ сөрөг тоо. Энэ нь зай бага гэсэн үг биш, туухай зүүн талд байна гэсэн үг.", "At $t = 1$ the number $x$ is negative. That does not make the distance small, it means that the weight is on the left.")), (f"${n+1}$", "arith", ("Үүнээс өмнө нөхцөл аль хэдийн биелсэн.", "The condition was already met before that."))],
             (f"Бүхэл $t$ үед $\\cos\\pi t$ нь $1$ эсвэл $-1$ тул зай ${a} : 2^t$ болно. $t = {n-1}$ үед ${rat(Q(a, 2**(n-1)))}$, $t = {n}$ үед ${rat(fr)}$. Анх удаа ${lim}$-ээс бага болох нь $t = {n}$.".replace(f"${lim}$-ээс бага", f"${lim}$ см-ээс бага"), f"For a whole $t$, $\\cos\\pi t$ is $1$ or $-1$, so the distance is ${a} : 2^t$. At $t = {n-1}$ it is ${rat(Q(a, 2**(n-1)))}$ and at $t = {n}$ it is ${rat(fr)}$. It is first less than ${lim}$ cm at $t = {n}$."),
             ("Бүхэл $t$ үед $\\cos\\pi t$ ямар утга авах вэ?", "What values does $\\cos\\pi t$ take for whole $t$?"), [f"Abs({a}*Rational(1,2)**{n}*cos(pi*{n})) < {lim}", f"Abs({a}*Rational(1,2)**{n-1}*cos(pi*{n-1})) >= {lim}"],
             fig=G([f], 0, 4, 1, (-3 * st, 4 * st), pi=False, ys=st, names=("t", "x")))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Бодит долгион", "Real waves"),
         ("Үе, амплитуд, дундаж шугам бүр бодит утгатай. Нэгжийг нь хэлээрэй.", "The period, the amplitude and the midline all mean something real. Name their units."),
         ("Амьсгал, дуу, чавхдас, далайн түвшин зэрэг долгионоос хэрэгтэй хэмжигдэхүүнийг олох.", "Find useful quantities from waves such as breathing, sound, strings and sea level."),
         ("Нэг үед юу болохыг олоод, асуусан хугацаа эсвэл урт руу шилжүүлнэ.", "Find what happens in one period, then carry it over to the time or length asked for."))


@H.kind("modelling", 2, [(2, Q(5, 2), 4), (Q(3, 2), 2, 5), (2, 3, 3)])
def _(lo, hi, t):
    n = Q(60, t)
    v = n * (hi - lo)
    d, a = float(lo + hi) / 2, float(hi - lo) / 2
    f = lambda x: d - a * math.cos(2 * math.pi * x / t)
    assert Q(1, 2) <= hi - lo <= 1 and 12 <= n <= 20
    wh = lambda k: G([f], 0, 3 * t if t < 5 else 10, 1, (1, 4), pi=False, ys=.5, names=(("t, с", "V, л"), ("t, s", "V, L"))[k], h=4.8)
    u = lambda z: (f"${float(z):g}$ л", f"${float(z):g}$ L")
    return P("Зурагт хүний уушги дахь агаарын $V$ эзлэхүүн $t$ хугацаанаас хамаарч хэрхэн өөрчлөгдөхийг өгчээ. Эзлэхүүн литрээр, хугацаа секундээр. Энэ хүн $1$ минутад нийт хэдэн литр агаар амьсгалж авах вэ?", "The figure shows how the volume $V$ of air in a person's lungs changes with the time $t$. The volume is in litres and the time in seconds. How many litres of air does this person breathe in altogether in $1$ minute?",
             u(v), [(u(2 * v), "arith", ("Амьсгал гаргах үеийн агаарыг бас нэмжээ эсвэл үеийг хагас авчээ.", "The air breathed out was added too, or half a period was used.")), (u(v / 2), "arith", ("Амплитудыг ашиглажээ. Нэг амьсгалд орох агаар нь хамгийн их ба хамгийн бага эзлэхүүний ялгавар.", "The amplitude was used. The air of one breath is the difference between the greatest and the least volume.")), (u(n * hi), "arith", ("Уушги дахь бүх агаарыг тооцжээ. Нэг амьсгалд зөвхөн нэг хэсэг нь солигдоно.", "All the air in the lungs was counted. Only a part of it is exchanged in one breath."))],
             (f"Нэг амьсгал ${t}$ секунд үргэлжилнэ, минутад $60 : {t} = {rat(n)}$ амьсгал. Нэг удаад ${float(hi):g} - {float(lo):g} = {float(hi-lo):g}$ л авна. Нийт ${rat(n)} \\cdot {float(hi-lo):g} = {float(v):g}$ л.", f"One breath lasts ${t}$ seconds, so there are $60 : {t} = {rat(n)}$ breaths a minute. Each brings in ${float(hi):g} - {float(lo):g} = {float(hi-lo):g}$ L. In all ${rat(n)} \\cdot {float(hi-lo):g} = {float(v):g}$ L."),
             ("Нэг амьсгал хэдэн секунд үргэлжилж, хэдэн литр агаар орж байгааг графикаас уншаарай.", "Read from the graph how long one breath lasts and how many litres come in."), [f"Eq(Rational(60,{t})*({ss(hi)}-{ss(lo)}), {ss(v)})"], fig=both(wh))


@H.kind("reverse", 3, [("3\\sin 2t", "3\\sin(2t + c)", Q(1), "\\sin", "-3\\sin 2t", "3*sin(2*t)", "3*sin(2*t+C)", [Q(1, 2), Q(3, 2), Q(2)]),
                       ("2\\cos 5t", "2\\sin(5t + c)", Q(3, 2), "\\sin", "-2\\cos 5t", "2*cos(5*t)", "2*sin(5*t+C)", [Q(1, 2), Q(1), Q(3, 10)]),
                       ("4\\sin 3t", "4\\cos(3t + c)", Q(1, 2), "\\cos", "-4\\sin 3t", "4*sin(3*t)", "4*cos(3*t+C)", [Q(3, 2), Q(1), Q(1, 6)])])
def _(u, v, c, f, need, su, sv, w):
    t, C_ = sp.symbols("t C")
    e = sp.lambdify((t, C_), sp.sympify(su) + sp.sympify(sv), "math")
    assert all(abs(e(j * .17, float(c) * math.pi)) < 1e-9 for j in range(50)) and all(max(abs(e(j * .17, float(z) * math.pi)) for j in range(50)) > .1 for z in w)
    def fb(z):
        if z == Q(2) or z == Q(1) and c != 1 or (z in (Q(1, 2), Q(3, 2))):
            return ("Энэ шилжилттэй долгион анхныхтай нийлэхэд $0$ гарахгүй. $t = 0$ ба өөр нэг хугацаанд шалгаарай.", "With this shift the sum is not $0$. Test it at $t = 0$ and at one more time.")
        return ("Шилжилтийг $t$-ийн өмнөх тоонд хуваажээ. $c$ бол хаалт дотор нэмэгдэж байгаа тоо.", "The shift was divided by the number in front of $t$. $c$ is the number added inside the brackets.")
    return P(f"Чимээ дарагч чихэвч гаднын чимээг сулруулахын тулд чимээний долгион дээр өөр долгион нэмдэг. Хоёр долгионы нийлбэр ямагт $0$ байна гэж үзье. Чимээний долгион $u = {u}$, нэмэх долгион $v = {v}$. $0 < c < 2\\pi$ бол $c$-г олоорой.", f"To weaken the noise from outside, noise-cancelling headphones add another wave to the wave of the noise. Suppose that the sum of the two waves is always $0$. The noise is $u = {u}$ and the added wave is $v = {v}$. Find $c$ if $0 < c < 2\\pi$.",
             m(c * PI), [(m(z * PI), "arith", fb(z)) for z in w],
             (f"$v = {need}$ байх ёстой. " + {Q(1): "Синусын долгион хагас үеэр буюу $\\pi$-ээр шилжихэд тэмдгээ солино: $\\sin(x + \\pi) = -\\sin x$.", Q(3, 2): "Синус $x + \\frac{3\\pi}{2}$ дээр косинусын эсрэг утгыг авна: $\\sin\\left(x + \\frac{3\\pi}{2}\\right) = -\\cos x$.", Q(1, 2): "Косинус $x + \\frac{\\pi}{2}$ дээр синусын эсрэг утгыг авна: $\\cos\\left(x + \\frac{\\pi}{2}\\right) = -\\sin x$."}[c] + f" $c = {L(c*PI)}$.",
              f"We need $v = {need}$. " + {Q(1): "A sine wave changes its sign when it is shifted by half a period, by $\\pi$: $\\sin(x + \\pi) = -\\sin x$.", Q(3, 2): "At $x + \\frac{3\\pi}{2}$ the sine is the opposite of the cosine: $\\sin\\left(x + \\frac{3\\pi}{2}\\right) = -\\cos x$.", Q(1, 2): "At $x + \\frac{\\pi}{2}$ the cosine is the opposite of the sine: $\\cos\\left(x + \\frac{\\pi}{2}\\right) = -\\sin x$."}[c] + f" $c = {L(c*PI)}$."),
             ("Нэмэх долгион анхныхын эсрэг тэмдэгтэй байх ёстой.", "The added wave must be the opposite of the first one."), [f"Eq(simplify(expand_trig({su}+{sv.replace('C', ss(c*PI))})), 0)"])


@H.kind("figure", 2, [(3, 60), (5, 90), (4, 64)])
def _(n, ln):
    b = PI * n / ln
    f = lambda x: 2 * math.sin(float(b) * x)
    wh = lambda k: G([f], 0, ln, Q(ln, n), (-3, 3), pi=False, nox=True, noy=True, ys=3, names=(("x", "y"), ("x", "y"))[k], h=3)
    return P(f"Хоёр үзүүрээр нь бэхэлсэн ${ln}$ см урт чавхдас чичирнэ. Зурагт чавхдасны бүтэн урт дахь хэлбэрийг нэг агшинд өгчээ. Хэлбэр нь $y = 2\\sin bx$, $b > 0$, $x$ нь зүүн үзүүрээс тоолсон зай сантиметрээр. $b$-г олоорой. Хариуг $\\pi$-тэй бичээрэй.".replace("$y = 2\\sin bx$, $b > 0$, $x$ нь", "$y = 2\\sin bx$. $b > 0$ бөгөөд $x$ нь"),
             f"A string ${ln}$ cm long is fixed at both ends and vibrates. The figure shows the shape of the whole string at one moment. The shape is $y = 2\\sin bx$ with $b > 0$, where $x$ is the distance from the left end in centimetres. Find $b$. Leave $\\pi$ in the answer.",
             m(b), [(m(2 * b), "half-period", ("Тэнхлэгийн нэг талд байгаа нэг нумыг бүтэн үе гэж авчээ. Энэ нь хагас үе.", "One arch, the part on one side of the axis, was taken as a whole period. It is half a period.")), (m(b / 2), "arith", ("Нэг нумын уртыг дөрөвний нэг үе гэж авчээ. Нэг нум бол хагас үе.", "One arch was taken as a quarter of a period. One arch is half a period.")), (m(2 * PI / ln), "arith", ("Чавхдасны бүтэн уртыг нэг үе гэж авчээ. Зураг дээрх нумуудыг тоолоорой.", "The whole string was taken as one period. Count the arches in the figure.")), (m(Q(ln, n)), "arith", ("Энэ нь нэг нумын өргөн. $b$-г олох үлджээ.", "That is the width of one arch. It remains to find $b$."))],
             (f"Чавхдас ${n}$ хагас долгион буюу нумтай, нэг нумын өргөн ${ln} : {n} = {rat(Q(ln, n))}$ см. Энэ нь хагас үе тул $b = \\pi : {rat(Q(ln, n))} = {L(b)}$.", f"The string has ${n}$ half waves, or arches, each ${ln} : {n} = {rat(Q(ln, n))}$ cm wide. That is half a period, so $b = \\pi : {rat(Q(ln, n))} = {L(b)}$."),
             ("Зураг дээр хэдэн хагас долгион байна вэ?", "How many half waves are there in the figure?"), [f"Eq(sin({ss(b)}*{ln}), 0)", f"Eq(2*pi/{ss(b)}, 2*Rational({ln},{n}))"], fig=both(wh))


@H.kind("figure", 3, [(6, 4, 1, 3, (0, 11)), (5, 2, 3, 5, (0, 8)), (7, 4, 5, 9, (0, 12))])
def _(d, a, p, q, yr):
    f = lambda t: d + a * math.sin(math.pi * t / 6)
    y1, y2 = (sp.nsimplify(d + a * sp.sin(PI * z / 6)) for z in (p, q))
    v = Q(y2 - y1, q - p)
    wh = lambda k: G([f], 0, 12, 1, yr, pi=False, names=(("t, цаг", "h, м"), ("t, h", "h, m"))[k], h=6)
    u = lambda z: (f"${rat(z)}$ м/цаг", f"${rat(z)}$ m/h")
    return P(f"Зурагт далайн боомт дахь усны $h$ гүн $t$ хугацаанаас хамаарч хэрхэн өөрчлөгдөхийг өгчээ. $t = {p}$ цагаас $t = {q}$ цаг хүртэл усны гүн дунджаар ямар хурдтай өөрчлөгдсөн бэ? Гүн багассан бол хариуг сөрөг тоогоор бичээрэй.", f"The figure shows how the depth $h$ of the water in a harbour changes with the time $t$. At what average rate did the depth change from $t = {p}$ hours to $t = {q}$ hours? If the depth fell, write a negative number.",
             u(v), [(u(-v), "arith", ("Тэмдгийг шалгаарай. Сүүлчийн утгаас эхний утгыг хасна.", "Check the sign. Take the first value away from the last.")), (u(y2 - y1), "arith", ("Энэ нь гүний нийт өөрчлөлт. Хугацаанд хуваах үлджээ.", "That is the whole change of the depth. It still has to be divided by the time.")), (u(Q(y1 + y2, 2)), "arith", ("Хоёр гүний дунджийг олжээ. Асуулт нь өөрчлөлтийн хурдны тухай.", "That is the average of the two depths. The question is about the rate of change."))],
             (f"Графикаас $h({p}) = {y1}$, $h({q}) = {y2}$. Дундаж хурд $\\frac{{{y2} - {y1}}}{{{q} - {p}}} = {rat(v)}$ м/цаг.", f"From the graph $h({p}) = {y1}$ and $h({q}) = {y2}$. The average rate is $\\frac{{{y2} - {y1}}}{{{q} - {p}}} = {rat(v)}$ m/h."),
             ("Хоёр агшны гүнийг графикаас уншаарай.", "Read the depth at the two moments from the graph."), [f"Eq({d}+{a}*sin(pi*{p}/6), {y1})", f"Eq({d}+{a}*sin(pi*{q}/6), {y2})", f"Eq(Rational({y2}-{y1},{q}-{p}), {ss(v)})"], fig=both(wh))


@H.kind("modelling", 3, [(500, 5, 80, 3, 27), (320, 2, 60, 5, 41), (900, 8, 100, 1, 13)])
def _(c, k, a, p, q):
    assert (q - p) % 12 == 0
    v = k * (q - p)
    E_ = lambda t: c + k * t + a * math.cos(math.pi * t / 6)
    assert abs(E_(q) - E_(p) - v) < 1e-9 and min(E_(t) for t in range(48)) > 0
    y = (0, 1000) if c < 900 else (0, 1400)
    return P(f"Суурингийн сарын цахилгаан хэрэглээг $E(t) = {c} + {k}t + {a}\\cos\\frac{{\\pi t}}{{6}}$ мянган киловатт-цаг гэж загварчилжээ. $t$ нь эхний нэгдүгээр сараас хойш өнгөрсөн сарын тоо. $E({q})$ нь $E({p})$-аас хэдэн мянган киловатт-цагаар их вэ?".replace(f"$E({p})$-аас", f"$E({p})$ утгаас"),
             f"The monthly use of electricity in a settlement is modelled by $E(t) = {c} + {k}t + {a}\\cos\\frac{{\\pi t}}{{6}}$ thousand kilowatt-hours, where $t$ is the number of months after the first January. By how many thousand kilowatt-hours is $E({q})$ greater than $E({p})$?",
             f"${v}$", [(f"${v + a}$", "arith", ("Долгионы гишүүн бас өссөн гэж тооцжээ. Бүтэн үеийн дараа тэр гишүүн ижил утгатай.", "The wave term was counted as growing too. After whole periods it has the same value.")), (f"${k * q}$", "arith", (f"$t = {p}$ үеийн өсөлтийг хасаагүй байна.", f"The growth up to $t = {p}$ was not taken away.")), (f"${k * 12 if q - p != 12 else 2 * k * 12}$", "arith", ("Хоёр хугацааны хооронд өнгөрсөн жилийн тоог дахин шалгаарай.", "Check again how many years lie between the two times."))],
             (f"${q} - {p} = {q-p}$ сар бол ${(q-p)//12}$ жил. $\\cos\\frac{{\\pi t}}{{6}}$ нь $12$ сарын үетэй тул хоёр хугацаанд ижил утгатай, хасахад устана. Зөвхөн ${k}t$ гишүүн өснө: ${k} \\cdot {q-p} = {v}$.", f"${q} - {p} = {q-p}$ months, a whole number of years: ${(q-p)//12}$. $\\cos\\frac{{\\pi t}}{{6}}$ has a period of $12$ months, so it has the same value at both times and cancels. Only the term ${k}t$ grows: ${k} \\cdot {q-p} = {v}$."),
             ("Косинусын гишүүний үе хэдэн сар вэ?", "How many months is the period of the cosine term?"), [f"Eq(cos(pi*{q}/6), cos(pi*{p}/6))", f"Eq({k}*({q}-{p}), {v})"],
             fig=G([E_], 0, 48, 6, y, pi=False, ys=200, names=("t", "E")))


@H.kind("modelling", 3, [(4, 8, "0.1"), (5, 15, "0.2"), (2, 3, "0.3")])
def _(b, w, a):
    v = Q(w, b)
    n = lambda z: f"{float(z):g}" if Q(z) == Q(f"{float(z):g}") else rat(z)
    u = lambda z: (f"${n(z)}$ м/с", f"${n(z)}$ m/s")
    x = sp.Symbol("x")
    top = lambda t: (math.pi / 2 + w * t) / b
    assert abs(top(3) - top(1) - 2 * float(v)) < 1e-12
    return P(f"Урт олсны нэг үзүүрийг савлахад олсоор баруун тийш долгион гүйнэ. Олсны өндөр $y = {a}\\sin({b}x - {w}t)$. $x$ ба $y$ метрээр, $t$ секундээр. Долгионы оргилууд ямар хурдтай хөдлөх вэ?", f"One end of a long rope is shaken and a wave runs to the right along it. The height of the rope is $y = {a}\\sin({b}x - {w}t)$. $x$ and $y$ are in metres and $t$ is in seconds. At what speed do the crests move?",
             u(v), [(u(w), "arith", (f"${b}$-ийг хаалтнаас гаргаагүй байна.".replace(f"${b}$-ийг", f"${b}$ тоог"), f"The number ${b}$ was not taken out of the brackets.")), (u(Q(b, w)), "arith", ("Хуваалтыг урвуугаар нь хийжээ.", "The division was done the wrong way round.")), (u(b), "arith", ("Энэ тоо долгионы уртыг тодорхойлно, хурдыг биш.", "This number sets the length of the wave, not its speed."))],
             (f"${b}x - {w}t = {b}\\left(x - {n(v)}t\\right)$. График баруун тийш ${n(v)}t$ метр шилжсэн байна. Секунд бүрд ${n(v)}$ метр шилжих тул хурд ${n(v)}$ м/с.", f"${b}x - {w}t = {b}\\left(x - {n(v)}t\\right)$. The graph is shifted ${n(v)}t$ metres to the right. It moves ${n(v)}$ metres every second, so the speed is ${n(v)}$ m/s."),
             ("Хаалт доторхыг $b(x - c)$ хэлбэрээр бичээрэй. Энд $c$ нь хугацаанаас хамаарна.", "Write the inside as $b(x - c)$. Here $c$ depends on the time."), [f"Eq(expand({b}*(x-{ss(v)}*t)-({b}*x-{w}*t)), 0)", f"Eq({b}*{ss(v)}, {w})"])


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Хоёр талын авч болох утгуудыг, тэгш хэмийг хайгаарай.", "Look for the possible values of both sides, and for symmetry."),
          ("Долгионыг илтгэгч функц, парабол, дараалал, геометртэй холбосон бодлого бодох.", "Solve problems that join waves with exponentials, parabolas, sequences and geometry."),
          ("Орлуулга хийх, хоёр талыг үнэлэх, хос хосоор нь бүлэглэх гурван аргыг туршаарай.", "Try a substitution, bounds for both sides, or grouping in pairs."))

X1 = [(9, 6, [3], [Q(1, 4), Q(3, 4)], "u^2 - 6u + 9 = 0", "u = 3", "\\sin^2 x = \\frac{1}{2}", [[Q(1, 4)], [Q(1, 6), Q(5, 6)], [0, Q(1, 2), 1]]),
      (16, 10, [2, 8], [Q(1, 6), Q(1, 3), Q(2, 3), Q(5, 6)], "u^2 - 10u + 16 = 0", "u = 2,\\ 8", "\\sin^2 x = \\frac{1}{4},\\ \\frac{3}{4}", [[Q(1, 6), Q(5, 6)], [Q(1, 4), Q(3, 4)], [Q(1, 6), Q(1, 3)]]),
      (4, 5, [1, 4], [0, Q(1, 2), 1], "u^2 - 5u + 4 = 0", "u = 1,\\ 4", "\\sin^2 x = 0,\\ 1", [[0, Q(1, 2)], [Q(1, 4), Q(3, 4)], [0, 1]])]


@X_.kind("multi-step", 5, [0, 1, 2])
def _(i):
    b, s, us, v, q, r, sq, w = X1[i]
    sols(lambda x: b ** (math.sin(x) ** 2) + b ** (math.cos(x) ** 2) - s, 0, 1, v, hi_in=True)
    return P(f"$0 \\le x \\le \\pi$ үед ${b}^{{\\sin^2 x}} + {b}^{{\\cos^2 x}} = {s}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of ${b}^{{\\sin^2 x}} + {b}^{{\\cos^2 x}} = {s}$ for $0 \\le x \\le \\pi$.",
             xs(v), [(xs(p), "arith", ("Шийд бүрийг орлуулж шалгаарай. $\\sin x$ ба $\\cos x$-ийн байрыг сольсон ч, $x$-ийг $\\pi - x$-ээр сольсон ч тэгшитгэл хэвээр үлдэнэ.", "Test every value. The equation stays the same when $\\sin x$ and $\\cos x$ are swapped and when $x$ is replaced by $\\pi - x$.")) for p in w],
             (f"$u = {b}^{{\\sin^2 x}}$ гэвэл ${b}^{{\\cos^2 x}} = {b}^{{1 - \\sin^2 x}} = \\frac{{{b}}}{{u}}$. $u + \\frac{{{b}}}{{u}} = {s}$, ${q}$, ${r}$. Эндээс ${sq}$, шийдүүд нь {xs(v)}.", f"Let $u = {b}^{{\\sin^2 x}}$. Then ${b}^{{\\cos^2 x}} = {b}^{{1 - \\sin^2 x}} = \\frac{{{b}}}{{u}}$. $u + \\frac{{{b}}}{{u}} = {s}$, ${q}$, ${r}$. So ${sq}$ and the solutions are {xs(v)}."),
             ("$\\cos^2 x = 1 - \\sin^2 x$ гэж орлуулаад $u$ хувьсагчтай квадрат тэгшитгэл гаргаарай.", "Put $\\cos^2 x = 1 - \\sin^2 x$ and get a quadratic in a new variable $u$."), [f"Eq(simplify({b}**(sin({ss(z*PI)})**2)+{b}**(cos({ss(z*PI)})**2)), {s})" for z in v])


X2 = [("\\sin\\frac{\\pi x}{2} = x^2 - 2x + 2", "(x - 1)^2 + 1", 1, lambda x: math.sin(math.pi * x / 2) - (x * x - 2 * x + 2), "sin(pi*X/2)-(X**2-2*X+2)", "\\sin\\frac{\\pi}{2} = 1", [2, 0, 5]),
      ("\\cos\\pi x = x^2 - 4x + 5", "(x - 2)^2 + 1", 2, lambda x: math.cos(math.pi * x) - (x * x - 4 * x + 5), "cos(pi*X)-(X**2-4*X+5)", "\\cos 2\\pi = 1", [1, 0, 4]),
      ("2\\sin\\frac{\\pi x}{6} = x^2 - 6x + 11", "(x - 3)^2 + 2", 3, lambda x: 2 * math.sin(math.pi * x / 6) - (x * x - 6 * x + 11), "2*sin(pi*X/6)-(X**2-6*X+11)", "2\\sin\\frac{\\pi}{2} = 2", [2, 6, 1])]


@X_.kind("multi-step", 5, [0, 1, 2])
def _(i):
    e, sq, a, f, c, last, w = X2[i]
    assert abs(f(a)) < 1e-12 and all(f(a + j / 1000) < 0 for j in range(-20000, 20001) if j)
    top = 1 if i < 2 else 2
    lft, rgt = e.split(" = ")
    return P(f"${e}$ тэгшитгэлийн бүх бодит шийдийг олоорой.", f"Find all real solutions of ${e}$.",
             f"$x = {a}$", [(f"$x = {z}$", "arith", ("Энэ утгыг орлуулахад хоёр тал тэнцүү гарахгүй байна.", "With this value the two sides are not equal.")) for z in w],
             (f"Зүүн тал ${top}$-ээс хэтрэхгүй. Баруун тал ${rgt} = {sq}$ нь ${top}$-ээс багагүй. Тэнцүү байхын тулд хоёулаа ${top}$ байна: $x = {a}$. Шалгавал ${last}$.".replace(f"${top}$-ээс хэтрэхгүй", f"${top}$ тооноос хэтрэхгүй").replace(f"${top}$-ээс багагүй", f"${top}$ тооноос багагүй"), f"The left side is never more than ${top}$. The right side ${rgt} = {sq}$ is never less than ${top}$. To be equal both must be ${top}$, so $x = {a}$. Check: ${last}$."),
             ("Баруун талаас бүтэн квадрат ялгаж, хамгийн бага утгыг нь олоорой.", "Complete the square on the right and find its least value."), [f"Eq({c.replace('X', str(a))}, 0)"])


@X_.kind("figure", 4, [3, 2, 4])
def _(a):
    t, b = 4 * a, PI / (2 * a)
    f = lambda x: a * math.sin(float(b) * x)
    p, q, r = (a, a), (3 * a, -a), (5 * a, a)
    assert (p[0] - q[0]) * (r[0] - q[0]) + (p[1] - q[1]) * (r[1] - q[1]) == 0
    lo, hi = -a, 7 * a
    y = (-Q(3 * a, 2), Q(3 * a, 2))
    yr = (float(y[0]), float(y[1]))
    return P(f"Зурагт $y = {a}\\sin bx$ функцийн график, $b > 0$. $P$ ба $R$ нь дараалсан хоёр оргил, $Q$ нь тэдгээрийн хоорондох хотгор. $\\angle PQR = 90^\\circ$ бол $b$-г олоорой. Хариуг $\\pi$-тэй бичээрэй.".replace("график, $b > 0$.", "графикийг өгчээ. $b > 0$."), f"The figure shows the graph of $y = {a}\\sin bx$ with $b > 0$. $P$ and $R$ are neighbouring peaks and $Q$ is the trough between them. $\\angle PQR = 90^\\circ$. Find $b$. Leave $\\pi$ in the answer.",
             m(b), [(m(2 * b), "arith", (f"$P$, $Q$ цэгийн өндрийн ялгаврыг ${a}$ гэж авчээ. Энэ нь ${2*a}$.", f"The difference in height between $P$ and $Q$ was taken as ${a}$. It is ${2*a}$.")), (m(b / 2), "arith", (f"$PR$-ийг хоёр дахин урт авчээ. $PR$ нь $Q$-гийн өндрийг хоёр дахин авсантай тэнцүү.".replace("$PR$-ийг", "$PR$ хэрчмийг").replace("$Q$-гийн өндрийг", f"${2*a}$ өндрийг"), f"$PR$ was taken twice as long as it is. It is twice the height ${2*a}$.")), (m(sp.Integer(t)), "arith", ("Энэ нь үе. $b$-г олох үлджээ.", "That is the period. It remains to find $b$."))],
             (f"$PQ = QR$ тул $PQR$ адил хажуут тэгш өнцөгт гурвалжин. $Q$ оройгоос $PR$ суурь хүртэлх өндөр ${2*a}$ нь суурийн хагастай тэнцүү. $PR = {4*a}$ нь үе. $b = \\frac{{2\\pi}}{{{4*a}}} = {L(b)}$.", f"$PQ = QR$, so $PQR$ is an isosceles right triangle. The height ${2*a}$ from $Q$ to the base $PR$ is half of the base. $PR = {4*a}$ is the period. $b = \\frac{{2\\pi}}{{{4*a}}} = {L(b)}$."),
             ("Адил хажуут тэгш өнцөгт гурвалжны гипотенуз ба түүн дээр буусан өндөр ямар холбоотой вэ?", "How are the hypotenuse of an isosceles right triangle and the height onto it related?"), [f"Eq(({p[0]}-{q[0]})*({r[0]}-{q[0]})+({p[1]}-({q[1]}))*({r[1]}-({q[1]})), 0)"] + [f"Eq({a}*sin({ss(b)}*{z[0]}), {z[1]})" for z in (p, q, r)],
             fig=G([f], lo, hi, a, yr, pi=False, nox=True, noy=True, ys=yr[1], h=(yr[1] - yr[0]) * 10 / (hi - lo), pts={"P": p, "Q": q, "R": r}, more=[(*p, *q, {"color": "blue"}), (*q, *r, {"color": "blue"})]))


@X_.kind("multi-step", 5, [("sin", Q(1, 3), Q(7, 3), "\\frac{\\pi x}{3}"), ("sin", Q(1, 4), Q(9, 4), "\\frac{\\pi x}{4}"), ("cos", Q(1, 3), Q(5, 3), "\\frac{\\pi x}{3}")])
def _(f, b, ans, a):
    F0 = getattr(math, f)
    agree = lambda c: all(abs(F0(float(b) * math.pi * n) - F0(float(c) * math.pi * n)) < 1e-9 for n in range(-30, 31))
    assert agree(ans) and not any(agree(Q(k, 60)) for k in range(int(b * 60) + 1, int(ans * 60)))
    if f == "sin":
        why = (f"$x = 1$ үед $\\sin b = \\sin{L(b*PI)}$ байх ёстой. ${L(b*PI)}$ өнцгөөс их дараагийн боломж $b = {L((1-b)*PI)}$ нь $x = 2$ үед тохирохгүй. $b = {L(b*PI)} + 2\\pi = {L(ans*PI)}$ бол $bx$ нь ${L(b*PI)}x$ өнцгөөс бүтэн $x$ эргэлтээр зөрөх тул бүх бүхэл $x$ тоонд тохирно.",
               f"At $x = 1$ we need $\\sin b = \\sin{L(b*PI)}$. The next possibility after ${L(b*PI)}$, $b = {L((1-b)*PI)}$, fails at $x = 2$. With $b = {L(b*PI)} + 2\\pi = {L(ans*PI)}$ the angle $bx$ differs from ${L(b*PI)}x$ by $x$ whole turns, so it fits every integer $x$.")
    else:
        why = (f"$x = 1$ үед $\\cos b = \\cos{L(b*PI)}$ байх ёстой. ${L(b*PI)}$ өнцгөөс их хамгийн бага ийм $b$ нь $2\\pi - {L(b*PI)} = {L(ans*PI)}$. Энэ үед $bx$ нь $-{L(b*PI)}x$ өнцгөөс бүтэн $x$ эргэлтээр зөрөх бөгөөд косинус тэгш функц тул бүх бүхэл $x$ тоонд тохирно.",
               f"At $x = 1$ we need $\\cos b = \\cos{L(b*PI)}$. The smallest such $b$ greater than ${L(b*PI)}$ is $2\\pi - {L(b*PI)} = {L(ans*PI)}$. Then $bx$ differs from $-{L(b*PI)}x$ by $x$ whole turns, and the cosine is an even function, so it fits every integer $x$.")
    w = [(1 - b if f == "sin" else 1 + b, ("Энэ утга $x = 1$ эсвэл $x = 2$ үед тохирохгүй. Хэд хэдэн бүхэл тоон дээр шалгаарай.", "This value fails at $x = 1$ or at $x = 2$. Test several integers.")),
         (1 + b if f == "sin" else 1 - b, ("Энэ утга $x = 1$ үед тохирохгүй.", "This value fails at $x = 1$.")), (b + 2 if f == "cos" else b + 4, ("Энэ утга тохирно, гэхдээ үүнээс бага утга бас тохирно.", "This value fits, but a smaller one fits too."))]
    return P(f"Мэдрэгч долгионыг зөвхөн бүхэл секундэд хэмждэг. $y = \\{f}{a}$ ба $y = \\{f} bx$ долгион $x$ бүхэл тоо байх бүрд ижил утгатай тул мэдрэгч хоёрыг ялгахгүй. $b > {L(b*PI)}$ байх хамгийн бага $b$-г олоорой.", f"A sensor measures a wave only at whole seconds. The waves $y = \\{f}{a}$ and $y = \\{f} bx$ have the same value at every integer $x$, so the sensor cannot tell them apart. Find the smallest $b$ with $b > {L(b*PI)}$.",
             m(ans * PI), [(m(z * PI), "arith", fb) for z, fb in w], why, ("Бүтэн эргэлт нэмэхэд өнцгийн синус, косинус өөрчлөгдөхгүй. $x = 1$ ба $x = 2$ үеэс эхлээрэй.", "Adding whole turns does not change the sine or cosine of an angle. Start with $x = 1$ and $x = 2$."),
             [f"Eq({f}({ss(b*PI)}*{n}), {f}({ss(ans*PI)}*{n}))" for n in (1, 2, 3, 4, 5)])


X5 = [("~", "\\frac{1}{1 + ~10^\\circ} + \\frac{1}{1 + ~20^\\circ} + \\ldots + \\frac{1}{1 + ~80^\\circ}", 10, 1, 8, 4, "\\frac{1}{1 + ~a} + \\frac{1}{1 + ~(90^\\circ - a)} = 1"),
      ("~", "\\frac{1}{1 + ~^2 5^\\circ} + \\frac{1}{1 + ~^2 15^\\circ} + \\ldots + \\frac{1}{1 + ~^2 85^\\circ}", 10, 2, 9, Q(9, 2), "\\frac{1}{1 + ~^2 a} + \\frac{1}{1 + ~^2(90^\\circ - a)} = 1"),
      ("~", "\\frac{1}{1 + ~^3 15^\\circ} + \\frac{1}{1 + ~^3 30^\\circ} + \\ldots + \\frac{1}{1 + ~^3 75^\\circ}", 15, 3, 5, Q(5, 2), "\\frac{1}{1 + ~^3 a} + \\frac{1}{1 + ~^3(90^\\circ - a)} = 1")]


@X_.kind("multi-step", 5, [0, 1, 2])
def _(i):
    _, e, st, k, n, ans, pair = X5[i]
    a0 = {0: 10, 1: 5, 2: 15}[i]
    angs = [a0 + st * j for j in range(n)]
    assert abs(sum(1 / (1 + math.tan(math.radians(z)) ** k) for z in angs) - float(ans)) < 1e-9 and angs[0] + angs[-1] == 90
    mid = (f" Голын $45^\\circ$ өнцөг $\\frac{{1}}{{2}}$ өгнө.", " The middle angle $45^\\circ$ gives $\\frac{1}{2}$.") if n % 2 else ("", "")
    np_ = n // 2
    pw = "" if k == 1 else f"^{k}"
    tt = lambda z: "~a" if k == 1 else f"~^{k} a"
    return P(f"Нийлбэрийг олоорой: ${e}$. Өнцөг бүр өмнөхөөсөө ${st}^\\circ$-аар их.".replace(f"${st}^\\circ$-аар их", f"${st}^\\circ$ их") + f" Нийт ${n}$ нэмэгдэхүүн бий.", f"Find the sum ${e}$. Every angle is ${st}^\\circ$ larger than the one before it. There are ${n}$ terms in all.",
             m(ans), [(f"${n}$", "arith", ("Нэмэгдэхүүн бүр $1$ биш. Нийлбэр нь $1$ болох хосуудыг хайгаарай.", "The terms are not $1$ each. Look for pairs that add up to $1$.")), (m(ans + (1 if n % 2 == 0 else Q(1, 2))), "arith", ("Хосын тоо эсвэл голын нэмэгдэхүүнийг дахин шалгаарай.", "Check the number of pairs and the middle term again.")), (m(ans - (1 if n % 2 == 0 else Q(1, 2))), "arith", ("Нэг хос эсвэл голын нэмэгдэхүүн дутуу байна.", "A pair or the middle term is missing."))],
             (f"$~(90^\\circ - a) = \\frac{{1}}{{~a}}$ тул ${pair}$: хоёр дахь бутархайг ${tt(0)}$-аар өргөтгөвөл $\\frac{{{tt(0)}}}{{1 + {tt(0)}}}$ болно. Ийм ${np_}$ хос бий.{mid[0]} Нийлбэр ${L(ans)}$.".replace(f"${tt(0)}$-аар өргөтгөвөл", f"${tt(0)}$ илэрхийллээр өргөтгөвөл"), f"$~(90^\\circ - a) = \\frac{{1}}{{~a}}$, so ${pair}$: multiplied above and below by ${tt(0)}$, the second fraction becomes $\\frac{{{tt(0)}}}{{1 + {tt(0)}}}$. There are ${np_}$ such pairs.{mid[1]} The sum is ${L(ans)}$."),
             ("Эхний ба сүүлчийн нэмэгдэхүүний өнцгийн нийлбэр хэд вэ?", "What do the angles of the first and the last term add up to?"), [f"Eq(simplify(1/(1+t**{k})+1/(1+(1/t)**{k})), 1)", f"Eq({np_}+Rational({n % 2},2), {ss(ans)})"] + ([f"{angs[0]}+{angs[-1]} >= 90"]))


PARTS = [A, B, C, D, E, F_, G_, H, X_]
